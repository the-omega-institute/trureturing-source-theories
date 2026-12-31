# Complete classification of Glampe et al. Eq. (9)–(10) gibonacci polynomial multipliers

## Source, exact question, library-first prior work
Glampe, Joshi, Malla, Richey and Wright, Polynomial Identities for Generalized Fibonacci Sequences, arXiv:2610.15131v1 (10 October 2026), §1 Eq. (9)–(10) and §5, https://arxiv.org/html/2610.15131v1. The authors ask exactly which integer recurrence sequences G and positive multipliers k admit a degree <=k polynomial expressing G_kn in G_n, allowing each coefficient an individual parity sign, and how coefficients can be obtained. This is a broad classification problem, not just the known Fibonacci/Pell odd-power identities. We solve the exact entire domain. No assumptions of nondegeneracy, positivity, nonsquare discriminant, coprimality or unit product.

Protected native dev 887e60ddfd881ae9112e6cd6e7ff7be501cc1c22 and source dev 844aec9206fcd7e234e68fa786ecef2ed0420ab3 filename checks. Actual protected Problems/glampe-2026-six-period-multipliers.md and Library/RecurrenceAlgebraic/glampe2026polynomial.md both explicitly state that general Eq.9 classification remains open in this development. Credit D5/S1/Recurrence/GlampeSixPeriodMultipliers.lean, which proves only seed (1,0), parameters (t,-t²), |t|>=2, k≡1 mod6. Our full theorem recovers that branch; no separate KPI for it. Prior work: original paper Thm1 uses Girard–Waring for a geometric sequence, opposite Binet coefficients and odd k, or equal Binet coefficients, with factors (-s)^{ni} (not always parity alone); Thm2 gives coefficients depending on n, Cor3/4 handle a unit root, Prop5 gives repeated-root arithmetic/geometric cases. Martinjak–Vrsaljko arXiv:1508.04953 (2015), Miskolc Math Notes 18 (2017) doi:10.18514/MMN.2017.1776, Pell and generalized Pell odd multiplier identities, credited by original. A targeted title/author/“gibonacci polynomial identity classification” search found no exhaustive converse beyond original or the protected six-period subfamily. Bounded priority screen, not absolute worldwide guarantee.

## Exact classifier, all characteristic-zero fields
Let integers a,b,r,s with (a,b)≠(0,0) and rs≠0; G_0=a, G_1=b, G_(n+2)=rG_(n+1)+sG_n. For positive integer k, the desired identity is
 G_kn = sum_{i=0}^k c_i (-1)^{n e_i} G_n^i   for all n>=0,
where c_i belong to a characteristic-zero field K, and e_i∈{0,1} fixed. Introduce D=r²+4s. Follow this ordered test:

1. k=1: always yes. Geometric test a≠0 and b²=r a b+s a²: always yes; witness G_kn=a^{1-k}G_n^k.
2. D=0 (repeated root ℓ=r/2∈Z\{0}): yes exactly when |ℓ|=1, since nongeometric case remains.
3. A unit root ±1: test 1-r-s=0 or 1+r-s=0. Always yes.
4. D>0 and |s|=1 (real reciprocal/conjugate-reciprocal roots): yes iff 2b=ra or (a=0 and k odd).
5. D<0 and r²/(-s) belongs to {1,2,3} (the torsion-ratio cases). Put q=3,4,6 respectively and L=2q.
   5a. s=-1: period 3 or 6, necessarily r=±1. Yes iff whenever i,j∈{0,2,4} satisfy G_i=G_j, one has G_ki=G_kj. An interpolation polynomial of degree at most 2 supplies all coefficients.
   5b. -s>1: For parity p∈{0,1}, choose any n_p∈[0,L) of parity p such that G_(n_p)≠0 (these always exist), and define rational C_p=G_(k n_p)/G_(n_p)^k. Yes iff both conditions hold:
       G_kn=C_p G_n^k for every 0<=n<L of parity p, for both p;
       C_1=C_0 or C_1=-C_0.
     Witness only degree k, coefficient C_0, parity bit chosen by sign (if both zero either).
6. Every remaining case: no.

This is an explicit finite algebraic classifier in integer inputs, independent of the size of the index n. Except the two periodic finite tests involving at most 12 residues, every test is a direct equation or inequality in seed and recurrence coefficients. In particular when no root-of-unity degeneracy or unit root/product exists, a nongeometric sequence has no nontrivial polynomial multiplier. All affirmative cases have rational coefficients, as shown below.

