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

## 11. Bond-deletion coherence and the actual entropy centers

**Append navigation.** This addition settles the bond-deletion question posed in Proposition 9.1. The half-line targets stay diagonal in the fixed orbitals of §2 even as the parameters move. Section 11 compares the exact centers, §12 gives the separated-alternative formula and its collective POVM, and §§13–14 prove the physical sharpness result for the scale in Theorem 4.1. Section 15 records the remaining two-finite-offset question and the sources. [Proof](proof.txt) · [Independent audit](audit.txt)

Use the two literal Gibbs labels $\rho_i=\rho_{K_{i,N}}$ and the two ordinary Petz labels $\sigma^{\rm alt}_j=\rho_{L_{j,N}}$ of §§2–3. At each row delete the same bond $(N,N+1)$ in the reference and both input Hamiltonians. In (1) use $D_N=f(H_{0,N})$ and $A_N=g(D_N)E g(E^*D_NE)^{-1}$ in the recovery of both inputs. Let $\Pi$ be pinching in the fixed $u_+,u_-$ occupation basis. Define $H_m^{\rm orb}(\epsilon)$ by the same risks and constraint as $H_m^{\rm cut}(\epsilon)$ in §3, with the effects restricted to the diagonal algebra of the fixed occupation words. Both optimizations evaluate the risks at the actual cut densities. Write $z_\epsilon=\Phi^{-1}(\epsilon)$.

For a two-mode symbol $K$, the exact measured law in the order $(00,10,01,11)$ is

$$
P_K=\big(\det(I-K),\ K_{++}-\det K,\ K_{--}-\det K,\ \det K\big).
\tag{23}
$$

Indeed the vacuum and two-particle masses follow from the exterior-power formula of §2, and the one-particle block is $K-\det(K)I_2$, as is seen in an eigenbasis. The orbital coherence enters the two determinants through $|K_{+-}|^2$. The actual centers are

$$
\begin{aligned}
U_{ij}
 &=D(\rho_i\|\sigma_j^{\rm alt})\\
 &=\operatorname{tr}\big[h_0(K_{i,N})-h_0(L_{j,N})
             -l(L_{j,N})(K_{i,N}-L_{j,N})\big],\\
\mu_{ij}
 &=D(\Pi\rho_i\|\Pi\sigma_j^{\rm alt})
   =\sum_w P_{K_{i,N}}(w)\log\frac{P_{K_{i,N}}(w)}{P_{L_{j,N}}(w)} .
\end{aligned}
\tag{24}
$$

Here $h_0,l$ are as in (8). The linear change in $U_{ij}$ from the uncut value $I_j(x_j)$ is (9) evaluated on the actual symbol differences at the row parameters, with remainder $O(B_m^2)$. The calibration in §14 uses (24) in full. At the fixed positive tie, (2)–(3) and $p_-=1-p_+$ give

$$
\Sigma=V\begin{pmatrix} a^2&ab\\ ab&2b^2\end{pmatrix},
\qquad V=p_+(1-p_+),\qquad \sigma_j=\sqrt{\Sigma_{jj}}>0.
\tag{25}
$$

**Lemma 11.1 (Entropy loss under the fixed occupation measurement).** For real faithful two-mode Fock densities $R,S$ from the collar, write $r=R_{10,01}$ and $h=S_{10,01}$. Let $p_w,q_w$ be their respective diagonal masses and $\ell_w=p_w/q_w$. On the common gap,

$$
0\le D(R\|S)-D(\Pi R\|\Pi S)\le C(r^2+h^2).
\tag{26}
$$

If $\ell_{10}\ne\ell_{01}$, equality at zero holds exactly for $r=h=0$. If $\ell_{10}=\ell_{01}=\ell$, equality at zero holds exactly for $r=\ell h$. There is a uniform lower bound $c(r^2+h^2)$ when $|\ell_{10}-\ell_{01}|$ is bounded away from zero, or when $|h|\ge M_0|r|$ for a sufficiently large fixed $M_0$. In column 1 the two limiting log ratios differ by $-a$ in the order $10$ minus $01$. In column 2 they coincide.

*Proof.* On Hilbert–Schmidt matrices use the positive operator $\mathcal A_u(X)=SX+uXR$. Put $Y_u=\operatorname{diag}(p_w/(q_w+up_w))$ and $b_u=R-\mathcal A_uY_u$. The scalar integral for $-\log$ applied to the relative modular operator $X\mapsto SXR^{-1}$ at $\sqrt R$ gives the integrand $\langle R,\mathcal A_u^{-1}R\rangle-\operatorname{Tr}R/(1+u)$ for $D(R\|S)$. The diagonal contribution before the common subtraction is $\sum_w p_w^2/(q_w+up_w)$, which equals $2\operatorname{Re}\langle R,Y_u\rangle-\langle Y_u,\mathcal A_uY_u\rangle$. Subtract and complete the square to get

$$
D(R\|S)-D(\Pi R\|\Pi S)
   =\int_0^\infty \langle b_u,\mathcal A_u^{-1}b_u\rangle_{\rm HS}\,du .
\tag{27}
$$

Only the two entries between $10$ and $01$ can contribute to $b_u$. In either orientation $(w,w')$ the entry is $r/(1+u\ell_w)-h\ell_{w'}/(1+u\ell_{w'})$. The gap gives a bound $C(|r|+|h|)/(1+u)$ on these entries and $\mathcal A_u\ge c(1+u)I$, proving (26). At $u=0$ the entries are $r-h\ell_{01}$ and $r-h\ell_{10}$. Vanishing of the integral forces both to vanish by continuity and positivity. The stated equality conditions in turn give $b_u=0$ for every $u$. With separated ratios this two-component map has a uniform positive lower singular value. In the dominance sector the positive lower bound on the ratios gives a norm lower bound of order $|h|$. In each case a fixed interval at zero retains the lower bound up to a constant, and $\|\mathcal A_u\|$ is bounded there. Integrating proves the two quadratic lower estimates. The log-ratio difference follows from (2), since only the total occupation is tilted in the second column. [Independent audit, §2](audit.txt)

## 12. Separated alternatives and the collective POVM

**Theorem 12.1 (Second order at the actual centers).** Let $N_m\to\infty$, $x_{1,m}\to a$ and $x_{2,m}\to b$. Let $e_N\to0$ be a uniform bound, up to a constant, on the cut-to-uncut one-copy symbol errors in §5. Section 13 supplies $e_N=(12t)^{2(N-4)}$ at small coupling. In each row choose a label $j$ and let $k$ be the other. Suppose that

$$
\begin{aligned}
I_j(x_{j,m})&=I+O(e_N+m^{-1/2}),&
I_k(x_{k,m})&=I+r_m,\\
r_m&>0,\qquad r_m\to0,&
e_N&=o(r_m),\qquad \sqrt m\,r_m\to\infty .
\end{aligned}
\tag{28}
$$

With $U_*=\min_i U_{ij}$ and $\mu_*=\min_i\mu_{ij}$ computed separately for each row, for $0<\epsilon<1$ one has

$$
\begin{aligned}
H_m^{\rm cut}(\epsilon)&=mU_*+\sqrt m\,\sigma_j z_\epsilon+o(\sqrt m),\\
H_m^{\rm orb}(\epsilon)&=m\mu_*+\sqrt m\,\sigma_j z_\epsilon+o(\sqrt m).
\end{aligned}
\tag{29}
$$

The label $j$ may depend on $m$. Each expansion also holds when only that alternative is retained. With only the other alternative retained, the normalized correction relative to $mI$ tends to $+\infty$ in both experiments.

*Proof.* For a faithful pair $R,S$, with eigenpairs $(r_d,a_d)$ and $(s_f,b_f)$, the random variable $\log(r_d/s_f)$ with mass $r_d|\langle b_f,a_d\rangle|^2$ has mean $U=D(R\|S)$ and variance

$$
V(R,S)=\operatorname{Tr} R(\log R-\log S-U I)^2 .
\tag{30}
$$

These identities follow by expanding the first two moments in the two eigenbases. For tensor powers the corresponding law is the sum of independent copies of the one-copy law within that row. For $R=\rho_i$ and $S=\sigma_j^{\rm alt}$ the gap bounds the third absolute centered moment uniformly. Continuity of the matrix logarithms and the commuting limit give $V(\rho_i,\sigma_j^{\rm alt})\to\Sigma_{jj}$ on rows with active $j$. These variances are bounded away from zero, so Berry–Esseen is uniform for the four pairs.

For the finite-copy direct bound, in the next construction use tensor eigenpairs in place of the one-copy eigenpairs. At threshold $A'$ let $P_d=\mathbf 1_{\{S^{\otimes m}\le r_d e^{-A'}\}}$ be the spectral projection of the alternative power at the indicated cutoff. Let $T_i$ project onto the span of the vectors $P_da_d$ from the null power $\rho_i^{\otimes m}$. Order the tensor null eigenvalues $r_d$ increasingly. The ranges of the projections are nested in this order, so each new unit vector produced by Gram–Schmidt lies in the current range and has alternative expectation at most $r_d e^{-A'}$. Summing over the added vectors bounds the alternative cost by $e^{-A'}$. The span contains each $P_da_d$, giving null rejection at most the lower likelihood tail at $A'$. [Ke Li, §3.2 and Theorem 5](https://arxiv.org/pdf/1208.1400v3)

For the binary converse, any effect of cost $\beta\le e^{-A}$ and rejection $\alpha$ satisfies, using the tensor likelihood law,

$$
\sqrt{\Pr\{\log(r_d/s_f)\le A-g\}}
   \ \le\ \sqrt\alpha+e^{-g/2},\qquad g>0 .
\tag{31}
$$

Split $\langle b_f,a_d\rangle$ into the two matrix elements of $I-T$ and $T$. On the indicated event the weighted $\ell^2$ norm of the first is bounded by $\sqrt{\operatorname{Tr}R^{\otimes m}(I-T)^2}\le\sqrt\alpha$. For the second use $r_d\le e^{A-g}s_f$ on that event and $\operatorname{Tr}S^{\otimes m}T^2\le\beta$. The triangle inequality gives (31). Berry–Esseen with the direct threshold and (31) with $g=2\log m$ gives the binary expansion $mU+\sqrt{m V(R,S)}\,z_\epsilon+O(\log m)$, uniformly at fixed interior $\epsilon$. In the direct bound, a fixed downward shift of the threshold absorbs the $O(m^{-1/2})$ CDF error. In the converse a fixed upward shift after adding $g$ absorbs that error and the error from squaring (31). The logarithmic remainder uses the actual moving variance (30). Substituting $\Sigma_{jj}$ gives an $o(\sqrt m)$ remainder. Applying this binary upper bound to a null attaining $U_*$ gives the collective upper bound in (29).

For the collective direct bound, fix $\eta>0$ and choose

$$
A=mU_*+\sqrt m\,(\sigma_j z_\epsilon-\eta).
\tag{32}
$$

Form the two projections $T_i$ above at $A'=A+\log(2m)$ with the same actual active alternative. Since $U_{ij}\ge U_*$, the uniform normal approximation gives rejection at most some $\epsilon'<\epsilon$ for their own nulls for all sufficiently large rows. Each active cost is at most $e^{-A}/(2m)$. Set $S_0=T_1+T_2$ and $T_0=S_0(S_0+m^{-1}I)^{-1}$. By inverse order and spectral calculus,

$$
\frac{T_i}{1+m^{-1}}\le T_0\le mS_0,\qquad 0\le T_0\le I .
\tag{33}
$$

Thus $T_0$ has both null acceptance margins and active cost at most $e^{-A}$.

Diagonalize the actual active symbol $L_{j,N}$ and take its one-copy occupation basis, labelling its orbitals continuously from $u_\pm$. The limiting symbol has simple one-particle spectrum for the chosen small tie, and the spectral projections change by $O(e_N)$ from the fixed basis. Write $P_i^j,Q_k^j$ for the laws of the actual nulls and of the inactive alternative in this basis. The laws have a common probability gap and $D(P_i^j\|Q_k^j)=I+r_m+O(e_N)$ by (28) and smoothness. Let $B$ be the projection onto the occupation words in

$$
\bigcup_{i=1}^2
\left\{w^m:\ \sum_{\nu=1}^m
  \log\frac{P_i^j(w_\nu)}{Q_k^j(w_\nu)}\ \ge A+\log2\right\}.
\tag{34}
$$

Change of measure gives $\operatorname{Tr}(\sigma_k^{\rm alt})^{\otimes m}B\le e^{-A}$. Under each null the corresponding word score has a per-copy mean at least $r_m/2$ above the threshold per copy for large $m$, since $U_*=I+O(e_N+m^{-1/2})$. Bounded variance then gives $\operatorname{Tr}\rho_i^{\otimes m}(I-B)=O(1/(m r_m^2))$.

The two-outcome POVM on the observed Fock tensor power is

$$
\boxed{\ \{T,I-T\},\qquad T=B\,S_0(S_0+m^{-1}I)^{-1}B .\ }
\tag{35}
$$

The first outcome accepts the null. It costs at most $e^{-A}$ under the inactive label by $T\le B$. Since $B$ commutes with the active density power, its active cost is at most the cost of $T_0$. The loss in null acceptance is bounded by $2\sqrt{\operatorname{Tr}\rho_i^{\otimes m}(I-B)}$ by expanding $T_0-BT_0B=(I-B)T_0+BT_0(I-B)$ and applying Hilbert–Schmidt Cauchy–Schwarz. Thus both null constraints hold eventually at the stated level. All operators in (35) act on the two observed modes of each copy. The spectral bases used to construct the $T_i$ can be chosen in each copy's particle-number sectors, so the resulting effect also preserves those sectors. Letting $\eta\downarrow0$ proves the collective lower bound. With only $j$ retained, the same bound uses $T_0$ alone.

For the fixed orbital experiment use the diagonal bounds of (4) at $A=m\mu_*+\sqrt m\,x$ with converse margin $g=m^{1/4}$. Under both nulls the inactive lower tail tends to zero by (28). The centered active score obeys the bounded triangular-array normal limit with variance $\Sigma_{jj}$. At least one null attains $\mu_*$, while the other mean is no smaller and its variance has the same limit. Hence the largest active lower tail tends to $\Phi(x/\sigma_j)$ on rows with active $j$, with both threshold margins in (4). Squeezing at $x=\sigma_j z_\epsilon$ proves the orbital expansion. The same argument with one coordinate proves it for only $j$. With only $k$ retained, take the union of the two fixed-basis likelihood events at threshold $m(I+r_m/2)$. The two null rejection probabilities tend to zero by the inactive mean margin. The cost under $k$ is at most $2e^{-m(I+r_m/2)}$. This test is feasible in both experiments, and $\sqrt m\,r_m\to\infty$ gives the deletion assertion. [Proof, §5](proof.txt) · [Independent audit, §3](audit.txt)

## 13. The physical cutoff rates in the small-coupling collar

**Proposition 13.1 (Gibbs coherence and the joint cutoff bound).** Fix sufficiently small $t>0$, then sufficiently small $0<s<t$. Let $d_+$ be the uncut reference occupation of $u_+$. Choose $p_+\ne d_+$ sufficiently close to $d_+$ and $a>0$ sufficiently small, with $b$ fixed by $I_1(a)=I_2(b)$. Put

$$
n=N-4,\qquad y=\frac{2t}{\sqrt{\pi^2+4t^2}+\pi},\qquad
q_N=y^{2n},\qquad \lambda=12t,\qquad e_N=\lambda^{2n}.
\tag{36}
$$

The parameters can be chosen with $\lambda<1$ and $\lambda^3<y^2$. Near the positive tie, both cut Gibbs coherences have magnitude between $c_G q_N$ and $C_G q_N$. Their signed leading coefficients at the tie are distinct, and the two actual Gibbs densities fail to commute for all sufficiently large $N$ in this neighborhood. The symbol and density cutoff errors for both Gibbs labels, both Petz labels and the reference are $O(e_N)$, including their first derivatives in the moving parameters. The same bound holds for the errors in the centers (24) and their first derivatives.

*Proof.* For $\omega_k=(2k+1)\pi$, define $y_k=2t/(\sqrt{\omega_k^2+4t^2}+\omega_k)$ and $m_k=-iy_k/t$. Write $H_4(W)$ for the four-site prefix with onsite fields $w_l$ and bonds $\beta_1,\beta_2,t$. At $z=i\omega_k$, let $G_W(z)=(zI_4-H_4(W)-s^2m_kE_{44})^{-1}$, with $E_{44}$ the site 4 projection. Its finite analogue $G_{W,n}$ replaces $m_k$ by $m_{k,n}$, the $n$-step tail iterate from §6. The resolvent difference is $s^2(m_{k,n}-m_k)G_{W,n}E_{44}G_W$. In the fixed orbital basis the off-diagonal of a real symmetric site matrix is half the difference of its two site diagonals. Thus the factor of two in the Matsubara formula cancels this factor of one half. Using the tail formula in §6 and the uncut orbital diagonality gives

$$
\begin{aligned}
(K_{i,N})_{+-}
 &=(-1)^n q_N\,\mathcal B(W_i)+O(q_N^2+y_1^{2n}),\\
\mathcal B(W)
 &=s^2(y/t)(1+y^2)\operatorname{Re}\!\left[
             i\big(G_W(i\pi)_{14}^2-G_W(i\pi)_{24}^2\big)\right].
\end{aligned}
\tag{37}
$$

Both resolvent compressions have norm at most $1/\omega_k$. In the first term the finite resolvent may be replaced by the infinite one at cost $O(q_N^2)$ by a second use of the resolvent identity. For the higher terms the tail difference is bounded by $C(y_k/t)y_k^{2n}$, so factoring out $y_1^{2n}$ leaves a summable series. The estimate is uniform for real collar parameters. [Tail and Matsubara calculation, §5](../theory-rotor-jacobi-20261201/jacobi-joint-cutoff-critical-window.txt)

To check nonvanishing, set $z=i\pi$ and $S(W)=G_W(z)_{14}^2-G_W(z)_{24}^2$. Cofactors give

$$
S(W)=
\frac{(\beta_2t)^2[\beta_1^2-(z-w_1)^2]}
     {\det(zI_4-H_4(W)-s^2m_0E_{44})^2}.
\tag{38}
$$

Reversing all onsite fields is the negative of bipartite sign conjugation of the Hamiltonian. By $f(-H)=I-f(H)$ and $g(1-D)=g(D)$ in (1), both observed symbols transform as $K\mapsto I-S_{\rm o}KS_{\rm o}$ with $S_{\rm o}$ the site sign matrix. At $x_j=0$ the two prescribed symbols are both $K(p)$ and invariant under this transformation by complementarity. The local inverse therefore gives zero onsite fields at $W_j(p,0)$. For zero fields $S(W)$ is real, by bipartite symmetry at $z=i\pi$, so the bond directions have zero derivative of $\operatorname{Re}(iS)$ at this base.

At $s=0$ and $p_+=d_+(t,0)$ consider the onsite direction $\dot w$ that keeps both Gibbs diagonals fixed and gives unit derivative of both recovered site diagonals. The diagonal inverse calculation of Proposition 2.1 has the two Gibbs rows, the first recovered row divided by $t^4$, and the second recovered row less $A_{22}^2$ times the second Gibbs row divided by $t^6$. The right-hand side for the rescaled unknown $t^6\dot w$ is $(0,0,t^2,1)$. The limiting triangular matrix has last diagonal $-5/9216$, giving $t^6\dot w\to(0,0,0,-9216/5)$. At this base (38) yields

$$
\frac{\dot S}{S}=\frac{2z\dot w_1}{t^2-z^2}
             +2\sum_{l=1}^4(G_0(z))_{ll}\dot w_l,\qquad
t^{-4}S\ \longrightarrow\ \pi^{-6},\qquad
t^2\dot S\ \longrightarrow\ \frac{18432}{5}i\pi^{-7}.
\tag{39}
$$

The last limit uses $(G_0(i\pi))_{ll}\to1/(i\pi)$. Fix $t$ sufficiently small to give a nonzero derivative of $\operatorname{Re}(iS)$, then choose positive $s$ sufficiently small by continuity of the analytic inverse and (38). At $p_+=d_+(t,s)$, the onsite parts of the directions of curves 1 and 2 at zero are the unit-output direction multiplied by $V/2$ and $V$, respectively, by the logit derivative in (2). Thus the two derivatives of $\operatorname{Re}(iS(W_j(p,x)))$ at zero are nonzero in ratio $1:2$. Equation (2) gives $b/a\to1/\sqrt 2$ uniformly near $d_+$ as $a\to0$. Consequently the coefficients along the two curves at $a,b$, divided by $a$, approach nonzero quantities in ratio $1:\sqrt 2$ as $(p_+,a)\to(d_+,0)$ with $t,s$ fixed. They remain nonzero and distinct for sufficiently close $p_+$ and sufficiently small $a$, and the strict bounds persist near the chosen tie.

The Fock coherence equals $(K_{i,N})_{+-}$ by the one-particle block in §11. The differences of the two diagonal entries in those blocks tend to $p_+-p_-\ne0$. The off-diagonal commutator entry at order $(-1)^n q_N$ has coefficient $(p_+-p_-)(\mathcal B(W_2)-\mathcal B(W_1))$, nonzero at the tie. This establishes the Gibbs bound and noncommutation on the actual cut labels.

For the joint bound, extend the local chart analytically to a small complex neighborhood with $\|W_j\|\le t$, so the reference and input Hamiltonians, including their cuts, have norm at most $3t$. Scale all Hamiltonians by the complex parameter $\zeta$. For $\|\zeta H\|\le1/4$ the Neumann series gives

$$
\|f(\zeta H)-I/2\|\le
 \frac{e^{1/4}-1}{2(3-e^{1/4})}<1/8 .
$$

Expand the functions $g$ and $1/g$ in (1) about the half-identity on their respective carriers, with the transpose as the analytic extension of the real adjoint. The resulting expressions are uniformly bounded for $|\zeta|\le1/(12t)$. The degree-$l$ coefficients are sums of terms with $l$ nearest-neighbor or onsite Hamiltonian factors and coordinate compressions or inclusions. Any difference of observed entries requires a walk from site 1 or 2 to site $N+1$ and back to an observed site. The compressions and inclusions preserve site index, so this needs at least $2(N-1)$ Hamiltonian factors. Cauchy's estimate and summation at $\zeta=1$ give $O((12t)^{2(N-1)})$. Cauchy's estimate on a smaller complex parameter neighborhood gives the same bound for the first derivatives. This applies with the literal cut reference in (1). The two-mode Fock map is polynomial in the symbol, and the centers are smooth on the common gap, giving the asserted density and center estimates. Since $y/t>1/4$ for sufficiently small $t$, one may choose $t$ with $\lambda^3<y^2$. In particular $e_N^{3/2}=o(q_N)$ and $e_N^2=o(q_N)$. [Proof, §§2–3](proof.txt) · [Independent audit, §1](audit.txt)

## 14. Sharpness for one common physical bond deletion

**Theorem 14.1 (Critical coherence and switching activity).** Fix the admissible small-coupling collar and positive tie of Proposition 13.1. For every $0<\epsilon<1$ and every $\gamma>0$ there are moving $x_{1,m}\to a$, $x_{2,m}\to b$ and a common cutoff $N_m\to\infty$ such that $H_m^{\rm cut}(\epsilon)=mI+o(\sqrt m)$ on the full sequence. The active label $j_*$ on even rows and its complement on odd rows are the singleton active alternative in both the collective and orbital experiments. Here deleting that row's active alternative sends the correction relative to $mI$, divided by $\sqrt m$, to $+\infty$ on its parity, and deleting the other changes the exponent by $o(\sqrt m)$.

On an infinite subsequence of even rows, $\sqrt m\,\kappa_m^2\to\gamma$, and, with limits along that subsequence,

$$
0<c\gamma\le
\liminf\frac{H_m^{\rm cut}(\epsilon)-H_m^{\rm orb}(\epsilon)}{\sqrt m}
\le
\limsup\frac{H_m^{\rm cut}(\epsilon)-H_m^{\rm orb}(\epsilon)}{\sqrt m}
\le C\gamma .
\tag{40}
$$

A further subsequence has a strictly positive limiting normalized gap. For the actual measured offsets $d_{ij,m}=\sqrt m(\mu_{ij}-I)$ of §3, $\liminf F_{d_m}(0)>\epsilon$ on the designated critical subsequence. In particular the equality and one-sided measured-center criteria of Theorem 4.1 fail at critical coherence. The two actual Gibbs nulls are noncommuting for all sufficiently large rows.

*Proof.* At the fixed tie and cut $N$, write $h_N$ for the maximum coherence of the four Fock labels and $h_{j,N}$ for that of recovered label $j$. The bounds of Proposition 13.1 give $c_G q_N\le h_N\le C e_N$. Select column 2 when $h_{2,N}\ge M\max(q_N,h_{1,N})$, and column 1 otherwise, with $M>\max(2,4C_G\max(1,M_0))$. In selection 1 the recovered coherence of label 1 together with either Gibbs coherence controls $h_N$ up to a constant, since each Gibbs coherence is at least $c_G q_N$. In selection 2 the recovered coherence equals $h_N$ and dominates both Gibbs coherences with a strict margin over the $M_0$ threshold of Lemma 11.1. Pass to infinitely many volumes with one selected column $j_*$.

For each of these volumes choose the even integer nearest $\gamma^2/h_N^4$, then pass to a subsequence with these integers strictly increasing. On these rows take $N_m=N$ and $r_m=e_N^{1/2}$, set $j=j_*$ and let $k$ be the other label. Solve $I_k(x_{k,m})=I+r_m$ by strict increase in (2). Choose the active parameter by the exact root

$$
\min_i U_{ij}(x_{1,m},x_{2,m};N)
      = I-\frac{\sigma_j z_\epsilon}{\sqrt m}.
\tag{41}
$$

Both functions inside the minimum have derivative $I_j'(x_j)+O(e_N)$ in $x_j$, including the literal null contribution for $i=j$ by Proposition 5.1. On a fixed interval about the tie this derivative has a positive lower bound for large $N$. Their minimum inherits the same lower slope bound on increments, including where the minimizing null changes. At the tied active parameter the minimum differs from $I$ by $O(e_N)$, uniformly in the chosen inactive parameter near its tie. Continuity and the lower slope bound give a unique root there. The two parameter displacements are $O(e_N+m^{-1/2})$ in the active column and $O(r_m)$ in the inactive one.

Along these rows $m^{-1/2}=O(h_N^2)=O(e_N^2)$ and $\sqrt m\,r_m\to\infty$ since $h_N\le Ce_N$. The first derivative bound for the off-diagonals in Proposition 13.1 makes their changes from the fixed tie $O(e_N^{3/2})=o(q_N)$. Hence $\kappa_m/h_N\to1$, and the column selection bounds persist. In selection 1 the limiting one-particle likelihood ratios differ. In selection 2 the recovered coherence still dominates each Gibbs coherence by the required factor. Applying Lemma 11.1 to each actual pair in the active column gives

$$
c h_N^2\le U_{ij}-\mu_{ij}\le C h_N^2\qquad(i=1,2).
\tag{42}
$$

The same bounds hold for $U_*-\mu_*$ by taking minima on the two inequalities for $\mu_{ij}$. This permits different minimizing nulls for the two centers. The positive lower constant is for the fixed tie. Rounding the even integers gives $\sqrt m\,h_N^2\to\gamma$, and (36) bounds the critical volumes by

$$
\frac{\log m}{8\log(1/y)}-O(1)
\ \le N_m-4\le\
\frac{\log m}{8\log(1/\lambda)}+O(1).
\tag{43}
$$

On every remaining even row take the same $j=j_*$, and on odd rows take its complement. Choose $N_m$ with $e_{N_m}\le m^{-1}$ and set $r_m=m^{-1/4}$, using the same root for $I_k$ and the same calibration (41). The normalized coherence $\sqrt m\,\kappa_m^2$ tends to zero on these remaining rows. In all rows (28) holds, and the active uncut mean differs from $I$ by $o(r_m)$ while the other is $I+r_m$. The corresponding half-line labels come from the same fixed inverse chart and are diagonal in the same orbitals. Their cut labels use solely the common deletion and its reference Petz recovery. Noncommutation follows from Proposition 13.1.

Combining (29) with (41) gives the stated collective expansion and the deletion assertions on the full sequence. Along the designated even rows the normalized gap is $\sqrt m(U_*-\mu_*)+o(1)$, so (42) proves (40). Boundedness and the positive lower bound give the further convergent subsequence. For $F_{d_m}(0)$ both inactive offsets tend to $+\infty$. With the same active Gaussian variance in either row, its largest remaining lower tail is

$$
F_{d_m}(0)=
  \Phi\!\left(z_\epsilon+\frac{\sqrt m(U_*-\mu_*)}{\sigma_j}\right)
  +o(1).
\tag{44}
$$

The strict liminf follows from (42) on the critical subsequence. On the remaining rows (26) gives $\sqrt m(U_*-\mu_*)\to0$, so $F_{d_m}(0)\to\epsilon$ there. The full-sequence limsup exceeds $\epsilon$ even though the normalized collective correction tends to zero, violating both proposed extensions of Theorem 4.1 at $x_*=0$. Its subcritical condition $\sqrt m\,\kappa_m^2\to0$ already gives the measured-center crossing, by choosing a margin $1+m\kappa_m^2\ll g\ll\sqrt m$ in (4). The physical sequence therefore establishes sharpness, for this class, of the $o(m^{-1/4})$ coherence condition for the fixed orbital readout. [Proof, §6](proof.txt) · [Independent audit, §4](audit.txt)

**Corollary 14.2 (Identity transport on the critical rows).** The trace distance of the cut and uncut reference tensor powers tends to one along the designated critical subsequence. For general rows in this small-coupling collar, $\sqrt m\,q_{N_m}\to0$ is necessary for all-five identity transport, and $\sqrt m\,e_{N_m}\to0$ is sufficient.

*Proof.* Section 6 gives a nonzero leading reference hopping error of order $q_N$ and the tensor fidelity comparison for each label. On the designated rows, $\sqrt m\,q_N$ is asymptotic to $\gamma q_N/h_N^2$ and diverges because $h_N\le Ce_N$ and $e_N^2=o(q_N)$. The necessary and sufficient scale bounds follow from the reference lower bound and the joint upper bound of Proposition 13.1, respectively, in (12). Also $\kappa_m\le CB_m$, so (40)'s critical rows cannot satisfy $\sqrt m B_m^2\to0$, the hypothesis for the linearized centers in Proposition 5.2. [Independent audit, §5](audit.txt)

## 15. Open critical regime, sources and verification

**Open problem 15.1 (Two finite alternative offsets at critical coherence).** Determine the collective second-order law when $\sqrt m\,\kappa_m^2\to\gamma>0$ and both alternative columns have finite offsets. This includes the case where all four $\sqrt m(\mu_{ij}-I)$ and all four $\sqrt m(U_{ij}-I)$ converge to finite limits. The proof of Theorem 12.1 uses $\sqrt m\,r_m\to\infty$ to ensure that the projection in (34) loses $o(1)$ null acceptance. The two-finite-offset regime removes this margin. The critical construction also leaves the leading recovered-coherence asymptotics open. [Independent audit, §§4–6](audit.txt)

The finite ordinary fermionic Gaussian Petz rule in (1) is literature-attested by Swingle and Wang, *Recovery Map for Fermionic Gaussian Channels*, §I Eq. (7) and §III. The half-line identification uses Proposition 2.1. The binary likelihood law and projection construction in §12 are literature-attested by Ke Li, *Second-Order Asymptotics for Quantum Hypothesis Testing*, Ann. Statist. 42 (2014), 171–189, §3.2 and Theorem 5. The residual bounds for these columns, the separated compound POVM argument, and the bond-deletion critical construction in §§11–14 are repo-derived. [Swingle–Wang, Eq. (7)](https://arxiv.org/html/1811.04956v3#S1.E7) · [Li, arXiv:1208.1400v3](https://arxiv.org/pdf/1208.1400v3) · [Local proof](proof.txt) · [Independent audit](audit.txt)

The local proof and the subsequent independent audit supply the mathematical inputs. The present preparation uses the canonical theory-volume append template and integrates the audit's likelihood-ratio equality conditions and moving-variance bound into the proofs. The audit reports a 145-decimal finite-tail cross-check of the first-pole coefficients and the Gibbs commutator. It supports those finite checks, while the analytic proof gives the half-line and second-order limits. [Audit, §6](audit.txt)

## 追加锚（本行以下为增补区）

## 16. Critical coherence with two finite alternative offsets

Use the cut experiment of §§2–3 and the measured and Umegaki centers $\mu_{ij}$ and $U_{ij}$ in (24). In §§16–22 the one-particle Fock sector is ordered as $(u_-,u_+)$, with $u_-$ the common limiting high orbital. Write $\Pi$ for pinching in the fixed orbital occupation basis. The coherence convention is

$$
\kappa_m=\max_{S\in\{\rho_1,\rho_2,\sigma^{\rm alt}_1,\sigma^{\rm alt}_2\}}
                       \|S-\Pi S\|_{\rm op}.
\tag{45}
$$

The norm here is the operator norm on the full two-mode Fock density. Gauge invariance leaves a single off-diagonal entry and its conjugate in the one-particle block, so each norm in (45) equals the absolute value of that entry. Let $H_m^{\rm orb}(\epsilon)$ denote the optimization in §3 restricted to the fixed occupation-word algebra. Both exponents evaluate the actual cut densities.

For the positive tie in §2 let $Z\sim N(0,\Sigma)$ with $\Sigma$ from (25). Use $F_d$ and $x_\epsilon(d_i)$ from §4 and write $x_0=x_\epsilon((0,0))$. The covariance has determinant $V^2a^2b^2>0$. For a finite row, increasing any one coordinate strictly increases its crossing. At the old threshold, increasing that coordinate removes from the rejection event a rectangle of positive Gaussian probability on which the other coordinate accepts. A common translation of the offsets translates the crossing by the same amount.

**Theorem 16.1 (A physical gap with two finite alternative offsets).** For every $0<\epsilon<1$ and $\gamma>0$, there is a sequence of strictly increasing integer copy counts $m$ and cut volumes $N=N_m\to\infty$ in the connected Jacobi collar of §2. The two inputs are Gibbs states and the two alternatives are their ordinary Petz recoveries, formed with the same bond deletion in the inputs and reference. Their uncut observed symbols are diagonal in the fixed orbitals and converge to the positive tie, and the actual cut Gibbs densities have a nonzero commutator for all sufficiently large rows. On this sequence,

$$
\sqrt m\,\kappa_m^2\longrightarrow\gamma,\qquad
d_{ij}=\lim_m\sqrt m(\mu_{ij}-I)\in\mathbb R,\qquad
D_{ij}=\lim_m\sqrt m(U_{ij}-I)\in\mathbb R.
\tag{46}
$$

For some null $i_*$ and a fixed finite $M>0$, the measured offsets are exactly $(0,0)$ in row $i_*$ and $(M,M)$ in the other row, already at each sufficiently large row before passage to the limit. The four Umegaki offsets are given in (51) below.

There is an explicit accepting projection for which the worst null rejection is at most $\epsilon$ and each actual alternative acceptance is at most $\exp[-mI-\sqrt m(x_0+\eta)]$, for some $\eta>0$ and all sufficiently large rows. In particular,

$$
H_m^{\rm orb}(\epsilon)=mI+\sqrt m\,x_0+o(\sqrt m),\qquad
\liminf_m\frac{H_m^{\rm cut}(\epsilon)-H_m^{\rm orb}(\epsilon)}{\sqrt m}
   \ge \eta.
\tag{47}
$$

Deleting either alternative strictly increases the collective exponent on the $\sqrt m$ scale, with a finite upper bound on the normalized increase. Sections 17–18 prove the calibration and gain, and §20 proves the deletion assertions. The general joint converse is Theorem 19.1. Theorem 21.1 gives the matching Umegaki-centered law under a relative-orbital hypothesis.

## 17. Exact calibration of the physical cut centers

Fix $t$ small and then $0<s<t$ small as in Proposition 13.1. Use its $n=N-4$, $q_N=y^{2n}$, $\lambda=12t$, $e_N=\lambda^{2n}$, with $\lambda<1$ and $\lambda^3<y^2$. Use the inverse in Proposition 2.1 for each input separately. At every cut use (1) with $D_N=f(H_{0,N})$ and $B_N=E^*D_NE$, so both recovery factors use the cut reference. The deleted bond is $(N,N+1)$ for the reference and both perturbed Hamiltonians. Shrink the chart to retain positive bonds before deletion and the common density gap. In particular, for any actual two-mode symbol $K$, the fixed occupation law in vacuum, high single, low single, double order is

$$
\big(\det(I-K),\ K_{--}-\det K,\ K_{++}-\det K,\ \det K\big).
$$

These probabilities include the squared coherence through the determinants.

First freeze the two uncut pairs at $(K(p),K(q_1(a)))$ and $(K(p),K(q_2(b)))$, with the distinct $p_+$ and small positive tied shifts of Propositions 2.2 and 13.1. Write $W_1^0,W_2^0$ for their inverse images. At these frozen parameters let $h_N$ be the maximum of the four cut coherences in the norm (45). By (37) the Gibbs off-diagonals are $(-1)^nq_N\mathcal B(W_i^0)+o(q_N)$. The cofactor direction calculation (38)–(39) makes the derivative in the second logit direction twice that in the first, with both nonzero at the reference. The two tie shifts satisfy $b/a\to 1/\sqrt2$ as $a\downarrow0$, since $I_j''(0)=V\|v_j\|^2$. Thus the ratio of absolute Gibbs coefficients tends to $\sqrt2$ as $p_+$ approaches the reference and $a$ approaches zero with $t,s$ fixed. Choose $p_+$ distinct from and sufficiently near the reference occupation and $a>0$ sufficiently small so that $0<|\mathcal B(W_1^0)|<|\mathcal B(W_2^0)|$. The one-particle Fock block is $K-\det(K)I_2$, so this is also its coherence asymptotic. Proposition 13.1 then gives $c q_N\le h_N\le C e_N$.

Round $\gamma^2/h_N^4$ to the nearest integer $m_N$. Pass to a subsequence of volumes on which the counts strictly increase and the signed coherences of the two frozen Gibbs densities and the two frozen recoveries, divided by $h_N$, converge to $r_1,r_2,s_1,s_2$, respectively. This is possible since $h_N\to0$ and the normalized vector is in $[-1,1]^4$. Its maximum absolute coordinate is 1. Both $r_i$ are zero or both are nonzero with distinct absolute values, by the ratio of the Gibbs coefficients. Write $(\alpha,\beta)$ and $(\alpha_j,\beta_j)$ for the limiting null and alternative one-particle block diagonals in the chosen order. They satisfy

$$
\begin{aligned}
\alpha&=p_-^2,\qquad \beta=p_+^2,\qquad \Delta=\alpha-\beta=p_--p_+>0,\\
\alpha_j&=q_{j,-}(1-q_{j,+}),\qquad \beta_j=q_{j,+}(1-q_{j,-}),\\
\Delta_j&=\alpha_j-\beta_j>0,\qquad c_j=\sqrt{\alpha\beta/(\alpha_j\beta_j)},
\end{aligned}
$$

where $q_j$ is evaluated at the tie and the positivity of $\Delta_j$ follows by taking the shifts small. Select a pair $(i_*,j_*)$ for which $r_{i_*}^2\ne c_{j_*}^2s_{j_*}^2$. If both null limits vanish, one recovered limit has absolute value 1 and its column supplies the pair. Otherwise a single recovered column cannot match both null magnitudes.

Let $i_o$ be the other null label. Use $x_1,x_2$ for the two recovered logit shifts, keep the uncut null of $i_*$ equal to $K(p)$, and give $i_o$ the uncut null $K(p+z)$ with $z=(z_+,z_-)$. For each label the prescribed pair determines its one physical input through the same local inverse. In the order $(i_*,1),(i_*,2),(i_o,1),(i_o,2)$, the uncut four-center Jacobian at $(a,b,0,0)$ in the variables $(x_1,x_2,z_+,z_-)$ is

$$
\mathcal J=
\begin{pmatrix}
I'_1(a)&0&0&0\\
0&I'_2(b)&0&0\\
I'_1(a)&0&-a&0\\
0&I'_2(b)&-b&-b
\end{pmatrix}.
\tag{48}
$$

The last two columns use the derivative of Bernoulli relative entropy in its first mean, $\operatorname{logit}(p_\ell)-\operatorname{logit}(q_{j,\ell})$. Its determinant is $I'_1(a)I'_2(b)ab>0$.

The $O(e_N)$ cutoff estimate in $C^1$ applies to all four calibration variables. To see this for the two extra null means, extend the prescribed pairs and the local inverse to a smaller common complex neighborhood of the tie with $\|H_0+W_i\|\le3t$, also for the cuts. Use transpose in the complex extension of (1). Scaling the Hamiltonians by $\zeta$, the series for $f$, $g$ and $1/g$ in Proposition 13.1 give uniform operator bounds on $|\zeta|\le1/(12t)$. All Taylor coefficients of the observed cut and uncut symbols agree below degree $2(N-1)$. A walk seeing the deleted bond must reach site $N+1$ from site 1 or 2 and return to one of those sites, and the intermediate coordinate compressions and inclusions preserve the site index. Cauchy's estimate in $\zeta$, then the estimate for the four parameter derivatives on a smaller neighborhood, give the claimed $C^1$ error for the symbols. Equation (23) and the common density gap give it for the measured centers.

For any fixed finite $M>0$, the cut center equation is

$$
\mu_{i_*j}=I,\qquad \mu_{i_oj}=I+M/\sqrt m,\qquad j=1,2 .
\tag{49}
$$

At the tie parameters the residual of the cut equation is $O(e_N+M/\sqrt m)$. Precondition the cut equation by $\mathcal J^{-1}$ and subtract the preconditioned residual from the parameter vector. The resulting map has derivative of norm less than $1/2$ on a fixed small ball about the tie for large $N$, by continuity and the $C^1$ estimate. The concentric ball of twice the norm of the preconditioned residual at the tie is mapped into itself. The contraction gives an exact solution with displacement $O(e_N+m^{-1/2})$ for fixed $M$.

Every uncut pair is diagonal throughout this chart, so the derivatives of the cut coherences are $O(e_N)$. Because $m^{-1/2}=O(h_N^2)=O(e_N^2)$, the change in each coherence is $O(e_N^2)=o(q_N)$. It follows that all four normalized limits survive the calibration, $\kappa_m/h_N\to1$, and $\sqrt m\,\kappa_m^2\to\gamma$. The two Gibbs one-particle diagonal differences tend to $\Delta$. Their actual commutator entry in $(u_-,u_+)$ order is

$$
(-1)^nq_N\,\Delta\big(\mathcal B(W_2^0)-\mathcal B(W_1^0)\big)+o(q_N).
$$

This is nonzero for all sufficiently large rows.

**Proposition 17.1 (All four Umegaki offsets).** Put $g=\log(\alpha/\beta)$ and $g_j=\log(\alpha_j/\beta_j)$. The limits $L_{ij}=\lim_m\sqrt m(U_{ij}-\mu_{ij})$ on the calibrated sequence are

$$
L_{ij}=\gamma\left[
   \frac{g-g_j}{\Delta}\,r_i^2
  +\frac{\beta/\beta_j-\alpha/\alpha_j}{\Delta_j}\,s_j^2
  +\Delta g_j\left(\frac{r_i}{\Delta}-\frac{s_j}{\Delta_j}\right)^2
  \right].
\tag{50}
$$

They are nonnegative and independent of the fixed $M$ in (49). In row order $(i_*,i_o)$ the offset array is

$$
D=\begin{pmatrix}
L_{i_*1}&L_{i_*2}\\
M+L_{i_o1}&M+L_{i_o2}
\end{pmatrix}.
\tag{51}
$$

In column 1 the quadratic form in (50) is positive definite. In column 2 it is $\gamma(g/\Delta)(r_i-c_2s_2)^2$, with a genuine zero direction. In particular the selected pair has strictly positive $L_{i_*j_*}$.

*Proof.* Expand at the moving diagonal entries of the two blocks. A real one-particle block with entries $a_m>b_m$ and coherence $w_m$ has eigenvalues $a_m+w_m^2/(a_m-b_m)+O(w_m^4)$ and $b_m-w_m^2/(a_m-b_m)+O(w_m^4)$. Its high eigenvector rotates by the signed angle $w_m/(a_m-b_m)+O(w_m^3)$ toward the low orbital. In aligned eigenvalue relative entropy the eigenvalue derivatives are $\log(p/q)+1$ and $-p/q$. This gives the first two terms of (50). The rotation contribution to $U_{ij}$ is exactly the null eigenvalue difference times the alternative high-to-low log ratio times the squared sine of the relative angle, by taking the diagonal expectations of the rotated alternative log. The scalar sectors cancel in $U_{ij}-\mu_{ij}$. The uniform block gaps control the remainders, and $\sqrt m\,h_N^2\to\gamma$ gives the third term and the limit. The diagonals and normalized coherences in this formula are independent of $M$. Nonnegativity follows by pinching data processing.

For column 1, the two limiting high and low likelihood ratios differ by a factor $e^a$. The uniform lower bound in Lemma 11.1 gives $L_{i1}\ge c\gamma(r_i^2+s_1^2)$. In column 2 the two ratios both equal $c_2$, so $\Delta_2=\Delta/c_2$ and $g_2=g$. Substitution yields the stated square, which is positive for the selected pair when $j_*=2$. Equation (49) now gives (51).

## 18. Exact alternative costs for the collective projection

On each copy project onto the vacuum, one-particle and double-occupation sectors. Fix a pattern with $l$ one-particle slots. Their Schur–Weyl decomposition, with $r=0,\ldots,\lfloor l/2\rfloor$, is

$$
(\mathbb C^2)^{\otimes l}
 =\bigoplus_r\big[(\det)^r\operatorname{Sym}^{d}(\mathbb C^2)\big]\otimes\mathcal M_{l,r},
\qquad
d=l-2r,\qquad
\dim\mathcal M_{l,r}=\binom lr-\binom l{r-1}.
\tag{52}
$$

Here $(\det)^r$ denotes the one-dimensional determinant representation and $\binom l{-1}=0$. The spin is $d/2$. A one-particle block $A_0$ acts as $(\det A_0)^r\operatorname{Sym}^d A_0$ on the spin space and as identity on the multiplicity. The rank formula follows by counting fixed excitation weights on the two sides of (52). In addition to the pattern and spin, measure the total number $v$ of low fixed-orbital occupations on the single slots. This observable commutes with the spin projections and restricts to $r+K$, with $K\in\{0,\ldots,d\}$ the excitation observable in the fixed basis of $\operatorname{Sym}^d(\mathbb C^2)$. The joint projections form a PVM on the actual observed tensor Fock space and preserve the particle number on each copy. The pattern and $v$ determine the four orbital occupation counts. [Keyl–Werner, arXiv:quant-ph/0102027v1](https://arxiv.org/abs/quant-ph/0102027v1)

Conditional on pattern and spin, the spin density is proportional to $\operatorname{Sym}^d A_0$. With $J_u=\operatorname{diag}(1,e^u)$ in fixed orbital order, multiplicativity and trace cyclicity give

$$
\mathbb E_{A_0}(e^{uK}\mid \text{pattern},r)
=\frac{\operatorname{tr}_{\rm spin}\operatorname{Sym}^d(J_u^{1/2}A_0J_u^{1/2})}
       {\operatorname{tr}_{\rm spin}\operatorname{Sym}^d A_0}.
\tag{53}
$$

Suppose the diagonal of $A_0$ is $(a_m,b_m)\to(\alpha,\beta)$ and its coherence $w_m$ obeys $\sqrt m\,|w_m|^2\to G$. For $|u|\le u_0=\frac12\log(\alpha/\beta)$, the top tilted eigenvalue is
$a_m+e^u|w_m|^2/(a_m-e^u b_m)+O(|w_m|^4)$. The ratio of the smaller to larger eigenvalue is bounded away from 1 on this interval. The trace of the symmetric power equals the top eigenvalue to power $d$ times a truncated geometric sum with bounded log, including when $d=0$. Because $d\le m$, (53) gives, uniformly in pattern and spin,

$$
\frac{\log\mathbb E_{A_0}(e^{uK}\mid\text{pattern},r)}{\sqrt m}
=\frac d m\,G\,\psi_*(u)+o(1),\qquad
\psi_*(u)=\frac{e^u}{\alpha(\alpha-e^u\beta)}-\frac1{\alpha\Delta},
\qquad
\psi_*'(0)=\Delta^{-2}.
\tag{54}
$$

Under a null, one may couple pattern and spin with a measurement of the excitation $k$ in its own eigenbasis. This leaves the pattern and spin marginal unchanged. Given that block, $k$ has a truncated geometric law with ratio bounded away from 1, so $k=O_{\Pr}(1)$ uniformly. The high-minus-low eigen-orbital count is $d-2k$. It is a sum of $m$ bounded iid variables in that row, with one-copy mean $\Delta_i$, the moving difference of the two null one-particle eigenvalues. Thus

$$
d=m\Delta_i+O_{\Pr}(\sqrt m),\qquad d/m\longrightarrow\Delta
\quad\text{in probability under null }i.
\tag{55}
$$

For the fixed-orbital PVM, (54) and exponential Markov bounds at small fixed tilts of both signs give $K/\sqrt m\to\gamma r_i^2/\Delta$ in null $i$ probability. Indeed, on $|d/m-\Delta|$ sufficiently small, the derivative of the limiting normalized log moment at zero is arbitrarily close to $\gamma r_i^2/\Delta$. For each fixed positive tolerance a tilt of each sign makes the corresponding conditional tail decay exponentially at speed $\sqrt m$. Equation (55) controls the other blocks.

Write $L_{ij}^{(m)}$ for the likelihood sum from §3 evaluated on the counts of a refined outcome, and set

$$
F_{ij}^{\rm diag}=\operatorname{diag}_w\sqrt{P_i(w)/Q_j(w)},\qquad
\widetilde\sigma_{ij}=F_{ij}^{\rm diag}\,\sigma_j^{\rm alt}\,F_{ij}^{\rm diag}.
$$

The tilted density has diagonal $P_i$ and trace one. The tensor of $F_{ij}^{\rm diag}$ is scalar on each joint projection because the counts are fixed there. Thus for every refined outcome $\omega$ the actual alternative probability obeys the exact identity

$$
\Pr_{\sigma_j^{\rm alt}}(\omega)
  =e^{-L_{ij}^{(m)}(\omega)}\,\Pr_{\widetilde\sigma_{ij}}(\omega),
\tag{56}
$$

where the probabilities use the respective $m$-fold powers. In the one-particle block the tilt multiplies the coherence by a factor tending to $c_j$.

For the selected pair put $G_R=\gamma r_{i_*}^2$, $G_S=\gamma c_{j_*}^2s_{j_*}^2$, $k_R=G_R/\Delta$ and $k_S=G_S/\Delta$. These last two constants differ. Define

$$
\begin{aligned}
\delta&=|k_R-k_S|/4,\qquad C_\psi=\tfrac12\max_{|v|\le u_0}|\psi_*''(v)|,\\
u&=\operatorname{sgn}(k_R-k_S)\min\left\{u_0,
            \frac{|k_R-k_S|-\delta}{2(1+\Delta G_SC_\psi)}\right\},\\
B_*&=u k_R-|u|\delta-\Delta G_S\psi_*(u),\\
\delta_d&=\min\{\Delta/4,B_*/[8(1+G_S|\psi_*(u)|)]\},
\qquad \tau=B_*/4.
\end{aligned}
\tag{57}
$$

Taylor's bound and $\psi_*'(0)=\Delta^{-2}$ give $B_*\ge |u|(|k_R-k_S|-\delta)/2>0$. Let $G_i$ be the full outcome space for $i\ne i_*$, and put

$$
G_{i_*}=\{|d/m-\Delta|\le\delta_d,\ |K/\sqrt m-k_R|\le\delta\}.
$$

Its null $i_*$ probability tends to one. For the $\widetilde\sigma_{i_*j_*}$ probability, condition on each pattern and spin with $|d/m-\Delta|\le\delta_d$. On $G_{i_*}$ one has $uK/\sqrt m\ge u k_R-|u|\delta$. Applying (54) with $G_S$ gives a normalized log probability bound of $-B_*+B_*/8+o(1)$, uniformly over those blocks. Averaging gives $\Pr_{\widetilde\sigma_{i_*j_*}}(G_{i_*})\le e^{-2\tau\sqrt m}$ for all sufficiently large rows. This estimate includes a zero coherence limit on either side.

Let $\tau_{ij}$ be $\tau$ on $(i_*,j_*)$ and zero elsewhere. At a real threshold $A$ accept the union over $i$ of refined outcomes in $G_i$ satisfying

$$
L_{ij}^{(m)}\ge A+\log 2-\sqrt m\,\tau_{ij},\qquad j=1,2 .
\tag{58}
$$

For each $i,j$, (56) bounds the cost of the $i$-th accepting set against actual alternative $j$ by $e^{-A-\log 2+\sqrt m\,\tau_{ij}}\Pr_{\widetilde\sigma_{ij}}(G_i)$. The selected-pair bound and the trivial probability bound for the other pairs make every term at most $e^{-A}/2$ for all large rows. The projection therefore costs at most $e^{-A}$ against each actual alternative.

Under null $i$, summing the PVM over $r$ restores the fixed-orbital count distribution. The two log likelihood sums use the same counts. The bounded one-copy scores have centered covariance tending to (25), so their joint centered law divided by $\sqrt m$ tends to $Z$ by the bounded triangular-array CLT. Taking only the $i$-th accepting set under its null in (58), the limiting upper bound on worst rejection at $A=mI+\sqrt m\,x$ is

$$
\max_i\Pr\{\min_j(Z_j+d_{ij}+\tau_{ij})<x\}.
\tag{59}
$$

Each Gaussian boundary has zero mass and the event discarded from the selected null has probability $o(1)$. Let $x_\tau=x_\epsilon((\tau_{i_*1},\tau_{i_*2}))>x_0$ by the strict coordinate effect in §16. Fix

$$
\eta=(x_\tau-x_0)/2,\qquad
M>1+\max\{x_\tau-x_0,\ \max_j L_{i_*j}\}.
\tag{60}
$$

These choices use only the frozen limits and the tie, since Proposition 17.1 is independent of $M$. At $x=x_0+\eta$ both rows of (59) are strictly below $\epsilon$. The projection (58) consequently satisfies both error requirements for all sufficiently large rows of the calibrated sequence.

For the restricted orbital problem, the union of the two ordinary likelihood acceptance sets at margin $\log 2$ gives the classical direct bound. For any feasible orbital effect, the accepted $P_i^{\otimes m}$ mass on $\{L_{ij}^{(m)}\le A-m^{1/4}\}$ is at most $e^{-m^{1/4}}$ by change of measure. The union over $j$ thus gives a converse with error at most $2e^{-m^{1/4}}$. The same joint CLT and strict crossings give the coefficient $\min\{x_0,x_0+M\}=x_0$. This proves (47). At $x=x_0+\eta$ the fixed-orbital Gaussian rejection exceeds $\epsilon$, while the collective projection attains level $\epsilon$.

## 19. The joint converse at the Umegaki centers

**Theorem 19.1 (Joint collective converse at the positive tie).** For actual cut labels in the collar converging to the positive tie of §2 with all four $D_{ij}$ in (46) finite, at every real $x$,

$$
\begin{aligned}
\liminf_m\pi_m(mI+\sqrt m\,x)&\ge F_D(x),\\
\limsup_m\frac{H_m^{\rm cut}(\epsilon)-mI}{\sqrt m}
    &\le \min_i x_\epsilon(D_i)\qquad(0<\epsilon<1).
\end{aligned}
\tag{61}
$$

Only convergence to the tie and the finite Umegaki offsets are required here. In particular the coherence need only tend to zero for the block estimates in the proof.

*Proof.* Use the central blocks $B$ of the pattern and spin decomposition (52), prior to resolving the fixed-orbital excitation. The four state powers are block diagonal, so compressing an arbitrary effect $T$ to these blocks preserves its risks. Write $R_i(B)$ and $S_j(B)$ for the maximum eigenvalues of the actual null and alternative in the block, including the scalar sector and determinant factors. The density on the multiplicity is the identity times the spin density, with each spin eigenvalue repeated. Let $g_i$ and $g'_j$ be the moving one-particle high-to-low log ratios for the null and alternative. They are uniformly bounded above and away from zero. If $K_j$ is the excitation in alternative $j$'s eigenbasis, its density in the block is $S_j(B)e^{-g'_jK_j}$ on the spin space, tensored with the multiplicity identity. Use the null and alternative high eigenvectors $e_i,f_j$ to define

$$
t_{ij}=1-|\langle e_i,f_j\rangle|^2,\qquad
Y_{ij}(B)=\log(R_i(B)/S_j(B))+d g'_j t_{ij}.
\tag{62}
$$

The angles between the high lines and the fixed high orbital are $O(\kappa_m)$ by the two-dimensional eigenprojection formula and the positive block gaps. Hence $t_{ij}=O(\kappa_m^2)$.

In a null spin number vector of excitation $k$, the diagonal expectation of $K_j$ is $d t_{ij}+(1-2t_{ij})k$. The squared norm of its off-diagonal action on the vector is

$$
t_{ij}(1-t_{ij})\big[(k+1)(d-k)+k(d-k+1)\big].
$$

These are the squared matrix elements of the spin raising and lowering terms, obtained by counting one-orbital flips in the normalized symmetric tensor basis. Taking the conditional null expectation with the truncated geometric law of $k$ gives $\mathbb E_i[(K_j-d t_{ij})^2\mid B]\le C(1+d t_{ij})$. The expectation is the trace of the squared operator against the conditional null, and the bound uses the first two geometric moments. Thus for every fixed $z>0$ the individual spectral probability obeys

$$
\Pr_i\bigl(|g'_j(K_j-d t_{ij})|>z\sqrt m\mid B\bigr)
   \le C_z(1/m+\kappa_m^2)
\tag{63}
$$

uniformly in $B$.

Fix $i$, $A=mI+\sqrt m\,x$, and $z>0$. In each block with $\min_jY_{ij}(B)\le A-z\sqrt m$, choose one witnessing alternative $j$. Let $P_B$ be the spectral projection of that $K_j$ where $g'_j(K_j-d t_{ij})\le z\sqrt m/2$. The alternative block density dominates $R_i(B)e^{-A+z\sqrt m/2}P_B$, and the null block density $\rho_{i,B}=\rho_i^{\otimes m}|_B$ is at most $R_i(B)I_B$. For any effect with both costs at most $e^{-A}$, summing $\operatorname{Tr}(T_B P_B\rho_{i,B} P_B)$ over the indicated blocks therefore gives at most $2e^{-z\sqrt m/2}$. The sum of the null mass outside the corresponding $P_B$ is at most $C_z(1/m+\kappa_m^2)$ by (63).

Decompose $\sqrt{T_B}\sqrt{\rho_{i,B}}$ by inserting $P_B+(I_B-P_B)$ between the factors and use the Hilbert–Schmidt triangle inequality on the orthogonal sum of the indicated blocks. The full accepted null weight on their union is bounded by the square of the sum of the square roots of the last two bounds, hence by $o(1)$. This uses the same $T$ for both alternative costs, with one spectral projection per assigned block. Maximizing over nulls and minimizing over feasible effects gives

$$
\pi_m(A)\ \ge\
   \max_i\Pr_i\{\min_jY_{ij}(B)\le A-z\sqrt m\}-o(1).
\tag{64}
$$

For the joint law in (64), couple the block under null $i$ with its eigen-orbital counts as in (55). Let $S_{ij}^{\rm eig}$ be the sum of the classical log ratios for the one-copy eigenvalue lists, both indexed by vacuum, high single, low single and double. Both $j$ use the same null eigen-orbital counts. There are $r+k$ low and $r+d-k$ high single outcomes, so exactly

$$
S_{ij}^{\rm eig}=\log(R_i(B)/S_j(B))+(g'_j-g_i)k .
$$

With $\lambda(\cdot)$ denoting the eigenvalue list in that indexing, the actual one-copy center is

$$
U_{ij}=D\bigl(\lambda(\rho_i)\,\|\,\lambda(\sigma_j^{\rm alt})\bigr)
                              +\Delta_i g'_j t_{ij}.
\tag{65}
$$

Indeed the rotated log-alternative expectation in the high null orbital is below its aligned value by $g'_j t_{ij}$, while the low null orbital expectation is greater by the same amount. Weighting these changes by the null eigenvalues gives the term in (65).

By $k=O_{\Pr}(1)$ and (55), the difference between $Y_{ij}(B)-mU_{ij}$ and $S_{ij}^{\rm eig}-\mathbb E_iS_{ij}^{\rm eig}$ is $O_{\Pr}(1+\sqrt m\,\kappa_m^2)$. After scaling by $\sqrt m$ this error tends to zero in probability. The two one-copy eigenvalue scores have bounded third moments and limiting covariance (25), since the eigenvalue lists approach their fixed common-orbital limits. Their joint triangular-array CLT gives

$$
\left(\frac{Y_{ij}(B)-mI}{\sqrt m}\right)_{j=1,2}
      \ \Longrightarrow\ (Z_j+D_{ij})_{j=1,2}
\quad\text{under null }i.
\tag{66}
$$

Passing to the limit in (64), then sending $z\downarrow0$, gives (61)'s first bound. The strict crossings in §4 and the threshold equivalence in §3 yield its exponent bound. The lower union in (64) uses both joint coordinates. With finite offsets and positive Gaussian density, its crossing is strictly below each single-coordinate crossing for that row.

## 20. Strict gain from deleting either alternative

**Corollary 20.1 (One retained alternative).** Under the hypotheses of Theorem 19.1, let $H_m^{(j)}(\epsilon)$ denote the exponent when only alternative $j$ is retained and both nulls are still tested. Then

$$
H_m^{(j)}(\epsilon)=mI+\sqrt m\,B_j+o(\sqrt m),\qquad
B_j=\min_i D_{ij}+\sqrt{\Sigma_{jj}}\,\Phi^{-1}(\epsilon).
\tag{67}
$$

For the physical sequence of Theorem 16.1 and either $j$,

$$
0<B_j-\min_i x_\epsilon(D_i)
 \le \liminf_m\frac{H_m^{(j)}(\epsilon)-H_m^{\rm cut}(\epsilon)}{\sqrt m}
 \le \limsup_m\frac{H_m^{(j)}(\epsilon)-H_m^{\rm cut}(\epsilon)}{\sqrt m}
 \le B_j-x_0-\eta<\infty .
\tag{68}
$$

*Proof.* The single-coordinate form of (64) and (66) gives the converse in (67). For the direct bound, in each block $B$ project for null $i$ onto eigenvalues of the retained alternative at most $R_i(B)e^{-A}/[2(m+1)]$. The spin rank is at most $m+1$, and $\sum_B(\dim\mathcal M_{l,r})R_i(B)\le1$ because each block's null trace is at least its repeated top eigenvalue. Thus each null's test costs at most $e^{-A}/2$. Their union is a projection with cost at most $e^{-A}$, since both tests are spectral projections of the same alternative within each block. On blocks with $Y_{ij}(B)\ge A+z\sqrt m$ the null $i$ rejection tends uniformly to zero by (63), since the excitation threshold is below $d t_{ij}$ by a constant times $\sqrt m$ after the $O(\log m)$ rank penalty. Applying (66) and letting $z\downarrow0$ proves (67). This is a block form of the binary spectral projection argument. [Li, arXiv:1208.1400v3, §3.2 and Theorem 5](https://arxiv.org/pdf/1208.1400v3)

In the physical sequence, (51) and (60) make $i_*$ the unique minimizing row in each column. At $B_j$ its $j$-coordinate rejects with probability $\epsilon$. The other coordinate rejects on a positive-probability rectangle where coordinate $j$ accepts. Thus $x_\epsilon(D_{i_*})<B_j$ for both $j$. Combining (61) and (67) gives the lower bound in (68), and (58)–(60) give its upper bound. The strict deletion comparisons hold even if the two-alternative exponent has no limiting second-order coefficient. The upper bound in (61) also bounds the normalized gap in (47) by $\min_i x_\epsilon(D_i)-x_0$ in the limit superior. A further subsequence therefore has a finite limiting gap at least $\eta$, with the four offset limits preserved.

## 21. Achievability for sufficiently close recovered high orbitals

**Theorem 21.1 (Matching law under a relative-orbital condition).** Under the hypotheses of Theorem 19.1, suppose $\sqrt m\,\kappa_m^2$ stays bounded and the recovered high orbitals satisfy

$$
v_m=1-|\langle f_1,f_2\rangle|^2=o(m^{-1/2}).
\tag{69}
$$

Equivalently their angle is $o(m^{-1/4})$. Then for each real $x$ and $0<\epsilon<1$,

$$
\begin{aligned}
\pi_m(mI+\sqrt m\,x)&\longrightarrow F_D(x),\\
H_m^{\rm cut}(\epsilon)
    &=mI+\sqrt m\,\min_i x_\epsilon(D_i)+o(\sqrt m).
\end{aligned}
\tag{70}
$$

The null-to-recovered angles can still be of order $m^{-1/4}$.

*Proof.* Let $A=mI+\sqrt m\,x$, fix $z>0$, and for each null $i$ use only the blocks satisfying $Y_{ij}(B)\ge A+z\sqrt m$ for both $j$. In those blocks use the spectral projection of $K_1$ onto $K_1\ge k_i(B)$, where

$$
k_i(B)=\max\left\{0,\
     \max_{j=1,2}\left\lceil
     \frac{A+(z/2)\sqrt m-\log(R_i(B)/S_j(B))}{g'_j}
                       \right\rceil\right\}.
\tag{71}
$$

The distance of two rank-one orthogonal projections in operator norm is the square root of one minus the squared overlap of their ranges. The reverse triangle inequality therefore gives

$$
|t_{i1}-t_{i2}|\le(\sqrt{t_{i1}}+\sqrt{t_{i2}})\sqrt{v_m}
                      =o(m^{-1/2}).
$$

In each used block the $j$-th fraction in (71) is at most $d t_{ij}-(z/(2g'_j))\sqrt m$. Using the uniform bounds on $g'_j$ and $t_{ij}=O(m^{-1/2})$, the cutoff is $O(\sqrt m)$ uniformly. If it is positive, it is at least $c_z\sqrt m$ below $d t_{i1}$ for a constant $c_z>0$ and all large rows. It then lies within the spin spectrum. A zero cutoff accepts the whole block. Equation (63) gives conditional null rejection $o(1)$ uniformly on the used blocks.

For the costs, write the alternative spin block without multiplicity as $S_j(B)\operatorname{Sym}^d M_j$, where $M_j$ is its one-copy block divided by its larger eigenvalue, so its eigenvalues are $1,e^{-g'_j}$. Fix $0<\xi<\inf_{m,j}g'_j$ on the large rows. In the first alternative basis set $u=g'_j-\xi$ and $J_u=\operatorname{diag}(1,e^u)$. Exponential Markov and the trace identity as in (53) bound the block cost by

$$
S_j(B)e^{-u k_i(B)}
           \operatorname{tr}_{\rm spin}\operatorname{Sym}^d(J_u^{1/2} M_j J_u^{1/2}).
$$

For $j=1$ the tilted eigenvalues are $1,e^{-\xi}$. For $j=2$ the two tilted diagonal entries are $1+O(v_m),e^{-\xi}+O(v_m)$, and the off-diagonal is $O(\sqrt{v_m})$. The gap at fixed $\xi$ gives a top eigenvalue at most $1+C_\xi v_m$ and an eigenvalue ratio bounded away from 1. In both cases the symmetric-power trace is at most $C_\xi e^{C_\xi d v_m}$. By (71), the block cost is therefore at most

$$
C_\xi R_i(B)\exp[-A-(z/2)\sqrt m+\xi k_i(B)+C_\xi d v_m].
\tag{72}
$$

This estimate holds also when $k_i(B)=0$. Choose $\xi$ small enough that $\xi k_i(B)\le (z/8)\sqrt m$ uniformly. For this fixed $\xi$, $d v_m=o(\sqrt m)$. Summation with multiplicities, using the bound from §20 on the sum of repeated top null eigenvalues, gives a cost at most $e^{-A}/2$ for each null's test under either alternative for all large rows.

The two accepting projections commute, since both use $K_1$ in every block. Their union costs at most $e^{-A}$ under each alternative. By (66) its limiting upper bound on worst null rejection is $F_D(x+z)$. Let $z\downarrow0$ and combine with (61) to get (70). The exponent statement follows by feasibility on either side of the strict crossing.

At a general critical relative angle the trace estimate in this test can contribute on the $\sqrt m$ scale. For $j=2$, writing $r'=e^{-g'_2}$, the tilted top eigenvalue at $u=g'_2-\xi>0$ has expansion

$$
1+\frac{(1-r')(e^u-1)}{1-r'e^u}\,v_m+O_\xi(v_m^2).
$$

The coefficient is positive. If $v_m$ is asymptotic to a positive constant times $m^{-1/2}$ and $d/m$ tends to a positive constant, the tilted spin trace has an order-$\sqrt m$ log penalty. Umegaki-centered achievability at general critical relative angles and the leading recovered-coherence asymptotics in Open Problem 15.1 remain open.

## 22. Sources and verification

The physical inverse, ordinary KMS-adjoint identification, cutoff estimates and exact pinching loss used here are in Proposition 2.1, Lemma 11.1 and Proposition 13.1 of the immutable Theory #169 source. The finite ordinary fermionic Gaussian Petz formula is due to Swingle and Wang. The spectrum measurement in (52) uses the two-row Schur–Weyl decomposition as in Keyl and Werner (DOI 10.1103/PhysRevA.64.052311). The fixed-count refinement (53)–(58) and the joint block comparison (62)–(66) are derived in this append. [Theory #169 source at b9b78bfed670a3c010c382c5a57b7ca4794ba644](https://raw.githubusercontent.com/the-omega-institute/trureturing-source-theories/b9b78bfed670a3c010c382c5a57b7ca4794ba644/docs/develop/theory/JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md) · [Swingle–Wang, arXiv:1811.04956v3, Eq. (7) and §III](https://arxiv.org/abs/1811.04956v3)

The research proof is *Two finite alternative offsets at critical Jacobi cutoff coherence* (`proof.txt`, SHA-256 `cacce9f5b125bc982c7899b9ebfcceea5f69a0eda35838b1850cdeeb0f204708`). The independent review is *Independent audit of the critical Jacobi cutoff example* (`audit.txt`, SHA-256 `3a13f12f2cc8be0f5e399ac384c0846589b14294d2f0239c5679bd0f68ce67db`). Its §§1–7 independently derive the physical calibration, the four entropy offsets and the two testing bounds. Its §8 reports finite auxiliary checks, and its §9 fixes the operator norm convention and the range of rows on which the constructed projection meets both error constraints.

## 追加锚（本行以下为增补区）

## 23. Critical relative angles in the common spin blocks

At relative angles of order $m^{-1/4}$, closed bracketing by the two recovered high orbitals gives an exact Gaussian crossing attained by one level-$\epsilon$ collective projection. A geometric-mean comparison strictly lowers the limsup bound in a nonbracketing example. Both examples use the connected Jacobi collar with prescribed moving initial angles, all four finite Umegaki offsets and two operationally active alternatives. The bracketing and sign criteria apply conditionally to the deletion-only subsequences of §§16–17. Their specialization to those subsequences and the exact nonbracketing optimum remain open. [Theory #173, §§16–22](https://github.com/the-omega-institute/trureturing-source-theories/blob/25077012c73fd2f353f7eaf15a52d81e35f84989/docs/develop/theory/JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md#L700)

Write $n=\sqrt m$ and $h=m^{-1/4}$. In this append use the real orbital basis $(u_-,u_+)$, with the common limiting high orbital first. The null $\rho_i$ and its ordinary Petz alternative $\sigma_i$ each consist of positive vacuum and double-occupation masses and a positive one-particle block. Write $A_i,B_j$ for the moving null and alternative one-particle blocks, $g_i,g'_j$ for their log high-to-low eigenvalue ratios, and $e_i,f_j$ for their high unit vectors. The limiting eigenvalues are $\alpha>\beta>0$ for the nulls and $\alpha'_j>\beta'_j>0$ for the alternatives. Put $\Delta=\alpha-\beta$ and let $\Delta_i$ be the moving null gap in eigenvalues. Fix the signs of the high vectors near the first orbital. Their signed angles $\theta_i,\phi_j$ satisfy

$$
\theta_i/h\longrightarrow a_i,\qquad
\phi_j/h\longrightarrow b_j,\qquad b_1\ne b_2 .
\tag{73}
$$

Thus $1-|\langle f_1,f_2\rangle|^2\sim (b_1-b_2)^2/n$. All these angles refer to the actual tested states. Assume the four offsets $D_{ij}=\lim_m n(U_{ij}-I)$ are finite for $U_{ij}=D(\rho_i\|\sigma_j)$. At the positive tie of §2 the null has independent occupation means $p_+<1/2$ and $p_-=1-p_+$. The two recovered logit shifts in $(+,-)$ order are $a(1,0)$ and $b(1,1)$, with $a,b>0$ yielding the same entropy $I>0$. Let $Z$ have law $N(0,\Sigma)$ with

$$
\Sigma=p_+(1-p_+)\begin{pmatrix}a^2&ab\\ ab&2b^2\end{pmatrix}.
\tag{74}
$$

As in §19, $\pi_m(L)$ is the least worst null rejection subject to each actual alternative acceptance being at most $e^{-L}$, and $H_m^{\rm cut}(\epsilon)$ is the optimal exponent at worst null rejection at most $\epsilon$. Compactness of the finite-row effects gives $H_m^{\rm cut}(\epsilon)\ge L$ exactly when $\pi_m(L)\le\epsilon$.

Measure the pattern of vacuum, single and double occupation, then the common Schur–Weyl spin on the $l$ single slots as in (52). Write $l=d+2r$ for the block $B$ with spin $d/2$. Its spin space is $\operatorname{Sym}^d(\mathbb C^2)$ and its multiplicity is $v_B=\binom lr-\binom l{r-1}$, with $\binom l{-1}=0$. A one-particle matrix $M$ acts as $(\det M)^r\operatorname{Sym}^d M$ tensored with the multiplicity identity. The spin blocks have top eigenvalues $R_i(B)$ for the null and $S_j(B)$ for the alternative, including all scalar sector and determinant factors. Relative to $f_j$ the alternative spin block is $S_j(B)e^{-g'_j K_j}$, with $K_j$ the spin excitation observable. In its own basis the conditional null spin law of excitation $k$ is geometric with ratio $e^{-g_i}$ truncated to $0\le k\le d$. Its first two moments are uniformly bounded. Counting each pattern individually gives $\sum_B v_B R_i(B)\le1$. [Keyl–Werner, §II](https://arxiv.org/html/quant-ph/0102027)

Put $t_{ij}=\sin^2(\theta_i-\phi_j)$ and define the score

$$
Y_{ij}(B)=\log(R_i(B)/S_j(B))+d g'_j t_{ij}.
\tag{75}
$$

In the null's $k$-th number vector, the diagonal of $K_j$ is $dt_{ij}+(1-2t_{ij})k$. The two squared off-diagonal entries are $t_{ij}(1-t_{ij})(k+1)(d-k)$ and $t_{ij}(1-t_{ij})k(d-k+1)$. These are the matrix entries of the sum of the one-qubit low projections restricted to the symmetric tensor space. Taking the geometric expectation gives the uniform spectral moment bound

$$
\mathbb E_i[(K_j-dt_{ij})^2\mid B]\le C(1+dt_{ij}).
\tag{76}
$$

It holds for any comparison spin block with a bounded positive limiting log gap and a high orbital at $O(h)$ from the null. Since $d\le m$ and $t_{ij}=O(1/n)$, the probability at distance at least $zn$ is $O_z(1/n)$ for each fixed $z>0$.

Couple the block with the null eigen-orbital counts. The total high-minus-low count is $d-2k$ and has the marginal law of a sum of $m$ independent bounded eigenvalue-list observations of mean $\Delta_i$. Thus $d=m\Delta_i+O_P(n)$. Let $S_{ij}^{\rm eig}$ sum the log likelihood ratios of the two ordered lists $\lambda_i,\lambda'_j$ indexed by vacuum, double, high and low. Both sums for a fixed $i$ use the same counts. They satisfy $S_{ij}^{\rm eig}=\log(R_i/S_j)+(g'_j-g_i)k$. Evaluating the diagonal entries of $\log B_j$ in the null eigenbasis gives

$$
U_{ij}=D(\lambda_i\|\lambda'_j)+\Delta_i g'_j t_{ij}.
\tag{77}
$$

The difference between $Y_{ij}-mU_{ij}$ and $S_{ij}^{\rm eig}-\mathbb E_i S_{ij}^{\rm eig}$ is $(d-m\Delta_i)g'_j t_{ij}-(g'_j-g_i)k=O_P(1)$. The bounded triangular-array central limit theorem therefore gives

$$
\big((Y_{i1}-mI)/n,(Y_{i2}-mI)/n\big)
   \ \Rightarrow\ (Z_1+D_{i1},Z_2+D_{i2}).
\tag{78}
$$

The limiting centered summands are $-a(X_+-p_+)$ and $-b(X_++X_--1)$. The determinant of (74) is $[p_+(1-p_+)]^2a^2b^2>0$.

For the converse, allow a fixed finite list of $J$ cost bounds $e^{-L}$ on operators of the spin-block form above, including positive comparisons of trace below one. Given an arbitrary feasible effect $T$, compress it to $\sum_B E_B T E_B$ with $E_B$ the common central block projections. Every tested risk is exactly preserved because the tested operators, including the comparisons used below, commute with all $E_B$. For null $i$ call a block bad if $\min_j Y_{ij}(B)\le L-zn$ and assign one witnessing $j$ to it. In the full block let $P_B$ be the spectral projection of $g'_j(K_j-dt_{ij})$ onto $(-\infty,zn/2]$ tensored with the multiplicity identity. The discarded conditional null probability is $O_z(1/n)$ by (76). The comparison dominates $R_i(B)e^{-L+zn/2}P_B$. With the unnormalized null block $\widehat\rho_{i,B}=E_B\rho_i^{\otimes m}E_B$, one has $P_B\widehat\rho_{i,B}P_B\le R_i(B)P_B$. Thus summing $\operatorname{Tr}(T_B P_B\widehat\rho_{i,B}P_B)$ over the bad blocks costs at most $J e^{-zn/2}$ in total. The discarded trace sums to $O_z(1/n)$ because the full null weights sum to one. Split $\sqrt{T_B}\sqrt{\widehat\rho_{i,B}}$ by inserting $P_B+(I-P_B)$ between the factors. The Hilbert–Schmidt triangle inequality across bad blocks bounds the accepted mass there by $(\sqrt{J e^{-zn/2}}+\sqrt{O_z(1/n)})^2=o(1)$. The worst rejection is at least the largest bad-block probability over $i$, minus this error, uniformly over feasible effects. For the two actual alternatives this gives (61) by (78) and $z\downarrow0$.

## 24. A collective PVM when the recovered angles bracket the nulls

**Theorem 24.1 (Exact critical-angle crossing under closed bracketing).** Assume (73), the positive tie and the four finite offsets of §23. If each $a_i$ belongs to the closed interval with endpoints $b_1,b_2$, then for all real $x$ and $0<\epsilon<1$,

$$
\begin{aligned}
\pi_m(mI+nx)&\longrightarrow F_D(x)
   :=\max_i\Pr[\min_j(Z_j+D_{ij})<x],\\
H_m^{\rm cut}(\epsilon)&=mI+n x_*+o(n),
\qquad x_*=\min_i x_\epsilon(D_i),
\end{aligned}
\tag{79}
$$

where $x_\epsilon(c)$ is the $\epsilon$-quantile of $\min_j(Z_j+c_j)$. The projections below specify one sequence of two-outcome PVMs achieving this exponent at level $\epsilon$.

*Proof.* Fix $z>0$ and $L=mI+nx$. Use the branch for null $i$ only on blocks with both $Y_{ij}\ge L+zn$. In such a block define

$$
\begin{aligned}
k_j&=\max\left(0,\left\lceil
       \frac{L+zn/2-\log(R_i(B)/S_j(B))}{g'_j}\right\rceil\right),\\
Q_j&=\mathbf 1_{\{K_j<k_j\}},\qquad
P_{i,B}=I-\operatorname{proj}\big(\operatorname{ran}Q_1+\operatorname{ran}Q_2\big).
\end{aligned}
\tag{80}
$$

Elsewhere use $P_{i,B}=0$. The used projection is supported in $K_j\ge k_j$ for each $j$, so its cost against that spin block is at most $(d+1)R_i(B)e^{-L-zn/2}$. The same holds at a zero cutoff since the unrounded cutoff is nonpositive. Summing with multiplicities gives cost at most $(m+1)e^{-L-zn/2}$ for each branch under either alternative.

Let $\operatorname{dist}(u,v)=\arccos|\langle u,v\rangle|$ on the complex projective line and $\ell_j=\operatorname{dist}(e_i,f_j)\le Ch$. If $Q_j\ne0$, then $\lceil y\rceil-1<y$ and the good-block inequality give $k_j-1<d\sin^2\ell_j-zn/(2g'_j)$, so $\ell_j\ge c_z h>0$ by $d\le m$ and a uniform bound $g_{\max}$ on the gaps. Fix $\eta>0$ with $\eta<c_z/2$ and $2C\eta<z/(4g_{\max})$. Give each nonzero $Q_j$ a cap of radius $\ell_j-\eta h$ around $f_j$. Its boundary mean satisfies

$$
d\sin^2(\ell_j-\eta h)-(k_j-1)\ge zn/(4g_{\max}),
\qquad d\sin^2(\ell_j-\eta h)\le C^2n.
$$

Here the change in mean is at most $2C\eta n$ by the sine-square derivative bound. For a unit $u$, the excitation law of the coherent vector $u^{\otimes d}$ is binomial with probability $\sin^2\operatorname{dist}(u,f_j)$. Outside the cap it stochastically dominates the boundary law. The binomial lower tail satisfies $\Pr[X\le\mu-v]\le e^{-v^2/(2\mu)}$ by exponential Markov and $e^{-s}-1+s\le s^2/2$ for $s\ge0$. Thus uniformly outside the cap,

$$
\|Q_j u^{\otimes d}\|^2\le e^{-cn}
\tag{81}
$$

for some $c>0$ depending on $z$ and the angle bound.

Closed bracketing in (73), including its endpoints, gives $\ell_1+\ell_2-\operatorname{dist}(f_1,f_2)=o(h)$ for the small real angles. The sum of the two cap radii is strictly below their center distance for large $m$. The triangle inequality makes the caps disjoint on the entire complex projective line. The invariant probability measure $\nu$ on that line gives $I_{\operatorname{Sym}^d}=(d+1)\int |u^{\otimes d}\rangle\langle u^{\otimes d}|\,d\nu(u)$ by irreducibility and trace. At each $u$ the product of the two projected coherent norms is at most $e^{-cn/2}$. Consequently $\delta_B=\|Q_1Q_2\|\le(m+1)e^{-cn/2}$ uniformly, with $\delta_B=0$ when a forbidden projection vanishes. The addition map $J(v,w)=v+w$ on the direct sum of their ranges has $J^\dagger J\ge(1-\delta_B)I$ and $JJ^\dagger=Q_1+Q_2$. Hence

$$
\operatorname{proj}(\operatorname{ran}Q_1+\operatorname{ran}Q_2)
     \le (Q_1+Q_2)/(1-\delta_B).
$$

Each forbidden projection has conditional null mass $O_z(1/n)$ by (76) and the cutoff margin. This bounds the conditional rejection of $P_{i,B}$ uniformly on used blocks.

Combine the two branches by taking the spin projection

$$
T_B=\mathbf 1_{[1/m,\infty)}(P_{1,B}+P_{2,B})
\tag{82}
$$

tensored with the multiplicity identity. Accept on the direct sum of these projections and reject on its complement. Because $T_B\le m(P_{1,B}+P_{2,B})$, the total cost against each alternative is at most $2m(m+1)e^{-L-zn/2}\le e^{-L}$ for large $m$. For $Q=I-T_B$ one has $\|QP_{i,B}\|^2=\|QP_{i,B}Q\|\le\|Q(P_{1,B}+P_{2,B})Q\|\le 1/m$. For the conditional null spin density $\xi$, splitting $Q\sqrt{\xi}$ with $P_{i,B}$ and its complement bounds the square root of its rejection by $m^{-1/2}+\sqrt{\operatorname{Tr}\xi(I-P_{i,B})}$. This tends to zero uniformly on the blocks used for $i$.

The direct bound from (78) is $F_D(x+z)$ in the limit superior and §23 gives the lower bound $F_D(x-z)$ in the limit inferior. At $z\downarrow0$, continuity gives (79) at every $x$, including the crossing. The Gaussian has positive density, so each row CDF and their maximum have a unique strict crossing at each level between zero and one. The feasibility equivalence in §23 gives the exponent.

For one specified sequence at the actual level $\epsilon$, at row $m$ form (80)–(82) for integers $1\le q\le m$ with $z=1/q$ and $x=x_*-2/q$. Use the largest $q$ for which both actual costs are at most $e^{-mI-nx}$ and the worst actual null rejection is at most $\epsilon$, evaluated by the block traces. Use the identity with threshold zero if the list is empty. For each fixed $q$, the costs have exponential slack and the limiting upper rejection bound is $F_D(x_*-1/q)<\epsilon$. Thus the selected $q$ tends to infinity and the PVMs attain (79). This feasibility argument uses relaxed finite-row thresholds tending to $x_*$ on the normalized scale.

## 25. A stronger converse from the geometric mean

Put $G=\sigma_1\#\sigma_2$, using the positive operator mean $X\#Y=X^{1/2}(X^{-1/2}YX^{-1/2})^{1/2}X^{1/2}$. It respects direct sums and tensors by functional calculus. The scalar inequality $(I+C)/2\ge C^{1/2}$ for $C\ge0$ gives $G^{\otimes m}=\sigma_1^{\otimes m}\#\sigma_2^{\otimes m}\le(\sigma_1^{\otimes m}+\sigma_2^{\otimes m})/2$. Every feasible effect therefore has $G^{\otimes m}$ cost at most $e^{-L}$. Use $G$ at its actual trace. If $G$ were divided by $c=\operatorname{Tr}G$, its block score and the threshold would both shift by $m\log c$. The scalar Fock masses of $G$ are the geometric means of the scalar masses and its one-particle block is $G_o=B_1\#B_2$. [Mosonyi–Szilágyi–Weiner, §IV.A, (IV.95)–(IV.97) and Lemma IV.1](https://arxiv.org/html/2011.04645v2#S4.SS1)

Set $\ell_i=\langle e_i,(\log G_o-(\log B_1+\log B_2)/2)e_i\rangle$. For the score $Y_{i*}$ of $G$ one has the exact identity

$$
Y_{i*}(B)=(Y_{i1}(B)+Y_{i2}(B))/2-d\ell_i.
\tag{83}
$$

Indeed the comparison term subtracted from $\log R_i$ is the sum of the scalar-sector logs, $r$ times the log determinant of the one-particle block, and $d$ times the null high-orbital expectation of its log. Both the scalar logs and the log determinant average exactly under the geometric mean.

Use the limiting values $u_j=\lim g'_j/2$, $H=(u_1+u_2)/2$, $w=\sinh(u_2)/(\sinh(u_1)+\sinh(u_2))$ and $w_0=u_2/(u_1+u_2)$. Write $s_i=a_i-b_1$ and $v=b_2-b_1$. Define

$$
C_i=\Delta\left[
  4H(w-w_0)s_i v
  +\big(2H(w_0-w^2)-2w(1-w)\sinh H\cosh H\big)v^2
  \right].
\tag{84}
$$

**Theorem 25.1 (Three-score critical-angle converse).** Under the hypotheses of §23, set $W_{ij}=Z_j+D_{ij}$. For every real $x$,

$$
\liminf_m\pi_m(mI+nx)\ \ge\
F_3(x):=\max_i\Pr\left[\min\left(W_{i1},W_{i2},
                 (W_{i1}+W_{i2})/2-C_i\right)<x\right].
\tag{85}
$$

Let $x_3$ and $x_*$ be the level-$\epsilon$ crossings of $F_3$ and $F_D$. If a row controlling $x_*$ has $C_i>0$, then $\limsup_m(H_m^{\rm cut}(\epsilon)-mI)/n\le x_3<x_*$.

*Proof.* Put $D_j^{\rm det}=B_j/\sqrt{\det B_j}$. For determinant-one positive $2\times2$ matrices the geometric mean equals their sum divided by the square root of the determinant of the sum. To see this, take $C=(D_1^{\rm det})^{-1/2}D_2^{\rm det}(D_1^{\rm det})^{-1/2}$. Cayley–Hamilton gives $C^{1/2}=(I+C)/\sqrt{2+\operatorname{Tr}C}$. Undoing the congruence gives the identity. The positive scalar factors removed from $B_j$ cancel in $\ell_i$.

In the Taylor calculation use the moving versions of $u_j,H,w,w_0$. Rotate the first recovered basis to angle zero and write $\delta=\phi_2-\phi_1$ and $\tau=\theta_i-\phi_1$. The real traceless part of $D_j^{\rm det}$ has length $\sinh u_j$ and doubled orbital angle. The traceless vector of the sum has doubled angle $2w\delta+O(\delta^3)$ and its length is $\big(\sinh u_1+\sinh u_2\big)\big(1-2w(1-w)\delta^2+O(\delta^4)\big)$. At alignment its ratio to the scalar part is $\tanh H$. Taking $\operatorname{artanh}$ of the ratio gives the positive log eigenvalue of the determinant-normalized mean,

$$
H-2w(1-w)\sinh H\cosh H\,\delta^2+O(\delta^4).
$$

Multiply this by $\cos(2\tau-2w\delta+O(\delta^3))$ for the high-orbital expectation, and subtract $\big(u_1\cos(2\tau)+u_2\cos(2\tau-2\delta)\big)/2$. The pure $\tau^2$ term cancels and one obtains

$$
\ell_i=4H(w-w_0)\tau\delta+
   \big(2H(w_0-w^2)-2w(1-w)\sinh H\cosh H\big)\delta^2
   +O((|\tau|+|\delta|)^4).
$$

The estimate is uniform near the limiting positive gaps. Since $nh^2=1$, (73) gives $n\ell_i\to C_i/\Delta$, and $d/m\to\Delta$ in null probability. Thus (78) and (83) give the joint limit with third coordinate $(W_{i1}+W_{i2})/2-C_i$. The high orbital of $G_o$ is within $O(h)$ of the null and its limiting log gap is positive. Apply (76) and the three-cost version of the bad-block argument in §23 and let $z\downarrow0$ to obtain (85).

All three affine Gaussian boundary events have probability zero. Translating both Gaussian coordinates together shows that the row CDFs are strictly increasing, since the joint density is everywhere positive. Their maximum has a unique strict crossing. A row with $C_i>0$ adds the open positive-probability rectangle $x<W_{i1},W_{i2}<x+C_i$ to its two-score rejection event. If it controls the two-score crossing, $F_3(x_*)>\epsilon$ and $x_3<x_*$. For every $x>x_3$, (85) makes $mI+nx$ infeasible eventually, which proves the limsup bound. For equal gaps $u_1=u_2=H$, (84) reduces to $\Delta(H-\sinh H\cosh H)v^2/2<0$ and the third inequality is redundant.

## 26. Connected Jacobi examples with moving initial angles

**Theorem 26.1 (Physical bracketing and strict-converse examples).** There are two sequences on the connected Jacobi collar of §2 with a common bond deletion in the two inputs and the reference and ordinary Petz recovery computed from the cut reference. The initial angles move already in the uncut observations. In each case the measured offsets are exactly $(0,0)$ and $(M,M)$ in rows 1 and 2 after multiplication by $n$, and the four true offsets are $(L_{11},L_{12})$ and $(M+L_{21},M+L_{22})$, with the losses in (87). In both examples $\sqrt m\,\kappa_m^2$ has a finite positive limit, the nulls eventually fail to commute, every null-to-recovered separation is of order $m^{-1/4}$, and deleting either alternative strictly increases the exponent at order $\sqrt m$. For recovered and null rescaled angles $(-1,1)$ and $(-1/3,1/3)$ the exact law (79) holds. The second example has recovered angles $(0,1)$ and both null angles above 2, with $C_1>0$ and row 1 binding in the two-score law at every level. Then (85) gives the strict limsup upper bound at every fixed $0<\epsilon<1$.

*Proof.* Take the fixed half-line reference of §2 with zero onsite fields, hopping $t$ except for $s$ on bond $(4,5)$, and $0<s<t$ small in the order prescribed by Proposition 2.1. The erased site is 1 and the observation is on sites 1 and 2. The six-variable collar inverse uses four onsite fields and two bond perturbations to prescribe the observed Gibbs and recovered symbols by the *same* input perturbation for each label. Choose $p_+$ near the reference and both positive tied shifts small enough that the two tie pairs lie in the regular inverse chart. All hoppings are positive before deletion.

Delete the same bond $(N_m,N_m+1)$ in both inputs and the reference. The full collar $C^1$ cutoff estimate in Proposition 13.1 and §17 includes the off-diagonal directions. Choose $N_m$ a sufficiently large multiple of $\log m$ to give a cut-to-uncut $C^1$ error $O(m^{-2})$ on fixed small compact parameter balls. If $D=f(H_0^{\rm cut})$, $C=f(H_{\rm input}^{\rm cut})$, $E$ includes the retained sites, and $g_{\rm P}(x)=\sqrt{x(1-x)}$, the ordinary recovered covariance is

$$
A=g_{\rm P}(D)E\,g_{\rm P}(E^\dagger D E)^{-1},
\qquad R=D+A E^\dagger(C-D)E A^\dagger .
$$

The two reference factors use the cut reference. The observed two-mode symbol $K$ gives scalar Fock weights $\det(I-K),\det K$ and one-particle block $K-\det(K)I$, whose eigenvectors are those of $K$. [Swingle–Wang, Eq. (7) and §III](https://arxiv.org/html/1811.04956v3#S1.E7)

At each tie the uncut derivative is invertible. Preconditioning the cut equation by that inverse gives a contraction on a fixed small ball for targets in a smaller ball, by continuity and the $C^1$ bound. The cut and uncut inverse images of such targets differ by $O(m^{-2})$. Shrink the chart to retain positive hoppings and a fixed faithful density bound. Thus the prescribed cut observations below determine exact physical inputs. Their uncut observations differ by $O(m^{-2})$ from the cut targets.

In the moving eigenbases keep null 1 at the covariance spectrum $K(p)$ and use orbital means $p+z$ for null 2, where here $z$ is a vector of two mean adjustments. Use $q_j(x_j)$ for the alternative orbital means along the two tied logit directions. Rotate the associated high orbitals by $h a_i$ and $h b_j$ exactly in the cut targets. For the measured entropies $\mu_{ij}$ of the fixed-orbital occupation laws, impose

$$
\mu_{1j}=I,\qquad \mu_{2j}=I+M/n,\qquad j=1,2.
\tag{86}
$$

In variables $(x_1,x_2,z_+,z_-)$ the Jacobian at $(a,b,0,0)$ and $h=0$ is (48), with determinant $I'_1(a)I'_2(b)ab>0$. The derivatives $I'_j$ are positive by strict convexity of the Bernoulli log-partition function along the positive shifts. Fixed orbital probabilities are analytic and even in each angle, using the invariant sector determinants and the squared sine of the rotations. The inverse function theorem solves (86) with spectral parameters changing by $O(h^2)$ for fixed $M$. Imposing the four equations on $U_{ij}$ instead would use the same Jacobian and evenness under simultaneous angle reversal.

Write $g=\log(\alpha/\beta)$ and let $g'_j=\log(\alpha'_j/\beta'_j)$ in the limiting formula, with $\Delta'_j=\alpha'_j-\beta'_j$. Then

$$
L_{ij}=\lim_m n(U_{ij}-\mu_{ij})
=\Delta g'_j(a_i-b_j)^2+\Delta(g-g'_j)a_i^2
    -\Delta'_j(\alpha/\alpha'_j-\beta/\beta'_j)b_j^2.
\tag{87}
$$

Pinching moves the null high and low masses by $(-1,+1)\Delta_i\sin^2(h a_i)$ and the corresponding recovered masses by $(-1,+1)$ times their moving gap times $\sin^2(h b_j)$. The scalar weights are invariant. Taylor expansion of the classical entropy at the moving eigenvalue lists, together with (77), gives (87). The faithful bound controls the remainders and data processing gives $L_{ij}\ge0$. Thus the four true offsets are $D_{1j}=L_{1j}$ and $D_{2j}=M+L_{2j}$. Taking $M>1+\max_j L_{1j}$ makes row 1 strictly least in both columns and binding for $F_D$ at all levels.

For bracketing take $(b_1,b_2)=(-1,1)$ and $(a_1,a_2)=(-1/3,1/3)$. The recovered separation is $2h$ and Theorem 24.1 applies. For strictness take $(b_1,b_2)=(0,1)$. Here $g'_1=g-a$ and $g'_2=g$ at the tie because the log ratio is the high occupation logit minus the low occupation logit. Choose $0<a<g$. Then $u_2>u_1>0$ and $w>w_0$ since $\sinh(u)/u$ is strictly increasing for $u>0$. Put $J=2H(w_0-w^2)-2w(1-w)\sinh H\cosh H$ and take

$$
a_1=2+\frac{1+|J|}{4H(w-w_0)},\qquad a_2=a_1+1 .
$$

This gives $C_1=\Delta[4H(w-w_0)a_1+J]>0$ in (84), so Theorem 25.1 applies at every fixed error level. The recovered separation is $h$. All four null-to-recovered differences have nonzero coefficients in both examples. The two nondegenerate null blocks have distinct high orbitals at small nonzero angles and hence have a nonzero commutator eventually. By the norm convention (45), $n\kappa_m^2$ tends to the maximum of the four numbers $(\Delta a_i)^2$ and $(\Delta'_j b_j)^2$, a finite positive constant. The uncut observations have the same leading angles since their distance from the cut targets is $O(m^{-2})$.

For the experiment retaining only alternative $j$, the order-$n$ coefficient is $B_j=\min_i D_{ij}+\sqrt{\Sigma_{jj}}\Phi^{-1}(\epsilon)$. This follows from the one-score form of §23 and the spectral projection in (80) for the single $K_j$ on blocks with $Y_{ij}\ge L+zn$. Its rejection vanishes there by (76), and the two null branches commute blockwise since they use the same $K_j$. The spin rank, repeated-top-eigenvalue bound and exponential slack control the alternative cost of the union. At $B_j$, row 1 rejects on coordinate $j$ with probability $\epsilon$. An open rectangle where $j$ accepts and the other coordinate rejects has positive probability by (74). Thus $B_j>x_*$. The two-score converse bounds the compound coefficient from above by $x_*$ even in the strict example. For a finite lower bound, use the fixed-orbital PVM and accept the union over the two null labels of their simultaneous classical log likelihood inequalities at threshold $L+\log 2$. Each branch costs at most $e^{-L}/2$ under either alternative by change of measure. The bounded triangular-array CLT at the exact means (86) gives crossing $x_0=x_\epsilon((0,0))$ for this rule. It follows that the liminf of the order-$n$ exponent gain upon retaining only $j$ is at least $B_j-x_*>0$ and its limsup is at most $B_j-x_0<\infty$, for both $j$.

For the particular cutoff-induced subsequences of §§16–17, the high eigenprojection of the real $2\times2$ block gives $a_i=\sqrt\gamma\,r_i/\Delta$ and $b_j=\sqrt\gamma\,s_j/\Delta'_j$ in their signed coherence convention. Equation (87) then reduces to (50). Where the recovered coefficients are distinct, (79) applies if their ordering brackets both nulls, and (84)–(85) give the sign criterion on a binding row. The existing construction guarantees a nonzero entry among the four normalized coherences. The required recovered ordering and the sign criterion evaluated on those deletion-only subsequences remain open.

## 27. Pinching and the unresolved mixture spectrum

Grouping occupation patterns by the three sector counts gives $O(m^3)$ distinct symbolically specified spin matrices of dimension at most $m+1$. The spectral pinching bound $A\le v\Pi(A)$ for positive $A$ uses $v$ spectral projections of the pinching observable. It controls operator order by a polynomial factor for polynomial $v$. [Mosonyi–Ogawa, Lemma II.2](https://arxiv.org/html/1309.3228#S2.Thmdefinition2)

Pinching *within* the spin space in the eigenbasis of one null can lose on the critical scale. Put $M_j=B_j/\lambda_{\max}(B_j)$ with entries $a_0,b_0$ on the diagonal and $z_0$ off it in that null's basis. On excitation $k$ the diagonal of $\operatorname{Sym}^d M_j$ is

$$
\sum_{\ell=0}^{\min(d-k,k)}
  \binom{d-k}{\ell}\binom{k}{\ell}
     a_0^{d-k-\ell}b_0^{k-\ell}|z_0|^{2\ell}.
$$

The binomial factors count exchanged high and low slots in the normalized symmetric number vector. For fixed $k$, the ratio to the term at $\ell=0$ is between 1 and a polynomial in $1+dt_{ij}$ of degree at most $k$ with bounded coefficients, since $|z_0|^2=O(t_{ij})$ and the diagonals stay positive. The null excitation $k$ is tight, and $a_0=1-(1-e^{-g'_j})t_{ij}$. Consequently the pinched log likelihood is

$$
\log(R_i/S_j)+d(1-e^{-g'_j})t_{ij}+O_P(\log(m+1)).
$$

Its limiting offset loses $\Delta[\lim g'_j-(1-\exp(-\lim g'_j))](a_i-b_j)^2$ from (78). Both losses are strictly positive for row 1 of the bracketing example. For a classical test following that eigen-type readout, assign a witnessing alternative on each outcome with some log likelihood at most $L-zn$. The accepted null weight there is at most $2e^{-zn}$ by the two cost bounds. The resulting converse has strictly smaller crossing than (79), by positive Gaussian mass.

**Proposition 27.1 (Reduction to the spectral law of the actual mixture).** Let $\Omega=(\sigma_1^{\otimes m}+\sigma_2^{\otimes m})/2$ and $L_i^\Omega=\log R_i(B)-\log\Omega_B$ on spin block $B$. Spectral probabilities include the block law of null $i$. For every $u>0$,

$$
\begin{aligned}
\max_i\Pr_i[L_i^\Omega\le L-u]-2e^{-u/2}-e^{-u}
&\le \pi_m(L)\\
&\le \max_i\Pr_i[L_i^\Omega<L+\log(4(m+1))].
\end{aligned}
\tag{88}
$$

*Proof.* A feasible effect has $\Omega$ cost at most $e^{-L}$. On the blockwise projection $P$ onto $L_i^\Omega\le L-u$, the mixture dominates $e^{-L+u}R_i(B)P$ and the unnormalized null is bounded by $R_i(B)I$ in each block. The accepted compressed null mass is at most $e^{-u}$. The Hilbert–Schmidt split used in §23 gives total acceptance at most $(\sqrt{1-\Pr_i(P)}+e^{-u/2})^2$. This proves the lower bound. For the upper bound, in every block take the union of the two commuting projections onto $L_i^\Omega\ge L+\log(4(m+1))$. The mixture cost of each branch is at most $e^{-L}/4$ by the spin rank bound and the repeated top eigenvalue sum. Each actual alternative is dominated by $2\Omega$ and each null's projection is included. This proves the upper bound.

Taking $1\ll u\ll n$ in (88) makes both shifts negligible on the normalized scale. If the two normalized spectral laws converge with continuous CDFs and their maximum has a strict level-$\epsilon$ crossing, the squeeze gives the exact crossing. The relevant spectral law is that of the sum of two displaced spin thermal matrices. Its evaluation in the nonbracketing example, and the exact optimum there, remain open.

Embedding the symmetric spin number vector $k$ as the oscillator number vector $k$ is exact for $0\le k\le d$. Orbital rotations of size $h$ give an excitation mean of order $n$ on typical blocks with nonzero rescaled separation, corresponding to oscillator displacement of order $m^{1/4}$. Guţă–Kahn's two-way trace-norm approximation gives uniformity for bounded local parameters at angular scale $l^{-1/2}$. A block-normalized test cost here can be $e^{-cn}$, which needs relative control beyond an additive $o(1)$ trace error. The construction in (80)–(82) uses exact finite-spin support. [Guţă–Kahn, Theorem 1.1](https://arxiv.org/html/quant-ph/0512075v3#S1.Thmtheorem1)

## 28. Literature, provenance and replay

Berta–Brandão–Hirche's Theorem 1.1 concerns fixed closed convex one-copy families under their support condition and gives a regularized first-order rate in the vanishing-error limit. Convexifying the one-copy labels here would add powers of mixtures. Convexifying only the whole-row powers preserves the actual linear worst-case risks. [Berta–Brandão–Hirche, Theorem 1.1](https://arxiv.org/html/1709.07268v2#S1.Thmtheorem1)

Gao's arXiv:2610.02134v1 Theorem 1.2 gives a first-order regularized Araki rate at fixed error and a strong converse for a fixed i.i.d. null under Assumption 1.1 (A1–A3). A1 requires nonempty convex families, A2 ordered tensor-product stability and A3 a one-copy comparator of finite relative entropy to the null. A2 already fails for the whole-row convex hull of two fixed distinct labels $A,B$. The ordered product $A\otimes B$ has distinct marginals, while every element of $\operatorname{conv}\{A^{\otimes2},B^{\otimes2}\}$ has equal marginals. The Jacobi rows also have moving labels and two worst nulls. [Gao, Assumption 1.1 and Theorem 1.2](https://arxiv.org/html/2610.02134v1#S1.Thmtheorem2)

Tomamichel–Hayashi's classical Theorem 12 uses Axioms 2–5, including uniqueness, relative-interior membership near Rényi order one and Hessian conditions. The two limiting labels here tie at order one. Han–Nomura's information-spectrum formula supplies the classical mixed-source comparison. For two actual classical whole-row laws, the log likelihood against their equal mixture is between the minimum of the two log likelihoods and that minimum plus $\log 2$. This reduction uses both likelihoods on the same observation. [Tomamichel–Hayashi, Theorem 12](https://arxiv.org/html/1511.04874v3#Thmlemma12) · [Han–Nomura, Theorem II.2](https://arxiv.org/html/1703.06279v2#S2.Thmtheorem2)

Datta–Pautrat–Rouzé give a binary second-order theorem at a moving entropy center under their analytic Condition 1, with an extra recentering condition in Corollary 1. Li gives a fixed-i.i.d.-pair binary construction and finite-size bounds. Applying Li's bounds rowwise here uses uniform bounded log-ratio moments, from the common faithful bounds, and a positive limiting binary variance $\Sigma_{jj}$. Section 26 supplies the one-alternative construction directly. Pautrat–Wang give a binary modular spectral bound for faithful normal states. Applying a binary comparison to the actual mixture still requires its spectral fluctuation law. [Datta–Pautrat–Rouzé, Theorem 1 and Corollary 1](https://arxiv.org/html/1510.04682v4#Thmtheorem1) · [Li, §3.2 and Theorem 5](https://arxiv.org/html/1208.1400v3#Thmtheorem5) · [Pautrat–Wang, Theorem 1](https://arxiv.org/html/2010.02177v3#Thmdefi1)

The geometric-mean domination in §25 is literature-attested by Mosonyi–Szilágyi–Weiner, whose Theorem IV.3 gives first-order gaps for fixed families. The critical-order coefficient (84), the common three-score converse and its connected Jacobi realization are derived here. The exact support exclusion and the union projection in §24 also come from this proof. The physical inverse, cutoff estimate and positive tie use the existing Jacobi manuscript. [Mosonyi–Szilágyi–Weiner, §IV.A](https://arxiv.org/html/2011.04645v2#S4.SS1) · [Theory #173](https://github.com/the-omega-institute/trureturing-source-theories/pull/173)

This append uses the research proof *Critical relative angles in connected Jacobi Gibbs and ordinary Petz testing* (SHA-256 `4148b02702567094add52b60a8c0ee4cfce7c4f375f8e8172354869d10a21617`) and the separate review *Independent audit of critical-angle connected Jacobi testing* (SHA-256 `af535d34018010d1d78afbe7faef465bc8cd093f22340e22992ab36232a03236`). The review checked the common block law, finite-row PVM, geometric-mean sign and normalization, connected inverse, four offsets and deletion activity. Its independent high-precision arithmetic checked the geometric-mean coefficient and entropy losses at illustrative spectra. The exact symbolic replay checks one rational Riccati instance, the quadratic coefficient and spin diagonals through degree five. The general identities and asymptotic claims follow from the proofs above. [Symbolic replay](../jacobi-critical-collective-20261202/replay.py)

## 追加锚（本行以下为增补区）

## 29. Critical angles from a common Jacobi bond deletion

The fixed-orbital calibration of §§16–20 is the starting point. Sections 30–32 compute the angles and entropy offsets caused by the bond deletion. Section 33 applies the joint converse of §19 and adapts the bracketing projection of §24 to the null that controls both Umegaki columns. Section 34 establishes the strict effect of deleting either alternative. [Theory #173, §§16–22](https://github.com/the-omega-institute/trureturing-source-theories/blob/25077012c73fd2f353f7eaf15a52d81e35f84989/docs/develop/theory/JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md#L700) · [Theory #190, §§23–28](https://github.com/the-omega-institute/trureturing-source-theories/blob/a8441a3b8ddb92ae30087b8a1a6a80208ae34725/docs/develop/theory/JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md#L1111)

**Theorem 29.1 (Deletion-only achievability at critical relative angles).** At inverse temperature $1$, there exist fixed sufficiently small $t>0$, then $0<s<t$, complementary occupations $p_+<1/2$, $p_-=1-p_+$ with $p_+$ distinct from the reference occupation, and small fixed positive shifts $a,b$ tied at $I=I_1(a)=I_2(b)$ in directions $(1,0)$ and $(1,1)$. For every $\gamma>0$ the calibration of §17 has a sequence of even $N-4$ and strictly increasing copy counts $m$ with binding null $i_*=2$. Every uncut target for the Gibbs nulls and ordinary Petz recoveries is diagonal in the same fixed physical orbitals $(u_-,u_+)$ on every row. The calibration varies only diagonal occupations. The two finite inputs and their reference come from deleting the same bond $(N,N+1)$, and the finite Petz map uses its own cut reference and retained space.

Set $h=m^{-1/4}$ and $n=\sqrt m$. The signed angles of the actual high one-particle orbitals from $u_-$, with positive first component, have limits $\theta_i/h\to A_i$ and $\phi_j/h\to B_j$ given by (106), with

$$
B_2<A_2<B_1<A_1<0. \tag{89}
$$

The relative recovered angle is of order $h$, the two nulls eventually fail to commute, and $n\kappa_m^2\to\gamma$. For a fixed finite $M$ the actual fixed-orbital entropy centers are $\mu_{2j}=I$ and $\mu_{1j}=I+M/n$. All four Umegaki offsets $D_{ij}=\lim n(U_{ij}-I)$ are finite and given by (109), with $D_{1j}>D_{2j}$ in both columns.

Let $\pi_m(L)$ be the infimum of worst null rejection over collective effects satisfying both actual alternative costs $\le e^{-L}$. For $Z\sim\mathcal N(0,\Sigma)$ with $V=p_+(1-p_+)$, set $\Sigma=V\left(\begin{smallmatrix}a^2&ab\\ab&2b^2\end{smallmatrix}\right)$, and write $x_\epsilon(c)$ for the $\epsilon$-quantile of $\min_j(Z_j+c_j)$. Then for every real $x$ and every $0<\epsilon<1$,

$$
\pi_m(mI+nx)\longrightarrow \Pr\{\min_j(Z_j+D_{2j})<x\},\qquad
H_m^{\rm cut}(\epsilon)=mI+n x_\epsilon(D_2)+o(n). \tag{90}
$$

A single sequence of collective two-outcome PVMs attains the exponent at level $\epsilon$. The fixed-orbital exponent has coefficient $x_\epsilon((0,0))<x_\epsilon(D_2)$. Deleting either recovered alternative strictly increases the exponent at order $n$. Thus both alternatives are operationally active.

## 30. First-pole response of the actual cut Gibbs and Petz symbols

Use physical sites and let $H_0$ have zero onsite field and hopping $t$ except for hopping $s$ at $(4,5)$. Let $J$ and $O$ include the first four and first two sites, respectively. The first-four-site matrix $W$ consists of four onsite and first two bond perturbations, and $H_W=H_0+JWJ^*$. Let $E$ include sites $2$ onward and set $e=e_1$. Put $f(z)=(1+e^z)^{-1}$ and $g(x)=\sqrt{x(1-x)}$. For either the full or cut system the ordinary Petz symbol is

$$
D=f(H_0),\quad C=f(H_W),\quad B=E^*DE,\quad
T=g(D)E g(B)^{-1}E^*,\qquad R=D+T(C-D)T^*. \tag{91}
$$

This is the occupation version of the finite Gaussian Petz formula. The ordinary half-line map is the normal KMS adjoint of Proposition 2.1. Deleting the common bond block-diagonalizes both Hamiltonians. The functions and retained compressions in (91) respect that decomposition, so the observed formula uses the prefix reference $D^N$ and its own retained $B^N$. The disconnected tail drops out. Use superscript $N$ for cut quantities and $\Delta_N$ for cut minus uncut. The covariances and $T$ are real. In the complex resolvent formulas, the symmetric product uses transpose. [Swingle–Wang, Eq. (7) and §III](https://arxiv.org/html/1811.04956v3#S1.E7)

**Proposition 30.1 (Signed first-pole coefficients).** Put $z_k=i\omega_k$ and $\omega_k=(2k+1)\pi$ for $k\ge0$. Define the uncut resolvent data

$$
\begin{aligned}
G_k&=J^*(z_k-H_0)^{-1}J,& L_k&=O^*T(z_k-H_0)^{-1}J,& M_k&=W(I-G_k W)^{-1},\\
u&=G_0 e_4,& u_o&=O^*Ju,& u_W&=(I+G_0 M_0)u,& v_W&=u_o+L_0 M_0 u.
\end{aligned} \tag{92}
$$

Here $e_4$ is the last unit vector in the four-site block. Set

$$
\ell=N-4,\qquad y=\frac{2t}{\sqrt{\pi^2+4t^2}+\pi},\qquad
q_N=y^{2\ell},\qquad c=s^2(y/t)(1+y^2),\qquad
F(v)=\operatorname{Re}\bigl(i(v_1^2-v_2^2)\bigr). \tag{93}
$$

With $P(W)=cF(u_W)$ and $Q(W)=cF(v_W)$, the actual differences in the $(u_-,u_+)$ orbital off-diagonals are

$$
\Delta_N(O^*CO)_{-+}=(-1)^\ell q_N P(W)+o(q_N),\qquad
\Delta_N(O^*RO)_{-+}=(-1)^\ell q_N Q(W)+o(q_N). \tag{94}
$$

The full observed matrix differences in physical-site coordinates have leading term $2\operatorname{Re}(ic(-1)^\ell q_N ww^{\mathsf T})$, with $w$ the first two entries of $u_W$ for Gibbs and $w=v_W$ for Petz. The remainders are uniform on a compact real neighborhood in the inverse collar.

**Proof.** For $z$ off the constant-tail band, let $\lambda$ solve $z=t(\lambda+\lambda^{-1})$ with $|\lambda|<1$. The recursion $m\mapsto (z-t^2m)^{-1}$ has fixed points $\lambda/t$ and $1/(t\lambda)$. Their cross-ratio is multiplied by $\lambda^2$ on each iteration from $m_0=0$, giving

$$
m_\ell(z)-m_\infty(z)=-\frac{\lambda}{t}(1-\lambda^2)
  \frac{\lambda^{2\ell}}{1-\lambda^{2\ell+2}}. \tag{95}
$$

For $z=z_k$ write $\lambda=-iy_k$, where $y_k$ is (93) with $\pi$ replaced by $\omega_k$. The four-site Schur complement uses the self-energy $s^2 m_\infty(z)e_4e_4^{\mathsf T}$. The rank-one resolvent identity gives

$$
\Delta_N G_0=ic(-1)^\ell q_N uu^{\mathsf T}+O(q_N^2). \tag{96}
$$

For $k\ge1$ the difference is bounded by $C(y_k/t)y_k^{2\ell}/\omega_k^2$, with $y_k<y$. Inserting $W$ replaces the endpoint column at $z_0$ with $u_W$. Differentiating the product for $\cosh$ gives $f(H)=I/2+2\operatorname{Re}\sum_{k\ge0}(z_k-H)^{-1}$, with summable real terms for bounded real self-adjoint $H$. This proves the Gibbs expansion with uniform higher-pole domination. The orbital off-diagonal is half the difference of the physical-site diagonals, as in (37).

To combine the reference factors in $L_k$, use the arcsine law $d\nu(r)=dr/(\pi\sqrt{1-r^2})$ for $-1<r<1$ and set

$$
F_r(z)=\frac{2\cosh(z/2)}{\cosh(z/2)-r\sinh(z/2)},\qquad
U_r(z)=\frac{1}{\cosh(z/2)-r\sinh(z/2)},\qquad
V_{r,k}(z)=\frac{F_r(z)}{z_k-z}. \tag{97}
$$

On the real axis $F_r(z)=[1/2+r(f(z)-1/2)]^{-1}$ and $U_r=g(f)F_r$. The arcsine average of $(a+br)^{-1}$ is $(a^2-b^2)^{-1/2}$ for $a>|b|$, by substituting $r=\cos\vartheta$ and then the half-angle tangent. The average of $F_r(H_0)$ is $g(D)^{-1}$ and the average of the corresponding retained inverses is $g(B)^{-1}$. By the Schur complement the embedded retained inverse equals
$F_r(H_0)-F_r(H_0)ee^{\mathsf T}F_r(H_0)/(F_r(H_0))_{11}$.
Multiplying by $g(D)$, integrating, and composing with the resolvent gives

$$
L_k=O^*(z_k-H_0)^{-1}J-
\int \frac{(O^*U_r(H_0)e)(e^{\mathsf T}V_{r,k}(H_0)J)}
                 {(F_r(H_0))_{11}}\,d\nu(r). \tag{98}
$$

This holds with the cut reference throughout. For $r\ne0$ the apparent pole of $V_{r,k}$ at $z_k$ is removable. With $x_r=2\operatorname{atanh}r$, the nearest poles of $F_r,U_r$ are $x_r\pm i\pi$, and their upper residues are $4r/(1-r^2)$ and $-2i/\sqrt{1-r^2}$. The lower residues are conjugates. At the upper pole the residue of $V_{r,0}$ divides that of $F_r$ by $-x_r$, so it stays bounded on a small fixed interval by $|r/x_r|\le1/2$. At the lower pole for all $k$ and at the upper pole for $k\ge1$, the imaginary separation bounds the residue by $C/\omega_k$ there. The point $r=0$ has zero arcsine mass.

Choose an ellipse $|\lambda|=\varrho<y$ with imaginary semiaxis between $\pi$ and $3\pi$. For $|r|\le r_0$ with $r_0>0$ small, the two displaced poles lie inside with positive separation from its boundary. For $|r|\ge r_0$ choose a second fixed ellipse with $\varrho<y$ sufficiently close to $y$ that the displaced poles lie outside with positive separation. Indeed the ellipse at $|\lambda|=y$ meets the lines $\operatorname{Im}z=\pm\pi$ only at $\operatorname{Re}z=0$. Both contours enclose $[-2t,2t]$ and the functions on them are uniformly bounded, including at $r=\pm1$ where the denominators are exponentials. For $V_{r,k}$ the contour bound includes $1/\omega_k$. Deform the functional-calculus contour to the appropriate ellipse, subtracting the crossed residues times their resolvents.

For local entries in the first four sites (95) bounds the resolvent difference on each contour by $C\varrho^{2\ell}$. The crossed poles satisfy $|\lambda(x_r\pm i\pi)|<y$ for each $r\ne0$ and $|\lambda|\le y$ uniformly. Their resolvent differences are thus $O(q_N)$ uniformly and $o(q_N)$ pointwise. The local entries of $F_r,U_r,V_{r,k}$ obey the same bounds, with an additional $1/\omega_k$ for $V_{r,k}$. The scalar $(F_r(H_0))_{11}$ is uniformly positive by the real spectral bound, and the corresponding norms on the real spectrum are uniformly bounded. Taking product and quotient differences in (98) and using dominated convergence shows that the integral difference is $o(q_N)$ for fixed $k$ and $O(q_N/\omega_k)$ uniformly. Consequently

$$
\Delta_N L_0=ic(-1)^\ell q_Nu_o u^{\mathsf T}+o(q_N),\qquad
\Delta_N L_k=o(q_N)\quad(k\ge1),\qquad
\|\Delta_N L_k\|\le C q_N/\omega_k. \tag{99}
$$

The finite-rank formula applied inside the Matsubara sum gives the exact series and difference identity

$$
O^*RO=O^*DO+2\operatorname{Re}\sum_{k\ge0}L_kM_kL_k^{\mathsf T},\qquad
\Delta_NM_k=M_k^N(\Delta_NG_k)M_k. \tag{100}
$$

In particular $M_k=W+WJ^*(z_k-H_W)^{-1}JW$ is symmetric and uniformly bounded on the collar, and $\|L_k\|\le C/\omega_k$. Writing $v=L_0M_0u$, the leading terms from $D$, the left $L$, the right $L$ and $M$ sum to

$$
u_o u_o^{\mathsf T}+u_o v^{\mathsf T}+v u_o^{\mathsf T}+v v^{\mathsf T}
=(u_o+v)(u_o+v)^{\mathsf T}. \tag{101}
$$

The prefactor is $2\operatorname{Re}$ applied to $ic(-1)^\ell q_N$ times this matrix. By (95), (99) and (100) the higher-pole differences divided by $q_N$ are bounded by $C/\omega_k^2$ and tend to zero termwise, uniformly on the compact collar. This proves the Petz part of (94), including the direct reference term and both linear terms.

## 31. Strict comparison of the signed angle slopes

Use the analytic collar inverse of Proposition 2.1. At the reference occupation and zero shift the inverse image is $W=0$. At fixed small $t$ the slope calculation can start at $s=0$ in the four-site prefix. The data in (92) extend continuously to $s=0$, so compare the coefficients $P/c,Q/c$ before restoring the common factor $c$. Let $w$ be the onsite inverse direction with zero Gibbs diagonal output and unit variation of both recovered site diagonals. Write $J_4$ for the four-site path adjacency and $J_3$ for the retained three-site path adjacency.

At $s=0$, parity gives the first two rows of $T$ on the retained sites as $a_{13}e_3^{\mathsf T}$ and $a_{22}e_2^{\mathsf T}+a_{24}e_4^{\mathsf T}$. Their coefficients are

$$
a_{13}=-t^2/8+O(t^4),\qquad a_{22}=1-t^2/8+O(t^4),
\qquad a_{24}=-5t^4/384+O(t^6). \tag{102}
$$

Indeed, put $Z=B-I/2$ and $F=e_2e_2^{\mathsf T}$ on the retained prefix. The expansions are

$$
\begin{aligned}
g(D)&=I/2-t^2J_4^2/16+5t^4J_4^4/768+O(t^6),\\
Z&=-tJ_3/4+t^3(J_3^3+J_3F+FJ_3)/48+O(t^5),\\
g(B)&=I/2-Z^2-Z^4+O(t^6),\qquad g(B)^{-1}=2I+t^2J_3^2/4+O(t^4).
\end{aligned}
$$

The retained block of $g(D)$ minus $g(B)$ equals $-t^2F/16+t^4(J_3^2F+FJ_3^2-3J_3FJ_3+5F)/768+O(t^6)$. Multiplying by $g(B)^{-1}$ gives the coefficient $-1/64+1/384=-5/384$ of $t^4$ in $a_{24}$. The order-$t^2$ coefficients follow from the same series.

For $X=df(tJ_4)[w]$, the expansion is $X=-w/4+t^2(J_4^2w+J_4wJ_4+wJ_4^2)/48+O(t^4\|w\|)$. The four diagonal outputs are $X_{11},X_{22},a_{13}^2X_{33}$ and $a_{22}^2X_{22}+2a_{22}a_{24}X_{24}+a_{24}^2X_{44}$. Subtract $a_{22}^2$ times the second row from the fourth. Divide the third and fourth rows by $t^4,t^6$. The limiting map has rows $-w_1/4,-w_2/4,-w_3/256,-5(w_2+w_3+w_4)/9216$. It is invertible, and the right-hand side for the scaled unknown $t^6w$ is $(0,0,t^2,1)$. Hence

$$
t^6 w\longrightarrow(0,0,0,-9216/5). \tag{103}
$$

The two bond directions belong to the other, invertible parity block of the Jacobian of Proposition 2.1. They also have zero derivative in $P/c,Q/c$ at the reference. With zero onsite fields, bipartite particle-hole symmetry makes both site diagonals $1/2$ for Gibbs and recovery, before and after the cut. For Gibbs use $f(-H)=I-f(H)$. For recovery use (91), since $g(1-D)=g(D)$ and the reference transfer intertwines the sign matrices. The signed off-diagonals thus vanish on the bond-only subspace. By uniqueness and the same symmetry, the two inverse curves at zero shift have zero onsite fields for every nearby complementary $p$.

At $W=0$ the onsite slopes $F_G,F_R$ of $P/c,Q/c$ in the direction (103) are

$$
\begin{aligned}
F_G&=\operatorname{Re}\left(2i\sum_{j=1}^4 w_j u_j(u_1G_{1j}-u_2G_{2j})\right),\\
F_R&=\operatorname{Re}\left(2i\sum_{j=1}^4 w_j u_j(u_1L_{1j}-u_2L_{2j})\right).
\end{aligned} \tag{104}
$$

These follow by differentiating (92) at $W=0$. In (104) let $z=i\pi$, $G=(zI-tJ_4)^{-1}$, and $L$ be the first two rows of $TG$. The Neumann series gives $u_j=t^{4-j}/z^{5-j}+O(t^{6-j})$ and $G_{ab}=O(t^{|a-b|})$. For $t^2 F_G$ only site $4$ contributes in the limit by (103), through $-2i w_4 t^4/z^7$ before taking the real part.

For the difference, $L_{1j}-G_{1j}=a_{13}G_{3j}-G_{1j}$ and $L_{2j}-G_{2j}=(a_{22}-1)G_{2j}+a_{24}G_{4j}$. The orders across the columns are respectively $(1,t,t^2,t^3)$ and $(t^3,t^2,t^3,t^4)$, so each coefficient $u_j[u_1(L_{1j}-G_{1j})-u_2(L_{2j}-G_{2j})]$ is $O(t^6)$. Only site $4$ survives (103). There,
$L_{14}-G_{14}=t^3(-1/(8z^2)-1/z^4)+O(t^5)$ and
$L_{24}-G_{24}=t^4(-1/(8z^3)-5/(384z))+O(t^6)$.
The two terms from the order-$t^2$ entries of $T$ cancel in the difference. The site-$4$ coefficient becomes $t^6(5/(384z^5)-1/z^9)+O(t^8)$. Substituting (103) gives

$$
\begin{aligned}
t^2F_G&\longrightarrow -18432/(5\pi^7),\\
F_R-F_G&\longrightarrow 48(384-5\pi^4)/(5\pi^9)<0,\\
F_R/F_G&=1+\left(5\pi^2/384-1/\pi^2\right)t^2+o(t^2).
\end{aligned} \tag{105}
$$

The correction is strictly positive because $\pi>3$ implies $5\pi^4>384$. Fix $t$ small enough for $1<F_R/F_G<\sqrt 2$ and the cutoff assumptions of §13, including $12t<1$ and $(12t)^3<y^2$. Continuity of the divided coefficients and the inverse at fixed $t$ gives the same strict inequalities and $F_G<0$ for sufficiently small positive $s<t$. Write $r_*=F_R/F_G$ at these parameters.

At $p=d(t,s)$, the reference occupation, the first logit shift has derivative $V/2$ in each recovered site diagonal, and the second has derivative $V$. Both keep the Gibbs target fixed. The bond part contributes zero to the slopes in (104). Since $b/a\to1/\sqrt2$ at the tie as $a\downarrow0$, the four signed coefficients after dividing by $a$ converge in order Gibbs 1, Petz 1, Gibbs 2, Petz 2 to $K,r_*K,\sqrt2 K,\sqrt2 r_*K$, with $K=cVF_G/(2\Delta)<0$ and $\Delta=p_--p_+$. Here the coefficients are divided by their limiting high-minus-low gaps. The gaps are positive. The two responses vanish at zero shift for nearby complementary $p$ as shown above, so the strict slope ordering persists when $p_+$ is chosen sufficiently near and distinct from $d_+$, followed by a sufficiently small fixed $a>0$. The tie determines the unique small $b>0$. Writing $\Delta_j=q_{j,-}-q_{j,+}$ and using $W_i^0$ for the frozen inverse images, this gives
$Q(W_2^0)/\Delta_2<P(W_2^0)/\Delta<Q(W_1^0)/\Delta_1<P(W_1^0)/\Delta<0$.

## 32. Actual diagonal calibration and four Umegaki offsets

For the copy-count choice freeze the two pairs at $(K(p),K(q_1(a)))$ and $(K(p),K(q_2(b)))$. Write $P_i=P(W_i^0)$, $Q_j=Q(W_j^0)$ and $c_*=\max(|P_1|,|P_2|,|Q_1|,|Q_2|)>0$ for the first-pole coefficients in this section. A two-mode symbol $K$ has one-particle Fock block $K-\det(K)I$, with the same angle, off-diagonal and gap. The maximal frozen coherence is $h_N=c_*q_N+o(q_N)$ by (94). On even $\ell=N-4$, round $\gamma^2/h_N^4$ to the nearest integer $m$, passing to strictly increasing counts, so $n h_N^2\to\gamma$. The actual high orbital has angle asymptotic to the off-diagonal divided by the limiting positive gap, by the half-arctangent formula. The frozen scaled limits are

$$
A_i=\frac{\sqrt{\gamma}\,P_i}{c_*\Delta},\qquad B_j=\frac{\sqrt{\gamma}\,Q_j}{c_*\Delta_j}. \tag{106}
$$

Their ordering is (89) by §31. The frozen signed responses on odd $\ell$ reverse sign.

For each calibrated row use the fixed-orbital diagonal uncut null targets $K(p)$ for label 2 and $K(p+\zeta)$ for label 1, where $\zeta=(\zeta_+,\zeta_-)$ varies only the occupations. The two uncut recovered targets use the prescribed logit shifts $x_1,x_2$ of the original base $p$. Apply the simultaneous uncut inverse to each pair, then delete the common bond in both inputs and the reference. The cut reference defines the cut ordinary Petz map. For both measured centers use the occupation probabilities of the actual cut symbol $K$ in order vacuum, high single in the fixed basis, low single, double,

$$
\bigl(\det(I-K),\;K_{--}-\det K,\;K_{++}-\det K,\;\det K\bigr). \tag{107}
$$

In particular the determinants retain the cut coherence. For finite $M>0$ solve $\mu_{2j}=I$ and $\mu_{1j}=I+M/n$ for $j=1,2$. In rows $(21,22,11,12)$ and variables $(x_1,x_2,\zeta_+,\zeta_-)$ the uncut Jacobian at the tie is

$$
\begin{pmatrix}
I_1'(a)&0&0&0\\
0&I_2'(b)&0&0\\
I_1'(a)&0&-a&0\\
0&I_2'(b)&-b&-b
\end{pmatrix}. \tag{108}
$$

The occupation derivatives are differences of Bernoulli logits, and the first two diagonal entries are $v_j\cdot(q_j-p)>0$. Subtracting the first two rows from the last two in order gives determinant $I_1'(a)I_2'(b)ab>0$. Proposition 13.1 and §17 give the uniform $O(e_N)$ estimate in $C^1$ for $e_N=(12t)^{2\ell}$. In the convergent series obtained by scaling the Hamiltonians, a changed coefficient must include a walk to $N+1$ and back, of length at least $2(N-1)$. Cauchy's bounds give the derivative estimate, using the analytic inverse on a smaller chart and the uniform probability gap. The full symbol expansion (94) gives residual $O(q_N+M/n)$ at the frozen tie. Preconditioning the actual four equations by (108) gives a contraction with derivative norm at most $1/2$ on a fixed sufficiently small neighborhood for large $N$. A ball of radius twice the preconditioned residual maps into itself and yields the exact centers. The calibration displacement is $O(q_N+M/n)$.

The moving uncut targets remain diagonal and the cutoff expansion is uniform. Thus (106) still gives the actual scaled angles. In particular $\kappa_m=c_*q_N+o(q_N)$ and $n\kappa_m^2\to\gamma$. The null commutator has an off-diagonal proportional at leading order to $\Delta(P_2-P_1)q_N$, nonzero by §31.

Let $\alpha>\beta$ be the limiting null one-particle eigenvalues $p_-^2,p_+^2$, and let $\alpha_j=q_{j,-}(1-q_{j,+})$ and $\beta_j=q_{j,+}(1-q_{j,-})$ be the recovered ones. Write $g=\log(\alpha/\beta)$ and $g_j=\log(\alpha_j/\beta_j)$, with $g_1=g-a>0$ and $g_2=g$. The gaps are $\Delta=\alpha-\beta$ and $\Delta_j=\alpha_j-\beta_j$.

**Proposition 32.1 (Four offsets on the deletion sequence).** The pinching loss limits $L_{ij}=\lim n(U_{ij}-\mu_{ij})$ are independent of $M$. The offsets in null order are

$$
\begin{aligned}
L_{ij}&=\Delta g_j(A_i-B_j)^2+\Delta(g-g_j)A_i^2
       +\Delta_j(\beta/\beta_j-\alpha/\alpha_j)B_j^2,\\
(D_{11},D_{12},D_{21},D_{22})&=(M+L_{11},\,M+L_{12},\,L_{21},\,L_{22}).
\end{aligned} \tag{109}
$$

**Proof.** Use the moving eigenvalue lists indexed by vacuum, high single, low single and double. The actual Umegaki entropy equals the relative entropy of the aligned lists plus $\Delta_{i,m} g_{j,m}\sin^2(\theta_i-\phi_j)$, by evaluating the recovered log block in the rotated null orbitals. Fixed-orbital pinching moves the two single probabilities of the null list by $\Delta_{i,m}\sin^2\theta_i$ with signs $(-,+)$. It changes the recovered list in the same way with its own gap and $\phi_j$. Expand the classical entropy at the moving lists. The null move contributes $\Delta_{i,m}(g_{i,m}-g_{j,m})\sin^2\theta_i$ to the loss, and the recovered move contributes its gap times the difference of low and high likelihood ratios times $\sin^2\phi_j$. The quadratic remainders are $O(h^4)$ by the uniform gap. Multiply by $n$ and use $nh^2=1$ and (106). This yields (109), and substituting the normalized coherences in (106) gives (50) in §17.

Data processing gives $L_{ij}\ge0$. Equality of the log gaps $g_2=g$ gives $\alpha/\alpha_2=\beta/\beta_2$ and $L_{22}=\Delta g(A_2-B_2)^2>0$. Also the factor $c_2$ of §17 equals $\Delta/\Delta_2$, and (89) gives same-sign $A_2,B_2$ of different magnitude. Thus the §17 selection criterion holds for $(i_*,j_*)=(2,2)$. Choose finite $M>1+\max_j L_{2j}$ large enough for (60). Then $D_{1j}>D_{2j}$ in both columns. The formulas for the leading angles and losses use the frozen tie, so this choice of $M$ affects the diagonal offsets in (109) and leaves the loss limits independent of it.

## 33. Collective testing with one bracketed binding null

Use the common particle-number and spin blocks of §§19 and 23. If a pattern has $\ell_s=d+2r$ single slots, the spin carrier is $\operatorname{Sym}^d(\mathbb C^2)$ with multiplicity $v=\binom{\ell_s}{r}-\binom{\ell_s}{r-1}$. A one-copy single-sector matrix $B$ acts as $(\det B)^r\operatorname{Sym}^d B$ on that carrier, tensored with identity on the multiplicity. Vacuum and double slots provide scalar factors. Compression to the common blocks preserves all actual risks. [Keyl–Werner, §II](https://arxiv.org/html/quant-ph/0102027#S2)

Let $R_i(K),S_j(K)$ be the largest null and recovered eigenvalues in block $K$ with scalar and determinant factors included. The recovered spin block is $S_j(K)e^{-g_{j,m}K_j}$, where $K_j$ counts excitations from its high orbital. The conditional null in its own axis has a truncated geometric law for the excitation $k$, with uniformly bounded first and second moments. Set $t_{ij}=\sin^2(\theta_i-\phi_j)=O(1/n)$ and

$$
Y_{ij}(K)=\log(R_i(K)/S_j(K))+d g_{j,m}t_{ij},\qquad
\mathbb E_i[(K_j-dt_{ij})^2\mid K]\le C(1+dt_{ij}). \tag{110}
$$

For the moment bound, in the null spin basis the diagonal of $K_j$ at excitation $k$ is $dt_{ij}+(1-2t_{ij})k$. The two off-diagonal squared entries are $t_{ij}(1-t_{ij})(k+1)(d-k)$ and $t_{ij}(1-t_{ij})k(d-k+1)$. These are the adjacent entries of the sum of the rotated one-spin low projections on normalized symmetric vectors. Average the squared norm against the conditional geometric law. With $d\le m$, the conditional tail of $g_{j,m}K_j$ at distance $zn$ from $d g_{j,m}t_{ij}$ is $O_z(1/n)$ for each fixed $z>0$.

Couple the block label to the null eigen-orbital counts. The high-minus-low count $d-2k$ is a sum of $m$ bounded independent variables with mean $\Delta_{i,m}$ per copy. Thus $k=O_{\Pr}(1)$ and $d=m\Delta_{i,m}+O_{\Pr}(n)$. The aligned list score equals $\log(R_i/S_j)+(g_{j,m}-g_{i,m})k$ for the same four counts in both columns. Equation (109)'s entropy identity then gives an $O_{\Pr}(1)$ difference between the centered block score $Y_{ij}-mU_{ij}$ and the centered list score, simultaneously in $j$. The limiting centered summands are $-a(X_+-p_+)$ and $-b(X_++X_--1)$ for independent bits of means $p_+,p_-$. The bounded triangular-array CLT gives

$$
\left(\frac{Y_{i1}-mI}{n},\frac{Y_{i2}-mI}{n}\right)
\ \Longrightarrow\ (Z_1+D_{i1},Z_2+D_{i2}). \tag{111}
$$

This is the Umegaki-centered law used by Theorem 19.1. For the converse at $L=mI+nx$, a bad block for null $i$ has some $Y_{ij}\le L-zn$. Assign one such $j$ to that block. On the projection onto $g_{j,m}(K_j-dt_{ij})\le zn/2$, the alternative is at least $R_i(K)e^{-L+zn/2}$ times the projection, and the null block is at most $R_i(K)I$. Summing over the actual multiplicities with the two cost constraints bounds accepted restricted null mass by $2e^{-zn/2}$. The excluded null mass is $O_z(1/n)$ by (110). Hilbert–Schmidt triangle, applied to the direct sum of the accepting effect square roots times the null square roots, bounds the full accepted null mass on bad blocks by the square of the sum of the two square roots. This tends to zero. Use (111) and send $z\downarrow0$ to get the lower bound in (90). The maximum over the two null rows is row 2 because both $D_{1j}>D_{2j}$.

For the direct bound fix $z>0$. The actual high orbital for null 2 lies strictly between the two actual recovered high orbitals for all large rows by (89). Apply the projection of §24, (80), to row 2. Use zero on blocks where some $Y_{2j}<L+zn$. In the other blocks use

$$
\begin{aligned}
k_j&=\max\left(0,\left\lceil\frac{L+zn/2-\log(R_2(K)/S_j(K))}{g_{j,m}}\right\rceil\right),
& Q_j&=\mathbf 1_{\{K_j<k_j\}},\\
P_{2,K}&=I-\operatorname{proj}(\operatorname{ran}Q_1+\operatorname{ran}Q_2).
\end{aligned} \tag{112}
$$

This projection has support in $K_j\ge k_j$ for both $j$. Each block costs at most $(d+1)R_2(K)e^{-L-zn/2}$ under either alternative, including when the unrounded cutoff is nonpositive. Since $\sum_K v R_2(K)\le1$, the full cost is at most $(m+1)e^{-L-zn/2}$.

For clarity, let $\ell_j$ be the projective distance from the null 2 high orbital to recovered orbital $f_j$. Here distance is $\arccos|\langle u,v\rangle|$ for unit vectors. We have $\ell_j\le Ch$. Whenever $Q_j\ne0$, (112) gives $k_j-1<d\sin^2\ell_j-zn/(2g_{j,m})$. Thus $\ell_j\ge c_z h$. For fixed $\eta>0$ small with $\eta<c_z/2$ and $2C\eta<z/(4g_{\max})$, consider the cap about $f_j$ of radius $\ell_j-\eta h$. On its boundary the binomial mean $d\sin^2(\ell_j-\eta h)$ is $O(n)$ and exceeds $k_j-1$ by at least $zn/(4g_{\max})$, by the bound $2C\eta n$ on the change in the mean. Outside that cap the coherent-state excitation law stochastically dominates the boundary binomial. The binomial bound $\Pr(X\le\mu-v)\le e^{-v^2/(2\mu)}$ follows from exponential Markov and $e^{-s}-1+s\le s^2/2$ for $s\ge0$. It gives $\|Q_j u^{\otimes d}\|^2\le e^{-c n}$ outside the cap, uniformly on the blocks used.

Bracketing gives $\ell_1+\ell_2=\operatorname{dist}(f_1,f_2)$, so the shrunk caps are disjoint when both are present. The invariant probability measure on the complex projective line resolves the identity on $\operatorname{Sym}^d$ as

$$
I=(d+1)\int |u^{\otimes d}\rangle\langle u^{\otimes d}|\,d\nu(u).
$$

This follows by unitary invariance, irreducibility and trace. At each point at least one projected coherent norm is exponentially small. Integration yields $\delta=\|Q_1Q_2\|\le(m+1)e^{-c n/2}$, with $\delta=0$ if either projection vanishes. The projection on the sum of their ranges is bounded by $(Q_1+Q_2)/(1-\delta)$. Indeed the addition map from the direct sum of the ranges has Gram operator bounded below by $(1-\delta)I$. Each $Q_j$ has conditional row-2 null mass $O_z(1/n)$ by the margin in (112) and (110). Thus (111) bounds the limiting worst large-row rejection for the row-2 branch under its null by $\Pr\{\min_j(Z_j+D_{2j})<x+z\}$.

For row 1 take the fixed-orbital word likelihood projection $P_1$ accepting on both actual measured likelihood scores $\ge L+zn/2$. Change of measure gives each actual alternative cost at most $e^{-L-zn/2}$. By the exact measured centers and the same limiting classical covariance, its row-1 rejection tends to $\Pr\{\min_j(Z_j+M)<x+z/2\}$. Its membership depends on the common particle-number pattern and total fixed-orbital excitation. Both commute with the spin decomposition. Combine $P_1$ with the direct sum $P_2$ of (112) via (82),

$$
P=\mathbf 1_{[1/m,\infty)}(P_1+P_2). \tag{113}
$$

The projection inequality $P\le m(P_1+P_2)$ bounds both actual alternative costs by $m(m+2)e^{-L-zn/2}\le e^{-L}$ eventually. For either branch $\|(I-P)P_i\|\le m^{-1/2}$, because $(I-P)P_i(I-P)\le(I-P)/m$. Hilbert–Schmidt triangle bounds square-root rejection of $P$ under each null by the corresponding branch square-root rejection plus $m^{-1/2}$. Since $M>D_{2j}$ in both columns, the row-1 limiting bound is below the row-2 bound. Send $z\downarrow0$ to match the converse at every $x$.

The Gaussian density is positive since $\det\Sigma=V^2a^2b^2>0$. The crossing distribution is continuous and strictly increasing, giving the exponent in (90) by squeezing the threshold around $x_\epsilon(D_2)$. For a single level-$\epsilon$ sequence take the largest integer $q\le m$ for which (113) with $x=x_\epsilon(D_2)-2/q$ and $z=1/q$ meets the two actual cost constraints and the actual level constraint. Each fixed $q$ is feasible eventually, so the chosen $q$ tends to infinity. On finite rows with no such $q$, use identity at threshold zero. This constructs the stated sequence of PVMs.

## 34. Operational activity of both alternatives

**Corollary 34.1 (Strict binary gaps and strict gain over fixed-orbital testing).** Along Theorem 29.1's sequence, the exponent coefficient with only recovered alternative $j$ is $D_{2j}+\sqrt{\Sigma_{jj}}\Phi^{-1}(\epsilon)$, where $\Phi$ is the standard normal CDF. Each of the two coefficients strictly exceeds $x_\epsilon(D_2)$ by a finite positive amount. The fixed-orbital coefficient $x_\epsilon((0,0))$ is strictly smaller than $x_\epsilon(D_2)$.

**Proof.** The one-score version of (110)–(111) and §20 gives the converse. For achievability use the single-alternative spectral projection of (112) separately for each null on its own good blocks. The same conditional moment bound gives vanishing rejection on those blocks, with cost at most $(m+1)e^{-L-zn/2}$ per branch. Both projections are blockwise spectral projections of the same alternative, so their union costs at most twice that quantity. Let $z\downarrow0$ and use the one-score crossing, with row 2 binding. At the single-alternative coefficient the omitted score rejects on an open set where the retained score accepts. The nonsingular Gaussian gives that set positive probability, so the two-alternative crossing is strictly smaller for each deletion.

In the measured experiment the union of the two sets where both corresponding likelihoods are $\ge L+\log 2$ has each cost at most $e^{-L}$. For any feasible measured test its accepted mass under a null on the union where some corresponding likelihood is $\le L-zn$ is at most $2e^{-zn}$. Using the joint measured CLT and the exact measured rows $(0,0)$ and $(M,M)$ gives coefficient $x_\epsilon((0,0))$. Since $D_{21}=L_{21}\ge0$ and $D_{22}=L_{22}>0$, the nonsingular Gaussian gives a strictly larger crossing for $D_2$.

The geometric-mean comparison uses §25, equation (84). Put $u_j=g_j/2$, $H=(u_1+u_2)/2$, $w=\sinh u_2/(\sinh u_1+\sinh u_2)$, $w_0=u_2/(u_1+u_2)$, $v=B_2-B_1$ and $s_i=A_i-B_1$. The correction there is

$$
C_i=\Delta\bigl[4H(w-w_0)s_i v+
(2H(w_0-w^2)-2w(1-w)\sinh H\cosh H)v^2\bigr].
$$

With the $t,s,p$ of §31 fixed and the tied shift taken small, $s_i/v$ stays bounded by the distinct linear angle coefficients and the common normalization in (106). As the shift decreases to zero, $u_j,H\to g/2>0$ and $w,w_0\to1/2$. Hence $C_i/(\Delta v^2)$ tends to $(g/2-\sinh(g/2)\cosh(g/2))/2<0$. The shifts can therefore be chosen so that $C_i<0$ on both rows. The third score of §25 is the average of the two scores minus $C_i$, and so leaves their minimum unchanged on this sequence. [Mosonyi–Szilágyi–Weiner, (IV.95)–(IV.97)](https://arxiv.org/html/2011.04645v2#S4.SS1)

## 35. Provenance, scope and replay for the deletion sequence

The physical inverse, Gibbs cutoff coefficient, positive tie, diagonal calibration and joint converse come from Theory #173, especially §§13 and 16–20. The bracketing projection, spectral union bound and geometric-mean coefficient come from Theory #190, §§23–25, in particular (80), (82) and (84). The first-pole cancellation for the actual ordinary Petz cutoff, strict small-hopping correction and one-binding-row achievability for this calibrated sequence are derived in this append. [Theory #173 primary manuscript](https://github.com/the-omega-institute/trureturing-source-theories/blob/25077012c73fd2f353f7eaf15a52d81e35f84989/docs/develop/theory/JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md#L700) · [Theory #190 primary manuscript](https://github.com/the-omega-institute/trureturing-source-theories/blob/a8441a3b8ddb92ae30087b8a1a6a80208ae34725/docs/develop/theory/JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md#L1111)

Theorem 29.1 settles deletion-only specialization on the calibrated even-cut sequence of §32. Row 2 is bracketed and controls both Umegaki columns. Row 1 lies outside the bracket and has strict measured-center slack. The exact optimum for general nonbracketing arrays and achievability without these conditions on binding and slack remain open.

This append uses *Signed critical angles from deletion of a single Jacobi bond* (SHA-256 `0981854d43d89dcd01d9da9e25458baddb6f592f17a069f2046377a30ec0cc99`) and the separate *Independent audit of the deletion-only Jacobi critical-angle proof* (SHA-256 `917d50a97f7af05f28859107d46dc95e1cabf67e4c45fff41178f6b58a9d2112`). The audit checked the pole normalization and its uniform remainder, small-hopping derivative, physical diagonal calibration, all four actual Umegaki offsets and both collective branches. It checked source identity against the two pinned Theory revisions above, the Gaussian Petz formula of Swingle–Wang, the tensor decomposition of Keyl–Werner and the mean comparison of Mosonyi–Szilágyi–Weiner.

The replay uses Python 3 and mpmath 1.3.0 at 100 decimal digits. It computes the exact finite four-site slope numerically by the divided difference and finite Petz transfer factors. The scaled ratio excess runs from $0.0271380079776543$ at $t=0.05$ to $0.0271887773871362$ at $t=0.005$, approaching $0.0271892903301799$. The pole check uses a single fourth-site onsite perturbation and a chain of length 32 as a numerical half-line approximation. Observed/predicted Gibbs and Petz ratios are $(1.00000002392,0.999999865058)$ at $N=8$ and $(1.00000000267,0.999999963589)$ at odd $N=9$. At $N=16$ both differ from 1 by less than $3\cdot 10^{-12}$. The replay's Petz ratio assertion permits an absolute ratio error of $0.5$. [Numerical replay](../jacobi-deletion-only-critical-angles-20261202/replay.py)

The independent audit also reproduced the scaled onsite derivative and the transfer coefficients exactly in SymPy, including the absence of powers below $t^6$ in the slope-difference coefficients and the strict correction in (105). Its separate 90-digit finite Petz odds-sandwich calculation used four onsite and two bond perturbations, with length 28 as the numerical half-line approximation. Its relative full-block coefficient errors for Gibbs and Petz were $(2.392\cdot10^{-8},3.429\cdot10^{-8})$ at $N=8$, $(2.668\cdot10^{-9},7.168\cdot10^{-9})$ at odd $N=9$ and $(5.737\cdot10^{-16},3.517\cdot10^{-13})$ at $N=16$. The half-line expansion, moving calibration, entropy offsets and testing limits follow analytically from §§30–34.

## 追加锚（本行以下为增补区）

## 36. A strict geometric-mean converse from a common Jacobi bond deletion

The construction uses the diagonal inverse of Proposition 2.1, the fixed-orbital calibration and spin tests of Theory #173, the geometric-mean converse of Theory #190, and the cut-reference first-pole expansion of Theory #195. A new tied pair of logit shifts yields an unbracketed binding null and a positive geometric-mean correction. [Theory #173, §§16–20](https://github.com/the-omega-institute/trureturing-source-theories/blob/25077012c73fd2f353f7eaf15a52d81e35f84989/docs/develop/theory/JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md#L700) · [Theory #190, §25](https://github.com/the-omega-institute/trureturing-source-theories/blob/a8441a3b8ddb92ae30087b8a1a6a80208ae34725/docs/develop/theory/JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md#L1237) · [Theory #195, §§29–35](https://github.com/the-omega-institute/trureturing-source-theories/blob/473c682e8071988bfb49223a382351d38ff19869/docs/develop/theory/JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md#L1393)

**Theorem 36.1 (Actual common-bond-deletion separation).** For each $\gamma>0$ there is a connected positive-hopping Jacobi collar at inverse temperature $1$, with two Gibbs inputs and their ordinary Petz returns. One sequence with fixed parameters independent of $\epsilon$ contains every sufficiently large cut with $N-4$ even, with strictly increasing rounded copy counts $m=m_N$. All uncut Gibbs and recovered symbols are diagonal in the same fixed orbitals at every row. The uncut and actual cut observed states have nonzero hopping covariance between the two physical sites and are nonproduct there. Each row cuts the same bond $(N,N+1)$ in both inputs and the reference, and the ordinary Petz map uses that cut reference.

Let $\rho_i,\sigma_j$ for $i,j\in\{1,2\}$ be the four actual cut Fock densities. Let $\Pi$ be pinching in the fixed orbital occupation PVM and put $\kappa_m=\max_{S\in\{\rho_1,\rho_2,\sigma_1,\sigma_2\}}\|S-\Pi S\|_{\mathrm{op}}$. On this sequence, with $n=\sqrt m$ and $h=m^{-1/4}$, we have $n\kappa_m^2\to\gamma$. The two cut nulls eventually fail to commute. The two recovered alternatives have distinct limiting occupations and a nonzero signed relative-angle limit at scale $h$. Both null angle limits lie strictly outside the recovered angle interval. The actual pinched centers are $\mu_{1j}=I$ and $\mu_{2j}=I+M/n$, where the positive tie $I$ and the finite $M$ are fixed. All four finite offsets $\lim n(U_{ij}-I)$ of the actual Umegaki entropies $U_{ij}$ are given by (129).

For real $L$ let $\pi_m(L)$ be the infimum of $\max_i[1-\operatorname{Tr}(T_{\rm acc}\rho_i^{\otimes m})]$ over one common effect $0\le T_{\rm acc}\le\mathbf 1$ with $\operatorname{Tr}(T_{\rm acc}\sigma_j^{\otimes m})\le e^{-L}$ for both $j$. The feasible set is compact and contains the zero effect, so the infimum is attained. The feasible exponent at error $\epsilon$ is therefore $H_m(\epsilon)=\sup\{L:\pi_m(L)\le\epsilon\}$. Write $x_\epsilon^{(2)}$ for the joint Gaussian crossing centered at the two Umegaki offsets of row 1, and $x_\epsilon^{(3)}$ for the crossing after adding the geometric-mean score from §40. Then for every $0<\epsilon<1$, along the full even-cut sequence,

$$
x_\epsilon((0,0))<
\liminf_m\frac{H_m(\epsilon)-mI}{n}
\le \limsup_m\frac{H_m(\epsilon)-mI}{n}
\le x_\epsilon^{(3)}<x_\epsilon^{(2)}<
\min_{j=1,2}x_\epsilon^{(j,\mathrm{bin})}. \tag{114}
$$

Here $x_\epsilon((0,0))$ is the exact fixed-orbital coefficient and $x_\epsilon^{(j,\mathrm{bin})}$ is the exact coefficient for testing both nulls against recovered alternative $j$ alone. Both exact coefficient limits hold on the full even-cut sequence. In particular, each deletion improves the exponent at order $n$, with finite normalized upper bounds on the gains. One further subsequence gives finite limits of $(H_m(\epsilon)-mI)/n$ simultaneously at every $0<\epsilon<1$, with the strict separations in (114). The exact compound coefficient and convergence on the full even-cut sequence remain open. The copy counts here are the prescribed $m_N$.

The proof uses the physical slopes in §37 to construct the tie in §38. Section 39 gives the exact cut calibration and four offsets. Sections 40–41 prove the common-effect bound, the exact fixed-orbital and single-alternative limits, and the simultaneous subsequence assertion.

## 37. The signed physical slopes in the diagonal inverse chart

Let $H_0$ on the half-line have zero onsite fields and hopping $t>0$ except for hopping $0<s<t$ at $(4,5)$. Write $J$ and $O$ for the inclusions of the first four and first two sites, and $E$ for the inclusion of sites $2$ onward. The perturbation $W$ consists of four onsite fields and changes to the first two bonds. Set $f(z)=(1+e^z)^{-1}$ and $g_0(x)=\sqrt{x(1-x)}$. For the uncut or the cut geometry use the reference and retained space of that geometry in

$$
\begin{aligned}
D&=f(H_0),& C&=f(H_0+JWJ^T),& B&=E^TDE,\\
T&=g_0(D)E g_0(B)^{-1}E^T,& R&=D+T(C-D)T^T,&
F(W)&=(O^TCO,O^TRO).
\end{aligned} \tag{115}
$$

Proposition 2.1 identifies (115) as the ordinary Petz rule, including the half-line interpretation. For the finite geometry the common deletion of $(N,N+1)$ block-diagonalizes the three Hamiltonians. The common tail drops out of the observed formula by direct-sum functional calculus. The prefix calculation uses both $D_N=f(H_{0,N})$ and its retained compression $E^TD_NE$ in the transfer. Use the analytic inverse branch of the uncut $F$ with positive bonds and a uniform faithful density gap.

Use real orbitals $u_-=(e_1-e_2)/\sqrt 2$ and $u_+=(e_1+e_2)/\sqrt 2$. Let $K(p)$ be diagonal in these orbitals with occupations indexed in $(+,-)$ order. Write $d_+(t,s)$ for the symmetric orbital occupation of $O^TDO$. Take complementary $p$ with $p_+<1/2$ close to and distinct from $d_+$. Put $\Delta=p_--p_+>0$, $V=p_+(1-p_+)$, $u=\log(p_-/p_+)>0$, and $\vartheta=\operatorname{logit}(p)$ componentwise. For small $\xi$ set $q(\xi)=\operatorname{logistic}(\vartheta+\xi)$, $W(\xi)=F^{-1}(K(p),K(q(\xi)))$ and $\Delta_q(\xi)=q_-(\xi)-q_+(\xi)>0$. Each uncut symbol in this chart is diagonal with a positive orbital gap. Its site off-diagonal is nonzero because the orbital means differ.

For $z=i\pi$ set $G=J^T(z-H_0)^{-1}J$, $L=O^TT(z-H_0)^{-1}J$, $U=Ge_4$ and $M_W=W(I-GW)^{-1}$, where $e_4$ is in four-site coordinates. For vectors with at least two entries write $F_0(v)=\operatorname{Re}[i(v_1^2-v_2^2)]$. Define

$$
\begin{aligned}
y&=\frac{2t}{\sqrt{\pi^2+4t^2}+\pi},&
\ell&=N-4,& q_N&=y^{2\ell},& c&=s^2(y/t)(1+y^2),\\
P(W)&=cF_0((I+GM_W)U),&
Q(W)&=cF_0(O^TJU+LM_WU),\\
A(\xi)&=\frac{P(W(\xi))}{c\Delta},&
B(\xi)&=\frac{Q(W(\xi))}{c\Delta_q(\xi)} .
\end{aligned} \tag{116}
$$

The cut-minus-uncut off-diagonal entries in $(u_-,u_+)$ order are, uniformly on a compact collar,

$$
(-1)^\ell q_N P(W)+o(q_N),\qquad (-1)^\ell q_N Q(W)+o(q_N). \tag{117}
$$

Proposition 30.1 gives the full observed site-matrix difference $2\operatorname{Re}[ic(-1)^\ell q_N vv^T]+o(q_N)$ for each of the corresponding vectors in (116), restricted to the first two coordinates for the Gibbs symbol. The tail Schur complement supplies the first variation $ic(-1)^\ell q_N UU^T$ at $z=i\pi$. The local Cauchy formula for the cut variation of $L$ gives the first two rows of that variation. Its arcsine integral correction is $o(q_N)$ by the displaced nearest poles for almost every arcsine parameter and the uniform dominated bound of §30. The recovered variation includes the cut reference and both transfer variations and gives the full square in $Q$. The complex symmetric products use ordinary transpose. Taking half the site diagonal difference gives (117). [Theory #195, Proposition 30.1](https://github.com/the-omega-institute/trureturing-source-theories/blob/473c682e8071988bfb49223a382351d38ff19869/docs/develop/theory/JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md#L1416)

**Proposition 37.1 (Equal coordinate derivatives and strict signed slope order).** The parameters can be chosen with $t>0$ small, then $s>0$ small, then complementary $p$ sufficiently close to and distinct from the reference, so that

$$
A(0)=B(0)=0,\quad
\partial_+A(0)=\partial_-A(0)=K_G,\quad
\partial_+B(0)=\partial_-B(0)=K_R,\qquad K_R<K_G<0. \tag{118}
$$

At complementary $p$, particle-hole symmetry and uniqueness of the inverse on a symmetric chart make $W(0)$ bond-only. Reversing the onsite fields transforms each output site matrix $K$ into $I-S_oKS_o$ for $S_o=\operatorname{diag}(1,-1)$. Thus the inverse derivative there splits the site-diagonal and site-off-diagonal outputs. On the bond-only subspace the site diagonals are $1/2$ for Gibbs and Petz in both geometries, so $P$ and $Q$ and their bond derivatives vanish there. The two $\xi$ coordinate derivatives at zero give the same recovered site-diagonal output $(V/2,V/2)$ with the Gibbs output fixed. This proves the equalities in (118), since the denominator derivatives multiply vanishing numerators.

To compare the slopes start at the reference occupation $p_+=d_+(t,0)$, $W=0$ and $s=0$. The functions $P/c,Q/c$ extend continuously to $s=0$ by (116). For the unit variation of both recovered site diagonals at fixed Gibbs symbol, the onsite inverse direction $w$ satisfies $t^6w\to(0,0,0,-9216/5)$ by the rescaled diagonal Jacobian of Proposition 2.1. In the four-site prefix the transfer's first two rows are

$$
(-t^2/8+O(t^4))e_3^T,\qquad
(1-t^2/8+O(t^4))e_2^T+(-5t^4/384+O(t^6))e_4^T.
$$

At $W=0$ the derivative of $M_W$ is $dW$. Write $F_G,F_R$ for the derivatives of $P/c,Q/c$ in direction $w$. The Gibbs coefficient before taking $\operatorname{Re}(2i\,\cdot)$ is $U_l(U_1G_{1l}-U_2G_{2l})$ at $w_l$. The path resolvent gives $G_{jl}=O(t^{|j-l|})$ for each entry, so every coefficient is $O(t^4)$. Its coefficient at $l=4$ is $-t^4/z^7+O(t^6)$. In the difference the coefficient is $U_l[U_1(L_{1l}-G_{1l})-U_2(L_{2l}-G_{2l})]$. Inserting the two transfer rows cancels all terms below order $t^6$ for every $l$. At $l=4$ the bracket before multiplication by $U_4=1/z+O(t^2)$ is $t^6(5/(384z^4)-1/z^8)+O(t^8)$. Thus in both scaled limits only $l=4$ survives by the limit of $t^6 w$ and the respective coefficient orders. Evaluating at $z=i\pi$ gives

$$
t^2 F_G\longrightarrow-\frac{18432}{5\pi^7},\qquad
F_R-F_G\longrightarrow-\frac{18432}{5\pi}
\left(\frac{5}{384\pi^4}-\frac1{\pi^8}\right)<0. \tag{119}
$$

The second sign uses $\pi^4>384/5$. At the reference occupation the slopes in (118) are $V/(2\Delta)$ times the two unit-output slopes. Choose $t>0$ small so that $F_R<F_G<0$ and the inverse and cutoff hypotheses of #173 hold, including $12t<1$ and $(12t)^3<y^2$. With $t$ fixed choose $s>0$ sufficiently small, and then choose a sufficiently small positive displacement $p_+-d_+(t,s)$. Positivity of the gaps and the divided slope inequalities persist by continuity. Positive dyadics suffice as the small parameters and displacement. [Theory #173, Proposition 2.1 and §13](https://github.com/the-omega-institute/trureturing-source-theories/blob/25077012c73fd2f353f7eaf15a52d81e35f84989/docs/develop/theory/JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md#L11) · [Theory #195, §31](https://github.com/the-omega-institute/trureturing-source-theories/blob/473c682e8071988bfb49223a382351d38ff19869/docs/develop/theory/JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md#L1514)

## 38. An exact positive-entropy tie with a positive mean correction

Put $\psi(v)=\sum_l\log(1+e^{v_l})$ and $I(\xi)=\psi(\vartheta+\xi)-\psi(\vartheta)-\xi\cdot p$. With the derivatives in (118) define

$$
\begin{aligned}
T_A&=\tfrac12(\partial_-^2 A(0)-\partial_+^2 A(0)),&
T_B&=\tfrac12(\partial_-^2 B(0)-\partial_+^2 B(0)),\\
K_0&=(u\coth u-1)(K_G-K_R)>0,&
J_\ast&=\tfrac12(\sinh u\cosh u-u)>0 .
\end{aligned} \tag{120}
$$

The signs use $\tanh u<u$ and $\sinh(2u)>2u$ for $u>0$. Choose $\tau=K_0/(2J_\ast)$ if $(K_G/K_R)(\tau-T_B)+T_A$ is nonzero there, and $\tau=K_0/(3J_\ast)$ otherwise. The affine function has nonzero slope, so one of the choices has a nonzero value. Set

$$
k=(\tau-T_B)/K_R-\Delta/3,\quad
\xi_1=(a,0),\quad \xi_2=(ka^2,b(a)),\qquad I(\xi_2)=I(\xi_1)=I. \tag{121}
$$

**Proposition 38.1 (Tied unbracketed angles and positive correction).** For sufficiently small fixed $a>0$, (121) has a positive analytic branch $b(a)$ with $b(a)=a+\Delta a^2/3+O(a^3)$. The common entropy $I$ is positive. If $A_i^0=A(\xi_i)$ and $B_j^0=B(\xi_j)$, then $B_1^0<B_2^0<\min_i A_i^0<0$, the $A_i^0$ are distinct, and the geometric-mean coefficient in (126) is positive for both rows.

To obtain the tie write $b=ar$ and divide the equation by $a^2$. The leading difference is $V(r^2-1)/2$, with derivative $V>0$ at $r=1$. The third derivatives of $\psi$ in the complementary coordinates are $V\Delta$ and $-V\Delta$ in $(+,-)$ order. The first coordinate $ka^2$ enters the second entropy at order $a^4$. The implicit function theorem and the cubic comparison give

$$
b(a)=a+(\Delta/3)a^2+O(a^3). \tag{122}
$$

Strict convexity gives $I>0$ for every sufficiently small fixed $a>0$. From (118), (121) and (122),

$$
\begin{aligned}
A_i^0&=K_G a+O(a^2),& B_j^0&=K_R a+O(a^2),\\
A_i^0-B_1^0&=(K_G-K_R)a+O(a^2),&
B_2^0-B_1^0&=\tau a^2+O(a^3),\\
A_2^0-A_1^0&=\big[(K_G/K_R)(\tau-T_B)+T_A\big]a^2+O(a^3).
\end{aligned} \tag{123}
$$

Let $\alpha=p_-^2$, $\beta=p_+^2$, so $\alpha-\beta=\Delta$ and $g=\log(\alpha/\beta)=2u$. Put $\alpha_j=q_-(\xi_j)(1-q_+(\xi_j))$, $\beta_j=q_+(\xi_j)(1-q_-(\xi_j))$, $\Delta_j=\alpha_j-\beta_j$ and $g_j=\log(\alpha_j/\beta_j)$. With $u_j=g_j/2$ put

$$
H=(u_1+u_2)/2,\qquad
w=\frac{\sinh u_2}{\sinh u_1+\sinh u_2},\qquad
w_0=\frac{u_2}{u_1+u_2},\qquad
J(a)=2H(w_0-w^2)-2w(1-w)\sinh H\cosh H. \tag{124}
$$

The exact gaps give $u_1=u-a/2$ and $u_2=u+(b(a)-ka^2)/2$. At $a=0$, $H=u$, $w=w_0=1/2$, $H'=0$, $w'=\coth(u)/4$ and $w_0'=1/(4u)$. Consequently

$$
H=u+O(a^2),\qquad
4H(w-w_0)=(u\coth u-1)a+O(a^2),\qquad
J(a)=-J_\ast+O(a). \tag{125}
$$

The geometric-mean angle correction of (84) on the unscaled physical angles now has, for each $i$, the expansion

$$
\begin{aligned}
&4H(w-w_0)(A_i^0-B_1^0)(B_2^0-B_1^0)+J(a)(B_2^0-B_1^0)^2\\
&\qquad=(K_0\tau-J_\ast\tau^2)a^4+O(a^5)>0 .
\end{aligned} \tag{126}
$$

Both choices have $0<\tau<K_0/J_\ast$. After fixing $t,s,p$ choose a positive dyadic $a$ sufficiently small for (123), (126), the positive gaps, the inverse conditions and the strict tilt separation in §41. Keep this $a$ fixed before the copy limit. The directions $(1,0),(1,1)$ in §§16 and 29 have $B_2^0-B_1^0$ of nonzero linear order because their tie ratio tends to $1/\sqrt 2$. In that family the cross term is cubic and the negative squared term is quadratic in $a$. Here the transverse shift in (121) makes both terms quartic.

## 39. Exact calibration on even cuts and the four Umegaki offsets

Freeze the two diagonal pairs $(K(p),K(q(\xi_j)))$, and use their uncut inverse images. For even $\ell=N-4$ let $h_N$ be the maximum absolute orbital off-diagonal of the four frozen cut symbols. Set

$$
\begin{aligned}
D_{\max}&=\max\{|\Delta A_1^0|,|\Delta A_2^0|,
                   |\Delta_1 B_1^0|,|\Delta_2 B_2^0|\}>0,\\
m_N&=\operatorname{round}(\gamma^2/h_N^4),&
n&=\sqrt{m_N},& h&=m_N^{-1/4},& \chi&=\sqrt{\gamma}/D_{\max}.
\end{aligned} \tag{127}
$$

By (116)–(117), $h_N=cq_ND_{\max}+o(q_N)$, with $h_{N+2}/h_N\to y^4<1$. Thus $m_N$ is eventually strictly increasing across even cuts, $n h_N^2\to\gamma$ and $cq_N/h\to\chi$.

Prescribe the constants $A_i=\chi A_i^0$ and $B_j=\chi B_j^0$ before calibration. The $L_{ij}$ on the right of (129), the $C_i$ in (130), and the tilt constant $\eta_\ast$ in §41 depend only on the frozen data and $\gamma$. Choose one finite $M$ satisfying both $M>1+\max_j L_{1j}+|C_2-C_1|$ and $M>\eta_\ast+1$ before solving for any finite-row parameters.

**Proposition 39.1 (Actual cut calibration and all four offsets).** Every sufficiently large even $\ell$ admits exact calibration at the rounded count (127). With both inputs and the reference cut as in (115), the fixed orbital occupation pinching $\Pi$ of the actual Fock densities yields pinched relative entropies

$$
\mu_{1j}=I,\qquad \mu_{2j}=I+M/n\qquad (j=1,2). \tag{128}
$$

The actual one-particle angles divided by $h$ converge to $A_i$ and $B_j$. In row-major order the four Umegaki offsets are $(L_{11},L_{12},M+L_{21},M+L_{22})$, where

$$
\begin{aligned}
L_{ij}
&=\lim_m n(U_{ij}-\mu_{ij})\\
&=\Delta g_j(A_i-B_j)^2+\Delta(g-g_j)A_i^2
     -\Delta_j\left(\frac{\alpha}{\alpha_j}-\frac{\beta}{\beta_j}\right)B_j^2,\\
D_{1j}&=\lim_m n(U_{1j}-I)=L_{1j},&
D_{2j}&=\lim_m n(U_{2j}-I)=M+L_{2j}.
\end{aligned} \tag{129}
$$

Use directions $v_1=(1,0)$ and $v_2=(ka^2/b(a),1)$, and move the magnitudes from $(a,b(a))$ to $(x_1,x_2)$. Keep uncut null 1 at $K(p)$ and give uncut null 2 means $p+z$ for $z=(z_+,z_-)$. At every vector $(x_1,x_2,z_+,z_-)$ solve the two independent uncut inverse problems with recovered targets $K(q(x_jv_j))$, using the same base logit $\vartheta$ for both. Then apply the common deletion to the two inputs and their reference, with the ordinary Petz rule (115). For a cut symbol $K$, the actual pinched probabilities in vacuum, high single, low single and double order are $\det(I-K),\,K_{--}-\det K,\,K_{++}-\det K,\,\det K$. The determinants include the cut coherence.

In row order $(11,12,21,22)$, the uncut Jacobian of the four centers has diagonal upper-left block with entries $(d/dx)I(xv_1)|_{x=a}$ and $(d/dx)I(xv_2)|_{x=b(a)}$, both positive by strict radial convexity. The upper-right block is zero. The lower-right block has rows $-\xi_1^T,-\xi_2^T$ and determinant $ab(a)>0$. The cutoff estimate in $C^1$ of §17 applies on this compact diagonal chart. It uses the common norm bound, walk agreement and analyticity of the functions in (115), uniformly for these directions. The full matrix first-pole estimate gives a center residual of order $O(q_N+M/n)$ at the frozen tie. The inverse of the uncut Jacobian preconditions the equation as a fixed-point map with derivative norm at most $1/2$ on a fixed small ball for large $N$. The concentric ball of radius twice the preconditioned residual maps to itself. The exact solutions of (128) have displacement $O(q_N+M/n)$.

For the actual cut null and recovery high orbitals choose the unit vectors with positive $u_-$ component. Let $\theta_i$ and $\phi_j$ be the corresponding signed angles toward $u_+$. The one-particle Fock block $K-\det(K)I_2$ has the same off-diagonal, gap and eigenvectors as $K$. The entire uncut calibration chart stays diagonal, so (117) and its uniformity at the moving parameters give $\theta_i/h\to A_i$ and $\phi_j/h\to B_j$. In detail, for an orbital off-diagonal $r$ the high angle is $\tfrac12\arctan(2r/(K_{--}-K_{++}))$, and the gaps converge to $\Delta,\Delta_j$. Likewise $\kappa_m/h_N\to1$ because the one-particle off-diagonal is the sole entry up to transpose removed by $\Pi$. Hence $n\kappa_m^2\to\gamma$. In $(u_-,u_+)$ order the $(-,+)$ entry of the actual cut null commutator is $cq_N\Delta^2(A_2^0-A_1^0)+o(q_N)$, nonzero eventually by (123). The two actual cut null Fock densities have this same commutator entry in their one-particle blocks. The recovered occupations have distinct limits and $(\phi_2-\phi_1)/h\to B_2-B_1>0$. For each of the four uncut symbols, the site hopping covariance tends to half its nonzero orbital gap in absolute value. The cut symbols have the same limiting gaps and vanishing orbital off-diagonals, so their site hopping covariances also persist. Each gauge-invariant one-site marginal has zero odd expectations, so nonzero site hopping covariance implies a nonproduct state on the two physical sites.

To compute (129), use the actual ordered Fock eigenvalue lists. The Umegaki entropy is their aligned classical entropy plus the actual null gap times the actual recovered log gap times $\sin^2(\theta_i-\phi_j)$. Pinching adds $(-1,+1)$ times the relevant gap times the squared sine of the corresponding angle to the high and low entries, with both scalar sectors preserved. Taylor expansion at the moving lists gives null derivatives $\log(p/q)+1$ and alternative derivatives $-p/q$ for a component pair $(p,q)$. The uniform density gap bounds the Taylor remainder by $O(h^4)$. Subtract the pinched entropy and use $nh^2=1$ and the angle limits to obtain (129). Exact calibration absorbs the larger $O(q_N)$ diagonal displacements. Data processing gives $L_{ij}\ge0$. In this tie both columns have $g_j\ne g$. Their limiting high and low likelihood ratios are separated, so Lemma 11.1 and the nonzero scaled coherences give $L_{ij}>0$ in all four pairs. [Theory #173, Lemma 11.1](https://github.com/the-omega-institute/trureturing-source-theories/blob/25077012c73fd2f353f7eaf15a52d81e35f84989/docs/develop/theory/JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md#L463)

## 40. The geometric-mean score for the two actual costs

Use the effects and $\pi_m$ from Theorem 36.1. Let $Z$ be centered Gaussian with covariance $\Sigma=V\Xi\Xi^T$, where $\Xi$ has rows $\xi_1^T,\xi_2^T$. Then $\det\Sigma=V^2a^2b(a)^2>0$. Put $W_{ij}=Z_j+D_{ij}$ and let $x_\epsilon(c)$ be the unique crossing $\Pr\{\min_j(Z_j+c_j)<x_\epsilon(c)\}=\epsilon$. With the frozen gap definitions of (124), put

$$
C_i=\Delta\big[4H(w-w_0)(A_i-B_1)(B_2-B_1)+J(a)(B_2-B_1)^2\big]>0. \tag{130}
$$

The sign follows from (126) and the common $\chi$ in (127).

**Proposition 40.1 (Joint geometric-mean converse for arbitrary common effects).** On the full even-cut sequence, for every real $x$,

$$
\liminf_m\pi_m(mI+nx)\ \ge\
\max_i\Pr\!\left\{\min\left(W_{i1},W_{i2},
     \tfrac{W_{i1}+W_{i2}}2-C_i\right)<x\right\}. \tag{131}
$$

Measure the vacuum, single and double particle pattern and the Schur–Weyl spin on the single slots, as in §§19 and 23. In a block with $l$ single slots let $d=l-2r$ be twice the spin. The spin part for one-particle matrix $M_o$ is $(\det M_o)^r\operatorname{Sym}^d M_o$, tensored with multiplicity identity. Each density includes its scalar factors from vacuum and double slots. These block projections commute with every tested power, so block compression of an arbitrary effect preserves all four costs. Let $R_i,S_j$ denote the null and alternative top eigenvalues in a block, including scalar and determinant factors. For the comparison excitation $K_j^{\rm spin}$ relative to the recovered high orbital and actual log gap $g_{j,m}$, the alternative block has spin part $S_j e^{-g_{j,m}K_j^{\rm spin}}$.

Conditionally under the null, its own excitation $k_i$ is truncated geometric with uniformly bounded first and second moments. With $t_{ij}=\sin^2(\theta_i-\phi_j)$ the comparison excitation has diagonal entries $dt_{ij}+(1-2t_{ij})k_i$ and adjacent off-diagonal squares $t_{ij}(1-t_{ij})(k_i+1)(d-k_i)$ and $t_{ij}(1-t_{ij})k_i(d-k_i+1)$. Thus

$$
\mathbb E_i[(K_j^{\rm spin}-dt_{ij})^2\mid\mathrm{block}]
\le C(1+dt_{ij}).
$$

Since $d\le m$ and $t_{ij}=O(1/n)$, the conditional spectral tail at distance $zn$ from the center is $O_z(1/n)$ for every $z>0$ uniformly in the block. The estimate also holds for any comparison of this form with high angle $O(h)$ and log gap in a compact subset of $(0,\infty)$.

The individual scores are $Y_{ij}=\log(R_i/S_j)+d g_{j,m} t_{ij}$. In the null eigenbasis, the high-minus-low count $d-2k_i$ is distributed as a sum of $m$ independent bounded variables with mean per copy the moving null gap $\Delta_{i,m}$. Hence $d=m\Delta_{i,m}+O_{\mathbb P}(n)$. The aligned eigenvalue-list classical score, evaluated on those same counts for each alternative, is $\log(R_i/S_j)+(g_{j,m}-g_{i,m})k_i$ where $g_{i,m}$ is the actual null log gap. By the exact angular entropy term in §39, the difference between $Y_{ij}-mU_{ij}$ and the centered aligned score is $(d-m\Delta_{i,m})g_{j,m}t_{ij}-(g_{j,m}-g_{i,m})k_i=O_{\mathbb P}(1)$. The two centered one-copy scores converge to $-\xi_j\cdot(X-p)$ on the same occupation word, with independent Bernoulli coordinates of means $p$. The bounded triangular-array central limit theorem and (129) give

$$
\left(\frac{Y_{i1}-mI}{n},\frac{Y_{i2}-mI}{n}\right)
\Longrightarrow (W_{i1},W_{i2}).
$$

Use the positive operator $G_F=\sigma_1\#\sigma_2$ with its actual trace, where $X\#Y=X^{1/2}(X^{-1/2}YX^{-1/2})^{1/2}X^{1/2}$. Tensor multiplicativity and the operator arithmetic-mean inequality give $G_F^{\otimes m}\le(\sigma_1^{\otimes m}+\sigma_2^{\otimes m})/2$. The same accepting effect therefore has cost at most $e^{-L}$ against $G_F^{\otimes m}$. Let $M_1,M_2$ be the actual one-particle blocks, $G_o=M_1\#M_2$, and $e_i$ the actual null high vector. With

$$
\ell_i=\langle e_i,(\log G_o-\tfrac12(\log M_1+\log M_2))e_i\rangle,
$$

the geometric-mean block score is exactly $Y_{i\ast}=(Y_{i1}+Y_{i2})/2-d\ell_i$. The scalar-sector logs and log determinants average, and the remaining score term is the negative of $d$ times the log expectation in $e_i$.

For the expansion normalize each $M_j$ by $\sqrt{\det M_j}$. For determinant-one positive $2\times2$ matrices $X,Y$ the geometric mean is $(X+Y)/\sqrt{\det(X+Y)}$ by applying Cayley–Hamilton to $X^{-1/2}YX^{-1/2}$ and taking its positive square root. The normalized blocks have scalar parts $\cosh u_{j,m}$ and traceless parts of length $\sinh u_{j,m}$ at doubled orbital angle, with $u_{j,m}=g_{j,m}/2$. Let $H_m^{\rm gap},w_m,w_{0,m},J_m$ denote the values from (124) at these moving half-gaps, so $J_m\to J(a)$. Rotate the first recovered angle to zero and write $\delta=\phi_2-\phi_1$ and $s_i=\theta_i-\phi_1$. The sum direction has angle $w_m\delta+O(\delta^3)$. The ratio of its traceless length to its scalar part is $\tanh H_m^{\rm gap}[1-2w_m(1-w_m)\sin^2\delta+O(\delta^4)]$. Applying $\operatorname{artanh}$ gives the positive normalized log eigenvalue $H_m^{\rm gap}-2w_m(1-w_m)\sinh H_m^{\rm gap}\cosh H_m^{\rm gap}\,\delta^2+O(\delta^4)$. Multiply by the cosine of twice the angle from that eigenvector to the null high vector, and subtract the mean of $u_{1,m}\cos(2s_i)$ and $u_{2,m}\cos(2s_i-2\delta)$. The pure $s_i^2$ coefficient cancels and the remaining expansion is

$$
\ell_i=4H_m^{\rm gap}(w_m-w_{0,m})s_i\delta+J_m\delta^2
          +O((|s_i|+|\delta|)^4).
$$

The remainder is uniform for the moving positive gaps. Thus $n\ell_i\to C_i/\Delta$ and $d\ell_i/n\to C_i$ in null probability. The three scores after centering at $mI$ and scaling by $n$ converge jointly to the three scores in (131). The geometric-mean angle is $O(h)$ and its log gap tends to $2H>0$.

Fix a null $i$ and $z>0$. For each block with a score at most $L-zn$, choose a witnessing comparison. Write $E_B$ for the central projection of such a block and $\rho_{i,B}=E_B\rho_i^{\otimes m}E_B$ for the unnormalized null block. Let $P_B$ be the spectral projection onto $K_{\rm cmp}-dt\le zn/(2g_{\rm cmp})$ on spin, tensored with the multiplicity identity. Here $dt$ is the comparison excitation center and the conditional null mean is $dt+(1-2t)\mathbb E_i[k_i\mid B]$. The conditional moment bound gives $\sum_B\operatorname{Tr}[(E_B-P_B)\rho_{i,B}]=O_z(1/n)$ on the bad blocks. On $P_B$ the witnessing comparison dominates $R_i e^{-L+zn/2}P_B$, while $P_B\rho_{i,B}P_B\le R_i P_B$. For a feasible block-compressed effect the sum of accepted compressed null weights on the bad blocks is bounded by $3e^{-zn/2}$ by the three costs. On their direct sum split the Hilbert–Schmidt norm of $\sqrt{T_{\rm acc}}\sqrt{\rho_i^{\otimes m}}$ using $\bigoplus_B P_B$ and its complement in that direct sum. The accepted null mass on bad blocks is bounded by

$$
\left(\sqrt{3e^{-zn/2}}+\sqrt{O_z(1/n)}\right)^2.
$$

This bound is uniform in the common effect. At $L=mI+nx$ take the largest null bad-block probability, apply the joint score limit, and then send $z$ down to zero. The limiting affine score boundaries have probability zero, which gives (131).

## 41. Testing coefficients, strict deletion gains and the simultaneous subsequence

The choice of $M$ in §39 makes row 1 control both the two- and three-score laws. Indeed $D_{2j}-D_{1j}>|C_2-C_1|$ in both columns by $L_{2j}\ge0$. Coupling the rows by the same $Z$ gives the order for each individual score and for their averages minus $C_i$. Write $x_\epsilon^{(2)}=x_\epsilon(D_1)$ and define $x_\epsilon^{(3)}$ from the minimum of the three row 1 scores in (131). The minimum laws have continuous CDFs because their affine boundaries have zero Gaussian probability. The CDFs are strictly increasing because the joint density is positive and translating both coordinates by the same amount translates each minimum by that amount. At every real $x$ the open rectangle defined by $x<W_{11}<x+C_1$ and $x<W_{12}<x+C_1$ contributes to three-score rejection but lies outside two-score rejection. Thus $x_\epsilon^{(3)}<x_\epsilon^{(2)}$. For every $x>x_\epsilon^{(3)}$, (131) makes threshold $mI+nx$ infeasible for all sufficiently large even cuts. This proves the limsup in (114).

**Corollary 41.1 (Exact individual-alternative and orbital coefficients).** Along the full even-cut sequence the limiting exponent coefficients after deleting either recovered alternative and after restricting to the fixed orbital occupation experiment are, respectively,

$$
x_\epsilon^{(j,\mathrm{bin})}=D_{1j}+\sqrt{\Sigma_{jj}}\,\Phi^{-1}(\epsilon)
\quad(j=1,2),\qquad
x_\epsilon((0,0)), \tag{132}
$$

where $\Phi$ is the standard normal CDF. Each single-alternative coefficient exceeds $x_\epsilon^{(2)}$, and the fixed-orbital coefficient is strictly below the compound liminf in (114).

For a single retained alternative $j$, the one-score version of the block converse in §40 and row dominance give the upper bound in (132). For achievability, in each block and for each null project onto the retained alternative's eigenvalues at most $R_i e^{-L}/[2(m+1)]$. The spin rank is at most $m+1$, and the sum over blocks of multiplicity times $R_i$ is at most one. Thus each null branch costs at most $e^{-L}/2$. Their blockwise union is a spectral projection of the same alternative and costs at most $e^{-L}$. On blocks with $Y_{ij}\ge L+zn$ its conditional null rejection vanishes uniformly by the excitation estimate and $\log(2(m+1))=o(n)$. The one-score limit and $z\downarrow0$ give achievability. At $x=x_\epsilon^{(j,\mathrm{bin})}$ the omitted score rejects on an open set where the retained score accepts. The joint Gaussian gives that set positive probability, so $x_\epsilon^{(2)}<x_\epsilon^{(j,\mathrm{bin})}$ for each $j$.

For the fixed orbital PVM, the likelihood sums use the actual pinched densities and the same occupation words. The centers are (128), and the joint limiting covariance is $\Sigma$ by the same bounded triangular-array argument. For the direct test accept the union over null labels of the two likelihood inequalities at $L+\log 2$. Each branch costs at most $e^{-L}/2$ under each alternative by change of measure. For any feasible effect in this measurement algebra, accepted null mass where either score is at most $L-zn$ is at most $2e^{-zn}$. The two measured rows centered at $(0,0)$ and $(M,M)$ therefore give $H_m^{\rm orb}(\epsilon)=mI+n x_\epsilon((0,0))+o(n)$ with row 1 binding.

For the strict collective lower bound use the fixed-orbital-count refinement of the spin PVM from §18. With $c_1=\sqrt{\alpha\beta/(\alpha_1\beta_1)}$ one has $c_1\Delta_1/\Delta=\sinh(u_1)/\sinh u\to1$ as $a\downarrow0$. The limits of $(\Delta A_1^0)^2/a^2$ and $(c_1\Delta_1B_1^0)^2/a^2$ are $\Delta^2K_G^2$ and $\Delta^2K_R^2$. These differ by (118). For the chosen small fixed $a$, $G_R=(\Delta A_1)^2$ and $G_S=(c_1\Delta_1B_1)^2$ differ by the same strict comparison after the common scaling by $\chi^2$.

Refine the spin block by fixed-orbital excitation $K^{\rm orb}$. The total low singles count is $r+K^{\rm orb}$. The pairwise diagonal tilt multiplies the actual alternative on both sides by the diagonal square root of the ratio of the two pinched four-outcome laws. The tilted density has exactly the pinched null diagonals and trace one. Its coherence for column $j$ is multiplied by a factor tending to $c_j=\sqrt{\alpha\beta/(\alpha_j\beta_j)}$. The tilt tensor is scalar on each refined outcome, so the original alternative probability on that outcome is its tilted probability times $e^{-S_{ij}^{\rm orb}}$, where $S_{ij}^{\rm orb}$ is the exact pinched log likelihood.

For pair $(1,1)$, under either the null or its tilted alternative, the conditional normalized log moment at a small fixed tilt $v$ is, uniformly in the blocks,

$$
\begin{aligned}
\frac1n\log\mathbb E[e^{vK^{\rm orb}}\mid\mathrm{pattern},\mathrm{spin}]
 &=\frac dm G_\ast\psi_\ast(v)+o(1),\\
\psi_\ast(v)&=\frac{e^v}{\alpha(\alpha-e^v\beta)}-\frac1{\alpha\Delta},
&\psi_\ast'(0)&=\frac1{\Delta^2}.
\end{aligned} \tag{133}
$$

Here $G_\ast$ is $G_R$ or $G_S$ for the respective law. In (53)–(54), congruence of the one-particle block by $\operatorname{diag}(1,e^{v/2})$ gives (133) by expanding its top log eigenvalue to second order in the coherence. The conditional trace is the top eigenvalue to power $d$ times a uniformly bounded geometric factor, with the scalar and determinant factors accounted for by the spin projection.

Take the joint restriction

$$
\mathcal E_m=\left\{\left|\frac dm-\Delta\right|\le\delta_d,\quad
               \left|\frac{K^{\rm orb}}n-\frac{G_R}{\Delta}\right|
                       \le\delta_K\right\}
$$

for fixed sufficiently small positive $\delta_d,\delta_K$. By (133) and opposite small tilts, the null conditional probability of violating the excitation restriction tends to zero uniformly on the allowed $d/m$. Under null 1, $d/m\to\Delta$, so the joint restriction has null probability tending to one. For the tilted alternative choose small nonzero $v$ of the sign of $G_R-G_S$ and take the two tolerances sufficiently small to retain a strict exponent in the Markov bound from (133). The conditional probability of the excitation restriction on the allowed $d/m$ is at most $e^{-2\eta_\ast n}$ for some fixed $\eta_\ast>0$ and all large $m$. Averaging gives the same bound for the joint restriction under the tilted alternative. The margins and $\eta_\ast$ are obtained from the frozen data. The uniform error in (133) tends to zero after calibration for every fixed $M$.

For the null-1 branch impose $\mathcal E_m$ and lower the first likelihood threshold to $L+\log 2-\eta_\ast n$. Keep its second likelihood threshold, and both thresholds for null 2, at $L+\log 2$. If $\mathcal B_1$ is the first branch's accepting event, the exact tilt identity gives the first cost bound

$$
\Pr_{\sigma_1^{\otimes m}}(\mathcal B_1)
\le e^{-L-\log 2+\eta_\astn}
       \Pr_{\widetilde\sigma_{11}^{\otimes m}}(\mathcal E_m)
\le e^{-L-\log 2+\eta_\ast n}e^{-2\eta_\ast n}
\le e^{-L}/2 ,
$$

where $\widetilde\sigma_{11}$ is the tilted one-copy alternative for pair $(1,1)$. All other branch costs are at most $e^{-L}/2$ by the exact likelihood identities. The union of the branches is a common accepting projection of the refined PVM. At $L=mI+nx$ the limiting rejection of null 1 is bounded above by the CDF of $\min(Z_1+\eta_\ast,Z_2)$ at $x$. The corresponding bound for null 2 is the CDF of $\min(Z_1+M,Z_2+M)$, which is no larger since $M>\eta_\ast+1$. The first shifted crossing is strictly above $x_\epsilon((0,0))$ by positive Gaussian mass on an open rectangle removed from the rejection event by the shift. Any threshold strictly below the shifted crossing is eventually feasible at level $\epsilon$. This gives the strict liminf of (114). Together with (132) and the limsup of (114), each deletion gain divided by $n$ has positive liminf and finite limsup.

For the subsequence, the normalized exponents are nondecreasing functions of $\epsilon$ and eventually bounded at each fixed level by (114). Diagonal selection gives convergence at every rational level to a finite monotone function on the rationals. At each irrational level the left and right rational envelopes bound the liminf and limsup on that subsequence and are finite by adjacent rational bounds. The nonempty open gaps between these envelopes are disjoint and each contains a rational, so there are at most countably many exceptional levels. Select a further diagonal subsequence with convergence at those levels. This one subsequence has finite limits at every $0<\epsilon<1$ and preserves (114), (128)–(129), and all the physical limits.

## 42. Sources and verification for the unbracketed sequence

The analytic inputs are Proposition 2.1, §13 and §§16–20 of Theory #173, including the fixed-count refinement (53)–(54), §§23 and 25 of Theory #190, including the geometric-mean correction (84), and §§30–32 of Theory #195 for the first-pole cutoff and the signed response using the actual cut reference. The new diagonal tie makes that geometric-mean converse strict using angles caused entirely by the common physical deletion. The bracketed binding-row law of Theory #195 applies to its own family in §§29–35. The exact optimum and full-even convergence for the present unbracketed family remain open. [Theory #173 source at 25077012c73fd2f353f7eaf15a52d81e35f84989](https://github.com/the-omega-institute/trureturing-source-theories/blob/25077012c73fd2f353f7eaf15a52d81e35f84989/docs/develop/theory/JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md) · [Theory #190 source at a8441a3b8ddb92ae30087b8a1a6a80208ae34725](https://github.com/the-omega-institute/trureturing-source-theories/blob/a8441a3b8ddb92ae30087b8a1a6a80208ae34725/docs/develop/theory/JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md) · [Theory #195 source at 473c682e8071988bfb49223a382351d38ff19869](https://github.com/the-omega-institute/trureturing-source-theories/blob/473c682e8071988bfb49223a382351d38ff19869/docs/develop/theory/JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md)

The source proof, *A strict geometric-mean converse from physical Jacobi bond deletion*, has SHA-256 `e0e0d60c90613914bb3dc1b3c44bc38fe3e0f4806863d1b6885c66e309e9a2b2`. The separate *Independent audit of the deletion-only unbracketed Jacobi construction* has SHA-256 `522cd6a7561aa2f05aff8594f19a6eebe1d318a61394cf17ae6cd3e95f1037ae`. The audit checked the pinned source bytes, reconstructed the four-site transfer and rescaled inverse coefficients, and reviewed the uniform analytic expansion, moving calibration, four offsets, common-effect inequalities and every-error-level subsequence. The algebra replay uses Python 3 and SymPy 1.14.0. It checks the small-hopping expansion from the transfer and inverse coefficients, the cubic tie, mean weights and tuned quartic sign, covariance determinant and Umegaki correction in exact arithmetic. The physical inverse, cutoff and testing claims follow from the analytic proof. [Exact algebra replay](../jacobi-deletion-only-unbracketed-20261202/replay.py)

## 追加锚（本行以下为增补区）

## 43. Repeated one-copy POVMs and a common collective projection

Use the unbracketed experiment of Theorem 36.1 and §§37–39 at inverse temperature $1$. At each prescribed rounded copy count $m=m_N$, both Gibbs inputs and their reference lose the same bond $(N,N+1)$, and the ordinary Petz map uses the cut reference in (115). The frozen diagonal tie (121), the positive hoppings, and the moving diagonal calibration of Proposition 39.1 are as in #227. All uncut targets stay diagonal in the original orbitals. Choose $a>0$ sufficiently small at the original tie prescription to meet the strict inequalities of §45 as well. The experiment includes every sufficiently large even cut at this fixed choice. Write $n=\sqrt m$, $h=m^{-1/4}$, and retain the fixed $M$ of Theorem 36.1. The calibrated physical angles, $n\kappa_m^2\to\gamma$ for the original orbital pinching, and the four Umegaki offsets $D_{ij}$ are those of (127)–(129). The eventual null noncommutation and the nonzero hopping covariances before and after the cut follow from §39.

Let $H_m(\epsilon)$ be the common-effect exponent of §36 and $H_m^{\rm rep}(\epsilon)$ its restriction to one arbitrary one-copy POVM, measured separately and identically on the $m$ copies, with arbitrary classical processing of the full word. The POVM can depend on $m$ and $\epsilon$, may have a general outcome space, and serves all four labels.

In high, low order, the limiting null one-particle masses are $\alpha=p_-^2$ and $\beta=p_+^2$, with $\Delta=\alpha-\beta>0$. Here $\beta$ is a probability. The recovered one-particle masses are $\alpha_j,\beta_j$ with $\Delta_j=\alpha_j-\beta_j>0$. Write $g=2u$ and $g_j=2u_j$ for the log gaps, with $g_1=g-a$ and $g_2=g+b(a)-ka^2$. The high angles divided by $h$ tend to $A_i$ and $B_j$ as in (127). Thus the off-diagonals divided by $h$ tend to $\Delta A_i$ and $\Delta_j B_j$. Put $d_1=0$ and $d_2=M$. The original orbital PVM has exact measured entropies $\mu_{ij}=I+d_i/n$. All four Fock densities have a uniform faithful gap.

On the limiting orbital outcomes the centered log likelihood for column $j$ is $-\xi_j\cdot(X-p)$, where $X$ has independent Bernoulli coordinates of means $p$. The joint centered score limit under either null is $Z\sim N(0,\Sigma)$, with $\Sigma=V\Xi\Xi^T$, $V=p_+(1-p_+)$, and rows $(a,0),(ka^2,b(a))$ for $\Xi$ in $(+,-)$ order. In particular $\det\Sigma=V^2a^2b(a)^2>0$.

For $\lambda\in\mathbb R$, rotate the one-particle orbital PVM by $h\lambda$ from the original basis, keeping the vacuum and double sectors. Define the limiting corrections

$$
\begin{aligned}
f_{ij}(\lambda)
={}&(g-g_j)\Delta(2A_i\lambda-\lambda^2)\\
&+\left(\frac{\beta}{\beta_j}-\frac{\alpha}{\alpha_j}\right)
        \Delta_j(2B_j\lambda-\lambda^2).
\end{aligned} \tag{134}
$$

For a real one-particle matrix with actual diagonal gap $\Delta_m$ and off-diagonal $w$, the high diagonal changes by $2w\sin(h\lambda)\cos(h\lambda)-\Delta_m\sin^2(h\lambda)$, and the low diagonal changes by its negative. Taylor expansion of scalar relative entropy at the actual moving diagonals shows that the limits of the actual normalized offsets are $d_i+f_{ij}(\lambda)$.

For $c=(c_1,c_2)$ let $x_\epsilon(c)$ be the unique $\epsilon$ crossing of $\Pr\{\min_j(Z_j+c_j)<x\}$. Positive Gaussian density gives strict coordinate monotonicity, continuity and translation equivariance of this crossing. Set

$$
X(\lambda)=\min_i x_\epsilon\big((d_i+f_{ij}(\lambda))_{j=1}^2\big),
\qquad X_{\rm rep}(\epsilon)=\max_{\lambda\in\mathbb R}X(\lambda). \tag{135}
$$

For each pair put $F(x,y)=x\log(x/y)$, $P=(\alpha,\alpha_j)$ and $Q=(\beta,\beta_j)$. Define the endpoint slopes

$$
D_H=F(Q)-F(P)-\nabla F(P)\cdot(Q-P),\qquad
D_L=F(P)-F(Q)-\nabla F(Q)\cdot(P-Q).
$$

Both are positive by the strict convexity of $s\log s$ in the perspective formula for $F$, since $\alpha/\alpha_j\ne\beta/\beta_j$. Direct differentiation gives

$$
D_H+D_L=\Delta(g-g_j)+\Delta_j\left(\frac{\beta}{\beta_j}-\frac{\alpha}{\alpha_j}\right). \tag{136}
$$

This is the negative of the quadratic coefficient in (134). Consequently $X$ is continuous and tends to minus infinity at both ends, and its maximum is attained.

**Theorem 43.1 (Exact repeated-POVM coefficient and strict collective advantage).** In the above physical deletion experiment, for every fixed $0<\epsilon<1$, along the full even-cut sequence,

$$
\begin{aligned}
H_m^{\rm rep}(\epsilon)&=mI+nX_{\rm rep}(\epsilon)+o(n),\\
X_{\rm rep}(\epsilon)&<
\liminf_m\frac{H_m(\epsilon)-mI}{n}
\le \limsup_m\frac{H_m(\epsilon)-mI}{n}\le x_\epsilon^{(3)} .
\end{aligned} \tag{137}
$$

The orbital PVM rotated through $h\lambda_*$ attains the repeated coefficient for any maximizer $\lambda_*$ in (135). For each fixed $\epsilon$, the strict lower separation is witnessed by one common accepting projection on the actual Fock tensor power, at a threshold feasible under both actual costs for all sufficiently large cuts. The parameters and cut sequence are fixed independently of $\epsilon$.

The repeated equality is proved in §44. Sections 45–46 give the common projection and its strict advantage. The unrestricted upper bound is from Proposition 40.1 and §41. Both alternatives remain operationally active by (132) and $x_\epsilon^{(3)}<x_\epsilon^{(2)}<\min_j x_\epsilon^{(j,\mathrm{bin})}$. Dropping either actual cost strictly improves the exponent at order $n$.

## 44. A uniform reduction of arbitrary repeated measurements

**Proposition 44.1 (One rotation parameter bounds all four measured offsets).** Refine repeated one-copy POVMs by particle sector and then by one-particle rank. Let $w$ be the rank-one effect weight measure in the one-particle sector, let $r,s$ be the high and low squared coordinates with $r+s=1$, and put $E_m=\int rs\,dw$. Along any subsequence with $E_m/h^2\to\infty$, all four normalized entropy offsets tend to minus infinity. Along any subsequence with $E_m=O(h^2)$, a further subsequence and a real $\lambda$ give, simultaneously for every pair,

$$
\limsup_m n(\mu_{ij}^{\rm POVM}-\mu_{ij})\le f_{ij}(\lambda). \tag{138}
$$

On that further subsequence the centered normalized score pair converges under either null to $Z$.

**Proof.** The tested densities are block diagonal in particle sector. Forgetting the sector and the rank index in each slot recovers the original outcome law and preserves any original randomized decision. For a general outcome space, the sector trace measure dominates the one-particle effect measure. Its entrywise Radon–Nikodym derivative is a positive trace-one matrix almost everywhere. A measurable spectral decomposition in dimension two (with a fixed basis on a scalar eigenspace) gives the rank-one refinement. Within either scalar sector the conditional outcome randomization is label independent, so those sectors may be retained directly. The one-particle measure has mass $2$. For a vector $v$ defining a normalized rank-one effect, let $r=|v_H|^2$, $s=|v_L|^2$, and $z=\operatorname{Re}(\overline{v_H}v_L)$. The POVM identity gives $\int r\,dw=\int s,dw=1$ and $\int z\,dw=0$, with $|z|^2\le rs$.

For a pair $(i,j)$ let $P_m=(x_i,c_j)$ and $Q_m=(y_i,e_j)$ collect the actual high and low null and alternative diagonals, respectively. Use $w_i,w'_j$ for the actual real off-diagonals. The two probabilities per unit weight are the coordinates of $rP_m+sQ_m+2z(w_i,w'_j)$. They lie in a fixed compact positive rectangle by the faithful gap, which also uniformly bounds every one-copy log likelihood ratio. Put $J_m(r)=rF(P_m)+(1-r)F(Q_m)-F(rP_m+(1-r)Q_m)$. The change in measured entropy from the original pinching is

$$
-\int J_m(r)\,dw+
2\int z\nabla F(rP_m+sQ_m)\cdot(w_i,w'_j)\,dw+O(h^2E_m). \tag{139}
$$

The Hessian is bounded on the relevant rectangle and the off-diagonals are $O(h)$, which gives the uniform remainder. Along the segment $P_mQ_m$ the second derivative of $F$ is $(x'y-xy')^2/(xy^2)$. The numerator is constant there and is bounded away from zero by the limiting ratio separation. Comparison with a quadratic of the same endpoints gives $J_m(r)\ge C r(1-r)$ for a pairwise $C>0$. The linear term in (139) has magnitude at most $C'h\sqrt{E_m}$. On an unbounded-loss subsequence, division by $h^2$ proves the first assertion.

Now partition the outcomes into $H=\{r\ge1/2\}$ and $L=\{r<1/2\}$. Their opposite-coordinate masses satisfy $\int_H s\,dw+\int_L r\,dw\le2E_m$ and their weight masses are $1+O(E_m)$. By Cauchy–Schwarz, $\lambda_m=h^{-1}\int_H z\,dw$ is bounded, and $\int_L z\,dw=-h\lambda_m$. Pass to a subsequence with $\lambda_m\to\lambda$. Replacing the gradients by $\nabla F(P_m)$ on $H$ and $\nabla F(Q_m)$ on $L$ costs $O(hE_m)$. The normalized linear term tends to $2\lambda(\nabla F(P)-\nabla F(Q))\cdot(\Delta A_i,\Delta_j B_j)$. The gradient difference is $(g-g_j,\beta/\beta_j-\alpha/\alpha_j)$.

For fixed $0<\delta<1/2$, restrict to $H_\delta=\{s\le\delta\}$ and $L_\delta=\{r\le\delta\}$. Taylor expansion at the respective endpoints gives lower bounds $(D_H-o_m(1)-C\delta)s$ and $(D_L-o_m(1)-C\delta)r$ for $J_m$. The omitted parts of $H,L$ have $w$-mass $O(E_m/\delta)$, so omitting them changes each coherence integral by $o(h)$ at fixed $\delta$. On $H_\delta$ Cauchy–Schwarz gives

$$
\int_{H_\delta}s\,dw\ge
   \frac{\left|\int_{H_\delta}z\,dw\right|^2}{w(H_\delta)}
$$

when the denominator is positive, and zero mass gives the required bound for $\lambda=0$. Since $w(H_\delta)\le1+O(E_m)$, the liminf of $h^{-2}\int_{H_\delta}s\,dw$ is at least $\lambda^2$. The same estimate holds for $r$ on $L_\delta$. Jensen's gap is nonnegative elsewhere. Take the subsequential liminf for fixed sufficiently small $\delta$, then let $\delta\downarrow0$. This bounds the normalized integrated loss below by $(D_H+D_L)\lambda^2$. Equations (136) and (139) now give (138).

The coarse outcomes $H,L$ and the two scalar sectors converge in law to the original orbital outcomes. On $H$ the two log ratios differ from their high endpoint values by $O(s+h|z|)$, and on $L$ they differ from their low endpoint values by $O(r+h|z|)$. The squared differences integrate to $o(1)$ using the opposite-coordinate masses and the uniform gap. The joint covariance under either null therefore tends to $\Sigma$. For a fixed Fourier variable $t$, a centered bounded score pair divided by $\sqrt m$ has characteristic function $1-t^T\Sigma_m t/(2m)+O_t(m^{-3/2})$. Raising it to the $m$th power proves the claimed triangular-array CLT even when the outcome spaces vary.

For the converse to the repeated equality, any feasible rule at threshold $L$ accepts null mass at most $e^{-zn}$ on words where a specified log likelihood $S_{ij}\le L-zn$, by its actual cost under alternative $j$. The union over the two scores costs accepted null mass at most $2e^{-zn}$. On an unbounded-loss subsequence the centered normalized scores are tight by the uniform variance bound, so no finite normalized threshold is feasible for fixed $\epsilon<1$. In the bounded case, take $x>X_{\rm rep}(\epsilon)$ and choose a row with $x>x_\epsilon((d_i+f_{ij}(\lambda))_j)$. For sufficiently small fixed $z>0$ the low-score union at $mI+n(x-z)$ forces limiting rejection strictly above $\epsilon$. Apply the joint CLT with the coordinatewise upper bounds (138), allowing an arbitrarily small positive margin. If some POVMs attained the threshold on infinitely many cuts, the two subsequence cases would each contradict feasibility. This argument also bounds the supremum over POVMs.

For achievability use the rotated PVM at $\lambda_*$, whose actual normalized offsets have the limits $d_i+f_{ij}(\lambda_*)$ of (134). The same joint covariance applies. Accept the union of the two null branches, each requiring both likelihoods to be at least $L+\log 2$. Each branch costs at most $e^{-L}/2$ under either actual alternative. For every $x<X(\lambda_*)$ at $L=mI+nx$, the limiting rejection is strictly below $\epsilon$ under both nulls. This proves the repeated equality in (137).

## 45. A squared-coherence mismatch in each null row

For a rotation through $h\lambda$, define the limits of the squared one-particle coherences divided by $h^2$ for the null and its diagonally tilted alternative, respectively, by

$$
\begin{aligned}
c_j&=\sqrt{\frac{\alpha\beta}{\alpha_j\beta_j}},&
r_j&=\frac{c_j\Delta_j}{\Delta}=\frac{\sinh u_j}{\sinh u},\\
G_{R i}(\lambda)&=\Delta^2(A_i-\lambda)^2,&
G_{S j}(\lambda)&=\Delta^2r_j^2(B_j-\lambda)^2 .
\end{aligned} \tag{140}
$$

The rotation changes the signed coherence limits to $\Delta(A_i-\lambda)$ and $\Delta_j(B_j-\lambda)$. Congruence matching the actual rotated diagonals multiplies the latter limit by $c_j$. The formula for $r_j$ follows by expressing each gap as twice the geometric mean of its two masses times the hyperbolic sine of its half-log gap.

**Proposition 45.1 (Simultaneous obstruction to coherence matching).** At every real $\lambda$, each null row has at least one $j$ with $G_{R i}(\lambda)\ne G_{S j}(\lambda)$.

**Proof.** Use the common scale $\chi$ of (127), and put $\lambda^0=\lambda/\chi$ so that $A_i^0=A_i/\chi$ and $B_j^0=B_j/\chi$. The roots of coherence matching in column $j$ are

$$
\lambda_j^+=\frac{A_i^0-r_j B_j^0}{1-r_j},\qquad
\lambda_j^-=\frac{A_i^0+r_j B_j^0}{1+r_j}.
$$

The exact gaps of §38 and (122)–(123) give

$$
\begin{aligned}
r_1&=1-\tfrac a2\coth u+O(a^2),&
r_2&=1+\tfrac a2\coth u+O(a^2),\\
A_i^0-B_1^0&=(K_G-K_R)a+O(a^2),&
B_2^0-B_1^0&=\tau a^2+O(a^3).
\end{aligned}
$$

The plus roots tend to $2(K_G-K_R)/\coth u$ and its negative. Both minus roots tend to zero. Write each minus root as $A_i^0+\frac{r_j}{1+r_j}(B_j^0-A_i^0)$. The difference between the two weights is $a\coth(u)/4+O(a^2)$, so

$$
\lambda_2^--\lambda_1^-=
\left(\frac{\tau}{2}-\frac{(K_G-K_R)\coth u}{4}\right)a^2+O(a^3). \tag{141}
$$

The two choices of $\tau$ in §38 satisfy

$$
\tau\le (K_G-K_R)\frac{u\coth u-1}{\sinh u\cosh u-u}
       < \frac{(K_G-K_R)\coth u}{2}.
$$

The strict inequality is equivalent to $\sinh u\cosh u+2\tanh u-3u>0$. Its left side vanishes at zero and has derivative $2(\cosh^2u+\operatorname{sech}^2u-2)>0$ for $u>0$. Thus the minus roots are distinct and the two sets of roots are disjoint for each $i$ at all sufficiently small fixed positive $a$.

## 46. A common projection that improves both Gaussian row crossings

**Proposition 46.1 (Strict gain from the rotated spin refinement).** Fix $0<\epsilon<1$ and an optimizer $\lambda_*$ in (135). There are positive constants $\eta_i$ and columns $j(i)$ such that at each fixed normalized threshold $x$ below the following crossing, the common projection (144) is eventually feasible

$$
X_{\rm coll}^{\rm test}=
\min_i x_\epsilon\big((d_i+f_{ij}(\lambda_*)+\eta_i\mathbf 1_{j=j(i)})_j\big)
> X_{\rm rep}(\epsilon). \tag{142}
$$

**Proof.** On the actual Fock tensor power, measure the vacuum, single and double pattern, the Schur–Weyl spin on the single slots, and the low-orbital excitation $K$ within each spin in the basis rotated through $h\lambda_*$. This is one label-independent PVM, extending (52)–(54) of §18. For $l$ single slots and twice-spin $d=l-2r$, the number of low singles is $r+K$. Thus the PVM determines the four occupation counts of the rotated orbital PVM. Under either null, the spin marginal is unchanged by a basis rotation. Its null-eigenbasis coupling gives high-minus-low count $d-2k_i$, with $k_i$ the uniformly tight geometric null excitation. The law of large numbers for the eigenbasis counts gives $d/m\to\Delta$.

Let $S_{ij}$ be the exact rotated orbital log likelihood sum on the four counts. Let $F_{ij}$ be the positive diagonal square root of the ratio of the actual rotated null and alternative diagonals. The tilted state $F_{ij}\sigma_jF_{ij}$ has trace one and the rotated null diagonal. Its squared coherence divided by $h^2$ tends to $G_{S j}(\lambda_*)$. Because the PVM determines the occupation counts, $F_{ij}^{\otimes m}$ is scalar on each outcome including its spin multiplicity space. The probability of that outcome under $\sigma_j^{\otimes m}$ is exactly its tilted probability times $e^{-S_{ij}}$.

For a one-particle block with diagonals $(a_m,b_m)\to(\alpha,\beta)$ and squared off-diagonal $|w_m|^2/h^2\to G$, twist by $\operatorname{diag}(1,e^{v/2})$ on both sides. For $v$ in a fixed small interval about zero, the larger eigenvalue is

$$
a_m+\frac{e^v|w_m|^2}{a_m-e^v b_m}+O(h^4).
$$

The smaller-to-larger eigenvalue ratio stays bounded away from one. The symmetric-power trace is the larger eigenvalue to power $d$ times a uniformly bounded geometric factor. Under the conditional excitation moment, the determinant and scalar factors of the original spin block cancel. Trace cyclicity and tensor multiplicativity then give

$$
\begin{aligned}
\frac1n\log\mathbb E[e^{vK}\mid\mathrm{pattern},\mathrm{spin}]
 &=\frac dm G\psi(v)+o(1),\\
\psi(v)&=\frac{e^v}{\alpha(\alpha-e^v\beta)}-\frac1{\alpha\Delta},&
\psi(0)&=0,& \psi'(0)&=\frac1{\Delta^2},
\end{aligned} \tag{143}
$$

uniformly for $d\le m$. This applies to the null with $G=G_{R i}(\lambda_*)$ and to the tilted alternative with $G=G_{S j}(\lambda_*)$.

For each $i$ choose a mismatching $j(i)$ by Proposition 45.1 and put $k_i^{\rm lim}=G_{R i}(\lambda_*)/\Delta$. A sufficiently small fixed $v_i$ of the sign of $G_{R i}(\lambda_*)-G_{S j(i)}(\lambda_*)$ gives $v_i k_i^{\rm lim}-\Delta G_{S j(i)}(\lambda_*)\psi(v_i)>0$. Choose sufficiently small fixed positive tolerances $\delta_d,\delta_K$ and define

$$
E_i=\{|d/m-\Delta|\le\delta_d,\ |K/n-k_i^{\rm lim}|\le\delta_K\}.
$$

For the null, (143) with two small opposite tilts bounds both conditional tails exponentially on the allowed $d/m$ range, and the complementary spin blocks have null mass $o(1)$. For the tilted alternative apply exponential Markov with $v_i$ on the same blocks, using $v_i K/n\ge v_i k_i^{\rm lim}-|v_i|\delta_K$. The tolerances preserve a positive exponent uniformly, and averaging gives $\Pr_{\rm tilt}(E_i)\le e^{-2\eta_i n}$ for some fixed $\eta_i>0$ and all sufficiently large cuts. This argument also covers a zero squared-coherence limit. Under null $i$, $\Pr_i(E_i)\to1$.

At threshold $L=mI+nx$, accept the union of the PVM outcomes in the two branches

$$
E_i\quad\text{and}\quad
S_{ij}\ge L+\log 2-n\eta_i\mathbf 1_{j=j(i)}
\quad\text{for both }j. \tag{144}
$$

By the exact tilt identity, the cost of branch $i$ under actual alternative $j$ is at most $e^{-L-\log 2+n\eta_i\mathbf 1_{j=j(i)}}$ times the probability of $E_i$ under that pair's tilted state. The estimate on $E_i$ following (143) bounds this product by $e^{-L}/2$ for the mismatching column, and the upper bound $1$ on the probability gives the same cost for the other column. The union is a common accepting projection with both actual costs at most $e^{-L}$.

Under null $i$ its own branch suffices. The coarse counts have exactly the rotated multinomial law. By the joint CLT and $\Pr_i(E_i)\to1$, the limiting rejection is bounded above by

$$
\Pr\{\min_j(Z_j+d_i+f_{ij}(\lambda_*)+\eta_i\mathbf 1_{j=j(i)})<x\}.
$$

At the unshifted crossing the positive shift in one coordinate removes an open rectangle of positive Gaussian probability from the rejection event. Both row crossings therefore increase strictly, and so does their finite minimum, including at a tied minimum. For every $x<X_{\rm coll}^{\rm test}$ the limiting rejection bound under either null is strictly below $\epsilon$. Equations (142)–(144) give the strict separation in Theorem 43.1.

## 47. The switch in single-alternative coefficients

**Corollary 47.1 (Binary ranking and activity of both costs).** For the same fixed parameters and all $0<\epsilon<1$, write $H_m^{(j)}$ for the exponent retaining alternative $j$ and both nulls. With $s_1=\sqrt V a$ and $s_2=\sqrt V\sqrt{b(a)^2+k^2a^4}$, the exact coefficients from (132) are

$$
H_m^{(j)}(\epsilon)=mI+n x_\epsilon^{(j,\mathrm{bin})}+o(n),
\qquad x_\epsilon^{(j,\mathrm{bin})}=L_{1j}+s_j\Phi^{-1}(\epsilon).
$$

They agree at exactly one level,

$$
\epsilon_c=\Phi\!\left(\frac{L_{11}-L_{12}}{s_2-s_1}\right)\in(0,1/2). \tag{145}
$$

Alternative 2 has the smaller binary coefficient below $\epsilon_c$ and alternative 1 has the smaller coefficient above it. For each fixed $\epsilon$ away from that crossing the same strict order holds for the finite-copy exponents eventually. At each fixed $\epsilon$, every optimal compound effect has both alternative costs equal to its optimal worst cost for all sufficiently large even cuts.

**Proof.** Equations (132) and (137) give
$\liminf_m (H_m^{(j)}-H_m)/n\ge x_\epsilon^{(j,\mathrm{bin})}-x_\epsilon^{(3)}>0$ for both $j$. If one cost of a compound optimum were strictly below the worst cost, mix that effect with an optimizer retaining just the other alternative. Convexity preserves both null constraints. The retained cost decreases and, at a sufficiently small positive mixing weight, the formerly slack cost stays below the old worst cost, contradicting optimality.

Equation (122) gives $s_2^2-s_1^2=(2/3)V\Delta a^3+O(a^4)>0$. Set $E_j=\Delta_j(\beta/\beta_j-\alpha/\alpha_j)$ in this section. The derivatives at zero of $(\alpha_j,\beta_j)$ are $(-p_-V,p_+V)$ for $j=1$ and $(p_-V,-p_+V)$ for $j=2$. Hence the derivatives of the ratio difference are $-1,+1$ and $E_1=-\Delta a+O(a^2)$, $E_2=\Delta a+O(a^2)$. With $A=A_1^0$, (129) becomes

$$
\frac{L_{1j}}{\chi^2}=\Delta g A^2-2\Delta g_j A B_j^0
                           +(\Delta g_j+E_j)(B_j^0)^2.
$$

Subtract using $g_2-g_1=2a+O(a^2)$, $B_2^0-B_1^0=\tau a^2+O(a^3)$, $A=K_G a+O(a^2)$ and $B_1^0=K_R a+O(a^2)$. The result is

$$
\frac{L_{12}-L_{11}}{\chi^2}
=\Delta(K_R-K_G)(4K_R+2g\tau)a^3+O(a^4)>0. \tag{146}
$$

Indeed $0<K_G-K_R<|K_R|$ and the larger allowed $\tau$ satisfies

$$
g\tau\le 2(K_G-K_R)\frac{u(u\coth u-1)}{\sinh u\cosh u-u}
    < 2(K_G-K_R).
$$

The last inequality reduces to $u^2<\sinh^2u$. Both factors $K_R-K_G$ and $4K_R+2g\tau$ are negative. The difference of the binary coefficients is therefore affine in $\Phi^{-1}(\epsilon)$ with positive slope and positive intercept, giving (145) and the asserted ordering.

For the Gaussian crossing with fixed drifts $c_j$ and fixed positive marginal variances, put $t_j(x)=(x-c_j)/\sqrt{\Sigma_{jj}}$. At correlation $\rho\in(-1,1)$ the rejection CDF is $\Phi(t_1(x))+\Phi(t_2(x))-\Phi_2(t_1(x),t_2(x);\rho)$. The $\rho$ derivative of the bivariate normal density equals its mixed derivative in the two coordinates. Gaussian tails justify differentiating under the integral locally in $\rho$. Integration over the lower rectangle gives $\partial_\rho\Phi_2(t_1,t_2;\rho)=\phi_2(t_1,t_2;\rho)>0$. Thus this Gaussian crossing increases strictly with correlation at fixed drifts and marginals.

## 48. A bounded exponent cost for imposing the second null

**Proposition 48.1 (Comparison with the first-null exponent).** Write $H_m^1$ for the unrestricted exponent with only null 1 and both alternatives. For each fixed $0<\epsilon<1$ there are $C_\epsilon<\infty$, a positive null-2 rejection margin and an eventual even-cut index such that

$$
0\le H_m^1(\epsilon)-H_m(\epsilon)\le C_\epsilon \tag{147}
$$

at every prescribed copy count beyond that index. Any null-1 optimizer can be enlarged in Loewner order to an effect that keeps null 1 feasible, has null-2 rejection at most $\epsilon$ minus the margin and has both actual costs at most $\exp(-H_m^1(\epsilon)+C_\epsilon)$. The normalized exponents have the same liminf, limsup and sets of subsequential limits.

**Proof.** The fixed-row block converse in (62)–(66) of §19, with the two current score limits of §40, uses only the cost bounds and gives $\limsup_m(H_m^1-mI)/n\le x_\epsilon(D_1)$ for $D_1=(L_{11},L_{12})$. Let $x_0=x_\epsilon((0,0))$. The fixed-orbital crossing for the second null is $x_0+M$ by (128) and §41, and the strict choice of $M$ gives

$$
x_\epsilon(D_1)\le x_0+\max_j L_{1j}<x_0+M.
$$

Choose $y\in(x_\epsilon(D_1),x_0+M)$ and put $L=H_m^1(\epsilon)$. Then $L\le mI+ny$ for all sufficiently large even cuts. Let $P_2$ project onto the fixed-orbital outcomes whose two null-2 score sums are at least $L$. Under either actual alternative its cost is at most $e^{-L}$ by change of measure. The null-2 Gaussian crossing gives $\operatorname{Tr}(\rho_2^{\otimes m}P_2)\ge1-\epsilon+\delta$ for some $\delta>0$ at all sufficiently large cuts.

The finite-dimensional feasible set of effects is compact. Choose any null-1 optimizer $T_1$, put $A=I-T_1$, and for a fixed $s>(1-\epsilon)/\delta$ define

$$
T=I-A^{1/2}(I+sA^{1/2}P_2A^{1/2})^{-1}A^{1/2}. \tag{148}
$$

Functional calculus gives $0\le T_1\le T\le I$ and $T-T_1\le sAP_2A$. When $A$ is invertible, $I-T=(A^{-1}+sP_2)^{-1}\le(I+sP_2)^{-1}$ by order reversal of inversion. For singular $A$ use $(1-r)A+r I$ and let $r\downarrow0$. Since $P_2$ is a projection, $T\ge sP_2/(1+s)$. Null 1 stays feasible and the acceptance under null 2 exceeds $1-\epsilon$ by at least $s(1-\epsilon+\delta)/(1+s)-(1-\epsilon)>0$.

For $Q=\sigma_j^{\otimes m}$, apply the Hilbert–Schmidt triangle inequality to $P_2 A Q^{1/2}=P_2 Q^{1/2}-P_2T_1Q^{1/2}$. Using $T_1P_2T_1\le T_1^2\le T_1$ gives

$$
\begin{aligned}
\operatorname{Tr}(Q(T-T_1))
&\le s\big(\sqrt{\operatorname{Tr}(QP_2)}+\sqrt{\operatorname{Tr}(QT_1)}\big)^2
\le 4s e^{-L}.
\end{aligned}
$$

Each actual cost of $T$ is at most $(1+4s)e^{-L}$. Thus $L-C_\epsilon$ is feasible for $C_\epsilon=\log(1+4s)$, giving the upper bound in (147). Dropping the null-2 constraint gives the lower bound. The exact two-null optimizer's null-2 slack and the full-sequence unrestricted coefficient remain open.

**Corollary 48.2 (First-null reduction of the repeated coefficient).** For sufficiently small fixed $a$ in the same prescription, the formula in (135) reduces for every $0<\epsilon<1$ to

$$
X_{\rm rep}(\epsilon)=\max_{\lambda\in\mathbb R}
        x_\epsilon((f_{11}(\lambda),f_{12}(\lambda))). \tag{149}
$$

In the Gaussian formula with drifts and positive marginals fixed, the optimized crossing increases strictly with correlation on $(-1,1)$.

**Proof.** By (136) the coefficient of $-\lambda^2$ equals the integral of the segment second derivative of $F$. The squared numerator $(x'y-xy')^2$ is of order $a^2$ with a positive leading coefficient since $g-g_j=\pm a+O(a^2)$, and the denominator stays uniformly positive and bounded. The linear coefficient in (134) is $O(\chi a^2)$ by (123) and $g-g_j,E_j=O(a)$. All four vertices belong to $[-C\chi,C\chi]$ for a constant independent of $a,\gamma$. Moving from outside the interval spanned by the four vertices to the nearest endpoint increases all four quadratics. Both maximizations in (135) and (149) can be restricted to this interval.

There $|f_{2j}-f_{1j}|=|2\Delta(g-g_j)(A_2-A_1)\lambda|=O(\chi^2 a^3)$. On the other hand, (129) gives $L_{1j}/\chi^2=\Delta g(K_G-K_R)^2a^2+O(a^3)$, with a positive leading coefficient. For all sufficiently small $a$ the difference of the $f_{ij}$ is therefore bounded by $\max_j L_{1j}<M$. The second row strictly dominates the first in both drifts on the interval, independently of $\epsilon$. This proves (149). For two different correlations, evaluate at a maximizing $\lambda$ for the smaller correlation and apply the strict Gaussian comparison of §47. That comparison varies only the correlation in the Gaussian formula.

## 49. Sources and verification for the repeated and collective tests

The physical sequence, ordinary Petz map and calibrated offsets are those of §§36–42. The spin formulation uses the fixed-count refinement of §§18–19. [Theory #227 at 5903f9abc8a2dbfd7da83819062a5d37a9595cc6](https://github.com/the-omega-institute/trureturing-source-theories/blob/5903f9abc8a2dbfd7da83819062a5d37a9595cc6/docs/develop/theory/JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md)

The core proof is §§1–4 of the independently reviewed source snapshot, SHA-256 `d51b9a97dacf94f61cb989af8231ef162fb079924e1cf76d8fbb333fc9ae3f46`. The independent core audit has SHA-256 `b04a7ac9d9c09bb3ca18093b11d0374026b7b6cc51c198c11a846fe1e5e38b2f`. The supplemental audit has SHA-256 `57ba5d6ba1200d22fca259fa248d4f5ec3ab0702542734b04fd5ad297bc21468`. It independently verified the corrected §§5–6 snapshot with SHA-256 `57f028d8dc8b2cbd34a220c178525e143409152f3335cf73cd3728a0d4a33ccb`, including the binary ordering and second-null comparison.

The Python 3 and SymPy 1.14.0 replay checks the entropy envelope and rotation algebra, the mismatch roots, the binary-switch coefficients, the excitation tilt and the common-effect identity on a rational matrix example. The physical calibration, asymptotic tests and operator inequality are established by the analytic arguments. [Exact algebra replay](../jacobi-deletion-collective-20261202/replay.py)

## 追加锚（本行以下为增补区）

## 50. A fixed-sector shared window for unequal actual budgets

This section is an analytic append to the Theory baseline `293504072d40a42309fd009c67714e3671e10fa2`. It uses the original deletion-only nonproduct family of §§36–39, with its frozen physical parameters, exact calibration, rounded copy counts $m=m_N$ along every sufficiently large even cut, and $n=\sqrt m$. The reference remains a connected positive-hopping Jacobi KMS state; the two inputs are the actual Gibbs states and the two alternatives their ordinary Petz returns using the same cut reference and the same deleted bond. The physical-site hopping covariance remains nonzero. No orbital rotation is chosen to replace this family.

The contribution is the unequal-budget window on one sector fixed before the thresholds are chosen, uniformly over all common offsets, and an explicit common reversible quantum reduction. The equal-budget sector law is prior work. Full-problem deletion gains and the binary ranking switch and eventual cost activity of §47 are also prior results; their sector counterparts below are not new full-problem conclusions. The reviewed shared-window derivation is [the source proof](../jacobi-shared-relative-budget-window-20261204/proof.txt). The present argument incorporates the audit's explicit definitions of $X_j$ and the sector exponent. It is an analytic proof, with no new Lean verification claimed.

**Theorem 50.1 (Actual unequal-budget shared window).** Use the common occupation-pattern/Schur decomposition of §§23 and 40. In its coordinates the four tensor powers have blocks

$$
\rho_{i,m}^{\otimes m}|_B=R_i(B)e^{-g_{i,m}K_i}\otimes I_{v_B},\qquad
\sigma_{j,m}^{\otimes m}|_B=X_j(B)\otimes I_{v_B},\qquad
X_j(B):=S_j(B)e^{-g_{j,m}K_j}.
$$

Here $d=d(B)$ is twice the spin, $K_i,K_j$ are the corresponding excitation operators, and $R_i,S_j$ contain all scalar occupation-sector and determinant factors. Define

$$
\begin{aligned}
t_{ij,m}&=\sin^2(\theta_{i,m}-\phi_{j,m}),&
H_{ij,m}(B)&=d g_{j,m}t_{ij,m}/n,\\
Q_{ij,m}(B)&=\frac{\log(R_i/S_j)+d g_{j,m}t_{ij,m}-mI}{n},&
J_m(B)&=\frac{\log(S_1/S_2)}n.
\end{aligned}
$$

The exact identity and the actual joint block CLT are

$$
Q_{i2,m}-Q_{i1,m}=J_m+H_{i2,m}-H_{i1,m},\qquad
(Q_{i1,m},Q_{i2,m})\Longrightarrow W_i=Z+D_i,
$$

$$
Z\sim N(0,\Sigma),\quad
\Sigma=V\Xi\Xi^T>0,\quad
\Xi=\begin{pmatrix}a&0\\ka^2&b(a)\end{pmatrix},\quad
D_{1j}=L_{1j},\quad D_{2j}=M+L_{2j},\quad
H_{ij,m}\longrightarrow h_{ij}:=\Delta g_j(A_i-B_j)^2>0.
$$

The $L_{ij}$ are the complete actual Umegaki corrections (129), including the angular terms; both score coordinates are evaluated on the same block counts under each actual null.

Fix $A\ge0$ finite and $\eta>0$. Choose the following central projection once, independently of all testing thresholds:

$$
\begin{aligned}
p_m(B)&=\max_i H_{i1,m}(B),&q_m(B)&=\max_i H_{i2,m}(B),\\
E_m^+&=\{J_m>p_m+A+\eta\},&
E_m^-&=\{J_m<-q_m-A-\eta\},\qquad E_m=E_m^+\cup E_m^-.
\end{aligned}
$$

An event of blocks here denotes the sum of its whole block projections. Set $p=\max_i h_{i1}$, $q=\max_i h_{i2}$ and

$$
J_i=W_{i2}-W_{i1}-h_{i2}+h_{i1},\qquad
E_i^+=\{J_i>p+A+\eta\},\quad E_i^-=\{J_i<-q-A-\eta\},\quad E_i=E_i^+\cup E_i^-.
$$

For arbitrary real thresholds $x_1,x_2$, retain both actual cost constraints and both actual null losses:

$$
\Pi_m^E(x_1,x_2)=
\inf_{\substack{0\le T\le I\\
\operatorname{Tr}(\sigma_{j,m}^{\otimes m}T)\le e^{-mI-nx_j},\ j=1,2}}
\max_{i=1,2}\operatorname{Tr}\bigl(\rho_{i,m}^{\otimes m}E_m(I-T)\bigr).
$$

These sector losses are unnormalized. Define

$$
\Gamma_i(x_1,x_2)=\Pr(E_i^+,W_{i1}\le x_1)+\Pr(E_i^-,W_{i2}\le x_2),\qquad
\Gamma(x_1,x_2)=\max_i\Gamma_i(x_1,x_2).
$$

Then

$$
\boxed{\lim_{m\to\infty}\ \sup_{|x_1-x_2|\le A}
\bigl|\Pi_m^E(x_1,x_2)-\Gamma(x_1,x_2)\bigr|=0.}
$$

In particular, writing $x_1=x+r/2$, $x_2=x-r/2$, the supremum includes every $x\in\mathbb R$ and every $|r|\le A$, including sequences with divergent common offset. The sector, $A$, $\eta$ and physical parameters stay fixed; no uniformity as $A$ grows or the physical family varies is asserted.

One label-independent and budget-independent CPTP channel suffices for all four states, with a common exact CPTP recovery. If $U_m$ implements the decomposition and $P_B$ are its block projections, take

$$
\Phi_m(X)=\bigoplus_B\operatorname{Tr}_{\mathbb C^{v_B}}
(P_BU_m XU_m^*P_B),\qquad
\Psi_m\!\left(\bigoplus_BY_B\right)=U_m^*\!\left[\bigoplus_B Y_B\otimes\frac{I_{v_B}}{v_B}\right]U_m.
$$

For every $\tau_m\in\{\rho_{1,m},\rho_{2,m},\sigma_{1,m},\sigma_{2,m}\}$,

$$
\Psi_m\Phi_m(\tau_m^{\otimes m})=\tau_m^{\otimes m}.
$$

This is exact reversal on the four-state experiment and its convex hull. It retains the noncommuting spin matrices and does not claim classical sufficiency or reversal on arbitrary inputs.

**Proof.** Partial trace sends $A_B\otimes I_{v_B}$ to $v_BA_B$, and the recovery tensors this with $I_{v_B}/v_B$. This proves the reversal identity. The adjoint maps transport effects both ways, preserving all four testing functionals and the central sector losses exactly.

Put $c_1=r/2$, $c_2=-r/2$, and use the unnormalized actual weighted mixture

$$
\Omega_{m,c}=\tfrac12\left(e^{nc_1}\sigma_{1,m}^{\otimes m}+e^{nc_2}\sigma_{2,m}^{\otimes m}\right).
$$

For $L=mI+nx$, feasibility gives $\operatorname{Tr}(\Omega_{m,c}T)\le e^{-L}$, whereas $e^{nc_j}\sigma_{j,m}^{\otimes m}\le2\Omega_{m,c}$. No state or sector is trace-normalized. Write $a_{ij}=S_j e^{-d g_{j,m}t_{ij,m}}$. Since $\|X_j\|=S_j$, on $E_m^+$ and $E_m^-$ respectively,

$$
\frac{\|e^{nc_2}X_2\|}{e^{nc_1}a_{i1}}
=e^{n(H_{i1,m}-J_m+c_2-c_1)}\le e^{-n\eta},\qquad
\frac{\|e^{nc_1}X_1\|}{e^{nc_2}a_{i2}}
=e^{n(H_{i2,m}+J_m+c_1-c_2)}\le e^{-n\eta}.
$$

The bounds hold simultaneously for both nulls and all $|r|\le A$.

For completeness, the needed noncommutative leakage estimate is the following finite-matrix statement. If $A_0=a e^{-U}$, $0\le B_0\le aI$, $\xi$ is a density matrix and $w>0$, then

$$
\operatorname{Tr}\xi\,1_{\{|\log a-\log((A_0+B_0)/2)|>w\}}
\le\frac{16\operatorname{Tr}(\xi U^2)}{w^2}+6e^{-w/2}.
$$

Indeed, for $Q=1_{\{|U|\le w/2\}}$, Chebyshev gives $\operatorname{Tr}\xi(I-Q)\le4\operatorname{Tr}(\xi U^2)/w^2$. The lower tail projection has squared overlap with $Q$ at most $2e^{-w/2}$, by $(A_0+B_0)/2\ge ae^{-w/2}Q/2$. Compression to $Q$ gives $Q(A_0+B_0)Q/2\le a(e^{w/2}+1)Q/2$, so the upper tail has squared overlap at most $e^{-w/2}$. Applying the Hilbert–Schmidt split to $P\sqrt\xi=PQ\sqrt\xi+P(I-Q)\sqrt\xi$ for each tail proves the displayed estimate. This uses operator compression and overlap bounds, not monotonicity of spectral projections.

In an actual null block let $\xi_{i,B}$ be the normalized spin density. The exact spin entries and truncated-geometric null excitation law of §40 give, uniformly over every block,

$$
U_{ij}=g_{j,m}(K_j-dt_{ij,m}),\qquad
\operatorname{Tr}(\xi_{i,B}U_{ij}^2)\le C(1+n).
$$

Apply the leakage estimate with the dominant weighted endpoint as $A_0$, the other weighted endpoint as $B_0$, and $w=zn$. The normalized spectral score

$$
\frac{\log R_i(B)-\log\Omega_{m,c,B}-mI}{n}
$$

is within $z$ of $Q_{i1,m}-c_1$ on $E_m^+$ and of $Q_{i2,m}-c_2$ on $E_m^-$, outside null mass at most

$$
r_n(z)=\frac{16C(1+n)}{z^2n^2}+6e^{-zn/2}.
$$

Averaging uses the true null block probabilities, whose sum is one; there is no block-count factor.

To justify the full claimed uniformity, define the endpoint sub-CDFs

$$
A_{ij,m}^{\pm}(t)=\Pr_i(E_m^\pm,Q_{ij,m}\le t).
$$

The joint block CLT, convergence of $H_{ij,m}$ and zero Gaussian boundary mass give pointwise convergence and convergence of their total sector masses. Each limit is continuous. A finite grid on a compact interval, monotonicity and the converging tail masses therefore give uniform convergence for all $t\in\mathbb R$. Substituting $t=x\pm r/2$ preserves the uniform error for every real $x$ and $|r|\le A$. Each threshold increment $z$ changes a limiting sub-CDF by at most $z/\sqrt{2\pi\Sigma_{jj}}$. Taking $z=n^{-1/3}$ in the leakage estimate consequently proves uniform convergence of the actual weighted-mixture spectral sub-CDFs $F_{i,m}^{c,E}(x)$ to $\Gamma_i(x+c_1,x+c_2)$.

The proof of Proposition 27.1 applies unchanged to this positive, possibly unnormalized mixture and the central sector. Explicitly,

$$
\begin{aligned}
\max_iF_{i,m}^{c,E}(x-u/n)-2e^{-u/2}-e^{-u}
&\le\Pi_m^E(x+c_1,x+c_2)\\
&\le\max_iF_{i,m}^{c,E}\left(x+\frac{\log(4(m+1))}{n}\right).
\end{aligned}
$$

For the converse, apply the low-score compression and Hilbert–Schmidt split separately under each null, using sector mass at most one. For achievability, in each retained block take the union of the two null branches in the same spectral resolution of $\Omega_{m,c,B}$. They commute because they are spectral projections of that same matrix with scalar thresholds. Each branch has mixture cost at most $e^{-L}/4$ by the spin rank bound from Proposition 27.1, and their union has cost at most $e^{-L}/2$. Thus the one common projection satisfies, separately for each real alternative,

$$
\operatorname{Tr}(\sigma_{j,m}^{\otimes m}T)
\le 2e^{-nc_j}\operatorname{Tr}(\Omega_{m,c}T)
\le e^{-L-nc_j}=e^{-mI-nx_j}.
$$

Its union contains each null's accepting branch. Taking $u\to\infty$ with $u/n\to0$ proves the theorem. $\square$

**Gaussian quadrant integrals.** These probabilities are genuine bivariate Gaussian half-plane intersections. To evaluate them, put

$$
\begin{aligned}
D&=W_{i2}-W_{i1},&\mu_i&=D_{i2}-D_{i1},\\
v_D&=\Sigma_{11}+\Sigma_{22}-2\Sigma_{12}>0,&
s_0^2&=\det\Sigma/v_D>0,\\
b_i(t)&=D_{i1}+\frac{\Sigma_{12}-\Sigma_{11}}{v_D}(t-\mu_i),&
f_i(t)&=\frac{e^{-(t-\mu_i)^2/(2v_D)}}{\sqrt{2\pi v_D}},\\
t_i^+&=p+A+\eta+h_{i2}-h_{i1},&
t_i^-&=-q-A-\eta+h_{i2}-h_{i1}.
\end{aligned}
$$

The conditional law of $W_{i1}$ given $D=t$ is $N(b_i(t),s_0^2)$, and $W_{i2}=W_{i1}+t$. Hence, with $\Phi$ the standard normal CDF,

$$
\boxed{\Gamma_i(x_1,x_2)=
\int_{t_i^+}^{\infty}\Phi\!\left(\frac{x_1-b_i(t)}{s_0}\right)f_i(t)\,dt
+\int_{-\infty}^{t_i^-}\Phi\!\left(\frac{x_2-t-b_i(t)}{s_0}\right)f_i(t)\,dt.}
$$

Conditioning proves the formula without independence assumptions. Tonelli applies to the nonnegative integrands. Differentiation in either threshold is justified by the bound $1/(s_0\sqrt{2\pi})$ times the integrable density $f_i$; both partial derivatives are strictly positive at every finite threshold pair. Each sector tail has positive probability.

**Strict deletion gaps and the sector exponent.** Retaining only actual alternative $j$ with threshold $t$ gives the exact sector risk limit

$$
B_j(t)=\max_i\Pr(E_i,W_{ij}\le t).
$$

This follows from the same single-endpoint moment bound and spectral sandwich. On $E_i^+$, $W_{i2}-W_{i1}>A+\eta$, and on $E_i^-$, $W_{i2}-W_{i1}<-A-\eta$, since $p\ge h_{i1}$ and $q\ge h_{i2}$. Therefore, for every finite pair with $|x_1-x_2|\le A$,

$$
\begin{aligned}
\Gamma_i(x_1,x_2)-\Pr(E_i,W_{i1}\le x_1)
&=\Pr(E_i^-,W_{i2}\le x_2,W_{i1}>x_1)>0,\\
\Gamma_i(x_1,x_2)-\Pr(E_i,W_{i2}\le x_2)
&=\Pr(E_i^+,W_{i1}\le x_1,W_{i2}>x_2)>0.
\end{aligned}
$$

Each event contains a nonempty open subset of the plane, whose probability is positive because $\Sigma>0$. Choosing a row maximizing the corresponding binary sub-CDF yields

$$
\boxed{\Gamma(x_1,x_2)>\max\{B_1(x_1),B_2(x_2)\}.}
$$

Thus deleting either actual alternative strictly improves the limiting sector risk at every finite threshold pair in the window. The gaps are not asserted to be bounded below uniformly in the tails.

For a fixed vector $c$ with $|c_1-c_2|\le A$, define explicitly

$$
H_m^E(c,\epsilon)=
-\log\min_{\substack{0\le T\le I\\
\max_i\operatorname{Tr}(\rho_{i,m}^{\otimes m}E_m(I-T))\le\epsilon}}
\max_{j=1,2}e^{nc_j}\operatorname{Tr}(\sigma_{j,m}^{\otimes m}T).
$$

Let $p_i^E=\Pr(E_i)$ and $p_*^E=\max_i p_i^E$. For $0<\epsilon<p_*^E$, continuity and strict monotonicity give a unique finite crossing $y(c,\epsilon)$ with

$$
\Gamma(y+c_1,y+c_2)=\epsilon,\qquad
H_m^E(c,\epsilon)=mI+n y(c,\epsilon)+o(n).
$$

Indeed, a value $mI+ny$ is feasible in this exponent problem exactly when the corresponding sector risk at $(y+c_1,y+c_2)$ is at most $\epsilon$; the uniform risk limit and strict crossing give the expansion. If $b_j(\epsilon)$ is the unique crossing $B_j(b_j)=\epsilon$, then

$$
y(c,\epsilon)<\min_j\{b_j(\epsilon)-c_j\}.
$$

The single-alternative sector exponent has coefficient $b_j(\epsilon)-c_j$. For each fixed admissible $(c,\epsilon)$, the strict exponent gaps imply that every optimal sector effect eventually has both weighted actual costs tight:

$$
e^{nc_1}\operatorname{Tr}(\sigma_{1,m}^{\otimes m}T)
=e^{nc_2}\operatorname{Tr}(\sigma_{2,m}^{\otimes m}T)
=e^{-H_m^E(c,\epsilon)}.
$$

Otherwise, mixing with the optimizer retaining just the tight alternative preserves the null constraints and decreases the worst weighted cost, a contradiction. The crossing expansions are uniform on compact subsets of the stated parameter and error domains, by the uniform risk law and continuous strict crossings.

**Exact sector mass obstruction and the unresolved middle strip.** Put $s_D=\sqrt{v_D}$ and $\nu_i=\mu_i-h_{i2}+h_{i1}$, so $J_i\sim N(\nu_i,v_D)$. The exact limiting sector and omitted masses are

$$
\begin{aligned}
p_i^E
&=\Phi\!\left(\frac{-q-A-\eta-\nu_i}{s_D}\right)
+1-\Phi\!\left(\frac{p+A+\eta-\nu_i}{s_D}\right),\\
\kappa_i:=1-p_i^E
&=\Phi\!\left(\frac{p+A+\eta-\nu_i}{s_D}\right)
-\Phi\!\left(\frac{-q-A-\eta-\nu_i}{s_D}\right)>0.
\end{aligned}
$$

In particular $0<p_i^E<1$ under both nulls and

$$
\lim_{x\to\infty}\Gamma(x+c_1,x+c_2)=p_*^E<1,
\qquad 1-p_*^E=\min_i\kappa_i>0.
$$

There is also an exact finite-copy algebraic distinction. With $p_{i,m}^E=\operatorname{Tr}(\rho_{i,m}^{\otimes m}E_m)$, define the sector loss $\ell_{i,m}^E(T)$ as above. For every effect,

$$
\operatorname{Tr}(\rho_{i,m}^{\otimes m}(I-T))
=\ell_{i,m}^E(T)+\operatorname{Tr}(\rho_{i,m}^{\otimes m}(I-E_m)(I-T)).
$$

One may replace $T$ by $E_mTE_m$ without changing sector losses or increasing either cost. For this supported effect the identity becomes exactly

$$
\operatorname{Tr}(\rho_{i,m}^{\otimes m}(I-T))
=\ell_{i,m}^E(T)+1-p_{i,m}^E.
$$

Consequently, if $\Pi_m^{\mathrm{full}}$ denotes the risk with the full rejection loss and the same two budgets,

$$
\Pi_m^E\le\Pi_m^{\mathrm{full}}\le\Pi_m^E+\max_i(1-p_{i,m}^E).
$$

Rejecting the omitted blocks in the theorem's common construction gives the sharper explicit upper bound, at each fixed threshold pair in the window,

$$
\limsup_m\Pi_m^{\mathrm{full}}(x_1,x_2)
\le\max_i\{\Gamma_i(x_1,x_2)+\kappa_i\}.
$$

Neither the exact additive row masses nor their maximum can be discarded or replaced by normalization of $\Gamma$. This is the algebraic obstruction to identifying the sector law with the full-loss law.

The missing spectral step is substantive as well. At equal budgets the two endpoint domination ratios are exactly

$$
\frac{\|X_2(B)\|}{a_{i1}}=e^{n(H_{i1,m}-J_m)},\qquad
\frac{\|X_1(B)\|}{a_{i2}}=e^{n(H_{i2,m}+J_m)}.
$$

Choose $0<\delta<\frac14\min_{i,j}h_{ij}$. The limiting middle event $|J_i|<\delta$ has strictly positive probability under each actual null. On its typical finite-copy blocks both exponents are bounded below by a positive constant, since $H_{ij,m}\to h_{ij}$. Both ratios therefore grow exponentially, so neither endpoint domination argument applies. More generally the weighted exponents are $H_{i1,m}-J_m-r$ and $H_{i2,m}+J_m+r$, and the same failure occurs around $J_i+r=0$ for each fixed relative offset $r$. This establishes failure of the endpoint proof on positive null mass, not impossibility of a full spectral law. Evaluating the sum of the two displaced spin thermal matrices through that strip remains unresolved; the common reversible channel retains exactly those matrices.

## 追加锚（本行以下为增补区）

## 51. An operator reverse on new common mass inside the central strip

Use exactly the calibrated gauge-invariant quasi-free fermionic family of §§36–40 and the common spin coordinates of §50. The reference is the connected real, zero-onsite Jacobi KMS state at inverse temperature $1$, with hopping $t>0$ except for $0<s<t$ at $(4,5)$. The observation is on sites $1,2$, the retained subsystem starts at site $2$, and the input perturbations have four onsite fields and changes to the first two bonds. Assume the original small-coupling and cutoff hypotheses, including $12t<1$ and $(12t)^3<y^2$, the positive-bond analytic inverse branch with a uniform faithful collar, and complementary occupations $p_-+p_+=1$, $p_+<1/2$, with a sufficiently small positive displacement $p_+-d_+(t,s)$ from the reference occupation. Keep the original transverse tie, its fixed positive $a$, $\tau,k,b(a)$, and $\gamma>0$. Keep the finite $M$ chosen in §39, satisfying $M>1+\max_jL_{1j}+|C_2-C_1|$ and $M>\eta_*+1$ with the original midpoint $C_i$ and §41 constant $\eta_*$. Both inputs and the reference delete the same bond $(N,N+1)$, and recovery is ordinary Petz using that cut reference. Use every sufficiently large even $N-4$, the rounded counts (127), and the exact calibration (128). Independent copies and arbitrary collective effects are allowed. All four offsets (129), nonzero physical-site hopping covariances, and both actual nulls and recovered alternatives are retained. No further smallness of $a$, freely chosen orbital rotation, numerical inverse certificate, or subsequence is assumed.

Write $n=\sqrt m$, $s_i=A_i-B_1$ and $v=B_2-B_1$. The original physical ordering gives $s_i>v>0$. In each block let

$$
X_j=S_j e^{-g_{j,m}K_j},\quad \Omega_B=(X_1+X_2)/2,\quad
\xi_{i,B}=e^{-g_{i,m}^{\rho}K_i^{\rho}}/Z_{i,d},\quad
w_i(B)=v_BR_i(B)Z_{i,d}.
$$

Here $K_j$ is the sum of the actual one-copy low-orbital projections restricted to $\operatorname{Sym}^d(\mathbb C^2)$; scalar occupation and determinant factors remain in $R_i,S_j$. Thus $\sum_Bw_i(B)=1$ and $\sum_Bv_BR_i(B)\le1$. The mixture is the arithmetic sum of two whole tensor powers. Retain $t_{ij,m},H_{ij,m},Q_{ij,m},J_m$, $W_i=Z+D_i$ and $h_{ij}$ from §50, with $\Sigma=V\Xi\Xi^T>0$ and $d/m\to\Delta$ under either null. Put $p_m=\max_iH_{i1,m}$, $q_m=\max_iH_{i2,m}$, $p=\max_ih_{i1}$ and $q=\max_ih_{i2}$.

Choose fixed constants

$$
\begin{aligned}
R&=\frac{\min_i s_i^2}{v^2}>1,& R_*&=(1+R)/2,&
X&=\frac{R_*e^{g_2}}{e^{g_2}-1+R_*},&\zeta&=\tfrac12\log X,\\
c(\zeta,r)&=\frac{(e^\zeta-1)(1-e^{-r})}{1-e^{\zeta-r}},&
\kappa_0&=\tfrac12\Delta\zeta(\min_i s_i^2-v^2),&
\beta_0&=\min(p,\kappa_0)/64>0.
\end{aligned}
$$

For the actual low-orbital projections $P_{j,m}$ define

$$
\nu_m=\left\|e^{\zeta P_{1,m}/2}e^{-g_{2,m}P_{2,m}}e^{\zeta P_{1,m}/2}\right\|,
\qquad D_{i,m}^{\rm tilt}=\frac dn(\zeta t_{i1,m}-\log\nu_m).
$$

The following event of whole blocks is one common projection, fixed independently of the threshold and the null label:

$$
S_m=\{p_m>8\beta_0,\ \min_iD_{i,m}^{\rm tilt}\ge8\beta_0,
\quad p_m-2\beta_0<J_m<p_m-\beta_0\}.
$$

**Theorem 51.1 (Central-band operator reverse and strict original-risk improvement).** Put $J_i=W_{i2}-W_{i1}-h_{i2}+h_{i1}$ and $S_i=\{p-2\beta_0<J_i<p-\beta_0\}$. Then $\Pr_i(S_m)\to s_i^S:=\Pr(S_i)>0$ under each actual null. The common $S_m$ lies inside $\{-q_m\le J_m\le p_m\}$ and is disjoint from the two equal-budget tails. For the actual operator sub-CDF

$$
F_{i,m}^{\Omega,S}(x)=\sum_{B\in S_m}w_i(B)\operatorname{Tr}\xi_{i,B}
1_{\{(\log R_i-\log\Omega_B-mI)/n\le x\}},
\qquad T_i(x)=\Pr(S_i,W_{i1}\le x),
$$

one has $\max_i\sup_x|F_{i,m}^{\Omega,S}(x)-T_i(x)|\to0$. The same limit holds for the exact continuum weighted-geometric-envelope sub-CDF on $S_m$.

To specify that envelope, let $M_{j,m}$ be the actual one-particle blocks and $e_{i,m}$ the actual null high orbital, and set

$$
C_{i,m}(\lambda,B)=\frac dn\left\langle e_{i,m},\left[\log(M_{1,m}\#_\lambda M_{2,m})
-(1-\lambda)\log M_{1,m}-\lambda\log M_{2,m}\right]e_{i,m}\right\rangle.
$$

The base-first means use their actual traces. Their scores are exactly $(1-\lambda)Q_{i1,m}+\lambda Q_{i2,m}-C_{i,m}(\lambda,B)$. Let $C_i$ be the limiting correction, uniformly in $\lambda$ in each null probability, and set $M_i(w)=\min_{0\le\lambda\le1}[(1-\lambda)w_1+\lambda w_2-C_i(\lambda)]$. Then

$$
M_i(W_i)=W_{i1}\quad\hbox{on }S_i\hbox{ almost surely},\qquad
\Pr(S_i,M_i(W_i)\le x)=T_i(x).
$$

There is an explicit correlated Gaussian formula. With $\mu_i=D_{i2}-D_{i1}$,

$$
\begin{aligned}
v_D&=\Sigma_{11}+\Sigma_{22}-2\Sigma_{12}>0,& s_0^2&=\det\Sigma/v_D>0,\\
b_i(t)&=D_{i1}+\frac{\Sigma_{12}-\Sigma_{11}}{v_D}(t-\mu_i),&
\ell_i&=p-2\beta_0+h_{i2}-h_{i1},\quad u_i=p-\beta_0+h_{i2}-h_{i1},
\end{aligned}
$$

and $f_i$ the density of $N(\mu_i,v_D)$,

$$
T_i(x)=\int_{\ell_i}^{u_i}\Phi\!\left(\frac{x-b_i(t)}{s_0}\right)f_i(t)\,dt.
$$

In particular $0<T_i(x)<s_i^S$ for every finite $x$.

Let $E_m=\{J_m>p_m\}\cup\{J_m<-q_m\}$, $E_i=\{J_i>p\}\cup\{J_i<-q\}$, $e_i=\Pr(E_i)$, and

$$
G_i(x)=\Pr(J_i>p,W_{i1}\le x)+\Pr(J_i<-q,W_{i2}\le x).
$$

For the original full risk with both separate constraints $\operatorname{Tr}(\sigma_{j,m}^{\otimes m}T)\le e^{-L}$, $j=1,2$,

$$
\begin{aligned}
\max_i\Pr(M_i(W_i)\le x)
&\le\liminf_m\pi_m(mI+nx)\le\limsup_m\pi_m(mI+nx)\le U_{\rm new}(x),\\
U_{\rm new}(x)&=\max_i[1-e_i-s_i^S+G_i(x)+T_i(x)]\\
&\le U_{\rm old}(x)-\min_i[s_i^S-T_i(x)]<U_{\rm old}(x),\\
U_{\rm old}(x)&=\max_i[1-e_i+G_i(x)]\qquad(x\in\mathbb R).
\end{aligned}
$$

The sector risk on $S_m$ converges uniformly to $\max_iT_i(x)$; on $E_m\cup S_m$ it converges uniformly to $\max_i[G_i(x)+T_i(x)]$. These losses are unnormalized.

**Proof.** First, $0<\zeta<g_2/2$ and $c(\zeta,g_2)/\zeta<R_*<R$. Indeed $(e^\zeta-1)/\zeta<e^\zeta$, and $x(e^{g_2}-1)/(e^{g_2}-x)$ is increasing, taking the value $R_*$ at $x=X>\sqrt X=e^\zeta$. Consequently $\kappa_i:=\Delta[\zeta s_i^2-c(\zeta,g_2)v^2]>\kappa_0$.

The needed compression is exact. For $r>\zeta>0$, $K_j=\sum_{a=1}^dP_j^{(a)}$ on $\operatorname{Sym}^d(\mathbb C^2)$, and any projection $Q$ supported on $K_1\ge b$,

$$
Qe^{-rK_2}Q\le e^{-\zeta b}\nu^dQ,\qquad
\nu=\|e^{\zeta P_1/2}e^{-rP_2}e^{\zeta P_1/2}\|.
$$

Factor $e^{-rK_2/2}Q$ through $e^{\zeta K_1/2}e^{-\zeta K_1/2}Q$. Symmetric tensor powers preserve products and adjoints; the first factor has squared norm $\nu^d$, and the last has squared norm at most $e^{-\zeta b}$. If $u=\sin^2(\phi_{2,m}-\phi_{1,m})$, direct multiplication gives trace $1+e^{\zeta-r}+u(e^\zeta-1)(1-e^{-r})$ and determinant $e^{\zeta-r}$ for the two-dimensional tilted matrix. Its simple top eigenvalue at $u=0$ is $1$, so $\log\nu_m=c(\zeta,g_{2,m})u+O(u^2)$, uniformly for the moving gaps. Thus $D_{i,m}^{\rm tilt}\to\kappa_i$ and $p_m\to p$ in both null laws. Gaussian boundary probabilities vanish, proving the claimed band masses. On $S_m$, $J_m>6\beta_0>0$ and $J_m<p_m$. For a row attaining $p_m$ the old norm ratios are $e^{n(p_m-J_m)}>e^{n\beta_0}$ and $e^{n(H_{i2,m}+J_m)}>e^{6n\beta_0}$, so the old global norm criterion cannot cover this common band.

The leakage bound of §50 remains true under the weaker hypothesis $QBQ\le aQ$, where $A=ae^{-U}$, $\Omega=(A+B)/2$ and $Q=1_{\{|U|\le w/2\}}$:

$$
\operatorname{Tr}\xi\,1_{\{|\log a-\log\Omega|>w\}}
\le16\operatorname{Tr}(\xi U^2)/w^2+6e^{-w/2}.
$$

Indeed $\Omega\ge ae^{-w/2}Q/2$ gives squared overlap of its lower tail with $Q$ at most $2e^{-w/2}$. Functional calculus in $\Omega$ and the compressed upper bound give squared upper-tail overlap at most $e^{-w/2}$. Split $P\sqrt\xi$ through $Q$ and $I-Q$ for each tail and use Chebyshev. This compares overlaps, without ordering spectral projections of different matrices.

Apply compression with $a=S_1e^{-dg_{1,m}t_{i1,m}}$, $U=g_{1,m}(K_1-dt_{i1,m})$, $B=X_2$, $w=zn$. It gives

$$
QBQ/a\le\exp\!\left(n[H_{i1,m}-J_m-D_{i,m}^{\rm tilt}+\zeta z/(2g_{1,m})]\right)Q\le e^{-5n\beta_0}Q
$$

on $S_m$, for $0<z\le\beta_0g_1/\zeta$ and large $m$. The exact spin moment estimate of §40 is $\operatorname{Tr}(\xi_{i,B}U^2)\le C(1+n)$ uniformly in every block. Hence the scalar-score and operator sub-CDFs satisfy the sandwich with error

$$
r_n(z)=\frac{16C(1+n)}{z^2n^2}+6e^{-zn/2}.
$$

Averaging uses $w_i(B)$ and introduces no block-count factor. Conditioning the joint Gaussian on $W_{i2}-W_{i1}=t$ proves the displayed integral, whose derivative is positive and bounded by $1/(\sqrt{2\pi}s_0)$. Joint convergence and converging masses give uniform scalar sub-CDF convergence; the sandwich with $z=n^{-1/3}$ proves uniform operator convergence.

For completeness, the envelope identification requires no curvature premise. Scalar and determinant interpolation gives the exact comparison score above. Uniform convergence of $C_{i,m}$ follows by expanding the determinant-one identity $X\#_\lambda Y=a_\lambda(x)X+b_\lambda(x)Y$, where $a_\lambda(x)=\sinh((1-\lambda)x)/\sinh x$, $b_\lambda(x)=\sinh(\lambda x)/\sinh x$, and $\cosh x=\cosh(u_2-u_1)+2\sinh u_1\sinh u_2\sin^2(\phi_2-\phi_1)$, at the actual moving half-gaps $u_{j,m}=g_{j,m}/2$. Analyticity on the faithful collar makes the fourth-order angle remainder uniform in $\lambda$; $nh^2=1$ and $d\le n^2$ make its contribution vanish.

Every original feasible effect has cost at most $e^{-L}$ against each $(\sigma_{1,m}\#_\lambda\sigma_{2,m})^{\otimes m}$ by tensor multiplicativity and the arithmetic-mean order inequality. For a fixed finite grid $\Lambda$, assign one witnessing comparison to each block of $S_m$ whose grid minimum score is at most $L-zn$. Its centered log-excitation projection onto $(-\infty,zn/2]$ discards total null mass $O_z(1/n)$ by §40. The comparison dominates $R_ie^{-L+zn/2}$ on that projection; summing the compressed accepted mass costs at most $|\Lambda|e^{-zn/2}$. A Hilbert–Schmidt split bounds total acceptance on those blocks by $(\sqrt{|\Lambda|e^{-zn/2}}+\sqrt{O_z(1/n)})^2=o(1)$, separately for each null.

For null $i$, the actual mixture spectral test supported on $S_m$, with accepting threshold $L+\log(2(m+1))$, has mixture cost at most $e^{-L}/2$ and thus satisfies both original costs. Its sector rejection tends to $T_i(x)$. Applying the preceding converse to this test, then letting $z\downarrow0$ and refining fixed grids, gives $T_i(x)\ge\Pr(S_i,M_i(W_i)\le x)$. The reverse inequality follows from $M_i(w)\le w_1$. All boundaries have zero probability because, conditional on the score difference, the minimum retains a Gaussian residual of variance $s_0^2$. Equality of sub-CDFs and the pointwise ordering prove the asserted almost-sure equality, and uniform finite-envelope sub-CDF convergence follows. This argument does not assume the operator reverse it proves or a growing-grid estimate.

The equal-budget zero-margin tails used here follow from the proof of §50: on $J_m>p_m$ the other alternative obeys $\|X_2\|\le a_{i1}$, and on $J_m<-q_m$ it obeys $\|X_1\|\le a_{i2}$, for both nulls. The leakage estimate requires no positive exponential margin, so the same proof gives their uniform sub-CDF limits $G_i$. The envelope is the corresponding endpoint on these tails, either from the secant bounds $C_{i,m}(\lambda)\le\lambda H_{i2,m}$ and $C_{i,m}(\lambda)\le(1-\lambda)H_{i1,m}$ or the fixed-grid converse just used.

Finally apply Proposition 27.1 on either common central sector. For achievability use the union of the two accepting projections in the same $\Omega_B$ spectral resolution with threshold shift $\log(4(m+1))$. They commute; each branch has mixture cost at most $e^{-L}/4$, since $d+1\le m+1$ and $\sum_Bv_BR_i\le1$. Their union costs at most $e^{-L}/2$ and hence at most $e^{-L}$ under each actual alternative. The low-score compression proves the matching converse with error $2e^{-u/2}+e^{-u}$ and shift $u/n$. Taking $1\ll u\ll n$ gives the sector limits. Rejecting the complement of $E_m\cup S_m$ adds its exact finite null mass in row $i$, whose limit is $1-e_i-s_i^S$, giving $U_{\rm new}$. Since $s_i^S-T_i(x)>0$ in each row at every finite $x$, the improvement over $U_{\rm old}$ is strict. The full continuum lower bound follows from the same finite-grid converse without restriction to a sector. $\square$

This analytic result settles a positive-mass band adjacent to the positive boundary of the omitted strip. It does not evaluate the remaining strip, its interior-minimizer region, or the exact full collective coefficient. It makes no new Lean/kernel, empirical-realization, or literature-novelty claim.

## 追加锚（本行以下为增补区）

## 52. The sharp physical bond window for five-label identity transport

This append is based on the exact Theory revision 444aee2651634abe445811f9c7ef23bff1e2ff99, whose last numbered section is §51, and the main-library revision 7b158d30298b7d438733499abd5f8163f45beabb. It uses the authored note *Physical cutoff windows, deletion angles, and a weighted central-band law*, independently audited here. Sections 52–53 sharpen the physical identity window and describe actual entropy drifts on its finite boundary. Sections 54–55 extend the central-band operator law to unequal actual budgets and enlarge the shared sector. Section 56 translates the established binary error-level switch into a physical cutoff/coherence boundary. The earlier deletion-angle results and equal-budget central-band law remain attributed to §§29–35 and §§36–51.

Use the physical setup of Proposition 2.1. At inverse temperature one the half-line reference has zero onsite fields, hopping $t>0$ except for $0<s<t$ on $(4,5)$. Let $J,O,E$ include, respectively, sites $1,\ldots,4$, sites $1,2$, and sites $2,3,\ldots$. Perturbations $W$ have four onsite fields and changes to the first two bonds. Keep the original small-coupling hypotheses, including $12t<1$ and $(12t)^3<y^2$, the positive-bond analytic inverse branch, and a fixed compact faithful collar. For either geometry the actual ordinary Petz formula is

$$
\begin{aligned}
f(z)&=(1+e^z)^{-1},&g_0(x)&=\sqrt{x(1-x)},\\
D&=f(H_0),&C&=f(H_0+JWJ^{\mathsf T}),&
B&=E^{\mathsf T}DE,\\
T&=g_0(D)E g_0(B)^{-1}E^{\mathsf T},&
R&=D+T(C-D)T^{\mathsf T}.
\end{aligned}
\tag{52.1}
$$

Every finite geometry deletes the same bond $(N,N+1)$ in both inputs and the reference, and every factor of (52.1) uses that cut reference and retained space. Direct-sum functional calculus removes the decoupled tail. The finite prefix and the uncut half-line Hamiltonians retain their respective positive bonds. All uncut observed targets in the calibration chart stay diagonal in the fixed orbitals $u_-=(e_1-e_2)/\sqrt2$, $u_+=(e_1+e_2)/\sqrt2$. Their nonzero hopping covariance in physical sites is preserved; orbital diagonalization does not make them site-product states.

For a two-mode observed covariance $K$, its true Fock density and fixed-orbital pinching probabilities are

$$
\mathcal D(K)=\det(I-K)\oplus[K-\det(K)I_2]\oplus\det K,
\qquad
\bigl(\det(I-K),K_{--}-\det K,K_{++}-\det K,\det K\bigr).
\tag{52.2}
$$

In particular the determinant includes the actual cut coherence. Put

$$
\ell=N-4,\qquad
y=\frac{2t}{\sqrt{\pi^2+4t^2}+\pi}\in(0,1),\qquad
q_N=y^{2\ell},\qquad c=s^2(y/t)(1+y^2).
\tag{52.3}
$$

**theorem 52.1 (Physical identity-transport iff).** Let $m\to\infty$ and $N_m\to\infty$, with arbitrary row parameters in the fixed compact inverse collar. Compare each cut label with its uncut label at the same row parameters, and include both Gibbs inputs, both ordinary Petz returns, and the reference. If $B_m$ is the maximum operator-norm difference of their observed covariances, then, eventually,

$$
c_0q_{N_m}\le B_m\le C_0q_{N_m}
\tag{52.4}
$$

for fixed $c_0,C_0>0$. Consequently uniform identity transport of all decision rules, losses in $[0,1]$, and priors on these five labels holds if and only if

$$
\boxed{\sqrt m\,y^{2(N_m-4)}\longrightarrow0
\quad\Longleftrightarrow\quad
N_m-4-\frac{\log m}{4\log(1/y)}\longrightarrow+\infty.}
\tag{52.5}
$$

Equivalently, the maximum five-label product trace distance tends to zero. If $\sqrt m\,q_{N_m}\to\infty$, that maximum tends to one. No parity or monotonicity hypothesis on the cuts is needed.

Proof. Proposition 30.1 gives the full physical-site matrix expansion, uniformly on the compact collar,

$$
K_G^N-K_G=(-1)^\ell q_N\,2\operatorname{Re}(ic\,ww^{\mathsf T})+o(q_N),
\quad
K_R^N-K_R=(-1)^\ell q_N\,2\operatorname{Re}(ic\,vv^{\mathsf T})+o(q_N),
\tag{52.6}
$$

where, at $z=i\pi$,

$$
\begin{aligned}
G&=J^{\mathsf T}(z-H_0)^{-1}J,&U&=Ge_4,&M_W&=W(I-GW)^{-1},\\
L&=O^{\mathsf T}T(z-H_0)^{-1}J,&
w&=O^{\mathsf T}J(I+GM_W)U,&
v&=O^{\mathsf T}JU+LM_WU .
\end{aligned}
$$

The recovered coefficient retains the direct reference contribution and both transfer variations. It is the coefficient of the actual cut-reference Petz formula. This proves the upper bound in (52.4), with the reference covered by $W=0$.

For the lower bound, §6 supplies

$$
(D_N-D)_{12}=(-1)^{\ell+1}C_{\rm ref}q_N(1+o(1)),
\quad
C_{\rm ref}=
\frac{2s^2\pi t^4y(1+y^2)}
     {[\det\mathcal K(i\pi)]^2}>0,
\tag{52.7}
$$

where $\mathcal K(z)=zI_4-H_4-s^2m_\infty(z)E_{44}$. Both reference site diagonals are exactly $1/2$. This fixed reference coefficient cannot be cancelled by changing input row parameters, so it proves the lower bound.

On a fixed faithful density set, root fidelity satisfies
$c\|\rho-\sigma\|_2^2\le1-F(\rho,\sigma)\le C\|\rho-\sigma\|_2^2$.
For the upper bound use smoothness of square root and
$F\ge\operatorname{Tr}\sqrt\rho\sqrt\sigma$; for the lower bound use
$D_{\rm tr}\le\sqrt{1-F^2}$. The map (52.2) is Lipschitz on this set and has a Lipschitz inverse by bounded occupation expectations. Root fidelity is multiplicative, and

$$
1-F(\rho,\sigma)^m
\le D_{\rm tr}(\rho^{\otimes m},\sigma^{\otimes m})
\le\sqrt{1-F(\rho,\sigma)^{2m}},
\qquad D_{\rm tr}=\tfrac12\|\rho-\sigma\|_1.
$$

These bounds and (52.4) prove the vanishing criterion and the divergence assertion. If $\sqrt m q_{N_m}$ fails to vanish, a subsequence bounded below already excludes convergence of the reference distance to zero. Integrating any bounded decision loss against a POVM gives an effect for each label; conversely two-outcome decisions and singleton priors recover the effect supremum. This establishes the asserted equivalence with identity transport. Taking logarithms gives (52.5). $\square$

The improvement over §6 is sufficiency at the exact physical rate, obtained from the complete Petz first-pole expansion. The larger walk-bound expression $(12t)^{2(N-4)}$ is not substituted for $q_N$.

**proposition 52.2 (Nonzero reference transition).** Put $r=1/2+D_{12}$, $V_{\rm ref}=r(1-r)>0$ and $\lambda_m=\sqrt m\,q_{N_m}$. If $\lambda_m\to\lambda\in[0,\infty)$, then

$$
\begin{aligned}
F\bigl(\rho_{\rm ref,N_m}^{\otimes m},\rho_{\rm ref}^{\otimes m}\bigr)
&\longrightarrow
\exp\!\left(-\frac{C_{\rm ref}^2\lambda^2}{4V_{\rm ref}}\right),\\
D_{\rm tr}\bigl(\rho_{\rm ref,N_m}^{\otimes m},\rho_{\rm ref}^{\otimes m}\bigr)
&\longrightarrow
2\Phi\!\left(\frac{C_{\rm ref}\lambda}{\sqrt{2V_{\rm ref}}}\right)-1 .
\end{aligned}
\tag{52.8}
$$

Proof. In the common reference orbitals the two occupations are independent with means $r,1-r$ and $r+\delta_m,1-r-\delta_m$, where $|\delta_m|/q_{N_m}\to C_{\rm ref}$. One-copy root fidelity is

$$
\left[\sqrt{r(r+\delta)}+\sqrt{(1-r)(1-r-\delta)}\right]^2
=1-\frac{\delta^2}{4V_{\rm ref}}+O(|\delta|^3).
$$

This proves the fidelity limit. Complement the second orbital bit; the full product comparison then reduces exactly to $\operatorname{Bin}(2m,r+\delta_m)$ versus $\operatorname{Bin}(2m,r)$. For $\lambda>0$, the log likelihood ratio has limiting means $+v/2,-v/2$ and variance $v=2C_{\rm ref}^2\lambda^2/V_{\rm ref}$ under the two laws. The bounded Bernoulli CLT and Taylor expansion prove these statements. The zero likelihood-ratio threshold gives total variation $2\Phi(\sqrt v/2)-1$. For $\lambda=0$ use the fidelity bounds. A change in the sign of $\delta_m$ does not change these limits. $\square$

## 53. Actual relative-entropy drifts at the physical boundary

Let row parameters converge to a fixed diagonal uncut tie of the original experiment, with limiting faithful densities $\rho_i^0,\sigma_j^0$ and the nonsingular joint score covariance $\Sigma$ of that tie. Suppose the finite uncut centers satisfy $\sqrt m(U_{ij}^{\rm uncut}-I)\to h_{ij}\in\mathbb R$. Both nulls have the common limiting null density as in the original calibrated ties. Write $n=\sqrt m$.

**proposition 53.1 (Complete physical drift array and coefficient preservation).** The full matrix coefficients of (52.6), followed by the differential of (52.2), give traceless Hermitian density coefficients $X_i,Y_j$ such that

$$
\rho_i^{\rm cut}-\rho_i^{\rm uncut}
=(-1)^\ell q_NX_i+o(q_N),\qquad
\sigma_j^{\rm cut}-\sigma_j^{\rm uncut}
=(-1)^\ell q_NY_j+o(q_N).
\tag{53.1}
$$

Define

$$
\begin{aligned}
e_{ij}
&=\operatorname{Tr}X_i(\log\rho_i^0-\log\sigma_j^0)
-\operatorname{Tr}\rho_i^0\,D\log(\sigma_j^0)[Y_j],\\
D\log(S)[Y]
&=\int_0^\infty(S+tI)^{-1}Y(S+tI)^{-1}\,dt .
\end{aligned}
\tag{53.2}
$$

If $\sqrt m q_N\to\lambda<\infty$ and $(-1)^\ell\to\varepsilon_p\in\{-1,1\}$, then the actual cut centers obey

$$
n(U_{ij}^{\rm cut}-I)\longrightarrow
d_{ij}=h_{ij}+\varepsilon_p\lambda e_{ij}.
\tag{53.3}
$$

For $F_d(x)=\max_i\Pr\{\min_j(Z_j+d_{ij})<x\}$, $Z\sim N(0,\Sigma)$, and fixed $0<\epsilon<1$, preservation of a specified finite coefficient $x_*$ is exactly

$$
\boxed{
H_m^{\rm cut}(\epsilon)=mI+n x_*+o(n)
\quad\Longleftrightarrow\quad
F_{h+\varepsilon_p\lambda e}(x_*)=\epsilon.}
\tag{53.4}
$$

For bounded, nonconvergent $\sqrt m q_N$ and finite bounded uncut drift arrays, the condition is required at every subsequential limit; equivalently $F_{\,n(U^{\rm cut}-I)}(x_*)\to\epsilon$.

Proof. If $K$ is a limiting covariance and $L$ its full covariance coefficient, put $\dot d=\operatorname{Tr}(\operatorname{adj}(K)L)$. The density differential is explicitly

$$
D\mathcal D(K)[L]
=(-\operatorname{Tr}L+\dot d)\oplus(L-\dot d I_2)\oplus\dot d,
\qquad
\operatorname{Tr}D\mathcal D(K)[L]=0.
\tag{53.5}
$$

Thus (53.1) retains scalar sectors and determinant variations. Uniformity of the first-pole expansion allows moving calibration parameters.

Differentiating $\operatorname{Tr}\rho(\log\rho-\log\sigma)$ gives (53.2), since $\operatorname{Tr}X_i=0$. In the common limiting diagonal basis it is the finite formula

$$
e_{ij}=\sum_l(X_i)_{ll}\log\frac{r_{il}}{s_{jl}}
-\sum_l\frac{r_{il}}{s_{jl}}(Y_j)_{ll}.
\tag{53.6}
$$

Off-diagonal coefficients are therefore not counted as first-order entropy drift. Smoothness on the faithful collar controls the Taylor remainder by $O(q_N^2)+o(q_N)$ and proves (53.3).

All uncut targets remain diagonal on the chart, so the actual coherences are $O(q_N)$. On the finite boundary, $n\kappa_m^2=O(nq_N^2)\to0$. The measured/Umegaki center difference is likewise $O(q_N^2)$. The hard-cutoff proof of §4, with the limiting joint covariance of this tie, therefore applies at the actual array (53.3). Its continuous strict Gaussian crossing proves (53.4). Subsequence compactness proves the final assertion. $\square$

At $\lambda=0$ every finite uncut drift array is preserved. At $\lambda>0$, the actual array (53.2) must be evaluated: cancellation, a change of binding null, or preservation of a particular crossing is possible. Failure of uniform identity transport alone does not prove failure of one specified exponent coefficient.

The critical testing family below has $\kappa_m\sim c_*q_N$ and $\sqrt m\kappa_m^2\to\gamma>0$. Hence $\sqrt m q_N$ is of order $m^{1/4}$ and its reference product trace distance tends to one. Its critical testing law is outside the identity window and is not obtained by discarding the physical cutoff.

## 54. Unequal actual budgets on the same central band

Retain exactly the transverse physical tie, fixed parameters and original conditions of §§36–40 and §51. In particular $p_-+p_+=1$, $p_+<1/2$, and the positive displacement $p_+-d_+(t,s)$ is sufficiently small. The original fixed $a>0$, $\tau,k,b(a)$ are those of §38, with $\xi_1=(a,0)$ and $\xi_2=(ka^2,b(a))$. Keep $\gamma>0$ and the finite $M$ chosen before calibration in §39, satisfying

$$
M>1+\max_jL_{1j}+|C_2-C_1|,\qquad M>\eta_*+1,
$$

where $C_i$ and $\eta_*$ are the original midpoint corrections and §41 constant. Use every sufficiently large even $\ell=N-4$, the rounded counts $m=m_N$ in (127), and the exact actual pinched centers $\mu_{1j}=I$, $\mu_{2j}=I+M/\sqrt m$. No extra shrinking of the fixed $a$ is needed for this central-band extension. Write $V=p_+(1-p_+)$, $α=p_-^2$, $β=p_+^2$, $Δ=α-β$, and $g=\log(α/β)$; the recovered limiting high/low masses, gaps and log gaps are $α_j,β_j$, $Δ_j=α_j-β_j$ and $g_j=\log(α_j/β_j)$ as in §38. All four actual Umegaki offsets remain

$$
\begin{aligned}
L_{ij}
&=\Delta g_j(A_i-B_j)^2+\Delta(g-g_j)A_i^2
+\Delta_j\left(\frac{\beta}{\beta_j}-\frac{\alpha}{\alpha_j}\right)B_j^2,\\
D_{1j}&=L_{1j},\qquad D_{2j}=M+L_{2j}.
\end{aligned}
\tag{54.1}
$$

Use the common occupation-pattern/Schur blocks of §50, with spin carrier $\operatorname{Sym}^d(\mathbb C^2)$, multiplicity $v_B$, and

$$
\begin{aligned}
\rho_i^{\otimes m}|_B&=R_i e^{-g_{i,m}^{\rho}K_i^\rho}\otimes I_{v_B},&
\sigma_j^{\otimes m}|_B&=X_j\otimes I_{v_B},&
X_j&=S_j e^{-g_{j,m}K_j},\\
\xi_{i,B}&=e^{-g_{i,m}^{\rho}K_i^\rho}/Z_{i,d},&
w_i(B)&=v_BR_iZ_{i,d},&
\sum_Bw_i(B)&=1,\quad \sum_Bv_BR_i\le1 .
\end{aligned}
$$

The $K_j$ are sums of the actual low-orbital projections, restricted to the spin carrier. All scalar and determinant factors stay in $R_i,S_j$. Put $n=\sqrt m$ and

$$
\begin{aligned}
t_{ij,m}&=\sin^2(\theta_{i,m}-\phi_{j,m}),&
H_{ij,m}&=dg_{j,m}t_{ij,m}/n,\\
Q_{ij,m}&=\frac{\log(R_i/S_j)+dg_{j,m}t_{ij,m}-mI}{n},&
J_m&=\frac{\log(S_1/S_2)}n,\\
p_m&=\max_iH_{i1,m},&q_m&=\max_iH_{i2,m}.
\end{aligned}
\tag{54.2}
$$

Under null $i$, the inherited actual block CLT is

$$
\begin{gathered}
(Q_{i1,m},Q_{i2,m})\Longrightarrow W_i=Z+D_i,\quad
H_{ij,m}\longrightarrow h_{ij}=\Delta g_j(A_i-B_j)^2,\quad d/m\to\Delta,\\
\Sigma=V\begin{pmatrix}a^2&ka^3\\ka^3&k^2a^4+b(a)^2\end{pmatrix}>0,\qquad
J_i=W_{i2}-W_{i1}-h_{i2}+h_{i1},\quad Z\sim N(0,\Sigma).
\end{gathered}
\tag{54.3}
$$

The finite identity is $Q_{i2,m}-Q_{i1,m}=J_m+H_{i2,m}-H_{i1,m}$.

For $s_i=A_i-B_1$ and $v=B_2-B_1$, the physical ordering gives $s_i>v>0$. Use the unchanged §51 constants

$$
\begin{aligned}
R_*&=\frac{1+\min_i s_i^2/v^2}{2},&
X&=\frac{R_*e^{g_2}}{e^{g_2}-1+R_*},&
\zeta&=\tfrac12\log X,\\
c(\zeta,r)&=\frac{(e^\zeta-1)(1-e^{-r})}{1-e^{\zeta-r}},&
\kappa_0&=\tfrac12\Delta\zeta(\min_i s_i^2-v^2),&
\beta_0&=\min(\max_i h_{i1},\kappa_0)/64>0.
\end{aligned}
$$

With the actual one-copy low projections $P_{j,m}$ define

$$
\nu_m=\left\|e^{\zeta P_{1,m}/2}e^{-g_{2,m}P_{2,m}}e^{\zeta P_{1,m}/2}\right\|,
\qquad D_{i,m}^{\rm tilt}=\frac dn(\zeta t_{i1,m}-\log\nu_m).
$$

Use the same one common projection, independent of both budgets and null labels,

$$
S_m=\{p_m>8\beta_0,\ \min_iD_{i,m}^{\rm tilt}\ge8\beta_0,\
p_m-2\beta_0<J_m<p_m-\beta_0\}.
\tag{54.4}
$$

Its limiting event is $S_i=\{p-2\beta_0<J_i<p-\beta_0\}$, $p=\max_i h_{i1}$. Both limiting masses $s_i^S=\Pr(S_i)$ are positive.

**theorem 54.1 (Uniform weighted central-band law).** Fix $0\le A\le4\beta_0$. Retain the two separate actual constraints $\operatorname{Tr}(\sigma_j^{\otimes m}T)\le e^{-mI-nx_j}$ and define the unnormalized sector risk

$$
\Pi_m^S(x_1,x_2)=
\inf_{\substack{0\le T\le I\\
\operatorname{Tr}(\sigma_j^{\otimes m}T)\le e^{-mI-nx_j},\ j=1,2}}
\max_i\operatorname{Tr}\rho_i^{\otimes m}S_m(I-T).
\tag{54.5}
$$

Then, with $T_i(t)=\Pr(S_i,W_{i1}\le t)$,

$$
\boxed{
\sup_{|x_1-x_2|\le A}
\left|\Pi_m^S(x_1,x_2)-\max_iT_i(x_1)\right|\longrightarrow0.}
\tag{54.6}
$$

The supremum includes every real common offset. The same $S_m$ works throughout the strip. Alternative 1 alone gives the same sector-risk limit, including the corresponding rowwise statement.

Proof. Write $r=x_1-x_2$, $x=(x_1+x_2)/2$, $c_1=r/2$, $c_2=-r/2$, $L=mI+nx$, and use the positive unnormalized whole-power sum

$$
\Omega_{m,c}=
\tfrac12(e^{nc_1}\sigma_1^{\otimes m}
+e^{nc_2}\sigma_2^{\otimes m}).
\tag{54.7}
$$

Feasibility gives $\operatorname{Tr}(\Omega_{m,c}T)\le e^{-L}$ and, separately, $e^{nc_j}\sigma_j^{\otimes m}\le2\Omega_{m,c}$. This is neither a one-copy mixture raised to a power nor a normalization of a physical alternative.

For any projection $Q$ supported in $K_1\ge b$, symmetric tensor multiplicativity gives the exact compression

$$
Qe^{-g_{2,m}K_2}Q\le e^{-\zeta b}\nu_m^dQ.
\tag{54.8}
$$

Indeed factor $e^{-g_{2,m}K_2/2}Q$ through $e^{\zeta K_1/2}e^{-\zeta K_1/2}Q$. The first factor has squared norm $\nu_m^d$ and the last has squared norm at most $e^{-\zeta b}$. Direct multiplication of the two-dimensional tilted matrix gives trace
$1+e^{\zeta-g_{2,m}}+u(e^\zeta-1)(1-e^{-g_{2,m}})$ and determinant $e^{\zeta-g_{2,m}}$, where $u=\sin^2(\phi_{2,m}-\phi_{1,m})$. Thus
$\log\nu_m=c(\zeta,g_{2,m})u+O(u^2)$. As in §51,

$$
D_{i,m}^{\rm tilt}\longrightarrow
\Delta[\zeta s_i^2-c(\zeta,g_2)v^2]>\kappa_0,
\qquad p_m\to p\ge64\beta_0.
$$

The Gaussian interval in (54.4) therefore has positive mass in each null law.

Fix small $z>0$. In null row $i$ set

$$
U=g_{1,m}(K_1-dt_{i1,m}),\quad
Q=1_{\{|U|\le zn/2\}},\quad
a=e^{nc_1}S_1e^{-dg_{1,m}t_{i1,m}},\quad B=e^{nc_2}X_2 .
$$

The block mixture is $(ae^{-U}+B)/2$. Applying (54.8) with $b=dt_{i1,m}-zn/(2g_{1,m})$ gives, on every block of $S_m$,

$$
\begin{aligned}
QBQ/a
&\le \exp\!\left(n[H_{i1,m}-J_m-r-D_{i,m}^{\rm tilt}
+\zeta z/(2g_{1,m})]\right)Q\\
&\le e^{-n\beta_0}Q
\end{aligned}
\tag{54.9}
$$

uniformly in both rows and $|r|\le A$. Here $H_{i1,m}-J_m<2\beta_0$, $-r\le4\beta_0$, $D_{i,m}^{\rm tilt}\ge8\beta_0$, and $\zeta z/(2g_{1,m})\le\beta_0$ eventually if $z\le\beta_0g_1/\zeta$.

The finite leakage estimate of §51 only requires $QBQ\le aQ$:

$$
\operatorname{Tr}\xi\,1_{\{|\log a-\log((ae^{-U}+B)/2)|>w\}}
\le\frac{16\operatorname{Tr}(\xi U^2)}{w^2}+6e^{-w/2},
\quad Q=1_{\{|U|\le w/2\}} .
\tag{54.10}
$$

For clarity, the lower spectral tail has squared overlap with $Q$ at most $2e^{-w/2}$ because the mixture is at least $ae^{-w/2}Q/2$. For the upper tail, functional calculus in the mixture followed by compression gives overlap at most $e^{-w/2}$ from
$Q\Omega Q\le a(e^{w/2}+1)Q/2$. Split each tail times $\sqrt\xi$ through $Q$ and $I-Q$ and use
$\operatorname{Tr}\xi(I-Q)\le4\operatorname{Tr}(\xi U^2)/w^2$.
This proves (54.10) without ordering spectral projections of different matrices.

The true null's excitation has a truncated geometric distribution with uniformly bounded first two moments. The rotated spin entries therefore give
$\operatorname{Tr}(\xi_{i,B}U^2)\le C(1+n)$ uniformly in all blocks. With $w=zn$, the operator score

$$
\frac{\log R_i-\log\Omega_{m,c,B}-mI}{n}
$$

concentrates at $Q_{i1,m}-c_1$, outside null mass at most
$16C(1+n)/(z^2n^2)+6e^{-zn/2}$. Averaging uses $w_i(B)$ and introduces no block-count factor.

Here the limiting sub-CDF is explicitly correlated Gaussian. Put

$$
\begin{aligned}
\mu_i&=D_{i2}-D_{i1},&
v_D&=\Sigma_{11}+\Sigma_{22}-2\Sigma_{12}>0,&
s_0^2&=\det\Sigma/v_D>0,\\
b_i(t)&=D_{i1}+\frac{\Sigma_{12}-\Sigma_{11}}{v_D}(t-\mu_i),&
\ell_i&=p-2\beta_0+h_{i2}-h_{i1},&
u_i&=p-\beta_0+h_{i2}-h_{i1},
\end{aligned}
$$

and let $f_i$ be the $N(\mu_i,v_D)$ density. Conditioning on $W_{i2}-W_{i1}=t$ gives

$$
T_i(x_1)=\int_{\ell_i}^{u_i}
\Phi\!\left(\frac{x_1-b_i(t)}{s_0}\right)f_i(t)\,dt .
\tag{54.11}
$$

Its derivative is positive and bounded by $1/(\sqrt{2\pi}s_0)$. Joint block convergence, zero Gaussian boundary masses, and convergence of sector masses give uniform scalar sub-CDF convergence on the entire real threshold line. The spectral sandwich with fixed $z$, followed by $z\downarrow0$, gives the same convergence for the weighted operator sub-CDFs, uniformly in $|r|\le A$.

For the testing step, in each block of $S_m$ take the union of the two null branches

$$
1_{\{\log R_i-\log\Omega_{m,c,B}
\ge L+\log(4(m+1))\}},\qquad i=1,2 .
$$

They commute because they are spectral projections of the same matrix. Each branch has mixture cost at most $e^{-L}/4$, using $d+1\le m+1$ and $\sum_Bv_BR_i\le1$. The common union has mixture cost at most $e^{-L}/2$, and (54.7) gives each required actual cost at most $e^{-L-nc_j}$. Its rejection under row $i$ is bounded by that row's own branch sub-CDF.

Conversely let $T$ satisfy both costs. In each retained block let $P$ be the spectral projection of $\log R_i-\log\Omega_{m,c,B}\le L-u$. Since $\rho_i|_B\le R_i I$ and $\Omega_{m,c,B}\ge R_i e^{-L+u}P$, the total compressed accepted mass $\operatorname{Tr}\rho_i PTP$ is at most $e^{-u}$. A Hilbert–Schmidt split through $P$ and $S_m-P$ bounds total accepted sector mass by
$\operatorname{Tr}\rho_i(S_m-P)+2e^{-u/2}+e^{-u}$. Thus sector rejection is at least the bad-score sub-CDF minus this error. Taking $u\to\infty$, $u/n\to0$, proves (54.6), including uniformity and both nulls. Central pinching may be applied to arbitrary effects without changing these costs or sector losses.

For a single actual alternative the same moment bound and one-score sandwich give, row by row, the limit $\Pr(S_i,W_{ij}\le x_j)$. For $j=1$ the common spectral union proves the stated two-null single-alternative result. $\square$

At equal budgets the central-band law was already proved in §51. The extension here is the full shared unequal-budget strip $|x_1-x_2|\le4\beta_0$, with its physical weights and one unchanged band.

## 55. An enlarged shared sector and a strict full-risk bound

Fix the same $A\le4\beta_0$ and any fixed $\eta>0$. Use the §50 tails

$$
E_m^+=\{J_m>p_m+A+\eta\},\quad
E_m^-=\{J_m<-q_m-A-\eta\},\quad
F_m=E_m^+\cup E_m^-\cup S_m .
\tag{55.1}
$$

These three events of whole blocks are disjoint and independent of the thresholds. Put $q=\max_i h_{i2}$ and

$$
\begin{aligned}
E_i^+&=\{J_i>p+A+\eta\},&
E_i^-&=\{J_i<-q-A-\eta\},&
F_i&=E_i^+\cup E_i^-\cup S_i,\\
e_i&=\Pr(E_i^+\cup E_i^-),&
G_i(x_1,x_2)&=\Pr(E_i^+,W_{i1}\le x_1)
+\Pr(E_i^-,W_{i2}\le x_2).
\end{aligned}
$$

**theorem 55.1 (Enlarged-sector law and strict improvement).** With both original separate costs and both actual nulls, define $\Pi_m^F$ as in (54.5), replacing $S_m$ by $F_m$. Then

$$
\boxed{
\sup_{|x_1-x_2|\le A}
\left|\Pi_m^F(x_1,x_2)
-\max_i[G_i(x_1,x_2)+T_i(x_1)]\right|\longrightarrow0.}
\tag{55.2}
$$

The full risk with these same costs satisfies, at each finite threshold pair in the strip,

$$
\begin{aligned}
\limsup_m\Pi_m^{\rm full}(x_1,x_2)
&\le U_{\rm new}(x_1,x_2)
=\max_i[1-e_i-s_i^S+G_i(x_1,x_2)+T_i(x_1)],\\
U_{\rm new}(x_1,x_2)
&\le U_{\rm old}(x_1,x_2)
-\min_i[s_i^S-T_i(x_1)]<U_{\rm old}(x_1,x_2),\\
U_{\rm old}(x_1,x_2)
&=\max_i[1-e_i+G_i(x_1,x_2)].
\end{aligned}
\tag{55.3}
$$

Both alternatives are strictly active for this enlarged sector at every finite pair in the strip.

Proof. On $E_m^+$ the second weighted summand is globally norm-dominated by the first null-typical endpoint scale, uniformly over the strip; on $E_m^-$ the reverse holds. The exact ratios are

$$
e^{n(H_{i1,m}-J_m-r)}\le e^{-n\eta},
\qquad
e^{n(H_{i2,m}+J_m+r)}\le e^{-n\eta},
$$

respectively. The §50 spectral sandwich and (54.9) therefore apply on the three disjoint sectors. A single union in the same weighted-mixture spectral resolution satisfies both actual costs with the same $\log(4(m+1))$ shift. The rowwise converse also adds over their union. Uniform sub-CDF convergence proves (55.2). Rejecting the complement adds its actual null mass, tending to $1-e_i-s_i^S$, in each row before taking the maximum. Formula (54.11) gives $0<T_i(x_1)<s_i^S$ at every finite $x_1$, proving (55.3).

For an explicit Gaussian evaluation of the tail terms, retain $b_i,f_i,s_0$ from (54.11) and put
$t_i^+=p+A+\eta+h_{i2}-h_{i1}$,
$t_i^-=-q-A-\eta+h_{i2}-h_{i1}$. Then

$$
G_i(x_1,x_2)=
\int_{t_i^+}^{\infty}\Phi\!\left(\frac{x_1-b_i(t)}{s_0}\right)f_i(t)\,dt
+\int_{-\infty}^{t_i^-}\Phi\!\left(\frac{x_2-t-b_i(t)}{s_0}\right)f_i(t)\,dt .
\tag{55.4}
$$

These are conditional Gaussian integrals, with no independence premise.

To prove activity without a maximum-over-rows shortcut, first compare each row. With only actual alternative $j$, its exact binary sector sub-CDF on $F_m$ is
$B_{ij}^F(t)=\Pr(F_i,W_{ij}\le t)$, by the one-score moment and testing argument. On $E_i^-$,
$W_{i2}-W_{i1}<-A-\eta$, and on $E_i^+$,
$W_{i2}-W_{i1}>A+\eta$. Hence deleting alternative 2 loses the strictly positive open event
$\{E_i^-,W_{i2}\le x_2,W_{i1}>x_1\}$; deleting alternative 1 loses the strictly positive open event
$\{E_i^+,W_{i1}\le x_1,W_{i2}>x_2\}$.

On $S_i$, deletion of alternative 2 makes no change. For deletion of alternative 1 the needed nonnegativity is

$$
T_i(x_1)\ge\Pr(S_i,W_{i2}\le x_2),\qquad |x_1-x_2|\le A.
\tag{55.5}
$$

Indeed run the proof of Theorem 54.1 with only null $i$. It yields a common-cost test with rejection limit $T_i(x_1)$. The binary alternative-2 optimum is no larger at each finite $m$ and has limit $\Pr(S_i,W_{i2}\le x_2)$ by the one-score proof. This proves (55.5) separately in each row. Thus the band cannot cancel either strict tail surplus. Choosing a row maximizing the corresponding binary sector risk now gives

$$
\max_i[G_i(x_1,x_2)+T_i(x_1)]
>
\max_i B_{ij}^F(x_j),\qquad j=1,2 .
\tag{55.6}
$$

Positive Gaussian density makes both tail surpluses strictly positive at every finite pair. No uniform positive gap is claimed at divergent thresholds. $\square$

For fixed offsets $c_1,c_2$ with $|c_1-c_2|\le A$, the sector coefficient at $0<\epsilon<\max_i\Pr(F_i)$ is the unique $y$ satisfying

$$
\max_i[G_i(y+c_1,y+c_2)+T_i(y+c_1)]=\epsilon .
$$

The binary sector coefficient for either label, after subtracting its own cost offset, strictly exceeds $y$ by (55.6). This is an exponent statement for the unnormalized $F_m$ loss. Its asserted full-problem consequence is the bound (55.3), rather than equality of sector and full optima.

The common exactly reversible quantum channel of §50 still applies. In the block coordinates it drops the multiplicity factor by partial trace; recovery tensors each output block with $I_{v_B}/v_B$. It reverses all four tensor powers exactly and transports every central sector loss and tested cost. It retains the noncommuting spin carrier. No classical sufficiency claim or sector trace normalization is introduced.

## 56. The physical cutoff boundary for the binary label switch

For the same frozen transverse tie let $A_i^0,B_j^0$ be the unscaled physical angles in §38. Put

$$
D_*=\max\{|\Delta A_1^0|,|\Delta A_2^0|,
|\Delta_1B_1^0|,|\Delta_2B_2^0|\}>0,\qquad
c_*=cD_*,\qquad
A_i=\frac{\sqrt\gamma}{D_*}A_i^0,\quad
B_j=\frac{\sqrt\gamma}{D_*}B_j^0 .
$$

The actual calibration gives $\kappa_m=c_*q_N+o(q_N)$. Define

$$
\begin{aligned}
E_j&=\Delta_j(\beta/\beta_j-\alpha/\alpha_j),\\
\ell_j&=\frac{\Delta g(A_1^0)^2-2\Delta g_jA_1^0B_j^0
+(\Delta g_j+E_j)(B_j^0)^2}{D_*^2},\\
s_1&=\sqrt V\,a,\qquad
s_2=\sqrt V\sqrt{b(a)^2+k^2a^4}.
\end{aligned}
\tag{56.1}
$$

**proposition 56.1 (Physical binary phase boundary).** Under the original choice of sufficiently small fixed $a$ and the original finite-$M$ conditions, the actual two-null single-alternative coefficients are

$$
x_j^{\rm bin}(\epsilon,\gamma)
=\gamma\ell_j+s_j\Phi^{-1}(\epsilon),
\quad
s_2>s_1,\qquad
\delta_\ell:=\ell_2-\ell_1>0 .
\tag{56.2}
$$

Thus for every fixed $\epsilon\in(0,1/2)$,

$$
\begin{aligned}
\gamma_c(\epsilon)
&=-\frac{(s_2-s_1)\Phi^{-1}(\epsilon)}{\delta_\ell}>0,\\
0<\gamma<\gamma_c(\epsilon)&:
\quad x_2^{\rm bin}<x_1^{\rm bin},\\
\gamma>\gamma_c(\epsilon)&:
\quad x_1^{\rm bin}<x_2^{\rm bin}.
\end{aligned}
\tag{56.3}
$$

For $\epsilon\ge1/2$, label 1 has the smaller binary coefficient for every $\gamma>0$. Equality at $\gamma_c$ concerns the second-order coefficients; it does not assert an exact finite-copy tie.

For any actual calibrated even-cut sequence with $\sqrt m\,\kappa_m^2\to\gamma\in(0,\infty)$ and

$$
d_m=N_m-4-\frac{\log m}{8\log(1/y)}\longrightarrow d,
$$

the physical relation and crossover offset are

$$
\gamma=c_*^2e^{-4\log(1/y)d},\qquad
d_c(\epsilon)=\frac{\log(c_*^2/\gamma_c(\epsilon))}
{4\log(1/y)} .
\tag{56.4}
$$

For $\epsilon<1/2$, shallower offsets $d<d_c$ make label 1 binary least favorable, and deeper offsets $d>d_c$ make label 2 binary least favorable.

Proof. Homogeneity of the complete actual offset (54.1) gives $L_{1j}(\gamma)=\gamma\ell_j$. The exact binary laws with row 1 binding were proved in §41 and §47. Their physical sign calculation gives

$$
\begin{aligned}
s_2^2-s_1^2&=\tfrac23V\Delta a^3+O(a^4)>0,\\
E_1&=-\Delta a+O(a^2),\qquad E_2=\Delta a+O(a^2),\\
D_*^2(\ell_2-\ell_1)
&=\Delta(K_R-K_G)(4K_R+2g\tau)a^3+O(a^4)>0 .
\end{aligned}
\tag{56.5}
$$

Here $K_R<K_G<0$ are the actual first-pole inverse-chart slopes. If $K_0=K_G-K_R>0$ and $u=g/2$, the allowed $\tau$ satisfies
$g\tau<2K_0<2|K_R|$: the nontrivial inequality reduces to $u^2<\sinh^2u$. Both factors in the final leading coefficient of (56.5) are negative. These are the already-established physical signs of §47, not freely chosen covariances.

Subtracting the two coefficients in (56.2) gives
$\gamma\delta_\ell+(s_2-s_1)\Phi^{-1}(\epsilon)$, proving (56.3).
Equivalently the established error-level crossing is
$\epsilon_c(\gamma)=\Phi(-\gamma\delta_\ell/(s_2-s_1))<1/2$.
Finally $\sqrt m\,q_N^2=\exp[-4\log(1/y)d_m]$ and
$\kappa_m\sim c_*q_N$ prove (56.4). $\square$

Cut positions are integers. These offset statements concern actual sequences with the stated limits; the original rounded construction realizes each prescribed positive $\gamma$. On any fixed compact interval of positive $\gamma$, one sufficiently large finite $M$ can be chosen before calibration for all original binary and compound conditions, since their angular offsets and mean corrections are linear in $\gamma$ and bounded there. There is no assertion of a fixed $M$ working for unbounded $\gamma$.

Only the cut/copy calibration and diagonal occupations vary. The uncut orbital axes stay fixed. The smaller single-alternative coefficient defines the binary least-favorable label here; it does not permit removal of the other label from the compound problem. The strict full-problem deletion gains and activity of both costs remain those proved in §§40–47.

## 57. Attribution, independent audit and remaining scope

The original logit directions $(1,0),(1,1)$ have, on even cuts,

$$
B_2<A_2<B_1<A_1<0,
$$

with binding null row 2. This is the deletion-only angle theorem of §§29–35, already established before this append. The transverse tie used in §§54–56 instead has
$B_1<B_2<\min_iA_i<0$ and binding row 1. These are different tied physical constructions, both with diagonal uncut targets. Their different orderings are compatible. The rescaled inverse and signed slopes in §§30–31 and §§37–38 already account for the original deletion-angle question. They are not new results of this append.

The new deductions are the exact physical sufficiency and boundary transition in §52, the complete actual-entropy drift criterion in §53, the unequal-budget central-band extension in §54, the corresponding enlarged-sector law and strict bound in §55, and the cutoff/coherence form of the established error-level switch in §56. The equal-budget central-band operator reverse and strict bound were already in §51. The finite first-pole, calibration, block CLT and binary testing results are inherited analytic inputs.

The authored source note is ../jacobi/proof.txt in the research delivery, 30,757 bytes, SHA-256 4ca9112c0c0af8f2467638a85ab6c3c6cdd9e22ef680af3d3deceb2e4b3f0e23. The pinned Theory manuscript has 287,253 bytes, SHA-256 98b7064c5cccaf24c96432307576f4b2f77f1ed42651a3489a9da227765b4c08. Main-library endpoint-transfer, operator-mean, reversibility and physical-Petz-variation sources were inspected as structural precedents; they do not provide a kernel verification of these asymptotic claims.

This independent audit used exact local commit-object reads, checked the full cut-reference formula and entropy differential, the physical scale conversions, the weighted compression margin, spectral overlap bounds, uniform Gaussian sub-CDF and common-effect testing arguments, and rowwise sector activity. Native lightweight algebra and finite count-space checks are recorded in the accompanying terminal result. They support the displayed finite identities and transitions; they do not instantiate the small-hopping physical inverse or replace the analytic proofs. There was no new external research or literature-novelty claim in this audit.

The remaining central strip, its unrestricted arithmetic-mixture spectrum, and the exact full critical compound coefficient are not evaluated. The sector losses remain unnormalized throughout, and the full-risk claim is the strict upper-bound improvement (55.3). No new Lean/kernel acceptance, numerical physical realization, full-sequence convergence of the unrestricted critical optimum, or global classical Gaussian replacement is asserted.

## 追加锚（本行以下为增补区）

## 58. Sharp two-sided shell compression at the actual moving angles

This append extends the endpoint sector of §§51 and 54–55. It retains the transverse construction of §§36–40, rather than the different angle ordering of §§29–35. All original hypotheses remain: the real zero-onsite half-line Jacobi reference at inverse temperature 1, hopping $t$ except $0<s<t$ at $(4,5)$, observation on sites 1–2, retention from site 2, and input perturbations in the four onsite fields and first two bonds. Keep the positive-bond analytic inverse branch, faithful collar, $12t<1$, $(12t)^3<y^2$, complementary occupations with $p_+<1/2$, and the original small positive reference displacement. Keep the frozen $a,	au,k,b(a),gamma$ and finite $M$ satisfying both §39 conditions. No new smallness of the frozen $a$ is imposed by §§58–61.

Both inputs and the reference undergo the same deletion $(N,N+1)$. Ordinary Petz recovery uses that cut geometry's reference, exactly as in (115). In particular, with $f(z)=(1+e^z)^{-1}$ and $g_0(x)=\sqrt{x(1-x)}$, its covariance is $D+T(C-D)T^*$, where $T=g_0(D)Eg_0(E^*DE)^{-1}E^*$. The even-cut calibration is unchanged:

$$
\begin{gathered}
y=\frac{2t}{\sqrt{\pi^2+4t^2}+\pi},\quad q_N=y^{2(N-4)},\quad
c=s^2(y/t)(1+y^2),\\
D_{\max}=\max\{|\Delta A_1^0|,|\Delta A_2^0|,|\Delta_1B_1^0|,|\Delta_2B_2^0|\},\\
h_N=cq_ND_{\max}+o(q_N),\quad m=m_N=\operatorname{round}(\gamma^2/h_N^4),\quad
n=\sqrt m,\quad h=m^{-1/4},\\
\mu_{1j}=I,\quad\mu_{2j}=I+M/n,\quad n\kappa_m^2\to\gamma,\quad
\theta_i/h\to A_i,\quad\phi_j/h\to B_j,\quad B_1<B_2<\min_iA_i<0.
\end{gathered}
$$

Here $nq_N\sim\sqrt{\gamma n}/(cD_{\max})\to\infty$, so this remains outside the five-label identity window (52.5). An additive local-asymptotic-normality error is not used to transport exponentially small costs.

Use every sufficiently large even $N-4$. Retain the actual nonzero physical-site hopping covariances, both nulls, both recovered alternatives, and the complete offsets (54.1), including its eigenvalue and determinant terms. The exact common pattern/Schur blocks, multiplicities, weights, scores, moment bound and CLT are those of (54.2)–(54.3):

$$
\begin{gathered}
\rho_i^{\otimes m}|_B=R_i e^{-g_{i,m}^{\rho}K_i^{\rho}}\otimes I_{v_B},\quad
\sigma_j^{\otimes m}|_B=S_je^{-g_{j,m}K_j}\otimes I_{v_B},\\
\xi_{i,B}=e^{-g_{i,m}^{\rho}K_i^{\rho}}/Z_{i,d},\quad
w_i(B)=v_BR_iZ_{i,d},\quad\sum_Bw_i(B)=1,\quad\sum_Bv_BR_i\le1,\\
\operatorname{Tr}\xi_{i,B}[g_{j,m}(K_j-dt_{ij,m})]^2\le C(1+n).
\end{gathered}
\tag{58.1}
$$

The last bound is uniform in all blocks, including atypical ones; $d\le m$. No spin pinching or replacement of the physical experiment is made.

For $g,r,v>0$ define

$$
c_g(z)=\frac{(e^z-1)(1-e^{-g})}{1-e^{z-g}},\qquad
\Psi_g(r,v)=\sup_{z<g}\{zr^2-v^2c_g(z)\}.
\tag{58.2}
$$

**lemma 58.1 (Finite shell norm certificate and its sharp rate).** Let $P,P'$ be rank-one projections on $\mathbb C^2$ with $0<\operatorname{Tr}(P(I-P'))<1$, and let $K,K'$ be their sums on $\operatorname{Sym}^d(\mathbb C^2)$. Put

$$
T_z=e^{zP/2}e^{-gP'}e^{zP/2},\quad\nu_z=\lambda_{\max}(T_z).
$$

For each $t\in(0,1)$ there is a unique real $z$ whose normalized top eigenvector $\psi_z$ satisfies $\langle\psi_z,P\psi_z\rangle=t$. For that $z$, every $w>0$, and $Q=1_{\{|K-dt|\le w\}}$,

$$
\nu_z^d e^{-zdt-|z|w}\Pr\{|\operatorname{Bin}(d,t)-dt|\le w\}
\le\|Qe^{-gK'}Q\|\le\nu_z^de^{-zdt+|z|w}.
\tag{58.3}
$$

For the actual moving projections, let $u_m=\sin^2(\phi_{2,m}-\phi_{1,m})$, $n u_m\to v^2$, and $n t_m\to r^2$. With the exact finite saddle $z_m$, moving gap $g_m\to g>0$, and $w=n^{3/4}$,

$$
\log\|Qe^{-g_mK'}Q\|
=d\log\nu_{z_m}-z_mdt_m+O(n^{3/4})+O(n^{-1/2}),
\tag{58.4}
$$

uniformly for $0\le d\le m$. Along every sequence with $d/m\to\Delta$,

$$
\frac1n\log\|Qe^{-g_mK'}Q\|\longrightarrow-\Delta\Psi_g(r,v).
\tag{58.5}
$$

Proof. Symmetric tensor multiplicativity gives

$$
e^{zK/2}e^{-gK'}e^{zK/2}=\operatorname{Sym}^dT_z,\qquad
\nu_z^d|\psi_z^{\otimes d}\rangle\langle\psi_z^{\otimes d}|
\le\operatorname{Sym}^dT_z\le\nu_z^dI.
$$

Congruence by $e^{-zK/2}$ and compression by $Q$ give the upper bound and a rank-one lower bound. The latter's norm is exactly

$$
\nu_z^d\mathbb E[e^{-z\operatorname{Bin}(d,t)}1_{\{|\operatorname{Bin}(d,t)-dt|\le w\}}].
$$

Bounding this exponential on the shell proves (58.3), with either sign of $z$. This is a certificate for the compression's operator norm, rather than one pinched diagonal entry.

In a phase-adjusted basis $P=\operatorname{diag}(0,1)$, write $e^{-gP'}=\begin{pmatrix}a&b\\b&c\end{pmatrix}$ with $b\ne0$. The top vector's low probability is

$$
t(z)=\frac12\left(1-\frac{a-e^zc}{\sqrt{(a-e^zc)^2+4e^zb^2}}\right),\quad
t'(z)=\frac{e^zb^2(a+e^zc)}{[(a-e^zc)^2+4e^zb^2]^{3/2}}>0.
$$

It increases from 0 to 1, and differentiating the congruence gives $(\log\nu_z)'=t(z)$. This proves existence and uniqueness. The stated nonorthogonality condition holds eventually for the actual moving projections.

Direct two-dimensional multiplication gives

$$
\operatorname{tr}T_z=1+e^{z-g}+u(e^z-1)(1-e^{-g}),\qquad\det T_z=e^{z-g}.
$$

On compact subsets of $z<g$, the simple top eigenvalue at $u=0$ is 1. Therefore $\log\nu_z=c_g(z)u+O(u^2)$, with the needed $z$ derivatives uniformly controlled. Since

$$
c_g'(z)=\frac{e^z(1-q)^2}{(1-qe^z)^2},\qquad
c_g''(z)=\frac{e^z(1-q)^2(1+qe^z)}{(1-qe^z)^3}>0,\quad q=e^{-g},
$$

the exact saddle converges to the unique solution $c_g'(z)=r^2/v^2$. For $k=r/v$, it is

$$
x=\frac{2k}{1-q+\sqrt{(1-q)^2+4qk^2}},\quad z_*=2\log x<g,\qquad
\Psi_g(r,v)=2r^2\log x-rv(x-x^{-1}).
\tag{58.6}
$$

Indeed $k=x(1-q)/(1-qx^2)$, so $c_g(z_*)=k(x-x^{-1})$. The strict convexity and the derivative range $(0,\infty)$ prove uniqueness. The saddle is positive, zero or negative according as $r>v$, $r=v$ or $r<v$. Thus $\Psi_g\ge0$, with equality exactly at $r=v$. The implicit-function argument also applies at zero tilt; it uses the actual $t_m,u_m,g_m$.

Because $t_m=O(1/n)$, the binomial variance is at most $Cn$ for every $d\le n^2$. Chebyshev gives shell mass at least $1-Cn^{-1/2}$. Inserting it into (58.3) proves (58.4). Finally $du_m/n\to\Delta v^2$ and $dt_m/n\to\Delta r^2$, which prove (58.5). $\square$

## 59. Exact finite compression boundaries and their separation

Write $s_i=A_i-B_1$ and $v=B_2-B_1$, so $s_i>v>0$. For endpoint 1 use the exact saddle for $(P_{1,m},P_{2,m},g_{2,m},t_{i1,m})$; for endpoint 2 use that for $(P_{2,m},P_{1,m},g_{1,m},t_{i2,m})$. Denote them by $z_{ij,m}$ and their top eigenvalues by $\nu_{ij,m}$. Define actual functions of each block by

$$
\begin{aligned}
D^*_{ij,m}&=\frac dn(z_{ij,m}t_{ij,m}-\log\nu_{ij,m}),\\
b_{+,m}&=\max_i(H_{i1,m}-D^*_{i1,m}),&
b_{-,m}&=\min_i(D^*_{i2,m}-H_{i2,m}).
\end{aligned}
\tag{59.1}
$$

Under either true null these converge in probability to

$$
\begin{aligned}
b_+&=\max_i b_{i,+},&b_{i,+}&=h_{i1}-\Delta\Psi_{g_2}(s_i,v),\\
b_-&=\min_i b_{i,-},&b_{i,-}&=\Delta\Psi_{g_1}(s_i-v,v)-h_{i2}.
\end{aligned}
\tag{59.2}
$$

For budgets $x_1=x+r/2$, $x_2=x-r/2$, set $c_1=r/2$, $c_2=-r/2$ and use the actual whole-power sum $\Omega_{m,c}$ of (54.7). If $a_{ij}=e^{nc_j}S_je^{-dg_{j,m}t_{ij,m}}$, the competing summands' sharp shell ratios are

$$
\begin{aligned}
\frac1n\log\frac{\|Q_{i1}e^{nc_2}X_2Q_{i1}\|}{a_{i1}}
&=H_{i1,m}-D^*_{i1,m}-J_m-r+o(1),\\
\frac1n\log\frac{\|Q_{i2}e^{nc_1}X_1Q_{i2}\|}{a_{i2}}
&=H_{i2,m}-D^*_{i2,m}+J_m+r+o(1).
\end{aligned}
\tag{59.3}
$$

The errors are uniform in blocks and bounded $r$. A strictly negative limiting exponent gives exponential suppression; a strictly positive one gives exponential growth of that compression norm. This is sharpness of the shell criterion. Growth of the shell norm alone does not establish failure of a null spectral law.

**lemma 59.1 (Separated common boundaries).** For $g,r,v>0$,

$$
0\le\Psi_g(r,v)\le g(r-v)^2.
\tag{59.4}
$$

Consequently, with $p=\max_i h_{i1}$ and $q=\max_i h_{i2}$,

$$
\begin{gathered}
b_{i,+}\ge h_{i1}-h_{i2},\qquad
b_{i,-}\le\Delta g_1(s_i-2v)^2-h_{i2}<h_{i1}-h_{i2},\\
b_{i,+}-b_{i,-}\ge4\Delta g_1v(s_i-v)>0,\qquad
-q\le b_-<b_+<p.
\end{gathered}
\tag{59.5}
$$

Proof. For the upper bound in (59.4) take an auxiliary finite spin with angles $0,v/\sqrt n$ and a coherent vector at $r/\sqrt n$, with $d=\lfloor\Delta n^2\rfloor$. Its $K$ distribution is binomial. The shell $|K-d\sin^2(r/\sqrt n)|\le n^{3/4}$ discards squared norm at most $2e^{-c\sqrt n}$ by the elementary binomial exponential-moment bound. Indeed the centered log moment is at most $Cdt\lambda^2$ for $|\lambda|\le1$; take $\lambda$ of order $n^{-1/4}$. Projection and normalization change the $K'$ expectation by $o(1)$ since $\|K'\|\le d$. The normalized expectation divided by $n$ tends to $\Delta(r-v)^2$. Scalar Jensen on the spectral distribution of $K'$ gives a Rayleigh lower bound $e^{-g\langle K'\rangle}$. Comparing with (58.5) proves (59.4). This auxiliary proof of a universal inequality changes no physical label.

Apply (59.4) at $r=s_i$ and $r=s_i-v$. Subtraction uses $s_i^2-(s_i-2v)^2=4v(s_i-v)>0$. Nonnegativity of the rates gives $b_-\ge-q$; $s_i>v$ gives strictly positive $\Psi_{g_2}(s_i,v)$, hence $b_+<p$. The finite boundaries are ordered eventually for every $d>0$: their differences factor as $d/n$ times one-copy quantities, whose products with $n$ have the strict limits just proved. When $d=0$ both boundaries are zero. $\square$

## 60. Uniform arbitrary-threshold law and exact sector coefficient

Fix any finite $A\ge0$ before choosing thresholds. The following is one common central projection, fixed throughout the window $|x_1-x_2|\le A$:

$$
F_m^+=\{J_m>b_{+,m}+A\},\quad
F_m^-=\{J_m<b_{-,m}-A\},\quad F_m=F_m^+\cup F_m^-.
\tag{60.1}
$$

It depends on the known four-state experiment, not the true label. Its pieces are disjoint eventually. Under null $i$ the limiting events are

$$
F_i^+=\{J_i>b_++A\},\quad F_i^-=\{J_i<b_--A\},\quad
F_i=F_i^+\cup F_i^-,\qquad J_i=W_{i2}-W_{i1}-h_{i2}+h_{i1}.
$$

Set $p_i^F=\Pr(F_i)$ and

$$
\Gamma_i^F(x_1,x_2)=\Pr(F_i^+,W_{i1}\le x_1)+\Pr(F_i^-,W_{i2}\le x_2).
\tag{60.2}
$$

**theorem 60.1 (Exact common-effect sector solution).** For the original two separate costs and the unnormalized sector risk

$$
\Pi_m^F(x_1,x_2)=
\inf_{\substack{0\le T\le I\\\operatorname{Tr}(\sigma_j^{\otimes m}T)\le e^{-mI-nx_j},\ j=1,2}}
\max_i\operatorname{Tr}\rho_i^{\otimes m}F_m(I-T),
$$

one has

$$
\sup_{|x_1-x_2|\le A}\left|\Pi_m^F(x_1,x_2)-\max_i\Gamma_i^F(x_1,x_2)\right|\longrightarrow0.
\tag{60.3}
$$

The common offset ranges over all of $\mathbb R$. At each pair one common projection satisfies both costs and attains the upper limit; the converse holds for arbitrary collective effects.

Proof. Keep $r=x_1-x_2$, $x=(x_1+x_2)/2$, $c=(r/2,-r/2)$ and $L=mI+nx$. On $F_m^+$ first discard the boundary slab $0<J_m-b_{+,m}-A\le\delta$. For null $i$ put $U=g_{1,m}(K_1-dt_{i1,m})$ and $Q=1_{\{|U|\le zn/2\}}$. The upper bound underlying (58.3), now with shell width $zn/(2g_{1,m})$, gives

$$
\frac{\|Qe^{nc_2}X_2Q\|}{a_{i1}}
\le\exp\!\left(n[H_{i1,m}-D^*_{i1,m}-J_m-r+|z_{i1,m}|z/(2g_{1,m})]\right)
\le e^{-n\delta/2}
$$

for sufficiently small fixed $z>0$, uniformly over blocks and $|r|\le A$. The exact saddles stay bounded and gaps stay bounded away from zero. On $F_m^-$ the analogous estimate uses endpoint 2 and $z_{i2,m}$, including negative saddles.

For $\Omega=(ae^{-U}+B)/2$, $B\ge0$, $Q=1_{\{|U|\le w/2\}}$, and $QBQ\le aQ$, the leakage bound (54.10) is

$$
\operatorname{Tr}\xi\,1_{\{|\log a-\log\Omega|>w\}}
\le16\operatorname{Tr}(\xi U^2)/w^2+6e^{-w/2}.
\tag{60.4}
$$

For precision, the lower spectral tail's squared overlap with $Q$ is at most $2e^{-w/2}$ from $\Omega\ge ae^{-w/2}Q/2$. For the upper tail, compress $\Omega\ge ae^w1_{\{\Omega>ae^w\}}$ and use $Q\Omega Q\le a(e^{w/2}+1)Q/2$ to obtain overlap at most $e^{-w/2}$. Split each tail times $\sqrt\xi$ through $Q$ and $I-Q$, and use $\operatorname{Tr}\xi(I-Q)\le4\operatorname{Tr}(\xi U^2)/w^2$. No ordering of spectral projections of different operators is used.

By (58.1) and $w=zn$, the actual score $(\log R_i-\log\Omega_{m,c,B}-mI)/n$ lies within $z$ of $Q_{i1,m}-c_1$ on the positive sector and $Q_{i2,m}-c_2$ on the negative sector, except for conditional null mass $O(1/(z^2n))+6e^{-zn/2}$. Average with the true weights $w_i(B)$; no block-count multiplier appears.

The discarded slabs have limiting upper mass $O(\delta)$ because $J_i$ is a nondegenerate Gaussian. Joint convergence (54.3), convergence of (59.1), and zero boundary masses give convergence of the endpoint sub-CDFs and their total masses. A finite threshold grid on a compact interval, monotonicity, and the converging tail masses give uniform convergence on the entire real threshold line. Each limiting threshold increment $z$ changes such a sub-CDF by at most $z/\sqrt{2\pi\Sigma_{jj}}$. Substitution of $x+c_j$ therefore preserves uniformity over all real $x$ and $|r|\le A$. Take $m\to\infty$, then $z\downarrow0$ at fixed $\delta$, then $\delta\downarrow0$. This proves the uniform weighted-mixture spectral sub-CDF limit (60.2) on all of $F_m$.

For the testing step use, on every retained block, the union over $i=1,2$ of

$$
1_{\{\log R_i(B)-\log\Omega_{m,c,B}\ge L+\log(4(m+1))\}}.
\tag{60.5}
$$

These projections commute: they are spectral projections of one matrix with scalar thresholds. The mixture cost of each branch is at most $e^{-L}/4$, using spin rank $d+1\le m+1$ and $\sum_Bv_BR_i\le1$. Their union costs at most $e^{-L}/2$. Since $e^{nc_j}\sigma_j^{\otimes m}\le2\Omega_{m,c}$, the common projection satisfies each original cost separately. Its rowwise rejection is at most its own branch sub-CDF.

Conversely, common central pinching preserves all costs and sector losses. For row $i$ let $P\le F_m$ be the blockwise projection onto $\log R_i-\log\Omega_{m,c,B}\le L-u$. On $P$, $\Omega_{m,c,B}\ge R_ie^{-L+u}P$ and $\rho_i|_B\le R_iI$, so the total compressed accepted null mass is at most $e^{-u}$. Split the accepted sector mass through $P$ and $F_m-P$ using Hilbert–Schmidt Cauchy–Schwarz. It is at most $\operatorname{Tr}\rho_i^{\otimes m}(F_m-P)+2e^{-u/2}+e^{-u}$. Thus, writing the actual weighted-mixture sector sub-CDF as $F_{i,m}^{c,F}$,

$$
\begin{aligned}
\max_iF_{i,m}^{c,F}(x-u/n)-2e^{-u/2}-e^{-u}
&\le\Pi_m^F(x+c_1,x+c_2)\\
&\le\max_iF_{i,m}^{c,F}(x+\log(4(m+1))/n).
\end{aligned}
$$

Take $1\ll u\ll n$ and use the uniform spectral limit. This proves (60.3). $\square$

For fixed $c=(c_1,c_2)$, $|c_1-c_2|\le A$, define the actual sector exponent

$$
H_m^F(c,\epsilon)=-\log
\min_{\substack{0\le T\le I\\\max_i\operatorname{Tr}\rho_i^{\otimes m}F_m(I-T)\le\epsilon}}
\max_j e^{nc_j}\operatorname{Tr}\sigma_j^{\otimes m}T.
$$

For $0<\epsilon<\max_i p_i^F$, its exact coefficient is the unique finite $y$ with

$$
\max_i\Gamma_i^F(y+c_1,y+c_2)=\epsilon,\qquad
H_m^F(c,\epsilon)=mI+ny+o(n).
\tag{60.6}
$$

A common component of $c$ merely translates $x$. The strict crossing used here follows from the Gaussian formula below. This is a sector coefficient, with unnormalized loss.

## 61. Gaussian evaluation, strict label activity and improvement of §55

Keep $\mu_i,v_D,s_0,b_i(t),f_i(t)$ from (54.11) and put

$$
t_i^+=b_++A+h_{i2}-h_{i1},\qquad t_i^-=b_--A+h_{i2}-h_{i1},\qquad
\nu_i=\mu_i-h_{i2}+h_{i1}.
$$

Conditioning on $W_{i2}-W_{i1}=t$ gives

$$
\begin{aligned}
\Gamma_i^F(x_1,x_2)
&=\int_{t_i^+}^{\infty}\Phi\!\left(\frac{x_1-b_i(t)}{s_0}\right)f_i(t)\,dt
+\int_{-\infty}^{t_i^-}\Phi\!\left(\frac{x_2-t-b_i(t)}{s_0}\right)f_i(t)\,dt,\\
p_i^F&=\Phi\!\left(\frac{b_--A-\nu_i}{\sqrt{v_D}}\right)
+1-\Phi\!\left(\frac{b_++A-\nu_i}{\sqrt{v_D}}\right).
\end{aligned}
\tag{61.1}
$$

Both tail integration masses are positive and $0<p_i^F<1$. Each threshold derivative is strictly positive, with integrable domination $f_i(t)/(\sqrt{2\pi}s_0)$. Along a common offset, the continuous strictly increasing maximum ranges from 0 to $\max_i p_i^F$, proving the unique crossing in (60.6). In particular its positive infinite-threshold limit is sector mass, rather than 1.

**proposition 61.1 (Both actual costs are strictly active).** With only actual alternative $j$, the common-two-null sector risk limit is $B_j^F(t)=\max_i\Pr(F_i,W_{ij}\le t)$. For every finite pair with $|x_1-x_2|\le A$,

$$
\max_i\Gamma_i^F(x_1,x_2)>\max\{B_1^F(x_1),B_2^F(x_2)\}.
\tag{61.2}
$$

Proof. The one-endpoint moment and common spectral-union argument prove the binary sector limit without any endpoint selection. By (59.5), $W_{i2}-W_{i1}>A$ on $F_i^+$ and $W_{i2}-W_{i1}<-A$ on $F_i^-$. Rowwise subtraction therefore gives precisely the positive events

$$
\begin{aligned}
\Gamma_i^F-\Pr(F_i,W_{i1}\le x_1)&=\Pr(F_i^-,W_{i2}\le x_2,W_{i1}>x_1)>0,\\
\Gamma_i^F-\Pr(F_i,W_{i2}\le x_2)&=\Pr(F_i^+,W_{i1}\le x_1,W_{i2}>x_2)>0.
\end{aligned}
$$

Each contains a nonempty open set, and $\Sigma>0$ gives positive Gaussian density. Choose a row maximizing the corresponding binary risk to obtain (61.2). The strict crossing then makes (60.6) strictly smaller than both binary sector coefficients after subtracting their respective offsets. No gap uniform in divergent thresholds is claimed. $\square$

For full loss, reject the complement of $F_m$ and use (60.5). The exact rowwise added loss is $1-\operatorname{Tr}\rho_i^{\otimes m}F_m$, so

$$
\limsup_m\Pi_m^{\rm full}(x_1,x_2)
\le U_{\rm opt}(x_1,x_2):=\max_i[1-p_i^F+\Gamma_i^F(x_1,x_2)].
\tag{61.3}
$$

This bound strictly improves the full upper bound in (55.3) at every finite pair in its original window. Indeed retain its $0\le A\le4\beta_0$ and $\eta>0$. The fixed tilt of §51 obeys

$$
\Delta[\zeta s_i^2-c_{g_2}(\zeta)v^2]>\kappa_0\ge64\beta_0.
$$

Optimization in (58.2) gives $b_+<p-64\beta_0$ and $b_-\ge-q$. The old limiting sectors $\{J_i>p+A+\eta\}$, $\{J_i<-q-A-\eta\}$ and $\{p-2\beta_0<J_i<p-\beta_0\}$ all lie in $F_i$, with the same endpoint selection. The additional band

$$
\mathcal H_i=\{p-3\beta_0<J_i<p-2\beta_0\}
$$

lies in $F_i^+$ outside the old sector and inside $(-q,p)$. Its mass is positive. With $U_{55}$ denoting exactly the first upper bound of (55.3), rowwise subtraction yields

$$
U_{\rm opt}(x_1,x_2)
\le U_{55}(x_1,x_2)-\min_i\Pr(\mathcal H_i,W_{i1}>x_1)<U_{55}(x_1,x_2).
\tag{61.4}
$$

Conditional on $J_i$, the first score has residual variance $s_0^2>0$, so both row gains are positive for finite $x_1$. Taking the minimum before the maximum proves the strict improvement for both nulls. This does not replace the binary phase boundary of §56 or remove either compound cost.

## 62. Size of the solved sector within the original analytic family

The result above holds at the original frozen parameters. The following comparison first takes each family's copy limit, then varies $a\downarrow0$ within the already constructed analytic family. It imposes no joint $a,m$ limit and does not retune a frozen experiment.

Keep $t,s,p,\gamma$ fixed and put

$$
L=K_G-K_R>0,\quad c_0=\frac{\sqrt\gamma}{\Delta|K_R|},\quad
S=c_0L,\quad T_0=c_0\tau,\quad A_0=c_0K_G,\quad B_0=c_0K_R,\quad u=g/2.
$$

The physical calibration and §38 give

$$
D_{\max}=\Delta|K_R|a+O(a^2),\quad A_i=A_0+O(a),\quad B_j=B_0+O(a),\quad
s_i=S+O(a),\quad v=T_0a+O(a^2),\quad g_1=g-a,\quad g_2=g+a+O(a^2).
$$

From (58.6), for fixed $r>0$ and nearby positive $g$,

$$
x=e^{g/2}[1-\sinh(g/2)v/r+O(v^2/r^2)],\qquad
\Psi_g(r,v)=gr^2-4rv\sinh(g/2)+O(v^2).
$$

Both rows therefore have the same leading boundary terms:

$$
\begin{aligned}
b_+&=\Delta[-2S^2+4ST_0\sinh u]a+O(a^2),\\
b_-&=\Delta[-2S^2-4ST_0\sinh u]a+O(a^2),\qquad
p,q\to\Delta gS^2>0.
\end{aligned}
\tag{62.1}
$$

For either original choice $\tau=(u\coth u-1)L/(\kappa J_*)$, $\kappa\in\{2,3\}$, define

$$
J_*=(\sinh u\cosh u-u)/2,\quad
R(u)=\frac{u\cosh u-\sinh u}{J_*},\quad
C=\Delta S^2[1-(2/\kappa)R(u)].
$$

One has $0<R(u)<1$: the numerator increases from zero; twice the denominator-minus-numerator is

$$
F(u)=(\cosh u+2)\sinh u-(2\cosh u+1)u,\quad
F(0)=0,\quad F'(u)=2\sinh u(\sinh u-u)>0.
$$

Thus $C>0$ and $b_+=-2Ca+O(a^2)<0$ for sufficiently small fixed family members. At $A=0$, the sector contains the entire band $|J_i|<Ca$. For an arbitrary already frozen member, central inclusion uses its exact $b_+$; the theorem does not assume this asymptotic sign at a specified finite $a$.

The complete offset (54.1), with $E_1=-\Delta a+O(a^2)$ and $E_2=\Delta a+O(a^2)$ from (56.5), yields

$$
\mathbb EJ_i=2\Delta(B_0^2-A_0^2)a+O(a^2),\qquad
\operatorname{Var}J_i=2Va^2+O(a^3).
$$

The row-2 common $M$ cancels. For $\nu_0=2\Delta(B_0^2-A_0^2)$,

$$
\Pr(|J_i|<Ca)\longrightarrow
\Phi\!\left(\frac{C-\nu_0}{\sqrt{2V}}\right)
-\Phi\!\left(\frac{-C-\nu_0}{\sqrt{2V}}\right)>0.
\tag{62.2}
$$

In contrast, the earlier $A=0$ tails and band adjacent to $p$ have mass tending to zero in this family, since their distances from zero stay positive and $\beta_0\le p/64$. This explains the physical fluctuation scale of the enlargement without changing the actual calibration.

## 63. Attribution, independent checks and the unresolved interior

The new input is the two-sided finite norm certificate (58.3), its exact saddle (58.6) and sharp physical shell exponent, the resulting boundaries (59.1)–(59.5), and the uniform exact sector solution (60.3) with its unnormalized coefficient and strict improvements. The physical inverse, common cut-reference calibration, complete entropy offsets, block CLT, reversible quantum reduction, binary phase switch, leakage estimate and spectral-testing reduction are inherited from §§23–28, 36–41 and 50–57. The reversible channel still retains the noncommuting spin carrier. The finite-spin proof of (59.4) is auxiliary and does not introduce freely chosen physical angles.

The authored source is the round-10 jacobi/proof.txt, 28,353 bytes, SHA-256 991da4a5854085397f3f54d4d7bb979f2f778f9d19e22456c253c488edd2f4f6. This appendix was independently checked against main 7f65599f032474631ce2be7d0be76cbc9612afd3 and Theory af0f748319efb0e7acfca23c447b906b0bf96233. The pinned manuscript has 3,468 lines, 319,954 bytes and SHA-256 c8c3efbb7fd0b089af941193fe87e80ea81932b2b19b2ac845e679d611c7c289. Main's physical-Petz-variation and operator-geometric-mean files are structural precedents, not a formal verification of this spin asymptotic.

The submitted deterministic checker and an independent native checker reproduce characteristic and saddle algebra, positive/negative/zero tilt finite tensor compression certificates, boundary separation, the complete-offset cancellation and original small-$a$ sign identities. Independent small-matrix and conditional-Gaussian computations supplement these exact identities. They are not numerical realizations of the physical Jacobi inverse, growing-spin evidence, Lean/kernel verification or official acceptance. No new external research or exhaustive literature-novelty claim is made by this audit.

For every fixed $A$, the remaining interval $b_--A\le J_i\le b_++A$ has strictly positive null mass

$$
\Phi\!\left(\frac{b_++A-\nu_i}{\sqrt{v_D}}\right)
-\Phi\!\left(\frac{b_--A-\nu_i}{\sqrt{v_D}}\right)>0.
$$

Its actual arithmetic-mixture spectrum and the unrestricted full critical coefficient remain unresolved. The lower norm certificate identifies failure of exponential domination by these shrinking shells, not necessity of the sector for any endpoint law. No equality with the continuum weighted-geometric envelope is assumed in the remaining strip. Full-loss consequences here are (61.3)–(61.4); the exact coefficient (60.6) is only for unnormalized sector loss.

## 追加锚（本行以下为增补区）

## 64. Sharp measured spin rates on the remaining central mass

Retain the actual transverse Jacobi experiment of §§36–40 and 51–63. The reference has zero onsite fields, inverse temperature 1, hopping $t>0$ except for $0<s<t$ on $(4,5)$; observation is on sites 1–2, retention starts at site 2, and the inverse chart has four onsite and two bond coordinates. Keep its positive-bond faithful analytic branch, $12t<1$, $(12t)^3<y^2$, complementary occupations, and original positive reference displacement. Freeze the original $a,\tau,k,b(a),\gamma$ and the finite $M$ satisfying both conditions of §39. No further smallness of this frozen $a$ is assumed below.

Both inputs and the reference delete the same physical bond $(N,N+1)$. Ordinary Petz recovery uses that cut reference: with $f(z)=(1+e^z)^{-1}$, $g_0(x)=\sqrt{x(1-x)}$, reference covariance $D$, input covariance $C_i$ and retained inclusion $E$, its covariance is

$$
D+T(C_i-D)T^*,\qquad T=g_0(D)E\,g_0(E^*DE)^{-1}E^*.
$$

For an observed covariance $K$, its Fock density remains $\det(I-K)\oplus[K-\det(K)I_2]\oplus\det K$. In particular, scalar-sector masses and determinants are retained. Use every sufficiently large even $N-4$, exactly the prescribed rounded $m=\operatorname{round}(\gamma^2/h_N^4)$, $n=\sqrt m$, $h=m^{-1/4}$, and the exact pinched centers $I+d_i/n$, $d_1=0,d_2=M$. The physical high angles satisfy

$$
\theta_i/h\longrightarrow A_i,\quad \phi_j/h\longrightarrow B_j,\qquad
B_1<B_2<\min_i A_i<0,\quad A_1\ne A_2,\quad 0<g_1<g<g_2 .
\tag{64.1}
$$

Write $\alpha=p_-^2,\beta=p_+^2,\Delta=\alpha-\beta>0$, $g=\log(\alpha/\beta)$, and let $\alpha_j,\beta_j,\Delta_j,g_j$ be the recovered limiting one-particle Fock masses, gaps and log gaps. Keep the complete offsets, not just their angular summands:

$$
\begin{aligned}
E_j&=\Delta_j(\beta/\beta_j-\alpha/\alpha_j),\\
L_{ij}&=\Delta g_j(A_i-B_j)^2+\Delta(g-g_j)A_i^2+E_jB_j^2,\qquad
D_{ij}=d_i+L_{ij}.
\end{aligned}
\tag{64.2}
$$

The particle-pattern/Schur block $B$, twice-spin $d=l-2r$, multiplicity $v_B$, top scalar factors $R_i,S_j$, excitation operators, weights $w_i(B)$, scores $Q_{ij,m}$, and central variable $J_m=\log(S_1/S_2)/n$ are precisely (54.2) and (58.1). Thus

$$
\begin{gathered}
\rho_i^{\otimes m}|_B=R_i e^{-g^\rho_{i,m}K^\rho_i}\otimes I_{v_B},
\quad \sigma_j^{\otimes m}|_B=S_j e^{-g_{j,m}K_j}\otimes I_{v_B},
\quad \sum_Bw_i(B)=1,\\
(Q_{i1,m},Q_{i2,m})\Longrightarrow Z+D_i,\quad
H_{ij,m}\longrightarrow h_{ij}=\Delta g_j(A_i-B_j)^2,\quad d/m\longrightarrow\Delta,\\
Q_{i2,m}-Q_{i1,m}=J_m+H_{i2,m}-H_{i1,m},\\
Z\sim N(0,\Sigma),\quad
\Sigma=V\begin{pmatrix}a^2&ka^3\\ka^3&k^2a^4+b(a)^2\end{pmatrix}>0,\quad V=p_+(1-p_+).
\end{gathered}
\tag{64.3}
$$

Use the actual boundaries $b_-<b_+$ of §59. Fix any $b_-<c_-<c_+<b_+$, put $C=[c_-,c_+]$, and define the common whole-block projection

$$
F_m^C=1_{\{J_m\in C\}},\quad
J_i=Z_2-Z_1+L_{i2}-L_{i1}-h_{i2}+h_{i1},\quad F_i^C=\{J_i\in C\}.
\tag{64.4}
$$

It commutes with all four tensor powers, is invariant under copy permutations, and is independent of the true label and of the budgets. Its limiting null mass $p_i^C=\Pr(F_i^C)$ is strictly positive in both rows. The interval $C$ is within the remaining equal-budget interval; it is kept fixed when unequal budgets are considered.

The result below evaluates two specified measurement restrictions on this mass. It does not evaluate the unrestricted arithmetic sum's spectrum there. As throughout §§54–63, the arithmetic alternative is a sum of two whole tensor powers.

## 65. A uniform local probability on the actual symmetric spin

Extend (58.2) continuously by

$$
\Psi_g(r,0)=gr^2,\qquad
\Psi_g(0,v)=(1-e^{-g})v^2,\qquad \Psi_g(0,0)=0.
\tag{65.1}
$$

**lemma 65.1 (Uniform local spin law, including boundary saddles).** Let $n\to\infty$, $M_n=\left(\begin{smallmatrix}a_n&w_n\\\overline w_n&b_n\end{smallmatrix}\right)>0$, $a_n\to\alpha$, $b_n\to\beta$, $\alpha>\beta>0$, $n|w_n|^2\to G\ge0$, and $d/n^2\to\delta>0$. In the normalized symmetric occupation basis set

$$
p_{n,d}(k)=\frac{\langle k|\operatorname{Sym}^d M_n|k\rangle}
{\operatorname{Tr}\operatorname{Sym}^d M_n},\quad 0\le k\le d.
$$

For every finite $K$,

$$
\sup_{0\le k\le Kn}
\left|-\frac1n\log p_{n,d}(k)-I_{\delta,G}(k/n)\right|\longrightarrow0,\qquad
I_{\delta,G}(\kappa)=\sup_{z<g}\left\{z\kappa-\frac{\delta G}{\Delta^2}c_g(z)\right\}.
\tag{65.2}
$$

Here integer $k\le d$ is understood. More precisely, for every $0<\delta_0<\delta_1<\infty$, the supremum of the same error over $\delta_0\le d/n^2\le\delta_1$ and $k\le Kn$ tends to zero when $\delta$ in the rate is replaced by $d/n^2$. Consequently the estimate applies to random blocks with $d/n^2\to\delta$ in probability. The rate is continuous for $\delta>0$ and $G,\kappa\ge0$, vanishes exactly at $\kappa=\delta G/\Delta^2$, and

$$
I_{\delta,0}(\kappa)=g\kappa,\qquad
I_{\delta,G}(0)=\frac{\delta G}{\alpha\Delta}.
\tag{65.3}
$$

Also $K_{\rm spin}/n\to\delta G/\Delta^2$ in probability under $p_{n,d}$.

*Proof.* Counting exchanges of $u$ high and low positions in a word of weight $k$ gives the exact normalized-basis identity

$$
\langle k|\operatorname{Sym}^d M|k\rangle
=\sum_{u=0}^{\min(k,d-k)}
\binom{d-k}{u}\binom{k}{u}a^{d-k-u}b^{k-u}|w|^{2u}.
\tag{65.4}
$$

There is no extra binomial normalization. If $\lambda_+>\lambda_-$ are the eigenvalues, the trace is $\lambda_+^d(1-q_n^{d+1})/(1-q_n)$, $q_n=\lambda_-/\lambda_+$. Its final factor has uniformly bounded logarithm. Uniformly for $d/n^2$ in a fixed positive compact interval, $k\le Kn$, and $u\le k$, eventually $k<d-k$ and

$$
\binom{d-k}{u}=\frac{d^u}{u!}\exp(O_K(1)),\quad
\lambda_+=a+\frac{|w|^2}{a-b}+O(|w|^4).
$$

The constants may depend on that interval. Keeping all moving diagonal values until after division by $n$, (65.4) gives

$$
\begin{aligned}
\log p_{n,d}(k)&=-n A_n-g_n k+
\log\sum_{u=0}^k\binom{k}{u}\frac{(n\mathcal L_n)^u}{u!}+O_K(1),\\
A_n&=\frac{d|w_n|^2}{n a_n(a_n-b_n)},\quad
g_n=\log(a_n/b_n),\quad
\mathcal L_n=\frac{d|w_n|^2}{n a_nb_n}.
\end{aligned}
\tag{65.5}
$$

In particular $A_n\to\delta G/(\alpha\Delta)$, $\mathcal L_n\to\mathcal L=\delta G/(\alpha\beta)$. The remainder uses $d|w_n|^4=O(1)$, so no convergence rate for $a_n,b_n$ has been imposed.

For $G>0$, factorial bounds and at most $Kn+1$ positive summands show uniformly that the logarithm of the sum divided by $n$ tends to the maximum over $0\le y\le\kappa$ of

$$
\mathcal H(\kappa,y)=\kappa\log\kappa-(\kappa-y)\log(\kappa-y)
-2y\log y+y\log\mathcal L+y.
\tag{65.6}
$$

Use $0\log0=0$. The factorial errors are $O_K(\log(n+1)/n)$; uniform continuity on the compact triangular domain justifies rounding a maximizer to the nearest permissible integer. For $\kappa>0$ its unique maximizer solves $y^2=\mathcal L(\kappa-y)$. The unique finite $z<g$ with $\kappa=\delta Gc_g'(z)/\Delta^2$ then satisfies

$$
y=\kappa(1-e^{z-g}),\quad
\mathcal H=g\kappa-z\kappa+y,\quad
y-\frac{\delta G}{\alpha\Delta}=\frac{\delta G}{\Delta^2}c_g(z).
$$

These identities prove (65.2) for positive $\kappa,G$. At $\kappa=0,G>0$ the supremum has the boundary saddle $z\to-\infty$, rather than a finite saddle. Formula (65.5) at $k=0$ proves (65.3), and uniform continuity of (65.6) includes the endpoint.

For $G=0$, positivity and $\binom{k}{u}\le k^u/u!$ yield

$$
1\le\sum_{u=0}^k\binom{k}{u}\frac{(n\mathcal L_n)^u}{u!}
\le \sum_{u\ge0}\frac{(kn\mathcal L_n)^u}{(u!)^2}
\le e^{2\sqrt{kn\mathcal L_n}}.
$$

The last inequality follows from $\binom{2u}{u}\le4^u$. Its logarithm divided by $n$ tends uniformly to zero. This proves the entire zero-coherence boundary, even if the coherence is identically zero or approaches zero arbitrarily rapidly. The same bound gives continuity as $G\downarrow0$. Strict convexity of $c_g$, $c_g'(0)=1$, and its derivative range $(0,\infty)$ identify the zero set and nonnegativity. For $G=0,\kappa>0$ the maximizing boundary is $z\uparrow g$.

Finally the exact conditional generating function is

$$
\mathbb E(e^{zK_{\rm spin}})
=\frac{\operatorname{Tr}\operatorname{Sym}^d(e^{zP/2}M_ne^{zP/2})}
{\operatorname{Tr}\operatorname{Sym}^d M_n},\qquad P=\operatorname{diag}(0,1).
$$

Expansion of its top eigenvalue, for each fixed $z<g$, gives log moment divided by $n$ tending to $\delta Gc_g(z)/\Delta^2$. Small opposite tilts around zero prove concentration at its derivative $\delta G/\Delta^2$, also when $G=0$. All estimates above are uniform for $d/n^2$ in a positive compact interval. Equivalently, any supposed failure of uniformity near a limiting $\delta$ would select a deterministic sequence contradicting the proof. Restricting random blocks to such an interval and then using $d/n^2\to\delta$ proves the random-block assertion. $\square$

For the physical blocks put

$$
r_j=\frac{\sinh(g_j/2)}{\sinh(g/2)},\quad
G_{Ri}=\Delta^2(A_i-\lambda)^2,\quad
G_{Sj}=\Delta^2r_j^2(B_j-\lambda)^2.
\tag{65.7}
$$

The sharp additional rate will be

$$
\mathcal R_{ij}(\lambda)
=I_{\Delta,G_{Sj}}(G_{Ri}/\Delta)
=\Delta\Psi_g(|A_i-\lambda|,r_j|B_j-\lambda|).
\tag{65.8}
$$

The gap in this formula is the null limiting gap $g$; it is not the competing alternative's gap in §59.

## 66. One common measurement and its joint fluctuations

Fix a real $\lambda$ before the copy limit. The coarse measurement $\mathsf C_\lambda$ is the repeated orbital occupation PVM rotated by $h\lambda$, retaining the vacuum and double sectors. The fine measurement $\mathsf D_\lambda$ is the common PVM measuring the particle pattern, Schur label, and low-orbital excitation $K$ on $\operatorname{Sym}^d(\mathbb C^2)$ in the same rotated basis, with multiplicity unresolved. It determines the coarse four counts, since the number of low singles is $r+K$. It need not determine the entire coarse occupation word.

For pair $i,j$, let $F_{ij,m}$ be the positive diagonal matrix whose entries are square roots of actual coarse null-to-alternative probability ratios, and set $\tau_{ij,m}=F_{ij,m}\sigma_jF_{ij,m}$. This has trace one and exactly the null's coarse diagonal, including its two scalar-sector masses. The tensor $F_{ij,m}^{\otimes m}$ is scalar on each fine outcome. Thus for the exact coarse score $S_{ij,m}$ and every fine outcome $y$,

$$
p_{\sigma_j^{\otimes m}}(y)=e^{-S_{ij,m}(y)}p_{\tau_{ij,m}^{\otimes m}}(y).
\tag{66.1}
$$

This is a change of measure, with no alteration of a physical alternative. In the measured basis the squared coherences divided by $h^2$ tend to (65.7): diagonal congruence multiplies the alternative coherence by $\sqrt{\alpha\beta/(\alpha_j\beta_j)}$, and this factor times $\Delta_j/\Delta$ is $r_j$.

**lemma 66.1 (Joint block and coarse law).** Under original null $i$, jointly for both columns and the common central variable,

$$
\left(\left(\frac{S_{ij,m}-mI}{n}\right)_{j=1}^2,J_m\right)
\Longrightarrow ((Z_j+d_i+f_{ij}(\lambda))_{j=1}^2,J_i),
\quad
f_{ij}(\lambda)=\Delta(g-g_j)(2A_i\lambda-\lambda^2)+E_j(2B_j\lambda-\lambda^2).
\tag{66.2}
$$

The joint law on the left is that of the compatible count and block projections. Its count marginal is the actual repeated-measurement count law.

*Proof.* An explicit classical coupling avoids identifying two incompatible spin excitations as simultaneous observables. First measure $B$ and the null eigenbasis excitation $k_i$. Given $B$, $k_i$ is truncated geometric, with uniformly bounded moments. The four eigenoccupation counts

$$
N_0,\quad N_H=l-r-k_i,\quad N_L=r+k_i,\quad N_2
$$

have the actual multinomial eigenvalue-list marginal. Next draw $K$ by the transition kernel given by squared overlaps between the $k_i$ and rotated $K$ bases on the spin carrier. The resulting $(B,K)$ marginal is exactly the physical fine measurement under the null. This construction asserts a coupling, not a joint quantum measurement of $k_i,K$.

For $t=\sin^2(\theta_i-h\lambda)=O(1/n)$, the spin entries used in §40 give

$$
\mathbb E[(K-dt)^2\mid B]\le C(1+dt),\quad
\mathbb E[K\mid B]=dt+(1-2t)\mathbb E[k_i\mid B].
\tag{66.3}
$$

Also $d=m\Delta_{i,m}+O_{\Pr}(n)$, with the corresponding second-moment bound, since $d-2k_i=N_H-N_L$. Therefore
$K-\mathbb EK=O_{L^2}(\sqrt n)$, and $k_i=O_{L^2}(1)$.

Let $A_{ij,m}$ be the aligned eigenvalue-list log likelihood evaluated on $N_0,N_H,N_L,N_2$. The coarse score is a linear function of the same scalar counts and of $l-r-K,r+K$. Its four log coefficients differ from the aligned coefficients by $O(h^2)=O(1/n)$, uniformly on the faithful collar, because diagonal/eigenvalue differences are quadratic in the measured coherence. Replacing $k_i$ by $K$ gives one additional bounded coefficient times $K-k_i$. Centering both expressions, the coefficient differences contribute $O_{L^2}(1)$ and the latter replacement contributes $O_{L^2}(\sqrt n)$. Hence

$$
\frac{S_{ij,m}-\mathbb E_iS_{ij,m}-(A_{ij,m}-\mathbb E_iA_{ij,m})}{n}
\longrightarrow0
\quad\hbox{in probability, simultaneously for }j=1,2.
\tag{66.4}
$$

The inherited block calculation in §40 gives
$Q_{ij,m}-n(U_{ij}-I)-(A_{ij,m}-\mathbb E_iA_{ij,m})/n=o_{\Pr}(1)$:
its remainder is $(d-m\Delta_{i,m})g_{j,m}t_{ij,m}/n$ and a bounded geometric-excitation term divided by $n$. Thus (66.4) identifies the same centered $Z$ jointly with the block variable $J_m$, using (64.3).

Lastly $\mathbb E_iS_{ij,m}=m\mu^{\mathsf C_\lambda}_{ij,m}$. Taylor expansion of the scalar relative entropy at the actual four diagonal probabilities is precisely (134); it includes the determinant and scalar-sector contributions and yields $n(\mu^{\mathsf C_\lambda}_{ij,m}-I)\to d_i+f_{ij}(\lambda)$. This proves (66.2). $\square$

The same proof for a complex transverse coordinate $h(\lambda+i\eta)+o(h)$, with $\lambda,\eta$ finite, gives the coarse shifts

$$
a^{\rm complex}_{ij}=d_i+f_{ij}(\lambda)-C_j\eta^2,\qquad
C_j=\Delta(g-g_j)+E_j>0 .
\tag{66.5}
$$

Only the real component contributes linearly, and the quadratic term uses $\lambda^2+\eta^2$. Positivity is the strict perspective Jensen gap (136), since $g_j\ne g$. The coupling uses $t=h^2((A_i-\lambda)^2+\eta^2)+o(h^2)$; all its estimates persist.

## 67. Exact fine likelihood shifts

**theorem 67.1 (Sharp spin-refined likelihood law).** Let $\ell_{ij,m}$ be the exact log likelihood of the physical fine outcome under null $i$ against alternative $j$. Under null $i$,

$$
\left(\left(\frac{\ell_{ij,m}-mI}{n}\right)_{j=1}^2,J_m\right)
\Longrightarrow ((Z_j+d_i+f_{ij}(\lambda)+\mathcal R_{ij}(\lambda))_{j=1}^2,J_i).
\tag{67.1}
$$

The additional shifts (65.8) include zero coherence and boundary saddles.

*Proof.* It is necessary to keep the block marginal, not just conditional spin probabilities. For null $\rho_i$ and its pairwise tilted density $\tau_{ij,m}$, the scalar masses agree exactly and the one-particle diagonals agree exactly. Their ordered one-particle eigenvalues differ by $O(1/n)$. Let $u_m,v_m$ be their complete ordered four-mass lists. These are faithful probability vectors, differ by $O(1/n)$, and have the same scalar entries and the same sum of single entries. Taylor expansion gives $D(u_m\|v_m)=O(1/n^2)$; the linear term cancels because their total masses agree.

In the eigenbasis coupling of §66, the block-marginal log ratio is

$$
\log\frac{p_{\rho_i}(B)}{p_{\tau_{ij,m}}(B)}
=\sum_s N_s\log(u_{m,s}/v_{m,s})+O_{\Pr}(1).
\tag{67.2}
$$

Indeed the exact top counts in a block are $l-r,r$, rather than $N_H,N_L$; their difference is $k_i=O_{\Pr}(1)$. The geometric character factors have bounded logarithms for every $d$, and multiplicities cancel. The right side of (67.2) is $mD(u_m\|v_m)+O_{\Pr}(n)O(1/n)+O_{\Pr}(1)=O_{\Pr}(1)$. In particular its ratio to $n$ tends to zero. This argument retains all scalar, determinant and multiplicity factors.

Under the null, Lemma 65.1 and $d/m\to\Delta$ give $K/n\to G_{Ri}/\Delta$. Restrict $d/m$ to a positive compact interval and $K/n$ to a fixed compact interval of probability tending to one. The uniform local law then gives

$$
\frac1n\log p_{\rho_i}(K\mid B)\to0,\qquad
\frac1n\log p_{\tau_{ij,m}}(K\mid B)\to-\mathcal R_{ij}(\lambda)
$$

in null probability. Use (67.2), the exact tilt identity (66.1), and Lemma 66.1. There are only two columns, so all probability estimates hold simultaneously. This proves (67.1). $\square$

The rate is a local probability rate, rather than merely a small-tilt lower bound: conditional on any $d/m\to\Delta$, summing the uniform estimate over an excitation interval gives its infimum rate; nearest-integer lower bounds give the reverse inequality, including a one-sided interval at zero. Shrinking a neighborhood of $G_{Ri}/\Delta$ yields exactly (65.8). This sharpness concerns the conditional spin probability and the named measurement.

As a boundary consistency check,

$$
\mathcal R_{ij}(B_j)=\Delta g(A_i-B_j)^2=L_{ij}-f_{ij}(B_j).
\tag{67.3}
$$

The fine measurement at this axis therefore recovers the full binary Umegaki offset in column $j$, for both rows. Omitting the finite thermal boundary rate $\Psi_g(r,0)=gr^2$ would invalidate this identity.

## 68. Exact two-cost laws for the two measurement restrictions

For shifts $a=(a_{ij})$, put

$$
\mathcal G_i^C(x_1,x_2;a)=
\Pr\{J_i\in C,\ \min_j(Z_j+a_{ij}-x_j)\le0\}.
\tag{68.1}
$$

Use $a^{\mathsf C_\lambda}_{ij}=d_i+f_{ij}(\lambda)$ and
$a^{\mathsf D_\lambda}_{ij}=d_i+f_{ij}(\lambda)+\mathcal R_{ij}(\lambda)$.
For either measurement $\mathsf M$, allow every randomized postprocessing of its outcomes; for the coarse measurement allow the entire word. Define

$$
\Pi_m^{C,\mathsf M}(x_1,x_2)=
\inf_{\substack{T\text{ a postprocessing of }\mathsf M\\
\operatorname{Tr}\sigma_j^{\otimes m}T\le e^{-mI-nx_j},\ j=1,2}}
\max_i\operatorname{Tr}\rho_i^{\otimes m}F_m^C(I-T).
\tag{68.2}
$$

All losses are unnormalized.

**theorem 68.1 (Uniform measured sector solution and exact coefficient).** For every fixed finite $A\ge0$, and for $\mathsf M=\mathsf C_\lambda,\mathsf D_\lambda$,

$$
\sup_{|x_1-x_2|\le A}
\left|\Pi_m^{C,\mathsf M}(x_1,x_2)-\max_i\mathcal G_i^C(x_1,x_2;a^{\mathsf M})\right|
\longrightarrow0 .
\tag{68.3}
$$

The common offset ranges over all real numbers. The same result holds for a specified original null row alone, with both original costs, and for $F_m^C=I$ with the sector restriction omitted.

*Proof.* In the fine PVM accept the union of the two null branches, branch $i$ requiring

$$
\ell_{ij,m}\ge mI+nx_j+\log2\quad\text{for both }j.
\tag{68.4}
$$

Exact change of measure bounds the cost of each branch by $e^{-mI-nx_j}/2$ under each actual alternative separately. The union is one common projection satisfying both costs. Its row $i$ rejection on $F_m^C$ is bounded by that row's own bad-score event. Intersecting the union with $F_m^C$ is also permitted in the fine PVM and leaves its sector rejection unchanged.

For a feasible randomized fine rule, any $z>0$ and either $j$, accepted null mass where $\ell_{ij,m}\le mI+n(x_j-z)$ is at most $e^{-nz}$. Thus its sector loss is at least the corresponding union bad-score probability intersected with $F_m^C$, minus $2e^{-nz}$. This gives the fine converse for all postprocessings.

For coarse rules the upper construction uses $S_{ij,m}$ in (68.4), without measuring or intersecting with $F_m^C$. For the converse average any coarse rule over the copy permutations. All four powers and $F_m^C$ are invariant, so both costs and both sector losses are unchanged. The averaged diagonal effect is a function of the four total coarse counts. Such count projections commute with the pattern/Schur projections: on a pattern they are functions of the total orbital excitation, while the spin label is a Casimir label. They therefore commute with $F_m^C$. The product of $F_m^C$, a low-score count projection and the averaged effect is positive and is bounded above by the product without $F_m^C$. Its null trace is at most $e^{-nz}$ by the actual coarse alternative cost and ordinary coarse likelihood identity. Summing over the two scores proves the same converse. This step uses permutation averaging, not an assumption that the coarse experiment can observe $F_m^C$.

Apply (66.2), (67.1), and zero Gaussian boundary masses to the upper and lower sandwiches. Uniformity can be seen explicitly. Put

$$
\nu_i=L_{i2}-L_{i1}-h_{i2}+h_{i1},\quad
v_D=\Sigma_{11}+\Sigma_{22}-2\Sigma_{12}>0,\quad
s_0^2=\det\Sigma/v_D>0,\quad \zeta_D=(\Sigma_{12}-\Sigma_{11})/v_D.
$$

Conditional on $J_i=t$, $Z_1$ is Gaussian with mean $\zeta_D(t-\nu_i)$, variance $s_0^2$, and $Z_2=Z_1+t-\nu_i$. If $\varphi_i$ is the $N(\nu_i,v_D)$ density, then

$$
\mathcal G_i^C(x;a)=
\int_{c_-}^{c_+}
\Phi\!\left(
\frac{\max\{x_1-a_{i1},\,x_2-a_{i2}-t+\nu_i\}-\zeta_D(t-\nu_i)}{s_0}
\right)\varphi_i(t)\,dt .
\tag{68.5}
$$

It is continuous and has a uniform bound on threshold increments by a constant times their size. A compact grid, monotonicity, and convergence of the sector masses prove uniform convergence for bounded relative budgets and all common offsets: outside a sufficiently large common-offset interval the probabilities are uniformly close to 0 or $p_i^C$. First let $m\to\infty$ at fixed $z$, then $z\downarrow0$. This proves (68.3). The same construction and converse with one branch prove the rowwise version; putting $F=I$ proves the full-loss version. $\square$

For fixed $c=(c_1,c_2)$ define $H_m^{C,\mathsf M}(c,\epsilon)$ as minus the logarithm of the minimum of
$\max_j e^{nc_j}\operatorname{Tr}\sigma_j^{\otimes m}T$, over the named postprocessings with maximum sector loss at most $\epsilon$. For $0<\epsilon<\max_i p_i^C$, (68.5) shows that $y\mapsto\max_i\mathcal G_i^C(y+c_1,y+c_2;a^{\mathsf M})$ is continuous and strictly increasing from 0 to $\max_i p_i^C$. Bracketing its unique $\epsilon$ crossing gives

$$
H_m^{C,\mathsf M}(c,\epsilon)=mI+ny+o(n),\qquad
\max_i\mathcal G_i^C(y+c_1,y+c_2;a^{\mathsf M})=\epsilon .
\tag{68.6}
$$

This exact coefficient is for the specified measurement. If $\Pi_m^{C,\mathrm q}$ denotes the original sector optimum over all collective effects, the consequence is only

$$
\limsup_m\Pi_m^{C,\mathrm q}(x_1,x_2)
\le\max_i\mathcal G_i^C(x_1,x_2;a^{\mathsf D_\lambda}).
\tag{68.7}
$$

The infimum over fixed real $\lambda$ of these upper bounds is also valid. Rejecting the complement of $F_m^C$ gives the full-loss bound
$\limsup_m\Pi_m^{\mathrm{full}}\le\max_i[1-p_i^C+\mathcal G_i^C(x;a^{\mathsf D_\lambda})]$.
Alternatively the $F=I$ version gives its own achievable full-loss bound. None is asserted to equal the unrestricted optimum.

## 69. Generic axes and a strict central minimax improvement

**proposition 69.1 (Strict minimax gain outside a finite set).** Define

$$
\mathcal E=\left\{
\frac{A_i-r_jB_j}{1-r_j},\quad
\frac{A_i+r_jB_j}{1+r_j}: i,j\in\{1,2\}\right\}.
\tag{69.1}
$$

Here $0<r_1<1<r_2$, so every denominator is nonzero. For any real $\lambda\notin\mathcal E$, and every finite threshold pair,

$$
\max_i\mathcal G_i^C(x;a^{\mathsf D_\lambda})
<\max_i\mathcal G_i^C(x;a^{\mathsf C_\lambda}).
\tag{69.2}
$$

Consequently the limsup of the original unrestricted sector risk is strictly smaller than the limiting coarse sector risk at that pair.

*Proof.* The zero set of $\Psi_g$ is precisely $r=v$, including its boundary values. Thus (69.1) is exactly the possible zero-gain set for any pair, and outside it all four $\mathcal R_{ij}$ are positive. In row $i$, each coordinate of the fine score exceeds the corresponding coarse coordinate by at least $\min_j\mathcal R_{ij}>0$. Conditional on any interior subinterval of $C$, the common Gaussian residual has variance $s_0^2>0$; there is a positive interval of residual values removed from the rejection event. Each row's risk therefore decreases strictly. Choosing a row attaining the fine maximum proves (69.2); equivalently subtract the minimum of the two strictly positive row gaps before taking the maximum. Now use (68.3) and (68.7). $\square$

## 70. Exceptional real axes and genuinely two-cost row problems

The next statement excludes a pinching preserving all the original rowwise two-cost sector problems, including exceptional axes. It does not infer a gap for the maximum over rows from a gap in just one row.

**theorem 70.1 (Rowwise obstruction at every real axis).** For every real $\lambda$ there is an original row $i$ and an explicitly specified finite relative budget $r=x_1-x_2$ such that, at every finite common offset $x=(x_1+x_2)/2$,

$$
\mathcal G_i^C(x_1,x_2;a^{\mathsf D_\lambda})
<\mathcal G_i^C(x_1,x_2;a^{\mathsf C_\lambda}).
\tag{70.1}
$$

Deleting either actual alternative constraint strictly decreases this row's fine-measurement limiting sector risk. The unrestricted original rowwise sector risk has limsup at most the left side of (70.1).

*Proof.* At least one row has a positive gain in some column at every $\lambda$. To see this without further shrinking the physical $a$, a row with both gains zero would require

$$
|A_i-\lambda|=r_1|B_1-\lambda|=r_2|B_2-\lambda|.
\tag{70.2}
$$

Equality of the last two expressions permits just

$$
\lambda_{\rm in}=\frac{r_1B_1+r_2B_2}{r_1+r_2}\in(B_1,B_2),
\qquad
\lambda_{\rm out}=\frac{r_2B_2-r_1B_1}{r_2-r_1}>B_2 .
$$

At $\lambda_{\rm in}$, the minus choice of $A_i=\lambda\pm r_1|B_1-\lambda|$ is below $B_2$, leaving at most one choice above $B_2$. At $\lambda_{\rm out}$, the minus choice is

$$
B_1+\frac{r_2(1-r_1)}{r_2-r_1}(B_2-B_1)<B_2,
$$

because $0<r_1<1<r_2$. Again at most one $A_i>B_2$ is possible. The distinct $A_1,A_2>B_2$ cannot both solve (70.2) at the same $\lambda$. Choose a row with $\max_j\mathcal R_{ij}>0$.

Put $t_0=(c_-+c_+)/2$, $a_j=a^{\mathsf D_\lambda}_{ij}$, and choose

$$
r=\nu_i-a_2+a_1-t_0,\qquad
x_1=x+r/2,\quad x_2=x-r/2 .
\tag{70.3}
$$

All constants are finite and depend only on the proposed axis, known experiment, and chosen sector. The difference of the two budget-subtracted fine scores is exactly

$$
(Z_2+a_2-x_2)-(Z_1+a_1-x_1)=J_i-t_0.
\tag{70.4}
$$

Thus coordinate 2 is uniquely smaller on $c_-<J_i<t_0$, and coordinate 1 is uniquely smaller on $t_0<J_i<c_+$. Both slices have positive mass. On either slice the conditional common Gaussian residual has a positive density on the whole real line. At every finite $x$, the event where the uniquely smaller coordinate is at most zero while the other exceeds zero consequently has positive probability. By the one-column version of Theorem 68.1, deleting either constraint strictly reduces the limiting risk of this fine row problem. This is operational activity in the limiting measured sector problem, not a claim of exact finite-copy saturation.

Choose a column $j$ with $\mathcal R_{ij}>0$ and a closed subinterval of the slice on which its fine coordinate is smaller. On this subinterval the fine minimum exceeds the coarse minimum by at least $\mathcal R_{ij}$: the coarse $j$ coordinate is the fine $j$ coordinate minus that amount, and the coarse minimum is no larger. A positive interval of common Gaussian residual values is therefore removed from rejection. This proves (70.1) for every finite common offset. The rowwise parts of (68.3) and (68.7) give the assertion about the original quantum row problem. $\square$

For a single-row test, its branch alone in (68.4) suffices. If both original null branches are kept, their union remains one common projection and obeys both actual costs, with the rowwise bounds of Theorem 68.1. This feasibility does not imply that the improved row controls the two-null maximum at an exceptional axis. In particular, Theorem 70.1 excludes one budget-independent pinching preserving the entire family of original rowwise two-cost problems; Proposition 69.1 is the separate generic-axis minimax statement. The argument uses only (64.1), not the additional rowwise root-separation smallness used in §45.

## 71. Complex axes, moving bases and a positive rate obstruction

**proposition 71.1 (Complex-axis obstruction).** For any finite complex rescaled transverse coordinate $\lambda+i\eta$ with $\eta\ne0$, compare its repeated coarse measurement with the real fine measurement $\mathsf D_\lambda$. At every finite threshold pair the latter has strictly smaller limiting central minimax risk. There are also original rowwise problems with both fine costs strictly active.

*Proof.* By (66.5), the improvement in coordinate $i,j$ is

$$
C_j\eta^2+\mathcal R_{ij}(\lambda)>0.
\tag{71.1}
$$

The conditional-Gaussian argument of Proposition 69.1 applies in both rows. For activity choose either row and the relative budget (70.3) for the real fine scores; both slices in (70.4) again have positive mass. This gives strict improvement over the complex coarse row experiment too. When $\eta=0$, Theorem 70.1 applies. $\square$

**proposition 71.2 (No budget-independent moving orbital basis is universal).** Consider any sequence of one-copy orbital PVMs, keeping vacuum and double sectors, chosen independently of the budgets and the original row to be tested. This sequence cannot preserve all the original rowwise two-cost sector laws on $F_m^C$. This statement concerns orbital pinchings, not arbitrary channels mixing particle sectors.

*Proof.* Swapping the two orbital names does not change a PVM. For a normalized high orbital write $r_m,s_m$ for its squared original high and low coordinates, $r_m+s_m=1$. The two one-particle projectors have total mixing
$\mathscr E_m=2r_ms_m$. After swapping, take $r_m\ge1/2$.

For each pair the perspective expansion (139), specialized to the two projectors, gives fixed positive $c$ and finite $C_1,C_2$, uniform for all phases and all large $m$,

$$
\mu_{ij,m}^{\rm PVM}-\mu_{ij,m}^{\rm original}
\le -c\mathscr E_m+C_1h\sqrt{\mathscr E_m}+C_2h^2\mathscr E_m.
\tag{71.2}
$$

Indeed the limiting likelihood-ratio separation gives the uniform lower bound $J_m(r)\ge c' r(1-r)$ for the Jensen loss, the coherence term is bounded by $C'h\sqrt{\mathscr E_m}$, and the Hessian remainder is $O(h^2\mathscr E_m)$. Faithfulness makes these constants uniform. There are only four pairs, so a common positive lower constant is available.

If $\mathscr E_m/h^2$ is unbounded, take a subsequence along which it tends to infinity. Dividing (71.2) by $h^2=1/n$ shows that all four normalized measured entropy offsets tend to minus infinity. Every one-copy log likelihood is uniformly bounded by faithfulness; its centered $m$-copy sum divided by $n$ is therefore tight. At each fixed finite threshold pair each low-score event has null probability tending to one.

Permutation averaging, as in Theorem 68.1, makes any coarse rule a function of counts commuting with $F_m^C$, even for these moving bases. The same change-of-measure converse bounds accepted sector mass on a low-score set by $e^{-nz}$. The complementary high-score set has total null probability tending to zero. Hence the rowwise optimum tends to $p_i^C$ for every finite pair on this subsequence; the two-null optimum tends to $\max_i p_i^C$. In contrast, the fixed real fine measurement at $\lambda=0$ has limiting row risks strictly between 0 and $p_i^C$ by (68.5) at every finite pair. This gives an obstruction with fixed budgets.

Otherwise, pass to a subsequence with $\mathscr E_m=O(h^2)$. The phase-adjusted high vector then has complex transverse coordinate $h(\lambda_m+i\eta_m)$ with bounded $\lambda_m,\eta_m$. Select a further subsequence with a finite limit $\lambda+i\eta$. Taylor expansion and the coupling in Lemma 66.1 give (66.5) at that limit; the error $o(h)$ in the orbital coordinate changes the normalized offsets by $o(1)$. If $\eta\ne0$, Proposition 71.1 supplies fixed obstructing budgets. If $\eta=0$, use Theorem 70.1 and its fixed row and relative budget. The real fine comparison remains fixed at the limiting $\lambda$.

Preserving every fixed rowwise two-cost law along the full even-cut sequence would imply preservation on these subsequences. Each case contradicts that requirement. No oscillating-basis limit or budget choice varying with $m$ has been assumed. $\square$

**proposition 71.3 (A positive obstruction for the excitation rates).** For the fixed physical experiment,

$$
\delta_*=\min_{\lambda\in\mathbb R}\max_{i,j}\mathcal R_{ij}(\lambda)>0.
\tag{71.3}
$$

*Proof.* Lemma 65.1 gives continuity, and the algebra in Theorem 70.1 excludes simultaneous vanishing of all four rates. Homogeneity of $\Psi_g$ and its continuous boundary values give, for every pair,

$$
\frac{\mathcal R_{ij}(\lambda)}{\lambda^2}
\longrightarrow\Delta\Psi_g(1,r_j)>0
\quad (|\lambda|\to\infty),
$$

since $r_j\ne1$. The maximum is coercive and continuous, so its minimum is attained and positive. $\square$

The number $\delta_*$ describes conditional excitation rates. It is not identified with an unrestricted quantum coefficient gap, and it does not imply a risk gap uniform in divergent thresholds.

## 72. Provenance, verification and the remaining operator problem

The physical inverse, cut-reference Petz formula, signed angle limits, complete offsets, block decomposition and joint block CLT are inherited from §§36–40 and 51–63. Section 46 already proves that a spin refinement can help, and §§58–63 already evaluate $\Psi$ as a sharp shell compression rate and solve their endpoint sector. The additional results here are the uniform local spin probability including its boundary values, the exact two-coordinate fine likelihood shifts, their measured two-cost laws on common positive central mass, and the quantified obstruction to a budget-independent orbital pinching.

This continuation was independently audited against the exact Theory revision 09b168735ba5bf4c8f1acea50b08c367085ae315 and main revision 755641e71d26e6cc41c27e9bf8f10359c2656fb0, using local object reads with GIT_NO_LAZY_FETCH=1 and GIT_OPTIONAL_LOCKS=0. The Theory source has 343,604 bytes and SHA-256 3f9ef3df5956d2a0e6cc029f83ce651f66fbecf32320d2e0504d1188570898e8. Main's GeometricMeanOrder, SpectralTestLeakage and EndpointMomentTruncation sources were checked as structural precedents: respectively they concern base-first operator means, finite Kraus spectral leakage, and the first omitted Jacobi moment. They do not prove the local spin law or evaluate this arithmetic sum. Main's pinned manifest selects Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679 and Lean v4.35.0; no build or kernel claim is made.

The submitted round-13 jacobi/proof.txt is the authored source. The independent audit supplies explicit repairs to its joint-law coupling, random-block uniformity, boundary-saddle wording and moving-basis converse. The accompanying exact finite checker verifies normalized symmetric-basis diagonal entries directly against tensor words, trace-character generating identities, rational saddle identities and exceptional-axis algebra. Those checks supplement the analytic arguments; they do not instantiate the Jacobi inverse, prove asymptotic quantifiers by computation, or claim official acceptance. No new external research or exhaustive novelty claim is made by this audit.

The remaining central interval still has its original positive null mass. Its arithmetic-mixture operator spectral sub-CDF, equality or strict separation from the continuum weighted-geometric envelope, and the unrestricted full compound coefficient remain unresolved here. Both-cost activity in Theorem 70.1 belongs to its specified measured row problem and does not by itself prove activity of the unrestricted sector optimum. At exceptional real axes no strict maximum-over-rows gap is asserted. Allowing a pinching to be selected anew for a single specified minimax problem is a different question from preserving the whole rowwise budget family.

## 追加锚（本行以下为增补区）

## 73. The actual arithmetic operator on a common block sector

Keep the physical cut experiment and all its moving parameters from §58.
In each geometry $\nu$, the full reference $D_\nu$ and retained
reference $E_\nu^*D_\nu E_\nu$ are those of that geometry, as in (115).
The two alternatives are its actual recovered states. Use the pattern
and Schur blocks of (58.1), with spin dimension $d+1$, multiplicity
$v_B$, original null weights $w_i(B)=v_BR_i Z_{i,d}$, and normalized
null spin matrices $\xi_{i,B}=e^{-g_i^\rho K_i^\rho}/Z_{i,d}$.
The finite gaps and angles below are the actual moving ones. Write
$g_0>0$ for a common lower bound on the four gaps.

Let $F_m$ be any common union of whole blocks, including the exact
complement of (60.1) with its moving boundaries. Set $n=\sqrt m$ and
define the unrestricted, unnormalized loss by
$$
\Pi_m^F(x+c_1,x+c_2)=
\inf_{\substack{0\le T\le I\\
\operatorname{Tr}\sigma_j^{\otimes m}T\le e^{-mI-n(x+c_j)},\ j=1,2}}
\max_i\operatorname{Tr}\rho_i^{\otimes m}F_m(I-T).
$$
All choices of the real offsets and common threshold are allowed. The
central sector in (60.1) is fixed throughout its indicated offset
window. Compression to the common blocks in the sector preserves the
sector loss and can only decrease the two costs. The weighted arithmetic
operator is the sum of the two full tensor powers,
$$
\Omega_{m,c}=\tfrac12\sum_{j=1}^2 e^{nc_j}\sigma_j^{\otimes m},\qquad
\Omega_B=\tfrac12\sum_{j=1}^2 e^{nc_j}S_je^{-g_jK_j}.
$$
Use $t_{iB}(y)=R_i e^{-mI-ny}$, and define
$$
\begin{aligned}
F_{i,m}(y)&=\sum_{B\subset F_m} w_i(B)\operatorname{Tr}
 \xi_{i,B}1_{\{\Omega_B\ge t_{iB}(y)\}},\\
S_{i,m}(y)&=\sum_{B\subset F_m}w_i(B)\operatorname{Tr}
 \xi_{i,B}\Omega_B(\Omega_B+t_{iB}(y)I)^{-1}.
\end{aligned}
$$

## 74. The relative thermal cutoff and its Gram quadratic forms

**Lemma 74.1 (Relative cutoff on the original block).** Fix $n\ge2$
and $\epsilon=n^{-8}$. For any block threshold $t>0$, set
$a_j=e^{nc_j}S_j/(2t)$. Retain eigenvectors $|j,k\rangle$ of
$K_j$ with $a_je^{-g_jk}>\epsilon$, in total
$$
 L_j=\min\{d+1,\max\{0,\lceil(\log a_j+8\log n)/g_j\rceil\}\}.
$$
Form the column matrix $U$ with columns
$\sqrt{a_j}e^{-g_jk/2}|j,k\rangle$ for $0\le k<L_j$, and put
$G=U^*U$. If $f(X)=X(I+X)^{-1}$, then
$$
 0\le\Omega_B/t-UU^*\le2\epsilon I,\qquad
 0\le f(\Omega_B/t)-U(I+G)^{-1}U^*\le2\epsilon I.
$$

Each omitted tail is bounded by $\epsilon I$ in its actual basis,
including at exact cutoff equality. The second inequality uses inverse
order and the resolvent identity with both inverse norms at most one.
The identity $f(UU^*)=U(I+G)^{-1}U^*$ follows from
$(I+UU^*)U=U(I+U^*U)$. Empty or linearly dependent column families
are allowed.

For $t=t_{iB}(y)$, define $K_i^*=\min(d,\lceil8\log n/g_i^\rho\rceil)$
and $z_{i,l}=U^*|i,l\rangle$ with $|i,l\rangle$ the actual null spin
vectors. The Gram expression is
$$
 A_{i,m}^F(y)=\sum_{B\subset F_m} w_i(B)
 \sum_{l=0}^{K_i^*}\frac{e^{-g_i^\rho l}}{Z_{i,d}}\,
 z_{i,l}^*(I+G)^{-1}z_{i,l}.
$$
The omitted null mass in any block is at most
$\epsilon/(1-e^{-g_0})$, by the geometric series and $Z_{i,d}\ge1$.
Since $\sum_B w_i(B)=1$, Lemma 74.1 gives
$$
 0\le S_{i,m}(y)-A_{i,m}^F(y)\le E_n,\qquad
 E_n=(2+(1-e^{-g_0})^{-1})n^{-8}.
\tag{74.1}
$$
For a unit probe $\psi$, the complement of its Gram expression
equals $\min_z(\|\psi-Uz\|^2+\|z\|^2)$, by completing the square.
The matrix $I+G$ has lower spectral bound one.

**Proposition 74.2 (Gram size at the physical calibration).** With
$\delta=\phi_2-\phi_1,\ C=\cos\delta,\ S=\sin\delta$, the entries of
the cross overlap are
$$
 \langle 1,k|2,l\rangle=
 \sqrt{\binom dl/\binom dk}\,
 [X^{d-k}Y^k](CX+SY)^{d-l}(-SX+CY)^l.
$$
The same normalized formula with the actual null angle gives the
probe entries. On sets carrying at least $1-\eta$ mass in either
actual null, for any fixed $\eta>0$ and all sufficiently large $m$,
the total number of columns is $O(\sqrt m)$ and the number of probes
per row is $O(\log m)$, uniformly for bounded $y,c_1,c_2$.
This estimate holds on the intersection with any common sector, with
discarded unnormalized mass at most $\eta$.

The overlap formula follows by expanding the normalized symmetric
monomials. With the full scores $Q_{ij,m}$ of §54 and the finite
angle term $H_{ij,m}=dg_j\sin^2(\theta_i-\phi_j)/n$,
$$
 \log a_j=n(y+c_j+H_{ij,m}-Q_{ij,m})-\log 2.
$$
The scores are jointly tight under each null, and $H_{ij,m}$ is
uniformly bounded even for exceptional blocks because $d\le m$
and the angle square is $O(1/n)$. Substitute these estimates into
the ceiling bound. More precisely, under original row $i$ and at fixed
thresholds the two sizes satisfy
$$
 (L_1/n,L_2/n,J_m)\Longrightarrow
 \left(\frac{(y+c_1+h_{i1}-W_{i1})_+}{g_1},
       \frac{(y+c_2+h_{i2}-W_{i2})_+}{g_2},
       W_{i2}-W_{i1}-h_{i2}+h_{i1}\right).
$$
Here the gaps on the right are the limiting gaps and the $W_i$
retain the full offsets and covariance of (54.3).
The cap $d+1$ is inactive in probability by $d/m\to\Delta>0$.
For the exact moving strip, joint convergence of the boundaries in
(59.1) and the zero Gaussian boundary mass give the corresponding
restriction of this law.

## 75. A common Gram projection attains the bounds with logarithmic shifts

**Theorem 75.1 (Unrestricted two-cost comparison).** Put $L=mI+nx$,
$v=8\log n$, and $b=\log(8(m+1))$. On each sector block let
$\tau_B=\max_i R_i(B)e^{-L}/[8(m+1)]$. Use Lemma 74.1 with
$t=\tau_B$ to construct $U_B,G_B$, and define the common
acceptance projection by
$$
 T_B=I-U_B h_>(G_B)U_B^*,\qquad
 h_>(z)=1_{\{z>1\}}/z,\quad h_>(0)=0.
$$
Include the original identity multiplicity, and use $T=0$ off the
sector. This projection is feasible for both original costs at every finite $m$.
Writing $\mathcal L_i(T)=\operatorname{Tr}\rho_i^{\otimes m}F_m(I-T)$,
one has
$$
\begin{aligned}
 \max_i A_{i,m}^F(x-2v/n)-2e^{-v/2}-2e^{-v}
 &\le \Pi_m^F(x+c_1,x+c_2)\\
 &\le \max_i \mathcal L_i(T)\\
 &\le \max_i A_{i,m}^F(x+(b+v)/n)+E_n+e^{-v}.
\end{aligned}
\tag{75.1}
$$
The bounds hold uniformly over all real thresholds for the specified
sector and any $n\ge2$ with the stated gap bound.

For feasibility, singular value decomposition identifies
$U_Bh_>(G_B)U_B^*=1_{\{U_BU_B^*>1\}}$. The retained weighted mixture
restricted to acceptance has norm at most $\tau_B$, and the tail is
bounded by $2\epsilon\tau_B I$. Therefore the total mixture cost is
at most $(1+2\epsilon)e^{-L}/4\le e^{-L}/2$, using
$d+1\le m+1$ and $\sum_B v_B\max_i R_i(B)\le2$.
Each weighted cost is bounded by twice the mixture cost.

The scalar inequality $1_{\{z>1\}}\le(1+e^{-v})f(e^vz)$ for $z\ge0$
applies to $U_BU_B^*$. The order comparison
$e^v U_BU_B^*\le\Omega_B/t_{iB}(x+(b+v)/n)$ follows from
$R_*\ge R_i$ and Lemma 74.1. Inverse order makes $f$ operator
monotone. Tracing against each actual null, summing its block weights,
and applying (74.1) proves the upper bound.

For the converse, every feasible $T$ has mixture cost at most $e^{-L}$.
For a given row compress accepted mass to the block spectral event
$\Omega_B\ge R_i e^{-L+v}$. There the alternative dominates
$R_i e^{-L+v}$ times that projection, and the null is bounded by
$R_i I$. Thus the total compressed accepted null mass is at most
$e^{-v}$. Indeed, if $P$ is the direct sum of these spectral
projections with multiplicities on the sector, then
$\operatorname{Tr}\rho_i^{\otimes m}PTP\le
e^{L-v}\operatorname{Tr}\Omega_{m,c}Tle e^{-v}$.
Write $\rho_i^F=F_m\rho_i^{\otimes m}F_m$. The Hilbert–Schmidt
triangle inequality after splitting
$\sqrt{T}\sqrt{\rho_i^F}$ through $P$ and $F_m-P$ bounds the square
root of the accepted sector mass by
$$
 e^{-v/2}+\sqrt{\operatorname{Tr}\rho_i^F(F_m-P)}.
$$
Squaring and using $\operatorname{Tr}\rho_i^F\le1$ gives row loss
at least $F_{i,m}(x-v/n)-2e^{-v/2}-e^{-v}$.
The scalar soft indicator inequality gives
$S_{i,m}(x-2v/n)\le F_{i,m}(x-v/n)+e^{-v}$.
Since $A_{i,m}^F\le S_{i,m}$, this proves (75.1).

## 76. Scope and verification

Equation (75.1) preserves the full two-cost problem on any common
block sector, including the entire exact moving central strip. If the
two Gram expressions converge to continuous limiting sub-CDFs, the
unrestricted optimal sector risk converges to their pointwise maximum at common continuity points.
This follows by monotone squeezing through $S_{i,m}$, since (74.1)
is uniform and the shifts vanish. The relevant shifts are
$O(\log m/\sqrt m)$ and the additive errors are $O(m^{-2})$.
For this sector-supported projection the full row rejection adds the
original mass outside $F_m$. The central arithmetic sub-CDF and equality or separation from the
continuum geometric envelope remain open.

Use §§36–40 and 54–72 for the physical calibration, exact null
weights, full offsets, moving boundaries and joint Gaussian law.
The new relative truncation retains the off-diagonal Gram entries
of the two actual spin spectra. The Gram computations use their
whole tensor powers and thereby retain both exponential budgets.
Independent GPT Pro verified the relative cutoffs, normalized
overlap, unrestricted bounds and the feasibility and attainment of
the same projection. The finite replay checks the Gram resolvent,
cutoff, signed overlaps and common cost.
[Swingle–Wang, v3](https://arxiv.org/abs/1811.04956v3)

## 追加锚（本行以下为增补区）

## 77. The actual rotation gives a truncated binomial polynomial problem

Keep the physical cut angles $\phi_j$ and spin block $\operatorname{Sym}^d(\mathbb C^2)$ of §§73–75. Put $\delta=\phi_2-\phi_1$, $p=\sin^2\delta$, and $w_r=\binom dr p^r(1-p)^{d-r}$ for $0\le r\le d$. The formula below holds whenever $0<|\delta|<\pi/2$. Choose positive cutoff lengths $a,b$ with $a+b\le d+1$. Let $P_1,P_2$ project onto levels $0,\ldots,a-1$ and $0,\ldots,b-1$ in the respective actual recovered bases. The cutoff lengths can be taken from Lemma 74.1 whenever both are positive and their sum fits in the block.

**Theorem 77.1 (Principal angle as a binomial tail extremum).** Write $\gamma=1-\|P_1P_2\|^2$ and $J=\{a,\ldots,d\}$. Then
$$
 \gamma=
 \min_{\substack{f\ne0\\\deg f<b}}
 \frac{\sum_{r\in J}w_r|f(r)|^2}{\sum_{r=0}^d w_r|f(r)|^2}>0.
\tag{77.1}
$$
In the numerator write $K_J(r,r)=\sup_{\deg f<b}|f(r)|^2/\sum_{s\in J}w_s|f(s)|^2$, where zero polynomials are excluded. Define
$$
 {\cal Z}_b(J)=
 \sum_{\substack{S\subseteq J\\ |S|=b}}
 \prod_{s\in S}w_s\prod_{\substack{s,t\in S\\s<t}}(t-s)^2,
 \qquad
 V_a=b+\sum_{r<a}
 \left(\frac{{\cal Z}_b(J\cup\{r\})}{{\cal Z}_b(J)}-1\right).
$$
The principal angle satisfies
$$
 \frac1{V_a}\le \gamma\le\frac b{V_a}.
\tag{77.2}
$$
Thus the exponential rate of the principal angle is that of adding a site to a truncated binomial orthogonal polynomial ensemble, with at most $\log b$ error in the logarithm of its reciprocal.

To see the exact representation, put $c=\cos\delta$, $s=\sin\delta$ and introduce an auxiliary scalar $z$. Expanding the coherent tensor with high direction $(cX+sY)+z(-sX+cY)$, and evaluating its $r$-th normalized coefficient in basis 1, gives
$$
 \sum_{l=0}^d \sqrt{\binom dl}\langle 1,r|2,l\rangle z^l
 =\sqrt{\binom dr}(c-sz)^{d-r}(s+cz)^r.
$$
Divide by its value at $z=0$. Then the coefficient of $z^l$ on the right is that of $(1-(s/c)z)^d[(1+(c/s)z)/(1-(s/c)z)]^r$. As a polynomial in $r$, it has degree $l$ and nonzero leading coefficient $((c/s)+(s/c))^l/l!$. This follows by expanding the exponential of $r$ times the formal logarithm of the ratio. Consequently the span of the first $b$ rotated vectors is the image of all degree below $b$ polynomials under multiplication by the original signed column $\langle 1,r|2,0\rangle$. Its squared entries are $w_r$. The compression of $I-P_1$ to that span is the tail norm on $J$, giving (77.1). A degree below $b$ polynomial with zero tail norm must vanish at the at least $b$ distinct sites of $J$.

In a full-binomial orthonormal polynomial basis, the tail norm matrix $H$ satisfies $\lambda_{\min}(H)=\gamma$. Its inverse trace equals the full-binomial squared norms of any tail-orthonormal basis summed over basis elements. This follows from a change of basis that gives the identity for the tail norm. The trace equals $b+\sum_{r<a}w_rK_J(r,r)$. To identify the insertion, use the monomial column $v(r)=(1,r,\ldots,r^{b-1})^T$ and moment matrix $M_J=\sum_{s\in J}w_s v(s)v(s)^T$. Then $K_J(r,r)=v(r)^TM_J^{-1}v(r)$. Cauchy–Binet gives $\det M_J={\cal Z}_b(J)$, and the rank-one determinant formula gives the claimed ratio. Finally $\gamma^{-1}\le\operatorname{Tr}H^{-1}\le b\gamma^{-1}$, which proves (77.2).

## 78. Matching exponential scale at coherent overlap

**Theorem 78.1 (Exponential lower bound at the physical angles).** Suppose that $n=\sqrt m$, $d/n^2\to\Delta>0$, $np\to v^2>0$, and $a,b=O(n)$. Along these sequences $\gamma\ge e^{-Cn}$ for some finite $C$ and all sufficiently large $n$. This bound is uniform when $d/n^2$ and $np$ stay in positive compact intervals and $a/n,b/n$ are bounded. If in addition $a/n\to\ell_1>0,\ b/n\to\ell_2>0$, and some real angle $A$ satisfies
$$
 \Delta(A-B_j)^2<\ell_j\qquad(j=1,2),
\tag{78.1}
$$
then $\gamma\le e^{-c_0 n+o(n)}$ for some $c_0>0$. Here $B_j$ are the actual limiting recovered angles of §58. Thus the scale $n$ is necessary on both sides in this coherent-overlap region.

For the lower bound, interpolate $f$ from the $b$ consecutive nodes $a,\ldots,a+b-1$. At any integer $r<a$ let $h=a-r$. The coefficient of $f(a+j)$ at $r$, up to sign, is
$$
 |L_j(r)|=\binom{h+j-1}{j}\binom{h+b-1}{b-1-j}.
\tag{78.2}
$$
Indeed the factors before and after $a+j$ in the interpolation product give the two rising factorials. All coefficients are at most $2^{2(a+b)}$. Uniformly for $0\le r\le a+b$, the binomial weight obeys
$$
 n^{-1}\log w_r=-I_{\mu_n}(r/n)+O(\log(n)/n),\qquad
 \mu_n=dp/n,\qquad I_\mu(x)=x\log(x/\mu)-x+\mu
\tag{78.3}
$$
with $I_\mu(0)=\mu$. To check this, write $\log\binom dr=r\log d-\log(r!)+\sum_{j<r}\log(1-j/d)$. The last sum is $O(1)$ and $(d-r)\log(1-p)=-dp+O(1)$, uniformly in the indicated range. Stirling's estimate with logarithmic error gives (78.3) including $r=0$.

Cauchy–Schwarz in the weighted interpolant gives $K_J(r,r)\le\sum_{j<b}|L_j(r)|^2/w_{a+j}$. These bounds and $\sum_rw_r=1$ give $V_a\le e^{Cn}$ after increasing $C$. Now use (77.2).

For the upper bound let $z$ be the unit coherent spin vector at the finite angle $A/\sqrt n$ in the same angular chart. The squared norm of $(I-P_j)z$ is the discarded tail of a binomial law with $d$ trials and parameter $p_j=\sin^2(A/\sqrt n-\phi_j)$. Its mean divided by $n$ converges to $\Delta(A-B_j)^2$. Choose a fixed small $u_j>0$ so that
$$
 E_j=u_j\ell_j-\Delta(A-B_j)^2(e^{u_j}-1)>0.
$$
The binomial exponential moment bounds the squared tail by $e^{-nE_j+o(n)}$. Let $z_2=P_2z/\|P_2z\|$. Its distance to $\operatorname{ran}(P_1)$ is at most the sum of $\|(I-P_1)z\|$ and $\|z-z_2\|$, the latter bounded by twice $\|(I-P_2)z\|$. Since $\gamma$ is the minimum squared distance for unit vectors in $\operatorname{ran}(P_2)$, this proves the upper bound with $c_0=\min_j E_j$.

The estimates also control the actual positive weights of Lemma 74.1. Let $D$ be their diagonal square roots and $G=D G_0D$, where $G_0$ is the unweighted column Gram matrix. Its minimum eigenvalue is $1-\|P_1P_2\|=\gamma/(1+\|P_1P_2\|)$ by the singular values of the cross overlap. Retained weights exceed $n^{-8}$, so $\lambda_{\min}(G)\ge n^{-8}\gamma/2$. This holds without a lower bound on the smallest discarded alternative eigenvalue.

**Proposition 78.2 (An exponentially small weighted eigenvalue).** With $a=L_1,\ b=L_2$ from Lemma 74.1, suppose $\log a_j/n\to\alpha_j>0$ along the actual blocks, where $a_j$ are the alternative prices in that lemma. Write $\ell_j=\alpha_j/g_j$ with limiting gaps $g_j>0$. The exact finite gap $g_{j,m}$ is constant across the levels of each spin block. If $\mu_j=\Delta(A-B_j)^2>0$ and $\ell_j>\mu_j e^{g_j}$ for both $j$, then
$$
 0<\lambda_{\min}(G)\le e^{-n D_*+o(n)},\qquad
 D_*=\min_j I_{\mu_j}(\ell_j)
 -\min_j\{\alpha_j-\mu_j(e^{g_j}-1)\}>0.
\tag{78.4}
$$

In the two column blocks, take the coefficients of $P_jz$ in the respective orthonormal bases, divide each by its actual diagonal square-root weight, and give the second block a minus sign. The image under $U$ of this vector is $(P_1-P_2)z$. Its squared norm is at most twice the sum of the two discarded binomial probabilities. The Chernoff tilt at $\log(\ell_j/\mu_j)$ bounds their sum by $e^{-n\min_j I_{\mu_j}(\ell_j)+o(n)}$. For the squared norm of the coefficient vector, its $j$-th contribution equals
$$
 a_j^{-1}(1+p_j(e^{g_{j,m}}-1))^d\,
 \Pr\!\left\{\operatorname{Bin}\!\left(d,
 \frac{p_j e^{g_{j,m}}}{1+p_j(e^{g_{j,m}}-1)}\right)<L_j\right\}.
$$
The probability tends to one by the binomial variance bound and $\ell_j>\mu_j e^{g_j}$. The exponent of the full squared norm is therefore $-\min_j\{\alpha_j-\mu_j(e^{g_j}-1)\}$. The Rayleigh quotient gives (78.4). Strict convexity of $I_\mu$ gives $I_\mu(\ell)>g\ell-\mu(e^g-1)$ for $\ell>\mu e^g$, by the tangent at $\mu e^g$. The two column families are independent by (77.1). For example choose $A$ strictly between the two recovered angles and fix $|Q_{ij,m}|\le K$ on the blocks of row $i$. The scalar size identity in Proposition 74.2 gives $(\log a_j)/n\ge x+c_j-K-o(1)$ for threshold $t_{iB}(x)$. Thus $x>\max_j(K-c_j+g_j\mu_j e^{g_j})$ ensures the strict condition along every convergent sequence in this compact score range with $d/n^2	o\Delta$. The joint Gaussian block law gives positive probability to any such score box with nonempty interior. Both cutoffs fit since they are $O(n)$ and $d/n^2	o\Delta>0$.

## 79. A positive subset formula for the full null probes

**Proposition 79.1 (Probe as a determinant ratio).** For the actual retained column matrix $U$ of Lemma 74.1 and unit probe $\psi$, sample subsets $S$ of those columns with mass $\det(G_{S,S})/\det(I+G)$, using the empty determinant one. Let $\Pi_S$ be the orthogonal projection onto the selected span. Then
$$
 \langle\psi,(I+UU^*)^{-1}\psi\rangle
 =\mathbb E_S\|(I-\Pi_S)\psi\|^2.
\tag{79.1}
$$
In particular the expectation of $\|\Pi_S\psi\|^2$ gives its contribution to the Gram form in §74. At the common threshold $\tau_B$ of §75 the actual columns and their weights depend only on the common block and the alternative budgets. The same $G$ therefore gives one subset distribution for all probes in that block. At thresholds $t_{iB}(x)$, the columns can depend on the row.

To prove the identity append the column $\sqrt z\,\psi$ for $z\ge0$ and expand $\det(I+UU^*+z\psi\psi^*)$ into its Gram minors. The coefficient of $z$ on each independent subset is its original Gram determinant times the squared orthogonal residual of $\psi$. Dependent subsets give zero on both sides. The rank-one determinant formula then gives (79.1). This identity keeps the signed cross overlaps and all physical null probe weights. The truncated polynomial ensemble in §77 concerns the unweighted principal angle. The determinant law in (79.1) gives the full weighted probe at the testing threshold. In the soft statistic, the total contribution of right singular directions with Gram eigenvalue at most $\delta_0$ is at most $\delta_0/(1+\delta_0)$ for a unit probe. Indeed a Gram eigenvalue $\lambda>0$ contributes $\lambda/(1+\lambda)$ times the squared overlap with its corresponding unit left singular vector. Orthogonality of these vectors gives the bound.

## 80. The disjoint cutoff region and approach to contact

**Theorem 80.1 (Cutoff geometry and the arithmetic block law).** Use the moving angles and $n,d$ of Theorem 78.1. Put $\mu=\Delta v^2$. Suppose $a/n\to\ell_1>0,\ b/n\to\ell_2>0$. If
$$
 \sqrt{\ell_1}+\sqrt{\ell_2}<\sqrt\mu,
\tag{80.1}
$$
then $\exp(-\mu n/2+o(n))\le \|P_1P_2\|\le e^{-c n}$ for some $c>0$. If the inequality is reversed strictly, the defect $1-\|P_1P_2\|^2$ is exponentially small on the scale of $n$, with upper and lower bounds as in Theorem 78.1.

For the original relative weights of Lemma 74.1, suppose $\log(a_j)/n\to\alpha_j>0,\ \ell_j=\alpha_j/g_j$ in (80.1). For a fixed row $i$ assume $\alpha_j\ne h_{ij}$ in both arms. Then on every such physical block sequence the conditional null probability of the original spectral event has limit
$$
 \operatorname{Tr}\xi_{i,B}1_{\{\Omega_B\ge t\}}
 \longrightarrow \sum_{j=1}^2 1_{\{\alpha_j>h_{ij}\}},
\tag{80.2}
$$
where $t$ is the same positive block threshold used in the prices of Lemma 74.1. The right side is at most one.

The two vacuum columns give the lower overlap bound $|\cos(\delta)|^d$. For the upper bound let $u<0,\ g>0$. Write $\pi_j$ for the original one-particle low projections and $K_j$ for their spin sums. The inequality $P_2\le e^{gb}e^{-gK_2}$ and the congruence used in §58 give
$$
 \|P_1P_2\|^2
 \le e^{gb-ua}\,\nu(u,g)^d,\qquad
 \nu(u,g)=\|e^{u\pi_1/2}e^{-g\pi_2}e^{u\pi_1/2}\|.
\tag{80.3}
$$
The last norm on the spin carrier is the $d$-th power, and the outer factors $e^{-uK_1/2}$ on $P_1$ have squared norm at most $e^{-ua}$. Put $u=-kg$ for fixed $k>0$. The expansion in §58 gives limiting normalized log bound $g(\ell_2+k\ell_1)+\mu c_g(-kg)$. The hyperbolic sine formula $c_g(-kg)=-2\sinh(kg/2)\sinh(g/2)/\sinh((k+1)g/2)$ gives $c_g(-kg)/g\to -k/(1+k)$. Take $k=\sqrt{\mu/\ell_1}-1$, positive by (80.1). The first-order coefficient is $\ell_2-(\sqrt\mu-\sqrt{\ell_1})^2<0$. Take small fixed $g>0$ before taking $n$ to infinity. The strict opposite case follows from (78.1) because the two open angular intervals then intersect.

For the operator law, put $\eta=\|P_1P_2\|$, let $D$ be the actual diagonal square-root weights, and put $G=U^*U$. The unweighted Gram differs from the identity by an operator of norm $\eta$. Hence
$$
 (1-\eta)(I+D^2)\le I+G\le(1+\eta)(I+D^2).
$$
Inverting gives the corresponding reciprocal multiplicative bounds for every probe on replacing $(I+G)^{-1}$ by $(I+D^2)^{-1}$. For a unit probe the independent sum is at most two. Its terms are the two truncated logistic expectations in the actual bases, with eigenvalues $a_je^{-g_{j,m}k}/(1+a_je^{-g_{j,m}k})$. Thus the absolute error of this replacement is $O(\eta)$, uniformly in the weights. The omitted relative tails add $O(n^{-8})$ by Lemma 74.1.

Under the actual null block, $K_j/n$ converges in probability to $h_{ij}/g_j$ by (58.1). The cutoff includes every level whose normalized log weight stays positive. Its logistic contribution tends to $1_{\{\alpha_j>h_{ij}\}}$ by this concentration. Both such inequalities would put the same null direction $A_i$ in both open angular intervals, excluded by (80.1). Writing (s_t(lambda)=lambda/(lambda+t)), the scalar bounds
$$
 s_{t e^{
arepsilon n}}(lambda)-e^{-
arepsilon n}
 le 1_{{lambdage t}}
 le (1+e^{-
arepsilon n})s_{t e^{-
arepsilon n}}(lambda)
$$
hold on (lambdage0). Integrate them against the actual null spectral measure of (Omega_B). Both shifted thresholds preserve the strict cutoff and score inequalities for small fixed (
arepsilon>0), giving the same limit. This proves (80.2) for conditional block probabilities.

**Proposition 80.2 (Contact bound from the disjoint side).** For finite blocks put $\mu_n=dp/n,\ \ell_{1,n}=a/n,\ \ell_{2,n}=b/n$. Suppose their positive limits satisfy $\sqrt{\ell_1}+\sqrt{\ell_2}=\sqrt\mu$, and
$r_n=(\sqrt{\mu_n}-\sqrt{\ell_{1,n}})^2-\ell_{2,n}>0$. Then
$$
 \|P_1P_2\|^2\le \exp(-c n r_n^{3/2})
\tag{80.4}
$$
for some $c>0$ and all sufficiently large $n$. The constants can be chosen uniformly on a compact neighborhood with positive cutoffs and $0<\ell_{1,n}<\mu_n$ separated from the endpoints. In particular, an integer cutoff deficit much larger than $n^{1/3}$ on this side yields vanishing cross overlap.

To prove the estimate take $k=\sqrt{\mu_n/\ell_{1,n}}-1$ and $u=-kg$ in (80.3). The exact $2\times2$ trace and determinant give
$$
 \log\nu(-kg,g)=-\tfrac{k+1}{2}g+
 \operatorname{arcosh}\!\left(
 \cosh((k+1)g/2)-2p\sinh(kg/2)\sinh(g/2)\right).
$$
The argument is at least one, since even at $p=1$ it equals $\cosh((k-1)g/2)$. Concavity of $\operatorname{arcosh}$ bounds $\log\nu$ by its tangent at $p=0$, namely
$$
 -p\,\frac{2\sinh(kg/2)\sinh(g/2)}{\sinh((k+1)g/2)}.
$$
The ratio is $gk/(1+k)+O(g^3)$ uniformly for $k$ in the indicated positive compact interval. Substitution into (80.3) bounds the normalized log by $-g r_n+C g^3$. Choose $g$ equal to a sufficiently small constant times $\sqrt{r_n}$. This proves (80.4). The estimate leaves the contact window of order $n^{1/3}$ open.

**Proposition 80.3 (Exact exponent with a sublinear second cutoff).** Under the scaling in Theorem 78.1, if $b=o(n)$, $b\ge1$ and $a/n\to\ell\ge0$, then
$$
 -\frac1n\log(1-\|P_1P_2\|^2)\longrightarrow I_\mu(\max\{\ell,\mu\}).
\tag{80.5}
$$
Take interpolation nodes $k_0,\ldots,k_0+b-1$ where $k_0=\max(a,\lfloor\mu n\rfloor)$. For $r<a$ the absolute sum of Lagrange coefficients is at most $[2(k_0+b)]^{b-1}/(b-1)!=\exp(o(n))$ by the interpolation products and the binomial theorem. The bound includes $b=1$. Formula (78.3) gives the minimum node weight $\exp[-n I_\mu(\max\{\ell,\mu\})+o(n)]$. The weighted evaluation bound in Theorem 78.1 and (77.2) give the lower bound on the defect at this exponential rate. For $\ell>\mu$, the constant test polynomial and the binomial Chernoff bound give the reverse. For $\ell\le\mu$, use the defect at most one.

## 81. Sources and scope

The physical block calibration, scalar score identities, and relative columns are those of §§58 and 73–75. The polynomial degree basis in §77 comes from the actual two-orbital rotation. The binomial ensemble uses the Vandermonde square weight with an added site outside its restricted support. Independent GPT Pro checked the binomial representation, insertion, interpolation, weighted Rayleigh quotient, subset law, exact tilt, and conditional spectral law. The finite rational replay checks signed rotations, insertion, interpolation, dependent-column subset probes, and the tilt. The contact bound applies from the disjoint side. The limiting law in the critical contact window and the full central risk require further estimates for the original null probes and joint block scores.
[Johansson, discrete orthogonal polynomial ensembles, arXiv v3](https://arxiv.org/abs/math/9906120v3)

## 追加锚（本行以下为增补区）

## 82. The positive cutoffs in the physical central strip overlap

Fix the physical $t,s,p$ of §§37–38 first. Use the same transverse family and take its fixed admissible parameter $a>0$ sufficiently small. Every limit in the copy number keeps this $a$ fixed. Use the exact budget-specific central region $b_{-,m}\le J_m+c_1-c_2\le b_{+,m}$, with the common boundaries in (59.1). Write $u=g/2$, $D=K_G-K_R>0$, and
$$
 \tau=\frac{(u\coth u-1)D}{r_0J_*},\qquad
 r_0\in\{2,3\},\qquad J_*=(\sinh u\cosh u-u)/2.
$$
With the actual limiting angles write $v=B_2-B_1>0$, $k_i=(A_i-B_1)/v$, and $\mu=\Delta v^2$.

**Proposition 82.1 (Physical central cutoff obstruction).** For all sufficiently small fixed admissible $a>0$,
$$
 b_+<-g_2\mu,\qquad
 b_->-\min_{i,j}h_{ij}.
\tag{82.1}
$$
If the two limiting relative log prices $\alpha_j$ of Lemma 74.1 are positive on a central block sequence, the two scaled cutoff radii strictly overlap. If either limiting price is strictly negative, the original conditional null probability of the arithmetic spectral event tends to zero in that row.

By (123) the common rescaling in (127) cancels from $k_i=D/(\tau a)+O(1)$. Equation (124) gives $g_2-g_1=2a+O(a^2)$. For $K\to\infty$ and $g$ in a positive compact interval, the exact solution $x$ in (58.6) is $e^{g/2}(1-\sinh(g/2)/K+O(K^{-2}))$ at $r=Kv$. Consequently
$$
 \Psi_g(Kv,v)/v^2=gK^2-4K\sinh(g/2)+O(1).
$$
Inserting the two arguments $K=k_i,k_i-1$ into (59.2) gives
$$
 \frac{b_{i,+}}{\mu k_i}\to 4\sinh u-2D/\tau,\qquad
 \frac{b_{i,-}}{\mu k_i}\to-4\sinh u-2D/\tau
 \qquad(a\downarrow0).
$$
The function $\sinh u(\cosh u+2)-u(2\cosh u+1)$ vanishes at zero and has derivative $2\sinh u(\sinh u-u)>0$. It implies $(\sinh u\cosh u-u)/(u\coth u-1)>2\sinh u$. Since $r_0\ge2$, the first displayed limit is strictly negative. Both boundaries are $O(\mu/a)$, whereas each $h_{ij}$ has positive order $\mu/a^2$. This proves (82.1).

The exact finite price difference, divided by $n$, is $J_m+c_1-c_2$, because both prices share the same null threshold. If positive cutoffs with $\ell_j=\alpha_j/g_j$ were disjoint or tangent, $\ell_2\le\mu$ would give $\alpha_1-\alpha_2>-g_2\mu$, contradicting (82.1). If the first price is negative, the second is below $-b_-<h_{i2}$. If the second price is negative, the first is below $b_+<0$. The negative arm has vanishing norm relative to the block threshold. The remaining arm has a vanishing null logistic expectation by (58.1) and its strict price gap. The resolvent identity and the scalar spectral bound in §80 transfer this conclusion to the arithmetic spectral probability.

## 83. A positive-mass central sector of vanishing unrestricted risk

**Lemma 83.1 (Common normalization of the original nulls).** Under either original row in the exact calibration, $\log(R_2/R_1)=O_{\Pr}(1)$.

Let $p_i$ be the two cut null diagonal occupation vectors in the fixed orbital chart, and $q_j$ the cut alternative vectors. For any covariance in this chart, the pinched Fock mass list differs from its product Bernoulli list by entries of absolute size the squared orbital coherence. This follows by expanding its determinant and using the actual one-particle block $K-\det(K)I$. The coherence is $O(n^{-1/2})$ and every distribution stays in a faithful compact collar. Thus all four pinched relative entropies differ from their product Bernoulli relative entropies by $O(n^{-1})$. From (128) the row difference in the latter entropy is $O(n^{-1})$ for each column. The two gradient rows at the common limiting input are $\operatorname{logit}(p)-\operatorname{logit}(q_j)$, equal to $-\xi_j$ for $\xi_1=(a,0)$ and $\xi_2=(ka^2,b(a))$ in (121). Their determinant is $ab(a)>0$. Integrating along the chord from $p_1$ to $p_2$ gives a uniformly invertible matrix for large $n$. Hence $p_2-p_1=O(n^{-1})$. The one-particle gap is bounded below, so passage from diagonal entries to ordered one-particle eigenvalues has quadratic error in the coherence. Both complete ordered Fock eigenvalue lists then differ by $O(n^{-1})$, including the two determinant sectors.

With $m=n^2$, in the eigenoccupation coupling of §66 the actual counts differ from the top counts for $R_i$ only by a tight geometric excitation. The log ratio of the two eigenvalue lists evaluated at the actual counts has mean $-mD(u_i\Vert u_{i'})=O(1)$ and variance $O(m/n^2)=O(1)$ under row $i$. The correction from the top counts is tight as well. This proves the lemma.

**Theorem 83.2 (Exact zero restricted risk on a common central sector).** For a fixed finite threshold pair $x+c_j$ and margin $\varepsilon>0$, set $R_*=\max_iR_i$ in each block and define
$$
 \alpha_{j,*m}=x+c_j+(mI-\log(R_*/S_j))/n,\qquad
 F_m^0=\{b_{-,m}\le J_m+c_1-c_2\le b_{+,m},\
             \alpha_{1,*m}\le-\varepsilon\}.
$$
Use the unrestricted two-cost risk of §73 on this whole-block sector. Then
$$
 \Pi_m^{F^0}(x+c_1,x+c_2)\longrightarrow0.
$$
Under each true null the sector has a strictly positive limiting probability
$$
 \Pr_i\{b_-\le W_{i2}-W_{i1}-h_{i2}+h_{i1}+c_1-c_2\le b_+,\
 x+c_1+h_{i1}-W_{i1}\le-\varepsilon\}.
\tag{83.1}
$$

By Lemma 83.1 the difference between the common and row prices is $o_{\Pr}(1)$. The joint score law (54.3) gives (83.1) because the affine map from $W_i$ to the strip and price coordinates is invertible, and the Gaussian covariance is positive definite. The strip has nonzero width, the price upper half-line has interior, and neither boundary carries Gaussian mass.

With probability tending to one on the sector under each null, the first actual row price is at most $-\varepsilon/2$. By (82.1) and the price difference, the second has a uniform strictly positive gap below $h_{i2}$. Both statements persist under the vanishing threshold shifts of (75.1). On those blocks the first alternative has relative norm at most $\tfrac12e^{-\varepsilon n/2}$. The resolvent identity bounds its effect on the logistic test by that norm. For the second alternative, the uniform bound (58.1), restricted to $d/m$ near $\Delta$, bounds its null excitation outside a smaller fixed score gap by $O(n^{-1})$. Inside the gap the logistic test is exponentially small. The total omitted null mass tends to zero. Averaging the original logistic test and using (74.1) and the common feasible projection of (75.1) gives vanishing upper risk for both costs. Nonnegativity gives the exact sector limit.

## 84. Sources and scope

The calibration and eigenoccupation coupling are those of §§38–39 and 66. Independent GPT Pro checked the signs of both boundaries, the obstruction to disjoint cutoffs, the negative-price limit and the calibration inversion. The estimates use the two original cut references, signed angle limits, exact block prices, and the full joint Gaussian score. The central sector depends on the fixed announced thresholds through a common observable block score. The remaining central risk includes the complementary blocks with two positive prices and overlapping columns, including the physical contracting angular separation.

## 追加锚（本行以下为增补区）

## 85. Corrected formulas for the physical cutoff comparison

This correction supplies the two formulas whose TeX escapes were lost in the published text of §§78 and 80. In the last paragraph of Proposition 78.2, the spin dimension condition is $d/n^2\to\Delta>0$. The sufficient threshold
$$
 x>\max_j\{K-c_j+g_j\mu_j e^{g_j}\}
$$
ensures $\alpha_j/g_j>\mu_j e^{g_j}$ along convergent sequences in the stated compact score range and with $d/n^2\to\Delta$.

For the last paragraph of Theorem 80.1, write $s_t(\lambda)=\lambda/(\lambda+t)$. For $t>0$, $\varepsilon>0$ and $\lambda\ge0$ the scalar bounds are
$$
 s_{t e^{\varepsilon n}}(\lambda)-e^{-\varepsilon n}
 \le 1_{\{\lambda\ge t\}}
 \le (1+e^{-\varepsilon n})s_{t e^{-\varepsilon n}}(\lambda).
$$
Below $t$ the soft term on the left is at most $e^{-\varepsilon n}$. At or above $t$ the soft term on the right is at least $(1+e^{-\varepsilon n})^{-1}$. Integrate against the actual null spectral measure of $\Omega_B$. For sufficiently small fixed $\varepsilon>0$, the two shifted thresholds preserve the strict separation and price inequalities, so both soft probabilities have the limit in (80.2).

## 追加锚（本行以下为增补区）
