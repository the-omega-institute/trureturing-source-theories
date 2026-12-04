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

## 201. Heterogeneous sources: signed residuals and the actual benchmark drift

This batch appends to §§195–200 at theory revision `6c765e0b69787d4144d0c37b71a4c2d802f8f917`. Sections 201–202 give a sufficient common-comparison criterion for arbitrary physical source conditionals and unequal source/reference label weights. Sections 203–204 replace that comparison by proximity to moving exact sufficient references. Sections 205–206 describe the retained-qubit sufficient fiber and an obstruction to deducing this proximity from loss. Section 207 recodes §188 inside the common-source relative neighborhood and shows why the extra tensor energy-tail hypothesis is substantive. Existing atoms and conclusions are unchanged.

Use a retained qubit $R$, a finite environment core $K$, and $d=\dim(R\otimes K)$. The original states are

$$
\rho=\bigoplus_j\alpha_j\rho_j,\qquad
\sigma=\bigoplus_j\beta_jT_j,\qquad
\operatorname{Tr}_KT_j=Q>0,\qquad
P=\sum_j\alpha_j\operatorname{Tr}_K\rho_j,
\qquad \Delta=D(\rho\Vert\sigma)-D(P\Vert Q).
\tag{201.1}
$$

Both weight vectors are probabilities, $\beta_j>0$, and $\alpha_j\ge0$. Positive-source blocks are supported by their references. In §§202–204 all reference and anchor matrices have one common actual support $E$; inverse powers and identities act on $E$. A zero-source conditional may be chosen as any supported density. Singular $P$ is allowed; $Q$ remains faithful on the actual retained qubit, with no uniform positive eigenvalue bound.

Write

$$
L=Q^{-1/2}PQ^{-1/2}\otimes I_K,\quad
\Phi(T)=\sqrt T L\sqrt T,\quad
Y_j=\Phi(T_j),\quad Y=\bigoplus_j\beta_jY_j,\quad
\ell_j=\alpha_j/\beta_j,\quad F_j=\ell_j\rho_j-Y_j.
\tag{201.2}
$$

Each $Y_j$ is a density because $\operatorname{Tr}T_jL=\operatorname{Tr}P=1$. The $F_j$ are Hermitian signed operators, with trace $\ell_j-1$; they need not be states or traceless. A physical deterministic label grouping $M$ has Kraus operators $I_R\otimes I_K\otimes|g(j)\rangle\langle j|$. For an occupied cell $b$ put

$$
\begin{aligned}
\beta_b&=\sum_{j\in b}\beta_j,&\lambda_j&=\beta_j/\beta_b,&
S_b&=\sum_{j\in b}\lambda_jT_j,\\
X_b&=\sum_{j\in b}\alpha_j\rho_j,&
\bar F_b&=\sum_{j\in b}\lambda_jF_j,&
\widehat Y_b&=\Phi(S_b),\\
W_b&=\sum_{j\in b}\lambda_jY_j-\widehat Y_b,&
V_j&=\sqrt{T_j}S_b^{-1/2}.&&
\end{aligned}
\tag{201.3}
$$

Here $\rho_T=M\rho=\bigoplus_bX_b$, $\sigma_T=M\sigma=\bigoplus_b\beta_bS_b$, and the truly recomputed ordinary return is $Y_T=\bigoplus_b\beta_b\widehat Y_b$. In particular $W_b$ is a normalized conditional drift, whereas the actual block $(MY-Y_T)_b$ is $\beta_bW_b$.

**Lemma 201.1 (Signed physical decoder estimate).** The actual completed ordinary reference decoder $\mathcal D_\sigma$ of $M$ satisfies

$$
\begin{gathered}
X_b=\beta_b(\widehat Y_b+\bar F_b+W_b),\qquad
(\mathcal D_\sigma\rho_T)_j
 =\beta_jV_j(\widehat Y_b+\bar F_b+W_b)V_j^*,\\
\sum_{j\in b}\lambda_jV_j^*V_j=I_E,\qquad
V_j\widehat Y_bV_j^*=Y_j,\qquad
\mathcal D_\sigma(Y_T)=Y,\\
q_{\rm dec}:=\|\rho-\mathcal D_\sigma\rho_T\|_1
\le \sum_j\beta_j\|F_j-\bar F_{g(j)}\|_1
 +\sum_j\beta_j\|\bar F_{g(j)}-V_j\bar F_{g(j)}V_j^*\|_1
 +\sum_b\beta_b\|W_b\|_1.
\end{gathered}
\tag{201.4}
$$

Grouping preserves the actual retained pair $P,Q$ and gives $0\le\Delta_T\le\Delta$, where $\Delta_T=D(\rho_T\Vert\sigma_T)-D(P\Vert Q)$. Reverse benchmark transport in (201.4) does not assert $MY=Y_T$.

*Proof.* Sum the definitions in a cell and use supported cancellation of the reference roots. The supported decoder branch is $\sqrt{\lambda_j}V_j$. Its completeness identity in (201.4) makes the map $Z\mapsto\bigoplus_{j\in b}\lambda_jV_jZV_j^*$ trace preserving on $E$, hence trace-norm contractive on Hermitian $Z$, including $W_b$. Individual $V_j$ need not be contractions. Subtract the decoded source from its original blocks, insert $\bar F_b$, and apply this cell contraction to obtain the inequality. The usual reset on the complement of $\operatorname{supp}\sigma_T$ completes the decoder to a CPTP map; it vanishes on every input used here. The chain from the original pair through $M$ to its retained pair gives the loss inequalities by data processing. These are the supported identities of §192 applied to the actual cell matrices. $\square$

**Lemma 201.2 (Residual budgets and small label sets).** Put $C_0=8+2\sqrt2$ and $B_0=\sqrt{C_0+4}$. For any subset $U$ of reference-label mass $w=\sum_U\beta_j$ and any $\Lambda\ge3$,

$$
\sum_j\beta_j\|F_j\|_1\le B_0\sqrt\Delta,\qquad
\sum_{j\in U}\beta_j\|F_j\|_1
\le B_0\sqrt{w\Lambda}\sqrt\Delta+
\frac{2\Delta}{\log\Lambda-1}.
\tag{201.5}
$$

