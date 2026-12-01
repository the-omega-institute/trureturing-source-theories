# Sharp sensor and frequency counts for Betti recovery on metric graphs

## Abstract

For a connected positive-capacity metric graph with $k\ge 6$ labelled hidden vertices, identical port attachments, and fixed known hidden weighted degree $d>0$, the sharp number of fixed supplementary sensors for recovering the physical first Betti number is $k-2$. At that sensor count, any two distinct positive Laplace frequencies determine the hidden adjacency up to swapping the two unsensed labels. For each single prescribed frequency there is a pair with the same measured matrix and Betti numbers differing by two. A separate pair for each set of $k-3$ fixed sensors agrees at all frequencies and all heat ages, with a Betti difference of three. Relabelling this second pair gives the same sharp sensor count for adaptive deterministic and randomized zero-error protocols with a worst-case sensor budget.

## 1. Physical family and measurements

Fix a nonempty finite set of external ports, their metric graph and vertex parameters, and a set of $k$ labelled hidden vertices. Each hidden vertex is joined to each port by an attachment edge. For a given port its attachments are identical across hidden labels. All physical edges are intervals of length one with positive conductivity and positive heat-capacity density. The external data and attachments are known and make the whole graph connected. The hidden vertices have common known heat capacity $m>0$ and common known ground conductance $g\ge 0$. The external vertex capacities are positive and their ground conductances are nonnegative.

The unknown graph on the hidden labels is a simple weighted graph with symmetric adjacency $A$, $A_{ii}=0$, $A_{ij}\ge 0$, and $A\mathbf 1=d\mathbf 1$, where $d>0$ is fixed and known and $\mathbf 1$ denotes the hidden all-ones vector. For each $A_{ij}>0$ there is one physical hidden edge of conductivity $A_{ij}$ and heat-capacity density $\nu A_{ij}$, for a common known $\nu>0$. The value $A_{ij}=0$ represents an absent edge. The sum of hidden edge conductivities is $kd/2$. The total distributed heat capacity on the unit hidden edges is $\nu kd/2$. The vertex capacities and the external and attachment contributions to the total heat capacity are common. Ground conductances are reservoir terms in the heat operator. The connected physical graph has first Betti number $\beta_1=E-V+1$, where $E$ counts present edges and $V$ counts vertices.

A supplementary sensor is a named hidden vertex at which current can be injected and temperature read. For a chosen hidden set $S$, the data are the full matrix on the ports and $S$, with every measured vertex available for both input and output. The time data are the heat impulse matrices at all positive ages. The frequency data are the corresponding Laplace response matrices at the specified positive frequencies. An adaptive query reveals these full matrices on the ports and the labels chosen so far, over all positive ages or all positive Laplace frequencies. Its budget counts distinct hidden labels in the worst case.

### Theorem 1.1. Sharp sensor and frequency counts for physical Betti recovery

For every $k\ge 6$, $d>0$, and common calibration in this section, the following statements hold.

1. Every fixed set of $k-2$ hidden sensors determines $\beta_1$ from the complete time or frequency data. For each fixed set of at most $k-3$ sensors there are two graphs with different $\beta_1$ and identical complete data.
2. At every fixed set of exactly $k-2$ hidden sensors, any two distinct positive frequencies determine $\beta_1$. For every such set and every single prescribed positive frequency there are two graphs with different $\beta_1$ and identical data at that frequency.
3. With the complete-data adaptive queries defined above, the sharp worst-case number of distinct hidden sensors is $k-2$, for deterministic exact and randomized probability-one exact recovery. For any randomized protocol with budget at most $k-3$, there is a fixed physical input on which its error probability is at least $1/(2\binom{k}{3})$.

The physical reduction is proved in §2. Lemmas 3.1 and 4.1 give the fixed sensor count. Lemmas 3.1 and 5.1 give the frequency count at that sensor count. Lemma 6.1 proves the adaptive assertion.

## 2. From the heat equation to the measured compression

### Lemma 2.1. Physical response and hidden resolvent compression

