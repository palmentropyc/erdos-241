# Research Notes and Prior-Art Log — Erdős Problem #241

## 1. Initial Status and Existing Submissions (Section 1 Checks)

Date of audit: 28 December 2026.

- `python3 ops/mm.py 241`: `241 | open for partials | counted partials: 5 | set aside: 2`.
- `python3 ops/status.py 241`: `241 | status: open | claim: none | updated 2026-10-18 | claims 1: 1962_12_01_bose_chowla`.
- `FormalConjectures/ErdosProblems/241.lean`: formalizes $f(N, r)$ for general $r$, Erdős #241 ($f(N, 3) \sim N^{1/3}$), `BoseChowlaConjecture (r : ℕ)`, and cites Bose–Chowla (1962), Green (2001), Guy (2004), White (2024).
- `erdosproblemaday.com/report/241`: `Not found`.
- `erdosproblemaday.com/problem/241` and `COUNTED.md` (11 submissions read via `python3 -I ops/rev.py ID`):
  - `iol4ls` (2026-12-28, VERIFIED): second-order restriction on cyclic $B_3$ sets ($k^3 - 2N \le 12 k^{3/2}$), adapting Latour `arXiv:2612.20231`.
  - `5jbdd0` (2026-12-27, VERIFIED): finite witness $D(13) \le 999$ (replacing `7g12r4` $D(13) \le 1009$).
  - `b2mzf3` (2026-12-27, VERIFIED): finite $B_3$ witness sets for $k = 29, \dots, 48$.
  - `2tdj2w` (2026-12-24, VERIFIED): finite witness $D(12) \le 670$ (replacing `bejchf` $790$, `yra99m` $D(11) \le 482$, `cdjb24`). `vv23jn`, `dykdh6`: EXPOSITION.
  - `nyzv6t` (2026-12-21, PARTIAL): elementary variance identities and small exact $L_3(k)$ for $k \le 10$.
  - None of the 11 submissions addresses affine equivalence or multipliers of generalized Singer or Bose–Chowla sets.

## 2. Initial Prior-Art Searches (Section 1)

- `python3 ops/ghtree.py 241`:
  - `grandchallenge/MATH-PROGRAMME`: editorial summary of #241 (citing White 2024, Rechnitzer `arXiv:2602.07292`).
  - `Mandrilsquad1441/erdos-resultados`: `erdos241/codigo/*` (finite $B_3$ tables/search).
  - `lefttosolve2/open-math-agents`: Lean attempts on `Erdos241`.
  - `rjwalters/lean-genius`: `Erdos241Problem.lean` (basic API lemmas on `IsB3`, `maxB3Size`).
- `python3 -I ops/hexagrep.py '241' 'B_3|B3|Bose-Chowla|Bose Chowla|three-fold|triple sum'`: 1 unrelated hit (`2612.06640`, Ramsey theory).
- `grep -i -E '241|b_3|b3|bose|chowla|sidon' ops/nistal.txt`: 0 hits.
- `python3 -I ops/ztitle.py 241`: returned Ricardo Pinho (`zenodo.25699998`, finite witnesses), Yi Yu (`zenodo.24765693`, `24732468`, `24718953`, modular energy bounds for $B_3$ sets; `24762560`/`24762564`), and Sayantan Roy (`rg.2.2.26260.26246`, computational verification up to $10^9$).
- `python3 -I ops/prior.py 'Erdős Problem 241' 'B_3 set' 'Bose-Chowla' 'distinct three-fold sums'`:
  - Found Austin Latour, `arXiv:2612.20231` (*Perfect $B_h$ sets of odd order*, 12 Dec 2026) and `doi:10.5281/zenodo.24764083` / `24764084` (*Affine equivalence of cubic Bose–Chowla sets*, 2 Dec 2026), Zakhar Nefedov (`zenodo.25639116`, binary cube $B_h$ sets), Yi Yu modular energy preprints, Jamar Johnson (cyclic Sidon $h = 2$ sets), Ariel Williams (cyclic Sidon sets).
- `sh ops/ghprior.sh 241`:
  - Repos: `davidbp87-droid/erdos-241-b3-d13-999`, `itsfinidi/erdos-241-b3-sets`, `cobybAI/erdos-241-autoconvolution` (logarithmic remainder $O(\log N)$ on Green–White + spectral atom analysis), `Svyable/green-b3` (Lean formalization of Green 2001 pieces), `laughingbear/erdos-241-lean`, `shanjiushanben-bit/erdos-241-b3-lean4-`.
