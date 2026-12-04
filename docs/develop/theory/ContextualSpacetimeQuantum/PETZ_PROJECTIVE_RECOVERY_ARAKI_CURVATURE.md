# Projective recovery and Araki curvature on von Neumann algebras

This volume extends the projective experiments in [§63 of the cubic occupation study](WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md). It includes the recovery kernel, its Araki entropy Hessian, an exact sufficiency criterion, and a type III example with continuous modular spectrum. Codex CLI developed and independently reviewed the analytic arguments and the rational qutrit estimates. Lean formalization is tracked in [requests #1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256).

## 1. Projective experiments in standard form

Let $M$ be a $\sigma$-finite von Neumann algebra and $\phi$ a faithful normal state. Write $\xi$ for its unit vector in standard form, $J$ for modular conjugation, $\Delta$ for the modular operator, and $\sigma_t$ for the modular action. Use the inner product linear in the second variable. Let $(P_i)_{i=1}^m$ be a finite projective measurement with nonzero outcomes. Put $N=\operatorname{span}\{P_i\}$, $\pi_i=\phi(P_i)$, $D=\operatorname{diag}(\pi)$, and
$$
\psi_i(x)=\langle \xi,x JP_iJ\xi\rangle,\qquad
\omega_i=\psi_i/\pi_i,\qquad x_i=\Delta^{1/4}P_i\xi .
$$
Let $M_P$ denote measurement in the $P_i$ basis, with column output probabilities. Define
$$
G_{ij}=\langle x_i,x_j\rangle,\qquad
H_{ij}=\langle x_i,f((\log\Delta)/2)x_j\rangle,\qquad
f(t)=t/\sinh t,\quad f(0)=1.
$$

**定理 1.1 (Actual measured recovery and its contraction).** The $\omega_i$ are normal states and $\sum_i\pi_i\omega_i=\phi$. Their initial measurements have columns of $K=GD^{-1}$. Measuring after the averaged rotated Petz preparation gives the ordered product $T=HD^{-1}GD^{-1}$. The matrices are real symmetric and satisfy $0\prec H\preceq G\preceq D$. In the normalized basis, set $A=D^{-1/2}GD^{-1/2}$, $B=D^{-1/2}HD^{-1/2}$, and $\Pi_\pi=\sqrt\pi\sqrt\pi^T$. The centered norm of $T$ in $L^2(\pi^{-1})$ is $\|(B-\Pi_\pi)(A-\Pi_\pi)\|\le\|B-\Pi_\pi\|\|A-\Pi_\pi\|$. The common unit eigenspace of $A$ and $B$ consists of the vectors $D^{1/2}c$ with $\sum_i c_iP_i$ in the centralizer of $\phi$. On its orthogonal complement, if nonzero, the centered norm of $BA$ is strictly below the square of the norm of $A$.

*Proof.* Positivity, normality and normalization of the $\omega_i$ follow from $JP_iJ\in M'$ and $J\xi=\xi$. Tomita's formula gives $\Delta^{1/2}P_i\xi=JP_i\xi$, so $x_i$ is defined and
$$
\psi_j(P_i)=\langle P_i\xi,\Delta^{1/2}P_j\xi\rangle=G_{ij}.
$$
The canonical implementation of the inclusion $N\subset M$ is $V_N\sqrt{\pi_i}e_i=P_i\xi$. Its unrotated Petz map on observables is $J_NV_N^\ast J x J V_NJ_N$. Evaluating its $i$th coordinate gives $\omega_i(x)$ by the standard-form formula, where the conjugation on $N$ is coordinatewise complex conjugation. The modular flow on $N$ is trivial, so the rotated preparations are the $\omega_i$ composed with $\sigma_{-t}$ under the density $\pi_{\rm c}/(\cosh(2\pi_{\rm c}t)+1)$, where $\pi_{\rm c}$ is the circle constant. Their average acts on the $x_i$ with the multiplier $f((\log\Delta)/2)$, using the Fourier identity in §63. The integration is of bounded matrix coefficients on these vectors. For each $j$ the recovered state after the first measurement is the mixture of these preparations with weights $K_{ij}$. This gives $T$ in the stated order. [Faulkner–Hollands–Swingle–Wang v1, (24)–(26)](https://arxiv.org/abs/2006.08002v1)

The $P_i\xi$ are orthogonal nonzero vectors, so their images under the injective $\Delta^{1/4}$ are linearly independent. The multiplier $f$ is strictly positive, which gives $H\succ0$, while $f\le1$ gives $H\preceq G$. For self-adjoint $F=\sum_i c_iP_i$, $\|\Delta^{1/2}F\xi\|=\|F\xi\|$ and
$$
c^T G c=\langle F\xi,\Delta^{1/2}F\xi\rangle\le\|F\xi\|^2=c^TD c.
$$
The entries of $G,H$ are real and nonnegative because they are probabilities times the corresponding masses. Both symmetric matrices have row sums $\pi_i$ since $\sum_i x_i=\xi$, $\Delta\xi=\xi$, and $f(0)=1$. Thus $A$ and $B$ fix $\sqrt\pi$. Equality in $D-G$ on $c$ holds exactly when $\Delta^{1/2}F\xi=F\xi$. Equality in $G-H$ holds exactly when the spectral measure on $\Delta^{1/4}F\xi$ is supported at $1$. Both cases are equivalent to $\sigma_t(F)=F$ by spectral calculus and separation by $\xi$. The same conclusion for complex $c$ follows by taking real and imaginary parts.

Let $V$ be this common unit eigenspace. It reduces both matrices. On $V^\perp$, $0\prec B\preceq A\prec I$. If $B$ and $A$ had equal top eigenvalues there, a unit top eigenvector of $B$ would have zero quadratic form for $A-B$. The equality characterization would place it in $V$. Thus $\|B|_{V^\perp}\|<\|A|_{V^\perp}\|$. The operator norm inequality follows by taking the product on that subspace. When $N$ meets the centralizer only in scalars, $V$ is spanned by $\sqrt\pi$.

**定理 1.2 (Exact sufficiency).** For this faithful experiment, the following are equivalent: $P_i$ all lie in the centralizer, $G=H=D$, one of $K$, $HD^{-1}$ or $T$ is idempotent, and a normal preparation channel recovers each $\omega_j$ from its measured law. These conditions also characterize vanishing total Araki information loss.

*Proof.* The matrices $K,HD^{-1},T$ are invertible, so an idempotent is the identity. If $T=I$, the normalized product $BA$ preserves all norms. Since $A$ and $B$ are positive contractions, this forces both to be the identity. Theorem 1.1 gives the centralizer condition. Under this condition $\omega_i$ is supported on $P_i$ and $K=I$, giving an exact decoder.

Conversely, let a decoder prepare normal states $\tau_k$ and suppose it recovers the entire family. Their measured probabilities form a stochastic matrix $C$. Measuring the recovered states gives $CK=K$, so $C=I$. Thus each $\tau_k$ is supported on $P_k$. The common mixture of the recovered states is $\phi=\sum_k\pi_k\tau_k$ because $K\pi=\pi$. In particular $\phi(P_k x)=\phi(xP_k)$ for every $x\in M$, which is the centralizer condition. The equivalence with zero total Araki loss follows from §3 below, or from data processing in both directions for an exact decoder.

## 2. Araki Hessian of the kernel

**定理 2.1 (BKM Hessian on the projected tangents).** Take $F=\sum_i c_iP_i=F^\ast$ with $\phi(F)=0$ and $\psi_F(x)=\langle \xi,x JFJ\xi\rangle$. For real $z$ near zero the normal state $\phi_z=\phi+z\psi_F$ satisfies
$$
D_{\rm Araki}(\phi\Vert\phi_z)=\tfrac12 z^2 c^T H c+o(z^2).
$$
Thus the centered Gram of these normal state directions is $H-\pi\pi^T$.

*Proof.* The relative modular operator $\Delta_{\phi_z,\phi}$ has closed form $\Delta^{1/2}(I+zF)\Delta^{1/2}$. On the core $x\xi$ its form is $\phi_z(xx^\ast)$ by the definition of the relative Tomita operator and $x^\ast\xi=J\Delta^{1/2}x\xi$. The two form domains agree since $I+zF$ is bounded above and below by positive constants for $|z|\|F\|<1$.

For $t>0$, set $R_t=(\Delta+t)^{-1}$, $U_t=\Delta^{1/2}R_t^{1/2}$, and $L_t=U_t F U_t$. The perturbed resolvent is $R_t^{1/2}(I+zL_t)^{-1}R_t^{1/2}$. Since $\Delta\xi=\xi$, the Araki formula and the logarithm resolvent identity give
$$
D_{\rm Araki}(\phi\Vert\phi_z)
=-z\phi(F)+z^2\int_0^\infty
  \frac{\langle L_t\xi,(I+zL_t)^{-1}L_t\xi\rangle}{1+t}\,dt .
$$
Here $\|L_t\xi\|\le(1+t)^{-1/2}\|F\xi\|$ by contraction of $U_t$. For $|z|\|F\|\le1/2$ the remainder under the integral is bounded by $2\|F\xi\|^2/(1+t)^2$. This verifies the logarithm integral and permits its limit after division by $z^2$.

The second derivative integrates
$$
k(\lambda)=2\lambda\int_0^\infty\frac{dt}{(1+t)^2(\lambda+t)}
=\frac{2\lambda(\lambda-1-\log\lambda)}{(\lambda-1)^2},
\qquad k(1)=1,
$$
against the spectral measure of $F\xi$ for $\Delta$. The relation $JF\xi=\Delta^{1/2}F\xi$ gives $\int g(\lambda)\,d\mu=\int\lambda g(1/\lambda)\,d\mu$ for nonnegative $g$, since $J\Delta J=\Delta^{-1}$. Symmetrizing $k$ yields $\bigl(k(\lambda)+\lambda k(1/\lambda)\bigr)/2=\lambda\log\lambda/(\lambda-1)=\sqrt\lambda f((\log\lambda)/2)$. Its form is $c^T H c$. Since $H\mathbf 1=\pi$ and $\mathbf 1^T H\mathbf 1=1$, replacing an arbitrary direction $c$ by $c-(\pi^Tc)\mathbf 1$ gives the stated centered Gram.

## 3. Araki loss and bounded-loss decisions

**定理 3.1 (Measured relative entropy for the actual recovery columns).** Let
$$
\delta_j=D_{\rm Araki}(\omega_j\Vert\phi)-D(Ke_j\Vert\pi)
$$
and let $\widehat\omega_j$ be the common averaged rotated Petz recovery of $Ke_j$. Then
$$
\delta_j\ge D_{\rm meas}(\omega_j\Vert\widehat\omega_j)
          \ge D(Ke_j\Vert Te_j).
$$
For every prior $\nu$ and loss in $[0,1]$, the optimal risk after observing $M_P$ exceeds the optimal quantum risk by at most $\sqrt{\sum_j\nu_j\delta_j/2}$.

*Proof.* Hollands’ published Theorem 2, equations (121)–(122), gives the first inequality for a normal unital two-positive map between $sigma$-finite von Neumann algebras, with both the reference and its pullback faithful. Here the map is the inclusion of $N$, whose masses are all positive. Equation (115) specifies the common averaged rotated Petz map used in Theorem 1.1. Its measured entropy is given by the variational formula (96) and the measurement characterization (101). The entropies against $phi$ are finite since $pi_jomega_jlephi$. [Hollands, Publ. RIMS 59 (2023), Theorem 2](https://doi.org/10.4171/PRIMS/59-4-1)

Choosing $M_P$ in the measured relative entropy gives the second inequality. Choosing a binary support test for the normal functional $\omega_j-\widehat\omega_j$ and applying classical Pinsker gives $\delta_j\ge\|\omega_j-\widehat\omega_j\|_*^2/2$. Composing any quantum rule with the common decoder changes its conditional risk by at most $\|\omega_j-\widehat\omega_j\|_*/2$. The prior average is bounded by Cauchy–Schwarz. In particular zero total loss gives exact decoding, hence the centralizer condition of Theorem 1.2.

## 4. A type III experiment with a continuous modular frequency

**命题 4.1 (Intrinsic strict contraction in type III).** Every faithful normal state on a $\sigma$-finite type III algebra admits a binary projective experiment with strict centered contraction and a positive Araki information loss.

*Proof.* If all projections lay in the centralizer, spectral decomposition would put all operators in it and the faithful state would be tracial. Hence some projection $P$ lies outside. In the binary measurement $(P,1-P)$ the intersection of the span with the centralizer is precisely the scalars. Theorems 1.1–1.2 then give the claim.

**命题 4.2 (Nonproduct type III example).** In a Powers type III$_\lambda$ factor with $0<\lambda<1$, its faithful infinite product state $\psi$ has a diffuse diagonal subalgebra in the centralizer. Take $h$ there with uniform law on $[0,1]$. On $M_3\overline\otimes R_\lambda$, fix $\epsilon=10^{-8}$ and define
$$
\phi(X)=\frac{\psi\bigl(X_{11}+(4+\epsilon h)^{1/2}X_{22}(4+\epsilon h)^{1/2}+16X_{33}\bigr)}
                   {21+\epsilon/2}.
$$
The projectors of the qutrit in §63.3, placed in the eigenbasis of that example and tensored with $I$, give a measured recovery whose normalized factors fail to commute. The actual projected modular spectral measure has a nonzero continuous component.

*Proof.* The state is faithful and normal as a bounded invertible centralizer perturbation of the normalized matrix trace tensor $\psi$. It is nonproduct since the first block forces the second-factor marginal of a product representation to be $\psi$, while the second block would then force $\psi(h^2)=\psi(h)^2$. In $M_3\overline\otimes W^\ast(h)$ the modular action is fiberwise conjugation by imaginary powers of $k(x)=\operatorname{diag}(1,4+\epsilon x,16)$. This subalgebra is invariant, and the kernels in Theorem 1.1 are computed by integrating the square-root and logarithmic divided-difference weights for $k(x)$ with common normalization $21+\epsilon/2$.

At $\epsilon=0$, the $(1,2)$ entry of $GD^{-1}H-HD^{-1}G$ is greater than $112/3444525$ by the formula and logarithm bound in §63.3. Varying the middle weight by at most $\epsilon$ changes $\sqrt{ab}$ by at most $\epsilon$ for each involved pair. The logarithmic weight $ab\int_0^1 ((1-t)a+tb)^{-1}\,dt$ changes by at most $16\epsilon$, since its derivative in the middle coordinate is at most $b^2/\min(a,b)^2\le16$ and its coincident diagonal value equals that coordinate. The sum of absolute products of two rank-one projector entries is at most one by Hilbert–Schmidt Cauchy–Schwarz. Including the common normalizer thus changes each entry of $G$, $H$, and each $\pi_i$ by less than $\epsilon$. Since $\pi_i\ge1/22$, the commutator entry changes by at most $3(88+484)\epsilon=1716\epsilon$. It remains positive at the chosen $\epsilon$.

For at least one projector the $(2,1)$ entry in the $k(x)$ eigenbasis is nonzero. Its vector $P_i\xi$ therefore has a nonzero spectral contribution at the frequency $\log(4+\epsilon x)$ for $\log\Delta$. The contribution is the pushforward of a positive density times the uniform law by a strictly monotone function, so it is nonatomic.

## 追加锚（本行以下为增补区）

## 5. Exact sufficiency for arbitrary effects and support compression

**定理 5.1 (Modular Gram of a finite POVM).** Let $\phi$ be a normal state on a von Neumann algebra, with support $s$, and take a finite POVM $(P_i)$ in that algebra. Work on $M_s=sMs$ with its faithful reference $\phi|_{M_s}$ and effects $E_i=sP_i s$. Discard the zero-mass labels. Define $\pi_i$, $\omega_i$, $G$, $H$, $K$, $T$, $A$, and $B$ as in Theorem 1.1 with $E_i$ in place of $P_i$. Then the measured original and recovered columns are $K e_j$ and $T e_j$ with $T=HD^{-1}GD^{-1}$, and $0\preceq H\preceq G\preceq D$. These columns agree with using the original POVM on states supported in $s$. The bound of Theorem 3.1 applies to the actual measurement and conditional preparations.

*Proof.* A discarded effect is zero on the corner by faithfulness there. For all remaining effects $JE_iJ$ is positive in the commutant, and the same calculation as in Theorem 1.1 gives the normal posterior functional $\omega_i(x)=\langle\xi,xJE_iJ\xi\rangle/\pi_i$. Equivalently, on bounded tests its Petz pairing is the symmetric embedding pairing $\langle\Delta^{1/4}x^\ast\xi,\Delta^{1/4} E_i\xi\rangle/\pi_i$. Indeed the measurement adjoint sends the classical coordinate unit to $E_i$, and the symmetric embedding on the output is multiplication by its diagonal probabilities. This identifies the preparation before rotation. Averaging the reference modular rotations gives $H$ with the same Fourier multiplier. The output algebra is still finite commutative, and both the reference and its measurement pullback are faithful after discarding zero masses. Hollands’ published Theorem 2 applies to this normal unital completely positive measurement adjoint on the corner.

For real $c$, put $F=\sum c_iE_i$. The modular spectral argument gives $0\preceq H\preceq G$, even when the vectors defining the Gram are dependent. In place of the equality of $\|F\xi\|^2$ with $c^TDc$ use
$$
c^T(D-G)c
=\phi\left(\sum_i c_i^2 E_i-F^2\right)
+\tfrac12\|F\xi-\Delta^{1/2}F\xi\|^2\ge0 .
$$
The first term is nonnegative by Schwarz for the POVM adjoint. Both terms vanish precisely when the real outcome function with coefficients $c_i$ lies in its multiplicative domain and $F$ lies in the centralizer. The quadratic form of $G-H$ vanishes precisely when $F$ lies in the centralizer. For a real classical test $(h_i)$, the operator $\sum_i e^{h_i}E_i$ is bounded and invertible on the corner. Operator Jensen gives $\log(\sum_i e^{h_i}E_i)\succeq\sum_i h_iE_i$. Testing this operator in the variational measured entropy gives the classical relative entropy bound after taking the supremum over $(h_i)$. The bounded-loss decision conclusion follows by the binary support test and Pinsker as in Theorem 3.1.

The compression $x\mapsto sxs$ and the map $y\mapsto y+\chi(y)(1-s)$ for any normal state $\chi$ on the corner are normal unital completely positive maps in opposite directions. Their composition on the corner is the identity. Any state on the corner extends to the original algebra by compression. Data processing along the two maps proves that relative entropy of the extended states equals relative entropy on the corner. Their probability laws agree by the definition of the compressed effects.

Let $\alpha$ be the norm of $A$ restricted to $(\sqrt{\pi})^\perp$. If $\alpha>0$, the centered norm of $BA$ equals $\alpha^2$ exactly when the top centered eigenspace of $A$ contains a nonzero vector $D^{1/2}c$ with $\sum_i c_i E_i$ in the centralizer. Indeed equality in the product norm forces the centered norm of $B$ to be $\alpha$. A centered top eigenvector of $B$ then also maximizes the quadratic form of $A$ and lies in the kernel of $A-B$. The converse follows because such a vector is a common eigenvector of both factors with eigenvalue $\alpha$. When $\alpha=0$ the centered product is zero.

**定理 5.2 (Complete exact recovery classification).** For the finite experiment of Theorem 5.1, the following are equivalent.

- The total weighted Araki loss of the conditional preparations vanishes.
- One normal preparation channel recovers all the $\omega_i$ from their measured columns.
- The normalized Gram $A$ is a projection.
- There is a partition of the outcomes into classes $C$ such that their effects on the corner have the form $E_i=(\pi_i/\pi_C)Q_C$ for $i\in C$, where $\pi_C=\sum_{i\in C}\pi_i$ and the $Q_C$ are mutually orthogonal centralizer projections summing to $s$.

*Proof.* Zero loss gives exact recovery by Theorem 5.1 and the zero case of measured relative entropy. Any exact decoder preserves both the family and its reference mixture, so data processing both ways yields zero loss. If the loss vanishes, the measured relative-entropy bound gives $K=T$, or $BA=A$. Then $B$ acts as the identity on the range of $A$. From $0\preceq B\preceq A\preceq I$, $A$ also acts as the identity there, so it is a projection.

Conversely assume $A$ is a projection. Split the labels into the connected components of the undirected graph of positive entries of $G$. The reversible transition in each component has a simple unit eigenvalue by the Dirichlet quadratic form. With idempotence this makes its Gram block rank one. Therefore the vectors $\Delta^{1/4}E_i\xi/\pi_i$ agree within each class. Injectivity of $\Delta^{1/4}$ and separation by $\xi$ give $E_i/\pi_i=E_j/\pi_j$ within the class. Let $Q_C=\sum_{i\in C}E_i$. Write $\Omega_C=\sum_{i\in C}\pi_i\omega_i$. The measured probabilities give $\Omega_C(Q_C)=\pi_C$ and $\Omega_{C'}(Q_C)=0$ for $C'\ne C$. The support of $\Omega_C$ lies in the unit eigenspace of $Q_C$, and the other supports lie in its kernel. These supports span the corner because their sum of functionals is faithful. Thus $Q_C$ is the support projection of $\Omega_C$, and the $Q_C$ are mutually orthogonal. The mixture $\phi=\sum_C\Omega_C$ is block diagonal across them, making each $Q_C$ centralizer-fixed. This proves the stated representation. Conversely the displayed effects split a centralizer PVM into proportional subeffects. The posterior state is identical within a class and supported on its projection. Observing any label of the class allows the common posterior state to be prepared exactly.

**命题 5.3 (Equality in the faithful unsharp norm bound).** On $M_2$ with tracial reference take $E_0=\operatorname{diag}(3/4,1/4)$ and $E_1=I-E_0$. The actual normalized measured recovery has centered norm $1/16$, the square of the initial centered norm $1/4$. Both labels have positive information loss $h(5/8)-h(3/4)$, where $h$ is binary entropy. The same experiment occurs as the compression of an actual two-outcome projective measurement for a rank-two state on $M_4$.

*Proof.* The masses are $1/2$, the posterior density matrices are $E_i$, and the initial trace pairings give $K=A=\frac18\left(\begin{smallmatrix}5&3\\3&5\end{smallmatrix}\right)$. All modular rotations are trivial, so $B=A$ and $T=A^2$. This proves the norm equality. The conditional relative entropies to their uniform references are $\log2-h(3/4)$ and $\log2-h(5/8)$ before and after measurement respectively. Their strictly positive difference follows from the strict decrease of $h$ on $(1/2,1)$. For compression, stack the positive square roots of $E_0$ and $E_1$ as the isometry $V\colon\mathbb C^2\to\mathbb C^4$. If the two projections select the first and second coordinate pairs, then $V^\ast P_iV=E_i$. Use the rank-two density $VV^\ast/2$. Its corner is unitarily identified with the stated faithful unsharp experiment.

## 追加锚（本行以下为增补区）

## 6. Small Araki loss and distance from exact sufficiency

**命题 6.1 (Fixed-reference separation).** There exist one type III factor $M$ and one faithful normal state $\phi$ on it with binary PVMs $(P_n^+,P_n^-)$ of masses $1/2$ and strictly positive total Araki loss $\bar\delta_n\to0$. For either effect the distance to the entire centralizer in $x\mapsto\|x\xi_\phi\|$ is $1/2$. In particular every effect of any exactly sufficient finite POVM for this reference is at distance at least $1/2$ from $P_n^+$. Every centralizer-valued POVM also has identical laws on the two actual posterior states of the $n$th PVM. Thus it has equal-prior Bayes error $1/2$, whereas the $n$th PVM has error tending to zero and attains the optimal quantum error for those same states.

*Proof.* Let $B$ be the tracial infinite tensor product of the two by two matrix algebras, with normalized trace $\tau$, and let $(R_\lambda,\psi)$ be the Powers factor and its faithful state as in Proposition 4.2, for a fixed $0<\lambda<1$. Use the Pauli matrices $X=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ and $Z=\operatorname{diag}(1,-1)$, with a subscript for the tensor site. Let $t_n=2^{-n}$, $d=\prod_{n\ge1}(I+t_n Z_n)$, $M=B\overline\otimes R_\lambda$ and $\phi=\tau(d\,\cdot)\otimes\psi$. The tensor product of the finite factor $B$ and the type III factor is a type III factor. The product for $d$ converges in operator norm because $\sum_n t_n<\infty$, with positive scalar bounds $\prod_n(1-t_n) I\le d\le\prod_n(1+t_n)I$. Normalization follows from $\tau(Z_n)=0$ and independence at distinct sites. This gives one fixed faithful normal state. Splitting off site $n$ writes it as the qubit density $D_n=\operatorname{diag}(p_n,q_n)$, where $p_n=(1+t_n)/2$ and $q_n=1-p_n$, tensored with the same faithful state on the remaining factor for both hypotheses below.

Set $P_n^\pm=(I\pm X_n)/2$. The masses are $1/2$. The normalized posterior densities on site $n$ are
$$
\rho_n^\pm=2D_n^{1/2}P_n^\pm D_n^{1/2}=\begin{pmatrix}p_n&\pm\sqrt{p_nq_n}\\\pm\sqrt{p_nq_n}&q_n\end{pmatrix}.
$$
Both are rank one. Tensoring with the common state on the other factors leaves relative entropy unchanged by data processing in both directions along adjoining that state and restricting to site $n$. Write $h(x)=-x\log x-(1-x)\log(1-x)$ and $s_n=2\sqrt{p_nq_n}$. The initial laws have crossover probability $b_n=(1-s_n)/2$. Both input relative entropies equal $h(p_n)$ and both output relative entropies equal $\log2-h(b_n)$. Thus the total weighted loss is
$$
\begin{aligned}
\bar\delta_n&=h(b_n)+h(p_n)-\log2\\
&=\frac{t_n^2}{4}\left(\log\frac{4}{t_n^2}-1\right)+O\bigl(t_n^4\log(1/t_n)\bigr).
\end{aligned}
$$
The expansion uses $b_n=t_n^2/4+O(t_n^4)$, $h(b)=b\log(1/b)+b+O(b^2)$ and $h((1+t)/2)=\log2-t^2/2+O(t^4)$. To see strict positivity for every $n$, the modular computation below places either projector outside the centralizer, and Theorem 1.2 applies.

The matrix units $(e_{12})_n\xi_\phi$ and $(e_{21})_n\xi_\phi$ have opposite nonzero frequencies $\pm g_n$ for $\log\Delta_\phi$, where $g_n=\log(p_n/q_n)$. This follows from matrix conjugation by $D_n^{it}$ on site $n$ and the product modular flow. Consequently $X_n\xi_\phi$ is orthogonal to the fixed subspace of the modular unitaries. Every $C$ in the centralizer gives a fixed vector $C\xi_\phi$. Since $X_n^2=I$, orthogonality gives
$$
\|(P_n^\pm-C)\xi_\phi\|^2=\frac14+\|(I/2-C)\xi_\phi\|^2.
$$
The class of centralizer elements includes $I/2$, so the distance is attained. Theorem 5.2 puts every effect of every exactly sufficient finite POVM in the centralizer, including when the POVM has effects proportional to a shared projection. The same distance is attained by the binary exactly sufficient POVM $(I/2,I/2)$.

For a self-adjoint centralizer effect $C$, the difference of posterior expectations is $2\langle X_n\xi_\phi,\Delta_\phi^{1/2}C\xi_\phi\rangle=0$, using the same standard-form pairing as in Theorem 1.1. This applies outcome by outcome and shows the equal-prior error is $1/2$. On the full algebra the difference of the two states has norm $2s_n$: restriction to site $n$ gives this lower bound, and adjoining the common state is contractive and gives the matching upper bound. Since the qubit difference is $s_nX$, the original PVM is the Helstrom measurement, with error $(1-s_n)/2=b_n$.

Finally the centered eigenvalues of $A,B,BA$ on this family are $s_n$, $s_n f(g_n/2)$ and $s_n^2 f(g_n/2)$, respectively. The centered direction comes from $X_n$ and the two frequencies have the same value under the even multiplier $f$. As $g_n\to0$ the measured Gram and Araki curvature thus approach their exactly sufficient values while the effect and decision separations above persist. $\square$

## 追加锚（本行以下为增补区）
