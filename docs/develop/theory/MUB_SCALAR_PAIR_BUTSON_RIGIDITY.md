# Scalar-pair rigidity of algebraic threefold unbiased measurements: a Butson constraint, all odd outcome numbers, and a prime-predecessor even obstruction

## 1. Statement and scope

Consider three actual algebraic 3-fold unbiased measurements (3-UMs) in the sense of Designolle–Farkas, arXiv:2609.20728v1, Eq. (9), on a nonzero finite-dimensional complex Hilbert space. Assume $n\geq5$ outcomes and common positive rank $r$. This paper uses “scalar pair” to mean that **one common pair** is a single scalar complex Hadamard pair amplified by $I_r$: after simultaneous coordinate and frame gauges its two transition bases are the coordinate frame and the block matrix $\overline H\otimes I_r/\sqrt n$, with $|h_{ab}|=1, HH^*=nI_n$. Here $H=(h_{ab})$ is the entrywise conjugate of the scalar overlap matrix, an immaterial convention. A direct sum of different scalar Hadamard pairs, including channel-dependent row permutations across summands, need not be a scalar pair in this sense.

**Theorem A (all $n\geq5$).** If a scalar pair is part of an actual 3-UM, its dephased Hadamard matrix must be Butson $BH(n,2n)$; moreover every row product and every column product is $\pm1$, and $\det(H/\sqrt n)=\pm1$. For every $a,b$, the explicit cyclotomic matrix
$$
M_{ab}=h_{ab}^{2}H\operatorname{diag}_{c}(\overline h_{ac}^{2})H^T
                   \operatorname{diag}_{s}(\overline h_{sb}^{2})
$$
has characteristic polynomial
$$
\det(tI-M_{ab})=(t-n)^{n-2q_{ab}}
     \left(t^2-2(2-n)t+n^2\right)^{q_{ab}},
\qquad 0\le q_{ab}\le\lfloor(n-2)/2\rfloor,
$$
where $q_{ab}$ is an integer. In particular $\operatorname{Tr}M_{ab}=n^2-4(n-1)q_{ab}$.

**Theorem B (all odd outcome numbers).** For every odd $n\geq5$, no scalar pair at any finite positive rank can be part of a 3-UM.

**Theorem C (prime-predecessor even outcome numbers).** If $n\geq6$, $n\equiv2\pmod4$ and $n-1$ is prime, no scalar pair at any finite positive rank can be part of a 3-UM. This includes $n=6,14,18,30,38,\ldots$ and has a direct finite-field proof.

**Independent six-outcome audit.** For $n=6$, the same conclusion also follows by exhaustive finite cyclotomic enumeration reduced by Theorem A, not by optimizing over the rank or assuming a scalar Hadamard classification. We retain the independent proof in §7.

These results concern the higher-order algebraic/spectral 3-UM identities, **not** ordinary pairwise MUB triples in $\mathbb C^6$ or arbitrary matrix-valued overlap matrices. In particular our previously delivered actual six-outcome rank-six threefold witness has a channel-dependent pair and is not a counterexample. Neither general non-scalar 3-UM nonexistence at odd outcome numbers nor arbitrary 4-UM nonexistence is asserted here.

### Prior work and evidence boundary

