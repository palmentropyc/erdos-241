# Affine Equivalence, Multipliers, and Higher-Order Breakdown for Generalized Singer and Bose–Chowla $B_h$-Sets (Partial Result on Erdős Problem #241)

## 1. Statement and Context

Let $f(N)$ be the maximum cardinality of a $B_3$-set $A \subseteq \{1,\dots,N\}$, meaning that all unordered three-term sums $a_1 + a_2 + a_3$ with $a_1, a_2, a_3 \in A$ (repetitions allowed) are pairwise distinct. **Erdős Problem #241** asks whether $f(N) \sim N^{1/3}$ as $N \to \infty$ (and the companion Bose–Chowla conjecture asks whether the maximum size $f_h(N)$ of a $B_h$-set in $\{1,\dots,N\}$ satisfies $f_h(N) \sim N^{1/h}$ for every $h \ge 2$).

**Status of Erdős Problem #241:** The asymptotic conjecture $f(N) \sim N^{1/3}$ remains **open**. Our results below do not change the asymptotic lower or upper bounds on $f(N)$. Instead, we settle structural open problems concerning the thickest known finite-field constructions of $B_3$-sets (and $B_h$-sets), namely the generalized Singer and Bose–Chowla families introduced by O'Bryant (2024).

### What was known

1. **Asymptotic bounds on #241.** Bose and Chowla (1962) constructed $B_h$-sets yielding $f_h(N) \ge (1 - o(1))N^{1/h}$ (for $h = 3$, $f(N) \ge (1 - o(1))N^{1/3}$). Green (2001) proved $f(N) \le ((7/2)^{1/3} + o(1))N^{1/3}$; White (2024) sharpened the underlying $L^2$ autoconvolution constant $\mu_2^2$, giving $f(N) \le ((2/0.574636066)^{1/3} + o(1))N^{1/3} \approx 1.5155 N^{1/3}$, and Rechnitzer (`arXiv:2602.07292`) computed 128 rigorous digits of $\mu_2^2$.
2. **Parameterized constructions and O'Bryant's open questions.** O'Bryant (*Constructing Thick $B_h$-sets*, J. Integer Seq. 27 (2024), Art. 24.1.2; `arXiv:2308.12406`) generalized the constructions of Bose–Chowla and Singer: for an integer $h \ge 2$ and a prime power $q = p^r$ with generator $\theta$ of $\mathbb{F}_{q^d}^\times$,
   - $\operatorname{BoseCh}_h(q, b) := \{ a \in \mathbb{Z}/(q^h - 1)\mathbb{Z} : \theta^a \in \theta^b + \mathbb{F}_q \}$ (of size $q$, for $\deg_{\mathbb{F}_q}(\theta^b) = h$), and
   - $\operatorname{Singer}_h(q, b) := \{ a \in \mathbb{Z}/M\mathbb{Z} : \theta^a \in \mathbb{F}_q \theta^b + \mathbb{F}_q \}$ where $M = \frac{q^{h+1}-1}{q-1}$ (of size $q + 1$, for $\deg_{\mathbb{F}_q}(\theta^b) = h + 1$).

   Both are $B_h$-sets in their cyclic groups (O'Bryant, Theorem 3), and $\operatorname{Singer}_3(q, b)$ produces the smallest diameters among finite-field constructions for $B_3$-sets across almost all tabulated $k$ (O'Bryant, Table 2). Two subsets $A_1, A_2 \subseteq \mathbb{Z}/M\mathbb{Z}$ are *affinely equivalent* ($A_1 \sim A_2$) if $A_2 = d A_1 + c \pmod M$ for some unit $d \in (\mathbb{Z}/M\mathbb{Z})^\times$ and $c \in \mathbb{Z}/M\mathbb{Z}$; a unit $m$ with $m A + s = A \pmod M$ is a *multiplier* of $A$.

   O'Bryant (Theorem 4) proved sufficient conditions for affine equivalence: (i)–(iii) for $\operatorname{BoseCh}_h$ and (iv)–(vii) for $\operatorname{Singer}_h$:
   - (iv) $b \equiv e \pmod M$,
   - (v) $b \equiv p^i e \pmod{q^{h+1}-1}$ for some integer $i$,
   - (vi) $\theta^b - \theta^e \in \mathbb{F}_q$,
   - (vii) $r_0 \theta^b + t_0 \theta^{e+b} + w_0 \theta^e \in \mathbb{F}_q$ for some $r_0, t_0, w_0 \in \mathbb{F}_q$ with $(r_0, t_0) \neq (0, 0)$.

   In Section 7 of `arXiv:2308.12406`, O'Bryant posed:
   - **Question 2:** Are the conditions of Theorem 4 also necessary for affine equivalence (for $\operatorname{BoseCh}_h$ and for $\operatorname{Singer}_h$)? (The printed text asks whether the conditions are "necessary … sufficient?". Theorem 4 already says that they are sufficient, so we read Question 2 as a question about necessity.)
   - **Question 3:** In Theorem 4(vii), can one assume without loss of generality that $r_0 = 0$ and $t_0 = 1$?
   - **Question 4 (multiplier clause):** Generalize Halberstam and Laxton's characterization of multipliers of $\operatorname{BoseCh}_2(q, 1)$ (and Singer difference sets) to $h > 2$, and also to Singer sets.
3. **Prior work on $\operatorname{BoseCh}_3$.** Latour (`doi:10.5281/zenodo.24764084`, December 2026) settled Question 2 and the multiplier clause of Question 4 for the cubic Bose–Chowla family $\operatorname{BoseCh}_3(q, b)$ ($h = 3$, all prime powers $q \ge 3$, with $q = 2$ as an exception where all units mod $7$ occur), using completion of punctured lines in the projective plane $\mathrm{PG}(2, q)$ and Weil's bound to remove a norm factor. Latour explicitly left open both the Singer family $\operatorname{Singer}_h(q, b)$ (including $h = 3$, where $S_\eta$ is a line in $\mathrm{PG}(3, q)$ rather than a hyperplane) and Bose–Chowla sets for $h \ge 4$.
4. **Other recent #241 work.** Related cyclic/abelian $B_3$ restrictions appear in Latour (`arXiv:2612.20231`, classifying perfect $B_3$ sets and finiteness of perfect $B_{2r-1}$ sets) and in submission `iol4ls` (28 December 2026, proving $k^3 - 2N \le 12 k^{3/2}$ for cyclic $B_3$ sets). None addresses affine equivalence or multipliers of $\operatorname{Singer}_h$ or $\operatorname{BoseCh}_h$ ($h \ge 4$).

---

## 2. Main Results

Throughout, let $q = p^r$ be a prime power ($p$ prime, $r \ge 1$), $F = \mathbb{F}_q$, and for an integer $h \ge 2$ let $E = \mathbb{F}_{q^{h+1}}$, $M = \frac{q^{h+1}-1}{q-1}$, and $g$ a generator of $E^\times$. For $\eta \in E$ of algebraic degree $h + 1$ over $F$, write $W_\eta := F + F\eta \subseteq E$ and
$$S_\eta = S_\eta^{(g)} := \{ a \in \mathbb{Z}/M\mathbb{Z} : g^a \in W_\eta \setminus \{0\} \}.$$
For $h = 3$, $\eta \in \mathbb{F}_{q^4}$ has degree $4$ over $F$ if and only if $\eta \in \mathbb{F}_{q^4} \setminus \mathbb{F}_{q^2}$, and $M = (q + 1)(q^2 + 1)$.

### Theorem 1 (Complete Affine Equivalence and Multiplier Classification for $\operatorname{Singer}_3(q, b)$)
*Status: proved by hand for all $q \not\equiv 1 \pmod 3$, all $q = 2^{2k} \ge 16$, and all odd $q \equiv 1 \pmod 3$ with $q \ge 19$; completed for $q = 13$ by verifying $|X_\zeta \setminus H_\zeta| \le 9$ plus Lemma 4.3 (and independently by exhaustive unit check), and for $q \in \{4, 7\}$ by two independent exhaustive computations.*