In the family of §1, at every $s>0$ the Laplace response on the measured coordinates is a principal submatrix of the inverse of the positive definite vertex current matrix $M(s)$ obtained by exact edge flux assembly. Its hidden block is $a(s)I-b(s)A$ with the calibrated coefficients below. The measured sensor block determines the resolvent compression in (1), and $z(s)=a(s)/b(s)>d$ is strictly increasing with limit $+\infty$. Equality of the measured response at all $s>0$ is equivalent to equality at all positive heat ages.

For an edge $e$ write $c_e$ for its conductivity and $\rho_e$ for its heat-capacity density. Write $m_v$ and $g_v$ for the vertex capacity and ground conductance. The heat Hilbert space is the direct sum of $L^2((0,1),\rho_e\,dx)$ over the edges and the vertex space with inner product weighted by $m_v$. Use the nonnegative quadratic form

$$
q(u)=\sum_e c_e\int_0^1 |u_e'(x)|^2\,dx+\sum_v g_v|u_v|^2
$$

on edge $H^1$ functions with endpoint traces equal to the corresponding vertex values. Smooth interior approximations and boundary bumps of arbitrarily small $L^2$ norm allow approximation of arbitrary edge and vertex data, so this domain is dense. The form norm controls each edge $H^1$ norm and the weighted vertex norm. The continuity of the trace maps makes the matching conditions closed in that norm.

The associated nonnegative self-adjoint operator $L$ generates the heat semigroup $\exp(-tL)$. A unit current at vertex $v$ is represented by $f_v=e_v/m_v$ in the vertex summand, where $e_v$ is a coordinate unit vector. Pairing with $f_v$ gives the vertex temperature. Thus the impulse entry $\langle f_i,\exp(-tL)f_j\rangle$ is bounded and continuous in $t$, and its Laplace transform is $\langle f_i,(sI+L)^{-1}f_j\rangle$. Equality of these transforms at all $s>0$ gives equality at every positive age by uniqueness of the Laplace transform and continuity.

At $s>0$ the edge equation for a vertex current input is $c_e u_e''=s\rho_e u_e$. Put $\theta_e=\sqrt{s\rho_e/c_e}$. For endpoint values $x$ and $y$ the solution at $r\in[0,1]$ is

$$
\frac{x\sinh(\theta_e(1-r))+y\sinh(\theta_e r)}{\sinh\theta_e}.
$$

Minus the slopes into the interval times $c_e$ give the endpoint flux matrix

$$
c_e\theta_e
\begin{pmatrix}
\coth\theta_e & -\operatorname{csch}\theta_e\\
-\operatorname{csch}\theta_e & \coth\theta_e
\end{pmatrix}.
$$

Assemble these matrices at their incident vertices and add the vertex diagonal $g_v+sm_v$ to obtain the full vertex current matrix $M(s)$. Each edge contribution is positive definite on its two endpoints and the vertex diagonal is positive, so $M(s)$ is positive definite. The resolvent form equation tested against continuous vertex traces is exactly $M(s)$ times the vertex temperatures equal to the applied vertex currents. Thus $M(s)^{-1}$ maps vertex currents to vertex temperatures in ordinary vertex coordinates. For a measured set $O$ consisting of the ports and $S$, let $P_O$ be the Euclidean orthogonal projection onto $\operatorname{span}\{e_i:i\in O\}$. The observed matrix $G_O(s)$ represents $P_O M(s)^{-1}P_O$ restricted to that subspace in the named coordinate basis. Equivalently it is the principal submatrix $(M(s)^{-1})_{O,O}$.

Let $\tau=\sqrt{\nu s}$, and let $D_{\rm att}(s)$ be the known diagonal contribution from the attachments at one hidden vertex. Regularity gives the hidden block $a(s)I-b(s)A$, where

$$
\begin{aligned}
a(s)&=sm+g+D_{\rm att}(s)+d\tau\coth\tau,\\
b(s)&=\tau\operatorname{csch}\tau,\\
z(s)&=a(s)/b(s).
\end{aligned}
$$

The function $D_{\rm att}(s)$ is a sum of terms $c_e\theta_e\coth\theta_e$. We have $b(s)>0$ and

$$
a(s)-b(s)d=sm+g+D_{\rm att}(s)+d\tau\tanh(\tau/2)>0.
$$

The derivatives with respect to $x$ of $x\coth x$ and $x\operatorname{csch}x$ are

