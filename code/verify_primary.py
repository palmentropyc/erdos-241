#!/usr/bin/env python3
"""Primary verification suite for affine equivalence and multipliers of Singer_3(q, b)
and higher-order non-Frobenius multipliers (Erdos Problem #241).

Pure Python standard library implementation using explicit polynomial-basis arithmetic
in F_{p^n} = F_p[x]/(P(x)) with lexicographically first primitive polynomials.
Does not rely on `assert`; exits with non-zero status on any failed check.
"""

import itertools
import json
import math
import os
import signal
import sys
import time


class CheckFailure(RuntimeError):
    pass


def require(cond, msg):
    if not cond:
        raise CheckFailure(msg)


def _alarm_handler(signum, frame):
    raise TimeoutError("verify_primary.py exceeded time limit")


# ---------- Finite-field arithmetic over F_p[x]/(mod) ----------

def poly_mul(a, b, p, mod):
    n = len(mod) - 1
    res = [0] * (2 * n - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    res[i + j] = (res[i + j] + ai * bj) % p
    for i in range(len(res) - 1, n - 1, -1):
        c = res[i]
        if c:
            for j in range(n + 1):
                res[i - n + j] = (res[i - n + j] - c * mod[j]) % p
    return tuple(res[:n])


def poly_add(a, b, p):
    return tuple((x + y) % p for x, y in zip(a, b))


def poly_sub(a, b, p):
    return tuple((x - y) % p for x, y in zip(a, b))


def factor_primes(m):
    primes = []
    d = 2
    tmp = m
    while d * d <= tmp:
        if tmp % d == 0:
            primes.append(d)
            while tmp % d == 0:
                tmp //= d
        d += 1
    if tmp > 1:
        primes.append(tmp)
    return primes


def find_first_primitive_poly(p, n):
    """Find lexicographically first monic primitive polynomial of degree n over F_p."""
    M = p ** n - 1
    primes = factor_primes(M)
    one = (1,) + (0,) * (n - 1)
    x = (0, 1) + (0,) * (n - 2) if n >= 2 else None
    require(n >= 2, f"Expected n >= 2, got {n}")
    for coeffs in itertools.product(range(p), repeat=n):
        if coeffs[0] == 0:
            continue
        mod = list(coeffs) + [1]

        def pow_x(exp):
            res = one
            base = x
            e = exp
            while e:
                if e & 1:
                    res = poly_mul(res, base, p, mod)
                base = poly_mul(base, base, p, mod)
                e >>= 1
            return res

        if pow_x(M) != one:
            continue
        ok = True
        for r in primes:
            if pow_x(M // r) == one:
                ok = False
                break
        if ok:
            return mod
    raise CheckFailure(f"No primitive polynomial found for F_{p}^{n}")


class FiniteFieldExt:
    """F_{q^deg} over F_q where q = p^r, represented via a primitive polynomial over F_p."""

    def __init__(self, p, r, deg, mod=None):
        self.p = p
        self.r = r
        self.q = p ** r
        self.deg = deg
        self.n = r * deg
        self.M_full = self.q ** deg - 1
        self.M_proj = self.M_full // (self.q - 1)
        self.mod = mod if mod is not None else find_first_primitive_poly(p, self.n)
        self.zero = (0,) * self.n
        self.one = (1,) + (0,) * (self.n - 1)
        self.gen = (0, 1) + (0,) * (self.n - 2)

        pows = [self.one]
        cur = self.one
        for _ in range(1, self.M_full):
            cur = poly_mul(cur, self.gen, p, self.mod)
            pows.append(cur)
        require(poly_mul(cur, self.gen, p, self.mod) == self.one, "Generator order mismatch")
        self.pows = pows
        self.log_tab = {v: i for i, v in enumerate(pows)}
        require(len(self.log_tab) == self.M_full, "Generator is not primitive")

        self.Fq = [self.zero] + [pows[(i * self.M_proj) % self.M_full] for i in range(self.q - 1)]
        require(len(set(self.Fq)) == self.q, "Subfield F_q size mismatch")

    def add(self, a, b):
        return poly_add(a, b, self.p)

    def sub(self, a, b):
        return poly_sub(a, b, self.p)

    def mul(self, a, b):
        return poly_mul(a, b, self.p, self.mod)

    def has_full_degree(self, log_b):
        for j in range(1, self.deg):
            if (log_b * (self.q ** j - 1)) % self.M_full == 0:
                return False
        return True

    def singer_set(self, log_b):
        eta = self.pows[log_b % self.M_full]
        S = {0}
        for v in self.Fq:
            S.add(self.log_tab[self.add(eta, v)] % self.M_proj)
        return frozenset(S)

    def bosech_set(self, log_b):
        eta = self.pows[log_b % self.M_full]
        return frozenset(self.log_tab[self.add(eta, v)] % self.M_full for v in self.Fq)

    def hyperplane_H(self, log_b):
        require(self.deg == 4, "Hyperplane H_eta is for deg=4")
        eta = self.pows[log_b % self.M_full]
        eta2 = self.mul(eta, eta)
        H = set()
        for c0 in self.Fq:
            for c1 in self.Fq:
                t1 = self.add(c0, self.mul(c1, eta))
                for c2 in self.Fq:
                    val = self.add(t1, self.mul(c2, eta2))
                    if val != self.zero:
                        H.add(self.log_tab[val] % self.M_proj)
        return frozenset(H)


def is_bh_set(S, M, h):
    """Check directly that all unordered h-multisets from S have distinct sums mod M."""
    elems = sorted(S)
    seen = set()
    for comb in itertools.combinations_with_replacement(elems, h):
        s = sum(comb) % M
        if s in seen:
            return False
        seen.add(s)
    return True


def burnside_class_count(p, r):
    """Exact formula N(p^r) = (1/(2r)) sum_{k=0}^{2r-1} (gcd(p^k - 1, p^r + 1) - 1)."""
    q = p ** r
    total = 0
    for k in range(2 * r):
        total += math.gcd(p ** k - 1, q + 1) - 1
    require(total % (2 * r) == 0, f"Burnside sum not divisible by 2r for q={p}^{r}")
    return total // (2 * r)


# ---------- Check 1: Cubic Singer sets Singer_3(q, b) ----------

def verify_singer3_field(p, r, full_pair_brute=False):
    t0 = time.time()
    q = p ** r
    F = FiniteFieldExt(p, r, 4)
    M = F.M_proj
    frob = frozenset((p ** j) % M for j in range(4 * r))
    units = [d for d in range(1, M) if math.gcd(d, M) == 1]

    # Collect all distinct sets S_eta (all contain 0)
    all_sets = set()
    b_by_set = {}
    for b in range(1, M):
        if not F.has_full_degree(b):
            continue
        S = F.singer_set(b)
        require(len(S) == q + 1, f"q={q}, b={b}: |S|={len(S)} != {q+1}")
        all_sets.add(S)
        b_by_set.setdefault(S, b)

    require(len(all_sets) == q * (q + 1),
            f"q={q}: expected {q*(q+1)} distinct sets S_eta, got {len(all_sets)}")

    # Partition into translation classes
    seen = set()
    trans_reps = []
    for S in sorted(all_sets, key=lambda s: sorted(s)):
        if S in seen:
            continue
        trans_reps.append(S)
        trans_orbit = set()
        for c in S:
            T = frozenset((a - c) % M for a in S)
            require(T in all_sets, f"q={q}: translate not in all_sets")
            trans_orbit.add(T)
        require(len(trans_orbit) == q + 1,
                f"q={q}: translation orbit size {len(trans_orbit)} != {q+1}")
        seen.update(trans_orbit)

    require(len(trans_reps) == q, f"q={q}: expected {q} translation classes, got {len(trans_reps)}")

    # Verify B_3 property on every translation class representative
    for S in trans_reps:
        require(is_bh_set(S, M, 3), f"q={q}: Singer_3 set failed B_3 test")

    # Exhaustive check of all dilations d across all translation classes:
    # Since 0 in S and 0 in d*S, d*S + c == S_zeta implies c in S_zeta, hence d*S == S_zeta - c in all_sets.
    non_frob_hits = []
    frob_graph = {i: set() for i in range(len(trans_reps))}
    set_to_class = {}
    for idx, S in enumerate(trans_reps):
        for c in S:
            set_to_class[frozenset((a - c) % M for a in S)] = idx

    for idx, S in enumerate(trans_reps):
        # Verify q^2 is ALWAYS a multiplier (positive structural check)
        q2_mod = (q * q) % M
        S_q2 = frozenset((q2_mod * a) % M for a in S)
        require(S_q2 in set_to_class and set_to_class[S_q2] == idx,
                f"q={q}: q^2 failed to be a multiplier of class {idx}")

        for d in units:
            dS = frozenset((d * a) % M for a in S)
            if dS in all_sets:
                if d not in frob:
                    non_frob_hits.append((idx, d))
                else:
                    frob_graph[idx].add(set_to_class[dS])

    require(len(non_frob_hits) == 0,
            f"q={q}: found unexpected non-Frobenius dilations: {non_frob_hits[:5]}")

    # For small q <= 5, ALSO do a completely unreduced brute force over all (S1, d, c) in reps x units x Z/MZ
    if full_pair_brute:
        all_translates_map = {}
        for idx, S in enumerate(trans_reps):
            for c in range(M):
                all_translates_map[frozenset((a + c) % M for a in S)] = idx
        for idx, S in enumerate(trans_reps):
            for d in units:
                dS = frozenset((d * a) % M for a in S)
                if dS in all_translates_map and d not in frob:
                    raise CheckFailure(f"q={q}: unreduced brute-force found non-Frobenius d={d}")

    # Count affine equivalence classes via connected components of frob_graph
    visited = set()
    num_classes = 0
    for idx in range(len(trans_reps)):
        if idx in visited:
            continue
        num_classes += 1
        stack = [idx]
        while stack:
            u = stack.pop()
            if u in visited:
                continue
            visited.add(u)
            for v in frob_graph[u]:
                if v not in visited:
                    stack.append(v)

    expected_classes = burnside_class_count(p, r)
    require(num_classes == expected_classes,
            f"q={q}: affine class count {num_classes} != Burnside formula {expected_classes}")

    # Verify cross-ratio kappa bijection onto mu_{q+1} \ {1}
    kappa_by_class = {}
    for idx, S in enumerate(trans_reps):
        b = b_by_set[S]
        e0 = F.pows[b]
        e1 = F.pows[(b * q) % F.M_full]
        e2 = F.pows[(b * q * q) % F.M_full]
        e3 = F.pows[(b * q * q * q) % F.M_full]
        num = F.mul(F.sub(e0, e1), F.sub(e2, e3))
        den = F.mul(F.sub(e0, e3), F.sub(e2, e1))
        klog = (F.log_tab[num] - F.log_tab[den]) % F.M_full
        require(klog != 0, f"q={q}: kappa == 1")
        require((klog * (q + 1)) % F.M_full == 0, f"q={q}: kappa^(q+1) != 1")
        kappa_by_class[idx] = klog
    require(len(set(kappa_by_class.values())) == q,
            f"q={q}: kappa failed to distinguish all {q} translation classes")

    # Verify hyperplane exclusion & exact extra-point bound |X_zeta \ H_zeta|
    max_extra = 0
    for S in trans_reps:
        b = b_by_set[S]
        H = F.hyperplane_H(b)
        require(len(H) == q * q + q + 1, f"q={q}: |H| != q^2+q+1")
        S2 = frozenset((a + c) % M for a in S for c in S)
        require(S2.issubset(H), f"q={q}: 2S not subset of H")
        S3 = frozenset((a + c) % M for a in S2 for c in S)
        S3mS = frozenset((a - c) % M for a in S3 for c in S)
        require((H - S2).isdisjoint(S3mS), f"q={q}: H\\2S met 3S-S")
        X = S2 | (frozenset(range(M)) - S3mS)
        require(H.issubset(X), f"q={q}: H not subset of X")
        extra_cnt = len(X - H)
        if extra_cnt > max_extra:
            max_extra = extra_cnt

    if q % 3 != 1:
        require(max_extra == 0, f"q={q} (not 1 mod 3): expected max_extra=0, got {max_extra}")
    elif p == 2:
        require(max_extra <= q // 2, f"q={q} (char 2): expected max_extra <= {q//2}, got {max_extra}")
    else:
        hasse_bound = int((q + 1 + 2 * math.isqrt(q)) // 2) + 1  # conservative integer ceiling check below
        exact_hasse = int(math.floor((q + 1 + 2.0 * math.sqrt(q)) / 2.0))
        require(max_extra <= exact_hasse,
                f"q={q}: max_extra={max_extra} exceeded Hasse bound {exact_hasse}")
        if q == 13:
            require(max_extra <= 9, f"q=13: expected max_extra <= 9, got {max_extra}")

    dt = time.time() - t0
    return {
        "q": q, "p": p, "r": r, "M": M,
        "num_sets": len(all_sets), "trans_classes": len(trans_reps),
        "affine_classes": num_classes, "burnside": expected_classes,
        "non_frob_hits": 0, "max_extra": max_extra, "time_s": round(dt, 3)
    }


# ---------- Check 2: Theorem 3 (O'Bryant Question 3: Bruhat inversion generation) ----------

def verify_question3_bruhat():
    """Verify for (h, q) in {(2,3),(2,4),(3,3),(3,4),(3,5),(4,2),(4,3)} that Theorem 4(iv),(vi)
    plus simple inversion b == -e (mod M) generates the exact same partition of valid b
    as full Theorem 4(iv),(vi),(vii) (which is PGL_2(F_q)-orbit equivalence)."""
    results = []
    for h, p, r in [(2, 3, 1), (2, 2, 2), (3, 3, 1), (3, 2, 2), (3, 5, 1), (4, 2, 1), (4, 3, 1)]:
        q = p ** r
        F = FiniteFieldExt(p, r, h + 1)
        M = F.M_proj
        valid_b = [b for b in range(1, M) if F.has_full_degree(b)]
        b_idx = {b: i for i, b in enumerate(valid_b)}

        # Union-find 1: generated by (iv) [already mod M], (vi) [theta^b - theta^e in F_q], and inversion b == -e mod M
        par1 = list(range(len(valid_b)))

        def find(par, i):
            while par[i] != i:
                par[i] = par[par[i]]
                i = par[i]
            return i

        def union(par, i, j):
            ri, rj = find(par, i), find(par, j)
            if ri != rj:
                par[ri] = rj

        for b in valid_b:
            i = b_idx[b]
            eta = F.pows[b]
            # (vi) translation by F_q
            for v in F.Fq:
                if v == F.zero:
                    continue
                b2 = F.log_tab[F.add(eta, v)] % M
                if b2 in b_idx:
                    union(par1, i, b_idx[b2])
            # Simple inversion b == -b mod M (r=0, t=1, w=0, s=1)
            binv = (-b) % M
            require(binv in b_idx, f"Inversion left valid_b for h={h}, q={q}")
            union(par1, i, b_idx[binv])

        # Union-find 2: full PGL_2(F_q) action (= full Theorem 4(iv),(vi),(vii))
        par2 = list(range(len(valid_b)))
        # Two elements eta, zeta are in the same PGL_2-orbit iff S_eta and S_zeta are translates!
        trans_owner = {}
        for b in valid_b:
            S = F.singer_set(b)
            # canonical translate: min over all c in S of S - c
            canon = min(tuple(sorted((a - c) % M for a in S)) for c in S)
            if canon in trans_owner:
                union(par2, b_idx[b], trans_owner[canon])
            else:
                trans_owner[canon] = b_idx[b]

        # Compare partitions exactly
        part1 = {}
        part2 = {}
        for i, b in enumerate(valid_b):
            part1.setdefault(find(par1, i), set()).add(b)
            part2.setdefault(find(par2, i), set()).add(b)
        blocks1 = sorted(frozenset(s) for s in part1.values())
        blocks2 = sorted(frozenset(s) for s in part2.values())
        require(blocks1 == blocks2,
                f"Bruhat partition mismatch at h={h}, q={q}: {len(blocks1)} vs {len(blocks2)}")
        results.append({"h": h, "q": q, "valid_b": len(valid_b), "pgl2_orbits": len(blocks1)})
    return results


# ---------- Check 3: Theorem 4 (Explicit non-Frobenius multipliers) ----------

def verify_non_frobenius_witnesses():
    """Verify explicit non-Frobenius multipliers for BoseCh_4(3), BoseCh_4(5), and Singer_5(3)."""
    witnesses = []

    # 1. BoseCh_4(3): root of T^4 - T^2 - 1 over F_3, M = 80, multiplier m = 41
    F34 = FiniteFieldExt(3, 1, 4)
    M = F34.M_full
    require(M == 80, "Expected M=80")
    found_b = None
    for b in range(1, M):
        if not F34.has_full_degree(b):
            continue
        eta = F34.pows[b]
        e2 = F34.mul(eta, eta)
        e4 = F34.mul(e2, e2)
        # Check eta^4 - eta^2 - 1 == 0
        if F34.sub(F34.sub(e4, e2), F34.one) == F34.zero:
            found_b = b
            break
    require(found_b is not None, "Root of T^4 - T^2 - 1 not found in F_{3^4}")
    B = F34.bosech_set(found_b)
    require(len(B) == 3 and is_bh_set(B, M, 4), "BoseCh_4(3) witness failed B_4 check")
    m = 41
    frob = {(3 ** j) % M for j in range(4)}
    require(math.gcd(m, M) == 1 and m not in frob, "41 must be non-Frobenius unit mod 80")
    mB = frozenset((m * a + 40) % M for a in B)
    require(mB == B, f"41*B + 40 != B mod 80: {sorted(mB)} vs {sorted(B)}")
    witnesses.append({"family": "BoseCh_4(3)", "poly": "T^4-T^2-1", "M": M,
                      "set": sorted(B), "m": m, "shift": 40, "frob": sorted(frob)})

    # 2. BoseCh_4(5): root of T^4 + 2 over F_5, M = 624, multiplier m = 313
    F54 = FiniteFieldExt(5, 1, 4)
    M = F54.M_full
    require(M == 624, "Expected M=624")
    two = F54.add(F54.one, F54.one)
    found_b = None
    for b in range(1, M):
        if not F54.has_full_degree(b):
            continue
        eta = F54.pows[b]
        e2 = F54.mul(eta, eta)
        e4 = F54.mul(e2, e2)
        if F54.add(e4, two) == F54.zero:
            found_b = b
            break
    require(found_b is not None, "Root of T^4 + 2 not found in F_{5^4}")
    B = F54.bosech_set(found_b)
    require(len(B) == 5 and is_bh_set(B, M, 4), "BoseCh_4(5) witness failed B_4 check")
    m = 313
    frob = {(5 ** j) % M for j in range(4)}
    require(math.gcd(m, M) == 1 and m not in frob, "313 must be non-Frobenius unit mod 624")
    mB = frozenset((m * a + 312) % M for a in B)
    require(mB == B, f"313*B + 312 != B mod 624")
    witnesses.append({"family": "BoseCh_4(5)", "poly": "T^4+2", "M": M,
                      "set": sorted(B), "m": m, "shift": 312, "frob": sorted(frob)})

    # 3. Singer_5(3): root of T^6 - T^2 + 1 over F_3, M = 364, multiplier m = 183
    F36 = FiniteFieldExt(3, 1, 6)
    M = F36.M_proj
    require(M == 364, "Expected M=364")
    found_b = None
    for b in range(1, F36.M_full):
        if not F36.has_full_degree(b):
            continue
        eta = F36.pows[b]
        e2 = F36.mul(eta, eta)
        e4 = F36.mul(e2, e2)
        e6 = F36.mul(e4, e2)
        if F36.add(F36.sub(e6, e2), F36.one) == F36.zero:
            found_b = b
            break
    require(found_b is not None, "Root of T^6 - T^2 + 1 not found in F_{3^6}")
    S = F36.singer_set(found_b)
    require(len(S) == 4 and is_bh_set(S, M, 5), "Singer_5(3) witness failed B_5 check")
    require(all(a % 2 == 0 for a in S), "Singer_5(3) witness expected all elements even")
    m = 183
    frob = {(3 ** j) % M for j in range(6)}
    require(math.gcd(m, M) == 1 and m not in frob, "183 must be non-Frobenius unit mod 364")
    mS = frozenset((m * a) % M for a in S)
    require(mS == S, f"183*S != S mod 364")
    witnesses.append({"family": "Singer_5(3)", "poly": "T^6-T^2+1", "M": M,
                      "set": sorted(S), "m": m, "shift": 0, "frob": sorted(frob)})

    return witnesses


# ---------- Check 4: Explicit Positive & Negative Controls ----------

def run_controls():
    controls = {}

    # Positive control 1: BoseCh_3(2) (M=7) MUST detect non-Frobenius dilation d=3 (Latour Thm 1.1(b))
    F23 = FiniteFieldExt(2, 1, 3)
    M7 = F23.M_full
    all_b2 = {F23.bosech_set(b) for b in range(1, M7)}
    S1 = F23.bosech_set(1)
    d3S1 = frozenset((3 * a) % M7 for a in S1)
    matched = any(frozenset((x + c) % M7 for x in d3S1) in all_b2 for c in range(M7))
    require(matched, "Positive control failed: BoseCh_3(2) should admit non-Frobenius d=3")
    controls["pos_bosech3_q2_d3_detected"] = True

    # Negative control 1: A generic Singer_5(3) element (not all-squares norm) MUST NOT have multiplier 183
    F36 = FiniteFieldExt(3, 1, 6)
    S_gen = F36.singer_set(1)  # b=1 is a primitive root, odd log!
    require(any(a % 2 == 1 for a in S_gen), "Expected b=1 in Singer_5(3) to contain an odd element")
    has_183_shift = any(frozenset((183 * a + c) % 364 for a in S_gen) == S_gen for c in range(364))
    require(not has_183_shift, "Negative control failed: generic Singer_5(3) unexpectedly fixed by 183")
    controls["neg_singer5_q3_b1_rejects_183"] = True

    # Negative control 2: Injecting a synthetic non-Frobenius unit d=3 into Singer_3(4) MUST fail affine equivalence
    F44 = FiniteFieldExt(2, 2, 4)
    M85 = F44.M_proj
    all_s4 = {F44.singer_set(b) for b in range(1, M85) if F44.has_full_degree(b)}
    S_test = next(iter(all_s4))
    d3_S = frozenset((3 * a) % M85 for a in S_test)
    hit_d3 = any(frozenset((x + c) % M85 for x in d3_S) in all_s4 for c in range(M85))
    require(not hit_d3, "Negative control failed: d=3 unexpectedly gave an affine equivalence in Singer_3(4)")
    controls["neg_singer3_q4_rejects_d3"] = True

    # Negative control 3: B_3 checker MUST reject a colliding set
    bad_set = {0, 1, 2, 3}  # 0+3 == 1+2 => 0+0+3 == 0+1+2
    require(not is_bh_set(bad_set, 85, 3), "Negative control failed: B_3 checker accepted {0,1,2,3}")
    controls["neg_b3_checker_rejects_collision"] = True

    return controls


def main():
    signal.signal(signal.SIGALRM, _alarm_handler)
    signal.alarm(50)
    t_start = time.time()

    report = {"script": "verify_primary.py", "singer3": [], "question3_bruhat": [],
              "non_frob_witnesses": [], "controls": {}}

    # Finite cases required by Theorem 1: q = 4, 7 (and q = 13 as double-check).
    # We also verify q = 2, 3, 5, 8, 9, 11 to cross-check the entire analytic proof and Burnside formula.
    test_fields = [
        (2, 1, True),
        (3, 1, True),
        (2, 2, True),   # q = 4 (required finite case)
        (5, 1, True),
        (7, 1, False),  # q = 7 (required finite case)
        (2, 3, False),  # q = 8
        (3, 2, False),  # q = 9
        (11, 1, False), # q = 11
        (13, 1, False), # q = 13 (double-check of analytic/rigidity threshold)
    ]

    print("=== [Primary] Verifying Theorem 1 & Theorem 2 on Singer_3(q, b) ===", flush=True)
    for p, r, brute in test_fields:
        res = verify_singer3_field(p, r, full_pair_brute=brute)
        report["singer3"].append(res)
        print(f"  PASS q={res['q']:2d} (M={res['M']:4d}): sets={res['num_sets']:3d}, "
              f"trans={res['trans_classes']:2d}, affine={res['affine_classes']} "
              f"(Burnside={res['burnside']}), non_frob=0, max_extra={res['max_extra']} ({res['time_s']}s)",
              flush=True)

    print("=== [Primary] Verifying Theorem 3 (O'Bryant Question 3: Bruhat inversion) ===", flush=True)
    report["question3_bruhat"] = verify_question3_bruhat()
    for row in report["question3_bruhat"]:
        print(f"  PASS h={row['h']}, q={row['q']}: valid_b={row['valid_b']}, "
              f"PGL_2 orbits={row['pgl2_orbits']} (exact match)", flush=True)

    print("=== [Primary] Verifying Theorem 4 (Explicit non-Frobenius multipliers) ===", flush=True)
    report["non_frob_witnesses"] = verify_non_frobenius_witnesses()
    for w in report["non_frob_witnesses"]:
        print(f"  PASS {w['family']} ({w['poly']}), M={w['M']}: m={w['m']} not in {w['frob']}, "
              f"shift={w['shift']}, set={w['set']}", flush=True)

    print("=== [Primary] Running Positive & Negative Controls ===", flush=True)
    report["controls"] = run_controls()
    for k, v in report["controls"].items():
        print(f"  PASS control {k}: {v}", flush=True)

    report["total_time_s"] = round(time.time() - t_start, 3)
    out_path = sys.argv[1] if len(sys.argv) > 1 else None
    if out_path:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=2)
    print(f"=== [Primary] ALL CHECKS PASSED in {report['total_time_s']}s ===", flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"PRIMARY VERIFICATION FAILED: {exc}", file=sys.stderr)
        sys.exit(1)
