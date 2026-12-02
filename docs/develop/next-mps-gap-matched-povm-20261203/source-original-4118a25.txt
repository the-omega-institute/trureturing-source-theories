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