$$
\frac{\sinh x\cosh x-x}{\sinh^2 x}
\quad\text{and}\quad
\frac{\sinh x-x\cosh x}{\sinh^2 x},
$$

respectively. For $x>0$ the first is positive and the second is negative, since the two numerators start at zero and have derivatives $2\sinh^2 x$ and $-x\sinh x$. Hence $a(s)$ strictly increases, $b(s)$ strictly decreases, and $z(s)$ strictly increases on $s>0$. Also $z(s)\to\infty$ as $s\to\infty$, since $a(s)\ge sm$ and $b(s)\to 0$. The continuous range of $z$ therefore contains an entire tail above $d$.

Write $h=\mathbf 1/\sqrt{k}$ and $W=h^\perp$ in the hidden vertex space. In the full vertex coordinate space, the ports together with $\operatorname{span}(h)$ form a reducing subspace $V_0$ of $M(s)$. Each port couples to the hidden vertices along $h$, and $Ah=dh$. The restriction to $V_0$ is known from the calibration and $d$. On its orthogonal complement, identified with $W$, the matrix $M(s)$ is $b(s)(z(s)I-A|_W)$. The symmetric nonnegative matrix $A$ has operator norm $d$, since its absolute row sums are $d$ and $d$ is an eigenvalue.

Put $\alpha(s)=\langle h,(M(s)|_{V_0})^{-1}h\rangle$, with $h$ embedded in $V_0$. The projection of each hidden $e_i$ onto $V_0$ is $h/\sqrt{k}$. Its projection onto $W$ is $u_i=e_i-\mathbf 1/k$. Thus each entry of the sensor block $G_{SS}(s)$ has a known $V_0$ contribution $\alpha(s)/k$, and

$$
b(s)\bigl[G_{SS}(s)_{ij}-\alpha(s)/k\bigr]
=\langle u_i,(z(s)I-A|_W)^{-1}u_j\rangle,\qquad i,j\in S. \tag{1}
$$

Every entry with at least one port belongs entirely to the known contribution. For $|S|=k-2$ put $U=\operatorname{span}\{u_i:i\in S\}$. The Gram matrix of these vectors is $I-\mathbf 1_S\mathbf 1_S^{\mathsf T}/k$, with eigenvalues $1$ and $2/k$, where $\mathbf 1_S$ is the vector of ones indexed by $S$. Let $Q$ have the columns of a known orthonormal basis of $U$, and let $R$ have columns $Q^{\mathsf T}u_i$ in the sensor order. Then $R$ is invertible. The actual resolvent compression in that orthonormal basis is

$$
\begin{aligned}
F(z(s)) &= Q^{\mathsf T}(z(s)I-A|_W)^{-1}Q\\
&=R^{-\mathsf T} b(s)
  \bigl[G_{SS}(s)-(\alpha(s)/k)\mathbf 1_S\mathbf 1_S^{\mathsf T}\bigr]R^{-1}.
\end{aligned} \tag{2}
$$

## 3. Reconstruction with $k-2$ fixed sensors

### Lemma 3.1. Reconstruction from two moments or two positive frequencies

In the family of §1, for every fixed set $S$ of $k-2$ sensors, the first two compressed adjacency moments on $U$ and the known trace of $A|_W$ determine $A$ up to swapping the two omitted labels. The complete positive-frequency or positive-age data determine these moments. Any two distinct positive frequencies also determine $A$ up to the same swap.

Let $p,q$ be the two omitted hidden labels. A vector in $W$ orthogonal to every $u_i$ for $i\in S$ has zero coordinates on $S$ and zero hidden sum. Therefore $W=U\oplus\operatorname{span}(v)$, where $v=(e_p-e_q)/\sqrt 2$. In the basis given by $Q$ and $v$, write

$$
A|_W=\begin{pmatrix}B&c\\c^{\mathsf T}&e\end{pmatrix},
\qquad e=v^{\mathsf T}Av=-A_{pq},\qquad \operatorname{tr}(B)+e=-d.
$$

The trace identity uses the zero diagonal of $A$ and its eigenvalue $d$ on $h$. The blocks $B$, $e$, and $cc^{\mathsf T}$ determine $A$ up to swapping $p$ and $q$. Indeed a nonzero $cc^{\mathsf T}$ determines $c$ up to sign, while $cc^{\mathsf T}=0$ gives $c=0$. For a chosen factor $c$ the reconstructed adjacency is