For $0<\Delta\le D_*$, Proposition 193.1 supplies a partition with representatives $f_b$ and at most $N_{\rm res}(d,D_*,z)$ cells, the explicit bound (193.4), such that $\sum_j\beta_j\|F_j-f_{g(j)}\|_1\le z\sqrt\Delta$. Every refinement inherits this bound and therefore satisfies

$$
\sum_j\beta_j\|F_j-\bar F_{g(j)}\|_1\le2z\sqrt\Delta.
\tag{201.6}
$$

*Proof.* With $p_j=\operatorname{Tr}_K\rho_j$, the exact same-$Q$ identity is

$$
\Delta=I+c_{\rm lab}+\chi,\quad
I=\sum_j\alpha_j[D(\rho_j\Vert T_j)-D(p_j\Vert Q)],\quad
c_{\rm lab}=D(\alpha\Vert\beta),\quad
\chi=\sum_j\alpha_jD(p_j\Vert P),
\tag{201.7}
$$

with all three terms nonnegative. The conditional return $\mathcal R_j(x)=\sqrt{T_j}(Q^{-1/2}xQ^{-1/2}\otimes I)\sqrt{T_j}$ is CPTP. The retained-qubit ordinary recovery estimate reused in §193, Pinsker and contractivity give

$$
\|F_j\|_1\le|\ell_j-1|+
\ell_j\|\rho_j-\mathcal R_j(p_j)\|_1+
\ell_j\|p_j-P\|_1,
\qquad
\sum_j\beta_j\|F_j\|_1
\le\sqrt{2c_{\rm lab}}+\sqrt{C_0I}+\sqrt{2\chi}.
$$

Cauchy–Schwarz proves the first bound in (201.5). On $\ell_j\le\Lambda$, (193.6) bounds the residual second moment by $\Lambda B_0^2\Delta$. On $\ell_j>\Lambda$, use $\|F_j\|_1\le\ell_j+1\le2(\ell_j-1)$ and $h(\ell_j)\ge(\log\Lambda-1)(\ell_j-1)$ for $h(t)=t\log t-t+1$, with $\sum_j\beta_jh(\ell_j)=c_{\rm lab}$. This proves the second bound. Insert and then average the inherited representative in each refined cell to prove (201.6). Zero-source labels have $F_j=-Y_j$ and are included by $h(0)=1$. $\square$

## 202. A common comparison criterion for heterogeneous ordinary-Petz grouping

**Theorem 202.1 (Heterogeneous grouping under a comparison loss).** In (201.1), suppose a density $A$ on $R\otimes K$ has marginal $Q$, and

$$
r=\Phi(A),\qquad \operatorname{Tr}_Kr=P,\qquad
D(r\Vert A)=D(P\Vert Q),\qquad
(1-\gamma)A\le T_j\le(1+\gamma)A,
\quad 0\le\gamma<1.
\tag{202.1}
$$

All positive-source blocks are supported on $E=\operatorname{supp}A$. Assume a finite $C_{\rm cmp}\ge0$ with

$$
J:=\sum_j\beta_jD(r\Vert T_j)-D(P\Vert Q)
\le C_{\rm cmp}\Delta.
\tag{202.2}
$$

For fixed $D_*>0$ and every $a>0$, all such pairs with $\Delta\le D_*$ admit a deterministic physical grouping into a number of cells depending only on $d,\gamma,C_{\rm cmp},D_*,a$ such that

$$
q_{\rm dec}\le a\sqrt\Delta,\qquad
0\le\Delta_T\le\Delta,\qquad
\mathcal D_\sigma(Y_T)=Y.
\tag{202.3}
$$

The source conditionals and weight vectors can differ arbitrarily subject to these hypotheses; the theorem allows zero source weights and singular $P$. No positive spectral minimum enters the cell bound.

*Proof.* Every summand $D(r\Vert T_j)-D(P\Vert Q)$ is nonnegative. Put $H_j=T_j-A$, $G_j=A^{-1/2}H_jA^{-1/2}$ and

$$
\mathcal E(H)=\int_0^\infty
\|(A+vI)^{-1/2}H(A+vI)^{-1}\sqrt r\|_2^2\,dv.
\tag{202.4}
$$

Sufficiency at $A$ implies $\operatorname{Tr}r\,D\log(A)[H]=0$ for every supported same-marginal direction $H$: the differentiable function $D(r\Vert A+tH)$ has a minimum at zero on a two-sided interval. Thus the ordered logarithmic remainder of §197 gives $\sum_j\beta_j\mathcal E(H_j)\le(1+\gamma)J$.

First take $J>0$. Use the reference partition from §198: separate the tail $U=\{j:\mathcal E(H_j)>M^2J\}$, cover regular $H_j/\sqrt J$ in the energy seminorm at radius $\xi$, and cover regular $G_j$ at operator radius $\zeta$. The energy quotient has real dimension at most $d^2$, also for singular $r$. The reference partition has at most

$$
N_{\rm ref}=1+
\left\lceil(1+2M/\xi)^{d^2}\right\rceil
\left\lceil(1+2\gamma/\zeta)^{d^2}\right\rceil
\tag{202.5}
$$

cells. Its tail mass is $w\le h/M^2$, where $h=1+\gamma$. Under every refinement $U$ remains a union of entire cells, and regular deviations from cell means are bounded by $2\xi\sqrt J$ in energy seminorm and $2\zeta$ in relative operator norm. Refine by Lemma 201.2, preserving these properties.

Here are explicit estimates that justify using this construction for the actual benchmark. Write

$$
\begin{gathered}
m_0=1-\gamma,\quad R_0=\sqrt{h/m_0},\quad U_0=1+R_0,\quad
0<\zeta\le m_0/4,\\
a_0=\frac{2\xi+2\zeta\sqrt h/m_0}{\sqrt{m_0}},\qquad
K_0=2\sqrt{6d}/m_0.
\end{gathered}
\tag{202.6}
$$

Here $C_d$ is the finite dimension-only constant of Lemmas 196.1 and 197.1.

