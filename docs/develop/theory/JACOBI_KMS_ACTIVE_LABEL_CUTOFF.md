# Compound testing and modular regulation on a connected Jacobi KMS collar

Two literal Gibbs labels and two ordinary Petz recovered labels on the first two sites of a connected Jacobi half-line give a compound testing problem with a joint Gaussian crossing. All labels use one reference KMS state, one erased site and one bulk interaction. The cutoff converse allows collective effects on the full two-site Fock tensor power, including when the actual cut labels are noncommuting. The same experiment has an upper moderate-deviation gap between the joint test and its binary tests. A positive one-copy modular shift also gives a strict evaluated loss for one common scalar threshold, while separate coordinate calibrations attain the unregulated coefficient.

## 1. Notation and provenance

This companion uses the Theory volume and intake conventions for theorem numbering, source attribution and the append anchor. The authored calculation, numerical replay and independent mathematical review are separate local inputs. The review checked the physical construction, both cutoff scales, the threshold costs and the labelled transport, and corrected the identification of the noncommuting inverse moment. The manuscript incorporates that correction and reproduces the mathematical arguments. Its verification consists of ordinary proofs, the recorded independent audit and the finite replay reported in §10. [Proof](../jacobi-active-label-cutoff-20261201/proof.txt) · [Replay](../jacobi-active-label-cutoff-20261201/replay.py) · [Audit](../jacobi-active-label-cutoff-audit-20261201/audit.txt)

Use natural logarithms. Write $\operatorname{tr}$ for the one-particle trace, $\operatorname{Tr}$ for the Fock trace and $\|\cdot\|_2$ for the Hilbert–Schmidt norm. The cutoff index is $N=N_m\ge4$ with $N_m\to\infty$ as the independent copy count $m\to\infty$. The uncut experiment is included by taking exact half-line labels throughout. We use $o(\cdot)$ for these limits, with all one-copy estimates uniform on a compact neighborhood of the limiting collar targets.

## 2. The common KMS reference and the two physical inputs

**Proposition 2.1 (Connected realization with ordinary Petz).** On $\ell^2(\mathbb N)$ let $H_0$ have zero diagonal, hopping $t>0$ on every bond except $(4,5)$, and hopping $s>0$ on $(4,5)$. At inverse temperature $\beta=1$ let $E$ include the retained subspace starting at site 2, and let $O$ include the first two physical sites. The perturbation $W$ consists of four onsite fields and changes to the first two bonds. For sufficiently small $t>0$ followed by sufficiently small $s>0$, the map from $W$ to the two real symmetric observed symbols of the Gibbs input and its ordinary Petz recovery is an analytic local diffeomorphism at $W=0$. The actual input Hamiltonians can all have positive bonds. The reference and each realized observed symbol can all have nonzero hopping covariance in the site basis.

Put $f(z)=(1+e^z)^{-1}$ and $g(z)=\sqrt{z(1-z)}$. The symbols and the observation map are

$$
\begin{aligned}
D&=f(H_0), & C(W)&=f(H_0+W), & B&=E^*DE,\\
A&=g(D)E g(B)^{-1},&
R(W)&=D+A E^*(C(W)-D)E A^*,&
\mathcal F(W)&=(O^*C(W)O,O^*R(W)O).
\end{aligned}                                                     \tag{1}
$$

At a finite cut delete the common bond $(N,N+1)$ in every Hamiltonian. Use (1) with the cut reference $D_N$ and $B_N=E^*D_NE$ to obtain the actual cut labels. The decoupled common tail can equivalently be discarded. All observed densities have a uniform positive lower eigenvalue bound.

*Proof.* For a finite gapped symbol $K$ let $J_K=K(I-K)^{-1}$ and $\rho_K=\det(I-K)\Gamma(J_K)$, with $\Gamma$ the direct sum of exterior powers. Restriction to retained modes compresses $K$ by the Wick rule. With the retained modes first in the Fock ordering, the ordinary Petz sandwich on a retained density $\tau$ is

$$
\rho_D^{1/2}\big[(\rho_B^{-1/2}\tau\rho_B^{-1/2})\otimes I_{\rm erased}\big]\rho_D^{1/2}.
$$