The primary [Designolle–Farkas](https://arxiv.org/html/2609.20728v1), Theorem 3, gives equivalence of algebraic and spectral triples; Theorem 7 constructs actual triples from real Hadamard matrices and Clifford generators. Their Theorem 5 already excludes the whole $n=3$ case. The protected paper-level [threefold determinant-rank rigidity](https://github.com/the-omega-institute/trureturing-source-theories/pull/2157), Theorem A, and its native ThreefoldDeterminantCore (protected dev source-theory blob `614032e21af2af68a294fba884c63c5ad3be46d1`) supply balanced triangle phases for every actual $n\geq5$ triple. The prior scalar Fourier/stabilizer [#2040](https://github.com/the-omega-institute/trureturing-source-theories/pull/2040) excludes scalar abelian Fourier pairs for groups with an element of order at least three; we do not count those cases again. The present method applies to general scalar Hadamard matrices, without assuming a bicharacter or Fourier class, including all odd outcome numbers and the entire scalar order-six Hadamard landscape. The protected [#2153](https://github.com/the-omega-institute/trureturing-source-theories/pull/2153) handles scalar order-four and Walsh–Clifford fourfold extensions, not the present general threefold question. Ordinary complex Hadamard, Butson, and ordinary MUB classification literature is distinct. Earlier order-six Butson enumeration in ordinary MUB searches (e.g. Bengtsson et al., [*Mubs and Hadamards of Order Six*](https://arxiv.org/html/quant-ph/0610161v3), §5, arXiv:quant-ph/0610161) is credited as prior finite-root search methodology; its ordinary MUB condition is different. Searches for “three-fold unbiased measurements Butson scalar Hadamard rank amplified”, “higher-order unbiased scalar Hadamard Butson”, and “three-fold unbiased scalar pair six outcomes Hadamard nonexistence” returned no matching antiunitary trace/determinant theorem. The protected source, primary trureturing and trureturing-books PR searches for Butson and threefold returned no overlap. This is a bounded priority screen, not a certification of global-first status. No new public-open-problem KPI is asserted; the full non-scalar existence questions remain open.

## 2. Actual orthonormal unitary bases in one matrix space

Use the scalar pair gauges from §1. Scalar row/column phases can always be absorbed by the corresponding outcome frame gauges (row gauges are scalar on the coordinate fibres); assume first row and column of $H$ are all ones. Coordinate changes and within-fibre frame changes preserve every physical projection relation. Fix any outcome of the third setting, and write its frame as the column of blocks $Y_a/\sqrt n$. Its normalized overlaps with coordinate outcomes are the unitary matrices $Y_a\in U(r)$. Its normalized overlaps with the scalar setting are the unitary matrices
$$
Z_b=\sum_a h_{ab}Y_a/\sqrt n.
$$
These matrices are unitary by the actual pairwise MUM relations. The normalized triangle through these three outcomes is $\overline h_{ab} Z_bY_a^*$. It has Hermitian part $uI$, where $u=1/\sqrt n$, and by protected #2157 its eigenphases $e^{\pm i\theta}$, $\cos\theta=u$, are balanced. In particular, using normalized trace $\tau=\operatorname{Tr}/r$, the Hilbert–Schmidt inner product $\langle X,Y\rangle=\tau(X^*Y)$ obeys
$$
\langle Y_a,Z_b\rangle=u h_{ab}.
$$
Since $Y_s=\sum_b u\overline h_{sb}Z_b$, we get $\langle Y_a,Y_s\rangle=n^{-1}\sum_b h_{ab}\overline h_{sb}=\delta_{as}$. Thus the $Y_a$ and the $Z_b$ are **two orthonormal bases of the same complex $n$-dimensional subspace $V\subset M_r(\mathbb C)$** and every individual basis vector is an actual unitary matrix. No independence of an arbitrary list of normalized overlaps is assumed; this conclusion is obtained from the balanced trace of the actual scalar triangles and the scalar unitary transform.

For a unitary $w$ define the conjugate-linear map $T_w:X\mapsto wX^*w$. It is an isometric involution for the Hilbert–Schmidt norm, hence antiunitary. For any pair $y=Y_a,z=Z_b$, put $h=h_{ab},z'=\overline h z$; then $\langle y,z'\rangle=u$ and
$$
y^*z'+z'^*y=2uI,\qquad T_y z'=2u y-z'.
$$
Consequently $T_{Y_a}Z_b=2u\overline h_{ab}Y_a-\overline h_{ab}^{2}Z_b$. Likewise, applying the triangle to $y'=h_{ab}Y_a$ and $Z_b$ gives $T_{Z_b}Y_a=2u h_{ab}Z_b-h_{ab}^{2}Y_a$. So every $T_{Y_a}$ and $T_{Z_b}$ preserves $V$; the latter is onto because these maps are involutions.

Let $R_w=2|w\rangle\langle w|-I_V$ be the linear orthogonal reflection fixing the line spanned by a normalized $w\in V$. Define antiunitary conjugations $J_a,J^b$ on $V$ by their actions on the respective orthonormal bases:
$$
J_a(Z_c)=\overline h_{ac}^{2}Z_c,\quad J^b(Y_s)=h_{sb}^{2}Y_s,
qquad T_{Y_a}=R_{Y_a}J_a,\quad T_{Z_b}=R_{Z_b}J^b.
$$
These identities follow from the preceding explicit images and the reflection formula; the phase-diagonal conjugations are antiunitary involutions. For $z'=\overline h_{ab}Z_b$, write $J'=\overline h_{ab}^{2}J^b$. Then $T_{z'}=R_{z'}J'$ and $R_{z'}=R_{Z_b}$.