Let $q = p^r \ge 2$ be **any** prime power, $E = \mathbb{F}_{q^4}$, $M = (q + 1)(q^2 + 1)$, $\eta, \zeta \in E \setminus \mathbb{F}_{q^2}$, $d \in (\mathbb{Z}/M\mathbb{Z})^\times$, and $c \in \mathbb{Z}/M\mathbb{Z}$. Then
$$d S_\eta + c = S_\zeta \pmod M$$
holds if and only if there exists an integer $j \in \{0, 1, \dots, 4r - 1\}$ such that
$$d \equiv p^j \pmod M \qquad \text{and} \qquad g^c W_{\eta^{p^j}} = W_\zeta.$$
In particular, with **no small-$q$ exceptions** (holding even at $q = 2$ and $q = 3$):
1. (**O'Bryant Question 2 for $\operatorname{Singer}_3$**) $S_\eta \sim S_\zeta$ if and only if $\zeta \in \mathrm{PGL}_2(F) \cdot \eta^{p^j}$ for some $j$, which is precisely the equivalence relation generated by O'Bryant's Theorem 4(iv)–(vii).
2. (**O'Bryant Question 4 for $\operatorname{Singer}_3$**) Every multiplier $m$ of $S_\eta$ is congruent to a power of $p$ modulo $M$, and $m \equiv p^j \pmod M$ occurs if and only if $\eta^{p^j} \in \mathrm{PGL}_2(F) \cdot \eta$.

### Theorem 2 (Cross-Ratio Bijection, Universal Multiplier $q^2$, and Exact Class Count for $\operatorname{Singer}_3(q, b)$)
*Status: proved completely by hand for every prime power $q = p^r \ge 2$ (using Theorem 1 for the equivalence-class count).*

Let $q = p^r \ge 2$ and let $\Omega := \mathrm{PGL}_2(\mathbb{F}_q) \backslash (\mathbb{F}_{q^4} \setminus \mathbb{F}_{q^2})$ be the set of translation classes of cubic Singer sets. Define the cross-ratio invariant
$$\kappa(\eta) := \frac{(\eta - \eta^q)(\eta^{q^2} - \eta^{q^3})}{(\eta - \eta^{q^3})(\eta^{q^2} - \eta^q)}.$$
Then:
1. $\kappa$ induces a $\operatorname{Gal}(\mathbb{F}_{q^2}/\mathbb{F}_p)$-equivariant **bijection** from $\Omega$ onto $\mu_{q+1} \setminus \{1\} = \{ u \in \mathbb{F}_{q^2}^\times : u^{q+1} = 1,\ u \neq 1 \}$. In particular, $|\Omega| = q$.
2. A power $p^k$ is a multiplier of $S_\eta$ if and only if $\kappa(\eta)^{p^k - 1} = 1$. Consequently, $q^2 = p^{2r}$ is a multiplier of **every** $\operatorname{Singer}_3(q, b)$, while $q = p^r$ is a multiplier of $S_\eta$ if and only if $q$ is odd and $\kappa(\eta) = -1$ (a unique translation class).
3. The exact number of affine equivalence classes of $\operatorname{Singer}_3(p^r, b)$ is
   $$N(p^r) = \frac{1}{2r} \sum_{k=0}^{2r-1} \Bigl(\gcd(p^k - 1,\ p^r + 1) - 1\Bigr).$$
   In particular, for every odd prime $p$, $N(p) = \frac{p + 1}{2}$ (and $N(2) = 1$), recovering O'Bryant's six classes at $p = 11$.

### Theorem 3 (Resolution of the Theorem 4(vii) Clause of O'Bryant Question 3 for All $h \ge 2$ and All Prime Powers $q \ge 2$)
*Status: proved completely by hand for all $h \ge 2$ and all prime powers $q \ge 2$.*

Let $h \ge 2$, let $q$ be any prime power, and let $M = \frac{q^{h+1}-1}{q-1}$. On the admissible parameters $\theta^b \in \mathbb{F}_{q^{h+1}}$ of degree $h + 1$ over $\mathbb{F}_q$:
1. The translation equivalence $S_{\theta^b} + c = S_{\theta^e} \pmod M$ (for some $c$) holds if and only if $\theta^e \in \mathrm{PGL}_2(\mathbb{F}_q) \cdot \theta^b$, which is equivalent to O'Bryant's Theorem 4(vii); moreover, the shift $c \bmod M$ is uniquely determined.
2. The equivalence relation generated by O'Bryant's Theorem 4(iv), (vi), and full (vii) coincides with the equivalence relation generated by Theorem 4(iv), (vi), and the **single** inversion operation $b \equiv -e \pmod M$ (the special case $r_0 = 0, t_0 = 1, w_0 = 0$, constant $1 \in \mathbb{F}_q$ of Theorem 4(vii), which corresponds to the pure translation $S_{\theta^{-b}} = S_{\theta^b} - b \pmod M$). Hence one may indeed take $r_0 = 0, t_0 = 1$ (and even $w_0 = 0$) in Theorem 4(vii) without loss of generality for every $h \ge 2$ and every prime power $q$.

### Theorem 4 (Breakdown of Frobenius-Only Multipliers for $h \ge 4$ in $\operatorname{BoseCh}_h$ and $h \ge 5$ in $\operatorname{Singer}_h$)
*Status: proved completely by hand (both the explicit counterexamples and the infinite-family Weil bound).*

Unlike $h = 2$ (Halberstam–Laxton) and $h = 3$ (Latour for $\operatorname{BoseCh}_3$, $q \ge 3$; Theorem 1 above for $\operatorname{Singer}_3$, all $q \ge 2$), the Frobenius-only multiplier property **fails** at higher $h$ in both families:
1. (**Explicit hand-proved non-Frobenius multipliers**)
   - For $\operatorname{BoseCh}_4(3, b)$ ($M_B = 80$) with $\eta$ a root of $T^4 - T^2 - 1$ over $\mathbb{F}_3$: $41 B_\eta + 40 = B_\eta \pmod{80}$, while $\gcd(41, 80) = 1$ and $41 \notin \{1, 3, 9, 27\}$.
   - For $\operatorname{BoseCh}_4(5, b)$ ($M_B = 624$) with $\eta$ a root of $T^4 + 2$ over $\mathbb{F}_5$: $313 B_\eta + 312 = B_\eta \pmod{624}$, while $\gcd(313, 624) = 1$ and $313 \notin \{1, 5, 25, 125\}$.
   - For $\operatorname{Singer}_5(3, b)$ ($M = 364$) with $\eta$ a root of $T^6 - T^2 + 1$ over $\mathbb{F}_3$: $183 S_\eta = S_\eta \pmod{364}$, while $\gcd(183, 364) = 1$ and $183 \notin \{1, 3, 9, 27, 81, 243\}$.
2. (**Infinite families of non-Frobenius multipliers**) Let $q$ be any odd prime power and let $d \ge 4$ satisfy $q^{d/2} \ge (q + 2) 2^{q-1}$.
   - If $4 \mid (q^d - 1)$ (i.e., $d$ is even or $q \equiv 1 \pmod 4$), there exists $\eta \in \mathbb{F}_{q^d}$ of degree $d$ over $\mathbb{F}_q$ such that $m = 1 + \frac{q^d - 1}{2}$ is a non-Frobenius multiplier of $B_\eta$ in $\mathbb{Z}/(q^d - 1)\mathbb{Z}$ (with shift $0$).
   - If $4 \mid M = \frac{q^d - 1}{q - 1}$ (i.e., $4 \mid d$, or $d$ is even and $q \equiv 3 \pmod 4$), there exists $\eta \in \mathbb{F}_{q^d}$ of degree $d$ over $\mathbb{F}_q$ such that $m = 1 + \frac{M}{2}$ is a non-Frobenius multiplier of $S_\eta$ in $\mathbb{Z}/M\mathbb{Z}$ (with shift $0$).
3. (**Sharpness at degree $4$**) For $d = 4$ and odd $q$, constant quadratic character on $\eta + \mathbb{F}_q$ with $\varepsilon = +1$ is impossible for every $q \ge 3$ (explaining why $\operatorname{Singer}_3(q, b)$ never has this obstruction), and with $\varepsilon = -1$ is impossible for every $q \ge 7$ (so $q = 3, 5$ are the only odd prime powers where multipliers $1 + M_B / 2$ arising from constant quadratic character occur in $\operatorname{BoseCh}_4(q, b)$).

---

## 3. Setup and Proof of Theorem 3

### Lemma 3.0 (Generator independence and translation criterion)
Let $h \ge 2$, $q = p^r$, $F = \mathbb{F}_q$, $E = \mathbb{F}_{q^{h+1}}$, and $M = \frac{q^{h+1}-1}{q-1}$. Let $\mathcal{D}_{h+1} \subset E$ be the set of elements of degree $h + 1$ over $F$.
1. If $g' = g^s$ is another generator of $E^\times$ ($\gcd(s, q^{h+1}-1) = 1$), then $S_\eta^{(g')} = s^{-1} S_\eta^{(g)} \pmod M$, and $d S_\eta^{(g')} + c = S_\zeta^{(g')} \iff d S_\eta^{(g)} + sc = S_\zeta^{(g)}$ (with $(g')^c = g^{sc}$). Thus neither Theorem 1 nor Theorem 3 depends on the choice of generator $g$.
2. Since $F^\times = \langle g^M \rangle$, for any $\eta, \zeta \in \mathcal{D}_{h+1}$, unit $d \bmod M$, and $c \in \mathbb{Z}/M\mathbb{Z}$,
   $$d S_\eta + c = S_\zeta \pmod M \iff \forall w \in W_\eta \setminus \{0\},\ g^c w^d \in W_\zeta \setminus \{0\},$$
   where $w^d \bmod F^\times$ is well-defined because $(\lambda w)^d = \lambda^d w^d \in F^\times w^d$ for all $\lambda \in F^\times$ and any integer representative of $d \bmod M$.
3. In particular, for $d = 1$ (pure translations), $S_\eta + c = S_\zeta \pmod M \iff g^c W_\eta = W_\zeta$.

*Proof.* Immediate from the bijection $a \bmod M \leftrightarrow [g^a] \in \mathbb{P}(E) = E^\times / F^\times$ and $|S_\eta| = |S_\zeta| = q + 1$. Note that $0 \in S_\eta$ because $1 = g^0 \in W_\eta \setminus \{0\}$. $\square$

### Proof of Theorem 3
1. **$\mathrm{PGL}_2(F)$ preserves $\mathcal{D}_{h+1}$ and equals translation equivalence.**
   If $\eta \in \mathcal{D}_{h+1}$ and $A = \begin{pmatrix} a & b \\ c_0 & d_0 \end{pmatrix} \in \mathrm{GL}_2(F)$, then $c_0 \eta + d_0 \neq 0$ (as $\eta \notin F$ and $(c_0, d_0) \neq (0, 0)$). Putting $\zeta = \frac{a\eta + b}{c_0\eta + d_0}$, we have $\zeta \in F(\eta)$ and conversely $\eta = \frac{d_0 \zeta - b}{-c_0 \zeta + a} \in F(\zeta)$, so $F(\zeta) = F(\eta)$ and $\zeta \in \mathcal{D}_{h+1}$.

   Suppose $S_\eta + c = S_\zeta \pmod M$, so $\gamma W_\eta = W_\zeta$ with $\gamma = g^c \in E^\times$. Since $1, \eta \in W_\eta$, we can write $\gamma = u_0 + v_0 \zeta$ and $\gamma \eta = u_1 + v_1 \zeta$ with $u_i, v_i \in F$. Because multiplication by $\gamma$ is an $F$-linear bijection $W_\eta \to W_\zeta$, the basis $\{1, \eta\}$ maps to the basis $\{u_0 + v_0 \zeta, u_1 + v_1 \zeta\}$ of $W_\zeta$, so $u_0 v_1 - u_1 v_0 \neq 0$. Eliminating $\gamma$ yields $(u_0 + v_0 \zeta)\eta = u_1 + v_1 \zeta$, i.e. $u_0 \eta + v_0 \eta \zeta - v_1 \zeta = u_1 \in F$ with $(u_0, v_0) \neq (0, 0)$ (O'Bryant Theorem 4(vii)), and $\eta = \frac{v_1 \zeta + u_1}{v_0 \zeta + u_0} \in \mathrm{PGL}_2(F) \cdot \zeta$, hence $\zeta \in \mathrm{PGL}_2(F) \cdot \eta$.

   Conversely, if $\zeta = \frac{a\eta + b}{c_0 \eta + d_0}$ with $a d_0 - b c_0 \neq 0$ in $F$, put $\gamma := (c_0 \eta + d_0)^{-1} \in E^\times$. Then $\gamma(c_0 \eta + d_0) = 1 \in W_\zeta$ and $\gamma(a\eta + b) = \zeta \in W_\zeta$. Since $\{c_0 \eta + d_0, a\eta + b\}$ spans $W_\eta$, we have $\gamma W_\eta = W_\zeta$, so $S_\eta + c = S_\zeta \pmod M$ for $c = \log_g(\gamma) \bmod M$.

   To see that $c \bmod M$ is unique: if $\gamma_1 W_\eta = \gamma_2 W_\eta$, then $\alpha := \gamma_1 \gamma_2^{-1}$ satisfies $\alpha W_\eta = W_\eta$. Then $\alpha = \alpha \cdot 1 = u \eta + v$ ($u, v \in F$) and $\alpha \eta = u \eta^2 + v \eta \in F + F\eta$. Since $\deg_F(\eta) = h + 1 \ge 3$, the elements $1, \eta, \eta^2$ are $F$-linearly independent, forcing $u = 0$ and $\alpha = v \in F^\times$, i.e. $\log_g(\gamma_1) \equiv \log_g(\gamma_2) \pmod M$.

2. **Bruhat generation (O'Bryant Question 3).**
   In $\mathrm{PGL}_2(F)$, every element $\eta \mapsto \frac{a\eta + b}{c_0\eta + d_0}$ ($a d_0 - b c_0 \neq 0$) decomposes as:
   - if $c_0 = 0$: $\eta \mapsto (a/d_0)\eta + (b/d_0)$ (a scaling in $F^\times$, i.e. Theorem 4(iv), followed by a translation in $F$, i.e. Theorem 4(vi));
   - if $c_0 \neq 0$:
     $$\frac{a\eta + b}{c_0\eta + d_0} = \frac{a}{c_0} + \frac{b c_0 - a d_0}{c_0^2} \cdot \left(\eta + \frac{d_0}{c_0}\right)^{-1},$$
     which is a translation $\eta \mapsto \eta_1 = \eta + d_0/c_0$ (Theorem 4(vi)), followed by inversion $\eta_1 \mapsto \eta_2 = \eta_1^{-1}$, followed by scaling by $(b c_0 - a d_0)/c_0^2 \in F^\times$ (Theorem 4(iv)) and translation by $a/c_0 \in F$ (Theorem 4(vi)).

   Every intermediate element lies in $\mathcal{D}_{h+1}$. Writing $\eta_1 = \theta^e$ and $\eta_2 = \theta^b$, the inversion $\eta_2 = \eta_1^{-1}$ reads $\theta^{e+b} = 1 \in F$, which is both $b \equiv -e \pmod M$ and the special case $(r_0, t_0, w_0) = (0, 1, 0)$ (with constant $1 \in F$) of Theorem 4(vii); directly, $\theta^a \in F \theta^{-e} + F \iff \theta^{a+e} \in F + F \theta^e$, so $S_{\theta^{-e}} = S_{\theta^e} - e \pmod M$.

   Finally, the Frobenius map $\varphi_j(x) = x^{p^j}$ satisfies $\varphi_j(A \cdot \eta) = A^{(p^j)} \cdot \varphi_j(\eta)$ for every $A \in \mathrm{PGL}_2(F)$, so $\mathrm{PGL}_2(F)$ is normalized by $\operatorname{Gal}(E/\mathbb{F}_p)$. Hence the full equivalence relation generated by Theorem 4(iv)–(vii) is precisely $\zeta \in \mathrm{PGL}_2(F) \cdot \eta^{p^j}$ for some $j$, and is already generated by (iv), (v), (vi), and $b \equiv -e \pmod M$. $\square$

---

## 4. Proof of Theorem 1

Throughout this section, $h = 3$, $q = p^r \ge 2$, $F = \mathbb{F}_q$, $E = \mathbb{F}_{q^4}$, $M = (q+1)(q^2+1)$, and $G := \mathbb{Z}/M\mathbb{Z} \cong E^\times / F^\times = \mathrm{PG}(3, q)$ via $a \leftrightarrow [g^a]$.

The "if" direction of Theorem 1 follows from Lemma 3.0: if $d \equiv p^j \pmod M$ and $g^c W_{\eta^{p^j}} = W_\zeta$, then $d S_\eta + c = S_{\eta^{p^j}} + c = S_\zeta \pmod M$. For the "only if" direction, assume $d S_\eta + c = S_\zeta \pmod M$ with $\gcd(d, M) = 1$; by Lemma 3.0(3) it suffices to prove $d \equiv p^j \pmod M$ for some $j$.

### Lemma 4.1 (Hyperplane exclusion)
For any $\eta \in E \setminus \mathbb{F}_{q^2}$, define the projective hyperplane
$$H_\eta := \bigl\{ a \in G : g^a \in (F + F\eta + F\eta^2) \setminus \{0\} \bigr\}.$$
Then:
1. $|H_\eta| = q^2 + q + 1$, $H_\eta$ has trivial stabilizer in $G$, the $M$ translates $H_\eta + t$ ($t \in G$) are all $M$ hyperplanes of $\mathrm{PG}(3, q)$, and $H_\eta$ is a $(M, q^2 + q + 1, q + 1)$ Singer difference set in $G$.
2. $2 S_\eta \subseteq H_\eta$ and $H_\eta \cap \bigl((3 S_\eta - S_\eta) \setminus 2 S_\eta\bigr) = \emptyset$. Consequently, defining the additively invariant set
   $$X_\eta := (2 S_\eta) \cup \bigl(G \setminus (3 S_\eta - S_\eta)\bigr),$$
   we have $2 S_\eta \subseteq H_\eta \subseteq X_\eta$.

*Proof.* (1) Since $\eta \notin \mathbb{F}_{q^2}$, the elements $1, \eta, \eta^2, \eta^3$ form an $F$-basis of $E$, so $V_\eta := F + F\eta + F\eta^2$ has $F$-dimension $3$ and $|H_\eta| = \frac{q^3-1}{q-1} = q^2 + q + 1$. If $\alpha \in E^\times \setminus F^\times$ satisfied $\alpha V_\eta = V_\eta$, then $V_\eta$ would be a vector space over $F[\alpha]$, whose degree $[F[\alpha] : F]$ divides $4$ and is $> 1$ (so $2$ or $4$), contradicting $2 \nmid 3 = \dim_F V_\eta$. Thus $H_\eta$ has trivial stabilizer in $G$, its $M$ translates are distinct, and since $\mathrm{PG}(3, q)$ has $M = (q+1)(q^2+1)$ hyperplanes, these translates exhaust all hyperplanes. Any two distinct hyperplanes of $\mathrm{PG}(3, q)$ intersect in a projective line of $q + 1$ points, so $H_\eta$ is a $(M, q^2 + q + 1, q + 1)$ difference set.

(2) Any element of $2 S_\eta$ corresponds to $[(u_1 \eta + v_1)(u_2 \eta + v_2)] \in \mathbb{P}(V_\eta) = H_\eta$, so $2 S_\eta \subseteq H_\eta$. Now suppose $x \in H_\eta \setminus 2 S_\eta$. Then $x = [Q(\eta)]$ for a quadratic polynomial $Q(T) \in F[T]$ that is **irreducible** over $F$ (every nonzero polynomial of degree $\le 2$ that is not an irreducible quadratic factors into at most two linear factors over $F$, hence yields a point in $2 S_\eta$). If $x \in 3 S_\eta - S_\eta$, then there exist nonzero polynomials $L_0, L_1, L_2, L_3 \in F[T]$ of degree $\le 1$ and $\lambda \in F^\times$ such that
$$Q(\eta) L_0(\eta) = \lambda L_1(\eta) L_2(\eta) L_3(\eta) \qquad \text{in } E.$$
Both sides are polynomials in $\eta$ of degree $\le 3$ over $F$. Because $\{1, \eta, \eta^2, \eta^3\}$ is $F$-linearly independent, this implies the polynomial identity $Q(T) L_0(T) = \lambda L_1(T) L_2(T) L_3(T)$ in $F[T]$, contradicting unique factorization in $F[T]$ since $Q(T)$ is irreducible of degree $2$. Hence $x \notin 3 S_\eta - S_\eta$, so $H_\eta \subseteq X_\eta$. $\square$

### Lemma 4.2 (Exact extra-point bound via bidegree-$(2, 2)$ curves and the apolar conic)
For every prime power $q = p^r \ge 2$ and every $\zeta \in E \setminus \mathbb{F}_{q^2}$:
- (a) If $q \not\equiv 1 \pmod 3$, then $|X_\zeta \setminus H_\zeta| = 0$ (i.e., $X_\zeta = H_\zeta$).
- (b) If $q = 2^{2k} \equiv 1 \pmod 3$, then $|X_\zeta \setminus H_\zeta| \le q / 2$.
- (c) If $q \equiv 1 \pmod 3$ and $p \ge 5$, then $|X_\zeta \setminus H_\zeta| \le \left\lfloor \frac{q + 1 + 2\sqrt{q}}{2} \right\rfloor$.

*Proof.* Let $m(T) = T^4 + a_3 T^3 + a_2 T^2 + a_1 T + a_0 \in F[T]$ be the minimal polynomial of $\zeta$ over $F$ (monic, irreducible of degree $4$). Each element $P \in G \setminus H_\zeta$ is uniquely represented as $P = [f(\zeta)]$ for a monic cubic $f(T) = T^3 + f_2 T^2 + f_1 T + f_0 \in F[T]$. Put $N(T) := m(T) - T f(T) \in F[T]$; since $m$ and $T f$ are both monic of degree $4$, $\deg N \le 3$, and $\gcd(N, f) = \gcd(m, f) = 1$ because $m$ is irreducible of degree $4$.

For each $t \in F$, put $g_t(T) := (T + t) f(T) - m(T) = t f(T) - N(T)$ (of degree $\le 3$ and nonzero since $m$ is irreducible), and put $g_\infty(T) := f(T)$. Notice that $P \in 3 S_\zeta - S_\zeta$ holds if and only if either $f(\zeta) \in 3 S_\zeta$ (i.e., $g_\infty(T) = f(T)$ splits completely into linear factors over $F$) or for some $t \in F$, $(\zeta + t) f(\zeta) = g_t(\zeta) \in 3 S_\zeta$ (since $\deg g_t \le 3 < 4$, this holds iff $g_t(T)$ splits completely into linear factors over $F$, including the cases $\deg g_t \le 1$, which always split, and $\deg g_t = 2$, which corresponds to multiplying by $1 \in W_\zeta$ and two linear factors).

Consider the degree-$3$ morphism $\phi := [\tilde{N} : \tilde{f}] : \mathbb{P}^1 \to \mathbb{P}^1$, where $\tilde{N}(X_0, X_1)$ and $\tilde{f}(X_0, X_1)$ are the degree-$3$ homogenizations of $N$ and $f$. Since $\gcd(N, f) = 1$ and $\tilde{f}(1, 0) = 1 \neq 0$, $\tilde{N}$ and $\tilde{f}$ share no root on $\mathbb{P}^1(\overline{F})$. For every $t \in \mathbb{P}^1(F)$, the pullback divisor $\phi^*(t)$ on $\mathbb{P}^1$ consists precisely of the roots of $g_t$ in $\mathbb{P}^1(\overline{F})$ (with $\infty$ appearing with multiplicity $3 - \deg g_t$). Thus:
$$P \in X_\zeta \setminus H_\zeta \iff \text{for every } t \in \mathbb{P}^1(F),\ \phi^*(t) \text{ does not consist of three } F\text{-rational points (with multiplicity)}.$$
In particular, if $P \in X_\zeta \setminus H_\zeta$, then $\phi$ must be **separable**: in characteristic $3$, an inseparable degree-$3$ morphism $\phi = N/f$ would have $f(T) = T^3 + c = (T + c^{q/3})^3$, which splits completely over $F$, contradicting $P \notin 3 S_\zeta$; in characteristics $p \neq 3$, $p \nmid 3$ so $\phi$ is automatically separable.

Define the symmetric bihomogeneous polynomial of bidegree $(2, 2)$ on $\mathbb{P}^1 \times \mathbb{P}^1$:
$$\tilde{F}(X_0, X_1; Y_0, Y_1) := \frac{\tilde{N}(X_0, X_1) \tilde{f}(Y_0, Y_1) - \tilde{N}(Y_0, Y_1) \tilde{f}(X_0, X_1)}{X_0 Y_1 - X_1 Y_0},$$
and let $\overline{\mathcal{C}} := \{\tilde{F} = 0\} \subseteq \mathbb{P}^1 \times \mathbb{P}^1$. We claim that $P \in X_\zeta \setminus H_\zeta \implies \overline{\mathcal{C}}(F) = \emptyset$. Indeed, if $(x, y) \in \overline{\mathcal{C}}(F)$ with $x \neq y$, then $t := \phi(x) = \phi(y) \in \mathbb{P}^1(F)$ has at least two distinct $F$-rational points in $\phi^*(t)$, forcing the third point of the $F$-rational degree-$3$ divisor $\phi^*(t)$ to lie in $\mathbb{P}^1(F)$ as well; if $(x, x) \in \overline{\mathcal{C}}(F)$, then $x \in \mathbb{P}^1(F)$ is a ramification point of $\phi$ (multiplicity $\ge 2$ in $\phi^*(\phi(x))$), again forcing all three points of $\phi^*(\phi(x))$ to lie in $\mathbb{P}^1(F)$. Either way $P \in 3 S_\zeta - S_\zeta$.

Now assume $\overline{\mathcal{C}}(F) = \emptyset$ and factor $\tilde{F}$ over $\overline{F}$:
- $\tilde{F}$ cannot have a factor of bidegree $(1, 0)$ or $(0, 1)$, for a linear factor vanishing at $X = x_0$ would make $\tilde{N}(x_0)\tilde{f}(Y) - \tilde{N}(Y)\tilde{f}(x_0) \equiv 0$, contradicting $\gcd(\tilde{N}, \tilde{f}) = 1$.
- $\tilde{F}$ is squarefree over $\overline{F}$: because $\phi$ is separable of degree $3$, a generic fiber $\phi^{-1}(t)$ consists of $3$ distinct points $\{x, y_1, y_2\}$, so for generic $x$ the equation $\tilde{F}(x, y) = 0$ has $2$ distinct roots $y_1, y_2$.
- **Case 1: $\tilde{F}$ is irreducible over $\overline{F}$.** A curve of bidegree $(2, 2)$ in $\mathbb{P}^1 \times \mathbb{P}^1$ has arithmetic genus $p_a = (2-1)(2-1) = 1$, so its normalization $\widetilde{\mathcal{C}}$ is a smooth geometrically irreducible curve over $F$ of genus $g \in \{0, 1\}$. If $g = 0$, then $\#\widetilde{\mathcal{C}}(F) = q + 1 \ge 3$ (every smooth conic over a finite field has an $F$-point); if $g = 1$, the Hasse–Weil bound gives $\#\widetilde{\mathcal{C}}(F) \ge q + 1 - 2\sqrt{q} = (\sqrt{q} - 1)^2 > 0$ for every $q \ge 2$. Since the normalization morphism $\widetilde{\mathcal{C}} \to \overline{\mathcal{C}}$ is defined over $F$, $\overline{\mathcal{C}}(F) \neq \emptyset$, a contradiction.
- **Case 2: $\tilde{F} = A \cdot B$ with two distinct irreducible factors $A, B$ of bidegree $(1, 1)$ over $\overline{F}$.** Each bidegree-$(1, 1)$ component without $(1,0)$ or $(0,1)$ factors is the graph of a Möbius transformation $\sigma_i \in \mathrm{PGL}_2(\overline{F})$ satisfying $\phi \circ \sigma_i = \phi$. For generic $x$, the fiber $\phi^{-1}(\phi(x))$ is $\{x, \sigma_1(x), \sigma_2(x)\}$; symmetry of $\tilde{F}$ forces $\sigma_2 = \sigma_1^{-1}$ (an involution $\sigma_1 = \sigma_1^{-1}$ would have to fix the third point $\sigma_2(x)$ generically, making $\sigma_1 = \mathrm{id}$, impossible), so $\sigma_1$ has exact order $3$ in $\mathrm{PGL}_2(\overline{F})$.
  - If $A$ and $B$ are defined over $F$, then $\sigma_1 \in \mathrm{PGL}_2(F)$, giving $q + 1$ points $(x, \sigma_1(x)) \in \overline{\mathcal{C}}(F)$, contradiction.
  - Hence $A, B$ are swapped by $\operatorname{Frob}_q$, so $\sigma_1^{(q)} = \sigma_1^{-1}$.
  - If $p = 3$, every order-$3$ element of $\mathrm{PGL}_2(\overline{F})$ is conjugate to $z \mapsto z + 1$ and has a **unique** fixed point $\alpha \in \mathbb{P}^1(\overline{F})$. Since $\sigma_1^{(q)} = \sigma_1^{-1}$ shares the same unique fixed point, $\alpha^q = \alpha \in \mathbb{P}^1(F)$, giving $(\alpha, \alpha) \in \overline{\mathcal{C}}(F)$, contradiction!
  - If $p \neq 3$, $\sigma_1$ has two distinct fixed points $\{\alpha, \beta\} \subset \mathbb{P}^1(\overline{F})$, and in the coordinate $u = \frac{x - \alpha}{x - \beta}$ acts by $u \mapsto \omega u$ where $\omega^2 + \omega + 1 = 0$. Neither fixed point can lie in $\mathbb{P}^1(F)$ (else $(\alpha, \alpha) \in \overline{\mathcal{C}}(F)$), so $\operatorname{Frob}_q$ swaps them: $\alpha \in \mathbb{F}_{q^2} \setminus F$ and $\beta = \alpha^q$. Applying $\operatorname{Frob}_q$ to $\frac{\sigma_1(x) - \alpha}{\sigma_1(x) - \alpha^q} = \omega \frac{x - \alpha}{x - \alpha^q}$ gives $\frac{\sigma_1^{(q)}(x) - \alpha^q}{\sigma_1^{(q)}(x) - \alpha} = \omega^q \frac{x - \alpha^q}{x - \alpha}$, i.e. $\sigma_1^{(q)}(u) = \omega^{-q} u$. Requiring $\sigma_1^{(q)} = \sigma_1^{-1}$ (which sends $u \mapsto \omega^{-1} u$) forces $\omega^q = \omega$, hence $\omega \in F$, hence **$q \equiv 1 \pmod 3$**.

This already proves **(a)**: for every $q \not\equiv 1 \pmod 3$, no $P \in X_\zeta \setminus H_\zeta$ can exist.

Now suppose $q \equiv 1 \pmod 3$ (so $p \neq 3$) and $P = [f(\zeta)] \in X_\zeta \setminus H_\zeta$, giving a conjugate pair $\{\alpha, \alpha^q\} \subset \mathbb{F}_{q^2} \setminus F$ fixed by $\sigma_1$. Since $\phi \circ \sigma_1 = \phi$ and $\sigma_1$ has order $3$, both $\alpha$ and $\alpha^q$ are total ramification points of $\phi$ (ramification index $3$). Put $t_\alpha := \phi(\alpha) \in \mathbb{P}^1(\mathbb{F}_{q^2})$. We cannot have $t_\alpha \in \mathbb{P}^1(F)$ (including $t_\alpha = \infty$): otherwise $t_\alpha^q = t_\alpha$, so $\phi^*(t_\alpha)$ would contain both $3(\alpha)$ and $3(\alpha^q)$, contradicting $\deg \phi = 3$. Hence $t_\alpha \in \mathbb{F}_{q^2} \setminus F$, so $t_\alpha \neq t_\alpha^q$ and there exists $\lambda \in \mathbb{F}_{q^2}^\times$ with
$$(T + t_\alpha) f(T) - m(T) = \lambda (T - \alpha)^3, \qquad (T + t_\alpha^q) f(T) - m(T) = \lambda^q (T - \alpha^q)^3.$$
Subtracting gives $(t_\alpha - t_\alpha^q) f(T) = \lambda (T - \alpha)^3 - \lambda^q (T - \alpha^q)^3$. Comparing leading coefficients of the monic cubic $f(T)$ yields $\lambda - \lambda^q = t_\alpha - t_\alpha^q \neq 0$, and substituting $f(T)$ back yields
$$m(T) = A(T)(T - \alpha)^3 + A^q(T)(T - \alpha^q)^3, \qquad A(T) := \frac{\lambda}{\lambda - \lambda^q}(T + t_\alpha^q).$$
First, **$\{\alpha, \alpha^q\}$ uniquely determines $f(T)$**: the four polynomials $(T-\alpha)^3, T(T-\alpha)^3, (T-\alpha^q)^3, T(T-\alpha^q)^3$ are linearly independent over $\mathbb{F}_{q^2}$ (if $P_1(T)(T-\alpha)^3 + P_2(T)(T-\alpha^q)^3 = 0$ with $\deg P_i \le 1$, then $(T-\alpha)^3 \mid P_2(T)$ forces $P_1 = P_2 = 0$), so $m(T)$ uniquely determines $A(T)$ (hence $\frac{\lambda}{\lambda - \lambda^q}$, its conjugate, and $f(T)$).

Second, homogenizing $M(X, Y) := X^4 + a_3 X^3 Y + a_2 X^2 Y^2 + a_1 X Y^3 + a_0 Y^4$ and substituting $X = \alpha^q u - \alpha$, $Y = u - 1$ gives $X - \alpha Y = (\alpha^q - \alpha) u$ and $X - \alpha^q Y = \alpha^q - \alpha$. Thus $A(T)(T-\alpha)^3$ contributes only $u^4, u^3$ and $A^q(T)(T-\alpha^q)^3$ contributes only $u^1, u^0$, so the coefficient of $u^2$ in $M(\alpha^q u - \alpha, u - 1)$ must vanish! Direct expansion (in $\mathbb{Z}[a_0,a_1,a_2,a_3,\alpha,\alpha^q]$) expresses this $u^2$-coefficient in terms of $s := \alpha + \alpha^q \in F$ and $r := \alpha \alpha^q \in F$ as:
$$C_m(s, r) := 6 r^2 + 3 a_3 r s + a_2 (s^2 + 2 r) + 3 a_1 s + 6 a_0 = 0.$$
Notice that the unordered pair $\{\alpha, \alpha^q\} \subset \mathbb{F}_{q^2} \setminus F$ is in bijection with the pair $(s, r) \in F^2$ such that $T^2 - s T + r$ is irreducible over $F$. Therefore $|X_\zeta \setminus H_\zeta|$ is at most the number of $(s, r) \in F^2$ satisfying $C_m(s, r) = 0$ with $T^2 - s T + r$ irreducible over $F$.

- **Proof of (b) ($p = 2$, $q = 2^{2k} \equiv 1 \pmod 3$).** Modulo $2$, $C_m(s, r) = 0$ simplifies to $s(a_3 r + a_2 s + a_1) = 0$. Since $\alpha \neq \alpha^q$, $s = \alpha + \alpha^q \neq 0$, so $a_3 r + a_2 s + a_1 = 0$. We cannot have $a_3 = a_2 = a_1 = 0$ (else $m(T) = T^4 + a_0 = (T + a_0^{q/4})^4$ is reducible).
  - If $a_3 = a_2 = 0, a_1 \neq 0$: no solutions ($0 \le q/2$).
  - If $a_3 = 0, a_2 \neq 0$: $s = a_1 / a_2$ is fixed (if $a_1 = 0$, $s = 0$, no solutions); $T^2 + s T + r$ is irreducible over $F$ iff $\operatorname{Tr}_{F/\mathbb{F}_2}(r / s^2) = 1$, which holds for exactly $q/2$ values of $r \in F$.
  - If $a_3 \neq 0$: $r = (a_2 s + a_1)/a_3$. Setting $u := s^{-1} \in F^\times$ and using $\operatorname{Tr}_{F/\mathbb{F}_2}(z^2) = \operatorname{Tr}_{F/\mathbb{F}_2}(z)$, we have
    $$\operatorname{Tr}_{F/\mathbb{F}_2}\!\left(\frac{r}{s^2}\right) = \operatorname{Tr}_{F/\mathbb{F}_2}\!\left(\frac{a_2}{a_3} u + \frac{a_1}{a_3} u^2\right) = \operatorname{Tr}_{F/\mathbb{F}_2}\!\left(\left(\frac{a_2}{a_3} + \left(\frac{a_1}{a_3}\right)^{q/2}\right) u\right).$$
    This linear functional on $F$ takes the value $1$ on either $0$ or $q/2$ elements of $F^\times$.
  In every subcase, $|X_\zeta \setminus H_\zeta| \le q / 2$.

- **Proof of (c) ($p \ge 5$, $q \equiv 1 \pmod 3$).** Replacing $\zeta$ by $\zeta + a_3/4$ preserves $W_\zeta$, $S_\zeta$, $H_\zeta$, and $X_\zeta$, so without loss of generality $a_3 = 0$ and $m(T) = T^4 + a_2 T^2 + a_1 T + a_0$. Then $C_m$ becomes
  $$C_m(s, r) = 6 r^2 + 2 a_2 r + a_2 s^2 + 3 a_1 s + 6 a_0 = 0,$$
  and $T^2 - s T + r$ is irreducible over $F$ iff $s^2 - 4 r$ is a non-square in $F^\times$.
  The symmetric matrix of the projective conic $\overline{C}_m \subset \mathbb{P}^2_{[s:r:z]}$ has determinant
  $$\det \begin{pmatrix} a_2 & 0 & \frac{3}{2} a_1 \\ 0 & 6 & a_2 \\ \frac{3}{2} a_1 & a_2 & 6 a_0 \end{pmatrix} = -\frac{J_3}{2}, \qquad J_3 := 2 a_2^3 - 72 a_0 a_2 + 27 a_1^2.$$
  - **Subcase (c1): $J_3 = 0$ (degenerate conic).** If $a_2 = 0$, then $27 a_1^2 = 0 \implies a_1 = 0$, so $m(T) = T^4 + a_0$ and $C_m$ is $6(r^2 + a_0) = 0$; since $m$ is irreducible, $-a_0$ cannot be a square in $F$ (else $T^4 + a_0 = (T^2 - \sqrt{-a_0})(T^2 + \sqrt{-a_0})$), so $C_m(F) = \emptyset$. If $a_2 \neq 0$, the exact algebraic identity
    $$\left(T^2 + \frac{a_2}{6}\right)^2 - \left(-\frac{2 a_2}{3}\right)\left(T + \frac{3 a_1}{4 a_2}\right)^2 = m(T) + \frac{J_3}{72 a_2} = m(T)$$
    shows that $-\frac{2 a_2}{3} = \frac{-6 a_2}{9}$ cannot be a square in $F$, else $m(T)$ factors into two quadratics over $F$. Hence $-6 a_2$ is a non-square in $F$, so the quadratic part $6 r^2 + a_2 s^2$ of $C_m$ is anisotropic over $F$: the degenerate conic $C_m$ splits into two $\mathbb{F}_{q^2}$-conjugate lines meeting at a unique $F$-point, giving $\# C_m(F) \le 1 \le \lfloor (q+1+2\sqrt{q})/2 \rfloor$.
  - **Subcase (c2): $J_3 \neq 0$ (smooth conic).** Then $\overline{C}_m \cong \mathbb{P}^1_F$ is a smooth projective conic over $F$. Fix a non-square $\delta \in F^\times$. Notice the exact identity
    $$C_m\!\left(s, \frac{s^2}{4}\right) = \frac{3}{8} s^4 + \frac{3}{2} a_2 s^2 + 3 a_1 s + 6 a_0 = 6\, m\!\left(\frac{s}{2}\right).$$
    Because $m(T)$ is irreducible of degree $4$ over $F$, it has $4$ distinct roots $\eta_1, \dots, \eta_4 \in \overline{F} \setminus F$.
    - If $a_2 \neq 0$, at $z = 0$ the conic $\overline{C}_m$ meets the line at infinity in two distinct points $Q_\infty, Q'_\infty$ where $6 r^2 + a_2 s^2 = 0$ (both having $s \neq 0$), so the rational function $h := (s^2 - 4 r z) / z^2$ on $\overline{C}_m \cong \mathbb{P}^1$ has divisor $\operatorname{div}(h) = P_1 + P_2 + P_3 + P_4 - 2 Q_\infty - 2 Q'_\infty$, where $P_i = [2\eta_i : \eta_i^2 : 1]$ are four distinct points. Thus $h$ has odd valuation at exactly four points of $\overline{C}_m$.
    - If $a_2 = 0$, then $J_3 = 27 a_1^2 \neq 0 \implies a_1 \neq 0$, and $C_m$ is parameterized by $s = -\frac{2(r^2 + a_0)}{a_1}$ ($r \in \mathbb{A}^1$), giving
      $$s^2 - 4 r = \frac{4}{a_1^2} P(r), \qquad P(r) := r^4 + 2 a_0 r^2 - a_1^2 r + a_0^2.$$
      The roots of $P(r)$ are $\eta_1^2, \dots, \eta_4^2$, which are pairwise distinct (if $\eta_i = -\eta_j$, then $0 = m(\eta_i) - m(-\eta_i) = 2 a_1 \eta_i$, contradicting $a_1 \neq 0$ and $\eta_i \neq 0$).
    In both cases, the smooth projective model $E_{\text{cov}}$ of the double cover $y^2 = \delta (s^2 - 4 r)$ of $\overline{C}_m \cong \mathbb{P}^1$ is ramified at exactly $4$ points over $\overline{F}$, so by Riemann–Hurwitz it is a smooth geometrically irreducible curve of genus $1$ over $F$. Each affine point $(s, r) \in C_m(F)$ with $s^2 - 4 r \notin (F)^2$ lifts to two distinct points of $E_{\text{cov}}(F)$. By Hasse's theorem, $\# E_{\text{cov}}(F) \le q + 1 + 2\sqrt{q}$, so
    $$|X_\zeta \setminus H_\zeta| \le \left\lfloor \frac{\# E_{\text{cov}}(F)}{2} \right\rfloor \le \left\lfloor \frac{q + 1 + 2\sqrt{q}}{2} \right\rfloor. \qquad \square$$

### Lemma 4.3 (Hyperplane Rigidity in $\mathrm{PG}(3, q)$)
Let $q \ge 4$, $r_0 := \lfloor q / 2 \rfloor$, and let $D_1, D_2 \subseteq G$ be two affine images of Singer hyperplane difference sets in $G = \mathbb{Z}/M\mathbb{Z}$ (specifically, $D_2 = H_\zeta$ and $D_1 = d H_\eta + 2 c$ for a unit $d \bmod M$). Put $m := |D_1 \setminus D_2| = |D_2 \setminus D_1|$. If
$$m \le q - 1 \qquad \text{and} \qquad \left\lfloor \frac{m(m - 1)}{r_0(r_0 - 1)} \right\rfloor \le q - m - 2,$$
then $D_1 = D_2$.

*Proof.* Suppose for contradiction that $m \ge 1$. Write $A := D_1 \setminus D_2$, $B := D_2 \setminus D_1$, and $C := D_1 \cap D_2$, so $|A| = |B| = m$. Let $\mathcal{P}_2$ be $\mathrm{PG}(3, q)$ (whose hyperplanes are the translates $D_2 + t$, $t \in G$) and let $\mathcal{P}_1$ be the isomorphic projective 3-space whose hyperplanes are the translates $D_1 + t$, $t \in G$ (obtained from $\mathrm{PG}(3, q)$ via $x \mapsto d x + 2c$).

1. **Stabilizer-free lines in $D_2$.** A projective line $\ell = \mathbb{P}(U) \subset D_2$ ($\dim_F U = 2$) has a nontrivial stabilizer $[\alpha] \in G \setminus \{0\}$ ($\alpha U = U$) iff $U$ is an $F[\alpha]$-subspace, which forces $F[\alpha] = \mathbb{F}_{q^2}$ and $U = u \mathbb{F}_{q^2}$. Because $D_2 = \mathbb{P}(V_\zeta)$ has $\dim_F V_\zeta = 3 < 4$, $V_\zeta$ cannot contain two distinct $2$-dimensional $\mathbb{F}_{q^2}$-subspaces (their sum would have $F$-dimension $\ge 4$). Hence $D_2$ contains **at most one** line with nontrivial stabilizer in $G$.
2. **Choosing two good lines through $b \in B$.** Fix $b \in B \subset D_2$. In the projective plane $D_2 \cong \mathrm{PG}(2, q)$, there are $q + 1$ lines through $b$, partitioning $D_2 \setminus \{b\}$ into $q + 1$ disjoint sets of size $q$. At most $|B \setminus \{b\}| = m - 1$ of these lines meet $B \setminus \{b\}$, and at most $1$ has nontrivial stabilizer in $G$. Since $(q + 1) - (m - 1) - 1 = q + 1 - m \ge 2$, we may choose two distinct lines $\ell_1, \ell_2 \subset D_2$ through $b$, each having trivial stabilizer in $G$ and satisfying $\ell_i \setminus \{b\} \subseteq C$ ($i = 1, 2$).
3. **Hyperplane pencil around $\ell_i$.** Fix $i \in \{1, 2\}$. In $\mathcal{P}_2$, the line $\ell_i$ lies in $q + 1$ hyperplanes: $D_2$ itself and $q$ distinct translates $D_2 + t_1, \dots, D_2 + t_q$ ($t_j \in G \setminus \{0\}$), and $(D_2 + t_j) \cap (D_2 + t_{j'}) = \ell_i$ for all $j \neq j'$. Since $\ell_i - t_j \subset D_2$ is a projective line in $D_2$ and $\ell_i$ has trivial stabilizer in $G$, the $q$ lines $M_j := \ell_i - t_j$ ($j = 1, \dots, q$) are **pairwise distinct** lines of the projective plane $D_2$.
4. **Line collapse in $D_1$.** For each $j \in \{1, \dots, q\}$, let $L_j := D_1 \cap (D_1 + t_j)$, which is a line of size $q + 1$ in the projective plane $D_1$ of $\mathcal{P}_1$. Put $k_j := |M_j \cap B|$. For every $x \in \ell_i \setminus \{b\}$, we have $x \in C \subseteq D_1$ and $x - t_j \in M_j \subset D_2$, so $x \in L_j \iff x - t_j \notin B$. Hence $|L_j \cap (\ell_i \setminus \{b\})| \ge q - k_j$.

   Set $J_{\text{bad}} := \{ j \in \{1, \dots, q\} : k_j \ge r_0 \}$ and $J_{\text{good}} := \{1, \dots, q\} \setminus J_{\text{bad}}$. Because any two distinct points of $B$ determine at most one line in the projective plane $D_2$ and the lines $M_1, \dots, M_q$ are pairwise distinct,
   $$|J_{\text{bad}}| \binom{r_0}{2} \le \sum_{j=1}^q \binom{k_j}{2} \le \binom{m}{2} \implies |J_{\text{bad}}| \le \left\lfloor \frac{m(m - 1)}{r_0(r_0 - 1)} \right\rfloor \le q - m - 2,$$
   whence $|J_{\text{good}}| = q - |J_{\text{bad}}| \ge m + 2 \ge 3$.

   For any $j, j' \in J_{\text{good}}$, we have $k_j, k_{j'} \le r_0 - 1$, so $k_j + k_{j'} \le 2 r_0 - 2 \le q - 2$. Since both $L_j \cap (\ell_i \setminus \{b\})$ and $L_{j'} \cap (\ell_i \setminus \{b\})$ lie in the $q$-element set $\ell_i \setminus \{b\}$,
   $$|L_j \cap L_{j'}| \ge (q - k_j) + (q - k_{j'}) - q = q - k_j - k_{j'} \ge 2.$$
   Two distinct lines in the projective plane $D_1$ meet in at most one point, so all $L_j$ ($j \in J_{\text{good}}$) coincide with a **single** line $L^{(i)} \subset D_1$.
5. **Covering $\ell_i \setminus \{b\}$ and forcing $z = b$.** For every $x \in \ell_i \setminus \{b\}$, the $|J_{\text{good}}|$ elements $\{x - t_j : j \in J_{\text{good}}\}$ are distinct elements of $D_2$. Because $|J_{\text{good}}| \ge m + 2 > |B|$, at least one $x - t_j$ lies outside $B$, hence in $D_1$, giving $x \in D_1 \cap (D_1 + t_j) = L^{(i)}$. Thus $\ell_i \setminus \{b\} \subseteq L^{(i)}$ for $i = 1, 2$.

   The sets $\ell_1 \setminus \{b\}$ and $\ell_2 \setminus \{b\}$ are disjoint of size $q$, whereas $|L^{(1)}| = q + 1 < 2q$. Thus $L^{(1)}$ and $L^{(2)}$ are distinct lines of the projective plane $D_1$, so they intersect in a unique point $z \in D_1$. For $i = 1$, $z \in L^{(1)} = D_1 \cap (D_1 + t_j)$ for all $j \in J_{\text{good}}^{(1)}$, so the $|J_{\text{good}}^{(1)}|$ distinct elements $\{z - t_j : j \in J_{\text{good}}^{(1)}\}$ lie in $D_1$. Since $|J_{\text{good}}^{(1)}| \ge m + 2$ and $|A| = m$, at least two of them—say $z - t_j$ and $z - t_{j'}$ with $j \neq j'$—lie in $D_1 \setminus A \subseteq D_2$. Therefore $z \in (D_2 + t_j) \cap (D_2 + t_{j'}) = \ell_1$. By the same argument applied to $L^{(2)}$, $z \in \ell_2$. Hence $z \in \ell_1 \cap \ell_2 = \{b\}$, so $z = b \in B = D_2 \setminus D_1$, contradicting $z \in D_1$. $\square$

### Lemma 4.4 (Collineation step; adapted from Latour 2026 §3 Steps 3–4, cf. Gordon–Mills–Welch 1962 / Huppert 1967)
If $d \in (\mathbb{Z}/M\mathbb{Z})^\times$ and $c' \in G$ satisfy $d H_\eta + c' = H_\zeta$, then $d \equiv p^j \pmod M$ for some integer $j$.

*Proof.* By Lemma 4.1(1), every hyperplane of $\mathrm{PG}(3, q)$ has the form $H_\eta + t$ ($t \in G$). The bijection $\pi : G \to G$, $x \mapsto d x \pmod M$, sends each hyperplane $H_\eta + t$ onto $d H_\eta + d t = H_\zeta + (d t - c')$, which is again a hyperplane of $\mathrm{PG}(3, q)$. Since every line of $\mathrm{PG}(3, q)$ is the intersection of two distinct hyperplanes, $\pi$ maps lines onto lines and is therefore a collineation of $\mathrm{PG}(3, q)$.

By the Fundamental Theorem of Projective Geometry (Artin, *Geometric Algebra*, Chapter II; applicable since $\dim_F E = 4 \ge 3$), there exist a field automorphism $\sigma : t \mapsto t^{p^j}$ of $F$ ($0 \le j < r$) and a bijective $\sigma$-semilinear map $T_0 : E \to E$ such that $\pi([x]) = [T_0 x]$ for all $x \in E^\times$. Let $\varphi_j(x) = x^{p^j}$ on $E$. Then $T := \varphi_j^{-1} \circ T_0$ is $F$-linear and bijective, and satisfies $[T x] = [x^{d'}]$ for all $x \in E^\times$, where $d' \equiv d p^{4r - j} \pmod M$.

Let $\mu_y : E \to E$ denote multiplication by $y \in E^\times$. For every $x \in E^\times$, $[T(g x)] = [(gx)^{d'}] = [g^{d'} T(x)]$, so every nonzero vector of $E$ is an eigenvector of the $F$-linear operator $\mu_{g^{d'}}^{-1} T \mu_g T^{-1}$. Hence $T \mu_g T^{-1} = \lambda \mu_{g^{d'}} = \mu_{\lambda g^{d'}}$ for some $\lambda \in F^\times$. Similar $F$-linear maps have the same characteristic polynomial; the eigenvalues of $\mu_g$ over $\overline{F}$ are $g, g^q, g^{q^2}, g^{q^3}$, and $\lambda g^{d'}$ is an eigenvalue of $\mu_{\lambda g^{d'}}$. Thus $\lambda g^{d'} = g^{q^i}$ for some $i \in \{0, 1, 2, 3\}$. Since $\lambda \in F^\times = \langle g^M \rangle$, taking discrete logarithms modulo $M$ yields $d' \equiv q^i \pmod M$, hence $d \equiv q^i p^j = p^{r i + j} \pmod M$. $\square$

### Completion of the Proof of Theorem 1
Suppose $d S_\eta + c = S_\zeta \pmod M$ with $\gcd(d, M) = 1$. Applying $x \mapsto d x + 2c$ to Lemma 4.1(2) yields $D_1 := d H_\eta + 2c \subseteq X_\zeta$ and $D_2 := H_\zeta \subseteq X_\zeta$. Hence $m := |D_1 \setminus D_2| \le |X_\zeta \setminus H_\zeta|$.
- **Case $q \not\equiv 1 \pmod 3$** (including $q = 2, 3, 5, 8, 9, 11, \dots$): By Lemma 4.2(a), $m = 0$, so $D_1 = D_2$, and Lemma 4.4 gives $d \equiv p^j \pmod M$.
- **Case $q = 2^{2k} \ge 16$:** By Lemma 4.2(b), $m \le q/2 = r_0$, so $m \le q - 1$ and $\left\lfloor \frac{m(m-1)}{r_0(r_0-1)} \right\rfloor \le 1 \le q/2 - 2 \le q - m - 2$ (as $q \ge 16$). Lemma 4.3 forces $D_1 = D_2$, and Lemma 4.4 gives $d \equiv p^j \pmod M$.
- **Case $q \equiv 1 \pmod 3$, $p \ge 5$, $q \ge 19$:** By Lemma 4.2(c), $m \le M(q) := \lfloor (q + 1 + 2\sqrt{q})/2 \rfloor$ and $r_0 = (q - 1)/2$.
  - At $q = 19$: $M(19) = 14 \le 18$, $r_0 = 9$, $\lfloor (14 \cdot 13)/(9 \cdot 8) \rfloor = 2 \le 19 - 14 - 2 = 3$.
  - For all odd $q \ge 25$: $M(q) \le \frac{q + 1 + 2\sqrt{q}}{2} \le q - 1$, and
    $$3 r_0(r_0 - 1) - M(q)(M(q) - 1) \ge \frac{3(q-1)(q-3)}{4} - \frac{(q + 2\sqrt{q})^2 - 1}{4} = \frac{q(q - 2\sqrt{q} - 8) + 5}{2} > 0$$
    (since $(\sqrt{q} - 1)^2 \ge 16 > 9$ for $q \ge 25$), so $\lfloor \frac{m(m-1)}{r_0(r_0-1)} \rfloor \le 2$, while $q - M(q) - 2 \ge \frac{q - 5 - 2\sqrt{q}}{2} \ge 5 > 2$.
  Hence Lemma 4.3 forces $D_1 = D_2$, and Lemma 4.4 gives $d \equiv p^j \pmod M$.
- **Finite cases $q \in \{4, 7, 13\}$:**
  - At $q = 13$, direct exhaustion over all depressed irreducible quartics in $\mathbb{F}_{13}[T]$ (and independently over all 13 translation classes of $\operatorname{Singer}_3(13, b)$) establishes $|X_\zeta \setminus H_\zeta| \le 9$; since $9 \le 12$ and $\lfloor (9 \cdot 8)/(6 \cdot 5) \rfloor = 2 = 13 - 9 - 2$, Lemma 4.3 + Lemma 4.4 already imply $d \equiv 13^j \pmod{2380}$. We also verify $q = 13$ directly over all $768$ units mod $2380$.
  - At $q = 4$ ($M = 85$, $64$ units) and $q = 7$ ($M = 400$, $160$ units), two independent programs (Section 7) exhaustively check all translation classes and all units $d \bmod M$ and confirm that $d S_\eta + c = S_\zeta$ holds only for $d \equiv p^j \pmod M$.

Finally, once $d \equiv p^j \pmod M$, we have $S_{\eta^{p^j}} + c = S_\zeta \pmod M$, which by Lemma 3.0(3) is equivalent to $g^c W_{\eta^{p^j}} = W_\zeta$, completing the proof of Theorem 1. $\square$

---

## 5. Proof of Theorem 2

Let $q = p^r \ge 2$, $F = \mathbb{F}_q$, and $E = \mathbb{F}_{q^4}$.
1. **Free $\mathrm{PGL}_2(F)$-action and $|\Omega| = q$.** Any non-identity $A = \begin{pmatrix} a & b \\ c_0 & d_0 \end{pmatrix} \in \mathrm{PGL}_2(F)$ has fixed points satisfying $c_0 z^2 + (d_0 - a) z - b = 0$, which all lie in $\mathbb{F}_{q^2} \cup \{\infty\}$. Hence $\mathrm{PGL}_2(F)$ (of order $q(q^2 - 1)$) acts freely on $E \setminus \mathbb{F}_{q^2}$ (of size $q^4 - q^2$), giving exactly $|\Omega| = \frac{q^4 - q^2}{q(q^2 - 1)} = q$ translation classes.
2. **Cross-ratio bijection.** For $\eta \in E \setminus \mathbb{F}_{q^2}$, its four $F$-conjugates $\eta, \eta^q, \eta^{q^2}, \eta^{q^3}$ are pairwise distinct, so
   $$\kappa(\eta) = \frac{(\eta - \eta^q)(\eta^{q^2} - \eta^{q^3})}{(\eta - \eta^{q^3})(\eta^{q^2} - \eta^q)} \in E^\times$$
   is well-defined and invariant under $\mathrm{PGL}_2(F)$ (since $A \in \mathrm{PGL}_2(F)$ commutes with $\Phi_q : x \mapsto x^q$ and preserves cross-ratios). Applying $\Phi_q$ gives
   $$\kappa(\eta)^q = \frac{(\eta^q - \eta^{q^2})(\eta^{q^3} - \eta)}{(\eta^q - \eta)(\eta^{q^3} - \eta^{q^2})} = \frac{(\eta^{q^2} - \eta^q)(\eta - \eta^{q^3})}{(\eta - \eta^q)(\eta^{q^2} - \eta^{q^3})} = \kappa(\eta)^{-1},$$
   so $\kappa(\eta)^{q+1} = 1$, hence $\kappa(\eta) \in \mu_{q+1} \subset \mathbb{F}_{q^2}^\times$. Moreover, $\kappa(\eta) \neq 1$, because
   $$(\eta - \eta^q)(\eta^{q^2} - \eta^{q^3}) - (\eta - \eta^{q^3})(\eta^{q^2} - \eta^q) = (\eta - \eta^{q^2})(\eta^q - \eta^{q^3}) \neq 0.$$
   Thus $\kappa$ induces a $\operatorname{Gal}(\mathbb{F}_{q^2}/\mathbb{F}_p)$-equivariant map $\bar{\kappa} : \Omega \to \mu_{q+1} \setminus \{1\}$. To see that $\bar{\kappa}$ is injective: if $\kappa(\eta) = \kappa(\zeta)$, there is a unique $A \in \mathrm{PGL}_2(\overline{F})$ sending $(\eta, \eta^q, \eta^{q^2}, \eta^{q^3}) \mapsto (\zeta, \zeta^q, \zeta^{q^2}, \zeta^{q^3})$. Applying $\Phi_q$ shows that $A^{(q)}$ sends $(\eta^q, \eta^{q^2}, \eta^{q^3}, \eta) \mapsto (\zeta^q, \zeta^{q^2}, \zeta^{q^3}, \zeta)$, so $A^{(q)}$ agrees with $A$ on four distinct points, forcing $A^{(q)} = A$ and hence $A \in \mathrm{PGL}_2(F)$. Since $|\Omega| = q = |\mu_{q+1} \setminus \{1\}|$, $\bar{\kappa}$ is a bijection.
3. **Multipliers and Burnside count.** By Theorem 1, $m$ is a multiplier of $S_\eta$ iff $m \equiv p^k \pmod M$ and $[\eta^{p^k}] = [\eta]$ in $\Omega$, which by the equivariant bijection $\bar{\kappa}$ holds iff $\kappa(\eta)^{p^k} = \kappa(\eta)$, i.e. $\kappa(\eta)^{p^k - 1} = 1$. Since $\kappa(\eta) \in \mu_{q+1}$ divides $q^2 - 1$, $k = 2r$ (giving $p^{2r} = q^2$) always satisfies $\kappa(\eta)^{q^2 - 1} = 1$, so $q^2$ is universally a multiplier. Similarly, $k = r$ ($p^r = q$) satisfies $\kappa(\eta)^q = \kappa(\eta) \iff \kappa(\eta)^{-1} = \kappa(\eta) \iff \kappa(\eta)^2 = 1 \iff \kappa(\eta) = -1$ (since $\kappa(\eta) \neq 1$), which occurs iff $q$ is odd and then for the unique class $\bar{\kappa}^{-1}(-1)$.

   Finally, the Frobenius $\varphi(u) = u^p$ acts on $U := \mu_{p^r + 1} \setminus \{1\}$ with period $2r$ (since $u^{p^{2r}} = u$). For each $k \in \{0, \dots, 2r - 1\}$, an element $u \in \mu_{p^r + 1}$ satisfies $u^{p^k} = u$ iff $u^{\gcd(p^k - 1, p^r + 1)} = 1$, so $|\operatorname{Fix}_U(\varphi^k)| = \gcd(p^k - 1, p^r + 1) - 1$ (with $\gcd(0, p^r + 1) = p^r + 1$ at $k = 0$). By Burnside's lemma, the number of affine equivalence classes is
   $$N(p^r) = \frac{1}{2r} \sum_{k=0}^{2r-1} \Bigl(\gcd(p^k - 1,\ p^r + 1) - 1\Bigr).$$
   For $r = 1$ and $q = p$ prime, $N(p) = \frac{1}{2}\bigl(p + \gcd(p - 1, p + 1) - 1\bigr)$, which equals $1$ at $p = 2$ and $\frac{p + 1}{2}$ for every odd prime $p$. $\square$

---

## 6. Proof of Theorem 4

Let $q = p^r$ be an odd prime power, $d \ge 4$, $F = \mathbb{F}_q$, and $E = \mathbb{F}_{q^d}$. Let $\chi : E^\times \to \{+1, -1\}$ be the quadratic character $\chi(z) = z^{(q^d-1)/2}$ (with $\chi(0) := 0$), and let $\chi_F : F^\times \to \{+1, -1\}$ be the quadratic character of $F^\times$. Since $N_{E/F}(z) = z^{(q^d-1)/(q-1)}$, we have $\chi(z) = \chi_F(N_{E/F}(z))$ for every $z \in E^\times$.

### Lemma 6.1 (Order of $p$ and non-Frobenius nature of $1 + M/2$)
Let $q = p^r \ge 3$ be odd and $d \ge 4$.
1. The multiplicative order of $p$ modulo $M_B := q^d - 1$ is $d r$, and the multiplicative order of $p$ modulo $M_S := \frac{q^d - 1}{q - 1}$ is $d r$.
2. If $4 \mid M_B$, then $m_B := 1 + M_B / 2$ is a unit modulo $M_B$ and $m_B \not\equiv p^j \pmod{M_B}$ for all $j$.
3. If $4 \mid M_S$, then $m_S := 1 + M_S / 2$ is a unit modulo $M_S$ and $m_S \not\equiv p^j \pmod{M_S}$ for all $j$.

*Proof.* (1) Clearly $p^{dr} = q^d \equiv 1$ modulo both $M_B$ and $M_S$. Every proper divisor $t$ of $dr$ satisfies $t \le dr/2$, so $1 < p^t \le q^{d/2} < q^{d-1} < M_S < M_B$ (since $d \ge 4$), whence $p^t \not\equiv 1$ modulo $M_S$ or $M_B$.

(2)–(3) Let $M \in \{M_B, M_S\}$ with $4 \mid M$, and put $m := 1 + M/2$. Since $M/2$ is even, $m^2 = 1 + M + (M/2)^2 \equiv 1 \pmod M$, so $m$ is a unit of multiplicative order $2$ modulo $M$. By (1), the unique power of $p$ (if any) of multiplicative order $2$ modulo $M$ is $p^{dr/2} = q^{d/2}$ (when $dr$ is even). Since $0 < q^{d/2} < M$ and $0 < 1 + M/2 < M$, congruence $q^{d/2} \equiv 1 + M/2 \pmod M$ requires equality in $\mathbb{Z}$:
- For $M = M_B = q^d - 1$: $q^{d/2} = \frac{q^d + 1}{2} \iff (q^{d/2} - 1)^2 = 0$, impossible.
- For $M = M_S = \frac{q^d - 1}{q - 1}$: $q^{d/2} - 1 = \frac{(q^{d/2} - 1)(q^{d/2} + 1)}{2(q - 1)} \iff q^{d/2} = 2 q - 3$, impossible for $d \ge 4$ and $q \ge 3$ (as $q^{d/2} \ge q^2 > 2q - 3$). $\square$

### Proof of Theorem 4
1. **Explicit non-Frobenius multipliers.** If $\eta \in E$ has minimal polynomial $f(T) \in F[T]$ of degree $d$, then $N_{E/F}(\eta + t) = (-1)^d f(-t)$ for all $t \in F$. When $d$ is even, $N_{E/F}(\eta + t) = f(-t)$.
   - **$\operatorname{BoseCh}_4(3, b)$ ($M_B = 80$, $m_B = 41$):** $f(T) = T^4 - T^2 - 1 \in \mathbb{F}_3[T]$ has no roots in $\mathbb{F}_3$ ($f(0) = f(\pm 1) = -1$) and does not factor into two monic quadratics: if $T^4 - T^2 - 1 = (T^2 + u T + v)(T^2 - u T + w)$, then $u(w - v) = 0$, $v w = -1$, $v + w - u^2 = -1$. If $u = 0$, $v + w = -1$ and $v w = -1$, impossible in $\mathbb{F}_3$ ($v w = -1 \implies \{v, w\} = \{1, -1\} \implies v + w = 0$); if $v = w$, $v^2 = -1$, impossible in $\mathbb{F}_3$. Thus $f$ is irreducible over $\mathbb{F}_3$. For any root $\eta \in \mathbb{F}_{3^4}$, $N(\eta + t) = -1$ for all $t \in \mathbb{F}_3$, so $(\eta + t)^{40} = -1$ and $(\eta + t)^{41} = -(\eta + t) = g^{40}(\eta + t)$. Taking discrete logs gives $41 B_\eta + 40 = B_\eta \pmod{80}$; by Lemma 6.1, $41$ is a non-Frobenius unit.
   - **$\operatorname{BoseCh}_4(5, b)$ ($M_B = 624$, $m_B = 313$):** $f(T) = T^4 + 2 \in \mathbb{F}_5[T]$ has $f(0) = 2$ and $f(\pm 1) = f(\pm 2) = 3$, all non-squares in $\mathbb{F}_5^\times$. It is irreducible over $\mathbb{F}_5$: if $T^4 + 2 = (T^2 + u T + v)(T^2 - u T + w)$, then $u(w - v) = 0$, $v + w = u^2$, $v w = 2$. Either $u = 0 \implies -v^2 = 2 \implies v^2 = 3$ (impossible in $\mathbb{F}_5$), or $v = w \implies v^2 = 2$ (impossible in $\mathbb{F}_5$). Thus for any root $\eta \in \mathbb{F}_{5^4}$, $\chi(\eta + t) = \chi_{\mathbb{F}_5}(f(-t)) = -1$ for all $t \in \mathbb{F}_5$, so $(\eta + t)^{312} = -1 = g^{312}$ and $(\eta + t)^{313} = g^{312}(\eta + t)$, giving $313 B_\eta + 312 = B_\eta \pmod{624}$, with $313$ a non-Frobenius unit by Lemma 6.1.
   - **$\operatorname{Singer}_5(3, b)$ ($M_S = 364$, $m_S = 183$):** Consider $f(T) = T^6 - T^2 + 1 \in \mathbb{F}_3[T]$. First, $U^3 - U + 1$ has no root in $\mathbb{F}_3$, so it is irreducible of degree $3$; if $\alpha \in \mathbb{F}_{3^3}$ is a root, then $N_{\mathbb{F}_{3^3}/\mathbb{F}_3}(\alpha) = -1$ is a non-square in $\mathbb{F}_3^\times$, so $\alpha$ is a non-square in $\mathbb{F}_{3^3}^\times$, whence $T^2 - \alpha$ is irreducible over $\mathbb{F}_{3^3}$ and $f(T) = T^6 - T^2 + 1$ is irreducible of degree $6$ over $\mathbb{F}_3$. For any root $\eta \in \mathbb{F}_{3^6}$ and every $t \in \mathbb{F}_3$, $N_{\mathbb{F}_{3^6}/\mathbb{F}_3}(\eta + t) = t^6 - t^2 + 1 = 1 \in (\mathbb{F}_3^\times)^2$, so $\eta + t \in (\mathbb{F}_{3^6}^\times)^2$. Since $M_S = 364$ is even, every element of $\mathbb{F}_3^\times = \langle g^{364} \rangle$ is a square in $\mathbb{F}_{3^6}^\times$, so every $a \in S_\eta \subseteq \mathbb{Z}/364\mathbb{Z}$ is even! Hence $183 a = a + 182 a \equiv a \pmod{364}$ for all $a \in S_\eta$, giving $183 S_\eta = S_\eta \pmod{364}$, with $183$ a non-Frobenius unit by Lemma 6.1.

2. **Infinite families via Weil's bound.** Let $N_+$ be the number of $\eta \in E \setminus F$ with $\chi(\eta + t) = +1$ for all $t \in F$. Consider the sum
   $$\Sigma := \sum_{\eta \in E} \prod_{t \in F} \bigl(1 + \chi(\eta + t)\bigr).$$
   Each $\eta \in E \setminus F$ contributes $2^q$ if $\chi(\eta + t) = +1$ for all $t \in F$ and $0$ otherwise; each $\eta \in F$ has $\chi(\eta + (-\eta)) = 0$ and at most $q - 1$ factors equal to $2$, so contributes at most $2^{q-1}$. Hence $\Sigma \le 2^q N_+ + q \cdot 2^{q-1}$. On the other hand, expanding the product gives
   $$\Sigma = q^d + \sum_{\emptyset \neq S \subseteq F} \sum_{\eta \in E} \chi\!\left(\prod_{t \in S} (\eta + t)\right).$$
   For each nonempty $S \subseteq F$, $P_S(X) := \prod_{t \in S}(X + t)$ is monic and squarefree of degree $|S|$, so by Weil's bound for multiplicative character sums (Lidl and Niederreiter, *Finite Fields*, 2nd ed., Theorem 5.41),
   $$\left|\sum_{\eta \in E} \chi(P_S(\eta))\right| \le (|S| - 1) q^{d/2}.$$
   Since $\sum_{k=1}^q \binom{q}{k}(k - 1) = (q - 2) 2^{q-1} + 1$, we obtain
   $$N_+ \ge \frac{q^d}{2^q} - \left(\frac{q - 2}{2} + \frac{1}{2^q}\right) q^{d/2} - \frac{q}{2}.$$
   The union of all proper intermediate subfields $\bigcup_{e \mid d,\, 1 < e < d} \mathbb{F}_{q^e}$ has size at most $\sum_{j=1}^{\lfloor d/2 \rfloor} q^j < \frac{q}{q-1} q^{d/2} \le \frac{3}{2} q^{d/2}$ (since $q \ge 3$). Subtracting this leaves at least
   $$\frac{q^d}{2^q} - \left(\frac{q + 1}{2} + \frac{1}{2^q}\right) q^{d/2} - \frac{q}{2}$$
   elements $\eta \in E$ of **full degree $d$** over $F$ with $\chi(\eta + t) = +1$ for all $t \in F$. Whenever $q^{d/2} \ge (q + 2) 2^{q-1}$, we have $\frac{q^d}{2^q} \ge \frac{q + 2}{2} q^{d/2}$, so the remaining count is at least $\left(\frac{1}{2} - \frac{1}{2^q}\right) q^{d/2} - \frac{q}{2} \ge \frac{3}{8} q^{d/2} - \frac{q}{2} > 0$ (as $q^{d/2} \ge (q + 2) 2^{q-1} \ge 4(q + 2)$ for all $q \ge 3$).

   For any such degree-$d$ element $\eta$, every $\eta + t$ ($t \in F$) is a square in $E^\times$, so every $a \in B_\eta$ is even in $\mathbb{Z}/M_B\mathbb{Z}$. If $4 \mid M_B$, then $m_B = 1 + M_B/2$ fixes $B_\eta$ pointwise and is non-Frobenius by Lemma 6.1. If $4 \mid M_S$, then $F^\times = \langle g^{M_S} \rangle \subseteq (E^\times)^2$, so every $a \in S_\eta$ is even in $\mathbb{Z}/M_S\mathbb{Z}$, and $m_S = 1 + M_S/2$ fixes $S_\eta$ pointwise and is non-Frobenius by Lemma 6.1.

3. **Sharpness at $d = 4$.** Suppose $d = 4$, $q$ is odd, and $\eta \in \mathbb{F}_{q^4}$ has degree $4$ over $F$ with minimal polynomial $f(T) \in F[T]$ (monic, irreducible of degree $4$). The smooth projective model of the genus-$1$ hyperelliptic curve $y^2 = f(T)$ over $F$ has two $F$-points at infinity (since $f$ is monic of even degree $4$), so $\# C(F) = q + 2 + \sum_{t \in F} \chi_F(f(t))$.
   - If $\chi(\eta + t) = \chi_F(f(-t)) = +1$ for all $t \in F$, then $\# C(F) = 2q + 2$, violating Hasse's upper bound $q + 1 + 2\sqrt{q}$ since $q + 1 - 2\sqrt{q} = (\sqrt{q} - 1)^2 > 0$ for all $q \ge 3$.
   - If $\chi(\eta + t) = -1$ for all $t \in F$, then $\# C(F) = 2$, violating Hasse's lower bound $q + 1 - 2\sqrt{q}$ whenever $(\sqrt{q} - 1)^2 > 2$, i.e. for every $q \ge 7$. $\square$

---

## 7. Computational Verification

Only two finite cases of Theorem 1 ($q = 4$ and $q = 7$) strictly require computation (and $q = 13$ is settled either via the finite check $|X_\zeta \setminus H_\zeta| \le 9$ plus Lemma 4.3, or via direct unit exhaustion). Every other claim in Theorems 1–4 is proved completely by hand.

We provide two independently written pure-Python verification programs (requiring only the Python standard library, no `assert` statements, explicit timeouts, and explicit positive and negative controls) executed by `sh run_all.sh` (< 2 seconds total):

1. **`code/verify_primary.py`** (polynomial-basis arithmetic over $\mathbb{F}_p[x]/(P(x))$ with lexicographically first primitive polynomials):
   - Exhaustively checks Theorem 1 and Theorem 2 for all $q \in \{2, 3, 4, 5, 7, 8, 9, 11, 13\}$ (including full unreduced $(d, c)$ brute force for $q \le 5$), verifying $B_3$ membership, zero non-Frobenius dilations, exact cross-ratio bijection $\kappa$, universal multiplier $q^2$, Burnside class count $N(p^r)$, and exact $|X_\zeta \setminus H_\zeta|$ bounds.
   - Verifies Theorem 3 (exact partition equality between Theorem 4(iv)+(vi)+inversion and full $\mathrm{PGL}_2(\mathbb{F}_q)$ orbits) across $(h, q) \in \{(2,3), (2,4), (3,3), (3,4), (3,5), (4,2), (4,3)\}$.
   - Verifies the three explicit non-Frobenius multipliers of Theorem 4 (`BoseCh_4(3)` $m = 41$, `BoseCh_4(5)` $m = 313$, `Singer_5(3)` $m = 183$) and checks their $B_h$ property.
   - Controls: positive control detects the known non-Frobenius dilation $d = 3$ of $\operatorname{BoseCh}_3(2, 1)$ mod $7$; negative controls reject $m = 183$ on generic $\operatorname{Singer}_5(3, 1)$, reject $d = 3$ on $\operatorname{Singer}_3(4)$, and reject the colliding set $\{0, 1, 2, 3\}$ in the $B_3$ checker.

2. **`code/verify_independent.py`** (completely separate implementation using exact rational multivariate polynomials over $\mathbb{Q}$, direct $\mathbb{F}_q[T]$ polynomial exhaustion without constructing $\mathbb{F}_{q^4}$, companion-matrix arithmetic with lexicographically last primitive polynomials, and twisted generators $g' = g^k$):
   - Symbolically verifies all algebraic identities of Section 4 (apolarity $c_2$, char-$2$ reduction, parabola intersection $C_m(s, s^2/4) = 6 m(s/2)$, conic determinant $-\frac{1}{2} J_3$, Ferrari identity, $a_2 = 0$ parameterization) over $\mathbb{Q}$, plus numerical rigidity thresholds up to $q = 5000$ and Weil-bound arithmetic up to $q = 51$.
   - Exhaustively enumerates all depressed irreducible quartics in $\mathbb{F}_q[T]$ for $q \in \{3, 5, 7, 13\}$, confirming exact equality between the extra-cubic count $|X_\zeta \setminus H_\zeta|$ and the apolar conic non-square count, and confirming $\max |X_\zeta \setminus H_\zeta| = 9$ at $q = 13$.
   - Independently checks $q = 4$ and $q = 7$ using companion matrices, alternate primitive polynomials, twisted generators, and unreduced full-$M$ canonical shifts over all $c \in \mathbb{Z}/M\mathbb{Z}$.
   - Positive control reproduces O'Bryant's exact six printed $\operatorname{Singer}_3(11, b)$ sets ($b \in \{1, 2, 3, 6, 8, 14\}$) from the Conway polynomial $C_{11,4}(T) = T^4 + 8T^2 + 10T + 2$.
   - Negative controls verify that the reducible quartic $(T^2 + 1)^2$ over $\mathbb{F}_7$ produces $7 > 6$ extra cubics (breaking the irreducible bound), that perturbing $\operatorname{Singer}_3(4, 1)$ breaks $B_3$, and that $d = 3$ is rejected on $\operatorname{Singer}_3(7)$.

---

## 8. Limits and Open Questions

- **Asymptotic conjecture (#241).** Erdős Problem #241 ($f(N) \sim N^{1/3}$) remains open; our theorems classify equivalences and multipliers of finite-field constructions rather than improving the asymptotic upper or lower constants on $f(N)$.
- **Higher-order Question 2.** Although Theorem 4 shows that non-Frobenius multipliers exist for $\operatorname{BoseCh}_h$ ($h \ge 4$) and $\operatorname{Singer}_h$ ($h \ge 5$), the non-Frobenius multipliers constructed in Theorem 4 are self-multipliers (fixing a single set up to shift) and do not merge distinct Theorem-4 equivalence classes; indeed, in our finite checks (`BoseCh_4(3)` and `Singer_5(3)`), the affine equivalence classes still agree with Theorem 4. Whether O'Bryant's Question 2 (necessity of Theorem 4 for *equivalence classes*) holds for all $h \ge 4$ remains open.
- **External theorems and adapted steps credited.** Lemma 4.2 uses the Hasse–Weil bound for genus-$1$ curves over finite fields; Lemma 4.4 uses the Fundamental Theorem of Projective Geometry (Artin, *Geometric Algebra*, Ch. II) and adapts the collineation/eigenvalue step of Latour (`doi:10.5281/zenodo.24764084`, §3 Steps 3–4; classical Singer-group multiplier argument of Gordon–Mills–Welch 1962 / Huppert 1967); Theorem 4(2) uses Weil's bound for multiplicative character sums (Lidl and Niederreiter, Theorem 5.41).

## References

- E. Artin, *Geometric Algebra*, Interscience, 1957, Chapter II.
- R. C. Bose and S. Chowla, *Theorems in the additive theory of numbers*, Comment. Math. Helv. 37 (1962/63), 141–147.
- B. Green, *The number of squares and $B_h[g]$ sets*, Acta Arith. 100 (2001), 365–390.
- H. Halberstam and R. R. Laxton, *On perfect difference sets*, Quart. J. Math. Oxford Ser. (2) 14 (1963), 86–90; *Perfect difference sets*, Proc. Glasgow Math. Assoc. 6 (1964), 177–184.
- A. Latour, *Affine equivalence of cubic Bose–Chowla sets*, preprint, 2 December 2026, `doi:10.5281/zenodo.24764084`.
- A. Latour, *Perfect $B_h$ sets of odd order: a classification for $h = 3$ and finiteness for every fixed odd $h \ge 3$*, `arXiv:2612.20231` (12 December 2026).
- R. Lidl and H. Niederreiter, *Finite Fields*, 2nd ed., Cambridge University Press, 1996, Theorem 5.41.
- K. O'Bryant, *Constructing thick $B_h$-sets*, J. Integer Seq. 27 (2024), Article 24.1.2; `arXiv:2308.12406`.
- A. Rechnitzer, *The first 128 digits of an autoconvolution inequality*, `arXiv:2602.07292` (2026).
- J. Singer, *A theorem in finite projective geometry and some applications to number theory*, Trans. Amer. Math. Soc. 43 (1938), 377–385.
- E. P. White, *An optimal $L^2$ autoconvolution inequality*, Canad. Math. Bull. 67 (2024), 108–121.
- Google DeepMind, *Formal Conjectures: Erdős Problem 241*, `FormalConjectures/ErdosProblems/241.lean`.
