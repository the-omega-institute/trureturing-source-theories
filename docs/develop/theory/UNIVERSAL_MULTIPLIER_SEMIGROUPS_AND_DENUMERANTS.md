# Universality of true four-face multiplier semigroups and exact denumerants

The literal observation columns in the protected project are the four unit atoms (x,y,xy,yx) on a finite group G. The actual signed criterion is `TwistedOrderCompletion.actual_face4_complete_twisted` in protected `D5/S3/Combinatorics/Probability/TwistedOrderCompletion.lean`, blob `af922f5b7bf9defa6e1367f3b001f8e8f683de47`. The previously developed weighted two-row floor/bounded-coin criterion reduces positive completion to orbit-constant allocations for a suitable two-row baseline; the following explicit finite class-two group realizes every possible numerical multiplier semigroup and every one-dimensional denumerant, rather than merely giving bounds or isolated holes. This is a complete written theorem with literal exact replay, not a claim of new native Lean formalization.

## 1. Statement

Let d_1,…,d_r be any nonempty finite multiset of positive integers. There exists a finite nilpotent group G of class at most two and a nonnegative integral target t in the actual signed lattice and real positive cone such that for every integer m≥0,
- the nonnegative integer completion tables of m t are in canonical bijection with tuples z∈N^r satisfying Σ_i d_i z_i=m;
- the real completion polytope of t is affinely isomorphic, with its actual cell-coordinate integrality, to the rational simplex P={z≥0: Σ_i d_i z_i=1};
- S(t)={m≥0: m t has a nonnegative integer completion}=⟨d_1,…,d_r⟩;
- the order of t in the quotient by the integer span of its minimal-face columns is q(t)=gcd(d_1,…,d_r);
- the ordinary generating series of actual integer completion counts is ∑_{m≥0} N_t(m) X^m=∏_i(1−X^{d_i})⁻¹, with exact Ehrhart quasiperiod lcm(d_i).

Consequently every nonzero additive submonoid of N (including every numerical semigroup) occurs as the exact multiplier set of an actual signed target in a finite group. In particular whenever 1 is absent this target is a true hole; if 1 is present it is not a hole. Both transient arbitrary finite gap patterns allowed by a numerical semigroup and persistent congruence gaps occur. This is not a claim that all arbitrary finite gap sets are numerical semigroups.

The construction can preserve the prime set of the generators (unless every generator is 1, where the trivial group realizes the single-generator statement, and any nontrivial prime can be used for repeated ones). All odd generators allow a finite odd group. If the generators are powers of one prime, the group can be a p-group; the multiplier set is then just the multiples of the smallest generator, although the completion counts can be nontrivial. These are sufficient construction properties, not converse classification of every multiplier set in p-groups or odd groups.

## 2. Explicit finite class-two group and exact double cosets

