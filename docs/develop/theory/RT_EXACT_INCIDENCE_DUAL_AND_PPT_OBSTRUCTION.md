# RT: finite exact incidence dual, CLDUI separability, and a quantitative PPT obstruction
28 December 2026, 20:00 SGT research cycle. Repo-first actual protected dev IncidenceRecoveryCone.lean blob f3fdd5832553773cfcb2c706204994a12571ebd5 (rowProbability, rowQuartic, quartic_all_iff_probability, row_schmidt_elimination); DirectedThreeRoot.lean blob a50d2170dd868609a179c83171619d49284b6099, LiteralDirectedRoot.lean blob d9ec77cc56dec48d55661caeab6ba5039fcc5e47 from #47759; source volume docs/develop/theory/RT_MIXED_RANK_RECIPROCAL_COMPRESSION.md actual dev blob 8b94844c09f65480a04de2ca797cdf77c984382f (especially §§12,19–21 and arbitrary-size common-flux appendix). Current active RT source search and organization code search for pairwise-completely-positive / CLDUI did not find this connection. The CLDUI/PCP characterization itself is established literature: Nathaniel Johnston and Olivia MacLean, "Pairwise Completely Positive Matrices and Conjugate Local Diagonal Unitary Invariant Quantum States", Electron. J. Linear Algebra 35 (2019), 156–180, https://arxiv.org/abs/1807.06897. The new contribution asserted here is the exact physical RT incidence dual and its explicit PPT obstruction, not discovery of the PCP cone or world priority. The inherited arbitrary-CPTP/finite group incidence attachment is written proof, not newly formalized in full.

## 1. Arbitrarily many incidence rows: exact physical primal/dual theorem

A finite incidence instance has row label sets I_a (nonempty finite), source labels j shared among rows, positive route costs C_{a,ij} for i,j∈I_a. In actual reference k incidence, C_ii=n_i min(n_i,k), C_ij=n_i k for i≠j, each n_i positive. Choose physical allocations m_{a,ij}≥0 with Σ_{a,i:j∈I_a}m_{a,ij}≤γ_j, the source cap. B_{a,ij}=m/C. The complete row gate for each a is
    (Σ_i √(p_i q_i))² ≤ t + Σ_{ij} B_{a,ij} q_i p_j      for every probability p,q on I_a.
This is the existing literal IncidenceRecoveryCone.rowProbability. Its rank parameters include heterogeneous padded Schmidt rank: native row_schmidt_elimination exactly eliminates every nonuniform spectrum at fixed row probabilities, with uniform coefficients attaining worst case; we use the existing written channel correspondence. No single-row or homogeneous-type restriction is imposed.

Let atom α=(a,p,q) and f(α)=(Σ√pq)²; set coefficient c_{α,b,ij}=0 unless b=a, where c=q_i p_j/C_{a,ij}. For law on finitely many such atoms, weights λ_α≥0 sum1, let μ_{a,ij}=Σ λ c_{α,a,ij}. Put d_j=#available physical routes for source j; for γ_j>0 assume d_j≥1; zero caps may be removed. Then the exact unrestricted effective incidence loss is
    t_* = max_{finite atom laws} [ Σ λ f(α) − Σ_j γ_j max_{a,i:j∈I_a} μ_{a,ij} ],
possibly maximized with zero if allowing artificial budgets larger than physical. In actual γ_j≤1, C≥1, singleton p=q certifies nonnegative loss, so the outer max(0,·) is immaterial. Both extrema attained. Moreover there exists an optimal law with at most
    1 + D,   D=Σ_{j:γ_j>0}(d_j−1)
atoms, and for every saturated optimal allocation such a law can be chosen supported entirely on its tight row tests. This bound is independent of probability discretization and source rank.

Proof: filling any unused cap by a nonnegative amount on an available route cannot worsen any gate, so a saturated optimizer exists, and we may restrict to product of cap simplices P of affine dimension D. The worst affine loss max_α (f(α)−c_α·m) is continuous on compact P, because atom set is a finite disjoint union of compact probability-pair sets and coefficients and f continuous. Its minimum is attained. For any law, average is a lower bound on max, and minimizing that average over physical allocations independently per source gives the displayed max-route penalty (even if cap unused, coefficients nonnegative). Thus weak duality directly.