$$
A=dhh^{\mathsf T}+QBQ^{\mathsf T}+Qcv^{\mathsf T}+vc^{\mathsf T}Q^{\mathsf T}+evv^{\mathsf T}.
$$

The transposition of $p$ and $q$ fixes $h$ and $U$ pointwise and sends $v$ to $-v$. In particular the full hidden support count is unique.

With data at all positive frequencies, expand (2) at infinity. The Neumann series for $z>d$ gives

$$
F(z)=I/z+B/z^2+(B^2+cc^{\mathsf T})/z^3+O(z^{-4}).
$$

The remainder bound follows from the geometric tail in operator norm. Successive limits after subtracting the lower-order terms give $B$ and $B^2+cc^{\mathsf T}$. The trace gives $e$. The all-positive-age data give the same information by Laplace transformation.

In fact let $s_1,s_2$ be any two distinct positive frequencies and $z_i=z(s_i)$. By strict monotonicity $z_1\ne z_2$. Each $F(z_i)$ is positive definite, as is $z_i I-A|_W$. The Schur complement of the scalar $z_i-e$ gives

$$
K_i=F(z_i)^{-1}=z_i I-B-\frac{cc^{\mathsf T}}{z_i-e}.
$$

With $n=k-2$, the known matrix

$$
J=\frac{K_2-K_1}{z_2-z_1}-I=\frac{cc^{\mathsf T}}{(z_1-e)(z_2-e)}
$$

is positive semidefinite. Substituting $B$ into $\operatorname{tr}(B)+e=-d$ gives

$$
\begin{aligned}
B &= z_1 I-K_1-(z_2-e)J,\\
(1+\operatorname{tr}J)e&=-d-nz_1+\operatorname{tr}K_1+z_2\operatorname{tr}J.
\end{aligned}
$$

The coefficient of $e$ is at least one. After solving for $e$, recover $B$ and $cc^{\mathsf T}=(z_1-e)(z_2-e)J$. This identifies the full adjacency up to the same transposition. Since the fixed graph and attachments are known, $\beta_1$ follows from the number of positive hidden weights.

## 4. A pair agreeing at all frequencies with three omitted labels

### Lemma 4.1. All-frequency counterpair at $k-3$ fixed sensors

For every calibration in §1 and every fixed set of $k-3$ hidden sensors, there are two admissible connected physical graphs with the same calibration and total heat capacity. Their full measured responses agree at every positive Laplace frequency and every positive heat age. Their first Betti numbers differ by three. The same conclusion holds at any smaller fixed sensor set.

Fix any $k-3$ sensor labels and let $T$ be the omitted triple. Pick an ordered triple $S_0$ of sensors and order $T$. On $T$ use $H=J_3/3$ and $P=I_3-H$, where $J_3$ is the all-ones matrix. Put $R_T=H-P$ and $w=d/4$. The $S_0$-by-$T$ adjacency blocks of the two graphs are

$$
C_+=w(H+P/2),\qquad C_-=w(H-P/2).
$$

The row and column sums are $w$. In $C_+$ the diagonal and off-diagonal entries are $d/6$ and $d/24$. In $C_-$ they are $0$ and $d/8$. In both graphs the $T$ triangle has weight $3d/8$ on each edge, giving degree $d$ at each $T$ vertex after adding $w$. There are no other hidden edges incident to $T$.

Write $r=k-6$ for the number of remaining sensors. If $r=0$ or $r\ge 2$, give the $S_0$ triangle weight $3d/8$ per edge. For $r\ge 2$ the remaining $r$ sensors form a separate clique with edge weight $d/(r-1)$. If $r=1$, join that extra sensor to each member of $S_0$ with weight $d/3$ and give the $S_0$ triangle weight $5d/24$ per edge. Each member of $S_0$ then has degree $d/4+d/3+2(5d/24)=d$, and the extra sensor has degree $d$. In the other cases each member of $S_0$ has degree $d/4+2(3d/8)=d$ and the clique vertices have degree $d$. All edge weights assigned to present edges are positive.