## Preliminary reduction and identities
Fix any sign mask e. The identity is an infinite linear system in k+1 unknown c_i with rational entries. The rows of its augmented coefficient matrix span a finite-dimensional Q-space. Choose finitely many rows spanning it. Elementary rational elimination then shows: if the finite system admits a solution over any characteristic-zero extension field, it admits one over Q, which solves all rows. Necessity may thus be proved over C, and all coefficient witnesses can be taken rational (explicit formulas below, or this reduction).

For D≠0 let α,β be distinct nonzero roots of X²-rX-s, and write G_n=Aα^n+Bβ^n with A=(b-aβ)/(α-β), B=(aα-b)/(α-β). Geometric iff one of A,B vanishes. In all D (including repeated), a≠0 and b²=rab+sa² is precisely the geometric condition: b/a is a nonzero characteristic root and induction gives G_n=a(b/a)^n. Conversely nonzero geometric sequence must start with a≠0 and satisfy this equation. Hence below A,B nonzero in distinct case.

For each parity the proposed identity is an ordinary polynomial P_p(X)=sum c_i(-1)^{p e_i}X^i; its coefficients of corresponding degree agree up to sign, including simultaneous zeros. Conversely any such polynomial pair defines a sign mask.

## Repeated-root case
D=0 gives ℓ=r/2 nonzero integer (r² divisible by 4). The sequence has form G_n=(a+dn)ℓ^n, d=b/ℓ-a nonzero in nongeometric branch. For ℓ=1 use G_kn=kG_n+(1-k)a; for ℓ=-1 use
 G_kn=k(-1)^{(k-1)n}G_n+(1-k)a(-1)^{kn}.
Both allowed, rational, explicit.

If |ℓ|>1, restrict to even n. Then G_n grows in magnitude as |d|n|ℓ|^n, while G_kn grows as |d|kn|ℓ|^{kn}. If polynomial P_0 nonzero has degree m, taking exponential growth rates forces m=k, since lower m gives exponential mismatch (m<=k). But P_0(G_n)/(G_n^k) tends to its nonzero leading coefficient; G_kn/G_n^k tends to zero since k>=2 and its magnitude is asymptotic to k|d|^{1-k}n^{1-k}. Contradiction. Zero polynomial also impossible.

## A root equal to 1 or -1
Assume β∈{1,-1}; the other root α is integer, different from β. In nongeometric case A,B nonzero. Direct expansion gives
 G_kn=A^{1-k}(G_n-Bβ^n)^k+Bβ^{kn}.
Degree i>=1 coefficient is binom(k,i) A^{1-k}(-B)^{k-i} β^{n(k-i)}; degree zero coefficient is [A^{1-k}(-B)^k+B] β^{kn}. Since β=±1, each multiplier is an allowed fixed parity sign, and A,B are rational. This recovers original Cor3/4 (with constant term including both summands).

## Real reciprocal/product-unit roots
Assume D>0, |s|=1, no unit root. Reorder |α|>|β|, hence |α|>1. For even n one has β^n=α^{-n}. Write x=α^n; infinitely many distinct nonzero x, and the even identity becomes equality of Laurent polynomials
 P_0(Ax+B/x)=A x^k+B x^{-k}.
Left invariant under x→B/(Ax); target invariant iff
 A^{k-1}=B^{k-1},
by comparing x^k or x^{-k} coefficients. Since A,B real nonzero, this is equivalent to A=B or (A=-B and k odd). The seed tests are A=B iff 2b=ra, A=-B iff a=0. This proves necessity for full parity formulation, not just a particular coefficient pattern.
For sufficiency define Dickson polynomial D_k(z,w) by D_0=2, D_1=z, D_j=zD_(j-1)-wD_(j-2). By induction D_k(x+y,xy)=x^k+y^k; its monomials are constant multiples of z^{k-2j}w^j. Then
 G_kn=A^{1-k} D_k(G_n, AB(-s)^n).
Each w^j contributes a fixed parity sign because (-s)=±1. This is exactly permitted. A^{1-k}(AB)^j is rational: if irrational roots, Galois exchanges A,B and A^{k-1}=B^{k-1}, hence fixed; if rational already rational. Standard Girard–Waring identity recovered.