To prove equality and the D+1 bound, fix saturated optimum m*. Let A_* compact active-atom set where loss equals t*. In vector space parallel to affine hull P, let G be compact convex hull of gradients −c_α for α∈A_*. Let T=cone(P−m*) be closed polyhedral tangent cone. We claim G intersects T*={g:g·d≥0 ∀d∈T}. If disjoint, strict separation of compact convex G and closed convex cone T* gives d∈T with max_{g∈G} g·d<0 (using bipolarity T**=T and the homogeneous cone). For each d∈T, small positive steps m*+s d remain in P. On an atom neighborhood of A_*, directional gradients are uniformly strictly negative by compactness and continuity. On the compact remainder the active-loss slack has positive minimum; all gradients are bounded. Thus sufficiently small positive step decreases every affine loss below t*, contradiction. Choose g in intersection. Caratheodory in dimension D expresses it by ≤D+1 active gradients. These atoms all tight at m*, and the combined affine loss is minimized at m* because g∈T*. Its minimum equals t*, proving equality and attainment. No reliance on an infinite-dimensional dual optimum or constraint qualification.

Exact primal/dual complementary criterion for saturated allocation m: if every row gate holds at t and a law has every positive-weight atom tight there, and each positive m_{a,ij} lies on a maximum μ route for its source j, then t is global minimum. Conversely every saturated global minimum has such a law. These are useful concise optimality certificates; no assumption all rows have a common worst probability. The same proof yields rational strict infeasibility certificates for rational incidence costs/caps: approximate normalized atom amplitudes by rational vectors before squared normalization, then products p_i q_j and f are rational; approximate λ by rational simplex weights. If t<t*, strict dual margin survives because finite continuous objective and max. Also t* is a real algebraic number for rational inputs by real closed field quantifier elimination using nonnegative amplitude variables x_i,y_i with sums of squares 1 and polynomial rowQuartic. No claim of efficient algebraic complexity.

## 2. Exact PCP / separable CLDUI dual and PPT relaxation

For each row aggregate the two moment matrices
    N_a,ij=Σ_{α:a} λ q_i p_j,
    L_a,ij=Σ_{α:a} λ √(q_i p_i q_j p_j).
Thus (L_a,N_a) belongs to the real nonnegative-factor pairwise completely positive cone, generated by pairs ((x⊙y)(x⊙y)^T, (y⊙y)(x⊙x)^T) for x,y≥0. Conversely any such finite conic decomposition with Σ_a Σ_ij N_a,ij=1 is exactly an atom law by normalizing x,y and absorbing their squared norms into λ. Therefore the exact global dual in §1 is a finite conic optimization over PCP pairs:
maximize Σ_a Σ_ij L_a,ij−Σ_j γ_j max_{a,i} N_a,ij/C_{a,ij},
with trace normalization above. It is the separable CLDUI dual: the pair specifies
    ρ_{L,N}=Σ_{ij} L_ij |ii><jj| + Σ_{i≠j} N_ij |ij><ij|,  Nii=Lii.
One obtains this invariant state from product-vector projectors by averaging diagonal unitary phases U⊗conj(U). Conversely invariant separable states can be decomposed and phase-averaged in this way. Complex phase factors cannot increase the objective beyond taking absolute magnitudes of factors (N unchanged and sum L nondecreasing). Thus allowing all ordinary complex separable CLDUI states gives the same maximum. This is the precise connection to the established PCP/separability theorem; it is not an analogy.

The SDP relaxation of this dual replaces separability by positive partial transpose (PPT), equivalently L Hermitian PSD, N≥0, Nii=Lii and |Lij|²≤Nij Nji for all pairs. Explanation: CLDUI state PSD iff L PSD and every N_offdiag≥0. Partial transpose has singleton diagonals Nii and two-dimensional blocks [[Nij,Lij],[conj Lij,Nji]], so the stated tests are iff. Objective linear after epigraph variables for the maxima; stronger adversary, hence optimistic upper bound on necessary loss (more demanding primal). This is not a lower-bound relaxation of the primal. The primal row operator for M=tJ+B is W_M=Σ Mij |ij><ij|−|Ω><Ω|, Ω=Σ|ii>. The full row gate is block positivity, by actual homogeneous quartic and triangle inequality for complex amplitudes. A PPT pair has expectation energy Σ Mij N_ij−Σ L_ij; if negative, W is not decomposable as P+Q^Γ with P,Q PSD, since such decomposition has nonnegative expectation on every PPT state. State can be normalized by its positive trace with no sign effect. Conversely a decomposable witness implies the PPT gate.

## 3. Full-support tight product contact: exact decomposability rigidity

