# Same-slot repeated incident angular profiles: complete rank-one classification and physical involution obstruction

<a id="generic-v1"></a>

Actual protected source suppliers: [#1598](https://github.com/the-omega-institute/trureturing-source-theories/pull/1598), shared-phase generic strict profile incompatibility; [#1606](https://github.com/the-omega-institute/trureturing-source-theories/pull/1606), rank-zero and finite frame fibers; [#47980](https://github.com/the-omega-institute/trureturing/pull/47980), native shared-phase row supplier; [#1482](https://github.com/the-omega-institute/trureturing-source-theories/pull/1482), quaternionic Fourier pair normalization; [#1573](https://github.com/the-omega-institute/trureturing-source-theories/pull/1573), physical axial/singleton/constant-row arbitrary fourth exclusion; [repeated general finite physical criterion](https://github.com/the-omega-institute/trureturing-source-theories/blob/dev/docs/develop/theory/MUB_REPEATED_GENERAL_FINITE_PHYSICAL_CRITERION.md), actual blob 2e0257511909a7c705ad2d0b87c7e733dd2379c1, Sections 2–3 repeated-row collinearity; [#47013](https://github.com/the-omega-institute/trureturing/pull/47013), separately proved written 4+2 common-involution quartet exclusion. The primary arbitrary Fourier-pair extension theorem is Jaming, Matolcsi, Móra, Szöllősi and Weiner, arXiv:0902.0882v2 Thm1.4. The new scope is same-slot repeated full-support nonconstant profiles, complete rank-one boundary and physical reduction. This is written mathematics, not a new Lean-verified theorem or unrestricted MUB6 settlement. No claim on different repeated slots, all-distinct profiles or world priority.

## 1. Literal phase gauge and normalized repeated components

Use A=I3,B=F3,C=D_U F3,D=D_V F3. A common cyclic row shift sets repeated entries at indices 1,2. The primary U mass profile has x1=x2, complementary same. Each scalar cyclic-flat array with repeated nonzero modulus admits the form
 a_i = global unit × A(-1/2+i p,1,1)_i × omega^(k_a i)
with A>0 and p real. Reason: a1/a2 is cubic root because their equal modulus and zero adjacent correlation, exactly as follows. Removing a global phase, take a1=A e^(iθ),a2=A e^(-iθ), a0 arbitrary, then cyclic correlation is A² e^(2iθ)+2A Re(a0)e^(-iθ)=0; hence e^(3iθ) real and a1/a2=e^(2iθ) cubic root. Remove that ratio by a cubic character and a global phase, making the repeated entries positive; correlation then fixes Re(a0)=-A/2. Conversely any displayed array is cyclic-flat since a0 A+A²+A conj(a0)=0. This includes the degenerate triangle p=0. Analogously the four component arrays are governed by A,B,C,D>0 and p,q,r,s real with A²+B²=C²+D²=1 and
 A² p²+B² q²=C² r²+D² s²=3/4.
These follow exactly from unit exceptional rows. Both profiles nonconstant imply p²≠3/4, q²≠3/4, r²≠3/4, s²≠3/4, and p≠q,r≠s; indeed if either square equals 3/4, the other does too and exceptional mass is the repeated value.

The three independent cubic character gauges of #1606 (common left row character, C-only column shift, D-only column shift) let us set k_a=k_b=k_c=0, k_d∈{0,1,2}. Explicitly solve r0+s0=−k_a,r0−s0=−k_b,r0+u0=−k_c over F3; these determine the three shifts, leaving one residual. They preserve all masses and actual physical ray orientations are carried by inverse frame changes. The remaining four global unit factors combine into common relative phase t. The following component autocorrelations are computed before this phase, so t is not conflated with the residual character. In the residual zero class both U,V literally have equal quaternion rows1,2 even after global factors.

Let h=3/4 and abbreviate four normalized exceptional products
 u=1/4+pr+i(p−r)/2, v=1/4+qs+i(s−q)/2,
 z=1/4+ps+i(p−s)/2, w=1/4+qr+i(r−q)/2.
These are bar a0 c0/(AC), b0 bar d0/(BD), bar a0 d0/(AD), b0 bar c0/(BC), respectively. Use #1598 literal f,g,hrow,krow convention f=bar a c,g=b bar d,hrow=bar a d,krow=−b bar c. Write complex affine autocorrelation vector as K+Ut+V bar t, with U_j=T(second,first), V_j=T(first,second). A nonzero real rank-one coefficient map R²→C² is equivalent to V=λ U for one unit λ and U≠0: its real nullspace contains a nonzero direction τ∈C, so Uτ+V barτ=0 and λ=−τ/barτ. Conversely that relation gives exactly one real-dimensional image by factoring through Re(t/√λ). In particular each corresponding pair has equal absolute magnitude.

## 2. Residual character zero: exact rank-one and tangent-phase criterion

**Theorem 2.1 (Exact rank-one compatibility).** In the normalized residual-zero chart, rank-one compatibility is equivalent to the two real conditions stated below; it has a unique tangent phase.

For zero residual, each of f,g,hrow,krow has equal real repeated values. Therefore V_j=conj(U_j), K_j real. Set positive P0=A B C D. Direct three-term correlation expansion gives
 U1/P0 = 3/2+pr+qs+i[(r+s)−(p+q)]/2,
 U2/(−P0) = 3/2+ps+qr+i[(r+s)−(p+q)]/2,
 K1 = A² C²(3/2+2pr)+B² D²(3/2+2qs),
 K2 = A² D²(3/2+2ps)+B² C²(3/2+2qr).
The two normalized complex normals differ in real part by (p−q)(r−s), nonzero. Thus real rank one occurs iff their common imaginary part is zero, i.e. p+q=r+s=S. (If imaginary part nonzero their real-line directions independent.) S≠0: otherwise p²=q², which by the unit constraint gives both squares 3/4 and the first profile constant. Let α=p−q, β=r−s, T=S² and K0=3+T. Denote now real normalized normals R1=(K0+αβ)/2, R2=(K0−αβ)/2. Their sum K0>0.

At rank one the complex phase gates reduce to
 K1+2P0 R1 Re t=0, K2−2P0 R2 Re t=0.
Consistency as real affine equations is equivalent to E=K1 R2+K2 R1=0, since (R1,R2) nonzero. Define e=2A²−1=(3−T−α²)/(2Sα), f=2C²−1=(3−T−β²)/(2Sβ), from weighted-square conditions. Direct substitution and expansion yield
 K1+K2 = 3/2 + (K0−α²)(K0−β²)/(8T),
 (K1−K2)αβ = 3(3−T−α²)(3−T−β²)/(8T)
                   +(3−T+α²)(3−T+β²)/8.
Indeed the first follows from weighted means m=(K0−α²)/(4S), n=(K0−β²)/(4S), Ksum=3/2+2mn; the second follows from the signed weighted means m'=(3−T+α²)/(4α), n' likewise and Kdiff=(3/2)ef+2m'n'. Since E=(K0 Ksum−αβ Kdiff)/2, on multiplying by 16T the coefficient of α²β² cancels, the coefficient of α²+β² is −12T and constant 24T K0. Hence
 E = (3/4)(2K0−α²−β²).
Consequently rank-one compatibility requires α²+β²=2K0. Conversely under that equality set Z=α²−K0, so β²=K0−Z. Then Ksum=3/2−Z²/(8T), and
 α²(1−e²)=β²(1−f²)=3−Z²/(4T)>0.
The strict positivity uses A²,B²,C²,D²>0. Since P0=sqrt((1−e²)(1−f²))/4, this gives 2P0 |αβ|=Ksum. Adding the two real affine equations yields Ksum+2P0 αβ Re t=0, hence Re t=−sign(αβ). This is a genuine unit phase t=−sign(αβ), unique (circle tangency). Conversely since the two affine equations are consistent and their sum has nonzero coefficient αβ, this phase solves both. Thus the exact rank-one frame compatibility condition for zero residual is p+q=r+s, (p−q)²+(r−s)²=2(3+(p+q)²), with the one stated phase. Actual nonvacuous example p=r=3/2,q=s=−1/2, A²=C²=1/4,B²=D²=3/4, t=−1; all four scalar sequences and both relative rows are Fourier-flat. This is abstract quaternionic frame existence, not a physical ray quartet.

## 3. Nonzero residual character: rank one impossible

**Theorem 3.1 (Strict rank two in nonzero character classes).** Neither nonzero residual branch has coefficient rank one for nonconstant full-support incident profiles; together with the prior rank-zero exclusion, its coefficient rank is exactly two.

Take omega to be the primitive root omega^(k_d) for k_d=1 or2; write omega=−1/2+i η, η=±sqrt(3)/2 nonzero. The d repeated row factors now have omega,omega², so g repeated factors omega^−1,omega^−2 and hrow repeated factors omega,omega². Direct correlation expansion gives
 U1/P0=v+bar omega+omega bar u, V1/P0=omega u+bar omega+bar v,
 U2/(−P0)=bar omega w+omega+bar z, V2/(−P0)=z+omega+bar omega bar w.
These formulas hold for either sign η. Rank one requires equal magnitudes in each pair. For pair1, compare U1/P0 with conj(V1/P0); they are centered at v−(1+bar u)/2 and differ by plus/minus iη(bar u−1). Difference of squared magnitudes is 4η Im((u−1)(v−1)). For pair2, compare U2/(−P0) with conj(V2/(−P0)); center bar z−(1+w)/2, plus/minus iη(1−w), difference again 4η Im((z−1)(w−1)). Thus both imaginary parts vanish. Substituting u,v,z,w and multiplying by 2 gives
 (pr−h)(s−q)+(qs−h)(p−r)=(p−q)(rs−h)+(s−r)(pq−h)=0,
 (ps−h)(r−q)+(qr−h)(p−s)=(p−q)(rs−h)+(r−s)(pq−h)=0.
Add/subtract and p≠q,r≠s force pq=rs=h>0. In particular all p,q,r,s nonzero. Set a0=u−1,b0=z−1, α0=h/(pr),β0=h/(ps), both real nonzero. Since q=h/p,s=h/r,
 v−1=−α0 conj(a0), w−1=−β0 conj(b0).
The four normalized mixed correlations simplify exactly using 1+omega+bar omega=0 to
 U1/P0=(omega−α0) conj(a0), V1/P0=(omega−α0) a0,
 U2/(−P0)=(1−β0 bar omega) conj(b0), V2/(−P0)=(1−β0 bar omega) b0.
The complex prefactors are nonzero because omega nonreal. Further
 Im(a0 conj(b0))=(s−r)(p²−h)/2≠0,
using r≠s and p²≠h as above. So a0,b0 nonzero and noncollinear, making ratios a0/conj(a0) and b0/conj(b0) unequal. This contradicts a common unit λ with V=λ U. Therefore coefficient rank one is impossible in either nonzero residual character class. Rank zero excluded by #1606; hence each such branch has coefficient rank exactly two, with at most one phase t if consistent. This covers all real parameter values and degenerate triangle cases (none discarded by the proof); no numerical root approximation.

## 4. Entire residual-zero chart excluded for physical fourth extension

**Theorem 4.1 (Simultaneous repeated rows are physically excluded).** Hypothetical physical common-Kramers quartets with same-slot repeated full-support nonconstant incident profiles require nonzero residual character, rank two, and have at most sixteen underlying abstract frame equivalence classes for prescribed profiles.

Suppose an actual physical common-S quaternionic MUB quartet has simultaneously repeated U1=U2=q_C and V1=V2=q_D, as in residual zero even with independent global factors. If a physical pair is Fourier-equivalent or transpose, #1573 already applies the credited unrestricted Fourier-pair theorem of Jaming et al arXiv:0902.0882v2 Thm1.4, excluding any fourth. Thus assume no pair Fourier-equivalent; #1573 says no actual orientation is axial in any pair's canonical quaternion Fourier coordinates.

Write r_C=U0. Unit rows, repeated q_C and cyclic scalar flatness imply Re(r_C star(q_C))=−1/2 (sum the real scalar autocorrelation identities); thus g00=(r_C+2q_C)/sqrt3 is unit normalized B0-C0 overlap, Re(g00 star q_C)=sqrt3/2. Let n1,n2 be the actual A1,A2 Bloch directions in the A quaternion packet coordinates. Both are perpendicular to actual B0 direction b0 and transported C0 direction R_(q_C)c0. If n1,n2 independent, those two nonzero perpendicular directions are parallel. The physical B0-C0 gate then requires b0·R_(g00 star q_C)b0=0 up to sign. For any unit b and unit quaternion h, b·R_h b=2 Re(h)^2−1+2(b·Im h)^2, which here is >=1/2. Contradiction. Hence n1,n2 are the same projective line n. This is the repeated-row collinearity from the prior repeated general criterion, verified directly here without any spectral imbalance condition.

For B1 and B2, the two A1,A2 transported constraints in their packet coordinates are the same unordered pair R_(omega^−1)n and R_(omega^−2)n. They are independent since n nonaxial: their relative rotation about I by 120 or 240 degrees cannot fix a nonaxial line, including a transverse line (angle is neither 0 nor pi). Thus the uniquely determined B1,B2 directions coincide projectively. For C1,C2 use R_(star q_C)n instead of n. This is nonaxial by the same no-Fourier condition on A-C after the canonical rebase by D_U^*: all actual A orientations are then transported by U_i*, so at repeated slots it is exactly R_(q_C*)n. It follows that C1,C2 actual directions coincide projectively as well. The same argument for A,B,D with q_D proves D1,D2 projective directions coincide. No assumption on actual fixed packet0 orientations or on all-three-anchor imbalance.

The common quaternion unitary T on A coordinates swaps row indices1,2, fixing 0. On A frames it swaps their packet1,2; on B it maps F_j to F_(−j), since row permutation i→−i. On C,D it has identical column action because D_U and D_V commute with T (literal repeated units). In each basis the actual two ray lines in swapped packets are mapped onto their partner set because projective Bloch orientation agrees in those packet coordinates; fixed packet0 is fixed as a whole with identity representative. This is a genuine common physical complex unitary involution preserving each basis's ray set, with quaternion eigenspace dimensions2,1 hence complex multiplicities4,2. It is nonscalar. The previous independently proved common-projective-involution no-four theorem (#47013, 4+2 case) excludes exactly such a physical quartet. Thus the entire residual-zero simultaneous repeated chart is excluded physically, regardless of rank-one/two or scalar phase.

Combining §§2–4, every hypothetical physical common-S quartet whose two incident profiles are nonconstant and repeat the same slot pair must have nonzero residual character and coefficient rank two. No rank-one phase degeneracy survives in this physical subchart. Among the 16 chirality choices and 2 nonzero residual characters, simultaneous conjugation pairs them (formal labels flip all signs and residual character changes sign), giving at most 16 branches; each has at most one unit phase, and the global phase quotient of #1606 shows at most 16 underlying abstract quaternionic line-frame classes for any such prescribed same-slot profiles that could support a physical quartet. This does not exclude those remaining 16 candidates or bound actual ray lifts. No claim when repeated slots differ or profiles all-distinct. The rank-one characterization and physical residual-zero exclusion are new scope, not a re-proof of previous triple finite conic criterion.

## Exact controls
Supplementary [exact replay](https://github.com/the-omega-institute/trureturing-experiments/blob/1e533c1f11217b7ce59af37c7eec617f03acbe3d/experiments/mub-repeated-slot-rankone-involution/replay.js) ([PR #4212](https://github.com/the-omega-institute/trureturing-experiments/pull/4212)) verifies pair formulas, consistency identities and all rank-one modulus-difference factors with rational arithmetic; proves the deliberate nonvacuous tangent example, and checks the row-swap Fourier action. Actual exact controls: 13,122 modulus pair panels, 6,561 factor identities, 6,504 admissible rational rank-one consistency panels, 9 literal swap checks and one exact tangent relative frame example. These verify algebraic signs and gauge labels; general conclusions follow from the proofs above, not enumeration.

## 追加锚（本行以下为增补区）
