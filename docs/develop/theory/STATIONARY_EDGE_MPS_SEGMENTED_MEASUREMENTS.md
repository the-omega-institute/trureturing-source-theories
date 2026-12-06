# Testing stationary edge MPS with segmented measurements

> This companion uses the generic-v1 atomizer. Published entries are append-only. Corrections and extensions follow the final append anchor.

## 1. The stationary physical model

Use column transitions, so $M_{ij}$ is the probability of going from $j$ to $i$. For a positive doubly stochastic $d\times d$ matrix $M$, the physical tensor at the edge label $(i,j)$ is $\sqrt{M_{ij}}\,|i\rangle\langle j|$. A stationary block of length $\ell$ has density $\rho_M^{(\ell)}=\sum_{i,j}|v_{M,i,j}\rangle\langle v_{M,i,j}|$. The summands are in orthogonal endpoint sectors. In the physical basis word for a path $x_0=j,\ldots,x_\ell=i$, the coordinate of $v_{M,i,j}$ is $d^{-1/2}\prod_{t=1}^{\ell}\sqrt{M_{x_t x_{t-1}}}$. Other words have zero amplitude. Reading all physical edge labels reads the entire path, including its uniform initial vertex. Each supplied block is prepared independently with the same matrix.

For the frame experiment take $d=3$, $P=\mathbf1\mathbf1^T/3$, $Q=I-P$ and $r=1/75$. Let $W=(u_1,u_2)$ run over all ordered real orthonormal frames of $\mathbf1^\perp$, including both orientations. Set

$$
N_W=u_1u_2^T,\qquad E_W=u_2u_1^T,\qquad M(W,\delta)=P+rQ+r(N_W+\delta E_W),
\qquad 0\le\delta\le1.
$$

The null matrices are $M(W,0)$ and the alternative matrices are $M(W,h)$ at fixed $0<h\le1$. Each class has its own independent choice of frame. The matrices are doubly stochastic. The shift $N_W+\delta E_W$ has operator norm one and acts within $\mathbf1^\perp$, so every entry of the shift is bounded in absolute value by $\|Qe_i\|\|Qe_j\|=2/3$, where $e_i$ are the physical coordinate vectors. Combining this bound with $Q_{ij}\in[-1/3,2/3]$ gives the entry band $[24/75,79/225]$. The restriction to $\mathbf1^\perp$ has norm at most $2r$. All matrix units have positive coefficients, giving length-one injectivity.

The same family has the uniform parent gap $41/81$ as a lower bound for the sum of two-site support-complement projectors, with open or periodic boundaries. On a valid seam the support projector keeps the outer vertices and projects the shared vertex onto the square-root conditional vector. On an invalid seam it vanishes. All seam statuses are invariant, and any invalid seam contributes energy at least one. In a valid path sector, conjugation by the square root of its positive path law identifies the parent with the negative heat-bath generator with one rate-one clock per updated vertex. The same argument uses the closed-path law on a cycle. The entry band is contained in $[0.9/d,1.1/d]$. Changing one neighbor changes one factor in the conditional weights and bounds the normalized likelihood ratio between $(9/11)^2$ and $(11/9)^2$, so the total variation change is at most $20/81$. For two configurations differing at one vertex, an update at that vertex removes the disagreement, and each adjoining update creates a disagreement with probability at most $20/81$ under maximal coupling. At periodic length two, the other vertex can change both factors, which gives at most twice this bound by changing the factors in succession. Path coupling contracts Hamming distance at rate at least $1-2(20/81)$. Applied to the Lipschitz seminorm of a nonconstant eigenfunction of the reversible generator, this bounds the gap in every nontrivial valid sector.

## 2. Finite-error coherent comparison for a fixed pair

**Theorem 2.1 (Uniform coherent gain under deterministic segmentation).** Fix $d\ge2$ and $0<a\le b$. Let $A,B$ be distinct doubly stochastic matrices with entries in $[a/d,b/d]$. For a deterministic schedule of stationary blocks of positive integer lengths $\ell_b$, write $T=\sum_b\ell_b$ and $W_2=\sum_b\lfloor\ell_b/2\rfloor$. Let $e_E$ be the optimal equal-prior error from the full physical edge record. Let $e_{mathrm{win}}$ be the optimal error after recording the endpoints of successive disjoint two-edge windows within each block, retaining coherence inside the windows and reading any final singleton edge. The final binary measurement can act jointly across the retained states and depend on the pair. If $e_Q$ is the unrestricted collective error for the same pair and supplied states, then $e_Q\le e_{\mathrm{win}}$ and, with constants $c,C>0$ depending only on $d,a,b$,

$$
\log\frac{e_E}{e_{\mathrm{win}}}
\ \ge\ c W_2\|A-B\|_F^2-C\bigl(\|A-B\|_F\sqrt T+1\bigr).
$$

**Proof.** For endpoints $(i,j)$ let $p_M(k\mid i,j)=M_{ik}M_{kj}/(M^2)_{ij}$ be the conditional law of the intermediate vertex. If the bridge laws of $A,B$ agree in every sector, $L_{ik}+L_{kj}$ with $L_{ij}=\log(B_{ij}/A_{ij})$ is independent of $k$. Comparing $k=i,j$ shows that all diagonal entries are a common $c_0$. For a reference vertex $j_0$, comparing $k$ with $j_0$ at endpoints $(i,j_0)$ then gives $L_{ik}=c_0+u_i-u_k$ with $u_i=L_{i j_0}$. Thus $B=e^{c_0}\operatorname{diag}(e^u)A\operatorname{diag}(e^{-u})$. Stochasticity gives both matrices Perron root one, so $c_0=0$. The right fixed vector $e^{-u}$ of the positive row-stochastic $A$ is constant by the maximum principle, giving $A=B$.

For $0\le s\le1$ put $H_s=\sum_k p_A(k\mid i,j)^s p_B(k\mid i,j)^{1-s}$ and $F=H_{1/2}$ in each sector. Define the pair transfers $E_s(i,j)$ and $Q_s(i,j)$ by multiplying $H_s$ and $F^2$, respectively, by $((A^2)_{ij})^s((B^2)_{ij})^{1-s}$. The classical transfer is $E_s=G_s^2$, with $(G_s)_{ij}=A_{ij}^s B_{ij}^{1-s}$. The coherent factor is the squared overlap of the normalized real amplitude vectors in the sector. By Cauchy–Schwarz, $F^2\le H_s H_{1-s}\le H_s$. With unequal bridge laws the inequality is strict, by strict Hölder for $0<s<1$ and by $H_s=1>F^2$ at $s=0,1$. Away from the diagonal $A=B$, compactness and bridge rigidity give a sector whose gap is uniformly positive for every $s$. Indeed the maximum over sectors of the minimum gap over $s$ is a continuous positive function there.

Near the diagonal write $B=A+\varepsilon V$, where $\varepsilon=\|A-B\|_F$ and $V$ has unit Frobenius norm and zero row and column sums. Let $I_{ij}$ be the variance under $p_A(\cdot\mid i,j)$ of $V_{ik}/A_{ik}+V_{kj}/A_{kj}$. If all these variances vanished, the same additive identity would give $V_{ij}/A_{ij}=c_0+u_i-u_j$. The row sums imply $c_0\mathbf1+u-Au=0$, and summing gives $c_0=0$ by the column sums of $A$. The maximum principle would then give $V=0$. Hence the maximum sector variance has a positive lower bound on the compact set of $A,V$. The derivative of the log bridge probability is the centered score with variance $I_{ij}$. Normalization cancels the first derivative and the sum of the second probability derivatives, giving $H_s=1-s(1-s)I_{ij}\varepsilon^2/2+O(\varepsilon^3)$. Squaring the expansion for $H_{1/2}$ gives the following difference, with uniform remainders by the positive entry band.

$$
H_s-F^2=\varepsilon^2 I_{ij}\left(\frac14-\frac{s(1-s)}2\right)+O(\varepsilon^3).
$$

The bracket is at least $1/8$. The endpoint mass factors are bounded below, so for each pair one sector has $E_s(i,j)-Q_s(i,j)\ge c_1\|A-B\|_F^2$ for every $s$. The near-diagonal and compact off-diagonal bounds give one uniform $c_1>0$.

Project onto the physical word sectors specified by all recorded vertices. Within a sector, the unnormalized amplitudes factor over disjoint windows and the possible singleton, with the initial uniform weight used once. Thus the trace of the product of the projected density powers is the contraction of the ordered transfers $Q_s$, and $G_s$ for a singleton, between the initial uniform column and final all-ones row. Sum over the recorded vertices and multiply over blocks. The full edge coefficient uses the same products with $E_s$ in place of $Q_s$. All three transfers have uniform positive lower and finite upper entry bounds. In any one replacement the contraction has the form $u^TE_sv$. Each coordinate of $u$ and $v$ is at least a fixed fraction of its vector's sum, by positivity and the entry bounds or by the uniform boundary vectors. The chosen sector lowers the contraction by at least $c_1u_i v_j\|A-B\|_F^2$. Dividing by the upper bound for $u^TE_sv$ proves a relative loss of at least $c_2\|A-B\|_F^2$ at that window. Repeating for all $W_2$ windows shows that the projected coefficient is bounded above by the full edge coefficient times $\exp(-c_2W_2\|A-B\|_F^2)$ at every common tilt $s$.

For the finite risk, let $C_E$ be minus the log of the minimum full edge coefficient. Under the classical optimizing tilt the log path likelihood ratio $L$ has variance at most $C_3 T L_0^2$, where $L_0=\max_{ij}|\log(A_{ij}/B_{ij})|$. To see this, write $g_t(j)$ for the weight of all remaining paths from vertex $j$ in a tilted block. The tilted transition from $j$ has entries $(G_s)_{ij}g_{t+1}(i)/g_t(j)$, so every column contains a common probability component of mass $a/b$ proportional to $g_{t+1}$. Conditional expectations contract oscillation by $1-a/b$. Edge increments of $L$ are bounded by $L_0$, and increments $m$ positions apart have absolute covariance at most $4 L_0^2(1-a/b)^{m-1}$ by conditioning on the earlier destination. Different blocks are independent in the tilt. Summing yields the variance bound.

At a minimizing tilt $s$, the tilted mean of $L$ is zero in the interior, nonnegative at $0$, and nonpositive at $1$. The smaller of the two path densities equals their tilted product times $\exp(-s L_+-(1-s)(-L)_+)$. On the event within two standard deviations of the mean, the exponential penalty is at most twice the standard deviation by these mean signs. The event has tilted probability at least $3/4$, giving $e_E\ge(3/8)\exp(-C_E-2\sqrt{C_3T}L_0)$. The finite quantum Chernoff bound for the projected states at the same tilt gives $e_{\mathrm{win}}\le(1/2)\exp(-C_E-c_2W_2\|A-B\|_F^2)$. Now $L_0\le(d/a)\|A-B\|_F$. The unrestricted experiment can implement the window projection and its final measurement. [Audenaert et al., finite quantum Chernoff bound](https://doi.org/10.1103/PhysRevLett.98.160501)

For the physical frame family at fixed $h>0$, $(N_W+hE_W)^2=hQ$ and $N_W^2=0$. The null and alternative matrix sets are consequently disjoint and compact, with positive Frobenius separation. Taking the infimum of the finite rate $-T^{-1}\log e$ over pairs separately for each experiment gives a strictly positive lower limit for the difference of these infima whenever $\liminf W_2/T>0$. This statement uses finite rates and also applies to schedules whose length profiles fail to converge. If all lengths are one, the densities are diagonal in the physical edge basis and the equal-prior errors coincide exactly.

## 3. Sharp leading coefficient for a repeated two-edge POVM

**Theorem 3.1 (Repeated identical two-edge measurements).** Use the full $O(2)$ null and fixed-contrast alternative of §1. For each $h$, apply one finite-outcome POVM identically to every independent stationary two-edge block. The effects and outcome count can depend on $h$. A classical decision may use the entire outcome sequence. For a fixed measurement and $h$, the risk is the minimum, over decisions, of the maximum of the two worst classwise errors. Let $E_{\mathrm{rep}}(h)$ be the supremum of the achievable exponents $\liminf_{n\to\infty}-(2n)^{-1}\log R_n$ over such measurements, where $n$ is the block count and $R_n$ is the risk. Then

$$
\lim_{h\downarrow0}\frac{E_{\mathrm{rep}}(h)}{h^2}=b_E,qquad
b_E=\min_{W,K}\frac18 I_{M(W,0)}\bigl(r(E_W+[K,N_W])\bigr),
\qquad I_A(V)=\frac13\sum_{i,j}\frac{V_{ij}^2}{A_{ij}}.
$$

Here $K$ runs over real skew operators on $\mathbf1^\perp$, extended by zero on constants, and $[K,N_W]=KN_W-N_WK$. The coefficient $b_E$ is also the sharp leading coefficient for the complete physical edge measurement in this composite problem. To eliminate the rotation rate explicitly, put $A_W=M(W,0)$, $T_W=u_2u_2^T-u_1u_1^T$, and $\langle X,Y\rangle_W=\sum_{i,j}X_{ij}Y_{ij}/(A_W)_{ij}$. The plane rotation generator $E_W-N_W$ has commutator $T_W$ with $N_W$. Minimizing the scalar quadratic along this direction gives

$$
b_E=\frac{r^2}{24}\min_W\left(
\langle E_W,E_W\rangle_W-
\frac{\langle E_W,T_W\rangle_W^2}{\langle T_W,T_W\rangle_W}
\right).
$$

**Proof.** First, the ranges of the two-edge null densities jointly span the 27-dimensional legal path space on each orientation circle. In the reference frame $w_1=(1,-1,0)^T/\sqrt2$, $w_2=(1,1,-2)^T/\sqrt6$, take $u_1=cw_1+sw_2$, $u_2=-sw_1+cw_2$. Use $(c,s)=(1,0),(3/5,4/5),(8/17,-15/17)$ in this order. For each $i,j$ form the three rows $(\sqrt{(A_\theta)_{ik}(A_\theta)_{kj}})_{k=1}^3$ with $A_\theta=M(W(\theta),0)$. All nine determinants are in $(10^{-5},5\cdot10^{-5})$. The factor $1/\sqrt3$ common to the physical coordinates is omitted from these rows. Swapping physical vertices 1 and 2 negates $w_1$ and fixes $w_2$, transporting the span to the other circle while permuting sectors and their path coordinates.

The determinant certificate uses rational intervals enclosing the algebraic entries. Starting from singleton intervals for rationals, use endpoint addition, subtraction and product extrema. For a nonnegative interval $[l,u]$ use the square-root enclosure

$$
\left[\frac{\operatorname{isqrt}(\lfloor S^2l\rfloor)}{S},
\frac{1+\operatorname{isqrt}(\lfloor S^2u\rfloor)}{S}\right],
\qquad S=10^{24}.
$$

Compute $w_1,w_2$ using the roots of $1/2,1/6$, then form each rotated null matrix and the rows above using these same interval rules. Summing the six signed Leibniz products gives the following strict outward bounds in units of $10^{-6}$, with rows and columns indexed by $i,j$.

$$
\begin{pmatrix}
(43,44)&(10,11)&(10,11)\\
(10,11)&(43,44)&(10,11)\\
(10,11)&(10,11)&(43,44)
\end{pmatrix}.
$$

Compress each POVM to the common legal support. Write its nonzero effects as $t_y e_y$, where $t_y=\operatorname{Tr}(t_y e_y)>0$ and $e_y$ has trace one. On the compact space of trace-one positive effects associate the measure $\mu=\sum_y t_y\delta_{e_y}$. It has mass 27 and moment $\int e\,d\mu(e)=I$. Along any sequence $h_l\downarrow0$ and measurements, take a weakly converging subsequence $\mu_l\to\mu_*$ with this same mass and moment. For any $e$ the probability per unit trace $a(\theta,e)=\operatorname{Tr}(e\rho_{A_\theta}^{(2)})$ is nonnegative and analytic on each angle circle, also for complex Hermitian effects. By the span certificate it cannot vanish identically on either circle, since zero expectation forces $e^{1/2}$ to kill every endpoint vector at that angle. Its zero set has angle measure zero. Fubini gives, for almost every $\theta$ on each circle, $\mu_*\{e:a(\theta,e)=0\}=0$.

Fix such a null angle and any fixed rotation rate, represented by $K$. Use the actual alternative $M(\exp(hK)W,h)$, with matrix derivative $V=r(E_W+[K,N_W])$. Write $a(e)=a(\theta,e)$, let $b_h(e)$ be the alternative probability per unit trace, and put $v(e)=\partial_h b_h(e)|_{h=0}$. The square roots of $a$ and $b_h$ are norms of concatenated endpoint vectors after applying $e^{1/2}$. The positive band bounds the derivatives of the amplitudes, so $|\sqrt{b_h}-\sqrt a|\le C|h|$ uniformly in $e$.

The classical Chernoff deficit at tilt $s$ is $\int\psi_s(a,b_h)\,d\mu_l$, where $\psi_s(a,b)=sa+(1-s)b-a^s b^{1-s}$ with zeroth powers taken on their supports. For $0\le s\le1$ this is nonnegative and at most $C'(\sqrt a-\sqrt b)^2$. For ratios between $1/2$ and $2$ this follows by a uniform second-order Taylor bound on the power function. Outside this range the squared difference of square roots is at least a fixed fraction of $a+b$. On $a\ge\eta>0$ the deficit per $h^2$ is $s(1-s)v(e)^2/(2a(e))+O_\eta(|h|)$ uniformly. On $a<\eta$ the scaled deficit is bounded, and $\limsup_l\mu_l\{a<\eta\}\le\mu_*\{a\le\eta\}$ tends to zero as $\eta\downarrow0$.

Writing $w_z,w'_z$ for the two-edge physical endpoint vectors and their directional derivatives at the null, Cauchy–Schwarz gives $v(e)^2\le4a(e)\sum_z\|e^{1/2}w'_z\|^2$. The first-moment identity for $\mu_l$ therefore bounds $\int_{a>0}v^2/a\,d\mu_l$ by $4\sum_z\|w'_z\|^2=2 I_A(V)$. The equality uses the path log likelihood derivative, whose two Markov increments are orthogonal since the columns of $V$ sum to zero. The stationary vertex law is uniform. Taking the maximizing deficit tilt, then $l\to\infty$ followed by $\eta\downarrow0$, bounds the block Chernoff information divided by $h_l^2$ above by $2 I_A(V)/8$ in the limit superior. The deficit is uniformly $O(h_l^2)$, so taking minus log of the coefficient preserves this bound.

For each measurement at fixed $h$, the composite risk is at least the equal-prior Bayes error of this particular pair. Its outcome laws are finite and i.i.d. over blocks, so its exponent is their classical Chernoff information, divided by two per physical edge. Thus the preceding upper bound applies to any sequence of POVMs along the weak subsequence, at every generic angle and every fixed $K$. The generic angles are dense on each circle and the quadratic cost is continuous in angle for every $K$. Infimizing therefore gives the full $b_E$ bound. Choosing a sequence of measurements approaching any putatively larger limit superior of $E_{\mathrm{rep}}(h)/h^2$ and applying the subsequence argument rules out that larger value. [Chernoff, classical i.i.d. exponent](https://doi.org/10.1214/aoms/1177729330)

For the matching lower bound, the complete edge readout is one eligible POVM. On $n$ blocks choose an entrywise $n^{-2}$-net inside each compact matrix class. Both nets have polynomial size in $n$, and each true log likelihood differs from its nearest net likelihood by $O(1/n)$ uniformly over all legal paths, by the positive entry band. The generalized likelihood-ratio rule compares the two net maxima. Under either true matrix an error requires some opposing net point to have log likelihood at least the true one minus $O(1/n)$. The exponential-moment bound at that pair's optimizing tilt and the union bound give an exponent at least the least pairwise full-edge Chernoff information per edge. The converse follows by testing any one pair.

For two stationary edges, the full-edge information per edge for $A,B=A+D$ is $I_A(D)/8+O(\|D\|_F^3)$ uniformly, by the positive-band Taylor expansion and the variance of the two score increments. A minimizing pair has $\|D\|_F=O(h)$. Indeed the same-frame trial costs $O(h^2)$, and the one-edge marginal affinity loses at least $\|D\|_F^2/(8b)$, by writing its deficit as half the sum of squared root differences of the one-edge probabilities. The two-edge affinity is no greater by Cauchy–Schwarz. Consequently the alternative null-frame orbit point lies $O(h)$ from the null point. The stabilizer of $N_W$ on the plane is $\{I,-I\}$, since its image and the image of its transpose are the two frame lines and preserving $N_W$ requires equal signs on them. It fixes $E_W$. By compactness the relative frame transformation is close to this stabilizer, and its residual angle is $O(h)$, since the commutator with the plane rotation generator has nonzero norm. The pair difference thus has the form $D=hr(E_W+[K,N_W])+O(h^2)$ for bounded $K$. Conversely, each such tangent is realized by $\exp(hK)W$ at contrast $h$. The weighted quadratic is coercive in the rotation rate since $E_W$ is Frobenius orthogonal to $[K,N_W]$ and the latter has norm proportional to the absolute rotation rate. Taking the minima using the uniform remainder gives the edge coefficient $b_E$, completing the lower bound.

## 4. Open measurement problem and provenance

The unrestricted continuous-frame collective minimax exponent, including whether it strictly exceeds the all-edge coefficient at leading order, remains open. The finite comparison allows the final collective test to use the specified pair. The repeated-measurement result concerns identical one-block POVMs. The conclusion takes the block count to infinity at fixed contrast first. Outcome-adaptive measurements, block-dependent choices of POVM and collective measurements across blocks lie outside that class.

Theorems 2.1 and 3.1 are ordinary research proofs drawn from the 1 December 2026 notes *A uniform coherent testing gain on arbitrary deterministic segmentations* (SHA-256 `410f6afa1eaa3958920bdf3f9322f840bc5d2267f4a03cb781a70c786e199736`) and *A sharp obstruction to repeating the same two-edge MPS measurement* (SHA-256 `e703b412fbb9d3d8bd60d3cde92da75a1512f455804b7edb3cae7d22ab5a8ac5`). The 24 November 2026 edge-MPS research supplies the gapped parent construction, tilted path concentration and the weighted classical minimax calculation. Separate consensus-rnd sshx reviews approved the finite bound (receipt `6b0e64c041ddad3ea009b3f4`) and confirmed the repeated-measurement result with clarifications to the determinant certificate and null-range span (receipt `crossdomain-mps-memoryless-20261201`). The rational-interval replay of SHA-256 `268889fb08468fcb419a93145edcdd29d8ed23235a0fb4552b315decfeeadcf2` passed all nine strict endpoint tests for this publication.

## 追加锚（本行以下为增补区）

## 5. The benchmark for predetermined single-block measurements

For the fixed supply of independent stationary two-edge blocks, use the reference basis $w_1,w_2$ of §3 and put

$$
\begin{aligned}
p_\theta&=\cos\theta\,w_1+\sin\theta\,w_2,&
q_\theta&=-\sin\theta\,w_1+\cos\theta\,w_2,\\
N_\theta&=p_\theta q_\theta^T,&
M(\alpha,\delta)&=P+rQ+r\sigma(N_\theta+\delta N_\theta^T),
\qquad \alpha=(\sigma,\theta)\in\{\pm1\}\times(\mathbb R/\pi\mathbb Z).
\end{aligned}
$$

The corresponding frame is $(p_\theta,\sigma q_\theta)$. Write $A_\alpha=M(\alpha,0)$, $X_\alpha=\partial_\theta A_\alpha$ and $V_\alpha=r\sigma N_\theta^T$. The null has $\delta=0$. The alternative has either fixed contrast $\delta=h$ or one-sided contrast $h\le\delta\le1$. Each class selects its own frame once before sampling. The minimax risk is the infimum over the allowed protocols of the maximum of the two worst classwise errors.

**Theorem 5.1 (Predetermined single-block benchmark).** Let $R_{\rm prod}(n,h)$ be the minimax risk over protocols that measure the $n$ supplied blocks individually. Each block POVM is predetermined conditional on a private seed whose law is common to all parameters. It can vary with the seed, block index, $n$ and $h$, and may use an arbitrary measurable outcome space. The decision uses the seed and the entire classical record. Let $R_E(n,h)$ be the minimax risk for complete physical edge readout. For both alternatives,

$$
\begin{aligned}
E_E(h)&=\lim_{n\to\infty}\frac{-\log R_E(n,h)}{2n}
       =h^2 b_E+O(h^3),\\
\lim_{h\downarrow0}\frac{1}{h^2}\limsup_{n\to\infty}
       \frac{-\log R_{\rm prod}(n,h)}{2n}&=b_E,\qquad
b_E=\min_{\alpha,\ \kappa\in\mathbb R}\frac{I_{A_\alpha}(V_\alpha+\kappa X_\alpha)}8 .
\end{aligned}
$$

The minimum ranges over both orientation circles for $\alpha$ and over real slopes $\kappa$. The coefficient agrees with §3. Indeed $X_\alpha=r\sigma(q_\theta q_\theta^T-p_\theta p_\theta^T)$ is Frobenius orthogonal to $V_\alpha$, and $\|V_\alpha+\kappa X_\alpha\|_F^2=r^2(1+2\kappa^2)$. The positive entry band gives uniform coercivity, so the minimum is attained.

**Proof of the edge benchmark.** The classical positive path law gives a per-edge pair cost $I_A(B-A)/8+O(\|B-A\|_F^3)$ uniformly near the null by §3. A same-frame trial at $\delta=h$ costs $O(h^2)$. A pair of comparable cost satisfies $\|B-A\|_F=O(h)$ by Hellinger contraction to the first-transition marginal $M_{ij}/3$. In the centered plane the skew part of $N_\theta$ is the constant $J/2$, where $J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$. Thus for $B=M((\sigma',\phi),\delta)$ and $A=A_{(\sigma,\theta)}$ the skew difference has norm $r|\sigma'(1-\delta)-\sigma|/\sqrt2\ge r\delta/\sqrt2$. This forces $\delta=O(h)$, including for the one-sided alternative. Also $\|B-A_{(\sigma',\phi)}\|_F=r\delta$.

For a fixed orientation, $\langle N_\theta,N_\phi\rangle_F=\cos^2(\theta-\phi)$. Thus null matrices in the same circle have distance $r\sqrt2|\sin(\theta-\phi)|$, while opposite null orientations are separated by at least $r\sqrt2$ by their skew parts. The derivative has constant nonzero norm $r\sqrt2$. This gives a smooth embedded union of two disjoint circles, with no further null frame identifications. For the shortest angular displacement $t$ modulo $\pi$, $|\sin t|\ge2|t|/\pi$. A low-cost pair therefore has the same orientation and a unique shortest signed displacement $\kappa\delta=O(h)$ with bounded $\kappa$, since $\delta\ge h$. Hence $B-A=\delta(V_\alpha+\kappa X_\alpha)+O(\delta^2)$ uniformly on such pairs. This gives a lower bound $h^2 b_E-O(h^3)$ on the minimum pair cost per edge. A minimizing tangent realized at $\delta=h$ gives the matching upper bound. At fixed $h$ the net likelihood proof in §3 works for either compact alternative because the log path likelihood is uniformly Lipschitz and a matrix net has polynomial size. The binary Chernoff converse for any fixed pair gives equality of the edge minimax exponent with the minimum pair cost. [Chernoff, classical i.i.d. exponent](https://doi.org/10.1214/aoms/1177729330)

**Proof of the product converse.** Compress the effects to the 27-dimensional legal path space $\mathcal H$ and let $\mathcal K$ be the compact space of positive trace-one operators on $\mathcal H$. The POVM of block $i$ at seed $u$ has a trace measure $\tau_i^u$ and a density $e_i(u,y)\in\mathcal K$. For general measurable kernels take matrix-entry Radon–Nikodym derivatives of the joint operator measure $\nu(du)E_i^u(dy)$ relative to $\nu(du)\tau_i^u(dy)$, with $\nu$ the seed law. A countable dense set of quadratic forms gives positivity almost everywhere, and the trace identity gives trace one. Testing against seed events gives the identity first moment for almost every seed. Exceptional seeds can use the constant density $I_{\mathcal H}/27$. For each outcome event the resulting probability kernel agrees with the original for almost every seed by the same seed-event test. Products with the seed law then agree on rectangles and on the generated sigma algebra. Let $\mu_i^u$ be the pushforward of $\tau_i^u$ under $e_i$, so $\mu_i^u(\mathcal K)=27$ and $\int e\,d\mu_i^u(e)=I_{\mathcal H}$.

Fix $\alpha,\kappa$ and use the actual local pair $A=A_\alpha$, $B_h=M((\sigma,\theta+\kappa h),h)$. Put $D=V_\alpha+\kappa X_\alpha$, $a(e)=\mathrm{Tr}(e\rho_A^{(2)})$, $b(e)=\mathrm{Tr}(e\rho_{B_h}^{(2)})$ and $v(e)=\partial_h b(e)|_{h=0}$. The square roots of $a,b$ are norms of concatenated endpoint vectors after applying $e^{1/2}$. The positive entry band gives $\Delta=(\sqrt a-\sqrt b)^2=O(h^2)$ uniformly on $\mathcal K$. Differentiation and Cauchy–Schwarz give $v^2\le4a\sum_z\|e^{1/2}w'_z\|^2$. The identity first moment gives

$$
\int_{a>0}\frac{v^2}{a}\,d\mu_i^u\le4\sum_z\|w'_z\|^2=2I_A(D).
$$

The last identity is the path score variance. The two increments $D_{ij}/A_{ij}$ have conditional mean zero by the column sums of $D$. Each source is stationary uniform, so the increments have second moment $I_A(D)$ and are orthogonal. The single-block conditional affinity is $H_i(u)=\int\sqrt{ab}\,d\mu_i^u=1-\frac12\int\Delta\,d\mu_i^u$. Its negative log is $\frac12\int\Delta\,d\mu_i^u+O(h^4)$ uniformly. On $a\ge\varepsilon>0$, $\Delta/2=h^2v^2/(8a)+O_\varepsilon(h^3)$. On $a<\varepsilon$ use $\Delta=O(h^2)$. With $\overline\mu_{n,h}=n^{-1}\mathbb E_U\sum_i\mu_i^U$ this gives

$$
\frac{\mathbb E_U\sum_i(-\log H_i(U))}{nh^2}
\le \frac{2I_A(D)}8+O_\varepsilon(h)
   +O(\overline\mu_{n,h}\{a\le\varepsilon\})+O(h^2).
$$

Given the seed, tilt each coordinate to the probability density $\sqrt{ab}/H_i$ relative to $\tau_i^u$ and write $L=\sum_i\log(a/b)$ under the product tilt, on its common support. The conditional equal-prior binary error is $\frac12(\prod_i H_i)\mathbb E_*\exp(-|L|/2)$. Define $\sqrt{ab}\log^j(a/b)$ as zero on the axes for $j=1,2$. Uniformly for $a,b\ge0$,

$$
|\sqrt{ab}\log(a/b)-(a-b)|\le C\Delta,\qquad
\sqrt{ab}\log^2(a/b)\le C\Delta.
$$

For positive $a,b$, divide by $a$ and set $t=\sqrt{b/a}$. The numerators are $t^2-1-2t\log t$ and $4t(\log t)^2$, and dividing by $(1-t)^2$ gives bounded ratios at zero, one and infinity. The first numerator vanishes to order three at one, so the first bound improves to $O_\varepsilon(h^3)$ on $a\ge\varepsilon$. Normalization cancels the integral of $a-b$. For small $h$, the $H_i$ are uniformly bounded below, and tilted independence gives $\mathrm{Var}_* L=O(nh^2)$. Averaging the absolute conditional mean gives $\mathbb E_U|\mathbb E_* L|/(nh^2)\le O_\varepsilon(h)+O(\overline\mu_{n,h}\{a\le\varepsilon\})$. Without a cutoff the absolute conditional mean is uniformly $O(nh^2)$. The risk $R_\Pi$ of any protocol dominates the seed average of the conditional binary error for this fixed pair. Jensen's inequality, first in the tilt and then over the seed, gives

$$
-\log R_\Pi\le\log 2+\mathbb E_U\sum_i(-\log H_i(U))
                  +\tfrac12\mathbb E_U|\mathbb E_* L|+O(h\sqrt n).
$$

For a fixed common-frame pair this is $O(nh^2+h\sqrt n+1)$ uniformly in the protocols. For the fixed-contrast converse, choose $h_l\downarrow0$ approaching the outer upper limit and $n_l$ approaching the respective fixed-$h_l$ exponents to accuracy $o(h_l^2)$ with $n_l h_l^2\to\infty$. Choose protocols within a factor two of optimal risk. Along a subsequence their $\overline\mu_{n_l,h_l}$ converge weakly to a measure $\mu$ on $\mathcal K$. On each orientation circle the null span from §3 makes $a_\alpha(e)$ a nonzero analytic function for every $e$. Fubini gives $\mu\{a_\alpha=0\}=0$ on a dense full-measure set of angles on each circle. Fix such an angle and any slope. The chosen pair is fixed at each $h_l$ independently of its realized seed. The closed sets $\{a_\alpha\le\varepsilon\}$ have limiting upper masses at most $\mu\{a_\alpha\le\varepsilon\}$, which tend to zero. Apply the bounds at fixed $\varepsilon$ and then let $\varepsilon\downarrow0$. After division by $2n_l h_l^2$ the upper limit is at most $I_{A_\alpha}(D)/8$. Continuity at a minimizing angle with the slope held fixed gives $b_E$. The one-sided product risk dominates the fixed-contrast product risk by inclusion of $\delta=h$. Complete edge readout supplies the matching lower exponent for both classes.

## 6. A fixed projection with zero probability on the entire null

**Theorem 6.1 (A null-dark physical projection on sixteen blocks).** On one group of sixteen independently supplied stationary two-edge blocks, there is a fixed real rank-one projection $P_\eta$ supported in the endpoint tuple in which each block starts and ends at vertex 3. Its probability is zero at every null frame. On both orientation circles and for every $0<\delta\le1$, its probability is at least $c\delta^2$ for a constant $c>0$ independent of the frame and contrast.

**Proof.** Let $z=g_3=M_{33}$ and $g_j=\sqrt{M_{3j}M_{j3}}$, the positive physical return-path weights. Put $a=(1+2r)/3$ and

$$
u=\frac{r\sigma(1+\delta)\sin(2\theta)}{3},
\qquad v=\frac{r\sigma(1+\delta)\cos(2\theta)}{2\sqrt3},
\qquad b=\frac{r\sigma(1-\delta)}{2\sqrt3}.
$$

Expanding the two plane basis vectors gives $z=a+u$. The entries $M_{31},M_{13}$ are $(1-z)/2-v+b,(1-z)/2-v-b$, and $M_{32},M_{23}$ are $(1-z)/2+v-b,(1-z)/2+v+b$, respectively. Therefore

$$
g_1^2=((1-z)/2-v)^2-b^2,\quad
g_2^2=((1-z)/2+v)^2-b^2,\quad
v^2+\tfrac34u^2=\frac{r^2(1+\delta)^2}{12}.
$$

For $x=g_1^2/z^2$ and $y=g_2^2/z^2$, use the polynomials in the indeterminate $Z$

$$
\begin{aligned}
F(Z)&=(x+y+1)Z^2+(1-3a)Z+(3a^2-1)/2,\\
G(Z)&=3(Z-a)^2(1-Z)^2+(y-x)^2Z^4-(r^2/3)(1-Z)^2 .
\end{aligned}
$$

Here $(y-x)z^2=2(1-z)v$ and $(x+y)z^2=(1-z)^2/2+2(v^2-b^2)$. It follows that

$$
F(z)=\tfrac32 u^2+2(v^2-b^2)=2r^2\delta/3,\qquad
G(z)=\tfrac{r^2}{3}\big((1+\delta)^2-1\big)(1-z)^2.
$$

At $\delta=0$ the physical $z$ is a common root. In the whole band, $A_F=x+y+1>1$ and the constant term of $F$ is negative. Its roots satisfy $z_-<0<z_+$ and $F'(z_+)=\sqrt{4r^2+2A_F(1-3a^2)}>1$. By convexity, $0\le z-z_+\le2r^2\delta/3$. The bounds $|u|\le2r/3$, $|v|\le r/\sqrt3$ and $1/3\le z\le79/225$ imply $8/25\le Z\le9/25$, $|Z-a|\le3r/4$ and $|y-x|\le7r$ on $[z_+,z]$. Differentiating $G$ gives the uniform bound

$$
|G'(Z)|\le 6(3r/4)(7/10)^2+6(3r/4)^2(7/10)
             +4(7r)^2(9/25)^3+2r^2(7/10)/3<3r.
$$

It follows that $G(z_+)\ge r^2\delta[(2/3)(16/25)^2-2r]\ge r^2\delta/5$. At the negative root, $G(z_-)\ge(3a^2-r^2/3)(1-z_-)^2>1/4$. Use the Sylvester determinant $R(x,y)=\mathrm{Res}_Z(F,G)$, with four shifted descending coefficient rows of $F$ followed by two of $G$. Its root formula is $R=A_F^4G(z_+)G(z_-)$. Thus $R$ is zero on the null and at least $r^2\delta/20$ on the alternative. The determinant's four rows of degree at most one and two rows of degree at most two give total degree at most eight in $x,y$.

Homogenize by setting $\mathcal B(g_1,g_2,g_3)=g_3^{16}R(g_1^2/g_3^2,g_2^2/g_3^2)$. For each monomial $g_1^{2i}g_2^{2j}g_3^{16-2i-2j}$ take the word of sixteen successive intermediate vertices with these counts in the order $1,2,3$. Each symbol represents the legal block path $3\to j'\to3$ for that intermediate vertex $j'$. Put the monomial's real coefficient on that word to define $\eta$ in the fixed endpoint sector $z_*$. Different monomials give orthogonal physical words. The unnormalized group amplitude $w_{z_*}(M)$ is a tensor product of the block amplitudes, so

$$
\langle\eta,w_{z_*}(M)\rangle=3^{-8}\mathcal B(g_1,g_2,g_3).
$$

The lower bound for $R$ implies $\eta\ne0$. The group density is the orthogonal sum of the outer products of its endpoint vectors, so the projection $P_\eta=|\eta\rangle\langle\eta|/\|\eta\|^2$ has probability

$$
\pi(M)=\frac{3^{-16}|\mathcal B(g_1,g_2,g_3)|^2}{\|\eta\|^2}
\ \ge\ c\delta^2,\qquad c=\frac{3^{-48}r^4}{400\|\eta\|^2}.
$$

This uses $g_3\ge1/3$. On the null the overlap is exactly zero. The amplitude is real analytic in the parameters. Its squared overlap has the uniform expansion $\pi(M(\alpha,\delta))=\delta^2\lambda(\alpha)+O(\delta^3)$, with $\lambda(\alpha)\ge c$, by the exact zero and the quadratic lower bound.

## 7. A strict continuous-frame minimax gain from the group POVM

**Theorem 7.1 (Strict coherent gain over the complete edge and single-block benchmarks).** Use the full two-circle null and either alternative of §5 on independent, stationary, supplied length-two blocks. Set $m=16$. On each group of $m$ blocks apply the same physical POVM with effects $P_\eta$, $(I-P_\eta)|x\rangle\langle x|(I-P_\eta)$ for each legal group path word $x$, and the projector onto the illegal subspace. Let $R_{\rm coh}(n,h)$ be the minimax risk of the classical decision on $n$ such outcomes and $E_{\rm coh}(h)=\liminf_{n\to\infty}[-\log R_{\rm coh}(n,h)]/(2mn)$. There is an $\varepsilon_*>0$ for which

$$
E_{\rm coh}(h)\ge (b_E+\varepsilon_*)h^2-O(h^3),\qquad
\liminf_{h\downarrow0}\frac{E_{\rm coh}(h)}{h^2}>b_E.
$$

The projection, the group size and the readout are fixed independently of $h$ and of either frame. The comparison takes the sample size to infinity at specified $h$ before taking $h\downarrow0$. In the interval experiment $h$ is the known lower contrast threshold.

**Proof of the physical POVM and uniform support.** The sum of the legal path effects is $\Pi_{\rm legal}-P_\eta$. Adding the projection and $I-\Pi_{\rm legal}$ makes a POVM on the whole physical Hilbert space. It can be implemented by the projective measurement of $P_\eta$ followed on its complement by ordinary edge readout. Illegal words have zero probability. For a legal $x$ in sector $z'$ the good outcome, comprising no click and readout $x$, has unnormalized probability

$$
q_x(M)=|[(I-P_\eta)w_{z'}(M)]_x|^2,\qquad
\sum_x q_x(M)=1-\pi(M).
$$

On the null this is exactly the ordinary path law $p_M^E(x)$. To bound it across the whole band let $m_0=24/75$ and $m_1=79/225$ as in §1. All $g_j$ belong to $[m_0,m_1]$ and $A_F\le1+2(3m_1)^2<4$. The sum of the two roots is $2r/A_F$, so $|z_-|\le z_+\le9/25$. The derivative bound and the value at $z$ give $G(z_+)\le r^2(4/9+2r)$, since $(1+\delta)^2-1\le3$ and $1-z\le2/3$. Also

$$
G(z_-)\le 3(9/25+a)^2(1+9/25)^2+(7r)^2(9/25)^4<3.
$$

Consequently $0\le R\le4^4\cdot3r^2(4/9+2r)<1/15$. The $xy$ coefficient of the same Sylvester determinant is $-43234981123755226/27030487060546875$, which gives $\|\eta\|>1$. For a direct coefficient replay, work in $\mathbb Q[x,y]/(x^2,y^2)$, take the descending coefficient lists $f,g$ of $F,G$, and form the six rows $[0]^k+f+[0]^{3-k}$ for $k=0,\ldots,3$ and $[0]^k+g+[0]^{1-k}$ for $k=0,1$, where $[0]^k$ means a list of $k$ zeros and $+$ concatenates lists. In the signed determinant expansion sum the terms with exactly one $x$ and one $y$. This yields the stated coefficient. Each $3^8 w_{z_*}(x)$ is a product of sixteen $g_j$. Since every coordinate of $\eta$ is bounded by $\|\eta\|$, the relative amplitude correction in the selected sector satisfies

$$
\frac{|(P_\eta w_{z_*})_x|}{w_{z_*}(x)}
 \le (m_1/m_0)^{16}\frac{|R|}{\|\eta\|}
 < (9/2)(1/15)=3/10 .
$$

The projection has zero action in the other sectors. Thus $q_x(M)\ge(49/100)p_M^E(x)>0$ for every legal word across the full parameter band, even on the one-sided alternative far from its lower threshold. The finite alphabet and positive entry band give a common positive lower bound. The probabilities are analytic finite products and sums with the fixed projection. Their parameter derivatives and the derivatives of the good log probabilities are uniformly bounded by compactness.

**Proof of the local Chernoff gain.** For $A=A_\alpha$ and $B=M((\sigma,\theta+\kappa\delta),\delta)$ put $D=V_\alpha+\kappa X_\alpha$. Write $w'_{z'}$ for the group amplitude tangent at zero. The identity $P_\eta w_{z_*}(M(\alpha,0))=0$ for every $\theta$ kills the angular part of $w'_{z_*}$. Thus $\lambda=\|P_\eta w'_{z_*}\|^2=\lambda(\alpha)$ for every slope. For each good word the null probability is $p_x=w_{z'}(A)_x^2$ and the good tangent is $q'_x=2w_{z'}(A)_x[(I-P_\eta)w'_{z'}]_x$. The ordinary group score sums $2m$ martingale differences as in §5, yielding

$$
J_{\rm red}=\sum_x\frac{(q'_x)^2}{p_x}=J-4\lambda,\qquad
J=4\sum_{z'}\|w'_{z'}\|^2=2m I_A(D).
$$

For $0<s<1$ let $H_s(A,B)=\sum_x p_x^s q_x(B)^{1-s}$ on the good support. The special outcome has zero null probability. Extend continuously to $H_0=1-\pi(B)$ and $H_1=1$. In the expansion $q_x=p_x+\delta a_x+\delta^2 b_x+O(\delta^3)$ the coefficient sums are $\sum_x a_x=0$ and $\sum_x b_x=-\lambda$. Hence

$$
-\log H_s
=\delta^2\left[(1-s)\lambda+\tfrac12s(1-s)J_{\rm red}\right]+O(\delta^3).
$$

The remainder is uniform on the circles, $s\in[0,1]$ and bounded $\kappa$, by the positive good support and bounded derivatives. In particular the good likelihoods carry their original missing mass. The quadratic coefficient at $s=1/2-u$ is $J/8+u\lambda-u^2(J-4\lambda)/2$. On any fixed bounded slope set choose $\lambda_{\min}=\min_\alpha\lambda(\alpha)>0$, an upper bound $J_{\max}$ on $J$ and $u=\min(1/4,\lambda_{\min}/J_{\max})$. The positive increment over $J/8$ is at least $u\lambda_{\min}/2$, uniformly on that set.

**Proof of localization and minimax achievability.** Define $C(A,B)=\sup_{0<s<1}(-\log H_s(A,B))$. A same-frame trial at $\delta=h$ costs $O(h^2)$, by the local expansion uniform in $s$. Consider pairs in $C(A,B)\le C_0h^2$ for a fixed $C_0$ larger than the trial's upper coefficient. The squared Hellinger distance of the normalized laws including the special outcome is $2(1-H_{1/2})\le2C(A,B)$. Its special contribution alone is $\pi(B)\ge c\delta^2$, so $\delta=O(h)$. The good lists differ in Euclidean norm by $O(h)$, using $|p_x-q_x|\le2|\sqrt{p_x}-\sqrt{q_x}|$. The good list of $B$ differs from its own ordinary edge law by $O(\delta)$, by the bounded derivatives and equality at its null frame. The null good list is its ordinary edge law. Marginalization to the first physical edge of the group recovers $M_{ij}/3$ from the ordinary path law and is a fixed linear map. Thus $\|B-A\|_F=O(h)$ and the corresponding two null matrices are $O(h)$ apart. The exact orbit distances of §5 match the orientations and give a bounded slope by $\delta\ge h$. Applying the common tilt on this fixed slope set gives

$$
C(A,B)\ge \delta^2(2m b_E+u\lambda_{\min}/2)-O(\delta^3)
        \ge h^2(2m b_E+u\lambda_{\min}/2)-O(h^3).
$$

The infimum of all pair costs can be taken over the localized range since that range contains the trial pair.

For $n$ independent group outcomes, decide alternative on a special click. On all-good records compare the two maximal likelihoods on nets of mesh $n^{-2}$ in the angular parameters, and also in the alternative contrast for the interval experiment. The centers are in their hypothesis classes. A true parameter's nearest point changes every all-good log likelihood by at most $\epsilon_n=O(n^{-1})$ uniformly. Under a true null, an error requires the likelihood ratio $Q^n/P^n$ of some opposite net law against the truth to be at least $e^{-\epsilon_n}$. Markov's inequality at power $1-s$ gives $e^{(1-s)\epsilon_n}H_s^n$. Under a true alternative, the corresponding bound uses $(P^n/Q^n)^s$ on all-good records and integrates against their actual subprobability law, giving $e^{s\epsilon_n}H_s^n$. Optimizing each pair's tilt and summing over the opposing net gives a worst-case risk at most

$$
\max(|\mathcal N_0|,|\mathcal N_1|)\exp\{\epsilon_n-n\inf_{A,B}C(A,B)\}.
$$

There are $O(n^2)$ points per fixed-contrast class and $O(n^4)$ for the interval alternative. The net overhead divided by $2mn$ tends to zero. The resulting per-edge gain in the theorem holds with $\varepsilon_*=u\lambda_{\min}/(4m)>0$. The same bound gives the comparison along joint local limits with $\log n=o(nh^2)$.

## 8. Scope and provenance of the continuous-frame release

Theorem 7.1 resolves the question in §4 of whether an unrestricted collective test can strictly exceed the complete edge leading coefficient for the fixed supply of independent two-edge blocks. The exact unrestricted minimax exponent at fixed contrast, existence of its full limit, equality to the least-favorable pairwise quantum Chernoff exponent, and the exact optimal small-contrast coefficient remain open. The continuous-frame Gram approach for a contiguous stationary block still leaves an intermediate spectral estimate open. With within-class Gram eigenvalues $\lambda_i,\mu_j$ and cross-Gram coordinates $C'_{ij}$ in their eigenbases, the estimate asks whether the cumulative cross-energy $\sum_{\lambda_i+\mu_j\le e^{-sT}}|C'_{ij}|^2$ decays at rate at least $E_{\rm pair}(h)+s$ per edge for each $0<s<E_{\rm pair}(h)$. Here $T$ is the path length and $E_{\rm pair}(h)$ is the least-favorable pairwise collective exponent in that experiment. The small-$s$ range outside the available spectral bounds remains unresolved. The asymmetric error tradeoff also remains open. The arbitrary-segmentation extension of the continuous-frame gain is ongoing. The fixed-pair segmentation bound of Theorem 2.1 and the fixed supplied length-two result of Theorem 7.1 address different experiments.

Theorem 5.1 uses the 1 December 2026 proof *The sharp small-contrast exponent for predetermined measurements on two-edge MPS blocks* (SHA-256 `cce7b3e4b9b053a2071f00a14198f7b6d7c7fe3518f61ed533b9a57e6e927760`) and its independent audit (`45575c5a25993b89ac2b49617d8ad53b1507d93de6a7953c0d0cca2540390364`). The proof extends the repeated single-block result of [the preceding release](https://github.com/the-omega-institute/trureturing-source-theories/pull/135).

Theorems 6.1 and 7.1 use the 1 December 2026 proofs *An explicit fixed-group effect annihilating the entire MPS null orbit* (SHA-256 `e24c31cf1091c8b91410f74fb430836862950369d10836913fbac5de345e8b03`) and *An exact null-dark effect strictly improves the continuous-frame MPS testing exponent* (`8ae55370b7bf75d3dbe65846c5cb135861583cb47d8b67af00c3a92960747b99`). The Pro review (`2acb0af9c3cf3a8a207cd08609e1064548b34058eec5d6ddb0b23c60ecbebec1`) verified the polynomial effect and local gain and called for explicit orbit embedding and uniform likelihood regularity for the composite claim. The proof adds the exact null orbit distances and the bounded log derivatives. The independent Codex audit (`14feff056339d22b3924187b5a3466348239049125e6f2dd9ab2f71c6de864e7`) verified the resulting argument and proved the full-band good support estimate used for the interval alternative.

## 追加锚（本行以下为增补区）
## 9. Complete edge readout under deterministic segmentation

Use the stationary physical states of §1 and the two orientation circles of §5. The null is $\mathcal A=\{A_\alpha\}$ with $A_\alpha=M(\alpha,0)$. Write $\mathcal B_h$ for either $\{M(\beta,h)\}$ or $\{M(\beta,\delta):h\le\delta\le1\}$, with the frame ranging over both circles. Each hypothesis selects one frame for the entire experiment. The two frames in a testing pair are independent choices. The contrast or lower threshold $h$ is known to the test.

The deterministic schedule supplies a tensor product of independent stationary blocks of positive integer lengths $\ell_b$, all with the same transition matrix. Define

$$
T=\sum_b\ell_b,\qquad W_2=\sum_b\lfloor\ell_b/2\rfloor,\qquad
L=\sum_{b:\ell_b\ge2}\ell_b,\qquad n=T-L .
$$

Here $n$ counts the true length-one blocks. The integer inequalities $2\lfloor\ell/2\rfloor\le\ell\le3\lfloor\ell/2\rfloor$ for $\ell\ge2$ give $2W_2\le L\le3W_2$. Write $R_E(T,h)$ and $R_Q(T,h)$ for the minimax risks with complete physical edge readout and unrestricted collective measurement. As in §5, the risk minimizes the maximum of the two worst classwise errors, with randomized decisions allowed. Write $E_X(T,h)=-T^{-1}\log R_X(T,h)$. All logarithms are natural. For two laws $p_A,p_B$ use affinity $H(s)=\sum_x p_A(x)^s p_B(x)^{1-s}$, with the null to power $s$.

**Theorem 9.1 (Uniform edge benchmark).** For either choice of $\mathcal B_h$, uniformly over deterministic schedules and all sufficiently small $h>0$,

$$
E_E(T,h)=b_Eh^2+O\!\left(h^3+\frac{h}{\sqrt T}+\frac{\log(T+1)}{T}\right),
\qquad b_E=\frac18\min_{\alpha,\ \kappa\in\mathbb R}I_{A_\alpha}(V_\alpha+\kappa X_\alpha)>0,
$$

where $I_A(U)=\frac13\sum_{ij}U_{ij}^2/A_{ij}$ and $X_\alpha,V_\alpha$ are as in §5.

**Proof.** Use $\pi=\mathbf1/3$, $P=\pi\mathbf1^T$, and entry bounds $a=23/75$, $b=27/75$, which contain the tighter band of §1. Every positive power of a transition matrix has entries in $[a,b]$ because its columns are convex combinations of columns of the original matrix. Set $K_s=A^{\odot s}\odot B^{\odot(1-s)}$ with entrywise products and powers. Its entries are in $[a,b]$ and its column sums are at most one by Hölder's inequality. Complete edge readout gives the stationary path law of §1 on each true block, so $H_E(s)=\prod_b\mathbf1^T K_s^{\ell_b}\pi$. At $s=1/2$ the loss of column $j$ is

$$
1-\sum_i(K_{1/2})_{ij}
=\frac12\sum_i(\sqrt{A_{ij}}-\sqrt{B_{ij}})^2
\ge\frac{1}{8b}\sum_i(A_{ij}-B_{ij})^2.
$$

Start each block at $\pi$ and normalize after each transfer. Every input probability column has coordinates at least $a$ because the entries of $K_s$ are at least $a$ and the mass multiplier is at most one. Thus, with $c_0=a/(8b)$,

$$
-\log H_E(1/2)\ge T c_0\|A-B\|_F^2. \tag{9.1}
$$

For fixed $K>0$, pairs with $\|A-B\|_F\le Kh$ have a uniform local description. The skew part of $M((\sigma,\theta),\delta)$ on the reference plane has off-diagonal entries $r\sigma(1-\delta)/2$ and $-r\sigma(1-\delta)/2$. Hence $\|A-B\|_F\ge r\delta/\sqrt2$ for either pair of orientations, and nulls of opposite orientation have distance at least $\sqrt2 r$. Within one orientation, $\langle N_\theta,N_{\theta'}\rangle_F=\cos^2(\theta'-\theta)$, so the distance between null matrices is $\sqrt2 r|\sin(\theta'-\theta)|$. Since $\|M(\beta,\delta)-A_\beta\|_F=r\delta$, a local pair has $\delta=\tau h$ with bounded $\tau\ge1$. For sufficiently small $h$ the orientations agree and the shortest angle displacement modulo $\pi$ is unique and equals $\kappa h$ with bounded $\kappa$. The fixed-contrast case has $\tau=1$. Uniformly on these ranges,

$$
B=M((\sigma,\theta+\kappa h),\tau h)=A_\alpha+hU+O(h^2),
\qquad U=\tau V_\alpha+\kappa X_\alpha .
$$

Here $X_\alpha=r\sigma(q_\theta q_\theta^T-p_\theta p_\theta^T)$ and $\|V_\alpha+\kappa X_\alpha\|_F^2=r^2(1+2\kappa^2)$. The entry band gives coercivity in $\kappa$ and positivity of the minimum defining $b_E$. Compactness of the circles then gives attainment. Homogeneity gives $I_A(U)\ge8\tau^2 b_E$.

Put $\Delta=B-A$ and $c_s=s(1-s)/2$. Uniformly in $0\le s\le1$ the entrywise Taylor expansion is $K_s=A+(1-s)\Delta-c_s\Delta^{\odot2}/A+O(h^3)$, with entrywise division. Both row and column sums of the exact $\Delta$ vanish. Hence those of $K_s$ are $1+O(h^2)$. For a probability column $v$ put $\Phi(v)=K_s v/(\mathbf1^TK_s v)$. On a mass-zero difference $v-w$, subtracting $a\mathbf1\mathbf1^T$ from $K_s$ gives $\|K_s(v-w)\|_1\le(1-3a)\|v-w\|_1$. The difference of the two normalizing factors is at most $Ch^2\|v-w\|_1$ by the column sums, and each factor is at least $1-Ch^2$. Subtracting the normalized vectors then gives Lipschitz constant at most $(1-3a+Ch^2)/(1-Ch^2)$, uniformly below one for small $h$. The row sums give $\Phi(\pi)=\pi+O(h^2)$. Every iterate from $\pi$ stays $O(h^2)$ from $\pi$, uniformly in its position in a block. The corresponding mass multiplier differs from $\mathbf1^TK_s\pi$ by $O(h^4)$ by the column sums on a mass-zero difference. The expansion gives $\mathbf1^TK_s\pi=1-c_sh^2I_A(U)+O(h^3)$. Summing the logs of the multipliers over all physical edges yields

$$
-\frac1T\log H_E(s)=c_sh^2I_A(U)+O(h^3). \tag{9.2}
$$

The remainder is uniform in the schedule, in $s$, and on bounded local parameter ranges.

For the likelihood comparison used below, suppose the log likelihood of every record used in the comparison is $O(N)$-Lipschitz in angle on each circle and in contrast for the interval alternative. Here $N$ is the number of physical edges used, or the number of singleton observations when those are the only data. Nets of mesh $(N+1)^{-2}$ with centers in the classes have $O((N+1)^2)$ points for a fixed contrast or the null and $O((N+1)^4)$ for the interval alternative. The closest point in the true class approximates the exact log likelihood within $\epsilon_N=O((N+1)^{-1})$. Compare the two maximum net likelihoods with fixed tie breaking. An error requires some opposing net likelihood at least $e^{-\epsilon_N}$ times the true likelihood. For each such event, apply Markov's inequality under a true null to power $1-s$ of the opposing-to-true likelihood ratio and under a true alternative to power $s$. Each contribution is at most $e^{\epsilon_N}H(s)$ with the truth and opposing net point as the pair. The tilt in this bound may depend on the pair because the decision itself uses only likelihoods. A union bound supplies the net-size factor. If any outcomes are assigned to the alternative immediately because they have zero null probability, the calculation on the retained records uses their original probabilities, including the alternative subprobability. For $0<s<1$ those retained records give the full affinity.

For complete paths the log derivatives per edge are bounded by the entry band. Use the comparison with $N=T$ and $s=1/2$. For $K$ with $c_0K^2\ge b_E+1$, equation (9.1) gives cost at least $(b_E+1)h^2$ per edge outside the local range. Inside it, (9.2) and $I_A(U)\ge8b_E$ give cost at least $b_Eh^2-O(h^3)$ per edge. Thus $E_E(T,h)\ge b_Eh^2-O(h^3+\log(T+1)/T)$.

For the converse choose a minimizing $(\alpha,\kappa)$ for $b_E$ and the actual alternative $M((\sigma,\theta+\kappa h),h)$. By (9.2), its optimized edge cost $C_E=-\min_s\log H_E(s)$ equals $T(b_Eh^2+O(h^3))$. For any strictly positive pair of laws let $Z=\log(p_A/p_B)$ and tilt by the normalized mixed weight at a minimizing $s$. The derivative of $\log H(s)$ is the tilted mean of $Z$. It is zero at an interior minimum, nonnegative at $s=0$, and nonpositive at $s=1$. The ratio of the pointwise minimum to the mixed weight is $\exp[-s Z_+-(1-s)(-Z)_+]$. On $|Z-\mathbb E_s Z|\le2\sigma_Z$, with $\sigma_Z$ the tilted standard deviation, the penalty in this exponential is at most $2\sigma_Z$ in all three cases. Chebyshev gives probability at least $3/4$ for the event, or one when $\sigma_Z=0$. The equal-prior error for optimized cost $C_{\rm pair}$ is therefore at least

$$
e(A,B)\ge\tfrac38\exp[-C_{\rm pair}-2\sigma_Z]. \tag{9.3}
$$

For the edge pair the tilted blocks are independent. Inside a block the tilted transition has columns $(K_s)_{ij} f_i/\sum_k(K_s)_{kj} f_k$, with $f_i>0$ the total remaining path weight from destination $i$. Each column contains a common component of mass $a/b$ distributed as $f/\sum_i f_i$. Conditional expectation across a step contracts oscillation by at most $1-a/b$. Each edge increment of $Z$ is bounded by $L_0=\max_{ij}|\log(A_{ij}/B_{ij})|=O(h)$, and the uniform initial factors cancel. At lag $k\ge1$ the conditional mean of the later increment given the earlier destination has oscillation at most $2L_0(1-a/b)^{k-1}$. The tilted Markov property and centering the earlier increment thus bound the absolute covariance by $4L_0^2(1-a/b)^{k-1}$. Summing within the blocks gives $\sigma_Z^2\le CTh^2$. The minimax risk dominates the equal-prior error of this pair. Equation (9.3) gives $E_E(T,h)\le b_Eh^2+O(h^3+h/\sqrt T+1/T)$ and proves the claimed benchmark.

## 10. A uniform gain at positive window density

**Theorem 10.1 (Buffered sixteen-window POVM).** Fix $0<\omega\le1/2$. For either choice of $\mathcal B_h$ there are $h_\omega>0$, $\varepsilon_\omega>0$ and a single tilt $s_\omega\in[1/4,1/2)$ such that, if $W_2\ge\omega T$, $T\ge36/\omega$ and $0<h<h_\omega$, the physical POVM below has affinity satisfying

$$
-\frac1T\log H_{\rm buf}(s_\omega;A,B)\ge(b_E+\varepsilon_\omega)h^2
\qquad(A\in\mathcal A,\ B\in\mathcal B_h).
$$

The POVM uses the projection of Theorem 6.1 on sixteen middle windows with two buffer windows per group. Its design depends on the schedule and is common to all contrasts and frames. There is a composite test on its record with worst-case error at most

$$
C(T+1)^p\exp[-T(b_E+\varepsilon_\omega)h^2+C/T],
\qquad
p=\begin{cases}2&\text{for fixed contrast},\\4&\text{for the interval alternative}.\end{cases}
$$

Write $E_{\rm buf}$ for the exponent of the stated test's worst-case error, so $E_Q\ge E_{\rm buf}$. Along any schedule sequence with $W_2\ge\omega T$ eventually, at each fixed $0<h<h_\omega$,
$\liminf_{T\to\infty}E_{\rm buf}(T,h)\ge\limsup_{T\to\infty}E_E(T,h)+\varepsilon_\omega h^2/2$.
In a joint limit $T\to\infty$, $h\downarrow0$ with this density bound and $\log(T+1)=o(Th^2)$, the edge exponent divided by $h^2$ tends to $b_E$ and $\liminf E_{\rm buf}(T,h)/h^2\ge b_E+\varepsilon_\omega$.

**Proof of the POVM and likelihood regularity.** Tile each true block by consecutive disjoint two-edge windows and read any remaining last edge in the physical edge basis. Measure each window's ordered endpoints with projectors diagonal in its legal physical basis, retaining the intermediate-vertex coherence. For each consistent record $y$ of endpoints and remaining edges the law is

$$
m_M(y)=3^{-N_{\rm b}}\prod_{\text{windows}}(M^2)_{ij}
                          \prod_{\text{remaining edges}}M_{ij}, \tag{10.1}
$$

where $N_{\rm b}$ counts the true blocks and each $j$ is a source and $i$ a destination. Adjacent windows in a true block share one recorded vertex. At a true reset the two vertices are separate even if their labels agree. The record includes the final singleton edge of each odd block and the edge of every true length-one block.

In each true block the record fixes its two outer endpoints, so one rank-one summand from §1 survives. Its path coordinates factor into $\sqrt{M_{ik}M_{kj}}$ for intermediate vertex $k$ in each window, times scalars for the stationary start and the recorded remaining edges. The intermediate vertices range over a Cartesian product. Squaring the norm gives (10.1), and normalizing gives a tensor product of bridge vectors

$$
\psi_M(i,j)_k=\sqrt{\frac{M_{ik}M_{kj}}{(M^2)_{ij}}},\qquad k=1,2,3 . \tag{10.2}
$$

This factorization of the projected physical state holds inside a true block and across resets. Conditional on $y$, full edge readout has the product of the squared bridge coordinates.

Set $m=16$ and list the windows chronologically. Use $G=\lfloor W_2/(m+2)\rfloor$ complete groups of $m+2$ consecutive windows in this list, reading any incomplete group in full. Fully read the first and last windows of every complete group. Mark a group if all $m$ middle windows have endpoints $(3,3)$, and fully read the middle windows in every unmarked group. In a marked group identify its physical bridge-word basis with the ordered intermediate-vertex words $x\in\{1,2,3\}^m$. Apply $D=P_\eta$ of Theorem 6.1 in this basis with good effects $(I-D)|x\rangle\langle x|(I-D)$. They sum with $D$ to the sector identity. The outcome of $D$ is a click. Conditioning on the projective record defines one physical POVM, completed by the projector on the common unused physical subspace. Every outcome, including a click, retains the endpoint, remaining-edge and buffer records. The middle-window effects can act jointly on their sixteen windows even when those windows belong to different true blocks.

Write $g_j=\sqrt{M_{3j}M_{j3}}$ and $w_M=\psi_M(3,3)^{\otimes m}=g^{\otimes m}/\|g\|^m$. The selected tuple in §6 on sixteen independent two-edge blocks has amplitude $3^{-m/2}g^{\otimes m}$. The normalization here differs by a positive scalar, so $Dw_A=0$ throughout the null. The resultant bound and word convention of Theorem 6.1 give $|\langle\eta,g^{\otimes m}\rangle|\ge g_3^{16}r^2\delta/20$. Since $g_3\ge1/3$ and $\|g\|^2=(M^2)_{33}\le b$, the conditional click probability is at least $c_*\delta^2$, with $c_*=3^{-32}r^4/(400\|\eta\|^2b^{16})>0$.

The relative amplitude correction $|(Dw_M)_x|/(w_M)_x$ is invariant under the same scalar change. The full-band bound in §7 is less than $3/10$, so every conditional good probability satisfies

$$
|[(I-D)w_M]_x|^2\ge \frac{49}{100}(w_M)_x^2
\qquad (0\le\delta\le1,\ \sigma=\pm1).
$$

This bound includes high contrast in the interval alternative. The good conditional factors are analytic on each circle and have a common positive lower bound since $m$ is fixed and each ordinary bridge probability is at least $a^2/b$. Their angular and contrast log derivatives are bounded by compactness. The unmodified factors from (10.1)–(10.2) have bounded log derivatives as well. There are $O(T)$ factors per good record, so its log likelihood is uniformly $O(T)$-Lipschitz. On the null the probability of every good record equals that of its corresponding full-edge path. Under the alternative the good record law carries the original subprobability mass after removing clicks.

**Proof of the affinity gain for local pairs.** For a local pair of §9 let $w=w_A$ and $\dot w=\partial_h w_{B_h}|_{h=0}$ for $B_h=M((\sigma,\theta+\kappa h),\tau h)$. Set $J=4\|\dot w\|^2$ and $\lambda=\|D\dot w\|^2$. Differentiating $Dw_A=0$ along the null circle kills the angular contribution. Thus $\lambda=\tau^2\|D\partial_\delta w_{M(\alpha,\delta)}|_{\delta=0}\|^2\ge\tau^2c_*$ by dividing the conditional click bound by $\delta^2$ and taking $\delta\downarrow0$.

The conditional null probabilities $p_x=w_x^2$ are positive. The derivatives of the ordinary and good alternative probabilities at zero are $2w_x\dot w_x$ and $2w_x[(I-D)\dot w]_x$. The squared derivatives divided by $p_x$ sum to $J$ and $J-4\lambda$, respectively. The good mass is $1-\lambda h^2+O(h^3)$ by orthogonality and normalization of $w_{B_h}$. A click has zero null probability and contributes zero at an interior tilt. Expanding $\sum_x p_x(1+(q_x-p_x)/p_x)^{1-s}$ for the ordinary or good alternative probabilities $q_x$ gives the conditional marked affinities

$$
\begin{aligned}
F_E(s)&=1-c_sJh^2+O(h^3),\\
F_D(s)&=1-\big[(1-s)\lambda+c_s(J-4\lambda)\big]h^2+O(h^3),\\
\frac{F_D(s)}{F_E(s)}&=1-(1-s)(1-2s)\lambda h^2+O(h^3). \tag{10.3}
\end{aligned}
$$

The mass change gives the linear term in $q_x-p_x$. Positivity, finite dimension and bounded $\kappa,\tau$ give uniform remainders for both circles and $s\in[1/4,1/2]$. For fixed $u\in(0,1/4]$, set $s=1/2-u$. Since $(1-s)(1-2s)\ge u$, for sufficiently small $h$ the ratio in (10.3) is at most $1-\gamma h^2$ with $\gamma=uc_*/2$.

Let $E_j$ be the mark of group $j$, and let $\nu_s$ be the probability obtained by normalizing the mixed weights $(p_A^E)^s(p_B^E)^{1-s}$ of the original full paths. Its $y$ marginal is proportional to $m_A(y)^s m_B(y)^{1-s}$ times the full conditional edge affinity. The conditional affinities factor over bridges and groups by (10.2), and all unmodified factors cancel in the conditional ratio. Thus

$$
\frac{H_{\rm buf}(s)}{H_E(s)}
=\mathbb E_{\nu_s}\prod_{j=1}^G
 \left[1+\left(\frac{F_D(s)}{F_E(s)}-1\right)\mathbf1_{E_j}\right]. \tag{10.4}
$$

All marks have the same conditional ratio since their ordered middle endpoints are all $(3,3)$. The expectation retains the original tilted path law, including every remaining edge and reset.

To bound the correlated marks, concatenate the true paths with one auxiliary transition $P$ between successive blocks. This encodes each independent uniform start and introduces zero physical edges. The unnormalized $\nu_s$ weight then has initial column $\pi$, factors $K_s$ on the physical edges and factors $P$ on auxiliary edges. Every factor has entries in $[a,b]$. Given all other vertices, any prescribed value at one vertex has conditional probability at least $q=(a/b)^2/3$, by comparing the products of its at most two incident factors for the three possible values. The initial uniform factor cancels for the first vertex. Averaging preserves this bound when the conditioning fixes a subset of the other vertices.

The span of a group runs from the source of its first buffer to the destination of its last buffer in the augmented path. Every middle endpoint lies strictly inside, including when a reset or singleton intervenes. Distinct spans have disjoint interiors, and the other groups' marks are measurable outside a given interior. Conditional on that exterior, including both boundary vertices, prescribe label $3$ at the at most $2m$ distinct middle endpoints one at a time. This gives $\nu_s(E_j\mid\text{exterior})\ge\rho$ with $\rho=q^{2m}$. Applying conditional expectation to each nonnegative factor in (10.4) in turn yields

$$
H_{\rm buf}(s)\le H_E(s)(1-\rho\gamma h^2)^G
              \le H_E(s)e^{-\rho\gamma Gh^2}. \tag{10.5}
$$

**Proof of localization and the common tilt.** Keep the first physical edge of each buffer as a marginal of the entire POVM. It has the law of those edges in the full path because summing over other outcomes preserves the endpoint and buffer record probabilities from (10.1)–(10.2). The first selected source has law $\pi$. Between successive selected edges in the same true block, at least the second edge of the earlier buffer is unobserved in this marginal. A gap of $k\ge1$ unobserved physical edges contributes $M^k$ from the previous destination to the next source. Across a true reset the gap contributes $P$ by independent stationarity. The half-tilt affinity of the marginal thus has factors $K_{1/2}$ on selected edges and $\sqrt{A^k\odot B^k}$ or $P$ on gaps, with entrywise square root. They have entries at least $a$ and column sums at most one. The normalized input to each selected edge has coordinates at least $a$. Using the deficit from (9.1) at the $2G$ selected edges bounds the marginal negative log affinity below by $2Gc_0\|A-B\|_F^2$. By Cauchy–Schwarz, summing probabilities over the fibers of a coarsening raises half affinity. The buffer records are present even on clicks, so this marginal coarsens the full law and gives

$$
-\log H_{\rm buf}(1/2)\ge 2Gc_0\|A-B\|_F^2. \tag{10.6}
$$

Put $g_\omega=\omega/[2(m+2)]$. The assumed $T$ gives $G/T\ge g_\omega$. On good outcomes Hölder's inequality gives $H_{\rm buf}(s)\le H_{\rm buf}(1/2)^{2s}$ for $1/4\le s\le1/2$ using alternative good mass at most one. Choose $K$ so that $g_\omega c_0K^2\ge b_E+1$. For $\|A-B\|_F>Kh$, (10.6) then gives $-T^{-1}\log H_{\rm buf}(s)\ge(b_E+1)h^2$ throughout this tilt interval, for all frames and contrasts in the two experiments.

For $\|A-B\|_F\le Kh$, put

$$
d_\omega=g_\omega\rho c_*/2,\qquad
u_\omega=\min(1/4,d_\omega/(8b_E)),\qquad
s_\omega=1/2-u_\omega,\qquad
\varepsilon_\omega=\min(1/2,d_\omega u_\omega/4).
$$

Equations (9.2) and (10.5), with $I_A(U)\ge8b_E$ and $\gamma=u_\omega c_*/2$, give

$$
-\frac1T\log H_{\rm buf}(s_\omega)
\ge h^2[(1-4u_\omega^2)b_E+d_\omega u_\omega]-C_\omega h^3
\ge h^2[b_E+d_\omega u_\omega/2]-C_\omega h^3 .
$$

Choose $h_\omega$ small enough to absorb the remainder and enforce the local estimates uniformly. This proves the pair bound at the same tilt for all pairs. The displayed guaranteed $\varepsilon_\omega$ is of order $\omega^2$ as $\omega\downarrow0$.

Decide alternative on any click. On all-good records apply the likelihood comparison of §9 with $N=T$ and tilt $s_\omega$. The log regularity holds across the full band, and the alternative bound uses the unnormalized good law. This proves the stated risk. Shrink $h_\omega$ so that the edge upper bound's $O(h^3)$ term is at most $\varepsilon_\omega h^2/2$. As $T\to\infty$ at fixed such $h$, the other terms vanish and yield the fixed-contrast gap. For the joint limit, divide the bounds by $h^2$ and use $h\sqrt T\to\infty$ from $\log(T+1)=o(Th^2)$.

## 11. Vanishing window density and true singletons

**Theorem 11.1 (Singleton exponent and finite-sample converse).** For either choice of $\mathcal B_h$, define the one-edge composite Chernoff cost

$$
c_1(h)=\min_{A\in\mathcal A,\ B\in\mathcal B_h}
  \left[-\min_{0\le s\le1}\log\sum_{i,j}
       (A_{ij}/3)^s(B_{ij}/3)^{1-s}\right].
$$

There is a constant $C$ uniform over all schedules and $0<h\le1$ such that

$$
\frac{n}{T}c_1(h)-C\frac{\log(n+2)}{T}
\le E_E(T,h)\le E_Q(T,h)
\le\frac{n}{T}c_1(h)+C\frac{h^2L+h\sqrt n+1}{T}. \tag{11.1}
$$

In particular,

$$
0\le E_Q(T,h)-E_E(T,h)
\le C'\left(h^2\frac{W_2}{T}+\frac{h}{\sqrt T}+\frac{\log(T+1)}{T}\right). \tag{11.2}
$$

If $W_2/T\to0$ and $h$ is fixed, both exponents converge to $c_1(h)$ for every $0<h\le1$. Also $c_1(h)=b_Eh^2+O(h^3)$ as $h\downarrow0$. In a joint limit with $W_2/T\to0$, $h\downarrow0$ and $\log(T+1)=o(Th^2)$, both exponents divided by $h^2$ converge to $b_E$. When $W_2=0$ the exact identity $R_Q(T,h)=R_E(T,h)$ holds for every $T$ and contrast.

**Proof.** The one-edge density in §1 is diagonal with probabilities $M_{ij}/3$. The $n$ true singleton blocks give independent identical draws of this law and are independent of the remaining physical blocks under each parameter. When all blocks are true singletons, every collective POVM outcome law is the stochastic postprocessing of the common edge-basis record given by the diagonal entries of the effects. These entries are nonnegative and sum to one at each basis record. This proves exact equality of the risks.

For a general schedule fix a pair and write $p_x,q_x$ for its singleton product probabilities. Let $e_1(n)$ be the pair's optimal equal-prior error on that product, and $e_L$ its optimal equal-prior collective error on the remaining blocks. Pinch any binary effect in the singleton basis. This preserves both testing probabilities because the supplied densities are block diagonal in that basis. Given singleton record $x$, write $u_x,v_x$ for the two errors of the resulting effect on the remaining states. Then $p_xu_x+q_xv_x\ge\min(p_x,q_x)(u_x+v_x)\ge2\min(p_x,q_x)e_L$. Dividing by two and summing shows that

$$
e_Q(A,B;T)\ge 2e_1(n)e_L . \tag{11.3}
$$

This comparison allows the collective effect on the other blocks to depend on the entire singleton record.

Compactness and strict positivity give a minimizing pair for $c_1(h)$ at each $h$. This pair has $\|A-B\|_F\le Ch$ uniformly for $0<h\le1$. Indeed its one-edge half-tilt cost is at least $\|A-B\|_F^2/(24b)$ by the column deficit at input $\pi$ and $-\log t\ge1-t$. A same-frame trial $B=M(\alpha,h)$ has optimized cost at most $Ch^2$ by Taylor's formula on the positive band uniformly in $s$. The trial's linear term in the affinity sums to zero since $B-A=hV_\alpha$ has zero column sums. The affinity is at least $3a$, which gives the same quadratic upper bound for the negative log throughout $0<h\le1$. For the minimizing pair the singleton log likelihood increments are bounded by $Ch$. Their tilted law is a product and the variance of the sum is at most $Cnh^2$. Apply (9.3) with optimized cost $n c_1(h)$ to obtain

$$
e_1(n)\ge\tfrac38\exp[-n c_1(h)-Ch\sqrt n].
$$

This includes $n=0$ with $e_1(0)=1/2$.

For the remaining physical states, the root fidelity in a true block is the sum of the overlaps of the unnormalized endpoint amplitudes. Indeed the common endpoint sectors are orthogonal, and in a rank-one sector with amplitudes $v_A,v_B$ the trace of $\sqrt{\sqrt{\rho_A}\rho_B\sqrt{\rho_A}}$ is $|\langle v_A,v_B\rangle|$. The coordinates are positive on legal paths. By §1 the sum in a block of length $\ell$ is $\mathbf1^TK_{1/2}^{\ell}\pi$. Multiplicativity gives root fidelity

$$
F=\prod_{b:\ell_b\ge2}\mathbf1^TK_{1/2}^{\ell_b}\pi .
$$

The Fuchs–van de Graaf bound on trace distance gives equal-prior error $e_L\ge(1-\sqrt{1-F^2})/2\ge F^2/4$, including $F=1$.

Each column of $K_{1/2}$ loses at most $\|A-B\|_F^2/(8a)$ by the squared-root difference formula and the lower entry bound. Each column sum lies in $[3a,1]$, as does every normalized mass multiplier, which is a convex combination of these column sums. On this interval $-\log t\le(1-t)/(3a)$. Summing over the $L$ physical edges gives $-\log F\le CL\|A-B\|_F^2$. For the minimizing pair, $e_L\ge\frac14\exp[-CLh^2]$, also valid for the empty remainder. Equation (11.3) and the composite risk's lower bound by the equal-prior error of this pair give the upper bound on $E_Q$ in (11.1).

For the lower bound on $E_E$ use only the true singleton observations. Their likelihood is positive with log derivatives bounded by $Cn$. Apply the likelihood comparison of §9 with $N=n$ and use each pair's optimizing tilt in its Markov bound. Its cost on $n$ draws is at least $n c_1(h)$. This gives the lower bound, which is valid for $n=0$ by random guessing. The middle inequality holds because edge readout is an allowed collective protocol. Equation (11.2) follows from $L\le3W_2$ and $n\le T$.

For the expansion of $c_1$, its minimizing pair is in the bounded local range of §9 as $h\downarrow0$. The $T=1$ case of (9.2) at half tilt and $I_A(U)\ge8b_E$ give $c_1(h)\ge b_Eh^2-O(h^3)$. The minimizing tangent pair of Theorem 9.1 with $\delta=h$ gives $c_1(h)\le b_Eh^2+O(h^3)$ by (9.2) uniformly in $s$ and $\max_s c_s=1/8$. At fixed $h$, (11.1) gives the full limit since $L/T\to0$ and $n/T\to1$. In the joint regime, the remainder terms in (11.1) divided by $h^2$ vanish by $L/T\to0$, $h\sqrt T\to\infty$ and $\log(T+1)=o(Th^2)$.

## 12. Scope and provenance of the window-density extension

Theorems 10.1 and 11.1 settle the arbitrary deterministic segmentation question from §8 at the level of a uniform strict leading gain over complete physical edge readout. When $\liminf W_2/T=0$, a subsequence has $W_2/T\to0$. The gap bound (11.2) gives zero leading gap there in the fixed-contrast-then-small-contrast order of limits and in the stated joint regime. Theorem 5.1 supplies the predetermined single-block benchmark for the independent two-edge supply. At positive window density the exact optimal unrestricted coefficient and the full fixed-contrast unrestricted exponent remain open.

The physical projection and support estimates come from Theorems 6.1 and 7.1 as merged in Theory #145 at commit b68ee2a553c842aa969ffbecbd3d46a8dec39ca9. The positive-density argument uses *Universal null-dark coherent gain for stationary edge-MPS segmentations* (SHA-256 c652781f189839f53dc278feed993be6ab275b85cddcab566b5bf61e7f8dfaa0), and the singleton argument uses *The composite exponent when coherent two-edge windows have vanishing density* (7eb370fe1c85fea2785b2c969836449d80de68e2b8119f1cc9cd09261d6ce439). The independent *Audit of the sharp segmentation transfer* of 1 December 2026 (16560f4a13dc8c9381c4f31ba6db9b5160c7cb634475d86643c23323c965276c) supplies the full-band conditional support transfer and the quadratic-in-contrast remainder estimate in (11.1). [Theory #145](https://github.com/the-omega-institute/trureturing-source-theories/pull/145)

## 追加锚（本行以下为增补区）
## 13. A quadratic gain for the floored cross-Gram energy

Fix the stationary edge-MPS model of §1, with null closure $0$ and alternative closure $h\in(0,1]$. Each hypothesis retains its full $O(2)$ frame family. For a deterministic supply $\mathcal S=(\ell_1,\ldots,\ell_B)$ of $B\ge 1$ independent stationary blocks with positive integer lengths $\ell_b$, put $T=\sum_b\ell_b$. One frame is used throughout a supply under each hypothesis. The two frame variables in a cross kernel range independently.

Use column transitions and put $r=1/75$, $a=24/25$, and $b=79/75$. For a real pair of transitions $M,M'$, write $G_{ij}=\sqrt{M_{ij}M'_{ij}}$. Define

$$
\begin{aligned}
 E&=E_{\rm pair}(h)=-2\log\max_{M,M'}\rho(G),\\
 p_z&=(M^\ell)_z/3,\qquad p'_z=((M')^\ell)_z/3,\qquad w_z=(G^\ell)_z/3,\\
 Z_\ell(\tau;M,M')&=\sum_{z=(i,j)}
       \frac{w_z^2}{p_z^{1-\tau}(p'_z)^\tau},\\
 E_{\mathcal S}&=\min_{M,M'}\max_{0\le \tau\le1}
           \left(-\frac1T\sum_{b=1}^B\log Z_{\ell_b}(\tau;M,M')\right),\qquad
 E_{\rm ref}=\max(E,E_{\mathcal S}).
\end{aligned}
$$

The pair extrema range over the entire null and alternative families. Let $A_{\mathcal S},B_{\mathcal S}$ be the trace-one physical mixtures for any two probability priors on those families. In each true endpoint tuple $z$, use their positive sector eigenpairs $(\lambda_i,a_i)$, $(\mu_j,b_j)$. Define

$$
 F_{\mathcal S}(q)=\sum_{z,i,j}
        \frac{q^2\lambda_i\mu_j|\langle a_i,b_j\rangle|^2}
             {(\lambda_i+\mu_j+q)^2}.
 \tag{13.1}
$$

The eigenvalues in (13.1) include the actual sector masses, and the same $q$ applies to all sectors.

**theorem 13.1 (All deterministic supplies).** For each fixed $h\in(0,1]$ there are $A=A(h)\ge10$ and $C_h<\infty$, independent of the supply and both priors, such that for $0<s\le E/3$,

$$
 F_{\mathcal S}(e^{-sT})
 \le C_h(1+s^{-4})(T+1)^8
       \exp\!\left[-T\left(E_{\rm ref}+\frac{s^2}{2048A^4}\right)\right].
 \tag{13.2}
$$

For all $q>0$,

$$
 F_{\mathcal S}(q)\le e^{-T E_{\rm ref}-d_* B},\qquad
 d_*=\log4-\log b-6\log(b/a)>\log2.
 \tag{13.3}
$$

In particular, $d_*B\ge sT$ gives the full linear increment $s$. For $B=o(T)$, $E_{\mathcal S}=E+o(1)$, and (13.2) gives a strict gain for fixed $s$ in its stated range. At $h=1$ the interval $[1/148125,2/148125]$ is contained in this range.

**Proof.** In one true block the real vector $v_{M,z}$ has coordinates $3^{-1/2}\prod_e\sqrt{M_e}$ on legal paths with endpoints $z$. The density operator is the orthogonal sum of the corresponding rank-one operators. Tensoring these vectors over true blocks yields the sector vectors for the supplied state, with one stationary factor per block. In the two probability $L^2$ spaces let $U_z,V_z$ be the maps synthesizing those unnormalized physical vectors. The unnormalized sector mixtures are $U_zU_z^*,V_zV_z^*$, and the cross kernel is

$$
 C_z(t,u)=(U_z^*V_z)(t,u)
     =\prod_b\frac{(G(M(t),M'(u))^{\ell_b})_{z_b}}{3}.
 \tag{13.4}
$$

Here the angle variables carry their respective orientation labels. In the positive right singular bases of $U_z,V_z$, the entries of $C_z$ are $\sqrt{\lambda_i\mu_j}\langle a_i,b_j\rangle$. Thus (13.1) is the Hilbert–Schmidt norm squared after multiplying those entries by $q/(\lambda_i+\mu_j+q)$. In particular $F_{\mathcal S}(q)\le\sum_z\|C_z\|_{\rm HS}^2=\operatorname{Tr}(A_{\mathcal S}B_{\mathcal S})$.

*Transfer estimates and pair costs.* The entries of $M$, its positive powers and the real transfer $G$ lie in $[a/3,b/3]$. For $M$, this follows from the entrywise bound $2/3$ on the zero-sum-frame perturbation and the explicit stationary projection. Column stochasticity propagates the band to the powers. The real $G$ is row and column substochastic by Cauchy–Schwarz. Its positive right Perron vector, normalized to sum to one, has coordinates at least $a/3$. Weighting the column Hellinger deficits by this vector gives

$$
 1-\rho(G)\ge \frac{a}{8b}\|M-M'\|_F^2.
$$

The differences of the symmetric and skew radii between the two closures are each $rh/\sqrt2$, and these parts are orthogonal. Their common-frame distance equals $rh$. In that frame each column deficit is at most $3r^2h^2/(8a)=h^2/14400$, and the minimum column sum bounds $\rho$ from below. Consequently

$$
 \frac{18}{79}r^2h^2\le E\le-2\log(1-h^2/14400)\le 2/14399 .
$$

For the positive left Perron vector of $G$, the coordinate ratios are in $[a/b,b/a]$. Its diagonal similarity sends $G/\rho(G)$ to a column-stochastic matrix with entries between $(a/b)^2/3$ and $(b/a)^2/3$. This band is inherited by its powers, so

$$
 \frac{(a/b)^3}{3}\le \frac{(G^\ell)_{ij}}{\rho(G)^\ell}
 \le \frac{(b/a)^3}{3}<\frac12 .
$$

Each block then contributes at most $\rho(G)^{2\ell}/4$ to the sum of the nine squared overlap entries. Tensor products and integration over the two probability priors give $F_{\mathcal S}(q)\le4^{-B}e^{-ET}$. Also

$$
 \frac{(a/b)^6}{b}\rho(G)^{2\ell}\le Z_\ell(\tau;M,M')
       \le\frac{(b/a)^6}{a}\rho(G)^{2\ell}.
$$

The upper bound gives $E_{\mathcal S}\ge E-[6\log(b/a)-\log a]B/T$. Evaluating the lower bound at a pair maximizing $\rho(G)$ gives $E_{\mathcal S}\le E+(\log b+6\log(b/a))B/T$. These bounds give (13.3) and the asserted sublinear-boundary limit.

The schedule cost has a direct physical interpretation. For a fixed pair with tuple masses $p,p'$ and overlap $w$, the equal-prior Helstrom contribution is $w^2/(p+p'+\sqrt{(p+p')^2-4w^2})$. It lies between $1/4$ and $1$ times $\min(pc,p'c)$, where $c=w^2/(pp')$. This pointwise minimum is taken between two product weights. At the minimizing affinity tilt the mean of their log ratio $L$ is zero in the interior, nonnegative at $\tau=0$, and nonpositive at $\tau=1$. The variance is at most $B\log^2(b/a)$. On the event within two standard deviations of the mean, the factor $\exp[-\tau L_+-(1-\tau)(-L)_+]$ relating the minimum to the tilted weight is at least $\exp[-2\sqrt{B}\log(b/a)]$. That event has tilted probability at least $3/4$. The reference $E_{\mathcal S}$ is therefore the hardest fixed pair's equal-prior error exponent per edge up to $O((1+\sqrt B)/T)$, uniformly in the supply.

*Physical realization of angular modes.* On the zero-sum plane take $e=(1,-1,0)/\sqrt2$, $f=(1,1,-2)/\sqrt6$, and define $S=ef^{\mathsf T}+fe^{\mathsf T}$, $L_0=ff^{\mathsf T}-ee^{\mathsf T}$, $K=ef^{\mathsf T}-fe^{\mathsf T}$. With the doubled rotation angle and a possible shift by $\pi$ on the reflected chart, the orbits at closure $\delta=0,h$ have the form

$$
 M(t,\sigma,\delta)
 =P+r(I-P)+\frac r2\big[(1+\delta)(S\cos t+L_0\sin t)+\sigma(1-\delta)K\big],
 \quad \sigma=\pm1 .
$$

At $\delta=1$ the two labels describe one circle, and the probability measure can be pushed forward to that circle.

Suppose $B\le T/32$ and $0\le k\le T/8$. Allocate $k$ pairs of loops among initial return prefixes of selected true blocks, with $k_b$ pairs on a selected block. Each selected prefix has a three-cycle backbone starting and ending at the true initial vertex. Give one selected prefix six additional edges, and keep at least one residual edge in every block. For $k>0$ this allocation is possible since $\sum_b\lfloor\max(\ell_b-10,0)/2\rfloor\ge(T-11B)/2$. For $k=0$ use one block of length at least ten. The residual lengths $m_b$ sum to $N\ge T-3B-2k-6\ge T/2$ for all sufficiently large $T$.

Two loops at vertex $i$ multiply a path amplitude by $M_{ii}$. The sum of the three diagonal entries is $1+2r$, and the diagonals of $S,L_0$ give independent angular coordinates. Homogenizing by $\sum_i M_{ii}/(1+2r)$, a linear combination of the prefix paths with $k_b$ loop pairs produces any $e^{int}$ with $|n|\le k_b$, times the backbone amplitude. Multiplying over prefixes produces every mode $|n|\le k$, with coefficient sum bounded by a fixed constant raised to $k$.

In the designated six-edge part, all terms return to the same initial vertex. Six loops give the multiplier $1$ by cubing the homogenizing expression. Two cycles in one direction minus two in the reverse direction give $\sigma D_\delta$, where $D_\delta=2c(xy+xz+yz+c^2)$, $c=r(1-\delta)/(2\sqrt3)$, and $x,y,z$ are the symmetric off-diagonal entries. Those entries are the diagonal entries plus a common constant, up to permutation. Their sum and squared sum are independent of $t$, so $D_\delta$ is a positive constant for $\delta<1$. Taking half the sum and half the difference of the corresponding multipliers $1,\sigma D_\delta/D_\delta$ produces the two orientation indicators. At $\delta=1$ use the multiplier $1$ on the single circle.

In a given endpoint tuple and orientation let $\psi(t)$ be the tensor product of the normalized residual bridges of lengths $m_b$. Set $w=\int\psi(t)\,dt/(2\pi)$, let $p(t)$ be the product of residual masses, and let $b_0(t)$ be the product of selected backbone amplitudes. Inserting any fixed prefix embeds the corresponding residual path vectors isometrically in the original physical sector. Apply the prefix combinations above to $w$, which has norm at most one. This produces physical vectors $\xi_{\sigma,n}$ satisfying

$$
 (U_z^*\xi_{\sigma,n})(t,\sigma')=
      \mathbf 1_{\sigma'=\sigma}e^{int}g(t),\qquad
 g(t)=b_0(t)\sqrt{p(t)}\,\langle\psi(t),w\rangle,\qquad
 \|\xi_{\sigma,n}\|\le C_h^{k+B+1}.
 \tag{13.5}
$$

The same construction applies to $V_z$. Each path retains its original stationary factor. The uniform integral defining $w$ is an auxiliary vector construction and (13.5) is a pointwise identity valid in either prior's label space.

*Nonvanishing and Fourier approximation.* For a fixed closure and orientation, the bilinearly extended normalized bridge overlap of a residual block is

$$
 H_{m,z}(t,u)=\frac{(G(M(t),M(u))^m)_z}
                    {\sqrt{(M(t)^m)_z(M(u)^m)_z}}
             =e^{mL(t,u)}R_{m,z}(t,u),
$$

where $L$ is the log of the Perron root on the real torus. The positive Doob band gives a uniform spectral gap after Perron normalization. On a fixed smaller complex strip the simple eigenvalue and its spectral projector are holomorphic, and the remainder of the normalized power is $O(\eta^m)$, $\eta<1$, by the resolvent on an intermediate circle. Projector entries are uniformly positive on the real torus. For large $m$ the remainder is uniformly small on the strip. For the finitely many shorter powers, positivity on the real torus allows a further common shrinking. This gives holomorphic bounded logarithms, through order-three derivatives on an interior strip, for the Perron-normalized entries. The diagonal $t=u$ gives the same property for the denominator, since the Perron root is one there. It follows that $\log R_{m,z}$ and its derivatives through order three are uniformly bounded.

Both $L$ and $\log R_{m,z}$ vanish to second order on the diagonal by symmetry and normalization. On the real circle $\|M(t)-M(t+x)\|_F^2=r^2(1+\delta)^2(1-\cos x)$, so $L(t,t+x)\le -2c_0 x^2$ for a fixed $c_0>0$ and $|x|\le\pi$. Shifting both arguments together by $iy$ changes the second difference derivative by $O(|y|)$. On a fixed strip this gives $\operatorname{Re} L(t,t+x)\le-c_0x^2$ and $|\log R_{m,z}(t,t+x)|\le C_h x^2$. For $B\le\beta N$ and sufficiently small fixed $\beta>0$, the sum $\Phi(t,x)=\sum_b\log H_{m_b,z_b}(t,t+x)$ satisfies

$$
 \operatorname{Re}\Phi(t,x)\le-c_0Nx^2/2,\qquad
 \Phi(t,x)=-ND(t)x^2/2+O_h(N|x|^3),\qquad
 \operatorname{Re}D(t)\ge c_0,\quad |D(t)|\le C_h.
$$

By periodicity, shift the contour of the auxiliary average to the line with imaginary part $\operatorname{Im}t$. The overlap factor in (13.5) becomes

$$
 \frac1{2\pi}\int_{-\pi}^{\pi}e^{\Phi(t,x)}\,dx
      =\frac1{\sqrt{2\pi N D(t)}}+O_h(N^{-1}).
$$

Indeed the error integrand after subtracting the Gaussian is bounded by $C_h N|x|^3e^{-c_0Nx^2/2}$ by interpolating the exponents, and the omitted Gaussian tail is exponentially small. The leading term has modulus bounded below by a fixed multiple of $N^{-1/2}$. The mass roots and backbones have positive modulus bounds per true block on a fixed strip by the same entry estimates. Thus for some $u_*>0$ and all sufficiently large $N$ the functions $g$ are holomorphic and obey $|g|\ge C_h^{-B-1}/\sqrt N$ on $|\operatorname{Im}t|\le u_*$, with $|g|\le1$ on the real circle.

On the two-variable strip of width $v\le \min(1,u_*)$, each transition entry increases in modulus by at most $e^{C_h v^2}$ relative to its real part's angle. The log is real on the real circle and its first imaginary increment is purely imaginary. Positivity in the real transfer bounds (13.4) on this strip by $e^{-ET/2+C_h v^2T}$. Divide each orientation-pair kernel by its two factors $g(t)g'(u)$ and expand in Fourier modes. The quotient supremum is at most $C_h^{B+1}(T+1)e^{-ET/2+C_h v^2T}$. Each retained coefficient with $|n|,|m|\le k$ is bounded by the real supremum and, after restoring the factors $g,g'$, is realized by (13.5) using $|\xi_{\sigma,n}\rangle\langle\xi'_{\sigma',-m}|$. In the tail, shifting contours separately in the two angles gives a sum bounded by the strip supremum times $O(v^{-2}e^{-vk})$. This uses the geometric series for the coefficients outside the square of retained modes.

The resulting $C_z=U_z^*X_zV_z+R_z$ gives direct sums $X,R$. The Hilbert–Schmidt norms over the $9^B$ endpoint tuples incur at most $3^B$, and there are at most four pairs of orientations. The remainder estimate uses normalized probability measures. Replacing $E$ by $E_{\rm ref}$ costs at most $(\log b+6\log(b/a))B/2$ in the amplitude exponent. Absorbing these factors yields a single $A=A(h)\ge10$ with $1/A\le\min(\beta,u_*,1)$ and

$$
 \begin{aligned}
 \|X\|_{\rm HS}&\le A(T+1)^3\,e^{-T E_{\rm ref}/2+A(k+B+1)},\\
 \|R\|_{\rm HS}&\le A(T+1)^3v^{-2}\,e^{-T E_{\rm ref}/2+AB+Av^2T-vk}.
 \end{aligned}
$$

*Applying the floor.* For the $X$ term, the floored singular-basis factors obey $q\sqrt{\lambda_i\mu_j}/(\lambda_i+\mu_j+q)\le q/2$. For the remainder the floor is a Hilbert–Schmidt contraction. Hence $\sqrt{F_{\mathcal S}(q)}\le(q/2)\|X\|_{\rm HS}+\|R\|_{\rm HS}$. Put $b_s=s^2/(1024A^4)$, $v=s/(32A^2)$, and $k=\lfloor sT/(8A)\rfloor$. When $B/T\ge b_s$, (13.3) gives at least $b_s/2$ in exponent. Otherwise the prefix and strip estimates apply for all sufficiently large $T$ with a threshold depending only on $h$. Relative to $e^{-T E_{\rm ref}/2}$ the exponents of the two terms are at most $-3sT/4+A$ and $-2s^2T/(1024A^3)+v$, respectively. Squaring gives (13.2), since $v^{-4}=32^4 A^8s^{-4}$. For bounded $T$, (13.3) suffices after enlarging $C_h$ uniformly over the stated $s$-interval. $\square$

## 14. Physical risk and the scope of the floor estimate

**proposition 14.1 (Real binary test).** With the same physical eigenvalues define

$$
 K_{\mathcal S}=\sum_{z,i,j}
     \frac{\lambda_i\mu_j|\langle a_i,b_j\rangle|^2}{\lambda_i+\mu_j}
     =\int_0^\infty F_{\mathcal S}(q)\,\frac{dq}{q^2}.
$$

For any two frame probability priors and equal weights on the two hypotheses, every binary POVM has Bayes error at least $K_{\mathcal S}/2$. The real binary POVM with effects

$$
 (A_{\mathcal S}+B_{\mathcal S})^{-1/2}
       A_{\mathcal S}(A_{\mathcal S}+B_{\mathcal S})^{-1/2},
 \qquad
 (A_{\mathcal S}+B_{\mathcal S})^{-1/2}
       B_{\mathcal S}(A_{\mathcal S}+B_{\mathcal S})^{-1/2}
$$

on the joint support, completed by real binary effects on its orthogonal complement, has Bayes error at most $4K_{\mathcal S}$.

For Haar angular priors and equal orientation weights, the worst conditional error of these effects is bounded by $C_h(T+1)K_{\mathcal S}$. For these Haar priors, the full-family minimax error is at least $K_{\mathcal S}/2$ and at most $C_h(T+1)K_{\mathcal S}$.

**Proof.** Integrating the summands gives the integral identity. For an effect $P$ deciding the null, split $\langle a_i,b_j\rangle$ through $P$ and $I-P$. Weighted Cauchy–Schwarz bounds the associated summand of $K_{\mathcal S}$ by $\mu_j|\langle a_i,Pb_j\rangle|^2+\lambda_i|\langle a_i,(I-P)b_j\rangle|^2$. Bessel's inequality and $0\le P\le I$ give $K_{\mathcal S}\le\operatorname{Tr}(B_{\mathcal S}P)+\operatorname{Tr}(A_{\mathcal S}(I-P))$, twice the error.

The displayed effects are positive and add to the identity on the joint support. On the finite positive label supports put $W=[U,V]$ for the direct sums of sector maps, $H=W^*W$, and $D=\operatorname{diag}(U^*U,V^*V)$. The polar decomposition gives $W^*(WW^*)^{-1/2}W=\sqrt H$. Its off-diagonal block has squared Hilbert–Schmidt norm equal to the Bayes error of the displayed POVM. For $H_t=(1-t)D+tH$, $0\le t<1$, the derivative of $\sqrt{H_t}$ solves the Sylvester equation with right-hand side $H-D$. In the eigenbasis of $H_t$, use $(\sqrt x+\sqrt y)^2\ge x+y$ and $H_t\ge(1-t)D$ to bound

$$
 \left\|\frac{d}{dt}\sqrt{H_t}\right\|_{\rm HS}^2
 \le \left\langle H-D,(\mathcal L_{H_t}+\mathcal R_{H_t})^{-1}(H-D)\right\rangle_{\rm HS}
 \le \frac{2K_{\mathcal S}}{1-t},
$$

where $\mathcal L,\mathcal R$ are left and right multiplication. Integration bounds $\|\sqrt H-\sqrt D\|_{\rm HS}^2$ by $8K_{\mathcal S}$. The two off-diagonal blocks contribute equally to this squared norm, giving the upper bound. The physical matrices and the effects are real.

For Haar domination, fix an orientation and closure. The positive branches of the square roots of the nine Laurent-polynomial entries in $z=e^{it}$ lift the circle to an embedded analytic curve on the compact normalized Riemann surface of the finite extension generated by those roots. Each path amplitude against a test vector is meromorphic there, with poles only over $0,\infty$ of orders at most $T$ times fixed orders. Cut the surface along the lifted circle. The weighted sum of Dirichlet Green functions for those poles has zero boundary values and is $O(|\operatorname{Im}t|)$ in a collar. The maximum principle applied to the logarithm of the amplitude modulus minus $T$ times that sum bounds its modulus in the collar by $e^{C_hT|\operatorname{Im}t|}$ times its maximum on the real circle. Cauchy's estimate gives an angular derivative bound $C_h(T+1)$ times the real maximum. An arc of length at least $c_h/(T+1)$ about a maximizer therefore retains at least half that maximum in modulus. The square of the maximum is at most $C_h(T+1)$ times the Haar mean square. Summing across the true endpoint sectors and assigning half the prior to each orientation gives the corresponding Loewner domination of the individual supplied states by their mixture. This yields the worst-case upper bound for the same real effects. The Haar Bayes risk lower bounds the full-family minimax risk. $\square$

The linear Haar comparison also applies to priors with a fixed positive density lower bound relative to Haar, with the reciprocal density bound in the constant. To see why full support alone is insufficient for linear Loewner domination, use $T$ one-edge blocks and the sector that stays at vertex $1$ in every block. Its mass is $p(t)^T$, $p(t)=M_{11}(t)/3$, with a quadratic angular maximum at $t_*$. A full-support density proportional to $(1-\cos(t-t_*))^2$, with equal orientation weights, gives averaged mass $O_h(p(t_*)^T T^{-5/2})$. Domination at $t_*$ requires a factor of order at least $T^{5/2}$. Equations (13.2) and (13.3) and the Bayes comparison still hold for that prior.

For $0<s_1\le E/3$, the portion of $K_{\mathcal S}$ with $q\ge e^{-s_1T}$ has weights $1/(\lambda_i+\mu_j+e^{-s_1T})$. Substitute $q=e^{-sT}$ for $e^{-s_1T}\le q\le1$, using (13.3) for $s\le s_1/2$ and (13.2) for $s\ge s_1/2$. Since the Jacobian contributes $T e^{sT}$ and $s-s^2/(2048A^4)$ increases over the interval, the truncated expression is at most

$$
 \operatorname{poly}_{h,s_1}(T)\,
 \exp\!\left[-T\left(E_{\rm ref}-s_1+\frac{s_1^2}{2048A^4}\right)\right].
$$

For general supplies with $d_*B<sT$, the linear target $E_{\rm ref}+s$ in the range $0<s\le E/3$ remains open. Control of the remaining small-$q$ integral and the full unrestricted minimax exponent at fixed contrast also remain open. The floor estimate concerns the fixed closures $0,h$. The risk comparisons in §§9–12 address the leading small-contrast gain over edge readout.

Theorem 13.1 and Proposition 14.1 use the 1 December 2026 proof *Small-floor cross-Gram bounds for the stationary edge MPS* (SHA-256 d2c4ca13977caa2e34410bc1db3f8166b97ccf7f7f0611618eeef02a124100ee) and its independent audit (4cebc98fd51b171f7ec7e3ac92a4cb0d90d9d2b04bd93a6bb65c700f4fd52cd2). The model and the earlier contiguous spectral question come from §§1 and 8 of Theory #145. The deterministic supply convention and the window-density results come from §§9–12 of Theory #156. [Theory #145 §1](https://github.com/the-omega-institute/trureturing-source-theories/blob/b68ee2a553c842aa969ffbecbd3d46a8dec39ca9/docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md#1-the-stationary-physical-model) · [Theory #145 §8](https://github.com/the-omega-institute/trureturing-source-theories/blob/b68ee2a553c842aa969ffbecbd3d46a8dec39ca9/docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md#8-scope-and-provenance-of-the-continuous-frame-release) · [Theory #156 §9](https://github.com/the-omega-institute/trureturing-source-theories/blob/ec5d1cd3bd40eeaf4d2b031e684cddb8047c5574/docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md#9-complete-edge-readout-under-deterministic-segmentation) · [Theory #156 §12](https://github.com/the-omega-institute/trureturing-source-theories/blob/ec5d1cd3bd40eeaf4d2b031e684cddb8047c5574/docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md#12-scope-and-provenance-of-the-window-density-extension)

## 追加锚（本行以下为增补区）

## 15. Linear small-floor gain for sparse supplies

Keep the physical model of §§13–14, with closures $0$ and $h\in(0,1]$ and both full $O(2)$ frame families. The supply $\mathcal S=(\ell_1,\ldots,\ell_B)$ consists of deterministic positive lengths with $T=\sum_b\ell_b$. Under each hypothesis one frame is shared across all true stationary blocks. The two Borel probability priors $\pi_0,\pi_1$ are independent and may depend on the supply. Write $E=E_{\rm pair}(h)>0$. In each true endpoint tuple $z$, use the positive eigenvalues $\lambda_i,\mu_j$ and orthonormal physical eigenvectors $a_i,b_j$ of the actual trace-one mixtures $A_{\mathcal S},B_{\mathcal S}$, with their sector masses. Write $x_{zij}=\lambda_i+\mu_j$ and $w_{zij}=\lambda_i\mu_j|\langle a_i,b_j\rangle|^2$. The common threshold and floor are

$$
 W_{\mathcal S}(q)=\sum_{x_{zij}\le q}w_{zij},\qquad
 F_{\mathcal S}(q)=\sum_{z,i,j}w_{zij}\left(\frac q{x_{zij}+q}\right)^2 .
$$

**Theorem 15.1 (Sparse-supply linear floor gain).** For each fixed $h$ there exist $\beta_h,c_h>0$ and $C_h\ge1$ such that for every $B\le\beta_h T$ and $q>0$,

$$
 W_{\mathcal S}(q),\ F_{\mathcal S}(q)
 \ \le C_h(T+1)e^{-ET+C_hB}\bigl(q^m+e^{-c_hT}\bigr).
 \tag{15.1}
$$

The bound on $W_{\mathcal S}$ also holds with the larger cutoff $\mu_j\le q$. For arbitrary independent priors, including singular or atomic priors, $m=1$ with constants uniform in both priors. If $\pi_1$ is Haar or dominates $\kappa H$ as a measure for some fixed $\kappa>0$, where $H$ is the physical Haar prior, then $m=2$ with any null prior. Under domination the prefactor may depend on $\kappa$.

Set $s_0(h)=\min(E/3,c_h/2)>0$. For every deterministic sequence with $B=o(T)$, uniformly for $0\le s\le s_0(h)$,

$$
 F_{\mathcal S}(e^{-sT})\le
 \exp\bigl[-T(E+ms)+O_h(B+\log(T+1))\bigr].
 \tag{15.2}
$$

The upper bounds hold with $E_{\rm ref}=\max(E,E_{\mathcal S})$ in place of $E$ after increasing the coefficient of $B$. For both Haar priors the rate is exact,

$$
 \log F_{\mathcal S}(e^{-sT})=-T(E+2s)+O_h(B+\log(T+1))
 \qquad (0\le s\le s_0(h)).
 \tag{15.3}
$$

**Proof.** For two real transitions $M,N$ let $G_{ij}=\sqrt{M_{ij}N_{ij}}$ and $L=\log\rho(G)$. In the angular chart of §13, take $p=r/2$, $w=p(1+h)$ and $r=1/75$. At $h=1$ push the alternative orientation labels forward to the one physical circle. Summing products of the true path amplitudes gives the cross kernel

$$
 C_z(t,u)=\prod_{b=1}^B\frac{(G(M(t),N(u))^{\ell_b})_{z_b}}3
 = (U_z^{*}V_z)(t,u).
 \tag{15.4}
$$

Here $U_z,V_z$ synthesize the physical sector vectors from the probability label spaces. The same formula with two alternative frames gives the alternative Gram kernel $J_z(u,v)$. Each block contributes one stationary factor $1/3$. In the positive right singular bases the entries of $C_z$ are $\sqrt{\lambda_i\mu_j}\langle a_i,b_j\rangle$. Label zero modes have zero cross entries.

*Transfer estimates.* Put $a=24/25$, $b=79/75$, $d_F=\|M-N\|_F$ and $D=(M+N)/2-G$. Entrywise,

$$
 D_{ij}=\frac{(M_{ij}-N_{ij})^2}{2(\sqrt{M_{ij}}+\sqrt{N_{ij}})^2}.
$$

The normalized positive right Perron vector has entries between $a/3$ and $b/(3a)$. Pairing it with the column deficits gives

$$
 \frac{a}{8b}d_F^2\le 1-\rho(G)\le \frac b{8a^2}d_F^2 .
 \tag{15.5}
$$

In particular $L_*=\max L=-E/2$. The normalized transfer in §13 has a uniform gap on the real torus. On a common smaller complex neighborhood the entries of $G^\ell/\rho(G)^\ell$ and their reciprocals and logarithmic first derivatives are uniformly bounded for $\ell\ge1$. Indeed the simple eigenvalue and its projector extend holomorphically. A contour inside the unit circle bounds the remaining powers by $O(\eta^\ell)$ for some $\eta<1$. The projector entries have a positive real lower bound on a shrinking of the strip. Positivity of the finitely many shorter powers and Cauchy's estimate then give the claimed uniform bounds. Thus each kernel in (15.4) has the form $e^{TL}$ times a holomorphic nonvanishing factor with modulus and reciprocal at most $e^{C_hB}$ and logarithmic first derivatives bounded by $C_hB$.

*Curvature near the maximizing cross pairs.* For fixed orientations write $\theta=u-t$. Orthogonality of the symmetric plane matrices and the skew matrix in §13 gives

$$
 d_F^2\ge r^2h^2+4pw(1-\cos\theta).
$$

A same-frame pair has distance $rh$. Equation (15.5) and $b^2/a^3<36/25$ place all global maximizing pairs in $d_F<(6/5)rh$. The same strict bound holds when $L\ge L_*-\eta_h$ for sufficiently small $\eta_h>0$. At a critical alternative angle with $d_F\le(6/5)rh$, define $d_c=-\partial_u^2 L(M(t),N(u))$. At the same angle define $d_a$ by taking the second derivative in the second argument of the alternative-to-alternative log transfer at the diagonal, with the same minus sign. We use

$$
 d_c\ge pw/5,\qquad d_a-d_c\ge (2/5)pwh.
 \tag{15.6}
$$

To verify the constants, write $m_0=a/3$ and use Euclidean operator norms on transfer blocks. Direct differentiation of $D$ gives bounds $e_0=(2/5)d_F^2$, $e_1=wd_F$ and $e_2=2w^2+wd_F$ on $D,D',D''$. The derivatives used here are $D'=(1-\sqrt{M/N})N'/2$ and $D''=\sqrt{M/N}(N')^2/(4N)+(1-\sqrt{M/N})N''/2$, entrywise. They use $|1-\sqrt{M/N}|\le |M-N|/(2m_0)$, entries of $N',N''$ bounded by $2w/3$, and their Frobenius norms $\sqrt2\,w$.

In the constant and zero-sum splitting write the blocks of $G$ as $1-d_0,b_0,c_0,A_0$ with $d_0=\mathbf1^{\mathsf T}D\mathbf1/3$. The off-diagonal blocks come from $-D$. We have $\|A_0\|\le2r+e_0$, $\|A_0'\|,\|A_0''\|\le w$ and $\rho\ge1-2e_0$. Thus $R=(\rho I-A_0)^{-1}$ has norm at most $2$. At a critical point $\rho'=0$, so $R'=RA_0'R$ and $R''=2RA_0'RA_0'R+RA_0''R-\rho''R^2$. Differentiating $\rho=1-d_0+b_0Rc_0$ twice gives

$$
 \bigl|(1+b_0R^2c_0)\rho''+d_0''\bigr|
 \le 4e_0e_2+4e_1^2+16we_0e_1+(16w^2+4w)e_0^2 .
$$

Adding $(2e_0+4e_0^2)e_2$ to the right and dividing by $(1-2e_0)(1-4e_0^2)$ gives an upper bound on $|d_c-d_0''|$. This is at most $wd_F/100$. After division by $wd_F$ the bound increases with $d_F,w$, and the exact rational inequality is checked at $d_F=2/125$, $w=1/75$. At $d_F=0$ the off-diagonal terms and their first derivatives vanish.

On the alternative diagonal the same vanishing gives $d_a=\sum_{ij}(N'_{ij})^2/(12N_{ij})$, with $|d_a-w^2/2|\le(3/100)w^2$. In $d_a-d_0''$ the term with $(N')^2$ has magnitude at most $w^2d_F/(24m_0^2)$. The coefficient of $-(N-M)_{ij}N''_{ij}$ differs from $1/4$ by at most $13/1000$. The corresponding Frobenius pairing with that constant coefficient is $w(w-p\cos\theta)/2$. Combining the errors gives

$$
 \left|(d_a-d_c)-\frac{w(w-p\cos\theta)}2\right|\le wd_F/25.
$$

Since $d_F\le(6/5)rh$, this yields the second bound of (15.6). Moreover $\cos\theta\ge1-(11/25)h^2/(1+h)\ge39/50$ and $w\le2p$, which yield the first bound. The accompanying rational replay verifies the scalar comparisons.

For each fixed null angle and orientation pair with cross maximum at least $L_*-\eta_h$, the maximizing alternative angle $u_0$ is unique. Two such maxima would lie in a short arc about $t$. The distance $d_F$ between them along that arc is bounded by the maximum of its endpoint values since its square is a constant plus $4pw(1-\cos\theta)$. An interior minimum of $L$ would contradict (15.6). Compactness gives continuous centers and, for any sufficiently small fixed arc about the center, a uniform gap from $L_*$ outside it after decreasing $\eta_h$. The latter follows by taking a convergent sequence of violating pairs tending to a global maximum and using uniqueness.

*Matching the two log transfers.* Write $L_c(u)=L(M(t),N(u))$, $c(u)=L_c(u)-L_c(u_0)$ and $L_a(u,v)=L(N(u),N(v))$ on the chosen alternative circle. Symmetry and $L_a(u,u)=0$ give pure second derivatives $-d_a$ and mixed derivative $d_a$ at $(u_0,u_0)$. The holomorphic implicit equation $\partial_u L_a(u,v(u))=c'(u)$ with $v(u_0)=u_0$ has $v'(u_0)=\alpha=1-d_c/d_a$. Equation (15.6) bounds $\alpha$ away from $0$ and $1$ for fixed $h$. Use the inverse $u=u(x)$ for $x=v(u)-u_0$ and set

$$
 j(v(u)-u_0)=L_a(u,v(u))-c(u),\qquad
 \Phi(x,y)=L_a(u(x),u_0+y)-j(y)-c(u(x)).
$$

The implicit equation gives $j'(x)=\partial_v L_a(u(x),u_0+x)$, so $j(0)=j'(0)=0$ and $j''(0)=d_c/\alpha$. The phase satisfies $\Phi(x,x)=\partial_y\Phi(x,x)=0$ and $\partial_y^2\Phi(0,0)=-d_a/\alpha$. On a fixed small complex polydisc, uniformly over eligible centers, write $\Phi=-(y-x)^2H_0(x,y)=-\zeta(x,y)^2$ with $\zeta=(y-x)\sqrt{H_0}$ and the branch positive for $\sqrt{H_0}$ on real arguments. Take the radii so that on $|x|\le3d,\ |y|\le2d$, the factor in $\partial_y\Phi=(y-x)\kappa_1(x,y)$ is bounded away from zero. On real arguments $\partial_y\zeta$ is positive and bounded away from zero and $j(y)\ge c_1y^2$ for $|y|\le d$. These uniform choices follow from (15.6), holomorphic implicit and inverse function theorems, and compactness. The region $|x|\le d/2$ contains a fixed-radius real arc in $u$.

*Reconstruction by integration by parts.* For each true tuple, put $a_z(x,y)=e^{-TL_a(u(x),u_0+y)}J_z(u(x),u_0+y)$ and $b_z(x)=e^{-TL_c(u(x))}C_z(t,u(x))$. The bounds on the normalized transfer give $|a_z|,|1/a_z|,|b_z|\le e^{C_hB}$ and $|\partial_y a_z/a_z|\le C_hB$. Suppress the tuple subscript in this construction and use ordinary $dy$ on $I=[-d,d]$. Start with $f_0=\sqrt{T/\pi}\,b\,\partial_y\zeta/a$. For real $|x|\le d/2$ the integral of $e^{T\Phi}af_0$ over $I$ is $b(x)+O(e^{C_hB-\delta T})$ for some $\delta>0$. The change of variable $\zeta$ leaves a normalized real Gaussian with both omitted tails at fixed positive distance from its center.

For holomorphic $f$ set

$$
 Q_f(x,y)=\frac{f(x,y)-f(y,y)}{\partial_y\Phi(x,y)},\qquad
 \mathcal R f=\partial_y Q_f+(\partial_y a/a)Q_f.
$$

Division extends holomorphically across $x=y$. In the supremum norms $\|f\|_r$ on $|x|\le3d,\ |y|\le r$, $3d/2\le r\le2d$, the quotient costs a fixed constant by first bounding it at $|x|=3d$, then applying the maximum principle. Cauchy's estimate in $y$ gives

$$
 \|\mathcal R f\|_{r'}\le C_h\bigl((r-r')^{-1}+B\bigr)\|f\|_r,\qquad 3d/2\le r'<r\le2d.
$$

Take $n=\lfloor\epsilon_h T\rfloor$, with $\epsilon_h$ and $\beta_h$ small enough. Equal radius decrements $d/(2n)$ give $\|(-1/T)^k\mathcal R^k f_0\|_{3d/2}\le 2^{-k}C_h\sqrt T\,e^{C_hB}$ for $0\le k\le n$. For $n\ge1$ define $d_z(t,y)=\sum_{k=0}^{n-1}(-1/T)^k(\mathcal R^k f_0)(y,y)$. Integration by parts gives

$$
 \int_I e^{T\Phi}af\,dy
 =\int_I e^{T\Phi}af(y,y)\,dy
 +\frac1T[e^{T\Phi}aQ_f]_{-d}^{d}
 -\frac1T\int_I e^{T\Phi}a\mathcal R f\,dy .
$$

Iteration shows that integrating $d_z$ against $e^{T\Phi}a$ recovers $b(x)$ up to $C_h\sqrt T\,e^{C_hB-\delta_hT}$ for some $\delta_h>0$. The last integral costs $2^{-n}$ and the boundary terms are a geometric sum times $e^{-T(c_1d/2)^2}$, after allowing a smaller $c_1$.

Multiply by $e^{TL_c(u(x))}$. This reconstructs the cross kernel on the central arc by integrating $J_z(v,u)$ against $e^{TL_c(u_0)}e^{-Tj(y)}d_z(t,y)$ at $v=u_0+y$, supported on $I$. Off this arc the original cross kernel has the uniform gap from $L_*$. For the reconstruction integral, (15.5) gives $L_a(u,v)\le-c_2\operatorname{dist}(u,v)^2$ on the circle, and $j(y)\ge c_1y^2$. It follows that $L_a(u,u_0+y)-j(y)$ is at most $-c_3\operatorname{dist}(u,u_0)^2$ on the support, by the triangle inequality. For orientation pairs with maximum below $L_*-\eta_h$, use zero coefficient. At $h<1$ the alternative circles have opposite nonzero skew parts, so terms integrating across distinct circles have a fixed negative transfer exponent by (15.5). At $h=1$ use the single physical circle. Converting $dy$ to physical Haar probability on each circle gives a measurable coefficient $D_z(t,v)$ and the simultaneous pointwise identity

$$
 \begin{aligned}
 C_z(t,u)&=\int D_z(t,v)J_z(v,u)\,dH(v)+R_z(t,u),\\
 |D_z(t,v)|&\le C_h\sqrt T\,e^{-ET/2+C_hB},\\
 |R_z(t,u)|&\le C_h\sqrt T\,e^{-ET/2+C_hB-\delta_hT}.
 \end{aligned}
 \tag{15.7}
$$

Measurability follows from continuity in local coordinates on the retained set of centers and the fixed-radius real support. This argument uses the true full block lengths, including length one.

*Spectral bounds.* In the actual label spaces (15.7) gives $C_z=X_zV_z+R_z$ with $`X_z=D_z(V_z^H)^*`$ and $V_z^H$ the Haar synthesis map. The Haar sector mass is at most one, so $\|X_z\|_{\rm HS}\le\|D_z\|_{\rm HS}$. For Haar alternative the identity is $C_z=D_zJ_z+R_z$. If $\pi_1\ge\kappa H$, use $D_z(t,v)(dH/d\pi_1)(v)$ in the integral. Its squared Hilbert–Schmidt norm increases by at most $\kappa^{-1}$ by the Radon–Nikodym bound, and the factorization again uses the actual alternative Gram. Summing squared norms over the $9^B$ true endpoint tuples preserves the scale $C_h(T+1)e^{-ET+C_hB}$ after enlarging $C_h$. The remainder gains a factor $e^{-2\delta_hT}$ from (15.7).

In positive singular bases the reconstructed column carries $\sqrt{\mu_j}$ for $X_zV_z$ and $\mu_j$ for $D_zJ_z$. Thus restricting to $\mu_j\le q$ costs $q$ or $q^2$ in squared norm. For the floor, the inequalities

$$
 \frac{q^2\mu_j}{(\lambda_i+\mu_j+q)^2}\le q/4,\qquad
 \frac{q\mu_j}{\lambda_i+\mu_j+q}\le q
$$

give the same respective powers. The floor is a Hilbert–Schmidt contraction on the remainder. Squaring the norm bound proves (15.1) with $c_h\le2\delta_h$. The unweighted transfer bound of §13 and the positive exponential remainder cover the finitely many initial $T$. Since $ms\le c_h$ on the stated interval, (15.2) follows. The estimate $0\le E_{\rm ref}-E\le(\log b+6\log(b/a))B/T$ in §13 gives the replacement by $E_{\rm ref}$.

For the two-Haar lower bound take two arcs of radius $(T+1)^{-1}$ in the attaining orientations about a global maximizing pair. Their joint Haar mass is at least a constant times $(T+1)^{-2}$. The real Perron log is uniformly Lipschitz and the normalized transfer entries are bounded below. Even one tuple in (15.4) therefore contributes at least $c'_h(T+1)^{-2}e^{-ET-C_hB}$ to $\operatorname{Tr}(A_{\mathcal S}B_{\mathcal S})$. For $q\le1$, each floor factor is at least $q^2/9$ because $x_{zij}+q\le3$. This proves (15.3). The same lower bound up to a prior-dependent constant holds if both priors dominate fixed positive multiples of Haar. $\square$

## 16. Retained-spectrum physical risk

**Proposition 16.1 (Real retained-spectrum binary POVM).** Put $q_0=e^{-s_0T}$ and write

$$
 K_{\mathcal S}^{\ge q_0}=\int_{q_0}^\infty F_{\mathcal S}(q)\,\frac{dq}{q^2}
 =\sum_{z,i,j}\frac{w_{zij}}{x_{zij}+q_0}.
 \tag{16.1}
$$

On sparse supplies this quantity is at most $\exp[-ET+O_h(B+\log(T+1))]$ for all the priors of Theorem 15.1 and has exact rate $E$ for both Haar priors. In each true sector retain the alternative eigenvalues $\mu_j\ge q_0$, forming the subnormalized physical operator $B_{\rm hi}$. Let $S=A_{\mathcal S}+B_{\rm hi}$. The effects $S^{-1/2}A_{\mathcal S}S^{-1/2}$ and $S^{-1/2}B_{\rm hi}S^{-1/2}$ on the joint support, completed by real binary effects on its orthogonal complement, form a real binary POVM. Its error with equal hypothesis weights on the retained operators is at most $8K_{\mathcal S}^{\ge q_0}$. On the actual trace-one mixtures its error is at most

$$
 8K_{\mathcal S}^{\ge q_0}+\tfrac12\operatorname{Tr}(B_{\mathcal S}-B_{\rm hi}).
 \tag{16.2}
$$

**Proof.** Integration gives (16.1) termwise. On $[q_0,1]$ use (15.1). For $m=2$ the first term integrates at constant cost and for $m=1$ it costs at most $s_0T$. The exponential remainder costs at most $e^{-c_hT}/q_0\le1$. For $q\ge1$ use the unweighted transfer bound. With both Haar priors, $x_{zij}+q_0\le3$ and the overlap lower bound in the theorem give the matching exponent. For a retained eigenvalue $x_{zij}\ge q_0$, so its unsmoothed weight $w_{zij}/x_{zij}$ is at most $2w_{zij}/(x_{zij}+q_0)$. Proposition 14.1's grouped square-root estimate applies to subnormalized operators as well. In its proof the two off-diagonal Gram blocks give the same Hilbert–Schmidt contribution and interpolation of the square root costs at most $4K(A_{\mathcal S},B_{\rm hi})$ in equal-weight error. The two effects are real because the physical mixtures, spectral projections and inverse square root on the joint support are real. The discarded alternative contributes at most half its trace to the full error. $\square$

## 17. The intermediate denominator band

The full physical energy of Proposition 14.1 is $K_{\mathcal S}=\sum_{z,i,j} w_{zij}/x_{zij}$. Equation (15.1) gives the linear target $E+s$ through $s=c_h$ by $q^m\le q$ on $q\le1$. Integrating that bound as above controls $q\ge q_{\rm hi}=e^{-c_hT}$ at rate at least $E$. For the other end, the earlier seven-edge estimate gives

$$
 F_{\mathcal S}(q)\le
 \exp[O_h(B+\log(T+1))]\left(q^2e^{-g(h)T}+q e^{-\gamma T}\right),
 \qquad \gamma=1/3500>E,\quad 0<g(h)<E/3.
 \tag{16.3}
$$

Here $g(h)=-(2\tau/7)\log k(h)$ with $\tau=1/2000$. The number $k(h)\in[1/2,1)$ is the maximum of $1/2$ and the norms of products of the two class-span projectors after removing their intersection in each of the nine normalized seven-edge bridge spaces. For the comparison $g(h)<E/3$, the same-frame normalized bridges have squared distance at most $4r^2h^2$ by the seven-edge estimate. Projecting off their common span intersection and normalizing again costs a factor at most $200$ in squared distance because each projected vector has squared norm at least $1/200$. Thus $k(h)\ge 1-400r^2h^2$ and

$$
 g(h)\le \frac{2\tau}{7}\frac{400}{1-400r^2}\,r^2h^2
 <\frac{a}{12b}r^2h^2\le E/3
$$

by (15.5) and the rational replay. Cutting inside each true block gives $N=\sum_b\lfloor\ell_b/7\rfloor\ge T/7-B$ pieces. Conditional on cut vertices, each frame gives a product of normalized bridges. Each seven-edge bridge has squared mass at least $1/200$ outside the intersection, so the projection onto fewer than $\tau N$ such positions has probability at most $2^{\tau N}(1-1/400)^N\le e^{-N/500}$. In the complementary projection each retained pattern has class-span overlap norm at most $k(h)^{\tau N}$ by tensor products, with orthogonal patterns and tuples. The rank per true endpoint tuple is at most $\binom{T+8}{8}$ since each path amplitude depends on the frame through its nine edge counts. Splitting each overlap through the two projections, use $q^2\lambda_i\mu_j/(x_{zij}+q)^2\le q^2/4$ on the large-count projection and $q^2\lambda_i\mu_j/(x_{zij}+q)^2\le q\lambda_i/4$ on the low-count projection. The product overlap bound and Bessel's inequality give (16.3) for arbitrary independent priors.

Equation (16.3) gives the linear target for $s\ge E-g(h)$. It also controls the integral over $0<q\le q_{\rm lo}=e^{-(E-g(h))T}$ at rate at least $E$. Indeed on $q\le e^{-\gamma T}$ use $F_{\mathcal S}(q)\le q^2 9^B\binom{T+8}{8}/4$ by Bessel. Above that scale integrate (16.3). The $q^2$ term contributes $e^{-ET}$ times the displayed overhead and the $q$ term costs at most $\gamma T e^{-\gamma T}$ times that overhead.

When $c_h<E-g(h)$, the remaining floor band has $c_h<s<E-g(h)$. Its exact contribution is

$$
 \int_{q_{\rm lo}}^{q_{\rm hi}} F_{\mathcal S}(q)\,\frac{dq}{q^2}
 =\sum_{z,i,j} w_{zij}\frac{q_{\rm hi}-q_{\rm lo}}
 {(x_{zij}+q_{\rm lo})(x_{zij}+q_{\rm hi})}.
 \tag{16.4}
$$

Equivalently, the remaining task is to bound $\sum_{q_{\rm lo}<x_{zij}<q_{\rm hi}} w_{zij}/x_{zij}$ by $\exp[-ET+o(T)]$. The two resolved integrals control the weighted sums on $x_{zij}\ge q_{\rm hi}$ and $x_{zij}\le q_{\rm lo}$ within a factor of two. On the intermediate denominator band the weight in (16.4) is comparable to $1/x_{zij}$ for fixed positive band width in $s$ and sufficiently large $T$. Another equivalent target is the same weighted estimate for the remainder in (15.7), since the reconstructed term has global weighted squared norm at most $\sum_z\|X_z\|_{\rm HS}^2$ by $\mu_j/x_{zij}\le1$. The existence proof for $c_h$ supplies no comparison $c_h\ge E-g(h)$. Attaining the full fixed-contrast minimax exponent at the pair benchmark still requires control of this contribution. The retained-test estimate (16.2) also keeps the discarded trace term explicit.

## 18. Provenance and verification

The analytic reconstruction, sparse-supply theorem and retained-spectrum test use the 2 December 2026 proof *The linear small-floor gain for the stationary O(2) edge MPS*. The independent audit checks the transfer with actual endpoint masses, both prior bounds, the physical test and the remaining denominator range. The replay checks the rational curvature and earlier fixed-window scalar inequalities. The earlier seven-edge result is recorded in *Continuous-frame stationary edge MPS*, §§2–5, and its scalar comparison and sparse extension are traced in the audit. [Proof](../mps-sparse-small-tilt-20261202/proof.txt) · [Independent audit](../mps-sparse-small-tilt-20261202/audit.txt) · [Rational replay](../mps-sparse-small-tilt-20261202/replay.py)

The segmented supply model comes from §§9–12, and the all-schedule quadratic floor and physical comparison come from Theorem 13.1 and Proposition 14.1. [Theory #156](https://github.com/the-omega-institute/trureturing-source-theories/pull/156) · [Theory #174](https://github.com/the-omega-institute/trureturing-source-theories/blob/b53351533dd1aed9e6c0736bab062b83d4cc35f5/docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md#L556)

## 追加锚（本行以下为增补区）

## 19. Enlarged intermediate denominator interval

Use the stationary three-state column-transition model of §1, the frame classes at $0$ and $h$ with both physical orientations, and the actual sector spectra and common scalar floor of §15. Fix $0<h\le1$. Each hypothesis uses one shared frame across all true blocks. Allow any two independent Borel probability priors on their frames. A deterministic supply $\mathcal S$ consists of $B$ positive integer lengths $\ell_b$. Write $T=\sum_b\ell_b$, $E=E_{\rm pair}(h)=-2\log\max_{M,M'}\rho((\sqrt{M_{ij}M'_{ij}})_{ij})$ and let $c_h$ be the remainder constant of (15.1). The maximum is over the two physical frame classes. Use the actual positive eigenpairs $(\lambda_i,a_i)$ and $(\mu_j,b_j)$ in each true endpoint tuple $z$, with the true sector masses included. Let $x=\lambda_i+\mu_j$, $w=\lambda_i\mu_j|\langle a_i,b_j\rangle|^2$ and sum over $z,i,j$. Then

$$
 F_{\mathcal S}(q)=\sum w\frac{q^2}{(x+q)^2},\qquad
 W_{\mathcal S}(q)=\sum_{x\le q}w,\qquad
 K_{\mathcal S}=\sum\frac{w}{x}.
$$

Let $k(h)$ be the seven-edge overlap constant of §17, including its lower cutoff $1/2$, so the previous gain is $g(h)=-2\log k(h)/(7\cdot2000)$. Let $\kappa(h)=\min\{k(h),k_{\rm plane}(h)\}$ with $k_{\rm plane}$ specified below. All bounds also hold with $\kappa=k$ and the corresponding $g_{\rm new}$ and $s_{\rm new}$. Define

$$
\begin{aligned}
 N&=\sum_b\lfloor\ell_b/7\rfloor,\qquad D_T=9^B\binom{T+8}{8},\\
 p_*&=\frac{224336663936}{5635986328125},\qquad
 d(t\|p)=t\log(t/p)+(1-t)\log((1-t)/(1-p)),\\
 d(t_h\|p_*)&=7E,\qquad \frac1{29}<t_h<p_*,\\
 g_{\rm new}(h)&=-\frac{2t_h}{7}\log\kappa(h)>\frac{2000}{29}g(h),\qquad
 s_{\rm new}(h)=\max\{0,E-g_{\rm new}(h)\}.
\end{aligned}
$$

**Theorem 19.1 (Literal intermediate-band floor bound).** For every finite supply above, every $0<t<p_*$ and $q,q_0>0$, the solution $t_h$ is unique on the stated interval and the actual mixtures satisfy

$$
\begin{aligned}
 F_{\mathcal S}(q)
 &\le \frac{D_T}{2}q^2\kappa^{2tN}+\frac q2 e^{-N d(t\|p_*)},
 & W_{\mathcal S}(q)&\le4F_{\mathcal S}(q),\\
 \sum_{\min(\lambda_i,\mu_j)\le q_0}\frac{w}{x}
 &\le 2D_Tq_0\kappa^{2tN}+2 e^{-N d(t\|p_*)}.
\end{aligned}
\tag{19.1}
$$

For every deterministic supply with $B=o(T)$, the literal common $q=e^{-sT}$ gives, uniformly in both priors and all $s\ge s_{\rm new}(h)$,

$$
 F_{\mathcal S}(e^{-sT}),\ W_{\mathcal S}(e^{-sT})
 \le \exp[-(E+s)T+O_h(B+\log(T+1))].
 \tag{19.2}
$$

At $q_0=e^{-s_{\rm new}(h)T}$ the weighted sum in (19.1) and $\int_0^{q_0}F_{\mathcal S}(q)\,dq/q^2$ are both at most $\exp[-ET+O_h(B+\log(T+1))]$.

**Proof.** In a normalized seven-edge bridge let $L=1+2r$, $m=8/25$ and $C_\delta=1/3+r^2(1+\delta)^2/(6L^2)$. In each orientation the diagonal entries of $M(W,\delta)$ have sum $L$, squared sum $L^2C_\delta$ and individual lower bound $1/3$. Every entry is at least $m$. For each endpoint pair $(i,j)$ there are exactly two loopless three-edge backbones that visit all three vertices. At $i=j$ they are the two three-cycles. At $i\ne j$, with third vertex $k$, they are $(j,k,j,i)$ and $(j,i,k,i)$. For each backbone, the three profiles with four loops at one vertex have multiplicities $(5,1,1)$. The three profiles with two loops at each of two vertices have multiplicities $(3,3,1)$. Let $u$ be the sum of the basis-word averages for the first three profiles and $v$ twice the corresponding sum for the second three. They are orthogonal with squared norms $(S,V)=(11/5,20/3)$. At $i\ne j$ also use the two-edge backbone $(j,k,i)$ padded by one loop at any of its vertices. In each of the three choices the additional four-loop profiles have multiplicities one and $(S,V)=(3,12)$. The odd loop count identifies the padding vertex and deleting the loops identifies the backbone. Thus the witnesses have disjoint physical word supports within each sector.

For a bridge $\psi$ of closure $\delta$, one has $\langle u,\psi\rangle=C_\delta L^2f$ and $\langle u+v,\psi\rangle=L^2f$. Here $f^2$ is the backbone transition product including any padding loop, divided by $(M^7)_{ij}$. The vector $u-C_\delta(u+v)$ annihilates the closure-$\delta$ span, so $u+v$ is orthogonal to the intersection of the two spans. Each normalized witness therefore contributes to the lower bound for the squared projection onto the intersection complement. It also contributes for the projection onto the sum of the witness planes $\operatorname{span}(u,v)$. Let $p_{ij}(M)$ be the probability in the selected scheme. Multiplying its witness lower bound by the true bridge mass and summing at each starting vertex gives

$$
\begin{aligned}
 (M^7)_{ij}p_{ij}(M)&\ge L^4\left(\frac{30}{133}m^3+\mathbf 1_{i\ne j}\frac{m^2}{15}\right),\\
 \sum_i(M^7)_{ij}p_{ij}(M)&\ge L^4\left(\frac{90}{133}m^3+\frac{2}{15}m^2\right)=p_*.
\end{aligned}
$$

In a witness plane the projected class lies in the line orthogonal to $(1-C_\delta)u-C_\delta v$. Define $k_{\rm plane}$ as the maximum over the two norm pairs above of the positive cosines between the two class normals. The cosine squared in each case is

$$
 1-\frac{SV(C_h-C_0)^2}
 {((1-C_0)^2S+C_0^2V)((1-C_h)^2S+C_h^2V)}.
$$

The inner product of the normals is positive and their determinant is nonzero, so $0<k_{\rm plane}<1$. Choose the projection scheme with the smaller overlap constant and use the orthogonal plane outcomes separately in the plane scheme.

Cut each true block internally into seven-edge windows and its possible remainder. Conditional on the cut vertices, the fixed-frame vector is a tensor product of normalized bridges. The cut tuples have the actual Markov law with transfer $M^7$ and one stationary initial factor per true block. If $X$ counts informative outcomes, for $0<\xi<1$ its moment is the contraction of the transfers $(M^7)_{ij}[1-(1-\xi)p_{ij}(M)]$ over the windows. Each column sums to at most $1-(1-\xi)p_*$. The tail bound $\Pr_M(X<tN)\le e^{-N d(t\|p_*)}$ follows by Markov's inequality at $\xi=t(1-p_*)/[p_*(1-t)]$. This estimate averages over either prior.

Let $Q_-$ project onto patterns with $X<tN$ in the orthogonal sum over legal cut tuples and $Q_+$ onto the complementary patterns. For each retained pattern the projected class spaces are contained in tensor products of local class images. The product of their projectors has norm at most $\kappa^{tN}$ by the local angle bound and tensor multiplication. Orthogonality of the cut tuples and patterns gives $\|P_{U_z} Q_+ P_{V_z}\|\le\kappa^{tN}$ for the original mixture ranges $U_z,V_z$, with the inner product through $Q_+$ taken in the original physical space. For each true tuple an amplitude depends on its legal path through the nine aggregate directed-edge counts, so the rank of either mixture is at most $\binom{T+8}{8}$. Summing the squared Hilbert–Schmidt bounds over the $9^B$ true endpoint tuples gives $D_T\kappa^{2tN}$. The trace of each mixture against $Q_-$ is bounded by the tail probability. These bounds also hold for $N=0$, when $Q_-$ vanishes on legal words.

Split each inner product through $Q_++Q_-$ and use $|\alpha+\beta|^2\le2|\alpha|^2+2|\beta|^2$. The floor weights $q^2\lambda_i\mu_j/(x+q)^2$ are at most $q^2/4$ and at most $q\lambda_i/4$, respectively. Apply the Hilbert–Schmidt bound and Bessel's inequality to obtain (19.1) for the floor. For the weighted sum use $\lambda_i\mu_j/x\le q_0$ on the stated index set and $\lambda_i\mu_j/x\le\lambda_i$ for the low-count term. The floor multiplier is at least $1/4$ when $x\le q$.

The deficit bound of §15 at a common frame gives $0<E\le158/3110321$. For $t=1/29$ the Bernoulli entropy variational bound at $\xi=7/8$, with $\log(8/7)\le275/2058$, gives

$$
 d(1/29\|p_*)\ge\frac{p_*}{8}-\frac{275}{2058\cdot29}
 =\frac{41237118964723}{112122312011718750}
 >\frac{73}{200000}>7\frac{158}{3110321}.
$$

The entropy strictly decreases to zero on $(0,p_*)$. This proves existence and uniqueness of $t_h$ and the strict gain by $t_h>1/29$, $\kappa\le k<1$ and the exact fraction $1/2000$ in §17. Using $7N\ge T-6B$, (19.1) at $t_h$ gives the explicit estimate

$$
 F_{\mathcal S}(q)\le
 \tfrac12\binom{T+8}{8} e^{(\log 9+6g_{\rm new})B}q^2e^{-g_{\rm new}T}
 +\tfrac12 e^{6EB}q e^{-ET}.
 \tag{19.3}
$$

At the same $q=e^{-sT}$ in every true tuple the first term has rate $2s+g_{\rm new}\ge E+s$ if $s\ge s_{\rm new}$. The second term has rate $E+s$. The weighted sum uses the same rate calculation with one fewer factor of $q_0$. For the low-floor integral use $F_{\mathcal S}(q)\le D_Tq^2/4$ below $e^{-ET}$ by the floor weight and Bessel. Integrate (19.3) on $[e^{-ET},q_0]$, where the linear term costs at most $ET$. This proves the assertions. $\square$

For finite segmentation the inequalities $Nd(t\|p_*)\ge ET$ and $sT\ge ET+\log D_T+2tN\log\kappa$ suffice for $F_{\mathcal S}(e^{-sT})\le e^{-(E+s)T}$. The separate boundary estimate from §13 also suffices when $d_*B\ge sT$, with $E_{\rm ref}$ in place of $E$. On sparse supplies, replacing $E$ by $E_{\rm ref}$ in (19.2) costs $O_h(B)$ by the transfer comparison. More generally, for fixed $0<t<t_h$ put $d_t=d(t\|p_*)/7$ and $g_t=-2t\log\kappa/7$. If $B/T\le\beta\le(d_t-E)/(6d_t)$ and $s\ge\max\{0,E-g_t+\beta(\log 9+6g_t)\}$, (19.1) gives the linear floor bound with $O(\log(T+1))$ overhead. For each fixed $s>s_{\rm new}(h)$ these conditions allow some $\beta>0$.

## 20. Full-mixture collective risk and the remaining band

**Proposition 20.1 (Real collective POVM on the full mixtures).** For the actual trace-one mixtures $A_{\mathcal S},B_{\mathcal S}$ let $C=A_{\mathcal S}+B_{\mathcal S}$. On its support the effects are

$$
 C^{-1/2}A_{\mathcal S}C^{-1/2},\qquad
 C^{-1/2}B_{\mathcal S}C^{-1/2}.
$$

Complete the first effect by adding the orthogonal-complement projector. This real binary POVM has equal-weight Bayes error at most $4K_{\mathcal S}$ for the two arbitrary independent priors. On $B=o(T)$,

$$
 K_{\mathcal S}\le \exp\left[-T\min\left\{E,\frac{E+c_h+g_{\rm new}(h)}{2}\right\}
      +O_h(B+\log(T+1))\right].
 \tag{20.1}
$$

For the two physical Haar priors the same test has maximum of the two worst conditional errors at most $C_h(T+1)K_{\mathcal S}$. It achieves the pair exponent on sparse supplies if $c_h+g_{\rm new}(h)\ge E$.

**Proof.** The effects are positive, real and sum to the support projector before completion. Proposition 14.1 gives the error bound for these full mixtures. In its Gram argument the squared Hilbert–Schmidt norm of one off-diagonal block of the grouped square root is the equal-weight error. Interpolating from the block-diagonal Gram to the full Gram, the squared derivative norm is at most $2K_{\mathcal S}/(1-t)$ at interpolation parameter $t<1$. Integrating and using equality of the two off-diagonal block norms gives the factor $4$. The Haar Loewner comparison of §14 transfers this to the stated worst conditional bound. A maximizing fixed pair gives the converse pair exponent, using even one true tuple and its squared unnormalized overlap.

By termwise integration, $K_{\mathcal S}=\int_0^\infty F_{\mathcal S}(q)\,dq/q^2$. On $e^{-ET}\le q\le1$ combine (15.1) for arbitrary priors, in the form $A_0q+A_1$, with (19.3), in the form $L_0q^2+L_1q$. The rates of $A_0,A_1,L_0,L_1$ are $E,E+c_h,g_{\rm new},E$ up to the stated overhead. Their minimum is at most $(A_0+L_1)q+\min\{A_1,L_0q^2\}$. The linear term costs $ET$ and the integral of the minimum against $dq/q^2$ over all positive $q$ is $2\sqrt{A_1L_0}$. Below $e^{-ET}$ use $D_Tq^2/4$ and above $1$ use $\operatorname{Tr}(A_{\mathcal S}B_{\mathcal S})\le4^{-B}e^{-ET}$. This proves (20.1). $\square$

The old band $c_h<s<E-g(h)$, when nonempty, gains precisely its intersection with $s\ge s_{\rm new}(h)$ from (19.2), including $s=s_{\rm new}(h)$ if it lies in the old band. This intersection has positive width because $s_{\rm new}(h)<E-g(h)$. Equations (15.1) and (19.1) control the weighted sums at $x\ge e^{-c_hT}$ and $x\le e^{-s_{\rm new}(h)T}$, respectively. The residual interval $c_h<s<E-g_{\rm new}(h)$ remains open whenever nonempty. The estimates leave open whether $c_h+g_{\rm new}(h)\ge E$ for every $h$.

With both Haar priors, (15.3) still gives $F_{\mathcal S}(e^{-sT})\ge \exp[-(E+2s)T-O_h(B+\log(T+1))]$. The matching Haar upper exponent on the newly covered portion of the old band remains open. The parent upper bound for both Haar priors already gives the matching rate for $2s\le c_h$.

## 21. Intermediate-band provenance and verification

The proof extends the same physical experiment in Theory #198 §17. Its new steps are the disjoint loop-profile witnesses, the column-sum moment bound under the actual cut-vertex law and the explicit plane angles. The independent audit verifies the argument, includes a separate enumeration of the nine sectors and identifies the probability in each projection scheme explicitly. The exact replay checks the finite path counts, witness weights at a physical transition, the angle identity at rational contrasts and the rational threshold. The symbolic proof treats all fixed $0<h\le1$ and both orientations. [Theory #198 §17](https://github.com/the-omega-institute/trureturing-source-theories/blob/91f44f92ddff6aedcd52d2590c7f338009b2119a/docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md#L939) · [Proof](../mps-intermediate-denominator-band-20261202/proof.txt) · [Independent audit](../mps-intermediate-denominator-band-20261202/audit.txt) · [Exact replay](../mps-intermediate-denominator-band-20261202/replay.py)

## 追加锚（本行以下为增补区）

## 22. Exact coherent compression at a fixed singleton density

**Batch navigation.** This append starts from Theory dev `c8d7ec5601166c79e7b86946a4c05ff7e4c7c88f`. Sections 22–24 treat the particular true supply consisting of $n=\lfloor\theta T\rfloor$ stationary singleton preparations and one stationary block of $\ell=T-n$ edges, for every fixed $0<h\le1$ and $0<\theta<1$. They add an exact coherent representation, a common physical test within a polynomial factor of minimax risk, and the exact exponent after count pinching of sublinear diameter. They do not change earlier entries or resolve the unpinched rate formula. In particular, the $9^B$ factors and $O_h(B)$ errors in §§19–20 are not treated as subexponential for this supply, where $B=n+1=\Theta(T)$.

Use precisely the column-transition matrices, nine physical tensors, both complete $O(2)$ frame classes $\mathcal M_0,\mathcal M_h$, and internal adjacent-edge parent of §1. Each hypothesis selects one frame shared across all its true blocks; the frames of the two hypotheses are independent. Write $a=24/25$, $b=79/75$, $r=1/75$ and $p_M(i,j)=M_{ij}/3$, so $a/3\le M_{ij}\le b/3$. No true block is restarted or endpoint-conditioned in the preparation. In endpoint sector $z=(i,j)$,

$$
\rho_M^{\mathcal S}=\operatorname{diag}(p_M)^{\otimes n}\otimes
 \bigoplus_z|v_{M,z}\rangle\langle v_{M,z}|,\qquad
 v_{M,z}(x)=\frac1{\sqrt3}\prod_{s=1}^{\ell}\sqrt{M_{x_sx_{s-1}}},\qquad
 w_{M,z}=\|v_{M,z}\|^2=\frac{(M^\ell)_{ij}}3\in[a/9,b/9].
 \tag{22.1}
$$

For a null effect $0\le D\le I$, let $R_T(D)$ be the maximum of the two worst classwise conditional errors, and let $R_T^\star=\inf_D R_T(D)$. This includes complex collective effects and randomized decisions. Logarithms are natural.

**proposition 22.1 (The coherent fixed-pair benchmark, with actual masses).** Put

$$
\begin{aligned}
 G_{ij}&=\sqrt{M_{ij}N_{ij}},& E(M,N)&=-2\log\rho(G),\\
 Z_t(p,q)&=\sum_e p_e^tq_e^{1-t},& C(p,q)&=-\log\min_{0\le t\le1}Z_t(p,q),\\
 F_\theta(M,N)&=(1-\theta)E(M,N)+\theta C(p_M,p_N),&
 B_\theta&=\min_{M\in\mathcal M_0,N\in\mathcal M_h}F_\theta(M,N).
\end{aligned}
$$

Every fixed cross pair has unrestricted exponent $F_\theta(M,N)$, uniformly up to polynomial prefactors over both classes; consequently $\limsup_T(-\log R_T^\star)/T\le B_\theta$.

Proof. For $X=G$, or $X_{ij}=M_{ij}^tN_{ij}^{1-t}$ at any $t\in[0,1]$, positivity and Hölder give $a\le\rho(X)\le1$. A positive left Perron vector has coordinate ratios in $[a/b,b/a]$. Conjugating $X/\rho(X)$ by that vector gives a column-stochastic matrix with entries in $[(a/b)^2/3,(b/a)^2/3]$. Powers retain this entry band by convex combinations. Undoing the conjugation gives, uniformly in the pair and tilt,

$$
 \frac{g_-}{3}\rho(X)^\ell\le(X^\ell)_{ij}\le
 \frac{g_+}{3}\rho(X)^\ell,\qquad g_-=(a/b)^3,\quad g_+=(b/a)^3.
 \tag{22.2}
$$

The exact unnormalized overlap is $\langle v_{M,z},v_{N,z}\rangle=(G^\ell)_{ij}/3$. For a singleton word $x$ of probabilities $P_x,Q_x$, retain $A=P_xw_{M,z}$ and $B=Q_xw_{N,z}$ and set $\gamma=|\langle v_{M,z},v_{N,z}\rangle|^2/(w_{M,z}w_{N,z})$. The exact equal-prior error in this sector is

$$
 f(A,B,\gamma)=\frac{A+B-\sqrt{(A+B)^2-4AB\gamma}}4
 =\frac{AB\gamma}{A+B+\sqrt{(A+B)^2-4AB\gamma}},\qquad
 \frac{\gamma\min(A,B)}4\le f\le\frac{\gamma\min(A,B)}2.
 \tag{22.3}
$$

Here $\gamma$ is between uniform positive constants times $e^{-\ell E(M,N)}$. Summing over singleton words and all nine endpoints compares the pair error, by two uniform constants, to $e^{-\ell E}e_{\rm cl}(n;p_M,p_N)$, where $e_{\rm cl}=\frac12\sum_x\min(P_x,Q_x)$. Uniformly on $p_e,q_e\in[a/9,b/9]$, the usual tilted-type argument gives $c(n+1)^{-9}e^{-nC}\le e_{\rm cl}\le\frac12e^{-nC}$: the Chernoff-tilted law has both divergences equal to $C$, rounding its counts changes $nD$ by a bounded amount, and a type has at least $(n+1)^{-9}e^{nH}$ words. The tilt probabilities have a uniform positive lower bound, so rounding and small $n$ are covered by one $c>0$. The positive spectral projector of $P_x|v_{M,z}\rangle\langle v_{M,z}|-Q_x|v_{N,z}\rangle\langle v_{N,z}|$ attains (22.3). It is a pair-dependent test. Compactness supplies a minimizing pair for $B_\theta$, whose Bayes error lower-bounds $R_T^\star$. $\square$

**theorem 22.2 (Exact compression and positive quadrature).** The two complete families in (22.1) are statistically equivalent for every testing risk to real matrices on a common support of dimension

$$
 D_T\le9\binom{n+8}{8}\min\left\{\binom{\ell+8}{8},2048(\ell+1)\right\}=O(T^9).
 \tag{22.4}
$$

Every mixture on either full class, including a $T$-dependent mixture, has an exact positive quadrature with at most $Q_T=1024(2T+1)+4$ genuine frame atoms. The linear span of that class's density matrices has dimension at most $L_T=1024(2T+1)$.

Proof. For singleton counts $k$, set $q_k(M)=n!\prod_e(M_e/3)^{k_e}/\prod_e k_e!$. Singleton order conditional on $k$ is uniform independently of $M$, so discarding it and recovering it by uniform randomization are inverse channels on this family. Let $L_z(m)$ count legal long paths with endpoint $z$ and transition counts $m$. Their normalized uniform sums $|z,m\rangle$ are orthonormal and independent of the frame. Exactly,

$$
 v_{M,z}=\sum_{m:L_z(m)>0}\sqrt{L_z(m)/3}\prod_e M_e^{m_e/2}|z,m\rangle,
 \qquad R_M=\bigoplus_{k,z}q_k(M)|v_{M,z}\rangle\langle v_{M,z}|.
 \tag{22.5}
$$

The isometry back to path words recovers the original long block. Restricting physical effects to this support and averaging over singleton orders proves equivalence in the other direction, including arbitrary complex effects. In particular (22.5) retains every off-diagonal count amplitude.

On one orientation and closure chart, $\phi=2t$ gives $M_e=c_e+A_e\cos\phi+B_e\sin\phi$. Write $m=2j+s$, $s\in\{0,1\}^9$, and $f_s=\prod_e\sqrt{M_e}^{\,s_e}$ on the positive branches. Each coordinate in (22.5) is $f_s$ times a trigonometric polynomial of degree at most $\lfloor\ell/2\rfloor$. The common function space has dimension at most $512(\ell+1)$. Expanding coordinates in a function basis gives that many fixed physical spanning vectors. Two orientations and two closures give $2048(\ell+1)$ per endpoint, proving (22.4).

Every nonzero density entry is a constant times $\prod_e M_e^{k_e+(m_e+m'_e)/2}$. The same parity factorization puts these entries in a function space of dimension at most $512(2T+1)$ per orientation. This bounds the density-matrix linear span by $L_T$. Adjoin the constant function if needed and apply the finite-dimensional convex-hull theorem to the mean evaluation vector on the compact circle. At most $512(2T+1)+2$ evaluations reproduce every entry exactly; treating both orientation masses separately gives $Q_T$. This is exact quadrature with freely chosen nodes and positive weights, not an angular-grid approximation. Polynomial matrix order asserts neither polynomial circuit size nor efficient global optimization. $\square$

## 23. A common coherent POVM with polynomial risk comparison

**theorem 23.1 (A specified common detector and its spectral denominator).** In each complete compressed class $i\in\{0,h\}$ choose a maximum-volume simplex in its affine span, with $p_i$ genuine class states as vertices, and let $A_i$ be their equal-weight average. Compact successive coordinate minimization of the orientation labels and $(\cos\phi,\sin\phi)$ fixes ties. In affine dimension zero use its single state. Write $A=A_0$, $B=A_h$, $C=A+B$ and define, using the inverse on the support of $C$,

$$
 D_T=C^{-1/2}AC^{-1/2},\qquad I-D_T=C^{-1/2}BC^{-1/2}.
$$

Complete the first effect on the orthogonal complement and lift through (22.5). For the positive eigenpairs $(\lambda_i,a_i)$ of $A$ and $(\mu_j,b_j)$ of $B$, define

$$
 K_T=\sum_{i,j}\frac{\lambda_i\mu_j}{\lambda_i+\mu_j}
 |\langle a_i,b_j\rangle|^2.
 \qquad
 \frac{K_T}{2}\le R_T^\star\le R_T(D_T)\le4Q_TK_T
 \le8Q_TR_T^\star.
 \tag{23.1}
$$

The sum may be taken blockwise over $k,z$; the eigenvalues retain singleton probabilities, path multiplicities and endpoint masses. Zero modes contribute zero. This common real physical POVM matches both the liminf and limsup minimax rates without assuming either rate is a limit.

Proof. Trace one and Theorem 22.2 give $p_i\le L_T\le Q_T$. If $R=\sum_jc_jR_j$, $\sum_jc_j=1$, are its affine coordinates in the maximizing simplex, replacing vertex $j$ by $R$ multiplies oriented volume by $c_j$. Maximality gives $|c_j|\le1$. Hence $p_iA_i-R=\sum_j(1-c_j)R_j\ge0$, establishing exact relative domination $R\le Q_TA_i$ throughout each class.

For any effect $F$, split $\langle a_i,b_j\rangle$ through $F$ and $I-F$. Weighted Cauchy gives

$$
 \frac{\lambda_i\mu_j}{\lambda_i+\mu_j}|\langle a_i,b_j\rangle|^2
 \le\mu_j|\langle a_i,Fb_j\rangle|^2
 +\lambda_i|\langle a_i,(I-F)b_j\rangle|^2.
$$

Bessel and $F^2\le F$ give $K_T\le\operatorname{Tr}BF+\operatorname{Tr}A(I-F)$. Thus the mixture Bayes error is at least $K_T/2$, and it lower-bounds the composite risk.

For the upper bound let $U,V$ have columns $\sqrt{\lambda_i}a_i,\sqrt{\mu_j}b_j$, set $W=[U,V]$, $H=W^TW$, and $J=\operatorname{diag}(U^TU,V^TV)$. The polar identity $W^T(WW^T)^{-1/2}W=\sqrt H$ makes each mixture conditional error of $D_T$ equal to $\|(\sqrt H)_{01}\|_{\rm HS}^2$. For $H_s=(1-s)J+sH$, $s<1$, differentiating the square root by its Sylvester equation gives

$$
 \left\|\frac{d}{ds}\sqrt{H_s}\right\|_{\rm HS}^2
 \le\langle H-J,(\operatorname{Left}_{H_s}+\operatorname{Right}_{H_s})^{-1}(H-J)\rangle_{\rm HS}
 \le\frac{2K_T}{1-s}.
$$

The first inequality uses $(\sqrt x+\sqrt y)^2\ge x+y$; the second uses $H_s\ge(1-s)J$ and inverse order. Positive eigenmodes make $J$ positive definite even if $H$ is singular. Integration and continuity give $\|\sqrt H-\sqrt J\|_{\rm HS}^2\le8K_T$. Its two off-diagonal blocks have equal norm, so each conditional error is at most $4K_T$. Domination transfers this to every genuine state and proves (23.1). This construction uses the known classes, not the unknown true frames. It gives no lower bound on the small eigenvalues or evaluation of $K_T$ as $e^{-TB_\theta+o(T)}$. $\square$

## 24. Fine count cells have a strictly smaller fixed-pair exponent

Put $H_t(M,N)_{ij}=M_{ij}^tN_{ij}^{1-t}$ and define

$$
 A_\eta(M,N)=\max_{0\le t\le1}\left[-(1-\eta)\log\rho(H_t)-\eta\log Z_t(p_M,p_N)\right],
 \qquad A_\eta^\star=\min_{M\in\mathcal M_0,N\in\mathcal M_h}A_\eta(M,N).
 \tag{24.1}
$$

The same tilt occurs in both terms; their separate maxima are used only for an upper bound below.

**lemma 24.1 (The complete edge experiment and an attaining common rule).** Reading the physical edge labels of (22.1) has full-composite minimax exponent $A_\theta^\star$. A fixed cross pair has edge exponent $A_\theta(M,N)$.

Proof. Its exact Chernoff coefficient is

$$
 c_T(t)=Z_t^n\frac13\mathbf1^TH_t^\ell\mathbf1,
 \qquad g_-Z_t^n\rho(H_t)^\ell\le c_T(t)\le g_+Z_t^n\rho(H_t)^\ell.
$$

Keep the long block's single stationary factor $1/3$ and the $n$ factors already in $p_M$. Set $\eta=n/T$, $L_0=\log(b/a)$, $v_0=L_0^2(1+8b/a)$. Under the optimizing normalized tilt, the log likelihood ratio $L$ has mean zero. A tilted long-path transition is $H_{t,ij}b_{s+1}(i)/b_s(j)$, with positive suffix weights $b_s$. Every column dominates the same probability vector with mass $a/b$. Thus oscillations contract by $1-a/b$; edge increments are bounded by $L_0$, and their distance-$k$ covariances by $4L_0^2(1-a/b)^{k-1}$. Including the independent tilted singletons gives $\operatorname{Var}L\le v_0T$. Chebyshev and $\min(P,Q)\ge P^tQ^{1-t}e^{-|L|}$ yield the uniform finite bounds

$$
 \frac{3g_-}{8}e^{-TA_\eta(M,N)-2\sqrt{v_0T}}
 \le e_{\rm edge,pair}(T)\le\frac{g_+}{2}e^{-TA_\eta(M,N)}.
 \tag{24.2}
$$

Identical laws have $L=0$ and satisfy the same estimate. For distinct positive laws the minimizing tilt is interior, justifying the zero mean.

For the composite upper bound use $J_T=\lceil2\pi T^2\rceil$ equally spaced original frame angles on each orientation circle of each class. The physical entry derivative satisfies $|\partial_t\log M_e|\le4r/a=1/18$. Every record log likelihood is $T/18$-Lipschitz, so its nearest grid likelihood differs multiplicatively by at most $e^{\epsilon_T}$, $\epsilon_T=1/(36T)$. Decide null when the largest null-grid likelihood is at least the largest alternative-grid likelihood. A wrong decision implies that an opposing grid likelihood is at least $e^{-\epsilon_T}$ times the true likelihood. Markov's inequality at the pair's optimizing power, followed by a union over $2J_T$ opposing nodes, gives

$$
 R_{\rm edge}^{\rm grid}(T)\le2J_Tg_+e^{\epsilon_T}e^{-TA_\eta^\star}.
 \tag{24.3}
$$

Record likelihoods depend only on singleton counts and long transition counts, so this is a common physical count detector. The likelihood grid approximates classical probabilities multiplicatively; it is not an approximation to coherent density matrices. The costs are uniformly continuous in $\eta$ (indeed Lipschitz with constant $-\log a$). A fixed pair minimizing $A_\theta$ and (24.2) supply the converse. $\square$

**theorem 24.2 (Sublinear count diameter, including residual coherence).** In each true long-block endpoint sector, partition the transition counts into parameter-independent cells. Pinch by the physical projectors onto these cells, including their path degeneracies, and then allow every collective complex final effect. Suppose

$$
 d_T=\max_{z,c}\max_{m,m'\in c}\|m-m'\|_1=o(T).
$$

Then the resulting full-composite minimax risk satisfies $\lim_T(-\log R_{T,\rm pinch}^\star)/T=A_\theta^\star$. Each fixed cross pair has pinched exponent $A_\theta(M,N)$.

Proof. For a fixed pair the squared-amplitude ratio within a cell is $R_m=\prod_e(M_e/N_e)^{m_e}$, with $|\log R_m-\log R_{m'}|\le L_0d_T$. Multiplicities and stationary factors cancel in this ratio. Dividing $R_m$ by its mean under the normalized $N$ cell law puts the ratio of normalized coordinate probabilities in $[e^{-L_0d_T},e^{L_0d_T}]$. Positivity of the amplitudes gives squared normalized overlap $\gamma_c\ge e^{-L_0d_T}$. Only this overlap calculation normalizes a cell. The actual joint masses $A_{xzc},B_{xzc}$, including the singleton word and both endpoint weights, remain in (22.3). Consequently, even after optimizing all remaining coherence,

$$
 e_{\rm pair,pinch}(T)\ge\frac14e^{-L_0d_T}\sum_{x,z,c}\min(A_{xzc},B_{xzc})
 =\frac12e^{-L_0d_T}e_{\rm pair,cell\ record}(T)
 \ge\frac12e^{-L_0d_T}e_{\rm edge,pair}(T).
 \tag{24.4}
$$

The last step is classical data processing. A fixed pair minimizing $A_\theta$ gives the composite converse by (24.2). Conversely fine edge labels can be read after pinching without changing their probabilities, so (24.3) attains the exponent. Cells joining endpoints can be intersected with the endpoints without changing any input state, since (22.1) already has no inter-endpoint coherence. For exact count sectors $d_T=0$; the normalized vectors $|z,m\rangle$ are parameter-independent, and the pinched experiment is exactly equivalent at finite $T$ to the classical count record. There are at most $9\binom{\ell+8}{8}$ projectors. Boxes of side $w_T=o(T)$ have $d_T\le9w_T$ and obey the same result. $\square$

**proposition 24.3 (A uniform strict loss for the actual physical classes).** With $E_*(h)=\min_{M,N}E(M,N)$ and $\kappa=3900625/6219852<2/3$,

$$
\begin{aligned}
 E_*(h)&\ge\frac{18}{79}r^2h^2>0,\\
 A_\theta(M,N)&\le F_\theta(M,N)-(1-\theta)(1-\kappa)E(M,N),\\
 A_\theta^\star&\le B_\theta-(1-\theta)(1-\kappa)E_*(h)
 <B_\theta-\frac{1-\theta}{3}E_*(h)<B_\theta.
\end{aligned}
 \tag{24.5}
$$

Proof. Let $d=\|M-N\|_F$. After subtracting $P+rQ$, symmetric and skew parts have radii $r(1+\delta)/\sqrt2$ and $r(1-\delta)/\sqrt2$. Reverse triangle inequalities in these orthogonal subspaces give $d^2\ge r^2h^2$ for all independent frames. For $G$, a sum-one right Perron vector has each coordinate at least $a/3$. The exact deficit

$$
 \frac{M_{ij}+N_{ij}}2-G_{ij}
 =\frac{(M_{ij}-N_{ij})^2}{2(\sqrt{M_{ij}}+\sqrt{N_{ij}})^2}
 \ge\frac{3(M_{ij}-N_{ij})^2}{8b}
$$

therefore gives $1-\rho(G)\ge ad^2/(8b)$ and $E\ge ad^2/(4b)=(18/79)d^2$. For all positive $x,y$ and all $t\in[0,1]$, Taylor's integral remainder gives $tx+(1-t)y-x^ty^{1-t}\le(x-y)^2/[8\min(x,y)]$. For example when $x\ge y$, bound $t(1-t)y^{1-t}\int_y^x(x-s)s^{t-2}\,ds$ by $(x-y)^2/(8y)$; interchange $x,y$ for the other case.

A sum-one right Perron vector of $H_t$ has coordinates at most $b/(3a)$. Weighting its column deficits gives $1-\rho(H_t)\le bd^2/(8a^2)$. Also $d^2\le r^2(1+\sqrt{1+h^2})^2<6r^2$. Thus $u_{\max}=3br^2/(4a^2)=79/518400$, and

$$
 \max_t[-\log\rho(H_t)]\le\frac{bd^2}{8a^2(1-u_{\max})}
 \le\frac{b^2}{2a^3(1-u_{\max})}E(M,N)=\kappa E(M,N).
$$

Bounding the two terms of (24.1) separately proves the pair inequality. Apply it to a pair attaining $B_\theta$, not to an unrelated $E$-minimizer, to obtain (24.5). The gap exceeds $(1-\theta)(6/79)r^2h^2$. This is a true loss of optimal fixed-pair exponent from $F_\theta$ to $A_\theta$ for the supplied tensors; the full pinched-composite comparison is against $B_\theta$. $\square$

For a finite physical check, take $h=1$ and the common frame $u=(1,-1,0)/\sqrt2$, $v=(1,1,-2)/\sqrt6$. At $\ell=2$, endpoint $(1,1)$ has actual masses $1/9+(2+\sqrt3)/50625$ and $1/9+2(2+\sqrt3)/50625$. Its three intermediate paths have distinct counts, with probability ratios including $((154+\sqrt3)/(154+2\sqrt3))^2<1$ and $148/(148-2\sqrt3)>1$. Thus the sector carries genuine count coherence and unequal endpoint masses. At $\theta=1/2$ the asymptotic fixed-pair loss, and separately $B_{1/2}-A_{1/2}^\star$, exceed $1/148125$ by (24.5).

Count diameter is essential. A bound only on the number of cells is insufficient: one cell containing all counts is the identity channel within each endpoint. Polynomially many exact-count projectors nevertheless produce the strict fixed-pair exponent loss above. The inequality $\rho\le(\#\text{cells})\operatorname{Pinch}(\rho)$ has the wrong direction to prevent this symmetric-error loss. Coherent compression (22.5) retains macroscopic count differences and performs no such pinching.

**open 24.4 (The unpinched composite formula).** The established conclusions are precisely

$$
 A_\theta^\star\le\liminf_T\frac{-\log R_T^\star}{T}
 \le\limsup_T\frac{-\log R_T^\star}{T}\le B_\theta,
$$

together with (23.1). Existence of the unpinched limiting rate, its equality to $B_\theta$, and strict inequality from $B_\theta$ all remain unresolved. In particular a strict separation between the pinched and unpinched full-composite rates has not been proved. The missing step is control of the actual mixture denominators $\lambda_i+\mu_j$, for example $K_T\le e^{-TB_\theta+o(T)}$, or an unpinched adversarial mixture proving a smaller exponent. Polynomial support or quadrature size alone does not give this control.

## 25. Hybrid-compression provenance and verification boundary

The mathematical author is the Codex research run `next-mps-hybrid-composite-risk-20261203`, *Direction 7: Exact coherent compression and a strict actual count-pinching obstruction*, complete proof SHA-256 `59982a6ebf961cfa7300e20bcce159108c06ae345869582c7fab13c158fca039`. The separate Codex run `next-mps-hybrid-composite-audit-20261203` supplies the independent re-derivation, SHA-256 `ae5e77267f5507ebd8008a3f466933c7a7733dd42242a80c78c8f0cf205be4ab`, and its version-specific verdict. That audit treats both the earlier determinant construction and, in §5A, the maximal-simplex construction used here; their mixture spectral quantities are not identified. Its frozen `audited-input.txt` is byte-identical to the author proof identified above. [Complete author proof](../next-mps-hybrid-composite-risk-20261203/proof.txt) · [Author finite checks](../next-mps-hybrid-composite-risk-20261203/check.py) · [Independent audit](../next-mps-hybrid-composite-audit-20261203/proof.txt) · [Audit verdict](../next-mps-hybrid-composite-audit-20261203/verdict.txt) · [Audited input](../next-mps-hybrid-composite-audit-20261203/audited-input.txt) · [Exact audit replay](../next-mps-hybrid-composite-audit-20261203/replay.py)

The fixed-pair hybrid calculation and earlier density obstruction originate in the separate Codex author run `next-mps-gap-matched-povm-20261203`, complete proof SHA-256 `be7a4d3b95f0c9f91d23283bb3cbde139d8a1acc8083e25d7d3c6150d1c8ba1f`; its `audit.txt` is that author's self-audit. The separate Codex run `next-mps-restart-risk-audit-20261203` independently checks the preparation and risk calculation, complete proof SHA-256 `b1e78d51e16ae7774925c6fffdfe1a83b9a2f131943ee0e21a651c7cd05037e6`. [Earlier author proof](../next-mps-gap-matched-povm-20261203/proof.txt) · [Earlier author self-audit](../next-mps-gap-matched-povm-20261203/audit.txt) · [Earlier independent audit](../next-mps-restart-risk-audit-20261203/proof.txt)

Literature status: these appended physical-family results are `repo-derived`, with ordinary proofs in the attributed research artifacts and the arguments above; no new literature search or novelty certification is claimed. The finite-dimensional convex-hull, Perron and rank-two identities are used explicitly. The author and independent audit record their bounded main-library review at `9fa67256b1c255c58d0297ff05490ea22b119070`; it is background, not a Lean certificate for these results. The physical source baseline is separately pinned to Theory dev `c8d7ec5601166c79e7b86946a4c05ff7e4c7c88f`.

Production: the original mathematical author and the independent audit ran separately; the supplied record documents an input-version change during the audit, not a blind concurrent consensus. This editorial sibling `next-mps-hybrid-composite-publication-draft-20261203` condensed their existing proofs under `theory-volume-template` and `codex-theory-ingest`, checked the frozen-input identity and replayed their finite checks. It claims editorial responsibility only, with no additional independent mathematical authorship, new review seat or Pro consensus. The preserved companions retain their original wording and provenance.

Verification: the author checker covers exact rational constants, 36 finite physical compression/pinching cases, 108 endpoint-mixture spectral comparisons and 492 sampled transfer comparisons. The independent Python 3.12 standard-library replay uses exact arithmetic in $\mathbb Q(\sqrt3)$ for the physical witness, all nine endpoint masses and count grouping at $\ell=1,\ldots,5$. These support normalization and constants; all-$T$ and continuum assertions rest on the attributed analytic proofs. No Lean build, kernel acceptance, frozen declaration, ingestion receipt or remote required-check result is asserted for this append. Scoped ingestion and its resulting records belong to the eventual publication step.

## 追加锚（本行以下为增补区）

## 26. Finite labels at local contrast and the hybrid decision problem

This append starts from Theory dev `93b23f889cbbf1abd081fb8786daabbef4d114a2`, manuscript blob `8a493d7a814a1c147e7d45abf5cfed9fef6cd844`. [Theory #248](https://github.com/the-omega-institute/trureturing-source-theories/pull/248), merged as `f5de4a574ca8dfba86c7a0c50278a23d3d891e58`, supplied §§22–25. The present result uses its physical preparation and coherent compression, with contrast tending to zero. All earlier bytes and append anchors are retained.

Fix an integer $k\ge2$, distinct fixed $0\le d_1<\cdots<d_k$, and $0<\theta<1$. Supply $n_T$ independent stationary singletons and one independent stationary coherent block of $\ell_T$ edges, with $n_T/T\to\theta$ and $\ell_T/T\to\eta=1-\theta$. Under label $i$ every supplied block uses the same frame $W=(u,v)\in O(2)$ in $\mathbf1^\perp$ and the same contrast $\delta=d_i/\sqrt T$. Both orientations are allowed. The frame may differ between hypotheses; it is never resampled between preparations within a hypothesis. Write

$$
\begin{aligned}
M_W&=P+rQ+ruv^T, & A_W&=r(vv^T-uu^T), & B_W&=rvu^T,\\
I_W(H,K)&=\frac13\sum_{a,b}\frac{H_{ab}K_{ab}}{(M_W)_{ab}}, &
a_W^2&=I_W(A_W,A_W), & b_W&=I_W(A_W,B_W),\\
\beta_W^2&=I_W(B_W,B_W)-\frac{b_W^2}{a_W^2}, &&
\beta_*&=\min_{W\in O(2)}\beta_W>0.
\end{aligned}
\tag{26.1}
$$

Here $P,Q,r=1/75$ and the physical tensors are exactly those of §1. The entry band $[24/75,79/225]$ makes the Fisher metric positive and continuous. In the $u,v$ basis, $A_W/r=\operatorname{diag}(-1,1)$ and $B_W/r$ is an off-diagonal matrix unit. Thus $a_W>0$, $\beta_W>0$, and compactness gives the attained positive minimum in (26.1). This compact minimum is the exact constant; no numerical angle is asserted to minimize it. Its normalization agrees with §3: $\beta_*^2=8b_E$.

The physical risk is the original maximum conditional misclassification probability

$$
R_{Q,T}^{\mathrm{global}}=
\inf_{\substack{E_i\ge0\\\sum_{i=1}^kE_i=I}}
\max_{1\le i\le k}\sup_{W\in O(2)}
\left[1-\operatorname{Tr}\!\left[\left(\rho_{M(W,d_i/\sqrt T)}^{(1)\,\otimes n_T}
\otimes\rho_{M(W,d_i/\sqrt T)}^{(\ell_T)}\right)E_i\right]\right].
\tag{26.2}
$$

Let $R_{E,T}^{\mathrm{global}}$ be the same minimax loss for a randomized decision after reading every supplied physical edge. The supremum is classwise; it is not an average over labels or a loss that couples the nuisance choices in different hypotheses.

For $\alpha\ge0$, $\zeta>0$, $\beta>0$, define $V_k(\alpha,\zeta;\beta)$ as this same $k$-label minimax loss in the independent classical–quantum experiment

$$
f_i(x)=\varphi(x-\sqrt\alpha\,\beta d_i),\qquad
\psi_i(y)=(2\pi)^{-1/4}e^{-(y-\sqrt\zeta\,\beta d_i)^2/4},\qquad
f_i(x)\,dx\otimes|\psi_i\rangle\langle\psi_i|,
\tag{26.3}
$$

where $\varphi$ is the standard normal density. Let $C_k(\beta)$ be the minimax loss in $N(\beta d_i,1)$.

**proposition 26.1 (Exact finite-label optimizers).** Put $V=\operatorname{span}\{\psi_1,\ldots,\psi_k\}$. The following variational values are attained:

$$
\begin{aligned}
V_k(\alpha,\zeta;\beta)
&=\min_{E(\cdot)}\max_i\left[1-\int f_i(x)
\langle\psi_i,E_i(x)\psi_i\rangle\,dx\right]\\
&=\max_{\pi\in\Delta_k}\left[1-\int
\max_{\substack{F_i\ge0\\\sum_iF_i=I_V}}
\sum_i\pi_i f_i(x)\langle\psi_i,F_i\psi_i\rangle\,dx\right],\\
C_k(\beta)&=\max_{\pi\in\Delta_k}
\left[1-\int\max_i\{\pi_i\varphi(z-\beta d_i)\}\,dz\right].
\end{aligned}
\tag{26.4}
$$

In the first minimum, $E(x)$ is a measurable $k$-outcome POVM on $V$. A minimizing field and a maximizing prior can be chosen as a saddle point. In particular every label's error is at most $V_k$, and it equals $V_k$ on the support of the saddle prior. Conditional Bayesian effects solve the genuine finite-dimensional quantum detection SDP on $V$, whose coherent Gram matrix is $[e^{-\zeta\beta^2(d_i-d_j)^2/8}]_{ij}$.

Proof. Every measurement compresses to $V$ and every compressed POVM extends to the original coherent Hilbert space. The bounded matrix-valued POVM fields form a weak-* compact convex set in $L^\infty(\mathbb R;\operatorname{Herm}(V)^k)$: positivity and the sum constraint are weak-* closed. Each error is a continuous pairing with an $L^1$ matrix density. Convex minimax against the compact finite prior simplex gives attainment and a saddle point. For a fixed prior the pointwise SDP value is measurable: take the supremum over a countable dense set of finite-dimensional POVMs. Borel finite selections approach its integral under the bound $\sum_i\pi_i f_i(x)$. The integral equals the attained field optimum. A primal minimizer together with a dual maximizing prior gives the stated saddle point and support condition; an arbitrary Bayesian optimizer at that prior need not by itself be minimax. The classical formula follows in the same way. This is one common $k$-outcome receiver, including $k\ge3$, rather than a collection of pairwise tests. $\square$

## 27. Compact physical charts and strict finite-label separation

**theorem 27.1 (Compact-chart limit with the original labels).** On either orientation circle fix a center $W$, use the angular convention $u'=v$, $v'=-u$, and restrict label $i$ to angle $\phi_W+s/\sqrt T$, $|s|\le S$, and contrast $d_i/\sqrt T$. More generally allow supplied singleton and coherent fractions $n_T/T\to\alpha\ge0$, $\ell_T/T\to\zeta>0$, without requiring their sum to be one. If

$$
\bigcap_i[d_i b_W/a_W-Sa_W,\ d_i b_W/a_W+Sa_W]\ne\varnothing,
\tag{27.1}
$$

then the physical minimax maximum conditional error tends to $V_k(\alpha,\zeta;\beta_W)$. Reading all those physical edges instead has limit $C_k(\sqrt{\alpha+\zeta}\,\beta_W)$. For every fixed $S$ the convergence to the full two-coordinate local experiments, and hence this value convergence wherever (27.1) holds, is uniform in the chart center over both circles. Attaining sequences use actual physical $k$-outcome POVMs.

Proof. The needed input is a calculation in the current three-state model. In endpoint sector $z=(a,b)$ the unnormalized coherent vector has coordinate $3^{-1/2}\prod_t\sqrt{M_{x_t x_{t-1}}}$ on legal paths. Exactly,

$$
\rho_M^{(\ell)}=\bigoplus_z|v_{M,z}\rangle\langle v_{M,z}|,\quad
\|v_{M,z}\|^2=(M^\ell)_{ab}/3,\quad
\langle v_{M,z},v_{N,z}\rangle=(G^\ell)_{ab}/3,\quad
G_{ab}=\sqrt{M_{ab}N_{ab}}.
\tag{27.2}
$$

Singletons have the full nine-symbol law $M_{ab}/3$; their count vector is sufficient. Endpoint recording is lossless because these sectors are common orthogonal blocks. Long-block transition counts remain coherent. No independent long-path samples, artificial restart, or normalized favorable endpoint replaces (27.2).

For $h=sA_W+dB_W$, the actual nonlinear physical matrix is $M_T(h)=M_W+h/\sqrt T+O(T^{-1})$. For two such parameters, the root identity gives

$$
G_T=\overline M_T-D/T+O(T^{-3/2}),\qquad
D_{ab}=\frac{(h_{ab}-h'_{ab})^2}{8(M_W)_{ab}},\qquad
\rho(G_T)=1-\frac{\|h-h'\|_{I_W}^2}{8T}+O(T^{-3/2}).
\tag{27.3}
$$

The arithmetic mean $\overline M_T$ is exactly doubly stochastic, with Perron projector $P$. The physical positive band supplies irreducibility and a uniform spectral gap. An isolating resolvent contour controls complementary powers, including at the null's nontrivial Jordan block. Thus endpoint masses tend uniformly to $1/9$ and normalized joint Gram entries tend to $e^{-\zeta\|h-h'\|_{I_W}^2/8}$.

For a finite list of labeled local parameters use one common reference singleton law $p_0=M_W/3$. The joint likelihood vector has the Gaussian shift limit with information $\alpha I_W$. Nonlinear second-order terms have zero normalization mean and vanishing centered fluctuation. Its exact bound

$$
\mathbb E_0\Lambda_{T,h}^{,2}
=\left[1+\sum_e\frac{(p_{T,h}(e)-p_0(e))^2}{p_0(e)}\right]^{n_T}\le e^C
\tag{27.4}
$$

gives joint uniform integrability. Represent every endpoint's entire finite vector list by the columns of the positive square root of its joint Gram matrix. Matrix-square-root continuity suffices even when the limit loses rank. If several entries have label $i$, group all their prior-weighted likelihood/state matrices into $H_i$. The conditional success functional $\max_{F_i\ge0,\sum_iF_i=I}\sum_i\operatorname{Tr}H_iF_i$ is continuous and bounded by $\sum_i\operatorname{Tr}H_i$. Equations (27.3)–(27.4) therefore give Bayesian convergence with the original label assignments. The uniform $\ell^1$ Lipschitz bound in the finite-list prior upgrades it to finite-list minimax convergence.

For each fixed chart the physical root fidelity is exactly $(1/3)\mathbf1^TG_T^{\ell_T}\mathbf1$ times the singleton affinities. The positive-band Hellinger estimate and the trace-distance/fidelity inequality give a common Lipschitz trace-distance modulus in local parameters. This bounds the change of any assigned outcome probability, uniformly over all receivers. First take $T\to\infty$ on a fixed finite net in each label, and only then refine the net. This proves compact minimax convergence and lifts finite-net effects to physical POVMs; no strong experiment-equivalence assertion on an arbitrarily growing domain is needed.

Uniformity in the center is also proved at this fixed-net stage. From any sequence of centers allegedly violating it, take a convergent subsequence on one of the two compact circles. The entry bounds, derivatives, Fisher inverses, resolvent bounds and fidelity modulus are uniform there. The same triangular-array bounded-symbol CLT, second-moment bound and finite Gram argument along that subsequence give its limiting center's experiment. Finite-net convergence followed by net refinement contradicts the violation; the limiting risk is continuous in the center by its common trace-distance modulus.

For the full-edge record, the long-path score $H_{X_t X_{t-1}}/(M_W)_{X_t X_{t-1}}$ is a bounded martingale difference because the columns of $H$ sum to zero. Stationarity gives same-time covariance $I_W$ and zero off-time covariance. Uniform mixing gives convergence of predictable quadratic variations; the martingale CLT and columnwise log expansion give information $\zeta I_W$. Iterating the column bound $\sum_a(M_T(h)_{ab})^2/(M_W)_{ab}\le1+C/T$ supplies the likelihood second moment. The singleton information adds independently. The same finite-list and net proof therefore applies to the actual classical path record.

In Fisher-orthonormal coordinates the signal is $(a_Ws+d_i b_W/a_W,\beta_Wd_i)$. The classical factors separate by coordinates, and the coherent kernel factors by the same coordinates. Equality of all Gram kernels gives one common isometry on their closed spans. Discarding both parallel factors yields (26.3). For the reverse bound choose one $c$ in (27.1) and, in label $i$, the actual local nuisance $s_i=(c-d_i b_W/a_W)/a_W$. Both parallel means are then common to every label. Attaching or discarding their common ancillary state preserves every label's error. This proves equality of the reduced values; the full-edge argument uses the same common $c$. The complete argument is retained in [the compact proof](../next-mps-multilabel-physical-local-20261203/proof.txt) and [its independent audit, §§2–4](../next-mps-multilabel-physical-local-20261203/audit.txt). $\square$

**lemma 27.2 (Strict hybrid advantage for finite labels).** For the fixed contrasts above and $0<\theta<1$,

$$
V_k(\theta,1-\theta;\beta)<C_k(\beta)\qquad(\beta>0).
\tag{27.5}
$$

Proof. Measuring coherent position yields independent normals with means $(\sqrt\theta\,\beta d_i,\sqrt{1-\theta}\,\beta d_i)$. Their orthogonal rotation gives $N(\beta d_i,1)$ and a common independent standard normal. Fix a prior supported on at least two labels and a finite classical coordinate $x$. The positive conditional weights are $a_i=\pi_i f_i(x)$. The extreme shifted wavefunctions own opposite tails in the position MAP rule; their decision regions $D_i,D_j$ contain intervals of positive length. Put $P_i=1_{D_i}$ and $A_i=a_i|\psi_i\rangle\langle\psi_i|$. If this receiver were optimal, conjugating all its effects by finite-rank unitaries rotating any $f\in\operatorname{ran}P_i$ and $g\in\operatorname{ran}P_j$ would force $P_i(A_i-A_j)P_j=0$. The derivative is $2\operatorname{Re}\langle f,(A_i-A_j)g\rangle$; phase choices test its imaginary part. Vanishing would imply $a_i\psi_i(y)\psi_i(z)=a_j\psi_j(y)\psi_j(z)$ almost everywhere on $D_i\times D_j$. The ratio $\psi_i(y)/\psi_j(y)$ is an exponential with nonzero linear slope, so this is impossible on an interval. A valid quantum receiver strictly improves conditional success for every finite $x$.

On the finite coherent span, a countable dense family of POVMs gives a measurable conditional optimum. Finite Borel selections approach its integral under the integrable bound $\sum_i a_i(x)$. Its positive pointwise gap has positive integral, so some finite selection already strictly improves the Bayes risk. At a prior maximizing the hybrid Bayes risk, this strict improvement proves (27.5) if its support has at least two labels. If it has one label, that hybrid value is zero while the classical minimax value is positive by any two-supported equal prior and positive Gaussian overlap. This proves the minimax gap without binary symmetry or a uniform gap over all nondegenerate priors. See [the exact audit, §§5–7](../next-mps-multilabel-physical-local-20261203/audit.txt). $\square$

## 28. Full O(2) nuisance with a paid singleton pilot

**lemma 28.1 (A common attenuation channel and the least Fisher frame).** For $\beta_2\ge\beta_1>0$, a channel independent of the label maps every state of (26.3) at $\beta_2$ exactly to its state at $\beta_1$. Consequently $V_k$ and $C_k$ are nonincreasing in $\beta$, and

$$
\sup_W V_k(\alpha,\zeta;\beta_W)=V_k(\alpha,\zeta;\beta_*).
\tag{28.1}
$$

These risks are continuous in their displayed parameters on compact sets with $\beta,\zeta>0$, including $\alpha=0$.

Proof. Set $c=\beta_1/\beta_2$. Send the classical coordinate to $cX+\sqrt{1-c^2}Z$ with independent standard normal $Z$. Add a zero-mean coherent Gaussian mode and apply the orthogonal coordinate rotation sending the mean $(t,0)$ to $(ct,-\sqrt{1-c^2}t)$. Isotropic covariance makes the output wavefunction a product of the two corresponding Gaussian translates. Tracing out its second mode gives exactly $|\psi_{ct}\rangle\langle\psi_{ct}|$. The same channel works for all $t=\sqrt\zeta\,\beta_2d_i$, hence for every label simultaneously; at $c=1$ use the identity. Pulling a target POVM back through the channel preserves each label's risk. The extra mode and classical noise are receiver ancillas, not informative preparations. Continuity follows from $L^1$ continuity of Gaussian densities and trace-norm continuity of the pure translates, uniformly over the fixed finite list. $\square$

**lemma 28.2 (Uniform physical localization and fixed-chart tests).** For every sufficiently large fixed integer $j>2/\theta$, reading $m_{T,j}=\lfloor T/j\rfloor$ of the supplied singletons gives a finite-valued frame estimate and rounded center such that

$$
\sup_{i,W}\Pr_{i,W}\!\left\{\text{wrong orientation or }
\sqrt T\,\operatorname{dist}_{\pi}(\widehat W,W)>j/2\right\}
\le Ce^{-cj}+Ce^{-cT/j}.
\tag{28.2}
$$

Here $\widehat W$ is the fine-grid estimate, distance on each frame circle is modulo $\pi$, and the constants are independent of $i,W,j,T$ in the fixed-$j$, sufficiently-large-$T$ sense. A further rounding with angular mesh at most $T^{-1/2}$ places the true frame in the selected chart $|s|\le j$ on the good event. The remaining singleton fraction is $\alpha_j=\theta-1/j$; the remaining coherent fraction is still $\eta=1-\theta$.

Proof. The physical null map identifies only $W\sim-W$. In one orientation its exact chord is

$$
\|M(\phi,0)-M(\psi,0)\|_F=\sqrt2\,r|\sin(\phi-\psi)|.
\tag{28.3}
$$

Its skew part is constant on each orientation circle, with opposite signs; the two null components have matrix separation at least $\sqrt2\,r$. These facts follow by splitting $uv^T$ into its symmetric and skew parts. Thus the inverse angular map is uniformly Lipschitz locally, and the orientation is identifiable. Set $\widehat M$ to three times the empirical nine-symbol frequencies. Under every label it estimates the true $M(W,d_i/\sqrt T)$, whose distance from $M(W,0)$ is at most $rd_k/\sqrt T$. Fit $\widehat M$ to an angular grid of mesh at most $T^{-1}$ on both null circles, using a fixed tie order. The chosen null matrix differs from the true null matrix by at most

$$
2\|\widehat M-M(W,d_i/\sqrt T)\|_F+2rd_k/\sqrt T+O(T^{-1}).
\tag{28.4}
$$

Hoeffding bounds for the nine frequencies, (28.3), and component separation give (28.2). The local tail exponent is of order $(T/j)(j/\sqrt T)^2=j$; the fixed contrast bias is absorbed by large fixed $j$. The nonlocal failure probability is $O(e^{-cT/j})$. Coarse rounding costs a bounded local displacement, absorbed by the $j/2$ margin. All choices are finite and measurable.

The pilot and the remaining states are independent under each fixed label and frame. The pilot removes $T/j+O(1)$ singletons and no coherent edges: $\alpha_j+\eta=1-1/j$. Define

$$
S_0=\sup_W\frac{(d_k-d_1)|b_W|}{2a_W^2}<\infty.
\tag{28.5}
$$

For fixed $j>S_0$ all centers satisfy (27.1) with $S=j$. Theorem 27.1 applies uniformly in the center with fractions $\alpha_j,\eta$. For all sufficiently large $T$ depending on this fixed $j$, choose an actual compact-chart physical POVM at each possible rounded center with maximum error at most $V_k(\alpha_j,\eta;\beta_*)+1/j$, using (28.1). There are finitely many centers at each $T$; their conditional selection defines one physical $k$-outcome POVM. The uniform center bound applies to whichever center the pilot selects, without a union bound over centers. $\square$

**theorem 28.3 (All-O(2) finite-label local minimax values and strict full-edge gap).** For the actual physical experiment and loss (26.2),

$$
\lim_{T\to\infty}R_{Q,T}^{\mathrm{global}}
=V_k(\theta,\eta;\beta_*)
<C_k(\beta_*)
=\lim_{T\to\infty}R_{E,T}^{\mathrm{global}}.
\tag{28.6}
$$

In particular $R_{Q,T}^{\mathrm{global}}<R_{E,T}^{\mathrm{global}}$ for every sufficiently large $T$, with one receiver common to all labels and both orientation components.

Proof. Choose a frame attaining $\beta_*$ and restrict each global class to its actual local chart with one fixed $S>S_0$. The common-parallel-coordinate subexperiment in Theorem 27.1 gives the quantum and classical lower limits in (28.6), preserving all $k$ labels and their individual losses.

For the upper limit, Lemma 28.2 gives, for every sufficiently large fixed $j$ and then all sufficiently large $T$,

$$
R_{Q,T}^{\mathrm{global}}
\le V_k(\theta-1/j,\eta;\beta_*)+1/j+Ce^{-cj}+Ce^{-cT/j}.
\tag{28.7}
$$

Choose strictly increasing deterministic thresholds $N_j\ge j^3$ so all the fixed-$j$ localization and uniform local-test bounds hold for every $T\ge N_j$. Let $j(T)$ be the largest eligible index. Then $j(T)\to\infty$, $m_{T,j(T)}/T\to0$ and $T/j(T)\to\infty$. Equation (28.7) and continuity prove the matching quantum upper limit. This is a diagonal use of fixed compact theorems, with no asserted rate for LAN on rapidly growing charts.

For the full-edge decision use the same paid pilot. The remaining local efficient score has total information $(\alpha_j+\eta)I_W=(1-1/j)I_W$. Its perpendicular mean is $\sqrt{1-1/j}\,\beta_Wd_i$. Classical attenuation and Theorem 27.1 give the upper bound $C_k(\sqrt{1-1/j}\,\beta_*)+1/j+Ce^{-cj}+Ce^{-cT/j}$. The same diagonal limit proves the classical equality. Lemma 27.2 supplies the strictly positive limiting gap and hence the eventual physical gap. The proof asserts existence of physical POVMs, not an efficient synthesis algorithm. $\square$

## 29. Sources, native reuse and the remaining measurement questions

The compact finite-label mathematical author is the Codex run `next-mps-multilabel-physical-local-20261203`, [proof](../next-mps-multilabel-physical-local-20261203/proof.txt), SHA-256 `fe29e1cf629d79f4c105013e9ddb5d24c6606ba54753272ad667f9320d237abf`. The supplied [independent compact-proof audit](../next-mps-multilabel-physical-local-20261203/audit.txt), SHA-256 `b52dc91a9601094bb4e10e1fd6c3a593f91f7408d59185ef8beda5fc5d5777a0`, also supplies the separately stated [all-O(2) extension](../next-mps-multilabel-physical-local-20261203/extension.txt), SHA-256 `6e4ea6793bec9ed3e1990a351c6714fb3a27fb14ff88af501ee1bfff6d77642b`. That audit's verdict on the compact proof is not described as an independent verdict on its own extension. This publication-draft run independently checked the extension's physical geometry, uniform finite-net argument, paid pilot, diagonal limit and common attenuation before including it; it used no other agents or Pro review. The earlier [two-label physical audit](../next-mps-local-hybrid-gaussian-audit-20261203/proof.txt), [two-label author proof](../next-mps-local-hybrid-gaussian-20261203/proof.txt), and [mixture-denominator proof](../next-mps-mixture-denominator-20261203/proof.txt) are retained as exact proof-chain companions. The present finite-label argument is explicitly supplied above and in the current audit.

Native main-project source was read at `90d8466173547e793adedfead10f9ae2b7375399`, the exact revision recorded by the compact audit. With prefix `D5.S3.`, the following declarations have these precise roles. They are source-level reuse context, not formal acceptance of this append.

| Native pinned declaration | Scope used or distinguished here |
| --- | --- |
| [`Combinatorics.Graph.Pressure.MarkovAdditive.Stationary.perronVector_spec` and `globalDoob_stochastic`](https://github.com/the-omega-institute/trureturing/blob/90d8466173547e793adedfead10f9ae2b7375399/D5/S3/Combinatorics/Graph/Pressure/MarkovAdditiveGlobal.lean) | For an irreducible finite matrix and a `Stationary` datum: a positive normalized Perron eigenvector and a row-stochastic Doob transform with the original positive support. The present column-transition Perron expansion is proved in (27.3), with the physical band's uniform estimates. |
| [`Combinatorics.Graph.LegalWords.ConditionalBornFisher.normalizer_eq_power`, `endpoint_power_formula`, `conditional_fisher_rate_tendsto`](https://github.com/the-omega-institute/trureturing/blob/90d8466173547e793adedfead10f9ae2b7375399/D5/S3/Combinatorics/Graph/LegalWords/ConditionalBornFisher.lean) | Endpoint normalization/powers and conditional Fisher rate for that declaration's Boolean legal-word chain (the Fisher limit assumes $0<q<1$). These do not instantiate the current three-state MPS, whose exact endpoint formula is (27.2). |
| [`Estimation.LeCamTight.le_cam_two_point_sum_tight`](https://github.com/the-omega-institute/trureturing/blob/90d8466173547e793adedfead10f9ae2b7375399/D5/S3/Estimation/LeCamTight.lean) | For finite equal-mass functions with unit mass, the event $p\le q$ attains total error $1-\operatorname{TV}(p,q)$. This is a finite classical two-point sum-error identity, not the $k$-label maximum-error optimization (26.4). |
| [`Estimation.ErrorExponents.ChernoffInformationZeroCriterion.same_law_iff_chernoff_information_zero`](https://github.com/the-omega-institute/trureturing/blob/90d8466173547e793adedfead10f9ae2b7375399/D5/S3/Estimation/ErrorExponents/ChernoffInformationZeroCriterion.lean) | Equality of finite normalized nonnegative laws iff Chernoff information is zero; it supplies no local composite convergence or continuum exponent. |
| [`QuantumChannels.Pinching.pinching_apply` and `pinching_idempotent`](https://github.com/the-omega-institute/trureturing/blob/90d8466173547e793adedfead10f9ae2b7375399/D5/S3/QuantumChannels/Pinching.lean) | Standard-basis qubit pinching, which kills off-diagonal entries. The Gaussian attenuation in Lemma 28.1 is explicitly constructed and is not this operation. |

The claims here are `repo-derived` ordinary analytic results. The current audit records bounded primary-source reads of Guţă, arXiv:1007.0434v4, Theorem 4; Guţă–Kiukas, arXiv:1402.3535v1, Lemmas 4–5 and the opening of §5; Guţă–Kiukas, arXiv:1601.04355v2, Theorem 2; Fuchs–van de Graaf, arXiv:quant-ph/9712042v2, Proposition 1 and equation (46); and Eldar–Megretski–Verghese, arXiv:quant-ph/0205178v1, equations (20)–(23) and Theorem 1. Those supply precedents and distance/detection tools, not the present discrete two-parameter hybrid theorem. In particular no general eventual-rank-equality statement is used in the Gram-square-root step. This publication run read the retained mathematical arguments and pinned native sources; it did not perform a fresh literature search or claim priority. The exact [finite checker](../next-mps-multilabel-physical-local-20261203/check.py), [recorded results](../next-mps-multilabel-physical-local-20261203/check-results.json), [evidence](../next-mps-multilabel-physical-local-20261203/evidence.json), and [native source pins](../next-mps-multilabel-physical-local-20261203/canonical-source-pins.json) retain their original bytes. The numerical checks corroborate finite identities and a strict homodyne rotation; they are not proofs of the quantified limits.

**open 29.1 (Fixed contrast and arbitrary segmentation remain open).** Equation (28.6) concerns only fixed finite labels at $d_i/\sqrt T$ in the specified singleton-plus-long-block supply. It does not give exponentially accurate approximation at a fixed positive contrast, settle the unpinched continuum exponent or mixture-denominator question of open 24.4, or resolve the original measurement problem over all deterministic segmentations. The earlier open statements and their scopes are retained. Narrow charts without a common parallel coordinate, coalescing or growing label lists, and efficient receiver implementation are not asserted by these theorems. No Lean build, kernel check, frozen declaration, coverage receipt, native ingestion result, or remote required-check acceptance is claimed by this draft. Existing source metadata, authorship and licensing are preserved; scoped native ingestion is an eventual publication operation.

## 追加锚（本行以下为增补区）

## 30. Exponential cost of truncating the singleton frame posterior

**Theorem 30.1 (Equal support and exponential denominator loss).** Fix $h,\theta\in(0,1)$, or allow $h=1$. Use the physical supply with $n=\lfloor\theta T\rfloor$ true singletons and one length-$\ell=T-n$ block. Both Haar mixtures retain both frame orientations. In the sector with all singleton labels $(1,1)$ and long-block endpoints $(2,2)$, let $A_{\delta,T}$ be the actual mixture block for $\delta\in\{0,h\}$. Truncate the two conditional frame posteriors to angular distance at most $n^{-1/3}$ from their singleton likelihood maxima and normalize each restricted block $A_{\delta,T}^{c}$ to its original block trace. Each core has conditional probability tending to one and each full and restricted block has the same kernel. If
$$
\mathcal S_T(X)=A_{0,T}X+XA_{h,T},
\qquad
\mathcal S_T^{c}(X)=A_{0,T}^{c}X+XA_{h,T}^{c},
$$
then there is a physical rank-one test $X_T$ for which
$$
\lim_{T\to\infty}\frac1T\log
\frac{\langle X_T,\mathcal S_T X_T\rangle}{\langle X_T,\mathcal S_T^{c}X_T\rangle}
\ge \frac{24}{10693}(1-\theta)^2.
$$
Thus a two-sided subexponential Loewner comparison of these denominators fails on their common support.

Write $r=1/75$, $P=\mathbf1\mathbf1^\top/3$ and $Q=I-P$. In the plane $\mathbf1^\perp$ take $e=(2,-1,-1)/\sqrt6$ and $f=(0,-1,1)/\sqrt2$. Set $J=ef^\top-fe^\top$ and $S(x)=\cos x(ee^\top-ff^\top)+\sin x(ef^\top+fe^\top)$. The frames of the two orientations are exactly
$$
M_{\delta,\sigma}(x)=P+rQ+\tfrac{r(1+\delta)}2 S(x)+\tfrac{\sigma r(1-\delta)}2 J,qquad \sigma\in\{-1,1\}.
$$
This is the original ordered-frame formula after a planar rotation by $x/2$, with the two skew signs. Put $c=77/225$, $d_\delta=(1+\delta)/225$. The diagonal entries are $c+d_\delta\cos x$ and the two shifts by $\pm2\pi/3$. The squared norm of the physical path vector $v_{M,z}$ in endpoint sector $z=(2,2)$ is $(M^\ell)_{22}/3\in[a/9,b/9]$ by the entry band of §22. The actual block averages $q(M)|v_{M,z}\rangle\langle v_{M,z}|$ over both charts, with $q(M)=(M_{11}/3)^n$. Thus the conditional posterior weights are proportional to $q(M)\|v_{M,z}\|^2$, including the endpoint factor.

The interval $|x|\le n^{-1/2}$ has probability density relative to the peak likelihood bounded below by a fixed positive constant. Outside the core $|x|\le n^{-1/3}$ the singleton likelihood is bounded by its maximum times $\exp(-c_1n^{1/3})$ for a fixed $c_1>0$, by $1-\cos x\ge2x^2/\pi^2$. The endpoint band changes these estimates by bounded factors. The core probability $p_{\delta,T}$ therefore tends to one. The restricted block is the integral over the core divided by $p_{\delta,T}$. A vector in its kernel has scalar inner products with the physical paths vanishing on an open interval in each orientation. Analyticity of the square-root entries under the positive entry band makes them vanish throughout each circle. This gives equality of kernels.

Let $y_T$ be the literal path with all its long edges equal to $(2,2)$ and take $X_T=|y_T\rangle\langle y_T|$. The full quadratic form for an individual block equals
$$
3^{-(n+1)}\int_{-\pi}^{\pi}
[c+d_\delta\cos x]^n[c+d_\delta\cos(x-2\pi/3)]^\ell\,\frac{dx}{2\pi}.
$$
For the core form restrict to $|x|\le n^{-1/3}$ and divide by $p_{\delta,T}$. Put $F_\delta(x)=\theta\log[c+d_\delta\cos x]+(1-\theta)\log[c+d_\delta\cos(x-2\pi/3)]$. Compact Laplace estimates give rates $-\theta\log3+\max F_\delta$ and $-\theta\log3+F_\delta(0)$ for the full and core forms, respectively. In the shrinking integral the interval has subexponential length and the limiting exponent is uniform on it. Both class masses are thus retained in the two sums defining the denominator forms.

Direct differentiation gives $F_\delta'(0)=(1-\theta)\sqrt3(1+\delta)/(153-\delta)$. The physical entry band bounds $|F_\delta''|$ by $L=37/1296$. Taylor's inequality gives $\max F_\delta-F_\delta(0)\ge F_\delta'(0)^2/(2L)\ge (24/10693)(1-\theta)^2$. The summed forms take the maximum exponent over the two closures. Applying the individual gap bound for the closure that attains the core maximum gives the assertion. Restriction to the common support permits taking inverses in the Loewner comparison, so the opposite direction for the inverse denominators also needs an exponential factor.

**Corollary 30.2 (The same loss on typical singleton types).** For either closure $\delta\in\{0,h\}$, fix $M_*=M_{\delta,+}(0)$, round the singleton counts to the type $M_*/3$ with errors at most one, and retain the same endpoint sector and angular cores. The one-class covariance comparison with its trace-preserving posterior restriction fails with the same exponential lower bound. The chosen types have polynomial probability under $M_*$.

The multinomial term is common to the full and restricted integrals. With $p_*=M_*/3$, the limiting singleton log likelihood for a candidate matrix is $f(M)=\sum_e p_{*,e}\log(M_e/3)$, maximized at $M_*$. Rounding changes the log likelihood by a bounded amount, with the common multinomial term left aside. The deficit in $f$ is $D(p_*\Vert M/3)$. The positive entry band and Taylor's inequality give $D(p_*\Vert M/3)\ge a\|M-M_*\|_F^2/(2b^2)$, and the symmetric rotating part alone bounds the squared difference below by $2r^2(1+\delta)^2\sin^2(x/2)$. The core mass tends to one by the same neighborhood estimates. The derivative of the plus-chart likelihood vanishes at $x=0$ because the entries sum to a constant. Its second derivative is bounded by $L$ since the entry amplitudes are at most $d_\delta$. Adding the long-path logarithm recovers the derivative and the Taylor gain of Theorem 30.1. Stirling's bounds at counts within one of their means give type probability bounded below by a positive constant times $n^{-4}$.

These results use the literal physical count compression and unnormalized mixture blocks of §§22–23. They establish a denominator comparison obstruction. The unpinched composite exponent and numerator-weighted denominator estimates in open 24.4 remain open. The replay checks the physical chart and rational constants, with numerical integral evaluations as corroboration. [Replay](../mps-posterior-core-denominator-20261203/replay.py)

## 追加锚（本行以下为增补区）

## 31. Strict composite gain at positive singleton density

**定理 31.1 (Actual Sylvester bound and a strict fixed-contrast gain).** Keep the stationary continuous-$O(2)$ model of §22, with the original tensors, endpoint states and adjacent-edge parent. Fix a singleton density $\theta\in(0,1)$. Supply $\lfloor\theta T\rfloor$ actual stationary singletons and one stationary coherent block of the remaining edges. There are $\epsilon_\theta,h_\theta>0$ such that for every fixed $0<h<h_\theta$ and for arbitrary priors on the two complete frame classes, their actual mixture blocks $A_{kz},B_{kz}$ obey
$$
K_T=\sum_{k,z,i,j}\frac{\lambda_i\mu_j}{\lambda_i+\mu_j}
                |\langle a_i,b_j\rangle|^2
\le C_{\theta,h}(T+1)^2 e^{-T(b_E+\epsilon_\theta)h^2}.
$$
The eigenpairs here retain the unnormalized masses of the singleton and endpoint sectors. The constant $b_E$ is the original full-edge contrast coefficient of §10. The joint square-root POVM of Theorem 23.1 on the actual unpinched state satisfies
$$
\liminf_{T\to\infty}-T^{-1}\log R_T(D_T)
\ge A_\theta^\star(h)+\frac{\epsilon_\theta}{2}h^2 ,
$$
where $A_\theta^\star(h)$ is the full-composite exponent after exact count pinching. The constants may be chosen uniformly for $\theta$ in a compact subinterval of $(0,1)$.

*Proof.* At this supply density the number of disjoint buffered windows in Theorem 10.1 is linear in $T$. Its common-tilt physical detector gives a strict small-contrast gain beyond the full-edge coefficient. Independently, the seven-edge construction below realizes the same implication with explicit constants. Combining either detector with the any-effect bound in Theorem 23.1 controls the actual mixture numerator. [Full proof, §§2–9](../mps-actual-sylvester-positive-density-20261203/proof.txt)

Use the physical path backbone $1\to2\to3\to1$ with four inserted loops. Let $U$ be the sum of word averages with all four loops at one vertex and $V$ twice the sum of word averages with two loops at each of two vertices. On their fourteen-word support put $\xi=(1-C_0)U-C_0V$, with $C_0=3953/11858$. Then $\|\xi\|^2=103564535/60262356$. The fixed projection $P_0$ onto $\xi$ annihilates the normalized seven-edge return bridge of every null frame. Its squared projected contrast derivative is
$$
\frac{r^4 M_{21}M_{32}M_{13}}
     {9(M^7)_{11}\|\xi\|^2}
\ge\lambda_\ast:=\frac{r^4a^3}{81b\|\xi\|^2}>0
$$
at every null frame, where $r=1/75$, $a=24/25$ and $b=79/75$ are the original band parameters. An angle derivative is annihilated because the whole null orbit is annihilated. Use a click effect $P_0/64$ and measure path coordinates after the filter $(I-P_0/64)^{1/2}$ on the remaining branch. The good probabilities are at least $49/64$ times the original bridge probabilities throughout the physical band.

For a pair at angular separation of order $h$, the ratio of conditional good to edge affinities at a common tilt $s\in[1/4,1/2)$ is
$$
1-\frac{\lambda}{64}(1-s)(1-2s)h^2+O(h^3),
\qquad \lambda\ge\lambda_\ast .
$$
The missing good mass is part of this expansion. On the actual long block use disjoint nine-edge groups, read the two buffering edges and apply the fixed detector on the marked middle return bridge. In the normalized real edge likelihood tilt, the conditional marked-bridge probability given the outer endpoints is at least $a^9/(9b)$. Thus a positive density of those bridges contributes a linear gain in $1/2-s$, while moving the full-edge tilt from $1/2$ costs quadratically in $1/2-s$. The singletons exclude frame pairs farther apart than a large constant times $h$ at the target exponent scale. One common tilt then gives an affinity gain $\epsilon_\theta h^2$ beyond $b_E h^2$. An angular likelihood net of mesh $(T+1)^{-2}$ for each orientation turns this into one physical test with maximum conditional risk at most $C_{\theta,h}(T+1)^2e^{-T(b_E+\epsilon_\theta)h^2}$. This net is used for classical likelihood evaluation of the measurement outcomes. The quantum mixture sectors remain the actual ones. At $\theta=1/2$ the explicit choice in the proof has $\epsilon_{1/2}>1.23\cdot10^{-26}$.

For $Y_{kz}=\sqrt{A_{kz}}\sqrt{B_{kz}}$, the displayed $K_T$ is exactly the sum of $\langle Y_{kz},(L_{A_{kz}}+R_{B_{kz}})^+Y_{kz}\rangle$. Theorem 23.1 bounds it by the sum of the conditional mixture errors of any test. Averaging the constructed physical test over the independent priors therefore proves the first bound. Apply the upper comparison $R_T(D_T)\le4 Q_TK_T$ from that theorem with $Q_T$ polynomial in $T$. The actual pinched exponent satisfies $A_\theta^\star(h)\le b_Eh^2+O(h^3)$ by testing the minimizing full-edge tangent pair in the physical model. Reducing $h_\theta$ gives the strict separation. [Portable finite replay](../mps-actual-sylvester-positive-density-20261203/replay.py)

**推论 31.2 (Regularization on the actual overlap weights).** For any common cutoff $q>0$, write $x=\lambda_i+\mu_j$ and $w=\lambda_i\mu_j|\langle a_i,b_j\rangle|^2$ over all actual mixture sectors. Then
$$
\sum w\frac{q^2}{(x+q)^2}\le\frac q4 K_T,\qquad
\sum_{x\le q}w\le qK_T.
$$
For $q=e^{-sT}$ and every fixed $s>0$, both quantities thus have lower decay exponent at least $(b_E+\epsilon_\theta)h^2+s$ on the fixed positive-contrast range of Theorem 31.1.

*Proof.* Use $q^2x/(x+q)^2\le q/4$ and $x\le q$ on the second sum, then sum against $w/x$ on the positive support. Zero modes contribute zero.

Theorem 31.1 settles the strict separation question in §24.4 for the stated nonempty contrast interval. Existence and evaluation of the unpinched limiting exponent, its comparison with $B_\theta$, and the full small-regularization rate at arbitrary fixed contrast remain open. The qualitative implication uses the original buffered detector and the any-effect comparison already proved in this volume. The seven-edge weak instrument gives a direct construction with explicit uniform positive constants. [Author derivation and source scope](../mps-actual-sylvester-positive-density-20261203/proof.txt)

## 32. Exact single-block minimum for a universal null-dark bridge

This append uses Theory dev `7c46e1d04c0f55922c94de07f95445844851444e` and the original stationary three-state tensors of §§1 and 22. Write $r=1/75$, $a=24/25$, $b=79/75$ and $L=1+2r$. The null has closure $\delta=0$ and the alternative has closure $\delta=h$. Each class includes both complete orientation circles of $O(2)$, with independent frame choices. A null-dark effect means one fixed physical effect whose click probability vanishes on every null frame.

**定理 32.1 (Five edges are necessary and sufficient in one coherent block).** For every fixed $h\in(0,1]$, the minimum length of a single supplied stationary coherent block admitting a null-dark effect with strictly positive click probability at every alternative frame is exactly five. The same minimum holds if positivity is required at only one alternative frame. A rank-one projection on six physical words realizes five edges, independently of $h$. For every length $m\le4$, any positive complex effect that is null-dark also has zero click probability on every alternative, including effects mixing endpoint sectors.

**Construction.** Put $d_i=M_{ii}$. On either orientation circle choose an angular coordinate $\phi$ with

$$
\begin{aligned}
d_i&=L/3+D_\delta\cos(\phi+\gamma_i),&
D_\delta&=r(1+\delta)/3,&
\{\gamma_1,\gamma_2,\gamma_3\}&=\{0,2\pi/3,-2\pi/3\},\\
S_\delta:=\sum_i d_i^2&=L^2/3+r^2(1+\delta)^2/6,&
c_\delta&=r(1-\delta)/(2\sqrt3),&
M_{ij}M_{ji}&=(d_k-r)^2-c_\delta^2\quad(\{i,j,k\}=\{1,2,3\}).
\end{aligned}
$$

Indeed the symmetric traceless part on the zero-sum plane has radius $r(1+\delta)/2$. The projected coordinate vectors have squared norm $2/3$ and equally spaced angles, giving the diagonal formula. Symmetrized row sums give off-diagonal entry $d_k-r$. The skew part has cyclic entries of magnitude $c_\delta$, with orientation affecting only their signs. All entries remain in $[a/3,b/3]$.

Use the six complete vertex words, each going from vertex 1 to vertex 2 in five edges,

$$
111112,\quad111222,\quad122222,\quad123232,\quad131312,\quad121212.
$$

With $x=d_1$, $y=d_2$, their physical amplitudes, divided by $\sqrt{M_{21}/3}$, are respectively

$$
x^2,\quad xy,\quad y^2,\quad (x-r)^2-c_\delta^2,\quad
(y-r)^2-c_\delta^2,\quad(L-x-y-r)^2-c_\delta^2.
$$

Set $R=L-r$, $k_0=r^2-c_0^2$ and define the exact rational coefficients

$$
\begin{aligned}
\beta&=\frac{L^2-S_0-2Lk_0/r}{R^2-c_0^2-2Rk_0/r}
       =\frac{45736}{67639},&
\alpha&=\frac{L-R\beta}{r}=\frac{1732267}{67639},\\
r\alpha+R\beta&=L,&
2\alpha k_0+\beta(R^2-c_0^2)&=L^2-S_0.
\end{aligned}
$$

Let $\xi$ have coefficients $(2-\alpha-\beta,\,2-2\beta,\,2-\alpha-\beta,\,\alpha,\,\alpha,\,\beta)$ on these words and zero elsewhere, and put $Z=\|\xi\|^2>0$. The two displayed equations make its weighted polynomial at $\delta=0$ equal to $2x^2+2xy+2y^2-2L(x+y)+L^2-S_0$. At general $\delta$ its only further change is $-(2\alpha+\beta)(c_\delta^2-c_0^2)$. On the physical diagonals the polynomial is therefore

$$
\begin{aligned}
Q(\delta)&=S_\delta-S_0+(2\alpha+\beta)(c_0^2-c_\delta^2)\\
&=r^2\delta\left[\frac{2+\delta}{6}
                   +\frac{(2\alpha+\beta)(2-\delta)}{12}\right],&
2\alpha+\beta&=\frac{3510270}{67639}>0.
\end{aligned}
$$

The projection $P_5=|\xi\rangle\langle\xi|/Z$, extended by zero to all other sectors, has overlap $\langle\xi,v_{M,2,1}\rangle=\sqrt{M_{21}/3}\,Q(\delta)$. Its click probability on the actual trace-one stationary block is

$$
\operatorname{Tr}(P_5\rho_M^{(5)})=\frac{M_{21}Q(\delta)^2}{3Z},
\qquad
\operatorname{Tr}(P_5\rho_M^{(5)})\big|_{\delta=h}
\ge\frac{aQ(h)^2}{9Z}>0.
$$

The true sector mass is $(M^5)_{21}/3$; it has not been replaced by one. Conditional on endpoints 1 and 2, the click probability is $M_{21}Q(h)^2/((M^5)_{21}Z)\ge aQ(h)^2/(bZ)$, since stochastic powers inherit the entry band. Since $Q(0)=0$ and $Q(h)>0$ throughout $(0,1]$, these assertions hold for every angle on both orientation circles.

**Lower bound.** Fix one null orientation and one endpoint sector. Paths with the same nine directed edge counts $n=(n_e)$ have equal amplitudes. Their normalized word sums form an orthonormal count basis. Multiplicities contribute positive constant factors. We show that the null sector vectors span this entire count space for $m\le4$.

Write $z=e^{i\phi}$. Each of the nine null entries is a Laurent polynomial $C+D_0\cos(\phi+\gamma_k)$, with $C$ one of $L/3$, $L/3-r+c_0$, $L/3-r-c_0$. For each $k$ these constants are distinct and exceed $D_0>0$. In $w=ze^{i\gamma_k}$ the roots solve $w^2+(2C/D_0)w+1=0$, so they are distinct, negative real and nonzero. Distinct constants cannot share a root, because a nonzero root determines $C/D_0$. Distinct $k$ give disjoint rays. Thus each entry has its own two simple roots, disjoint from those of every other entry.

Decompose $n=s+2j$ with $s\in\{0,1\}^9$. The amplitude is the parity radical $\prod_e M_e^{s_e/2}$ times the Laurent polynomial $\prod_e M_e^{j_e}$. These radicals are independent over $\mathbb C(z)$. A relation on the real circle vanishes as an analytic germ. Continuation around a single simple root of entry $e$, avoiding every other root and the origin, reverses just $\sqrt{M_e}$. Successive half-sums and half-differences under these continuations isolate each parity term. This argument applies to the positive square-root branches in the physical vectors.

It remains to prove independence within each parity and endpoint class. The degree $\sum_e j_e$ is at most two, and there are only the following cases.

- Degree zero has one count vector.
- At degree one, the fixed parity and endpoints fix the divergence of the one doubled edge. A nonzero divergence identifies at most one directed edge. Zero divergence allows loops only, giving a subset of $d_1,d_2,d_3$. Their constant and both first Fourier coefficients are independent by the three equally spaced phases.
- Degree two requires $m=4$ and $s=0$. Even divergence forces the endpoints to coincide, say at $i$. The reduced two-edge balanced graph is two loops or an opposite pair. Connected path support forces both loops to be at $i$, or the pair to contain $i$. The polynomials are consequently a subset of $d_i^2$, $(d_j-r)^2-c_0^2$, $(d_k-r)^2-c_0^2$, where $j,k$ are the other vertices. In a complex linear relation, both second Fourier coefficients force the three coefficients to be equal. For equal coefficient $t$, the first harmonic of their sum is $2tD_0r\cos(\phi+\gamma_i)$, forcing $t=0$.

The null span is thus the full count space in every sector. If $0\le F\le I$ has zero null expectation, then $0=\sum_{u,v}\|F^{1/2}v_{M,v,u}\|^2$ for every null frame. Each term vanishes separately, so $F^{1/2}$ kills each sector's count space. Every alternative sector vector belongs to the same count space. Hence its expectation under $F$ is also zero, even when $F$ has off-diagonal endpoint blocks. Together with $P_5$ this proves both minimum assertions. $\square$

**命题 32.2 (Transfer to seven-edge buffered receiver groups).** The five-edge construction can replace the seven-edge bridge inside the physical weak-filter receiver of §31, reducing its disjoint buffered groups from nine edges to seven.

*Proof.* At $\delta=0$ the squared norm of the projected conditional contrast derivative is at least

$$
\lambda_5=\frac ab\frac{[r^2(2+2\alpha+\beta)/6]^2}{Z}>0.
$$

This follows by differentiating $Q$: derivatives of the sector normalization and of $\sqrt{M_{21}}$ multiply $Q(0)=0$. An angular derivative is annihilated since $P_5$ kills the entire null orbit. Use click effect $P_5/64$ and coordinate readout after $J=(I-P_5/64)^{1/2}$ on the good branch. The five-edge normalized bridge $w$ has positive amplitudes with largest-to-smallest ratio at most $(b/a)^{5/2}$. The projection is supported on six coordinates, so $|(P_5w)_x|/w_x\le\sqrt6(b/a)^{5/2}<8$. Since $J=I-(1-\sqrt{63/64})P_5$, the relative amplitude change is below $1/8$. Every good coordinate probability is at least $49/64$ of its bridge probability. The projected contrast derivative supplies the same positive local receiver term.

On the actual long block put one buffer edge on each side of the five-edge bridge and mark its inner endpoints 1 and 2. For the real edge likelihood tilt $H_{ij}=M_{ij}^{\tau}N_{ij}^{1-\tau}$, $0\le\tau\le1$, Hölder makes $H$ substochastic and its entries lie in $[a/3,b/3]$. Given outer endpoints $u,v$, the marked event has conditional tilted probability

$$
\frac{H_{1u}(H^5)_{21}H_{v2}}{(H^7)_{vu}}
\ge\frac{a^7}{9b}>0.
$$

Indeed $(H^5)_{21}\ge a^5/3$ by summing the $3^4$ inner paths, while substochasticity gives $(H^7)_{vu}\le b/3$. The real tilted path law supplies this bound with its actual endpoint weights. Applying the receiver on disjoint seven-edge groups preserves the supplied preparation. The original tensors, injectivity and parent gap of §31 are preserved. $\square$

Theorem 32.1 concerns a single supplied block. The detector of §10 operates jointly on sixteen conditioned two-edge bridges.

The residual question is the existence and sharp value of the unpinched continuous-frame minimax exponent at fixed contrast, including its comparison with $B_\theta$ for the hybrid supply. The full small-floor rate and the original $E_{\rm pair}(h)+s$ target remain open in their unresolved ranges.

Sections 22 and 31 supply the physical count coordinates, parent gap and receiver transfer. Main at `daf7d48d1b627026afa5c1d9389eb877020dd425` supplies finite endpoint normalizers. Mathlib at `56a005855ea17e0b0958f73ec801ae140b0a1679` supplies general Kummer extension infrastructure. The author proof gives the specific continuation argument. The detector SDP of Eldar–Megretski–Verghese provides the general quantum testing precedent. [Author proof](../mps-minimal-null-dark-bridge-20261203/proof.txt) · [Eldar–Megretski–Verghese, Theorem 1](https://arxiv.org/abs/quant-ph/0205178v1)

Run the portable replay with Python 3.12 to check the rational identities, six physical paths, all shorter parity classes and sampled angular values. [Portable replay](../mps-minimal-null-dark-bridge-20261203/replay.py)

## 33. Coherent reduction to a single orientation

Use the physical experiment of §§1 and 22 at Theory commit `568e10fa63cecc4c0d25561feba6920f7fb94ffa`, with $r=1/75$, $a=24/25$ and $b=79/75$. Each hypothesis uses one unknown frame for all its supplied blocks; the two hypotheses choose their frames independently. The null closure is $\delta=0$ and the alternative closure is $\delta=h$. Let $\mathcal S=(\ell_1,\ldots,\ell_B)$ be any deterministic schedule of independent stationary blocks of positive integer lengths summing to $T$. Write $R(T,h)$ for the full continuous-$O(2)$ minimax error, with the maximum of the two worst classwise conditional errors as in §22, and $R_+(T,h)$ for the same risk when both hypotheses are restricted to the positive skew orientation. The schedule is suppressed in this notation.

**定理 33.1 (Uniform relative risk for the physical two-projector reduction).** For every $0<h\le2/5$, uniformly over all such schedules,

$$
1\le\frac{R(T,h)}{R_+(T,h)}
\le1+4e^{-\Delta T/2}+8e^{-\Delta T},
\qquad
\Delta=r^2\left[\frac{243}{1513}(1-h)^2-\frac3{10}h^2\right]
\ge r^2\frac{1857}{189125}>0.
\tag{33.1}
$$

The reduction first measures the sign of total oriented circulation using two physical projectors and then applies a collective test conditional on that sign. Each branch retains all within-sign coherences and the physical endpoint masses. Along any sequence of schedules with $T\to\infty$ and fixed $h$ in this interval, the full and single-orientation experiments have the same liminf minimax exponent and, separately, the same limsup minimax exponent. In particular this applies to the hybrid supply of §22.

*Proof: exact block laws and physical orientation readout.* In the column convention let $g(i,j)=1$ when $j\to i$ follows $1\to2\to3\to1$, let $g(i,j)=-1$ on the opposite cycle, and let $g(i,i)=0$. On a physical tensor-product edge word let $S$ be the sum of $g$ over every edge of every supplied block. Define $\Pi_+$ to project onto words with $S\ge0$ and $\Pi_-$ onto words with $S<0$. These complementary, rank-unrestricted projectors are defined on the full physical space before any frame is chosen. The instrument $\rho\mapsto\Pi_\sigma\rho\Pi_\sigma$ keeps off-diagonal entries between any two words with the same sign; it does not read individual edges.

Write $\sigma\in\{+1,-1\}$ for the skew orientation and $d_i=M_{ii}$. The matrix chart of §32 gives, for the remaining vertex $k$ when $i\ne j$,

$$
\begin{aligned}
M_{ij}&=d_k-r+\sigma c_\delta g(i,j),&
c_\delta&=\frac{r(1-\delta)}{2\sqrt3},\\
d_i&=\frac{1+2r}{3}+D_\delta\cos(\phi+\gamma_i),&
D_\delta&=\frac{r(1+\delta)}3,\qquad
(\gamma_1,\gamma_2,\gamma_3)=(0,2\pi/3,-2\pi/3).
\end{aligned}
$$

These identities hold in both orientation charts. Under the stationary uniform vertex law the mean of $g$ is $\mu=2\sigma c_\delta$. If $m(j)=\sum_iM_{ij}g(i,j)$, then $|m(j)-\mu|\le2D_\delta\le4r/3$. Squaring the physical tensor amplitudes and summing the endpoint sectors of (22.1) gives exactly a stationary Markov path with initial mass $1/3$ and transition matrix $M$ in each supplied block. Consequently the probabilities of $\Pi_\pm$ are the sign-event probabilities in the product of those stationary path laws, with their actual endpoint weights.

*Proof: stationarity and the Doob bound at every true restart.* For functions on vertices put $Pf(j)=\sum_iM_{ij}f(i)$ and let $U$ send a function to its uniform average. The entry lower bound gives $P=aU+(1-a)P_0$ for a doubly stochastic $P_0$. Thus $P^j$ contracts the sup norm of uniform-mean-zero functions by $(1-a)^j$. For $k\ge0$ define

$$
f_k=\sum_{j=0}^{k-1}P^j(m-\mu),
\qquad
\|f_k\|_\infty\le v:=\frac{4r}{3a}=\frac1{54}.
\tag{33.2}
$$

Each $f_k$ has uniform mean zero. Reveal each block in turn, first its initial vertex and then one vertex per edge, and use the Doob martingale of $S-T\mu$. Revealing the initial vertex of a block of length $\ell$ exposes $f_\ell$, whose conditional range has length at most $2v$. At a transition with $k$ edges still to come after the new vertex, the part depending on that vertex is $g+f_k$; its conditional range has length at most $2+2v$. The other terms of the martingale difference are fixed by the past. There are $B\le T$ initial reveals and $T$ transition reveals. No deterministic boundary error is introduced at a true block start.

For completeness, a mean-zero variable with range length $L$ has conditional moment bound $\mathbb E(e^{tX}\mid\mathcal F)\le e^{t^2L^2/8}$. Indeed the second derivative of its tilted log moment generating function is a variance, bounded by $L^2/4$ under every tilt; integrate twice from zero. Multiplying these bounds along the martingale and optimizing $t$ proves, for either tail at level $Tu$, $u\ge0$,

$$
\Pr\{S-T\mu\ge Tu\},\ \Pr\{S-T\mu\le-Tu\}
\le
\exp\left[-\frac{Tu^2}{2((1+v)^2+v^2)}\right].
\tag{33.3}
$$

For $\delta\in\{0,h\}$, $|\mu|\ge r(1-h)/\sqrt3$. Since $1/[6((1+v)^2+v^2)]=243/1513$, sign classification by $\Pi_\pm$ has worst error at most

$$
\varepsilon_T
=\exp\left[-Tr^2\frac{243}{1513}(1-h)^2\right].
\tag{33.4}
$$

This includes the tie assigned to $+$ and the smaller drift at the alternative closure.

*Proof: conditional collective test and relative error.* Transposing $M$ reverses its skew sign and preserves its closure. The physical unitary implementing this operation reverses the edge order within each supplied block and transposes every edge label. It maps every legal path to its reversed path with exactly the transposed model's amplitude and swaps the actual endpoints. Thus the same-orientation minimax risks for the two signs are equal. Choose null-accepting effects $D_\sigma$ in their respective same-sign experiments with risk at most $e=R_+(T,h)$. An optimum exists by compactness in the finite physical dimension. The full null effect is

$$
D=\Pi_+D_+\Pi_++\Pi_-D_-\Pi_-.
\tag{33.5}
$$

For any state $\rho$, projection $\Pi$ and effect $E$, the Hilbert–Schmidt triangle inequality gives

$$
\operatorname{Tr}(\rho\Pi E\Pi)
\le
\left(\sqrt{\operatorname{Tr}(\rho E)}
      +\sqrt{\operatorname{Tr}(\rho(I-\Pi))}\right)^2.
\tag{33.6}
$$

To see this, apply the triangle inequality to $E^{1/2}\Pi\rho^{1/2}=E^{1/2}\rho^{1/2}-E^{1/2}(I-\Pi)\rho^{1/2}$ and use $E\le I$ on the second term. For a state of orientation $\sigma$, use $\Pi=\Pi_\sigma$ and $E=I-D_\sigma$ under the null, or $E=D_\sigma$ under the alternative. The wrong branch contributes at most its mass $\varepsilon_T$. Uniformly over both classes the conditional errors are therefore at most $e+2\sqrt{e\varepsilon_T}+2\varepsilon_T$. Restricting the testing problem gives the other inequality:

$$
e\le R(T,h)\le e+2\sqrt{e\varepsilon_T}+2\varepsilon_T.
\tag{33.7}
$$

*Proof: a physical fidelity denominator for every schedule.* Fix one common ordered positive frame and take its literal matrices $M,N$ at closures $0,h$. Then $\|M-N\|_F^2=r^2h^2$. For $G_{ij}=\sqrt{M_{ij}N_{ij}}$, the scalar arithmetic–geometric mean identity and $M_{ij},N_{ij}\ge a/3$ give

$$
1-\sum_iG_{ij}
=\frac12\sum_i(\sqrt{M_{ij}}-\sqrt{N_{ij}})^2
\le\frac3{8a}\sum_i(M_{ij}-N_{ij})^2.
\tag{33.8}
$$

Every column sum of $G$ belongs to $[a,1]$. At each edge in a supplied block, the normalized vector $q$ feeding the next $G$ starts uniform or satisfies $q_j\le b/(3a)$: the entries of $G$ are at most $b/3$ and the preceding total mass multiplier is at least $a$. Combining this bound with (33.8), the next multiplier is at least $1-u$, where

$$
u=\frac{br^2h^2}{8a^2}.
$$

This argument starts anew in every actual supplied block. In the distinct endpoint sectors the states are rank one with nonnegative amplitudes. Their root fidelity is consequently the sum of the overlaps of their unnormalized bridge amplitudes:

$$
\mathsf f(\rho_M^{(\ell)},\rho_N^{(\ell)})
=\sum_{i,j}\langle v_{M,i,j},v_{N,i,j}\rangle
=\frac13\mathbf1^{\mathsf T}G^\ell\mathbf1
\ge(1-u)^\ell.
\tag{33.9}
$$

Root fidelity multiplies over independent blocks, giving $\mathsf f(\rho_M^{\mathcal S},\rho_N^{\mathcal S})\ge(1-u)^T$ for every schedule, with all physical endpoint masses retained. The fidelity versus trace distance inequality bounds the equal-prior error of this actual pair below by $(1-u)^{2T}/4$. It also lower-bounds $e$. Using $u\le u_0=br^2/(8a^2)$,

$$
\frac{2u_0}{(1-u_0)r^2}
=\frac{888750}{3110321}<\frac3{10},
\qquad
2[-\log(1-u)]\le\frac{2u}{1-u}\le\frac3{10}r^2h^2.
$$

Hence the schedule-uniform denominator is

$$
e\ge\frac14\exp\left[-T\frac3{10}r^2h^2\right].
\tag{33.10}
$$

Insert (33.4) and (33.10) into (33.7) and divide by $e$. This gives the upper relative-risk bound in (33.1). The gap coefficient is decreasing in $h$ on $[0,2/5]$ and equals $1857/189125$ at $h=2/5$. The relative-risk factor tends to one, so its logarithm divided by $T$ tends to zero; the liminf and limsup exponent assertions follow separately. $\square$

**推论 33.2 (Matching orientations in the hybrid benchmark).** For every $0<h\le2/5$ and $0<\theta<1$, a pair minimizing the exact physical hybrid benchmark $B_\theta=\min_{M\in\mathcal M_0,N\in\mathcal M_h}F_\theta(M,N)$ of Proposition 22.1 has matching skew signs. By the physical transposition unitary, a minimizing pair can be taken in the positive orientation.

*Proof.* A fixed pair with opposite signs is distinguished by the sign projection with each conditional error at most $\varepsilon_T$. Its exact simple-pair exponent in Proposition 22.1 is therefore at least $r^2(243/1513)(1-h)^2$. The common-frame pair in the proof of Theorem 33.1 has exact exponent at most $(3/10)r^2h^2$ by (33.10). The strictly positive gap in (33.1) excludes every opposite-sign pair from minimizing $B_\theta$. Compactness gives a minimizing pair, and transposition carries a negative same-sign pair to a positive one without changing its risk. This comparison uses the fixed actual priors of the pair and retains all singleton probabilities and endpoint masses. $\square$

The result transfers the continuum minimax question to a single full orientation circle on the stated contrast interval. The existence and sharp value of the unpinched exponent within that circle, and its equality or strict comparison with $B_\theta$, remain outstanding in the scopes recorded in §§24, 31 and 32.

The mathematical source is the research proof *Coherent reduction to a single orientation for the stationary edge MPS*, from `next-mps-coherent-orientation-routing-20261203`, preserved verbatim with SHA-256 `14cbd02c86f61b483bb842a0e7087655835985adcbb7e02d7ba1fa10b3d09a67`. This section renders that supplied proof and retains its provenance. Sections 1, 22, 24 and 32 supply the physical preparation, exact simple-pair exponent and matrix chart. Main at `c58576fe7c69fec6b774c41c38946737cdd8f553` supplies Boolean endpoint normalizers in `D5/S3/Combinatorics/Graph/LegalWords/ConditionalBornFisher.lean` and stochastic Perron transforms in `D5/S3/Combinatorics/Graph/Pressure/MarkovAdditiveGlobal.lean`. Mathlib at `56a005855ea17e0b0958f73ec801ae140b0a1679` supplies the underlying finite-matrix infrastructure. The explicit restart bound uses the conditional moment argument displayed here. These references record source reuse, not a Lean verification of this section. [Verbatim author proof](../mps-coherent-orientation-routing-20261203/proof.txt)

For the surrounding binary composite discrimination question, the author proof cites Mosonyi–Szilágyi–Weiner, arXiv:2011.04645v2, rechecked there on 3 December 2026. The fidelity comparison is due to Fuchs–van de Graaf, arXiv:quant-ph/9712042. The reduction uses the particular physical winding readout of this project model. [Mosonyi–Szilágyi–Weiner](https://arxiv.org/abs/2011.04645v2) · [Fuchs–van de Graaf](https://arxiv.org/abs/quant-ph/9712042)

## 追加锚（本行以下为增补区）

## 34. Known-null row-sum majorants and physical spectral-band rates

This section uses the original preparation of §§22–24 at Theory revision `fbe8e3180398abad66dc8991b2a445a6445327d5`. Fix a known null $M\in\mathcal M_0$, $0<\theta<1$, $n=\lfloor\theta T\rfloor$ and $\ell=T-n$. Let $\mathcal A_h$ be the full alternative class $\mathcal M_h$, or either complete orientation circle in that class. The alternative prior $\pi=\pi_T$ is any probability measure on $\mathcal A_h$: atomic, continuous, mixed and $T$-dependent priors are all allowed. All constants below are independent of the prior and $T$. The results bound the original coherent experiment, without a path measurement, count pinching, or preliminary spectral measurement.

Use the exact singleton types and legal long paths of (22.1)–(22.5). For $z=(i,j)$,

$$
\begin{aligned}
q_k(N)&=\frac{n!}{\prod_e k_e!}\prod_e(N_e/3)^{k_e},\qquad \sum_e k_e=n,\\
v_{N,z}(x)&=3^{-1/2}\prod_{s=1}^{\ell}\sqrt{N_{x_sx_{s-1}}},\qquad
w_{N,z}=\frac{(N^\ell)_{ij}}3,\\
A_{kz}&=\alpha_{kz}|u_{M,z}\rangle\langle u_{M,z}|,\qquad
\alpha_{kz}=q_k(M)w_{M,z},\qquad u_{M,z}=v_{M,z}/\sqrt{w_{M,z}},\\
B_{kz}&=\int_{\mathcal A_h}q_k(N)|v_{N,z}\rangle\langle v_{N,z}|\,d\pi(N).
\end{aligned}
\tag{34.1}
$$

In particular $w_{N,z}\in[a/9,b/9]$, where $a=24/25$, $b=79/75$, and $\sum_{k,z}\alpha_{kz}=1$. Endpoint masses have not been replaced by one. Write $G(M,N)_{ij}=\sqrt{M_{ij}N_{ij}}$, $E(M,N)=-2\log\rho(G(M,N))$, $H_c(M,N)_{ij}=M_{ij}^cN_{ij}^{1-c}$ and $p_N(e)=N_e/3$, with $Z_c$ as in §22. Define the explicit intermediate exponent

$$
\begin{aligned}
\Psi_{\theta,t}(M,N)
&=-\theta\log Z_{1-t}(p_M,p_N)
 +(1-\theta)\left[\frac t2 E(M,N)-\log\rho(H_{1-t/2}(M,N))\right],\\
\mathcal J_\theta^M(s)
&=\min_{N\in\mathcal A_h}\max_{0\le t\le1}
 \{\Psi_{\theta,t}(M,N)-st\}.
\end{aligned}
\tag{34.2}
$$

The minimum and maximum exist by compactness. The order of these optimizations is part of the definition.

**Theorem 34.1 (Known-null operator majorant, all-prior physical bands, and coherent minimax achievability).** In a sector suppress $k,z$ and put $\alpha=\alpha_{kz}$, $u=u_{M,z}$, $B=B_{kz}$. In the original legal-path coordinates every $u_x>0$. Set

$$
d_x=\frac{(Bu)_x}{u_x},\qquad D=\operatorname{diag}(d_x).
$$

Then $B\le D$, and for all $\lambda,\eta>0$,

$$
\begin{aligned}
\alpha\|\mathbf1_{[\lambda,\infty)}(B/\alpha)u\|^2
&\le\left(1+\frac\eta\lambda\right)
 \sum_x\alpha u_x^2\frac{d_x}{\eta\alpha+d_x},\\
K_{kz}:=\alpha\langle u,B(\alpha I+B)^{-1}u\rangle
&\le\sum_x\alpha u_x^2\frac{d_x}{\alpha+d_x}.
\end{aligned}
\tag{34.3}
$$

For every $s\ge0$, uniformly over all the priors above,

$$
\begin{aligned}
\sum_{k,z}\alpha_{kz}
 \|\mathbf1_{[e^{-sT},\infty)}(B_{kz}/\alpha_{kz})u_{M,z}\|^2
&\le C(T+1)^2e^{-T\mathcal J_\theta^M(s)},\\
K_T^M:=\sum_{k,z}K_{kz}
&\le C(T+1)^2e^{-T\mathcal J_\theta^M(0)}.
\end{aligned}
\tag{34.4}
$$

In particular, for $\varepsilon>0$, let the actual sector band be

$$
P_{kz,s}=\mathbf1_{[e^{-(s+\varepsilon)T},\,e^{-sT})}
 (B_{kz}/\alpha_{kz}).
$$

Its null-weighted capped contribution satisfies

$$
e^{-sT}\sum_{k,z}\alpha_{kz}\|P_{kz,s}u_{M,z}\|^2
\le C(T+1)^2
 e^{-T[s+\mathcal J_\theta^M(s+\varepsilon)]}.
\tag{34.5}
$$

Let $R_{T,*}^M$ be the minimax maximum conditional error for the singleton null $M$ against $\mathcal A_h$. For the maximal-simplex alternative mixture of §23, set $A=\bigoplus_{k,z}A_{kz}$, $B=\bigoplus_{k,z}B_{kz}$ and use the physical effect

$$
F_T=(A+B)^{-1/2}A(A+B)^{-1/2}
\tag{34.6}
$$

on its support, completed on the orthogonal complement and lifted through the lossless compression. With $Q_T$ from Theorem 22.2,

$$
\frac12K_T^M\le R_{T,*}^M\le R_T^M(F_T)\le4Q_TK_T^M,
\qquad
\liminf_{T\to\infty}-\frac1T\log R_{T,*}^M
\ge\mathcal J_\theta^M(0).
\tag{34.7}
$$

*Proof.* The actual $B$ is a real symmetric matrix with nonnegative entries. For any complex vector $f$,

$$
\langle f,(D-B)f\rangle
=\frac12\sum_{x,y}B_{xy}u_xu_y
 \left|\frac{f_x}{u_x}-\frac{f_y}{u_y}\right|^2\ge0.
$$

Thus $B\le D$. The operator monotonicity of $X\mapsto X(cI+X)^{-1}$, for $c>0$, and the scalar inequality

$$
\mathbf1_{[\lambda,\infty)}(x)
\le(1+\eta/\lambda)\frac{x}{\eta+x},\qquad x\ge0,
$$

prove (34.3), including singular $B$. This is an operator comparison for the original Gram quantity; $D$ is not a measured state.

For a single genuine alternative $N$, denote its row sum by $d_{N,x}$. The exact physical overlaps and masses give

$$
\frac{d_{N,x}}\alpha
=\frac{q_k(N)}{q_k(M)}
 \frac{(G(M,N)^\ell)_{ij}}{(M^\ell)_{ij}}
 \frac{v_{N,z}(x)}{v_{M,z}(x)}.
\tag{34.8}
$$

Consequently, for $0\le t\le1$,

$$
\sum_x\alpha u_x^2\left(\frac{d_{N,x}}\alpha\right)^t
=q_k(M)^{1-t}q_k(N)^t
 \left[\frac{(G^\ell)_{ij}}{(M^\ell)_{ij}}\right]^t
 \frac{(H_{1-t/2}^{\,\ell})_{ij}}3.
\tag{34.9}
$$

This is an exact identity in the supplied experiment, retaining singleton multiplicities and endpoint weights. Summing over $k$ gives $Z_{1-t}^n$. The uniform Perron bounds (22.2) and $(M^\ell)_{ij}\ge a/3$ therefore imply

$$
\sum_{k,z,x}\alpha_{kz}u_{M,z}(x)^2
 \left(\frac{d_{N,x}}{\alpha_{kz}}\right)^t
\le C_0e^{-T\Psi_{n/T,t}(M,N)},
\tag{34.10}
$$

uniformly in $N,t,T$. In particular the amplitude overlap contributes $tE/2$ to (34.2).

The continuum step bounds positive scalar row sums, rather than approximating coherent density matrices. In the physical frame angle $\varphi$, $|\partial_\varphi\log N_e|\le1/18$. Differentiating (34.8) bounds the three variable contributions by $n/18$, $\ell/36$ and $\ell/36$, respectively. Hence $|\partial_\varphi\log d_{N,x}|\le T/18$. An angular net of mesh $O(T^{-2})$ on the allowed circle or circles has $O(T^2)$ nodes $N_j$, and for every probability prior,

$$
d_x=\int d_{N,x}\,d\pi(N)
\le e^{O(1/T)}\max_j d_{N_j,x}.
$$

For $f_\lambda(y)=y/(\lambda+y)$, monotonicity and $f_\lambda(cy)\le cf_\lambda(y)$ for $c\ge1$ give

$$
f_\lambda(d_x/\alpha)
\le e^{O(1/T)}\sum_j f_\lambda(d_{N_j,x}/\alpha),
\qquad f_\lambda(y)\le(y/\lambda)^t\quad(0\le t\le1).
$$

Apply (34.10), optimizing $t$ separately for each node. For $\lambda=e^{-sT}$, the first inequality of (34.3) with $\eta=\lambda$ proves the first bound of (34.4). The second inequality with $\lambda=1$ proves the second bound. Replacing $n/T$ by $\theta$ changes only a uniform constant. Band inclusion in the spectral tail at $e^{-(s+\varepsilon)T}$ proves (34.5). No regularity, fixed support or $T$-independence of $\pi$ was used.

Finally the proof of Theorem 23.1 applies with one null state: simplex domination is needed only on the alternative side and gives (34.7). The detector (34.6) is the actual collective square-root POVM. All spectral projectors above are used only in inequalities. No path or spectral projection is performed on the preparation. $\square$

**Theorem 34.2 (Exact small-contrast coefficient of the derived rate).** Suppose $\mathcal A_h$ is the full alternative class or the complete circle with the same orientation as the fixed null $M=M(W,0)$. Write $W=(u,v)$ for its orthonormal frame on the zero-sum plane, $r=1/75$, and define

$$
E_W=vu^{\mathsf T},\qquad T_W=vv^{\mathsf T}-uu^{\mathsf T},\qquad
I_M(V)=\frac13\sum_{i,j}\frac{V_{ij}^2}{M_{ij}},\qquad
b_M=\frac18\min_{\kappa\in\mathbb R}I_M\bigl(r(E_W+\kappa T_W)\bigr).
$$

Then, as $h\downarrow0$ at fixed $\theta$ and $M$,

$$
\mathcal J_\theta^M(0)=\gamma_\theta b_Mh^2+O(h^3),\qquad
\gamma_\theta=
\begin{cases}
2(1-\theta),&0<\theta\le1/5,\\[1mm]
\dfrac{(3+\theta)^2}{4(1+3\theta)},&1/5\le\theta<1.
\end{cases}
\tag{34.11}
$$

This is the exact leading coefficient of the explicit lower bound on the minimax exponent, not a sharpness assertion for that exponent.

*Proof.* Put $N=M+\Delta$. Uniformly for $t\in[0,1]$, expansion at the positive doubly stochastic $M$ gives

$$
\begin{aligned}
E(M,N)&=\tfrac14I_M(\Delta)+O(\|\Delta\|^3),\\
-\log\rho(H_{1-t/2})
&=\tfrac12\tfrac t2(1-\tfrac t2)I_M(\Delta)+O(\|\Delta\|^3),\\
-\log Z_{1-t}&=\tfrac12t(1-t)I_M(\Delta)+O(\|\Delta\|^3).
\end{aligned}
$$

Thus

$$
\Psi_{\theta,t}(M,N)
=\frac{I_M(\Delta)}8
 \bigl[(3+\theta)t-(1+3\theta)t^2\bigr]+O(\|\Delta\|^3).
\tag{34.12}
$$

A same-frame trial has cost $O(h^2)$, while $t=1$ gives $\Psi_{\theta,1}=(1-\theta)E(M,N)$ and the uniform quadratic separation bound of §24. Hence any minimizing alternative is $O(h)$ from $M$. The local physical orbit has contrast direction $rE_W$ and angular tangent proportional to $rT_W$; minimizing its quadratic Fisher cost gives $8b_Mh^2+O(h^3)$. The maximizing tilt of the quadratic in (34.12) is $t=1$ for $\theta\le1/5$ and $t=(3+\theta)/(2(1+3\theta))$ otherwise. Its maximum proves (34.11). $\square$

**Scope correction and sharp benchmark.** Theorem 34.1 remains valid on the opposite orientation circle. Theorem 34.2 does not: there is no same-frame $O(h^2)$ trial there. The skew-part separation and the Perron deficit bound give

$$
\mathcal J_\theta^M(0)
\ge(1-\theta)\frac{ar^2(2-h)^2}{8b},
\tag{34.13}
$$

which stays bounded away from zero as $h\downarrow0$.

For the full or same-orientation alternative class, the known-null complete-edge coefficient is $b_M$, whereas the fixed-pair benchmark

$$
B_\theta^M=\min_{N\in\mathcal A_h}
 \{(1-\theta)E(M,N)+\theta C(p_M,p_N)\}
=(2-\theta)b_Mh^2+O(h^3)
$$

is a converse bound on the known-null minimax exponent. At $\theta=1/2$, the derived coherent coefficient is $49b_M/40$, between the complete-edge coefficient $b_M$ and benchmark $3b_M/2$. Theorem 34.1 supplies an explicit intermediate spectral-band rate for every prior; it does not establish the sharp $B_\theta^M$-level band bound, the existence or sharp value of the known-null limiting exponent, or the unknown-null two-composite-class formula. It complements, rather than supersedes, §31's coherent gain for two composite classes.

The mathematical source is the supplied row-sum proof, independently checked in `audit.txt`; its opposite-orientation scope correction is incorporated above. [Author proof](../mps-null-weighted-spectral-bands-20261204/proof.txt). The reported in-memory numerical checks covered all $405$ singleton-type/endpoint sectors at $n=2$, $\ell=3$ with five alternative atoms across both orientations, checking the moment identity, majorant, resolvent and three spectral thresholds. These finite floating-point checks corroborate the identities; the quantified assertions follow from the proofs above. This section makes no Lean or kernel-verification claim.

## 追加锚（本行以下为增补区）

## 35. A two-sided tail product for the actual continuous Gram floor

This section extends §§15 and 19–20 of the theory at commit `1139f7cf89`. Bounding both actual low-projection traces extends the proved interval for the original continuous Gram floor.

**Physical hypotheses and normalization.** Use column transitions and the tensors $\sqrt{M_{ij}}\,|i\rangle\langle j|$ of §1. Put

$$
P=\mathbf1\mathbf1^{\mathsf T}/3,\qquad Q=I-P,\qquad r=1/75,
\qquad M(W,\delta)=P+rQ+r(uv^{\mathsf T}+\delta vu^{\mathsf T}),
$$

where $W=(u,v)$ runs over all ordered real orthonormal frames of $\mathbf1^\perp$, including both complete $O(2)$ orientation circles. Fix $0<h\le1$, independent of $T$, and take the null class $\mathcal M_0$ and alternative class $\mathcal M_h$. Their frames are independently unknown; within each hypothesis a single frame is shared across every supplied block. The matrices are positive doubly stochastic, with entries in $[a/3,b/3]$, $a=24/25$, $b=79/75$. The length-one injectivity and the uniform parent-gap lower bound $41/81$ of §1 are unchanged.

Let $\mathcal S=(\ell_1,\ldots,\ell_B)$ be any deterministic supply of positive integer lengths, $T=\sum_b\ell_b$. Its blocks are genuinely independently stationary preparations. The main experiment is one contiguous block, $B=1$; the asymptotic extension below is $B=o(T)$. Internal seven-edge cuts will only define orthogonal coordinates, not additional stationary preparations. Take any two independent Borel probability priors $\pi_0,\pi_1$, including atomic, singular and $T$-dependent priors, on the respective classes. The physical Haar priors are included, with their pushforward to the single physical alternative circle at $h=1$.

For a true endpoint tuple $z=((i_b,j_b))_{b=1}^B$, the unnormalized vector is $v_{M,z}=\bigotimes_bv_{M,i_b,j_b}^{(\ell_b)}$, where on a legal path

$$
v_{M,i,j}^{(\ell)}(x_0=j,\ldots,x_\ell=i)
=3^{-1/2}\prod_{k=1}^{\ell}\sqrt{M_{x_kx_{k-1}}}.
$$

All illegal-word coordinates vanish. In particular,

$$
\|v_{M,i,j}^{(\ell)}\|^2=\frac{(M^\ell)_{ij}}3,
\qquad
\langle v_{M,i,j}^{(\ell)},v_{N,i,j}^{(\ell)}\rangle
=\frac{(G(M,N)^\ell)_{ij}}3,
\qquad G(M,N)_{ij}=\sqrt{M_{ij}N_{ij}}.
$$

Write $A=\bigoplus_z\int|v_{M,z}\rangle\langle v_{M,z}|\,d\pi_0(M)$ and $B_{\rm mix}=\bigoplus_z\int|v_{N,z}\rangle\langle v_{N,z}|\,d\pi_1(N)$. To simplify operator formulas below denote $B_{\rm mix}$ by $\mathsf B$, reserving $B$ for the number of blocks. Both operators have trace one, with all true endpoint masses retained. In sector $z$ use their positive spectral eigenpairs $(\lambda_i,a_i)$ and $(\mu_j,b_j)$ and set

$$
\begin{aligned}
E&=E_{\rm pair}(h)=-2\log\max_{M\in\mathcal M_0,N\in\mathcal M_h}\rho(G(M,N))>0,\\
F_{\mathcal S}(q)&=\sum_{z,i,j}\lambda_i\mu_j|\langle a_i,b_j\rangle|^2
                  \frac{q^2}{(\lambda_i+\mu_j+q)^2},\\
K_{\mathcal S}&=\sum_{z,i,j}\frac{\lambda_i\mu_j|\langle a_i,b_j\rangle|^2}{\lambda_i+\mu_j}.
\end{aligned}
\tag{35.1}
$$

These are the actual continuous Gram/Sylvester quantities: in singular bases of the actual synthesis maps the cross entries are $\sqrt{\lambda_i\mu_j}\langle a_i,b_j\rangle$. No sector is normalized separately and the scalar $q$ is common to the whole experiment. All logarithms are natural.

Use either local projection scheme of §19: the complements of the intersection of the two seven-edge class spans, with overlap constant $k(h)\in[1/2,1)$ from §17; or the separate orthogonal witness planes, with overlap constant $k_{\rm plane}(h)\in(0,1)$. Choose the better scheme, so $\kappa=\min\{k,k_{\rm plane}\}$; all statements also hold with $\kappa=k$. Define

$$
\begin{aligned}
p&=\frac{224336663936}{5635986328125},&
N&=\sum_b\lfloor\ell_b/7\rfloor,&D_T&=9^B\binom{T+8}{8},\\
D_{\rm Ber}(t\|p)&=t\log(t/p)+(1-t)\log((1-t)/(1-p)),&&&\\
d_t&=D_{\rm Ber}(t\|p)/7,&g_t&=-2t\log\kappa/7,&p_T(t)&=e^{-ND_{\rm Ber}(t\|p)},\quad 0<t<p.
\end{aligned}
\tag{35.2}
$$

**Theorem 35.1 (Finite-supply two-sided arbitrary-prior bound).** Under all the physical hypotheses above, for every finite supply, $0<t<p$ and $q>0$,

$$
\begin{aligned}
\sqrt{F_{\mathcal S}(q)}
&\le\frac q2\sqrt{D_T}\,\kappa^{tN}
       +\min\left\{\frac12\sqrt{q p_T(t)},p_T(t)\right\},\\
F_{\mathcal S}(q)
&\le\frac{D_T}{2}q^2\kappa^{2tN}
       +\min\left\{\frac q2p_T(t),2p_T(t)^2\right\}.
\end{aligned}
\tag{35.3}
$$

In particular, at the literal floor $q=e^{-sT}$, $s\ge0$,

$$
F_{\mathcal S}(e^{-sT})
\le e^{O_{h,t}(B+\log(T+1))}
\left(e^{-(2s+g_t)T}
       +\min\{e^{-(s+d_t)T},e^{-2d_tT}\}\right).
\tag{35.4}
$$

Thus the guaranteed rate is $\min\{2s+g_t,\max(s+d_t,2d_t)\}$, uniformly over both priors. This is a lower bound on the decay rate, not its exact value.

*Proof: the physical seven-edge constants and Chernoff bound.* We reproduce the input of §19 to fix the constants and the preparation. Put $L=1+2r$, $m=8/25$ and

$$
C_\delta=\frac13+\frac{r^2(1+\delta)^2}{6L^2}.
$$

The diagonal entries of $M(W,\delta)$ sum to $L$, have squared sum $L^2C_\delta$ and are individually at least $1/3$. Every transition entry is at least $m$. In each endpoint sector there are two loopless three-edge backbones visiting all three vertices: the two three-cycles for equal endpoints; for $i\ne j$ and remaining vertex $k$, the paths $(j,k,j,i)$ and $(j,i,k,i)$. Adding four loops at one vertex gives three profiles of multiplicities $(5,1,1)$; adding two loops at each of two vertices gives multiplicities $(3,3,1)$. Let $u_*$ be the sum of the first three basis-word averages and $v_*$ twice the sum of the second three. Their disjoint supports give squared norms $(S,V)=(11/5,20/3)$. For $i\ne j$, also take the two-edge backbone $(j,k,i)$ with a padding loop at one of its three vertices and then the additional four-loop profiles; the norm pair is $(3,12)$. The odd loop count identifies the padding vertex, and deleting loops identifies the backbone, so these witness supports are mutually disjoint.

For a normalized seven-edge bridge $\psi$ at closure $\delta$,

$$
\langle u_*,\psi\rangle=C_\delta L^2f,
\qquad \langle u_*+v_*,\psi\rangle=L^2f,
$$

where $f^2$ is the backbone transition product, including its padding loop if any, divided by $(M^7)_{ij}$. The normal $(1-C_\delta)u_*-C_\delta v_*$ annihilates the closure-$\delta$ class span. Since $C_h\ne C_0$, their common intersection is orthogonal to the witness plane. Thus each normalized $u_*+v_*$ supplies a lower bound on informative probability in either scheme. Multiplying by the true bridge mass and summing gives

$$
\begin{aligned}
(M^7)_{ij}p_{ij}(M)
&\ge L^4\left(\frac{30}{133}m^3+\mathbf1_{i\ne j}\frac{m^2}{15}\right),\\
\sum_i(M^7)_{ij}p_{ij}(M)
&\ge L^4\left(\frac{90}{133}m^3+\frac{2}{15}m^2\right)
=\frac{224336663936}{5635986328125}=p.
\end{aligned}
\tag{35.5}
$$

In a witness plane the projected class lies on the line orthogonal to its class normal. For either norm pair the squared cosine of the angle between the normals, equivalently between these lines, is

$$
1-\frac{SV(C_h-C_0)^2}
 {((1-C_0)^2S+C_0^2V)((1-C_h)^2S+C_h^2V)}.
\tag{35.6}
$$

Their inner product is positive and their determinant is nonzero. Taking the maximum of the two positive cosines defines $0<k_{\rm plane}<1$. In this scheme keep the orthogonal planes as separate outcomes.

Internally cut each true block into seven-edge windows and a possible remainder. Conditional on all cut vertices, the fixed-frame vector is a tensor product of normalized bridges. Its cut-vertex weights are those of the original Markov law, with one stationary initial factor per true block. If $X$ is the number of informative window outcomes, its moment for $0<\xi<1$ is the contraction of the nonnegative transfers

$$
H_\xi(M)_{ij}=(M^7)_{ij}[1-(1-\xi)p_{ij}(M)].
$$

Every column sums to at most $1-p+p\xi$ by (35.5). Each remainder is stochastic, and each true initial distribution has total mass one. Products within blocks, followed by products over the genuinely independent blocks, therefore give

$$
\mathbb E_M\xi^X\le(1-p+p\xi)^N.
$$

No independence of windows after averaging a shared frame is assumed. Markov's inequality on $X<tN$ yields

$$
\Pr_M\{X<tN\}\le\xi^{-tN}(1-p+p\xi)^N.
$$

Choose $\xi=t(1-p)/(p(1-t))\in(0,1)$. Then $1-p+p\xi=(1-p)/(1-t)$ and

$$
-t\log\xi+\log(1-p+p\xi)=-D_{\rm Ber}(t\|p).
$$

This proves the tail before either prior average. Let $Q_-$ project onto the patterns $X<tN$ in the orthogonal sum over legal cut tuples and $Q_+=I-Q_-$ on the legal space. They preserve the original true endpoint sectors. Consequently

$$
\operatorname{Tr}(AQ_-),\ \operatorname{Tr}(\mathsf BQ_-)\le p_T(t).
\tag{35.7}
$$

At every informative position the two local class images have overlap norm at most $\kappa$. Tensor products, then orthogonal sums over outcomes and cuts, imply an overlap norm at most $\kappa^{tN}$ through $Q_+$ between the original mixture ranges in each true sector. A coherent path coordinate depends on its frame through the nine total directed-edge counts. Thus each sector mixture has rank at most $\binom{T+8}{8}$; this is a rank argument, not a count measurement. Summing the squared Hilbert–Schmidt bounds over the $9^B$ true tuples gives

$$
\sum_{z,i,j}|\langle a_i,Q_+b_j\rangle|^2\le D_T\kappa^{2tN}.
\tag{35.8}
$$

When $N=0$, the low-pattern projection is zero and these inequalities remain valid.

*Proof: the two-trace operator estimate.* For any positive operators $A,\mathsf B$ in these finite-dimensional blocks and an orthogonal projection $R$ preserving the blocks, set

$$
F_R(q)=\sum_{z,i,j}\lambda_i\mu_j\frac{q^2}{(\lambda_i+\mu_j+q)^2}
             |\langle a_i,Rb_j\rangle|^2,
\quad a_R=\operatorname{Tr}(AR),\quad b_R=\operatorname{Tr}(\mathsf BR).
$$

For $\lambda,\mu\ge0$, $q>0$,

$$
\frac{q\mu}{(\lambda+\mu+q)^2}\le\frac14,
\qquad
\frac{\lambda\mu}{(\lambda+\mu+q)^2}\le\frac14.
$$

The first inequality and Bessel's inequality show

$$
F_R(q)\le\frac q4\sum_{z,i}\lambda_i\|Ra_i\|^2
=\frac q4a_R.
$$

Interchanging the operators gives $F_R(q)\le qb_R/4$. Dropping the floor multiplier instead gives the additional estimate

$$
\begin{aligned}
F_R(q)&\le\sum_{z,i,j}\lambda_i\mu_j|\langle a_i,Rb_j\rangle|^2
=\operatorname{Tr}(AR\mathsf BR)\\
&=\operatorname{Tr}[(RAR)(R\mathsf BR)]
\le\operatorname{Tr}(RAR)\operatorname{Tr}(R\mathsf BR)=a_Rb_R.
\end{aligned}
$$

The trace identity follows from the spectral expansions and $R^2=R$, regardless of noncommutativity, kernels or repeated eigenvalues. For positive $U,V$, $V\le\operatorname{Tr}(V)I$ proves $\operatorname{Tr}(UV)\le\operatorname{Tr}(U)\operatorname{Tr}(V)$. Equivalently one can apply this in each block and bound the sum of trace products by the product of global traces. We have proved the exact lemma

$$
F_R(q)\le\min\left\{\frac q4\min(a_R,b_R),a_Rb_R\right\}.
\tag{35.9}
$$

If both traces are positive, equality in the final trace-product inequality requires the two normalized compressed operators to be the same rank-one projection. Failure of this equality at finite $T$ alone supplies no exponential gain. The quantitative gain here comes from the two exponential tails in (35.7).

Finally split the original overlap through $Q_++Q_-$. Apply the triangle inequality to the arrays weighted by $\sqrt{\lambda_i\mu_j}q/(\lambda_i+\mu_j+q)$. Equation (35.8) and the second scalar inequality give

$$
\sqrt{F_{Q_+}(q)}\le\frac q2\sqrt{D_T}\kappa^{tN}.
$$

Equations (35.7) and (35.9) give $\sqrt{F_{Q_-}(q)}\le\min\{\sqrt{qp_T(t)}/2,p_T(t)\}$. Their sum proves the first line of (35.3); $(x+y)^2\le2x^2+2y^2$ proves the second, with exactly the displayed constants. No channel $A\mapsto Q_+AQ_++Q_-AQ_-$ is applied and no exponent-preservation claim for pinching is used. Since $7N\ge T-6B$,

$$
\frac{D_T}{2}q^2\kappa^{2tN}
\le\frac12\binom{T+8}{8}e^{(\log9+6g_t)B}q^2e^{-g_tT},
\quad p_T(t)\le e^{6d_tB}e^{-d_tT}.
$$

These explicit finite-supply estimates prove (35.4). $\square$

**Theorem 35.2 (Strict enlargement of the published upper-end interval).** Let $t_0$ be the unique solution of $d_{t_0}=E$ on $(1/29,p)$, and write $g_0=g_{t_0}$, so $g_0$ is exactly the gain $g_{\rm new}(h)$ of §19 for the chosen scheme. If $g_0\ge E$, §19 already covers every $s>0$. Otherwise put

$$
0<g_0<E,\qquad s_0=E-g_0>0,
\qquad d_{t_1}=E-g_0/2,\quad t_0<t_1<p,
\qquad g_1=g_{t_1}>g_0,\quad s_1=E-g_1<s_0.
\tag{35.10}
$$

For every deterministic sequence with $B=o(T)$, uniformly over both arbitrary priors,

$$
F_{\mathcal S}(e^{-sT})
\le\exp[-(E+s)T+O_h(B+\log(T+1))],
\qquad s\ge\max\{0,s_1\}.
\tag{35.11}
$$

On the nonempty newly covered open interval $\max\{0,s_1\}<s<s_0$, the stronger bound is

$$
F_{\mathcal S}(e^{-sT})
\le\exp[-(E+s+\eta(s))T+O_h(B+\log(T+1))],
\qquad
\eta(s)=\min\{s+g_1-E,s_0-s\}>0.
\tag{35.12}
$$

Here $s_0$ denotes the upper-end threshold of this section, not the small-$s$ parameter named $s_0(h)$ in (15.2).

*Proof and exact comparison.* The common-frame deficit estimate in §19 gives $0<E\le158/3110321$. The exact rational checks underlying its root construction are

$$
\begin{aligned}
D_{\rm Ber}(1/29\|p)
&\ge\frac p8-\frac{275}{2058\cdot29}
=\frac{41237118964723}{112122312011718750}\\
&>\frac{73}{200000}>7\frac{158}{3110321}\ge7E.
\end{aligned}
\tag{35.13}
$$

Indeed the Bernoulli variational bound at $\xi=7/8$ gives $D_{\rm Ber}(t\|p)\ge-t\log(8/7)-\log(1-p/8)$, while $-\log(1-p/8)\ge p/8$ and $\log(8/7)\le275/2058$. The derivative $\partial_tD_{\rm Ber}(t\|p)=\log[t(1-p)/(p(1-t))]$ is negative on $(0,p)$. Therefore $t_0$ exists uniquely. As in §19, $g_0>(2000/29)g(h)$, where $g(h)=-2\log k(h)/(7\cdot2000)$; this matches the earlier constants, rather than introducing a new local angle estimate.

The function $d_t$ decreases strictly from $E$ to zero on $[t_0,p]$. Since $E-g_0/2\in(0,E)$, $t_1$ exists uniquely, and $g_t$ is strictly increasing because $0<\kappa<1$. Hence $s_1<s_0$. For $\max\{0,s_1\}\le s\le s_0$, take $t=t_1$ in (35.4). The high term has rate $2s+g_1\ge E+s$. The squared tail has rate

$$
2d_{t_1}=2E-g_0=E+s_0\ge E+s.
$$

In fact $d_{t_1}=E-g_0/2>s_0$, so the squared tail is the useful low term throughout this interval. The two excess rates over $E+s$ are $s+g_1-E$ and $s_0-s$, proving (35.12). For $s\ge s_0$, retain (19.1) at $t_0$, whose two rates are $2s+g_0$ and $s+E$. This proves (35.11), including its lower endpoint whenever nonnegative.

The displayed old estimate at $t_0$ has high-term rate $2s+g_0<E+s$ for every $s<s_0$. Thus (35.12) strictly enlarges that published upper-end interval. If $c_h<s_0$, its intersection with the previous unresolved band is $\max\{c_h,0,s_1\}<s<s_0$, which has positive width; if $c_h\ge s_0$, that previous band was empty. This comparison makes no optimality claim about the previous method. For completeness, at $s_0<s<E$ the new squared-tail estimate already at $t_0$ has margin $\min\{s-s_0,E-s\}>0$. At $s=s_0$, choosing any $t\in(t_0,t_1)$ gives $g_t>g_0$ and $2d_t>2d_{t_1}=E+s_0$, so both terms have strict rate margin there as well. $\square$

**Corollary 35.3 (Full energy and the original collective POVM).** In the case $0<g_0<E$ above, let $c=c_h>0$ be the remainder constant of (15.1). For $B=o(T)$ and arbitrary independent priors,

$$
K_{\mathcal S}\le
\exp\left[-T\min\left\{E,\frac{E+c+g_1}{2}\right\}
                 +O_h(B+\log(T+1))\right].
\tag{35.14}
$$

*Proof.* Termwise integration of (35.1) gives the exact identity $K_{\mathcal S}=\int_0^\infty F_{\mathcal S}(q)\,dq/q^2$. Set $q_{\rm old}=e^{-s_0T}$. On $q_{\rm old}\le q\le1$, (35.3) at $t_1$ gives $F\le H_1q^2+L_-$, with rates $g_1$ and $2d_{t_1}=E+s_0$ respectively. Section 15 gives $F\le A_0q+R$, with rates $E$ and $E+c$ respectively. This holds for arbitrary priors; for Haar the stronger $q^2$ term also implies it since $q^2\le q$. All coefficients have overhead $e^{O_h(B+\log(T+1))}$. For nonnegative scalars the two estimates imply

$$
F(q)\le A_0q+L_-+\min\{R,H_1q^2\}.
$$

The integral of $A_0/q$ on this range is $A_0s_0T$, and that of $L_-/q^2$ is at most $L_-/q_{\rm old}$, both of rate $E$. Splitting at $q=\sqrt{R/H_1}$ gives exactly

$$
\int_0^\infty\min\{R,H_1q^2\}\,\frac{dq}{q^2}=2\sqrt{RH_1},
$$

of rate $(E+c+g_1)/2$. Below $e^{-ET}$ use $F(q)\le D_Tq^2/4$. Between $e^{-ET}$ and $q_{\rm old}$ use the original §19 estimate at $t_0$: its quadratic coefficient has rate $g_0$, so its integral has rate $g_0+s_0=E$, while its linear term has rate $E$ and costs at most $ET$. Above $1$, use the physical transfer bound $F(q)\le\operatorname{Tr}(A\mathsf B)\le4^{-B}e^{-ET}$ from §13. These pieces prove (35.14), without assuming an unavailable all-$q$ bound having both high coefficient $g_1$ and linear-tail coefficient $E$. $\square$

The actual collective effect is still $D=(A+\mathsf B)^{-1/2}A(A+\mathsf B)^{-1/2}$ on the joint support, completed by the orthogonal-complement projector, with the other effect $I-D$. It is a genuine real binary POVM on the original supplied edges. Proposition 14.1 gives equal-weight Bayes error at most $4K_{\mathcal S}$ for arbitrary priors. For both physical Haar priors, the existing Haar Loewner comparison gives worst conditional risk $R_T(D)\le C_h(T+1)K_{\mathcal S}$. The guaranteed exponent in (35.14) is strictly larger than the published $\min\{E,(E+c+g_0)/2\}$ whenever the latter is below $E$. If $c+g_1\ge E$, the pair benchmark is attained; no claim that this condition holds for every $h$ is made.

Together with (15.1), the remaining possible interval for the $E+s$ floor bound is $c_h<s<\max\{0,E-g_1\}$ when this interval is nonempty. The exact continuous minimax exponent and the matching Haar rate in the newly covered band remain open. The overhead is $O_h(\log(T+1))$ for one contiguous block and $o(T)$ for $B=o(T)$. The finite-supply inequality (35.3) retains its explicit overhead for all supplies in the statement.

The exact replay of the inherited §19 local construction passed all nine path sectors, the witness weights, and the rational checks of its plane identities and thresholds. Independent analytic review verified the two-sided operator bound, threshold extension and collective measurement estimate. Lean formalization remains open.

## 追加锚（本行以下为增补区）

## 36. Exact seven-edge projection weights and the optimized floor threshold

Retain the physical frame classes, supplies, endpoint masses, arbitrary independent priors, and common Gram floor of §35. In either of its two local projection schemes the same Chernoff argument permits the larger parameter
$$
 p_+=\frac{2099675017496}{48944091796875}.
$$
Write $N=\sum_b\lfloor\ell_b/7\rfloor$, $D_T=9^B\binom{T+8}{8}$, and $a_\kappa=-2\log\kappa/7>0$. Use
$$
 d(t)=D_{\rm Ber}(t\|p_+)/7,\qquad g(t)=a_\kappa t
$$
for $0\le t\le p_+$, extending the divergence continuously at zero.

**Lemma 36.1 (Uniform informative probability from exact plane projection).** For each physical $M=M(W,\delta)$ with $\delta\in\{0,h\}$ and each initial vertex $j$, the informative-outcome probability for the seven-edge experiment in §35, summed with its actual final-vertex distribution, is at least $p_+$.

*Proof.* Set $m=8/25$, $L=1+2r=77/75$ and $C_\delta=1/3+r^2(1+\delta)^2/(6L^2)$. On a plane of §35 with orthogonal vectors $u,v$ of squared norms $S,V$, respectively, the two bridge inner products are $C_\delta L^2 f$ and $(1-C_\delta)L^2 f$. Here $f^2$ is the backbone transition product, including a padding loop when used, divided by the actual $(M^7)_{ij}$. The squared projection is therefore $L^4 f^2 A_{S,V}(C_\delta)$, where
$$
 A_{S,V}(C)=\frac{C^2}{S}+\frac{(1-C)^2}{V}
 =\frac1{S+V}+\frac{S+V}{SV}\left(C-\frac{S}{S+V}\right)^2.
$$
The two norm pairs are $(11/5,20/3)$ and $(3,12)$. Their values of $S/(S+V)$ are $33/133$ and $1/5$, both below $1/3<C_0$. Since $C_\delta\ge C_0=3953/11858$, the two plane factors are bounded below by
$$
 A_0=\frac{103564535}{883847888},\qquad
 B_0=\frac{124993861}{1687345968},
$$
respectively. Each of the two normals $u-C_\delta(u+v)$ annihilates the intersection of the class spans. They are linearly independent because $C_h>C_0$. Thus the whole plane contributes to the informative projection in the intersection-complement scheme as well.

The planes for a fixed ordered endpoint pair have disjoint supports. The two three-edge backbones have distinct off-diagonal transition counts. The two-edge backbone for unequal endpoints has a different number of off-diagonal transitions. For its three padded planes, the vertex of odd loop multiplicity identifies the padding vertex. Within each plane the profiles with all four loops at one vertex and those with two loops at each of two vertices are disjoint. Consequently the plane probabilities sum. For each final vertex there are two three-edge products bounded below by $m^3$. For unequal endpoints, the three padded two-edge products sum to $M_{ik}M_{kj}\sum_v M_{vv}=L M_{ik}M_{kj}\ge Lm^2$, where $k$ is the remaining vertex. Multiplying each bridge probability by $(M^7)_{ij}$ and summing in $i$ gives
$$
 L^4(6m^3 A_0+2Lm^2 B_0)
 =p_+>\frac{224336663936}{5635986328125}.
$$
The difference is $2878275782984/929937744140625$. $\square$

**Theorem 36.2 (Optimized interval from the two physical tails).** Let $E=E_{\rm pair}(h)$. For $0<s<E$, the two exponents in (35.4) with $p=p_+$ can simultaneously be at least $E+s$ exactly when
$$
 u(s)=\frac{E-s}{a_\kappa}<p_+,
 \qquad 2d(u(s))\ge E+s.                                      \tag{36.1}
$$
On this set the physical Gram floor satisfies $F_{\mathcal S}(e^{-sT})\le\exp[-(E+s)T+O_h(B+\log(T+1))]$, uniformly over the two priors. Let $s_*$ be the supremum of the failing $s\in(0,E)$, with $s_*=0$ if this set is empty. The bound holds on $[s_*,E]$, and for $s\ge E$ by the $D_Tq^2/4$ bound. If $s_*>0$, then $u(s_*)<p_+$ and $2d(u(s_*))=E+s_*$.

*Proof.* Lemma 36.1 bounds the sum of every column of the marked moment transfer by $1-p_++\xi p_+$ for $0<\xi<1$. Thus (35.3) and (35.4) hold with $p_+$ and the corresponding divergence. The high term requires $t\ge u(s)$. The low term requires $\max(s+d(t),2d(t))\ge E+s$. This is equivalent to $d(t)\ge(E+s)/2$ because $s<E$. As $d$ strictly decreases on $[0,p_+]$, the optimal feasibility test chooses $t=u(s)$. The original bound $d_{\mathrm{old}}(1/29)>E$ from §35 and the increase of the divergence in its second argument give $d(0)>E$. Thus (36.1) holds near $s=E$. At a positive supremum of failures it holds by continuity from the right. The inequality $u(s_*)<p_+$ follows since $d(p_+)=0$. Continuity from the left along failures then gives equality. If $s_*=0$, continuity from the right gives the same non-strict inequalities at zero. At $s=E$ one can choose any sufficiently small positive $t$. The rate estimate has a uniform overhead in $t$ because $0\le D_{\rm Ber}(t\|p_+)\le-\log(1-p_+)$, $g(t)\le a_\kappa p_+$, and $T/7-N\le B$. $\square$

**Corollary 36.3 (Strict gain and consequence for the collective measurement).** Let $t_0$ solve $d(t_0)=E$ and put $g_0=g(t_0)$. If $g_0\ge E$, then $s_*=0$. Otherwise let $t_1$ solve $d(t_1)=E-g_0/2$. Then $s_*=0$ when $g(t_1)\ge E$, and $s_*<E-g(t_1)$ when $g(t_1)<E$. In particular the upper-end interval in §35 is strictly enlarged wherever its endpoint is positive. With the $c_h$ of (15.1), for arbitrary independent priors and $B=o(T)$,
$$
 K_{\mathcal S}\le\exp\left[-T\min\left\{E,\frac{2E+c_h-s_*}{2}\right\}
                         +O_h(B+\log(T+1))\right].             \tag{36.2}
$$
The grouped square-root measurement on the original supplied edges achieves this decay bound up to the factors of Proposition 14.1 and the Haar Loewner comparison. For the two physical Haar priors the worst conditional error attains the pair benchmark if $c_h\ge s_*$. The possibly unresolved floor interval is $c_h<s<s_*$.

*Proof.* The first case uses $t_0$ throughout. In the second case $t_1>t_0$ and the fixed choice $t_1$ covers $[\max(0,E-g(t_1)),E-g_0]$, while $t_0$ covers the interval above $E-g_0$. If $E-g(t_1)>0$, (36.1) has positive slack $g(t_1)-g_0$ in its second inequality at that left endpoint, and $t_1<p_+$. Continuity extends coverage strictly below it. When comparing to §35, increasing $p$ strictly increases $t_0$ at fixed $E$. In the case where both $t_1$ cuts are used, it also strictly increases $t_1$ since its target divergence decreases as $g_0$ increases. The cases where either endpoint is already zero follow from the coverage established above.

To integrate, put $q_*=e^{-s_*T}$. On $[e^{-ET},q_*]$ Theorem 36.2 gives $F_{\mathcal S}(q)\le e^{-ET+O_h(B+\log(T+1))}q$. Below $e^{-ET}$ use $D_Tq^2/4$, and above $1$ use the unweighted transfer estimate. These integrals against $dq/q^2$ cost at most $e^{-ET+O_h(B+\log(T+1))}$. If $s_*>0$, use $t=u(s_*)$ on $[q_*,1]$. The squared-tail term is at most $L_-$ of rate $2d(t)=E+s_*$ and the high term is $Hq^2$ with $H$ of rate $g(t)=E-s_*$. Equation (15.1) on the same interval bounds $F_{\mathcal S}(q)$ by $Uq+R$, with $U$ of rate $E$ and $R$ of rate $E+c_h$. Thus $F_{\mathcal S}(q)\le Uq+L_-+\min(R,Hq^2)$. The integrals of the first two terms cost at most $e^{-ET+O_h(B+\log(T+1))}$. The last integral is bounded by $2\sqrt{RH}$, its integral over $(0,\infty)$. This proves (36.2) using (16.1). For $s_*=0$ the interval $[q_*,1]$ has zero length and the other intervals already give rate $E$. $\square$

## 追加锚（本行以下为增补区）

## 37. Projected class angles in the original coherent Gram floor

This extension starts after §36 at source commit `b223ffd66948b78d89859f41b36f941ae2ca4885`. Retain the physical model, both complete $O(2)$ frame classes, and all normalization conventions of §§1, 15 and 35. Fix $0<h\le1$, independently of $T$. Under each hypothesis one frame is shared across the entire supply; the two frame probability priors are independent and may be atomic, singular or supply-dependent. At $h=1$ the alternative orientation labels are pushed forward to their single physical circle. The supply consists of $B$ genuinely independent stationary blocks of positive integer lengths $\ell_b$, with $T=\sum_b\ell_b$. Internal cuts do not restart the stationary preparation.

Write the original trace-one physical mixtures as $A,C$, reserving $B$ for the number of true blocks. In each original endpoint tuple $z=((i_b,j_b))_{b=1}^B$, use their positive physical eigenpairs $(\lambda_i,a_i)$ and $(\mu_j,b_j)$, with their actual sector masses. Set

$$
\begin{aligned}
 E&=E_{\rm pair}(h)=-2\log\max_{M\in\mathcal M_0,\,M'\in\mathcal M_h}
              \rho\bigl((\sqrt{M_{ij}M'_{ij}})_{ij}\bigr)>0,\\
 x_{zij}&=\lambda_i+\mu_j,\qquad
 w_{zij}=\lambda_i\mu_j|\langle a_i,b_j\rangle|^2,\\
 F_{\mathcal S}(q)&=\sum_{z,i,j}w_{zij}\frac{q^2}{(x_{zij}+q)^2},\qquad
 W_{\mathcal S}(q)=\sum_{x_{zij}\le q}w_{zij},\qquad
 K_{\mathcal S}=\sum_{z,i,j}\frac{w_{zij}}{x_{zij}}.
\end{aligned}
$$

There is one common $q>0$ for the whole experiment. Keep exactly the improved probability and the chosen local projection scheme of §36:

$$
\begin{aligned}
 p&=\frac{2099675017496}{48944091796875},\qquad
 \kappa=\min\{k(h),k_{\rm plane}(h)\}\in(0,1),\\
 a_\kappa&=-\frac{2\log\kappa}{7},\qquad
 d(t)=\frac{D_{\rm Ber}(t\|p)}7,\qquad g(t)=a_\kappa t
                  \quad(0\le t\le p),\\
 N&=\sum_b\lfloor\ell_b/7\rfloor,\qquad
 \eta=T-7N\in[0,6B],\qquad D_T=9^B\binom{T+8}{8}.
\end{aligned}
\tag{37.1}
$$

Either local scheme may instead be used alone with its own overlap constant. All comparisons to $s_*$ below use the same $p,\kappa$ as Theorem 36.2.

**Lemma 37.1 (Physical cut-sector projected spans).** Let $R$ select any collection of the internal cut tuples and orthogonal local outcome patterns, all having at least $vN$ informative positions, with $v\ge0$. There are orthogonal class projections $L_0,L_h\le R$ such that both support containments and the projected-space angle hold:

$$
 R\operatorname{ran}A\subseteq\operatorname{ran}L_0,\qquad
 R\operatorname{ran}C\subseteq\operatorname{ran}L_h,\qquad
 \|L_0L_h\|\le\kappa^{vN}.
\tag{37.2}
$$

*Proof.* In a true block $\ell=7n+r$, let $c_0=j,c_1,\ldots,c_n$ be the seven-edge cut vertices and $i$ the final endpoint. In its fixed-cut coordinate space the original physical vector is the tensor product of the normalized seven-edge bridges and the normalized remainder, multiplied by

$$
 \left[\frac13\prod_{t=0}^{n-1}(M^7)_{c_{t+1},c_t}
                         (M^r)_{i,c_n}\right]^{1/2}.
\tag{37.3}
$$

For $r=0$, use the identity transition and a unit remainder; incompatible cut tuples have zero coefficient. Thus the squared coefficients are the actual Markov cut law, with exactly one factor $1/3$ per true block. Distinct cut tuples are orthogonal physical word spaces. Local projections preserve their bridge endpoints, so their outcome patterns are orthogonal within every original endpoint tuple as well.

In a seven-edge bridge space let $S_0,S_h$ be the full local class spans, including both orientations. For the intersection scheme, $I=S_0\cap S_h$ is a subspace of both classes, so projection onto $I^\perp$ has image $S_\delta\cap I^\perp$ for closure $\delta$. The two informative image projectors have product norm at most the canonical $k(h)$; the common image in $I$ costs at most one.

For the plane scheme, retain each orthogonal witness plane as a separate outcome, and its joint orthogonal complement as the noninformative outcome. In a plane with orthogonal witnesses $u,v$ of squared norms $S,V$, the identities in §§19, 35 and 36 give the projected bridge as a scalar multiple of

$$
 \frac{C_\delta}{S}u+\frac{1-C_\delta}{V}v,\qquad
 C_\delta=\frac13+\frac{(1/75)^2(1+\delta)^2}{6(77/75)^2}.
$$

The entire projected class therefore lies on the fixed line orthogonal to $(1-C_\delta)u-C_\delta v$. For the two norm pairs $(11/5,20/3)$ and $(3,12)$, the two class lines have cosine at most $k_{\rm plane}(h)$. This is a statement about every projected class vector. The noninformative image can be enlarged to its full outcome range. Combining distinct planes into one informative outcome would not justify the asserted class angle.

For each fixed cut tuple and outcome pattern, enlarge the projected class span to the tensor product of these local class images and the full remainder spaces. At $k$ informative positions, the product of the two tensor-product projectors has norm at most $\kappa^k$. Take orthogonal direct sums over the selected cuts and patterns. The norm is at most the largest block norm, hence at most $\kappa^{vN}$. Each fixed-frame physical vector, projected onto that coordinate, belongs to the indicated enlarged tensor product. Taking its linear span and then the support of either prior integral proves the respective containment in (37.2). The shared-frame constraint only restricts that span further. The coefficients (37.3) and the original endpoint masses stay in $A,C$. This proves the claim for both hypotheses separately and for all the stated priors. $\square$

**Lemma 37.2 (Angle-weighted original-spectrum bound).** More generally, let $A,C\ge0$ preserve their original orthogonal endpoint blocks, and let $R$ be an orthogonal projection preserving those blocks. Retain two distinct hypotheses: there are orthogonal $L_0,L_h\le R$ containing $R\operatorname{ran}A$ and $R\operatorname{ran}C$, respectively; and the normalized projected spaces satisfy $\|L_0L_h\|\le\epsilon$. Put $a_R=\operatorname{Tr}(AR)$, $c_R=\operatorname{Tr}(CR)$ and $r_*=\min(\operatorname{rank}A,\operatorname{rank}C)$. Then

$$
\begin{aligned}
 F_R(q)&=\sum_{z,i,j}\frac{\lambda_i\mu_jq^2}
                   {(\lambda_i+\mu_j+q)^2}|\langle a_i,Rb_j\rangle|^2,\\
 F_R(q)&\le\epsilon^2\min\left\{\frac{q^2r_*}{4},\,
                  \frac{q\min(a_R,c_R)}4,\,a_Rc_R\right\}.
\end{aligned}
\tag{37.4}
$$

The denominators use the original positive eigenvalues. The weaker estimate $\|P_A R P_C\|\le\epsilon$, where $P_A,P_C$ are the original support projections, does not alone imply the trace-product conclusion in (37.4).

*Proof.* Since $R^2=R$, the two retained hypotheses give

$$
 |\langle a_i,Rb_j\rangle|^2
 =|\langle Ra_i,Rb_j\rangle|^2
 \le\epsilon^2\|Ra_i\|^2\|Rb_j\|^2.
$$

Dropping the floor multiplier and summing yields $F_R\le\epsilon^2a_Rc_R$: the sum of the endpoint-wise trace products is bounded by the product of the global traces. Also $\|P_A R P_C\|\le\epsilon$, so its squared Hilbert–Schmidt norm is at most $\epsilon^2r_*$. The scalar inequality $\lambda\mu/(\lambda+\mu+q)^2\le1/4$ proves the rank term. Finally $RP_CR$ is a positive contraction supported on $\operatorname{ran}L_h$, hence $RP_CR\le L_h$. Consequently

$$
 \sum_j|\langle Ra_i,Rb_j\rangle|^2
 \le\|L_hRa_i\|^2\le\epsilon^2\|Ra_i\|^2.
$$

Use $q\mu/(\lambda+\mu+q)^2\le1/4$ and then interchange $A,C$ to obtain the middle term. These arguments allow kernels, repeated eigenvalues, complex operators, and noncommuting $A,C,R$. $\square$

**Theorem 37.3 (Four coherent virtual projections; exact finite supply).** For $0<\alpha<\beta<\chi<p$, let the four orthogonal virtual projections select the literal integer events

$$
 X<\alpha N,\qquad \alpha N\le X<\beta N,\qquad
 \beta N\le X<\chi N,\qquad \chi N\le X.
$$

For every finite supply and $q>0$,

$$
 \sqrt{F_{\mathcal S}(q)}\le e^{-7Nd(\alpha)}
 +\kappa^{\alpha N}e^{-7Nd(\beta)}
 +\kappa^{\beta N}e^{-7Nd(\chi)}
 +\frac{q\sqrt{D_T}}2\kappa^{\chi N}.
\tag{37.5}
$$

Put

$$
\begin{aligned}
 H&=\max\{2d(\alpha),\,g(\alpha)+2d(\beta),\,
                 g(\beta)+2d(\chi),\,g(\chi)\}
       \le a_\kappa+2d(0),\\
 J(s)&=\min\{2d(\alpha),\,g(\alpha)+2d(\beta),\,
                 g(\beta)+2d(\chi),\,2s+g(\chi)\}.
\end{aligned}
$$

Then, for every $s\ge0$,

$$
 F_{\mathcal S}(e^{-sT})\le(12+D_T)e^{\eta H}e^{-TJ(s)}.
\tag{37.6}
$$

*Proof.* Lemma 36.1 bounds each column sum of the actual fixed-frame marked transfer by $1-p+p\xi$, $0<\xi<1$. Remainders are stochastic, and each true initial distribution has total mass one. Therefore $\mathbb E_M\xi^X\le(1-p+p\xi)^N$ before either prior average. Chernoff at $\xi=t(1-p)/(p(1-t))$ gives $\Pr_M(X<tN)\le e^{-7Nd(t)}$ for $0<t<p$. Apply this separately under each hypothesis: the two traces of the first, second and third bins are bounded by $e^{-7Nd(\alpha)}$, $e^{-7Nd(\beta)}$ and $e^{-7Nd(\chi)}$, respectively. No independence after averaging a shared frame is assumed.

The class-angle factors for the four bins are $1,\kappa^{\alpha N},\kappa^{\beta N},\kappa^{\chi N}$ by Lemma 37.1. In a fixed true endpoint tuple, all legal path amplitudes depend on the shared frame through the nine aggregate directed-edge counts, whose total is exactly $T$. Their number is at most $\binom{T+8}{8}$. There are $9^B$ true endpoint tuples, so the original global rank is at most $D_T$. This is a coherent span bound.

Use the trace-product part of (37.4) on the first three bins and its rank part on the fourth. The identity split of each original overlap, followed by the Euclidean triangle inequality with the same weights $\sqrt{\lambda_i\mu_j}q/(\lambda_i+\mu_j+q)$ on every array, proves (37.5). At $N=0$ the first three bins are empty and the last is the identity on legal words, so the displayed upper bounds still apply. No state is pinched or replaced by its compressed spectrum. Squaring with $(\sum_{l=0}^3y_l)^2\le4\sum_{l=0}^3y_l^2$ and using $7N=T-\eta$ proves (37.6): the first three coefficients contribute $12$ and the last contributes $D_T$. This gives the literal finite-supply overhead, including positive-density supplies. In particular

$$
 \log(12+D_T)\le\log13+B\log9+8\log(T+8),\qquad 0\le\eta\le6B.
$$

The overhead is $O_h(B+\log(T+1))$, hence sublinear for $B=o(T)$ and for the contiguous experiment $B=1$. $\square$

## 38. A strict extension below the already optimized threshold

**Theorem 38.1 (Explicit interval below the section-36 optimum).** Let $s_*$ be exactly the optimized threshold in Theorem 36.2, with (37.1). If $s_*>0$, put

$$
 \beta=\frac{E-s_*}{a_\kappa},\qquad
 d(\tau)=s_*\quad(\beta<\tau<p),\qquad
 \alpha=\frac\beta2,\qquad \chi=\frac{\beta+\tau}2.
$$

These choices are well-defined. Define the positive constants

$$
\begin{aligned}
 G&=g(\chi)-g(\beta),\qquad
 \delta_h=\min\{s_*/2,G/2\},\\
 \gamma_0&=2[d(\alpha)-d(\beta)],\qquad
 \gamma_1=g(\alpha),\qquad \gamma_2=2[d(\chi)-s_*],\\
 \gamma_h&=\min\{\gamma_0,\gamma_1,\gamma_2,G/2\}>0.
\end{aligned}
\tag{38.1}
$$

For every finite supply and every $s\in[s_*-\delta_h,s_*]$, with $H$ as in Theorem 37.3,

$$
 F_{\mathcal S}(e^{-sT})\le(12+D_T)e^{\eta H}
                  e^{-(E+s+\gamma_h)T}
 \le(12+D_T)e^{6BH}e^{-(E+s+\gamma_h)T}.
\tag{38.2}
$$

The same bound holds for $W_{\mathcal S}(e^{-sT})$ with an additional factor four. For $B=o(T)$ this strictly lowers the upper-end threshold. If the residual band $c_h<s_*$ is nonempty, the newly covered open interval

$$
 \max\{c_h,s_*-\delta_h\}<s<s_*
\tag{38.3}
$$

is nonempty. No numerical comparison $c_h<s_*$ for a particular physical $h$ is required or asserted.

*Proof.* Theorem 36.2 gives $0<s_*<E$, $0<\beta<p$, $2d(\beta)=E+s_*$ and $g(\beta)=E-s_*$. Hence $d(\beta)>s_*>0$. Strict decrease of $d$ to zero on $[0,p]$ gives the unique $\tau$, and all constants in (38.1) are positive. At $s=s_*$ the excesses of the first three rates in $J(s)$ over $E+s$ equal $\gamma_0,\gamma_1,\gamma_2$; decreasing $s$ increases these excesses. For the fourth rate,

$$
 2s+g(\chi)-(E+s)=s-s_*+G\ge G-\delta_h\ge G/2.
$$

Equation (37.6) proves (38.2). Since $q^2/(x+q)^2\ge1/4$ whenever $x\le q$, including equality, $W_{\mathcal S}(q)\le4F_{\mathcal S}(q)$. Both entries in the maximum in (38.3) are strictly below $s_*$ when $c_h<s_*$. If $s_*=0$, §36 already covers every $s\ge0$ and no new positive-width interval is needed. $\square$

**Corollary 38.2 (The actual grouped square-root POVM).** For $s_*>0$, arbitrary independent priors and $B=o(T)$,

$$
 K_{\mathcal S}\le\exp\left[-T\min\left\{E,
             \frac{2E+c_h-s_*+G}{2}\right\}
                         +O_h(B+\log(T+1))\right].
\tag{38.4}
$$

This strictly improves the guarantee in (36.2) whenever that guarantee is below $E$. The physical null effect remains

$$
 D=(A+C)^{-1/2}A(A+C)^{-1/2}
$$

on the joint support, with its complement deciding the alternative, completed by real binary effects on the orthogonal complement. It acts on the original supplied edges. For arbitrary priors its equal-weight Bayes error is at most $4K_{\mathcal S}$. For the two physical Haar priors, the same effects have maximum of the two worst conditional errors at most $C_h(T+1)K_{\mathcal S}$. These are the existing conclusions of Proposition 14.1; no preliminary measurement of a virtual projection is made.

*Proof.* Squaring (37.5) gives, for all $q>0$, $F(q)\le L+H_1q^2$ with the literal coefficients

$$
\begin{aligned}
 L&=4e^{-14Nd(\alpha)}+4\kappa^{2\alpha N}e^{-14Nd(\beta)}
                         +4\kappa^{2\beta N}e^{-14Nd(\chi)},\\
 H_1&=D_T\kappa^{2\chi N}.
\end{aligned}
$$

The rates of $L,H_1$ are at least $E+s_*+\min(\gamma_0,\gamma_1,\gamma_2)$ and $g(\chi)=E-s_*+G$, with the established overhead. On $[q_*,1]$, $q_*=e^{-s_*T}$, (15.1) for arbitrary priors gives $F\le Uq+R_{\rm rem}$ with rates $E,E+c_h$. This applies eventually for $B=o(T)$. Combining the bounds yields

$$
 F\le Uq+L+\min\{R_{\rm rem},H_1q^2\}.
$$

Against $dq/q^2$, the first two integrals cost at most $Us_*T$ and $L/q_*$, of rate at least $E$. The exact positive-axis integral of the minimum is $2\sqrt{R_{\rm rem}H_1}$. On $[e^{-ET},q_*]$ use the uniform section-36 floor bound; below $e^{-ET}$ use $D_Tq^2/4$; above $1$ use $\operatorname{Tr}(AC)\le4^{-B}e^{-ET}$. These remaining integrals have rate at least $E$. The full identity $K_{\mathcal S}=\int_0^\infty F(q)\,dq/q^2$ from Proposition 14.1 proves (38.4). When $s_*=0$, that section-36 argument already gives rate $E$. $\square$

Combining Theorem 38.1 with §15 and §36 leaves at most $c_h<s<s_*-\delta_h$ unresolved when nonempty; both endpoints are covered. If $s_*-\delta_h\le c_h$, these estimates cover the whole target band. The sufficient risk condition $c_h-s_*+G\ge0$ reaches the pair benchmark for the physical Haar test, using the existing fixed-pair converse on sparse supplies. Neither favorable comparison is established here for every physical $h$. An exact Haar floor rate in the newly covered interval, a full unconditional minimax equality, and a physical obstruction in the remaining same-supply band are not consequences of these estimates.

## 39. The count-resolved coherent envelope

Keep every hypothesis and original-spectrum convention of §37, including its projected class-space lemma. In this section only, extend $g(v)=a_\kappa v$ to $0\le v\le1$ and set $d(v)=0$ for $p\le v\le1$, keeping $d(v)=D_{\rm Ber}(v\|p)/7$ on $[0,p]$.

**Theorem 39.1 (All actual informative-count strata).** Define

$$
\begin{aligned}
 \mathcal L(s)&=\min_{0\le v\le1}
                    \{g(v)+\max(2s,2d(v))\},\qquad s\ge0,\\
 M_T&=\max\{1,D_T/4\},\qquad H_c=a_\kappa+2d(0).
\end{aligned}
$$

For every finite supply, all $s\ge0$ and all the independent priors of §37,

$$
 F_{\mathcal S}(e^{-sT})\le(N+1)^2M_Te^{\eta H_c}e^{-T\mathcal L(s)}.
\tag{39.1}
$$

The overhead is $O_h(B+\log(T+1))$, uniformly in $s$. The same bound times four holds for $W_{\mathcal S}$.

*Proof.* For $N>0$, let $R_j$ select exactly $j$ informative outcomes, $j=0,\ldots,N$. For each hypothesis separately,

$$
 \operatorname{Tr}(AR_j),\ \operatorname{Tr}(CR_j)
 \le\tau_j:=e^{-7Nd(j/N)}.
$$

Indeed, for integer $0\le j\le pN$ and $0<\xi<1$, the inclusive event $X\le j$ satisfies $\xi^X\ge\xi^j$, giving $\Pr_M(X\le j)\le\xi^{-j}(1-p+p\xi)^N$. For $0<j/N<p$ optimize at $\xi=(j/N)(1-p)/(p(1-j/N))$. At $j=0$ take $\xi\downarrow0$ to get $(1-p)^N$; at $j/N=p$ take $\xi\uparrow1$. For $j/N>p$, use the trace bound one. Thus there is no $j+1$ shift or rounding correction, and the bound persists under either prior integral.

Lemmas 37.1 and 37.2 give, with the original eigenvalues in every denominator,

$$
 F_{R_j}(q)\le\kappa^{2j}
               \min\{q^2D_T/4,\tau_j^2\},\qquad
 \sqrt{F_{\mathcal S}(q)}\le\sum_{j=0}^N\sqrt{F_{R_j}(q)}.
\tag{39.2}
$$

For $v=j/N$, the two terms inside the first upper bound, at $q=e^{-sT}$, are exactly

$$
 \frac{D_T}{4}e^{-T(g(v)+2s)+\eta g(v)},\qquad
 e^{-T(g(v)+2d(v))+\eta(g(v)+2d(v))}.
$$

Their positive boundary coefficients are at most $H_c$. Taking their minimum bounds each squared summand by $M_Te^{\eta H_c}e^{-T[g(v)+\max(2s,2d(v))]}$. Minimize over the full continuous interval, which can only weaken the discrete bound, and apply the triangle inequality to obtain (39.1). For $N=0$, do not form $j/N$: use $F(q)\le D_Tq^2/4$, $\eta=T$, $H_c\ge a_\kappa$ and $\mathcal L(s)\le2s+a_\kappa$ by testing $v=1$. These imply the same formula. Finally $N+1\le T+1$, $\eta\le6B$ and $\log D_T=B\log9+O(\log(T+1))$ prove the overhead claim. $\square$

**Theorem 39.2 (Two tilted rates and the sufficient full-band criterion).** Put

$$
\begin{aligned}
 Z_1&=1-p+p\kappa,\qquad v_1=\frac{p\kappa}{Z_1},\qquad
 C_1=-\frac27\log Z_1,\\
 Z_2&=1-p+p\kappa^2,\qquad v_2=\frac{p\kappa^2}{Z_2},\qquad
 C_2=-\frac17\log Z_2.
\end{aligned}
$$

For $0\le s\le d(0)$ define $v_s\in[0,p]$ by $d(v_s)=s$, including $v_0=p$ and $v_{d(0)}=0$. Then

$$
 \mathcal L(s)=
 \begin{cases}
 C_1,&0\le s\le d(v_1),\\
 g(v_s)+2s,&d(v_1)\le s\le d(0),\\
 2s,&s\ge d(0).
 \end{cases}
 \qquad
 \inf_{s\ge0}\{\mathcal L(s)-s\}=C_2.
\tag{39.3}
$$

Consequently $C_2\ge E$ is the exact all-$s$ test for this envelope to certify $\mathcal L(s)\ge E+s$, and is a sufficient condition for the desired physical floor bound for every $s\ge0$ on $B=o(T)$ supplies. No comparison between the actual physical $C_2(h)$ and $E_{\rm pair}(h)$ for all $h$ is established here.

*Proof.* For $0\le s<d(0)$, the minimum over $v\ge v_s$ is attained at $v_s$, and the values from either branch agree there. Thus $\mathcal L(s)=\min_{0\le v\le v_s}(g(v)+2d(v))$. The exact entropy completions on $[0,p]$ are

$$
\begin{aligned}
 g(v)+2d(v)&=\frac27\{D_{\rm Ber}(v\|v_1)-\log Z_1\},\\
 g(v)+d(v)&=\frac17\{D_{\rm Ber}(v\|v_2)-\log Z_2\}.
\end{aligned}
$$

The first unique minimizer is $v_1$; restricting to $[0,v_s]$ gives the first two pieces. For $s\ge d(0)$ the maximum is $2s$ everywhere, so $v=0$ gives the third. The joins agree. Also $0<v_2<v_1<p$. On the first piece $\mathcal L(s)-s$ decreases to $g(v_1)+d(v_1)$; on the middle piece it is $g(v_s)+d(v_s)$ with $v_s$ ranging over $[0,v_1]$, which contains $v_2$; on the last it is $s\ge d(0)>C_2$. The second completion therefore proves the infimum, attained at $s=d(v_2)$. The clipped region $v\ge p$ does not lower these minima because $g$ is increasing. $\square$

For every fixed $0<\alpha<\beta<\chi<p$, the four-bin decay rate $J(s)$ in §37 satisfies $\mathcal L(s)\ge J(s)$. On the successive bins, increasing $g$, decreasing clipped $d$, and the retained branch of the maximum give the lower bounds $2d(\alpha)$, $g(\alpha)+2d(\beta)$, $g(\beta)+2d(\chi)$ and $2s+g(\chi)$. Thus all four-bin exponent guarantees, including §38, can be retained. A nondegenerate bin containing a minimizer in its interior incurs strict loss in its left-end $g$ estimate; no uniform strictness at boundary minimizers is asserted. This comparison concerns decay exponents. The $(N+1)^2$ prefactor need not give a smaller numerical bound than the four-bin formula at every finite $T$.

**Corollary 39.3 (Exact full-energy integration and the same physical test).** For every finite supply,

$$
 K_{\mathcal S}\le(N+1)^2\sqrt{D_T}
        e^{\eta(a_\kappa+d(0))}e^{-TC_2}.
\tag{39.4}
$$

For $B=o(T)$ this gives rate at least $C_2$ for the equal-weight Bayes error of the same grouped square-root POVM, and for its worst conditional error under the two physical Haar priors, with the factors stated in Corollary 38.2. One may retain (38.4) whenever it gives a better guarantee. This standalone energy estimate is not asserted to improve every bound that combines four bins with other endpoint estimates.

*Proof.* Use the full original-energy identity from Proposition 14.1 (also (35.1)), $K=\int_0^\infty F(q)\,dq/q^2$. Literal (16.1) is its truncated version. For $\tau>0$ the exact integral, split at $q=2\tau/\sqrt{D_T}$, is

$$
 \int_0^\infty\min\{q^2D_T/4,\tau^2\}\frac{dq}{q^2}
       =\sqrt{D_T}\,\tau.
$$

Apply Minkowski to the finite identity split of the original weighted arrays in the Hilbert space with measure $dq/q^2$. Equation (39.2) gives, for $N>0$,

$$
 \sqrt K\le D_T^{1/4}\sum_{j=0}^N\kappa^j\tau_j^{1/2}.
$$

The square of each summand including $D_T^{1/4}$ equals $\sqrt{D_T}e^{-(T-\eta)(g(v)+d(v))}$, with $v=j/N$. On $[0,1]$, $g+d\ge C_2$ and $g+d\le a_\kappa+d(0)$. A uniform summand bound and then squaring the finite sum proves (39.4). At $N=0$, there is one count, $R_0=I$, $\tau_0=1$, and $F(q)\le\min\{D_Tq^2/4,1\}$, giving $K\le\sqrt{D_T}$. This implies (39.4) because $\eta=T$ and $a_\kappa+d(0)\ge C_2$. The Proposition 14.1 comparison applies to this original $K$ and the full original $A,C$. $\square$

If $C_2<E$, the envelope fails the $E+s$ target at $s=d(v_2)$. This is a limitation of this certificate, not a physical lower bound: other established floor bounds may cover that scale. The criterion does not prove all-$h$ closure, a physical obstruction, or minimax equality for arbitrary singular priors. Sublinear overhead still requires $B=o(T)$; its explicit finite-supply cost cannot be dropped for positive-density segmentation.

## 40. Sources, independent review and verification scope

The model, endpoint transfer, coherent rank bound, witness planes, marked moment transfer, exact $p,\kappa,E$ and optimized $s_*$ are reused from §§1, 13–20 and 35–36, at commit `b223ffd66948b78d89859f41b36f941ae2ca4885`, including the section-36 contribution associated with PR #349. The new derivation is the projected-space trace-product factor in (37.4), its coherent application (37.5), and the explicit strict comparison to the already optimized $s_*$ in §38. The exact plane probability and the earlier unweighted two-tail product are not claimed as new here.

The [author proof](../mps-projected-angle-strict-tilt-20261204/proof.txt), [independent Codex audit](../mps-projected-angle-strict-tilt-20261204/audit.txt), [Pro audit](../mps-projected-angle-strict-tilt-20261204/oracle-audit.txt), and [exact finite checker](../mps-projected-angle-strict-tilt-20261204/check.py) are retained with [source pins](../mps-projected-angle-strict-tilt-20261204/source-pins.json) and [check results](../mps-projected-angle-strict-tilt-20261204/check-results.json). The independent Codex audit approves the physical cut-sector span construction, all three spectral bounds, finite-supply overhead, strict interval and original grouped-POVM consequence after directly reading the pinned source. The Pro audit checks the operator algebra and exponents, but did not have access to the local canonical source: it leaves projected endpoint-space realization, rank-sector multiplicities and the physical Proposition 14.1 application conditional. The direct source checks in the independent Codex audit address those premises; this does not turn the Pro audit itself into a source-access audit.

The [count-resolved derivation](../mps-projected-angle-strict-tilt-20261204/count-resolved-envelope.txt) has a [separate independent symbolic approval](../mps-projected-angle-strict-tilt-20261204/count-audit.txt), expressly conditional on the already audited projected-image lemma. That review checks the inclusive integer Chernoff bound, original rank and denominator, all-count envelope, both tilted minimizers, finite overhead, and full-energy integral. It does not separately re-audit the physical local geometry. Section 39 incorporates its clarifications about the full-energy citation, exponent-only comparison to four bins, the closed piecewise endpoints and the $N=0$ energy case. The new all-count derivation has its own scope; its approval is not attributed to the earlier Pro audit.

The exact-rational verifier checks the section-36 probability, both witness-plane cosine identities at $h=1$, and an original-spectrum Sylvester fixture with noncommuting states and projection. The portable checker replays that exact arithmetic/operator segment, verifies the projected support containments and each of the three spectral bounds, and retains unequal-endpoint-mass, inclusive-count, tilted-ratio and exact-integral fixtures. Finite fixtures corroborate the calculation; the all-$T$ geometry, positive interval and entropy-envelope identities are proved analytically above. No numerical fixture identifies $E,\kappa,s_*,c_h$ for the physical continuum or proves their required comparisons. The original proof's contemporaneous statement that it had no independent review predates the retained audits.

This is an analytic partial result for fixed contrast, with explicit finite-supply bounds and negligible boundary overhead only for $B=o(T)$. It uses no angular grid, inverse-Gram estimate, iid replacement, physical count measurement, separate endpoint normalization, or compressed-state denominator. It supplies no exhaustive literature priority claim. There is no claimed Lean verification, frozen declaration or official mathematical acceptance. Publication and repository checks are separate from these mathematical assertions.

## 追加锚（本行以下为增补区）

## 41. Physical comparison of the count tilt and the pair rate

This append follows §§37–40 at Theory dev `34b900aec76f4bb7ce3b52ea43657c10575ca253`. It resolves the physical comparison left open in Theorem 39.2, using exactly its full-class $p,\kappa,C_2$ and $E=E_{\rm pair}(h)$. Fix $0<h\le1$ independently of $T$. Both hypotheses retain their complete $O(2)$ frame classes; a single frame is shared across all genuinely independent stationary blocks under each hypothesis, and the two frame priors are independent arbitrary Borel probability measures, including atomic, singular, supply-dependent and continuous Haar priors. At $h=1$ the alternative orientation labels are pushed forward to their single physical circle. The original trace-one mixtures, endpoint masses, common $q$, positive eigenvalues and floor denominator of §37 are unchanged.

Write $P=\mathbf1\mathbf1^T/3$, $Q=I-P$, $r=1/75$, $L=1+2r=77/75$, $a=24/25$ and $b=79/75$. The physical matrices and their one-orientation parametrization are

$$
\begin{aligned}
 M(W,\delta)&=P+rQ+r(uv^T+\delta vu^T),\\
 M_\delta^\epsilon(t)&=H+\beta_\delta S(t)+\epsilon\gamma_\delta J,\\
 H&=P+rQ,\qquad \beta_\delta=\frac{r(1+\delta)}2,\qquad
 \gamma_\delta=\frac{r(1-\delta)}2,\qquad \epsilon\in\{+1,-1\}.
\end{aligned}
$$

Here $S(t)$ is symmetric traceless on $\mathbf1^\perp$, with eigenvalues $+1,-1$, and $J$ is a fixed orthogonal skew plane operator. Both have squared Frobenius norm two. The three diagonal entries of $S$ are $(2/3)\cos(t+\phi_k)$ with phases separated by $2\pi/3$; for distinct $i,j$ and remaining vertex $k$, $S_{ij}=S_{kk}$. Diagonal entries of $J$ vanish and its off-diagonal entries are $\pm1/\sqrt3$.

**Lemma 41.1 (Directed parity preserves the actual interior spans).** For $0\le\delta<1$, in any fixed true seven-edge endpoint sector and on either full orientation circle, the orthogonal coordinate projection onto each specified vector of nine directed-edge count parities preserves the physical class span. It also preserves the sum of both orientation spans.

*Proof.* The nine physical entry functions have the form

$$
 f_e(t)=c+q_\delta\cos(t+\phi_k),\qquad q_\delta=\frac{r(1+\delta)}3,
 \qquad c\in\left\{\frac L3,\frac{1-r}3+\frac{\gamma_\delta}{\sqrt3},
                              \frac{1-r}3-\frac{\gamma_\delta}{\sqrt3}\right\}.
$$

There is one of each constant at each phase. The constants at a phase are distinct because $\gamma_\delta>0$ and $r>\gamma_\delta/\sqrt3$. Each constant exceeds $q_\delta$: even the smallest exceeds $(1-r)/3-r/2>2r/3\ge q_\delta$. With $z=e^{it}$, the two simple nonzero roots of $f_e$ are

$$
 e^{-i\phi_k}\left[-\frac c{q_\delta}
             \mathbin\pm\sqrt{\left(\frac c{q_\delta}\right)^2-1}\right].
$$

Different phases give different rotated negative rays. At one phase, distinct constants give disjoint roots, with one root inside and one outside the unit circle. All eighteen roots are therefore distinct. The common poles at zero and infinity do not prevent loops around these individual roots.

For a legal physical coordinate with edge counts $n_e$, write $n_e=\eta_e+2m_e$. Up to its common stationary scalar, that coordinate is

$$
 \prod_e f_e^{n_e/2}=\left(\prod_e\sqrt{f_e}^{\,\eta_e}\right)
                                    \prod_e f_e^{m_e}.
$$

A constant linear relation among these coordinates is analytic near the real circle. Continuation around a unique root of $f_e$ flips just its square root. Sign-character averaging over these continuations isolates each parity subrelation, which must vanish separately. Thus every parity projection preserves the annihilator of the class span, and by self-adjointness preserves the span itself. This argument applies separately on both orientation circles and hence to their sum; real spans follow by taking real parts. Normalized and unnormalized bridges have the same span because their scalar normalizations are everywhere nonzero. $\square$

**Lemma 41.2 (Nearby actual span vectors after intersection removal).** In the true endpoint $(0,0)$ sector, let $\mathcal S_\delta$ be the full physical seven-edge span, including both orientation circles. For every $0<h<1$, there are $y_0\in\mathcal S_0\cap I^\perp$ and $y_h\in\mathcal S_h\cap I^\perp$, where $I=\mathcal S_0\cap\mathcal S_h$, satisfying

$$
 \|y_\delta\|^2\ge m_*^2=\frac{144990349}{1113750000},\qquad
 \|y_h-y_0\|^2\le\frac{49}{72}r^4h^2.
\tag{41.1}
$$

*Proof.* Select the directed parity with odd counts on $0\to1\to2\to0$ and even counts on every other edge. By Lemma 41.1, project the physical vector to that parity and multiply by $\sqrt3/\sqrt{B_\epsilon(t)}$, where $B_\epsilon(t)>0$ is the product of its three backbone entries. This is a scalar operation on a span vector only. Balance and length seven force $n=\eta+2m$ with $\sum m_e=2$, and $m$ consists of either two loops or an opposite directed pair. Every remaining coordinate is $M_eM_f$, allowing $e=f$.

Average over the full angle circle and equally over both orientations to obtain $x_\delta\in\mathcal S_\delta$. These bounded averages belong to a finite-dimensional span. If $T_{ef}=\mathbb E_t S_eS_f$, then

$$
 (x_\delta)_{\rm word}=H_eH_f+\beta_\delta^2T_{ef}
                                      +\gamma_\delta^2J_eJ_f.
\tag{41.2}
$$

Both orientations cancel the terms linear in the skew sign. This establishes existence of vectors in a full class span; it does not replace either statistical prior. Here $T_{ef}=2/9$ for equal phases and $-1/9$ for different phases, and $J_eJ_f$ is zero if either edge is a loop. The complete rooted word enumeration is

| Extra transition pair | Word count | $T_{ef}$ | $J_eJ_f$ |
| --- | ---: | ---: | ---: |
| $(0\to0),(0\to0)$ | 5 | $2/9$ | 0 |
| $(1\to1),(1\to1)$ | 1 | $2/9$ | 0 |
| $(2\to2),(2\to2)$ | 1 | $2/9$ | 0 |
| $(0\to0),(1\to1)$ | 3 | $-1/9$ | 0 |
| $(0\to0),(2\to2)$ | 3 | $-1/9$ | 0 |
| $(1\to1),(2\to2)$ | 1 | $-1/9$ | 0 |
| $(0\to1),(1\to0)$ | 3 | $2/9$ | $-1/3$ |
| $(0\to2),(2\to0)$ | 3 | $2/9$ | $-1/3$ |
| $(1\to2),(2\to1)$ | 1 | $2/9$ | $-1/3$ |

Loop multiplicities count their placements at the visits to each vertex. An opposite pair touching the root has three rooted Euler words; the other pair has one. These exhaust the balanced two-edge possibilities, giving seven words in each of the three covariance/skew categories. Equation (41.2) gives exactly

$$
\begin{aligned}
 \|x_h-x_0\|^2
 &=7r^4h^2\left[\frac{(2+h)^2}{324}
              +\frac{(2+h)^2}{1296}+\frac{(10-h)^2}{1296}\right]\\
 &=r^4h^2\left(\frac{35}{54}+\frac{7h^2}{216}\right)
 \le\frac{49}{72}r^4h^2.
\end{aligned}
\tag{41.3}
$$

Use the original directed-cycle witness plane $P_w=\operatorname{span}(u,v)$ of §§19, 35 and 36, with orthogonal witnesses of squared norms $S=11/5$, $V=20/3$. Its normal $(1-C_\delta)u-C_\delta v$, where

$$
 C_\delta=\frac13+\frac{r^2(1+\delta)^2}{6L^2},
$$

annihilates the full physical class span. The normals at zero and $h$ are independent, so their plane is orthogonal to $I$. From the loop profiles in (41.2),

$$
\begin{aligned}
 \langle u,x_\delta\rangle&=L^2C_\delta,\qquad
 \langle u+v,x_\delta\rangle=L^2,\\
 \|\operatorname{Proj}_{P_w}x_\delta\|^2&=L^4A(C_\delta),\qquad
 A(C)=\frac{C^2}{11/5}+\frac{(1-C)^2}{20/3}.
\end{aligned}
$$

The minimum of $A$ is at $33/133<C_0=3953/11858$, and

$$
 A(C_\delta)\ge A(C_0)=\frac{103564535}{883847888},\qquad
 L^4A(C_0)=m_*^2>\frac18.
$$

Set $y_\delta=(I_{\rm op}-\operatorname{Proj}_I)x_\delta$. Subtracting a vector in the common intersection leaves $y_\delta$ in its respective class span. The witness plane is orthogonal to $I$, so the norm lower bound survives, while orthogonal contraction and (41.3) bound the difference. $\square$

**Theorem 41.3 (Strict physical comparison on the open contrast interval).** With the exact canonical constants of §39, for every fixed $0<h<1$,

$$
\begin{aligned}
 \kappa(h)^2&\ge1-\frac{154}{932080815}h^2,\\
 E_{\rm pair}(h)&\ge\frac{2}{49375}h^2,\\
 0<C_2(h)&\le\frac{4199350034992}{4147258968010555614431}h^2
                   <\frac{E_{\rm pair}(h)}{40000}.
\end{aligned}
\tag{41.4}
$$

*Proof.* The distance of $y_h$ to the line through $y_0$ is at most $\|y_h-y_0\|$. If $c$ is their absolute line cosine, Lemma 41.2 yields

$$
 1-c^2\le\frac{\|y_h-y_0\|^2}{\|y_h\|^2}
       \le Dh^2,\qquad D=\frac{49r^4}{72m_*^2}=\frac{154}{932080815}.
$$

These are actual intersection-removed class vectors, so the canonical maximum $k(h)$, including its lower cutoff $1/2$, is at least this cosine. The witness plane was used only to keep their norms positive; no full-space angle is inferred from arbitrary projected images.

The other local scheme must also be bounded because $\kappa=\min(k,k_{\rm plane})$. In its $(S,V)=(3,12)$ plane the exact source formula gives

$$
 1-k_{\rm plane}^2\le
 \frac{SV(C_h-C_0)^2}{n(C_0)n(C_h)},\qquad
 n(C)=S(1-C)^2+VC^2\ge\frac{SV}{S+V}.
$$

Since $C_h-C_0=r^2h(2+h)/(6L^2)\le r^2h/(2L^2)$,

$$
 1-k_{\rm plane}^2\le\frac{25r^4}{16L^4}h^2
                  =\frac{25}{562448656}h^2<Dh^2.
$$

Thus $1-\kappa^2=\max(1-k^2,1-k_{\rm plane}^2)\le Dh^2$.

For arbitrary null and alternative angles, the symmetric and skew parts are Frobenius orthogonal. The least squared matrix distance is $r^2h^2$ for equal orientations and $r^2(h^2-2h+2)\ge r^2h^2$ for opposite orientations on $0<h\le1$. Indeed the least symmetric contribution is $2(\beta_h-\beta_0)^2$, to which one adds $2(\gamma_h-\gamma_0)^2$ or $2(\gamma_h+\gamma_0)^2$. Source (15.5), $1-\rho(G(M,N))\ge a\|M-N\|_F^2/(8b)$, applied to the maximizing pair and $-\log(1-x)\ge x$, gives

$$
 E_{\rm pair}(h)\ge\frac{ar^2}{4b}h^2=\frac{2}{49375}h^2.
\tag{41.5}
$$

Finally $0<pD<1$ and $-\log(1-x)\le x/(1-x)$ give

$$
 C_2\le-\frac17\log(1-pDh^2)
       \le\frac{pD}{7(1-pD)}h^2
       =\frac{4199350034992}{4147258968010555614431}h^2.
$$

The ratio of this coefficient to $2/49375$ is $103671453988865000/4147258968010555614431<1/40000$, since
$4146858159554600000000<4147258968010555614431$.
Strict positivity follows from $p>0$ and $0<\kappa<1$ at $h>0$. $\square$

## 42. The separate symmetric physical endpoint

**Theorem 42.1 (Endpoint without directed-span continuity).** At $h=1$, with the alternative orientation labels identified in their single physical image,

$$
 1-\kappa(1)^2\le1458r^4=\frac{18}{390625},\qquad
 0<C_2(1)\le\frac{599907147856}{2124305340444886883}
                         <\frac{E_{\rm pair}(1)}{100}.
\tag{42.1}
$$

*Proof.* In the true $(0,0)$ seven-edge sector, project onto even counts of each loop and odd counts of each of the three undirected edges. Call this coarse coordinate projection $\Pi$. At $\delta=0$ it is a sum of invariant directed-parity projections. At $\delta=1$ the six effective entry functions are the three loops and the three undirected edges. At each of the three phases there is one diagonal and one off-diagonal constant, differing by $r$, both exceeding the cosine amplitude. Their twelve simple branch points are distinct by the rotated-ray argument of Lemma 41.1. The six independent monodromies prove that $\Pi$ preserves the alternative span. Directed parity at $h=1$ is not assumed.

Balance makes the signed circulation of a closed word the same integer on each side of the triangle. Odd undirected counts force odd circulation, and length seven forces it to be $+1$ or $-1$, since absolute circulation at least three would need nine edges. Subtract the directed triangle with this sign. The remainder is exactly two units, each a doubled loop or an opposite directed pair.

For each $\delta\in\{0,1\}$ write $B_{\delta,\sigma}(\epsilon,t)$ for the three-entry product of the directed backbone with circulation sign $\sigma$. Transposition reverses $\epsilon$ and exchanges the two products. The positive scalar

$$
 A_\delta(t)=\frac{\sqrt{B_{\delta,+}(\epsilon,t)}
                        +\sqrt{B_{\delta,-}(\epsilon,t)}}2
$$

is independent of $\epsilon$. Project the physical vector with $\Pi$, multiply by $\sqrt3/A_\delta(t)$ and average over both orientations and the full angle circle, obtaining $x_\delta$ in the actual full class span. For either backbone sign the orientation average of its square root divided by $A_\delta$ is exactly one. The residual factors are independent of $\epsilon$, so both signs cancel their backbone inside this same coarse projection. The scalars are bounded and nonzero; duplicate labels at $\delta=1$ merely average the same physical vector.

For a loop the residual factor is $g_\delta=H_e+\beta_\delta S_e(t)$. For an opposite pair it is $\sqrt{g_\delta^2-\gamma_\delta^2J_e^2}$. These factors are at most $b/3=79/225$, and $g_\delta\ge a/3=8/25$. At the null, rationalization bounds the opposite-pair factor's deficit from $g_0$ by $r^2/(12g_0)\le25r^2/96$. Replacing two such factors by their symmetric counterparts costs at most $2(79/225)(25/96)r^2$. The difference of the angle-averaged pure symmetric products at one and zero is $(3r^2/4)\mathbb E S_eS_f$, of absolute value at most $r^2/6$. Hence each coordinate difference obeys

$$
 |(x_1-x_0)_{\rm word}|\le
 \left(\frac16+2\frac{79}{225}\frac{25}{96}\right)r^2
 =\frac{151}{432}r^2<\frac{r^2}{2}.
$$

There are at most $3^6=729$ legal words, so $\|x_1-x_0\|^2\le729r^4/4$. The source cycle witness plane lies inside $\Pi$. Its two normals at zero and one are independent and orthogonal to the respective full spans, so the plane is orthogonal to their full intersection. On its extra-loop profiles the backbone cancellation is exact and the identities of Lemma 41.2 still hold. Thus the intersection-removed vectors have squared norms at least $m_*^2>1/8$. The same line-distance argument yields $1-k(1)^2\le1458r^4$. The separate plane coefficient $25/562448656$ is smaller than $1458r^4$, proving the claimed bound for $\kappa$ as well.

Put $D_1=1458r^4$. Equation (41.5) remains valid at one. Therefore

$$
 C_2(1)\le\frac{pD_1}{7(1-pD_1)}
 =\frac{599907147856}{2124305340444886883}<\frac{2}{49375\cdot100}
 \le\frac{E_{\rm pair}(1)}{100}.
$$

For an elementary rational check, $p<43/1000$ and $D_1<47/10^6$ imply that the middle expression is less than $2021/[7(10^9-2021)]<2/(49375\cdot100)$. $\square$

## 43. Exact count weighting with one global worst angle

**Proposition 43.1 (Normalized exact count laws cannot repair this scalar weight).** For every fixed $0<h\le1$, set $\Delta(h)=1-\kappa(h)^2$ and $D_*=18/390625$. Then

$$
 0<\Delta(h)\le D_*h^2,\qquad
 a_\kappa\le\frac{D_*h^2}{7(1-D_*)}
           <\frac{2}{49375}h^2\le E_{\rm pair}(h).
\tag{43.1}
$$

In one stationary block of length $T$, let $N=\lfloor T/7\rfloor$ and let $J$ be any informative-step count with $0\le J\le N$, under any normalized probability law. In particular this may be the actual endpoint-dependent marked-path law, or its normalized integral under either physical prior. If the only retained overlap factor per informative step is the single full-class $\kappa^2$, then its scalar count-weight average $Q_T=\mathbb E[\kappa^{2J}]$ satisfies

$$
 \kappa^{2N}\le Q_T\le1,\qquad
 0\le-\frac1T\log Q_T\le-\frac{2N}{T}\log\kappa
                                      \le a_\kappa<E_{\rm pair}(h).
\tag{43.2}
$$

*Proof.* The interior constant in (41.4) is smaller than $D_*$, while (42.1) gives exactly $D_*$ at the endpoint. Apply $-\log(1-x)\le x/(1-x)$ and use $\Delta\le D_*h^2$, $h\le1$. The strict rational comparison is $D_*/[7(1-D_*)]=18/2734249<2/49375$. Pointwise, $0<\kappa<1$ and $J\le N$ imply $\kappa^{2J}\ge\kappa^{2N}$. Averaging under a normalized law proves (43.2), without independence of steps or a binomial approximation. $\square$

Thus the exponential rate of this squared count-angle weight is too small even if every step is informative. Using the exact Markov count law while retaining that same single worst angle cannot reach $E_{\rm pair}$ at the zero-floor end of this scalar argument. This statement concerns $Q_T$, not a lower bound on the physical $F$, $K$ or statistical risk. It permits improvements using more precise local overlap factors or coherent information in marked steps; it also leaves the separate Fourier-analytic small-floor bound intact. No unnormalized endpoint mass is inserted into $Q_T$, and no physical state or prior has been replaced.

**Proposition 43.2 (The specific canonical failure lies in the target interval).** With exactly the §39 envelope, define

$$
 v_2=\frac{p(1-\Delta)}{1-p\Delta},\qquad
 s_2=\frac17D_{\rm Ber}(v_2\|p).
$$

For every fixed $0<h\le1$,

$$
 0<s_2\le\frac{D_*^2h^4}{28(1-D_*)^2}
          <\frac{2}{49375}h^2\le E_{\rm pair}(h),\qquad
 \mathcal L(s_2)-s_2=C_2(h)<E_{\rm pair}(h).
\tag{43.3}
$$

*Proof.* Since $0<\Delta<1$ and $0<p<1$, $0<v_2<p$, so strict positivity of Bernoulli relative entropy gives $s_2>0$. Applying $\log x\le x-1$ to its two terms yields

$$
 D_{\rm Ber}(v_2\|p)\le\frac{(v_2-p)^2}{p(1-p)}
              =\frac{p(1-p)\Delta^2}{(1-p\Delta)^2}.
$$

Use $p(1-p)\le1/4$, $\Delta\le D_*h^2$, $1-p\Delta\ge1-D_*$ and $h^4\le h^2$. The strict rational comparison is $D_*^2/[28(1-D_*)^2]=81/1068016799143<2/49375$. The entropy completion in Theorem 39.2 gives the equality in (43.3), and Theorems 41.3 and 42.1 give the final strict inequality. $\square$

This is the particular canonical binomial-envelope minimizer, not a minimizer asserted for the exact marked law. In the open interval its shortfall exceeds $(39999/40000)E_{\rm pair}$, and at the symmetric endpoint it exceeds $(99/100)E_{\rm pair}$. Its location in $(0,E_{\rm pair})$ does not locate it in the residual band left by the separate estimates of §15; no comparison to $c_h$ has been proved here. The full-class constants need not be optimal for restricted prior supports. No lower bound on the original physical floor or error, attained minimax rate, minimax equality, or impossibility of a more informative marked-transfer method follows. Existing endpoint bounds remain available. All prior-uniform floor estimates inherited from §§37–39 keep their stated finite-supply overhead, which is negligible only for $B=o(T)$; the present geometry comparison does not remove that overhead.

## 44. Sources and exact review scope for the physical comparison

The physical model, original spectra and endpoint weights, witness identities, canonical $p,\kappa$ and Perron deficit are reused from §§1, 15, 17, 19 and 35–40 at Theory dev `34b900aec76f4bb7ce3b52ea43657c10575ca253`. The new analytic contribution is the parity-invariant actual-span construction, its quantitative angle lower bound and strict physical comparison, with a separate undirected-parity proof at $h=1$. The comparison and normalized count-law consequence are author derivations; no exhaustive literature search or priority claim is supplied.

The [open-interval author proof](../mps-tilted-rate-physical-comparison-20261204/proof.txt), [separate symmetric endpoint](../mps-tilted-rate-physical-comparison-20261204/endpoint-h1.txt), and [independent Codex audit](../mps-tilted-rate-physical-comparison-20261204/independent/audit.txt) are retained. That audit directly read the pinned canonical source and approves the exact constants on $0<h<1$ and at $h=1$, both monodromy arguments, the two-backbone cancellation, actual intersection removal, the separate local plane scheme and pair-rate lower bound. It did not review the later short addendum. The author proof's contemporaneous statement that it had no independent review predates this audit.

The [author exact verifier](../mps-tilted-rate-physical-comparison-20261204/verify.py) was actually replayed and passed 127 checks; the [independent exact checker](../mps-tilted-rate-physical-comparison-20261204/independent/independent_check.py), importing no author code, was actually replayed and passed 30 grouped checks. Their [author results](../mps-tilted-rate-physical-comparison-20261204/verification.json) and [independent results](../mps-tilted-rate-physical-comparison-20261204/independent/independent-results.json) retain input hashes and rational constants. They exhaust the 729 rooted seven-edge words, find the 21-word interior sector and 168-word coarse endpoint sector, reconstruct all 36 witness planes across nine endpoint sectors, and check the norm identities, canonical probability and strict rational rate comparisons. Enumeration corroborates these calculations; it does not replace the continuum monodromy, span, averaging or projector proofs.

The [uniform-angle addendum](../mps-tilted-rate-physical-comparison-20261204/uniform-angle-limit.txt) has a separate [delivery-owner analytic audit](../mps-tilted-rate-physical-comparison-20261204/addendum-audit.txt), checking the normalized exact-count-law inequality, KL bound and strict location $s_2\in(0,E)$. Its [separate exact checker](../mps-tilted-rate-physical-comparison-20261204/check-addendum.py) was run successfully with eleven rational checks, retaining [results and input hashes](../mps-tilted-rate-physical-comparison-20261204/addendum-check-results.json). This additional review is by the delivery owner, not an additional independent agent or an extension attributed to the earlier reviewer. The original independent audit's absence of a general marked-transfer obstruction is consistent with the narrower obstruction in Proposition 43.1, which fixes the one global scalar angle.

This source publication claims analytic partial results and the limited certificate obstruction above. It claims no Lean/kernel verification, frozen declaration, official mathematical acceptance or attained statistical rate. Repository acceptance checks are distinct from mathematical verification. Statistical priors are never replaced by the auxiliary angle averages used only to produce span vectors.

## 追加锚（本行以下为增补区）

## 45. The full common-floor band at sufficiently small fixed contrast

Retain the original physical experiment of §§1, 13–15 and 35. Put
$r=1/75$, $P=\mathbf1\mathbf1^{\mathsf T}/3$, $Q=I-P$ and

$$
 M(W,\delta)=P+rQ+r(uv^{\mathsf T}+\delta vu^{\mathsf T}),
 \qquad W=(u,v)\in O(2),\qquad \delta\in\{0,h\}.
$$

Here $W$ ranges over ordered orthonormal frames of $\mathbf1^\perp$,
including both complete orientation circles. The physical tensors are
$\sqrt{M_{ij}}\,|i\rangle\langle j|$, in the column-transition convention.
The entry band is $[a/3,b/3]$, with $a=24/25$, $b=79/75$; length-one
injectivity and the parent-gap lower bound $41/81$ remain those of §1.
A deterministic supply $\mathcal S=(\ell_1,\ldots,\ell_B)$ has positive
integer lengths and $T=\sum_b\ell_b$. These are true independently
stationary preparations. Under each hypothesis a single frame is shared
across every block. The two hypothesis frames have independent Borel
probability priors, allowing atomic, singular and supply-dependent priors.
No frame is resampled within a supplied state.

For a true endpoint tuple $z=((i_b,j_b))_{b=1}^B$, use the actual vector
$v_{M,z}=\bigotimes_bv_{M,i_b,j_b}^{(\ell_b)}$, whose legal-path coordinate
in one block is $3^{-1/2}\prod_{k=1}^{\ell_b}\sqrt{M_{x_kx_{k-1}}}$.
Consequently

$$
 \|v_{M,i,j}^{(\ell)}\|^2=(M^\ell)_{ij}/3,\qquad
 C_z(t,u)=\prod_b\frac{(G(M_0(t),M_h(u))^{\ell_b})_{i_bj_b}}3,
 \qquad G(M,N)_{ij}=\sqrt{M_{ij}N_{ij}}.
 \tag{45.1}
$$

There is one stationary factor $1/3$ per true block. Write
$A=\bigoplus_z\int|v_{M,z}\rangle\langle v_{M,z}|\,d\pi_0(M)$ and
$\mathsf B=\bigoplus_z\int|v_{N,z}\rangle\langle v_{N,z}|\,d\pi_1(N)$;
both have trace one. Use their original positive sector eigenpairs
$(\lambda_i,a_i)$ and $(\mu_j,b_j)$, including their true sector masses.
With $x_{zij}=\lambda_i+\mu_j$ and
$w_{zij}=\lambda_i\mu_j|\langle a_i,b_j\rangle|^2$, retain exactly

$$
 \begin{aligned}
 E=E_{\rm pair}(h)&=-2\max_{M\in\mathcal M_0,N\in\mathcal M_h}
                        \log\rho(G(M,N)),\\
 F_{\mathcal S}(q)&=\sum_{z,i,j}w_{zij}\frac{q^2}{(x_{zij}+q)^2},\qquad
 K_{\mathcal S}=\sum_{z,i,j}\frac{w_{zij}}{x_{zij}}
              =\int_0^\infty F_{\mathcal S}(q)\,\frac{dq}{q^2}.
 \end{aligned}
 \tag{45.2}
$$

The scalar $q$ is common to the entire trace-one experiment. All logarithms
are natural. Angle coordinates below parametrize physical circles once,
as in the angular chart displayed in §13; simultaneous frame signs
are identified in this parametrization.

**Theorem 45.1 (Existential interval of fixed contrasts).** There is
$h_*>0$ such that for every fixed $0<h<h_*$ and every deterministic
sequence with $B=o(T)$, uniformly in both allowed priors and in
$0\le s\le E_{\rm pair}(h)$,

$$
 F_{\mathcal S}(e^{-sT})
 \le \exp[-(E_{\rm pair}(h)+s)T+O_h(B+\log(T+1))].
 \tag{45.3}
$$

If the alternative prior is physical Haar, the stronger upper exponent
$E_{\rm pair}(h)+2s$ holds on the same interval, with any null prior.
For both physical Haar priors, with equal weights on the two orientations,

$$
 \begin{aligned}
 \log F_{\mathcal S}(e^{-sT})
     &=-(E_{\rm pair}(h)+2s)T+O_h(B+\log(T+1)),
                          &&0\le s\le E_{\rm pair}(h),\\
 K_{\mathcal S}&=\exp[-E_{\rm pair}(h)T+O_h(B+\log(T+1))],\\
 \lim_{T\to\infty}-T^{-1}\log R_{\rm minimax}(\mathcal S)
     &=E_{\rm pair}(h).
 \end{aligned}
 \tag{45.4}
$$

The grouped real square-root binary POVM of Proposition 14.1, formed from
the two physical Haar mixtures on the original supplied edges, attains
the last exponent. The energy upper bound at that exponent also holds
for every pair of allowed priors. The minimax assertion is for the full
physical families; it is not a claim of an exact Bayes exponent for every
singular prior pair.

This resolves the original lower/intermediate band for a nonempty
neighborhood of **fixed** positive contrasts. No numerical value of
$h_*$ is supplied. No arbitrarily prescribed larger contrast, the
symmetric endpoint $h=1$, positive-density segmentation, or all-contrast
minimax equality is resolved by this theorem. In particular $h$ is never
replaced by a sequence $h_T$.

## 46. A reconstruction with a uniform remainder proportional to hT

The new point is a uniform refinement of §15's reconstruction. There
exist $C,\gamma,\beta_0,h_0>0$, independent of $h$, such that for
$0<h\le h_0$, $B\le\beta_0hT$ and all $q>0$,

$$
 F_{\mathcal S}(q)\le\frac{C(T+1)}h e^{-ET+CB}
       \bigl(q^m+e^{-\gamma hT}\bigr),
 \qquad
 m=\begin{cases}1&\text{arbitrary priors},\\
                 2&\text{physical Haar alternative}.
   \end{cases}
 \tag{46.1}
$$

A fixed domination $\pi_1\ge\kappa H_h$ gives $m=2$ with an additional
factor depending on $\kappa^{-1}$. This is domination as measures;
full support alone is insufficient. The same two powers hold for the
unregularized cumulative cross energy with cutoff $\mu_j\le q$, hence
also for $x_{zij}\le q$. Proofs of the reconstruction and its spectral
use follow, including the uniformity at $h=0$.

**Geometry and curvature.** For physical angles on one orientation write
$L_c(t,u;h)=\log\rho(G(M_0(t),M_h(u)))$ and
$L_a(u,v;h)=\log\rho(G(M_h(u),M_h(v)))$. They extend holomorphically
to common complex neighborhoods of the real angle tori and $h=0$.
The positive square-root entry branches extend there; the simple Perron
root and its logarithm stay isolated on a smaller common neighborhood.
Compactness supplies a uniform gap for the remaining transfer spectrum.

At $h=0$, $L_c(t,u;0)\le0$, with equality only at $u=t$ in the same
physical orientation. Indeed equality in stochastic affinity requires
identical transition matrices. The physical angular orbit is injective
and its tangent is nonzero. At the diagonal the second angular derivative
is minus one quarter of the stationary Fisher quadratic of that tangent,
so it is strictly negative, uniformly in $t$. The opposite orientations
have distinct nonzero skew parts and a fixed negative maximum. A compact
gap away from a fixed diagonal arc and the uniform analytic implicit
function theorem therefore give, for small $h\ge0$, a unique global
maximizing angle $u_0(t,h)$ in the matching orientation, analytic in
local coordinates, with $u_0(t,0)=t$ and $u_0-t=O(h)$. Strict concavity
on a smaller arc and the compact gap on its complement exclude further
maxima uniformly. The same construction applies to the other null
orientation.

Put $d_c=-\partial_u^2L_c(t,u_0;h)$ and
$d_a=-\partial_v^2L_a(u_0,u_0;h)$. The estimates used here from
(15.5)–(15.6), with $p=r/2$ and $w=p(1+h)$, are

$$
 \begin{gathered}
 d_c\ge pw/5,\qquad d_a-d_c\ge(2/5)pwh,\\
 (47/100)w^2\le d_a\le(53/100)w^2.
 \end{gathered}
 \tag{46.2}
$$

They apply at every fixed-null maximizing angle, rather than just a
maximizing pair over both frames. To check the required hypothesis,
that angle costs no more than its common-frame trial. The two sides of
(15.5) then imply
$\|M_0(t)-M_h(u_0)\|_F^2\le(b^2/a^3)r^2h^2<(6rh/5)^2$.
This is precisely the distance condition in (15.6). The bounds on $d_a$
are the self-diagonal estimate in its proof. Thus, for
$\alpha=1-d_c/d_a$, the quotient $\beta(t,h)=\alpha/h$ has a removable
analytic singularity at zero, because $d_c(t,0)=d_a(t,0)$. After shrinking
$h_0\le1$,

$$
 20/53\le\beta(t,h)\le C,\qquad 0\le h\le h_0.
 \tag{46.3}
$$

The lower bound follows from
$\beta\ge40/[53(1+h)]$; the upper bound follows from analytic division
and compactness. This supplies the uniform control missing from an
unspecified fixed-$h$ constant $c_h$.

**Rescaled matching phase.** Fix $t$ temporarily and suppress it. The
implicit equation

$$
 \partial_wL_a(w,v_h(w);h)=\partial_wL_c(t,w;h)
 \tag{46.4}
$$

has a solution on a fixed complex neighborhood of $u_0$, since its
$v$ derivative at $(u_0,u_0)$ is $d_a>0$. It satisfies
$v_h(u_0)=u_0$ and $v_h'(u_0)=\alpha$. At $h=0$ it is identically
$v_0(w)=t$, by the symmetry $L_a(w,t;0)=L_c(t,w;0)$.
Consequently $q_h(U)=(v_h(u_0+U)-u_0)/h$ extends analytically across
zero, has $q_h(0)=0$ and derivative $q_h'(0)=\beta$. The uniform
inverse function theorem and (46.3) give a fixed disc and analytic maps

$$
 u_h(X)=u_0+q_h^{-1}(X),\qquad v_h(u_h(X))=u_0+hX.
 \tag{46.5}
$$

Their needed derivatives are uniformly bounded, including at $h=0$.
A fixed real $X$ interval maps to an alternative $u$ arc of fixed
positive radius. The synthesis variable $v=u_0+hY$ instead lies on an
$h$-sized arc. These are two different coordinates.

Let $c_h(w)=L_c(t,w;h)-L_c(t,u_0;h)$ and set

$$
 \begin{aligned}
 \widehat j_h(Y)
 &=\frac{L_a(u_h(Y),u_0+hY;h)-c_h(u_h(Y))}{h},\\
 \phi_h(X,Y)
 &=\frac{L_a(u_h(X),u_0+hY;h)-c_h(u_h(X))}{h}
       -\widehat j_h(Y).
 \end{aligned}
 \tag{46.6}
$$

The numerators vanish identically at $h=0$, so division by $h$ is
holomorphic on fixed polydiscs. Differentiating the matching equation
gives exact identities

$$
 \begin{gathered}
 \phi_h(X,X)=\partial_Y\phi_h(X,X)=0,\qquad
 \widehat j_h(0)=\widehat j_h'(0)=0,\\
 \widehat j_h''(0)=d_c/\beta,\qquad
 \partial_Y^2\phi_h(0,0)=-d_a/\beta.
 \end{gathered}
 \tag{46.7}
$$

For clarity, $\widehat j_h'(Y)=\partial_vL_a(u_h(Y),u_0+hY;h)$.
At zero its next derivative is $d_a/\beta-hd_a=d_c/\beta$;
the phase derivative is $-hd_a-d_c/\beta=-d_a/\beta$.
The cancellations use $\alpha=h\beta=1-d_c/d_a$. Thus (46.7)
remains nondegenerate at $h=0$; it is not a quadratic approximation.
On smaller fixed polydiscs one can write

$$
 \begin{gathered}
 \phi_h(X,Y)=-(Y-X)^2H_h(X,Y)=-\zeta_h(X,Y)^2,\\
 \zeta_h=(Y-X)\sqrt{H_h},\qquad
 \partial_Y\phi_h=(Y-X)k_h(X,Y),\\
 |k_h|\ge c>0,\qquad \partial_Y\zeta_h\ge c>0
       \quad\text{on real arguments},\qquad
 \widehat j_h(Y)\ge cY^2\quad(|Y|\le d).
 \end{gathered}
 \tag{46.8}
$$

The square-root branch of $H_h$ is positive on the real diagonal.
Choose an ambient polydisc containing $|X|\le3d$, $|Y|\le2d$;
all choices are uniform in $t$, orientations and $0\le h\le h_0$.
For real $|X|\le d/2$, both $|\zeta_h(X,\pm d)|$ are bounded below
by a positive constant. The effective large parameter is $\tau=hT$.

**Uniform amplitudes and analytic reconstruction.** The normalized powers
$G^\ell/\rho(G)^\ell$ have holomorphic entries with uniformly bounded
modulus, reciprocal and logarithmic first derivatives, for all
$\ell\ge1$ and $h$ near zero. To justify this uniformly, the Perron
projector has positive entries on the compact real family and remains
nonvanishing on a smaller complex neighborhood. A spectral contour
bounds the remaining normalized powers geometrically. The finitely many
shorter powers stay nonzero after another common shrinking, by their
positive real entries. Cauchy's estimates give the derivative bounds.
Thus, with $J_z(u,v)$ the actual alternative-to-alternative kernel, put

$$
 \begin{aligned}
 b_z(X)&=e^{-TL_c(t,u_h(X);h)}C_z(t,u_h(X)),\\
 a_z(X,Y)&=e^{-TL_a(u_h(X),u_0+hY;h)}J_z(u_h(X),u_0+hY).
 \end{aligned}
$$

They satisfy $|a_z|+|a_z^{-1}|+|b_z|\le Ce^{CB}$ and
$|\partial_Ya_z/a_z|\le CB$ on the fixed domains. The $Y$ chain
rule contributes a factor $h$, which can be discarded for $h\le1$;
there is no $T/h$ derivative loss. Only true blocks contribute to $B$.

On $I=[-d,d]$ define

$$
 \begin{aligned}
 f_0(X,Y)&=\sqrt{\tau/\pi}\,b_z(X)\partial_Y\zeta_h(X,Y)/a_z(X,Y),\\
 Q_f(X,Y)&=\frac{f(X,Y)-f(Y,Y)}{\partial_Y\phi_h(X,Y)},\qquad
 \mathcal Rf=\partial_YQ_f+(\partial_Ya_z/a_z)Q_f.
 \end{aligned}
 \tag{46.9}
$$

The quotient extends holomorphically across $X=Y$. In supremum norms
on $|X|\le3d$, $|Y|\le\rho$, for $3d/2\le\rho'<\rho\le2d$,

$$
 \|\mathcal Rf\|_{\rho'}
    \le C\bigl((\rho-\rho')^{-1}+B\bigr)\|f\|_\rho.
 \tag{46.10}
$$

Indeed $X-Y$ stays away from zero on $|X|=3d$, $|Y|\le2d$.
Division there costs a fixed constant; the maximum principle in $X$
extends the quotient bound throughout the disc. One Cauchy estimate in
$Y$ gives the displayed loss. This argument also controls the diagonal
$f(Y,Y)$ since its $X$ argument remains inside $|X|\le2d$.

The real Gaussian substitution $Z=\zeta_h(X,Y)$ gives, uniformly on
$|X|\le d/2$,

$$
 \int_I e^{\tau\phi_h}a_zf_0\,dY
     =b_z(X)+O(\sqrt\tau e^{CB-\delta_0\tau}).
 \tag{46.11}
$$

The two omitted Gaussian tails start a fixed distance from zero.
For any holomorphic $f$, exact integration by parts gives

$$
 \begin{aligned}
 \int_I e^{\tau\phi_h}a_zf\,dY
 &=\int_I e^{\tau\phi_h}a_z f(Y,Y)\,dY
   +\tau^{-1}[e^{\tau\phi_h}a_zQ_f]_{-d}^{d}\\
 &\quad-\tau^{-1}\int_Ie^{\tau\phi_h}a_z\mathcal Rf\,dY.
 \end{aligned}
 \tag{46.12}
$$

Choose small positive $\epsilon,\beta_0$, independent of $h$, with
$\beta_0\le\epsilon/4$ and $C'(\epsilon+\beta_0)\le1/2$, where
$C'$ includes the fixed radius loss in (46.10). If $B\le\beta_0\tau$,
$n=\lfloor\epsilon\tau\rfloor\ge1$ because $B\ge1$. Equal radius
decrements totaling $d/2$ yield

$$
 \|(-1/\tau)^k\mathcal R^kf_0\|_{3d/2}
       \le2^{-k}C\sqrt\tau e^{CB},\qquad 0\le k\le n.
 \tag{46.13}
$$

Set $d_z(t,Y)=\sum_{k=0}^{n-1}(-1/\tau)^k(\mathcal R^kf_0)(Y,Y)$.
Iteration of (46.12) gives

$$
 \begin{aligned}
 |d_z(t,Y)|&\le C\sqrt\tau e^{CB},\\
 \int_I e^{\tau\phi_h}a_zd_z(t,Y)\,dY
   &=b_z(X)+O(\sqrt\tau e^{CB-\delta\tau}).
 \end{aligned}
 \tag{46.14}
$$

Here the last integral has the factor $2^{-n}$, and the boundary terms
form a geometric sum times a fixed-distance exponential from (46.8).
The constants are uniform at $h=0$ in the rescaled coordinates.

Multiplying by $e^{TL_c(t,u_h(X);h)}$ reconstructs $C_z$ on the central
$u$ arc by integrating the actual $J_z$ against
$e^{TL_c(t,u_0;h)}e^{-\tau\widehat j_h(Y)}d_z(t,Y)\,dY$ at
$v=u_0+hY$. Conversion to physical Haar probability costs $C/h$.
Extend this coefficient by zero off its $h$-sized arc and off its
orientation. It is real and measurable in all labels.

For completeness this gives a simultaneous reconstruction on both full
alternative circles. Outside the central $u$ arc, $u$ stays a fixed
positive distance from $u_0$. The direct cross kernel loses a fixed
transfer exponent relative to its maximum, by the compact gap above.
After decreasing $h_0$, all synthesis points $v=u_0+hY$ stay within
half that distance of $u_0$, so $L_a(u,v;h)$ is bounded above by a fixed
negative constant there. Also $\widehat j_h\ge0$. Opposite orientations
have a fixed negative transfer exponent for both kernels. These fixed
losses dominate a fixed multiple of $hT$ after another shrinking of
$h_0$. On the central arc use (46.14). Since
$L_c(t,u_0;h)\le-E/2$, the global identity is

$$
 \begin{aligned}
 C_z(t,u)&=\int D_z(t,v)J_z(v,u)\,dH_h(v)+R_z(t,u),\\
 |D_z(t,v)|&\le C\sqrt{T/h}\,e^{-ET/2+CB},\\
 |R_z(t,u)|&\le C\sqrt{T/h}\,e^{-ET/2+CB-\delta hT}.
 \end{aligned}
 \tag{46.15}
$$

All constants here are uniform for $0<h\le h_0$. Haar is only the
auxiliary synthesis measure in this kernel identity. Neither statistical
prior has been changed. The fixed central arc, the $h$-sized synthesis
arc and the parameter $hT$ account explicitly for the degeneration of
the original coordinates.

## 47. The original spectra, full energy and Haar POVM

In the actual probability label spaces let $U_z,V_z$ be null and
alternative synthesis maps and $V_z^H$ alternative Haar synthesis.
Equation (46.15) factors the cross operator as
$C_z=X_zV_z+R_z$, where $X_z=D_z(V_z^H)^*$. The Haar sector mass is
at most one, so $\|X_z\|_{\rm HS}\le\|D_z\|_{\rm HS}$.
Pointwise uniform estimates give Hilbert–Schmidt bounds for arbitrary
probability label measures, including atoms and supply-dependent
singular measures. In positive singular bases the reconstructed entries
carry $\sqrt{\mu_j}$. The original floor therefore costs at most

$$
 \frac{q^2\mu_j}{(\lambda_i+\mu_j+q)^2}\le q/4.
 \tag{47.1}
$$

For a Haar alternative the factorization is $C_z=D_zJ_z+R_z$ on
that label space, so the entries instead carry $\mu_j$, and
$q^2\mu_j^2/(\lambda_i+\mu_j+q)^2\le q^2$.
A dominating alternative measure uses $D_z(dH_h/d\pi_1)$ and its
squared norm increases by at most $\kappa^{-1}$. The floor contracts
the remainder in every case. Apply the Hilbert–Schmidt triangle
inequality, square and sum over $9^B$ true tuples. Absorbing that
exponential count into $CB$ proves (46.1), with a uniform
$\gamma>0$. For the cumulative cutoff $\mu_j\le q$, use instead
$\mu_j\le q$ or $\mu_j^2\le q^2$ before summing. No compressed or
separately normalized spectrum enters the argument.

To compare the remainder to the pair cost, (15.5) at a common-frame
trial gives, for $0<h\le1$,

$$
 0<E(h)\le\frac{2d_0h^2}{1-d_0h^2}\le C_Eh^2,
 \qquad d_0=\frac{79}{3110400},\quad C_E=\frac{158}{3110321}.
 \tag{47.2}
$$

Strict positivity follows from compact disjointness of the two matrix
classes. Choose $h_* =\min\{h_0,\gamma/(4C_E)\}>0$.
For every fixed $0<h<h_*$, $\gamma h\ge4E(h)$. At
$q=e^{-sT}$, $0\le s\le E(h)$, the remainder in (46.1) is at most
$q$ in the arbitrary-prior case and at most $q^2$ in the Haar case.
For every $B=o(T)$ the condition $B\le\beta_0hT$ eventually holds
at that fixed $h$. The prefactor is
$\exp[O_h(B+\log(T+1))]$, uniformly in priors and $s$.
This proves (45.3) and the Haar upper bound throughout the original
closed band. It uses a fixed $h$ chosen before $T$ grows.

For the matching Haar lower bound, take arcs of radius $(T+1)^{-1}$
about an attaining physical pair in their attaining orientations.
They have joint Haar mass at least $c_h(T+1)^{-2}$. Positivity,
the uniform real Lipschitz bound for the Perron log and the normalized
transfer lower bound in even one true tuple give

$$
 \operatorname{Tr}(A\mathsf B)
       \ge e^{-ET-O_h(B+\log(T+1))}.
 \tag{47.3}
$$

As $x_{zij}+q\le3$ for $q\le1$, one has
$F(q)\ge q^2\operatorname{Tr}(A\mathsf B)/9$. This proves the
first equality in (45.4), including $s=0$ and $s=E$.

For the full energy, the rank of either original sector mixture is
at most $\binom{T+8}{8}$: amplitudes in that tuple depend on the legal
path through its nine aggregate directed-edge counts. Put
$D_T=9^B\binom{T+8}{8}$. The weight bound
$\lambda_i\mu_j/(\lambda_i+\mu_j+q)^2\le1/4$ and Bessel imply
$F(q)\le D_Tq^2/4$. Integrating it on $0<q<q_0=e^{-ET}$ costs
$D_Te^{-ET}/4$. On $q_0\le q\le1$ use (46.1) with $m=1$,
which is available for every prior pair. Its integral is bounded by

$$
 \frac{C(T+1)}h e^{-ET+CB}
       \left[ET+e^{-(\gamma h-E)T}\right].
 \tag{47.4}
$$

Above one, use the original physical Perron-power bound
$F(q)\le\operatorname{Tr}(A\mathsf B)\le4^{-B}e^{-ET}$.
Together these prove
$K_{\mathcal S}\le e^{-ET+O_h(B+\log(T+1))}$ for all priors.
For both Haar priors $x_{zij}\le2$, so (47.3) gives
$K\ge\operatorname{Tr}(A\mathsf B)/2$, proving its matching rate.

The actual binary effects are, on the joint physical support,

$$
 (A+\mathsf B)^{-1/2}A(A+\mathsf B)^{-1/2},\qquad
 (A+\mathsf B)^{-1/2}\mathsf B(A+\mathsf B)^{-1/2}.
 \tag{47.5}
$$

Complete the first by the orthogonal-complement projector. They are real,
positive and sum to the identity. Proposition 14.1's grouped-square-root
argument gives equal-weight Bayes error at most $4K$. To recall the
constant, with $W=[U,V]$, $H=W^*W$ and
$D=\operatorname{diag}(U^*U,V^*V)$ on their finite positive supports,
the squared derivative norm of $\sqrt{(1-t)D+tH}$ is at most
$2K/(1-t)$. Integration gives
$\|\sqrt H-\sqrt D\|_{\rm HS}^2\le8K$. The two off-diagonal blocks
contribute equally, and one has squared norm equal to this POVM's
Bayes error, giving $4K$.

Conversely, for any binary null effect $P_0$, split
$\langle a_i,b_j\rangle$ through $P_0$ and $I-P_0$.
Weighted Cauchy–Schwarz bounds each contribution to $K$ by
$\mu_j|\langle a_i,P_0b_j\rangle|^2+
 \lambda_i|\langle a_i,(I-P_0)b_j\rangle|^2$.
Bessel and $P_0^2\le P_0$, $(I-P_0)^2\le I-P_0$ give
$K\le\operatorname{Tr}(\mathsf BP_0)+\operatorname{Tr}(A(I-P_0))$.
Every binary test therefore has Haar Bayes error at least $K/2$.
For the two physical Haar mixtures the linear Loewner comparison in
§14 bounds the worst conditional error of (47.5) by
$C_h(T+1)K$. That comparison applies to the actual supplied amplitude
curve with its true block factors; no retained-spectrum trace is dropped.
These upper and lower bounds prove the minimax equality in (45.4).
The analytic synthesis integral is a proof device, not a measurement or
a change of physical supply.

## 48. Sources, independent audit and exact scope

The source for this continuation is the 6 December 2026 author proof
*A fixed small-contrast theorem for the original continuous O(2) MPS*,
`crossdomain-dec06-round6/mps/proof.txt`, SHA-256
`d5fc6ad58fed24296636e89053f5ddbb5fcb74bbdac0160c4e12687ae17d0392`.
The present delivery audit independently checks the uniform parameter
division, inverse coordinates, phase curvatures, analytic norm loss,
global remainder, original spectral multipliers, full energy integral,
Haar lower bound and physical binary POVM. The explanatory coordinate
and boundary details above make the same argument explicit; they do not
assert a numerical contrast threshold or broaden its hypotheses.

The immutable shared sources read for the audit are Theory
`444aee2651634abe445811f9c7ef23bff1e2ff99`, this volume through §44,
and main `7b158d30298b7d438733499abd5f8163f45beabb`. In Theory, §§1,
13–15 supply the physical amplitudes, Perron estimates, curvature
inequalities (15.5)–(15.6), rank bound, grouped POVM and Haar comparison.
The prior reconstruction of *The linear small-floor gain for the
stationary O(2) edge MPS*, recorded in §§15–18 and Theory #198, is
reused. The new contribution is its uniform extension through $h=0$
after dividing the matching coordinate by $h$, with effective parameter
$hT$ and remainder exponent $\gamma hT$. Comparing this with
$E(h)=O(h^2)$ gives the fixed-contrast band closure. Analytic continuation
and integration by parts are prior methods, not claimed inventions.

The earlier proof sources also retain their separate roles:
`mps-continuous-gram-exponent-frontier/proof.txt` supplies the continuous
seven-edge Gram frontier;
`mps-minimax-cross-gram-full-exponent/proof.txt` supplies the original
regularized Sylvester quantity and grouped-test argument;
`mps-small-tilt-physical-overlap-20261201/proof.txt` supplies the physical
finite-supply comparison; and
`mps-sparse-small-tilt-linear-20261202/proof.txt` supplies the preceding
fixed-$h$ analytic reconstruction. These are earlier contributions,
not new results of this continuation. The author additionally names the
later small-exponent and marked-transfer investigations
`next-mps-small-exponent-20261204` and
`next-mps-joint-marked-transfer-20261204`; no failed certificate from
those investigations is promoted to a physical lower bound here.

The earlier *An enlarged upper interval for the stationary O(2) MPS
denominator band*, `mps-intermediate-denominator-band-20261202/proof.txt`,
is already represented by §§19–21 (Theory #211). The
`mps-small-tilt-lower-band-next/proof.txt` physical singleton separation
was also read: it has $B/T\to s/L>0$ and does not refute this theorem's
$B=o(T)$ assertion. The later two-tail, projected-angle, count-resolved
and physical-comparison contributions of §§35–44 remain prior results.
In particular Proposition 43.1 is a failure of a single scalar
worst-angle certificate, not a physical impossibility theorem. The
present argument retains the coherent kernel and invokes no patternwise
Perron replacement, angular grid, iid finite-frame substitute, or
weakened stationary supply.

At the exact main pin,
`Library/Quantum/montanaro2007distinguishability.md` records Montanaro's
individual-label square-root Gram bounds. They are background, not the
continuous grouped-denominator theorem. The related
`D5/S3/Combinatorics/Graph/Pressure/MarkovAdditiveGlobal.lean`
(`perronVector_spec`, `globalDoob_stochastic`),
`D5/S3/Combinatorics/Graph/LegalWords/ConditionalBornFisher.lean`
(`normalizer_eq_power`, `endpoint_power_formula`) and
`D5/S3/Quantum/Algebra/StationaryGramRank.lean` concern respectively
row-convention Perron/Doob theory, a Boolean legal-word model, and a
finite recurrence/rank problem. None is represented as a formalization
of this physical continuum theorem.

The author names Milán Mosonyi, Zsombor Szilágyi and Mihály Weiner,
*On the error exponents of binary state discrimination with composite
hypotheses*, arXiv:2011.04645v2 (12 May 2021), IEEE Transactions on
Information Theory 68(2), 1032–1067 (2022). Its finite-pure-collection
Theorem IV.15 uses a smallest Gram eigenvalue eventually above $1/2$;
that hypothesis is not assumed for this continuous family. The author's
contemporaneous external-version and request-#1241 checks are source
context, not a fresh external-status certification by this delivery.
No exhaustive literature priority claim is made.

The author's retained native verifier reports 56 passed algebra and
immutable-source-receipt checks. This delivery additionally performs a
separate lightweight exact-rational/source/package check without
importing the author verifier. Finite algebra corroborates the analytic
proof; neither set of checks establishes uniform analytic compactness
by computation. The independent analytic audit is the present delivery
worker's review, not an additional dispatched reviewer. No Lean/kernel
verification, build, frozen declaration, official acceptance, Git change,
worktree, heavy computation or external publication is claimed.
The unresolved scope remains arbitrary larger fixed $h$, including
$h=1$, and supplies outside the stated sublinear-boundary consequence.

## 追加锚（本行以下为增补区）

## 49. Exact alternative-dark detection at the symmetric endpoint

Retain the physical model, column-transition convention, original sector
masses and common scalar floor of §§1, 13–15 and 45. Throughout this
continuation the contrast is the fixed endpoint h=1. Thus

    r=1/75,  a=24/25,  b=79/75,
    M(W,δ)=P+rQ+r(uvᵀ+δvuᵀ),

where W=(u,v) ranges over both complete O(2) orientation circles. The
alternative M(W,1) is symmetric; its orientation labels have their single
physical image. Each hypothesis uses one frame throughout all supplied
blocks. Its frame is independent of the other hypothesis's frame. The
physical tensors, length-one injectivity and parent-gap lower bound 41/81
are unchanged. All logarithms below are natural.

Let c_j and a_j be the two oriented triangle words starting and ending
at vertex j. On three consecutive edges of one true stationary block put

    D₃ = (1/2) Σ_j |c_j-a_j⟩⟨c_j-a_j|.                 (49.1)

The six words are distinct, so D₃ is an orthogonal projection. A symmetric
transition has equal amplitudes on each triangle and its reverse.
Consequently (49.1) annihilates every alternative bridge vector, pointwise
in its frame and endpoints.

**Theorem 49.1 (Exact physical click probability).** For a Jordan null
matrix M=M(W,0), write its symmetric off-diagonal entries as x,y,z and
the magnitude of its cyclic skew entries as c=r/(2√3). With the two
circulation products labelled in decreasing order, put

    F₊=(x+c)(y+c)(z+c),  F₋=(x-c)(y-c)(z-c).

The null click probability on the trace-one stationary three-edge state is

    d(W)=(√F₊-√F₋)²/2.

Its exact minimum over all physical null frames is

    d_min=(U-√(U²-Δ²))/2,
    U=180149/2531250,
    Δ²=29986576/4805419921875.                         (49.2)

The minimum is attained by actual null frames. Moreover

    d_min ≥ d₀ := 202612/9244546875,
    c₃ := -log(1-d_min)/3 > d₀/3.
                                                               (49.3)

**Proof.** In endpoint sector (j,j), the squared norm removed by (49.1)
is (√F₊-√F₋)²/6. The factor 1/3 is the original stationary factor.
Summing the three sectors proves the click formula.

An angular coordinate on the symmetric part of the null circle gives

    x_k=(1-r)/3+(r/3)cos(t+φ_k),
    {φ_k}={0,2π/3,-2π/3}.

Hence

    x+y+z=1-r,
    xy+yz+zx=(1-r)²/3-r²/12,
    F₊-F₋=2c(xy+yz+zx+c²)=r(1-r)²/(3√3)=Δ.

Changing orientation exchanges the actual circulation products, leaving
d unchanged. Put U(W)=F₊+F₋. Then
d(W)=[U(W)-√(U(W)²-Δ²)]/2, which decreases strictly with U(W). The identity

    xyz=(1-r)³/27-(1-r)r²/36+r³cos(3t)/108

gives

    max_W U(W)=2[(1-r)³/27+(1-r)r²/18+r³/108]=U.

The maximum occurs at cos(3t)=1 on the physical circle, proving (49.2)
and attainment. Finally,

    d(W)=Δ²/[2(√F₊+√F₋)²] ≥ Δ²/[4(F₊+F₋)].

Use xyz≤((1-r)/3)³ and c²=r²/12 in F₊+F₋=2xyz+2c²(x+y+z).
This yields

    d(W) ≥ r²(1-r)³/[8((1-r)²+9r²/4)]=d₀.

Since d_min>0, -log(1-d_min)>d_min. This proves (49.3). □

**Proposition 49.2 (Minimal length in the alternative-dark direction).**
On one or two consecutive edges of a true block, no positive effect can
annihilate every actual h=1 alternative and have positive probability on
a null frame. Thus three is the minimum block length for this direction
of exact darkness.

**Proof.** The one-edge alternative has positive mass in every one-edge
endpoint sector. For two edges, consider the three middle-vertex
coordinates in each fixed endpoint sector. In a diagonal sector (i,i)
the alternative amplitude functions, apart from the common stationary
factor, are N_ii,N_ij,N_ik. Their harmonic coefficient vectors have three
equally spaced phases and equal nonzero amplitude. The kernel of these
harmonic coefficients consists of equal coefficients. Their constants
sum to [(1+2r)+2(1-r)]/3=1, so no nonzero linear relation remains.

For unequal endpoints i,j, the coordinate functions are

    √(N_ii N_ij),  √(N_jj N_ij),  √(N_ik N_kj),

where k is the third vertex. The six effective symmetric entry functions
are three diagonal and three off-diagonal functions. At each of three
equally spaced phases, their constants are (1+2r)/3 and (1-r)/3;
their cosine amplitude is 2r/3. Both constants exceed that amplitude.
As Laurent functions of z=e^{it}, their zeros are simple: the two zeros
of C+Acos(t+φ) lie on the ray -e^{-iφ} with reciprocal positive radii.
Different phases give different rays. On a fixed ray, the two different
constants give different radii. Thus all twelve zeros are distinct.
Analytic continuation around one zero changes just the associated
square-root sign. The three displayed products have different sign
characters. Applying these sign changes to an alleged linear relation
isolates each coefficient, which must vanish.

The actual alternative bridge vectors therefore span each of the nine
three-dimensional endpoint sectors, hence the entire 27-dimensional
legal two-edge path space. Zero expectation of a positive effect implies
that the effect annihilates each supported vector, and therefore this
whole span, even if the effect mixes endpoint sectors. Null states are
supported there as well. Equation (49.1) completes minimality. □

## 50. Exact transfer on an arbitrary physical segmentation

Let S=(ℓ₁,…,ℓ_B) be any supply of independently stationary true blocks,
with positive integer lengths and T=Σ_bℓ_b. In each block apply (49.1)
on successive disjoint triples, retaining its final zero, one or two
edges. Let P_good be the product of the no-click projections. The binary
POVM accepts the alternative on P_good and the null on I-P_good.

**Theorem 50.1 (Finite segmentation formula).** With

    V₃(S)=Σ_b floor(ℓ_b/3),

the alternative conditional error is identically zero, and the exact
worst null conditional error is

    R₃(S)=(1-d_min)^{V₃(S)}.                            (50.1)

**Proof.** For fixed null M, the conditional transfer for passing a triple
is

    H_M=M³-d(W)I.                                      (50.2)

Only the three closed-triangle sectors lose mass. For each starting
vertex that loss is d(W), as follows by removing the stationary factor
from Theorem 49.1. All entries of H_M are nonnegative, and every column
sum is 1-d(W). The untouched remainder has transfer M^s, s∈{0,1,2},
whose column sums are one. Contract these genuine transfers against the
initial uniform column and final all-ones row. Each true block has
no-click probability (1-d(W))^{floor(ℓ_b/3)}. Multiplication over true
blocks proves the formula at fixed W. Attainment in Theorem 49.1 proves
the exact supremum. Every symmetric alternative is in the range of every
no-click projection. No independently stationary preparation at an
internal cut is used. □

For B=o(T), V₃=T/3+O(B) and the rate is c₃. Equation (50.1), including
R₃=1 when V₃=0, remains the finite statement for arbitrary supplies.

## 51. Original denominators and genuine collective measurements

For arbitrary independent Borel frame priors, let A and B₁ be the actual
trace-one mixtures on the supplied edges. Retain their original positive
sector eigenpairs, including sector masses, and write

    x=λ_i+μ_j,  w=λ_iμ_j|⟨a_i,b_j⟩|²,
    K=Σ w/x,  F(q)=Σ w q²/(x+q)²,  W(q)=Σ_{x≤q}w.

Here q>0 is common to the whole physical experiment. In particular W(q)
uses the cutoff on λ_i+μ_j. No normalized endpoint spectrum is substituted.

**Proposition 51.1 (All-prior bounds).** For every finite supply,

    K≤R₃(S),  F(q)≤qK/4,  W(q)≤qK.                    (51.1)

**Proof.** Let P_B be the support projection of B₁. Pointwise darkness
gives P_B≤P_good, independently of the prior. In the original spectral
bases,

    K=Σ λ_i[μ_j/(λ_i+μ_j)]|⟨a_i,b_j⟩|²
      ≤Tr(AP_B)≤Tr(AP_good)≤R₃(S).

The scalar inequality q²x/(x+q)²≤q/4 gives F(q)≤qK/4. On x≤q,
w≤q w/x, proving the other bound. □

These assertions include atomic, singular and supply-dependent priors.
Proposition 14.1's grouped real square-root effects formed from A,B₁
are a second genuine binary POVM on the original supplied edges, with
equal-weight Bayes error at most 4K. For the physical Haar priors, its
worst conditional error is at most C(T+1)K by the existing Haar Loewner
comparison. The explicit projection test of §50 already supplies (50.1)
without this comparison. In particular, on B=o(T) supplies, uniformly in
s≥0,

    K≤exp[-c₃T+O(B)],
    F(e^{-sT})≤exp[-(c₃+s)T+O(B)].                    (51.2)

## 52. A coherent receiver retaining complete undirected count cells

For one true block, let C_{i,j,m} be the nonempty cells of legal paths
from j to i with fixed three loop counts and fixed three undirected
off-diagonal counts. Define

    |Ω_{i,j,m}⟩=|C_{i,j,m}|^{-1/2}Σ_{w∈C_{i,j,m}}|w⟩,
    P_ℓ=Σ_{i,j,m}|Ω_{i,j,m}⟩⟨Ω_{i,j,m}|.             (52.1)

The vectors are orthonormal. Every symmetric alternative bridge lies in
their span because its amplitude is constant on each cell. On the true
supply use P_S=⊗_bP_{ℓ_b}, accepting alternative on P_S. For fixed null M,
its conditional error is exactly

    R_U(S;M)=∏_b s_{ℓ_b}(M),
    s_ℓ(M)=(1/3)Σ_{i,j,m}
      [Σ_{w∈C_{i,j,m}}∏_{a,b}M_{ab}^{n_{ab}(w)/2}]²/|C_{i,j,m}|.
                                                               (52.2)

The factor 1/3 occurs once per true block. Off-diagonal matrix elements
between paths in a cell are retained. This measurement is a coherent
rank-one projection per cell; directed counts are not first measured.

A local triangle reversal preserves the true endpoints and undirected
counts. The uniform vector in each cell is orthogonal to every local
triangle difference. Consequently P_S≤P_good, and

    R_U(S;M)≤(1-d(W))^{V₃(S)}.                         (52.3)

## 53. Endpoint path counts and complete flow realizability

Use column counts n_{ab}, so an edge goes from b to a. For a realized
length-ℓ array and true endpoints j→i, let N_{ij}(n) count its vertex
words and d_v=Σ_a n_{av} count exits. For a probability array q, including
one with unequal row and column marginals, define

    H(q)=-Σ_{a,b}q_{ab}log(q_{ab}/π_b),  π_b=Σ_aq_{ab},
    q^s=(q+qᵀ)/2.

Zero columns contribute zero. Uniformly over all realized counts and
endpoints,

    (ℓ+1)^{-11}exp[ℓH(n/ℓ)]≤N_{ij}(n)≤exp[ℓH(n/ℓ)].  (53.1)

Indeed, recording the ordered destination list on successive exits from
each vertex injects paths into ∏_v d_v!/∏_{a,v}n_{av}! lists. Choose an
in-arborescence toward i on the active vertices, using only positive
count edges. It exists because every active vertex reaches i along a
suffix of a realizing path. Require each non-root list to end with its
tree parent. The proportion of lists satisfying this is

    ∏_{v≠i, active} n_{parent(v),v}/d_v ≥ ℓ^{-2}.

Every such collection gives a complete Euler traversal from j. Degree
balance permits premature termination only at i. If unused edges then
remain, their residual counts are balanced. Starting at a vertex with
unused exits, follow unused last-exit tree edges toward i. The first
exhausted vertex on this route would have an unused entering edge; residual
balance gives it an unused exit, a contradiction. Destination lists and
complete words recover one another. The standard multinomial bounds,
with at most three columns and three destinations per column, contribute
at most (ℓ+1)^9. This proves (53.1), including inactive vertices.

For a nonempty undirected cell with endpoints i,j, set
N_{ij}(m)=Σ_{n→m}N_{ij}(n). Its q^s is independent of the orientation n.
Then, uniformly in every cell and both endpoints,

    log N_{ij}(m)=ℓH(q^s)+O(log(ℓ+1)).                 (53.2)

For the upper bound there are at most (ℓ+1)^9 directed arrays. For each
one, its row and column marginals differ by (e_i-e_j)/ℓ. Therefore
H(qᵀ)-H(q)=O(log(ℓ+1)/ℓ). Concavity of conditional entropy gives
H(q)≤H(q^s)+O(log(ℓ+1)/ℓ), and (53.1) gives the upper bound.

For the lower bound, split each off-diagonal undirected multiplicity
into opposite directed pairs, leaving one simple edge exactly when the
multiplicity is odd. The leftover graph has odd-degree vertices i,j if
these differ, and none otherwise. On three vertices it can be oriented
as a trail from j to i and any remaining cycle; when i=j it is empty
or a triangle. Add the paired edges back in both directions and retain
the given loops. The resulting array ñ has exactly the original m and
endpoints, with |ñ_{ab}-ℓq^s_{ab}|≤1/2 off diagonal. Its underlying graph
is the same connected active graph as that of a realizing path. Directed
degree balance and weak connectivity give an Euler trail: for distinct
endpoints, add the edge i→j; a balanced weakly connected directed graph
has a circuit obtained by splicing successive circuits, and deletion of
the added edge gives the required trail. Apply (53.1) to ñ.

All entropy errors here are uniform at zero counts. Write H as joint
entropy minus column entropy and apply, entrywise, the bound

    |(-x log x)-(-y log y)|≤|x-y|log(e/|x-y|)

on [0,1], with its continuous interpretation at x=y. There are only nine
entries and three marginal entries. This proves (53.2).

Finally every balanced nonnegative three-vertex probability flow is a
nonnegative sum of the eight simple directed cycles: three loops, three
two-cycles and two oriented triangles. Repeated subtraction on a positive
cycle proves this decomposition. Write q=Σ_Cα_C1_C, so Σ_C|C|α_C=1;
the sum of the eight possible cycle lengths is 15. For ℓ≥13 take
floor((ℓ-12)α_C) copies of each cycle. Their total length is at most ℓ-12
and greater than ℓ-27. Add one oriented triangle, then, for prescribed
distinct endpoints j→i, one edge j→i. Fill the remaining length with
loops at j. The result has length exactly ℓ, the correct degree imbalance,
and connected support. It therefore has an actual Euler word with those
endpoints, and its counts differ entrywise from ℓq by an absolute
constant. For equal endpoints omit the extra edge. Thus every balanced
flow, including flows on the boundary and with disconnected limiting
support, is approximated within O(1/ℓ) by actual words for any prescribed
pair of true endpoints.

## 54. Matching variational exponent and all sublinear boundaries

Let F₃ be the compact set of nonnegative 3×3 arrays of total mass one
whose row and column marginals agree. For q∈F₃ denote that marginal by π.
Define

    J(M)=min_{q∈F₃}{D(q‖(M_{ab}π_b)_{ab})+D(q‖q^s)},
    J_*=min_{W∈O(2)}J(M(W,0)).                        (54.1)

Here D is classical relative entropy between probability arrays. Zero
terms use their continuous extensions. In particular q^s_{ab}≥q_{ab}/2.

**Theorem 54.1 (Exact receiver exponent).** There is a constant C,
depending only on the fixed entry band and dimension, such that for
every null frame and every integer ℓ≥1,

    |log s_ℓ(M)+ℓJ(M)|≤C log(ℓ+1).                    (54.2)

The same estimate holds, with a possibly larger uniform C, for the
individual unnormalized endpoint contribution s_{ℓ;i,j}(M) to (52.2),
for every i,j. Thus the endpoint estimate does not require a lower bound
on an empirical stationary marginal. The genuine endpoint mass satisfies
a/9≤(M^ℓ)_{ij}/3≤b/9 for all ℓ≥1, by stochasticity and the entry band.
Dividing by that mass changes its logarithm by a bounded constant, so the
same estimate holds for the actual conditional endpoint error.

**Proof.** In one cell the numerator amplitude sum in (52.2) is

    Σ_{n→m}N_{ij}(n)exp[(1/2)Σ_{a,b}n_{ab}log M_{ab}].

All terms are positive. The number of directed arrays, and also the
number of endpoint/count cells, is polynomial in ℓ. Equations (53.1)
and (53.2) therefore give, up to O(log(ℓ+1)), the maximum over actual
arrays with their actual endpoints of

    ℓΨ_M(q),  Ψ_M(q)=2H(q)-H(q^s)+Σ_{a,b}q_{ab}log M_{ab}. (54.3)

This comparison applies separately to each endpoint contribution too.
For an open word, add the single closing edge i→j and normalize by ℓ+1.
The resulting q' is balanced and ||q'-q||₁≤2/(ℓ+1). For a closed word
q is already balanced. The entropy modulus from §53 and the uniformly
bounded log M give the upper bound by ℓ max_{F₃}Ψ_M+O(log(ℓ+1)). Adding
an edge here is a count comparison, not a change to the supplied state.

For the lower bound choose any maximizer q of Ψ_M on F₃ and apply the
cycle rounding construction in §53 for the desired endpoints. Its legal
counts satisfy ||n/ℓ-q||₁=O(1/ℓ). Keep this one directed term in its
actual numerator, use the lower bound (53.1) there and the upper bound
(53.2) for that cell's denominator. This yields
ℓ max_{F₃}Ψ_M-O(log(ℓ+1)). The estimates are uniform in M. The finitely
many ℓ<13 are absorbed by enlarging C: positive entry bounds give a
uniformly positive contribution from at least one path at each endpoint.

For balanced q, q and q^s have the same marginal, and

    D(q‖Mπ)=-H(q)-Σq log M,
    D(q‖q^s)=H(q^s)-H(q).

The second identity uses the symmetry of log q^s. Thus -Ψ_M equals the
objective in (54.1), proving (54.2). This entropy representation proves
continuity even at boundary flows. It also gives

    |J(M)-J(N)|≤max_{a,b}|log M_{ab}-log N_{ab}|,

so both minima in (54.1) exist. □

Put Λ(S)=Σ_b log(ℓ_b+1). For every finite segmentation, Theorem 54.1 gives

    exp[-TJ(M)-CΛ(S)]≤R_U(S;M)≤exp[-TJ(M)+CΛ(S)],
    |log sup_W R_U(S;M(W,0))+TJ_*|≤CΛ(S).              (54.4)

The lower bound chooses an actual minimizing frame. For the Haar null
average the same bounds hold with an enlarged C: integrate (54.4) on
an arc of radius 1/(T+1) around a minimizing frame. The Lipschitz bound
changes TJ by O(1), and the arc mass is at least c/(T+1). Its logarithmic
cost is absorbed by Λ(S), since ∏_b(ℓ_b+1)≥T+1. Both full orientation
circles are retained; transposition identifies their corresponding
values of J.

Concavity gives Λ(S)≤B log(1+T/B). Hence for every B=o(T) sequence,
without restrictions on its smallest or largest block,

    lim -T^{-1}log sup_W R_U(S;M(W,0))=J_*.             (54.5)

The Haar null average has the same limit. The alternative error is
exactly zero. This is a matching statement about this specified receiver.

Since the actual alternative support is contained in P_S, Proposition
51.1 strengthens, for every finite supply and all allowed priors, to

    K≤min{(1-d_min)^{V₃(S)},exp[-TJ_*+CΛ(S)]},
    F(q)≤(q/4)min{(1-d_min)^{V₃(S)},exp[-TJ_*+CΛ(S)]},
    W(q)≤q min{(1-d_min)^{V₃(S)},exp[-TJ_*+CΛ(S)]}.     (54.6)

No matching lower bound for K or F is asserted by (54.5).

## 55. Explicit rates and a strict receiver gap below the pair benchmark

**Theorem 55.1 (Quantitative interval).** For the actual endpoint families,

    202612/27733640625 < c₃ ≤ J_* ≤ 1/43200
                      < 2/49375 ≤ E_pair(1),
    E_pair(1)-J_* ≥ 1481/85320000.                     (55.1)

**Proof.** For a null M put S=(M+Mᵀ)/2 and A_sk=(M-Mᵀ)/2. The trial
flow q=(S+A_sk/2)/3 is balanced, q^s=S/3 and π=(1/3,1/3,1/3).
Both reference arrays M/3 and S/3, as well as q, have entries at least
a/9. For probability arrays p,z with this lower bound, Taylor's formula
along the line segment, whose first derivative of D at z is zero, gives

    D(p‖z)≤9||p-z||_F²/(2a).

Each of the differences q-M/3 and q-S/3 has Frobenius norm
||A_sk||_F/6. Since ||A_sk||_F²=r²/2, their two relative entropies sum
to at most r²/(8a)=1/43200. This bounds J(M), uniformly on both null
orientation circles.

Equations (52.3), (54.2) on long single blocks give
J(M)≥-log(1-d(W))/3≥c₃. Equation (49.3) gives the strict rational lower
bound. The physical pair estimate (15.5), with the full-family minimum
Frobenius distance r at h=1 as in (41.5), gives
E_pair(1)≥ar²/(4b)=2/49375. Finally

    2/49375-1/43200=1481/85320000>0.

This proves (55.1). □

For orientation, d_min=0.00002192666340170286253… and
c₃=0.000007308967931500280906…. The guaranteed rational rate
202612/27733640625=0.000007305640205684319528… exceeds 25 times
the upper bound 599907147856/2124305340444886883 for the particular
canonical count-tilt certificate C₂(1) in (42.1). This compares the
specified certificates, without a claim about all previous endpoint
methods.

Combining (54.6) with the existing physical trace and rank bounds gives,
for q=e^{-sT}, B=o(T),

    F(q)≤exp[-T max{E_pair(1),J_*+s,2s}+o(T)],         (55.2)

uniformly in priors and s in any fixed bounded interval of [0,∞). The
trace term is Tr(AB₁)≤4^{-B}e^{-E_pair(1)T}; the rank term is
F(q)≤D_Tq²/4 with D_T=9^B binom(T+8,8), so log D_T=o(T).
For both physical Haar priors, the endpoint-mass and attaining-pair arc
argument of §47 independently gives
F(e^{-sT})≥exp[-(E_pair(1)+2s)T-O(B+log(T+1))]. This lower bound uses
no small-h reconstruction.

The matching exponent J_* belongs to the explicit projection receiver
(52.1). It accepts every symmetric transition, whereas the actual h=1
alternative is a fixed-radius symmetric circle. Equation (55.1) proves
a strict shortfall for this receiver. It does not prove a shortfall for
the unrestricted minimax exponent, or impossibility of the full
E_pair(1)+s denominator band. Exploiting the fixed-radius constraints
while retaining the original denominators remains unresolved by this
continuation. The small fixed positive contrast result in §§45–48 is
preserved with its original scope.

## 56. Provenance and verification scope

This continuation derives from the 6 December 2026 author proof
“A quantitative h=1 endpoint theorem for the actual stationary-edge
O(2) MPS”, crossdomain-dec06-round9/mps/proof.txt, SHA-256
0e9a628ed82a789c4043054efc813e20bc680f52b0449ad4ff32880c753b8961.
The independent audit in crossdomain-dec06-round9/mps-review directly
checks Theory d7a48df80784cf71d816318ab25a4ad7bf816ed2, this volume
through §48, and main c920f4f2289d2a880b40a23cd9d50e5419afa61e.
The endpoint-uniform formulation in Theorem 54.1 makes the same cycle
construction explicit for every prescribed endpoint pair.

The physical amplitudes, coherent kernels, pair exponent, original
spectral quantities, grouped POVM and Haar comparison are prior results
of §§1, 13–15 and 45–48. The canonical certificate comparison uses
§42, and the physical pair lower bound uses §41. The exact three-edge
alternative-dark receiver and the evaluated undirected-cell coherent
receiver are the present endpoint contribution. Multinomial entropy,
last-exit lists and directed Euler constructions are standard counting
methods, supplied here with the particular endpoint constraints.

The pinned main files ChernoffInformationZeroCriterion.lean,
MarkovAdditiveGlobal.lean and InwardArborescence.lean respectively
provide finite classical Chernoff information, Perron/Doob rebasing and
rooted directed-tree counting. Main's Mathlib pin is
56a005855ea17e0b0958f73ec801ae140b0a1679. Its simple-graph Trails.lean
does not provide the directed multigraph count theorem used here. None
of these formal files is presented as a formalization of this continuum
result.

The independent lightweight replay uses exact fractions and a certified
outward enclosure of the radical. It reproduces (49.2)–(49.3), (55.1)
and the >25 comparison. Exhaustive vertex words through eight edges
check 5,913 directed endpoint/count cases, including the same-endpoint
near-symmetric orientation and the last-exit polynomial bounds. At an
actual physical frame it reproduces (52.2) and exact alternative
acceptance numerically; ten actual frame/orientation samples check the passing
transfer contraction. Another 540 finite fixtures exercise cycle
rounding with all endpoint pairs and boundary flows. These finite
checks corroborate the analytic proof, rather than prove its continuum
or asymptotic claims. No exhaustive literature priority, fresh external
source certification, Lean/kernel verification, official acceptance or
external publication is claimed by this audit.

## 追加锚（本行以下为增补区）

## 57. A physical receiver at fixed high contrast

Retain the model, physical supply and original spectral conventions of
§§1, 13–15 and 45–56. In particular, r=1/75, a=24/25, b=79/75,
P=11ᵗ/3, Q=I-P and M(W,δ)=P+rQ+r(uvᵗ+δvuᵗ), W=(u,v)∈O(2).
The null has δ=0 and the alternative δ=h. Both complete orientation
circles, and independent choices of the two nuisance frames, are allowed.
One frame is shared across all blocks under each hypothesis. A supply
S=(ℓ₁,…,ℓ_B) consists of genuinely independently stationary preparations,
not cuts followed by restarts; T=Σℓ_b. The actual endpoint-vector
coordinate is 3^(-1/2)∏√M_{x_t,x_{t-1}} per true block. Entries remain
in [a/3,b/3], with length-one injectivity and parent-gap lower bound 41/81.
All contrasts in this append are fixed independently of T.

Define the complete physical edge-readout benchmark by

    G_θ(M,N)_{ij}=M_{ij}^θ N_{ij}^{1-θ},
    C_E(M,N)=max_{0≤θ≤1}[-log ρ(G_θ(M,N))],
    C_E(h)=min_{M∈M₀,N∈M_h} C_E(M,N).                 (57.1)

For B=o(T), this is the full edge-record minimax exponent. It differs
from E_pair(h)=-2 max_{M,N}log ρ(G_{1/2}(M,N)) in (45.2).

**Theorem 57.1 (High-contrast physical stabilization).** A single real,
frame-independent three-edge POVM, followed by a decision on its entire
record, has maximum of its two worst conditional errors bounded by

    R(S;h)≤exp[-(C_E(h)+ε_h)T+O_h(B+log(T+1))],
    ε_h=3/100000000,  1-10^(-7)≤h≤1.                 (57.2)

At h=1, ε₁ may be replaced by 1/25000000. The same exponent lower
bounds the performance of the original grouped square-root binary POVM
formed from the two physical Haar mixtures. The latter statement uses
the original Sylvester energy and the exact hypotheses of Proposition
14.1, as proved explicitly in §60 below. No exact unrestricted exponent
or full E_pair(h)+s band at these larger contrasts is asserted.

Here is the physical POVM. Let c_j,a_j be the two orthonormal oriented
triangle words starting and ending at j. On the legal three-edge space put

    D_j=|c_j-a_j⟩⟨c_j-a_j|/2, D=Σ_jD_j, P_g=I-D,
    E_click,j=D_j, E_good,w=P_g|w⟩⟨w|P_g              (57.3)

for every legal word w. Each D_j is a rank-one orthogonal projection;
the three ranges are orthogonal. Thus the effects sum to P_g²+D=I.
Complete arbitrarily on the illegal-word space, annihilated by all
supplied states. On the two triangle words, P_gc_j=P_ga_j=(c_j+a_j)/2.
For any physical X write its directed cycle products as F_X,+,F_X,- and

    α_X=√F_X,+, β_X=√F_X,-,
    c_X=(α_X+β_X)/2, d_X=(α_X-β_X)²/2.

The conditional probabilities, given the initial vertex, are c_X² for
each good triangle and d_X for its click. Every other good word retains
its original transition-product probability. These conditional transfers
have no stationary factor; the factor 1/3 occurs once per true block.
The two amplitudes interfere before measurement, so this is an actual
coherent POVM, rather than classical directed counts and preparation.

For 0<θ<1 its exact coefficient transfer between M,N is

    Q_θ=G_θ³+ζ_θ I,
    ζ_θ=2c_M^(2θ)c_N^(2-2θ)+d_M^θ d_N^(1-θ)
          -F_M,+^θ F_N,+^(1-θ)-F_M,-^θ F_N,-^(1-θ). (57.4)

The directed cycle products do not depend on the root. This proves that
the correction is scalar. Positive powers of zero have their usual
value. All good probabilities are positive. In particular Q_θ is a
strictly positive matrix, and its Perron vector is that of G_θ:

    ρ(Q_θ)=ρ(G_θ)³+ζ_θ.                              (57.5)

In a true block ℓ=3n+s, 0≤s≤2, the exact measured coefficient is

    Z_ℓ(θ)=(1/3)1ᵗG_θ^s Q_θ^n1.                   (57.6)

Indeed all effects preserve the triple endpoints; every outcome records
those endpoints. Conditional physical amplitudes factor at these cuts,
which are measured coordinates, not stationary preparations. Only true
blocks are independent, so the full coefficient is ∏_b Z_{ℓ_b}(θ).

Fix θ=21/40 from now on and put

    C_rec(h)=min_{M,N}[-(1/3)log ρ(Q_θ(M,N))],
    V=Σ_b floor(ℓ_b/3),   T-2B≤3V≤T.                 (57.7)

Uniform positive bounds and a positive Perron vector give
Z_ℓ≤C_hρ(Q_θ)^n; the remaining G_θ^s is substochastic. The bound is
uniform over the compact physical pair family and s∈{0,1,2}. Thus the
coefficient is ≤C_h^B exp(-3VC_rec(h)). This statement, with V retained,
is finite-supply; it imposes no lower bound on individual block lengths.

For completeness the composite decision costs only polynomial factors.
Choose angle nets of mesh (T+1)^(-2) on each hypothesis's complete
physical circles and compare their maximum record likelihoods. For
fixed h<1 all click probabilities are strictly positive, as proved in
§61; the other probabilities are positive sums of amplitudes squared.
Their log derivatives are bounded on the compact circles. Consequently
each whole-record log likelihood is O_h(T)-Lipschitz. A nearest net
point changes it by O_h(1/T). Under a null, an error requires an opposing
net likelihood to exceed the true likelihood up to this factor; apply
Markov's inequality with power 1-θ. Under an alternative use power θ.
The coefficient is (57.6) in either case. Union over polynomially many
net points proves risk ≤poly_h(T)C_h^B exp(-3VC_rec(h)). At h=1 any click
decides null immediately; on good records use their original,
unnormalized likelihoods, which remain positive and smooth. No frame
is fitted separately by block. Hence the same conclusion holds there.

The edge benchmark (57.1) follows by the same argument with transfer
G_t: its exact coefficient is ∏_b(1/3)1ᵗG_t^{ℓ_b}1, with logarithm
T logρ(G_t)+O(B), uniformly also in t∈[0,1]. For the converse fix a
least-favorable physical pair and optimize its full finite coefficient.
Under the tilted path law the bounded log-likelihood increments have
variance O(T). To see this, each finite-horizon tilted transition has
columns proportional to (G_t)_{ij}f_i with f_i>0. They share a common
probability component of mass at least a/b; conditional expectations
therefore contract oscillations by 1-a/b. Sum the resulting geometric
covariance bound within true blocks; different blocks are independent.
The tilted likelihood mean is zero at an interior optimum, with the
appropriate one-sided sign at an endpoint. Chebyshev on two standard
deviations bounds the pair Bayes error below by its minimum coefficient
times (3/8)exp(-O(√T)). This proves the matching exponent for B=o(T).

## 58. A uniform endpoint gain with explicit constants

In this section M is any null and N any actual h=1 alternative, so N is
symmetric. Set θ=21/40, e=θ-1/2=1/40 and

    Δ=1-(1/3)Σ_{ij}√(M_{ij}N_{ij}), L=1/10,
    Z=1/12000, A₀=401/480000+1/399=71111/21280000.

We first control the scalar affinity and its genuine Markov correction.
Put w_{ij}=√(M_{ij}N_{ij})/3 and l_{ij}=log(M_{ij}/N_{ij}). Stochastic
normalization gives Σw cosh(l/2)=1 and Σw sinh(l/2)=0. Since
|l|≤log(b/a)<L, S₂=Σw l²≤8Δ and

    |Σw l|≤L cosh(L/2)S₂/24.                         (58.1)

The last inequality follows from
|l-2sinh(l/2)|≤|l|³cosh(L/2)/24. For
k_t=(1/3)ΣM^{1/2+t}N^{1/2-t}, |t|≤1/2, its second derivative is at
least exp(-L/2)S₂. Completing the square about zero and using (58.1)
therefore yields

    k_t≥1-(1+Z)Δ,    k_e≤1-(1-A₀)Δ.                  (58.2)

Here the possible decrease from k₀ is at most
L²cosh(L/2)²exp(L/2)Δ/144<ZΔ. Taylor's upper bound at e costs at most
[(eL/3)cosh(L/2)+4e²exp(eL)]Δ≤A₀Δ. The rational enclosures
exp(1/20)≤20/19, cosh(1/20)≤401/400 and exp(1/400)≤400/399 suffice.
They follow from their positive series (or exp x≤1/(1-x)). If S₂=0
all these claims hold directly, with no division by S₂.

For any G=G_{1/2+t}, both row and column sums are ≤1 by Hölder.
Write k=(1/3)ΣG=1-d, u=1/3 and normalize its positive right Perron
vector as v=u+w with 1ᵗw=0. The entry band implies

    ||(I-P)G(I-P)||≤||G-P||_F≤4/75,   ρ(G)≥a.

Put d_row=1-G1 and d_col=1-Gᵗ1. Projecting Gv=ρv gives
||w||≤||d_row||/[3(a-4/75)]. Multiplying by 1ᵗ gives
ρ=1-d-d_colᵗw. Both deficit vectors are nonnegative with sum 3d, so

    |ρ(G)-(1-d)|≤3d²/(a-4/75)<4d²≤5Δ².              (58.3)

The last inequality uses d≤(1+Z)Δ from (58.2). Thus, uniformly over
all independent endpoint frames,

    C_E(M,N)≤-log[1-(1+Z)Δ-5Δ²],
    -logρ(G_θ)≥-log[1-(1-A₀)Δ+5Δ²].                 (58.4)

In particular no iid replacement for the Markov Perron root is made.

The symmetric and skew parts of M-P-rQ have plane radii r/2 and r/2;
N-P-rQ is symmetric of radius r. Their squared Frobenius separation is
at most 2(3r/2)²+r²/2=5r². Also
(√x-√y)²≤(x-y)²/(4a/3) and Δ=(1/6)Σ(√M-√N)². Hence

    0≤Δ≤5r²/(8a)=1/8640=:Δ_max.                     (58.5)

A common-frame trial has ||M-N||_F=r and Δ≤r²/(8a)=1/43200.
Using (58.4) and -log(1-x)≤x/(1-x) proves C_E(1)<1/43000.

We recall and verify the uniform physical null bound (49.3). The three
symmetric off-diagonal entries have form
x_k=(1-r)/3+(r/3)cos(t+φ_k), with phases 0,±2π/3. Their sum is 1-r
and their pair-product sum is (1-r)²/3-r²/12. The cyclic skew magnitude
is c=r/(2√3). Up to exchange by orientation, F_+=∏(x_k+c),
F_-=∏(x_k-c), so

    F_+-F_-=2c(Σ_{k<l}x_kx_l+c²)=r(1-r)²/(3√3).

Since F_++F_-=2∏x_k+2c²Σx_k and ∏x_k≤((1-r)/3)³,

    d_M=(F_+-F_-)²/[2(√F_++√F_-)²]
       ≥r²(1-r)³/[8((1-r)²+9r²/4)]
       =202612/9244546875=:d₀.                       (58.6)

At the endpoint put n=√F_N,+=√F_N,-. Then (57.4) reads

    Q_θ=G_θ³-δ_θ I,
    δ_θ=n^(2-2θ)[α_M^(2θ)+β_M^(2θ)-2c_M^(2θ)].     (58.7)

For 1<k=2θ<2, f''(x)=k(k-1)x^{k-2}; Taylor about the midpoint gives
α^k+β^k-2[(α+β)/2]^k≥k(k-1)(α-β)²max(α,β)^{k-2}/4.
Using n/max(α_M,β_M)≥(a/b)^{3/2} and 3(1-θ)<2 gives

    δ_θ≥θ(2θ-1)d₀(a/b)²,
    -(1/3)logρ(Q_θ)≥-logρ(G_θ)+g,
    g=θ(2θ-1)d₀(a/b)²/3
     =8509704/53421497265625>1.5929·10^(-7).          (58.8)

Indeed (57.5), ρ(G_θ)≤1 and -log(1-x)≥x imply the second inequality.
This is a uniform physical Jensen gain, not a sampled frame estimate.

Let D_cut=3/100000. Throughout (58.5),
1-(1+Z)Δ-5Δ²≥999/1000. If Δ≤D_cut, subtract (58.4) from (58.8):

    -(1/3)logρ(Q_θ)-C_E(M,N)
     ≥g-(1000/999)[(A₀+Z)D_cut+10D_cut²]
     =344745107496707/7268304975044400000000
     >1/25000000.                                  (58.9)

To justify the logarithm comparison, its two arguments differ by
(A₀+Z)Δ+10Δ²; log(1+x)≤x and the displayed lower denominator suffice.
If Δ≥D_cut, use -log(1-y)≥y in (58.4), giving

    -(1/3)logρ(Q_θ)≥D_cut(1-A₀-5Δ_max)
     =572307503/19152000000000
     >1/43000+1/25000000>C_E(1)+1/25000000.          (58.10)

In the first case C_E(M,N)≥C_E(1); the second case compares directly
with C_E(1), not necessarily with that pair's optimized C_E(M,N).
Taking the minimum over all pairs proves

    C_rec(1)≥C_E(1)+1/25000000.                      (58.11)

## 59. Stabilization away from the symmetric endpoint

Let η=1-h and pair N_h=M(W,h) with N₁=M(W,1) at its same frame.
The entry band and |v_i u_j|≤2/3 imply

    |N_h-N₁|≤2rη/3, |log N_h-log N₁|≤2rη/a.         (59.1)

Each good triple probability changes by a factor between
exp(-6rη/a) and exp(6rη/a); the triangle outcome is the square of a
positive sum of amplitudes, so it has no cancellation. The cyclic skew
of N_h has magnitude c_h=rη/(2√3). Telescoping its three square roots,
using each entry in [a/3,b/3], gives
|√F_+-√F_-|≤3(b/3)c_h/√(a/3). Therefore

    d_Nh≤D̄η², d_M≤D̄, D̄=b²r²/(8a).                (59.2)

Separate the new click term from the good outcomes in (57.4). Entrywise,

    Q_θ(M,N_h)≤exp(cη)Q_θ(M,N₁)+D̄η^(19/20)I,
    c=(1-θ)6r/a.                                    (59.3)

At the endpoint, removing at most the two original triangle terms gives
ρ(Q_θ)≥a³-2(b/3)³>3/4. Apply Perron monotonicity to (59.3), divide by
this lower bound and use log(1+x)≤x:

    -(1/3)logρ(Q_θ(M,N_h))
      ≥-(1/3)logρ(Q_θ(M,N₁))-(c/3)η-(4D̄/9)η^(19/20).
                                                               (59.4)

For every tilt, (59.1) also gives multiplicative entrywise bounds on
G_t. Taking Perron roots, tilt maxima and pair minima proves

    |C_E(h)-C_E(1)|≤2rη/a.                            (59.5)

The frame correspondence is surjective even though the two alternative
orientation labels coalesce at h=1. Thus no physical alternatives are
lost when comparing the two minima. For 0≤η≤10^(-7),
η^(19/20)≤10^(-6), and exact rational arithmetic gives

    (c/3+2r/a)10^(-7)+(4D̄/9)10^(-6)<10^(-8).        (59.6)

Combining (58.11) and (59.4)–(59.6) gives
C_rec(h)≥C_E(h)+3/100000000. Equations (57.6)–(57.7) now prove
(57.2), with loss O_h(B+log(T+1)), for every deterministic B=o(T)
supply. This does not assert subexponential loss for positive-density
segmentation; the exact transfer (57.6) is the finite statement there.
The η^(19/20) term is retained: continuity of exact support projections
or an endpoint Lipschitz estimate is neither used nor claimed.

## 60. Original denominators and the grouped Haar binary POVM

Let A, B̃ be the actual trace-one physical mixtures for arbitrary
independent Borel frame priors, including singular, atomic and
supply-dependent priors. In the original endpoint sectors retain their
positive eigenpairs (λ_i,a_i),(μ_j,b_j), including all sector masses.
Write x=λ_i+μ_j, w=λ_iμ_j|⟨a_i,b_j⟩|², and

    K=Σw/x, F(q)=Σw q²/(x+q)², W(q)=Σ_{x≤q}w.       (60.1)

The sums include the true endpoint tuple z. For any physical effect
0≤D≤I deciding alternative, weighted Cauchy after splitting the overlap
through D and I-D gives

    [λ_iμ_j/(λ_i+μ_j)]|⟨a_i,b_j⟩|²
      ≤λ_i|⟨a_i,Db_j⟩|²+μ_j|⟨a_i,(I-D)b_j⟩|².

Sum and use Bessel, D²≤D and (I-D)²≤I-D. Even if D mixes endpoint
sectors, their partial Bessel sums are bounded by the global sums. Thus

    K≤Tr(AD)+Tr(B̃(I-D)), F(q)≤qK/4, W(q)≤qK.        (60.2)

The scalar bounds use q²x/(x+q)²≤q/4 and, for x≤q, w≤qw/x.
The physical record decision of §57 is such an effect. Its worst errors
bound the two prior integrals for every allowed prior, so, absorbing 2,

    K≤exp[-(C_E(h)+ε_h)T+O_h(B+log(T+1))],
    F(e^{-sT})≤(1/4)exp[-(C_E(h)+ε_h+s)T+O_h(B+log(T+1))],
    W(e^{-sT})≤exp[-(C_E(h)+ε_h+s)T+O_h(B+log(T+1))].
                                                               (60.3)

Here s≥0 and the same q=e^{-sT} is common to the whole experiment.
The endpoint improvement ε₁=1/25000000 is available. No normalized
sector spectrum, inverse Gram surrogate or altered denominator is used.

We explicitly verify the additional operator step requested by the
independent Pro audit. Pinned [Proposition 14.1, lines 714–750][S14]
states, for arbitrary probability priors, Bayes error between K/2 and
4K for the grouped square-root upper test. It further states the
worst-frame upper bound C_h(T+1)K under physical Haar priors. Its precise
operator comparison can be reproduced without a continuum label inverse.
Let U,V have columns √λ_i a_i, √μ_j b_j on the finite positive physical
spectral supports, and set

    S=A+B̃, W₀=[U,V], H=W₀*W₀,
    D₀=diag(U*U,V*V), H_t=(1-t)D₀+tH.

The actual effects are E₀=S^(-1/2)AS^(-1/2) and
E₁=S^(-1/2)B̃S^(-1/2) on supp S; the inverse square root is zero on
ker S. Add the kernel projector to E₀, for example. The effects are
real, positive and sum to I. Every supplied state is on supp S for Haar;
for arbitrary priors the Bayes statement concerns their supported states.
Polar decomposition yields W₀*S^(-1/2)W₀=√H. Each of the two trace
errors equals the squared Hilbert–Schmidt norm of its off-diagonal
block; hence that squared norm is their equal-weight Bayes error.

For t<1, differentiating √H_t gives a Sylvester equation. In the H_t
eigenbasis its squared derivative norm is at most

    ⟨H-D₀,(L_{H_t}+R_{H_t})^(-1)(H-D₀)⟩_HS
       ≤2K/(1-t).                                   (60.4)

The first bound uses (√x+√y)²≥x+y. For the second,
H_t≥(1-t)D₀ implies the same ordering of the positive left-plus-right
multiplication operators, whose inverses reverse order. In the D₀
eigenbasis the off-diagonal contributions sum to exactly 2K, with the
original λ_i+μ_j. Integrating √(2K/(1-t)) up to 1 gives
||√H-√D₀||_HS²≤8K, including singular H by continuity. Its two
off-diagonal blocks contribute equally, proving Bayes error ≤4K.
Conversely (60.2) proves Bayes error ≥K/2 for every binary test.
Also integrating each summand proves K=∫₀^∞F(q)dq/q², as in §14.

For clarity, the exact Haar domination used here is, for k=0,1,

    ρ_{M(W,δ_k),S}≤L_{δ_k}(T+1) A_{k,H},
    δ₀=0, δ₁=h, A_{0,H}=A_H, A_{1,H}=B̃_H,          (60.5)

uniformly in every physical frame W and every true supply of total
length T. H is uniform probability in angle on each complete physical
orientation circle, with weight 1/2 on each orientation. At h=1 push
this measure forward to the single physical alternative circle; duplicate
orientation labels have no effect. The closure δ_k is fixed, entries
are uniformly positive, and one frame remains shared across all blocks.
These are unnormalized-sector, trace-one physical states and mixtures.

Here is why the linear factor in the pinned proposition applies. For
fixed closure and orientation, the nine positive entry square roots are
algebraic Laurent functions of z=e^{it} on a fixed finite normalized
Riemann surface. The lifted real circle is embedded and has a pole-free
analytic collar. Every sector amplitude against a test vector is a
linear combination of products of T such roots, with its unchanged
factor 3^(-B/2). Its poles occur only over 0,∞ with orders O(T).
Cut the surface along the lifted circle. On either component the
Dirichlet Green functions for these fixed poles vanish at the boundary
and are O(|Im t|) in the collar. Subtracting their pole-weighted sum
from log|f| and applying the maximum principle gives
|f(t+iy)|≤exp(C_hT|y|)max_real|f|. Zeros cause no difficulty for this
subharmonic inequality. Cauchy's estimate on radius c_h/(T+1) yields
max_real|f'|≤C_h(T+1)max_real|f|. An arc of length c_h/(T+1) around
a maximum then has |f| at least half its maximum. Integrating |f|²
over Haar gives |f(t)|²≤C_h(T+1)∫|f|²dH. Apply this to each true
endpoint sector and sum, then include the orientation weight. Testing
against all physical vectors proves precisely (60.5). The constants
are independent of B because each amplitude still has total degree T.

By (60.5), for every effect E,
Tr(ρ_{W,k}E)≤L_{δ_k}(T+1)Tr(A_{k,H}E). Apply this to the two error
effects of the grouped Haar test. Their sum of prior errors is ≤8K_H
by (60.4); each worst conditional error is therefore ≤C_h(T+1)K_H.
Combining with (60.3) proves the collective assertion of Theorem 57.1.
The lower Bayes comparison alone could not prove this upper assertion.

The linear domination extends to a prior π_k≥κ_kH with a fixed κ_k>0,
with constants multiplied by κ_k^(-1). It does not follow for arbitrary
full-support, singular or supply-dependent priors without such a uniform
lower bound. For example, the full-support density proportional to
(1-cos(t-t_*))² near a quadratic maximum of a one-edge-sector mass
p(t)^T has mean O(p(t_*)^T T^(-5/2)), requiring domination factor at
least order T^(5/2). This is the explicit limitation after Proposition
14.1. The all-prior statements (60.2)–(60.3) do not require domination.

## 61. Endpoint support information and the open pair band

The reversible undirected-count receiver of §52 accepts the enlarged
space P_U(S), which contains every actual h=1 alternative support but
also the amplitudes of all positive symmetric transitions. Thus
supp B̃₁≤P_U implies K≤Tr(AP_U). A lower bound on Tr(AP_U), or its
matched exponent J_*<E_pair(1), gives no lower bound on K, F or the
optimal physical risk. That reversed implication is the first defect
in treating §54's receiver exponent as a full-model counterexample.

There is an explicit physical missing direction. Fix a seven-edge
closed path sector at j. Select the six complete undirected cells C_m
with each of the three off-diagonal undirected edges used once and loop
profile either 4 at k or 2 at each of k,l. Put L₀=1+2r,

    C₁=1/3+2r²/(3L₀²),
    z_w=(1-C₁)/|C_m| for the profile 4 at k,
    z_w=-2C₁/|C_m| for the profile 2 at k,2 at l,
    z_w=0 otherwise.                                (61.1)

Every cell is nonempty by inserting its loops into a triangle. Include
both orientations and all legal loop orderings, so z lies in ran P_U.
For symmetric N, the average amplitude in C_m is
3^(-1/2)√(N₀₁N₁₂N₂₀)∏N_kk^{m_k/2}. The actual alternative has
ΣN_kk=L₀ and ΣN_kk²=L₀²/3+2r²/3, since its diagonal cosine radius
is 2r/3. Consequently

    ⟨z,v_N,jj⟩=3^(-1/2)√(N₀₁N₁₂N₂₀)
                [ΣN_kk²-C₁(ΣN_kk)²]=0.             (61.2)

The null diagonal radius is r/3, giving C₀=1/3+r²/(6L₀²).
Path reversal bijects the two orientations within every complete cell.
The null overlap is therefore

    ⟨z,v_M,jj⟩=(√F_M,++√F_M,-)/(2√3)
                       ·L₀²(C₀-C₁)≠0,             (61.3)

because L₀²(C₀-C₁)=-r²/2. The normalized |z⟩⟨z| is an actual
alternative-dark effect inside P_U with positive null probability.
This proves strict support inclusion in a null-visible direction, not
an asymptotic exponent for the omitted information.

Nor can the old no-click decision be continued by support continuity.
At any closure δ<1 the off-diagonal symmetric entries have sum 1-r
and cosine radius r(1+δ)/3; cyclic skew is r(1-δ)/(2√3). Expanding
their two cycle products gives, up to orientation exchange,

    F_δ,+-F_δ,-=r(1-δ)[(1-r)²-r²δ]/(3√3)>0.         (61.4)

Thus d_δ(W)>0 for every frame if δ<1, but d₁≡0. The passing transfer
of the triangle click instrument is M_δ³-d_δI, whose column sums are
1-d_δ. A true block of length ℓ has no-click probability
(1-d_δ)^{floor(ℓ/3)}, and a full supply has exactly (1-d_δ)^V.
Compactness gives a positive minimum d_h for every fixed h<1. If
B=o(T), V∼T/3 and this probability vanishes exponentially. The rule
“alternative iff no clicks” then has alternative error tending to one.
Since P_U≤P_good, the longer reversible-support one-sided test also
fails in this way. The full-record likelihood decision retains the
clicks and avoids this failure; it uses neither stationary restarts nor
continuity of support projectors.

Precisely, the still open general assertion is the original common-floor
upper bound, uniformly over the allowed independent Borel priors and
deterministic B=o(T) supplies, at every fixed contrast outside the
already proved small-h regime and every as-yet-uncovered
0<s<E_pair(h):

    F_S(e^{-sT})≤exp[-(E_pair(h)+s)T+o(T)].           (61.5)

Section 15 already covers a nonempty small-s interval at every fixed h;
§§45–48 cover the full band for 0<h<h_* with existential h_*>0.
Other previously covered subintervals remain covered. The new (60.3)
has coefficient C_E(h)+ε_h+s, not E_pair(h)+s, and does not close the
remaining band, including at h=1. No full-model counterfamily is given.
The exact larger-contrast unrestricted minimax exponent and exact Haar
floor rate in the remaining band are likewise not identified. Further
progress must retain the actual fixed-radius alternatives and control
the original continuous Gram spectrum, or give an actual-prior lower
bound on the original F or optimal error. A receiver's shortfall or
finite support inclusion alone cannot supply that converse.

## 62. Sources and verification boundary

[S14]: https://github.com/the-omega-institute/trureturing-source-theories/blob/8cc022cc1f63b6e7f7c0fc8aa52cf8f7f626bd32/docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md#L714-L750

The exact source is Theory 8cc022cc1f63b6e7f7c0fc8aa52cf8f7f626bd32,
this manuscript, SHA-256
48a4511be65862019f58e6974ca07bf8aa5aee76d6194d69a3903c5615b412a1.
The physical model and edge tilt argument are §§1–2, 9, 13 and 45;
the original spectral definitions are (45.1)–(45.2). Proposition 14.1
and its immediately following density qualification give the exact
grouped-test and Haar hypotheses reproduced in §60; §47 restates them.
The null cycle bound is (49.3); the endpoint receiver and its limitation
are §§50–55. The existing small-s and small-h closures are §§15, 45–48.
All these dependencies were read in the immutable local source object.

The complete native author proof is crossdomain-dec06-round12/mps/proof.txt,
“A physical high-contrast stabilization, and the limit of the endpoint
counterexample”. The independent Pro audit is the complete sibling
mps-review-oracle-answer.txt. The present independent source check and
derivation resolve its Proposition-14.1/Haar caveat, with kernel and
error-normalization conventions explicit. The far-pair comparison in
(58.10) is to the global C_E(1); no stronger pairwise statement from
the audit is needed. The finite no-click exponent is floor(ℓ/3) per
block, as in (57.6), rather than one passing trial for every block.

Main is fixed at d640932c76fbe70fd4672b594d7c2d9818960e0e and its
Mathlib pin is 56a005855ea17e0b0958f73ec801ae140b0a1679. The targeted
formal sources StationaryGramRank.lean, ChernoffInformationZeroCriterion.lean,
MarkovAdditiveGlobal.lean and InwardArborescence.lean supply finite
Gram/nullity, classical information, Perron/Doob and directed-tree
infrastructure; none is claimed to formalize this physical continuum
theorem. No finite-pure-label Gram theorem, independently resampled-frame
Chernoff theorem, iid quantum-type theorem or literature priority claim
is imported into the proof.

The independent-verification.py and independent-verification.json in
crossdomain-dec06-round12/mps-review retain immutable-source receipts,
exact rational margin checks and bounded deterministic physical-word
and original-operator consistency checks; native-terminal.log and
native-terminal-result.json retain actual execution and exit status.
Those finite checks corroborate the analytic proof, not certify a
continuum by sampling. This is an ordinary analytic result, with no
Lean build, kernel verification, official acceptance or external posting.

## 追加锚（本行以下为增补区）

## 63. Physical count pinching can change the floor exponent

**Theorem 63.1 (Finite real twirl and exact count-floor rate).**
Use the physical stationary-edge family of §61. Fix one pair of
actual transition matrices $M,N$, and use independent Dirac priors
at their frames. For lengths $\ell_b\ge1$, put
$T=\sum_b\ell_b$, let $B$ be the number of true blocks, and set
$R(S)=B\log(eT/B)$. The aggregate directed-count pinching is a
twirl over fewer than $2\binom{T+8}{8}$ real orthogonal physical
sign operators, independent of the frames. At the original
regularization $\exp(-sT)$, $s\ge0$, its floor satisfies
$$
 \log F_{\mathrm{count}}(e^{-sT})
   =-T J_{M,N}(s)+O_{M,N}(R(S)),
 \qquad
 J_{M,N}(s)=\min_{q\in\mathcal F_3}
        \max\{I_M(q)+I_N(q),\,2s+|I_M(q)-I_N(q)|\}.
\tag{63.1}
$$
Here $\mathcal F_3$ is the set of balanced directed probability
flows, $\pi_j=\sum_i q_{ij}$, and
$I_M(q)=\sum_{ij}q_{ij}\log(q_{ij}/(M_{ij}\pi_j))$.
The error is uniform in $s$ and is $o(T)$ on every $B=o(T)$
supply, including uneven block lengths.

Proof. Encode the $\binom{T+8}{8}$ possible count arrays
injectively by $k=\lceil\log_2\binom{T+8}{8}\rceil$ bits.
For every binary string $g$ of length $k$ apply the sign given
by its binary dot product with the count code of each legal
physical path. Extend by the identity on illegal paths.
Character orthogonality gives exactly the count pinching
on their legal support. Endpoint tuples remain separated.
For a tuple $z$ and an aggregate count $n$, let $N_z(n)$ be
its number of physical paths. The two actual eigenvalues
on a nonempty cell, on the same normalized uniform vector,
are
$$
 p=3^{-B}N_z(n)\prod_e M_e^{n_e},\qquad
 r=3^{-B}N_z(n)\prod_e N_e^{n_e}.
$$
Without renormalizing endpoint sectors, the floor is the
sum of $pr e^{-2sT}/(p+r+e^{-sT})^2$ over cells. With
$x=-\log p/T$, $y=-\log r/T$, its summand's logarithm
differs from $-T f_s(x,y)$ by at most $2\log3$, where
$f_s(x,y)=x+y+2s-2\min(s,x,y)$.

The multiplicity bound in §53 gives, in one block of length
$\ell$, entropy $H(n/\ell)=-\sum_{ij}(n_{ij}/\ell)
\log(n_{ij}/\sum_i n_{ij})$ in the exponent, with a factor
between $(\ell+1)^{-11}$ and 1. There are at most
$\prod_b(\ell_b+1)^9$ ways to distribute aggregate counts
among blocks. Conditional entropy is concave, so
$\log N_z(n)\le T H(n/T)+9\sum_b\log(\ell_b+1)$.
Adding one bookkeeping closing edge to each block and
normalizing gives a balanced flow $q'$ within $O(B/T)$
of $n/T$. These edges are used only in the count comparison.
The continuity bound for entropy on the fixed alphabet and
bounded logarithms of transition entries give an error
$O_{M,N}(R(S))$ in the exponents. The actual factor $3^{-B}$
fits this same error. In particular $x,y$ can be written as
$I_M(q')+d,I_N(q')+d$ up to $O(R(S)/T)$, with $d\ge0$.
The common shift accounts for the multiplicity shortfall.
The function $f_s(x+d,y+d)$ is nondecreasing in $d\ge0$,
and its Lipschitz constant in $x,y$ is uniform in $s$.
Thus every summand is at most
$\exp[-T J_{M,N}(s)+O(R(S))]$. The at most
$9^B\binom{T+8}{8}$ cells cost another $O(R(S))$.

For the lower bound let $q$ minimize the variational formula.
In each block of length at least 13 use the cycle rounding
of §53 to obtain a closed path at vertex 0 with counts within
$O(1)$ of $\ell_b q$. In shorter blocks use loops there.
The aggregate counts differ from $Tq$ by $O(B)$.
The product of the individual lower multiplicity bounds
bounds the resulting aggregate cell below, and the preceding
upper bound applies to this same cell. Hence $x,y$ differ
from $I_M(q),I_N(q)$ by $O(R(S)/T)$. Its single contribution
proves the reverse inequality. Finally $f_s(x,y)$ equals
$\max(x+y,2s+|x-y|)$, giving the formula as stated.

## 64. The loss persists at a fixed interior regularization

**Theorem 64.1 (Exponential separation from the unpinched physical floor).**
Let $e=-2\log\rho(\sqrt{M\circ N})$, where the square root
is entrywise, and assume $M\ne N$. There is $a_{M,N}>0$
with $J_{M,N}(s)=e$ for $0\le s\le a_{M,N}$.
At the Chernoff rate
$C=\max_{0\le t\le1}-\log\rho(M^t\circ N^{1-t})$ one has
$J_{M,N}(C)=2C$. In the original physical experiment,
$$
 \log F_{\mathrm{original}}(e^{-sT})=-(e+2s)T+O(B+1).
\tag{64.1}
$$
For a pair attaining $e=E_{\rm pair}(h)$, the deficit of the
pinched exponent from the target $e+C$ at $s=C$ is at least
$(1-3900625/6219852)e$.

Proof. For $H_t=M^t\circ N^{1-t}$ let $D_t$ be its
column-stochastic Perron transform and $q_t$ its stationary
flow. In the mean logarithm the Perron potential cancels
by flow balance. Thus
$t I_M(q)+(1-t)I_N(q)+\log\rho(H_t)=I_{D_t}(q)\ge0$,
with equality at $q_t$. At $t=1/2$ the minimum of
$I_M+I_N$ is $e$. Both rates at $q_{1/2}$ are positive.
If one were zero, positivity forces $D_{1/2}$ to equal
that transition matrix. The other matrix would then be
diagonally similar to its multiple by $\rho(H_{1/2})^2$.
Since both are stochastic this factor equals one, and the
positive left fixed vector is unique, so the two matrices
are equal. Taking $a_{M,N}$ as the smaller of the two rates
at $q_{1/2}$ proves the plateau. The Chernoff maximizer is
interior since the endpoints give zero and $e>0$. The
pressure derivative there implies equal rates $C$ for its
flow. Equation (63.1) gives $J(C)=2C$.

In the unpinched experiment one positive eigenvalue per
hypothesis and endpoint tuple is the squared path norm.
Each lies between $(a/9)^B$ and $(b/9)^B$ by the entry band
of §13. The sum of the squared overlaps of the endpoint
path vectors is $\exp[-eT+O(B)]$ by the same Perron power
bounds. In the original denominators these endpoint masses,
together with $e^{-sT}$, cost at most $\exp[O(B+1)]$.
This proves (64.1). Proposition 24.3 gives
$C\le(3900625/6219852)e$ for the physical pair.
In particular the exponent gap between the two floors is
$2s$ throughout the plateau and $e$ at $s=C$. This excludes
a subexponential comparison in the direction needed to
deduce the original floor upper bound from this pinching.
The remaining original interval concerns the unpinched states.

## 65. One-edge frame rotations and physical unitary covariance

**Proposition 65.1 (Exact cubic trace obstruction).**
For the actual one-edge state at closure $\delta$, its
cubic trace as a function of frame angle $\theta$ is
$$
 \operatorname{Tr}(\rho_\delta^{(1)}(\theta)^3)
 =c_\delta+\frac{r^3(1+\delta)^3}{324}\cos(3\theta).
$$
For every unitary $U$ a shift by $\alpha$ has uniform
trace-norm error against conjugation by $U$ at least
$r^3(1+\delta)^3|\sin(3\alpha/2)|/(6b^2)$.

Proof. The state is diagonal with entries $M_{ij}/3$.
In the angular chart each fixed offset occurs with all
three cosine phases $0,\pm2\pi/3$. Their cosines sum to
zero, their squares sum to $3/2$, and their cubes sum to
$3\cos(3\theta)/4$. This gives the cubic trace.
For the shifted state and the conjugated state the
operator norms are at most $b/9$. Telescoping the cubic
trace difference bounds it by $3(b/9)^2$ times their
trace distance in full norm. Take the maximum of the
cosine difference over the angle.

## 66. Source and checks

The statements use the physical tensors, true endpoints
and cumulant rates in §§13, 24, 53 and 61. The finite replay
checks the legal path masses, count characters and a
two-edge instance at the original denominators. The rate
proof uses count bounds with an explicit remainder valid
for highly uneven true block lengths.

## 追加锚（本行以下为增补区）

## 67. The unpinched floor for separated frame supports

**Theorem 67.1 (Uniform bounds over all atom weights).** Keep the physical model, endpoint masses and regularization of §45. Fix $0<h\le1$. In each of the two classes let a prior have finite support in the distinct physical transition matrices, of sizes $n_0,n_1$. Within either support let distinct matrices have Frobenius distance at least $\gamma>0$. Put $n_*=\max(n_0,n_1)$, $c=a/(8b)$ with the entry-band constants of §35, and suppose
$$
(n_*-1)(3/a)^B e^{-c\gamma^2(T-B)/2}\le1/2.
$$
Writing $E=E_{\rm pair}(h)$ and $L=27b^2/a^4$, the original floor at every $q>0$ obeys $F_{\mathcal S}(q)\le n_0n_1 L^B e^{-ET}q^2$. The collective projection onto the null support has zero null error and alternative error at most $4n_0n_1 L^B e^{-ET}$ uniformly on the specified sets. In particular, for supports allowed to vary with $T$, the exponential bounds have $o(T)$ overhead whenever $B+\log(n_0n_1)=o(T)$ and the displayed separation condition holds. There is no lower bound on atom weights.

Proof. In an endpoint sector $z$, normalize each physical path column of (45.1) to unit length. For any pair $M,N$ write $G=\sqrt{M\circ N}$. Its column deficits $d_j=1-\sum_i G_{ij}$ equal $\tfrac12\sum_i(\sqrt{M_{ij}}-\sqrt{N_{ij}})^2$. Thus $\sum_j d_j\ge(3/8b)\|M-N\|_F^2$. Since $G_{ij}\ge a/3$, the sum of each column of $G^2$ is at most $1-(a/3)\sum_jd_j$. The one-step column sums are at most one, so
$$
(G^\ell)_{ij}\le e^{-c\|M-N\|_F^2\lfloor\ell/2\rfloor}.
$$
The normalized path overlap in one block is $(G^\ell)_{ij}/\sqrt{(M^\ell)_{ij}(N^\ell)_{ij}}$, and the denominator is at least $a/3$. Multiplying over blocks and using $\sum_b\lfloor\ell_b/2\rfloor\ge(T-B)/2$ gives the stated row-sum bound on the off-diagonal of either within-class Gram matrix. Each matrix $H_i$ consequently satisfies $H_i\ge I/2$ in every sector.

Write $V_i$ for the synthesis matrix of the normalized columns in that sector and $\Pi_i$ for its range projection. The positive eigenvectors of the original mixture span this range for any strictly positive weights on the chosen support. The orthonormal columns of $V_iH_i^{-1/2}$ give
$$
\operatorname{Tr}(\Pi_0\Pi_1)=\|H_0^{-1/2}V_0^*V_1H_1^{-1/2}\|_2^2\le4\|V_0^*V_1\|_2^2.
$$
For each cross-class pair, a positive left Perron vector of $G$ has coordinate ratio at most $b/a$, by its eigenvector equation and the entry bounds. Thus every column sum of $G^\ell$ is at most $(b/a)\rho(G)^\ell$. Also every entry of $M^\ell,N^\ell$ is at least $a/3$. In the sum over sectors it is convenient to keep the actual masses. In each block
$$
\sum_{i,j}\frac{(G^\ell)_{ij}^2}{(M^\ell)_{ij}(N^\ell)_{ij}}
\le(3/a)^2\,3(b/a)^2\rho(G)^{2\ell}.
$$
Multiplication over blocks gives the factor $L^B$. The sum of $\operatorname{Tr}(\Pi_0\Pi_1)$ over sectors is at most $4n_0n_1 L^B e^{-ET}$. In (45.2), $\lambda\mu/(\lambda+\mu+q)^2\le1/4$, giving $F_{\mathcal S}(q)\le n_0n_1 L^B e^{-ET}q^2$. For the test use the direct sum of the $\Pi_0$ as the null effect. Every alternative state is supported by the corresponding $\Pi_1$, and its error is bounded by the sum of the same overlap traces because its sector densities have operator norm at most one. This proves the error estimate with the same $L^B$. The sector normalizations were used to bound support projections, while the floor uses the original mixture eigenvalues and the common $q$. $\square$

An exact prior-dependent exponent follows when the supports are fixed and a pair minimizing the Perron exponent among them has weights with logarithms $o(T)$. In that case the proof of Theorem 64.1 bounds the sum of squared unnormalized overlaps for the pair below by $e^{-E_{\rm supp}T-O(B)}$. Its weights give the same lower bound for $\operatorname{Tr}(A\mathsf B)$ up to $e^{-o(T)}$. Since the eigenvalues in (45.2) are at most one, for $0<q\le1$ one has $F_{\mathcal S}(q)\ge(q^2/9)\operatorname{Tr}(A\mathsf B)$. The proof of Theorem 67.1 uses $E_{\rm supp}$ as well, giving the exact exponent $E_{\rm supp}+2s$ at $q=e^{-sT}$. General independent Borel frame mixtures at arbitrary fixed contrast remain open in the small-$s$ band.

## 追加锚（本行以下为增补区）

## 68. Linked continuation for collapsing physical supports

The proof continues in [Stationary edge MPS with segmented measurements: Continuation I](STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS_CONTINUATION_I.md#68-arbitrarily-collapsing-pairs-in-the-original-stationary-floor), §§68–70: arbitrary collapsing pairs, separated collections of pair clusters, and matching exponents with the precise cluster-mass scope. It retains the physical measures and common-floor denominators of §§13 and 45 and the risk comparison of §14, extending the fixed-pair and separated-support results of §§64 and 67.

The continuation requires one true block of at least three edges, automatically present eventually when $B=o(T)$, and constructs an actual collective null-support projection. Within each pair there is no gap or positive-weight lower bound; different cluster carriers must satisfy its stated separation condition. The general arbitrary-contrast Borel-prior band remains open.

## 追加锚（本行以下为增补区）