Let $\mathcal J_r(T,S)=\operatorname{Tr}r[\log S+D\log(S)[T-S]-\log T]$ be the nonnegative weighted logarithmic remainder of §197. Set $J_j=\mathcal J_r(T_j,S_b)$, $L_b=\mathcal J_r(S_b,A)$. The regular energy calculation (198.7)–(198.8) and cancellation of the linear terms give, for every refinement,

$$
\sum_{j\notin U}\beta_jJ_j\le a_0^2J,\qquad
\sum_j\beta_jJ_j+\sum_b\beta_bL_b=J.
\tag{202.7}
$$

Indeed the first sum in the identity equals $\sum_j\beta_jD(r\Vert T_j)-\sum_b\beta_bD(r\Vert S_b)$, and $L_b=D(r\Vert S_b)-D(P\Vert Q)$. All terms are nonnegative. The ordinary relative-root estimate of §193 gives $\|V_j-I_E\|\le K_0\zeta$ on regular cells. Everywhere $\|V_j\|\le R_0$ and $\|V_j-I_E\|\le U_0$.

Put $V_b=\sqrt{S_b}A^{-1/2}$. Supported cancellation yields

$$
\widehat Y_b=V_brV_b^*,\qquad
Y_j=V_jV_brV_b^*V_j^*.
$$

Both amplitudes $V_b\sqrt r$ and $V_jV_b\sqrt r$ have Hilbert–Schmidt norm one individually, by the common-$Q$ trace identity. Applying (197.2) at $(T_j,S_b)$ and $(S_b,A)$ gives

$$
t_j:=\|(V_j-I_E)V_b\sqrt r\|_2
\le C_d\sqrt{J_j}+C_d\|V_j-I_E\|\sqrt{L_b}.
\tag{202.8}
$$

For regular labels, Cauchy–Schwarz and (202.7) bound the weighted sum by $C_d(a_0+K_0\zeta)\sqrt J$. On the tail, whole-cell Cauchy–Schwarz bounds it by $C_d(1+U_0)\sqrt{wJ}$. Since $\|Y_j-\widehat Y_b\|_1\le2t_j$, triangle inequality proves

$$
\sum_b\beta_b\|W_b\|_1\le D_{\rm ref}\sqrt J,\qquad
D_{\rm ref}=2C_d\left[a_0+K_0\zeta+
\frac{(1+U_0)\sqrt h}{M}\right].
\tag{202.9}
$$

This is a weighted $L^1$ sum of Hilbert–Schmidt amplitude differences. It supplies no weighted squared-error estimate or tensorization without the extra hypothesis of §199.

Apply Lemma 201.1. Regular conjugations cost at most $U_0K_0\zeta B_0\sqrt\Delta$. On a tail cell the two copies of $\bar F_b$ cost at most $2\beta_b\|\bar F_b\|_1$ by cell contraction, so Lemma 201.2 gives the full certificate

$$
\frac{q_{\rm dec}}{\sqrt\Delta}
\le 2z+U_0K_0\zeta B_0+
\frac{2B_0\sqrt{h\Lambda}}{M}+
\frac{4\sqrt{D_*}}{\log\Lambda-1}+
\sqrt{C_{\rm cmp}}D_{\rm ref}.
\tag{202.10}
$$

Choose $\Lambda$ large first, then $M$ large, then $z,\xi,\zeta$ small to make this at most $a$. The finite count is $N_{\rm res}N_{\rm ref}$ with the stated dependence. The cap $D_*$ controls the rare-likelihood term; small reference mass alone would not control that term at the required scale.

If $J=0<\Delta$, equality in every auxiliary conditional gives $Y_j=r$. Convexity in the reference and data processing also give $\widehat Y_b=r$ for every grouping, hence $W_b=0$. Use just an operator net for $G_j$ and the residual partition; (202.10) reduces to $2z+U_0K_0\zeta B_0$. This includes $C_{\rm cmp}=0$. If $\Delta=0$, equality along the whole physical channel chain gives exact reconstruction under every grouping. The loss and benchmark statements follow from Lemma 201.1 in all cases. $\square$

**Proposition 202.2 (An automatic heterogeneous comparison condition).** Under (202.1), suppose, for a fixed $\kappa>0$,

$$
\ell_j\rho_j\ge\kappa r,\qquad
\operatorname{Tr}\rho_jD\log(A)[H_j]\le0
\quad\text{for every }j.
\tag{202.11}
$$

Then (202.2) holds with $C_{\rm cmp}=(1+\gamma)/[\kappa(1-\gamma)]$.

*Proof.* The ordered remainder identity gives

$$
D(\rho_j\Vert T_j)=D(\rho_j\Vert A)
-\operatorname{Tr}\rho_jD\log(A)[H_j]+\mathcal J_{\rho_j}(T_j,A),
\qquad
\mathcal J_{\rho_j}(T_j,A)\ge
\frac{\mathcal E_{\rho_j,A}(H_j)}{1+\gamma}.
$$

The energy is a positive linear functional of its state weight. Hence $\alpha_j\mathcal E_{\rho_j,A}(H_j)\ge\kappa\beta_j\mathcal E_{r,A}(H_j)$. Joint convexity followed by partial trace gives $\sum_j\alpha_jD(\rho_j\Vert A)\ge D(P\Vert Q)$; add $D(\alpha\Vert\beta)\ge0$. Thus

$$
\Delta\ge\frac{\kappa}{1+\gamma}\sum_j\beta_j\mathcal E_{r,A}(H_j),\qquad
J\le\frac1{1-\gamma}\sum_j\beta_j\mathcal E_{r,A}(H_j).
$$

These imply the claim. The overlap condition itself entails $\ell_j\ge\kappa$, so this automatic subclass excludes zero source weights, although Theorem 202.1 does not. $\square$

For a concrete mechanism, take $A=Q\otimes\tau$, $r=P\otimes\tau$, a faithful $\tau$, and a unitary involution $U$ on $K$ commuting with $\tau$. Require each $\rho_j$ invariant under $I_R\otimes U$ and each $H_j$ odd under that conjugation. Partial-trace invariance gives $\operatorname{Tr}_KH_j=0$, and equivariance of $D\log(A)$ makes the linear term in (202.11) zero. Heterogeneous invariant conditionals and unequal label weights satisfying the stated overlap are allowed, including singular $P$ and collapsing positive eigenvalues of $Q$.

