# Real-phase rigidity for Diţă-doubled scalar Hadamard pairs in 3-UMs

**Theorem.** Let K,L be arbitrary real Hadamard matrices of order m, with entries ±1 and KKᵀ=LLᵀ=mI. Let d₁,…,dₘ be complex unit phases, and put D=diag(d₁,…,dₘ). Define the scalar complex Hadamard matrix

    H = [[K, DL],
         [K,−DL]].

Suppose a pair of 2m-outcome projective measurements with equal outcome rank r>0 is equivalent to the coordinate basis and H/√(2m) tensor I_r. If this pair has any third 3-UM partner, all d_x/d_z are real, and H is therefore equivalent to a real Hadamard matrix. No scalar commutation assumption is made on the third measurement. This is a necessary pair-architecture condition, not a proof of existence at the real endpoint or a no-go for all genuinely operator-valued pairs.

The m=2 specialization covers **all scalar order-four complex Hadamard pairs** by the known one-parameter classification, with the usual row/column phase and permutation equivalence. See Tadej–Życzkowski, *A concise guide to complex Hadamard matrices*, [arXiv:quant-ph/0512154](https://arxiv.org/abs/quant-ph/0512154), §5.4 and Eq. (65). This is a different assertion from excluding a fourth extension of a specified canonical Walsh Clifford triple: here the obstruction concerns existence of any third partner for a nonreal scalar pair. The protected Dec31 source pin 4a291f0ebe78014532066b434dc7c54544b820d2 was searched for prior Diţă and scalar Fourier obstruction work. The result extends the separately proved scalar abelian Fourier pair obstruction; it does not follow from it for general non-Fourier deformation parameters. No separate public-open-problem KPI is claimed.

## Actual operator proof

Index rows by (x,s), x=1,…,m and s∈{+1,−1}. Index columns by (y,t), y=1,…,m, t∈{0,1}. Write

    h_(x,s),(y,0)=K_xy,
    h_(x,s),(y,1)=s d_x L_xy.

Let P,Q be the assumed pair, and fix a single outcome R_c of a putative third measurement. Its range isometry has blocks E_(x,s)/√(2m); each E_(x,s) is an r×r unitary by pairwise MUM with P. We do not assume them scalar or any relations between them except those derived here. Write Re T=(T+T*)/2 for the Hermitian part.

For fixed coordinate anchor a=(x,s) and Fourier outcome b=(y,t), literal algebraic triple unbiasedness, multiplied by (2m)², reads

    Σ_{a'} [h_ab overline(h_a'b) E_a' E_a*
            + overline(h_ab) h_a'b E_a E_a'*] = 2I.

The a'=a summand is 2I. Equivalently

    Re Σ_{a'} h_ab overline(h_a'b) E_a' E_a* = I.       (1)

For t=0, set S_z=E_(z,+)+E_(z,−). The left side of (1) is

    Σ_z K_xy K_zy Re(S_z E_(x,s)*).

Multiply by K_xy K_wy and average over y. By K_xy²=1 and row orthogonality, the left becomes Re(S_w E_(x,s)*), and the right δ_xw I. Hence for every x,s,w,

    Re(S_w E_(x,s)*) = δ_xw I.                         (2)

In particular when w=x, removal of the diagonal term I gives Re(E_(x,−s) E_(x,s)*)=0. Thus S_x and T_x=E_(x,+)−E_(x,−) are both √2 times unitary: their products with their own adjoints have the diagonal 2I and zero cross Hermitian sum (the same holds in the other order by invertibility in finite rank). Both are invertible.

For t=1, (1) becomes

    Σ_z s d_x overline(d_z) L_xy L_zy T_z E_(x,s)*

inside Re, because the second row sign is summed as a difference. Multiply by the real factor L_xy L_wy and average over y. Orthogonality gives

    Re(s d_x overline(d_w) T_w E_(x,s)*)=δ_xw I.       (3)

For distinct x,w, divide by s and sum (3) over both anchors s:

    Re(d_x overline(d_w) T_w S_x*)=0.                  (4)

Now use (2) at reversed anchor w with index x. It gives Re(S_x E_(w,+)*)=Re(S_x E_(w,−)*)=0. Subtract and take the adjoint to conclude

    Re(T_w S_x*)=0.                                    (5)

The operator V=T_w S_x* is invertible, and (5) says V*=-V. For ζ=d_x overline(d_w), equation (4) says

    0=Re(ζV)=(ζ−overline(ζ))V/2.

Invertibility forces ζ=overline(ζ), proving every ratio is ±1. Multiplying all second-block columns by a common phase makes every d_x real; this equivalence preserves the underlying measurement pair. All steps apply to arbitrary r. For m=1 the ratio claim is vacuous and a common phase removes the single parameter.

For scalar 4×4 Hadamard matrices, take m=2, K=L=[[1,1],[1,−1]], d=(1,t); after harmless permutations this is the credited full order-four family. Hence a scalar order-four pair in any 3-UM must be Walsh-equivalent. The known actual Walsh Clifford triple is a sharp nonempty example, not a new existence claim. This theorem neither classifies all third partners of Walsh nor settles arbitrary four-UM existence.

## Verification

The companion exact replay validates the actual coefficient isolation in both block families for independent real Hadamard pairs (including nonidentical row/column-sign and permutation copies, Sylvester orders and Paley order 12), with exact Gaussian rational phase panels. It also checks all phase and sign evaluations in the final skew-product argument. The all-order proof above is analytic; the replay is a finite check of its exact coefficient arithmetic and not a substitute for the analytic quantifier. No unrestricted k≥4 existence claim, no full native Lean formalization.

Independent audit confirmed the exact operator anchor equations, both real Hadamard isolation identities, invertible skew product, phase-ratio rigidity and order-four equivalence; untouched exact replay passed independently. No broader non-scalar or existence claim is made.
