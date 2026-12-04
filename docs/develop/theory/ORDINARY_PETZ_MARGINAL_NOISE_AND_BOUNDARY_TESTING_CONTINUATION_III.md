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

## 209. The full supported Sylvester identity on the physical space

This batch continues §§201–208 at source revision `844c4634b5e5fe162f4703357b01c315e612a58f`. It adds an all-shift retained spectral quadratic form, its source-elimination formula and coefficient-one entropy bound, its exact zero fiber, a commuting rare-source formula, and two distinct physical Hessian obstructions. The diagonal Hessian bridge in §215 remains an open inequality; its grouping consequence is conditional. No existing manuscript bytes or atoms are revised.

Let $R=\mathbb C^r$, let $K$ be finite dimensional, and use the actual channel $\mathcal N=\operatorname{Tr}_K$. Let $T,\rho$ be densities on $R\otimes K$ with $\operatorname{supp}\rho\subseteq\operatorname{supp}T$. Set

$$
Q=\operatorname{Tr}_KT>0,\qquad P=\operatorname{Tr}_K\rho,\qquad
\Delta=D(\rho\Vert T)-D(P\Vert Q).
\tag{209.1}
$$

The retained source $P$, the physical source $\rho$, and the reference $T$ may be singular. Logarithms are natural, $\|\cdot\|_1$ is the full trace norm, and $\|\cdot\|_2$ is the Hilbert–Schmidt norm. A dagger denotes a Moore–Penrose inverse. Retained operators in physical products are tensored with $I_K$. Write $L_A(X)=AX$ and $R_A(X)=XA$.

**Theorem 209.1 (Full supported physical identity).** For $u>0$ let $K_u$ be the unique solution of

$$
QK_u+uK_uP=P,
\tag{209.2}
$$

and put $E_u=\rho-TK_u-uK_u\rho$ and $\mathcal L_u=L_T+uR_\rho$ on the full physical matrix space. Then

$$
\Delta=\int_0^\infty\langle E_u,\mathcal L_u^\dagger E_u\rangle_{\rm HS}\,du
\ \ge\ \int_0^\infty\frac{\|E_u\|_2^2}{1+u}\,du.
\tag{209.3}
$$

In particular the estimate divides by no positive eigenvalue of either physical state or retained marginal.

*Proof.* Let $E$ be the support projection of $T$, and compress the physical channel to $E(R\otimes K)$, as in Theorem 180.1. Its adjoint sends a retained matrix $Z$ to $E(Z\otimes I_K)E$. The supported trial coefficient is therefore $H_u=EK_uE$. The $E,E$ block of the full $E_u$ is exactly the supported Sylvester residual of that theorem. The other three blocks are

$$
(E_u)_{E,E^\perp}=-TK_uE^\perp,\qquad
(E_u)_{E^\perp,E}=-uE^\perp K_u\rho,\qquad
(E_u)_{E^\perp,E^\perp}=0.
\tag{209.4}
$$

The operator $\mathcal L_u$ preserves these four mutually orthogonal matrix blocks. On $E,E^\perp$ it is left multiplication by $T$, so the contribution of that residual block is

$$
\operatorname{Tr}(TK_uE^\perp K_u^*).
\tag{209.5}
$$

On $E^\perp,E$ it is right multiplication by $u\rho$. The supported inverse gives contribution

$$
u\operatorname{Tr}(\rho K_u^*E^\perp K_u).
\tag{209.6}
$$

Here the cancellation is $\rho\rho^\dagger\rho=\rho$, valid for a singular source. Expressions (209.5) and (209.6) are precisely the two compression Schwarz terms in Theorem 180.1: respectively the defects of the compressed adjoint at $K_uK_u^*$ and $K_u^*K_u$. Consequently the full-space quadratic is the sum of all three terms of its exact loss integrand. Integrating proves the equality in (209.3), with the normalization inherited from that theorem, rather than discarding either Schwarz term.

Every displayed block is in the range of the corresponding block of $\mathcal L_u$. Thus $E_u\in\operatorname{ran}\mathcal L_u$. Since $T,\rho$ are densities, all positive eigenvalues of $\mathcal L_u$ are at most $\|T\|+u\|\rho\|\le1+u$. Its supported inverse therefore bounds its residual quadratic below by $\|E_u\|_2^2/(1+u)$. This proves the inequality, including both singular cases. $\square$

## 210. Source elimination and the all-shift retained Schur complement

Use real Hilbert spaces of Hermitian retained matrices with inner product $\operatorname{Re}\operatorname{Tr}(X^*Z)$. Let $\Pi_P$ be the support projection of $P$ and

$$
V_P=\{X=X^*:X=\Pi_PX\Pi_P\}.
\tag{210.1}
$$

The target space of the following maps is the space of general complex retained matrices, regarded as a real Hilbert space:

$$
\mathcal B_uX=X-uK_uX\quad(X\in V_P),\qquad
\mathcal C_uZ=ZK_u\quad(Z=Z^*).
\tag{210.2}
$$

**Theorem 210.1 (All-shift source elimination and coefficient-one bound).** The finite Gram operators

$$
\begin{aligned}
\mathsf A&=\int_0^\infty\mathcal B_u^*\mathcal B_u\,\frac{du}{1+u},&
\mathsf J&=\int_0^\infty\mathcal B_u^*\mathcal C_u\,\frac{du}{1+u},\\
\mathsf C&=\int_0^\infty\mathcal C_u^*\mathcal C_u\,\frac{du}{1+u},&
S_{P,Q}&=\mathsf C-\mathsf J^*\mathsf A^{-1}\mathsf J
\end{aligned}
\tag{210.3}
$$

exist, $\mathsf A>0$ on $V_P$, and $S_{P,Q}\ge0$ on $\operatorname{Herm}(R)$. All adjoints here are real Hilbert-space adjoints. For a joint Hermitian $Z$ define

$$
d_S(Z)^2=\langle Z,(S_{P,Q}\otimes\operatorname{id}_{\operatorname{Herm}(K)})Z\rangle_{\rm HS}.
\tag{210.4}
$$

The tensor product is between real Hermitian coefficient spaces. For every joint Hermitian $T$, irrespective of its positivity,

$$
d_S(T)^2=
\min_{\substack{X=X^*\\X=(\Pi_P\otimes I)X(\Pi_P\otimes I)}}
\int_0^\infty\|X-TK_u-uK_uX\|_2^2\,\frac{du}{1+u}.
\tag{210.5}
$$

For the actual physical pair in (209.1),

$$
\boxed{d_S(T)\le\sqrt\Delta.}
\tag{210.6}
$$

The coefficient one is valid in every finite dimension, uniformly in all positive spectra and physical support collapse. No optimality of this coefficient is asserted.

*Proof.* In mixed eigenbases of $Q$ and $P$,

$$
\langle q_i|K_u|p_j\rangle=
\begin{cases}
\langle q_i|p_j\rangle/(u+q_i/p_j),&p_j>0,\\
0,&p_j=0.
\end{cases}
\tag{210.7}
$$

In particular $K_u\Pi_P=K_u$ and $uK_u\to\Pi_P$. The maps $\mathcal C_u$ and $\mathcal B_u|_{V_P}$ are $O(u^{-1})$ at infinity and bounded near zero; the latter assertion uses $Q>0$, without a uniform lower eigenvalue assumption. Thus the integrals in (210.3) converge. Since $\mathcal B_0X=X$ on $V_P$, integration on a sufficiently small positive interval gives $\mathsf A>0$.

For a retained Hermitian $Z$, expand the least-squares functional as

$$
\langle X,\mathsf AX\rangle-2\langle X,\mathsf JZ\rangle+
\langle Z,\mathsf CZ\rangle.
\tag{210.8}
$$

Its unique minimizer is $X_* =\mathsf A^{-1}\mathsf JZ$, with minimum $\langle Z,S_{P,Q}Z\rangle$. This also proves positivity of the Schur complement. Expand a joint Hermitian in a real Hilbert–Schmidt orthonormal Hermitian basis of $K$. Its coefficients on $R$ are Hermitian, and the supported-source constraint holds coefficient by coefficient. The squared norm separates in that basis, proving (210.5). No complex-linear extension of an adjoint on $V_P$ is assumed.

The actual positive source satisfies $\rho=(\Pi_P\otimes I)\rho(\Pi_P\otimes I)$: positivity and the zero expectation of $I-\Pi_P$ in its marginal imply this support statement. It is therefore an admissible competitor in (210.5). Apply (209.3) to obtain (210.6). The minimizer used for elimination need not be positive or normalized; no claim identifies it as a decoder or substitutes it for the actual source. $\square$

If $G_a$ is a real orthonormal Hermitian eigenbasis of $S_{P,Q}$ with eigenvalues $s_a\ge0$, the observable has the explicit form

$$
d_S(Z)^2=\sum_a s_a
\left\|\operatorname{Tr}_R[(G_a\otimes I_K)Z]\right\|_2^2.
\tag{210.9}
$$

It depends only on $P,Q$, not on an unknown physical source. Its matrix has size $r^2$; in particular it has four rows for a retained qubit. By (210.7), its entries are integrals of finite-pole rational functions, computable by scalar partial fractions, eigenvalues and logarithms, with continuous repeated-pole limits. This finite spectral computation retains the whole positive shift axis.

## 211. The exact zero fiber, including singular source and reference

For fixed $P,Q$ define the ordinary return

$$
\Phi(A)=\sqrt A\,(Q^{-1/2}PQ^{-1/2}\otimes I_K)\sqrt A.
\tag{211.1}
$$

Let $\mathcal F_{P,Q}$ be the densities $A$ with marginal $Q$ for which $\operatorname{Tr}_K\Phi(A)=P$ and $D(\Phi(A)\Vert A)=D(P\Vert Q)$. This is the ordinary sufficient-reference fiber used in §§203–205. Its equality characterization is the known Petz theorem; the retained-qubit classification of §205 reuses the known sufficient-experiment structure associated with Petz and Koashi–Imoto. These inherited classifications are not claimed as new results of this batch.

**Theorem 211.1 (Exact zero fiber of the spectral observable).** For any positive reference density $T$ of marginal $Q$,

$$
d_S(T)=0\quad\Longleftrightarrow\quad T\in\mathcal F_{P,Q}.
\tag{211.2}
$$

For every joint Hermitian $Z$,

$$
\inf_{A\in\mathcal F_{P,Q}}d_S(Z-A)=d_S(Z).
\tag{211.3}
$$

Consequently (210.6) is a weighted seminorm distance-to-fiber estimate. Neither (211.2) nor (211.3) asserts ordinary trace-norm proximity to that fiber.

*Proof.* If $A\in\mathcal F_{P,Q}$, its actual source $\Phi(A)$ has zero loss. Equation (209.3) makes its full residual vanish at every positive shift, hence $d_S(A)=0$. The fiber is nonempty: $Q\otimes\tau$ belongs to it for any environmental density $\tau$. The triangle inequality for a seminorm now gives $d_S(Z-A)=d_S(Z)$ for every such $A$, proving (211.3).

Conversely suppose $T\ge0$ has marginal $Q$ and $d_S(T)=0$. The unique minimizing $X$ in (210.5) has residual zero almost everywhere. Continuity on $u>0$ makes it zero everywhere. Taking $u\downarrow0$ in (209.2) and in this residual identity gives $X=T(Q^{-1}P\otimes I)$.

Write, with identities on $K$ implicit,

$$
B'=Q^{-1/2}TQ^{-1/2},\qquad L=Q^{-1/2}PQ^{-1/2},\qquad
Q^{-1/2}XQ^{-1/2}=B'L.
\tag{211.4}
$$

Both $B'$ and $L$ are positive. The Hermiticity of $X$ makes $B'L$ Hermitian, so $B'L=LB'\ge0$. Hence $X\ge0$. Also $\operatorname{Tr}_KX=QQ^{-1}P=P$ and $\operatorname{Tr}X=1$. Commutation implies $\ker B'\subseteq\ker(B'L)$. Congruence by the same invertible retained $Q^{1/2}$ preserves this kernel inclusion, giving $\operatorname{supp}X\subseteq\operatorname{supp}T$.

Thus $(X,T)$ is an actual supported positive pair with the correct marginals, even when $P$ or $T$ is singular. Its full residual is zero, so (209.3) gives zero entropy loss. The supported Petz equality theorem identifies $X=\Phi(T)$, proving $T\in\mathcal F_{P,Q}$. $\square$

**Corollary 211.2 (Retained-qubit linear kernels).** For a retained qubit,

$$
\ker S_{P,Q}=
\begin{cases}
\operatorname{Herm}(R),&P=Q,\\
\text{the real diagonal retained algebra in the common eigenbasis},&[P,Q]=0,\ P\ne Q,\\
\mathbb RQ,&[P,Q]\ne0.
\end{cases}
\tag{211.5}
$$

*Proof.* For $P=Q$, $K_u=I/(1+u)$, and the source choice $X=Z$ makes (210.5) zero for every retained Hermitian $Z$. For the other cases the reverse inclusions follow by applying the families of Theorem 205.1, or by direct substitution in the residual.

To prove these are the full linear kernels, take $Z\in\ker S_{P,Q}$ and its minimizing coefficient $X_Z\in V_P$. Introduce one environmental sign qubit and the pair

$$
T_t=Q\otimes I_2/2+tZ\otimes Z_K,\qquad
\rho_t=P\otimes I_2/2+tX_Z\otimes Z_K.
\tag{211.6}
$$

For sufficiently small $|t|$ both are positive densities with retained margins $Q,P$; positivity of the source is taken on $\Pi_P\otimes\mathbb C^2$. Their full residual vanishes. Theorem 211.1 and the known classification in Theorem 205.1 force $Z$ to be diagonal in the commuting unequal case, and proportional to $Q$ in the noncommuting case. This perturbation argument also covers singular $P$. It transfers the known nonlinear fiber classification to the full linear kernel, rather than asserting the classification as a new contribution. $\square$

**Corollary 211.3 (Audited common-source quadratic budget).** In the physical block setup (201.1), assume matched probabilities $\alpha_j=\beta_j$ and a common retained source $\operatorname{Tr}_K\rho_j=P$ for every label. Use the single $S_{P,Q}$ of §210. Then

$$
\sum_j\beta_jd_S(T_j)^2\le\Delta,\qquad
\sum_j\beta_jd_S(T_j)\le\sqrt\Delta.
\tag{211.7}
$$

*Proof.* Under these hypotheses the true physical loss is exactly $\sum_j\beta_j[D(\rho_j\Vert T_j)-D(P\Vert Q)]$. Apply (210.6) blockwise, then Cauchy–Schwarz. All blocks use the same retained observable. Using different observables $S_{p_j,Q}$ would not prove this common-observable budget. $\square$

## 212. A closed commuting formula and rare-source amplification

**Proposition 212.1 (Two equal transverse eigenvalues).** Let $P=\operatorname{diag}(p,w)$ and $Q=\operatorname{diag}(a,b)$ with $p+w=a+b=1$ and all entries positive. Put $x=a/p$, $y=b/w$, and

$$
I(x,y)=\int_0^\infty\frac{du}{(1+u)(x+u)(y+u)},\qquad
f(x)=\frac{\log x}{x-1},\quad f(1)=1.
\tag{212.1}
$$

Then

$$
I(x,y)=\frac{f(x)-f(y)}{y-x},\qquad
I(x,x)=-f'(x),\qquad I(1,1)=\frac12.
\tag{212.2}
$$

On each normalized Hermitian Pauli direction $X_R/\sqrt2$, $Y_R/\sqrt2$, the eigenvalue of $S_{P,Q}$ is

$$
s(x,y)=\frac12\left[
I(x,x)+I(y,y)-
\frac{(x+y)^2 I(x,y)^2}{x^2I(x,x)+y^2I(y,y)}
\right].
\tag{212.3}
$$

Both diagonal eigenvalues are zero. Moreover $s(x,y)>0$ if $x\ne y$, while $s(x,x)=0$. For fixed $p,w>0$, as $b\downarrow0$ and $a=1-b$,

$$
s(a/p,b/w)\sim\frac{w}{2b}.
\tag{212.4}
$$

*Proof.* Partial fractions give (212.2), with repeated-pole values obtained by continuity. In the common eigenbasis $K_u=\operatorname{diag}((x+u)^{-1},(y+u)^{-1})$. The off-diagonal residual coefficients for Hermitian $X,T$ are

$$
(E_u)_{01}=\frac{xX_{01}}{x+u}-\frac{T_{01}}{y+u},\qquad
(E_u)_{10}=\frac{y\overline{X_{01}}}{y+u}-\frac{\overline{T_{01}}}{x+u}.
\tag{212.5}
$$

Their integrated squared sum has source coefficient $x^2I(x,x)+y^2I(y,y)$, cross coefficient $(x+y)I(x,y)$, and reference coefficient $I(x,x)+I(y,y)$. Eliminate the complex scalar $X_{01}$ and use $|T_{01}|^2=1/2$ for a normalized Pauli direction. This gives (212.3). The residual vanishes identically for a nonzero off-diagonal coefficient only when $x=y$, proving strict positivity otherwise. Diagonal reference coefficients have zero residual by taking $X_{ii}=T_{ii}/x_i$.

For the last assertion $y=b/w\downarrow0$ and $x\to1/p>0$. One has $I(y,y)\sim1/y$, $I(x,y)=O(\log(1/y))$, and $I(x,x)$ tends to a positive number. The denominator in the subtracted term in (212.3) stays bounded away from zero. Its subtraction is therefore $O(\log(1/y)^2)=o(1/y)$, yielding $s(x,y)\sim1/(2y)=w/(2b)$. $\square$

This is retained spectral amplification of a rare reference coordinate relative to a fixed positive source weight. It explains a quantitative feature of the all-shift observable; it is not a substitute for its noncommuting construction.

## 213. A physical obstruction to a finite fixed-shift Hessian bridge

Define $S_4$ and $d_4$ by replacing each integral in (210.3) with the unweighted sum at $u=1,2,3,4$. Thus

$$
d_4(T)^2=\min_{X=X^*,\ X=\Pi_PX\Pi_P}
\sum_{s=1}^4\|X-TK_s-sK_sX\|_2^2,
\tag{213.1}
$$

with the supported tensor extension understood on the physical space.

**Lemma 213.1 (The finite-shift distance is genuinely entropy controlled).** For retained qubits $d_4$ has the same linear kernel as $d_S$, and

$$
d_4(T)\le\sqrt{131072/3}\,\sqrt\Delta
\tag{213.2}
$$

for every physical pair in (209.1).

*Proof.* There are at most four active retained ratios. On the supported-source space multiplication of the residual by the active-pole denominator gives a polynomial of degree at most three; its highest coefficient cancels because $\Pi_PX=X$. Thus residual vanishing at four distinct shifts implies vanishing at all shifts. This proves equality of the kernels, also when fewer active poles occur.

Let $G(s)=\langle E_s,\mathcal L_s^\dagger E_s\rangle$. Theorem 180.1, including both compression terms as in §209, gives $G(s)\le(4m^2 4^m/(3s))\Delta\le(16384/(3s))\Delta$ for $m\le4$. Since $\|E_s\|_2^2\le(1+s)G(s)$, and the actual source is admissible in (213.1),

$$
d_4(T)^2\le\frac{16384}{3}\sum_{s=1}^4\frac{1+s}{s}\,\Delta
\le\frac{131072}{3}\Delta.
\tag{213.3}
$$

This proves the stated, deliberately nonoptimal coefficient. $\square$

**Proposition 213.2 (Failure under support collapse and vanishing actual loss).** No spectrum-independent constant can make

$$
\|W_b\|_1\le C u\sum_{j\in b}\lambda_jd_4(T_j)
\tag{213.4}
$$

hold for all physical relative-radius-$u$ cells, with $W_b$ the actual ordinary benchmark drift of (201.3). This fails for faithful, near-commuting retained pairs and faithful physical states in a uniform relative chart, including sequences with $\Delta\downarrow0$.

*Proof.* Use Pauli matrices $X_R,Z_K$ on retained and environmental qubits. Fix $p,w>0$, $p+w=1$, and for small $q>0$ put

$$
\begin{gathered}
b=q,\quad a=1-q,\quad Q_q=\operatorname{diag}(a,b),\quad
P_q=\operatorname{diag}(p,w)+(q^4/2)X_R,\\
B=Q_q\otimes I_2/2,\qquad H=(\sqrt{ab}/2)X_R\otimes Z_K,\\
T_\pm=B\pm tH,\qquad \beta_\pm=\alpha_\pm=1/2,\qquad
\rho_\pm=P_q\otimes I_2/2,\qquad 0<t<1/2.
\end{gathered}
\tag{213.5}
$$

The actual channel traces out both the environment and the label. These are faithful densities with retained margins $Q_q,P_q$; $\operatorname{Tr}_KH=\operatorname{Tr}_RH=0$, $|H|_B=1$, and $(1-t)B\le T_\pm\le(1+t)B$. The cell mean is $S_b=B$, with relative radius $u=t$. Its product anchor is the actual sufficient reference $B$. The retained pair is noncommuting for small $q$, with commutator $O(q^4)$, and its physical reference minima collapse.

The product $B$ lies in the zero fiber of both seminorms. The mixed-basis formula (210.7) gives $\|K_s\|\le\|K_s\|_2\le\sqrt2/s$. Choosing zero source coefficient for $H$ in (213.1) therefore yields

$$
d_4(T_\pm)=t d_4(H)
\le t\left(2\sum_{s=1}^4s^{-2}\right)^{1/2}\|H\|_2
=O(t\sqrt q).
\tag{213.6}
$$

Let $P_0=\operatorname{diag}(p,w)$. In an environmental sign block the reference is $\frac12\begin{pmatrix}a&\pm t\sqrt{ab}\\\pm t\sqrt{ab}&b\end{pmatrix}$. For a positive $2$ by $2$ matrix $M$ use $\sqrt M=(M+\sqrt{\det M}I)/\sqrt{\operatorname{Tr}M+2\sqrt{\det M}}$. Multiplication by $\operatorname{diag}(p/a,w/b)$ between the two roots, and cancellation of the sign-odd terms, gives exactly

$$
\left\|\frac{\Phi_{P_0}(T_+)+\Phi_{P_0}(T_-)}2-P_0\otimes I_2/2\right\|_1
=\frac{2t^2|a-p|}{1+2\sqrt{ab}\sqrt{1-t^2}}.
\tag{213.7}
$$

The notation $\Phi_{P_0}$ specifies the fixed source in (211.1). For the actual $P_q$, the extra off-diagonal source contributes only off-diagonal retained entries to this drift. Pairing the drift with $Z_R\otimes I_K$ therefore retains the magnitude in (213.7). Since that observable has operator norm one,

$$
\|W_b(P_q)\|_1\ge\frac{2t^2|a-p|}{1+2\sqrt{ab}\sqrt{1-t^2}}.
\tag{213.8}
$$

Here the truly recomputed cell return is $\Phi_{P_q}(S_b)=\Phi_{P_q}(B)=P_q\otimes I_2/2$. It has not been replaced by the grouped un-recomputed return. The left side of (213.4) is of order $t^2$, while its proposed right side is $O(t^2\sqrt q)$.

To see this at vanishing actual loss, take $t=q$. Set $D=\operatorname{diag}(a,b)$ and $J_0=\sqrt{ab}X_R$. Environmental sign cancellation removes the off-diagonal $P_q$ term from the logarithmic trace. The ordered resolvent remainder for $\log(D\pm tJ_0)$ gives

$$
\frac{t^2 E_q}{1+t}\le\Delta_q\le\frac{t^2 E_q}{1-t},\qquad
E_q=ab\int_0^\infty\left[
\frac{p}{(a+v)^2(b+v)}+
\frac{w}{(b+v)^2(a+v)}\right]dv.
\tag{213.9}
$$

For completeness, use $R_v=(D+vI)^{-1}$ and $A_{\pm,v}=D\pm tJ_0+vI$. The exact expansion
$A_{\pm,v}^{-1}=R_v\mp tR_vJ_0R_v+t^2R_vJ_0A_{\pm,v}^{-1}J_0R_v$
has a positive quadratic remainder. Since $(1-t)(D+vI)\le A_{\pm,v}\le(1+t)(D+vI)$, its middle inverse is between $R_v/(1+t)$ and $R_v/(1-t)$. Integrating and tracing with $P_0$ proves (213.9).

The $p$ contribution to $E_q$ is $O(b\log(1/b))$. In the $w$ contribution substitute $v=bz$: it becomes
$aw\int_0^\infty[(1+z)^2(a+bz)]^{-1}dz\to w$
by domination by $w(1+z)^{-2}$. Hence $\Delta_q\sim wq^2$. By (213.8), $\|W_b\|_1\ge(2w+o(1))q^2$, whereas (213.4) would give $O(q^{5/2})$. This refutes that bridge using the actual physical loss. $\square$

The same computation at the commuting source $P_0$ gives

$$
\|D^2\Phi_{P_0}(B)[H,H]\|_1=
\frac{4|a-p|}{1+2\sqrt{ab}}\longrightarrow4w,
\qquad d_4(H)=O(\sqrt q).
\tag{213.10}
$$

In contrast the all-shift metric corrects this particular deficiency: $\|H\|_2^2=ab$, so (212.3)–(212.4) give

$$
d_{S_{P_0,Q_q}}(H)^2=ab\,s(a/p,b/w)\longrightarrow w/2.
\tag{213.11}
$$

This obstruction concerns (213.4), not physical grouping impossibility. Two singleton cells decode exactly, and a scale $u\sqrt\Delta$ is compatible with (213.8).

## 214. A separate obstruction to the one-factor all-shift mixed Hessian

**Proposition 214.1 (Failure near a commuting retained pair without spectral collapse).** A constant uniform near commuting retained pairs cannot satisfy

$$
\|D^2\Phi(B)[H,J]\|_1\le C|J|_B d_{S_{P,Q}}(H)
\tag{214.1}
$$

for arbitrary physical zero-marginal directions $H,J$, even with a fixed well-conditioned $Q$ and a fixed faithful product $B$.

*Proof.* Set

$$
\begin{gathered}
Q=\operatorname{diag}(2/3,1/3),\qquad P_e=I_2/2+(e/2)X_R,\qquad B=Q\otimes I_2/2,\\
h=1/12,\qquad j=\sqrt2/6,\qquad
H=hZ_R\otimes Z_K,\qquad J=jX_R\otimes Z_K.
\end{gathered}
\tag{214.2}
$$

Both directions have zero retained marginal; $\operatorname{Tr}_RH=0$, $|H|_B=1/2$, and $|J|_B=1$. Thus $H$ is also in the complement of the product-anchor assignment $T\mapsto Q\otimes\operatorname{Tr}_RT$. For $e\ne0$ the sufficient fiber is the product family, whereas at $e=0$ the diagonal direction $H$ belongs to the larger commuting fiber.

For $e$ in a small fixed neighborhood of zero, $P_e$ and $Q$ are uniformly faithful. Formula (210.7) supplies a common integrable majorant for all Gram entries; dominated convergence and invertibility of $\mathsf A$ imply continuity of $S_{P_e,Q}$. Corollary 211.2 therefore gives

$$
d_{S_{P_e,Q}}(H)\longrightarrow0.
\tag{214.3}
$$

The actual mixed Hessian has a nonzero limit. Write $a=2/3$, $b=1/3$, $l_0=(1/2)/a=3/4$, $l_1=(1/2)/b=3/2$. In a single environmental block, root differentiation at $D=\operatorname{diag}(a,b)$ solves $\sqrt D\,U_H+U_H\sqrt D=H$ and the analogous equation for $J$; the mixed derivative solves the equation with right side $-U_HU_J-U_JU_H$. The physical block $B=D/2$ and both environmental signs yield the off-diagonal coefficient

$$
\frac{jh(l_0-l_1)}{\sqrt{ab}(\sqrt a+\sqrt b)^2}
=-\frac1{32(1+2\sqrt2/3)}.
\tag{214.4}
$$

There are two identical Hermitian $2$ by $2$ off-diagonal blocks. Their full trace norms sum to

$$
\|D^2\Phi_{P_0}(B)[H,J]\|_1
=\frac1{8(1+2\sqrt2/3)}>0.
\tag{214.5}
$$

The ordinary benchmark is linear in $P_e$ and smooth in the reference near $B$. Its mixed Hessian is therefore continuous in $e$, so its norm stays bounded below for small nonzero $e$. Combining this with (214.3) contradicts (214.1). $\square$

This failure has a different cause from §213: a direction becomes a sufficient-fiber tangent at commutation while its mixed curvature with another visible direction stays nonzero. It blocks a mechanical replacement of the displacement factor in (203.3) by $d_S$. It does not refute a diagonal Hessian estimate or the Jensen drift of actual cells.

## 215. An open diagonal Hessian inequality and its conditional physical grouping reduction

Keep fixed physical dimension $d$, constants $0<c\le C<\infty$, a reference density $B$ of marginal $Q$, and the common relative chart $cB\le T\le CB$ on $E=\operatorname{supp}B$. All reference densities in this section have marginal $Q$. Let $J=J^*$ be supported on $E$ with $\operatorname{Tr}_KJ=0$, and write $|J|_B=\|B^{-1/2}JB^{-1/2}\|$ using the supported inverse. The map $\Phi$ and the observable $S_{P,Q}$ use the same fixed retained $P,Q$ throughout a cell and its paths.

**Open inequality 215.1 (Diagonal Hessian bridge).** The proposed estimate is

$$
\boxed{
\|D^2\Phi(T)[J,J]\|_1\le K_{d,c,C}
\left(|J|_B d_S(J)+|J|_B^2d_S(T)\right).
}
\tag{215.1}
$$

It remains unproved. The desired constant is uniform in faithful $Q$, in $P$ at least in a faithful neighborhood of commuting pairs, and in all positive spectra of $B,T$. Lemma 203.1 and Theorem 210.1 do not prove it. The second term allows the base point itself to be transverse. Proposition 214.1 concerns independently chosen directions and therefore does not disprove (215.1).

**Proposition 215.2 (Conditional common-source actual-drift bound).** Assume (215.1). Take precisely the matched-weight, common-retained-source data of Corollary 211.3, with all $T_j$ in the above chart. For an occupied cell use the normalized probabilities and actual mean

$$
\beta_b=\sum_{j\in b}\beta_j,\qquad
\lambda_j=\beta_j/\beta_b,\qquad S_b=\sum_{j\in b}\lambda_jT_j,\qquad
D_j=T_j-S_b,\qquad \max_{j\in b}|D_j|_B\le r.
\tag{215.2}
$$

The actual recomputed ordinary benchmark is $\widehat Y_b=\Phi(S_b)$, and the normalized drift is $W_b=\sum_{j\in b}\lambda_j\Phi(T_j)-\Phi(S_b)$. Then

$$
\begin{aligned}
\|W_b\|_1\le K_{d,c,C}\left[
\left(\frac r2+\frac{r^2}{6}\right)\sum_{j\in b}\lambda_jd_S(D_j)
+\frac{r^2}{2}d_S(S_b)\right],
\end{aligned}
\tag{215.3}
$$

and

$$
\sum_b\beta_b\|W_b\|_1\le
K_{d,c,C}\left(\frac r2+\frac{2r^2}{3}\right)\sqrt\Delta.
\tag{215.4}
$$

These are conditional conclusions in the stated common relative chart and common-source scope.

*Proof.* Every path point $S_b+tD_j$ stays in the chart. Taylor's formula with integral remainder and $\sum_j\lambda_jD_j=0$ gives the exact physical identity

$$
W_b=\sum_{j\in b}\lambda_j\int_0^1(1-t)
D^2\Phi(S_b+tD_j)[D_j,D_j],dt.
\tag{215.5}
$$

The first derivative cancels at the actual mean $S_b$; no anchor has replaced that mean. By the seminorm triangle inequality,
$d_S(S_b+tD_j)\le d_S(S_b)+td_S(D_j)$.
Apply the assumed (215.1), $|D_j|_B\le r$, and
$\int_0^1(1-t)dt=1/2$, $\int_0^1t(1-t)dt=1/6$.
This yields (215.3).

Because $d_S$ is induced by a positive quadratic form and the cell mean is its actual probability mean,

$$
\sum_{j\in b}\lambda_jd_S(D_j)^2+d_S(S_b)^2
=\sum_{j\in b}\lambda_jd_S(T_j)^2.
\tag{215.6}
$$

Cauchy–Schwarz with the actual probabilities $\beta_b\lambda_j$ and $\beta_b$, followed by (211.7), bounds each of $\sum_b\beta_b\sum_j\lambda_jd_S(D_j)$ and $\sum_b\beta_bd_S(S_b)$ by $\sqrt\Delta$. Insert these in (215.3); the quadratic coefficient is $1/6+1/2=2/3$. This proves (215.4). $\square$

In fixed dimension the relative chart is bounded in its relative operator coordinates. Finite relative nets give bounded cell counts and arbitrarily small $r$, with constants depending on $d,c,C,r$. Refining by the signed physical residual partition of Lemma 201.2 preserves the radius bound. Conditional on (215.1), (215.4) then controls the actual second-order benchmark drift in Lemma 201.1; Lemma 193.3 controls the conjugation term at order $r\sqrt\Delta$, and the residual partition controls its signed residual term. This is the route to physical grouping in that chart, not a completed grouping theorem.

The audited deduction above assumes matched source/reference probabilities and the same retained source $P$ in every block. It neither substitutes $p_j$ for $P$ nor infers a common-observable budget from the signed residual estimate alone. It makes no unconditional heterogeneous-source grouping claim, no assertion outside a common chart, and no tensor squared-error tail assertion.

