# Exponential exact rational/real CPSD rank ratio at linear matrix order via one cyclotomic squaring chain

## Theorem and exact scope

For every integer s≥2 construct an explicit symmetric entrywise nonnegative integer matrix M_s of order N_s=156s+13, entries between0 and225, with
 real symmetric CPSD rank =2r_s, rational symmetric CPSD rank =2^s r_s,
 r_s=12s+3.
Here CPSD means a single PSD factor family with ordinary unnormalized trace Gram. Thus exact finite multiplicative field ratio 2^{s−1}, exponential in matrix order N_s and in real rank; the same matrix has linear real rank. For s=1 the same normalized construction has exact real rank2r_s and rational rank4r_s (normalizing the smallest rational fiber creates the exceptional extra factor). This is not the asymmetric PSD rank, not fixed-order unbounded ratio, not a rank3 rationality counterexample. No unrestricted theorem or minimal-size claim.

Prior actual protected donors: RT_RATIONAL_CPSD_UNBOUNDED_HOLONOMY.md (#2105/#4733) already exact finite unbounded symmetric rational/real ratio 2^k on quadratic-order independent squareclass holonomy family; do NOT count that unbounded question again. RT_RATIONAL_CPSD_UNDECIDABLE_MEMBERSHIP.md provides mapping-cylinder/cap encoding arbitrary word relations with four edge labels and two triangle labels; RT_RATIONAL_CPSD_WIDTH_FOUR_FIELD_OBSTRUCTION.md (#2168) provides three-label edge saturation and positivity selector, and RT_RATIONAL_PSD_RANK_THREE_AND_CPSD_DOUBLING.md supplies rational positive commutant normalization analogy. The new proof uses ONE cyclotomic generator and repeated squaring, linear-sized relation carrier; signed last triangle enforces primitive 2-power torsion; removes fourth edge and all triangle complements with direct actual PSD support/zero-kernel argument; proves exact ranks and bounded integer alphabet. Public searches for rational CPSD/cyclotomic/linear-order exponential rational-real ratio found no matching result; primary Fawzi–Gouveia–Robinson arXiv:1404.4864 is asymmetric field separation, Prakash–Sikora–Varvitsiotis–Wei arXiv:1604.07199 and Gribling–de Laat–Laurent arXiv:1605.00988 are high CPSD-rank/size phenomena, distinct from field ratio. Existing protected repo search "CPSD cyclotomic squaring chain" no duplicate. This is bounded priority only, no absolute world-first or extra independent public KPI.

## 1. Literal simple graph, squaring caps, one negative triangle

For each i=0,...,s introduce fresh a_i,b_i and a common base 0. Base edges form disjoint loops except at0:
 L_i:0→a_i→b_i→0.
Each physical unordered edge has ONE label; reverse orientation is inverse transport. For each i=0,...,s−1 take bottom cyclic path that traverses L_i, then L_i, then L_(i+1)^(-1) (length9). In directed path notation its ordered matrix holonomy (last map on left) is G_(i+1)^(-1) G_i², where G_i actual loop transport. Write p_t→p_(t+1) bottom edge e_t, t modulo9. Adjacent bottom vertices distinct, although some recur. Add 9 fresh vertices u_t and cap c for this path, different across i. Add:
- V_t:p_t→u_t,
- d_t:p_t→u_(t+1),
- E_t:u_t→u_(t+1),
- J_t:c→u_t.
Include 27 positive triangles, for each t oriented cycles
 (e_t,V_(t+1),d_t^(-1)),
 (V_t,E_t,d_t^(-1)),
 (J_t,E_t,J_(t+1)^(-1)).
Each triangle has three distinct vertices. The graph is simple: a top u_t receives vertical and diagonal from distinct p_t,p_(t−1); all top, cap and base pairs otherwise distinct, different caps fresh. Base physical loops unique. All triangle vertex supports distinct (two bottom+one top, one bottom+two top, cap+two top are disjoint types; cyclic length9 avoids local repeat). Finally include one triangle on base loop L_s with negative sign on its middle edge a_s→b_s, other two positive. It is distinct from all cap triangles.

Counts: base vertices2s+3, fresh10s, total r=12s+3. Base edges3s+3, fresh36s, total E=39s+3. Triangles27s+1. Connected graph. The signs prescribe signs of triangle's edge coefficients, not additional parallel labels. All actual transports may be arbitrary finite-width orthogonal maps; proof below forces flatness with these signs.

## 2. Literal rational Gram definition (no unknown phase coefficients)

Use real rational coordinate vector with one vertex coordinate per vertex and one edge coordinate per undirected physical edge. Inner product
 <a,b>=Σ_i a_i b_i+2 Σ_e a_e b_e.
This is ordinary Euclidean Gram after duplicating each edge coordinate; rational ordinary PSD follows. Set axis P_i vertex coefficient1. For each edge e=ij in fixed increasing vertex order, set Q_e^± with vertex coeff1/5 at i,4/5 at j, edge coeff ±2/5; R_e^+=P_i+P_j−Q_e^+. Observe ONLY three edge labels Q+,R+,Q−. For each triangle T_f, vertex coeff1/3 on its three vertices and signed edge coeff ε_e/3 on its edges (ε=−1 only designated last triangle edge). NO triangle complement observed. Define M'_s as Gram of these r+3E+T=156s+13 vector labels. Coordinates have denominators dividing15. Every vector squared norm1: axes1, edge and complement (1+16+8)/25=1, triangle (3+6)/9=1. Define final integer M_s=225 M'_s. We next show actual real PSD factors for M'_s, hence all entries nonnegative and bounded≤1 by Gram Cauchy, so M_s integer in [0,225]. Square scaling by15 on actual factors preserves ranks for either field.

## 3. Real and rational upper models (both exactly normalized)

Let m=2^s. Choose an orthogonal operator J on a nonzero fiber R^d satisfying J^m=−I and a positive definite symmetric S commuting with J, Tr S²=1. For real model d=2, J is the plane rotation through π/m, S=I₂/√2. For rational model s≥2 take d=m, J signed cyclic shift:
 J e_t=e_(t+1) for 0≤t<m−1, J e_(m−1)=−e_0.
It is rational orthogonal with J^m=−I. If s even, S=2^(−s/2) I_m rational and Tr S²=1. If s odd≥3, write q=2^((s−1)/2), and
 S=q^(-1)[(2/3)I_m+(1/6)(J+J^T)].
This is rational symmetric and commutes J, SPD because ||J+J^T||≤2 ⇒ smallest quadratic form ≥(1/3q)||x||². For m≥8, Tr J=Tr J²=Tr J^-1=Tr J^-2=0 (signed shift has no fixed basis coordinates at these powers), and (J+J^T)²=J²+2I+J^-2. Hence Tr S²=q^(-2) m[(2/3)²+2(1/6)²]=m/(2q²)=1. If s=1, use d=4 with two copies of m=2 signed shift and S=I₄/2. This gives stated rational upper; lower exceptional separately.

Use d-dimensional common fiber at every vertex. Base loop first/third transports I, middle a_i→b_i is J^{2^i}, so G_i=J^{2^i}. For each squaring cap let U_t be bottom actual transport. Because G_(i+1)^(-1)G_i²=I, assign vertical I, diagonal and top U_t, spoke J_0=I and J_(t+1)=U_t J_t (consistent cyclically). Thus all 27 triangles in each cap flat. Last generator loop has G_s=J^m=−I; sign-flipping its middle edge makes adjusted transport I on that edge, so signed last triangle flat. Every map is a signed power of J (sign −I=J^m), commuting S. All orientations explicit, no phase-dependent entry cross trace between different edge labels.

Let W=⊕ S on all r fibers, and P^model_i their coordinate projections. Edge actual Q± (on fibers i,j) before weighting:
 [[I/5,±(2/5) H_ij^T],[±(2/5) H_ij,4I/5]]
where H_ij actual directed transport i→j. These are symmetric projections by direct multiplication, as is R+=P_i+P_j−Q+. For triangle T before weighting, each diagonal I/3 and each directed offdiag ε_e H_ij/3 (transpose reverse). Signed flatness gives projection property: block (i,i) of T²=(I+I+I)/9=I/3, offdiag (j,i)=(2 ε H_ij+composed adjusted path)/9=ε H_ij/3. Extend all by zero off support. Every projection commutes W (all maps intertwine identical S), so products W times projection are symmetric PSD. Use them as actual factors.

Exact trace Gram: diagonal blocks contribute corresponding vertex coefficient products times Tr S²=1; on a common physical edge BOTH factors use THE SAME H (only signs/coefficients vary), and reverse block transpose, thus two ordered block trace products equal twice edge coefficient product times Tr S²=1. Different pairs do not contribute. All entries exactly the literal Gram §2. This verifies nonnegativity and positive rational/real realizations, even though real rotation entries irrational. Real width2r, rational m r for s≥2 and 4r for s1 (scale15 final).

## 4. All-width extraction from any actual Gram factorization

Use any finite symmetric PSD factors realizing M'_s (divide final factors15). Every rational linear relation of literal coordinate vectors transfers: squared norm of difference determined by exact Gram and zero. Zero trace of PSD pair forces product0 (positive square roots). Axis factors X_i are nonzero orthogonal-support PSD (norm²=1, cross0); let V_i=range X_i, V=⊕V_i, W'=Σ X_i positive definite on V. In rational factorization V_i has rational basis from independent rational columns, orthogonal projections P'_i rational by usual basis Gram inverse, W' invertible over Q on V. Every edge factor supported in its two fibers: Y_+ and complement C_+ positive with sum X_i+X_j=W_e; Y_− similarly supported from identity Y_++Y_−=(2/5)X_i+(8/5)X_j. Zero trace Y_+ C_+=0 gives commutation with W_e, Y_+²=Y_+W_e, so Q=W_e^-1 Y_+ orthogonal projection on pair (commuting W_e), Q_- normalized Y_- positive with Q+Q_-=L=(2/5)P'_i+(8/5)P'_j. Both normalized over underlying field. The following exact three-label saturation reprises protected width-four proof, not assumption of a missing complement.

Since Q≤L, L^-1/2 Q L^-1/2≤I, and hence Q L^-1 Q≤Q (singular values of L^-1/2 Q and its transpose). Here L positive definite and L^-1=(5/2)P'_i+(5/8)P'_j. Thus QP'_iQ≤Q/5. Exact Gram trace identities give
 Tr(W_e² QP'_i Q)=Tr(Y_+ X_i)=1/5,
 Tr(W_e² Q)=Tr(Y_+²)=1.
Since W_e strictly PD on pair, signed PSD difference has weighted trace zero, hence QP'_iQ=Q/5 and QP'_jQ=4Q/5. Coordinate maps from range Q to V_i,V_j after dividing by sqrt of weights are isometries onto images; diagonal blocks of Q are (1/5)E_i,(4/5)E_j for orthogonal projections E_i,E_j on those images. Weighted trace X_i² and Y_+X_i identities imply Tr(W_i² E_i)=Tr(W_i²)=1, similarly j, so images full because positive W_i. Thus diagonal blocks exactly (1/5)I,(4/5)I, and projection square forces offdiag B:V_i→V_j with B^*B=BB^*=(4/25)I on respective domains. Therefore H_ij=(5/2)B is surjective isometry, rational in rational case (bases over Q; no square-root normalization needed), reverse H_ji=H_ij^-1. All connected vertex fibers have same positive dimension d. Q_- has opposite offdiag and same diag by sum L. The half-difference D'_e=(Q−Q_-)/2 has only offdiag (2/5)H with transpose. W' intertwines transported fibers because Q commutes W'. No dimension claim inferred merely from model.

For triangle factor Z, literal identity
 Z=(Σ_i X_i)/3 + (5/6) Σ_{e∈f} ε_e (Y_+−Y_-)/2
transfers (sum axes only its 3 vertices). Thus supported on these fibers, commutes W', normalized actual T=(W')^-1 Z PSD and exact diag I/3, offdiag ε_e H/3. NO triangle complement or projection identity assumed/observed. Direct pair-kernel flatness: for oriented triangle i→j→k→i, let U_ij=ε H_ij with signed reverse inverse. For any v∈V_i, test vector (v,−U_ij v,0). Its quadratic form in full 3T is zero (pair principal [[I,U^*],[U,I]]). As PSD, zero quadratic implies T annihilates vector. Third-component equation gives U_ik v−U_jk U_ij v=0. Hence signed loop U_ki U_jk U_ij=I exactly. This establishes flatness using solely actual PSD, no omitted complement.

For each positive cap, flat triangles give E_t=V_(t+1) e_t V_t^-1 (directed maps), and E_t=J_(t+1) J_t^-1. Telescoping around cyclic top yields bottom holonomy identity by conjugation via V_0. Repeated bottom vertices pose no issue, maps indexed by path occurrence. Thus actual generator loops G_(i+1)=G_i² for all i. Negative last triangle adjusted loop I with exactly one negative sign means raw G_s=−I. Therefore actual holonomy G_0^m=−I over real field, and over Q in rational factorization (maps in rational bases). This is literal observed relation, not inference from numerical spectrum.

## 5. Exact lower bounds, including normalization exception

All r support fibers mutually orthogonal with common dimension d, so ambient width≥r d. d=1 impossible over R because orthogonal scalar±1 has even m-th power+1, not−1. Thus d≥2, real upper attains real rank2r.

Over Q, polynomial f(x)=x^m+1, m=2^s, irreducible: f(x+1) has leading1, all nonleading nonconstant binomial coefficients divisible by2 (by repeated squaring mod2), constant2 not divisible4; Eisenstein at2. Nonzero rational vector space with operator G_0 satisfying f(G_0)=0 is a module over Q[x]/(f), a field of degree m (unital action, kernel ideal cannot be whole). Thus rational fiber dimension multiple of m and ≥m. For s≥2 exact rational upper m r. If s=1, m=2 and d=2 would force real orthogonal G_0 with square−I, hence in real orthonormal basis the standard +/-90° rotation. W'_0 commutes G_0 and symmetric, so is scalar c I₂ (solve two-by-two commutator). Under rational realization c rational since scalar operator rational in rational basis of V_0. But Tr((W'_0)²)=Tr X_0²=1 forces 2c²=1, impossible rational. Hence d≥4 by multiple2, rational upper d4 exact. This explains exceptional normalization rather than falsely using m=2 trace formula. For every s≥2 ratio exactly 2^{s−1}=2^{(N_s−169)/156}; both ranks finite and integer matrix alphabet uniform.

## 6. Verification and exact scope

Companion portable replay builds the actual graph for several s, checks simple physical pairs and distinct triangles, bottom words and literal signed flatness with exponents modulo2m, models every actual sparse projection factor (before W) with exact block products verifying idempotence, exact rational S norm via signed shift traces, and compares EVERY literal integer Gram entry independently to actual weighted block trace products. All-width lower proof §§4–5 symbolic. No numerical rank approximation, no remote actions or Lean claim. Existing general unbounded ratio remains credited; linear input-order exponential ratio and exact ranks are this new theorem.