Its trace is one by partial trace. For $T_0=E^*CE$, multiplicativity on exterior powers gives the odds $J_D^{1/2}[I+E(M-I)E^*]J_D^{1/2}$, where $M=J_B^{-1/2}J_{T_0}J_B^{-1/2}$. The inverse of identity plus these odds equals $I-D-g(D)E U E^*g(D)$ for $U=(M-I)(I+B(M-I))^{-1}$, by multiplication. Invertibility follows from $I-B+B^{1/2}MB^{1/2}>0$. The same identity on the retained space gives $T_0-B=g(B)U g(B)$. This proves (1) and supplies uniform upper and lower bounds on the recovered odds from those on $J_D,J_B,J_{T_0}$. Compression and the finite two-mode Fock formula give the density gap. The finite covariance rule is the number-preserving erasure case of the Gaussian Petz formula. [Swingle and Wang, Eq. (7) and §III](https://arxiv.org/html/1811.04956v3#S1.E7)

For the half-line, strong convergence of the one-particle functions in (1) and their adjoints gives convergence of Wick expectations. The finite recovery adjoints on gauge-invariant local observables have the quasi-free rule with linear part $A^*$ on fields and contraction matrix $D-ABA^*$. Its finite sums on monomials converge in CAR norm, since field operators depend continuously on their one-particle vectors. The finite KMS adjoint identity tests a full observable $a$ against a retained polynomial $b$ by pairing the recovery adjoint of $a$ with $\sigma^{\rm ret}_{-i/2}(b)$ at the retained reference, and pairing $a$ with $\sigma_{-i/2}(\iota(b))$ at the full reference, where $\iota$ is inclusion. The modular analytic continuations converge in CAR norm on these polynomials by strong convergence of the uniformly bounded one-particle log odds and their exponentials. The transformed field vectors span a dense space because the one-particle exponentials are bounded and invertible. Thus the limiting pairing identifies the ordinary normal KMS adjoint by faithfulness. The collar perturbation has trace-class covariance difference by the contour resolvent identity. The common covariance gap makes both square-root differences Hilbert–Schmidt, which gives normality of the perturbed quasi-free states in the reference representations by the Powers–Størmer criterion. Gauge invariance extends the identification of the recovered state to all local observables. [Half-line KMS adjoint proof, §§1–2](../jacobi-petz-fixed-infinite-volume.txt)

For invertibility, use $s=0$ to compute the derivative on the four-site prefix. Let $J$ be its path adjacency, $J_{\rm ret}$ the adjacency on sites $2,3,4$, and $P_2$ the projection onto site 2 there. Alternating signs on the sites give $f(-H)=I-f(H)$ and $g(1-z)=g(z)$, so the onsite and bond directions give separate diagonal and off-diagonal blocks of $D\mathcal F(0)$. Write $X=Df(tJ)[W]$. Expanding $g(f(tJ))=(2\cosh(tJ/2))^{-1}$ and $g(E^*f(tJ)E)^{-1}$ gives the first two rows of $A$ on the retained prefix as $A_{13} e_3^*$ and $A_{22}e_2^*+A_{24}e_4^*$, where

$$
A_{13}=-t^2/8+O(t^4),\qquad
A_{22}=1-t^2/8+O(t^4),\qquad
A_{24}=-5t^4/384+O(t^6).
$$

For the last coefficient, the retained difference $E^*g(D)E-g(B)$ has order-$t^2$ term $-P_2/16$ and order-$t^4$ term $(J_{\rm ret}^2P_2+P_2J_{\rm ret}^2-3J_{\rm ret}P_2J_{\rm ret}+5P_2)/768$. Multiply by $g(B)^{-1}=2I+t^2J_{\rm ret}^2/4+O(t^4)$. On onsite directions $X=-W/4+t^2(J^2W+JWJ+WJ^2)/48+O(t^4\|W\|)$, so $X_{24}=t^2(w_2+w_3+w_4)/48+O(t^4\|W\|)$. The four outputs are $X_{11},X_{22},A_{13}^2X_{33}$ and $A_{22}^2X_{22}+2A_{22}A_{24}X_{24}+A_{24}^2X_{44}$. Subtract $A_{22}^2$ times the second from the fourth and divide the third and fourth rows by $t^4,t^6$. The leading diagonal is $(-1/4,-1/4,-1/256,-5/9216)$ and the rescaled matrix is triangular. On bond directions the leading outputs, with the second divided by $t^2$, are $(-b_1/4,b_2/32)$. The determinants before rescaling have leading terms $5t^{10}/37748736$ and $-t^2/128$. Analyticity by common contours and continuity in $s$ give invertibility at small positive $s$. The reference $(1,2)$ covariance starts at $-t/4+O(t^3)$ at $s=0$. Shrinking the inverse neighborhood preserves this nonzero covariance and the positive hopping. A gauge-invariant product on the two physical sites has zero expectation for $a_1^*a_2$, so these observed states are nonproduct in the physical sites. [Original connected collar construction, §2](../jacobi-composite-label-tie-window/proof.txt)

**Proposition 2.2 (Realizing the moving tie and its joint readout).** In the physical orbitals $u_\pm=(e_1\pm e_2)/\sqrt{2}$, write $K(p)$ for the symbol with diagonal $p=(p_+,p_-)$, where $p_- = 1-p_+$ and $p_+<1/2$ is sufficiently near the reference occupation. Choose it distinct from the reference occupation. On the four occupation outcomes $X=(X_+,X_-)$ let $P$ be the independent bit law with means $p$. Put $\theta=\operatorname{logit}(p)$ componentwise, $\psi(\theta)=\sum_\ell\log(1+e^{\theta_\ell})$, $v_1=(1,0)$ and $v_2=(1,1)$. Let $q_j(x)$ have logits $\theta+xv_j$, and $Q_j(x)$ its occupation law. The one-copy log-ratio and its center are

$$
\begin{aligned}
\ell_j(x;X)&=\psi(\theta+xv_j)-\psi(\theta)-xv_j\cdot X,\\
I_j(x)&=D(P\|Q_j(x))=\psi(\theta+xv_j)-\psi(\theta)-xv_j\cdot p,\\
I_j'(x)&=v_j\cdot(q_j(x)-p)>0\quad(x>0),\\
\ell_j(x;X)-I_j(x)&=-xv_j\cdot(X-p).
\end{aligned}                                                     \tag{2}
$$

Fix a sufficiently small $a>0$ and the positive $b$ satisfying $I_1(a)=I_2(b)=I>0$. For any $\xi_{j,m}\to0$ there are unique $x_{j,m}$ near $a_1=a$, $a_2=b$ with $I_j(x_{j,m})=I+\xi_{j,m}$. The literal Hamiltonians are $H_0+W_j$, with $W_j=\mathcal F^{-1}(K(p),K(q_j(x_{j,m})))$. They realize the common uncut Gibbs null and the two distinct recovered alternatives exactly.

*Proof.* Particle-hole symmetry gives equal reference site diagonals $1/2$, so the orbitals diagonalize the observed reference. Its nonzero negative hopping covariance puts the symmetric occupation below $1/2$. The exponential family on the two occupations gives (2). Both $I_j$ start at zero and have positive second derivative at zero. Strict increase for positive $x$ then gives the tie and the moving roots. All pairs fit in the open inverse neighborhood by choosing $p,a,b$ close enough to their reference values. A single joint measurement of the two orbital occupations gives both scores on one outcome. At the limiting tie the centered scores are $-a(X_+-p_+)$ and $-b((X_+-p_+)+(X_--p_-))$. With $V_\ell=p_\ell(1-p_\ell)$ the covariance is

$$
\Sigma=\begin{pmatrix}
a^2V_+&abV_+\\ abV_+&b^2(V_++V_-)
\end{pmatrix},\qquad
\det\Sigma=a^2b^2V_+V_->0,\qquad
\varrho=\frac{\Sigma_{12}}{\sigma_1\sigma_2}=\frac1{\sqrt2},\quad
\sigma_j=\sqrt{\Sigma_{jj}}.                                      \tag{3}
$$

## 3. The finite-copy collective bounds

For each cut let $K_{i,N}$ and $L_{j,N}$ be the Gibbs and recovered observed symbols from (1), with densities $\rho_i$ and $\sigma^{\rm alt}_j$. Indices $i,j$ run from 1 to 2. Let $p_i,q_j^{\rm diag}$ be their diagonal matrices in the fixed orbital occupation basis, and $P_i,Q_j$ their diagonal laws. Use $\kappa_m$ for the largest operator norm of any of the four zero-diagonal parts. The choice of any equivalent one-copy matrix norm leaves all scale conditions unchanged. With row index $m$ suppressed, put

$$
\begin{aligned}
\ell_{ij}(w)&=\log(P_i(w)/Q_j(w)), & \mu_{ij}&=D(P_i\|Q_j),\\
L_{ij}(w^m)&=\sum_{\nu=1}^{m}\ell_{ij}(w_\nu),&
X_i(w^m)&=\min_j L_{ij}(w^m),&
d_{ij,m}&=\sqrt m(\mu_{ij}-I).
\end{aligned}
$$

An effect $T$ accepts the null on the full observed $m$-copy Fock matrix algebra. Define $\alpha(T)=\max_i(1-\operatorname{Tr}T\rho_i^{\otimes m})$ and $\beta(T)=\max_j\operatorname{Tr}T(\sigma^{\rm alt}_j)^{\otimes m}$. Each adversary chooses one label for the entire row. The risks are unchanged by convexifying the whole-row powers, by linearity. Let $\pi_m(A)=\min_{\beta(T)\le e^{-A}}\alpha(T)$ and $H_m^{\rm cut}(\epsilon)=-\log\min_{\alpha(T)\le\epsilon}\beta(T)$. Compactness gives the minima. In particular $H_m^{\rm cut}(\epsilon)\ge A$ if and only if $\pi_m(A)\le\epsilon$.

**Theorem 3.1 (Collective converse and common-threshold direct bound).** For every real $A$ and $g>0$, a uniform constant $C$ gives

$$
\max_i P_i^{\otimes m}\{X_i\le A-g\}-C e^{-g/8+C m\kappa_m^2}
\ \le\ \pi_m(A)\ \le\
\max_i P_i^{\otimes m}\{X_i<A+\log2\}.                           \tag{4}
$$

For diagonal labels the lower error can be taken as $2e^{-g}$.

*Proof.* The occupation projection accepting on $\bigcup_i\{X_i\ge A+\log2\}$ accepts at least the indicated $i$ pattern under each null $i$. For any $j$, change of measure gives $Q_j^{\otimes m}$ mass at most $e^{-A}/2$ per pattern, which bounds the actual alternative cost. In the diagonal case an arbitrary effect has the same risks as its diagonal. Its accepted $P_i^{\otimes m}$ mass where $L_{ij}\le A-g$ is at most $e^{A-g}$ times its cost under $Q_j^{\otimes m}$. Sum over the two coordinates.

For the collective bound take any feasible $T$. For $E_0\ge0$, $S>0$ and $Y=Y^*$, Hilbert–Schmidt Cauchy–Schwarz gives $|\operatorname{Tr}E_0Y|^2\le(\operatorname{Tr}E_0S)\operatorname{Tr}(E_0YS^{-1}Y)$. If $E_0\le I$, the second trace is at most $\operatorname{Tr}YS^{-1}Y$. The first-order term of the inverse expansion about $q_j^{\rm diag}$ has zero diagonal, giving $( (\sigma^{\rm alt}_j)^{-1})_{ww}\le (1+C\kappa_m^2)/Q_j(w)$ on the gap. Expanding the null around $p_i$ gives $\operatorname{Tr}\rho_i p_i^{-1}\rho_i\le1+C\kappa_m^2$, because both linear terms have zero trace.

Fix $i$. Let $B_j$ project onto words with $L_{ij}\le A-g$. Apply the inequality with $E_0=T$, $S=(\sigma^{\rm alt}_j)^{\otimes m}$ and $Y=B_jp_i^{\otimes m}B_j$. On this diagonal support $\sum P_i^{\otimes m}(w)^2/Q_j^{\otimes m}(w)\le e^{A-g}$. The tensor inverse-diagonal estimate then gives $\operatorname{Tr}T B_jp_i^{\otimes m} B_j\le e^{-g/2+C m\kappa_m^2}$. For the projection $B$ onto the union, sum these two diagonal bounds. Apply the same trace inequality with $E_0=BTB$, $S=p_i^{\otimes m}$ and $Y=\rho_i^{\otimes m}$. Tensorizing the null trace bound yields $v=\operatorname{Tr}T B\rho_i^{\otimes m}B\le\sqrt{2}e^{-g/4+C m\kappa_m^2}$. The complementary block contributes at most $1-P_i^{\otimes m}(B)$ to null acceptance. The absolute sum of the cross terms is at most $2\sqrt v$ by Cauchy–Schwarz on the two blocks with the positive effect $T$. Since $v\le 1$, the sum of $v$ and this bound is at most $3\sqrt v$. Maximize over $i$ to obtain (4).

## 4. The hard volume cutoff and active labels

For $Z\sim N(0,\Sigma)$ and an extended-real array $d$, write $F_d(x)=\max_i\Pr\{\min_j(Z_j+d_{ij})<x\}$. A row with a $-\infty$ entry contributes one, and a row of all $+\infty$ entries contributes zero. Every other row gives a continuous strictly increasing CDF on $\mathbb R$, by the full Gaussian support. For a row with a finite crossing write $x_\epsilon(d_i)$ for its unique solution of the survival equation $\Pr(Z_j+d_{ij}\ge x\ \text{for all }j)=1-\epsilon$. Use crossings $-\infty,+\infty$ for the constant one and zero cases.

**Theorem 4.1 (Hard-cutoff iff).** Suppose $\kappa_m^2=o(m^{-1/2})$. For every real $x$,

$$
\pi_m(mI+\sqrt m\,x)=F_{d_m}(x)+o(1).                            \tag{5}
$$

For $0<\epsilon<1$ and every finite $x_*$,

$$
H_m^{\rm cut}(\epsilon)=mI+\sqrt m\,x_*+o(\sqrt m)
\quad\Longleftrightarrow\quad F_{d_m}(x_*)\longrightarrow\epsilon. \tag{6}
$$

The corresponding one-sided attainment criterion, with $\liminf_m (H_m^{\rm cut}(\epsilon)-mI)/\sqrt m\ge x_*$, is $\limsup_m F_{d_m}(x_*)\le\epsilon$. If $d_m$ has a finite limit $d$, the coefficient is $\min_i x_\epsilon(d_i)$. In the uncut experiment with $\sqrt m\,\xi_{j,m}\to h_j$ it is $x_\epsilon(h)$.

*Proof.* The one-copy scores are uniformly bounded by the density gap. Under each $P_i$, their centered covariance converges to (3), since the four measured masses and the log-ratios converge to those of the uncut limits. Taylor expansion of the centered characteristic function at frequency $\lambda/\sqrt m$ gives the joint Gaussian limit because the quadratic term tends to $-\lambda^\mathsf T\Sigma\lambda/2$ in the log characteristic function of the sum and the bounded third-order remainder is $O_\lambda(m^{-1/2})$. Take $g$ in (4) with $(1+m\kappa_m^2)/g\to0$ and $g/\sqrt m\to0$. On any subsequence extract a further one with all $d_{ij,m}$ converging in the compact extended line. Tightness discards $+\infty$ coordinates and makes a $-\infty$ coordinate cross with probability tending to one. Finite coordinates have Gaussian boundary probability zero. This gives the same limits for both bounds and $F_{d_m}(x)$, proving (5).

If $F_{d_m}(x_*)\to\epsilon$, each extended limit has a strict crossing there. At $x_*-\eta$ and $x_*+\eta$ its values bracket $\epsilon$ strictly for every $\eta>0$. Subsequence compactness makes these inequalities eventual for $\pi_m$ at the two thresholds, proving the exponent expansion. Conversely the expansion forces $F_d(x_*-\eta)\le\epsilon\le F_d(x_*+\eta)$ for every extended limit $d$. Continuity gives $F_d(x_*)=\epsilon$. For one-sided attainment, every limit satisfying $F_d(x_*)\le\epsilon$ gives $F_d(x)<\epsilon$ for $x<x_*$, including when $F_d=0$. Compactness and (5) give feasibility eventually at each such threshold. The direct thresholds in (4) can use margins tending sufficiently slowly to zero. If some $F_d(x_*)>\epsilon$, continuity gives an $x<x_*$ with $F_d(x)>\epsilon$, and the collective bound excludes the proposed $\liminf$.

**Proposition 4.2 (Activity, derivatives and physical switching).** For a limiting array with finite compound crossing, call a null row binding if it attains the minimum row crossing. Exactly the finite alternative offsets in a binding row influence that row crossing. Deleting an alternative strictly increases the compound crossing if and only if its offset is finite in every binding row. Both finite alternatives influence the common uncut row and its crossing is strictly below each binary coefficient $h_j+\sigma_j\Phi^{-1}(\epsilon)$, where $\Phi$ is the standard normal CDF.

For finite offsets, set $x=x_\epsilon(d_i)$, $s_j=(x-d_{ij})/\sigma_j$ and

$$
w_{ij}=\frac{\phi(s_j)}{\sigma_j}
       \left[1-\Phi\!\left(\frac{s_k-\varrho s_j}{\sqrt{1-\varrho^2}}\right)\right],
\quad k\ne j,\qquad
\partial_{d_{ij}}x_\epsilon(d_i)=\frac{w_{ij}}{w_{i1}+w_{i2}},       \tag{7}
$$

where $\phi$ is the standard normal density. On a differentiable finite-drift path, the right derivative of the compound crossing is the minimum of the row derivatives over binding rows. Its left derivative is their maximum. For a row with a single finite coordinate its derivative with respect to that offset is one.

*Proof.* At any real threshold, increasing a finite offset removes a rectangle of positive Gaussian probability from the row's rejection event. Indeed that coordinate can lie strictly between its old and new boundaries while the other coordinate lies strictly above its own boundary. The same argument allows an increase to $+\infty$, including deletion of the last finite coordinate. Every other row crossing is weakly increasing in this change. A binding row where the offset is already infinite still attains the original value, and if all binding rows strictly increase then the finite list has a strict gap at the original minimum. At either binary crossing the unused finite coordinate rejects on an open rectangle of positive probability, proving the strict binary gaps. Differentiating the two Gaussian boundaries gives the positive weights in (7). In the local expansion of a finite minimum, rows with a strict gap can be dropped by continuity. The minimum of linear increments then gives the stated derivatives. Equality or reversal of the two alternative offsets leaves (7) regular. A limiting $-\infty$ entry forces the compound correction to $-\infty$ on its subsequence, by (5) at every finite threshold.

For an explicit alternating experiment let $r_m>0$ tend to zero with $\sqrt m\,r_m\to\infty$. On even rows take $j=1$, on odd rows $j=2$, and set $\xi_{j,m}=-\sigma_j\Phi^{-1}(\epsilon)/\sqrt m$, $\xi_{k,m}=r_m$ for $k\ne j$. The inverse in §2 realizes these means with the same reference and collar. A common cut with $\sqrt m B_m\to0$, with $B_m$ defined in §5, changes the normalized centering by $o(1)$. On each parity the surviving one-coordinate crossing is zero and the other offset tends to $+\infty$. The full sequence has compound coefficient zero by (6), and the singleton active alternative changes with parity. Keeping only one fixed alternative gives a normalized correction tending to $+\infty$ on the parity where that alternative was inactive.


## 5. Literal pair derivatives and centering

**Proposition 5.1 (Derivatives along the physical collar and cut).** Write $h_0(z)=z\log z+(1-z)\log(1-z)$ and $l=h_0'=\operatorname{logit}$. For any two gapped observed symbols $K,L$, the Umegaki center $U(K,L)=D(\rho_K\|\rho_L)$ and its derivative along a differentiable physical path are

$$
\begin{aligned}
U(K,L)&=\operatorname{tr}[h_0(K)-h_0(L)-l(L)(K-L)],\\
\dot U(K,L)&=\operatorname{tr}[(l(K)-l(L))\dot K]
           +\operatorname{tr}[(L-K)Dl(L)[\dot L]] .
\end{aligned}                                                     \tag{8}
$$

At the commuting uncut pair $(K(p),K(q_j(x_{j,m})))$, the derivative reads, in the orbital basis,

$$
\dot U_{ij}=-x_{j,m}\, v_j\cdot\operatorname{diag}_{\rm orb}\dot K_i
 +\sum_{\ell=\pm}\frac{q_{j\ell}-p_\ell}{q_{j\ell}(1-q_{j\ell})}
                       (\dot L_j)_{\ell\ell}.                   \tag{9}
$$

For a change in $x_l$ at fixed reference, the uncut $\partial_{x_l}U_{ij}$ is $\mathbf 1_{\{j=l\}} I_j'(x_j)$ and the centered uncut score derivative is $-\mathbf 1_{\{j=l\}}v_j\cdot(X-p)$. At a cut, the literal derivative includes a null contribution when $i=l$ and a recovered contribution when $j=l$. Their sum converges uniformly to the uncut derivative on compact parameter neighborhoods, as does the derivative of the measured center. In particular the actual own-pair derivative is positive near each tied parameter at sufficiently large $N$.

*Proof.* The Fock log is $\log\rho_K=\operatorname{tr}\log(I-K)+d\Gamma(l(K))$, where $d\Gamma$ is the one-particle operator summed over the particles. The expectation of $d\Gamma(V)$ is $\operatorname{tr}KV$. This gives the center formula. Differentiating the traces and using cyclicity cancels the terms containing $l(L)\dot L$ and yields (8). At the diagonal uncut base the diagonal entries of $Dl(L)[\dot L]$ are $l'(q_{j\ell})\dot L_{\ell\ell}$. This proves (9). The centered uncut derivative also follows directly from (2). More generally for the measured cut laws, at each outcome $w$ differentiate the exact centered score by

$$
\dot\ell_{ij}(w)=\frac{\dot P_i(w)}{P_i(w)}-\frac{\dot Q_j(w)}{Q_j(w)},\qquad
\frac{d}{dz}(\ell_{ij}-\mu_{ij})(w)
 =\dot\ell_{ij}(w)-\mathbb E_{P_i}\dot\ell_{ij}
   -\sum_y\dot P_i(y)(\ell_{ij}(y)-\mu_{ij}).
$$

Here $\dot P_i,\dot Q_j$ are the diagonal entries of the differentiated Fock densities. The last term differentiates the law used to center the score.

The inverse map gives $\partial_{x_l}W_l=(D\mathcal F(W_l))^{-1}(0,\partial_{x_l}K(q_l))$. Along this path the reference and $A$ are fixed. At finite $N$, $\partial_{x_l}C_{l,N}=Df(H_{0,N}+W_l)[\partial_{x_l}W_l]$ and $\partial_{x_l}R_{l,N}=A_NE^*(\partial_{x_l}C_{l,N})EA_N^*$. The two compressions enter (8) whenever their indices match. At the uncut pair $\dot K_i=0$ and $(\partial_{x_l}L_j)_{\ell\ell}=\mathbf 1_{\{j=l\}}v_{j\ell}q_{j\ell}(1-q_{j\ell})$. Equation (9) gives the claimed uncut mean derivative.

For an exact bond-deletion derivative, give the shared $(N,N+1)$ bond a factor $z\in[0,1]$. Its derivative in every Hamiltonian is $b_N(|N\rangle\langle N+1|+|N+1\rangle\langle N|)$ with $b_N$ the uncut hopping on that bond. For each holomorphic scalar function $k$ use

$$
Dk(M)[V]=\frac{1}{2\pi i}\oint k(w)(w-M)^{-1}V(w-M)^{-1}\,dw.    \tag{10}
$$

Apply (10) to $f$ for $\dot C_i,\dot D$, then set $\dot B=E^*\dot D E$ and

$$
\begin{aligned}
\dot A&=Dg(D)[\dot D] E g(B)^{-1}+g(D)E D(1/g)(B)[\dot B],\\
Y_j&=E^*(C_j-D)E,\\
\dot R_j&=\dot D+\dot A Y_jA^*+A E^*(\dot C_j-\dot D)EA^*+A Y_j\dot A^*.
\end{aligned}
$$

The observed derivatives are $O^*\dot C_iO$ and $O^*\dot R_jO$. Integrating (8) from $z=1$ to $z=0$ gives the exact pairwise change, allowing either term in (9) to vanish or cancel. The compact bounds on Hamiltonians and recovered odds justify uniform contours.

For uniform convergence of the derivatives use the exponential one-copy bound (11) below on a slightly larger compact parameter neighborhood. The means are smooth on the gap and (10) and the smooth inverse give uniform second derivative bounds. For a scalar difference of sup norm $E_N$ and bounded second derivative, the difference quotient at increment $\sqrt{E_N}$ gives a first derivative bound $O(\sqrt{E_N})$ on the smaller neighborhood. Apply it in each coordinate.

**Proposition 5.2 (Cutoff drift in actual data).** Define the maximum over the five observed symbol errors at row $m$ by

$$
B_m=\max\left\{\|K_{i,N}-K(p)\|_2,\ 
\|L_{j,N}-K(q_j(x_{j,m}))\|_2,\ 
\|O^*(D_N-D)O\|_2:\ i,j=1,2\right\}.
$$

There are uniform $C,c>0$ with

$$
B_m\le C e^{-c(N_m-4)},\qquad \kappa_m\le C B_m.                 \tag{11}
$$

The exact means $\mu_{ij}$ in (5)–(6) can be replaced by the pairwise $U(K_{i,N},L_{j,N})$ under the coherence assumption of Theorem 4.1. If $\sqrt m B_m^2\to0$, they can also be replaced by $I+\xi_{j,m}$ plus (9) evaluated on the literal differences $K_{i,N}-K(p)$ and $L_{j,N}-K(q_j(x_{j,m}))$, at the actual row parameters.

*Proof.* The weighted Jacobi resolvent estimate follows by conjugating with a bounded clipped exponential weight about site 4. The banded Hamiltonian changes under this conjugation by $O(c)$ in norm, so its resolvents on common contours have uniform weighted bounds. Insert the rank-two changed bond in the resolvent identity and propagate from the collar or the observed sites to that bond. This yields exponential local changes in $C_i,D$ and exponential trace-norm changes in the collar-supported resolvent expansion of $C_i-D$. The same weighted contour argument on the gapped covariance intervals gives exponential one-sided differences for $g(D)$ and $g(B)^{-1}$ against the inverse collar weight. Expanding $A_NY_{j,N}A_N^*-AY_jA^*$ one factor at a time gives the local recovered estimate, using the two-sided weighted trace bound on $Y_{j,N}$ and $Y_j$. These are uniform estimates for the common finite reference. The smooth Fock map gives the $\kappa_m$ bound since the uncut labels are diagonal in the readout basis. [Weighted resolvent and physical recovery estimates, §§1–3](../jacobi-petz-thermodynamic-cutoff-rate.txt)

For any smooth scalar function of two faithful densities invariant under simultaneous conjugation by diagonal unitaries, its first derivative at a diagonal pair in two zero-diagonal directions is zero. Average the directions over the diagonal phases and use linearity of the derivative. Uniformly bounded second derivatives on the common gap then give $O(\kappa_m^2)$ errors in the comparison of the actual and diagonal quantities. This applies to $U$ by the Fock log or matrix logarithm. Taylor expansion of (8) at the moving uncut base adds the remainder $O(B_m^2)$. Since the scaled error is $o(1)$ in each asserted replacement, the extended-limit argument for (5)–(6) applies with those centers.

## 6. Exact labelled identity transport

**Theorem 6.1 (Five-label identity criterion and reference obstruction).** For the two Gibbs, two recovered and one reference label, let $\tau_{\lambda,N}$ and $\tau_\lambda$ be the cut and uncut observed densities at the same row parameters. On the fixed two-site carrier,

$$
\max_\lambda\sup_{0\le T\le I}
\left|\operatorname{Tr}T(\tau_{\lambda,N}^{\otimes m}-\tau_\lambda^{\otimes m})\right|
 \longrightarrow 0
 \quad\Longleftrightarrow\quad \sqrt m\, B_m\longrightarrow0.     \tag{12}
$$

This is also the criterion for uniform identity transport of all decision rules, losses in $[0,1]$ and priors on the label list. If $\sqrt m B_m\to\infty$, the maximum in (12) tends to one. If (12) holds and $\sqrt m\,\xi_{j,m}\to h_j\in\mathbb R$, the cutoff retains the uncut compound coefficient $x_\epsilon(h)$.

For this reference let $n=N-4$ and $y_0=2t/(\sqrt{\pi^2+4t^2}+\pi)$. The reference alone forces the necessary condition $\sqrt m\,y_0^{2(N_m-4)}\to0$ in (12).

*Proof.* For root fidelity $F$, the inequalities $F(\rho,\sigma)\ge \operatorname{Tr}\sqrt\rho\sqrt\sigma$ and $D_{\rm tr}(\rho,\sigma)\le\sqrt{1-F(\rho,\sigma)^2}$ give upper and lower bounds on $1-F$ by positive constants times $\|\rho-\sigma\|_2^2$ on the fixed gapped set. For the upper bound use $1-\operatorname{Tr}\sqrt\rho\sqrt\sigma=\|\sqrt\rho-\sqrt\sigma\|_2^2/2$ and smoothness of the square root. For the lower bound use $1-F\ge D_{\rm tr}^2/2$ and $D_{\rm tr}=\|\rho-\sigma\|_1/2$. The two-mode Fock symbol map is Lipschitz on the gap, with Lipschitz inverse given by bounded one-particle expectations. Thus $1-F$ is comparable to the squared symbol error. Root fidelity multiplies under tensor powers, and $1-F^m\le D_{\rm tr}(\rho^{\otimes m},\sigma^{\otimes m})\le\sqrt{1-F^{2m}}$ gives (12), the divergence assertion and the bound $\min(1,C\sqrt m B_m)$. Integrating a loss in $[0,1]$ against a decision POVM gives an effect for each label. Conversely singleton priors and two-outcome losses give all the effect tests. Under (12), (11) gives the needed coherence bound and the smooth center changes are $o(m^{-1/2})$. Apply (6).

For the reference rate put $\omega_k=(2k+1)\pi$ and $y_k=2t/(\sqrt{\omega_k^2+4t^2}+\omega_k)$. At $z=i\omega_k$, the boundary resolvent of the constant tail is $m_\infty=-iy_k/t$. The finite tail value $m_n$ is the $n$th iterate at zero of $w\mapsto(z-t^2w)^{-1}$. Using its second fixed point $i/(t y_k)$ gives

$$
m_n-m_\infty=\frac{i(y_k/t)(1+y_k^2)(-1)^n y_k^{2n}}
                         {1-(-1)^{n+1}y_k^{2n+2}} .
$$

Let $H_4$ be the reference prefix, $K=zI_4-H_4-s^2m_\infty E_{44}$ the Schur complement and $K_n$ its finite counterpart. The cofactors in the resolvent identity give the $(1,2)$ difference $s^2(m_n-m_\infty)zt^5/(\det K_n\det K)$. Both determinants are real positive and at least $\omega_k^4$ at these arguments. For instance $\det K=(\omega_k+s^2 y_k/t)(\omega_k^3+2\omega_k t^2)+t^2(\omega_k^2+t^2)$, with the analogous formula using $-\operatorname{Im}m_n$ for the finite tail. The logistic Matsubara identity $f(H)=I/2+2\sum_{k\ge0}\operatorname{Re}(i\omega_k-H)^{-1}$ follows from the product for $\cosh$ and converges in norm for bounded $H$. The terms in the off-diagonal difference have the same alternating sign in $n$, and the $k=0$ term dominates since $y_1<y_0$. The two site diagonals are exactly $1/2$. Consequently

$$
(D_N-D)_{12}=(-1)^{n+1}\,
 \frac{2s^2\pi t^4 y_0(1+y_0^2)}{(\det K(i\pi))^2}
 y_0^{2n}(1+o(1)).
$$

The prefactor has positive absolute value. It bounds the maximum symbol error from below and proves the reference obstruction. [Reference calculation, §5](../theory-rotor-jacobi-20261201/jacobi-joint-cutoff-critical-window.txt)

## 7. The two moderate windows

Fix $r_m>0$ with $r_m\to0$ and $\sqrt m r_m\to\infty$. Write $v_m=m r_m^2$ and $c_m=m r_m$. Let $d_{ij}^{\rm mod}=\lim_m(\mu_{ij}-I)/r_m$ be finite, and assume $\kappa_m^2=o(r_m)$. Proposition 5.2 permits using the actual Umegaki centers at this scale. Define $J(z)=z^\mathsf T\Sigma^{-1}z/2$ and $U_+(d)=\max_{J(z)\le1}\min_j(d_j+z_j)$.

**Theorem 7.1 (Collective moderate-deviation expansions).** Under the stated assumptions,

$$
\begin{aligned}
H_m^{\rm cut}(e^{-v_m})
 &=mI+c_m\min_{i,j}(d_{ij}^{\rm mod}-\sqrt2\,\sigma_j)+o(c_m),\\
H_m^{\rm cut}(1-e^{-v_m})
 &=mI+c_m\min_i U_+(d_i^{\rm mod})+o(c_m).
\end{aligned}                                                    \tag{13}
$$

*Proof.* Under each $P_i$ write $Y$ for the centered one-copy two-coordinate vector. Its log moment generating function at $r_m\lambda$ equals $r_m^2\lambda^\mathsf T\Sigma_{i,m}\lambda/2+O_\lambda(r_m^3)$, with $\Sigma_{i,m}\to\Sigma$. This yields a moderate-deviation principle for $\sum_\nu Y_\nu/c_m$ at speed $v_m$ and rate $J$. For the upper bound use exponential Markov with $\lambda=\Sigma^{-1}z$ on a small neighborhood of $z$, then a finite cover of a compact set. Apply Markov with positive and negative multiples of each coordinate to obtain exponential tightness, extending to closed sets. For the open lower bound tilt each copy by $\exp(r_m\lambda\cdot Y)$ divided by its expectation. The normalized sum under the tilt converges to $\Sigma\lambda=z$ with variance $O(1/v_m)$. Changing back on a small ball gives exponent arbitrarily close to $-J(z)$ as the radius shrinks. For the finite-boundary orthants and unions of lower halfspaces used here, the open and closed rate infima coincide by moving boundary points slightly into the interior. The rate limits therefore also apply to moving thresholds converging to a fixed normalized threshold.

Use (4) with $(1+v_m+m\kappa_m^2)/g\to0$ and $g/c_m\to0$, so the additive converse error is superexponentially small at speed $v_m$. At $A=mI+c_m x$, null rejection is controlled by the union of lower halfspaces, with each coordinate rate $((d_{ij}^{\rm mod}-x)_+)^2/(2\sigma_j^2)$. Below the first crossing in (13) every rate exceeds one. Above it some rate is below one. This gives feasibility and infeasibility by (4). For the upper error sequence each null must be accepted with probability at least $e^{-v_m}$. Its $i$-orthant rate is $\inf\{J(z): z_j+d_{ij}^{\rm mod}\ge x\ \text{for every }j\}$. If $x<U_+(d_i^{\rm mod})$, shrink a maximizing ellipsoid point slightly toward zero, retaining strict inequalities with $J<1$. If $x>U_+(d_i^{\rm mod})$, the feasible set has infimum strictly greater than one by compact sublevel sets. Use (4) and its complementary acceptance bound to squeeze the minimum crossing over $i$.

**Proposition 7.2 (Upper-window activity and a physical binary gap).** For one row of drifts $d$, choose $j$ minimizing $b_j^+=d_j+\sqrt2\,\sigma_j$, with $k\ne j$. Then

$$
U_+(d)=b_j^+
\quad\Longleftrightarrow\quad d_k+\sqrt2\,\varrho\sigma_k\ge b_j^+.
                                                                    \tag{14}
$$

If the inequality fails, both coordinates bind and $x=U_+(d)$ is the largest feasible root of $J(x-d_1,x-d_2)=1$. Equality in (14) permits a zero multiplier for the second constraint.

*Proof.* The unique ellipsoid maximizer of coordinate $j$ has $z_j=\sqrt2\,\sigma_j$ and $z_k=\sqrt2\,\varrho\sigma_k$ by Cauchy–Schwarz after writing $z=\Sigma^{1/2}w$. It attains the binary bound precisely under (14). If (14) fails, the maximizer of coordinate $k$ also fails to attain a common optimum with just that coordinate binding, since its $j$ score is less than $b_j^+\le b_k^+$. A point with one strict constraint could otherwise be moved toward the maximizer of its binding coordinate along a short segment, increasing the common minimum. Hence both constraints bind. The maximizing point lies on the ellipsoid boundary because an interior point could increase both coordinates.

Now set $\xi_{j,m}=-\sqrt2\,\sigma_j r_m$ by the physical inverse. The literal collar parameters satisfy $x_{j,m}=a_j+\xi_{j,m}/I_j'(a_j)+o(r_m)$. Use a common physical cut with $B_m=o(r_m)$, for instance $N_m=4+\lceil C\log m\rceil$ for sufficiently large fixed $C$. Both null rows have limiting drifts $d_j=-\sqrt2\,\sigma_j$. The single-alternative problem for either $j$, retaining both actual nulls, has upper moderate coefficient zero by the one-coordinate version of (13). In the common problem the coefficient is strictly negative and is the unique root in $(\max_j[-\sqrt2(1-\varrho)\sigma_j],0)$ of

$$
\frac{(\sqrt2+x/\sigma_1)^2+(\sqrt2+x/\sigma_2)^2
 -2\varrho(\sqrt2+x/\sigma_1)(\sqrt2+x/\sigma_2)}{2(1-\varrho^2)}=1.
                                                                    \tag{15}
$$

To see the strict lower endpoint, take the point maximizing the larger-standard-deviation coordinate. At the left endpoint its other coordinate is at its required boundary and its own coordinate has strict slack. Move a short distance toward the point maximizing the smaller-standard-deviation coordinate to give both strict slack. The right endpoint would require both distinct coordinate maxima at once. On the open interval both coordinates of $\Sigma^{-1}(x-d)$ are positive. After multiplication by positive factors each numerator is $\sqrt2(1-\varrho)+x(1/\sigma_j-\varrho/\sigma_k)$, positive by $x>-\sqrt2(1-\varrho)\sigma_j$ when the slope is nonnegative and by $x<0$ otherwise. Thus the left side of (15) is strictly increasing there, and the two binding constraints identify the root. The gap is a positive multiple of $c_m$ at actual worst alternative cost.


## 8. Modular shifts and the actual costs of threshold tests

**Proposition 8.1 (Actual modular inverse moment and the measured score).** For an actual observed pair $\rho_i,\sigma^{\rm alt}_j$, on Hilbert–Schmidt matrices let $\Delta_{ij}=L_{\sigma^{\rm alt}_j}R_{\rho_i^{-1}}$, with $L,R$ denoting left and right multiplication. Evaluate at source vector $\sqrt{\rho_i}$. If the densities have the common lower bound $\delta>0$, the spectrum lies in $[\delta,\delta^{-1}]$. A hard spectral truncation outside that interval leaves the log law unchanged. A positive scalar shift $u$ changes the one-copy log from $-\log\Delta_{ij}$ to $-\log(\Delta_{ij}+uI)$. Its expectation derivative at zero is

$$
-\mathcal M_{ij}
=-\langle\sqrt{\rho_i},\Delta_{ij}^{-1}\sqrt{\rho_i}\rangle
=-\operatorname{Tr}\rho_i^2(\sigma^{\rm alt}_j)^{-1}.              \tag{16}
$$

Using the fixed orbital readout defines a score and its own inverse moment,

$$
\begin{aligned}
\ell_{ij}^{(u)}(w)&=\ell_{ij}(w)-\log(1+u e^{\ell_{ij}(w)}),\\
M_{ij}&=\sum_w P_i(w)^2/Q_j(w),\\
\mathbb E_{P_i}\ell_{ij}^{(u)}&=\mu_{ij}-u M_{ij}+O(u^2),\\
M_{ij}&\ \longrightarrow\ M_j=\sum_w P(w)^2/Q_j(a_j)(w).
\end{aligned}                                                     \tag{17}
$$

The quantities $\mathcal M_{ij}$ and $M_{ij}$ agree for labels diagonal in the readout basis. At a noncommuting cut their difference is $O(\kappa_m^2)$. The corresponding shifted one-copy means also differ by $O(\kappa_m^2)$, uniformly for $u$ in a bounded nonnegative interval.

*Proof.* Use $\Delta_{ij}^{-1}=L_{(\sigma^{\rm alt}_j)^{-1}}R_{\rho_i}$ and trace cyclicity in (16), and $-\log(\Delta_{ij}+uI)+\log\Delta_{ij}=-\log(I+u\Delta_{ij}^{-1})$ for the uniform small-$u$ expansion. For diagonal labels the spectral weights on the source vector are the four occupations, and the modular eigenvalue there is $Q_j(w)/P_i(w)$. This gives (17) also as the measured expression at a cut. The inverse trace and the shifted expectation are simultaneously unitary invariant and smooth on the gapped set. The second derivatives of the expectation are uniformly bounded by differentiating the contour for the log and the square root. The diagonal phase argument of Proposition 5.2 proves both quadratic comparisons. The two binary spectral laws on noncommuting labels do not enter the joint covariance. The occupation measurement supplies that covariance, and Theorem 3.1 connects it to the optimized cutoff cost.

For an exact moving-pair derivative of the actual shifted mean, set $S_0=\sqrt{\rho_i}$ and $G_u=-\log(\Delta_{ij}+uI)$. Differentiate $S_0^2=\rho_i$ to obtain $S_0\dot S_0+\dot S_0 S_0=\dot\rho_i$. The exact derivative is

$$
2\operatorname{Re}\langle\dot S_0,G_u S_0\rangle
+\left\langle S_0,D(-\log)(\Delta_{ij}+uI)[\dot\Delta_{ij}+\dot u I]S_0\right\rangle,
$$

where $\dot\Delta_{ij}=L_{\dot\sigma^{\rm alt}_j}R_{\rho_i^{-1}}-L_{\sigma^{\rm alt}_j}R_{\rho_i^{-1}\dot\rho_i\rho_i^{-1}}$ and (10) evaluates the Fréchet derivative. The two density derivatives come from their respective literal paths in §5.

The $m$-copy score is the sum $L_{ij}^{(u)}$ of the one-copy shifted logs. For $u_m\to0$ its centered covariance converges to (3). If $\gamma_m=\sqrt m\,u_m\to\gamma<\infty$, its normalized drift for row $i$ is $d_{ij,m}-\gamma M_j+o(1)$. The raw row crossing is therefore $x_\epsilon(d_i-\gamma M)$ for finite limiting drifts, with the extended limit interpretation of §4 when applicable. Its derivative in $\gamma$ is the weighted derivative (7) in direction $-M$. The normalized common crossing across null rows uses the binding-row derivative rule. On each outcome the subtracted one-copy penalty is bounded below by $c\min(u,1)$ for all $u\ge0$ and bounded above by $Cu$ for $0\le u\le1$. Thus an existing finite raw normalized crossing of the unshifted scores is preserved exactly at the scale $\sqrt m u_m\to0$, and the raw normalized crossing tends to $-\infty$ when $\sqrt m u_m\to\infty$. The actual costs of accepting on these scores also depend on the removed penalties.

**Theorem 8.2 (Evaluated common-threshold test).** At cutoff suppose $\sqrt m B_m^2\to0$, $d_{ij,m}\to d_{ij}\in\mathbb R$ and $\gamma_m\to\gamma\in[0,\infty)$. The uncut case takes $B_m=0$. Consider the accepting projection on $\bigcup_i\{\min_jL_{ij}^{(u_m)}\ge A\}$, allowing randomization at the threshold. Write $H_m^u(\epsilon)$ for the best exponent of its actual worst alternative acceptance under the same null constraint as in §3, optimized over this common scalar threshold family. With $M_{\min}=\min_j M_j$,

$$
H_m^u(\epsilon)
 =mI+\sqrt m\,[\min_i x_\epsilon(d_i-\gamma M)+\gamma M_{\min}]
    +o(\sqrt m).                                                   \tag{18}
$$

If $d_{ij,m}$ and $\gamma_m$ are merely bounded, the exponent has finite coefficient $x_*$ if and only if

$$
\max_i\Pr\{\min_j[Z_j+d_{ij,m}-\gamma_m(M_j-M_{\min})]<x_*\}
     \longrightarrow\epsilon.                                    \tag{19}
$$

In the two moderate windows of Theorem 7.1, assume $B_m^2=o(r_m)$ and $u_m/r_m\to\gamma<\infty$. At actual costs the two formulas (13) apply within this common shifted threshold family with the replacements

$$
d_{ij}^{\rm mod}\ \mapsto\ d_{ij}^{\rm mod}-\gamma(M_j-M_{\min}).   \tag{20}
$$

*Proof.* Under null $P_i$ the difference of the unshifted scores when using pattern $k$ instead of pattern $i$ is the sum of $\log(P_k/P_i)$. Each summand is bounded in absolute value by $CB_m$, has mean $-D(P_i\|P_k)=O(B_m^2)$, and variance $O(B_m^2)$. The extra change in the subtracted penalties is bounded pointwise by $Cmu_m B_m$ since the derivative of $\log(1+u e^\ell)$ in $\ell$ is $O(u)$. At fixed $\epsilon$, the pattern differences are $o_{\Pr}(\sqrt m)$, so the normalized rejection at $A=mI+\sqrt m x$ tends to $F_{d-\gamma M}(x)$. This holds whether threshold equality is accepted or rejected because the limit has zero boundary mass. The feasible thresholds are squeezed at the strict crossing $\min_i x_\epsilon(d_i-\gamma M)$.

At the moderate scale the centered unshifted pattern difference exceeds $\eta c_m$ with probability at most $2\exp(-c_\eta v_m/B_m^2)$ by the bounded-variable exponential estimate, with coincident patterns when $B_m=0$. The mean and the deterministic penalty difference are $o(c_m)$. Bound the union acceptance and rejection under each $i$ by the corresponding single pattern at displaced thresholds $x\pm\eta$, up to this superexponentially small exception. The centered shifted vector obeys the same tilt argument as in Theorem 7.1. Its drift at the moderate scale is $d_{ij}^{\rm mod}-\gamma M_j$ by (17). The halfspace and orthant rate infima are continuous under threshold shifts. For orthants this follows by translating feasible points a small distance to meet stricter inequalities and by compactness of sublevel sets for the reverse limit. The same reasoning or the explicit coordinate rates applies to lower halfspaces. Thus the moderate feasible threshold crossings are those of (13) with $d_{ij}^{\rm mod}-\gamma M_j$.

It remains to evaluate the true alternatives at these thresholds. Write $s_m=\sqrt m$ at fixed $\epsilon$ and $s_m=c_m$ at the moderate error sequences. For fixed $x$ use $A=mI+s_m x$. For each $i,j$, put $B_{ij}=L_{ij}-L_{ij}^{(u_m)}$. Under $P_i$, the one-copy penalty divided by $u_m>0$ is uniformly bounded and has mean approaching $M_j$. If $\gamma>0$, the probability that $B_{ij}/s_m$ differs from $\gamma M_j$ by more than any fixed $\eta>0$ is $O_\eta(e^{-c_\eta m})$ by a bounded-variable Chernoff estimate. If $\gamma=0$ the penalty is uniformly $o(s_m)$. Change measure with the actual unshifted likelihood $e^{-L_{ij}}$ on each accepting pattern. The typical part has cost at most $\exp[-A-s_m(\gamma M_j-\eta)]$. The exceptional part uses $L_{ij}\ge L_{ij}^{(u_m)}\ge A$, so it has cost at most $e^{-A}O_\eta(e^{-c_\eta m})$. Sum over $i$ for an upper bound on the cost of alternative $j$.

For the reverse bound use one null pattern and an open rectangle with its normalized shifted $j$-score in $(x,x+\eta)$ and the other shifted score above $x+\eta$. Under that null it has probability bounded away from zero at fixed $\epsilon$ by the joint Gaussian limit. In the moderate case the tilt lower bound gives at least $\exp(-C_\eta v_m)$ with $v_m=o(s_m)$. Intersect with the typical penalty event and change measure. On this event $L_{ij}\le A+s_m(\gamma M_j+2\eta)$, giving the lower cost bound. Open margins justify both bounds for threshold randomization. Since the effect is diagonal, these costs are exactly its costs on the quantum alternatives. Let $\eta\downarrow0$ to obtain

$$
-\log\beta_j(A)=mI+s_m(x+\gamma M_j)+o(s_m).                      \tag{21}
$$

Taking the worst $j$ adds $\gamma M_{\min}$ to the normalized feasible threshold. Nested effects and fixed margins about the crossing justify (18) and (20). For (19), take convergent subsequences of $d_m,\gamma_m$ and use the strict crossing at their limits. A common translation of every drift translates the crossing by that constant, yielding the array in (19). The same argument allows cancellation of volume and regulator drifts at one prescribed $\epsilon$.

**Corollary 8.3 (Separate calibration and strict common-threshold loss in the connected family).** On the identity-preserving volume window $\sqrt m B_m\to0$, suppose $\sqrt m\,\xi_{j,m}\to h_j\in\mathbb R$. For finite $\gamma=\lim\sqrt m\,u_m$, each single-alternative calibrated shifted test has its unregulated binary coefficient $h_j+\sigma_j\Phi^{-1}(\epsilon)$. In the compound test, separately calibrated coordinate thresholds

$$
A_{j,m}=mI+\sqrt m\,[x_\epsilon(h)-\gamma M_j-\eta_m],
\qquad \eta_m\downarrow0\ \text{sufficiently slowly},             \tag{22}
$$

give feasible tests with the optimal unregulated coefficient $x_\epsilon(h)$. The common shifted threshold has the same coefficient precisely if $\gamma=0$ or $M_1=M_2$. For sufficiently small fixed $a>0$ in the connected tie, $M_2>M_1$. In this example, for every sequence $u_m\to0$, preservation by a common shifted threshold holds if and only if $\sqrt m u_m\to0$ on the identity-preserving volume window. Requiring identity comparison and preservation together in this example is equivalent to $\sqrt m B_m\to0$ and $\sqrt m u_m\to0$.

*Proof.* On this window each null row has drift $h$ by Proposition 5.2 and Theorem 6.1. The binary threshold subtracts $\gamma M_j$ from its normalized cutoff and (21) adds it back. For (22) the separate boundaries of the shifted vector give the unregulated survival $1-\epsilon$ in the limit, since the shifts in the means are exactly the subtracted cutoffs. For every fixed downward margin there is a strict feasible rejection margin for large $m$. Choosing the margins tending slowly to zero gives exact level. The proof of (21) uses the respective coordinate boundary on each rectangle and yields $x_\epsilon(h)$ for both costs. A common scalar threshold instead gives, by (18) and common translation, $x_\epsilon(h-\gamma(M-M_{\min}\mathbf 1))$. At positive $\gamma$ and unequal moments the strict influence in Proposition 4.2 makes this coefficient strictly smaller. The comparison is with the optimum over the full observed quantum test algebra.

In the connected example, let $p=p_+$ and $V=p(1-p)$. The partition function gives

$$
\log M_j=\psi(\theta+a_jv_j)+\psi(\theta-a_jv_j)-2\psi(\theta).
$$

Complementarity cancels the cubic term in $I_2$, so the tie implies $Vb^2=Va^2/2+V(1-2p)a^3/6+O(a^4)$, with $b/a\to1/\sqrt2$. The even expansions are $\log M_1=Va^2+O(a^4)$ and $\log M_2=2Vb^2+O(b^4)$. Thus $\log(M_2/M_1)=V(1-2p)a^3/3+O(a^4)>0$. With $0<h_2-h_1<\gamma(M_2-M_1)$ a positive shift even reverses the two raw shifted mean offsets. Both Gaussian coordinates still influence the common crossing.

It remains to treat a subsequence $u_m\to0$ with $\sqrt m u_m\to\infty$. Use the moderate scale $r_m=u_m$. The unshifted normalized scores after subtracting $mI$ and dividing by $mu_m$ converge to zero under each null by the law of large numbers at that scale. Both null patterns agree at this scale by the identity-preserving window. With the subtracted penalties their common minimum converges in probability to $-M_2$. For every fixed small $\eta>0$, all feasible thresholds are eventually at most $mI+mu_m(-M_2+\eta)$. Take $6\eta<M_2-M_1$. Under one null use the rectangle of radius $\eta/2$ in the normalized unshifted vector centered at $(-M_2+M_1+3\eta,3\eta)$. Its probability is at least $\exp(-C_\eta m u_m^2)$ by the open moderate lower bound, since the unshifted drifts at this scale vanish. Intersect with both penalties divided by $mu_m$ lying within $\eta/2$ of $M_j$, losing at most $O(e^{-c_\eta m})$. Both shifted coordinates now strictly exceed $-M_2+\eta$, so this event is accepted at every feasible threshold. There $L_{i1}\le mI+mu_m(-M_2+M_1+4\eta)$. Change measure to the actual first alternative to obtain

$$
-\log \beta_1\le mI+mu_m(-M_2+M_1+4\eta)+O_\eta(m u_m^2).
$$

The loss divided by $\sqrt m$ diverges. Every subsequence where $\sqrt m u_m$ stays away from zero has a further subsequence with a positive finite limit or a divergent limit. Equation (18) and the preceding bound exclude both for preservation. Sufficiency follows from (18) at $\gamma=0$. Equation (12) then gives the joint criterion.


## 9. Scope and original sources

**Proposition 9.1 (The coherence boundary in varying collars).** In the broader class of physical collars with moving uncut targets, there are arrays with coherence of order $m^{-1/4}$ for which the fixed-readout diagonal centering gives a strictly smaller coefficient than the optimized quantum experiment. The array can be noncommuting and realized with a common physical cut.

*Proof.* Rotate all three uncut tied symbols by a common real orbital rotation of angle $\lambda m^{-1/4}$ with $\lambda>0$. The inverse of §2 realizes every rotated pair inside the same collar. Conjugation by its exterior-power unitary preserves the entire testing problem and hence $x_\epsilon(0,0)$. The fixed readout mixes one-particle masses $10,01$ with swap probability $r=\sin^2(\lambda m^{-1/4})$ and leaves the other masses unchanged. For those two masses $p_1,p_2$ and $q_1,q_2$, write $\ell_i=p_i/q_i$ for their ratios in this calculation. Differentiating the entropy at $r=0$ gives

$$
-q_2[\ell_1-\ell_2-\ell_2\log(\ell_1/\ell_2)]
-q_1[\ell_2-\ell_1+\ell_1\log(\ell_1/\ell_2)].
$$

It is negative when the ratios differ and zero when they coincide, by the scalar logarithm inequality. The first recovered label has different ratios, the second equal ones. Thus the measured drift at this scale is $(\lambda^2 c_1,0)$ for $c_1<0$, giving a strictly smaller crossing by Proposition 4.2. Adding $m^{-2}\operatorname{diag}(1,-1)$ in the fixed orbital basis to the second rotated recovered symbol gives a commutator of order $m^{-9/4}$ with the rotated null on the one-particle block. The gap implies that this changes each feasible log cost by at most $O(1/m)$ by tensorizing relative density order. The same gap and (11) permit a common cut with symbol error $o(m^{-3})$, which preserves the commutator and the coefficients. Here the order-$m^{-1/4}$ rotation belongs to the uncut targets themselves. Whether this coherence restriction is necessary for bond deletion of the commuting uncut targets of §2 remains open. The scalar reference rate of §6 also leaves the sharp leading exponential of the moving Gibbs and recovered errors open. [Coherence-boundary calculation, §6](../theory-rotor-jacobi-20261201/jacobi-joint-cutoff-critical-window.txt)

The finite physical map is literature-attested. Brian Swingle and Yixu Wang, *Recovery Map for Fermionic Gaussian Channels*, arXiv:1811.04956v3, J. Math. Phys., DOI 10.1063/1.5093326, §I Eq. (7) and §III, give the Gaussian Petz covariance matrix $\sqrt{I+G_\sigma^2}\,B_{\rm ch}^{\mathsf T}\sqrt{I+G_{\mathcal N(\sigma)}^2}^{\,-1}$ for a channel with covariance linear part $B_{\rm ch}$. Its number-preserving erasure case is (1). The half-line normal KMS identification uses the separately proved limit in §2. [Swingle–Wang, Eq. (7)](https://arxiv.org/html/1811.04956v3#S1.E7)

Te Sun Han and Ryo Nomura, *First- and Second-Order Hypothesis Testing for Mixed Memoryless Sources with General Mixture*, arXiv:1703.06279v2, DOI 10.3390/e20030174, Theorem II.2 Eq. (2.6), give the general binary information-spectrum second-order formula. For one classical null and $\overline Q_m=(Q_1^{\otimes m}+Q_2^{\otimes m})/2$, its log-ratio is between $\min_j L_{ij}$ and $\min_j L_{ij}+\log2$. For any test, the mixture cost lies between half the worst alternative cost and the worst alternative cost. Thus their theorem together with the joint CLT recovers the classical one-null crossing. Section VI, Corollary VI.1 Eq. (6.17), gives the finite-list first-order minimum pairwise rate. Remark IV.4 concerns the broader mixed memoryless second-order setting. The two-worst-null physical cutoff and the collective coherence bound here use (4). [Theorem II.2](https://arxiv.org/html/1703.06279v2#S2.Thmtheorem2) · [Corollary VI.1](https://arxiv.org/html/1703.06279v2#S6.Thmcorollary1) · [Remark IV.4](https://arxiv.org/html/1703.06279v2#S4.Thmremark4)

Marco Tomamichel and Masahito Hayashi, *Operational Interpretation of Rényi Information Measures via Composite Hypothesis Testing Against Product and Markov Distributions*, arXiv:1511.04874v3, IEEE Trans. Inf. Theory 64 (2018), DOI 10.1109/TIT.2017.2776900, Theorem 12 Eq. (37) under Axioms 2–5, give a normal second-order law at their minimizing pair. Axiom 5 requires a unique relative-interior Rényi minimizer near order one. The tied one-copy labels here have two distinct entropy minimizers. Convexifying one-copy labels before tensoring admits mixed-label tensor products and changes the experiment. [Theorem 12](https://arxiv.org/html/1511.04874v3#Thmlemma12) · [Axiom 5](https://arxiv.org/html/1511.04874v3#Thmaxiom5)

Christopher T. Chubb, Vincent Y. F. Tan and Marco Tomamichel, *Moderate Deviation Analysis for Classical Communication over Quantum Channels*, arXiv:1701.03114v3, DOI 10.1007/s00220-017-2971-1, §3 Theorem 1 Eqs. (36)–(39), give the two binary signs at the moderate scales, including the nonuniform product version under the stated gap and variance assumptions. Igal Sason, arXiv:1111.1995v3, §III Eqs. (24)–(26), gives a classical fixed-law comparison for the lower error window. The common upper window in (13) minimizes the joint orthant rate, and its binary gap is calculated in (15). [Chubb–Tan–Tomamichel, Theorem 1](https://arxiv.org/html/1701.03114v3#Thmthm1) · [Sason, §III](https://arxiv.org/html/1111.1995v3#S3)

Yan Pautrat and Simeng Wang, *Ke Li’s Lemma for Quantum Hypothesis Testing in General von Neumann Algebras*, arXiv:2010.02177v3, §3 Theorem 1, give a binary normal-state test bounded by a relative modular spectral tail. Nilanjana Datta, Yan Pautrat and Cambyse Rouzé, *Second-Order Asymptotics for Quantum Hypothesis Testing in Settings Beyond i.i.d.*, arXiv:1510.04682v4, DOI 10.1063/1.4953582, §3 Theorem 1 and Corollary 1, give binary second order at a moving entropy center and its recentering condition. Their §4.3 Proposition 4 applies to translation-invariant quasi-free lattice boxes under its weighted-kernel hypothesis. Li Gao, *A Generalized Quantum Stein Lemma on von Neumann Algebras*, arXiv:2610.02134v1, Assumption 1.1 and Theorem 1.2, gives the first-order regularized Araki rate with strong converse under ordered tensor-product stability and the other stated conditions for a fixed i.i.d. null. The convex hulls of whole-row powers here generally lack that stability. The erased bond is positive, so reference modular evolution mixes erased and retained fields and the reference-preserving aligned conditional expectation of the local composite argument is unavailable. Here the joint measurement is on a fixed two-mode carrier, the volume and copy limits have separate scales, and the actual cutoff collective bound uses (4). [Pautrat–Wang, Theorem 1](https://arxiv.org/html/2010.02177v3#Thmdefi1) · [Datta–Pautrat–Rouzé, Theorem 1](https://arxiv.org/html/1510.04682v4#Thmtheorem1) · [Gao, Theorem 1.2](https://arxiv.org/html/2610.02134v1#S1.Thmtheorem2) · [Obstruction on the connected collar, §6](../jacobi-composite-label-tie-window/proof.txt)

The local tie proof supplies the analytic inverse and common Gaussian readout. The local critical-window manuscript supplies the quadratic-coherence comparison at finite drifts, the Matsubara reference asymptotic and the wider varying-target example. The audited extensions used here are the extended and oscillating cutoff criterion, the literal derivative and binding rules, the joint moderate windows, and the separate and common threshold costs evaluated against actual alternatives. These are repo-derived mathematical statements. The shift acts on each one-copy log of the fixed two-mode algebra. The unregulated optimum, the shifted statistic's crossing and the evaluated shifted test have the respective scopes in §§4 and 8. [Original tie proof](../jacobi-composite-label-tie-window/proof.txt) · [Critical window](../theory-rotor-jacobi-20261201/jacobi-joint-cutoff-critical-window.txt) · [Audited extension](../jacobi-active-label-cutoff-20261201/proof.txt)

## 10. Finite replay and audit

The local replay exited zero. Its largest remainders across the four linearized actual pair centers at $N=4,6,8,12$ were $3.353\times10^{-12}$, $1.435\times10^{-14}$, $5.357\times10^{-16}$ and $2.296\times10^{-16}$. At the tested volumes the two own-pair derivatives were positive and approached $0.00056651$ and $0.00080047$. At $N=20$ the moving physical collars reproduced all four upper-witness drifts within $4.66\times10^{-10}$ across the three tested moderate scales. The ratio of the computed log inverse-moment difference to its leading cubic term was $0.999999442157986$. The normalized upper moderate coefficients were $0,0$ for the two single alternatives and $-0.000161979772627$ for their common test. The fixed-$\epsilon$ example gave $-0.00213950715508$ for the optimal unshifted test and $-0.00251583521129$ for the evaluated common shifted threshold. [Numerical replay](../jacobi-active-label-cutoff-20261201/replay.py)

The independent audit also compares the finite covariance rule against the actual five-site Fock Petz sandwich and reports maximum entry error $1.46\times10^{-16}$. Its divided-difference common bond derivative agrees with centered finite differences of all four actual pair means within $4.04\times10^{-14}$ at the tested phase. The audited proof snapshot has SHA-256 `05acaf18d934dadc5514a669cbb4dda54bdd3917bf4d97a90fd3f9546464f612`. These finite calculations check the displayed cases, with the existence and limiting statements proved in the preceding sections. [Independent audit, §10](../jacobi-active-label-cutoff-audit-20261201/audit.txt)

## 追加锚（本行以下为增补区）