## 203. Uniform second relative derivatives and the affine sufficient fiber

Fix a density $B$ with marginal $Q$, and constants $0<c\le C<\infty$. In the order chart $cB\le T\le CB$ on $E=\operatorname{supp}B$, write

$$
|H|_B=\|B^{-1/2}HB^{-1/2}\|,\qquad
F(T)=\sqrt T B^{-1/2},\qquad
r_B=\sqrt B L\sqrt B.
\tag{203.1}
$$

The density $r_B$ need not have marginal $P$ or be sufficient. The notation $F(T)$ here is a root amplitude, distinct from the signed residual $F_j$ of §201.

**Lemma 203.1 (Spectrum-independent relative Hessian).** With $L$ fixed by $P,Q$ as in (201.2),

$$
\begin{aligned}
\|F(T)\|&\le\sqrt C,\\
\|DF(T)[H]\|&\le\frac{\sqrt{dC}}c|H|_B,\\
\|D^2F(T)[H,J]\|&\le
\frac{2d^{3/2}\sqrt C}{c^2}|H|_B|J|_B,\\
\|D^2\Phi(T)[H,J]\|_1&\le K|H|_B|J|_B,
\qquad K=(4d^{3/2}+2d)C/c^2.
\end{aligned}
\tag{203.2}
$$

Consequently, for any $X,Z$ in the chart,

$$
\|(D\Phi(X)-D\Phi(Z))[H]\|_1
\le K|X-Z|_B|H|_B.
\tag{203.3}
$$

These bounds hold for singular $P$ and collapsing positive spectra of $B,T$.

*Proof.* Let $U_H=D\sqrt T[H]$. Differentiating the root square gives $\sqrt T U_H+U_H\sqrt T=H$, with $U_H$ Hermitian. In a $T$ eigenbasis,

$$
(U_HT^{-1/2})_{ij}=
\frac{\sqrt{t_i}}{\sqrt{t_i}+\sqrt{t_j}}
(T^{-1/2}HT^{-1/2})_{ij}.
$$

The entrywise contraction is in Hilbert–Schmidt norm, not an asserted operator-norm Schur contraction. Thus $\|U_HT^{-1/2}\|\le\sqrt d|H|_T\le\sqrt d|H|_B/c$. The mixed root derivative $V_{HJ}$ solves

$$
\sqrt T V_{HJ}+V_{HJ}\sqrt T=-(U_HU_J+U_JU_H).
$$

Hermiticity gives $T^{-1/2}U_HU_JT^{-1/2}=(U_HT^{-1/2})^*(U_JT^{-1/2})$, so the relative norm of the right side is at most $2d|H|_T|J|_T$. Apply the same Sylvester bound and multiply on the right by $\sqrt T B^{-1/2}$ to obtain the first three estimates. Supported cancellation gives $\Phi(T)=F(T)r_BF(T)^*$ with $\operatorname{Tr}r_B=1$. The four product-rule terms and Schatten Hölder give the last estimate. Integrate along the convex segment from $X$ to $Z$ to prove (203.3). All differentiation takes place in the positive cone on $E$; no unweighted boundary Hessian bound is claimed. $\square$

**Proposition 203.2 (Convexity and exact affinity of the sufficient fiber).** Fix $P,Q$. Suppose finitely many reference densities $A_j$ of marginal $Q$ are exact sufficient references, meaning

$$
r_j^A=\Phi(A_j),\qquad
\operatorname{Tr}_Kr_j^A=P,\qquad
D(r_j^A\Vert A_j)=D(P\Vert Q).
\tag{203.4}
$$

For any probabilities $\lambda_j$, the mean $A_b=\sum_j\lambda_jA_j$ is also sufficient and

$$
\Phi(A_b)=\sum_j\lambda_j\Phi(A_j).
\tag{203.5}
$$

This includes singular references and does not require a common commuting tilt.

*Proof.* The direct-sum pair $\bigoplus_j\lambda_jr_j^A$, $\bigoplus_j\lambda_jA_j$ has entropy $D(P\Vert Q)$. Erasing $j$ gives $D(\sum_j\lambda_jr_j^A\Vert A_b)\le D(P\Vert Q)$, while partial trace gives the reverse inequality. Supported ordinary Petz equality therefore identifies $\sum_j\lambda_jr_j^A$ with $\Phi(A_b)$ and proves sufficiency. This proves affinity on the sufficient fiber; $\Phi$ is not asserted affine on the full order chart. $\square$

## 204. Moving sufficient references and failure of every common comparison source

**Theorem 204.1 (Grouping near moving exact sufficient references).** Use (201.1) and a density $B$ with marginal $Q$. Suppose densities $A_j$ satisfy (203.4), and for fixed $0<c\le C<\infty$, $L_0\ge0$,

$$
cB\le T_j,A_j\le CB,\qquad
\sum_j\beta_j|T_j-A_j|_B\le L_0\sqrt\Delta.
\tag{204.1}
$$

For fixed $D_*>0$ and any $a>0$, all such pairs with $\Delta\le D_*$ admit (202.3) with a cell bound depending only on $d,c,C,L_0,D_*,a$. No common-comparison entropy assumption or sufficiency at $B$ is required.

*Proof.* For $\Delta>0$, refine the residual partition by separate radius-$u$ nets for $T_j$ and $A_j$ in $|\cdot|_B$. Each set lies in a radius-$C$ ball of real dimension at most $d^2$, so the number of cells is at most

$$
N_{\rm res}(d,D_*,z)
\left\lceil(1+2C/u)^{d^2}\right\rceil^2.
\tag{204.2}
$$

In a cell let $A_b=\sum_j\lambda_jA_j$, $S_b=\sum_j\lambda_jT_j$, $H_j=T_j-A_j$, and $H_b=S_b-A_b$. The two net assignments give $|A_j-A_b|_B,|T_j-S_b|_B\le2u$. For $X_j(t)=A_j+tH_j$ and $X_b(t)=A_b+tH_b$, all path points stay in the chart and $|X_j(t)-X_b(t)|_B\le2u$. Exact affinity (203.5) and $\sum_j\lambda_jH_j=H_b$ give the exact drift identity