Let M entrywise positive, actual full row gate holds. Given any normalized positive p,q, let z_i=√(p_i q_i) and slack s=Σ Mij q_i p_j−(Σz_i)²≥0. Define
    L_ij=z_i z_j,  N_ii=z_i²,
    N_ij=z_i z_j √(Mji/Mij) for i≠j.
This is PSD/PPT by the pair product equality. Its energy is exactly
    s−Δ,   Δ=Σ_{i<j}(√(Mij q_i p_j)−√(Mji q_j p_i))².
Proof direct pair AMGM identity; no stationarity or rank assumption. Therefore every near-tight product contact with s<Δ produces a negative PPT witness.

At exact positive tight contact (s=0), W_M is decomposable iff Mij q_i p_j=Mji q_j p_i for every pair. Necessity follows by preceding explicit state, with any unequal pair yielding Δ>0. For sufficiency define diagonal gauge λ_i=√(q_i/p_i), Cij=λ_i Mij/λ_j. Pair equality means C symmetric. Product contact maps to z; positive diagonal local filter preserves full gate, and testing equal real amplitudes √u for u≥0 shows C−J copositive. Since z>0 and z^T(C−J)z=0, for any real v evaluate (z+s v)^T(C−J)(z+s v) for sufficiently small positive and negative s. Its linear term must vanish and quadratic coefficient nonnegative, hence C−J PSD. Then W_C explicitly decomposes as P+Q^Γ with
    P=Σ (Cij−1)|ii><jj| PSD,
    Q=Σ_{i<j} Cij (|ij>−|ji>)(<ij|−<ji|) PSD.
Expanding verifies identity; diagonal local positive filter transports decomposition to W_M. This gives an exact all-cardinality characterization at any positive tight contact; for partial support, the mismatch obstruction applies on that support but sufficiency for outside support is not asserted.

In saturated Markov root coordinates of prior §19, q0_i>0, h_i>0, r_i=q0_i/h_i, Σr=1, Aij=r_i r_j (h_i/h_j) Mij. Tight test p_i proportional q0_i/h_i² and q=q0; the gauge C=h_i/h_j M makes contact z proportional r. Thus nonreversible A (A≠A^T) is exactly a PPT-negative indecomposable row witness at the optimum; reversible full-gate roots are decomposable. This simultaneously explains why mandatory-directed roots cannot be certified by a PPT surrogate, and connects recovery to bound-entangled CLDUI witnesses. It applies directly to protected #47759 and arbitrary arity. In that concrete incidence all optimal effective matrices are nonreversible by prior exact lower and canonical PSD obstruction, so every optimal witness is indecomposable. This is not a claim of CPTP implementability of the indecomposable positive map: it is an entanglement witness for the scalar gate, while the actual recovery channel is inherited written CPTP.

## 4. Universal quantitative PPT dual obstruction at canonical reversible failure

More strongly, a single explicit PPT pair with a rank-two L block gives a lower bound uniform over EVERY possible original allocation, not a different witness chosen after seeing a nonreversible optimizer. At any saturated root t0 with r_i>0,h_i>0, Σr=1 and arbitrary effective M=tJ+B, define fixed root gauge Aij=r_i r_j(h_i/h_j)Mij. Assume source caps imply Σ_i Aij≤r_j at t0, and at t=t0+δ≥t0 imply Σ_i Aij≤r_j+s_j δ, s_j≥0. Actual floors B≥0 guarantee Aij≥ell_ij=t0 r_i r_j h_i/h_j for t≥t0. Set Lmax_ij=max(ell_ij,ell_ji). For arbitrary v define
    F=Σ_{i<j} Lmax_ij(v_i−v_j)²,
    E=Σ r_i v_i²−(Σr_i v_i)²−F.
This is exactly the prior canonical reversible signed-Laplacian quadratic C*=A_rev−rr^T, with no assumed actual reversibility. Suppose E<0. Choose 0<η<1 so E+η F<0, and ε>0 so ε(1−η) max_i v_i²≤η and ε(1−η) max_{ij}(v_i−v_j)²<1. Both possible. For each unordered pair put d_ij=(1−η)(v_i−v_j)² on a direction with larger floor, d_ji=0 (ties either), d_ii=0. β_j=1+ε v_j². In fixed gauge take
    L_ij=r_i r_j(1+ε v_i v_j),
    N_ij=r_i r_j(β_j−ε d_ij).
L=rr^T+ε(r⊙v)(r⊙v)^T PSD. Every N>0 by parameter choice, diagonals match. For pair with deficiency on ij,
    N_ij N_ji−L_ij²
      =(r_i r_j)² ε(v_i−v_j)² [η−ε(1−η)v_i²]≥0.