## 216. Provenance, independent audit and formalization scope

The input is the owner's ordinary mathematical proof `proof.txt`, dated 2026-12-04, and the independent Pro audit `oracle-audit.txt`, with receipt task `e0851912-6721-4b69-bf50-c4cbea056f2d`, observed model `gpt_6_pro` and effort `pro`. The audit returned PASS for the supported identity, spectral construction, coefficient-one estimate, exact zero fiber, commuting formula and both physical obstructions, and explicitly left the diagonal Hessian estimate open. Its upstream-normalization qualification is addressed here by reading the full three-term Theorem 180.1 and matching both compression terms in (209.5)–(209.6).

The audit request snapshot and the current proof file differ: the latter adds a likelihood-normalized heterogeneous common-observable budget and its further conditional consequence after the audited common-source version. This publication retains the audited matched-weight common-$P$ grouping reduction of §215. It does not represent the later extension as Pro-audited or silently expand this batch's grouping scope. The core supported identity and spectral theorems do not require a common-source block hypothesis.

The production context is the persistent proof workspace, followed by the source repository's `theory-volume-template` and `codex-theory-ingest` skills. The finite-matrix replay in `verify.py` and its `verification.json` corroborate supported and singular examples, the commuting eigenvalue, actual loss and benchmark drift, and the mixed-Hessian limit. Numerical replay supplies checks, not the proofs of the uniform assertions.

Petz equality and the Petz/Koashi–Imoto sufficient-experiment classification are inherited literature results, reused through Theorem 180.1 and §205. The repository-derived additions are the retained all-shift Schur complement, its source-elimination identity and quantitative entropy control, the explicit commuting transverse weight, and the two bridge obstructions. No external priority claim is made. Neither ordinary review nor a source-ledger record asserts Lean verification, frozen coverage, or official formal acceptance.

Formalization may register the proved statements in §§209–214 and the explicitly conditional Proposition 215.2. Open inequality 215.1 must remain outstanding; it is not a proved bridge or an admission criterion for publishing the completed results. This batch claims no general grouping impossibility, no strict score-above-six seed and no sharp-six theorem. Further Hessian research is independent of the completed spectral theory contribution.

## 追加锚（本行以下为增补区）

## 217. Correction: a same-direction counterexample to the diagonal spectral Hessian bridge

This batch continues §§209–216 at source revision a8c53038192a22997cc00fc18f41615553358ccb. Proposition 217.1 disproves the proposed diagonal Hessian inequality (215.1), and Proposition 218.1 disproves the intermediate spectral-seminorm Jensen estimate (215.3). The true-loss drift inequality (215.4) is not refuted: its conditional derivation has lost its premise, but its conclusion remains a separate question. Section 219 gives an explicit faithful noncommuting counterexample. Sections 220–224 replace the unsuccessful spectral bridge by an environmental block-weighted seminorm and prove actual physical grouping for commuting aggregate retained states and common paired two-by-two reference blocks. All earlier manuscript bytes, including historical open statements, remain unchanged.

Throughout this batch logarithms are natural, $\|\cdot\|_1$ is the full trace norm, and $\|\cdot\|_2$ is the Hilbert–Schmidt norm. Retained operators in physical products are tensored with the environmental identity. The ordinary benchmark is always

$$
L=Q^{-1/2}PQ^{-1/2}\otimes I_K,\qquad \Phi(T)=\sqrt T L\sqrt T.
\tag{217.1}
$$

The actual retained $P,Q$, and therefore $L$ and the all-positive-shift observable $S_{P,Q}$ of §210, stay fixed when differentiating or grouping a given experiment.

**Proposition 217.1 (Failure of (215.1) in dimension four).** There are faithful commuting retained densities, faithful same-$Q$ references in the fixed chart $\frac12B\le T\le\frac32B$, and Hermitian same-$Q$ directions $J$, with

$$
|J|_B=1,\qquad d_S(B)=0,\qquad d_S(J)\sim\frac{\sqrt b}{2},\qquad
\|D^2\Phi(B)[J,J]\|_1\longrightarrow\frac14\quad(b\downarrow0).
\tag{217.2}
$$

Consequently no constant $K_{4,1/2,3/2}$ as in (215.1) exists, even with the fixed faithful source marginal $P=I_2/2$.

*Proof.* Let $R=K=\mathbb C^2$, $0<b<1/4$, and set $a=1-b$, $z=b/2$, $A=a-z$, $Q=\operatorname{diag}(a,b)$ and $P=I_2/2$. In environmental block order define

$$
B=(zI_2)\oplus\operatorname{diag}(A,z),\qquad
J=(zX)\oplus(-zX),\qquad X=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\tag{217.3}
$$

This is only a permutation of physical tensor coordinates: in the usual order $(00,01,10,11)$, $B=\operatorname{diag}(z,A,z,z)$, $J_{02}=J_{20}=z$, and $J_{13}=J_{31}=-z$. Thus $\operatorname{Tr}B=1$, $\operatorname{Tr}_KB=Q$ and $\operatorname{Tr}_KJ=0$. The two relative direction blocks are $X$ and $-\sqrt{z/A}X$, so $|J|_B=1$. The two-sided physical path $T_t=B+tJ$, $|t|\le1/2$, has the stated relative order and is faithful.

Write $l_0=1/(2a)$, $l_1=1/(2b)$ and $k=l_1-l_0>0$. The faithful physical density

$$
r_B=\Phi(B)=
\operatorname{diag}\!\left(\frac z{2a},\frac z{2b}\right)
\oplus\operatorname{diag}\!\left(\frac A{2a},\frac z{2b}\right)
\tag{217.4}
$$

has marginal $P$. Direct diagonal evaluation gives $D(r_B\Vert B)=D(P\Vert Q)$; hence $d_S(B)=0$ by §211. For completeness, put

$$
\begin{aligned}
I(x,y)&=\int_0^\infty\frac{du}{(1+u)(x+u)(y+u)},\\
s(x,y)&=\frac12\left[I(x,x)+I(y,y)
-\frac{(x+y)^2I(x,y)^2}{x^2I(x,x)+y^2I(y,y)}\right].
\end{aligned}
\tag{217.5}
$$

By Proposition 212.1 this is the transverse eigenvalue in the normalized retained Pauli directions. The retained flip coefficient of $J=zX\otimes\operatorname{diag}(1,-1)$ has squared environmental Hilbert–Schmidt norm $4z^2=b^2$. Thus

$$
d_S(J)^2=b^2s(2a,2b)\sim b/4.
\tag{217.6}
$$

This uses the all-shift observable itself. Indeed $I(y,y)\sim1/y$, $I(x,y)=O(\log(1/y))$ as $y\downarrow0$, $x\to2$, and the subtracted term in (217.5) is only $O(\log(1/y)^2)$.

For $D=\operatorname{diag}(u,v)$, $H=hX$ and diagonal $L=\operatorname{diag}(l_0,l_1)$, the square-root Sylvester equations give

$$
\begin{gathered}
U=D\sqrt D[H]=gX,\quad
V=D^2\sqrt D[H,H]=-g^2\operatorname{diag}(u^{-1/2},v^{-1/2}),\quad
g=\frac h{\sqrt u+\sqrt v},\\
D^2\Phi(D)[H,H]
=VL\sqrt D+\sqrt DLV+2ULU
=2g^2(l_1-l_0)\operatorname{diag}(1,-1).
\end{gathered}
\tag{217.7}
$$

Both environmental blocks therefore give the exact full trace norm

$$
\|D^2\Phi(B)[J,J]\|_1
=4z^2k\left[\frac1{4z}+\frac1{(\sqrt A+\sqrt z)^2}\right]
=\frac{a-b}{4a}\left[1+\frac{2b}{(\sqrt A+\sqrt{b/2})^2}\right]
\longrightarrow\frac14.
\tag{217.8}
$$

The first block alone has norm $zk=(a-b)/(4a)$. Distinct direct-sum blocks cannot cancel. Equations (217.6)–(217.8) contradict (215.1). $\square$

## 218. Actual two-label Jensen drift and the distinct true entropy loss

**Proposition 218.1 (Failure of (215.3), without refuting (215.4)).** Use (217.3), fix $0<h\le1/2$, and take $\alpha_\pm=\beta_\pm=1/2$, $\rho_\pm=r_B$, $T_\pm=B\pm hJ$. Their actual grouped reference is $B$, their retained pair is the same $P,Q$, and their recomputed ordinary drift satisfies

$$
\begin{aligned}
W&=\tfrac12[\Phi(T_+)+\Phi(T_-)]-\Phi(B),\\
\|W\|_1&=2kh^2z^2\left[
\frac1{2z+2z\sqrt{1-h^2}}+
\frac1{A+z+2\sqrt{Az-h^2z^2}}\right]
\longrightarrow \frac{1-\sqrt{1-h^2}}4>0.
\end{aligned}
\tag{218.1}
$$

Nevertheless $d_S(T_\pm)=d_S(T_\pm-B)=h\,d_S(J)\to0$ and $d_S(B)=0$. With cell radius $r=h$, the right side of (215.3), divided by its proposed uniform constant, tends to zero. The actual entropy loss instead satisfies

$$
\Delta\longrightarrow-\frac18\log(1-h^2)>0.
\tag{218.2}
$$

*Proof.* For every positive two-by-two matrix $M$,

$$
\sqrt M=\frac{M+\sqrt{\det M}\,I}{\sqrt{\operatorname{Tr}M+2\sqrt{\det M}}}.
\tag{218.3}
$$

At a block $\operatorname{diag}(u,v)\pm hzX$, the roots have equal diagonal entries and opposite off-diagonal entries. Averaging their ordinary benchmarks cancels the off-diagonal entry. Since $(\sqrt M)^2=M$, its diagonal difference from $\operatorname{diag}(u,v)L$ is exactly $kh^2z^2\operatorname{diag}(1,-1)/(u+v+2\sqrt{uv-h^2z^2})$. This proves (218.1). The seminorm identities follow from linearity and $d_S(B)=0$; the relevant right side is $(h^2/2+h^3/6)d_S(J)$.

Sufficiency at $B$ gives the true physical loss

$$
\Delta=\operatorname{Tr}r_B\left[\log B-\tfrac12(\log T_++\log T_-)\right].
\tag{218.4}
$$

In the scalar block this is exactly $-\log(1-h^2)/(8a)$, since $\operatorname{Tr}(r_B)_0=1/(4a)$. In the other block put $D_v=\operatorname{diag}(A+v,z+v)$ and $K_v=hzX/\sqrt{(A+v)(z+v)}$. The averaged resolvent difference in the logarithm integral is $D_v^{-1/2}K_v^2(I-K_v^2)^{-1}D_v^{-1/2}$. It is positive and $\|K_v\|\le h$. Its integrated trace against $(r_B)_1$ is at most

$$
\frac{h^2z^2}{1-h^2}\,\frac{\operatorname{Tr}(r_B)_1}{Az}=O(b)
$$

for fixed $h$. Each of $\int_0^\infty(A+v)^{-2}(z+v)^{-1}dv$ and its reverse is at most $1/(Az)$, by bounding its linear denominator at zero. This proves (218.2). After $b\downarrow0$ and then $h\downarrow0$, drift and loss are both asymptotic to $h^2/8$, and

$$
\frac{\|W\|_1}{h\sqrt\Delta}\longrightarrow\frac1{2\sqrt2}.
\tag{218.5}
$$

Thus the counterexample destroys the $d_S$ route through (215.1) and (215.3), but supplies no contradiction to the standalone true-loss estimate (215.4). $\square$

## 219. An exact faithful noncommuting variant with explicit bounds

**Proposition 219.1 (The base-point term cannot rescue (215.1)).** Keep exactly $B,J,Q$ from (217.3), and set

$$
P_e=\tfrac12I+\tfrac e2X,\qquad e=b^2,\qquad
\rho_e=r_B+\tfrac e4 X\otimes I_K.
\tag{219.1}
$$

Every $P_e,\rho_e,B,T_t$ is faithful, $\operatorname{Tr}_K\rho_e=P_e$, and $[P_e,Q]\ne0$. For the actual all-shift seminorm $d_e$ defined by $P_e,Q$,

$$
|J|_B=1,\quad d_e(J)\le4\sqrt b,\quad d_e(B)\le8b^{3/2},\quad
\|D^2\Phi_e(B)[J,J]\|_1\ge\frac{a-b}{4a}\ge\frac16.
\tag{219.2}
$$

In particular $|J|_Bd_e(J)+|J|_B^2d_e(B)\le6\sqrt b$. Any proposed constant $K>0$ in (215.1) is contradicted by $0<b<\min\{1/4,1/(1296K^2)\}$.

*Proof.* The least eigenvalue of $P_e$ is $(1-e)/2>1/4$, and $\|[P_e,Q]\|_1=e(a-b)>0$. The least eigenvalue of $r_B$ is $b/(4a)>b^2/4=\|(e/4)X\otimes I_K\|$. Thus $\rho_e$ is a faithful density with the stated marginal and is supported by every faithful $T_t$.

The exact source-elimination formula (210.5), since $P_e$ is faithful, is

$$
d_e(Z)^2=\min_{Y=Y^*}\int_0^\infty
\|Y-ZK_e-uK_eY\|_2^2\,\frac{du}{1+u},\qquad
QK_e+uK_eP_e=P_e.
\tag{219.3}
$$

The retained Sylvester inverse has Hilbert–Schmidt operator norm at most $(b+u/4)^{-1}$. Since $\|P_e\|_2\le1$, $\|K_e\|\le\|K_e\|_2\le4/(b+u)$. Use $Y=0$ in (219.3), and $\|J\|_2=b$, to obtain

$$
d_e(J)^2\le16b^2\int_0^\infty
\frac{du}{(1+u)(b+u)^2}\le16b.
\tag{219.4}
$$

For the base point use the fixed physical $Y=r_B$. With $P_0=I/2$, its residual vanishes: $r_B-BK_0-uK_0r_B=0$. Subtract the retained Sylvester equations:

$$
Q(K_e-K_0)+u(K_e-K_0)P_e=(I-uK_0)(P_e-P_0).
$$

Now $I-uK_0=\operatorname{diag}(2a/(2a+u),2b/(2b+u))$, so $\|I-uK_0\|\le2/(1+u)$ and $\|P_e-P_0\|_2=e/\sqrt2$. Consequently

$$
\|K_e-K_0\|_2\le\frac{4\sqrt2\,e}{(1+u)(b+u)}.
$$

Tensoring a retained matrix with $I_K$ multiplies its Hilbert–Schmidt norm by $\sqrt2$. Since $\|B\|,\|r_B\|\le1$, the physical residual at $Y=r_B$ is at most $8e/(b+u)$. Hence

$$
d_e(B)^2\le64e^2\int_0^\infty
\frac{du}{(1+u)(b+u)^2}\le64e^2/b.
\tag{219.5}
$$

This includes the physical environmental factor. In the first scalar block the exact Hessian for arbitrary Hermitian $L$ is $(z/2)(XLX-L)$. The likelihood $L_e=Q^{-1/2}P_eQ^{-1/2}$ has unchanged diagonal entries; its real off-diagonal multiple of $X$ commutes with $X$ and contributes zero to this expression. That block retains the norm $(a-b)/(4a)$. The full Hessian is an environmental direct sum. Finally $4\sqrt b+8b^{3/2}\le6\sqrt b$ for $b<1/4$, proving the explicit threshold. No unquantified continuity argument or omission of the base-point term is used. $\square$

## 220. The physical paired-block class and its environmental weights

Use exactly the labelled physical experiment (201.1), with $R=\mathbb C^2$, $\dim K=n$, and $d=2n$. Thus $\beta_j>0$, $\alpha_j\ge0$, both vectors sum to one, and the actual global retained source is $P=\sum_j\alpha_j\operatorname{Tr}_K\rho_j$. Every positive-source conditional is supported by its reference; zero-source conditionals may be any supported density. Assume $Q>0$ and $[P,Q]=0$. Conditional source marginals need not agree, and their environmental entries may be coherent.

Choose a common diagonal retained basis and two fixed orthonormal bases $(u_i)_{i=1}^n$, $(v_i)_{i=1}^n$ of the original environment. Assume every reference $T_j$ preserves the mutually orthogonal spaces

$$
E_i=\operatorname{span}\{|0\rangle\otimes u_i,\ |1\rangle\otimes v_i\},
\quad B|_{E_i}=\operatorname{diag}(A_i,D_i),\quad cB\le T_j\le CB
\tag{220.1}
$$

for a density $B$ of marginal $Q$ and fixed $0<c\le C<\infty$. The supported inverse defining $|\cdot|_B$ acts on $E=\operatorname{supp}B$. Every reference, cell mean and interpolation has this common support. The physical marginal hypothesis is retained explicitly:

$$
\operatorname{Tr}_KT_j=Q,\qquad
\sum_i(T_j)_{0u_i,1v_i}\langle v_i,u_i\rangle=0.
\tag{220.2}
$$

The off-diagonal entry of the physical partial trace is exactly this complex sum; the diagonal entries are the sums of the two block diagonals. No retained-controlled change of the physical channel is made. The classical-environment case is $u_i=v_i$; the larger class permits coherent and entangled references.

For faithful $P=\operatorname{diag}(p,w)$, $Q=\operatorname{diag}(a,b)$, exchange retained coordinates if necessary so that $x=a/p\ge y=b/w$ and $k=1/y-1/x\ge0$. For singular $P$, use directly the ordering of the finite likelihoods $p/a,w/b$ and their difference $k$. Define

$$
m_i=\sqrt{\frac{D_i}{A_i+D_i}},\qquad
e_B(Z)^2=k^2\sum_i m_i^2|Z_{0u_i,1v_i}|^2.
\tag{220.3}
$$

An empty block contributes zero. If exactly one of $A_i,D_i$ vanishes, every supported off-diagonal entry vanishes, so that block also contributes zero. For $P=Q$, $k=0$, $\Phi(T)=T$ and all drift statements are immediate.

## 221. A block-weighted budget from the actual heterogeneous entropy loss

**Theorem 221.1 (Physical heterogeneous block budget).** In the class (220.1)–(220.2), put $\ell_j=\alpha_j/\beta_j$, $M_j=\max(1,\ell_j)$, and use the actual full loss $\Delta$ in (201.1). Then

$$
\begin{gathered}
c_*\sum_j\frac{\beta_j}{M_j}e_B(T_j)^2\le\Delta,\qquad
\sum_j\beta_je_B(T_j)\le\sqrt{2/c_*}\sqrt\Delta,\\
c_*=\frac{v_0}{9\max(C,2)},\qquad
v_0=\int_1^2\left(\frac1{1+t}-\log(3/2)\right)^2dt
=\frac16-\log(3/2)^2>0.
\end{gathered}
\tag{221.1}
$$

These constants are independent of positive spectral minima, the number of labels, the source conditionals and their weights. For matched weights $M_j=1$.

*Proof.* First let $P>0$. Apply (209.3) once to the original channel tracing out both label and environment, with the single aggregate retained $P,Q$. On label $j$ its residual and Sylvester operator scale as $\beta_jE_{j,u}$ and $\beta_jH_{j,u}$, where

$$
E_{j,u}=\ell_j\rho_j-T_jK_u-uK_u\ell_j\rho_j,\qquad
H_{j,u}=L_{T_j}+uR_{\ell_j\rho_j}.
$$

Thus $\Delta=\sum_j\beta_jg_j$, with $g_j=\int_0^\infty\langle E_{j,u},H_{j,u}^\dagger E_{j,u}\rangle_{\rm HS}du$. No conditional loss with a substituted retained marginal is used. Since $\rho_j$ is a density and $T_j\le CB$,
$0\le H_{j,u}\le G_{j,u}:=M_j(CL_B+uI)$.
For $u>0$, $G_{j,u}$ is positive definite on the full complex matrix space. The actual residual lies in $\operatorname{ran}H_{j,u}$ by (209.3), so the variational formula

$$
\langle E,H^\dagger E\rangle
=\sup_X\{2\operatorname{Re}\langle E,X\rangle-\langle X,HX\rangle\}
$$

gives $\langle E,H_{j,u}^\dagger E\rangle\ge\langle E,G_{j,u}^{-1}E\rangle$. This also covers singular sources and references without ordering pseudoinverses on different supports.

The paired vectors form an orthonormal basis of the physical space. Both $K_u$ and $L$ are scalar on each retained sector, and $B$ is diagonal in this basis. Thus $G_{j,u}^{-1}$ is diagonal on matrix entries. Retain only the entry from $|1\rangle\otimes v_i$ to $|0\rangle\otimes u_i$. For $X_0=\ell_j(\rho_j)_{0u_i,1v_i}$, $Z=(T_j)_{0u_i,1v_i}$, its exact residual is

$$
\frac{x}{x+u}\left[X_0-Z\left(\frac1x+\frac{ky}{y+u}\right)\right].
\tag{221.2}
$$

Its comparison denominator is $M_j(CA_i+u)$, belonging to the row coordinate. On $y\le u\le2y$, $x/(x+u)\ge1/3$. Substitute $u=yt$ and minimize over the one complex scalar $X_0$ throughout this interval. The mean of $(1+t)^{-1}$ is $\log(3/2)$, giving

$$
g_j\ge\sum_i\frac{v_0yk^2}{9M_j(CA_i+2y)}|Z|^2.
\tag{221.3}
$$

An arbitrary complex minimizer only decreases the functional; it does not replace the physical source by a fitted state. Since $\sum_iD_i=b=wy\le y$,

$$
\frac{y}{CA_i+2y}\ge
\frac1{\max(C,2)}\frac{y}{A_i+y}\ge
\frac1{\max(C,2)}\frac{D_i}{A_i+D_i}.
$$

The final comparison is $A_i(y-D_i)\ge0$. This proves the squared budget. Weighted Cauchy–Schwarz and $\sum_j\beta_jM_j=\sum_j\max(\alpha_j,\beta_j)=1+\operatorname{TV}(\alpha,\beta)\le2$ give the linear bound.

For singular $P$, mix the full source with the full reference:
$\rho_\varepsilon=(1-\varepsilon)\rho+\varepsilon\sigma$.
Then $\alpha_{\varepsilon,j}=(1-\varepsilon)\alpha_j+\varepsilon\beta_j$,
$\ell_{\varepsilon,j}=(1-\varepsilon)\ell_j+\varepsilon$, and
$\alpha_{\varepsilon,j}\rho_{\varepsilon,j}=(1-\varepsilon)\alpha_j\rho_j+\varepsilon\beta_jT_j$.
Its aggregate marginal is $P_\varepsilon=(1-\varepsilon)P+\varepsilon Q>0$. The ordered likelihood difference is $k_\varepsilon=(1-\varepsilon)k$, so the ordering is fixed and $e_{B,\varepsilon}=(1-\varepsilon)e_B$. The $M_{\varepsilon,j}$ converge, including at zero source weights. Entropy is continuous on the fixed finite reference support and $Q>0$. Passing to the limit proves (221.1). $\square$

## 222. Uniform ordinary-root Hessians in the paired-block seminorm

**Theorem 222.1 (Block-weighted diagonal Hessian).** There is a finite constant $C_1=C_1(c,C,n)$ such that every $T$ preserving the paired blocks with $cB\le T\le CB$ and every Hermitian $J$ preserving those blocks and supported on $E$ satisfy

$$
\|D^2\Phi(T)[J,J]\|_1
\le C_1\bigl(|J|_B e_B(J)+|J|_B^2e_B(T)\bigr).
\tag{222.1}
$$

Here $P,Q,B$ stay fixed. The within-class Hessian statement needs no condition $\operatorname{Tr}_KJ=0$, although physical cell directions satisfy it. The constant contains no positive spectral minimum.

*Proof.* In a full block put $A=A_i>0$, $D=D_i>0$, $S=A+D$, $m=\sqrt{D/S}$ and

$$
T_i=\begin{pmatrix}A\alpha&\sqrt{AD}\,z\\
\sqrt{AD}\,\overline z&D\beta\end{pmatrix},\qquad
J_i=\begin{pmatrix}A\alpha'&\sqrt{AD}\,z'\\
\sqrt{AD}\,\overline{z'}&D\beta'\end{pmatrix}.
$$

The normalized $T_i$ lies between $cI$ and $CI$, and its normalized direction has norm at most $j=|J|_B$, bounding each entry derivative by $j$. Set
$\delta=\sqrt{\alpha\beta-|z|^2}$, $Z=\sqrt{AD}z$ and $U=A\alpha+D\beta+2\sqrt{AD}\delta$.
Then $c\le\delta\le C$ and $c\le U/S\le2C$. Differentiating the quadratic determinant and its square root on $[c^2,C^2]$ bounds $\delta',\delta''$ by constants depending only on $c,C$ times $j,j^2$. The same bounds hold for $U/S$ and its reciprocal, since $\sqrt{AD}/S\le1/2$.

With $l_0=p/a$ and $L=l_0I+k\Pi_1$, subtract the affine terms $l_0T_i$ and $k\operatorname{diag}(0,D\beta)$ from $\Phi(T_i)$. Formula (218.3) gives the exact remainder

$$
k\begin{pmatrix}|Z|^2/U&ZR\\
\overline ZR&-|Z|^2/U\end{pmatrix},
\qquad R=\frac{D\beta+\sqrt{AD}\delta}{U}.
\tag{222.2}
$$

Both $D/S$ and $\sqrt{AD}/S$ are at most $m$, so $R,R',R''$ are bounded by constants times $m,mj,mj^2$. Since $Z$ is affine, $(ZR)''$ is bounded by a constant times $m(|Z'|j+|Z|j^2)$. Differentiating $|Z|^2/U$ bounds its second derivative by a constant times

