# Exact triple hierarchy for six, seven, eight and twelve outcomes; physical optima at eight and twelve

This is an extension of the previously sealed n=3 and n=5 results on Designolle–Farkas arXiv:2609.20728v1 Conjecture 10 (Eq.24, HTML lines 291–298). For n∈{6,7,8} let c_n be the largest real zero of c³−3c/n−2/n²=0, and eta_n=(1+c_n)/3. Then for every t≥4 the literal selected-parent SOS hierarchy satisfies χ^g_{3,t}(n)=eta_n. The lower bound is the explicit Gram certificate below; the all-level upper is our previously audited analytic contextual pseudo-dual for any n≥3. Padding length-four amplitudes gives feasibility at every higher level.

At n=8 the equality also holds for the actual universal incompatibility χ^g_3(8). A universal parent supplies the lower bound independently of dimension. Designolle–Farkas Theorem 7, Eqs.12–13, arXiv:2609.20728v1 HTML lines 196–204, supplies the reverse inequality from H_8=H_2^{⊗3} and seven Hermitian anticommuting complex Clifford generators on C^8, hence rank-eight 3-UMs in dimension 64. Their fixed triple bound Eq.16 and equality Eq.19 yield eta_8. Indeed every eight-outcome 3-UM is maximally incompatible by combining our universal lower and their selected-sum bound. The Hadamard–Clifford witness and fixed triple upper are prior results, not ours. The missing exact universal lower is our contribution. No physical equality or existence claim for n=6,7; no full Conjecture 10; no claim t=4 minimal. This is one same-dossier extension, not additional solved-conjecture KPI.

## Certificate and verification

Each certificate.json is exact in Q(c_n), represented by rational triples [a,b,d] for a+b c_n+d c_n². It records the 46 reduced selected words of length ≤4 in X1,X2,X3, 27 sparse parent amplitudes in these words, a symmetric 27×27 cubic-field matrix Z, the reduced marginal words of length ≤4 in the literal retained projections P,Q_1,...,Q_{n−1},R_1,...,R_{n−1}, four marginal amplitude families v_l of dimension 62,39,39,25 with integer coefficients, and corresponding symmetric cubic-field Gram matrices W_l. There are 3542,6386,10642 marginal words at n=6,7,8. Interpret G as the average over the six setting permutations of p*Zp. The exact normalization is sum over all selected outcomes G=I. The marginal identity for first-setting selected P is

sum_{b,d} G_{a b d}−eta_n P = sum_{l=0}^3 d_l Average_{g∈S_{n−1}×S_{n−1}} g(v_l* W_l v_l),

where d=(1,n−2,n−2,(n−2)²). Independent relabeling of the other two settings preserves the fixed omitted outcome and P. Every matrix is positive definite and every amplitude has reduced length at most four, so this is a genuine SOS in the specified selected-parent hierarchy, including positivity of G itself. By setting and outcome symmetry all marginals have the identical identity. The construction does not rely on any numerical SDP, representation decomposition, or irreducibility assumption in the proof.

