# Fourth-power subspace division for actual Fibonacci WSS harmonic determinant matrices

## Statement
For the protected original and companion WSS determinant construction, the following additional literal lattice valuation gain holds on fully cleared shape1 odd reflection blocks (original split or companion inert). Let I={odd 1<=x<=4L/3} union {positive even x<=2L/3}, L a multiple of3, p prime with p²>10L and 1<=r=2L/(3p)<=41; sufficiently large L makes all shifts absolutely bounded and p larger than their fixed maximum. Put
 w_o=min(2/3, dist(r,odd), dist(2r,even)).
Let T={odd positive a<p w_o}. When w_o>1/2,
 v_p(det A) >= 2|T| + 2 max(0,2|T|−(p+1)/2)
          >= p(3w_o−1)−O(1).
For w_o<=1/2 retain the old bound. Thus the extra contribution over the protected #2210 shape1 reflection bound is p(2w_o−1)_+−O(1), not a duplicated first-order valuation. No change to shape2 or partially cleared prime range.

The gain unconditionally increases lower ordinary non-WSS density beyond 19.51% (same five-scale test, no retuning), and each split/inert class separately beyond 3.65%. Exact density fraction at §7. This is a new fourth-power division on actual Fibonacci matrices, not WSS existence/nonexistence or a globally first solved open-problem KPI. It is an adaptation of the base2 Wieferich fourth-power method of Vitaliy Ogarko, arXiv:2612.36233v2 §6.4, Proposition6.3, Lemmas6.4–6.6, explicitly credited: the abstract residual moment cancellation is theirs. Our new ingredient is the different actual Fibonacci boundary interpolant at d=3 and 5 and its entire pole-exterior geometry. Unlike their base2 added-center singularity, every pole class of this interpolant is omitted, so ALL selected shifted odd center classes, including a>p/2, undergo initial division and serve as free residues for the second lattice enlargement. Underlying actual protected donors #2141, #2188, #2206, #2210 (readback dev docs/develop/theory/WSS_SHIFTED_ODD_REFLECTION_DENSITY.md); original Nishibuchi arXiv:2612.24870v2 and Sun/Williams harmonic criterion credited. No claim of inventing the fourth-power technique or independent proof of earlier nonsingularity. We prove exact Fibonacci applicability below, including complete residue pairing and all omitted contacts.

## 1. Actual cutoff parity and exact affine boundary difference

For either original or companion let
 S_{d,c,o}(x,j)=sum_{k integer, |dk−c|<dx, k≡x+o mod2} (d/|dk−c|)^j,
 D_j(x)=S_{3,1,0}(x,j)−S_{5,c,o}(x,j),
 with (c,o)=(1,0) original or (2,1) companion.
 Actual K_xx=D_2(x), K_xy=2x(D_1(x)−D_1(y))/(y²−x²) for x≠y. Define symmetric rational S_xy=K_xy/(2x), including diagonal. We use j=3 auxiliary actual sums. Shape1 is original p≡±1 mod5 or companion p≡±2; p odd>5.

For odd a, increasing by2 changes each original d,c,0 sum by the two new denominators d(a+2)−c and da+c. This follows by adding positive k=a+2 and negative k=−a with same odd parity. Companion (5,2,1) uses even k, adds k=a+1 and −(a+1) resulting denominators 5a+3,5a+7. Hence exact
 D_j(a+2)−D_j(a)=(-1)^{j−1} R^{(j−1)}(a)/(j−1)!,
 R(z)=1/(z+1/3)+1/(z+5/3)−1/(z+alpha)−1/(z+2−alpha),
 alpha=1/5 original, 3/5 companion. Derivatives ordinary formal rational derivatives. This formula holds for every odd a>=1; we shall use R'(-1) to handle j2 initial value without defining D_j at negative index.

The protected #2210 whole-square-class condition gives common symmetric shifts I0={i integer: |i|p inside actual parity cutoff}, odd centers a∈T. Explicitly i even then |i|p<4L/3; i odd then |i|p<2L/3; equality would make w_o=0, excluded here. Since a<p*dist(r,odd) and a<p*dist(2r,even), adding/subtracting a never changes these membership comparisons. x=a+ip signed, actual positive node |x| lies in I. Every entire square class of a consists of these nodes, since solutions x²=a² modp are x≡±a and represented uniquely by absolute value |a+ip| (a nonzero modp, no duplicate signed solutions since p odd a not divisible p). Distinct a in T have distinct squares since a,b odd and <p, so a+b=p impossible. All selected rows are p-units. Shifts symmetric about0, absolutely bounded since r<=41, and T includes a>p/2 whenever w_o>1/2.