$$
\begin{aligned}
W_b&=\sum_j\lambda_j\Phi(T_j)-\Phi(S_b)\\
&=\int_0^1\sum_j\lambda_j
(D\Phi(X_j(t))-D\Phi(X_b(t)))[H_j]\,dt,\\
\sum_b\beta_b\|W_b\|_1&\le
2Ku\sum_j\beta_j|H_j|_B\le2KuL_0\sqrt\Delta.
\end{aligned}
\tag{204.3}
$$

The drift is controlled rather than set to zero. For $u\le c/4$, within-cell relative order about $S_b$ has parameter $\eta=2u/c\le1/2$. Lemma 193.3 and (193.17) give

$$
\|V_j ZV_j^*-Z\|_1\le g_d(\eta)\|Z\|_1,
\qquad g_d(\eta)\le6\sqrt d\,\eta\le12\sqrt d\,u/c
$$

for Hermitian $Z$. There is no reference tail. Lemmas 201.1–201.2 therefore give

$$
q_{\rm dec}\le(2z+uA_0)\sqrt\Delta,\qquad
A_0=12\sqrt d\,B_0/c+2KL_0.
\tag{204.4}
$$

Take $z=a/4$ and $u=\min\{c/4,a/(2A_0)\}$. This proves the error bound with (204.2). The other statements follow from Lemma 201.1. If $\Delta=0$, equality along the physical channel chain gives exact reconstruction for any grouping. $L_0=0$ is allowed. $\square$

**Proposition 204.2 (Two separated anchors, spectral collapse, and no common comparison source).** In retained-first basis $(00,01,10,11)$ take

$$
\begin{gathered}
P=(I+X/3)/2,\quad Q=\operatorname{diag}(1-q,q),\quad 0<q\le1/4,\\
\tau_+=\operatorname{diag}(3/4,1/4),\quad
\tau_-=\operatorname{diag}(1/4,3/4),\quad
B=Q\otimes I_2/2,\\
A_s=Q\otimes\tau_s,\quad r_s=P\otimes\tau_s\quad(s=+,-).
\end{gathered}
\tag{204.5}
$$

Assign either sign to each label, with total $\beta$ mass $1/2$ per sign. Put $\alpha=\beta$, $\rho_j=r_{s(j)}$. Let $G$ be the adjacency matrix of the three-edge path through the four listed basis indices, $H_s=\sqrt{A_s}G\sqrt{A_s}$, $t_j\in[1/2,1]$, and

$$
T_j=A_{s(j)}+\epsilon t_jH_{s(j)},\qquad 0<\epsilon\le1/8.
\tag{204.6}
$$

Then (204.1) holds uniformly with $d=4$, $c=3/8$, $C=15/8$, $L_0=\sqrt{5120}$. The two anchors remain separated: $|A_+-A_-|_B=1$ and $\|r_+-r_-\|_1=1$. Nevertheless, for every density $r$ with retained marginal $P$,

$$
\sum_j\beta_jD(r\Vert T_j)-D(P\Vert Q)
\ge \delta_0-\log(1+2\epsilon),\qquad
\delta_0=\log(2/\sqrt3)>0,
\tag{204.7}
$$

whereas $\Delta\le16\epsilon^2/3$. Thus no finite uniform common-comparison constant as in (202.2) works along $\epsilon\downarrow0$, even if its comparison state and sufficient reference depend on the instance.

*Proof.* The anchors are sufficient by product entropy identities. Every path edge flips the $K$ index, so $\operatorname{Tr}_KH_s=0$. Since $\|G\|\le2$ and $B/2\le A_s\le3B/2$, all references have marginal $Q$, $3B/8\le A_s,T_j\le15B/8$, and $|H_s|_B\le3$.

For $f_s(x)=D(r_s\Vert A_s+xH_s)-D(r_s\Vert A_s)$, the linear term is zero: the resolvents and $r_s$ preserve the $K$ index while $H_s$ flips it. With $R_v=(A_s+vI)^{-1}$ and $Z_v=R_v^{1/2}H_sR_v^{1/2}$, the ordered identity is

$$
f_s(x)=x^2\int_0^\infty
\operatorname{Tr}r_sR_v^{1/2}Z_v^2(I+xZ_v)^{-1}R_v^{1/2}\,dv.
\tag{204.8}
$$

For $0\le x\le1/8$, $\|Z_v\|\le2$ makes the inverse lie between $4I/5$ and $4I/3$, commuting with $Z_v^2$. Let $E_s=\mathcal E_{r_s,A_s}(H_s)$. The lower estimate is $f_s(x)\ge(4/5)x^2E_s$. For the upper estimate put $B_v=A_s(A_s+vI)^{-1}$. Then $Z_v=B_v^{1/2}GB_v^{1/2}$, $Z_v^2\le4B_v$, and $\int_0^\infty R_v^{1/2}B_vR_v^{1/2}\,dv=I$. Hence $f_s(x)\le16x^2/3$ without a spectral floor.

Now $\lambda_{\min}(r_s)=1/12$, $A_s\le I$, and the bright path edge with its transpose gives $\|H_s\|_2^2\ge(3/8)(1-q)^2\ge27/128$. Bounding the three resolvent factors below in the quadratic trace gives

$$
E_s\ge\frac1{12}\frac{27}{128}
\int_0^\infty(1+v)^{-3}\,dv=\frac9{1024},\qquad
\frac9{1280}x^2\le f_s(x)\le\frac{16}3x^2.
$$

Direct-sum entropy and $t_j\in[1/2,1]$ imply

$$
\frac9{5120}\epsilon^2\le
\Delta=\sum_j\beta_j f_{s(j)}(\epsilon t_j)
\le\frac{16}3\epsilon^2,\qquad
\sum_j\beta_j|T_j-A_{s(j)}|_B\le3\epsilon
\le\sqrt{5120}\sqrt\Delta.
\tag{204.9}
$$

