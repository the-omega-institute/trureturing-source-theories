# Counterexample to Frigerio–Moraschini Conjecture 4.1 (fixed minimum edge, mean-angle regularization)

## Published question and scope

Roberto Frigerio and Marco Moraschini, *On volumes of hyperideal tetrahedra with constrained edge lengths*, arXiv:1801.05326v3 (11 April 2019), §4, Conjecture 4.1, https://arxiv.org/pdf/1801.05326v3 (PDF p.18). They ask if the regular tetrahedron whose dihedral angles are the arithmetic mean of the six dihedral angles of any compact truncated hyperbolic tetrahedron with all six lengths at least ℓ also has all lengths at least ℓ. This is a sufficient proposed route to their separate maximal-volume Conjecture 3. A negative answer here does **not** refute Conjecture 3 or Conjecture 4.2.

We find an exact compact, nondegenerate tetrahedron refuting this statement. The edge length data are explicit, not a numerical geometry solve:

- the three edges incident to vertex 0 have length ℓ = arcosh 2;
- the other three edges have length L = arcosh 500.

The mean-angle regular tetrahedron has all its edges strictly shorter than ℓ.

## Actual geometry

Use the original-edge cosh variables as in the protected `D5/S3/Geometry/Hyperideal/OriginalCosineDeterminantInterface.lean` actual cosine interface (same formula, not a surrogate). For target edge ij, write r = cosh l_ij, a = cosh l_ik, b = cosh l_ih, o = cosh l_kh, c = cosh l_jh, d = cosh l_jk. The dihedral-angle cosine is

    raw(r,a,b,o,c,d) = N / sqrt(D1 D2),
    D1 = r²+a²+d²+2rad−1,
    D2 = r²+b²+c²+2rbc−1,
    N  = ab+cd+rac+rbd−(r²−1)o.

This is precisely Luo–Yang, *Volume and rigidity of hyperbolic polyhedral 3-manifolds*, https://arxiv.org/pdf/1404.5365, equation (4.7), Proposition 4.4 (PDF p.16), with opposite indices relabeled. Proposition 4.4 proves that a sextuple of strictly positive lengths is realized by a genuine compact hyperideal tetrahedron if and only if every one of these six raw cosines belongs to (−1,1). In the ordinary region they equal actual dihedral-angle cosines. No extension/clamping, incomplete metric, artificial angle assignment, or zero-length limit is used.

More generally let t,u>1, and take the cosh lengths to be t on the three edges incident to vertex 0, u on the opposite triangle. The symmetry of these literal edges leaves exactly two dihedral angles, α on each star edge and β on each opposite-triangle edge.

For a star edge, substitute (r,a,b,o,c,d)=(t,t,t,u,u,u). The numerator and both denominator factors simplify to

    N=(u+1)(u+t²),  D1=D2=(u+1)(u+2t²−1),

hence cos α=(u+t²)/(u+2t²−1). For a triangle edge substitute (r,a,b,o,c,d)=(u,t,u,t,u,t). Then

    N=t(u+1)²,
    D1=(u+1)(u−1+2t²),
    D2=(u+1)²(2u−1),

so cos² β=t²(u+1)/[(u−1+2t²)(2u−1)], with positive cosine. The first cosine lies strictly in (0,1) since t²>1. The second squared cosine is also strictly in (0,1), because

    (u−1+2t²)(2u−1)−t²(u+1) = (u−1)(2u−1+3t²)>0.

Thus all six cosines lie strictly in (0,1). By Luo–Yang Proposition 4.4 the edge lengths are actual positive ordinary geometry for all t,u>1. In particular α and β both belong to (0,π/2). As an independent Gram check, the length Gram matrix with diagonal 1 and off-diagonal −t or −u has an outer-vertex sum-zero eigenspace of eigenvalue 1+u (multiplicity 2). Its remaining matrix in the orthonormal center/outer-sum basis is [[1,−sqrt(3)t],[−sqrt(3)t,1−2u]], of determinant 1−2u−3t²<0. The full Gram determinant is (1+u)²(1−2u−3t²)<0, so the tetrahedron is never on the flat boundary.

## Strict mean-angle violation by exact rational arithmetic

For a regular tetrahedron of edge cosh r>1 the same raw formula gives cos θ(r)=r/(2r−1). This is strictly decreasing in r, so the ordinary dihedral angle θ(r) is strictly increasing from 0 to π/3. This also matches Frigerio–Moraschini equation (5) and Lemma 2.2.

Now set t=2 and u=500. We have cos α=504/507, and cos² β=2004/506493. Since α is acute,

    sin² α = (507²−504²)/507² = 3033/257049 < 1/81

by the strict integer inequality 245673<257049. Hence sin α<1/9. Since α,β are both acute, their cosine product is strictly positive and sin β<1. Therefore

    cos(α+β) = cos α cos β − sin α sin β
              > −sin α
              > −1/9
              = 2(2/3)²−1
              = cos(2θ(2)).

Both α+β and 2θ(2) lie in (0,π), because β<π/2, α<π/2, and θ(2)<π/3. Strict monotonicity of cosine on that interval proves α+β<2θ(2). The arithmetic mean of the six angles is θbar=(α+β)/2<θ(2). Since θbar>0 and θ(2)<π/3, a regular compact hyperideal tetrahedron at θbar exists and has a strictly smaller cosh edge than 2, hence a strictly shorter length than ℓ. Every edge of the original tetrahedron is at least ℓ, with exactly three attaining ℓ.

This is a literal counterexample to the universal assertion of Conjecture 4.1, at its original quantifiers.

## Robustness (same theorem, not a separate conjecture)

For any fixed t>1/(2−sqrt 2), take u→∞ while u≥t. The already verified ordinary formulas give α→0 and β→π/2. Thus θbar→π/4 while θ(t)>π/4, the latter equivalent to t/(2t−1)<1/sqrt 2. Hence every fixed lower bound ℓ>arcosh(1/(2−sqrt 2)) admits these strict counterexamples for all sufficiently large u. This merely strengthens the same counterexample; no small-ℓ region or remaining volume conjecture is settled.

## Exact verification and literature priority

The companion independent reproducible integer replay reads the six edges and evaluates the actual original-cosine numerator and both denominator factors on every literal edge, checks the exact symmetric formulas, all ordinary inequalities, the strict Gram determinant, the regular cosine and sin² bound. It uses BigInt arithmetic only; no transcendental approximation is needed.

Primary statement: arXiv:1801.05326v3 §4 Conjecture 4.1, compared with original equation (5); actual geometry: Luo–Yang arXiv:1404.5365 equation (4.7), Proposition 4.4. The protected project already has the original raw-cosine determinant interface but no obvious existing result on this published mean-angle conjecture. Exact primary-literature search for the conjecture number, authors, mean-angle regularization, and counterexamples through the present cycle returned the original article and later applications, with no independently published resolution located. This does not constitute an absolute priority guarantee. We do not present a claim about maximal volume Conjecture 3 or the convex-hull Conjecture 4.2, both distinct stronger/weaker formulations.
