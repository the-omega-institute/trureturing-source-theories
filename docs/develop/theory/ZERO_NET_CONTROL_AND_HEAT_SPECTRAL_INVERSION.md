# Zero-net control and heat spectral inversion

## 1. Scope and provenance

At a collocated port, the energy of a zero-net terminal control records a time-centered Gramian. Its derivative recovers the average-minus-endpoint heat response by a positive operator square root. Exact data determine the visible positive-rate spectral measure. On positive-time windows the relative heat response has a dimension-free, sharp square-root modulus in uniform Gramian noise. Equal global heat traces can conceal distinct boundary responses, and even identical boundary responses can conceal different network topologies. In normalized finite relative-modular models, entropy is discontinuous without control of the small-rate logarithmic tail.

This volume uses the repository’s `generic-v1` claim format and append anchor. It draws on the ordinary proofs and independent audits dated 24 November 2026, summarized below. This volume was composed by Codex from those materials using the source-theories writing template. The input proofs and their independent reviews were produced in separate workspace tasks. The manuscript preparation replayed the rational certificate and compares the formal claim with the reviewed Lean source. The formal-stage citation in §3 names the single declaration corresponding to the claim lead. The analytic, geometric and entropy arguments are ordinary mathematics.

## 2. Ordered Gramian and exact inversion

Let $A\ge0$ be self-adjoint on a real or complex Hilbert state space and let $B$ be a bounded map from the Hilbert port space $U$ into the state space. The load is $Bp$ and the observation is $B^*$. Write $\mu(D)=B^*E_A(D)B$ for the positive operator-valued spectral measure and $K(t)=B^*e^{-tA}B$ for the collocated kernel. The initial state is zero, the constraint is $\int_0^T p=0$ in $U$, and the effort is $\int_0^T\|p\|^2$. The vector constraint imposes zero integral at each port.

After reversing time, the terminal map on the closed subspace of zero-mean inputs is $L_Tq=\int_0^T K(r)q(r)\,dr$. Put $M_T=T^{-1}\int_0^T K(r)\,dr$. Orthogonal projection onto the constraint subspace subtracts the mean, so $(L_T^*v)(r)=(K(r)-M_T)v$. Thus the Gramian and squared support function of the unit-effort outputs are

$$
W(T)=L_TL_T^*=\int_0^T (K(r)-M_T)^2\,dr,\qquad
\sup_{\|q\|_2\le1}\operatorname{Re}\langle v,L_Tq\rangle=\sqrt{\langle v,W(T)v\rangle}.
$$

Squaring and polarizing the support function recovers $W$ from the extended minimum effort. In finite port dimension $\operatorname{ran}W=\operatorname{ran}L_T$ by taking orthogonal complements of $\ker L_T^*$. On that range the minimum effort is $\langle y,W^\dagger y\rangle$, attained by $L_T^*W^\dagger y$. This control reaches $y$ and is orthogonal to $\ker L_T$, which proves minimality. The effort is infinite off the range. The support-function argument works in arbitrary port dimension and allows nonclosed range.

The integrals exist in operator norm as improper integrals at zero. The heat kernel is bounded by $\|B\|^2$ there and norm-continuous at positive times by the uniform bound on $\lambda e^{-t\lambda}$. With $P=\int_0^T K(r)\,dr=TM_T$, expansion retains the ordered cross terms $-PM_T-M_TP$. Hence

$$
\begin{aligned}
W(T)&=\int_0^T K(r)^2\,dr-TM_T^2,&
M_T'&=(K(T)-M_T)/T,\\
W'(T)&=K(T)^2-M_T^2-T(M_T'M_T+M_TM_T')\\
&=K(T)^2-K(T)M_T-M_TK(T)+M_T^2=(M_T-K(T))^2 .
\end{aligned}
$$

Since $F(T)=M_T-K(T)=\int\phi(T\lambda)\,\mu(d\lambda)$ with

$$
\phi(x)=\int_0^1 e^{-ux}\,du-e^{-x}=x\int_0^1 u e^{-ux}\,du,
$$

$F(T)$ is positive and is the unique positive square root of $W'(T)$. The function $\phi$ vanishes at zero and is strictly positive at every positive rate. Taking quadratic forms shows $\ker F(T)=\ker\mu((0,\infty))$. If $W(T)v=0$, the squared norm of $(K(r)-M_T)v$ integrates to zero and vanishes at $r=T$ by continuity. Conversely, on $\ker\mu((0,\infty))$ the response is constant in time. Thus $\ker W=\ker W'=\ker F$ at every positive horizon.

Integrate $M_T'=-F(T)/T$ and use $K=M_T-F$. For $0<t\le H$ this gives

$$
K(t)-K(H)=\int_t^H F(s)\,\frac{ds}{s}-F(t)+F(H).
$$

The spectral theorem gives $K(H)\to\mu(\{0\})$ strongly as $H\to\infty$, and the averages converge to the same limit. The limit is in norm for finite port dimension. Sending $H$ to infinity recovers the positive-rate Laplace curve with an improper integral in the same topology. The zero atom cancels identically and can be supplied by a calibrated $B^*B$, by subtracting the recovered positive-rate mass. For a connected lumped path of known total length $L$, it is $\mathbf 1\mathbf 1^*/L$ at distinct vertex ports. On any connected capacity graph with two distinct observed vertices, the off-diagonal of $K(0)$ is zero, so the common stationary entry is the negative of the corresponding off-diagonal positive-rate mass. For one port the ambiguity occurs physically. Capacities and conductance $(1/2,1/2,1/4)$ and $(1/3,1/6,1/9)$ on a single edge give $1+e^{-t}$ and $2+e^{-t}$ at the first vertex, hence identical effort curves.

For exact data on an open horizon interval, complexify real spaces when needed. The curve $W$ extends holomorphically to $\operatorname{Re}z>0$ by

$$
W(z)=z\left(\int_0^1 K(uz)^2\,du-\left(\int_0^1 K(uz)\,du\right)^2\right).
$$

Here $K(z)=B^*e^{-zA}B$ is holomorphic and bounded on the half-plane by spectral calculus. Truncating the $u$ integrals at $u=\varepsilon$ gives holomorphic terms converging locally uniformly as $\varepsilon\downarrow0$. The identity theorem therefore gives equality at all positive horizons from equality on the interval. For uniqueness of the positive-rate measure, push the difference of two candidates under $\lambda\mapsto e^{-\lambda}$ to $[0,1]$. Its scalar matrix elements integrate all positive powers to zero by the reconstructed transform at integer times, and integrate the constant to zero by the time-zero limit. Polynomial density determines each finite measure, hence the operator measure. Conversely, equal positive-rate measures leave only a constant difference in $K$, which vanishes upon centering. Finite networks have entire kernels and entire $W$. Exact continuation supplies uniqueness in this argument. The window estimate in §4 concerns a relative kernel on the observed time scale.

## 3. Formal endpoint first reveal

### 3.1 Statement

**Theorem 3.1.** Let $p,q$ be two paths of $n$ strictly positive edge lengths indexed by $0,\ldots,n-1$ from the marked endpoint. Suppose $0<k<n$, the lengths agree at every index $i<k$, and the lengths at index $k$ differ. For a path $p$, give each endpoint half the incident length as mass and each interior vertex half the sum of its incident lengths. With $M_p$ the diagonal mass matrix and $S_p$ the path stiffness with conductance reciprocal to edge length, put $J_p=M_p^{-1/2}S_pM_p^{-1/2}$ and $\mu_r(p)=(J_p^r)_{00}/m_0(p)$. In $\mathbb R[[X]]$ let $H_{p,c}=c+\sum_{r\ge0}(-1)^r\mu_r(p)X^r/r!$, where $c\in\mathbb R$, and let $\mathcal A$ divide the coefficient of degree $r$ by $r+1$. Put $\mathcal W(H)=X(\mathcal A(H^2)-(\mathcal A H)^2)$. For arbitrary independent real offsets $c,e$, the difference $D=\mathcal W(H_{p,c})-\mathcal W(H_{q,e})$ obeys

$$
[X^d]D=0\quad(d<2k+2),\qquad
[X^{2k+2}]D=-\frac{\mu_1(p)(2k)\big(\mu_{2k}(p)-\mu_{2k}(q)\big)}{(2k+2)!}\ne0 .
$$

### 3.2 Proof of the formal statement

Compress both normalized stiffness matrices to vertices $0,\ldots,k-1$, retaining their original diagonal entries. These compressions agree. The last retained diagonal uses the shared edge $k-1$, and each retained bond uses masses at retained vertices. A contribution to $(J^r)_{00}$ is a closed walk with steps of size at most one. A walk reaching $k$ takes at least $2k$ steps, and at length $2k$ there is exactly one, with $k$ steps out and $k$ back. All lower moments agree and the additional term at $2k$ is the product of the squares of the first $k$ bonds divided by the common $m_0$. If $\ell_i$ denotes the common length at index $i<k$, then the moment difference is

$$
\mu_{2k}(p)-\mu_{2k}(q)
=\frac{1}{m_0}
 \frac{\prod_{i=0}^{k-2}(J_p)_{i,i+1}^2}{\ell_{k-1}^2 m_{k-1}}
 \left(\frac1{m_k(p)}-\frac1{m_k(q)}\right).
$$

The empty product is one. Because $k<n$, $m_k$ is the interior mass averaging edge $k-1$ with the differing edge. The reciprocals differ and the prefactor is positive. The shared linear moment is $\mu_1=1/(\ell_0m_0^2)>0$.

The formal identity $(X\mathcal A G)'=G$ gives $X(\mathcal A H)'=H-\mathcal A H$. The product rule yields $\mathcal W(H)'=(\mathcal A H-H)^2$. A constant shift leaves $\mathcal A H-H$ unchanged and both Gramians have zero constant term. For $F_p=\mathcal A H_{p,c}-H_{p,c}$ and $F_q=\mathcal A H_{q,e}-H_{q,e}$, the derivative difference is $(F_p-F_q)(F_p+F_q)$. Its factors start in degrees at least $r=2k$ and $1$. Their coefficients at those degrees are $-r(\mu_r(p)-\mu_r(q))/((r+1)r!)$ and $\mu_1(p)$, respectively. Their product is the coefficient in degree $r+1$ of the derivative difference. Formal integration divides it by $r+2$ and fixes the constant at zero, proving the displayed formula and nonvanishing.

The formal-stage counterpart is `D5.S3.Quantum.Jacobi.NeumannHeatGramianJet.first_reveal`. Its endpoint truncation is `EndpointMomentTruncation.first_omitted_moment`. The reviewed scoped Lean report for implementation commit `01a5b8d17a09d3bc853d9353de90f39aca626a1f` records a successful build and report, with axiom closure `Classical.choice`, `Quot.sound` and `propext` for the declaration. The PR head `412bdf4b690c7d162a3f308698ba9b2a06641682` carries the frozen-state artifact and has the same Lean source. The power series statement concerns the nonempty common prefix and arbitrary offsets. Section 5 gives the ordinary analytic interpretation. [Lean source at PR head](https://github.com/the-omega-institute/trureturing/blob/412bdf4b690c7d162a3f308698ba9b2a06641682/D5/S3/Quantum/Jacobi/NeumannHeatGramianJet.lean#L304) · [PR #33867](https://github.com/the-omega-institute/trureturing/pull/33867)

## 4. Sharp stability on a positive-time window

The pairwise bound holds for every positive operator-valued measure on $[0,\infty)$ with bounded total operator, including compressed spectral measures with unbounded generator and arbitrary Hilbert port dimension. Take $0<a<H$ and $\delta=\sup_{[a/2,H]}\|W_1-W_2\|$. With $J_i(t)=K_i(t)-K_i(H)$, for $a\le t\le H$,

$$
\|F_1(t)-F_2(t)\|\le C\sqrt{\delta/t},\qquad
\|J_1(t)-J_2(t)\|\le C\sqrt{\delta}\left(3/\sqrt t-1/\sqrt H\right).
$$

The choice $C=2+840(3-q)/(1-q)^2$, with $q=2^{-1/3}$, is independent of rank, port dimension, spectral gaps and the total masses of the two measures. For scalar or jointly diagonal curves $C=8$ works. For observations within $\eta$ of an admissible curve, selecting any admissible fit within $\eta$ gives $\delta\le2\eta$ from the truth and the same error bound for its anchored response. This is a conditional stability estimate in the class of collocated heat curves. A calibrated $K(H)$ supplies an absolute value.

The mechanism is the relative Loewner bound $-F/t\preceq F'\preceq F/t$ and $-4F/t^2\preceq F''\preceq4F/t^2$. These follow by integrating $|x\phi'|\le\phi$ and $|x^2\phi''|\le4\phi$. In the scalar case set $S=F_1(t)+F_2(t)$ and $r=\sqrt{\delta/t}$. If $S\le r$, positivity gives the bound. Otherwise a backward slope over length $d=tr/(2S)\le t/2$ bounds $|(W_1-W_2)'(t)|$ by $2\delta/d+8S^2d/t$, using the relative first derivative bound on $[t-d,t]$. Divide by $S$ to obtain $8r$. In the operator proof, writing $G=W_1-W_2$ and $P_i=(I+F_i/L)^{-2}$ at scale $L\ge r$, one estimates $P_1G'P_2$ by a backward weighted mean with vanishing first moment. Integration by parts gives a noise cost $O(\delta/d+\delta/t)$ and the ordered product rule gives a bias $O(L^2 d^2/t^2)$. With $d=(t/2)(r/L)^{2/3}$, the sum is $O(L^{2/3}r^{4/3})$. Dyadic spectral projections of the two roots at the target time give cross blocks for the equation $F_1(F_1-F_2)+(F_1-F_2)F_2=G'$. At largest band scale $L$ the regularizers have bounded inverses on the bands and the Sylvester inverse costs $O(1/L)$. The block decay $O(r\,2^{-j/3})$ at band index $j$, with $2j+3$ blocks of that index, is summable in operator norm. The low–low block costs at most $2r$. The integral in §2 gives the kernel bound.

Sharpness already holds for a physical one-port, two-node network. Take capacities $1,m>0$ and conductance $\alpha m/(1+m)$ with port at the first vertex. Put $w=m/(1+m)$. Then $K_{\alpha,w}(t)=1-w+w e^{-\alpha t}$ and $W_{\alpha,w}'(t)=w^2\phi(\alpha t)^2$. For $\alpha=1,2$ and $w\downarrow0$, the Gramian and derivative gaps are of order $w^2$, and the gaps in $F$ and the anchored kernel on a nondegenerate window are of order $w$. The coefficient functions of these gaps are analytic and nonidentical, as seen from their expansions at zero. Midpoint data force an error at least half the kernel separation for one of the pair. Each Gramian has full port support and the rates stay in $[1,2]$. A second witness uses $m=1$ and compares rates $\rho,2\rho$ as $\rho\downarrow0$, keeping the visible weight fixed. Here $\phi(x)=x/2+O(x^2)$ gives Gramian separation of order $\rho^2$ and kernel separation of order $\rho$.

For direct derivative noise $\|W_1'-W_2'\|_\infty\le\epsilon$, positivity and operator monotonicity of the square root give $\|F_1-F_2\|\le\sqrt\epsilon$. Indeed each positive square is bounded above by the other plus $\epsilon I$, and $\sqrt{G+\epsilon I}\preceq\sqrt G+\sqrt\epsilon I$. The window formula gives $\sqrt\epsilon(2+\log(H/t))$. With a known common support and both roots bounded below there by $\gamma I$, the Sylvester integral gives $\epsilon/(2\gamma)$ for the root difference. This linear power for derivative noise is attained by varying one rate near a fixed positive rate with a nonzero derivative of the anchored kernel. The earlier absolute-derivative bounds for estimating $W'$ by finite differences give explicit but weaker uniform-$W$ rates under a mass bound. The relative argument above establishes the square-root endpoint for uniform-$W$ data. The modulus concerns heat on the window. Moving a fixed positive residue from $\lambda$ to $\lambda+\varepsilon$ gives arbitrarily close heat data with a fixed total-variation distance between the two visible measures.

## 5. Finite spectral and path recovery

### 5.1 Positive-rate Hankel realization

For $\mu_+=\sum_{j=1}^s C_j\delta_{\lambda_j}$ with distinct positive rates and nonzero positive matrix residues, let $S_i=\int\lambda^i\,d\mu_+$. The block Hankel matrix $(S_{i+j})_{0\le i,j<b}$ is the Gram matrix of the blocks $A_+^iB_+$ of the positive-rate realization. The shifted matrix $(S_{i+j+1})$ is the Gram form with $A_+$ inserted. Interpolation on the $s$ rates isolates each $E_A(\{\lambda_j\})B$, so the rank stabilizes by $b=s$ at $\sum_j\operatorname{rank}C_j$. Two consecutive equal ranks certify stabilization, since the common span is invariant under the generator. Quotient by the Gram kernel and use the shifted form as the matrix element of the reconstructed generator. Inserting the input in degree zero gives the collocated load. This recovers the minimal positive-rate realization up to port-preserving isometry. Every finite input-output realization must have at least the stabilized rank, since its Hankel matrix factors through its state space. The stationary residue, when supplied, adds its rank to the minimal dimension.

For a cap of $s$ positive rates on both candidates, $2s$ consecutive moments suffice by Lagrange interpolation on the union. To certify an $s$-atom target among positive measures with unrestricted support and the indicated finite moments, $2s+1$ suffice by integrating the square of the target’s annihilating polynomial, forcing support on its roots. Both counts are sharp. For $m$ ordered positive nodes $x_i$ and $Q(x)=\prod_i(x-x_i)$, the signed weights $1/Q'(x_i)$ annihilate degrees $0$ through $m-2$ by comparison of leading coefficients in interpolation. Splitting the alternating signs produces collisions for $m=2s$ and $m=2s+1$. The same arguments apply to moments starting at degree one by using $\lambda\,d\mu_+$. For rank alone under a cap $s$ on visible dimension, the sharp count is $2s-1$ in the worst case, allowing the zero law at $s=1$. The lower witness uses $m=2s-1$ nodes and the upper bound uses the Hankel rank at block size $s$.

In a finite model write $F(T)=\sum_{r\ge1}A_rT^r$ with $A_r=(-1)^{r+1}rS_r/((r+1)r!)$. The coefficient of $T^3$ in $W$ is $A_1^2/3$ and yields $A_1=S_1/2$ by the positive square root. On its support, each next coefficient of $W'$ gives $A_1A_r+A_rA_1$ after subtraction of the known terms. In an eigenbasis of $A_1$ this map divides entries by the sums of two positive eigenvalues when inverted. All $A_r$ vanish on the kernel by positivity of the residues. Thus $W$ through degree $b+2$ and the moments $S_1,\ldots,S_b$ determine each other. The two measure-identification counts give last degrees $2s+2$ and $2s+3$. These counts concern exact jets.

### 5.2 Marked lumped paths and sharp jet depths

For a finite path, the physical endpoint kernel with offset $c$ is $K(t)+c=m_0^{-1}(e^{-tJ})_{00}+c$. The exponential series converges locally uniformly, including after multiplication and averaging over the unit scaled time interval. Consequently §3 describes the Taylor coefficients of the analytic Gramian. Since $-K'(0)=4/\ell_0^3>0$, the actual scalar effort for any fixed nonzero target $y$ is $|y|^2/W(T)$. Its reciprocal gives the Gramian jet. The first-edge case follows from $[T^3]W=\mu_1^2/12=4/(3\ell_0^6)$. For a first change at index $k>0$, §3 yields a first absolute Gramian gap of degree $2k+2$. For the same pair the relative effort gap has order $T^{2k-1}$, by taking reciprocals with the common cubic leading term. The bounded relative errors of radius $\eta$ at one horizon make the two readings overlap exactly when $\eta\ge |W_p-W_q|/(W_p+W_q)$. Thus coalescing horizons have this relative discrimination scale even when the absolute effort gap diverges.

Keep $n,L$ fixed. The cubic recovers the first length, and as each further length is reached the first-return formula gives its reciprocal interior mass from the next selected coefficient. Specifically the common-prefix moments determine all lower terms in $[T^{2k+1}]F^2$, leaving the linear term $2A_1A_{2k}$ in the unknown moment. The last length follows from the sum. For $n\ge3$ the sparse list consists of the cubic and degrees $4,6,\ldots,2n-2$. For $n=2$ the cubic suffices, and for $n=1$ the length is already specified. Perturbing the last two lengths by opposite increments preserves all coefficients below $2n-2$ for $n\ge3$, or below the cubic for $n=2$. The $n-1$ scalar count is also minimal among continuous data maps by invariance of domain on the open length simplex. If $L$ is free at fixed $n\ge2$, one more step is necessary and sufficient, through degree $2n$. For one edge and free length, the cubic suffices. With unbounded $n$ there is no finite jet cutoff valid for every length vector at fixed $L$.

The exact positive-rate measure recovers a marked lumped path even with unknown edge count and total length. The endpoint vector is cyclic because each successive power $J^ie_0$ introduces vertex $i$ with the product of the first $i$ bonds as its nonzero entry. Consequently the number of visible positive rates equals the edge count. The first moment determines the first edge and hence $K(0)$. Subtracting the total positive-rate weight gives the stationary weight $1/L$. Orthogonalizing the endpoint powers with the reconstructed full measure recovers the Jacobi matrix with negative bonds. Its positive null vector gives all masses relative to $m_0$, and the bonds then give the conductances and lengths in the marked order.

## 6. Global traces and topology

### 6.1 Equal traces with strict boundary gaps

For a lumped path let $C$ take right-minus-left differences, let $D=\operatorname{diag}(\ell)^{-1/2}CM^{-1/2}$ and write $J=D^*D$, $G=DD^*$. The positive spectra coincide by the maps $D$ and $D^*/\lambda$ on the $\lambda$-eigenspaces, and $J$ has one extra zero. The following length-one witness has equal traces in both degrees and different ordered meshes even up to reversal.

Use four edges and fix $x_1=9/25$, $x_2=279/2000$ with one-based indexing. Write $z=(x_3,y_1,y_2,y_3)$ and complete both vectors to length one. If $a_i=(1/m_{i-1}+1/m_i)/\ell_i$ and $b_i=1/(m_i^2\ell_i\ell_{i+1})$, the characteristic polynomial of $G$ is obtained from $P_0=1$, $P_1=X-a_1$ and $P_i=(X-a_i)P_{i-1}-b_{i-1}P_{i-2}$. Let $f(z)$ be the four nonleading coefficients for $x$ minus those for $y$. The exact pair uses the unique zero of $f$ in the cube of radius $10^{-16}$ centered at the rational vector

$$
(0.411867180195067938755774546658,\
 0.407494358375467667844326708658,\
 0.033821168056731557146949179112,\
 0.351118664900040899673411760887).
$$

Writing $c$ for the center and $R=f'(c)^{-1}$, rational interval arithmetic verifies $\|Rf(c)\|_\infty<10^{-28}$ and $\sup\|I-Rf'(z)\|_\infty<10^{-6}$ on the cube. Thus $z\mapsto z-Rf(z)$ contracts the cube into itself. The fixed point gives exact spectral equality. All lengths exceed $3/100$ there, and $y_1>2/5$ exceeds both $x_1$ and $x_4$, with $x_4<1/10$. The separate small-path calculation recovers all paths with at most three edges at fixed total length up to reversal using the positive spectral invariants. Four is therefore the least edge count for this nonreflection collision.

A unit impulse at the physical left vertex gives $h(0+)=2/\ell_1$ and $-h'(0+)=4/\ell_1^3$. The unforced vertex equation gives the rightward first-edge flux $\Phi=m_0(-h')$. An $M$-normalized eigenvector $u$ at $\lambda>0$ has edge partner $du/\sqrt\lambda$, where $d=\operatorname{diag}(\ell)^{-1}C$, with first entry $-m_0\sqrt\lambda\,u(0)$. Summing its squares gives the raw degree-one diagonal kernel $h^1_{11}(t)=m_0^2(-h'(t))$. For the certified pair, the spectral bound $\lambda<5000$ follows from $S\preceq4M/(3/100)^2$ for stiffness $S$. Together with $1/m_0<6$ it gives $|h^{(j)}(t)|\le6\cdot5000^j$. The initial gaps for $x$ minus $y$ in $h,-h',\Phi,h^1$ are bounded below by $5/9,33875/1458,475/162,5/18$, respectively. Their derivative bounds are $60000,300000000,75000000,18750000$. Each gap stays strictly positive on $0<t\le10^{-8}$. On this range, $h_x(s)-h_x(t)>h_y(s)-h_y(t)>0$ for $0\le s<t$. Integrating the squares of those differences over the time square and dividing by $2T$ gives $W_x(T)>W_y(T)$ and strictly smaller effort for $x$ at every such horizon and nonzero target.

There is also a growing reflected family at a fixed physical left port. Fix $b\in(0,1)$ and use edge lengths $(bh,h,\ldots,h)$ and the reverse, with $h=L/(n-1+b)$. At $t=\tau h^2$ the marked vertex heat gap is $h^{-1}(c_b(\tau)+O(n^{-N}))$ for every fixed $N$, uniformly on compact scaled-time intervals. Here $c_b$ is the difference of the half-line kernels with and without the first-cell defect. In scaled Jacobi coordinates the operators have uniformly bounded norm and every fixed endpoint power agrees with its half-line analogue once the far boundary is outside the walk range. The exponential tail gives the stated error, including after any fixed number of scaled-time derivatives. Since $c_b(0)=2(b^{-1}-1)>0$, a fixed positive interval has a gap of order $h^{-1}$. The two traces remain equal by reflection. The signed endpoint heat gap has one crossing, while the short-left-cell path has strictly smaller squared zero-net effort at every positive horizon. The all-horizon comparison uses the positive primitive of the signed heat gap and the single sign change to order the centered roots $F$. This family quantifies the trace failure at the mesh time scale.

### 6.2 Equal full port heat on a path and a triangle

Take the path with lengths $(1/2,1/2)$, masses $M=\operatorname{diag}(1/4,1/2,1/4)$ and both conductances $2$. Its stiffness and a change of coordinates are

$$
S=\begin{pmatrix}2&-2&0\\-2&4&-2\\0&-2&2\end{pmatrix},
\qquad
U=\begin{pmatrix}1&0&0\\0&1/3&2/3\\0&4/3&-1/3\end{pmatrix}.
$$

Direct multiplication gives $U^*MU=M$, $U\mathbf1=\mathbf1$ and $U^*e_0=e_0$. The stiffness $S'=U^*SU$ has zero row sums and positive conductances $2/3,4/3,14/9$ on $01,02,12$. With the same masses and the same physical load at vertex $0$, the normalized generators are orthogonally conjugate by $M^{1/2}UM^{-1/2}$, which fixes $M^{-1/2}e_0$. Hence the full marked heat kernels agree, including the zero atom, and every zero-net effort agrees. Both port vectors are cyclic by the path argument and conjugacy. The graphs have two and three edges, respectively. Thus even full visibility and calibrated temperature data leave topology ambiguous in the class of positive-capacity networks.

For physical vertex ports with known masses, the recovered positive-rate measure determines the rows of conductive flux by $\Phi_{ij}(t)=-m_iK'_{ij}(t)$. At shift $z>0$, the full calibrated temperature response is $E^*(S+zM)^{-1}E$, where $E$ selects the ports. It is the Stieltjes transform of the full visible law. Its inverse is the dynamic Schur admittance obtained by eliminating the interior vertices. These observables inherit the stated identification scope of the port data.

## 7. Entropy of realized finite modular laws

### 7.1 A faithful product realization and a discontinuity

Every finite law $\mu=\sum P_j\delta_{\lambda_j}$ with $P_j,\lambda_j>0$, $\sum P_j=1$ and $\sum P_j\lambda_j=1$ is the visible relative-modular law of faithful product states. Set $Q_j=P_j\lambda_j$, fix a faithful retained qubit state $\tau$, and take $\rho=\tau\otimes\operatorname{diag}P$ and $\sigma=\tau\otimes\operatorname{diag}Q$. The physical vector is $\sqrt\rho$ in Hilbert–Schmidt space and the generator is $\Delta(X)=\sigma X\rho^{-1}$. Only diagonal matrix units carry weight for this vector, and summing the retained weights yields exactly the given visible support and masses. Both reduced states are $\tau$ under the environmental partial trace $\Phi$. Its Petz map for $\sigma$ sends $X$ to $X\otimes\operatorname{diag}Q$. The relative entropy loss $\mathcal L$ and the unhalved trace-norm recovery error $\mathcal B$ are therefore

$$
K(t)=\int e^{-t\lambda}\,d\mu,\quad
\mathcal L=D(\rho\Vert\sigma)-D(\Phi\rho\Vert\Phi\sigma)
=\int-\log\lambda\,d\mu,\quad
\mathcal B=\int|1-\lambda|\,d\mu .
$$

Choose distinct strictly positive binary probabilities $p,q$. Set $P=((1-\varepsilon)p,\varepsilon)$ and $Q_s=((1-s)q,s)$. Compare $s_i=\varepsilon e^{-c_i/\varepsilon}$ with $0<c_1<c_2$. The source state, retained state and partial trace are common to the two arms. With $D_0=D(p\Vert q)>0$, the entropy limits are $D_0+c_i$ because the flag contributes exactly $c_i$. The recovery error tends to $b=\|p-q\|_1>0$, so both $\mathcal B^2/\mathcal L$ and $\mathcal B/\sqrt{\mathcal L}$ have distinct limits in the two arms. The weighted sum of rate changes is $2|s_1-s_2|$, which bounds the kernel gap on $[0,H]$ after multiplication by $H$. Orthogonal centering gives a Gramian gap at most $2H$ times that kernel gap. The audit proves matching lower bounds of order $|s_1-s_2|$ for fixed nondegenerate interior windows, including anchored heat and the efforts for a fixed nonzero target. Thus the counterexample uses faithful states and a genuine partial trace, with three distinct visible rates for sufficiently small $\varepsilon$. The rates remain bounded above and the obstruction comes from the flag approaching rate zero.

The same family has an exact copy experiment. Measuring the diagonal flag count gives $\operatorname{Bin}(N,s_i)$, and conditional preparation reconstructs the product state from the count with an arm-independent channel. When $Ns_1\to w<\infty$ and $s_2/s_1\to0$, the equal-prior optimal error tends to $e^{-w}/2$. For $Ns_1\to\infty$ the error tends to zero. This determines the binary transition at reciprocal data gap, including for collective tests.

### 7.2 Sharp conditional entropy rates

On weakly convergent unit-mean laws with finite limiting entropy, the upper-rate logarithmic tail is uniformly negligible, since it is bounded beyond $R$ by $\sup_{x>R}(\log x)/x$. The remaining condition for entropy convergence is uniform integrability along the sequence of $(-\log\lambda)_+$. This follows by clipping at height $A$ and passing to the weak limit for the bounded continuous clipped function. A bound $\int(-\log\lambda)_+^{1+\gamma}\,d\mu\le M$ with $\gamma>0$ bounds the discarded part by $M A^{-\gamma}$.

For fixed $0<a<H$, that moment bound gives the sharp worst-case pairwise entropy modulus of order $(\log\log(1/\delta))^{-\gamma}$ over finite normalized modular laws of unrestricted atom count. Here $\delta$ bounds the kernel gap on $[a,H]$, including the gap modulo an additive constant, or the uniform Gramian gap there. On this class the fixed-target effort gaps on $[a,H]$ are equivalent to Gramian gaps because the moment budget forces a positive mass in a compact positive-rate band and hence a uniform lower bound for $W(a)$. The same upper modulus applies to both recovery scores on a fixed positive loss floor, with sharpness on the compatible classes supplied by the examples. In the fixed-base three-symbol family above with source held fixed in each comparison, the sharp order under a logarithmic moment bound is $(\log(1/\delta))^{-\gamma}$. Indeed the data gap is comparable to $|s-s'|$, and clipping the logarithm gives a residual bound of order $e^A|s-s'|$. Taking $s_i=\varepsilon e^{-c_i\varepsilon^{-1/(1+\gamma)}}$ attains the single-logarithm order.

For the unrestricted upper bound, the scalar relative-derivative argument gives an anchored heat gap of order $\sqrt\delta$ directly on $[a,H]$, using a one-sided step into the interval. For the anchored holomorphic difference $J$ bounded by $4$ on the right half-plane and bounded by $\eta$ on a closed subinterval $[b,c]\subset(a,H)$, a two-constants estimate gives $|J(t)|\le4e^{-\kappa t\log(4/\eta)}$ up to $H$. The harmonic comparison function is a multiple of $\int_b^c\log|(z+u)/(z-u)|\,du$. With $R=\log(4/\eta)$ and $n=\lfloor R^{1/3}\rfloor$, the sample errors at $jh$, $h=H/n$, are exponentially small in $R/n$. Unit mass and unit mean bound the residual absolute offset by $h$ plus the first sample error. For a degree-$n$ polynomial $P$ of $x=e^{-h\lambda}$ this offset is multiplied only by $P(1)-P(0)$. The Fejér approximant of the doubly clipped logarithm at height $A=(\log n)/2$ has supremum at most $A$, coefficient norm $O(nA7^n)$ and uniform error $O_H(n^{-1/4}\log n)$. The small sample errors absorb its coefficient norm. Removing the clip yields the stated double logarithm. The same approximation for $2(1-\lambda)_+$ controls $\mathcal B$ faster, giving the score bounds.

For sharpness, use two low rates $n^{-6},n^{-4}$ and subtract the signed interpolation correction on nodes $(1+j^2)/n^2$, $0\le j\le n$, to annihilate moments through $n$. In the coordinate $z=n^2\lambda-1$ the Lagrange basis at $j^2$ has derivative bounded on $[-1,0]$ by a constant for $j=0$ and by $C/j^2$ otherwise. The correction has total variation $O(n^{-2})$. The two normalized Jordan parts have matching moments and a logarithmic gap asymptotic to $2\log n$. Each must have more than $n/2$ atoms, since the square of an annihilating polynomial on a smaller support would distinguish the two parts within the matched degrees. Mix each with weight $\beta(\log n)^{-1-\gamma}$ into the same binary base, rescaling the common base rates to keep the means exactly one. The inserted part has bounded logarithmic moment and the loss gap has order $(\log n)^{-\gamma}$. A common faithful source realizes both arms by splitting the inserted source mass over pairs of support labels using product weights and selecting each arm’s rate from its own label. The common base cancels in the kernel difference, and the first $n$ moments cancel in the Taylor expansion with remainder bounded by a constant times $(2H)^{n+1}/(n+1)!$. With $n=\lceil\log(1/\delta)\rceil$ the Gramian and heat gaps are at most $\delta$ for sufficiently small $\delta$. The losses tend to $D_0$ and the error gap is of smaller order than the entropy gap, so the score moduli are sharp for these witnesses too.

## 8. Literature and verification scope

The ordered inverse, sharp Gramian noise modulus, finite jets, explicit isospectral and network witnesses, and finite modular laws above are derived in the accompanying research proofs. The core inverse reuses the Gramian range and supported inverse from trureturing’s `Observer/Dynamics/ControllabilityGramianReachableRange` and `Observer/Hilbert/FiniteMoorePenroseInverse` under `D5/S3`. The Hankel argument uses the existing Gram quotient for sampled heat and the classical realization method of Ho and Kalman. The marked-path inverse uses the endpoint Jacobi recurrence. The finite modular calculation follows the relative-modular convention of `CanonicalRelativeModularModel` and directly computes the physical laws and Petz error. The atom-count-growing entropy lower bound is a finite interpolation argument. [Ho–Kalman, 1966](https://doi.org/10.1524/auto.1966.14.112.545)

The spectral trace result concerns mass-lumped interval discretizations. The operator inverse assumes bounded collocated ports, so a continuum boundary distribution requires a separate admissibility argument. The topology witness concerns one observed vertex with positive conductances and capacities. Inverse results for weighted graphs under the Two-Points Condition have their own observation and geometric hypotheses. The entropy and risk results here concern faithful finite-dimensional product states and the displayed laws. General continuum inverse boundary problems, graph reconstruction under other geometric hypotheses, and modular problems beyond this finite setting lie outside these results. [Graph heat and random-walk inverse results](https://arxiv.org/abs/2101.10026) · [Graph inverse-spectral scope](https://arxiv.org/abs/2107.00494)

The independent audits checked the ordered multiplication, singular Gramian case, rational root certificate, formal coefficient and its indexing, and the normalized finite modular examples. The early derivative-noise audit preceded the later uniform-Gramian endpoint proof. The scope of the formal-stage evidence is the coefficient claim in §3. The reviewed scoped report SHA-256 is `0850dea4375431e0f894e2da94e85a50951c13cf7365d5f5ef96851ed9c84560`.

## 追加锚（本行以下为增补区）

## 9. Exact formal cubic, sparse readout and full jet

The endpoint first reveal of §3 landed in trureturing PR #33867 at `3082d5c8b569198f53df01cbda59d1ec76735cf2`. PR #33889 landed the cubic coefficient and sharp fixed-length jet inverse at `39e2a52a9b73bb72e8427ee5037c1803e1dded8f`. The latter uses the former for the case of a nonempty common prefix and gives the formal counterpart of the fixed-length exact-jet statements in §5.2. [#33867 merge](https://github.com/the-omega-institute/trureturing/commit/3082d5c8b569198f53df01cbda59d1ec76735cf2) · [#33889 merge](https://github.com/the-omega-institute/trureturing/commit/39e2a52a9b73bb72e8427ee5037c1803e1dded8f)

Use the ordered path $p\in\mathrm{Path}(n)$ of §3, with strictly positive lengths $\ell_i(p)$ indexed from the measured endpoint and total length $\mathcal L(p)=\sum_{i=0}^{n-1}\ell_i(p)$. Here $\mathrm{Path}(0)$ has the unique empty length vector of total zero. Write $w_d(p,c)=[X^d]\mathcal W(H_{p,c})$ for the coefficient of the real formal Gramian of §3. The definitions `readoutDegree` and `jetCutoff` are

$$
R(k)=\begin{cases}3&k=0,\\2k+2&k>0,\end{cases}
\qquad
D(n)=\begin{cases}0&n\le1,\\R(n-2)&n\ge2.\end{cases}
$$

[Path and heat definitions at the #33867 merge](https://github.com/the-omega-institute/trureturing/blob/3082d5c8b569198f53df01cbda59d1ec76735cf2/D5/S3/Quantum/Jacobi/NeumannHeatGramianJet.lean#L149-L177) · [Readout degree](https://github.com/the-omega-institute/trureturing/blob/39e2a52a9b73bb72e8427ee5037c1803e1dded8f/D5/S3/Quantum/Jacobi/NeumannHeatGramianInverse.lean#L63-L64) · [Jet cutoff](https://github.com/the-omega-institute/trureturing/blob/39e2a52a9b73bb72e8427ee5037c1803e1dded8f/D5/S3/Quantum/Jacobi/NeumannHeatGramianInverse.lean#L136-L137)

**Theorem 9.1 (Formal cubic coefficient, cubic_coefficient).** Let $n>0$ be a natural number, $p\in\mathrm{Path}(n)$ and $c\in\mathbb R$ arbitrary. Then $w_d(p,c)=0$ for every natural $d<3$, and $w_3(p,c)=4/(3\ell_0(p)^6)$. [Merged Lean declaration](https://github.com/the-omega-institute/trureturing/blob/39e2a52a9b73bb72e8427ee5037c1803e1dded8f/D5/S3/Quantum/Jacobi/NeumannHeatGramianInverse.lean#L44-L61)

**Theorem 9.2 (Formal sparse injectivity, sparse_injective).** Let $n$ be any natural number, $p,q\in\mathrm{Path}(n)$ and $c,e\in\mathbb R$ independently arbitrary. If $\mathcal L(p)=\mathcal L(q)$ and $w_{R(k)}(p,c)=w_{R(k)}(q,e)$ for every natural $k$ with $k+1<n$, then $p=q$ as ordered paths. [Merged Lean declaration](https://github.com/the-omega-institute/trureturing/blob/39e2a52a9b73bb72e8427ee5037c1803e1dded8f/D5/S3/Quantum/Jacobi/NeumannHeatGramianInverse.lean#L118-L134)

**Theorem 9.3 (Formal full-jet injectivity criterion, finite_jet_injective_iff).** Fix natural numbers $n,d$, a real $L>0$ and independently arbitrary $c,e\in\mathbb R$. The implication below holds for every $p,q\in\mathrm{Path}(n)$ if and only if $D(n)\le d$.

$$
\mathcal L(p)=L,\quad \mathcal L(q)=L,\quad
\bigl(w_j(p,c)=w_j(q,e)\text{ for every natural }j\le d\bigr)
\quad\Longrightarrow\quad p=q.
$$

[Merged Lean declaration](https://github.com/the-omega-institute/trureturing/blob/39e2a52a9b73bb72e8427ee5037c1803e1dded8f/D5/S3/Quantum/Jacobi/NeumannHeatGramianInverse.lean#L184-L204)

## 10. Proof of the formal cutoff and its analytic interpretation

For the cubic, the formal identity of §3 gives $\mathcal W'=F^2$ with $F=\mathcal A H-H$ and $[X]F=\mu_1/2$. Since $[X^0]F=0$ and $[X^0]\mathcal W=0$, the coefficients below degree three vanish and the cubic is $\mu_1^2/12$. At the marked endpoint $m_0=\ell_0/2$ and $(J)_{00}=1/(\ell_0m_0)$, so $\mu_1=4/\ell_0^3$. The arbitrary constant offset drops out of $F$. [Merged cubic proof](https://github.com/the-omega-institute/trureturing/blob/39e2a52a9b73bb72e8427ee5037c1803e1dded8f/D5/S3/Quantum/Jacobi/NeumannHeatGramianInverse.lean#L25-L61)

If two ordered paths first differ at edge $k=0$, the positive first lengths give distinct cubics by strict monotonicity of $4/(3\ell_0^6)$. If $k>0$, §3 gives the first nonzero difference at $R(k)=2k+2$ for the two independent offsets. Thus sparse equality forces agreement on the first $n-1$ edges when $n\ge2$, and equal total length forces equality on the last edge. For $n=1$ the total supplies the sole length, and for $n=0$ the empty vector is unique. For $n\ge2$, the largest selected degree is $R(n-2)$, so a full jet through $D(n)$ contains every sparse readout. [Merged first reveal](https://github.com/the-omega-institute/trureturing/blob/3082d5c8b569198f53df01cbda59d1ec76735cf2/D5/S3/Quantum/Jacobi/NeumannHeatGramianJet.lean#L301-L311) · [Merged upper bound](https://github.com/the-omega-institute/trureturing/blob/39e2a52a9b73bb72e8427ee5037c1803e1dded8f/D5/S3/Quantum/Jacobi/NeumannHeatGramianInverse.lean#L118-L144)

For the lower bound with $n\ge2$, take $a=L/(n+1)$ and the path with $n-1$ edges of length $a$ followed by one of length $2a$. Swap the final two edges to obtain the second path. Both have positive lengths and total $L$, and their first difference is exactly at $k=n-2$. Every degree below $R(n-2)$ agrees for arbitrary independent offsets, while degree $R(n-2)$ separates the pair. The cutoff is therefore $3$ for $n=2$ and $2n-2$ for $n\ge3$. For $n=1$ it is $0$, and the implication for $n=0$ is vacuous at positive total. [Merged swap witness and cutoff proof](https://github.com/the-omega-institute/trureturing/blob/39e2a52a9b73bb72e8427ee5037c1803e1dded8f/D5/S3/Quantum/Jacobi/NeumannHeatGramianInverse.lean#L146-L204)

The Lean declarations concern real formal power series and equality of their coefficients. In the ordinary finite-path model with $n\ge1$, the physical load is $e_0u(t)$ in $M\dot z+Sz=e_0u(t)$ and the collocated reading is $z_0$. With $b=M^{-1/2}e_0$ the impulse response with offset is $H(t)=b^\top e^{-tJ}b+c$. Substituting $t=sT$ with $s\in[0,1]$ gives the ordinary Gramian

$$
W(T)=T\left(\int_0^1 H(sT)^2\,ds-\left(\int_0^1 H(sT)\,ds\right)^2\right).
$$

The matrix exponential and its products converge locally uniformly on bounded time sets, justifying termwise integration. Averaging divides each coefficient by its degree plus one, giving the formal $w_d(p,c)$ as the ordinary Taylor coefficients of $W$. For a fixed known nonzero target $y$, zero-net projection of the control gives the minimum squared effort $E(T)=Q/W(T)$ with $Q=|y|^2$. The heat has slope $-\mu_1<0$ at zero, so $W(T)>0$ for every $T>0$. Exact effort determines the analytic Gramian germ by taking $Q/E(T)$ and using analytic uniqueness on a positive open interval or along horizons accumulating at zero. The stationary weight of the physical kernel is $1/L$ at known total length. An arbitrary additive kernel offset cancels from $W$. The convergence, control interpretation and stability estimates use the calibrated analytic model.

## 11. Ordinary short-window log-effort stability and collapsing cells

### 11.1 Sharp rate on a compact positive class

Fix $n\ge2$, $0<a<b$ and $na<L<nb$. Let $K=\{\ell\in[a,b]^n:\sum_i\ell_i=L\}$, using the calibrated port and fixed known nonzero target of §10. Use one-based lengths here, with independent coordinates $x_j=\ell_j$ for $1\le j\le r=n-1$. Put $G(\ell,T)=\log(T^3E_\ell(T)/Q)=-\log(W_\ell(T)/T^3)$, with its continuous extension at $T=0$. For $\varepsilon>0$ let $D_\varepsilon(\ell,\ell')$ be the norm of the difference of these log data over horizons $T=\varepsilon s$, using either the supremum over $0<s\le1$ or the maximum over $r$ fixed distinct points $s\in(0,1]$. Set $\alpha_1=0$, $\alpha_j=2j-3$ for $2\le j\le r$, and $p=\alpha_r$. For sufficiently small $\varepsilon>0$, uniformly for pairs in $K$ and $\delta\ge0$,

$$
D_\varepsilon(\ell,\ell')\asymp
\sum_{j=1}^r\varepsilon^{\alpha_j}|x_j-x_j'|,
\qquad
\sup_{\substack{\ell,\ell'\in K\\D_\varepsilon(\ell,\ell')\le\delta}}\|\ell-\ell'\|_\infty
\asymp \min\{\operatorname{diam}_\infty K,\delta/\varepsilon^p\}.
$$

The constants can depend on $K$ and the chosen observations. The worst exponent is $2n-5$ for $n\ge3$, and $0$ for $n=2$. The known-length one-cell class has zero inverse modulus.

Indeed $W/T^3$ extends analytically near zero with positive value $A=4/(3\ell_1^6)$, uniformly on $K$. The cubic gives $\partial_{x_1}G=6/\ell_1+O(T)$. For $j\ge2$ put $k=j-1$ and $q=2k$. The compression in §3 determines the Gramian coefficients below degree $q+2$ from earlier edges. At degree $q+2$ the part depending on $x_j$ is $-\mu_1qP_j/(m_0(q+2)!m_k)$, with $P_j>0$ the prefix product in §3 excluding $1/m_0$ and $m_k=(\ell_{j-1}+\ell_j)/2$. Therefore $\partial_{x_j}G=T^{\alpha_j}(U_j+O(T))$, where $U_j=-\mu_1qP_j/(2A m_0(q+2)!m_k^2)$. Each leading derivative has constant sign and magnitude bounded away from zero on $K$.

Integrate these derivatives along the segment joining the meshes. The leading data difference is a linear combination of $s^{\alpha_j}$ whose coefficient magnitudes are comparable to $\varepsilon^{\alpha_j}|x_j-x_j'|$. The remainder has norm bounded by $O(\varepsilon)$ times their sum. The monomials are independent both on the window and on the $r$ positive sample points. In the latter case, a nonzero sum of $r$ distinct powers has at most $r-1$ positive zeros, by division by its smallest power and induction using Rolle’s theorem. Equivalence of norms in this finite-dimensional span and absorption of the remainder give the weighted bound. The worst weight gives the upper inverse bound, since the dependent coordinate is controlled by the sum of the independent differences. Varying only $x_r$ from an interior point along a fixed positive-length segment, with the last length compensating, gives the matching lower bound.

### 11.2 Loss of uniform inversion at cell collapse

For $n\ge3$ choose positive $a_0,b_0,c_4,\ldots,c_n$ summing to $L$. Compare the meshes $(a_0,h,b_0-h,c_4,\ldots,c_n)$ and $(a_0,b_0-h,h,c_4,\ldots,c_n)$ as $h\downarrow0$. Their mesh distance tends to $b_0$. For every finite $H>0$ their full-window log data have distance at most $C_Hh$ uniformly for $0<\varepsilon\le H$. Thus the entire positive fixed-length simplex for $n\ge3$ has no uniform inverse modulus tending to zero, even on a fixed full window.

In mass-scaled coordinates each arm has $J_h=h^{-1}w_hw_h^\top+B_h$, where $w_h=M_h^{-1/2}(e_i-e_{i-1})$ for the collapsing edge $i$ and $B_h$ is the bounded contribution of the other edges. A vanishing terminal mass is incident only to the collapsing edge. The calibrated port lies in $w_h^\perp$ because the first length is fixed and the collapsing edge is elsewhere. The component of $e^{-tJ_h}b$ along the unit vector of $w_h$ starts at zero and has damping at least $c/h$ for some $c>0$. Contractivity bounds the forcing from the orthogonal component, keeping the damped component $O(h)$. Variation of constants in the orthogonal component then bounds the heat error relative to the compressed generator by $O(ht)$. That compression identifies the endpoints of the removed edge, adds their masses and keeps the other stiffness terms. Its normalized matrix differs by $O(h)$ from the common reduced path with cells $(a_0,b_0,c_4,\ldots,c_n)$. The exponential difference contributes another $O(ht)$ on $[0,H]$. Centering the heat gives an $O(hT)$ difference of the functions $\overline H(T)-H(T)$, each of size $O(T)$ by the spectral bound $|H'(t)|\le\mu_1=4/a_0^3$. Integrating the difference of their squares using $W'=(\overline H-H)^2$ gives an $O(hT^3)$ Gramian gap to the reduced path. The reduced $W/T^3$ is positive on $[0,H]$, so the logarithm preserves the uniform $O(h)$ estimate.

The short-window rate and the collapse argument were independently checked in ordinary mathematics in the research audit *Independent audit of sharp zero-net effort jets and short-time mesh stability*, §§3–4.

## 追加锚（本行以下为增补区）

## 12. A Lean-frozen order gap at four calibrated ports

**Theorem 12.1 (Exact linear and physical orders).** Take four labeled ports and four hidden vertices, all of unit mass. Give each pair on the same side conductance $\epsilon=1/1000$ and use the port-to-hidden conductance matrix

$$
A=\begin{pmatrix}1&0&0&1\\1&1&0&0\\0&1&1&0\\0&0&1&1\end{pmatrix}+\epsilon\mathbf 1\mathbf 1^\top .
$$

Let $S_*$ be the resulting conductance Laplacian and $E$ the port insertion. The full calibrated kernel $K_*(t)=E^\top e^{-tS_*}E$ has minimum linear order seven among finite real matrix realizations $C e^{-tR}B$ and minimum physical order eight among finite conductance networks with the same labeled unit-mass ports, arbitrary positive hidden masses and nonnegative conductances. These orders include the stationary mode. For any such physical candidate with mass-normalized generator $S$, write $U_j=E^\top S^jE$ and $Q(S)=U_2-U_1^2$. The condition $|Q(S)_{ij}-Q(S_*)_{ij}|\le1/250$ for every port pair certifies only the physical lower bound of eight vertices.

The port space plus the hidden hyperplane orthogonal to $(1,-1,1,-1)^\top$ is invariant under $S_*$. Restriction gives seven linear states. The four columns of $E$ and the first three columns of $S_*E$ are independent, as seen from the first three hidden rows of the latter columns. Their Gram is a rank-seven principal section of the moment Hankel matrix, which factors through the state space of any exact realization. Equality of heat curves fixes the moments by differentiation at zero.

Block multiplication gives $Q(S)=(-S_{PH})(-S_{PH})^\top$ for the port-to-hidden block $S_{PH}$. At the target the entries of $Q$ are $2+q$ on the diagonal, $1+q$ on cycle edges and $q$ on opposite pairs, where $q=4\epsilon+4\epsilon^2=1001/250000$. Throughout the defect band the diagonals are at most $4$, the cycle entries at least $1$ and the opposite entries strictly below $1/36$. A nonnegative factor with at most three columns has entries at most $2$. Each cycle edge then has a column with both endpoints at least $1/6$. Two edges must use the same column, contributing at least $1/36$ to an opposite entry. Thus there are at least four hidden vertices. The complete target attains eight.

The quantitative factor argument extends the classical triangle-free cycle support argument credited to Naomi Shaked-Monderer. The Lean declarations `cycle_gram_width` and `cycle_heat_order_gap` are frozen at the merge of PR #33916. [Shaked-Monderer, *Bounding the CP-rank by graph parameters*](https://doi.org/10.13001/1081-3810.3009) · [Merged PR](https://github.com/the-omega-institute/trureturing/pull/33916) · [Lean](https://github.com/the-omega-institute/trureturing/blob/4248548adc929a1ce1175238def85699e87af85c/D5/S3/Combinatorics/SpectralGraph/FourPortHeatRealization.lean) · [Blueprint](https://github.com/the-omega-institute/trureturing/blob/4248548adc929a1ce1175238def85699e87af85c/Blueprint/D5/S3/Combinatorics/SpectralGraph/FourPortHeatRealization.md) · [Frozen state](https://github.com/the-omega-institute/trureturing/blob/4248548adc929a1ce1175238def85699e87af85c/Golden/Frozen/state/D5/S3/Combinatorics/SpectralGraph/FourPortHeatRealization.lean.json)

## 13. Ordinary two-port order and short-horizon tests

### 13.1 A single rational target

Use $\epsilon$ and $q$ from §12, now with two labeled unit-mass ports and four hidden coordinates. Add $\epsilon\mathbf 1$ to each of $(1,1,0,0)^\top$, $(0,1,1,0)^\top$, $(0,0,1,1)^\top$ and $(1,0,0,1)^\top$ to obtain $x,y,u,v$, respectively. Set

$$
\begin{gathered}
X=[x,y],\quad P=uu^\top+vv^\top,\quad D=4I-P,\quad r=x+y,\quad s=u+v,\\
g=D^{-1}r=\frac r4+\frac{1+2q}{4(1-2q)}s,\qquad
C=\begin{pmatrix}1+x^\top g&-1\\-1&1+y^\top g\end{pmatrix},\qquad
S=\begin{pmatrix}C&-X^\top\\-X&D\end{pmatrix}.
\end{gathered}
$$

With $z=(1,1,g^\top)^\top>0$ and $Z=\operatorname{diag}(z)$, the masses are the diagonal entries of $Z^2$ and the conductance Laplacian is $ZSZ$. Indeed $Sz=0$ and every off-diagonal entry of $S$ is strictly negative. This specifies a complete rational six-vertex network.

Its full kernel has minimum linear order five and minimum physical order six, with the same calibration and physical conventions as §12. The vectors $x,y,s$ span the hidden hyperplane perpendicular to $(1,-1,1,-1)^\top$. It is $D$-invariant and $Pr=(1+2q)s$. Thus $[E,SE,S^2E]$ spans the five-dimensional visible space, giving both a restriction and a rank-five Hankel bound. Any physical candidate of order at most five matching all the heat moments must have exactly five vertices. Identifying the Krylov columns by their Gram matrices gives a port-preserving isometry that intertwines the generators by shifting the powers of $S$. It transfers $\lambda_{\max}(D|_{\mathrm{span}(x,y,s)})=4$ to the candidate's hidden block $D'$. Then $P'=4I-D'$ is entrywise nonnegative, by positive semidefiniteness on the diagonal and the physical signs off the diagonal. The Gram of $x',y',P'y',P'x'$ equals that of $x,y,Py,Px$. Its diagonal is at most $(1+2q)^2(2+q)<4$, its cycle entries are at least $1$ and its opposite entries are $2q(1+q)<1/36$. The four-column obstruction of §12 excludes a factor on three hidden coordinates. By §2, exact $W$ on a positive open interval recovers the full $K$ within the calibrated physical class since $K(0)=I_2$. The same physical minimum applies to those effort data.

### 13.2 First separating moments

All alternatives below have at most five vertices, positive masses, the same labeled unit-mass ports and nonnegative conductances. In the free-total-mass class, matching the target through $U_4$ is impossible. Those moments fix the Gram of $[E,SE,S^2E]$ and give a port-preserving isometry intertwining $S$ on the span of $[E,SE]$. After identifying the hidden spaces with the target's visible hidden space, $X$ is fixed and the only possible change in $D$ is $D'=D+\alpha nn^\top$, where $n$ is a unit normal to $x,y$ there. The port edge is fixed by $C$ and full visibility excludes a component disjoint from both ports. Thus $D'$ is positive definite by Dirichlet energy. With $g'=D'^{-1}r$, conservation gives $X^\top g'=X^\top g=C\mathbf 1$, hence

$$
0=r^\top(g'-g)=-\alpha(n^\top g)(n^\top g').
$$

Here $n^\top g\ne0$ by the formula for $g$. If $n^\top g'=0$, then $Dg'=r$ and $g'=g$, a contradiction. Thus $\alpha=0$ and the exact obstruction applies.

For a five-vertex match through $U_3$, use $x'=(1,b,0)^\top$, $y'=(0,b,1)^\top$, $b=\sqrt{1+q}$. Give $D'$ eigenvalues $3,\beta,f$ on $(1,0,-1)^\top$, $(1,0,1)^\top$ and $(0,1,0)^\top$, respectively. Put $A_r=r^\top Dr$, $R_r=r^\top D^{-1}r$ and choose

$$
f=\frac{A_r-2\beta}{4b^2},\qquad
\frac2\beta+\frac{4b^2}{f}=R_r,\qquad 1<\beta<3.
$$

The left side crosses $R_r$ on $[1,3]$, with $f>3$ there. This follows from $21.95<A_r<22.1$ and $2<R_r<2.03$. The construction keeps $C$, $X^\top X$ and $X^\top D X$. The sum coupling has the prescribed squared norm and direct and inverse quadratic forms, and the difference coupling has eigenvalue $3$. These forms give the first three moments by block multiplication. The positive hidden ground vector is $(1/\beta,2b/f,1/\beta)^\top$.

With total mass fixed to $2+g^\top g$, matching through $U_3$ is already impossible. The moments $U_1,U_2$ and the mass fix the Gram of $[X,g]$, which has rank three. The third moment fixes $X^\top D X$, and $Dg=X\mathbf 1$ fixes the other blocks of $[X,g]^\top D[X,g]$. The resulting isometry intertwines the hidden blocks on their visible spaces, implying the excluded exact match. To match through $U_2$, reuse the two columns $x',y'$ above and put $a=1/(1-2q)$ and $h=g^\top g=31376127001/30751504002$. Here $C\mathbf 1=a\mathbf 1$. Choose $w\in(1/4,1/2)$ with $2(a-bw)^2+w^2=h$, which exists by opposite signs of the difference at the endpoints. Then $g'=(a-bw,w,a-bw)^\top>0$ gives the required Gram of $[X',g']$. Rotate the plane of $(1,0,1)^\top$ and $(0,1,0)^\top$ slightly to increase the first direction's coordinate in both columns while retaining positive coordinates of $g'$. Both coupling columns become strictly positive. Using masses $g_i'^2$, port-to-hidden conductances $g_i'X'_{ij}$, port edge $1$ and any fixed strictly positive hidden conductances gives a complete same-mass match.

### 13.3 Sharp noise scales and observation counts

Observe the full matrix $W(t)$ of §2 at horizons $0<t\le T$, with additive error of norm at most $\delta$ per observation in a fixed matrix norm. Set $k=6$ for free total mass and $k=5$ for the target's known total mass. For any fixed finite operator-norm cap on the alternatives' normalized generators and any fixed $k-2$ distinct fractions in $(0,1]$, there exist $c,T_0>0$ such that the maximum observation distance from the target is at least $cT^k$ for every alternative and $0<T\le T_0$. Noise below half that separation permits uniform discrimination. When the class admits the matching alternative from §13.2, the pair has distance $O(T^k)$ uniformly on $[0,T]$. Its pointwise midpoint gives identical transcripts under either hypothesis for any finite adaptive design at $\delta\ge C T^k$, forcing maximal error at least $1/2$ even with randomization. This gives the sharp noise exponents.

Writing $W_j=[t^j]W(t)$, the identity $W'=(\overline K-K)^2$ uses the coefficient $(-1)^{j+1}jU_j/((j+1)j!)$ of $t^j$ in $\overline K-K$. Hence $W_3=U_1^2/12$. For successive higher coefficients through $W_k$, the newly appearing moment enters by a nonzero multiple of its anticommutator with $U_1$. At the target $U_1$ is positive definite, so the Sylvester map is invertible. The coefficient vector $(W_3,\ldots,W_k)$ stays a positive distance from the capped alternative class. Otherwise a convergent subsequence of candidate matrices would match the prohibited moments. In the free-mass limit, rank five of the Hankel matrix forces full visibility. The positive ground vectors with port entries one cannot diverge, since normalizing a diverging subsequence would yield a nonzero nonnegative kernel vector vanishing at the ports. By the off-diagonal signs, its positive support would be a separate invisible block. The limiting ground vector is strictly positive by the same support argument. At fixed mass the ground vectors are bounded from the outset, and a zero hidden ground coordinate in the limit forces the corresponding row of $[X,g]$ to vanish, contradicting rank three. The weighted Vandermonde matrix on the chosen fractions now carries the coefficient gap to the data, with least singular value bounded below by a constant times $T^k$ and uniform remainder $O(T^{k+1})$.

For free mass a cap of at least $7$ admits a complete local matching family. In the orthonormal sum and middle hidden directions insert off-diagonal $-\sqrt{2}\eta$ in the $\beta,f$ block and set $f=(A_r-2\beta+8b\eta)/(4b^2)$. This retains the direct form $A_r$. Varying $\beta$ smoothly retains the inverse form $R_r$, since at $\eta=0$ its derivative in $\beta$ is $-2/\beta^2+2/f^2<0$. A small $\eta>0$ makes all hidden conductances positive. The rotation of §13.2, applied also to the hidden block by conjugation, makes both port couplings positive. The initial matching generator has norm below $7$, leaving slack for both changes.

To vary the moments near this complete match, prescribe nearby $(C,G,J)$ with $G=X^\top X$ and $J=X^\top D X$ and choose $X$ smoothly from its Gram. In the orthonormal frame of $XG^{-1/2}$ and its normal, the leading block of $D$ is $V=G^{-1/2}JG^{-1/2}$. Keep the last diagonal $d>0$ fixed and set $\nu=G^{-1/2}C\mathbf 1$, $\omega=V\nu-G^{1/2}\mathbf 1$. Conservation requires the cross block $\xi$ to satisfy $\xi\xi^\top\nu/d=\omega$. Its smooth solution is $\xi=\pm\sqrt d\,\omega/\sqrt{\nu^\top\omega}$ with the base sign. At the base $\nu^\top\omega>0$ because the ground vector has nonzero normal coordinate, which holds before perturbation since $\beta<f$ and persists for small changes. The strict signs persist, and the moment formulas and invertible Sylvester maps give free variation of $(W_3,W_4,W_5)$. At fixed mass, the positive definite Gram of $[X',g']$ admits positive factors for nearby blocks $X'^\top X'$ and $C\mathbf 1$ with its last entry fixed to $h$. Using those factors and the same hidden conductances gives free variation of $(W_3,W_4)$ under any cap strictly above the complete matching base's norm.

For all sufficiently small $T$, any $k-3$ distinct horizons in $(0,T]$ can be matched exactly within the corresponding local family. The Newton divided differences of $W(t)/t^3$ at those nodes give the free coefficient vector plus an $O(T)$ error in value and first parameter derivative, uniformly even for clustered nodes. This follows by the mean-value formula for divided differences. Solving against the target divided differences by contraction gives the match. For any deterministic adaptive design with at most $k-3$ queries, use the nodes on its exact target transcript. The matching network reproduces that transcript. Under the stated cap slack, the minimum deterministic exact count is therefore four for free mass and three at fixed mass.

One randomized query uses $t=aT$ with $a$ uniform on $[1/2,1]$ and accepts within $\delta$ of the target at that time. The type I error is zero. Uniformly for alternatives within the cap and fixed before the draw, with noise allowed to depend on the realized horizon, the type II error is at most

$$
\min\{1,C(\delta/T^k+T)^{1/(k-3)}\}.
$$

Indeed, dividing the true difference by $a^3T^k$ gives a polynomial in $a$ of degree at most $k-3$ plus $O(T)$. Some scalar entry polynomial has a coefficient uniformly bounded away from zero by the coefficient gap. Acceptance puts that entry in a sublevel set of size $O((\delta/T^k+T)^{1/(k-3)})$. Lagrange interpolation at $k-2$ points spaced proportionally to the measure of the set gives this bound. Thus for every fixed positive error tolerance one query allows noise proportional to $T^k$ for sufficiently small $T$. With exact data and any fixed finite alternative, the zero set of a nonzero analytic entry of the difference has measure zero, so this one-query test has zero error without a common cap.

### 13.4 Uniform visible spectral tails

The uniform upper guarantees also hold for a class of these alternatives with uniform integrability of the fourth visible moment for free mass or the third for fixed mass. For an orthonormal eigenbasis with rates $\lambda_j$ and port projections $v_j$, the precise condition for $m=4$ or $3$, respectively, is

$$
\lim_{L\to\infty}\ \sup_S\ \sum_{\lambda_j>L}\lambda_j^m\|v_j\|^2=0 .
$$

The trace weights sum to two. The Taylor remainder of $e^{-u}$ through degree $m$ is bounded by $C_m u^m\min(u,1)$ for $u\ge0$. Splitting the spectral sum at $L$ gives a uniform $o(t^m)$ heat remainder. Centering cancels $U_0$ and the centered kernel is $O(t)$ on a window of length $t$, so squaring in product order and integrating gives a uniform $o(T^{m+2})$ Gramian remainder. To retain the coefficient gap, a coefficient-matching sequence with an escaping eigenvalue would lose a rank-one term from its limiting rank-five Gram. At free mass the term comes from $(v_j,\lambda_j v_j,\lambda_j^2 v_j)$ and vanishes by the fourth visible tail. At fixed mass use the Gram of $[E,SE,z]$ and the term from $(v_j,\lambda_j v_j,\langle e_j,z\rangle)$, where $e_j$ is the eigenvector. Its ground coordinate is zero at every positive rate, and the visible coordinates vanish as the rate escapes. In both cases at most four terms remain, a contradiction. A bounded subsequence is excluded by the preceding compactness argument.

Consequently the fixed designs still separate by at least $cT^k$ with $k=m+2$, and the random-horizon bound has a uniform $o(1)$ in place of $T$. The sharp lower noise bound requires the class to contain the matching alternative, and the deterministic count obstruction requires it to contain the corresponding local family.

The two-port arguments above have independent mathematical review and exact rational replay of the underlying network. Lean formalization is pending and research priority remains unverified.

## 追加锚（本行以下为增补区）

## 14. Unrestricted two-port separation and statistical experiments

The exact order statement of §13.1 and the free-mass obstruction through $U_4$ in §13.2 are now formalized for the rational target. The Lean declaration `D5.S3.Combinatorics.SpectralGraph.TwoPortHeatRealization.exact_order_gap` proves stationary-inclusive Hankel and minimum linear order five, minimum physical order six, and the physical obstruction to matching all of $U_0,\ldots,U_4$. [Merged PR #33943](https://github.com/the-omega-institute/trureturing/pull/33943) · [Lean at merge cafdf6e69893f0728a0890878db457a8abe70d84](https://github.com/the-omega-institute/trureturing/blob/cafdf6e69893f0728a0890878db457a8abe70d84/D5/S3/Combinatorics/SpectralGraph/TwoPortHeatRealization.lean)

### 14.1 Sharp separation without a spectral restriction

**Theorem 14.1.** Keep the six-vertex target $S_*$ and its total mass $M=92879135005/30751504002$. Let $S$ range over all physical networks with at most five vertices, the same two labeled unit-mass ports, arbitrary positive hidden masses and nonnegative conductances, including disconnected networks. Use the actual full zero-net-current Gramian of §2 and any fixed matrix norm. Set $(d,k)=(4,6)$ for free total mass and $(d,k)=(3,5)$ when total mass equals $M$. For every fixed $0<a_1<\cdots<a_d\le1$ there exist $c,T_0>0$ such that

$$
\max_{1\le i\le d}\|W_S(a_iT)-W_*(a_iT)\|\ge cT^k
\qquad(0<T<T_0)
$$

simultaneously for every such $S$, even if chosen as a function of $T$. Both classes allow arbitrarily large generators and visible moments without a uniform spectral-tail condition. The same conclusion at fixed mass consequently holds at any four fixed distinct fractions. In each mass regime a single fixed physical competitor from §13.2 satisfies $\sup_{0\le t\le T}\|W_S(t)-W_*(t)\|\le C T^k$ for small $T$.

### 14.2 Moment recovery in the presence of large rates

Write $A_j=v_jv_j^\top$ for the port weight of an eigenvector of $S$ at rate $\lambda_j\ge0$. The weights sum to $I_2$. With $H(a)=(\overline K_{aT}-K(aT))/(aT)$ and $G(a)=W(aT)/T^3$,

$$
H(a)=\sum_j\lambda_j A_j\int_0^1 u e^{-aT\lambda_j u}\,du,
\qquad G'(a)=a^2H(a)^2.
$$

All $(-1)^rH^{(r)}$ are positive semidefinite and $H(b)\preceq(a/b)^2H(a)$ for $0<b\le a$. The trace $f=\operatorname{tr}(H^2)$ is completely monotone by the product rule and positivity of the trace of a product of two positive matrices.

Assume a sequence $T\downarrow0$ of competitors with data errors $o(T^k)$. For $a_0=0$, choose a linear combination $L(f)=\sum_{i=1}^d c_i\int_{a_{i-1}}^{a_i}a^2 f(a)\,da$ annihilating polynomials through degree $d-2$. The weighted moment minors are integrals of strictly positive Vandermonde determinants, so the cofactor weights alternate. Interpolation at $a_1,\ldots,a_{d-1}$ makes all signed remainders have the same sign and gives $|L(f)|\ge c_0(-1)^{d-1}f^{(d-1)}(a_d)$ with $c_0>0$. At the fixed target $f_*^{(d-1)}=O(T^{d-1})$, so $L(f_*)=O(T^{d-1})$. The measured increments of $G$, including $G(0)=0$, give the same bound for $L(f)$ for $(d,k)=(4,6)$ or $(3,5)$. On $[a_1,a_d]$, monotonicity bounds $\|H\|$ using $\operatorname{tr}G(a_1)$, and $H(a)^2\preceq C H(a_d)$. The increment $G(a_d)-G(a_1)$ has a positive definite limit proportional to $U_{1,*}^2$. Hence $H(a_d)\succeq\kappa I$ for some $\kappa>0$. The product rule bounds $\operatorname{tr}((-1)^{d-1}H^{(d-1)}(a_d))=O(T^{d-1})$.

Split rates at $T\lambda_j=1$, writing $U_r^{\rm slow}$ for the moments summed over $T\lambda_j\le1$. The derivative multiplier for order $l=d-1$ is $\lambda_j(T\lambda_j)^l\int_0^1 u^{l+1}e^{-a_d T\lambda_j u}\,du$. It bounds a constant times $T^l\lambda_j^{l+1}$ on slow rates, and on fast rates bounds a constant times $\lambda_j/(T\lambda_j)^2$ by restricting the integral to $u\le1/(T\lambda_j)$. Thus $\operatorname{tr}U_d^{\rm slow}=O(1)$ and $H_{\rm fast}=O(T^{d-1})$ uniformly on $[a_1,a_d]$. Taylor expansion there gives

$$
H(a)=\frac{U_1^{\rm slow}}2
       -\frac{aT U_2^{\rm slow}}3
       +\frac{a^2T^2 U_3^{\rm slow}}8
       +O(T^3)
$$

for four observations, or the linear truncation with $O(T^2)$ remainder for three. Integrate the ordered expansion of $H^2$ against $a^2$ over the $d-1$ intervals after $a_1$. Their weighted moment matrix is invertible. The constant coefficient gives the positive square root and the successive coefficients, divided by the corresponding powers of $T$, give invertible Sylvester equations at $U_{1,*}/2$. This recovers $U_r^{\rm slow}\to U_{r,*}$ for $1\le r\le d-1$.

For free mass the limiting shifted Hankel matrix with blocks $[U_{1,*},U_{2,*};U_{2,*},U_{3,*}]$ is positive definite of rank four. Indeed it is the Gram of $S_*^{1/2}[E,S_*E]$ and $[E,S_*E,z_*]$ is independent by the hidden frame $[x,y,g]$. An escaping positive-rate mode is either omitted from the slow Gram or contributes squared row norm $(\lambda_j+\lambda_j^3)\|v_j\|^2=O(1/\lambda_j)$ by the fourth-moment bound. With at least one zero mode, at most three positive-rate rows remain. This contradicts the limiting rank four. Generators along the proposed sequence must therefore be bounded, and the bounded four-horizon separation in §13.3 contradicts its assumed errors.

The four-horizon argument also gives the fixed-mass fifth power directly. For errors $o(T^5)$, the same interpolation with $d=4$ yields $T^3\operatorname{tr}U_4^{\rm slow}=o(T^2)$ and $H_{\rm fast}=o(T^2)$ on the positive observation interval. In the quadratic expansion of $H$, Hölder's inequality with weights $\lambda_j\|v_j\|^2$ and variable $T\lambda_j$ gives linear and quadratic coefficients $o(T^{2/3})$ and $o(T^{4/3})$. This controls the higher products in the square by $o(T^2)$ and again recovers the first three slow moments. The rank-four shifted Hankel limit excludes every fast mode. The calibrated Gram of $[E,SE,z]$, with $Sz=0$, $E^\top z=\mathbf1$ and $z^\top z=M$, now converges to the rank-five target Gram. A remaining escaping slow mode has zero ground coordinate and squared row norm $(1+\lambda_j^2)\|v_j\|^2=O(1/\lambda_j)$ by the bounded third moment, contradicting rank five. The bounded fixed-mass theorem applies to the resulting sequence.

### 14.3 Three horizons at fixed mass

With three observations, the first two slow moments converge and the third slow moment is bounded, as above. If all fast visible weights tend to zero, the slow calibrated Gram of $[E,SE,z]$ converges to the rank-five target Gram. Any escaping row is absent or vanishes by the third-moment bound. A bounded subsequence is already excluded by §13.3. Hence along a subsequence there is a fast atom with $w=\|v_j\|^2$ bounded away from zero. With the three cofactor weights chosen with signs $(+,-,+)$, each trace pair term in $f$ has nonnegative interpolation functional by complete monotonicity. The fast atom's self term on the first interval is therefore $O(T^2)$ because its later interval integrals are $O(T^4)$. This first integral equals

$$
\frac{w^2}{T^3\lambda_j}\int_0^{a_1T\lambda_j}
 b^2\left(\int_0^1 u e^{-bu}\,du\right)^2 db.
$$

The integral is bounded below on $T\lambda_j>1$, forcing $\lambda_j\ge cT^{-5}$.

Pass to a subsequence with fixed vertex count and converging eigenbasis. Let $P$ project onto the limiting finite-rate modes, $R$ be their generator, $B=PE$ and $z$ the limiting ground vector. The first two finite-rate moments equal $C=U_{1,*}$ and $U_{2,*}$ since the omitted slow escaping contributions vanish. Also $Pz=z$, $Rz=0$, $B^\top z=\mathbf1$ and $\|z\|^2=M$. Choosing times $s\downarrow0$ with $s\lambda_j\to\infty$ for all escaping rates makes $e^{-sS}\to P$. The off-diagonal signs of $S$ make $e^{-sS}$ entrywise nonnegative, by shifting $-S$ by a scalar diagonal before expanding the exponential. Hence $P$ is entrywise nonnegative. Each nonzero support block of this symmetric nonnegative projection has rank one by Perron–Frobenius. Positive definiteness of $C$ puts the projected ports in different blocks, so $B^\top B=\operatorname{diag}(b_1,b_2)$.

In the Gram of $[B,RB,z]$ the positive definite lower block is $\operatorname{diag}(U_{2,*},M)$ and the Schur complement is

$$
A=\operatorname{diag}(b_1,b_2)-C U_{2,*}^{-1}C-M^{-1}\mathbf1\mathbf1^\top.
$$

Its off-diagonal is nonzero by the rational evaluation below, forcing rank at least four for $P$. There are exactly five states and a single escaping eigenvector with limit $u$, so $P=I-uu^\top$. Nonnegativity implies $u_i u_j\le0$ for $i\ne j$. The visible escape, the diagonal port block and $C\succ0$ force its support to contain just one port and one hidden coordinate. By target symmetry take that port to be the first, so $b_2=1$. Put $A_*=I-CU_{2,*}^{-1}C-M^{-1}\mathbf1\mathbf1^\top$. The rank-one Schur complement $A$ annihilates $h=(A_{*,22},-A_{*,12})^\top$. With $\gamma=U_{2,*}^{-1}Ch$, the projection residual gives $Bh=RB\gamma+z(\mathbf1^\top h/M)$. Applying $B^\top R^2$ yields

$$
U_{2,*}h=U_3^{\rm finite}\gamma,qquad U_3^{\rm finite}=B^\top R^3B.
$$

The escaping atom's initial layer contributes $O(T^2)$ to $G$ since $\lambda_j\ge cT^{-5}$. Its ordered mixed terms with the finite-rate response are $O(T^3)$ because $a^2\|H_j(a)\|\le C/(T^2\lambda_j)$. Its self term differs from the integral over $[0,\infty)$ by $O(T^6)$ at each positive observation fraction. After division by $T^2$ it thus has a common subsequential limit proportional to $e_1e_1^\top$ at the three observations. The finite-rate part of $G$ has coefficients at $a^3,a^4T,a^5T^2$ respectively

$$
\frac{U_1^2}{12},\qquad
-\frac{U_1U_2+U_2U_1}{24},\qquad
\frac{U_1U_3+U_3U_1}{80}+\frac{U_2^2}{45},
$$

using its actual finite-rate moments, with uniform remainder $O(T^3)$. A functional of the three values annihilating $a^3,a^4$ and nonzero on $a^5$ eliminates the lower-order differences before taking limits. Since the assumed errors in $G$ are $o(T^2)$, for some scalar $s$ we obtain

$$
U_3^{\rm finite}=U_{3,*}-s\mathcal L_C^{-1}(e_1e_1^\top),
\qquad \mathcal L_C(Y)=CY+YC.
$$

The two equations are incompatible for this target. In the orthonormal symmetric and antisymmetric port basis indexed by $+,-$, let $p=125000/123999$ and use $q$ from §12. The eigenvalue pairs of $C,U_{2,*},U_{3,*}$ are respectively

$$
c=(p,p+2),\qquad m_i=c_i^2+d_i,\qquad
n_i=c_i^3+2c_id_i+j_i,
\quad d=(3+2q,1),\quad j=(4d_+-(1+2q)^2,3).
$$

Write $r_+=1-2/M-c_+^2/m_+$ and $r_-=1-c_-^2/m_-$. Direct rational evaluation gives $-72/10000<(r_+-r_-)/2=A_{*,12}<-70/10000$. Rescale $h$ and $\gamma$ in this basis by $\sqrt2$, giving coordinates $h=(r_-,r_+)$ and $\gamma_i=c_i h_i/m_i$. The preceding equations require proportionality of the vectors with coordinates

$$
v_i=n_i\gamma_i-m_i h_i,
\qquad w_i=\sum_{j\in\{+,-\}}\frac{\gamma_j}{2(c_i+c_j)}.
$$

Exact rational arithmetic gives the determinant

$$
v_+w_--v_-w_+
=-\frac{114045645488209846090976452240541508027266971504950645694164014592577566137505033999}
{306736230930913013601872935583335745259128781992517186192615538933660287252187437500000}
\in\left(-\frac{38}{100000},-\frac{36}{100000}\right).
$$

This excludes the fast regime and completes the three-horizon contradiction. All contradictions rule out sequences with normalized errors tending to zero, which establishes the uniform quantifiers of Theorem 14.1.

### 14.4 Deterministic, Gaussian and random observations

With additive noise bounded by $\delta$ in a fixed matrix norm at every observation, the $d$ fixed horizons of Theorem 14.1 discriminate uniformly for $2\delta<cT^k$. The fixed matching competitor gives identical midpoint replies under either hypothesis at every $0<t\le T$ when $\delta\ge C T^k$ for a sufficiently large constant. This forces maximal error at least $1/2$ for any finite adaptive experiment, including randomized ones. The local matching families of §13.3 are admitted in the unrestricted classes. For sufficiently small $T$ they match any $d-1$ exact positive horizons at most $T$, even clustered ones, including the nodes on a deterministic policy's target transcript. The minimum deterministic exact query counts are therefore four for free mass and three for fixed mass.

For $N\ge d$ full-matrix readings, add independent centered Gaussian noise of covariance $\sigma^2 I_3$ in Frobenius-isometric symmetric vectorization. Average balanced repetitions at the $d$ separating horizons and accept within half the guaranteed separation of the target stack. The Gaussian norm tail bounds both errors by $\min\{1,C_0\exp(-c_0 NT^{2k}/\sigma^2)\}$. Against the fixed matching competitor, each conditional Gaussian divergence is at most $C_1T^{2k}/\sigma^2$ uniformly over query times in $(0,T]$. The chain rule gives this bound multiplied by $N$ for the full transcript of any adaptive randomized policy. If both errors are at most $r<1/2$, binary relative entropy requires divergence at least $(1-2r)\log((1-r)/r)$. Thus the same physical target has sharp information scales $NT^{12}/\sigma^2$ and $NT^{10}/\sigma^2$ respectively. Consistency for $N\ge d$ is equivalent to divergence of the corresponding scale, and vanishing scale rules out nonvanishing discrimination advantage.

A single random horizon $t=aT$, with $a$ uniform on $[1/2,1]$, also suffices for consistency at $\delta=o(T^k)$ over the unrestricted class. The alternative may depend on $T$ but is fixed before the draw, and the bounded noise may depend on the realized horizon. Accept when the observed matrix is within $\delta$ of the target at that horizon. Type I error is zero. For any positive spacing $\eta$, the separation proof is uniform on the compact family of $d$-tuples in $[1/2,1]$ with consecutive gaps at least $\eta$. If the nodes varied along a contradiction sequence, their limiting Vandermonde determinants, interpolation remainder constants and positive Loewner floor would still be nondegenerate, and the rational determinant in §14.3 is independent of the nodes. If the sets where $\|W_S(aT)-W_*(aT)\|\le2\delta$ had lengths bounded below by $\varepsilon>0$, one could select $d$ points from each set separated by $\varepsilon/8$, by successively removing intervals of radius $\varepsilon/8$. This contradicts uniform separation. Acceptance requires membership in these sets, so the worst-case type II error tends to zero as $T\downarrow0$ and $\delta/T^k\to0$. The same spacing argument permits a sufficiently small positive constant times $T^k$ for any prescribed positive error tolerance. At zero noise, for every $T>0$ each fixed alternative has a nonzero analytic entry of the Gramian difference by the exact heat obstruction and §2, so the test has zero error. The midpoint pair applies to random horizons at the larger constant noise level. Sections 13.3–13.4 retain the quantitative type II bound $\min\{1,C(\delta/T^k+T)^{1/(k-3)}\}$ in the capped class and the same expression with a uniform $o(1)$ replacing $T$ under the stated visible-tail condition.

The unrestricted separation and statistical conclusions, including the fixed-mass three-horizon argument, have independent ordinary mathematical review. The rational determinant has been verified by exact arithmetic. Research priority remains unverified.

## 追加锚（本行以下为增补区）

## 15. Confluent two-port separation and optimal one-horizon random design

### 15.1 Uniform separation at coalescing horizons

**Theorem 15.1.** Keep the rational six-vertex target of §13.1, its mass $M=92879135005/30751504002$ and the physical alternatives of Theorem 14.1, with at most five vertices, two labeled unit-mass ports, arbitrary positive hidden masses and nonnegative conductances, including disconnected networks. Use the actual full zero-net-current Gramian of §2. Put $m=3$ for free total mass and $m=2$ when the total mass equals $M$. For $a\in I=[1/2,1]$ and $T>0$ define

$$
Q_S(a)=\frac{W_S(aT)}{a^3T^3},\qquad R(a)=Q_S(a)-Q_*(a).
$$

There exist $c,T_0>0$ such that simultaneously for every alternative, every $0<T<T_0$ and every ordered multiset $a_0\le\cdots\le a_m$ in $I$,

$$
\max_{0\le j\le m}\|R[a_0,\ldots,a_j]\|_{\rm op}\ge cT^m.
$$

The brackets denote divided differences, extended continuously to repeated nodes by Hermite interpolation. In particular, for distinct nodes of minimum consecutive spacing $d>0$,

$$
\max_{0\le i\le m}\|W_S(a_iT)-W_*(a_iT)\|_{\rm op}
\ge c' T^{m+3}d^m .
$$

Both estimates are uniform over the unrestricted physical class, with the competitor allowed to depend on $T$ and the node multiset.

### 15.2 Uniform extraction of the slow moments

Suppose the first estimate fails along a sequence $T\downarrow0$, with every prefix divided difference of $R$ equal to $o(T^m)$. Use the notation of §14.2, with the spectral rates $\lambda_j\ge0$, port weights $A_j=v_jv_j^\top$ summing to $I_2$, and $G(a)=W_S(aT)/T^3$. Then

$$
\begin{aligned}
H(a)&=\sum_j\lambda_j A_j\int_0^1 u e^{-aT\lambda_j u}\,du,\\
G'(a)&=a^2H(a)^2,\qquad Q_S(a)=\int_0^1 u^2 H(au)^2\,du .
\end{aligned}
$$

The divided-difference product rule applied to $G-G_*=Ra^3$ gives

$$
(G-G_*)[a_0,\ldots,a_j]
=\sum_{i=0}^j R[a_0,\ldots,a_i]\,[a_i,\ldots,a_j]a^3.
$$

The polynomial differences are uniformly bounded, so every prefix difference of $G-G_*$ is $o(T^m)$, including at repeated nodes. Thus $G(a_0)$ is bounded and the first difference of $G$ has a uniformly positive definite lower bound, since the target derivative converges uniformly on $I$ to $a^2U_{1,*}^2/4$.

For $s\in I$ one has $H(1)\preceq H(s)\preceq s^{-2}H(1)$. By monotonicity on $(0,1]$ and positivity of the trace of products of positive semidefinite matrices,

$$
\operatorname{tr}G(a_0)\ge \frac{a_0^3}{3}\operatorname{tr}H(1)^2.
$$

This bounds $H(1)$ above. It then gives $H(s)^2\preceq\|H(s)\|_{\rm op}H(s)\preceq C_0 H(1)$ on $I$. Taking the average of $G'$ between $a_0,a_1$, or evaluating the derivative at a repeated node, yields a uniform lower bound on $H(1)$ as well. In particular $\kappa I_2\preceq H(1)\preceq B I_2$ along the sequence for some $\kappa,B>0$.

Write $f=\operatorname{tr}H^2$ and $q=\operatorname{tr}Q_S$. All $(-1)^rH^{(r)}$ are positive semidefinite. Every term of $(-1)^rf^{(r)}$ in the trace product rule is nonnegative, and $q$ is completely monotone by its integral expression. The highest scalar Hermite difference of $q$ differs from the corresponding target difference by $o(T^m)$. The scalar Hermite mean-value theorem and the fixed target expansion give $(-1)^m q^{(m)}(\xi)=O(T^m)$ for some $\xi\in I$. The two endpoint terms of the trace product rule imply

$$
\begin{aligned}
(-1)^m q^{(m)}(\xi)
&=\int_0^1 u^{m+2}(-1)^m f^{(m)}(\xi u)\,du\\
&\ge \frac{2\kappa}{m+3}\operatorname{tr}\big((-1)^m H^{(m)}(1)\big).
\end{aligned}
$$

Here $H(\xi u)\succeq H(1)$ and $(-1)^m H^{(m)}(\xi u)\succeq(-1)^m H^{(m)}(1)$ by the spectral formula.

Split the spectral sum at $x=T\lambda=1$, with slow rates satisfying $x\le1$. The multiplier of $A$ for a single mode in $(-1)^rH^{(r)}(a)$ is

$$
\lambda x^r\int_0^1 u^{r+1}e^{-axu}\,du .
$$

At $a=1,r=m$ this is at least $e^{-1}T^m\lambda^{m+1}/(m+2)$ on slow rates and at least $e^{-1}\lambda/((m+2)x^2)$ on fast rates, the latter by restriction to $u\le1/x$. For $x>1$ and $a\in I$ the multiplier for any fixed $r$ is at most $(r+1)!a^{-r-2}\lambda/x^2$. Consequently

$$
\operatorname{tr}U_{m+1}^{\rm slow}=O(1),
\qquad H_{\rm fast}=O_{C^m(I)}(T^m).
$$

All lower slow moments are bounded using $\sum_j A_j=I_2$ and $\lambda^j\le 1+\lambda^{m+1}$ for $j\le m+1$. The scalar Taylor remainder of the exponential after differentiation through order $m$ gives a bound by a constant times $T^m\operatorname{tr}U_{m+1}^{\rm slow}$. Thus

$$
H(a)=\sum_{\ell=0}^{m-1}\frac{(-aT)^\ell}{\ell!(\ell+2)}
U_{\ell+1}^{\rm slow}+O_{C^m(I)}(T^m).
$$

The ordered square truncated through degree $m-1$ in $aT$ has the same remainder bound. Integration of $G'=a^2 H^2$ from $1/2$ gives

$$
G(a)=K+\sum_{\ell=0}^{m-1} a^{\ell+3} T^\ell b_\ell
       +O_{C^m(I)}(T^m),
$$

where $K$ is an additive constant and $b_\ell$ is the coefficient obtained by squaring the slow expansion and integrating the corresponding monomial. In particular $b_0=(U_1^{\rm slow})^2/12$, and every subsequent $b_\ell$ is the sum of a nonzero multiple of $U_1^{\rm slow}U_{\ell+1}^{\rm slow}+U_{\ell+1}^{\rm slow}U_1^{\rm slow}$ and a polynomial in lower slow moments. The integration constant may include contributions from the fast initial layer.

The first through $m$-th prefix differences annihilate the constant and determine the coefficients of $a^3,\ldots,a^{m+2}$ by an invertible linear map, uniformly over the ordered node multisets in $I$. To see this, let $p$ be a linear combination of these powers in the kernel of that map. Then $p-p(a_0)$ has zeros at all the nodes counting multiplicity by Hermite interpolation. Repeated Rolle's theorem gives at least $m$ positive zeros counting multiplicity of $p'(a)=a^2r(a)$, where $\deg r\le m-1$. Hence $p'=0$ and $p=0$. The matrix of the map is continuous over the compact space of node multisets, so its inverse is uniformly bounded. At complete coalescence at $a$, its entries are $\binom{k}{j}a^{k-j}$ for $1\le j\le m$, $3\le k\le m+2$.

Applying this inverse to $G-G_*$ and the bounded Hermite differences of the remainders gives $T^\ell(b_\ell-b_{\ell,*})=O(T^m)$ for $0\le\ell<m$. Dividing by the indicated powers of $T$, recovering the leading positive semidefinite square root and then solving successive Sylvester equations at the positive definite limit $C=U_{1,*}$ gives

$$
U_j^{\rm slow}\longrightarrow U_{j,*}\qquad(1\le j\le m).
$$

These estimates require only the uniform control on the positive observation interval and hold for arbitrary coalescence.

### 15.3 Exclusion of escaping rates and bounded limits

At free mass $m=3$. The limiting shifted Hankel matrix

$$
\begin{pmatrix}U_{1,*}&U_{2,*}\\U_{2,*}&U_{3,*}\end{pmatrix}
$$

is positive definite of rank four as in §14.2. An escaping rate either gives no row in the slow Hankel factor or contributes a row of squared norm $(\lambda+\lambda^3)\|v\|^2=O(1/\lambda)$ by the fourth slow moment bound. At least one rate is zero by the physical ground equation, so the escape would leave at most three nonvanishing positive-rate rows. This contradicts the limiting rank four.

For fixed mass $m=2$, suppose some rates escape. Pass to a subsequence with fixed dimension, convergent eigenbasis and every rate either convergent and finite or tending to infinity. Write $P$ for the projector onto the limiting finite-rate modes, $L$ for their generator, $B=PE$ and $z$ for the limit of the ground vectors of squared norm $M$. The bounded third slow moment makes the first two moment contributions of slow escaping modes vanish. Thus $B^\top LB=C$ and $B^\top L^2B=U_{2,*}$. Also $Pz=z$, $Lz=0$, $B^\top z=\mathbf 1$ and $z^\top z=M$. If every escaping visible weight tends to zero, then $B^\top B=I_2$. The Gram of $[B,LB,z]$ equals the rank-five target Gram of $[E,S_*E,z_*]$, contradicting $\operatorname{rank}P\le4$.

Otherwise an escaping atom has visible weight $w=\|v\|^2$ bounded away from zero along a subsequence. It must be fast by the third slow moment bound. The contribution of this atom's self term to $(-1)^m q^{(m)}(\xi)$ is bounded below by

$$
c_m\lambda^2 w^2 x^m\int_0^{1/x}u^{m+2}\,du
=c'_m\frac{w^2}{T^3\lambda},
\qquad x=T\lambda>1 .
$$

Indeed on the integration interval the exponential factors in the self term and its derivatives have positive uniform lower bounds, and all other signed trace pair terms are nonnegative. As $m=2$, the bound $q^{(2)}(\xi)=O(T^2)$ forces $\lambda\ge c_0T^{-5}$.

Choose heat times tending to zero with their products with all escaping rates tending to infinity. The physical heat semigroups are entrywise nonnegative by the off-diagonal signs, and at these times they converge to $P$. Each nonzero support block of this symmetric nonnegative projection has rank one by Perron–Frobenius. Since $C\succ0$, the projected ports are independent and belong to distinct blocks, giving $B^\top B=\operatorname{diag}(b_1,b_2)$. The Schur complement of the lower block $\operatorname{diag}(U_{2,*},M)$ in the Gram of $[B,LB,z]$ is

$$
A=\operatorname{diag}(b_1,b_2)-CU_{2,*}^{-1}C-M^{-1}\mathbf1\mathbf1^\top .
$$

By §14.3 its off-diagonal lies strictly between $-72/10000$ and $-70/10000$. The Gram has rank at least four, so $\operatorname{rank}P=4$ in dimension five with exactly one escaping mode. Write $P=I-uu^\top$ for its limiting unit eigenvector $u$. Entrywise nonnegativity implies $u_i u_j\le0$ for $i\ne j$, hence at most two nonzero coordinates. Visible escape, $B^\top B$ diagonal and both projected ports nonzero force the support to consist of one port and one hidden coordinate. By target symmetry choose the first port. Then $b_2=1$, the Schur complement has rank one, and with

$$
h=(A_{22},-A_{12})^\top,\qquad \gamma=U_{2,*}^{-1}Ch,
$$

the Gram kernel identity gives $Bh=LB\gamma+z(\mathbf1^\top h/M)$. Applying $B^\top L^2$ gives $U_3^{\rm finite}\gamma=U_{2,*}h$ with $U_3^{\rm finite}=B^\top L^3B$.

For this unique fast mode let $A_f$ denote its port weight at each member of the sequence and $H_f$ its term in $H$. For all $a>0$, $a^2\|H_f(a)\|_{\rm op}\le \|A_f\|_{\rm op}/(T^2\lambda)=O(T^3)$. The finite-rate terms are uniformly bounded down to zero and the mixed terms integrated in $G$ are therefore $O(T^3)$, with the same bound through two derivatives on $I$ by differentiation of the bulk integrand. The integral of the fast self term over $[0,\infty)$ is

$$
K_T=\frac{A_f^2}{T^3\lambda}
\int_0^\infty b^2\left(\int_0^1 u e^{-bu}\,du\right)^2 db
=\frac{A_f^2}{2T^3\lambda}.
$$

The last integral is $1/2$ by integration by parts using $1-(1+b)e^{-b}$. The tail from $a$ to infinity is $O_{C^2(I)}(T^6)$ by the fast derivative bounds and integration of the bound $O(1/(b^2T^4\lambda^2))$ for the self integrand at normalized horizon $b\ge a$. Along a subsequence $T^{-2}K_T\to s e_1e_1^\top$ for $s\ge0$. This term contributes $K_T a^{-3}$ to $Q_S$, with the mixed terms and tail still $O_{C^2(I)}(T^3)$ in total.

For the actual bounded-rate moments at each member of the sequence, denoted $U_j^{\rm fin}$, the finite-rate contribution to $Q_S$ is

$$
\frac{(U_1^{\rm fin})^2}{12}
-aT\frac{U_1^{\rm fin}U_2^{\rm fin}+U_2^{\rm fin}U_1^{\rm fin}}{24}
+a^2T^2\left(
\frac{U_1^{\rm fin}U_3^{\rm fin}+U_3^{\rm fin}U_1^{\rm fin}}{80}
+\frac{(U_2^{\rm fin})^2}{45}\right)
+O_{C^2(I)}(T^3).
$$

Taking the second prefix difference of $R$ eliminates the constant and linear finite-rate terms. The value on $a^2$ is one and

$$
6\le [a_0,a_1,a_2]a^{-3}\le192
$$

by the scalar Hermite mean-value formula. Pass to a subsequence of node multisets and divide by $T^2$. The plateau and the $o(T^2)$ residual imply

$$
U_3^{\rm finite}=U_{3,*}-\tau\mathcal L_C^{-1}(e_1e_1^\top),
\qquad \mathcal L_C(Y)=CY+YC,\quad \tau\ge0 .
$$

Combined with the Gram kernel identity, this requires proportionality of the vectors $U_{3,*}\gamma-U_{2,*}h$ and $\mathcal L_C^{-1}(e_1e_1^\top)\gamma$. In the rescaled symmetric and antisymmetric coordinates of §14.3 these are precisely the rational vectors $v,w$ evaluated there, with $h=(r_-,r_+)^\top$ and $\gamma_i=c_i h_i/m_i$ in those coordinates. Their determinant lies strictly between $-38/100000$ and $-36/100000$. The contradiction excludes the visible fast escape, including a vanishing limiting plateau and complete coalescence.

It remains in each class to exclude bounded generators. Uniform expansion of $Q_S$ through degree $m$ in $aT$ has an $O_{C^m(I)}(T^{m+1})$ remainder. The prefix divided differences of the powers $1,a,\ldots,a^m$ form a triangular matrix with diagonal one and continuous entries on the compact multiset space. Its uniform inverse gives $T^\ell(W_{\ell+3,S}-W_{\ell+3,*})=o(T^m)+O(T^{m+1})$ for $0\le\ell\le m$. By the positive square root and Sylvester equations this forces $U_1,\ldots,U_{m+1}$ to converge to the target moments.

In the free-mass case take a convergent matrix subsequence. The limiting Hankel rank five forces dimension five and full visibility from the ports. The ground vectors of the physical candidates have both port entries one. If their norms diverged, normalization would produce a nonzero nonnegative vector in the limiting kernel with zero port coordinates. The sign-compatible kernel equation implies that its positive support has no conductance edges to its complement, contradicting full visibility. The ground vectors are thus bounded. Their limit has port coordinates one and is strictly positive by the same support argument. The limiting generator with this ground vector is physical. The fourth-moment rigidity argument of §13.2 identifies the hidden block up to $\alpha nn^\top$ perpendicular to the two coupling columns, and the ground equations force $\alpha=0$. The four nonnegative vectors $x,y,(4I-D)y,(4I-D)x$ have a Gram of ordinary rank three and completely positive rank four, with opposite entry $251252001/31250000000<1/36$. The cycle obstruction of §12 requires four hidden coordinates, which excludes the five-state limit.

In the fixed-mass case the ground vectors are already bounded by the mass. The limiting Gram of $[E,SE,z]$ has rank five, since it is fixed by $U_1,U_2,M$. If a coordinate of $z$ vanished, the sign-compatible kernel equation would make $E,SE,z$ all vanish there, contrary to rank five in dimension five. Hence the limiting ground vector is strictly positive. Matching $U_1,U_2,U_3$ and the mass identifies the rank-three hidden frame $[X,g]$ and its conserved compressed form $[X,g]^\top D[X,g]$ as in §13.2. The resulting port-preserving hidden isometry gives the excluded exact realization.

This proves the first inequality of Theorem 15.1 by contradiction. For distinct nodes the ordinary divided-difference formula bounds all prefix differences by $C_m\max_i\|W_S(a_iT)-W_*(a_iT)\|_{\rm op}/(T^3d^m)$ since $a_i\ge1/2$ and $d\le1$. The second inequality follows.

### 15.4 Sharp sublevel probabilities and physical contact

**Theorem 15.2.** Let $a$ be uniform on $I$ and define

$$
P_T(\varepsilon)=\sup_S\Pr\big(\|W_S(aT)-W_*(aT)\|_{\rm op}\le\varepsilon\big),
$$

where the alternative is fixed before the draw. For all sufficiently small $T>0$ and every $\varepsilon\ge0$, uniformly in these two regimes,

$$
P_T(\varepsilon)\asymp
\begin{cases}
\min\{1,(\varepsilon/T^6)^{1/3}\},&\text{free total mass},\\
\min\{1,(\varepsilon/T^5)^{1/2}\},&\text{total mass }M .
\end{cases}
$$

The constants depend only on the target and mass regime. Complete physical five-vertex alternatives attain the lower orders by contact of order exactly $m$ at any prescribed center $a_0\in I$.

For a sublevel set of positive Lebesgue length $l$ in $I$, choose $m+1$ points from it with minimum spacing at least $l/(4m)$. This is possible by successively removing intervals of radius $l/(4m)$, since $m$ such intervals remove at most $l/2$. Theorem 15.1 yields $\varepsilon\ge c T^{m+3}l^m$. The uniform probability equals $2l$, giving the claimed upper bound and zero probability at $\varepsilon=0$.

For the lower bound use the strictly interior five-vertex charts of §13.3. In free mass the complete matching base allows nearby $(C,X^\top X,X^\top DX)$ and therefore $(U_1,U_2,U_3)$ by the construction there with positive masses and strict signs. The inverse-form root is simple since its derivative $-2/\beta^2+2/f^2$ is negative, and the hidden ground vector has a nonzero normal component to the two coupling columns. At fixed mass the positive definite Gram of $[X,g]$ allows nearby $C,X^\top X$ at fixed $g^\top g=M-2$, giving $(U_1,U_2)$ with strictly positive conductances. In each case the triangular moment-to-coefficient map with $W_3=C^2/12$ and the invertible Sylvester maps provides smooth physical coefficient coordinates $p=(W_3,\ldots,W_{m+2})$ in a neighborhood of the target tuple $p_0$.

Let $F_p(t)=W_p(t)/t^3$ with analytic extension at zero. At $b=0$ the map

$$
p\longmapsto\left(\frac{F_p^{(j)}(b)}{j!}\right)_{j=0}^{m-1}
$$

is the identity in those coordinates. The parameterized implicit function theorem gives one smooth physical choice $p(b)$ for $b$ in a neighborhood of zero, with $p(0)=p_0$, such that these jets agree exactly with the target jets at $b$. Shrinking the parameter neighborhood gives a compact chart with a uniform bound on the $m$-th time derivative of $F_p-F_*$. Taking $b=a_0T$ and using Taylor's theorem gives, simultaneously for all $a,a_0\in I$ and sufficiently small $T$,

$$
\|W_{p(a_0T)}(aT)-W_*(aT)\|_{\rm op}
\le C T^{m+3}|a-a_0|^m.
$$

These are actual complete five-vertex networks, with the required total mass in the calibrated class. Theorem 15.1 at $a_0=\cdots=a_m$ makes the first unmatched normalized derivative of order $m$ nonzero. The Gramian difference itself has contact of exactly that order by multiplication by $a^3T^3$. Taking $a_0=3/4$ gives a sublevel interval of length bounded below by a constant times $\min\{1,(\varepsilon/T^{m+3})^{1/m}\}$, proving attainment of the lower scale even at arbitrarily small positive $\varepsilon$ for fixed sufficiently small $T$. More generally the confluent separation shows that the common zeros of the full matrix difference in $I$, counted with common multiplicity, number at most $m$.

### 15.5 Exact minimax risk for arbitrary common laws

**Theorem 15.3.** In the same one-horizon experiment let $\mu$ be any probability law on $I$, common to the two hypotheses and allowed to depend on $T$ and $\delta\ge0$. Observe both $a\sim\mu$ and the full symmetric matrix $Y=W_S(aT)+e(a)$, with measurable symmetric error $e$ satisfying $\|e(a)\|_{\rm op}\le\delta$ at every horizon. The target is the null hypothesis. Each hypothesis may use its own measurable error function, and the alternative and error functions may depend on $\mu,T,\delta$. The alternative is fixed before the draw, while its error function may respond to the realized horizon. For a possibly randomized test $\phi(a,Y)\in[0,1]$ giving the conditional probability of rejecting the target, define the sum of the two worst-case errors by

$$
\mathcal R_\mu(\phi)=
\sup_{e_*}\mathbb E_\mu\phi(a,W_*(aT)+e_*(a))
+\sup_{S,e_S}\mathbb E_\mu\big[1-\phi(a,W_S(aT)+e_S(a))\big].
$$

For each such common law and every $T>0,\delta\ge0$ the exact minimax identity is

$$
\inf_\phi\mathcal R_\mu(\phi)
=\sup_S\mu\{a\in I:\|W_S(aT)-W_*(aT)\|_{\rm op}\le2\delta\}.
$$

In particular for all sufficiently small $T>0$ and all $\delta\ge0$,

$$
\inf_\mu\inf_\phi\mathcal R_\mu(\phi)\asymp
\begin{cases}
\min\{1,(\delta/T^6)^{1/3}\},&\text{free total mass},\\
\min\{1,(\delta/T^5)^{1/2}\},&\text{total mass }M .
\end{cases}
$$

Uniform sampling with the target-feasibility threshold test attains the optimal order, with type I error zero. The same orders hold within a factor of two for risk defined as the maximum of the two worst-case errors.

To prove the identity, fix an alternative $S$ and let $D_S$ be the closed overlap set where the matrix distance is at most $2\delta$. On $D_S$ choose the midpoint of the two exact matrices as the common observation, and on its complement return the respective exact matrices. These two measurable error functions satisfy the pointwise bounds. At each common observation the conditional rejection probability under the target plus the conditional acceptance probability under the alternative is one, even when the test uses private randomization. Integration under the common law gives risk at least $\mu(D_S)$ on taking the separate worst cases. Taking the supremum over $S$ gives the lower bound, whether or not that supremum has a maximizer. Conversely accept the target exactly when $\|Y-W_*(aT)\|_{\rm op}\le\delta$. Its type I error is zero and type II error is possible only on $D_S$ by the triangle inequality. The midpoint choice attains $\mu(D_S)$ for each $S$, proving equality and giving an actual minimizing test for each law.

For any law and $\delta>0$ take the uniform physical contact bound of §15.4 and set

$$
h=\min\left\{\frac14,
 \left(\frac{2\delta}{CT^{m+3}}\right)^{1/m}\right\}.
$$

Partition $I$ into $N=\lceil 1/(4h)\rceil$ disjoint Borel intervals of length at most $2h$, assigning each boundary point once. Some interval has mass at least $1/N\ge2h$. Choose its midpoint $a_0$ and the corresponding physical contact network before drawing $a$. On the entire chosen interval its distance from the target is at most $2\delta$. The exact identity gives risk at least $2h$. This includes atomic and mixed laws and all laws depending on $T,\delta$. Theorem 15.2 at $\varepsilon=2\delta$ gives the matching upper order for the uniform law, including zero noise. For maximum risk, each test's maximum of the two worst-case errors lies between half their sum and their sum.

The confluent separation, exact physical contact, sublevel estimates and common-law minimax statements have independent ordinary mathematical review, including exact rational checks of the target's Hankel and calibrated Gram ranks and the determinant of §14.3. The merged Lean declaration `D5.S3.Combinatorics.SpectralGraph.TwoPortHeatRealization.exact_order_gap` establishes the exact order gap and obstruction to matching through $U_4$ used in the free-mass bounded limit. The fixed-mass argument above invokes the ordinary exact obstruction of §13.2. The confluent analytic and statistical results have ordinary mathematical proof status. Optimal multiplicative constants and limiting rescaled residual shapes remain open here. Research priority remains unverified. [Merged PR #33943](https://github.com/the-omega-institute/trureturing/pull/33943) · [Lean at merge cafdf6e69893f0728a0890878db457a8abe70d84](https://github.com/the-omega-institute/trureturing/blob/cafdf6e69893f0728a0890878db457a8abe70d84/D5/S3/Combinatorics/SpectralGraph/TwoPortHeatRealization.lean)

### 15.6 Sharp minimax risk with several randomized horizons

**定理 15.3（多时域随机观测的尖锐极小极大风险）。** Keep the rational six-vertex target $S_*$ of §13.1 and the actual full zero-net-current Gramian of §2. The alternative class $\mathcal S_m$ consists of the physical networks of Theorem 14.1 with at most five vertices, the same two labeled unit-mass ports, arbitrary positive hidden masses and nonnegative conductances, including disconnected networks. Set $m=3$ with free total mass and $m=2$ with total mass fixed at the target value $M=92879135005/30751504002$. The rates and conductances may be unbounded.

In an experiment with at most $n$ queries, a measurable policy $\pi$ chooses each normalized horizon $a_i\in I=[1/2,1]$ using private randomness and the past queries and readings. It observes the full symmetric matrix $Y_i=W_S(a_iT)+e_i$ at time $a_iT$. The symmetric errors are measurable, may depend on the hypothesis, current horizon and past transcript, and satisfy $\|e_i\|_{\rm op}\le\delta$ at every query. The same network is used for all queries. The alternative may depend on $T,\delta$ and the policy and test, and is chosen before the private seed is drawn. With $\phi$ a measurable, possibly randomized decision, define

$$
\mathfrak R_{n,m}(T,\delta)=\inf_{\pi,\phi}
\left(
\sup_{e_*}\Pr_{S_*,e_*}^{\pi,\phi}(\mathrm{reject})
+\sup_{S\in\mathcal S_m,e_S}\Pr_{S,e_S}^{\pi,\phi}(\mathrm{accept})
\right).
$$

For $1\le n\le m$ let

$$
E_{m,n}
=\min_{\substack{k_1,\ldots,k_n\in\mathbb Z_{\ge1}\\ \sum_j k_j=m}}
\sum_{j=1}^n \frac1{k_j}.
$$

There exist $c,C,T_0>0$, depending only on the target and mass class, such that for every $0<T<T_0$, every $\delta>0$ and $1\le n\le m$,

$$
c\,\min\{1,(\delta/T^{m+3})^{E_{m,n}}\}
\ \le\ \mathfrak R_{n,m}(T,\delta)\
\le\ C\,\min\{1,(\delta/T^{m+3})^{E_{m,n}}\}.
$$

The free-mass exponents at $n=1,2,3$ are $1/3,3/2,3$ on the scale $T^6$. The fixed-mass exponents at $n=1,2$ are $1/2,2$ on the scale $T^5$. Independent uniform draws in separated subintervals attain the upper orders with zero type I error. For $n\ge m+1$, $m+1$ fixed distinct horizons give zero risk whenever $0<T<T_0$ and $0\le\delta<c_0 T^{m+3}$ for a constant $c_0>0$.

**Stratified upper bound.** Fix $n$ closed subintervals $I_j$ of $I$ with positive lengths and fixed positive gaps, and draw $a_j$ independently and uniformly in $I_j$. Accept exactly when $\|Y_j-W_*(a_jT)\|_{\rm op}\le\delta$ for every $j$. This always accepts the target. For a fixed alternative $S$, let $E_j=\{a\in I_j:\|W_S(aT)-W_*(aT)\|_{\rm op}\le2\delta\}$ and let $L_j$ be its Lebesgue length. Acceptance implies $a_j\in E_j$ for every $j$, even for errors depending on the past. Its probability is at most $\prod_j L_j/|I_j|$, which is zero if any $L_j=0$.

Assume all $L_j>0$, put $B=m+1-n$, and set $\eta=A\delta/T^{m+3}$ for a constant $A\ge1$ to be chosen. When $\eta\ge1$ the risk bound by one gives the upper inequality upon enlarging $C$. For $0<\eta<1$, let $p_j$ be the largest integer in $[0,B]$ with $L_j^{p_j}>\eta$. If $\sum_j p_j\ge B$, choose integers $0\le t_j\le p_j$ with $\sum_j t_j=B$. Select $t_j+1$ points of $E_j$ separated by at least $L_j/(4m)$ by deleting an interval of radius $L_j/(4m)$ at each selection. At most $m$ deletions remove at most half the length of $E_j$. The sorted union has $m+1$ distinct nodes. At each such node $\|R(a)\|_{\rm op}\le16\delta/T^3$ in the notation of Theorem 15.1. In the explicit formula for any prefix divided difference, the denominator of the term for a node in $I_j$ contains at most $t_j$ factors from $I_j$. Each such factor in absolute value is at least $L_j/(4m)$. All other factors are bounded below by the fixed gaps. Since $L_j\le1$, the absolute denominator is at least $c_1L_j^{t_j}>c_1\eta$ with a uniform $c_1>0$. Every prefix divided difference then has norm at most $C_1\delta/(T^3\eta)=(C_1/A)T^m$, contradicting Theorem 15.1 for sufficiently large $A$.

It follows that $\sum_j p_j<B$, so every $p_j<B$ and $L_j^{p_j+1}\le\eta$. With $k_j=p_j+1$ we have $\sum_j k_j\le m$. Increasing some multiplicities to reach a sum of $m$ can only decrease the sum of reciprocals, hence $\sum_j1/k_j\ge E_{m,n}$. Thus $\prod_j L_j\le\eta^{E_{m,n}}$, proving the upper bound. The minimizing multiplicities differ by at most one. If $v\ge u+2$, replacing $u,v$ by $u+1,v-1$ strictly lowers the reciprocal sum, since $1/(v(v-1))<1/(u(u+1))$. For $m=3$ this gives $(3),(2,1),(1,1,1)$ up to permutation, and for $m=2$ it gives $(2),(1,1)$. At zero noise each fixed competitor's sublevel sets have length zero by §15.4. With $m+1$ fixed distinct nodes, the second inequality of Theorem 15.1 guarantees a gap greater than $2\delta$ at some node for every alternative when $\delta<c_0T^{m+3}$. The same acceptance test then has zero error.

**Uniform physical Hermite interpolation.** Fix $b_1,\ldots,b_n\in I$ and positive integers $k_j$ summing to $m$. Use the smooth physical coefficient charts of §15.4, with $p=(W_3,\ldots,W_{m+2})$ in a closed ball about the target coefficient tuple $p_0$ contained in the chart. They give complete five-vertex networks with positive hidden masses and conductances. The fixed-mass chart keeps the hidden squared ground-vector norm at $M-2$. Put $F_p(t)=W_p(t)/t^3$ with its analytic extension at zero, and use $F_*$ for the target. Sort the multiset of physical nodes $Tb_j$ with multiplicities $k_j$ as $s_1,\ldots,s_m$, adding multiplicities when centers coincide. The Newton data of a matrix function $F$ are

$$
\mathcal N(F)=(F[s_1],F[s_1,s_2],\ldots,F[s_1,\ldots,s_m]).
$$

For $0\le r<m$, the order-$r$ divided difference differs from $F_p^{(r)}(0)/r!$ by $O(T)$ uniformly on the ball. This follows entrywise from the Hermite mean-value formula and the uniform bounds for time derivatives on the compact chart. Applying the same estimate to the first parameter derivatives gives the $C^1$ bound $\mathcal N(F_p)=p+O_{C^1}(T)$. Likewise $\mathcal N(F_*)=p_0+O(T)$. For small $T$ the map $p\mapsto\mathcal N(F_*)-(\mathcal N(F_p)-p)$ maps the ball into itself and has Lipschitz constant at most $1/2$, uniformly over the node multiset. Its fixed point gives a physical $S$ with exactly matching Hermite jets at all the centers.

For this interpolant there are uniform constants $c_2,C_2>0$ such that at every $a\in I$,

$$
c_2 T^{m+3}\prod_{j=1}^n|a-b_j|^{k_j}
\ \le\ \|W_S(aT)-W_*(aT)\|_{\rm op}\
\le\ C_2 T^{m+3}\prod_{j=1}^n|a-b_j|^{k_j}.
$$

For the upper estimate, take a unit vector $u$, put $g(s)=u^\top(F_p-F_*)(s)u$ and let $\omega(s)=\prod_j(s-Tb_j)^{k_j}$. At $t=aT$ off the centers, $g(s)-g(t)\omega(s)/\omega(t)$ has $m+1$ zeros counting multiplicity. Repeated Rolle gives $|g(t)|\le\sup_{[0,T]}|g^{(m)}|\,|\omega(t)|/m!$. The derivative bound is uniform over the ball and the unit vectors. Take the supremum of $|g(t)|$ over $u$ and multiply by $t^3$. At a center both sides vanish.

For the reverse estimate at $a$ off the centers, append $a$ to the normalized center multiset and sort the $m+1$ nodes. The degree-at-most-$m$ Hermite interpolating polynomial of the matrix residual $R$ on these nodes has the form $D\prod_j(s-b_j)^{k_j}$ for a constant symmetric matrix $D$, because the center jets vanish. Its prefix divided differences coincide with those of $R$. The monic scalar product has uniformly bounded divided differences of orders $0,\ldots,m$ on $I$ by the bounds on its derivatives and the Hermite mean-value formula. Thus Theorem 15.1 implies $\|D\|_{\rm op}\ge c_3T^m$. Evaluating at $a$ and multiplying by $a^3T^3$, with $a^3\ge1/8$, proves the reverse estimate. Both constants are uniform through coalescence.

**Adaptive lower bound.** Fix any policy and decision, padding early stopping with ignored queries to reach $n$. Write $\mu$ for the law of $(a_1,\ldots,a_n)$ on the exact target transcript, using the policy's private seed. Take a minimizing tuple $(k_1,\ldots,k_n)$ and set

$$
h_j=\min\left\{\frac14,\left(\frac{\delta}{C_2 T^{m+3}}\right)^{1/k_j}\right\}.
$$

Partition coordinate $j$ into $N_j=\lceil 1/(4h_j)\rceil$ Borel intervals of length at most $2h_j$, assigning each boundary point once. The product partition has at most $\prod_j (2h_j)^{-1}$ cells since $h_j\le1/4$. One cell has $\mu$-mass at least $\prod_j 2h_j$, with no restriction on atoms or dependence. Choose its coordinate midpoints as the centers $b_j$ and use the interpolating network just constructed. For every $a$ in coordinate interval $j$, the product estimate gives a gap at most $C_2 T^{m+3}h_j^{k_j}\le\delta$, since all other center distances are at most one.

Under the target return exact readings. Under the chosen alternative return $W_*(aT)$ on the closed set where the gap is at most $\delta$, and return $W_S(aT)$ elsewhere. This Borel error rule uses only the current horizon and satisfies the pointwise budget. Couple all query and decision randomness across the experiments by using the same seed. For every seed whose exact-target tuple belongs to the cell, the first query receives the same answer under both hypotheses. Inductively identical histories force the same next query and that query also lies in its cell interval, so the entire transcript and decision agree. On this event the two error indicators sum to one. Taking the two separate worst cases gives risk at least $\mu(\mathrm{cell})$. The single interpolant was fixed using $\mu,T,\delta$ before the seed was drawn. The bound survives the infimum over policies because $\prod_j h_j$ is bounded below by a constant times $\min\{1,(\delta/T^{m+3})^{E_{m,n}}\}$. In fact for $\delta\ge C_2 T^{m+3}$ the one-center interpolant has gap at most $2\delta$ on all of $I$. Midpoint replies under both hypotheses then give identical transcripts for every seed and force sum risk at least one, which a constant decision attains.

The multihorizon risk and the two-sided Hermite estimate have independent ordinary mathematical review, including exact rational checks of the two physical chart base points. The merged Lean declaration cited in §15.5 proves the exact order gap and the free-mass obstruction to matching $U_0,\ldots,U_4$. The calibrated obstruction used in §15.3, the uniform physical confluent separation, the interpolation estimates and the minimax conclusions here have ordinary mathematical proof status.

## 追加锚（本行以下为增补区）

## 16. The sharp fixed-mass three-horizon constant

Use the six-vertex target $S_*$ of §13.1 and the full zero-net-current Gramian $W$ of §2. The alternatives $\mathcal S$ are physical networks on at most five vertices with the same two labeled unit-mass ports, arbitrary positive hidden masses subject to total mass $M=92879135005/30751504002$, and nonnegative conductances. This includes disconnected networks and allows unknown normalized generators with no common bound on their rates. Write $z$ for the vector of positive square roots of the masses, $E$ for the port insertion, and $U_j=E^\top S^j E$. Put $(C,V,U_*)=(U_{1,*},U_{2,*},U_{3,*})$, $\mathcal L_C(Y)=CY+YC$, and $\Phi(U)=\mathcal L_C(U-U_*)/80$. All matrix distances use the operator norm.

The merged fixed-mass theorem proves that any physical realization of this target's total mass and calibrated moments $U_1=C$, $U_2=V$, $U_3=U_*$ has at least six vertices. Thus the five-vertex moment fiber through $U_2$ excludes $U_*$ as a third moment. Independently, the merged polynomial theorem gives uniform coefficient recovery from the nonconstant Newton coefficients of $a^r\sum_{j=0}^{m-1}v_j a^j$ on a compact positive node interval, including repeated nodes. Its case $r=3$, $m=2$ controls the $a^3,a^4$ coefficients after the analytic extraction of the slow part. [Fixed-mass PR #33969](https://github.com/the-omega-institute/trureturing/pull/33969) · [Pinned moment obstruction](https://github.com/the-omega-institute/trureturing/blob/ec54f23d4a0af403b5df15cf2afa8fd0dbf50d1b/D5/S3/Combinatorics/SpectralGraph/TwoPortHeatRealization.lean#L752) · [Polynomial recovery PR #33992](https://github.com/the-omega-institute/trureturing/pull/33992) · [Pinned polynomial recovery](https://github.com/the-omega-institute/trureturing/blob/c77c578d29c78a29f768993a501a15e1014002cf/D5/S3/Analytic/Interpolation/ConfluentPositiveSampling.lean#L388)

**定理 16.1（Sharp fixed-mass leading constant）。** The minimum

$$
\mu=\min_{\substack{S\in\mathcal S\\ U_1=C,\ U_2=V}}\|\Phi(U_3)\|_{\rm op}
$$

is attained and satisfies $1/1562500<\mu<0.030574$. For every fixed triple of distinct points $a_1,a_2,a_3\in I=[1/2,1]$, put $\ell_i=1/(a_i^3\prod_{j\ne i}(a_i-a_j))$. Then

$$
\lim_{T\downarrow0} T^{-5}\inf_{S\in\mathcal S}\max_{1\le i\le3}
  \|W_S(a_iT)-W_*(a_iT)\|_{\rm op}
=\frac{\mu}{\sum_i|\ell_i|}.
$$

Every sequence with $T\downarrow0$ and bounded $T^{-5}$ residuals at the triple has a subsequence of scaled residual functions converging uniformly on $I$. The possible profiles are exactly

$$
a^3A+a^4D+a^5\Phi(U)+s e_i e_i^\top,\qquad A,D\in\operatorname{Sym}_2.
$$

The bounded-rate profiles have $s=0$ and $U=U_3$ from the moment fiber defining $\mu$. The single-fast-rate profiles have $s\ge0$ and $U$ equal to the third effective moment of a physical four-vertex generator of total mass $M$. Its port masses are $1/b$ at port $i$ and $1$ at the other port. The effective insertion is $\sqrt b\,e_i$ at the mass-$1/b$ port and the standard coordinate vector at the other port. The first and second effective moments are $C,V$, and

$$
I_2-CV^{-1}C-M^{-1}\mathbf 1\mathbf 1^\top
=\begin{pmatrix}d&o\\o&d\end{pmatrix},\qquad b=1-d+o^2/d.
$$

Each profile, including those at zero conductances and at $s=0$ in the fast branch, is recovered uniformly by a physical family defined for all sufficiently small $T>0$.

Let

$$
k=\max_{a\in I}\frac{a^3(a-1/2)(1-a)}{1+a^3(15-14a)}.
$$

The unique optimal ordered triple is $(1/2,a_{\rm mid},1)$, where $a_{\rm mid}$ is the unique maximizer in this formula. In the adaptive experiment of §15.6 let $R_n^{\rm sum}$ and $R_n^{\rm max}$ be the infima over policies and tests of the sum and maximum of the two separate worst-case errors, respectively. For each $0<\varepsilon<k\mu/2$ there is $T_0>0$ such that for all $0<T<T_0$ and all $n\ge3$,

$$
\begin{aligned}
0\le\delta\le(k\mu/2-\varepsilon)T^5
   &\ \Longrightarrow\ (R_n^{\rm sum},R_n^{\rm max})=(0,0),\\
\delta\ge(k\mu/2+\varepsilon)T^5
   &\ \Longrightarrow\ (R_n^{\rm sum},R_n^{\rm max})=(1,1/2).
\end{aligned}
$$

The alternative in the second implication can be fixed before the private seed and works for every query path in $I$, including adaptive stopping.

**Proof.** Order the three nodes and suppose the scaled residuals are bounded there. For a mode of rate $\lambda$ put $x=T\lambda$, $A_\lambda=vv^\top$ with $v$ its port projection, and $w_\lambda=\operatorname{tr}A_\lambda$. Use an orthonormal eigenbasis, counting modes with multiplicity. With $G(a)=W_S(aT)/T^3$ and $Q(a)=G(a)/a^3$, §15.2 gives

$$
H(a)=\sum_\lambda\lambda A_\lambda\int_0^1 u e^{-axu}\,du,\qquad
G'(a)=a^2H(a)^2,\qquad Q(a)=\int_0^1 u^2 H(au)^2\,du .
$$

The observations give $(\operatorname{tr} Q)[a_1,a_2,a_3]=O(T^2)$ by the target expansion. Bounded $G(a_1)$ and the uniformly positive definite first increment $G[a_1,a_2]$ give $\kappa I_2\preceq H(1)\preceq B I_2$ as in §15.2. The trace of every product of two positive semidefinite matrices is nonnegative. The trace product rule and the mean-value formula for the second difference give $\operatorname{tr}H''(1)=O(T^2)$. On $x\le1$ the integral for $H''(1)$ gives $\sum_{x\le1}\lambda^3w_\lambda=O(1)$. On $x>1$, restricting its inner integration variable to $[0,1/x]$ gives $\sum_{x>1}\lambda w_\lambda/x^2=O(T^2)$. The $x>1$ part of $H$ is thus $O(T^2)$ uniformly on $I$. There is also the per-mode bound

$$
\frac{w_\lambda^2}{T^3\lambda}=O(T^2)\qquad(x>1).
$$

Indeed at the mean-value point $\xi\in I$, $(\operatorname{tr} Q)''(\xi)$ is the integral of $u^4(\operatorname{tr} H^2)''(\xi u)$. Keep the single mode's nonnegative self-product and restrict to $u\le1/x$. Differentiating the double integral over the two inner variables in $[0,1]$ bounds the second derivative of the squared scalar multiplier below by a positive constant times $\lambda^2x^2$ on this range. Integrating in $u$ gives the estimate since $\operatorname{tr}(A_\lambda^2)=w_\lambda^2$.

Write $U_j^{\rm slow}$ for the moments restricted to $T\lambda\le1$. On $I$, $H=U_1^{\rm slow}/2-aT U_2^{\rm slow}/3+O(T^2)$ by the third slow moment bound. The first two slow moments are bounded since $\sum_\lambda w_\lambda=2$. Integrating $G'$ between observation nodes gives increment data with $O(T^2)$ remainder for the $a^3$ and $a^4$ coefficients $(U_1^{\rm slow})^2/12$ and $-T\mathcal L_{U_1^{\rm slow}}(U_2^{\rm slow})/24$. A combination of $a^3,a^4$ taking the same value at three distinct positive points has two distinct positive derivative zeros, forcing both coefficients to vanish. Thus the two increments recover these coefficients up to $O(T^2)$. The positive square root and the inverse Sylvester map are locally bounded in derivative at the target since $C\succ0$. Consequently

$$
U_1^{\rm slow}=C+O(T^2),\qquad U_2^{\rm slow}=V+O(T).
$$

Pass to a subsequence of fixed vertex count with convergent eigenvectors and ground vectors, and let every rate converge or diverge to infinity. A diverging rate contributes $o(1)$ to the first two slow moments by the third-moment bound whenever it lies in the slow sum. Let $P$ be the limit projection onto finite rates, $L$ the limiting finite-rate generator extended by zero on the orthogonal complement, $B_0=PE$, and $z$ the limiting ground vector. Since positive-rate modes are orthogonal to the ground, $Pz=z$. The recovered moments give $B_0^\top LB_0=C$, $B_0^\top L^2B_0=V$, $Lz=0$, $B_0^\top z=\mathbf 1$, and $\|z\|^2=M$. The rank of the Gram of $[B_0,LB_0,z]$ is three plus the rank of

$$
B_0^\top B_0-CV^{-1}C-M^{-1}\mathbf 1\mathbf 1^\top .
$$

If all escaping modes have vanishing limiting port weight then $B_0^\top B_0=I_2$ and this Gram has rank five by $d>|o|>0$, verified below. Hence an escape must have nonzero limiting port weight. For physical generators, $e^{-tS}$ is entrywise nonnegative by shifting $-S$ by a scalar to an entrywise nonnegative matrix before exponentiating. Taking times tending to zero that suppress all divergent rates shows $P$ is entrywise nonnegative. Each nonzero support block of a symmetric nonnegative projection has rank one by Perron–Frobenius on its irreducible blocks. Since $C\succ0$, the projected ports are nonzero and in different blocks. Thus $B_0^\top B_0$ is diagonal and the Schur complement has nonzero off-diagonal $o$. Rank is at least four, so escape requires five original vertices and exactly one divergent mode.

In the escape case $P=I-uu^\top$ for a unit vector $u$. The off-diagonal signs of $P$ imply that $u$ has at most two nonzero entries, of opposite signs if there are two. Support on one port alone would give a zero projected port and support on both ports would give collinear projections. Its visible support must therefore consist of one port and one hidden vertex. Take the port order with $B_0^\top B_0=\operatorname{diag}(b,1)$. The rank-one Schur complement gives $b=1-d+o^2/d$. In the basis of nonnegative unit block vectors of $P$, the compressed finite-rate operator $\bar S$ is physical with the stated effective insertion. For its off-diagonal signs, take the limit of $e^{-tS}$ at fixed $t>0$ and compress it by those nonnegative block vectors. The resulting $e^{-t\bar S}$ is entrywise nonnegative, so differentiating at zero gives the signs. The compressed ground has port entries $1/\sqrt b,1$. A zero coordinate of the nonnegative ground would force zero couplings to all positive ground coordinates by the ground equation and the off-diagonal signs. At that coordinate the columns of $[B_0,LB_0,z]$ would all vanish, contradicting rank four. The same argument with rank five in the bounded-rate case gives a physical five-vertex limit.

The single escaping weight $A_f$ has limiting trace $1-b>0$, so $T\lambda_f>1$ eventually by the third slow moment bound. The per-mode estimate then implies $\lambda_f\gtrsim T^{-5}$. Its self-product in $G$ is $A_f^2/(2T^3\lambda_f)$ up to $O(T^6)$ uniformly on $I$. In detail, with $j(x)=1-(1+x)e^{-x}$ the contribution is $A_f^2/(T^3\lambda_f)$ times $\int_0^{aT\lambda_f}j(x)^2\,dx/x^2$. Integration by parts with $j'(x)=xe^{-x}$ gives $1/2$ for the integral to infinity. The omitted tail is bounded by $1/(aT\lambda_f)$. The integrated mixed terms in $G$ are $O(T^3)$ since $a^2\|H_f(a)\|\le w_f/(T^2\lambda_f)$ and the finite-rate part of $H$ is bounded down to zero. Thus after division by $T^2$ the fast self-product has a subsequential limit $s e_i e_i^\top$ with $s\ge0$. The finite-rate part of $G$ has coefficients of $a^3,Ta^4,T^2a^5$ given by

$$
\frac{U_1^2}{12},\qquad -\frac{\mathcal L_{U_1}(U_2)}{24},
\qquad \frac{\mathcal L_{U_1}(U_3)}{80}+\frac{U_2^2}{45},
$$

using just the finite-rate moments in this display. The remainder is $O(T^3)$ uniformly on $I$. The first two scaled coefficient differences are bounded by the slow-moment estimates, since the sole divergent rate eventually has $T\lambda_f>1$. Subsequence limits of those differences give $A,D$. The third coefficient difference tends to $\Phi(U)$.

For recovery of an arbitrary profile prescribe

$$
C_T=(C^2+12T^2 A)^{1/2},\qquad
V_T=\mathcal L_{C_T}^{-1}\big(\mathcal L_C(V)-24TD\big).
$$

They give exactly the desired first two coefficient differences. In a bounded physical realization let $X=-S_{\rm hidden,port}\ge0$ and let $g$ be the hidden ground vector. The perturbed Gram of $Z=[X,g]$ is positive definite for small $T$ and has blocks $V_T-C_T^2$, $C_T\mathbf 1$, $M-2$. Start at the base $Z$, rotate the hidden rows, and multiply on the right by the old Gram inverse square root times the new Gram square root. For the rotation choose a row $r$ with both entries of $X$ positive, which exists since the two columns have positive inner product. Use $\exp(\sqrt T K)$ where $K_{jr}=1$, $K_{rj}=-1$ for $j\ne r$ and all other entries vanish. Each zero in $X$ gains a positive term of order $\sqrt T$, which survives the $O(T)$ Gram perturbation. The ground stays positive. Use port conductance $-(C_T)_{12}>0$, keep the hidden edge conductances including zeros, and set the hidden diagonal by $D_{\rm hid}g=X\mathbf1$. This gives a physical generator tending to the base.

At an effective fast realization, with port one merged, choose $b_T$ by the same rank-one Schur complement. For $K_T^0=I_2-C_T V_T^{-1}C_T-M^{-1}\mathbf1\mathbf1^\top$ take $b_T=1-(K_T^0)_{11}+(K_T^0)_{12}^2/(K_T^0)_{22}$ and set $G_T^0=\operatorname{diag}(b_T,1)$. The hidden coupling columns scaled by the effective insertion have Gram $F_T=V_T-C_T(G_T^0)^{-1}C_T$ and their inner products with the hidden ground are $l_T=C_T(G_T^0)^{-1}\mathbf 1$. Eliminating the port block $G_T^0$ in the rank-four Gram of the effective frame gives

$$
M-\mathbf1^\top(G_T^0)^{-1}\mathbf1=l_T^\top F_T^{-1}l_T.
$$

Indeed the remaining Gram after eliminating $G_T^0$ has rank two and upper-left block $F_T$ of rank two. At the base, $F_{11}\in(1.59,1.60)$, $F_{22}\in(1.90,1.91)$, $F_{12}\in(1.20,1.21)$ and $\det F\in(1.58,1.59)$ by the rational data below. Use the same rotation and Gram perturbation on the two hidden coupling columns to obtain an invertible positive factor $X_T$ of $F_T$. Then $g_T=X_TF_T^{-1}l_T$ approaches the positive base ground. The effective port block is $(G_T^0)^{-1/2}C_T(G_T^0)^{-1/2}$ and the unscaled couplings are $X_T(G_T^0)^{-1/2}$. Keep the hidden conductances and set the hidden diagonal by $D_{\rm hid}g_T=X_T(G_T^0)^{-1}\mathbf1$.

An effective base for this construction exists. Write $l=(l_1,l_2)^\top$ at $T=0$. Take the rows of $X$ to be $(\sqrt{F_{11}-F_{12}^2/F_{22}},0)$ and $(F_{12}/\sqrt{F_{22}},\sqrt{F_{22}})$. The solution of $X^\top g=l$ has positive second coordinate because $l_2>0$, and positive first coordinate since $l_1-F_{12}l_2/F_{22}>0$ by $1.21<l_1<1.22$ and $0.90<l_2<0.91$. The rank identity gives the required mass, and the hidden conductance can be zero.

Split the mass-$1/b_T$ port into a unit port and a hidden vertex of mass $1/b_T-1$. The isometric insertion $J$ of the effective coordinates has column $(\sqrt{b_T},\sqrt{1-b_T})^\top$ on that pair. Let $u=(\sqrt{1-b_T},-\sqrt{b_T})^\top$ on the pair, zero elsewhere. If $\bar S_T$ is the effective generator just constructed, take

$$
S_T=J\bar S_TJ^\top+\lambda_f uu^\top,\qquad
\lambda_f=\frac{(1-b_T)^2}{2(s+T)T^5}.
$$

The inter-block signs follow from $\bar S_T$ and the intra-pair sign from the large positive rate. The ground is $J\bar z_T$ with the same total mass and unit original ports. The fast mode has port weight $(1-b_T)e_i e_i^\top$ and produces the scaled plateau $(s+T)e_i e_i^\top$. The finite-rate expansion and the fast estimates give recovery on all of $I$ for every sufficiently small $T$ depending on the profile. Taking $s>0$ at the explicit base exhibits a genuine fast contribution of order $T^5$.

For evaluation at the triple, $\ell(Y)=\sum_i\ell_iY_i$ annihilates the $a^3,a^4$ terms and takes value one on $a^5$. Given $\ell(Y)=Y_0$, the least maximum of the three operator norms is $\|Y_0\|_{\rm op}/\sum_i|\ell_i|$. The triangle inequality gives the lower bound and $Y_i=\operatorname{sgn}(\ell_i)Y_0/\sum_j|\ell_j|$ attains it. The kernel of $\ell$ consists exactly of the available $a^3,a^4$ data. Thus the two branches reduce to minimizing $\|\Phi(U)\|_{\rm op}$ and $\|\Phi(U)+\rho e_i e_i^\top\|_{\rm op}$, respectively, with $\rho=s[a_1,a_2,a_3](a^{-3})\ge0$ by convexity.

For the fast comparison at port one, put $h=(d,-o)^\top$, $\gamma=V^{-1}Ch$, and $v=U_*\gamma-Vh$. The Schur complement kills $h$, so $B_0h-LB_0\gamma-z(\mathbf1^\top h/M)=0$. Applying $B_0^\top L^2$ gives $U\gamma=Vh$. With $w=\mathcal L_C^{-1}(e_1e_1^\top)\gamma$, $n=(-w_2,w_1)^\top$, and $N=\mathcal L_C^{-1}((n\gamma^\top+\gamma n^\top)/2)$, self-adjointness under the trace inner product gives

$$
\langle N,\Phi(U)+\rho e_1e_1^\top\rangle=-n^\top v/80.
$$

Here $N_{11}=n^\top w=0$. For exact rational verification put $q=1001/250000$, $p=125000/123999$, and $\mathcal P(\alpha,\beta)=\frac12\begin{pmatrix}\alpha+\beta&\alpha-\beta\\ \alpha-\beta&\alpha+\beta\end{pmatrix}$. Set $c=(p,p+2)$, $f=(3+2q,1)$ and $j=(4(3+2q)-(1+2q)^2,3)$. Block multiplication from §13.1 gives $C,V,U_*$ by applying $\mathcal P$ to the componentwise pairs $c$, $c^2+f$, $c^3+2cf+j$, respectively. To compute $\mathcal L_C^{-1}(Y)$ divide the entries in the orthonormal sum and difference basis by $c_i+c_j$ and transform back. Substitution gives $0.0924<d<0.0925$, $-0.0072<o<-0.0071$, $0.908<b<0.909$, the stated bounds on $F=V-C\operatorname{diag}(1/b,1)C$, and

$$
26<10^6N_{12}<27,\qquad 12<10^6N_{22}<13,\qquad
185<10^6|n^\top v|<187 .
$$

Since $N_{11}=0$, its trace norm satisfies $10^6\|N\|_*<\sqrt{4(27)^2+13^2}<56$. Operator-norm duality gives a fast lower bound $185/(80\cdot56)>0.04$, valid even for real $\rho$. Port exchange preserves the target moments and gives the same bound for port two.

For the bounded witness take $t=1/8$, $x=\sqrt{2+q-t^2}$, $y=(1+q)/x$, $w_0=\sqrt{2+q-y^2}$ and

$$
X=\begin{pmatrix}x&y\\0&w_0\\t&0\end{pmatrix},
\qquad g(r)=\big(r,(p-yr)/w_0,(p-xr)/t\big)^\top .
$$

Choose $r$ with $\|g(r)\|^2=M-2$ in $(0.6594121,0.6594123)$. Throughout the bracket $g(r)>0$, and the endpoint mass residuals lie in $(1.24624222,1.24624224)10^{-6}$ and $(-1.41666380,-1.41666377)10^{-6}$. Then $X^\top X=V-C^2$ and $X^\top g=C\mathbf1$. Use port edge one and hidden conductances $k_{13}=1/6$, $k_{23}=7/100$, $k_{12}=0$. With hidden coordinate vectors $e_j$ the hidden block is

$$
D_{\rm hid}=\operatorname{diag}\big((X\mathbf1)_j/g_j\big)
 +\sum_{i<j}k_{ij}(e_i/g_i-e_j/g_j)(e_i/g_i-e_j/g_j)^\top.
$$

For interval verification compute $\Phi$ by applying $\mathcal L_C/80$ to $X^\top D_{\rm hid}X-\mathcal P(j_1,j_2)$. Evaluate $X^\top D_{\rm hid}X$ as the sum of each row outer product weighted by its row sum divided by its ground entry, plus the conductance-weighted outer products of the differences of ground-scaled rows. Use rational endpoints for $r$ and interval sums, products and quotients, with square roots enclosed on the $10^{-20}$ grid. For a nonnegative rational endpoint $m/n$ use $\lfloor\sqrt{\lfloor10^{40}m/n\rfloor}\rfloor/10^{20}$ as the lower bound and add $10^{-20}$ for the upper bound. This gives enclosures $(0.0128430883,0.0128432689)$, $(-0.0124237707,-0.0124236332)$ and $(-0.0177301420,-0.0177300068)$ for $\Phi_{11},\Phi_{22},\Phi_{12}$, respectively. The maximum absolute row sum is less than $0.030574$.

For the quantitative lower certificate let $Z=[X,g]$ for any realization in the bounded moment fiber. Its Gram $G_h=Z^\top Z=Z_*^\top Z_*$ is fixed by the first two moments, mass and conservation. It is positive definite, so the hidden dimension is exactly three. The isometry $J_h=Z_*Z^{-1}$ maps into the target hidden space. With $D_0=J_h^\top D_*J_h$, block multiplication and the ground equation give

$$
Z^\top(D_{\rm hid}-D_0)Z=\begin{pmatrix}U_3-U_*&0\\0&0\end{pmatrix}.
$$

Use $\lambda_{\min}(G_h)\ge4\det G_h/(\operatorname{tr}G_h)^2>4/25$ and $C\succeq I_2$ in the inverse formula $\mathcal L_C^{-1}(Y)=\int_0^\infty e^{-tC}Y e^{-tC}\,dt$. These give $\|D_{\rm hid}-D_0\|_{\rm op}\le250\|\Phi(U_3)\|_{\rm op}$. If $\|\Phi(U_3)\|_{\rm op}\le1/1562500$, the difference is at most $\eta=1/6250$. Since $D_*\preceq4I$, $(4+\eta)I-D_{\rm hid}$ is positive semidefinite and entrywise nonnegative by the physical signs. Let $F$ have columns $X$ and $((4+\eta)I-D_{\rm hid})X$, ordered by the first and second columns of $X$, then the second and first columns of the product. Define $F_0$ using $(4I-D_0)X$ in the same order. The target hidden action sends the columns of $X_*$ into the span of $Z_*$, so $F_0^\top F_0=Q_*$, the Gram of the same ordered columns computed with $X_*$ and $(4I-D_*)X_*$. The bounds $\|X\|_{\rm op}<2$, $\|F_0\|_{\rm op}<3$ give $\|F-F_0\|_{\rm op}\le4\eta$ and $\|F^\top F-Q_*\|_{\rm op}\le24\eta+16\eta^2<1/250$. [Pinned target hidden action](https://github.com/the-omega-institute/trureturing/blob/ec54f23d4a0af403b5df15cf2afa8fd0dbf50d1b/D5/S3/Combinatorics/SpectralGraph/TwoPortHeatRealization.lean#L735)

The rational data for this lower certificate are

$$
X_*=\frac1{1000}\begin{pmatrix}1001&1\\1001&1001\\1&1001\\1&1\end{pmatrix},
\quad Y_*=\frac1{1000}\begin{pmatrix}1&1001\\1&1\\1001&1\\1001&1001\end{pmatrix},
\quad g_*=\begin{pmatrix}20875/41333\\124249/247998\\20875/41333\\126251/247998\end{pmatrix}.
$$

Compute $G_h=[X_*,g_*]^\top[X_*,g_*]$ and $Q_*$ using $Y_*Y_*^\top X_*$ for the product columns. Direct rational multiplication gives $25\det G_h>(\operatorname{tr}G_h)^2$, maximum absolute row sum of $X_*^\top X_*$ less than $4$, and $\operatorname{tr} Q_*<9$. With indices modulo four it gives $4-Q_{*,ii}>1/250$, $Q_{*,i,i+1}-1>1/250$, and $1/36-Q_{*,i,i+2}>1/250$. Hence the perturbed Gram has diagonals at most $4$, cycle entries at least $1$ and opposite entries less than $1/36$. A nonnegative factor on three rows violates the four-cycle width inequality. Every cycle edge has a row where its adjacent entries have product at least $1/3$, hence both entries are at least $1/6$ by the diagonal bound. Among four edges two must use the same row, producing an opposite pair of product at least $1/36$, a contradiction. [Pinned rational target](https://github.com/the-omega-institute/trureturing/blob/ec54f23d4a0af403b5df15cf2afa8fd0dbf50d1b/D5/S3/Combinatorics/SpectralGraph/TwoPortHeatRealization.lean#L42) · [Pinned four-cycle width inequality](https://github.com/the-omega-institute/trureturing/blob/ec54f23d4a0af403b5df15cf2afa8fd0dbf50d1b/D5/S3/Combinatorics/SpectralGraph/FourPortHeatRealization.lean#L46)

The bounded witness makes the fiber nonempty. Along a minimizing sequence $U_3$ is bounded by invertibility of $\mathcal L_C$. The fixed Gram bounds $Z$ and $Z^{-1}$. The upper-left block of $Z^\top D_{\rm hid}Z$ is bounded by $U_3$, and its other blocks are $X^\top X\mathbf1$, its transpose, and $\mathbf1^\top C\mathbf1$ by conservation. This bounds $D_{\rm hid}$. The rank-five ground argument gives a physical subsequential limit, so the attained minimum inherits the strict lower certificate. Recovery gives the upper limit for the triple with that minimum. Along any sequence realizing the lower limit, choose alternatives within $o(T^5)$ of the infimum. Their scaled residuals at the triple are bounded, so the outer-limit argument applies. The strict fast comparison and the least-maximum norm formula give the claimed lower limit.

For time design take

$$
P_k(a)=a^3\big((a-1/2)(a-1)+k(15-14a)\big).
$$

The maximizing formula for $k$ gives $P_k(a)\ge-k$ on $I$, and $P_k(1/2)=P_k(1)=k$. With $y=1-a$, the denominator of the ratio after canceling $a^3$ is at least $2+14y$, and $68(1/2-y)y<2+14y$ since $20y-68y^2\le25/17$. Hence $k<1/68$. Now

$$
P_k(a)-k=(a-1/2)(1-a)\big(-a^3+2k(7a^2+3a+1)\big).
$$

The bracket is strictly negative since $2(7a^2+3a+1)/a^3\le68$ on $I$. The derivative of the ratio defining $k$ has the sign of $28a^6-60a^5+31a^4-10a^2+12a-3$. At $a=(t+1/2)/(1+t)$, multiplying that polynomial by $32(1+t)^6$ gives ascending coefficients $(32,256,702,816,288,-128,-64)$. Descartes' rule and opposite endpoint signs give a unique interior maximizer, where $P_k(a_{\rm mid})=-k$. Since the coefficient of $a^5$ in $P_k$ is one, any triple satisfies $1=\ell(P_k)\le k\sum_i|\ell_i|$. Equality requires the three alternation points, and they attain it because the signs of $\ell_i$ in increasing order are $+,-,+$.

Below the threshold use the optimal triple and accept the target exactly when each reading lies in its target noise ball. The distance limit ensures every alternative has a query with distance greater than $2\delta$, giving both errors zero. Above the threshold take an attaining bounded realization for $\mu$ and recover the profile $P_k(a)\Phi(U_3)$ using the free $a^3,a^4$ coefficients. Uniform recovery gives a single physical alternative $S_T$ with distance at most $2\delta$ on all of $I$. Under either hypothesis return the common midpoint at every queried horizon. The responses satisfy the per-query bound and are measurable. Coupling the query and decision seeds gives identical histories, stopping and decisions by induction. The two errors for this pair sum to one, so the separate worst-case errors have sum at least one and maximum at least $1/2$ for every test. A constant decision attains sum one and an independent fair coin attains maximum $1/2$. The same $T_0$ works for all $n\ge3$ because the upper test uses three queries and the midpoint rule works on the entire interval.

The prefactor, physical recovery, quantitative certificates and adaptive threshold have ordinary mathematical proof status. The derivation and independent replay are recorded in the research files two-port-fixed-mass-leading-constant.txt and two-port-fixed-mass-leading-constant-audit.txt. The quantitative bounded-fiber estimate is recorded under the fixed-mass three-horizon frontier in the accompanying research ledger. The exact value of $\mu$, risk at critical equality, and the sharp constants for one or two randomized or adaptive queries remain open.

## 追加锚（本行以下为增补区）

## 17. Sharp local physical moment inversion and Hermite design

### 17.1 Local inversion and deterministic minimax recovery

**Theorem 17.1.** Use a complete five-vertex matching base of §13.3, with two labeled unit-mass ports, and the smooth physical family there described. Put $m=2$ at the fixed total mass $92879135005/30751504002$ and $m=3$ for free mass. Let $U_q=E^\top S^qE$ be the calibrated moments of the mass-normalized generator $S$, where $E$ inserts the ports. The family has open coordinates $p=(b_0,\ldots,b_{m-1})$, with $b_\ell=[t^{\ell+3}]W_p(t)$ for the actual Gramian of §2. Write $p_0$ for the base and $\kappa=\lambda_{\min}(U_1(p_0))=125000/123999$.

For any multiset $1/2\le a_0\le\cdots\le a_m\le1$ define $\mathcal H_{\mathbf a}f=([a_0,\ldots,a_j]f)_{j=1}^m$, with Hermite divided differences at repeats (a derivative of order $j$ at complete coalescence is divided by $j!$). Define the actual observations, their center and the scalar sampling matrix by

$$
Y(p)=\mathcal H_{\mathbf a}(a\mapsto T^{-3}W_p(aT)),\qquad y_0=Y(p_0),\qquad M_{j\ell}=[a_0,\ldots,a_j]a^{\ell+3}.
$$

All blocks are real symmetric $2\times2$ matrices, with Euclidean operator norm and the maximum block norm $\|\cdot\|_\infty$ on tuples. For each fixed $A>0$, all sufficiently small $T>0$ and all node multisets, there is a smooth physical inverse $p(y)$ in this family on a neighborhood of $\|y-y_0\|_\infty\le AT^m$. Set $u_k(y)=U_{k+1}(p(y))$ for $0\le k<m$. Then, with

$$
L_k(\mathbf a)=\frac{(k+3)k!(k+2)}{\kappa}\sum_{j=1}^m |(M^{-1})_{kj}|,
$$

one has $\|T^k D u_k(y_0)\|_{\infty\to\mathrm{op}}=L_k(\mathbf a)+O(T)$ and, for every $0<\varepsilon\le AT^m$,

$$
\sup_{\|y-y_0\|_\infty\le\varepsilon}T^k\|u_k(y)-u_k(y_0)\|_{\mathrm{op}}
=\varepsilon L_k(\mathbf a)+O_A(T\varepsilon).
$$

For any $r\ge\varepsilon>0$ with $r+\varepsilon\le AT^m$, the parameter set is the physical preimage of the closed observation ball of radius $r$ about $y_0$. Given one data tuple $y+\eta$ with $\|\eta\|_\infty\le\varepsilon$, the deterministic minimax risk for loss $T^k\|\widehat U-U_{k+1}\|_{\rm op}$ is $\varepsilon L_k(\mathbf a)+O_A(T\varepsilon)$. All errors are uniform through arbitrary coalescence and for arbitrarily small positive noise. At complete coalescence at $1/2$, the constants in increasing moment order are $(32,72)/\kappa$ and $(78,348,736)/\kappa$, respectively.

**Proof.** Write the physical generator and positive ground vector as

$$
S=\begin{pmatrix}C&-X^\top\\-X&D\end{pmatrix},\qquad z=(1,1,g^\top)^\top,\qquad X^\top g=C\mathbf1,\quad Dg=X\mathbf1.
$$

The masses are $z_i^2$ and the conductances are $-z_iS_{ij}z_j$ for $i\ne j$. Set $B=X^\top X$, $J=X^\top DX$. Block multiplication gives $U_1=C$, $U_2=C^2+B$ and $U_3=C^3+CB+BC+J$. In the fixed-mass construction of §13.2 the three-column Gram of $[X,g]$ is positive definite. Its Schur complement in the $B$ block equals $g^\top g-2\kappa^2/(3+2q)>0$ for the explicit target data. At the complete matching base let this Gram be $Q_0$. For nearby $C,B$ prescribe

$$
Q=\begin{pmatrix}B&C\mathbf1\\\mathbf1^\top C&g_0^\top g_0\end{pmatrix},\qquad [X,g]=[X_0,g_0]Q_0^{-1/2}Q^{1/2}.
$$

The columns remain strictly positive. Prescribe port edge $-C_{12}$, coupling conductances $g_iX_{ij}$ and the base hidden conductances. Conservation determines the diagonals and gives the requested $C,B$ at precisely the fixed mass.

At free mass choose $X=X_0B_0^{-1/2}B^{1/2}$ near the complete matching base. In the orthonormal hidden frame formed by $XB^{-1/2}$ and a smoothly chosen unit normal, write the blocks of $D$ as $V=B^{-1/2}JB^{-1/2}$, $\xi$ and last diagonal $d>0$. Put $\nu=B^{-1/2}C\mathbf1$ and $\omega=V\nu-B^{1/2}\mathbf1$. Conservation in this frame requires the ground coordinates $(\nu,-\xi^\top\nu/d)$ and $\xi\xi^\top\nu/d=\omega$. The ground's normal coordinate is nonzero at the base by §13.3, so $\nu^\top\omega=(\xi^\top\nu)^2/d>0$. Keeping $d$ fixed, choose

$$
\xi=\pm\sqrt d\,\frac{\omega}{\sqrt{\nu^\top\omega}}
$$

with the base sign. This realizes arbitrary nearby $(C,B,J)$, with the prescribed ground equations and strict physical signs by continuity. Both families are smooth, bounded on compact subcharts, and have $C_0=\kappa I+\left(\begin{smallmatrix}1&-1\\-1&1\end{smallmatrix}\right)$. The smallest-eigenvalue projection at the base is $P=\mathbf1\mathbf1^\top/2$.

The actual heat identity of §15.2, now with the full finite generator, gives

$$
T^{-3}W_p(aT)=\int_0^a s^2H_p(s,T)^2\,ds,\qquad H_p(s,T)=E^\top S\left(\int_0^1 v e^{-sTvS}\,dv\right)E.
$$

On a compact subchart every rate satisfies $T\lambda\le1$ for small $T$, so the slow moments of §15.2 coincide with all the above moments. Expanding the exponential and retaining the matrix product order gives

$$
H_p(s,T)=\sum_{i\ge0} c_i(sT)^i U_{i+1},\quad c_i=\frac{(-1)^i}{i!(i+2)},\qquad
b_\ell=\frac1{\ell+3}\sum_{i=0}^{\ell}c_ic_{\ell-i}U_{i+1}U_{\ell-i+1}.
$$

In particular, using $\{C,Z\}=CZ+ZC$,

$$
b_0=U_1^2/12,\qquad b_1=-\{U_1,U_2\}/24,\qquad b_2=\{U_1,U_3\}/80+U_2^2/45.
$$

The triangular map from moments to $b_k$ has diagonal derivative $\alpha_k\mathcal L_{U_1}$, where $\mathcal L_C Z=CZ+ZC$ and $\alpha_k=(-1)^k/(2(k+3)k!(k+2))$. The formula follows from the two endpoint terms for $k>0$ and differentiation of the square for $k=0$. For $C\succ0$ the Sylvester map has eigenbasis multipliers $\lambda_i(C)+\lambda_j(C)>0$. Its inverse norm on symmetric matrices with operator norm is exactly $1/(2\lambda_{\min}(C))$. Indeed, for $Z=\mathcal L_C X$ take a unit eigenvector $v$ of $X$ of eigenvalue with largest absolute value. Then $|v^\top Zv|=2|v^\top Xv|v^\top Cv\ge2\lambda_{\min}(C)\|X\|_{\rm op}$. Equality holds on a smallest-eigenvalue projection. Thus the moment and coefficient charts are locally smoothly equivalent. In the triangular inverse $\Psi_k(p)=U_{k+1}(p)$ only $b_0,\ldots,b_k$ occur and $D_{b_k}\Psi_k=\alpha_k^{-1}\mathcal L_{U_1(p)}^{-1}$.

Each entry of $M$ is polynomial in its prefix nodes by monic polynomial division, including at repeats. If $M\beta=0$, the polynomial $f(a)=\sum_{\ell<m}\beta_\ell a^{\ell+3}$ differs from its value at $a_0$ by a polynomial with $m+1$ roots at the nodes counting multiplicities. Rolle's theorem gives at least $m$ positive roots of $f'$. Since $f'=a^2 h(a)$ with $\deg h\le m-1$, one has $\beta=0$. Compactness yields a common finite bound $K$ on $\|M^{-1}\|_\infty$.

Take a closed convex ball of radius $\rho>0$ about $p_0$ inside the coefficient chart. The extension of $W_p(t)/t^3$ to zero is analytic in time and smooth in the physical parameters, so

$$
W_p(t)/t^3=\sum_{\ell<m}b_\ell t^\ell+t^m Q(p,t),\qquad
Y(p)=MD_Tp+T^mR(p),
$$

where $D_T=\operatorname{diag}(T^\ell)_{0\le\ell<m}$ and $R(p)=\mathcal H_{\mathbf a}(a\mapsto a^{m+3}Q(p,aT))$. The mixed derivatives $\partial_t^j D_pQ$ for $0\le j\le m$ are bounded on this ball times a fixed small time interval by the matrix exponential series and Taylor's formula. For symmetric matrix functions the Hermite mean-value bound

$$
\|[a_0,\ldots,a_j]f\|_{\rm op}\le\sup_{a\in I}\|f^{(j)}(a)\|_{\rm op}/j!,\qquad I=[1/2,1],
$$

follows by applying the scalar bound to every unit-vector quadratic form. The scalar bound uses the degree-at-most-$j$ Hermite interpolant and Rolle's theorem with multiplicities. Apply it to the parameter derivative and integrate along the segment from $p'$ to $p$. This gives $\|R(p)-R(p')\|_\infty\le L\|p-p'\|_\infty$ with $L$ uniform in $T,\mathbf a$.

Use $z'=D_T(p-p_0)$ as the scaled coefficient displacement (independent of the ground vector $z$) and $e=y-y_0$. Then $e=Mz'+N(z')$, where

$$
N(z')=T^m\big(R(p_0+D_T^{-1}z')-R(p_0)\big),\qquad\operatorname{Lip}(N)\le LT.
$$

For $KLT\le1/2$ the map $z'\mapsto M^{-1}(e-N(z'))$ is a contraction on the closed ball of radius $\rho T^{m-1}$ into itself whenever $\|e\|_\infty\le\rho T^{m-1}/(2K)$. It gives an exact physical preimage. The same Lipschitz inequality gives injectivity on the entire scaled chart ball, and the derivative is invertible there. In particular the inverse is smooth on a neighborhood of the stated observation ball for small $T$. For two such observations, writing $\Delta$ for their difference, the contraction equations give

$$
\|\Delta z'\|_\infty\le 2K\|\Delta y\|_\infty,\qquad \Delta z'=M^{-1}\Delta y+O(T\|\Delta y\|_\infty).
$$

Both reconstructions are $O_A(T)$ from $p_0$. Integrating the derivative of $\Psi_k$ on their segment, each lower coefficient $b_\ell$ with $\ell<k$ contributes $O(T^{k-\ell}\|\Delta z'\|_\infty)$ in the scaled norm and the diagonal derivative differs from its base value by $O_A(T)$. Hence

$$
T^k\Delta u_k=\alpha_k^{-1}\mathcal L_{C_0}^{-1}\left(\sum_j(M^{-1})_{kj}\Delta y_j\right)+O_A(T\|\Delta y\|_\infty).
$$

The leading linear operator has norm $L_k(\mathbf a)$. Its upper bound follows by the triangle inequality and the Sylvester norm, and equality follows for the unit tuple $(v_k)_j=\operatorname{sgn}((M^{-1})_{kj})P$, taking sign zero at zero. The inverse produces physical networks with data $y_0+\varepsilon v_k$ and $y_0$. This proves the asserted sharp modulus, and taking a difference quotient at the center proves the derivative norm estimate. Substitution of $M_{j\ell}=\binom{\ell+3}{j}(1/2)^{\ell+3-j}$ gives the coalescence examples.

For minimax recovery, invert the noisy datum and return $\Psi_k(p(y+\eta))$. The last pairwise estimate bounds its worst-case error by $\varepsilon L_k+O_A(T\varepsilon)$. Nonsymmetric additive errors, if allowed, can first be symmetrized, which is nonexpansive in operator norm. For the lower bound the two physical preimages of $y_0\pm\varepsilon v_k$ are in the parameter set and both can return $y_0$. Their scaled moment separation is $2\varepsilon L_k+O_A(T\varepsilon)$, forcing any deterministic estimator to incur at least half that separation. If $0<r<\varepsilon$ with $r+\varepsilon\le AT^m$, the same comparison using $r$ and the constant estimator at $y_0$ give risk $rL_k+O_A(Tr)$.

### 17.2 Exact highest-row design

**Theorem 17.2.** More generally let $m\ge1$ and $0<a_0\le\cdots\le a_m\le b$, with $M$ defined as in Theorem 17.1. For independently bounded positive-order Hermite coefficient errors in operator norm, the exact highest polynomial coefficient amplification is the row sum $\sum_{j=1}^m |(M^{-1})_{m-1,j}|$. It decreases strictly in each node and has its unique minimum at $a_0=\cdots=a_m=b$. At this multiset, with $n=m+1$, the individual absolute entries are

$$
|(M^{-1})_{m-1,j}|=\frac{j(n-j)}{n+1}\,b^{-(n+1-j)},\qquad 1\le j\le m.
$$

At $b=1$ the row sum is $m(m+1)/6$. In the two physical charts on $[1/2,1]$, the unique leading-order design minimizing the highest-moment scaled local modulus and minimax constant of Theorem 17.1 is therefore complete coalescence at $1$. The minimum constants for $T\Delta U_2$ at fixed mass and $T^2\Delta U_3$ at free mass are $12/\kappa$ and $80/\kappa$, respectively.

**Proof.** Put $r_i=1/a_i$. For the $j$-th inverse column partition the reciprocals into the lists $S_j=(r_0,\ldots,r_{j-1})$ and $U_j=(r_j,\ldots,r_m)$. Use $s_1=e_1(S_j)$, $u_i=e_i(U_j)$, $h_S=s_1^2-e_2(S_j)$ and $H=h_2(S_j\cup U_j)$, where $e_i$ are elementary symmetric functions and $h_2=e_1^2-e_2$, with multiplicities retained. Write $P_j(x)=\prod_{i<j}(x-a_i)$ and $N(x)=\prod_{i\le m}(x-a_i)$. The positive-order prefix Newton data of $P_j$ form the $j$-th unit vector, including repeated nodes. Every polynomial $x^3p(x)$, $\deg p<m$, with those data has the form $P_j(x)+c+N(x)(\alpha+\beta x)$ by Hermite interpolation. Cancel the coefficients of $x,x^2$ using $N_1/N_0=-(s_1+u_1)$ and $N_2/N_0=e_2(S_j\cup U_j)$. The two equations in $\alpha,\beta$ have determinant $-N_0^2H\ne0$. The constant $c$ then cancels the constant coefficient. The highest coefficient is

$$
\beta=-\frac{P_j(0)}{N(0)}\frac{u_1h_S+s_1u_2}{H},\qquad
|(M^{-1})_{m-1,j}|=\left(\prod_{r\in U_j}r\right)\frac{B}{H},\quad B=u_1h_S+s_1u_2.
$$

For a reciprocal $x\in S_j$, differentiation of $B/H$ gives numerator

$$
(u_1^2-u_2)\big(e_2(S_j)+s_1x+u_1(s_1+x)+u_2\big)>0.
$$

For a reciprocal $x\in U_j$, let $v_1,v_2$ be the first two elementary symmetric functions of the remaining entries of $U_j$. Write $H=x^2+Rx+H_0$, $B=C_1x+B_0$, where $R=s_1+v_1$, $C_1=h_S+s_1v_1$, $B_0=v_1h_S+s_1v_2$, $H_0=h_2(S_j\cup(U_j\setminus\{x\}))$ (remove one occurrence). The numerator of the derivative of $xB/H$ is

$$
(C_1R-B_0)x^2+2C_1H_0x+B_0H_0,\qquad
C_1R-B_0=s_1\big(h_S+v_1(s_1+v_1)-v_2\big)>0.
$$

Here $H_0,C_1>0$ and $B_0\ge0$, so this numerator is strictly positive. Each absolute entry increases strictly in every reciprocal. Under $r_i\ge1/b$ the unique minimum has all reciprocals $1/b$. Substitution gives the displayed entries and summing at $b=1$ gives $m(m+1)/6$. For symmetric matrix data the triangle inequality gives the exact highest coefficient bound, attained by independent sign-weighted observations along a common rank-one projection. In the physical inverse choose that projection to be $P$ from Theorem 17.1. Multiplication by $(m+2)(m-1)!(m+1)/\kappa$ gives the two sharp leading constants. The optimum here concerns the leading constants for direct Hermite noise.

### 17.3 Physical ambiguity with an additional hidden parameter

**Proposition 17.3.** In either regime of Theorem 17.1, every open physical neighborhood of the complete matching base contains, for all sufficiently small $T$ and all node multisets in $[1/2,1]$, two actual physical networks with identical positive-order Hermite data $Y$ but distinct moments $U_{k+1}$ for every $0\le k<m$. A single additional hidden parameter suffices. The generators remain bounded and the fixed-mass example retains the exact calibrated mass. For each fixed sufficiently small nonzero auxiliary change the unscaled moment separations are of order $T^{m-k}$, uniformly in the node multiset.

**Proof.** At fixed mass keep $C,X,g$ at the base and add $sww^\top$ to $D$ for $w=e_i/g_i-e_j/g_j$, changing one hidden conductance by $s$. There is a hidden pair with $X^\top w\ne0$, since otherwise both columns of $X$ are proportional to $g$, contradicting the rank-three Gram. This preserves conservation, mass and the first two moments, and changes $U_3$ by $s(X^\top w)(X^\top w)^\top$.

At free mass keep $C,X,J$ fixed and vary the last diagonal $d$ of the hidden block in the Schur construction of Theorem 17.1, choosing $\xi$ by its same smooth formula. The first three moments stay fixed. Block multiplication gives

$$
U_4=(C^2+B)^2+(XC+DX)^\top(XC+DX).
$$

Only the contribution $B^{1/2}\xi\xi^\top B^{1/2}$ to $X^\top D^2X$ varies, and $\xi\xi^\top=d\,\omega\omega^\top/(\nu^\top\omega)$ with $\omega\ne0$. Thus the next moment changes nontrivially. Small auxiliary changes in either regime retain strict physical signs and positive masses. The coefficient formula in Theorem 17.1 implies that $b_0,\ldots,b_{m-1}$ are preserved and the next coefficient changes by a nonzero matrix $\Delta b_m$.

The perturbed network's observation is $y_0+T^m w_{\mathbf a}\Delta b_m+O(T^{m+1})$ with $w_{\mathbf a}=\mathcal H_{\mathbf a}(a^{m+3})$ (the error is uniform by the Hermite mean-value bound). The original chart gives a second actual network with precisely these data. The first $m$ moments of the perturbed network equal those of the base. By the pairwise inverse estimate, the scaled difference between the matching chart moment and the perturbed network's moment is

$$
T^k\Delta U_{k+1}=T^m(M^{-1}w_{\mathbf a})_k\alpha_k^{-1}\mathcal L_{C_0}^{-1}\Delta b_m+O(T^{m+1}).
$$

Every scalar factor $(M^{-1}w_{\mathbf a})_k$ is nonzero. By Cramer's rule its numerator is the determinant of $M$ with column $k$ replaced by $w_{\mathbf a}$. The columns still sample $m$ distinct monomials of positive degree. A vanishing Newton tail would give $m+1$ positive roots counting multiplicities after subtracting a constant, hence $m$ positive roots of the derivative. A nonzero polynomial with at most $m$ nonzero monomials has at most $m-1$ positive roots counting multiplicities. To see this, divide by its smallest power of the variable, differentiate to remove the constant, and apply Rolle's theorem and induction on the number of monomials. This excludes a singular replacement matrix. Continuity and compactness give a uniform positive lower bound on the absolute scalar factors. With a fixed nonzero sufficiently small auxiliary change, all the differences displayed above are nonzero for small $T$. The chart reconstructions tend uniformly to the base, and the perturbed network can be placed in the prescribed neighborhood by choosing the auxiliary change small enough.

### 17.4 Provenance, observation metric and formal scope

This append batch was composed by Codex from the ordinary proofs and independent mathematical audit of 25 November 2026, recorded in two-port-hermite-moment-sharp-inverse-proof.txt, two-port-hermite-inversion-design-audit-result.txt and two-port-hermite-highest-moment-design.txt. The underlying physical chart and the rational target are those of §13. The center here is the actual five-vertex base, and the local modulus concerns reconstructions in its chosen chart. The physical sharp inverse, minimax theorem, general highest-row design and additional-parameter ambiguity have ordinary proof status. Research priority remains unverified.

The measurement norm is that of the $m$ positive-order Hermite coordinates of $G(a)=W(aT)/T^3$, independently bounded at the readout. Distinct raw horizon readings instead induce correlated errors by the divided-difference linear map with factor $T^{-3}$. For minimum spacing $h>0$ and raw error bound $\delta$, order $j$ has error at most $\delta T^{-3}2^j/(j!h^j)$, by the Lagrange formula and the ordered spacings. Repeated-node readout requires derivatives. Theorem 17.2 optimizes the leading direct-Hermite risk, and exact finite-$T$ nonlinear design remains open.

The merged polynomial theorem `D5.S3.Analytic.Interpolation.ConfluentPositiveSampling.weightedNewtonTail_uniform_lower` of PR #33992 proves uniform qualitative recovery of the weighted polynomial coefficients on a positive compact interval, including repeated nodes. PR #34010 supplies `hermiteTail` and `matrixHermiteTail` using actual within-interval jets and proves `hermiteTail_noisy_recovery` and `matrixHermiteTail_noisy_recovery`. For a decomposition $F=K+a^r p(a)+E(a)$ with constant $K$, $r>0$, smooth remainder and bounds on its within derivatives of orders $1,\ldots,m$, these declarations bound the coefficient norm by the tail norm plus the maximum factorial-scaled derivative bounds, with a uniform positive constant depending on the interval, $m,r$ (a two-port operator-norm version with factor two over the scalar inverse bound). These are merged qualitative supplier results. [Polynomial PR #33992](https://github.com/the-omega-institute/trureturing/pull/33992) · [Pinned polynomial theorem](https://github.com/the-omega-institute/trureturing/blob/c77c578d29c78a29f768993a501a15e1014002cf/D5/S3/Analytic/Interpolation/ConfluentPositiveSampling.lean#L388) · [Hermite PR #34010](https://github.com/the-omega-institute/trureturing/pull/34010) · [Pinned scalar observation theorem](https://github.com/the-omega-institute/trureturing/blob/f68ac7d929ef8e5bb69a7695ecdf45cf822f1128/D5/S3/Analytic/Interpolation/ConfluentHermiteObservation.lean#L598) · [Pinned matrix observation theorem](https://github.com/the-omega-institute/trureturing/blob/f68ac7d929ef8e5bb69a7695ecdf45cf822f1128/D5/S3/Analytic/Interpolation/ConfluentHermiteObservation.lean#L672)

A separate scalar $m=2$ highest-coefficient theorem for `weightedNewtonTail 3` has scoped Lean kernel evidence for the explicit inverse, unique optimal unit endpoint triple and sharp worst-case scalar noise bound. The saved `HermiteHighestCoefficient.verified.lean` has SHA-256 `b7895696a6f2e08bed99d61e43404f94fc70626e018a1d11a2b0dc6c63294a9c` and `hermite-highest-row-scoped-report.json` has SHA-256 `dfbb11c754f3e00a9fb1a187e8703d0d0069b1d8d6e5431f51d5d8fd2c87474d`, with only standard Lean axioms. Its formal merged delivery is pending. These receipts concern scalar polynomial observations. The new physical conclusions above remain outstanding for formalization.

## 追加锚（本行以下为增补区）

## 18. Exact cumulative sampling of scalar heat and boundary resolvent

**Theorem 18.1 (Root-exponential exact-query lower bound).** Fix $M,T>0$ and an integer $N\ge1$. Consider finite connected weighted paths with strictly positive capacities and edge conductances, endpoint capacity $1$ and total capacity $2$. Write $A=D^{-1/2}L_cD^{-1/2}$ for the mass-normalized conductance Laplacian, where $D$ is the diagonal capacity matrix and $L_c$ the conductance Laplacian. The endpoint port is the unit vector $B=e_0$. Its heat response $K(t)=B^\top e^{-tA}B$ has a spectral probability measure $\mu$ with $\mu(\{0\})=1/2$ and assumed first-moment bound $\int\lambda\,d\mu\le M$. The only observations are exact cumulative scalar Gramians

$$
W_K(t)=\int_0^t\left(K(v)-\frac1t\int_0^t K(a)\,da\right)^2dv.
$$

A protocol may query at most $N$ arbitrary finite positive times, including times greater than $T$, and estimate $K$ on $[0,T]$ using the answers. Adaptive times and the final estimate may depend measurably on earlier answers and an independent random seed (for deterministic collisions arbitrary deterministic rules suffice). Use the supremum loss on $[0,T]$. Set

$$
\begin{aligned}
d&=N+1,\quad s=\sqrt d,\quad h=2/s,\quad L=32s,\quad \lambda_j=(L/T)e^{(j-1)h}\quad (1\le j\le d),\\
w&=\min\{1/8,M/(4\lambda_d)\},\quad r=w/(16d^2),\quad \ell=r/(8d^2),\\
q&=e^{-\pi^2s/4}/(80\sqrt{s}),\qquad \theta=q\ell/32.
\end{aligned}
$$

For fixed query times there are two admissible paths on $N+3$ vertices with identical samples and heat distance at least $2qr$. For every deterministic adaptive protocol there are two such paths with identical full transcripts and heat distance at least $q\ell$. For every jointly measurable randomized adaptive protocol, some admissible path on $N+3$ vertices satisfies

$$
\Pr_{\rm seed}(\|\widehat K-K\|_{[0,T]}>\theta)\ge1/4,\qquad
\theta\ge 2^{-26}\min\{1,MT\}e^{-9\sqrt{N+1}}.
$$

Consequently the infimum over randomized adaptive protocols of the worst-case expected supremum loss is at least $\theta/4$ (and for predetermined fixed times with randomized postprocessing at least $qr$). At fixed $M,T>0$ the optimal worst-case expected loss has root-exponential order in $N$, with query complexity $\Theta(\log^2(1/\varepsilon))$ as the error tolerance $\varepsilon$ tends to zero.

**Proof.** Put $\beta=\min\{M,1/T\}$, $p_*=(w/d,\ldots,w/d)$ and let $\mathcal C$ be the open cube $|p_j-p_{*,j}|<r$. For $p\in\overline{\mathcal C}$ and $0\le b\le\beta$ use the single family of spectral measures

$$
\mu_p^b=\tfrac12\delta_0+\left(\tfrac12-\sum_j p_j\right)\delta_b+\sum_j p_j\delta_{\lambda_j},\qquad
K_p^b(t)=\int e^{-t\lambda}\,d\mu_p^b(\lambda).
$$

With $\eta=1/(16d)$ each $p_j$ is within factors $1\pm\eta$ of $p_{*,j}$. The total high-rate mass is at most $(1+\eta)w<1/2$ and the first moment is at most $b/2+(1+\eta)w\lambda_d<M$. For $b>0$ all $d+2$ atoms are distinct and have positive weights. Orthonormalizing $1,\lambda,\ldots,\lambda^{d+1}$ with positive leading coefficients in $L^2(\mu_p^b)$ makes multiplication by $\lambda$ a symmetric tridiagonal matrix with positive successive off-diagonals, by degree and comparison of leading coefficients. Alternating basis signs gives a matrix $S$ with negative successive off-diagonals and endpoint law $\mu_p^b$. The unit zero eigenvector $z$ is strictly positive by Perron–Frobenius applied to a sufficiently large scalar shift of $-S$. Its first squared entry is $1/2$. Set $m_i=2z_i^2$ and $g_{i,i+1}=-S_{i,i+1}\sqrt{m_i m_{i+1}}$. Then $D^{1/2}SD^{1/2}$ has zero row sums by $Sz=0$ and is the path conductance Laplacian for those positive capacities and edge weights. The endpoint mass and total mass have the required values and $A=S$. The auxiliary family at $b=0$ merges the reserve atom with zero.

For the quantitative separation on this cube, for a real zero-sum vector $a$ write $f(x)=\sum_j a_j e^{-\exp(x+y_j)}$, $y_j=\log(\lambda_jT)$. Under the convention $\widehat f(\xi)=\int e^{-i\xi x}f(x)dx$, substitution in the derivative and integration by parts give

$$
i\xi\widehat f(\xi)=-\Gamma(1-i\xi)\sum_j a_j e^{i\xi y_j},\qquad
|\Gamma(1-i\xi)|^2=\pi|\xi|/\sinh(\pi|\xi|).
$$

Zero sum gives integrability at the left tail, and exponential decay at the right tail gives $f\in L^1\cap L^2$. The gamma identity follows from recurrence and reflection. For $0<|\xi|\le\pi/h$ the squared multiplier for $f$ is at least $2h e^{-\pi^2/h}$. Orthogonality of $e^{i(j-1)h\xi}$ on this interval and Plancherel give $\int_{\mathbb R}|f|^2\ge2e^{-\pi^2/h}\|a\|_2^2$. [Gamma recurrence and reflection](https://dlmf.nist.gov/5.5)

For $x<-18s-\log L$ use $|f(x)|\le\sqrt d\|a\|_2 L e^{x+(d-1)h}$, by zero sum and $1-e^{-v}\le v$. For $x>0$ use $|f(x)|\le\sqrt d\|a\|_2e^{-L e^x}$. The squared tail integrals are bounded respectively by $(d/2)e^{-32s}\|a\|_2^2$ and $(d/(2L))e^{-2L}\|a\|_2^2$, with sum at most $e^{-\pi^2/h}\|a\|_2^2$. The remaining interval has length at most $22s$. Returning to $t=Te^x$ gives $\|\sum_j a_j e^{-\lambda_j t}\|_{[0,T]}\ge Q\|a\|_2$ for zero sum, where $Q=e^{-\pi^2s/4}/(5\sqrt{s})$.

For arbitrary $a$ let $S_a=\sum_j a_j$, $a'=a-S_ae_1$ and $F(t)=\sum_j a_j e^{-\lambda_jt}-S_ae^{-bt}$. At $t=T$, $|S_a|\le e(\|F\|_{[0,T]}+\sqrt d e^{-32s}\|a\|_2)$, since $bT\le1$. The zero-sum bound applied to $a'$ gives $Q\|a\|_2\le\|F\|_{[0,T]}+(1+Q)|S_a|$, because $|e^{-bt}-e^{-\lambda_1t}|\le1$. Since $Q\le1$ and $2e\sqrt d e^{-32s}\le Q/2$, this yields

$$
\|K_p^b-K_{p'}^b\|_{[0,T]}\ge q\|p-p'\|_2\qquad(0\le b\le\beta).
$$

Also $\lambda_dT\le32s e^{2s}$ implies $w\ge\min\{1,MT\}e^{-2s}/(128s)$. Substitution gives $\theta\ge \min\{1,MT\}d^{-19/4}e^{-(2+\pi^2/4)s}/(80\cdot128\cdot4096)$, which implies the claimed constant using $\log s\le s/e$ and $80\cdot128\cdot4096<2^{26}$.

For the fixed-time claim take any fixed $b\in(0,\beta]$ and $p_\pm=p_*\pm ra$, $\|a\|_2=1$. The difference of their centered-square Gramians at $t$ is $4r\int_0^t(C_tK_{p_*}^b)(C_tF)$, where $C_t$ subtracts the mean on $[0,t]$. Thus equality of at most $N$ samples imposes at most $N$ homogeneous linear constraints on $a\in\mathbb R^d$. A unit null vector gives the collision and distance $2qr$. The triangle inequality at the common transcript also bounds the maximum expected loss for randomized postprocessing.

To handle adaptive times, analyze the auxiliary rate $b=0$. Write $R_K(t)=t^{-1}\int_0^tK(v)dv-K(t)$, so $W'_K(t)=R_K(t)^2$, and $W_K(0)=0$. With $\phi(t\lambda)=(\lambda/t)\int_0^t v e^{-v\lambda}dv$, $R_{K_p^0}(t)=R_p(t)=\sum_j p_j\phi(t\lambda_j)>0$. For a fixed tuple $\tau=(t_1,\ldots,t_k)$ of distinct positive times let $F^b_\tau(p)$ be the vector of $W_{K_p^b}$ answers. The entries of $DF^0_\tau$ are $2\int_0^{t_i}R_p(v)\phi(v\lambda_j)dv$. Every $k$-column minor $D_I(p)=\det\partial_I F^0_\tau(p)$ is sign-regular and satisfies

$$
0<(1-\eta)^k|D_I(p_*)|\le |D_I(p)|\le(1+\eta)^k|D_I(p_*)|.
$$

Indeed order the rows by time and difference successive cumulative rows. Multilinearity writes the determinant as an integral of $\det[\phi(v_i\lambda_j)]$ multiplied by $2^k\prod_i R_p(v_i)$ over the successive intervals. Factor $\lambda_j$ from columns and $1/v_i$ from rows in the inner determinant. Differencing the cumulative rows again writes it as an integral of $\det[e^{-u_i\lambda_j}]\prod_i u_i$ over successive intervals. The exponential determinant is nonzero for strictly ordered $u_i$ and ordered distinct rates, since a nonzero linear combination of $k$ distinct exponentials has at most $k-1$ real zeros by division by an exponential, differentiation and Rolle induction. The sign is constant on the connected strictly ordered region. Both integrations therefore have fixed sign and positive absolute integral. Comparison of each $R_p$ with $(1\pm\eta)R_{p_*}$ proves the bounds, independently of the time gaps.

Choose a pivot $I$ maximizing $|D_I(p_*)|$ and split coordinates as $(x,y)$ into pivot and free coordinates. For each $z$ the auxiliary level $F^0_\tau(p)=z$ in $\mathcal C$ is a single smooth graph $x=x_z(y)$ over an open free domain. Local graphs follow from the implicit function theorem. For fixed $y$, the exact midpoint formula for the quadratic map $F^0_\tau$ implies global uniqueness, since its pivot minor at the midpoint of two solutions is nonzero. Cramer's rule bounds each free partial derivative of $x_z$ in absolute value by $((1+\eta)/(1-\eta))^k<2$. The same ratio bounds the variation of $1/|D_I|$ on the cube. Let $\mathcal C_{\rm in}$ be the concentric open cube of radius $r-\delta$, $\delta=r/(2d)$. A fiber meeting this inner cube contains the free cube of radius $\ell=\delta/(4d)$ about that point's free coordinate. Lift a straight free segment from that point. Each pivot coordinate moves by at most $2(d-k)\ell\le\delta/2$ and each free coordinate by at most $\ell$. These bounds keep any limit inside $\mathcal C$ so that the implicit function theorem extends the lift to its destination.

Repeated queries can be simulated from cached answers, and unused or repeated slots padded with fresh times from a fixed positive countable list whose added answers are ignored. This gives $N$ distinct queries preserving the original output and measurability. Extend deterministic query rules arbitrarily to undefined histories. Run the deterministic padded protocol on $K^0_{p_*}$ and freeze its ordered times $\tau$ and answers $z$. Here $k=N$ and one free coordinate remains. The auxiliary fiber contains the center and a second point at free distance $\ell$, by the segment argument. At each point, fix the free coordinate and solve $F^b_\tau(p)=z$ for the pivot as $b$ increases from zero. The map is smooth in $(b,p)$ for fixed times and both minors are nonzero at zero. The implicit function theorem supplies both points in $\mathcal C$ at a common sufficiently small positive $b\le\beta$. Induction through the answers proves that the actual protocol follows the same transcript on both physical paths. Their heat distance is at least $q\ell$.

For randomized queries take the uniform prior of density $\rho=(2r)^{-d}$ on $\mathcal C$, independently of the seed. Fix the seed and freeze each numerical history $z=(z_1,\ldots,z_k)$, so that the ordered times $\tau(z)$ are determined by its prefixes. Let $J_k^b(p;z)=\sqrt{\det(DF^b_{\tau(z)}(DF^b_{\tau(z)})^\top)}$, with derivatives holding times fixed. For nonnegative measurable $G$ the expectation of $G(z,p)$ on the rank-$k$ part of the actual history law is

$$
\int_{\mathbb R^k}\int_{\{p\in\mathcal C:F^b_{\tau(z)}(p)=z,\ J_k^b>0\}}
\frac{\rho G(z,p)}{J_k^b(p;z)}\,d\mathcal H^{d-k}(p)\,dz .
$$

To prove this adaptive coarea identity, start with $J_0=1$. At a fixed numerical prefix of length $k-1$ the next time is fixed. On the smooth regular prefix level apply scalar coarea to the next sample where the tangential gradient is nonzero. Gram–Schmidt on the derivative rows gives $J_k=J_{k-1}\|\nabla_{\rm level}W(t_k)\|$, introducing precisely the required new Jacobian factor. Induction proves the rule for the regular part, and at $b=0$ all fibers are regular by the minor bounds. On a local graph with pivot block $P$ and free derivative block $V$, the graph derivative is $X=-P^{-1}V$. Its area factor $\sqrt{\det(I+X^\top X)}$ cancels the corresponding factor of $J_k=|\det P|\sqrt{\det(I+XX^\top)}$. Thus the fiber measure is $dy/|\det P|$, summed over all local branches. For measurability, use a countable cover by inverse-function charts in variables $(b,\tau,x,y)$ on each nonzero-minor region, with coordinates $(b,\tau,F^b_\tau(x,y),y)$, and a subordinate Borel partition. Fiber integrals are then sums of measurable integrals in $y$ composed with the measurable history rules. This also justifies the induction and joint integration over the seed.

Evaluate loss on a fixed countable dense subset of $[0,T]$, where all the heat separations hold by continuity. This measurable loss is bounded by the full supremum loss. Fix a full virtual history and the maximizing pivot (the first maximizer in a fixed order makes the choice measurable). Any two success points with loss at most $\theta$ have free separation at most $2\theta/q=\ell/16$. Hence their free set has length at most $\ell/16$. If the fiber meets the inner cube, its free domain contains an interval of length $2\ell$, and its graph density varies by a factor at most two. Success inside the inner cube therefore has at most $1/16$ of the full fiber mass. The probability of the inner cube is $(1-1/(2d))^d\ge1/2$. Integrating gives virtual strict failure probability at least $7/16$.

At each fixed seed, numerical history $z$ and free coordinate $y$ in the virtual fiber, keep $z,\tau(z),y$ fixed and solve the pivot equations at positive reserves $b_m=\beta/m$ tending to zero. The implicit function theorem at the virtual point gives a local physical branch whose pivot minor stays nonzero and whose heat curve converges uniformly. Strict failure at the fixed prediction persists along this branch because it is the union of strict evaluation inequalities at the dense set. In the graph formula the branch weight converges to the virtual weight. Restrict the physical coarea integral to this chosen nonzero pivot region, summing nonnegative contributions of all branches. Its pointwise lower limit in $y$ dominates the virtual failure integrand. Fatou in $y$, then in $z$, then in the seed gives $\liminf_m\Pr_{b_m}(\mathrm{loss}>\theta)\ge7/16$. The physical expectation includes the regular part counted here. The exact same answers along each branch fix the entire adaptive history despite discontinuities of the rules. Some positive reserve prior therefore has joint failure probability above $1/4$, so some actual path has seed failure probability at least $1/4$. This proves the expected loss bound.

The matching upper estimate follows from the ordinary analytic sampling argument. For clarity take $J$ maximal with $6J^2-2J+1\le N$ and use the point $T$ and the cosine grids on $[a_j,2a_j]$, $a_j=T2^{-j}$, $m_j=3(J-j)+1$, with nodes $3a_j/2+(a_j/2)\cos(k\pi/(4m_j))$, $0\le k\le4m_j$, $1\le j\le J$. Shared endpoints leave $6J^2-2J+1$ nodes. The first moment gives $|R_K(z)|\le M|z|/2$ in the right half-plane by integrating the Lipschitz bound for complex exponentials, and $|W_K(z)|\le M^2|z|^3/12$ by $W_K(z)=z\int_0^1 R_K(vz)^2dv$. For the difference of two feasible Gramians, Taylor truncation of degree $m_j$ on the circle of radius $a_j$ about $3a_j/2$ gives error $O(M^2a_j^3 2^{-m_j})$ throughout the cell by Cauchy's estimate. A polynomial of degree $m$ on a cosine grid is a trigonometric polynomial of degree $m$ in the angle, so Bernstein's inequality gives supremum at most $(1-\pi/8)^{-1}$ times the sample maximum (the nearest grid angle is within $\pi/(8m)$). Thus for fits within sample defect $\varepsilon_0$, the uniform Gramian defect is $\Delta=O(\varepsilon_0+M^2T^3 2^{-3J})$, including below $T2^{-J}$ by the real cubic bound. The scalar estimate of §4 gives $|R_1(t)-R_2(t)|\le\min\{Mt/2,8\sqrt{\Delta/t}\}$. With the known anchor $K(0)=1$, the identity $K(t)=1-R_K(t)-\int_0^tR_K(v)dv/v$ gives a uniform heat error $O((M\Delta)^{1/3})$ by splitting the integral at the intersection of the two bounds. Choose the first member of a countable dense list of admissible curves in $C([0,T])$ with sample defects below $M^2T^3 2^{-3J}$. Such a member exists by continuity of the fixed-time samples and the selection is measurable. This obtains $O(MT2^{-J})=O(MT e^{-c\sqrt N})$ for an absolute $c>0$. Together with the lower bound it gives the stated query complexity. [Scalar positive-time estimate](#4-sharp-stability-on-a-positive-time-window)

**Theorem 18.2 (Joint same-port heat and boundary-resolvent failure).** Under Theorem 18.1, suppose the protocol estimates both $K$ on $[0,T]$ and the normalized boundary resolvent $H(\sigma)=\sigma B^\top(\sigma I+A)^{-1}B$ on

$$
I_N=[e^{-24s}/T,e^{28s}/T],\qquad q_H=e^{-\pi^2s/2}/(80\sqrt{s}),\qquad \theta_H=q_H\ell/32.
$$

The fixed-time exact-transcript pair can be chosen to have both heat distance at least $2qr$ and resolvent distance at least $2q_Hr$. The deterministic adaptive pair can be chosen with both distances at least $q\ell$ and $q_H\ell$, respectively. For each jointly measurable randomized adaptive protocol there is a single admissible path on $N+3$ vertices with probability at least $1/4$ that both supremum losses exceed their respective thresholds $\theta$ and $\theta_H$. For the unnormalized boundary entry $B^\top(\sigma I+A)^{-1}B$ the same assertions hold with $q_H$ replaced by $Te^{-28s}q_H$ in the resolvent constants. These resolvent lower bounds have root-exponential dependence at fixed $M,T$ in the stated growing window.

**Proof.** Use exactly the same weights and rates of Theorem 18.1 with $0\le b\le\min\{M,e^{-24s}/T\}$. Write $x=\log(\sigma T)$, $y_j=\log(\lambda_jT)$, so $0<y_j\le6s$, and $g(x)=(1+e^{-x})^{-1}$. In the spectral representation $H_p^b(\sigma)=\int \sigma/(\sigma+\lambda)d\mu_p^b$. For zero-sum $a$ let $f(x)=\sum_j a_j g(x-y_j)$. It and its derivative are integrable and square integrable by exponential tail bounds. The substitution $v=e^x$ gives $\widehat{g'}(\xi)=\int_0^\infty v^{-i\xi}(1+v)^{-2}dv=\pi\xi/\sinh(\pi\xi)$ by the beta and gamma identities. Thus $|\widehat f(\xi)|=\pi|\sum_j a_j e^{-i\xi y_j}|/|\sinh(\pi\xi)|$ for $\xi\ne0$. On $0<|\xi|\le\pi/h$ the multiplier is at least $2\pi e^{-\pi^2/h}$. Orthogonality and Plancherel yield

$$
\int_{\mathbb R}|f|^2\ge (4\pi^2/h)e^{-2\pi^2/h}\|a\|_2^2
=2\pi^2s e^{-\pi^2s}\|a\|_2^2.
$$

At $x\le-24s$ use $|f|\le\sqrt d\|a\|_2e^x$, and at $x\ge28s$ subtract the constants using zero sum to get $|f|\le\sqrt d\|a\|_2e^{6s-x}$. The squared tail integrals sum to at most $d e^{-44s}\|a\|_2^2$. The remaining interval of length $52s$ therefore gives a supremum at least $Q_H\|a\|_2$, $Q_H=e^{-\pi^2s/2}/(8\sqrt{s})$.

For arbitrary $a$ write $S_a=\sum_j a_j$ and $F(x)=\sum_j a_j g(x-y_j)-S_a\sigma/(\sigma+b)$, with $E=\|F\|_{[-24s,28s]}$. At the left endpoint $\sigma/(\sigma+b)\ge1/2$, so $|S_a|\le2(E+s e^{-24s}\|a\|_2)$. The zero-sum estimate for $a-S_ae_1$ then gives $Q_H\|a\|_2\le E+(1+Q_H)|S_a|\le 5E+4s e^{-24s}\|a\|_2$, and $4s e^{-24s}\le Q_H/2$ for $s\ge1$. Consequently

$$
\|H_p^b-H_{p'}^b\|_{I_N}\ge q_H\|p-p'\|_2.
$$

The fixed-time null-vector construction and the deterministic adaptive exact-answer continuation work at this smaller reserve bound, preserving both inverse inequalities on the same pair of spectra. For randomized estimation use the virtual uniform cube and exactly the same adaptive coarea integral as in Theorem 18.1. Evaluate both losses on dense countable subsets of their respective intervals. Each success set has free-coordinate diameter at most $\ell/16$ by its own inverse estimate and threshold. Each therefore contributes at most $1/16$ of the full fiber mass when restricted to the inner cube. By the union bound the virtual probability of joint strict failure is at least $1/2-1/8=3/8$. At fixed seed, history and free coordinate, the positive-reserve branch converges in both target norms (the window has strictly positive left endpoint for fixed $N$). Both strict failures persist, and the same nonnegative graph weights and iterated Fatou argument give physical prior joint failure lower limit at least $3/8$. Averaging for a sufficiently small positive reserve yields one physical path with both failures with seed probability at least $1/4$. For the unnormalized target, division by $\sigma$ in the inverse separation reduces its constant by at most the upper endpoint multiplier $Te^{-28s}$. Repeating the same fiber argument with that reduced constant proves the joint assertion for the unnormalized target.

### 18.3 Provenance and formal scope

This append batch was composed by Codex from the ordinary proofs and independent mathematical reviews of the exact-query heat lower bound and its same-port resolvent extension. The research records are `heat-noiseless-quantitative-lower/proof.txt` (SHA-256 `b93fdf551ac1482e5532f6dce38951d8ffc15b30faef432264e570691f237c7e`) and `heat-noiseless-quantitative-lower/shared-resolvent-lower.proof.txt` (SHA-256 `3bac92483cfa70aec576f4c3751c345da866e1c969e0d360f3c0391b0def2c66`), approved in independent reviews `6b0695f893fb33df318e75a7` and `6b069720f667077bca69b7a3`, respectively. The upper comparison uses `heat-analytic-sampling/proof.txt` (SHA-256 `0b8bf2a9f91ffb838439d128991aa3efe1dd12f34caa2fbd56d22a98826791d9`). Research priority remains unverified. The Fourier separation, sign-regular minor estimates, adaptive coarea and physical continuation, sharp query exponent and joint resolvent bound have ordinary mathematical proof status. Formal kernel verification and coverage of these new conclusions remain open.

## 追加锚（本行以下为增补区）

## 19. Coalescing heat aliases at arbitrary pole spacings

**Theorem 19.1 (Exact heat matches and resolvent order).** Fix $p\ge1$ labelled ports, $q\ge1$ hidden vertices, and an arbitrary positive mass at each of the $p+q$ labelled vertices. Let $d=2q-1$, fix ages $0=t_0<t_1<\cdots<t_{d-1}$, and fix a center $a>0$ and offsets $0\le u_0<\cdots<u_d$. For every sufficiently small $\varepsilon>0$ there are two complete networks on these vertices with those masses and strictly positive conductances. Their full port heat matrices agree at every $t_i$. The varying rates are $a+\varepsilon u_j$ with $j$ odd in the plus network and $j$ even in the minus network. The other positive rates can be held fixed and common, and all positive rates are above $a/2$.

Write $M=\operatorname{diag}(m_i)$, $L_\pm=M^{-1/2}K_\pm M^{-1/2}$ for the mass-normalized stiffnesses, and $B=M^{-1/2}J$ for the physical port insertion, where $J$ inserts coordinates at the labelled ports. With $e_0=M^{1/2}\mathbf 1/\sqrt{\sum_i m_i}$ and $P_0=I-e_0e_0^\top$, the centered resolvent is $R_{c,\pm}(z)=B^\top P_0(L_\pm|_{e_0^\perp}+zI)^{-1}P_0B$ for $z\ge0$. Its difference has the form $R_{c,+}(z)-R_{c,-}(z)=\mathcal V D_\varepsilon(a+z)$ for a fixed nonzero positive semidefinite rank-one matrix $\mathcal V$. For $p\ge2$ the direction can be chosen so that a prescribed nonzero zero-sum port current $f$ has $f^\top\mathcal V f>0$.

There are signed weights $w_j(\varepsilon)$, positive at odd $j$ and negative at even $j$, whose positive and negative parts each have total mass one, with
$$
D_\varepsilon(b)=\sum_{j=0}^{d}\frac{w_j(\varepsilon)}{b+\varepsilon u_j}.
$$

Define
$$
\begin{aligned}
P(t)&=\prod_{i=0}^{d-1}(t-t_i), & I(b)&=\int_0^\infty e^{-bt}P(t)\,dt\quad(\Re b>0),\\
S&=\sum_{j\ {\rm odd}}\frac{1}{\prod_{i\ne j}(u_j-u_i)}, & C&=\frac{(-1)^d}{d!\,S}.
\end{aligned}
$$

Let $W$ be uniform on the $d$-dimensional simplex $\{w_j\ge0,\ \sum_{j=0}^d w_j=1\}$ and $Z=\sum_j W_j u_j$. For any $b_0>0$ let $k$ be the vanishing order of $I$ at $b_0$, with $k=0$ if $I(b_0)\ne0$. Then
$$
\lim_{\varepsilon\downarrow0}\frac{D_\varepsilon(b_0+\varepsilon\xi)}{\varepsilon^{d+k}}
=\frac{C I^{(k)}(b_0)}{k!}\,\mathbb E[(\xi+Z)^k]
$$
uniformly on compact complex $\xi$ sets. At $b=b_0$ the order is exactly $d+k$. The largest possible order is $2d-1=4q-3$ for every allowed offset layout. For any $b_0\ge a$ it is attained by taking the positive ages to be the zeros in $t$ of $L_{d-1}^{(1)}(b_0t)$. At $b_0=a$ this is an assertion about the centered zero-frequency response $B^\top L_\pm^\dagger B$.

**Proof.** Form the $d$ by $d+1$ matrix $A_{ij}=e^{-\varepsilon t_i u_j}$. Each maximal minor in increasing column order is nonzero. Otherwise a nonzero combination of $d$ exponential functions with distinct real exponents would vanish at the $d$ distinct ages. Dividing by the first exponential, differentiating and applying Rolle induction gives at most $d-1$ real zeros, including multiplicities. The leading term of a maximal minor as $\varepsilon\to0$ has sign $\sigma=(-1)^{d(d-1)/2}$, as computed below. Thus this is the common sign for $\varepsilon>0$. For $A_{\widehat j}$ with column $j$ omitted, set
$$
w_j(\varepsilon)=\frac{\sigma(-1)^{d+j}\det A_{\widehat j}}{\mathcal N(\varepsilon)},
\qquad
\mathcal N(\varepsilon)=\sum_{j\ {\rm odd}}\sigma\det A_{\widehat j}.
$$
The cofactor vector is in the nullspace of $A$. Since $d$ is odd, odd weights are positive. The $t_0=0$ row implies $\sum_j w_j=0$, so each sign gives a probability law on $q$ rates. The other rows give exact heat matches after multiplication by $e^{-at_i}$.

Use the archived fixed-mass physical realization from §§3–4 of the source named in §19.3. In its construction $G=J^\top P_0J\succ0$ because there is positive hidden mass, and $V=P_0JG^{-1/2}$ is an isometry. Choose a unit eigenvector $h$ of $G$ with eigenvalue $g>0$. For a prescribed zero-sum $f$, take $h=M_B^{-1/2}f/\|M_B^{-1/2}f\|$, where $M_B$ is the diagonal port mass matrix. The zero-sum equation gives $Gh=h$. Set $e=Vh$ and $Y=e_0^\perp\cap(\operatorname{ran}V)^\perp$, of dimension $q-1$. On the block $\operatorname{span}\{e\}\oplus Y$ choose, for each law, an orthonormal basis whose coordinates along $e$ are the square roots of that law's weights. Such a basis exists since this vector of square roots has unit norm. Assign the corresponding rates to its eigenvectors. On the remaining $p-1$ directions in $\operatorname{ran}V$ orthogonal to $e$, use a common orthonormal basis and fixed distinct spectator rates sufficiently close to and strictly above $a$. These are disjoint from the varying rates for sufficiently small $\varepsilon$. Give $e_0$ eigenvalue zero.

The norm of $L_\pm-aP_0$ is the largest positive-rate deviation from $a$. Choose the deviations smaller than both $a/2$ and $a\min_{i<j}(e_0)_i(e_0)_j$. The off-diagonal entries of $aP_0$ are $-a(e_0)_i(e_0)_j$, so all off-diagonal entries of $L_\pm$ are strictly negative. The matrices $K_\pm=M^{1/2}L_\pm M^{1/2}$ have zero row sums and therefore are stiffnesses with strictly positive conductances. Since $J^\top Y=0$ and $J^\top e=\sqrt g\,h$, compression with $B$ turns the varying scalar response into the corresponding matrix response with $\mathcal V=g(M_B^{-1/2}h)(M_B^{-1/2}h)^\top$. This also gives $f^\top\mathcal V f=g\|M_B^{-1/2}f\|^2$ for the dipole choice. The common spectator terms and the common stationary term cancel. At $z>0$ the stationary term of the uncentered resolvent is $\mathbf 1_B\mathbf 1_B^\top/(z\sum_i m_i)$.

Append a last row at age $t$ to $A$ and call the square determinant $H_\varepsilon(t)$. Then $F_\varepsilon(t)=\sum_j w_j(\varepsilon)e^{-\varepsilon t u_j}=\sigma H_\varepsilon(t)/\mathcal N(\varepsilon)$. In the Cauchy–Binet expansion the term indexed by $0\le m_0<\cdots<m_d$ is
$$
\frac{(-\varepsilon)^{\sum_j m_j}}{\prod_j m_j!}
\det[x_i^{m_j}]_{i,j=0}^{d}\det[u_i^{m_j}]_{i,j=0}^{d},
\qquad (x_0,\ldots,x_d)=(t_0,\ldots,t_{d-1},t).
$$
For a fixed Taylor coefficient this is ordinary Cauchy–Binet on truncated exponential series. The same calculation for a maximal minor uses $d$ indices, with leading list $0,\ldots,d-1$. Write $\Delta$ for the increasing-order Vandermonde product. The smallest exponent in $H_\varepsilon$ is $d(d+1)/2$, with coefficient
$(-1)^{d(d+1)/2}\Delta(t_0,\ldots,t_{d-1})P(t)\Delta(u_0,\ldots,u_d)/\prod_{j=0}^{d}j!$.
For $\mathcal N$ the smallest exponent is $d(d-1)/2$ with coefficient $\Delta(t_0,\ldots,t_{d-1})\sum_{j\ {\rm odd}}\Delta(u_{\widehat j})/\prod_{j=0}^{d-1}j!$. For odd $j$ the omitted-node ratio is $\Delta(u_{\widehat j})/\Delta(u)=1/\prod_{i\ne j}(u_j-u_i)>0$. Thus $S>0$, and the leading term of $F_\varepsilon$ is $C\varepsilon^d P(t)$.

At order $d(d+1)/2+\ell$ the time determinant is divisible by $P(t)$ and has degree at most $d+\ell$ in $t$ because $m_d\le d+\ell$. After division by the scalar normalizer, the coefficient of order $\varepsilon^\ell$ in $F_\varepsilon/(C\varepsilon^d)$ is $P(t)$ times a polynomial of degree at most $\ell$. The coefficient of $t^\ell$ in that polynomial comes only from $(0,\ldots,d-1,d+\ell)$. Expansion in the last column gives the node determinant divided by $\Delta(u)$ as $\sum_j u_j^{d+\ell}/\prod_{i\ne j}(u_j-u_i)=h_\ell(u)$, the complete homogeneous polynomial. Indeed the generating function is $\prod_j(1-u_j y)^{-1}$ by partial fractions, with zero offsets allowed by continuity. The factorial and sign ratio is $(-1)^\ell d!/(d+\ell)!$. The simplex beta integral gives $\mathbb E\prod_j W_j^{\alpha_j}=d!\prod_j\alpha_j!/(d+\ell)!$ for $\sum_j\alpha_j=\ell$. Multinomial expansion now gives the coefficient of $t^\ell$ as $(-1)^\ell\mathbb E Z^\ell/\ell!$.

Integrate $F_\varepsilon(t)$ against $e^{-(b_0+\varepsilon\xi)t}$. For fixed compact complex $\xi$ sets and $\varepsilon$ in a sufficiently small disk, the exponential stays integrable, even after taking any fixed finite number of derivatives in $\varepsilon$. In detail, the finite sums defining $H_\varepsilon$ and its derivatives grow at most as a polynomial times $e^{c|\varepsilon|t}$ for fixed $c$, since all ages except the last are fixed. Taylor's integral remainder after removing its vanishing power of $\varepsilon$ keeps that bound, and the analytic normalizer with its vanishing power removed is nonzero near zero. This justifies expansion under the integral, uniformly on those compact sets. Multiplication by $e^{-\varepsilon\xi t}$ changes the highest coefficient in order $\ell$ to $(-1)^\ell\mathbb E[(\xi+Z)^\ell]/\ell!$. Integration of $t^jP(t)$ gives $(-1)^j I^{(j)}(b_0)$. All orders below $k$ vanish, and in order $k$ only degree $k$ survives. In particular the scaled difference extends analytically to $\varepsilon=0$ locally in $(\varepsilon,\xi)$. At $\xi=0$ the limit is nonzero because $Z>0$ almost surely and $I^{(k)}(b_0)\ne0$.

Writing $P(t)=\sum_{m=1}^d p_m t^m$ shows $b^{d+1}I(b)=\sum_{m=1}^d m!p_m b^{d-m}$, which has degree $d-1$ and constant $d!$. Thus $k\le d-1$. For the Laguerre schedule, $P(t)$ is proportional to $t L_{d-1}^{(1)}(b_0t)$, whose positive ages are distinct. Orthogonality of the Laguerre polynomial against degrees less than $d-1$ under $te^{-b_0t}\,dt$ gives $I^{(j)}(b_0)=0$ for $j<d-1$. The test $t^{d-1}$ has a nonzero leading component along $L_{d-1}^{(1)}(b_0t)$, so its integral against that polynomial and the weight is nonzero. This includes $d=1$ with the empty positive-age schedule. [DLMF §18.3, Laguerre weights and orthogonality](https://dlmf.nist.gov/18.3) · [DLMF §18.2(vi), simple interior zeros](https://dlmf.nist.gov/18.2#vi)

**Theorem 19.2 (Complex root splitting and the physical crossing count).** For each positive root $b_0$ of $I$ of multiplicity $k$, exactly $k$ zeros of $D_\varepsilon$ counted with multiplicity converge to $b_0$. After rescaling by $\xi=(b-b_0)/\varepsilon$, they converge as a multiset to the zeros of $\mathbb E[(\xi+Z)^k]$. For all sufficiently small $\varepsilon>0$ there are exactly as many real crossings at physical shifts $z\ge0$ as there are distinct roots $b_0>a$ of odd multiplicity. Each is simple and lies at
$$
z=b_0-a+\varepsilon\xi_*+O(\varepsilon^2),
$$
where $\xi_*<0$ is the unique real root of the corresponding moment polynomial. An even-multiplicity root contributes no real zero nearby. When $b_0=a$ and the multiplicity is odd, the crossing moves to $z<0$. The case $d=1$ has zero crossings.

**Proof.** Clear the denominators at the distinct poles $b=-\varepsilon u_j$ to get $Q_\varepsilon(b)=D_\varepsilon(b)\prod_j(b+\varepsilon u_j)$. The coefficient of $b^d$ vanishes because $\sum_jw_j=0$, so $\deg Q_\varepsilon\le d-1$. Evaluating at $d$ fixed distinct positive points and inverting the fixed Vandermonde matrix shows coefficient convergence of $\varepsilon^{-d}Q_\varepsilon$ to $Cb^{d+1}I(b)$. This polynomial has exact degree $d-1$ with nonzero constant, as proved above. For $d=1$, $Q_\varepsilon$ is a nonzero constant for small $\varepsilon$. Otherwise, Rouché's theorem on disjoint circles around the limiting roots accounts for all $d-1$ zeros of $Q_\varepsilon$, including multiplicity. Every real zero at $b\ge a$ must then belong to a cluster at a real limiting root $b_0\ge a$.

At any positive $b_0$ of multiplicity $k$, apply Rouché to the scaled limit in Theorem 19.1 on a fixed large $\xi$ circle containing all zeros of the degree-$k$ moment polynomial and on small disjoint circles about those zeros. There are no poles in the corresponding $b$ disks for sufficiently small $\varepsilon$. The large circle captures the entire cluster, and the small circles prove the multiset limit. This argument allows repeated limiting complex roots.

The affine simplex variable $Z$ is nonconstant. For positive even $k$, $\mathbb E[(\xi+Z)^k]>0$ on the real axis. For odd $k$ the derivative $k\mathbb E[(\xi+Z)^{k-1}]$ is strictly positive for every real $\xi$, and the odd-degree monic polynomial has opposite limiting signs at the two infinities. Its sole real zero $\xi_*$ is simple and is strictly negative since the polynomial is positive at zero. The analytic implicit function theorem gives the real branch $\xi=\xi_*+O(\varepsilon)$. The scaled root count excludes any other real branches. A branch at an interior $b_0>a$ stays physical, and at $b_0=a$ the negative displacement excludes it. The rank-one matrix difference has exactly the same zeros as its scalar factor. [DLMF §1.10, Rouché's theorem](https://dlmf.nist.gov/1.10)

### 19.3 Provenance and scope

This section develops the ordinary proof `port-arbitrary-spacing-resolvent-crossings-proof.txt` (SHA-256 `2e422922e6a946c209d496fba3ce5b6660bb248ee7227578390e30dde001c0bc`). The fixed-mass rank-one realization and the centered boundary convention are from `port-coalescent-heat-resolvent-separation/proof.txt`, §§3–4 (SHA-256 `8cecd5416e42b8af1159fff800b2400cadea6b25b037f291e634d164d0548893`). The exact exceptional order, Laguerre schedule and local transition for arithmetic offsets are from `port-exceptional-center-resolvent-order.txt` (SHA-256 `bb3f1e1bc17e122e2588c75491813491a7b0a9cc3c815696e9e5c5795a6d9090`). For $u_j=j$ the normalizer gives $S=2^{d-1}/d!$. One can identify $W$ with the spacings of $d$ independent uniform points on $[0,1]$. Summing $jW_j$ then gives $d$ minus the sum of the ordered points, which has the law of a sum of $d$ independent uniforms. This recovers the archived coefficient and the odd real root $-d/2$.

The divided-difference calculation uses classical polynomial identities, and the simplex moments follow from the multidimensional beta integral. The arbitrary fixed offsets, scaled complex zeros and exhaustive physical count are derived here. Literature priority remains unverified. The external references support the ingredients cited. [Carl de Boor, *Divided Differences*](https://arxiv.org/abs/math/0502036) · [DLMF §5.14, multidimensional beta integrals](https://dlmf.nist.gov/5.14)

The independent mathematical and computational reviews approved the source under flights `port-arbitrary-spacing-crossings-math-01a1da1d` and `port-arbitrary-spacing-crossings-tests-01a1da1d`. The Pro review, broker task `695e6647-8b47-484f-9065-bc81e967279e`, independently checked the coefficient, root localization and boundary displacement.

Adding a common $c$ to the offsets multiplies each row of $A$ by the same factor across its columns, so the normalized weights are unchanged and $D_{\varepsilon,u+c}(b)=D_{\varepsilon,u}(b+\varepsilon c)$. To describe the same rates using offsets $u_j+c$, replace $a$ by $a-\varepsilon c$. If $a$ is held fixed, the physical rates change and the displacement in the original scaled comparison coordinate becomes $\xi_*-c$. The boundary and exact fixed-center statements above concern nonnegative offsets at a fixed $a$.

The order and crossing count concern one scalar factor within an explicitly realized rank-one family. General matrix heat-sample fibers can have several independent residue directions, and their resolvent zeros and orders remain outside the scope of these theorems. The $z=0$ observable is the centered finite part, with dipole quadratic measurements available when $p\ge2$. For a single port the static temperature-to-current map at $z=0$ is zero. Formal verification of the results in this section remains open.

## 追加锚（本行以下为增补区）

## 20. Heat aliases with prescribed resolvent zeros

**Theorem 20.1 (Prescribed resolvent zeros and exact matching ages).** Fix $p\ge1$ labelled ports, $q\ge1$ labelled hidden vertices, and an arbitrary positive mass at every vertex. Fix $d=2q-1$, a rate center $a>0$, and offsets $0\le u_0<\cdots<u_d$. Let $b_\ell>0$ be distinct shifted centers with positive integer multiplicities $k_\ell$ summing to $d-1$. For every sufficiently small $\varepsilon>0$ there are two complete networks on the given vertices with the given masses and strictly positive conductances. The varying rates are $a+\varepsilon u_j$, with odd indices in the plus network and even indices in the minus network. The remaining positive rates can be fixed and common, and the gap above the stationary mode is at least $a/2$.

Use the physical port insertion $B$ and centered resolvents of Theorem 19.1, and write $H_\pm(t)=B^\top e^{-tL_\pm}B$. There is a fixed nonzero positive semidefinite rank-one matrix $\mathcal V$ such that
$$
H_+(t)-H_-(t)=\mathcal V e^{-at} F_\varepsilon(t),
\qquad
R_{c,+}(z)-R_{c,-}(z)=\mathcal V D_\varepsilon(a+z).
$$

The full heat matrices agree at exactly $d-1$ distinct positive ages, all simple zeros of $F_\varepsilon$. The scalar rational function $D_\varepsilon$ has precisely the finite zeros $b_\ell$ with their prescribed multiplicities, in its complex domain away from its poles. Thus $b_\ell\ge a$ gives a physical zero at $z=b_\ell-a$. When $b_\ell=a$, the multiplicity holds in the analytic continuation through $z=0$ of the centered response. For $p\ge2$ any prescribed nonzero zero-sum port current $f$ can be used as the witness, with $f^\top\mathcal V f>0$. For $d=1$ both lists of zeros are empty.

As $\varepsilon\downarrow0$, the ordered positive matching ages converge to the ordered positive simple zeros of $P(t)/t$, where $P$ is the unique monic polynomial of degree $d$ with $P(0)=0$ and
$$
\int_0^\infty t^r e^{-b_\ell t} P(t)\,dt=0
\qquad (0\le r<k_\ell).
$$

For a single center $b_1$ of multiplicity $d-1>0$, $P(t)/t$ is the monic normalization of $L_{d-1}^{(1)}(b_1t)$. The finite-spacing resolvent zero at $b_1$ has multiplicity $d-1$ for every spacing in the construction.

**Proof.** Set
$$
Q(b)=\prod_\ell(b-b_\ell)^{k_\ell}=\sum_{j=0}^{d-1}q_j b^j,
\qquad
T_\varepsilon(b)=\prod_{j=0}^{d}(b+\varepsilon u_j),
\qquad
p_j=\prod_{i\ne j}(u_j-u_i).
$$

Since $d-1$ is even and the centers are positive, $Q(-\varepsilon u_j)>0$. Since $d$ is odd, $p_j$ has positive sign at the odd indices. Normalize the signed residues by
$$
S_\varepsilon=\sum_{j\ {\rm odd}}\frac{Q(-\varepsilon u_j)}{p_j}>0,
\qquad
w_j=\frac{Q(-\varepsilon u_j)}{p_jS_\varepsilon}.
$$

At the pole $-\varepsilon u_j$ the denominator has derivative $(-\varepsilon)^d p_j$. Partial fractions give
$$
D_\varepsilon(b)=\sum_{j=0}^{d}\frac{w_j}{b+\varepsilon u_j}
=\frac{(-\varepsilon)^d Q(b)}{S_\varepsilon T_\varepsilon(b)}.
$$

The rational function tends to zero at infinity and all its residues are nonzero. The numerator and denominator degrees differ by two, giving order two at infinity. Hence $\sum_j w_j=0$. Odd weights and absolute even weights each sum to one. These are two probability laws supported on the odd and even offset rates.

Set $F_\varepsilon(t)=\sum_j w_j e^{-\varepsilon u_jt}$. It vanishes at zero and has Laplace transform $D_\varepsilon(b)$ for $\Re b>0$. Differentiation at each $b_\ell$ is justified by integrability of $t^r e^{-b_\ell t}F_\varepsilon(t)$. The prescribed multiplicities imply the confluent orthogonality
$$
\int_0^\infty t^r e^{-b_\ell t}F_\varepsilon(t)\,dt=0
\qquad (0\le r<k_\ell).
$$

Order the test functions by blocks of equal exponent and by increasing powers within each block. Every prefix is an extended Chebyshev system on the real line. Indeed, a sum of polynomial-exponentials with distinct real exponents and polynomial degrees below the corresponding block sizes has at most $n-1$ real zeros counted with multiplicity, where $n$ is the sum of the block sizes. For the induction, divide by the exponential of one block of size $m$ and differentiate $m$ times. This annihilates that block. On each other polynomial factor the derivative acts through $(\partial_t+c)^m$, with $c$ the nonzero difference of exponents. This linear map is triangular with diagonal $c^m$ on polynomials in that block. If any other block is present, the induction bound for dimension $n-m$ applies and Rolle's theorem gives the bound for $n$. A lone block uses the polynomial zero bound. The same induction gives linear independence.

If $F_\varepsilon$ has $s<d-1$ sign changes on $(0,\infty)$, take the first $s+1$ test functions and impose a zero at each of the $s$ sign changes. The $s$ homogeneous conditions have a nonzero solution. By the zero bound its prescribed zeros are simple and exhaust its zeros on the interval. With the appropriate overall sign its product with $F_\varepsilon$ is nonnegative throughout the interval and positive on an open subinterval. The integral is finite and strictly positive, contradicting orthogonality. The $d+1$ distinct exponentials in $F_\varepsilon$ themselves give an upper bound of $d$ zeros counted with multiplicity, including the zero at $t=0$. Thus the $d-1$ positive zeros exhaust the bound and all zeros at nonnegative ages are simple. For $d=1$ the upper bound and the zero at the origin suffice.

Apply the fixed-mass physical construction of Theorem 19.1, from the archived §§3–4 cited in §19.3, to the two probability laws at rates $a+\varepsilon u_j$. The varying blocks are on the same $q$-dimensional subspace. Their eigenbases have coordinates along the visible unit vector equal to the square roots of the probability weights. Keep the stationary mode and the $p-1$ spectator modes common. The norm of $L_\pm-aP_0$ is bounded by the largest positive-rate deviation from $a$. For fixed spectator rates sufficiently close to $a$ and all sufficiently small $\varepsilon$, this bound is smaller than both $a/2$ and $a\min_{i<j}(e_0)_i(e_0)_j$. Hence the off-diagonal entries stay strictly negative, and $K_\pm=M^{1/2}L_\pm M^{1/2}$ are complete-graph stiffnesses with zero row sums and positive conductances. Compression by the physical $B$ gives the two displayed differences with the common factor $\mathcal V=g(M_B^{-1/2}h)(M_B^{-1/2}h)^\top$, using the fixed $g,h$ of Theorem 19.1. Its dipole choice gives the asserted positive quadratic factor for the prescribed current.

At $z>0$ the uncentered resolvent adds the common stationary pole, so its difference has the same factor. At $z=0$ the physical centered response is $B^\top L_\pm^\dagger B$. For $p\ge2$ the static temperature-to-current map restricted to zero-mean temperatures has inverse given by the compression of this response to $\mathbf 1_B^\perp$. For the dipole choice the quadratic measurement is nonzero wherever the scalar is nonzero and has the same vanishing order at each prescribed zero. A center at $a$ gives equality at DC of the centered responses and the static boundary maps. If no center equals $a$, the chosen current gives a strict quadratic difference at DC. For $p=1$ the DC observable here is the centered finite part, and the static temperature-to-current map is identically zero.

To pass to the limit, let $S=\sum_{j\ {\rm odd}}1/p_j$, so $S_0=Q(0)S>0$. The weights extend analytically through $\varepsilon=0$. The Taylor coefficient of $F_\varepsilon$ of order $m$ is a polynomial in $t$ of degree at most $m$. For fixed $\Re b>0$, differentiation under the Laplace integral near $\varepsilon=0$ is justified by the finite exponential sum and domination by a polynomial times a decaying exponential. By the rational formula the coefficients of orders below $d$ have zero Laplace transform. The Laplace transform is injective on polynomials since the powers $b^{-s-1}$ are independent and $\int_0^\infty e^{-bt}t^s\,dt=s!/b^{s+1}$. The coefficient of order $d$ has transform $(-1)^d Q(b)/(Q(0)S b^{d+1})$. It is $(-1)^d P(t)/(d!S)$ for
$$
P(t)=\frac{d!}{Q(0)}\sum_{j=0}^{d-1}\frac{q_j t^{d-j}}{(d-j)!}.
$$

This polynomial is monic, vanishes at zero, and its transform gives the required orthogonality. The sign-change argument applies to $P$ since polynomials are integrable against the exponentially decaying tests. With the degree bound it gives $d-1$ distinct positive simple roots. The difference of any two candidate monic polynomials is divisible by $t$ and has degree at most $d-1$. If nonzero it has at most $d-2$ positive sign changes and cannot satisfy the same orthogonality. For $d=1$ monicity and $P(0)=0$ already give uniqueness. The scaled heat $F_\varepsilon/\varepsilon^d$ converges locally uniformly to $(-1)^d P/(d!S)$. Each simple positive limiting root has a sign change in every sufficiently small bracket about it. At small $\varepsilon>0$ each bracket therefore contains a matching age, and the exact count exhausts the list. For a single center the orthogonality is that of $P/t$ against powers of $t$ of degree below $d-1$ with weight $te^{-b_1t}$. Under $x=b_1t$ this becomes the Laguerre weight $xe^{-x}$. [DLMF §18.3, Laguerre orthogonality](https://dlmf.nist.gov/18.3)

**Theorem 20.2 (Regular coefficient coordinates and sharp root stability).** Fix $\varepsilon>0$ and the offsets in Theorem 20.1. Let $\mathcal T$ be the chamber of $d-1$ strictly ordered positive ages. For monic real polynomials $Q$ of degree $d-1$, use the signed heat $F_\varepsilon$ defined by the residue formula above on the region where $Q(-\varepsilon u_j)>0$ for all $j$. Where this heat has $d-1$ positive simple zeros, its ordered ages give real analytic coordinates for the coefficients of $Q$. The inverse is the normalized cofactor calibration of Theorem 19.1 followed by monic normalization of the resolvent numerator. This inverse is defined on all of $\mathcal T$.

On a compact family of monic polynomials with all roots real and positive and bounded away from zero, the coefficient-to-age map and its inverse have uniformly bounded derivatives at the designs for all sufficiently small positive $\varepsilon$. This includes designs with repeated roots. At an interior physical center $b_0>a$ of multiplicity $k$, any sufficiently small perturbation $\Delta\mathbf t$ of the ages changes the $k$ complex roots in that cluster by at most $O(\|\Delta\mathbf t\|^{1/k})$. The bound is uniform near the fixed design for small $\varepsilon$ with the other clusters separated. The exponent is sharp for exact perturbed heat matches. At even $k$ there are perturbations with two real zeros in the cluster and perturbations with zero real zeros there. At odd $k$ the constant-polynomial perturbations used below give one real zero there.

**Proof.** For fixed spacing, the ordered simple roots of the signed heat depend analytically on the coefficients by the implicit function theorem. At any schedule in $\mathcal T$, the cofactor weights are analytic by their normalized minor formula. Their signed heat has $d$ zeros including the origin and the prescribed positive ages. The exponential zero bound makes every one simple. At large positive $t$ the sign is that of the lowest-rate residue, which is negative. The even number $d-1$ of positive sign changes gives negative sign immediately to the right of zero, so $F_\varepsilon'(0)<0$. By the expansion of the rational response at infinity this is its coefficient of $b^{-2}$. Its numerator over $T_\varepsilon$ therefore has exact degree $d-1$ and negative leading coefficient. At each pole the numerator is the residue times $T_\varepsilon'(-\varepsilon u_j)$. After division by the negative leading coefficient it is positive at every pole. Monic normalization is analytic because the leading coefficient is nonzero. For the reverse composition, the evaluation matrix of the ages together with zero has one-dimensional kernel by the exponential zero bound, so the uniquely normalized cofactor weights agree with the residue weights. This proves the inverse identities.

Near a member of the compact family the first $d$ Taylor cancellations of $F_\varepsilon$ in $\varepsilon$ hold jointly in the nearby coefficients. They use the same partial fractions identity with $S_0=Q(0)S\ne0$. Hence the scaled heat extends analytically through $\varepsilon=0$. There its positive roots are those of $P(t)/t$ from Theorem 20.1. The map from $Q$ to the monic $P/t$ has an analytic inverse near each design. The constant coefficient of $P/t$ is $d!/Q(0)$, which recovers $Q(0)$, and the other coefficients follow by reversing the factorial formula. The passage from coefficients to ordered simple roots has invertible derivative by the Vandermonde determinant. The implicit function theorem at each limiting design now gives joint analytic dependence of the ages, with invertible coefficient derivative at $\varepsilon=0$. Continuity and compactness give the uniform derivative bounds for the map and its inverse. For $d=1$ the coefficient and age spaces each consist of one point and the statements about root clusters are vacuous.

For the stability bound, a small age perturbation gives a coefficient change of order $\|\Delta\mathbf t\|$. On a neighborhood of a fixed cluster write $Q(b)=(b-b_0)^k A(b)$, where $A$ is bounded away from zero. On the circle of radius $C\|\Delta\mathbf t\|^{1/k}$, for sufficiently large fixed $C$, the polynomial perturbation is strictly smaller than $|Q|$. Rouché's theorem counts exactly $k$ roots there. The coefficient bounds and separation from other clusters give uniform constants for small spacing. To attain the exponent, replace $Q$ by $Q+\delta$ with small real nonzero $\delta$. Pole positivity and the simple positive ages persist. The coefficient coordinate maps give an age displacement comparable to $|\delta|$, and each cluster root satisfies $|b-b_0|^k |A(b)|=|\delta|$. On a sufficiently small real interval the derivative of $(b-b_0)^k A(b)$ has the sign of $(b-b_0)^{k-1}A(b_0)$ on each punctured side. Thus for even $k$ the two choices of sign of $\delta$ give two or zero real roots nearby. For odd $k$ there is one. The cluster lies inside the physical region on the real axis since $b_0>a$. The perturbed positive ages are exact heat matches of the physically realized laws. [DLMF §1.10, Rouché's theorem](https://dlmf.nist.gov/1.10)

### 20.3 Provenance and scope

This section develops the ordinary proof recorded in `port-prescribed-resolvent-zero-design-proof.txt` (SHA-256 `abfbd2916d34ff80bd493b77453dde6900fc79ba4ff39ed82eeebc10921a7283`). The fixed-mass realization and the zero-frequency boundary convention are from the ordinary construction in `port-coalescent-heat-resolvent-separation/proof.txt` (SHA-256 `8cecd5416e42b8af1159fff800b2400cadea6b25b037f291e634d164d0548893`), §§3–4, also used in §19. Theorem 19.1 calibrates residues to fixed heat ages. Here the numerator is prescribed first, and the heat ages are chosen as the positive zeros of the resulting exponential sum. The exact finite-spacing multiplicity includes the DC boundary through the centered response.

The independent review in `port-prescribed-zero-design-audit-20261130/review-result.txt` (SHA-256 `6274a2c010b3c3e4c63a3732dbe8f8fb20310c3be37ea3d8bfba08536f746fc4`) approved the ordinary proof and the coefficient stability result. Its exact replay checked the prescribed multiplicities, counted simple positive heat zeros by Sturm variations for integer-offset fixtures, and verified a double DC zero in an actual two-port pair on masses $(1,4,9,16)$ with strictly positive conductances.

Research priority for the inverse design remains unverified. Formal verification remains open.

## 追加锚（本行以下为增补区）

## 21. Boundary admittance and Erlang return transfers

**Theorem 21.1 (Boundary admittance preserves the prescribed orders).** Use the fixed-mass positive-conductance graphs of Theorem 20.1 and write their full boundary compliance and Dirichlet-to-Neumann maps as $R_\pm(z)$ and $S_\pm(z)$. For $z>0$,

$$
R_\pm(z)=\frac{\mathbf 1_B\mathbf 1_B^\top}{M_{\rm tot}z}+R_{c,\pm}(z),\qquad S_\pm(z)=R_\pm(z)^{-1},
$$

and the rank-one difference has the form

$$
R_+(z)-R_-(z)=g r(z)vv^\top,
$$

where $g>0$ and $r$ is the scalar response in the prescribed-zero construction. The Schur complement of the positive interior block makes $S_\pm$ analytic through every $z\ge0$, including the centered value at $z=0$. The inverse-difference identity gives

$$
S_+(z)-S_-(z)=-g r(z)(S_+(z)v)(S_-(z)v)^\top.
$$

For $p\ge2$, choose the dipole realization of Theorem 20.1 and use the corresponding fixed nonconstant voltage profile $v$. Then

$$
 v^\top(S_+(z)-S_-(z))v
 =-g r(z)(v^\top S_+(z)v)(v^\top S_-(z)v).
$$

Both scalar factors are positive for $z>0$ and at $z=0$ on the nonconstant voltage line. Thus the fixed-voltage admittance has exactly the prescribed nonnegative zeros with their multiplicities, and no other nonnegative zero. Its order agrees with the matrix order. The sharp $1/k$ age-to-zero stability exponent of Theorem 20.2 therefore transfers to this physical boundary measurement.

For one port, write $R_\pm(z)=A/z+h_\pm(z)$ with $A=1/M_{\rm tot}$ and $h_\pm$ analytic at zero. Then

$$
S_\pm(z)=\frac{z}{A+zh_\pm(z)}.
$$

If $r$ has order $k$ at zero, the scalar one-port admittance difference has order exactly $k+2$ and leading coefficient $-g v^2M_{\rm tot}^2$ times the leading coefficient of $r$. A fixed voltage quadratic measurement contributes the additional factor $v^2$, hence the leading factor is $-g v^4M_{\rm tot}^2$. The centered multiport response and the one-port admittance consequently have distinct DC orders.

**Theorem 21.2 (Erlang return experiments on the same graphs).** Let $i$ be a labelled port and start the reversible continuous-time chain with generator $-M^{-1}K_\pm$ at $i$. Its stationary law is $\pi_j=m_j/M_{\rm tot}$, and the return probability is

$$
 p_\pm(t)=\bigl(e^{-tM^{-1}K_\pm}\bigr)_{ii}=m_iH_\pm(t)_{ii}.
$$

The difference $p_+(t)-p_-(t)$ is a nonzero constant multiple of the scalar heat difference and has Laplace transform $C r(z)$, with $C=m_i g v_i^2>0$. Let the independent clock have Erlang shape $h\ge1$ and rate $z>0$. If only the return indicator is recorded, its two Bernoulli means differ by

$$
\delta_h(z)=C\frac{(-1)^{h-1}z^h r^{(h-1)}(z)}{(h-1)!}.
$$

At a positive prescribed zero of order $k$, shapes $1,\ldots,k$ give identical hidden-clock experiments and shape $k+1$ is the first separator. For $1\le h\le k+1$, the mean difference has order $k-h+1$ in the displacement from that zero. At a DC zero of order $k$, put $s=\max(h,k+1)$. As $z\downarrow0$, the hidden Bernoulli difference has exact order $s$, and its squared one-copy Hellinger distance is $\Theta(z^{2s})$.

For equal priors and $Nz^{2s}\to\tau\in[0,\infty)$, the optimal $N$-trial error converges to

$$
\Phi\!\left(-\frac{|\kappa|\sqrt{\tau}}{2\sqrt{\pi_i(1-\pi_i)}}\right),
$$

where $\delta_h(z)=\kappa z^s+O(z^{s+1})$ and $\Phi$ is the standard normal distribution function. The finite positive-$\tau$ case follows from the triangular-array likelihood-ratio central limit theorem. The endpoints follow from product affinity and the Hellinger comparisons.

If the clock duration is recorded with the return indicator, the squared one-copy Hellinger distance satisfies

$$
 z^{-h}H^2\longrightarrow \frac1{(h-1)!}\int_0^\infty t^{h-1}D(t)\,dt,
$$

where $D(t)$ is the squared Hellinger distance between the two conditional return Bernoulli laws. The integral is finite and positive. If $Nz^h\to\tau\in(0,\infty)$, the full experiment converges in total variation to the marked Poisson point-process experiment with intensities

$$
\nu_\pm^\tau(dt,\{1\})=\frac{\tau t^{h-1}p_\pm(t)}{(h-1)!}\,dt,qquad
\nu_\pm^\tau(dt,\{0\})=\frac{\tau t^{h-1}(1-p_\pm(t))}{(h-1)!}\,dt.
$$

Its limiting optimal error is $[1-\operatorname{TV}(\mathcal M_+^\tau,\mathcal M_-^\tau)]/2$, strictly between zero and one half. The finite-window binomial-to-Poisson limit, the exponentially small high-age truncation, and the common age marginal identify the full likelihood. Consequently the sharp slow-rate sample orders are $z^{-2\max(h,k+1)}$ for hidden return indicators and $z^{-h}$ when the clock is observed. These are experiments on the same two fixed positive graphs, with only the independent clock observation changed.

**Theorem 21.3 (Laguerre displaced-parity transfer).** For $m\ge1$ and $j\in\{1,3\}$, restrict to levels $m,m+1,m+3$ and define

$$
\rho_{j,\pm}=I_3/3\pm\eta(|m\rangle\langle m+j|+|m+j\rangle\langle m|),\qquad 0<\eta<1/3.
$$

At real displacement $\alpha=\sqrt{x}/2$, the displaced-parity contrast is

$$
C_j(x)=\frac{8\eta(-1)^m}{\pi}\sqrt{\frac{m!}{(m+j)!}}e^{-x/2}x^{j/2}L_m^{(j)}(x).
$$

The plus-outcome probability difference is $(\pi/4)C_j(x)$. At a positive simple root $x_i$ of $L_m^{(1)}$,

$$
 x_iL_m^{(3)}(x_i)=-(x_i+2)(L_m^{(1)})'(x_i),
$$

and hence

$$
 C_3(x_i)=-\frac{x_i+2}{\sqrt{(m+2)(m+3)}}C_1'(x_i).
$$

The third-neighbor pair is therefore distinguished at every adjacent-coherence root, with the sign fixed by the adjacent radial slope. In the physical heat construction with $m=2q-2$, a repeated shifted center and offsets $c+\varepsilon v_j$ of fixed arithmetic mean give, with $V=\sum_jv_j^2$ and $B=b+c$,

$$
 C_1(Bt_i(\varepsilon))
 =-\frac{\varepsilon^2Vx_i}{2B^2\sqrt{(m+2)(m+3)}}C_3(x_i)+O(\varepsilon^3).
$$

Thus the exact Laguerre coefficient and the strict age-spreading correction are transported to an actual parity probability on a fixed finite Fock support. The density pairs are positive states, and the physical graph spacings remain in the positive-conductance regime for sufficiently small $\varepsilon$.

### 21.4 Provenance and scope

This section develops the ordinary proofs `port-prescribed-zero-boundary-admittance-proof.txt` (SHA-256 `6809d8ac42f4b3ee627ca475d8b138a92db062eb09923089b25535bad04740ad`), `port-prescribed-zero-erlang-statistical-transfer-proof.txt` (SHA-256 `d30ff119a288075ce8db46f4f2d51fb89e9cafcd3cdbcc801e5caf0327410703`), `port-erlang-statistical-limit-experiments-proof.txt` (SHA-256 `28db4a94ea604c4080fec377fb7a1b05137fdcd9c9f8aface18dcce9ec7e0fea`), and `port-laguerre-displaced-parity-transfer-proof.txt` (SHA-256 `95ccb3c357e6c10e09849fd1641172dc644be058493c25dfb7a754325ba5d0ab`). The age monotonicity and Laguerre coefficient ingredients are from `port-prescribed-zero-age-monotonicity-proof.txt` (SHA-256 `157140daa972defc7b84190dab3da0e72ce26ea82d785983da303f507efead86`). The boundary repair and both transfers were independently reviewed under terminal flight `6b0d4f08c12eedf010d2b3c9` with verdict `approve`, which checked the one-port $v^4$ and matrix-entry $v^2$ factors, the hidden Gaussian limit, the full marked Poisson limit, and the parity coefficient replay. Formal kernel verification, Blueprint coverage, and authoritative proof receipts remain open. General matrix-fibre stability remains outside this scalar rank-one transfer.
## 22. Hidden Hodge classes and sharp supplementary heat sensing

**Theorem 22.1 (Positive weighted graphs with identical complete port heat).** Fix $k\ge2$ labelled hidden vertices of mass $m>0$ and a nonempty set of labelled ports of fixed positive masses. Link each hidden vertex to port $p$ by a conductance $a_p>0$. Fix the external edges and grounds, with a common hidden ground $g\ge0$ and enough grounding for positive definite thermal stiffness. Add any simple hidden graph $G$ with strictly positive conductance on every present edge. The full port heat and resolvent matrices are independent of $G$, while adding one hidden edge increases the first Betti number and the dimension of the degree-one Hodge kernel by one.

**Proof.** Let $M$ be the capacity matrix, $K$ the grounded stiffness, and $T=M^{-1/2}KM^{-1/2}$. The hidden block is $\lambda I+L_G/m$, where $\lambda=(g+\sum_p a_p)/m$, and each port-to-hidden row is constant. The space spanned by the port coordinates and the constant hidden vector reduces $T$, with a restriction independent of $G$. Its orthogonal complement $W=\mathbf 1_{\rm hidden}^{\perp}$ in the hidden coordinates reduces $T$ with restriction $\lambda I_W+L_G|_W/m$. The physical heat matrix $M^{-1/2}e^{-tT}M^{-1/2}$ and resolvent $M^{-1/2}(bI+T)^{-1}M^{-1/2}$ therefore have common port blocks for all $t\ge0$ and $b\ge0$, including the steady response at $b=0$. The ungrounded graph of edges between vertices is connected. Grounds are reservoir terms and contribute no 1-cells. On the graph complex with no faces, $b_1=|E|-|V|+1=\dim\ker\Delta_1$.

**Theorem 22.2 (Exact one-time identification and minimal coordinate count).** In Theorem 22.1, assume known masses and known calibration of the external conductances, fixed external edges and grounds, determining the visible restriction and $\lambda$. At any single known $t>0$, the full heat block on the ports and any $k-1$ hidden vertices, with current injection and temperature observation at each measured coordinate, determines $L_G$ and hence all hidden edges and conductances. With at most $k-2$ hidden coordinates there are graphs with different $b_1$ and identical heat and resolvent on the measured coordinates at every time and parameter.

**Proof.** The projected sensor coordinates $e_j-\mathbf1/k$ form a basis of $W$. A linear combination of the original coordinate vectors that projects to zero would have to be constant and vanish at the omitted vertex. Undo the known mass factors and subtract the known visible contribution to obtain the matrix $C$ of heat pairings in that basis. If $B$ is its Gram matrix, the operator matrix in the projected basis is $B^{-1}C$. In the orthonormalized basis it is $B^{-1/2}CB^{-1/2}$, to which the unique Hermitian logarithm applies. Multiplying this logarithm by $-1/t$ recovers $T|_W$. Subtract the known $\lambda I_W$, multiply by $m$, and extend by $L_G\mathbf1=0$.

For the lower bound, choose two unobserved vertices $u,v$ and compare an empty hidden graph with the hidden edge $\{u,v\}$ of conductance $c>0$. The perturbation of $T$ is $(c/m)(e_u-e_v)(e_u-e_v)^\top$. It changes only the reducing line spanned by $e_u-e_v$ because the baseline on $W$ is scalar. All sensed coordinates are orthogonal to that line. The Betti numbers differ by one. Either endpoint sensor gives the diagonal difference $(e^{-t(\lambda+2c/m)}-e^{-t\lambda})/(2m)$, strictly negative at every positive time.

**Theorem 22.3 (Sharp adaptive minimax error for coordinate sensors).** In the experiment of Theorem 22.2, distinguish the empty hidden graph from a single hidden edge of fixed known conductance $c>0$ at an unknown pair fixed before the strategy's private seed. A strategy can choose up to $s$ hidden coordinates adaptively and read exact heat matrices on the measured vertices. For $0\le s\le k$, let $a=\binom{k-s}{2}/\binom{k}{2}$, with $\binom j2=0$ for $j<2$. The infimum of the maximum of the false positive probability and the individual false negative probabilities is $a/(1+a)$.

**Proof.** For a fixed seed, run the strategy under the null and record the distinct selected hidden coordinates. A uniformly chosen alternative pair avoids that set with conditional probability at least $a$. When the pair avoids it, the transcript agrees with the null at each step by the invisible line in Theorem 22.2, including every adaptive choice. If the null false positive probability is $r_0$, the average alternative false negative probability is at least $a(1-r_0)$. Some fixed pair has at least that error, so the risk is at least $\max\{r_0,a(1-r_0)\}\ge a/(1+a)$. For attainment choose a uniform $s$-subset and check the calibrated endpoint diagonal signal at one positive time. Report an edge if the signal appears. Otherwise report an edge with probability $a/(1+a)$. Every fixed pair is missed with probability $a$, giving false positive and individual false negative probabilities both equal to $a/(1+a)$.

**Theorem 22.4 (First heat coefficient of a grounded cut).** Let $T$ be positive definite normalized physical stiffness, with nonpositive off-diagonal entries, and retain a set $S$ using the principal submatrix $T_S$. The retained capacities stay fixed and links to removed vertices become grounds of the same conductance. If $v\in S$ has graph distance $d<\infty$ to $S^c$, define

$$
C_v=\sum_{\substack{u\in S^c\\ \operatorname{dist}(v,u)=d}}
\left(\sum_{\gamma:v\to u\ \mathrm{shortest}}\ \prod_{ij\in\gamma}(-T_{ij})\right)^2.
$$

The full minus cut normalized diagonal heat has first nonzero derivative $C_v>0$ at order $2d$. The physical current-to-temperature difference has first unequal derivative $C_v/m_v$ and coefficient $C_v/(m_v(2d)!)$ multiplying $t^{2d}$. Every positive-time diagonal heat reading at $v$ distinguishes the two systems.

**Proof.** Choose $c_0$ so $A=c_0I-T$ is entrywise nonnegative. The normalized diagonal difference is

$$
e^{-c_0t}\sum_{n\ge0}\frac{t^n}{n!}\bigl((A^n)_{vv}-(A_S^n)_{vv}\bigr).
$$

The bracket sums weights of closed walks that leave $S$. All terms below $2d$ vanish. At $2d$ the walk reaches a nearest removed vertex and returns along a shortest path. Both legs have positive normalized bond weights and no intervening removed vertex. Summing independently over the legs yields $C_v$. All later brackets are nonnegative, and the physical mass factors at $v$ multiply the difference by $1/m_v$. For a path with one terminal vertex removed, the formula reduces to the squared normalized bond product.

**Theorem 22.5 (Arbitrary deterministic linear sensors).** In the calibrated family, matched spatial input and output profiles whose projected hidden span has dimension less than $k-1$ cannot identify $b_1$ or $L_G$, even from all heat and resolvent measurements on that span. This applies to deterministic adaptive strategies. A projected spanning family suffices by the same one-time reconstruction as in Theorem 22.2.

**Proof.** Project the profiles after multiplying by $M^{-1/2}$, which scales the hidden coordinates uniformly. Pick a nonzero real $w\in W$ orthogonal to the projected sensed span. Start with a complete hidden graph of common weight $a_0>0$, whose Laplacian is $ka_0 I_W$ on $W$. Perturb it to $L_G+\tau ww^\top$, preserving row sums. If any off-diagonal product $w_iw_j$ is positive, use the smallest positive threshold $a_0/(w_iw_j)$. Otherwise, the zero sum implies that exactly one coordinate is positive and one is negative. Use their negative threshold $a_0/(w_iw_j)$. In either case every off-diagonal remains nonpositive and at least one edge disappears. The remaining conductances are positive and the external links keep the physical graph connected. The change of $T$ is confined to the reducing line of $w$, invisible to the measured profiles. The two Betti numbers differ by the number of vanished edges. For deterministic adaptive selection, take the span on the baseline transcript and replay it on the perturbed network.

**Theorem 22.6 (Sharp single-time stability).** Compare two calibrated networks from Theorem 22.1 using the same $k-1$ hidden coordinates. Suppose both restrictions to $W$ have spectrum at most $h>\lambda$ and let $\delta$ be the operator norm of their difference in the actual measured heat block at time $t>0$. Then

$$
\|L_G-L_{G'}\|\le \frac{m^2 k e^{th}}{t}\,\delta.
$$

The constant is sharp for every fixed $t>0$ and is minimized at $t=1/h$.

**Proof.** Write $U$ for the matrix of projected hidden coordinate vectors, with $U^\top U=I-\mathbf1\mathbf1^\top/k$ and least eigenvalue $1/k$. The port and cross differences vanish. The hidden measured difference is $(1/m)U^\top(e^{-tT_W}-e^{-tT'_W})U$, so the norm of the difference on $W$ is bounded by $mk\delta$. Both heat spectra are bounded below by $e^{-th}$. The resolvent identity in the integral formula for the matrix logarithm bounds its difference by $e^{th}$ times the heat difference, since $\int_0^\infty(e^{-th}+s)^{-2}\,ds=e^{th}$. Divide by $t$ and multiply by $m$ to recover the claimed bound.

Choose a positive uniform complete hidden graph with $T_W=hI_W$ and a unit vector $w$ satisfying $\|U^\top w\|^2=1/k$. Replace the restriction by $hI_W-\varepsilon ww^\top$. Small positive $\varepsilon$ preserves every positive hidden conductance and the spectral cap. The measured difference has norm $e^{-th}(e^{t\varepsilon}-1)/(mk)$ and the Laplacian difference has norm $m\varepsilon$. Their ratio tends to the stated constant. Differentiating $e^{th}/t$ gives the optimal sampling time.

**Theorem 22.7 (Isospectral bounded-degree Hodge witnesses).** For $k\ge3$, use either a unit-weight path or a triangle of weights $1/3,1/3,4/3$ on three hidden twins, with all other hidden edges absent. The networks have identical full thermal spectra and port heat, and their ordinary weighted degree-zero graph spectra after removal of the grounds agree. The degree-one heat traces differ by one at every $t\ge0$. There are such pairs on $4n$ vertices of maximal physical degree five and conductance floor $1/3$, with a common trunk of $n$ ports, thermal gap at least one after adding unit grounds, and a degree-one heat trace difference of $n$ at every $t\ge0$.

**Proof.** For three weighted vertices the two eigenvalues other than the constant mode have sum $2(a+b+c)$ and product $3(ab+bc+ca)$, by the trace and the principal minors. Both choices give hidden spectra $0,1,3$, so their restrictions to $W$ have the same spectrum after the common shift and scaling. Their visible restriction is shared. This argument also applies upon removing the reservoir terms. For the ungrounded graph, let $B$ be the oriented incidence matrix and take $D=M^{-1/2}B\operatorname{diag}(\sqrt{c_e})$ for edge conductances $c_e$. The Hodge matrices $DD^\top$ and $D^\top D$ have identical positive spectra in each graph by singular-value decomposition. The extra triangle edge increases $b_1$ by one, so the two degree-one heat traces differ by exactly one from the zero modes.

For the family indexed by $n\ge1$, use a path of $n$ ports and attach to each port a fresh triple by three links of conductance one. Use the path on each triple in the first network and the triangle on each in the second, with all masses one. The trunk and the constant vector of each triple form the shared visible subspace. Its complement is a direct sum of the two-dimensional hidden spaces of the triples, with equal spectra on each summand. This proves equality of degree-zero spectra and all trunk port heat, with both equalities preserved after adding unit grounds everywhere. The degree bound follows from at most two trunk neighbors and three attached neighbors. The triangle network has exactly $n$ more edges, hence $n$ more degree-one zero modes, and the positive degree-one spectra agree by the incidence identity. The trace difference per vertex is $1/4$ at every time and volume, so it persists in both the volume and long-time harmonic projection limits.

## 22.8. Sources and review

The ordinary proof is recorded in §1–8 of `port-hidden-hodge-minimal-sensors-proof.txt` (SHA-256 `2af302bfa4c2bca849bb55833c1e2e596ad037bcdf20fc4c10d644c3a6ef60eb`). The independent review `port-hidden-hodge-minimal-sensors-01a1da1d-20261130`, attempt 1, approved the audited input (SHA-256 `5774e0884138aae98a45d6e6a41106d0fe59d7d822fe3efda03e4c00c6e6865d`). The publication input includes the review's three clarifications on calibration and the Hermitian logarithm, the retained capacity factor of the grounded cut, and the weighted incidence normalization. The review also replayed a two-port rational fixture and the leading grounded-cut coefficient.

The visible restriction uses external equitable partition observability, and the unseen single-edge perturbation uses the weighted twin-difference eigenline. For related inverse heat results, Blåsten, Isozaki, Lassas and Lu prove reconstruction under geometric and visibility hypotheses and give an isospectral counterexample with interior spectral data in Appendix A. Their unit-weight example has equal edge counts and hence equal first Betti numbers. [O’Clery, Yuan, Stan and Barahona](https://doi.org/10.1103/PhysRevE.88.042805) · [Schaub et al., §§II–III](https://arxiv.org/abs/1608.04283) · [Monterde, Lemma 2.9 and §5](https://arxiv.org/abs/2111.01265) · [Blåsten et al., Theorems 1.3 and 1.8 and Appendix A](https://arxiv.org/abs/2107.00494)

The grounded-cut expansion uses the distance order and shortest-path weights of finite-graph short-time heat expansions. The Hodge comparison uses the standard weighted incidence decomposition. The archive's four-port realization is a related exact port reduction. The preceding positive complete-network research on labelled conductances also attains the numerical threshold $k-1$ in its all-time cross-observation experiment. [Keller et al.](https://doi.org/10.1112/blms/bdw054) · [Steinerberger](https://arxiv.org/abs/1801.02183) · [Schaub et al., §3](https://arxiv.org/abs/2101.05510) · [FourPortHeatRealization](https://github.com/the-omega-institute/trureturing/blob/2980280746951a5c0ea660a4b67aa4d735e6b6ff/D5/S3/Combinatorics/SpectralGraph/FourPortHeatRealization.lean)

Formal coverage for Theorems 22.1–22.7 remains outstanding.

## 追加锚（本行以下为增补区）

## 23. Centered fifth-order readout on the Laguerre triangle

Use one labelled port and two hidden vertices with all three masses equal to one. Fix the reference edge conductance at $a/3$ for $a>0$. At shift $z\ge0$, let $b=a+z$ and take the two positive sampling ages $(3-\sqrt{3})/b$ and $(3+\sqrt{3})/b$. The two complete graphs use rates $(a+\varepsilon,a+3\varepsilon)$ and $(a,a+2\varepsilon)$ on the centered subspace. Their actual conductances stay positive for $0<\varepsilon<a/18$. The port impulse measurements agree at the two ages and at time zero.

The normalized scalar coefficient is $-15/(4b^6)$ and the squared port projection onto the centered plane multiplies it by $2/3$. At DC the centered coefficient is $-5/(2a^6)$. This verifies the fixed unit-mass triangle instance of the exceptional order in §19. The companion Lean results prove the factorial Laplace numerator and its Laguerre factorization. [Frozen Lean source](https://github.com/the-omega-institute/trureturing/blob/b2066a62ede12559787e5413822f71a844e241bc/D5/S3/Analytic/Interpolation/PortExceptionalCenterOrder.lean) · [Blueprint](https://github.com/the-omega-institute/trureturing/blob/b2066a62ede12559787e5413822f71a844e241bc/Blueprint/D5/S3/Analytic/Interpolation/PortExceptionalCenterOrder.md)

**Theorem 23.1 (Centered port coefficient for the Laguerre triangle).** Let $C_+(a,b,z,\varepsilon)$ and $C_-(a,b,z,\varepsilon)$ be the centered inverses of the two constructed stiffnesses shifted by $z$, with the stationary mode assigned zero. When $b=a+z>0$, as $\varepsilon$ decreases to zero through positive values, the difference of their $00$ entries divided by $\varepsilon^5$ tends to $-5/(2b^6)$.

## 24. Scalar barycentric identities for nonuniform pole offsets

The scalar identities provide the reciprocal algebra used in §§19–20. They concern finite weights, polynomial moments, and affine reciprocal sums. The general physical heat construction, crossing count, and inverse-design theorem have further formal obligations. [Frozen Lean source](https://github.com/the-omega-institute/trureturing/blob/0236d99cee28ad16c59ed8f93888d75ffb751cca/D5/S3/Analytic/Interpolation/PortSpacingReciprocal.lean) · [Blueprint](https://github.com/the-omega-institute/trureturing/blob/0236d99cee28ad16c59ed8f93888d75ffb751cca/Blueprint/D5/S3/Analytic/Interpolation/PortSpacingReciprocal.md)

For a finite index set $S$ and real offsets $u_i$ distinct on $S$, use $w_j=\prod_{i\in S\setminus\{j\}}(u_j-u_i)^{-1}$.

**Theorem 24.1 (Affine reciprocal partial fraction).** Suppose $S$ is nonempty and $b+\varepsilon u_j\ne0$ for every $j\in S$. With $d=|S|-1$, the sum $\sum_{j\in S}w_j/(b+\varepsilon u_j)$ equals $(-\varepsilon)^d/\prod_{j\in S}(b+\varepsilon u_j)$. The identity includes $\varepsilon=0$.

**Theorem 24.2 (Top-degree barycentric moments).** For every natural number $k<|S|$, the sum $\sum_{j\in S}w_j u_j^k$ equals $1$ if $k=|S|-1$ and $0$ otherwise.

**Theorem 24.3 (Affine reciprocal with polynomial numerator).** Suppose $S$ is nonempty, $Q$ is a real polynomial of degree at most $d=|S|-1$, and $b+\varepsilon u_j\ne0$ for every $j\in S$. Then $\sum_{j\in S}w_j Q(-\varepsilon u_j)/(b+\varepsilon u_j)$ equals $(-\varepsilon)^d Q(b)/\prod_{j\in S}(b+\varepsilon u_j)$.
## 追加锚（本行以下为增补区）

## 25. Causal Gaussian recovery on a four-vertex mass window

The graph has four unit-mass vertices indexed from $0$ to $3$. Let $M>0$, $0<\gamma\le M/256$, $0<q\le\gamma^2/M$, and $\lambda=M/8$. Write $b=e_0$, $x=(-3,0,1,2)/\sqrt{14}$, and let $P$ be orthogonal projection onto $\mathbf 1^\perp$. In the centered orthonormal basis
$z_0=Pb/\|Pb\|_2$, $u=(0,1,-2,1)/\sqrt6$, $h_0=(0,-1,0,1)/\sqrt2$, the plus Laplacian has matrix

$$
\begin{pmatrix}
\lambda & -\sqrt2\gamma & 0\\
-\sqrt2\gamma & \lambda-\gamma/2 & q\\
0 & q & \lambda+\gamma/2
\end{pmatrix}.
$$

It vanishes on $\mathbf 1$. The minus Laplacian is its conjugate under $U=I-2uu^\top$, which fixes $\mathbf 1,b,x$. Each Laplacian differs from $\lambda P$ by an operator of norm at most $4\gamma+q<M/32$. The off-diagonal entries of $\lambda P$ are $-M/32$, so every conductance is strictly positive in both graphs. The centered spectra lie in $[3M/32,5M/32]$. [Four-vertex graph construction](https://github.com/the-omega-institute/trureturing/blob/642b411342f6ffa318e33121e42aca22243f0b0b/D5/S3/Observer/Linear/FourVertexPortPulses.lean#L52)

**Theorem 25.1 (Causal Gaussian minimax risk with a mass bound).** For either graph let $k(t)=e^{-tL}b$ and take a nonnegative source temperature $p$ in $K=\{p\ge0:m_0\le\mathbf 1^\top p\le H\}$, with $H>0$, $0\le m_0\le H$, and $w=H-m_0$. The target is $x^\top p$. At each query of age $t_i\in[0,T]$, $T>0$, observe

$$
Y_i=k(t_i)^\top p+e(t_i)+\sigma Z_i.
$$

The graph label, the state and the single Borel curve $e$, with $|e(t)|\le\delta$, are fixed before the independent private seed. The independent standard Gaussians $Z_i$ are independent of the seed and fresh at every query, including repeats. The graph label may be known or unknown within the given pair. A policy can choose ages measurably from the seed and past observations, repeat ages, and stop after at most $N$ observations. Write $R_N$ for the minimax expected absolute error over these policies and fixed admissible inputs. The stationary part of the raw port response is determined by the physical mass. Both $\delta$ and $\sigma$ may be zero.

Let $u_j=(-L)^j Pb/j!$ and let $n$ be the unit centered normal to $u_1,u_2$ oriented by $c=n^\top u_3>0$. Put

$$
\begin{aligned}
h&=MT,& A&=x^\top n,& \mu&=-b^\top n,&
\kappa&=4\mu,& v&=n+\mu\mathbf 1,\\
J(y)&=\max\left\{\sum_i(y_i)_+,\sum_i(-y_i)_+\right\}.
\end{aligned}
$$

The quantities $A,c,\mu$ are positive and common to both labels. Write $J_*=J(v)$ for a known label and $J_*=\min(J(v_+),J(v_-))$ for an unknown label. Define

$$
D=\min\{H/J_*,w/\kappa\},\qquad
\xi=\frac{\delta+\sigma/\sqrt N}{cT^3}.
$$

For every $N\ge4$ and all sufficiently small $h>0$, there are absolute positive constants $C_1,C_2$ such that

$$
C_1\max\{\min(H,h\xi),\min(D,\xi)\}
\le R_N\le
C_2\max\{\min(H,h\xi),\min(D,\xi)\}.
\qquad\text{(25.1)}
$$

For $d,B,s\ge0$, let $\rho(d,B,s)$ be the scalar minimax absolute-error risk for estimating $a\in[-d/2,d/2]$ from one reading $a+\beta+sZ$. Here $|\beta|\le B$ is fixed before the independent standard Gaussian $Z$ and any estimator randomization. In particular $\rho(0,B,s)=0$ and $\rho(d,B,0)=\min(d/2,B)$.

For the sharp formula assume $D>0$, fix $0<Z_0<\infty$, and impose the relative noise window $\xi\le Z_0D$. Choose ages $Ts_i$ whose normalized nodes are within $\eta$ of $(0,1/4,3/4,1)$. Use positive integer counts $N_i$ summing to $N$, with $\pi_i=N_i/N$ bounded below by an absolute positive constant, and write $b_N=\max_i|\pi_i-(1,2,2,1)_i/6|$. For sufficiently small $h+\eta+b_N$,

$$
R_N=A\,\rho\!\left(D,\frac{32\delta}{cT^3},\frac{32\sigma}{\sqrt N\,cT^3}\right)
 + O_{Z_0}\!\left(D(\sqrt h+\eta+b_N)\right).
\qquad\text{(25.2)}
$$

The error is additive and uniform as the positive couplings and the relative width $w/(\kappa H)$ vary together, including arbitrarily small positive relative widths. The upper bound uses these fixed nodes and counts. Both bounds apply on a Borel age grid containing the nodes. For (25.1) it suffices that $\eta$ be small and the four counts be bounded below by an absolute fraction of $N$. The lower bounds allow every age in $[0,T]$. Counts can be rounded with $b_N=O(1/N)$, and $b_N=0$ when $N$ is a multiple of six and the ideal allocation is used. At exact mass $w=0$, (25.1) gives the quadratic scale $\min(H,h\xi)$.

**Proof.** Set $S=L|_{\mathbf 1^\perp}/M$, $a_0=Pb$, $a_j=u_j/M^j$ for $j\ge1$, and $\bar c=c/M^3$. Write the characteristic polynomial of $S$ as $X^3-s_1X^2+s_2X-d$, so $d$ is bounded below and the coefficients are absolutely bounded. Cayley–Hamilton gives

$$
a_3=-\tfrac d6a_0-\tfrac{s_2}{6}a_1-\tfrac{s_1}{3}a_2.
\qquad\text{(25.3)}
$$

In plus coordinates $(z_0,u,h_0)$ the oriented normal is proportional to $(-\sqrt2\gamma q,-\lambda q,Q)$, where $Q=\lambda^2-\lambda\gamma/2-2\gamma^2>0$. The normalization factor is $\sqrt{Q^2+q^2(\lambda^2+2\gamma^2)}$. Since $x^\top h_0=1/\sqrt7$, $x^\top u=0$ and $x^\top z_0<0$, it follows that $A\asymp1$. Also $\mu\asymp(\gamma/M)(q/M)$, and (25.3) gives $\bar c=d\mu/6$. Reflection preserves these pairings. The matrix with columns $a_0,a_1,a_2$ is triangular in the displayed centered basis. Its diagonal entries have magnitudes of orders $1,\gamma/M,\gamma q/M^2$, its entry in row $u$ and column $a_2$ is $O(\gamma/M)$, and the other entries are bounded. Back substitution therefore bounds its inverse by $C/\bar c$ uniformly.

The four dual vectors $V_j$ to $(b,a_1,a_2,a_3)$ are scaled so that each diagonal pairing is $\bar c$. Invertibility follows from (25.3). In particular $V_0=\bar c\mathbf 1$ and $V_3=v$. For $j\ge1$, the $a_0$ pairing is $O(\bar c)$ by (25.3), the centered part is $O(1)$ by the centered inverse, and its constant shift is the negative of that $a_0$ pairing since $b^\top V_j=0$. Thus all four vectors are bounded in $\|y\|_*=\max(\|y\|_\infty,|\mathbf 1^\top y|/\kappa)$. For $r\in[0,1]$ let $B_j(r)=k(Tr)^\top V_j/(\bar c h^j)$. Then

$$
B_0(r)=1,\qquad B_j(r)=r^j+O(h^{4-j})\quad (1\le j\le3).
\qquad\text{(25.4)}
$$

Indeed the first three powers of $-S$ applied to $Pb$ have coordinates $e_1,2e_2,6e_3$ in the basis $a_1,a_2,a_3$. All higher powers have coordinates bounded by $C^\ell$ at power $\ell$ by the characteristic recurrence. The exponential remainder after degree three in that basis is $O(h^4)$, and pairing with the dual vectors yields (25.4) uniformly even as either coupling tends to zero.

For the physical domain,

$$
K-K=\{y:J(y)\le H,\ |\mathbf 1^\top y|\le w\}.
$$

Necessity follows from nonnegativity and the mass bounds. For sufficiency, add the same nonnegative vector of mass $H-J(y)$ to the positive and negative parts of $y$. The resulting endpoint masses are $H$ and $H-|\mathbf 1^\top y|$. Hence for a direction $d'$ of positive mass, the maximum chord length in units of $d'$ is $\min(H/J(d'),w/(\mathbf 1^\top d'))$, with both endpoints attained.

For an unknown label we can work in plus coordinates, where the domain is $K\cup UK$. The following coordinate margin bounds chords whose endpoints come from different labels. With $B=4\gamma q/\sqrt3$, $E_0=\lambda q/\sqrt3$, and $F=\sqrt2\sqrt{Q^2+q^2(\lambda^2+2\gamma^2)}$, the normal and its reflection give

$$
\begin{aligned}
Fv_+&=(0,-Q+B-E_0,\ B+2E_0,\ Q+B-E_0),\\
Fv_-&=(0,-Q+B+E_0,\ B-2E_0,\ Q+B+E_0).
\end{aligned}
$$

The bounds $B/E_0\le1/8$ and $E_0/Q<1/1000$ follow from the parameter range. The positive-part sums dominate by positivity of the mass and equal $(Q+2B+E_0)/F$ and $(Q+B+E_0)/F$, respectively. In either physical label, $(3/2)(-v_1)>(5/4)\max(J(v_+),J(v_-))$, where $v_1$ is the coordinate at vertex $1$.

On the four nodes use the inner product weighted by $\pi_i$. Project the sampled column $B_3$ orthogonally onto the three columns of $B_0,B_1,B_2$, with coefficients $\ell_0,\ell_1,\ell_2$. They are uniformly bounded because (25.4) and separated nodes give uniformly invertible Gram matrices when the weights are bounded below. Define the function and direction

$$
R(r)=B_3(r)-\sum_{j=0}^2\ell_j B_j(r),\qquad
d_T=V_3-\sum_{j=0}^2 h^{3-j}\ell_j V_j.
$$

Set $L_1=\sum_i\pi_i|R(s_i)|$, $L_2^2=\sum_i\pi_iR(s_i)^2$, and $L_\infty=\max_{0\le r\le1}|R(r)|$. Then $k(Tr)^\top d_T=cT^3R(r)$ on the whole interval. Full Vandermonde rank gives a uniform positive lower bound on $L_2$, and all three norms are bounded above. Also $\|d_T-v\|_*=O(h)$. Consequently $A_T=x^\top d_T=A(1+O(h))$ and $m_T=\mathbf 1^\top d_T=\kappa(1+O(h))>0$. In the unknown-label experiment $d_T$ is in common plus coordinates, so its physical version in the minus label is $Ud_T$, with the same $A_T,m_T$. Use $J_T=J(d_T)$ in a known label and $J_T=\min(J(d_T),J(Ud_T))$ in common plus coordinates. Then

$$
D_T=\min\{H/J_T,w/m_T\}=D(1+O(h)).
$$

At the ideal nodes and allocation the residual is the monic Chebyshev polynomial $P_3(r)=T_3(2r-1)/32=r^3-3r^2/2+9r/16-1/32$, where $T_3(y)=4y^3-3y$. Its sampled values are $(-1,1,-1,1)/32$, with signed weighted moments of orders zero, one and two equal to zero. Each of the three norms is $1/32$. The formula for the projection in terms of the Gram inverse, (25.4), and the node and weight displacements give the uniform bound

$$
L_1,\ L_2,\ L_\infty=1/32+O(h+\eta+b_N).
\qquad\text{(25.5)}
$$

Write each state as $p=z+a d_T$ with $z$ in the span of $V_0,V_1,V_2$. The projection of the node means onto the three lower columns yields an estimate $\widehat z=z+E$ by inversion in those columns. The orthogonal statistic from the same means $\overline Y_i$ is

$$
\begin{aligned}
X&=\frac{\sum_i\pi_iR(s_i)\overline Y_i}{cT^3L_2^2}
   =a+\beta_e+s_T Z,\\
|\beta_e|&\le\frac{\delta L_1}{cT^3L_2^2},&
s_T&=\frac{\sigma}{\sqrt N\,cT^3L_2},&
\mathbb E\|E\|_*&\le C h\xi.
\end{aligned}
\qquad\text{(25.6)}
$$

The Gaussian parts of $\widehat z$ and $X$ are independent, because the noise covariance after multiplying each node mean by $\sqrt{\pi_i}$ is $(\sigma^2/N)I$. This also gives expected squared weighted noise norm $4\sigma^2/N$. The error curve has weighted norm at most $\delta$. Converting the projected coefficients to the physical vectors divides by $\bar c h^j$ for $j\le2$, which proves the last bound in (25.6).

If two feasible states $p'=z'+a'd_T$ and $p''=z''+a''d_T$ satisfy $\|z'-z''\|_*\le r$, then

$$
|a'-a''|\le D_T+Cr.
\qquad\text{(25.7)}
$$

The mass bound gives $|a'-a''|m_T\le w+\kappa r$. For endpoints in the same label the chord theorem and the triangle inequality for $J$ give $|a'-a''|\le H/J_T+Cr$, using boundedness of $U$ in $\|\cdot\|_*$. For different labels, order the endpoints so that $a'\ge a''$ and work in the physical coordinates of the first. The second endpoint now has coordinate at vertex $1$ at most $2H/3$, since row $1$ of $U$ is $(0,2/3,2/3,-1/3)$ and its source in the second physical chart is nonnegative of mass at most $H$. Nonnegativity of the first endpoint gives $(a'-a'')(-d_{T,1})\le 2H/3+Cr$ in its chart. The displayed coordinate margin persists under the $O(h)$ perturbation, so again $|a'-a''|\le H/J_T+Cr$. Taking the smaller of this bound and the mass bound proves (25.7).

Choose a physical label attaining $J_T$ and a chord $p=p_c+a d_T$ with $|a|\le D_T/2$. In that label put $g(t)=k(t)^\top d_T$ and $M_T=cT^3L_\infty=\max_t|g(t)|$. Each scalar bias $|\beta|\le\delta/M_T$ defines the fixed admissible curve $e(t)=\beta g(t)$. From independent scalar readings $W_i=a+\beta+(\sigma/M_T)G_i$ and fresh independent standard Gaussians $G_i'$ one can simulate the causal experiment. After the policy selects $t_i$, return

$$
k(t_i)^\top p_c+g(t_i)W_i+
\sigma\sqrt{1-g(t_i)^2/M_T^2}\,G_i'.
$$

Conditional on the seed and past, the mean and variance are the required ones. Repeats use fresh variables and stopping discards unused readings. The $N$ scalar readings reduce to their sample mean since the Gaussian residuals are independent of it and have parameter-free law. At $\sigma=0$ all the readings coincide. The risk of every policy is therefore bounded below by

$$
A_T\,\rho\!\left(D_T,\frac{\delta}{cT^3L_\infty},
                    \frac{\sigma}{\sqrt N\,cT^3L_\infty}\right).
\qquad\text{(25.8)}
$$

The same simulation works on any physical chord, with its own target slope and supremum of the port signal.

The scalar risk is nondecreasing in $d,B,s$, with monotonicity in $s$ obtained by adding independent Gaussian noise. It is jointly homogeneous of degree one by scaling, and it is invariant under a known translation of the interval. Returning its midpoint or clipping the raw reading gives $\rho(d,B,s)\le\min(d/2,B+s\mathbb E|Z|)$. The two targets $\pm\min(d/2,B)$ can have the same mean by choosing opposite biases, yielding a lower bound of $\min(d/2,B)$. At zero bias and $s>0$, the targets $\pm a_0'$ with $a_0'=\min(d/2,s)$ give an equal-prior lower bound $2a_0'\Phi(-a_0'/s)\ge2a_0'\Phi(-1)$, where $\Phi$ is the standard Gaussian distribution function. This follows by integrating the pointwise minimum of the two densities times half the target gap. Thus $\rho(d,B,s)\asymp\min(d,B+s)$, and the clipping and identical-mean bounds coincide at $s=0$.

Equation (25.8) gives the lower term $\min(D,\xi)$ in (25.1). For the other term use the plus direction $h_0$, which has mass zero, target slope $1/\sqrt7$, and chord length $\sqrt2 H$ at every width. For a known minus label use its reflection, which has the same pairings and chord length. The $a_0$ and $a_1$ pairings vanish and the $a_2$ pairing has magnitude $\sqrt6\gamma q/(4M^2)\asymp\bar c$. In the centered basis $a_0,a_1,a_2$ the characteristic recurrence bounds the port signal by $C\bar c h^2$ on $[0,T]$, and its nonzero second derivative gives positive signal supremum. The scalar simulation on this chord yields $C_1\min(H,h\xi)$. For (25.2), the corresponding scalar arguments in (25.8) and (25.2) differ at most by multiplicative factors $1+O(h+\eta+b_N)$, with zeros preserved. Monotonicity, homogeneity, $\rho(d,B,s)\le d/2$, and $A_T=A(1+O(h))$ give a lower error bounded by $CD(h+\eta+b_N)$.

The direct estimate $x^\top\widehat z+A_T X$ has error at most $C\xi$ by (25.6), and returning zero gives error at most $CH$. For another estimate let $d(\widehat z)=\min_{p'\ {\rm feasible}}\|z(p')-\widehat z\|_*$, where $z(p')$ is the lower component of $p'$. This distance is attained and at most $\|E\|_*$. Use the midpoint of the extreme $a$ coordinates among minimizing states and add the estimated lower target component. Both extremizing states have lower components within $2\|E\|_*$ of the true one. Equation (25.7) bounds the expected error by $C(D+h\xi)$. The direct and zero estimates suffice for $\xi\le D$, and the distance-based and zero estimates suffice for $\xi>D$. This proves the upper bound in (25.1).

For (25.2) and $\xi>0$ let $\tau=\sqrt h\,\xi$. By (25.6) the event $\|E\|_*>\tau$ has probability at most $C\sqrt h$. Take the interval $[l,r]$ of extreme $a$ coordinates of feasible states with $\|z(p')-\widehat z\|_*\le d(\widehat z)+\tau$. If $\|E\|_*\le\tau$, the true $a$ belongs to the interval and (25.7) gives $r-l\le D_T+C\tau$. Use an arbitrarily close scalar minimax rule for length $D_T+C\tau$ translated to center $(l+r)/2$, with reading $X$ and bias and noise parameters from (25.6). Clip its output $\widehat a$ to $[l,r]$. For each fixed input the good event is determined by $\widehat z$, and conditional on $\widehat z$ the noise in $X$ is independent and the bias fixed. On the good event the resulting conditional scalar risk is bounded by the indicated scalar value up to the arbitrarily small optimization error. On the complement, each extremizer's lower component is within $2\|E\|_*+\tau$ of the true one, so clipping and (25.7) give $|\widehat a-a|\le D_T+C(\|E\|_*+\tau)$ there. The estimator $x^\top\widehat z+A_T\widehat a$ consequently has risk at most

$$
A_T\,\rho\!\left(D_T+C\tau,\frac{\delta L_1}{cT^3L_2^2},s_T\right)
   + C(D\sqrt h+h\xi)
$$

after taking the optimization error to zero. The feasible domains are compact. The distance is continuous, and the two extreme coordinates are measurable because the candidate graph is closed and the candidate state lies in a fixed compact set. In particular upper level sets of the maximum and lower level sets of the minimum are closed by subsequence extraction. The scalar rule is a fixed Borel randomized estimator translated by the measurable center. At $\xi=0$ the direct inverse is exact. In the relative window, $\tau\le Z_0D\sqrt h$. Applying (25.5), monotonicity and homogeneity to the upper bound proves (25.2).

The physical contrast has weights $\alpha_i=\pi_iR(s_i)/(cT^3L_2^2)$. Since $B_0=1$ belongs to the projected space, $\sum_i\alpha_i=0$ exactly. The endpoint of the signed pulse train at those ages is $\sum_i\alpha_i k(Ts_i)=u_3/c$. Its pairings with $V_0,V_1,V_2$ vanish and its pairing with $V_3$ is one, as are the corresponding pairings of $u_3/c$. Heat evolution preserves mass, so the pulse injects zero total heat. The estimator uses raw pointwise readings for the lower projection and the zero-net pulse contrast for the scalar rule.

**Proposition 25.2 (Mass-window invariance under unrestricted calibration).** In the same experiment with an additional unrestricted fixed polynomial calibration that includes a free constant term, the set of attainable pairs of mean curve and target is independent of $m_0$. This includes unrestricted quadratic calibration, the same Gaussian and fixed Borel error mechanisms, and every query budget.

**Proof.** For any nonnegative state with mass at most $H$, add the constant temperature $(H-\mathbf 1^\top p)/4$ at each vertex. The new state has mass exactly $H$, the centered state and target are unchanged, and $k(t)^\top\mathbf 1=1$ for every age. Subtract the added temperature from the calibration's constant term. This preserves the entire mean curve, with the same label and error curve. These transformations occur before the seed. Every admissible lower mass bound includes the mass-$H$ states, so the attainable pairs coincide.

The ordinary proof is from lines 1–361 of `four-vertex-causal-gaussian-mass-window.proof.txt` (audited prefix SHA-256 `ab1dfa553c7c505e7a0a0c2723549c15b720e3d31016d634a2db5457d8418dff`). Independent mathematical review `6b0dc4d8175514cb3630ad77`, attempt 1, approved that prefix and checked the contrast endpoint. The proof draws on the uniform characteristic-polynomial estimates in §2 of `four-vertex-port-randomized-bounded-intercept.proof.txt` and the physical chord geometry in §1 of `four-vertex-positive-state-critical-risk/finite-horizon-mass-dual.txt`. Formal coverage remains outstanding.

## 追加锚（本行以下为增补区）

## 26. Sharp causal recovery with at most three queries on a four-vertex mass window

**Theorem 26.1 (Minimax risk for one, two or three causal queries).** Use the positive four-vertex reflected pair of §25. The vertices have unit mass, $M>0$, $0<\gamma\le M/256$, and $0<q\le\gamma^2/M$. Write $b=e_0$, $x=(-3,0,1,2)/\sqrt{14}$, and $P$ for the orthogonal projection onto $\mathbf 1^\perp$. For the physical Laplacian $L$ in either label, put $k(t)=e^{-tL}b$. The source temperature lies in $K=\{p\ge0:m_0\le\mathbf 1^\top p\le H\}$ with $H>0$ and $0\le m_0\le H$. A query at age $t_i\in[0,T]$, $T>0$, returns $Y_i=k(t_i)^\top p+e(t_i)+\sigma Z_i$, with $\sigma,\delta\ge0$ and a single Borel error curve $|e(t)|\le\delta$. The label, state and curve are fixed before the independent private seed. The standard Gaussians $Z_i$ are fresh at every query, including repeats, and independent of the seed. A policy may choose ages by arbitrary Borel rules based on that seed and earlier readings, and may stop at any time within its hard cap $N$. As in Theorem 25.1, $R_N$ is the minimax expected absolute error for the target $x^\top p$.

Retain the definitions of Theorem 25.1. For $u_j=(-L)^jPb/j!$, let $n$ be the unit normal to $u_1,u_2$ in $\mathbf 1^\perp$, oriented by $c=n^\top u_3>0$. Set $h=MT$, $w=H-m_0$, $A=x^\top n$, $\mu=-b^\top n$, $\kappa=4\mu$, and $v=n+\mu\mathbf 1$. The quantities $A,c,\mu$ are positive and common to both labels. Write $J(y)=\max\{\sum_i(y_i)_+,\sum_i(-y_i)_+\}$. For a known label take $J_\ast=J(v)$, and for an unknown label take $J_\ast=\min\{J(v_+),J(v_-)\}$. Thus

$$
D=\min\{H/J_\ast,w/\kappa\},\qquad
\xi=\frac{\delta+\sigma/\sqrt N}{cT^3}.
$$

In particular $\xi=0$ at $\delta=\sigma=0$.

For all sufficiently small $h>0$ with an absolute threshold, both the known-label and the unknown-label experiments satisfy

$$
R_N\asymp H\quad(N=1,2),\qquad
R_3\asymp\max\{D,\min(H,h\xi)\}.
\qquad\text{(26.1)}
$$

The comparison constants are absolute and uniform over the positive couplings and the entire mass window. With exact readings, two queries have risk of order $H$ even at known positive mass. Three queries recover the target exactly at known mass and give risk of order $D$ at every positive mass width. Theorem 25.1 supplies exact recovery for all widths at zero noise with four queries and the matching noisy rates for $N\ge4$.

**Proof.** Use the scaled Krylov coordinates of (25.3)–(25.4). Set $S=L|_{\mathbf 1^\perp}/M$, $a_0=Pb$, $a_j=(-S)^ja_0/j!$ for $j\ge1$, and $\bar c=c/M^3$. Let $W_j\in\mathbf 1^\perp$ for $0\le j\le2$ satisfy $a_i^\top W_j=\bar c\,\mathbf 1_{\{i=j\}}$ for $0\le i\le2$. The centered inverse bound after (25.3) gives $\|W_j\|_2\le C$. In the plus basis $(z_0,u,h_0)$ of §25, $a_0,a_1$ span the first two coordinates and $a_2^\top h_0=-\sqrt6\gamma q/(4M^2)$ has magnitude comparable to $\bar c$, with $h_0=(0,-1,0,1)/\sqrt2$. Thus $W_2=(\bar c/(a_2^\top h_0))h_0$ has a multiplier bounded in absolute value above and away from zero. Since $x^\top h_0=1/\sqrt7$, $|x^\top W_2|$ is bounded below. The corresponding minus vectors are the reflections of the plus vectors, with the same target pairings.

For $s\in[0,1]$ define $E_j(s)=k(Ts)^\top W_j/(\bar c h^j)$ for $0\le j\le2$. Let $V_j$ be the full-space duals to $(b,a_1,a_2,a_3)$ with diagonal pairing $\bar c$, so $V_0=\bar c\mathbf 1$, $V_3=v$, and all four are bounded in $\|y\|_\ast=\max(\|y\|_\infty,|\mathbf 1^\top y|/\kappa)$. As in (25.4), put $B_j(s)=k(Ts)^\top V_j/(\bar c h^j)$. The uniform estimates in $C^2([0,1])$ are

$$
E_j(s)=s^j+O(h^{3-j})\quad(0\le j\le2),\qquad
B_0=1,\qquad B_j(s)=s^j+O(h^{4-j})\quad(1\le j\le3).
\qquad\text{(26.2)}
$$

Indeed, (25.3) gives the order-three characteristic recurrence for $(-S)^m a_0$. In the frame $(a_0,a_1,a_2)$ the powers $m=0,1,2$ have coordinates $e_0,e_1,2e_2$. In $(a_1,a_2,a_3)$ the powers $m=1,2,3$ have coordinates $e_1,2e_2,6e_3$. In either frame the recurrence bounds the coordinate norm of every subsequent power by $C_0 C_1^m$ for absolute constants. For each derivative of order $r\le2$, the term $(hs)^m/m!$ with $m\ge r$ has supremum at most $h^m/(m-r)!$. The two tails are consequently $O(h^3)$ and $O(h^4)$ in their respective frames before pairing with the scaled duals. The constant term of $k(Ts)$ is $b$, and $k(Ts)^\top\mathbf 1=1$ identically.

At any two distinct nodes in $[0,1]$, apply the first Newton divided difference to the second row of the sampled $(E_0,E_1)$ matrix, keeping the first value row. For the columns $(1,s)$ the transformed rows are $(1,s_1)$ and $(0,1)$. The bounds (26.2) and the mean-value bound on divided differences give a uniformly small perturbation, and the transformed $E_2$ column is bounded. Thus $E_2$ interpolates in those columns with bounded coefficients $\ell_0,\ell_1$, uniformly even as the nodes coalesce. For the corresponding physical ages the centered direction

$$
d_2=W_2-h^2\ell_0W_0-h\ell_1W_1
$$

has zero response at both ages, $\|d_2\|_2\le C$, and $|x^\top d_2|\ge c_0>0$ for small $h$. Invertibility of the transformed block also gives rank two on the centered space.

For three distinct nodes apply Newton divided differences of orders zero, one and two on the initial segments to $(B_0,B_1,B_2)$. The rows for $(1,s,s^2)$ are $(1,s_1,s_1^2)$, $(0,1,s_1+s_2)$ and $(0,0,1)$. A divided difference of order $r\le2$ is bounded by $\|f^{(r)}\|_\infty/r!$, so (26.2) again gives a uniformly invertible block and bounded interpolation coefficients $\ell_0,\ell_1,\ell_2$ for $B_3$. The direction

$$
d_3=V_3-\sum_{j=0}^2h^{3-j}\ell_j V_j
$$

has zero response at all three ages. Since $\|d_3-v\|_\ast=O(h)$ and $A=x^\top v\asymp1$ by §25, it satisfies $|x^\top d_3|\ge c_1>0$, $|\mathbf 1^\top d_3|\le C\kappa$, and $\|P d_3\|_2\le C$. The same block proves rank three on the full space. These rank conclusions and direction bounds require only distinctness of the ages.

For the two-query lower bound, use the prior $p=(H/4)\mathbf 1+(H/64)u$ for $u$ uniform on the unit ball of $\mathbf 1^\perp$. This prior lies at mass $H$. For the three-query bound with $w>0$, use $u=(u_0,u_c)$ uniform on the Euclidean unit ball of $\mathbb R\oplus\mathbf 1^\perp$ and take

$$
m_c=(m_0+H)/2,\qquad p=\frac{m_c+(w/8)u_0}{4}\mathbf 1+\frac H{64}u_c.
$$

Both priors have strictly positive coordinates and lie in $K$. For the second, $[m_c-w/8,m_c+w/8]\subseteq[m_0,H]$ and $m_c-w/8\ge3H/8$. Write either prior as $p=p_\ast+L_bu$ on a unit ball $B_d$ with $d=3$ or $4$, using orthonormal coordinates on the parameter space. The first has $p_\ast=(H/4)\mathbf 1$ and $L_bu=(H/64)u$. The second has $p_\ast=(m_c/4)\mathbf 1$ and $L_b(u_0,u_c)=(w/32)u_0\mathbf 1+(H/64)u_c$. In each case $L_b$ is invertible onto the corresponding linear space of physical variations. Fix one physical label and choose the prior independently of the seed.

In the exact experiment replay each repeated age using its first exact answer. Upon stopping, pad to two or three distinct ages using the first unused entry of a fixed enumeration of $T$ times the rationals in $(0,1)$, and ignore the padding in the estimate. Equality of ages is a Borel test, and the bounded policy length and countable padding choices make the transformed policy Borel in the seed and answers. Each resulting prefix has full row rank, since its rows can be extended to the appropriate number of distinct ages and $L_b$ parametrizes the relevant physical space.

For a fixed seed and a numerical prefix $y=(y_1,\ldots,y_j)$, form the matrix $A_j$ with rows $k(t_i)^\top L_b$ and the vector $b_j$ with entries $y_i-k(t_i)^\top p_\ast$. Here each $t_i$ is evaluated on its earlier numerical prefix. The set of parameters realizing this prefix is exactly $\mathcal S_j=B_d\cap\{u:A_ju=b_j\}$, because any parameter satisfying the equations produces the given prefix by induction on its answers. Define

$$
G_j=A_jA_j^\top,\quad
u_j^\star=A_j^\top G_j^{-1}b_j,\quad
Q_j=I-A_j^\top G_j^{-1}A_j,\quad
r_j^2=1-\|u_j^\star\|_2^2.
$$

The empty prefix has $u_0^\star=0$, $Q_0=I$, $r_0=1$, $\det G_0=1$, and $\mathcal S_0=B_d$. On the set $r_j^2>0$, the section is a ball of radius $r_j$ about $u_j^\star$ in $u_j^\star+\ker A_j$. Choose an orthonormal frame $F_j$ of $\ker A_j$ by Gram–Schmidt on the first lexicographically independent $(d-j)$-tuple of projections $Q_je_i$ of coordinate vectors. Positive Gram minors give Borel selection sets. With $\zeta$ uniform on $B_{d-j}$, take the law of $u_j^\star+r_jF_j\zeta$ as the kernel and any fixed probability measure on $B_d$ off the positive-radius set. Matrix inversion, the finite frame selection, and integration over a fixed unit ball give joint Borel measurability in the seed and prefix.

To verify the kernel, condition on a positive-radius prefix of length $j-1$ and assume its section is uniform. The next age is fixed on that section. The next affine response has tangential gradient $Q_{j-1}L_b^\top k(t_j)$ of norm $\lambda_j>0$ by full row rank. Fubini in coordinates along the unit tangential gradient and perpendicular to it gives the next answer's conditional Lebesgue density

$$
\frac{\operatorname{vol}_{d-j}(\mathcal S_j)}
{\lambda_j\,\operatorname{vol}_{d-j+1}(\mathcal S_{j-1})}.
\qquad\text{(26.3)}
$$

Here volumes are Euclidean in the corresponding affine spaces and the density is zero outside the section's projected support. The two boundary values have probability zero. At almost every next answer the conditional law is uniform on $\mathcal S_j$. This proves the disintegration by induction from the uniform law on $B_d$. The Gram determinant satisfies $\det G_j=\lambda_j^2\det G_{j-1}$ by orthogonalizing the new row against the preceding ones. Multiplying (26.3) yields the following version of the Lebesgue density of the numerical prefix for each fixed seed.

$$
\frac{\operatorname{vol}_{d-j}(\mathcal S_j)}
{\operatorname{vol}_d(B_d)\sqrt{\det G_j}}.
\qquad\text{(26.4)}
$$

The density in (26.4) is zero on empty or degenerate sections. The determinant factor is constant on the frozen fiber and cancels upon normalizing the fiber measure. The conditional density of the parameter with respect to Euclidean volume on the fiber is $1/\operatorname{vol}_{d-j}(\mathcal S_j)$. The slicing argument freezes the next row on each preceding section, so it applies to discontinuous Borel age rules.

Every prior draw in the radius-$1/2$ ball belongs to a terminal section whose nearest point to the origin has norm at most $1/2$. Thus the terminal radius is at least $\sqrt3/2$ with probability at least $2^{-d}$. The direction $d_2$ lifts to a vector in $\ker A_2$ of norm at most $C/H$. For $w>0$, the direction $d_3$ lifts to a vector in $\ker A_3$ with components $8\mathbf 1^\top d_3/w$ and $64Pd_3/H$, hence norm at most $C(\kappa/w+1/H)\le C'/D$. Here $J_\ast$ is bounded above and away from zero. Indeed, $\|y\|_2/2\le J(y)\le2\|y\|_2$, and $\|v\|_2$ is bounded with $\|Pv\|_2=1$ in both labels. By the target pairings of $d_2,d_3$, the absolute target slope on the terminal fiber is at least a constant times $H$ or $D$, respectively. The terminal section in either case is an interval. If its radius is $r$ and its absolute target slope is $s_\mathrm{tar}>0$, the conditional probability of absolute error at most $\varepsilon$ for any history-measurable estimate is at most $\min\{1,\varepsilon/(r s_\mathrm{tar})\}$. On the positive-probability large-radius event, choose $\varepsilon$ to be a sufficiently small absolute constant times $H$ or $D$ and integrate over the histories and independent seed. The resulting Bayes risk is a lower bound for the supremum risk over the same fixed prior support, yielding $R_2\gtrsim H$ and the width term $R_3\gtrsim D$. At $w=0$ the width term is zero. The one-query lower bound follows by inclusion of the policy classes.

These lower bounds carry over to the noisy experiment by using $e=0$. An exact controller can simulate any such noisy policy using independent artificial Gaussians as part of its seed. For each original query it adds fresh noise to the exact baseline, including when that exact baseline comes from the cache for a repeated age. The controller uses at most the original hard cap of exact calls and reproduces the noisy policy's law. For the unknown-label lower bounds, the supremum contains the fixed physical label. For each known label the same proof uses that label's physical prior and the corresponding directions.

For the remaining noisy lower term at $N=3$, take the centered physical chord from $He_1$ to $He_3$, with midpoint $p_c$ and unit direction $h_0$. Its length is $L_q=H/J(h_0)=\sqrt2 H$, its mass is $H$ throughout, and its target slope is $1/\sqrt7$. In either label put $g(t)=k(t)^\top h_0$ and $G=\max_{0\le t\le T}|g(t)|$. The first two centered Krylov pairings vanish, the quadratic pairing is nonzero, and (26.2) applied to $W_2$ gives $0<G\le C\bar c h^2$. A scalar bias $|\beta|\le\delta/G$ defines the fixed admissible curve $e(t)=\beta g(t)$ before the seed.

Use the scalar simulation of (25.8) for the chord coordinate $a\in[-L_q/2,L_q/2]$. Given $X=a+\beta+\sigma Z/(\sqrt3 G)$, form

$$
W_i'=X+(\sigma/G)(U_i-\overline U),\qquad i=1,2,3,
$$

where the $U_i$ are independent standard Gaussians independent of $X$, and $\overline U$ is their mean. For a fixed input the $W_i'$ are independent Gaussians of mean $a+\beta$ and variance $\sigma^2/G^2$, since the residual covariance complements the common mean covariance. At $\sigma=0$ they are constants. After the policy selects its next age $t_i$, return

$$
k(t_i)^\top p_c+g(t_i)W_i'
+\sigma\sqrt{1-g(t_i)^2/G^2}\,U_i',
$$

with fresh independent standard Gaussians $U_i'$. The variables for this reply are independent of the preceding history at each fixed input. The conditional mean and variance match the physical reply, with fresh noise even at repeated ages and with unused variables discarded at stopping. Hence the scalar risk with bias bound $\delta/G$ and noise standard deviation $\sigma/(\sqrt3 G)$, times the chord's target slope, lower-bounds the causal risk.

For bias bound $B$ and scalar noise standard deviation $s$, opposite coordinates of magnitude $\min(L_q/2,B)$ can be given identical means with opposite biases. With zero bias and $s>0$, use opposite coordinates of magnitude $a_\ast=\min(L_q/2,s)$. Their normal densities have overlap $2\Phi(-a_\ast/s)\ge2\Phi(-1)$, where $\Phi$ is the standard normal distribution function, so their equal-prior absolute loss is at least $2a_\ast\Phi(-1)$. The larger of the applicable two lower bounds is at least an absolute constant times $\min(L_q,B+s)$, including when $s=0$ or $B=0$. With $cT^3=\bar c h^3$, this gives $R_3\gtrsim\min(H,h\xi)$. Together with the width bound it proves the maximum in (26.1).

For the three-query upper bound use the fixed normalized nodes $0,1/2,1$. The matrix $F$ of sampled $E_0,E_1,E_2$ is uniformly invertible by (26.2) and the fixed Vandermonde matrix. Write $Pp=\sum_{j=0}^2\theta_j W_j$ and subtract $m_c/4$ from each reading. Apply $F^{-1}$ and divide coordinate $j$ by $\bar c h^j$ to recover an estimate of $\theta_j$. The deterministic error vector has norm at most $\sqrt3\delta$ and the Gaussian error vector has expected norm at most $\sqrt3\sigma$. Using the bounded $W_j$, their contribution to expected Euclidean error is bounded by $C(\delta+\sigma/\sqrt3)/(\bar c h^2)=Ch\xi$.

The stationary error is the constant column times $(\mathbf 1^\top p-m_c)/4$. By $E_0=1+O(h^3)$ and the uniform inverse bound, the constant column satisfies $F^{-1}\mathbf 1=e_0+O(h^3)$ in the three sampled coordinates. Division by $\bar c h^j$ for $j\le2$ therefore gives a vector of norm at most $C/\bar c$. The contribution to the reconstructed centered state is at most $Cw/\bar c$. Take $x^\top$ of the reconstruction, since $x^\top\mathbf 1=0$. For an unknown label use common plus coordinates. The reflection fixes $b,x,\mathbf 1$ and carries a minus state to a state with the same target and mass, so the same estimator and error bounds apply. The inverse yields a real target estimate for every data vector.

The midpoint of the target range has error at most $CH$ for every query cap. With the inverse this yields $R_3\le C\min(H,w/\bar c+h\xi)\le C'\max\{D,\min(H,h\xi)\}$, since $\kappa\asymp\bar c$ by (25.3) and $J_\ast\asymp1$. At known mass and zero noise the fixed three-node inverse is exact. The midpoint estimate also gives the claimed upper bound for $N=1,2$.

The ordinary proof is from *proof-revised.txt* dated 1 December 2026 (SHA-256 09be377cab965646968f234791275262c551ffeaf61ebd66238ca8c08b174b9f). The independent *audit.txt* (SHA-256 dace43676bfbcf0a4b9ec8b2222823cbe708553161c070738a321da804131ccb) verifies the uniform estimates and supplies the adaptive disintegration used in (26.3)–(26.4). The physical graph, exact parameter definitions and scalar chord simulation come from §25 at the Theory #133 merge. Formal coverage of Theorem 26.1 remains outstanding. [Published §25](https://github.com/the-omega-institute/trureturing-source-theories/blob/3d62d79eb6020ece5e594b363af09f7d568c6c11/docs/develop/theory/ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION.md#25-causal-gaussian-recovery-on-a-four-vertex-mass-window) · [Theory PR #133](https://github.com/the-omega-institute/trureturing-source-theories/pull/133)

## 追加锚（本行以下为增补区）

## 27. Exact four-age minimax recovery with mass-proportional calibration

Use the two positive unit-capacity graphs of §25, keeping the raw port reading. Fix $M>0$, $0<\gamma\le M/256$, $0<q\le\gamma^2/M$, and write $\lambda=M/8$, $a=\sqrt2\gamma$, $b=e_0$, $x=(-3,0,1,2)/\sqrt{14}$, $E=\mathbf1^\perp$, $P=I-\mathbf1\mathbf1^\top/4$. In the centered orthonormal basis

$$
\zeta=(3,-1,-1,-1)/\sqrt{12},\quad
u=(0,1,-2,1)/\sqrt6,\quad h_0=(0,-1,0,1)/\sqrt2,
$$

the plus Laplacian is

$$
K=\begin{pmatrix}
\lambda&-a&0\\
-a&\lambda-\gamma/2&q\\
0&q&\lambda+\gamma/2
\end{pmatrix}.
$$

The full operator $L_+$ kills $\mathbf1$. The minus operator is $L_-=UL_+U^\top$, where $U=I-2uu^\top$ fixes $b,x,\mathbf1$. The perturbation norm on both graphs is at most $4\gamma+q<M/32$, so all off-diagonal entries are strictly negative and the centered eigenvalues are strictly positive. The generator $-L$ has nonnegative off-diagonal entries and zero column sums. Shifting it by a scalar multiple of the identity and applying the nonnegative exponential series proves preservation of nonnegativity and total mass. Since $Pb=(\sqrt3/2)\zeta$, the two Krylov steps have successive new coordinates proportional to $-a$ and $-aq$. Thus $Pb$ is cyclic on $E$.

Put $k(t)=e^{-tL}b$ and $f(t)=Pk(t)$. In the minus graph a native temperature $p$ is represented in common plus coordinates by $z=Up$. Its constraint is $Uz\ge0$, whereas the plus graph requires $z\ge0$. Reflection preserves the raw signal, mass and target. In particular, $U$ need not preserve the nonnegative orthant. For a joint unknown-label problem the four ordered pairs of these two physical polytopes are used.

Fix $0<m_0<H$, $w=H-m_0$, and $\epsilon_0,\epsilon_1,\rho>0$. The native physical parameter set in either graph is

$$
\mathcal A=\{(p,\alpha):p_i\ge0,\ m_0\le m=\mathbf1^\top p\le H,\
0\le\alpha_0\le\epsilon_0 m,\
0\le\alpha_1\le\epsilon_1 m,\ |\alpha_2|\le\rho m\}.
$$

At age $t\in[0,T]$ the observation is

$$
Y(t)=m/4+f(t)^\top Pp+\alpha_0+\alpha_1t+\alpha_2t^2+e(t),
\qquad |e(t)|\le\delta.
\tag{27.1}
$$

The label, physical parameter and one Borel curve $e$ are fixed before the independent private seed. A policy chooses arbitrary Borel ages from the seed and previous answers, may repeat ages and may stop within a hard cap $N$. Repeats return the same reading. Let $R_N(T,\delta)$ be the minimax expected absolute error for $x^\top p$ and $R_\infty$ the risk with the whole record. The finite-time equality below concerns (27.1).

For a within-label chord $d=p^+-p^-$, write $s=\mathbf1^\top d$, $D_j=\alpha_j^+-\alpha_j^-$, and $J(d)=\max(\sum_i(d_i)_+,\sum_i(-d_i)_+)$. Set $l=(0,0,-\rho)$, $v=(\epsilon_0,\epsilon_1,\rho)$ and $M_+=H-(-s)_+$, $M_-=H-(s)_+$. The exact difference set is given by

$$
J(d)\le H,\quad |s|\le w,\qquad
l_j M_+-v_j M_-\le D_j\le v_j M_+-l_j M_-\quad (j=0,1,2).
\tag{27.2}
$$

Indeed, every other allowed pair of masses subtracts a common $r\ge0$ from $(M_+,M_-)$. The two endpoints of the $j$th difference interval move inward by $(v_j-l_j)r$. Conversely take $p^+=d^++(H-J(d))\mathbf1/4$ and $p^-=d^-+(H-J(d))\mathbf1/4$, where $d^+,d^-$ are the coordinatewise positive and negative parts. These temperatures have the maximal masses. The three coefficient differences can be lifted independently at those masses. When $J(d)<H$ both temperatures are strictly positive. If also $|D_2|<\rho(M_++M_-)$ then $\alpha_2^+=M_+D_2/(M_++M_-)$ and $\alpha_2^-=-M_-D_2/(M_++M_-)$ are strictly within their bounds.

In each native label put $b_j=(-L)^j Pb/j!$ and $c_b=\sqrt3/2$. Define $V_j=(y_j,d_j)\in E\times\mathbb R$ for $j=0,1,2,3$ as the inverse columns of the mixed Taylor map

$$
C(y,D_2)=(b_0^\top y,b_1^\top y,b_2^\top y+D_2,b_3^\top y).
$$

In the displayed plus coordinates its determinant is $-c_b^3\lambda a^2q/2$. The pivots in $b_0,b_1,b_3$ on $\zeta,u,h_0$ are $c_b,c_ba,c_b\lambda aq/2$. The column $V_2=(0,1)$ is purely quadratic calibration. Reflected inverse columns use $Uy_j$ and the same $d_j$. Define $\beta_j=x^\top y_j$, $Q=\lambda^2-\lambda\gamma/2-a^2>0$, and $K_1=\lambda^2+a^2+(\lambda-\gamma/2)(2\lambda-\gamma/2)+q^2$. Direct multiplication gives the $\zeta,u,h_0$ coordinates of $K^3\zeta$ as $(\lambda^3+a^2(3\lambda-\gamma/2),-aK_1,-3\lambda aq)$. Since $x^\top u=0$ and $x^\top h_0=1/\sqrt7$, one has

$$
\begin{aligned}
\beta_3&=2/(\sqrt7 c_b\lambda aq)>0,&\beta_2&=0,\\
\beta_1&=-\beta_3K_1/6<0,&
\beta_0&=x^\top\zeta/c_b-\beta_3[(2\lambda-\gamma/2)Q+\lambda q^2]/6<0.
\end{aligned}
\tag{27.3}
$$

In particular $x=\beta_0 b_0+\beta_1 b_1+\beta_3 b_3$ in either label. Put $A_0=w/4+H\epsilon_0$, $A_1=H\epsilon_1$ and

$$
(y(c),d_2(c))=-A_0V_0-A_1V_1+64cV_3.
$$

Assume there is $\bar c>0$ such that, in both native labels, for every $0\le c\le\bar c$,

$$
J(y(c)+(w/4)\mathbf1)<H,\qquad |d_2(c)|<\rho(H+m_0).
\tag{27.4}
$$

This sector is nonempty. With fixed graph, $H$ and $\rho$, let $L_*=1+\max(\|y_j\|_1+|d_j|/\rho)$ over $j=0,1,3$ and both labels. Choose $0<w<H/(1024L_*)$, $0<\epsilon_0,\epsilon_1<1/(1024L_*)$, and $0<\bar c<H/(1024L_*)$. Then $(A_0+A_1+64\bar c)L_*+w<H/8$, implying both strict bounds.

The reserve has an exact limiting-chord characterization. Let $(y_b,d_b)=-A_0V_0-A_1V_1$ and suppose the two strict bounds hold at $c=0$. In each native label take the rows $(A,B,K)$ to be $(\sum_{i\in S}(y_b+w\mathbf1/4)_i,64\sum_{i\in S}(y_3)_i,H)$ over all subsets $S$ of the vertices, and $(\pm d_b,\pm64d_3,\rho(H+m_0))$. Since $s=w>0$, $J$ is the largest subset sum. The strict positive reserve edge is the minimum of $(K-A)/B$ over rows with $B>0$ and both labels. At least one such row exists because $y_3$ is centered and nonzero. Condition (27.4) is exactly $0<\bar c<c_{\rm edge}$ under the strict baseline assumption. This edge concerns the limiting chord. The theorem uses compact positive ratio intervals inside that reserve, with the boundary, vanishing ratios and other active faces left unclassified.

**Theorem 27.1 (Exact finite-time mass-proportional calibration risk).** Under (27.4) fix $0<c_-\le c_+<\bar c$. There exist $T_0>0$ and $g_*>0$, depending on the fixed positive parameters and interval, such that for $0<T<T_0$ and $c_T=\delta/T^3\in[c_-,c_+]$, four fixed observations attain the whole-record minimax risk

$$
\begin{aligned}
R_N(T,\delta)&=R_\infty(T,\delta)=\delta\|\nu\|_{\rm TV}-(A_0\mu_0+A_1\mu_1)/2\quad(N\ge4),\\
R_\infty(T,\delta)&=-(A_0\beta_0+A_1\beta_1)/2+32\beta_3 c_T+O(T),
\end{aligned}
\tag{27.5}
$$

where $\nu$ is the unique optimal signed measure in either known label, supported on the four ages $t_i=Ts_i$ specified below, and $\mu_j=\int t^j\,d\nu$. Its centered moment is $\int f\,d\nu=x$, with $\mu_2=0$ and $\mu_0,\mu_1<0$. The same ages, weights and affine estimator work for either known label or an unknown label. There are strictly positive within-label physical alternatives with strict quadratic reserve and continuous opposite errors, fixed before the seed, giving identical whole records and half-gap (27.5).

The minimax risk over private-seed causal policies of hard cap three is at least $R_\infty+g_*$. More generally every fixed finite design missing one of the four contacts has strictly larger risk. Fixed designs of four strictly positive ages have the infimum (27.5), approached by moving the zero age toward zero. Finally, any deterministic six-age design with normalized ages tending to the degree-five Chebyshev extrema has risk uniformly separated above (27.5) for sufficiently short horizons. The $O(T)$ terms and the gaps here are uniform over the compact ratio interval.

**Proof.** For a known label set $X=(x,0)$ and $B\nu=\int(k(t),1,t,t^2)\,d\nu(t)$. Adding the midpoint of the residual target range to $\int Y\,d\nu$ gives the error bound

$$
\delta\|\nu\|_{\rm TV}+\tfrac12 h_{\mathcal A-\mathcal A}(X-B\nu).
\tag{27.6}
$$

Here $h_{\mathcal A}(r,\eta)=\max_{m\in[m_0,H]}m[\max_i r_i+\sum_j\max(l_j\eta_j,v_j\eta_j)]$ by optimizing at fixed mass. The support of the difference set is the sum of this support at the two signs. On a finite age set, minimizing (27.6) over measures on the ages is the attained linear-programming dual of half the maximum target gap over physical chords with absolute signal difference at each age at most $2\delta$. The primal is compact. Opposite multipliers at each age combine into signed weights, with cancellation weakly decreasing their total variation cost. For each maximizing chord, opposite errors of half the signal separation on the sampled ages and zero elsewhere give two fixed Borel inputs with identical readings. The triangle inequality supplies the matching bound even with random estimates.

For $F_j(t)=f(t)^\top y_j+d_jt^2$, define $G_j(s)=T^{-j}F_j(Ts)$ and

$$
Q_T(s)=\frac{A_0+A_1Ts-A_0F_0(Ts)-A_1F_1(Ts)}{2\delta}.
$$

Taylor expansion gives $G_j(s)=s^j+O(T^{4-j})$ in each fixed $C^k[0,1]$ norm. The translation $Q_T$ is $O(T/c_T)$ and extends smoothly through $T=0$ for positive $c_T$. All $F_j$ coincide across the two labels by conjugation. Choose coefficients $q_0,\ldots,q_3$ and $0<s_1<s_2<1$ so that

$$
r(s)=Q_T(s)+\sum_{j=0}^3 q_jG_j(s),\qquad
(r(0),r(s_1),r(s_2),r(1))=(-1,1,-1,1),\quad r'(s_1)=r'(s_2)=0.
\tag{27.7}
$$

At $T=0$ the polynomial is $C_3(2s-1)=32s^3-48s^2+18s-1$, where $C_3(\cos\theta)=\cos(3\theta)$, and the normalized nodes are $(0,1/4,3/4,1)$. The six-equation Jacobian is block triangular, with invertible Vandermonde value block, vanishing value derivatives in the interior ages and age diagonal $(-48,48)$ in the derivative equations. The implicit function theorem gives the branch with $O(T)$ deviations uniformly on the interval. Uniform $C^2$ convergence makes $r'$ bounded away from zero off small neighborhoods of the two limiting roots and strictly monotone within each neighborhood. Consequently there are exactly two interior critical points, $\|r\|_\infty=1$, and its entire contact set consists of these four ages.

Set

$$
(y_T,D_{2,T})=-A_0V_0-A_1V_1+2\delta\sum_{j=0}^3q_jT^{-j}V_j.
\tag{27.8}
$$

Then $d=y_T+w\mathbf1/4$, $D_0=H\epsilon_0$, $D_1=H\epsilon_1$, and $D_2=D_{2,T}$ have precisely the noiseless difference $2\delta r(t/T)$. The pair in (27.8) is $(y(c_T),d_2(c_T))+O(T)$. The exact finite-time feasibility inequalities on this face are $J(d)\le H$ and $|D_{2,T}|\le\rho(H+m_0)$ within each native label. By (27.4) they are strict uniformly for sufficiently small $T$. Lift (27.2) to strictly positive temperatures at masses $H,m_0$. The high endpoint has the upper offset and slope and the low endpoint has the lower offset and slope, with both quadratic coefficients strict. Assign the high endpoint $e^+(t)=-\delta r(t/T)$ and the low endpoint $e^-(t)=\delta r(t/T)$. All inputs and curves are fixed before the seed. Their whole records agree, and using any common seed yields the same complete transcript including repeated ages, stopping and estimates. Half the target gap $x^\top y_T/2$ is a lower bound for every budget.

On $s_0=0,s_1,s_2,s_3=1$, take the unique weights of $\nu$ satisfying

$$
\int f(t)\,d\nu(t)=x,\qquad \mu_2=\int t^2\,d\nu(t)=0.
\tag{27.9}
$$

Equivalently $\int F_j\,d\nu=\beta_j$. The matrix in the $G_j$ basis tends to an invertible Vandermonde matrix. The four weights multiplied by $T^3$ tend to $\beta_3(-16/3,32/3,-32/3,16/3)$, the cubic coefficient weights at the four limiting nodes. These signs match (27.7), and $T^3\|\nu\|_{\rm TV}=32\beta_3+O(T)$. Expanding (27.9) through degree three yields $x=b_0\mu_0+b_1\mu_1+b_3\mu_3+O(T)$ since the integrated remainder is $O(T^4\|\nu\|_{\rm TV})$. Invertibility on $E$ gives $\mu_j=\beta_j+O(T)$ for $j=0,1,3$, proving the lower moment signs.

After integration of the noiseless reading the residual target is $-m\mu_0/4-\alpha_0\mu_0-\alpha_1\mu_1$. Its minimum is $-m_0\mu_0/4$ and its maximum is $-H[(1/4+\epsilon_0)\mu_0+\epsilon_1\mu_1]$. The high and low endpoints attain the respective extrema. Integrating the active data inequalities with their contact signs gives

$$
x^\top y_T=2\delta\|\nu\|_{\rm TV}-A_0\mu_0-A_1\mu_1.
$$

For an explicit nonnegative dual certificate before division by two, use $|\nu_i|>0$ on each active signed data inequality. Write $a_j=-\mu_j>0$ for $j=0,1$ and $d_0=a_0/4$. The high endpoint residual normal equals

$$
(d_0+\epsilon_0 a_0+\epsilon_1 a_1)\nabla(m-H)
+a_0\nabla(\alpha_0-\epsilon_0m)+a_1\nabla(\alpha_1-\epsilon_1m).
$$

At the low endpoint the opposite residual normal equals

$$
d_0\nabla(m_0-m)+a_0\nabla(-\alpha_0)+a_1\nabla(-\alpha_1).
$$

All multipliers are nonnegative in native coordinates. The estimator $\int Y\,d\nu$ plus the midpoint of the residual range thus matches the whole-record lower bound and gives (27.5). The estimator uses only the common test functions and moment signs. Either native label supplies its own admissible lower pair, including for the unknown-label problem.

Evaluating any minimizing measure on the constructed chord forces equality in both terms of (27.6). Since $\delta>0$, equality in the data bound requires support on the four contacts with their indicated signs. Equality of the support bounds forces the centered residual to vanish by variations of either strictly positive endpoint in $E$ at fixed mass and calibration. Varying a strict quadratic coefficient forces $\mu_2=0$. Equation (27.9) then fixes all four nonzero weights. Finite LP attainment proves the strict fixed-support statement. In the unknown-label problem it suffices to restrict the lower bound to a known label. Moving age zero slightly into the interval and solving (27.9) continuously proves the claimed positive-age infimum.

For the causal lower bound we use a comparison of localized physical priors. Suppose two noiseless base signals differ by $O(T^3)$ in the normalized $C^2[0,1]$ norm. Perturb each base by a centered Gaussian coefficient vector $Z\sim N(0,b_*^2 I_3)$ in $V_0,V_1,V_2$ and use its law conditioned on $\|Z\|\le b_*$. Assume this ball is admissible at each base. The perturbations preserve mass, offset and slope. Take $e=0$. The common nuisance rows are $(G_0(s),TG_1(s),T^2G_2(s))$.

For any two or three distinct ages or a single age, extend the list to three distinct ages, and transform the rows by Newton divided differences on successive prefixes. For $(1,s,s^2)$ the transformed matrix is triangular with unit diagonal and bounded entries. The $C^2$ remainder estimates control the transformed $G_j$ uniformly by the mean-value bound for divided differences, even for arbitrarily close ages. The base contrast has transformed entries $O(T^3)$. Undoing the scalings costs at most $T^{-2}$, so the minimum-norm nuisance shift interpolating the contrast at any list of at most three ages is $O(T)$. Repeats add no new equation.

First use the untruncated Gaussian laws. For each frozen seed and numerical prefix the conditional Gaussian mean is the minimum-norm solution of the observed affine constraints, and its covariance is $b_*^2$ times orthogonal projection onto the null space of the observed rows. The statement follows by successive one-row Gaussian conditioning because the next row is determined by that prefix. It allows arbitrary Borel age decisions, including discontinuous ones. Pad stopped paths with dummy zero rows. At any shared terminal transcript let $z_*$ be the terminal minimum-norm shift between base signals. The corresponding prefix shifts are its projections onto the prefix row spans. At a new row with innovation $v$ orthogonal to the preceding rows, the predictive means differ by $v^\top z_*$ up to sign and the variance is $b_*^2\|v\|^2$. A dependent row gives equal conditional point masses. The normalized nonzero innovations are orthonormal along a path, so the sum of conditional Gaussian relative entropies is at most $\|z_*\|^2/(2b_*^2)$ pathwise. The KL chain rule including the independent seed bounds the transcript relative entropy by $O(T^2/b_*^2)$. Pinsker's inequality gives $O(T/b_*)$ total variation uniformly over policies.

For truncation append the same independent standard Gaussian vector to each transcript law. Project it onto the terminal row null space, multiply by $b_*$ and add the corresponding posterior mean. These reconstructions have the respective untruncated coefficient laws. On a common augmented transcript they differ by $z_*=O(T)$. Their radius-$b_*$ cutoff events can disagree only if the first reconstruction has norm in a shell of width $O(T)$ around $b_*$. Its unconditional Gaussian law gives shell probability $O(T/b_*)$. The difference of the two restricted measures on any event is bounded by the augmented total variation plus this shell probability. Dividing by the common fixed positive cutoff probability and dropping the extra vector preserves the order $O(T/b_*)$. Hence the physically truncated transcript laws have this same bound.

Clip estimates to $[-3H/\sqrt{14},2H/\sqrt{14}]$, which contains all physical targets. By symmetry the truncated priors retain their base target means. Bound absolute loss below by target minus estimate at the high sign and estimate minus target at the low sign. Their equal-prior average is at least half the base target gap minus half the target range length times the transcript total variation. Each prior draws the full physical input independently of the seed, so the supremum over fixed inputs dominates its Bayes average.

Choose $c_+<c'<\bar c$ and the exact chord (27.8) at $\delta'=c'T^3$ as the two base inputs. Use $e=0$ in the actual experiment. This contrast is $O(T^3)$ in normalized $C^2$. The uniform strict coordinate and quadratic reserve at both bases allows a common fixed ball $b_*>0$ in the three nuisance directions, preserving their mass, offset and slope faces. Therefore uniformly in the actual ratio interval

$$
R_3(T,\delta)\ge R_\infty(T,c'T^3)-O(T)
\ge R_\infty(T,\delta)+32\beta_3(c'-c_+)-O(T).
\tag{27.10}
$$

A sufficiently small common $T_0$ gives, for example, $g_*=16\beta_3(c'-c_+)>0$. The horizon in this private-seed estimate is an existence threshold depending on the fixed parameters. The whole-record pair and the localized priors provide the respective lower bounds, with all alternatives chosen before the private seed.

For the six-age comparison write $W(s)=s(s-1)(s-1/2)$ and

$$
P_\eta(s)=(1-\eta/128)[C_3(2s-1)+\eta W(s)],\qquad
L_\eta=[s^3]P_\eta=32+3\eta/4-\eta^2/128>32
$$

for $0<\eta\le1$. Its absolute values at the endpoints are $1-\eta/128$. At the four interior degree-five extrema $s_i=(1-\cos(i\pi/5))/2$ one has $|C_3(2s_i-1)|\le(1+\sqrt5)/4$ and $|W(s_i)|\le1/8$. All six values are strictly within the unit band. Choose $\eta$ fixed and sufficiently small that $(L_\eta/32)c_+<\bar c$. Replace the $q_j$ in (27.8) by the monomial coefficients of $P_\eta$. The residual divided by $2\delta$ is $P_\eta+O(T)$ uniformly. It lies in the unit band on any deterministic six-age family whose normalized nodes converge to these degree-five extrema. The limiting chord is $\big(y((L_\eta/32)c_T),d_2((L_\eta/32)c_T)\big)$, with the same strict physical reserves. Assign opposite half-separation errors on the six sampled ages and zero elsewhere. The fixed pair has identical sampled replies and half-gap exceeding (27.5) by $(L_\eta-32)\beta_3 c_T+O(T)$. Compact positivity of the ratio gives a uniform strict gap for all sufficiently small horizons. This finishes the proof.

**Proposition 27.2 (Leading three-query value and fresh-noise comparison).** For the same physical boxes let $D_*$ be half the maximum target gap over pairs whose noiseless contrast has zero Taylor coefficients of orders zero through two. In a known label this is the compact LP (27.2) with equations

$$
b_0^\top Pd+s/4+D_0=0,\qquad
b_1^\top Pd+D_1=0,\qquad b_2^\top Pd+D_2=0.
$$

For unknown labels maximize over the four ordered pairs of native polytopes in common plus coordinates, with their separate physical positivity constraints. As $T\downarrow0$ with $c_T$ bounded,

$$
D_*-O(\sqrt T)\le R_3(T,\delta)\le D_*+O(T).
\tag{27.11}
$$

The lower bounds of Theorem 27.1 and (27.11) continue to hold under fresh independent per-query Gaussian errors of standard deviation $\sigma$. In the sector (27.4), repeating certificate age $t_i$ a total of $n_i\ge1$ times and integrating the sample means gives risk at most (27.5) plus $\sqrt{2/\pi}\,\sigma(\sum_i\nu_i^2/n_i)^{1/2}$ with budget $\sum_i n_i$. In particular for $\sigma=o(T^3)$ four queries retain the asymptotic value in (27.5) and the three-query strict gap persists.

**Proof.** Compactness supplies a maximizing physical pair. Mix both endpoints by fraction $\sqrt T$ toward the same strictly interior uniform-temperature parameter at midpoint mass, midpoint offset and slope and zero quadratic coefficient. In common coordinates the interior point is fixed by the reflection. This preserves the three Taylor equations, leaves a contrast $O(T^3)$ in normalized $C^2$, and permits perturbations with radius proportional to $\sqrt T$ at both endpoints. The prior comparison in the theorem then loses at most $O(\sqrt T)$ including the shrinkage of the target gap.

For the upper bound use $(0,T/2,T)$ and choose the midpoint of the compatible target extrema. Compactness and closed constraints give Borel extrema on the closed feasible-reading set. Define the estimate arbitrarily outside. Any compatible pair has noiseless differences at those nodes of magnitude at most $2\delta=O(T^3)$. Quadratic interpolation after subtracting the uniform cubic Taylor tail bounds the three unscaled jet defects by $O(T^3),O(T^2),O(T)$. Mix the two endpoints by fraction $CT$ toward the common interior parameter and correct the defects at one endpoint with $V_0,V_1,V_2$. The repair has norm $O(T)$ with constant independent of the chosen $C$ for $CT\le1$. A sufficiently large fixed $C$ ensures feasibility in each native graph, and the target gap changes by $O(T)$. This proves (27.11). A bounded-error controller can simulate fresh per-query Gaussian errors using independent seed randomness. The lower bounds therefore also hold in the noisy model. Averaging independent noises at each certificate age gives the stated Gaussian contribution to expected absolute loss, and the weight asymptotic in the theorem proves the leading comparison.

### 27.3. Scope, provenance and replay

The preceding results concern the specified product of mass-proportional coefficient intervals and the strict active-face reserve. The exact finite-time certificate uses the raw stationary mass contribution and nonzero offset and slope moments. Unrestricted independent quadratic calibration instead annihilates all three moments and has a degree-five alternant at its subcritical $T^5$ scale. The independent-drift six-age separation here applies to deterministic designs with that limiting allocation, with arbitrary processing. The earlier fixed-profile Gaussian polynomial-drift calculation has a cubic contrast and the same limiting four nodes for two known profiles. Sections 25 and 26 concern an uncalibrated physical mass window, including exact three-query recovery at known mass. The present problem uses the full unknown-temperature slab, coupled to the three calibration coefficients through their common physical mass. Other coupling geometries and other active faces remain open in this analysis.

The ordinary proof dated 2 December 2026 is from [proof.txt](../four-vertex-mass-coupled-causal-20261202/proof.txt) (SHA-256 909c7aec696c221d39029a0bcfda3c29fbea1e8197172da549b8d09c845a6e90). The [independent audit](../four-vertex-mass-coupled-causal-audit-20261202/audit.txt) (SHA-256 f9059908a6f17879bcdfdef3b13d448446c7ccc44692ec52bcdfda2ff39175a5) verifies the physical lifting, both native labels, the reserve edge, the exact dual and the private-seed comparison with its qualitative horizon. The chord geometry and uniform divided differences build on the earlier mass-dual and low-query proofs cited in the submitted proof. The Gaussian innovation and truncation argument adapts section 6 of the independent-drift proof (SHA-256 56d2daf874618356129305699de8a27759d6dffe893f7489868228ad1b6a86b9). The [replay](../four-vertex-mass-coupled-causal-20261202/replay.py) (SHA-256 74ce1b5bc52a8844f7e6c9c0b1f4bfd1cf4aee98c970ce5d1c0c4ea45b667067) imports the [independent-drift replay](../four-vertex-exact-drift-optimal-design/replay.py). Run it with Python 3 and mpmath. For $M=H=1$, $\gamma=1/1024$, $q=\gamma^2$, and $T=1/256$, both labels give normalized ages approximately $(0,0.249984738592,0.749984737971,1)$, risk $0.002089558778$ and a six-age lower bound $0.002136966119$. The numerical fits, grid checks and additional independent audit calculations concern sampled instances. Continuum coverage and the uniform private-seed lower bound follow from the ordinary proof above, with no numerical value of the private-seed $T_0$ asserted. Formal coverage remains outstanding.

## 追加锚（本行以下为增补区）

## 28. All noise scales and causal query budgets for the mass-coupled four-vertex port

The conclusions below extend §27 beyond its strict reserve and its cubic scale. Fix a graph and fixed parameters $0<m_0<H$ and $\epsilon_0,\epsilon_1,\rho>0$. Write $L_+$ for the positive-graph Laplacian of §27, $L_-=UL_+U^\top$ for its reflection, $b=e_0$ for the raw port and $x=(-3,0,1,2)/\sqrt{14}$ for the target. A native parameter $(p,\alpha)$ belongs to the polytope

$$
\mathcal A=\{(p,\alpha):p_i\ge0,\ m=\mathbf 1^\top p\in[m_0,H],0\le\alpha_0\le\epsilon_0m, 0\le\alpha_1\le\epsilon_1m,-\rho m\le\alpha_2\le\rho m\}.
$$

The observation is $b^\top e^{-tL_i}p+\alpha_0+\alpha_1t+\alpha_2t^2+e(t)$ on $[0,T]$, with $|e(t)|\le\delta$ and $e$ Borel. The native parameter, label and single error curve are fixed before an independent private seed. A policy may choose Borel ages and stop based on that seed and its transcript. Repeated ages return the same value of this record. Write $R_N(T,\delta)$ for minimax expected absolute error for $x^\top p$ with hard cap $N$, and $R_\infty$ for the full-record risk.

Use plus coordinates, with $\mathcal A_+=\mathcal A$ and $\mathcal A_-=\{(Up,\alpha):(p,\alpha)\in\mathcal A\}$. The reflection fixes $b,x,\mathbf 1$, so a known label $i$ uses $\mathcal C=\mathcal A_i-\mathcal A_i$ and the unknown label uses

$$
\mathcal C=\bigcup_{i,j\in\{+,-\}}(\mathcal A_i-\mathcal A_j).
$$

In each mixed component each endpoint retains its own native physical constraints. A positive uniform vector of interior mass and any strictly interior gains at that mass give a common interior point of $\mathcal A_+$ and $\mathcal A_-$. Every component of $\mathcal C$ is a compact convex polytope with zero in its interior.

For a chord $z=(d,D)$ write $m_d=\mathbf 1^\top d$, $y=Pd=d-(m_d/4)\mathbf 1$, and $X(z)=x^\top y$. With $b_j=(-L_+)^j P b/j!$, the Taylor coefficients of $G_z(t)=b^\top e^{-tL_+}d+D_0+D_1t+D_2t^2$ are

$$
\ell_0=b_0^\top y+m_d/4+D_0,\qquad
\ell_1=b_1^\top y+D_1,\qquad
\ell_2=b_2^\top y+D_2,\qquad
\ell_j=b_j^\top y\quad(j\ge3).
$$

The centered Laplacian is invertible and $Pb$ is cyclic by the two nonzero off-diagonal entries of the centered Jacobi matrix. Hence $b_3,b_4,b_5$ are a basis of the centered space. The three calibration differences then let the first three jets vary freely as linear coordinates. The full six-jet map is onto and its kernel annihilates $X$.

**Theorem 28.1 (All critical and intermediate noise scales).** For $r=0,\ldots,5$ and $0<c<\infty$, if $T\downarrow0$ and $\delta/T^r\to c$, the whole-record limit is

$$
V_r(c)=\frac12\max\{X(z):z\in\mathcal C,\ \ell_j(z)=0\ (j<r),\ |\ell_r(z)|\le B_r c\},
\qquad B_0=2,\quad B_r=2^{2r}\ (r\ge1).
\tag{28.1}
$$

The fixed ages $T(1-\cos(i\pi/r))/2$ for $0\le i\le r$ attain this limit for $r\ge1$. Age zero attains it for $r=0$. Define

$$
D_N=\frac12\max\{X(z):z\in\mathcal C,\ \ell_j(z)=0\ (0\le j<N)\},
\qquad 0\le N\le6.
\tag{28.2}
$$

Here $D_0$ is the unobserved target half-diameter and $D_6=0$. If $T^r\ll\delta\ll T^{r-1}$ for $1\le r\le5$, the limit is $D_r$ and the $r$ extrema of degree $r-1$ suffice, with age zero for degree zero. If $\delta=o(T^5)$ the limit is zero with six fixed ages, including for $\delta=0$. If $\delta\to\infty$ the limit is $D_0$, attained with no queries. The formulas describe all subsequential regimes and each maximum can be computed as a finite maximum of component LP values.

For a fixed finite age set or the whole interval, the exact risk is half the largest $X(z)$ subject to $z\in\mathcal C$ and $|G_z(t)|\le2\delta$ at the specified ages. The endpoints of any such chord give identical readings there by assigning opposite errors of half the contrast. At a finite set put the errors equal to zero elsewhere. At the whole interval the errors are analytic. These inputs agree before sampling the seed. For the upper bound use the midpoint of the range of compatible targets. The compatible parameter set is a finite union of compact sets. For finite data or for bounded Borel records with the uniform norm, compactness and the closed constraints give an upper semicontinuous maximum and a lower semicontinuous minimum on the closed set of feasible data. The midpoint is Borel after extending it off that set.

For the critical upper bound with $r\ge1$, denote the indicated normalized nodes by $s_i$. On these nodes the degree-$r$ polynomial with coefficient $T^{j-r}\ell_j(z)$ at degree $j$ is bounded by $2\delta/T^r+O(T)$ for each feasible chord, by the uniform Taylor remainder. The Vandermonde inverse bounds each coefficient, so $\ell_j(z)$ tends to zero for $j<r$. The coefficient of $s^r$ is the sum of the node values with Lagrange weights $w_i=1/\prod_{k\ne i}(s_i-s_k)$. The sign of $w_i$ is $(-1)^{r-i}$, the value of the shifted Chebyshev polynomial $C_r(2s_i-1)$. Its leading coefficient is $2^{2r-1}$, so $\sum_i|w_i|=2^{2r-1}$. Compactness gives the upper bound in (28.1). For $r=0$ evaluate at zero.

For the lower bound choose an optimizing chord and contract it by $1-\varepsilon$ toward zero in its component, with $0<\varepsilon<1$. Write $z'$ for the contracted chord. Use a right inverse of the six-jet map to perturb its first $r$ Taylor coefficients, keeping all the others through order five fixed. Prescribe the polynomial through degree $r$, at $t=Ts$ and after division by $T^r$, to be $\ell_r(z'),C_r(2s-1)/2^{2r-1}$. The lower jet changes have size $O(T^{r-j})$ for $j<r$ and give an $O(T)$ change of chord, admissible by the interior of the component. The contrast on the whole interval is bounded by $T^r(2(1-\varepsilon)c+O(T))$, which is at most $2\delta$ for small $T$. For $r=0$ the contracted constant term and the uniform $O(T)$ remainder yield the same conclusion. Let first $T$ and then $\varepsilon$ tend to zero.

For an intermediate regime, interpolate through degree $r-1$ at the $r$ fixed ages. It bounds each $T^j\ell_j$ by $O(\delta+T^r)$ for $j<r$, forcing those jets to vanish in the limit. Every chord in that kernel has whole-interval contrast $O(T^r)$ and is eventually feasible. For $\delta=o(T^5)$ interpolate through degree five to force all six jets to vanish in the limit. For $\delta\to\infty$ all chords are eventually feasible by the uniform bound on $G_z$. To see exhaustiveness, pass to a subsequence on which the six ratios have limits in $[0,\infty]$. Their ordering under successive division by $T$ yields one of the regimes above.

In particular $\delta/T^3\to0$ includes $T^4\ll\delta\ll T^3$ with limit $D_4$, the quartic critical and intermediate regimes with limits $V_4(c)$ and $D_5$, the quintic critical regime with limit $V_5(c)$, and the finer zero limit. Under §27's reserve, the known-label cubic limit is $-(A_0\beta_0+A_1\beta_1)/2+32\beta_3c$, from the bounds on $m_d/4+D_0$, $D_1$ and $\ell_3$, with matching chords from §27. At its $c=0$ endpoint this gives $D_4$ under the same reserve.

### 28.2. Causal policies with a hard cap

**Theorem 28.2 (Sharp leading risk for every hard cap).** For each $1\le N\le6$ and $\delta=o(T^{N-1})$, one has $R_N(T,\delta)\to D_N$, including for zero errors. Zero queries give $D_0$ exactly. In the positive critical regime $r$, the leading risk is $D_N$ for $N\le r$ and $V_r(c)$ for $N\ge r+1$. In the intermediate regime of Theorem 28.1 it is $D_N$ for $N<r$ and $D_r$ for $N\ge r$. When $\delta=o(T^5)$ the limit is $D_N$ for $N\le6$ and zero for $N>6$. When $\delta\to\infty$ it is $D_0$ for every cap.

For the upper bound at cap $N$, interpolate through degree $N-1$ at $N$ distinct fixed normalized ages, using age zero when $N=1$. Any compatible chord satisfies $T^j\ell_j=O(\delta+T^N)$ for $j<N$, hence all such jets vanish in the limit. Compactness and the compatible midpoint give $\limsup R_N\le D_N$.

For the lower bound take native endpoints attaining (28.2), and in common plus coordinates contract both toward the same common interior parameter by a fixed fraction $\varepsilon\in(0,1)$. The target gap becomes $2(1-\varepsilon)D_N$. Each contracted endpoint has a positive radius of feasible perturbations in those coordinates. Write $g_+(t),g_-(t)$ for their base responses, using these signs solely to distinguish the high and low target. Their contrast at $t=Ts$ is $O(T^N)$ in $C^{N-1}[0,1]$ because the first $N$ Taylor coefficients vanish.

Fix directions $v_j$ from a right inverse of the first $N$ jets and let $F_j(t)$ be their response. Perturb either base input in those coordinates by $\sum_{j<N}Z_jv_j$, with $Z\sim\mathcal N(0,T I_N)$, using the identically zero error curve. To obtain two physical priors, restrict each Gaussian to the same small fixed centered ball in coefficient space. Their target means are unchanged by symmetry, and total variation between the truncated and untruncated law of each transcript is at most the Gaussian tail outside the ball, by data processing. The input and its label are drawn independently of and before the seed.

We first bound the information for the untruncated laws. For any sequence of at most $N$ ages there is a shift $d$ such that $\sum_{j<N} F_j(t)d_j=g_+(t)-g_-(t)$ on the sequence, with $\|d\|=O(T)$ uniformly in the ages. Indeed $F_j(Ts)/T^j=s^j+O(T^{N-j})$ in $C^{N-1}$. Extend the distinct normalized nodes to $N$ nodes and apply successive Newton divided differences in sorted order. The transformed matrix of the scaled functions differs by $O(T)$ from the triangular Newton matrix of $1,s,\dots,s^{N-1}$ with unit diagonal and bounded entries. The divided-difference mean value bound gives uniformity even when nodes approach one another. The transformed right side is $O(T^N)$ by its differentiated Taylor bound. The scaled coefficients are $O(T^N)$, so the actual coefficient $d_j$ is $O(T^{N-j})$. Repeated ages impose the original equation again. The minimum-norm solution has the same $O(T)$ bound.

Condition on the seed and a common transcript prefix. Let $A_k$ contain the first $k$ response rows, and let $a_\pm$ contain the corresponding base readings. For either prior the coefficient has conditional Gaussian mean $A_k^\dagger(Y-a_\pm)$ and covariance $T$ times the projection onto $\ker A_k$, where $A_k^\dagger$ is the Moore–Penrose inverse. This follows by induction. The next age and response row are fixed by the prefix. Conditioning on a nonzero innovation is Gaussian regression, and a deterministic reply adds only a redundant constraint. Stopping can be padded by a fixed dummy symbol.

Write $d_k$ for the minimum-norm solution of $A_k d=a_+-a_-$. Let $a$ be the next row and $\rho_k=\operatorname{proj}_{\ker A_k}a^\top$. The difference of predictive means is $g_+(t)-g_-(t)-a d_k=\rho_k^\top d_{k+1}$ since $d_k$ is the orthogonal projection of $d_{k+1}$ onto the preceding row span. When $\rho_k=0$ the two point masses agree, including at repeats. Otherwise both variances are $T\|\rho_k\|^2$, and conditional relative entropy is the square of $\langle \rho_k/\|\rho_k\|,d_{k+1}\rangle$ divided by $2T$. These kernels give mutually absolutely continuous transcript laws. Along each path the nonzero normalized innovations are orthonormal and all prefix shifts are projections of the terminal shift. Their squared projections sum to at most the terminal squared norm, $O(T^2)$. Integrate the relative entropy chain rule over the common seed law to get $O(T)$, uniformly over Borel policies. Pinsker gives total variation $O(\sqrt T)$, and adding both truncation tails still gives $o(1)$.

Clip the estimate $W$ to the global target interval of length $2D_0$. The average risk under the two physical priors is at least half their target-mean gap minus $|\mathbb E_+W-\mathbb E_-W|/2$, using the two signed lower bounds on absolute loss. The subtraction is at most $D_0$ times the transcript total variation. The Bayes risk lower-bounds the worst-case risk, including for private-seed policies with early stopping. Let $T\downarrow0$ and then $\varepsilon\downarrow0$. The other noise regimes follow by combining this result with the fixed-age designs and whole-record lower bounds of Theorem 28.1.

### 28.3. Positive physical quintic example

**Corollary 28.3 (Exact leading quintic crossover and six-query threshold).** Take $M=256$, $\gamma=1$ and $q=1/256$, with any of the fixed physical calibration polytopes above. In plus coordinates let $v$ be the centered vector with $b_3^\top v=b_4^\top v=0$ and $b_5^\top v=1$. Then

$$
\kappa=x^\top v=
\frac{12956325508499374560\sqrt{14}+89553749954471699374080\sqrt{42}}
     {2101512137030184983336953}>0 .
\tag{28.3}
$$

For $\delta/T^5\to c\in[0,\infty)$ the whole-record leading risk is $\min(D_5,512\kappa c)$, with $D_5>0$. Six is the minimum cap attaining the leading risk precisely for $0\le c<D_5/(512\kappa)$. At equality and above, five suffice for the leading risk. These statements hold with either label convention, using its own $D_5$.

The centered Jacobi matrix is

$$
\begin{pmatrix}32&-\sqrt2&0\\-\sqrt2&63/2&1/256\\0&1/256&65/2\end{pmatrix},
$$

with port $(\sqrt3/2,0,0)^\top$ and target $(-6/\sqrt{42},0,1/\sqrt7)^\top$ in its centered basis. The exact solve of the three rows $b_3^\top,b_4^\top,b_5^\top$ can be computed by applying the following inverse column in that basis,

$$
v=\frac{1}{300216019575740711905279}
\begin{pmatrix}
-4318775169499791520\sqrt3\\
-34615088347134033920\sqrt6\\
89553749954471699374080\sqrt6
\end{pmatrix}.
$$

The separate replay verifies the three equations and (28.3) in exact arithmetic. On the first-five-jet kernel $y=v\ell_5$ and $X=\kappa\ell_5$. Each component's intersection with the kernel projects onto an interval containing zero in its interior, so their union is an interval. Its symmetry follows from exchanging ordered endpoints. Thus (28.1) gives the stated minimum with $B_5=1024$. Theorem 28.2 gives $D_5$ at cap five, and smaller caps have at least that limiting risk. Six ages achieve the whole-record limit. For any sequence strictly below saturation the positive limiting gap also separates the risks at cap five and at cap six for all sufficiently small $T$.

### 28.4. Sources and scope

The ordinary proofs build on the positive graph and native mass-conditioned parameter set of §27 and use the classical Chebyshev leading-coefficient identity. The independent all-scale audit derives the quintic gain directly from the vertex matrix as well as by a centered calculation. The causal proof extends §27's Gaussian transcript method to every jet rank, using a single random physical perturbation so repeated queries read the same record. The independent causal audit verifies uniform interpolation and the relative entropy argument. Formal coverage of the new claims remains outstanding. [All-scale proof](../four-vertex-full-noise-scales-20261202/proof.txt) · [Causal proof](../four-vertex-full-noise-scales-20261202/causal-budget.txt) · [Independent all-scale audit](../four-vertex-full-noise-scales-20261202/audit.txt) · [Independent causal audit](../four-vertex-full-noise-scales-20261202/causal-budget-audit.txt) · [Exact SymPy replay](../four-vertex-full-noise-scales-20261202/replay.py) · [Theory PR #217](https://github.com/the-omega-institute/trureturing-source-theories/pull/217)

The limits are pointwise in fixed graphs and fixed positive slab and gain widths. The preceding thresholds concern leading risk. Section 27 gives the finite-time exact cubic result in its stated reserve.

## 追加锚（本行以下为增补区）

## 29. Fixed-mass calibration and the sharp finer-noise coefficient

**Theorem 29.1 (Mass boundaries and all positive graph parameters).** In the setting of §28 allow $0\le m_0\le H$ with $H>0$ and keep the three positive calibration widths. The whole-record and hard-cap limits of §28 hold, including when $m_0=H$ fixes the total mass. At every graph parameter allowed by §27 there is a strictly positive coefficient $\kappa$ for which the quintic leading value is $\min(D_5,512\kappa c)$ at $\delta/T^5\to c\in[0,\infty)$. Below $D_5/(512\kappa)$, six is the minimum number of queries attaining the whole-record leading risk. At the threshold and above, five attain that leading risk.

For $m_0<H$, the uniform temperature vector of mass $(m_0+H)/2$ has positive native entries and gives strict slack in both reflected parameter polytopes after choosing interior gains. This includes $m_0=0$. For $m_0=H$, use the uniform vector of mass $H$ with interior gains in the two affine mass slices. The centered component provides independent jets of orders three, four and five. Then the three gains set the lower jets. Thus a right inverse of all six jets takes values in the space of perturbations of zero total mass. The chord construction and the Gaussian perturbations for the causal lower bound take place within that space, with relative interior used at fixed mass. The sample interpolation argument requires the same six independent response functions.

For the coefficient, write $J$ for the centered plus matrix, $c_b=\sqrt3/2$ and $a=\sqrt2\gamma$. Let $v$ have $b_3^\top v=b_4^\top v=0$ and $b_5^\top v=1$. With $W=J^3v$, the first two equations give $W_1=W_2=0$. The third uses $(J^2e_1)_3=-aq$, giving $W_3=120/(c_baq)$. Conjugate $J$ by $\operatorname{diag}(1,1,-1)$. The result is positive definite and has strictly negative adjacent off-diagonal entries. By cofactors, its inverse has strictly positive diagonal and strictly positive entries off the diagonal. The inverse cube has the same strict positivity. Undoing the conjugation gives $v_1<0<v_3$. In these coordinates $x_1<0$, $x_2=0$ and $x_3>0$, so $\kappa=x^\top v>0$. Reflection preserves the target and the gain.

On the first-five-jet kernel, $X=\kappa\ell_5$. The projection of each chord polytope's intersection with this kernel onto $\ell_5$ is a compact interval containing zero in its interior. Their union is also an interval, and $\kappa$ times its right endpoint is $2D_5$. The leading value at finite $c$ follows from the constraint $|\ell_5|\le 1024c$. Within this scale the five-query risk tends to $D_5$, and the six fixed ages attain the whole-record limit.

**Corollary 29.2 (Rate below the quintic scale).** For $0<\delta=o(T^5)$, the whole-record risk and the risk at the six fixed Chebyshev extrema both equal $(512\kappa+O(T))\delta/T^5$. At $\delta=0$, six fixed ages recover the target exactly for sufficiently small $T$.

Take a fixed right inverse $R$ of the six jets. For $j=0,\ldots,5$ set $F_j(T,s)=T^{-j}G_{Re_j}(Ts)$ with $e_j$ the corresponding coordinate vector. These features are $s^j+O(T^{6-j})$ uniformly on $[0,1]$. Chords with equal jets have identical signals and targets, so $G_z(Ts)=\sum_j T^j\ell_j(z)F_j(T,s)$. On the six extrema the feature matrix differs from its limiting Vandermonde matrix by $O(T)$. The inverse top row has absolute sum $512+O(T)$. Hence chord feasibility at the nodes forces $|T^5\ell_5|\le(1024+O(T))\delta$ and $|T^j\ell_j|=O(\delta)$ in each lower degree. Write $X$ as a linear combination of $\ell_3,\ell_4,\ell_5$, with coefficient $\kappa$ in degree five. Its half-gap is at most $(512\kappa+O(T))\delta/T^5$.

For attainment take $T^j\ell_j$ to be the polynomial coefficients of $2\delta C_5(2s-1)/(1+CT)$ and apply the right inverse. For fixed large $C$, the uniform feature error is absorbed by the factor $1+CT$ and the signal difference is at most $2\delta$ on the entire interval. The chord has norm $O(\delta/T^5)=o(1)$ in the ambient chord space and lies in the interior neighborhood of a physical chord polytope. The highest coefficient is $1024\delta/(1+CT)$ and the lower coefficients give $O(T\delta/T^5)$ in the target. The fixed pair attains the leading coefficient by the chord lower bound of §28. At zero error the invertible feature matrix recovers all six jets.

## 追加锚（本行以下为增补区）

## 30. A zero-net-mass drive on the positive metric lift

Use the four-vertex reflected Laplacians of §27 and their positive unit-edge lift with four degree-one tips, capacity four, core conductance matrices $B_\pm=h_\tau(L_\pm)$, and lead conductance $c=1/(2\tau)$. Start the graph at zero temperature. Drive the original tip $0$, ground two hidden tips, and impose zero flux at the remaining tip $j$. Read the integrated current at tip $0$ in additive Brownian noise of variance rate $\sigma^2>0$. The control is predictable in the observed record and a private seed. It obeys $|V|\le1$, $\int_0^T V=0$ and $\int_0^T|V|\le 2B$ on each path, with $0<B\le T/2$. Use controls for which the observation equation with the specified seed has uniqueness in law under the models in question. Discontinuous temperature pulses are permitted through the weak integrated response. [Positive metric lift, §26](PASSIVE_METRIC_GRAPH_DIFFUSION.md#26-exact-positive-spectral-lift-to-four-degree-one-tips)

In Laplace variable $p$, put $z=\sqrt{\tau p}$, $w=e^{-z}$, $\mu=c(3\cosh z-2)$ and $\phi=(z/\sinh z)/(3\cosh z-2)^2$. The four-tip admittance is
$$
S_i=c(z/\sinh z)\big[\cosh z\,I-c(B_i+\mu I)^{-1}\big]
=R I+\phi B_i(I+B_i/\mu)^{-1},
\qquad R=c(z/\sinh z)\,[\cosh z-c/\mu].
$$
Indeed an interval of conductivity $k$ gives the conormal matrix $k(z/\sinh z)\left(\begin{smallmatrix}\cosh z&-1\\-1&\cosh z\end{smallmatrix}\right)$. The core incidence conductance is $2c$ with each loop counted twice, and a lead adds $c$, giving the indicated Schur complement. Since the reflection fixes tip $0$, the two $S_{i,00}$ coincide. Terminating at tip $j$ leaves the difference $S_{-,j0}^2/S_{-,jj}-S_{+,j0}^2/S_{+,jj}$. Each $S_i/z$ is analytic in $w$ near zero, with value $cI$, and $(S_i/z)_{j0}=(8/9)w^3B_{i,j0}+O(w^4)$. Hence the difference is $z\sum_{n\ge6}d_nw^n$, with $d_6=-K_j$ and
$$
K_j=\frac{64}{81c}(B_{+,j0}^2-B_{-,j0}^2).
$$
For the graph pair in §27, $K_j\ne0$ for all three $j$ at sufficiently small fixed $\tau$. In the centered three-dimensional coordinates $h_\tau(J)_{12}=-a+O(\tau)$, $a>0$. Reflection reverses this entry and fixes the other two coordinates in the column from tip $0$. The $j$th physical component of the signed direction has nonzero coefficient, so $B_{+,j0}-B_{-,j0}\ne0$ at sufficiently small $\tau$. Both entries are strictly negative by positivity of the lift.

The step response gap is the inverse Laplace transform of $z\sum_n d_ne^{-nz}/p$:
$$
d(t)=\sqrt{\tau/(\pi t)}\sum_{n\ge6}d_n e^{-n^2\tau/(4t)}.
$$
Analyticity at $w=0$ bounds the coefficients geometrically. The series and each time derivative converge absolutely on compact positive time intervals by the Gaussian term. At sufficiently large positive $p$ the sums of absolute Laplace integrals converge geometrically. Thus the transform identifies the causal step response. Orient the labels so $d(t)>0$ for small $t$. With $A=9\tau$ and $C=|K_j|\sqrt{\tau/\pi}$,
$$
d(t)=C t^{-1/2}e^{-A/t}\big[1+O(e^{-13\tau/(4t)})\big].
$$
Its derivative $g$ is positive and increasing for sufficiently small positive time. This follows by differentiating the normally convergent series, since both the first and second derivatives of the $n=6$ term have positive leading coefficients and the $n\ge7$ terms have exponentially smaller magnitude. Extend $g$ by zero to nonpositive lag. The actual difference of integrated currents under a single realized drive is the time integral of $h_V=g*V$.

**Theorem 30.1 (Exact known-background zero-net-mass optimum).** For sufficiently small $T$ the deterministic drive $V_B=\mathbf1_{[0,B]}-\mathbf1_{[T-B,T]}$ maximizes the absolute gap pointwise among admissible paths. Put $h_B=g*V_B$. With known background the exact minimax error for any causal policy is $\Phi(-\|h_B\|_2/(2\sigma))$, attained by $V_B$. Its energy satisfies
$$
\|h_B\|_2^2\sim
\big(1-e^{-AB/T^2}\big)^2\frac{K_j^2T}{18\pi}e^{-2A/T}
$$
uniformly over $0<B\le T/2$.

For each observation time $t$, the weight $g(t-s)$ decreases in $s$. An admissible path has equal positive and negative masses $k\le B$. Moving positive mass to $[0,k]$ and negative mass to $[T-k,T]$ maximizes the signed weighted difference by monotone rearrangement. The resulting difference increases with $k$ up to $T/2$, and changing the sign of the drive bounds the other sign by the same envelope. Hence $|h_V|\le h_B$. Under the minus label the actual Brownian innovation $W$ gives log likelihood $M_T-Q_T/2$, with $M_T=\int h_V\,dW/\sigma$ and $Q_T=\int h_V^2/\sigma^2\le I=\|h_B\|^2/\sigma^2$. This is the exponential change of measure for the difference of the integrated responses. Its martingale has bounded quadratic variation, and uniqueness in law identifies the tilted controlled observation. Conditional on the transcript, add a scalar of variance $I-Q_T$, centered under minus and with mean $I-Q_T$ under plus. The new log likelihood is $M_T$ plus that scalar minus $I/2$. Its law under minus is normal with mean $-I/2$ and variance $I$ by the bounded quadratic-variation characteristic-function identity. Under plus the law is its exponential tilt. Thus its equal-prior Bayes error is $\Phi(-\sqrt I/2)$. This lower bounds the original worst-label error. The deterministic $V_B$ attains the normal likelihood with the same error under both labels.

For the energy, let $f_B(t)=d(t)-d(t-B)$ using zero negative times. The delayed subtractive pulse gives $(1-C_0 e^{-A/T})f_B\le h_B\le f_B$, because $T-B\ge T/2$ and $g(x/2)/g(x)\le C_0e^{-A/T}$ for $0<x\le T$. Write $L=T^2/A$ and $\mu_B=1-e^{-B/L}$. At $t=T/(1+yT/A)$ for fixed $y$, the ratio $f_B(t)/(\mu_B d(t))$ tends uniformly to one over the budgets. For $B/L$ in a bounded positive interval this follows by integrating $(\log d)'=A/t^2-1/(2t)+O(t^{-2}e^{-13\tau/(4t)})$ over $[t-B,t]$. For $B/L\to0$ integrate the same derivative and use $1-e^{-x}\sim x$. For $B/L\to\infty$ use the lower derivative bound $A/(2t^2)$, or $f_B=d$ if $B\ge t$. In all cases the ratio is bounded by a constant times $(T/t)^2$ by $f_B/d\le\min(1,C_1B/t^2)$ and $\mu_B\ge c_1\min(1,B/L)$. After the endpoint substitution, dominated convergence gives $\|h_B\|^2\sim (\mu_B d(T))^2 L/2$, the displayed value.

## 31. Exact causal minimax with a finite-dimensional drift

**Theorem 31.1 (Projected information and deterministic attainment).** In the observation model of §30 let the unknown additive current belong to any finite-dimensional real subspace $\mathcal F$ of $L^2(0,T)$. Its coefficients can differ across the two labels and are fixed before the seed. With $\Pi$ the orthogonal projection onto $\mathcal F$, put
$$
J=\max_V\|(I-\Pi)(g*V)\|_2^2
$$
over deterministic admissible paths. The exact minimax error over all admissible causal policies is $\Phi(-\sqrt J/(2\sigma))$. The same conclusion holds with $NJ$ for $N$ repetitions, independent Brownian noises, separate budgets and an arbitrary drift in $\mathcal F$ in each repetition, even with policy adaptation across repetitions.

Let $f(t)$ be an orthonormal basis vector of functions for $\mathcal F$. Under each label choose the same $N(0,\ell^2 I)$ prior for its coefficient vector, independently of the private seed. For the observed record minus the actually driven physical integrated mean write $X_\theta$. On identical records $dX_+=dX_--h_V\,dt$. Relative to the zero-background law of label $\theta$, a prescribed drift coefficient $\xi$ gives log likelihood $\xi^\top z_\theta-\xi^\top G_t\xi/(2\sigma^2)$, where $z_\theta=\sigma^{-2}\int_0^t f\,dX_\theta$ and $G_t=\int_0^tff^\top$. The deterministic $L^2$ change of drift is a true exponential martingale, and uniqueness in law identifies the new record with its seed. Gaussian integration gives a log evidence of the form $c_t+z_\theta^\top A_tz_\theta/2$, where $A_t=(\ell^{-2}I+\sigma^{-2}G_t)^{-1}$. Under the minus mixture the posterior mean is $a_t=A_tz_-(t)$. The compensated process $dI_-=(dX_--f^\top a_t\,dt)/\sigma$ is Brownian in the observation filtration because the conditional drift is the posterior mean and its quadratic variation is $dt$. Differentiation gives $da_t=A_tf\,dI_-/\sigma$.

Put $H_t=\int_0^t f h_V$ and $u_t=\sigma^{-2}A_tH_t$. Since $z_+-z_-=-\sigma^{-2}H_t$, subtract the log evidences and add the physical likelihood between zero-background reference laws. This gives
$$
\log\frac{dP_+}{dP_-}
=\sigma^{-2}\int h_V\,dX_- -\frac{\|h_V\|^2}{2\sigma^2}
 -\sigma^{-2}a_T^\top H_T+\frac{H_T^\top A_TH_T}{2\sigma^4}.
$$
After inserting the innovation, integration by parts in $a^\top H$ gives the stochastic part $\int(h_V-f^\top u_t)\,dI_-/\sigma$. The derivative of $H_t^\top A_tH_t/\sigma^4$ is $[2h_V f^\top u_t-(f^\top u_t)^2]/\sigma^2$. Thus the likelihood has the compensated martingale form of Theorem 30.1 with quadratic variation
$$
Q_T=\sigma^{-2}\left(\|(I-\Pi)h_V\|^2+
  \frac{\sigma^2}{\sigma^2+\ell^2}\|\Pi h_V\|^2\right).
$$
This uses $G_T=I$. The formula holds for each realized control path. The bound is at most $\sigma^{-2}\big[J+\sigma^2\sup_V\|h_V\|^2/(\sigma^2+\ell^2)\big]$. Gaussian completion gives the corresponding prior Bayes lower bound for every policy, and the minimax over prescribed drift coefficients is at least the prior bound. Let $\ell$ tend to infinity. Independent priors in separate repetitions give the same inequality by concatenating the innovations and adding their quadratic variations.

The amplitude, total net mass and absolute mass constraints define a weak-star compact subset of $L^\infty$. The translates of the continuous lag kernel are norm compact in $L^1(0,T)$, so weak-star convergence of drives gives uniform convergence of their convolved gaps. Hence a maximizing deterministic drive exists. For that drive subtract the known average integrated physical mean and integrate the increments against $(I-\Pi)h_V$. This statistic has variance $\sigma^2\|(I-\Pi)h_V\|^2$ and means $\pm\|(I-\Pi)h_V\|^2/2$ for every drift. Sum these statistics in repeated observations. Their sign tests attain the stated error when $J>0$. For $J=0$ an independent fair choice attains risk $1/2$.

## 32. A sharp growing-degree polynomial threshold

**Theorem 32.1 (Limiting information fraction).** In Theorem 31.1 let $\mathcal F$ be the polynomials of degree at most $m(T)$. If $m(T)\sqrt{T/A}\to\lambda\in[0,\infty]$, then $J/\|h_B\|^2\to e^{-2\lambda^2}$ uniformly over $0<B\le T/2$. For finite $\lambda$, $V_B$ attains the same leading projected information. For a fixed target risk in $(0,1/2)$ the leading repetition count is multiplied by $e^{2\lambda^2}$ relative to the known-background experiment.

Take $L=T^2/A$ and $u_T(t)=e^{-(T-t)/L}$. Uniformly in all admissible drives and budgets,
$$
\|h_V-h_V(T)u_T\|_2=o(\mu_B d(T)\sqrt L).
$$
To prove this, take $t=T-Ly$ for bounded $y\ge0$. For input times $s\le T^{3/2}$ the ratio $g(T-Ly-s)/g(T-s)$ tends uniformly to $e^{-y}$ by the leading physical impulse term. Indeed the reciprocal-lag exponential difference is $yT^2/[(T-Ly-s)(T-s)]$, which tends to $y$. The later input times contribute at most $\min\{2B g(T-T^{3/2}),d(T-T^{3/2})\}$, exponentially small relative to $\mu_B d(T)$ uniformly in $B$ since $\mu_B$ is comparable to $\min(1,B/L)$. The pointwise envelope gives a uniform bound on $|h_V(t)|/(\mu_B d(T))$ by $C_2(T/t)^{5/2}e^{-A(1/t-1/T)}$. In variable $y$ this is bounded by $C_3e^{-y/2}$. Dominated convergence proves the estimate. The endpoint value of $h_B$ is asymptotic to $\mu_B d(T)$ uniformly, and its squared norm is asymptotic to $(\mu_B d(T))^2L/2$.

Rescale time to $x=t/T\in[0,1]$ and put $\epsilon=T/A$. The vector is $v_\epsilon(x)=e^{-(1-x)/\epsilon}$. The orthonormal polynomials are $\sqrt{2n+1}P_n(2x-1)$, where $P_n(1)=1$. For bounded $n\sqrt\epsilon$ and bounded $y\ge0$, $P_n(1-2\epsilon y)-J_0(2n\sqrt{\epsilon y})\to0$ uniformly. This follows from the exact series with coefficients $(-1)^k\binom nk\binom{n+k}{k}$ on powers of $\epsilon y$. For each fixed $k>0$, the scaled coefficient approaches $(-1)^k(n^2\epsilon)^k/(k!)^2$ uniformly on bounded $n\sqrt\epsilon$. The bound $(2n^2\epsilon y)^k/(k!)^2$ controls the tails. Since $|P_n|$ and $|J_0|$ are at most one on the respective real domains, the projection integrals are uniformly
$$
\int_0^1v_\epsilon(x)P_n(2x-1)\,dx
=\epsilon\,\big[e^{-n^2\epsilon}+o(1)\big].
$$
Here $\int_0^\infty e^{-y}J_0(2a\sqrt y)\,dy=e^{-a^2}$ by the absolutely integrable power series. The total squared norm is $\epsilon(1-e^{-2/\epsilon})/2$. Squaring and summing through $m$ gives the Riemann integral $\int_0^\lambda 4r e^{-2r^2}\,dr=1-e^{-2\lambda^2}$ for the projected fraction at finite $\lambda$. Monotonicity in $m$ gives projected fraction one for $\lambda=\infty$.

The pointwise envelope forces $|h_V(T)|\le h_B(T)$. Orthogonal projection has norm one, so the uniform approximation gives
$$
\sup_V\|(I-\Pi)h_V\|_2
=h_B(T)\|(I-\Pi)u_T\|_2+o(\|h_B\|).
$$
The upper bound uses the endpoint envelope and the lower bound uses $V_B$. The residual information fraction and repetition factor follow from Theorem 31.1. At infinite scaled degree the normalized information vanishes. Simultaneous hidden boundary control and the uniform limit over degenerating graph parameters remain open.

## 追加锚（本行以下为增补区）

## 33. Repeated records with one shared drift

**Theorem 33.1 (Exact cancellation and the odd-record limit).** Use the model of §§30–32 with $N$ independent noise records beginning from zero temperature and with separate signed drive budgets. Suppose that, conditional on the hypothesis, the same deterministic unknown current $b\in L^2(0,T)$ occurs in each record. The two labels may have different currents, fixed before the private seed. For even $N$ and arbitrary shared currents, the exact minimax risk is the known-background value $\Phi(-\sqrt N\|h_B\|/(2\sigma))$ for sufficiently small $T$. When $b$ ranges over a finite-dimensional subspace $\mathcal F$, the exact minimax risk for every $N$ is $\Phi(-\sqrt{J_N}/(2\sigma))$, where
$$
J_N=\max_{V_1,\ldots,V_N}
\left[\sum_{i=1}^N\|h_{V_i}\|^2-\frac1N\left\|\Pi\sum_{i=1}^N h_{V_i}\right\|^2\right]
$$
and $\Pi$ is the projection onto $\mathcal F$. For fixed odd $N$, let $\mathcal F$ consist of polynomials through degree $m(T)$ with $m(T)\sqrt{T/A}\to\lambda\in[0,\infty]$. Then
$$
\frac{J_N}{\|h_B\|^2}\ \longrightarrow\ N-\frac{1-e^{-2\lambda^2}}{N}
$$
uniformly over $0<B\le T/2$. Pulse signs with total sign one or minus one attain the leading energy.

For even $N$ select deterministic signs $a_i\in\{-1,1\}$ summing to zero and use $a_iV_B$. Subtract the known average of the two physical integrated means from each observation. The corrected readout increments $dX_i$ have current $\pm a_i h_B/2+b$. The statistic $\sum_i a_i\int h_B\,dX_i$ removes the shared current exactly. Its means are $\pm N\|h_B\|^2/2$ and its variance is $N\sigma^2\|h_B\|^2$. The known-background lower bound applies to the prescribed zero drift under both labels and allows arbitrary feedback across observations. It follows by adding the quadratic variations from Theorem 30.1 over the reset records.

For a finite-dimensional $\mathcal F$, regard the reset records as disjoint segments of one sequential experiment. Apply the likelihood proof of Theorem 31.1 to the shared drift subspace $\{(b,\ldots,b):b\in\mathcal F\}$ on this disjoint union. Its orthonormal basis repeats each basis function divided by $\sqrt N$ on every segment. The Gaussian nuisance coefficient is therefore sampled once before the record and seed. Its posterior persists across the resets. The information identity applies to the realized path on the whole disjoint union. The product path set is weak-star compact and the projected norm attains its maximum there. The common component of the orthogonal projection of $(h_{V_i})_i$ is $\Pi(\sum_i h_{V_i})/N$. Substitution gives $J_N$, and the deterministic projected statistic attains its risk under every prescribed drift.

Use $u_T$ from Theorem 32.1. Uniformly over admissible paths each $h_{V_i}$ differs from $h_{V_i}(T)u_T$ by $o(\|h_B\|)$ in $L^2$. Set $a_i=h_{V_i}(T)/h_B(T)\in[-1,1]$ and $\beta_T=\|\Pi u_T\|^2/\|u_T\|^2$. Up to an error $o(1)$ uniform over the budgets and controls, the normalized projected energy is
$$
\sum_i a_i^2-\frac{\beta_T}{N}\left(\sum_i a_i\right)^2.
$$
This is convex on the cube because $0\le\beta_T\le1$ and $(\sum_i a_i)^2\le N\sum_i a_i^2$. A maximum occurs at a vertex by expressing every point as a convex combination of the vertices. There $\sum_i a_i^2=N$, and the minimal absolute sign sum is zero for even $N$ and one for odd $N$. These endpoint values occur on the actual deterministic designs $a_iV_B$. The polynomial projection limit of Theorem 32.1 is $\beta_T\to1-e^{-2\lambda^2}$, giving the odd-record formula. The graph and the hidden zero-flux action stay fixed in this time limit.

## 追加锚（本行以下为增补区）

## 34. Exact record contrasts for shared heat-current nuisance

Use the physical Robin pair, Brownian observations of integrated current, and zero-net pathwise input budgets of §§30–33. Keep the selected hidden action fixed and use a sufficiently short window for its physical envelope. The noise variance rate is $\sigma^2$ with $\sigma>0$, and each budget satisfies $0<B_i\le T/2$. On each label the deterministic nuisance lies in $L\otimes L^2(0,T)$ for a known record subspace $L\subseteq\mathbb R^N$. The time functions are fixed before the private seed. Let $P$ be the Euclidean projection onto $L^\perp$. The admissible policies may adapt within and across records. Their observation laws are well posed as in §31.

**Theorem 34.1 (Exact minimax energy for a known record subspace).** For equal positive budgets and the physical envelope $h_B$ of §30, put $E_B=\|h_B\|_2^2$ and $C(L)=\max_{s\in\{-1,1\}^N}\|Ps\|^2$. The minimax error is
$$
\Phi\!\left(-\frac{\sqrt{E_B C(L)}}{2\sigma}\right).
$$
Opposing pulses with a deterministic maximizing sign vector attain it.

Take increasing finite-dimensional time subspaces $F_m$ with dense union. For nuisance restricted to $L\otimes F_m$, the proof of Theorem 31.1 on the concatenated reset intervals gives the exact deterministic projected energy
$$
J_m=\max_{h}\|(I-\Pi_{L\otimes F_m})h\|_2^2 .
$$
Here $h$ ranges over the compact set of actual deterministic gap tuples. It is compact because the bounded pathwise input sets are weak-star compact and the Volterra convolution against the continuous gap kernel has a uniformly equicontinuous image. Pointwise convergence under weak-star convergence and the uniform modulus give uniform convergence on the time interval. Orthogonal projection onto $L\otimes F_m$ converges strongly to that onto $L\otimes L^2$, uniformly on this compact set by the projection norm bound and a finite net. Thus $J_m$ tends to $J=\max_h\|Ph\|_2^2$. The restricted nuisance minimax risks give lower bounds on the full minimax risk and converge to the Gaussian expression with energy $J$.

At every time the simultaneous physical envelope puts $h(t)$ in $|h_B(t)|[-1,1]^N$. The positive semidefinite quadratic $v\mapsto\|Pv\|^2$ is convex and achieves its cube maximum at a sign vertex. Hence $J\le E_B C(L)$. The same sign vertex is realized at every time by the corresponding signed physical pulses, giving equality. A projected matched-filter test cancels every $L\otimes L^2$ drift and gives the attained Gaussian error. The lower bound from finite-dimensional restrictions holds for arbitrary controls allowed by the sequential observation model.

**Corollary 34.2 (Exact shared drift and integer calibration).** If $L=\operatorname{span}\{a\}$ for a known nonzero gain vector $a$, the information coefficient is
$$
C(L)=N-\frac{\min_{s\in\{-1,1\}^N}(a^\top s)^2}{\|a\|^2}.
$$
For $a=\mathbf1$ this is $N$ at even $N$ and $N-1/N$ at odd $N$. For positive binary integer gains, deciding whether the entire known-background information $N E_B$ is attainable is weakly NP-complete. If it is unattainable the information loss is at least $E_B/\|a\|^2$.

The displayed formula is the projection onto the orthogonal complement of $a$. With integer gains, an equal-sum partition is equivalent to a sign vector of zero sum against $a$, with the gains as weights. If no such sum exists its absolute value is at least one. Subset-sum dynamic programming in the total gain finds a minimizing absolute sum and yields the attaining pulse signs. This classification concerns exact balance of the deterministic physical design.

**Proposition 34.3 (Different reset budgets).** Fix the number $N$ of records. Allow positive budgets $B_i\le T/2$ and a known subspace $L$ that can vary with $T$. Write $u_T(t)=\exp[-A(T-t)/T^2]$, $a_i=|h_{B_i}(T)|$, and
$$
Q_T=\max_{s\in\{-1,1\}^N}\|P\operatorname{diag}(a)s\|^2.
$$
The exact optimal projected energy $J_T$ satisfies $\sqrt{J_T}=\|u_T\|_2\sqrt{Q_T}(1+o(1))$ uniformly in the budgets and subspace. If $Q_T=0$ then $J_T=0$. The signed envelope pulses of a maximizing vertex attain the leading energy.

Section 32 gives $h_i=b_i u_T+r_i$ with $|b_i|\le a_i$ and $\|r_i\|_2\le\eta(T)a_i\|u_T\|_2$ for a common $\eta(T)\to0$. The same bounds apply to the signed envelope pulses, which realize every vertex coefficient vector. By averaging squared norms over independent fair signs, $Q_T\ge\sum_i a_i^2\|Pe_i\|^2$, with $e_i$ the record basis. The projected residual obeys
$$
\|P r\|_2\le\sum_i\|Pe_i\|\|r_i\|_2\le\sqrt N\eta(T)\sqrt{Q_T}\|u_T\|_2 .
$$
The same uniform error thus controls both the maximal norm and the value at a maximizing pulse tuple, including arbitrarily small projected amplitudes. Compact exhaustion as in Theorem 34.1 proves the exact Gaussian reduction for the different physical budget sets.

**Proposition 34.4 (Affine reset drift and uncertain loadings).** For three equal-budget resets with arbitrary time functions in the affine reset subspace $L=\operatorname{span}\{(1,1,1),(-1,0,1)\}$, the optimal energy is $8E_B/3$. For any fixed signed-pulse tuple, an arbitrarily small open neighborhood of the constant loading vector permits indistinguishable labels if the shared drift amplitude is unbounded.

For the first statement, $L^\perp$ is generated by $(1,-2,1)$, whose squared projection on the sign vector $(1,-1,1)$ is $16/6$ and is maximal by the triangle inequality. The signed pulses and the second-difference matched-filter statistic attain this energy and cancel both time functions throughout the whole window.

For the second statement, write a fixed signed gap as $s h_B$ and let the known mean be subtracted as in §31. Given a loading tolerance $\epsilon>0$, choose $C>\max(1,1/(2\epsilon))$. Use the two fixed label-dependent parameter points with the common current $b=C h_B$ and positive loadings $a_\theta=\mathbf1-\theta s/(2C)$ for $\theta\in\{-1,1\}$. Then $\theta s h_B/2+a_\theta b$ equals $C\mathbf1 h_B$ in both worlds. The displayed indistinguishability holds for the deterministic signed-pulse designs. A design that learns the unknown loadings or uses nonseparable time codes requires a separate analysis.

The lower-bound experiment uses the fixed-label nuisance conventions and Brownian reset observations of §31. These results use the physical envelopes of §30 and the uniform boundary layer of §32.

## 追加锚（本行以下为增补区）

## 35. Separation under unknown record loadings

Use the same physical Robin pair, noise and reset conditions as in §34. Fix a deterministic tuple of drives and denote the resulting current difference by $h=(h_1,\ldots,h_N)$. The nuisance now consists of sums of at most $r$ products of a record vector and an arbitrary deterministic $L^2$ time function. Its parameters are fixed before noise and may differ under the two labels. Let $H$ be the matrix of the gap rows in an orthonormal basis for their joint time span.

**Theorem 35.1 (Rank criterion and small-noise minimax exponent).** Put $d=\operatorname{rank}H$ and $\delta=(\sum_{j>2r}s_j(H)^2)^{1/2}$. The two sets of possible physical means intersect exactly if $d\le2r$. In that case the minimax error for this deterministic design is $1/2$. Otherwise, with $R^*(\sigma)$ its minimax error at variance rate $\sigma^2$,
$$
\Phi\!\left(-\frac{\delta}{2\sigma}\right)
\le R^*(\sigma)
\le \Pr\!\left(\chi_{Nd}\ge\frac{\delta}{2\sigma}\right),
\qquad
-\sigma^2\log R^*(\sigma)\longrightarrow\frac{\delta^2}{8}.
$$
For any fixed positive budget per reset there are $2r+1$ admissible zero-net pulse drives whose actual gap rows have full rank.

Subtract the average physical integrated current and project each record onto the gap time span. The mean matrices under the two labels have the form $\pm H/2+U$ with $\operatorname{rank}U\le r$, and the noise entries are independent centered normals of variance $\sigma^2$. Every such matrix nuisance has an admissible representation in the basis time functions. Differences of two rank-at-most-$r$ matrices are exactly the matrices of rank at most $2r$, by splitting a singular-value decomposition. Thus the mean-set distance is $\delta$ by the Eckart–Young theorem. The same distance holds for the full currents since projection is a contraction and an attaining pair uses only the finite time span. A closest fixed pair gives the lower bound. Choosing the nearer closed mean set makes no error whenever the noise norm is smaller than $\delta/2$, giving the upper bound. The fixed-dimensional normal and chi tails have the same small-noise exponent. At $\delta=0$ the fixed coincident pair and a fair guess give equality.

Choose distinct positive pulse starts before $T/2$ and common width $b$ at most the budget and less than $T/8$. Put the negative mass $-b$ in a final unit pulse on $[T-b,T]$. Before its start each gap row is zero, and it is strictly positive immediately after its start by the physical impulse estimate of §30. Restriction in order to intervals between consecutive starts proves independence of the rows. This constructs a deterministic experiment that separates unknown loadings without amplitude bounds on the nuisance.

**Theorem 35.2 (Sharp scale for the third gap singular value).** Write the physical step gap of §30 as $d(t)=C t^{-1/2}e^{-A/t}(1+O(e^{-c/t}))$ after orienting its sign. For three fixed distinct $a_i\ge0$, take pulse starts $a_iT^2/A$ and width $T/8$, with common negative balancing pulse on $[7T/8,T]$. Put $w_i=e^{-a_i}$ and let $P_w$ project off $w$ and $aw$ in record space. Then
$$
s_3(H)\sim \frac{C}{\sqrt2}\|P_w(a^2w)\|(T/A)^{5/2}e^{-A/T}.
$$
Every three-row tuple of deterministic physical drives with $|V_i|\le1$ has $s_3(H)=O((T/A)^{5/2}e^{-A/T})$ uniformly. The displayed pulses attain the optimal order for the budget $T/8$.

Set $\epsilon=T/A$, $x=A(T-t)/T^2$ and $S_T=C\sqrt{T/A}e^{-A/T}$. In the isometric $L^2$ coordinate $x$, divide all row functions by $S_T$. The balancing pulse, the shifted trailing edge and the higher paths in §30 are exponentially smaller. Define $F_\epsilon(u)=(1-\epsilon u)^{-1/2}\exp[-u/(1-\epsilon u)]$ for $u<1/\epsilon$ and zero past that point. The three leading rows are $F_\epsilon(x+a_i)$. With $f(x)=F_\epsilon(x)$ and $w_{\epsilon,i}=F_\epsilon(a_i)$ their expansion is
$$
w_{\epsilon,i}f(x)\big[1-2\epsilon a_i x+\epsilon^2(2a_i^2x^2+a_i x/2-3a_i x^2-3a_i^2x)\big]+O_{L^2}(\epsilon^3).
$$
Expand on $x\le\epsilon^{-1/4}$ with denominators bounded away from zero. The Taylor error is bounded by $\epsilon^3$ times a fixed polynomial times $e^{-x/2}$. On the complementary interval the factors $(1-\epsilon u)^{-1/2}$ are absorbed by the stronger exponential in $F_\epsilon$, giving an exponentially small $L^2$ tail.

Use orthonormal bases starting with $w_\epsilon,aw_\epsilon$ and $f,xf$ after Gram–Schmidt. The leading block has two singular values of orders $1$ and $\epsilon$, respectively. The block between the complements has its leading coefficient solely from $2\epsilon^2a_i^2x^2w_{\epsilon,i}f(x)$. Each off-diagonal block joining that complement to the first two coordinates is $O(\epsilon^2)$. Their elimination uses operators $I+O(\epsilon)$ and changes the last block by $O(\epsilon^3)$ since the inverse leading block is $O(\epsilon^{-1})$. Thus the third singular value divided by $S_T$ is asymptotic to $2\epsilon^2\|P_w(a^2w)\|$ times the norm of $x^2e^{-x}$ projected off $e^{-x},xe^{-x}$. The latter is $(x^2-2x+1/2)e^{-x}$ with squared norm $1/8$. The record projection is nonzero by the Vandermonde determinant.

For the uniform upper bound, the leading impulse kernel in the same coordinates is
$$
(1-\epsilon z)^{-5/2}\big[1-\epsilon(1-\epsilon z)/2\big]
  \exp[-z/(1-\epsilon z)],\qquad z=x+y,\quad y=Au/T^2 ,
$$
with zero extension after $1/\epsilon$. Its linear expansion is $e^{-x-y}[1+\epsilon(-1/2+(5/2)(x+y)-(x+y)^2)]$. Taylor and tail bounds as above make the kernel error after convolution $O(\epsilon^2)$ in $L^2_x$ uniformly for bounded inputs. For the scaled input $v_i(y)=V_i(T^2 y/A)$ put $m_{j,i}=\int y^j e^{-y}v_i(y)\,dy$. Replacing each row by
$$
[m_{0,i}+\epsilon((5/2)m_{1,i}-m_{2,i})]e^{-x}[1+\epsilon(-1/2+(5/2)x-x^2)]
       -2\epsilon m_{1,i}xe^{-x}
$$
has only $O(\epsilon^2)$ error. Those rows span at most two dimensions. The rank-two approximation bound gives the result after rescaling by $S_T$.

For one unknown loading the separation parameter in Theorem 35.1 is precisely the third singular value. Consequently the optimal order of its squared value for three deterministic resets with budget $T/8$ is $T^5e^{-2A/T}$. The small-noise exponent is for a fixed design with unknown rank-constrained drift. Optimizing causal policies under unknown loadings remains a distinct problem.

## 追加锚（本行以下为增补区）

## 36. Optimal short-time constants at fixed loading rank

Keep the fixed graph and separate deterministic zero-net budgets $T/8$ of §35. Set $\epsilon=T/A$ and $S_T=C\sqrt{T/A}e^{-A/T}$.

**Theorem 36.1 (All fixed singular-value orders).** For any fixed $N$ and distinct fixed $a_i\ge0$, the pulses of §35 started at $a_iT^2/A$ have gap operator $H_T$ satisfying, for $k=0,\ldots,N-1$,
$$
s_{k+1}(H_T)\sim \frac{S_T\epsilon^k}{\sqrt2}\|P_k(a^kw)\|,
\qquad w_i=e^{-a_i},
$$
where $P_k$ projects off $w,aw,\ldots,a^{k-1}w$ and $P_0=I$. For every tuple of $N$ deterministic bounded physical drives one has $s_{k+1}(H_T)=O(S_T\epsilon^k)$ uniformly.

On the support of $F_\epsilon$, the order-$j$ coefficient of $\log F_\epsilon(u)+u$ is $u^j/(2j)-u^{j+1}$ for $j\ge1$. The cross terms at $u=x+a$ have degree at most $j$ in each variable, with total degree at most $j+1$. In the expansion of $F_\epsilon(x+a)/(F_\epsilon(x)F_\epsilon(a))$, the order-$j$ coefficient has degree at most $j$ in each variable, and its $x^ja^j$ coefficient is $(-2)^j/j!$. To get total degree $2j$, one must multiply $j$ cross terms of order one, each equal to $-2xa$. At any fixed expansion order the Taylor argument of §35 gives the corresponding $L^2$ remainder. On $x\le\epsilon^{-1/4}$ all Taylor denominators stay bounded away from zero and the polynomial error is absorbed by $e^{-x/2}$. The complementary tail is smaller than each fixed power of $\epsilon$, including the trailing and balancing pulse terms.

Use the ordered Gram–Schmidt bases from the row monomials $a^jF_\epsilon(a)$ and time monomials $x^jF_\epsilon(x)$. The $(i,j)$ entry, numbered from zero, has order $\epsilon^{\max(i,j)}$. After deleting index $l<\min(i,j)$, its Schur correction has order at least $\epsilon^{i+j-l}$ and is strictly higher order. The leading diagonal pivot at $j$ is therefore $\epsilon^j(-2)^j/j!$ times the record and time residual norms of the degree-$j$ monomials. Both norms have positive limits, by the Vandermonde determinant and polynomial independence. The time residual is the monic Laguerre polynomial $(-1)^j j! L_j(2x)/2^j$ times $e^{-x}$, with norm $j!/(2^j\sqrt2)$. The elimination operators and their inverses have norms $1+O(\epsilon)$, and the discarded time columns are $O(\epsilon^N)$. This gives the claimed singular values.

For general drives use the normalized impulse $K_\epsilon$ of §35. Factor its convolution kernel into $K_\epsilon(x)K_\epsilon(y)/K_\epsilon(0)$ times the exponential of the cross part of $\log K_\epsilon(x+y)$. In addition to $\log F_\epsilon$ it has contributions $-2\log(1-\epsilon u)$ and $\log(1-\epsilon/2+\epsilon^2u/2)$. At each order $j$ their degrees in $u$ are at most $j$, so the same cross degree and diagonal coefficient conclusions hold. Truncation through order $k-1$ gives time rank at most $k$. The error after integration against any bounded input is $O(\epsilon^k)$ in normalized $L^2_x$. Indeed on $x+y\le\epsilon^{-1/4}$ the Taylor bounds are $\epsilon^k$ times a polynomial in $x+y$ times $e^{-(x+y)/2}$. Outside this set the same exponential bound, including at the support edge, gives a negligible absolute convolution tail. Thus the rank-$k$ approximation bound proves the uniform estimate.

**Theorem 36.2 (Sharp coefficient over all deterministic designs).** Put $k=2r$ and $N=k+1$. Define
$$
D_k=\min_{\deg p<k}\int_0^\infty e^{-y}|y^k-p(y)|\,dy,
$$
with $p=0$ when $k=0$. The optimal physical separation for unknown rank-at-most-$r$ loading satisfies
$$
\lim_{T\downarrow0}\sup_{V_1,\ldots,V_N}
          \frac{s_{k+1}(H_T)}{S_T\epsilon^k}=\sqrt{N/2}\,D_k .
$$

Let $q_j$ be the orthonormal time basis from $x^jK_\epsilon(x)$. Put $\mu_{l,i}=\int y^lK_\epsilon(y)v_i(y)\,dy/K_\epsilon(0)$ for the scaled input. The same kernel expansion through order $k$ gives the normalized record coefficient at $q_j$ as $c_j=\epsilon^j A_j\mu+O(\epsilon^{j+1})$. The matrix $A$ is lower triangular in moment order. Its diagonal is $(-2)^j/j!$ times the degree-$j$ residual time norm, which tends to $(-1)^j/\sqrt2$ after this multiplication. The normalized error outside the displayed time span is $O(\epsilon^{k+1})$ uniformly. For an approximating polynomial $p(y)=\sum_{l<k}\beta_l y^l$, choose bounded $\gamma_j$ with
$$
A_k-\sum_{j<k}\gamma_j A_j=A_{kk}\Big(e_k^\top-\sum_{l<k}\beta_l e_l^\top\Big)
$$
by triangular inversion. Use the rank-$k$ approximating directions $q_j+\epsilon^{k-j}\gamma_j q_k$ for $j<k$, with their original coefficients $c_j$. The remaining coefficient at $q_k$ is $\epsilon^kA_{kk}(\mu_k-\sum_{l<k}\beta_l\mu_l)+O(\epsilon^{k+1})$. Weighted $L^1$ convergence of $K_\epsilon(y)/K_\epsilon(0)$ to $e^{-y}$ gives a uniform upper bound of $\epsilon^k(D_k/\sqrt2+o(1))$ per row using a minimizing polynomial. The rank-$k$ approximation error therefore has the claimed upper constant.

The minimizing polynomial exists by coercivity on the finite-dimensional coefficient space. Its residual is monic, with a finite zero set, so differentiation of the integral shows that $v_*=\operatorname{sgn}(y^k-p(y))$ has zero lower moments and degree-$k$ moment $D_k$. Choose $k$ bounded indicator profiles on successive disjoint intervals. Their lower moment matrix is invertible since its determinant is the integral of a positive Vandermonde on those intervals against the product weight. Mix these profiles into $(1-\eta)v_*$ with total amplitude weight $\eta$ using $k$ linearly independent record vectors perpendicular to $\mathbf1$. Scale the vectors so the total signed weight per record has absolute sum at most $\eta$. The first $k$ moment vectors span $\mathbf1^\perp$ and the $k$-th projects onto $(1-\eta)D_k\mathbf1$. Truncate all the scaled profiles at $y=\epsilon^{-1/4}$ and balance the mass by a late pulse. The drive length in physical time is $O(T\epsilon^{3/4})$ before balancing, which fits $T/8$ for small $T$, and the affected endpoint moments and late pulse signal give errors smaller than any power of $\epsilon$ on the normalized scale. For $k=0$ use the one profile $v_*=1$ with the same truncation and balance.

For fixed $\eta>0$ use Gram–Schmidt on the actual weighted moment vectors as record basis generators. Their limits are independent. The entry of index $(i,j)$ again has order $\epsilon^{\max(i,j)}$ because the cross polynomial at order $l$ uses degrees at most $l$ in both variables. The final pivot equals $\epsilon^k A_{kk}$ times the degree-$k$ record residual norm up to a higher order. The limiting constant is therefore $(1-\eta)\sqrt{N/2}D_k$. Sending $\eta$ to zero after the window limit proves equality.

For $r=1$, the best quadratic residual has roots $r_1<r_2$ with $e^{-r_1}-e^{-r_2}=1/2$ and $r_1e^{-r_1}=r_2e^{-r_2}$. These equations force the zeroth and first exponential moments of its sign to vanish. Writing $u=e^{-r_1}$ and $v=u-1/2$, the second equation reduces to a strictly decreasing continuous function of $v\in(0,1/2)$ with opposite endpoint signs. Direct integration gives $D_2=2r_1 e^{-r_1}(r_2-r_1)$.

By Theorem 35.1, $s_{k+1}$ is the physical mean-set distance for $N=2r+1$. The squared optimal distance consequently has order $T^{4r+1}e^{-2A/T}$, with the constant above. The small-noise risk interpretation uses the exponent at fixed physical drives and a fixed time window.

## 追加锚（本行以下为增补区）

## 37. Exact finite maximizing-face saturation at the cubic scale

Keep the original positive four-vertex graphs and mass-coupled calibration experiment of §§27–28. This section adds an explicit native-temperature elimination and a finite determinant formula for the exact leading-risk saturation threshold. The cubic risk limits and the fixed-pre-private-seed causal lower bound are imported from Proposition 27.2 and Theorems 28.1–28.2, rather than asserted as new results here.

Fix $M>0$, $0<\gamma\le M/256$, $0<q\le\gamma^2/M$, and the corresponding $L_+$ and $L_-=UL_+U$ of §27. The reflection $U$ fixes $b=e_0$, $x=(-3,0,1,2)/\sqrt{14}$ and $\mathbf1$. Set $Q_+=I$ and $Q_-=U$. Fix $0<m_0<H$ and $\epsilon_0,\epsilon_1,\rho>0$. In label $i$, the physical parameter is a native temperature $p\in\mathbb R^4$ and calibration $\alpha$, with

$$
p\ge0,\qquad m=\mathbf1^\top p\in[m_0,H],\qquad
0\le\alpha_0\le\epsilon_0m,\quad
0\le\alpha_1\le\epsilon_1m,\quad
|\alpha_2|\le\rho m.
$$

The record and target are

$$
Y(t)=b^\top e^{-tL_i}p+\alpha_0+\alpha_1t+\alpha_2t^2+e(t),
\quad t\in[0,T],\quad \|e\|_\infty\le\delta,
\qquad X=x^\top p.
$$

The label, complete physical parameter and single Borel error curve are fixed before the independent private seed. Policies choose causal Borel ages in $[0,T]$, with repeats returning the same record value and stopping permitted within a hard cap. Use the minimax expected absolute risks $R_N$ and $R_\infty$ of §28. For a known label $i_0$, put $\mathcal I=\{(i_0,i_0)\}$; for an unknown label put $\mathcal I=\{+,-\}^2$. All maxima below use this chosen $\mathcal I$; the two known-label cases are evaluated separately.

For each $(i,j)\in\mathcal I$ introduce two native temperatures $p,v\in\mathbb R^4$ and write

$$
m=\mathbf1^\top p,\qquad n=\mathbf1^\top v,\qquad
d=Q_ip-Q_jv,\qquad
\tau(p,v)=x^\top(p-v)=x^\top d,\qquad
a_r(d)=\frac{(-1)^r}{r!}b^\top L_+^r d.
$$

Define $\mathcal P_{ij}\subset\mathbb R^8$ by the following full eighteen inequalities:

$$
\begin{aligned}
-p_k&\le0 &&(k=0,1,2,3),\\
-v_k&\le0 &&(k=0,1,2,3),\\
-m&\le-m_0,& m&\le H,\\
-n&\le-m_0,& n&\le H,\\
-b^\top d-\epsilon_0m&\le0,& b^\top d-\epsilon_0n&\le0,\\
-b^\top L_+d-\epsilon_1n&\le0,& b^\top L_+d-\epsilon_1m&\le0,\\
-\tfrac12b^\top L_+^2d-\rho(m+n)&\le0,&
\tfrac12b^\top L_+^2d-\rho(m+n)&\le0.
\end{aligned}
\tag{37.1}
$$

Thus there are eight native positivity inequalities, four mass inequalities and six calibration inequalities. In particular, positivity is imposed on $p,v$, not on $Q_ip,Q_jv$; reflection need not preserve the nonnegative orthant.

**Theorem 37.1 (Exact finite maximizing-face saturation formula).** Define

$$
D=\frac12\max_{(i,j)\in\mathcal I}\max_{(p,v)\in\mathcal P_{ij}}\tau(p,v),
\qquad
V(c)=\frac12\max_{(i,j)\in\mathcal I}
\max_{\substack{(p,v)\in\mathcal P_{ij}\\|a_3(d)|\le64c}}\tau(p,v).
\tag{37.2}
$$

For each component define its global maximizing face

$$
\mathcal F_{ij}=\{(p,v)\in\mathcal P_{ij}:\tau(p,v)=2D\}.
$$

Discard empty faces and set

$$
A_{ij}=\min_{\mathcal F_{ij}}a_3(d),\qquad
B_{ij}=\max_{\mathcal F_{ij}}a_3(d).
$$

The exact face image and saturation laws are

$$
a_3(\mathcal F_{ij})=[A_{ij},B_{ij}],\qquad
V(c)=D\ \Longleftrightarrow\
\text{some }[A_{ij},B_{ij}]\text{ intersects }[-64c,64c],
\tag{37.3}
$$

and hence

$$
\boxed{\displaystyle
c_{\rm sat}=\frac1{64}
\min_{\substack{(i,j)\in\mathcal I\\\mathcal F_{ij}\ne\varnothing}}
\max\{A_{ij},-B_{ij},0\}.}
\tag{37.4}
$$

This is a finite determinant formula in the original graph coefficients and $m_0,H,\epsilon_0,\epsilon_1,\rho$, with no strict reserve hypothesis. If $T\downarrow0$ and $\delta/T^3\to c\in(0,\infty)$, the existing risk theorems give

$$
R_3(T,\delta)\longrightarrow D,\qquad
R_N(T,\delta)\longrightarrow V(c)\quad(N\ge4),\qquad
R_\infty(T,\delta)\longrightarrow V(c).
\tag{37.5}
$$

Consequently, for $0<c<c_{\rm sat}$ every causal policy with at most three readings has a strict leading minimax gap, and four fixed readings are necessary and sufficient to attain the whole-record leading value. For $c\ge c_{\rm sat}$ with $c>0$, three fixed readings already attain that value. Suitable ages are $(0,T/2,T)$ for three readings and $(0,T/4,3T/4,T)$ for four. Saturation means equality of limiting risks, including at $c=c_{\rm sat}>0$; it does not assert exact finite-$T$ equality. The threshold may be zero outside the reserve sector. Neither a zero threshold nor this theorem specifies the finer regimes $\delta/T^3\to0$.

**Proof.** First eliminate the calibrations exactly. At fixed endpoint masses $m,n$, write $\Delta_r=\alpha_r^{(p)}-\alpha_r^{(v)}$. The possible differences are precisely

$$
\Delta_0\in[-\epsilon_0n,\epsilon_0m],\qquad
\Delta_1\in[-\epsilon_1n,\epsilon_1m],\qquad
\Delta_2\in[-\rho(m+n),\rho(m+n)].
$$

They can be selected independently at those masses. Vanishing of the first three observed Taylor coefficients requires

$$
\Delta_0=-b^\top d,\qquad
\Delta_1=b^\top L_+d,\qquad
\Delta_2=-\tfrac12b^\top L_+^2d.
$$

Membership of these three values in the displayed intervals is exactly the last six inequalities of (37.1). Thus $\mathcal P_{ij}$ is precisely the projection of the physical endpoint pairs with zero observed jets of orders zero through two. It preserves the original mass coupling; no independent drift budgets have been substituted. On these pairs the cubic observed coefficient is $a_3(d)$, unaffected by the quadratic calibration. Therefore $D=D_3=D_*$ and $V(c)=V_3(c)$ in the notation of §§27–28, for the chosen known- or unknown-label problem.

Proposition 27.2 supplies the three-reading limit (indeed its stated $D-O(\sqrt T)$ and $D+O(T)$ bounds), while Theorem 28.1 at $r=3$ supplies the whole-record value and the four fixed ages. Theorem 28.2 supplies the causal hard-cap assertion. Here $B_3=2^6=64$. These are the sources of (37.5), not additional risk-limit claims proved by the face argument. In particular the three-reading lower bound uses actual physical priors selected before the private seed, not a pair interpolated after observing the chosen ages.

For precision about that imported mechanism, the common center in Proposition 27.2 can be written

$$
m_*=(m_0+H)/2,\qquad p_*=(m_*/4)\mathbf1,\qquad
\alpha_*=(\epsilon_0m_*/2,\epsilon_1m_*/2,0).
$$

It is strictly interior and $Up_*=p_*$. After selecting cancelling endpoint calibrations, contract both complete physical parameters toward this invariant center. Every cross-label contrast and target gap scales by $1-\varepsilon$. If $V_k=(y_k,d_k)$ is a plus-coordinate mixed inverse direction of §27, with $y_k$ its centered temperature component and $d_k$ its quadratic-calibration component, its native implementation in label $i$ is $(Q_i y_k,d_k)$, with zero offset and slope perturbations. This gives the same response functions under either label. The localized comparison underlying Proposition 27.2 uses coefficients $Z\sim N(0,r^2I_3)$ conditioned on $\|Z\|\le r$, with $r=\kappa\varepsilon$ and sufficiently small fixed $\kappa>0$. Both priors are drawn before the seed. The uniform divided-difference estimates, Gaussian innovations and posterior-reconstruction truncation argument are those already proved in §27; path-dependent interpolating shifts compare conditional laws and do not select post-seed alternatives. This identifies the applicable physical mechanism without duplicating its proof.

It remains to prove the new finite saturation characterization. Every $\mathcal P_{ij}$ is compact. The pair $p=v=p_*$ satisfies all eighteen inequalities strictly, since $Q_ip_*=Q_jp_*=p_*$ and all calibration widths are positive. Thus each component is full dimensional in the eight native coordinates. Write (37.1) as $C_{ij}z\le h_{ij}$, $z=(p,v)\in\mathbb R^8$, with eighteen rows. For every eight-row subset $S$ with $\det C_{ij,S}\ne0$, compute

$$
z_S=C_{ij,S}^{-1}h_{ij,S},\qquad
(z_S)_k=\frac{\det C_{ij,S}^{[k\leftarrow h_{ij,S}]}}{\det C_{ij,S}}
\quad(k=1,\ldots,8),
\tag{37.6}
$$

where the numerator replaces column $k$ by the right-hand side. Retain precisely the solutions satisfying all eighteen inequalities and remove duplicates if desired. These are all vertices: a vertex has eight independent active normals, and conversely a feasible intersection of eight independent boundaries is a vertex. Degenerate vertices are included through any independent active subset. There are at most $\binom{18}{8}$ candidate bases per component.

Take $2D$ to be the largest $\tau$ over all retained vertices in all permitted components. A nonempty $\mathcal F_{ij}$ is a face of its component, and its vertices are exactly that component's vertices attaining $\tau=2D$. Consequently $A_{ij},B_{ij}$ are obtained simply by taking the minimum and maximum of $a_3$ on those retained maximizing vertices. No enumeration of a new polytope, limiting optimization or reserve horizon is required.

The linear image of a nonempty compact convex face under $a_3$ is a compact interval; its extrema are the just computed $A_{ij},B_{ij}$, and every intermediate value is attained on a line segment between extremizers. This proves the exact interval law in (37.3). The constrained maximum $V(c)$ equals $D$ exactly when a global maximizing face contains a point with $|a_3|\le64c$. The distance from zero to $[A_{ij},B_{ij}]$ is $\max\{A_{ij},-B_{ij},0\}$. Taking the smallest such distance and dividing by $64$ gives (37.4). Below that value no global maximizer is feasible; compactness makes the constrained optimum strictly less than $D$. At and above it a global maximizing pair is feasible. Combining this with (37.5) proves the reading-budget conclusions. $\square$

The strict reserve sector of §27 gives a positive-gap cubic range and its local affine certificate for $V(c)$; in that sector $c_{\rm sat}>0$. Its reserve edge is the endpoint of that particular active-face certificate. It is not identified with global saturation: another face can govern after the certificate ceases to apply, and only (37.4) tests all global maximizing faces. The formula applies equally when no strict reserve is available.

The ordinary proof and its physical-coordinate derivation are recorded in [proof.txt](../robin-cubic-saturation-threshold-20261204/proof.txt). This section is based on that derivation and its independent audit against Theory pin `293504072d40a42309fd009c67714e3671e10fa2`; the new contribution is (37.1) and the finite maximizing-face characterization (37.3)–(37.6). The risk limits and actual pre-seed causal lower mechanism remain attributed to §§27–28. The statement concerns the original mass-coupled temperature experiment, with all measurement ages inside $[0,T]$. Any transfer to metric initial profiles requires the separate positive-lift premise from the Robin records, not merely the risk theorems cited here. The finite-dimensional argument is an ordinary mathematical proof; no new Lean or kernel verification is claimed.

## 追加锚（本行以下为增补区）

## 38. Quantitative cubic recovery on the actual mass-coupled polytopes

This section strengthens the cubic limits of §§27–29 and the finite saturation formula of §37 by uniform finite-horizon estimates. Section 39 gives an exact six-contact certificate up to its first physical constraint, and §40 proves a quantitative lower bound against arbitrary causal policies of hard cap five. The finite-horizon cubic equality in §27 still requires its stated reserve. No reserve hypothesis is imposed here.

### 38.1. Native feasibility, signal coordinates and fixed designs

Keep the actual unit-capacity four-vertex graphs of §27. Thus $M>0$, $0<\gamma\le M/256$, $0<q\le\gamma^2/M$, $b=e_0$, $x=(-3,0,1,2)/\sqrt{14}$, $P=I-\mathbf1\mathbf1^\top/4$, and $L_-=UL_+U$, where $U=I-2uu^\top$ fixes $b,x,\mathbf1$. In the orthonormal centered basis $(\zeta,u,h_0)$ of §27,

$$
J=L_+|_{\mathbf1^\perp}
=\begin{pmatrix}
\lambda&-a&0\\
-a&\lambda-\gamma/2&q\\
0&q&\lambda+\gamma/2
\end{pmatrix},\qquad \lambda=M/8,\quad a=\sqrt2\gamma.
\tag{38.1}
$$

Both vertex Laplacians have strictly negative off-diagonal entries and kill $\mathbf1$. Their heat flows preserve nonnegativity and mass. The matrix $J$ is positive definite, and the nonzero adjacent entries make $Pb$ cyclic. In particular its three eigenvalues are distinct and positive. These properties concern the original positive graphs, not an arbitrary exponential model.

Allow the mass boundaries covered by §29: fix $H>0$, $0\le m_0\le H$ and $\epsilon_0,\epsilon_1,\rho>0$. The native parameter set is

$$
\mathcal A=\{(p,\alpha):p\ge0,\quad m=\mathbf1^\top p\in[m_0,H],\quad
0\le\alpha_0\le\epsilon_0m,\quad
0\le\alpha_1\le\epsilon_1m,\quad |\alpha_2|\le\rho m\}.
\tag{38.2}
$$

The observation is

$$
Y(t)=b^\top e^{-tL_i}p+\alpha_0+\alpha_1t+\alpha_2t^2+e(t),
\qquad 0\le t\le T,\quad \|e\|_\infty\le\delta.
\tag{38.3}
$$

One native parameter, label and complete Borel error curve are fixed before the independent private seed. Policies have arbitrary Borel age rules, repeats and stopping within their hard cap; a repeat returns the same record value. Loss is expected absolute error for $x^\top p$. There is no additional independent observation noise. All graph and physical parameters are fixed while $T$ decreases; constants and horizon thresholds may depend on them.

Put $Q_+=I$, $Q_-=U$ and $\mathcal A_i=\{(Q_ip,\alpha):(p,\alpha)\in\mathcal A\}$. For a known label $i_0$ let $\mathcal I=\{(i_0,i_0)\}$; for an unknown label let $\mathcal I=\{+,-\}^2$. Use

$$
\mathcal C=\bigcup_{(i,j)\in\mathcal I}(\mathcal A_i-\mathcal A_j).
$$

Each endpoint always satisfies (38.2) in its own native coordinates. In particular $Q_ip$ need not be nonnegative. A common relative-interior parameter is

$$
p_*=(m_*/4)\mathbf1,\qquad
\alpha_*=(\epsilon_0m_*/2,\epsilon_1m_*/2,0),\qquad
m_*=(m_0+H)/2.
\tag{38.4}
$$

For $m_0=H$, use the affine mass-$H$ slice. The same formula has $m_*=H>0$; for $m_0=0$ it has $m_*=H/2>0$. Reflection fixes this parameter. Contracting both complete endpoints toward it by fraction $\eta$ scales their contrast by $1-\eta$ and gives slack bounded below by a fixed positive multiple of $\eta$ in every nonconstant native defining inequality. Mass-preserving perturbations suffice throughout, including at fixed mass.

For $z=(d,D)\in\mathcal C$ set $y=Pd$, $s=\mathbf1^\top d$, $X(z)=x^\top d$ and

$$
G_z(t)=b^\top e^{-tL_+}d+D_0+D_1t+D_2t^2.
$$

Its Taylor coefficients are

$$
\ell_0=b_0^\top y+s/4+D_0,\quad
\ell_1=b_1^\top y+D_1,\quad
\ell_2=b_2^\top y+D_2,\quad
\ell_j=b_j^\top y\ (j\ge3),\qquad b_j=(-L_+)^jPb/j!.
\tag{38.5}
$$

The rows $b_3,b_4,b_5$ are independent on the centered space. Hence the six-jet map has a right inverse $R$ with zero temperature mass. Fix one such inverse and write

$$
h_j(t)=G_{Re_j}(t)=t^j+O(t^6),\qquad 0\le j\le5.
\tag{38.6}
$$

All fixed numbers of derivatives have the corresponding analytic remainder bounds. Indeed $h_0=1,h_1=t,h_2=t^2$. If all six jets vanish, independence gives $y=0$, then $D_1=D_2=0$ and $s/4+D_0=0$. Thus the entire signal and target vanish. Consequently

$$
\mathcal S=\operatorname{span}\{1,t,t^2,e^{-\mu_1t},e^{-\mu_2t},e^{-\mu_3t}\}
$$

is a six-dimensional signal space with a well-defined functional $\mathcal L(G_z)=X(z)$. Every signal equals $\sum_{j=0}^5\ell_jh_j$. Write $\lambda_j=\mathcal L(h_j)$; then $\lambda_0=\lambda_1=\lambda_2=0$ and $\lambda_5=\kappa>0$, as also checked below.

For a finite deterministic age set $S$, the compatible-range midpoint has exact risk

$$
\mathcal R_S(T,\delta)=\frac12\max\{X(z):z\in\mathcal C,\ |G_z(t)|\le2\delta\ (t\in S)\}.
\tag{38.7}
$$

For the lower bound, realize a maximizing native endpoint pair and assign opposite half-contrast errors on $S$, zero elsewhere. These are fixed Borel inputs with identical sampled records. For the upper bound, use the midpoint of the compatible target range. Compactness gives upper semicontinuity of its maximum and lower semicontinuity of its minimum on the closed feasible data set, so this midpoint extends to a Borel estimator. A contrast bounded by $2\delta$ on the whole interval gives the same lower bound against every causal policy, using continuous opposite half-contrast errors fixed before the seed. The exact equalities below have explicit finite-age upper bounds and need no additional measurability convention for whole-record access.

### 38.2. Uniform cubic error bounds

For $(i,j)\in\mathcal I$ let $\mathcal P_{ij}$ consist of native $p,v\ge0$ with masses $m,n\in[m_0,H]$, $d=Q_ip-Q_jv$, and

$$
-\epsilon_0m\le b^\top d\le\epsilon_0n,\qquad
-\epsilon_1n\le b^\top L_+d\le\epsilon_1m,\qquad
\left|\tfrac12b^\top L_+^2d\right|\le\rho(m+n).
\tag{38.8}
$$

These are precisely the projected polytopes (37.1), now also allowing $m_0=0,H$. To verify the signs and mass coupling, the gain differences at these same masses range independently in

$$
[-\epsilon_0n,\epsilon_0m],\quad
[-\epsilon_1n,\epsilon_1m],\quad
[-\rho(m+n),\rho(m+n)].
$$

Cancellation of jets zero, one and two requires differences $-b^\top d$, $b^\top L_+d$ and $-b^\top L_+^2d/2$, respectively. Their membership in those intervals is exactly (38.8). No independent calibration budget replaces an endpoint's mass-dependent box.

Retain the values of §37,

$$
D=\frac12\max_{\mathcal I,\mathcal P_{ij}}x^\top(p-v),\qquad
V(c)=\frac12\max_{\substack{\mathcal I,\mathcal P_{ij}\\|a_3(d)|\le64c}}x^\top(p-v),\qquad
a_3(d)=-b^\top L_+^3d/6.
\tag{38.9}
$$

**Theorem 38.1 (Quantitative global cubic approximation).** For every fixed $0<c_-\le c_+<\infty$ there are $C<\infty$ and $T_0>0$ such that, uniformly for $c\in[c_-,c_+]$, $0<T<T_0$ and every $N\ge4$,

$$
\begin{aligned}
|R_\infty(T,cT^3)-V(c)|&\le CT,\\
|R_N(T,cT^3)-V(c)|&\le CT,\\
D-C\sqrt T\ \le R_3(T,cT^3)&\le D+CT.
\end{aligned}
\tag{38.10}
$$

The actual fixed design $S_4=\{0,T/4,3T/4,T\}$ has $|\mathcal R_{S_4}(T,cT^3)-V(c)|\le CT$. Every lower bound in (38.10) allows arbitrary private-seed causal sampling.

**Proof of the four-age and whole-record bounds.** Taylor remainders through degree three are $O(T^4)$ uniformly on the compact physical chord components. The cubic leading-coefficient weights on $(0,1/4,3/4,1)$ are

$$
(-16/3,32/3,-32/3,16/3),\qquad \sum|w_i|=32.
$$

For a chord compatible at $S_4$, interpolation therefore gives

$$
\ell_0=O(T^3),\quad \ell_1=O(T^2),\quad \ell_2=O(T),\quad
|\ell_3|\le64c+KT.
\tag{38.11}
$$

Contract its complete native endpoints by fraction $AT$ toward (38.4), then correct its first three jets to zero at one endpoint using $R$, preserving jets three through five. This correction is $O(T)$, with a bound independent of fixed $A$ when $AT\le1$. Taking $A$ large provides the required native slack. Since contraction scales $\ell_3$, also take $A\ge K/(64c_-)$, increasing constants if necessary, so the resulting cubic jet has magnitude at most $64c$. The repaired physical pair belongs to (38.9), and its target changes by $O(T)$. Equation (38.7) gives $\mathcal R_{S_4}\le V(c)+CT$.

Conversely choose a maximizing native pair in (38.9), with cancelling gains selected at its own masses. Contract it by fraction $AT$. If $l$ is the contracted cubic jet, use $R$ to prescribe its lower three jets so that its Taylor polynomial through degree three, at $t=Ts$, becomes

$$
\frac{T^3l}{32}C_3(2s-1),\qquad
C_3(2s-1)=32s^3-48s^2+18s-1.
\tag{38.12}
$$

The changes are $O(T^3),O(T^2),O(T)$ in those jets and $O(T)$ in native parameter space; the cubic jet is unchanged. Its signal norm is at most

$$
2cT^3(1-AT)+K'T^4\le2cT^3
$$

for a fixed sufficiently large $A$, uniformly since $c\ge c_-$. The same contraction supplies native feasibility for the repair. The half-target gap is $V(c)-O(T)$. Continuous opposite half-contrast errors give identical entire records, before any seed is drawn. This proves the whole-record lower bound and, by the fixed-age upper bound, both first lines of (38.10).

For the three-age upper bound use $S_3=\{0,T/2,T\}$. Quadratic interpolation and the uniformly bounded cubic remainder give the same lower-jet defects $O(T^3),O(T^2),O(T)$. Contract by $AT$ and repair them using $R$. The resulting pair belongs to the zero-lower-jet set defining $D$ and its target differs by $O(T)$. Thus $R_3\le D+CT$. The arbitrary-causal lower bound $D-C\sqrt T$ is proved in §40. $\square$

### 38.3. A finite value formula and the shrinking saturation window

There is a finite piecewise affine formula for all of $V(c)$. Write the eighteen native inequalities of (38.8), including positivity and the mass bounds, as $C_{ij}z\le h_{ij}$ with $z=(p,v)$. Append the two cubic-band rows. Denote the resulting system by

$$
\widetilde C_{ij}z\le\widetilde h_{ij}+c k,
$$

where $k$ is zero on the physical rows and $64$ on each added row. For every independent eight-row basis $B$, compute

$$
z_B(c)=\widetilde C_{ij,B}^{-1}(\widetilde h_{ij,B}+ck_B).
\tag{38.13}
$$

Retain exactly the $c\ge0$ where this point satisfies all twenty inequalities. Each such domain is an interval, a point or empty, possibly unbounded. Then $V(c)$ is half the largest $x^\top(p_B(c)-v_B(c))$ among feasible bases and permitted components. This describes the value by finitely many determinant expressions and scalar linear inequalities, including degenerate vertices. When $m_0=H$, first parametrize the two mass-$H$ slices and use independent six-row bases in their combined six-dimensional affine space.

The value is nondecreasing and continuous for positive $c$. For continuity from smaller bands, contract a feasible chord slightly toward zero, giving strict band slack and arbitrarily small target loss; compactness gives the other bound. The finite formula is consequently continuous piecewise affine, with finitely many pieces, and eventually equals $D$. No global concavity is needed for the unknown-label maximum.

Let $c_{\rm sat}=\inf\{c\ge0:V(c)=D\}$. Its maximizing-face formula remains (37.4): for each nonempty global maximizing face $\mathcal F_{ij}$ take the interval image $a_3(\mathcal F_{ij})=[A_{ij},B_{ij}]$, and

$$
c_{\rm sat}=\frac1{64}\min_{\mathcal F_{ij}\ne\varnothing}
\max\{A_{ij},-B_{ij},0\}.
\tag{38.14}
$$

If $c_{\rm sat}>0$, the finite value formula supplies $0<\varepsilon_0<c_{\rm sat}/2$ and a finite slope $\Lambda>0$ such that

$$
D-V(c_{\rm sat}-\varepsilon)=\Lambda\varepsilon,
\qquad 0\le\varepsilon\le\varepsilon_0.
\tag{38.15}
$$

Choose the last affine interval before saturation. Continuity fixes its intercept at $D$. A zero slope would give earlier saturation, so the slope is strictly positive. Both the interval and slope are determined by (38.13).

Combining (38.10) and (38.15), for $\varepsilon_T=c_{\rm sat}-\delta/T^3\in[0,\varepsilon_0]$,

$$
\Lambda\varepsilon_T-C\sqrt T
\le R_3(T,\delta)-R_\infty(T,\delta)
\le\Lambda\varepsilon_T+CT.
\tag{38.16}
$$

The same bounds hold with $\mathcal R_{S_4}$ in place of $R_\infty$. Thus, when $\varepsilon_T>0$ and $\varepsilon_T/\sqrt T\to\infty$, the gap is asymptotic to $\Lambda\varepsilon_T$ and every cap-three causal policy has larger worst-case risk than the displayed four-age design for sufficiently small $T$. This does not determine the $O(\sqrt T)$ cubic boundary window or exact finite-$T$ equality on general cubic faces. If $c_{\rm sat}=0$, (38.16) asserts no positive-cubic-ratio separation.

## 39. An exact six-contact certificate and its first physical threshold

The signal coordinates of §38 retain the original coupled constraints. In particular the following threshold is computed in native endpoint variables, rather than in an unrestricted polynomial-drift class.

### 39.1. Alternant and signed measure

**Theorem 39.1 (Exact six-age recovery up to the physical ray boundary).** For all sufficiently small $T>0$ there are six distinct ages

$$
0=t_0<t_1<\cdots<t_5=T,\qquad
t_i=Ts_i(T),\qquad
s_i(T)=\frac{1-\cos(i\pi/5)}2+O(T),
\tag{39.1}
$$

and a signed measure $\nu_T=\sum_i\nu_i\delta_{t_i}$, depending only on the fixed graph, such that every weight is nonzero with sign $(-1)^{5-i}$ and

$$
\sum_i\nu_i=\sum_it_i\nu_i=\sum_it_i^2\nu_i=0,\qquad
\sum_i\nu_ie^{-t_iL_+}Pb=x,\qquad
T^5\|\nu_T\|_{\rm TV}=512\kappa+O(T).
\tag{39.2}
$$

The heat moment is also $x$ for $L_-$. Let $\widehat r_T\in\mathcal S$ be the unit alternant constructed below. For each permitted $(i,j)$ solve the finite native-endpoint LP

$$
\begin{array}{ll}
\text{maximize}&a\\
\text{subject to}&\theta=(p,\alpha),\ \eta=(v,\beta)\in\mathcal A,\quad a\ge0,\\
&\ell_k(Q_ip-Q_jv,\alpha-\beta)=a\ell_k(\widehat r_T),\quad 0\le k\le5.
\end{array}
\tag{39.3}
$$

Put $a_{\max}(T)$ equal to the largest of these LP values and define

$$
\delta_{\rm phys}(T)=a_{\max}(T)/2.
\tag{39.4}
$$

This is positive and finite. For the chosen known- or unknown-label convention,

$$
R_N(T,\delta)=R_\infty(T,\delta)=\delta\|\nu_T\|_{\rm TV},
\qquad 0\le\delta\le\delta_{\rm phys}(T),\quad N\ge6.
\tag{39.5}
$$

For every $\delta>\delta_{\rm phys}(T)$,

$$
R_\infty(T,\delta)\le R_6(T,\delta)
\le\mathcal R_{\{t_0,\ldots,t_5\}}(T,\delta)
<\delta\|\nu_T\|_{\rm TV}.
\tag{39.6}
$$

Thus (39.4) is exactly the first physical threshold of this unbiased certificate. For $0<\delta<\delta_{\rm phys}(T)$, every finite deterministic design omitting any one of these six contacts has strictly greater risk than (39.5).

**Construction of the alternant.** Define

$$
F_j(T,s)=T^{-j}h_j(Ts),\qquad 0\le j\le5.
$$

These extend analytically through $T=0$, with $F_j(T,s)=s^j+O(T^{6-j})$ in every fixed $C^k[0,1]$ norm. Seek $q_0,\ldots,q_5$ and four interior ages $s_1,\ldots,s_4$ such that

$$
r_T(s)=\sum_{j=0}^5q_j(T)F_j(T,s),\qquad
r_T(s_i)=(-1)^{5-i}\ (0\le i\le5),\quad
r_T'(s_i)=0\ (1\le i\le4),
\tag{39.7}
$$

with $s_0=0,s_5=1$. At $T=0$ take $C_5(2s-1)$, whose coefficients in ascending order are

$$
(-1,50,-400,1120,-1280,512).
$$

The ten-equation Jacobian is invertible. The six value equations have an invertible Vandermonde coefficient block and zero age derivatives at the four interior extrema. The four derivative equations have a diagonal age block with nonzero second derivatives. The implicit function theorem gives the branch (39.7), with $O(T)$ changes in coefficients and ages. Uniform $C^2$ convergence makes $r_T'$ strictly monotone near each of the four simple limiting derivative roots and bounded away from zero elsewhere. There are exactly four interior stationary points, and therefore

$$
\|r_T\|_{[0,1]}=1,\qquad
\{s:|r_T(s)|=1\}=\{s_0,\ldots,s_5\}.
\tag{39.8}
$$

This proves the continuum band from exact contact equations and derivative control. It does not use a sampled grid. Equivalently, the usual exponential zero count bounds a nonzero derivative in $\mathcal S$ by four zeros: its second derivative is a sum of three distinct real exponentials, with at most two zeros; apply Rolle twice. The polynomial-only case has at most one derivative zero.

Set $\widehat r_T(t)=r_T(t/T)$. At the six nodes the evaluation map on $\mathcal S$ is invertible. There are unique weights representing $\mathcal L$, characterized in the normalized basis by

$$
\sum_i\nu_iF_j(T,s_i)=\lambda_jT^{-j},\qquad 0\le j\le5.
\tag{39.9}
$$

Inverting the limiting Vandermonde matrix gives

$$
T^5\nu_i\longrightarrow
\frac{\kappa}{\prod_{k\ne i}(s_i(0)-s_k(0))}.
\tag{39.10}
$$

The denominator signs are $(-1)^{5-i}$. The sum of the absolute limiting coefficient weights is the leading coefficient $512$ of $C_5(2s-1)$, proving the last part of (39.2). Testing pure calibration polynomials gives its three zero moments; testing arbitrary centered temperatures gives its heat moment. Reflection fixes $x$ and $Pb$, so the minus heat moment is the same. The zero constant moment also cancels the raw stationary mass contribution. Hence $\sum_i\nu_iY(t_i)$ estimates $x^\top p$ with error at most $\delta\|\nu_T\|_{\rm TV}$ in either label.

For completeness, the positivity of $\kappa$ holds for every allowed graph, as proved in §29. Let $v$ solve $b_3^\top v=b_4^\top v=0$, $b_5^\top v=1$ and put $W=J^3v$ in the centered basis. The first two equations imply $W_1=W_2=0$. Since $(J^2)_{13}=-aq$, the last gives $W_3=120/((\sqrt3/2)aq)>0$. Conjugating $J$ by $\operatorname{diag}(1,1,-1)$ gives a positive definite tridiagonal matrix with strictly negative adjacent off-diagonal entries. Its inverse, and hence inverse cube, have strictly positive entries. Undoing the conjugation yields $v_1<0<v_3$. Here $x_1=-6/\sqrt{42}<0$, $x_2=0$ and $x_3=1/\sqrt7>0$, so $\kappa=x^\top v>0$.

**Uniqueness of the unconstrained maximizer.** If $g\in\mathcal S$ and $\|g\|_{[0,T]}\le1$, then

$$
\mathcal L(g)=\sum_i\nu_ig(t_i)\le\|\nu_T\|_{\rm TV}.
\tag{39.11}
$$

Equality forces $g(t_i)=\operatorname{sign}\nu_i$ at all six nodes. Invertible evaluation forces $g=\widehat r_T$. This proves global uniqueness, not merely stationarity of a candidate alternant. The same uniqueness holds if the norm constraint in (39.11) is imposed only at the six contacts.

### 39.2. Exact physical reach and strictness beyond it

Each problem (39.3) is a finite LP with fifteen variables before its six equalities: two complete seven-dimensional native parameters and the scalar $a$. Six-jet equality is equality of entire signals. Its physical endpoint set is compact, and zero lies in the interior of each six-dimensional signal image, even at fixed mass, by the zero-mass right inverse and the common relative-interior parameter (38.4). Thus $0<a_{\max}(T)<\infty$, and the maximum is attained.

For $0\le2\delta\le a_{\max}$, take a maximizing component and mix both of its endpoints toward (38.4) by the common ratio $2\delta/a_{\max}$ on their original deviations. Their signal contrast becomes exactly $2\delta\widehat r_T$. The endpoints retain all native inequalities. Assign errors $-\delta\widehat r_T$ and $+\delta\widehat r_T$. These entire records agree, and their half-target gap is

$$
\delta\mathcal L(\widehat r_T)=\delta\|\nu_T\|_{\rm TV}.
$$

The pair, labels and analytic errors are fixed before the private seed. This lower bound applies to every policy and matches the six-age estimator, proving (39.5).

If $\delta>\delta_{\rm phys}$, the physical signal $2\delta\widehat r_T$ does not exist. Apply (39.11) using only the six contacts to the compact set of physical compatible chords there. Every such chord has target at most $2\delta\|\nu_T\|_{\rm TV}$; equality would force that nonexistent signal. The compact maximum is strictly smaller. Its finite-data compatible midpoint proves (39.6). This establishes the strict inequality using an actual finite design.

If $0<\delta<\delta_{\rm phys}$, the contracted endpoints used above are strictly interior in all nonconstant native inequalities. Their chord therefore has an open signal neighborhood. Suppose a finite design attains the value in (39.5). At $2\delta\widehat r_T$, its only active sample slabs are contacts of this alternant. Finite-dimensional LP optimality, with no physical boundary normal at this chord, requires $\mathcal L$ to be a nonnegative combination of the corresponding signed evaluation rows. The representation on all six contact rows is unique and has all six coefficients strictly positive after extracting their signs, by (39.9)–(39.10). Omitting a contact makes that representation impossible. This proves the strict fixed-design assertion. It does not by itself prove a statement about arbitrary randomized causal policies; §40 supplies that argument.

### 39.3. Approach to the quintic saturation coefficient

Define the actual physical first-five-jet width

$$
D_5=\frac12\max\{X(z):z\in\mathcal C,\ \ell_0(z)=\cdots=\ell_4(z)=0\}.
\tag{39.12}
$$

Then $D_5>0$, and

$$
\frac{\delta_{\rm phys}(T)}{T^5}
=\frac{D_5}{512\kappa}+O(T).
\tag{39.13}
$$

To prove this with the full physical constraints, let $K_{ij}$ be the six-jet image of $\mathcal A_i-\mathcal A_j$. Each is a full-dimensional compact convex polytope in $\mathbb R^6$ containing zero in its interior. Write $\varrho_{ij}(v)=\max\{a\ge0:av\in K_{ij}\}$ for $v\ne0$ and $\varrho_K=\max_{\mathcal I}\varrho_{ij}$. In a facet presentation $c_l^\top z\le h_l$ with $h_l>0$,

$$
\varrho_{ij}(v)^{-1}=\max_l c_l^\top v/h_l>0.
$$

Thus each radial function, and their finite maximum, is locally Lipschitz away from zero. By (39.7),

$$
u_T=T^5(\ell_0(\widehat r_T),\ldots,\ell_5(\widehat r_T)),\qquad
(u_T)_j=T^{5-j}q_j(T),\qquad u_T=512e_5+O(T).
$$

The defining LPs give exactly

$$
\delta_{\rm phys}(T)/T^5=\tfrac12\varrho_K(u_T).
\tag{39.14}
$$

On the first-five-jet kernel, $X=\kappa\ell_5$. Its positive $\ell_5$ reach is $2D_5/\kappa$, strictly positive by interiority. Therefore $\varrho_K(512e_5)=2D_5/(512\kappa)$. Local Lipschitz continuity proves (39.13). This remains valid when maximizing native endpoints have zero coordinates or active mass-coupled gain bounds, and when the maximizing label component changes.

For a known label, at $\delta=\delta_{\rm phys}$ a design with at most five ages already attains (39.5). Indeed the convex signal chord polytope has a nonzero supporting functional $g$ at $2\delta\widehat r_T$. Since zero is interior, $g(\widehat r_T)>0$ and $h_K(g)=2\delta g(\widehat r_T)$. Represent $g$ uniquely by weights $\nu_g$ on the six contacts. Starting from $\nu_T$, subtract $\alpha\nu_g$ until the first signed coefficient becomes zero; some coefficient must decrease because $\sum_i\operatorname{sign}(\nu_i)(\nu_g)_i=g(\widehat r_T)>0$. The remaining measure $\mu$ has at most five atoms, the retained contact signs, and

$$
\|\mu\|_{\rm TV}=\|\nu_T\|_{\rm TV}-\alpha g(\widehat r_T).
$$

Its residual functional is $\alpha g$. Add the midpoint of this residual's range over the absolute physical signal set. The error bound is

$$
\delta\|\mu\|_{\rm TV}+\tfrac\alpha2h_K(g)
=\delta\|\nu_T\|_{\rm TV}.
$$

For unknown labels the union of chord polytopes need not be convex, so a radial boundary point need not have such a globally supporting functional. This five-age conclusion at the threshold is asserted only for a known label. In either convention (39.13) identifies the first physical threshold of the six-age unbiased certificate; it does not identify an exact arbitrary-causal transition throughout a shrinking boundary window.

## 40. Quantitative arbitrary-causal lower bounds from pre-seed physical priors

The following proof makes explicit why a path-dependent interpolation calculation is legitimate without choosing an adversarial parameter after seeing the private seed. It quantitatively extends the localized Gaussian comparison in §27, using the actual physical polytope of §38.

### 40.1. A uniform fixed-prior comparison

Use $r=3$ or $r=5$. Choose complete native endpoints whose first $r$ contrast jets vanish. Contract them by fraction $\eta>0$ toward (38.4). In label $i$ implement the zero-mass direction $Re_j$ by reflecting its centered temperature part with $Q_i$ and keeping its calibration part. This produces the same response function $h_j$ in both labels. For sufficiently small fixed $k>0$, all coefficient perturbations

$$
\sum_{j=0}^{r-1}Z_jRe_j,\qquad \|Z\|\le b_*,\qquad b_*=k\eta,
\tag{40.1}
$$

are feasible at both contracted endpoints in their own native coordinates. In particular temperatures stay nonnegative, masses are preserved, and all gains obey the bounds proportional to their endpoint mass. This holds in the fixed-mass slice as well.

At each endpoint draw $Z\sim N(0,b_*^2I_r)$ conditioned on $\|Z\|\le b_*$, and set the error curve identically zero. These are two physical input laws, each choosing its label and complete parameter before and independently of the private seed. Symmetry preserves each base target mean.

Their base contrast at normalized age $s$ is $O(T^r)$ in $C^{r-1}[0,1]$. On any list of at most $r$ distinct ages it can be interpolated by a nuisance coefficient shift $d$ with

$$
\|d\|\le KT,
\tag{40.2}
$$

uniformly even for arbitrarily clustered ages. To see this, extend the list to $r$ distinct normalized nodes and transform the equations by successive Newton divided differences. The matrix for $h_j(Ts)/T^j$, $j<r$, differs by $O(T)$ from the bounded triangular Newton matrix for $1,s,\ldots,s^{r-1}$, with unit diagonal. A divided difference of order $l$ is bounded by the supremum of the $l$th derivative divided by $l!$. Thus the transformed contrast is $O(T^r)$ and the scaled coefficients are $O(T^r)$. Undoing column scalings costs at most $T^{-(r-1)}$, proving (40.2). Repeats impose no new equation. The minimum-norm interpolating shift obeys the same bound.

First compare the unconditioned Gaussian priors. Freeze the seed and a numerical transcript prefix. All ages chosen along that prefix are now fixed. If $A$ contains the preceding nuisance rows and $a_\pm$ their base readings, the conditional coefficient means are $A^\dagger(Y-a_\pm)$ and both conditional covariances are $b_*^2\operatorname{proj}_{\ker A}$. This follows by successive one-row Gaussian conditioning, including for Borel age rules that are discontinuous in previous answers. A dependent row gives equal point masses because the base contrast is interpolable on the augmented list.

Let $d_*$ be the terminal minimum-norm shift at a common transcript. Each prefix shift is its orthogonal projection onto the prefix row span. At a new innovation row $v$, the predictive means differ by $v^\top d_*$ up to sign and the common variance is $b_*^2\|v\|^2$. The nonzero normalized innovation rows are orthonormal along a path. The sum of conditional relative entropies is consequently at most

$$
\frac{\|d_*\|^2}{2b_*^2}\le\frac{K^2T^2}{2b_*^2}.
\tag{40.3}
$$

Pad stopped paths with dummy symbols. The relative entropy chain rule, also including the common independent seed, and Pinsker's inequality give transcript total variation $O(T/b_*)$, uniformly over all such policies.

The cutoff in (40.1) does not cost a fixed probability error. Append the same independent standard Gaussian vector to each transcript law. At a terminal transcript, project it onto the terminal row null space, multiply by $b_*$ and add the corresponding posterior mean. These posterior reconstructions have the respective original unconditioned coefficient laws. At a common augmented transcript the two reconstructions differ by the minimum-norm shift $d_*$, hence by at most $KT$. Their radius-$b_*$ cutoff events can disagree only in a shell of width $KT$ about radius $b_*$. The unconditional Gaussian shell probability is $O(T/b_*)$. The difference between the two restricted augmented measures is bounded by their total variation plus this cutoff mismatch. Divide by their common positive cutoff probability $\Pr(\|N(0,I_r)\|\le1)$, then discard the extra vector. Thus the physically conditioned transcript laws also have total variation $O(T/b_*)$.

Only this comparison uses interpolants depending on a numerical transcript. The actual input laws have already been drawn before the seed; no alternative, nuisance coefficient or error curve is chosen after sampling begins.

### 40.2. Cap three, cap five and strict quintic separation

Clip any estimate $W$ to the exact global target interval $[-3H/\sqrt{14},2H/\sqrt{14}]$. If the uncontracted endpoints have target gap $2D_r$, their contracted gap is $2(1-\eta)D_r$. The two signed lower bounds on absolute loss give equal-prior Bayes risk at least

$$
(1-\eta)D_r-\frac12|\mathbb E_+W-\mathbb E_-W|
\ge (1-\eta)D_r-C\frac{T}{\eta}.
\tag{40.4}
$$

Here the target means equal the base targets by symmetry, while the estimate difference is bounded by the target-interval length times transcript total variation. The supremum over fixed admissible inputs dominates this Bayes average. Take $\eta=\sqrt T$.

For $r=3$, choose endpoints attaining $D$ in (38.9), including their cancelling calibrations. This proves $R_3(T,\delta)\ge D-C\sqrt T$ for every $\delta\ge0$, completing Theorem 38.1. For $r=5$, choose endpoints attaining (39.12). The same argument proves

$$
R_5(T,\delta)\ge D_5-C\sqrt T,\qquad \delta\ge0,
\tag{40.5}
$$

for all sufficiently small $T$. Both bounds cover unknown labels, repeats, arbitrary Borel causal ages, early stopping and independent private randomization. The constants depend only on the fixed physical parameters. The choice $e=0$ makes the lower bound valid at every noise radius.

Put $c_5=D_5/(512\kappa)>0$. For any fixed $0\le c_+<c_5$, (39.13) ensures $\delta\le\delta_{\rm phys}(T)$ uniformly when $0\le\delta/T^5\le c_+$ and $T$ is sufficiently small. Equations (39.2), (39.5) and (40.5) then give

$$
\begin{aligned}
R_6(T,\delta)&=R_\infty(T,\delta)=\delta\|\nu_T\|_{\rm TV},\\
R_5(T,\delta)-R_6(T,\delta)
&\ge D_5-512\kappa\,\frac{\delta}{T^5}-C\sqrt T>0.
\end{aligned}
\tag{40.6}
$$

Thus six fixed ages attain the exact finite-horizon whole-record value, and every policy with cap at most five has strictly larger minimax risk on each such compact subthreshold quintic range. This includes $\delta=0$. The bound does not settle the exact randomized causal minimum at the first physical threshold, or ratios approaching $c_5$ inside its $O(\sqrt T)$ boundary window. Likewise the cubic estimate (38.16) leaves its stated boundary window unresolved. Finer cubic ratios $\delta/T^3\to0$ still require the separate quartic, quintic and intermediate regimes of §§28–29; they do not share a single constant $D_4$.

### 40.3. Sources, independent audit and native checks

The source baseline is Theory commit `795f143dcc623e0721939e549b125e29e6f0efd4`, specifically §§27–29 and §37 of this article, and main commit `bed19e64f554fd32d45b8407987b9e17534ffb4e`, specifically `D5/S3/Observer/Linear/FourVertexPortPulses.lean`. Both were read from their exact commit objects. The main source supplies the physical graph and pulse-endpoint theorems; it does not formalize the statistical theorems in §§38–40. No Lean build or new kernel acceptance is claimed.

The ordinary source independently audited for this append is `crossdomain-dec06-round7/port/proof.txt` (6 December 2026). Its predecessors are `four-vertex-mass-coupled-causal-20261202/proof.txt`, `four-vertex-low-query-causal-20261201/proof.txt`, and `four-vertex-exact-drift-optimal-design/proof.txt`. The six-contact implicit-function construction and the localized Gaussian innovation/truncation method reuse the last source's methods, with native feasibility enforced here. The cubic leading limits, hard-cap leading values and positivity of $\kappa$ remain attributed to §§27–29; the cubic saturation formula remains attributed to §37. The additions are the uniform error bounds, finite value formula and shrinking-window estimate, together with exact finite-horizon six-age equality up to the native LP boundary and its $O(T)$ normalized threshold asymptotic.

The accompanying independent native diagnostic `audit.py` checks exact cubic and quintic coefficient weights, the raw vertex-to-centered matrix identity, strict graph-edge positivity, mass preservation, all six contact signs, stationarity equations and heat/calibration moments. It also solves the actual finite native-endpoint LPs (39.3), rather than merely testing an interior-radius lower bound. These are bounded diagnostics; the continuum band and uniform arbitrary-causal lower bounds are established by the proofs above.

For $M=256$, $\gamma=1$, $q=1/256$, $H=1$ and $\epsilon_0=\epsilon_1=\rho=0.05$, the native run exits zero. It checks each ordered label pair and each of $m_0=0,1/2,1$, using 85-digit contact calculations and ordinary floating-point LP residual checks. The coefficient is $\kappa\approx0.27619308017714924$. At $T=1/1024$ and $1/2048$, respectively, $T^5\|\nu_T\|_{\rm TV}$ is approximately $143.67179206435491$ and $142.53707414874593$, approaching $512\kappa\approx141.41085705070041$. For the unknown-label LP maximum, $\delta_{\rm phys}(T)/T^5$ is approximately $0.001859936354330885$ and $0.001874742430111513$, approaching $c_5\approx0.001889672532537176$ in this fixture. The diagnostic verifies strict positivity and all mass-conditioned gain margins after an interior contraction, matched physical half-target and certificate values, and infeasibility at $1.01$ times each computed component's radial amplitude. These numerical values illustrate the theorem and are not exact numerical proofs of LP optimality or continuum assertions.

The ordinary proof covers both mass boundary cases and every allowed fixed graph parameter, with all native positivity constraints retained. The remaining finite-horizon boundary-window questions stated above, and formal statistical verification, remain open within this contribution.

## 追加锚（本行以下为增补区）

## 41. Uniform positive weighted Hodge spectrum from the physical spanning walk

Use the actual weighted graph incidence and positive port networks
of ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION.md §22 at Theory
af0f748319efb0e7acfca23c447b906b0bf96233, particularly Theorems
22.1,22.7. We work first with arbitrary finite weighted graph
complexes having only vertices and edges. Grounds are reservoir
terms in the thermal stiffness and are removed when taking the
ordinary cochain Hodge operator, as in §22.

Let $G$ be a finite undirected graph, with $n\ge1$ vertices,
positive capacity $m_v$ at each vertex and positive conductance
$c_e$ at each present edge. Allow disconnected graphs, parallel
edges and loops with the usual zero incidence column for a loop.
Let $B$ be any oriented incidence matrix, $M=\operatorname{diag}(m_v)$
and $C=\operatorname{diag}(c_e)$. The actual normalized weighted
incidence and two Hodge matrices are

$$
D=M^{-1/2}BC^{1/2},\qquad
\Delta_0=DD^T,\quad \Delta_1=D^TD .
$$

Their positive eigenvalues, with multiplicity, coincide, since
$D$ and $D^T$ transport their positive eigenspaces inversely up
to the eigenvalue. Their kernels have dimensions $b_0$ and $b_1$
by the graph chain complex. All claims below retain this physical
capacity and conductance convention.

**Theorem 41.1 (Uniform positive spectral counting).** Suppose
for fixed constants $m_*>0,c_*>0$ every vertex mass is at most
$m_*$ and every present non-loop edge conductance is at least
$c_*$. There is an absolute constant in each of the following
bounds independent of graph size, connectivity, degrees, and
the upper conductances:

$$
\frac1n\#\{0<\lambda_j(\Delta_0)\le\epsilon\}
\le \sqrt{\frac{2m_*\epsilon}{c_*}},
$$

and

$$
0\le\frac{\operatorname{Tr}e^{-t\Delta_0}-b_0}{n}
=\frac{\operatorname{Tr}e^{-t\Delta_1}-b_1}{n}
\le \sqrt{\frac{\pi m_*}{2c_* t}}
\qquad (t>0).
$$

The common positive trace is understood with zero value for
an isolated vertex component.

Proof. Deal first with a connected component of $N\ge2$
vertices. Choose a spanning tree ignoring loops, and perform
a depth-first closed tree walk, traversing each tree edge
once in each direction. Its sequence has $2N-1$ vertices
with repetitions, and contains every physical vertex. Set
$L=2N-1$ and let $P_L$ be the ordinary unit-weight path on
these $L$ positions.

For a real function $x$ on the physical component, lift it
to the path function $\widetilde x$ by copying its value at
each position of the tree walk. This is an injective linear
map. Its physical edge energy and norms obey

$$
\begin{aligned}
\sum_{a=1}^{L-1}|\widetilde x_{a+1}-\widetilde x_a|^2
&=2\sum_{e\in{\rm tree}}|x_{e^+}-x_{e^-}|^2\\
&\le \frac2{c_*}\sum_{e\in G}c_e|x_{e^+}-x_{e^-}|^2,\\
\|\widetilde x\|_2^2
&\ge\sum_v|x_v|^2\ge m_*^{-1}\sum_vm_v|x_v|^2 .
\end{aligned}
$$

The normalized physical Laplacian eigenvalue Rayleigh
quotient is the ratio of the last weighted edge energy and
mass norm in the $x$ variables (set $y=M^{1/2}x$).
For each $1\le k\le N$, lift the span of the first $k$
physical eigenvectors in these variables. Its dimension
remains $k$, so the path min-max formula and the preceding
bounds give

$$
\lambda_k(\Delta_0|_{\rm comp})
\ge \frac{c_*}{2m_*}\lambda_k(P_L).
$$

The path's ordered eigenvalues are
$\lambda_k(P_L)=4\sin^2(\pi(k-1)/(2L))$.
For example this follows by substituting its first
$L$ discrete cosine vectors
$v_j=\cos(\pi(k-1)(j-1/2)/L)$ into the path difference
matrix with the endpoint degrees equal to one; the
cosine vectors are mutually orthogonal and exhaust the
$L$ eigenvectors. The chord bound for sine on $[0,\pi/2]$
gives
$\lambda_k(P_L)\ge 4(k-1)^2/L^2\ge (k-1)^2/N^2$.
Consequently for every positive physical eigenvalue,
with $j=k-1$,

$$
\lambda_{j+1}(\Delta_0|_{\rm comp})
 \ge \frac{c_*}{2m_*}\frac{j^2}{N^2},\qquad
 1\le j\le N-1.
$$

The number of these at most $\epsilon$ is at most
$N\sqrt{2m_*\epsilon/c_*}$. Sum over connected components,
including the empty positive spectrum of isolated vertices,
to get the first bound without an additive kernel term.
For the heat trace, put $a=c_*/(2m_*)$ and use

$$
\sum_{j=1}^{N-1}e^{-ta j^2/N^2}
\le\int_0^\infty e^{-ta x^2/N^2}\,dx
=\frac{N\sqrt\pi}{2\sqrt{at}} .
$$

Summing over components and dividing by $n$ proves the
second bound, including the exact equality of the two
positive heat traces.

## 42. Uniform heat exchange and the sharp path power

**Theorem 42.1.** On any
sequence of such physical graphs with common constants
$c_*,m_*$, the per-vertex Hodge heat traces approach the
per-vertex Betti numbers uniformly in graph size with
error $O(t^{-1/2})$. For example, if along any volume sequence
$b_i/n\to\beta_i$ and the normalized heat traces have a limit
at each $t>0$, the two iterated limits agree and equal
$\beta_i$. With these Betti-density limits, along every joint sequence
$t_n\to\infty$ the normalized heat traces tend to the same limit. The result
also applies to the per-vertex degree zero minus degree one
heat supertrace, which is already exactly
$(b_0-b_1)/n$ at every $t$.

The $t^{-1/2}$ power in the separate positive trace estimate
cannot be improved uniformly. Use the real path graph on
$N$ vertices with unit masses and unit conductances. For
$t\ge1$ and $N\ge 4\pi\sqrt t$, the first
$\lfloor N/(2\pi\sqrt t)\rfloor$ positive path eigenvalues
satisfy $t\lambda_{j+1}\le1/4$, since $\sin x\le x$ gives
$\lambda_{j+1}\le\pi^2j^2/N^2$. Thus the positive trace per
vertex is at least $e^{-1/4}/(4\pi\sqrt t)$. Degree one
has exactly that same positive trace. This is a real
bounded-degree, unit-capacity family.

The first statement follows by direct application of the
uniform bound and the assumed Betti density limit. If the heat-trace limit exists at arbitrarily large fixed times
without initially assuming a Betti limit, the same uniform
estimate makes
the Betti densities a Cauchy sequence: choose large $t$
then compare the fixed-$t$ heat traces. This also proves
existence of the common Betti limit whenever the normalized heat traces converge at arbitrarily
large fixed values of $t$. To handle degree one, use its positive-trace equality
as above. All assertions about heat traces are normalized
per vertex, as in the physical hidden-triple family of §22.7.

## 43. Port-invisible weak conductances and exact joint heat crossover

**Theorem 43.1.** There are two sequences of
connected physical weighted graphs, each on $4n$ vertices
of maximal degree five, all masses one, equal first Betti
numbers, same vertex and edge sets at each $n$, and identical
complete port heat and resolvent at every time and parameter.
The grounded thermal gap is at least one in both. Their
unnormalized degree-one Hodge trace differences divided by
$4n$ have noncommuting iterated long-time and volume limits.

Construction. For each $n\ge1$, use a trunk path on $n$
labelled ports with unit edge conductances. At each port
attach a triple of hidden vertices, connected to that port
by three identical positive conductances
$a_n=1/n$ (or any $a_n>0$ tending to zero). Internally the
three hidden vertices form a weighted path with two edges
of weight $b_n$. In model $G_n^{(1)}$ set $b_n=1$ and in
model $G_n^{(2)}$ set $b_n=a_n$. These are two physical
graphs with precisely the same support and external
conductances, so their edge and Betti counts agree.
The maximum degree is at most five.

Add unit reservoir ground at every vertex for the thermal
experiment, giving stiffness $I+L_G$ and gap at least one.
For Hodge traces remove the grounds as in §22. On each
hidden triple its orthogonal zero-sum space $W_j$ reduces
the Laplacian and has eigenvalues $a_n+b_n$ and
$a_n+3b_n$, since the physical unit three-vertex path has
positive eigenvalues one and three. The complementary
visible space consists of all port coordinates and the
constant coordinate in each triple. It reduces the
Laplacian with a restriction common to both models,
independent of the internal hidden edge weight. This is
checked directly from the equal port links: their row on
each triple is constant and the internal path Laplacian
kills its constant vector. The complete thermal port
heat and resolvent blocks therefore agree for the actual
grounded experiment at all $t\ge0$ and resolvent parameters,
including the static response.

The common vertex and edge sets give identical $b_0,b_1$.
The degree-zero positive visible restrictions coincide.
The equality of positive spectra between $\Delta_0$ and
$\Delta_1$ in each graph therefore gives EXACTLY

$$
\begin{aligned}
\mathcal H_n(t)
&=\frac{\operatorname{Tr}e^{-t\Delta_1(G_n^{(2)})}
       -\operatorname{Tr}e^{-t\Delta_1(G_n^{(1)})}}{4n}\\
&=\frac14\left[
e^{-2ta_n}+e^{-4ta_n}
-e^{-t(a_n+1)}-e^{-t(a_n+3)}\right].
\end{aligned}
$$

For every finite $n$, $\lim_{t\to\infty}\mathcal H_n(t)=0$.
For every fixed $t>0$, the volume limit is
$(2-e^{-t}-e^{-3t})/4$, whose long-time limit is $1/2$.
Hence the iterated limits differ. Along joint scales
$t_n\to\infty$ and $t_na_n\to u\in[0,\infty]$, the exact
same physical family has limit

$$
\lim_n\mathcal H_n(t_n)=\tfrac14(e^{-2u}+e^{-4u}),
$$

with zero at $u=\infty$. This follows from the four displayed
terms and $a_n\to0$. Thus the invisible positive spectral mass
has a complete joint crossover. Every finite graph has
unchanged homology and all present conductances are positive.
The conductance floor hypothesis of Theorem 41.1 fails, while
the grounded thermal gap and common port experiment persist.
The full degree-zero minus degree-one supertrace of each
graph itself remains exactly its Euler characteristic.
The noncommuting statement concerns the separate degree-one
heat trace and difference across models, not a changing
finite graph supertrace.

This extends the isospectral Betti separation in §22.7 in a
different direction: identical complete port data, identical
homology, and positive hidden spectra escaping to zero in
a physical joint scale. The uniform low-spectrum theorem is
independent of port visibility and quantitatively controls
when such an exchange can be justified.

## 44. Proof provenance and exact physical replay

The physical hidden-triple and weighted incidence antecedents are
the previously published Theorems 22.1–22.7. The new author proof
is ../hodge/proof.txt, SHA256 f3ca323bd8724d8a568cfaa0872220cc7f8d66039cdabb3bf1bc55c879255ce6,
with the prior Theory fixed at af0f748319efb0e7acfca23c447b906b0bf96233
and main at 7f65599f032474631ce2be7d0be76cbc9612afd3.
The independent Pro audit, broker task 24a5b772-b4e0-49d6-bfce-72292a2b7198,
returned observed gpt_6_pro, effort pro and terminal stop.
It verified the spanning-walk minmax direction, exact constants,
sharpness, physical Hodge normalization, the two hidden spectra,
port matrix equality and all joint crossover formulas. It requested
explicit Betti-density convergence in the joint-limit assertion
and arbitrarily large fixed-time convergence in the converse
Cauchy argument. Section 42 includes these qualifications.
The original reviewed proof SHA256 is 36175d678002d3828805d9ba31a50a67b6953bc59f5b3d3435f1a3fa71606f74.

The exact native check ../hodge/check.py, SHA256 9849f303f7ad10389db28ce3f58421aef07dc7d5850f7ba2236407d91cb0e650,
builds literal weighted incidences at sizes 4,8,12,16, verifies
their ranks and equal Betti counts, common port matrix powers
through order six and exact resolvents at three parameters.
It checks both hidden eigenvectors on every triple and exact
weak-cut component counts. These finite arithmetic checks
corroborate the explicit physical example, and the analytic
proofs establish the uniform bounds and all asymptotics.
Formalization and frozen declarations remain queued.

## 追加锚（本行以下为增补区）

## 45. Weak-edge fragmentation and capacity-tail upper bounds

Use the actual weighted graph incidence and Hodge conventions of
§41. For a positive cutoff $c$, let $G_{\ge c}$ be the
spanning graph obtained by deleting all non-loop edges of
conductance less than $c$. Keep all vertex capacities and all
remaining physical edge weights. Define the number of newly
fragmented components

$$
f_G(c)=b_0(G_{\ge c})-b_0(G)\ge0.
$$

Loops can be kept throughout because they do not change
connectivity or $\Delta_0$. The Hodge kernel in degree one
may include loops, but the common positive spectrum identity
remains exact.

Define $N_G^+(\epsilon)=\#\{0<\lambda_j(\Delta_0(G))
\le\epsilon\}$, counting multiplicity.

**Theorem 45.1 (Fragmentation upper and mass-tail correction).**
For every positive $c,m_*$, write
$r_G(m_*)=\#\{v:m_v>m_*\}$. Then every such finite graph,
with arbitrary degrees and positive capacities, satisfies

$$
\begin{aligned}
N_G^+(\epsilon)
&\le f_G(c)+r_G(m_*)+
n\sqrt{2m_*\epsilon/c},\\
\frac{\operatorname{Tr} e^{-t\Delta_i(G)}-b_i(G)}{n}
&\le \frac{f_G(c)+r_G(m_*)}{n}
  +\sqrt{\frac{\pi m_*}{2ct}},\qquad i=0,1 .
\end{aligned}
$$

Proof. In the vertex-function variables of §43, the
weighted generalized energy quotient has numerator
$\mathcal E_G(x)=\sum_e c_e|x_{e^+}-x_{e^-}|^2$ and
denominator $m(x)=\sum_v m_v|x_v|^2$.
First replace all masses by
$m_v'=\min(m_v,m_*)$, and delete the weak non-loop edges.
Call the resulting physical operator $\Delta'$.
Let $U$ be the spectral subspace of $\Delta_0(G)$ with
eigenvalues at most $\epsilon$, including all zero modes,
transferred to the vertex-function coordinates.
Every nonzero $x\in U$ has
$\mathcal E_G(x)\le\epsilon m(x)$.
The intersection with the coordinate hyperplanes
$x_v=0$ at all $r_G(m_*)$ heavy vertices has dimension
at least $\dim U-r_G(m_*)$. On this intersection
$m(x)=m'(x)$, and the strong-edge energy is no larger
than $\mathcal E_G(x)$. Its Rayleigh quotient for
$\Delta'$ is therefore at most $\epsilon$.
The min-max dimension principle gives

$$
b_0(G)+N_G^+(\epsilon)-r_G(m_*)
\le b_0(G_{\ge c})+N_{\Delta'}^+(\epsilon).
$$

The truncated graph has the mass cap and conductance floor
required by Theorem 41.1. Substitute its uniform
spectral bound to obtain the first inequality.

For every $\lambda>0$,
$e^{-t\lambda}=\int_\lambda^\infty t e^{-ts}\,ds$.
Sum over the finite positive spectrum. The counting bound
gives the constant term $f_G(c)+r_G(m_*)$ and the square-root
term $n\sqrt{2m_*/c}\,t^{-1/2}\Gamma(3/2)$,
where $\Gamma(3/2)=\sqrt\pi/2$. This is the displayed
trace bound. The degree-one positive spectrum agrees
with degree zero, which proves the result for both.

## 46. A matching physical fragmentation lower bound

**Theorem 46.1.** Suppose the non-loop degree, counting
parallel edges, is at most $d_*$ at every vertex and
$m_v\ge m_->0$. For every $c>0$,

$$
N_G^+(2d_*c/m_-)\ge f_G(c).
$$

Proof. Let $U$ be the space of functions constant on each
connected component of $G_{\ge c}$. Its dimension is
$b_0(G_{\ge c})$. Only deleted weak edges contribute
to its original energy. On this entire space,

$$
\begin{aligned}
\mathcal E_G(x)
&=\sum_{e:c_e<c}c_e|x_{e^+}-x_{e^-}|^2\\
&\le2c\sum_{e:c_e<c}(|x_{e^+}|^2+|x_{e^-}|^2)\\
&\le2cd_*\sum_v|x_v|^2
\le(2cd_*/m_-)\,m(x).
\end{aligned}
$$

Min-max gives at least $\dim U$ physical eigenvalues
at most $2d_*c/m_-$, including the $b_0(G)$ zero modes.
Subtracting the latter proves the lower bound.
For $d_*=0$ there are no non-loop edges, all fragment
counts and positive spectral counts vanish.

## 47. Exact uniform Hodge heat exchange criterion

**Theorem 47.1.**
Let $(G_n)$ be an arbitrary finite graph sequence, with
number of vertices $n$ in the formulas below replaced
by $n_G=|V(G_n)|$ if the indices differ. Assume a common
upper bound $d_*$ on non-loop degrees (counting parallel
edges) and uniform positive lower and finite upper mass
bounds $m_-\le m_v\le m_*$. There is no uniform positivity
lower bound on the conductances.

Then the following conditions are equivalent:

(i) The positive weak-edge fragmentation density tends to zero:

$$
\lim_{c\downarrow0}\limsup_{n\to\infty}
       \frac{f_{G_n}(c)}{n_G}=0 .
$$

(ii) The normalized positive spectrum has no nonzero mass
collapsing toward zero:

$$
\lim_{\epsilon\downarrow0}\limsup_{n\to\infty}
       \frac{N_{G_n}^+(\epsilon)}{n_G}=0 .
$$

(iii) The excess normalized Hodge heat traces above their
actual kernel dimensions vanish in the thermodynamic
long-time limit:

$$
\lim_{t\to\infty}\limsup_{n\to\infty}
\frac{\operatorname{Tr}(e^{-t\Delta_i(G_n)})-b_i(G_n)}{n_G}
=0,\qquad i=0,1 .
$$

These are also equivalent to the corresponding uniform
supremum conditions over all indices $n$ of this fixed sequence, and to convergence of
the normalized excess to zero along every joint sequence
$n_j\to\infty,t_j\to\infty$.

Proof. If (i) holds, use Theorem 45.1 with this common mass cap,
so the mass-tail count is zero. For each $c>0$, the limsup
of the normalized positive count at $\epsilon$ is at most
the limsup fragmentation density plus
$\sqrt{2m_*\epsilon/c}$. Take $\epsilon\downarrow0$
first and then $c\downarrow0$. Conversely Theorem 46.1
implies (i) from (ii), since its positive cutoff
$2d_*c/m_-$ tends to zero with $c$.

For (ii) to (iii), every normalized positive spectral
measure has total mass at most one in either Hodge degree.
Splitting at $\epsilon>0$ yields

$$
\frac{\operatorname{Tr}e^{-t\Delta_i}-b_i}{n_G}
\le \frac{N_G^+(\epsilon)}{n_G}+e^{-t\epsilon}.
$$

Take the volume limsup, let $t\to\infty$, and then
$\epsilon\downarrow0$. Conversely, the same excess trace
is at least $e^{-t\epsilon}N_G^+(\epsilon)/n_G$.
Let $\epsilon\downarrow0$ at fixed $t$ and then send
$t\to\infty$ to get (ii).

Each fixed finite graph has a strictly positive minimum
positive eigenvalue when its positive spectrum is nonempty.
For (i), its finitely many positive edge weights likewise
have a minimum, so its fragmentation eventually vanishes.
Consequently passing from a volume limsup to a supremum over
all sequence indices makes no difference in these limits:
after making the large-index bound small, decrease the
cutoff (or increase the time) to handle the finitely many
remaining graphs. The uniform form of (iii) implies
every joint-limit assertion. If (iii) fails, monotonicity
in $t$ yields a subsequence with times $t_j\to\infty$
and indices $n_j\to\infty$ on which the excess is bounded
below by a positive constant, proving the converse.

In particular, under the degree and mass bounds, condition
(i) exactly characterizes uniform exchange of the separate
positive Hodge heat traces and projection onto their kernels.
Whenever the Betti densities converge, this gives the
corresponding equality of the per-vertex long-time and
thermodynamic limits, and the joint convergence. The
difference of the degree-zero and degree-one normalized
heat traces already equals the Euler density for every
finite graph and every time.

**Corollary 47.2 (Weak-edge and capacity-tail sufficient condition).**
Without bounded degrees, or a uniform mass cap, the upper
bound in Theorem 45.1 still proves the uniform exchange if

$$
\lim_{c\downarrow0}\limsup_n f_{G_n}(c)/n_G=0,\qquad
\lim_{m_*\to\infty}\limsup_n r_{G_n}(m_*)/n_G=0 .
$$

Choose $c,m_*$ first to make both nonnegative volume
density terms small and then send $t$ large. This permits
arbitrary relative rates of conductance and mass outliers
under the two stated density conditions.

The criterion is formulated on the actual weighted graph,
retains every weak positive edge before taking the spectral
operator, and quantifies exactly when positive Hodge mass
can turn into apparent zero spectral mass. In the port-invisible
weak-triple construction of §43, at each fixed small
$c>0$, the second family loses all internal and attachment
edges for sufficiently large $n$ and has $3n$ newly
fragmented components. The first family loses only the
attachments and has $n$ new components. Both weak-cut
densities persist and their separate Hodge heat limits
are allowed to fail uniformity. The exact difference of
their hidden spectral contributions was computed in §43.

## 48. Proof provenance and physical scope

The source is ../hodge/weak-cuts.txt, SHA256 efeac5c294e19e5dd1855349e0c5739b9eda151e4c718f342044e93220ce9d54.
The independent Pro task de8899c6-4dce-4d25-8412-897d8335fa94 returned
gpt_6_pro, effort pro and terminal stop. It verified the
coordinate-intersection dimension, clipped weighted Rayleigh
quotient, original and fragmented zero multiplicities,
count-to-heat bound, converse under the common degree and
lower-mass hypotheses, and all limit quantifiers.
The fixed-sequence uniform supremum convention is explicit above.
The preceding physical hidden-triple proof and exact component
count replay remain the antecedents. The upper estimate allows
arbitrary connectivity and degree, while the converse has the
stated common degree and two-sided mass hypotheses. Betti density
convergence is retained when an actual limiting Betti number
per vertex is asserted. These results are independently audited
ordinary proofs for the physical graph complex, awaiting kernel
formalization.

## 追加锚（本行以下为增补区）

## 49. Weighted physical resistance and low-spectrum counting

Use the actual weighted graph, degree-zero and degree-one positive
spectrum conventions of §§41–48 of
ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION.md, especially the
weak-fragmentation bounds just published at Theory #559.
We strengthen the uniform heat rate using the sum of physical
edge resistances, then derive sharp bounds for conductance tails.

**Lemma 49.1 (Weighted path low-spectrum bound).**
Let a finite physical path have positive masses on its vertices,
total mass $M$, positive conductance on each edge, and total
edge resistance $R=\sum_e 1/c_e$. For a path with at least
one edge,

$$
N^+(\epsilon)\le 5\sqrt{MR\epsilon},\qquad \epsilon>0 .
$$

Here zero modes are excluded. A one-vertex path has zero positive
count.

Proof. Write its vertices in path order $1,\ldots,L$. For an integer
$k\ge1$, choose a finite set of vertices $S$ as follows.
Include both endpoints. For every interior level $jM/k$,
$1\le j\le k-1$, of the cumulative mass
$M_i=\sum_{a\le i}m_a$, include the first vertex at which the
level is reached or passed. For every interior level $jR/k$ of the
cumulative resistance $R_i=\sum_{a<i}1/c_{a,a+1}$, include both
vertices of the edge whose left cumulative value is strictly
below the level and whose right value reaches or passes it.
This gives at most $3(k-1)+2=3k-1$ vertices, including
coincidences only once.

Between consecutive selected vertices $a<b$, any nonempty unsensed
interior has total mass at most $M/k$. Otherwise $(M_a,M_{b-1}]$
would contain an interior grid mass level and its first reached
vertex would be unsensed, which contradicts the construction.
Its full path segment, including the adjacent edges to the
two selected endpoints, has total resistance at most $R/k$:
otherwise an interior grid level lies strictly inside $(R_a,R_b)$.
The crossing edge and both its endpoints would force an additional
selected vertex inside the nonempty interior. If a segment consists of a single
edge it has no unsensed mass and needs no estimate.

Let a function $x$ vanish on every vertex of $S$. By telescoping
from the left selected endpoint and Cauchy–Schwarz with the
actual resistance/conductance factors, for every unsensed
vertex of a segment $I$,

$$
|x_v|^2\le (R/k)\mathcal E_I(x).
$$

Multiplying by its physical mass and summing first within each
segment and then across the disjoint edge segments gives

$$
\sum_v m_v|x_v|^2\le (MR/k^2)\mathcal E(x).
$$

Thus if $\epsilon<k^2/(MR)$, the spectral subspace of eigenvalues
at most $\epsilon$, including zero, has dimension at most
$|S|$. Otherwise its intersection with the $|S|$ zero-coordinate
conditions would contain a nonzero vector contradicting this
Rayleigh bound.

For a connected path the weighted variance identity also gives
the elementary gap

$$
\begin{aligned}
\sum_i m_i|x_i-\bar x|^2
&=\frac{1}{2M}\sum_{i,j}m_i m_j |x_i-x_j|^2\\
&\le \frac{MR}{2}\mathcal E(x),\qquad
\bar x=M^{-1}\sum_i m_i x_i .
\end{aligned}
$$

Indeed the resistance of the path between $i,j$ is at most $R$,
and weighted Cauchy–Schwarz bounds their squared difference
by $R\mathcal E(x)$. This gives no positive eigenvalues
at $\epsilon<2/(MR)$ and in particular when
$\sqrt{MR\epsilon}<1$.

For the other values choose
$k=\lfloor\sqrt{MR\epsilon}\rfloor+1$.
The previous dimension bound gives the positive count at most
$3k-2\le 3\sqrt{MR\epsilon}+1\le 4\sqrt{MR\epsilon}$
when the square root is at least one. The stated bound with
constant five follows uniformly.

## 50. Graph spanning-forest resistance bound

**Theorem 50.1.**
Let each vertex mass of an arbitrary finite weighted graph
be at most $m_*$. Select a spanning tree in each component
with at least two vertices, and let $R_{\rm tree}$ be the sum
of all physical edge resistances on this forest. Then

$$
N_G^+(\epsilon)\le 5\sqrt{8m_* n R_{\rm tree}\epsilon}.
$$

Proof. For a component of $N$ vertices use the actual
depth-first tree walk of §41, repeating every tree edge twice.
The comparison path is built from the physical spanning walk.
This time give the walk path copy of vertex $v$ the original
mass $m_v$ and give every traversed edge its original
conductance. The total path mass is at most $(2N-1)m_*$
and its total resistance is twice the component tree resistance.
The lift of a physical vertex function by copying all visits
is injective, and its energy is twice the tree energy, at most
twice the original graph energy. Its mass norm is at least
the physical mass norm because every vertex occurs.
Thus lifting the first $k$ physical eigenspace gives
$\lambda_k(P)\le 2\lambda_k(G)$ for every allowed $k$.
Both path and original component have one zero mode.

If the component has $q$ positive eigenvalues at most
$\epsilon$, the path therefore has at least $q$ positive
eigenvalues at most $2\epsilon$. Lemma 49.1 with the stated
mass and resistance bound gives
$q\le5\sqrt{8m_* N R_{\rm tree,comp}\epsilon}$.
Summing over components and applying Cauchy–Schwarz to
$\sum\sqrt{N R_{\rm tree,comp}}$ proves the bound.
Isolated vertices contribute no positive spectrum.

For any conductance cutoff $c>0$, apply this bound to
$G_{\ge c}$, choosing its spanning forest. Min-max for
deleting edges and subtracting the original zero modes, as
in Theorem 45.1, gives

$$
N_G^+(\epsilon)
\le f_G(c)+5\sqrt{8m_* n\epsilon
                       \sum_{e:c_e\ge c,\ e\text{ non-loop}}1/c_e}.
$$

The forest lies among the retained actual positive edges.
No bounded degree is needed for this general resistance bound.

## 51. Sharp rates from the physical weak-conductance tail

**Theorem 51.1.**
Assume a common upper mass bound $m_*$, common bound
$d_*$ on the physical non-loop degree counting parallel
edges, and the following quantitative lower-conductance
tail for every graph in the family:

$$
\frac1n\#\{e\text{ non-loop}:0<c_e<u\}
\le A u^\gamma,\qquad 0<u\le1,\quad \gamma>0 .
$$

There are constants depending only on $m_*,d_*,A,\gamma$
such that uniformly in the graph size and all its
other conductances, for $0<\epsilon\le1/2$,

$$
\frac{N_G^+(\epsilon)}{n}
\le C
\begin{cases}
\epsilon^{\gamma/(1+\gamma)},&0<\gamma<1,\\
\sqrt{\epsilon\log(e/\epsilon)},&\gamma=1,\\
\sqrt{\epsilon},&\gamma>1.
\end{cases}
$$

For $t\ge2$ the corresponding uniform positive heat
excess in either physical Hodge degree obeys

$$
\frac{\operatorname{Tr}e^{-t\Delta_i}-b_i}{n}
\le C'
\begin{cases}
t^{-\gamma/(1+\gamma)},&0<\gamma<1,\\
\sqrt{\log(et)/t},&\gamma=1,\\
t^{-1/2},&\gamma>1.
\end{cases}
$$

Proof. Deleting one edge increases the component count by at
most one, so $f_G(c)/n\le A c^\gamma$ for $0<c\le1$.
The retained resistance sum satisfies

$$
\frac1n\sum_{e:c_e\ge c,\ e\text{ non-loop}}\frac1{c_e}
\le d_*/2+A\int_c^1 u^{\gamma-2}\,du .
$$

To see this, for each edge weight between $c$ and $1$ use
$1/c_e=1+\int_{c_e}^1u^{-2}du$, and for all larger weights
use $1/c_e\le1$. Sum over the finite edge set and integrate
its actual count of edges with $c_e\le u$. The strict tail convention changes only
a finite set of integration endpoints.

For $0<\gamma<1$ this sum per vertex is at most
$C c^{\gamma-1}$ (including the degree term). In Theorem 50.1
choose $c=\epsilon^{1/(1+\gamma)}$. Its first contribution
is $O(\epsilon^{\gamma/(1+\gamma)})$, and the second is
$O(\sqrt{\epsilon c^{\gamma-1}})$ of the same order.
For $\gamma=1$, choose $c=\sqrt\epsilon$ and use
the logarithm of $1/c$. For $\gamma>1$ the resistance
integral remains bounded as $c\downarrow0$, and the
fragmentation term tends to zero. This yields all three
positive count bounds, with arbitrary graph size retained.

Integrate against $t e^{-t\epsilon}$ as in §45.
The portion $\epsilon>1/2$ contributes at most $e^{-t/2}$,
since the total normalized positive count is at most one.
For the powers use the elementary Gamma integrals.
At $\gamma=1$ put $v=t\epsilon$ and bound

$$
\sqrt{\epsilon\log(e/\epsilon)}
\le t^{-1/2}\sqrt v\,
  \bigl(\sqrt{\log(et)}+\sqrt{|\log v|}\bigr)
$$

for $0<\epsilon\le1/2$. The integrals against $e^{-v}$ of
both $\sqrt v$ and $\sqrt{v|\log v|}$ are finite.
This proves the critical heat rate. The degree-one
positive spectrum agrees exactly with degree zero.

## 52. Physical paths attaining each power and the critical logarithm

**Theorem 52.1.**
All three rates of Theorem 51.1 have matching lower orders
along some joint volume/time sequences on actual simple
connected paths of unit masses and maximal degree two,
satisfying the displayed weak-tail condition with a fixed
constant $A$ in their respective exponent ranges.

For $0<\gamma<1$, pick $\eta_j\downarrow0$ with $0<\eta_j<1$,
set $L_j=\lceil\eta_j^{-\gamma}\rceil$, select integers
$K_j\to\infty$ with $K_j\ge2$, and use a path formed by
$K_j$ blocks of $L_j$ vertices joined by one conductance
$\eta_j$ edge between consecutive blocks. Every internal
edge of a block has conductance one. The graph has
$n_j=K_jL_j$ vertices. For every $0<u\le1$ the non-loop
weak edge count is zero when $u\le\eta_j$ and otherwise
at most $K_j$, so its density is at most
$1/L_j\le\eta_j^\gamma\le u^\gamma$.

On the $K_j$-dimensional space of vertex functions constant
on each block, the original energy is
$\eta_j\sum_{a=1}^{K_j-1}|x_{a+1}-x_a|^2
\le4\eta_j\sum_a|x_a|^2$ and the mass norm square is
$L_j\sum_a|x_a|^2$. Hence at least $K_j-1$ positive
eigenvalues are at most $\epsilon_j=4\eta_j/L_j$.
With $t_j=L_j/(4\eta_j)$, the heat excess per vertex
is at least $e^{-1}(K_j-1)/(K_jL_j)$.
Since $L_j\asymp\eta_j^{-\gamma}$, these are respectively
$\gtrsim\epsilon_j^{\gamma/(1+\gamma)}$ and
$\gtrsim t_j^{-\gamma/(1+\gamma)}$.

For $\gamma=1$, take integers $L_j\to\infty$ with $L_j\ge2$
and $K_j\to\infty$ with $K_j\ge2$. Form a simple path
with $K_j$ disjoint consecutive plateau paths of exactly
$L_j$ vertices each, all plateau internal edges of
conductance one. Join successive plateaus by a connector
path with exactly $L_j$ edges of weights
$1/L_j,2/L_j,\ldots,L_j/L_j$ in that order, using
$L_j-1$ new interior vertices per connector. Each vertex
has mass one. Thus

$$
n_j=K_j L_j+(K_j-1)(L_j-1)\le 2K_j L_j .
$$

For $0<u\le1$, each connector has at most $uL_j$
edges strictly below $u$, and plateau edges do not
contribute. The total count is at most
$(K_j-1)uL_j\le u n_j$, proving the same tail bound
with $\gamma=1,A=1$. Each connector's actual resistance
is $R_j=L_j H_{L_j}$, $H_L=\sum_{m=1}^L1/m$.

For arbitrary coarse values $x_1,\ldots,x_{K_j}$ give
the plateau vertices their respective constants, and
interpolate on every connector linearly with cumulative
physical resistance between its two endpoint values.
The edge increments are proportional to the edge
resistances, so the energy on the connector is exactly
$|x_{a+1}-x_a|^2/R_j$. The original full mass norm square
is at least $L_j\sum_a|x_a|^2$ from the plateau vertices
alone. The resulting linear subspace is injective of
dimension $K_j$, with every quotient at most
$4/(L_j^2 H_{L_j})$. By min-max at least $K_j-1$
positive eigenvalues are below or equal to
$\epsilon_j=4/(L_j^2H_{L_j})$. Their normalized count
is at least $(K_j-1)/(2K_jL_j)\ge1/(4L_j)$.
Since $H_L\asymp\log L$ and
$\log(e/\epsilon_j)\asymp\log L_j$, this is
$\gtrsim\sqrt{\epsilon_j\log(e/\epsilon_j)}$.
Set $t_j=1/\epsilon_j$. The heat excess is at least
$e^{-1}/(4L_j)\gtrsim\sqrt{\log(et_j)/t_j}$.

For $\gamma>1$ the ordinary unit-weight path of §42 has
no edges strictly below any $u\le1$, so it satisfies the
tail condition for every $\gamma$. Its explicit path
eigenvalues give the matching count at joint volumes
large compared to $\epsilon^{-1/2}$ and the matching
heat lower bound at volumes large compared to $\sqrt t$,
as in the proof of Theorem 42.1. This completes the
matching examples. The positive Hodge heat excess in
degree one is identical on every example.

The theorem controls the separate Hodge positive heat mass
from the actual distribution of small edge conductances.
For $0<\gamma<1$ and at the critical $\gamma=1$ it
exhibits the obstruction on simple positive paths with no
artificial edges, grounds or added components. It also
strengthens the generic weak-cut optimization of §45
by retaining total physical resistance.

## 53. Source provenance and exact resistance replay

This append extends the independently audited physical weak-cut
and Hodge estimates of §§41–48. The new author proof is
../hodge/tail-spectrum.txt, SHA256 5efeb9132e8bb4fb6c640f40b2425ac6db8a8a42fe62dac5961e924215814404.
The independent Pro task 06bac959-9bd6-492f-84ec-40c684c1969e returned
observed gpt_6_pro, effort pro and terminal stop. It verified
mass and resistance threshold segmentation including arbitrary
individual jumps, the weighted path lift and minmax direction,
all three resistance tail estimates, and the actual matching
critical and subcritical paths. The explicit grid-crossing and
strict count integration clarifications are included above.

The exact replay ../hodge/tail-check.py (SHA256
b3d150bfbda3f3b1cf5a0fd8f77a45acb4d6ea33273950c7293e61eccdc570f7) checked six critical path
sizes, their actual edge-count tail, harmonic sum resistance,
and cumulative-resistance interpolation energy in rational
arithmetic. The unbounded quantifiers follow from the proofs.

Related primary-source context includes arXiv:1702.02860v3,
*Homogenization theory for the random conductance model with
degenerate ergodic weights and unbounded-range jumps*, whose
abstract concerns ergodic homogenization and low-spectrum
integrability conditions, and arXiv:2303.08382v4,
*Homogenization theory of random walks among deterministic
conductances*, whose abstract concerns deterministic reversible
environments and invariance principles. Their official current
abstract pages were read on 6 December 2026. The present theorem
is an elementary deterministic finite-graph bound and its exact
worst-case path scale. Exhaustive literature priority remains
unverified. Kernel formalization is queued.

## 追加锚（本行以下为增补区）

## 54. Actual iid random-conductance return and averaged Hodge heat

Use the actual weighted Hodge incidence and resistance estimates of
ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION.md §§41–53, at
Theory ab20f90d4ef108b472aa33502a7eba8a4bab6218.
In particular the spanning-forest resistance bound (Theorem 50.1)
controls the positive counting function using the sum of retained
physical resistances. Here we transfer it to a genuine stochastic
process and prove matching lower rates without prescribing an
empirical deterministic block pattern.

On $\mathbb Z$ let $(c_j)_{j\in\mathbb Z}$ be iid random
conductances of the edges $\{j,j+1\}$, with
$0<c_j\le1$ almost surely, and assume for some $a,A>0$,
$0<s_0<1$ and $\gamma>0$,

$$
a s^\gamma\le \mathbb P(c_j<s)\le A s^\gamma
\qquad(0<s\le s_0).
$$

Increasing $A$ extends the upper bound to $0<s\le1$.
All vertex capacities are one. The actual continuous-time
random walk has rates $c_j$ from $j$ to $j+1$ and $c_{j-1}$
to $j-1$. Its nonnegative Laplacian acts by

$$
(Lf)(j)=c_j(f(j)-f(j+1))+c_{j-1}(f(j)-f(j-1)).
$$

For each environment it is a bounded selfadjoint positive
operator on $\ell^2(\mathbb Z)$, with norm at most four,
by the physical energy form and degree bound.
The associated Markov semigroup is $e^{-tL}$ and
$p_t^\omega(x,y)$ is its actual transition kernel.
For example, uniformization writes the walk as the
discrete Markov kernel $I-L/2$ driven by a rate-two
Poisson clock, with holding steps when the probabilities
of the two real moves sum to less than one.
This gives a nonexplosive process even on the degenerate
lower-conductance distribution.

Define the annealed return
$h(t)=\mathbb E[p_t^\omega(0,0)]$.

**Theorem 54.1.** For sufficiently large $t$, with positive
constants depending only on the conductance law through
the bounds stated above and on $\gamma$, the exact annealed
return has matching bounds

$$
c\,r_\gamma(t)\le h(t)\le C\,r_\gamma(t),
\qquad
r_\gamma(t)=
\begin{cases}
t^{-\gamma/(1+\gamma)},&0<\gamma<1,\\
\sqrt{\log(et)/t},&\gamma=1,\\
t^{-1/2},&\gamma>1.
\end{cases}
$$

The same asymptotic order holds for the thermodynamic
per-vertex positive heat trace in both physical Hodge
degrees on the finite induced interval paths. More
precisely for any fixed $t>0$ their expected normalized
positive Hodge heat traces tend to $h(t)$ as the number
of vertices tends to infinity.

Proof of the thermodynamic identification. On the finite
path $I_N=\{1,\ldots,N\}$ use the actual internal conductances
and no extra boundary edges (Neumann convention). Its
Laplacian $L_N$ is the degree-zero Hodge operator with
unit masses. For the uniformized random walk, couple the
same rate-two clocks and transition marks in the finite
and infinite versions until the path attempts to leave
$I_N$. Every vertex at integer distance at least $R$
from the boundary requires at least $R$ clock events
before the two versions can disagree. Thus their diagonal
transition probabilities differ by at most
$\mathbb P(\operatorname{Pois}(2t)\ge R)$ there, uniformly
in the environment. The boundary fraction is at most
$2R/N$. By stationarity of the infinite environment,

$$
\left|\frac1N\mathbb E\operatorname{Tr} e^{-tL_N}-h(t)\right|
\le 2R/N+\mathbb P(\operatorname{Pois}(2t)\ge R).
$$

First $N\to\infty$ at fixed $R,t$, then $R\to\infty$,
to obtain the equality. Every finite interval is connected
and has exactly one degree-zero zero mode. Its positive
heat trace is therefore the full trace minus one.
Degree-one positive trace is exactly the same by the
physical incidence identity, with no kernel contribution
on a path. Both normalized positive traces have the
claimed thermodynamic limit in expectation.

Proof of the upper rate. The finitary resistance bound
after a conductance cutoff, with masses one, gives

$$
\frac{N_{I_N}^+(\epsilon)}{N}
\le \frac{f_{I_N}(c)}N
+5\sqrt{\frac{8\epsilon}N
       \sum_{e:c_e\ge c}\frac1{c_e}} .
$$

The expected fragmentation term is at most
$A c^\gamma$, since it is at most the count of deleted
actual edges. For the second term use concavity of the
square root, so its expectation is at most the square
root evaluated at the expected truncated resistance.
The physical iid tail (the upper bound alone suffices)
gives

$$
\frac1N\mathbb E\sum_{e:c_e\ge c}\frac1{c_e}
\le 1+A\int_c^1 u^{\gamma-2}\,du .
$$

This is the same resistor layer-cake as in §51, now
averaged in the actual law. The cutoff choices of §51
give the three expected normalized positive count upper
rates uniformly in $N$. Integrating the counts against
$t e^{-t\epsilon}$ yields exactly the corresponding heat
upper rates, including the critical logarithm. Pass to
the thermodynamic limit established above.

Proof of the lower rate for $0<\gamma<1$. Put $r_j=1/c_j$.
The lower conductance tail yields
$\mathbb P(r_j>u)\ge a u^{-\gamma}$ for all large $u$.
Choose an integer $L$ large enough and partition a long
finite path into disjoint cell intervals of $3L+1$
vertices (using successive such intervals and discarding
the remainder). Within each cell, there are $3L$
actual internal edges. Its first and last groups of
exactly $L$ edges are two disjoint ramps, and the
middle group of $L$ edges is a plateau. Declare the
cell good if each ramp has actual total resistance
at least $L^{1/\gamma}$.

For a single ramp, the probability that one of its $L$
edges has resistance greater than $L^{1/\gamma}$ is
at least

$$
1-(1-a/L)^L\ge1-e^{-a}
$$

for sufficiently large $L$. The two ramps use disjoint
iid edge sets, so the good-cell probability is bounded
below by $\delta=(1-e^{-a})^2>0$, independently of $L$.

For every good cell form a real physical vertex function
which is zero at the cell's endpoints, is one on the
entire middle plateau, and interpolates linearly in
cumulative resistance on the two ramps. Its exact
physical energy is the sum of the reciprocals of the
two ramp resistances, at most $2L^{-1/\gamma}$.
Its squared counting-mass norm is at least $L$.
Therefore its quotient is at most
$\epsilon_L=2L^{-1-1/\gamma}$.

Extend each vector by zero outside its cell. Different
cells have disjoint nonzero supports, disjoint active
edge increments and zero at both cell endpoints, so
energy and mass forms have zero cross terms. The span
of the functions from all good cells is injective with
dimension equal to their number and every quotient at
most $\epsilon_L$. By min-max, the total number of
finite-interval eigenvalues at most $\epsilon_L$ is
at least this dimension. At most one is a zero mode.
After expectation, dividing by $N$ and letting
$N\to\infty$ gives

$$
\liminf_{N\to\infty}
\frac{\mathbb E N_{I_N}^+(\epsilon_L)}N
\ge\frac{\delta}{3L+1}.
$$

For any large $t$, choose
$L=\lceil t^{\gamma/(1+\gamma)}\rceil$ so
$t\epsilon_L\le2$. The actual finite positive heat trace
is at least $e^{-t\epsilon_L}$ times that count.
The thermodynamic identification then gives
$h(t)\ge e^{-2}\delta/(3L+1)\gtrsim
t^{-\gamma/(1+\gamma)}$.

Proof at $\gamma=1$. Again let $r_j=1/c_j$, and choose
a large integer $L$. For one ramp of $L$ iid edges use
the capped resistances $Y_j=\min(r_j,L)$.
The tail assumptions and elementary integration give
constants $c_1,C_1>0$, uniform for large $L$, such that

$$
\begin{aligned}
\mathbb E Y_j
&=\int_0^L\mathbb P(r_j>u)\,du\ge c_1\log L,\\
\mathbb E Y_j^2
&=\int_0^L2u\mathbb P(r_j>u)\,du\le C_1 L.
\end{aligned}
$$

The first integral uses the lower tail $a/u$ above
$1/s_0$. The second uses the upper $A/u$ there and
the trivial bound one below. By independence,
$\operatorname{Var}(\sum_{j=1}^L Y_j)\le C_1 L^2$,
whereas its expectation is at least $c_1 L\log L$.
Chebyshev's inequality shows that the actual ramp
resistance $\sum r_j\ge\sum Y_j$ is at least
$(c_1/2)L\log L$ with probability tending to one.
In particular the two disjoint ramp conditions hold
jointly with probability at least a positive fixed
$\delta$ for all sufficiently large $L$.

Use the same disjoint physical cells and exact
resistance-linear trial functions as before.
Their energy is at most $4/(c_1 L\log L)$, their
norm square is at least $L$, and min-max yields

$$
\liminf_{N\to\infty}
\frac{\mathbb E N_{I_N}^+(\epsilon_L)}N
\ge\frac{\delta}{3L+1},\qquad
\epsilon_L=\frac4{c_1 L^2\log L}.
$$

For every large $t$ take
$L=\lceil\sqrt{t/\log t}\rceil$.
Then $L^2\log L\ge c_2 t$ for a fixed $c_2>0$ and
all sufficiently large $t$, since
$\log L\sim\frac12\log t$.
Thus $t\epsilon_L$ stays bounded and the thermodynamic
heat bound gives $h(t)\gtrsim \sqrt{\log t/t}$.
This realizes the critical logarithm using actual iid
physical weights, not a deterministic substitute for the
random conductance distribution.

Proof for $\gamma>1$. The upper rate has already been
proved. For a lower bound every finite-interval physical
energy is at most that of the unit-weight path because
$c_j\le1$. The mass norm is unchanged. Hence every
ordered physical eigenvalue is at most the corresponding
unit-path eigenvalue by min-max, so the heat trace is
at least the unit-path trace. The sharp lower bound in
Theorem 42.1 (or the explicit path eigenvalues) gives in
the thermodynamic limit $h(t)\gtrsim t^{-1/2}$.
This uses no lower-tail estimate.

This theorem concerns the actual annealed stochastic
return and normalized expected thermodynamic Hodge heat
trace. It does not assert a pointwise quenched return
bound, a local limit theorem, or Brownian invariance for
$\gamma\le1$. The lower rates rely on actual independent
edge resistance events and the same physical path
incidence as the deterministic theorem. In particular
for the critical tail the logarithm is the concentration
scale of capped physical resistance sums on length-$L$
ramps.

## 55. Source and physical normalization audit

The author proof is ../hodge/random-chain.txt, SHA256 e50d3c1ecaf820fac631577eddfef0d1718bd5604c0ee254f26ea1b4ba477236.
The independent Pro broker task 2f0ea93b-23c5-42b8-99a3-ead0493f3883
returned observed gpt_6_pro, effort pro and terminal stop.
It verified the unit-mass variable-speed walk, Poissonization,
fixed-time volume trace, actual iid ramp lower, critical capped
resistance concentration and all matching time scales.
The review was conditional on the deterministic counting theorem
because its remote file retrieval was unavailable. The owner
read the exact published Theorem 50.1 and its cutoff inequality
at Theory ab20f90d4ef108b472aa33502a7eba8a4bab6218.
That inequality counts positive eigenvalues, includes the
exact fragmented zero multiplicity and uses retained edge
resistances with the physical mass cap. Its application here
to the induced path with cap one meets all its hypotheses.

The related random and deterministic conductance homogenization
literature in §53 is source context. Exhaustive literature priority
for this particular matching annealed rate remains unverified.
The theorem is about the actual variable-speed Markov process
with counting speed measure, with an expected thermodynamic
positive Hodge heat trace limit. The stronger quenched and
invariance-principle questions remain open in this proof.
Formal kernel verification is queued.

## 追加锚（本行以下为增补区）

## 56. Critical physical resistance coordinates and exact finite-volume heat

We retain the actual variable-speed walk on $\mathbb Z$, unit masses,
independent conductances $0<c_j\le1$, and the two positive Hodge spectra
from §§49–55. Strengthen the critical tail to the exact asymptotic

$$\mathbb P(c_j\le s)\sim A s,\qquad s\downarrow0,\qquad A>0.$$

Write $r_j=1/c_j$, $b_N=A N\log N$, and for the actual $N$-vertex path
write $z_i=b_N^{-1}\sum_{j<i}r_j$ for $1\le i\le N$. We use finite
Neumann boundary conditions (all vertices, internal edges only) and
Dirichlet boundary conditions (first and last vertices fixed to zero,
with the internal edges retained). The respective operators are
$L_N^{\mathrm N}$ and $L_N^{\mathrm D}$. For each $\theta>0$ and every
$\theta_N\to\theta$, define their scaled physical heat traces by

$$H_N^B(\theta_N)=\operatorname{Tr}\exp(-\theta_N A N^2\log N L_N^B),
\qquad B\in\{\mathrm N,\mathrm D\}.$$

**Theorem 56.1.** In probability and in $L^1$ over the environments,

$$
\begin{aligned}
H_N^{\mathrm N}(\theta_N)&\longrightarrow
        \sum_{k=0}^{\infty}e^{-\theta\pi^2 k^2},\\
H_N^{\mathrm D}(\theta_N)&\longrightarrow
        \sum_{k=1}^{\infty}e^{-\theta\pi^2 k^2}.
\end{aligned}
\tag{56.1}
$$

The positive degree-zero Neumann trace removes exactly the $k=0$ term.
The physical degree-one Hodge trace equals that positive trace by the
weighted incidence correspondence of §§41–55.

Proof of the resistance law. Set $T=N\log N$ and replace $r_j$ by
$r_j\wedge T$. The probability that any edge of the path changes is
$O(1/\log N)$ by the exact tail. The truncated variable has mean
$\sim A\log N$ and second moment $O(T)$ by integrating the tail.
Kolmogorov's maximal inequality gives, for each fixed $\delta>0$,

$$\mathbb P\left(\max_{i\le N}\left|
\sum_{j<i}(r_j\wedge T-\mathbb E(r_j\wedge T))\right|>\delta b_N\right)
\le \frac{C}{\delta^2\log N}.$$

It follows that $\max_{1\le i\le N}|z_i-(i-1)/N|\to0$ in probability.
In particular the length $\ell_N=z_N$ tends to one.

Proof of fixed eigenvalue convergence. For any deterministic sequence
of meshes satisfying this convergence, set $x_i=z_i/\ell_N$ and represent
vertex values $f_i$ by their continuous piecewise affine interpolant
$g(x_i)=f_i$. The normalized mass and energy are exactly

$$\frac1N\sum_i|f_i|^2=\int|g|^2\,d\mu_N,\qquad
b_N\sum_{i<N}c_i|f_{i+1}-f_i|^2
=\ell_N^{-1}\int_0^1|g'|^2\,dx,
\qquad \mu_N=\frac1N\sum_i\delta_{x_i}.$$

The empirical measure tends weakly to Lebesgue measure and the mesh
size tends to zero. The ratio of these forms scales the actual path
eigenvalues by $Nb_N=A N^2\log N$. In the Dirichlet case the
interpolant vanishes at both endpoints.

For a fixed index, interpolate the span of the first continuum cosine
or sine eigenfunctions. The mass and energy Gram matrices converge.
The slopes are averages of continuous derivatives over intervals with
mesh size tending to zero. Min-max gives the upper eigenvalue bound.
For the lower bound, take empirical-mass orthonormal eigenfunctions for
the first finitely many indices. Their energies are bounded by the
upper bound just proved. Some node of each interpolant has absolute
value at most one. Cauchy–Schwarz controls its oscillation and yields a
uniform $H^1$ bound. On a subsequence the interpolants converge uniformly
and their derivatives converge weakly in $L^2$. Weak convergence of
$\mu_N$ and uniform convergence preserve their mass Gram matrix, so the
limiting functions are orthonormal. Dirichlet endpoints are preserved.
For every linear combination, weak lower semicontinuity of the energy
bounds its limiting Rayleigh quotient by the subsequential limiting
largest finite eigenvalue in the selected space. Continuum min-max
proves the lower bound. Thus the ordered eigenvalues converge to
$\pi^2k^2$ for $k\ge0$ in Neumann and $k\ge1$ in Dirichlet. The
subsequence characterization of convergence in probability proves the
same statement for the original random meshes.

Proof of uniform spectral-tail control. Put $B_N=\#\{j<N:r_j>T\}$ and
$U_N=\sum_{j<N}r_j\mathbf 1_{r_j\le T}$. The physical cutoff estimate
of Theorem 50.1 at threshold $x/(Nb_N)$ and conductance cutoff $1/T$
gives the full scaled Neumann counting function

$$n_N(x)\le 1+B_N+5\sqrt{8x U_N/b_N}.\tag{56.2}$$

For clarity, deleting the $B_N$ flagged edges makes exactly $B_N+1$
components, including isolated vertices. By min-max the original full
count is at most the fragmented full count. Lemma 49.1 gives positive
count at most $5\sqrt{M_I R_I x/(Nb_N)}$ in each retained component
$I$. Summing by Cauchy–Schwarz, using $\sum M_I=N$ and
$\sum R_I=U_N$, proves even the bound with $5$ in place of $5\sqrt8$.
Thus the precise physical positive-count and zero-mode conventions
of Theorem 50.1 give (56.2) on every environment.
Dirichlet counts obey the same bound by subspace min-max. Here $B_N$
is binomial with mean $O(1/\log N)$ and bounded second moment, and
$\mathbb EU_N/b_N$ is bounded by the truncated-tail integral. Thus
$\|n_N(x)\|_{L^2}\le C(1+\sqrt x)$ uniformly in $N$. Integrating the
count against $\theta_N e^{-\theta_N x}$ gives a uniform $L^2$ bound
for the heat traces. The contribution from scaled eigenvalues larger
than $M$ has expectation at most

$$C\int_M^\infty\theta_N e^{-\theta_N x}(1+\sqrt x)\,dx,$$

uniformly tending to zero as $M\to\infty$ for $\theta_N$ in a compact
positive interval. With a continuous spectral cutoff supported in
$[0,M+1]$, choose a fixed index whose limiting eigenvalue exceeds
$M+1$. With probability tending to one that and all higher indices
contribute zero. Fixed eigenvalue convergence proves convergence in
probability of the cutoff trace, and the $L^2$ bound implies $L^1$
convergence. Removing the cutoff by the uniform expected tail bound
proves (56.1).

## 57. Exact infinite-chain critical annealed coefficient

**Theorem 57.1.** Under the hypotheses of Theorem 56.1 the actual
annealed return of §54 satisfies

$$h(t)=\mathbb E p_t^\omega(0,0)
\sim \sqrt{\frac{A}{8\pi}}\sqrt{\frac{\log t}{t}}.\tag{57.1}$$

Proof. At each fixed $t,N$, partition the path of $KN$ vertices into
$K$ consecutive blocks of $N$ vertices. Deleting inter-block edges
reduces the positive quadratic form and supplies the Neumann trace
upper bound by min-max. For the opposite bound restrict to the
subspace on which first and last vertices of every block vanish.
Then the inter-block edge contributions vanish, and the restricted
form is the direct sum of the actual Dirichlet block forms. Ordered
subspace min-max bounds its trace from above by the full path trace.
For the full path trace, §54 uses the very same internal-edge
Neumann operator. At a vertex at distance at least $R$ from its
boundary, the rate-two Poisson coupling to the stationary infinite
walk bounds the difference of diagonal probabilities by
$\mathbb P(\operatorname{Pois}(2t)\ge R)$. The fraction of remaining
vertices is at most $2R/(KN)$. Stationarity, followed by $K\to\infty$
at fixed $t,N,R$ and then $R\to\infty$, identifies the expected
full trace per vertex with $h(t)$. Taking expectations in the
finite-block min-max bounds therefore gives

$$\frac1N\mathbb E\operatorname{Tr}e^{-tL_N^{\mathrm D}}
\le h(t)\le
\frac1N\mathbb E\operatorname{Tr}e^{-tL_N^{\mathrm N}}.\tag{57.2}$$

In particular the Neumann zero mode belongs to the right bound.
Choose $N=\lfloor M\sqrt{2t/(A\log t)}\rfloor$ for a fixed $M>0$.
Then $A N^2\log N/t\to M^2$ and
$\sqrt{t/\log t}/N\to\sqrt{A/2}/M$. Apply Theorem 56.1 to (57.2).
The lower and upper limits of $\sqrt{t/\log t}\,h(t)$ are bounded,
respectively, by

$$\frac{\sqrt{A/2}}{M}\sum_{k\ge1}e^{-\pi^2 k^2/M^2},\qquad
\frac{\sqrt{A/2}}{M}\sum_{k\ge0}e^{-\pi^2 k^2/M^2}.$$

As $M\to\infty$ both Riemann sums tend to
$\sqrt{A/2}\int_0^\infty e^{-\pi^2 x^2}\,dx=\sqrt{A/(8\pi)}$.
This proves (57.1), with the normalizations, full boundary traces and
order of limits preserved. The annealed return coefficient follows
from global trace bracketing and stationarity. A quenched pointwise
local-limit theorem remains a separate question.

## 58. Finite-mean companion and prior spectral theory

For finite mean resistance $\mu=\mathbb E r_j$, including the tail
exponents $\gamma>1$ of §54, the same variational proof uses
$b_N=N\mu$. The strong law gives cumulative resistance convergence to
the uniform coordinate almost surely. At cutoff $r_j>N$ the count
$B_N$ has bounded first and second moments by independence and
$N\mathbb P(r>N)\le\mathbb E r$, and
$\mathbb E U_N/b_N\le1$. The same expected trace limits therefore
hold at times $\theta_N\mu N^2$. Choosing
$N=\lfloor M\sqrt{t/\mu}\rfloor$ in (57.2) yields

$$h(t)\sim \frac{\sqrt\mu}{2\sqrt{\pi t}}.$$

The critical and finite-mean laws distinguish the exact weak-edge
tail coefficient from the mean physical resistance.

A. Faggionato, *Spectral analysis of 1D nearest-neighbor random walks
and applications to subdiffusive trap and barrier models*, Electronic
Journal of Probability 17 (2012), DOI 10.1214/ejp.v17-1831,
arXiv:0905.2900v3, Theorem 2.1 proves the fixed Dirichlet eigenvalue
continuity under weak convergence of physical resistance-coordinate
measures. Theorem 2.5 treats stable barrier models with exponent in
$(0,1)$; Proposition 2.6 gives finite-mean diffusive fixed eigenvalues.
These exact source statements were read in the current pinned v3
PDF. The present proofs use elementary variational continuity on the
actual interpolants, the physical Hodge cutoff of Theorem 50.1 for
expectation-level full-spectrum control, and (57.2) to obtain the
infinite-volume annealed constant. Exhaustive literature priority for
the critical coefficient is unverified. The author proof and both
source premises were checked against the exact published §§49–54.
Independent Pro task 01cd1495-95b5-428c-8f64-3b51536ba1a2 finished at observed
model gpt_6_pro, effort pro and terminal stop. It verified the
critical weak law, exact scaling, variational convergence, uniform
expected heat tails, both physical block bounds and the final two-stage
limit, conditional only on the physical count and precise trace
identity. The explicit fragmentation and stationary trace arguments
above discharge those premises. The formal kernel target is recorded
separately.

## 追加锚（本行以下为增补区）

## 59. Stable resistance coordinates and expected physical heat traces

Retain the actual iid walk and boundary conditions of §§54–57. Suppose
now that $\mathbb P(r_j>u)\sim Au^{-\gamma}$ with $A>0$ and
$0<\gamma<1$. Set $a_N=(AN)^{1/\gamma}$. Let $S$ be the subordinator
with intensity $dx\,\gamma v^{-1-\gamma}dv$, equivalently

$$\mathbb E\exp(-z S(x))=\exp[-x\Gamma(1-\gamma)z^\gamma].$$

On $[0,1]$ set $S_N(x)=a_N^{-1}\sum_{j=1}^{\min(\lfloor Nx\rfloor,N-1)}r_j$.
For any $0<v<w<\infty$, the probability for a single mark $r_j/a_N$
to belong to $(v,w]$, multiplied by $N$, tends to $v^{-\gamma}-w^{-\gamma}$.
On finitely many disjoint rectangles in time and mark coordinates the
independent edge probabilities thus give convergence of the joint
generating functions to independent Poisson generating functions. The
largest individual cell probability tends to zero and the missing
edge at time one makes a vanishing contribution. For any fixed lower
mark cutoff $\varepsilon>0$, the count above it has bounded mean and
the probability of a mark exceeding $K$ is at most $C K^{-\gamma}$.
This gives tight finite point processes above $\varepsilon$ and hence
Poisson point process convergence there. The limit has distinct
interior jump times almost surely. The cumulative sum of the marked
points is continuous in the Skorokhod $J_1$ topology at these finite
configurations, by linearly matching jump times between adjacent jumps.
The expected uniform difference caused by discarded small jumps is at
most

$$\frac{N}{a_N}\,\mathbb E[r\mathbf 1_{r\le\varepsilon a_N}]
\le C\varepsilon^{1-\gamma}$$

for sufficiently large $N$, by the tail integral. The limiting Poisson
process has the same bound on the sum of small marks. Markov's
inequality and then $\varepsilon\downarrow0$ give $S_N\Rightarrow S$
in $J_1$. The claimed Laplace exponent follows by integrating
$\gamma (1-e^{-zv})v^{-1-\gamma}$.

Put $\ell=S(1)$ and $\nu=S_\# dx$. Almost surely $0<\ell<\infty$,
$S$ has no fixed-time jumps, and it is strictly increasing. Indeed each
nonempty rational time interval has infinitely many positive jumps by
the infinite intensity near zero. Thus $\nu$ is nonatomic, with
infinite closed support containing $0$ and $\ell$.

Use the following string definition on $L^2(\nu)$. Its form domain is
the image of $H^1([0,\ell])$ for Neumann, and of $H_0^1([0,\ell])$
for Dirichlet. Assign each mass-equivalence class the energy

$$\inf\left\{\int_0^\ell |g'|^2 : g\text{ is an admissible representative}\right\}.$$

A continuous representative's values are determined on the support
of $\nu$. The minimizing extension is affine on each complementary
interval, by Cauchy–Schwarz on that interval. It belongs to the same
$H^1$ domain, since replacing a representative by these affine
segments reduces energy. For infinitely many gaps this follows by
uniform and weak $H^1$ compactness of the extensions on finite sets
of gaps. The endpoint conditions are preserved. This makes the
minimum unique. The mass and energy bound controls the $H^1$ norm
of the minimizing representative, by choosing a point of the support
with squared value at most the mass norm squared and bounding
oscillation by Cauchy–Schwarz. The form is closed by the same uniform
compactness and lower semicontinuity argument, and its image in
$L^2(\nu)$ is dense, using continuous approximations and the absence
of endpoint atoms for Dirichlet. Compactness gives the ordered discrete
variational spectrum $\lambda_k^B(S)$. Constants give the single
Neumann zero mode. The Dirichlet first mode is strictly positive by
the endpoint Poincaré bound and finite $\ell$.

**Theorem 59.1.** For every $\theta_N\to\theta>0$, the true finite heat
traces have the convergence in law and in expectation

$$\operatorname{Tr}\exp(-\theta_N N a_N L_N^B)
\ \Rightarrow\ H^B(\theta,S)=\sum_k e^{-\theta\lambda_k^B(S)},
\qquad B\in\{\mathrm N,\mathrm D\}.\tag{59.1}$$

The Neumann sum includes its single zero. Subtracting that term gives
the limit for both actual positive Hodge degrees.

Proof of the spectral limit. On a Skorokhod representation of the
resistance-process convergence let $\ell_N=S_N(1)$, so $\ell_N\to\ell$.
The physical resistance mesh is
$x_i=S_N((i-1)/N)/\ell_N$ for $1\le i\le N$. The empirical probability
measure on these $N$ nodes is exactly the pushforward of Lebesgue by
$S_N/\ell_N$, ignoring the single time endpoint. Convergence holds
pointwise for almost every time, since $J_1$ convergence implies it at
every continuity time of $S$. Hence the node measures converge weakly
to $(S/\ell)_\#dx$ by bounded convergence. As in Theorem 56.1, the
energy quotient for the rescaled finite eigenvalues is exactly
$\ell_N^{-1}\int_0^1|g'|^2/\int |g|^2d\mu_N$ on the piecewise affine
interpolants. The corresponding limiting energy on $[0,1]$ has
factor $\ell^{-1}$ and the limiting mass is $(S/\ell)_\#dx$.

For the upper eigenvalue bound sample at the nodes a fixed
eigenfunction subspace of the limiting problem and interpolate.
Its mass Gram matrix converges by weak measure convergence. For every
$f$ in that subspace, interval Cauchy–Schwarz applied to its nodal
increments bounds the interpolant's energy by $\int_0^1|f'|^2$.
This holds as a quadratic-form bound on the whole trial subspace,
including all linear combinations. The length converges, so min-max
gives the upper bound without requiring a vanishing maximal mesh gap.
For the lower bound, choose empirical-mass orthonormal eigenfunctions
spanning the first finitely many indices. The upper bounds give a
uniform $H^1$ bound on their interpolants as in §56. A subsequence
converges uniformly with weakly converging derivatives. The limiting
functions are mass orthonormal and satisfy any Dirichlet conditions.
For their linear combinations the quotient form is at most the
energy of the limit representative, which is bounded by weak lower
semicontinuity. The limiting min-max principle gives the lower bound.
All fixed indices thus converge on this representation and in law for
the actual walk.

Proof of trace convergence. Use the physical edge cutoff $r>a_N$,
with $B_N$ the number removed and $U_N$ the sum of the retained
resistances. The binomial moment identity yields
$\sup_N\mathbb E B_N^2<\infty$ because $N\mathbb P(r>a_N)=O(1)$.
The tail integral gives $\sup_N\mathbb E U_N/a_N<\infty$ and
$\mathbb E[r^2\mathbf 1_{r\le a_N}]=O(a_N^{2-\gamma})$. Independence
therefore also gives

$$\mathbb E(U_N/a_N)^2
\le \frac{N\mathbb E[r^2\mathbf 1_{r\le a_N}]}{a_N^2}
  +\left(\frac{N\mathbb E[r\mathbf 1_{r\le a_N}]}{a_N}\right)^2=O(1).$$

The full physical count at scaled energy $x$ is at most
$1+B_N+5\sqrt{8xU_N/a_N}$ by the proven fragmentation inequality
in §56, with $b_N$ replaced by $a_N$. Dirichlet counts obey the same
bound by restriction. Thus its $L^2$ norm is $O(1+\sqrt x)$, uniformly
in $N$. Heat-trace $L^2$ bounds and expected tails follow by integration
against $\theta_N e^{-\theta_N x}$ as in (56.2). To pass to the limit,
first retain the first $K$ eigenvalues with a continuous spectral
cutoff supported in $[0,M+1]$. Their contributions converge on the
Skorokhod representation. The probability that a finite count below
$M+1$ exceeds $K$ is uniformly $O((1+\sqrt{M+1})/K)$. The limiting
count is finite almost surely by the compact form realization. The
finite cutoff trace therefore converges in probability to the limiting
cutoff trace on that representation, first letting $K\to\infty$.
The uniform $L^2$ bound yields convergence in expectation. Fatou
applied first to each finite partial sum of the heat contribution from
scaled eigenvalues strictly above $M$ bounds the expected limiting
spectral tail by the corresponding uniform finite tail bound. Letting
$M\to\infty$ proves convergence in probability on the representation
and convergence of expectations, proving (59.1).

## 60. Subcritical expected return with a universal stable-string constant

**Theorem 60.1.** Under the hypotheses of §59,

$$h(t)\sim C_\gamma A^{1/(1+\gamma)}t^{-\gamma/(1+\gamma)},\qquad
0<C_\gamma<\infty.\tag{60.1}$$

With the preceding fixed stable intensity and $\theta_M=M^{-1-1/\gamma}$,
the coefficient has two approximants with deterministic error

$$
\frac1M\mathbb E H^{\mathrm D}(\theta_M,S)
\le C_\gamma\le
\frac1M\mathbb E H^{\mathrm N}(\theta_M,S),\qquad
\frac1M\mathbb E[H^{\mathrm N}-H^{\mathrm D}](\theta_M,S)\le \frac2M.\tag{60.2}
$$

Proof. At all finite $N$, the Dirichlet subspace has codimension two.
Ordered min-max interlacing for the actual finite operators gives
$0\le\operatorname{Tr}e^{-tL_N^{\mathrm N}}-
\operatorname{Tr}e^{-tL_N^{\mathrm D}}\le2$ for every $t>0$.
Pass to expectation limits by (59.1). Set
$n(t)=A^{-1/(1+\gamma)}t^{\gamma/(1+\gamma)}$ and use
$N=\lfloor M n(t)\rfloor$ at each fixed $M>0$ in (57.2).
Since $t/(N a_N)\to\theta_M$, the liminf and limsup of $n(t)h(t)$
are bounded on the two sides by the expressions in (60.2).
At $M=1$ these bounds are strictly positive below and finite above,
because the Dirichlet limiting trace is positive almost surely and
the Neumann trace is integrable by (59.1). The distance between the
bounds is at most $2/M$ for every $M$. Let $M\to\infty$ to obtain a
single coefficient and the finite-$M$ bounds. The stable intensity
contains no parameter from the resistance law beyond $\gamma$.
The factor $A^{1/(1+\gamma)}$ in (60.1) is entirely from $n(t)$.

## 61. Provenance and scope of the stable extension

Faggionato, arXiv:0905.2900v3, Theorems 2.1 and 2.5, establishes the
general fixed-index Dirichlet spectral continuity and its subcritical
random-barrier specialization. In §59 the limiting mass is the
pushforward of uniform physical mass by the stable resistance
coordinate, equivalently the inverse-subordinator string measure
in that work, with the explicit Laplace-intensity convention above.
Theorem 59.1 supplies both boundary conditions and expectation-level
full heat trace control. Theorem 60.1 transfers the latter to the
actual stationary infinite walk and identifies the exact annealed
coefficient with error-bounded finite-block approximants. No elementary
closed form for $C_\gamma$ is asserted. Literature priority for the
annealed coefficient is unverified. The independent Pro audit
15b1f453-5755-4766-b9f1-264bb1876d66 returned observed gpt_6_pro, effort pro and terminal stop.
The form is defined by its minimizing extension, the retained variance
is bounded explicitly, and the endpoint and trace passages above
incorporate the audit refinements. The deterministic cutoff and exact
stationary trace identity are the same verified inputs as in §§56–57.

## 追加锚（本行以下为增补区）
## 62. Exact Hodge counting with two omitted coordinates

Fix $k\ge2$ labelled hidden vertices of mass $m>0$, one port of
mass $m_0>0$, a common attachment conductance $a>0$, a positive
port ground, and a common hidden ground $g\ge0$. The hidden
graph is a matching $F$ with known conductance $c>0$ on every
present edge. Its unknown size is in $\{0,\ldots,n\}$, where
$n=\lfloor k/2\rfloor$. The stiffness is positive definite:
a zero of its energy must vanish first at the grounded port and
then at every attached vertex. The graph without reservoirs
is connected with $k+1$ vertices and $k+|F|$ edges, so its degree-one
Hodge kernel has dimension $|F|$. Positive mass and conductance
scalings in the incidence matrix preserve its rank.

Let $\lambda=(a+g)/m$, $\beta=2c/m$ and put
$D(t)=e^{-\lambda t}(1-e^{-\beta t})/(2m)$.
The port and hidden constant subspace is independent of the
matching by §22. On its orthogonal complement the normalized
stiffness is $\lambda I+(c/m)\sum_{\{i,j\}\in F}d_{ij}d_{ij}^\ast$
with $d_{ij}=e_i-e_j$. These difference vectors are mutually
orthogonal with squared norm two. Including the physical
mass factors, the full heat matrix therefore satisfies

$$
H_F(t)-H_\varnothing(t)=-D(t)\sum_{\{i,j\}\in F}d_{ij}d_{ij}^\ast .
\tag{62.1}
$$

For a selected set of coordinates one positive heat age reveals
its active vertices and its internal matching edges through the
diagonal and off-diagonal differences. These data also determine
the full selected heat and resolvent matrices, since the latter
replace $D(t)$ by its positive Laplace transform.

Let $w_r=k!/((k-2r)!\,2^r r!)$ and $T_k=\sum_{r=0}^n w_r$,
with $T_0=T_1=1$. These count size-$r$ and all labelled
matchings, respectively.

**Theorem 62.1 (Exact adaptive minimax Betti-count error).**
With at most $k-2$ distinct hidden coordinate sensors the
minimum worst-case probability of reporting the wrong Hodge
count is $R_k=T_{k-2}/T_k$. The hidden matching is fixed before
the private seed. The lower bound permits adaptive sensors and
all exact heat and resolvent data on selected coordinates.
Uniform omission of one unordered pair, one heat age, and the
decoder below attain the same error on every matching.

**Proof.** Use the uniform prior on all $T_k$ matchings,
independent of each private seed. Fix the seed and pad early
stops to $k-2$ queries. Conditional on any previous signature,
compatible matchings are exchangeable on unused labels. After
relabeling the next chosen vertex by its query position, the
conditional law of its active indicator and any connection to
a previous vertex is the same for every choice. Induction gives
the same signature law for adaptive and fixed-order revelation.
All exact data are functions of the signature by (62.1).
With a fixed measured set, an active measured vertex whose
partner remains unqueried precludes an edge between the two
omitted vertices. Otherwise each matching on the measured set
has exactly two completions, given by isolated omitted vertices
or an extra edge. Those completions have equal prior weight
and different counts, giving optimal prior risk $T_{k-2}/T_k$.

For attainment put $C=\binom{k}{2}$, $A_r=\binom{k-2r}{2}$ and
$z=C R_k$. When a measured active vertex has an unqueried partner,
the exact count is the number of measured internal edges plus
the number of such vertices. Otherwise, with $j$ internal edges,
return $j+1$ with probability

$$
q_j=\frac{\sum_{r=0}^{j}w_r(z-r)}{w_j A_j},
\qquad 0\le j<n .
$$

The formulas $\sum_r r w_r=C T_{k-2}$ and
$w_r A_r=(r+1)w_{r+1}$ show that $z$ is the weighted mean
of both $r$ and $A_r$. Every lower prefix has mean of $r$
at most $z$ and mean of $A_r$ at least $z$. Its numerator
therefore lies between zero and
$\sum_{r\le j}w_r(A_r-r)=w_j A_j$. For a fixed matching
of size $r$, the omitted pair is two isolated vertices with
probability $A_r/C$ or an edge with probability $r/C$.
The error is $[A_r q_r+r(1-q_{r-1})]/C$, with boundary zero
terms omitted. Consecutive prefix sums and
$w_{r-1}A_{r-1}=r w_r$ give numerator $z-r+r=z$.
The full prefix sum is zero, giving the same formula at $r=n$.
Thus every fixed matching attains the prior lower bound. $\square$

**Corollary 62.2 (Two adjacent Hodge counts).**
Under the promise $|F|\in\{r,r+1\}$ with $0\le r<n$, the
same experiment has exact minimax error $AB/(A+B)$, where
$A=\binom{k-2r}{2}/\binom{k}{2}$ and $B=(r+1)/\binom{k}{2}$.

**Proof.** Under the uniform prior within each size, the
overlapping signature is an internal matching of size $r$
without cross endpoints. It occurs with probabilities $A,B$,
respectively. Its conditional law is the uniform $r$-matching
on the measured labels under both sizes. Exchangeability gives
the same result for adaptive selection. If the decoder reports
$r+1$ with average probability $u$ there, the two errors are
at least $Au$ and $B(1-u)$. Uniform omission and
$u=B/(A+B)$ give equality for every matching at each size.
The case $r=0$ recovers §22. $\square$

## 63. The exact bounded-error transition and its physical scale

**Theorem 63.1 (Sharp entrywise heat noise threshold).**
Allow entrywise absolute errors bounded by $\delta$ in the
physical heat matrix at a known age $t>0$. For each input the
errors are fixed on the full labelled matrix before the seed.
With $k-2$ coordinate sensors the exact minimax risk is $R_k$
for $\delta<D(t)/2$ and $n/(n+1)$ for $\delta\ge D(t)/2$.
If the experiment may use all heat ages with the same uniform
error budget, replace $D(t)$ by

$$
D_*=\frac{\beta}{2m(\lambda+\beta)}
     \left(\frac{\lambda}{\lambda+\beta}\right)^{\lambda/\beta},
\qquad t_*=\frac{\log(1+\beta/\lambda)}{\beta}.
$$

The age $t_*$ alone attains that result.

**Proof.** Below half the gap, thresholding the subtracted
diagonals at $-D(t)/2$ and off-diagonals at $D(t)/2$ recovers
the exact signature. Zero error is permitted, so Theorem 62.1
gives the matching lower bound. At or above half the gap,
start from the empty heat matrix, subtract $D(t)/2$ on the
hidden diagonal and add $D(t)/2$ on the hidden off-diagonal.
Equation (62.1) places this one matrix within the budget of
every input, including the complete port data. This is a
seed-independent error construction for each matching. All
$n+1$ counts give the same transcript. Some count must be
reported with probability at most $1/(n+1)$ and uniform
guessing achieves that value at every count. Differentiation
gives $e^{-\beta t_*}=\lambda/(\lambda+\beta)$ and the unique
maximum $D(t_*)=D_*$. The same common reported curve at every
age has uniform error at most $D_*/2$. Below this budget one
can use $t_*$ and use the noiseless enlarged experiment for the
lower bound. $\square$

**Corollary 63.2 (Uniform heat near-collision at positive conductance).**
With $m,m_0,c,g$ and the port ground fixed, let $a\to\infty$.
All conductances on present graph edges are at least $c$ once
$a\ge c$, while $D_*\sim c/[e\,m(a+g)]$. The full labelled
heat curves then approach each other uniformly in entrywise
distance even though the Hodge counts range from $0$ to $n$.
At any fixed positive absolute noise budget, the eventual
risk is $n/(n+1)$ even with all labelled coordinates and ages.

**Proof.** In the maximum formula,
$(1+\beta/\lambda)^{-\lambda/\beta}\to e^{-1}$. Equation
(62.1) bounds every pairwise entry difference by $D_*$.
The midpoint curve from Theorem 63.1 uses the entire labelled
matrix and gives the stated risk bound with every sensor. $\square$

The matching-count proofs extend the physical family of §22.
Independent Codex CLI replay covers each individual matching
and omitted pair through $k=9$, exact decoder probabilities
through $k=100$, and rational physical fixtures.

## 追加锚（本行以下为增补区）
