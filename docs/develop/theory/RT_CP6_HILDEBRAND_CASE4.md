# Full rational factorization on the native order-six exceptional Case 4

## Statement and original source

Every rational completely positive order-six matrix A exposed by an arbitrary positive diagonal scaling/permutation of the actual Case 4 copositive extreme matrix admits a rational nonnegative Gram factor. All ranks and missing-ray patterns, and every mixture allowed by the true copositive zero set, are included.

The primary source is Roland Hildebrand, *The extreme rays of the 6×6 copositive cone*, https://optimization-online.org/wp-content/uploads/2019/11/7489.pdf, Table1 Case4 and §5 Case4 (p21 of preprint). With c(x)=cos x, literal normalized S is

```
 1   -1    -1      1          c(φ3+φ4)    -c(φ4)
-1    1     1     -1          c(φ2)        c(φ4)
-1    1     1     -c(φ1)      c(φ1+φ2)     c(φ4)
 1   -1    -c(φ1)  1         -c(φ2)        c(φ2+φ3)
 c(φ3+φ4) c(φ2) c(φ1+φ2) -c(φ2) 1        -c(φ3)
-c(φ4) c(φ4) c(φ4) c(φ2+φ3) -c(φ3)       1
```
All φ_i>0 and total Φ=φ1+φ2+φ3+φ4<π. The minimal supports are 12,13,24 and 345,156,456. Keep A rational in original coordinates and denote D=diag(d_i)>0 so exposing matrix DSD. Permutations are rational and harmless.

## 1. Every actual triple ray is isolated

As in the prior native Cases1–3 proof, every actual nonnegative Gram factor column is an exposing zero, its principal support block PSD by the second variation, and it is a nonnegative conical combination of minimal zeros (extreme rays of its nonnegative kernel). All pair rays in normalized coordinates are p_ab=e_a+e_b. For a copositive zero p, S p≥0, so positive action on any coordinate of another zero's positive support prohibits a combination of the two.

For pair12, the fifth action is c(φ3+φ4)+c(φ2)>0; for pair13 it is c(φ3+φ4)+c(φ1+φ2)>0. Positivity follows from sum-to-product and Φ<π. All triples contain row5. For pair24, row3 action 1−c(φ1)>0 prohibits 345, and row6 action c(φ4)+c(φ2+φ3)>0 prohibits 156 and456. Thus pair/triple combinations never occur.

For triple345 and456, PSD on rows3456 would force planar Gram continuation through independent adjacent unit-vector pairs, with turns π+φ1,π+φ2,π+φ3. Their outer entry S36 would be −c(φ1+φ2+φ3), strictly smaller than actual c(φ4), contradiction. For triples156 and456, PSD on union would have S14=1 forcing identical unit Gram vectors 1 and4, contradicting S16=−c(φ4) and S46=c(φ2+φ3), distinct since φ2+φ3+φ4<π. For triples345 and156, their union contains 1,3,5; S13=−1 forces antipodal unit vectors, implying S15=−S35=−c(φ1+φ2), contrary to actual c(φ3+φ4) by Φ<π. Hence all three triple rays are mutually incompatible.

The pair-only factors can use only coordinates1234. Moreover they cannot contain both 3 and4. The only pair rays touching these respective vertices are 13 and24; PSD on their union and S12=−1 would force S34=−1, whereas actual S34=−c(φ1)>−1. Thus A34 can arise only from triple345. All relevant Gram readouts below are actual, not inferred from an artificial decomposition.

## 2. The all-three-active case

For each triple, group its actual scalar multiples into a single weighted ray term. Denote the three terms by β uuᵀ on 345, α vvᵀ on 156, and γ wwᵀ on 456, with strictly positive coefficients. Normalize u5=v6=w6=1. Write
q=u4, r=v5, s=w5, b=w4.
The actual readouts give q=A34/A35 and r=A15/A16 rational positive. We have the block equations

A66=α+γ,
A56=α r+γ s,
A55=β+α r²+γ s²,
A45=β q+γ b s,
A46=γ b.

All entries rational. Define d=A56−A66 r=γ(s−r).

The actual minimal triple generators are planar consecutive-turn kernels. In original diagonal coordinates their ratios are
q=(d5/d4) sin(φ1+φ2)/sinφ1,
r=(d6/d5) sinφ4/sin(φ3+φ4),
s=(d6/d5) sin(φ2+φ3)/sinφ2,
b=(d6/d4) sinφ3/sinφ2.
All denominators positive, because each angle and the relevant sums are in (0,π).

The sine identity sin(x+y)sin(z+y)−sin x sin z=sin y sin(x+y+z) shows s−r>0 (x=φ2,y=φ3,z=φ4), and
q(s−r)/b =
sin(φ1+φ2) sin(φ2+φ3+φ4) / [sinφ1 sin(φ3+φ4)] >1
using the same identity with x=φ1,y=φ2,z=φ3+φ4 and Φ<π. Hence d>0 and
A46−q d = γ[b−q(s−r)]<0.

Eliminate α and γ from A55 to obtain β=A55−A66 r²−d(s+r). Substitute in A45:
A45=q(A55−A66 r²−d r)+(A46−q d)s.
The coefficient of s is strictly negative, so this exact rational affine equation determines s rational. Then γ=d/(s−r), α=A66−γ, β as above are all positive rational. The remaining individual ray components are u3=A35/β, v1=A16/α, w4=A46/γ, and the already rational q,r,s. Thus all three actual rank-one grouped triple terms are rational.

## 3. Every missing support

Activity of v,w,u is equivalent to positivity of A16,A46,A35, respectively: pair-only columns avoid5,6, and these pairs are triple-unique. If only v or only w (or neither) touches6, its coefficient is A66, and its other components are determined rationally by the sixth row (or no term to remove). Subtract the entire actual rank-one term if present. The remaining possible triple u is the only factor containing5, so its coefficient (normalized fifth component one) is remaining A55, and its other components follow rationally from the fifth row. If A55=0 this term is absent.

If both v and w are active but u is absent, r=A15/A16 and s=A45/A46 are rational, since A45 now only w. The exact phase formula above still implies s−r>0. The first two block equations then yield γ and α rational, and the last readouts recover the components. This covers all seven nonempty activity patterns plus none.

In each case subtract the actual rational triple contributions. The residual is the sum of the original pair-only Gram columns, so rational CP on coordinates1234. The known rational CP factorization theorem for order≤4 (Berman–Shaked-Monderer 2025 Theorem2.7(b), https://cot.mathres.org/issues/COT202523.pdf, crediting 2018) applies directly. Extend by zeros and reinsert rational triple rays with four rational squares per coefficient. This establishes the stated full exposed-face theorem.

## Scope

This is another complete native exceptional support family in the genuine six-dimensional classification, not a solution to the general order-six question of Eriksson Dec28 2026 v2 §7 item2. No premise that actual A has a square factorization, positive definite rank, or all entries positive, and no separate global priority claim.
