# All-order Bell relation certification via the selected-sum theorem

This is an optional strengthening of the direct three-setting Bell proof, not a separate claim of solving the primary authors' same correlation-characterization question twice.

For every k,n>=2, define the polynomial from Designolle--Farkas arXiv:2609.20728v1 Eq.5,

    mu_{k,n}(x)=(1-(1/n)d/dx)^k x^n,
    lambda_{k,n}=largest real root.

Let Lambda be its set of distinct real roots together with 0. All roots are nonnegative. The protected source PR #2012 (MUB_DESIGNOLLE_FARKAS_ALL_ORDER_UNBIASED_EQUIVALENCE.md, blob 983f626fcc0cc2cc30af630cc30436bcb2938422) proves the all-order algebraic/spectral equivalence, while #2235 (MUB_ALL_ORDER_SELECTED_SUM.md, PR diff blob 5e7b032d6f) proves the actual arbitrary-rank selected-sum equality rigidity:

    max_s ||sum_i P_{s_i|i}|| >= lambda_{k,n},
    equality iff the tuple is an algebraic k-UM,

for every finite-dimensional nonzero complete PVM tuple, including variable and zero ranks. This is crucial: merely knowing an algebraic/spectral equivalence with prescribed spectrum multiplicities would not suffice for the argument below. We use the stronger maximal-norm theorem, not an unsupported spectral-multiplicity inference.

Both Bell parties receive the k distinguished n-outcome settings and one auxiliary setting indexed by each full selected string s, with outcomes Lambda. Exactly as in the sealed direct 3-UM proof, define r_s on the common event list with +1 at the k selected distinguished events, -ell at the auxiliary event labelled ell, and 0 otherwise. Choose C=1+sum_s ||r_s||^2/2. Define

    L_{k,n}=C sum_e [p_A(e)+p_B(e)-2p(e,e)]
                       + sum_s sum_{e,f} r_{s,e} r_{s,f} p(e,f).

The same explicit Cauchy--Schwarz and polarization proof proves L>=0 for arbitrary finite quantum strategies, including POVMs and mixed states after simultaneous local dilations and purification. At zero every event is synchronized and every r_s relation annihilates the shared vector. The same support descent proves that the original distinguished effects restrict to actual projectors on both nonzero reduced-state supports. On these supports, each selected sum S_s satisfies a polynomial with roots in Lambda, because S_B psi=H_A psi, H_A=sum_ell ell A_{ell|s}, and H_A commutes with S_B. Thus ||S_s||<=lambda_{k,n} for every s. The actual all-order equality theorem yields algebraic k-UMs on both supports. This does not require checking lower-subset spectral multiplicities or even adding auxiliary settings for them.

Conversely, if any algebraic k-UM exists in finite dimension, every selected sum has characteristic polynomial mu_{k,n}^r by the all-order algebraic/spectral equivalence #2012. Measuring its spectral projectors, with zero projections for unused labels, and using the transpose/maximally-entangled construction gives L=0. Therefore this single explicit Bell functional has an attained zero exactly if finite-dimensional algebraic k-UMs exist at k,n; saturation certifies their relations for arbitrary finite-dimensional strategies.

There is a strict positive local bound. For n>=2, lambda_{k,n}<k whenever k>=2. To prove this without assuming a k-UM exists, let mu_{m-1,n} have largest root b and all n real roots b_j (count multiplicity). Above b the function sum_j 1/(x-b_j) strictly decreases from infinity to zero. The unique largest root of mu_{m,n} lies there, where this logarithmic derivative equals n. At x=b+1 every term is <=1, and at least one is <1 because the previous polynomial has at least two distinct roots. Distinctness follows directly from the coefficients for every m>=1: for mu_{m,n} the sum of roots is m and the sum of squares is m+(m^2-m)/n; the sum of squared deviations about m/n is m(1-1/n)>0. Thus lambda_{m,n}<lambda_{m-1,n}+1 and induction from lambda_1=1 gives lambda_{k,n}<k.

A deterministic local table with any mismatch has synchrony error D>=2. A synchronized deterministic table has a selected string matching all k fixed outcomes, so the corresponding scalar relation is k-ell_aux>=k-lambda>0. Thus L>=min(2,(k-lambda)^2)>0 on all deterministic local tables, hence on all local hidden-variable tables. At every actual realizable k,n the quantum value zero strictly violates this bound.

Scope: this is exact finite-dimensional relation certification and a single Bell inequality, conditional on realizability; it is neither a unique state/measurement isometry self-test nor a proof of k-UM existence for an unresolved order. In particular no new 4-UM construction or nonexistence is claimed. It uses the already delivered all-order mathematical result and the new Bell SOS bridge, not another independently counted selected-sum settlement.