Thus it is a genuine PPT pair. For physical M use filtered N_phys,ij=(h_i/h_j)N_ij, L unchanged, preserving PSD/PPT. Its unnormalized energy is
    Σ Aij (β_j−ε d_ij) − Σ L_ij
      ≤ Σ_j β_j(r_j+s_jδ) − ε Σ ell_ij d_ij − [1+ ε(Σr_i v_i)²]
      = ε(E+η F)+δ Σ_j β_j s_j.
First inequality uses nonnegative β, d and exact caps/floors; no row-gate assumptions, no support restrictions, no stationarity of candidate. Therefore any PPT-feasible physical matrix obeys
    δ ≥ ε[-E−η F]/Σ_j β_j s_j >0
if Σβ s>0, or is impossible for all δ in domain if slope zero. If t<t0 impossible by original lower bound when applicable. This is a direct dual SDP certificate: since N_phys, L trace-positive, normalize; upper bound on energy holds for every allocation, hence exact lower bound on PPT loss. In physical affine root caps h_j(t)=t+γ_j(t)/(k Σn), fixed root column slope s_j=(r_j/h_j)h'_j. This theorem applies for arbitrary cardinality and heterogeneous ranks whenever the root cap inequality is available. It gives a new obstruction beyond all reversible/partition or Hessian-only relaxations.

## 5. Literal actual quantum incidence: strict exact PPT loss gap >10^−10

Use protected #47759: k=1, shared n=(5,7,2), private singleton counts m=(21,6,18), total each source1. Exact unrestricted actual effective incidence optimum t0 root of 5/(35t−20)+7/(20t−5)+2/(32t−17)=1 with lo=96324233818079/10^14 and hi=96324233818080/10^14. At root h=((35t−20),(20t−5),(32t−17))/14; r_i=n_i/(14h_i); h2>h3>h1. Actual full gate attained by previous explicit nonreversible matrix and all caps. The prior canonical negative vector in LiteralDirectedRoot.Ctest is v=(-3/10,1,0). Outward exact Fraction interval evaluation from [lo,hi] gives
    E<−3/100000, F<2/5.
Choose η=ε=1/50000, so η−ε(1−η)v_i²≥η²>0 and ε(1−η)(max |v_i−v_j|)²<1. Then E+ηF<−22/10^6. The column slopes s_j=(r_j/h_j)h'_j with h'=(35,20,32)/14, and β_j above; exact interval gives Σ β_j s_j<4. Consequently every PPT-feasible recovery decoder satisfies
    t−t0 > (1/50000)(22/10^6)/4 = 11/10^11 > 1/10^10.
This is a strict exact rational lower gap between the SDP surrogate and the true globally optimal full gate, not rounded optimization. The entire set of effective matrices ruled out through one explicit PPT witness. The source physical attachment is the previous written arbitrary-CPTP result and exact root formalization; no new full quantum assembly claim. The new theorem establishes a general obstruction to replacing RT with a separable-to-PPT SDP relaxation, even in concrete literal finite incidence.

## 6. Controls and status

Exact Python Fraction replay dec28f-rt-ppt-incidence-replay.py EXIT0. 600 heterogeneous rational profiles n=2..7, 5,600 exact pair PPT identities, 600 uniform-energy and 600 affine-shift bounds on arbitrarily chosen cap-feasible matrices (no row stationarity), 39 strict negative obstruction profiles, 600 contact defect identities. Literal root outward rational intervals verify E<−3/100000, F<2/5, slope<4, and strict gap. These controls corroborate proofs. Native coverage prepared separately; full separability/PSD/PPT operator assembly and exact global minimax strong dual remain prose unless explicitly compiled. No unrestricted RT closed form or proof of universal channel correspondence newly claimed.


## Independent assessment

A nonauthor independently reproduced the contact PPT energy identity, explicit decomposition, local positive-diagonal gauge, cone/finite-support separation and normalized cap/floor bound. Exact separate Fraction controls: 2,800 pair determinants, 600 energy and 600 affine bounds, 56 strict negative profiles, 300 contact defects, 300 reversible gauge checks and 12,550 P+Q^Γ entries. The exact lower gap at #47759 is greater than 235134/10^15 (2.35134e−10), strengthening the conservative stated 10^−10. The rank-two terminology concerns only the L block, not the full PPT state. No general unrestricted RT closure.