$$
S^{-1}(|Z'|^2+|Z'||Z|j+|Z|^2j^2)
\le C_2m(|Z'|j+|Z|j^2),
$$

using $|Z'|/S\le mj$ and $|Z|/S\le Cm$. The two-by-two trace norm is at most twice the sum of the diagonal and off-diagonal magnitudes in (222.2). Sum over blocks and use $\sum_i km_i|Z_i'|\le\sqrt n\,e_B(J)$ and $\sum_i km_i|Z_i|\le\sqrt n\,e_B(T)$. Rank-zero and rank-one blocks have only affine supported contributions. This proves (222.1), also for singular $P$. $\square$

In (217.3), $m_0^2=1/2$ and the first block alone contributes $k^2z^2/2\to1/32$ to $e_B(J)^2$. This weight retains the environmental scale missed by $d_S$, while Theorem 221.1 controls it by the actual loss.

## 223. Actual deterministic physical grouping and strict-score transport

**Theorem 223.1 (Bounded-output grouping in the paired-block class).** Fix $d=2n$, $c,C$, $D_*>0$ and $a_*>0$. Every supported experiment (201.1) in the class (220.1)–(220.2), with $0\le\Delta\le D_*$, admits a deterministic encoder $M$ acting only on its original external label, with output label count bounded in terms of $d,c,C,D_*,a_*$ alone, whose actual completed ordinary reference decoder satisfies

$$
\|\rho-\mathcal D_\sigma M\rho\|_1\le a_*\sqrt\Delta,\qquad
0\le\Delta_T\le\Delta,\qquad \mathcal D_\sigma(Y_T)=Y.
\tag{223.1}
$$

The bound is independent of positive spectra, the input label count, heterogeneous source conditionals and their label weights. The fixed core dimension and common paired relative chart remain hypotheses.

*Proof.* We first make the physical dependencies explicit. Put $F_j=\ell_j\rho_j-Y_j$, $X_b=\sum_{j\in b}\alpha_j\rho_j$, and use the actual $\beta$-weighted quantities in (201.3). On the common support $E$, the decoder branch is $\sqrt{\lambda_j}V_j$, with $V_j=\sqrt{T_j}S_b^{-1/2}$. Direct multiplication gives

$$
\begin{gathered}
\sum_{j\in b}\lambda_jV_j^*V_j=I_E,\qquad
V_j\Phi(S_b)V_j^*=\Phi(T_j),\\
X_b=\beta_b\bigl(\Phi(S_b)+\bar F_b+W_b\bigr).
\end{gathered}
\tag{223.2}
$$

Completing by the usual reset outside the reference support makes the decoder CPTP. Its action on $\beta_b\Phi(S_b)$ is exactly $\beta_j\Phi(T_j)$ in label $j$, proving $\mathcal D_\sigma(Y_T)=Y$ independently of any approximation. Completeness also makes the direct-sum decoder contractive on Hermitian cell inputs. Inserting $\bar F_b$ in the actual source error consequently gives precisely the three terms in (201.4).

The residual estimates (201.5)–(201.6) apply with the present arbitrary weights and coherent source conditionals. To identify their scope, put $p_j=\operatorname{Tr}_K\rho_j$. Their loss decomposition is
$\Delta=I+c_{\rm lab}+\chi$,
where $I=\sum_j\alpha_j[D(\rho_j\Vert T_j)-D(p_j\Vert Q)]$,
$c_{\rm lab}=D(\alpha\Vert\beta)$ and $\chi=\sum_j\alpha_jD(p_j\Vert P)$.
The conditional ordinary maps are CPTP; the retained-qubit bound and Pinsker give
$\sum_j\beta_j\|F_j\|_1\le\sqrt{(8+2\sqrt2)I}+\sqrt{2c_{\rm lab}}+\sqrt{2\chi}\le B_0\sqrt\Delta$.
The likelihood-tail estimate and finite-dimensional signed partition in Lemma 201.2 use these same weights. They give at most $N_{\rm res}(d,D_*,\zeta)$ cells and, after any refinement,
$\sum_j\beta_j\|F_j-\bar F_{g(j)}\|_1\le2\zeta\sqrt\Delta$.
No matched-weight or common-conditional-source assumption enters either estimate; zero-source labels have $F_j=-Y_j$ and are included.

Now suppose $\Delta>0$ and choose $0<r\le c/2$. In $B$-relative coordinates the references have norm at most $C$ in real dimension at most $d^2$. A maximal $r/2$-separated set covers at radius $r/2$; assigned cells have diameter at most $r$. Packing bounds their number by $(1+4C/r)^{d^2}$. Refine by this physical signed-residual partition. There are at most

$$
(1+4C/r)^{d^2}N_{\rm res}(d,D_*,\zeta)
\tag{223.3}
$$

cells. Refinement preserves the residual estimate and diameter bound. Actual $\beta$-weighted means $S_b$ stay in the paired chart, have physical marginal $Q$, and satisfy $|T_j-S_b|_B\le r$.

Use the actual $S_b,\lambda_j,D_j=T_j-S_b,W_b$ of (201.3) and (215.2). Taylor's exact identity (215.5) cancels the first derivative at the actual mean. Theorem 222.1 and $e_B(S_b+tD_j)\le e_B(S_b)+te_B(D_j)$ give

$$
\|W_b\|_1\le C_1\left[
\left(\frac r2+\frac{r^2}6\right)\sum_{j\in b}\lambda_je_B(D_j)
+\frac{r^2}2e_B(S_b)\right].
$$

Now $\sum\lambda_je_B(D_j)\le2\sum\lambda_je_B(T_j)$ and $e_B(S_b)\le\sum\lambda_je_B(T_j)$. Theorem 221.1 yields

$$
\sum_b\beta_b\|W_b\|_1
\le C_1\sqrt{2/c_*}\left(r+\frac{5r^2}6\right)\sqrt\Delta.
\tag{223.4}
$$

The signed-residual term of the actual decoder estimate (201.4) is at most $2\zeta\sqrt\Delta$. Moreover $-rB\le T_j-S_b\le rB$ and $S_b\ge cB$, giving $(1-r/c)S_b\le T_j\le(1+r/c)S_b$ on $E$. Lemma 193.3 of Continuation II, with $r/c\le1/2$, implies $\|V_j-I_E\|\le v_r:=\sqrt{6d}\,r/c$. Expansion gives $\|F-V_jFV_j^*\|_1\le(2+v_r)v_r\|F\|_1$ for every supported Hermitian $F$. Lemma 201.2 and $\sum_b\beta_b\|\bar F_b\|_1\le\sum_j\beta_j\|F_j\|_1$ yield the complete certificate

$$
\frac{\|\rho-\mathcal D_\sigma M\rho\|_1}{\sqrt\Delta}
\le2\zeta+C_1\sqrt{2/c_*}\left(r+\frac{5r^2}6\right)
+B_0(2+v_r)v_r,\qquad B_0=\sqrt{12+2\sqrt2}.
\tag{223.5}
$$

Take $r,\zeta>0$ small enough to make this at most $a_*$. The other assertions follow from Lemma 201.1. If $\Delta=0$, supported Petz equality for the whole channel gives $\rho=Y$; grouping to a single label and exact reverse benchmark transport give $\mathcal D_\sigma M\rho=\rho$. This proves the zero-loss case as well. $\square$

**Corollary 223.2 (Strict-margin reduction inside the class).** For every $\eta>0$, any input in this class with $\|\rho-Y\|_1^2/\Delta>6+\eta$ has a deterministic bounded-output grouping whose actual recomputed score is $>6+\eta/2$. Its output dimension depends only on $d,c,C,\eta$.

*Proof.* Both $\rho,Y$ are densities, so $0<\Delta<4/(6+\eta)<2/3$. Use Theorem 223.1 with $D_*=2/3$ and $0<a_*<\sqrt{6+\eta}-\sqrt{6+\eta/2}$. Contraction of the completed decoder and $\mathcal D_\sigma(Y_T)=Y$ give

$$
\|\rho_T-Y_T\|_1
\ge\|\rho-Y\|_1-\|\rho-\mathcal D_\sigma\rho_T\|_1
>\bigl(\sqrt{6+\eta}-a_*\bigr)\sqrt\Delta
>\sqrt{6+\eta/2}\sqrt{\Delta_T}.
$$

If $\Delta_T=0$, supported Petz equality gives $\rho_T=Y_T$, contradicting the strict positive lower bound. Thus the output score is well-defined. The total output environment dimension is $n$ times the bounded label count. This transports an independently supplied seed and does not construct one. $\square$

## 224. Faithful entangled references in the same two physical qubits

**Proposition 224.1 (A nonclassical reference example).** The paired-block class includes faithful entangled two-qubit references with nonzero likelihood contrast and the original physical marginal.

*Proof.* Let $u_0=|0\rangle$, $u_1=|1\rangle$, $v_0=|1\rangle$, $v_1=|0\rangle$. On the even block $(|00\rangle,|11\rangle)$ and odd block $(|01\rangle,|10\rangle)$ respectively put

$$
B_0=\operatorname{diag}(3/8,3/8),\quad
T_0=\begin{pmatrix}3/8&1/4\\1/4&3/8\end{pmatrix},
\qquad B_1=T_1=I_2/8.
\tag{224.1}
$$

The total traces are one, both retained marginals are $Q=I_2/2$, and the physical off-diagonal marginal vanishes since $\langle v_i,u_i\rangle=0$. The eigenvalues of $T$ are $5/8,1/8,1/8,1/8$; its relative eigenvalues are $5/3,1/3,1,1$. Thus $T$ is faithful and $\frac13B\le T\le\frac53B$.

Partial transpose in the retained qubit sends the $1/4$ even-block coherence to the odd block, which has eigenvalues $1/8\pm1/4$, including $-1/8$. Every separable state has positive partial transpose, so $T$ is entangled. Take $P=\operatorname{diag}(3/4,1/4)$ and the faithful supported source $P\otimes I_2/2$. Then $P,Q$ commute and $L=\operatorname{diag}(3/2,1/2)\otimes I_2$, with nonzero $\Lambda=L-(\min L)I$. Exchanging retained coordinates gives the orientation of §220 if desired. This uses the original two physical qubits, with no added classical register. It establishes class membership, not a score-above-six seed. $\square$

## 225. Sources, review boundaries and remaining targets

The principal input is the owner's corrected [proof.txt](../next-petz-paired-blocks-20261204/proof.txt), together with the independent [audit.txt](../next-petz-paired-blocks-20261204/independent-audit.txt) and the [paired-bases extension](../next-petz-paired-blocks-20261204/paired-bases.txt). Proposition 219.1 preserves the exact noncommuting family and explicit bounds from §5 of the separate [diagonal-Hessian proof](../next-petz-paired-blocks-20261204/diagonal-hessian-proof.txt). The input manifest records exact byte hashes and the independently reviewed snapshot. The subsequent owner corrections distinguish (215.3) from (215.4), locate Lemma 193.3 in Continuation II, and make $r/c\le1/2$ explicit.

The supplied independent audit found no fatal gap in the core counterexample or classical-block heterogeneous grouping argument and requested those corrections. The subsequent [full oracle audit](../next-petz-paired-blocks-20261204/oracle-full-audit.txt) supported the block calculations and paired-basis extension, but withheld an unconditional grouping verdict pending explicit reference-weight, residual-range, heterogeneous partition and decoder closure. These obligations are addressed here: $\beta_j>0$ is explicit in §220, the full-space quadratic comparison and range condition appear in §221, and (223.5) and its accompanying residual estimates display the actual heterogeneous decoder argument. A label with $\beta_j=0<\alpha_j$ has infinite full relative entropy and is outside the finite-loss theorem; a label with both weights zero can be discarded.

The publishing session independently checked the noncommuting Sylvester estimates, including the physical $\sqrt2$ tensor factor, the original paired-basis partial trace, the Hessian argument in those paired blocks, the inherited heterogeneous identities (201.4)–(201.7), and the faithful entangled example. This is editorial closure of the audit's stated dependencies, not a claim that the oracle subsequently approved the final draft. The production context is the persistent owner workspace and a single linked source-theory worktree using the repository's writing and canonical ingestion skills. Exact input and claim receipts accompany publication. Finite matrix replay corroborates conventions and examples; the analytic arguments above prove uniformity.

The classification is repository-derived, with no external priority claim. Theorem 209.1, source elimination in §210, the commuting formula in §212, the supported ordinary decoder and signed-residual partition of §201, and the relative-root estimate of Continuation II, Lemma 193.3, are reused with their inherited hypotheses. Petz equality, data processing, and positivity of partial transpose for separable states are background results.

The unconditional grouping theorem requires a fixed finite core, commuting aggregate $P,Q$, faithful $Q$, common paired blocks and a common two-sided relative chart. Sources and weights are arbitrary within physical support. The bounded-loss hypothesis in Theorem 223.1 is automatic with $D_*=2/3$ in its strict-score application. The output label count is independent of input label count and positive spectral minima, but is not uniform in $\dim K$.

A direct proof or counterexample to (215.4) in its original larger class remains open here. Grouping for noncommuting retained marginals, references without common paired blocks, or references without a common relative chart remains open. Uniformity as the core environment dimension grows, unrestricted ambient count-free equivalences, collective or tensor-power assertions, strict score-above-six seed existence and the sharp constant-six problem are also unsettled. No Lean verification, frozen coverage or official formal acceptance is asserted, and no existing source-ledger status is manually changed.

## 追加锚（本行以下为增补区）

## 226. Diagonal references, exact physical benchmarks and supported identities

This batch continues §§217–225 at theory `d57fc4b30997e6c7bf2462ad564a251114cc4817`. Sections 227–228 prove coherence-weighted reference affinity and finite grouping for a retained qubit without requiring the aggregate retained states to commute. Sections 229–230 extend ordinary recovery and relative-chart grouping to every fixed retained dimension. Sections 231–232 remove the relative chart under positive aggregate retained populations. These extensions concern references diagonal in one common physical product basis. They do not extend the full off-diagonal paired-block reference family of §220 to noncommuting retained states. Earlier manuscript bytes remain unchanged; §233 states the updated open scope.

Here $d=\dim R$, $n=\dim K$ and $m=dn$; thus $d$ denotes retained dimension, whereas the $d$ of §201 denoted the full core dimension. The physical channel traces out the environment and the original external label. Use the actual labelled experiment

$$
\rho=\bigoplus_j\alpha_j\rho_j,\quad
\sigma=\bigoplus_j\beta_jT_j,\quad
\operatorname{Tr}_KT_j=Q=\operatorname{diag}(q_k)>0,\quad
P=\sum_j\alpha_jP_j,\quad P_j=\operatorname{Tr}_K\rho_j,
\quad\Delta=D(\rho\Vert\sigma)-D(P\Vert Q).
\tag{226.1}
$$

All $T_j$ are diagonal in the same retained and core bases. Both weight vectors are probabilities. After removing labels with both weights zero, finite loss requires $\beta_j>0$ and $\alpha_j\ge0$. Positive-source states are supported by their actual references. At zero source weight a supported conditional can be chosen arbitrarily. No commutation of $P,Q$, equality of source weights, or common conditional source marginal is assumed.

Set $L=Q^{-1/2}PQ^{-1/2}\otimes I_K$, $\Phi(T)=\sqrt T L\sqrt T$, $\ell_j=\alpha_j/\beta_j$ and $F_j=\ell_j\rho_j-\Phi(T_j)$. The actual ordinary benchmark is

$$
Y=\bigoplus_j\beta_j\Phi(T_j).
\tag{226.2}
$$

For a deterministic grouping $g$ of the original label only, keep $R,K$ physically unchanged. Use $\beta_b=\sum_{j\in b}\beta_j$, $\lambda_j=\beta_j/\beta_b$, $S_b=\sum_{j\in b}\lambda_jT_j$, $X_b=\sum_{j\in b}\alpha_j\rho_j$, $\bar F_b=\sum_{j\in b}\lambda_jF_j$ and $W_b=\sum_{j\in b}\lambda_j\Phi(T_j)-\Phi(S_b)$. Then

$$
\rho_T=\bigoplus_bX_b,\quad\sigma_T=\bigoplus_b\beta_bS_b,
\quad Y_T=\bigoplus_b\beta_b\Phi(S_b),\quad
\Delta_T=D(\rho_T\Vert\sigma_T)-D(P\Vert Q).
\tag{226.3}
$$

Every inverse below acts on its actual support. Put $E_b=\operatorname{supp}S_b$ and $V_j=\sqrt{T_j}S_b^{-1/2}$, zero off $E_b$. On arbitrary grouped inputs $Z$, a completed physical decoder is

$$
\mathcal D_\sigma(Z)=
\bigoplus_j\lambda_jV_jZ_{g(j),g(j)}V_j^*
+\operatorname{Tr}[(I-\Pi_T)Z],\tau_0,
\qquad \Pi_T=\bigoplus_bE_b,
\tag{226.4}
$$

where $\tau_0$ is any fixed density on the original space. The reset makes the map CPTP and vanishes on the physical inputs used here. The algebra of (201.4) and (201.7) is dimension independent, including varying cell supports:

$$
\begin{gathered}
\sum_{j\in b}\lambda_jV_j^*V_j=E_b,\qquad
V_j\Phi(S_b)V_j^*=\Phi(T_j),\qquad
X_b=\beta_b[\Phi(S_b)+\bar F_b+W_b],\\
\mathcal D_\sigma(Y_T)=Y,\qquad 0\le\Delta_T\le\Delta,\\
\|\rho-\mathcal D_\sigma\rho_T\|_1
\le\sum_j\beta_j\|F_j-\bar F_{g(j)}\|_1
+\sum_j\beta_j\|\bar F_{g(j)}-V_j\bar F_{g(j)}V_j^*\|_1
+\sum_b\beta_b\|W_b\|_1,\\
\Delta=I+c_{\rm lab}+\chi,\quad
I=\sum_j\alpha_j\delta_j,\quad
\delta_j=D(\rho_j\Vert T_j)-D(P_j\Vert Q),\quad
c_{\rm lab}=D(\alpha\Vert\beta),\quad
\chi=\sum_j\alpha_jD(P_j\Vert P).
\end{gathered}
\tag{226.5}
$$

All three losses in the last line are nonnegative. Products with a zero source weight are zero. For the branch identity, $\operatorname{supp}T_j\subseteq E_b$ and the intervening $E_b$ projections cancel against the outer roots of $T_j$; no commutation with $L$ is used. The branch completeness makes the whole weighted direct-sum cell map trace-norm contractive on Hermitian inputs supported on $E_b$. Individual branches need not be contractions. Inserting $\bar F_b$ proves the displayed error estimate. Data processing along the physical grouping and then partial trace proves loss monotonicity. Reverse benchmark transport is exact; $MY=Y_T$ is not asserted.

The other inherited identity is Theorem 209.1 on the full physical matrix space. For any supported physical density pair $(\omega,T)$, retained pair $(P,Q)$ with $Q>0$, and $u>0$, let $QK_u+uK_uP=P$ and $E_u=\omega-TK_u-uK_u\omega$. Then

$$
D(\omega\Vert T)-D(P\Vert Q)
=\int_0^\infty\langle E_u,(L_T+uR_\omega)^\dagger E_u\rangle_{\rm HS}\,du.
\tag{226.6}
$$

In particular $E_u$ belongs to the range of this positive superoperator. One can check the singular boundary directly: a null test $Z$ satisfies $TZ=0$ and $Z\omega=0$. Supportedness of $\omega$ by $T$ then makes its pairing with each of $\omega,TK_u,K_u\omega$ vanish. Thus the full-space variational formula is valid even when a trial matrix has a kernel component. Both compression Schwarz terms of §209 are retained. Natural logarithms and the full trace norm are used throughout.

## 227. Coherence-weighted environmental affinity for a retained qubit

**Theorem 227.1 (Diagonal-reference affinity).** Let $d=2$ and let the physical reference be diagonal, with entries $a_i,b_i\ge0$ in environment position $i$. Write $a=\sum_i a_i>0$, $b=\sum_i b_i>0$, $A_i=a_i/a$, $B_i=b_i/b$ and $\mathfrak f=\sum_i\sqrt{A_iB_i}$. For any supported source with retained state $P=\left(\begin{smallmatrix}p&z\\\bar z&w\end{smallmatrix}\right)$ and actual loss $\Delta$,

$$
\Delta\ge\frac{v_0}{27}|z|^2(1-\mathfrak f),\qquad
v_0=\int_1^2\left(\frac1{1+t}-\log(3/2)\right)^2dt
=\frac16-\log(3/2)^2>0.
\tag{227.1}
$$

The constant has no environment-dimension factor or positive spectral minimum. Sources, references and $P$ may be singular, subject to faithful retained $Q=\operatorname{diag}(a,b)$ and finite supported loss. Coherences between different environment positions are allowed.

*Proof.* Pinch the source on the environment basis. This fixes the diagonal reference and preserves the actual $P$, so only decreases loss. The pinched blocks are $\rho_i=\left(\begin{smallmatrix}r_i&z_i\\\bar z_i&s_i\end{smallmatrix}\right)$, with sums $p,w,z$. If $z=0$, data processing proves the assertion. Otherwise $p,w>0$. Put $R_i=r_i/p$, $S_i=s_i/w$, and denote the retained-basis pinches by $\rho^d,P^d$. The physical pinching identity and classical chain rule give

$$
\Delta=\Delta_{\rm coh}+\Delta_{\rm cl},\quad
\Delta_{\rm coh}=D(\rho\Vert\rho^d)-D(P\Vert P^d),\quad
\Delta_{\rm cl}=pD(R\Vert A)+wD(S\Vert B).
\tag{227.2}
$$

Both terms are nonnegative. Apply (226.6) to $(\rho,\rho^d)$ and $(P,P^d)$. The block operator is $H_i=L_{\rho_i^d}+uR_{\rho_i}$ and its residual is $E_i=\rho_i-\rho_i^dK_u-uK_u\rho_i$. The variational test $|0\rangle\langle1|$ has exact quadratic $r_i+us_i$, hence

$$
\langle E_i,H_i^\dagger E_i\rangle\ge
\frac{|(E_i)_{01}|^2}{r_i+us_i}.
\tag{227.3}
$$

This does not assume the inverse superoperator is diagonal. A zero denominator has zero residual entry by the range condition. Direct row-wise solution of $P^dK_u+uK_uP=P$ gives, with $D_u=\det(pI+uP)$,

$$
(I-uK_u)_{0*}=p e_0^*(pI+uP)^{-1},\quad
(K_u)_{01}=pz/D_u,\quad
(E_i)_{01}=\frac{p(p+uw)}{D_u}
\left[z_i-z\frac{r_i+us_i}{p+uw}\right].
\tag{227.4}
$$

These are identities for the actual complex entries. Exchange retained coordinates so $p\le w$. For $u=(p/w)t$, $1\le t\le2$, the determinant $D_u=p(1+u)(p+uw)-u^2|z|^2$ is strictly positive even for singular $P$, and the prefactor is at least $1/(1+u)\ge1/3$. Also $r_i+us_i=p(R_i+tS_i)\le2p(R_i+S_i)$ and $du=(p/w)dt$. With $\mu=\log(3/2)$, the exact mean/variance expansion yields the stronger unminimized estimate

$$
\Delta_{\rm coh}\ge\frac1{18w}
\sum_{i:R_i+S_i>0}
\frac{|z_i-z[\mu R_i+(1-\mu)S_i]|^2
+v_0|z|^2(R_i-S_i)^2}{R_i+S_i}.
\tag{227.5}
$$

It remains valid for $z=0$ when $p,w>0$. Dropping its first term gives

$$
\Delta_{\rm coh}\ge\frac{v_0}{18w}|z|^2
\sum_i\frac{(R_i-S_i)^2}{R_i+S_i}
\ge\frac{v_0}{18}|z|^2\|\sqrt R-\sqrt S\|_2^2.
\tag{227.6}
$$

For probability vectors, $D(U\Vert V)\ge-2\log\sum\sqrt{UV}\ge\|\sqrt U-\sqrt V\|_2^2$, with supported zeros included. Positivity gives $|z|^2\le pw\le p,w$. Therefore (227.2) bounds $\Delta$ below by $|z|^2$ times the sum of the two outer squared Hellinger distances and $(v_0/18)$ times the middle one along $A,R,S,B$. Since $v_0/18<1$, the three-vector squared triangle inequality and $\|\sqrt A-\sqrt B\|_2^2=2(1-\mathfrak f)$ prove (227.1). Restore the unpinched source by loss monotonicity. Empty blocks contribute zero; zero source populations force the corresponding coherences to vanish by positivity. $\square$

## 228. Actual qubit grouping without commuting retained states

**Theorem 228.1 (Diagonal relative-chart qubit grouping).** In (226.1), let $d=2$ and $n$ be fixed. Suppose there is a diagonal density $B_\star$ with marginal $Q$ and fixed $c,C>0$ such that $cB_\star\le T_j\le CB_\star$. For any $D_*>0$, $a_*>0$ and $0\le\Delta\le D_*$ there is a deterministic grouping of the original label, with label count bounded only by $n,c,C,D_*,a_*$, for which

$$
\|\rho-\mathcal D_\sigma M\rho\|_1\le a_*\sqrt\Delta,
\qquad 0\le\Delta_T\le\Delta,\qquad
\mathcal D_\sigma(Y_T)=Y.
\tag{228.1}
$$

There is no assumption $[P,Q]=0$. Common-support zeros, arbitrary positive spectral collapse, singular sources, zero source weights and arbitrary supported heterogeneous conditionals are included.

*Proof.* Write the two reference entries in core position $i$ as $aX_{ji},bZ_{ji}$. Apply (227.1) to the original reference with environment $(j,i)$, whose conditional distributions are exactly $\beta_jX_{ji},\beta_jZ_{ji}$. This gives

$$
|z|^2\sum_j\beta_j\|\sqrt X_j-\sqrt Z_j\|_2^2
\le(54/v_0)\Delta.
\tag{228.2}
$$

Partition the bounded diagonal $B_\star$-relative chart into diameter-$r$ cells, $r\le c/2$, using a maximal $r/2$-separated net. A volume packing bound is $(1+4C/r)^{2n}$. Refine by the actual signed-residual partition (201.6), obtaining first decoder error at most $2\zeta\sqrt\Delta$. For $e=r/c\le1/2$, all occupied coordinate ratios to their actual cell means lie in $[1-e,1+e]$. If a mean coordinate is zero, every positively weighted member is zero there.

Direct root multiplication gives

$$
\Phi(T_j)_i=
\begin{pmatrix}pX_{ji}&z\sqrt{X_{ji}Z_{ji}}\\
\bar z\sqrt{X_{ji}Z_{ji}}&wZ_{ji}\end{pmatrix}.
\tag{228.3}
$$

The diagonals are affine. Put $d_i=\sqrt{\bar X_i\bar Z_i}-\sum_j\lambda_j\sqrt{X_{ji}Z_{ji}}\ge0$. Thus $\|W_b\|_1=2|z|\sum_i d_i$. For nonzero means set $U_j=\sqrt{X_{ji}/\bar X_i}$, $V'_j=\sqrt{Z_{ji}/\bar Z_i}$ and $H_i^2=\sum_j\lambda_j(\sqrt{X_{ji}}-\sqrt{Z_{ji}})^2$. Both squared weighted norms of $U,V'$ are one, so

$$
d_i=\tfrac12\sqrt{\bar X_i\bar Z_i}\|U-V'\|_\lambda^2,
\quad |U_j-V'_j|\le2e,
\quad\sqrt{\bar X_i\bar Z_i}\|U-V'\|_{1,\lambda}
\le2\sqrt{\bar Z_i}H_i.
\tag{228.4}
$$

The last bound is the triangle inequality followed by the reverse triangle inequality for the two weighted square-root vectors. Cauchy–Schwarz and $\sum_i\bar Z_i=1$ imply $\sum_i d_i\le2e(\sum_iH_i^2)^{1/2}$. Average with the actual $\beta_b$ weights and use (228.2):

$$
\sum_b\beta_b\|W_b\|_1\le4e\sqrt{54/v_0}\sqrt\Delta.
\tag{228.5}
$$

Each actual diagonal decoder branch satisfies $\|V_j-I_E\|\le1-\sqrt{1-e}\le e$ on the common support. Consequently the second decoder error in (226.5) is at most $B_0(2+e)e\sqrt\Delta$, with $B_0=\sqrt{12+2\sqrt2}$ from (201.5). The full coefficient is

$$
2\zeta+B_0(2+e)e+4e\sqrt{54/v_0}.
\tag{228.6}
$$

Choose $e,\zeta$ small enough. Exact transport and loss monotonicity are (226.5). At $\Delta=0$, supported ordinary Petz equality gives $\rho=Y$. Group to one label; data processing gives $\Delta_T=0$ and hence $M\rho=Y_T$. Exact reverse transport then gives exact source decoding. No limiting argument or forward benchmark identity is needed. $\square$

## 229. Fixed retained dimension: exact pair reductions and ordinary recovery

**Theorem 229.1 (Dimension-controlled diagonal-reference recovery).** Let $d$ be fixed, let $T$ be diagonal in a physical product basis, and let $Q=\operatorname{Tr}_KT>0$. For every supported source, with actual ordinary return $Y=\sqrt T(Q^{-1/2}PQ^{-1/2}\otimes I)\sqrt T$,

$$
\|\rho-Y\|_1\le C_d\sqrt\Delta,\qquad
C_d=2\sqrt2+2dK_0,\qquad
K_0=6(1+v_0^{-1/2})+1.
\tag{229.1}
$$

This constant is independent of environment dimension, positive spectral minima and source rank. It is a bound for diagonal references, not for unrestricted $C(d)$.

*Proof.* First return to the environment-pinched qubit experiment. Both $\mu R_i+(1-\mu)S_i$ and $\sqrt{R_iS_i}$ lie between $R_i,S_i$. Keeping both terms in (227.5), applying Cauchy–Schwarz with $\sum_i(R_i+S_i)=2$, gives

$$
\sum_i|z_i-z\sqrt{R_iS_i}|
\le6(1+v_0^{-1/2})\sqrt{\Delta_{\rm coh}}.
\tag{229.2}
$$

Also $\sum_i|\sqrt{R_iS_i}-\sqrt{A_iB_i}|\le\|\sqrt R-\sqrt A\|_2+\|\sqrt S-\sqrt B\|_2$. Multiply by $|z|$ and use $|z|^2/p+|z|^2/w\le1$ to bound this part by $\sqrt{\Delta_{\rm cl}}$. Thus

$$
\sum_i|(\rho_i-Y_i)_{01}|\le K_0\sqrt\Delta.
\tag{229.3}
$$

If either population is zero, positivity makes the entries in question zero. No eigenvalue lower bound on the retained two-dimensional source was used.

For dimension $d$, write $T_{ki,ki}=q_kA_{ki}$, where each $A_k$ is a probability vector. Environment pinching gives $\rho_{\rm env}$ with the same $P$ and

$$
\Delta= D(\rho\Vert\rho_{\rm env})+\Delta_{\rm env}.
\tag{229.4}
$$

For a partition of retained coordinates into disjoint pairs and singletons, pinch both $\rho_{\rm env}$ and $P$ onto those subspaces. The subtracted loss is $D(\rho_{\rm env}\Vert\rho_{\rm pin})-D(P\Vert P_{\rm pin})\ge0$. References are fixed by this pinch. In the resulting direct-sum chain rules the classical group-mass divergences are identical jointly and after partial trace, and cancel. Thus the sum of source-mass-weighted conditional losses is at most $\Delta$.

For a retained pair $k,l$, set $p_{kl}=p_k+p_l$, let $\delta_{kl}$ be the normalized conditional physical loss, and put $g_{kl}=p_{kl}\delta_{kl}$. Empty source groups contribute zero. The normalized source coherence is $P_{kl}/p_{kl}$ and the reference profiles are the original $A_k,A_l$. Crucially its ordinary benchmark, multiplied back by $p_{kl}$, has exactly the original entry $P_{kl}\sqrt{A_{ki}A_{li}}$. Equations (229.3) and (227.1) therefore give

$$
\begin{aligned}
\sum_i|(\rho_{\rm env}-Y)_{ki,li}|&\le K_0\sqrt{p_{kl}g_{kl}},\\
|P_{kl}|^2\|\sqrt A_k-\sqrt A_l\|_2^2
&\le(54/v_0)p_{kl}g_{kl}.
\end{aligned}
\tag{229.5}
$$

The complete graph on $d$ retained indices decomposes into at most $d$ matchings. For even $d$, fix one vertex and rotate the remaining odd circle, pairing opposite circle indices at each rotation; for odd $d$ add a dummy vertex and remove its edges. For each matching separately, the physical pinch above gives $\sum p_{kl}\le1$ and $\sum g_{kl}\le\Delta$. Hence its first pair sum in (229.5) is at most $K_0\sqrt\Delta$, and its squared affinity budget is at most $(54/v_0)\Delta$. Different matching pinches are not charged to one joint loss decomposition.

The diagonal classical conditional divergence is at most $\Delta$: pinch retained coordinates and subtract the nonnegative partial-trace coherence defect as in (227.2). Its full diagonal $\ell^1$ residual is therefore at most $\sqrt{2\Delta}$. A Hermitian matrix with only one conjugate pair of entries has trace norm twice the absolute entry. Summing (229.5) over matchings bounds the within-environment off-diagonal residual by $2dK_0\sqrt\Delta$. Finally (229.4) and Pinsker give $\|\rho-\rho_{\rm env}\|_1\le\sqrt{2\Delta}$. These three bounds prove (229.1). A zero retained reference coordinate may first be removed by true physical support. $\square$

## 230. Actual signed heterogeneous packing and higher-dimensional relative grouping

**Lemma 230.1 (Signed residual nets in fixed dimension).** In (226.1) with diagonal references, there is a constant $B_d=\sqrt{C_d^2+4}$ such that $\sum_j\beta_j\|F_j\|_1\le B_d\sqrt\Delta$. For every $D_*,\zeta>0$, $0<\Delta\le D_*$, the actual signed residuals admit a finite partition with a bounded number of cells depending only on $d,n,D_*,\zeta$, such that after any refinement

$$
\sum_j\beta_j\|F_j-\bar F_{g(j)}\|_1\le2\zeta\sqrt\Delta.
\tag{230.1}
$$

*Proof.* Let $\mathcal R_j$ be the actual CPTP ordinary return with reference $T_j$. Apply (229.1) to each positive-source conditional and use contractivity:

$$
\|F_j\|_1\le|\ell_j-1|+\ell_j C_d\sqrt{\delta_j}
+\ell_j\|P_j-P\|_1.
\tag{230.2}
$$

The first-moment claim follows from (226.5), classical and quantum Pinsker and Cauchy–Schwarz. It includes $\alpha_j=0$, for which $F_j=-\Phi(T_j)$.

For $\ell_j\le\Lambda$, $\Lambda\ge3$, let $h(x)=x\log x-x+1$. Integrating $h''(x)=1/x$ between $x$ and one proves $(x-1)^2\le2\Lambda h(x)$ for $0\le x\le\Lambda$; also $\ell_j^2\le\Lambda\ell_j$. Square (230.2) with the three-term inequality, use $\|P_j-P\|_1^2\le2D(P_j\Vert P)$, and sum with the actual $\beta_j$ weights. This gives

$$
\sum_{\ell_j\le\Lambda}\beta_j\|F_j\|_1^2
\le A_d\Lambda\Delta,\qquad A_d=3(C_d^2+4).
\tag{230.3}
$$

On $\ell_j>\Lambda$, $\|F_j\|_1\le\ell_j+1\le2(\ell_j-1)$ and $h(\ell_j)\ge(\log\Lambda-1)(\ell_j-1)$. Thus this tail's first moment is at most $2\Delta/(\log\Lambda-1)$. Choose $\Lambda$ so this is a prescribed small multiple of $\sqrt\Delta$, uniformly for $\Delta\le D_*$. On the remaining labels where $\|F_j\|_1>M\sqrt\Delta$, (230.3) bounds the first moment by $A_d\Lambda\sqrt\Delta/M$. Choose $M$ large, and assign the union of these tails the zero representative. All other $F_j/\sqrt\Delta$ lie in a fixed trace-norm ball in the real Hermitian space of dimension $m^2$. A finite norm net supplies arbitrarily small weighted representative error with bounded count. Refinement preserves that error; replacing a representative by the actual $\beta$-weighted cell mean costs at most twice the error. These are signed matrices of trace $\ell_j-1$, not equal-weight states or centered surrogate conditionals. No relative reference chart was used. $\square$

**Theorem 230.2 (Relative-chart grouping at fixed retained dimension).** Theorem 228.1 holds for every fixed $d,n$, with output label count depending only on $d,n,c,C,D_*,a_*$, when all references obey $cB_\star\le T_j\le CB_\star$ for one common diagonal density of marginal $Q$.

*Proof.* Use a relative-reference net in dimension at most $dn$ and refine by Lemma 230.1. For every retained pair apply (229.5) to the full physical labelled experiment, whose profiles are $\beta_jX_{j,k,i}$ and $\beta_jX_{j,l,i}$, with $X_{j,k,i}=(T_j)_{ki,ki}/q_k$. The Jensen calculation (228.4) has the original multiplier $P_{kl}$ and gives drift at most $4e\sqrt{54/v_0}\sqrt{p_{kl}g_{kl}}$ after cell averaging. Sum over matchings to obtain

$$
\sum_b\beta_b\|W_b\|_1\le4ed\sqrt{54/v_0}\sqrt\Delta.
\tag{230.4}
$$

The diagonal drift is zero. Actual branches have $\|V_j-I_E\|\le e=r/c\le1/2$, so the second decoder term is at most $B_d(2+e)e\sqrt\Delta$. Together with (230.1), choose $e,\zeta$ to make $2\zeta+B_d(2+e)e+4ed\sqrt{54/v_0}\le a_*$. Use (226.5) for exact benchmark transport and loss, and the equality argument in Theorem 228.1 at $\Delta=0$. $\square$

## 231. Rare-coordinate residual control without a relative chart

**Lemma 231.1 (Rare physical coordinates).** Fix $d,n,D_*,\kappa>0$ in (226.1), and assume the aggregate retained populations $p_k=P_{kk}\ge\kappa$. In a fixed retained coordinate, let a set of physical environmental positions have total reference conditional mass at most $t$. The actual signed residual entries incident to such a set have a trace-norm bound $o_t(1)\sqrt\Delta$, uniformly for $0\le\Delta\le D_*$, with constants depending only on the fixed parameters. For off-environment entries this statement is applied separately to each fixed physical position pair and then summed over the finite core pairs.

*Proof.* Begin with the environment-pinched qubit notation of §227 and $p,w\ge\kappa$. If $A(U)\le t$, binary data processing and binary entropy at most $\log2$ give

$$
R(U)\le\omega(t):=\min\left(1,
\frac{D_*/\kappa+\log2}{\log(1/t)}\right)\longrightarrow0,
\qquad 0<t<1.
\tag{231.1}
$$

A zero reference mass forces zero source mass. Hellinger and Cauchy–Schwarz give the diagonal estimate $\sum_U|r_i-pA_i|\le\sqrt{2(\omega(t)+t)}\sqrt\Delta$.

For the off-diagonal residual first compare $z_i$ to $z\sqrt{R_iS_i}$. Put $m_i=R_i+S_i$ and split $U$ at $R_i/m_i\le\eta$. Empty blocks are omitted. On the other part, $\sum m_i\le\omega(t)/\eta$. From (227.5), the arithmetic/geometric mean comparison and the squared triangle inequality,

$$
\sum_i\frac{|z_i-z\sqrt{R_iS_i}|^2}{m_i}
\le36(1+v_0^{-1})\Delta.
\tag{231.2}
$$

Hence that part has coefficient $O(\sqrt{\omega(t)/\eta})$.

On the small-ratio part use extra shifts $u=(p/w)x$, $0<x\le\kappa$. Since $w\ge\kappa$ and $p\le1$, $u\le1$, and the prefactor in (227.4) is at least $1/2$. Keeping the actual scalar denominator in (227.3) gives

$$
\Delta_{\rm coh}\ge\frac1{4w}\sum_i\int_0^\kappa
\frac{|z_i-z(R_i+xS_i)/(1+x)|^2}{R_i+xS_i}\,dx.
\tag{231.3}
$$

For $x\le1$, $R_i+xS_i\ge xm_i$. The integrated squared variation from $zR_i$ is consequently at most $\kappa^2|z|^2(R_i-S_i)^2/(2m_i)$. Its sum is $O(\Delta)$ by (227.6). The squared triangle inequality proves $\sum_i|z_i-zR_i|^2\int_0^\kappa dx/(R_i+xS_i)\le K_1\Delta$, with a fixed finite $K_1$. If $R_i=0$, positivity makes $z_i=0$ and this term can be omitted.

Here the logarithmic constant in the final proof follows directly from two upper bounds, without estimating $S_i$ from below:

$$
R_i\le\eta m_i,\quad S_i\le m_i
\ \Longrightarrow\ R_i+xS_i\le m_i(\eta+x)
\ \Longrightarrow\
\int_0^\kappa\frac{dx}{R_i+xS_i}
\ge\frac{\log(1+\kappa/\eta)}{m_i}.
\tag{231.4}
$$

Thus the $\ell^1$ coefficient is $O(1/\sqrt{\log(1+\kappa/\eta)})$. The additional difference $|z||R_i-\sqrt{R_iS_i}|$ has sum at most $\sqrt{2\eta}|z|\|\sqrt R-\sqrt S\|_2=O(\sqrt\eta)\sqrt\Delta$. Set $\eta=\sqrt{\omega(t)}$ for small $t$.

To replace the source geometric mean by the reference one, split $U$ into $B_i\le4A_i$ and $B_i>4A_i$. On the first set $B$ mass is at most $4t$, so $S$ mass is at most $\omega(4t)$. Expand $\sqrt{R_iS_i}-\sqrt{A_iB_i}$ using $(\sqrt R-\sqrt A)\sqrt S+\sqrt A(\sqrt S-\sqrt B)$. The classical Hellinger budgets and $|z|^2\le p,w$ give coefficient at most $\sqrt{\omega(4t)}+\sqrt t$. On the second set $(\sqrt{B_i}-\sqrt{A_i})^2\ge B_i/4$, so (227.1) implies

$$
|z|^2\sum B_i\le(216/v_0)\Delta,\qquad
|z|^2\sum S_i\le2|z|^2\sum B_i+2\Delta.
\tag{231.5}
$$

The two products are bounded separately by Cauchy–Schwarz, giving coefficient $O(\sqrt{\omega(t)}+\sqrt t)$. This proves a vanishing coefficient for $\sum_U|z_i-z\sqrt{A_iB_i}|$. Swap retained indices for the corresponding $B$ tail.

For larger $d$, use the exact normalized pair experiments of §229. Their conditional populations are $p_k/p_{kl},p_l/p_{kl}\ge\kappa$, their losses are at most $D_*/(2\kappa)$, and their profiles are the original global reference conditionals. Multiply the conditional estimates back by the actual $p_{kl}$, obtaining the scale $\sqrt{p_{kl}g_{kl}}\le\sqrt\Delta$. Apply the diagonal binary estimate directly to each retained coordinate.

It remains to control coherences between distinct core environment positions inside an original label. They vanish in $Y$. Use $D(\rho\Vert\rho_{\rm env})\le\Delta$ from (229.4). Fix one pair of physical positions $a=(k,i)$ and $b=(l,h)$, with $i\ne h$. In each external label pinch onto their two-dimensional plane and its orthogonal complement. Apply this channel to the pair $(\rho,\rho_{\rm env})$, retaining the external labels. On the plane the second state is exactly $\operatorname{diag}(r_j,s_j)$, with the same source masses as the first state $Z_j=\left(\begin{smallmatrix}r_j&v_j\\\bar v_j&s_j\end{smallmatrix}\right)$; these entries already include $\alpha_j$. Direct-sum chain rules cancel the identical group masses. The complement contributes nonnegative relative entropy. Consequently, for this one fixed pair,

$$
\sum_jD(Z_j\Vert\operatorname{diag}(r_j,s_j))
\le D(\rho\Vert\rho_{\rm env})\le\Delta.
\tag{231.6}
$$

No joint loss budget is claimed across different position pairs. This auxiliary pinch need not preserve $P$: it is applied to $D(\rho\Vert\rho_{\rm env})$ alone.

For an unnormalized positive two-by-two block $Z=\left(\begin{smallmatrix}r&v\\\bar v&s\end{smallmatrix}\right)$,

$$
D(Z\Vert\operatorname{diag}(r,s))
\ge |v|^2\frac{\log r-\log s}{r-s}.
\tag{231.7}
$$

Indeed its eigenvalues have sum $m=r+s$ and difference $u=\sqrt{(r-s)^2+4|v|^2}$; the derivative of $\operatorname{Tr}Z\log Z$ with respect to $|v|^2$ is $\log((m+u)/(m-u))/u$, increasing in $u$ by the positive atanh series. Integrate from zero. At $r=s$ the divided difference is $1/r$; if either population vanishes, $v=0$. The coefficient is at least $2/m$, and for $r/m\le\eta<1/2$ it is at least $\log((1-\eta)/\eta)/m$.

If the first endpoint's normalized reference mass on a label set is at most $t$, (231.1) bounds its total source mass by $\omega(t)$. Split those labels at $r_j/(r_j+s_j)\le\eta$. Equations (231.6)–(231.7) and Cauchy–Schwarz give coefficients $O(1/\sqrt{\log((1-\eta)/\eta)})$ and $O(\sqrt{\omega(t)/\eta})$, respectively, since total plane source mass is at most one. Swap endpoints for the other low-coordinate case. There are at most $\binom{dn}{2}$ physical position pairs; apply (231.6) separately to each and sum their entry estimates. This finite dimension factor preserves the vanishing coefficient. This proves the claim including all source coherences removed by the environment pinch. $\square$

## 232. Chart-free finite physical grouping at positive aggregate populations

**Theorem 232.1 (No relative chart, fixed aggregate populations).** Fix $d,n,D_*,a_*,\kappa>0$. In (226.1) assume only common product-basis diagonality of the references and $p_k=P_{kk}\ge\kappa$. Every $0\le\Delta\le D_*$ admits a deterministic grouping of the original external label with output count bounded solely in terms of $d,n,\kappa,D_*,a_*$, satisfying (228.1) for the exact benchmarks (226.2)–(226.3). No common relative chart or common reference support is required. There is no positive eigenvalue lower bound on $P,Q,T_j$; $Q$ is faithful on the actual retained system, and $P$ may be singular.

*Proof.* Suppose first $\Delta>0$. Normalize the diagonal reference coordinates by

$$
X_{j,k,i}=(T_j)_{ki,ki}/q_k,\qquad \sum_iX_{j,k,i}=1.
\tag{232.1}
$$

For $\tau>0$, mark each of the $dn$ coordinates low when $X_{j,k,i}<\tau$. Partition labels by this binary mask and by additive bins of width at most $\varepsilon\tau$ on high coordinates. This gives a finite count bounded, for example, by $2^{dn}(1+\lceil1/(\varepsilon\tau)\rceil)^{dn}$. Within a cell the common high projection is $H_b$, and every high ratio to its actual weighted mean lies in $[1-\varepsilon,1+\varepsilon]$. The normalized global reference mass of low positions at any fixed retained value is at most $n\tau$, since the global weights are $\beta_jX_{j,k,i}$. Lemma 231.1, applied to fixed coordinates and position pairs, therefore gives

$$
L_\tau:=\sum_j\beta_j\|F_j-H_{g(j)}F_jH_{g(j)}\|_1
\le o_\tau(1)\sqrt\Delta.
\tag{232.2}
$$

All matrices here are the actual signed residuals of (226.2), with the original source and reference weights. The entrywise estimates give the trace-norm inequality by the finite number of entries.

For the Jensen drift, apply (228.4) to each retained pair and core position. If both coordinates are high, their contribution sums to at most $2\varepsilon$ times their cell Hellinger mismatch norm. If one coordinate is low, retain the exact identity $d_i=\sqrt{\bar X_i\bar Z_i}\|U-V'\|_\lambda^2/2$. Both squared norms equal one and both vectors are nonnegative, so $\|U-V'\|_\lambda\le\sqrt2$. Triangle and reverse triangle give

$$
\sqrt{\bar X_i\bar Z_i}\|U-V'\|_\lambda
\le2\min(\sqrt{\bar X_i},\sqrt{\bar Z_i})
\left[\sum_j\lambda_j(\sqrt{X_{ji}}-\sqrt{Z_{ji}})^2\right]^{1/2}.
\tag{232.3}
$$

On such positions the smaller mean is at most $\tau$, so their sum contributes at most $\sqrt{2n\tau}$ times the same mismatch norm. Zero means have zero drift. Restore the multiplier $P_{kl}$, apply the actual global labelled affinity budgets (229.5), and sum over the fixed matchings. Thus

$$
\sum_b\beta_b\|W_b\|_1
\le O_d(\varepsilon+\sqrt{n\tau})\sqrt\Delta.
\tag{232.4}
$$

Refine the reference cells by Lemma 230.1's full signed-residual net. Both bounds persist: masks and high-coordinate ratios persist, and their proofs apply to the refined weighted means. The first decoder error is at most $2\zeta\sqrt\Delta$.

For the second error write $\bar F_b=H_b\bar F_bH_b+\bar F_{b,\mathrm{low}}$. On high coordinates the actual diagonal branch $V_j$ differs from the identity by at most $\varepsilon$, so its conjugation error sums to $O(\varepsilon)B_d\sqrt\Delta$. On the low part use the full weighted cell channel, not a bound on individual inverse branches:

$$
\sum_{j\in b}\lambda_j\|V_j\bar F_{b,\mathrm{low}}V_j^*\|_1
\le\|\bar F_{b,\mathrm{low}}\|_1.
\tag{232.5}
$$

The input in (232.5) is Hermitian and supported on $E_b$. To verify that support explicitly, each $F_j$ is supported on $T_j$, hence on $S_b$, and the diagonal projection $H_b$ preserves $E_b$. At a zero mean coordinate all positively weighted members vanish there. Completeness in (226.5) therefore applies with no reset contribution. The total low conjugation error is at most $2L_\tau$. Individual low-coordinate $V_j$ may be arbitrarily large.

The three decoder terms are now bounded by

$$
\bigl[2\zeta+O(\varepsilon)B_d+2o_\tau(1)
+O_d(\varepsilon+\sqrt{n\tau})\bigr]\sqrt\Delta.
\tag{232.6}
$$

First choose $\tau$ small, then $\varepsilon,\zeta$ small, making the coefficient at most $a_*$. The additive mask/bin count times the finite residual-net count bounds the output count with precisely the asserted dependencies. Apply (226.5) for exact reverse transport and loss. At zero loss use the one-cell equality argument from Theorem 228.1. $\square$

**Corollary 232.2 (Strict-score transport within the stated classes).** In Theorems 228.1, 230.2 or 232.1, every supplied positive-loss instance with $\|\rho-Y\|_1^2/\Delta>6+\eta$ has a bounded-output grouping with actual recomputed score greater than $6+\eta/2$. The output dimension is $n$ times the bounded label count, with dependencies inherited from its theorem and $\eta$.

*Proof.* Both benchmarks are densities, so $0<\Delta<4/(6+\eta)<2/3$. Set $D_*=2/3$ and choose $0<a_*<\sqrt{6+\eta}-\sqrt{6+\eta/2}$. Contractivity of the completed decoder and its exact reverse benchmark identity imply

$$
\|M\rho-Y_T\|_1\ge\|\rho-Y\|_1-\|\rho-\mathcal D_\sigma M\rho\|_1
>\sqrt{6+\eta/2}\sqrt\Delta
\ge\sqrt{6+\eta/2}\sqrt{\Delta_T}.
\tag{232.7}
$$

If $\Delta_T=0$, supported Petz equality would give $M\rho=Y_T$, contradicting the strict lower bound. This transports a seed as a hypothesis and constructs none. $\square$

## 233. Final proof bytes, independent review and the remaining boundaries

The author's final [qubit proof](../next-petz-diagonal-cq-noncommuting-20261204/proof.txt), [higher-retained-rank proof](../next-petz-diagonal-cq-noncommuting-20261204/higher-retained-rank.txt) and [chart-free proof](../next-petz-diagonal-cq-noncommuting-20261204/chart-free.txt) are preserved without editing, alongside the [independent qubit audit](../next-petz-diagonal-cq-noncommuting-20261204/independent-audit.txt), [extension audit](../next-petz-diagonal-cq-noncommuting-20261204/oracle-extensions-audit.txt) and [closure note](../next-petz-diagonal-cq-noncommuting-20261204/audit-closure.txt). The [input manifest](../next-petz-diagonal-cq-noncommuting-20261204/input-manifest.json) records their exact hashes and the qubit audit's target hash. Statements in the earlier qubit proof about still-needed charts or higher dimensions describe that stage; the subsequent supplied extension proofs establish the further scopes stated here.

The independent qubit audit approves the affinity and heterogeneous grouping proof, including complex phases, exact supports and the decoder. Its bounded numerical replay corroborates conventions; the analytic proof establishes uniformity. The extension audit accepts the higher-rank mechanism and the additive/low-coordinate decoder strategy but originally withholds full closure over a logarithmic constant, cross-pair aggregation and inherited dependencies. The final chart-free text and closure note address those points. The publishing session independently checked (231.4): the original stronger logarithm follows from the displayed pointwise upper bound; the audit's weaker logarithm with $1-\eta$ is valid but unnecessary. It independently checked (231.6): losses sum over labels for one fixed position pair, and the finite number of distinct pairs is charged only in the final dimension-dependent constant. The auxiliary pinch is applied to the source-versus-environment-pinch relative entropy, so preservation of its retained marginal is not required. No subsequent oracle approval of the final publication is claimed.

The remaining dependencies are explicit in the source: the complete supported Sylvester identity and residual range are §209 and (226.6); the signed decoder and conditional-loss identities are (201.4)–(201.7) and (226.5); the exact source-mass rescaling for every pair is (229.5); the higher-dimensional signed nets are proved in Lemma 230.1, without importing a qubit residual constant. Every original benchmark is the supported ordinary Petz return of the aggregate original $P$ for the actual reference; $Y_T$ uses the actual grouped reference and the same physical retained pair. None is a rotated recovery benchmark or a fitted source.

The classification is repository-derived ordinary mathematics, without an external priority claim. Background inputs are data processing, supported Petz equality, pinching relative entropy identities, classical chain rules, Pinsker and finite-dimensional norm packing. Production used the persistent author workspace, its independently supplied audits, and one linked source-theory publication worktree with canonical append and scoped ingest. No new parallel audit or formal verification is represented by this publication.

The scope is precise. Theorem 227.1 and Theorem 229.1 have no environment-dimension dependence in their ordinary bounds. Grouping fixes the actual core dimension $n$. Theorems 228.1 and 230.2 retain a common two-sided diagonal relative chart but impose no aggregate population floor. Theorem 232.1 removes that chart, permits varying supports and zeros in individual $T_j$, and assumes aggregate $p_k\ge\kappa$; this is population control in the displayed basis, not a positive eigenvalue bound on $P$. It permits singular $P$, arbitrary conditional ranks, arbitrarily small positive eigenvalues of faithful $Q$, and exact zero reference profiles. Zero source populations force zero incident source coherences. A zero reference coordinate forces zero supported source rows and columns. At zero grouped mean every positively weighted member is zero. All inverse branches use only actual supports; the off-support reset never enters an estimate.

The diagonal reference class here is narrower than §220's paired-block family, whose reference blocks may have arbitrary off-diagonal entries compatible with positivity, physical marginal and the relative chart. Theorem 223.1 already treats that broader family when aggregate $P,Q$ commute, including §224's entangled references. The new noncommuting-retained results apply to jointly diagonal references. They do not prove grouping for arbitrary off-diagonal paired-block references with noncommuting $P,Q$, or for references without the stated physical block structure.

Uniform removal of $\kappa$ from chart-free grouping, grouping uniform in an unbounded core, arbitrary $\Gamma$ rank in the unrestricted problem, unrestricted ambient count-free equivalences, tensor-power or collective claims, existence of strict score-above-six seeds, and unrestricted $C(2)$ and $C(3)$ remain open. This batch neither resolves the sharp-six problem nor promotes a diagonal-reference upper bound to an unrestricted one. These are ordinary source proofs and candidate formalization inputs, with no Lean-kernel verification, frozen coverage or official formal acceptance asserted.

## 追加锚（本行以下为增补区）

## 234. Noncommuting physical blocks: scope and supported identities

This batch continues the canonical manuscript at `8787397090075038863f9b12c21526f9e318f317`, the merge of source-theory PR #389. That revision ends with the mathematical §§226–232 and the provenance section §233. The present numbering therefore starts at §234. Sections 234–235 give a fully coupled environmental loss budget; §§236–238 reject one precise full-likelihood-gap extension and compute its actual loss and decoder; §239 proves corrected curvature along the entire displayed collapsing family; §§240–243 study the binary tensor experiment on those same physical states. Section 244 distinguishes the independent review and two Pro receipts and records the remaining questions. Existing source bytes, numbering, attributions and historical qualifications remain unchanged.

Let $R=\mathbb C^2$, $K=\mathbb C^n$ with a fixed classical basis, and identify operators preserving that basis with direct sums of retained two-by-two blocks. This is a permutation of physical tensor coordinates. Let $B=\bigoplus_iB_i$ be a density, $E_i=\operatorname{supp}B_i$, $E=\bigoplus_iE_i$, and

$$
Q=\sum_iB_i>0,\qquad
cB\le T_j\le CB,\qquad \operatorname{Tr}_KT_j=Q,
\qquad 0<c\le C<\infty.
\tag{234.1}
$$

Each $T_j$ preserves these physical $K$ blocks, but $B_i,T_{j,i}$ need not be diagonal on $R$. Use the actual heterogeneous experiment

$$
\rho=\bigoplus_j\alpha_j\rho_j,\quad
\sigma=\bigoplus_j\beta_jT_j,\quad
\beta_j>0,\quad\alpha_j\ge0,\quad
\sum_j\alpha_j=\sum_j\beta_j=1,
\quad P=\sum_j\alpha_j\operatorname{Tr}_K\rho_j>0,
\quad \Delta=D(\rho\Vert\sigma)-D(P\Vert Q).
\tag{234.2}
$$

Positive-source conditionals are supported on $E$ and may have coherence between different $K$ blocks. At zero source weight choose any supported conditional. The aggregate retained states $P,Q$ are faithful and need not commute. There is no positive lower bound on their spectra or the nonzero spectra of $B$. The budget below is not asserted here for singular aggregate $P$.

Write $\ell_j=\alpha_j/\beta_j$, $M_j=\max(1,\ell_j)$ and $L=Q^{-1/2}PQ^{-1/2}\otimes I_K$. The ordinary return is $\Phi(T)=\sqrt T L\sqrt T$. Logarithms are natural. The notation $\|\cdot\|_1$ means full trace norm, $\|\cdot\|_2$ means Hilbert–Schmidt norm, and $|J|_B=\|B^{-1/2}JB^{-1/2}\|$ uses the supported inverse. Retained operators in physical products carry $I_K$.

For a deterministic grouping of the original external label, keep $R,K$ unchanged. With the actual quantities $\beta_b,\lambda_j,S_b,X_b,\bar F_b,W_b$ of (201.3), the supported branches $\sqrt{\lambda_j}V_j$, $V_j=\sqrt{T_j}S_b^{-1/2}$, satisfy

$$
\begin{gathered}
\sum_{j\in b}\lambda_jV_j^*V_j=I_E,\qquad
V_j\Phi(S_b)V_j^*=\Phi(T_j),\\
X_b=\beta_b[\Phi(S_b)+\bar F_b+W_b],\qquad
\mathcal D_\sigma(Y_T)=Y,\qquad
0\le\Delta_T\le\Delta.
\end{gathered}
\tag{234.3}
$$

The reset on the complement of the grouped reference support completes the decoder to a CPTP map. It vanishes on the inputs used here. Completeness gives contraction of the full weighted cell channel on supported Hermitian matrices; individual $V_j$ need not be contractions. These are the inherited physical identities of §§201 and 226. No forward identity $MY=Y_T$ is assumed. None of the fitted coefficients introduced next is a replacement for the physical source or decoder.

## 235. A whole-axis coupled quadratic with an exact heterogeneous budget

For $u>0$, let $K_u$ solve $QK_u+uK_uP=P$. For supported Hermitian blocks $Z_i$ define

$$
\begin{aligned}
e_i(Z_i)^2&=\min_{\substack{X_i=X_i^*\\X_i=E_iX_iE_i}}
\int_0^\infty
\left\|(CB_i+uI_2)^{-1/2}
\big[(I_2-uK_u)X_i-Z_iK_u\big]\right\|_2^2\,du,\\
e_B(Z)^2&=\sum_i e_i(Z_i)^2.
\end{aligned}
\tag{235.1}
$$

The inverse in the integrand is a full inverse for $u>0$. One matrix $X_i$ is fitted on the entire shift axis. It is Hermitian and supported, with no positivity or normalization requirement. Throughout this batch $e_B$ denotes (235.1), the coupled quadratic called $e_B$ in the supplied proof and review. It is a new observable, distinct from the commuting block seminorm (220.3); no identification of those two formulas is claimed.

**Theorem 235.1 (Coupled heterogeneous entropy budget).** Under (234.1)–(234.2),

$$
\boxed{\quad
\sum_j\frac{\beta_j}{M_j}e_B(T_j)^2\le\Delta,\qquad
\sum_j\beta_je_B(T_j)
\le\sqrt{[1+\operatorname{TV}(\alpha,\beta)]\Delta}
\le\sqrt{2\Delta}.
\quad}
\tag{235.2}
$$

Here $\operatorname{TV}(\alpha,\beta)=\frac12\sum_j|\alpha_j-\beta_j|$. For matched weights the linear constant is one. All constants are independent of positive spectral minima and the number of physical blocks and labels. No optimality claim for the constants is needed.

*Proof.* Apply the full supported physical identity (209.3) once to the channel tracing out both label and $K$, with the aggregate $P,Q$. On label $j$ put

$$
S_j=\ell_j\rho_j,\quad
\mathcal E_{j,u}=S_j-T_jK_u-uK_uS_j,\quad
H_{j,u}=L_{T_j}+uR_{S_j}.
$$

Both the residual and its superoperator in the full identity scale by $\beta_j$. Therefore

$$
\Delta=\sum_j\beta_j\int_0^\infty
\langle\mathcal E_{j,u},H_{j,u}^{\dagger}\mathcal E_{j,u}\rangle\,du.
\tag{235.3}
$$

The range condition includes singular sources and references. In a left eigenbasis of $T_j$ and right eigenbasis of $S_j$, a kernel entry of $H_{j,u}$ has $t_m=s_n=0$; every term of $S_j-T_jK_u-uK_uS_j$ then vanishes in that entry. This also covers $\ell_j=0$, when the residual is $-T_jK_u$.

Since $\rho_j\le I$,

$$
0\le H_{j,u}\le G_{j,u}:=M_j(CL_B+uI_{\rm mat}),\qquad G_{j,u}>0.
$$

For a residual $\mathcal E\in\operatorname{ran}H$, completing the square on that range gives

$$
\langle\mathcal E,H^\dagger\mathcal E\rangle
=\sup_X\{2\operatorname{Re}\langle\mathcal E,X\rangle-\langle X,HX\rangle\}
\ge\langle\mathcal E,G^{-1}\mathcal E\rangle.
\tag{235.4}
$$

The kernel component contributes zero. Thus this comparison does not order Moore–Penrose inverses on different supports. Its right side is $M_j^{-1}\|(CB+uI)^{-1/2}\mathcal E_{j,u}\|_2^2$.

Distinct physical $K$ matrix blocks are orthogonal for this row weight. Discard the off-diagonal $K$ blocks. Although $K_u$ need not preserve each $E_i$, $K_u\otimes I_K$ preserves the physical $K$ blocks. The diagonal residual in block $i$ has the form in (235.1) with the admissible constant matrix $X_i=\ell_j(\rho_j)_{ii}$. Minimizing and integrating proves the squared budget. Weighted Cauchy–Schwarz gives the other assertions because

$$
\sum_j\beta_jM_j=\sum_j\max(\alpha_j,\beta_j)
=1+\operatorname{TV}(\alpha,\beta)\le2.
$$

No conditional retained marginal has been substituted for $P$. $\square$

**Proposition 235.2 (Finite real Gram formula).** Formula (235.1) is an explicit quadratic seminorm obtained by a real Schur complement with at most four fitted variables per physical block.

*Proof.* On the real Hermitian coefficient space supported on $E_i$, let $\mathcal A_uX=(I-uK_u)X$, $\mathcal C_uZ=ZK_u$, and let $W_i(u)$ be left multiplication by $(CB_i+uI_2)^{-1}$. The target is the realification of all complex two-by-two matrices. Form

$$
\mathsf A_i=\int\mathcal A_u^*W_i\mathcal A_u\,du,\quad
\mathsf J_i=\int\mathcal A_u^*W_i\mathcal C_u\,du,\quad
\mathsf C_i=\int\mathcal C_u^*W_i\mathcal C_u\,du.
$$

All adjoints are real adjoints on the stated spaces. The functional expands as $\langle X,\mathsf A_iX\rangle-2\langle X,\mathsf J_iZ\rangle+\langle Z,\mathsf C_iZ\rangle$. Thus

$$
e_i(Z)^2=\langle Z,(\mathsf C_i-\mathsf J_i^*\mathsf A_i^{-1}\mathsf J_i)Z\rangle,
\qquad X_* =\mathsf A_i^{-1}\mathsf J_iZ.
\tag{235.5}
$$

For a nonempty block, the small-$u$ contribution on supported rows gives $\mathsf A_i>0$, since $\mathcal A_0X=X$. An empty block contributes zero and needs no nontrivial inverse. Near zero $K_u$ is bounded because $Q>0$. Outside $E_i$, rows of $\mathcal A_uX$ are $O(u)$, rows of $ZK_u$ vanish, and the possible weight $1/u$ is integrable against these squares. Supported rows have bounded weights for each fixed $B$. At infinity, faithfulness of $P,Q$ gives $K_u=I/u+O(u^{-2})$, so both coefficient maps are $O(u^{-1})$ and the weighted Gram integrands are $O(u^{-3})$. This proves convergence, attainment, and positivity of the Schur complement, including rank-one $B_i$.

In mixed eigenbases, $\langle q_r|K_u|p_s\rangle=\langle q_r|p_s\rangle/(u+q_r/p_s)$. The finite Gram entries are therefore rational integrals, evaluated by partial fractions and logarithms with continuous repeated-pole limits. The whole positive shift axis is retained. $\square$

## 236. A precise full-likelihood-gap replacement fails even with uniform faithfulness

To specify the rejected extension, take a diagonal chart in a $Q$ eigenbasis, $B_i=\operatorname{diag}(A_i,D_i)$, and put

$$
m_i^2=\frac{D_i}{A_i+D_i},\qquad
\kappa=\lambda_{\max}(Q^{-1/2}PQ^{-1/2})-
\lambda_{\min}(Q^{-1/2}PQ^{-1/2}),\qquad
e_{\rm gap}(Z)^2=\kappa^2\sum_i m_i^2|(Z_i)_{01}|^2.
\tag{236.1}
$$

Empty blocks contribute zero. This substitutes the full noncommuting likelihood gap for the commuting contrast in (220.3), in the prescribed physical $Q$ basis. Diagonalizing the likelihood while leaving the physical chart notionally diagonal would change the candidate.

**Proposition 236.1 (Uniformly faithful budget obstruction).** No positive coefficient $\gamma(c,C,n)$ can make $\gamma\sum_j\beta_je_{\rm gap}(T_j)^2/M_j\le\Delta$ hold throughout this class. The failure already occurs with one external label, two original physical $K$ blocks, and uniform positive spectral floors for every state involved.

*Proof.* Fix $\eta=t=1/2$. For $0<\delta\le1/2$ put $a=(1+\delta)/2$, $b=(1-\delta)/2$, $Q_\delta=\operatorname{diag}(a,b)$, $P=(I+\eta X)/2$, and, for physical block sign $s=\pm1$,

$$
B_s=Q_\delta/2,\quad
T_s=Q_\delta/2+s\,t\sqrt{ab}\,X/2,\quad
\omega_s=(I+\eta X)(I+stX)/4,\quad
T=T_+\oplus T_-,\quad\omega=\omega_+\oplus\omega_-.
\tag{236.2}
$$

The external weights are $\alpha=\beta=1$. Source block traces need not be equal. Their eigenvalues are $(1+\eta\epsilon)(1+st\epsilon)/4$, $\epsilon=\pm1$, and they sum to $P$. The references sum to $Q_\delta$, obey $(1-t)B\le T\le(1+t)B$, and have a uniform positive floor. The source is fixed and faithful. Also $\|[P,Q_\delta]\|_1=\eta\delta>0$; $Q_\delta$ is nondegenerate at every actual $\delta>0$.

Let $f(x)=\operatorname{atanh}(x)/x$ and $v_\delta=\sqrt{t^2+(1-t^2)\delta^2}$. Direct block logarithms give

$$
\Delta_\delta
=t^2[f(t)-\sqrt{1-\delta^2}\,f(v_\delta)],\qquad
0\le\Delta_\delta\le t^2f(t)\delta^2.
\tag{236.3}
$$

Indeed

$$
\log T_s=[\tfrac12\log(1-v_\delta^2)-\log4]I
+f(v_\delta)[\delta Z+st\sqrt{1-\delta^2}X].
$$

The source has zero $Z$ expectation and $\sum_s s\operatorname{Tr}(\omega_sX)=t$. The scalar change $\frac12\log(1-\delta^2)$ cancels the retained reference logarithmic change. At $\delta=0$ the pair is sufficient, yielding the first equality. Data processing gives nonnegativity. Since $f$ is increasing and $v_\delta\ge t$, the upper bound follows from $1-\sqrt{1-\delta^2}\le\delta^2$.

On the other hand,

$$
\kappa_\delta^2=\frac{4\delta^2}{(1-\delta^2)^2}
+\frac{4\eta^2}{1-\delta^2}\ge4\eta^2,\qquad
e_{\rm gap}(T)^2=\kappa_\delta^2t^2ab^2/2
\ge\eta^2t^2/16.
\tag{236.4}
$$

Thus any proposed $\gamma>0$ fails when $0<\delta<\min\{1/2,\eta\sqrt{\gamma/(16f(t))}\}$. Exchanging the $Q$ coordinates, or taking a symmetric larger environmental weight, leaves a positive metric limit. Each $\delta>0$ has its own fixed nondegenerate $Q$ eigenbasis; freedom at the limiting degenerate $Q_0$ does not repair the examples. The one-label grouping decoder here is the identity. $\square$

For the corrected (235.1), with any valid fixed $C$ and in particular $C=2$, Theorem 235.1 instead gives $e_B(T)\le t\sqrt{f(t)}\,\delta$. It preserves the near-sufficiency cancellation missed by (236.1).

## 237. Actual collapsing-family Hessian and Jensen obstructions for the gap candidate

Use Pauli matrices $X=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ and $Y=\left(\begin{smallmatrix}0&-i\\i&0\end{smallmatrix}\right)$. For $0<b<1/4$, $a=1-b$, $x=\sqrt{ab}$ and $0<\eta<1$, set

$$
\begin{gathered}
Q=\operatorname{diag}(a,b),\qquad P=Q+\eta xX,\qquad
Q^{-1/2}PQ^{-1/2}=I+\eta X,\qquad\kappa=2\eta,\\
B=(Q/2)\oplus(Q/2),\quad z=x/2,\quad
J=(zY)\oplus(-zY),\quad r=(P/2)\oplus(P/2),\quad T_s=B+sJ.
\end{gathered}
\tag{237.1}
$$

These are the original physical $R=K=\mathbb C^2$. We have $\operatorname{Tr}_KJ=0$, $|J|_B=1$, $\det P=ab(1-\eta^2)>0$, and $\|[P,Q]\|_1=2\eta x(a-b)>0$. For $|s|\le1/2$, $T_s$ is faithful, has marginal $Q$, and lies in $\frac12B\le T_s\le\frac32B$.

**Proposition 237.1 (Exact same-direction and actual-cell failure).** The candidate (236.1) cannot satisfy a spectrum-independent bound of the form

$$
\|D^2\Phi(T)[J,J]\|_1
\le H(c,C,n)[|J|_B e_{\rm gap}(J)+|J|_B^2e_{\rm gap}(T)].
\tag{237.2}
$$

Nor can it give a uniform actual Jensen certificate at any fixed positive relative radius.

*Proof.* For a positive matrix $M$ with real diagonal and imaginary off-diagonal, the two-by-two root formula (218.3) gives $\sqrt M X\sqrt M=\sqrt{\det M}\,X$. Hence in either physical block $k=0,1$,

$$
\Phi(T_s)_k=(T_s)_k+\eta z\sqrt{1-s^2}\,X,\qquad
\Phi(B)=r,\qquad
\|D^2\Phi(B)[J,J]\|_1=2\eta x.
\tag{237.3}
$$

Here $m_0^2=m_1^2=b$, so

$$
e_{\rm gap}(B)=0,\qquad e_{\rm gap}(J)=\eta\sqrt{2a}\,b,
\qquad \frac{\|D^2\Phi(B)[J,J]\|_1}{e_{\rm gap}(J)}=\sqrt{2/b}.
\tag{237.4}
$$

Every proposed $H>0$ fails at $0<b<\min\{1/4,2/H^2\}$. Any added diagonal-departure quadratic vanishing on $B$ and zero-diagonal directions also vanishes on this $B,J$.

For the actual two-label experiment take external labels $j=\pm1$, $\alpha_j=\beta_j=1/2$, $\rho_j=r$, and $T_j=T_{jt}$, $0<t\le1/2$. Erase just $j$. The actual cell reference is $B$ and its source is $r$. Consequently

$$
W=\tfrac12[\Phi(T_t)+\Phi(T_{-t})]-\Phi(B),\quad
W_k=\eta z(\sqrt{1-t^2}-1)X,\quad
\|W\|_1=2\eta x(1-\sqrt{1-t^2}).
\tag{237.5}
$$

Since $e_{\rm gap}(T_{\pm t})=t e_{\rm gap}(J)$,

$$
\frac{\|W\|_1}{t\sum_j\beta_je_{\rm gap}(T_j)}
=\frac{\sqrt2(1-\sqrt{1-t^2})}{t^2\sqrt b}
\ge\frac1{\sqrt{2b}}.
\tag{237.6}
$$

For fixed $t$, even a finite coefficient depending arbitrarily on $c,C,n,t$ cannot bound this actual drift by $\sum_j\beta_je_{\rm gap}(T_j)$. Both physical $K$ blocks and both external label weights have been included. $\square$

## 238. True entropy scale and the completed decoder on the same physical states

**Proposition 238.1 (Exact loss and actual reconstruction).** For the two-label experiment in §237, put $M_t=Q+txY$. Its true loss and full source decoder error are

$$
\Delta=D(Q\Vert M_t)>0,\qquad
q_{\rm dec}=\|\rho-\mathcal D_\sigma\rho_T\|_1
=2x\sqrt{t^2+\eta^2(1-\sqrt{1-t^2})^2}.
\tag{238.1}
$$

For fixed $t>0$, as $b\downarrow0$,

$$
\Delta=t^2b\log(1/b)+O_t(b),\qquad
\frac{q_{\rm dec}}{\sqrt\Delta}\longrightarrow0,\qquad
\frac{\|W\|_1}{t\sqrt\Delta}\longrightarrow0.
\tag{238.2}
$$

*Proof.* The physical reference blocks are $M_t/2,M_{-t}/2$. Their logarithms have equal diagonals and opposite imaginary off-diagonals. Since $P,Q$ have the same diagonal and the off-diagonal of $P$ is real, $\operatorname{Tr}P\log M_{\pm t}=\operatorname{Tr}Q\log M_t$. The actual block entropy, after subtracting $D(P\Vert Q)$, is therefore $D(Q\Vert M_t)$, independent of $\eta$.

For completeness set $d_t=\sqrt{(a-b)^2+4t^2ab}$ and $\lambda_+=(1+d_t)/2$, $\lambda_-=ab(1-t^2)/\lambda_+$. Spectral calculus gives

$$
\Delta=a\log a+b\log b-\tfrac12\log(\lambda_+\lambda_-)
-\frac{(a-b)^2}{2d_t}\log(\lambda_+/\lambda_-).
\tag{238.3}
$$

The small eigenvalue is $\lambda_-=b(1-t^2)+O_t(b^2)$ and its $Q$-weight is $b(1+t^2)+O_t(b^2)$. Inserting these into $\operatorname{Tr}Q\log M_t$, and using $a\log a+b\log b=b\log b+O(b)$, proves the logarithmic leading term in (238.2).

The actual grouped pair is $(r,B)$. It is sufficient: $\Phi(B)=r$, $D(r\Vert B)=D(P\Vert Q)$, so $\Delta_T=0$ and $Y_T=r$. Its completed decoder has external-label branches

$$
2^{-1/2}V_j,\qquad V_j=\sqrt{T_{jt}}B^{-1/2},\qquad
\tfrac12\sum_{j=\pm1}V_j^*V_j=I_4,
\qquad V_jrV_j^*=\Phi(T_{jt}).
\tag{238.4}
$$

The physical support is full, so the complementary reset is vacuous. Thus $\mathcal D_\sigma\sigma_T=\sigma$ and $\rho_{\rm rec}:=\mathcal D_\sigma\rho_T=Y$, generally different from $\rho$.

In normalized physical block $(j,k)$, with $j=\pm1$, $k=0,1$, define

$$
h_{jk}=j(-1)^k,\qquad v=\sqrt{1-t^2},\qquad
S_h=Q+htxY+\eta xvX.
\tag{238.5}
$$

The original source block is $P$, the original reference block is $Q+h_{jk}txY$, and the recovered source block is $S_{h_{jk}}$. Every block has actual weight $1/4$. Thus

$$
\rho=\bigoplus_{j,k}\tfrac14P,\qquad
\sigma=\bigoplus_{j,k}\tfrac14(Q+h_{jk}txY),\qquad
\rho_{\rm rec}=\bigoplus_{j,k}\tfrac14S_{h_{jk}},\qquad
\rho_T=\bigoplus_k\tfrac12P,\quad\sigma_T=\bigoplus_k\tfrac12Q.
\tag{238.6}
$$

The two orthogonal Pauli components of $P-S_h$ give (238.1) after summing these actual weights. Equations (237.5) and (238.2) give the limiting ratios. The gap failures in §237 consequently refute the proposed metric bridge, not the standalone true-loss conclusion (215.4) or unrestricted physical grouping. $\square$

## 239. The corrected quadratic controls actual curvature along the entire collapsing line

Use the whole physical family (237.1), with $0<b<1/4$, $0<\eta<1$, and take $C=2$ in (235.1). This is a valid common upper chart bound for $|s|\le1/2$.

**Theorem 239.1 (Reviewer F1–F3: a finite lower bound and a stronger lower limit).** For this family,

$$
e_B(B)=0,\qquad e_B(T_s)=|s|e_B(J),\qquad
e_B(J)^2\ge\frac{\eta^2ab}{2160},\qquad
\liminf_{b\downarrow0}\frac{e_B(J)^2}{\eta^2ab}\ge\frac12
\quad\text{for each fixed }\eta.
\tag{239.1}
$$

The finite constant is uniform in both $b$ and $\eta$. The limiting statement is only a lower bound, not an evaluation of the full quadratic.

*Proof.* For $B_i=Q/2$, the fitted matrix $X_i=P/2$ has residual zero by the retained Sylvester equation. Thus $e_B(B)=0$, and the seminorm identity gives the assertion for $T_s$.

Because $P,Q,K_u$ are real, the residual from a real symmetric fitted coefficient is real, orthogonal in the real weighted Hilbert space to the imaginary residual of $zY$. Only a fitted coefficient $X_i=\xi Y$, $\xi\in\mathbb R$, can reduce the latter. Set $h_0=1-\eta^2$ and

$$
\begin{aligned}
d_0&=a(1+u)+bu(1+h_0u),&d_1&=b(1+u)+au(1+h_0u),\\
k_{01}&=\eta\sqrt{ab}/d_0,&k_{10}&=\eta\sqrt{ab}/d_1,\\
w_0&=(a+u)^{-1},&w_1&=(b+u)^{-1}.
\end{aligned}
\tag{239.2}
$$

Row-wise inversion of $QK_u+uK_uP=P$ gives these actual off-diagonal entries. After removing imaginary units, the two diagonal residual entries for $Z_i=zY$ are $zk_{10}-u\xi k_{01}$ and $u\xi k_{10}-zk_{01}$. Keep only these entries and allow $\xi$ to vary with $u$, a relaxation of the constant-coefficient minimum. Pointwise minimization yields

$$
z^2F_b(u),\qquad
F_b(u)=\frac{w_0w_1(k_{10}^2-k_{01}^2)^2}
{w_0k_{01}^2+w_1k_{10}^2}.
\tag{239.3}
$$

The factor $u>0$ cancels in this minimization. On $b\le u\le2b$,

$$
d_0\le3/2,\quad d_1\le9b/2,\quad
d_0-d_1=(a-b)(1-h_0u^2)\ge3/8,\quad
w_0\ge4/5,\quad w_1\ge w_0.
$$

For $r_u=k_{01}/k_{10}=d_1/d_0$, these bounds give $0<r_u<1$ and $1-r_u^2\ge1/4$. Consequently

$$
F_b=w_0k_{10}^2\frac{w_1}{w_0r_u^2+w_1}(1-r_u^2)^2
\ge k_{10}^2/40,\qquad
k_{10}^2\ge\frac{4\eta^2a}{81b}.
$$

One block contributes at least $\eta^2a^2b/3240$ after integration over $[b,2b]$. There are two identical block minima, so $e_B(J)^2\ge\eta^2a^2b/1620\ge\eta^2ab/2160$.

For the limiting claim set $u=bv$ with $v>0$. Then $d_0\to1$, $d_1/b\to1+v$, $w_0\to1$, $bw_1\to(1+v)^{-1}$, and

$$
\frac{bF_b(bv)}{\eta^2}\longrightarrow(1+v)^{-2}.
$$

Since $2z^2=ab/2$, positivity and Fatou's lemma applied to (239.3) give the lower limit $\frac12\int_0^\infty(1+v)^{-2}dv=1/2$. Discarded residual entries can add energy. This also strengthens the author's earlier $\liminf e_B(J)^2/(ab)\ge\eta^4/729$; its independent compact-interval argument is preserved in the companion proof. $\square$

**Theorem 239.2 (Reviewer F4–F5: actual line curvature and actual-mean Jensen bound).** Put $G=(4/3)^{3/2}$ and $K_*=2\sqrt{2160}\,G$. For every $|s|\le1/2$,

$$
\begin{aligned}
\|D^2\Phi(T_s)[J,J]\|_1
&=\frac{2\eta\sqrt{ab}}{(1-s^2)^{3/2}}
\le K_*e_B(J)\\
&\le K_*[|J|_Be_B(J)+|J|_B^2e_B(T_s)].
\end{aligned}
\tag{239.4}
$$

Homogeneity gives the same-direction form for scalar multiples of $J$. For arbitrary positive probabilities $\lambda_j$, $s_j\in[-1/2,1/2]$, actual mean $\bar s=\sum_j\lambda_js_j$ and actual cell radius $r_{\rm cell}=\max_j|s_j-\bar s|$,

$$
\left\|\sum_j\lambda_j\Phi(T_{s_j})-\Phi(T_{\bar s})\right\|_1
\le K_*r_{\rm cell}\sum_j\lambda_je_B(T_{s_j}).
\tag{239.5}
$$

*Proof.* Differentiate (237.3) twice and use (239.1). For the Jensen statement let $g(s)=\sqrt{1-s^2}$. Its second derivative has magnitude at most $G$ on the whole interval. The exact drift norm is

$$
2\eta\sqrt{ab}\,[g(\bar s)-\sum_j\lambda_jg(s_j)]
\le\eta\sqrt{ab}\,G\sum_j\lambda_j(s_j-\bar s)^2.
$$

The variance is at most $r_{\rm cell}\sum_j\lambda_j|s_j-\bar s|\le2r_{\rm cell}\sum_j\lambda_j|s_j|$. Apply (239.1) and $e_B(T_{s_j})=|s_j|e_B(J)$ to obtain (239.5).

This is realized by actual physical data: take matched external weights $\alpha_j=\beta_j=\lambda_j$ and common source conditional $r$ of (237.1). The retained pair is still $P,Q$, the actual cell reference is $T_{\bar s}$, and the branches $\sqrt{\lambda_j}\sqrt{T_{s_j}}T_{\bar s}^{-1/2}$ have adjoint products summing to $I_4$. They transport $\Phi(T_{\bar s})$ exactly to the label benchmarks. Theorem 235.1 also gives $\|W\|_1\le K_*r_{\rm cell}\sqrt\Delta$ for this physical cell. This uses its true source and mean, rather than a fitted conditional. $\square$

These results cover the entire line, uniformly as $b$ collapses and $\eta$ approaches zero through positive values. They do not prove the same Hessian form for arbitrary noncommuting retained pairs, arbitrary common block charts, or other zero-marginal directions.

## 240. Exact binary fidelity and the physical product decoder

In §§240–243 keep exactly the original and grouped states (238.6), with fixed $0<\eta<1$ and $0<t\le1/2$. Let $b\downarrow0$ and $N=N(b)\ge1$ be an arbitrary integer sequence. The notation $\omega^{\otimes N}$ always means the actual physical product state, including its classical flags. Define root fidelity, statistical trace distance, and purified distance by

$$
F(A,B)=\|\sqrt A\sqrt B\|_1,\qquad
\mathsf T(A,B)=\tfrac12\|A-B\|_1,\qquad
\mathsf P(A,B)=\sqrt{1-F(A,B)^2}.
\tag{240.1}
$$

For normalized states, Fuchs–van de Graaf means $1-F\le\mathsf T\le\sqrt{1-F^2}$; in particular $\mathsf P\le\sqrt{2\mathsf T}$. Thus $F^2$, rather than $F$, is squared fidelity. The single-copy $q_{\rm dec}$ in §238 is a full trace norm.

**Proposition 240.1 (Three exact squared fidelities).** Set $u_\eta=\sqrt{1-\eta^2}$, $v=\sqrt{1-t^2}$ and $g=1-v>0$. Then

$$
\begin{aligned}
F(\rho,\rho_{\rm rec})^2&=1-2abg,\\
F(\rho,\sigma)^2&=1-2ab(1-u_\eta v),\\
F(\rho_T,\sigma_T)^2&=1-2ab(1-u_\eta).
\end{aligned}
\tag{240.2}
$$

*Proof.* For normalized qubits $A,B$, $F(A,B)^2=\operatorname{Tr}(AB)+2\sqrt{\det A\det B}$. Indeed the two singular values of $\sqrt A\sqrt B$ have squared sum $\operatorname{Tr}(AB)$ and product $\sqrt{\det A\det B}$. In the present states

$$
\det P=ab u_\eta^2,\quad
\det(Q+htxY)=abv^2,\quad
\det S_h=ab u_\eta^2v^2,\quad
\operatorname{Tr}(PS_h)=a^2+b^2+2\eta^2abv.
$$

Also $\operatorname{Tr}[P(Q+htxY)]=\operatorname{Tr}(PQ)=a^2+b^2$. This proves all conditional formulas. For common classical weights $w_l$, root fidelity is $\sum_lw_lF(A_l,B_l)$, not a sum of squared fidelities. Here the conditional values are independent of both $j$ and $k$, so the actual weights $1/4$ or $1/2$ sum to one without another factor. $\square$

**Corollary 240.2 (Product reconstruction in the true loss window).** Let

$$
e_{{\rm dec},N}=\mathsf T(\rho^{\otimes N},\rho_{\rm rec}^{\otimes N}).
$$

The product completed decoder recovers the reference exactly and satisfies

$$
1-(1-2abg)^{N/2}\le e_{{\rm dec},N}
\le\sqrt{1-(1-2abg)^N}\le\sqrt{2Nabg}.
\tag{240.3}
$$

If $N\Delta=O(1)$, then $Nb=O(1/\log(1/b))$ and $e_{{\rm dec},N}=O_t(1/\sqrt{\log(1/b)})\to0$. The actual binary experiments are asymptotically equivalent in both directions on this window.

*Proof.* Apply product multiplicativity and (240.1) to the first line of (240.2). Use $1-(1-z)^N\le Nz$. Equation (238.2) gives the stated relation between the windows. The product forward label erasure is exact on both hypotheses; the product reverse decoder has only the displayed source error. This conclusion follows from physical fidelity, not from telescoping the full one-copy trace error. $\square$

## 241. Intrinsic lower bounds against arbitrary collective reconstruction

Define the reverse deficiency of this known binary experiment by

$$
\delta_N=\inf_{\mathcal R_N\ {\rm CPTP}}
\max\{\mathsf T(\mathcal R_N(\rho_T^{\otimes N}),\rho^{\otimes N}),
\mathsf T(\mathcal R_N(\sigma_T^{\otimes N}),\sigma^{\otimes N})\}.
\tag{241.1}
$$

The infimum is over a single channel for both hypotheses on the full grouped input and original output spaces. It permits arbitrary collective processing and need not preserve any block decomposition. The forward deficiency is zero. In particular $\delta_N\le e_{{\rm dec},N}$.

**Theorem 241.1 (Finite positive $Nb$ obstruction).** Put

$$
p_N=\sqrt{1-[1-2ab(1-u_\eta v)]^N},\qquad
p_{T,N}=\sqrt{1-[1-2ab(1-u_\eta)]^N}.
$$

Then $\delta_N\ge(p_N-p_{T,N})^2/8$. If $Nb\to\ell\in(0,\infty)$,

$$
\liminf\delta_N\ge\frac18
\left[\sqrt{1-e^{-2\ell(1-u_\eta v)}}
-\sqrt{1-e^{-2\ell(1-u_\eta)}}\right]^2>0.
\tag{241.2}
$$

*Proof.* If one reconstruction has maximum half-trace error $e$, each reconstructed state is at purified distance at most $\sqrt{2e}$ from its target. Contractivity bounds the purified distance between its two outputs by $p_{T,N}$. The triangle inequality gives $p_N\le p_{T,N}+2\sqrt{2e}$. Here $p_N>p_{T,N}$ because $0<u_\eta$ and $v<1$. Take the infimum and then use $ab\sim b$ in the product powers. The limiting difference is strictly positive. The argument imposes no product or label restriction on the reconstruction. $\square$

**Lemma 241.2 (Physical pure-block approximation and the sharp-order lower bound).** For fixed $\eta,t$, as $b\downarrow0$ and $Nb\to0$,

$$
\begin{aligned}
\mathsf T(\rho^{\otimes N},\sigma^{\otimes N})
&=(\sqrt{\eta^2+t^2}+o(1))\sqrt{Nb},\\
\mathsf T(\rho_T^{\otimes N},\sigma_T^{\otimes N})
&=(\eta+o(1))\sqrt{Nb},\\
\liminf\frac{\delta_N}{\sqrt{Nb}}
&\ge\frac{\sqrt{\eta^2+t^2}-\eta}{2}>0.
\end{aligned}
\tag{241.3}
$$

In particular $\delta_N=\Theta(\sqrt{Nb})$ in this regime, using (240.3).

*Proof.* For $|c|<1$ set

$$
M_c=\begin{pmatrix}a&\bar c\sqrt{ab}\\c\sqrt{ab}&b\end{pmatrix},\qquad
\psi_c=\begin{pmatrix}\sqrt{1-|c|^2b}\\c\sqrt b\end{pmatrix}.
\tag{241.4}
$$

The vector is normalized. Comparing its projector to $M_c$ gives diagonal error $O(b)$ and off-diagonal error $O(b^{3/2})$, so $\mathsf T(M_c,|\psi_c\rangle\langle\psi_c|)=O(b)$ uniformly over the fixed finite set $c\in\{\eta,0,it,-it\}$. Preserve every actual classical weight. Telescoping within products and averaging the identical uniform estimates over label strings cost $O(Nb)$ for either hypothesis, on both original and grouped spaces.

The pure squared overlaps are exactly

$$
|\langle\psi_\eta,\psi_0\rangle|^2=1-\eta^2b,\qquad
|\langle\psi_\eta,\psi_{iht}\rangle|^2
=1-(\eta^2+t^2)b+2\eta^2t^2b^2.
\tag{241.5}
$$

With the convention for $Y$ in §237, the physical reference has $c=iht$, where $h=j(-1)^k$. The overlap modulus is independent of this sign, although the target vector is not. For pure states the trace distance is $\sqrt{1-|\langle\psi,\phi\rangle|^2}$. In each product classical block the squared overlap is the corresponding expression in (241.5) raised to $N$. Their weighted trace distances therefore give the first two assertions after an $O(Nb)=o(\sqrt{Nb})$ error. The expansion $(1-cb+O(b^2))^N=1-cNb+o(Nb)$ holds along every sequence under consideration, including bounded $N$.

For any reconstruction of maximum error $e$, trace-distance contractivity and the triangle inequality give

$$
2e\ge\mathsf T(\rho^{\otimes N},\sigma^{\otimes N})
-\mathsf T(\rho_T^{\otimes N},\sigma_T^{\otimes N}).
\tag{241.6}
$$

Taking the infimum proves the lower bound for arbitrary collective maps. $\square$

## 242. The exact small-window leading coefficient is physically attainable

**Theorem 242.1 (Sharp collective binary deficiency).** For fixed $0<\eta<1$, $0<t\le1/2$, and every integer sequence $N(b)\ge1$ with $b\downarrow0$ and $Nb\to0$,

$$
\boxed{\quad
\delta_N=\frac{\sqrt{\eta^2+t^2}-\eta}{2}\sqrt{Nb}
+o(\sqrt{Nb}).\quad}
\tag{242.1}
$$

No assumption $N\to\infty$ is needed. The reconstruction achieving the coefficient is one physical CPTP channel for the two actual mixed hypotheses.

*Proof.* Define the acute angles of the pure-block approximants by

$$
\begin{aligned}
\theta_{\rm in}&=\arccos(1-\eta^2b)^{N/2},\\
\theta_{\rm out}&=\arccos[1-(\eta^2+t^2)b+2\eta^2t^2b^2]^{N/2},\\
\alpha_{\rm ang}&=(\theta_{\rm out}-\theta_{\rm in})/2.
\end{aligned}
\tag{242.2}
$$

For sufficiently small $b$, $0<\theta_{\rm in}<\theta_{\rm out}$, and

$$
\theta_{\rm in}=\eta\sqrt{Nb}+o(\sqrt{Nb}),\qquad
\theta_{\rm out}=\sqrt{\eta^2+t^2}\sqrt{Nb}+o(\sqrt{Nb}).
\tag{242.3}
$$

Fix a physical output flag string $\ell=((j_1,k_1),\ldots,(j_N,k_N))$ and signs $h_r=j_r(-1)^{k_r}$. Its target vectors are $A=\psi_\eta^{\otimes N}$ and $B_\ell=\bigotimes_r\psi_{ih_rt}$. Choose the irrelevant global phase of $B_\ell$ so that $\langle A,B_\ell\rangle=\cos\theta_{\rm out}>0$. Put

$$
e_\ell=\frac{B_\ell-\cos\theta_{\rm out}A}{\sin\theta_{\rm out}},\quad
A_\ell'=\cos\alpha_{\rm ang}A+\sin\alpha_{\rm ang}e_\ell,\quad
B_\ell'=\cos(\theta_{\rm out}-\alpha_{\rm ang})A
+\sin(\theta_{\rm out}-\alpha_{\rm ang})e_\ell.
\tag{242.4}
$$

Both vectors are normalized; each is at pure-state half-trace distance $\sin\alpha_{\rm ang}$ from its corresponding target. Their inner product is $\cos(\theta_{\rm out}-2\alpha_{\rm ang})=\cos\theta_{\rm in}$. Thus their Gram matrix is exactly that of the grouped pure pair $u=\psi_\eta^{\otimes N}$ and $v_0=\psi_0^{\otimes N}$, with suitable phases. The linear map $V_\ell$ sending $u$ to $A_\ell'$ and $v_0$ to $B_\ell'$ is an isometry on their common two-dimensional input span: equality of Gram matrices preserves the norm of every linear combination.

Let $\Pi$ be the projection onto this input span, and choose any output density $\tau_\ell$. The full-space map

$$
\mathcal C_\ell(Z)=V_\ell\Pi Z\Pi V_\ell^*
+\operatorname{Tr}[(I-\Pi)Z]\tau_\ell
\tag{242.5}
$$

is CPTP. The first term has trace $\operatorname{Tr}(\Pi Z)$ and the reset supplies the complement. It is the same channel for both inputs.

To construct the physical reconstruction, first read the retained classical $K$ string, leaving its actual uniform law intact, then sample the erased $j$ string independently with its original uniform law, and use $\mathcal C_\ell$ on the retained quantum input. A preliminary dephasing on $K$ defines this operation on all inputs and fixes both physical hypotheses. Output the flags together with the reconstructed quantum state. The output flag law is exactly $4^{-N}$ per $\ell$. The actual sign $j_r(-1)^{k_r}$ determines $B_\ell$ and the conditional map; it has not been replaced by $j_r$ alone. Every conditional pure-state error equals $\sin\alpha_{\rm ang}$, so averaging introduces no additional factor.

Finally replace the grouped mixed input by its pure approximant and the original pure target by its mixed state. Lemma 241.2, contractivity, and the triangle inequality give, for both hypotheses under this single channel,

$$
\delta_N\le\sin\alpha_{\rm ang}+O(Nb)
=\left[\frac{\sqrt{\eta^2+t^2}-\eta}{2}+o(1)\right]\sqrt{Nb}.
\tag{242.6}
$$

The replacement constant is uniform over every flag string for fixed $\eta,t$. Since $Nb=o(\sqrt{Nb})$, the replacement does not alter the coefficient. Combine (242.6) with (241.3). The infimum in (241.1) is unrestricted; the construction proves achievability within that infimum, not a restriction of the lower-bound quantifier. $\square$

**Corollary 242.2 (Exact true-loss-window rate and the product decoder's different coefficient).** If $N\Delta\to\ell\in(0,\infty)$, then

$$
\sqrt{\log(1/b)}\,\delta_N\longrightarrow
\frac{\sqrt\ell}{2t}(\sqrt{\eta^2+t^2}-\eta).
\tag{242.7}
$$

For the completed product decoder itself, throughout $Nb\to0$,

$$
\frac{e_{{\rm dec},N}}{\sqrt{Nb}}
\longrightarrow\sqrt{t^2+\eta^2(1-v)^2},\qquad v=\sqrt{1-t^2}.
\tag{242.8}
$$

*Proof.* Equation (238.2) gives $Nb\log(1/b)\to\ell/t^2$, which proves (242.7). For (242.8), the recovered normalized block has parameter $c_h=\eta v+iht$ in (241.4), with $|c_h|^2=\eta^2v^2+t^2<1$. Add these two fixed values to the finite pure-approximation set. Direct expansion gives $|\langle\psi_\eta,\psi_{c_h}\rangle|^2=1-|\eta-c_h|^2b+O(b^2)$, with modulus independent of $h$. The same product and $O(Nb)$ replacement argument gives coefficient $|\eta-c_h|=\sqrt{t^2+\eta^2(1-v)^2}$. The optimal binary channel may use both known hypotheses and differs from the completed reference decoder. $\square$

## 243. Large-window reconstruction and the full sequential criterion

**Theorem 243.1 (Exactly when this binary reverse deficiency vanishes).** With the fixed parameters of §240, if $Nb\to\infty$, then $\delta_N\to0$, whereas $e_{{\rm dec},N}\to1$. More generally, along any $b\downarrow0$ and integer sequence $N(b)\ge1$,

$$
\delta_N\longrightarrow0
\quad\Longleftrightarrow\quad
\text{for every }0<c<C<\infty,\quad Nb\notin[c,C]\text{ eventually}.
\tag{243.1}
$$

The condition allows oscillation between the small and large windows.

*Proof.* Use an equal-prior Helstrom measurement on the actual grouped product hypotheses and prepare the corresponding original product state according to the outcome. The sum of its two hypothesis error probabilities is $1-\mathsf T(\rho_T^{\otimes N},\sigma_T^{\otimes N})$, at most their root fidelity by Fuchs–van de Graaf. Under either hypothesis the reconstruction error is at most its wrong-decision probability, since normalized states have statistical trace distance at most one. Hence this common CPTP reconstruction and (240.3) give the finite-$N$ bound

$$
\delta_N\le\min\left\{
\sqrt{1-(1-2abg)^N},
[1-2ab(1-u_\eta)]^{N/2}\right\}.
\tag{243.2}
$$

The second term tends to zero for $Nb\to\infty$, since $0<\eta<1$. In contrast the lower bound on $e_{{\rm dec},N}$ in (240.3) tends to one. The optimizing channel here uses discrimination of the known pair; it is not required to recover the reference exactly at finite $N$.

For sufficiency of (243.1), suppose the compact-avoidance condition holds and take any subsequence with allegedly nonvanishing $\delta_N$. Eventually $Nb$ lies outside $[1/2,2]$. On an infinite subsubsequence it lies either below $1/2$ or above $2$. In the first case avoidance of every $[\varepsilon,2]$ forces $Nb\to0$; in the second case avoidance of every $[1/2,M]$ forces $Nb\to\infty$. Equation (243.2) contradicts nonvanishing in either case. Conversely, failure of compact avoidance supplies infinitely many $Nb\in[c,C]$. Extract a convergent subsequence with limit $\ell\in[c,C]$ and apply the strictly positive lower bound (241.2). This proves necessity. $\square$

Thus the true-loss scale $N\Delta=O(1)$ admits vanishing two-way binary simulation, while $Nb\to\ell\in(0,\infty)$ has intrinsic positive reverse deficiency even for collective maps. The separating copy scale is larger by the logarithm in (238.2). The exact limiting deficiency at a fixed positive $\ell$ is not computed here. This result concerns this fixed binary family, not arbitrary three-state experiments containing an independently constrained benchmark, simultaneous variation of $\eta,t$, or an unrestricted tensor theorem.

## 244. Exact inputs, independent receipts and remaining targets

The canonical baseline is source-theory commit `8787397090075038863f9b12c21526f9e318f317`; the continuation-III file there has SHA-256 `34a1d4be9f22b55fbecf47ac06f6fb50ab08c9475534c37291f437d1fcbaabea`, 172,944 bytes and 2,809 lines. The owner's original [proof](../next-petz-noncommuting-paired-20261204/proof.txt) used the earlier baseline `d57fc4b30997e6c7bf2462ad564a251114cc4817`. The present append follows #389, reuses its supported notation and diagonal-reference boundaries, and leaves all earlier bytes intact.

The supplied independent SSHX [review](../next-petz-noncommuting-paired-20261204/independent/review.txt), flight `6b1279c97278764916e273b4`, returns APPROVE for the author's actual budget and gap obstructions. Its parts B–E check the singular-support range comparison, real Gram construction, both counterexamples, actual decoder, and true entropy asymptotic. The additional finite lower bound, stronger lower limit, and actual line Hessian/Jensen proof in §239 are the reviewer's F1–F5, attributed to that review rather than retroactively to the original author proof. The independent replay records corroborate those arguments; no numerical search establishes their uniformity. The author's original proof and its existing replay bytes are preserved.

The same-object tensor extension is the owner's [tensor proof](../next-petz-noncommuting-paired-20261204/tensor-decoder.txt). The basic Pro [audit](../next-petz-noncommuting-paired-20261204/tensor-oracle-audit.txt), task `cd470b2c-e0e0-46c1-b07b-a4f4f38673d0`, observed model `gpt_6_pro`, effort `pro`, returns ACCEPT for exact fidelities, the physical product bound, arbitrary-collective lower bounds, the matching small-window order, large-window reconstruction and compact-avoidance equivalence. Its request predates the exact leading-coefficient addition. It is not represented as a receipt for that later claim.

The distinct sharp-coefficient Pro [audit](../next-petz-noncommuting-paired-20261204/tensor-sharp-oracle-audit.txt), task `58f5b65b-8a3a-4ae8-8d88-7eaaf31755aa`, observed model `gpt_6_pro`, effort `pro`, has arrived and approves (242.1). It independently checks both physical signs, the exact Gram-isometry channel, retention of the $K$ flags and sampling of the erased $j$ flags, the mixed-input $O(Nb)$ transfer, half-trace normalization and optimality against arbitrary collective channels. Its notation-collision suggestion is implemented by distinguishing $h_{jk}$ from $\alpha_{\rm ang}$. The exact leading-coefficient receipt is therefore present, not pending. The scaled-loss consequence and product-decoder coefficient are proved explicitly in Corollary 242.2; no claim is made that either audit reviewed these final manuscript bytes as a whole. The two audit receipt JSON files and a compact input manifest record their exact provenance and byte hashes.

The primary mathematical inputs are the owner proof and tensor proof, with the reviewer supplying F1–F5. Editorial expansion supplies the unified notation, fully specified collective channel, and the scope distinctions above. The production context is persistent research staging using the repository's `theory-volume-template` writing and `codex-theory-ingest` intake skills. This draft does not assert completed ingestion, a source PR, merge, CI, Lean-kernel verification, frozen coverage or official formal acceptance.

The source classification is repository-derived, with no external priority claim. The supported physical Sylvester identity and source elimination are inherited from §§209–210. Ordinary benchmark transport and the completed decoder are inherited from §§201 and 226. Umegaki data processing, supported Petz equality, real least squares, finite-dimensional spectral calculus, Fatou's lemma, fidelity monotonicity and multiplicativity, Fuchs–van de Graaf, the pure-state trace-distance identity and Helstrom discrimination are background ingredients. The ordinary mathematical reviews are independent review seats; model-family independence is not asserted.

The corrected budget is proved for faithful aggregate $P,Q$, arbitrary supported heterogeneous sources and weights, common classical $K$ blocks and the stated relative chart, including singular individual blocks and source conditionals. The general same-direction Hessian and Jensen inequalities for (235.1) remain open: §239 establishes them only along the entire explicit line (237.1). The gap no-go concerns exactly (236.1), and gives no impossibility theorem for physical grouping. Neither that no-go nor the loss computation refutes the standalone true-loss statement (215.4). Full noncommuting grouping for arbitrary off-diagonal reference blocks, references outside the common chart, uniformity in an unbounded core, unrestricted ambient count-free equivalences, strict score-above-six seed existence, the sharp-six question and unrestricted $C(2)$ and $C(3)$ remain open. The existing diagonal-reference results of §§226–232 retain their own scope. The new binary tensor results settle only the explicitly stated physical family and leave unrestricted collective and three-state questions outstanding.

## 追加锚（本行以下为增补区）

## 245. The physical Petz critical window and its strong binary limit

This append continues the actual binary experiment of (238.6) and §§240–243. The earlier proofs, especially the physical matrices, fidelity conventions and unrestricted collective deficiency (241.1), are the primary reference. Fix $0<\eta<1$ and $0<t\le1/2$, let $b\downarrow0$, and suppose $Nb\to\ell\in(0,\infty)$. Write $a=1-b$ and

$$
M_c=\begin{pmatrix}a&\bar c\sqrt{ab}\\c\sqrt{ab}&b\end{pmatrix},\qquad
u=1-\eta^2,\qquad v=1-t^2.
\tag{245.1}
$$

Here $v$ denotes the squared quantity called $v$ in §240; all formulas in this append use (245.1). For the source and reference respectively, the physical states are exactly

$$
\begin{aligned}
\rho_b&=\bigoplus_{j=\pm1,\ k=0,1}\tfrac14M_\eta,&
\sigma_b&=\bigoplus_{j=\pm1,\ k=0,1}\tfrac14M_{i h_{jk}t},&h_{jk}&=j(-1)^k,\\
\rho_{g,b}&=\bigoplus_{k=0,1}\tfrac12M_\eta,&
\sigma_{g,b}&=\bigoplus_{k=0,1}\tfrac12M_0.
\end{aligned}
\tag{245.2}
$$

Indeed $M_\eta=P$, $M_0=Q$, and $M_{iht}=Q+ht\sqrt{ab}Y$ with the Pauli convention of §237. The signs at $(j,k)=(+1,0),(+1,1),(-1,0),(-1,1)$ are $+,-,-,+$. These are actual weights and registers; no conditional state has been substituted for the full experiment. Erasing $j$ is an exact forward channel, retaining $K$. Since the grouped quantum state is independent of $K$, discarding and independently restoring its uniform law are exact statistical equivalences for this pair.

For binary experiments $\mathcal E=(E_0,E_1)$ and $\mathcal F=(F_0,F_1)$, use the directional deficiency

$$
d(\mathcal E\to\mathcal F)
=\inf_{\Phi\ {\rm CPTP}}\max_{i=0,1}\mathsf T(\Phi(E_i),F_i),\qquad
\mathsf T(A,B)=\tfrac12\|A-B\|_1.
\tag{245.3}
$$

The same channel must work for both hypotheses. Strong equivalence along a sequence means that both directional deficiencies tend to zero. Classical registers below are dephased; all channels extend to the full operator spaces by preliminary dephasing and fixed-state resets when needed.

Define $B(q_0,q_1,r;\ell)$ on $\ell^2(\mathbb N_0)\otimes\mathbb C^2$ by

$$
B_i=\sum_{n\ge0}\pi_{\ell q_i}(n)|n\rangle\langle n|\otimes|e_i\rangle\langle e_i|,
\quad \pi_\lambda(n)=e^{-\lambda}\lambda^n/n!,\quad
e_0=\binom10,\quad e_1=\binom r{\sqrt{1-r^2}}.
\tag{245.4}
$$

**Theorem 245.1 (Strong physical critical-window limit).** For each fixed $\ell>0$, the grouped and original $N$-copy experiments in (245.2) converge in both deficiencies to

$$
\mathcal E_g(\ell)=B(u,1,e^{-\ell\eta^2/2};\ell),\qquad
\mathcal E_o(\ell)=B(u,v,e^{-\ell(\eta^2+t^2)/2};\ell),
\tag{245.5}
$$

respectively. In particular, for the actual collective reverse deficiency $\delta_N$ of (241.1),

$$
\delta_N\longrightarrow\delta(\ell)
:=d(\mathcal E_g(\ell)\to\mathcal E_o(\ell)).
\tag{245.6}
$$

The channels are independent of the unknown binary hypothesis. They may depend on the fixed known model parameters and on $b,N,\ell$. This is unconditional convergence of the full physical states; atypical label strings are included. The proof is given in §§246–247. Section 248 specifies finite SDPs and explicit Poisson-tail errors for $\delta(\ell)$; §249 proves an exact forward comparison and strict reverse obstruction at every finite positive intensity; §250 determines the large-intensity exponent. No finite-$b$ convergence rate is asserted in this append.

## 246. A directional qubit contraction with a physical-family inverse

Let $\mathcal H_{\rm osc}=\ell^2(\mathbb N_0)$ and let

$$
|z\rangle=e^{-|z|^2/2}\sum_{s\ge0}\frac{z^s}{\sqrt{s!}}|s\rangle
\tag{246.1}
$$

denote its normalized coherent vector.

**Lemma 246.1 (Poisson count and coherent spin limit).** Fix a finite set of parameters $c$ with $|c|<1$. There are channels $\mathcal F_m$ from $m$ qubits to a classical count and one oscillator, and $\mathcal G_m$ in the reverse direction, independent of $c$, such that, whenever $mb\to\alpha\in(0,\infty)$,

$$
\mathsf T\left(\mathcal F_m(M_c^{\otimes m}),
\operatorname{Pois}(\alpha(1-|c|^2))\otimes
|\sqrt\alpha c\rangle\langle\sqrt\alpha c|\right)\longrightarrow0.
\tag{246.2}
$$

The reverse approximation holds with $\mathcal G_m$. At each finite $m$,

$$
\mathcal G_m\mathcal F_m(M_c^{\otimes m})=M_c^{\otimes m}.
\tag{246.3}
$$

This left-inverse assertion concerns this physical tensor-power family. It makes no assertion of a left inverse on arbitrary states with information in Schur multiplicities or coherences between Schur blocks.

*Proof.* Choose once and for all the Schur–Weyl unitary

$$
(\mathbb C^2)^{\otimes m}
\simeq\bigoplus_{q=0}^{\lfloor m/2\rfloor}
V_{m-2q}\otimes\mathbb C^{d(m,q)},\qquad
V_L=\operatorname{Sym}^L\mathbb C^2,\quad
d(m,q)=\binom mq-\binom m{q-1},
\tag{246.4}
$$

where $\binom m{-1}=0$. The two-row representation of a $2$ by $2$ matrix $A$ on the $q$ summand is $(\det A)^q\operatorname{Sym}^{m-2q}(A)$, tensored with the multiplicity identity. This follows from the spin-$1/2$ product rule, with each two-box column carrying the determinant character; equivalently it is the two-row Schur–Weyl formula. In particular the unitary and its excitation-number bases do not depend on $c$. Every $M_c^{\otimes m}$ is block diagonal here and its normalized multiplicity state is $I/d(m,q)$.

Let $\lambda_+\ge\lambda_-$ be the eigenvalues of $M_c$. The determinant and elementary spectral formulas give

$$
\begin{aligned}
\det M_c&=b(1-b)(1-|c|^2),\\
\lambda_-&=b(1-|c|^2)+O(b^2),\qquad
\lambda_+=1-b(1-|c|^2)+O(b^2),\\
|v_+\rangle&=(\cos\theta,e^{i\phi}\sin\theta)^T,\qquad
e^{i\phi}\sin\theta=c\sqrt b+O(b^{3/2}).
\end{aligned}
\tag{246.5}
$$

The first coordinate of $v_+$ is nonnegative; for $c=0$ take $\theta=0$. Thus the limiting phase is $c$, as determined by the lower-left matrix entry, rather than $\bar c$.

Put $L=m-2q$ and $r_b=\lambda_-/\lambda_+$. The exact probability of Schur block $q$ is

$$
p_{m,c}(q)=d(m,q)\lambda_+^{m-q}\lambda_-^q
\sum_{s=0}^Lr_b^s.
\tag{246.6}
$$

For each fixed $q$, $d(m,q)/m^q\to1/q!$, and (246.5) gives convergence of (246.6) to $\pi_{\alpha(1-|c|^2)}(q)$. Extend $p_{m,c}$ by zero outside its range. The limiting probabilities sum to one, so this pointwise convergence is in total variation: choose a finite set carrying all but $\varepsilon$ of the limit mass, use convergence there, and bound both complementary masses. This argument also gives the needed count tightness.

In block $q$, diagonalizing the spin factor gives weights proportional to $1,r_b,\ldots,r_b^L$. Its half-trace distance from the rotated top spin vector $v_+^{\otimes L}$ is

$$
\frac{r_b(1-r_b^L)}{1-r_b^{L+1}}\le\frac{r_b}{1-r_b}=O(b),
\tag{246.7}
$$

uniformly in $q$. Embed $V_L$ isometrically into $\mathcal H_{\rm osc}$ by its fixed excitation-number basis. For each fixed $q,s$, the embedded top vector has coefficient

$$
\sqrt{\binom Ls}(\cos\theta)^{L-s}
(e^{i\phi}\sin\theta)^s
\longrightarrow
e^{-\alpha|c|^2/2}\frac{(\sqrt\alpha c)^s}{\sqrt{s!}}.
\tag{246.8}
$$

Coordinatewise convergence of these unit vectors to the unit vector (246.1) implies norm convergence. Indeed a finite coordinate projection captures arbitrarily much of the limiting norm; convergence on that projection and unit total norms control the complements. Pure-state trace distance then tends to zero. Combining this with count total variation, count tightness and (246.7) proves (246.2) for the channel that performs the Schur transform, reads $q$, discards the maximally mixed multiplicity, and embeds the spin factor. All estimates apply simultaneously to the fixed finite list of $c$.

For completeness define the inverse on every input. Read $q$. If $q\le\lfloor m/2\rfloor$, put $L=m-2q$, let $W_L:V_L\to\mathcal H_{\rm osc}$ be the number-basis embedding and let $\Pi_L=W_LW_L^*$. For an oscillator input $Z$, use the channel

$$
Z\longmapsto W_L^*\Pi_LZ\Pi_LW_L
+\operatorname{Tr}[(I-\Pi_L)Z]\tau_L,
\tag{246.9}
$$

with any fixed spin density $\tau_L$. Adjoin $I/d(m,q)$, place this state in its Schur summand, and apply the inverse Schur unitary. An out-of-range $q$ is sent to a fixed $m$-qubit density. This defines $\mathcal G_m$ as a CPTP channel. On the family under discussion, $\mathcal F_m$ loses neither inter-block coherence (there is none) nor multiplicity information (the multiplicity was already maximally mixed); the number-basis output lies inside $\Pi_L$. This proves exactly (246.3), with its stated restriction. Contractivity applied to (246.2) and (246.3) proves the reverse approximation. $\square$

## 247. Physical signs, the conditional inverse, and deficiency convergence

**Proposition 247.1 (Restoration of all original physical registers).** The channels of Lemma 246.1 yield the two strong limits (245.5), including the full original $(j,k)$ strings. In the original model their limiting two-mode coherent amplitudes are

$$
z_0=\sqrt{\ell/2}(\eta,\eta),\qquad
z_1=\sqrt{\ell/2}(it,-it).
\tag{247.1}
$$

The associated independent count pairs have respective means $(\ell u/2,\ell u/2)$ and $(\ell v/2,\ell v/2)$.

*Proof.* First discard the ancillary grouped $K$ string. Lemma 246.1 with $m=N$ and $c=\eta,0$ gives one count, of respective means $\ell u,\ell$, and a coherent pair of amplitudes $\sqrt\ell\eta,0$. Its inverse restores the qubits and independently samples the actual uniform $K$ string.

For the original experiment, read the entire physical string $L=((j_1,k_1),\ldots,(j_N,k_N))$, each of probability $4^{-N}$ under both hypotheses. Permute qubits, keeping their original positions as classical information, into the groups with $h_r=j_r(-1)^{k_r}=+1$ and $-1$. Their sizes are $m_+$ and $m_-=N-m_+$. Conditional on $L$, the two group parameters are $(\eta,\eta)$ under the source and $(it,-it)$ under the reference. Apply $\mathcal F_{m_+}\otimes\mathcal F_{m_-}$.

The variable $m_+$ is $\operatorname{Bin}(N,1/2)$. Chebyshev bounds the probability of $|m_+/N-1/2|>N^{-1/4}$ by $1/(4\sqrt N)$. On its complement both $m_\pm b\to\ell/2$ uniformly. Lemma 246.1 is uniform over these lengths: otherwise a sequence of violating lengths would still satisfy $m_\pm b\to\ell/2$ and contradict that lemma. The argument holds for the finite list $\eta,it,-it$ and for its reverse channels. Thus, after discarding $L$, the output approaches in trace distance the product of the two counts and coherent states in the proposition. The atypical strings contribute at most their vanishing probability; they are not postselected away. At length zero use a fixed vacuum channel and an empty tensor product.

Sum the two count registers. For each hypothesis they have equal means, so conditional on their total $q$ their split is $\operatorname{Bin}(q,1/2)$, independent of the hypothesis. Summing and restoring this fair-binomial split are exact inverses on the two limiting count laws. For the coherent pair, the formula

$$
\langle z_0|z_1\rangle
=\exp[-\|z_0\|^2/2-\|z_1\|^2/2+\langle z_0,z_1\rangle]
\tag{247.2}
$$

gives overlap modulus $e^{-\ell(\eta^2+t^2)/2}$. The grouped one-mode overlap is $e^{-\ell\eta^2/2}$. After choosing irrelevant vector phases, each coherent pair has exactly the Gram matrix of the corresponding qubit pair in (245.4). The linear map between their spans is an isometry because it preserves every Gram quadratic form. A channel from the full oscillator space to the qubit is defined by compressing to this span and resetting its orthogonal complement, as in (242.5); the inverse is the isometric embedding of the qubit pair. These maps are exact on the indicated pure pairs. This proves the parameters in (245.5).

In particular, the original reverse channel from the limiting count-and-qubit model is the following single conditional CPTP construction, in this order:

1. Sample $L$ with its full hypothesis-independent uniform law $4^{-N}$; compute $m_\pm$ and the permutation of its actual positions.
2. Use the fixed Gram isometry to reconstruct the two oscillator modes with the pair (247.1) from the limiting qubit. This restores a two-mode state, rather than treating one qubit as two oscillator registers.
3. Read the total Poisson count $q$, sample $q_+\sim\operatorname{Bin}(q,1/2)$, and set $q_-=q-q_+$. This restores exactly the limiting split, independently of $L$.
4. Apply $\mathcal G_{m_+}$ to count $q_+$ and the plus mode, and $\mathcal G_{m_-}$ to count $q_-$ and the minus mode. Each channel uses its own length-specific spin cutoff, multiplicity and inverse Schur transform, including the out-of-range reset of §246.
5. Undo the permutation and output every sampled $(j_r,k_r)$ in its original position, together with the reconstructed qubits.

On typical strings the conditional error tends to zero uniformly; the remaining strings have vanishing total mass. In particular the small mismatch of $m_\pm b$ from $\ell/2$ is handled by the uniform reverse limit, without modifying the fair-binomial limiting split. This gives unconditional reverse approximation and accounts for both physical labels within each sign class. $\square$

*Proof of Theorem 245.1.* Lemma 246.1 and Proposition 247.1 supply the channels in both directions. To see (245.6) with the correct direction, let $a_g,a_o\to0$ bound the two directional simulation errors for the respective finite and limiting experiments. A limiting recovery from $\mathcal E_g$ to $\mathcal E_o$, composed before and after with these simulation channels, gives $\delta_N\le\delta(\ell)+a_g+a_o$ after taking its infimum. Conversely, any finite physical recovery, with the opposite simulation channels, gives $\delta(\ell)\le\delta_N+a_g+a_o$. Each bound uses trace-distance contraction and the triangle inequality, and an arbitrarily near-optimal channel suffices if an infimum is not attained. Thus $|\delta_N-\delta(\ell)|\le a_g+a_o\to0$. $\square$

## 248. Normalized count truncation and an exact finite SDP

For a Poisson mean $\lambda>0$ and integer $K\ge0$, put

$$
T_K(\lambda)=\sum_{n>K}e^{-\lambda}\frac{\lambda^n}{n!}
=1-e^{-\lambda}\sum_{n=0}^K\frac{\lambda^n}{n!}.
\tag{248.1}
$$

If $K+2>\lambda$, its positive series gives the explicit upper bound

$$
T_K(\lambda)\le
\frac{e^{-\lambda}\lambda^{K+1}}{(K+1)!}
\frac1{1-\lambda/(K+2)}.
\tag{248.2}
$$

Indeed each ratio after the first term is at most $\lambda/(K+2)$. This bound can certify a tail without subtracting nearly equal numbers in (248.1).

**Theorem 248.1 (Finite quantum SDPs with three explicit Poisson tails).** For $A=g,o$, write $R_{A,i}$ for the two states of (245.5), $e_{A,i}$ for their specified qubit vectors, and

$$
(\lambda_{g,0},\lambda_{g,1})=(\ell u,\ell),\qquad
(\lambda_{o,0},\lambda_{o,1})=(\ell u,\ell v).
$$

On $\mathcal H_K=\mathbb C^{K+2}\otimes\mathbb C^2$, with count labels $0,\ldots,K,\star$, define the normalized states

$$
R_{A,i}^{K}
=\sum_{n=0}^K\pi_{\lambda_{A,i}}(n)|n\rangle\langle n|
\otimes|e_{A,i}\rangle\langle e_{A,i}|
+T_K(\lambda_{A,i})|\star\rangle\langle\star|\otimes|0\rangle\langle0|.
\tag{248.3}
$$

Let $\delta_K(\ell)$ be the reverse deficiency from $(R_{g,0}^K,R_{g,1}^K)$ to $(R_{o,0}^K,R_{o,1}^K)$. It is the finite SDP below, and

$$
\begin{aligned}
|\delta_K(\ell)-\delta(\ell)|&\le\varepsilon_g(K)+\varepsilon_o(K),\\
\varepsilon_g(K)&=\max\{T_K(\ell u),T_K(\ell)\},\\
\varepsilon_o(K)&=\max\{T_K(\ell u),T_K(\ell v)\}.
\end{aligned}
\tag{248.4}
$$

Only the three displayed Poisson laws occur, and the bound tends to zero as $K\to\infty$.

*Proof.* The truncation channel keeps the head count and its qubit, and sends the entire tail to $|\star,0\rangle\langle\star,0|$. It maps $R_{A,i}$ exactly to (248.3), whose trace is one. Conversely keep the head and replace the extra flag by, for example, $|K+1,0\rangle\langle K+1,0|$ in the infinite output. Its half-trace error is at most the discarded mass $T_K(\lambda_{A,i})$. Thus each truncation is bidirectionally $\varepsilon_A(K)$-equivalent to its original experiment. The same composition argument as in §247 proves (248.4). The tail flag and its probability are retained; (248.3) is neither an unnormalized head restriction nor a postselected state.

Specify the Choi convention as output before input. In fixed orthonormal bases, let

$$
J=\sum_{a,b}\Phi(|a\rangle\langle b|)\otimes|a\rangle\langle b|
\in\mathcal L(\mathcal H_{\rm out}\otimes\mathcal H_{\rm in}),\qquad
\Phi_J(Z)=\operatorname{Tr}_{\rm in}[(I_{\rm out}\otimes Z^{\mathsf T})J].
\tag{248.5}
$$

Both spaces are $\mathcal H_K$, including the extra tail flag. Set $\rho_i=R_{g,i}^K$ and $\sigma_i=R_{o,i}^K$. The SDP minimizes $e\ge0$ over $J,U_0,V_0,U_1,V_1$ subject to

$$
\begin{aligned}
J&\succeq0,&\operatorname{Tr}_{\rm out}J&=I_{\rm in},\\
U_i,V_i&\succeq0,&
\operatorname{Tr}_{\rm in}[(I_{\rm out}\otimes\rho_i^{\mathsf T})J]-\sigma_i&=U_i-V_i,\\
&&\operatorname{Tr}(U_i+V_i)&\le2e\quad(i=0,1).
\end{aligned}
\tag{248.6}
$$

Choi positivity and its partial-trace equation are exactly the CPTP constraints. For any Hermitian $X$, the infimum of $\operatorname{Tr}(U+V)$ over $U,V\succeq0$ with $X=U-V$ is $\|X\|_1$, attained by its positive and negative parts. Thus (248.6) is exactly the maximal half-trace reconstruction problem. It allows all quantum channels between the truncated spaces and is not a classical decision restriction. Equations (248.1)–(248.4) give a certified absolute truncation error for this finite-dimensional optimization. $\square$

## 249. The exact forward channel and a strict finite-intensity Helstrom gap

Let $e_g(\ell)$ and $e_o(\ell)$ denote the equal-prior optimal binary testing errors of the limiting grouped and original experiments.

**Proposition 249.1 (Exact limiting forward channel).** At every $\ell>0$, $d(\mathcal E_o(\ell)\to\mathcal E_g(\ell))=0$.

*Proof.* First isometrically restore the original two-mode coherent pair of §247. The unitary change from the sign modes to their symmetric and antisymmetric combinations sends (247.1) to the amplitudes

$$
(\sqrt\ell\eta,0)\quad\hbox{and}\quad(0,i\sqrt\ell t).
\tag{249.1}
$$

For example, the oscillator unitary induced by the two-dimensional matrix with rows $(1,1)/\sqrt2$ and $(1,-1)/\sqrt2$ implements this on coherent states. Measure photon number $s$ on the antisymmetric mode. Under the source it is zero surely; under the reference it is $\operatorname{Pois}(\ell t^2)$, independent of the original count and of the remaining mode. Add $s$ to the original count and discard the separate counts and the measured mode. The source count remains $\operatorname{Pois}(\ell u)$; the reference count becomes $\operatorname{Pois}(\ell v+\ell t^2)=\operatorname{Pois}(\ell)$. The remaining coherent pair has amplitudes $\sqrt\ell\eta,0$. Compress this pair by its Gram isometry to the grouped qubit pair. The output states are exactly $\mathcal E_g(\ell)$. $\square$

**Theorem 249.2 (Strict finite reverse obstruction).** For every finite $\ell>0$,

$$
0<e_g(\ell)-e_o(\ell)\le\delta(\ell)\le2e_g(\ell).
\tag{249.2}
$$

In particular the positive limit in (245.6) is witnessed by a strict testing gap, independently of the purified-distance bound (241.2).

*Proof.* For masses $p,q>0$ and squared pure overlap $w$, diagonalizing the weighted rank-one difference gives the equal-prior error contribution

$$
E(p,q,w)=\frac{p+q-\sqrt{(p+q)^2-4pqw}}4
=\frac{pqw}{p+q+\sqrt{(p+q)^2-4pqw}}.
\tag{249.3}
$$

Apply this at each original Poisson count $n$, where $p_n=\pi_{\ell u}(n)>0$, $q_n=\pi_{\ell v}(n)>0$. Set $x=e^{-\ell\eta^2}$ and $z=e^{-\ell t^2}$, both strictly between zero and one. Before photon counting the error contribution of this entire count block is $E(p_n,q_n,xz)$. Keep both counts after the photon measurement in Proposition 249.1, before their addition, and call this intermediate experiment $\mathcal E_{\rm pc}$. Every positive photon count occurs only under the reference and has zero error. At zero photons the masses are $p_n,q_nz$ and the remaining squared coherent overlap is $x$, so this block's total error is $E(p_n,q_nz,x)$.

These last two expressions have the same strictly positive numerator $p_nq_nxz$. The zero-photon denominator is strictly smaller:

$$
\begin{aligned}
p_n+q_nz+\sqrt{(p_n+q_nz)^2-4p_nq_nxz}
<p_n+q_n+\sqrt{(p_n+q_n)^2-4p_nq_nxz}.
\end{aligned}
\tag{249.4}
$$

Both radicands are nonnegative; the first equals $(p_n-q_nz)^2+4p_nq_nz(1-x)$. Since $z<1$, both the linear term and the radicand strictly decrease. Consequently $E(p_n,q_nz,x)>E(p_n,q_n,xz)$ for every $n$. The sums are finite error probabilities, and the $n=0$ difference alone is an explicit positive lower bound on $e_{\rm pc}-e_o$. Adding the two counts is further processing, so $e_g\ge e_{\rm pc}>e_o$. This compares an entire original count block to its zero-photon contribution after counting; positive-photon contributions are zero. It does not identify the intermediate experiment with the final grouped experiment.

If a proposed reverse channel has maximal half-trace error $e$, apply an optimal original test to its outputs. Its equal-prior risk on grouped inputs is at most $e_o+e$, so $e_g\le e_o+e$. Taking the infimum proves the lower bound in (249.2). Conversely perform the grouped equal-prior optimal test and prepare the corresponding original hypothesis. Under hypothesis $i$ the reconstruction error is at most that test's conditional error $\alpha_i$. Therefore its maximum error is at most $\alpha_0+\alpha_1=2e_g$. This proves the upper bound without asserting equality of deficiency to a single testing-risk gap. $\square$

## 250. The large-intensity exponent of the critical-window limit

For positive rates $q_0,q_1$, define

$$
C_{\rm Pois}(q_0,q_1)
=\max_{0\le s\le1}\{s q_0+(1-s)q_1-q_0^s q_1^{1-s}\}.
\tag{250.1}
$$

**Lemma 250.1 (Poisson overlap and coherent testing exponent).** The overlap of the two Poisson laws obeys

$$
\lim_{\ell\to\infty}-\frac1\ell\log
\sum_{n\ge0}\min\{\pi_{\ell q_0}(n),\pi_{\ell q_1}(n)\}
=C_{\rm Pois}(q_0,q_1).
\tag{250.2}
$$

For the binary Poisson-times-pure-state experiment with squared coherent overlap $w=e^{-\ell A}$, $A\ge0$, its equal-prior error has exponent $A+C_{\rm Pois}(q_0,q_1)$.

*Proof.* For $0\le s\le1$, $\min(p,q)\le p^s q^{1-s}$, and the Poisson series gives exactly

$$
\sum_n\pi_{\ell q_0}(n)^s\pi_{\ell q_1}(n)^{1-s}
=\exp[-\ell\{s q_0+(1-s)q_1-q_0^s q_1^{1-s}\}].
\tag{250.3}
$$

This bounds the overlap above by $e^{-\ell C_{\rm Pois}}$. If $q_0\ne q_1$, put $\xi=(q_1-q_0)/\log(q_1/q_0)$, strictly between them, and choose $n$ to be an integer nearest $\ell\xi$. Stirling's formula gives each of the two probabilities as

$$
\pi_{\ell q_i}(n)=\exp[-\ell I(\xi\mid q_i)+o(\ell)],\qquad
I(\xi\mid q_i)=q_i-\xi+\xi\log(\xi/q_i).
\tag{250.4}
$$

Their rate functions agree at $\xi$. The maximizing $s$ in (250.1) is interior and satisfies $q_0^s q_1^{1-s}=\xi$, by differentiating its concave objective. Substitution shows $I(\xi\mid q_i)=C_{\rm Pois}(q_0,q_1)$. This single term gives the matching lower exponent. When the rates coincide the overlap is one and the formula is immediate.

From (249.3), the denominator lies between $p+q$ and $2(p+q)$, and $pq/(p+q)$ lies between $\min(p,q)/2$ and $\min(p,q)$. Thus

$$
\frac w4\sum_n\min(p_n,q_n)\le
\sum_nE(p_n,q_n,w)\le w\sum_n\min(p_n,q_n).
\tag{250.5}
$$

Zero masses are included by continuity. With $w=e^{-\ell A}$, (250.2) proves the testing exponent. $\square$

**Theorem 250.2 (Exact reverse-deficiency exponent).** With the fixed physical parameters of §245,

$$
\lim_{\ell\to\infty}-\frac1\ell\log\delta(\ell)
=\eta^2+C_{\rm Pois}(1-\eta^2,1).
\tag{250.6}
$$

*Proof.* Lemma 250.1 gives the respective testing exponents

$$
R_g=\eta^2+C_{\rm Pois}(u,1),\qquad
R_o=\eta^2+t^2+C_{\rm Pois}(u,v).
\tag{250.7}
$$

They satisfy $R_o-R_g\ge ut^2>0$. Indeed, for each fixed $s\in[0,1]$ set $f_s(y)=su+(1-s)y-u^s y^{1-s}$. On $v\le y\le1$,

$$
f_s'(y)=(1-s)[1-(u/y)^s]\le1-u.
\tag{250.8}
$$

To check the inequality, $(u/y)^s\ge u^s\ge u$; if the bracket is negative the claimed upper bound still holds. Integrate before maximizing: $f_s(1)\le f_s(v)+(1-u)(1-v)$ for every $s$, hence

$$
C_{\rm Pois}(u,1)-C_{\rm Pois}(u,v)\le(1-u)t^2.
\tag{250.9}
$$

This argument includes endpoint maximizers without differentiating a maximum. Equations (250.7)–(250.9) imply $e_o/e_g\to0$. The two-sided bounds (249.2) now give $e_g(1-o(1))\le\delta(\ell)\le2e_g$, yielding (250.6). The intensity limit here is taken after the fixed-$\ell$ physical limit (245.6); it asserts no joint uniform approximation as $\ell$ grows with $b^{-1}$. $\square$

## 251. Inputs, audit repairs, provenance and remaining scope

The primary canonical proof reference is §§238 and 240–244 of this continuation at Theory dev `34b900aec76f4bb7ce3b52ea43657c10575ca253`, with manuscript SHA-256 `e6583cf08a51d91772bfec6c3b8a99a119e038fd9a0dfe373b7ca6d0f7144df6`, 214,376 bytes and 3,496 lines. The supplied [pinned sections](../next-petz-poisson-coherent-limit-20261204/pinned-sections-240-244.txt) match that exact canonical segment. The previously published [tensor proof](../next-petz-noncommuting-paired-20261204/tensor-decoder.txt), SHA-256 `5989d2d4764daa073a784b1dd2dc591ee34e0835606b7b98b6225c26a01c1fd9`, gives the same original and grouped states. In particular (238.6), (241.4) and their Pauli convention verify $c=i j(-1)^k t$, all four original weights $1/4$, and both grouped weights $1/2$. The source manuscript and all earlier atoms are preserved; the statement after Theorem 243.1 that the exact fixed-intensity limit was not computed refers to that earlier batch. The present increment supplies (245.6) and its SDP characterization, without claiming a closed elementary formula for $\delta(\ell)$.

The owner's mathematical input is [decision-transfer.txt](../next-petz-poisson-coherent-limit-20261204/decision-transfer.txt). The supplied Pro [audit](../next-petz-poisson-coherent-limit-20261204/oracle-audit.txt) accepts the mathematical limit conditionally on the stated physical matrices and register premises, with precision repairs. It explicitly reports that it did not independently inspect §§242–244 or the previous tensor proof. Physical identification here rests on the canonical readback and the explicit comparison (245.2), not on an invented stronger audit verdict. The compact [input manifest](../next-petz-poisson-coherent-limit-20261204/input-manifest.json) records exact input hashes and the supplied audit transport identifier.

The repairs are implemented in the proofs: (246.3) is a left inverse only on the physical tensor family; §247 gives the five-step label/Gram/count-split/length-specific inverse/order restoration; (248.3) retains normalized head-plus-tail states, with the output-before-input Choi convention (248.5); §249 compares each entire original count block to its zero-photon block in the intermediate experiment before merging counts. The audit's correct limiting parameters and exponent are retained. The final editorial expansion has not been resubmitted for a new Pro verdict. No additional independent review seats or independence between model families is asserted.

This is a repository-derived ordinary mathematical proof, using standard Schur–Weyl theory, the spin-to-coherent-state contraction, Poisson convergence, pure-state Gram geometry, photon counting, Choi parametrization, Helstrom discrimination and elementary Poisson large deviations. The model-specific contribution is their application with physical label restoration and channels in both directions, together with the finite quantum SDP, strict reverse gap and exponent. It is not presented as a new general LAN theorem or an external priority claim. Production uses the repository's theory writing and scoped-ingest skills, in a single linked Theory worktree, without main-trureturing edits or Lean execution.

The scope is the fixed binary physical family with $0<\eta<1$, $0<t\le1/2$, $Nb\to\ell\in(0,\infty)$. Quantitative finite-size channels and the later linear-rate draft are reserved for a separate increment; neither is an input to these claims. General Petz $C(2)$/$C(3)$, arbitrary three-state comparisons, simultaneous variation of $\eta,t$, unrestricted collective Petz statements and the other outstanding targets in §244 remain open here. No Lean-kernel verification, frozen coverage or official formal acceptance is claimed.

## 追加锚（本行以下为增补区）

## 252. Uniform linear Schur comparison on the closed parameter disk

This increment strengthens the fixed-intensity comparison of §§245–251, published in Theory PR #397 at `71adfb3fad6e191ad7a24f807b6e26fe888e9323`. It supplies quantitative channels; the earlier statements that these rates were deferred refer to that earlier increment. All earlier manuscript bytes and claim numbering remain in place. Put $\mathsf T(A,B)=\|A-B\|_1/2$ and, for $0<b\le1/4$ and $|c|\le1$, set

$$
M_{c,b}=\begin{pmatrix}1-b&\bar c\sqrt{b(1-b)}\\c\sqrt{b(1-b)}&b\end{pmatrix},\qquad
L_c(x)=\operatorname{Pois}(x(1-|c|^2))\otimes|\sqrt x\,c\rangle\langle\sqrt x\,c|.
\tag{252.1}
$$

The count and oscillator factors in $L_c(x)$ are independent; coherent vectors use the convention of §246. An empty tensor power has its unique state.

**Theorem 252.1 (One channel pair, uniform linear absolute error).** There are CPTP maps $\mathcal F_m$ from $m$ qubits to a count register and one oscillator, and $\mathcal G_m$ in the reverse direction, independent of $c$, such that for every finite $M>0$ there is $C_M<\infty$ with

$$
\begin{aligned}
\mathsf T(\mathcal F_m(M_{c,b}^{\otimes m}),L_c(mb))&\le C_M b,\\
\mathsf T(\mathcal G_m(L_c(mb)),M_{c,b}^{\otimes m})&\le C_M b
\end{aligned}
\tag{252.2}
$$

simultaneously for all $0<b\le1/4$, integers $m\ge0$ with $mb\le M$, and $|c|\le1$. The same maps work on the entire disk at fixed $m,b$ (indeed the construction below depends only on $m$). Their physical-family left-inverse identity is

$$
\mathcal G_m\mathcal F_m(M_{c,b}^{\otimes m})=M_{c,b}^{\otimes m}.
\tag{252.3}
$$

No lower bound on $|c|$, $mb$, $1-|c|^2$, or a positive eigenvalue is imposed. In particular (252.2) holds along arbitrary varying sequences $c$, without convergence of $c$, and includes the diagonal case $c=0$ and the rank-one boundary $|c|=1$.

## 253. Fixed Schur channels, count control and the inverse extension

**Lemma 253.1 (Uniform spectral and Schur-count bounds).** Write $d=1-|c|^2$, $q=\lambda_-(M_{c,b})$, $r=q/(1-q)$ and let $p$ be the squared second coordinate of the normalized top eigenvector, whose first coordinate is positive. Then

$$
\begin{aligned}
q&=\frac{1-\sqrt{1-4b(1-b)d}}2,&0\le q&\le b,\\
q(1-q)&=b(1-b)d,&|q-bd|&\le2b^2d,\\
p&=\frac{b-q}{1-2q}
=\frac{b|c|^2(1-b)}{(1-b-q)(1-2q)},&0\le p&\le b,\\
|p-b|c|^2|&\le Cb^2|c|^2.
\end{aligned}
\tag{253.1}
$$

The constant $C$ is absolute. The actual Schur count $K$ obeys

$$
\mathbb E K\le\frac{mq}{1-r}\le Cmb,\qquad
d_{\rm TV}(\mathcal L(K),\operatorname{Pois}(mbd))\le C_Mb.
\tag{253.2}
$$

*Proof.* The characteristic equation gives $q= b(1-b)d/(1-q)$ and $q-bd=bd(q-b)/(1-q)$. The spectral projection onto the top eigenvector gives $p=(b-q)/(1-2q)$; substituting the characteristic equation gives the second formula. Both denominator factors there are at least $1/2$. Their product differs from $1-b$ by $O(b)$, uniformly, which proves the relative error. The inequality $p\le b$ is equivalent to $q(1-2b)\ge0$. At $c=0$ the exact values are $(q,p)=(b,0)$; at $|c|=1$ they are $(0,b)$.

Use one fixed Schur transform, without diagonalizing the input as an operation:

$$
(\mathbb C^2)^{\otimes m}=\bigoplus_{k=0}^{\lfloor m/2\rfloor}
\operatorname{Sym}^{m-2k}(\mathbb C^2)\otimes\mathbb C^{D_{m,k}},\qquad
D_{m,k}=\binom mk-\binom m{k-1}.
\tag{253.3}
$$

For $m\ge1$, $q>0$ and $l=m-2k$, its count mass is

$$
w_m(k)=D_{m,k}(1-q)^{m-k}q^k\sum_{j=0}^{l}r^j.
\tag{253.4}
$$

Relative to $B_k=\Pr\{\operatorname{Bin}(m,q)=k\}$ on this range, the ratio is

$$
\frac{w_m(k)}{B_k}=\left(1-\frac{k}{m-k+1}\right)\sum_{j=0}^{l}r^j,
\qquad
\left|\frac{w_m(k)}{B_k}-1\right|\le\frac{2k}{m}+\frac r{1-r}.
\tag{253.5}
$$

The binomial mass beyond $m/2$ is at most $2q$ by Markov's inequality. Summing (253.5) gives $d_{\rm TV}(w_m,\operatorname{Bin}(m,q))\le Cq$. Also $w_m(k)\le B_k/(1-r)$, giving the first moment. Bernoulli-to-Poisson coupling costs at most $mq^2$, and Poisson addition bounds the change of mean by $|mq-mbd|\le2mb^2d$. As $mb\le M$, these prove (253.2). If $q=0$, the count is exactly zero; if $m=0$, all registers are vacuum. These cases satisfy the same bounds directly. $\square$

The normalized spin state in sector $k$ is the rotation of $\sum_{j=0}^l r^j|j;l\rangle\langle j;l|/\sum_{j=0}^l r^j$, with a maximally mixed multiplicity factor. Its half-trace distance to the top tensor vector $v_c^{\otimes l}$ is at most $r/(1-r)\le Cb$. The vector $v_c$ has coordinates $\sqrt{1-p},e^{i\arg c}\sqrt p$; at $c=0$ the second coordinate is zero and no phase is needed.

Define $V_l$ by sending the fixed symmetric excitation basis $|j;l\rangle$, $0\le j\le l$, to the oscillator number basis $|j\rangle$. The forward channel $\mathcal F_m$ resolves the Schur sector, discards the multiplicity, retains $k$ as its classical count, and applies $V_l$ to the spin. It dephases the sector register on arbitrary inputs. No operation uses $c$ or its eigenbasis.

For the reverse channel, first dephase/read the count. If $0\le k\le\lfloor m/2\rfloor$, let $\Pi_l=V_lV_l^*$ and send an oscillator input $Z$ to

$$
V_l^*\Pi_l Z\Pi_l V_l+\operatorname{Tr}((I-\Pi_l)Z)\tau_l,
\tag{253.6}
$$

where $\tau_l$ is any fixed normalized spin state. Tensor with $I_{D_{m,k}}/D_{m,k}$ and undo the Schur transform. An out-of-range count is reset to any fixed normalized $m$-qubit state. These compression-and-reset operations define a CPTP map on the full input space, including oscillator tails. On the Schur-embedded outputs of the tensor family the resets have zero mass and the multiplicity is exactly restored, proving (252.3). This is a left inverse on that family, not a claim of reversibility on arbitrary $m$-qubit states.

## 254. A squared density-ratio estimate and the final amplitude

**Lemma 254.1 (Linear coherent excitation approximation).** For $l\ge1$, $0\le p\le1/4$ and $lp\le M$, the excitation vectors with square-root binomial and Poisson coefficients and the same phases $j\vartheta$ have norm difference at most $C_Mp$.

*Proof.* For $p>0$ put $P_j=\Pr\{\operatorname{Bin}(l,p)=j\}$, $Q_j=\Pr\{\operatorname{Pois}(\lambda)=j\}$, $\lambda=lp$, and $A_j=(l)_j/l^j$ for $j\le l$, $A_j=0$ otherwise. On the whole Poisson support,

$$
R_j=\frac{P_j}{Q_j}=A_j e^{l(\log(1-p)+p)}(1-p)^{-j},\qquad
|R_j-1|\le e^{2pj}\left[\frac{j(j-1)}{2l}+lp^2+2pj\right].
\tag{254.1}
$$

Indeed $1-A_j\le j(j-1)/(2l)$ by the product deficit bound, including $j>l$, while $-\log(1-p)\le2p$ and $0\le-\log(1-p)-p\le p^2$. For $J\sim Q$,

$$
\mathbb E[e^{4pJ}(J)_a]=e^{\lambda(e^{4p}-1)}(\lambda e^{4p})^a.
\tag{254.2}
$$

Using $J^2=(J)_2+(J)_1$ and $(J)_2^2=(J)_4+4(J)_3+2(J)_2$, squaring (254.1) and applying (254.2) gives

$$
\mathbb E_Q(R_J-1)^2
\le C_M\left[\frac{\lambda^2}{l^2}+(lp^2)^2+p^2(\lambda+\lambda^2)\right]
\le C'_M p^2.
\tag{254.3}
$$

Here $\lambda=lp\le M$, with no lower bound on $\lambda$; in particular one does not need $\lambda\le Mb$. Since $(\sqrt R-1)^2\le(R-1)^2$, the squared vector difference is at most (254.3). At $p=0$ both vectors are vacuum. $\square$

*Proof of Theorem 252.1.* In sector $k$, Lemma 254.1 approximates $V_lv_c^{\otimes l}$ by the coherent vector of amplitude $\sqrt{lp}e^{i\arg c}$ with error $C_Mp\le C_Mb$. At $l=0$ both of these intermediate vectors are vacuum. The final target amplitude $\sqrt{mb}c$ need not be zero at $l=0$; it still requires the following comparison.

For $m>0$, $c\ne0$, (253.1) and $l=m-2k$ give

$$
\left|\sqrt{lp}-\sqrt{mb}|c|\right|
\le\frac{|lp-mb|c|^2|}{\sqrt{mb}|c|}
\le C|c|\frac{mb^2+kb}{\sqrt{mb}}.
\tag{254.4}
$$

The factor is $|c|$, with no reciprocal dependence on $|c|$. Averaging over the actual count law and using (253.2) bounds this by $Cb\sqrt{mb}\le C_Mb$. At $c=0$ or $m=0$ both relevant amplitudes vanish. At $|c|=1$, $k=0$, $p=b$ and the amplitude difference is exactly zero. For coherent vectors on one radial line,

$$
\big\||z\rangle-|w\rangle\big\|^2=2(1-e^{-|z-w|^2/2})\le|z-w|^2;
\tag{254.5}
$$

pure-state half-trace distance is bounded by this vector norm. Thus the averaged final amplitude error is $C_Mb$, also in the $l=0$ sectors and as $mb\downarrow0$.

First remove the thermal part at cost $Cb$, then apply Lemma 254.1 and (254.4), replacing every conditional spin state by the same final coherent state. Finally replace the count distribution using (253.2). These operations prove the forward bound with a constant depending only on $M$. Apply the CPTP map $\mathcal G_m$ to the forward comparison and use (252.3) to prove the reverse bound by contraction. All estimates hold on the stated full interval $0<b\le1/4$. $\square$

## 255. Exact physical flag equivalence before approximation

**Proposition 255.1 (Finite physical unitary and both flag laws).** For the original binary physical pair of §245, with $P=M_{\eta,b}$, $Q=M_{0,b}$, $0<\eta<1$ and $0<t\le1/2$, the original experiment is exactly equivalent to $(P,M_{it,b})$, and the grouped experiment to $(P,Q)$, at each finite copy number. The maps below restore the complete physical label law and its conditional qubits.

*Proof.* Put $a=1-b$, $x_b=\sqrt{ab}$. The original states and the grouped states are respectively

$$
\rho=\bigoplus_{j=\pm1,k=0,1}\tfrac14P,\quad
\sigma=\bigoplus_{j,k}\tfrac14M_{i j(-1)^k t,b};\qquad
\rho_T=\bigoplus_{k=0,1}\tfrac12P,\quad
\sigma_T=\bigoplus_k\tfrac12Q.
\tag{255.1}
$$

Let $R$ be a real determinant-one orthogonal matrix diagonalizing $P$, larger eigenvalue first. Such a choice exists since $P$ is real symmetric and its spectral gap is positive. Set $d_b=(R^*QR)_{01}\in\mathbb R$ and $z_\pm=d_b\mp itx_b$. Since $R^*YR=Y$, these are the off-diagonal entries of $R^*M_{\pm it,b}R$, and their diagonals agree. With

$$
W_b=R\operatorname{diag}(1,z_-/z_+)R^*,\qquad H_+=I,\quad H_-=W_b,
\tag{255.2}
$$

$|z_-/z_+|=1$, $W_bPW_b^*=P$, and $W_bM_{-it,b}W_b^*=M_{it,b}$. The last identity follows because the transformed off-diagonal is $z_-\overline{z_-/z_+}=z_+$. In the degenerate case that the two sign matrices coincide, use the identity instead.

Read/dephase the actual flags, compute $h=j(-1)^k$, apply $H_h$ and discard them. Conversely sample $h,k$ independently and fairly, put $j=h(-1)^k$, and apply $H_h^*$ before outputting the flags and qubit. The output weights are exactly $1/4$ and its conditional states are precisely (255.1) under both hypotheses. For the grouped pair discard or independently sample its fair $k$ flag. The tensor products of these CPTP maps give the asserted exact equivalences for every $N$. They use the known family parameters, and a single map works for both hypotheses. $\square$

**Corollary 255.2 (Linear physical comparison).** Let $x=Nb\le M$. Each physical $N$-copy binary experiment is within $C_Mb$ in both directional deficiencies of its Poisson–coherent pair at intensity $x$: the original pair $(L_\eta(x),L_{it}(x))$ and the grouped pair $(L_\eta(x),L_0(x))$. These pairs are exactly equivalent to the count-and-qubit models of (245.5) with $\ell=x$.

*Proof.* Compose Proposition 255.1 with Theorem 252.1 and its reverse map. For each binary coherent pair, its span is isometric, after an irrelevant vector phase choice, to the qubit pair with the same overlap modulus. The original modulus is $e^{-x(\eta^2+t^2)/2}$ and the grouped modulus $e^{-x\eta^2/2}$, exactly (245.5). Compress to the span and reset its orthogonal complement to define the forward CPTP map; embed by the inverse span isometry for the reverse. Retain the independent count. This proves exact equivalence to the stated limiting models. No random sign-group size is replaced by $N/2$ and no label string is omitted. The uniform Schur estimates also apply when the specified physical parameters vary; constants require no positive eigenvalue floor. $\square$

## 256. Intensity Lipschitz transfer and statistical errors

**Proposition 256.1 (Uniform intensity transfer away from zero).** For $x,y\ge\varepsilon>0$ and all $|c|\le1$,

$$
\mathsf T(L_c(x),L_c(y))
\le |x-y|+|\sqrt x-\sqrt y|
\le\left(1+\frac1{2\sqrt\varepsilon}\right)|x-y|.
\tag{256.1}
$$

Consequently on each fixed compact neighborhood of $\ell>0$, the two physical comparisons in Corollary 255.2 have absolute error $C(b+|Nb-\ell|)$ in both directions. The physical reverse deficiency differs from $\delta(\ell)$ of §245 by at most this order, and every fixed-prior optimal binary testing risk has the same absolute stability bound. Parameters $\eta,t$ in this last comparison are held identical in the compared finite and intensity models.

*Proof.* Poisson addition couples the count laws with error at most $(1-|c|^2)|x-y|$. The coherent amplitudes have the same phase and differ by at most $|\sqrt x-\sqrt y|$, so (254.5), the pure-state bound and the tensor-product triangle inequality give (256.1). The identity map on the common count/oscillator space works in either direction. Compose these maps with Corollary 255.2. For deficiency, compose an arbitrarily near-optimal reconstruction channel with the simulation maps on both sides; contraction and the triangle inequality give both inequalities comparing the two infima. A test composed with a simulation map changes each conditional probability by at most its half-trace error, so the prior-weighted risk has the same bound. $\square$

## 257. Quantitative input attribution and exact scope

The source inputs are the owner's [linear-rate.txt](../next-petz-uniform-linear-rate-20261204/linear-rate.txt), [uniform-linear-rate.txt](../next-petz-uniform-linear-rate-20261204/uniform-linear-rate.txt), and the exact finite unitary in §2 of [physical-limit-proof.txt](../next-petz-uniform-linear-rate-20261204/physical-limit-proof.txt). The supplied Pro [linear audit](../next-petz-uniform-linear-rate-20261204/oracle-linear-audit.txt) approves the linear argument with exposition repairs; the separate [uniform audit](../next-petz-uniform-linear-rate-20261204/oracle-uniform-audit.txt) approves the full closed-disk extension with the intermediate-vacuum and inverse-extension amendments. Those amendments are explicit above. One incidental inequality in the uniform audit reads $lp\le Mb$; the proof here uses the correct $lp\le mb\le M$, which is sufficient for its moment bound. Exact supplied bytes and hashes are retained in the accompanying manifest; these editorial proofs have not received a further Pro verdict.

This is a repository-derived quantitative follow-up to PR #397, using standard Schur–Weyl decomposition, Poisson coupling and coherent-state geometry. The result is one channel pair with absolute $O_M(b)$ errors over the full closed disk, arbitrary $mb\le M$ and all $0<b\le1/4$, together with the actual finite flag unitary and local intensity transfer. The inverse claim is restricted to the Schur-embedded tensor family, with full-space CPTP resets. It includes varying $c$ and singular endpoints. The fixed-family strict testing gap and the iterated large-intensity exponent in §§249–250 keep their original scopes. No simultaneous unbounded-intensity rate, general Petz $C(2)$/$C(3)$ theorem, external priority, Lean verification, frozen coverage or official formal acceptance is asserted.

## 追加锚（本行以下为增补区）

## 258. Three rank-one physical hypotheses: iid and balanced designs

This increment uses the rank-one boundary of the physical qubit family (252.1) and the same actual labels as (255.1). Its comparison is between iid physical labels and a fixed balanced physical design. It does not identify the balanced design with the output of label erasure. The physical erasure of $j$ remains a partial trace; both labels are explicit in the iid experiment below.

For $a\in\{0,1,2\}$, $h\in\{+1,-1\}$ and $0<b<1/2$, let

$$
\psi_{a,h}=\sqrt{1-b}|0\rangle+\sqrt b\,e^{2\pi i a h/3}|1\rangle.
\tag{258.1}
$$

Its density is $M_{c,b}$ at $c=e^{2\pi i a h/3}$, hence is rank one. A physical label is $(j,k)\in\{\pm1\}\times\{0,1\}$ with $h=j(-1)^k$. For a complete ordered string $s=((j_1,k_1),\ldots,(j_N,k_N))$, put

$$
p_s=4^{-N},\quad h_\nu=j_\nu(-1)^{k_\nu},\quad
\phi_{a,s}=\bigotimes_{\nu=1}^N\psi_{a,h_\nu},\qquad
\rho_a^R=\sum_s p_s|s\rangle\langle s|\otimes|\phi_{a,s}\rangle\langle\phi_{a,s}|.
\tag{258.2}
$$

Thus the full iid physical law, including both labels and their actual qubit correlations, is retained. For even $N$, choose a fixed ordered string $s_0$ with exactly $N/2$ signs of each type, for example $k_\nu=0$ throughout and $j_\nu=+1$ in the first half, $-1$ in the second. Define $\beta_a=\phi_{a,s_0}$ and $\rho_a^B=|\beta_a\rangle\langle\beta_a|$. Adjoining the fixed label $s_0$ gives an exactly equivalent version of $B_N$.

Write $R_N=(\rho_a^R)_{a=0}^2$, $B_N=(\rho_a^B)_{a=0}^2$ and

$$
\delta(E,F)=\inf_{\Phi\ {m CPTP}}\max_{a=0,1,2}\mathsf T(\Phi(\rho_a^E),\rho_a^F).
\tag{258.3}
$$

The infimum allows arbitrary collective channels, including hypothesis-dependent output label probabilities induced by the same channel.

**Theorem 258.1 (Exact binary equivalence and two directional linear orders).** Every two-hypothesis subexperiment of $R_N$ is exactly equivalent in both directions to the corresponding subexperiment of $B_N$, for every even $N$ and $0<b<1/2$. For any sequence of even $N\to\infty$ and $Nb\to\ell\in(0,\infty)$,

$$
\delta(R_N,B_N)=\Theta_\ell(N^{-1}),\qquad
\delta(B_N,R_N)=\Theta_\ell(N^{-1}).
\tag{258.4}
$$

The lower and upper constants can be chosen positive and finite for all sufficiently large terms of the sequence. An exact asymptotic coefficient is supplied below for the equal-prior three-state testing-risk gap, not for either optimal deficiency.

## 259. Conditional cyclic Gram geometry and exact binary channels

**Lemma 259.1 (The physical Gram matrices).** Set

$$
z=1-b+be^{2\pi i/3},\quad \alpha=\arg z,\quad g=|z|^N,\quad
m_s=\#\{\nu:h_\nu=+1\},\quad \theta_s=(2m_s-N)\alpha.
\tag{259.1}
$$

With inner products linear in the second argument, the Gram matrix of $(\phi_{0,s},\phi_{1,s},\phi_{2,s})$ is $G_g(\theta_s)$, with diagonal entries one, cyclic entries $(a,a+1\bmod3)$ equal to $ge^{i\theta_s}$, and predecessor entries their conjugates. The balanced Gram matrix is $G_g(0)>0$. The eigenvalues of $G_g(\theta)$ are

$$
1+2g\cos(\theta+2\pi k/3),\qquad k=0,1,2,
\tag{259.2}
$$

in a fixed Fourier basis, up to an irrelevant ordering. On the actual label law,

$$
\mathbb E\theta_s=0,\quad
\mathbb E\theta_s^2=N\alpha^2,\quad
\mathbb E\theta_s^4=(3N^2-2N)\alpha^4.
\tag{259.3}
$$

If $Nb\to\ell>0$, then $g\to g_*=e^{-3\ell/2}\in(0,1)$ and $N^2\alpha^2\to3\ell^2/4$.

*Proof.* A positive-sign single-copy cyclic overlap is $z$; a negative-sign overlap is $\bar z$. The closing pair $2\to0$ has the same overlap since $e^{2\pi i(0-2)/3}=e^{2\pi i/3}$. Their products give (259.1). Diagonalization of the circulant gives (259.2); at zero its eigenvalues are $1+2g,1-g,1-g>0$. The signs under (258.2) are independent and fair, giving their second and fourth moments in (259.3). Finally $\log|z|/b\to-3/2$ and $\alpha/b\to\sqrt3/2$ by differentiating the logarithm at $b=0$. $\square$

*Proof of the binary assertion in Theorem 258.1.* For a specified pair $a\ne a'$, every conditional pair has overlap modulus $g$, equal to that of the balanced pair. Multiply one vector by a scalar phase so that its pair Gram agrees with the balanced Gram. The map between their spans preserving these two vectors is an isometry. Read $s$, apply the conditional span isometry, and discard the label to simulate the balanced pair exactly. Conversely sample the complete string with probability $4^{-N}$ and apply the inverse span isometry. Extend each map by compression to its input span and a fixed-state reset on the orthogonal complement. These are single CPTP maps for the chosen pair and restore all physical labels and their conditional qubits. The maps may depend on the chosen pair; no one common exact map for all three hypotheses follows. $\square$

## 260. The actual three-state POVM and its curved risk gap

**Proposition 260.1 (Exact equal-prior optimal success).** Put $S(\theta)=\sqrt{G_g(\theta)}$ on actual conditional Gram matrices and

$$
Z_g(\theta)=\sum_{k=0}^2\sqrt{1+2g\cos(\theta+2\pi k/3)},\qquad
P_g(\theta)=Z_g(\theta)^2/9.
\tag{260.1}
$$

The optimal equal-prior success probabilities are

$$
P_{\rm succ}(R_N)=\mathbb E_sP_g(\theta_s),\qquad
P_{\rm succ}(B_N)=P_g(0).
\tag{260.2}
$$

*Proof.* For a conditional physical column map $X_s e_a=\phi_{a,s}$, take its polar partial isometry $U_s=X_sG_g(\theta_s)^{\dagger/2}$, where $\dagger$ denotes the supported inverse. Then $X_s=U_sS(\theta_s)$ and $U_s^*U_s$ is the support projection of $S$. An actual POVM on the physical span is

$$
E_{a,s}=U_s|e_a\rangle\langle e_a|U_s^*.
\tag{260.3}
$$

Its sum is the projection onto the physical span; assign the orthogonal complement to any fixed outcome to make a POVM on the whole space. It gives success $d^2$, with $d=Z_g(\theta_s)/3$, because all diagonal entries of the square root of a circulant are $d$. For optimality work in the supported coordinate realization. The operator $Y=dS/3$ is dual feasible for the equal-prior discrimination problem:

$$
Y\succeq\tfrac13S|e_a\rangle\langle e_a|S.
\tag{260.4}
$$

On the support, conjugation by $S^{-1/2}$ reduces this to $dI\succeq|S^{1/2}e_a\rangle\langle S^{1/2}e_a|$, since the latter vector has squared norm $d$. On the kernel both sides vanish. Its dual trace is $d\operatorname{Tr}(S)/3=d^2$. This proves optimality, including rank drops in conditional tails. Measure the orthogonal physical label first and use (260.3) in each branch. As the weights $p_s$ are the same under every hypothesis, independent branch optima give the first formula; the balanced formula is the same calculation at zero. $\square$

**Theorem 260.2 (Exact testing-risk coefficient).** Let $A=1+2g$, $B=1-g$. Then

$$
\begin{aligned}
Z_g'(0)&=0,\\
Z_g''(0)&=-\frac g{\sqrt A}+\frac g{\sqrt B}-\frac{3g^2}{2B^{3/2}}<0,\\
P_g''(0)&=\frac{2Z_g(0)Z_g''(0)}9<0.
\end{aligned}
\tag{260.5}
$$

Along the sequence of Theorem 258.1,

$$
\lim N\,[P_{\rm succ}(B_N)-P_{\rm succ}(R_N)]
=-\frac{3\ell^2}{8}P_{g_*}''(0)>0.
\tag{260.6}
$$

This is also the limiting coefficient for $N$ times the optimal error-risk difference $e(R_N)-e(B_N)$ at equal priors, and is a lower-bound coefficient for $\delta(R_N,B_N)$.

*Proof.* Differentiate (260.1) at zero to get (260.5). The strict inequality follows from

$$
\frac1{\sqrt B}-\frac1{\sqrt A}
=\frac12\int_B^A u^{-3/2}\,du
<\frac{3g}{2B^{3/2}}.
\tag{260.7}
$$

For $g$ in a fixed compact neighborhood of $g_*$ choose a uniform radius $r>0$ on which all three eigenvalues are bounded below and the first three derivatives are bounded. The tail $|\theta_s|>r$ has probability $O_\ell(N^{-2})$ by the fourth moment. Its contribution to $\mathbb E\theta_s^2$ is bounded by $r^{-2}\mathbb E\theta_s^4=O_\ell(N^{-2})$. Taylor's theorem on the complementary event and $\mathbb E|\theta_s|^3\le(\mathbb E\theta_s^4)^{3/4}$ yield

$$
P_g(0)-\mathbb E P_g(\theta_s)
=-\tfrac12P_g''(0)N\alpha^2+O_\ell(N^{-3/2}).
\tag{260.8}
$$

Lemma 259.1 proves the limit. Compose any channel from $R_N$ to $B_N$ with the optimal balanced POVM. A maximal half-trace error $e$ changes its equal-prior success by at most $e$, giving $\delta(R_N,B_N)\ge P_{\rm succ}(B_N)-P_{\rm succ}(R_N)$. This decision bound supplies no reverse-direction lower bound, and no equality with optimal deficiency is asserted. $\square$

## 261. Common polar-isometry channels in both directions

**Proposition 261.1 (Two directional upper bounds).** Along the sequence of Theorem 258.1 there are common CPTP maps for the three hypotheses with error $C_\ell/N$ in each direction.

*Proof.* For the forward map read $s$ and compress its physical span through $U_s^*$ into the common coordinate space $\mathbb C^3$, with a fixed reset on the orthogonal complement. It sends $\phi_{a,s}$ exactly to $S(\theta_s)e_a$. Let $U_B=X_BG_g(0)^{-1/2}$, where $X_Be_a=\beta_a$; this is an isometry on $\mathbb C^3$. Discard the label and apply $U_B$. Thus its output on hypothesis $a$ is the image under a fixed isometry of the average column projector

$$
\mathbb E_s\bigl[S(\theta_s)|e_a\rangle\langle e_a|S(\theta_s)\bigr].
\tag{261.1}
$$

On $|\theta_s|\le r$ these projectors have uniformly bounded second derivatives in trace norm, using the fixed Fourier eigenbasis and the local positive eigenvalue bounds. The involution flipping every $j_\nu$ preserves $p_s$, sends $\theta_s$ to $-\theta_s$, and preserves this event; its first-order term cancels in the average. The residual is $O(\mathbb E\theta_s^2)=O_\ell(N^{-1})$. The tail contributes $O_\ell(N^{-2})$, since each column projector has trace one. Compare with $S(0)|e_a\rangle\langle e_a|S(0)$ and apply $U_B$. This proves the forward bound. It is the averaged channel that has this error; individual conditional strings need not have error $O(N^{-1})$.

For the reverse map use the full physical strings and a coherent label copy:

$$
\chi_a=\sum_s\sqrt{p_s}|s\rangle_F|s\rangle_E|\phi_{a,s}\rangle.
\tag{261.2}
$$

Their Gram matrix $\bar G=\mathbb E G_g(\theta_s)$ has cyclic entries $g\mathbb E\cos\theta_s$, since the phase law is symmetric. Hence

$$
\|\bar G-G_g(0)\|\le Cg\mathbb E\theta_s^2=O_\ell(N^{-1}).
\tag{261.3}
$$

Both are positive definite with spectra bounded below for large $N$. Let $X_Fe_a=\chi_a$ and $U_F=X_F\bar G^{-1/2}$. This is an isometry. On the balanced physical span apply the isometry $U_FU_B^*$, completing it to a CPTP channel with a fixed reset on the orthogonal complement. Its output vector before discarding $E$ is

$$
U_F\sqrt{G_g(0)}e_a,
\qquad
\chi_a=U_F\sqrt{\bar G}e_a.
\tag{261.4}
$$

The two Gram matrices commute in the fixed Fourier basis and have a common positive lower eigenvalue bound, so scalar square-root Lipschitz continuity gives

$$
\|\sqrt{\bar G}-\sqrt{G_g(0)}\|\le C_\ell\|\bar G-G_g(0)\|=O_\ell(N^{-1}).
\tag{261.5}
$$

Their column-vector distance bounds their pure-state half-trace distance. Discarding $E$ sends $|\chi_a\rangle\langle\chi_a|$ exactly to (258.2), with both physical labels in their full iid law, proving the reverse bound by contraction. The constructed approximate channel itself is allowed to have label probabilities depending on $a$. $\square$

## 262. Quantitative reverse obstruction for arbitrary collective channels

**Theorem 262.1 (Cyclic defect, including variable output probabilities).** For any CPTP map from $B_N$ to $R_N$ with maximal half-trace error $e$,

$$
\mathbb E_s|1-e^{3i\theta_s}|^2
\le\left(8+\frac{216}{g}+\frac{288}{g^2}\right)e.
\tag{262.1}
$$

No preservation of the target flag probabilities is assumed. In particular

$$
\liminf N\delta(B_N,R_N)
\ge\frac{27\ell^2}{4(8+216e^{3\ell/2}+288e^{3\ell})}>0.
\tag{262.2}
$$

*Proof.* Dephase the output labels, which fixes every target and cannot enlarge error. Choose one Stinespring isometry for this channel, common to all three pure balanced inputs, and write its unnormalized label branches as

$$
v_{a,s}=\phi_{a,s}\otimes u_{a,s}+r_{a,s},\qquad
(\langle\phi_{a,s}|\otimes I)r_{a,s}=0.
\tag{262.3}
$$

Set $X_{a,s}=\operatorname{Tr}_E|v_{a,s}\rangle\langle v_{a,s}|$ and $\epsilon_{a,s}=\|X_{a,s}-p_s|\phi_{a,s}\rangle\langle\phi_{a,s}|\|_1$. Orthogonal output flags give $\sum_s\epsilon_{a,s}\le2e$. Testing the difference with the complementary projector and with the target projector, and compressing its off-diagonal column, respectively give

$$
\|r_{a,s}\|^2\le\epsilon_{a,s},\quad
|\|u_{a,s}\|^2-p_s|\le\epsilon_{a,s},\quad
\|(I\otimes\langle u_{a,s}|)r_{a,s}\|\le\epsilon_{a,s}.
\tag{262.4}
$$

The last norm is exactly the trace norm of $(I-|\phi\rangle\langle\phi|)X_{a,s}|\phi\rangle\langle\phi|$. Normalization gives $\sum_s\|u_{a,s}\|^2\le1$.

For each cyclic edge $i\to j=i+1\bmod3$ put

$$
D_{ij}=\tfrac12\sum_s\|u_{i,s}-e^{i\theta_s}u_{j,s}\|^2.
\tag{262.5}
$$

The leading contribution to the real part of the Stinespring overlap is

$$
\frac g2\sum_s(\|u_{i,s}\|^2+\|u_{j,s}\|^2
-\|u_{i,s}-e^{i\theta_s}u_{j,s}\|^2)\le g(1-D_{ij}).
\tag{262.6}
$$

The full real overlap is exactly $\langle\beta_i,\beta_j\rangle=g$, because the common isometry preserves it. In the mixed term $\langle\phi_i\otimes u_i,r_j\rangle$, replace $u_i$ by $e^{i\theta_s}u_j$ plus its difference. Equation (262.4) bounds it by $\epsilon_{j,s}+\|u_i-e^{i\theta_s}u_j\|\|r_j\|$. In the other mixed term replace $u_j$ by $e^{-i\theta_s}u_i$ plus its difference and use the corresponding $i$ bound. On summing, the two direct terms cost at most $4e$, the two Cauchy–Schwarz terms at most $4\sqrt{eD_{ij}}$, and the residual-residual sum at most $2e$. Thus

$$
gD_{ij}\le6e+4\sqrt{eD_{ij}},\qquad
D_{ij}\le\left(\frac{12}{g}+\frac{16}{g^2}\right)e,
\tag{262.7}
$$

where the second inequality uses $4\sqrt{eD}\le(g/2)D+(8/g)e$.

In each branch telescope the differences in (262.5) with successive multipliers $1,e^{i\theta_s},e^{2i\theta_s}$. Their sum is $(1-e^{3i\theta_s})u_{0,s}$. Squaring and using Cauchy–Schwarz gives

$$
\sum_s|1-e^{3i\theta_s}|^2\|u_{0,s}\|^2
\le6(D_{01}+D_{12}+D_{20}).
\tag{262.8}
$$

Replacing $\|u_{0,s}\|^2$ by $p_s$ costs at most $8e$, by (262.4) and $|1-e^{3i\theta_s}|^2\le4$. Substitute (262.7) to obtain (262.1). This explicitly accounts for hypothesis-dependent output probabilities and arbitrary mixed outputs of an unrestricted collective channel.

Independence of the actual physical signs gives

$$
\mathbb E e^{3i\theta_s}=(\cos3\alpha)^N,\qquad
N\mathbb E|1-e^{3i\theta_s}|^2=2N(1-(\cos3\alpha)^N)\longrightarrow\frac{27\ell^2}{4}.
\tag{262.9}
$$

Here $N\alpha^2\to0$ and $N^2\alpha^2\to3\ell^2/4$; expanding the cosine and its $N$th power proves the limit. Taking the infimum in (262.1) and using $g\to g_*$ proves (262.2). Combine this bound with Proposition 261.1 and Theorem 260.2 to finish (258.4). $\square$

## 263. Three-state input attribution and remaining scope

The supplied [proof](../next-petz-three-hypothesis-phase-20261204/proof.txt) gives the exact physical Gram family, testing formula, curvature, binary equivalences and two upper channels. The first Pro [audit](../next-petz-three-hypothesis-phase-20261204/oracle-audit.txt) accepted the forward order and risk coefficient after clarifying the common-coordinate forward channel and the polar reverse channel, and correctly left a reverse order lower bound unproved by that first argument. Those channel clarifications are explicit in §261. The subsequent [reverse-lower.txt](../next-petz-three-hypothesis-phase-20261204/reverse-lower.txt) supplies the quantitative defect proof, independently checked in the second Pro [audit](../next-petz-three-hypothesis-phase-20261204/oracle-reverse-audit.txt), including variable output probabilities and the constants in (262.1). This later theorem supplies the missing reverse lower bound; the two audit scopes are kept distinct. The exact owner files are preserved and their hashes, together with those of the supplied numerical replay and output, are recorded in the input manifest. The numerical replay is finite evidence for the analytic coefficients, not the proof. No further Pro review of this editorial expansion is claimed.

The result concerns exactly the three rank-one physical hypotheses (258.1), the complete iid four-label law (258.2), and a fixed balanced comparison for even $N$ with $Nb\to\ell\in(0,\infty)$. Every binary subexperiment has zero deficiencies exactly, while both three-hypothesis deficiencies have order $N^{-1}$. The exact curvature coefficient in (260.6) belongs to the testing-risk gap; (262.2) is an explicit lower bound, and neither is asserted to equal the optimal deficiency coefficient. This is a repository-derived use of standard pure-state Gram geometry, discrimination duality and Stinespring dilations. No external priority, general binary-versus-ternary theorem, arbitrary three-state label-erasure theorem, general Petz $C(2)$/$C(3)$ theorem, Lean verification, frozen coverage or official formal acceptance is asserted.

## 追加锚（本行以下为增补区）

## 264. True-loss grouping in a fixed-core product-anchor chart

This batch continues §§234–239 and the supported decoder identities (201.4)–(201.7). It first proves the complex-disk and three-coordinate coercivity needed for a larger product-anchor chart, then gives its actual bounded-label compression. It keeps the original heterogeneous source conditionals and weights. All earlier manuscript bytes and historical qualifications remain unchanged.

Let $R=\mathbb C^2$, $K=\mathbb C^n$ in a fixed physical classical basis, and write $X,Y,Z$ for the Pauli matrices. Fix

$$
0<b<\tfrac14,\quad a=1-b,\quad x=\sqrt{ab},\quad
0<\eta<1,\quad Q=\operatorname{diag}(a,b),\quad P=Q+\eta xX,
\quad B=\bigoplus_{i=1}^n w_iQ,
\quad w_i>0,\quad\sum_iw_i=1.
\tag{264.1}
$$

Thus $P,Q$ have the same diagonal populations, $[P,Q]\ne0$, $\det P=ab(1-\eta^2)>0$, and $Q^{-1/2}PQ^{-1/2}=I+\eta X$. Fix $0<c\le1\le C<\infty$. Each actual reference $T_j$ preserves the physical $K$ blocks and satisfies

$$
cB\le T_j\le CB,\qquad \operatorname{Tr}_KT_j=Q.
\tag{264.2}
$$

Use exactly the states, weights, aggregate marginal and true loss of (234.2): $\beta_j>0$, $\alpha_j\ge0$, both probability vectors, arbitrary supported source densities $\rho_j$, and $\sum_j\alpha_j\operatorname{Tr}_K\rho_j=P$. In particular the sources may be singular and have arbitrary coherence between physical $K$ blocks; their individual retained marginals need not equal $P$. Reference coherence between distinct $K$ blocks is outside this chart. Put $L=(I+\eta X)\otimes I_K$, $\Phi(T)=\sqrt T L\sqrt T$ and $Y_j=\Phi(T_j)$.

For any grouping of external labels only, use the actual $\beta_b=\sum_{j\in b}\beta_j$, $\lambda_j=\beta_j/\beta_b$, $S_b=\sum_{j\in b}\lambda_jT_j$ and $W_b=\sum_{j\in b}\lambda_j\Phi(T_j)-\Phi(S_b)$. Define its actual radius by $r=\max_{b,j\in b}|T_j-S_b|_B$. The index $b$ for a cell is distinct from the scalar $b$ in (264.1).

**Theorem 264.1 (True-loss drift on the common product chart).** There is a finite $C_{\rm chart}=C_{\rm chart}(n,c,C)$ such that every experiment and every grouping just specified satisfy

$$
\sum_b\beta_b\|W_b\|_1
\le C_{\rm chart}r\sqrt{[1+\operatorname{TV}(\alpha,\beta)]\Delta}
\le\sqrt2 C_{\rm chart}r\sqrt\Delta.
\tag{264.3}
$$

The constant is independent of the number of original external labels, every individual $w_i$, all positive spectral minima, $b$, $\eta$ and $1-\eta^2$. It may depend on the fixed physical core size $n$ and the chart bounds $c,C$. Sections 265–267 prove the theorem; §268 establishes a dimension-explicit signed partition and §269 proves the completed-decoder consequence.

## 265. Complex-disk certificate and population coercivity

For the analytic input first take two physical blocks and $B_2=(Q/2)\oplus(Q/2)$. For $v=(z,s,t)$ with $|v|\le1/2$ put

$$
M_v=Q+Q^{1/2}(zZ+sX+tY)Q^{1/2},\qquad
T_v=\tfrac12M_v\oplus\tfrac12M_{-v}.
\tag{265.1}
$$

Here $\det M_v=ab(1-|v|^2)$ and $\operatorname{Tr}M_v=1+(a-b)z$. The individual block populations and traces really vary, but $(M_v+M_{-v})/2=Q$, so $T_v$ is a density with exactly marginal $Q$ and $B_2/2\le T_v\le3B_2/2$. The complex disk is precisely $z=0$; it includes both real and imaginary coherences. For the linear tangent $J_h=T_h-B_2$, $|J_h|_{B_2}=|h|$ by $(h\cdot\sigma)^2=|h|^2I$.

Use (235.1) with the valid upper constant $2$, giving row weight $(Q+uI)^{-1}$ on each block. Write $h_0=1-\eta^2$ and

$$
d_0=a+u+bh_0u^2,\quad d_1=b+u+ah_0u^2,\qquad
K_u=\begin{pmatrix}(a+bh_0u)/d_0&\eta x/d_0\\ \eta x/d_1&(b+ah_0u)/d_1\end{pmatrix}.
\tag{265.2}
$$

This solves $QK_u+uK_uP=P$. For a single physical tangent $J=Q^{1/2}(zZ+sX+tY)Q^{1/2}/2$, let $E(H)^2=\int_0^\infty\|(Q+uI)^{-1/2}[(I-uK_u)H-JK_u]\|_2^2du$, with one constant Hermitian $H$ on the entire axis. Set $j=x(s-it)/2$ and $R=(I-uK_u)H-JK_u$. Its exact first residual row gives

$$
d_0R_{00}=(a+bu)H_{00}-\eta xuH_{10}-J_{00}(a+bh_0u)-j\eta x\,d_0/d_1.
\tag{265.3}
$$

**Lemma 265.1 (Both coherent directions from the complex disk).** Put $m=9/2048$ and $\kappa=m/\sqrt{1800}=3/(20480\sqrt2)$. For every population component $z$ and every constant Hermitian fit,

$$
E(H)\ge\frac{\kappa}{\sqrt2}\eta x\sqrt{s^2+t^2}.
\tag{265.4}
$$

*Proof.* On $u=bv$, $1\le v\le2$, all fit terms and the additional $J_{00}$ term in (265.3) are complex affine functions of $v$. Set $F(v)=(ab/2)d_0(bv)/d_1(bv)$. Since $d_0\le2$ and $a+u\le5/4$, retaining only $R_{00}$ gives $E(H)^2\ge(b/5)\int_1^2|q(v)-\eta(s-it)F(v)|^2dv$ for an affine complex $q$. Allowing every affine $q$ only weakens this lower bound. Direct differentiation gives

$$
(d_0/d_1)''(u)=\frac{2(a-b)[1-bh_0+3ah_0u+3ah_0^2u^2+ah_0^2u^3]}{d_1^3}.
\tag{265.5}
$$

On this interval $d_1\le4b$, $a\ge3/4$, $a-b\ge1/2$ and $1-bh_0\ge a$. Including the $b^2$ chain-rule factor gives $F''(v)\ge a^2(a-b)/64\ge m$. For $g(v)=(v-1)^2(2-v)^2$, $g=g'=0$ at both endpoints, $\int_1^2g=1/30$, and $\int_1^2(g'')^2=4/5$. Two integrations by parts annihilate every complex affine $q$. Cauchy–Schwarz gives $\int|q-\eta(s-it)F|^2\ge\eta^2(s^2+t^2)m^2/720$. Thus $E(H)^2\ge b\eta^2(s^2+t^2)m^2/3600\ge(\kappa^2/2)\eta^2ab(s^2+t^2)$. The opposite block has the same infimum. This proves the genuine complex-disk certificate, with no rotation symmetry assumption. $\square$

**Lemma 265.2 (All three directions on one physical block).** With the same row weight,

$$
\inf_{H=H^*}E(H)\ge c_0\eta x\sqrt{z^2+s^2+t^2},\qquad c_0=\kappa/128.
\tag{265.6}
$$

*Proof.* The exact zero fit $zP/2$ for $zQ/2$ follows from (265.2). Subtract it and write the remaining fit as $G+\left(\begin{smallmatrix}0&j\\\bar j&0\end{smallmatrix}\right)$ with $G$ Hermitian. The translated tangent has diagonal $(0,-zb)$. The exact residual identities are

$$
\begin{aligned}
d_0R_{01}&=(a+bu)G_{01}-\eta xuG_{11}+jB_{\rm top}(u),\\
d_1R_{10}&=(b+au)G_{10}-\eta xuG_{00}+zb\eta x+\bar jB_{\rm bot}(u),\\
B_{\rm top}(u)&=\frac{\eta^2u[bu+ad_0/d_1]}{1+u},\qquad
B_{\rm bot}(u)=\frac{\eta^2u[au+bd_1/d_0]}{1+u}.
\end{aligned}
\tag{265.7}
$$

For example $K_{00}-(1+u)^{-1}=-b\eta^2u/[(1+u)d_0]$ and its exchanged counterpart give these formulas. On $[1,2]$, the polynomial $f(v)=28-18v$ has $\int f=1$, $\int vf=0$, $\int f^2=28$. The top row has $d_0\le4$, $a+u\le3$, $B_{\rm top}\le5\eta^2$, so its $f$ moment gives

$$
a|G_{01}|\le\sqrt{1344}E(H)+5\sqrt{28}\eta^2|j|.
\tag{265.8}
$$

On the separate interval $u=bv$, $1\le v\le2$, $d_1\le4b$, $b+u\le3b$, $d_0\ge3/4$ and $B_{\rm bot}/b\le8\eta^2$. The actual bottom-row energy becomes $\int|R_{10}(bv)|^2/(1+v)dv$, with no lost $b$ factor. Taking its $f$ moment after division by $b$ yields

$$
|G_{10}+z\eta x|\le\sqrt{1344}E(H)+8\sqrt{28}\eta^2|j|.
\tag{265.9}
$$

The same fitted $G$ occurs on both intervals. Using $G_{10}=\overline{G_{01}}$, $a\ge3/4$, $|j|=x\sqrt{s^2+t^2}/2$ and $\eta^2\le\eta$ gives

$$
|z|\eta x\le\tfrac73\sqrt{1344}E(H)
 +\tfrac{22}3\sqrt{28}\eta x\sqrt{s^2+t^2}.
\tag{265.10}
$$

Combine (265.4) and (265.10), then use $|h|\le|z|+\sqrt{s^2+t^2}$. The resulting coefficient of $E(H)$ is at most $64\sqrt2/\kappa<128/\kappa$, proving (265.6). The two signed physical blocks consequently have $e_{B_2}(J_h)\ge(\kappa/64)\eta x|h|$, also a valid conservative constant. The argument uses the actual Hermitian coupling, not independent fits on the two intervals. Its constants stay uniform as $b\to0$, $\eta\to0$ or $\eta\to1$ from inside the stated open intervals. $\square$

## 266. Actual square-root curvature, including moving populations

**Lemma 266.1 (Three-coordinate curvature on every interior ball).** For each fixed $0\le R_0<1$, put $M_v=Q+Q^{1/2}(v\cdot\sigma)Q^{1/2}$ and $\Psi(v)=\sqrt{M_v}(I+\eta X)\sqrt{M_v}$. There is a finite $K(R_0)$ such that

$$
\|D^2\Psi(v)[h,h]\|_1\le K(R_0)\eta x|h|^2
\quad (|v|\le R_0).
\tag{266.1}
$$

*Proof.* Set $g(v)=\sqrt{1-|v|^2}$, $A_v=M_v+xg(v)I$ and $\tau_v=\operatorname{Tr}M_v+2xg(v)$. Cayley–Hamilton gives $A_v^2=\tau_vM_v$, with $A_v>0$, hence $\sqrt{M_v}=A_v/\sqrt{\tau_v}$. Here $\operatorname{Tr}M_v=1+(a-b)v_Z$, so $\tau_v\ge1-R_0>0$; its population derivative is retained. For $\gamma=\sqrt{1-R_0^2}$, $|Dg[h]|\le R_0|h|/\gamma$ and $|D^2g[h,h]|\le(\gamma^{-1}+R_0^2\gamma^{-3})|h|^2$. Thus $\tau_v^{-1}$ has bounded first two normalized derivatives depending only on $R_0$.

For $A_v,DA_v[h],D^2A_v[h,h]$, divided respectively by $1,|h|,|h|^2$, the $00$ entry is $O_{R_0}(1)$ and the other three entries are $O_{R_0}(x)$; use $b\le x\le1/2$. The $00,01,11$ entries of $A_vXA_v$ are respectively $A_{00}(A_{01}+A_{10})$, $A_{00}A_{11}+A_{01}^2$, $A_{11}(A_{01}+A_{10})$, with $10$ the conjugate. Each term and each first or second product-rule derivative retains an $O(x)$ factor. The same holds after division by $\tau_v$. The trace norm is bounded by the sum of absolute entries. Since $\Psi(v)=M_v+\eta A_vXA_v/\tau_v$, its affine part has zero Hessian and (266.1) follows.

For a concrete check at $R_0=1/2$, normalized entry bounds for $A_{00}$ are $(2,2,2)$, for $A_{11}$ are $(3x,2x,2x)$ and for each off-diagonal entry are $(x/2,x,0)$. Entries of $A_vXA_v$ and their first two derivatives are bounded by $(7x,11x,19x)$. Bounds for $\tau_v^{-1}$ are $(2,8,72)$. Consequently $K(1/2)=2(4\cdot19)+16(4\cdot11)+72(4\cdot7)=2872$ is valid. This checks the moving-trace contribution as well as both coherent directions. $\square$

On the complex disk $z=0$, the sharper elementary bounds $\|A_v\|\le3/2$, $\|DA_v[h]\|\le2x|h|$, $\|D^2A_v[h,h]\|\le2x|h|^2$ give the two-block Hessian bound $80\eta x|h|^2$. Lemma 265.1 then gives the disk drift constant $80/\kappa$. For the full ball use Lemma 265.2 and (266.1). In either case the exact zero fit at $B_2$ gives $e_{B_2}(T_v)=e_{B_2}(J_v)$; Taylor expansion at the actual $\beta$-weighted mean and $\sum\lambda_j|v_j-\bar v|^2\le2r\sum\lambda_j|v_j|$ give the true-loss drift through (235.2). The product-chart proof below handles the additional scalar coordinates rather than assuming they are coercive.

## 267. Weighted scalar perspective and the product-chart proof

Write the actual block coordinates as

$$
(T_j)_i=w_iQ^{1/2}G_{ji}Q^{1/2},\qquad
G_{ji}=\gamma_{ji}I+v_{ji}\cdot\sigma,\qquad cI\le G_{ji}\le CI.
\tag{267.1}
$$

The scalar $\gamma_{ji}$ is distinct from the original source weight $\alpha_j$; it is allowed to vary with both indices. It satisfies $c\le\gamma_{ji}\le C$ and $|v_{ji}|\le\gamma_{ji}-c$. Thus $\xi_{ji}=v_{ji}/\gamma_{ji}$ lies in the fixed ball of radius $R_0=1-c/C<1$.

**Lemma 267.1 (Weight-uniform transverse budget).** For the actual coupled seminorm (235.1) with upper constant $C$,

$$
\eta x\sum_iw_i|v_{ji}|\le\frac{\sqrt{nC}}{2c_0}e_B(T_j).
\tag{267.2}
$$

*Proof.* The scalar block $w_i\gamma_{ji}Q$ has exact constant fit $w_i\gamma_{ji}P$ at every shift. Translation by that fit removes the scalar coordinate without changing the infimum. Since $w_i\le1$ and $C\ge1$,

$$
(Cw_iQ+uI)^{-1}\ge C^{-1}(Q+uI)^{-1}.
\tag{267.3}
$$

Scale the tangent and fitted Hermitian variable in (265.6) by $2w_i$. This gives $e_i((T_j)_i)\ge(2c_0/\sqrt C)w_i\eta x|v_{ji}|$. Sum the squared block estimates and apply Cauchy–Schwarz over the fixed $n$ blocks. In the physical entropy comparison the row weights are block diagonal: off-diagonal source blocks do not enter the retained diagonal residuals and may be discarded as in the proof of (235.2). No constraint on original source coherence has been added. $\square$

*Proof of Theorem 264.1.* Suppress $i$ in a fixed cell. Homogeneity gives $\Phi((T_j)_i)=w_i\gamma_j\Psi(\xi_j)$. Its actual mean is $w_i\bar\gamma M_{\bar\xi}$, where

$$
\bar\gamma=\sum_j\lambda_j\gamma_j,\qquad
\bar v=\sum_j\lambda_jv_j,\qquad
\bar\xi=\bar v/\bar\gamma
=\frac{\sum_j\lambda_j\gamma_j\xi_j}{\bar\gamma}.
\tag{267.4}
$$

In particular $\sum_j\lambda_j\gamma_j(\xi_j-\bar\xi)=0$. Taylor expansion at this weighted mean, with Lemma 266.1 on $R_0=1-c/C$, cancels both the constant and linear terms exactly. Writing $K_{c,C}=K(1-c/C)$ gives

$$
\|(W_b)_i\|_1\le\tfrac12K_{c,C}w_i\eta x
\sum_j\lambda_j\gamma_j|\xi_j-\bar\xi|^2.
\tag{267.5}
$$

For a scalar plus a real Pauli combination the operator norm is $|\delta\gamma|+|\delta v|$. The actual radius therefore gives $|\gamma_j-\bar\gamma|+|v_j-\bar v|\le r$, and hence

$$
\begin{aligned}
\gamma_j|\xi_j-\bar\xi|&\le|v_j-\bar v|+|\gamma_j-\bar\gamma||\bar\xi|\le r,\\
\sum_j\lambda_j\gamma_j|\xi_j-\bar\xi|
&\le\sum_j\lambda_j|v_j|+|\bar v|\le2\sum_j\lambda_j|v_j|.
\end{aligned}
\tag{267.6}
$$

Since $\gamma_j\ge c$, (267.5) is at most $(K_{c,C}/c)rw_i\eta x\sum_j\lambda_j|v_j|$. Sum the physical block trace norms and apply Lemma 267.1 label by label. Finally (235.2) is exactly $\sum_j\beta_je_B(T_j)\le\sqrt{(1+\operatorname{TV})\Delta}$, not an unweighted squared budget. This proves (264.3), for example with

$$
C_{\rm chart}=\frac{K_{c,C}\sqrt{nC}}{2cc_0}.
\tag{267.7}
$$

The actual scalar-weighted mean is essential. No coercivity in the scalar direction, fixed scalar coordinate, lower bound on $w_i$, surrogate loss or substituted marginal was used. $\square$

## 268. Explicit signed residual partition in dimension two times the physical core

Put $d=2n$, $C_0=8+2\sqrt2$, $B_0=\sqrt{C_0+4}$ and $F_j=\ell_j\rho_j-Y_j$, where $\ell_j=\alpha_j/\beta_j$. These are arbitrary Hermitian signed matrices on the full physical core, including inter-block source coherence. Their real covering dimension is $d^2$, not $4n$.

**Lemma 268.1 (Dimension-explicit residual partition).** Given $D_*>0$ and $z>0$, choose

$$
\Lambda\ge3,\qquad \log\Lambda-1\ge8\sqrt{D_*}/z,
\qquad M\ge12\Lambda C_0/z,
\quad N_{\rm res}=1+(1+4M/z)^{d^2}.
\tag{268.1}
$$

For $0<\Delta\le D_*$ there is a partition into at most $N_{\rm res}$ cells with representatives $f_b$ such that $\sum_j\beta_j\|F_j-f_{g(j)}\|_1\le z\sqrt\Delta$. Every refinement then satisfies

$$
\sum_j\beta_j\|F_j-\bar F_{g(j)}\|_1\le2z\sqrt\Delta,
\qquad \sum_j\beta_j\|F_j\|_1\le B_0\sqrt\Delta.
\tag{268.2}
$$

*Proof.* The exact same-$Q$ decomposition (201.7) gives $\Delta=I+c_{\rm lab}+\chi$ with all three terms nonnegative. The actual conditional ordinary maps $\mathcal R_j$ are CPTP. The retained-qubit ordinary estimate and Pinsker, in their full-trace convention, give $\delta_j^2\le C_0I_j$ and $\|p_j-P\|_1^2\le2D(p_j\Vert P)$, where $\delta_j=\|\rho_j-\mathcal R_j(p_j)\|_1$ and $p_j=\operatorname{Tr}_K\rho_j$. Insert the exact decomposition $F_j=(\ell_j-1)Y_j+\ell_j[\rho_j-\mathcal R_j(p_j)]+\ell_j[\mathcal R_j(p_j)-Y_j]$. Thus

$$
\|F_j\|_1\le|\ell_j-1|+\ell_j\delta_j+\ell_j\|p_j-P\|_1.
\tag{268.3}
$$

Weighted Cauchy–Schwarz first gives $\sum\beta_j\|F_j\|_1\le\sqrt{2c_{\rm lab}}+\sqrt{C_0I}+\sqrt{2\chi}\le B_0\sqrt\Delta$. This constant depends on retained dimension two, not on environment size. At $\ell_j=0$, $F_j=-Y_j$ and (268.3) still holds.

For $h(\ell)=\ell\log\ell-\ell+1$, $h''(\ell)=1/\ell$ implies $|\ell-1|^2\le2\Lambda h(\ell)$ on $[0,\Lambda]$, including $h(0)=1$. Square (268.3) using three terms and use $\ell_j^2\le\Lambda\ell_j$ there. Since $C_0\ge2$,

$$
\sum_{\ell_j\le\Lambda}\beta_j\|F_j\|_1^2
\le3\Lambda[2c_{\rm lab}+C_0I+2\chi]\le3\Lambda C_0\Delta.
\tag{268.4}
$$

For $\ell_j>\Lambda\ge3$, $\|F_j\|_1\le\ell_j+1\le2(\ell_j-1)$ and $h(\ell_j)\ge(\log\Lambda-1)(\ell_j-1)$. Their total residual-norm mass is at most $2\Delta/(\log\Lambda-1)\le(z/4)\sqrt\Delta$. On the remaining labels with $\|F_j\|_1>M\sqrt\Delta$, (268.4) bounds that mass by $(3\Lambda C_0/M)\sqrt\Delta\le(z/4)\sqrt\Delta$. Give both tails the common zero representative.

The remaining $F_j/\sqrt\Delta$ lie in the trace-norm ball of radius $M$ in the real $d^2$-dimensional Hermitian space. A maximal $z/2$-separated subset covers at radius $z/2$; disjoint radius-$z/4$ balls give at most $(1+4M/z)^{d^2}$ representatives. Multiplying them by $\sqrt\Delta$, the remaining weighted error is at most $(z/2)\sqrt\Delta$. This proves the representative bound. In each refined cell keep its inherited representative and insert the actual $\beta$-weighted residual mean. Convexity bounds its mean error by its average representative error, giving the factor two in (268.2). This proves the required dimension dependence explicitly. $\square$

## 269. The actual completed decoder and bounded-label compression

**Theorem 269.1 (Actual compression at fixed physical core size).** For fixed $n,c,C,D_*>0$ as above and every $a_*>0$, every experiment (264.1)–(264.2) with $0\le\Delta\le D_*$ has a deterministic grouping of external labels only such that

$$
\|\rho-\mathcal D_\sigma(\rho_T)\|_1\le a_*\sqrt\Delta,
\qquad 0\le\Delta_T\le\Delta,\qquad
\mathcal D_\sigma(Y_T)=Y.
\tag{269.1}
$$

Both retained marginals are exactly the original $P,Q$. Here $Y_T$ is recomputed from the actual grouped reference and $\mathcal D_\sigma$ is its actual completed ordinary reference decoder. The output environment dimension is bounded in terms of $n,c,C,D_*,a_*$ alone.

*Proof.* For positive loss fix $z>0$ and $0<r\le c/2$. The normalized coordinates $(G_{j1},\ldots,G_{jn})$ lie in a max-operator-norm ball of radius $C$ in real dimension $4n$. A maximal $r/2$-separated set covers at radius $r/2$ and has at most $(1+4C/r)^{4n}$ points by packing. Assign references to its representatives and refine by Lemma 268.1. Each cell has diameter at most $r$, and its actual $\beta$-mean satisfies $|T_j-S_b|_B\le r$. The number of external cells is at most $(1+4C/r)^{4n}N_{\rm res}$, so the physical output environment dimension is at most

$$
n(1+4C/r)^{4n}N_{\rm res},\qquad d=2n.
\tag{269.2}
$$

Every $T_j,S_b$ is faithful on the actual core because all $w_i>0$ and $cB\le T_j$. Put $V_j=\sqrt{T_j}S_b^{-1/2}$. The branches $\sqrt{\lambda_j}V_j$ satisfy the exact noncommutative identities

$$
\sum_{j\in b}\lambda_jV_j^*V_j
=S_b^{-1/2}\Big(\sum_{j\in b}\lambda_jT_j\Big)S_b^{-1/2}=I,
\qquad V_j\Phi(S_b)V_j^*=\Phi(T_j).
\tag{269.3}
$$

The second identity cancels adjacent square roots and assumes no commutation. Complete by a fixed reset on any ambient complement; it vanishes on the physical inputs. This is a CPTP decoder with exact reverse ordinary-benchmark transport. The actual grouped source is $X_b=\beta_b[\Phi(S_b)+\bar F_b+W_b]$, so subtracting its decoded branches from the original source gives exactly

$$
\begin{aligned}
q_{\rm dec}\le{}&\sum_j\beta_j\|F_j-\bar F_{g(j)}\|_1
+\sum_j\beta_j\|\bar F_{g(j)}-V_j\bar F_{g(j)}V_j^*\|_1\\
&+\sum_b\beta_b\|W_b\|_1.
\end{aligned}
\tag{269.4}
$$

Here completeness makes the full cell decoder contractive on Hermitian $W_b$; individual branches need not be contractions. Thus arbitrary source coherences and unequal original weights are included at dimension $2n$.

The actual radius and $S_b\ge cB$ give $(1-r/c)S_b\le T_j\le(1+r/c)S_b$. Continuation II Lemma 193.3, whose proof works on any support of dimension at most $d$, gives

$$
\|V_j-I\|\le v_r=\sqrt{6d}\,r/c\qquad(r/c\le1/2).
\tag{269.5}
$$

Consequently $\|F-V_jFV_j^*\|_1\le(2+v_r)v_r\|F\|_1$. Since $\sum_b\beta_b\|\bar F_b\|_1\le B_0\sqrt\Delta$, (264.3), (268.2) and (269.4) yield

$$
q_{\rm dec}\le[2z+\sqrt2C_{\rm chart}r+B_0(2+v_r)v_r]\sqrt\Delta.
\tag{269.6}
$$

For example choose $z=a_*/4$, $r=\min\{c/2,a_*/(2A_{\rm alloc})\}$, where $A_{\rm alloc}=\sqrt2C_{\rm chart}+(\sqrt{6d}/c)B_0(2+\sqrt{6d}/2)$. Then the bracket is at most $a_*$. This allocation and (268.1)–(269.2) depend only on the stated fixed parameters.

The grouping leaves the physical retained core unchanged and therefore preserves both $P,Q$. Data processing along the original-to-grouped-to-retained chain gives $0\le\Delta_T\le\Delta$. At $\Delta=0$, supported Petz equality for the whole channel gives $\rho=Y$ and for the grouped channel gives $\rho_T=Y_T$. Group to one external cell and use (269.3), obtaining zero decoder error without division by $\sqrt\Delta$. This also proves the endpoint. $\square$

**Corollary 269.2 (Conditional strict-above-six transfer).** Fix $\xi>0$. If an actual datum in this chart has $\Delta>0$ and $\|\rho-Y\|_1^2/\Delta>6+\xi$, it has a grouping of bounded environment dimension depending only on $n,c,C,\xi$ with positive true compressed loss and actual compressed score greater than $6+\xi/2$.

*Proof.* Since $e=\|\rho-Y\|_1\le2$, $\Delta<4/(6+\xi)<2/3$. Apply Theorem 269.1 with $D_*=2/3$ and $a_*<\sqrt{6+\xi}-\sqrt{6+\xi/2}$. Exact reverse benchmark transport and contraction give $\|\rho_T-Y_T\|_1\ge e-q_{\rm dec}>\sqrt{6+\xi/2}\sqrt\Delta$. A zero compressed loss would force $\rho_T=Y_T$ by supported equality, a contradiction. Finally $0<\Delta_T\le\Delta$ proves the score assertion. This is a conditional transfer and does not construct a strict-score seed. $\square$

## 270. Input attribution and exact scope of this advance

The input complex-disk [proof](../next-petz-fixed-core-product-chart-20261204/disk/proof.txt) supplies the whole-interval coherent obstruction and disk curvature; its [independent audit](../next-petz-fixed-core-product-chart-20261204/disk/independent/audit.txt) approves that analytic result at its exact source pin. The later [decoder transfer](../next-petz-fixed-core-product-chart-20261204/disk/decoder-transfer.txt) supplies the complete disk compression, while its [Pro audit](../next-petz-fixed-core-product-chart-20261204/disk/oracle-decoder-audit.txt) explicitly qualifies its inability to retrieve the original contracts. The three-coordinate [proof](../next-petz-fixed-core-product-chart-20261204/ball/proof.txt) and [independent audit](../next-petz-fixed-core-product-chart-20261204/ball/independent/audit.txt) verify the genuinely added population direction, moving-trace curvature and inherited decoder with authenticated source bytes. Sections 265–266 display the needed analytic input rather than assuming rotational invariance of the old disk.

The product-chart [proof](../next-petz-fixed-core-product-chart-20261204/product-chart.txt) adds the weight-uniform scalar quotient and the actual scalar-weighted perspective. Its [first Pro audit](../next-petz-fixed-core-product-chart-20261204/oracle-product-audit.txt) accepts those analytic arguments subject to the explicit three-direction and entropy inputs, and asks for a dimension-$2n$ signed partition and completed-decoder transfer. Sections 268–269 supply those arguments explicitly. The inherited entropy budget used here is the linear weighted statement in (235.2), obtained from its $\beta_j/M_j$ squared budget; no stronger unweighted squared claim is imported from the first audit's hypothetical normalization.

The subsequent [product-decoder Pro audit](../next-petz-fixed-core-product-chart-20261204/oracle-product-decoder-audit.txt) accepts the explicit partition and completed transfer, with two stated qualifications. The conditional ordinary recovery constant is inherited for all actual conditional states from (201.7) and its cited retained-qubit estimate, rather than inferred from the product anchor. Corollary 269.2 proves positive compressed loss from a strictly positive compressed residual and supported Petz equality. These source-level checks close the audit dependencies; they do not claim an additional Pro review of this editorial expansion.

This is repository-derived ordinary analytic mathematics, using standard Sylvester identities, positive matrix square roots, conditional entropy decomposition and finite-dimensional packing. The supplied proof authors and independent/Pro reviewers retain their respective attribution. The publishing agent uses the source repository's writing and scoped-intake skills to expand the equations and check inherited contracts; no new review panel, external-priority claim, Lean verification, frozen coverage or official formal acceptance is asserted. The exact supplied files and verifiers are preserved as source companions; the durable local delivery receipt records their hashes and actual checks.

The theorem is genuinely at fixed $n$. Its reference matrices are precisely (264.1)–(264.2), with common product anchor, classical physical $K$ blocks and the specified equal-population retained pair. Uniformity in individual $w_i$, spectra and external label count does not imply uniformity as $n\to\infty$, arbitrary retained $P,Q$, reference coherence across $K$ blocks, or arbitrary chart-free noncommuting references. The chart-free drift and the separate matched-decoder obstruction are outside this increment. Existence of a strict score above six and unrestricted $C(2)=6$ remain outstanding; the conditional corollary does not settle either.

## 追加锚（本行以下为增补区）
