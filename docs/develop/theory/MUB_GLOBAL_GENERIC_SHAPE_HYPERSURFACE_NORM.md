# Generic no-go for actual quaternionic MU quartet shape data by an exact finite-algebra norm obstruction

This is a global intrinsic obstruction, not a finite box exclusion. For every actual all-independent quaternionic mutually unbiased quartet in H³, its four real intrinsic anchor shape constants lie on one proper real algebraic hypersurface. In particular the set of shape quadruples realizable by such a quaternionic quartet has empty interior and four-dimensional Lebesgue measure zero in the full intrinsic shape parameter space. The proof is exact: an explicit finite free algebra represents a superset of all possible shape-only coherent face branches, and a literal relative-mass cube invariant has nonzero multiplication norm. Nonzeroness is certified by an exact split finite-field computation of ALL 49,152 algebraic branches, not only physical real branches or a numerical search. This does not assert that no quaternionic quartet exists, that the hypersurface is empty, or that unrestricted complex MUB6 is settled.

Actual prerequisites: source #1639 (common anchor discriminant, strict co-oriented profile order, transported cyclic tensor), #1647 (actual oriented moments and relative mass gauge), #1873 (pairwise distinct intrinsic shape constants for actual all-independent quartets), #1874 and subsequent exact shape-quartic characterization, and #1884 (character-free actual cross-mass phase cube invariant). The preceding full nonminimal interior exclusion motivates this stronger algebraic approach but is NOT used as evidence that a nonzero norm exists; the independent finite field specialization below proves nonzeroness globally.

## 1. Compact algebraic coordinates encoding every actual coherent quartet branch

Let X_0,X_1,X_2,X_3 be four formal independent anchor shapes, with anchor 0 the chosen coordinate line frame A and the others B,C,D. In a true all-independent quartet they are distinct by #1873. For each of the three faces containing A, t=(0,i,j), write W_t=X_0+X_i+X_j, U_t=X_0 X_i+X_0 X_j+X_i X_j, V_t=X_0 X_i X_j. The exact scale quartic is
 P_t(R)=(81U_t²−324V_t W_t+648W_t)R⁴
 + (432U_t V_t−864U_t−1728W_t²)R³+5184U_t W_t R²
 + (−3072U_t²−1536V_t W_t+3072W_t)R
 +2048U_t V_t−4096U_t+1024W_t².
With D_t(R)=128+27R³, N_t(R)=72W_t R−96U_t, an actual face has h_t=N_t(R_t)/D_t(R_t)>0, the positive discriminant scale h_t=δ_t^(2/3), and R_t a physical root. Set s_t=sqrt(h_t)>0. The actual common total-coefficient parameter q_t=h_t R_t, and at each anchor k of the face,
 v_kt=h_t X_k, μ_kt²=h_t³(X_k³/2−1)/27,
 E_kt=4h_t² X_k²/3−R_t h_t² X_k+W_t h_t−3R_t² h_t²/8,
 12 k_kt μ_kt=E_kt,
where v is centered variance, μ centered skew product and k signed mean offset.

The normalized skew m_k=μ_kt/s_t³ is independent of the incident face t: the #1639 actual strict co-oriented centered profile columns are positive multiples, and their normalization and all-positive signed-discriminant orientation are fixed. Thus m_k²=M_k:=(X_k³/2−1)/27. If shapes are all nonminimal, all m_k nonzero. In that case every actual signed mean is given exactly by
 k_kt= E_kt/(12 s_t³ m_k).
At the chosen anchor A the three incident faces' centered normalized profiles also share the SAME ordered triple u_0,u_1,u_2 by actual positive proportionality (not three independent root permutations). Its sum is zero, centered squared norm X_0, product m_0. It is therefore the ordered root triple of
             Z³−(X_0/2) Z−m_0=0.
Adjoin u_0 as a root of this monic cubic, u_1 as a root of the remaining monic quadratic u_1²+u_0 u_1+u_0²−X_0/2=0, and define u_2=−u_0−u_1. Every actual face t at anchor A then has its literal ordered component masses
             x_{t,r}=(1+k_{0t})/2+s_t u_r, r=0,1,2.
These are the exact actual masses, not free row variables. Choosing both signs of each m_k, every ordered cubic root triple, and all (possibly nonphysical) complex quartic roots and square roots s_t gives a finite formal branch cover of all actual coherent nonminimal quartet profiles. In the coming specialization it will have precisely 16·6·8³=49,152 branches.

## 2. Polynomial relative mass invariant on these formal coordinates