- Primary papers opened and read:
  - K. O'Bryant, `arXiv:2308.12406` (J. Integer Seq. 27, 2024, Art. 24.1.2): Section 7 lists Open Questions 1–6.
  - A. Latour, `doi:10.5281/zenodo.24764084` (`cubic-bose.pdf`, 2 Dec 2026): settles Question 2 and Question 4 (multiplier + 7-mark containment) ONLY for $\operatorname{BoseCh}_3(q, b)$; explicitly states in Scope(a) that Singer sets and $\operatorname{BoseCh}_h$ with $h \ge 4$ are not addressed.
  - A. Latour, `arXiv:2612.20231` (12 Dec 2026): classifies perfect $B_3$ sets and proves ineffective finiteness of perfect $B_{2r-1}$ sets.
  - A. Rechnitzer, `arXiv:2602.07292` (abstract): 128 digits of autoconvolution constant $\nu_2^2$.

## 3. Section 4 Prior-Art Audit (After Establishing Exact Results)

All queries run on 28 December 2026 with exact objects, theorems, and author surnames:

- `python3 -I ops/hexagrep.py 'Singer|O.Bryant|Halberstam|Laxton|apolar|BoseCh' 'multiplier.*B_3|affine.*Singer'`: 0 matches.
- `grep -i -E 'singer|obryant|bryant|halberstam|laxton|bose-chowla|bosech' ops/nistal.txt`: 0 matches.
- `python3 -I ops/dcs.py` queries:
  - `descriptions.description:"O'Bryant" AND descriptions.description:"Singer"` (6 hits): Latour `24764083`/`24764084` (cubic Bose–Chowla), Majchrzak `25701070` (Golomb rulers / $h=2$ Singer modulus change, checked via DataCite), Dagli `25064339` ($h=2$ Sidon bound). None on $\operatorname{Singer}_3$ affine equivalence or $h \ge 4$ multipliers.
  - `descriptions.description:"cubic Singer"`: 0 hits.
  - `descriptions.description:"Singer" AND descriptions.description:"affine equivalence"`: 2 hits (only Latour `24764083`/`24764084`).
  - `descriptions.description:"O'Bryant" AND descriptions.description:"Question 2"`: 2 hits (only Latour `24764083`/`24764084`).
  - `descriptions.description:"O'Bryant" AND descriptions.description:"Question 3"`: 0 hits.
  - `descriptions.description:"O'Bryant" AND descriptions.description:"Question 4"`: 2 hits (only Latour `24764083`/`24764084`).
  - `descriptions.description:"non-Frobenius" AND descriptions.description:"multiplier"`: 0 hits.
  - `descriptions.description:"BoseCh"`: 0 hits.
  - `creators.name:"Latour, Austin"`: 5 hits (only the two papers `24763610`/`2612.20231` and `24764083`/`24764084`).
- `python3 -I ops/prior.py 'cubic Singer sets' 'affine equivalence Singer' "O'Bryant BoseCh Singer" 'non-Frobenius multiplier'`:
  - Only relevant hit is Latour `24764083`/`24764084`. Checked `zenodo.24097440` (Fugsukjit, power maps $x^{q^j+2}$ on odd $n$, unrelated).
- GitHub repo searches (`gh search repos` with 7s spacing):
  - `OBryant Singer`, `Singer affine`, `Latour Singer`, `Halberstam Laxton`, `Bose Chowla multiplier`, `Singer B3`: 0 hits.
  - `cubic Singer`: 1 unrelated hit (`jose0041/CubicSinger2873`, 2021).