## 3. Exact spectral multiplicity balance on the restricted matrix space

Fix $a,b$ and retain (y,z',J') above. On $V$ consider the linear unitary $P=T_yT_{z'}$. The isometric coordinate change $X=yX'$ identifies $V$ with the subspace $V'=y^*V\subset M_r(\mathbb C)$, and direct composition gives
$$
y^*P(yX')=W X' W,\qquad W=z'^*y.
$$
The two-sided multiplication by **the same** $W$ is intentional: $T_yT_{z'}X=y z'^* X z'^* y$. The actual $W$ has Hermitian part $uI$, and $W=uI+i v A$ where $v=\sqrt{1-u^2}>0$, $A=A^*=A^{-1}$ and $\tau(A)=0$ by the balanced physical triangle. The space $V'$ is invariant under this two-sided multiplication and has orthonormal basis $Y'_s=y^*Y_s$ consisting of unitaries.

On all of $M_r(\mathbb C)$, the left and right multiplication involutions $L_A(X')=AX'$, $R_A(X')=X'A$ are commuting selfadjoint unitary linear maps for the normalized Hilbert–Schmidt product. The corresponding left/right multiplication by $W$ therefore has joint eigenvalues $e^{2i\theta}$ on the common $+,+$ sector, $e^{-2i\theta}$ on the common $-,-$ sector, and $1$ on the two mixed sectors. These three eigenvalues are distinct for $n\geq5$. The difference of the **linear orthogonal spectral projections** onto the first two sectors is exactly
$$
E_+-E_-=(L_A+R_A)/2.
$$
Because $V'$ is invariant under a unitary in finite dimension, its restriction is unitary and all three spectral projections preserve $V'$ (equivalently use polynomial interpolation in the three distinct eigenvalues). Hence the multiplicity difference on $V'$, and so on $V$, is
$$
\begin{aligned}
\operatorname{Tr}_{V'}(E_+-E_-)
 &=\tfrac12\sum_s\left[\tau((Y'_s)^*A Y'_s)+
                           \tau((Y'_s)^*Y'_s A)\right]\\
 &=\sum_s\tau(A)=0.
\end{aligned}
$$
The last equality uses actual unitary basis vectors and ordinary cyclic trace. This proves **balanced multiplicities on the restricted space**, not merely on the ambient matrix space. No conjugate-pair inference from a product of two antiunitaries alone is valid or used.

Both $J_a$ and $J'$ fix $y$ and $z'$ individually: this follows from their diagonal actions and the expansion of one basis in the other (in particular $J^b Z_b=Z_b$, $J^bY_a=h_{ab}^2Y_a$). They thus agree as conjugations on the complex two-space $D=\operatorname{span}_{\mathbb C}$y,z'$$, on which $y,z'$ are a real basis with real Gram matrix and angle $\theta$. They each preserve $D^\perp$ by antiunitarity. On $D$, the product $J_aJ'$ is the identity and $P=R_yR_{z'}$, the product of two ordinary reflections with angle $\theta$, with eigenvalues $e^{\pm2i\theta}$. For example use the orthonormal real basis $y,(z'-uy)/\sqrt{1-u^2}$; the two reflection matrices give determinant $1$ and trace $4u^2-2$. On $D^\perp$, both reflections are $-I$, so $P=J_aJ'$ there. This proves that $J_aJ'$ has the two nonreal eigenvalues with the same multiplicity $q=q_{ab}$, and $1$ with multiplicity $n-2q$, with $0\le q\le\lfloor(n-2)/2\rfloor$. In particular
$$
\det_V(J_aJ')=1,\qquad \operatorname{Tr}_V(J_aJ')=n-4q(n-1)/n.
$$
This derivation treats the whole $V$ and its orthogonal complement; it does not assume the third outcome is of rank one.

## 4. Butson and cyclotomic restrictions

In the $Y$-basis the change of basis to the $Z$-basis is $K=H/\sqrt n$. Let $K_0$ denote ordinary coordinate conjugation in the $Y$-basis; it is not the linear matrix $K$. Then
$$
J_a=K\operatorname{diag}_{c}(\overline h_{ac}^{2})K^T K_0,
\qquad J'=\overline h_{ab}^{2}
 \operatorname{diag}_{s}(h_{sb}^{2})K_0.
$$
The transpose in the first expression, rather than the adjoint, is the usual basis transformation of an anti-linear map. Thus the linear operator $nJ_aJ'$ in this basis is **exactly** the matrix $M_{ab}$ of Theorem A. Since $\cos(2\theta)=2/n-1$, its eigenvalues are $n$ and $ne^{\pm2i\theta}$; the latter two are roots of $t^2-2(2-n)t+n^2$. The determinant and trace statements in Theorem A follow.

For completeness, put $R_a=\prod_c h_{ac}^{2}, C_b=\prod_s h_{sb}^{2}$ and $D_0=(\det K)^2$. The determinant-one identity is
$$
1=h_{ab}^{2n} D_0\overline R_a\overline C_b.
$$
In the dephased gauge $R_0=C_0=1$ and $h_{0b}=h_{a0}=1$. Setting $a=b=0$ gives $D_0=1$; then $b=0$ gives $R_a=1$ and $a=0$ gives $C_b=1$. Substituting back gives $h_{ab}^{2n}=1$ for every entry. Since the original products and normalized determinant have square one, all are $\pm1$. This proves the necessary Butson condition without assuming any arithmetic property of the original scalar Hadamard matrix.

## 5. Individual diagonal cancellation and the all-odd obstruction

### 5.1. A stronger trace structure, with no arithmetic hypothesis

Continue the notation of §3 for every choice $a,b$. The pointwise version of its spectral-balance computation is stronger than the trace equality. For every basis unitary $Y'_s=y^*Y_s$, we have
$$
\langle Y'_s,(E_+-E_-)Y'_s\rangle
=\tfrac12\left[\tau((Y'_s)^* A Y'_s)+
\tau((Y'_s)^*Y'_s A)\right]=\tau(A)=0.
$$
Because the only three eigenvalues of $P$ are $1,e^{\pm2i\theta}$, the imaginary part of its diagonal expectation in each $Y_s$ is $\sin(2\theta)$ times this expression, so $\operatorname{Im}\langle Y_s,PY_s\rangle=0$.

Recall that $J=J_aJ'$ agrees with $P$ on $D^\perp$ and equals $I$ on $D=\operatorname{span}_{\mathbb C}(y,z')$. Both operators preserve these spaces. In the orthonormal real basis $e_1=y,e_2=(z'-uy)/v$ of the complex space $D$, the restriction of $P-I$ has real entries, being the product of the two real reflections minus the identity. If $s=a$, the projection of $Y_s$ on $D$ is $e_1$; if $s\ne a$, orthogonality of the original $Y$-basis gives $\langle e_1,Y_s\rangle=0$, so its projection onto $D$ is a complex scalar multiple of $e_2$. In both cases the diagonal expectation of $P-J$ is real (a real diagonal entry times a squared absolute value). On $D^\perp$ that difference vanishes. Thus **every diagonal entry of $J_aJ'$ in the whole $Y$-basis is real**, not only its trace.

Write $K^{[2]}=(h_{ab}^2)$ for the entrywise-square matrix (this is distinct from the normalized change-of-basis matrix $K=H/\sqrt n$). Define the scalar squared-row Gram values
$$
G_{sa}=\sum_c h_{sc}^{2}\overline h_{ac}^{\,2}.
$$
The literal matrix formula of Theorem A gives
$$
n\langle Y_s,J_aJ'Y_s\rangle
=h_{ab}^{2}\overline h_{sb}^{\,2}G_{sa}\in\mathbb R
\quad\text{for every }a,b,s.
$$
Setting $b=0$ in the dephased gauge shows $G_{sa}$ is real. Whenever $G_{sa}\ne0$, every unit phase $h_{ab}^{2}\overline h_{sb}^{\,2}$ must be real, hence a sign. This means every ratio $h_{ab}\overline h_{sb}$ is a fourth root of unity. For $a\ne s$, ordinary row orthogonality of the original $H$ says their ratios sum to zero. A sum of fourth roots can vanish only when the numbers of $+1$ and $-1$ agree and the numbers of $+i$ and $-i$ agree, so its length must be even.

For **any odd $n$**, it follows that distinct squared rows must be orthogonal: $G_{sa}=0$ for $s\ne a$, whereas $G_{aa}=n$. Thus $K^{[2]}$ itself is a complex Hadamard matrix. The displayed diagonal formula now gives $\operatorname{Tr}(J_aJ')=1$ for every $a,b$. The exact spectral trace of §3 then forces
$$
1=n-\frac{4(n-1)}n q_{ab},
\qquad q_{ab}=\frac n4.
$$
This contradicts integrality for odd $n$. This proves Theorem B for all odd $n\geq5$, including composite orders with multiple distinct prime divisors. The argument does not require the Butson condition or a prime-power reduction. The independent residue-field argument below is retained as a check on the arithmetic subfamily.

### 5.2. Independent arithmetic proof for odd prime powers

Suppose $n=p^m\ge5$ with $p$ odd prime. Let $\zeta$ be a primitive $(2n)$-th root of unity. By the Butson condition, every $h_{ab}$ lies in $\mathbb Z[\zeta]$ as a power of $\zeta$. There is a well-defined ring homomorphism
$$
\mathbb Z[\zeta]\longrightarrow\mathbb F_p,\qquad \zeta\longmapsto -1.
$$
Indeed the minimal polynomial is $\Phi_{2p^m}(x)=\Phi_{p^m}(-x)$, as $p^m$ is odd, and $\Phi_{p^m}(1)=p$ (use $1+x^{p^{m-1}}+\cdots+x^{(p-1)p^{m-1}}$). Evaluation at $-1$ annihilates this polynomial modulo $p$, and reduction of integer coefficients gives the stated homomorphism. In this reduction every $h_{ab}$ and $\overline h_{ab}$ have the same sign image, and all squared phases become $1$.

The literal formula of §4 now gives $M_{ab}\equiv HH^T\equiv HH^*=nI\equiv0\pmod p$; this means equality of images in $M_n(\mathbb F_p)$. Therefore its characteristic polynomial reduces to $t^n$. But the integer-coefficient characteristic polynomial of Theorem A reduces to
$$
t^{n-2q}(t^2-4t)^q=t^{n-q}(t-4)^q.
$$
Since $4\ne0$ in $\mathbb F_p$, equality with $t^n$ forces $q=0$ for **every** $a,b$. This comparison avoids any assumption about reduction of individual possibly nonintegral unitary eigenvalues; both sides are characteristic polynomials of an actual integral cyclotomic matrix.

Consequently the unitary $J_aJ'$ has spectrum only $1$, so it equals $I_V$ by the spectral theorem. In the dephased gauge $h_{a0}=h_{0b}=1$, use $b=0$ to obtain $J_a=J^0=K_0$ for all $a$, and $a=0,b=0$ also gives $J_0=K_0$. Comparing the actions of $J_a$ and $J_0$ on each $Z_c$, and using $h_{0c}=1$, forces $\overline h_{ac}^{2}=1$. Thus $H$ is a real sign Hadamard, impossible at odd $n>1$ because the inner product of two sign rows is a sum of an odd number of signs and cannot vanish. This independently verifies the odd-prime-power subset of Theorem B.

## 6. Even orders with prime predecessor: exact sign-group idempotence

Suppose $n\geq6$ and $n\equiv2\pmod4$. Group the squared rows of $H$ by the equivalence relation of differing pointwise by signs, as in §5.1. Different groups have squared-row Gram value zero, by the result that $G_{sa}\ne0$ implies sign equivalence. Conversely, for distinct rows in the same group, every original row-ratio is a fourth root and sums to zero. Hence the number of imaginary ratios is even. Their squares therefore give the integer
$$
G_{sa}=\#\{\text{real ratios}\}-\#\{\text{imaginary ratios}\}
=n-2\#\{\text{imaginary ratios}\}
\equiv2\pmod4.
$$
In particular this value is nonzero, and the same congruence holds for $G_{aa}=n$. Thus a group is exactly one of the complete nonzero Gram blocks; all its Gram entries are even and congruent to two modulo four.

Fix one group $I$ of size $g$. Choose any representative squared row $(\rho_b)_b$ in it and write the squared rows in that group as
$$
h_{ab}^{2}=S_{ab}\rho_b,\qquad
S_{ab}\in\{+1,-1\}\quad(a\in I).
$$
Since the first column of $H$ is dephased, every $S_{a0}=1$. Here $S$ is an actual integer $g\times n$ sign matrix and its Gram block is $G_I=SS^T$. By §5.1 the trace formula for $a\in I$ is
$$
T_{ab}:=n\operatorname{Tr}(J_aJ')
=\sum_{s\in I} S_{ab}S_{sb}(G_I)_{sa}
=S_{ab}(G_I S)_{ab}
=n^2-4(n-1)q_{ab}.
$$
Every summand on the left is two modulo four, regardless of the signs. The right side is zero modulo four, because $n$ is even. Therefore $2g\equiv0\pmod4$, so **each sign group has even positive size**. In fact size two is impossible: if $g=2$, the left sum has absolute value at most $2n$. Write $n=4m+2$. Among the allowed numbers $n^2-4(n-1)q$, the consecutive values at $q=m$ and $q=m+1$ are $3n-2$ and $-(n-2)$; the next lower is $-5n+6$. Since $n\ge6$, the only allowed value in $[-2n,2n]$ is the negative one $-(n-2)$. But for each row $a$ in its sign group,
$$
\sum_b T_{ab}=\sum_{s\in I}(G_I)_{sa}^{2}\geq n^2>0.
$$
This contradiction excludes size two. Without a prime-predecessor assumption we do not claim these conditions decide existence at all even orders.

Now assume $p=n-1$ is a prime (necessarily $p\equiv1\pmod4$ and $p\ge5$). The integer trace formula yields $T_{ab}\equiv n^2\equiv1\pmod p$, since $n-1=p$. Multiplying the equation $S_{ab}(G_I S)_{ab}\equiv1$ by the sign $S_{ab}$ gives the matrix identity
$$
G_I S\equiv S\pmod p,\qquad G_I^2\equiv G_I\pmod p
$$
where the second equation follows by multiplying on the right by $S^T$. Thus over $\mathbb F_p$ the symmetric Gram block $G_I$ is idempotent. Its ordinary matrix trace is $gn\equiv g\pmod p$. Every idempotent over a field is diagonalizable with eigenvalues zero and one (its minimal polynomial divides $t(t-1)$ with distinct roots), so its rank is congruent to $g$ modulo $p$.

If $I$ were a proper group, every group size is even, and $2\le g\le n-2=p-1$. Its rank must be $g$, since it lies in $[0,g]$ and is congruent to $g$ modulo $p$. A full-rank idempotent is the identity. Thus all its distinct off-diagonal Gram entries would be divisible by $p$. Each is even, has absolute value at most $n=p+1<2p$, and is two modulo four. No such integer is a multiple of the odd prime $p$: the only even multiple of $p$ of absolute value less than $2p$ is zero, excluded by the mod-four condition. This contradiction rules out every proper sign group.

There is therefore only one group, $g=n=p+1$. The same idempotent rank congruence gives rank either one or $p+1$. Full rank is impossible by the same off-diagonal argument, so the symmetric Gram matrix has rank one over $\mathbb F_p$. Because every diagonal entry has image $n\equiv1$, all its $2\times2$ principal minors give
$$
(G_I)_{sa}^2\equiv1\pmod p.
$$
A distinct off-diagonal integer Gram entry is even, has absolute value at most $p+1$, and is congruent to two modulo four. Its residue is $\pm1$ modulo $p$, so the only possible even values in that interval are $\pm(p-1)$ and $\pm(p+1)$. Since $p\equiv1\pmod4$, the first two are zero modulo four and are inadmissible. Hence every off-diagonal entry equals $\pm(p+1)=\pm n$. Equality in the sign-row inner-product bound means its two rows are identical or opposite. All first entries are $+1$, so the rows of $S$ are identical. The sole group contains the dephased all-one squared first row of $H$, so all squared rows of $H$ are all ones. Consequently $H$ is a real sign Hadamard matrix.

Finally a real sign Hadamard matrix of order $n=4m+2>2$ is impossible: dephase its first row to all plus signs, permute the columns so its balanced second row has $n/2$ plus signs then $n/2$ minus signs, and consider its third row. Orthogonality with both first and second rows forces the third row to have as many plus signs as minus signs in each half, requiring $n/2$ even, contrary to $n\equiv2\pmod4$. This proves Theorem C at all stated prime-predecessor orders, including $n=6$ without enumeration.

## 7. Six outcomes: independent exhaustive scalar Butson enumeration

For $n=6$, Theorem A gives $H\in BH(6,12)$ dephased and all row/column phase products of square one. Choose $\zeta=e^{2\pi i/12}$; write each entry as $\zeta^{e_{ab}}$, with $0\le e_{ab}<12$. Dephasing means first row/column exponents are all zero; the phase products yield row and column exponent sums $0\pmod6$. Orthogonality of two distinct rows is exactly $\sum_b\zeta^{e_{ab}-e_{sb}}=0$. All tests are performed in the exact ring $\mathbb Z[x]/(x^4-x^2+1)=\mathbb Z[\zeta]$; reduction of powers of $x$ to length-four integer coefficient tuples is exact because $x^4-x^2+1=\Phi_{12}(x)$ is the irreducible minimal polynomial.

The following deterministic enumeration is exhaustive and does not assume a classification, a numerical approximation, or a preferred Hadamard family.

1. List every row $e=(0,e_1,\ldots,e_5)\in\{0\}\times\{0,\ldots,11\}^5$ orthogonal to the all-zero exponent row and having exponent sum zero modulo six. Of all $12^5=248{,}832$ tested rows, exactly 610 satisfy both conditions.
2. Join two distinct candidate rows iff their exponent differences give zero sum in the cyclotomic ring. This tests all $\binom{610}{2}=185{,}745$ unordered row pairs, giving 3375 edges. A valid matrix needs five distinct rows forming a clique, together with the all-zero row. Orthogonality of the square matrix rows already implies its column orthogonality; the column-product condition is tested independently.
3. For any valid matrix, choose one of its five nonzero-index rows and move it to second position. A permutation of columns 1 through 5 (leaving column 0 fixed) sorts its five remaining exponents. This preserves dephasing, all phase products, pair orthogonality, and the necessary spectral tests, since these apply to any scalar pair after outcome relabelling. Therefore at least one representative of every admissible matrix is found by choosing a second row among the eight sorted candidate rows. For each such row enumerate every four-clique in its adjacency set by increasing candidate indices. The second-row index is not required to be smaller than the other indices, so no clique is lost. Duplicates across sorted second-row choices do not matter. This produces 62 enumerated cliques. Exactly 21 enumerated matrices satisfy the column exponent sums modulo six.

The cumulative counts for the eight sorted second-row patterns are:

| sorted row exponents | cliques so far | column-product passes so far |
|---|---:|---:|
| (0,0,0,6,6,6) | 18 | 6 |
| (0,0,3,6,6,9) | 24 | 10 |
| (0,0,4,4,8,8) | 50 | 16 |
| (0,1,2,6,7,8) | 51 | 16 |
| (0,1,5,6,7,11) | 52 | 16 |
| (0,2,4,6,8,10) | 55 | 17 |
| (0,3,3,6,9,9) | 61 | 21 |
| (0,4,5,6,10,11) | 62 | 21 |

Any such matrix must satisfy $\operatorname{Tr}M_{ab}\in\{36,16,-4\}$ by §3 and §4 with $q\in\{0,1,2\}$. The trace is the exact integer-ring sum
$$
\operatorname{Tr}M_{ab}
=\sum_{s,c=0}^{5}\zeta^{2e_{ab}+2e_{sc}-2e_{ac}-2e_{sb}}.
$$
Every enumerated survivor fails this necessary test: 17 give $12$ at $a=b=0$; 2 give $6$ at $a=b=0$; the remaining 2 give $12$ at $a=0,b=1$ (each first had an allowed trace at $a=b=0$). None of these failing trace values is allowed. The replay independently checks each row candidate, every candidate pair, each clique and all column products; it also repeats the clique enumeration via direct four-subsets without the recursive pruning, then calculates all 36 such cyclotomic traces on each of the 21 survivors. It recomputes 27,216 literal matrix entries for the traces to check their normalization and sign convention. No further spectral constraints or normalized determinant filter are needed. Consequently the entire necessary Butson class contains no scalar pair belonging to any actual 3-UM. This independently verifies the six-outcome case of Theorem C.

## 8. Sign, scaling, and scope controls

The primary #2157 balanced-trace theorem has hypotheses exactly met by the actual pair/triple relations for every $n\ge5$, and its theorem—not any claim of balance from an antiunitary product alone—is the only prior spectral input. The proof notably needs a true common scalar pair, because otherwise $Z_b=\sum_a h_{ab}Y_a/\sqrt n$ with a single scalar unitary transform is unavailable. The positive real-Hadamard case of Designolle–Farkas remains consistent: in a real dephased matrix all phase squares are $1$, and $J_aJ'=I_V$, so $M_{ab}=nI$. The replay includes those controls at several power-of-two real Hadamard orders.

No protected source has been weakened, no additional unverified analytic or geometric premise is imported, and no rank bound is imposed in the scalar-pair theorem. The finite replay provides an independent check on the order-six scalar conclusion; the general Butson, all-odd and prime-predecessor even theorems are written proofs. For even orders congruent to two modulo four with composite predecessor, the sign-group constraints are necessary only. The actual rank-six non-scalar six-outcome 3-UM, ordinary six-dimensional MUB classification, and non-scalar higher-order quantum existence remain explicitly separate.