For p<=2L/3 every actual row is fully cleared p², by original outer clearing rule (even threshold x+4L/3, odd threshold at least x+2L/3). Because p²>10L the clearing weights are exactly1, all remaining clearing factors local units. Remove local unit parts and normalize each p-unit row by 2x. At zero-square rows leave 2x untouched. The resulting actual integral bilinear form has matrix U=p² B S, where B_xx=1 when p∤x and B_xx=2x otherwise, determinant valuation equal to original cleared A. This is the same normalization as #2210, not an artificial nonunit row operation; on all selected rows/columns B=1. Though U may be nonsymmetric off this set, we will check all contacts in both orders.

## 2. Fibonacci odd-center interpolation, with no selected pole classes

For shape1 define C={even positive c:p/5<c<p/3}, let l=min C, h=max C (nonempty for sufficiently large p), and put
 G(z)= sum_{c∈C} [1/(c−p/3−z)+1/(c−p/3+z)]
       +(2p/15) sum_{c even, |c|<p/5} 1/(c−z)^2.
G is even and p-locally rational. Every mod-p pole class is ±c for even 0<c<p/3, or zero; none is a square of selected T, since the same-parity equality impossible and p−c>2p/3. Thus G and all derivatives have integral coefficients in local expansions at every signed selected node x. This includes a>p/2: unlike the d2/d3 base2 method, no actual nonunit boundary term occurs in our d3/d5 odd-center safe interval. All centers and shifts use the same G for fixed prime/shape.

Let Q(u,z)=1/(u−2−z)−1/(u+z). Telescoping the simple terms under z→z+2 gives
 Delta G_simple(z)=1/(z−(h−p/3))+1/(z+(h−p/3)+2)+Q(l−p/3,z).
At upper endpoint h−p/3=-1/3 or -5/3, since p≡±1 mod6 and h greatest even below p/3. So the upper terms are exactly the first pair of R. For the double-pole sum, the even indices range from −(l−2) to l−2; telescope shift by2 yields Q_u(l,z)=−1/(l−2−z)^2+1/(l+z)^2. Consequently
 Q(l−p/3,z)+(2p/15) Q_u(l,z) ≡ Q(l−p/5,z) mod p².
This is first-order Taylor in u around l, since p/3−p/5=2p/15; denominators are p-units at odd −1<=z<2p/3−2, hence the congruence survives derivatives up to order2. Indeed even c and odd z give no exact equal denominator; l+z and |l−2−z|<p in that range, and shifts p/3 or p/5 do not change their residue. At lower endpoint l−p/5∈{1/5,9/5} in original shape1 (p≡±1 mod10) or {3/5,7/5} in companion shape1 (p≡±3 mod10). Thus Q(l−p/5,z) is the negative last pair of R. We conclude
 Delta G(z) ≡ R(z) mod p²
and its first/second derivatives on the needed centers.

Set E_j(a)=D_j(a)−(-1)^{j−1}G^{(j−1)}(a)/(j−1)! for j1,2,3. Telescoping the previous difference gives E1(a)≡C0, E3(a)≡D modp² with constants C0=E1(1), D=E3(1). Also E2(a)≡0: G even gives Delta G'(-1)=2G'(1); direct R'(-1)=-2D2(1) (at a1 d3 term (3/2)^2, d5 original (5/4)^2 or companion (5/2)^2, signs as D2). Hence G'(1)≡−D2(1) modp², and telescope. This proves exact local interpolation on all odd a<2p/3:
 E1(a)=C0+O(p²), E2(a)=O(p²), E3(a)=D+O(p²).
Constants and all derivatives here p-integral, not estimates relying on actual WSS prime.

## 3. Exact shifted transport of both entries to precision p²

For i≠0 define B_{ji} as the actual difference of d3 and d5 boundary sums at cutoff |i|p, but with k parity i+1+o appropriate to shifted ODD center class (d3 o=0), not the usual parity at |i|p. Set B_{j0}=0. These are even in i. Define
 u_i=p(B_{1i}+i²p²D),   w_i=p²(sgn(i) B_{2i}−2ipD),
which are p-integral (u even, w odd; both zero at i=0), since all literal denominators <=10L<p².

