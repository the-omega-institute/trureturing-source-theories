# Every steerable state is useful for destructive single-shot measurement discrimination, with an exact robustness ratio; unbounded perfect-discrimination advantage

## Public statements, prior work, and precise scope

Chandan Datta, Tanmoy Biswas, Debashis Saha and Remigiusz Augusiak, *Perfect discrimination of quantum measurements using entangled systems*, New J. Phys. 23 (2021) 043021, DOI [10.1088/1367-2630/abecaf](https://iopscience.iop.org/article/10.1088/1367-2630/abecaf), [arXiv:2012.07069v2](https://arxiv.org/html/2012.07069v2), Section IV (Conclusion and open problems), explicitly asks whether every state steerable from Bob to Alice gives an advantage in their destructive one-shot measurement discrimination task, and separately asks for families with unbounded advantage in increasing dimension, in the context of perfect entanglement-assisted discrimination.

We prove:
1. A state is steerable from Bob to Alice if and only if it has strict discrimination advantage in exactly the operational setting of their Eqs. (2) and (5). No filtering, postselection, quantum output or nondestructive access is needed. Unknown measurements act on Alice's original Hilbert space and have a common finite outcome set, and we can take their prior uniform. This establishes the full stated conjecture, not merely pure states or a fixed Werner parameter.
2. Quantitatively the supremum, over finite such discrimination ensembles, of the ratio of fixed-state entanglement-assisted success to optimal single-system success is exactly one plus the generalized steering robustness of the state (Bob steering Alice). Uniform priors alone suffice for this supremum. An optimal ratio need not be attained by a finite ensemble; every steerable state has a finite strictly advantageous ensemble. The same positive-witness formulation was established by Piani--Watrous for the broader subchannel task, not for this narrower destructive measurement task.
3. There is an explicit family of finite POVM ensembles in prime-power dimensions d for which the maximally entangled state gives **perfect** discrimination, while optimal unassisted success is <=(1+sqrt(d))/(d+1). Thus the advantage ratio grows without bound along the family. This separately answers the second explicit question in Section IV. The all-pure-entangled-state extension suggested there also follows from result 1 and the standard steerability of all bipartite pure entangled states; it is not a separate logical result count.

Prior credit and bounded priority search through 2 January 2027: Datta et al. Theorem 1 proves the necessity direction, remembered exactly here. Piani and Watrous, *Necessary and Sufficient Quantum Information Characterization of Einstein--Podolsky--Rosen Steering*, Phys.Rev.Lett.114, 060404 (2015), [arXiv:1406.0530](https://arxiv.org/abs/1406.0530), Theorem 1 and Eqs. (7)--(10), already establish steering robustness as the exact advantage for one-way **subchannel** discrimination, with a general output-measurement/instrument construction. Their subchannels are not a given normalized ensemble of destructive POVMs with a hidden prior, so their theorem does not establish the extra measurement-effect completeness constraint in Datta et al. The new cyclic balancing plus negative-dummy construction below enforces that constraint explicitly. General resource discrimination theorems by Takagi--Regula [arXiv:1901.08127](https://arxiv.org/abs/1901.08127), Phys.Rev.X 9, 031053, and Takagi et al. Phys.Rev.Lett.122, 140402 (2019), concern broader state/channel/subchannel resource tasks; they do not directly give the restricted one-shot measurement-discrimination scenario with optimized single local input state here. The positive steering-witness dual and standard complete prime-power MUB construction are credited prior ingredients. Primary 2023 review *Certification and applications of quantum nonlocal correlations* DOI [10.1088/2515-7647/aced73](https://iopscience.iop.org/article/10.1088/2515-7647/aced73) also discusses unbounded steering violations and subchannel robustness, not the explicit destructive measurement balancing. Exact-title, author, conjecture-phrase and recent-year searches and the protected Omega PR search for Datta/Biswas/Saha/Augusiak measurement discrimination found the original open question and broader prior tasks, no matching solution of these exact two requests. This is bounded priority, not a guarantee of exhaustive worldwide knowledge.

## 1. Literal operational model

Let rho_AB be any fixed finite-dimensional bipartite state, with Alice dimension d (Bob's dimension may differ). The device selects one of q known POVMs M_x with probability p_x, acts once on Alice's input, returns a classical outcome a, and discards the quantum system. There is no access to a post-measurement state. In the single-system scenario an arbitrary optimized density tau and classical decoder x(a) give

    D(M,p)=max_tau sum_a max_x p_x Tr(tau M_x^a).

This is exactly Datta et al. Eq.(2). Mixed tau are included; one could use pure tau by convexity, but no such restriction is needed. Any shared classical randomness or uncorrelated ancillary state can be absorbed into convex combinations of these single-system strategies and cannot increase this optimum.

In the entangled scenario the supplied rho_AB is fixed. Bob receives a and selects a q-outcome POVM N_{b|a} with the goal b=x, giving the optimum

    B^rho(M,p)=max_N sum_{x,a} p_x Tr[rho_AB(M_x^a tensor N_{x|a})].

This is exactly Eq.(5). No additional local prefiltering is allowed or used. A conditional guess relabelling is a legitimate component of Bob's POVM. The same actual measurement ensemble is used in both scenarios, and B^rho compares against the optimized D rather than against D evaluated at Alice's reduced state.

## 2. Positive steering witnesses and their actual classical optimum

Choose a finite Bob POVM family N_{b|y}, y=1,...,m, producing assemblage sigma_{b|y}=Tr_B[(I tensor N_{b|y})rho_AB] on Alice. It has positive elements and common marginal sum_b sigma_{b|y}=rho_A.

For a finite assemblage, the set of local-hidden-state (LHS) assemblages is compact convex: index hidden variables by all deterministic response assignments f from settings y to outcomes, and choose subnormalized PSD matrices omega_f with sum Tr omega_f=1. The LHS assemblage is sigma^L_{b|y}=sum_{f:f(y)=b} omega_f. This finite compact set describes all probabilistic strategies, since any finite stochastic response can be decomposed into deterministic responses (the product distribution over choices for each y suffices). If the actual assemblage is steerable, strict finite-dimensional separation supplies Hermitian F_{b|y} such that

    W=sum_{b,y} Tr(F_{b|y} sigma_{b|y})
       > L=max_{LHS sigma^L} sum_{b,y} Tr(F_{b|y} sigma^L_{b|y}).

The actual LHS maximum equals

    L=max_{f} lambda_max(sum_y F_{f(y)|y})
      =max_tau sum_y max_b Tr(tau F_{b|y}).

Indeed a deterministic assignment and a top eigenvector attain the first maximum, and all convex LHS combinations are bounded by it. The second expression interchanges the finite choice of f with the compact state maximum. Every F may be made PSD by adding a scalar k_y I to all outcomes of a given y: the actual and LHS score each shift by the same scalar k_y because sigma has total trace one at each setting. This preserves the strict gap. We may pad unequal outcome counts with zero effects N and zero witnesses F after this positivity adjustment; dummy zeros do not change either optimum.

For a fixed state, the standard generalized steering robustness of its assemblage R(sigma) is characterized by the positive dual (Piani--Watrous Eq.10)

    1+R(sigma)=max_F W,
    F_{b|y}>=0,   sum_y F_{f(y)|y}<=I for every deterministic f.

Equivalently 1+R(sigma)=sup_{F>=0,F nonzero} W/L. One can see the normalization directly: for nonzero positive F, L>0, and rescaling F/L gives exactly the operator constraints above. The primal is min sum_f Tr omega_f-1 subject to sum_{f:f(y)=b} omega_f>=sigma_{b|y}, omega_f>=0, which is feasible with strictly positive large scalar omega_f. Conversely any feasible omega defines an LHS assemblage of normalization s, and the positive differences have common marginal and trace s-1, giving the precise generalized-noise robustness definition. Slater and the stated dual constraints prove the equality. The state robustness is R_steer^{B->A}(rho)=sup over finite Bob POVM families R(sigma), not an optimization over Alice input states or arbitrary bipartite states. This is the Piani--Watrous state robustness with the steering direction swapped into Datta's notation.

If steerability is described as absence of an LHS model for the whole (possibly infinite) measurement class, a finite witnessing subfamily suffices in finite dimension: for each fixed finite collection choose a probability measure on the compact hidden-state space times the compact product of finite deterministic outcome spaces; all model constraints for finite collections have the finite intersection property. Weak-* compactness of probability measures on this compact product yields a simultaneous model if every finite subfamily admits one. Thus absence gives a finite witness. The usual resource/steering definition already quantifies over finite assemblages, so this compactness detail is only needed for the alternate global formulation.

## 3. Exact cyclic balancing into a normalized POVM discrimination ensemble

Take any positive witness F from Section 2, with equalized b=1,...,B. Choose any finite integer h>=1 of auxiliary dummy labels and let q=B+h. Label all b by the cyclic group Z_q (the B original and h dummy labels are consecutive, but the order is otherwise immaterial). For every y set S_y=sum_{b original}F_{b|y}, and define

    G_{b|y}=F_{b|y}       if b original,
    G_{b|y}= -S_y/h       if b dummy.

Then sum_{b in Z_q} G_{b|y}=0 exactly. Extend the actual Bob POVM by zero effects for dummy outcomes. For every density tau, max_b Tr(tau G_{b|y})=max_{b original}Tr(tau F_{b|y}), since each dummy is nonpositive and all original F are positive. The actual witness value of G on the padded assemblage remains exactly W.

Choose c>0 with c I >= S_y/h for all y, for example c=(1+max_y ||S_y||)/h. All G+cI are PSD. Define the hidden labels x in Z_q, use uniform prior p_x=1/q, and give each unknown measurement the common outcome set a=(y,j), y=1,...,m, j in Z_q. Define the actual effects

    M_x^{(y,j)} = (G_{x+j|y}+c I)/(m q c).

These are positive and, for every fixed hidden x,

    sum_{y,j} M_x^{(y,j)} = [sum_y (sum_j G_{x+j|y}+q c I)]/(m q c) = I,

since cyclic translation x+j permutes all q labels. Thus each M_x is a literal normalized POVM on Alice's original d-dimensional space, with no subchannel postselection or ancillary output. The choice of c above even makes every effect positive definite. If distinctness of the q hidden POVMs is required, it also holds for any nonzero F: pick y with S_y nonzero. Exactly the h consecutive dummy labels have nonzero negative semidefinite G at that setting; all originals are positive semidefinite. A nontrivial cyclic shift cannot preserve a nonempty proper contiguous block in Z_q (it has a unique transition from non-dummy to dummy), so no two hidden measurement rows of this y are identical.

The exact optimal single-system score is

    D = max_tau sum_{y,j} max_x (1/q) Tr(tau M_x^{(y,j)})
      = [max_tau sum_y max_b Tr(tau F_{b|y}) + m c]/(m q c)
      = (L + m c)/(m q c).

We used that the maximum over x is the maximum over all cyclic b, the dummy labels do not increase it, and the q repetitions in j cancel the uniform prior factor 1/q. The optimization is over every density tau, not just the existing marginal rho_A.

For the given shared state, when Alice receives outcome (y,j) Bob performs the original POVM N_{b|y} padded by zeros, relabelling outcome b to x=b-j. This is exactly a legal q-outcome decoder N'_{x|(y,j)}=N_{x+j|y}. The resulting success value is

    B_strategy=(1/q) sum_{x,y,j} Tr[rho_AB(M_x^{(y,j)} tensor N_{x+j|y})]
      = (W + m c)/(m q c).

The first contribution sums G against the original assemblage; dummy effects contribute zero. The scalar c term sums the complete Bob POVM to identity for each y. Each b appears once for each j, so q repetitions cancel 1/q. The actual entanglement-assisted optimum B^rho is at least this strategy value.

If W>L, the strict advantage B^rho-D >=(W-L)/(m q c)>0 follows for every h>=1, including h=1. Conversely Datta et al. Theorem 1 proves an advantage impossible for LHS states; directly, for the assemblage of any Bob decoding family and any measurement ensemble, its discrimination score is a positive witness with classical maximum D. This settles the full stated conjecture in the precise original operational scope.

## 4. Exact optimal advantage ratio equals steering robustness

For any destructive measurement ensemble and any fixed-state Bob decoder, the matrices F_{b|y}=p_b M_b^y (here b is the hidden device label and y the returned outcome) are a PSD steering witness for the decoder assemblage. The LHS optimum of this witness is exactly D by Section 2, and its actual value is the assisted strategy score. The dual formula therefore gives B^rho/D <=1+R_steer^{B->A}(rho) for every ensemble, even if the prior is nonuniform. D>0 because guessing a most probable hidden label gives at least max p.

Conversely given any finite positive witness, choose h->infinity in Section 3 and c=(1+max_y ||S_y||)/h. For each h the constructed ensemble is finite with **uniform prior** and positive definite measurement effects, and its ratio is at least

    (W+m c)/(L+m c) -> W/L.

Taking the supremum over the original arbitrary finite Bob assemblage and positive witness yields B^rho/D supremum >=1+R_steer^{B->A}(rho). Together the bounds give exact equality, with no assertion that a finite q or h attains the supremum. The original strict-advantage conjecture is already settled by any finite h for a violated witness. This is the same logical settlement, strengthened quantitatively, not a separate open-problem count.

## 5. Unbounded advantage with perfect discrimination by maximally entangled states

For any prime-power dimension d take the standard complete family of m=d+1 mutually unbiased orthonormal bases, with rank-one projectors P_{b|y}, b in Z_d, y=1,...,m. This is the established prime-power MUB existence theorem (Wootters--Fields, *Optimal state-determination by mutually unbiased measurements*, Ann.Phys.191 (1989) 363--381). We do not claim a new complete-MUB construction. To obtain arbitrarily large d it even suffices to take odd primes with the standard finite-field quadratic Fourier bases.

Use hidden labels x in Z_d with uniform prior, common outcomes a=(y,j), j in Z_d, and define

    M_x^{(y,j)}=P_{x+j|y}/m.

These are actual positive complete POVMs since each shifted j row sums to I and the m settings are averaged. For maximally entangled rho=|Phi_d><Phi_d|, Bob measures the transposed y-basis P_{b|y}^T, guesses x=b-j and has conditional perfect discrimination. Indeed Tr[(P_{b|y} tensor P_{b|y}^T)rho]=1/d for each b, and the joint probability with a distinct basis outcome is zero. The full success sum is (1/d)*(m d^2)*(1/(m d))=1, so B=1 exactly.

The optimal single-system success is exactly

    D=(1/m) max_tau sum_y max_b Tr(tau P_{b|y})
      =(1/m) max_{b_1,...,b_m} ||sum_y P_{b_y|y}||.

For every selected unit vector per basis, their m-by-m Gram has diagonal 1 and offdiagonal modulus 1/sqrt(d). The selected physical sum shares nonzero spectrum with this Gram. For any complex vector z,

    <z,G z> <= sum_y |z_y|^2 + (1/sqrt(d))sum_{y!=y'} |z_y||z_y'|
             <= [1+(m-1)/sqrt(d)] ||z||^2

by ordinary Cauchy--Schwarz on the list of absolute values. This is a universal upper bound for the optimized single-system strategy; no need to know or attain its exact norm. At m=d+1 it gives

    D <= (1+sqrt(d))/(d+1),
    B/D >= (d+1)/(1+sqrt(d)) -> infinity.

Thus the independently posed unbounded-advantage question is affirmative even with perfect entanglement-assisted discrimination, uniform priors, fixed local input dimension d, and no post-measurement quantum access. This proves unboundedness along explicit dimensions; it does not claim the optimal asymptotic ratio or monotonicity at every integer d.

## 6. Exact evidence and boundaries

The companion standard-library Fraction replay checks the literal cyclic normalization, positivity in rational diagonal and noncommuting real-matrix witness controls (PSD Gram matrices and a certified scalar shift), all shifted decoding labels and exact score identities, dummy dilution convergence, and exact rational/cyclotomic controls of a prime-dimensional MUB perfect-discrimination example. The universal proof is algebraic convexity, not an optimizer result or a finite-state sample. The ratio SDP dual characterization is an explicitly credited standard theorem with its short derivation; the new ingredient is the physical balancing of the witness into normalized destructive measurement ensembles and the explicit perfect unbounded family. No full native Lean claim is asserted here. No claim of global first priority without independent survey beyond the bounded search.
