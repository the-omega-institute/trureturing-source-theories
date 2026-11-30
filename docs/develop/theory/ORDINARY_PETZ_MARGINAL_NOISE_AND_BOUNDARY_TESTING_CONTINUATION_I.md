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