## Torsion-ratio case: exact order recognition
For D<0 roots are complex conjugate, αβ=-s=C>0 integer. If ζ=α/β is root of unity, then ζ+ζ^{-1}=r²/C-2 is rational algebraic integer, hence integer in [-2,2]. Since r≠0 and D<0, it lies strictly between -2 and 2; hence it is -1,0,1. Conversely at these three values ζ satisfies ζ²+ζ+1=0, ζ²+1=0, ζ²-ζ+1=0 respectively, of exact orders q=3,4,6. Consequently α^{2q}=β^{2q}=C^q=M, a positive integer, and G_(n+L)=M G_n for L=2q. This proves the classifier does not need an oracle for complex roots.
If C>1, M>1. On any fixed residue n=j+Lh, G_n=M^h G_j and G_kn=M^{kh} G_(kj). For a fixed parity choose a representative G_j≠0. Even such exists since G0≠0 or G2=rb≠0; odd exists since G1≠0 or G3=rs a≠0. The equality P_p(M^hG_j)=M^{kh}G_(kj) for infinitely many h forces P_p(X)=C_p X^k by ordinary polynomial uniqueness (also if G_(kj)=0). Thus both parity polynomials are monomials with only degree k, and all L residue equalities and C_1=±C_0 are necessary. Conversely they suffice by the scaling relation for all h≥0. All arithmetic is rational, no numerical root approximations.

If C=1, D<0 forces r=±1. For r=1, G_(n+3)=-G_n, period divides six; for r=-1 G_(n+3)=G_n, period divides three (verify first two values then recurrence). The three even residues 0,2,4 span all even values modulo six. A polynomial P_0 requires consistent output on repeated inputs, exactly the criterion stated. If consistent, rational Lagrange interpolation yields P_0 degree at most two, hence <=k (k=1 preempted). For r=1, every odd residue n is m+3 modulo six for an even residue m, giving G_n=-G_m and G_kn=(-1)^k G_(km); thus choose P_1(X)=(-1)^k P_0(-X), obtained by individual parity sign multipliers e_i≡k+i (mod 2). For r=-1 choose P_1=P_0, since period three. This fully includes zero or repeated input values.

## Nonexistence in every remaining branch
We prove two simple obstructions and exhaust possibilities. Use n=2m, squared bases x=α²,y=β². If multiplicatively independent, all x^i y^j for i,j≥0 are distinct (including the target x^k,y^k). A finite family of sequences z^m for pairwise distinct nonzero z is linearly independent by Vandermonde evaluation at m=0,...,d-1. Expand P_0(Ax^m+By^m). Comparing the coefficient of base x^k forces leading c_k A^k=A, hence c_k≠0. But comparing the mixed base x^{k-1}y forces k c_k A^{k-1}B=0 since only the degree-k term produces that exponent pair and neither target is mixed. Contradiction for k>=2.

If D>0 and nonsquare, α,β real quadratic conjugates. Any multiplicative dependence x^u y^v=1 with integers (u,v)≠(0,0) implies, by quadratic conjugation, y^u x^v=1, hence x^{u²-v²}=1. Since |α|≠|β| (distinct roots, r≠0) and max(|α|,|β|)>1 (integer nonzero product), reorder so |α|>1; then u²=v². If u=v≠0, (αβ)^{2u}=1 gives |s|=1 (already handled). If u=-v≠0, (α/β)^{2u}=1 contradicts unequal absolute values. Thus remaining real nonsquare roots multiplicatively independent.
If D>0 square, the distinct rational roots are integers (monic polynomial). Without a unit root their absolute values are >=2, and unequal because r≠0. Reorder x>y>1. By asymptotic comparison of even subsequence, leading term must have degree k and c_k=A^{1-k}. Subtract pure leading term A x^{km}; divide equality by (x^{k-1}y)^m. On RHS (polynomial expansion) the leading mixed term tends to nonzero k c_k A^{k-1} B=k B; all other mixed terms decay geometrically since y/x<1, and all lower-degree terms decay since their largest possible base is x^{k-1}<x^{k-1}y. On LHS remaining term B y^{km} tends to zero after the same division, another contradiction. This argument handles multiplicatively dependent integer roots too.
If D<0, roots conjugate with squared bases x,y of coincident modulus C>=1. When C=1, r=±1 and torsion ratio already handled. When C>1, any dependence x^u y^v=1 forces u+v=0 by taking absolute values, so (α/β)^{2u}=1 and ratio torsion, also handled. Thus the remaining nonreal roots are multiplicatively independent and impossible. All cases exhausted.