For any face t=(0,i,j), define y_r=x_(r+1)x_(r+2), b_r=(1−x_(r+1))(1−x_(r+2)), with cyclic indices. The desired signed Fourier mode norm differences are Δα=(k_jt−k_it)/2 and Δβ=(k_jt+k_it)/2 by the actual cyclic coefficient transport. Work with complex pairs (adjoin a formal i with i²=−1 and conjugation i↦−i, ordinary variables fixed). Put
 J=(y_2−y_0−y_1)+i sqrt(3) Δα,
 K=(b_2−b_0−b_1)+i sqrt(3) Δβ.
Define the three polynomial scaled adjacent-product values
 T_{t,0}=4 y_0 b_0,
 T_{t,1}=J K,
 T_{t,2}=(-2y_0−J)(-2b_0−K).
In actual full-support triangle reconstruction this is exactly 4 L0 N0 times the raw adjacent-product array L_r N_r, where L0=sqrt(y0)>0,N0=sqrt(b0)>0. Indeed the real part of 2L0 L1 is y2−y0−y1 by closure and the modulus identities, and its imaginary part is sqrt(3)Δα by actual signed norm-difference formula; likewise complement. Negative-frequency orientation, degenerate triangles and any cube-character phase correction are therefore accounted for in this polynomial form. The scaling is positive common to the three entries, so does not alter vanishing of the prior phase cube invariant.

For t_C=(0,1,2), t_D=(0,1,3), t_E=(0,2,3), put
 R_r^raw=conj(T_{t_C,r}) T_{t_D,r},
 w_r=(2 x_{t_E,r}−1)−(2 x_{t_C,r}−1)(2 x_{t_D,r}−1),
 Q=Σ_r w_r R_r^raw,
 I=Im(conj(R_0^raw R_1^raw R_2^raw) Q³).
Every actual quaternionic quartet MUST give I=0 by the actual relative mass phase gate #1884 (separately formalized native cube invariant); no claim of sufficiency is made. In the algebraic branch cover this is a polynomial expression in the formal mass and offset coordinates with the single coefficient sqrt(3). In particular the phase determinant obstruction is well-defined also on nonphysical formal branches and no divisions by raw product or triangle area are needed. Allowing all algebraic branches rather than enforcing real physical conditions only enlarges the cover, which is desirable for proving a nonzero norm.

## 3. Finite free algebra and the actual polynomial obstruction

For precision use the integral base S0=Z[sqrt(3),1/6][X_0,X_1,X_2,X_3]. This is an integral domain. We will localize only at explicitly specified nonzero polynomials (nonzeroness also follows from the exact specialization in Section4). Start by inverting all M_k and the leading coefficients L_t of P_t. Since L_t is then a unit, use the monic quartic f_t=P_t/L_t. In the rank-four free algebra S0[these inverses][R]/(f_t), consider multiplication by D_t(R) and N_t(R). Their four-by-four determinants lie in the localized base. Clear their denominators (powers of previously inverted elements) to obtain numerator polynomials d_t and n_t, and invert those too. The specialization in Section4 has all four distinct roots and D_t,N_t nonzero at each root, so these determinants and the specified numerator polynomials are indeed nonzero. The adjugate identity gives invertibility of each multiplication operator after localization, hence these elements are units (apply its inverse operator to 1 to obtain their algebraic inverses). Let S be the resulting localization of S0. This finite-free determinant formulation is equivalently localization by the corresponding resultants, but needs no choice of non-monic resultant convention.

Over S form an algebra A by adjoining successively the four m_k through the monic quadratics m_k²=M_k, the common u_0,u_1 through their monic cubic and quadratic from Section1, and for each of the three faces its monic quartic root R_t and a monic square root s_t²=h_t=N_t/D_t. The elements D_t,N_t remain units after adjoining further variables. Thus h_t is a unit, s_t a unit (s_t inverse is s_t/h_t), and m_k a unit (m_k inverse is m_k/M_k). All the means and masses in Sections1–2 belong to A, with no undefined rational expressions. Adjoining a root of a monic polynomial of degree d gives a free module of rank d over the preceding ring, by monic division; this holds even if some preceding algebra is not an integral domain. Consequently A is a finite free S-module of rank 49,152. The formal complex extension is free with basis 1,i; taking its imaginary coefficient shows I∈A.

Define the multiplication norm N(I)=det(M_I), determinant of the 49152-dimensional S-linear multiplication-by-I operator on A. This is a well-defined element of S. We prove it is nonzero by the exact split specialization below. Hence writing it as a fraction after clearing the localized denominators gives a numerator F(X_0,...,X_3) that is a NONZERO polynomial over the real number field Q(sqrt(3)).