At x=a+ip, difference from cutoff |i|p uses translated boundary denominators e/d+ip, with e positive and in the literal center sum at a. Proof: for i>0 add positive magnitudes d i p+e with 0<e<da; since p odd, subtracting d i p gives congruence e≡±[d(1+o)−c] mod2d, exactly odd-center rule. For i<0 subtract magnitudes d|i|p−e and apply sgn(x)^{j−1}; the negative sign of subtraction gives (-1)^j times positive power, exactly (e/d+ip)^(-j). Boundary e=0 is excluded since c nonzero modulo d. No center denominator e divisible by p: d3 shape1 odd nearest even multiple is 2p and da<2p; d5 shape1 nearest is 4p (literal even congruence class), whereas da<10p/3. This is the actual #2210 safe odd cap. Hence ordinary Taylor expansion in ip of every translated term is valid, with uniform precision for bounded shifts; G derivatives expand at the same units.

Using §2,
 D1(|x|)=G(x)+E1(a)+u_i/p+O(p³),
 sgn(x)D2(|x|)=−G'(x)+w_i/p²+O(p²).
Indeed residual Taylor orders are E1(a)−ip E2(a)+i²p²E3(a)+O(p³) and E2(a)−2ipE3(a)+O(p²), respectively; E2(a)=O(p²), E3(a)=D+O(p²). These identities are checked directly on actual sums, including both kernel choices and negative signed offsets.

On selected classes split S=S_G+S_U+O(p²) entrywise. S_G formed by divided differences of G(x) and diagonal −G'(x)/(2x). S_U within one class a has entries H_ij/[p²(2a+(i+j)p)], including diagonal, where
 H_ij=(u_i−u_j)/(j−i) if i≠j, H_ii=w_i.
For distinct classes a,b use (u_i−u_j)/[p((b+jp)²−(a+ip)²)]. Indeed denominators between distinct selected classes are units; E1(a)−E1(b) is O(p²). Within a class E1(a) cancels exactly, other error O(p³) divided by denominator of valuation1 gives O(p²); diagonal uses signed D2/(2x) consistent since |x|=sgn(x)x. Thus no p² error lost on collided square classes.

## 4. First integral lattice enlargement on ALL selected classes

H is symmetric and J H J=−H under index reversal, since u even and w odd. The reversal-even subspace has dimension one larger, so choose z nonzero with Hz=0, z_i=z_{−i}, rational then primitive locally integral (one unit coordinate). This same vector works in every selected class, because all shifts and u,w common. Let Z_a be its copy supported on square class a. Denote M=sum z_i, N=sum u_i z_i. Identity
 H(iz_i)_i=(M u_i−N)_i
follows by writing j=i+(j−i) in row sums; diagonal difference zero and Hz=0.

Every Z_a pairs on both sides with original lattice Λ=Z_(p)^I in pZ_(p): within selected class leading H kills z; outside same square class p² S has offsquare valuation>=1, including omitted p-divisible rows for contacts with selected. All mutual pairings Z_a^T U Z_b are p² times an integral number: S_G integral; S_U same class p^(-2), p^(-1) coefficients vanish by Hz=0 and z^T H(iz_i)=0, and distinct classes p^(-1) coefficient sum z_i z_j(u_i−u_j)=0. Difference O(p²) harmless. Since supports are disjoint and each z has unit coordinate, reductions independent. Ogarko Lemma6.4 integral lattice enlargement applies: Λ1=Λ+sum_{a∈T} Z_(p) Z_a/p, integral bilinear form U, determinant valuation decreased by 2|T|. This uses ALL T, not only those below p/2. The absence of G-pole classes in T is what allows this expansion without separate added-center correction. Fix a basis of Λ extending all Z_a; dividing those by p gives actual free lattice basis of Λ1.

## 5. Second division linear constraints and residual cancellation

Let C_missing consist of canonical square representatives c∈{0,...,(p−1)/2} whose squares differ from every a² for a∈T; cardinality (p+1)/2−|T| includes zero. Choose residues r_a modp in the solution space
 F(c²)=0 modp for c∈C_missing,  F(s)=sum_{a∈T} r_a/(s−a²).
These are homogeneous linear conditions denominators units, dimension d>=max(0,2|T|−(p+1)/2). No independence assumption needed. Lift a basis to locally integral coefficient vectors and allow their linear combinations. Define
 f(v)=2v F(v²),  h_a=constant Laurent coefficient of f at a
       = r_a/(2a)+sum_{b≠a}2a r_b/(a²−b²),
 Y_{ai}=z_i(r_a+ip h_a)
on the selected signed nodes; zero on all other rows. Every h_a p-integral. The vectors Y/p lie in Λ1 because Y≡sum r_a Z_a mod pΛ; their coordinates at basis vectors Z_a/p reduce to r_a, hence they are independent modulo pΛ1 for independent residue basis.