## Additional exact scope and replay
This is a full iff classification of Eq(9)–(10) including coefficient construction, not just an example or finite list of k. It also explains why the source's every-other-degree pattern is not general: the root-one example G_n=2^n+1 (a,b,r,s=2,3,3,-2) gives G_kn=(G_n-1)^k+1 with all coefficients of degrees 1..k nonzero. The paper already gives an example of consecutive degrees, so no additional priority claim for that observation.

The separate exact Python checker implements the ordered classifier and compares directly to rational linear-system feasibility for all 2^(k+1) sign masks, using the first N=(k+1)(k+2)+4 indices. This is an exact finite equivalence: each residual is an exponential-polynomial satisfying a monic constant-coefficient recurrence of order at most N. Indeed for distinct roots, each G_n^i has at most i+1 exponential bases; with all signs, the combined bases over i=0..k number at most 2 sum(i+1); repeated roots yield each signed base with polynomial degree i, giving the same upper bound on summed multiplicities; target G_kn adds at most 2 (the larger +4 safe). An identically zero initial N-block forces all by recurrence induction. Finite controls independently confirm 684 exact mask feasibility panels, 237 admitted, across seven categories; 840 protected subfamily multipliers for t=-8..-2 or2..8, k=1..60 reproduce k≡1 mod6 exactly. Python EXIT0. This replay is diagnostic; proof establishes universal theorem. No native Lean kernel assertion yet.


# Glampe full gibonacci multiplier theorem: exact symbolic torsion-ratio refinement

This supplements the main complete proof of Glampe et al. arXiv:2610.15131v1 Eq(9)–(10), same research result, not a separate KPI. The previously proved finite residue classifier can be sharpened to a literal closed congruence formula for every allowed k. Use the main proof for all non-torsion branches and for the derivation of the monomial/periodicity constraints. We now eliminate every finite residue test algebraically.

## Updated final classifier (all integer seeds a,b, coefficients r,s nonzero, nonzero seed pair, positive k, arbitrary characteristic-zero field)
Follow ordered branches:
1. k=1 or geometric a≠0, b²=rab+sa²: yes.
2. D=r²+4s=0: yes iff |r|=2.
3. Unit root 1-r-s=0 or 1+r-s=0: yes.
4. D>0, |s|=1: yes iff 2b=ra or (a=0 and k odd).
5. D<0 and r²/(-s)∈{1,2,3}, define C=-s and q=3,4,6 corresponding to these ratios:
   - C=1 (necessarily r=±1): yes unless k≡2 mod3 and (b=2ra or b=-ra).
   - C>1, q=3 (thus C=r²): if a=0, yes iff k is odd or 3 divides k. If a≠0 and (b=0 or b=ra), yes iff k≡1 mod6. Otherwise no (k=1 was already admitted).
   - C>1, q=4 or q=6: yes iff a=0 and q divides k (k=1 already admitted).
6. All other cases no.
Thus every recurrence's entire multiplier set is an explicit union of residue classes, possibly with the isolated admitted multiplier 1. A uniform eventual period is 12: only moduli 2,3,4,6 occur. There is no numerical root calculation, unbounded search, or residual equality test in this final classifier.

## Main new lemma: positive power dynamics on a finite support
For the nonunit torsion branch C>1, L=2q, let t=sqrt(C)>1, h_j=G_j/t^j. The main proof showed that h is L-periodic, and every identity with k≥2 has parity polynomials C_0 X^k and C_1 X^k for scalars C_1=±C_0. Consequently
 h_(kj)=C_(j mod2) h_j^k.
If the common absolute scalar is zero, then every G_(kj)=0. Conversely that is exactly a=0 and q|k: at j=0, G0=0 forces A=-B≠0 in Binet form; G_k=0 iff (α/β)^k=1, whose exact order is q. In this case the zero polynomial is a valid witness.

Otherwise let c=|C_0|=|C_1|>0. The nonempty finite set of indices S={j mod L:h_j≠0} is preserved forward by f(j)=kj mod L, because h_(kj)≠0 iff h_j≠0. Put x_j=|h_j|>0 for j∈S. Then
 x_(f(j)) = T(x_j), T(x)=c x^k.
