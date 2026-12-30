# Complete pairwise-distinct anchor shape theorem for all-independent quaternionic MU quartets

Strengthens previous two-equispaced and three-equal arbitrary shape exclusions: in any actual all-independent quaternionic MU quartet in dimension3, all FOUR common anchor-shape constants must be pairwise distinct. This is a genuine global interior geometric obstruction, independent of any initially assumed symmetry or physical complex lift. It uses actual face moment inversions, coherent profile order, and explicit real Cartan plane geometry; it does not exclude generic distinct-shape quartets or unrestricted MUB6.

## 1. Any two equal-shape anchors yield two actual exchange complex structures

Suppose A,B have equal common shape constant. The two-equispaced theorem already excludes both minimal shape, so their common skew magnitudes nonzero. In faces ABC and ABD the two anchor variances v_A,v_B agree, hence k_A²=k_B². As in exact two-equal-face inverse, one adjacent-product component triangle at third anchor degenerates. In alpha-degenerate orientation, the two equal anchors have identical k and signed μ (their alpha products equal); in beta-degenerate orientation they have opposite k and opposite μ (complement products). Since the two common anchor skew signs are fixed across their incident profiles, the same sign case holds in both faces. Thus in each face the complete oriented numerical moment tuple is invariant under swapping A,B if same signs, or swapping A,B with reversals of BOTH of their ray labels if opposite signs (two reversals preserve τ, negate their k,μ, leave third anchor data). The exact independent-triple inverse #1647 gives a quaternionic unitary U_C exchanging A,B and preserving C, and U_D exchanging A,B and preserving D.

Coherent profile order forces the actual induced A↔B label permutations of U_C,U_D to agree: within each face the values of A/B profiles match exactly (same mean/variance/skew) or match by complement (opposite mean and skew, same variance). Matching their distinct entries gives unique order-preserving or order-reversing label permutation between the two anchors; the same orders hold in both faces. The two directions are inverse. The third basis ray labels are fixed individually: the third-anchor profile is unchanged by swapping the two other bases, and if both those labels reversed the profile is complemented twice, also unchanged. Its three entries distinct. Thus U_C² fixes every labeled ray of A,B,C; U_D² similarly A,B,D.

The labeled A,B stabilizer is the circle exp(t J_AB) by actual prior pair theorem. A non-scalar member cannot fix any C ray: exp(t J_AB) = cos t+sin t J_AB, with sin t nonzero, preserving that quaternionic ray would make it invariant under foreign J_AB, forbidden by all-independent. Hence U_C² and U_D² are real scalar ±I. Each U anticommutes J_AB: if commuted, complex qutrit projective involution exchanging two MU bases would be identity or rank-one reflection, impossible (offdiagonal flat reflection requires probabilities all1/3 and gives4/9). If anticommuting but U²=+I, its induced complex antiunitary in qutrit chart squares -I (odd complex dimension determinant obstruction); hence both squares are -I.

Normalize J_AB=i and U_C=j by simultaneous quaternionic orthonormal coordinates (as in previous global double-swap proof). Then U_D differs from U_C by a member of labeled A,B pair circle, since same permutations there. Thus U_D is also scalar imaginary unit j' in the plane perpendicular i. Write κ=j·j'∈[-1,1]. Each C ray fixed by j can be represented in complex field C_j³, each D ray fixed by j' in C_j'³. In their respective complex charts C,D therefore actual orthonormal complex bases. A,B lie in C_i³, exchanged by j projective ordinary conjugation. Use their actual graph-conjugate pair normal form.

## 2. Common real three-plane and classification of C,D row-phase planes

In real orthonormal frame g,m,n, the exchanged A,B real even plane has actual generators
 R1=[[0,C0/sqrt2,S0/sqrt2],[C0/sqrt2,1,0],[S0/sqrt2,0,-1]],
 R2=[[0,S0/sqrt2,-C0/sqrt2],[S0/sqrt2,0,1],[-C0/sqrt2,1,0]],
 C0²+S0²=1, with g their graph axial complement.
