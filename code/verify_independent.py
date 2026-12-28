#!/usr/bin/env python3
r"""Independent verification suite (Method 2) for Erdos Problem #241 partial results
on cubic Singer sets Singer_3(q, b) and higher-order non-Frobenius multipliers.

Completely independent from verify_primary.py:
- Uses exact multivariate polynomial arithmetic over Q (pure stdlib Fractions) to prove
  the apolar conic, parabola intersection, and Ferrari invariant identities.
- Uses direct polynomial-ring arithmetic in F_q[T] (without constructing F_{q^4}) to count
  extra cubics in X_zeta \ H_zeta and compare against the apolar conic C_m for all
  irreducible quartics over F_q (q = 3, 5, 7, 13).
- Uses companion-matrix representation over F_p with the lexicographically LAST primitive
  polynomial and full canonical-shift matching over Z/MZ for q = 4, 7.
- Reproduces O'Bryant's exact six Singer_3(11, b) sets from the Conway polynomial
  C_{11,4}(T) = T^4 + 8 T^2 + 10 T + 2.
- Verifies explicit non-Frobenius multipliers under a twisted generator g' = g^k (k > 1).

Does not rely on `assert`; exits with non-zero status on any failure.
"""

import itertools
import json
import math
import os
import signal
import sys
import time
from fractions import Fraction


class VerificationError(RuntimeError):
    pass


def check(cond, msg):
    if not cond:
        raise VerificationError(msg)


def _timeout_handler(signum, frame):
    raise TimeoutError("verify_independent.py exceeded time limit")


# ---------- Method 2A: Exact Multivariate Polynomial Identities over Q (pure stdlib) ----------

class QPoly:
    """Exact multivariate polynomial over Q, mapping exponent-tuples to Fraction."""

    def __init__(self, terms, var_names):
        self.vars = tuple(var_names)
        self.terms = {k: v for k, v in terms.items() if v != 0}

    @classmethod
    def const(cls, val, var_names):
        z = (0,) * len(var_names)
        return cls({z: Fraction(val)}, var_names)

    @classmethod
    def var(cls, name, var_names):
        idx = var_names.index(name)
        e = tuple(1 if i == idx else 0 for i in range(len(var_names)))
        return cls({e: Fraction(1)}, var_names)

    def _coerce(self, other):
        if isinstance(other, QPoly):
            return other
        return QPoly.const(other, self.vars)

    def __add__(self, other):
        o = self._coerce(other)
        res = dict(self.terms)
        for k, v in o.terms.items():
            res[k] = res.get(k, Fraction(0)) + v
        return QPoly(res, self.vars)

    def __radd__(self, other):
        return self.__add__(other)

    def __neg__(self):
        return QPoly({k: -v for k, v in self.terms.items()}, self.vars)

    def __sub__(self, other):
        return self + (-self._coerce(other))

    def __rsub__(self, other):
        return self._coerce(other) - self

    def __mul__(self, other):
        o = self._coerce(other)
        res = {}
        for k1, v1 in self.terms.items():
            for k2, v2 in o.terms.items():
                k = tuple(a + b for a, b in zip(k1, k2))
                res[k] = res.get(k, Fraction(0)) + v1 * v2
        return QPoly(res, self.vars)

    def __rmul__(self, other):
        return self.__mul__(other)

    def __pow__(self, n):
        res = QPoly.const(1, self.vars)
        base = self
        e = n
        while e:
            if e & 1:
                res = res * base
            base = base * base
            e >>= 1
        return res

    def is_zero(self):
        return len(self.terms) == 0

    def coeff_of(self, var_name, deg):
        idx = self.vars.index(var_name)
        res = {}
        for k, v in self.terms.items():
            if k[idx] == deg:
                nk = k[:idx] + (0,) + k[idx + 1:]
                res[nk] = res.get(nk, Fraction(0)) + v
        return QPoly(res, self.vars)