Each forward f-orbit in S eventually repeats, so its associated T-orbit reaches a periodic cycle. T is strictly increasing on positive reals and has unique positive fixed point x_*=c^(-1/(k-1)). A strictly increasing self-map of an ordered set cannot have a nonfixed periodic point: if T(x)>x all subsequent iterates strictly increase, and if T(x)<x all strictly decrease. Thus the eventual periodic point is x_*. Since T is injective and T(x_*)=x_*, every predecessor equals x_*, including the original x_j. In particular **all nonzero |h_j| are equal**. This argument does not require gcd(k,L)=1; multiplication on the residue support need not be bijective.

## q=4 or 6 nonunit: no nonzero target beyond multiplier 1
The normalized sequence satisfies h_(j+2)=λ h_(j+1)-h_j, λ=r/sqrt(C) with |λ|=sqrt(2) or sqrt(3). Assume all its nonzero absolute values equal d>0.
- If h_0=0, then h_1≠0 and h_2=λh_1 has larger absolute value, contradiction.
- If h_1=0, then h_0≠0, h_2=-h_0, h_3=λh_2 contradicts equal absolute values.
- If both initial values are nonzero, h_0,h_1∈{±d}; |h_2|/d is either |λ|+1 or |λ|-1. Neither is 0 or 1 because 1<|λ|<2. Contradiction.
Hence only zero targets a=0,q|k can occur for k≥2, and they are already sufficient. Exact root inequalities here are just 1<sqrt(2),sqrt(3)<2.

## q=3 nonunit: the three exceptional seed rays
Here C=r², use signed scale r rather than sqrt(C): v_j=G_j/r^j, with initial (a,d) where d=b/r. Then v_(j+2)=v_(j+1)-v_j, period divides six with vector (a,d,d-a,-a,-d,a-d). The absolute values equal those of h, and the identity transforms directly to v_(kj)=C_(j mod2) v_j^k since r^(kj)=(r^j)^k, even if r<0.

If a,d,d-a are all nonzero and |a|=|d|=|d-a|, then d=a or d=-a, giving |d-a|=0 or 2|a|, contradiction. Thus a nonzero target for k≥2 requires one of a=0,d=0,d=a. Conversely on any one of these three rays, all nonzero absolute values are equal. For the remaining exact sign tests, divide v by the nonzero scale d (if a=0) or a (otherwise), obtaining a normalized w_j in {0,±1}. Multipliers k with allowed fixed parity scalars are determined entirely by k mod6 and parity of k, because w_j^k is either w_j (odd k) or its square (even k). Multiply any witness scalar by the scale^{1-k} to restore v then G.

A. a=0, d≠0: w=(0,1,1,0,-1,-1).
- k≡0,3 mod6 give identically zero targets (q|k).
- k≡1 mod6 gives w_(kj)=w_j, k odd; k≡5 gives w_(kj)=-w_j, k odd. Both parity scalars can be the corresponding same sign.
- k≡2: even indices j=2,4 have w_j^k=1 but w_(2k)=-1 and w_(4k)=+1. Contradiction for even scalar. k≡4 swaps the signs and also impossible.
Hence k odd or 3|k.

B. d=0, a≠0: w=(1,0,-1,-1,0,1). Because w_1=0, we need w_k=0, limiting k mod6 to 1 or4. Residue1 works with scalar1, while residue4 gives k even and w_(2k)=w_2=-1 versus w_2^k=1; index0 fixed sets even scalar1. Impossible. Thus k≡1 mod6 (this gives protected original b=0 theorem).

C. d=a≠0: w=(1,1,0,-1,-1,0). Because w_2=0, require 2k mod6 in {2,5}, hence 2k≡2 mod6, so k≡1 or4 mod6. Residue1 works; residue4 gives k even, index4 maps to 4, w_(4k)=-1 versus w_4^k=1, while index0 forces even scalar1. Impossible.

If none of the three rays holds, only k=1 survives because a≠0 precludes zero targets. This proves the q3 branch completely.