The real projections of the centered Cartans of C and D lie in its trace-orthogonal complement V within real symmetric traceless matrices, because actual MU orthogonality on quaternion Hermitian operators implies orthogonality to these real matrices. Explicitly V has orthogonal basis
 Z=diag(2,−1,−1),
 P=[[0,1,0],[1,-C0/sqrt2,-S0/sqrt2],[0,-S0/sqrt2,C0/sqrt2]],
 Q=[[0,0,1],[0,-S0/sqrt2,C0/sqrt2],[1,C0/sqrt2,S0/sqrt2]],
with norms²6,3,3. Their real matrix commutators are [Z,P]=3 upper gm skew, [Z,Q]=3 upper gn skew, [P,Q]=0. Hence commutator of any two real V matrices has axial vector perpendicular g.

For either C or D centered Cartan (dimension2), both projection to real symmetric and to imaginary skew in its complex chart are injective. A nonzero pure imaginary skew Hermitian 3×3 matrix has real one-dimensional kernel and three simple eigenvalues, so would supply actual real coordinate ray of that basis. A nonzero purely real traceless Hermitian 3×3 matrix has at least one simple real eigenline (if repeated, multiplicity2 plus singleton), also actual real ray. Either is foreign-invariant under J_AB=i, forbidden by all-independent. Thus imaginary axial vectors of an actual Cartan basis are independent. Commutativity of its complex matrices H=R+jK,H'=R'+jK' gives [R,R']=[K,K']; axial of latter is, up to nonzero sign, cross product of the two independent imaginary axes. Since the left axial is perpendicular g, the imaginary axial plane contains g. Let its real normal n_C perpendicular g.

Then all imaginary components of actual rank-one projections of C along n_C vanish. In real row frame g,m_C,n_C this means the imaginary part of pair product of g,m_C coordinates of each complex column is zero. Choose each complex ray phase making those two row entries real (if one zero use other, if both zero any). They form two real orthonormal rows. The third row is a common unit complex phase times a real orthogonal row. Thus C actual matrix is D_(n_C)(α) O_C, a row-phase times real orthogonal, in C_j chart. Likewise D=D_(n_D)(β) O_D in C_j' chart, n_D⊥g. Since imaginary projection injective, sinα,sinβ nonzero.

In a frame g,m_C,n_C for C use corresponding C0,S0 graph parameters above. Write p=cosα. If p≠0, inverse scaling of n_C-cross entries by p sends its real projection plane to actual real commuting Cartan of O_C. The deformed V has basis Z,P',Q' obtained by dividing the n-cross entries of P,Q by p. Exact commutators [Z,P']=3 gm, [Z,Q']=(3/p) gn, [P',Q']=(S0(1-p²)/(sqrt2 p²)) gm, with g,m,n orientation as above. Thus commutator map rank2, kernel wedge line corresponds uniquely to real commuting plane spanned P',Q'+λ Z with λ=S0 tan²α/(3sqrt2). Hence real projection C plane spanned P,Q+λ Z. Their imaginary axial vectors (upper skew convention axis=(K_mn,-K_gn,K_gm)) are
 t (−S0 g/sqrt2), t(C0 g/sqrt2−m_C),
where t=−tanα (row phase convention); λ uses t². Similarly for D with parameters C1,S1,t'=u, λ'=S1 u²/(3sqrt2).

## 3. Nonzero cosines force identical projective exchange structure

Let both cosα,cosβ nonzero. In the common real g-perpendicular plane, write m_D=cosγ m_C+sinγ n_C, n_D=−sinγ m_C+cosγ n_C. Put r=cosγ, s=−sinγ=m_C·n_D. The corresponding graph parameters rotate by
 C1+i S1=(C0+i S0)e^(−3iγ).
Indeed g-cross vector rotates by γ while traceless symmetric lower 2×2 block transforms by twice the coordinate rotation; their reflection coefficients combine to inverse triple rotation. Direct matrix transformation checked by symbolic replay.

Actual quaternionic trace orthogonality of C,D centered Cartans pairs their real symmetric components with ordinary trace and their imaginary skew axial components with weight 2κ times Euclidean dot (scalar quaternion real part of j j' is −κ). Thus for their explicit basis P,Q+λZ the four equations are
 3r+κtu S0 S1=0,
 3s−κtu S0 C1=0,
 −3s−κtu C0 S1=0,
 3r+6λλ'+κtu(2r+C0 C1)=0.
The first two and r²+s²=1 force |κtu S0|=3; first and third likewise |κtu S1|=3. Hence S0,S1 nonzero and κtu≠0. Adding middle equations gives S0 C1+C0 S1=0, so S1=ε S0,C1=−ε C0 for ε=±1. Set w=C0+i S0 and λ0=κtu ε S0/3=±1. From first two, r−i s=i λ0 w, hence e^(iγ)=i λ0 w. The triple-rotation relation now says
 −ε bar w=w e^(−3iγ)=i λ0 bar w².
Thus i λ0 bar w=−ε and w purely imaginary. Therefore C0=0,S0=±1 and e^(iγ)=±1; n_D is the same real line n_C. Simultaneously reverse m_D,n_D if necessary and align frames so r=1,C1=C0=0,S1=S0. First equation gives κtu=−3. Last then gives 3+t²u²/3−6=0, i.e. 3/κ²−3=0. Therefore |κ|=1, j'=±j. The same actual projective U_C then also fixes D raywise (as U_D), exchanges A,B and preserves C; this is a genuine forbidden global quaternionic order-two family single exchange from previous complete theorem. Contradiction.

## 4. Endpoint cosα=0

At least one row phase cosine may vanish; WLOG C. Its real projection then has zero n_C-cross entries. In V its g-n coordinate y=0 and m-n entry −S0 x/sqrt2, which must vanish. Since projected Cartan dimension2, cannot have x forced0 as well (then only Z); hence S0=0,C0=±1 and projected C plane precisely span Z,P. The actual real orthogonal Cartan pre-phase is spanned
 H1=Z + a*(gn sym)+b*(mn sym),
 H2=P + c*(gn sym)+d*(mn sym).
Its commutator entries gm=a d−b c+3, gn=C0 a/sqrt2−b+3c, mn=−a+sqrt2 C0 b. Vanishing yields a=sqrt2 C0 b, c=0, a d=−3; in particular a,b,d all nonzero. The imaginary axial vectors of actual C are, up to common phase sign, b g−a m_C and d g for respective Z,P. If κ=0, real projected C and D planes both dimension2 would be orthogonal in real V dimension3, impossible; so κ≠0.

If D has nonzero cosβ, its P_D imaginary vector is −u S1 g/sqrt2. Pairing actual C_Z with D_P real part zero (Z orthogonal P_D) forces b u S1 κ=0. Thus S1=0 (u≠0 since sinβ≠0). Pairing C_P with D_P now forces r=0 (their imaginary cross vanishes). But γ=±π/2 then triple rotation of C0+i S0=±1 gives C1=0,S1=±1, contradiction. If D also has cosβ=0, the same endpoint logic gives S1=0 and actual D_Z imaginary vector with nonzero g component b'. Pairing C_P with D_Z gives zero real pairing but nonzero imaginary 2κ d b' (up to sign), contradiction. This handles all cosine-zero cases.

Every possibility for C,D row phases is excluded. Consequently no two anchor shape constants of an all-independent actual quaternionic MU quartet can coincide. This is sharp as a necessary pairwise-distinct condition (not sufficiency, no claim general quaternionic quartet exists), and goes beyond previous equal-shape scalar symmetry exclusions without requiring equality of any other anchor data.


## Supporting exact results and prior actual suppliers

The shape-closure identities and intermediate degeneracy results are supplied by [shape closure](MUB_ANCHOR_SHAPE_CLOSURE.md), [two equispaced anchors](MUB_TWO_EQUISPACED_ANCHOR_REFLECTION_EXCLUSION.md), [equal common shape](MUB_EQUAL_ALL_ANCHOR_SHAPES_EXCLUSION.md), and [three equal shapes](MUB_THREE_EQUAL_ANCHOR_SHAPES_EXCLUSION.md). They are superseded as exclusions by the pairwise-distinct necessary condition, but retained for their actual phase/coefficient reductions. The independent mathematical review checked protected source-theories #1639, #1647, #1831, #1851, and the actual unique reconstruction theorem #1868. No claim of unrestricted MUB6 or existence of a generic quartet.
