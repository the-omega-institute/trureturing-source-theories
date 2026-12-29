# Exact triangle obstruction for type (0,0,4) H2 mismatch

<a id="generic-v1"></a>

This strengthens the finite partial-isometry viewpoint from #1579. For an actual complex MU triangle A,B,C, suppose each link admits a specified H2 partition. At each vertex compare the two link-induced ray matchings, with mismatch types 0 (same), 4 (alternating four-cycle and a common pair), or 6 (alternating six-cycle). We prove that a triangle with mismatch pattern (0,0,4), up to permutation of vertices, always contains a Fourier-equivalent actual MU pair and therefore cannot have any fourth complex MUB. No assumption that arbitrary triangles have such partitions is made. The pattern (0,0,6) and more general mismatch patterns are not settled here.

Primary established input Karlsson arXiv:1003.4177 and Jaming et al. arXiv:0902.0882 Theorem1.4, plus the actual library #1477, #1482, #1573, #1578 and #1579. We do not use disputed counts of H2 minors.

## 1. Actual skew antiunitary products

If any specified H2 link is a scalar branch in #1578 Section1, the Fourier conclusion holds already. Otherwise let S_AB,S_BC,S_CA square to -Id and preserve the corresponding actual ray pairs. Define
 D_A=S_CA S_AB^{-1}, D_B=S_AB S_BC^{-1}, D_C=S_BC S_CA^{-1}.
Then D_A D_B D_C=Id, all D_X are complex linear unitaries. At A and B the two matchings are equal, so D_A and D_B are scalar diagonal on the three actual pair packets. At C they differ by a four-cycle; D_C interchanges two pairs of actual rays and fixes the remaining ray pair. Denote its scalar eigenvalue on the fixed pair by lambda_C. Its other four eigenvalues are mu_C,-mu_C each twice. Indeed D_C=S_BC S_CA^{-1}, and each of the alternating four-cycle's induced two-cycles is monomial; S_CA interchanges their two-cycle spaces and conjugates D_C to its inverse. Since S_CA is antiunitary, the square phases of both cycles are equal. This also shows lambda_C may a priori coincide with either sign of mu_C.

If D_A is scalar, S_CA is projectively S_AB, so S_AB and S_BC are two actual square-minus-one antiunitaries preserving B,C, with the same B matching and a different C matching. The one-sided mismatch theorem #1579 Section1 forces a Fourier pair. The same reasoning applies if D_B is scalar. Hence in the residual non-Fourier case both are nonscalar.

Normalize the common-S_AB pair by the quaternionic order-three Fourier frame: A packet coordinates are standard, B packet frame is Q(F3) with scalar F=(omega^(ij)/sqrt(3)), all actual ray orientations retained. Let D_a=diag(a_0,a_1,a_2), D_b=diag(b_0,b_1,b_2) with all |a_i|=|b_j|=1, the scalar packet eigenvalues of D_A,D_B. These are unaffected by any quaternionic coordinate changes of individual packets. In grouped spin order the unitary D_C^{-1}=D_A D_B has two spin blocks
    M=D_a F D_b F*,
    M'=D_a conjugate(F) D_b F^T = D_a M^T D_a^{-1}.
Consequently M and M' have exactly the same eigenvalues including multiplicities; in M they are lambda=lambda_C^{-1}, mu=mu_C^{-1}, -mu. Note that the literal fixed C pair consists of eigenrays of D_C and thus D_C^{-1}, not generally any particular spin coordinate vectors.

## 2. Exclude the repeated-eigenvalue case