Exact replay is via python verify-general-certificate.py certificate.json (pure standard library) or python verify-general-fast.py certificate.json (uses an integer-only C++17 oracle verify_orbit_products.cpp in the same directory; g++ available). Both verify normalization by exact substitution of final outcomes I−sum of the retained projections, and coefficient equality by independent orbit aggregation. The selected parent and residual are invariant in the retained-label permutation group; averaging preserves orbit totals. A word orbit is determined by its ordered setting pattern and first-occurrence numbering of retained labels. Group-invariant polynomials agree iff orbit coefficient sums agree; the verifier compares ordered words without identifying reversals. The C++ oracle expands every ordered pair of base marginal amplitude terms, fully reduces projective products, and accumulates exact signed 128-bit integer multiplicities. For these explicit finite inputs, products and accumulated totals are bounded by (# pairs) times max amplitude coefficient², safely within 128 bits. All field operations remain Python Fraction, no floating point. Exact interval LDL/Schur positivity uses 180 rational bisections of the largest root in the increasing interval, followed by outward fixed-point rational enclosure precision 10^-60.

Untouched independent replay: n6 standard Python 18,563,570 integer pair products; n7 ordered C++ 83,520,524; n8 ordered C++ 197,181,696. Each has 321 parent coefficient words and 2798 residual orbit words. Exact interval lower pivot floor (10^15 times lower bound):
n6: [107429622409,10522389,770000438,488183989,688810828].
n7: [61458076708,2986144,142403079,148346729,706813795].
n8: [14182298806,1017831,210002958,181484090,650132885].
All strictly positive, all exact identities PASS. Each generation separately checks all 5983 raw equations; exact rank 1983. n5 ordered-oracle regression PASS 10,630,284 pair products.

Priority: original authors' v1 tables only numerical approximations, no exact new finite certificates; their text still formulates Conjecture 10, and subsequent Ganz Hexagon 2612.00398v1 solves n=4 rather than these values. Same bounded priority search as n5 and main dossier; no absolute global priority or full general conjecture claim.

Hashes:
n6 certificate 9055875ad6dcd55538b981bb643db7197b19b2b52e221e1e51373a5f637d9772
n7 certificate 7cf7644eac214dbc3cd79a8a9ae7f79c9de8fa88abaafda3646d130c2394c7d1
n8 certificate 15e5c3cfb68206d0460c4c25f6cf22afd4385f79f7f59bdec63ddc206949130c
Python verifier b4aa985393b287d52f5cdfb5bbd2b498b8cf2d64ad2c4362479767616b1d9b37
Fast Python verifier 641a3c57cbf3e47725b3b6b526e597bf16d2d347eda89d5d61082de916a31631
C++ ordered oracle 215d5b0f53504cb392c5cdc1229156a4dfc85eadebb3eb879e50440d859ab8f4 (includes n=12 support)

No full kernel verification of the large finite certificates is claimed. The main native ContextualCore and LocalMarginalGeometry have independently sealed reusable Lean cores; this addendum introduces no duplicate formalization KPI.



# Twelve-outcome exact hierarchy and physical optimum

This parameter extension of Designolle–Farkas arXiv:2609.20728v1 Conjecture 10 (Eq.24, HTML lines 291–298) proves for n=12 and all t≥4 that χ^g_{3,t}(12)=η=(1+c)/3, where c is the positive zero of c³−c/4−1/72=0. The all-level upper follows from the independently audited contextual pseudo-dual theorem for every n≥3. The attached exact degree-four Gram certificate provides the matching lower. The selected-sum construction and positive finite average interpretation are literally the same as the preceding section; the marginal averaging multipliers are 1,10,10,100 and there are 50,426 retained reduced marginal words. Parent and marginal Gram sizes are 27,62,39,39,25. The equality holds for actual universal compatibility as well, χ^g_3(12)=η, as follows.

## Explicit prior witness: real Hadamard and Clifford rank

Designolle–Farkas Theorem 7, Eqs.11–13 (arXiv:2609.20728v1 HTML lines 185–204), constructs a 3-UM from real Hadamard matrices H and H̃ of order n and two-sided Clifford unitaries E_a on C^r; their Eq.16 gives the selected-sum upper η, with exact fixed-triple equality Eq.19. At n=12 use H=H̃ given by Paley over Z/11. Let χ(0)=0 and χ(x)=+1 for nonzero quadratic residue, −1 otherwise. Define Q_{ij}=χ(j−i), i,j∈Z/11, and

H = [[1, all-one row], [all-one column, Q−I_{11}]].

Since −1 is a nonresidue, Qᵀ=−Q, row sums zero, QQᵀ=11I−J by the quadratic-character orthogonality identity. Direct exact integer replay also checks HHᵀ=12I (144 entries). All H entries ±1. For five qubits set
Γ_{2j−1}=Z^{⊗(j−1)}⊗X⊗I^{⊗(5−j)},
Γ_{2j}=Z^{⊗(j−1)}⊗Y⊗I^{⊗(5−j)} for j=1,...,5, and Γ_{11}=Z^{⊗5}.
These 11 Pauli strings are Hermitian, square to I, and anticommute (the first position of unlike nonidentity factors accounts for the sign). Therefore E_1=I, E_a=i Γ_{a−1} for a=2,...,12 satisfies both Eq.13 relations. This is rank r=2^5=32, hence the known construction realizes a genuine 12-outcome 3-UM in dimension 12×32=384. Its visibility ≤η by the selected-sum bound. Our universal exact SOS lower applies to all finite-dimensional n=12 measurements by simultaneous Naimark dilation, proving equality of the universal physical minimum (and maximal incompatibility of every n=12 3-UM). The explicit Paley–Clifford realization is prior mathematics, not our novel result. The new exact universal lower is the contribution.

For n=8 the same proof uses explicit Sylvester H_2^{⊗3} and seven Pauli strings on three qubits, rank8 dimension64. The companion verify-prior-3um-witness.py independently checks Hadamard integer products and exact Hermitian Pauli anticommutation for both orders.

## Exact certificate replay

Original certificate SHA256 c0b8302679e385e1497925f1a8e29797cb2d4c59b0466850ebb867566d42fcd2 (1,913,201 bytes). Replay with `python verify-general-fast.py certificate.json` and the C++ ordered oracle in the same directory; the only change to the n678 oracle is that its n guard allows 5≤n≤16. The canonical label pack uses setting*10+first-occurrence index; a degree-eight alternating word has at most four occurrences per setting so labels fit in five bits without overlap. The reduced concrete labels fit the seen[64] table for n≤16. Integer coefficient accumulation uses signed 128-bit, with actual max amplitude coefficient 1584, so no overflow even for all 3,000,250,624 nonzero ordered products. The resulting exact orbit coefficient and parent normalization comparisons PASS, including full word-order distinctions. Positive Gram interval lower-pivot floors after multiplying by 10^15 are [78550477070,326,1255166,7835,266962954], all strictly positive. The interval proof itself works in 60-decimal outward rounding, not rounded eigenvalues. 321 parent coefficient words, 2798 marginal orbit words. Separate exact generation verified all 5983 equations at elimination rank 1983.

Exact contact verifier PASS n=12, so equality-rigidity.md also applies: every finite-dimensional POVM triple at η has a nonzero reducing genuine 3-UM block and conversely; no attainment below dimension24 (rank-one no-go), known attainment at every d≥384 by direct sum. No claimed exact minimum attainment dimension between24 and384.

Bounded priority search: original authors' v1 still formulates Conjecture 10; Ganz Hexagon 2612.00398v1 solves n=4 only. Targeted searches for 8/12-outcome exact universal minima and current protected registry did not locate exact prior solutions. Same public conjecture dossier, not another KPI. No all n,k closure, no exact earliest level, no full kernel formalization of this finite certificate.


Independent audit: actual Hadamard/Clifford witness construction, exact normalization and interval Gram positivity, word labeling and integer range, and the reducing-block geometry were independently checked. In particular, n=8 ordered coefficient replay and all listed contact spans were independently reproduced. The full certificate is a written proof plus exact replay, not a kernel-verified Lean theorem.