## Unit-modulus periodic case C=1
Now r=±1, s=-1, put d=b/r. The even-index residues 0,2,4 are x=a, y=d-a, z=-d; their sum is zero. For k≡0 mod3 output on these residues is constant x; for k≡1 it is identity; k≡2 swaps y,z and fixes x. The first two are always consistent maps of the input values. In case k≡2, consistency fails exactly if x=y≠z or x=z≠y. The all-equal possibility implies x=y=z=0, hence both seeds zero and excluded. Equal y=z is harmless since they are swapped with each other. Therefore failure iff (d=2a or d=-a) and k≡2mod3. Since d=b/r and r=±1, these are precisely b=2ra, b=-ra. Otherwise the main proof's rational interpolation of degree <=2 and parity sign transport gives the witness (no need to invoke any general polynomial existence assumption). For k=1 original identity obvious.

## Coefficients and scope
All witnesses remain explicit rational coefficients. Zero branch has every c_i=0. Nonunit q3 positive normalized w case has only c_k=± scale^{1-k}, all other c_i zero, all sign bits false; choose scale from the seed ray above. Unit periodic branch interpolates on at most three even input values, P_odd either P_even (r=-1) or (-1)^k P_even(-X) (r=1), signs per degree. All other branches use witnesses of main proof. This fully resolves original exact elementary classification, including which k and how to compute coefficients, rather than a bound on their number. General higher-order recurrences remain outside this question.

## Evidence
Main exact linear-system checker and protected replay remain unchanged (684 masks, 840 special). Separate symbolic replay compares the explicit congruence formula to the independently established finite residue criterion over both signs of r, C=1 and nonunit q3/q4/q6, all seeds in [-6,6]^2 except zero, k=1..60. It also checks exact periodic/scaling seeds and admitted monomial witnesses. This replay does not replace the analytic proof.


# Independent review of Glampe et al. Eq. (9)–(10) entire polynomial-multiplier classification

Verdict: PASS. Entire literal public domain, with all characteristic-zero coefficient fields covered through rational reduction; no mathematical gap found. This settles the public classification question, not merely the previously protected one-parameter six-period family. No WSS-prime existence or distribution claim; no claim of native Lean compilation.

## Literal source
Primary Glampe, Joshi, Malla, Richey, Wright, arXiv:2610.15131v1, 10 Oct 2026, https://arxiv.org/html/2610.15131v1, §1 equations (9)–(10), indexed lines 60–66, defines integers a,b,r,s, nonzero seed pair, rs≠0, and asks precisely which such sequences and multipliers k admit a degree at most k polynomial identity G_(kn) in G_n with coefficients allowed only individual n-parity sign factors. The paper includes positive multipliers (Theorem 1). Lines 147 and 208 distinguish its more general n-dependent identities from the specific factor (-1)^n identity. §5 lines 290–292 explicitly leaves other identities open. The audit does not silently extend to r=0, s=0, all-zero seed, negative k, all geometries, or arbitrary n-dependent coefficients. Existing protected six-period seed family and original Theorems 1–2, Corollaries 3–4, Prop.5 are credited, not claimed as new.

## Independent analytic checks
Read complete proof the accompanying dossier and checked every implication independently.

