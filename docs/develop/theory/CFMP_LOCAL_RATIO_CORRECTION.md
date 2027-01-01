# Correction to Frigerio–Moraschini's literal local volume/area minimization assertion
## Exact finite counterexample; full quantifiers
Frigerio–Moraschini arXiv:1801.05326v3 p.4 (HTML lines 82–85) assert that for every ℓ>0, among arbitrary compact truncated tetrahedra with all six internal lengths ≥ℓ, the volume divided by total truncation-triangle area attains its unique global minimum at the regular tetrahedron of edge length ℓ. This literal local assertion is false, even for every sufficiently small ℓ>0 (not just an existential threshold). It is not their labeled Conjecture 3, whose separate negative result is #1948; do not count it as new public open-conjecture KPI. It does not refute their main small-ℓ maximum-volume Theorem 1, their Corollary 2 statement, or Miyamoto's global manifold volume-to-boundary-area theorem. It corrects a purported classical input.
For δ∈(0,10^{−4}], take exact dihedral angles
a=θ12=π−4δ, θ13=θ14=θ23=θ24=θ34=δ.
All six angles are positive and every vertex sum is either π−2δ or 3δ, strictly below π. The genuine compact hyperideal angle chart (FM §1.1) gives actual unique tetrahedron Δδ, with positive finite internal lengths. Let ℓδ be its shortest internal edge. Define Aδ total truncation area. Then
Aδ=2π−2δ >5,   Vol(Δδ) ≤ 243/10000,
Vol(Δδ)/Aδ < 243/50000 < 1/24.
For *every* regular compact hyperideal tetrahedron Δ_reg, Vol(Δ_reg)/A_reg>1/24. In particular the regular tetra of edge ℓδ is strictly worse, so Δδ∈T_{ℓδ} refutes the literal assertion. Moreover ℓδ→0, ℓδ continuous positive for δ>0, so every length ℓ in a sufficiently small open interval occurs as ℓδ by intermediate value theorem, with the same strict ratio violation.

## The endpoint volume really vanishes
Primary FM Theorem2.4 (Rivin) gives continuous volume on the full closed angle polytope. For k2 symmetric face with ideal vertices 1,2, set a=θ12∈(0,π), cross angles b=(π−a)/2, θ34=0. #2114 proved by explicit complementary angle Gram and reduced Schläfli:
dV/da=−log tan(a/2).
At a=π/2, symmetric ideal face volume equals v8/2=4Λ(π/4), obtained from the path c=θ34∈[0,π/2] holding a=π/2 and b=π/4 fixed. Along it l34=arcosh(1/cos c)=log tan(π/4+c/2) and dV/dc=−l34/2, with ideal right tetra endpoint volume 2Λ(π/4). The identity ∫_{π/4}^{π/2} logtan u du=2Λ(π/4) follows by substitution and Λ(π/2)=0. Hence ∫_{π/2}^{π} logtan(a/2)da=4Λ(π/4), exactly cancelling the initial volume. The (π,0,0,0,0,0) endpoint thus has V=0 by continuity. This is also the endpoint of Δδ. No actual partially ideal tetrahedron at the endpoint is asserted; it is a continuous closed angle limit.
For priority, Nigomedyanov arXiv:2611.15179 Prop4.5 already proves k1 symmetric volume endpoint (5/2)v3 and derivative. This prior symmetric value should be credited in #2114/#2122 companions. Their new max classification / mixed-cover law / finite expansions are not the prior one-dimensional identity.

## Exact bound at a genuine finite tetrahedron
Complementary angle Gram G has diagonal1, off-diagonal −cos(complementary edge). Its principal cofactors satisfy the four-factor identity in three incident angles, as in #2114. For vertices 1,2,
−Cii=4 sinδ sin(3δ) sin²(2δ) ≥ 4*(δ/2)*(3δ/2)*δ²=3δ⁴,
using sin x≥x/2 on [0,3/10000] (Taylor or concavity). For vertices 3,4,
−Cjj=4 cos(3δ/2) cos³(δ/2)≥1/4≥3δ⁴,
using cos x≥1/2. Offdiagonal signed cofactors Cij are positive by genuine angle chart; their absolute values are at most 6, since each determinant has six signed products of three entries with absolute value≤1. Thus actual length formula gives cosh l_ij=Cij/sqrt(Cii Cjj) ≤2/δ⁴ and l_ij≤log(4/δ⁴). All comparisons uniform.
Actual Schläfli gives |V'(δ)|≤(4+5)max l/2 = (9/2)log(4/δ⁴). Since V(0)=0,
V(δ) ≤ (9/2)δ[log 4 +4 log(1/δ)+4].
Right side is increasing for δ≤10^{−4}, as derivative (9/2)(log4+4log(1/δ)) positive. At δ=10^{−4}, use log4<2 and log10<3 to get V< (9/2)*10^{−4}*(2+48+4)=243/10000. Thus ratio <243/50000 because area Aδ = sum (π−vertex-angle-sum)=4π−2(π+δ)>5.