- GitHub issue/PR searches (`gh api -X GET search/issues` with 7s spacing):
  - `Singer B3`: only music/audio software issues.
  - `OBryant Singer`: only `Svyable/erdos-30` ($h=2$), `tomato414941/truth-mines` (unrelated Sidon/circulant PRs), `formal-conjectures` PR 6585 (#30).
  - `repo:1337isnot1337/solved-conjectures 241`, `... Singer`, `... Bose`: 0 relevant hits.
- Branches checked on `#241` repositories:
  - `itsfinidi/erdos-241-b3-sets`: `main`.
  - `cobybAI/erdos-241-autoconvolution`: `main`.
  - `Svyable/green-b3`: `main`, `research/one-pin-port-theorem12-interface` (Green 2001 formalization).
  - `Mandrilsquad1441/erdos-resultados`: `main`.

## 4. Failed Attempts and Detours

1. **Row-sum balance on saturating interval $B_3$-sets (trying to beat $(2/\beta)^{1/3}$):**
   We tested whether Latour's row-summing identity $m_t t = \sum_{E_t^+} a - \sum_{E_t^-} a - \sum_{U_t^+} a + \sum_{U_t^-} a$ could obstruct an asymptotically saturating $B_3$-set in $[-N/2, N/2]$ whose empirical measure converges to White's autoconvolution minimizer $\mu$. Numerical optimization of $\mu$ showed the continuum balance $\frac{\tau}{2}\int f(x+\tau)\,d\mu(x) = 2\int x(1-f(x+\tau))\,d\mu(x)$ holds *identically* for every symmetric measure (by 4-variable symmetry of $x_1+x_4-x_2-x_3=-\tau$), and $\mu$ develops an integrable $(1/2-|x|)^{-1/2}$ edge density that supplies the exact boundary deficit. Abandoned immediately.
2. **Effective classification of perfect $B_5$-sets (Latour `arXiv:2612.20231`, Theorem 1.3 at $r=3$):**
   For $N_3(k) = k(z^2+10z+12)/12$ with $z=k(k-1)$, we proved elementary $2$-adic and $3$-adic bounds that eliminate Ridout's theorem completely for $e = 0$ ($k = 3u$) and $e = 1$ ($k = 3u - 1$), and force $v_3(u) = 2$ whenever $v_3(N_3(k)) \ge 4$ in the $e = 2$ case ($k = 3u - 2$). However, for arbitrary non-cyclic finite abelian groups $G$, $G[9]$ can still be as large as the full $3$-Sylow subgroup $[N_3(k)]_3$ (e.g. $(\mathbb{Z}/3\mathbb{Z})^a$), and Baker's effective bound on $[(z+5)^2 - 13]_3$ falls short of $o(k^2)$. Abandoned in favor of the complete, all-$q$ resolution of O'Bryant's Questions 2, 3, 4.
3. **Fourier zero-set stabilizer approach for $\operatorname{Singer}_3(q, b)$:**
   Computing $\Sigma_\eta(k) = 1 + \sum_{x \in \mathbb{F}_q} (\eta + x)^{(q-1)k}$ in $\mathbb{F}_{q^4}$ showed that its zero set contains the Reed–Muller-type set $\mathcal{Z}_{1,p}$ and its stabilizer equals the Frobenius group in small tests, but accidental zeros outside $\mathcal{Z}_{1,p}$ grow unpredictably (e.g. $27$ accidental zeros at $q = 7, b = 1$). Replaced by the far cleaner geometric hyperplane-recovery + Rigidity Lemma method.
4. **Early irreducibility bug in exploratory quartic script:**
   An initial quick script tested irreducibility of $m(T)$ of degree $4$ via $T^{q^2} \not\equiv T \pmod m$, which falsely accepted squares of irreducible quadratics like $(T^2 + 1)^2$ over $\mathbb{F}_7$ and $\mathbb{F}_{11}$. Fixed by checking $\gcd(m, T^{q^2} - T) = 1$ (and in `verify_independent.py`, by directly generating all reducible depressed quartics explicitly). Turned the $(T^2 + 1)^2$ case into Negative Control 1 in `verify_independent.py`.

## 5. Doubts and Verification Audit

- **Why $q \in \{4, 7\}$ remain computational:** For $q = 4$, $|X_\zeta \setminus H_\zeta| = 2 = q/2$, so $q - m - 2 = 0$, whereas $\lfloor m(m-1)/(r_0(r_0-1)) \rfloor = 1 > 0$. For $q = 7$, $\max |X_\zeta \setminus H_\zeta| = 5$, whereas $q - m - 2 = 0 < 3$. Both $q = 4$ ($M = 85$, $64$ units) and $q = 7$ ($M = 400$, $160$ units) are tiny and verified exhaustively by two completely separate implementations (`verify_primary.py` and `verify_independent.py` with unreduced full-$M$ shifts and companion matrices).
- **Check on $q = 13$:** Hasse's bound gives $\lfloor (14 + 2\sqrt{13})/2 \rfloor = 10$, which misses Lemma 4.3 by $1$; actual exhaustion over all depressed irreducible quartics over $\mathbb{F}_{13}$ gives $\max |X_\zeta \setminus H_\zeta| = 9$, which satisfies Lemma 4.3 ($\lfloor 72/30 \rfloor = 2 \le 13 - 9 - 2 = 2$), and `verify_primary.py` independently verifies all $768$ units mod $2380$.
- **All edge cases checked in Lemma 4.2:** characteristic $3$ inseparability ($f(T) = T^3 + c$ splits completely), characteristic $3$ unique fixed point of order-$3$ Möbius map, characteristic $2$ apolar reduction (zero division by $2$), $J_3 = 0$ with $a_2 = 0$ and $a_2 \neq 0$, $J_3 \neq 0$ with $a_2 = 0$ and $a_2 \neq 0$, singular $(2,2)$ curve ($g = 0 \implies q+1$ points on normalization).
- **No external dependencies:** Both verification scripts run cleanly under standard `python3` in under $1$ second total.