All constants are uniform for every positive $q$ and arbitrary permitted labels. Positive $q$ may tend to zero at an unrelated rate to $\epsilon$; literal $q=0$ is excluded because the faithful $P$ would not be supported by $Q$.

Finally product logarithms and the fixed marginal of $r$ give exactly

$$
\frac{D(r\Vert A_+)+D(r\Vert A_-)}2-D(P\Vert Q)
=D(r\Vert P\otimes I_2/2)+\delta_0.
$$

The order $T_j\le(1+2\epsilon)A_{s(j)}$ and operator monotonicity of log prove (204.7), uniformly even over entangled or instance-dependent $r$ with marginal $P$. For $\epsilon\le(e^{\delta_0/2}-1)/2$, the left side of (204.7) is at least $\delta_0/2$, and its ratio to $\Delta$ is at least $3\delta_0/(32\epsilon^2)$. Theorem 204.1 still applies. $\square$

The obstruction concerns the auxiliary entropy criterion, with the specified marginal $P$. It is not an obstruction to every reference-change method: $B$ itself is sufficient, and the references even satisfy a symmetric relative neighborhood about $B$ with radius $7/8$. Label-dependent anchors are precisely what Theorem 204.1 uses. Neither this family nor the theorem exhibits a strict score above six.

## 205. The exact sufficient-reference fiber of a retained qubit

**Theorem 205.1 (Complete sufficient-fiber classification).** Let $Q$ be faithful on a retained qubit, $P$ any retained density, and $T$ a possibly singular density on $R\otimes K$ with marginal $Q$. Define $r=\Phi(T)$. The conditions $\operatorname{Tr}_Kr=P$ and $D(r\Vert T)=D(P\Vert Q)$ hold exactly for the following references:

- If $P=Q$, every $T$ of marginal $Q$ is sufficient and $r=T$.
- If $P,Q$ commute and differ, in their common eigenbasis $T=\bigoplus_{i=0}^1Q_i\tau_i$, with arbitrary environment densities $\tau_i$, and $r=\bigoplus_iP_i\tau_i$.
- If $P,Q$ do not commute, $T=Q\otimes\tau$ with an arbitrary environment density $\tau$, and $r=P\otimes\tau$.

*Proof.* Sufficiency of the listed forms follows from direct-sum and product entropy identities. For necessity first take faithful $P$. On $E=\operatorname{supp}T$, both $T$ and $r$ are faithful. Restrict the physical partial trace to $E$; its unital adjoint is $\Psi(B)=E(B\otimes I)E$. The exact nonnegative shifted defects of Theorem 180.1 vanish at every $u>0$. Faithfulness of their state weights makes both Schwarz defects at

$$
K_u=(L_Q+uR_P)^{-1}P
$$

zero. The Schwarz defects of a compression are squared off-diagonal blocks; hence $E$ reduces $K_u\otimes I$ and its adjoint. The vanishing Sylvester defect gives

$$
r=T\Psi(K_u)+u\Psi(K_u)r.
\tag{205.1}
$$

Expand at infinity after right-multiplying the defining equation of $K_u$ by $P^{-1}$:

$$
K_u=u^{-1}I-u^{-2}X+u^{-3}Y+O(u^{-4}),\qquad
X=QP^{-1},\quad Y=Q^2P^{-2}.
$$

Thus $E$ reduces $X\otimes I$, and coefficients of (205.1) give

$$
T=\Psi(X)r,\qquad T\Psi(X)=\Psi(Y)r.
\tag{205.2}
$$

If $P,Q$ commute and differ, $X$ is Hermitian with two distinct eigenvalues. The support splits over those eigenspaces. Hermiticity of $T=\Psi(X)r$ makes $r$ commute with $\Psi(X)$; the same holds for $T$. This yields the asserted blocks on their respective environmental supports, and the marginal fixes their traces to $Q_i$.

If $[P,Q]\ne0$, $X$ is nonnormal: it is similar to the positive Hermitian $M=Q^{1/2}P^{-1}Q^{1/2}$, and normality with positive real spectrum would make $X$ Hermitian, forcing $[P,Q]=0$. A unital qubit $*$-algebra containing a nonnormal matrix is all of $M_2$: diagonalize a nonscalar Hermitian member and use a nonzero off-diagonal entry of another member to generate the matrix units. Hence $E$, which reduces $X$ and $X^*$, equals $I_R\otimes E_K$. Restrict the environment to $E_K$ so retained matrices act without compression.