1. Rationality reduction sound: augmented rows of the fixed-mask system lie in finite-dimensional Q space; any solution over char-zero field implies consistency of finite spanning subsystem, hence rational solution via elimination, solving all rows. Thus complex analysis of roots does not restrict general coefficient field. Sign-mask equivalence to two parity polynomials whose corresponding coefficients differ by ± signs with matched zeros is exact.
2. k=1 and geometric branch complete: if a≠0 and b²=rab+sa² then b/a is a characteristic root, nonzero by s≠0; induction gives G_n=a(b/a)^n. Conversely a nonzero geometric sequence must have a≠0 and that equality. Distinct roots both Binet coefficients nonzero after preemption; repeated root d≠0.
3. Repeated root ℓ=r/2∈Z\{0}: ℓ=±1 exact affine identity with appropriate independent signs. For |ℓ|>1 and k≥2, even subsequence is (a+2dm)ℓ^{2m}; exponential growth forces degree k but the ratio G_kn/G_n^k→0, contradicting nonzero leading coefficient. Zero polynomial impossible by eventual nonzero target.
4. Unit-root branch: β=±1, α integer distinct, exact expansion A^{1−k}(G_n−Bβ^n)^k+Bβ^{kn}. Constant combines both contributions with common β^{kn}; each degree's sign separately correct, including negative roots and k parity. All coefficients rational.
5. D>0, |s|=1, no unit root: even n makes β^n=α^{-n}. Actual equality extends to a Laurent polynomial since x=α^n is infinitely many distinct positive numbers. Substitution x→B/(Ax) leaves Ax+B/x invariant. Leading/exterior coefficients on target force A^{k−1}=B^{k−1}; since A,B nonzero real, iff A=B or A=−B with odd k. Seed equivalences 2b=ra or a=0 respectively exact. Dickson recurrence identity D_k(x+y,xy)=x^k+y^k gives witness and same coefficient equality enforces target for both parity classes, with allowed signs from (-s)^n. Galois symmetry ensures rational coefficients for nonsquare D.
6. D<0, C=-s>0: conjugate roots give ζ+ζ^{-1}=r²/C−2. Root-of-unity ratio implies rational algebraic integer, hence (as r≠0,D<0) exactly −1,0,1. Conversely primitive orders 3,4,6 respectively. α^(2q)=β^(2q)=C^q, positive. For C>1, each parity contains a nonzero G_j among its L=2q residue classes (if G0=0 then G2=rb≠0; if G1=0 then G3=rsa≠0). Restriction to one such residue gives infinitely many distinct M^hG_j, forcing unique monomial P_p=C_p X^k, including the zero-polynomial case. All residue tests and parity coefficient comparison C1=±C0 then necessary and sufficient. No root approximations. For C=1 only r=±1: periodic 3, or antiperiodic shift3 period6. Even repeated input outputs must agree; rational interpolation of at most three points gives degree≤2, permitted since k=1 preempted. Odd-class polynomial is identical for r=-1, and (-1)^k P0(-X) for r=1. This realizes allowed independent degree signs and handles repeated/zero inputs.
7. Remaining negative branches exhaustive. Distinct exponential bases yield Vandermonde linear independence; mixed base x^(k−1)y appears with nonzero coefficient unique to degree k once x,y multiplicatively independent. Real nonsquare roots: conjugating any relation x^u y^v=1 and eliminating y yields x^(u²−v²)=1. Reorder so x>1 (unequal absolute values by r≠0 and nonzero integer product). Thus u=±v, forcing |s|=1 (preempted) or equal absolute roots (impossible). Real square D gives integer roots, both |root|≥2 after unit preemption and unequal moduli. Largest mixed base x^(k−1)y dominates every lower-degree base because y>1, and all remaining mixed higher-degree terms are exponentially smaller; initial leading comparison and subtraction prove contradiction even when integer roots multiplicatively dependent. Complex conjugate roots with C>1 admit multiplicative dependence only if u+v=0 by absolute values, then torsion ratio (preempted). C=1 is already torsion. All possibilities exhausted.

## Untouched independent executable replay
Fetched complete Python bytes from the accompanying dossier and ran them unchanged through python -B -c in independent attached environment. EXIT 0. Exact output:
PASS 684 exact linear mask controls 237 admitted {'reciprocal': 54, 'periodic': 54, 'repeat': 84, 'geo': 30, 'torsion': 198, 'unit-root': 106, 'nondegenerate': 158} protected-specialization 840

The code's independent direct rational rank test is mathematically exact on its checked parameters, not a heuristic finite-sample fit: each residual is a linear combination of exponential-polynomial sequences of recurrence order at most 2*sum_{i=0}^k(i+1)+4, including repeated roots and signs; a zero initial block of this many terms implies the entire residual zero via the monic recurrence. The integer rank routine uses gcd-normalized fraction-free eliminations, computes rank over Q, and tests all 2^(k+1) masks. The untouched 840 checks reproduce the previously protected finite-panel k≡1 mod6 family, not a separate novelty count.

Audit conclusion: full theorem correctly answers the historically explicit question of which recurrence/seed/multiplier triples and how to construct the allowed identity. The universal argument, not the finite panels, supplies complete iff necessity and sufficiency. Priority is bounded by the original/current literature and protected prior checks, not an absolute guarantee. No mathematical basis to block delivery on this audit.


# Independent audit — symbolic torsion refinement of Glampe all-k multiplier theorem (PASS)

