# Qutrit strictly incoherent Kraus number: exact optimum twelve

## Public question and scope

Qiao, Sun, Wang, Li, Shen, Li and Fei, The reduction of the number of incoherent Kraus operations for qutrit systems, EPL 129 (2020) 60006, DOI 10.1209/0295-5075/129/60006, arXiv:2005.01083, Theorem 2 establishes the upper bound thirteen for the qutrit strictly incoherent (SIO) Kraus number. The conclusion (PDF p.5, lines 534–536) explicitly asks whether the upper bounds can be further tightened. https://arxiv.org/pdf/2005.01083#page=5. We settle exactly the SIO qutrit branch: every such CPTP channel has a decomposition into at most twelve strictly incoherent Kraus operators, and a particular explicit CPTP channel requires twelve. This is not the broader IO qutrit branch, nor the higher dimension question. All Kraus matrices may be complex.

Related earlier primary work: Streltsov–Rana–Boes–Eisert, Structure of the Resource Theory of Quantum Coherence, PRL 119 140402 (2017), arXiv:1705.04189 gives previous qutrit SIO bound 15. Rana–Lewenstein, Optimal decomposition of incoherent qubit channel, J Phys A 51 414002 (2018), establishes qubit IO optimum 4, not this SIO qutrit answer. Targeted public searches for qutrit strictly incoherent twelve/12 optimal Kraus, 13 bound and reduction, through current date found Qiao's 13 but no prior sharp 12. General IO lower bound 13 is not a contradiction. Org default GitHub search qutrit strictly incoherent Kraus showed no matching result, preliminary only; parent is checking actual protected dev before a priority claim. Search is bounded, not proof of absolute first.

## Model and exact support cover

A strictly incoherent Kraus matrix has at most one nonzero in each row and each column in the designated reference basis. Thus every nonzero support is a partial permutation and extends to a permutation of three symbols. Use unnormalized Choi matrix J = sum_l vec(K_l) vec(K_l)^*, with coordinate (c,r) indexing input column c and output row r. For permutation p in S3 set C_p = {(c,p(c)): c=0,1,2}, and let E_p embed C^3 on these coordinates in C^9.

Every SIO channel admits J = sum_p E_p B_p E_p^* with each B_p PSD Hermitian 3x3: assign each Kraus to an extending permutation and accumulate its supported rank-one outer product. Conversely every such decomposition gives an SIO Kraus representation by splitting each B_p spectrally. The channel, in particular trace preservation, is unchanged because J is unchanged. At most rank(B_p) Kraus are required from each block.

Two distinct p,q of the same parity share zero coordinates (their relative permutation is a 3-cycle), whereas opposite parity share exactly one (relative transposition). Each coordinate occurs in exactly two permutations, one even and one odd. Hence overlap graph is K3,3, and each edge identifies one distinct shared diagonal coordinate. Two distinct coordinates share a permutation iff their input columns and output rows differ, in which case the permutation is UNIQUE: two assignments determine the remaining third. Thus any overlap between two blocks can be transferred only on their shared diagonal, and every nontrivial offdiagonal is private.

## Universal upper bound twelve

Choose Hamiltonian directed cycle of permutations, written by their images:
(012) -> (021) -> (120) -> (102) -> (201) -> (210) -> (012).
Here image strings are not cycle notation. Every successive pair has opposite parity. At each vertex p mark its local coordinate e_p corresponding to its intersection with its successor q. Incoming and outgoing coordinates of each vertex differ: an overlap coordinate lies in exactly two permutations and predecessor differs from successor. All six selected global coordinates are distinct.

Consider all decompositions of the given J into the six PSD Hermitian B_p. This feasible set is nonempty and compact in a finite real vector space: each nonnegative block diagonal is bounded by the corresponding fixed diagonal of J; each offdiagonal is bounded in magnitude by the geometric mean of its two block diagonals by PSD; and the equality and PSD constraints are closed. Minimize the real linear functional F(B)=sum_p (B_p)_{e_p,e_p} on it.

If some B_p at the minimizer were positive definite, subtract a sufficiently small positive scalar epsilon from its marked diagonal (strict positivity is open, or epsilon<smallest eigenvalue) and add epsilon to the same global diagonal in its successor B_q. Both blocks remain PSD, their embedded sum is unchanged, and q's own marked outgoing diagonal is different from its incoming one. Thus F decreases by exactly epsilon, impossible. Every B_p is singular and has rank at most two (including zero block). The spectral decomposition of all six gives at most twelve strictly incoherent Kraus matrices representing exactly the original J. No assumption of strict positivity on J or input channel is required.

## Explicit lower-bound channel

Let b=1/24 and d=1/6, and take the same block at each permutation:
B = [[d,b,i b],[b,d,b],[-i b,b,d]].
This Hermitian block is positive definite because d>2b (strict diagonal dominance, or quadratic form bound). Define the literal 9x9 Choi matrix J = sum_p E_p B E_p^*. This exact Gaussian-rational matrix has diagonal 1/3 everywhere; every distinct-coordinate pair with unequal c and unequal r has the unique B entry with its input indices as row and column; every other offdiagonal is zero. This specification uniquely gives all 81 entries.

J is positive definite, since its embedded positive definite blocks cover all nine coordinates. It is CPTP: partial trace over output equals I3, as each input diagonal receives six d=1/6 contributions and every non-diagonal input entry with equal output row is zero. It is SIO by block spectral decomposition.

In any SIO Kraus representation of this channel, each nonsingleton Kraus belongs to exactly one extending permutation (because any two supported coordinates determine it). Singleton Kraus do not contribute to offdiagonals. In a given permutation all three pairwise offdiagonals of J on C_p are nonzero and private to p. If at most one nonsingleton factor belonged to p, its vector v must have all three entries nonzero, and its pairwise products equal B12,B23,B31. A rank-one outer product always satisfies
(v1 conjugate(v2))(v2 conjugate(v3))(v3 conjugate(v1))=|v1v2v3|^2 >= 0 real.
But B12 B23 B31 = -i b^3, strictly imaginary nonzero. Contradiction. Thus every one of the six permutations needs at least two nonsingleton Kraus, and the six groups are disjoint. At least twelve Kraus in every representation, regardless of any singleton or zero Kraus. Combined with universal upper bound, optimum is exactly twelve.

Optional literal decomposition into six rank-two PSD blocks: let x=(4-sqrt(13))/24. At every cycle vertex replace the outgoing diagonal d by x, the incoming diagonal d by 1/3-x, leave the third d and all offdiagonal entries unchanged. For each cycle edge the two diagonal contributions still sum 1/3, and other edges unchanged, so the Choi matrix is fixed. Every block's diagonal sum is 1/2, and product is x(1/3-x)d = (1/192)(1/6)=1/1152; real part of offdiagonal triple product is zero. Determinant = 1/1152 - b^2/2 = 0. All diagonals positive and all pair minors positive: min pair product x*d > b^2 because 4-sqrt(13)>1/4 (sqrt(13)<15/4). Thus each Hermitian block PSD of rank exactly two. Spectral decomposition gives exactly twelve operators.

## Exact reproducibility and boundary

Replay dec31-qutrit-sio-optimal-kraus-twelve-replay.py, Python/Sympy, verified exit 0: six-cycle and overlap incidences, all nine coordinates and thirty-six coordinate pairs, exact full rank J, partial trace I, nonreal triple product, rank-two principal-minor checks and equality of all 81 entries after directed transfers. Replay is a supplementary literal exact witness, not the universal proof (compact minimizer above).
No Lean-native claim. No IO claim. Independent review and protected library duplicate check required before claiming KPI.
