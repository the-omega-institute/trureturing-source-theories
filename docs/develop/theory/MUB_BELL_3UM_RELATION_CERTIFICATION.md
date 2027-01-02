# A finite Bell inequality whose saturation certifies the algebraic three-fold unbiasedness relations

## Statement, public question and exact scope

For every integer n>=2 we construct an explicit finite two-party Bell functional L_n with minimum zero if an algebraic n-outcome 3-UM exists. In every finite-dimensional quantum strategy (arbitrary POVMs, arbitrary possibly mixed shared state), L_n=0 forces both parties' three distinguished measurements, on the nonzero supports of their reduced states, to be projective and satisfy all algebraic three-fold unbiased measurement relations. Conversely every actual 3-UM gives a zero-score strategy using its transpose and a maximally entangled state. In particular such a zero-score correlation exists **if and only if** a finite-dimensional 3-UM exists at that n. No uniqueness of the representation, of the state weights, or of a particular 3-UM orbit is asserted. This is exact relation certification rather than an assertion of a robust isometric reconstruction of a unique apparatus.

This addresses the explicit operational question at the conclusion of Designolle--Farkas, *k-fold unbiased measurements and maximal incompatibility*, [arXiv:2609.20728v1](https://arxiv.org/html/2609.20728v1), Conclusion, Section VI: whether correlations can self-test the algebraic 3-UM relations. The earlier primary references are Farkas--Kaniewski [arXiv:1803.00363](https://arxiv.org/abs/1803.00363) and Tavakoli--Farkas--Rosset--Bancal--Kaniewski, *Mutually unbiased bases and symmetric informationally complete measurements in Bell experiments*, Science Advances 7 eabc3847 (2021), addressing two-measurement MUB/MUM settings, not this triple relation. We credit the authors' original algebraic and spectral 3-UM equivalence (Theorem 3), and our protected source results #2012 and #2235 for all-order selected-sum spectral rigidity, but below give a direct three-setting proof that needs neither formalization nor finite-rank equality assumptions. The result does not address the separate existence of finite 3-UMs at unknown n, arbitrary four-fold existence, or classical rank-one MUB6. The n=3 zero-score target is unattainable by the known rank-free 3-UM no-go; n=2, n=4 and our protected n=6 construction are actual realizable orders.

## 1. The Bell experiment

Write t=1/n. Both parties have three distinguished n-outcome settings i=1,2,3. For every pair of distinct settings and selected outcomes s, both parties also have an auxiliary setting with labels the distinct real numbers in

    Lambda_2={0,1-sqrt(t),1+sqrt(t)}.

For every triple selected s, both parties also have an auxiliary setting with labels the distinct numbers in

    Lambda_3={0} union {lambda: mu_3(lambda)=0},
    mu_3(1+x)=x^3-3t x-2t^2.

The cubic has three real roots: its discriminant is 108t^3(1-t)>0. The corresponding three lambda's are nonnegative and at most 3 for n>=2. Indeed they are the eigenvalues of the actual Hermitian 3x3 Gram matrix with diagonal 1 and off-diagonal entries g12=g13=sqrt(t), g23=t+i sqrt(t-t^2). Its two-dimensional principal minors are 1-t>0 and determinant is (1-t)(1-2t)>=0; the latter zero only at n=2. Its trace is 3. For n=2 one cubic lambda is zero, so duplicate zero labels are removed. A label may correspond to a zero projector. Every auxiliary measurement is a valid additional setting, with no assumptions imposed on the strategy's physical realization.

Index all setting/outcome events by e, including all auxiliary ones. Let A_e,B_e be the corresponding Alice/Bob effects. Let r_s in R^E have coefficient +1 at each of the 2 or 3 selected distinguished events of s, coefficient -lambda at each event labelled lambda in the auxiliary setting s, and 0 otherwise. With pair and triple selected strings counted once,

    sum_e (r_s)_e^2 = 4+2t (pairs), or 6+6t (triples),
    C = 1+(1/2) sum_s ||r_s||^2 = 1+3n+9n^2+3n^3.

The norm formulas follow from Newton's sum-of-squares formula for the roots of each shifted polynomial; deletion of a duplicate zero does not affect a sum of squares.

For a correlation table p(e,f) and its marginals p_A(e),p_B(e), define a linear Bell functional

    L_n(p) = C sum_e [p_A(e)+p_B(e)-2 p(e,e)]
               + sum_s sum_{e,f} (r_s)_e (r_s)_f p(e,f).

Here p(e,f) refers to the joint probability when the parties are asked the settings of events e,f. All coefficients are explicit algebraic real constants fixed by n. The marginals are the physical no-signalling marginals, equivalently sums over the other party's outcomes in any fixed setting. Only ordinary one-round Bell correlations are used (no sequential data, same-party products, dimension promise, or trusted effects).

## 2. A universal Bell inequality and its contact identities

By simultaneous local finite Naimark dilations we can regard all effects as projections on enlarged Alice and Bob spaces, keeping a common embedding for each party and exactly preserving the joint table. One construction on each party: for each POVM take its usual isometric embedding into a coordinate PVM space; enlarge all those spaces to a single sufficiently large K, choose a common embedding V of the original space, and extend each embedding identification separately to a unitary of K. Conjugate the corresponding coordinate PVM by that unitary. Complements can be assigned to one outcome. The compressed effect is exactly the original effect. Purify a mixed shared state by an auxiliary space assigned to Alice, extending her effects by identity. Thus we may prove the inequality with a pure unit vector psi and actual projective A_e and B_e, with commuting tensor factors. On finite dilations abbreviate

    x_e=(A_e tensor I)psi, y_e=(I tensor B_e)psi.

Projectivity gives ||x_e||^2=p_A(e), ||y_e||^2=p_B(e); cross inner products <x_e,y_f>=p(e,f) are real. Put D=sum_e ||x_e-y_e||^2. Then exactly

    L_n = C D + 1/2 sum_s [||r_s x||^2+||r_s y||^2-||r_s(x-y)||^2]
        >= D + 1/2 sum_s [||r_s x||^2+||r_s y||^2] >=0.

The first equality is the real-part polarization identity, and the inequality follows from ||sum_e r_e (x_e-y_e)||^2 <= ||r||^2 D by Hilbert-space Cauchy--Schwarz. In particular L_n=0 if and only if all events are exactly synchronized x_e=y_e and all specified linear relations annihilate psi on both sides. The bound is a **single** unconditional linear Bell inequality, not separate nonlinear assumptions and not a sum of conditional pairwise correlation tests.

It genuinely separates from local hidden-variable correlations at any realizable order. A deterministic local strategy either has a nonsynchronized outcome choice in at least one setting, giving D>=2 in the same scalar formula, or is synchronized on all settings. In the latter case choose, for any one distinguished pair, the selected outcome string equal to both deterministic outcomes. Its pair relation has scalar value 2-lambda_aux, whose absolute value is at least 1-sqrt(t)>0 for every allowed auxiliary label. Thus L_n>=(1-sqrt(t))^2 on every deterministic local table, and by convexity on all local tables. At actual 3-UM orders our strategy attains zero, strictly violating this positive local bound. No claim that the displayed local bound is optimal is needed.

For each selected string s on the Bob side write S_B=sum of its distinguished projectors, H_B=sum_lambda lambda B_{lambda|s}, and H_A=sum_lambda lambda A_{lambda|s}. The linear contact gives S_B psi=H_B psi, and synchronization gives H_B psi=H_A psi. Since A and B commute, S_B^m psi=H_A^m psi by induction on m (including m=0). The operators H_A are spectral sums of actual orthogonal PVMs, so every polynomial vanishing on Lambda_|s| annihilates H_A. Therefore the corresponding polynomial of S_B annihilates psi. The same applies on Alice's side.

## 3. Exact descent to the original strategy

Let rho_B be Bob's reduced density in the pure dilated strategy. Synchrony with Alice's self-adjoint projection gives B_e rho_B=rho_B B_e. In fact

    B_e rho_B = Tr_A[(I tensor B_e)|psi><psi|]
              = Tr_A[(A_e tensor I)|psi><psi|]
              = Tr_A[|psi><psi|(A_e tensor I)]
              = rho_B B_e,

where partial-trace cyclicity on Alice and the adjoint of the same vector identity are used. Consequently the nonzero support K_B of rho_B is a common reducing subspace of **all** Bob projectors, including auxiliary settings. For every operator T on Bob, T psi=0 implies T restricted to K_B is zero: ||T psi||^2=Tr(rho_B T* T), and rho_B is strictly positive on its finite support. Thus all the polynomial identities from Section 2 are actual operator equalities on K_B.

For mixed original states the purification on Alice changes no reduced Bob density. The Bob dilation's original embedded physical subspace contains K_B because the support of the dilated reduced density is exactly V_B of the original support. On K_B the original compressed effect V_B* B_e V_B agrees with the actual projective restriction (B_e preserves K_B). Since original effects are self-adjoint, this is a reducing subspace, not merely a compression. The completely symmetric argument follows by purifying on Bob instead, or by applying the same calculation with the other side on the lifted mixed density. Therefore the conclusion applies to both original support spaces, including arbitrary finite POVM realizations.

## 4. The selected pair and triple polynomials force algebraic 3-UMs

Work henceforth on either nonzero support, writing P,Q,R actual projections. Every selected distinct-setting pair S=P+Q satisfies

    S[(S-I)^2-t I]=0.

Expand with P^2=P,Q^2=Q. This is exactly PQP+QPQ=t(P+Q). Multiply on both sides by P. With M=PQP a positive operator on ran P, obtain

    M+M^2=t(P+M), hence (M-tP)(M+P)=0.

The positive M+P is invertible on ran P (if ran P=0 the identity is automatic). So PQP=tP and QPQ=tQ. This holds at every selected pair across settings, with zero-rank cases already included.

For a selected triple X_1,X_2,X_3, let T: ran X_1 direct sum ran X_2 direct sum ran X_3 -> K send (v_1,v_2,v_3) to v_1+v_2+v_3. S=TT*. Put G=T*T=I+K_0; its diagonal blocks are I and its off-diagonal blocks K_ij are the restriction of X_i to ran X_j, with K_ji=K_ij*. The pair equations give

    K_ij K_ji=t I_{ran X_i}.

The selected spectral polynomial from Section 2 is S mu_3(S)=0, where mu_3(1+x)=x^3-3t x-2t^2. Even when n=2 and the lambda=0 root is duplicated in this product the identity remains valid. Multiply the relation by T* and T appropriately: using T* mu_3(S) T=G mu_3(G), we get G^2 mu_3(G)=0. Since G is positive semidefinite finite matrix, spectral calculus yields G mu_3(G)=0. Alternatively, in a Hilbert space use ||G mu_3(G)v||^2=<v,mu_3(G)^*G^2 mu_3(G)v>=0.

Now

    mu_3(G)=K_0^3-3t K_0-2t^2 I

is block diagonal. Indeed for off-diagonal (i,j), length-three walks between i and j in the complete loop-free three-vertex graph are exactly i,j,i,j; i,j,k,j; and i,k,i,j. Each product is t K_ij. The diagonal blocks are

    K_ij K_jk K_ki + K_ik K_kj K_ji - 2t^2 I_{ran X_i}.

Because G has diagonal I, the diagonal blocks of G mu_3(G)=0 imply that every displayed diagonal expression is zero. Transferring the identities to K gives

    X_i X_j X_k X_i + X_i X_k X_j X_i = 2t^2 X_i

for each choice of anchor i. These and the already proved pair equations are precisely the algebraic 3-UM relations in Definition 1 and Eq. (9) of Designolle--Farkas (the lower-order identities are included explicitly). No claim about the multiplicities of the selected sum's spectrum was assumed in this argument. Zero ranks are allowed in the intermediate block decomposition. In the final nonzero space all individual outcomes are nonzero by the pair identity and completeness: if one outcome vanishes, the pair equation QPQ=tQ forces all outcomes of another setting zero, contradiction.

## 5. Converse construction and an exact characterization of the zero score

Take any actual finite-dimensional n-outcome 3-UM, with its three PVMs P. For every selected pair the above expansion gives S[(S-I)^2-t I]=0. For every selected triple the three pair equations and triple equations give mu_3(G)=0 by the same block computation, hence S mu_3(S)=T mu_3(G)T*=0. So every pair/triple selected sum has spectrum contained in the label set. Let the auxiliary PVM be its literal spectral projections, assigning the zero projector to unused labels. Use these same PVMs on Bob and their matrix transposes in any fixed orthonormal basis on Alice, and the maximally entangled unit vector psi=(1/sqrt d)sum_j e_j tensor e_j. The identity (M^T tensor I)psi=(I tensor M)psi synchronizes every event. The spectral theorem gives each r_s linear relation exactly. Thus L_n=0.

This proves the stated operational equivalence: a finite correlation table saturating this Bell inequality exists exactly at realizable orders, and every realizing strategy's measurement support satisfies all the desired algebraic relations. In particular observed saturation certifies these relations without assuming rank-one outcomes or knowing physical dimension. It does not distinguish inequivalent optimal 3-UMs, which is unnecessary for the primary authors' relation-certification question.

The same Bell SOS conversion (Section 2) applies to any finite list of prescribed finite-spectrum linear combinations, with real coefficients, auxiliary spectral PVM labels and synchronization. Extending the conclusion to all algebraic k-UM relations requires the appropriate higher-order spectral-characterization theorem and is not needed for this direct 3-UM proof.

## 6. Evidence and limits

Companion replay verifies all exact polynomial identities and walk enumeration, basic coefficient normalization and Bell square decomposition; no optimizer or numerical absence argument is used. The general inequality proof is analytic Hilbert-space algebra, not a finite sample. Actual n=2 Pauli witness is a simple independent control; actual n=6 protected #2246/#2247 controls supply a nonbinary non-Hadamard realization. This proof is written-level, not claimed fully Lean-kernel formalized. The Bell inequality is exact, but no noise-to-nearest-3-UM quantitative isometry theorem or optimal robustness rate is claimed. It does not solve the distinct physical 3UM/4UM existence questions at unresolved outcome numbers or general Conjecture 10.