The reflection $R_T$ is orthogonal, fixes the constant vector, and satisfies $C_+R_T=C_-$. The $T$ triangle commutes with $R_T$ because its block is $(3d/8)(J_3-I_3)$. Extend $R_T$ by the identity on every other vertex, including all ports. This conjugates the hidden adjacencies and fixes the common external couplings. The two physical current matrices are conjugate by this extension at every $s>0$. Their inverses are conjugate by the same matrix, which fixes every observed coordinate, so their full measured matrices agree. Section 2 gives equality at every heat age.

Both graphs have the six triangle edges and the same completion edges. The cross blocks contribute nine and six edges, respectively. The common attachments connect the physical graphs, so their Betti numbers differ by three. Any smaller fixed set can be extended to a set of $k-3$ sensors and the common response restricted to the original set. Together with §3 this proves the fixed-sensor threshold $k-2$ for all-positive-frequency and all-positive-age data.

## 5. One prescribed frequency with $k-2$ fixed sensors

### Lemma 5.1. Counterpair at one prescribed positive frequency

For every calibration in §1, every fixed set $S$ of $k-2$ hidden sensors, and every prescribed $s>0$, there are two admissible connected physical graphs with the same calibration and total heat capacity, identical full augmented response at $s$, and first Betti numbers differing by two. The pair is selected for the prescribed $s$.

Put $z=z(s)$. Pick four labels of $S$ and denote them $1,2,3,4$, and write $p,q$ for the omitted labels. Use

$$
\begin{aligned}
\xi&=(1,1,-1,-1)^{\mathsf T}, & \eta&=(1,-1,1,-1)^{\mathsf T},\\
u&=d/4, & w&=d/2,\qquad 0<t\le d/16,\qquad \gamma=t^2/(z+w).
\end{aligned}
$$

The choice $t=d/16$ gives the original construction. Both graphs have an edge $\{p,q\}$ of weight $w$. For $i=1,2,3,4$ the first graph has

$$
A_{ip}=(u+\sqrt 2\,t\xi_i)/2,\qquad A_{iq}=(u-\sqrt 2\,t\xi_i)/2.
$$

Use $\eta$ in place of $\xi$ for the second graph. All eight weights in each graph are positive since $\sqrt 2\,t<u$. The zero sums of the sign vectors give each omitted vertex degree $w+2u=d$. Each of the four sensors gets degree $u$ from $p,q$. The other hidden labels have no edges to $p,q$.

Among the four sensors, give the pairs $12,34,14,23$ weight $x$ and the pairs $13,24$ weight $2\gamma$ in the first graph. Again put $r=k-6$. For $r=0$ or $r\ge 2$ use $x=(3d/4-2\gamma)/2$. If $r\ge 2$, give the extra sensors only the clique edges of weight $d/(r-1)$. For $r=1$ join the extra sensor to the four special sensors with weight $d/4$ each and use $x=(d/2-2\gamma)/2$. Each of the four sensors has total hidden degree $u+2x+2\gamma$, with an additional $d/4$ when $r=1$, so its degree is $d$. The extra vertices have degree $d$ by construction, and $x>0$ since $0<\gamma<d/384$.

The second graph adds $\gamma(\xi\xi^{\mathsf T}-\eta\eta^{\mathsf T})$ in the four-sensor block. The update has zero diagonal and zero row sums. It adds $2\gamma$ on the pairs $12$ and $34$, deletes the two edges $13$ and $24$, and is zero on $14$ and $23$. Each present unit hidden edge obeys the same law, with heat-capacity density equal to $\nu$ times its conductivity. The individual densities on connections to $p,q$ and on sensor pairs $12$ and $34$ change in proportion to their conductivity changes. The total hidden conductivity $kd/2$ and total hidden distributed heat capacity $\nu kd/2$ are the same in both graphs.

To compare measurements, eliminate $v=(e_p-e_q)/\sqrt 2$ directly from the full $M(s)$ at the prescribed $s$. The retained space is the ports plus the hidden $v^\perp$. The scalar adjacency entry along $v$ is $-w$. The hidden cross columns of $A$ from $v$ into $v^\perp$ are $t\xi$ and $t\eta$, extended by zeros. In particular the $p,q$ average has zero cross entry with $v$. Its couplings to the four sensors are common since $A_{ip}+A_{iq}=u$. The two retained adjacency blocks differ by $\gamma(\xi\xi^{\mathsf T}-\eta\eta^{\mathsf T})$, with vectors embedded in the retained space.