We establish the three second-division estimates on selected rows, for two allowed lifts Y,Y':
 S Y=O(1),   Z_a^T S Y=O(p),   Y^T S Y'=O(p²).
First for S_G: put L(s)=sum_{a,i} Y_{ai}/(s−(a+ip)²), a different rational resolvent from F. At all modp pole squares of G, denominators units and L(s)≡M F(c²)=0 modp. Simple pole pair parameter t=c−p/3 gives divided-difference matrix −2t/[(t²−x²)(t²−y²)], including derivative diagonal. Its energy is −2t L(t²)^2∈p². For paired double poles at c even |c|<p/5, differentiate simple pair with respect to c and multiply by −2p/15; energy derivative has factor p since L(c²)∈p and L' integral, hence p². Zero pole energy (2p/15)L(0)^2∈p². Same rank-one and derivative formulas give S_G Y=O(p) on selected rows (all denominators units), so Z pair O(p). Polarization valid p odd and allowed lifts closed under addition.

For S_U the following residual cancellation is the abstract algebra of Ogarko Lemma6.6 Steps2–4, reproduced with our larger T to specify why all its hypotheses hold. In a class a p^-2 coefficient of S_UY vanishes by Hz=0. The p^-1 coefficient in row ai is (M u_i−N)/(2a)*(h_a−r_a/(2a)). Class b contributes (M u_i−N)r_b/(b²−a²), so all cancel exactly by h_a formula. Thus S_UY=O(1). Constant term of Z_a^T S_UY vanishes by reversal of i,j: same class quadratic Taylor terms multiplied by reversal-odd H, and between classes linear terms odd in signed shifts multiplied by reversal-even (u_i−u_j). Thus Z pair O(p).

For energy note all negative powers cancel by previous row estimate, constant term by reversal. Let Dmom=sum_i i² z_i(M u_i−N). The coefficient of p in Y^T S_U Y is Dmom times the shift-independent expression
 2 sum_a [−3 r_a²/(2a)^4+3r_a h_a/(2a)^3−h_a²/(2a)^2]
 + sum_{a≠b} 2( a h_a r_b + b h_b r_a − r_a r_b)/(b²−a²)^2,
ordered second sum. To check this identity expand class denominator 2a+(i+j)p through cubic with prefactor p^-2 and numerator (r_a+iph_a)(r_a+jph_a); pure cubes killed by Hz, each mixed i²j or ij² contraction Dmom by H(iz). Across classes expand through quadratic with p^-1 prefactor; (u_i−u_j) antisymmetric under swapping shifts, so mixed ij cancels, i²,j² coefficients contribute Dmom,−Dmom. Reciprocal coefficients difference −2/(b²−a²)^2, linear numerator terms difference 2(ah_ar_b+bh_br_a)/(b²−a²)^2, yielding displayed expression. All ignored terms O(p²) because remaining denominators units. This is valid any symmetric bounded shift set (even noncontiguous); no dependence on original base2 offsets.

Evaluate the shift-independent expression using model shifts -1,0,1 with z=(1,1,1), u=(1,0,1), w=(-1,0,1); Hz=0, M=3,N=2,Dmom=2 a unit. Hold r,h fixed. Replace model outer coordinate Y_ai by ip f(a+ip) for i=±1; change O(p²), so linear/quadratic energy changes O(p²) by row estimate and S_U=O(p^-2). Central Y_a0=r_a unchanged. Distinct outer coordinates do not couple, nor central; at x=a+ip outer diagonal lambda=i/(2xp²), coupling to central vector ell=−F(x²)/p, and lambda*ip f(x)=−ell. Energy becomes −sum_a [J(a+p)−J(a−p)], J(v)=f(v)^2/(2v). This odd proper rational function has poles at most order2 at ±a, is regular at zero and O(v^-3) at infinity. Let b_a,l_a be coefficients degrees -1 and 1 in Laurent expansion at a. All locally integral since ±a distinct modp. J(a+p)−J(a−p)=2b_a/p+2p l_a+O(p³). Opposite residues equal, and residue sum exact zero (no residue at infinity), so sum_a b_a=0. For J', sum constant Laurent coefficients modulo p over all residue classes is zero: each partial fraction of J' has denominator degree2 or3, contributes zero at its pole and coefficient times sum over Fp* x^-j=0 elsewhere (p>5). At omitted classes ±c, F(c²)=0 modp yields J'(±c)=0 modp, including J'(0)=2F(0)^2. At ±a constant coeff equals l_a since J' even. Thus 2 sum_a l_a≡0 modp. The model energy O(p²), its Dmom=2 unit, forces the displayed shift-independent coefficient zero modp for arbitrary model moments, even if nonunit. Polarization gives Y^T S_U Y'=O(p²). This proves all three estimates together; the S-SG-SU error O(p²) is harmless. Important: none of this residual cancellation needs the old paper's special added r_a=paF_0(a²); we have no selected G poles, use all T and the full missing-square conditions instead.