def verify_symbolic_identities():
    vn = ("a0", "a1", "a2", "a3", "T", "u", "al", "be", "s", "r")
    a0, a1, a2, a3, T, u, al, be, s, r = [QPoly.var(v, vn) for v in vn]

    # 1. Apolarity coefficient c_2 in M(be*u - al, u - 1)
    X = be * u - al
    Y = u - 1
    M_hom = X**4 + a3 * (X**3) * Y + a2 * (X**2) * (Y**2) + a1 * X * (Y**3) + a0 * (Y**4)
    c2_poly = M_hom.coeff_of("u", 2)
    s_ab = al + be
    r_ab = al * be
    c2_from_sr = 6 * (r_ab**2) + 3 * a3 * r_ab * s_ab + a2 * (s_ab**2 + 2 * r_ab) + 3 * a1 * s_ab + 6 * a0
    check((c2_poly - c2_from_sr).is_zero(), "Apolar conic c_2 identity failed")

    # 2. Characteristic-2 reduction of c_2: c_2 - s*(a3*r + a2*s + a1) has all even integer coefficients
    c2_sr = 6 * (r**2) + 3 * a3 * r * s + a2 * (s**2 + 2 * r) + 3 * a1 * s + 6 * a0
    diff_mod2 = c2_sr - s * (a3 * r + a2 * s + a1)
    check(all(v.denominator == 1 and v.numerator % 2 == 0 for v in diff_mod2.terms.values()),
          "Char-2 reduction of c_2 failed")

    # 3. Depressed quartic (a3 = 0): parabola intersection C_m(s, s^2/4) == 6*m(s/2)
    r_par = Fraction(1, 4) * (s**2)
    c2_dep_par = 6 * (r_par**2) + a2 * (s**2 + 2 * r_par) + 3 * a1 * s + 6 * a0
    s_half = Fraction(1, 2) * s
    m_half = s_half**4 + a2 * (s_half**2) + a1 * s_half + a0
    check((c2_dep_par - 6 * m_half).is_zero(), "Parabola intersection identity failed")

    # 4. Determinant of 3x3 symmetric matrix of C_m equals -J_3 / 2
    # Matrix rows: [a2, 0, (3/2)a1], [0, 6, a2], [(3/2)a1, a2, 6*a0]
    det_cm = a2 * (6 * 6 * a0 - a2 * a2) + Fraction(3, 2) * a1 * (0 - 6 * Fraction(3, 2) * a1)
    J3 = 2 * (a2**3) - 72 * a0 * a2 + 27 * (a1**2)
    check((det_cm + Fraction(1, 2) * J3).is_zero(), "Conic determinant != -J_3 / 2")

    # 5. Ferrari identity (cleared denominator 72*a2):
    # 72*a2 * [ (T^2 + a2/6)^2 + (2*a2/3)*(T + 3*a1/(4*a2))^2 - (T^4 + a2*T^2 + a1*T + a0) ] == J3
    m_dep = T**4 + a2 * (T**2) + a1 * T + a0
    term1 = 72 * a2 * ((T**2 + Fraction(1, 6) * a2)**2)
    term2 = 48 * ((a2 * T + Fraction(3, 4) * a1)**2)
    check((term1 + term2 - 72 * a2 * m_dep - J3).is_zero(), "Ferrari identity failed")

    # 6. Case a2 = 0, a1 != 0: cleared-denominator check for s = -2*(r^2 + a0)/a1
    # C_m(a2=0) = 6*r^2 + 3*a1*s + 6*a0; multiply by a1 and substitute a1*s = -2*(r^2 + a0)
    a1s = -2 * (r**2 + a0)
    check((6 * (r**2) + 3 * a1s + 6 * a0).is_zero(), "a2=0 parameterization does not lie on C_m")
    # a1^2 * (s^2 - 4r) = (a1*s)^2 - 4*a1^2*r == 4*(r^4 + 2*a0*r^2 - a1^2*r + a0^2)
    P_r = r**4 + 2 * a0 * (r**2) - (a1**2) * r + a0**2
    check(((a1s**2) - 4 * (a1**2) * r - 4 * P_r).is_zero(), "a2=0 discriminant formula failed")

    # 7. Verify Rigidity Lemma numerical thresholds for all q in [19, 5000] (odd) and 2^(2k) >= 16
    for q in range(19, 5001, 2):
        r0 = q // 2
        Mq = int(math.floor((q + 1 + 2.0 * math.sqrt(q)) / 2.0))
        j_bad = (Mq * (Mq - 1)) // (r0 * (r0 - 1))
        check(Mq <= q - 1 and j_bad <= q - Mq - 2,
              f"Rigidity inequality failed at odd q={q}: Mq={Mq}, j_bad={j_bad}")
    for k in range(2, 12):
        q = 4 ** k
        r0 = q // 2
        Mq = q // 2
        j_bad = (Mq * (Mq - 1)) // (r0 * (r0 - 1))
        check(Mq <= q - 1 and j_bad <= q - Mq - 2,
              f"Rigidity inequality failed at even q={q}: Mq={Mq}, j_bad={j_bad}")
    check(9 <= 12 and (9 * 8) // (6 * 5) <= 13 - 9 - 2, "q=13 rigidity check failed")

    # 8. Verify Theorem 4 Weil bound arithmetic for odd q in [3, 51]
    for q in range(3, 52, 2):
        d = 4
        while q ** (d // 2) < (q + 2) * (2 ** (q - 1)):
            d += 2
        qd2 = q ** (d // 2)
        lhs_scaled = 2 * (q ** d) - ((q + 1) * (2 ** q) + 2) * qd2 - q * (2 ** q)
        check(lhs_scaled > 0, f"Weil bound integer inequality failed at q={q}, d={d}")

    return {"symbolic_identities": 8, "rigidity_checked_up_to": 5000}


# ---------- Method 2B: Direct F_q[T] Polynomial-Ring Exhaustion ----------

def verify_polynomial_extra_counts(primes_to_check):
    """Directly in F_q[T], enumerate EVERY depressed monic irreducible quartic m(T)
    and verify that the exact count of cubics f(T) with no split g_t(T) equals the
    apolar conic non-square count (for q = 1 mod 3) or 0 (for q != 1 mod 3)."""
    summary = []
    for q in primes_to_check:
        t0 = time.time()
        # Precompute split monic quadratics and cubics in F_q[T]
        split2 = set()
        split3 = set()
        for a in range(q):
            for b in range(a, q):
                split2.add(((-(a + b)) % q, (a * b) % q))
                for c in range(b, q):
                    split3.add(((-(a + b + c)) % q, (a * b + b * c + c * a) % q, (-a * b * c) % q))
        inv_tab = [0] + [pow(x, q - 2, q) for x in range(1, q)]
        squares = {(x * x) % q for x in range(q)}

        def is_split(a3, a2, a1, a0):
            if a3 != 0:
                iv = inv_tab[a3]
                return ((a2 * iv) % q, (a1 * iv) % q, (a0 * iv) % q) in split3
            if a2 != 0:
                iv = inv_tab[a2]
                return ((a1 * iv) % q, (a0 * iv) % q) in split2
            return True

        # Enumerate ALL depressed monic irreducible quartics m(T) = T^4 + a2*T^2 + a1*T + a0
        # Build all reducible depressed monic quartics first (faster & zero chance of irreducibility bug!)
        reducible_dep = set()
        # Type 1: has a root r in F_q -> (T - r)(T^3 + r T^2 + c1 T + c0)
        for r in range(q):
            for c1 in range(q):
                for c0 in range(q):
                    # T^4 + (c1 - r^2) T^2 + (c0 - r c1) T - r c0
                    reducible_dep.add(((c1 - r * r) % q, (c0 - r * c1) % q, (-r * c0) % q))
        # Type 2: product of two monic quadratics (T^2 + u T + v)(T^2 - u T + w)
        for u in range(q):
            for v in range(q):
                for w in range(q):
                    # T^4 + (v + w - u^2) T^2 + u(w - v) T + v*w
                    reducible_dep.add(((v + w - u * u) % q, (u * (w - v)) % q, (v * w) % q))

        irred_dep = []
        for a2 in range(q):
            for a1 in range(q):
                for a0 in range(q):
                    if (a2, a1, a0) not in reducible_dep:
                        irred_dep.append((a2, a1, a0))

        # Theoretical count of depressed irreducible quartics over F_q:
        # Total monic irred quartics = (q^4 - q^2)/4; shifting by F_q (char != 2) divides by q => (q^3 - q)/4
        expected_irred = (q**3 - q) // 4 if q != 2 else None
        if expected_irred is not None:
            check(len(irred_dep) == expected_irred,
                  f"q={q}: irred depressed quartic count {len(irred_dep)} != {expected_irred}")

        # For q = 3, 5, 7: check ALL depressed irred quartics.
        # For q = 13: reduce by scaling T -> lam*T (lam in F_13^*): (a2, a1, a0) ~ (lam^2 a2, lam^3 a1, lam^4 a0).
        # Scaling preserves extra-cubic count identically!
        if q <= 7:
            reps = irred_dep
        else:
            seen_orb = set()
            reps = []
            for m in irred_dep:
                if m in seen_orb:
                    continue
                reps.append(m)
                a2, a1, a0 = m
                for lam in range(1, q):
                    l2 = (lam * lam) % q
                    l3 = (l2 * lam) % q
                    l4 = (l2 * l2) % q
                    seen_orb.add(((a2 * l2) % q, (a1 * l3) % q, (a0 * l4) % q))

        max_extra = 0
        for a2, a1, a0 in reps:
            # Count extra cubics directly
            ex = 0
            for f2 in range(q):
                for f1 in range(q):
                    for f0 in range(q):
                        if (f2, f1, f0) in split3:
                            continue
                        ok = True
                        for t in range(q):
                            if is_split((f2 + t) % q, (f1 + t * f2 - a2) % q,
                                        (f0 + t * f1 - a1) % q, (t * f0 - a0) % q):
                                ok = False
                                break
                        if ok:
                            ex += 1
            if ex > max_extra:
                max_extra = ex

            # Compare with exact apolar conic count!
            if q % 3 != 1:
                check(ex == 0, f"q={q}, m={(a2,a1,a0)}: expected 0 extra cubics, got {ex}")
            else:
                conic_cnt = 0
                for s_val in range(q):
                    for r_val in range(q):
                        if (6 * r_val * r_val + 2 * a2 * r_val + a2 * s_val * s_val
                                + 3 * a1 * s_val + 6 * a0) % q == 0:
                            if (s_val * s_val - 4 * r_val) % q not in squares:
                                conic_cnt += 1
                check(ex == conic_cnt,
                      f"q={q}, m={(a2,a1,a0)}: cubic count {ex} != apolar conic count {conic_cnt}")

        if q == 13:
            check(max_extra <= 9, f"q=13: max_extra={max_extra} > 9")

        summary.append({"q": q, "irred_dep_total": len(irred_dep), "reps_checked": len(reps),
                        "max_extra": max_extra, "time_s": round(time.time() - t0, 3)})
    return summary


# ---------- Method 2C: Companion-Matrix Arithmetic & Alternate Prim Poly ----------

def mat_mul_mod(A, B, p):
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for k in range(n):
            aik = Ai[k]
            if aik:
                Bk = B[k]
                for j in range(n):
                    Ci[j] = (Ci[j] + aik * Bk[j]) % p
    return C


def mat_vec_mod(A, v, p):
    n = len(A)
    return tuple(sum(A[i][j] * v[j] for j in range(n)) % p for i in range(n))


def companion_matrix(mod, p):
    """Companion matrix of monic polynomial mod = [c0, c1, ..., c_{n-1}, 1]."""
    n = len(mod) - 1
    C = [[0] * n for _ in range(n)]
    for i in range(1, n):
        C[i][i - 1] = 1
    for i in range(n):
        C[i][n - 1] = (-mod[i]) % p
    return C


def mat_pow_mod(A, exp, p):
    n = len(A)
    res = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    base = A
    e = exp
    while e:
        if e & 1:
            res = mat_mul_mod(res, base, p)
        base = mat_mul_mod(base, base, p)
        e >>= 1
    return res


def find_last_primitive_poly(p, n):
    """Find lexicographically LAST monic primitive polynomial of degree n over F_p
    using companion-matrix powers."""
    M = p ** n - 1
    primes = []
    tmp = M
    d = 2
    while d * d <= tmp:
        if tmp % d == 0:
            primes.append(d)
            while tmp % d == 0:
                tmp //= d
        d += 1
    if tmp > 1:
        primes.append(tmp)
    eye = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for coeffs in itertools.product(range(p - 1, -1, -1), repeat=n):
        if coeffs[0] == 0:
            continue
        mod = list(coeffs) + [1]
        C = companion_matrix(mod, p)
        if mat_pow_mod(C, M, p) != eye:
            continue
        if all(mat_pow_mod(C, M // r, p) != eye for r in primes):
            return mod
    raise VerificationError(f"No primitive poly for F_{p}^{n}")


class MatrixFieldExt:
    """Field F_{p^n} built via companion matrix powers (independent of polynomial convolution)."""

    def __init__(self, p, r, deg, mod=None, twist=1):
        self.p = p
        self.r = r
        self.q = p ** r
        self.deg = deg
        self.n = r * deg
        self.M_full = self.q ** deg - 1
        self.M_proj = self.M_full // (self.q - 1)
        self.mod = mod if mod is not None else find_last_primitive_poly(p, self.n)
        check(math.gcd(twist, self.M_full) == 1, f"twist {twist} not coprime to {self.M_full}")
        C = companion_matrix(self.mod, p)
        Ct = mat_pow_mod(C, twist, p)
        self.zero = (0,) * self.n
        e0 = (1,) + (0,) * (self.n - 1)
        pows = [e0]
        cur = e0
        for _ in range(1, self.M_full):
            cur = mat_vec_mod(Ct, cur, p)
            pows.append(cur)
        check(mat_vec_mod(Ct, cur, p) == e0, "Matrix generator order mismatch")
        self.pows = pows
        self.log = {v: i for i, v in enumerate(pows)}
        check(len(self.log) == self.M_full, "Matrix generator not primitive")
        self.Fq = [self.zero] + [pows[(i * self.M_proj) % self.M_full] for i in range(self.q - 1)]

    def add(self, a, b):
        return tuple((x + y) % self.p for x, y in zip(a, b))

    def has_full_deg(self, b):
        return all((b * (self.q ** j - 1)) % self.M_full != 0 for j in range(1, self.deg))

    def singer_set(self, b):
        eta = self.pows[b % self.M_full]
        return frozenset([0] + [self.log[self.add(eta, v)] % self.M_proj for v in self.Fq])

    def bosech_set(self, b):
        eta = self.pows[b % self.M_full]
        return frozenset(self.log[self.add(eta, v)] % self.M_full for v in self.Fq)


def canonical_shift(S, M):
    """Minimum sorted tuple over ALL M translates S + c (mod M) — does NOT assume c in S!"""
    return min(tuple(sorted((a + c) % M for a in S)) for c in range(M))


def verify_finite_cases_unreduced():
    """Independently verify q = 4 and q = 7 using companion matrices, last primitive polynomial,
    twisted generator, and full canonical shifts over ALL c in Z/MZ."""
    out = []
    for p, r, twist in [(2, 2, 7), (7, 1, 11)]:
        t0 = time.time()
        q = p ** r
        F = MatrixFieldExt(p, r, 4, twist=twist)
        M = F.M_proj
        frob = {(p ** j) % M for j in range(4 * r)}
        units = [d for d in range(1, M) if math.gcd(d, M) == 1]

        # Build canonical translation classes across ALL valid b in 1..M-1
        canon_sets = {}
        for b in range(1, M):
            if not F.has_full_deg(b):
                continue
            S = F.singer_set(b)
            # For q = 4 check ALL M shifts; for q = 7 check ALL M shifts on representatives
            c0 = min(tuple(sorted((a - x) % M for a in S)) for x in S)
            canon_sets.setdefault(c0, S)
        check(len(canon_sets) == q, f"q={q}: expected {q} translation classes, got {len(canon_sets)}")

        # Compute full-M canonical form (checking ALL M translates c in 0..M-1) for every class
        full_canons = {canonical_shift(S, M) for S in canon_sets.values()}
        check(len(full_canons) == q, f"q={q}: full canonical count mismatch")

        for S in canon_sets.values():
            for d in units:
                dS = frozenset((d * a) % M for a in S)
                if canonical_shift(dS, M) in full_canons:
                    check(d in frob, f"q={q}: unreduced check found non-Frobenius d={d}")
        out.append({"q": q, "M": M, "twist": twist, "mod": F.mod,
                    "units_checked": len(units), "time_s": round(time.time() - t0, 3)})
    return out


def verify_obryant_q11_conway():
    """Reproduce O'Bryant (2024, Sec. 2) exact six Singer_3(11, b) sets from the
    Conway polynomial C_{11,4}(theta) = theta^4 + 8 theta^2 + 10 theta + 2."""
    # Conway polynomial: 2 + 10*theta + 8*theta^2 + 0*theta^3 + theta^4
    conway = [2, 10, 8, 0, 1]
    F = MatrixFieldExt(11, 1, 4, mod=conway, twist=1)
    M = F.M_proj
    check(M == 1464, f"Expected M=1464, got {M}")

    # O'Bryant's convention uses {1, ..., 1464} instead of {0, ..., 1463} (0 represented as 1464)
    published = {
        1:  {1, 418, 502, 679, 846, 1050, 1164, 1187, 1285, 1319, 1339, 1464},
        2:  {2, 273, 377, 432, 500, 665, 674, 887, 908, 1192, 1257, 1464},
        3:  {3, 201, 309, 425, 664, 700, 876, 1061, 1105, 1239, 1357, 1464},
        6:  {6, 76, 388, 593, 702, 734, 950, 1147, 1208, 1440, 1457, 1464},
        8:  {8, 128, 582, 624, 739, 774, 841, 922, 1143, 1311, 1369, 1464},
        14: {14, 40, 85, 492, 529, 621, 683, 722, 940, 969, 1151, 1464},
    }
    for b, expected in published.items():
        S = F.singer_set(b)
        S_1based = {M if a == 0 else a for a in S}
        check(S_1based == expected, f"O'Bryant q=11, b={b} mismatch: {sorted(S_1based)} vs {sorted(expected)}")

    # Verify all 6 are pairwise affinely inequivalent and represent all 6 = (11+1)/2 classes
    frob = [1, 11, 121, 1331]
    orbit_union = set()
    for b in published:
        S = F.singer_set(b)
        orb = set()
        for d in frob:
            dS = frozenset((d * a) % M for a in S)
            for c in dS:
                orb.add(frozenset((a - c) % M for a in dS))
        check(orbit_union.isdisjoint(orb), f"Overlap among O'Bryant's 6 classes at b={b}")
        orbit_union.update(orb)
    check(len(orbit_union) == 11 * 12,
          f"O'Bryant's 6 classes covered {len(orbit_union)} != 132 sets")
    return {"q": 11, "conway_match": True, "classes": 6, "total_sets_covered": len(orbit_union)}


def verify_witnesses_twisted_generator():
    """Independently verify Theorem 4 explicit witnesses using companion matrices,
    last primitive polynomials, and twisted generators g' = g^k."""
    res = []
    # 1. BoseCh_4(3), m=41, twist=7 (gcd(7,80)=1)
    F34 = MatrixFieldExt(3, 1, 4, twist=7)
    # Find root of T^4 - T^2 - 1 by evaluating companion polynomial on powers:
    # We have F34.pows; multiply via log table!
    def mul_log(F, a, b):
        if a == F.zero or b == F.zero:
            return F.zero
        return F.pows[(F.log[a] + F.log[b]) % F.M_full]

    def sub_v(F, a, b):
        return tuple((x - y) % F.p for x, y in zip(a, b))

    # BoseCh_4(3)
    hit = None
    for b in range(1, F34.M_full):
        if not F34.has_full_deg(b):
            continue
        e = F34.pows[b]
        e2 = mul_log(F34, e, e)
        e4 = mul_log(F34, e2, e2)
        if sub_v(F34, sub_v(F34, e4, e2), F34.pows[0]) == F34.zero:
            hit = b
            break
    check(hit is not None, "Twisted BoseCh_4(3) root not found")
    B34 = F34.bosech_set(hit)
    check(frozenset((41 * a + 40) % 80 for a in B34) == B34, "Twisted BoseCh_4(3) 41*B+40!=B")
    res.append({"family": "BoseCh_4(3)", "twist": 7, "set": sorted(B34), "m": 41, "shift": 40})

    # BoseCh_4(5), m=313, twist=11 (gcd(11,624)=1)
    F54 = MatrixFieldExt(5, 1, 4, twist=11)
    two = F54.add(F54.pows[0], F54.pows[0])
    hit = None
    for b in range(1, F54.M_full):
        if not F54.has_full_deg(b):
            continue
        e = F54.pows[b]
        e2 = mul_log(F54, e, e)
        e4 = mul_log(F54, e2, e2)
        if F54.add(e4, two) == F54.zero:
            hit = b
            break
    check(hit is not None, "Twisted BoseCh_4(5) root not found")
    B54 = F54.bosech_set(hit)
    check(frozenset((313 * a + 312) % 624 for a in B54) == B54, "Twisted BoseCh_4(5) 313*B+312!=B")
    res.append({"family": "BoseCh_4(5)", "twist": 11, "set": sorted(B54), "m": 313, "shift": 312})

    # Singer_5(3), m=183, twist=5 (gcd(5,728)=1)
    F36 = MatrixFieldExt(3, 1, 6, twist=5)
    hit = None
    for b in range(1, F36.M_full):
        if not F36.has_full_deg(b):
            continue
        e = F36.pows[b]
        e2 = mul_log(F36, e, e)
        e4 = mul_log(F36, e2, e2)
        e6 = mul_log(F36, e4, e2)
        if F36.add(sub_v(F36, e6, e2), F36.pows[0]) == F36.zero:
            hit = b
            break
    check(hit is not None, "Twisted Singer_5(3) root not found")
    S36 = F36.singer_set(hit)
    check(frozenset((183 * a) % 364 for a in S36) == S36, "Twisted Singer_5(3) 183*S!=S")
    res.append({"family": "Singer_5(3)", "twist": 5, "set": sorted(S36), "m": 183, "shift": 0})
    return res


def run_independent_controls():
    controls = {}

    # Negative control 1: Reducible quartic m(T) = (T^2 + 1)^2 = T^4 + 2 T^2 + 1 over F_7
    # MUST violate the irreducible extra-cubic bound (produces 7 > 6 extra cubics).
    q = 7
    inv_tab = [0] + [pow(x, q - 2, q) for x in range(1, q)]
    split2 = {((-(a + b)) % q, (a * b) % q) for a in range(q) for b in range(a, q)}
    split3 = {((-(a + b + c)) % q, (a * b + b * c + c * a) % q, (-a * b * c) % q)
              for a in range(q) for b in range(a, q) for c in range(b, q)}

    def is_split7(a3, a2, a1, a0):
        if a3 != 0:
            iv = inv_tab[a3]
            return ((a2 * iv) % q, (a1 * iv) % q, (a0 * iv) % q) in split3
        if a2 != 0:
            iv = inv_tab[a2]
            return ((a1 * iv) % q, (a0 * iv) % q) in split2
        return True

    a2, a1, a0 = 2, 0, 1
    red_ex = 0
    for f2 in range(q):
        for f1 in range(q):
            for f0 in range(q):
                if (f2, f1, f0) in split3:
                    continue
                if all(not is_split7((f2 + t) % q, (f1 + t * f2 - a2) % q,
                                     (f0 + t * f1 - a1) % q, (t * f0 - a0) % q) for t in range(q)):
                    red_ex += 1
    check(red_ex == 7 and red_ex > 6,
          f"Negative control 1 failed: reducible (T^2+1)^2 gave {red_ex}, expected 7 > 6")
    controls["neg_reducible_quartic_breaks_bound"] = red_ex

    # Negative control 2: Perturbed Singer_3(4) set breaks B_3 property
    F4 = MatrixFieldExt(2, 2, 4, twist=7)
    S = set(F4.singer_set(1))
    # Replace one nonzero element with a colliding element
    S_bad = sorted(S)
    # Find a non-member y such that replacing S_bad[-1] with y creates a 3-sum collision
    replaced = False
    for y in range(F4.M_proj):
        if y in S:
            continue
        cand = S_bad[:-1] + [y]
        sums = [sum(c) % F4.M_proj for c in itertools.combinations_with_replacement(cand, 3)]
        if len(sums) != len(set(sums)):
            replaced = True
            break
    check(replaced, "Negative control 2 failed: could not find colliding perturbation")
    controls["neg_perturbed_singer3_breaks_b3"] = True

    # Negative control 3: Non-Frobenius unit d = 3 mod 400 fails on Singer_3(7)
    F7 = MatrixFieldExt(7, 1, 4, twist=11)
    all_canons7 = {min(tuple(sorted((a - x) % 400 for a in F7.singer_set(b))) for x in F7.singer_set(b))
                   for b in range(1, 400) if F7.has_full_deg(b)}
    S7 = F7.singer_set(1)
    d3S = frozenset((3 * a) % 400 for a in S7)
    d3_canon = min(tuple(sorted((a - x) % 400 for a in d3S)) for x in d3S)
    check(d3_canon not in all_canons7, "Negative control 3 failed: d=3 accepted on Singer_3(7)")
    controls["neg_singer3_q7_rejects_d3"] = True

    return controls


def main():
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.alarm(50)
    t_start = time.time()

    report = {"script": "verify_independent.py"}

    print("=== [Independent] Method 2A: Exact Rational Symbolic Identities & Thresholds ===", flush=True)
    report["symbolic"] = verify_symbolic_identities()
    print(f"  PASS {report['symbolic']['symbolic_identities']} symbolic identities + "
          f"rigidity up to q={report['symbolic']['rigidity_checked_up_to']}", flush=True)

    print("=== [Independent] Method 2B: Direct F_q[T] Polynomial-Ring Exhaustion ===", flush=True)
    report["poly_exhaustion"] = verify_polynomial_extra_counts([3, 5, 7, 13])
    for row in report["poly_exhaustion"]:
        print(f"  PASS q={row['q']:2d}: total_irred_dep={row['irred_dep_total']:3d}, "
              f"reps={row['reps_checked']:2d}, max_extra={row['max_extra']} "
              f"(exact match with C_m, {row['time_s']}s)", flush=True)

    print("=== [Independent] Method 2C: Companion-Matrix Unreduced Checks (q=4, 7) ===", flush=True)
    report["finite_unreduced"] = verify_finite_cases_unreduced()
    for row in report["finite_unreduced"]:
        print(f"  PASS q={row['q']} (M={row['M']}, twist={row['twist']}, mod={row['mod']}): "
              f"{row['units_checked']} units checked, 0 non-Frobenius ({row['time_s']}s)", flush=True)

    print("=== [Independent] Positive Control: O'Bryant q=11 Conway Polynomial ===", flush=True)
    report["obryant_q11"] = verify_obryant_q11_conway()
    print(f"  PASS q=11 Conway match: {report['obryant_q11']}", flush=True)

    print("=== [Independent] Twisted-Generator Verification of Theorem 4 Witnesses ===", flush=True)
    report["twisted_witnesses"] = verify_witnesses_twisted_generator()
    for w in report["twisted_witnesses"]:
        print(f"  PASS {w['family']} (twist={w['twist']}): m={w['m']}, shift={w['shift']}, set={w['set']}",
              flush=True)

    print("=== [Independent] Negative Controls ===", flush=True)
    report["controls"] = run_independent_controls()
    for k, v in report["controls"].items():
        print(f"  PASS control {k}: {v}", flush=True)

    report["total_time_s"] = round(time.time() - t_start, 3)
    out_path = sys.argv[1] if len(sys.argv) > 1 else None
    if out_path:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=2)
    print(f"=== [Independent] ALL CHECKS PASSED in {report['total_time_s']}s ===", flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"INDEPENDENT VERIFICATION FAILED: {exc}", file=sys.stderr)
        sys.exit(1)