This review concerns the additional closed-congruence refinement, not a second open problem. Main proof the accompanying dossier and refinement the accompanying dossier Original problem is Eq.(9)–(10) of Glampe et al. arXiv:2610.15131v1. Main proof reduces arbitrary characteristic-zero fields to Q by finite spanning of the rational augmented linear-system rows. Its torsion ratio recognition is exact: ζ+ζ^-1=r²/C−2 in (−2,2) is a rational algebraic integer, giving q=3,4,6 for values −1,0,1. α^{2q}=β^{2q}=C^q, hence G_{n+2q}=C^q G_n. For C>1 the fixed residue scaling of G gives infinitely many distinct polynomial arguments on each parity (even representative nonzero via G0 or G2=rb if a=0; odd via G1 or G3=rs a if b=0). Restricting to this residue forces each parity polynomial P_p=C_p X^k, including an identically zero polynomial. The fixed coefficient sign bits in original formulation require C1=±C0. Conversely the residue identities plus sign compatibility suffice by scaling. Thus refinement's assumptions are actually derived, not strengthened.

Let h_j=G_j/(sqrt C)^j; periodic period L=2q (possibly smaller actual period). If both C_p zero all G_{kj} vanish; setting j=0 gives a=0, then Binet A=−B≠0 and the exact order q of α/β proves G_k=0 iff q|k; conversely all multiples then vanish. For nonzero C_p the support S is forwarded into itself under f:j↦kj mod L, including when gcd(k,L)>1. Each orbit eventually cycles. Its magnitudes obey x↦c x^k with c>0,k≥2, strictly increasing and injective, unique positive fixed point c^{-1/(k−1)}. Any periodic point must be fixed by monotonicity, and each transient predecessor equals that fixed point by injectivity. No surjectivity of multiplication mod L is needed. Therefore all positive support magnitudes equal one common value, not just separately within cycles.

For q4/6 the normalized recurrence coefficients have |λ| in {√2,√3} strictly between 1 and 2. If either initial term is zero, the next nonzero term multiplies by |λ| (for h1=0 this occurs at index3); if both initial terms are nonzero, equal magnitudes imply |h2|/d is |λ|+1 or |λ|−1, neither zero nor one. This excludes all nonzero targets beyond k=1 and leaves exactly zero outputs a=0,q|k.

For q3, C=r², the signed normalization G_j/r^j gives (a,d,d−a,−a,−d,a−d), d=b/r. Normalization preserves the exact common-magnitude condition and monomial identity even for r<0. If a,d,d−a nonzero, equal abs forces d=±a, contradiction; thus one of three seed rays. The three six-residue tests were checked explicitly: (0,1,1,0,−1,−1) admits k≡0,1,3,5 mod6, equivalently odd k or 3|k; (1,0,−1,−1,0,1) and (1,1,0,−1,−1,0) only k≡1 mod6. In even k≡2/4 for first ray, the two even nonzero residues demand opposite values for same kth power; in other two rays zero-residue preservation narrows to k≡1/4 and parity at fixed residue zero vs a negative mapped nonzero excludes 4. All affirmative nonzero witnesses are a rational single coefficient of degree k, adjusted by signed seed scale^{1−k}.

For C=1, r=±1, s=−1. Even input residues form the three values a,d−a,−d with sum zero; k≡2 mod3 swaps the last two, fixing first. Collision x=y≠z or x=z≠y exactly causes failure, corresponding d=2a or −a; y=z harmless. Three-way equality would imply zero seed excluded. k≡0 gives constant and k≡1 identity, both consistent. Rational Lagrange interpolation fits at most three values degree≤2; k=1 separate identity. For r=1, j↦j+3 reverses signs and target changes by (−1)^k, so P_odd=(-1)^k P_even(-X) uses permitted per-degree signs. For r=−1 actual period3 gives P_even=P_odd. Thus the announced exact mod3 exception is necessary and sufficient.

Untouched author Python replay the accompanying dossier independently ran EXIT0: 161,280 controls and 26,628 admitted. A second distinct exact recurrence replay the accompanying dossier computes G directly as BigInts, tests parity rational-ratio equalities by cross multiplication with no rational floating approximation, and independently checks C=1 collision criterion. Fourteen parameters across both signs, seeds −5…5 except zero, k1…36: 60,480 checks, 51,840 nonunit, 31,680 noncoprime k,L controls, 11,524 admitted, 1,320 exact all-zero targets. All agree with the announced symbolic cases.

Conclusion: exact refinement independently PASS; no omitted non-coprime or sign cases, no residual finite equality tests in torsion classifier. General original theorem remains the same public result. Written proof and exact replays, not a native Lean claim or a new KPI. No cryptographic application or remote writes.
