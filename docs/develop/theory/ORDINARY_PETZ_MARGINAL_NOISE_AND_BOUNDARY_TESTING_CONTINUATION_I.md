# Ordinary Petz recovery under marginal-preserving noise and boundary testing, continued

Sections 38–39 continue the ordinary Petz analysis after §37. They use the real spectral Kirkwood–Dirac weights of the physical product source to express the ordinary Petz overlap and to quantify the negative contribution required for a trace score above six. [Previous volume, §37](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md#37-ordinary-petz-fidelity-for-blocks-with-distinct-environment-labels)

## 38. Spectral weights of the product source

**Theorem 38.1 (Real spectral reduction of the ordinary Petz overlap).** Let $R,E$ be finite-dimensional, let $Q,\kappa$ be faithful densities on $R,E$, and let $P$ be a density on $R$. Set $\tau=P\otimes\kappa$ and $\Sigma=Q\otimes\kappa$. Let $\sigma$ be a density with $\operatorname{Tr}_E\sigma=Q$ and $\operatorname{Tr}_R\sigma=\kappa$. Assume finite loss $\Delta=D(\tau\|\sigma)-D(P\|Q)$, with natural logarithms. Put $A=\sqrt\Sigma$, $B=\sqrt\sigma$ and $K=(Q^{-1/2}P Q^{-1/2})\otimes I_E$, so the ordinary Petz output on $P$ is $\rho_P=BKB$.

Write $\Pi_\lambda$ and $E_a$ for the full spectral projections of $\sigma$ and $\Sigma$ at $\lambda$ and $a$, respectively. Set $w(\lambda,a)=\operatorname{Re}\operatorname{Tr}(\tau\Pi_\lambda E_a)$ and $y(\lambda,a)=\sqrt{\lambda/a}$ for $\lambda>0$. The two marginals of $w$ are the Born probabilities of the two spectral measurements in $\tau$. The weights at $\lambda=0$ vanish, and on the positive spectrum

$$
\sum w=1,\qquad
\sum w\log y=-\Delta/2,\qquad
\sum wy^2=1,\qquad
\gamma:=\sum wy=\operatorname{Re}\operatorname{Tr}KAB.
$$

The root fidelity $F(\tau,\rho_P)=\|\sqrt\tau\sqrt{\rho_P}\|_1$ is at least $\max(0,\gamma)$. If all $w\ge0$, then

$$
F(\tau,\rho_P)\ge e^{-\Delta/2},\qquad
\|\tau-\rho_P\|_1^2\le4(1-e^{-\Delta}),\qquad
\tfrac12\|\tau^{\otimes n}-\rho_P^{\otimes n}\|_1\le\sqrt{1-e^{-n\Delta}}
\quad(n\ge1).
$$

Either $[P,Q]=0$ or the within-environment spectral-compression hypothesis of §37 suffices for nonnegative $w$.

**Proof.** Summing over one spectral resolution gives the Born marginal for the other. Finite loss gives $\tau\Pi_0=0$. The product relative entropy identity $D(\tau\|\Sigma)=D(P\|Q)$ gives $\Delta=\operatorname{Tr}\tau(\log\Sigma-\log\sigma)$, with the $\sigma$ logarithm taken on its support. Taking the two logarithmic moments gives the second identity. Cyclicity and the retained marginal give

$$
\sum wy^2=\operatorname{Re}\operatorname{Tr}(\tau\sigma\Sigma^{-1})
=\operatorname{Re}\operatorname{Tr}\big((Q^{-1}P\otimes I_E)\sigma\big)=1.
$$

For a $\Sigma$ eigenvector $t$ and a $\sigma$ eigenvector $s$, the complex trace summand is $\langle s|t\rangle\langle t|\tau|s\rangle$. This is the left Kirkwood–Dirac coefficient with the $\Sigma$ basis first and the $\sigma$ basis second. Summing over their eigenspaces and taking the real part gives $w$.

The row-first Hilbert–Schmidt vectorizations of $A\sqrt K$ and $B\sqrt K$ are unit purifications of $AKA=\tau$ and $BKB=\rho_P$. Their norms follow from the traces of those states, with $\operatorname{Tr}K\sigma=1$ by the retained marginal. Their overlap is $\operatorname{Tr}KAB=\operatorname{Tr}(\tau B\Sigma^{-1/2})$, since $K=A^{-1}\tau A^{-1}$. Its real part gives the $y$ moment and its modulus is a lower bound on root fidelity.

If $[P,Q]=0$, then $\tau$ commutes with $E_a$ and $E_a\tau$ is positive, so its trace against $\Pi_\lambda$ is nonnegative. Under the compression hypothesis, $E_a$ is diagonal in the product basis used there and $\tau$ preserves each environment label. The trace uses only the nonnegative diagonal terms of $\tau$ and $\Pi_\lambda$ in that basis. For nonnegative $w$, Jensen's inequality gives $\gamma\ge\exp(\sum w\log y)=e^{-\Delta/2}$. The same unit purifications on $n$ copies have overlap of modulus at least $\gamma^n$. Their pure-state trace distance bounds the row-state distance by contractivity under partial trace, which gives the displayed estimates.

**Corollary 38.2 (Strict necessary weighted deficit).** In Theorem 38.1 set $c=e^{-\Delta/2}$, $g(z)=z-1-\log z$ and $N_c=\sum_{w<0}|w|g(y/c)$. Then $F(\tau,\rho_P)\ge\max(0,c(1-N_c))$. For $\eta\ge0$, if $\Delta>0$ and the actual normalized trace score $\|\tau-\rho_P\|_1^2/\Delta$ is strictly above $6+\eta$, then

$$
N_c>1-e^{\Delta/2}\sqrt{1-(6+\eta)\Delta/4}
\ \ge\ 1-e^{-(2+\eta)\Delta/8}.
$$

**Proof.** The signed average of $g(y/c)$ is $\gamma/c-1$, since $\sum w\log(y/c)=0$. The nonnegative terms of that average give $\gamma/c-1\ge-N_c$. Put $u=(6+\eta)\Delta/4$. The full trace distance is at most two, so strict excess gives $0<u<1$. The fidelity–trace distance inequality gives $F^2\le1-\|\tau-\rho_P\|_1^2/4<1-u$. Therefore $c(1-N_c)\le F<\sqrt{1-u}$. Use $\log(1-u)\le-u$ for the final bound.

## 39. Divergence of the weighted deficit for faithful references

**Theorem 39.1 (A fixed-dimensional obstruction to a uniform bound by the loss).** In dimensions $\dim R=2$, $\dim E=3$, there are references $\sigma$ and $\Sigma$ with identical retained and environment marginals for which $\sigma,\Sigma\to I/6$, all environment-diagonal blocks of $\sigma$ equal those of $\Sigma$, and $\|\Sigma^{-1/2}(\sigma-\Sigma)\Sigma^{-1/2}\|=O(h^4)$ as $h\downarrow0$. The product source has the same environment marginal as the reference. The family can use either a rank-one or a full-rank retained source. Its loss and weighted deficit satisfy

$$
\Delta\sim18h^8,\qquad N_c\sim h^7/8,\qquad
\frac{N_c}{\Delta}\sim\frac1{144h}.
$$

Thus no uniform finite constant bounds $N_c$ by a multiple of $\Delta$ on this class. The actual normalized ordinary Petz score of the same family tends to $\|L\|_1^2/18\approx1.73460302874$, with $L$ specified below.

**Proof.** Put $\epsilon=h^3$ and take

$$
Q=\operatorname{diag}\!\left(\frac{1-\epsilon}{2},\frac{1+\epsilon}{2}\right),
\qquad
\kappa=\operatorname{diag}\!\left(\frac13-\frac{2\epsilon}{9},\frac13-\frac{2\epsilon}{9},\frac13+\frac{4\epsilon}{9}\right).
$$

Use $P_- = |-\rangle\langle-|$ with $|-\rangle=(|0\rangle-|1\rangle)/\sqrt2$, and take $P=(1-r)P_-+r I_R/2$ with $r=0$ or $r=h$. In product coordinates let $J$ be the symmetric adjacency matrix of the path

$$
v_0=(0,0)\ \longleftrightarrow\ v_1=(1,1)\ \longleftrightarrow\
v_2=(0,2)\ \longleftrightarrow\ v_3=(1,0),
$$

extended by zero on unused coordinates. Take $\sigma=\Sigma+\epsilon hJ$. Each edge changes both labels, so both partial traces of $J$ vanish and the environment-diagonal blocks of $\sigma$ are $\kappa_{ee}Q$. Both references tend to $CI$ for $C=1/6$, which gives their uniform faithfulness and the relative norm estimate. The choice $r=h$ makes $\tau$ and its Petz output faithful for every sufficiently small positive $h$.

On the path, the scaled matrix $(\sigma-CI)/\epsilon$ has diagonal $(-5/18,1/18,1/18,1/18)+O(\epsilon)$ and adjacent entries $h$. The unused coordinates have leading diagonal shifts $-5/18$ and $7/18$. Continuity of Hermitian eigenvalues gives three path eigenvalues $\mu=1/18+O(h)$ and one separated low path eigenvalue. For a real unit eigenvector $u$ of any of the three, the first row gives

$$
u_0=\frac{h\,u_1}{1/3+O(h)}.
$$

Substitution in the last three rows gives a diagonal correction $O(h^2)$ to their path restriction. After subtracting $1/18$ and dividing by $h$, the last-three equation approaches the three-vertex adjacency eigenproblem, since $\epsilon/h\to0$. The three truncated eigenvectors are asymptotically orthonormal because $u_0=O(h)$. Thus they approach, up to sign, the three distinct unit modes $(1/2,1/\sqrt2,1/2)$, $(1/\sqrt2,0,-1/\sqrt2)$ and $(1/2,-1/\sqrt2,1/2)$, with scaled eigenvalue shifts $\sqrt2,0,-\sqrt2$. For small $h$ the associated eigenvalues $\lambda=C+\epsilon\mu$ of $\sigma$ are simple and separated from the two unused coordinate values.

The low reference eigenvalue $a=\Sigma_{v_0v_0}$ also occurs at the unused coordinate $(0,1)$. The path eigenvectors vanish there. On the path the only off-diagonal source entries join $v_0$ and $v_3$, and therefore the low-reference weight of each resonant mode is

$$
w(\lambda,a)=\tfrac{\kappa_{00}}2\big(u_0^2-(1-r)u_0u_3\big).
$$

Since $u_0/h-3u_1\to0$, the upper and lower resonant modes each give $-h/8+o(h)$ and the middle mode gives $h/4+o(h)$.

To compute the loss expand $\log$ at $CI$. In $\operatorname{Tr}\tau(\log\Sigma-\log\sigma)$ the linear difference and the two mixed quadratic terms have zero trace, since each contains one $J$ and changes environment label. The remaining quadratic term is $\epsilon^2h^2\operatorname{Tr}(\tau J^2)/(2C^2)$. The path diagonal of $J^2$ is $(1,2,2,1)$ and the off-diagonal distance-two pairs have distinct environment labels, so $\operatorname{Tr}(\tau J^2)\to1$. The remainder is $O(\epsilon^3)=o(\epsilon^2h^2)$. This proves $\Delta\sim18h^8$ and positivity for small $h$.

At a resonant mode paired with the low reference eigenvalue, the first-order diagonal shifts differ by $1/3=2C$. Thus $y/c=1+\epsilon+o(\epsilon)$, using $c=1+O(h^8)$. Taylor expansion gives $g(y/c)\sim\epsilon^2/2$. Pairing the resonant modes with resonant reference values instead gives $g(y/c)=O(\epsilon^2 h^2)$, since their shifts differ by $O(h)$. The separated low path eigenvector can be chosen with $u_0\to1$ and $(u_1,u_2,u_3)=(O(h),O(h^2),O(h^3))$. Indeed the last-three rows solve for these entries by applying the inverse of the separated last-three matrix minus its eigenvalue to the forcing vector $(-hu_0,0,0)$. Expanding that inverse about its diagonal takes at least one, two and three factors of $h$, respectively, including the forcing factor. Its low-reference weight is positive. Its other weights have magnitude $O(h^2)$ because the only possible mixed product with $u_0$ uses $u_3$. Their deficits are $O(\epsilon^2)$. Each unused coordinate mode gives only a nonnegative weight and has $y=1$. The two negative low-reference weights of the upper and lower resonant modes therefore give the total leading term $2(h/8)(\epsilon^2/2)=h^7/8$.

For the physical score, the matrix square-root series at $CI$ gives

$$
B-A=\frac{\epsilon h}{2\sqrt C}J+O(\epsilon^2h).
$$

In fact the difference of the $n$th powers of $\sigma-CI$ and $\Sigma-CI$ telescopes into $n$ products containing one $\epsilon hJ$ and $n-1$ factors of norm $O(\epsilon)$. This bounds the sum from $n=2$ onward by $O(\epsilon^2h)$. Using $A\to\sqrt C I$ and $K\to2P_-\otimes I_E$ in the expansion of $BKB-AKA$ yields

$$
\frac{\rho_P-\tau}{h^4}\longrightarrow L=J(P_-\otimes I_E)+(P_-\otimes I_E)J.
$$

In retained-major order the entries give

$$
2L=\begin{pmatrix}
0&-1&-1&0&2&0\\
-1&0&-1&0&0&0\\
-1&-1&0&2&2&0\\
0&0&2&0&-1&-1\\
2&0&2&-1&0&-1\\
0&0&0&-1&-1&0
\end{pmatrix},\qquad
\det(sI-L)=\frac{s(2s-3)(2s+1)(4s^3+4s^2-11s+2)}{16}.
$$

The trace norm is the sum of the absolute values of these roots. By norm continuity and the loss asymptotic, the actual score tends to its square divided by $18$. The divergent quantity is the ratio of the weighted negative part to the loss.

## Sources and scope for §§38–39

The ordinary proof uses *petz-product-source-quasiprobability-bound-proof.txt* (SHA-256 `3ee110e52a456733e3b86a8bbe3816f50f3483e0b2b14124497ee63982659df8`) and *petz-quasiprobability-degenerate-spectrum-obstruction-proof.txt* (SHA-256 `f77da6dd37799aebd02b7fc986a55f8199a1f2d17df83f07c867271f00d8aae5`). Independent terminal review `6b0d535d8c5f31a5205b6c86`, attempt 1, verified the signed criterion, specified the left-coefficient basis order and independently obtained the exact leading obstruction and score. The full-rank variant follows from the displayed $r=h$ choice. The companion *petz-product-source-fidelity-replay.py* checks the physical loss, negativity and score on the rank-one family at rational parameter values.

The left-coefficient convention follows §5.1 of Spriet, Langrenez, Brummelhuis and De Bièvre and agrees with the main repository's `qLeft`. The moment identities, deficit criterion and divergent family here use the product-source partial-trace setting. A global score bound of six for arbitrary product sources remains open in this analysis. [Kirkwood–Dirac conventions](https://arxiv.org/abs/2511.01996v2) · [qLeft](https://github.com/the-omega-institute/trureturing/blob/3f9b27de207cc7cdeab1a61e70384a82ccdc65b5/D5/S3/Quantum/Information/KirkwoodDiracSLDRefutation.lean#L45)

## 追加锚（本行以下为增补区）

## 40. A spectrum-independent ordinary Petz bound for two retained blocks

Section 39 shows that the signed spectral deficit can be large relative to the loss even for faithful references. The estimate below controls the actual recovery error through the blocks of the positive square root. [Preceding publication, PR #112](https://github.com/the-omega-institute/trureturing-source-theories/pull/112)

**Theorem 40.1 (Finite-loss bound and tensorized ordinary recovery).** Let $R=R_0\oplus R_1$ and $E$ be finite-dimensional, with both retained subspaces nonzero. Let $Q=Q_0\oplus Q_1$ and $\kappa$ be faithful densities on $R$ and $E$, respectively. Let $P$ be a density on $R$ whose diagonal retained blocks are $P_{ii}=k_iQ_i$ for scalars $k_i\ge0$. This includes every retained density for two one-dimensional blocks, and allows a one-plus-two decomposition at retained rank three. Choose an eigenbasis of $\kappa$. Let $H$ be Hermitian with entries only between different retained subspaces and different environment labels. Set

$$
\tau=P\otimes\kappa,\qquad
\Sigma=Q\otimes\kappa,\qquad
\sigma=\Sigma+H,\qquad
\eta=\|\Sigma^{-1/2}H\Sigma^{-1/2}\|_{\mathrm{op}}<1.
$$

Use natural logarithms and set $\Delta=D(\tau\|\sigma)-D(P\|Q)$. The ordinary Petz map for the partial trace $\operatorname{Tr}_E$ and reference $\sigma$ is

$$
\mathcal R_\sigma(X)=\sqrt{\sigma}
  \bigl((Q^{-1/2}XQ^{-1/2})\otimes I_E\bigr)\sqrt{\sigma}.
$$

It is completely positive and trace preserving, and $\mathcal R_\sigma(Q)=\sigma$. With $\rho_P=\mathcal R_\sigma(P)$,

$$
\|\tau-\rho_P\|_1^2\le \frac{4(1+\eta)}{1-\eta}\,\Delta.
$$

The coefficient is independent of the dimensions and of lower spectral bounds on $Q$ and $\kappa$. At $\Delta=0$ the recovery is exact. For $\Delta>0$ and $\eta\le1/5$ the normalized score $\|\tau-\rho_P\|_1^2/\Delta$ is at most six. The root fidelity satisfies

$$
F(\tau,\rho_P)=\|\sqrt{\tau}\sqrt{\rho_P}\|_1\ge\max(0,\gamma),
\qquad
\gamma=(1+\eta)\exp\!\left(-\frac{\Delta}{2(1-\eta)}\right)-\eta .
$$

For every integer $N\ge1$, the ordinary Petz map for the tensor partial trace and reference $\sigma^{\otimes N}$ is $\mathcal R_\sigma^{\otimes N}$. It recovers $Q^{\otimes N}$ to $\sigma^{\otimes N}$, and on the source it satisfies

$$
\frac12\|\tau^{\otimes N}-\mathcal R_\sigma^{\otimes N}(P^{\otimes N})\|_1
\le\sqrt{1-\max(0,\gamma)^{2N}}.
$$

**Proof.** The two changes of label force both partial traces of $H$ to vanish. Thus $\sigma$ has marginals $Q,\kappa$ and trace one, and $\sigma\ge(1-\eta)\Sigma>0$. Put $A=\sqrt{\Sigma}$, $B=\sqrt{\sigma}$ and $K=(Q^{-1/2}PQ^{-1/2})\otimes I_E$. In the environment basis the map has Kraus operators $L_e=B(Q^{-1/2}\otimes|e\rangle)$, with $\sum_e L_e^{\ast}L_e=Q^{-1/2}(\operatorname{Tr}_E\sigma)Q^{-1/2}=I_R$. The formula gives $\mathcal R_\sigma(Q)=\sigma$, $\rho_P=BKB$, and $AKA=\tau$.

Write the positive roots and the reference in retained block order as

$$
A=\operatorname{diag}(A_0,A_1),\qquad
\sigma=\begin{pmatrix}A_0^2&A_0 V A_1\\ A_1 V^* A_0&A_1^2\end{pmatrix},
\qquad
B=\begin{pmatrix}B_0&S\\ S^*&B_1\end{pmatrix}.
$$

Here $A_i=\sqrt{Q_i}\otimes\sqrt{\kappa}$, and the square of the relative perturbation has diagonal blocks $VV^{\ast}$ and $V^{\ast}V$, so $\|V\|_{\mathrm{op}}=\eta$. Put $c=\sqrt{1-\eta^2}$ and $\delta=1-c$. The block matrix with diagonal blocks $\eta^2 I_0,I_1$ and off-diagonal blocks $V,V^{\ast}$ is positive by its Schur complement $\eta^2 I_0-VV^{\ast}\ge0$. Here $I_i$ acts on $R_i\otimes E$. Congruence by $A$ gives $\sigma\ge c^2\operatorname{diag}(A_0^2,0)$. Square-root monotonicity and compression give $B_0\ge cA_0$. Exchanging the blocks gives $B_1\ge cA_1$. From $B^2=\sigma$,

$$
B_0^2+SS^*=A_0^2,\qquad B_1^2+S^*S=A_1^2.
$$

The compressions $B_i$ are positive, so monotonicity applied to these squares gives $B_i\le A_i$. Define $E_i=A_i-B_i$, $s=\|S\|_2^2$, $e_i=\|E_i\|_2^2$ and $d_i=e_i+s$, using the Hilbert–Schmidt norm $\|\cdot\|_2$. Taking traces of the squared identities yields $d_i=2\operatorname{Tr}(A_iE_i)$. Since $0\le E_i\le\delta A_i$, the trace of $E_i^{1/2}(\delta A_i-E_i)E_i^{1/2}$ is nonnegative and $e_i\le(\delta/2)d_i$.

For $T=(B-A)^2$ we have $\operatorname{Tr}T_{ii}=d_i$ and $T_{01}=-E_0S-SE_1$. Schatten Hölder gives $\|T_{01}\|_1\le\sqrt{s}(\sqrt{e_0}+\sqrt{e_1})$. If either $d_i$ vanishes, then $S=0$ and the mixed block vanishes. Otherwise put $e_i/d_i=\sin^2\theta_i$, where $0\le\theta_i\le\arcsin\sqrt{\delta/2}$. After division by $\sqrt{d_0d_1}$ the Hölder bound equals $\sin(\theta_0+\theta_1)$. The angles sum to at most $2\arcsin\sqrt{\delta/2}\le\pi/2$, so

$$
\|T_{01}\|_1\le\eta\sqrt{d_0d_1},\qquad
\eta=\sqrt{\delta(2-\delta)}.
$$

The diagonal blocks of $K$ are $k_iI_i$. Positivity of its quadratic form on any pair of unit vectors in opposite blocks gives $\|K_{01}\|_{\mathrm{op}}\le\sqrt{k_0k_1}$, including when either scalar is zero. With $D_T=k_0d_0+k_1d_1$, rectangular trace duality yields

$$
\begin{aligned}
|\operatorname{Tr}(KT)-D_T|
 &=2|\operatorname{Re}\operatorname{Tr}(K_{01}^*T_{01})|\\
 &\le 2\|K_{01}\|_{\mathrm{op}}\|T_{01}\|_1
 \le 2\eta\sqrt{k_0d_0\,k_1d_1}
 \le \eta D_T .
\end{aligned}
$$

To compare this square-root defect with the loss, the product logarithm on the support of $P$, with $0\log 0=0$, gives $D(\tau\|\Sigma)=D(P\|Q)$ and hence $\Delta=\operatorname{Tr}\tau(\log\Sigma-\log\sigma)$. For $t\ge0$ use the resolvents $G_0(t)=(\Sigma+tI)^{-1}$ and $G_1(t)=(\sigma+tI)^{-1}$. The resolvent identity gives

$$
G_1-G_0=-G_0HG_0+C(t),\qquad C(t)=G_0HG_1HG_0.
$$

The logarithm difference is the integral of $G_1-G_0$ over $[0,\infty)$. The linear term has trace zero against $\tau$, since it changes the environment label whereas $\tau$ is block diagonal in that label. Set

$$
X=G_0^{1/2}HG_0^{1/2},\qquad U=G_0^{1/2}HG_0,\qquad Z=(I-X^2)^{-1}.
$$

The operator $G_0^{1/2}\Sigma^{1/2}$ is a contraction and $\|X\|_{\mathrm{op}}\le\eta$. The factorization of $G_1$ and $(I+X)^{-1}=Z-XZ$ give $C=C_{\mathrm{even}}+C_{\mathrm{odd}}$ with $C_{\mathrm{even}}=U^{\ast}ZU$ and $C_{\mathrm{odd}}=-U^{\ast}XZU$. Since $X$ commutes with $Z$, congruence gives $-\eta C_{\mathrm{even}}\le C_{\mathrm{odd}}\le\eta C_{\mathrm{even}}$. The even term preserves each retained block, and the odd term exchanges them. In the product basis using a common eigenbasis of $P_{ii}$ and $Q_i$ in each block, the within-block compressions of $\tau$ are diagonal. Thus $\operatorname{Tr}(\tau C_{\mathrm{even}})=\sum_v\tau_{vv} C_{vv}$. Tracing the order comparison against positive $\tau$ and integrating gives

$$
\Delta\ge(1-\eta)\Delta_{\mathrm{diag}},\qquad
\Delta_{\mathrm{diag}}
 =\sum_v \tau_{vv}\int_0^\infty C_{vv}(t)\,dt.
$$

The resolvents are bounded at zero by faithfulness. At infinity $C(t)=O(t^{-3})$ and the linear term is $O(t^{-2})$.

At a product basis vector $v$, put $a_v=\Sigma_{vv}=\sigma_{vv}$. Take the spectral law of $\sigma$ at $v$ and rescale its eigenvalues by $a_v$ to obtain the positive variable $y=\lambda/a_v$, of mean one. Its square-root expectation is $B_{vv}/\sqrt{a_v}$. Expanding $T$ gives $T_{vv}/a_v=2(1-B_{vv}/\sqrt{a_v})$. The diagonal of the linear resolvent term vanishes, so $\int_0^\infty C_{vv}(t)\,dt=\log a_v-(\log\sigma)_{vv}$. Mix these laws with probability weights $\tau_{vv}$, and use $K_{vv}=\tau_{vv}/a_v$. For this mixture,

$$
D_T=2(1-\mathbb E\sqrt y),\qquad \Delta_{\mathrm{diag}}=\mathbb E[-\log y].
$$

The inequality $-\log y\ge2(1-\sqrt y)$ gives $D_T\le\Delta_{\mathrm{diag}}$. Jensen's inequality gives $\mathbb E\sqrt y\ge\exp(\mathbb E[\log y]/2)$. With $h=\operatorname{Tr}(KT)$ the two bounds give

$$
h\le \frac{1+\eta}{1-\eta}\Delta,\qquad
h\le2(1+\eta)\left(1-\exp\!\left(-\frac{\Delta}{2(1-\eta)}\right)\right).
$$

Let $M_0=A\sqrt K$ and $M_1=B\sqrt K$. Their reduced states $M_jM_j^{\ast}$ are $\tau,\rho_P$ and have unit trace. Therefore $\|M_1-M_0\|_2^2=h$, and the Gram difference factors as $(M_1-M_0)M_1^{\ast}+M_0(M_1-M_0)^{\ast}$. Schatten Hölder gives $\|\rho_P-\tau\|_1\le2\sqrt h$. This proves the linear bound, exact recovery at zero loss, and the cutoff since $4(1+\eta)/(1-\eta)\le6$ for $\eta\le1/5$.

The row-first vectorizations of $M_0,M_1$ are unit purifications with real overlap $1-h/2\ge\gamma$. The modulus of the overlap bounds root fidelity from below by Uhlmann's theorem, giving the stated nonlinear bound. The formula for the Petz map factors on tensor powers after grouping the retained and environment factors. Thus the map sends $P^{\otimes N}$ to $\rho_P^{\otimes N}$ and $Q^{\otimes N}$ to $\sigma^{\otimes N}$. The tensor purifications have overlap of modulus at least $\max(0,\gamma)^N$. The half trace distance of two unit pure states is the square root of one minus the squared overlap, and partial trace contracts it. This proves the $N$-copy inequality. The amplitude argument uses positive square roots of $K$ and covers singular $P$.

## 41. A physical witness for the limiting coefficient four

**Proposition 41.1 (Exact trace distance and sharp small-perturbation coefficient).** For $0<\epsilon<1$ take $R,E$ of dimension two and set

$$
P=|0\rangle\langle0|,\qquad
Q=\frac{\operatorname{diag}(\epsilon^4,1)}{1+\epsilon^4},\qquad
\kappa=\frac{\operatorname{diag}(1,\epsilon^2)}{1+\epsilon^2}.
$$

Write $a=\Sigma_{(0,0),(0,0)}$, $b=\Sigma_{(1,1),(1,1)}$ and choose the two entries of $H$ linking $(0,0)$ and $(1,1)$ to equal $a$, with all other entries zero. The relative norm is $\eta=\epsilon$. The squared full trace distance is

$$
\|\tau-\rho_P\|_1^2
 =\frac{4\epsilon^2}{(1+\epsilon^2)^2
   (1+\epsilon^2+2\epsilon\sqrt{1-\epsilon^2})}.
$$

The loss is positive and $\|\tau-\rho_P\|_1^2/\Delta\to4$ as $\epsilon\downarrow0$.

**Proof.** Both marginals are exact because the active pair differs in both labels. Since $r=a/b=\epsilon^2$, the relative norm is $a/\sqrt{ab}=\epsilon$. The faithful active block is $M=\begin{pmatrix}a&a\\a&b\end{pmatrix}$. Write $x_0=(1+\epsilon^2)^{-1}$ and let $e_0=(1,0)^{\mathsf T}$ in the active pair. On the pair the source and recovered states have mass $x_0$ and are proportional to the pure projectors onto $e_0$ and $u=\sqrt M\,e_0/\sqrt a$, respectively. The remaining source component is unchanged. The squared distance is $4x_0^2|(\sqrt M)_{10}|^2/a$. By Cayley–Hamilton,

$$
\sqrt M=\frac{M+\sqrt{\det M}\,I}{\sqrt{a+b+2\sqrt{\det M}}},
$$

which gives the displayed expression.

The loss is exactly $x_0[\log a-(\log M)_{00}]$. On the active first diagonal entry the resolvent term $C_{00}(t)$ of the proof above equals

$$
\frac{f(t)}{1-a^2/((a+t)(b+t))},\qquad
f(t)=\frac{a^2}{(a+t)^2(b+t)}.
$$

The denominator lies between $1-\epsilon^2$ and one. Substituting $t=au$ and integrating by partial fractions gives

$$
\int_0^\infty f(t)\,dt
 =r\int_0^\infty\frac{du}{(1+u)^2(1+ru)}
 =r\,m(r),\qquad m(r)=\frac{1}{1-r}-\frac{r\log(1/r)}{(1-r)^2}.
$$

Consequently $0<x_0\epsilon^2m(\epsilon^2)\le\Delta\le x_0\epsilon^2m(\epsilon^2)/(1-\epsilon^2)$. Since $m(r)\to1$ at zero, $\Delta/\epsilon^2\to1$. The exact distance divided by $\epsilon^2$ tends to four.

## Sources and scope for §§40–41

The proof follows *petz-off-environment-uniform-block-bound-proof.txt* (SHA-256 `6fb09612bbed9d8dad4d541828134734c87d4c4fb681778d9549598091450e0e`). GPT Pro supplied the block-square-root argument and the simple attainment family through Oracle task `20ff2cbd-c32b-451f-a8d7-ccaaaeca0dd8`. The entropy step uses the product-source resolvent comparison in *petz-off-environment-relative-coherence-bound-proof.txt*. Independent terminal audit `6b0d599dc740e4b4ce351b1c`, attempt 1, approved the finite-loss coefficient, the nonlinear fidelity and tensor estimates, the exact witness, and the two-subspace extension with proportional diagonal source blocks. Its replay included a complex rank-three retained reference with a singular retained source.

## 追加锚（本行以下为增补区）

## 42. The Jensen defect in ordinary Petz recovery

All logarithms are natural. Write $F(X,Y)=\|\sqrt X\sqrt Y\|_1$ for root fidelity, also for unnormalized positive matrices. Sections 42–44 use the Gibbs fidelity estimate to compare the source with its ordinary Petz return and to bound their collective testing advantage.

**Theorem 42.1 (Commuting outputs and a two-eigenvalue Gibbs estimate).** Let $\Phi$ be a finite-dimensional CPTP map and let $\tau,\sigma$ be states with $\operatorname{supp}\tau\subseteq S=\operatorname{supp}\sigma$. Assume $P=\Phi(\tau)$ and $Q=\Phi(\sigma)$ commute. Work on the support of $Q$ at the output and write $\Psi$ for the adjoint of the restricted channel from $S$. Set $K=PQ^{-1}$, $M=\Psi(K)$ and $R=\sqrt\sigma M\sqrt\sigma$, the ordinary Petz return. Let $\Delta=D(\tau\Vert\sigma)-D(P\Vert Q)$.

If $\sigma|_S$ or $M$ has at most two distinct eigenvalues, then $\|\tau-R\|_1^2\le 6\Delta$. In particular this holds if $\operatorname{rank}\sigma\le2$, with arbitrary output rank. If $P$ is faithful on the support of $Q$, set $A=\log(\sigma|_S)$, $B=\log M$, $G=e^{A+B}$, $Z=\operatorname{Tr}G$ and $\omega=G/Z$. Then the identity and bound are

$$
\begin{aligned}
J&=\operatorname{Tr}\tau\,[\log M-\Psi(\log K)]\ge0,\\
\Delta&=D(\tau\Vert\omega)-\log Z+J,\\
F(\omega,R)&\ge\sqrt Z,\qquad
\|\tau-R\|_1^2\le6(\Delta-J).
\end{aligned}
$$

Proof. Every positive input on $S$ is dominated by a multiple of $\sigma$, so its image is supported on $\operatorname{supp}Q$. The restricted channel preserves trace and $\Psi$ is unital and completely positive. The usual Petz multiplier $Q^{-1/2}P Q^{-1/2}$ is $K$ by commutation and $\operatorname{Tr}R=\operatorname{Tr}QK=1$. For faithful $P$, the log is operator concave, giving $J\ge0$, with a direct resolvent proof in Proposition 42.2. Simultaneous diagonalization and adjointness give $D(P\Vert Q)=\operatorname{Tr}P\log K=\operatorname{Tr}\tau\Psi(\log K)$. Expanding $\log\omega=A+B-\log Z$ gives the stated entropy identity. More generally, for every density $\theta$ on $S$,

$$
D(\theta\Vert\sigma)-\operatorname{Tr}\theta\log M
=-\log Z+D(\theta\Vert\omega).
$$

Thus $-\log Z$ is the exact minimum of the compressed variational functional, attained at $\omega$. Its value at the actual source is $\Delta-J$, and its excess above the minimum is $D(\tau\Vert\omega)$.

For the Gibbs estimate, the prior two-eigenvalue trace comparison takes Hermitian $H$ and an orthogonal projection $\Pi$, sets $T=H+j\Pi$ for $j>0$, and gives $\operatorname{Tr}e^{(1-s)T}e^{sH}e^{sj\Pi}\ge\operatorname{Tr}e^T$ for $0\le s\le1$. Here is the comparison. In eigenbases of $T,H$ put $u_{ik}=t_i-h_k$ for eigenvalues $t_i,h_k$ and $w_{ik}=|\langle h_k|t_i\rangle|^2$ for the corresponding eigenvectors. The eigenvalue equations give $u_{ik}\langle h_k|t_i\rangle=j\langle h_k|\Pi|t_i\rangle$. Taking first and second moments and using $\Pi^2=\Pi$ shows that $w_{ik}u_{ik}(j-u_{ik})$ sums to zero at fixed $i$ and at fixed $k$. The trace difference is the sum of $e^{t_i}w_{ik}u_{ik}(j-u_{ik})g(e^{-u_{ik}})$, where the second divided difference of the exponential gives

$$
g(x)=s^2\int_{\substack{v,w\ge0\\v+w\le1}}e^{svj}x^{s(1-w)}\,dv\,dw.
$$

Indeed $e^{-su}(1+u(e^{sj}-1)/j)-1=u(j-u)g(e^{-u})$ by affine interpolation at $0,j$ with its integral remainder. The function $g$ is concave, so subtracting its secant on $[e^{-j},1]$ leaves a difference with the sign of $u(j-u)$ at $x=e^{-u}$. The constant term of the secant cancels in the sum at fixed $i$. Its linear term cancels at fixed $k$ since $e^{t_i}e^{-u_{ik}}=e^{h_k}$. Every remaining summand is nonnegative.

If $B=b_0 I+j\Pi$, take $H=A+b_0 I$ and $s=1/2$. Then $\operatorname{Tr}\sqrt G\,e^{A/2}e^{B/2}\ge Z$. The trace norm of the product is $F(G,R)$ since $e^{A/2}e^{B/2}$ times its adjoint is $R$. When $A$ has two eigenvalues, exchange $A,B$ in the trace comparison and take the complex conjugate, using cyclicity to recover the original order. A scalar summand gives equality. Hence $F(\omega,R)\ge\sqrt Z$ and $0<Z\le1$. With $a=D(\tau\Vert\omega)$ and $b=-\log Z$, Pinsker and Fuchs–van de Graaf give

$$
\|\tau-\omega\|_1\le\sqrt{2a},\qquad
\|\omega-R\|_1\le 2\sqrt{1-Z}\le2\sqrt b,\qquad
(\sqrt{2a}+2\sqrt b)^2\le6(a+b).
$$

If $P$ is singular, mix $\tau$ with $\sigma$ at weight $\epsilon>0$. Then $P_\epsilon=(1-\epsilon)P+\epsilon Q$ commutes with $Q$ and is faithful on the fixed support of $Q$. Also $M_\epsilon=(1-\epsilon)M+\epsilon I$, so the two-eigenvalue conditions persist. The two entropies are continuous on the fixed reference supports and the Petz return is affine in $\tau$. Apply the faithful bound with $J_\epsilon\ge0$ and let $\epsilon\downarrow0$.

**Proposition 42.2 (Resolvent equality criterion and the sharp zero-defect boundary).** Under the support and commutation hypotheses of Theorem 42.1 with faithful $P$ on $\operatorname{supp}Q$, let $W$ be a Stinespring isometry for $\Psi$, let $L=K\otimes I$ on its dilation space, and write $C=(I-WW^\dagger)LW$. Then $J=0$ exactly when $W\mathcal H$ is invariant under $L$, where $\mathcal H$ is the span of the ranges of $M^k\sqrt\tau$ for $0\le k<\dim S$.

If $\dim S\le2$ and $K$ is nonscalar, $J=0$ holds exactly when $\operatorname{ran}W$ is invariant under $L$. In that case $K$ has two likelihood values and grouping the output by them induces a rank-one binary projective measurement on $S$, preserving the physical entropy loss and ordinary Petz state. On the faithful-output class with $\dim S\le2$ and $J=0$, the optimal coefficient in $\|\tau-R\|_1^2\le L_{\star}\Delta$ is the binary projective coefficient

$$
L_{\star}=4\max_{1/2\le p\le1}\left(p+\frac{1}{c(p)}\right),\qquad
c(p)=\frac{\log(p/(1-p))}{2p-1}.
$$

Use $c(1/2)=2$ and $1/c(1)=0$. The value is approximately $5.0576914762$.

Proof. Identify $\operatorname{ran}W$ with $S$ and denote the complementary diagonal block of $L$ by $D_0$. For $t\ge0$, the Schur complement is $H_t=D_0+tI-C(M+tI)^{-1}C^\dagger$. The positive resolvent difference is

$$
W^\dagger(L+tI)^{-1}W-(M+tI)^{-1}
=(M+tI)^{-1}C^\dagger H_t^{-1}C(M+tI)^{-1}.
$$

For $m=\min\operatorname{spec}K$ and $h=\max\operatorname{spec}K$, $H_t\le(h+t)I$ and $H_t^{-1}$ is the complementary compression of $(L+tI)^{-1}$, so $(h+t)^{-1}I\le H_t^{-1}\le(m+t)^{-1}I$. Integrating the log resolvent formula and taking the expectation in $\tau$ yields, with $\|\cdot\|_{\mathrm{HS}}$ the Hilbert–Schmidt norm,

$$
\int_0^\infty\frac{\|C(M+tI)^{-1}\sqrt\tau\|_{\mathrm{HS}}^2}{h+t}\,dt
\le J\le
\int_0^\infty\frac{\|C(M+tI)^{-1}\sqrt\tau\|_{\mathrm{HS}}^2}{m+t}\,dt .
$$

For an empty complement the difference and both integrals are zero. By continuity $J=0$ is equivalent to the resolvent numerator vanishing for every $t>0$. Expansion at infinity and Cayley–Hamilton give the equivalent conditions $CM^k\sqrt\tau=0$ for $0\le k<\dim S$. These mean $C\mathcal H=0$, and $\mathcal H$ is $M$-invariant, proving the criterion.

For each spectral projection $E_\lambda$ of $K$, the mass $\operatorname{Tr}\tau\Psi(E_\lambda)=\operatorname{Tr}P E_\lambda$ is positive by faithfulness. At $J=0$, $W\mathcal H$ reduces $L$ and contains the support of $W\tau W^\dagger$. It must meet each likelihood eigenspace of $L$, so $\dim\mathcal H$ is at least the number of distinct likelihoods. Nonscalar $K$ in dimension at most two forces $\mathcal H=S$ and exactly two such values. Compression then sends the two spectral projections to orthogonal rank-one projections. Grouping preserves the entropy since each group has a constant likelihood ratio, and preserves $M$ since $M=\sum_\lambda\lambda\Psi(E_\lambda)$. The prior sharp binary projective theorem therefore supplies $L_{\star}$. Its faithful attaining sequence consists of binary projective channels with $J=0$, proving sharpness on the stated class. A scalar $K$ is $I$ by normalization. Then $P=Q$, $R=\sigma$, $J=0$, and Pinsker gives coefficient two.

A qubit trine realizes strictly positive defect with faithful inputs and outputs. With Pauli vector $\boldsymbol{\sigma}_{\rm P}$, take the POVM $E_j=(I+\mathbf n_j\cdot\boldsymbol{\sigma}_{\rm P})/3$, where $\mathbf n_j=(\cos(2\pi j/3),\sin(2\pi j/3),0)$ for $j=0,1,2$. The channel outputs diagonal probabilities $\operatorname{Tr}X E_j$. The reference Bloch vector $(0,0,1/3)$ gives $Q_j=1/3$, and the source vector $(1/2,1/4,0)$ gives the three likelihoods $3/2,\,3/4+\sqrt3/8,\,3/4-\sqrt3/8$. All are positive and distinct, forcing $J>0$. Stinespring dilation realizes the very same channel as a partial trace on isometric images of the physical states.

## 43. Finite-copy testing of the source and its ordinary return

**Corollary 43.1 (Collective Helstrom advantage).** In the faithful-output setting of Theorem 42.1 with its two-eigenvalue hypothesis, let $a=D(\tau\Vert\omega)$, $b=-\log Z$ and $u=\Delta-J=a+b$. For equal-prior discrimination of $\tau^{\otimes N}$ from $R^{\otimes N}$, the optimal success probability exceeds $1/2$ by at most

$$
\begin{gathered}
\frac12\sqrt{1-f^{2N}},\\
f=\max\!\left(0,e^{-(a+b)/2}-\sqrt{(1-e^{-a})(1-e^{-b})}\right)
\ \ge\ \max(0,2e^{-u/2}-1).
\end{gathered}
$$

For singular $P$ the bound with $f=\max(0,2e^{-\Delta/2}-1)$ holds by continuity. For a sequence of faithful-output experiments with $u_N\to0$ and $Nu_N\to\lambda<\infty$, the limsup of the advantage is at most $\sqrt{1-e^{-2\lambda}}/2$.

Proof. The entropy bound $F(\tau,\omega)\ge e^{-a/2}$ follows by Jensen in the two eigenbases. The weights $r_i|\langle r_i,s_j\rangle|^2$ for positive source eigenvalues $r_i$ have mean log ratio $\sum_{i,j}r_i|\langle r_i,s_j\rangle|^2\log(r_i/s_j)=a$, where $s_j$ are the eigenvalues of $\omega$. Thus $\operatorname{Tr}\sqrt\tau\sqrt\omega\ge e^{-a/2}$. Together with $F(\omega,R)\ge e^{-b/2}$, the triangle inequality for the Bures angle gives $F(\tau,R)\ge f$. The angle inequality follows by choosing purifications of the endpoints that maximize their overlaps with a fixed purification of $\omega$, then using the spherical angle triangle inequality. AM–GM on $e^{-a},e^{-b}$ gives the simpler lower bound for $f$. Product root fidelity multiplies, and the Holevo–Helstrom formula gives the advantage exactly as $\|\tau^{\otimes N}-R^{\otimes N}\|_1/4$. Fuchs–van de Graaf now gives the claimed bound on that norm. For fixed $N$, the singular case follows from the same affine mixture and continuity as in Theorem 42.1. At small $u$, $\log(2e^{-u/2}-1)=-u+O(u^2)$, which gives the limsup. The optimal profile for the full class remains open.

The terminal trine replay evaluates the actual collective advantage for $N=1,2,3$ at approximately $0.11136$, $0.13524$, $0.16335$, respectively. The corresponding bounds from the two Gibbs terms $a,b$ are $0.17494$, $0.23972$, $0.28467$.

## 44. Tridiagonal logarithmic recovery matrices

**Theorem 44.1 (Exterior-power Gibbs bound for a partial trace).** Let $\sigma$ be a faithful density on a finite retained–environment system and $\tau$ any density there. Assume $P=\operatorname{Tr}_E\tau$ is faithful and commutes with $Q=\operatorname{Tr}_E\sigma$. Put $L=(PQ^{-1})\otimes I_E$. Suppose there is an orthogonal common reducing decomposition for $A=\log\sigma$ and $B=\log L$ with an ordered eigenbasis of $A$ in each block in which $B$ is Hermitian tridiagonal. For the actual ordinary Petz state $R=e^{A/2}e^B e^{A/2}$ and $G=e^{A+B}$ one has $F(G,R)\ge\operatorname{Tr}G$ and

$$
\|\tau-R\|_1^2\le 6\,[D(\tau\Vert\sigma)-D(P\Vert Q)] .
$$

The source can have coherence between blocks. For singular $P$ with the same faithful $\sigma$ and commutation, the trace estimate extends along any sequence $\epsilon\downarrow0$ for which $\log[(1-\epsilon)L+\epsilon I]$ satisfies the same tridiagonal hypothesis. Each positive $\epsilon$ may have its own qualifying decomposition and ordered eigenbasis.

Proof. On a block, a diagonal unitary makes the nearest-neighbor entries of $B$ real and nonnegative by successive phase choices along each connected interval. It leaves $A$ diagonal. Write $X^{[k]}$ for the additive exterior action of $X$ on the $k$-th wedge. In the increasing wedge basis, $A^{[k]}$ is diagonal. Each off-diagonal entry of $B^{[k]}$ replaces a selected index by an adjacent unoccupied index, keeping its slot and giving a positive wedge sign. Thus $B^{[k]}$ and $(A+B)^{[k]}$ have nonnegative off-diagonal entries. Their exponentials are entrywise nonnegative, by shifting the generator by a scalar to make its entries nonnegative and using the power series.

Put $G_k=e^{A^{[k]}+B^{[k]}}$ and $R_k(t)=e^{(1+it)A^{[k]}/2}e^{B^{[k]}}e^{(1-it)A^{[k]}/2}$. In $\operatorname{Tr}G_k R_k(t)$, conjugate terms combine into cosines with nonnegative coefficients, so the trace is bounded above by its value at $t=0$. The three-matrix Golden–Thompson inequality, Eq. (39) of Sutter–Berta–Tomamichel, applied in the order $(A^{[k]}+B^{[k]}, A^{[k]},B^{[k]})$ bounds $\operatorname{Tr}G_k^2$ by the probability average of these rotated traces. Hence $\operatorname{Tr}G_k^2\le\operatorname{Tr}G_k R_k(0)$.

Exterior powers preserve products and $\bigwedge^k e^X=e^{X^{[k]}}$, by differentiating the exponential group. The trace comparison therefore orders the $k$-th elementary symmetric coefficients of $G^2$ and $G^{1/2}RG^{1/2}$, using similarity of $GR$ to the latter. Including the constant coefficient gives

$$
\det(I+tG^{1/2}RG^{1/2})\ge\det(I+tG^2)\qquad(t\ge0).
$$

Take logarithms and integrate against $t^{-3/2}dt/(2\pi)$. The scalar integral of $\log(1+tx)$ is $\sqrt x$ with this weight, by integration by parts followed by the substitution $v=\sqrt{tx}$. This proves $F(G,R)\ge\operatorname{Tr}G$ on the block and then on the direct sum by additivity.

The retained marginal gives $\operatorname{Tr}R=\operatorname{Tr}Q(PQ^{-1})=1$ and $\operatorname{Tr}\tau\log L=D(P\Vert Q)$. Thus for $\omega=G/Z$ and $Z=\operatorname{Tr}G$ we have $F(\omega,R)\ge\sqrt Z$ and exactly $\Delta=D(\tau\Vert\omega)-\log Z$. This is the zero-defect Gibbs budget of Theorem 42.1 because the partial-trace adjoint $X\mapsto X\otimes I_E$ preserves the logarithm. Its Pinsker and fidelity estimates give coefficient six and its finite-copy argument applies with $u=\Delta$. In the singular limit mix $\tau$ with $\sigma$ along the stated sequence. With both reference matrices fixed and faithful, the entropies are continuous, and the ordinary return converges by affinity. The limiting argument requires the tridiagonal condition on the regularized logarithms.

A physical three-dimensional block example uses the path matrix $C_0$ on three vertices with zero diagonal and edge entries $\log(2)/\sqrt2$. Write $C_0=U^\dagger\operatorname{diag}(\log2,0,-\log2)U$ with $U$ real orthogonal. Put the block $\sigma_b/3$, with $\sigma_b=U\operatorname{diag}(1/2,1/3,1/6)U^\dagger$, on each of the three coordinate sets $\{(i,i+j\bmod3):0\le i<3\}$, in retained order. Block off-diagonals vanish in both partial traces, giving $Q=\operatorname{diag}(\sigma_b)$ and environment marginal $I_E/3$. Choose $P$ proportional to $(2Q_0,Q_1,Q_2/2)$ and $\tau=P\otimes I_E/3$. In each reference eigenbasis the logarithmic multiplier is $C_0$ plus a scalar. A longer jump that crosses one occupied index introduces a negative wedge sign. On a positive triangle, the second exterior action has a negative cycle sign product, invariant under diagonal phase changes. This is the restriction on extending the phase argument beyond paths.

## Sources and scope for §§42–44

Sections 42–43 follow *petz-rank-two-reference-jensen-gibbs-proof.txt* (SHA-256 `48b631d39fba1ff73c1e11e3492769bb8bcd4b5957fd0aaa18932e4c2be810d2`), approved by the independent sshx review `petz-rank-two-reference-jensen-01a1da1d-20261130`, attempt 1, which also replayed the trine and its Helstrom norms. The Gibbs step uses the earlier *petz-two-coordinate-reference-gibbs-bound-proof.txt* and the two-eigenvalue comparison in *commuting-multiplier-gt-fidelity.proof.txt*, §1, SHA-256 `ade187c3938c5590f3095e9c7e169a53631fec12b086dc29d5500435fc1a2d15`. The binary coefficient and its faithful attaining sequence come from *petz-binary-projective-exact-constant.txt*, §§1–3, SHA-256 `03641f7f21a1e7f8f0cfcefb355e4ecbf7ddaa291d0aef55a9f4a7dbc8b30911`, including the independent radial bridge in the sshx review `petz-binary-radial-review-01a1da1d-20261122`, attempt 1. The binary proof uses the integrated recovery inequality of Junge, Renner, Sutter, Wilde and Winter, *Universal recovery maps and approximate sufficiency of quantum relative entropy*, arXiv:1509.07127v3, Theorem 2.1. [Integrated recovery inequality](https://arxiv.org/pdf/1509.07127v3)

The related prior research *petz-qubit-commuting-retained-pairs.txt* establishes the sharp binary coefficient for the overlap with qubit inputs and output reference rank at most two. *petz-commuting-output-finite-gap/proof.txt* gives a stronger profile for two output likelihood values at arbitrary input rank. *petz-approximate-compression-bures/proof.txt* uses the fidelity angle for a different entropy budget.

Section 44 follows *petz-jacobi-exterior-gibbs-bound-proof.txt*, independently approved in sshx review `6b0d5eeee1bb6de60f556043`, attempt 1 (reviewed SHA-256 `b2484703c64292f3525db0b1b16ad93cc2fc51c5792a1cefbed69816cf41e57f`). It incorporates the review's clarification on the singular limit and the precise three-matrix trace citation. The compound-matrix sign rule is the one in Binyamin Schwarz, *Totally positive differential systems*, Pacific J. Math. 32 (1970), 203–229, Theorem 1, Eq. (2.1), and Theorem 2. The rotated trace comparison is David Sutter, Mario Berta and Marco Tomamichel, *Multivariate trace inequalities*, arXiv:1604.03023v3, Eq. (39) after Corollary 3.3. The normalization and tensor steps use Fuchs and van de Graaf, *Cryptographic distinguishability measures for quantum-mechanical states*, arXiv:quant-ph/9712042v2, Theorem 1, Eq. (46), and Watrous, *The Theory of Quantum Information*, Theorems 3.4 and 5.38 for testing and Pinsker, with the latter converted to natural logarithms. [Schwarz](https://msp.org/pjm/1970/32-1/pjm-v32-n1-p20-s.pdf) · [Sutter–Berta–Tomamichel](https://arxiv.org/html/1604.03023v3#S3.E39) · [Fuchs–van de Graaf](https://arxiv.org/pdf/quant-ph/9712042v2) · [Watrous](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf)

## 追加锚（本行以下为增补区）

## 45. Quantization by the reference support

Use the supported commuting-output setting of Theorem 42.1, with $P$ faithful on $\operatorname{supp}Q$, and the Stinespring notation of Proposition 42.2. Write $r=\dim S$, $h=\max\operatorname{spec}K$, $p_M(x)=\det(xI-M)$ and $p_\lambda=\operatorname{Tr}(P E_\lambda)$ for the actual source mass of the full spectral projector of $K$ at $\lambda$.

**Theorem 45.1 (All-rank characteristic-polynomial bound).** The logarithmic Jensen defect satisfies
$$
\sum_{\lambda\in\operatorname{spec}K}p_\lambda p_M(\lambda)^2
\le c_r h^{2r}J,\qquad c_r=2r\binom{2r-1}{r-1}^{\!2}.
$$
The constant $c_r$ is exact for the polynomial evaluation inequality used below. In particular $c_2=36$. Any $r+1$ likelihood values of mutual spacing at least $d$ and source mass at least $a$ give $c_rh^{2r}J\ge a(d/2)^{2r}$. At $J=0$ there are at most $r$ likelihood values.

**Proof.** Divide $K$ by $h$ temporarily. Unitality cancels the logarithmic shift in $J$. Put $U(t)=C\,\operatorname{adj}(M+tI)\sqrt\tau$. In the Schur complement identity of Proposition 42.2, the complementary inverse is the complementary compression of $(L+tI)^{-1}$ and is bounded below by $(1+t)^{-1}I$. Since $\det(M+tI)\le(1+t)^r$, integration gives
$$
J\ge\int_0^\infty\|U(t)\|_{\mathrm{HS}}^2(1+t)^{-2r-1}\,dt .
$$
The polynomial $U$ has degree at most $r-1$. For the full spectral projector $F_\lambda$ of $L$ one has $F_\lambda C=F_\lambda W(\lambda I-M)$. The adjugate identity gives $F_\lambda U(-\lambda)=(-1)^{r+1}p_M(\lambda)F_\lambda W\sqrt\tau$, including at a characteristic root. The squared Hilbert–Schmidt norm of $F_\lambda W\sqrt\tau$ is $\operatorname{Tr}(P E_\lambda)$.

For a Hilbert-space-valued polynomial of degree at most $n=r-1$, the squared evaluation norm in the weighted integral above is the sum of the squares of the scalar orthonormal polynomials. This follows by expanding in that orthonormal basis and applying Cauchy–Schwarz, with equality along any fixed unit vector. Each scalar orthogonal polynomial has all its roots in $(0,\infty)$. Otherwise the product by the polynomial formed from its sign-changing roots in that interval would have constant sign and nonzero integral, contradicting orthogonality to lower degrees. Thus the evaluation norm on $[-1,0]$ is largest at $-1$.

Set $x=t/(1+t)$ and $V(x)=(1-x)^nU(x/(1-x))$. The integral becomes $\int_0^1(1-x)\|V(x)\|^2\,dx$, and $U(-1)$ equals $(-1)^n$ times the top coefficient of $V$. The shifted Jacobi polynomial
$$
T_n(x)=\frac{(-1)^n}{n!(1-x)}\frac{d^n}{dx^n}\bigl[x^n(1-x)^{n+1}\bigr]
$$
has leading coefficient $A_n=\binom{2n+1}{n}$. Integrating by parts $n$ times shows orthogonality to lower degrees and gives squared norm $A_n\int_0^1x^n(1-x)^{n+1}\,dx=1/(2n+2)$. The squared norm of the leading-coefficient functional is therefore $(2n+2)A_n^2$, attained by $T_n$ times a fixed vector. Apply the evaluation bound to $F_\lambda U$ at $-\lambda$ and sum, using orthogonality of the $F_\lambda$ inside the integral. Restoring the scale multiplies characteristic values by $h^r$. Finally, the $r$ open radius-$d/2$ neighborhoods of the roots cover at most $r$ of the selected likelihoods, so the remaining likelihood contributes at least $a(d/2)^{2r}$. Faithfulness makes every spectral mass positive.

**Theorem 45.2 (Physical sharpness of the spacing exponent).** For every fixed $r\ge2$ there is an actual finite CPTP channel with a rank-$r$ reference and $r+1$ output likelihood values having spacing of order $\epsilon$ and fixed positive source masses. The channel can be implemented by an isometric embedding followed by partial trace. In this family $J$ has a strictly positive leading term of order $\epsilon^{2r}$.

**Proof.** On $\mathbb C^{r+1}$ choose distinct $h_i\in[-1,1]$, put $H=\operatorname{diag}(h_i)$ and take a unit vector $v$ with every coordinate nonzero. Let $S=\operatorname{span}\{v,Hv,\ldots,H^{r-1}v\}$, let $W$ be its inclusion and take source $\tau=|v\rangle\langle v|$ on $S$. The coordinate measurement on $S$ gives probabilities $p_i=|v_i|^2$, and after inclusion the map $|i\rangle\mapsto |i\rangle\otimes|i\rangle$ followed by partial trace realizes that measurement. Vandermonde independence gives $\dim S=r$.

To prescribe the actual reference probabilities choose $a_\epsilon$ so that $1+a_\epsilon z^{r-2}\prod_i(z-\epsilon h_i)$ vanishes at $z=-1$. Dividing by $1+z$ gives a polynomial $g_\epsilon$ of degree $2r-2$ with $g_\epsilon(\epsilon h_i)=1/(1+\epsilon h_i)$. Its coefficients converge to those of $g_0(z)=1-z+z^2-\cdots+z^{2r-2}$. This polynomial is strictly positive on the real axis, by the quotient $(1+z^{2r-1})/(1+z)$ and its continuous value at $-1$. Its ratio to $\sum_{k=0}^{r-1}z^{2k}$ has a positive infimum. Subtract a sufficiently small positive multiple of that sum. The remaining nonnegative polynomial is a sum of two real squares of degrees at most $r-1$, by pairing conjugate roots and halving real-root multiplicities. Restoring the subtracted diagonal gives a positive definite Gram matrix $\Lambda_0$ for $g_0$ in the monomial basis. The map from real symmetric Gram matrices to coefficients is surjective, since every degree through $2r-2$ is the sum of two degrees at most $r-1$. Lift the coefficient perturbation by a fixed linear right inverse to get $\Lambda_\epsilon\to\Lambda_0$, positive definite for small $\epsilon$.

The reference on $S$ is the normalized version of
$$
S_\epsilon=\sum_{k,l=0}^{r-1}(\Lambda_\epsilon)_{kl}\epsilon^{k+l}|H^k v\rangle\langle H^l v| .
$$
It is faithful on $S$. Its unnormalized measurement probabilities are $p_i g_\epsilon(\epsilon h_i)$, so the actual likelihood is $\alpha_\epsilon(I+\epsilon H)$ with $\alpha_\epsilon=\operatorname{Tr}S_\epsilon\to1$. Its scalar factor cancels from $J$.

Write $H_S=W^\dagger H W$, $C_H=HW-WH_S$ and $v_S=W^\dagger v$. Then $C_H H_S^k v_S=0$ for $k<r-1$ and $C_H H_S^{r-1}v_S=(I-WW^\dagger)H^r v\ne0$ by Vandermonde independence. For the likelihood rescaled by $\alpha_\epsilon$, expand the shifted inverse at $M=I+\epsilon H_S$ and $C=\epsilon C_H$. Its first surviving term in $C(M+tI)^{-1}v_S$ is $(-1)^{r-1}\epsilon^r(1+t)^{-r}C_H H_S^{r-1}v_S$, with remainder $O(\epsilon^{r+1}(1+t)^{-r-1})$ uniformly for $t\ge0$. The complementary inverse is $(1+t)^{-1}I+O(\epsilon(1+t)^{-2})$. Hence the exact Schur resolvent integral gives
$$
J=\frac{\epsilon^{2r}}{2r}\|(I-WW^\dagger)H^r v\|^2+O(\epsilon^{2r+1}).
$$
For the symmetric rank-two instance $h_i=-1,0,1$, take $v=(1,1,1)/\sqrt3$, $s=\sqrt{2/3}$ and the basis $(v,Hv/s)$. One may take the reference $\alpha^{-1}\begin{pmatrix}1&b\\b&c\end{pmatrix}$ with $b=-\epsilon s/[2(1-\epsilon^2)]$, $c=\epsilon^2s^2/(1-\epsilon^2)$ and $\alpha=1+c$. Its determinant is positive for $0<\epsilon<1/2$ since $c-b^2=\epsilon^2s^2(3/4-\epsilon^2)/(1-\epsilon^2)^2$. The reciprocal interpolation at the three nodes gives the stated physical likelihood. Diagonalizing $H_S$ at its two eigenvalues $\pm s$ gives $J=\tfrac12\log(1-2\epsilon^2/3)-\tfrac13\log(1-\epsilon^2)=\epsilon^4/18+O(\epsilon^6)$. At rank one both supported states coincide.

## 46. Entropy loss and reconstruction after likelihood grouping

**Theorem 46.1 (Grouping into at most the reference rank).** In Theorem 45.1 suppose $mI\le K\le hI$ with $m>0$. In a simultaneous output eigenbasis let $k_j=P_j/Q_j$. Assign $j$ to a nearest eigenvalue of $M$ and write $P_g,Q_g$ for the grouped laws. The entropy loss satisfies
$$
D_{\rm cl}=D(P\Vert Q)-D(P_g\Vert Q_g)\le \frac{h^2}{2m^2}(c_rJ)^{1/r}.
$$
One common decoder sends each group to the $Q$-conditional law in that group. It reconstructs $Q$ exactly and reconstructs $P$ as $\widetilde P$ with $D(P\Vert\widetilde P)=D_{\rm cl}$. For $N$ copies the reverse reconstruction error of the binary experiment and the half trace norm change between the actual ordinary Petz returns on $N$ copies are each at most $\sqrt{1-\exp(-ND_{\rm cl})}$. For every fixed $r\ge2$ the exponent $1/r$ is sharp even allowing stochastic grouping.

**Proof.** If $\overline k_g=P_g/Q_g$ on nonempty cells, the loss is the sum of $Q_j[f(k_j)-f(\overline k_{g(j)})]$ with $f(x)=x\log x$. Taylor's estimate uses $f''\le 1/m$ and the linear term sums to zero in each cell. Its weighted mean minimizes the squared error, so for the nearest eigenvalue $\mu_{g(j)}$ the loss is bounded by $(2m)^{-1}\sum_j Q_j|k_j-\mu_{g(j)}|^2$. Use $Q_j\le P_j/m$, the probability moment inequality and $|k_j-\mu_{g(j)}|^r\le |p_M(k_j)|$ to apply Theorem 45.1.

The decoder gives $\widetilde P_j=Q_j\overline k_{g(j)}$ and the entropy identity follows by summation. The classical root fidelity is at least $\exp(-D_{\rm cl}/2)$ by scalar Jensen. Multiplicativity and the fidelity bound for half trace distance give the $N$-copy estimate. The common classical-to-quantum channel with outputs $X_j=\sqrt\sigma\,\Psi(|j\rangle\langle j|)\sqrt\sigma/Q_j$ sends $P$ and $\widetilde P$ to the actual ordinary Petz returns for the original and grouped channels, respectively. In the second case summing the effects in each cell gives exactly the grouped Petz formula. Contractivity under the tensor power of this common channel gives the same bound on recovered states.

For the family of Theorem 45.2, any deterministic grouping to $r$ symbols merges two likelihoods at distance of order $\epsilon$ with both $Q$ masses bounded below. Since $f''\ge1/h$, the weighted squared errors at their common center give a loss bounded below by a positive multiple of $\epsilon^2$. Every stochastic grouping is a convex mixture of deterministic ones, and joint convexity bounds its retained entropy by the largest retained entropy of the deterministic components. Here the likelihood interval stays bounded away from zero and $J$ has order $\epsilon^{2r}$.

**Theorem 46.2 (Uniform grouping without a lower likelihood floor).** For fixed support rank bound $r$ and fixed upper likelihood bound $h$, the optimal entropy loss of grouping to at most $r$ symbols tends uniformly to zero as $J\to0$ over the instances of Theorem 45.1. The minimum positive likelihood may approach zero. The common decoder and finite-copy estimates of Theorem 46.1 apply to the resulting grouping.

**Proof.** In the normalized resolvent estimate in Theorem 45.1 the positive definite polynomial Gram matrix controls every Hilbert–Schmidt coefficient of $U$ by a constant depending only on the rank times $\sqrt J$. The coefficient of $t^{s-1-k}$ in $\operatorname{adj}(M+tI)$ at dimension $s$ is $(-1)^kM^k$ plus lower powers with bounded coefficients for $0\le M\le I$. This follows by multiplying by $M+tI$ and comparing coefficients of the determinant. Triangular substitution bounds each $\|CM^k\sqrt\tau\|_{\mathrm{HS}}$ for $k<s$ by a constant times $\sqrt J$. Restoring scale allows the constant to depend on $h$.

Suppose a sequence with $J\to0$ keeps every such grouping loss bounded away from zero. Pass to fixed support dimension $s\le r$ and identify the input supports with $\mathbb C^s$. The positive matrix measures $\mathcal E_n$ on $[0,h]$ assign compressed effects $\Psi_n(E_\lambda)$ to the likelihoods. Their masses are $I$. A subsequence has a weak limit $\mathcal E$, by compactness for bounded scalar measures applied to the matrix entries, and the density matrices have limits $\tau,\sigma$. The limiting laws satisfy $P(dx)=\operatorname{Tr}(\tau\mathcal E(dx))=xQ(dx)$ and $Q(dx)=\operatorname{Tr}(\sigma\mathcal E(dx))$, by testing the physical identity against continuous functions.

Realize the limiting measure in its dilation with $L$ multiplication by $x$ and $W$ the constant functions. The Hilbert space is the completion of vector-valued step functions in the inner product from $\mathcal E$, after quotienting null vectors. There $M=\int x\,\mathcal E(dx)$ and $C^\dagger C=\int x^2\,\mathcal E(dx)-M^2$. The bounds on $CM^k\sqrt\tau$ pass to the limit because their squares depend continuously on these moments and the source. They vanish for $k<s$. The cyclic space generated by the ranges of $M^k\sqrt\tau$ therefore maps to a reducing subspace of $L$ as in Proposition 42.2. If its dimension is $d<s$, the $P$ law is supported on at most $d$ points, and $P=xQ$ lets $Q$ add at most the point zero. If $d=s$, the entire range of $W$ reduces $L$ and supplies at most $s$ support points for $Q$.

Group each approximating likelihood to a nearest limiting support point of $Q$. The squared distance to this finite support is continuous and has expectation tending to zero under $Q_n$. Replacing centers by the cell means can only reduce the expected squared deviation. Uniform continuity of $x\log x$ on $[0,h]$, extended at zero, then makes the entropy loss tend to zero. This contradicts the assumed positive lower bound.

## 47. Gaussian quadrature and the likelihood heat readout

**Theorem 47.1 (One moment gap controls the logarithm and heat).** In Theorem 45.2 write $\mu$ for the spectral law of the actual likelihood at $v$ and $\nu$ for its compression at $v_S$. With both laws on $[m,h]$ for $m>0$, the latter is the $r$-node Gaussian quadrature of the former. Put $A=\int p_M(x)^2\,\mu(dx)>0$, the moment gap of degree $2r$. Then for $t\ge0$
$$
\int\frac{(\mu-\nu)(dx)}{t+x}
=\frac{\int p_M(x)^2(t+x)^{-1}\,\mu(dx)}{p_M(-t)^2},
\qquad
\frac{A}{2r h^{2r}}\le J\le\frac{A}{2r m^{2r}} .
$$
For $Z_\eta(t)=\int e^{-tx}\,\eta(dx)$ the actual likelihood and its compression satisfy
$$
e^{-th}\frac{A t^{2r}}{(2r)!}\le Z_\mu(t)-Z_\nu(t)\le
e^{-tm}\frac{A t^{2r}}{(2r)!}.
$$
Their derivatives at zero agree through order $2r-1$, with gap $A$ at order $2r$.

**Proof.** The range of $W$ is the first $r$ Krylov powers of $L$ at $v$. Thus $L^k v=WM^k v_S$ for $k<r$ and $W^\dagger L^r v=M^r v_S$. Splitting a scalar moment into two powers proves equality through degree $2r-1$, using degrees $r-1$ and $r$ at the endpoint. The vector $v_S$ is cyclic, so $M$ has $r$ distinct eigenvalues. The matching moments and the vanishing of $p_M$ on the compressed spectrum give its orthogonality to lower degrees under $\mu$ and identify the Gaussian quadrature law. Its squared monic polynomial has degree $2r$ and vanishes under $\nu$, giving the stated moment gap.

The expression $[1-p_M(x)^2/p_M(-t)^2]/(t+x)$ is a polynomial of degree at most $2r-1$, so it integrates equally under both laws. Subtracting proves the Stieltjes identity. Integrating it over $t\ge0$ gives $J$. Bounding the numerator kernel and the $2r$ denominator factors by the endpoints gives the asserted logarithmic estimates. In this family $A/(\alpha_\epsilon\epsilon)^{2r}=\|(I-WW^\dagger)H^r v\|^2$ by monic orthogonal projection on the Krylov space. For heat, Hermite interpolation of $e^{-tx}$ matches values and first derivatives at the $r$ nodes. Its polynomial of degree at most $2r-1$ cancels under the difference of the laws. Its remainder under $\mu$ is bounded by the extreme values of the positive $2r$-th derivative on the interval times $p_M(x)^2/(2r)!$. Integration gives the two bounds and the derivatives follow from moment matching.

## Sources and scope for §§45–47

These sections follow all seven parts of *petz-jensen-likelihood-quantization-proof.txt*, SHA-256 `25976a077bd088ec6c2f926fa821ab7061cd615d24fbc9363beb3bf17d40a5b6`, approved in the independent Codex sshx review `petz-jensen-likelihood-quantization-01a1da1d-20261130`, attempt 1. That review checked the final snapshot including grouping, compactness and the heat comparison. It replayed the rank-two coefficient $1/18$ and a rank-three example with coefficient $3/320$ in exact arithmetic. The supported Jensen and resolvent setting comes from §§42–43. The literature supplies operator Jensen, the Jacobi formulas, Gauss–Christoffel exactness and the fidelity estimate. [Hansen–Pedersen](https://arxiv.org/abs/math/0204049) · [DLMF Jacobi orthogonality](https://dlmf.nist.gov/18.3) · [DLMF Rodrigues formulas](https://dlmf.nist.gov/18.5) · [DLMF quadrature](https://dlmf.nist.gov/3.5) · [Fuchs–van de Graaf](https://arxiv.org/pdf/quant-ph/9712042v2)

The bounded literature search found no matching statement pairing the grouped physical inequality and the positive-reference construction. Publication priority, the optimal grouped quantum prefactor and the global ordinary Petz coefficient remain undetermined here. The statements enter the Theory ledger as outstanding for formal coverage.

## 追加锚（本行以下为增补区）

## 48. The sharp homogeneous qubit bound

For $0<u<1$ put $c(u)=\log(u/(1-u))/(2u-1)$ with $c(1/2)=2$ and $1/c(0)=1/c(1)=0$. Set $\kappa=\max_{1/2\le u\le1}(u+1/c(u))$ and $L_\star=4\kappa=5.057691476174876\ldots$. Here $\kappa>1$. All logarithms are natural and the trace norm is the full norm.

**Theorem 48.1 (Homogeneous two-dimensional estimate).** For Hermitian $U,V$ on a space of dimension at most two set $H=U+V$ and $\Omega=e^{U/2}e^Ve^{U/2}$. For $T\ge0$ put $r=\operatorname{Tr}T$, $t=\operatorname{Tr}\Omega$, and $G_H(T)=\operatorname{Tr}T(\log T-H)-r+t$, with the usual zero convention in the entropy. Then
$$
\|T-\Omega\|_1^2\le L_\star\,\frac{r+t}{2}\,G_H(T).
$$

Proof. In dimension one use $d_+(a\Vert b)=a\log(a/b)-a+b\ge(a-b)^2/[2\max(a,b)]$ for $b>0$, by integrating the second derivative of $a\log a$, and by continuity at $a=0$. In dimension two it suffices to use the Schur potentials $S=\operatorname{diag}(\log x,\log(\det\Omega/x))$ in arbitrary orthonormal bases, where $x$ is the first diagonal entry of $\Omega$ in that basis. Indeed, write $H=h_0I+hN$ with $h\ge0$ and a traceless Hermitian involution $N$. Let $f$ be the unit vector for its positive eigenvalue and $\Pi=|f\rangle\langle f|$. In the expectation at $f$ of $e^{U/2}\exp(-U+2h\Pi)e^{U/2}$, a term of order $n\ge1$ in the Dyson expansion has $n$ rank-one insertions. For interval lengths $s_0,\ldots,s_n\ge0$ summing to one its integrand is a product of $g(v)=\langle f,e^{vU}f\rangle$, with arguments $1/2-s_0, -s_1,\ldots,-s_{n-1},1/2-s_n$. They sum to zero, so Jensen in the spectral measure of $U$ at $f$ gives product at least one. The simplex volume is $1/n!$, the coefficients are $(2h)^n$ and the zeroth term is one. Restoring the scalar $h_0-h$ yields $\langle f,\Omega f\rangle\ge e^{h_0+h}$.

Since $\det\Omega=e^{2h_0}$, the Schur potential using the $N$ basis is $h_0I+\beta N$ with $\beta\ge h$. Also $h_0I$ is a Schur potential by choosing the first vector with Rayleigh quotient $\sqrt{\det\Omega}$, which lies between the two eigenvalues. Thus $H$ is a convex combination of these potentials, and $G_H$ is affine in the potential.

Divide both matrices by $t$ and shift the potential by $-\log t\,I$. In the resulting normalization $\operatorname{Tr}\Omega=1$ write
$$
\Omega=\begin{pmatrix}x&z\\\overline z&1-x\end{pmatrix},\qquad
|z|^2=x(1-x)k,\quad 0\le k<1,\qquad
T=\begin{pmatrix}a&v\\\overline v&b\end{pmatrix}.
$$
For positive $a,b$ put $u=a/r$, $w=|v|$, $\ell=r/c(u)$, $C=\kappa(r+1)/2$ and $h=C-\ell>0$. Write $E=d_+(a\Vert x)+d_+(b\Vert 1-x)$. The normalized negative qubit entropy has derivative, with respect to the squared normalized coherence, equal to $c$ at its larger eigenvalue. The identity $c(u)=2\int_0^1[1-(2u-1)^2s^2]^{-1}\,ds$ gives its symmetry and monotonicity on $[1/2,1)$. Thus $G_S(T)\ge w^2/\ell+E-b\log(1-k)$.

For the exact trace norm squared take the maximum of $(r-1)^2$ and $(a-b+1-2x)^2+4|v-z|^2$. The scalar lower bound and weighted Cauchy–Schwarz give
$$
E\ge \frac{(|a-x|+|b-(1-x)|)^2}{2(r+1)},
$$
which handles the first branch with coefficient $4C$. In the second branch use $(w+|z|)^2\le(C/\ell)w^2+(C/h)|z|^2$. It remains to show
$$
E\ge \frac{(a-b+1-2x)^2}{4C}+ f_+(x(1-x)/h,b),
\quad
f_+(A,b)=\sup_{0\le k<1}\bigl(Ak+b\log(1-k)\bigr).
$$
Here $f_+=0$ for $A\le b$ and $f_+=A-b-b\log(A/b)$ for $A>b$. The scalar bound for $E$ handles the zero branch. Since $f_+$ decreases in $b$, the stronger ordering after simultaneous exchange of $a,b$ and $x,1-x$ is $a\ge b$.

For the positive branch put $d=a-b$ and $y=(1+d)/2$. The difference between the two sides is the algebraic expression
$$
F(x)=a\log a-d\log x-b\log h-a+1-\frac{x(1-x)}{h}-\frac{(d+1-2x)^2}{4C}.
$$
If $h\ge y$, lower $h$ to $y$ and $C$ to $C_0=(r+1)/2$, which strengthens the inequality. On the active branch the resulting expression satisfies $F_0'(y)=0$, $F_0''(x)=d/x^2+2/y-4/(r+1)\ge0$ and $F_0(y)=d_+(a\Vert y)\ge0$. The algebraic expression is defined for every $x>0$, so this comparison applies even if $y>1$.

If $h<y$, put $\delta=y-h$. Then $F(h)=d_+(a\Vert h)-\delta^2/C$, $F'(h)=-2\delta\ell/(hC)$ and $F''(x)\ge2\ell/(hC)$ on $x>0$. Minimizing the quadratic lower support gives $F(x)\ge d_+(a\Vert h)-\delta^2/h$. By $\kappa\ge u+1/c(u)$, one has $\delta\le(\kappa-1)(r-1)/2$, forcing $r>1$. Then $a-h=(r-1)/2+\delta>0$ and $\delta/(a-h)\le(\kappa-1)/\kappa$. Also $h\ge(\kappa-1)r/2$ since $1/c(u)\le1/2$. Using $a\le r$ and $\kappa^2\ge4(\kappa-1)$ gives
$$
d_+(a\Vert h)\ge\frac{(a-h)^2}{2a}
\ge\frac{(\kappa-1)(a-h)^2}{4h}\ge\frac{\delta^2}{h}.
$$
This proves the active inequality for all masses. Both trace-norm branches are bounded by $4C G_S(T)$. Adding a positive multiple of $I$ to $T$ and letting it tend to zero covers vanishing diagonals or source mass. Undoing the normalization and using the convex combination of potentials proves the theorem.

## 49. Physical recovery with a rank-two reference

**Proposition 49.1 (The Jensen budget on positive supports).** In the commuting-output setting of Theorem 42.1 allow $K$ to have a kernel on $\operatorname{supp}Q$. In expectations use the logarithm on the positive support and value zero on the kernel. Then $\operatorname{supp}\tau\subseteq\operatorname{supp}M$ and $J=\operatorname{Tr}\tau\log M-\operatorname{Tr}P\log K\ge0$. Under the two-eigenvalue hypotheses of Theorem 42.1, $\|\tau-R\|_1^2\le6(\Delta-J)$ and the fidelity and finite-copy bounds of §§42–43 extend by continuity. The resolvent zero-defect criterion of Proposition 42.2 holds with this supported definition.

Proof. In the Stinespring representation $L=K\otimes I$, the source weight of $\ker L$ is $\operatorname{Tr}P\,1_{\ker K}=0$, so $\operatorname{ran}(W\sqrt\tau)$ is orthogonal to $\ker L$. For $x\in\ker M$, $\|\sqrt L Wx\|^2=\langle x,Mx\rangle=0$. Then $Wx\in\ker L$ and $\tau$ has zero weight on $\ker M$ as asserted. Put $\tau_\epsilon=(1-\epsilon)\tau+\epsilon\sigma$. Its likelihoods are $K_\epsilon=(1-\epsilon)K+\epsilon I$ and $M_\epsilon=(1-\epsilon)M+\epsilon I$. The respective kernel contributions to $J_\epsilon$ are of order $\epsilon\log\epsilon$, and the positive-spectrum terms converge. Thus $J_\epsilon\to J$, and the entropies and actual return converge on the fixed reference supports. For the separate Gibbs terms in §§42–43, restrict $A+B_\epsilon$ in the limit to $\operatorname{supp}M$. In its decomposition into $\operatorname{supp}M$ and $\ker M$, the first diagonal block converges to the compression of $A$ plus $\log M$ on the positive support, the off-diagonal block is bounded, and the second diagonal block tends uniformly to $-\infty$. The Schur complement of its shifted inverse gives convergence of the bounded spectral part to that of the first block. Consequently $G_\epsilon$ converges to the exponential of the supported sum extended by zero. Its trace has a positive limit and the two budget terms converge by the entropy identity. The supported expectation integrates the same nonnegative resolvent difference for $t>0$ because both spectral laws ignore their zeros. Expanding the resolvent at infinity proves $J=0$ exactly when $CM^k\sqrt\tau=0$ for $0\le k<\dim S$, and $W\mathcal H$ then reduces $L$.

**Theorem 49.2 (Sharp ordinary recovery for rank-two input reference).** Under the hypotheses of Proposition 49.1 with $\dim S\le2$, including arbitrary output rank and singular $P$, the actual ordinary Petz return satisfies
$$
\|\tau-R\|_1^2\le L_\star(\Delta-J)\le L_\star\Delta.
$$
For reference rank two this is the least universal coefficient for either budget, also at each fixed $\operatorname{rank}Q\ge2$. At output reference rank one the sharp coefficient for this input class is two.

Proof. For faithful $P$ take $U=\log(\sigma|_S)$, $V=\log M$ and $T=\tau$ in Theorem 48.1. Both masses are one, $\Omega=R$ and $G_H(\tau)=D(\tau\Vert\sigma)-\operatorname{Tr}\tau\log M=\Delta-J$. Proposition 49.1 gives the singular limit. The faithful sequence for the binary projective channel in Proposition 42.2 has $J=0$ and approaches $L_\star$. The projective channel is realized by the embedding $|i\rangle\mapsto|i\rangle\otimes|i\rangle$ followed by partial trace. Splitting its outcomes into any desired number of positive proportional copies preserves the likelihood, budget and actual Petz state. At output rank one the channel carries no distinction on the supported input and $R=\sigma$, so Pinsker gives two with sharpness from a small diagonal binary perturbation about the maximally mixed input.

**Proposition 49.3 (Sharp singular zero-defect boundary).** Suppose $\dim S=2$ and $P$ is singular on $\operatorname{supp}Q$. Then $J=0$ holds exactly when $K$ has a single distinct positive eigenvalue. In this class
$$
\|\tau-R\|_1^2\le4\Delta
$$
with optimal coefficient four.

Proof. A faithful $\tau$ on $S$ would dominate a positive multiple of $\sigma$, so here $\tau=|v\rangle\langle v|$. If $J=0$ and two positive likelihoods occur, the reducing subspace in Proposition 49.1 meets their two eigenspaces and exhausts the range of $W$. This would put all $Q$ mass on those positive groups, contradicting the singularity of $P$. Conversely, if there is one positive likelihood $\lambda$, the vector $Wv$ is in its eigenspace and generates a one-dimensional reducing space.

Write $E$ for the compressed effect of the positive likelihood group. Because $Ev=v$ and $0\le E\le I$, there is $c_0\in[0,1]$ with $E=|v\rangle\langle v|+c_0(I-|v\rangle\langle v|)$. Let $q=\langle v,\sigma v\rangle$, $\beta=1-q$, $q'=q+c_0\beta$ and $u=c_0/q'$. Then $\lambda=1/q'$, $R=(1-u)R_0+u\sigma$ with $R_0=\sqrt\sigma|v\rangle\langle v|\sqrt\sigma/q$, and $\Delta=A-\log(1-\beta u)$ with $A=D(\tau\Vert\sigma)+\log q$. Grouping into the two likelihood groups retains the output entropy. Scalar log Jensen in the spectral law of $\sigma$ gives $F(\tau,R_0)^2=\langle v,\sqrt\sigma v\rangle^2/q\ge e^{-A}$. The pure-state trace and fidelity inequalities give $\|\tau-R_0\|_1^2\le4A$ and $\|\tau-\sigma\|_1^2\le4\beta$. Convexity of the squared trace norm yields the bound from $(1-u)A+u\beta\le A-\log(1-\beta u)$.

For a binary projective lower sequence take the pure source $v$ in the first coordinate and a reference with diagonal $(q,1-q)$ and real off-diagonal $\epsilon\sqrt{q(1-q)}$, where $q=\epsilon^8$. The reference is faithful and has smaller eigenvalue $q(1-\epsilon^2)(1+O(q))$, with weight $1-O(\epsilon^2q)$ at the first coordinate. Hence $\Delta=\epsilon^2+o(\epsilon^2)$. The recovered pure state has off-diagonal $\epsilon+o(\epsilon)$ and diagonal discrepancy $O(\epsilon^2)$ by the two-by-two square-root formula, so the quotient tends to four.

## 50. Common physical blocks with unequal masses

**Theorem 50.1 (Sharp partial-trace bound for common blocks).** In the setting of Proposition 49.1, suppose $\tau,\sigma,M$ have a common reducing direct sum on $S$ with block dimensions at most two. Then $\|\tau-R\|_1^2\le L_\star(\Delta-J)$. In particular, take the actual partial trace of an input with common blocks supported on disjoint pairs of product-basis vectors differing in both retained and environment labels, allowing singleton blocks. The same estimate holds without a diagonal-ratio constraint or equality of source and recovered block masses. The coefficient is sharp for this physical class even with fixed common environment marginal $I/2$, strictly unequal block masses and unmatched diagonal ratios.

Proof. The positive blocks of $\sigma$ after support compression are faithful there. With faithful output likelihood the local defects $G_B$ of Theorem 48.1, evaluated on the actual source blocks $\tau_B$ and actual returns $R_B=\sqrt{\sigma_B}M_B\sqrt{\sigma_B}$, sum to $\Delta-J$. The weights $(\operatorname{Tr}\tau_B+\operatorname{Tr}R_B)/2$ sum to one. The trace norm adds across blocks, and weighted Cauchy–Schwarz gives the estimate. Mixing $\tau$ with $\sigma$ preserves the blocks and gives the supported limit. A block of zero limiting return mass has $M_B=0$ on its reference support, so the source has zero mass there by Proposition 49.1. For the product-basis pairs, both marginals are diagonal and the diagonal likelihood lift preserves the physical blocks. On a singular reference use its compression, which still preserves the supported blocks.

To see sharpness choose an interior maximizer $p$ in the definition of $\kappa$, take $q=\epsilon^8$, and use the faithful binary source and reference
$$
T=\begin{pmatrix}p&-\epsilon/c(p)\\-\epsilon/c(p)&1-p\end{pmatrix},
\qquad
S_0=\begin{pmatrix}q&\epsilon\sqrt{q(1-q)}\\\epsilon\sqrt{q(1-q)}&1-q\end{pmatrix}.
$$
For their coordinate measurement, the actual likelihood is $\operatorname{diag}(p/q,(1-p)/(1-q))$. The smaller eigenvalue of $S_0$ is $q(1-\epsilon^2)(1+O(q))$ and its eigenprojection has off-diagonal $O(\epsilon\sqrt q)$. The entropy increment of the source over its diagonal is $\epsilon^2/c(p)+o(\epsilon^2)$ using the derivative in Theorem 48.1. The rare reference logarithmic diagonal adds $p\epsilon^2+o(\epsilon^2)$ to the loss and its off-diagonal contributes $O(\epsilon^2\sqrt q\,|\log q|)=o(\epsilon^2)$. The other diagonal contributes $o(\epsilon^2)$. Thus $\Delta=(p+1/c(p))\epsilon^2+o(\epsilon^2)$. The formula $\sqrt{S_0}=(S_0+\sqrt{\det S_0}\,I)/\sqrt{1+2\sqrt{\det S_0}}$ gives the return off-diagonal $p\epsilon+o(\epsilon)$ and diagonal error $O(\epsilon^2)$. Its difference from $T$ therefore has squared trace norm $4(p+1/c(p))^2\epsilon^2+o(\epsilon^2)$.

On two qubits take the opposite pairs $(|00\rangle,|11\rangle)$ and $(|01\rangle,|10\rangle)$ in retained-label order. Put $T/2$ in each source block and $S_0/2$ in each reference block. Their retained marginals give exactly the binary probabilities, and each environment marginal is exactly $I/2$. Entropy loss and full trace error are the binary quantities, and $J=0$ since the reference is faithful and the multiplier is the likelihood lift. Now perturb the first source block by $+\epsilon^3 I$ and the second by $-\epsilon^3 I$. Both marginals stay fixed, as do the reference and the actual return. The source masses are $1/2\pm2\epsilon^3$ while the recovery masses are both $1/2$. The perturbations make the source-to-reference diagonal ratios at a given retained label differ between the two blocks. The reference log contributions of the perturbations cancel exactly. The source entropy changes by $O(\epsilon^6)$ since the first variations cancel and the unperturbed blocks are uniformly faithful. The trace error changes by at most $4\epsilon^3$. The same sharp limit follows for the perturbed physical states.

## Sources and scope for §§48–50

GPT Pro Oracle response `a973ede0-9168-4cdf-aa65-d95ba5cccdb8` supplied the homogeneous inequality and paired partial-trace application. The extension to arbitrary CPTP maps with commuting outputs uses the likelihood compression of §42 and follows *petz-homogeneous-qubit-sharp-commuting-output-proof.txt*, SHA-256 `e4428c545c2c0d8ddeaf0e09a20b5439a99c216dfe97b699ca8fdad6d5d99fab`. The singular-output argument follows *petz-rank-two-jensen-singular-output-proof.txt*, SHA-256 `b06136ae9a5752e441f586c2bcc2f45338c075ab102f10eb89ce80e1d40c83eb`. Independent sshx audit `petz-homogeneous-qubit-sharp-01a1da1d-20261130`, attempt 1, approved the matrix and scalar arguments, the actual channel and singular-support transfers, and the fixed-$I/2$ construction. Its terminal result, SHA-256 `44e55205abf97e0bb098252521c74a87197ba67498270cec3a485387b85a2f8d`, also supplies the unequal-mass perturbation. Its direct replays included a singular three-outcome noncommuting POVM with $J>0$, a split projective example with singular $M$, and the explicit four-dimensional partial trace. The earlier binary projective and commuting-POVM coefficients and the zero-defect boundary cover smaller classes. The audit's literature comparison for the full positive-defect result is local.

The ordinary channel formula comes from Petz. Operator Jensen gives the sign of $J$. The zero-defect and output-rank-one comparisons use the standard fidelity and Pinsker inequalities. [Petz, *Sufficiency of channels over von Neumann algebras*](https://doi.org/10.1093/qmath/39.1.97) · [Hansen–Pedersen, *Jensen's operator inequality*](https://arxiv.org/abs/math/0204049) · [Fuchs–van de Graaf, *Cryptographic distinguishability measures for quantum-mechanical states*](https://arxiv.org/pdf/quant-ph/9712042v2) · [Watrous, *The Theory of Quantum Information*, Theorem 5.38](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf)

The fixed-$I/2$ witness has joint reference rank four. The rank-two sharpness witness uses the binary isometric embedding and has environment marginals given by its respective outcome laws. For a prescribed common pure environment state both inputs factor with that state, giving zero loss and zero recovery error. The unrestricted coefficients $C(2)$ and $C(3)$ concern the output reference rank and arbitrary supported channel inputs, and remain open. The new statements enter the Theory ledger as outstanding for formal coverage.

## 追加锚（本行以下为增补区）


## 51. Grounded thermal paths for the physical likelihood

Use the actual experiment of Theorem 45.2. Its coordinate measurement on the rank-$r$ support $S$ gives $P_i=|v_i|^2$ and $Q_i=P_i/[\alpha_\epsilon(1+\epsilon h_i)]$. Thus $L=\operatorname{diag}(P_i/Q_i)=\alpha_\epsilon(I+\epsilon H)$, and the channel adjoint compresses $L$ to $S$. Let $\mu,\nu$ be the full and compressed likelihood laws at the source vector as in Theorem 47.1. The term $J=\int\log x\,(\nu-\mu)(dx)$ is the Jensen defect in the actual ordinary Petz entropy budget of §42.

**Theorem 51.1 (Physical heat and DC alias across a grounded cut).** The laws $\mu,\nu$ give the endpoint responses of grounded thermal paths on vertices $0,\ldots,r$ and $0,\ldots,r-1$ respectively. Let $T$ be the Jacobi matrix of $L$ in its Krylov basis at $v$, with adjacent entries $-a_i<0$, and let $T_r$ be its leading $r\times r$ submatrix. Set $z=T^{-1}e_0$ and $w=z/z_0$. The full path has capacities $w_i^2$, conductances $c_i=a_iw_iw_{i+1}$ and ground $g=1/z_0$ at vertex $0$. The short path keeps the common capacities, edges and port ground, and replaces the cut edge by ground $c_{r-1}$ at vertex $r-1$.

A unit heat-current impulse at vertex $0$ gives actual temperature readouts $Z_\mu(t)$ and $Z_\nu(t)$ there, with $Z$ as in §47. Their derivatives at zero agree through order $2r-1$, and the full temperature is strictly larger at each $t>0$. The first Taylor coefficient of the gap is $A/(2r)!$ at degree $2r$, with $A=\prod_{i=0}^{r-1}a_i^2$. The Laplace transfer gap at parameter $\beta\ge0$ is
$$
\mathcal R_{\rm full}(\beta)-\mathcal R_{\rm short}(\beta)
=\frac{\int p_r(x)^2(\beta+x)^{-1}\,\mu(dx)}{p_r(-\beta)^2}>0,
\qquad p_r(x)=\det(xI-T_r).
$$
Its integral in $\beta$ is exactly $J$. The DC compliances for unit steady current are
$$
\mathcal R_{\rm full}(0)=\frac1g,\qquad
\mathcal R_{\rm short}(0)=
\left[g+\left(\sum_{i=0}^{r-1}c_i^{-1}\right)^{-1}\right]^{-1}.
$$

Proof. Positive weight at the $r+1$ distinct likelihood nodes makes $v,Lv,\ldots,L^rv$ independent by polynomial interpolation. The orthonormal polynomial basis with alternating signs starts at $v$ and represents $L$ by $T$. Multiplication by $x$ raises degree by one, which gives tridiagonality and nonzero adjacent entries. The first $r$ basis vectors span $S$. Both $T$ and $T_r$ are positive definite, and their spectral laws at $e_0$ are $\mu$ and $\nu$.

For $\gamma>\|T\|$, the matrix $B=\gamma I-T$ is entrywise nonnegative with spectral radius below $\gamma$. The length-$i$ walk from $0$ to $i$ contributes a positive entry to $B^ie_0$, so the inverse series $z=\sum_{k\ge0}B^ke_0/\gamma^{k+1}$ gives $z_i>0$ at every vertex. With $W_0=\operatorname{diag}(w)$, the capacity matrix is $M_0=W_0^2$ and the physical stiffness is $K_0=W_0TW_0$. The off-diagonal entries are $-c_i$ and the row sums are $K_0\mathbf1=g e_0$. Restricting $M_0$ and taking the leading block of $K_0$ adds $c_{r-1}$ to the last retained row sum. This realizes the stated ground at the cut with the reservoir held at zero temperature.

For physical temperatures $y$ and input current $u$, the heat law is $M_0\dot y+K_0y=e_0u$. The unit impulse gives $y(0^+)=M_0^{-1}e_0$ from rest. The change of variables $M_0^{1/2}y$, together with $w_0=1$, gives the measured temperature $e_0^{\mathsf T}y(t)=e_0^{\mathsf T}e^{-tT}e_0$. The same argument gives $e_0^{\mathsf T}e^{-tT_r}e_0$ after the cut. Hence their Laplace transfers are the endpoint resolvents in Theorem 47.1. The numerator integrand is nonnegative and its integral is strictly positive since $p_r$ has degree $r$ and $\mu$ has $r+1$ atoms. The log-resolvent identity of §47 gives the exact integral $J$. At DC the full path can carry current out only through $g$. The short path has a parallel branch through the retained edges and the cut ground, with total series resistance $\sum_i c_i^{-1}$.

The heat comparison and logarithmic bounds of Theorem 47.1 now apply to the physical readouts. In the shifted matrix exponential series $e^{-\gamma t}\sum_{k\ge0}t^kB^k/k!$, the endpoint difference counts walks that visit vertex $r$, with nonnegative weights. The first such walk goes straight out and back in $2r$ steps and has weight $\prod_i a_i^2$. In the narrowing family this weight is $(\alpha_\epsilon\epsilon)^{2r}$ times the fixed positive squared bond product for $H$.

**Proposition 51.2 (Exact two-to-three path fixture).** Take $H=\operatorname{diag}(-1,0,1)$, $v=(1/2,1/\sqrt{2},1/2)$ and source $|v\rangle\langle v|$. In the orthonormal support basis $(v,\sqrt{2}Hv)$ use reference $\sigma=\begin{pmatrix}2/3&-1/3\\-1/3&1/3\end{pmatrix}$. The full capacities are $(1,4/9,1/9)$, its edge conductances are $(1/2,1/6)$, and its port ground is $1$. The cut retains the first two capacities, the edge $1/2$ and port ground $1$, and has ground $1/6$ at vertex $1$. The DC compliances are $1$ and $8/9$. The moment gaps through degree four are $(0,0,0,0,81/256)$ and the integrated transfer gap is $J=\tfrac14\log(9/8)$.

Proof. The reference has trace one and determinant $1/9$. At a node $x\in\{-1,0,1\}$ the physical reference probability is $(2/3)P_x(1-\sqrt{2}x+x^2)$, and $(1-\sqrt{2}x+x^2)(1+x/\sqrt{2})=1$ at all three nodes. The true likelihood is therefore $(3/2)(I+H/\sqrt{2})$. In the sign-adjusted basis $(v,-\sqrt{2}Hv,(2H^2-I)v)$ it has matrix
$$
T=\frac34\begin{pmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{pmatrix},
\qquad T^{-1}e_0=(1,2/3,1/3)^{\mathsf T}.
$$
The path formulas give the stated parameters and DC values, with series resistance $2+6=8$. The fourth moment gap is $(3/4)^4$. The full log integral is $\log(3/2)+\tfrac14\log(1/2)$ by the weights $(1/4,1/2,1/4)$. The compressed $H$ has eigenvalues $\pm1/\sqrt2$ with equal weights, so the compressed log integral is $\log(3/2)+\tfrac12\log(3/4)$. Subtracting gives the stated value.

## 52. Collective Helstrom limit for the sharp source and its ordinary return

Fix an interior maximizer $p$ of §48 and set $b=2p-1$ and $a=p+1/c(p)=L_\star/4$. Use the sharp faithful binary witness cited in §44, with the opposite-pair embedding of §50. In reference-dominant coordinate order the source qubit $t_\epsilon$ has diagonal $(1-p,p)$ and real off-diagonal $-\epsilon/c(p)$. The reference $\sigma_\epsilon$ has eigenvalues $1-\epsilon^4,\epsilon^4$ with dominant unit vector $(\cos\vartheta,\sin\vartheta)$, $\sin\vartheta=\epsilon^3$. For $U|i,f\rangle=|i,i\oplus f\rangle$, take the physical source $\tau_\epsilon=U(t_\epsilon\otimes I/2)U^\dagger$ and reference $U(\sigma_\epsilon\otimes I/2)U^\dagger$. Let $\Delta_\epsilon$ be their relative-entropy loss under $\operatorname{Tr}_E$, and $R_\epsilon$ the actual ordinary Petz return of $\operatorname{Tr}_E\tau_\epsilon$ for this reference and channel.

**Theorem 52.1 (Actual sharp-pair Helstrom advantage).** As $\epsilon\downarrow0$ with $N\Delta_\epsilon\to\lambda\in(0,\infty)$, the optimal equal-prior advantage over $1/2$ for the physical pair $\tau_\epsilon^{\otimes N},R_\epsilon^{\otimes N}$ tends to
$$
\mathcal A(\lambda)=\tfrac14\|\theta_s-D(d)\theta_sD(d)^\dagger\|_1,\qquad
s=\frac{1-p}{p},\quad d=\sqrt{a\lambda/b},\quad
\theta_s=(1-s)\sum_{j\ge0}s^j|j\rangle\langle j|.
$$
Here $D(d)$ is the oscillator Weyl displacement with real amplitude $d$. A finite-copy collective POVM attains this limit. It strictly improves, eventually along every such sequence, on independent logical $X$ measurement followed by the optimal binomial decision, whose limiting advantage is $1/2-\Phi(-\sqrt{a\lambda})$ for the standard normal cdf $\Phi$. The collective limit is at most $\tfrac12\sqrt{1-e^{-a\lambda}}$. For $N\Delta_\epsilon\to0$ the advantage tends to zero, and for $N\Delta_\epsilon\to\infty$ it tends to $1/2$.

Proof. Let $q_0,q_1$ be the reference diagonal in the reference-dominant order and write $\sqrt{\sigma_\epsilon}=\begin{pmatrix}\alpha&\beta\\\beta&\chi\end{pmatrix}$. The retained channel is dephasing on the embedded qubit and its Petz multiplier is $\operatorname{diag}((1-p)/q_0,p/q_1)\otimes I$, which commutes with $U$. The physical return is $U(r_\epsilon\otimes I/2)U^\dagger$ for
$$
r_\epsilon=\sqrt{\sigma_\epsilon}\operatorname{diag}((1-p)/q_0,p/q_1)\sqrt{\sigma_\epsilon}.
$$
Tensoring the common flag and conjugating preserve the pair trace distance. Relative entropy of the physical source and reference equals that of the corresponding qubits, and their retained laws are their qubit diagonals.

The spectral data give $q_1=\epsilon^4(1+\epsilon^2-2\epsilon^6)$, $q_0=1-q_1$, $\alpha=1+O(\epsilon^4)$, $\beta=\epsilon^3(1+O(\epsilon^2))$ and $\chi=\epsilon^2+O(\epsilon^6)$. Hence
$$
(r_\epsilon)_{01}=\beta\left[(1-p)\alpha/q_0+p\chi/q_1\right]
=p\epsilon+O(\epsilon^3),\qquad
(r_\epsilon)_{11}-p=\beta^2\left[(1-p)/q_0-p/q_1\right]
=-p\epsilon^2+O(\epsilon^4).
$$
For the actual loss, the source entropy increment upon dephasing is $\epsilon^2/c(p)+O(\epsilon^4)$ by the entropy derivative in §48. The two reference log-diagonal gaps $\log q_i-(\log\sigma_\epsilon)_{ii}$ are $O(\epsilon^6|\log\epsilon|)$ and $\epsilon^2+O(\epsilon^4)$, respectively, and the reference log coherence is $O(\epsilon^3|\log\epsilon|)$. These follow by resolving the two eigenprojections and expanding $\log q_i$. The diagonal weights and the source coherence then give $\Delta_\epsilon=a\epsilon^2+O(\epsilon^4|\log\epsilon|)$.

Swap coordinates to use $D_0=\operatorname{diag}(p,1-p)$. The two qubit hypotheses are $D_0+\epsilon h_jX+O(\epsilon^2)$ with $h_1=-1/c(p)$ and $h_2=p$. Their orbit comparators are $V_jD_0V_j^\dagger$ with $V_j=\exp(-i\epsilon h_jY/b)$ and Pauli matrices $X,Y$. Both the actual states and comparators have a uniform positive eigenvalue floor for small $\epsilon$. For Bloch vectors $u,v$, root fidelity satisfies
$$
1-F(u,v)^2=\tfrac14\left(\|u-v\|^2+
  [\sqrt{1-\|u\|^2}-\sqrt{1-\|v\|^2}]^2\right).
$$
Thus the one-copy comparison has infidelity $O(\epsilon^4)$, and multiplicativity and the fidelity bound on trace distance give $N$-copy trace norm error $O(\sqrt N\epsilon^2)=o(1)$ in the finite window.

Guţă and Kahn use $U(v)=\exp(i(v_xX+v_yY))$ at $v=u/\sqrt N$, and oscillator amplitude $\sqrt{2p-1}(-u_y+iu_x)$ with geometric ratio $s$. In their Theorem 1.1 take $u=(0,-\sqrt N\epsilon h_j/b)$. Both parameters stay in a bounded box and their two real displacement amplitudes $\sqrt N\epsilon h_j/\sqrt b$ have difference tending to $d$. The forward channel bounds the limiting qubit trace norm below by the oscillator norm, and the reverse channel bounds it above by the same norm. This uses trace contraction and trace-norm continuity of displacement on trace-class operators, which follows from strong continuity and finite-rank approximation. Translating both oscillator states by a common displacement gives the norm in the theorem. Decoding $U$ on the physical copies, discarding the flags and pulling back the limiting oscillator Helstrom effect through the forward channel gives a two-outcome POVM with the stated limiting advantage. [Guţă–Kahn v3, Eqs. (1.1)–(1.2) and Theorem 1.1](https://arxiv.org/html/quant-ph/0512075v3)

Independent logical $X$ is the physical measurement of $U(X\otimes I)U^\dagger=X\otimes X$. Its Bernoulli probabilities are $1/2+\epsilon h_j+O(\epsilon^2)$. The per-copy log likelihood at the midpoint of the two probabilities is $O(\epsilon^3)$ by Taylor expansion, and its slope as a function of observed frequency is of order $\epsilon$. The optimal frequency threshold differs from the midpoint by $O(\epsilon^2)$, with rounding error at most $1/N$. The triangular-array Bernoulli central limit theorem gives both errors tending to $\Phi(-\sqrt{a\lambda})$.

Oscillator position in $\theta_s$ has variance $1/(2b)$, and under real displacement its mean shifts by $q=\sqrt2 d$ with the same variance. The position midpoint test therefore has the same limiting error as independent $X$. For the Hermitian difference $A_0=\theta_s-D(d)\theta_sD(d)^\dagger$, equality in $\operatorname{Tr}(EA_0)\le\operatorname{Tr}((A_0)_+)$ for a projection $E$ implies $\operatorname{Tr}((I-E)(A_0)_+)=\operatorname{Tr}(E(A_0)_-)=0$. The projection then reduces $A_0$. The positive thermal Mehler kernel is $C_s\exp[-A_s(x^2+y^2)+B_sxy]$, where $A_s=(1+s^2)/(2(1-s^2))$ and $B_s=2s/(1-s^2)$. Its displaced version is the kernel at $(x-q,y-q)$, with ratio $\exp[bq(x+y-q)]$ to the original since $2A_s-B_s=b$. The difference has a nonzero block between the opposite midpoint half-lines, so the position projection fails the equality criterion. This proves strict improvement at every fixed finite $\lambda>0$.

For the actual qubit pair the first-order Bloch difference is $2a\epsilon$ along $X$, and the changes of both Bloch norms are $O(\epsilon^2)$. The fidelity identity gives $F(t_\epsilon,r_\epsilon)^2=1-a^2\epsilon^2+o(\epsilon^2)$. Multiplicativity gives the bound $\tfrac12\sqrt{1-e^{-a\lambda}}$ in the finite window and the zero limit at $\lambda=0$. At $\lambda=\infty$ the Bernoulli midpoint test has diverging standardized mean gap, so its error tends to zero by Chebyshev's inequality.

## 53. Common reverse deficiency of the same physical pair

**Theorem 53.1 (Exact finite-window common reverse deficiency).** For the physical pair of Theorem 52.1 observed through its original retained partial trace on each copy, let $E_N$ be the infimum over one common reverse CPTP channel of the maximum of its two per-hypothesis reconstruction errors in half trace distance. For $N\Delta_\epsilon\to\lambda\in(0,\infty)$, $E_N\to\mathcal A(\lambda)$. This equals the limiting collective Helstrom advantage and is half the limiting joint half trace distance. For observation of the environment alone, the reverse deficiency is exactly half the joint half trace distance at each $N$.

Proof. The retained laws are diagonal with probabilities tending to $(p,1-p)$. Their one-copy difference in either coordinate has absolute value $p\epsilon^2+O(\epsilon^4)$ by the actual return calculation, so their squared fidelity is $1-O(\epsilon^4)$. The retained product half trace distance $D_{\rm ret}$ is $O(\sqrt N\epsilon^2)=o(1)$. Write $D_{\rm joint}$ for the product half trace distance of the actual joint pair. The triangle inequality through the two outputs of any common reverse channel and trace contraction give the lower bound
$$
\frac{D_{\rm joint}-D_{\rm ret}}{2}\ \le\ E_N\ \le\ \frac{D_{\rm joint}}2 .
$$
The upper bound uses constant preparation of the midpoint of the two joint product states. Apply Theorem 52.1 to the joint distance. Both environment marginals are exactly $I/2$ by the opposite-pair embedding, so with that observation the same two bounds coincide at each $N$.

## Sources and scope for §§51–53

Section 51 follows *petz-likelihood-to-grounded-path-heat-proof.txt*, SHA-256 `0a7264ad54e076d431ec5a82344266f6e9c55583ee1856ce7992799e1b4861a4`. The physical likelihood, quadrature, entropy and spectral heat estimates are from §§42, 45 and 47. The main repository's `JacobiEndpointResolvent.firstColumn_eq`, `EndpointMomentTruncation.first_omitted_moment` and `UnequalMassPortHeatResistance.physicalHeatWith` supply the related endpoint Green function, omitted moment and physical mass normalization.

Sections 52–53 follow *petz-sharp-pair-collective-helstrom-proof.txt*, SHA-256 `45c3845365fd712090decc79477d57ef6bf814e9de3f86893a86d5e7c932d663`. They use the binary attaining family cited in §44, the opposite-pair construction of §50, and the actual partial-trace formula represented by `BKMFlagRefinementPetz.partialTracePetz_joint` in the main repository. The same oscillator decision argument was used for a recovered flag experiment in the parent volume's §16. That volume's §28 gives an exact reverse deficiency for a different source/return family with a pure-pair limit. Here the displacement and deficiency come from the same faithful sharp source and its actual return. [Parent §16](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md#16-local-helstrom-risks-for-ordinary-petz-flag-pooling) · [Parent §28](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md#28-exact-collective-reverse-deficiency-for-a-two-flag-ordinary-petz-experiment) · [Guţă–Kahn, *Local asymptotic normality for qubit states*, arXiv:quant-ph/0512075v3](https://arxiv.org/html/quant-ph/0512075v3#S7.SS3)

Independent sshx review `petz-sharp-pair-transfers-01a1da1d-20261130`, attempt 1, approved both mathematical transfers and checked the exact rational fixture and Guţă–Kahn normalization. Its result has SHA-256 `ea67784e76e87b8373a6e6b73ae43da45f88db4931fe32020336c9be87375ae2`. These proofs enter the Theory ledger as outstanding for formal coverage. The novelty comparison is relative to the reviewed workspace results.

## 追加锚（本行以下为增补区）

## 54. The ordinary Petz KL remainder for finite CQ preparations

The preparation channel sends a classical label to a density matrix. Its ordinary Petz reverse map is a measurement, so the recovered likelihoods define a classical relative entropy.

**Theorem 54.1 (Finite CQ ordinary Petz remainder).** Let $p,q$ be probability laws on a finite index set with $\operatorname{supp}p\subseteq\operatorname{supp}q$, and let $A_i$ be finite-dimensional density matrices. Omit outcomes with $q_i=0$. Set $P=\sum_i p_i A_i$, $Q=\sum_i q_i A_i$, and work on $\operatorname{supp}Q$. Put $K=Q^{-1/2} P Q^{-1/2}$ and $m_i=\operatorname{Tr} A_i K$. The ordinary Petz return of the preparation channel on $P$ is the law $\widetilde p_i=q_i m_i$. With natural logarithms,
$$
D(p\Vert q)-D(P\Vert Q)\ge D(p\Vert\widetilde p).
$$
More generally the sandwiched Rényi divergence satisfies
$$
D_\alpha^*(P\Vert Q)\le
\frac{\log\!\left(\sum_{i:p_i>0}p_i m_i^{\alpha-1}\right)}{\alpha-1}
\qquad (1<\alpha\le2),
$$
with equality at $\alpha=2$. The $A_i$ and the mixtures $P,Q$ may be noncommuting, and $P$ may be singular.

Proof. The Petz reverse measurement on $\operatorname{supp}Q$ has effects $q_i Q^{-1/2}A_i Q^{-1/2}$. They sum to the identity there and give the stated return law on $P$. If $p_i>0$, then $P\ge p_i A_i$ implies $m_i\ge p_i\operatorname{Tr}[(Q^{-1/4}A_iQ^{-1/4})^2]>0$.

Use only indices with $p_i>0$ in the interpolation. Write $B_i=p_i A_i$, $S_i=Q^{-1/4}B_iQ^{-1/4}$ and $g_{ij}=\operatorname{Tr}S_i S_j$. This is a symmetric entrywise nonnegative Gram matrix, since $S_i\ge0$. Its row sums are $\sum_j g_{ij}=p_i m_i$ by cyclicity of trace. Taking real parts in the Hilbert–Schmidt expansion, for complex coefficients $a_i$ we have
$$
\Big\|\sum_i a_iS_i\Big\|_2^2
=\sum_{ij}g_{ij}\operatorname{Re}(\overline a_i a_j)
\le\sum_i p_i m_i|a_i|^2,
$$
by $\operatorname{Re}(\overline a_i a_j)\le(|a_i|^2+|a_j|^2)/2$.

On the strip $0\le\operatorname{Re}z\le1$ use the analytic family
$$
T_z(f)=Q^{-z/4}\Big(\sum_i m_i^{-z/2} f_iB_i\Big)Q^{-z/4}.
$$
The imaginary powers on the sides are unitary. On $\operatorname{Re}z=0$, the scalar powers have modulus one and the trace-norm triangle bound is $\|T_z(f)\|_1\le\sum_i p_i|f_i|$. On $\operatorname{Re}z=1$, after removing the unitary factors, apply the Gram estimate with $a_i=m_i^{-z/2} f_i$ to get $\|T_z(f)\|_2^2\le\sum_i p_i|f_i|^2$.

For $0<\theta<1$ set $1/\alpha=1-\theta/2$ and let $\alpha'$ be the dual exponent. Normalize $f$ by $\sum_i p_i|f_i|^\alpha=1$. Use $f_i(z)=\operatorname{phase}(f_i)|f_i|^{\alpha(1-z/2)}$ with each zero entry identically zero. For any dual matrix $B=U\operatorname{diag}(s_j)V^\dagger$ of Schatten $\alpha'$ norm one, let $B(z)=V\operatorname{diag}(s_j^{\alpha' z/2})U^\dagger$ with zero singular entries kept zero. On the first boundary, $f(z)$ has $\ell^1(p)$ norm one and $B(z)$ has operator norm at most one. On the second, their $\ell^2(p)$ and Hilbert–Schmidt norms are one. Thus $\operatorname{Tr} B(z)T_z(f(z))$ has modulus at most one on both boundary lines. It is analytic and bounded on the strip because the real powers vary over bounded intervals and the nonzero bases are fixed. At $\theta$ the exponents are one and the pairing is with $B^\dagger$. The scalar three-lines lemma and Schatten duality give
$$
\|T_\theta(f)\|_\alpha\le \Big(\sum_i p_i|f_i|^\alpha\Big)^{1/\alpha}.
$$
The boundary estimates give the endpoints. With $\theta=2(1-1/\alpha)$ take $f_i=m_i^{\theta/2}$. The scalar powers cancel and the resulting matrix is $Q^{(1-\alpha)/(2\alpha)} P Q^{(1-\alpha)/(2\alpha)}$. Raising to the $\alpha$ power and taking logarithms gives the claimed Rényi estimate. At $\alpha=2$ the trace of the squared matrix is $\operatorname{Tr} P K=\sum_i p_i m_i$. As $\alpha\downarrow1$, the supported sandwiched Rényi divergence tends to $D(P\Vert Q)$ and the scalar limit is $\sum_i p_i\log m_i$. The latter is $D(p\Vert q)-D(p\Vert\widetilde p)$, proving the KL inequality.

## 55. Sharp measure-and-prepare recovery for a rank-two input reference

**Theorem 55.1 (Sharp rank-two input bound with noncommuting outputs).** Let $\Phi(X)=\sum_i \operatorname{Tr}(X E_i) A_i$ be a finite measure-and-prepare channel for a POVM $(E_i)$ and density matrices $A_i$. For density matrices $\tau,\sigma$ with $\operatorname{supp}\tau\subseteq S=\operatorname{supp}\sigma$ and $\dim S\le2$, compress the effects to $S$. Set $p_i=\operatorname{Tr}\tau E_i$, $q_i=\operatorname{Tr}\sigma E_i$, $P=\Phi(\tau)$, $Q=\Phi(\sigma)$, and use $K,m_i,\widetilde p$ from Theorem 54.1. Put $M=\sum_i m_i E_i$ on $S$ and let $R=\sqrt{\sigma}M\sqrt{\sigma}$ be the actual ordinary Petz return. Define
$$
\begin{aligned}
\Delta &=D(\tau\Vert\sigma)-D(P\Vert Q),\\
J_M&=\operatorname{Tr}\tau\log M-\sum_{i:p_i>0}p_i\log m_i,\\
J_{\mathrm{CQ}}&=D(p\Vert q)-D(P\Vert Q)-D(p\Vert\widetilde p).
\end{aligned}
$$
Use the logarithm on the positive support in the expectation against $\tau$. Both defects are nonnegative and
$$
\|\tau-R\|_1^2\le L_\star(\Delta-J_M-J_{\mathrm{CQ}})\le L_\star\Delta,
\qquad L_\star=5.057691476174876\ldots
$$
with $L_\star$ defined in §48. The constant is sharp for both budgets even when $P,Q$ have rank two and $[P,Q]\ne0$.

Proof. Since $\sigma$ is faithful on $S$, $q_i=0$ implies the compressed effect vanishes, and the remaining effects sum to $I_S$. The multiplier is $M=\Phi^*(K)$ on $S$. The return has trace $\sum_i q_i m_i=1$. Equivalently, the recovery of outcome $i$ through the measurement Petz map prepares $\sqrt{\sigma}E_i\sqrt{\sigma}/q_i$ with weight $\widetilde p_i$. When $P$ is faithful on $\operatorname{supp}Q$, all the retained $m_i$ are positive. Operator Jensen for $\log$ under the unital map from diagonal outcome functions to effects gives $\operatorname{Tr}\tau\log M\ge\sum_i p_i\log m_i$. Theorem 54.1 gives $J_{\mathrm{CQ}}\ge0$. In particular,
$$
\Delta-J_M-J_{\mathrm{CQ}}=D(\tau\Vert\sigma)-\operatorname{Tr}\tau\log M.
$$
Apply the homogeneous qubit estimate of Theorem 48.1, published in PR #116, with $U=\log(\sigma|_S)$, $V=\log M$ and $T=\tau$. Both masses are one, and its $\Omega$ is the actual return $R$.

For singular $P$, use $\tau_\epsilon=(1-\epsilon)\tau+\epsilon\sigma$. The regularized $K_\epsilon$, $m_{i,\epsilon}$ and $M_\epsilon$ are $(1-\epsilon)$ times their original values plus $\epsilon$ times the corresponding identity or scalar one. If $F$ projects onto $\ker M$, positivity gives $FE_i=E_iF=0$ for $m_i>0$. For $p_i=0$, positivity gives $E_i\sqrt{\tau}=0$. Since $m_i>0$ for $p_i>0$, it follows from $\sum_i E_i=I_S$ that $F\sqrt{\tau}=0$. The kernel term in $\operatorname{Tr}\tau_\epsilon\log M_\epsilon$ is $\epsilon\operatorname{Tr}\sigma F\log\epsilon$. The scalar terms with $m_i=0$ are $\epsilon q_i\log\epsilon$. They vanish in the limit, and on the positive spectra the logarithm terms converge by continuity. The entropies on the fixed reference supports and the returned states converge as well, giving the two inequalities with the stated conventions.

For sharpness use the faithful binary qubit family and its coordinate measurement in §§49–50, first preparing orthogonal qubit basis states. Both defects are zero there and the positive-loss quotient approaches $L_\star$. At each fixed member of this sequence tilt the second prepared vector by a sufficiently small nonzero angle. Linear independence of the two vectors and positive binary weights ensure rank two of both mixtures. Their commutator is $(p_0-q_0)[A_0,A_1]$, which is nonzero for a small nonzero tilt since $p_0\ne q_0$ in the family. For that member all powers, logarithms and the actual return vary continuously at zero tilt. Both denominators are positive there. Choose the angle so that each ratio changes by an error tending to zero along the sequence. Every tilted channel is a physical measure-and-prepare channel.

## Sources and scope for §§54–55

The analytic proof and rank-two transfer follow *petz-cq-log-remainder-interpolation-proof.txt*, SHA-256 `5f9d01f6328e73e5cc76d473c35803ec13bfb86899b6a47fa4a8919c61612cbf`. The independent sshx audit `petz-cq-log-remainder-interpolation-01a1da1d-20261130`, attempt 1, approved those exact source bytes. The homogeneous input inequality and the sharp binary family are credited to §§48–50 and PR #116. The Pro report `c6eb0e11-4fab-47d9-b193-830c56f592f8` treated commuting mixtures and left the noncommuting finite CQ inequality unsettled. The strip proof here was developed independently of that report. [Theory PR #116](https://github.com/the-omega-institute/trureturing-source-theories/pull/116)

Li–Winter Eq. (17) is the classical KL remainder for the Bayes transpose. With commuting $P,Q$, diagonals of the $A_i$ in their common eigenbasis preserve $D(P\Vert Q)$ and the return weights $q_i m_i$, so that equation gives the commuting specialization. Berta–Lemm–Wilde Theorem 1 supplies a general recovery bound using the ordinary transpose map with the difference of operator logarithms and the resulting fidelity estimate. Müller-Lennert et al., Theorem 5, gives the supported order-one limit used above. [Li–Winter](https://arxiv.org/abs/1410.4184) · [Berta–Lemm–Wilde](https://arxiv.org/abs/1412.4067v3) · [Müller-Lennert et al.](https://arxiv.org/abs/1306.3142v4)

The general ordinary-Petz fidelity counterexample of Bhattacharya uses a quantum source and a pinching channel. The sharp extension in §55 has a measure-and-prepare hypothesis and concerns input reference rank. The unrestricted output-rank coefficients $C(2)$ and $C(3)$ and bibliographic priority for the noncommuting CQ result remain open here. Formal coverage is outstanding. [Bhattacharya](https://arxiv.org/abs/2309.02074v4)

## 追加锚（本行以下为增补区）

## 56. Gram slack and equality in the ordinary Petz remainder

The Gram matrix in §54 measures overlaps between the preparations after conjugation by the physical reference. Its entrywise nonnegativity permits a stronger estimate on the interpolation boundary.

**Theorem 56.1 (Physical Gram slack and its equality conditions).** Let $P=\sum_i p_i A_i$ be any finite ensemble of density matrices with $p_i>0$, and let the reference state $Q$ satisfy $\operatorname{supp}P\subseteq\operatorname{supp}Q$. Use $m_i,S_i,g_{ij}$ from Theorem 54.1 with this reference. Put
$$
\mathcal L=\sum_i p_i\log m_i-D(P\Vert Q),\qquad
s=\sum_{ij}\frac{g_{ij}}{\sqrt{m_i m_j}}.
$$
Then $0<s\le1$ and
$$
\mathcal L\ge -\log s,\qquad
1-s=\tfrac12\sum_{ij}g_{ij}(m_i^{-1/2}-m_j^{-1/2})^2.
$$
For a CQ channel with the common preparations of Theorem 54.1, $\mathcal L$ is the slack in the ordinary Petz KL remainder, with zero source weights omitted from the Gram sum. Equality in the bound is equivalent to $\mathcal L=0$. It holds exactly when $P,Q$ commute and each positive-weight preparation is supported in a single eigenspace of $K=P Q^{-1}$ on $\operatorname{supp}Q$. When $p,q$ are both faithful in the common-preparation setting, equality is also equivalent to $m_i$ being constant on each connected component of the graph with edges $g_{ij}>0$ between distinct labels.

More generally, for $1<\alpha<2$ set $Z_\alpha=\sum_i p_i m_i^{\alpha-1}$ and $s_\alpha=Z_\alpha^{-1}\sum_{ij} g_{ij}(m_i m_j)^{(\alpha-2)/2}$. Then $0<s_\alpha\le1$ and
$$
\operatorname{Tr}\bigl(Q^{(1-\alpha)/(2\alpha)} P Q^{(1-\alpha)/(2\alpha)}\bigr)^\alpha
\le Z_\alpha s_\alpha^{\alpha-1}.
$$

Proof. The proof of the row-mass and positivity identities of §54 uses only the decomposition of $P$ and the positive reference on its support. The identity for $1-s$ follows by expanding the square, and $s>0$ follows from a positive diagonal term. For the Rényi bound choose the interpolation input $f_i=m_i^{\theta/2}/Z_\alpha^{1/\alpha}$ of unit $\ell^\alpha(p)$ norm as in §54. On the right boundary the continued coefficient of $S_i$ has modulus $m_i^{(\alpha-2)/2}/\sqrt{Z_\alpha}$. Taking the absolute values in the full Gram sum bounds the squared Hilbert–Schmidt norm by $s_\alpha$. The row-mass square identity applied to weights $m_i^{(\alpha-2)/2}$ shows $s_\alpha\le1$. The left boundary of the dual pairing still has bound one. Three lines gives $s_\alpha^{\theta/2}$ at $\theta$, and raising to $\alpha$ proves the inequality since $\alpha\theta/2=\alpha-1$.

For the entropy bound and equality use the single scalar function
$$
f(z)=\operatorname{Tr}\!\left[P^{z/2}Q^{-z/4}
  \Big(\sum_i p_i m_i^{-z/2}A_i\Big)Q^{-z/4}\right].
$$
All powers of $P$ are on $H=\operatorname{supp}P$ and extended by zero, including $P^0$. The function is entire and bounded on the closed strip. It has $f(0)=1$. On the left boundary $P^{z/2}$ has operator norm one, and the trace-norm triangle bound after removing the outside unitary factors is one. On the right boundary $\|P^{(1+iy)/2}\|_2=1$, and the full Gram bound on the other factor is $\sqrt{s}$. Thus $|f(z)|\le s^{\operatorname{Re}z/2}$. At zero the two $Q$ derivatives add to $-\operatorname{Tr}P\log Q/2$ by cyclicity. Every $A_i$ is supported on $H$, so the scalar derivatives give $-\sum_i p_i\log m_i/2$. The $P$ derivative supplies $\operatorname{Tr}P\log P/2$. Hence $f'(0)=-\mathcal L/2$, and the real one-sided modulus derivative gives $\mathcal L\ge-\log s$.

If $\mathcal L=-\log s$, the analytic function $h(z)=s^{-z/2}f(z)$ has $h(0)=1$, $h'(0)=0$, and modulus at most one on the strip. A first nonconstant Taylor term $a z^k$ for $k\ge2$ would have positive real part on some ray in the open right half-plane, violating the modulus bound close to zero. Thus $h$ is identically one. At $z=1$ equality in Hilbert–Schmidt Cauchy–Schwarz yields $\sum_i S_i/\sqrt{m_i}=\sqrt{s}\sqrt P$. The support of that positive sum is also $\operatorname{supp}(\sum_i S_i)=Q^{-1/4}H$, so $H$ reduces $Q$. On $H$ the operator $U_y=Q^{-iy/4} P^{iy/2}Q^{-iy/4}|_H$ is unitary. The identity $f(iy)=s^{iy/2}$ expresses that scalar as a convex combination of $m_i^{-iy/2}\operatorname{Tr}(A_i U_y)$ of modulus at most one. Every summand therefore equals $s^{iy/2}$. Equality in the unitary trace bound forces $U_y$ to act by $(s m_i)^{iy/2}$ on $\operatorname{supp}A_i$. Indeed the diagonal expectations on all positive-weight eigenvectors of $A_i$ must attain that same unit modulus, so the vectors are eigenvectors of $U_y$.

Differentiation at $y=0$ now shows that $\log(P|_H)-\log(Q|_H)$ acts by $\log(s m_i)$ on $\operatorname{supp}A_i$. This difference commutes with each $A_i$ and hence with $P|_H$. It follows that $P,Q$ commute. On each preparation support the commuting likelihood is then $s m_i$, whose expectation is $m_i$, forcing $s=1$. Conversely if $P,Q$ commute and each $A_i$ is supported in one likelihood eigenspace, then $\operatorname{Tr}A_i\log K=\log m_i$ on that positive eigenspace. Summing gives $\mathcal L=0$ and hence $s=1$.

For the faithful common-preparation graph criterion, $s=1$ is equivalent to componentwise constant $m_i$ by the square identity. Supports of distinct components of the $S_i$ are orthogonal because zero trace product for positive operators implies orthogonal ranges. These spaces span $\operatorname{supp}Q$ and reduce $Q$, since $Q^{1/2}=\sum_i(q_i/p_i)S_i$. They also reduce $P$ and each $A_i$. In a component $C$ of constant value $m_C$, cyclicity gives $\operatorname{Tr}Q_C K_C=q_Cm_C=p_C$ and $\operatorname{Tr}P_C K_C=p_Cm_C$, where $p_C,q_C$ are the component masses. The normalized block states have order-two sandwiched divergence zero. For normalized $X,Y$, the Hilbert–Schmidt pairing of $Y^{-1/4}XY^{-1/4}$ with $\sqrt Y$ is one, and equality of both norms at one forces $X=Y$. Thus $P_C=(p_C/q_C)Q_C$, giving the eigenspace condition already proved. In the independent-reference setting noncommuting $P,Q$ still imply $\mathcal L>0$, even if $s=1$.

## 57. A measured Rényi remainder for arbitrary finite channels

**Theorem 57.1 (Measured remainder for the source likelihood state).** Let $\Phi$ be a finite CPTP map and let the input densities satisfy $\operatorname{supp}\tau\subseteq S=\operatorname{supp}\sigma$. Set $P=\Phi(\tau)$, $Q=\Phi(\sigma)$, $K=Q^{-1/2}P Q^{-1/2}$ on $\operatorname{supp}Q$, and $M=\Phi^*(K)$ on $S$ using the channel restricted to the reference supports. Put
$$
m=\operatorname{Tr}\tau M,\qquad
\chi=\sqrt{\tau}M\sqrt{\tau}/m.
$$
Then $m>0$, $\chi$ is a state faithful on $\operatorname{supp}\tau$, and
$$
\begin{aligned}
D(P\Vert Q)+D^{\mathrm{meas}}(\tau\Vert\chi)&\le D_2^*(P\Vert Q),\\
D_\alpha^*(P\Vert Q)+D_{2-\alpha}^{\mathrm{meas}}(\tau\Vert\chi)&\le D_2^*(P\Vert Q)
\qquad(1<\alpha<2).
\end{aligned}
$$
The measured divergences are suprema over the classical laws of finite POVMs. If $V$ is a Stinespring isometry for the restricted channel and $L=K\otimes I$, equality in the first line holds exactly when $[P,Q]=0$, $[\tau,M]=0$, and $(LV-VM)\sqrt{\tau}=0$.

Proof. Restricting to the reference supports preserves trace because every positive input supported in $S$ is dominated by a multiple of $\sigma$. Every ensemble $\tau=\sum_i p_i\tau_i$ pushes forward to an ensemble of $P$, so the proof of §54 with independent reference $Q$ applies with $m_i=\operatorname{Tr}\tau_i M>0$ for $p_i>0$. Also $m=\operatorname{Tr}P K$ and $\log m=D_2^*(P\Vert Q)$. Any unit vector in $\operatorname{supp}\tau$ can occur as a pure state with positive weight in an ensemble of $\tau$. Its positive likelihood implies that the compression of $M$ to $\operatorname{supp}\tau$ is positive definite, giving the assertion about $\chi$.

For a POVM $(E_i)$ on $\operatorname{supp}\tau$, use the ensemble obtained by normalizing $\sqrt{\tau}E_i\sqrt{\tau}$ with weights $p_i=\operatorname{Tr}\tau E_i$. If $r_i=\operatorname{Tr}\chi E_i$, cyclicity gives $m_i=m r_i/p_i$ at positive weights. Consequently the logarithmic ensemble inequality becomes $D(P\Vert Q)+D(p\Vert r)\le\log m$, and the Rényi estimate uses
$$
\sum_i p_i m_i^{\alpha-1}=m^{\alpha-1}\sum_i p_i^{2-\alpha}r_i^{\alpha-1}.
$$
The classical Rényi denominator at order $2-\alpha$ is $1-\alpha$, so taking the supremum over POVMs in each case proves the two assertions.

For the order-one equality use the fact that the measured supremum is attained. The classical variational formula and log Jensen bound each measurement's divergence by the supremum of $\operatorname{Tr}\tau\log H-\log\operatorname{Tr}\chi H$ over positive definite $H$ on $\operatorname{supp}\tau$. The spectral measurement of $H$ gives the reverse comparison. With $\operatorname{Tr}\chi H=1$ the positive semidefinite closure is compact, since $\chi$ is faithful there. As any eigenvalue tends to zero, $\operatorname{Tr}\tau\log H$ tends to minus infinity since $\tau$ is faithful there and the other eigenvalues stay bounded. A positive maximizer exists and its spectral measurement attains the supremum.

For a maximizing POVM, equality in the logarithmic inequality is equivalent by Theorem 56.1 to $[P,Q]=0$ and every pushed state $\Phi(\tau_i)$ lying in a single likelihood eigenspace of value $m_i$. Testing the complementary eigenspace projection against $V\tau_i V^\dagger$ gives $LVv=m_i Vv$ for every $v\in\operatorname{supp}\tau_i$. Then $M v=m_i v$ on each such support. Summing the input blocks yields $[\tau,M]=0$ and the stated intertwining on $\operatorname{supp}\tau$. Conversely the three conditions let us take a common eigenbasis of $\tau,M$ whose positive-weight source vectors map by $V$ into the corresponding eigenspaces of $L$. The resulting spectral measurement has an ensemble attaining the equality of Theorem 56.1, so the measured bound is an equality.

## 58. Fidelity for source–likelihood commutation

**Theorem 58.1 (Sharp ordinary Petz fidelity under source–likelihood commutation).** In the setting of Theorem 57.1 suppose $[\tau,M]=0$. Write $R=\sqrt{\sigma}M\sqrt{\sigma}$ for the actual ordinary Petz return and $\Delta=D(\tau\Vert\sigma)-D(P\Vert Q)$. For the root fidelity and full trace norm,
$$
F(\tau,R)\ge e^{-\Delta/2},\qquad
\|\tau-R\|_1^2\le4(1-e^{-\Delta}).
$$
This applies in particular when the source support lies in one eigenspace of $M$, including a deterministic measurement outcome of a measure-and-prepare channel. The coefficient four is optimal even in that case with rank-two output reference and $[P,Q]\ne0$. For $N$ copies the equal-prior Helstrom advantage is at most $\tfrac12\sqrt{1-e^{-N\Delta}}$. For each finite $\lambda\ge0$ the same deterministic physical class attains the limiting bound along sequences with $N\Delta\to\lambda$.

Proof. Let $u_i$ be common eigenvectors with positive source eigenvalues $p_i$ and likelihoods $m_i>0$. Applying the ensemble estimate from §57 to this eigenbasis gives $D(P\Vert Q)\le\sum_i p_i\log m_i=\operatorname{Tr}\tau\log M$. In this case measuring the common eigenbasis of $\tau,\chi$ also gives $D^{\mathrm{meas}}(\tau\Vert\chi)=\log m-\operatorname{Tr}\tau\log M$ by classical data processing for any other POVM.

The factorization of $R$ by $\sqrt{\sigma}\sqrt M$ gives $F(\tau,R)=\|\sqrt{\tau}\sqrt{\sigma}\sqrt M\|_1$. The trace norm is at least the real trace. Let $(v_j,b_j)$ be the reference eigenvectors and positive eigenvalues on $S$. Cycling $\sqrt M$ next to $\sqrt{\tau}$ gives real trace $\sum_{ij}w_{ij}\sqrt{m_i b_j/p_i}$ for the probability weights $w_{ij}=p_i|\langle u_i,v_j\rangle|^2$. Scalar exponential Jensen bounds this below by
$$
\exp\!\left(\tfrac12[\operatorname{Tr}\tau\log M-D(\tau\Vert\sigma)]\right)\ge e^{-\Delta/2}.
$$
Fuchs–van de Graaf and multiplicativity of fidelity give the trace and many-copy bounds. For a deterministic source outcome, positivity of the effects makes the outcome effect the identity on the source support and the other effects zero there. Therefore $M$ is constant there.

To verify sharpness take the source $\tau=|1\rangle\langle1|$ of a binary projective qubit measurement. For $x\downarrow0$ let $\sigma$ have eigenvalues $1-x^4,x^4$ and dominant eigenvector $(\sqrt{1-x^6},x^3)$ in the ordered basis $(|0\rangle,|1\rangle)$. Orthogonal output preparations give $q=\langle1,\sigma 1\rangle=x^4(1+x^2-2x^6)$, $M=|1\rangle\langle1|/q$ and a pure return proportional to $\sqrt{\sigma}|1\rangle$. The two spectral values give
$$
\begin{aligned}
\Delta&=\log(1+x^2-2x^6)+x^6\log\!\left(\frac{x^4}{1-x^4}\right)\sim x^2,\\
F(\tau,R)^2&=\frac{(\sqrt{1-x^4}\,x^6+x^2(1-x^6))^2}{q}
 =1-x^2+O(x^4).
\end{aligned}
$$
The exact pure-state trace distance then gives the limiting coefficient four and, when $N\Delta\to\lambda$, the exact pure-state tensor advantage tends to $\tfrac12\sqrt{1-e^{-\lambda}}$.

For noncommuting outputs keep the deterministic source preparation fixed and rotate the other pure preparation by a small nonzero angle in the output qubit. The reference mixture remains faithful and has a nonzero off-diagonal in the source eigenbasis. The input multiplier remains diagonal in the same measurement basis, so the deterministic source still lies in a likelihood eigenspace. At each fixed $x$ the loss and return are continuous at zero angle. Choose the angle so that the loss change and the one-copy trace-norm change are both at most $x^3$. The squared trace-norm quotient retains the same limit since the unperturbed trace norm is asymptotic to $2x$. The tensor difference is bounded in trace norm by $Nx^3$ by telescoping, which tends to zero for bounded $N\Delta$.

**Corollary 58.2 (Faithful-input matrix-log correction).** If $\tau$ is faithful on $S$ and $\dim S\le2$, then $M$ is positive definite and
$$
\|\tau-R\|_1^2\le L_\star
\big[\Delta+D_{\mathrm{BS}}(\tau\Vert\chi)-D^{\mathrm{meas}}(\tau\Vert\chi)\big].
$$

Proof. Faithfulness gives $\tau\ge c\sigma$ for some $c>0$ and thus $M\ge cI_S$. The Belavkin–Staszewski divergence satisfies $D_{\mathrm{BS}}(\tau\Vert\chi)=\log m-\operatorname{Tr}\tau\log M$ because $\sqrt{\tau}\chi^{-1}\sqrt{\tau}=m M^{-1}$. By the measured order-one bound, $D(\tau\Vert\sigma)-\operatorname{Tr}\tau\log M$ is at most the bracket. The normalized homogeneous inequality of Theorem 48.1 applied to $\log\sigma,\log M$ gives the result.

## Sources and scope for §§56–58

The two proof sources are *petz-cq-gram-strict-remainder-proof.txt*, SHA-256 `9b3c5b590d8cd217057f4e35a9c8794a30d353a4415483d84524c61533e111d3`, and *petz-likelihood-commutation-measured-remainder-proof.txt*, SHA-256 `536a6fcbfb2117c2db081a008afc224a1d32519891b120cf2092af47c2c12598`. The independent sshx audit `petz-cq-strict-and-measured-01a1da1d-20261130`, attempt 1, approved the exact current files including the measured Rényi and equality additions. The proof of full Gram-bound saturation and the explicit deterministic sharpness calculation are also in that audit. The deterministic family uses the pure qubit endpoint in §49. The fidelity conversion uses Fuchs–van de Graaf. [Fuchs–van de Graaf](https://arxiv.org/abs/quant-ph/9712042v2)

The measured remainder compares the ordinary output Rényi budget with the source likelihood state $\chi$. The fidelity estimate concerns the actual ordinary return $R$ and uses source–likelihood commutation. The general recovery bounds and counterexample scope are as described in §§54–55. Formal coverage is outstanding. [Berta–Lemm–Wilde](https://arxiv.org/abs/1412.4067v3) · [Bhattacharya](https://arxiv.org/abs/2309.02074v4)

## 追加锚（本行以下为增补区）

## 59. Complementary quantum Rényi bounds for the ordinary Petz likelihood

**Theorem 59.1 (Quantum Rényi bound at complementary orders).** Retain the finite CPTP map and supported input states of Theorem 57.1. Write $P=\Phi(\tau)$, $Q=\Phi(\sigma)$, $K=Q^{-1/2}PQ^{-1/2}$, $M=\Phi^*(K)$, and $m=\operatorname{Tr}\tau M=\operatorname{Tr}PK$. Let $H=\operatorname{supp}P$, $J:H\hookrightarrow\operatorname{supp}Q$ be the inclusion, and $B=J^\dagger Q^{-1/2}J$ where $J^\dagger$ denotes the Hilbert-space adjoint. Define

$$
T=\sqrt P\,B\sqrt P\ \text{on }H,\qquad
\omega=T^2/m,\qquad
\chi=\sqrt\tau M\sqrt\tau/m.
$$

The states $\omega$ and $\chi$ have the supports of $P$ and $\tau$, respectively. Put $\beta=2-\alpha$. The bounds are

$$
D_\alpha^*(P\Vert Q)+D_\beta^{\mathrm{Petz}}(\tau\Vert\chi)
 \le D_2^*(P\Vert Q)=\log m,\qquad \tfrac12\le\alpha\le 2,
$$

$$
D_\alpha^{\mathrm{Petz}}(P\Vert Q)+D_\beta^{\mathrm{Petz}}(\tau\Vert\chi)
 \le\log m,\qquad \tfrac12\le\alpha\le\tfrac32.
$$

Here $D^*$ is the sandwiched divergence and $D^{\mathrm{Petz}}$ is the ordinary Petz divergence, whose trace is $\operatorname{Tr}X^\beta Y^{1-\beta}$ at order $\beta$. Both use Umegaki relative entropy at order one. At $\alpha=2$ the first bound is equality, with $D_0^{\mathrm{Petz}}$ given by the support formula. In expressions on $H$, $P$ denotes its positive restriction $P_H$. All $Q$ powers are taken on $\operatorname{supp}Q$ before any compression to $H$. The ordinary return for the trace and fidelity applications is still $R=\sqrt\sigma M\sqrt\sigma$.

**Proof.** The supported original channel maps operators on $\operatorname{supp}\tau$ into operators on $H$. Each Kraus image of $\operatorname{supp}\tau$ lies in $H$ because the corresponding positive summand of $P$ has support in $H$. Use its ordinary Petz map anchored at the source $\tau$,

$$
\Psi(X)=\sqrt\tau\,\Phi^*(P_H^{-1/2}XP_H^{-1/2})\sqrt\tau.
$$

Here $P_H$ is the restriction of $P$ to $H$ and the argument of $\Phi^*$ is extended by zero off $H$. The trace is $\operatorname{Tr}P_H P_H^{-1/2}XP_H^{-1/2}=\operatorname{Tr}X$, so $\Psi$ is CPTP between the stated supports. Direct substitution gives $\Psi(P)=\tau$ and $\Psi(\omega)=\chi$, using $P_H^{-1/2}T^2P_H^{-1/2}=J^\dagger KJ$ and the restricted channel. Also $\operatorname{Tr}_H T^2=m>0$, and $T$ is positive definite on $H$. Thus $\omega\ge cP$ on $H$ for some $c>0$, and $\chi\ge c\tau$ on $\operatorname{supp}\tau$. Petz data processing at every complementary order $0<\beta\le 3/2$ bounds the source divergence by $D_\beta^{\mathrm{Petz}}(P\Vert\omega)$. Conversely, the channel inequality implies the output-only version by taking $\Phi=\mathrm{id}$, for which $\chi=\omega$.

For $\alpha\ne1$ put $C_\alpha=\operatorname{Tr}_H P^\beta T^{2(\alpha-1)}$ and write $Z_\alpha$ for the chosen output Rényi trace. The output-only deficit is

$$
\log m-D_\alpha^{\mathrm{out}}(P\Vert Q)-D_\beta^{\mathrm{Petz}}(P\Vert\omega)
=\frac{\log C_\alpha-\log Z_\alpha}{\alpha-1}.
$$

For $1<\alpha<2$, set $d=\alpha-1$ and $\theta=2d/\alpha\in(0,1)$. Passing from $XX^\dagger$ to $X^\dagger X$ in the sandwiched trace gives $Z_\alpha=\operatorname{Tr}_H(\sqrt P\,J^\dagger(Q^{-1/2})^\theta J\sqrt P)^\alpha$. Concave-power compression bounds the matrix inside the power above by $\sqrt P B^\theta\sqrt P=P\#_\theta T$, the weighted geometric mean on $H$. Ordered eigenvalue monotonicity gives the corresponding trace bound. The two-variable Ando–Hiai log-majorization and its log-Euclidean limit bound $\operatorname{Tr}_H(P\#_\theta T)^\alpha$ by $\operatorname{Tr}_H\exp(\beta\log P+2d\log T)$, since $\alpha(1-\theta)=\beta$ and $\alpha\theta=2d$. Golden–Thompson bounds the latter by $C_\alpha$. The result at order one follows by continuity on the fixed supports. [Hiai v3, Eqs. (5.2) and (5.8)](https://arxiv.org/pdf/2402.16067v3)

For the Petz output on the symmetric interval, use the Bebiano–Lemos–da Providência weighted comparison for positive matrices $A,E$, with $s>0$ and $0<r\le1$,

$$
\operatorname{Tr}A^{s+r}E^r
\le \operatorname{Tr}A^s(\sqrt A E\sqrt A)^r.
$$

For $\tfrac12\le\alpha<1$, take $d=1-\alpha$, $r=2d$, $A=P|_H$, $E=T^{-1}$, and $s=\alpha$. Since $\sqrt P T^{-1}\sqrt P=B^{-1}$ on $H$, the comparison gives $C_\alpha\le\operatorname{Tr}_H P^\alpha B^{-r}$. The operator-convex power $x^{-r}$ gives $B^{-r}\le J^\dagger Q^dJ$, so $C_\alpha\le Z_\alpha$. This includes $r=1$ by inverse compression.

For $1<\alpha\le\tfrac32$, take $d=\alpha-1$, $r=2d$, $A=P|_H$, $E=B$, and $s=\beta$. Concave-power compression gives $J^\dagger Q^{-d}J\le B^r$, and the weighted comparison gives $\operatorname{Tr}_H P^\alpha B^r\le C_\alpha$. Thus $Z_\alpha\le C_\alpha$. These trace orders have the required signs in the displayed deficit. The Araki–Lieb–Thirring comparison $D_\alpha^*\le D_\alpha^{\mathrm{Petz}}$ extends the sandwiched bound over the lower half, including $\alpha=\tfrac12$. Its order-two endpoint follows from $\operatorname{Tr}(Q^{-1/4}PQ^{-1/4})^2=m$ and $D_0^{\mathrm{Petz}}(\tau\Vert\chi)=-\log\operatorname{Tr}\Pi_\tau\chi=0$. [Liu–Cheng v2, Eq. (4) and Theorem 4](https://arxiv.org/pdf/2507.05242v2) · [Hiai–Mosonyi v4, Proposition 3.12](https://arxiv.org/pdf/1604.03089v4)

**Theorem 59.2 (Exact order-one residual and equality).** In Theorem 59.1 the residual is

$$
\begin{aligned}
\log m-D(P\Vert Q)-D(\tau\Vert\chi)
={}&2\big[D_{\rm BS}(P\Vert\sqrt Q)-D(P\Vert\sqrt Q)\big]\\
 &+D(P\Vert\omega)-D(\tau\Vert\chi).
\end{aligned}
$$

Both contributions are nonnegative. Let $V$ be a Stinespring isometry for $\Phi$ and $L=K\otimes I$. At order one equality holds exactly when

$$
[P,Q]=0,\qquad [\tau,M]=0,\qquad (LV-VM)\sqrt\tau=0.
$$

These conditions also characterize equality in the sandwiched-output bound for $1<\alpha<2$ and at $\alpha=\tfrac12$.

**Proof.** On $H$, $\log\omega=2\log T-\log m$. In the Belavkin–Staszewski convention $D_{\rm BS}(P\Vert\sqrt Q)=\operatorname{Tr}_H P\log T$ and $D(P\Vert\sqrt Q)=\operatorname{Tr}P\log P-\tfrac12\operatorname{Tr}P\log Q$. Expanding yields the identity. The first contribution is nonnegative and is zero exactly when $P$ and $Q$ commute, by the strict comparison for a supported positive pair. This applies to singular $P$ and the positive reference $\sqrt Q$ on its support. The second contribution is the loss under $\Psi$. [Hiai–Mosonyi v4, Theorem 4.3 and Example 4.4](https://arxiv.org/pdf/1604.03089v4)

Equality in that loss gives a channel recovering $P$ and $\omega$ from $\tau$ and $\chi$. Applying data processing in both directions for the swapped pair gives equality with reference $P$. The ordinary Petz map of $\Psi$ at $P$ is the original restricted forward channel, as follows from the adjoint formula for $\Psi$ and $\Psi(P)=\tau$. Hence equality implies $\Phi(\chi)=\omega$. This identity suffices by data processing in both directions.

Under $[P,Q]=0$ we have $m\operatorname{Tr}K\omega=\operatorname{Tr}PK^2$. If $\Phi(\chi)=\omega$, then

$$
\begin{aligned}
0&=\operatorname{Tr}PK^2-\operatorname{Tr}M\sqrt\tau M\sqrt\tau\\
 &=\|(LV-VM)\sqrt\tau\|_{\rm HS}^2
       +\tfrac12\|[\sqrt\tau,M]\|_{\rm HS}^2 .
\end{aligned}
$$

The first squared norm is $\operatorname{Tr}\tau(\Phi^*(K^2)-M^2)$ and the second term accounts for the remaining trace difference. The zero commutators with $\tau$ and its square root are equivalent. Conversely take a common eigenbasis $u_i$ of $\tau,M$, with positive source weights $p_i$ and likelihood eigenvalues $m_i$. The Stinespring condition places each $A_i=\Phi(|u_i\rangle\langle u_i|)$ in the $m_i$ eigenspace of $K$. Thus $\Phi(\chi)=\sum_i p_i m_i A_i/m=KP/m=\omega$.

For $1<\alpha<2$, the sandwiched output comparison is strict if $P,Q$ do not commute. When $H$ fails to reduce $Q^{-1/2}$, a strict direction in the concave-power compression follows from the resolvent integral and Schur complement. Congruence by $\sqrt P$ on $H$ and the positive trace power then give strictness. When $H$ reduces $Q^{-1/2}$, noncommutation forces $[P,T]\ne0$ there, and Golden–Thompson for the two logarithms is strict. At $\alpha=\tfrac12$, inverse compression and trace-norm duality give

$$
\operatorname{Tr}_H P^{3/2}T^{-1}
=\operatorname{Tr}_H\sqrt P\,B^{-1}
\le\operatorname{Tr}\sqrt P\sqrt Q
\le F(P,Q),\qquad F(P,Q)=\|\sqrt P\sqrt Q\|_1.
$$

The final equality requires the product of the square roots to be positive semidefinite, by the equality case of trace-norm duality with the identity. This implies commutation. Commutation makes the output trace steps exact at these orders. Equality in the complementary Petz data processing is equivalent to reversibility for the pair, by the equality theorem for the powers with $0<\beta<1$ or $\beta=3/2$. Swapping the recovered pair and using the ordinary Petz equality theorem with reference $P$ again gives $\Phi(\chi)=\omega$. The three conditions are therefore necessary and sufficient in the stated Rényi regimes. [Hiai–Mosonyi v4, Theorem 3.18](https://arxiv.org/pdf/1604.03089v4)

**Theorem 59.3 (Sharp comparison intervals).** The sandwiched-output bound fails at every fixed $0<\alpha<\tfrac12$ and the Petz-output bound also fails there. The Petz-output bound fails at every fixed $\tfrac32<\alpha<2$. Each failure occurs on a qubit identity channel with faithful states.

**Proof.** Below one half fix faithful $Q$ with off-diagonal entry $b\ne0$ in $B=Q^{-1/2}$ in the chosen basis and take $P_\varepsilon=\operatorname{diag}(1-\varepsilon,\varepsilon)$. For $T_\varepsilon=\sqrt{P_\varepsilon}B\sqrt{P_\varepsilon}$ its smaller eigenvalue satisfies $\lambda_\varepsilon\le\varepsilon B_{22}$ by the Rayleigh quotient. The corresponding unit eigenvector $v_\varepsilon$ has $|v_{\varepsilon,2}|\to1$. The first eigenvector equation gives $|v_{\varepsilon,1}|^2/\varepsilon\to|b|^2/B_{11}^2$ since $(1-\varepsilon)B_{11}-\lambda_\varepsilon\to B_{11}>0$. Put $r=2(1-\alpha)>1$. The contribution of this eigenvector to $C_\alpha=\operatorname{Tr}P_\varepsilon^{2-\alpha}T_\varepsilon^{-r}$ is at least a positive constant times $\varepsilon^{1-r}$. It diverges while the sandwiched trace stays bounded by $\operatorname{Tr}Q^{1-\alpha}$, using $P_\varepsilon\le I$. The deficit formula therefore gives the failure and the larger Petz output divergence inherits it.

Above three halves put $r=2(\alpha-1)>1$. For the pure state $P=|v\rangle\langle v|$ with $v$ outside the eigenspaces of faithful $Q$, the Petz output comparison would require $\langle v,B^rv\rangle\le\langle v,Bv\rangle^r$. The spectral measure of $B$ in $v$ has at least two points, so strict scalar Jensen gives the reverse inequality. The violation persists for faithful $P$ close to this pure state by continuity of the positive powers at fixed $Q$. In both constructions the identity channel has $\chi=\omega$, so the violations are for the stated channel bounds.

## Sources and scope for §59

The independent Codex CLI review of the measured remainder, `petz-cq-strict-and-measured-01a1da1d-20261130`, attempt 1, derived the unmeasured order-one bound and the supported auxiliary map that initiated this extension. The separate review `petz-complementary-quantum-renyi-01a1da1d-20261130`, attempt 1, approved §§1–4 of the ordinary proof `petz-complementary-quantum-renyi-proof.txt` with the prefix digest `752bbbc6cf0e13cdb3008db83f52e0180760d25b9c5e8116a9e2c6761cb92875`. Review `petz-complementary-renyi-sharp-range-01a1da1d-20261130`, attempt 1, approved §§5–6 against the full digest `99f8f8d0db342bff91efba6e3d2c5d2d70fa401edabd0c1b0e8ed959f55b73c5`.

GPT Pro task `2ad26d58-e691-413c-a2e6-818f1f89a7c8` located the weighted trace comparison for §§5–6 of the proof. Po-Chieh Liu and Hao-Chung Cheng give the comparison in *On Araki-Type Trace Inequalities*, v2, Eq. (4) and Theorem 4. The log-majorization in Eq. (4) is due to N. Bebiano, R. Lemos, and J. da Providência, *Inequalities for quantum relative entropy*, Linear Algebra and its Applications 401 (2005), 159–172. [Liu–Cheng v2](https://arxiv.org/pdf/2507.05242v2)

The unrestricted output-rank coefficients $C(2)$ and $C(3)$ remain open. Formal coverage and bibliographic priority remain outstanding.

## 追加锚（本行以下为增补区）

## 60. Sharp complementary entropy stability and likelihood estimation

Theorem 59.2 identifies when the order-one complementary remainder vanishes. The same actual likelihood gives a decision problem. An observer receives the conditional input preparation associated with a spectral outcome of the output likelihood and estimates its centered numerical score. The minimum squared error measures both the Stinespring defect and the spectral defect of the input likelihood.

**Theorem 60.1 (Likelihood estimation and exact collective risk).** Let $\Phi$ be any finite-dimensional CPTP channel and $\tau,\sigma$ be states with $\operatorname{supp}\tau\subseteq S=\operatorname{supp}\sigma$. Restrict the input to $S$ and the output to $\operatorname{supp}Q$, where $P=\Phi(\tau)$ and $Q=\Phi(\sigma)$. Let $K=Q^{-1/2}PQ^{-1/2}$, $M=\Phi^*(K)$, $m=\operatorname{Tr}PK=\operatorname{Tr}\tau M$, $\chi=\sqrt\tau M\sqrt\tau/m$, and $h=\|K\|_\infty$. Take a Stinespring isometry $V$ of the restricted channel and put $L=K\otimes I$. In an orthonormal eigenbasis of $\tau$ on all of $S$, with eigenvalues $\lambda_i$, set

$$
E=\|(LV-VM)\sqrt\tau\|_{\rm HS}^2+
\sum_{\lambda_i+\lambda_j>0}\frac{(\lambda_i-\lambda_j)^2}{2(\lambda_i+\lambda_j)}|M_{ij}|^2.
$$

For each spectral projection $F_i$ of $K$ with eigenvalue $k_i$, set $p_i=\operatorname{Tr}PF_i$. Keep the labels with $p_i>0$ and put $A_i=\sqrt\tau\,\Phi^*(F_i)\sqrt\tau/p_i$ and $x_i=k_i/m-1$. On $N\ge1$ independent uses of this ensemble, the minimum mean squared error for estimating the sum of the $N$ scores with any joint POVM is $NE/m^2$. Measuring the same one-copy observable on each preparation and summing its numerical outcomes attains the joint minimum.

**Proof.** Every Kraus image of $S$ is contained in $\operatorname{supp}Q$ because $\sigma$ is faithful on $S$ and each positive Kraus summand of $Q$ has support in $\operatorname{supp}Q$. Thus the restriction is CPTP. The numerator defining $A_i$ has trace $p_i$, and it vanishes when $p_i=0$ by positivity. Consequently $\sum_i p_i A_i=\tau$, $\sum_i p_i(k_i/m) A_i=\chi$ and $\sum_i p_i x_i=0$. The state $\chi$ is faithful on $\operatorname{supp}\tau$ by Theorem 59.1. Zero likelihood labels with positive prior still define valid preparations for this risk.

For a general ensemble $\{u_i,A_i\}$ with real scores $y_i$, define $\rho=\sum_i u_i A_i$, $B=\sum_i u_i y_i A_i$ and $C=\sum_i u_i y_i^2$. Restrict to $\operatorname{supp}\rho$. A POVM $G$ with prediction $a$ has operator moments $H=\int a\,dG$ and $H_2=\int a^2\,dG$. Clipping predictions to the score interval can only decrease the error, so bounded moments suffice even for general outcome spaces. The positive block matrix obtained by integrating $\binom{1}{a}(1,a)\otimes dG$ gives $H_2\ge H^2$ by Schur complement. The risk is $C-2\operatorname{Tr}BH+\operatorname{Tr}\rho H_2$. Its minimum is attained by measuring the self-adjoint solution $H_\rho$ of $(\rho H_\rho+H_\rho\rho)/2=B$. Indeed,

$$
C-2\operatorname{Tr}BH+\operatorname{Tr}\rho H^2
=C-\operatorname{Tr}BH_\rho+\operatorname{Tr}\rho(H-H_\rho)^2,
$$

and the spectral measurement of $H_\rho$ has $H_2=H_\rho^2$. The symmetric logarithmic derivative (SLD) quadratic form $\mathcal I_{\rm SLD,\rho}(B)=\operatorname{Tr}BH_\rho$ has entry weights $2/(a+b)$ for eigenvalues $a,b>0$ of $\rho$.

At the given prior write $B=\chi-\tau=\sqrt\tau(M/m-I)\sqrt\tau$ and $C=\operatorname{Tr}PK^2/m^2-1$. For $U=M/m-I$, the difference between $\operatorname{Tr}\tau U^2$ and the SLD form has weight

$$
\frac{\lambda_i+\lambda_j}{2}-\frac{2\lambda_i\lambda_j}{\lambda_i+\lambda_j}
=\frac{(\lambda_i-\lambda_j)^2}{2(\lambda_i+\lambda_j)}
$$

on $|U_{ij}|^2$ for each pair with positive denominator. Here $\operatorname{Tr}\tau U^2=\operatorname{Tr}\tau M^2/m^2-1$. When one eigenvalue is zero, only the SLD term vanishes. For $\lambda_i>0$ and $\lambda_j=0$ the two ordered entries contribute $\lambda_i|M_{ij}|^2$ to $E$. The other trace difference is $\operatorname{Tr}PK^2-\operatorname{Tr}\tau M^2=\|(LV-VM)\sqrt\tau\|_{\rm HS}^2$ by $V^\dagger LV=M$ and $V^\dagger V=I$. This proves the one-copy minimum $E/m^2$.

For the product ensemble and the sum of scores, the second moment is $NC$ by centering. Its first moment is $B_N=\sum_{j=1}^N\tau^{\otimes(j-1)}\otimes B\otimes\tau^{\otimes(N-j)}$. Substitution in the Sylvester equation on $(\operatorname{supp}\tau)^{\otimes N}$ gives $H_N=\sum_{j=1}^N I^{\otimes(j-1)}\otimes H_\tau\otimes I^{\otimes(N-j)}$. Since $\operatorname{Tr}B=\operatorname{Tr}\tau H_\tau=0$, all cross terms in $\operatorname{Tr}B_N H_N$ vanish. The joint minimum is $N(C-\operatorname{Tr}BH_\tau)$. The local spectral measurements with summed predictions measure $H_N$ with its required second moment.

**Theorem 60.2 (Sharp complementary entropy stability for commuting outputs).** With the hypotheses and definitions of Theorem 60.1, assume $[P,Q]=0$. For the Umegaki complementary remainder $\delta=\log m-D(P\Vert Q)-D(\tau\Vert\chi)$,

$$
\delta\ \ge\ \frac{E}{3h^2}\ \ge\
\frac{\|(LV-VM)\sqrt\tau\|_{\rm HS}^2+\tfrac12\|[\sqrt\tau,M]\|_{\rm HS}^2}{3h^2}.
$$

This holds for singular $\tau$ and singular $P$ on their reference supports. The coefficient $1/3$ on $E/h^2$ is optimal for actual channels.

**Proof.** Under commutation, $k_i$ is the scalar likelihood ratio on the corresponding output eigenspace. In particular $p_i>0$ implies $k_i>0$ and the largest likelihood $h$ has positive prior weight. Set $w_i=p_i k_i/m$ on the retained labels. Then $D(p\Vert w)=\log m-D(P\Vert Q)$, and $\delta=D(p\Vert w)-D(\tau\Vert\chi)$ is the loss of relative entropy under the common preparation $i\mapsto A_i$.

Put $B=\chi-\tau$ and, for $0\le s\le1$, set $p_i(s)=p_i(1+s x_i)$, $\tau_s=\tau+sB=\sum_i p_i(s)A_i$ and $y_i(s)=x_i/(1+s x_i)$. All probabilities and states are faithful on their fixed supports. For $g(s)=\sum_i p_i(s)\log p_i(s)-\operatorname{Tr}\tau_s\log\tau_s$, the endpoint Bregman identity gives $D(p\Vert w)-D(\tau\Vert\chi)=g(0)-g(1)+g'(1)=\int_0^1 s g''(s)\,ds$. Differentiating the logarithm by the resolvent integral gives $g''(s)=C_s-\mathcal I_{\rm BKM,\tau_s}(B)$, where $C_s=\sum_i p_i(s)y_i(s)^2$ and $\mathcal I_{\rm BKM}$ is the Bogoliubov–Kubo–Mori quadratic form.

For positive eigenvalues $a,b$ of $\tau_s$, the BKM, SLD and symmetrized right logarithmic derivative (RLD) entry weights are $(\log a-\log b)/(a-b)$, $2/(a+b)$ and $(a+b)/(2ab)$, with continuous diagonal values. Multiplying by $(a+b)/2$ and putting $u=(a-b)/(a+b)$ gives $\operatorname{atanh}(u)/u$, $1$ and $(1-u^2)^{-1}$. The scalar identity $\operatorname{atanh}(u)/u=\int_0^1(1-u^2v^2)^{-1}\,dv$ holds also at zero by continuity. Convexity of $z\mapsto(1-u^2z)^{-1}$ on $[0,1]$ bounds it by the secant between its endpoints. Evaluating that secant at $z=v^2$ and integrating gives

$$
\mathcal I_{\rm BKM,\tau_s}(B)
\le\tfrac23\mathcal I_{\rm SLD,\tau_s}(B)+\tfrac13\mathcal I_{\rm RLD,\tau_s}(B).
$$

Also $\sum_i p_i(s)\binom{1}{y_i(s)}(1,y_i(s))\otimes A_i\ge0$. Its upper-left block is $\tau_s$ and its off-diagonal block is $B$. The Schur complement and trace give $C_s\ge\operatorname{Tr}B\tau_s^{-1}B=\mathcal I_{\rm RLD,\tau_s}(B)$. Therefore $g''(s)\ge(2/3)R(s)$, where $R(s)=C_s-\mathcal I_{\rm SLD,\tau_s}(B)$ is the minimum squared error for the prior and scores at $s$ by Theorem 60.1's estimation argument.

Clip any prediction to the range of the scores at $s$. Inverting the increasing tilt map writes the prediction as $y/(1+s y)$ with $x_{\min}\le y\le x_{\max}$. Its reweighted squared error satisfies

$$
(1+s x_i)\left(\frac{y}{1+s y}-\frac{x_i}{1+s x_i}\right)^2
=\frac{(y-x_i)^2}{(1+s y)^2(1+s x_i)}
\ge\frac{(y-x_i)^2}{(1+s x_{\max})^3}.
$$

The same measurement and predictions $y$ are admissible at zero tilt, so $R(s)\ge R(0)/(1+s x_{\max})^3$. Now $\int_0^1 s/(1+s x_{\max})^3\,ds=1/[2(1+x_{\max})^2]$ and $1+x_{\max}=h/m$. Using $m^2R(0)=E$ proves the bound. The commutator estimate follows entrywise from $(\lambda_i-\lambda_j)^2/(\lambda_i+\lambda_j)\ge(\sqrt{\lambda_i}-\sqrt{\lambda_j})^2$. On independent copies $K$ and $\chi$ tensorize, and $\log m$ and the two entropies add. In particular the one-copy bound controls the per-copy minimum risk in the collective decision of Theorem 60.1.

For sharpness use the computational projective measurement on a qubit with

$$
\tau=\tfrac12\begin{pmatrix}1&b\\ b&1\end{pmatrix},\qquad
\sigma=\tfrac12\operatorname{diag}(1-\varepsilon,1+\varepsilon),\qquad 0<b,\varepsilon<1.
$$

Here $p=(1/2,1/2)$, $K=\operatorname{diag}((1-\varepsilon)^{-1},(1+\varepsilon)^{-1})$, $m=(1-\varepsilon^2)^{-1}$, $h=(1-\varepsilon)^{-1}$ and the scores are $\pm\varepsilon$. The adjoint preserves products of diagonal output matrices, so the Stinespring defect is zero. In the eigenbasis of $\tau$, $B$ has zero diagonal and off-diagonal entries $\varepsilon\sqrt{1-b^2}/2$ up to a basis sign. The SLD formula gives $R(0)=\varepsilon^2 b^2$ and $E/h^2=\varepsilon^2 b^2/(1+\varepsilon)^2$. At fixed $b$, the spectral floor of $\tau_s$ is positive uniformly in $s$ for sufficiently small $\varepsilon$. Thus $g''(s)/\varepsilon^2$ converges uniformly to $1-(1-b^2)\operatorname{atanh}(b)/b$ by the classical and BKM coefficients above. Integrating gives the limit of $\delta/\varepsilon^2$ as one half of that expression. Dividing by $b^2$ and taking $b\downarrow0$ gives $1/3$ by $\operatorname{atanh}(b)/b=1+b^2/3+O(b^4)$.

**Theorem 60.3 (Output Gibbs correction).** For arbitrary outputs as in Theorem 60.1, define the nonnegative correction

$$
\Gamma=D(P\Vert Q)-\operatorname{Tr}P\log K
$$

with $\Gamma=+\infty$ when $\operatorname{Tr}P\Pi_{\ker K}>0$. When $\Gamma$ is finite, the spectral preparation satisfies

$$
\delta+\Gamma=D(p\Vert w)-D(\tau\Vert\chi)
\ge\frac{E}{3h_p^2},\qquad
w_i=p_i k_i/m,\qquad h_p=\max_{p_i>0} k_i\le h.
$$

If $P$ is faithful on $\operatorname{supp}Q$, set $Z_0=\operatorname{Tr}\exp(\log Q+\log K)$ and $G=\exp(\log Q+\log K)/Z_0$. Then $\Gamma=D(P\Vert G)-\log Z_0$, and $\Gamma$ is strictly positive for noncommuting $P,Q$. For commuting outputs $\Gamma=0$.

**Proof.** Measure $P$ and $Q$ with the spectral projections $F_i$ of $K$. With the full lists of outcomes, put $q_i=\operatorname{Tr}QF_i$ and $r_i=k_i q_i$. The normalization $\sum_i r_i=\operatorname{Tr}QK=1$ follows from the actual likelihood. For finite $\Gamma$, data processing gives

$$
\Gamma\ge D(p\Vert q)-\sum_{p_i>0}p_i\log k_i=D(p\Vert r)\ge0.
$$

When $P$ assigns positive weight to zero likelihood, $D(p\Vert w)=+\infty$ and $\delta$ stays finite by the support identities of Theorem 59.1. In the finite case, the classical log identity gives the equality, and the curvature and tilt argument of Theorem 60.2 works with the largest retained likelihood $h_p$. For faithful $P$ the Gibbs identity follows by expanding $\log G$. Golden–Thompson gives $Z_0\le\operatorname{Tr}QK=1$, strictly if $\log Q,\log K$ fail to commute. This is equivalent to $[P,Q]\ne0$ since $P=\sqrt Q K\sqrt Q$. For commuting outputs the scalar likelihood identity gives $\Gamma=0$ including the case of singular $P$.

**Theorem 60.4 (Faithful qubit obstruction).** There are actual finite channels with faithful noncommuting qubit outputs, fixed $h$ and fixed positive smallest likelihood eigenvalue, for which $\delta\to0$ while both summands of $E$ have strictly positive limits. The true ordinary Petz entropy loss $\Delta=D(\tau\Vert\sigma)-D(P\Vert Q)$ is positive at each member. Hence no positive universal coefficient on $E/h^2$ bounds $\delta$ below without output commutation. Also $\Gamma/\delta$ is unbounded on this family.

**Proof.** Fix $0<c,t<1$, take $0<q<1/2$, and put $v=\sqrt{q(1-q)}$. Let $X$ be the Pauli flip and $Z=\operatorname{diag}(1,-1)$. Use

$$
\sigma=\operatorname{diag}(1-q,q),\qquad
\tau=\sigma+t v X,\qquad
\Phi(Y)=\tfrac{1+c}{2}Y+\tfrac{1-c}{2} ZYZ .
$$

The map is self-adjoint and CPTP, and $Q=\sigma$, $P=\sigma+ct v X$. The determinants of $\sigma,\tau,P$ are $v^2$, $(1-t^2)v^2$ and $(1-c^2t^2)v^2$, respectively. The distinct diagonal entries of $Q$ and nonzero off-diagonal entry of $P$ imply $[P,Q]\ne0$. Direct substitution gives $K=I+ct X$, $M=I+c^2t X$, $h=1+ct$ and $m=1+2c^2t^2 v$. Theorem 59.2 and nonnegativity of both Umegaki entropies in $\delta$ give $0<\delta\le\log m\to0$.

The Stinespring term is $(c^2-c^4)t^2$ because $\Phi^*(K^2)-M^2=(c^2-c^4)t^2 I$. The Pauli direction of $2\tau-I=2tv X+(1-2q)Z$ has length $d=\sqrt{(1-2q)^2+4t^2 v^2}$. Removing the component of $X$ parallel to that unit direction gives $|M_{+-}|^2=c^4t^2[1-(2tv/d)^2]$ in the $\tau$ eigenbasis. Since its eigenvalues sum to one, the two off-diagonal weights sum to $d^2$. Thus the spectral term is $c^4t^2(1-2q)^2$, and $E=c^2t^2-4c^4t^2v^2$. The output likelihood measurement has probabilities $1/2\pm ct v$ and scores $(1\pm ct)/m-1$. The corresponding input preparations have optimum risk $E/m^2\to c^2t^2$ and sum risk $NE/m^2$ by Theorem 60.1.

Write $\mu_r=(1-\sqrt{1-4(1-r^2)q(1-q)})/2$ for the smaller eigenvalue of $\sigma+r v X$ and $H_{\rm bin}$ for binary entropy. Since the diagonal entries of both states agree with those of $\sigma$, the ordinary loss is

$$
\Delta=H_{\rm bin}(\mu_{ct})-H_{\rm bin}(\mu_t)
=t^2(1-c^2)q\log(1/q)+O(q)>0.
$$

Here $\mu_{ct}>\mu_t$ in $(0,1/2)$ gives strict positivity and $\mu_r=(1-r^2)q+O(q^2)$ gives the expansion. The ordinary return is $R=\sqrt\sigma M\sqrt\sigma=\sigma+c^2t v X$ and $\|\tau-R\|_1^2=4t^2(1-c^2)^2v^2$ using the unhalved trace norm. Its ratio to $\Delta$ is asymptotic to $4(1-c^2)/\log(1/q)$. In fact the ratio is strictly below $2(1-c^2)$ because the negative derivative of $S(\sigma+r v X)$ with respect to $r$ is $4rv^2\operatorname{atanh}(d_r)/d_r>4rv^2$ for $r>0$, with $d_r=1-2\mu_r$. Integration from $ct$ to $t$ gives $\Delta>2t^2(1-c^2)v^2$.

Finally $D(P\Vert Q)=S(Q)-S(P)\to0$, whereas

$$
\operatorname{Tr}P\log K
=\tfrac12\log(1-c^2t^2)+ct v\log\frac{1+ct}{1-ct}.
$$

Therefore $\Gamma\to-\tfrac12\log(1-c^2t^2)>0$ on this family.

**Corollary 60.5 (Obstruction at prescribed positive loss).** For every $\Delta_0>0$, the obstruction in Theorem 60.4 occurs with ordinary entropy loss identically $\Delta_0$, faithful inputs and qubit outputs of retained reference rank two. Along this family the actual squared trace-norm return score divided by $\Delta_0$ tends to $(1-e^{-2\Delta_0})/\Delta_0<2$.

**Proof.** For sufficiently small $q$, the loss $\Delta_q$ of the dephasing family is less than $\Delta_0$. Tensor the input with a classical qubit and use the product channel $\Phi\otimes\operatorname{Tr}$. On the ancillary input take source $\tau_0=I/2$ and reference $\sigma_0(q)=\operatorname{diag}(z_q,1-z_q)$ with

$$
z_q=\frac{1+\sqrt{1-\exp[-2(\Delta_0-\Delta_q)]}}2.
$$

Both are faithful and $D(\tau_0\Vert\sigma_0(q))=-\tfrac12\log[4z_q(1-z_q)]=\Delta_0-\Delta_q$. By additivity the full ordinary loss is $\Delta_0$. The retained output states are $P,Q$ from Theorem 60.4. The adjoint likelihood becomes $M\otimes I$, and $\chi$ becomes $\chi\otimes\tau_0$. Hence $h$, $m$ and $\delta$ retain their original values. The preparations are $A_i\otimes\tau_0$. Every POVM on them has the same outcome law as a POVM on $A_i$ obtained by conjugating the effects by $I\otimes\sqrt{\tau_0}$ and tracing out the ancilla. Conversely, a POVM on $A_i$ extends by the ancillary identity. The risk and thus $E$ are unchanged by Theorem 60.1.

The ordinary return is $R_q\otimes\sigma_0(q)$ by the reference-anchored Petz formula. Both $\tau_q$ and $R_q$ converge to $|0\rangle\langle0|$. The limiting trace norm is therefore $\|\tau_0-\sigma_0(0)\|_1=\sqrt{1-e^{-2\Delta_0}}$, where $\sigma_0(0)$ denotes the limit of the ancillary references. Squaring and dividing by $\Delta_0$ gives the claimed limit by continuity.

## Sources and scope for §60

The independent Codex CLI audit `petz-complementary-entropy-sld-risk-01a1da1d-20261130`, attempt 1, approved *petz-complementary-entropy-sld-risk-proof.txt*, SHA-256 `4358498409833992b8e7c0defeb8e3033674329d6bd5bc0cec95124f1b853f3f`. It also supplied the integral secant argument and the spectral-measurement proof of the correction sign. The decision step uses the Bayesian squared-error estimator of Personick. The metric coefficients belong to the BKM and quantum Fisher metric framework. The targeted predecessor search located these ingredients and the unquantified bound in §59. Bibliographic priority remains open. [Personick](https://doi.org/10.1109/TIT.1971.1054643) · [Lesniewski–Ruskai](https://arxiv.org/abs/math-ph/9808016) · [Petz–Sudár](https://arxiv.org/abs/quant-ph/0102132)

Independent audit `petz-complementary-qubit-obstruction-01a1da1d-20261130`, attempt 1, approved *petz-complementary-entropy-noncommuting-qubit-obstruction.txt*, SHA-256 `ac7f6b5e715e6d559b777bfb917068fcfd8ac817940004d16c9c8937af09bd42`. The Gibbs representation and prescribed-loss construction use *petz-complementary-entropy-output-gibbs-correction.txt*, SHA-256 `92a59b0a603ea990d1461db4e94239756e82b1da5046f92f57717ff1a5f22709`.

The qubit obstruction concerns the auxiliary complementary remainder. The score of the true ordinary return stays below the strict-excess regime throughout the dephasing family and along the small-$q$ tail of the fixed-loss extension. The unrestricted coefficients $C(2)$ and $C(3)$ and strict-excess environment compression remain open.

## 追加锚（本行以下为增补区）

## 61. Actual normal likelihood and Araki squared risk

Let $M$ be the source von Neumann algebra, $N$ the retained algebra, and $\Psi:N\to M$ the Heisenberg map of the actual channel. Assume $\Psi$ is normal unital completely positive and $\tau,\sigma$ are normal source states. Put $P=\tau\circ\Psi$, $Q=\sigma\circ\Psi$ and $e=\operatorname{supp}Q$. Assume $\operatorname{supp}P\le e$ and, on all of $eNe$, assume
$$
P(A)=Q(K^{1/2} A K^{1/2}),\qquad 0\le K\le h e,\qquad K\in(eNe)_Q .
$$

Here $(eNe)_Q$ is the fixed-point algebra of the modular group of the faithful restriction of $Q$. In the abelian case $K$ is the actual Radon–Nikodym likelihood. The states on the retained corner are denoted by the same letters. Write $E_K$ for the spectral measure on that corner, $m=P(K)=Q(K^2)>0$ and $H=h/m$. In standard form for $M$ let $\xi_\tau$ denote the natural cone vector and $J$ the modular conjugation. Define the source experiment and its tilt by
$$
\begin{aligned}
\mu_B(A)&=\langle\xi_\tau,A\,J\Psi(E_K(B))J\xi_\tau\rangle,
& p(B)&=\mu_B(1)=P(E_K(B)),\\
a(k)&=k/m,\quad x(k)=a(k)-1,
&\chi&=\int a\,d\mu .
\end{aligned}
$$

For a source POVM $G$ with a real prediction, the joint law of label $k$ and prediction $u$ has rectangle masses $\mu_B(G(C))$. Arbitrary POVM outcomes followed by measurable predictions give such laws by pushforward. All risks below use this joint law and the actual source effects.

**Theorem 61.1 (Bounded normal likelihood and sharp Araki risk).** Let $R$ be the infimum of $\mathbb E[(u-x)^2]$ over all source POVMs and predictions in the experiment above. Then
$$
\delta_A:=\log m-D_A(P\Vert Q)-D_A(\tau\Vert\chi)\ \ge\ \frac{R}{3H^2}.
$$

The entropies are finite. The source algebra is arbitrary, and $P$ may be singular on the retained reference support. The coefficient $1/3$ is optimal even with faithful source and retained states on type III factors.

**Proof.** The commutant factor in $\mu_B$ is positive, so $\mu_B$ is normal and positive. For disjoint events the norm of any positive tail sum is its scalar mass. Normality therefore gives countable additivity in predual norm. The deficit $D=1-\Psi(e)$ is positive with $\tau(D)=\sigma(D)=0$, so $JD J\xi_\tau=0$ by $J\xi_\tau=\xi_\tau$. Hence $\mu_{\mathbb R}=\tau$. The normal UCP unitization $\Psi_e(A)=\Psi(A)+Q(A)D$ on $eNe$ gives the same retained states and the same vector actions on all these effects. We have $p(K=0)=0$, $\int a\,dp=1$ and $\chi$ is a normal state.

Let $S=W^*(K)\subset eNe$ have unit $e$. The modular group of $Q$ fixes $S$ pointwise. Takesaki supplies a $Q$-preserving normal conditional expectation $E:eNe\to S$. Bimodularity gives $P\circ E=P$. Araki data processing for $E$ and the inclusion gives $D_A(P\Vert Q)=D(P|_S\Vert Q|_S)$. Restriction to the full reference-support corner preserves the original entropy as well. To see this, compression and the map $U\mapsto U+\omega(U)(1-e)$, with any normal state $\omega$ on the corner, are normal UCP maps inducing both the original and the restricted pair from each other. On $S$ the density is $K$. Thus
$$
D(p\Vert ap)=\int-\log a\,dp=\log m-\int K\log K\,dQ=\log m-D_A(P\Vert Q).
$$

Finiteness follows from boundedness of $K$ and continuity of $k\log k$ at zero. The normal preparation map $M\to L^\infty(p)$ sends $A$ to the scalar Radon–Nikodym derivative of $\mu_{(\cdot)}(A)$ with respect to $p$. Positivity follows for $A\ge0$, normality follows by testing against $L^1(p)$, and its abelian range gives complete positivity. It sends the two priors to $\tau$ and $\chi$ in the predual, so data processing also bounds $D_A(\tau\Vert\chi)$ by $D(p\Vert ap)$.

We prove the risk estimate for any positive predual-valued measure of total state $\tau$ and mass $p$, with $0<a\le H$ almost everywhere, $\int a\,dp=1$ and $D(p\Vert ap)<\infty$. For a bounded target $x$, clip predictions to the interval containing its values. The first two operator moments of a POVM satisfy $T_2\ge T^2$ by positivity of the integrated $2\times 2$ moment matrix with upper-left entry $1$. The spectral measure of $T$ attains $T_2=T^2$. Writing $B_x=\int x\,d\mu$ and $C_x=\int x^2\,dp$ gives the exact variational formula
$$
R=\inf_{-1\le T\le H-1}\{C_x+\tau(T^2)-2B_x(T)\},\qquad x=a-1.
$$

Scalar endpoints in operator inequalities denote multiples of the unit. On increasing unital subalgebras generating $M$, the restricted risks decrease to $R$. Indeed Kaplansky density approximates any clipped observable strongly by observables in the same interval in the generating union, after affine rescaling to self-adjoint contractions. Their squares also converge strongly on the bounded interval, and both functionals are normal. Each approximant belongs to one subalgebra and all subsequent ones. When the interval is a singleton, the formula and convergence hold directly. In particular for local matrix algebras in a normal spin or CAR representation generating $M$, the restricted risks decrease to $R$ and the restricted entropies increase to the full Araki entropy by Hiai's Theorem 4.1(v).

First use finitely many labels with $p_i>0$, $a_i>0$, preparations $\rho_i=\mu_i/p_i$ and $x_i=a_i-1$. Suppose the algebra has a finite faithful normal trace $\operatorname{tr}$ and the densities of $\tau,\chi$ are bounded and bounded below. The densities $A_i$ of $\rho_i$ are bounded by domination by $\tau/p_i$. Put
$$
p_i(t)=p_i(1+t x_i),\quad A(t)=\sum_i p_i(t) A_i,\quad
B=A'(t),\quad y_i(t)=\frac{x_i}{1+t x_i},\quad C(t)=\sum_i p_i(t)y_i(t)^2 .
$$

The relative modular operator of two invertible bounded trace densities $D_0,D_1$ on the tracial standard Hilbert space is $L_{D_1}R_{D_0^{-1}}$. The two commuting multipliers give $D_A(D_0\Vert D_1)=\operatorname{tr}D_0(\log D_0-\log D_1)$. The affine path has a uniform positive floor. In the defining entropy derivative for $g(t)=\sum_i p_i(t)\log p_i(t)-\operatorname{tr}A(t)\log A(t)$, the norm derivative of $\log A(t)$ is $\int_0^\infty(A(t)+s)^{-1}B(A(t)+s)^{-1}\,ds$ by the resolvent identity and the floor. Traciality and $\int_0^\infty A(A+s)^{-2}\,ds=1$ yield $(\operatorname{tr}A\log A)'=\operatorname{tr}B(\log A+1)$. Consequently
$$
g''(t)=C(t)-\mathcal I_{\mathrm{BKM},A(t)}(B),\qquad
D(p\Vert ap)-D_A(\tau\Vert\chi)=\int_0^1 t\,g''(t)\,dt .
$$

Joint functional calculus for $L_A,R_A$ on $L^2(M,\operatorname{tr})$ gives the BKM kernel $(\log\lambda-\log\nu)/(\lambda-\nu)$, with its continuous diagonal value. The secant inequality in Theorem 60.2 bounds it by one third of $(1/\lambda+1/\nu)/2$ plus two thirds of $2/(\lambda+\nu)$. The first form is $\operatorname{tr}B A^{-1}B$, bounded by $C(t)$ by the Schur complement of the positive block moment matrix of the $p_i(t) A_i$ with scores $y_i(t)$. For the second form let $T=2\int_0^\infty e^{-sA}B e^{-sA}\,ds$, which is norm convergent and solves $(AT+TA)/2=B$. This form is $\operatorname{tr}BT$. Completing the square gives excess observable risk $\operatorname{tr}A(U-T)^2$ over $C(t)-\operatorname{tr}BT$, which the spectral POVM of $T$ attains. The operator-moment inequality handles all POVMs. Thus $g''(t)\ge 2R(t)/3$ for the tilted risk with scores $y_i(t)$ and weights $p_i(t)$.

To compare risks, clip a prediction at time $t$ to the tilted score interval and write it as $y/(1+t y)$ using the increasing inverse change of variable. Then
$$
(1+t x_i)\left(\frac{y}{1+t y}-\frac{x_i}{1+t x_i}\right)^2
=\frac{(y-x_i)^2}{(1+t y)^2(1+t x_i)}
\ \ge\ \frac{(y-x_i)^2}{(1+t(H-1))^3}.
$$

Prediction $y$ with the same POVM is an admissible zero-time strategy. Hence $R(t)\ge R/(1+t(H-1))^3$. Integration uses $\int_0^1 t(1+t(H-1))^{-3}\,dt=1/(2H^2)$.

For the general source, first compress the experiment to $s=\operatorname{supp}\tau$. All its positive functionals are supported there by domination by $\tau$, and $\chi$ has this support because $a>0$ almost everywhere. The two normal UCP corner maps described above preserve the entropy. Compression of POVMs and extension by one fixed decision on $1-s$ preserve the risk. If the faithful corner is finite it admits a faithful normal finite trace, by composing the center-valued trace with a faithful normal state on the center. With $e_n=1_{[1/n,n]}(D_\tau)$ for the density in that trace, the common-unit algebras $e_n M e_n\oplus\mathbb C(s-e_n)$ increase and generate the corner. The restricted $\tau$ has density $e_nD_\tau e_n$ on the first summand and the strictly positive scalar $\tau(s-e_n)/\operatorname{tr}(s-e_n)$ on a nonzero second summand. Finite label comparison $\min_i a_i\,\tau\le\chi\le\max_i a_i\,\tau$ gives both density bounds for the restricted $\chi$. Apply the tracial estimate there. Hiai's Theorem 4.1(v) gives convergence of the entropies of the fixed pair, and the observable formula gives convergence of the risks.

For an arbitrary faithful source corner, form the Haagerup–Junge–Xu crossed product by the discrete dyadic subgroup $\bigcup_n 2^{-n}\mathbb Z$ acting by the modular group of $\tau$. Its inclusion $i$ and zero-Fourier-coefficient normal conditional expectation $E_0$ satisfy $E_0\circ i=\mathrm{id}$. Lift each preparation by composition with this same $E_0$. In particular the lifted pair is $\tau\circ E_0,\chi\circ E_0$. Normal data processing in both directions gives exact entropy equality, and $E_0$ sends crossed-product POVMs to source POVMs with the same joint laws. Inclusion sends source POVMs back with the same laws. The reduction gives finite common-unit subalgebras increasing to a generating union, with the lifted $\tau$ faithful. Apply the finite-algebra result to restrictions and use the same entropy and risk limits. This proves the estimate with finite labels on arbitrary source algebras.

For general labels push $\mu$ forward by $a$. On finite partitions of $[0,H]$ of mesh $\eta_n\to0$ replace $a$ by the positive conditional mean $a_n$ on positive-mass cells. The tilted states $\chi_n=\int a_n\,d\mu$ converge in predual norm since $\|\chi_n-\chi\|\le\int|a_n-a|\,dp\le\eta_n$. Jensen and Fatou applied after adding $\log H$ give $D(p\Vert a_n p)\to D(p\Vert ap)$. The clipped risk changes by at most $2H\eta_n$, uniformly over POVMs. Weak predual lower semicontinuity of $D_A$ from Hiai's Theorem 4.1(i) gives $D_A(\tau\Vert\chi)\le\liminf_n D_A(\tau\Vert\chi_n)$, which passes the upper bound on the quantum entropy and proves the estimate.

For sharpness take the faithful qubit family of Theorem 60.2 and computational dephasing, with both source and retained algebras $M_2\overline\otimes F$ for a type III factor $F$ carrying a faithful normal state $\nu$. Use dephasing tensored with the identity, an actual normal expectation. Tensor both input states with $\nu$. The output $Q$ is faithful, the same qubit $K$ tensored with $1$ is in its centralizer, and product standard form gives the qubit preparations and $\chi$ tensored with $\nu$. Inclusion of the matrix factor and the normal slice by $\nu$ preserve the paired entropies by data processing and the POVM laws in both directions. The risk is $\varepsilon^2 b^2$, $H=1+\varepsilon$, and the limiting ratio of $\delta_A$ to $R/H^2$ is $1/3$ by Theorem 60.2. All source and retained states in this family have full support.

**Theorem 61.2 (Exact collective risk for normal bounded targets).** For any such normal source experiment and bounded real target $x$, the optimal squared risk for the sum of $n$ independent targets in the spatial product experiment is $nR$ over all collective POVMs. A local spectral measurement on each copy followed by addition attains this value.

**Proof.** The same operator-moment formula holds with the interval of $x$. The interval of observables is ultraweakly compact, and
$$
\tau(T^2)=\sup_{Y=Y^*\in M}\{\tau(TY+YT)-\tau(Y^2)\}
$$

is ultraweakly lower semicontinuous. Its linear term is normal, so a minimizer exists. Spectral clipping proves it minimizes over all bounded self-adjoint observables. Center $x$ by its prior mean and shift each prediction accordingly. Writing $B_x$ and $C_x$ for the centered first functional and second scalar moment, the Euler equation is $\tau(TU+UT)/2=B_x(U)$ for all self-adjoint $U$. In particular $\tau(T)=B_x(1)=0$. Independence gives second moment $nC_x$ and first functional $\sum_j\tau^{\otimes(j-1)}\otimes B_x\otimes\tau^{\otimes(n-j)}$. The sum of the $n$ commuting local copies of $T$ satisfies the Euler equation on elementary tensors and hence everywhere by normality. Its excess quadratic cost for a competing observable is the expectation of the squared difference. The centered cross terms vanish, so the attained minimum is $nR$. The joint spectral measure of the local copies and addition realize the sum observable, and the normal POVM moment argument supplies the same lower bound for every collective measurement.

## Sources and scope for §61

The arbitrary-source proof uses *petz-complementary-araki-haagerup-reduction-proof.txt* (SHA-256 `251c4e11074bf3f98a451ab49664ea08e906bcf764e3287553bd5394706775a1`), *petz-complementary-entropy-type-iii-centralizer-transfer.txt* (SHA-256 `14836acd0e5546ae41ed7bf5c5ac4c26281272939bcc1864c0d2ace3e36fcde8`), and the normal decision and exhaustion arguments in *petz-complementary-entropy-hyperfinite-araki-risk-proof.txt* (SHA-256 `35ef7da64dd9422ab63e1d35f0ae0f2bf64c2444b6b03c7af601393ad124ed2b`). Independent Codex CLI audit *petz-haagerup-araki-risk-01a1da1d-20261130*, attempt 1, approved these together and checked the §60 dependency. The preliminary audit *petz-complementary-araki-risk-01a1da1d-20261130*, attempt 1, approved the bounded normal and product claims and the finite addendum at claim level, and recorded two expository comments. The local application states the precise entropy and risk limits above. On the faithful retained corner, every spectral interval bounded away from zero with nonzero projection $f$ has positive source mass $P(f)=Q(Kf)>0$, so the positive spectral ceiling is also the essential ceiling under the source label law.

Fumio Hiai, *Quantum $f$-divergences in von Neumann algebras I. Standard $f$-divergences*, arXiv:1805.02050v1, Examples 2.5 and 3.6 identify the abelian formula and the standard divergence for $u\log u$ with Araki entropy. Theorem 4.1(i), (iv), (v) supplies weak predual lower semicontinuity, data processing under normal unital Schwarz maps, and convergence on increasing generating subalgebras. [Hiai, arXiv:1805.02050v1](https://arxiv.org/pdf/1805.02050v1)

Uffe Haagerup, Marius Junge and Quanhua Xu, *A reduction method for noncommutative $L_p$-spaces and applications*, arXiv:0806.3635v2, equations (1.8)–(1.9) give the zero-coefficient expectation and faithful lifted state. Theorem 2.1(i)–(ii) supplies the increasing finite algebras with dense union. Their finite-subalgebra expectations in part (iii) preserve the lifted source state used to construct the reduction. The proof above uses restrictions to those algebras for the pair's entropy and risk limits. [Haagerup–Junge–Xu, arXiv:0806.3635v2](https://arxiv.org/pdf/0806.3635v2)

Masamichi Takesaki, *Conditional expectations in von Neumann algebras*, J. Funct. Anal. 9 (1972), 306–321, supplies the faithful normal state-preserving expectation onto the modular-invariant retained likelihood algebra. The review checked the faithful-state formulation in Hiai, *Concise lectures on selected topics of von Neumann algebras*, arXiv:2004.02383v1, Theorems 6.5–6.6, and the corresponding criterion in Haagerup–Junge–Xu §6.1. [Takesaki](https://doi.org/10.1016/0022-1236(72)90004-3) · [Hiai, arXiv:2004.02383v1](https://arxiv.org/pdf/2004.02383v1)

The results concern the complementary source tilt under the retained centralizer hypothesis. Unrestricted noncommuting type III ordinary recovery and formal coverage remain open.

## 追加锚（本行以下为增补区）

## 62. Unbounded normal likelihood and clipped squared risk

**Theorem 62.1 (Clipped risk and exact likelihood retrieval).** Let $\mu$ be a positive normal source-functional measure on a von Neumann algebra, with total state $\tau$ and prior $p$. Let $a>0$ almost everywhere with $\int a\,dp=1$ and $D(p\Vert ap)<\infty$. Keep the original tilt $\chi=\int a\,d\mu$. For every cap $A>0$ let $R_A$ be the minimum squared risk for $\min(a,A)$ over all source POVMs. Then
$$
D(p\Vert ap)-D_A(\tau\Vert\chi)
\ \ge\ \frac{R_A}{3A^2}+\frac{2R_A^{3/2}}{9A^3}.
$$

The leading coefficient $1/3$ is optimal, including for genuinely unbounded likelihoods. Equality in the bound with just $R_A/(3A^2)$ at any fixed cap holds exactly when the entropy gap is zero. The latter is equivalent to a single source measurement retrieving the exact label $a$ almost surely under the joint law of $p$ and under its reweighting by $a$. A spectral measurement of a bounded source observable followed by a measurable decoder suffices.

For the actual normal channel of §61 this applies to a positive likelihood $K$ affiliated with the centralizer on the full retained reference support, with $P$ its normal tilt, $Q(K)=1$ and $m=P(K)=Q(K^2)<\infty$. In this case $a=K/m$ and the left side is $\log m-D_A(P\Vert Q)-D_A(\tau\Vert\chi)$. This includes abelian retained likelihoods. The source measure uses the actual bounded spectral projections of $K$, and $\chi$ is the predual norm integral of the original $K/m$. The cap applies only to the prediction target. Theorem 61.2 gives the exact collective risk $nR_A$ for sums of independent clipped targets.

**Proof.** In the finite-label regular tracial step of Theorem 61.1 let $x_i=a_i-1$, $d=A-1$ and $F_t(x)=x/(1+tx)$ for $t\in[0,1]$. Given any prediction $u$ at time $t$, clip it to $[F_t(\ell),F_t(d)]$ with $\ell=\min_i\min(x_i,d)$ and invert $F_t$ to obtain $y\in[\ell,d]$. Put $z=\min(x_i,d)$, $s=|z-y|$ and $L=1+td$. If $u>F_t(d)$ and $x_i\ge d$, then $s=0$. In the other cases projecting to this interval lowers loss. The weighted error at the projected prediction is
$$
\frac{(x_i-y)^2}{(1+ty)^2(1+tx_i)} .
$$

For $x_i\ge d$, the function $(w-y)^2/(1+tw)$ is nondecreasing on $[d,\infty)$, since its derivative is $(w-y)(2+t(w+y))/(1+tw)^2\ge0$. The cost is therefore at least $s^2/[(1+ty)^2(1+tz)]$ whenever $s>0$. Since at least one factor in that denominator is at most $L-ts$ and the other two are at most $L$, the original weighted cost is at least $s^2/L^3+ts^3/L^4$ by $(1-v)^{-1}\ge1+v$ for $0\le v<1$. This also holds when $s=0$. Averaging under the original prior and the same POVM gives $\mathbb E[s^2]\ge R_A$, and $\mathbb E[s^3]\ge(\mathbb E[s^2])^{3/2}$. Take the tilted infimum, then integrate the curvature estimate $g''(t)\ge 2R(t)/3$ against $t$. The integrals of $t/L^3$ and $t^2/L^4$ on $[0,1]$ are $1/(2A^2)$ and $1/(3A^3)$, also for $0<A\le1$. This proves the inequality in the regular tracial case. The corner and Haagerup–Junge–Xu restrictions of Theorem 61.1 pass the bound since the clipped target is bounded and both powers of the risk are continuous.

For general labels push the measure forward by $a$. Use dyadic cells of mesh $2^{-n}$ up to $2^n$ together with a single tail cell, and take the conditional means $a_n$. They converge almost everywhere and in $L^1(p)$, with $L^1$ error at most $2^{-n}+2\int_{a>2^n} a\,dp$. Thus $\chi_n=\int a_n\,d\mu$ converges in predual norm to the original $\chi$. Jensen and Fatou for $-\log r+r-1$, using the mean-one identity, give convergence of $D(p\Vert a_n p)$. For fixed $A$, the clipped targets agree on the tail once $2^n>A$ and differ elsewhere by at most $2^{-n}$. Restrict predictions to $[0,A]$ to get uniform convergence of squared risks over every POVM. Lower semicontinuity of $D_A$ passes the bounds on the gap.

For retrieval, zero gap forces zero risk for every cap. The compact observable minimization of Theorem 61.2 attains each bounded risk by a spectral POVM. With $f(r)=r/(1+r)$, apply $f$ to the perfect clipped prediction. The error for $f(a)$ is at most $1-f(A)$ pointwise, which makes its infimum risk zero. Compactness again gives one spectral POVM attaining zero risk for $f(a)$. The endpoints $0,1$ have zero outcome probability. Decode on $(0,1)$ by $u\mapsto u/(1-u)$, with any fixed finite positive value at the endpoints. The same readout holds under both joint laws by absolute continuity. Conversely, a perfect readout has marginal laws equal to the pushforwards of $p,ap$ by $a$. Their relative entropy is $D(p\Vert ap)$ since the density ratio at label $a$ is $a$. The normal measurement map and the normal preparation map give the two data processing bounds. The extra positive term in the risk bound implies that equality with the leading term at any one cap forces zero risk at that cap and zero gap.

For the physical likelihood, define the tilt of $Q$ by the increasing limit on positive elements of $P_n=Q((K\wedge n)^{1/2}(\cdot)(K\wedge n)^{1/2})$. The centralizer identity gives $P_n=Q((K\wedge n)(\cdot))$, so the functionals converge to $P$ in predual norm with error $Q(K-K\wedge n)$. The spectral algebra $W^*(K)$ is pointwise modular fixed, and its $Q$-preserving normal conditional expectation also preserves each $P_n$ by bimodularity, hence $P$. Retained support compression and the effect construction work as in §61. On $W^*(K)$ the negative part of $K\log K$ is bounded, and its positive part is bounded by $K^2$. Both retained entropy and scalar entropy are finite, and data processing in both directions yields the asserted physical formula.

For sharpness take the cap equal to the largest normalized likelihood in the qubit family of Theorem 60.2. To obtain genuinely unbounded $K$, adjoin a perfectly readable countable diagonal branch with the same fixed positive block weights for $P$ and $Q$. For example within this branch take $Q_j=(7/8)8^{-j}$ and $P_j=(3/4)4^{-j}$ for $j\ge0$, yielding unbounded $K_j=(6/7)2^j$ and finite $Q(K^2)$. Choose the cap to be the largest qubit likelihood divided by the global $m$. Both the entropy gap and $R_A/A^2$ acquire the same qubit block weight. For entropy this follows by cancelling the classical block-weight contributions between the scalar and prepared pairs. For risk it follows by measuring the branch and by the common rescaling of the qubit target and cap. The qubit ratio still tends to $1/3$.

## Sources and scope for §62

Independent Codex CLI audit *petz-araki-unbounded-clipped-risk-01a1da1d-20261130*, attempt 1, approved *petz-araki-unbounded-likelihood-clipped-risk.txt*, SHA-256 `e38a1f6c545f6603892f14330f48763fb51d8a2b6a795a29226e2170ade1ce2a`. The audit supplied the $R_A^{3/2}$ term and the consequent equality criterion at a fixed cap. Formal coverage remains open.

## 追加锚（本行以下为增补区）

## 63. Physical infinite variance and co-infinite entropy

**Proposition 63.1 (Finite complementary entropy and infinite quadratic risk).** There is an actual normal projective experiment with faithful reference and unbounded likelihood for which $m<\infty$ and complementary Araki entropy is finite and positive, while every real prediction of the unclipped likelihood has infinite squared risk. For the normalized likelihood $a=K/m$, the optimal clipped risk satisfies $R_A=[c^2/\zeta(3)]\log A+O(1)$ as $A\to\infty$, with $c=\zeta(3)/\zeta(2)$.

**Proof.** On $\ell^2(\mathbb N_{\ge1})$ measure the standard coordinate projections. Take $P_j=j^{-3}/\zeta(3)$, $Q_j=j^{-4}/\zeta(4)$, $v=\sum_j\sqrt{P_j}\,e_j$, $\tau=|v\rangle\langle v|$ and $\sigma=\operatorname{diag}(Q_j)$. The diagonal inclusion is the normal Heisenberg readout, with actual outputs $P,Q$. Here $K_j=[\zeta(4)/\zeta(3)]j$, $m=\zeta(4)\zeta(2)/\zeta(3)^2$, and $a_j=cj$. The conditional source state is $\sqrt\tau\,|e_j\rangle\langle e_j|\sqrt\tau/P_j=\tau$ for every $j$, so $\chi=\tau$ and every source outcome is independent of the label. The gap is $-\log c-\sum_j P_j\log j$, finite by summability and strictly positive by strict Jensen. Since $\sum_j P_j a_j^2=\infty$, every fixed real decision has infinite expected loss, and so does every independent randomized decision.

For a clip at $A$, the prior mean of $\min(a,A)$ is optimal. The second moment below the clip is $[c^2/\zeta(3)]\sum_{j\le A/c}j^{-1}$ and the clipped tail contributes $A^2\sum_{j>A/c}P_j=O(1)$. The clipped first moment is at most one, proving the assertion for the variance. Theorem 61.2 gives $nR_A$ on independent copies, attained by constant prediction of the sum of the means. The ordinary Petz return of this diagonal reference is $\operatorname{diag}(P)$, since the reference-based conditional state at label $j$ is $|e_j\rangle\langle e_j|$.

**Proposition 63.2 (Co-infinite entropy and auxiliary tilt limits).** There is an actual normal projective experiment with faithful reference and full and retained Araki entropies both infinite, for which the finite-coordinate physical entropy losses converge to the same finite positive limit along every increasing finite-coordinate exhaustion. On the prefix exhaustion, the normalized auxiliary likelihood tilts on the same physical restrictions have two orthogonal normal subsequence limits. The ordinary reference-anchored Petz returns converge in predual norm along every such exhaustion.

**Proof.** Use the same coordinate readout with $p_j=C_p j^{-2}$ and $q_j=C_q e^{-j^2}$, normalized to probabilities. For the two parity classes $c$, define
$$
\pi_c=\sum_{j:\,c(j)=c}p_j,\qquad
v_c=\sum_{j:\,c(j)=c}\sqrt{p_j/\pi_c}\,e_j,\qquad
\tau=\sum_c \pi_c |v_c\rangle\langle v_c|,\qquad \sigma=\operatorname{diag}(q).
$$

The retained states are $P=p$, $Q=q$. The conditional source state at $j$ is $|v_{c(j)}\rangle\langle v_{c(j)}|$ by the same square-root sandwich. In the type I Araki spectral formula the input log-reference contribution is $\sum_j p_j(-\log q_j)=+\infty$ with finite source spectral entropy $H(\pi)$. The same divergent term occurs in the retained pair, with finite Shannon entropy $H(p)$. Thus both entropies are infinite and their unregulated difference is undefined. [Hiai, arXiv:1805.02050v1, Example 2.6](https://arxiv.org/pdf/1805.02050v1)

For a finite coordinate set $F$, physically compress both states to the coordinate projection $\Pi_F$ and normalize by their respective masses. Their retained laws are $p^F_j=p_j/P(F)$ and $q^F_j=q_j/Q(F)$ for $j\in F$. Write $\pi^F$ for the parity law of $p^F$ and $v_{c,F}$ for the normalized restricted parity vector on nonzero classes. The common finite log-reference contribution cancels from the difference of the two finite relative entropies, so $\Delta_F=H(p^F)-H(\pi^F)$. Along every increasing finite-coordinate exhaustion,
$$
\Delta_F\longrightarrow H(p)-H(\pi)=D_A(\tau\Vert\operatorname{diag}(p))>0.
$$

Indeed the truncated Shannon sums converge by integrability and normalization, the parity law converges, and the conditional entropy of the label given parity is positive.

At the same finite stage the likelihood is the original $K_j=p_j/q_j$ times $Q(F)/P(F)$. The common factors in the likelihood and prior cancel in the normalized auxiliary tilt, giving
$$
\chi_F=
\frac{\sum_{j\in F}p_j K_j |v_{c(j),F}\rangle\langle v_{c(j),F}|}
{\sum_{j\in F}p_j K_j}.
$$

The weights $p_jK_j$ are proportional to $e^{j^2}/j^4$ and their full sum is infinite. With $L=\max F$, the ratio of the weight of coordinates below $L$ to the weight of $L$ is at most $L^5 e^{-2L+1}$. The parity of the largest coordinate therefore determines the asymptotic choice of parity projector. Under exhaustion the normalized restricted vectors converge in Hilbert norm to their original parity vectors. Even and odd prefixes yield limits $|v_{\rm even}\rangle\langle v_{\rm even}|$ and $|v_{\rm odd}\rangle\langle v_{\rm odd}|$ at trace-norm distance two. The auxiliary tilt from truncating the likelihood against the fixed original source has the same prefix limits, with the uncompressed vectors in its mixture.

The ordinary Petz map uses the reference conditional states $|e_j\rangle\langle e_j|$. At the finite stage its actual return is $\operatorname{diag}(p^F)$, by the reference square-root sandwich with the diagonal adjoint. Embedded back in the original algebra this has trace-norm distance $2(1-P(F))$ from $\operatorname{diag}(p)$. The same countable normal preparation gives the full ordinary return $\operatorname{diag}(p)$.

**Corollary 63.3 (Type III realizations).** The phenomena of Propositions 63.1 and 63.2 also occur with type III factors as both the input and retained ambient algebras and with a normal dephasing channel.

**Proof.** Tensor the original experiment with the identity on a type III factor $F_0$ carrying a faithful normal state $\nu$, and tensor both source states with $\nu$. Use the dephasing expectation on $B(\ell^2)\overline\otimes F_0$ as an endochannel. Its recorded range is $\ell^\infty\overline\otimes F_0$, whose center carries the label. The expectation preserves the reference and is the identity on that range. Inclusion and expectation preserve the entropy of the recorded pair, and ordinary Petz for restriction to a reference-preserving expected subalgebra extends by this expectation. Equivalently the dephasing return is the diagonal state tensored with $\nu$ in each coordinate corner and on the full factor. The likelihood is affiliated with the retained reference centralizer. Insertion into the first factor and the normal slice by $\nu$ preserve the displayed relative entropies by data processing in both directions, including infinite values, and preserve the norm distances by contraction in both directions. The physical compressions use $\Pi_F\otimes1$. Standard form gives the same conditional source states tensored with $\nu$, preserving the decision laws by the same insertion and slice and preserving the orthogonality of the auxiliary limits.

## Sources and scope for §63

Independent Codex CLI audit *petz-araki-coinfinite-tilt-01a1da1d-20261130*, attempt 1, approved *petz-araki-infinite-variance-physical-example.txt* (SHA-256 `fac18783a4731401d7ad0f7f0a5c69007fef0876b5cc5130ce7f1f24d0d38afe`) and *petz-araki-coinfinite-likelihood-regulator-obstruction.txt* (SHA-256 `f5288f1ffe959c7b2c0747d557ac10ac2bcf2211df67bea3161029ada8046699`). The type III factor realization uses the endochannel with the recorded range specified above. The loss limit concerns increasing finite-coordinate exhaustions, and the two auxiliary limit points occur on the single prefix sequence. Unrestricted noncommuting type III ordinary recovery and formal coverage remain open.

## 追加锚（本行以下为增补区）

## 64. Exact likelihood readout on the source support

**Theorem 64.1 (Source centralizer and exact physical readout).** Use the actual normal experiment of §§61–62. On the full retained reference corner $eNe$, let $K$ be a positive likelihood affiliated with the $Q$-centralizer, with $Q(K)=1$, $P$ the normal tilt of $Q$, and $m=P(K)=Q(K^2)<\infty$. The likelihood may be unbounded and $P$ may be singular. Write $L=W^*(K)$ in $eNe$, $s=\operatorname{supp}\tau$, and $\Psi_s(X)=s\Psi(X)s$ for the original normal UCP channel $\Psi:N\to M$. Keep $a=K/m$, $p(B)=P(E_K(B))$, and the original right-action tilt $\chi=\int a\,d\mu$. The following are equivalent.

1. The complementary gap $\delta_A=\log m-D_A(P\Vert Q)-D_A(\tau\Vert\chi)$ vanishes.
2. One source POVM retrieves $K$ almost surely under the joint laws with priors $p$ and $ap$.
3. On $L$, $\Psi_s$ is a normal unital $\ast$-homomorphism with range in the centralizer of $\tau|_{sMs}$.
4. Each $\Psi_s(E_K(B))$ is a projection in that centralizer.

Every perfect POVM pushed forward to the likelihood values has the same compressed spectral readout $B\mapsto\Psi_s(E_K(B))$. For any Stinespring representation $\Psi(X)=V^\dagger\pi(X)V$ of the original physical channel on a faithful representation of $M$, let $V_s=V|_{s\mathcal H}$. For every $A\in L$ one has
$$
\pi(A)V_s=V_s\Psi_s(A).
$$
In particular $\pi(e)V_s=V_s$, and every original effect $\Psi(E_K(B))$ preserves $s\mathcal H$.

**Proof.** The finite moment implies finiteness of the scalar and retained entropies by the centralizer expectation argument in Theorem 62.1. That theorem also gives the equivalence of 1 and 2. The joint experiment restricts to the full source support. In standard form its corner Hilbert space is $sJsJ\mathcal H_{\mathrm{std}}$, with $J$ restricted to this space and $\xi_\tau$ cyclic and separating there. For $b=E_K(B)$ the effect $J\Psi(b)J$ compresses there to $J\Psi_s(b)J$. The compressed effects sum to the corner unit since $\tau(\Psi(e))=1$. Each $\mu_B\le\tau$, and a corner POVM extends to the whole algebra by placing $1-s$ at a fixed outcome. Thus compression and extension preserve the joint laws.

Work in the faithful corner with unit $s$ and vector $\xi=\xi_\tau$. For a perfect readout let $F$ be the source effect for $B$ and $C=J\Psi_s(b)J$. The two zero errors give $(s-F)C\xi=F(s-C)\xi=0$, because these commuting products are positive and have zero vector expectation. Hence $F\xi=C\xi=FC\xi$. Commutation yields $F^2\xi=F\xi$ and $C^2\xi=C\xi$, so separation makes both effects projections. For any source test $X$, commuting $C$ past $X$ gives $\tau(FX)=\tau(XF)$. Thus $F$ lies in the source centralizer. The modular operator fixes $F\xi$ and the Tomita identity gives $JFJ\xi=F\xi$. Separation in the commutant identifies $C=JFJ$, hence $F=\Psi_s(b)$. This gives 4 and the eventwise uniqueness for any perfect POVM.

The compressed map on $N$ is UCP and $\Psi_s(e)=s$. Projection images of the bounded spectral projections satisfy both Schwarz equalities. Their multiplicative domain therefore contains $L$ by uniform approximation by bounded spectral simple functions. The centralizer is closed and contains their images, proving 3. The original Stinespring representation has $V_s^\dagger\pi(X)V_s=\Psi_s(X)$, so
$$
\|(\pi(A)V_s-V_s\Psi_s(A))v\|^2
=\langle v,(\Psi_s(A^*A)-\Psi_s(A)^*\Psi_s(A))v\rangle=0 .
$$
For an original positive contraction whose compression is a projection, the contraction acts as the identity on the range of the compressed projection and as zero on its complement inside $s\mathcal H$. This follows by applying positivity to the contraction and its complement, so the original effects preserve the corner. Under 3 the source projection-valued measure has coincident right and left actions on $\xi$. Its rectangle masses are $\mu_B(\Psi_s(E_K(C)))=P(E_K(B\cap C))$, giving 2. All operator identities use bounded spectral functions, including when $K$ is unbounded.

## 65. Logarithmic clipped-risk remainder

**Theorem 65.1 (Logarithmic remainder).** In the normal experiment of Theorem 62.1, for every $A>0$ let $r_A=\sqrt{R_A}/A$, where $R_A$ is the minimum risk for the target $\min(a,A)$ in the original source experiment. Then $0\le r_A\le1/2$ and
$$
D(p\Vert ap)-D_A(\tau\Vert\chi)\ \ge\ \frac23[-\log(1-r_A)-r_A].
$$
The leading term is $r_A^2/3$ with optimal coefficient, and the next term is $2r_A^3/9$. Equality in the bound with just $r_A^2/3$ at any cap holds exactly for perfect retrieval. A cap below all realized likelihoods can give zero risk with positive gap.

**Proof.** The midpoint decision gives $r_A\le1/2$. Use the finite-label tracial curvature step of Theorems 61.1 and 62.1. Write $d=A-1$, $D_t=1+td$, $x=a-1$, and $z=\min(x,d)$. Clip the prediction in the coordinates $F_t(x)=x/(1+tx)$ and invert to obtain $y$ as in Theorem 62.1. Put $b=|z-y|$. The weighted loss is at least $b^2/[(1+ty)^2(1+tz)]$, including the branch $b=0$ in which the original prediction and target are both above the cap. Since $\min(y,z)\le d-b$, one factor of the denominator is at most $D_t-tb$ and the other two are at most $D_t$. The resulting lower bound is $D_t^{-3}b^2/(1-tb/D_t)$. For finitely many positive likelihood values the clipping interval ensures $b<A$, so the geometric series expresses $b^2/(1-tb/D_t)$ as a sum of nonnegative convex powers of $b^2$. Jensen under the original prior and outcome law, followed by $\mathbb E[b^2]\ge R_A$, gives
$$
R(t)\ \ge\ D_t^{-3}\frac{R_A}{1-(t/D_t)\sqrt{R_A}} .
$$
The entropy gap integrates $g''(t)\ge 2R(t)/3$ against $t\,dt$. Substitution $u=t/D_t$ gives $(2/3)R_A\int_0^{1/A} u/(1-u\sqrt{R_A})\,du$, which equals the claimed expression, with value zero at $R_A=0$. It is continuous for $R_A\in[0,A^2/4]$, so the density-corner, Haagerup–Junge–Xu and coarse-label passages in Theorems 61.1 and 62.1 apply. Their qubit sharpness family and its unbounded extension give the optimal leading coefficient. The expansion shows strictness over the leading term when $R_A>0$. At zero risk, equality in the leading bound means zero gap, and Theorem 62.1 gives perfect retrieval of the full likelihood.

**Proposition 65.2 (Two-sided multiplicative discretization).** In the same normal experiment, partition $(0,\infty)$ into countably many bins of log width at most $\varepsilon$. Use the $p$-mean $a_\varepsilon$ of $a$ in each positive-mass bin, $\chi_\varepsilon=\int a_\varepsilon\,d\mu$, and the risk $R_A^\varepsilon$ for $\min(a_\varepsilon,A)$. Then
$$
\begin{aligned}
e^{-\varepsilon}a&\le a_\varepsilon\le e^\varepsilon a,\qquad
e^{-\varepsilon}\chi\le\chi_\varepsilon\le e^\varepsilon\chi,
\qquad \|\chi_\varepsilon-\chi\|\le e^\varepsilon-1,\\
|D(p\Vert a_\varepsilon p)-D(p\Vert ap)|&\le\varepsilon,\qquad
|D_A(\tau\Vert\chi_\varepsilon)-D_A(\tau\Vert\chi)|\le\varepsilon,\\
|R_A^\varepsilon-R_A|&\le 2A^2(e^\varepsilon-1).
\end{aligned}
$$
Thus any such family with maximum log width tending to zero gives the original tilt, the complementary gap and the clipped risks.

**Proof.** The mean lies within the bounds of its bin. Integrate the pointwise inequalities against the positive normal measure and use $\int a\,dp=1$ for the predual norm estimate. The scalar entropy bound follows from the pointwise log ratio. Monotonicity of Araki relative entropy in its second positive functional and $D_A(\tau\Vert c\chi)=D_A(\tau\Vert\chi)-\log c$ yield the two-sided Araki estimate. The target values differ by at most $A(e^\varepsilon-1)$ after clipping. For a decision in $[0,A]$, the difference of squared errors is at most $2A$ times the difference of targets. This bound is uniform over POVMs and passes to the infima. [Hiai, arXiv:1805.02050v1, Theorem 4.1(iii)](https://arxiv.org/pdf/1805.02050v1)

## Sources and scope for §§64–65

Independent Codex CLI audit *petz-araki-exact-source-centralizer-01a1da1d-20261130*, attempt 1, approved *petz-araki-likelihood-centralizer-exact-retrieval.txt* (SHA-256 `d2c80d8deb2f9bec99291d97bcd2e0a03abc613573f74dcea319bf0a6368c096`) and *petz-araki-clipped-risk-log-remainder.txt* (SHA-256 `285ffe037744e9009122f007543d29a2fea894d2890aed76edc3684c1ae1fa3a`). These results concern the complementary gap with the source-anchored auxiliary tilt $\chi$. General C(2)/C(3), strict-excess compression, unrestricted noncommuting type III ordinary recovery and formal coverage remain open.

## 追加锚（本行以下为增补区）

## 66. Source coherence and the actual ordinary Petz fidelity

For a finite CPTP channel $\Phi$ and input states $\tau,\sigma$ with $\operatorname{supp}\tau\subseteq\operatorname{supp}\sigma$, compress input and output to the reference supports. Write $P=\Phi(\tau)$, $Q=\Phi(\sigma)$, $K=Q^{-1/2}PQ^{-1/2}$, $M=\Phi^*(K)$ and $R=\sqrt\sigma M\sqrt\sigma$. Here $R$ is the actual ordinary Petz return. Let $D_{\rm in}=D(\tau\Vert\sigma)$ and $\Delta=D_{\rm in}-D(P\Vert Q)$ be the true Umegaki entropy loss. Use root fidelity $F$ and the full trace norm in the score $\|\tau-R\|_1^2/\Delta$ for $\Delta>0$. The source SLD coherence, including pairs across the support of $\tau$, is
$$
S=\sum_{\lambda_i+\lambda_j>0}\frac{(\lambda_i-\lambda_j)^2|M_{ij}|^2}{2(\lambda_i+\lambda_j)}
$$
in a $\tau$-eigenbasis on the input reference support.

**Theorem 66.1 (Coherence and low-likelihood tail conditions).** If $M\ge \ell I$ for $\ell>0$, then
$$
F(\tau,R)\ge \max\{0,e^{-\Delta/2-S/(2\ell^2)}-\sqrt{2S D_{\rm in}}/(4\sqrt\ell)\}.
$$
For arbitrary $M\ge0$ and $r>0$ put $T_r=\operatorname{Tr}\tau(\sqrt{M+rI}-\sqrt M)^2$. Then
$$
F(\tau,R)\ge \max\{0,e^{-\Delta/2-S/(2r^2)}-\sqrt{2S D_{\rm in}}/(4\sqrt r)-\sqrt{T_r}\}.
$$
If the true score exceeds $6+\eta$ for $\eta\ge0$, necessarily
$$
\frac{S}{2r^2}+\frac{\sqrt{2S D_{\rm in}}}{4\sqrt r}+\sqrt{T_r}>\frac{(2+\eta)\Delta}{8}
\quad(r>0).
$$
With the positive floor the condition holds with $\ell$ in place of $r$ and the tail term omitted. Also $S>0$, and $(3/2)S^{1/5}+(\sqrt{2 D_{\rm in}}/4)S^{3/10}>(2+\eta)\Delta/8$.

**Proof.** Let $E_j$ be the spectral projections of $M$ with eigenvalues $m_j$, and define $p_j=\operatorname{Tr}\tau E_j$ and $w_{ij}=\|E_i\sqrt\tau E_j\|_{\rm HS}^2$. The weights are symmetric with both marginals $p$. The normalized preparation $\sqrt\tau E_j\sqrt\tau/p_j$ on positive weights has mean likelihood $b_j=\sum_i w_{ij}m_i/p_j$. The pushed preparations sum with weights $p_j$ to $P$. For the output component $Y_j$, $P\ge p_jY_j$ gives $b_j\ge p_j\operatorname{Tr}(Y_jQ^{-1/2}Y_jQ^{-1/2})>0$. The ensemble log inequality of Theorem 54.1 gives $D(P\Vert Q)\le\sum_j p_j\log b_j$.

Use $M_b=M+bI$ with $b=0$ under the floor $\ell$ and $b=r>0$ otherwise. Write $c=\ell$ or $c=r$, respectively. Taylor's formula for $\log$ on $[c,\infty)$ bounds $\log(b_j+b)-\mathbb E[\log(m_i+b)\mid j]$ by the conditional variance divided by $2c^2$. That variance is at most $\mathbb E[(m_i-m_j)^2\mid j]$. The summed second moment is $\|[\sqrt\tau,M]\|_{\rm HS}^2\le2S$ by the scalar inequality $(\sqrt{\lambda_i}+\sqrt{\lambda_j})^2\le2(\lambda_i+\lambda_j)$. Since $\log b_j\le\log(b_j+b)$, we get $D(P\Vert Q)-\operatorname{Tr}\tau\log M_b\le S/c^2$.

Set $A=\tau^{1/4}$, $B=\sqrt{M_b}$, $U=A\sqrt\sigma A$. For faithful $\tau$ apply Liu–Cheng v2 Eq. (4) with $X=\sqrt\tau$, $Y=\sqrt\sigma$, and fixed exponent $2$. The trace comparison is $\operatorname{Tr}X^{2+u}Y^u\le\operatorname{Tr}X^2(X^{1/2}YX^{1/2})^u$ for $u>0$. Equality at $u=0$ and the right derivative give $\operatorname{Tr}\tau\log U\ge\frac12\operatorname{Tr}\tau(\log\tau+\log\sigma)$. Golden–Thompson and the Gibbs variational formula then give
$$
\operatorname{Tr}\sqrt\sigma ABA\ge \exp\bigl((\operatorname{Tr}\tau\log M_b-D_{\rm in})/2\bigr).
$$
Approximation by faithful $\tau$ with $\sigma,M_b$ fixed passes this sandwich to singular $\tau$ by continuity. [Liu–Cheng v2, Eq. (4)](https://arxiv.org/pdf/2507.05242v2)

The real trace $\operatorname{Re}\operatorname{Tr}\sqrt\tau\sqrt\sigma B$ equals the sandwich trace plus $\frac12\operatorname{Tr}(\sqrt\sigma-\sqrt\tau)[A,[A,B]]$. In the $\tau$-basis, $(u-v)^2\le |u^2-v^2|$ for $u,v\ge0$ bounds the Hilbert–Schmidt norm of the double commutator by $\|[\sqrt\tau,B]\|_{\rm HS}$. In the $M$-basis the square-root divided difference bounds the latter by $\|[\sqrt\tau,M]\|_{\rm HS}/(2\sqrt c)$. Scalar Jensen on the joint eigenbasis weights $\lambda_i|\langle i,j\rangle|^2$ gives $\operatorname{Tr}\sqrt\tau\sqrt\sigma\ge e^{-D_{\rm in}/2}$ and hence $\|\sqrt\sigma-\sqrt\tau\|_{\rm HS}^2\le D_{\rm in}$. These estimates give the mixed penalty $\sqrt{2S D_{\rm in}}/(4\sqrt c)$.

The actual fidelity is $\|\sqrt\tau\sqrt\sigma\sqrt M\|_1$. The shift from $\sqrt M$ to $B$ changes the real trace by at most $\sqrt{T_r}$ by Hilbert–Schmidt Cauchy–Schwarz against $\sqrt\sigma$. If $\mu_M$ is the spectral law of $M$ under $\tau$, then
$$
T_r\le r\mu_M([0,r])+\frac{r^2}{4}\int_{(r,\infty)}x^{-1}d\mu_M(x)\le r,
$$
using $(\sqrt{x+r}-\sqrt x)^2=r^2/(\sqrt{x+r}+\sqrt x)^2$. This proves the two fidelity bounds. Strict excess gives $F<\sqrt{1-(6+\eta)\Delta/4}$ by Fuchs–van de Graaf. Subtract this upper bound from $e^{-\Delta/2}$ and use the tangent bounds for the exponential and square root to get a lower difference of $(2+\eta)\Delta/8$. The fidelity lower bounds give upper differences bounded by their respective penalties, using $1-e^{-x}\le x$. When $S=0$, taking $r\downarrow0$ yields $F\ge e^{-\Delta/2}$, excluding strict excess. For $S>0$ use $r=S^{2/5}$ and $T_r\le r$ to get the explicit condition.

**Corollary 66.2 (Relative spectral certificate for strict excess).** Use the joint spectral weights $w_{ij}$ from the proof of Theorem 66.1. Write $d=\|\sqrt\sigma-\sqrt\tau\|_{\rm HS}$ and for $r>0 set
$$
A_r=\frac12\sum_{ij}w_{ij}\frac{(m_i-m_j)^2}{(m_i+r)(m_j+r)},\qquad
B_r=\sum_{ij}w_{ij}(\sqrt{m_i+r}-\sqrt{m_j+r})^2.
$$
Then $F(\tau,R)\ge\max\{0,e^{-(\Delta+A_r)/2}-(d/2)\sqrt{B_r}-\sqrt{T_r}\}$. If the source spectral law gives zero mass to $\ker M$, the same bound holds at $r=0$ with zero-weight terms omitted. A true score strictly above $6+\eta$ implies for all $r>0$
$$
A_r/2+(d/2)\sqrt{B_r}+\sqrt{T_r}>(2+\eta)\Delta/8,\qquad
S>\bigl[(2+\eta)\Delta/16\bigr]^5 .
$$

**Proof.** The tangent inequality for $\log$ gives $\log(b_j+r)-\log(m_j+r)\le(b_j-m_j)/(m_j+r)$. Summing with weights $p_j$ and pairing $i,j$ by symmetry yields $A_r$. Thus the output ensemble bound gives $D(P\Vert Q)-\operatorname{Tr}\tau\log(M+rI)\le A_r$. The exact squared commutator $\|[\sqrt\tau,\sqrt{M+rI}]\|_{\rm HS}^2$ is $B_r$. Use these two estimates and the unchanged tail in the sandwich proof. At zero kernel mass the corresponding row and column of $w$ vanish, giving the $r\downarrow0$ limit. The first necessary inequality follows by the same comparison with Fuchs–van de Graaf. Since $d\le\sqrt2$, $A_r\le S/r^2$, $B_r\le S/(2r)$ and $T_r\le r$, taking $r=S^{2/5}$ bounds the penalty by $(3/2)S^{1/5}+(1/2)S^{3/10}$. For $0<S\le1$ this is at most $2S^{1/5}$. For $S>1$ the final inequality follows from $(6+\eta)\Delta<4$. Theorem 66.1 excludes strict excess at $S=0$.

## 67. True entropy loss for a binary retained likelihood

**Theorem 67.1 (Binary Stinespring leakage and mixed-reference coherence).** Use the finite supported pair and channel of §66. Suppose $P,Q$ commute and $K$ has at most two eigenvalues on $\operatorname{supp}Q$. Let $h=\|K\|_\infty$, let $V$ be a Stinespring isometry for $\Phi$, and put
$$
\begin{aligned}
L_\tau&=\operatorname{Tr}PK^2-\operatorname{Tr}\tau M^2
=\|(K\otimes I)V\sqrt\tau-VM\sqrt\tau\|_{\rm HS}^2,\\
S_{\rm mix}&=\tfrac14\operatorname{SLD}_{\tau+\sigma}(i[\tau,M]),\qquad
\operatorname{SLD}_A(B)=\langle B,((L_A+R_A)/2)^{-1}B\rangle_{\rm HS},
\end{aligned}
$$
where $L_A,R_A$ denote left and right multiplication. Then
$$
\Delta\ \ge\ h^{-4}(L_\tau/6+S_{\rm mix}/54).
$$
This includes singular $\tau$ and $P$. If $\sigma\le c\tau$ on the input reference support then $S_{\rm mix}\ge S/(1+c)$.

**Proof.** On the input reference support let $A_t=(1-t)\sigma+t\tau$ for $0\le t<1$ and $B=\tau-\sigma$. In the joint output eigenbasis let $q_i(t)=(1-t)q_i+tp_i$, $X_t=\operatorname{diag}((p_i-q_i)/q_i(t))$ and $G_t=\Phi^*(X_t)$. For $g(t)=\operatorname{Tr}A_t\log A_t-\sum_i q_i(t)\log q_i(t)$, write $H_{A_t}$ for the derivative of $\log$ at $A_t$ and $\|D\|_{H}^2=\langle D,HD\rangle_{\rm HS}$. The retained curvature equals both $\operatorname{Tr}BG_t$ and $\operatorname{Tr}A_t\Phi^*(X_t^2)$. Completing the square gives
$$
g''(t)=\|B-H_{A_t}^{-1}G_t\|_{H_{A_t}}^2+
\operatorname{Tr}A_t(\Phi^*(X_t^2)-G_t^2)+
\operatorname{Tr}A_t G_t^2-\langle G_t,H_{A_t}^{-1}G_t\rangle_{\rm HS}.
$$
The last difference uses the arithmetic mean minus the logarithmic mean of eigenvalues $a,b$ of $A_t$. With $z=(a-b)/(a+b)$, the inequality $\operatorname{atanh}(z)/z\ge(1-z^2/3)^{-1}$ follows termwise from $3^n\ge2n+1$. Thus the mean difference is at least $(a-b)^2/[6(a+b)]$, with sharp leading factor near $a=b$. The last term is consequently at least $\tfrac1{12}\operatorname{SLD}_{A_t}(i[A_t,G_t])$. The middle term is the squared Hilbert–Schmidt Stinespring residual with $X_t$ and $\sqrt{A_t}$, obtained by expanding the squared norm.

If $K$ is scalar it equals $I$ and both defects vanish. Otherwise for its two eigenvalues $k_0,k_1$ one has $X_t=\alpha_t I+\beta_t K$ with $\beta_t=[(1+t(k_0-1))(1+t(k_1-1))]^{-1}\ge h^{-2}$ by the divided difference of the affine-path score. Both defects scale by $\beta_t^2$. The leakage for $K$ at $A_t$ dominates $tL_\tau$ by positivity and linearity in $A_t$. For the mixed term let $U=i[\sigma,M]$, $Z=i[\tau,M]$, $W=\tau+\sigma$. Inverse order for the left-right means and $A_t\le W$ give $\operatorname{SLD}_{A_t}(i[A_t,M])\ge\operatorname{SLD}_{W}((1-t)U+tZ)$. Integrating with weight $1-t$, the moments of $(1-t)^2,(1-t)t,t^2$ are $1/4,1/12,1/12$. Completing the square gives $\tfrac14\operatorname{SLD}_{W}(U+Z/3)+\tfrac1{18}\operatorname{SLD}_{W}(Z)$. Together with $\int_0^1(1-t)t\,dt=1/6$, these give the constants.

For $s<1$, the integral $\int_0^s(s-t)g''(t)\,dt$ equals $D(A_s\Vert\sigma)-D(\Phi(A_s)\Vert Q)$ by the affine Bregman remainder identity at zero. The left side converges by monotone convergence since $g''\ge0$. The right side converges to $\Delta$ by continuity on the fixed reference supports, also when $k_i=0$. Expanding the Stinespring norm for $K$ gives the displayed identity for $L_\tau$. If $\sigma\le c\tau$, then $W\le(1+c)\tau$ and inverse order gives the claimed comparison with $S=\operatorname{SLD}_\tau(Z)/4$.

## Sources and scope for §§66–67

Independent Codex CLI audit *petz-true-return-source-coherence-01a1da1d-20261130*, attempt 1, reviewed the source-coherence fidelity proof and supplied the direct derivation from Liu–Cheng v2 Eq. (4) and the mixed exponent $3/10$. The corrected *petz-ordinary-return-source-coherence-fidelity.txt* has SHA-256 `e93f80dadf720048a210408a28c0423c641539b254a0164207ae6a0b2a5ce681`. Independent audit *petz-binary-true-loss-stinespring-01a1da1d-20261130*, attempt 1, checked that corrected dependency and approved *petz-source-coherence-relative-spectral-certificate.txt* (SHA-256 `5c7d1a2108664ff3c822c9a504dabd80ddfb6cb37ce82daa6ccffac8d58153ec`) and *petz-binary-true-loss-stinespring-bkm-risk.txt* (SHA-256 `ac4a9ffbb1705c121e7eee1f8e2d7c741684f6104200831a4e2aac1a9f937528`).

The fidelity results give necessary conditions for strict excess of the true finite-matrix score. The entropy bound for the fixed likelihood uses binary commuting outputs. General C(2)/C(3), strict-excess compression, unrestricted noncommuting type III ordinary recovery and formal coverage remain open.

## 追加锚（本行以下为增补区）
## 68. Marginal-matched Gibbs fidelity for the ordinary Petz return

Let $P,Q$ be faithful densities on $\mathbb C^d$ and let $S>0$. Use two orthogonal flags and the channel $\Phi=\operatorname{Tr}_{\rm flags}$. For $t>0$ with $Q-tS>0$, set $K=Q^{-1/2}PQ^{-1/2}$ and write the reference and actual ordinary Petz return of $P$ as
$$
\sigma(t)=tS\oplus(Q-tS),\qquad
R(t)=tY\oplus R_1(t),\qquad
Y=\sqrt S K\sqrt S,\quad R_1(t)=\sqrt{Q-tS}\,K\sqrt{Q-tS}.
$$
Their traces are one and $\Phi(\sigma(t))=Q$. Write $D$ for Umegaki relative entropy, use natural logarithms, and set $F(X,Y)=\|\sqrt X\sqrt Y\|_1$ also for unnormalized positive operators. Trace errors use the full trace norm.

**Lemma 68.1 (Exact marginal minimum and first variations).** Let $b(t)$ be the minimum of $D(\rho\Vert\sigma(t))-D(P\Vert Q)$ over states with $\Phi(\rho)=P$. The minimizer $\Omega(t)=\Omega_0(t)\oplus\Omega_1(t)$ is unique and faithful. With $H_0=\log P-\log Q$, define
$$
W=\exp(\log S+H_0),\qquad g=\operatorname{Tr}W,\qquad
r=\operatorname{Tr}Y,\qquad a=\operatorname{Tr}P\,\mathrm D\log_Q[S],
$$
where $\mathrm D\log_Q$ is the Fréchet derivative of $\log$ at $Q$. At fixed $P,Q,S$, as $t\downarrow0$,
$$
\begin{aligned}
b(t)&=t(a-g)+O(t^2),\qquad \Omega_0(t)=tW+O(t^2),\\
-2\log F(\Omega(t),R(t))&=t[g+r-2F(W,Y)]+O(t^2).
\end{aligned}
$$

**Proof.** The feasible set is compact, and for faithful $\sigma(t)$ the objective is continuous with $0\log 0=0$. Dephasing the flag preserves the marginal and decreases the objective by $D(\rho\Vert\operatorname{dephase}(\rho))$, by expanding the entropy traces against block diagonal logarithms. A minimizer is faithful. Indeed, mixing a singular minimizer with $(P/2)\oplus(P/2)$ gives an admissible line on which the zero eigenvalues become positive and of order the mixing weight. This follows from the lower bound by the mixing weight times the least eigenvalue of the faithful competitor, and the upper bound by Weyl's eigenvalue inequality. The corresponding terms of $\operatorname{Tr}\rho\log\rho$ have right derivative $-\infty$ at zero mixing weight. The positive eigenvalues contribute $O(\text{mixing weight})$ by Weyl's inequality and smoothness away from zero, and the reference term is affine. A faithful block diagonal minimizer satisfies the first variation in all block directions $V\oplus(-V)$, so its block log differences from $\sigma(t)$ equal one Hermitian multiplier $H(t)$. For every competing state of marginal $P$ this gives
$$
D(\rho\Vert\sigma(t))-D(P\Vert Q)
=D(\rho\Vert\Omega(t))+\operatorname{Tr}P(H(t)-H_0).
$$
Here the log difference on the full space is the lift of $H(t)$, so the identity also applies to off-diagonal and singular competitors. Relative entropy vanishes only for identical states, yielding uniqueness and $b(t)=\operatorname{Tr}P(H(t)-H_0)$.

At $t=0$, the sum of $t\exp(\log S+H)$ and $\exp(\log(Q-tS)+H)$ equals $P$ at $H=H_0$. Its derivative in $H$ there is $\mathrm D\exp_{\log P}$, whose entrywise coefficients in a $P$-eigenbasis are the positive logarithmic means of the eigenvalues of $P$. The real analytic implicit function theorem gives an analytic $H(t)$ solving this sum equation near zero. For positive $t$ the resulting blocks are faithful, and the log-difference identity identifies their direct sum with the exact minimizer. Differentiating the trace of the matching equation gives $0=g+\operatorname{Tr}P(H'(0)-\mathrm D\log_Q[S])$. This yields the expansion of $b(t)$ and the rare block has the stated expansion by analyticity.

The common blocks at $t=0$ both equal $P$. Their trace slopes are $-g$ and $-r$ since their rare masses are $tg+O(t^2)$ and $tr$. At $(P,P)$, the differential of $F$ in directions $(V,U)$ is $(\operatorname{Tr}V+\operatorname{Tr}U)/2$. Indeed, $F$ is smooth on positive definite pairs by the positive square-root formula, it is symmetric, and $F(P+sV,P+sV)=\operatorname{Tr}(P+sV)$. Additivity across the flags and joint homogeneity give
$$
F(\Omega(t),R(t))=1-\tfrac t2[g+r-2F(W,Y)]+O(t^2).
$$
Expanding the logarithm proves the last claim.

**Theorem 68.2 (Faithful fidelity ratios approaching the retained dimension).** For every fixed $d\ge2$ there is a sequence of faithful references and noncommuting faithful retained pairs $(P,Q)$ as in Lemma 68.1, with $b(t)>0$, such that
$$
\frac{-2\log F(\Omega(t),R(t))}{b(t)}\longrightarrow d.
$$
In particular $F(\Omega(t),R(t))\ge e^{-b(t)/2}$ fails at the exact marginal-matched entropy minimum even for retained qubits.

**Proof.** Take $Q$ diagonal and let $u$ be the uniform unit vector in its eigenbasis. For $0<\delta,\eta<1$ set
$$
D_\delta=(1-\delta)|u\rangle\langle u|+(\delta/d)I,\qquad
S=\sqrt Q D_\delta\sqrt Q,\qquad P=(1-\eta)|u\rangle\langle u|+(\eta/d)I .
$$
Then $0<S\le Q$ and $r=\operatorname{Tr}PD_\delta$. At fixed $Q,\eta$, as $\delta\downarrow0$, $S$ converges to $|s\rangle\langle s|/d$ with $s=\sqrt d\sqrt Q u$. In the decomposition of $S$ into its top eigenline and complement, the top diagonal block of $\log S+H_0$ converges to $h_*=-\log d+\langle s,H_0 s\rangle$. Its complementary largest eigenvalue tends to $-\infty$ and the off-diagonal block is bounded in norm by $\|H_0\|_\infty$. If $m$ is that complementary largest eigenvalue and $\ell$ is the largest eigenvalue of $\log S+H_0$, the variational lower bound $\ell\ge h_\delta$ holds for the top diagonal entry $h_\delta$. The complementary eigenvector equation bounds the complementary component by $\|H_0\|_\infty/(\ell-m)$ times the top component. The top equation gives $0\le\ell-h_\delta\le\|H_0\|_\infty^2/(\ell-m)$. All other eigenvalues are bounded above by $m$ by the min-max principle. Consequently
$$
W\longrightarrow e^{h_*}|s\rangle\langle s|.
$$
Next take $\eta\downarrow0$ with $Q$ nonscalar. Since $|\langle s,u\rangle|^2<1$, the term $(1-|\langle s,u\rangle|^2)\log(\eta/d)$ forces $\langle s,\log P\,s\rangle\to-\infty$. Thus the successive limits give $g\to0$, $r\to1$ and $F(W,Y)\to0$ by $F(W,Y)\le\sqrt{gr}$.

In the $Q$-eigenbasis the integral of $(Q+xI)^{-1}S(Q+xI)^{-1}$ over $0\le x<\infty$ gives $\mathrm D\log_Q[S]$. Substitution of the limits of $S$ and $P$ yields
$$
a\longrightarrow \frac1{d^2}\sum_{i,j}c(q_i,q_j),\qquad
c(x,y)=\sqrt{xy}\frac{\log x-\log y}{x-y},\qquad c(x,x)=1 .
$$
Finally let $z\downarrow0$ with $q_i=z^i/\sum_{j=0}^{d-1}z^j$ for $0\le i<d$. For $i\ne j$ the coefficient is $v/\sinh v$ with $v=|\log(q_i/q_j)|/2\to\infty$. Thus $a\to1/d$. The ordered limits of the coefficient ratio $[g+r-2F(W,Y)]/(a-g)$ are $d$. Choose $z,\eta,\delta$ in that order to approximate these limits to any prescribed tolerance, with $a-g>0$. Then choose $t>0$ small enough to approximate the coefficient ratio by the actual ratio using Lemma 68.1, with $b(t)>0$. This gives the claimed faithful sequence. Every selected $Q$ has unequal diagonal entries and every selected $P$ has nonzero off-diagonal entries in that basis.

**Proposition 68.3 (Uniform one-copy trace estimate).** Under Lemma 68.1 with $0<S\le Q$, for $0<t<1$,
$$
\|\Omega(t)-R(t)\|_1\le 3t+2\sqrt d\,\log\frac{1}{1-t}.
$$
If $a>g$, then $b(t)\ge t(a-g)$ and for $0<t\le1/2$ the squared trace score satisfies
$$
\frac{\|\Omega(t)-R(t)\|_1^2}{b(t)}
\le (3+4\sqrt d)^2\frac{t}{a-g}.
$$

**Proof.** Since $Q-tS\ge(1-t)S$, operator monotonicity of $\log$ gives $\log S+H(t)\le\log(Q-tS)+H(t)-\log(1-t)I$. Eigenvalue monotonicity and scalar exponentiation give $\operatorname{Tr}\Omega_0(t)\le t\operatorname{Tr}\Omega_1(t)/(1-t)$, so the rare mass is at most $t$. Also $r=\operatorname{Tr}P Q^{-1/2}SQ^{-1/2}\le1$.

Let $Q_s=Q-sS$, $A_s=\sqrt{Q_s}Q^{-1/2}$ and $L_s=\mathrm D(\sqrt{\cdot})_{Q_s}[S]$. From $A_s^\dagger A_s\le I$ we have $\|A_s\|_\infty\le1$. The Sylvester equation $\sqrt{Q_s}L_s+L_s\sqrt{Q_s}=S$ gives
$$
(L_s Q_s^{-1/2})_{ij}
=\frac{\sqrt{q_i(s)}}{\sqrt{q_i(s)}+\sqrt{q_j(s)}}(C_s)_{ij},
\qquad C_s=Q_s^{-1/2}S Q_s^{-1/2}\le I/(1-s)
$$
in the $Q_s$-eigenbasis. Each coefficient is in $[0,1]$, so the Hilbert–Schmidt norm of $L_s Q_s^{-1/2}$ is at most $\sqrt d/(1-s)$. Since $A'_s=-L_s Q_s^{-1/2}A_s$, integration bounds $\|A_t-I\|_\infty$ by $\sqrt d\log(1/(1-t))$. The common return $A_t P A_t^\dagger$ differs from $P$ by at most $2\|A_t-I\|_\infty$ in trace norm, by subtracting the two factors successively and using $\|P\|_1=1$. The common optimizer is $P-\Omega_0(t)$. Adding the rare-block error and the change of the optimizer's common block costs at most $2\operatorname{Tr}\Omega_0(t)+tr\le3t$.

The value $b$ is convex on $[0,1)$. Use a convex combination of two minimizing states as a competitor for the combined reference and apply joint convexity of relative entropy. At $t=0$, only the common flag can carry mass for finite relative entropy, and $0\oplus P$ attains $b(0)=0$. The right derivative in Lemma 68.1 gives the supporting line $b(t)\ge t(a-g)$. The score estimate follows from $\log(1/(1-t))\le2t$ for $t\le1/2$. The construction of Theorem 68.2 can therefore preserve a vanishing one-copy score along its faithful sequence.

## 69. Marked Poisson testing for the same ordinary Petz pair

**Theorem 69.1 (Two-way testing limit and exact product minimum).** Fix the faithful parameters of Lemma 68.1 with $a>g$. For $t\downarrow0$ and $Nt\to\lambda\in(0,\infty)$, the binary experiment $\Omega(t)^{\otimes N}$ versus $R(t)^{\otimes N}$ converges in both directions by label-independent quantum channels to the marked Poisson experiment with means $\lambda g,\lambda r$ and mark states $W/g,Y/r$, respectively. The maximum full trace-norm error over the two labels tends to zero in each direction. In the subsequent faithful parameter limits $\delta\downarrow0$, $\eta\downarrow0$, $z\downarrow0$ of Theorem 68.2, the experiments converge in the same sense to zero count versus a Poisson count of mean $\lambda$. The ordered limits of the equal-prior Helstrom error, root fidelity and true minimum loss are respectively $e^{-\lambda}/2$, $e^{-\lambda/2}$ and $\lambda/d$. The retained dimension of the physical product experiment is $d^N$.

**Proof.** A state of the marked experiment is the direct sum over counts $n$ of the count weight times the $n$-fold mark state, with the $n=0$ sector scalar. The common forward channel reads the flag string, discards the rare positions and retains the count and ordered quantum marks. The common reverse channel samples a uniform position subset of the specified size, places the marked factors in order and fills the other positions with $P$. On counts above $N$ it outputs a fixed state. In each original product experiment the position subset conditional on count is uniform.

For the optimizer, the one-site rare probability is $p=tg+O(t^2)$ and the normalized mark is $W/g+O(t)$ in trace norm. For the return they are $p=tr$ and $Y/r$. The one-site total variation between $\operatorname{Bernoulli}(p)$ and $\operatorname{Pois}(p)$ is $p(1-e^{-p})$ since the Bernoulli law exceeds the Poisson law only at count one. Independent maximal couplings and summation bound the count total variation by $Np^2$. Coupling Poisson laws of means $Np$ and $\nu\in\{\lambda g,\lambda r\}$ by adding an independent Poisson variable of the difference bounds their total variation by $|Np-\nu|$. If $\mu(t)$ is the physical normalized mark and $\mu$ its limit, telescoping on $n$ factors costs at most $n\|\mu(t)-\mu\|_1$. Thus the forward error is bounded by
$$
2Np^2+2|Np-\nu|+Np\|\mu(t)-\mu\|_1.
$$
All terms vanish. By trace-norm contractivity the same comparison controls the effect of count and mark substitutions after the reverse channel, including the branch above $N$.

For the remaining reverse error, each physical normalized common block is an analytic density near zero and equals $P$ at zero. Its root fidelity with $P$ is $1-O(t^2)$ by the differential in Lemma 68.1 and the zero trace of its derivative. Multiplicativity and Fuchs–van de Graaf bound the full trace cost of replacing at most $N$ common factors by $P$ by $O(\sqrt N\,t)$. This proves the two-way approximation at fixed faithful parameters.

For the outer limits, discard marks while retaining the count. To restore them, attach the second label's normalized mark at every positive count, by a single channel for the two labels at each parameter tuple. Replacing the first count law by the zero-count law has full trace error at most $2(1-e^{-\lambda g})$ in either direction. The error for the second is at most $2\lambda|r-1|$. Both vanish in the stated limits. Contractivity in both directions and the triangle inequality give convergence of the full trace distance to $2(1-e^{-\lambda})$. The limiting count test decides for the first label exactly at zero, yielding $e^{-\lambda}/2$. On the marked experiment, block additivity, tensor multiplicativity and the exponential series give root fidelity $\exp[-\lambda(g+r-2F(W,Y))/2]$. The physical root fidelity converges to the same value directly by the expansion of Lemma 68.1 and multiplicativity. It therefore tends to $e^{-\lambda/2}$ in the outer limits.

For the product reference and partial trace the ordinary return is exactly $R(t)^{\otimes N}$ by the tensor product formula for the positive square root. The lifted log difference of $\Omega(t)^{\otimes N}$ and $\sigma(t)^{\otimes N}$ is the sum of copies of $H(t)$. Hence for every joint state $\rho$ with retained marginal $P^{\otimes N}$,
$$
D(\rho\Vert\sigma(t)^{\otimes N})-D(P^{\otimes N}\Vert Q^{\otimes N})
=D(\rho\Vert\Omega(t)^{\otimes N})+Nb(t).
$$
The exact minimum $Nb(t)$ tends first to $\lambda(a-g)$ and then to $\lambda/d$. The resulting squared full trace score in these ordered limits is $4d(1-e^{-\lambda})^2/\lambda$ on the growing retained spaces.

## 70. A finite faithful qubit gap at rational parameters

**Proposition 70.1 (Finite gap at the marginal-matched minimum).** There is a faithful two-flag reference with a faithful noncommuting qubit marginal pair, at flag parameter $t=1/10000$, whose exact constrained loss satisfies $0.00005332<b<0.00005333$ and whose actual ordinary Petz return satisfies $e^{-b/2}-F(\Omega,R)>10^{-5}$.

**Proof.** Take $q=t=1/10000$, $\epsilon=1/1000000$ and set
$$
Q=\operatorname{diag}(q,1-q),\qquad
M=\begin{pmatrix}1/2&1/2-\epsilon\\1/2-\epsilon&1/2\end{pmatrix},
\qquad S=\sqrt Q M\sqrt Q,\qquad H=\log M-\log Q .
$$
The eigenvalues of $M$ are $\epsilon$ and $1-\epsilon$, so $0<S\le Q$. Define
$$
\begin{aligned}
B_0&=t\exp(\log S+H), & B_1&=\exp(\log(Q-tS)+H),\\
Z&=\operatorname{Tr}(B_0+B_1), & P&=(B_0+B_1)/Z,\\
\Omega&=(B_0\oplus B_1)/Z, & \sigma&=tS\oplus(Q-tS).
\end{aligned}
$$
Both joint states and both marginals are faithful. The retained marginal of $\Omega$ is exactly $P$. Its log difference from $\sigma$ is the flag lift of $H-(\log Z)I$. The identity in Lemma 68.1 applies with this multiplier and gives $b=\operatorname{Tr}P(H-(\log Z)I-\log P+\log Q)$. The optimizer's rare probability is $w=\operatorname{Tr}B_0/Z$ and the Petz rare probability is $u=t\operatorname{Tr}PM$. By monotonicity of root fidelity under the flag readout, $F(\Omega,R)\le\sqrt{wu}+\sqrt{(1-w)(1-u)}$.

The following rational enclosures use the displayed formulas, with $G=e^{-b/2}-\sqrt{wu}-\sqrt{(1-w)(1-u)}$.
$$
\begin{aligned}
0.9999&<Z<1.0001,& 0.499998&<P_{12}<0.5,\\
0.00005332&<b<0.00005333,&0.0000012740&<w<0.0000012741,\\
0.0000999997&<u<0.0000999999,&0.00001268&<G<0.00001270.
\end{aligned}
$$
For a reproducible interval calculation use rational endpoint arithmetic and round outwards to multiples of $10^{-40}$ after each scalar operation. For square roots of endpoints $x\ge0$, use the lower endpoint $\lfloor\sqrt{\lfloor10^{80}x\rfloor}\rfloor/10^{40}$ and the upper endpoint one grid unit higher. For logarithms reduce each positive endpoint by powers of two to $y\in[1,2)$, and use the same series at $y=2$ to bound $\log 2$. With $v=(y-1)/(y+1)$ use the exact rational sum $2\sum_{j=0}^{47}v^{2j+1}/(2j+1)$ and add a remainder in $[0,\,2(1/3)^{97}/(97(1-1/9))]$. For exponentials divide each endpoint by $2^k$ until the resulting $|x|\le1$, use the exact sum $\sum_{j=0}^{36}x^j/j!$ with error at most $3/37!$, and square the interval $k$ times. The logarithm remainder follows from the positive power series and the geometric tail. The exponential remainder follows from Taylor's theorem and $e<3$. In both scalar functions use monotonicity to take the lower bound from the lower input endpoint and the upper bound from the upper endpoint.

For each symmetric matrix $A$ with entries $A_{11}=a_1$, $A_{12}=c$, $A_{22}=a_2$, use $m=(a_1+a_2)/2$, $v=\sqrt{((a_1-a_2)/2)^2+c^2}$ and $\lambda_\pm=m\pm v$. In the logarithm use $\lambda_-=(a_1a_2-c^2)/\lambda_+$ for interval evaluation. For each operation $f=\log,\exp$ the exact matrix formula is
$$
f(A)=\frac{f(\lambda_+)+f(\lambda_-)}2 I+
\frac{f(\lambda_+)-f(\lambda_-)}{2v}(A-m I).
$$
Applying these rules in the order $S,H,B_0,B_1,Z,P,b,w,u,G$ gives the stated enclosures using the sum of the diagonal entries for the trace and $a_1b_1+2cd+a_2b_2$ for the trace product of symmetric matrices with entries $(a_1,c,a_2)$ and $(b_1,d,b_2)$. The positive $P_{12}$ implies $[P,Q]\ne0$, and the lower endpoint for $G$ proves the gap.

## Sources and scope for §§68–70

The corrected manuscript input is *petz-marginal-matched-gibbs-rare-flag-proof.txt*, SHA-256 `a7b106f56bfdec43bf3edea86c6880b3c9d09b87b610993cfc6448d311c91d4d`. Independent CLI audit *petz-marginal-matched-gibbs-rare-flag-review-01a1da1d-20261130*, attempt 1, checked the exact-marginal optimizer, ordered fidelity limits and marked testing result on the precursor with SHA-256 `3a67d9434e00aaaf100d82c9a9bdb1d7216065a9069db99cc3505b265de23422`. The count comparison uses the corrected $Np^2$ total-variation bound. The product identity and retained dimension are explicit above. The uniform one-copy estimate and finite witness were checked on the corrected input, including the original *petz-marginal-matched-gibbs-finite-qubit.py* interval replay and a separate rational enclosure computation.

The fixed-marginal variational problem draws on the prior *petz-constrained-pressure/proof.txt*. The earlier *petz-conditional-gibbs-retained-qubit-arbitrarily-small.txt* treats the multiplier fixed at $\log P-\log Q$. General C(2), C(3), strict-excess compression and upper sharpness of the rare-flag fidelity ratio remain outstanding. Formal coverage is outstanding.

## 追加锚（本行以下为增补区）

## 71. Sharp retained log-kernel bound and the pure endpoint

Use $P,Q,S,W,Y,g,r,a$ from Lemma 68.1. Put $T=\sqrt S\,Q^{-1/2}$, $\Delta=a-g$ and $B=g+r-2F(W,Y)$. Thus $\Delta$ and $B$ are the respective coefficients of the true minimum entropy loss and of $-2\log F(\Omega(t),R(t))$, with the coefficient limit taken at fixed faithful parameters. For positive matrices let $d_B(X,Z)^2=\operatorname{Tr}X+\operatorname{Tr}Z-2F(X,Z)$. The norm $\|\cdot\|_2$ below is Hilbert–Schmidt.

**Theorem 71.1 (Sharp fixed-spectrum positive-map constant).** Let $q_1,\ldots,q_m$ be the distinct eigenvalues of $Q$, and let $J=\mathbf 1\mathbf 1^\dagger$ for the vector of $m$ ones. Define

$$
\begin{aligned}
G_{ij}&=\sqrt{q_iq_j}\,\frac{\log q_i-\log q_j}{q_i-q_j}\quad(i\ne j),
& G_{ii}&=1,\\
c(Q)&=\mathbf 1^\dagger G^{-1}\mathbf 1 .
\end{aligned}
$$

Then $G>0$ and $1\le c(Q)\le m$. The smallest constant $c$ for which

$$
Q^{-1/2}ZQ^{-1/2}\ \preceq\ c\,\mathrm D\log_Q[Z]\qquad(Z\succeq0)
$$

is $c(Q)$, also when tested only on $Z>0$. In particular, $r\le c(Q)a$. When $g/a\to0$ the limsup of $B/\Delta$ is at most $c(Q)$ for fixed $Q$, and at most $m$ even when $Q$ varies with $m$ held fixed. For two distinct eigenvalues $c(Q)=2/(1+G_{12})$. If every distinct log-spectral separation diverges in absolute value at fixed $m$, then $c(Q)\to m$.

The resolvent formula of Theorem 68.2 expresses $G$ as the Gram matrix of $x\mapsto\sqrt{q_i}/(q_i+x)$ on $(0,\infty)$. Any linear dependence gives an identity of rational functions. Clearing denominators and evaluating at their distinct poles shows that all coefficients vanish. For the bound $G\succeq J/m$, specialize the frozen logistic Fourier Gram `PetzLogisticEvaluation.exact_gram_factorization` to frequencies $\log q_i$. Its entry at frequency difference $2s$ is $s/\sinh s$ with value one at zero, the displayed $G_{ij}$. The frozen `PetzLogisticEvaluation.weighted_evaluation` inequality bounds the squared modulus of the sum of any complex coefficients by $m$ times their $G$ quadratic form. Equivalently, the Gram factorization represents $G$ as the entrywise squared modulus of a unit-vector Gram. The weighted quadratic form is the squared Hilbert–Schmidt norm of a sum of rank-one projections with those coefficients. Its trace is their sum, so Hilbert–Schmidt Cauchy–Schwarz in dimension at most $m$ gives the same bound. [Frozen Gram and evaluation declarations](https://github.com/the-omega-institute/trureturing/blob/dev/Golden/Frozen/state/D5/S3/Analytic/PetzLogisticEvaluation.lean.json)

Congruence by $G^{-1/2}$ makes $cG\succeq J$ equivalent to dominance by $cI$ of the rank-one matrix with vector $G^{-1/2}\mathbf 1$. Its eigenvalue is $c(Q)$. The diagonal entries imply $c(Q)\ge1$. In spectral blocks, the two sides of the map inequality differ by the Schur multiplier $cG-J$ applied to $Q^{-1/2}ZQ^{-1/2}$. Factoring $cG-J$ as a sum of outer products writes the multiplier as a sum of congruences by operators scalar on each spectral block. Conversely, test on a rank-one $Z$ whose vector has a nonzero coordinate on one chosen line of each spectral block. Compression to these lines and inverse diagonal congruence recover $cG-J\succeq0$. Testing with $Z+\epsilon I$ and taking $\epsilon\downarrow0$ proves the faithful-input assertion.

Taking the trace against $P$ at $Z=S$ gives $r\le c(Q)a$. If $s=g/a<1$, then $B/\Delta\le(c(Q)+s)/(1-s)$ by positivity of $F$. The two limits follow. With two eigenvalues, $\mathbf 1$ is an eigenvector of $G$ of eigenvalue $1+G_{12}$. With diverging separations the off-diagonal $s/\sinh s$ tends to zero, so $G^{-1}\to I$.

**Theorem 71.2 (Sharp actual pure-endpoint coefficient).** Fix $Q>0$ on $\mathbb C^d$ with $d\ge2$, and take the rare-flag coefficient limit of Lemma 68.1 at each faithful tuple before taking $P_\eta=(1-\eta)vv^\dagger+\eta I/d$ to the pure state $vv^\dagger$, for a unit vector $v$ and fixed $S>0$. At this endpoint

$$
g=\exp\langle v,(\log S-\log Q)v\rangle,\quad
W=g\,vv^\dagger,\quad Y=Tvv^\dagger T^\dagger,\quad
a=\langle v,\mathrm D\log_Q[S]v\rangle .
$$

The endpoint coefficients satisfy $B\le c(Q)\Delta$. The supremum of $B/\Delta$ over positive-loss pure endpoints at this fixed $Q$ is $c(Q)$, also with $0<S\le Q$. Faithful tuples at the same fixed $Q$ approach this ratio with $g/a\to0$.

For convergence of $W$, use the decomposition into $\mathbb C v$ and its orthogonal complement in $\log P_\eta+\log S-\log Q$. The first diagonal entry tends to $\langle v,(\log S-\log Q)v\rangle$. The complementary block tends uniformly to $-\infty$ and the coupling stays bounded. By the variational lower bound for the top eigenvalue, the inverse gap to the complementary block tends to zero. The complementary eigenvector equation bounds the complementary component by the coupling norm times this inverse gap times the first component. The first eigenvector equation then gives convergence of the top eigenvalue to the finite diagonal limit. The min-max principle bounds all other eigenvalues above by the complementary maximum. Exponentiating gives $W\to gvv^\dagger$. The other limits follow from linearity in $P_\eta$ and continuity of root fidelity.

Put $u=\sqrt g$ and $\beta=\langle v,\mathrm D\log_{\sqrt Q}[\sqrt S]v\rangle$. The supporting tangent inequality for the operator-concave logarithm at $\sqrt Q$, evaluated on $\lambda\sqrt S$, gives $\log\lambda+\log u\le\lambda\beta-1$. At $\lambda=1/u$ this gives $\beta\ge u$. In a $Q$-eigenbasis, including when eigenvalues coincide, the log divided differences give

$$
\mathrm D\log_Q[\sqrt S\sqrt Q+\sqrt Q\sqrt S]
=2\,\mathrm D\log_{\sqrt Q}[\sqrt S].
$$

Also $\mathrm D\log_Q[Q]=I$. With $E=\sqrt S-u\sqrt Q$, it follows that

$$
\langle v,\mathrm D\log_Q[E^2]v\rangle=a+g-2u\beta\le a-g.
$$

Theorem 71.1 applied to $E^2$ bounds $\|(T-uI)v\|^2$ by $c(Q)\Delta$. The rank-one formula $F(W,Y)=u|\langle v,Tv\rangle|$ yields $B\le\|(T-uI)v\|^2$.

For sharpness when $m\ge2$, take $z=G^{-1}\mathbf 1$. On one chosen coordinate per spectral block take $v$ unit with all these coordinates nonzero, put $w_i=z_i/\overline{v_i}$ on those lines, and let $s=\sqrt Q w$. Choose $v$ with $s$ and $v$ nonparallel. In fact $z$ has at least two nonzero coordinates, since a single nonzero coordinate would make the corresponding column of $G$ constant while each off-diagonal is strictly below one. Varying the ratio of the magnitudes of two such $v_i$ ensures nonparallelism. For $S_\epsilon=ss^\dagger+\epsilon I$, after taking the pure endpoint at each fixed $\epsilon>0$, the log derivative and the Petz trace give

$$
a\longrightarrow z^\dagger Gz=c(Q),\qquad
r\longrightarrow|\mathbf 1^\dagger z|^2=c(Q)^2 .
$$

The component of $v$ orthogonal to $s$ gives a strictly positive weight on $\log\epsilon$ in $\langle v,\log S_\epsilon\,v\rangle$, so $g\to0$. The bound $F(W,Y)\le\sqrt{gr}$ yields the claimed ratio. If $m=1$, choose nonparallel $v,s$ with nonzero overlap, possible for $d\ge2$. Then $a=r$ with a positive limit and the same vanishing $g$ gives the ratio $1$. Positive scalar rescaling of $S$ multiplies $W,Y,a$ by the same scalar, so it permits $S\le Q$. At each fixed $S_\epsilon$ the endpoint is approached by faithful $P_\eta$. Taking these parameters successively gives faithful coefficients with positive loss and the stated small-$g/a$ behavior.

## 72. Mixed-state off-diagonal field and the weighted-amplitude obstruction

**Proposition 72.1 (Mixed-state off-diagonal field criterion).** For faithful $P,Q,S$, write $H=\log S-\log Q$. In an eigenbasis of $P$ diagonalize the compression of $H$ within each repeated eigenspace of $P$. Let $H_{\mathrm{diag}}$ be the diagonal in this basis, set $W_0=\exp(\log P+H_{\mathrm{diag}})$ and $e=g-\operatorname{Tr}W_0$. With $c=c(Q)$,

$$
\begin{aligned}
0\le e&\le \tfrac12 e^M\|H-H_{\mathrm{diag}}\|_2^2,\qquad
M=\max\{\lambda_{\max}(\log P+H_{\mathrm{diag}}),\lambda_{\max}(\log P+H)\},\\
\sqrt B&\le \sqrt e+\sqrt{c(\Delta+e)} .
\end{aligned}
$$

Consequently $[P,H]=0$ suffices for $B\le c\Delta$. For $\Delta>0$ and $\xi>0$, excess $B/\Delta>c+\xi$ requires

$$
\frac e\Delta >
\left(\frac{\xi}{\sqrt{c+\xi}+\sqrt{c(1+\xi)}}\right)^2 .
$$

For faithful $X,Z$ use the unnormalized relative entropy

$$
D_+(X\Vert Z)=\operatorname{Tr}X(\log X-\log Z)-\operatorname{Tr}X+\operatorname{Tr}Z .
$$

The trace of $W_0(H-H_{\mathrm{diag}})$ is zero, so $D_+(W_0\Vert W)=e$. To see that $d_B(X,Z)^2\le D_+(X\Vert Z)$, put $x=\operatorname{Tr}X$, $y=\operatorname{Tr}Z$, $f=F(X/x,Z/y)$ and $u=\sqrt{y/x}\,f$. Applying $D(X/x\Vert Z/y)\ge-2\log f$ and subtracting $d_B(X,Z)^2$ leaves a lower bound $2x(u-1-\log u)\ge0$.

Write $P=\sum_i p_i v_i v_i^\dagger$ in the chosen basis. The pair $W_0,Y$ is the mixture with weights $p_i$ of the pure endpoint pairs of Theorem 71.2 for the vectors $v_i$. The quantities $a$ and $\operatorname{Tr}W_0$ are the corresponding averages of $a_i$ and $g_i$. Joint concavity and homogeneity of root fidelity give joint convexity of $d_B^2$, so $d_B(W_0,Y)^2\le c(a-\operatorname{Tr}W_0)$. In dimension one the endpoint pairs agree and this bound holds directly. For amplitude factors $X=AA^\dagger$, $Z=DD^\dagger$, singular value decomposition gives $d_B(X,Z)=\min_U\|A-DU\|_2$ over complex unitaries $U$. Indeed the cross-term maximum is $\|A^\dagger D\|_1=F(X,Z)$ by unitary polar factorizations, including rank-deficient factors by unitary extension. Composing the minimizing unitaries gives the triangle inequality, yielding the bound on $\sqrt B$. When $[P,H]=0$ the chosen basis gives $e=0$. For $\Delta>0$, divide the bound by $\sqrt\Delta$. The increasing function $x+\sqrt{c(1+x^2)}$ on $x\ge0$ takes the value $\sqrt{c+\xi}$ at $x=\xi/(\sqrt{c+\xi}+\sqrt{c(1+\xi)})$. This yields the excess criterion.

For the upper bound on $e$, let $V=H-H_{\mathrm{diag}}$ and $A(s)=\log P+H_{\mathrm{diag}}+sV$. The first derivative of $\operatorname{Tr}\exp A(s)$ at zero is $\operatorname{Tr}W_0V=0$. At $s\in[0,1]$ its second derivative is $\operatorname{Tr}V\,\mathrm D\exp_{A(s)}[V]$. In an eigenbasis of $A(s)$, each squared entry of $V$ carries an exponential divided difference bounded above by $e^M$, since the largest eigenvalue on the segment is at most $M$. Integrating that bound with weight $1-s$ gives the estimate.

**Proposition 72.2 (Faithful counterexample to the weighted-amplitude inequality).** Let $M_P=\sqrt Q\,\mathrm D\log_Q[P]\sqrt Q$. The proposed inequality

$$
\min_{XPX^\dagger=W}\operatorname{Tr}((T-X)M_P(T-X)^\dagger)\le\Delta
$$

fails at faithful real qubit matrices with $0<S\le Q$ and $31/1000<\Delta<32/1000$. At the tuple below the left side exceeds $\Delta+1/100$ even with $X$ complex. The motivation for this sufficient condition is $P\preceq c(Q)M_P$ by Theorem 71.1 and the Bures minimum over the same $X$ weighted by $P$.

Take

$$
\begin{aligned}
q&=1/500000,& Q&=\operatorname{diag}(q,1-q),
& u&=(37,-5)^{\mathsf T}/\sqrt{1394},& v&=(2,-17)^{\mathsf T}/\sqrt{293},\\
P&=(1-2/5000000)uu^\dagger+I/5000000,&
D&=(1-2/15625)vv^\dagger+I/15625,& S&=\sqrt Q\,D\sqrt Q .
\end{aligned}
$$

Both $P$ and $Q$ have trace one, and $0<D<I$, so $Q-tS>0$ for $0<t<1$. In this eigenbasis of $Q$, the entries of $M_P$ are $G_{ij}P_{ij}$ from Theorem 71.1. Self-adjointness of the log derivative in the trace pairing follows from its resolvent integral. Thus $\operatorname{Tr}(TM_PT^\dagger)=\operatorname{Tr}(M_PD)=a$. Faithfulness gives exactly the admissible matrices $X=\sqrt W\,U P^{-1/2}$ with $U$ unitary. Put $C=P^{-1/2}M_PP^{-1/2}$ and $L=\sqrt W\,T M_PP^{-1/2}$. Expanding the objective and subtracting $\Delta$ gives

$$
\operatorname{Tr}(W U C U^\dagger)+g-2\operatorname{Re}\operatorname{Tr}(LU^\dagger)
\ \ge\
\lambda_{\max}(W)\lambda_{\min}(C)+\lambda_{\min}(W)\lambda_{\max}(C)+g-2\|L\|_1 .
$$

The squared moduli of $U$ between the two eigenbases make a doubly stochastic matrix, so the least possible trace pairing uses opposite eigenvalue order. Trace-norm duality bounds the cross term for every complex unitary.

The interval replay uses `mpmath` 1.3.0 with `iv.dps = 75` and constructs the displayed rational projectors directly as $ww^{\mathsf T}/(w^{\mathsf T}w)$ for the integer vectors. For a real symmetric $2\times2$ matrix $A$, compute the midpoint $m=\operatorname{Tr}A/2$, radius $v=\sqrt{((A_{11}-A_{22})/2)^2+A_{12}^2}$ and $\lambda_+=m+v$. Use $\lambda_-=\det A/\lambda_+$ for positive matrices and $m-v$ for the Gibbs exponent. Apply the interpolation formula of §70 for $\log$, $\exp$, $x\mapsto\sqrt x$, $x\mapsto1/\sqrt x$ and $x\mapsto e^{x/2}$. Evaluate $S$, $\log P$, $\log S$, $\log Q$, then the exponent $\log P+\log S-\log Q$ and its exponentials at scales $1$ and $1/2$ to obtain $W$ and $\sqrt W$. Obtain $M_P$ directly by the log-kernel entries. Compute $T,C,L$ with the positive square roots and the inverse square root of $P$. Evaluate $\|L\|_1$ as $\sqrt{\sum_{i,j}|L_{ij}|^2+2|\det L|}$ by the two singular values. Use the same eigenvalue formulas on $W$ and $C$ in the displayed lower bound and compute $\Delta=\operatorname{Tr}(M_PD)-g$. All operations use outward interval arithmetic. Rounding the resulting enclosures outwards gives the lower-bound expression in $(0.01000684858927,0.01000684858928)$ and $\Delta$ in $(0.03162802454220,0.03162802454222)$. The archived script replays these inequalities with `PYTHONDONTWRITEBYTECODE=1 python3 counterexample.py`.

## 73. Sharp constant two in the hierarchical qubit reference

**Theorem 73.1 (Hierarchical bound for every fixed faithful qubit pair).** Fix a faithful qubit density $P$ and a faithful effect $0<D\le I$ with

$$
D=\begin{pmatrix}u&h\\\bar h&v\end{pmatrix},\qquad
Q_q=\operatorname{diag}(q,1-q),\qquad S_q=\sqrt{Q_q}D\sqrt{Q_q}.
$$

Allow complex entries in both $P$ and $D$. At each $q$ take the rare-flag first variations from Lemma 68.1. Both coefficients converge as $q\downarrow0$ at fixed $P,D$. Write $B_*=\lim_{q\downarrow0}B_q$ and $\Delta_*=\lim_{q\downarrow0}\Delta_q$. Then $B_*\le2\Delta_*$, with strict inequality at every such pair with $\Delta_*>0$. The supremum over those fixed faithful pairs of $B_*/\Delta_*$ is $2$. At intensity scale $\lambda$, the limiting marked-Poisson root affinity is $\exp(-\lambda B_*/2)\ge\exp(-\lambda\Delta_*)$, with the same sharp coefficient on the scale of minus twice the log of root affinity per unit total minimum entropy loss.

Let $k=\det D=uv-|h|^2>0$ and set

$$
C=\operatorname{diag}(\sqrt{k/v},\sqrt v),\qquad
L=\begin{pmatrix}\sqrt{k/v}&0\\\bar h/\sqrt v&\sqrt v\end{pmatrix}.
$$

The positive square root of $S_q$ is $(S_q+\sqrt{\det S_q}\,I)/\sqrt{\operatorname{Tr}S_q+2\sqrt{\det S_q}}$ by Cayley–Hamilton. After right multiplication by $Q_q^{-1/2}$ the entries in row order in its numerator are

$$
\sqrt q\,u+\sqrt{(1-q)k},\quad \sqrt q\,h,\quad
\sqrt{1-q}\,\bar h,\quad \sqrt{1-q}\,v+\sqrt{qk}.
$$

The denominator tends to $\sqrt v$, so $T_q\to L$, $L^\dagger L=D$, and $Y_q\to Y_*=LPL^\dagger$. The two eigenvalues of $S_q$ are $v+O(q)$ and $qk/v+O(q^2)$, by its trace and determinant and the two-dimensional eigenvalue formula. The explicit larger spectral projector differs from the projection on the second axis by $O(\sqrt q)$ off-diagonal and $O(q)$ on the diagonal. In $\log S_q$ the projector error is multiplied by the log eigenvalue difference, so it is $O(\sqrt q\,|\log q|)$. Subtracting $\log Q_q$ leaves the limit $\log C^2$. Thus $W_q\to W_*=\exp(\log C^2+\log P)$. The log derivative has diagonal entries $u,v$ on $S_q$ and the off-diagonal entries of $D$ multiplied by $\sqrt{q(1-q)}\log((1-q)/q)/(1-2q)\to0$. Therefore $a_q\to a_*=\operatorname{Tr}P\operatorname{diag}(u,v)$. Also $r_q=\operatorname{Tr}PD$. Continuity of root fidelity gives $B_*=d_B(W_*,Y_*)^2$ and $\Delta_*=a_*-g_*$, where $g_*=\operatorname{Tr}W_*$.

For Hermitian $A,H$ with $H$ having at most two eigenvalues, the exponential overlap satisfies

$$
\operatorname{Re}\operatorname{Tr}\bigl(e^{(A+H)/2}e^{A/2}e^{H/2}\bigr)
\ \ge\ \operatorname{Tr}e^{A+H}.
$$

To prove it, remove a scalar from $H$, which scales both sides equally, and write $H=bE$ for a projection $E$. The scalar case $b=0$ gives equality. For $b\ne0$ put $J=A+H$ and $f(s)=\operatorname{Tr}(e^{sJ}e^{(1-s)A})$. In eigenbases $(x_i)$ and $(y_j)$ of $J$ and $A$, respectively, let $\rho_{ij}$ be their eigenvalue differences and let $a_j$ be the eigenvalues of $A$. Then

$$
f''(s)-bf'(s)=\sum_{i,j} k_{ij}e^{s\rho_{ij}},\qquad
k_{ij}=|\langle x_i,y_j\rangle|^2 e^{a_j}\rho_{ij}(\rho_{ij}-b).
$$

The identity $\langle x_i,H y_j\rangle=\rho_{ij}\langle x_i,y_j\rangle$ gives $f'(s)=\operatorname{Tr}(e^{sJ}H e^{(1-s)A})$ and $f''(s)=\operatorname{Tr}(e^{sJ}H e^{(1-s)A}H)$. At each endpoint, $H^2=bH$ and cyclicity give $f''-bf'=0$. Thus the signed sum of any affine function of $e^{\rho_{ij}}$ with coefficients $k_{ij}$ vanishes. Subtract from $y^s$ the secant joining its values at $1,e^b$. For $0<s<1$ the difference is nonnegative inside the interval and nonpositive outside, while $k_{ij}$ has the opposite signs on those sets. Hence $f''-bf'\le0$. The inequality is strict for $[A,H]\ne0$ because $\langle x_i,[A,J]y_j\rangle=\rho_{ij}(\rho_{ij}-b)\langle x_i,y_j\rangle$. Integrating the monotonicity of $e^{-bs}f'(s)$ from $1/2$ to $1$ gives $f(1)\le f(1/2)+(e^{b/2}-1)f'(1/2)/b$. Substitution of the exponential of $bE$ proves the overlap bound.

Apply the overlap to $A=\log C^2$, $H=\log P$. With $Y_0=CPC$ and $a_0=\operatorname{Tr}Y_0$, it gives $F(W_*,Y_0)=\|\sqrt{W_*} C\sqrt P\|_1\ge g_*$. The upper bound $\sqrt{g_*a_0}$ on this fidelity gives $a_0\ge g_*$, and $d_B(W_*,Y_0)^2\le a_0-g_*$. Using amplitudes $C\sqrt P,L\sqrt P$ gives

$$
d_B(Y_0,Y_*)^2\le\|(L-C)\sqrt P\|_2^2=|h|^2 P_{11}/v=a_*-a_0 ,
$$

where $P_{11}$ is the first diagonal entry. The Bures triangle inequality and $(\sqrt{x}+\sqrt{y})^2\le2(x+y)$ give $B_*\le2(a_*-g_*)$. If $h\ne0$, the amplitude cross product $\sqrt P C L\sqrt P$ is invertible and non-Hermitian, since $CL$ is triangular with a nonzero lower off-diagonal entry. For an invertible matrix $M$, equality in $\operatorname{Re}\operatorname{Tr}M\le\|M\|_1$ forces its unitary polar factor to be the identity, by expanding the trace in an eigenbasis of $|M|$. Hence the chosen amplitudes give a strictly larger cost than the Bures minimum, yielding strictness in the bound for $B_*$. If $h=0$, then $L=C$ and $B_*\le\Delta_*$, which gives strictness against $2\Delta_*$ whenever $\Delta_*>0$.

For sharpness let $D_\epsilon$ have diagonal $1/2$ and off-diagonal $1/2-\epsilon$, and let $P_\eta$ have eigenvalues $1-\eta,\eta$ on the symmetric and antisymmetric unit vectors, respectively, with $0<\epsilon,\eta<1/2$. First take $q\downarrow0$ at each fixed pair. Then at fixed $\eta$ take $\epsilon\downarrow0$. The limit of $C^2$ is $\operatorname{diag}(0,1/2)$, with its first entry before the limit equal to $2\epsilon(1-\epsilon)$, and $L$ tends to the matrix with zero first row and second row $(1,1)/\sqrt2$. Thus $Y_*\to(1-\eta)E_{22}$. The first diagonal of $\log P_\eta+\log C^2$ tends to $-\infty$, the second stays at $\log(1/2)+(\log(1-\eta)+\log\eta)/2$, and the coupling is fixed. The eigenvalue and projector argument of Theorem 71.2 gives $W_*\to\tfrac12\sqrt{\eta(1-\eta)}\,E_{22}$. Since $a_*=1/2$, subsequently taking $\eta\downarrow0$ gives $B_*\to1$ and $\Delta_*\to1/2$. This approaches $2$ by fixed faithful pairs evaluated after the $q$ limit. The affinity identity of §69 gives the stated normalization at scale $\lambda$, where the total loss tends to $\lambda\Delta_*$.

## 74. Physical environment thinning and reverse deficiency

**Theorem 74.1 (Ordered-limit deficiency of physical thinning before recovery).** For the faithful two-flag setup of Lemma 68.1, let $\mathcal T_\alpha$, $0\le\alpha\le1$, dephase the flags and retain a rare flag with probability $\alpha$, sending its other outcomes to the common flag. It acts by the identity on the retained space. Apply it to the joint optimizer and joint reference, and compute ordinary Petz with the new reference $\sigma(\alpha t)$. Let $\mathcal E_\alpha(t,N)$ be the binary experiment with labels $(\mathcal T_\alpha\Omega(t))^{\otimes N}$ and $R(\alpha t)^{\otimes N}$. For experiments $\mathcal E,\mathcal F$, write $\delta(\mathcal E\to\mathcal F)$ for the infimum, over label-independent channels, of the maximum label error measured by half the trace norm.

Along the family of Theorem 68.2, first take $t\downarrow0$ with $Nt\to\lambda\in(0,\infty)$ at each fixed faithful tuple. Then take $\delta_{\rm family}\downarrow0$, $\eta\downarrow0$, $z\downarrow0$ in that order, where $\delta_{\rm family}$ denotes the parameter $\delta$ of that theorem. In these ordered limits

$$
\begin{aligned}
\delta(\mathcal E_\alpha(t,N)\to\mathcal E_1(t,N))
&\longrightarrow \frac{e^{-\alpha\lambda}-e^{-\lambda}}{1+e^{-\alpha\lambda}},\\
\delta(\mathcal E_1(t,N)\to\mathcal E_\alpha(t,N))&\longrightarrow 0 .
\end{aligned}
$$

The original and thinned input-reference pairs have limiting total entropy losses $\lambda/d$ and $\alpha\lambda/d$, respectively, with retained dimension $d^N$ at the product stage.

Write the rare block of $\Omega(t)$ as $tW_t$, where $W_t$ is analytic at zero and $W_{t=0}=W$ by Lemma 68.1. Then

$$
\mathcal T_\alpha\Omega(t)=\alpha t W_t\oplus(P-\alpha t W_t),\qquad
\mathcal T_\alpha\sigma(t)=\sigma(\alpha t).
$$

The retained marginals are $P,Q$. Recomputing ordinary Petz gives rare block $\alpha tY$ and the common block from the reference $Q-\alpha tS$, with supported value $0\oplus P$ when $\alpha=0$. Let $\Delta_\alpha(t)=D(\mathcal T_\alpha\Omega(t)\Vert\sigma(\alpha t))-D(P\Vert Q)$. The variational identity from Lemma 68.1 gives

$$
\Delta_\alpha(t)=b(\alpha t)+D(\mathcal T_\alpha\Omega(t)\Vert\Omega(\alpha t)).
$$

At zero thinning parameter the discrepancy is zero. Otherwise the last entropy splits as the sum of blockwise $D_+$ terms. Its rare term is $\alpha t\,D_+(W_t\Vert W_{\alpha t})$. In a fixed positive neighborhood of $W$, smoothness and vanishing first derivative at coincident arguments bound $D_+$ by a constant times the squared Hilbert–Schmidt difference. Analyticity gives $W_t-W_{\alpha t}=O((1-\alpha)t)$ there. The common difference is $O(\alpha(1-\alpha)t^2)$ in a fixed positive neighborhood of $P$. Thus the discrepancy is $O(\alpha(1-\alpha)^2t^3)$ uniformly in $\alpha$ at fixed faithful parameters. This proves $\Delta_\alpha(t)=\alpha t(a-g)+O(\alpha t^2)$, and data processing gives $\Delta_\alpha(t)\le b(t)$. Relative entropy additivity gives total loss $N\Delta_\alpha(t)$ for the thinned product pair.

At fixed faithful parameters the common two-way channels of Theorem 69.1 apply at each $\alpha$ to the marked Poisson experiment with means $\alpha\lambda g,\alpha\lambda r$ and marks $W/g,Y/r$. Extract the count and ordered marks, or in reverse place those marks in a uniform subset and fill the other positions with $P$. The physical rare probabilities are $\alpha t\operatorname{Tr}W_t$ and $\alpha tr$, so binomial-to-Poisson replacement and the expected error of substituting rare marks each cost $O(Nt^2)$ in full trace norm. Replacing the limiting means contributes $O(|Nt-\lambda|)$ in addition to this error. The normalized common blocks equal $P+O(t)$ uniformly in $\alpha$ and have root fidelity $1-O(t^2)$ with $P$, by smoothness and the zero trace of the variation. Their tensor replacement costs $O(\sqrt N\,t)$. The same argument for $(\mathcal T_\alpha R(t))^{\otimes N}$ and $R(\alpha t)^{\otimes N}$ yields full trace error $O(\sqrt N\,t)$, since the rare blocks and flag probabilities agree and both common blocks have the stated fidelity estimate. All these bounds are uniform in $\alpha$ at fixed faithful matrices. In the marked limit, independently retaining each mark with probability $\alpha$ and keeping the retained order is a common channel giving precisely the thinned laws.

In the outer limits, the original count reduces to zero under the first label and $\operatorname{Pois}(\lambda)$ under the second. The thinned count has the same first label and $\operatorname{Pois}(\alpha\lambda)$ under the second. At the first outer step the weights and normalized marks converge at fixed $\eta,z$ by the rank-one compression of $W$ in Theorem 68.2 and continuity of $Y$. Poisson coupling and telescoping of the marks give trace-norm convergence of these marked laws. For the subsequent limit $g\to0$, $r\to1$, discard marks and restore by preparing the second label's mark at positive counts. The full trace error in both directions is bounded by $2\max\{1-e^{-\lambda g},\,\lambda|r-1|\}$ uniformly in $\alpha$. By contractivity and composition of the common channels, the change in one-way deficiency is bounded by the sum of each experiment's two-way simulation error measured in half trace norm. The limits of the losses follow from $\lim(a-g)=1/d$ in the stated order.

Each vacuum-versus-Poisson experiment is equivalent to its readout of positive count. A common reverse channel prepares zero from the zero report and draws from the second label's conditional positive count law at the other report. If the intensity is zero, that preparation may be arbitrary. Put $p=e^{-\alpha\lambda}$ and $q=e^{-\lambda}$. Apply the frozen `BinaryPointMassDeficiency.finite_deficiency_binary_point_mass` theorem on two observations with common zero atom. Its source experiment has rows $(1,0),(p,1-p)$, its target rows $(1,0),(q,1-q)$, and the Lean deficiency takes the target first. The exact value is $\max\{0,(p-q)/(1+p)\}$. For the scalar calculation, a kernel sends zero to positive with probability $u$ and positive to positive with probability $v$. The first label has error $u$, and the second error is at least $p-q-pu$ since $v\le1$. The maximum is minimized at $u=(p-q)/(1+p)$, $v=1$, attaining equality. The forward deficiency vanishes by Poisson thinning. Total variation on these diagonal laws is half the full trace norm. Dephasing any quantum output makes it classical with no increase in error, so the classical formula gives the quantum infimum as well. [Frozen binary point-mass declaration](https://github.com/the-omega-institute/trureturing/blob/dev/Golden/Frozen/state/D5/S3/Estimation/SequentialDecisionRisk/BinaryPointMassDeficiency.lean.json)

## Sources and scope for §§71–74

The supplement uses the follow-up research proofs `petz-fixed-spectrum-rare-flag/proof.txt` (SHA-256 `f5007eef4f53d9c8888e5a06c17b92d31b6f96f0abacaa83f686c3ce91c45c6d`), `petz-marginal-matched-gibbs-hierarchical-sharp-two.txt` (`27efe0cfc7518b33b911cab42a94b56b4ae7982a0a544ec180f8db29d7b1f758`), and `petz-physical-rare-flag-thinning-transfer.txt` (`57d77c95eb722637c35552d8c94effd8394d9145188c5b9701cd8dbfc8e59f4c`). The first proof draws on Oracle task `2c7fc80f-504e-4653-ba52-029b4f83a4d4` for the log-kernel bound and pure endpoint, and the hierarchical proof uses the two-level overlap from §1 of `petz-binary-commuting-output-ordinary-six-proof.txt`. The log-kernel argument uses Vybíral's correlation Schur-square bound and the logarithmic derivative discussed by Sutter, Berta and Tomamichel. [Correlation Schur square](https://arxiv.org/abs/1909.11726) · [Logarithmic derivative](https://arxiv.org/abs/1604.03023)

Independent reviews `petz-fixed-spectrum-rare-flag-review-01a1da1d-20261130` and `petz-marginal-matched-gibbs-hierarchical-review-01a1da1d-20261130` approved the stated scopes in their respective attempt 1 envelopes (SHA-256 `2ebb722ba8583627bf42d18975703e95a5b50a3b680a3b6801fea487a74bbdf3` and `4245039c533833c00c8ef54b73585d546db38da330282ae713ddd6f1e552d645`). The former independently replayed `counterexample.py` (SHA-256 `2e51bc64d1369ee6c141e4e273b6fc64e6dec44727f4137c8831b6a02116473b`) and checked the physical thinning and exact finite point-mass instantiation. The latter supplies the strict inequality at each fixed positive-loss faithful qubit pair in the hierarchy.

For arbitrary faithful mixed $P$ the fixed-spectrum inequality $B\le c(Q)\Delta$ remains open, as does the universal finite-$q$ mixed-state coefficient bound. The unrestricted output-rank constants $C(2)$ and $C(3)$ for the squared full trace-norm score remain open. The thinning identity for deficiency is an ordered-limit statement, with small-$t$ bounds at fixed faithful matrices. Formal coverage of the new claims is outstanding.

## 追加锚（本行以下为增补区）

## 75. Exact finite marginal Gibbs matching

**Theorem 75.1 (Global matching and exact fibre optimizer).** Let $\sigma>0$ be a density on finite complex spaces $R\otimes E$, write $V H=H\otimes I_E$, let $V^\dagger=\operatorname{Tr}_E$ for the Hilbert–Schmidt pairing, and put $Q=V^\dagger\sigma$. Use natural logarithms. For a retained density $P$, let $\ell(P)$ be the infimum of $D(\rho\Vert\sigma)-D(P\Vert Q)$ over joint states with marginal $P$. For $P>0$ there is a unique Hermitian field $H(P)$ such that $\Omega(P)=\exp(\log\sigma+VH(P))$ has marginal $P$. The matching map and its inverse extend analytically between all Hermitian fields and the positive definite cone of arbitrary mass. For every trial state on the fibre,

$$
D(\rho\Vert\sigma)-D(P\Vert Q)
 =D(\rho\Vert\Omega(P))+\ell(P),\qquad
\ell(P)=\operatorname{Tr}P[H(P)-\log P+\log Q].
$$

For singular $P$ with support $\Pi$, the unique optimizer has support exactly $\operatorname{ran}\Pi\otimes E$. On that space the same construction uses the compression of $\log\sigma$ as the reference logarithm and matches the faithful restriction of $P$. The identity with the relative entropy to the optimizer continues to hold for all trials on this support.

For a positive definite marginal of mass $a>0$, minimize $F_P(H)=\operatorname{Tr}\exp(\log\sigma+VH)-\operatorname{Tr}PH$. The exponential derivative and cyclicity give $\mathrm dF_P(H)[K]=\operatorname{Tr}[(V^\dagger\Omega-P)K]$, where $\Omega=\exp(\log\sigma+VH)$. Define the positive Hilbert–Schmidt operator $\mathcal K_X(B)=\int_0^1 X^s B X^{1-s}\,\mathrm ds$. The second derivative is $\langle VK,\mathcal K_\Omega VK\rangle$. In an eigenbasis of $\Omega$ its coefficients are strictly positive logarithmic means, hence $F_P$ is strictly convex. Write $M,m$ for the extreme eigenvalues of $H$ and $c,p$ for the least eigenvalues of $\sigma,P$. The maximum eigenvalue of $\log\sigma+VH$ is at least $\log c+M$. Also $\operatorname{Tr}P(MI-H)\ge p(M-m)$. Thus $F_P(H)\ge c e^M-aM+p(M-m)$. Sublevels bound $M$ from both sides and then bound $M-m$. The minimum exists by compactness and is unique by strict convexity. Stationarity gives the physical marginal. The derivative of the matching map is $J=V^\dagger\mathcal K_\Omega V>0$ and is invertible. The local analytic inverses agree by uniqueness and cover the positive cone.

Trace expansion on the fibre gives the displayed identity for normalized states, with singular trials allowed by continuity of $x\log x$. Klein's inequality gives uniqueness. At singular $P$ every feasible state $\rho$ has zero trace against $(I-\Pi)\otimes I_E$, so its square root annihilates the complementary space. Restrict the minimization to $\operatorname{ran}\Pi\otimes E$ and run the same argument with positive reference $\exp((\Pi\otimes I_E)\log\sigma(\Pi\otimes I_E)|_{\operatorname{ran}\Pi\otimes E})$, whose mass need not be one. The compressed logarithm is exactly the linear term of the original objective on this support. This also gives the fibre identity by trace expansion there. For the two-flag path of Lemma 68.1, the global field agrees with the local matching branch at small positive rare weight and extends it analytically throughout the positive interval $t>0$, $Q-tS>0$.

## 76. Modular Hessian and affine equality

**Theorem 76.1 (Hessian and ordinary Petz tangent).** In Theorem 75.1 let $P>0$ have trace one, put $\Omega=\Omega(P)$, and take a traceless Hermitian tangent $T$. Set $G=\mathcal K_P^{-1}T$, $W=(\mathcal K_P-J)G$. Then

$$
\begin{aligned}
\mathrm d\ell(P)[T]&=\operatorname{Tr}T[H(P)-\log P+\log Q],\\
\mathrm d^2\ell(P)[T,T]
 &=\langle T,(J^{-1}-\mathcal K_P^{-1})T\rangle
 =\langle G,(\mathcal K_P-J)G\rangle+\langle W,J^{-1}W\rangle .
\end{aligned}
$$

Both terms in the last expression are nonnegative. Its vanishing is equivalent to

$$
\Omega^{iu}(G\otimes I_E)\Omega^{-iu}
  =(P^{iu} G P^{-iu})\otimes I_E\qquad(u\in\mathbb R),
$$

and also to $V^\dagger\mathcal R_\Omega(T)=T$, where for any faithful joint state $X$ with marginal $P_X$ the ordinary Petz map is

$$
\mathcal R_X(B)=X^{1/2}V(P_X^{-1/2}BP_X^{-1/2})X^{1/2}.
$$

In a null direction the joint optimizer tangent equals $\mathcal R_\Omega(T)$.

Differentiating the value formula, $\operatorname{Tr}P\,\mathrm dH=0$ follows by differentiating $\operatorname{Tr}\exp(\log\sigma+VH)=1$. The eigenbasis formula for $\mathrm D\log_P$ gives $\operatorname{Tr}P\,\mathrm D\log_P[T]=\operatorname{Tr}T=0$. The derivatives of matching and of the logarithm are $J^{-1}$ and $\mathcal K_P^{-1}$, respectively. The joint tangent is $\mathcal K_\Omega VJ^{-1}T$. Expanding $T=JG+W$ in the inverse quadratic proves the second equality.

On the complex Hilbert–Schmidt spaces write $L_XB=XB$, $R_XB=BX$, and $\Delta_X=L_XR_X^{-1}$. The map $U=R_\Omega^{1/2}VR_P^{-1/2}$ satisfies $U^\dagger U=I$ and $U^\dagger\Delta_\Omega U=\Delta_P$ by $V^\dagger R_\Omega V=R_P$ and $V^\dagger L_\Omega V=L_P$. For $f(x)=\int_0^1 x^s\,\mathrm ds$, one has $\mathcal K_X=R_X f(\Delta_X)$. Hence $\mathcal K_P-J=R_P^{1/2}[f(\Delta_P)-U^\dagger f(\Delta_\Omega)U]R_P^{1/2}$. For $t>0$ put $S_t=\Delta_\Omega+tI$, $B_t=\Delta_P+tI$. Expansion of the square, using $U^\dagger S_t U=B_t$, yields

$$
\langle b,[U^\dagger S_t^{-1}U-B_t^{-1}]b\rangle
 =\|S_t^{1/2}(S_t^{-1}U b-U B_t^{-1}b)\|_2^2 .
$$

In the scalar beta integral $x^s=(\sin(\pi s)/\pi)\int_0^\infty t^{s-1}x/(x+t)\,\mathrm dt$ for $0<s<1$, the identity terms cancel in the compression defect. The remaining integrand is nonnegative, so Tonelli's theorem and $\int_0^1(\sin(\pi s)/\pi)t^s\,\mathrm ds=(t+1)/((\log t)^2+\pi^2)$ give the exact remainder

$$
\langle G,(\mathcal K_P-J)G\rangle
 =\int_0^\infty \frac{t+1}{(\log t)^2+\pi^2}
      \|S_t^{1/2}(S_t^{-1}U b-U B_t^{-1}b)\|_2^2\,\mathrm dt,
 \qquad b=R_P^{1/2}G .
$$

If the Hessian vanishes, the positive weight and continuity give $S_t^{-1}Ub=UB_t^{-1}b$ for every $t>0$. Expanding for large $t$ gives $\Delta_\Omega^j Ub=U\Delta_P^j b$ for each $j\ge0$. Polynomial interpolation on the combined finite spectra gives intertwining on this vector for every spectral function. Apply $x^{iu}$ and cancel $R_\Omega^{1/2}$ to get the stated modular identity. Conversely, differentiate that identity in $u$ and interpolate on the logarithmic spectra to recover the resolvent identities. Zero in the remainder gives $(\mathcal K_P-J)G=0$ by positivity, so $J^{-1}T=G$.

For the null tangent, apply modular intertwining to $x^{-1/2}f(x)$. The identity $X^{-1/2}\mathcal K_X(B)X^{-1/2}=\Delta_X^{-1/2}f(\Delta_X)B$ gives $\mathcal K_\Omega(VG)=\mathcal R_\Omega(T)$, with marginal $T$. Conversely, let $\mathcal C_X=L_X^{1/2}R_X^{1/2}$ and $B=\mathcal C_P^{-1}T$. If $V^\dagger\mathcal R_\Omega(T)=T$, then $V^\dagger\mathcal C_\Omega V B=\mathcal C_P B$. The compression identity and beta integral for $f(x)=x^{1/2}$ give the same nonnegative resolvent integral, now with weight $t^{1/2}/\pi$, and zero defect on $B$. This gives spectral intertwining on $B$. Applying a spectral function to that vector preserves intertwining, in particular for $G=\mathcal K_P^{-1}\mathcal C_P B=(\Delta_P^{1/2}/f(\Delta_P))B$.

**Proposition 76.2 (Finite displacement and the whole equality line).** For faithful retained densities $P_0,P_1$ write $\Omega_i=\Omega(P_i)$ and $g_0=H(P_0)-\log P_0+\log Q$. The Bregman gap of the minimal loss is

$$
\begin{aligned}
\ell(P_1)-\ell(P_0)-\operatorname{Tr}(P_1-P_0)g_0
 &=D(\Omega_1\Vert\Omega_0)-D(P_1\Vert P_0)\\
 &=\int_0^1(1-s)\,\mathrm d^2\ell(P_0+s(P_1-P_0))[P_1-P_0,P_1-P_0]\,\mathrm ds.
\end{aligned}
$$

Equality to zero holds exactly when $\Omega_1=\mathcal R_{\Omega_0}(P_1)$. A traceless Hermitian $T$ is Hessian-null at $P_0$ exactly when a faithful point $P_0+uT$, $u\ne0$, has zero Bregman gap from $P_0$. In that case $\Omega(P_0+uT)=\mathcal R_{\Omega_0}(P_0+uT)$ and the entropy gap on the right vanishes for every $u$ with $P_0+uT$ a density, including singular endpoints.

Trace expansion gives $D(\Omega_1\Vert\Omega_0)=\operatorname{Tr}P_1[H(P_1)-H(P_0)]$. Subtract the retained entropy and use Theorem 75.1 for the first identity. Taylor's formula gives the integral and the Petz equality criterion gives the stated finite equality. Write $P_u=P_0+uT$. If $T$ is null, Theorem 76.1 gives $V^\dagger\mathcal R_{\Omega_0}(T)=T$. The state $\rho_u=\mathcal R_{\Omega_0}(P_u)$ has marginal $P_u$ by linearity. Data processing for the trace-preserving Petz map and the physical partial trace gives $D(\rho_u\Vert\Omega_0)=D(P_u\Vert P_0)$. On this fibre $D(\rho\Vert\sigma)-D(\rho\Vert\Omega_0)=\operatorname{Tr}P_u H(P_0)$ is constant. Data processing therefore gives minimality of $\rho_u$ and Theorem 75.1 gives uniqueness, with the support restriction at a singular endpoint. Conversely, finite equality at one faithful point with $u\ne0$ gives $\Omega(P_u)=\mathcal R_{\Omega_0}(P_u)$. Taking the marginal and using linearity yields fixation of $T$, hence Hessian nullity.

**Example 76.3 (Original reference in a Hessian-null direction).** On two qubits take the Pauli matrices $Y,Z$, put $A=Z\otimes Z/\sqrt2$, $F=Y/\sqrt2$, and set

$$
\Omega=e^A/[4\cosh(1/\sqrt2)],\qquad
\sigma=e^{A-F\otimes I}/[4\cosh 1],\qquad P=I/2,\qquad T=Z/2 .
$$

The marginal of $\Omega$ is $P$ and its matching field is $F+\log(\cosh 1/\cosh(1/\sqrt2)) I$. The modular condition holds since $\Omega$ commutes with $Z\otimes I$ and $G=Z$. For the original reference, $Q=(I-bY)/2$ with $b=\tanh(1)/\sqrt2$, and $Q^{-1/2}TQ^{-1/2}=Z/\sqrt{1-b^2}$. In the two $Z_E$ blocks the exponent of $\sigma$ is $K_j=(jZ-Y)/\sqrt2$ for $j=\pm1$, with $K_j^2=I$. In the square-root sandwich the terms $\{K_j,Z\}$ and $K_j ZK_j$ cancel upon summing, leaving $2\cosh^2(1/2)Z$ before normalization. Thus

$$
V^\dagger\mathcal R_\sigma(T)=\frac{1+\cosh 1}{\sqrt{2(1+\cosh^2 1)}}\,T .
$$

The coefficient is strictly less than one because the squared denominator exceeds the squared numerator by $(\cosh 1-1)^2$. The tangent recovered by $\mathcal R_\Omega$ has marginal $T$.

## 77. Exact fixed-vector coefficient in the retained hierarchy

**Theorem 77.1 (Sharp coefficient for exact minimizers at fixed retained vector).** Fix $d\ge2$ and a real unit vector $p$ with $p_i>0$ in the retained eigenbasis. Write $P=pp^\dagger$. For any finite flag space with faithful density $\Lambda$, take a fixed Hermitian block matrix $X=(X_{ij})$ with $\operatorname{Tr}X_{ij}=0$ for each pair, and put

$$
Q_t=\frac{\operatorname{diag}_{i=1}^d(t^{2(i-1)})}{\sum_{i=1}^d t^{2(i-1)}},
\qquad
\sigma_{t,\epsilon}=(Q_t^{1/2}\otimes I)(I\otimes\Lambda+\epsilon X)(Q_t^{1/2}\otimes I).
$$

For $t>0$ and sufficiently small $|\epsilon|$, the reference is faithful with exact marginal $Q_t$. Let $\Omega_{t,\epsilon}$ be the exact Gibbs optimizer at $P$, and $\delta_{t,\epsilon}$ its true Umegaki loss under the physical partial trace. For each direction giving positive loss near the limit, the quotient $\|\Omega_{t,\epsilon}-\mathcal R_{\sigma_{t,\epsilon}}(P)\|_1^2/\delta_{t,\epsilon}$ has a joint limit as $t\downarrow0$, $\epsilon\to0$, $\epsilon\ne0$. Its sharp bound over the fixed flag data is

$$
2\lambda_{\max}(T_p),\qquad
T_p=\operatorname{diag}_{i=1}^d(1+2(d-i))-pp^\dagger .
$$

This includes noncommuting flag blocks and faithful nonflat flag references. Two classical flags attain the bound in the joint limit. At fixed sufficiently small nonzero finite parameters the strict lower approximations persist for faithful Gibbs sources and faithful retained marginals. In $d=2$ the bound is $3+\sqrt{1+8p_2^2}$. It is strictly below $4d-2$ at every admissible fixed $p$, and its supremum over these $p$ is $4d-2$.

Let $J_p v=p\otimes v$, $r_i=p_i^2$ and $L=\Lambda^{1/2}$. By Theorem 75.1, $\Omega_{t,\epsilon}=J_p\tau_{t,\epsilon}J_p^\dagger$ with $\tau_{t,\epsilon}$ the normalized exponential of $J_p^\dagger\log\sigma_{t,\epsilon}J_p$. The compression of $\log Q_t\otimes I_E$ is scalar and cancels in that normalization.

We recall the relative logarithm and square-root limits of the earlier hierarchical calculation. Put $C=I\otimes\Lambda+\epsilon X$ and $D_t=\operatorname{diag}_i(t^{i-1}I_E)$. Uniformly with each fixed order of $\epsilon$ derivatives on a small interval,

$$
\begin{aligned}
\log(D_t C D_t)-\log D_t^2&\longrightarrow\operatorname{diag}_i(\log F_i),\\
(D_t C D_t)^{1/2}D_t^{-1}&\longrightarrow A,
\end{aligned}
$$

where $F_i$ are the ordered block Schur pivots of $C$ and $A$ is the upper triangular factor with $A^\dagger A=C$ and positive diagonal blocks. To see the uniformity, split off the first block and denote the remaining scale by $D_r=\operatorname{diag}_{j=1}^{d-1}(t^j I_E)$. The low invariant subspace is the graph of $ZD_r$ over the last blocks. The graph equation is $C_{11}Z+C_{1r}=ZD_r^2(C_{r1}Z+C_{rr})$. The analytic implicit function theorem at $t=0$ applies since its derivative in $Z$ there is multiplication by $C_{11}$, and $Z(0,\epsilon)=-C_{11}^{-1}C_{1r}$. The isometry of the graph has columns $\binom{ZD_r}{I}(I+D_r Z^\dagger ZD_r)^{-1/2}$. Expanding the last factor as $I+D_r Y D_r$ with analytic $Y$ shows that the low compression is $D_r C_{\rm red}D_r$ with $C_{\rm red}$ analytic and equal at $t=0$ to the Schur complement of $C_{11}$. The complementary graph isometry tends to the first block inclusion. Dividing the low compression by $t^2$ and iterating gives an analytic diagonalizer $U=I+O(t)$ with blocks $t^{2(i-1)}G_i(t,\epsilon)$, where $G_i(0,\epsilon)=F_i(\epsilon)>0$. In the logarithm the error from conjugating $\log D_t^2$ is $O(t|\log t|)$ with the same derivative control. For the square root the numerator extends analytically using the blocks $t^{i-1}G_i^{1/2}$. The right-preconditioned square root has Gram matrix exactly $C$, so boundedness forces the Taylor coefficients below degree $j-1$ in column $j$ to vanish for each small $\epsilon$. The quotient extends analytically. Self-adjointness of the numerator forces the limiting lower blocks to vanish. The Gram identity gives invertible diagonal blocks, which are positive by continuity. This identifies the triangular factor uniquely.

Each pivot has expansion $F_i=\Lambda+\epsilon X_{ii}-\epsilon^2\sum_{k<i}X_{ik}\Lambda^{-1}X_{ki}+O(\epsilon^3)$ by the Schur formula. The compressed limiting logarithm is $\sum_i r_i\log F_i$. With $M=\sum_i r_i X_{ii}$ its derivative at zero is $\mathrm D\log_\Lambda[M]$. The derivative of the normalized exponential is therefore $M$ since $\operatorname{Tr}M=0$. In particular $\tau_{0,0}=\Lambda$, $\partial_\epsilon\tau_{0,0}=M$. The uniform limits carry through this normalization since the exponential trace has a strictly positive lower bound locally.

Write $\kappa_\Lambda(B)=\operatorname{Tr}B\,\mathrm D\log_\Lambda[B]$ on Hermitian matrices, $D_i=X_{ii}-M$, and let $S$ be the Sylvester derivative of the square root, $LS(B)+S(B)L=B$. The limiting quadratic cost and first residual are

$$
\begin{aligned}
\delta_{t,\epsilon}/\epsilon^2 &\longrightarrow g/2,\qquad
g=\sum_i r_i\kappa_\Lambda(D_i)+2\sum_{i<j}r_j\|L^{-1}X_{ij}\|_2^2,\\
\|\Omega_{t,\epsilon}-\mathcal R_{\sigma_{t,\epsilon}}(P)\|_1/|\epsilon|
 &\longrightarrow \|E_0\|_1,\qquad E_0=J_p M J_p^\dagger-ZLJ_p^\dagger-J_pLZ^\dagger,\\
Z_i&=p_iS(X_{ii})+\sum_{j>i}p_j L^{-1}X_{ij}.
\end{aligned}
$$

For the first formula, the entropy loss is $\operatorname{Tr}\tau(\log\tau-J_p^\dagger(\log\sigma_{t,\epsilon}-\log Q_t\otimes I)J_p)$. At $t=0$ the second derivative terms involving $\tau''$ cancel by normalization and stationarity at $\Lambda$. Using $\operatorname{Tr}\Lambda\,\mathrm D\log_\Lambda[B]=\operatorname{Tr}B$ and $\operatorname{Tr}\Lambda\,\mathrm D^2\log_\Lambda[B,B]=-\kappa_\Lambda(B)$, the remaining cost is $\kappa_\Lambda(M)-2\operatorname{Tr}M\,\mathrm D\log_\Lambda[M]+\sum_i r_i\kappa_\Lambda(X_{ii})$ plus the displayed off-diagonal cost from the second-order pivots. For every $t>0$, the value and its first derivative vanish at $\epsilon=0$ by product recovery and nonnegativity for both signs. Uniform third derivatives give the joint limit. The second formula follows by differentiating $A^\dagger A=C$ at zero. The diagonal derivative is $S(X_{ii})$ and the upper derivative is $L^{-1}X_{ij}$. The preconditioned square root and its adjoint sandwich $P\otimes I$ in the actual ordinary return. Both source and return equal $P\otimes\Lambda$ at $\epsilon=0$, and the uniform derivatives thus give the claimed norm limit. If $g=0$, each $X_{ii}=M$ and each off-diagonal block is zero, giving a product reference and zero loss. If $g>0$, the loss is positive for sufficiently small admissible parameters.

For a single joint Hermitian contraction $Y$, let $B_i$ be the block rows of $YJ_p$ and $B_0=\sum_i p_i B_i=J_p^\dagger YJ_p$. Then $\sum_i B_i^\dagger B_i\le I$. Pairing $E_0$ with $Y$ gives

$$
-2\operatorname{Re}\sum_i p_i\operatorname{Tr}[(B_i-p_iB_0)^\dagger S(D_i)L]
-2\operatorname{Re}\sum_{i<j}p_j\operatorname{Tr}[B_i^\dagger (L^{-1}X_{ij})L].
$$

Indeed, the common $M$ contribution cancels since $B_0$ is Hermitian and $LS(M)+S(M)L=M$. The centering by $p_iB_0$ uses $\sum_i r_i D_i=0$. For a flag matrix $B$, the squared dual norm of $2\operatorname{Re}\operatorname{Tr}B^\dagger S(D)L$ against $\kappa_\Lambda(D)$ is at most $\|BL\|_2^2$. In an eigenbasis this follows from the mean inequality $m_{\log}(x,y)/(\sqrt x+\sqrt y)^2\le1/4$ applied to the entries of $BL+LB^\dagger$, using $\|BL+LB^\dagger\|_2\le2\|BL\|_2$. The scalar inequality is the arithmetic mean bound for the logarithmic mean of $\sqrt x,\sqrt y$. The off-diagonal functional has squared dual norm $2\|B_i L\|_2^2$ for each $i<j$ against its weighted cost. Cauchy–Schwarz and centering therefore give

$$
|\operatorname{Tr}Y E_0|^2\le g\left[\sum_i(1+2(d-i))\|B_i L\|_2^2-\|B_0 L\|_2^2\right].
$$

The bracket is the quadratic form of $T_p$ on the Hilbert–Schmidt components $(B_i L)_i$. Since $\sum_i\|B_i L\|_2^2\le\operatorname{Tr}\Lambda=1$, trace-norm duality gives $\|E_0\|_1^2\le g\,\lambda_{\max}(T_p)$.

For attainment, take a real unit top eigenvector $v$ of $T_p$ and a real self-adjoint orthogonal reflection $U$ with $Up=v$. For $p\ne v$ use $U=I-2(p-v)(p-v)^\dagger/\|p-v\|^2$, and for $p=v$ use the identity. Set $\Lambda=I/2$ on two flags, $J_f=\operatorname{diag}(1,-1)$ and $Y=U\otimes J_f$. Thus $B_i=v_iJ_f$ and $B_0=(p^\dagger v)J_f$. Choose the flag blocks by

$$
X_{ii}=-(B_i-p_i B_0)/(2p_i),\qquad
L^{-1}X_{ij}=-B_iL/p_j\quad(i<j),\qquad X_{ji}=X_{ij}^\dagger .
$$

They are diagonal and traceless on the flags with $M=0$. Here $L=I/\sqrt2$ and $S(D)=D/\sqrt2$. Substituting into the cost and pairing gives $g=v^\dagger T_p v=\operatorname{Tr}Y E_0>0$. The upper bound forces $\|E_0\|_1=g$, so the quotient tends to $2\lambda_{\max}(T_p)$. At a fixed finite positive-loss tuple replace $P$ by $(1-\eta)P+\eta I/d$ and use its exact optimizer. As $\eta\downarrow0$, any cluster point lies on the original fibre. The feasible trial $(1-\eta)\Omega_{t,\epsilon}+\eta(I/d\otimes\Lambda)$ and continuity of entropy against the faithful reference force each cluster point to minimize the original objective. Uniqueness then gives convergence and continuity of the quotient. The approximating optimizers are faithful by Theorem 75.1.

For $d=2$, the two eigenvalues of $T_p$ have sum $3$ and product $2p_1^2$, giving the stated formula. For all $d$, testing on $e_1$ gives $\lambda_{\max}(T_p)\ge 2d-1-p_1^2$. Equality to the maximum diagonal entry $2d-1$ would require a vector in the span of $e_1$ orthogonal to $p$, which is impossible. Taking admissible $p$ with $p_1\to0$ yields the stated supremum.

## 78. Explicit finite violation for exact faithful Gibbs recovery

**Example 78.1 (Strict excess over four at a rational reference).** On a retained qubit and two classical flags $j=\pm1$, set $q=2^{-16}$ and $X_0=\begin{pmatrix}0&1\\1&0\end{pmatrix}$. Write the reference blocks as $M_j/2$, where

$$
M_j=\begin{pmatrix}
q(1-j/4)&j/1024\\
j/1024&1-q(1-j/4)
\end{pmatrix},
\qquad Q=\operatorname{diag}(q,1-q).
$$

The determinants are positive and $Q=(M_++M_-)/2$ is the physical marginal. Set $A_j=\exp(\log M_j+16X_0)$ and $a=\operatorname{Tr}(A_++A_-)$. The faithful joint state with blocks $\Omega_j=A_j/a$ has faithful marginal $P=\Omega_++\Omega_-$ and exact matching field $16X_0-\log(a/2)I$. By Theorem 75.1 it is the optimizer for $P$. The return blocks are $R_j=M_j^{1/2}Q^{-1/2}P Q^{-1/2}M_j^{1/2}/2$, using the original reference $\sigma$.

To verify the strict quotient, for each real symmetric $2\times2$ matrix $B$ in these formulas compute $\lambda_\pm=(B_{11}+B_{22})/2\pm\sqrt{((B_{11}-B_{22})/2)^2+B_{12}^2}$. Evaluate the logarithms, exponentials and square roots by $f(B)=f(\lambda_-)I+(f(\lambda_+)-f(\lambda_-))(B-\lambda_-I)/(\lambda_+-\lambda_-)$. The two eigenvalues of each $\Omega_j-R_j$ straddle zero, so their difference is its full trace norm. Directed interval evaluation at 65 decimal digits gives

$$
\begin{aligned}
0.029696 &< \ell(P) <0.029697,\\
4.474 &< \frac{\|\Omega-\mathcal R_\sigma(P)\|_1^2}{\ell(P)} <4.475,
\qquad \|\Omega-\mathcal R_\sigma(P)\|_1^2-4\ell(P)>0.014 .
\end{aligned}
$$

The replay evaluates $\ell(P)$ both by the matching field and by direct joint minus retained relative entropy. The example concerns the same exact finite fibre optimizer and original-reference score as Theorem 77.1.

## Sources and scope for §§75–78

The finite matching, Hessian and equality results are from *petz-global-marginal-gibbs-modular-hessian-proof.txt* (SHA-256 `42bd95ae2a3874176265242b3278a325912d021fa4f2c6012b5cd8c00605cb32`). The independent Codex CLI review, flight `6b0dbafc8c08a6070d91432d`, approved the scope and supplied the affine equality argument and the mismatched-reference example. The two-flag matching identity given a matching field precedes this supplement. The retained-spectrum derivative result formalized upstream concerns §71.1. Global matching and the modular Hessian are tracked for Lean in the requests repository. The finite equality criterion is Petz's sufficiency theorem. [Two-flag matching](https://github.com/the-omega-institute/trureturing/pull/36485) · [Retained-spectrum proof](https://github.com/the-omega-institute/trureturing/pull/36633) · [Formalization request #982](https://github.com/the-omega-institute/trureturing-requests/issues/982) · [Petz, Sufficiency of Channels over von Neumann Algebras (1988)](https://doi.org/10.1093/qmath/39.1.97)

The fixed-vector theorem is from *petz-hierarchical-matched-fixed-vector-sharp-proof.txt* (SHA-256 `6543b211c4810a9cef011ea37d04c9211f5d12ebc60b7d48ddaf401b38cda6e5`), approved in independent Codex CLI flight `6b0dbcec6bebc2ebdf1ad986`. The hierarchy, derivative convergence and common contraction calculation build on *petz-retained-qubit-decisive-20261121/hierarchical-retained-tangent-sharp.txt* (SHA-256 `9717f6ba2824b6a3111611e4501bec47baf457eb4a42f7feab6e8ed6c426607c`). The lower bound $C_{\rm EP}(d)\ge4d-2$ for the wider finite-pair supremum over exact fibre minimizers was already established, including faithful approximations, in *petz-retained-qubit-decisive-20261121/all-rank-entropy-projection-obstruction.txt* (SHA-256 `49b01a4ffccccbc296474ce505fb5da5e2795c4cbf14d8071e9385714647b022`). That construction gave the fixed-$p$ lower estimate $2(2d-1-p_1^2)$. The refinement here identifies the exact fixed-$p$ coefficient in the stated hierarchical limit.

The earlier qubit obstruction to four is in *petz-retained-qubit-decisive-20261121/entropy-projection-obstruction.txt*. The explicit rational-reference example of §78 comes from Oracle task `93594240-e806-4e6a-a1a8-a88f908ca341` and was checked with `petz-matched-gibbs-rational-reference-check.py` (SHA-256 `276ffdbde2a0fd3108fc76a6b605642740edf2737d299c6c93d63d3789a3f7da`). The unrestricted output-rank constants $C(2)$ and $C(3)$ remain open. Formal coverage of the claims in this supplement is outstanding.

## 追加锚（本行以下为增补区）

## 79. A finite tilt bound for mean-matched binary ordinary Petz recovery

Use natural logarithms and the full trace norm. Let $\rho,\sigma$ be finite-dimensional densities with $\operatorname{supp}\rho\subseteq S=\operatorname{supp}\sigma$. Work on $S$ and write $E$ for the compression of a binary effect to $S$, so $0\le E\le I_S$. Let $p=\operatorname{Tr}\rho E$ and $q=\operatorname{Tr}\sigma E$. For $0<q<1$, the ordinary Petz return and true entropy loss are

$$
R_p=\sqrt{\sigma}\left[\frac p q E+\frac{1-p}{1-q}(I_S-E)\right]\sqrt{\sigma},
\qquad
\Delta=D(\rho\Vert\sigma)-d(p\Vert q),
$$

where $d$ is the relative entropy of the two binary laws. At $q=0$ or $1$, the supported inverse gives $p=q$ and $R_p=\sigma$.

This setting also describes a finite CPTP map $\Phi$ when $P=\Phi(\rho)$ and $Q=\Phi(\sigma)$ commute and $Q^{-1/2}P Q^{-1/2}$ has at most two distinct values on $\operatorname{supp}Q$. Indeed, $P$ is supported on $\operatorname{supp}Q$ since $\rho\le c\sigma$ for some finite $c$. In each likelihood group $P$ is proportional to $Q$, so grouping preserves $D(P\Vert Q)$. The pullback of the first group projection gives $E$. The positive pullback of the output support complement has zero expectation in $\sigma$ and hence vanishes upon compression. The ordinary Petz return of $\Phi$ equals $R_p$. This includes the commuting retained rank-two case. A single likelihood value gives $P=Q$ and the return $\sigma$.

**Theorem 79.1 (Finite matched displacement).** Suppose the extreme eigenvalues of $E$ on $S$ are $\alpha<\beta$ and $\alpha<p<\beta$. Set $w=\beta-\alpha$, $A=\log(\sigma|_S)$, $f(t)=\log\operatorname{Tr}\exp(A+tE)$ and $\Omega_t=\exp(A+tE-f(t)I_S)$. There is a unique finite $\lambda$ such that $\operatorname{Tr}\Omega_\lambda E=p$. Write $\ell=D(\Omega_\lambda\Vert\sigma)-d(p\Vert q)$ and $\tau=w|\lambda|$. Then

$$
\begin{aligned}
\Delta &=D(\rho\Vert\Omega_\lambda)+\ell,\\
\|\Omega_\lambda-R_p\|_1^2 &\le 2 e^\tau\ell,\\
\|\rho-R_p\|_1^2 &\le (2+2e^\tau)\Delta .
\end{aligned}                                                    \tag{79.1}
$$

The bounds apply in every finite dimension, without a lower bound on the nonzero eigenvalues of $\sigma$ or on the two outcome probabilities. For $\tau\le\log(3/2)$ they give coefficients $3$ for the matched state and $5$ for every source with that mean. If $E$ is scalar on $S$, or if $p=q$, the return is $\sigma$ and Pinsker gives coefficient $2$ for $\rho$.

Proof. The trace derivative gives $p_t=f'(t)=\operatorname{Tr}\Omega_t E$ and the second derivative is the centered Kubo–Mori variance $v_t=f''(t)$. In an eigenbasis of $\Omega_t$ with eigenvalues $a_i>0$, put $m(x,y)=(x-y)/(\log x-\log y)$ with $m(x,x)=x$. The divided difference of the exponential gives

$$
v_t=\sum_{ij}m(a_i,a_j)|E_{ij}|^2-p_t^2
    =\sum_{ij}m(a_i,a_j)|(E-p_t I_S)_{ij}|^2.
$$

Thus $v_t>0$. For $t>0$, $f(t)-t\beta$ is bounded above and below by constants depending on $A$ and $\dim S$, by bounding the largest eigenvalue of $A+tE$ and then its exponential trace. Convexity gives $p_t\to\beta$. Complementing $E$ gives $p_t\to\alpha$ as $t\to-\infty$. Strict increase and continuity now give the unique match. Since $\log\Omega_\lambda=A+\lambda E-f(\lambda)I_S$, trace expansion at the matched mean gives the first line of (79.1). It also gives the unique minimum of the true loss on the mean fibre.

**The scalar moment law.** Apply Stahl's BMV theorem to $A$ and $E$. Theorems 1 and 2 and (1.15) of his paper give a positive measure $\mu$ supported on $[\alpha,\beta]$ for $\operatorname{Tr}\exp(A-tE)$. It has mass one at $t=0$. Both the exponential trace and the compactly supported Laplace transform are entire in $t$, so $\operatorname{Tr}\exp(A+tE)=\int e^{tx}\,d\mu(x)$ for every real $t$. Let $d\mu_t=e^{tx-f(t)}d\mu(x)$, $k_t=p_t(1-p_t)$ and $h_t=k_t-v_t$. Then

$$
p_t=\mathbb E_{\mu_t}x,\qquad
v_t=\operatorname{Var}_{\mu_t}(x),\qquad
h_t=\mathbb E_{\mu_t}[x(1-x)].
$$

In particular $k_t>0$, $r_t=v_t/k_t\in(0,1]$, and either $h$ vanishes identically or $h_t>0$ for every finite $t$. Exchange the outcomes if necessary so that $\lambda\ge0$. This exchanges $E$ with $I_S-E$ and sends the matching field to $-\lambda$ without changing the states, losses or $\tau$. The difference of the binary log odds $\theta_t=\log(p_t/(1-p_t))-\log(q/(1-q))$ has derivative $r_t$ and $\theta_0=0$. The loss of $\Omega_t$ is $t p_t-f(t)-d(p_t\Vert q)$, with derivative $v_t(t-\theta_t)$. Integrating gives

$$
\ell=\int_{0<s<t<\lambda}\frac{h_s}{k_s}v_t\,ds\,dt
    =\int_0^\lambda(p_\lambda-p_s)\frac{h_s}{k_s}\,ds.            \tag{79.2}
$$

**The matched amplitude.** Let $Vx=(\sqrt E x,\sqrt{I_S-E}\,x)$ and let $\Pi$ be the projection onto the first copy of $S$. Then $V^\dagger V=I_S$ and $V^\dagger\Pi V=E$. With $B_t=\sqrt{\Omega_t}$, take the rectangular factors

$$
X_t=B_tV^\dagger,\qquad
T_t=\sqrt\sigma V^\dagger
       \left[\sqrt{p_t/q}\,\Pi+\sqrt{(1-p_t)/(1-q)}(I-\Pi)\right].
$$

Their products with their adjoints are $\Omega_t$ and $R_{p_t}$, so both factors have Hilbert–Schmidt norm one. At $0$ they agree. Set $C_t=X_t(\Pi-p_t I)/2$. Differentiating $\operatorname{Tr} X_t\Pi X_t^\dagger=p_t$ and $\operatorname{Tr}X_tX_t^\dagger=1$ gives

$$
\|C_t\|_2^2=k_t/4,\qquad
\operatorname{Re}\langle X'_t,C_t\rangle_{\rm HS}=v_t/4 .
$$

The two components of $X'_t-C_t$ on the right subspaces $\operatorname{ran}V$ and $\operatorname{ran}V^\perp$ have squared norms

$$
\|B'_t-B_t(E-p_t I_S)/2\|_2^2,\qquad
\operatorname{Tr}\Omega_t(E-E^2)/4,
$$

respectively. The second identity uses $V^\dagger\Pi(I-VV^\dagger)\Pi V=E-E^2$. In the $\Omega_t$ eigenbasis, the entries of $B'_t+p_tB_t/2$ are $m(\sqrt{a_i},\sqrt{a_j}) E_{ij}/2$. For $x=\sqrt{a_i}$ and $y=\sqrt{a_j}$ let $b=(x+y)/2$ and $z=m(x,y)$, so $m(a_i,a_j)=bz$ and $0<z\le b$. Pairing the entries $(i,j)$ and $(j,i)$ in four times the first squared norm replaces the coefficient by

$$
\frac{(z-x)^2+(z-y)^2}{2}
=(b-z)^2+(x-y)^2/4
\le \frac{a_i+a_j}{2}-m(a_i,a_j).
$$

After summation, adding the second contribution gives $4\|X'_t-C_t\|_2^2\le p_t-p_t^2-v_t=h_t$. Subtracting the component along $C_t$ using the real inner product above yields

$$
\|X'_t-r_t C_t\|_2^2
 = \|X'_t-C_t\|_2^2-\frac{h_t^2}{4k_t}
 \le \frac{r_t h_t}{4}.                                       \tag{79.3}
$$

Direct differentiation gives $T'_t=r_t T_t(\Pi-p_t I)/2$. The difference of the two factors therefore solves a linear equation with forcing $X'_t-r_t C_t$. The right propagator from $s$ to $\lambda$ has weights $\sqrt{p_\lambda/p_s}$ and $\sqrt{(1-p_\lambda)/(1-p_s)}$. Since $p_t$ is increasing, its norm is the first weight. Variation of constants and the Schatten Hölder bound $\|X X^\dagger-T T^\dagger\|_1\le(\|X\|_2+\|T\|_2)\|X-T\|_2$ give

$$
\|\Omega_\lambda-R_p\|_1
   \le\int_0^\lambda g_s\,ds,\qquad
g_s=\sqrt{\frac{p_\lambda}{p_s}\frac{v_s}{k_s}h_s}.             \tag{79.4}
$$

**Comparison of the integrals.** For $h\equiv0$, (79.2) and (79.4) give zero loss and zero error. For positive $h$ and $s<t$, direct cancellation gives

$$
\frac{g_sg_t}{(h_s/k_s)v_t}
=\frac{p_\lambda}{p_t}
 \sqrt{\frac{v_s}{v_t}\frac{h_t}{h_s}\frac{1-p_s}{1-p_t}} .
$$

The logarithmic derivative of $h_t$ is at most $\beta-p_t$, by reweighting $\mu_t$ with $x(1-x)$. The third centered moment gives $v'_t\ge(\alpha-p_t)v_t$. Taking the expectation of $(x-\alpha)(\beta-x)\ge0$ yields $v_t\le(p_t-\alpha)(\beta-p_t)$. Hence $v_t/p_t\le\beta-p_t$, $v_t/(1-p_t)\le p_t-\alpha$, and

$$
\frac{d}{dt}\log\frac{h_t}{v_t(1-p_t)}
  \le(\beta-p_t)+(p_t-\alpha)+(p_t-\alpha)\le2w .
$$

It follows that the ratio is at most $e^{w(\lambda-t)}e^{w(t-s)}\le e^{w\lambda}$. Integrate over the triangle and use (79.2) to bound $(\int g_s\,ds)^2$ by $2e^{w\lambda}\ell$. For the last line of (79.1), the triangle inequality and Pinsker bound the trace error by $\sqrt{2 D(\rho\Vert\Omega_\lambda)}+\sqrt{2e^\tau\ell}$. Scalar Cauchy–Schwarz completes the proof.

## 80. Sharp matched coefficient and endpoint comparisons

**Proposition 80.1 (Sharp small-diameter limit).** For each $\eta>0$, take the supremum of $\|\Omega_\lambda-R_p\|_1^2/\ell$ over the positive-loss data of Theorem 79.1 with $0<w|\lambda|\le\eta$. As $\eta\downarrow0$, this supremum tends to $2$. There are sequences attaining the limit with retained reference and source both of rank two and $p,q\to0$. The same holds with $p,q\to1$.

Proof. The upper bound is $2e^\eta$. Fix $0<a<1$, put $\sigma=I_2/2$ and $E=q\,\operatorname{diag}(1+a,1-a)$ for $0<q<1/(1+a)$. Take $\lambda=q^{-1/2}$ and $x=\lambda a q$, so $w|\lambda|=2x\to0$. With $J=\operatorname{diag}(1,-1)$ the exact states and probabilities are

$$
\Omega_\lambda=\tfrac12(I+\tanh(x)J),\qquad
p=q(1+a\tanh x),\qquad
R_p=\tfrac12(I+c\tanh(x)J),\qquad c=\frac{q a^2}{1-q}.
$$

The binary measurement channel has actual outputs $\operatorname{diag}(p,1-p)$ and $\operatorname{diag}(q,1-q)$. These are distinct and faithful at every parameter. The loss satisfies

$$
D(\Omega_\lambda\Vert\sigma)=x\tanh x-\log\cosh x
  =x^2/2+O(x^4),\qquad
0\le d(p\Vert q)\le\frac{(p-q)^2}{q(1-q)}=c\tanh^2x.
$$

The classical upper bound follows from $\log u\le u-1$. Thus $\ell/x^2\to1/2$, whereas $\|\Omega_\lambda-R_p\|_1^2/x^2=(1-c)^2\tanh^2(x)/x^2\to1$. This gives positive loss for small $q$ and quotient tending to $2$, with $\lambda\to+\infty$. Both outputs are rank two until the limit. The same effect is the compression of a projection under the isometry of §79, so this sharp sequence also has a projective realization with a supported reference. Complementing $E$ proves the assertion at $1$.

The window also allows joint probability and input spectral collapse with unbounded relative operator order. Take $N>1$, $\sigma=\operatorname{diag}(1-e^{-N},e^{-N})$ and $E$ the projection onto $(N^{-1/2},\sqrt{1-1/N})$. For fixed $0<\lambda\le\log(3/2)$, $q\sim 1/N$ and $p_\lambda\le e^\lambda q$ by $v_t/p_t\le1$. The diagonal gap of $\log\sigma+\lambda E$ is asymptotic to $N$ and the off-diagonal entry to $\lambda/\sqrt N$. Its top eigenvector has squared second component asymptotic to $\lambda^2/N^3$ and its Gibbs weight tends to one. Thus $\langle e_2,\Omega_\lambda e_2\rangle/\langle e_2,\sigma e_2\rangle\to\infty$.

**Proposition 80.2 (Sources supported on an effect eigenspace).** If $\rho$ is supported in a single eigenspace of the compressed effect $E$, then

$$
\|\rho-R_p\|_1^2\le4(1-e^{-\Delta})\le4\Delta.                   \tag{80.1}
$$

This covers both feasible endpoints $p=\alpha,\beta$, including interior binary probabilities, and the deterministic cases $p=0,1$. The uniform coefficient $4$ is sharp on the endpoint class.

Proof. Cases with $q=0$ or $q=1$ have $R_p=\sigma$ and $\Delta=D(\rho\Vert\sigma)$. In all cases, use $E_1=E$, $E_0=I_S-E$, and binary probabilities $(p_i),(q_i)$. Put $T=\sqrt\sigma V^\dagger\sum_{i:q_i>0}\sqrt{p_i/q_i}\,\Pi_i$ in the two-copy space of §79. Then $TT^\dagger=R_p$. The root fidelity is $F_U(\rho,R_p)=\|\sqrt\rho\,T\|_1$, and the trace pairing with the isometry $V$ bounds it below by $|\operatorname{Tr}(\sqrt\rho\,T V)|$. Because $E_i\sqrt\rho=p_i\sqrt\rho$, the trace equals

$$
\operatorname{Tr}(\sqrt\rho\,\sqrt\sigma)\,
       \sum_{i:q_i>0}p_i\sqrt{p_i/q_i}.
$$

Scalar Jensen in the spectral law with weights $r_i|\langle u_i,v_j\rangle|^2$, for positive source eigenvalues $r_i$ and reference eigenvectors $v_j$ on $S$, gives $\operatorname{Tr}(\sqrt\rho\,\sqrt\sigma)\ge e^{-D(\rho\Vert\sigma)/2}$. Jensen for the binary law gives the other factor at least $e^{d(p\Vert q)/2}$. Fuchs–van de Graaf gives (80.1). The endpoint support condition follows, for instance at $\beta$, from $\operatorname{Tr}\rho(\beta I_S-E)=0$.

For sharpness, use the deterministic family of the earlier endpoint proof. Let $\sigma=\operatorname{diag}(b,1-b)$, $\varepsilon=b^2$, and $\rho=E=|u\rangle\langle u|$ for $u=(\sqrt{1-\varepsilon},\sqrt\varepsilon)$. Set $z=(1-b)/b$. The return is pure, and direct substitution gives

$$
\Delta=\log(1+\varepsilon(z-1))-\varepsilon\log z,\qquad
1-F_U(\rho,R_1)^2
 =\frac{\varepsilon(1-\varepsilon)(\sqrt z-1)^2}{1-\varepsilon+\varepsilon z}.
$$

As $b\downarrow0$, both quantities are asymptotic to $\varepsilon z$. The squared full trace norm for these pure states is four times the infidelity. To approach the same quotient with both binary probabilities in $(0,1)$, replace $E$ by $(1-\delta)E$ and take $\delta>0$ sufficiently small by continuity at each fixed $b$. The source stays on the top eigenspace and the loss there is positive for sufficiently small $\delta$.

At $p=\beta$ or $\alpha$, the minimizer on the mean fibre is the normalized exponential of the compression of $A=\log(\sigma|_S)$ to the corresponding eigenspace. The trace identity on that space proves uniqueness. It is also the limit of $\Omega_t$ as $t\to+\infty$ or $-\infty$, respectively. For the upper endpoint compare $\Omega_t$ to any fixed endpoint trial $\xi$ in the Gibbs variational inequality $D(\Omega_t\Vert\sigma)+t(\beta-p_t)\le D(\xi\Vert\sigma)$. Every cluster point has mean $\beta$ and minimizes the entropy there. The lower endpoint follows by exchanging outcomes. The finite-diameter estimate concerns the finite interior matching field, while (80.1) applies directly on these endpoint fibres.

For arbitrary means and tilts, the earlier two-level secant comparison gives the global binary upper bound $6$. Its field is the classical odds shift on the projective dilation. In the faithful projective case with $p,q\in(0,1)$, write $\theta=\log(p/(1-p))-\log(q/(1-q))$, $L=1-q+qe^\theta$ and $Z=\operatorname{Tr}e^{A+\theta E}$. For $\omega=e^{A+\theta E}/Z$ one has exactly $\Delta=D(\rho\Vert\omega)+\log(L/Z)$. The two-level secant bound gives $F_U(\omega,R_p)\ge\sqrt{Z/L}$, so the triangle inequality with Pinsker and Fuchs–van de Graaf gives $6\Delta$ for the squared error. The Naimark isometry of §79 preserves the input entropy and identifies the projective Petz state with $V R_p V^\dagger$. The faithful-reference argument extends by mixing the reference with the normalized identity on the dilation and taking the limit with the source fixed on the original support. The endpoint and constant-output arguments cover the remaining binary cases. The global bound also applies along arbitrary sequences of finite supported data. Theorem 13.1 of the first volume gives the stronger global upper bound $59999/10000$, which transfers to the two-likelihood class by the binary reduction in §79. The optimal global binary coefficient and the unrestricted output-reference-rank-two constant $C(2)$ remain open.

## Sources and scope for §§79–80

The finite matched estimate and sharp family are from *petz-binary-commuting-finite-displacement-20261201/proof.txt* (SHA-256 `ef5b83d067148922b18b4edfb41477d76d23d371ee23632a79a08ddb7b6bde32`), independently audited against the companion replay. Sections 66–67 of this continuation treat binary retained likelihoods and §§75–76 treat global finite matching for the partial trace. The earlier *finite-projection-tilt-proof.txt* estimates a Golden–Thompson deficit at the classical odds field for a projection. The exact matched calculation here uses the moment law for the compressed effect and compares the actual true loss at the matched mean. The scalar input is Stahl's BMV theorem, Theorems 1–2 and (1.15). [Stahl, Proof of the BMV Conjecture](https://arxiv.org/abs/1107.4875v3)

The global six comparison comes from *petz-binary-commuting-output-ordinary-six-proof.txt* (SHA-256 `fef41fbbf67a3b32c44dd356f08fafd470f97a23d91b58a71c0e279b5a48490d`) and the 2026-11-30 independent secant review. The sources for §§71–74 cite the same overlap. The deterministic estimate and its sharp example are from *petz-rank-one-support-opening/binary-deterministic-endpoint-and-pinching.txt*, with related support results in §49 of this continuation. The eigenspace extension in Proposition 80.2 follows from the fidelity argument in the independent audit. [Fuchs and van de Graaf, Cryptographic Distinguishability Measures for Quantum Mechanical States](https://arxiv.org/abs/quant-ph/9712042)

## 追加锚（本行以下为增补区）

## 81. The actual binary readout of a retained qubit

Let $\Phi$ be a finite CPTP map, let $\rho,\sigma$ be densities with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$, and write $P=\Phi(\rho)$ and $Q=\Phi(\sigma)$. Suppose $\operatorname{rank}Q=2$. Work on the original reference supports and use the full trace norm and natural logarithms. Let $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$ and, for $\Delta>0$, let $\mathcal S=\|\rho-R\|_1^2/\Delta$ be the ordinary Petz score. The ordinary Petz map on $\operatorname{supp}Q$ is
$$
\mathcal R(Y)=\sqrt{\sigma}\,\Phi^*(Q^{-1/2}YQ^{-1/2})\,\sqrt{\sigma},
\qquad R=\mathcal R(P).
$$
It preserves trace there and $\mathcal R(Q)=\sigma$. The spectral likelihood $K=Q^{-1/2}PQ^{-1/2}$ is scalar exactly when $P=Q$. In that case $R=\sigma$ and Pinsker yields $\mathcal S\le2$.

For a nonscalar $K$, write $K=k_0\Pi_0+k_1\Pi_1$ with $0\le k_0<k_1$ and let $|i\rangle$ be unit vectors in the ranges of $\Pi_i$. Define
$$
q_i=\operatorname{Tr}Q\Pi_i,\qquad
p_i=\operatorname{Tr}P\Pi_i,\qquad t_i=k_iq_i,\qquad
s=|\langle0|\sqrt Q|1\rangle|^2,\qquad r=\frac{s}{q_0q_1}.
$$

**Proposition 81.1 (Radial contraction).** The actual binary channel measures $\Pi_0,\Pi_1$ after $\Phi$. If $R_b$ is its ordinary Petz return to the original input, then
$$
p-q=(1-r)(t-q),\qquad t_1-p_1=(k_1-k_0)s,\qquad
R_b=\sigma+(1-r)(R-\sigma).                                      \tag{81.1}
$$
In particular, writing $\omega_i=\sqrt Q\,\Pi_i\sqrt Q/q_i$ and $\tau_i=\mathcal R(\omega_i)$, one has
$$
\begin{aligned}
\|R-R_b\|_1 &=(k_1-k_0)s\,\|\tau_1-\tau_0\|_1\\
 &\le r\|P-Q\|_1
 =2(k_1-k_0)s\sqrt{1-\frac{|Q_{01}|^2}{q_0q_1}} .
\end{aligned}                                                   \tag{81.2}
$$
The displacement bound is sharp at fixed $P,Q$, even among realizations with positive loss.

Proof. Each $\omega_i$ is pure and $Q=\sum_i q_i\omega_i$, $P=\sum_i t_i\omega_i$. The column-stochastic matrix of the readout on these preparations is
$$
T=\begin{pmatrix}1-s/q_0&s/q_1\\ s/q_0&1-s/q_1\end{pmatrix}.
$$
It fixes $q$, sends $t$ to $p$, and acts on zero-sum vectors by $1-r$. Since $q_0+q_1=1$, $k_0q_0+k_1q_1=1$ gives $t_1-q_1=(k_1-k_0)q_0q_1$. Cayley–Hamilton gives $\sqrt Q=(Q+\sqrt{\det Q}\,I)/\sqrt{1+2\sqrt{\det Q}}$. Hence $s=|Q_{01}|^2/(1+2\sqrt{\det Q})$ and $0\le r<1$ on the rank-two support.

The ordinary retained return of the readout is $\widehat P=\sum_i p_i\omega_i=Q+(1-r)(P-Q)$. The cancellations in $\mathcal R(\omega_i)$ give $\tau_i=\sqrt{\sigma}\,\Phi^*(\Pi_i)\sqrt{\sigma}/q_i$, so $R=\sum_i t_i\tau_i$ and $R_b=\sum_i p_i\tau_i=\mathcal R(\widehat P)$. This proves the radial identity and the exact displacement. Trace-norm contractivity gives $\|\tau_1-\tau_0\|_1\le\|\omega_1-\omega_0\|_1$. The squared overlap of the pure vectors defining the $\omega_i$ is $|Q_{01}|^2/(q_0q_1)$. Also $P-Q=(t_1-q_1)(\omega_1-\omega_0)$. These facts give the bound. To attain it, take a partial trace over a qubit and use $\sigma=Q\otimes\xi$, $\rho=P\otimes\xi'$ with distinct faithful environment densities. Then $\tau_i=\omega_i\otimes\xi$ and $\Delta=D(\xi'\Vert\xi)>0$.

The true loss of the binary channel is $\Delta+G$. The measurement gap $G$ satisfies
$$
0\le G=D(P\Vert Q)-d(p\Vert q)\le B=d(t\Vert q)-d(p\Vert q).
                                                                    \tag{81.3}
$$
The two inequalities are data processing for the measurement and for the preparation $i\mapsto\omega_i$, respectively. Since $q_1\le p_1\le t_1$, the derivative of $d(\,\cdot\,\Vert q)$ at $t_1$ gives $B\le(k_1-k_0)s\log(k_1/k_0)$ when $k_0>0$. At $k_0=0$ the exact formula (81.3) is finite with the convention $0\log0=0$.

The same output pair can also be realized by the preparation channel $i\mapsto\omega_i$ with diagonal input laws $t,q$. Its $\tau_j$ are the posteriors with entries $q_i T_{ji}/q_j$. Stationarity and the two-state detailed balance identity give $\|\tau_1-\tau_0\|_1=2(1-r)$ in this realization.

## 82. The measured gap bounds the ordinary displacement

Let $\nu_0,\nu_1>0$ be the eigenvalues of $Q$ and put $L=\log(\nu_1/\nu_0)$. Decompose $W=P-Q$ into its diagonal and off-diagonal parts $W_\parallel,W_\perp$ in a $Q$ eigenbasis. For degenerate $Q$ the formula below is independent of the basis.

**Theorem 82.1 (Retained measurement gap).** With $c(L)=(L/2)/\sinh(L/2)$ and $c(0)=1$, one has
$$
\|R-R_b\|_1^2\le r^2\|W\|_1^2
\le r^2\|W_\parallel\|_1^2+
    [1-(1-r)c(L)]^2\|W_\perp\|_1^2
\le 2G.                                                         \tag{82.1}
$$
These inequalities hold on each supported pair, including a singular $P$ and sequences of collapsing eigenvalues.

Proof. Apply Sutter–Berta–Tomamichel, Corollary 4.2, to the measurement of $\Pi_i$ on $P,Q$. The classical output densities commute, so the rotated Petz state at parameter $u$ is $Q^{iu/2}\widehat P Q^{-iu/2}$. With $\beta_0(u)=\pi/[2(\cosh(\pi u)+1)]$, the average is $\widetilde P=Q+(1-r)\mathcal U_Q(W)$, where $\mathcal U_Q(Y)=\int_{\mathbb R}\beta_0(u)Q^{iu/2}YQ^{-iu/2}\,du$. The corollary gives $G\ge D_{\mathbb M}(P\Vert\widetilde P)$. Measure the positive spectral projection of $P-\widetilde P$ and its complement. The resulting classical $\ell^1$ distance equals $\|P-\widetilde P\|_1$, so classical Pinsker gives $2G\ge\|P-\widetilde P\|_1^2$.

The off-diagonal phases are $e^{\pm iLu/2}$ and have the same integral by symmetry. Changing variables first to $y=\pi u/2$ and then to $x=e^{2y}$ gives
$$
\begin{aligned}
\int_{\mathbb R}\beta_0(u)e^{iLu/2}\,du
 &=\tfrac12\int_{\mathbb R}\operatorname{sech}^2 y\,e^{iLy/\pi}\,dy\\
 &=\int_0^\infty\frac{x^{iL/(2\pi)}}{(1+x)^2}\,dx
 =\Gamma(1+iL/(2\pi))\Gamma(1-iL/(2\pi))
 =c(L).
\end{aligned}
$$
Thus $\mathcal U_Q$ fixes $W_\parallel$ and multiplies $W_\perp$ by $c(L)$. A traceless Hermitian qubit matrix with diagonal entries $d,-d$ and upper entry $z$ has squared trace norm $4(d^2+|z|^2)$. Apply this to $P-\widetilde P=rW_\parallel+[1-(1-r)c(L)]W_\perp$. Since $0<c(L)\le1$, (81.2) and Pinsker give (82.1). The modular average enters the entropy bound for the readout. Both $R$ and $R_b$ are ordinary Petz returns.

**Corollary 82.2 (Necessary relative gap for score excess).** Let $C_b>0$ be any valid coefficient for the actual binary return, so $\|\rho-R_b\|_1^2\le C_b(\Delta+G)$. For $\Delta>0$ and $g=G/\Delta$,
$$
\mathcal S\le
\left(\sqrt{C_b(1+g)}+\frac{\|R-R_b\|_1}{\sqrt\Delta}\right)^2
\le\left(\sqrt{C_b(1+g)}+\sqrt{2g}\right)^2 .                      \tag{82.2}
$$
Here the effect of §§79–80 is the compression of $\Phi^*(\Pi_1)$ to $\operatorname{supp}\sigma$. At a finite interior match one can take $C_b=\min(6,2+2e^{w|\lambda|})$ with the exact mean-matching field $\lambda$ and effect diameter $w$. Proposition 80.2 gives $C_b=4$ at either feasible endpoint.

For $\mathcal S>C_b$ the necessary condition is
$$
g\ \ge\
\frac{(\mathcal S-C_b)^2}{
 \big(\sqrt{C_b(\mathcal S-C_b+2)}+\sqrt{2\mathcal S}\big)^2}.
                                                                    \tag{82.3}
$$
Indeed (82.2) is the triangle inequality with the binary loss $\Delta+G$. The last bound in (82.2) is strictly increasing in $g$. The value $z=\sqrt g$ at equality solves $\sqrt{\mathcal S}-\sqrt{2}\,z=\sqrt{C_b}\sqrt{1+z^2}$. Squaring and rationalizing the first positive root gives (82.3), including $C_b=2$ by continuity or the linear equation for $z$. In particular, for $\eta>0$ the global binary coefficient $6$ gives
$$
\mathcal S>6+\eta\quad\Longrightarrow\quad
g>\frac{\eta^2}{(\sqrt{12+6\eta}+\sqrt{12+2\eta})^2}
 \ \ge\ \frac{\eta^2}{16(3+\eta)}.                                \tag{82.4}
$$
Therefore $G=o(\Delta)$ yields $\limsup\mathcal S\le6$. An interior finite-tilt family with $\limsup w|\lambda|<\log2$ and $G=o(\Delta)$ has $\limsup\mathcal S<6$. The stronger condition $B=o(\Delta)$ suffices in each case by (81.3).

## 83. Correlated two-qubit data with collapsing supports

**Proposition 83.1.** There are faithful nonproduct two-qubit sources and references for an actual partial trace with $\Delta\to0$, $\lambda_{\min}(Q)\to0$ and $\lambda_{\min}(\sigma)\to0$ for which
$$
G\longrightarrow \tfrac32\log2,\qquad
\frac{G}{\Delta}\longrightarrow+\infty,\qquad
\|R-R_b\|_1\longrightarrow \frac1{\sqrt2},\qquad
\mathcal S\longrightarrow 2.                                      \tag{83.1}
$$

Proof. Use the Pauli matrices $X,Z$. Take $0<a<1$ and $0<h<\min(a,1-a)$ and trace out the second qubit in
$$
\sigma=\tfrac14(I\otimes I+a Z\otimes I+h Z\otimes Z),\qquad
\rho=\tfrac14(I\otimes I+a X\otimes I+h X\otimes Z).
$$
The second marginal is $I/2$ and the retained pair is $Q=(I+aZ)/2$, $P=(I+aX)/2$. The nonzero $h$ terms give correlations in both states. In the second qubit's $Z$ eigenspaces $e=\pm1$, the conditional amplitudes are $a+eh$. Each block has weight $1/2$ and the two Bloch axes are orthogonal. The logarithm of a qubit density with Pauli axis $V$ and amplitude $x$ is a scalar multiple of $I$ plus $\operatorname{arctanh}(x)V$. Thus the conditional relative entropy is $F(x)=x\operatorname{arctanh}(x)$, and
$$
\Delta=\tfrac12[F(a+h)+F(a-h)]-F(a),\qquad F''(x)=\frac{2}{(1-x^2)^2}.
                                                                    \tag{83.2}
$$
This loss is positive by strict convexity.

Set $U=1-a^2$, $H=\sqrt{1+U}$, $b=h/U$ and
$c_e=\sqrt{(1+eh/(1+a))(1-eh/(1-a))}$. Directly $K=(I+a\sqrt U\,X-aZ)/U$, with its larger eigenspace on the Bloch axis $(\sqrt U,0,-1)/H$. Taking the expectations of its projection and using $t_1=k_1q_1$ gives
$$
q_1=\tfrac12(1-a/H),\qquad
p_1=\tfrac12(1+a\sqrt U/H),\qquad
t_1=\tfrac12(1+a/H),\qquad r=\tfrac12(1-\sqrt U).                  \tag{83.3}
$$
In block $e$, the original Petz return is $\sigma_e^{1/2}K\sigma_e^{1/2}$, with $\sigma_e=(I+(a+eh)Z)/4$. Its diagonal entries are $(1+eh/(1+a))/4$ and $(1-eh/(1-a))/4$, and its off-diagonal entry is $a c_e/4$. Subtracting it from $\rho_e$ gives
$$
(\rho-R)_e=\tfrac14[eab\,I-eb\,Z+(a+eh-a c_e)X],\qquad
\|\rho-R\|_1=\tfrac12\sum_{e=\pm1}\sqrt{b^2+(a+eh-a c_e)^2}.         \tag{83.4}
$$
The eigenvalues of each error block have opposite signs since $a<1$. The measured gap is $G=F(a)-d(p\Vert q)$ and is independent of $h$. It is positive for fixed $a>0$ by (82.1), since $r>0$ and $P\ne Q$. At fixed $a$, (83.2) and (83.4) give $\Delta\sim h^2/U^2$ and $\mathcal S\to2$ as $h\downarrow0$. Since $\|\rho-\sigma\|_1=a\sqrt2$ and $\|\rho-R\|_1\to0$, (81.1) gives $\|R-R_b\|_1\to r a\sqrt2$.

Now take $a=1-\varepsilon$ and $h=\varepsilon^2$ for sufficiently small positive $\varepsilon$. The smallest retained eigenvalue of either marginal is $\varepsilon/2$ and the smallest joint eigenvalue of either state is $(\varepsilon-\varepsilon^2)/4$. The central difference in (83.2) is
$\tfrac12\int_{-h}^h(h-|u|)F''(a+u)\,du$.
Since $h/(1-a)\to0$, $F''(a+u)/F''(a)\to1$ uniformly in this interval. Therefore $\Delta\sim b^2\sim\varepsilon^2/4$. The expansion
$$
c_e=\sqrt{1-2eab-U b^2}=1-eab-b^2/2+O(b^3)
$$
is uniform along the collapse. It gives $a+eh-a c_e=eb+O(b^2)$ and $\|\rho-R\|_1\sim\sqrt2\,b\sim\varepsilon/\sqrt2$. From (83.3), $q_1\sim\varepsilon$ and $p_1=1/2+O(\sqrt\varepsilon)$. It follows that $d(p\Vert q)=\tfrac12\log(1/\varepsilon)-\log2+o(1)$ and $F(a)=\tfrac12\log(1/\varepsilon)+\tfrac12\log2+o(1)$. Finally $r\to1/2$ and $\|R-\sigma\|_1\to\sqrt2$, proving (83.1).

The family obstructs a uniform deduction of a small measured gap or a small ordinary displacement from small true loss. The unrestricted retained-reference-rank-two constant $C(2)$ remains open.

## Sources for §§81–83

Sections 81–83 follow §§79–80. The spectral comparison is from *petz-retained-qubit-binary-comparison-20261201/proof.txt*. The gap argument, score inversion and correlated family are from the companion *gap-proof.txt*, which credits the focused GPT-6 Pro review for those steps and records the Fourier evaluation as a subsequent calculation. The finite identities, asymptotics and threshold were independently re-derived. The retained measurement bound uses (32) and Corollary 4.2, (60)–(61), in the published arXiv version of David Sutter, Mario Berta and Marco Tomamichel, *Multivariate Trace Inequalities*, Communications in Mathematical Physics 352 (2017), 37–58. [Corollary 4.2, arXiv:1604.03023v3](https://arxiv.org/html/1604.03023v3#S4.Thmtheorem2) · [DOI](https://doi.org/10.1007/s00220-016-2778-5)

## 追加锚（本行以下为增补区）

## 84. Reflected correlations with identical entropy losses

Let $X,Z$ denote the Pauli matrices in the computational basis. In §§84–86 the channel is the actual partial trace over the second qubit and the first qubit is retained, so $R=\sqrt{\sigma}(K\otimes I)\sqrt{\sigma}$. In all the examples $Q$ has simple spectrum and is diagonal in the $Z$ basis. On a joint Hermitian matrix $W$, use the transverse projection and the corresponding ordinary Petz error

$$
\mathcal O_Q(W)=\tfrac12[W-(Z\otimes I)W(Z\otimes I)],
\qquad T(\rho)=\|\mathcal O_Q(\rho-R)\|_1.
\tag{84.1}
$$

For a retained matrix the same projection uses $Z$ alone. All states below are real symmetric in the joint computational basis.

**Proposition 84.1 (Entropy matching by reflection).** Fix real $0<a<1$ and $0<h<\min(a,1-a)$. With the reference of §83, take

$$
\rho_\eta=\tfrac14(I\otimes I+aX\otimes I+\eta h X\otimes Z),
\qquad \eta\in\{+1,-1\}.
$$

Both sources are faithful and nonproduct. They have the same spectrum, retained and environment marginals, $D(\rho_\eta\Vert\sigma)$, $\Delta>0$, $G$, binary loss $\Delta+G$, measured laws $p,q$ and ordinary returns $R,R_b$. Their errors satisfy $T(\rho_+)>T(\rho_-)$ and $\mathcal S(\rho_+)>\mathcal S(\rho_-)$ throughout the stated range. For fixed $a$ and $h\downarrow0$,

$$
\begin{aligned}
T(\rho_+)^2/\Delta&\longrightarrow1,&
T(\rho_-)^2/\Delta&\longrightarrow(2a^2-1)^2,\\
\mathcal S(\rho_+)&\longrightarrow2,&
\mathcal S(\rho_-)&\longrightarrow1+(2a^2-1)^2 .
\end{aligned}
\tag{84.2}
$$

Proof. The conditional source lengths in the environment $Z$ blocks are $x_e=a+\eta eh$, and the conditional reference lengths are $y_e=a+eh$, for $e=\pm1$. The lists agree as multisets and lie in $(0,1)$. The two states in each block have orthogonal Pauli axes. For

$$
f(x)=\tfrac12[(1+x)\log(1+x)+(1-x)\log(1-x)]\qquad (|x|<1),
$$

the conditional source entropy trace is $f(x_e)-\log 2$. The source expectation of the conditional reference logarithm is $\tfrac12\log(1-y_e^2)-\log 2$. Since $f(y)-\tfrac12\log(1-y^2)=F(y)$, the joint entropy and loss are independent of $\eta$, with $\Delta$ as in (83.2). The common marginal pair and reference fix the likelihood, the lifted projections $\Pi_i\otimes I$, and both returns. The nonzero correlation term rules out a product for either source.

In the notation of (83.4), set $z_{\eta,e}=a(1-c_e)+\eta eh$. The ordinary residual in block $e$ is $(eab I-eb Z+z_{\eta,e}X)/4$. Its eigenvalues have opposite signs because $ab<b$. Thus

$$
\|\rho_\eta-R\|_1=\tfrac12\sum_e\sqrt{b^2+z_{\eta,e}^2},
\qquad T(\rho_\eta)=\tfrac12\sum_e|z_{\eta,e}|.
\tag{84.3}
$$

Since $h<2a$, the factors obey $c_+<1<c_-$. Hence $a(1-c_e)$ and $eh$ have the same strict sign and $|z_{+,e}|>|z_{-,e}|$. At fixed $a$, (83.2) gives $\Delta=b^2+O(b^4)$ and the expansion in §83 gives

$$
z_{+,e}=eb+\tfrac a2b^2+O(b^3),\qquad
z_{-,e}=e(2a^2-1)b+\tfrac a2b^2+O(b^3).
$$

These imply (84.2). At $a=1/\sqrt2$ one has $\Delta\sim4h^2$, $T(\rho_+)\sim2h$ and $T(\rho_-)\sim\sqrt2\,h^2$. The gap $G$ is fixed and positive at each fixed $a>0$, so $G/\Delta\to+\infty$.

## 85. Exact relative-gap calibration with unequal transverse errors

**Theorem 85.1 (Exact calibration of matched scalar data).** For each real $a\in(0,1)$ and $\gamma\in[0,\infty)$, there are, for every sufficiently small real $\varepsilon>0$, a faithful nonproduct two-qubit reference and two faithful nonproduct two-qubit sources for the physical partial trace. The two sources have common marginals $P$ and $I/2$, with retained reference $Q$ of simple spectrum and environment reference $I/2$. They have the same von Neumann entropy and the same $D(\rho\Vert\sigma)$, $D(P\Vert Q)$, $p,q$, $\Delta>0$, $G$, $\Delta+G$, $R$ and $R_b$. The common ratio $G/\Delta=\gamma$ holds exactly at finite $\varepsilon$. For $\gamma>0$ the retained pair is noncommuting and the two values of $T^2/\Delta$ tend respectively to $2(1-a^2)$ and $0$ as $\varepsilon\downarrow0$. For $\gamma=0$ there is a commuting retained pair with distinct likelihood eigenvalues for which the two values tend respectively to $0$ and $2a/\operatorname{arctanh}a$. In both cases the transverse errors are different for all sufficiently small $\varepsilon$.

Proof for positive gaps. Use real parameters

$$
0<a<1,\qquad 0<\varepsilon<\min\{a/2,(1-a)/4,1/4\},
\qquad h=\varepsilon^2,\qquad 0<b\le\tfrac12.
\tag{85.1}
$$

In the following construction $b$ is the reference Bloch amplitude. Define

$$
\begin{aligned}
\sigma&=\tfrac14(I\otimes I+bZ\otimes I+hZ\otimes Z),\\
\rho_X&=\tfrac14(I\otimes I+aX\otimes I+\varepsilon X\otimes X),\\
\rho_Z&=\tfrac14(I\otimes I+aX\otimes I+\lambda Z\otimes X),\\
f(u)&=\tfrac12[f(a+\varepsilon)+f(a-\varepsilon)],\qquad
a<u<a+\varepsilon,\qquad \lambda=\sqrt{u^2-a^2}.
\end{aligned}
\tag{85.2}
$$

Here $f$ is from §84. Its strict convexity and its strict increase on $(0,1)$ give the unique real $u$ in the indicated interval and $\lambda>0$. In the environment $X$ basis the two conditional source lengths are $a\pm\varepsilon$ for $\rho_X$ and $u,u$ for $\rho_Z$. The least source eigenvalue is at least $(1-a-\varepsilon)/4$ and the least reference eigenvalue is at least $7/64$, using $b\le1/2$ and $h<1/16$. The partial traces give $P=(I+aX)/2$, $Q=(I+bZ)/2$ and the common environment marginal $I/2$. The correlation coefficients $h,\varepsilon,\lambda$ are all nonzero. For $b>0$, $[P,Q]\ne0$.

The conditional lengths and (85.2) give equal joint entropies. The perturbations in the sources are off-diagonal in the environment $Z$ basis, so each has the same expectation of $\log\sigma$ as $\rho_0=P\otimes I/2$. The weights of $\rho_0$ in the joint $Z$ basis are all $1/4$. Writing $\Delta_0=D(\rho_0\Vert\sigma)-D(P\Vert Q)$ gives

$$
\begin{aligned}
\Delta_0&=-\tfrac14\sum_{s=\pm1}\log\left(1-\frac{h^2}{(1+s b)^2}\right),\\
\Delta&=\Delta_0+\tfrac12[f(a+\varepsilon)+f(a-\varepsilon)]-f(a)>0.
\end{aligned}
\tag{85.3}
$$

The strict inequality follows from strict convexity. Matching $P$ and $\sigma$ fixes the measurement and the two Petz returns. At fixed $a$, uniformly for $0\le b\le 1/2$,

$$
d_a=\frac{1}{2(1-a^2)},\qquad
\Delta=d_a\varepsilon^2+O(\varepsilon^4),\qquad
\lambda^2=\frac{a}{(1-a^2)\operatorname{arctanh}a}\,\varepsilon^2+O(\varepsilon^4).
\tag{85.4}
$$

Indeed $\Delta_0=O(h^2)$ and the central difference of $f$ is $d_a\varepsilon^2+O(\varepsilon^4)$. Inversion at $f'(a)=\operatorname{arctanh}a>0$ yields $u-a=d_a\varepsilon^2/f'(a)+O(\varepsilon^4)$.

Put $U=1-b^2$ and $c_e=(1-2ebh/U-h^2/U)^{1/2}$, for $e=\pm1$. The physical ordinary return in environment block $e$ is

$$
R_e=\tfrac14[(1-ebh/U)I+(eh/U)Z+a c_e X].
\tag{85.5}
$$

The $Z$-diagonal entries of the reference in this block are $(1+s b+s e h)/4$. In the sandwich with $K$, their factors are $1/(1+s b)$ and the off-diagonal of $K$ is $a/\sqrt U$. This gives (85.5) and $\|\rho_0-R\|_1=O(h)$. Write $m=(c_++c_-)/2$ and $j=(c_+-c_-)/2$. With $C=\operatorname{diag}(c_+,c_-)$ on the environment, the transverse residuals are $X\otimes[\varepsilon X+a(I-C)]/4$ and $aX\otimes(I-C)/4$, respectively. The first environment matrix has opposite-sign eigenvalues, since

$$
a\max_e|1-c_e|
 \le \max_e\frac{|2ebh+h^2|}{U(1+c_e)}
 \le \tfrac{17}{12}h<\varepsilon .
$$

Consequently the exact transverse norms over the full range (85.1) are

$$
T(\rho_X)=\sqrt{\varepsilon^2+a^2j^2},\qquad
T(\rho_Z)=\tfrac a2(|1-c_+|+|1-c_-|).
\tag{85.6}
$$

The full norms are $\varepsilon+O(h)$ and $\lambda+O(h)$ by the tensor Pauli norms and (85.5). Uniformly for admissible $b$ at fixed $a$, (85.4)–(85.6) give

$$
\begin{aligned}
T(\rho_X)^2/\Delta&\longrightarrow 2(1-a^2),&
T(\rho_Z)^2/\Delta&\longrightarrow 0,\\
\mathcal S(\rho_X)&\longrightarrow 2(1-a^2),&
\mathcal S(\rho_Z)&\longrightarrow 2a/\operatorname{arctanh}a .
\end{aligned}
\tag{85.7}
$$

The full-score limits differ strictly since $\operatorname{arctanh}a<a/(1-a^2)$.

For the actual gap let $H=\sqrt{a^2U+b^2}$. The likelihood and its exact probabilities, labeling the larger eigenvalue by $1$, are

$$
K=\frac{I+a\sqrt U\, X-bZ}{U},\qquad
p_1=\tfrac12(1+a^2\sqrt U/H),\qquad q_1=\tfrac12(1-b^2/H),
\qquad
G=f(a)-\tfrac12\log U-d(p\Vert q).
\tag{85.8}
$$

The Bloch axis of the larger eigenvalue is $(a\sqrt U,0,-b)/H$, which gives the probabilities by taking expectations. For $b>0$, $[K,Q]\ne0$, so $r>0$ by the formula for $s$ in §81. Thus $G>0$ by Theorem 82.1. As $b\downarrow0$ at fixed $a$, the biases $x=2p_1-1$ and $y=2q_1-1$ are $a-b^2/(2a)+O(b^4)$ and $-b^2/a+O(b^4)$. Substitution into $d(p\Vert q)=f(x)-\tfrac12\log(1-y^2)-x\operatorname{arctanh}y$ gives

$$
G=c_a b^2+O(b^4),\qquad
c_a=\tfrac12(\operatorname{arctanh}a/a-1)>0,\qquad
A(a)=c_a/d_a=(1-a^2)(\operatorname{arctanh}a/a-1).
\tag{85.9}
$$

Combining (85.4) and (85.9) gives $G/\Delta=A(a)(b/\varepsilon)^2[1+O(b^2+\varepsilon^2)]$. For real $\gamma>0$ set $b_*=\varepsilon\sqrt{\gamma/A(a)}$. For every sufficiently small $\varepsilon$ the points $b_*/2$ and $2b_*$ lie in $(0,1/2]$. The exact ratio at the first is below $\gamma$, and at the second is above $\gamma$, by the relative error just proved. The function is continuous in $b$ by (85.3) and (85.8). An interior point of the bracket realizes $G/\Delta=\gamma$ exactly and satisfies $b=b_*[1+O(\varepsilon^2)]$ for fixed $\gamma$. The same bracketing works for a positive target $\gamma(\varepsilon)$ with $\varepsilon^2\gamma(\varepsilon)\to0$, since the relative errors at the bracket endpoints are $O(\varepsilon^2(1+\gamma(\varepsilon)))$.

The root is unique in a fixed sufficiently small interval of $b$ at fixed $a$ and sufficiently small $\varepsilon$. In $y=b^2$, the analytic gap has $\partial_y G(0)=c_a>0$, and (85.3) gives $\partial_y\Delta=O(\varepsilon^4)$ uniformly near $y=0$ because the two logarithmic terms sum to an even analytic function of $b$ with a factor $h^2$. Thus $\Delta\,\partial_yG-G\,\partial_y\Delta>0$ on a sufficiently small fixed interval by (85.4). At each fixed $\varepsilon$, the ratio extends continuously to $b=0$ and is bounded on $[0,1/2]$. Taking $b>0$ fixed while $\varepsilon\downarrow0$ gives $G/\Delta\to+\infty$. Taking $b=\varepsilon^5$ gives $G/\Delta\sim A(a)\varepsilon^8$ through noncommuting pairs.

Proof at zero. Keep the parameter range (85.1), fix $b$ with $0<b\le1/2$ and $b\ne a$, and keep the reference and the defining equation for $\lambda$ in (85.2). Use

$$
\rho_\parallel=\tfrac14(I\otimes I+aZ\otimes I+\varepsilon Z\otimes X),\qquad
\rho_\perp=\tfrac14(I\otimes I+aZ\otimes I+\lambda X\otimes X).
\tag{85.10}
$$

The conditional lengths and the support bounds persist. The two sources give $P=(I+aZ)/2$, and $K$ is diagonal with distinct entries $(1\pm a)/(1\pm b)$. The actual spectral readout preserves $D(P\Vert Q)$, so $G=0$. Conversely, on the nonscalar likelihood data of §81, a noncommuting pair gives $r>0$ and therefore $G>0$ by Theorem 82.1. The joint entropies match by the conditional lengths and the expectations of $\log\sigma$ agree by the same block argument. The common loss is

$$
\Delta=
\tfrac12[f(a+\varepsilon)+f(a-\varepsilon)]-f(a)
-\tfrac14\sum_{s=\pm1}(1+s a)
 \log\left(1-\frac{h^2}{(1+s b)^2}\right)
=d_a\varepsilon^2+O(\varepsilon^4)>0.
\tag{85.11}
$$

Here $(1+s a)/4$ is the weight of $P\otimes I/2$ at either environment label with retained $Z$ sign $s$. The ordinary return is diagonal in the joint $Z$ basis, so $T(\rho_\parallel)=0$ and $T(\rho_\perp)=\lambda$. Equation (85.4) for $\lambda$ proves the asserted limits.

**Corollary 85.2 (Pointwise lower bound on any scalar majorant).** If $M(g)$ upper bounds $T(\rho)^2/\Delta$ on the noncommuting physical data at finite $g=G/\Delta>0$, then $M(g)\ge2$ for every real $g>0$. If the domain also includes commuting retained pairs with simple $Q$, then $M(0)\ge2$. Within the family (85.2) the pointwise supremum at each positive finite $g$ is exactly $2$.

Proof. At each fixed $g=\gamma>0$, use the exact equality at finite $\varepsilon$ in Theorem 85.1, take $\varepsilon\downarrow0$ at fixed $a$, and take the supremum over $0<a<1$. For $g=0$ take the same ordered limits in (85.10) with a fixed $b>0$ and $a\downarrow0$ through $a<b$, so $2a/\operatorname{arctanh}a\to2$.

For the upper bound within (85.2), concavity of the square root gives $0<m<1$ and (85.3) gives $2\Delta_0=-\log(c_+c_-)=-\log(m^2-j^2)$. The inequality $-\log x\ge1-x$ then bounds both $j^2$ and $(1-m)^2$ by $2\Delta_0$. By (85.6),

$$
T(\rho_X)^2\le\varepsilon^2+2a^2\Delta_0,\qquad
T(\rho_Z)^2=a^2\max\{(1-m)^2,j^2\}\le 2a^2\Delta_0.
$$

The central difference of $f$ in (85.3) is at least $\varepsilon^2/2$ since $f''(x)=1/(1-x^2)\ge1$. Thus $T^2\le2\Delta$ for both sources in this family, which gives the stated supremum together with exact calibration.

**Proposition 85.3 (Approach to zero at fixed simple reference).** For the permitted parameters of (85.10) with fixed $a,b$ and $a\ne b$, there are noncommuting retained pairs with this same $Q$ and the same scalar matching between their two sources, for which $G/\Delta>0$ tends to zero. Their normalized transverse limits are $0$ and $2a/\operatorname{arctanh}a$.

Proof. Put $\theta=\varepsilon^2$. In (85.10) replace the common retained axis and the parallel correlation axis by $\cos(\theta)Z+\sin(\theta)X$, and the perpendicular correlation axis by $\cos(\theta)X-\sin(\theta)Z$. The conditional lengths stay fixed and (85.11) holds with weights $1+s a\cos(\theta)$, so $\Delta=d_a\varepsilon^2+O(\varepsilon^4)$. The likelihood is simple near $\theta=0$, and $G$ is analytic and even there by conjugation by $Z$ on the retained qubit. As $G(0)=0$, it follows that $G=O(\theta^2)$. For small $\theta>0$, $[K,Q]\ne0$ and Theorem 82.1 gives strict positivity. In the transverse ordinary residual, the contribution from $\rho_0-R$ is $a\sin(\theta)X\otimes(I-C)/4$ with norm $O(h|\sin\theta|)$. The projected correlations are $\varepsilon\sin(\theta)X\otimes X/4$ and $\lambda\cos(\theta)X\otimes X/4$. These identities give the normalized limits.

## 86. Small scalar surpluses and the retained round trip

**Proposition 86.1 (Separation from measurement and Gibbs surpluses).** In (85.2) take $b=\varepsilon^5$ with fixed $a\in(0,1)$ and the range (85.1). Let $\ell(P)$ be the infimum of the original loss at the specified retained $P$ as in §75. Let $\ell_b$ be the infimum of the binary loss $D(\xi\Vert\sigma)-d(p\Vert q)$ over densities $\xi$ with $\operatorname{Tr}[\xi(\Pi_1\otimes I)]=p_1$. Then $G,B,\ell(P),\ell_b$ are all $o(\Delta)$, while $T(\rho_X)^2/\Delta\to2(1-a^2)$. The common transverse error after tracing the ordinary return back to the retained qubit obeys

$$
\|\mathcal O_Q(P-\Phi R)\|_1
 = a\left(1-\frac{c_++c_-}{2}\right)
 = \frac{a h^2}{2(1-b^2)^2}+O(h^4).
\tag{86.1}
$$

Along this path $G/\|\mathcal O_Q(P-\Phi R)\|_1^2\to0$ and $\|R-R_b\|_1\sim a b^2/2$.

Proof. Equations (85.4) and (85.9) give $G/\Delta\sim A(a)\varepsilon^8$. In the $K$ basis the square root of $Q$ differs from $I/\sqrt2$ by $O(b)$ in operator norm, so $s=O(b^2)$. The two eigenvalues of $K$ tend to $1\pm a$, hence (81.3) and its tangent bound give $B=O(b^2)$. Data processing and the admissible trial $\rho_0=P\otimes I/2$ in the two minimizations give

$$
0\le\ell(P)\le\Delta_0,\qquad 0\le\ell_b\le\Delta_0+G .
$$

Both upper bounds are $O(\varepsilon^4)$ by (85.3) and (85.9). Equation (85.7) supplies the transverse limit.

Summing (85.5) over environment blocks gives $\Phi R=(I+a m X)/2$. The mean of the two square-root arguments is $1-h^2/U$, so $m<1$. Its even Taylor expansion in $h$ gives $m=1-h^2/(2U^2)+O(h^4)$, uniformly for $0\le b\le 1/2$. This yields (86.1) and

$$
\frac{G}{\|\mathcal O_Q(P-\Phi R)\|_1^2}
 \sim \frac{2(\operatorname{arctanh}a/a-1)}{a^2}\,\varepsilon^2.
$$

In the $K$ basis $|Q_{01}|^2=a^2b^2U/(4H^2)$ and $q_0q_1=U(a^2+b^2)/(4H^2)$, by (85.8). With the square-root formula in §81 this gives

$$
r=\frac{a^2b^2}{(1+\sqrt U)(a^2+b^2)}\sim b^2/2 .
$$

Since $\|R-\sigma\|_1\to a$, (81.1) gives the claimed ordinary-to-binary displacement. Theorem 82.1 bounds this displacement by the true gap. Equations (85.7) and (86.1) concern the separate errors from the source to its ordinary return and from the retained source to the marginal of that return.

## Sources and scope for §§81–86

This batch follows §§79–80 of the pinned Continuation I. The binary estimates in Corollary 82.2 use the compressed physical effect of §§79–80, including Proposition 80.2 for either feasible endpoint. The marginal optimizer in §86 uses the setting of Theorem 75.1. [Theory #154](https://github.com/the-omega-institute/trureturing-source-theories/pull/154) · [Pinned continuation at be1c4914c1a413a50195adbbd5c0a5f7cee726c0](https://github.com/the-omega-institute/trureturing-source-theories/blob/be1c4914c1a413a50195adbbd5c0a5f7cee726c0/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_I.md)

Sections 81–83 use *petz-retained-qubit-binary-comparison-20261201/proof.txt* (SHA-256 `367ce2d9d307a19696e8205ec920b34fef196c3c33a2f50b5b74aab089118d07`) and its companion *gap-proof.txt* (SHA-256 `df8d8913a22caca916430a99f799b51126a4b66542ee774256a3194f6d4c3a26`). Both were independently re-derived in *petz-retained-qubit-gap-audit-20261201/audit.txt* (SHA-256 `3f1458adc6bcaebdb7ca2ac8cb72f86a39751e8748a47ca07ed617b9287886ef`). The focused GPT-6 Pro broker review recorded in *oracle-review.txt*, task `8c7a065a-84f6-4e97-bb19-0b36668433d1`, proposed the relative-gap argument, score inversion and correlated collapse example. The evaluation of the modular Fourier weight and its longitudinal and transverse bound were subsequent calculations in *gap-proof.txt*. The external bound is David Sutter, Mario Berta and Marco Tomamichel, *Multivariate Trace Inequalities*, Communications in Mathematical Physics 352 (2017), 37–58, published arXiv v3, equation (32) and Corollary 4.2, equations (60)–(61). [Kernel, equation (32)](https://arxiv.org/html/1604.03023v3#S3.E32) · [Corollary 4.2](https://arxiv.org/html/1604.03023v3#S4.Thmtheorem2) · [DOI](https://doi.org/10.1007/s00220-016-2778-5)

Sections 84–86 use *petz-retained-qubit-binary-comparison-20261201/next-proof.txt* (SHA-256 `574e01aeabc5a6cbf2abbbbf1d99538e3122586b781c392716c8a99b3f4e7145`) and its independent *next-audit.txt* (SHA-256 `716c642ffcbc5fc0fad35f526453e3a767edcb337e482443bba2a18231292f35`). The audit supplies the uniform opposite-sign estimate in (85.6), the exact-zero construction and fixed-reference approach, and the family upper bound in Corollary 85.2. The analytic proofs give exact matching and calibration. The independent matrix replays check the examples numerically. The later calculations use the existing gap comparison as an antecedent, with the broker contribution confined to the results credited above.

**Outstanding.** The unrestricted retained-reference-rank-two constant $C(2)$ remains open, including the proposed bound $C(2)\le6$ for the full source-to-ordinary-return score. Corollary 82.2 controls the small relative-gap regime, and the collapsing family of §83 can have $G/\Delta\to+\infty$ with score tending to $2$. The coefficient $2$ in the pointwise supremum of Corollary 85.2 is for the transverse error within (85.2). On the unrestricted class the construction gives the necessary lower bound on a proposed scalar majorant.

## 追加锚（本行以下为增补区）

## 87. Strict-excess transfer at critical copy counts

Use natural logarithms, the full trace norm and root fidelity $F(A,B)=\|\sqrt A\sqrt B\|_1$. For the physical partial trace $\mathcal T=\operatorname{Tr}_E$ onto a qubit, set $P=\mathcal T\rho$, $Q=\mathcal T\sigma$ and

$$
R=\sqrt\sigma(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt\sigma,\qquad
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q),\qquad r=\|\rho-R\|_1,\qquad S=r^2/\Delta .
\tag{87.1}
$$

Inverses act on reference supports. The two labels of the experiment are the source $\rho$ and the ordinary Petz return $R$. For physical copywise encoders $C_i=\operatorname{id}\otimes\Lambda_i$, the transported labels are $\bigotimes_i C_i\rho$ and $\bigotimes_i C_i R$. The reverse error $e$ is the maximum full trace error on the two labels of a common CPTP decoder, with access to all retained and encoded systems. If the compressed experiment uses the returns $R_i'$ recomputed from $C_i\sigma$ and $P,Q$, the forward error is $e_f=\|\bigotimes_i C_i R-\bigotimes_i R_i'\|_1$. The forward source and reference transports are exact, and $e_r$ is the decoder's maximum error from the recomputed labels. These conventions also apply to an isometric realization of a physical binary channel.

**Lemma 87.1 (Fidelity and reverse error).** Write $f=F(\rho,R)$ and $f_i=F(C_i\rho,C_i R)$. Every collective decoder satisfies

$$
e\ \ge\ \frac{(\prod_i f_i-f^N)^2}{8}.
\tag{87.2}
$$

The same bound holds for $e_f+e_r$ with the prescribed forward encoders and recomputed returns. On a retained qubit the ordinary pair satisfies $2(1-f)\le 3\Delta$.

Proof. Use the contractive metric $d(A,B)=\sqrt{2(1-F(A,B))}$ with $d(A,B)^2\le\|A-B\|_1$. Its triangle inequality bounds the original product distance minus the encoded distance by $2\sqrt e$. Both distances are at most $\sqrt2$. Multiplying by their sum proves (87.2) by fidelity tensorization. Feeding the transported labels to the decoder for recomputed labels incurs error at most $e_r+e_f$ by trace contraction. The bound on the maximum of the two errors is half the bound on the sum.

For the qubit estimate, the supported physical strip amplitude inequality (the local antecedent cited below) bounds the squared Hilbert–Schmidt difference at zero by
$(\nu_+(P)+\nu_+(Q)-1)\int_{\mathbb R}\frac{\pi}{\cosh(2\pi s)+1}\|X(s)-Z(s)\|_2^2\,ds$, with the integral at most $\Delta$. Here $\nu_+$ counts distinct positive levels. The row of $Q$ with eigenvalue $q_i$ and column of $P$ with eigenvalue $p_j$ have frequency sets $\{\log p_\ell-\log q_i\}_\ell$ and $\{\log p_j-\log q_\ell\}_\ell$, sharing $\log p_j-\log q_i$. The zero amplitudes are $\sqrt\rho$ and $\sqrt\sigma(Q^{-1/2}P^{1/2}\otimes I)$, with left Grams $\rho,R$. Their squared Hilbert–Schmidt difference upper bounds $2(1-f)$ by purification, giving the factor at most three.

**Theorem 87.2 (Conditional critical transfer and sharp bounded-core memory).** Fix $\eta_{\rm in}>\eta_{\rm out}>0$ and $0<a<1$ such that $a^2(6+\eta_{\rm in})>6+\eta_{\rm out}$, and put $b=1-a$. Suppose there is a sequence of faithful qubit partial-trace cores with $S\ge6+\eta_{\rm in}$ and $\Delta\downarrow0$. There are faithful physical amplifications, with real representatives in a common retained basis, preserving both $P,Q$ exactly and satisfying $S_*>6+\eta_{\rm out}$. If $N\Delta\to\lambda\in(0,\infty)$ on the cores, then $N\Delta_*\to(a+b/2)\lambda$. For any fixed local environment cap $k$, even with different complex CPTP encoders on each copy and an arbitrary collective decoder, the amplified transported pair satisfies

$$
\liminf e\ \ge\ h^2/8,\qquad h=\tfrac b8\lambda e^{-3\lambda/2}.
\tag{87.3}
$$

The same lower bound holds for $\liminf(e_f+e_r)$ with recomputed returns. The constant is independent of the fixed cap, and (87.3) also holds at $k=o(\log(1/\Delta))$.

For uniformly bounded core dimensions the sharp leading environment dimension for vanishing critical-window error is $\tfrac12\log_2(1/\Delta)$. More precisely, for $L=\lfloor\frac14\log_2(1/\Delta)\rfloor+1$, vanishing error requires $\liminf k/L\ge2$, even with unbounded cores. Bounded cores admit vanishing error at any cap sequence with $\liminf k/L\ge2$, for both comparisons. Here $k$ is the maximum local output dimension allowed across the copies. For a uniformly bounded core and any prescribed fixed cap $k\ge\sup\dim E+1$ in the construction, the infimum of the one-copy fidelity gain over encoders of output dimension at most $k$ is $(b/8)\Delta+o(\Delta)$. Erasing the auxiliary flags with one output flag intertwines the recomputed return exactly and drops only $o(\sqrt\Delta)$ from the residual, while its score still exceeds $6+\eta_{\rm out}$.

Proof. For a finite positive probability law $w$ let $W=\operatorname{diag}(w)$ and $U=\operatorname{diag}(w(1+Y))$, where $\mathbb E_wY=0$ and $|Y|\le1/2$. On the orthogonal environmental sum define

$$
\begin{aligned}
\sigma_*&=a\sigma\oplus b(Q\otimes W),&
\rho_*&=a\rho\oplus b(P\otimes U),&
R_*&=aR\oplus b(P\otimes W),\\
\Delta_*&=a\Delta+bD(U\Vert W),&
r_*&=ar+b\,\mathbb E_w|Y| .
\end{aligned}
\tag{87.4}
$$

The first line follows by partial tracing and substitution in (87.1), and the second follows by entropy additivity on tensor factors and matching direct sums. When $D(U\Vert W)\le\Delta$, (87.4) gives $S_*\ge a^2S$. To obtain real cores, diagonalize $Q$ and choose the phase making $P$ real. On an extra two-dimensional environment register replace each density $H$ by $\tfrac12\begin{pmatrix}\Re H&-\Im H\\ \Im H&\Re H\end{pmatrix}$. An environment unitary gives $(H\oplus\bar H)/2$, which preserves the real marginals, entropy loss and ordinary residual. This doubles the core dimension at most. Faithful retained margins with a supported singular core may also be treated by a preliminary common-weight mixture with $P\otimes I_E/\dim E$ and $Q\otimes I_E/\dim E$. Joint convexity and lower semicontinuity give entropy convergence and the ordinary sandwich is continuous at fixed $P,Q$. Any prescribed slack below the input margin survives, with $o(\Delta)$ loss change and $o(\sqrt\Delta)$ residual change along a sequence.

For positive definite $A,B$ on their common support let $H=B^{-1/2}\sqrt{\sqrt B A\sqrt B}B^{-1/2}$. Then $A=HBH$, $F(A,B)=\operatorname{Tr}BH$. The spectral measurement of $H$ attains this fidelity with at most the support dimension in outcomes. For an encoder with environment dimension $k$, first keep the block record of (87.4) for the fidelity calculation and then discard it. The restrictions to the environmental summands are CPTP. On the auxiliary block the retained factor is $P$ on both labels. Its encoded environment pair is comparable in positive order, so a fidelity-attaining measurement induces a stochastic outcome $J$ with at most $k$ values on the classical labels. Write $q_j=\Pr_w(J=j)$ and $m_j=\mathbb E_w[Y\mid J=j]$ on the positive outcomes. Monotonicity of fidelity on the core and under forgetting the block record gives, for the actual encoder,

$$
F(C\rho_*,CR_*)-F(\rho_*,R_*)\ \ge\
 b\left(\sum_j q_j\sqrt{1+m_j}-\mathbb E_w\sqrt{1+Y}\right).
\tag{87.5}
$$

Take $t=\sqrt\Delta$ and assign $Y=\pm t2^\ell$ masses $1/(2L4^\ell)$ each for $0\le\ell<L$, placing the rest at zero. The signed symmetry gives mean zero. Geometric summation gives $\mathbb E Y^2=t^2$, $\mathbb E|Y|\le 2t/L$, $\|Y\|_\infty\le\sqrt t$, and $\Pr(|Y|\ge s)\le A/s^2$ with $A=4t^2/(3L)$. The function $(1+y)\log(1+y)-y$ has second derivative $1/(1+y)$. Thus $D(U\Vert W)\le t^2$ for small $t$, and Taylor expansion gives $D(U\Vert W)=t^2/2+o(t^2)$ and $F(U,W)=1-t^2/8+o(t^2)$.

For each outcome, layer integration gives $|q_jm_j|\le\int_0^\infty\min(q_j,A/s^2)\,ds=2\sqrt{q_jA}$. Therefore $\sum_j q_jm_j^2\le16kt^2/(3L)$. Taylor expansion of the square root in (87.5) gives a gain at least $(bt^2/8)(1-16k/(3L))+o(t^2)$. The remainder is uniform by $\mathbb E m_J^2\le t^2$ and $\|Y\|_\infty\to0$. For $f_*=F(\rho_*,R_*)$ we have $\liminf f_*^{N-1}\ge e^{-3\lambda/2}$ using $\Delta_*\le\Delta$ and Lemma 87.1. If every local gain is at least $g\ge0$, the product gain is at least $Ng f_*^{N-1}$. This yields (87.3) and explains the dependence on the core window $\lambda$.

For the leading dimension, the $2L$ intervals of radii $|y|/4$ about the nonzero levels $y$ are disjoint. At most $k$ contain a conditional mean. Each uncovered level contributes at least $w_y y^2/16=t^2/(32L)$ to $\mathbb E (Y-m_J)^2$. The Jensen gap in (87.5) is at least this mean squared error divided by $8(1+\sqrt t)^{3/2}$, by the curvature of the negative square root. If $k/L\le2-\delta$ along a subsequence, all copies there gain at least a positive multiple of $\Delta$, and the powered fidelity floor and (87.2) exclude vanishing error along it.

At bounded core dimension, retain the core and both signs of $L-o(L)$ scales and send the rest, including zero, to a single cell. The cell and core fit within the cap by keeping at most $\lfloor(k-\dim E-1)/2\rfloor$ scales. Decode the cell into the original labels with their conditional reference weights. The likelihood of the pooled cell is one by sign symmetry, and the benchmark recomputes and decodes exactly by (87.4). The squared amplitude error of the decoded source is at most $b\mathbb E[Y^2\mathbf 1_{\rm pooled}]=o(t^2)$, since $(\sqrt{1+y}-1)^2\le y^2$. Fidelity tensorization and $\|A-B\|_1\le2\sqrt{1-F(A,B)^2}$ give the full trace convergence. Pooling all auxiliary flags gives compressed loss $a\Delta$, residual $ar$, and fidelity gain $b(1-F(U,W))$. This gain attains the fixed-cap asymptotic lower bound. The residual drop is at most $2bt/L$ and the compressed score is $aS$.

## 88. Fixed-loss transfer from one strict witness

**Theorem 88.1 (Conditional fixed-loss obstruction).** Given a single faithful core with $0<\Delta<\infty$ and $S\ge6+\eta_{\rm in}$, fix $a,b,\eta_{\rm in},\eta_{\rm out}$ as in Theorem 87.2 and any $0<t\le1/2$ with $t^2\le\Delta$. There are faithful real amplifications with exactly the same $P,Q$ and $S_*>6+\eta_{\rm out}$ and loss tending to a finite positive value. For each fixed environment cap $k$, the transported one-copy reverse error has positive liminf as the number of auxiliary labels tends to infinity at fixed $t$. The same holds for $e_f+e_r$ with the fixed physical encoder and recomputed return.

Proof. Use (87.4) with the uniform grid $Y_i=t(2i-1-m)/m$, $1\le i\le m$. Its mean is zero, $D(U\Vert W)\le t^2$, and the loss converges by Riemann summation. For any $k$ conditional centers the squared error is bounded below by assigning points to nearest centers and then replacing each center by the mean of its assigned points. A cell of $\ell$ grid points has sum of squared deviations at least $t^2(\ell^3-\ell)/(3m^2)$, from the pairwise-distance formula and spacing $2t/m$. Jensen's inequality for the $k$ occupancies, including empty cells, yields mean squared error at least $t^2(k^{-2}-m^{-2})/3$. The square-root curvature bounds the gain in (87.5) from below by $bt^2(k^{-2}-m^{-2})/[24(1+t)^{3/2}]$. Its liminf is positive at fixed $k$, so (87.2) applies at $N=1$.

## 89. Exact binary Gibbs matching with finite-memory deficiency

**Theorem 89.1 (Unconditional Gibbs family).** There is an explicit faithful real family $(\rho_m(t),\sigma_m)$ with physical qubit output, $Q=I/2$ and $P=\operatorname{diag}(p_m(t),1-p_m(t))$, where $p_m(t)>1/2$ for all sufficiently small $t>0$, uniformly in $m$. The source is the exact normalized Gibbs tilt for the binary projection and the unique entropy minimizer at its full retained marginal. The source and reference conditional environment states for outcome $0$ do not commute. Before copying the outcome, the two reference conditionals also do not commute. In the joint limit $m\to\infty$, $t\downarrow0$, $\Delta_m/t^2\to d_0>0$ and $r_m/t\to c_r>0$.

For every fixed cap $k$ and $N\Delta_m\to\lambda\in(0,\infty)$ in that joint limit, the transported pair has $\liminf e\ge h_G^2/8>0$, with $h_G$ given below. The bound holds for possibly different copywise complex CPTP encoders, including encoders of the full Stinespring environment of the binary readout, and arbitrary collective CPTP decoders. The same bound holds for $\liminf(e_f+e_r)$ for the recomputed pair. Arbitrary finite faithful spectral spectators identical within each reference, source and return flag preserve these conclusions.

Proof. Let $X,Z$ be Pauli matrices, $\Pi=(I+Z)/2\otimes I$, $\alpha=1/16$, $\beta=1/2$, and $x_i=\alpha+\alpha(i-\tfrac12)/m$. Give the real active densities $S_x=(I\otimes I+xX\otimes X)/4$ at $x=x_i$ separate environment flags of weight $\beta/m$. The two remaining flags have weight $(1-\beta)/2$ each and environment dimension three. The first carries $\tau=\exp(\varepsilon M)/\operatorname{Tr}\exp(\varepsilon M)$ for $\varepsilon=10^{-4}$, and the second carries its conjugate by $X\otimes I$. With parity $Z\otimes\operatorname{diag}(1,1,-1)$ take

$$
M_+=\begin{pmatrix}D&w\\ w^{\mathsf T}&0\end{pmatrix},\quad
D=\operatorname{diag}(0,1),\quad w=(1,1)^{\mathsf T},\qquad
M_-=X\oplus 0
\tag{89.1}
$$

in the ordered plus basis $(|0,0\rangle,|0,1\rangle,|1,2\rangle)$ and minus basis $(|1,0\rangle,|1,1\rangle,|0,2\rangle)$. Write $\sigma_m$ for this flagged direct sum. Define $f_m(t)=\log\operatorname{Tr}\exp(\log\sigma_m+t\Pi)$, $\rho_m(t)=\exp(\log\sigma_m+t\Pi-f_m(t))$, and $p_m(t)=f_m'(t)$. Parity forces the retained off-diagonal entries to vanish on each flag, and the equal auxiliary weights give $Q=I/2$ with the active blocks. For any $\omega$ at mean $p_m(t)$,

$$
D(\omega\Vert\sigma_m)=D(\omega\Vert\rho_m(t))+t p_m(t)-f_m(t).
\tag{89.2}
$$

This proves the minimizer claim for the actual partial trace. For $\Phi=\operatorname{dephase}_Z\circ\operatorname{Tr}_E$ the output states and ordinary return agree with those of the partial trace because $P,Q$ and the retained likelihood are diagonal. The isometry $|b,e\rangle\mapsto |b,e,b\rangle$ implements $\Phi$ with real matrices and transports the supported ordinary sandwich. Optional spectator factors tensor into each flag and commute with the field in the exponential.

For noncommutation, let $A(t)$ be the upper corner of $\exp(\varepsilon M_++t\operatorname{diag}(1,1,0))$. Its value at zero and its field derivative have constant and linear coefficients $I,D$ in $\varepsilon$ and quadratic coefficients $(D^2+ww^{\mathsf T})/2$ and $D^2/2+ww^{\mathsf T}/3$, respectively. Their commutator has leading coefficient $-[D,ww^{\mathsf T}]\varepsilon^3/6$ of norm $\varepsilon^3/6$. Since $\|M_+\|\le3$, the series product remainder is bounded by $2 e^{6\varepsilon}(6\varepsilon)^4/4!$, strictly smaller at the chosen $\varepsilon$. Thus $[A(0),A(t)]\ne0$ for small positive $t$. The reference conditional corners for outcomes $0,1$ before copying have leading commutator $\varepsilon^2[D,X]$ and remainder at most $2e^{4\varepsilon}(4\varepsilon)^3/6<\varepsilon^2$. These corners give the commutators of the full conditional matrices since each corner reduces its conditional matrix. Normalizing multiplies by positive scalars. Copying the outcome preserves the within-outcome commutator.

For the uniform scales put $v_m=f_m''(0)$, $\mu_m=4v_m$, and $g(x)=x/\operatorname{arctanh}x$. The centered field in each active parity sector is $Z/2$. The exponential derivative multiplies its off-diagonal entries in the eigenbasis of $S_x$ by the logarithmic mean $g(x)/4$, giving derivative $g(x)(Z\otimes I)/8$ and variance $g(x)/4$. The Bogoliubov–Kubo–Mori variance gives $\mu_m=\beta\,m^{-1}\sum_i g(x_i)+(1-\beta)4v_{\rm aux}$, with the equally weighted auxiliary direct sum centered at the global mean $1/2$. Each auxiliary density is at least $e^{-6\varepsilon} I/6$ by $\|M\|\le3$, hence $4v_{\rm aux}\ge e^{-6\varepsilon}\ge9/10$ by the logarithmic-mean floor. The arithmetic-mean bound on the logarithmic mean gives $4v_{\rm aux}\le1$. Using $1-x^2\le g(x)<1$ on the active interval gives $9/10\le\mu_m\le\beta\max_{[\alpha,2\alpha]}g+1-\beta<1$. Midpoint sums give $\mu_m\to\mu\in(0,1)$.

The reference-weight-normalized blocks vary over a compact positive family and the common normalization is a weighted sum of analytic traces. Taylor remainders near $t=0$ are uniform in $m$ and spectators tensor out. Thus $p_m(t)=1/2+v_m t+O(t^2)$ and the exact binary relative entropy gives

$$
\Delta_m=t p_m(t)-f_m(t)-D(P\Vert I/2)
       =\tfrac12 v_m(1-4v_m)t^2+O(t^3),\qquad d_0=\mu(1-\mu)/8.
\tag{89.3}
$$

The return is $R_m=\sqrt{\sigma_m}[I+2(p_m(t)-1/2)Z\otimes I]\sqrt{\sigma_m}$. On an active block define $h_m(x)=(g(x)-\mu_m\sqrt{1-x^2})/4$. The source-minus-return derivative after dividing by the reference weight is $h_m(x)(Z\otimes I)/2$, using $\sqrt{S_x}(Z\otimes I)\sqrt{S_x}=\sqrt{1-x^2}(Z\otimes I)/4$. The positive amplitude $H_x$ from §87 solves the Lyapunov equation at zero with the same right hand side. Its expansion is $H_x=I+t h_m(x) Z\otimes I+O(t^2)$. Indeed $S_x$ anticommutes with $Z\otimes I$ in its correlation term, so the anticommutator of $S_x$ with $Z\otimes I$ is $(Z\otimes I)/2$. From $\operatorname{arctanh}x\le x/\sqrt{1-x^2}$ we obtain a uniform positive lower bound for $h_m$. The derivative series gives $g'(x)\ge-2x/3-x^3/(1-x^2)$, so $h'_m(x)\ge (x/4)(9/10-2/3-x^2/(1-x^2))\ge x/20$. The active contributions to $r_m/t$ are $2h_m(x)$ per unit weight in the limit. Midpoint sums and convergence of the fixed auxiliary derivatives at $\mu$ yield a finite, strictly positive joint limit $c_r$.

For the fidelity obstruction, let $(M_j)$ be a POVM on any comparable pair $A=HBH,B$. Put $p_j=\operatorname{Tr}A M_j$, $q_j=\operatorname{Tr}B M_j$, $u_j=\sqrt{p_j/q_j}$ for positive outcomes, and $F_M=\sum_j\sqrt{p_jq_j}$. Expanding the square and summing effects gives the exact identity

$$
2(F_M-F(A,B))=\sum_j u_j^{-1}\operatorname{Tr}B(H-u_jI)M_j(H-u_jI).
\tag{89.4}
$$

Apply it to the Gibbs pair. Uniform comparability near zero gives $u_j\in[1/2,2]$. The normalized active returns satisfy $R_x\ge\nu I$ with $\nu=1/10$, or $R_x\otimes\xi\ge\nu I\otimes\xi$ with a spectator $\xi$. Keep the top eigenvector of each $H_{x_i}$ in (89.4). The POVM weights on this vector sum to one, also after averaging against $\xi$. For $z_i=\lambda_{\max}(H_{x_i})$ this yields

$$
F_M-F\ \ge\ \frac{\beta\nu}{4m}\sum_i\min_j|z_i-u_j|^2.
\tag{89.5}
$$

The values $h_m(x_i)$ have spacing at least $s_0\alpha/m$ with $s_0=\alpha/20$. The grid cell argument of §88 gives average squared error at least $(s_0\alpha)^2(d^{-2}-m^{-2})/12$ for any $d$ centers. Since $(z_i-1)/t=h_m(x_i)+O(t)$ uniformly, the root mean squared distance to the centers $(u_j-1)/t$ decreases by at most $O(t)$. Thus $\liminf (F_M-F)/t^2\ge\beta\nu(s_0\alpha)^2/(48d^2)$ for fixed $d$. A fidelity-attaining measurement after the encoder has at most $2k$ outcomes and pulls back through the encoder and any binary isometry. The bound is uniform over those measurements. With $N\Delta_m\to\lambda$, (89.3) gives $Nt^2\to\lambda/d_0$. Lemma 87.1 gives the powered fidelity floor $e^{-3\lambda/2}$ in the limit. The product gain argument from §87 and (87.2) now apply with

$$
h_G=\frac{\lambda}{d_0}\,e^{-3\lambda/2}\,
      \frac{\beta\nu(s_0\alpha)^2}{48(2k)^2}.
\tag{89.6}
$$

With trivial spectators a one-copy comparison is available by pooling the active flags into $K$ equal-width bins of $x$, keeping the two-dimensional environment within each bin and both auxiliary flags. The output dimension is at most $2K+6$ before copying and at most twice that with the copied outcome retained. Pooling preserves $P,Q$. The transported residual loses $O(t^2)$ because the active derivatives are positive multiples of the same matrix. The recomputed return uses $S_{\bar x}$ in each bin and its derivative differs from transport by the bin weight times $(v_m/2)(\sqrt{1-\bar x^2}-\overline{\sqrt{1-x^2}})Z\otimes I$. Bounded second derivative gives total full trace discrepancy $O(t/K^2+t^2)$. Thus at sufficiently large fixed $K$ the relative one-copy recomputed residual loss can be made arbitrarily small, and the fixed-cap critical deficiency is still positive.

## Sources and scope for §§87–89

The transfer and construction are local derivations from *petz-strict-excess-warm-binary-transfer-20261201/proof.txt*, revised SHA-256 `81962e7c080a2d38134aa2ede9f15fb2feed7c1bf04312a0bd5937f2893f11ca`, independently approved in the adjacent *petz-strict-excess-warm-binary-transfer-audit-20261201/audit.txt* (SHA-256 `b8aab21265161b76c48aa01b3678cbbc255fef304626bb519f18e58d03f901d5`) and *audit-result.txt* (SHA-256 `2401fd7c1885ca7b5fb2c64d41fc1798afae02014ce44e742a46a60379cf270a`). The author’s *replay.py* (SHA-256 `797b64fa68e4510546c62ff64f258f59b281c3538dbe6c70e7ceea182e3f61e4`) passed the exact Gibbs commutator and derivative identities, dyadic laws and grid constants. The audit independently re-derived the estimates and verified the corrected fixed-cap infimum and sharp leading coefficient. The supported strip antecedent is *petz-approximate-compression-bures/proof.txt*, §6, equation (9), SHA-256 `ae521515dcade3a2abfead2cc5b3188255526ca1caff6c2987b49c23406fadd0`.

Yang's *Quantum data processing equality*, arXiv:2609.33815v2, revised 4 October 2026, gives the faithful finite Poisson and surface identity in Theorem II.1, the evaluation coefficient in Lemma IV.4, and the prescribed-rotation estimate in Theorem IV.5. The independent audit checked the archived versioned HTML and TeX excerpts. The archived TeX pin is `6b65764733b3836e0ae74c8ccddb35eed533b848be89355e0994d79e4e071b20`. The fidelity floor here uses the local supported finite strip estimate on the retained partial trace. The general von Neumann boundary identity remains open in Yang's §V.3. [Yang v2](https://arxiv.org/html/2609.33815v2)

The commuting bound in the first volume's Theorem 13.1 forces every above-six core here to have noncommuting $P,Q$. The mean-matched finite-field estimate of §79 gives $r_m^2\le2e^t\Delta_m$ for the faithful Gibbs family. Sections 81–86 compare the actual binary readout and the distinct scalar surpluses in the ordinary recovery problem. [Theory #154](https://github.com/the-omega-institute/trureturing-source-theories/pull/154) · [Theory #160](https://github.com/the-omega-institute/trureturing-source-theories/pull/160)

**Outstanding.** The unrestricted rank-two question $C(2)=6$, including the existence of any score above six or of a uniform above-six small-loss sequence, remains open. The memory theorems concern two-label reverse deficiency under copywise forward encoders. Score-only bounded-dimension compression and collective or adaptive forward encoding remain outside their scope.

## 追加锚（本行以下为增补区）

## 90. Finite ordinary Petz bound from retained populations

Sections 90–92 continue §§87–89 of Theory #184. The finite bound uses the population of the actual retained source outside the top direction of the actual retained reference. It yields a necessary population threshold for the strict cores of §§87–88. A faithful two-qubit example compares this criterion with the relative measurement gap of §82. [Theory #184](https://github.com/the-omega-institute/trureturing-source-theories/pull/184)

**Theorem 90.1 (Finite retained-population bound).** Let $\Phi$ be a finite CPTP map and let $\rho,\sigma$ be densities with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. Set $P=\Phi(\rho)$ and $Q=\Phi(\sigma)$ and suppose $\operatorname{rank}Q=2$. Work on $\operatorname{supp}Q$ for retained operators. Choose a top rank-one spectral projection $E$ of $Q$ and put $F=I-E$. Write

$$
p=\lambda_{\min}(P),\qquad q=\lambda_{\min}(Q)>0,\qquad
\alpha=\operatorname{Tr}(PF),\qquad
a=\log\frac{1-p}{p},\qquad b=\log\frac{1-q}{q}.
$$

Take $a=+\infty$ at $p=0$ and allow every rank-one $E$ when $Q=I/2$. Use natural logarithms, the full trace norm, and the ordinary Petz return and true Umegaki loss

$$
R=\mathcal R(P),\qquad
\mathcal R(Y)=\sqrt{\sigma}\,\Phi^\dagger(Q^{-1/2}YQ^{-1/2})\sqrt{\sigma},
\qquad
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q).
\tag{90.1}
$$

For $k(x)=(x/2)/\sinh(x/2)$ with $k(0)=1$ and $k(+\infty)=0$, the following holds for every such pair.

$$
\|\rho-R\|_1\le
2\left[\sqrt{\Delta}+(1-k(a))\sqrt{2p}
+\left(1-k(b)+\sqrt{2(1-k(b))}\right)\sqrt{\alpha}\right].
\tag{90.2}
$$

The joint spectra and complex environment blocks of a finite dilation are arbitrary subject to the stated support inclusion. The bound applies pointwise, including at $\Delta=0$.

Proof. Use a Stinespring isometry $V$ for the given channel with the retained system first. Set $A=V\rho V^\dagger$, $B=V\sigma V^\dagger$, and $M=(I-\operatorname{supp}Q)\otimes I_{\rm env}$, identifying the support with its projection. Then $\|M\sqrt B\|_2^2=\operatorname{Tr}(MB)=0$, where $\|\cdot\|_2$ is the Hilbert–Schmidt norm. The joint pair is therefore supported in $\operatorname{supp}Q\otimes\mathcal H_{\rm env}$. Its actual partial traces are $P=\operatorname{Tr}_{\rm env}A$ and $Q=\operatorname{Tr}_{\rm env}B$.

Put $X=\sqrt A$, $Y=\sqrt B$, and $L=\sqrt P\,Q^{-1/2}$. A hat denotes a retained operator lifted by $I_{\rm env}$. Extend any retained operator by zero when applying the original channel adjoint. From $V\sqrt\sigma=YV$ and $\Phi^\dagger(T)=V^\dagger\widehat T V$ we have

$$
V R V^\dagger=Y\,\widehat{L^\dagger L}\,Y,\qquad
\|\rho-R\|_1=\|A-Y\,\widehat{L^\dagger L}\,Y\|_1,\qquad
\Delta=D(A\Vert B)-D(P\Vert Q).
\tag{90.3}
$$

The isometry preserves the trace norm and relative entropy. The ordinary recovery map is completely positive and trace preserving on $\operatorname{supp}Q$, since tracing (90.1) uses $\Phi(\sigma)=Q$. It sends $Q$ to $\sigma$ by the reference support property above.

First assume the joint matrices are faithful on the two-dimensional retained space tensored with the environment. In the strip formulas suppress the lift. For $t\in\mathbb R$ put

$$
U(t)=A^{1/2+it}B^{-it},\quad
S_0(t)=X P^{it}Q^{-it},\quad
S_1(t)=P^{1/2+it}Q^{-1/2-it}Y,\quad
w_\pm(t)=\frac{\pi}{\cosh(2\pi t)\pm1}.
$$

Yang's faithful strip identity (II.2)–(II.5) uses $\Gamma(z)=B^zQ^{-z}P^zA^{1/2-z}$. The adjoint of partial trace is the lift and is a unital $\ast$-homomorphism. The boundary norm of $\Gamma$ is one on $\Re z=0$ by unitarity. At $z=1/2-it$, squaring its Hilbert–Schmidt norm and taking the partial trace reduces the expression to $\operatorname{Tr}(P^{1/2+it}Q^{-1/2-it}Q Q^{-1/2+it}P^{1/2-it})=1$. Thus the two Schwarz defects vanish. With $f(z)=X-\Gamma(\overline z)^\dagger$, evenness of the weights gives

$$
\Delta=\int_{\mathbb R}\left[w_-(t)\|f(it)\|_2^2+
w_+(t)\|f(1/2+it)\|_2^2\right]\,dt .
\tag{90.4}
$$

The function $f$ is entire, bounded on the closed strip, and satisfies $f(0)=0$. Multiplying either boundary value on the left by $A^{it}$ and on the right by $B^{-it}$ gives $U(t)-S_0(t)$ or $U(t)-S_1(t)$, respectively.

The full logistic comparison is

$$
\int_{\mathbb R}w_+(t)\|S_0(t)-S_1(t)\|_2^2\,dt\le\Delta .
\tag{90.5}
$$

To derive it, set $\zeta=\exp(2\pi i z)$ and use the upper half-plane branch to define $g(\zeta)=f(\operatorname{Log}\zeta/(2\pi i))/(\zeta-1)$. The zero of $f$ at $0$ makes the singularity at $\zeta=1$ removable. The bounds on $g$ are $O(1)$ near zero and $O(1/|\zeta|)$ at infinity. In an orthonormal Hilbert–Schmidt basis set $h(\zeta)=\sum_j g_j(\zeta)\overline{g_j(-\overline\zeta)}$. This function is holomorphic on the upper half-plane, with $h(-x)=\overline{h(x)}$ on the real axis. Upper semicircles indented at zero give

$$
\int_{\mathbb R}h(x)\,dx=0,\qquad
\int_{\mathbb R}\frac{h(x)}{x^2+y^2}\,dx
=\frac{\pi}{y}\|g(iy)\|_2^2\quad (y>0).
$$

The integrands are bounded at zero and decay at infinity, so the arcs vanish in the limits. The second contour has the pole at $iy$ with residue $h(iy)/(2iy)$, and $h(iy)=\|g(iy)\|_2^2$.

Under $r=\exp(-2\pi t)$ the weighted differentials in (90.4) are $dr/(r-1)^2$ and $dr/(r+1)^2$ after reversing the limits. On the two boundaries the values of $f$ are $(r-1)g(r)$ and $-(r+1)g(-r)$. Thus (90.4) is $\int_{\mathbb R}\|g(x)\|_2^2\,dx$. By the common unitary multipliers, the left side of (90.5) is

$$
\int_0^\infty\left\|\frac{r-1}{r+1}g(r)+g(-r)\right\|_2^2\,dr.
$$

Its diagonal terms sum to at most $\Delta$. The cross term is $\Re\int_{\mathbb R}[(|x|-1)/(|x|+1)]h(x)\,dx$. Its constant part vanishes by the first contour identity. Partial fractions give

$$
\frac{1}{1+|x|}=\frac{2}{\pi}\int_0^\infty
\frac{y^2}{(1+y^2)(x^2+y^2)}\,dy .
$$

Since $\int |h(x)|/(1+|x|)\,dx<\infty$, Fubini and the second contour identity turn the cross term into $-4\int_0^\infty y\|g(iy)\|_2^2/(1+y^2)\,dy$. This proves (90.5).

Use the probability weight $w=w_+$. With $u=\exp(2\pi t)$ it becomes $du/(1+u)^2$. The beta integral and Euler's reflection formula give

$$
\int_{\mathbb R}w(t)e^{ixt}\,dt
=\Gamma_{\rm Euler}(1+ix/(2\pi))\Gamma_{\rm Euler}(1-ix/(2\pi))
=k(x).
\tag{90.6}
$$

Define $X_t=\widehat P^{-it}X\widehat P^{it}$, $D_t=E+e^{ibt}F$, and $H_t=X_t\widehat D_t-\widehat L\widehat D_t Y$. Indeed, $(1-q)^{it}Q^{-it}=D_t$ and $D_t$ commutes with $Q^{-1/2}$. Hence $H_t$ is $S_0(t)-S_1(t)$ multiplied on the left by the unitary $(1-q)^{it}\widehat P^{-it}$. By (90.5) and Cauchy–Schwarz, $\|\int_{\mathbb R}w(t)H_t\,dt\|_2\le\sqrt\Delta$. The two reference-projection terms satisfy

$$
\begin{aligned}
\|X_t\widehat F\|_2^2
&=\operatorname{Tr}_{\rm joint}(\widehat F\widehat P^{-it}A\widehat P^{it}\widehat F)
=\operatorname{Tr}_{\rm ret}(FP)=\alpha,\\
\|\widehat L\widehat F Y\|_2^2
&=\operatorname{Tr}_{\rm ret}(F L^\dagger L F Q)
=q\operatorname{Tr}_{\rm ret}(FQ^{-1/2}P Q^{-1/2}F)=\alpha .
\end{aligned}
\tag{90.7}
$$

In the spectral decomposition of $P$, let $J$ be a top rank-one projection and write $X_{\rm off}$ for the two off-diagonal blocks of $X$ relative to $\widehat J$. They are adjoints, so

$$
\|X_{\rm off}\|_2^2=2\|\widehat JX(I-\widehat J)\|_2^2
\le 2\|X(I-\widehat J)\|_2^2=2p .
$$

The blocks acquire the phases $e^{\pm iat}$ in $X_t$. By (90.6) the average of $X_t-X$ is $(k(a)-1)X_{\rm off}$. Now

$$
H_t-H_0=(X_t-X)+(e^{ibt}-1)(X_t\widehat F-\widehat L\widehat F Y),
\qquad H_0=X-\widehat L Y .
$$

The two averages in the second term have norms bounded by $\sqrt{2(1-k(b))\alpha}$ and $(1-k(b))\sqrt\alpha$, respectively. The first bound uses Cauchy–Schwarz with $\int w(t)|e^{ibt}-1|^2\,dt=2(1-k(b))$ and (90.7). The second uses the exact mean $k(b)-1$ of the scalar factor. The triangle inequality bounds $\|H_0\|_2$ by the bracket in (90.2).

For $T=\widehat L Y$, both $\|X\|_2$ and $\|T\|_2$ are one, the latter because $\operatorname{Tr}_{\rm ret}(L^\dagger L Q)=\operatorname{Tr}P$. Using $X^\dagger X-T^\dagger T=X^\dagger(X-T)+(X-T)^\dagger T$ and Schatten Hölder, we get $\|A-Y\widehat{L^\dagger L}Y\|_1\le2\|H_0\|_2$.

For a fixed supported pair $A,B$, apply the faithful result to their common-weight mixtures with the density $I/(2\dim\mathcal H_{\rm env})$. The actual two marginals mix with $I/2$, and the selected $E$ stays a top projection. For each relative entropy, joint convexity gives the upper limit bounded by its finite original value and lower semicontinuity gives the matching lower limit. Square roots and the ordinary return converge by continuity, since $Q^{-1/2}$ acts on a fixed support where $Q>0$. The two factors $k(a),k(b)$ converge with the stated endpoint conventions. Taking the limit gives (90.2) on the original dilation and then on the original channel by (90.3). This argument works at each fixed finite datum even when the joint spectral floors and the environment dimensions vary along a sequence.

## 91. A necessary population threshold for scores above six

**Corollary 91.1 (Small-loss population threshold).** Under Theorem 90.1 with $\Delta>0$, let $S=\|\rho-R\|_1^2/\Delta$. Then

$$
S\le 4\left[1+(1+2\sqrt2)\sqrt{\alpha/\Delta}\right]^2.
\tag{91.1}
$$

For a sequence with $\Delta>0$ tending to zero, $\alpha=o(\Delta)$ implies $\limsup S\le4$. More generally,

$$
\limsup\frac{\alpha}{\Delta}\le
\left[\frac{\sqrt{3/2}-1}{1+2\sqrt2}\right]^2
\quad\Longrightarrow\quad \limsup S\le6 .
\tag{91.2}
$$

For each fixed $\eta>0$, every datum with $S\ge6+\eta$ necessarily satisfies

$$
\frac{\alpha}{\Delta}\ge
\left[\frac{\sqrt{6+\eta}/2-1}{1+2\sqrt2}\right]^2.
\tag{91.3}
$$

Proof. Since $F$ has rank one, $p\le\alpha$. Using $0\le k\le1$ bounds the two spectral terms in (90.2) by $\sqrt{2\alpha}$ and $(1+\sqrt2)\sqrt\alpha$, respectively. Divide by $\sqrt\Delta$ and square to obtain (91.1). The limit bounds follow by monotonicity and continuity in $\alpha/\Delta$, and solving (91.1) for $\alpha/\Delta$ gives (91.3). The threshold in (91.2) is approximately $0.00344619$. Keeping the two terms separate in (90.2) also gives $\limsup S\le6$ whenever the limsup of their sum divided by $\sqrt\Delta$ is at most $\sqrt{3/2}-1$.

If $P$ has a simple top eigenvalue and $\theta$ is the angle between its top eigenline and $E$, then $\alpha=p+(1-2p)\sin^2\theta$. Along a small-loss sequence, $\alpha=o(\Delta)$ forces $p=o(\Delta)$ and hence $1-2p\to1$, so it also forces $\sin^2\theta=o(\Delta)$. Those two little-oh conditions conversely imply $\alpha=o(\Delta)$. The lower eigenvalue $q$ of the reference may stay bounded away from zero or collapse at any rate.

## 92. Faithful two-qubit collapse with a large relative likelihood gap

**Proposition 92.1 (A noncommuting partial-trace family).** For the physical channel $\Phi=\operatorname{Tr}_{\rm env}$ on two qubits there are explicit faithful nonproduct states $\rho_n,\sigma_n$, for all integers $n\ge2$, with noncommuting joint states and noncommuting retained marginals $P_n,Q_n$. Their smallest joint and retained eigenvalues tend to zero while the environment marginals have a positive limiting spectral floor. With the actual ordinary return, the loss is positive and

$$
\Delta\longrightarrow0,\qquad
\frac{\alpha}{\Delta}\longrightarrow0,\qquad
S\longrightarrow\frac{2}{\log3}.
\tag{92.1}
$$

For the binary measurement of the top eigenspace of the retained likelihood $K=Q^{-1/2}PQ^{-1/2}$, write $p_b,q_b$ for its actual probabilities on $P,Q$. Let $d(p_b\Vert q_b)$ be the relative entropy of the two Bernoulli laws and set $G=D(P\Vert Q)-d(p_b\Vert q_b)$. Then $G\to0$, with $G/\Delta\sim (2\log2/\log3)n^2$ and $G/\Delta>n^2/4$ at each $n\ge2$.

Proof. Suppress the index $n$. Let $Z=\operatorname{diag}(1,-1)$ and $X_e=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ on the environment. Define

$$
\begin{gathered}
A_0=I/2+Z/4,\qquad B_0=I/2+X_e/4,\qquad A_t=A_0+tX_e,\\
u=2^{-n^4-1},\qquad s=\frac{2u}{1+u^2},\qquad c=\frac{1-u^2}{1+u^2},
\qquad w=s^2,\qquad q=w^3,\qquad t=ns,\qquad
U=\begin{pmatrix}c&-s\\ s&c\end{pmatrix}.
\end{gathered}
$$

Use the actual states and partial trace

$$
\begin{aligned}
\sigma&=\operatorname{diag}((1-q)A_0,q B_0),\\
\rho&=(U\otimes I)\operatorname{diag}((1-q)A_t,qB_0)(U^\dagger\otimes I),\\
Q&=\operatorname{Tr}_{\rm env}\sigma=\operatorname{diag}(1-q,q),\qquad
P=\operatorname{Tr}_{\rm env}\rho=U Q U^\dagger .
\end{aligned}
\tag{92.2}
$$

Here $s^2+c^2=1$ and $0<s\le2^{-n^4}$, hence $0<w<1/256$ and $0<t<1/8$. Both retained spectra are $\{1-q,q\}$. The lower diagonal entry and upper off-diagonal entry of $P$ are $\alpha=q+(1-2q)w$ and $z=(1-2q)sc$, so $[P,Q]_{01}=(2q-1)z\ne0$. The $00$ environment block of $[\rho,\sigma]$ is

$$
(1-q)\left[(1-q)(1-w)t+\frac{wq}{4}\right][X_e,A_0]\ne0 .
$$

The joint eigenvalues are $(1-q)\{3/4,1/4\}$ and $q\{3/4,1/4\}$ for $\sigma$. For $\rho$ replace the first pair by $(1-q)\{1/2\pm\sqrt{1/16+t^2}\}$. Since $1/2-\sqrt{1/16+t^2}>1/8$ and $(1-q)/8>q/4$, both minima equal $q/4$. The environment marginals are $(1-q)A_0+qB_0$ and $(1-q)A_t+qB_0$, respectively. Their smaller eigenvalues tend to $1/4$ by convergence to $A_0$. Both states are nonproduct since their two normalized conditionals in their respective retained bases differ. Any reducing projection acting solely on the environment must commute with both of those conditionals. The Pauli directions of $A_0,B_0$ are nonparallel, as are those of $A_t,B_0$, so each such commutant consists of scalars.

For this partial trace the sandwich of (90.1) is

$$
R=\begin{pmatrix}
(1-\alpha)A_0 & z\sqrt{A_0}\sqrt{B_0}\\
z\sqrt{B_0}\sqrt{A_0} & \alpha B_0
\end{pmatrix}.
\tag{92.3}
$$

In fact, the retained square-root weights of $\sqrt{\sigma}$ cancel the two factors of $Q^{-1/2}$. Thus $\operatorname{Tr}_{\rm ret}R=(1-\alpha)A_0+\alpha B_0$, and the upper off-diagonal entry of $\operatorname{Tr}_{\rm env}R$ is $z(2+\sqrt3)/4$ by tracing the product of square roots. With $M=\operatorname{diag}(\sqrt{A_0},\sqrt{B_0})$ the return is $M(P\otimes I)M$. Its spectrum is that of $(\sqrt P\otimes I)M^2(\sqrt P\otimes I)$ by the equality of the spectra of the two Gram matrices of a square matrix. Since $I/4\le M^2\le 3I/4$, its smaller two eigenvalues lie in $[q/4,3q/4]$ and its larger two lie in $[(1-q)/4,3(1-q)/4]$.

To compute the true loss, write it as the trace against $\rho$ of the difference of $\log\rho-(\log P)\otimes I$ and $\log\sigma-(\log Q)\otimes I$. The first logarithm difference is the $U\otimes I$ conjugate of $\operatorname{diag}(\log A_t,\log B_0)$ and the second is $\operatorname{diag}(\log A_0,\log B_0)$. The diagonal blocks of $\rho$ in the $Q$ basis are $(1-q)(1-w)A_t+qw B_0$ and $(1-q)w A_t+q(1-w)B_0$. Substitution gives the exact cancellation of the retained logarithms in

$$
\Delta=(1-q)(1-w)D(A_t\Vert A_0)
      +(1-q)w D(A_t\Vert B_0)+q w D(B_0\Vert A_0).
\tag{92.4}
$$

The first term is positive. The diagonal entries of $A_t$ equal those of $A_0$, so $D(A_t\Vert A_0)$ is the von Neumann entropy of $A_0$ minus that of $A_t$. The larger eigenvalue of $A_t$ is $3/4+2t^2+O(t^4)$. The derivative of $x\log x+(1-x)\log(1-x)$ at $3/4$ is $\log3$. Thus $D(A_t\Vert A_0)=2(\log3)t^2+O(t^4)$. The other two terms in (92.4) are $O(w)$ by the faithful reference floors. Since $t^2=n^2w$ and $\alpha\sim w$,

$$
\Delta\sim 2(\log3)t^2,\qquad
\frac{\alpha}{\Delta}\sim\frac{1}{2(\log3)n^2}.
\tag{92.5}
$$

For the residual, let $\rho_0=\operatorname{diag}((1-q)A_t,qB_0)$. Each retained pure projection changes by full trace norm $2s$ under $U$, giving $\|\rho-\rho_0\|_1\le2s$. Trace contraction of the ordinary Petz map gives $\|R-\sigma\|_1\le\|P-Q\|_1=2(1-2q)s$. Also $\|\rho_0-\sigma\|_1=2(1-q)t$. The triangle inequality in both directions gives

$$
\left|\|\rho-R\|_1-2(1-q)t\right|\le4s .
\tag{92.6}
$$

Because $s/t=1/n$, the residual is asymptotic to $2t$, proving the score limit in (92.1). In addition, the complementary marginal difference is $(1-q)tX_e+(1-2q)w(A_0-B_0)$. Testing against the norm-one observable $I\otimes X_e$ gives the finite lower bound $\|\rho-R\|_1\ge2(1-q)t-(1-2q)w/2>t$, since $(1-2q)(t-w/2)>0$.

For the actual measurement of §81, put $\delta=K_{11}-K_{00}$ and $e=K_{01}$ in the $Q$ basis. The larger eigenline is spanned by $(x,1)$, where

$$
\delta=\frac{(1-2q)w}{q(1-q)}>0,\qquad e=\frac{z}{\sqrt{q(1-q)}},
\qquad
x=\frac{2e}{\delta+\sqrt{\delta^2+4e^2}},\qquad
\frac{e}{\delta}=w\sqrt{(1-q)(1-w)} .
$$

Consequently $x=w(1+O(w))$. The exact probabilities on the projector and the exact retained divergence are

$$
q_b=\frac{q+(1-q)x^2}{1+x^2},\qquad
p_b=\frac{\alpha+2xz+(1-\alpha)x^2}{1+x^2},\qquad
D(P\Vert Q)=(1-2q)w\log\frac{1-q}{q}.
\tag{92.7}
$$

The last identity follows by tracing the logarithms using the common spectrum of $P,Q$. The formulas give $q_b=w^2(1+O(w))$ and $p_b=w+O(w^{3/2})$. Thus $\log(p_b/q_b)=\log(1/w)+O(\sqrt w)$ and $w^{3/2}\log(1/w)=o(w)$. The complementary Bernoulli term is $O(w)$ by expansion at one. It follows that $d(p_b\Vert q_b)=w\log(1/w)+O(w)$, whereas the last term in (92.7) is $3w\log(1/w)+O(w)$. The measured channel has loss $\Delta+G$. Along (92.2) we have

$$
G\sim 2w\log(1/w)\longrightarrow0,\qquad
\frac{G}{\Delta}\sim\frac{\log(1/w)}{(\log3)n^2}
\sim\frac{2\log2}{\log3}n^2 ,
\tag{92.8}
$$

where $w=2^{-2n^4}/(1+u^2)^2$.

For finite bounds, Pinsker in the first term of (92.4) uses $\|A_t-A_0\|_1=2t$. The top eigenvalue displacement of $A_t$ is at most $2t^2$, and the eigenvalue is below $7/8$. The derivative of the negative binary entropy on this interval is at most $\log7<2$, as $\exp(2)>7$ by the first six terms of the exponential series. The two cross divergences are at most $\log4<2$ since $A_0,B_0\ge I/4$ and $\operatorname{Tr}(H\log H)\le0$ for a density $H$. This yields

$$
0<2(1-q)(1-w)t^2\le\Delta\le4t^2+2w .
\tag{92.9}
$$

Write $r=e/\delta$. The factor $x/r=2/(1+\sqrt{1+4r^2})$ lies in $[1-r^2,1]$ because $\sqrt{1+4r^2}\le1+2r^2$. Since $q=w^3$ and $q+w^2\le w$, this implies $w(1-2w)\le x\le w$. The first probability in (92.7) is at least $w^2/2$ since $(1-q)(1-2w)^2/(1+w^2)>1/2$. The second is at most $w+2w^{3/2}+w^2+w^3\le5w/4$ since $w<1/256$. Moreover

$$
p_b-q_b=\frac{(\alpha-q)(1-x^2)+2xz}{1+x^2}>0.
$$

Thus the complementary Bernoulli term is nonpositive. For $\ell=\log(1/w)$, the binary divergence is at most $(5/4)w(\ell+2)$. The retained divergence is at least $(19/20)w(3\ell-1)$ by $1-2q\ge19/20$ and $\log(1-q)\ge-2q$. Therefore

$$
G\ge w\left[\tfrac85\ell-\tfrac{69}{20}\right]\ge w\ell,
\qquad
\frac{G}{\Delta}>\frac{n^2}{4}.
\tag{92.10}
$$

Here $\ell\ge2n^4\log2>4n^4/3$ by $\log2=2\operatorname{arctanh}(1/3)>2/3$. For $n\ge2$ this gives $(3/5)\ell\ge69/20$ and $\ell>(n^2/4)(4n^2+2)$. Combining these with $\Delta\le(4n^2+2)w$ proves (92.10).

## Sources and scope for §§90–92

These sections use *petz-strict-excess-small-loss-existence-20261202/proof.txt* (SHA-256 `3aba3fa11e729cebbcca8f6d1a1d9a96785e222f4dc047309196780c5577999e`) and *verify_exact.py* (SHA-256 `1edee96f59f2c2182e5acb8492462e523d19d6ac338f4380b1e54ccd500ce93f`). The independent *petz-collapse-small-loss-audit-20261202/audit.txt* (SHA-256 `50eb469560a15d6f540afe78e81764fd66bcbd135005d0f14c1a0a45969efb73`) rederived the boundary comparison, the supported extension, and the finite and asymptotic witness estimates. The exact replay checks the physical matrices, spectra, ordinary return, logarithmic contraction and rational bounds at $n=2,3,4$. The proof of Proposition 92.1 supplies the analytic logarithm estimates and the conclusions for all $n$.

Yang's *Quantum data processing equality*, arXiv:2609.33815v2, §II.1 and (II.2)–(II.5), supplies the faithful two-boundary identity. The full logistic comparison and its Fourier weight follow the local pairing argument in *petz-optimal-coefficient-20261121/codex-proof.txt*, §§1–3. The archived final general qubit bound is $8+2\sqrt2$, recorded in *petz-qubit-pairing-delivery/close-gap-result.txt*. The new finite estimate uses the populations of the actual marginals, and continuity extends this estimate to supported finite inputs. Yang §V.3 treats the separate open general von Neumann relative-entropy-loss identity and its quantum-field-theory scope. [Yang v2, Theorem II.1](https://arxiv.org/html/2609.33815v2#S2.Thmtheorem1) · [Yang v2, §V.3](https://arxiv.org/html/2609.33815v2#S5.SS3)

Section 82 gives $\limsup S\le6$ when $G=o(\Delta)$. Section 83 has a fixed nonzero retained angle, with $\alpha\to1/2$ and $G\to(3/2)\log2$. Proposition 92.1 has an angle tending to zero, $\alpha=o(\Delta)$, and $G\to0$ with $G/\Delta\to\infty$. It falls within (91.2) and outside Corollary 82.2's small-relative-gap regime. The full ordinary recovery error in Theorem 90.1 uses the original channel, source and reference throughout. [Theory #160](https://github.com/the-omega-institute/trureturing-source-theories/pull/160)

The transfer of Theorem 87.2 preserves $P,Q$ and thus preserves $\alpha$ with the same choice of $E$. Its critical path has $\Delta_*\sim(a+b/2)\Delta$, so the order of $\alpha/\Delta$ persists under that amplification. Theorems 87.2 and 88.1 require strict cores. Proposition 92.1 has limiting score $2/\log3<6$. [Theory #184](https://github.com/the-omega-institute/trureturing-source-theories/pull/184)

**Outstanding.** The unrestricted rank-two question $C(2)=6$ and the existence of a fixed positive score margin above six along a sequence of vanishing positive loss remain open. Equations (91.2)–(91.3) give a population restriction on such a sequence.

## 追加锚（本行以下为增补区）

## 93. Signed cell bound for ordinary Petz recovery

Let $\Phi$ be a finite CPTP map and let $\rho,\sigma$ be states with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. Write $P=\Phi(\rho)$, $Q=\Phi(\sigma)$, and assume $\operatorname{rank}Q=2$. The ordinary Petz state, true Umegaki loss and full trace-norm residual are
$$
R=\sqrt{\sigma}\,\Phi^*(Q^{-1/2}P Q^{-1/2})\sqrt{\sigma},\qquad
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q),\qquad e=\|\rho-R\|_1.
\tag{93.1}
$$
Take the inverse on $\operatorname{supp}Q$ and use natural logarithms. For a Stinespring isometry $V$ set $A=V\rho V^*$, $B=V\sigma V^*$ and work on the retained support tensored with the environment. Put $X=\sqrt A$, $Y=\sqrt B$. Retained operators in joint expressions are tensored with the environment identity.

Let $P=\sum_i p_i J_i$ and $Q=\sum_j q_j F_j$, with rank-one projections numbered from the larger eigenvalue. Define the cells, omitting $p_i=0$, by
$$
\begin{aligned}
S_{ij}&=XJ_iF_j,& T_{ij}&=\sqrt{p_i/q_j}\,J_iF_jY,& d_{ij}&=S_{ij}-T_{ij},\\
m_{ij}&=p_i\operatorname{Tr}_{\rm ret}(J_iF_j),&&&
\omega_{ij}&=\log(p_i/q_j)-\log(p_0/q_0).
\end{aligned}\tag{93.2}
$$
Subscripts $i,j$ in sums over cells below stand for whole cells. Set $w(s)=\pi/(\cosh(2\pi s)+1)$ and $k(x)=(x/2)/\sinh(x/2)$ with $k(0)=1$. For a subset $U$ containing cell $00$, let
$$
H_U(s)=\sum_{i\in U}e^{is\omega_i}d_i,\qquad
\mathcal L_U=\int_{\mathbb R}w(s)\|H_U(s)\|_2^2\,ds,\qquad
W_U=\sum_{i\in U}(1-k(\omega_i))d_i.
$$
The full set has energy $\mathcal L$ and slack $\mathcal R=\Delta-\mathcal L$.

**Theorem 93.1 (Signed cell and endpoint bounds).** In the setting above $\mathcal R\ge0$. Write $\langle D,E\rangle=\operatorname{Tr}(D^*E)$ and $k_i=k(\omega_i)$. The signed energy identities are
$$
\begin{aligned}
\mathcal L_U&=\|H_U(0)-W_U\|_2^2+
  \sum_{i,j\in U}[k(\omega_i-\omega_j)-k_i k_j]\langle d_i,d_j\rangle,\\
\mathcal L_U&=\Delta-\mathcal R-\|d_l\|_2^2-
  2\sum_{i\in U} k(\omega_l-\omega_i)\operatorname{Re}\langle d_l,d_i\rangle
  \quad\text{if only cell }l\text{ is omitted}.
\end{aligned}\tag{93.3}
$$
Combine equal frequencies to form the Gram matrix $G_{ij}=k(\omega_i-\omega_j)$ on the $n$ distinct frequencies. Let $\beta_U=\mathbf 1^*G^{-1}\mathbf 1-1\in[0,n-1]$ and $z_U=2(\sum_{i\in U}(1-k_i)^2m_i)^{1/2}$, using the original cells in $z_U$. Then
$$
\begin{aligned}
\mathcal L_U &\ge \|H_U(0)-W_U\|_2^2+\|W_U\|_2^2/\beta_U,\qquad \|W_U\|_2\le z_U,\\
e/2 &\le\sum_{i\notin U}\|d_i\|_2+
\max_{0\le v\le\min(z_U,\sqrt{\beta_U\mathcal L_U})}
       \left(\sqrt{\mathcal L_U-v^2/\beta_U}+v\right).
\end{aligned}\tag{93.4}
$$
When $\beta_U=0$, $W_U=0$ and the maximum is $\sqrt{\mathcal L_U}$. For faithful $A,B$ on the retained support times the environment, set $f(z)=X-A^{1/2-z}P^zQ^{-z}B^z$. The slack then has the exact representation
$$
\mathcal R=2\pi\int_{\mathbb R}\left[
  \operatorname{csch}^2(2\pi s)\|f(is)\|_2^2+
  \operatorname{sech}^2(2\pi s)\|f(1/4+is)\|_2^2\right]\,ds.
\tag{93.5}
$$

*Proof.* For the projection onto the orthogonal complement of the retained support tensored with the environment, the trace against $B$ vanishes. This puts $B$, and by inclusion $A$, on the compressed space. Isometric invariance of relative entropy gives the loss $D(A\Vert B)-D(P\Vert Q)$. The two amplitudes $X,T=\sqrt P Q^{-1/2}Y$ have Hilbert–Schmidt norm one and right Grams $A,VRV^*$, respectively. For the second amplitude these facts follow by the channel adjoint formula and $\operatorname{Tr}_{\rm env} B=Q$. The full $H$ is the difference
$$
XP^{is}Q^{-is}-P^{1/2+is}Q^{-1/2-is}Y
$$
up to the common scalar phase in (93.2), so $H(0)=X-T$ and Schatten Hölder gives $e\le2\|H(0)\|_2$.

The two unmixed cell traces reduce to
$$
\begin{aligned}
\langle S_{ij},S_{kl}\rangle
 &=\operatorname{Tr}_{\rm ret}(F_jJ_iPJ_kF_l),\\
\langle T_{ij},T_{kl}\rangle
 &=\sqrt{p_ip_k/(q_jq_l)}\,\operatorname{Tr}_{\rm ret}(F_jJ_iJ_kF_lQ).
\end{aligned}
$$
Each equals $\delta_{ik}\delta_{jl}m_{ij}$ by cyclicity and the spectral projections. The mixed trace is $M_{ij,kl}=\sqrt{p_k/q_l}\operatorname{Tr}(F_jJ_i X J_k F_l Y)$. Thus the off-diagonal real part of $\langle d_i,d_j\rangle$ is $-\operatorname{Re}(M_{i,j}+M_{j,i})$. The unmixed orthogonality also gives $\|\sum_i v_i d_i\|_2\le 2(\sum_i |v_i|^2m_i)^{1/2}$.

For faithful $A,B$, Yang's two-boundary identity gives $\Delta$ as the integrals of the squared norms of $f(is)$ and $f(1/2+is)$ with weights $\pi/(\cosh(2\pi s)-1)$ and $w(s)$. The two Schwarz defects vanish for the homomorphic adjoint of the partial trace. Multiplying both boundary values on the left by $A^{is}$ and on the right by $B^{-is}$ makes their difference the physical amplitude difference up to sign. See Yang, arXiv:2609.33815v2, (II.2)–(II.5). [Theorem II.1](https://arxiv.org/html/2609.33815v2#S2.Thmtheorem1)

For the exact slack, let $\zeta=\exp(2\pi iz)$ and $g(\zeta)=f(\operatorname{Log}\zeta/(2\pi i))/(\zeta-1)$ on the upper half-plane. Boundedness of $f$ on the strip and $f(0)=0$ give a removable point at $1$, boundedness near $0$, and $g=O(1/|\zeta|)$ at infinity. With $r=e^{-2\pi s}$ the two energy integrals become
$$
\Delta=\int_{\mathbb R}\|g(x)\|_2^2\,dx,\qquad
\mathcal L=\int_0^\infty\left\|\frac{r-1}{r+1}g(r)+g(-r)\right\|_2^2\,dr .
$$
In Hilbert–Schmidt coordinates put $h(\zeta)=\sum_j g_j(\zeta)\overline{g_j(-\bar\zeta)}$. Contour integration, indenting at $0$, gives $\int h(x)\,dx=0$ and $\int h(x)/(x^2+y^2)\,dx=\pi\|g(iy)\|_2^2/y$ for $y>0$. The cross term in $\mathcal L$ is the real integral of $[(|x|-1)/(|x|+1)]h(x)$. Using the zero integral and
$$
\frac{1}{1+|x|}=\frac2\pi\int_0^\infty\frac{y^2}{(1+y^2)(x^2+y^2)}\,dy
$$
evaluates it as $-4\int_0^\infty y\|g(iy)\|_2^2/(1+y^2)\,dy$. Fubini follows by applying the positive kernel to $|h|$. The difference of diagonal terms contributes $4\int_0^\infty r\|g(r)\|_2^2/(1+r)^2\,dr$. Substituting $r,y=e^{-2\pi s}$ proves (93.5).

For supported singular data with $P$ faithful, mix the two joint states at the same weight with $P\otimes I/m,Q\otimes I/m$, where $m$ is the environment dimension. If $P$ is singular use $I/(2m)$ for both. Joint convexity and lower semicontinuity give convergence of both relative entropies. On the fixed compressed support $Q^{-1/2}$ is continuous. Zero-source cells tend to zero by their mass bounds and equal-frequency cells can be grouped. The boundary amplitudes for the approximants have Hilbert–Schmidt norm one, giving dominated convergence of the logistic integral. This gives the supported finite inequality $\Delta-\mathcal L\ge0$ pointwise. Formula (93.5) concerns the faithful case.

The substitution $u=e^{2\pi s}$ takes $w(s)\,ds$ to $du/(1+u)^2$ with mass one. Its Fourier transform is $k$ by the beta integral. The mean of $H_U$ is $H_U(0)-W_U$, which gives the first identity of (93.3) by subtracting the squared mean. Expansion of the full squared norm gives the deletion identity.

The distinct-frequency Gram is positive definite by independence of the exponentials. The squared norm of evaluation at zero is $\mathbf 1^*G^{-1}\mathbf 1$. Frequency zero supplies the unit constant summand, so $\beta_U$ is the squared evaluation norm on the centered span. To bound it, represent $G$ as the Hilbert–Schmidt Gram of the rank-one projectors onto $u^{i\omega_i/(2\pi)}$ in $L^2(e^{-u}du)$ by the gamma integral. The trace of any linear combination of these projectors is the sum of its coefficients. Cauchy–Schwarz against the identity on their vectors' span bounds the squared trace by $n$ times the squared Hilbert–Schmidt norm. Centered evaluation applied in Hilbert–Schmidt coordinates gives the lower bound in (93.4), while the unmixed orthogonality bounds $\|W_U\|_2$. Applying the triangle inequality at $s=0$ and then adding back the omitted cells gives the stated maximum. $\square$

## 94. A wider sufficient critical population threshold

**Corollary 94.1 (Critical retained population).** In the setting of Theorem 93.1 put $p=p_1$, $q=q_1$, $u=\operatorname{Tr}_{\rm ret}(J_0F_1)$ and $\alpha=\operatorname{Tr}_{\rm ret}(P F_1)=p+(1-2p)u$. For a sequence with $\Delta>0$, $q,\Delta\to0$ and $\alpha=O(\Delta)$, put $a=\log((1-p)/p)$, $b=\log((1-q)/q)$ and
$$
M=(1-k(b))^2(1-p)u+(1-k(b-a))^2p(1-u),\qquad
r=\limsup M/\Delta,\qquad \ell=\limsup \mathcal L/\Delta.
$$
Use zero for the second summand at $p=0$. Then
$$
\limsup \frac{e^2}{\Delta}\ \le\
4\max_{\substack{0\le v\le2\sqrt r\\v^2\le2\ell}}
  \left(\sqrt{\ell-v^2/2}+v\right)^2.
\tag{94.1}
$$
In particular $\limsup e^2/\Delta\le6$ if $\limsup\alpha/\Delta\le(3-2\sqrt 2)/12\simeq0.01429774$. This widens the sufficient threshold of about $0.00344619$ in Corollary 91.1. If $M=o(\Delta)$ then the limsup is at most four. This includes $\alpha=o(\Delta)$ and the case $p/q\to1$ with $u=o(\Delta)$ under the stated hypotheses. The environment may vary along the sequence.

*Proof.* Here $p\le\alpha$ and $u=O(\alpha)$. Keep the positive-source cells among $00,01,11$, whose frequencies are $0,b,b-a$. The remaining cell satisfies $\|d_{10}\|_2\le2\sqrt{pu}=O(\Delta)$. Its logistic $L^2$ norm has the same bound, so $\sqrt{\mathcal L_U}=\sqrt{\mathcal L}+o(\sqrt\Delta)$. On $U$ we have $\beta_U\le2$ and $z_U=2\sqrt M$. Replace the $\beta_U$ in the upper bound by two and normalize $v=\|W_U\|_2/\sqrt\Delta$. Taking a convergent subsubsequence of these bounded $v$ along the limsup proves (94.1). Since $M\le\alpha$ and $\ell\le1$, it suffices to consider the function $\sqrt{1-v^2/2}+v$, increasing up to $2/\sqrt3$, with first crossing of $\sqrt{3/2}$ at $v=(\sqrt6-\sqrt3)/3$. The squared crossing divided by four gives the stated threshold. For $p/q\to1$, $b-a\to0$ and $u=o(\Delta)$ makes the first term of $M$ negligible. $\square$

## 95. A faithful correlated two-qubit separation of the two denominators

Take $\Phi=\operatorname{Tr}_{\rm env}$ on two qubits. Choose $x,y>0$ with $x^2+y^2=1$, $h,\kappa>0$ and $s_0>s_1>0$ with $s_0+s_1=1$. Write $\tau=\operatorname{diag}(s_0,s_1)$, $C=\sqrt\tau$, and use the environment Pauli matrices $W=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, $Z=\operatorname{diag}(1,-1)$ and the retained Pauli matrix $Y_{\rm r}=\begin{pmatrix}0&-i\\i&0\end{pmatrix}$. For small $t>0$ define
$$
\begin{aligned}
p&=\kappa t^2,\qquad q=t^8,\qquad Q=\operatorname{diag}(1-q,q),\qquad
U_t=\begin{pmatrix}\sqrt{1-t^2}&-t\\t&\sqrt{1-t^2}\end{pmatrix},\\
P&=U_t\operatorname{diag}(1-p,p)U_t^*,\qquad
\eta=\tau-hytW,\qquad A^{(0)}=P\otimes\eta,\qquad A=A^{(0)}+t^4Y_{\rm r}\otimes Z,\\
B&=\begin{pmatrix}
(1-q)\tau & \sqrt{q(1-q)}\,y C W C\\
\sqrt{q(1-q)}\,y C W C & q\tau
\end{pmatrix},\qquad
K=\sqrt B(Q^{-1/2}\otimes I),\qquad R=K(P\otimes I)K^*.
\end{aligned}\tag{95.1}
$$

**Proposition 95.1 (Strict denominator separation).** The states $A,B$ in (95.1) are faithful and correlated for sufficiently small $t>0$, with actual retained marginals $P,Q$ and ordinary Petz return $R$. The retained leakage is $\alpha=(1+\kappa)t^2-2\kappa t^4$. For the quantities of §93,
$$
\begin{aligned}
D_0&=\lim_{t\to0}\frac{\Delta}{t^2}
  =h^2y^2\frac{\log(s_0/s_1)}{s_0-s_1}-2(1+\kappa)\log x,\\
E_0&=\lim_{t\to0}\frac{e^2}{t^2}=4[(h+1)^2y^2+(1-x)^2],\\
L_0&=\lim_{t\to0}\frac{\mathcal L}{t^2}
  =\frac{2h^2y^2}{(\sqrt{s_0}+\sqrt{s_1})^2}+(1+\kappa)[y^2+(1-x)^2].
\end{aligned}\tag{95.2}
$$
In the rational profile $h=1$, $\kappa=1/8$, $(s_0,s_1)=(3/5,2/5)$, and $(x,y)=(12/13,5/13)$, the ratio $\alpha/\Delta$ tends to $(1+\kappa)/D_0\simeq2.34376797$. The true score tends to $E_0/D_0\simeq4.98031431$ and the ratio with logistic denominator tends to $E_0/L_0\simeq7.41214653$. At the finite value $t=2^{-20}$ the same ordinary residual satisfies
$$
0<4\Delta<e^2<6\Delta,\qquad 6\mathcal L<e^2 .
\tag{95.3}
$$

*Proof.* Partial tracing gives retained marginals $P,Q$ and complementary marginals $\eta,\tau$ exactly, using the traces of $Y_{\rm r},Z,CWC$. The Schur complement of the bright block of $B$ is $qx^2\tau$. Weyl's bound gives $\lambda_{\min}(A)\ge p\lambda_{\min}(\eta)-t^4>0$ for small $t$. Both joint states differ from the products of their respective marginals. Any environment-only reducing projection for $B$ commutes with $\tau,CWC$. For $A$ it commutes with $\eta$ by the bright diagonal block and with $Z$ by the imaginary off-diagonal perturbation. Each commutant is scalar. The retained off-diagonal is $z=(1-2p)t\sqrt{1-t^2}$, so $P,Q$ do not commute. The lower diagonal entry of $P$ gives the stated $\alpha$.

The normalization of $R$ follows from $\operatorname{Tr}_{\rm env}(K^*K)=I$. The matrix $K^*K$ is the congruence of $\begin{pmatrix}I&yW\\yW&I\end{pmatrix}$ by $I\otimes C$, giving the uniform bounds $(1-y)s_1 I\le K^*K\le(1+y)s_0 I$. They imply that the least eigenvalues of $B$ and $R$ are of order $q$ and $p$, respectively. In each invariant two-dimensional block of $B$, indexed by bright label $i$ and rare label $1-i$, the determinant is $q(1-q)x^2s_i s_{1-i}$. The positive square root of such a block $B_i$ is $(B_i+\sqrt{\det B_i}I)/\sqrt{\operatorname{Tr}B_i+2\sqrt{\det B_i}}$ by Cayley–Hamilton. Its normalized columns give
$$
K=K_0+O(\sqrt q),\qquad K_0=\begin{pmatrix}C&yWC\\0&xC\end{pmatrix}.
\tag{95.4}
$$
The bright eigenvalue is $s_i+O(q)$, the rare eigenvalue is $qx^2s_{1-i}(1+O(q))$ and the bright projection differs from the coordinate projection by $O(\sqrt q)$. Hence
$$
\log B-(\log Q)\otimes I
=\operatorname{diag}(\log\tau,\log(x^2\tau))+O(\sqrt q\,|\log q|).
$$
For $A^{(0)}$, the product source log and the retained source log give $I\otimes\log\eta$ after subtraction. The loss at $A^{(0)}$ is then $D(\eta\Vert\tau)-2\alpha\log x+O(\sqrt q\,|\log q|)$. The interpolating source states between $A^{(0)}$ and $A$ have least eigenvalues bounded below by a positive multiple of $t^2$. Integrating the derivative of $\operatorname{Tr}A\log A$ and using $\|A-A^{(0)}\|_1=4t^4$ gives an error of $O(t^4|\log t|)$. The reference log term obeys the same error by its spectral floor and the retained terms stay exact. The largest eigenvalue of $\eta$ is $s_0+h^2y^2t^2/(s_0-s_1)+O(t^4)$, with the diagonal of $\eta$ unchanged from $\tau$. The binary spectral entropy derivative gives the first formula of (95.2), with $D_0>0$.

Using (95.4) and $P=|0\rangle\langle0|+t\begin{pmatrix}0&1\\1&0\end{pmatrix}+O(t^2)$ gives
$$
A-R=t\begin{pmatrix}-(h+1)yW&(1-x)\tau\\(1-x)\tau&0\end{pmatrix}+O(t^2).
$$
In the order rare $0$, bright $0$, bright $1$, rare $1$, the first-order coefficient is a three-edge path of weights $(1-x)s_0,-(h+1)y,(1-x)s_1$. Its odd–even off-diagonal block is two by two with Frobenius norm squared equal to the sum of squared weights and absolute determinant the product of the end weights. The full trace norm is twice the sum of its singular values, giving $E_0$. For each fixed profile, $\log(s_0/s_1)/(s_0-s_1)\ge2$ and $-2\log x\ge y^2+2(1-x)^2$ imply $6D_0-E_0\ge8(h-1/2)^2y^2+8(1-x)^2+6\kappa y^2>0$. With $h=1/2$, the outer limits $x\uparrow1$, $s_0\downarrow1/2$, and $\kappa\downarrow0$ bring $E_0/D_0$ to six from below while letting $(1+\kappa)/D_0$ diverge.

For $A^{(0)}$ the source root commutes with $P^{is}$. Left multiplication by $P^{-is}$ in the physical boundary difference of §93 and then adjoint leaves the two frequencies of $Q$. If $K_j$ is the retained column of $K$, their coefficients are $(|j\rangle\otimes\sqrt\eta-K_j)(\langle j|\otimes I)(\sqrt P\otimes I)$. Their squared norms are the squared column differences times $\operatorname{Tr}(P F_j)$. The absolute cross term is bounded by $k(b)$ times the sum of those squared norms, with $k(b)\to0$. The Sylvester equation at $C$ gives the derivative of $\sqrt\eta$ as $-hyW/(\sqrt{s_0}+\sqrt{s_1})$. The limiting squared rare-column difference is $y^2+(1-x)^2$. Moreover the Sylvester equation for $\sqrt A-\sqrt{A^{(0)}}$ bounds its Hilbert–Schmidt norm by $O(t^3)$, since the least root eigenvalues are of order $t$. This changes $\sqrt{\mathcal L}$ by at most $O(t^3)$ with the actual marginals fixed and proves the last formula of (95.2).

For the rational profile the analytic estimates in §4 of the accompanying proof give, for $0<t\le1/16$,
$$
\left|e/t-2\sqrt{101}/13\right|\le30t,\qquad
\left|\Delta/t^2-D_0\right|\le (60|\log t|+70)t^2.
\tag{95.5}
$$
These follow by bounding each entry of the normalized root block in (95.4), the two reference logarithms, and the integrated entropy derivative. The source eigenvalue floor throughout interpolation is $t^2/64$. In the logistic estimate take $\delta=t^4$, $c=(5/6)\sqrt{2}\,y$. The column bounds are $ct+20\delta$ and $\sqrt\alpha(\sqrt{26}/13+ct+20\delta)$, with root perturbation at most $8t^3$. At $t=2^{-20}$ the exact Fourier factor is $k(b)=b\sqrt{(1-q)q}/(1-2q)\le 320\delta$, so
$$
\frac{\sqrt{\mathcal L}}t\le
\sqrt{(1+320\delta)[(c+20t^3)^2+(9/8)(\sqrt{26}/13+ct+20\delta)^2]}+8t^2<5/8.
$$
The logarithm integral bounds $D_0$ between $D_{\rm low}=125/507+9/52$ and $D_{\rm up}=125/338+3/16$. The exact replay checks $77/50<e/t<31/20$ from (95.5), $0<D_{\rm low}-1270t^2$, and the rational comparisons $4(D_{\rm up}+1270t^2)<(77/50)^2$, $6(D_{\rm low}-1270t^2)>(31/20)^2$, and $6(5/8)^2<(77/50)^2$. This yields (95.3). $\square$ [Full proof and finite error derivation](../petz-collapse-critical-population-20261202/proof.txt) · [Exact replay](../petz-collapse-critical-population-20261202/verify_exact.py)

## 96. Gaussian and Poisson testing for the physical product pair

**Proposition 96.1 (Critical-copy measured risks).** Take the rational profile of Proposition 95.1, the equal-prior pair $A(t)^{\otimes N},R(t)^{\otimes N}$, and $N\Delta\to\lambda\in(0,\infty)$. Set
$$
a_\lambda=2y\sqrt{\lambda/D_0},\qquad \mu=(9/8)\lambda/D_0,\qquad \nu=x^2\mu.
$$
The environment sign readout has a majority test whose limiting risk is $\Phi_{\rm normal}(-a_\lambda)$. The retained rare count has limiting laws $\mathrm{Pois}(\mu),\mathrm{Pois}(\nu)$ in total variation and limiting optimal equal-prior risk
$$
\tfrac12\sum_{k\ge0}\min(e^{-\mu}\mu^k/k!,e^{-\nu}\nu^k/k!).
\tag{96.1}
$$
The single three-outcome readout of bright plus, bright minus, and rare has joint limiting laws
$$
\mathcal N(-a_\lambda,1)\otimes\mathrm{Pois}(\mu),\qquad
\mathcal N(a_\lambda,1)\otimes\mathrm{Pois}(\nu)
\tag{96.2}
$$
for the normalized bright sign sum and rare count. Its limiting optimal risk is
$$
\tfrac12\,\mathbb E_A\left[\min(1,\exp(2a_\lambda Z+\mu-\nu+K\log(x^2)))\right]
\tag{96.3}
$$
under the first law, where $Z,K$ are the limiting sign and count. This risk is strictly below the Gaussian-only limiting risk. All measured risks bound the limsup of the quantum Helstrom risk from above. That risk has positive liminf at least
$$
\frac{1-\sqrt{1-\exp(-4\lambda L_0/D_0)}}2 .
\tag{96.4}
$$

*Proof.* The product partial trace has exact ordinary return $R(t)^{\otimes N}$ by tensoring the roots and inverse on retained support. The true loss is $N\Delta$ by additivity and $t\sqrt N\to\sqrt{\lambda/D_0}$. The environment measurement $(I+W)/2$ has plus probability $1/2-yt$ under $A$ by its exact marginal, and $1/2+yt+O(t^2)$ under $R$ by (95.4). The triangular-array binomial central limit theorem puts the majority thresholds at $a_\lambda,-a_\lambda$ in standardized coordinates under the two hypotheses. The limit is continuous at the thresholds, giving the same risk for either tie rule.

The retained $F_1$ readout has rare probabilities $\alpha$ and $x^2\alpha+O(t^4)$, as the rare block of $K_0(P\otimes I)K_0^*$ is $x^2\alpha\tau$. Coupling the $N$ Bernoulli trials with independent Poisson variables of the same one-copy mean $r_t$ costs at most $Nr_t^2$ in total variation. Coupling the resulting Poisson sum to its limiting mean costs at most the mean difference. This proves convergence and (96.1). The limiting log likelihood under $R$ versus $A$ at count $k$ is $\mu-\nu+k\log(x^2)$.

For the three-outcome measurement the retained and environment projectors commute. Let $S$ be the one-copy bright sign, zero on rare, so $\mathbb E_A S=-2yt+O(t^2)$, $\mathbb E_R S=2yt+O(t^2)$ and $\mathbb E S^2=1-r_t$. The one-copy characteristic function at $(u/\sqrt N,v)$ is $\mathbb E e^{iuS/\sqrt N}+r_t(e^{iv}-1)$. Its $N$th power tends to the product characteristic function in (96.2). To obtain the risk, the conditional bright plus probabilities are $1/2\pm yt+O(t^2)$. The sign-dependent log-likelihood coefficient is $4yt+O(t^2)$ and the sign-independent coefficient in the conditional bright law is $O(t^3)$ because both products of plus and minus probabilities are $1/4-y^2t^2+O(t^3)$. The bright/rare log likelihood contributes $\mu-\nu+K_N\log(x^2)+o_{\mathbb P}(1)$ at count $K_N$. This gives convergence in distribution of the full log likelihood to the exponent of (96.3). The function $\min(1,\exp(\cdot))$ is bounded and continuous, giving risk convergence. The positive Poisson likelihood ratios differ across counts. They shift the Gaussian decision threshold over intervals of positive Gaussian measure where the preferred decision depends on the count, giving strict improvement.

For the lower bound, evaluation on at most four frequencies gives $\|H(0)\|_2^2\le4\mathcal L$ by the Gram trace argument in §93. For root fidelity $F(A,R)$, the two physical amplitudes yield $2(1-F(A,R))\le\|H(0)\|_2^2$ by the polar decomposition. Thus $\liminf F(A,R)^{2N}\ge\exp(-4\lambda L_0/D_0)$ and the fidelity–trace inequality gives (96.4). The product retained rank is $2^N$. The exact unrestricted quantum risk remains open for this product limit. $\square$

## Sources and scope for §§93–96

The proof and exact replay were independently audited. The audit verified the signed cell trace, faithful strip slack, supported extension, strict finite separation and Gaussian testing limit. Its §6 derived the Poisson and joint limits and the fidelity lower bound. [Accepted proof](../petz-collapse-critical-population-20261202/proof.txt) · [Exact replay](../petz-collapse-critical-population-20261202/verify_exact.py) · [Independent audit](../petz-critical-population-audit-20261202/audit.txt)

Section 93 uses Yang's faithful boundary identity. The logistic comparison, exact remainder and scalar evaluation estimate also occur in the local antecedent *petz-optimal-coefficient-20261121/codex-proof.txt*, §§2–3. The support argument here extends the inequality to finite supported inputs. Section 94 strengthens the sufficient threshold of Corollary 91.1. Proposition 92.1 instead concerns the retained binary readout gap $G$ in the sector $\alpha=o(\Delta)$. The denominator in Proposition 95.1 is the two-boundary logistic energy $\mathcal L$. The transfers in §§87–88 start with a strict excess in the true score. The witness here gives $e^2/\Delta<6<e^2/\mathcal L$ at the certified scale. Section 69 uses a different flagged family for its marked Poisson approximation. The Poisson law in §96 comes from the observed rare retained eigenline of the same faithful pair as §95. [Theory #189](https://github.com/the-omega-institute/trureturing-source-theories/pull/189) · [Theory #184](https://github.com/the-omega-institute/trureturing-source-theories/pull/184) · [Yang v1](https://arxiv.org/html/2609.33815v1#S2.Thmtheorem1) · [Yang v2](https://arxiv.org/html/2609.33815v2#S2.Thmtheorem1)

**Outstanding.** The unrestricted rank-two equality $C(2)=6$, the upper bound six throughout the whole critical regime, and the existence of a fixed positive true-score margin above six along a sequence of vanishing positive loss remain open.

## 追加锚（本行以下为增补区）

## 97. Finite angle and slack bound at retained rank two

Let $\Phi$ be a finite CPTP map and $\rho,\sigma$ be density matrices with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. Let $P=\Phi(\rho)$ and $Q=\Phi(\sigma)$, with $\operatorname{rank}Q=2$. Use natural logarithms, support inverses and the full trace norm. The ordinary Petz return, loss and error are

$$
R=\sqrt\sigma\,\Phi^*(Q^{-1/2}P Q^{-1/2})\sqrt\sigma,\qquad
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q),\qquad e=\|\rho-R\|_1.
\tag{97.1}
$$

Restrict the source to $\operatorname{supp}\sigma$ and the retained space to $K=\operatorname{supp}Q$. For positive $C$ on the restricted source, $C\le c\sigma$ for some finite $c$, so $\Phi(C)$ is supported on $K$. The restricted map is CPTP. Let $V$ be a Stinespring isometry into $K\otimes E$, and put $A=V\rho V^*$, $B=V\sigma V^*$, $X=\sqrt A$ and $Y=\sqrt B$. The partial traces of $A,B$ are exactly $P,Q$. Isometric invariance preserves the loss and the error. For example the lifted return on $P$ is $VRV^*$ since the restricted channel adjoint is $Z\mapsto V^*(Z\otimes I_E)V$ and $\sqrt B=V\sqrt\sigma V^*$. This intertwining also holds for the rotated returns with supported powers. Writing $r_\sigma=\operatorname{rank}\sigma$, a minimal $E$ has dimension equal to the restricted Choi rank, at most $2r_\sigma$. Any such isometry requires $r_\sigma\le2\dim E$. The ranks of $A,B$ are those of $\rho,\sigma$. Retained operators in joint expressions are lifted by $I_E$.

On $K$, write $(p_0,p_1)=(1-p,p)$ and $(q_0,q_1)=(1-q,q)$ in decreasing order, with respective eigenlines $J_i,F_i$. Choose resolving lines at degeneracy. Write $\delta=\sin\theta=\sqrt{\operatorname{Tr}_{\rm ret}(J_0F_1)}$, $h_i=p_i/q_i$ and $\alpha=\operatorname{Tr}_{\rm ret}(PF_1)=p+(1-2p)\delta^2$. Let

$$
L=\sum_i h_iF_i,\qquad D_0=\|X-\sqrt L\,Y\|_2,\qquad M_*=1+\frac{\log 2}{\pi}.
$$

For cells $c=(i,j)$ with $p_i>0$ set $h_c=p_i/q_j$ and $d_c=XJ_iF_j-\sqrt{h_c}J_iF_jY$. As in §93, the physical logistic energy and true slack are

$$
\mathcal L=\int_{\mathbb R}w(s)\left\|\sum_c h_c^{is}d_c\right\|_2^2\,ds,\qquad
w(s)=\frac{\pi}{\cosh(2\pi s)+1},\qquad
\mathcal R=\Delta-\mathcal L\ge0.
\tag{97.2}
$$

**Theorem 97.1 (Finite angle and slack bound).** For any of these supported inputs and finite dilations,

$$
\begin{aligned}
e&\le \sqrt{2\Delta}+4(1-2p)\delta
       +16 M_*(\sqrt p+\sqrt{h_0q})D_0,\\
D_0&\le 2\sqrt{\Delta-\mathcal R}
       +\sqrt2(\sqrt{1-p}-\sqrt p)\delta.
\end{aligned}
\tag{97.3}
$$

With $k(t)=(t/2)/\sinh(t/2)$ and $k(0)=1$, a second bound is

$$
D_0\le
\begin{cases}
\sqrt{2/(1+k(\log(h_1/h_0)))}\bigl(\sqrt{\Delta-\mathcal R}+4\delta\bigr),&p>0,\\
\sqrt{\Delta-\mathcal R}+4\delta,&p=0.
\end{cases}
\tag{97.4}
$$

For $\Delta>0$, substituting either upper bound for $D_0$ into (97.3) gives a sufficient finite test for $e^2\le6\Delta$ by comparing the resulting right side to $\sqrt{6\Delta}$.

*Proof.* Write $S_c=XJ_iF_j$, $T_c=\sqrt{h_c}J_iF_jY$ and $m_c=p_i\operatorname{Tr}_{\rm ret}(J_iF_j)$. Each family is separately orthogonal in the complex Hilbert–Schmidt inner product $\langle S,T\rangle=\operatorname{Tr}(S^*T)$. For $S_c$, cycle the trace to use $F_jF_l=0$ for distinct $j,l$, then use $J_iPJ_k=p_i\mathbf 1_{i=k}J_i$. For $T_c$, first use $J_iJ_k=0$ for distinct $i,k$, then $F_jQF_l=q_j\mathbf 1_{j=l}F_j$. Both squared cell norms equal $m_c$. Zero-source cells have zero amplitudes since $XJ_i=0$ there. With $H(s)=\sum_c h_c^{is}d_c$, the logistic Fourier transform gives

$$
\mathcal L=\sum_{c,d}k(\log h_c-\log h_d)\operatorname{Re}\langle d_c,d_d\rangle.
$$

Off the diagonal these real pairings are the negatives of the real mixed pairings $\langle S_c,T_d\rangle+\langle T_c,S_d\rangle$. Shifting frequencies by $\log h_{00}$ gives the mean $\sum_c k_c d_c$, where $k_c=k(\log(h_c/h_{00}))$. Subtracting its squared norm from $\mathcal L$ gives the centered form with coefficients $k(\log(h_c/h_d))-k_c k_d$. For faithful $A,B$, the exact slack is (93.5) with $f(z)=X-A^{1/2-z}P^zQ^{-z}B^z$. Yang's two Schwarz defects vanish for the homomorphic adjoint of the partial trace. Section 101 records the prior exact spectral representation of this same physical loss.

Put $P^{\rm d}=\sum_i p_i F_i$ and $\widetilde d_i=XF_i-\sqrt{h_i}F_iY$. The off-diagonal cells of $H(s)$ contribute at most $2\delta$ in norm by the separate orthogonalities and their total mass $\delta^2$. Set $D=J_0-F_0$. Then $J_1-F_1=-D$ and $D^2=\delta^2I_K$. Replacing $J_iF_i$ by $F_i$ in the two diagonal cells costs at most $\delta$ for each amplitude family. For the source the column spaces on the right are separated by $F_i$, and the sum of squared errors is $\operatorname{Tr}(AD(F_0+F_1)D)=\delta^2$. For the reference the left ranges $DF_0$ and $DF_1$ are orthogonal, giving the sum $\sum_i h_i\delta^2 q_i=\delta^2$. Thus for $p>0$ the difference from $\sum_i h_i^{is}\widetilde d_i$ has norm at most $4\delta$. Its two-frequency Gram has diagonal one and off-diagonal $g=k(\log(h_1/h_0))$. The coefficient directions given by the sum and difference show that squared evaluation at zero is bounded by $2/(1+g)$ times the energy, with the coincident-frequency case given by the sum alone. The logistic $L^2$ triangle inequality proves (97.4). At $p=0$, compare directly to $h_0^{is}(X-\sqrt{h_0}F_0Y)$. The changed source term at cell $00$ has error $XJ_0F_1$ of norm $\delta$ since $XJ_0=X$. The reference error has norm $\delta$. The off-diagonal cell contributes at most $2\delta$. This gives the one-frequency bound in (97.4).

For (97.3), (93.4)'s projector Gram argument gives $\|H(0)\|_2\le2\sqrt{\mathcal L}$ from at most four frequencies. Explicitly, the rank-one projectors onto $u^{i\omega/(2\pi)}$ in $L^2(e^{-u}du)$ have Hilbert–Schmidt Gram $k(\omega-\omega')$ by the gamma integral. The sum of the coefficients of any projector combination is its trace. Cauchy–Schwarz bounds its squared trace by its squared Hilbert–Schmidt norm times the dimension of the vectors' span. Apply entrywise to $H$. Since $\operatorname{Tr}_E B=Q$,

$$
\|(\sqrt P-\sqrt{P^{\rm d}})Q^{-1/2}Y\|_2^2
=\operatorname{Tr}_{\rm ret}(\sqrt P-\sqrt{P^{\rm d}})^2
=2(\sqrt{1-p}-\sqrt p)^2\delta^2.
$$

Adding this square root to the bound on $H(0)=X-\sqrt P Q^{-1/2}Y$ proves the estimate on $D_0$ in (97.3).

For $s\in\mathbb R$ use the actual rotated partial-trace Petz maps

$$
R_s(Z)=B^{1/2+is}Q^{-1/2-is}ZQ^{-1/2+is}B^{1/2-is}.
\tag{97.5}
$$

They are CPTP on $K$ by the sandwich and the identity $\operatorname{Tr}_E B=Q$. In particular $R_0(P)=VRV^*$. At the auxiliary diagonal input of the same map,

$$
R_s(P^{\rm d})=h_0 B+(h_1-h_0) B^{is}YF_1Y B^{-is}.
$$

For faithful $B$, $B^{is}YF_1$ and $YF_1 B^{is}$ have Hilbert–Schmidt norm $\sqrt q$. The trace norm of their left Gram difference is bounded by $2\sqrt q\|Y[B^{is},F_1]\|_2$. For $x,y>0$,

$$
x|x^{2is}-y^{2is}|\le4(1+|s|)|x-y|.
$$

When $y/x\in[1/2,2]$ integrate the derivative of the power along the real segment, where the modulus of the derivative is at most $4|s|/x$. Otherwise use $|x-y|\ge x/2$ and the difference bound of two. In an eigenbasis of $Y$ this gives $\|Y[B^{is},F_1]\|_2\le4(1+|s|)\|[Y,F_1]\|_2$. Self-adjointness of $X$ gives

$$
|\sqrt{h_1}-\sqrt{h_0}|\,\|[Y,F_1]\|_2
=\|(X-\sqrt L Y)-(X-\sqrt L Y)^*\|_2\le2D_0.
$$

Multiplying by the remaining factor $(\sqrt{h_1}+\sqrt{h_0})\sqrt q$ bounds the diagonal-input return difference by $16(1+|s|)(\sqrt p+\sqrt{h_0q})D_0$. This holds also when $h_1=h_0$, since the returns at $P^{\rm d}$ then coincide. Trace-norm contraction of both maps adds at most $2\|P-P^{\rm d}\|_1=4(1-2p)\delta$ on the actual input $P$. The first absolute moment of $w$ is $(\log 2)/\pi$, obtained by integrating its positive-side survival function $1/(1+e^{2\pi s})$ and doubling.

The universal recovery inequality in Yang v2 Theorem II.2, Eq. (II.11), gives $D_{\rm M}(A\Vert\int w(s)R_s(P)\,ds)\le\Delta$ for the weight and rotation in Eq. (II.1). Measuring the sign projection of the state difference and applying classical Pinsker gives $\|A-\int w(s)R_s(P)\,ds\|_1\le\sqrt{2\Delta}$. Adding the averaged rotation error proves the first estimate in (97.3). [Yang v2, Theorem II.2](https://arxiv.org/html/2609.33815v2#S2.Thmtheorem2)

For supported singular data, mix both joint states with $I/(2\dim E)$ at a common weight tending to zero and take their actual marginals. Joint convexity and lower semicontinuity give convergence of the two relative entropies separately. Retained lines can stay fixed for these scalar mixtures. The reference marginal remains invertible on $K$ in the limit. The missing source cells tend to zero by their masses, and surviving cells converge at each $s$. Each full phased amplitude family has squared norm one, so dominated convergence gives convergence of $\mathcal L$ and $\mathcal R\ge0$. The powers $B^{1/2\pm is}$ are continuous at zero with value zero and the rotated returns are densities. Their averages converge by dominated convergence in trace norm. These pointwise approximations extend the estimates to the given supported datum, with the same constants for every dimension and rank. $\square$

## 98. The limiting coefficient at nearly aligned collapse

**Corollary 98.1 (Coefficient two).** Consider any sequence as in Theorem 97.1 with $\Delta>0$ and $p,q,\Delta\to0$. If $\limsup\delta/\sqrt\Delta\le c<\infty$, then

$$
\limsup\frac{e^2}{\Delta}\le(\sqrt2+4c)^2.
\tag{98.1}
$$

In particular $\delta=o(\sqrt\Delta)$ gives coefficient two, and $c\le(\sqrt6-\sqrt2)/4$ suffices for six. Source ranks and finite dimensions may vary along the sequence, and the conclusion holds for arbitrary $p/q$, $\Delta/q$ and $\alpha/\Delta$.

*Proof.* Here $h_0=(1-p)/(1-q)$ stays bounded, $\sqrt p+\sqrt{h_0q}\to0$ and (97.3) gives $D_0=O(\sqrt\Delta)$ since $\mathcal L\le\Delta$. Divide (97.3) by $\sqrt\Delta$ and take the limsup. $\square$

## 99. Sharpness with faithful correlated inputs

**Proposition 99.1 (Sharpness at prescribed population).** For every $r\in[0,\infty]$ there is a faithful correlated two-qubit family for the physical partial trace with $p,q,\Delta\to0$, $\Delta>0$, $\delta=o(\sqrt\Delta)$, $\alpha/\Delta\to r$ and $e^2/\Delta\to2$. Both joint states have off-diagonal retained blocks and no nontrivial environment-only reducing projection. Their retained marginals are noncommuting. The source and its actual ordinary return are also noncommuting for sufficiently small parameters.

*Proof.* Let $t>0$ be sufficiently small, $q=e^{-1/t^2}$ and $\delta=t/\sqrt{\log(1/t)}$. Take $p=2rt^2$ for $0<r<\infty$, $p=t^3$ for $r=0$ and $p=t$ for $r=\infty$. Write $W=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ and $Z=\operatorname{diag}(1,-1)$ on the environment, and $W_{\rm r}=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ and $Y_{\rm r}=\begin{pmatrix}0&-i\\i&0\end{pmatrix}$ on the retained qubit. Let $U$ be the real rotation with first column $(\sqrt{1-\delta^2},\delta)^{\mathsf T}$ and second column $(-\delta,\sqrt{1-\delta^2})^{\mathsf T}$. Set

$$
\begin{aligned}
P&=U\operatorname{diag}(1-p,p)U^*, & Q&=\operatorname{diag}(1-q,q),\\
\tau&=I/2+t^3 Z, & \eta&=\tau+t W,\\
A_0&=P\otimes\eta, & B_0&=Q\otimes\tau,\\
A&=A_0+t^8Y_{\rm r}\otimes Z, & B&=B_0+qt^8W_{\rm r}\otimes W.
\end{aligned}
\tag{99.1}
$$

Both perturbations have zero partial traces, so the product marginals stay exact. The joint minima are bounded above and below by positive multiples of $p,q$ respectively, by the product eigenvalues and the perturbation norms. The actual source, reference and ordinary return have rank four, and the actual partial trace has Choi rank two. An environment-only reducing projection for $A$ commutes with $\eta$ by the $00$ block and with $Z$ by the imaginary part of the $01$ block. Only scalar projections have both properties since $\eta$ contains $tW$. For $B$ use its blocks proportional to $\tau$ and $W$. The retained commutator is nonzero since $P_{01}=(1-2p)\delta\sqrt{1-\delta^2}>0$ and the eigenvalues of $Q$ differ.

For the underlying product-reference model the partial trace sends $B_0$ to $Q$ and its ordinary return on $P$ is $R_{\rm prod}=P\otimes\tau$. The product-reference loss identity $\Delta=D(A\Vert P\otimes\tau)$ for an arbitrary supported $A$ with marginal $P$ is the earlier model in the archived *The ordinary Petz recovery modulus at fixed output support rank*, §2. In particular the loss for $(A_0,B_0)$ equals $D(\eta\Vert\tau)$. Since $\eta,\tau$ have the same diagonal and their spectral shifts about $1/2$ are $\sqrt{t^2+t^6}$ and $t^3$, binary entropy expansion gives $\Delta_0=2t^2+O(t^4)$.

Along the source interpolation the joint minimum is at least a positive multiple of $p$. Differentiating trace entropy bounds its change by $O(t^8(1+|\log p|))$. Since $B_0\ge c q I$ for a constant $c>0$, the order $(1-Ct^8)B_0\le B\le(1+Ct^8)B_0$ holds for some $C>0$. Operator monotonicity yields $\|\log B-\log B_0\|_\infty=O(t^8)$. Together with $\|\log B_0\|_\infty=O(t^{-2})$ this bounds the joint cross-entropy change by $O(t^6)$. The retained divergence is the same for both pairs. Hence $\Delta=2t^2+O(t^4)$, and the formulas for $\delta$ and $\alpha$ give $\delta/\sqrt\Delta\to0$ and the claimed population limits.

The difference $D_B=\sqrt B-\sqrt{B_0}$ solves $\sqrt B D_B+D_B\sqrt{B_0}=B-B_0$. In the left and right eigenbases of the roots the eigenvalue sums are bounded below by a positive multiple of $\sqrt q$. Consequently $\|D_B\|_2=O(\sqrt q\,t^8)$ and $\|D_B Q^{-1/2}\|_2=O(t^8)$. The factors $\sqrt B Q^{-1/2}\sqrt P$ and $\sqrt{B_0}Q^{-1/2}\sqrt P$ have Hilbert–Schmidt norm one by the common reference marginal. Their left Grams differ by $O(t^8)$ in trace norm, giving $\|R-R_{\rm prod}\|_1=O(t^8)$. Here $R$ is the original ordinary return on the joint space of (99.1). Since $\|A-A_0\|_1=4t^8$ and $\|A_0-R_{\rm prod}\|_1=\|P\otimes tW\|_1=2t$, we have $e=2t+O(t^8)$ and $e^2/\Delta\to2$. Also $[A_0,R_{\rm prod}]=t^4P^2\otimes[W,Z]$ has norm of order $t^4$ and the perturbation changes the commutator by $O(t^8)$. $\square$

The logistic fraction of these witnesses is $\mathcal L/\Delta\to1/2$. In fact the product amplitude is $P^{1/2+is}Q^{-is}\otimes(\sqrt\eta-\sqrt\tau)$ with a retained factor of Hilbert–Schmidt norm one. The environment root expansion gives $\sqrt\eta-\sqrt\tau=(t/\sqrt2)W-(t^2/(2\sqrt2))I+O(t^3)$, and the first two terms are orthogonal. Thus $\mathcal L_{\rm prod}=t^2+O(t^4)$. The source root changes by $O(t^8/\sqrt p)$ by the same Sylvester estimate, and the reference amplitude changes by $O(t^8)$ uniformly in $s$ from $\|D_B\|_2$ and the $q^{-1/2}$ bound. The logistic $L^2$ triangle inequality gives $\mathcal L=t^2+O(t^4)$ on every profile.

The full slack-sensitive comparison in (94.1) already gives at most six on every finite-$r$ witness, even when the simpler population-only threshold $(3-2\sqrt2)/12$ fails. In the notation of §94, $M/\Delta\to r$ because $b\to\infty$, $b-a\to\infty$ and $\delta^2=o(\Delta)$. With $\ell=1/2$, the right side of (94.1) equals

$$
\begin{cases}
4(\sqrt{1/2-2r}+2\sqrt r)^2, & 0\le r\le1/6,\\
6, & r\ge1/6.
\end{cases}
$$

Indeed the unconstrained maximizing argument is $v=2\sqrt{\ell/3}$, admitted when $r\ge1/6$. For $p=t$, the population hypothesis of §94 fails. Theorem 93.1 still certifies six on this witness. Drop cell $10$, whose norm and logistic $L^2$ contribution are at most $2\sqrt p\,\delta=o(\sqrt\Delta)$. The remaining three-frequency evaluation bound gives $e\le2\sqrt{3\mathcal L}+o(\sqrt\Delta)$ and hence a limsup at most six. The new upper bound gives two throughout the nearly aligned collapse regime without a cap on $\mathcal L/\Delta$ or $\alpha/\Delta$ beyond the physical inequality $\mathcal L\le\Delta$.

For the physical pinching comparisons of Main Theory §13.2, $j_P=H_{\rm bin}(\alpha)-H_{\rm bin}(p)$, where $H_{\rm bin}$ is binary entropy. At each finite positive $r$ the increment $\alpha-p\sim t^2/\log(1/t)$ and $\alpha/p\to1$, so $j_P/\Delta\to1$ by the mean value theorem. On the $p=t$ profile the limit is $1/2$. The bright Jensen gap in $j_Q=D(P\Vert Q)-D(P\Vert\operatorname{diag}_P Q)$ contributes asymptotically $-\delta^2\log q=1/\log(1/t)$ since its other logarithmic terms differ by $O(\delta^2+q)$. The rare gap is nonnegative. Hence $j_Q/\Delta\to\infty$, and neither sufficient small pinching-cost test in Main Theory Corollary 13.2 certifies six on these positive and infinite population profiles.

## 100. Optimal critical-copy testing for the sharpness witnesses

**Proposition 100.1 (Optimal equal-prior quantum risk).** Take any profile of (99.1), its actual ordinary Petz return $R$ and integer $N=N(t)$ with $N\Delta\to\lambda\in(0,\infty)$. For testing $A^{\otimes N}$ against $R^{\otimes N}$ with equal priors, the optimal risk over all quantum measurements satisfies

$$
\lim_{t\downarrow0}\left(\frac12-\frac14\|A^{\otimes N}-R^{\otimes N}\|_1\right)
=\Phi_{\rm N}(-\sqrt{\lambda/2}),
\tag{100.1}
$$

where $\Phi_{\rm N}$ is the standard normal distribution function. The product channel has ordinary return $R^{\otimes N}$, true loss $N\Delta$ and retained reference rank $2^N$.

*Proof.* The product identities follow from the tensor factors of the channel adjoint, support inverse, roots and relative entropies. Set $A'=P\otimes(I/2+tW)$ and $R'=P\otimes I/2$. The estimates in §99 give $\|A-A'\|_1+\|R-R'\|_1=O(t^3)$. Telescoping tensor powers costs at most $N$ times this difference, which tends to zero since $Nt^2\to\lambda/2$. Thus the two Helstrom risks differ by a quantity tending to zero.

The common retained tensor factor cancels in the trace norm. The commuting environment hypotheses are Bernoulli with probabilities $1/2+t$ and $1/2$ for the $W=+1$ observation. At plus count $K$, the log likelihood ratio is $K\log(1+2t)+(N-K)\log(1-2t)$. Its real zero divided by $N$ is

$$
\frac{-\log(1-2t)}{\log(1+2t)-\log(1-2t)}
=\frac12+\frac t2+O(t^2).
$$

It is increasing in $K$ as a likelihood test. The standardized thresholds tend to $-\sqrt{\lambda/2}$ under $A'$ and $+\sqrt{\lambda/2}$ under $R'$ since their binomial deviations are asymptotic to $\sqrt N/2$. The triangular-array central limit theorem gives the two limiting error probabilities, with either tie rule by continuity of the Gaussian law. This proves (100.1) for the original noncommuting quantum hypotheses. $\square$

## 101. Exact loss kernel, provenance and open scope

For faithful $A,B$, the four-cell spectral identity specializes the archived *Exact dyadic deficit decomposition for an actual mixed retained state*, `petz-dyadic-mixed-20261122/proof.txt`, lines 1–40, SHA-256 `0c5bd86e3959e47c098987982a6655113415bd3b36db1dbfcb1b116721dbe79a`. The earlier proof treats arbitrary faithful mixed retained marginals in every finite retained dimension and uses precisely the ordered products $J_iF_j$. It also recovers the commuting kernel of Main Theory §13.1. [Main Theory §13.1](https://github.com/the-omega-institute/trureturing-source-theories/blob/df462fbae8bc45c8bb70eba0e85239bc1c46d8c8/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md#L845)

Choose left and right joint eigenbases with indices $a,b$ and eigenvalues $\mu_a,\lambda_b$ for $A,B$, respectively. At each entry let $z_c=\sqrt{\mu_a}(J_iF_j)_{ab}$ and $x_c=\sqrt{h_c\lambda_b/\mu_a}$. Then $(d_c)_{ab}=(1-x_c)z_c$. Define $f_1(u)=u\log u/(u-1)$, continuously at $1$, and the kernel

$$
K_1(u,v)=(1+\sqrt u)(1+\sqrt v)\frac{f_1(u)-f_1(v)}{u-v}
$$

using continuous divided differences. The exact faithful loss and slack are

$$
\begin{aligned}
\Delta &=\sum_{a,b}\sum_{c,d}\overline{(d_c)_{ab}}\,(d_d)_{ab}\,K_1(x_c^2,x_d^2),\\
\mathcal R &=2\sum_{a,b}\int_0^\infty\frac{z}{1+z}
\left|\sum_c\frac{(d_c)_{ab}}{x_c+z}\right|^2\,dz.
\end{aligned}
\tag{101.1}
$$

For the first formula set $U=\log u$, $V=\log v$. Direct substitution gives

$$
(1-\sqrt u)(1-\sqrt v)K_1(u,v)
=-\tfrac12(U+V)+e^{(U+V)/2} k(U-V)
-\tfrac12(U-V)\coth\bigl(\tfrac12(U-V)\bigr).
$$

With $u=x_c^2$, $v=x_d^2$, the gap $U-V$ depends only on the cells. Separate orthogonality of the $S_c,T_c$ and their equal masses cancel the $k$ and $\coth$ terms after summation. The linear term gives the joint relative entropy from $\sum_c S_c=X$ and subtracts $\sum_c m_c\log h_c=D(P\Vert Q)$. The dyadic scalar identity, obtained by applying the displayed formula at $U/2,V/2$ and using the double-angle identities, yields

$$
K_1(u,v)-k(\log(u/v))=2\int_0^\infty\frac{z}{(1+z)(\sqrt u+z)(\sqrt v+z)}\,dz.
$$

This is the archived compact resolvent representation after changing its variable to $z$ by $\xi=z/(1+z)$. The factor two comes from the dyadic identity. Equivalently the resolvent kernel follows by taking divided differences of $f_1(u)=\int_0^\infty u\,dz/[(1+z)(u+z)]$ at $\sqrt u,\sqrt v$. Subtracting the logistic Gram in (97.2) gives the second formula in (101.1). The faithful formulas specify the kernel with the actual cell coefficients, including multiplicities through the basis indices. The supported theorem uses $\mathcal R=\Delta-\mathcal L$ and the pointwise support limit in §97.

The signed cell energy, projective evaluation bound and reflected-strip slack come from Theory #197, §§93–94. Theory #189 gives the earlier population estimate and comparison family. The rotated recovery inequality uses the convention of Yang v2 Eq. (II.1) and Theorem II.2. Sutter, Berta and Tomamichel give the earlier universal-recovery inequality. [Theory #197](https://github.com/the-omega-institute/trureturing-source-theories/pull/197) · [Theory #189](https://github.com/the-omega-institute/trureturing-source-theories/pull/189) · [Yang v2](https://arxiv.org/html/2609.33815v2#S2.Thmtheorem2) · [Sutter–Berta–Tomamichel](https://arxiv.org/html/1604.03023v3)

The product-reference Pinsker model and its leading coefficient two are from the archived `ordinary-petz-output-rank-modulus.txt`, §2, SHA-256 `6fc02eac877c56f708e58a4a9cf7ca6a696af26c2d9dd5d861f72198b770bbb0`. The contribution of §§99–100 is stability of the sharpness and the exact optimal testing limit under the displayed faithful coherent perturbations without reducing environmental flags and with prescribed population limits. The Gaussian risk law also appears in earlier archived experiments, including `petz-binary-round-trip-gaussian-window.txt` and `petz-local-helstrom-gaussian-limit.txt`. Theory #197 §96 studies measured Gaussian, Poisson and joint limits for its different witness. [Theory #197](https://github.com/the-omega-institute/trureturing-source-theories/pull/197)

The linked research proof incorporates the independent audit's precedence and slack corrections. The Python replay uses mpmath 1.3.0 at 140 decimal digits to cross-check the kernel and inequalities on sample matrices and evaluate the comparison binomial risks. At $\lambda=2$ it gives $0.158577054$ at $N=1600$, with Gaussian limit $0.158655254$. The proof of the bound and the actual quantum risk limit is analytic. [Research proof](../petz-nearly-aligned-collapse-20261202/proof.txt) · [Independent audit](../petz-nearly-aligned-collapse-20261202/audit.txt) · [Numerical replay](../petz-nearly-aligned-collapse-20261202/replay.py)

The sharp envelope for positive $c$ in (98.1), the bound six throughout the full critical-population regime and the existence of a strict above-six small-loss sequence remain open. In particular $C(2)=6$ remains open for the supremum of $e^2/\Delta$ over all finite supported data with $\operatorname{rank}Q=2$ and $\Delta>0$. The risk identity in §100 concerns the stated witnesses.

## 追加锚（本行以下为增补区）

## 102. Finite critical-angle bound for ordinary Petz recovery

Use natural logarithms and the full trace norm. Let $\Phi$ be a finite-dimensional CPTP map and $\rho,\sigma$ be densities with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. Put $P=\Phi(\rho)$, $Q=\Phi(\sigma)$ with $\operatorname{rank}Q=2$, $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$, and $e=\|\rho-R\|_1$, where $R=\sqrt{\sigma}\,\Phi^\dagger(Q^{-1/2} P Q^{-1/2})\sqrt{\sigma}$ and the inverse is on the support. Use the partial-trace dilation of the supported map as in §97, lifting $\rho,\sigma$ to $A,B$. Write $X=\sqrt A$ and $Y=\sqrt B$.

On the retained support let $p_0=1-p$, $p_1=p$, $q_0=1-q$, $q_1=q$ be decreasing eigenvalues of $P,Q$, respectively, with eigenlines $J_i,F_j$. Use $\delta=\sin\theta=\sqrt{\operatorname{Tr}_{\rm ret}(J_0 F_1)}$ and $\cos\theta=\sqrt{1-\delta^2}$. Retained operators in joint products are tensored with the environment identity. With $h_{ij}=p_i/q_j$, set
$$
\begin{aligned}
S_{ij}&=XJ_iF_j,\qquad T_{ij}=\sqrt{h_{ij}}\,J_iF_jY,\qquad d_{ij}=S_{ij}-T_{ij},\\
\mathcal L&=\int_{\mathbb R}w(s)\left\|\sum_{i,j}h_{ij}^{is}d_{ij}\right\|_2^2\,ds,\qquad S=\Delta-\mathcal L\ge 0,\\
w(s)&=\frac{\pi}{\cosh(2\pi s)+1},\qquad k(v)=\frac{v/2}{\sinh(v/2)},\qquad k(0)=1 .
\end{aligned}
$$

A zero-source cell is zero and is omitted in phased sums. The two amplitude families separately have orthogonal cells of squared norm $m_{ij}=p_i\operatorname{Tr}_{\rm ret}(J_iF_j)$. The Fourier transform of $w$ is $k$, so the signed Gram from §93 has coefficients $k(\log(h_{ij}/h_{nl}))$. Let $E_j$ be the isometric inclusion of the environment on $F_j$ and choose their phases so that $J=\cos\theta E_0+\delta E_1$ is its inclusion on $J_0$. Define
$$
\begin{aligned}
C &= J^\dagger XJ/\sqrt{p_0}, & K_j&=(Y/\sqrt{q_j})E_j,\qquad r_j=\|K_j-E_j C\|_2,\\
z &=(1-2p)\delta\cos\theta, &
D_0&=\|X-\sqrt{h_0 F_0+(p/q)F_1}\,Y\|_2,\qquad h_0=p_0/q_0,\quad M=1+\log(2)/\pi .
\end{aligned}
$$

**Theorem 102.1 (Finite bound with the actual rare-reference cell).** For the supported rank-two data above, including singular $A,B$ and $p=0$,
$$
\begin{aligned}
e &\le \sqrt{2\Delta}
 +16M(\sqrt p+\sqrt{h_0q})D_0
 +4(1-2p)\delta^2+2|z|\bigl[\min(1,r_1)+2Mr_0\bigr],\\
D_0 &\le 2\sqrt{\Delta-S}+\sqrt 2(\sqrt{1-p}-\sqrt p)\delta .
\end{aligned}
\tag{102.1}
$$

The terms $|z|\min(1,r_1)$ and $|z|r_0$ can respectively be bounded by $\min(|z|,(1-2p)\cos\theta\,\|d_{01}\|_2/\sqrt{p_0})$ and $(1-2p)\delta\,\|d_{00}\|_2/\sqrt{p_0}$. For $p>0$ put $a=\log(p_0/p)$, $b=\log(q_0/q)$ and assign the frequencies $\omega_{00},\omega_{01},\omega_{11},\omega_{10}=0,b,b-a,-a$. For $U=\{00,01,11\}$ use
$$
\begin{aligned}
\mathcal L_U &= \Delta-S-\|d_{10}\|_2^2
 -2\sum_{j\in U}k(\omega_{10}-\omega_j)\operatorname{Re}\langle d_{10},d_j\rangle,\\
T&=\|d_{00}\|_2^2+\|d_{11}\|_2^2+2k(b-a)\operatorname{Re}\langle d_{00},d_{11}\rangle,\\
I&=k(b)\operatorname{Re}\langle d_{01},d_{00}\rangle
   +k(a)\operatorname{Re}\langle d_{01},d_{11}\rangle,\qquad
\|d_{01}\|_2^2=\mathcal L_U-T-2I .
\end{aligned}
\tag{102.2}
$$

For $p=0$ use $\mathcal L_U=\mathcal L$, $T=\|d_{00}\|_2^2$ and omit the second summand in $I$. All constants are independent of the dimensions, ranks and positive eigenvalue floors. The right side of (102.1) can be compared directly with $\sqrt{6\Delta}$.

*Proof.* The column norms satisfy $\|K_j\|_2=1$ by the reference marginal and $\|C\|_2\le\|XJ\|_2/\sqrt{p_0}=1$ by the source marginal. The cell identity
$$
d_{0j}^\dagger J=\sqrt{p_0}\,u_j(E_jC-K_j),\qquad (u_0,u_1)=(\cos\theta,\delta)
$$
gives the claimed substitutes when both overlaps are positive. If either overlap vanishes, $z=0$ and the zero-overlap cell vanishes as well.

Take $V_j(s)=q_j^{-is}B^{is}K_j$, using phase one on the kernel of $B$. Put $A_{\rm coh}=\|K_1-\int w(s)V_1(s)C^{-2is}\,ds\|_2$, with phase one on the kernel of $C$. In left and right eigenbases of $\sqrt{B/q_1}$ and $C$, the entry of the difference is the corresponding entry of $E_1$ times $x[1-k(2\log(x/y))]$ for positive eigenvalues $x,y$. This scalar lies in $[0,\min(x,|x-y|)]$ since $k(2\log r)\ge\min(r,r^{-1})$ for $r>0$. At $x=0$ the entry vanishes. At $x>0$, $y=0$ the coefficient is $x[1-k(2\log x)]\in[0,x]$. Squaring and summing gives $A_{\rm coh}\le\min(1,r_1)$. For the other column the derivative bound for $x^{1+2is}$, extended to zero by continuity, gives
$$
\|V_0(s)-E_0C^{1+2is}\|_2\le\sqrt{1+4s^2}\,r_0 .
$$

Insert $E_0 C K_1^\dagger$ at $s=0$ and $E_0C^{1+2is}V_1(s)^\dagger$ in the integrand of the comparison of cross terms. The term with the common left factor $E_0 C$ costs $A_{\rm coh}$ by Schatten Hölder. Since $\|V_1(s)\|_2=1$ and $\int w(s)|s|\,ds=\log(2)/\pi$, the two insertion errors cost at most $2Mr_0$. Thus
$$
\left\|K_0K_1^\dagger-\int_{\mathbb R}w(s)V_0(s)V_1(s)^\dagger\,ds\right\|_1
 \le \min(1,r_1)+2Mr_0 .
$$

For the rotated maps $R_s$ of (97.5), the off-diagonal retained input contributes $z(V_0(s)V_1(s)^\dagger+V_1(s)V_0(s)^\dagger)$. The actual diagonal input is $P^{\rm d}+(1-2p)\delta^2(F_1-F_0)$ with $P^{\rm d}=p_0F_0+pF_1$. The diagonal comparison from §97 gives the $16M(\sqrt p+\sqrt{h_0q})D_0$ term at $P^{\rm d}$ and its stated $D_0$ bound. Contraction of $R_0$ and of the average gives the additional $4(1-2p)\delta^2$. Yang's measured-relative-entropy bound on the averaged return followed by the sign measurement and classical Pinsker gives $\|A-\int w(s)R_s(P)\,ds\|_1\le\sqrt{2\Delta}$. The triangle inequality gives (102.1). The signed energy deletion identity (93.3), followed by expansion of $\mathcal L_U$, gives (102.2).

For supported inputs, restrict the original input to $\operatorname{supp}\sigma$. Every positive input there is bounded by a multiple of $\sigma$, so its output has support in $\operatorname{supp} Q$. The isometry preserves the two entropy terms and intertwines the return, preserving its error. On the dilation, the column comparisons already apply to singular roots. For the energy and recovery inequalities mix $A,B$ with the same scalar density. Joint convexity and lower semicontinuity give convergence of each relative entropy. A vanishing cell has vanishing mass and the two phased amplitude families have Hilbert–Schmidt norm one. The averaged rotated returns converge by continuity of the positive-real-part powers at zero, invertibility of $Q$ on its support, and trace-norm domination by the density norms. Repeated spectra admit any resolving lines, which can be kept fixed under this approximation. $\square$

## 103. The critical-angle limit

**Corollary 103.1 (Dimension-uniform angular threshold for six).** In the setting of Theorem 102.1 let $\Delta>0$, $p,q,\Delta\to0$, and $c=\limsup\delta/\sqrt{\Delta}<\infty$. With $\ell=\limsup\mathcal L/\Delta$ and $m=\limsup\min(\delta,\|d_{01}\|_2)/\sqrt{\Delta}$,
$$
\limsup e^2/\Delta\le(\sqrt 2+2m)^2\le(\sqrt 2+2\min(c,\sqrt\ell))^2 .
\tag{103.1}
$$

In particular $m\le(\sqrt 6-\sqrt 2)/2$ suffices for a limsup at most six. The same threshold on $c$ alone suffices, twice the threshold from (98.1). This holds with varying finite ranks and joint eigenvalue floors and arbitrary relative rates for $p,q,\Delta$.

*Proof.* The $00,11$ Gram has eigenvalues $1\pm g$, where $g=k(b-a)$. Complete the squares in the sum and difference of these two cells. The residual coefficient of the $01$ cell is $1-\eta^2$, where
$$
(1-\eta^2)\|d_{01}\|_2^2\le\mathcal L_U,\qquad
\eta^2=\frac{(k(b)+k(a))^2}{2(1+g)}
       +\frac{(k(b)-k(a))^2}{2(1-g)} .
\tag{103.2}
$$

The second summand is zero when $a=b$, and at $p=0$ the two-cell completion gives $\eta^2=k(b)^2$. The Gram is positive semidefinite, giving $\eta^2\le1$. For $|b-a|\ge1$, the denominator $1-g$ stays bounded below. For $0<|b-a|<1$, $1-g$ is bounded below by a positive multiple of $|b-a|^2$, whereas the numerator of the second summand is bounded by $|b-a|^2\sup_{x\ge\min(a,b)}|k'(x)|^2$. Thus $\eta\to0$ for arbitrary relative rates. The logistic triangle inequality gives $|\sqrt{\mathcal L_U}-\sqrt{\mathcal L}|\le2\sqrt p\,\delta=o(\sqrt\Delta)$, so $\limsup\|d_{01}\|_2/\sqrt\Delta\le\sqrt\ell$.

The same triangle inequality with $00$ isolated gives $\|d_{00}\|_2\le\sqrt{\mathcal L}+2\delta+2\sqrt p$. Here both off-diagonal cells together cost at most $2\delta$ by their total mass and the unmixed orthogonalities. It follows that $r_0=o(1)$ as its overlap tends to one. In (102.1), the $D_0$ term is $o(\sqrt\Delta)$ by $D_0=O(\sqrt\Delta)$ and the prefactor tending to zero. The diagonal correction is $O(\Delta)$. Finally $(1-2p)\cos\theta/\sqrt{p_0}\le1$, so the rare-column term is bounded by $2\min(\delta,\|d_{01}\|_2)$. Dividing by $\sqrt\Delta$ gives (103.1). $\square$

## 104. A physical comparison of the displayed critical-angle tests

**Proposition 104.1 (Separation from the displayed tests).** In the faithful two-qubit partial-trace family (95.1) take $x=12/13$, $y=5/13$, $h=6/5$, $\kappa=1/8$, and $\tau=\operatorname{diag}(3/5,2/5)$. The retained parameters are $p=t^2/8$, $q=t^8$, and $\delta=t$. For all sufficiently small $t>0$, (102.1)–(102.2) certify $e^2\le6\Delta$, with a squared normalized ceiling tending to a value below $5.85$. The displayed ceilings in (93.4), for each allowed subset containing $00$, and in (94.1), (97.3) with either estimate of $D_0$, and (98.1) exceed six in the limit. The direct endpoint inequality in the proof of Theorem 93.1 gives a limiting ceiling below five. Proposition 95.1 also certifies the family through its ordinary score limit. Tensoring with an erased maximally mixed spectator preserves these comparisons and permits diverging joint and Choi ranks.

*Proof.* The joint reference has rare Schur complement $q x^2\tau$. The source is $P\otimes(\tau-hytW)+t^4 Y_{\rm r}\otimes Z$ in the notation of (95.1). Its least eigenvalue is bounded below by $p\,\lambda_{\min}(\tau-hytW)-t^4$. Both faithful data have the stated physical marginals, noncommuting retained states and no nontrivial environment-only reducing projections. As detailed in the proof companion, the reference block root formula gives $K_0=(\sqrt\tau,0)^{\mathsf T}+O(\sqrt q)$ and $K_1=(yW\sqrt\tau,x\sqrt\tau)^{\mathsf T}+O(\sqrt q)$. The block log expansion and the source environment entropy give
$$
D_*=\lim\Delta/t^2=\frac{180}{169}\log(3/2)+\frac94\log(13/12).
$$

Using the source root and the actual rotation coefficients, the limits of $\|d_{ij}\|_2^2/t^2$ in order $00,01,11,10$ are $B_*=(72/169)/(1+(2/5)\sqrt6)$, $2/13$, $1/52$, and $0$. All four frequencies separate. Thus $\mathcal L/t^2\to L_*=B_*+9/52$ and the new ceiling tends to $(\sqrt 2+2\sqrt{(2/13)/D_*})^2<5.85$. In (94.1) the population ratio tends to $(9/8)/D_*$ and the cap admits the unconstrained maximum, giving $12L_*/D_*>7.61$. In (93.4) for $U=\{00,01,11\}$ the actual centered norm squared tends to $9/52$ in $t^2$ units and $\beta_U\to2$. This alone yields $4(\sqrt{L_*-9/104}+\sqrt{9/52})^2/D_*>6.09$. More generally write $C_U$ for the sum of the limiting squares of the selected cells other than $00$. Then the bracket at the actual centered norm, in $t$ units, tends to $\sqrt{B_*+C_U-C_U/(|U|-1)}+\sqrt{C_U}$ plus the omitted norms. For $|U|=1$ use $\sqrt{B_*}$ plus the omitted norms. Each of the eight values gives a squared ceiling above six, as checked by the rational enclosures in audit §4. The author replay verifies the key three-cell comparison and both the new and the population bounds. The angular contribution $4(1-2p)\delta/\sqrt\Delta\to 4/\sqrt{D_*}$ of (97.3) gives a ceiling above six with $\sqrt2$ alone, as does (98.1).

At the endpoint $H(0)=\sum d_{ij}$ the only nonzero limiting real cross term in $t^2$ units is $\operatorname{Re}\langle d_{00},d_{01}\rangle/t^2\to h y^2$. In the adjoint-cell formula the leading bright blocks are $-hyW/(\sqrt{3/5}+\sqrt{2/5})$ and $-yW\sqrt{\tau}$ with the same right source inclusion. Pairing them gives $h y^2$, while the $11$ cell has the orthogonal right source inclusion and $10$ is negligible. The old bound $e\le2\|H(0)\|_2$ therefore gives $4(L_*+2hy^2)/D_*<5$. Proposition 95.1 gives the actual limit $4[(h+1)^2y^2+(1-x)^2]/D_*<6$ on the same family.

For an erased spectator of dimension $d$, the common factor $I_d/d$ preserves $\Delta$ and tensors with the ordinary return. It preserves $e$ and tensors the signed-cell amplitudes with the unit Hilbert–Schmidt root $I_d/\sqrt d$. The joint ranks become $4d$, the Choi rank $2d$, and the least joint eigenvalues are divided by $d$. $\square$

## 105. Provenance and open questions for the critical-angle bound

The signed energy and endpoint identities are from Theory #197. The diagonal comparison and the faithful resolvent kernel are from Theory #215 and the earlier mixed dyadic deficit decomposition cited in §101. The universal recovery step uses Yang v2 (II.1) and (II.11). The constrained root-column comparison and its coherent multiplier give the angular gain in §103. The witness uses a specialization of Theory #197 Proposition 95.1, with the scope correction from the independent audit. [Theory #197](https://github.com/the-omega-institute/trureturing-source-theories/pull/197) · [Theory #215](https://github.com/the-omega-institute/trureturing-source-theories/pull/215) · [Yang v2](https://arxiv.org/html/2609.33815v2#S2.Thmtheorem2)

The proof companion contains the support and witness calculations, the explicit finite diagonal correction added after the audited snapshot, and the author's subsequent analysis at zero angle. The audit records its source hashes and checks the endpoint comparison. [Proof](../petz-critical-angle-order-20261202/proof.txt) · [Independent audit](../petz-critical-angle-order-20261202/audit.txt) · [Author exact rational replay](../petz-critical-angle-order-20261202/verify_exact.py)

The sharp coefficient at general fixed positive angle $c$, the existence of a strict above-six sequence at vanishing loss, and unrestricted $C(2)=6$ remain open. Here $C(2)$ is the supremum of $e^2/\Delta$ over all finite supported data with $\operatorname{rank}Q=2$ and $\Delta>0$.

## 追加锚（本行以下为增补区）

## 106. True Umegaki loss at joint squared-angle scaling

Use natural logarithms, the full trace norm and the supported finite CPTP data of §102. Thus $P=\Phi(\rho)$, $Q=\Phi(\sigma)$, $\operatorname{rank}Q=2$, and the score is $e^2/\Delta$ with
$$
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q),\qquad
e=\|\rho-R_{\sigma,\Phi}(P)\|_1 .
$$
In the formulas below use a supported Stinespring dilation into $\mathbb C^2\otimes E$ with source $A$ and reference $B$, so $\operatorname{Tr}_E A=P$ and $\operatorname{Tr}_E B=Q$. Write $t=\sin\theta\downarrow0$ and choose the $Q$ eigenbasis and phase so that the dominant $P$ eigenvector is $(\sqrt{1-t^2},t)$. Assume the environment $E$ has fixed finite dimension and
$$
\begin{gathered}
p=\kappa_t t^2,\quad q=\lambda_t t^2,\qquad
\kappa_t\to\kappa>0,\quad\lambda_t\to\lambda>0,\\
 B=\begin{pmatrix}(1-q)T_t&\sqrt{q(1-q)}C_t\\
             \sqrt{q(1-q)}C_t^\dagger&qD_t\end{pmatrix},
 \quad \operatorname{Tr}T_t=\operatorname{Tr}D_t=1,\quad\operatorname{Tr}C_t=0,\\
 T_t\to T>0,\qquad C_t\to C,\qquad D_t\to D,\qquad
 S_t=D_t-C_t^\dagger T_t^{-1}C_t\to S=D-C^\dagger T^{-1}C>0 .
\tag{106.1}
\end{gathered}
$$

In normalized units $T_t$ and the rare reference Schur complement $S_t$ have fixed positive lower floors for all sufficiently small $t$. The chosen frames and profile coefficients may vary, with no rate assumption. The source may be singular.

Set $V=T^{-1/2}C$, $f=\operatorname{Tr}V^\dagger V$, $s=\operatorname{Tr}S=1-f$, $g=\|\sqrt T-\sqrt S\|_2^2$, $a=\operatorname{Tr}T(\log T-\log S)$, and $m=\kappa-\lambda f$. For traceless Hermitian $H$ define $B_H=\tfrac12\operatorname{Tr}H\,D\log_T[H]$, where $D\log_T$ is the Fréchet derivative. Define
$$
 F(H)=\begin{pmatrix}
 H-V\sqrt T-\sqrt T V^\dagger&T-\sqrt T\sqrt S\\
 T-\sqrt S\sqrt T&0
 \end{pmatrix}.
$$

**Theorem 106.1 (Loss and ordinary return in the physical fibre).** Under (106.1), suppose $\Delta>0$ and $\Delta=O(t^2)$. Then $m\ge0$. Along every subsequence there is a further subsequence with some traceless Hermitian $H$, $U\ge0$ of trace $m$, and $\nu\ge0$, such that
$$
\begin{aligned}
\frac{\Delta}{t^2}&\longrightarrow B_H+a+r(U)+\nu,\qquad
\frac{e}{t}\longrightarrow\|F(H)\|_1,\\
r(U)&=\operatorname{Tr}U(\log U-\log S)-\kappa\log\kappa+(\kappa-m)\log\lambda\\
    &=r_{\min}+mD(U/m\Vert S/s),\\
r_{\min}&=m\log\!\frac{m}{\kappa s}+\lambda f\log\!\frac{\lambda}{\kappa}\ \ge0 .
\end{aligned}
\tag{106.2}
$$
Use $0\log 0=0$, with the conditional term zero at $m=0$. The squared leading error satisfies
$$
\|F(H)\|_1^2\le(\sqrt{2B_H}+2\sqrt f)^2+4g .
\tag{106.3}
$$

*Proof.* Restrict the input to $\operatorname{supp}\sigma$. Each positive input on this support is bounded by a multiple of $\sigma$, so the channel lands on $\operatorname{supp}Q$. The Stinespring isometry preserves both entropy terms, and the adjoint formula identifies the lifted ordinary return with
$$
R_{\mathrm{joint}}=\sqrt B\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\,\sqrt B .
$$
Thus $\Delta=D(A\Vert B)-D(P\Vert Q)$ and $e=\|A-R_{\mathrm{joint}}\|_1$. The floors in (106.1) give faithful $B$ for small $t$. Its support is the range of the supported isometry, so the isometry is onto and every positive source above $P$ in this dilation is physical.

Write $\alpha=p+(1-2p)t^2$ and $A=\begin{pmatrix}N&tK\\ tK^\dagger&t^2M\end{pmatrix}$. The exact marginal imposes $\operatorname{Tr}N=1-\alpha$, $\operatorname{Tr}K=(1-2p)\sqrt{1-t^2}$, and $\operatorname{Tr}M=\alpha/t^2$. Positivity bounds $M$ and $K$. In the finite-$t$ calculation write $T,C,S,\kappa,\lambda$ for the current coefficients. For a Hermitian block matrix with entries $F+t^2E_0+O(t^4),\,tG+O(t^3),\,t^2J_0+O(t^4)$ and uniformly positive $F$, the high spectral space is the graph of $tL_F+O(t^3)$ with $L_F=G^\dagger F^{-1}$. A separated resolvent contour gives the analytic projection at frozen coefficients, its graph is odd under $t\mapsto-t$, and graph invariance gives the linear term. The polar unitary has diagonal blocks $I-\tfrac12t^2 L_F^\dagger L_F$ and $I-\tfrac12t^2 L_F L_F^\dagger$ up to $O(t^4)$, and off-diagonal blocks $-tL_F^\dagger,tL_F$ up to $O(t^3)$. Multiplication gives the high block $F+t^2(E_0+\{L_F^\dagger L_F,F\}/2)+O(t^4)$ and low block $t^2(J_0-G^\dagger F^{-1}G)+O(t^4)$. The common contour and floors give uniform remainders.

For $B$, set $L=\sqrt\lambda C^\dagger T^{-1}$ and $E_B=-\lambda T+\{L^\dagger L,T\}/2$. The spectral blocks are $T+t^2E_B+O(t^4)$ and $t^2\lambda S+O(t^4)$. With $\ell=\log(1/t^2)$,
$$
\log B-(\log Q)\otimes I_E
=\operatorname{diag}(\log T,\log S)+O(t\ell).
$$
By continuity of the entropy in fixed dimension $A$ and $N\oplus0$ have entropies differing by $o(1)$. Consequently $\Delta=D(N/(1-\alpha)\Vert T)+o(1)$, so Pinsker gives $N=T+o(1)$. In particular the high block of $A$ has a positive floor as well.

Put $W=M-K^\dagger N^{-1}K$, $V_0=M-LK-K^\dagger L^\dagger+LNL^\dagger$, and $E_A'=KL+L^\dagger K^\dagger-\{L^\dagger L,N\}/2$. In its own spectral coordinates $A$ has low block $t^2W+O(t^4)$, with $W\ge0$ by the Schur complement. In $B$'s spectral coordinates $A$ has blocks $N+t^2E_A'+O(t^4)$ and $t^2V_0+O(t^4)$ on the diagonal. The quadratic form of $A$ on $(-tL^\dagger,I)^{\mathsf T}$ gives $V_0\ge0$.

The exact marginal entropy is
$$
D(P\Vert Q)=(1-p)\log(1-p)+p\log p-(1-\alpha)\log(1-q)-\alpha\log q .
$$
Its coefficient of $\ell$ after division by $t^2$ is $1-2p$. The low joint entropy is $t^2[\operatorname{Tr}W\log W-\ell\operatorname{Tr}W]+O(t^4(1+\ell))$, by Weyl's bound and the $O(h(1+|\log h|))$ modulus for $x\log x$ on bounded nonnegative arguments. This includes a singular $W$. The high joint entropy correction in $t^2$ units is $\operatorname{Tr}K^\dagger(\log N+I)N^{-1}K$, by the graph formula and cyclicity. The cross entropy in $B$'s coordinates has corrections $\operatorname{Tr}N D\log_T[E_B]$, $\operatorname{Tr}E_A'\log T$ and $\operatorname{Tr}V_0\log(\lambda S)-\ell\operatorname{Tr}V_0$. In particular $\operatorname{Tr}(V_0-W)=\|N^{-1/2}(K-NL^\dagger)\|_2^2$. Subtracting the marginal term yields
$$
\begin{aligned}
\frac{\Delta}{t^2}
&=\frac{1-\alpha}{t^2}D\big(N/(1-\alpha)\Vert T\big)
 +\ell\big(\|N^{-1/2}(K-NL^\dagger)\|_2^2-(1-2p)\big)
 +F_t+O(t^2(1+\ell)),\\
F_t
&=\frac{(1-\alpha)\log(1-\alpha)}{t^2}
 +\operatorname{Tr}K^\dagger(\log N+I)N^{-1}K
 -\operatorname{Tr}N D\log_T[E_B]-\operatorname{Tr}E_A'\log T\\
&\quad +\operatorname{Tr}W\log W-\operatorname{Tr}V_0\log(\lambda S)
 +\kappa-\kappa\log\kappa-\lambda+(\kappa+1)\log\lambda .
\end{aligned}
\tag{106.4}
$$

Set $J_t=K-NL^\dagger-N$ and $d_N=\|N-T\|_1$. In the logarithmic bracket the difference from $\|N^{-1/2}J_t\|_2^2$ is $2\operatorname{Re}\operatorname{Tr}(K-NL^\dagger)-\operatorname{Tr}N-(1-2p)=O(t^2+d_N)$, by the exact traces and $\operatorname{Tr}TL^\dagger=0$. The first term is bounded below by $c_0d_N^2/t^2-O(t^2)$ for a constant $c_0>0$ by Pinsker. Completing the square absorbs $O(\ell d_N)$ into half that quadratic at cost $O(t^2\ell^2)$. Since $F_t$ is bounded, $\Delta=O(t^2)$ forces
$$
N=T+O(t),\qquad K=T+\sqrt\lambda C+O(\ell^{-1/2}),\qquad
\nu_t=\ell\|N^{-1/2}J_t\|_2^2=O(1).
\tag{106.5}
$$

Restore subscripts for the moving reference. Put $H_t=(N/(1-\alpha)-T_t)/t$. Then $V_0=W+T_t+O(\ell^{-1/2})$ and $\operatorname{Tr}W=\kappa_t-\lambda_t f_t+O(\ell^{-1/2})$, where $f_t=\operatorname{Tr}C_t^\dagger T_t^{-1}C_t$. The normalized high entropy gives the BKM quadratic $B_{H_t}^{(T_t)}=\tfrac12\operatorname{Tr}H_t D\log_{T_t}[H_t]$ up to $O(t)$. In the smooth high terms of $F_t$, substitute $N=T_t$ and $K=T_t+\sqrt{\lambda_t}C_t$. The log terms combine into $\operatorname{Tr}T_t\log T_t$ because $K-T_tL^\dagger=T_t$. The other terms there give $1+\lambda_t$ using $\operatorname{Tr}T_t D\log_{T_t}[E_B]=\operatorname{Tr}E_B$ and $\operatorname{Tr}K^\dagger T_t^{-1}K=1+\lambda_t f_t$. Thus
$$
\frac{\Delta}{t^2}= B_{H_t}^{(T_t)}+a_t+\operatorname{Tr}W(\log W-\log S_t)
 -\kappa_t\log\kappa_t+(\kappa_t-\operatorname{Tr}W)\log\lambda_t
 +\nu_t+O(\ell^{-1/2}+t\ell),
\tag{106.6}
$$
where $a_t=\operatorname{Tr}T_t(\log T_t-\log S_t)$. Passing to a common subsequential limit of $H_t,W,\nu_t$ gives the stated budget. The conditional decomposition follows by normalizing $U$ and $S$. The log-sum inequality for the two weights $(m,\lambda f)$ relative to $(\kappa s,\kappa f)$, each of total $\kappa$, gives $r_{\min}\ge0$.

For the ordinary return let $E_j$ insert the environment in $Q$-coordinate $j$, and again use current coefficients. The spectral blocks of $B$ give the normalized columns
$$
\frac{\sqrt B E_0}{\sqrt{1-q}}=
 \begin{pmatrix}\sqrt T\\t\sqrt\lambda C^\dagger T^{-1/2}\end{pmatrix}+O(t^2),
\qquad
\frac{\sqrt B E_1}{\sqrt q}=
 \begin{pmatrix}T^{-1/2}C\\\sqrt S\end{pmatrix}+O(t).
$$
Weighting their products by the entries of $P$ gives the recovered bright block $T+t(V\sqrt T+\sqrt T V^\dagger)+O(t^2)$, upper cross block $t(\sqrt\lambda C+\sqrt T\sqrt S)+O(t^2)$, and an $O(t^2)$ rare block. The two factors in each bright product occur in the displayed order, including when $T$ and $C$ do not commute. Subtracting the return from $A$ and using (106.5) proves the error limit in (106.2).

For the joint bound let $Z$ be a Hermitian contraction with bright and upper cross blocks $Z_0,Z_1$. Put $\mu=\operatorname{Tr}TZ_0$ and $v=\operatorname{Tr}T(Z_0-\mu I)^2$. Since $Z^2\le I$, $\operatorname{Tr}T Z_1 Z_1^\dagger\le1-v$. In an eigenbasis of $T$ the inverse log derivative has the logarithmic-mean multiplier, bounded by the arithmetic mean. Weighted Cauchy–Schwarz after centering gives $|\operatorname{Tr}HZ_0|\le\sqrt{2B_Hv}$. The bright coupling is traceless since $\operatorname{Tr}\sqrt T V=\operatorname{Tr}C=0$. Its pairing with $Z_0-\mu I$ costs at most $2\sqrt{fv}$ by Hilbert–Schmidt Cauchy–Schwarz. The cross pairing costs at most $2\sqrt{g(1-v)}$ by factoring $T-\sqrt T\sqrt S=\sqrt T(\sqrt T-\sqrt S)$. Maximizing the sum over $v\in[0,1]$ and using trace-norm duality proves (106.3). $\square$

## 107. Exact variational envelope and attainment

**Theorem 107.1 (Sharp fixed-profile envelope).** Fix a limiting reference profile in (106.1) with $m\ge0$ and $2\le\dim E<\infty$. At a target true scaled loss $d=\lim\Delta/t^2=c^{-2}>0$ with $c=\lim t/\sqrt\Delta\in(0,\infty)$, feasibility requires $d\ge a+r_{\min}$. Put $w=d-a-r_{\min}$, $F_0=F(0)$, and for the bright compression $Z_0$ of a Hermitian contraction $Z$ on $\mathbb C^2\otimes E$ use
$$
\mathcal K_T(Z_0)=\int_0^1 T^u(Z_0-\operatorname{Tr}(TZ_0)I)T^{1-u}\,du,
\qquad v_T(Z_0)=\operatorname{Tr}Z_0\mathcal K_T(Z_0).
$$
For every $w\ge0$ the exact supremum of $\limsup e/t$ over physical sources and reference paths with this limit and scaled loss is attained and equals
$$
\mathcal E(w)=\max_{Z=Z^\dagger,\,\|Z\|\le1}
 \left[\operatorname{Tr}ZF_0+\sqrt{2w\,v_T(Z_0)}\right].
\tag{107.1}
$$
The exact squared-score envelope is $\mathcal E(w)^2/d$. For a prescribed moving path with $m>0$ the same formula holds. On a prescribed moving path with $m=0$, set $m_t=\kappa_t-\lambda_t f_t$ and suppose $\sqrt\ell\,(-m_t)_+\to d_{\rm mov}<\infty$. On that path the target loss is feasible exactly when the reduced budget $w=d-a-r_{\min}-d_{\rm mov}^2/(4\kappa)$ is nonnegative. In that case (107.1) uses this reduced budget. These conditions apply along the prescribed path or the subsequence on which the scaled negative part converges to $d_{\rm mov}$. If the scaled negative part diverges along a subsequence, bounded scaled loss is impossible there. In environment dimension one the joint marginal equals the joint state up to the trivial environment and $\Delta=0$.

*Proof.* Equation (106.2) bounds $B_H$ by $d-a-r_{\min}$. The inverse log derivative applied to $Z_0-\operatorname{Tr}(TZ_0)I$ is $\mathcal K_T(Z_0)$ by the spectral formula for the logarithmic mean, including repeated eigenvalues. Its trace is zero and $v_T(Z_0)\ge0$. Thus the largest pairing of $Z_0$ with traceless $H$ subject to $B_H\le w$ is $\sqrt{2w\,v_T(Z_0)}$. Trace-norm duality and compactness give (107.1) as an upper bound. For a maximizing $Z$ of positive variance take $H=\sqrt{2w/v_T(Z_0)}\,\mathcal K_T(Z_0)$. If the variance vanishes then $Z_0$ is scalar and every $H$ with $B_H=w$ has zero pairing with it. At $w=0$ use $H=0$.

To realize these choices, first use $m>0$. With current coefficients put
$$
\begin{aligned}
N&=(1-\alpha)(T_t+tH),\\
K&=(1-2p)\sqrt{1-t^2}\,T_t+\sqrt{\lambda_t}C_t+Z'/\sqrt\ell,\qquad
b_t=\alpha/t^2-\operatorname{Tr}K^\dagger N^{-1}K,\\
M&=K^\dagger N^{-1}K+(b_t/m)U .
\end{aligned}
\tag{107.2}
$$
Here $U\ge0$ has trace $m$ and $Z'$ is traceless with $\|T^{-1/2}Z'\|_2^2=\nu$. Such a perturbation exists for any $\nu\ge0$ in dimension at least two. The traces are the prescribed ones, $b_t\to m>0$, and the source Schur complement is $t^2 b_t U/m$. Direct substitution gives $J_t=Z'/\sqrt\ell+O(t)$ and hence $\nu_t\to\nu$. These estimates let us simplify (106.4) to (106.6) directly on the constructed pair. With $U>0$ the source is faithful with least eigenvalue bounded below at order $t^2$ by the Schur congruence. Singular $U$ is allowed directly. For equality take $Z'=0$ and $U=mS/s$, or take $Z'=0$ and $W=b_t S_t/\operatorname{Tr}S_t$ at the current coefficients. This realizes the required loss and the error in (107.1).

At $m=0$ one has $\kappa=\lambda f>0$ and $U=0$. Expanding the trace with $K=N+NL^\dagger+J_t$ and using $\operatorname{Tr}J_t=O(t)$ gives
$$
\operatorname{Tr}W=m_t-2\operatorname{Re}\operatorname{Tr}LJ_t-\|N^{-1/2}J_t\|_2^2+O(t).
$$
Here $\|L N^{1/2}\|_2\to\sqrt\kappa$. Since $\operatorname{Tr}W\ge0$, Cauchy–Schwarz gives $(-m_t)_+\le2\|L N^{1/2}\|_2\|N^{-1/2}J_t\|_2+O(t)$, where the remainder is bounded above by a constant times $t$. Multiplying by $\sqrt\ell$ shows that $\nu\ge d_{\rm mov}^2/(4\kappa)$ along each convergent budget subsequence. For the converse keep $N$ as in (107.2), replace the reference coupling term in $K$ by $(1-\varepsilon_t)\sqrt{\lambda_t}C_t$, set $Z'=0$, and use $W=b_t S_t/\operatorname{Tr}S_t$. The exact marginal traces still hold and
$$
b_t=\kappa_t-(1-\varepsilon_t)^2\lambda_t f_t+O(t).
$$
Take
$$
\varepsilon_t=\max\left\{\sqrt{\nu/(\lambda_t f_t\ell)},\
 1-\sqrt{\min(1,\kappa_t/(\lambda_t f_t))}+L_0t\right\}.
$$
Write $\eta_t=1-\sqrt{\min(1,\kappa_t/(\lambda_t f_t))}$. Then $\kappa_t-(1-\eta_t)^2\lambda_t f_t=(m_t)_+$. The derivative of $\kappa_t-(1-\varepsilon)^2\lambda_t f_t$ with respect to $\varepsilon$ tends to $2\kappa>0$ near $\eta_t$. Thus the increment $L_0t$, with $L_0$ fixed sufficiently large, ensures $b_t$ is at least a positive constant times $t$ after the $O(t)$ error. Rationalizing the square root gives $\eta_t=(-m_t)_+/[\lambda_t f_t(1+\sqrt{\kappa_t/(\lambda_t f_t)})]$, including when $m_t$ changes sign. The product of the second expression in the maximum with $\sqrt\ell$ tends to $d_{\rm mov}/(2\kappa)$. Since $J_t=-\varepsilon_t\sqrt{\lambda_t}C_t+O(t)$ and $\lambda_t f_t\to\kappa$, one has $\nu_t\to\nu$ for every $\nu\ge d_{\rm mov}^2/(4\kappa)$, including equality. As in the interior construction, the estimates of the current blocks give (106.6) directly. On the prescribed path choose $\nu=d_{\rm mov}^2/(4\kappa)$ and use $H=0$ at $w=0$ or a maximizing $H$ with $B_H=w$ at $w>0$. This realizes (107.1) with the reduced budget. On the constant profile $d_{\rm mov}=0$, so taking $\nu=0$ gives the original budget. On the constant boundary profile the latter choice gives a source least eigenvalue of order $t^3$. All these attainments use actual partial trace with the exact marginals and the reference floor of (106.1). Positive $d$ yields $\Delta>0$ eventually. $\square$

**Corollary 107.2 (A strict gap for each fixed limiting profile with $a>0$).** In (106.1), with $\Delta>0$ and $\Delta\to0$, the limsup of $e^2/\Delta$ is strictly below six if $a>0$. If $d=\lim\Delta/t^2>0$ is finite, a pointwise ceiling is
$$
\limsup\frac{e^2}{\Delta}\le
 \frac{(\sqrt{2(d-a-r_{\min})}+2\sqrt f)^2+4g}{d}.
\tag{107.3}
$$
At $a=0$ the bound is two when $\Delta>0$, $\Delta\to0$ and $\liminf\Delta/t^2>0$, including diverging scaled loss.

*Proof.* Jensen's inequality in the $T,S$ eigenbases with weights $T_i|\langle i,j\rangle|^2$ gives $a\ge-2\log\operatorname{Tr}\sqrt T\sqrt S\ge f+g$. At $a>0$ one has $g>0$, since $g=0$ forces $S=T$. Equations (106.2)–(106.3) give (107.3), as well as the ceiling $6-[6(a-f-g)+2g+6r_{\min}]/d$ for positive finite $d$. Take subsequences on which $\Delta/t^2$ converges in $[0,\infty]$. In the finite case Theorem 106.1 forces $m\ge0$. For $a>0$ define $b=a+r_{\min}>0$ in this case. The scaled loss limit is at least $B_H+b$, and dividing the joint bound by $B_H+b$ gives the Rayleigh quotient at $(\sqrt{B_H},\sqrt b)$ for
$$
\begin{pmatrix}2&2\sqrt{2f/b}\\2\sqrt{2f/b}&4(f+g)/b\end{pmatrix}.
$$
The largest eigenvalue of this matrix is at least two. Subtracting the matrix from $6I$ gives leading minor $4$ and determinant $8[3(b-f-g)+g]/b>0$, so the same profile-dependent ceiling is strictly below six on every finite scaled-loss subsequence. Along $\Delta/t^2\to\infty$ the nearly aligned limit in §103 gives a ceiling of two, since $\Delta\to0$ and $t/\sqrt\Delta\to0$. If $m<0$, all scaled loss escapes to infinity by Theorem 106.1 and the same coefficient-two bound applies. At $a=0$ one has $f=g=0$, and the finite positive $d$ claim follows from $\|F(H)\|_1^2\le2B_H\le2d$. The case $a=0,\ d=0$ remains undecided by these leading expansions. $\square$

## 108. Signed amplitudes at the same scaling

**Proposition 108.1 (The surviving signed interference).** On the subsequences of Theorem 106.1 take the physical $d_{ij}$ and $\mathcal L$ of §102. With $J=\mathrm D(\sqrt{\cdot})_T[H]$ the Fréchet derivative of the square root at $T$, and $G=\sqrt T-\sqrt S$, the limits of $d_{ij}^\dagger/t$ are
$$
\begin{aligned}
 D_{00}&=\begin{pmatrix}J&\sqrt\lambda V\\-\sqrt\lambda V^\dagger&0\end{pmatrix},&
 D_{01}&=\begin{pmatrix}-V&0\\G&0\end{pmatrix},\\
 D_{11}&=\begin{pmatrix}0&-\sqrt\kappa V\\
    \sqrt\lambda V^\dagger&\sqrt U-\sqrt\kappa\sqrt S\end{pmatrix},&
 D_{10}&=0 .
\end{aligned}
\tag{108.1}
$$
In particular
$$
\begin{aligned}
L_*=\lim\frac{\mathcal L}{t^2}
 &=\|J\|_2^2+(3\lambda+\kappa)f+f+g+\|\sqrt U-\sqrt\kappa\sqrt S\|_2^2\\
 &\quad-2k(\log(\kappa/\lambda))(\lambda+\sqrt{\lambda\kappa})f,\qquad
 B_H+a+r(U)+\nu-L_*\ge0.
\end{aligned}
\tag{108.2}
$$

*Proof.* Let $M_0=\sqrt{1-t^2}E_0+tE_1$, $M_1=-tE_0+\sqrt{1-t^2}E_1$, and let $u_{ji}$ be the scalar in $E_j^\dagger M_i=u_{ji}I_E$. For $X=\sqrt A$ and $Y=\sqrt B$,
$$
 d_{ij}^\dagger=u_{ji}\left[E_jM_i^\dagger X-\sqrt{p_i}\,(Y E_j/\sqrt{q_j})M_i^\dagger\right].
$$
The source graph expansion gives the bright, upper cross and rare blocks of $X$ as $\sqrt N+O(t^2)$, $tN^{-1/2}K+O(t^2)$ and $t\sqrt W+O(t^2)$, respectively. The last estimate uses the $1/2$-Hölder bound for the square root on the scaled positive low block $W+O(t^2)$. Insert (106.5) and the normalized columns of $Y$ into the exact identity. This gives (108.1), with $\|d_{10}\|_2\le2\sqrt p\,t$ also following from the cell mass. The surviving mixed pairing is $\operatorname{Re}\langle D_{00},D_{11}\rangle=-(\lambda+\sqrt{\lambda\kappa})f$, with frequency difference tending in absolute value to $|\log(\kappa/\lambda)|$ and $k(0)=1$. The $01$ pairings have multipliers $O(t\ell)$. The signed inequality $\mathcal L\le\Delta$ of §§93 and 102 on the same pair gives the slack in (108.2). $\square$

## 109. A faithful scalar Schur profile attaining the ceiling

**Proposition 109.1 (Saturation and exact comparison on a faithful family).** On $E=\mathbb C^2$ let $X_0=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ and take
$$
 T=D=I/2,\quad C=-yX_0/2,\quad S=x^2I/2,\quad
 y=\sqrt{1-x^2},\quad 0<x<1,\quad H=hX_0,\quad h\ge0 .
$$
For fixed $\kappa,\lambda>0$ with $m=\kappa-\lambda y^2>0$, the constant-profile construction (107.2) with $U=mI/2$, $\nu=0$ saturates (107.3) at every feasible positive finite $d$ by taking $h=\sqrt{(d-a-r_{\min})/2}$.

For $x=4/5,\ y=3/5,\ \lambda=1/64,\ \kappa=1/4,\ h=2/5$, the actual faithful pair has $p=t^2/4,\ q=t^2/64,\ m=391/1600$ and noncommuting $P,Q$. It satisfies $A\ge t^2 I/120$, $B\ge t^2 I/800$ for $0<t\le1/16$, and
$$
D_*=\lim\frac{\Delta}{t^2}=
 \frac8{25}+2\log(5/4)+\frac{391}{1600}\log(391/256)-\frac9{1600}\log16,
\qquad
N_*=\lim\frac{e^2}{t^2}=\frac{104}{25}.
\tag{109.1}
$$
The ordinary score tends to $N_*/D_*\in(4.870,4.871)$. The direct endpoint inequality of §93 already certifies $e^2\le6\Delta$ for small $t$ on this pair, with limiting squared ceiling in $(5.148,5.150)$. The centered expression (93.4) on $\{00,01,11\}$ at the actual centered norm has limiting squared ceiling in $(6.380,6.382)$, and the actual-cell ceiling (103.1) lies in $(7.740,7.745)$. The quotient with the logistic denominator on this same pair has limit $N_*/L_*\in(6.559,6.560)$.

*Proof.* Here $f=y^2,\ g=(1-x)^2,\ a=-2\log x,\ B_H=2h^2$, and $U/m=S/s$, so $d=2h^2+a+r_{\min}$. Diagonalizing $X_0$ splits $F(H)$ into two Hermitian matrices with diagonal $(\pm(h+y),0)$ and off-diagonal $(1-x)/2$. Their total trace norm is $2\sqrt{(h+y)^2+(1-x)^2}$, yielding (109.1) and equality in (107.3).

For the stated rational profile, $N\ge9I/20$ and $(1-q)T\ge9I/20$ for $0<t\le1/16$. The source cross coefficient obeys $\|K\|\le43/80$, $\operatorname{Tr}K^\dagger K\le51/100$, by $\sqrt\lambda C=-3X_0/80$ and $\operatorname{Tr}C=0$. Also $\alpha/t^2\ge6/5$. Hence $b_t\ge6/5-17/15=1/15$ and the source Schur complement is $t^2 b_t I/2\ge t^2 I/30$. The reference Schur complement is $qS=t^2 I/200$. Each inverse Schur triangular factor has norm at most two, by $t\le1/16$, the bright floor $9/20$ and cross-coefficient bounds $43/80$ and $3/80$. This gives the stated joint floors.

Write $k_*=k(\log16)$ and $b_*=(\sqrt m-\sqrt\kappa\,x)^2$. From (108.1)–(108.2),
$$
\begin{aligned}
 L_* &= h^2+2\lambda y^2+2(1-x)+(\lambda+\kappa)y^2+b_*
             -2k_*(\lambda+\sqrt{\lambda\kappa})y^2,\\
 C_* &= 2(1-x)+(1-k_*)^2[(\lambda+\kappa)y^2+b_*],\qquad
 \beta=\frac{2}{1+k_*}.
\end{aligned}
$$
Here $D_{01}$ is Hilbert–Schmidt orthogonal to $D_{11}$. The $00,11$ kernel block has off-diagonal $k_*$ and $01$ supplies a separate unit entry. Centering at frequency $00$ gives squared norm $C_*$ and endpoint evaluation constant $\beta$ for the centered part. The (93.4) ceiling is $4(\sqrt{L_*-C_*/\beta}+\sqrt{C_*})^2/D_*$, since the omitted cell is $o(t)$. The (103.1) ceiling is $(\sqrt2+2\sqrt{2(1-x)/D_*})^2$. By summing the actual cells at the endpoint, the direct ceiling is
$$
\frac{4[(h+y)^2+(1-x)^2+(\sqrt\lambda-\sqrt\kappa)^2y^2+b_*]}{D_*}.
$$
It strictly exceeds the attained (107.3) value on the same true Umegaki denominator. The rational replay encloses these expressions, checks $0<L_*<D_*$, and verifies the stated positivity margins. With constant coefficients, $Z'=0$ and faithful $U$, (106.4)–(106.6) give scaled loss error $O(t(1+\ell))$ and the root formulas give the corresponding error for the scaled return and signed energy. Hence the strict comparisons persist for all sufficiently small $t$ on this single path. $\square$

The strict gap of Corollary 107.2 can tend to zero as the limiting profile varies. In the scalar construction take $\kappa=\lambda=1$, $h=y/2$ and $x=\sqrt{1-y^2}$. Then $r_{\min}=0$, and after taking $t\downarrow0$ within each profile the attained ratio $[9y^2+4(1-x)^2]/[y^2/2-\log(1-y^2)]$ tends to six as $y\downarrow0$.

## 110. Predecessor, audit and remaining scope

This append follows the exact Theory #224 predecessor, merge `ed446436ec93f5e0ae932bd843d9a2a42ce918ef`. The dimension-uniform statement (103.1) and its arbitrary relative rates remain applicable. Proposition 104.1 uses $q=t^8$ and reuses Proposition 95.1. In (106.1) the two rare eigenvalues are both of squared-angle order and the $00,11$ frequency difference can have a finite limit. Equations (106.4)–(106.6) charge the forced source-coherence mismatch and rare population to the actual Umegaki loss. The joint trace estimate then gives the attained profile-dependent envelope and the strict improvement over the older direct endpoint ceiling in §109. [Theory #224](https://github.com/the-omega-institute/trureturing-source-theories/pull/224) · [Pinned predecessor](https://github.com/the-omega-institute/trureturing-source-theories/blob/ed446436ec93f5e0ae932bd843d9a2a42ce918ef/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_I.md#102-finite-critical-angle-bound-for-ordinary-petz-recovery)

The direct endpoint combined with the new loss budget also yields a strict gap on this fixed-profile sector when $a>0$. Indeed, summing (108.1) bounds the endpoint numerator in $t^2$ units by
$$
4\left[\|J-V\|_2^2+g+(\sqrt\lambda-\sqrt\kappa)^2 f
       +\|\sqrt U-\sqrt\kappa\sqrt S\|_2^2\right].
$$
The logarithmic divided difference bounds $\|J\|_2^2$ by $B_H/2$, using $(r+1)\log r\ge2(r-1)$ for $r\ge1$ on ratios of square roots of eigenvalues of $T$. The last two terms inside the bracket sum to at most $r(U)$ by the affinity bound applied to $U\oplus(\lambda f)$ and $\kappa S\oplus(\kappa f)$, both of trace $\kappa$. This gives at most $6(B_H+f)+4g+4r(U)$. Dividing by the true budget in (106.2) gives a strict gap for bounded scaled loss, and §103 treats diverging scaled loss. The joint trace bound removes the rare-amplitude terms and attains (107.3) on the scalar profiles of §109.

The physical cells and endpoint inequality come from Theory #197. The nearly aligned limit uses Theory #215 and #224, with Yang v2 supplying the antecedent measured-entropy bound on the logistic average of rotated returns. The ordinary return in §106 is the canonical $s=0$ return. The proof and audit companions document the prior block projection and Schur calculations, the corrected noncommuting bright term and the endpoint comparison. The final author proof includes the Rayleigh-quotient ceiling derived in the audit. The final fidelity audit records the scope qualifications for the attained envelope and verifies the boundary construction and the final replay. The replay adds rational checks of the explicit finite positivity margins in §109. [Theory #197](https://github.com/the-omega-institute/trureturing-source-theories/pull/197) · [Theory #215](https://github.com/the-omega-institute/trureturing-source-theories/pull/215) · [Yang v2](https://arxiv.org/html/2609.33815v2#S2.Thmtheorem2) · [Proof](../petz-critical-budget-sharp-20261202/proof.txt) · [Independent audit](../petz-critical-budget-sharp-20261202/audit.txt) · [Final fidelity audit](../petz-critical-budget-sharp-20261202/final-fidelity.txt) · [Exact rational replay](../petz-critical-budget-sharp-20261202/exact_replay.py)

The strict gap uses the fixed-dimensional sector (106.1), including its fixed positive normalized floors for $T_t$ and $S_t$, with $\Delta>0$, $\Delta\to0$ and $a>0$. The envelope uses the same reference floors and a fixed limiting profile with $\dim E\ge2$ at a feasible finite positive scaled loss. It includes $a=0$ at positive scaled loss and uses the reduced-budget condition of Theorem 107.1 for a prescribed moving $m=0$ path. An erased maximally mixed spectator preserves the marginals, the true loss, the ordinary error and the signed Gram of the constructed examples. For unrestricted data, growing environments, collapsing normalized floors, disparate rates beyond this scaling, $a=0$ with $\Delta=o(t^2)$, and general finite loss remain open for this analysis. Open Problem 8.1 still asks whether $C(2)=6$ over all supported finite rank-two-output data with positive true loss. [Open Problem 8.1](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md#8-outstanding-global-problem-and-sources)

## 追加锚（本行以下为增补区）


## 111. Singular rare Schur limits with a faithful bright block

**Theorem 111.1 (Uniform singular Schur-floor exclusion).** Let $A_t,B_t$ be densities on $\mathbb C^2\otimes E$ for a fixed finite-dimensional environment $E$, with $\operatorname{supp} A_t\subseteq\operatorname{supp} B_t$. Their actual retained marginals are $P_t=\operatorname{Tr}_E A_t$ and $Q_t=\operatorname{Tr}_E B_t$. In the $Q_t$ eigenbasis choose the phase so the dominant $P_t$ eigenvector is $(\sqrt{1-t^2},t)^{\mathsf T}$, with $t=\sin\theta\downarrow0$. The smaller eigenvalues satisfy $p_t=\kappa_t t^2$ and $q_t=\lambda_t t^2$ with $\kappa_t\to\kappa>0$, $\lambda_t\to\lambda>0$, and $Q_t=\operatorname{diag}(1-q_t,q_t)$ has rank two. Assume
$$
\begin{gathered}
B_t=\begin{pmatrix}
(1-q_t)T_t & \sqrt{q_t(1-q_t)}\,C_t\\
\sqrt{q_t(1-q_t)}\,C_t^\dagger & q_t D_t
\end{pmatrix},\qquad
\operatorname{Tr}T_t=\operatorname{Tr}D_t=1,\qquad \operatorname{Tr}C_t=0,\\
T_t\to T>0,\qquad C_t\to C,\qquad D_t\to D,\qquad
S=D-C^\dagger T^{-1}C\ge 0,\qquad \ker S\ne\{0\}.
\end{gathered}
\tag{111.1}
$$
Use the natural-log Umegaki loss and the full trace-norm error of the ordinary Petz return,
$$
\Delta_t=D(A_t\Vert B_t)-D(P_t\Vert Q_t),\qquad
R_t=\sqrt{B_t}(Q_t^{-1/2}P_tQ_t^{-1/2}\otimes I_E)\sqrt{B_t},\qquad
e_t=\|A_t-R_t\|_1.
$$
For each prescribed reference and marginal path satisfying (111.1) and each $M<\infty$, there is $t_0>0$ such that every supported $A_t$ in the prescribed fibre at $0<t<t_0$ has $\Delta_t/t^2>M$. Equivalently,
$$
\inf_{\substack{A_t\ge 0,\ \operatorname{Tr}_E A_t=P_t\\
                  \operatorname{supp} A_t\subseteq\operatorname{supp} B_t}}
   \frac{\Delta_t}{t^2}\ \longrightarrow\ +\infty,\qquad
\limsup_{t\downarrow0}\frac{e_t^2}{\Delta_t}\le 2
\tag{111.2}
$$
along every path of supported sources. The empty-fibre infimum is $+\infty$. The score is defined eventually on every such path. References can be singular, faithful, or alternate between the two. The limits in (111.1) carry no prescribed rates.

*Proof.* The exact rare-coordinate population of $P_t$ in the reference basis is $\alpha_t=p_t+(1-2p_t)t^2$, with $\alpha_t/t^2\to\kappa+1$. For fixed $\varepsilon>0$, use the density and its actual marginal
$$
\widetilde B_t=B_t+q_t\varepsilon\operatorname{diag}(0,T_t),\qquad
B_t^\varepsilon=\frac{\widetilde B_t}{1+q_t\varepsilon},\qquad
Q_t^\varepsilon=\frac{\operatorname{diag}(1-q_t,q_t(1+\varepsilon))}{1+q_t\varepsilon}.
\tag{111.3}
$$
For small $t$ the dominant retained line is unchanged. The smaller eigenvalue satisfies $q_t^\varepsilon/t^2\to\lambda(1+\varepsilon)$. The normalized coefficients are $T_t^\varepsilon=T_t$, $C_t^\varepsilon=C_t/\sqrt{1+\varepsilon}$ and $D_t^\varepsilon=(D_t+\varepsilon T_t)/(1+\varepsilon)$. Thus $S_t^\varepsilon=(S_t+\varepsilon T_t)/(1+\varepsilon)$, where $S_t=D_t-C_t^\dagger T_t^{-1}C_t\ge0$ for all sufficiently small $t$. Its limit $S^\varepsilon=(S+\varepsilon T)/(1+\varepsilon)$ is positive definite.

Set $\Delta_t^\varepsilon=D(A_t\Vert B_t^\varepsilon)-D(P_t\Vert Q_t^\varepsilon)$. Substitution of the exact retained eigenvalues gives
$$
D(P_t\Vert Q_t^\varepsilon)-D(P_t\Vert Q_t)
   =\log(1+q_t\varepsilon)-\alpha_t\log(1+\varepsilon).
$$
The joint normalization contributes the same $\log(1+q_t\varepsilon)$. The unnormalized log gain in (111.4) is nonnegative by operator monotonicity. At singular $B_t$, add the same $\eta I$ to both log arguments and send $\eta\downarrow0$. The logarithm of $B_t$ is traced only on its support, which contains the support of $A_t$. The regularized joint reference is faithful for small $t$. Data processing and the log comparison give
$$
0\le\Delta_t^\varepsilon
 =\Delta_t+\alpha_t\log(1+\varepsilon)
  -\operatorname{Tr}A_t(\log\widetilde B_t-\log B_t)
 \le\Delta_t+\alpha_t\log(1+\varepsilon).
\tag{111.4}
$$

Failure of uniformity would give a sequence $t\downarrow0$ and supported sources on it with $\Delta_t/t^2\le M$. For every fixed $\varepsilon>0$, (111.4) makes the auxiliary scaled loss bounded on the same sequence. The positive floors of its normalized blocks permit the loss expansion (106.4)–(106.6). To see why this includes zero auxiliary loss, the only size hypothesis in the expansion is $\Delta_t^\varepsilon=O(t^2)$. In (106.4) the bounded remainder and the completion of the square bound the normalized bright deviation and the squared logarithmic coherence term even at zero loss. The small source eigenvalues enter through $x\log x$ with $0\log0=0$. Passing to a further subsequence at the liminf gives the loss budget (106.2). The BKM quadratic, $r_{\min}$, the conditional entropy multiplied by the rare mass, and the logarithmic coherence term are all nonnegative. It follows that
$$
\liminf_{t\downarrow0}\frac{\Delta_t^\varepsilon}{t^2}
\ge \operatorname{Tr}T(\log T-\log S^\varepsilon).
$$
[Theory #236, Theorem 106.1](https://github.com/the-omega-institute/trureturing-source-theories/blob/6434921548159024b763d59a535ca7dcd10002d9/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_I.md#L3725) · [Loss expansion](https://github.com/the-omega-institute/trureturing-source-theories/blob/6434921548159024b763d59a535ca7dcd10002d9/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_I.md#L3763)

Combining the last bound with (111.4), using $\operatorname{Tr}T=1$ and the exact limit of $\alpha_t/t^2$, yields
$$
M\ \ge\operatorname{Tr}T\bigl(\log T-\log(S+\varepsilon T)\bigr)
        -\kappa\log(1+\varepsilon).
\tag{111.5}
$$
Let $\Pi_0$ project onto $\ker S$. Since $0<T\le I$, $\mu=\operatorname{Tr}T\Pi_0>0$ and $\log(S+\varepsilon T)\le\log(S+\varepsilon I)$. Evaluating the latter trace in an eigenbasis of $S$ bounds the right side of (111.5) below by $\mu\log(1/\varepsilon)-O(1)$ as $\varepsilon\downarrow0$. On the positive eigenspaces of $S$ the logarithms stay bounded. Sending $\varepsilon\downarrow0$ after taking the fixed-$\varepsilon$ limits contradicts $M<\infty$. The comparison never divides by a rare eigenvalue of the original reference.

For the score, the physical finite-angle estimate (97.3) on supported data gives, with $M_*=1+\log(2)/\pi$ and $h_{0,t}=(1-p_t)/(1-q_t)$,
$$
e_t\le\sqrt{2\Delta_t}+4(1-2p_t)t
  +16M_*(\sqrt{p_t}+\sqrt{h_{0,t}q_t})D_{0,t},
\qquad
D_{0,t}\le 2\sqrt{\Delta_t}+\sqrt2\,t .
\tag{111.6}
$$
One can also obtain (111.6) on singular inputs by mixing the two joint states at common weight $\eta$ with $P_t\otimes I_E/\dim E$ and $Q_t\otimes I_E/\dim E$, respectively. At fixed small $t$ these mixtures are faithful and preserve both marginals exactly. Joint convexity and lower semicontinuity give convergence of the joint relative entropy as $\eta\downarrow0$ under the support hypothesis. The positive retained inverse is fixed and the square roots converge, so the ordinary error converges. Thus the inequality with the displayed upper bound for $D_{0,t}$ passes to the supported pair. Dividing by $\sqrt{\Delta_t}$ gives $e_t/\sqrt{\Delta_t}\le\sqrt2+o(1)$ since $t/\sqrt{\Delta_t}\to0$ uniformly and $p_t,q_t\to0$. This argument allows any asymptotic size of $\Delta_t$ consistent with (111.2). $\square$ [Theory #215, Theorem 97.1](https://github.com/the-omega-institute/trureturing-source-theories/blob/11b07c1342971e769236d08b8ca0db9d56bd770b/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_I.md#L3379)

## 112. Bounded-output environment compression

**Proposition 112.1 (Compressed singular Schur criterion).** Allow $E_t$ to have arbitrary finite dimension at each $t$. Keep the actual retained marginals, support inclusion and exact $p_t,q_t$ scaling of Theorem 111.1. Suppose there are trace-preserving completely positive environment maps $\Psi_t$ to spaces $F_t$ with $\dim F_t\le r<\infty$ and constants $r,\tau>0$ independent of $t$, such that
$$
\widehat T_t=\Psi_t(T_t)\ge\tau I_{F_t},\quad
\widehat C_t=\Psi_t(C_t),\quad \widehat D_t=\Psi_t(D_t),\quad
\lambda_{\min}\bigl(\widehat D_t-\widehat C_t^\dagger
                          \widehat T_t^{-1}\widehat C_t\bigr)\longrightarrow0 .
\tag{112.1}
$$
Then (111.2) holds for the original pair, with the small-$t$ loss thresholds available from the compressed reference and marginal path. There is no assumption of a uniform dimension or a bright spectral floor on $E_t$.

*Proof.* The map $\operatorname{id}\otimes\Psi_t$ preserves both retained marginals and sends supported pairs to supported pairs. In finite dimension $A_t\le c_t B_t$ for some $c_t<\infty$, and positivity preserves this inequality. Joint data processing and the unchanged marginal entropy give $0\le\widehat\Delta_t\le\Delta_t$. A sequence with bounded original scaled loss would have bounded compressed scaled loss. Pass to a subsequence of constant output dimension and identify its spaces unitarily. The compressed coefficients are bounded, by the positivity of the normalized reference block and the two diagonal traces of one. Compactness gives further limits with $\widehat T\ge\tau I$ and singular limiting Schur complement by (112.1) and continuity of the inverse on the bright floor. Theorem 111.1 contradicts the bounded compressed scaled loss, including any zero-loss terms. Then apply (111.6) on the original pair to obtain the score bound.

For a sufficient condition using at most three output dimensions, suppose unit vectors $u_t$ and vectors $w_t$ in $E_t$ satisfy
$$
u_t^\dagger D_tu_t-2\operatorname{Re}(w_t^\dagger C_tu_t)
                         +w_t^\dagger T_tw_t\longrightarrow0 .
\tag{112.2}
$$
Let $J_t$ be the projection onto their span. Assume $J_tT_tJ_t$ has a fixed positive floor on that span and the complementary bright mass $\operatorname{Tr}((I-J_t)T_t)$ has a fixed positive lower bound when the complement is present. Take the channel $X\mapsto (J_tXJ_t)|_{\operatorname{ran}J_t}\oplus\operatorname{Tr}((I-J_t)X)$, omitting the extra coordinate for an empty complement. This channel has a uniform bright floor. Positivity gives a nonnegative compressed Schur complement. Its quadratic form at $u_t$ is the minimum over the bright vector in the quadratic form of the normalized compressed block on $(-w,u_t)$. Evaluating at $( -w_t,u_t)$ bounds this minimum above by (112.2). Hence (112.1) holds. $\square$

## 113. Necessity of the faithful limiting bright block

**Proposition 113.1 (Direct-sum flag counterexample).** There is a fixed three-dimensional environment with faithful $A'_t,B'_t$, exact $p_t=t^2/4$ and $q_t=t^2/64$, and singular limiting normalized bright and rare Schur blocks, for which $\Delta'_t/t^2$ has a finite positive limit and $\lim (e'_t)^2/\Delta'_t\in(2,6)$.

*Proof.* Take the two-dimensional faithful family in Proposition 109.1 with $x=4/5$, $y=3/5$, $\kappa=1/4$, $\lambda=1/64$, $h=2/5$. Adjoin an orthogonal environment flag and set
$$
A'_t=(1-t^2)A_t\oplus t^2 P_t,\qquad
B'_t=(1-t^2)B_t\oplus t^2 Q_t .
\tag{113.1}
$$
Both joint states are faithful for small $t$ by the positivity margins of Proposition 109.1 and the positive retained eigenvalues. Partial traces of the two blocks add to $P_t$ and $Q_t$ exactly. In the reference blocks,
$$
T'_t=(1-t^2)T\oplus t^2,\quad
C'_t=(1-t^2)C\oplus 0,\quad
D'_t=(1-t^2)D\oplus t^2,\quad
S'_t=(1-t^2)S\oplus t^2 .
$$
The Schur formula uses the inverse of $T'_t$ for each $t>0$. Its limit and the limit of $T'_t$ each have a flag kernel. For equal weights in both direct sums the joint relative entropy is the weighted sum of the two block relative entropies. Subtracting the retained entropy gives $\Delta'_t=(1-t^2)\Delta_t$. On the flag the ordinary return is $t^2\sqrt{Q_t}Q_t^{-1/2}P_tQ_t^{-1/2}\sqrt{Q_t}=t^2P_t$. Thus $e'_t=(1-t^2)e_t$ and
$$
\lim_{t\downarrow0}\frac{\Delta'_t}{t^2}=D_*,
\qquad
\lim_{t\downarrow0}\frac{(e'_t)^2}{\Delta'_t}=\frac{104}{25D_*},\qquad
D_*=\frac8{25}+2\log\frac54+\frac{391}{1600}\log\frac{391}{256}
                        -\frac9{1600}\log16 .
\tag{113.2}
$$
For an exact comparison, $u/(1+u)<\log(1+u)<u$ for $u>0$ and $\log16<3$. Hence
$$
\frac{104}{150}<\frac{45}{64}<D_*<
 \frac8{25}+\frac12+\frac{391}{1600}\frac{135}{256}<1<\frac{104}{50}.
$$
In decimal form $D_*=0.8541914630\ldots$ and the score is $4.8701025238\ldots$. $\square$ [Theory #236, Proposition 109.1](https://github.com/the-omega-institute/trureturing-source-theories/blob/6434921548159024b763d59a535ca7dcd10002d9/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_I.md#L3898)

## 114. Explicit scalar family and coupled logarithmic rates

**Proposition 114.1 (Faithful and supported singular paths on one fibre).** There is a coherent two-qubit family with $p=q=t^2$ and actual retained angle $\arcsin t$, whose positive Schur parameter is $0<\varepsilon\le 1/4$. Put $\ell=\log(1/t^2)$ and $L=\log(1/\varepsilon)$. On the faithful path specified below,
$$
\frac{\Delta_{t,\varepsilon}}{t^2}
 =\left(\frac78+O(t^2)\right)L+O(1+t^2\ell)
\tag{114.1}
$$
uniformly in $\varepsilon$. The diagonal environment subfibre defined in the proof satisfies $\Delta_{t,\varepsilon}/t^2\ge \min(\ell,L)/18-O(1)$ for sufficiently small $t$, uniformly in $\varepsilon$ and the feasible source. At the exactly singular endpoint $\varepsilon=0$ it contains a supported pair with $\Delta_{t,0}/t^2=\ell+O(1)$.

*Proof.* Use $T=I/2$, $C=\operatorname{diag}(1,-1)/4$, $S_\varepsilon=\operatorname{diag}(\varepsilon,3/4-\varepsilon)$ and $D_\varepsilon=C^\dagger T^{-1}C+S_\varepsilon$ in the normalized reference (111.1) at $q=t^2$. Write $\alpha=2t^2-2t^4$, $z=(1-2t^2)\sqrt{1-t^2}$ and $N=(1-\alpha)T$. For real $k$ let $K=\operatorname{diag}(k,z-k)$ and
$$
 b=2-2t^2-\operatorname{Tr}K^\dagger N^{-1}K,\qquad
 W=\operatorname{diag}(w_1,w_2),\quad w_i\ge0,\quad w_1+w_2=b,\qquad
 A_t=\begin{pmatrix}N&tK\\tK^\dagger&t^2(K^\dagger N^{-1}K+W)\end{pmatrix}.
\tag{114.2}
$$
Whenever $b\ge0$ these choices give a positive source, with Schur complement $t^2W$. Taking the partial traces gives $P_t=\begin{pmatrix}1-\alpha&tz\\tz&\alpha\end{pmatrix}$ and $Q_t=\operatorname{diag}(1-t^2,t^2)$. The matrix $P_t$ has eigenvalues $1-t^2,t^2$ and dominant eigenvector $(\sqrt{1-t^2},t)^{\mathsf T}$. In particular, the marginals are noncommuting for small positive $t$.

For the faithful path choose $K=zT+C$ and $W=bI/2$. Then $b=3/4+O(t^2)$, and for $0<t\le1/16$,
$$
b\ge 2-2t^2-\frac{5}{4(1-2t^2)}>\frac12 .
$$
The bounds use $\operatorname{Tr}K^\dagger K\le5/8$ and $N\ge(1-2t^2)I/2$. The inverse factors in the two block Schur factorizations are triangular matrices with identity diagonal and off-diagonal norms at most $t\|N^{-1}K\|$ and $t/(2\sqrt{1-t^2})$, respectively. Each factor has norm at most two on this interval. The diagonal factors then yield $A_t\ge t^2 I/16$ and $B_{t,\varepsilon}\ge t^2\varepsilon I/4$.

In each of the two scalar environment coordinates $i$, write $c_i=\pm1/4$, $s_1=\varepsilon$, $s_2=3/4-\varepsilon$ and $K_i,N_i$ for the diagonal entries. The high reference eigenvalue is $1/2+O(t^2)$ and the low eigenvalue is $t^2s_i(1+O(t^2))$ by the determinant $t^2(1-t^2)s_i/2$. The latter form retains the factor $s_i$ even at arbitrarily fast positive collapse. A low eigenvector is proportional to $(-r_i,1)$ with $r_i=2c_i t+O(t^3)$, from the first eigenvector equation. Its source population divided by $t^2$ is
$$
v_i=\frac{(K_i-N_i r_i/t)^2/N_i+w_i}{1+r_i^2}.
\tag{114.3}
$$
The source high eigenvalues are also $1/2+O(t^2)$, uniformly for feasible $k,w_i$. The source low eigenvalues divided by $t^2$ are $w_i(1+O(t^2))$ by the source determinants, including zero when $w_i=0$. The high contributions to the joint relative entropy cancel at order one, since the high eigenvalues and their traced source populations are $1/2+O(t^2)$. The remaining high contribution is $O(t^2)$. The low source entropy contributes $-t^2\ell(b+O(t^2))+O(t^2)$, since $x\log x$ is bounded on a bounded interval including zero. The low reference cross entropy contributes $t^2\sum_i v_i(\ell-\log s_i)+O(t^4)$ for $\varepsilon>0$. The exact retained entropy equals $(1-2t^2)t^2\log((1-t^2)/t^2)$. Thus the scaled loss equals
$$
\frac{\Delta_{t,\varepsilon}}{t^2}
  =(\textstyle\sum_i v_i-b-1)\ell+v_1 L+O(1+t^2\ell),
\tag{114.4}
$$
using the uniform positive floor of $s_2$. On the faithful path $v_i=7/8+O(t^2)$ by (114.3), which proves (114.1). This estimate applies to $\varepsilon=t^\beta$ for each $\beta>0$, to $\varepsilon=\exp(-1/t^2)$, and to arbitrary slower or faster positive collapse. Its multiplicative error in front of $L$ stays explicit.

For general feasible $k,w_i$, the constraints bound $k,w_i$ uniformly. Using $N_i=1/2+O(t^2)$ and $z=1+O(t^2)$, (114.3) gives $\sum_i v_i-b-1=4(k-3/4)^2+O(t^2)$. Put $a_t=N_1 r_1/t=1/4+O(t^2)$. For small $t$, $N_1(1+r_1^2)\le1$, so $v_1\ge(k-a_t)^2$. Completing the square in (114.4) now gives
$$
\frac{\Delta_{t,\varepsilon}}{t^2}
 \ge \frac{4\ell L}{4\ell+L}(3/4-a_t)^2-O(1+t^2\ell)
 \ge \frac1{18}\min(\ell,L)-O(1).
$$
Here $|3/4-a_t|\ge1/3$ for small $t$ and $4\ell L/(4\ell+L)\ge \min(\ell,L)/2$. At $\varepsilon=0$ choose $k=a_t$ for the exact kernel eigenvector of the first reference block, $w_1=0$ and $w_2=b$. Then $b=3/4+O(t^2)>0$, the first source block kills that kernel by (114.3), and the second reference block is faithful. The zero reference eigenmode has zero source population, so its log term drops out. With $v_1=0$ the coefficient of $\ell$ is $4(k-3/4)^2+O(t^2)=1+O(t^2)$ and the other terms in the scaled loss stay bounded. This proves the supported endpoint claim. $\square$

## 115. Sources, audit and remaining scope

The singular-floor argument uses the true-loss expansion of Theory #236 at a fixed positive regularization. The ordinary-return score uses the physical finite-angle estimate of Theory #215, whose antecedent is Yang's measured-relative-entropy bound for the logistic average of the rotated returns. Yang's version 2, equations (II.1) and (II.9)–(II.11), gives the rotated comparison. The ordinary return here is the canonical unrotated return in (97.5) at parameter zero. [Theory #236, immutable source](https://github.com/the-omega-institute/trureturing-source-theories/blob/6434921548159024b763d59a535ca7dcd10002d9/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_I.md#L3725) · [Theory #215, immutable source](https://github.com/the-omega-institute/trureturing-source-theories/blob/11b07c1342971e769236d08b8ca0db9d56bd770b/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_I.md#L3379) · [Yang v2](https://arxiv.org/html/2609.33815v2#S2.Thmtheorem2)

The ordinary mathematical proof and independent referee audit accompany these sections. The referee checked the exact retained logarithm and the order of limits, the supported singular case, the competing source coherence and rare population constraints, and the faithful direct-sum counterexample. [Proof companion](../petz-schur-floor-next/proof.txt) · [Independent audit](../petz-schur-floor-next/audit.txt)

The unrestricted assertion $C(2)=6$ remains open. In particular, (111.2) treats the singular normalized rare Schur limit with a faithful limiting bright block, or the bounded-output compression of §112. A general bound for simultaneous bright and rare collapse beyond that condition remains outstanding. [Main volume, Open Problem 8.1](https://github.com/the-omega-institute/trureturing-source-theories/blob/df462fbae8bc45c8bb70eba0e85239bc1c46d8c8/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md#8-outstanding-global-problem-and-sources)

## 追加锚（本行以下为增补区）

## 116. Attenuated supported Schur witnesses

**Theorem 116.1 (Supported witness without a complementary bright floor).** Keep the supported partial-trace setting, actual retained marginals $P_t,Q_t$, natural-log loss $\Delta_t$, ordinary return $R_t$ and full trace-norm error $e_t$ of Theorem 111.1. Allow arbitrary finite environments $E_t$, varying dimensions and ranks, with
$$
p_t=\kappa_t t^2,\quad q_t=\lambda_t t^2,\quad
\kappa_t\to\kappa>0,\quad\lambda_t\to\lambda>0,\qquad
\begin{pmatrix}T_t&C_t\\C_t^\dagger&D_t\end{pmatrix}\ge0,\quad
\operatorname{Tr}T_t=\operatorname{Tr}D_t=1,\quad\operatorname{Tr}C_t=0.
$$
Suppose unit vectors $u_t\in E_t$ and arbitrary vectors $w_t\in E_t$ satisfy, for one fixed $\eta>0$,
$$
\begin{aligned}
r_t&=u_t^\dagger D_tu_t-2\operatorname{Re}(w_t^\dagger C_tu_t)
                         +w_t^\dagger T_tw_t\longrightarrow0,\\
J_tT_tJ_t&\ge\eta J_t,\qquad
J_t=\operatorname{proj}_{\operatorname{span}\{u_t,w_t\}}.
\end{aligned}
\tag{116.1}
$$
There is no condition on $\operatorname{Tr}((I-J_t)T_t)$. Then
$$
\inf_{\substack{A_t\ge0,\ \operatorname{Tr}_{E_t}A_t=P_t\\
                 \operatorname{supp}A_t\subseteq\operatorname{supp}B_t}}
       \frac{\Delta_t}{t^2}\longrightarrow+\infty,
\qquad \limsup_{t\downarrow0}\frac{e_t^2}{\Delta_t}\le2
\tag{116.2}
$$
along every supported source path, with the empty-fibre convention of Theorem 111.1. A channel into at most three environment coordinates suffices for the loss argument. No convergence rates or eigenvalue floors outside $\operatorname{ran}J_t$ are assumed.

*Proof.* On $\operatorname{ran}J_t\oplus\mathbb C$ use
$$
\Psi_t(X)=\left.\tfrac12J_tXJ_t\right|_{\operatorname{ran}J_t}
                  \oplus\operatorname{Tr}((I-\tfrac12J_t)X).
\tag{116.3}
$$
The first block has Kraus operator $J_t/\sqrt2$ into its range; the second is a positive functional followed by an orthogonal scalar preparation. Their effects sum to $I$, so $\Psi_t$ is CPTP. Its bright block has floor
$$
\widehat T_t=\left.\tfrac12J_tT_tJ_t\right|_{\operatorname{ran}J_t}
 \oplus\bigl(1-\tfrac12\operatorname{Tr}(J_tT_t)\bigr)
 \ge\min(\eta/2,1/2)I.
$$
Let $\widehat S_t=\widehat D_t-\widehat C_t^\dagger\widehat T_t^{-1}\widehat C_t\ge0$. Embed $u_t,w_t$ with zero flag coordinate. The Schur variational formula and (116.3) give
$$
0\le\lambda_{\min}(\widehat S_t)
 \le u_t^\dagger\widehat S_tu_t
 =\min_v\{u_t^\dagger\widehat D_tu_t
       -2\operatorname{Re}(v^\dagger\widehat C_tu_t)
       +v^\dagger\widehat T_tv\}
 \le r_t/2\longrightarrow0.
$$
Both actual retained marginals are exactly unchanged:
$$
\operatorname{Tr}_{\operatorname{ran}J_t\oplus\mathbb C}
       (\operatorname{id}\otimes\Psi_t)(A_t)=P_t,\qquad
\operatorname{Tr}_{\operatorname{ran}J_t\oplus\mathbb C}
       (\operatorname{id}\otimes\Psi_t)(B_t)=Q_t.
\tag{116.4}
$$
Support inclusion survives every positive map since $A_t\le c_tB_t$ for some finite $c_t$ at each $t$. Data processing on the joint relative entropy, subtracting the identical actual marginal entropy, therefore gives
$$
0\le\widehat\Delta_t
 =D((\operatorname{id}\otimes\Psi_t)(A_t)\Vert
       (\operatorname{id}\otimes\Psi_t)(B_t))-D(P_t\Vert Q_t)
 \le\Delta_t.
\tag{116.5}
$$
Proposition 112.1 forces uniform divergence of the original scaled loss. Apply the dimension-independent supported finite-angle estimate (111.6), equivalently Theory #215, Theorem 97.1, to the original pair. Since $t/\sqrt{\Delta_t}\to0$ uniformly and $p_t,q_t\to0$, it gives (116.2). This step uses the original ordinary return; no comparison between compressed and original recovery errors is needed. It does not require $\Delta_t\to0$. $\square$

## 117. Binary tests of bright mass and scalar Schur residual

**Theorem 117.1 (Binary effect criterion).** In the same supported setting and scaling as Theorem 116.1, suppose effects $0\le F_t\le I_{E_t}$ satisfy, for one fixed $\eta>0$,
$$
\begin{aligned}
a_t&=\operatorname{Tr}(F_tT_t)\ge\eta,\qquad
c_t=\operatorname{Tr}(F_tC_t),\qquad d_t=\operatorname{Tr}(F_tD_t),\\
b_t&=d_t-|c_t|^2/a_t\longrightarrow0.
\end{aligned}
\tag{117.1}
$$
Then (116.2) holds uniformly on the prescribed supported fibres. The environment output can be a two-dimensional classical register. There is no individual bright eigenvalue floor.

*Proof.* Positivity of the normalized reference block gives $|c_t|^2\le a_td_t$, hence $b_t\ge0$. Measure the two effects $F_t/2$ and $I-F_t/2$ into orthogonal coordinates:
$$
\Psi_t(X)=\operatorname{diag}\bigl(\tfrac12\operatorname{Tr}(F_tX),
                              \operatorname{Tr}((I-F_t/2)X)\bigr).
\tag{117.2}
$$
This map is CPTP. The exact compressed coefficients are
$$
\widehat T_t=\operatorname{diag}(a_t/2,1-a_t/2),\quad
\widehat C_t=\operatorname{diag}(c_t/2,-c_t/2),\quad
\widehat D_t=\operatorname{diag}(d_t/2,1-d_t/2).
$$
Their traces are $1,0,1$, and $\widehat T_t\ge(\eta/2)I$ because $\eta\le a_t\le1$. In particular the first Schur entry is exactly
$$
(\widehat S_t)_{11}=d_t/2-\frac{|c_t/2|^2}{a_t/2}=b_t/2.
\tag{117.3}
$$
The second entry is nonnegative by positivity, so $0\le\lambda_{\min}(\widehat S_t)\le b_t/2\to0$. Both actual retained marginals are identical before and after this environment channel. Thus (116.5) applies with this $\Psi_t$, and Proposition 112.1 gives uniform divergence of the original scaled loss. Apply (111.6) to the original supported pair to obtain its score bound. $\square$

## 118. Helstrom variational form and the bright-threshold quantifier

**Proposition 118.1 (Equivalence for some positive bright threshold).** Under the normalized block assumptions of Theorem 116.1, define for $z\in\mathbb C$
$$
K_{t,z}=D_t-\overline z C_t-zC_t^\dagger+|z|^2T_t\ge0.
\tag{118.1}
$$
Existence of effects satisfying (117.1) for some fixed $\eta>0$ is equivalent to existence of bounded complex numbers $z_t$ and positive $L_t\to\infty$ such that
$$
\liminf_{t\downarrow0}\operatorname{Tr}(T_t-L_tK_{t,z_t})_+>0.
\tag{118.2}
$$
Here $H_+$ is the positive part of a Hermitian matrix $H$. For a prescribed threshold $\eta$, the forward implication can give a liminf at least $\eta$ and $|z_t|\le\eta^{-1/2}$. The reverse implication supplies some positive threshold, not necessarily that prescribed value.

*Proof.* Evaluate the positive block matrix on $(-zu,u)$ to prove $K_{t,z}\ge0$. For any effect with $a_t>0$, cyclicity and adjoints give the exact scalar completion of the square
$$
\operatorname{Tr}(F_tK_{t,z})
 =d_t-\overline zc_t-z\overline{c_t}+a_t|z|^2
 =b_t+a_t|z-c_t/a_t|^2.
\tag{118.3}
$$
The minimum is $b_t$, attained at $z_t=c_t/a_t$, with $|z_t|^2\le d_t/a_t\le1/\eta$. Choose $L_t\to\infty$ slowly enough that $L_tb_t\to0$, for example $L_t=(b_t+t^2)^{-1/2}$. The finite-dimensional Helstrom variational identity
$$
\operatorname{Tr}H_+=\max_{0\le F\le I}\operatorname{Tr}(FH)
$$
gives $\operatorname{Tr}(T_t-L_tK_{t,z_t})_+\ge a_t-L_tb_t$, proving the forward claim. Conversely choose $F_t=\mathbf1_{(0,\infty)}(T_t-L_tK_{t,z_t})$. If the liminf in (118.2) is positive, choose a fixed $\delta>0$ below it. For all sufficiently small $t$,
$$
a_t=\operatorname{Tr}(F_tT_t)\ge
 \operatorname{Tr}(T_t-L_tK_{t,z_t})_+\ge\delta,\qquad
0\le\operatorname{Tr}(F_tK_{t,z_t})\le a_t/L_t\le1/L_t.
$$
Minimizing (118.3) gives $0\le b_t\le1/L_t\to0$. These estimates do not depend on the environment dimension. $\square$

## 119. Exact coverage and separation examples

**Proposition 119.1 (Zero complementary bright mass and minimal output).** Theorem 116.1 strictly extends the concrete unattenuated flagged-witness condition after (112.2), even after optimizing that condition over all witnesses.

*Proof.* On $E=\mathbb C^2$ let $0<\varepsilon_t\to0$ at any rate, and take
$$
T_t=\operatorname{diag}(1-\varepsilon_t,\varepsilon_t),\quad
C_t=0,\quad D_t=\operatorname{diag}(\varepsilon_t,1-\varepsilon_t),\quad
u_t=e_1,\quad w_t=0.
$$
The normalized reference is faithful, $r_t=\varepsilon_t$, and the bright floor on the witness line tends to one. Any rank-two witness span has least bright eigenvalue $\varepsilon_t$, so cannot have a uniform floor. For a rank-one span with residual tending to zero, $r_t\ge u_t^\dagger D_tu_t$ forces $|\langle e_2,u_t\rangle|\to0$. Its complementary bright mass therefore tends to zero. The unattenuated concrete condition cannot apply to any witness sequence. In contrast (116.3) with $J_t=|e_1\rangle\langle e_1|$ gives
$$
\widehat T_t=\operatorname{diag}((1-\varepsilon_t)/2,(1+\varepsilon_t)/2),\quad
\widehat C_t=0,\quad
\widehat D_t=\operatorname{diag}(\varepsilon_t/2,1-\varepsilon_t/2).
$$
Thus a two-coordinate output suffices. Any trace-preserving environment map into one coordinate is the trace functional, so its normalized coefficients are $\widehat T=\widehat D=1$, $\widehat C=0$ and its Schur complement is one. Two coordinates are minimal for this singular-Schur compression strategy on the example. Supported fibres are nonempty: the reference is faithful and $A_t=P_t\otimes T_t$ has the required actual marginal for any prescribed $P_t$ of the stated scaling. $\square$

**Proposition 119.2 (Growing bright rank detected by a binary test).** Theorem 117.1 applies when every bright eigenvalue tends to zero and Theorem 116.1 has no admissible witness.

*Proof.* Let $E_t=\mathbb C^{2n_t}$ with $n_t\to\infty$, let $F_t$ project onto its first $n_t$ coordinates, and set
$$
T_t=I/(2n_t),\quad C_t=0,\quad
D_t=\frac{\varepsilon_t}{n_t}F_t+
       \frac{1-\varepsilon_t}{n_t}(I-F_t),\qquad 0<\varepsilon_t\to0.
$$
Then $a_t=1/2$, $c_t=0$, $b_t=d_t=\varepsilon_t$. No nonzero subspace has a bright floor bounded below independently of $t$, since $\|T_t\|=1/(2n_t)\to0$. Thus (116.1) fails for every witness, while (117.1) holds with $\eta=1/2$. The joint reference is faithful for each $t$, and $A_t=P_t\otimes T_t$ is an admissible source. For this source its true loss is exactly
$$
\Delta_t=\alpha_t D(T_t\Vert D_t)
 =\frac{\alpha_t}{2}\log\frac1{4\varepsilon_t(1-\varepsilon_t)},\qquad
\alpha_t=p_t+(1-2p_t)t^2.
$$
For general diagonal coefficients on a cell selected by a projection $F$, with $T_e>0$, put $a=\sum_F T_e$, $z_e=C_e/T_e$ and $\bar z=(\sum_F C_e)/a$. Expanding the square gives the exact aggregation identity
$$
b=\sum_F\left(D_e-\frac{|C_e|^2}{T_e}\right)
                  +\sum_F T_e|z_e-\bar z|^2.
$$
Thus the binary residual includes both conditional scalar Schur residuals and the bright-weighted variance of the complex ratios. $\square$

**Proposition 119.3 (Coherent witness with no binary effect witness).** The supported-vector and binary-effect routes are distinct sufficient conditions; neither implies the other.

*Proof.* Proposition 119.2 gives one direction. For the other, use the fixed profile on $\mathbb C^2$
$$
T=I/2,\quad C=\tfrac14|e_2\rangle\langle e_1|,\quad
D=\operatorname{diag}(1/8,7/8),\quad
S=D-C^\dagger T^{-1}C=\operatorname{diag}(0,7/8).
$$
It satisfies (116.1) with $u=e_1$, $w=T^{-1}Cu=e_2/2$, $J=I$, $\eta=1/2$ and $r=0$. For $s=|z|^2$, the matrix $K_z-I/8$ has diagonal $s/2,3/4+s/2$ and determinant $5s/16+s^2/4\ge0$. Hence $K_z\ge I/8$ for every complex $z$. For every effect with $a=\operatorname{Tr}(FT)>0$, (118.3) implies
$$
b=\min_z\operatorname{Tr}(FK_z)\ge\operatorname{Tr}F/8=a/4.
$$
Consequently no binary effect with a fixed positive bright threshold can have vanishing residual on this profile. This is a genuine supported partial-trace example: the normalized joint block and hence $B_t$ have rank three for $0<q_t<1$. For each unit retained eigenvector $v$ of $P_t$, its two-dimensional space $v\otimes E$ meets the three-dimensional support of $B_t$ nontrivially. Normalize a vector $v\otimes e_v$ in this intersection and mix the resulting pure densities with the eigenvalues of $P_t$. The result is supported in $B_t$ and has actual marginal exactly $P_t$. $\square$

**Proposition 119.4 (A prescribed threshold is not recovered).** The positive liminf in (118.2) need not produce effects at an arbitrarily prescribed larger bright threshold.

*Proof.* Take $0<m<\eta\le1$ and
$$
T=\operatorname{diag}(m,1-m),\quad D=\operatorname{diag}(0,1),\quad C=0.
$$
At $z=0$, $\operatorname{Tr}(T-LK_0)_+=m$ for all sufficiently large $L$. But any effect with $a=\operatorname{Tr}(FT)\ge\eta$ has
$$
b=d=F_{22}\ge(\eta-m)/(1-m)>0.
$$
This proves the stated quantifier distinction. The block is positive and has trace constraints $1,0,1$; $P_t\otimes|e_2\rangle\langle e_2|$ is a supported source with marginal $P_t$. $\square$

## 120. Sources, independent reviews and remaining scope

This append follows Theory #238, merged at `93a5483fb32379ae0a4515ee97a7239920dddfcc`. The loss exclusion uses its Theorem 111.1 and bounded-output Proposition 112.1; the original-pair score uses Theory #215, Theorem 97.1. The positive-floor loss expansion is Theory #236, Theorem 106.1. Yang v2 supplies the earlier measured-relative-entropy comparison for a logistic average of rotated returns, rather than a claim identifying that average with the ordinary return. [Theory #238, immutable source](https://github.com/the-omega-institute/trureturing-source-theories/blob/93a5483fb32379ae0a4515ee97a7239920dddfcc/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_I.md#L3956) · [Compression criterion](https://github.com/the-omega-institute/trureturing-source-theories/blob/93a5483fb32379ae0a4515ee97a7239920dddfcc/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_I.md#L4035) · [Theory #215](https://github.com/the-omega-institute/trureturing-source-theories/blob/11b07c1342971e769236d08b8ca0db9d56bd770b/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_I.md#L3379) · [Theory #236](https://github.com/the-omega-institute/trureturing-source-theories/blob/6434921548159024b763d59a535ca7dcd10002d9/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_I.md#L3725) · [Yang v2](https://arxiv.org/html/2609.33815v2#S2.Thmtheorem2)

The two concise final proofs and both independent reviews are preserved as companions. The supported-witness referee reviewed a three-case construction under the same hypotheses. The measured-bright referee observed that thinning to the effects $F_t/2,I-F_t/2$ works on the entire sequence, and clarified that the Helstrom converse gives some positive threshold. The final proofs incorporate that clarification. After review, the same thinning identity simplified the supported-witness proof to the single channel (116.3), replacing the case split without changing its hypotheses or conclusion. The preserved supported-witness review is of that earlier construction; it is not represented as a separate review of the later simplification. The single-channel calculation is proved explicitly in §116. [Supported-witness final proof](../petz-schur-supported-witness-next/proof.txt) · [Supported-witness independent review](../petz-schur-supported-witness-next/audit.txt) · [Binary-test final proof](../petz-schur-measured-bright-next/proof.txt) · [Binary-test independent review](../petz-schur-measured-bright-next/audit.txt) · [Companion source links and provenance](../petz-schur-measured-bright-next/sources.txt)

The unrestricted assertion $C(2)=6$ in Open Problem 8.1 remains open over all supported finite-dimensional CPTP data with rank-two retained reference and positive true loss. These are sufficient exclusion criteria in the nearly aligned scaling $p_t/t^2\to\kappa>0$, $q_t/t^2\to\lambda>0$. They allow growing environments and arbitrary collapse rates under their respective witness conditions. They do not establish the existence of either witness, or of a suitable bounded-output compression, for every possible sequence of scores above $6+\delta$. Simultaneous bright and rare collapse outside these conditions, other scaling regimes and general finite loss remain within the full open problem. The direct-sum counterexample of Proposition 113.1 still prevents deleting all bright-witness requirements. No Lean formalization or freezing is asserted. [Open Problem 8.1, immutable source](https://github.com/the-omega-institute/trureturing-source-theories/blob/df462fbae8bc45c8bb70eba0e85239bc1c46d8c8/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md#8-outstanding-global-problem-and-sources)

## 追加锚（本行以下为增补区）

## 121. Positive-support-opening limit of the physical ternary Petz experiment

This append continues §120 and extends the three-label experiment of the main volume, Theorem 28.4, from $N(1-b)\to0$ to $N(1-b)\to\nu$ with fixed finite $\nu\ge0$. The source label and the two ordinary recoveries use the same physical encoder. The recoveries use two different, flag-swapped references. All deficiencies below use the full trace norm.

Let $E=\mathbb C^2$ be the flag with basis $|j\rangle$, $j\in\{+1,-1\}$, let $R=\mathbb C^2$ carry Pauli matrices $X,Z$, and fix $T=\operatorname{Tr}_E$. For $0<a,b<1$, $c=\sqrt{1-a^2}$, and recovery label $s\in\{+1,-1\}$, the actual inputs and recovered outputs are

$$
\begin{aligned}
\rho&=\sum_{j=\pm1}|j\rangle\langle j|\otimes\frac{I+bX}{4},\\
\sigma^{(s)}&=\sum_{j=\pm1}|j\rangle\langle j|\otimes\frac{I+sj aZ}{4},
& T\sigma^{(s)}&=I/2,\\
Y^{(s)}&=\mathcal R_{\sigma^{(s)},T}(T\rho)
 =\sum_{j=\pm1}|j\rangle\langle j|\otimes\frac{I+cbX+sj aZ}{4},\\
T\rho&=(I+bX)/2,
& TY^{(+)}&=TY^{(-)}=(I+cbX)/2.
\end{aligned}
\tag{121.1}
$$

Here $\mathcal R_{\sigma,T}(A)=\sqrt\sigma\,(I_E\otimes (T\sigma)^{-1/2}A(T\sigma)^{-1/2})\sqrt\sigma$. Each flag has probability $1/2$. The inputs to the partial trace are precisely $\rho,\sigma^{(+)},\sigma^{(-)}$; the ternary reconstruction targets are $\rho,Y^{(+)},Y^{(-)}$. In Stinespring notation the encoder has the identity isometry from the input $E\otimes R$ to environment $E$ and output $R$, followed by tracing that same $E$. Thus (121.1) does not replace an input by an arbitrary density in a larger dilation. More generally a dilation of another encoder represents this experiment only when its actual input source and references have these exact isometric images. The references and all three targets here are faithful. Direct evaluation, as in the main volume §28, gives the same prescribed-reference loss for both recoveries:

$$
\Delta=D(\rho\Vert\sigma^{(s)})-D(T\rho\Vert T\sigma^{(s)})=-\log c.
\tag{121.2}
$$

Take $N$ copies with one common label $i\in\{0,+,-\}$, where $A_{N,0}=\rho^{\otimes N}$ and $A_{N,\pm}=(Y^{(\pm)})^{\otimes N}$. Their retained states are $B_{N,i}=T^{\otimes N}(A_{N,i})$. Along faithful sequences assume

$$
N\Delta\longrightarrow\lambda\in(0,\infty),\qquad
N(1-b)\longrightarrow\nu\in[0,\infty).
\tag{121.3}
$$

For each comparison $\lambda,\nu$ are fixed and known; the channel constructions can depend on them and on the known sequence, but never on the label. Set

$$
q=e^{-\lambda/2},\quad t=q^2,\quad u=(1+t)/2,\quad v=(1-t)/2,\quad
h=q/u,\quad d=2\sqrt{uv}=\sqrt{1-q^4}.
\tag{121.4}
$$

**Theorem 121.1 (Two-way joint and retained limits).** In an orthonormal triple $E,F,O$, the joint limiting experiment has pure vectors

$$
P=\sqrt h\,E+\sqrt{1-h}\,F,\qquad Q_\pm=\sqrt u\,E\pm\sqrt v\,O.
\tag{121.5}
$$

Write $\Pi_z=|z\rangle\langle z|$ for a unit vector $z$. The retained limiting experiment is the count register $\mathbb N_0$ with laws

$$
p_0=\operatorname{Poi}(\nu/2),\qquad
p_+=p_-=p_1=\operatorname{Poi}((\nu+\lambda)/2).
\tag{121.6}
$$

There are label-independent CPTP channels in both directions between the physical joint experiment and $(\Pi_P,\Pi_{Q_+},\Pi_{Q_-})$, and between the retained experiment and (121.6), whose maximum full trace-norm errors over the three labels tend to zero. This is a comparison at fixed $\lambda,\nu$, not a universal simulator with unknown nuisance parameters.

*Proof.* The common unitary $U=|+1\rangle\langle+1|\otimes I+|-1\rangle\langle-1|\otimes X$ fixes $\rho$ and makes $UY^{(s)}U^*$ the product of a fair flag and $(I+cbX+saZ)/2$. Discarding and independently reinserting the fair flags are exact channels. Put

$$
r=\sqrt{1-c^2(1-b^2)},\qquad
\cos\theta=cb/r,\qquad \sin\theta=a/r.
$$

The source qubit has length $b$ and direction $X$, while the recovered qubits have length $r$ and directions at angles $\pm\theta$ from $X$. Replace $r$ by $b$ while keeping these directions. The tensor-power trace-norm cost is at most $N(r-b)$, and

$$
r-b=\frac{a^2(1-b^2)}{r+b}=O(N^{-2}),\qquad N\theta^2\longrightarrow2\lambda.
\tag{121.7}
$$

Only after this replacement do the three spectra, and hence the three spin laws, agree exactly. Write $m=(1-b)/2$. In the total-spin decomposition put $J=N/2-L$. For a diagonal qubit tensor power, the conditional spin state has magnetic weights proportional to $(m/(1-m))^k$, $0\le k\le2J$, with maximally mixed multiplicity. This follows by evaluating the product eigenvalue at a fixed total magnetic component; the operator is scalar on each multiplicity space. The conditional weight away from the highest-weight vector is at most $m/(1-m)$, uniformly in $J$. Replacing each conditional state by the corresponding rotated highest-weight projector costs at most $2m/(1-m)$ in full trace norm after averaging over the common spin law.

This law is tight in $L$. Measuring magnetization together with $J$, the number $K$ of spins down obeys $K\ge L$ and $\mathbb E K=Nm$. Consequently $\Pr(L>M)\le Nm/(M+1)$. In a bounded set of $L$ the highest-weight vectors identify with pure symmetric products of $n=N-2L$ qubits. Choose their phases on a common real meridian. If $q_L$ is the source-to-recovery squared overlap and $t_L$ the recovery-to-recovery inner product, then

$$
q_L=(\cos(\theta/2))^{2n}\longrightarrow q,\qquad
t_L=(\cos\theta)^n\longrightarrow t,
\tag{121.8}
$$

uniformly on that bounded set. Normalize the sum and difference of the recovered vectors to obtain $E_L,O_L$, and normalize the remaining component of the source to obtain $F_L$. Its squared $E_L$ coordinate is $h_L=q_L/((1+t_L)/2)$. Since $0<q<1$ and $u-q=(1-q)^2/2>0$, the limiting span is three-dimensional, and the three coordinate vectors converge to (121.5).

For the forward channel, measure $J$, discard multiplicity, compress onto the common span of the three highest-weight vectors and map $E_L,F_L,O_L$ to $E,F,O$; on its orthogonal complement prepare a fixed state. For the reverse channel, sample $J$ from the common spin law, use the inverse isometry into that block, restore maximally mixed multiplicity, undo the Schur basis, restore fair flags and undo $U^{\otimes N}$. In exceptional small-spin blocks use a fixed state. Each map is CPTP and label-independent. First bound the tail in $L$, then use uniform convergence on the remaining finite set and (121.7) to make both approximation errors vanish. The spin/highest-weight mechanism is that of the main volume §17; its original central label has a different radial law, so the common law needed here is established by (121.7), rather than inferred directly from that earlier theorem.

For retained data, measure in the $X$ basis. The two minus probabilities are $m$ and $m'=(1-cb)/2$, with $Nm\to\nu/2$ and $Nm'\to(\nu+\lambda)/2$. The count is an exact sufficient statistic: conditional on the count, both ordered string laws are uniform, and that uniform preparation is a reverse channel. Each binomial law converges in total variation to its Poisson law by pointwise convergence on finite sets and tightness. Identify counts $0,\ldots,N$ in both registers and send larger Poisson counts to zero for the reverse encoding. The discarded Poisson tail vanishes. Dephasing is exact on these commuting retained states, and the two-way classical channels also give the asserted full trace-norm approximation. $\square$

**Corollary 121.2 (Strict binary decision gap).** Uniformly over prior $\pi\in[0,1]$ on the source against either recovery, the limiting joint and retained Bayes risks are

$$
e_{\rm joint}(\pi)=\frac{1-\sqrt{1-4\pi(1-\pi)q}}2,\qquad
e_{\rm ret}(\pi)=\sum_{k\ge0}\min\{\pi p_0(k),(1-\pi)p_1(k)\}.
\tag{121.9}
$$

For every finite $\nu$ and $0<\pi<1$, $e_{\rm ret}(\pi)>e_{\rm joint}(\pi)$.

*Proof.* The two-way approximation bounds apply to every test uniformly in the prior. The joint overlap squared is $q$, giving the pure-state Helstrom formula; the retained formula is the classical minimum. Adding an independent $\operatorname{Poi}(\nu/2)$ count to the $\nu=0$ laws produces (121.6), so the retained risk cannot decrease with $\nu$. At $\nu=0$ it is $\min\{\pi,(1-\pi)q\}$, strictly greater than the joint expression for every interior prior by the main volume Theorem 28.1 (or its two-dimensional Helstrom calculation). $\square$

## 122. Exact Poisson criterion for attaining the largest pairwise floor

Define the finite physical reverse deficiency and the limiting preparation problem by

$$
\begin{aligned}
\delta_N&=\inf_{\mathcal R\ {\rm CPTP}}\max_{i\in\{0,+,-\}}
 \|\mathcal R(B_{N,i})-A_{N,i}\|_1,\\
\delta_3(\lambda,\nu)&=\inf_{(A_k)_{k\ge0}}\max\left\{
 \left\|\sum_kp_0(k)A_k-\Pi_P\right\|_1,
 \left\|\sum_kp_1(k)A_k-\Pi_{Q_+}\right\|_1,
 \left\|\sum_kp_1(k)A_k-\Pi_{Q_-}\right\|_1\right\},
\end{aligned}
\tag{122.1}
$$

where each $A_k$ is a density matrix. The count law is classical, so every decoder is exactly such a preparation family on its diagonal inputs. Put

$$
\begin{aligned}
f(x)&=1-x+\sqrt{(1+x)^2-4hx},\qquad 0\le x\le1,\\
x_\nu(u)&=\max\left\{\sum_kp_0(k)f_k:
       0\le f_k\le1,\quad \sum_kp_1(k)f_k=u\right\}.
\end{aligned}
\tag{122.2}
$$

**Theorem 122.1 (Attained limiting criterion).** The infimum in (122.1) is attained, $\delta_N\to\delta_3(\lambda,\nu)$, and the largest reverse deficiency of its two-label restrictions is $d$. Precisely,

$$
\delta_3(\lambda,\nu)=d
 \quad\Longleftrightarrow\quad f(x_\nu(u))\le d.
\tag{122.3}
$$

If the inequality fails, $\delta_3(\lambda,\nu)>d$. The claim is exact attainment in the limiting experiment; it does not assert exact finite-$N$ attainment of a physical pair floor.

*Proof.* Compose a limiting decoder with the retained forward and joint reverse channels of Theorem 121.1. Contractivity and the triangle inequality bound its physical error by its limiting error plus the two approximation errors. Conversely compose a physical decoder with the retained reverse and joint forward channels. Taking infima in both directions proves convergence of deficiencies.

Compressing output onto $\operatorname{span}\{E,F,O\}$ and filling the complement with a fixed state there fixes all targets and cannot increase any error. The density matrices on this span form a compact space. For a sequence of preparation families, take a diagonal subsequence converging at each $k$. Both Poisson tails vanish uniformly in the preparations, so both decoded mixtures converge in trace norm. The objective is continuous along that subsequence, proving attainment. The same argument for scalar tests proves the maximum in (122.2) exists.

The two recovered targets have identical retained laws and full separation $2d$. Thus any common decoded state has maximum error at least $d$, and their midpoint

$$
W=u\Pi_E+v\Pi_O
\tag{122.4}
$$

attains that pair floor. For a source–recovery restriction, ignoring the count and preparing the midpoint of those two pure targets gives error $\sqrt{1-q}<d$, because $q^4<q$. Hence $d$ is the largest pairwise deficiency.

The midpoint rigidity is the one proved in the main volume Theorem 28.4. For completeness, let $K=|E\rangle\langle O|+|O\rangle\langle E|$, zero on $F$. Its expectations on the recovered targets are $+d,-d$. If a state $W'$ is within $d$ of both, the two norm tests force $\operatorname{Tr}KW'=0$ and saturation for both signed contrasts. For a saturated Hermitian contrast $H=H_+-H_-$ the nonnegative quantities $\operatorname{Tr}((I-K)H_+)$ and $\operatorname{Tr}((I+K)H_-)$ sum to zero. Thus its positive and negative parts are supported in the corresponding $\pm1$ eigenspaces of $K$. The contrasts, and therefore $W'$, are supported on $E,O$. In that qubit, trace distance is Bloch-vector Euclidean distance. The two radius-$d$ balls are tangent at (122.4), so $W'=W$.

Since $p_1(k)>0$ for every $k$, positivity and $\sum_kp_1(k)A_k=W$ force every preparation into $\operatorname{span}\{E,O\}$. Average the decoder under the unitary fixing $E,F$ and reversing the sign of $O$. It fixes the source target and exchanges the recovery targets, so convexity cannot increase the maximum error. We may therefore take

$$
A_k=f_k\Pi_E+(1-f_k)\Pi_O,\qquad 0\le f_k\le1.
$$

The recovered mixture is $W$ exactly when the constraint in (122.2) holds. The source mixture is $x\Pi_E+(1-x)\Pi_O$ with $x=\sum_kp_0(k)f_k$. Its difference from $\Pi_P$ has odd eigenvalue $1-x$ and an $E,F$ block of trace $x-1$ and determinant $-x(1-h)$, giving exactly $f(x)$. Also $0<h<1$ and

$$
f'(x)=-1+\frac{1+x-2h}{\sqrt{(1+x)^2-4hx}}<0,
$$

because the radicand minus $(1+x-2h)^2$ is $4h(1-h)>0$. Thus the least source error compatible with both recovered errors at most $d$ is $f(x_\nu(u))$. A maximizing test supplies the attaining decoder whenever (122.3) holds. Conversely rigidity forces that inequality. Attainment of (122.1) makes its failure strict excess over $d$. The two-way channels lift the construction to asymptotically attaining physical decoders. $\square$

**Proposition 122.2 (Exact lower-tail randomization).** For $\nu>0$, choose an integer $k\ge0$ with $P_1(K<k)\le u\le P_1(K\le k)$ for $P_1=\operatorname{Poi}((\nu+\lambda)/2)$. A maximizing test in (122.2) is

$$
f_l=1\ (l<k),\quad f_l=0\ (l>k),\quad
f_k=\frac{u-P_1(K<k)}{p_1(k)}.
\tag{122.5}
$$

At $\nu=0$, $x_0(u)=1$.

*Proof.* The likelihood ratio

$$
\frac{p_0(k)}{p_1(k)}=e^{\lambda/2}
 \left(\frac{\nu}{\nu+\lambda}\right)^k
$$

strictly decreases. Exchanging level from a larger count to a smaller one strictly increases the objective until the lower-tail rule is reached; equivalently subtract the cutoff likelihood times the level constraint to prove its optimality. At $\nu=0$, $p_0=\delta_0$, $p_1(0)=q<u$; setting $f_0=1$ and using the remaining level on positive counts is feasible. $\square$

## 123. Strict support-opening transition at fixed loss scale

**Theorem 123.1 (Continuity, strictness and all boundary cases).** At fixed $\lambda\in(0,\infty)$, $x_\nu(u)$ is continuous and strictly decreasing on $[0,\infty)$, with $x_0(u)=1$ and $x_\nu(u)\to u$ as $\nu\to\infty$. Consequently $f(x_\nu(u))$ strictly increases from $f(1)=2\sqrt{1-h}$ to $f(u)$, and the limiting pair floor is attained as follows:

- If $d<f(1)$, no $\nu\ge0$ attains it.
- If $d=f(1)$, only $\nu=0$ attains it.
- If $f(1)<d<f(u)$, a unique finite positive $\nu_*$ solves $f(x_{\nu_*}(u))=d$, and attainment holds exactly for $0\le\nu\le\nu_*$.
- If $d\ge f(u)$, every finite $\nu\ge0$ attains it.

*Proof.* Increasing $\nu$ adds independent Poisson noise to both laws, so it cannot increase the constrained testing maximum. For any $\nu>0$, $p_0$ has full support. An objective value one would force every $f_k=1$, contrary to the level $u<1$, proving strict decrease from zero. For $0<\nu_1<\nu_2$, pull back an optimal lower-tail test at $\nu_2$ through the added Poisson noise. It has finite cutoff, so the pulled-back value at count zero is strictly less than one. Every optimizer at $\nu_1$ must instead have $f_0=1$, by strict likelihood ordering and $u>q\ge p_{1,\nu_1}(0)$. Thus equality of the two optimal objectives is impossible.

The Poisson laws vary continuously in total variation. A test whose level has changed from $u$ to $u+\eta$ can be rescaled towards zero, or mixed with the constant test one when $\eta<0$, to restore level $u$. For small $\eta$ the objective changes by at most $|\eta|/\min(u,1-u)$. Apply this in both directions to optimal tests to obtain continuity, including at zero. Finally their Hellinger affinity is

$$
\sum_k\sqrt{p_0(k)p_1(k)}
 =\exp\left[-\frac12\left(\sqrt{(\nu+\lambda)/2}-\sqrt{\nu/2}\right)^2\right]\longrightarrow1.
$$

Hence their total variation tends to zero, so every level-$u$ objective tends to $u$. Strict monotonicity of $f$ and Theorem 122.1 now give all four cases, including equality boundaries. The parameter limit $\nu\to\infty$ here is taken after the fixed-$\nu$ experiment limit; this does not establish a simultaneous physical unbounded-$\nu$ limit. $\square$

## 124. Two exact thresholds in the original loss parameter

**Proposition 124.1 (Loss-scale classification).** Let $q_*$ be the unique root in $(0,1)$ of

$$
4(1-q_*)=(1+q_*)(1+q_*^2)^2,
\tag{124.1}
$$

the unperturbed threshold of the main volume Theorem 28.4. There is a second unique $q_{\rm all}\in(q_*,1)$ satisfying

$$
q_{\rm all}^2+3-\frac4{1+q_{\rm all}}=\sqrt{1-q_{\rm all}^4}.
\tag{124.2}
$$

For $q\ge q_*$ define

$$
x_* =\frac{d(2-d)}{2d-4(1-h)}.
\tag{124.3}
$$

Its denominator is positive, and (122.3) is exactly $x_\nu(u)\ge x_*$. For $q<q_*$ no finite $\nu$ attains the limiting floor; for $q=q_*$ only $\nu=0$ does; for $q_*<q<q_{\rm all}$ attainment is precisely $0\le\nu\le\nu_*$, where the unique positive solution is $x_{\nu_*}(u)=x_*$ evaluated by (122.5); for $q\ge q_{\rm all}$ every finite $\nu$ attains it. These are thresholds in the prescribed ordinary loss through $q=e^{-\lambda/2}$.

*Proof.* The inequality $f(x)\le d$ first requires $x\ge1-d$; squaring its nonnegative right side then gives

$$
[2d-4(1-h)]x\ge d(2-d).
\tag{124.4}
$$

For $q\ge q_*$, Theorem 28.4 gives $d\ge2\sqrt{1-h}>2(1-h)$, so the coefficient is positive. Also (124.3) gives $x_*\ge1-d/2\ge1-d$, so no further condition is lost. At $q=q_*$, $x_*=1$. The unique root in (124.1) follows because its left side strictly decreases from four to zero and its right side strictly increases from one to eight.

Since $d>v$, squaring $f(u)\le d$ is valid and gives $q\ge u^2+dv/2$. Substitute $u=(1+q^2)/2$, $v=(1-q^2)/2$ and factor $1-q>0$ to obtain

$$
f(u)\le d\quad\Longleftrightarrow\quad
q^2+3-\frac4{1+q}\ge\sqrt{1-q^4}.
\tag{124.5}
$$

The left side strictly increases from $-1$ to $2$ on $[0,1]$, while the right side strictly decreases from one to zero. There is exactly one crossing. At $q=q_*$, $u<1$ and strict decrease of $f$ give $f(u)>f(1)=d$, so the crossing is strictly above $q_*$. Theorem 123.1 completes the classification. $\square$

## 125. Sources, independent review and remaining ternary scope

The repo-derived ordinary proof is *Exact collective experiment and ternary recovery threshold when the support opens* (2 December 2026), preserved byte for byte as [proof.txt](../petz-ternary-poisson-support-next/proof.txt), SHA-256 `bf661bbcdd1ef0e4dd2c7a6c7352864239d4c8c476bb120b825bd35a52c63575`. The supplied independent read-only mathematical review is [audit.txt](../petz-ternary-poisson-support-next/audit.txt), SHA-256 `529b607e4de77196d3d9baf0f977c0990bbfac1c80cc722037a8695cc2bcdd12`. It approves the two-way quantum and count comparisons, rigidity, exact criterion and strict transition, and requests the fixed-parameter and limiting-attainment qualifications used here. It also reports separate finite linear-program checks and a numerical threshold at $\lambda=1.2$; those reports are review provenance, not additional formal verification. The exact algebraic loss-threshold supplement is preserved as [threshold-in-loss.txt](../petz-ternary-poisson-support-next/threshold-in-loss.txt), SHA-256 `95a8fce85829b2e429ec2b8343c4bdd6a19d8f945746348e35536e5b415b3019`; its calculation is proved explicitly in §124 and is not represented as independently reviewed by the earlier audit.

The pinned predecessor is *Ordinary Petz recovery under marginal-preserving noise and boundary testing*, Theory commit `d38506c66bd9024c652d56d80fed87c0929cc068`: [Theorem 28.4, actual three-label experiment and pure-endpoint threshold](https://github.com/the-omega-institute/trureturing-source-theories/blob/d38506c66bd9024c652d56d80fed87c0929cc068/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md#L3839) and [§17, spin/highest-weight mechanism](https://github.com/the-omega-institute/trureturing-source-theories/blob/d38506c66bd9024c652d56d80fed87c0929cc068/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md#L1883). Its §28 records the original proof and independent review attribution, which remain unchanged. The present extension establishes the positive-$\nu$ retained count experiment, its exact Poisson criterion and the strict transition; the $\nu=0$ threshold belongs to Theorem 28.4. The direct reference calculation uses ordinary Petz recovery, and the binary risk formula uses Holevo–Helstrom as cited there.

This is a mathematical source publication. Lean formalization and freezing remain outstanding. Exact finite-$N$ physical floor attainment, the optimal ternary value above $d$, a simulator uniform over unknown $\lambda,\nu$, and a simultaneous physical unbounded-$\nu$ limit are not established. The unrestricted ordinary finite-loss assertion $C(2)=6$ remains open. No endpoint-rate assertions are included in this append.

## 追加锚（本行以下为增补区）

## 126. Continuation II: continuous unknown support with the full spin record

The linked [Continuation II, §§127–139](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_II.md#127-scope-and-fixed-parameter-conventions) develops the continuous unknown-support problem for the same physical ternary ordinary Petz family. It proves exact even-order variational coefficients on strictly feasible signed-jet faces, an all-decoder large-output-count Chebyshev obstruction, fixed-$q$ growing-base power indices of order $\sqrt m$, and explicit sharp quadratic, quartic and sextic examples. The actual source component, interchanged faithful references, full spin record and additive finite-copy comparison are retained. This navigation append does not revise §§38–125 or settle the unrestricted $C(2)=6$ conjecture.

## 追加锚（本行以下为增补区）
