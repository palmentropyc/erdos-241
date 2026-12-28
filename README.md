# Erdős Problem #241 — Affine Equivalence and Multipliers of Generalized Singer and Bose–Chowla $B_h$-Sets

Partial structural result on Erdős Problem #241 ($f(N) \sim N^{1/3}$ remains open). We completely classify affine equivalences, multipliers, and equivalence-class counts for cubic Singer $B_3$-sets $\operatorname{Singer}_3(q, b)$ for every prime power $q \ge 2$ (settling O'Bryant 2024 Question 2 and the multiplier clause of Question 4 for $\operatorname{Singer}_3$), prove the Theorem 4(vii) clause of O'Bryant Question 3 for $\operatorname{Singer}_h(q, b)$ for all $h \ge 2$ and all $q \ge 2$, and prove the breakdown of Frobenius-only multipliers for $\operatorname{BoseCh}_h$ ($h \ge 4$) and $\operatorname{Singer}_h$ ($h \ge 5$) via both explicit hand-proved witnesses and infinite Weil-bound families.

## Contents

- `PROOF.md`: complete self-contained mathematical proofs of Theorems 1–4.
- `body.md`: concise summary of statement, results, method, and verification.
- `code/verify_primary.py` and `code/verify_independent.py`: two independent pure-Python verification scripts (covering the finite cases $q \in \{4, 7\}$ and $q = 13$, symbolic rational identities, direct polynomial exhaustion, O'Bryant's $q = 11$ Conway example, explicit non-Frobenius witnesses, and positive/negative controls).
- `run_all.sh`: reproduces all computational checks and cross-checks (< 2 s, standard library only); outputs are saved to `logs/`.
- `NOTES.md`: prior-art search logs, dead ends, and audit notes.

## Use of AI

This note, its proofs, and its verification scripts were developed and written by Google Gemini in Antigravity at Daniel Seijo's request, verified with two independent Python scripts (`run_all.sh`), and have not been reviewed by a human mathematician.