Set $\beta=b(s)$. The scalar pivot of $M(s)$ along $v$ is $\beta(z+w)$ and the cross columns are $-\beta t\xi$ and $-\beta t\eta$. They have zero port coordinates by the identical attachments of $p$ and $q$. If $M_{{\rm ret},1}$ denotes the first retained principal block, the first Schur complement is $M_{{\rm ret},1}-\beta\gamma\xi\xi^{\mathsf T}$. The second Schur complement is

$$
M_{{\rm ret},1}-\beta\gamma(\xi\xi^{\mathsf T}-\eta\eta^{\mathsf T})-\beta\gamma\eta\eta^{\mathsf T}
=M_{{\rm ret},1}-\beta\gamma\xi\xi^{\mathsf T}.
$$

Inverting this common Schur complement gives the common compression of $M(s)^{-1}$ to the retained space. The observed coordinate subspace of the ports and $S$ lies inside that space, so all entries of the full augmented response at the prescribed $s$ agree. The second graph has exactly two fewer physical edges, with common vertices and a connected physical network in each case. Hence $\beta_1(\text{first})-\beta_1(\text{second})=2$. This proves sharpness for a deterministic fixed frequency schedule at exactly $k-2$ fixed hidden sensors, with a witness pair for each prescribed query.

## 6. Adaptive zero-error sensor count

### Lemma 6.1. Adaptive lower bound on fixed physical inputs

In the complete-data query model of §1, each deterministic protocol with a worst-case budget of at most $k-3$ distinct hidden sensors fails on some fixed physical input. Every randomized protocol with that budget has a fixed physical input on which its error probability is at least $1/(2\binom{k}{3})$.

Fix an abstract copy of the all-frequency pair in §4 with its common set of $k-3$ sensors. Every hidden relabelling preserves admissibility. For a deterministic protocol with budget $k-3$, start with the common port data. At each new named query assign that name to the next unused abstract sensor and return the common matrix on the labels assigned so far and the ports. At termination extend the assignments to a bijection. Applying it to both abstract graphs gives two fixed inputs. At each step the data cause the protocol to make the same choices as in the simulation, so its outputs agree even though the Betti numbers differ.

For a randomized protocol with the same worst-case budget, use a common uniform hidden relabelling of the two graphs and couple the random seeds. Pad any early stop with unused names up to $k-3$, keeping its output. Conditional on the seed and the abstract images of the names already queried, the images of unused names remain uniform. Indeed the next choice is a function of the seed and the data determined by those already assigned images. On the first input, the probability that all $k-3$ queried names land in the abstract sensor set is

$$
\frac{(k-3)!\,3!}{k!}=\frac{1}{\binom{k}{3}}.
$$

On that event the two coupled executions agree step by step, including at the stopping decision and in their output. At least one of the two outputs is then wrong. Taking a uniform choice of graph sign, independently of relabelling and seed, shows that the average error is at least $1/(2\binom{k}{3})$. The worst-case error is at least that large because the averaging uses a finite family of physical inputs. In particular a randomized protocol exact with probability one on every input needs a worst-case budget of at least $k-2$. The fixed $k-2$ protocol is also an adaptive upper bound in either data model.

## 7. Exact rational replay on a physical network

Use $d=\nu=1$, one port, unit conductivity and unit heat-capacity density on every attachment, and all ground conductances zero. Let $\ell=\log 2$ and set every vertex capacity to $1/\ell$. At $s_j=j^2\ell^2$ for $j=1,2$, every edge has $\theta_e=j\ell$. To compute the physical response, form the full conductivity adjacency $D$ by appending the port to $A$, with $D_{i,\mathrm{port}}=D_{\mathrm{port},i}=1$ and $D_{\mathrm{port},\mathrm{port}}=0$. Then

$$
\begin{aligned}
N_j&=M(s_j)/(j\ell)
 =jI+\coth(j\ell)\operatorname{diag}(D\mathbf 1_{k+1})-\operatorname{csch}(j\ell)D,\\
G_O(s_j)&=(N_j^{-1})_{O,O}/(j\ell).
\end{aligned}
$$