Put $B'=Q^{-1/2}TQ^{-1/2}$. From the first identity in (205.2), $r=PQ^{-1}T$. Hermiticity of its conjugate $Q^{-1/2}rQ^{-1/2}=M^{-1}B'$ gives $[B',M]=0$. The second identity, after substitution, gives $(Q^{-1}T)X=X(Q^{-1}T)$, equivalently

$$
[B',QMQ^{-1}]=0.
\tag{205.3}
$$

The matrix $M$ has distinct eigenvalues. In its eigenbasis, if $QMQ^{-1}$ were diagonal, $Q$ would preserve or exchange its two one-dimensional eigenspaces. Exchange contradicts positivity of $Q$; preservation contradicts $[P,Q]\ne0$. Thus $QMQ^{-1}$ has a nonzero off-diagonal entry. The first commutator makes $B'$ block diagonal in that basis, and (205.3) equates the two environmental blocks. Therefore $B'=I_R\otimes\tau$ and $T=Q\otimes\tau$, with $\operatorname{Tr}\tau=1$.

For singular $P$, the same completed Petz decoder for $T$ reconstructs both $r$ and $T$. It therefore reconstructs $r_\delta=(1-\delta)r+\delta T$ from $P_\delta=(1-\delta)P+\delta Q$ for $0<\delta<1$. Data processing in both directions gives equality for this faithful source relative to $T$ on $E$. Moreover $[P_\delta,Q]=(1-\delta)[P,Q]$ and $P_\delta=Q$ if and only if $P=Q$. Apply the faithful classification to $T$ and then the explicit ordinary formula for its original $r$. This proves necessity without a positive eigenvalue bound or inversion of singular $P$. $\square$

**Corollary 205.2 (Explicit chart-preserving anchor assignments).** In the commuting unequal case let $\Pi$ pinch in a common retained eigenbasis and assume $\Pi(B)=B$. Then $A_j=\Pi(T_j)$ is sufficient and $cB\le T_j\le CB$ implies $cB\le A_j\le CB$. Thus the displacement tested in (204.1) consists exactly of the off-diagonal retained blocks. In the noncommuting case, if $B=Q\otimes\tau_0$, set $A_j=Q\otimes\operatorname{Tr}_RT_j$. These anchors are sufficient and preserve the same chart bounds. Neither assignment deduces its displacement bound from loss.

*Proof.* Pinching is positive, preserves the already pinched marginal $Q$ and chart reference $B$, and produces the two-block form of Theorem 205.1. In the product-chart case, partial trace over $R$ gives $c\tau_0\le\operatorname{Tr}_RT_j\le C\tau_0$; tensor by $Q$ and use the noncommuting classification. These arguments also preserve common support for singular chart matrices. $\square$

## 206. True loss need not control distance to the exact sufficient fiber

**Proposition 206.1 (A discontinuity at a commuting retained pair).** The moving-anchor displacement hypothesis (204.1) does not follow from true small loss, even in a fixed finite relative chart with faithful physical states.

*Proof.* Take

$$
\begin{gathered}
Q=\operatorname{diag}(2/3,1/3),\quad P_0=I_2/2,\quad
\tau_0=\operatorname{diag}(3/4,1/4),\quad
\tau_1=\operatorname{diag}(1/4,3/4),\\
T=\bigoplus_iQ_i\tau_i,\qquad
r_0=\bigoplus_i(P_0)_i\tau_i,\qquad
r_\epsilon=r_0+(\epsilon/4)X\otimes I_2,\quad
P_\epsilon=P_0+(\epsilon/2)X.
\end{gathered}
\tag{206.1}
$$

For sufficiently small $|\epsilon|$, $r_\epsilon$ remains faithful and has marginal $P_\epsilon$. The actual loss

$$
\Delta_\epsilon=D(r_\epsilon\Vert T)-D(P_\epsilon\Vert Q)
$$

is analytic near zero, nonnegative by data processing, and zero at zero. Hence $\Delta_\epsilon=O(\epsilon^2)$. For $\epsilon\ne0$, $[P_\epsilon,Q]\ne0$. If the loss were zero, supported equality would make $T$ sufficient for this retained pair, contrary to its nonproduct form and Theorem 205.1. Thus $\Delta_\epsilon>0$.

Every exact sufficient anchor at $(P_\epsilon,Q)$ has form $Q\otimes\tau$, and for every environment density $\tau$,

$$
\begin{aligned}
\|T-Q\otimes\tau\|_1
&=\sum_iQ_i\|\tau_i-\tau\|_1\\
&\ge\min_iQ_i\,\|\tau_0-\tau_1\|_1=1/3.
\end{aligned}
\tag{206.2}
$$

For any trace-one chart density $B$ supporting the difference, Schatten Hölder gives $\|Z\|_1\le|Z|_B$ for Hermitian $Z$. Therefore no such anchor can approach $T$ in relative norm at rate $O(\sqrt{\Delta_\epsilon})$. A chart with uniform constants is available already at $B=Q\otimes I_2/2$, since $B/2\le T\le3B/2$; the trace-norm obstruction holds even for all anchors outside this chart. Repeat the same source/reference pair across any number of equal-weight labels to obtain the same failure of the weighted displacement condition. The physical retained map remains partial trace. $\square$

This is a comparison-hypothesis obstruction, not a failure of physical grouping: identical repeated blocks can be grouped exactly. It shows that the exact sufficient set changes discontinuously when retained commutation is broken. The counterexample varies $P_\epsilon$ toward a commuting pair: it does not exclude estimates with uncontrolled dependence on a fixed noncommuting $P,Q$, or estimates away from that locus. It motivates measuring transverse reference directions together with the retained family, without proving a uniquely necessary scaling. Neither comparison assumption in §§202 and 204 has been deduced from small loss alone.

## 207. A sign-qubit recoding of the collective energy-tail obstruction

**Proposition 207.1 (Collective obstruction inside a shrinking relative neighborhood).** The common-source hypotheses of Theorem 198.1, even with relative radius tending to zero, do not imply the energy-tail hypothesis of Theorem 199.1 or bounded-output two-way collective simulation on the true $N\Delta$ scale.

*Proof.* Use the exact multispectral experiment (188.1)–(188.3), with $m\ge2$, $a_i=m^{-2i}$, $b=a_m^2/(2m)$ and faithful retained density $P$. Keep its original laws $\alpha^{\rm old},\beta^{\rm old}$. Recode the old sign as a classical qubit $K$, keep $i$ as the external label, split the old zero label by an independent fair sign under both hypotheses, and swap source and reference. There are physical CPTP maps in both directions exact on both states: the forward map relabels the nonzero basis labels and tosses that coin at zero; the reverse measures and relabels, merging the two zero signs. Off-diagonal inputs can be dephased, so these are channels on the full matrix spaces.

Let $w_i=b/a_i^2$ for $i>0$ and $w_0=\beta^{\rm old}_0$. The new source and reference have exactly the same external weights $\alpha_i=\beta_i=w_i$, and

$$
\rho_i=r=A=P\otimes I_2/2,\qquad
T_i=P\otimes\operatorname{diag}((1+a_i)/2,(1-a_i)/2)\ (i>0),
\qquad T_0=A.
\tag{207.1}
$$

Their retained pair is $P=Q$, their core dimension is $d=4$, and $A$ is exactly sufficient. Moreover $(1-\gamma_m)A\le T_i\le(1+\gamma_m)A$ with $\gamma_m=a_1=m^{-2}\le1/4$. The true directed loss is now the swapped divergence

$$
\Delta_m=D(\beta^{\rm old}\Vert\alpha^{\rm old})
=-\frac12\sum_{i=1}^mw_i\log(1-a_i^2)
=\frac{mb}2(1+O(m^{-4}))\sim\frac{a_m^2}4.
\tag{207.2}
$$

It has ratio tending to one to the original directed loss (188.4). Thus $N_m\Delta_m\to\ell\in(0,\infty)$ is the same asymptotic window as in Theorem 188.1. The reversible recoding preserves native trace contrast and testing risk, and swapping hypotheses preserves equal-prior risk. Every encoder of the new environment $K\otimes\mathbb C^{m+1}$ into dimension $h_m=o(m)$, applied separately and identically to each copy, composes with the forward recoding to give an old encoder of that same output dimension. Theorem 188.1 therefore gives compressed collective risk tending uniformly to $1/2$, native risk tending to $\Phi_{\rm N}(-\sqrt{\ell/2})$, and reverse half-trace deficiency tending to

$$
\frac12-\Phi_{\rm N}(-\sqrt{\ell/2})>0,
\tag{207.3}
$$

where $\Phi_{\rm N}$ denotes the standard normal distribution function. The reverse infimum allows arbitrary collective CPTP decoders. Forward deficiency is zero. A direct collective encoder acting on all $N_m$ inputs is outside this assertion, exactly as in §188.

It remains to check the actual energy-tail condition. For $H_i=T_i-A$, the commuting matrices in (202.4) give

$$
\mathcal E(H_i)=a_i^2/2\quad(i>0),\qquad
\mathcal E(H_0)=0,\qquad
\sum_iw_i\mathcal E(H_i)=mb/2.
\tag{207.4}
$$

Indeed, at a diagonal entry of $A$ with eigenvalue $s$, $H_i$ has entry $\pm s a_i$ and the state weight $r$ is $s$; the integral is $s a_i^2/2$, since $\int_0^\infty s^2(s+v)^{-3}\,dv=1/2$. Sum the weights $s$ to one. Each nonzero external level consequently contributes $b/2$ to the weighted energy.

For each fixed $M$, eventually every $i\le m-1$ lies in $\{i:\mathcal E(H_i)>M^2\Delta_m\}$, because $a_i/a_m\ge m^2$ and (207.2) holds. Therefore

$$
\frac{\sum_{\mathcal E(H_i)>M^2\Delta_m}w_i\mathcal E(H_i)}{\Delta_m}
\longrightarrow1.
\tag{207.5}
$$

The lower bound uses $(m-1)b/2$ and the upper bound uses the full energy $mb/2$. No common function $w(M)\to0$ can satisfy (199.1) for this class. This is a concrete decision obstruction under the common-source relative-neighborhood hypotheses, stronger than the total-energy counterexample of Proposition 199.3, and consistent with the one-copy grouping conclusion of Theorem 198.1. $\square$

## 208. Provenance, conditional scores and remaining scope

The mathematical inputs for §§201–206 are the owner's `proof.txt`, `moving-sufficient-reference-proof.txt`, and `sufficient-fiber-proof.txt` in the heterogeneous-relative-cells research workspace. Section 207 uses the previously saved `tensor-tail-obstruction.txt` from the affine-label-commutant workspace; the publisher independently checked its sign recoding, swapped directed loss, output-channel composition and weighted energy against the exact physical construction and quantifiers of Continuation II §188. The working-file paths identify provenance; the complete arguments and assumptions needed by readers are given above.

The production context is the owner's proof workspace followed by the repository's `theory-volume-template` and `codex-theory-ingest` writing/intake skills. The common-comparison independent audit returns PASS. Its clarifications appear in the signed block formulas, whole-cell contraction, explicit rare-likelihood budget and weighted $L^1$ amplitude estimate of §§201–202. The moving-reference independent audit returns APPROVE; its full relative Hessian calculation, explicit decoder constants, simplification $L_0=\sqrt{5120}$ and restriction of the comparison obstruction to marginal $P$ appear in §§203–204. The sufficient-fiber independent audit returns PASS, including singular sources, singular reference supports and the added explicit anchor assignments; its clarification about varying retained pairs and the limits of the distance counterexample is incorporated in §206. All three verdicts were read before PR creation. These are ordinary mathematical reviews, not Lean verification or formal acceptance; distinct review seats do not establish model-family independence.

For an actual qualifying strict seed $e^2>(6+\eta)\Delta>0$, where $e=\|\rho-Y\|_1$, choose $a<\sqrt{6+\eta}-\sqrt{6+\eta/2}$. Contractivity and exact reverse benchmark transport give $e_T=\|\rho_T-Y_T\|_1\ge e-q_{\rm dec}>\sqrt{6+\eta/2}\sqrt\Delta$. If $\Delta_T=0$, supported equality for the compressed retained channel would give $\rho_T=Y_T$, a contradiction. Hence $0<\Delta_T\le\Delta$ and the compressed score exceeds $6+\eta/2$. The usual cap $D_*=2/3$ suffices since $e\le2$. This is a conditional transfer for seeds satisfying the corresponding comparison or moving-anchor hypotheses; no strict seed or resolution of the sharp constant-six problem is supplied.

The sufficient conditions in Theorems 202.1 and 204.1 differ, and the two obstructions identify their separate limitations. Neither yields unrestricted heterogeneous grouping from small loss. The moving-reference theorem permits fixed separation of exact anchors; the distance obstruction concerns changes of the retained pair near a commuting point. Section 207 concerns per-copy environment encoding with collective tests and arbitrary collective reverse channels, not unrestricted collective encoding. The added theorems do not supply §199's squared-amplitude estimate for arbitrary heterogeneous classes. All cell bounds are independent of positive spectral minima within the stated supports, not assertions about incompatible singular retained supports.

The ingredients inherited from earlier sections are Umegaki data processing, supported ordinary Petz equality, the retained-qubit recovery estimate already used in §193, the exact shifted defects of §180, and the finite-pole and root estimates of §§196–198. Elementary additions use Sylvester equations, ordered resolvent calculus, Schatten Hölder and finite-dimensional norm-ball packing. Petz equality is literature-attested; these particular extensions and comparison examples are repository-derived arguments. No literature-priority or external novelty claim is made, and no new native, Lean, freezing or coverage claim is made.

## 追加锚（本行以下为增补区）
