# Erdos problem #846 - grid partition into no-three-in-line sets, exact small cases

Finite partial result only. This does not solve Erdos problem #846 and is
not prize-eligible. In substance #846 (Erdos-Nesetril-Rodl) was disproved
in 2026 (Putterman-Sawhney-Valiant, arXiv:2602.21275; also Reiher-Rodl-
Sales 2024 via projection). Prior work declared accordingly; OEIS A000769
counts largest no-three-in-line subsets, a different function.

## Claim (exact finite computation)
Let m(k) be the largest m such that the m x m grid can be partitioned
into k sets with no three collinear. Then:
m(2)=4 and m(3)=5 exactly; m(4)>=7 (explicit 7x7 4-coloring witness in
data/table.json). Update (2026-12-27): the Erdős Problem a Day review
(db8own) reports an explicit partition of the 8x8 grid into four
no-three-in-line sets, so m(4)=8, the most the row-counting bound
allows (each colour appears at most twice in each row, so a row of
an m x m grid partitioned into 4 such sets has m<=8). The 8x8
witness is cited to that review; it is not reproduced in this
repository (our own searches did not find one), so m(4)=8 here rests
on the reviewer's rows plus the row-counting bound. These finite
grid values do not bear on problem #846 itself.
Infeasibility of (m,k)=(5,2) and (6,3) is ILP solver-trusted (HiGHS) and
independently confirmed by a C backtracking search (code/alt846.c:
feasible=0 for both, 161547 nodes for (6,3)).

## Method and verification
code/solve846.py ILP: one color per point, no monochromatic collinear
triple. code/verify846.py rechecks all witnesses (0 monochromatic
triples) with negative controls. The 7x7 witness was found by local
search and is verified directly. Run: sh run.sh (nice -n 10, about 60 s).
Clean-copy run PASS (logs/).

Novelty checks (2026-12-26, before computing): OEIS description/value
searches (no matching sequence located for this finite function, so no
b-file/Links values to duplicate), Zenodo/DataCite by problem number, and
Erdos Problem a Day submissions - no record of these exact finite values
located. Negative searches are not a priority proof.

Tools: AI assistance by Muse (Meta) Spark 1.3 wrote and ran the code and
checks. I authorised this work and did not personally check the
mathematics. Not peer reviewed.

Publication consent: yes.

Signed: David Balsa <davidbp87@gmail.com>