For an actual all-independent quartet, if any specified localization denominator vanishes at its shapes, the shape point is already in the algebraic zero set of that nonzero denominator polynomial. Otherwise all nonminimal actual shapes admit evaluation of S into R and, by Section1, of A into R using the actual positive s_t, common normalized ordered profile and actual signed m_k (including its coherent signs). Section2 gives I mapping to zero. Multiplication-by-I in the real specialized finite algebra cannot be invertible: an inverse of I would map to a real inverse of zero, impossible. Therefore its real multiplication determinant is zero. Determinants commute with specialization, so F vanishes at those shapes. Multiplying F by all the nonzero localization numerator polynomials and M_k (after clearing rational numeric factors if desired) gives ONE nonzero polynomial G over Q(sqrt(3)) vanishing on all such actual nonminimal shape quadruples, including points where a denominator vanishes. If one actual anchor is minimal, that M_k is zero, so the same G also vanishes there. This covers every actual all-independent quaternionic quartet by #1873 without making any assertion about dependent triples or unrestricted complex quartet geometry.

As a nonzero real polynomial in four independent coordinates, G's zero set is proper, has empty interior, and has four-dimensional Lebesgue measure zero (elementary induction on the number of variables using finite roots of a nonzero univariate polynomial and Fubini; the coefficient-degenerate fibers lie in a lower-dimensional polynomial zero set). This is the claimed generic shape no-go. It is a statement in the ambient intrinsic shape variables, not a probability model on the unknown physical quartet manifold; no claim of complete absence is inferred.

## 4. Exact certificate that the multiplication norm is not zero

Use the prime p=433, specialize sqrt(3) to 51 (51²=3 mod433), and specialize the four shapes to
                     (190,212,193,293) ∈ F_433^4.
These are a finite-field specialization for proving a polynomial nonzero, NOT claimed physical real shapes. The four M_k have nonzero square roots
                      (161,196,121,189) in F_433,
and for m_0=161 the common normalized cubic has the three distinct roots (59,64,310); for m_0=-161 the roots are their negatives. The three face quartics at this specialization have the following distinct root sets in F_433:
  t=(0,1,2): (111,158,199,394);
  t=(0,1,3): (113,354,378,400);
  t=(0,2,3): (142,205,281,404).
All three leading coefficients are nonzero, and D_t,N_t are nonzero at EVERY listed root. The verifier checks these modular equalities, all distinctness, all denominator units, and the prime and square-root conditions exactly.

Pass to the quadratic extension E=F_433[ρ]/(ρ²−5); 5 is a quadratic nonresidue (Euler criterion verified by exact modular powers), so this is a field. Every nonzero h_t obtained in the base field has two distinct square roots in E: either a base square root or ρ times a base square root of h_t/5. Hence the entire specialized finite free algebra after scalar extension to E splits as the direct product of E over ALL 49,152 formal branches (successive Chinese remainder decomposition of the monic polynomials, all with distinct roots at each preceding branch). The enumeration includes every sign of each normalized skew, all six cyclic-or-reversed orders of the common normalized root triple, all four roots of each face quartic and both signs of its square root. There is no filtering by physical signs, reality, support or Gram feasibility. In each factor evaluate precisely Sections1–2 with formal complex pairs whose conjugation negates only their second component, not the finite-field extension generator ρ.

The standalone verifier checks the actual imaginary coefficient I is nonzero at EVERY one of these 49,152 distinct factors and multiplies all evaluations. The product (multiplication norm after scalar extension) is exactly (198,0) ∈ E, i.e. 198∈F_433, nonzero. The computation uses pure integer modular arithmetic with pair rules for E and the separate formal complex pair, no numerical approximations and no unproved algebraic model. Intermediate sums, products and inverses are always modulo p; every inverse denominator is asserted nonzero. Because determinant commutes with scalar extension and all the localization denominators have been verified units, this proves the original multiplication norm was not the zero element of S. Were its numerator the zero polynomial in the integral base, every such specialization would give zero, contrary to 198.

This yields the advertised proper algebraic obstruction without printing the extremely high-degree determinant numerator. The finite explicit base, monic extensions, localized denominators and multiplication expression uniquely specify it; the nonzero specialization is a short exact proof. A smaller polynomial or sharper degree bound is not claimed. Neither does the theorem assert that its zero set is sufficient for an actual quartet. All actual relative unit phases, cyclic unbiasedness and physical complex orientation constraints remain further restrictions.

## 5. Replay scope

The exact standalone companion Python verifier uses only standard-library itertools/math and integer arithmetic. It verifies the stated finite field, root splittings, unit denominators, all 49,152 formal branches, zero count 0 and the scalar norm value 198. The proof of the finite-free algebra, specialization and actual phase obstruction is written mathematics; the verifier supplies the explicit nonzero arithmetic certificate. This is not an empirical sampling argument or an external theorem about nonexistence of quaternionic quartets.