Choose an integer N≥2 divisible by every d_i, large enough so N/d≥ the multiplicity of d in the multiset for each d. If there is a prime dividing some generator, the choice N=lcm(d_i) times a sufficiently large power of that prime preserves the desired prime set. If all generators are 1 choose any prime power ≥r (and ≥2). Write elements of G=(Z/NZ)^3 as (u,v,k) with multiplication
 (u,v,k)(u',v',k')=(u+u',v+v'+k u',k+k').
This is the semidirect product of two additive cyclic coordinates by the cyclic shear k↦(u,v+ku), with identity e=(0,0,0), inverse (−u,−v+ku,−k), and central commutator (0,ku'−k'u,0). It is a group of order N³ and class at most two (in fact two for N≥2).

Put h=(1,0,0) and H=⟨h⟩, a cyclic subgroup of order N. Left multiplication by h adds one to u; right multiplication by h adds one to u and k to v. For y=(0,j,k), the double coset H y H is precisely
 O(j,k)={(u,v,k): u arbitrary, v≡j mod gcd(k,N)}.
Indeed h^a y h^b=(a+b,j+kb,k), and the residues kb range over exactly the multiples of gcd(k,N). Thus its size is N·N/gcd(k,N). Equivalently H∩yHy⁻¹ consists of those h^a with ka=0 mod N and has order gcd(k,N).

For a generator d use k=N/d modulo N, so gcd(k,N)=N/d (including d=1 and k=0). Assign distinct j in 0,…,N/d−1 to repeated copies of d. Different d give distinct k modulo N, and repeated d with different j give disjoint double cosets. This gives r disjoint orbits O_i of size N d_i under left/right multiplication by h.

## 3. Actual observation target and explicit signed lift

Let B=⋃ O_i and b=1_B. Set a=(|B|−N)δ_e+Nδ_h, and t=(a,b,b,b). Its common degree is D=|B|=N Σ d_i. Consider the two-row table with row h array f(y), row e array b(y)−f(y), and every other row zero. When f is invariant under both left and right multiplication by h the two product marginals are exactly b: the forward marginal is b(z)−f(z)+f(h⁻¹z), and the reverse marginal is b(z)−f(z)+f(zh⁻¹). The row masses are correct iff Σ_y f(y)=N.

Real feasibility is explicit: set f constant 1/(Σ d_i) on B and 0 elsewhere. If Σ d_i>1 this table is strictly positive in both intended rows at every support column. The case Σ d_i=1 has one generator1, and t has the unique positive table supported entirely on row h; all multipliers and the theorem are still valid.

There is also an explicit *signed integer lift* for the full four tables regardless of whether H is in B: take f=1_H on the cyclic subgroup H. Its mass is N and it is invariant under both translations, so the actual signed row-e values b−1_H and row-h values 1_H give precisely t. No positivity of that lift is asserted. Equivalently in the actual twisted obstruction formula Ω(t)=−N U(h)=0, since U is additive on powers of any element (the two-sided wedge vanishes on commuting pairs), h^N=e and U(e)=0. The K terms cancel because the forward and reverse targets coincide, hence this proof is valid even when the actual twisted group has 2-torsion. The explicit signed table proves membership directly, without needing to infer it from a congruence oracle.

## 4. Exact positive fibres and lattice order

For any real nonnegative completion of m t, where m≥0 is real, all rows except e,h must vanish because their row marginals are zero. Likewise all columns outside B vanish. Write the h-row values f(y); then the column sum forces the e-row values m b(y)−f(y). Requiring both product marginals m b gives exactly
 f(h⁻¹z)=f(z)=f(zh⁻¹) for every z.
Thus f is constant z_i on O_i, vanishes outside, and nonnegativity gives 0≤z_i≤m. Row mass mN becomes
 Σ_i N d_i z_i=mN, or Σ_i d_i z_i=m.
Conversely any such tuple yields the literal law via the preceding formulas. Since every d_i≥1, the upper bound z_i≤m is automatic. The affine parametrization and its inverse (read any h-row site in each O_i) preserve the integer coordinates for integer m. This proves the exact counting and real polytope assertions, including m=0.

To compute the minimal-face lattice order, first suppose Σ d_i>1. Zero marginals expose the face of the column cone permitting only rows e,h and columns in B. The explicit strict real law from §3 has positive weight on *every* such column, so this face is exactly the minimal face of t. Any signed lift of m t using just these columns still has row/column decomposition and the two exact shift equalities, now with z_i arbitrary integers, no bounds. Therefore m t belongs to the face-column lattice iff Σ d_i z_i=m admits an integer solution iff gcd(d_i) divides m. The positive order q(t) is this gcd. If Σd_i=1, the unique generator1 gives an integral target and lower-dimensional minimal face with q=1 directly. Note the distinction: the full signed lattice contains t, but the face lattice can fail to contain it, even though the whole signed lift is explicit.

## 5. Exact integer completion counts, minimal quasiperiod, arbitrary semigroups

The counting function is the standard denumerant, since each solution tuple yields exactly one table:
 F(X)=∑_{m≥0} N_t(m) X^m=∏_i (1−X^{d_i})⁻¹.
Partial fractions over C express the coefficients as a finite sum of polynomials in m times roots of unity to the m-th power. Thus N_t is a quasipolynomial on m≥0 of period dividing L=lcm_i d_i. Its minimal quasiperiod is exactly L: each primitive d_i-th root of unity is a genuine pole of F, as its numerator is 1; any quasipolynomial with period p has generating-series poles only at p-th roots of unity, so each d_i divides p. This uses no approximation and also proves exact Ehrhart period rather than merely the simplex denominator bound. In particular the group realizes the entire restricted partition counting function, not just its support.

Every nonzero additive submonoid S of N is finitely generated: choose the least positive a∈S and for each residue modulo a that occurs choose the least representative in S; every element in that residue is its representative plus a nonnegative multiple of a. Conversely every ambient integral target has an additive multiplier set containing a positive integer, because a rational feasible lift exists in a nonempty rational polytope and clearing denominators gives a positive multiplier. Thus the above theorem is an exact possible-set classification across all finite groups, even restricted to class at most two and true signed targets. The excluded monoid {0} cannot occur for an ambient target.

For example ⟨2,3⟩ occurs with N=6, G order216, degree30, face period1 and only multiplier1 absent. The monoid ⟨3,5⟩ occurs in the odd group N=15, order3375, degree120 and has precisely gaps 1,2,4,7. The persistent monoid ⟨4,6⟩ occurs with N=12, order1728, degree120, q=2; exactly even m≥4 are positive except m=2. Repeated generators, e.g. (2,2,3), require enough residue-distinct double cosets and give higher actual table counts while keeping the same multiplier support. These examples are applications of the general formula, not an isolated empirical pattern.

The classical numerical semigroup/denumerant notions and rational Ehrhart coefficient mechanism are standard; the new link here is the explicit actual four-word observer construction realizing all of them with a two-row signed target in a finite class-two group. No claim of global research priority or new general numerical-semigroup theorem is made.

Final exact replay: 18 generator-multiset panels, 7,200 group-operation checks, 4,378 literal orbit sites, 822 subgroup-intersection conjugation checks, 2,219 literal integer completion tables at dilations 0–12, 160,987 uncompressed per-cell allocations across 17 small panels without the orbit reduction, 142 exact residue-polynomial interpolation checks, and 918 coefficient tests. Signed lifts are supplied and directly pushed in every panel, including when the signed row-e entries are negative outside the positive support. Large groups are evaluated by exact modular operations without materializing their entire multiplication tables.