If lambda=mu or lambda=-mu, the eigenvalues of M are a repeated scalar nu and its negative. Thus M=nu(Id-2vv*) for a unit vector v, where the rank-one projection onto the distinct eigenvalue is vv*. Write L=F D_b F*, a circulant with diagonal l0 and two off-diagonal coefficients l1,l2. If any v_i=0, the corresponding off-diagonal row of M vanishes. Since M=D_a L, both l1,l2 vanish, forcing L scalar and hence D_b scalar, excluded above. Otherwise every v_i is nonzero. The moduli of off-diagonal entries of M are symmetric by its Hermitian form up to phase, hence |l1|=|l2|. The products |v_i v_j| for i!=j are all equal; consequently |v_i|²=1/3 for every i. But now the three diagonal entries of M are the same nonzero nu/3. In M=D_a L they are a_i l0, so l0 is nonzero and every a_i equal, forbidden. This eliminates repeated eigenvalues without assuming any flatness of the fixed C rays or their span.

## 3. The distinct fixed eigenspace forces cubic phase arrays

Take unit eigenvector v of M at lambda. Its eigenvalue is simple in M and M′ by Section2. Since M is unitary, M^T conjugate(v)=lambda conjugate(v). The corresponding eigenvector in the minus spin block M' is D_a conjugate(v); denote it by v'. Thus the exact two-dimensional fixed eigenspace of D_C^{-1} at lambda is the direct sum of the two spin lines v,v'. It is precisely the span of the literal fixed pair of C rays, because those two rays are orthonormal and lie there. We do not make any assumption on the actual orientations of these two rays inside that space.

By MU, the sum of squared overlaps of those two C rays with the two actual A rays in any given A packet is 4/6=2/3. This is the trace of the projection onto the fixed C eigenspace restricted to the A packet (basis-independent). In the spin coordinates it equals |v_i|²+|v'_i|²=2|v_i|², hence |v_i|²=1/3 for all i. In B coordinates the corresponding vectors are F* v and F^T v'. The eigen-equation M v=lambda v, after conjugation and rearrangement, gives
    D_a conjugate(v)=lambda conjugate(F) conjugate(D_b) F^T conjugate(v),
    F^T v'=lambda conjugate(D_b) conjugate(F* v).
Thus the two B vectors again have equal component masses; actual MU of the same fixed C pair gives |(F* v)_j|²=1/3 for every j. This argument uses only actual fixed rays and projectors, not a substitution of spin eigenvectors as C rays.

We recall the elementary qutrit scalar chirp fact: if a normalized scalar length-three sequence x and its Fourier/Fourier-inverse both have constant masses 1/3, the three adjacent unit phase ratios r_i=x_(i+1)/x_i have product1 and sum0. The latter is the zero cyclic autocorrelation condition. Thus they are an equilateral triple; their product1 forces them to be the three cubic roots, in some order. Every permutation of these roots is affine in i modulo three, with nonzero slope. Integrating the ratios shows x_i is a common unit phase times omega^(e i²+d i)/sqrt(3) with e=±1,d modulo3. Conversely these chirps have flat Fourier mass, by their zero autocorrelation. This includes all scalar flat sequences of this type without a density or genericity assumption.

Now x=F* v is flat and so is F x=v; hence both v and x are such chirps. By M eigen-equation y=D_b x is also flat, and F y=lambda D_a^{-1}v is flat. Therefore y and F y are chirps as well. Taking their pointwise ratios with x and with v proves both b_j and a_i are common phases times cubic-root quadratics, allowing the quadratic coefficient to be zero. A constant array is already excluded. If b is nonconstant linear, F D_b F* is a nontrivial cyclic shift on A packets (scalar phase times permutation), so M is a weighted length-three cycle. Its spectrum is a scalar times all three distinct cubic roots, with no opposite eigenvalue pair. The same applies to linear a by passing to B coordinates. Thus both are genuine quadratics.

## 4. Exact quadratic array cases and final physical contradiction

A nonconstant quadratic exponent on three indices has one exceptional value and two equal values. Independently move those exceptional A and B indices to 0 by cyclic packet relabelings and compensating quaternion Fourier row and column phase gauges. These gauges transport actual ray coordinates and preserve scalar packet eigenvalues and axial status; no actual rays are mixed. Global phase rescaling of the three skew antiunitaries permits independent global normalizations of D_A and D_B (with D_C adjusted to keep their product identity). We may therefore put
    a=(alpha,1,1), b=(beta,1,1), alpha,beta in {omega,omega^2}.