The vector $\mathbf 1_{k+1}$ is all ones including the port coordinate. The pairs $(\coth(j\ell),\operatorname{csch}(j\ell))$ are $(5/3,4/3)$ and $(17/15,8/15)$. Consequently $z(s_1)=13/4$ and $z(s_2)=8$. In §4 use the displayed weights with $d=1$. In §5 prescribe $s_1$ and take $t=1/(16\sqrt 2)$, so $\sqrt 2\,t=1/16$, $\gamma=1/1920$, and for $k=6$ the weight $x=719/1920$. The respective $p,q$ weights at a sensor with sign $+1$ are $5/32$ and $3/32$, interchanged at sign $-1$. This choice makes $D$ rational in both pairs.

For replay, assemble $N_j$ and solve $N_jX=I$ using rational row operations, then keep the rows and columns of $X$ indexed by the port and the sensors specified in the construction. For $k=6$ the hidden edge counts are $15$ and $12$ in §4 and $15$ and $13$ in §5. With sensor $1$ the first label of $S_0$ in §4, the normalized sensor diagonal values $X_{11}$ are as follows.

| Pair | Frequency index | Graph | $X_{11}$ |
| --- | --- | --- | --- |
| §4 | $j=1$ | Both | $41113/154770$ |
| §4 | $j=2$ | Both | $155977/655248$ |
| §5 | $j=1$ | Both | $15932540905771/60075882366096$ |
| §5 | $j=2$ | First | $18144982399092565/76235100094314512$ |
| §5 | $j=2$ | Second | $1612876700102385/6776368912593616$ |

Exact rational elimination for $k=6,7,8,11$ verifies unit weighted degree and the support differences. It gives equality of the full observed matrices at both frequencies for §4 and at $s_1$ for §5. For the §5 pair selected at $s_1$, the full observed matrices differ at $s_2$ in each of those cases.

For a rational replay of reconstruction, let $L_j$ be the matrix on the left of (1) and $\Gamma$ the Gram matrix of $(u_i)$. In this basis $F(z_j)$ has operator matrix $\Gamma^{-1}L_j$, so use $K_j=L_j^{-1}\Gamma$ in the trace and block formulas of §3. The common factor $j\ell$ cancels between $G_{SS}(s_j)$ and $b(s_j)$ in (1), leaving rational entries. Using $e_p-e_q$ as the omitted direction of squared norm two, this calculation recovers each §5 adjacency up to the omitted-label swap for all four tested values of $k$.

## 8. Source attribution

The physical setup and edge-flux derivation in §§1–2 follow §§1–2 of the local proof *Hidden cycles in metric graphs with positive edge heat capacity* (`port-metric-graph-hidden-hodge-proof.txt`, SHA-256 `5c9049ca8d7418bc9297415e35eb8405b79340679eae2aab193e1036de0ffbe2`), as cited in `proof.txt`. The derivation and its hypotheses are included here in full.

The moment reconstruction and three-omitted-label construction in §§3–4 use `proof.txt`, lines 27–107, with the coordinate, degree and heat-response checks of `audit.txt`, lines 10–127. The two-frequency inversion and the prescribed-frequency construction in §§3 and 5 use `frequency-count.txt`, lines 11–73, and `frequency-audit.txt`, lines 11–144, including strict frequency monotonicity and the full physical Schur complement. Section 6 uses the independently audited adaptive relabelling and coupling argument in `audit.txt`, lines 129–157. The exact physical-frequency replay in §7 uses the same constructions.

The local standalone manuscript `Theory manuscript.txt` has SHA-256 `477507e6b67357a867de0d816284cbcc77fe870ead8bc519f7beb4a5fa4cc831`. The four incorporated local inputs have the following SHA-256 digests.

- `proof.txt` · `1514f465f60f28d1d105bb4fe528037d961a8eda0980fb1d9358d9b793d99bd4`
- `frequency-count.txt` · `12aa937985b75165811ee032a8a8d84a37ce38bc6519eb36da7f35053dde5a1c`
- `audit.txt` · `5c7f5df9299acdcac7110253da436481c30276db7389f30c67fe5956fc9196fa`
- `frequency-audit.txt` · `16c602d17ac18c4062e9b3f36d37537ca01760883f0861a012b642e4ff9db55f`

## 追加锚（本行以下为增补区）