## 6. All omitted contacts and actual second lattice division

For an omitted row x, let c∈C_missing represent x² modp. Denominators between its square and selected square classes are units, pD1(x) integral by p²>10L, and pD1(|a+ip|)≡u_i modp from §3. Consequently
 p(SY)_x ≡ sum_{a,i} (pD1(x)−u_i)z_i r_a/(a²−c²)
          = (N−M pD1(x))F(c²) ≡0 modp.
Hence SY=O(1) on all rows, including p|x; no normalization by a nonunit here. As B Y=Y and B Z_a=Z_a (selected rows punit), pairing Y/p with original Λ in either order is O(p): U=p²BS, S symmetric, omitted zero-row factor only improves integrality. Pairing Y/p with Z_a/p is Z_a^T S Y=O(p) both orders. Pairing Y/p with Y'/p is Y^T S Y'=O(p²). Together with independence mod pΛ1, apply same integral lattice enlargement lemma a SECOND time to vectors Y/p in Λ1, adjoining Y/p² to Λ1. The determinant valuation decreases by 2d and resulting form integral, original determinant nonzero ⇒ original v_p(det A)>=2|T|+2d. This proves asserted bound, with |T|=p w_o/2+O(1). Uniform O(1) independent of L,p on range r∈[1,41]. No overlapping square classes or double-counting of old first division.

## 7. Disjoint prime budget and exact density bound

For shape1 w_o>1/2 implies previous even width<=1/5<w_o; so extra bound over #2210 max selector is exactly p(2w_o−1)_+ up to O(1), not an overlapping sum. For shape2 use donor unchanged, and #2206 partial-clearing interval x=p/L∈(2/3,1] remains disjoint. Same for fixed p=2, and b,q profiles zero for x<=1. By PNT in split/inert classes (shape1 occurs half in EACH actual determinant), r=2/(3x), the new unconditional reflection integral added to #2210 is
 C_extra = (2/9)∫_1^41 [(2 min(2/3,dist(r,odd),dist(2r,even))−1)_+] r^-3 dr.
No WSS assumption in reflection gain. Uniform O(1) per prime weighted sum o(L²). Evaluate exactly: for r=2k+t, t∈[0,2], nonzero only t∈[1/4,1/2] and [3/2,7/4]. Four affine pieces:
 [1/4,1/3]:4t−1; [1/3,1/2]:1−2t;
 [3/2,5/3]:2t−3; [5/3,7/4]:7−4t.
These follow directly from distance definitions, and cap2/3 attained only peak at t=1/3 or5/3. Integrating each clipped translated interval [1,41] (80 nonzero affine segments) gives exact fraction
 C_extra=513449636040077778486928863430708165601168424536251184/155390148143135692505508014883143535012469683354940023261
 >413/125000 =0.003304.
This is incremental new contribution, added to #2210 previous conservative full reflection lower 73371/10^6, not replacing it or independently adding old #2141. Thus actual W-only weighted rank budget shrinks to
 C=89/27−661/1638−77/250−73371/10^6−13/540−413/125000
 =9041783/3640000.
All same q profiles, tests, and scales (21/128)^j, j0..4 from #2210, with
 H=4861979401447321565026384690618811/1353474472921637572665409536000000,
 F=597288701044557578327985152181/105165071711082950479052800000.
Hence actual ordinary lower relative non-WSS density ≥(H−C)/F
 =10499581809752745307708991621557277/53809739077104192231568182359986290 >1951/10000.
For each split/inert class use its favorable shape1 individual matrix, drop other W term and use ∫q1/2=8/3,max q1=2/3, support <=15 as #2206:
 relative density≥(8/3−C)/5=1994651/54600000>365/10000.
No changed scale/cap optimization; mathematical gain strictly from actual fourth-power lattice constraint. The exact replay verifies interpolation transport j1,2,3 over actual rational sums, direct matrix decomposition on selected classes, integral first/second pairings against all actual rows and each other including zero square rows, independent residue basis and noncontiguous shifts. Analytic determinant/PNT and residual theorem proof written, not native Lean. No complete WSS resolution or invented first-solve count.
