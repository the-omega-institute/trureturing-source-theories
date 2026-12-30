# Native Case6 rational recovery if the actual pair/triple mixing is present

A rational CP matrix A of order six exposed by a scaled/permuted genuine Case6 Hildebrand exceptional copositive extreme matrix has a rational nonnegative Gram factorization whenever A16>0 in the chart labels below (equivalently A15>0). All ranks and other activity patterns allowed. This is a conditional exposed-face region, not the entire Case6 theorem.

Primary supplier: Roland Hildebrand, *The extreme rays of the 6×6 copositive cone*, https://optimization-online.org/wp-content/uploads/2019/11/7489.pdf, Table1 and §5 Case6. Write c=cos. Normalized S is

```
 1  -1  -1  c(φ2) c(φ1) c(φ5)
-1   1   1  -c(φ2) c(φ2+φ3) c(φ2+φ4)
-1   1   1  c(φ1+φ3) -c(φ1) -c(φ5)
 c(φ2) -c(φ2) c(φ1+φ3) 1 -c(φ3) -c(φ4)
 c(φ1) c(φ2+φ3) -c(φ1) -c(φ3) 1 c(φ1+φ5)
 c(φ5) c(φ2+φ4) -c(φ5) -c(φ4) c(φ1+φ5) 1
```

All φ_i>0, φ1+φ3+φ5<φ4 and φ2+φ4+φ5<π. Thus φ1+φ2+φ3<π as well. The minimal supports are pairs12,13 and triples U245,V345,W246,Z356.

## 1. Actual compatibility

All actual factor columns are exposing zeros and their support principal blocks PSD, by copositivity and second variation. Every zero decomposes into nonnegative sums of minimal rays since its nonnegative PSD kernel is polyhedral. Pair12 has positive action at row5 and row6: cosφ1+cos(φ2+φ3)>0 and cosφ5+cos(φ2+φ4)>0. Every triple contains one of these, hence pair12 incompatible with all four. Pair13 has positive row4 action cosφ2+cos(φ1+φ3)>0, so incompatible with U,V,W. Its action on rows356 is zero, so it can mix with Z (indeed each such pairwise zero sum remains a zero).

All triple pairs incompatible. If a triple containing row2 (U,W) and a triple containing row3 (V,Z) mix, their union includes rows2,3,4 (at least the first triple includes4). S23=1 forces identical unit Gram rows, yet S24=−cosφ2 differs from S34=cos(φ1+φ3), contradiction from the total bound. For U,W, PSD on rows2456 would force S56=cos(φ4−φ3) by continuing the two consecutive planar triangles on common rows2,4. The actual S56=cos(φ1+φ5) is strictly larger since φ4−φ3>φ1+φ5, with both angles in (0,π). For V,Z, PSD on rows3456 would force S46=−cos(φ3+φ1+φ5) by the consecutive path4–5–3–6, while the actual −cosφ4 is strictly larger by φ4>φ3+φ1+φ5. These six pairs exhaust triple–triple combinations. The planar continuation is valid because all indicated adjacent angles have sine nonzero and each triple Gram rank two.

Therefore all U,V,W factors are pure rays; all remaining factors lie in the real span of the two pair rays and Z. In those remaining factors the only possible nonminimal mixing containing Z is with pair13. Only such mixing can contribute to A15 or A16, and if it does both entries are positive. This establishes the equivalence in the statement.

## 2. Recover the pure W group and the Z moments

Expose DSD with D=diag(d_i)>0. The actual Z ray has positive coordinates3,5,6; write x=Z5/Z6. Any actual column containing Z has row5=x·row6 because possible extra pair13 has support1,3. Therefore x=A15/A16 is rational positive in the stated region. Also only Z-containing factors contribute A56. Their total row6 squared mass is γ=A56/x rational positive, and their total row5 squared mass is γ x² rational. No individual ray rationality is assumed.

The only other type containing row6 is W246. Its total row6 squared mass is δ=A66−γ≥0, rational. If δ>0, its normalized ray with row6=1 has row2=A26/δ and row4=A46/δ, since these reads are unique to W. Thus the entire grouped W rank-one contribution is rational and can be removed. If δ=0 no W occurs. Let A' be the resulting rational Gram.

## 3. Recover pure U,V using two actual moments

Row4 now occurs only in U245,V345. Normalize these rays to row4=1 with weights α,β and fifth ratios r,s respectively. Let the corrected moments be
M0=A'44=α+β,
M1=A'45=αr+βs,
M2=A'55−γ x²=αr²+βs².
The only other contribution to row5 was the known Z fifth mass. U is active iff A'24>0 (equiv A'25>0), since no other remaining type has row2 and4. If active, r=A'25/A'24 rational. V active iff A'34>0. If both active, actual sine kernels give
r=(d4/d5) sinφ2/sin(φ2+φ3),
s=(d4/d5) sin(φ1+φ3)/sinφ1,
so s>r by sin(φ1+φ3)sin(φ2+φ3)−sinφ1 sinφ2=sinφ3 sin(φ1+φ2+φ3)>0. Therefore M1−rM0=β(s−r)>0 and s=(M2−rM1)/(M1−rM0) rational. Recover β=(M1−rM0)/(s−r), α=M0−β rational. The remaining outside coordinates are U2=A'24/α, V3=A'34/β, rational. If exactly one active, its weight is M0 and its ratio M1/M0, with unique row4/outside readout; if neither no group to remove. These formulas recover the actual pure groups including all missing-ray patterns.

## 4. Low-rank residue

Subtract the actual rational W,U,V terms. The remaining matrix is rational CP (sum of the original other columns), and its real rank is at most three since every remaining column is a linear combination of the two fixed pair rays and fixed Z ray. Eriksson Dec28 2026 v2 Theorem1.3 proves rational CP factorization for arbitrary order and rank≤3 (primary DOI10.5281/zenodo.25744985, https://airr.science/papers/ARR-2026-3FW443B13483D80D/versions/v2/ARR-2026-3FW443B13483D80D-v2.pdf). Apply it exactly to this rational residue and reinsert rational weighted U,V,W terms using four rational squares. This establishes the theorem.

## Unresolved pure-triple normalization (not claimed)

If A16=A15=0, all Z-containing factors must be pure. The above ratio extraction is then unavailable. In the all-four-active pure sector, writing δ=W row6 squared mass and γ=A66−δ, the unknown U/V fifth ratios satisfy
r=A25/(A24−A26 A46/δ), s=(A35−A36 A56/γ)/A34.
The corrected moments M0=A44−A46²/δ, M1=A45, M2=A55−A56²/γ must obey M2−(r+s)M1+rs M0=0. Clearing denominators gives a quadratic in δ with rational coefficients in general. Establishing actual rationality or constructing a physically valid irrational root with all A entries rational remains work; neither conclusion follows merely from this quadratic. In particular the general order-six question in Eriksson §7 item2 remains unresolved here.
