# No rank-two four-fold unbiased quartet with a scalar order-four Hadamard pair

**Theorem.** A four-setting, four-outcome algebraic 4-UM of rank two cannot contain a pair equivalent to the coordinate measurement and a scalar complex Hadamard matrix tensored with I₂. This is a *pair-defined* obstruction: the other two measurements are arbitrary, with no Hadamard–Clifford ansatz, scalar commutation assumption, or predetermined canonical third measurement. By the all-order spectral/algebraic equivalence it also holds for spectral 4-UMs. The theorem does not exclude a quartet with entirely operator-valued non-scalar pairs, nor rank greater than two.

Repository-first dependencies: the previous scalar Diţă-doubling rigidity theorem (order-four scalar complex Hadamards in 3-UMs must be Walsh-equivalent), and the earlier algebraic/spectral equivalence theorem. The original Designolle–Farkas [arXiv:2609.20728v1](https://arxiv.org/html/2609.20728v1), Eq.14 and Appendix C Eq.47, constructs a canonical Walsh 3-UM and a four-setting tuple whose subtriples are 3-UMs, not a 4-UM. The previously studied obstruction to extension of a specified canonical Walsh 3-UM is distinct; here the third measurement is not fixed to that construction. No unrestricted public open-problem KPI is counted.

## 1. Every fixed third-outcome isometry yields an imaginary quaternion frame

By heredity of fourth-order unbiasedness and the scalar order-four pair rigidity theorem, the scalar pair must be real Walsh-equivalent. Write its coordinate P and Q range isometries as

    Q_b: (h_ab I₂/2)_a,

where the Walsh matrix has all-one row 0 and columns giving sign triples

    (h_1b,h_2b,h_3b)∈{(+,+,+),(−,+,−),(+,−,−),(−,−,+)}.

Fix any outcome R_c and any outcome T_d of the remaining measurements. Their isometries have blocks E_a/2, F_a/2, each block unitary by pair MUM with P. Independently right-gauge each isometry so E_0=F_0=I₂.

The literal coordinate triple relation for P,Q,R is

    Re Σ_{a'} h_ab h_a'b E_a'E_a* = I₂.

For a'≠a, multiplying by h_ab h_a'b and averaging over b isolates Re(E_a'E_a*)=0 by Walsh orthogonality, since the constant right side averages to zero. The identical relation holds for F. Thus E_1,E_2,E_3 are skew-adjoint unitaries and pairwise anticommute; so are F_1,F_2,F_3. Each E_i is traceless: a skew-adjoint 2×2 unitary with nonzero trace is ±iI₂ and cannot anticommute with an invertible other matrix. Writing them as unit imaginary quaternions identifies E_i=e_i, F_i=f_i with orthonormal bases (e₁,e₂,e₃) and (f₁,f₂,f₃) of the real three-dimensional imaginary quaternion space. This uses the usual quaternion copy of SU(2) in complex 2×2 matrices. Let O∈O(3) be determined by f_i=O e_i. The e_i basis need not be right-handed; all cross products below are the actual orientation of quaternion multiplication, so no orientation choice on this basis is assumed.

## 2. Triple and fourth-order equations for any fixed c,d

Use the quaternion convention xy=−x·y+x×y for imaginary x,y. The normalized overlaps between R_c,T_d and between Q_b,R_c/T_d are

    U=(1/2)Σ_a E_a*F_a=(1+tr O−w)/2,
    w=Σ_i e_i×Oe_i,
    C=(1+s)/2, D=(1+Os)/2,
    s=Σ_i h_ib e_i.

Here U,C,D are unit quaternions by pairwise MUM. The anchor P₀ triple identity for P,R,T is Re U=1/2, hence tr O=0 and U=(1−w)/2. The anchor Q_b triple relation for Q,R,T is Re(C U D*)=1/2. Expanding with quaternion multiplication gives

    1+s·Os+(s−Os+s×Os)·w=4.                          (1)

For the literal fourth-order equation anchored at P₀, the three pairs of reverse-ordered cycles among Q_b,R_c,T_d have real parts Re(CU), Re(DU*), Re(C*D), after factoring the common overlap scale. Their sum must be 3/4: each of the six cycle products carries the factor 1/16 and the anchor identity is 6/64 I₂. Thus

    Re(CU)+Re(DU*)+Re(C*D)=3/4.

Substituting the expressions above and collecting scalar parts gives

    s·Os+(s−Os)·w=0.                                   (2)

Both equations hold for each of the four Walsh sign vectors s of norm squared 3. They use actual compression identities at fixed c,d, not a trace-only substitute: the real part of a quaternion is the scalar Hermitian part in its 2×2 representation.

## 3. The only permissible relative frames

First suppose det O=+1. Since tr O=0, O is a rotation of angle θ with cos θ=−1/2 about some unit axis k. Rodrigues' formula yields

    w=2 sin θ k,
    (s−Os)·w=0,
    s·Os=−3/2+(3/2)(s·k)².

The first formula follows by summing e_i×Oe_i over an arbitrary orthonormal basis, using Rodrigues' formula and Σ_i e_i(e_i·k)=k. Equation (2) forces (s·k)²=1 for all four Walsh sign vectors. Writing k_i=e_i·k, each square is 1+2Σ_{i<j} h_ib h_jb k_i k_j. The four sign patterns form the character table of the Klein group; their three distinct products are linearly independent contrasts. Hence k_1 k_2=k_1 k_3=k_2 k_3=0. As k is unit, its axis is one coordinate e_i, and O is one of the six rotations of signed angle ±2π/3 about the three axes.

Now suppose det O=−1. Write O=−A where A is a rotation with tr A=0, angle θ with cos θ=−1/2 and unit axis k. Put x=s·k. Rodrigues' formula gives

    w=−2 sin θ k,
    s·Os=3/2−3x²/2,
    (s−Os)·w=−4 sin θ x,
    (s×Os)·w=9/2−3x²/2.

Equation (1) becomes 3−3x²−4 sin θ x=0; equation (2) becomes 3/2−3x²/2−4 sin θ x=0. Subtracting twice the latter from the former forces 4 sin θ x=0. Since sin θ≠0, x=0, which contradicts the latter equation. Thus no orientation-reversing O is possible, even for one Walsh column.

Therefore for any fixed outcome R_c, every outcome T_d must have its relative frame O_d in the same finite six-element list of coordinate-axis rotations. No relation between the E frames for different R outcomes was needed.

## 4. Orthogonality of two T outcomes is impossible

If d≠d', PVM orthogonality of T_d,T_d' gives

    Σ_a (F_a^d)* F_a^(d')=0.

The real quaternion part yields 1+tr(O_dᵀ O_d')=0. Both rotations have determinant +1, so their relative rotation must have trace −1, equivalently angle π.

Represent the six rotations by unit quaternion spin lifts

    q_i^± = 1/2 ± (√3/2)e_i.

For two different axes their ordinary real four-coordinate dot product is 1/4. For the two opposite signed rotations on one axis it is −1/2. For identical rotations it is 1. None is zero. The scalar part of the relative lift (q_i^±)* q_j^± equals this dot product, and a rotation has angle π precisely when that scalar part vanishes. Equivalently the relative rotation trace is 4(dot)²−1, never −1 here. Thus any two distinct outcomes T_d,T_d' violate orthogonality, a contradiction. The complete fourth measurement cannot exist.

The earlier scalar order-four Hadamard rigidity excludes non-Walsh scalar pairs, so the theorem covers the entire scalar pair sector at order four, rank two.

## Evidence

The analytic argument handles every 2×2 operator frame, including both orientations, no grid hypothesis. The exact companion replay checks the literal contrast extraction, quaternion Rodrigues scalar identities symbolically and every pair of the six remaining spin lifts. It uses rational arithmetic and symbolic polynomial reduction rather than floating-point phase estimates. No claim of kernel formalization or unrestricted rank/architecture closure.

Independent mathematics and exact replay verified quaternion signs, normalization, proper/improper orientation cases and all 36 spin pair exclusions. No claim beyond rank-two scalar-pair architecture.