For regular tetra dihedral angle t∈(0,π/3), V_reg≥v3 by monotonicity and continuous ideal endpoint; A_reg<4π<16. The Lobachevsky identity Λ(π/6)=(3/2)Λ(π/3) gives v3=2Λ(π/6). Since sin x<x and log(π/3)<1/3 (π<4 and log(1+u)<u), Λ(π/6)> (π/6)(1−log(π/3))>1/3 (π>3). Hence v3>2/3, ratio>1/24. Exact rational separation 243*24<50000.

As δ→0, the HH edge 34 satisfies sinh l34=sinδ sqrt(−det G)/sqrt(C33 C44), by Jacobi cofactor identity as in #2122. The denominator tends 4, det bounded since Gram entries bounded; sinδ→0, so l34→0 and hence shortest ℓδ→0. Positivity and continuous dependence follow from genuine chart. For every ℓ∈(0,ℓ_{10^{−4}}], intermediate value on the continuous extension ℓ_0=0 gives a δ∈(0,10^{−4}] with ℓδ=ℓ.

## Independent rational genuine length illustration; no common equidistant point
To expose the missing Delaunay hypothesis independently, use actual length cosh values A=t⁴ (axis 12), B=t (four cross edges), C=1+t^{−4} (axis 34), t≥2. Length Gram 1 on diagonal and minus length cosh offdiagonal splits into positive differences eigenvalues 1+A and 1+C, and sum block [[1−A,−2B],[−2B,1−C]]. Its determinant factor (A−1)(C−1)−4B²=(1−t^{−4})−4t²<0. Thus genuine compact by negative determinant criterion (Luo–Yang/actual Feng–Lin source; prior #2093). Exact axis angle cosine formulas
φ12=[2B²−(A−1)C]/[A−1+2B²],
φ34=[2B²−(C−1)A]/[C−1+2B²],
φ_cross=B sqrt((A+1)(C+1))/sqrt((A−1+2B²)(C−1+2B²)).
Their limits are −1,1,1 respectively, so actual volume→0 and A_trunc→2π. Shortest is arcosh C→0. This family does not even have a point equidistant from its four truncation planes in the common inward domain: such a timelike vector p would satisfy G coefficients Gz=−r 1 with r>0 (equal signed normal distances), giving Lorentz norm r² 1ᵀG^{−1}1. But the sum-block inverse gives
1ᵀG^{−1}1=2(2−A−C+4B)/[(A−1)(C−1)−4B²]>0 for t≥2,
since numerator 1−t⁴−t^{−4}+4t<0 (t≥2), denominator <0. Thus norm spacelike, contradiction. This does not make the tetra nongenuine; it lacks the Delaunay equal-distance premise. The angular path above supplies a quantitative finite strict ratio counterexample without needing a numeric volume computation.

## Primary scope and library-first priority
Read FM arXiv:1801.05326v3 §1.1, Thm2.4, exact p4 lines 82–85; the statement is explicitly over T_ℓ of *all* compact truncated tetrahedra. The cited Przeworski 2013 primary https://przeworskia.people.charleston.edu/papers/codimension1.pdf Thm3.5 assumes pairwise disjoint truncating hyperplanes equidistant from some point before identifying a closed Delaunay cell with truncated ultraideal simplex. Its density theorem concerns symmetric cocompact hyperplane arrangements / Voronoi–Delaunay cells; it does not justify dropping that hypothesis for an arbitrary tetra. Miyamoto 1994 is a global manifold volume theorem (valid and not challenged here). The previous protected #1948 concerns FM volume-max Conj3, #2107 finite all-six max, #2114 mixed limit, #2122 mixed finite asymptotics, #48576 actual critical min-six Gram/defect. No previous local ratio counterexample found in bounded source PR search; no assertion of exhaustive global priority. The asserted local ratio is a false supporting remark, not an originally open problem. Main CFMP unrestricted min6 already Feng–Lin negative and min7 FLW affirmative, not newly solved.
