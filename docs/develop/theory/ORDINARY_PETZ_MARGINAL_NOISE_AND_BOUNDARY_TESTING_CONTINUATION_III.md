# Ordinary Petz recovery under marginal-preserving noise and boundary testing, continuation III

This volume continues [Continuation II, through its §194 navigation](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_II.md#194-continuation-iii-collapse-stable-grouping-and-the-true-product-benchmark). Its mathematical baseline is §§192–193, read at Theory `dev` commit `48ffab4addfefa3f160ee6b6b9448a857b72efcd`. The [original volume](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md) and [Continuation I](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_I.md) retain their existing attributions. Continuation II has 4,672 lines at that pin; this linked volume continues the numbering without changing any predecessor bytes.

The source format is `generic-v1`. These are ordinary mathematical proofs, not Lean-kernel verification or frozen declarations. Once published, the text and claim numbers are stable; subsequent corrections and additions belong after the final append anchor. Formal coverage is determined by the main repository's verified declarations.

## 195. An affine collapsing family separates physical grouping from exact commutant budgets

The new results concern a common source conditional and equal source/reference label weights. Section 195 gives an explicit noncommuting affine family with simultaneous retained-reference and joint-reference spectral collapse. Sections 196–198 prove a general floorless finite-grouping theorem in a relative neighborhood of a sufficient reference. Section 199 adds a uniform energy-tail hypothesis to compare the true three-state product experiments, including their recomputed ordinary benchmarks. The positive results do not assume a spectral floor.

All spaces are finite dimensional. Logarithms are natural. The notation $\|\cdot\|_1$ means the full trace norm and $\|\cdot\|_2$ the Hilbert–Schmidt norm. Root fidelity is $F(\rho,\omega)=\|\sqrt\rho\sqrt\omega\|_1$; statistical trace distance in §199 is $\frac12\|\rho-\omega\|_1$. Inverses are on the stated support, extended by zero. When a common support $E$ is proper, $I_E=\Pi_E$ is the identity in all root-difference estimates.

**Definition 195.1 (Physical affine family).** Let $R=K=\mathbb C^2$, in retained-first order $(00,01,10,11)$. For the real Pauli flip $X$, set

$$
P=\frac{I+X/3}{2},\qquad Q=\operatorname{diag}(1-q,q),\qquad
\tau=\operatorname{diag}(3/5,2/5),\qquad
A=Q\otimes\tau,\qquad r=P\otimes\tau,
\qquad 0<q\le\frac14.
$$

Let $G$ be the adjacency matrix of the path $00\leftrightarrow01\leftrightarrow10\leftrightarrow11$, with all three edge weights one, and put $H=\sqrt A\,G\sqrt A$. Choose $0<\epsilon\le1/8$ and $n$ distinct $t_j\in[1/2,1]$. The actual states, including their label weights, are

$$
T_j=A+\epsilon t_jH,\qquad
\rho=\bigoplus_{j=1}^n\frac rn,\qquad
\sigma=\bigoplus_{j=1}^n\frac{T_j}{n}.
\tag{195.1}
$$

Every path edge changes the $K$ index, so $\operatorname{Tr}_K H=0$. Consequently every $T_j$ has retained state $Q$, and the actual retained source/reference are $P,Q$. In particular $[P,Q]\ne0$. Since $\|G\|\le2$,

$$
(1-2\epsilon)A\le T_j\le(1+2\epsilon)A.
\tag{195.2}
$$

The matrices $T_j$ are faithful densities. The least eigenvalue of $Q$ is $q$, while $\lambda_{\min}(T_j)$ is between $3q/10$ and $q/2$. The source conditional $r$ remains faithful with least eigenvalue $2/15$; the joint source blocks have the additional factor $1/n$. The bright path edge $00\leftrightarrow01$ has weight $(1-q)\sqrt6/5$, whence

$$
\|H\|_2^2\ge 2\frac{6(1-q)^2}{25}\ge\frac{27}{100}.
\tag{195.3}
$$

**Theorem 195.2 (Uniform entropy scale and bounded-cell commutant obstruction).** For (195.1), write $D_0=D(P\Vert Q)$ and let $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$ be the actual loss to $R$. Then

$$
\left(\frac{3\epsilon}{50}\right)^2\le\Delta\le\frac{16}{3}\epsilon^2.
\tag{195.4}
$$

For any common stochastic splitting of the labels into at most $m$ nonempty cells, let $w_b,S_b$ be its cell weight and conditional reference. Let $\mathcal A_b$ be the common commutant of its active $T_j$ and $E_b$ its trace-preserving conditional expectation. The optimal subtraction supplied by the normalized positive common-commutant reference tilts of Lemma 192.1 is

$$
\mathcal T=\sum_b w_bD(E_b(r)\Vert E_b(S_b)).
$$

It obeys

$$
D_0-\mathcal T\ge\left(1-\frac mn\right)D_0
-\frac mn\frac{16}{3}\epsilon^2,\qquad D_0\ge\frac1{18}.
\tag{195.5}
$$

For each fixed $C\ge0$, the comparison $D_0-\mathcal T\le C\Delta$ therefore requires

$$
\frac mn\ge\frac{D_0-C\Delta}{D_0+(16/3)\epsilon^2}
\ge1-96(C+1)\epsilon^2.
\tag{195.6}
$$

Thus this exact local-algebra certificate requires nearly singleton cells as $\epsilon\downarrow0$, uniformly in $q$, including arbitrary positive $q=q(\epsilon,n)\downarrow0$.

*Proof.* Tensor additivity gives $D(r\Vert A)=D_0$. Equal label weights give

$$
\Delta=\frac1n\sum_j f(\epsilon t_j),\qquad
f(x)=D(r\Vert A+xH)-D(r\Vert A).
$$

For $u\ge0$ put $R_u=(A+uI)^{-1}$, $F_u=R_u^{1/2}HR_u^{1/2}$ and $B_u=A(A+uI)^{-1}$. The logarithm integral and the exact identity

$$
(I+xF_u)^{-1}=I-xF_u+x^2F_u^2(I+xF_u)^{-1}
$$

give

$$
f(x)=x^2\int_0^\infty
\operatorname{Tr}\!\left[rR_u^{1/2}F_u^2(I+xF_u)^{-1}R_u^{1/2}\right]du.
\tag{195.7}
$$

The linear term is $-x\operatorname{Tr}(rR_uHR_u)$ at each $u$; it vanishes because $r,R_u$ preserve the $K$ index and $H$ flips it. Formula (195.7) is an exact resolvent formula, with no Taylor truncation. All integrals here converge for each $q>0$.

Since $A$ commutes with $R_u$,

$$
F_u=B_u^{1/2}GB_u^{1/2},\qquad 0\le B_u\le I,\qquad
\|F_u\|\le2,\qquad
F_u^2\le B_u^{1/2}G^2B_u^{1/2}\le4B_u.
$$

For $0\le x\le1/8$, the inverse in (195.7) lies between $(4/5)I$ and $(4/3)I$ and commutes with $F_u^2$. Congruence followed by tracing against $r\ge0$ is therefore valid. Spectral calculus gives

$$
\int_0^\infty R_u^{1/2}B_uR_u^{1/2}du=I,
\qquad \int_0^\infty\frac a{(a+u)^2}du=1\quad(a>0).
$$

The upper bound is $f(x)\le(16/3)x^2$. For the lower bound, $A\le I$ implies $R_u\ge(1+u)^{-1}I$, and

$$
R_u^{1/2}F_u^2R_u^{1/2}=R_uHR_uHR_u
=(R_u^{1/2}HR_u)^*(R_u^{1/2}HR_u).
$$

The least-singular-value inequality on the two sides of $H$ gives $\|R_u^{1/2}HR_u\|_2^2\ge(1+u)^{-3}\|H\|_2^2$. Using $r\ge(2/15)I$, (195.3), and $\int_0^\infty(1+u)^{-3}du=1/2$ yields

$$
f(x)\ge\frac45\frac2{15}\frac{27}{100}\frac12x^2
=\frac9{625}x^2.
$$

Since $1/4\le t_j^2\le1$, this proves (195.4).

For $j\ne k$, the matrices $T_j,T_k$ linearly generate $A,H$:

$$
H=\frac{T_j-T_k}{\epsilon(t_j-t_k)},\qquad
A=\frac{t_jT_k-t_kT_j}{t_j-t_k}.
$$

The four entries $3(1-q)/5,2(1-q)/5,3q/5,2q/5$ of $A$ are distinct in the stated range. A matrix commuting with $A$ is diagonal; commuting with $H$ forces its entries equal along the connected path. Thus every active set containing at least two labels has common commutant $\mathbb CI_4$, irrespective of the spacing of the distinct $t_j$.

Explicitly write a stochastic splitting as $k_{bj}\ge0$, $\sum_b k_{bj}=1$. Then

$$
w_b=\frac1n\sum_jk_{bj},\qquad
S_b=\frac{\sum_jk_{bj}T_j}{\sum_jk_{bj}},
$$

and its source conditional is exactly $r$. For a nonsingleton active set, $E_b(r)=E_b(S_b)=I_4/4$, and its subtraction is zero. In a singleton cell with label $j$, data processing bounds its subtraction per unit mass by $D(r\Vert T_j)\le D_0+U$, where $U=(16/3)\epsilon^2$. If $J_{\rm sing}$ denotes the original labels appearing in singleton cells, their total cell mass is

$$
\frac1n\sum_{j\in J_{\rm sing}}
\sum_{b:\operatorname{active}(b)=\{j\}}k_{bj}
\le\frac{|J_{\rm sing}|}{n}\le\frac mn.
$$

This includes splitting a single label among several singleton cells. Lemma 192.1 therefore gives $\mathcal T\le(m/n)(D_0+U)$. The class is normalized common-commutant tilts, rather than unrestricted reference changes or arbitrary decoders. Even allowing scalar redistribution of the total reference cell masses cannot increase the optimum: original source and reference cell masses coincide, and the scalar correction subtracts the nonnegative classical relative entropy from those masses.

The norm-one Pauli observable has $\operatorname{Tr}X(P-Q)=1/3$. Full-norm Pinsker gives $D_0\ge\frac12(1/3)^2=1/18$, proving (195.5). Rearrangement gives the first inequality of (195.6); its right side is at least $1-(C\Delta+U)/D_0\ge1-96(C+1)\epsilon^2$. In particular if $n\ge2m$, then $D_0-\mathcal T\ge1/36-(8/3)\epsilon^2>C\Delta$ whenever $\epsilon^2<1/[96(2C+1)]$. This proves the claimed obstruction. $\square$

**Theorem 195.3 (Uniform physical grouping despite the obstruction).** For every $a>0$, (195.1) has a deterministic physical environmental grouping with at most $\max(1,\lceil200/a\rceil)$ occupied labels and

$$
\|\rho-\mathcal D_\sigma M(\rho)\|_1\le a\sqrt\Delta,
\qquad 0\le\Delta_T\le\Delta,\qquad
\mathcal D_\sigma(Y_T)=Y.
\tag{195.8}
$$

Here $Y,Y_T$ are the original and recomputed ordinary Petz benchmarks for the actual retained pair. The decoder is the completed ordinary Petz decoder of $M$ against the original $\sigma$.

*Proof.* Partition $[1/2,1]$ into intervals of length at most $h\le1/2$. The environment Kraus operators are $I_K\otimes|b(j)\rangle\langle j|$; their adjoint products sum to the identity. They define a CPTP map on all environmental matrices. In an occupied cell of size $n_b$, set

$$
\bar t_b=\frac1{n_b}\sum_{j\in b}t_j,\qquad
S_b=A+\epsilon\bar t_bH,\qquad V_j=\sqrt{T_j}S_b^{-1/2}.
$$

The grouped blocks are $(n_b/n)r,(n_b/n)S_b$. Inserting these actual blocks in the ordinary Petz formula gives decoded block $n^{-1}V_jrV_j^*$. Its trace is $n^{-1}\operatorname{Tr}(V_jrV_j^*)$, which need not equal $1/n$ individually; the decoded traces over the cell sum to $n_b/n$. Equality of source/reference label weights is what cancels the cell masses.

Since $|t_j-\bar t_b|\le h$, $-2A\le H\le2A$, and $S_b\ge(3/4)A$,

$$
(1-z)S_b\le T_j\le(1+z)S_b,\qquad
z=\frac83\epsilon h\le\frac16.
$$

Lemma 193.3 with dimension four gives

$$
\|V_j-I\|\le\frac{2z\sqrt{1+z}}{1-z}\le3z,\qquad
\|V_j\|\le\sqrt{1+z}<2.
$$

The second assertion follows in the order $V_j^*V_j=S_b^{-1/2}T_jS_b^{-1/2}\le(1+z)I$. Expanding $V_jrV_j^*-r$ in its two factors and applying Schatten Hölder yields

$$
\|\rho-\mathcal D_\sigma M(\rho)\|_1
\le9z\le24\epsilon h\le400h\sqrt\Delta.
$$

Take $h=\min(1/2,a/400)$. There are at most $\max(1,\lceil200/a\rceil)$ intervals. Loss contraction and reverse transport of the recomputed benchmark are the supported physical identities (192.3)–(192.6); §198 also derives them in the present common-conditional setting. The estimates hold for every positive $q$ without interchanging a singular limit with an integral. This proves (195.8). The certificate obstruction in Theorem 195.2 consequently does not obstruct actual decoding. $\square$

## 196. A uniform finite-pole Gram argument

**Lemma 196.1 (Finite-pole integral inequality).** For each integer $d\ge1$ there is a finite constant $C_d$, depending only on $d$, with the following property. If $a>0$, $b_1,\ldots,b_l>0$, $l\le d$, and $z_j$ are arbitrary vectors in a Hilbert space, set $F(u)=\sum_jz_j/(b_j+u)$. Then

$$
\left\|\sum_j\frac{z_j}{\sqrt{b_j}(\sqrt a+\sqrt{b_j})}\right\|^2
\le C_d^2\int_0^\infty\frac{\|F(u)\|^2}{a+u}\,du.
\tag{196.1}
$$

There is no lower bound on $a,b_j$ and no separation condition on the poles; repeated poles are allowed. The empty case $l=0$ has $F=0$ and is immediate.

*Proof.* Scalar partial fractions, or the substitution $u=v^2$, give

$$
\int_0^\infty\frac{u^{-1/2}}{(a+u)(b+u)}du
=\frac\pi{\sqrt a\sqrt b(\sqrt a+\sqrt b)}.
$$

The equality at $a=b$ follows by continuity. Thus the vector whose norm occurs in (196.1) is

$$
\frac{\sqrt a}{\pi}\int_0^\infty
F(u)\frac{u^{-1/2}}{a+u}\,du.
\tag{196.2}
$$

On $u\ge a$, Cauchy–Schwarz bounds its norm by

$$
\frac{\sqrt a}{\pi}
\left(\int_a^\infty\frac{\|F(u)\|^2}{a+u}du\right)^{1/2}
\left(\int_a^\infty\frac{du}{u(a+u)}\right)^{1/2}
=\frac{\sqrt{\log2}}\pi
\left(\int_a^\infty\frac{\|F(u)\|^2}{a+u}du\right)^{1/2}.
\tag{196.3}
$$

For $0<u\le a$, put $t=\log u$ and $\phi(t)=\sqrt uF(u)$. The low part of (196.2) is bounded by $(\pi\sqrt a)^{-1}\int_{-\infty}^{\log a}\|\phi(t)\|dt$, while

$$
\int_0^a\frac{\|F(u)\|^2}{a+u}du
=\int_{-\infty}^{\log a}\frac{\|\phi(t)\|^2}{a+e^t}dt
\ge\frac1{2a}\int_{-\infty}^{\log a}\|\phi(t)\|^2dt.
\tag{196.4}
$$

It remains to prove a uniform $L^1/L^2$ bound for $\phi$. Write $D(u)=\prod_{j=1}^l(u+b_j)$ and $F(u)=p(u)/D(u)$ with a vector polynomial $p$ of degree at most $l-1$. Split $(0,a]$ at the distinct $b_j$ it contains. There are at most $d+1$ intervals. In each interval exactly $k$ factors have $b_j\le u$. If $c$ is the product of the remaining $b_j$ (empty product one),

$$
cu^k\le D(u)\le2^dcu^k.
$$

Consequently $\phi(t)=\theta(t)\psi(t)$, with $2^{-d}\le\theta(t)\le1$ and $\psi(t)=u^{1/2-k}p(u)/c$. Its exponents belong to the finite set of nonzero half-integers $m+1/2-k$ with $0\le m\le l-1$, $0\le k\le l\le d$. This gap from zero is essential.

Here is the complete uniform Gram estimate for those exponential sums. On an interval of length $L\le1$, Cauchy–Schwarz gives $\|\psi\|_{L^1}\le\|\psi\|_{L^2}$. For $L\ge1$, translate the interval to $[0,L]$ and use the basis

$$
f_\lambda(t)=e^{\lambda t}\quad(\lambda<0),\qquad
f_\lambda(t)=e^{\lambda(t-L)}\quad(\lambda>0).
$$

Absorb the translation and endpoint factors into the Hilbert coefficients $v_\lambda$. Each basis function has $L^1$ norm at most $1/|\lambda|$. For a fixed exponent set its scalar Gram matrix $G(L)=(\int_0^L f_\lambda f_\mu\,dt)_{\lambda,\mu}$ is positive definite for every $L>0$ by linear independence of the distinct exponentials. As $L\to\infty$, the negative/negative block tends to their Gram matrix on $[0,\infty)$; reflection $t\mapsto L-t$ gives the analogous positive/positive limit. Both limiting blocks are positive definite by the same independence.

The cross terms tend to zero directly. For exponents $-\alpha<0<\beta$ their integral is

$$
e^{-\beta L}\int_0^L e^{(\beta-\alpha)t}dt,
$$

which is $(e^{-\alpha L}-e^{-\beta L})/(\beta-\alpha)$ for $\alpha\ne\beta$ and $Le^{-\alpha L}$ otherwise. Hence the limiting Gram matrix is positive definite and block diagonal. Continuity on each compact interval $1\le L\le L_0$, together with that limit, proves $\inf_{L\ge1}\lambda_{\min}G(L)>0$. Only finitely many exponent sets occur, so their infimum $g_d$ is positive. The scalar Gram inequality tensors with the Hilbert-space identity:

$$
\|\psi\|_{L^2}^2\ge g_d\sum_\lambda\|v_\lambda\|^2,
\qquad
\|\psi\|_{L^1}\le
\sum_\lambda\frac{\|v_\lambda\|}{|\lambda|}
\le B_d\|\psi\|_{L^2}
$$

for some finite $B_d$. The possible interval extending to $t=-\infty$ has $k=0$ and only positive exponents. Exhaust it by finite intervals and pass to the limit in the norm integrals, so the same bound holds there.

Multiplication by $\theta\in[2^{-d},1]$ increases the $L^1/L^2$ ratio by at most $2^d$. Summing the at most $d+1$ intervals and using Cauchy–Schwarz gives

$$
\|\phi\|_{L^1(-\infty,\log a]}
\le2^dB_d\sqrt{d+1}\,\|\phi\|_{L^2(-\infty,\log a]}.
$$

Together with (196.4), this bounds the low part of (196.2) by a dimension-only constant times the square root of the low energy. Combine with (196.3), enlarging $C_d$ if necessary. This proves (196.1) for all Hilbert coefficients and all allowed poles. $\square$

## 197. A weighted Jensen bound for the actual ordinary-root decoder

**Lemma 197.1 (Weighted ordinary-root/logarithmic Jensen estimate).** Let $T,S$ be positive definite on a common support $E$, with $\dim E\le d$, and let $r$ be any density supported there, including singular $r$. With $H=T-S$ and $R_B(u)=(B+uI_E)^{-1}$ on $E$, define

$$
\begin{aligned}
J_r(T,S)
&=D(r\Vert T)-D(r\Vert S)
+\operatorname{Tr}\big(r\,D\log(S)[H]\big)\\
&=\int_0^\infty
\|R_T(u)^{1/2}H R_S(u)\sqrt r\|_2^2du.
\end{aligned}
\tag{197.1}
$$

The possibly unnormalized reference convention here is $D(r\Vert B)=\operatorname{Tr}r(\log r-\log B)$. Then

$$
\|(\sqrt T\,S^{-1/2}-I_E)\sqrt r\|_2^2
\le C_d^2J_r(T,S).
\tag{197.2}
$$

*Proof.* The second resolvent identity gives the exact ordered formula

$$
R_T-R_S+R_SHR_S=R_SHR_THR_S.
$$

Integrate its trace pairing with $r$ in the logarithm integral. The derivative term is $D\log(S)[H]=\int_0^\infty R_SHR_Sdu$. The right side traces to the squared Hilbert–Schmidt norm in (197.1), proving that identity and nonnegativity without assuming that $r$ commutes with the references.

Set $Z=\sqrt T-\sqrt S$. The Sylvester equation

$$
\sqrt T\,Z+Z\sqrt S=H
$$

holds exactly. Use row eigenvectors of $T$, with eigenvalues $a_i$, and column eigenvectors of $S$, with eigenvalues $b_j$. The mixed matrix element of $ZS^{-1/2}$ is

$$
\frac{H_{ij}}{\sqrt{b_j}(\sqrt{a_i}+\sqrt{b_j})}.
$$

For a fixed row $i$, after multiplying on the right by $\sqrt r$, take $z_j$ to be $H_{ij}$ times row $j$ of $\sqrt r$ in the $S$ basis. Its contribution to the integral in (197.1) is exactly

$$
\int_0^\infty\frac1{a_i+u}
\left\|\sum_j\frac{z_j}{b_j+u}\right\|^2du.
$$

Apply Lemma 196.1 row by row and sum over $i$. The left side is $\|ZS^{-1/2}\sqrt r\|_2^2$, which is (197.2). Singular references with the same support are handled by taking $E$ as the ambient space; no inverse of $r$ is used. $\square$

## 198. Collapse-stable finite partitions near a sufficient reference

**Theorem 198.1 (Actual grouping with no spectral floor).** Let $R,K$ be finite dimensional with $\dim(R\otimes K)\le d$. For finitely many positive weights $\beta_j$ summing to one, the actual source/reference on $RK$ and a classical environmental label are

$$
\rho=\bigoplus_j\beta_jr,\qquad
\sigma=\bigoplus_j\beta_jT_j.
\tag{198.1}
$$

Thus the source conditional is common and the label weights are equal under source and reference; the $\beta_j$ need not be equal to one another. Write $P=\operatorname{Tr}_K r$. Suppose a density $A$ supports $r$, every $T_j$ has the same retained state $Q=\operatorname{Tr}_K A$, and, for a fixed $0\le\gamma<1$,

$$
D(r\Vert A)=D(P\Vert Q),\qquad
(1-\gamma)A\le T_j\le(1+\gamma)A.
\tag{198.2}
$$

For every $a>0$ there is a deterministic grouping $M$ merging only the environmental labels, with cell count bounded solely by $d,\gamma,a$, such that

$$
\|\rho-\mathcal D_\sigma M(\rho)\|_1\le a\sqrt\Delta,
\qquad 0\le\Delta_T\le\Delta,\qquad
\mathcal D_\sigma(Y_T)=Y,
\tag{198.3}
$$

where $\Delta=\sum_j\beta_jD(r\Vert T_j)-D(P\Vert Q)$. The map leaves $RK$ untouched, hence preserves both actual retained margins; $Y_T$ is recomputed from the grouped reference and retained $P,Q$. The decoder is the actual completed ordinary Petz decoder against $\sigma$. No positive lower bound on any nonzero eigenvalue is assumed.

*Proof.* The orders in (198.2) force all references and all cell averages to have common support $E=\operatorname{supp}A$, with $r$ supported in $E$. All following operations take place on $E$ and all occurrences of the identity in differences mean $I_E$. Define $H_j=T_j-A$ and the Hilbert seminorm

$$
\mathcal E(H)=\int_0^\infty
\|R_A(u)^{1/2}H R_A(u)\sqrt r\|_2^2du.
\tag{198.4}
$$

The real vector space of supported Hermitian matrices has dimension at most $d^2$. Its quotient by the kernel of $\mathcal E^{1/2}$ is a finite dimensional normed space.

For each $j$, $A+xH_j$ is a density with retained $Q$ on an open interval about zero, by the relative bound. Data processing says $D(r\Vert A+xH_j)\ge D(P\Vert Q)$, with equality at zero. Differentiability on $E$ therefore makes the linear term vanish. Lemma 197.1 and $R_{T_j}\ge R_A/(1+\gamma)$ give

$$
\sum_j\beta_j\mathcal E(H_j)\le(1+\gamma)\Delta.
\tag{198.5}
$$

If $\Delta=0$, all nonnegative increments $D(r\Vert T_j)-D(P\Vert Q)$ vanish. Supported Petz equality gives the original benchmark $Y=\rho$. Joint convexity in the reference and data processing give equality also for any cell average, so $Y_T=M\rho$. Reverse benchmark transport, proved below, then gives exact source decoding. A one-cell grouping suffices. Hence suppose $\Delta>0$.

Choose a threshold $M_0>0$. Put all labels with $\mathcal E(H_j)>M_0^2\Delta$ in one tail cell if that set is nonempty. Its mass is at most $(1+\gamma)/M_0^2$. On the remaining labels cover $H_j/\sqrt\Delta$ in the energy quotient at radius $\xi>0$, and also cover

$$
G_j=A^{-1/2}H_jA^{-1/2},\qquad\|G_j\|\le\gamma,
$$

at radius $\zeta>0$ in operator norm. A radius-$R$ ball in a normed real space of dimension at most $d^2$ has a radius-$t$ cover with at most $(1+2R/t)^{d^2}$ centers: take a maximal $t$-separated set and compare disjoint radius-$t/2$ balls with the ball of radius $R+t/2$. Refine the two covers, assigning each point to one covering ball in each net.

For a regular nonempty cell set

$$
w_b=\sum_{j\in b}\beta_j,\qquad
S_b=\frac1{w_b}\sum_{j\in b}\beta_jT_j,
\qquad H_b=S_b-A,\qquad G_b=A^{-1/2}H_bA^{-1/2}.
$$

Convexity and the two net diameters give

$$
\mathcal E(H_j-H_b)^{1/2}\le2\xi\sqrt\Delta,
\qquad \|G_j-G_b\|\le2\zeta.
\tag{198.6}
$$

We next compare a cell Jensen remainder to base energy, retaining the matrix order. For $K_j=T_j-S_b$, put $F_K=R_A^{1/2}K_jR_A^{1/2}$ and $F_b=R_A^{1/2}H_bR_A^{1/2}$ at each $u$. Since $R_{S_b}=R_A^{1/2}(I_E+F_b)^{-1}R_A^{1/2}$,

$$
\begin{aligned}
R_A^{1/2}K_jR_{S_b}\sqrt r
&=F_K(I_E+F_b)^{-1}R_A^{1/2}\sqrt r\\
&=F_KR_A^{1/2}\sqrt r
-F_K(I_E+F_b)^{-1}F_bR_A^{1/2}\sqrt r.
\end{aligned}
$$

Here $\|F_K\|\le\|G_j-G_b\|$, $\|F_b\|\le\gamma$, and $R_{T_j}\le R_A/(1-\gamma)$. Integrated Hilbert–Schmidt Minkowski in (197.1) proves

$$
J_r(T_j,S_b)^{1/2}\le\frac1{\sqrt{1-\gamma}}
\left[\mathcal E(K_j)^{1/2}
+\frac{\|G_j-G_b\|}{1-\gamma}\mathcal E(H_b)^{1/2}\right].
\tag{198.7}
$$

Jensen in the energy seminorm gives $\sum_bw_b\mathcal E(H_b)\le\sum_j\beta_j\mathcal E(H_j)$. Weighted $L^2$ Minkowski over regular labels, using (198.5)–(198.7), yields

$$
\left(\sum_{\rm reg}\beta_jJ_r(T_j,S_{b(j)})\right)^{1/2}
\le a_0\sqrt\Delta,\qquad
a_0=\frac{2\xi+2\zeta\sqrt{1+\gamma}/(1-\gamma)}{\sqrt{1-\gamma}}.
\tag{198.8}
$$

On all cells the linear terms in (197.1) average to zero. Therefore

$$
\sum_j\beta_jJ_r(T_j,S_{b(j)})
=D(\rho\Vert\sigma)-D(M\rho\Vert M\sigma)
=\Delta-\Delta_T\le\Delta.
\tag{198.9}
$$

The last inequality is data processing from the grouped state to $R$; the first data processing inequality also gives $\Delta_T\le\Delta$.

For the physical channel use environmental Kraus operators $I_K\otimes|b(j)\rangle\langle j|$. Its ordinary reference decoder has supported branch operators $\sqrt{\beta_j/w_b}\,V_j$ from $b$ to $j$, with $V_j=\sqrt{T_j}S_b^{-1/2}$. It sends source block $w_br$ to blocks $\beta_jV_jrV_j^*$. Explicitly, if $s_T=\operatorname{supp}(M\sigma)$, one such completion is

$$
\mathcal D_\sigma(Z)=\sqrt\sigma\,M^*\!\left((M\sigma)^{-1/2}Z(M\sigma)^{-1/2}\right)\sqrt\sigma
++\operatorname{Tr}((I-s_T)Z)\sigma.
$$

The first term is completely positive with trace $\operatorname{Tr}(s_TZ)$; the reset is completely positive with the complementary trace. Thus the completion is CPTP on the whole output space. Its reset vanishes on the actual supported source, reference and benchmark. Crucially,

$$
\sum_{j\in b}\beta_jV_j^*V_j=w_bI_E,
\qquad
\sum_{j\in b}\beta_j\|V_j\sqrt r\|_2^2=w_b.
\tag{198.10}
$$

For any union of whole cells of mass $w$, expand $V_jrV_j^*-r$ into two products. Hölder bounds each trace norm by

$$
\|(V_j-I_E)\sqrt r\|_2\big(\|V_j\sqrt r\|_2+1\big).
$$

The weighted sum of squares of the second factor is at most $4w$ by (198.10) and Cauchy–Schwarz. Lemma 197.1 therefore gives

$$
\sum_j\beta_j\|V_jrV_j^*-r\|_1
\le2C_d\sqrt w
\left(\sum_j\beta_jJ_r(T_j,S_{b(j)})\right)^{1/2}
\tag{198.11}
$$

on that union. Apply this separately to the tail cell, using its mass bound and (198.9), and to the regular cells using (198.8). The full error is at most

$$
2C_d\left(\frac{\sqrt{1+\gamma}}{M_0}+a_0\right)\sqrt\Delta.
$$

Choose $M_0$ large and positive $\xi,\zeta$ small so that each term contributes at most $a\sqrt\Delta/2$. The cell count is bounded by

$$
1+\left\lceil(1+2M_0/\xi)^{d^2}\right\rceil
\left\lceil(1+2\gamma/\zeta)^{d^2}\right\rceil.
\tag{198.12}
$$

For completeness, all benchmark statements use the actual retained pair. Let $L=(Q^{-1/2}PQ^{-1/2})\otimes I_K$. Positivity implies $\operatorname{supp}P\subset\operatorname{supp}Q$ and $E\subset\operatorname{supp}Q\otimes K$. The benchmarks have actual blocks

$$
Y_j=\beta_j\sqrt{T_j}L\sqrt{T_j},\qquad
(Y_T)_b=w_b\sqrt{S_b}L\sqrt{S_b}.
\tag{198.13}
$$

They are normalized because every conditional reference has retained state $Q$. Multiplying a grouped benchmark block by the supported decoder branches cancels $S_b^{-1/2}\sqrt{S_b}=\Pi_E$ on the reference roots, giving $\mathcal D_\sigma(Y_T)=Y$. The same calculation gives $\mathcal D_\sigma(M\sigma)=\sigma$. It does not assert $M(Y)=Y_T$. Neither $E$ being a tensor product nor $L$ preserving $E$ is required: the reference roots compress $L$ to $\Pi_EL\Pi_E$ automatically. This proves all of (198.3). $\square$

The affine family satisfies (198.2) with $A=Q\otimes\tau$, $r=P\otimes\tau$ and $\gamma=1/4$. Theorem 195.2 consequently separates exact bounded-cell commutant budgets even within this sufficient relative neighborhood. For differing source conditionals, the decoder's common baseline no longer reduces to $r$; Theorem 198.1 makes no assertion for that enlarged class.

## 199. Tensorization with the truly recomputed benchmark

**Theorem 199.1 (Uniform true-experiment comparison under an energy-tail condition).** Consider a class satisfying Theorem 198.1 with common bounds $d,\gamma$. In addition assume a common nonnegative function $w(M)\to0$ as $M\to\infty$ such that, whenever $\Delta>0$,

$$
\sum_{j:\mathcal E(H_j)>M^2\Delta}\beta_j\mathcal E(H_j)
\le w(M)\Delta.
\tag{199.1}
$$

For every $b>0$, a deterministic grouping with cell count depending only on $d,\gamma,b,w$ simultaneously satisfies

$$
2\big(1-F(\rho,\mathcal D_\sigma(M\rho))\big)\le b^2\Delta,
\qquad
2\big(1-F(MY,Y_T)\big)\le b^2\Delta.
\tag{199.2}
$$

The forward map is exact on $\rho,\sigma$, and the reverse decoder is exact on $M\sigma,Y_T$. For every integer $N\ge1$, the same maps, applied independently in each copy, compare the actual experiments

$$
(\rho^{\otimes N},\sigma^{\otimes N},Y^{\otimes N})
\quad\hbox{and}\quad
((M\rho)^{\otimes N},(M\sigma)^{\otimes N},Y_T^{\otimes N})
\tag{199.3}
$$

with forward and reverse maximal trace distance at most $b\sqrt{N\Delta}$. The single-copy grouping is independent of $N$. For each prescribed finite window $N\Delta\le L_0$, the bound is at most $b\sqrt{L_0}$, so it can be made arbitrarily small uniformly on that window.

*Proof.* Use the partition of §198 with threshold $M$ and regular radii $\xi,\zeta$. All calculations remain on $E$. Besides $V_j=\sqrt{T_j}S_b^{-1/2}$, put $V_b=\sqrt{S_b}A^{-1/2}$, $J_j=J_r(T_j,S_b)$ and $L_b=J_r(S_b,A)$. Resolvent comparison and energy Jensen give, for every union $B$ of whole cells,

$$
\sum_{b\in B}w_bL_b
\le\frac1{1-\gamma}\sum_{j\in B}\beta_j\mathcal E(H_j).
\tag{199.4}
$$

In particular this is at most $(1+\gamma)\Delta/(1-\gamma)$ over all cells. Over the tail cell it is at most $w(M)\Delta/(1-\gamma)$.

The exact variance identity in the Hilbert seminorm gives

$$
\sum_{j\in b}\beta_j\mathcal E(H_j-H_b)
=\sum_{j\in b}\beta_j\mathcal E(H_j)-w_b\mathcal E(H_b).
$$

On the tail, $\|G_j-G_b\|\le2\gamma$. Apply (198.7) and weighted $L^2$ Minkowski, using also $w_b\mathcal E(H_b)\le\sum_{j\in b}\beta_j\mathcal E(H_j)$. With $a_0$ as in (198.8) and

$$
h_0=\frac{1+2\gamma/(1-\gamma)}{\sqrt{1-\gamma}},
\qquad J=\sum_j\beta_jJ_j,
$$

we obtain

$$
J\le\big(a_0^2+h_0^2w(M)\big)\Delta.
\tag{199.5}
$$

For arbitrary amplitudes $B,C$ of trace-one states, $\|B\|_2=\|C\|_2=1$ and the trace-norm characterization of root fidelity implies

$$
F(BB^*,CC^*)\ge\operatorname{Re}\operatorname{Tr}(B^*C),\qquad
2(1-F(BB^*,CC^*))\le\|B-C\|_2^2.
\tag{199.6}
$$

For the source take amplitudes $\bigoplus_j\sqrt{\beta_j}\sqrt r$ and $\bigoplus_j\sqrt{\beta_j}V_j\sqrt r$. Both have squared norm one by (198.10), although individual decoded blocks need not have trace $\beta_j$. Lemma 197.1 gives

$$
2(1-F(\rho,\mathcal D_\sigma(M\rho)))\le C_d^2J.
\tag{199.7}
$$

We next treat the true benchmark, including its normalization. Supported equality in (198.2) gives $r=\sqrt A L\sqrt A$ for the $L$ in §198. Hence (198.13) becomes

$$
(Y_T)_b=w_bV_brV_b^*,\qquad
Y_j=\beta_jV_jV_brV_b^*V_j^*.
\tag{199.8}
$$

These formulas hold even if $L$ does not preserve $E$, because all reference roots have support $E$. Define the actual CPTP label lift $\mathcal S$ by Kraus operators $\sqrt{\beta_j/w_b}I_{RK}\otimes|j\rangle\langle b|$ for $j\in b$. Their adjoint products sum to the identity. It spreads cell $b$ with fractions $\beta_j/w_b$ and satisfies $M\mathcal S(Y_T)=Y_T$. The lifted benchmark $\widehat Y=\mathcal S(Y_T)$ has blocks $\beta_jV_brV_b^*$, so amplitudes of $\widehat Y,Y$ are respectively

$$
B_Y=\bigoplus_j\sqrt{\beta_j}V_b\sqrt r,\qquad
C_Y=\bigoplus_j\sqrt{\beta_j}V_jV_b\sqrt r.
$$

Both squared norms are one by (198.13), or directly by trace preservation and common retained $Q$. Set

$$
D_Y=\sum_j\beta_j\|(V_j-I_E)V_b\sqrt r\|_2^2.
$$

Formula (199.6) and fidelity monotonicity under the actual $M$ give the correctly directed comparison

$$
2(1-F(Y,\widehat Y))\le D_Y,\qquad
F(MY,Y_T)=F(MY,M\widehat Y)\ge F(Y,\widehat Y),
$$

and thus $2(1-F(MY,Y_T))\le D_Y$. This uses $Y_T$ recomputed from $M\sigma$; it does not replace it by $MY$.

For regular labels, (198.6) and $S_b\ge(1-\gamma)A$ imply

$$
(1-e)S_b\le T_j\le(1+e)S_b,\qquad
e=\frac{2\zeta}{1-\gamma}.
$$

Choose $\zeta\le(1-\gamma)/4$, so $e\le1/2$. Lemma 193.3 gives

$$
\|V_j-I_E\|\le K_0\zeta,\qquad
K_0=\frac{2\sqrt{6d}}{1-\gamma}.
\tag{199.9}
$$

On the tail, relative order alone gives

$$
\|V_j-I_E\|\le U_0,\qquad
U_0=1+\sqrt{\frac{1+\gamma}{1-\gamma}},
\tag{199.10}
$$

because $V_j^*V_j=S_b^{-1/2}T_jS_b^{-1/2}\le[(1+\gamma)/(1-\gamma)]I_E$. The pointwise identity

$$
(V_j-I_E)V_b\sqrt r
=(V_j-I_E)\sqrt r+(V_j-I_E)(V_b-I_E)\sqrt r
$$

and Lemma 197.1 applied also to $(S_b,A)$ yield, by weighted $L^2$ Minkowski and (199.4),

$$
\begin{aligned}
\sqrt{D_Y}
&\le C_d\sqrt J
+C_d\sqrt{(K_0\zeta)^2\sum_{\rm reg}w_bL_b
+U_0^2\sum_{\rm tail}w_bL_b}\\
&\le C_d\left[
\sqrt{a_0^2+h_0^2w(M)}
+\sqrt{(K_0\zeta)^2\frac{1+\gamma}{1-\gamma}
+U_0^2\frac{w(M)}{1-\gamma}}\right]\sqrt\Delta.
\end{aligned}
\tag{199.11}
$$

This controls the benchmark on its actual density, without an inverse of $r$ or an inference from continuity on a residual.

Here is a simultaneous uniform parameter choice. First choose $M$ so large that

$$
C_dh_0\sqrt{w(M)}\le b/4,\qquad
C_dU_0\sqrt{w(M)/(1-\gamma)}\le b/4.
$$

Then choose positive $\xi,\zeta$, still with $\zeta\le(1-\gamma)/4$, so small that

$$
C_da_0\le b/4,\qquad
C_dK_0\zeta\sqrt{(1+\gamma)/(1-\gamma)}\le b/4.
$$

Using $\sqrt{x^2+y^2}\le x+y$, the two radicals multiplied by $C_d$ in (199.11) are each at most $b/2$. Thus $D_Y\le b^2\Delta$ and $C_d^2J\le b^2\Delta/4$. Equations (199.7) and (199.11) prove (199.2) with the same partition; its count is (198.12), with $M_0=M$. Dependence is only on the stated common data.

The case $\Delta=0$ is exact by the equality argument in §198: $Y=\rho$, $Y_T=M\rho$, and reverse benchmark transport gives exact source decoding. For $\Delta>0$, in the forward experiment $\rho,\sigma$ are sent exactly to their grouped versions and only $MY$ requires (199.2). In reverse, $M\sigma,Y_T$ are sent exactly to $\sigma,Y$, and only the source requires (199.2). This is one pair of channels for all three hypotheses.

For either inexact comparison, with single-copy root fidelity $f$, multiplicativity and Fuchs–van de Graaf give

$$
\frac12\|X^{\otimes N}-Z^{\otimes N}\|_1
\le\sqrt{1-f^{2N}}
\le\sqrt{2N(1-f)}\le b\sqrt{N\Delta}.
\tag{199.12}
$$

The middle inequality follows from $1-f^{2N}\le2N(1-f)$ for $0\le f\le1$. Exact cases remain exact under tensor powers. Supported inverses and reference roots factor under products, so the benchmark recomputed for the actual product compressed channel is precisely $Y_T^{\otimes N}$, and relative-entropy additivity gives product loss $N\Delta$. This uses the bounded-core theorem only on one copy; it makes no dimension-independent invocation on a core of dimension $d^N$. The number of output label strings may grow as the single-copy cell count to power $N$. Formula (199.12) proves (199.3) and the stated finite-window conclusion. $\square$

**Corollary 199.2 (The affine family satisfies the uniform tail condition).** For the class (195.1), take $d=4$, $\gamma=1/4$. The condition (199.1) holds with $w(M)=0$ for $M\ge100/3$. Thus the family exhibiting the bounded-cell exact-commutant obstruction also has the true-experiment tensorized grouping of Theorem 199.1, uniformly as $q\downarrow0$.

*Proof.* The same integral domination as in §195, now with $H_j=\epsilon t_jH$ and without the factor $(I+\epsilon t_jF_u)^{-1}$, gives $\mathcal E(H_j)\le4\epsilon^2$. Formula (195.4) gives $\Delta\ge(9/2500)\epsilon^2$. Therefore $\mathcal E(H_j)/\Delta\le10000/9=(100/3)^2$. At or above that threshold the strict tail set in (199.1) is empty. Below it one may take $w(M)=1+\gamma$ by (198.5), giving a common nonnegative function tending to zero. $\square$

**Proposition 199.3 (The extra tail hypothesis does not follow from the total energy bound).** Even within (198.2), the bound (198.5) alone does not imply a common $w(M)\to0$ for the entire class.

*Proof.* Fix $0<c_0<1$ and take $P=Q=I_2/2$, $r=A=I_4/4$ on $R\otimes K$ with $\dim K=2$. Let

$$
T_0=A,\qquad
T_1=Q\otimes\operatorname{diag}((1+c_0)/2,(1-c_0)/2),
\qquad \beta_1=p,\quad\beta_0=1-p.
$$

These have common retained $Q$, exact sufficiency at $A$, and relative radius $\gamma=c_0$. Since $H_1$ has eigenvalues $\pm c_0/4$, direct integration in (198.4) gives

$$
\mathcal E(H_1)=c_0^2/2,\qquad
\Delta=pd_0,\qquad d_0=-\tfrac12\log(1-c_0^2)>0.
$$

For each fixed $M$, sufficiently small positive $p$ puts label 1 in the tail. Its weighted tail energy divided by $\Delta$ is then $c_0^2/(2d_0)>0$, independent of $p$. No common function tending to zero can satisfy (199.1) for this full class. This is a limitation of the added hypothesis, not a proof that physical grouping fails without it. $\square$

## 200. Provenance, proof scope and outstanding questions

The mathematical inputs are the owner's `proof.txt`, `relative-neighborhood-proof.txt`, and `tensorized-experiment-proof.txt`, supplied in the persistent `next-petz-affine-label-commutant-20261204` research workspace. Their SHA-256 values, in that order, are:

- `33dae3445bc9201ee46e6a0fdf83edd6f10bda9fd37d8a3bf0670756c765b981`
- `1ea73bd480c08b48c8e83b25b02fec5ee37732f2e49b74e47335d3959d023554`
- `1f056515000dcf7d809219035b6ba7d903978babe9a83b23d1b536aa6ac86072`

Sections 195–199 give the full arguments from those inputs, expanding the finite-pole Gram proof, ordered Jensen identity, actual decoder normalization, simultaneous energy/order partition, true-benchmark lift and tensor parameter choice. The affine output normalization is the corrected wording in `proof.txt`: a decoded block is $n^{-1}V_jrV_j^*$, whose trace need not be $1/n$. The independent affine audit verified that correction and returned PASS for the current hash. The tensor audit read the earlier affine hash `155875b62fd7089ba62f222b487ed657d5f15f1ecc12150fd8f19b32dedd6420`; the independent affine audit verified that only this normalization wording and the reference to Lemma 192.1 changed. The tensor input itself is unchanged.

The source classification is `repo-derived`, with no literature-priority claim. Lemma 192.1 supplies exactly the normalized common-commutant tilt optimum, not an optimization over all reference changes. Equations (192.3)–(192.6) supply the supported physical decoder and benchmark transport; §198 states and checks their present block formulas. Lemma 193.3 supplies the same-support relative-order root bound. Other ingredients are finite-dimensional spectral and resolvent calculus, the Sylvester equation, Umegaki data processing and supported Petz equality, Pinsker, normed-space packing, Hilbert-space Gram estimates, fidelity monotonicity and multiplicativity, and Fuchs–van de Graaf. The primary publication attribution remains to the supplied owner proofs; editorial expansion and ingest are by the publishing Codex session.

The production context is the owner's research/proof workspace followed by the repository's `theory-volume-template` and `codex-theory-ingest` writing/intake skills. The supplied `independent/audit.txt` returns PASS for the corrected affine proof. The separate `neighborhood-review/audit.txt` returns PASS after checking the finite-pole Gram argument, weighted root identity, tail partition and physical decoder line by line; its exposition-only suggestions are included here. The separate `tensor-review/audit.txt` returns PASS conditional on those base estimates, which the neighborhood review independently validates and §§196–198 prove. The tensor review additionally expands the support, normalization, actual-benchmark and simultaneous-parameter arguments reproduced in §199. No substantive concern remains in those audits. These are distinct review seats; model-family independence is not asserted. The publisher checks the exact input hashes, the manuscript's scope and proof correspondence, supported block identities and the canonical intake readback. These are ordinary mathematical reviews; no new Lean run or formal acceptance is claimed. The prior oracle response is not substituted for any of the three supplied proofs.

Theorems 198.1 and 199.1 require a common source conditional and equal source/reference label probabilities, while allowing unequal probabilities across labels. Theorem 199.1 additionally requires one uniform energy-tail function over the class. The affine family satisfies all these conditions even during simultaneous retained/joint reference spectral collapse. The comparison obstruction in Theorem 195.2 concerns the exact per-cell common-commutant certificate and leaves physical grouping possible, as Theorems 195.3 and 199.1 prove.

The unrestricted problem with differing source conditionals, arbitrary coherent environmental labels, and the sharp finite-displacement ordinary-Petz constant-six assertion remain outstanding. This volume provides no strict-score-above-six seed. Any implication requiring an independently supplied strict seed remains conditional on that seed and its own hypotheses. The finite-window product comparison proved here is not a uniform assertion for unbounded $N\Delta$.

## 追加锚（本行以下为增补区）