Then L=Id+(beta-1)P with P the projector onto the uniform scalar vector, since b's exceptional index is 0. It is real-symmetric in its matrix pattern (complex scalar coefficients), and M'=M because F and conjugate(F) give the same P. In particular the antisymmetric unit vector v_0=(0,1,-1)/sqrt(2) satisfies M v_0=v_0.

If alpha and beta are opposite, det M=alpha beta=1 and tr M=(alpha+2)(beta+2)/3=1. The other two eigenvalues thus sum to zero and multiply to 1, namely i and -i. Therefore the non-antipodal fixed eigenvalue lambda must be 1. Its unique spin eigenvector v_0 is not flat, contradicting Section3. This handles both opposite sign cases.

If alpha=beta, put zeta=-conjugate(alpha), so zeta²=alpha and zeta has unit modulus. The three orthonormal eigenvectors/eigenvalues are explicitly
    v_0=(0,1,-1)/sqrt(2), eigenvalue 1;
    v_1=(2 zeta,1,1)/sqrt(6), eigenvalue -1;
    v_f=(zeta,-1,-1)/sqrt(3), eigenvalue zeta.
Direct substitution into D_a(Id+(alpha-1)P) proves each assertion. Thus the fixed pair eigenvalue is zeta (neither plus nor minus1), and its eigenspace in both spin sectors is v_f times the spin coordinate. Since the last two coordinates of v_f are equal, F* v_f=F^T v_f. It is flat, either by the chirp argument or direct computation. In the A packet coordinates the actual fixed C ray pair has projection block v_f(i) times one and the same spin-coordinate unitary frame; in the B packet coordinates it similarly has block (F* v_f)(j) times that same spin-coordinate frame. These scalar factors have equal modulus 1/sqrt(3). Choosing physical ray phases in the fixed C pair allows its spin frame to be SU(2), with one physical unit Bloch orientation c. The actual A/B ray coordinates are the arbitrary transported pair orientations n_i,m_j retained in the common-S_AB Fourier frame. Because all the indicated C projection matrices are scalar times the same spin frame, the physical MU gates force
    n_i dot c=0 for all i, and m_j dot c=0 for all j.
This is a genuine assertion about overlaps of the actual two fixed C rays, regardless of the actual remaining four C rays.

But for AB the column 0 Fourier block has relative rotation identity, so all n_i are perpendicular to m_0. In the residual non-Fourier case #1573 ensures no axial lines and at most one transverse line. Hence the three n_i cannot all be parallel: all transverse would force axial on B; all axial is forbidden; all mixed parallel contradicts another AB column's three rotated copies spanning R^3 (nonzero axial sum plus transverse two-dimensional differences). Thus span(n_i) has dimension exactly two, since all are perpendicular to m_0. The line perpendicular to all of them is unique, so c is parallel to m_0. Yet m_0 dot c=0, impossible for two nonzero lines. This settles both equal-sign cases without needing any condition on the other four C rays.

**Conclusion.** Every actual H2 MU triangle with specified local mismatch pattern (0,0,4) contains a Fourier-equivalent physical pair or its transpose, hence cannot extend to any four complex MUBs by the credited Fourier theorem. This is a new actual composition constraint between link matchings, separate from the negative pair-uniqueness result #1579. No claims about (0,0,6), any other noncoherent pattern, missing H2 links, or unrestricted MUB6 are made.

## Exact replay and scope

Standard-library exact arithmetic verifies all 81 normalized cubic-array phase pairs, spectral opposite-pair condition and exceptional-index reductions, the four explicit quadratic normal cases and their eigenvectors, Fourier plus/minus equality of the fixed vector, and the elementary cubic chirp phases. The replay is a supplement to the analytic argument, whose continuous multiplicity and projection arguments do not rely on finite sampling. No native Lean proof of the full theorem is claimed.

## 追加锚（本行以下为增补区）
