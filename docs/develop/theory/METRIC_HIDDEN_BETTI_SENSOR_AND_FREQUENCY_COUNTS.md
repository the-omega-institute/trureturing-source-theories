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

## 9. Sharp bounded-error stability and one-frequency Betti recovery

Keep the physical calibration of §1 and a fixed set $S$ of $n=k-2$ hidden sensors. Write $O$ for the ports together with $S$, $p,q$ for the omitted labels, and $\Pi$ for their transposition. Denote the full measured matrix at $s>0$ by $G_A(s)$. Let $N(A)$ count the positive unordered hidden pairs, $E_{\rm fixed}$ count the fixed external and attachment edges, and $V$ count all vertices. Connectedness gives $\beta_1(A)=E_{\rm fixed}-V+1+N(A)$.

Use the quotient distance

$$
\rho(A,A')=\min\bigl\{\|A-A'\|_F,\ \|A-\Pi A'\Pi^{\mathsf T}\|_F\bigr\}.
$$

The swap acts by isometries, so the Frobenius triangle inequality gives the triangle inequality on swap classes. In the bounded-error model the reply is $G_A(s)+E(s)$ with $\|E(s)\|_{\max}\le\delta$, where $\|\cdot\|_{\max}$ is the largest absolute entry. The error curve can be a deterministic function of $s$. For randomized estimators the graph and error function are fixed before the private seed, and risk averages over that seed. The edge-floor class at $\gamma>0$ consists of the graphs whose positive hidden weights are all at least $\gamma$.

### Theorem 9.1. Sharp square-root minimax stability and quadratic Betti margin

For any two fixed distinct positive frequencies, a deterministic estimator has quotient error at most $C\sqrt{\delta}$ on the calibrated family for sufficiently small $\delta$. Every estimator, including a randomized one that receives the entire noisy positive-frequency curve on $O$, has worst-case expected quotient error at least $c\sqrt{\delta}$ for sufficiently small $\delta$. Thus the minimax order is $\sqrt{\delta}$ both with the two fixed frequencies and with the full curve.

On the edge-floor class the same two frequencies give exact Betti recovery when $\delta<c_0\gamma^2$. For every sufficiently small $\gamma>0$, if $\delta\ge C_0\gamma^2$, every estimator on $O$ has worst-case Betti error probability at least $1/2$, even from the full curve. In particular, the margin scale is quadratic as $\gamma\downarrow0$. The constants are positive and independent of $A$, $\delta$ and $\gamma$. The upper-bound constants may depend on the two frequencies. The lower bounds apply also to causal adaptive frequency queries with the sensor labels fixed.

### Lemma 9.2. Two-frequency stability of the inverse

Let $h=\mathbf 1/\sqrt{k}$, $W=h^\perp$, $u_i=e_i-\mathbf 1/k$ for $i\in S$, and $U=\operatorname{span}\{u_i:i\in S\}$. As in §§2–3, $U=W\cap v^\perp$ for $v=(e_p-e_q)/\sqrt{2}$. Let $Q$ be the known orthonormal basis matrix of $U$ and let $R$ have columns $Q^{\mathsf T}u_i$ in sensor order. In the basis $(Q,v)$ write

$$
A|_W=\begin{pmatrix}B&c\\c^{\mathsf T}&e\end{pmatrix},
\qquad \operatorname{tr}B+e=-d.
$$

The trace uses the zero diagonal and $Ah=dh$. For the two query frequencies $s_i$ set $z_i=z(s_i)$, $b_i=b(s_i)$, $F_i=F(z_i)$ as in (2), and $K_i=F_i^{-1}$. If two physical models have maximum entrywise discrepancy $\varepsilon$ across those two matrices on $O$, then (2) gives

$$
\|F_i-F_i'\|_F\le n b_i\|R^{-1}\|_{\rm op}^2\,\varepsilon.
$$

Here $R^{\mathsf T}R=I-\mathbf 1_S\mathbf 1_S^{\mathsf T}/k$ has smallest eigenvalue $2/k$. Since $\|A\|_{\rm op}=d$ and $z_i>d$, the compressed resolvent satisfies

$$
(z_i+d)^{-1}I\ \preceq\ F_i\ \preceq\ (z_i-d)^{-1}I.
$$

The identity $K_i-K_i'=K_i(F_i'-F_i)K_i'$ therefore gives $\|K_i-K_i'\|_F\le (z_i+d)^2\|F_i-F_i'\|_F$.

Set $P=cc^{\mathsf T}$. The Schur complement and the trace identity give the formulas of §3,

$$
\begin{aligned}
K_i&=z_i I-B-\frac{P}{z_i-e},\\
J&=\frac{K_2-K_1}{z_2-z_1}-I=\frac{P}{(z_1-e)(z_2-e)},\\
(1+\operatorname{tr}J)e&=-d-nz_1+\operatorname{tr}K_1+z_2\operatorname{tr}J,\\
B&=z_1 I-K_1-(z_2-e)J,\qquad P=(z_1-e)(z_2-e)J.
\end{aligned}
$$

The separation $|z_2-z_1|$ is positive by strict monotonicity. The matrix $J$ is positive semidefinite and uniformly bounded since $|e|\le d$ and $\|c\|_2\le d$. Subtracting the trace equations gives

$$
(1+\operatorname{tr}J)(e-e')
 =\operatorname{tr}(K_1-K_1')+(z_2-e')\operatorname{tr}(J-J').
$$

Thus $|e-e'|$ is bounded by a constant times $\varepsilon$, using $1+\operatorname{tr}J\ge 1$ and $|\operatorname{tr}X|\le\sqrt n\,\|X\|_F$. The formulas for $B$ and $P$ give the same order for their Frobenius differences.

For the sign choice put $r=\|c\|_2$, $t=\|c'\|_2$, $a_c=|\langle c,c'\rangle|$ and $\Delta_c=r^2+t^2-2a_c=\min_{\sigma\in\{-1,1\}}\|c-\sigma c'\|_2^2$. Since $\|P-P'\|_F^2=r^4+t^4-2a_c^2$, we have

$$
2\|P-P'\|_F^2-\Delta_c^2=(r^2-t^2)^2+4a_c\Delta_c\ \ge\ 0.
$$

Consequently $\Delta_c\le\sqrt{2}\|P-P'\|_F$, with equality for orthogonal vectors of equal nonzero length. The transposition fixes $h$ and $U$ and negates $v$. Thus the quotient distance has the exact decomposition

$$
\rho(A,A')^2=\|B-B'\|_F^2+|e-e'|^2+2\Delta_c.
$$

The contribution of the two off-diagonal blocks is bounded by $2\sqrt{2}\|P-P'\|_F$. The equality case is possible within the physical family. Start from the complete hidden graph with all weights $d/(k-1)$. For each of two orthogonal sensor-supported vectors $f,f'$ of equal small nonzero norm and zero coordinate sum, perturb that graph by $fv^{\mathsf T}+vf^{\mathsf T}$ or $f'v^{\mathsf T}+vf'^{\mathsf T}$, respectively. These perturbations preserve the row sums and the diagonal, keep the weights positive for small norms, and give cross columns $Q^{\mathsf T}f,Q^{\mathsf T}f'$ with common $B,e$. The bounds for $B,e,P$ now give $\rho(A,A')\le C_1\sqrt{\varepsilon}$ for $\varepsilon\le1$. The physical family has finite diameter, so a larger $C_1$ gives the same bound for all $\varepsilon$.

For $\delta>0$, fit a physical model to the two noisy matrices in maximum entrywise norm. The admissible adjacencies are compact, and their two-frequency responses vary continuously by the positive-definite inversion in §2. Fix a countable dense sequence of admissible adjacencies. A Borel fit selects the first with residual strictly below the infimum of the residuals plus $\delta$. The infimum is Borel as a countable infimum of continuous residual functions of the observations. By continuity in the adjacency it is at most the residual of the true model, which is at most $\delta$. The fitted and true physical responses therefore differ by at most $3\delta$. At $\delta=0$ use Lemma 3.1. A Borel representative on the exact data image is obtained by setting $c=0$ for $P=0$, and otherwise taking the column of $P$ at the first positive diagonal entry and dividing by the square root of that entry. This proves the deterministic upper bound in Theorem 9.1.

If the true positive weights are at least $\gamma$ and $C\sqrt{\delta}<\gamma/2$, threshold the fitted weights at $\gamma/2$. After the permitted swap, each entry error is bounded by the Frobenius distance. The threshold therefore gives the hidden support up to the swap and hence gives $N(A)$ and $\beta_1(A)$ exactly. One may take $c_0=1/(4C^2)$ with the global upper bound above.

### Lemma 9.3. A fixed all-frequency pair with exact response separation

Choose two distinct labels $i_0,j_0\in S$, set $w_*=d/(n-1)$ and take $0<\gamma\le w_*/3$. In both graphs put weight $w_*$ on every sensor pair except $i_0j_0$, which has weight $w_*-2\gamma$. Give $pq$ weight $d-2\gamma$. In $A_0$, join each of $i_0,j_0$ to each of $p,q$ with weight $\gamma$. In $A_1$, give $i_0p$ and $j_0q$ weight $2\gamma$. All other sensor-to-omitted weights are zero. The two distinguished sensor rows have sensed degree $d-2\gamma$ and gain $2\gamma$ from the omitted vertices. The omitted rows have degree $(d-2\gamma)+2\gamma$, and all other rows have degree $d$. All present hidden weights are at least $\gamma$. The common attachments connect both physical graphs, and the two fewer hidden edges in $A_1$ give $\beta_1(A_0)-\beta_1(A_1)=2$. If the floor is applied to every physical edge, the pair also meets it for $\gamma$ at most the smallest fixed edge weight.

Let $t_0=(e_{i_0}-e_{j_0})/\sqrt 2$. In $A_0$ the vectors $t_0,v$ have eigenvalues $\lambda=-w_*+2\gamma$ and $e=-d+2\gamma$, respectively, and

$$
A_1-A_0=2\gamma(t_0v^{\mathsf T}+vt_0^{\mathsf T}).
$$

The blocks on their span are $\operatorname{diag}(\lambda,e)$ and $\bigl(\begin{smallmatrix}\lambda&2\gamma\\2\gamma&e\end{smallmatrix}\bigr)$. The complementary blocks coincide. Since $\Pi$ fixes $A_0$, the quotient distance is exactly $2\sqrt 2\,\gamma$. Write $\lambda_+,\lambda_-$ for the eigenvalues of the second block. They and $\lambda$ lie in $[-d,d]$.

This two-dimensional subspace lies in $W$ and reduces the full current matrix for both graphs. The inverse on its common complement contributes zero to the response difference. Put $x=a(s)-b(s)\lambda$ and $y=a(s)-b(s)e$. The inverse block has $t_0$ entry $1/x$ in the first graph and $y/(xy-4\gamma^2 b(s)^2)$ in the second. Compressing to $O$ retains $t_0$ with zero port coordinates and removes $v$. Factoring the difference gives

$$
G_{A_1}(s)-G_{A_0}(s)=
\frac{4\gamma^2 b(s)^2\,t_0t_0^{\mathsf T}}
{(a(s)-b(s)\lambda)(a(s)-b(s)\lambda_+)(a(s)-b(s)\lambda_-)} .
$$

The largest absolute entry is half the scalar coefficient. Write $L=g+\sum_j w_j>0$, where $w_j$ is the attachment conductivity from one hidden vertex to port $j$. By $\theta\coth\theta\ge1$ and §2, $a(s)-b(s)d\ge L$ and $0<b(s)\le1$. The difference in maximum entry norm is therefore at most $2\gamma^2/L^3$ for all $s>0$.

For any $\xi\in[-d,d]$ the denominator factors have the form

$$
a(s)-b(s)\xi
=sm+g+D_{\rm att}(s)
 +\frac{d+\xi}{2}\tau\tanh(\tau/2)
 +\frac{d-\xi}{2}\tau\coth(\tau/2),\qquad \tau=\sqrt{\nu s}.
$$

Both half-angle terms increase on $\tau>0$, by differentiation for the first and the derivative in §2 for the second. Their coefficients are nonnegative, $D_{\rm att}$ increases, and $m>0$. Each factor increases strictly, while $b(s)$ decreases strictly. With $a_0=d+L$, the limits $a(s)\to a_0$ and $b(s)\to1$ as $s\downarrow0$ give the exact separation

$$
\sup_{s>0}\|G_{A_1}(s)-G_{A_0}(s)\|_{\max}
=\frac{2\gamma^2}{(a_0-\lambda)\bigl((a_0-\lambda)(a_0-e)-4\gamma^2\bigr)} .
$$

This supremum concerns the response difference. The common port and constant-mode contribution may diverge at zero.

Give $A_0$ the continuous error $E_0(s)=(G_{A_1}(s)-G_{A_0}(s))/2$ and $A_1$ the error $E_1(s)=-E_0(s)$. Both report the same midpoint curve. Half the exact separation is the least uniform budget that permits a common curve for this pair, by the entrywise triangle inequality. In particular the errors are feasible for $\delta\ge\gamma^2/L^3$. The graphs and the two full error curves are fixed before the private seed. With the same seed on both inputs, the first query and reply agree, and matching past queries and replies imply the same next query or stopping decision. This gives the same transcripts and outputs for finite or countably many causal queries. Direct access to the full common curve gives the same output law.

By the triangle inequality for $\rho$, the sum of the expected adjacency errors on the two fixed inputs is at least $2\sqrt{2}\,\gamma$. For small $\delta>0$ take $\gamma=L^{3/2}\sqrt{\delta}$ to obtain worst-case expected error at least $\sqrt{2}L^{3/2}\sqrt{\delta}$. For the Betti lower bound keep $\gamma$ fixed. Their distinct Betti values and common output law imply that the success probabilities sum to at most one. This proves Theorem 9.1 with $C_0=L^{-3}$ for the stated small floors. Arbitrarily small $\gamma$ also gives worst-case Betti error probability at least $1/2$ at every positive noise bound on the unrestricted family.

### Theorem 9.4. One atomless exact frequency suffices for Betti recovery

At the same fixed $k-2$ sensors, suppose one positive frequency is drawn before any graph-dependent observation, with law $\mu$ independent of the unknown graph. Given the realized $s$ and the exact measured matrix, a single Borel decoder recovers the physical first Betti number with probability one for every fixed graph if $\mu$ is atomless. It has at most $\lfloor(k-2)^2/4\rfloor$ possible error frequencies for each fixed graph. After evaluation of the known calibration, its matrix operations and comparisons take $O(k^3)$ exact real arithmetic operations using dense linear algebra.

If $\mu$ has an atom of mass $a_*>0$ at a positive frequency $s_0$, every one-query decoder has error probability at least $a_*/2$ on some fixed physical input, even with additional private randomness. With no query the worst-case error probability is at least $1/2$. Accordingly the two-frequency threshold in Theorem 1.1(2) and §5 is for deterministic exact Betti recovery with these fixed sensors. The randomized one-frequency result is exact with probability one separately for each fixed graph.

Use the same $h,W,Q,v$ as in Lemma 9.2. Set $u=(e_p+e_q)/\sqrt{2}$, and let $T$ be the matrix with columns $e_i$ for $i\in S$ in sensor order, followed by $u$. Its columns form an orthonormal basis of $v^\perp=\operatorname{span}(h)\oplus U$. Recover $F=F(z(s))$ by (2) and write $z=z(s)$. The measured matrix determines

$$
D=T^{\mathsf T}\bigl[d hh^{\mathsf T}+Q(zI-F^{-1})Q^{\mathsf T}\bigr]T.
$$

The compression of $(zI-A)^{-1}$ to $v^\perp$ consists of $(z-d)^{-1}$ on $h$ and $F$ on $U$. On $v^\perp$ the bracket in the last display is $zI$ minus the inverse of this compression. Set $w=A_{pq}$ and $c_T=T^{\mathsf T}Av$. The scalar pivot along $v$ in $zI-A$ is $z+w$, since $v^{\mathsf T}Av=-w$. The Schur complement therefore gives

$$
D=T^{\mathsf T}AT+\frac{c_Tc_T^{\mathsf T}}{z+w}.
$$

Index the last coordinate in $T$ by $u$, and write $c_i=(c_T)_i$ for sensor coordinates. Symmetry and the zero diagonal give

$$
D_{uu}=w,\qquad (c_T)_u=0,\qquad
c_i=\frac{A_{ip}-A_{iq}}{\sqrt{2}},\qquad
D_{ii}=\frac{c_i^2}{z+w},\qquad
S_i=\sqrt{2}\,D_{iu}=A_{ip}+A_{iq}.
$$

The last two identities give $S_i^2-2(z+w)D_{ii}=4A_{ip}A_{iq}$. Nonnegativity of the true weights implies that the number of edges from $i$ to $\{p,q\}$ is $\mathbf 1_{\{S_i>0\}}+\mathbf 1_{\{S_i^2-2(z+w)D_{ii}>0\}}$. The edge $pq$ contributes $\mathbf 1_{\{w>0\}}$.

For $i,j\in S$ distinct, $D_{ij}=A_{ij}+c_i c_j/(z+w)$, so

$$
D_{ij}^2-D_{ii}D_{jj}
=A_{ij}\left(A_{ij}+\frac{2c_i c_j}{z+w}\right).
$$

This vanishes at every frequency on an absent edge. For $A_{ij}>0$ it can vanish only if $c_i c_j<0$ and

$$
z(s)=-w-\frac{2c_i c_j}{A_{ij}} .
$$

Strict monotonicity of $z$ gives at most one positive frequency per such pair. Let $\mathcal E(A)$ be the set of these frequencies over the positive sensor edges. If $n_+$ and $n_-$ count positive and negative $c_i$, respectively, then $|\mathcal E(A)|\le n_+n_-\le\lfloor n^2/4\rfloor$ since $n_++n_-\le n$. The decoder uses the nonzero test on $D_{ij}^2-D_{ii}D_{jj}$ because a nonzero value can have either sign. It computes

$$
\widehat N={\mathbf 1}_{\{w>0\}}
 +\sum_{i\in S}\left(
      {\mathbf 1}_{\{S_i>0\}}+
      {\mathbf 1}_{\{S_i^2-2(z+w)D_{ii}>0\}}\right)
 +\sum_{\substack{i,j\in S\\i<j}}
       {\mathbf 1}_{\{D_{ij}^2-D_{ii}D_{jj}\ne0\}} .
$$

It returns $E_{\rm fixed}-V+1+\widehat N$. Each unordered hidden pair is in exactly one of the three counted groups. Outside $\mathcal E(A)$ the formula counts all present edges, so the error probability at fixed $A$ is at most $\mu(\mathcal E(A))$. This is zero for an atomless law.

For a Borel definition on numerical inputs, take the domain where $s>0$, the matrix $F$ in (2) is symmetric positive definite, and the computed $D$ has $D_{uu}\ge0$ and $D_{ii}\ge0$ for all $i\in S$. On this domain set $w=D_{uu}$. All physical exact inputs lie in the domain, and $z+w>0$ there. The known calibration terms are continuous in $s>0$ by the flux assembly and inversion in §2. The domain is Borel because the tests for $D$ follow continuous inversion on the positive definite domain of $F$. The subsequent arithmetic and positivity and nonzero tests give Borel functions. A fixed integer output off the domain yields a Borel decoder everywhere. The compression, inversion and retained matrix use dense matrices of dimension at most $k$, and the count uses $O(k^2)$ pair tests. This operation count uses exact equality and order comparisons on the exact data.

For the atomic lower bound choose the two graphs of Lemma 5.1 for the fixed $s_0$. They give equal full augmented data at $s_0$ and their Betti values differ by two. Couple both runs with the same complete seed, including the randomness for frequency selection and for producing the answer. On the event $s=s_0$, of probability $a_*$, both outputs agree and the two error indicators sum to at least one. Their error probabilities sum to at least $a_*$, hence one fixed input has error at least $a_*/2$. With no query the input information is common, and the same coupling on the entire seed space gives the bound $1/2$. For each realized frequency and seed, Lemma 5.1 supplies an indistinguishable pair at that frequency, so simultaneous correctness on all graphs fails for every realized frequency and seed. The probability-one guarantee allows the finite exceptional set to depend on the fixed graph. It requires exact observations. For positive bounded error, Theorem 9.1 gives the obstruction on the unrestricted family even with the full curve.

### Theorem 9.5. A fixed-prior obstruction to exact weighted-adjacency recovery

At the same fixed $k-2$ sensors, for every one-frequency law independent of the input, every measurable estimator has worst-case probability of failing to recover the exact weighted adjacency modulo $\Pi$ at least $1/2$. A single explicit prior, independent of the frequency law and all private randomness, gives prior-average error at least $47/96$ for every such estimator. Two fixed distinct positive frequencies recover the weighted adjacency exactly up to $\Pi$ by Lemma 3.1.

Choose four sensors and put $\xi=(1,1,-1,-1)^{\mathsf T}$, $\eta=(1,-1,1,-1)^{\mathsf T}$, and $H=\xi\xi^{\mathsf T}-\eta\eta^{\mathsf T}$ on those coordinates, extended by zero to the other sensors. Thus $H$ has zero diagonal and zero row sums, with entries in $\{0,2,-2\}$. Let $0<t\le d/16$, $w=d/2$, and $u_0=d/4$. In the family indexed by $\sigma=\xi$ or $\eta$, give $pq$ weight $w$ and give each of the four sensors the links

$$
A_{ip}=(u_0+\sqrt{2}\,t\sigma_i)/2,\qquad
A_{iq}=(u_0-\sqrt{2}\,t\sigma_i)/2 .
$$

Both weights are positive, with sum $u_0$. Each omitted vertex has weighted degree $w+2u_0=d$ by the zero sum of $\sigma$. There are no other links to the omitted vertices. Write $r=k-6$. When $r\ge1$, each extra sensor joins each of the four chosen sensors with weight $d/(4r)$ and every other extra sensor with weight $d/r$. Its degree is $d/r+(r-1)d/r=d$, including the case $r=1$. Each of the four chosen sensors receives total weight $\Delta_*=d/4$ from these extra sensors, or $\Delta_*=0$ when $r=0$.

In each family let $\ell$ vary in $I=[-d/16,d/16]$, of length $|I|=d/8$. On the six pairs of chosen sensors use weight $a_*+\ell H_{ij}$, where $a_*=(d-u_0-\Delta_*)/3$. Each weight is at least $d/6-d/8=d/24>0$, and $H$ has zero row sums, so each chosen sensor has degree $3a_*+u_0+\Delta_*=d$. Thus both families are physical for the common calibration. Their cross columns in the retained basis of Theorem 9.4 are $t\xi$ and $t\eta$ with a zero last coordinate. Since $\xi\ne\pm\eta$, the two families have disjoint classes modulo $\Pi$.

Write $D_\sigma(s,\ell)$ for the retained matrix of the corresponding physical adjacency, and let $\chi(s)=t^2/(z(s)+w)$. The retained uncorrected blocks are identical at the same $\ell$, and increasing $\ell$ changes only the four-sensor block by the corresponding multiple of $H$. The Schur correction in Theorem 9.4 therefore gives

$$
D_\xi(s,\ell)=D_\eta(s,\ell+\chi(s))
\quad\text{if }\ell,\ell+\chi(s)\in I.
$$

Equality here implies equality of the full measured matrices. Indeed $Q^{\mathsf T}T D_\sigma T^{\mathsf T}Q=zI-F^{-1}$ recovers $F$ from $D_\sigma$. Equation (2) gives the sensor block, and the entries involving the ports are common by §2. Since $z(s)>d$, the shift satisfies $0<\chi(s)<2t^2/(3d)\le d/384<|I|$.

Choose a family with probability $1/2$ each and then a parameter uniformly on $I$. This prior is fixed before the frequency and complete private seed are drawn. Fix their realization $(s,\omega)$, and denote the two failure indicators by $e_\sigma(\ell,s,\omega)$. For $\ell\in I\cap(I-\chi(s))$ the two translated inputs have identical data and different adjacency classes. The output with the same seed must fail on at least one. Integration over the overlap and translation of the second integral give

$$
\frac{1}{2|I|}\int_I \bigl(e_\xi(\ell,s,\omega)+e_\eta(\ell,s,\omega)\bigr)\,d\ell
 \ \ge\ \frac{|I|-\chi(s)}{2|I|}.
$$

The indicators are measurable since the response is continuous in $(s,\ell)$, the estimator is measurable, and success is equality to one of the two labelings of the input. Integrate over the independent frequency and seed to obtain prior-average error at least $1/2-8t^2/(3d^2)$. At $t=d/16$ this is $47/96$. For each smaller $t>0$ the worst-case error, as a supremum over fixed physical inputs, is at least the prior-average bound for that $t$. Letting $t$ decrease to zero proves the lower bound $1/2$. The translated matching depends on the realized frequency, while the prior on both physical families is independent of it.

### Exact replay and source attribution

Starting from the rational physical response matrices of §7, exact elimination followed by the detector gives the smaller graph's count on the common $s_1$ data of the §5 pair for $k=6,7,8,11$. At $s_2$ it gives each graph's own count. For $k=6$ these are the common decoded count $13$ at $s_1$ and the respective counts $15$ and $13$ at $s_2$. Repeating with the §5 pair prescribed at $s_2$ also exercises negative detector values on present edges at $s_1$. The decoder gives the true counts on both graphs of the 16 bounded-error audit pairs at their four replay frequencies.

The base manuscript supplies the physical model, the compression and inverse formulas, and the prescribed-frequency counterpair in §§1–3 and 5. The base text has SHA-256 `ac918a103f399a5c58f8e39504e114a0fda96a7c45fb1ca273e393bce2973f9a`. [Public source at the verified commit](https://github.com/the-omega-institute/trureturing-source-theories/blob/4672d7e105cfd4ffa6c270989421364ea24edacb/docs/develop/theory/METRIC_HIDDEN_BETTI_SENSOR_AND_FREQUENCY_COUNTS.md)

The bounded-error results use the local audited appendix and audit. The retained compression, fixed-graph probability, and fixed-prior adjacency lower bound use the local one-frequency proof and independent audit. The direct detector follows from the retained matrix identities above. The local source digests are SHA-256.

- Bounded-error Results appendix, `metric-hidden-betti-noise-20261201/Results appendix.txt` · `b7a2eacbf5105f3753f3fe7924bd85e28d25ec65c0bd9b05a766ffe3eb08fce0`
- Bounded-error audit, `metric-hidden-betti-noise-20261201/audit.txt` · `a75c1245a616052dbe6e883432ab3ef4b3496aef222ac8722adc825bf430b649`
- One-frequency proof, `metric-hidden-betti-randomized-one-frequency-20261201/proof.txt` · `8475d452a63e3c791dcf28e49499aa31684deb90dcc49e23723c5acf4d8cea18`
- One-frequency independent audit, `metric-hidden-betti-randomized-one-frequency-20261201/audit-result.txt` · `2665bfa44602f0b5adc6276545085efe63ad1c0f7cd7c10b127ea43cd422444c`

## 追加锚（本行以下为增补区）

## 10. Exact weighted-adjacency classes at one frequency

Keep the physical family and fixed measurements of §§1–2 and 9. Write $n=k-2\ge4$, $z=z(s)>d$, and $[A]$ for the weighted adjacency modulo the swap of the omitted labels $p,q$. A fiber at a prescribed $s>0$ means the set of all $[A]$ giving a specified full response on $O$.

### Theorem 10.1. Sharp parity-dependent count and physical attainment

For every prescribed positive frequency and every common calibration in §1, the maximum fiber size is

$$
M_n=
\begin{cases}
\tfrac12\binom{n}{n/2}, & n\text{ even},\\
\binom{n-1}{(n-3)/2}, & n\text{ odd}.
\end{cases}
$$

There is a fiber of size $M_n$ consisting entirely of strictly positive hidden adjacencies. Its reference adjacency can be held fixed as the prescribed frequency varies.

For reconstruction use the retained matrix $D$ of Theorem 9.4 with basis matrix $T$ and last direction $u=(e_p+e_q)/\sqrt2$. Equality of $D$ at the same $s$ determines equality of the full physical response, because $Q^{\mathsf T}TDT^{\mathsf T}Q=zI-F^{-1}$ gives $F$, and (2) recovers $G_{SS}$ while the entries involving ports are common. Set $w=D_{uu}$, $y_i=\sqrt2 D_{iu}$ and $a_i=\sqrt{(z+w)D_{ii}}$. For $c'_i=\pm a_i$ with a single value at zero, the only possible weights are

$$
A'_{pq}=w,\qquad
A'_{ip}=\frac{y_i+\sqrt2 c'_i}{2},\qquad
A'_{iq}=\frac{y_i-\sqrt2 c'_i}{2},\qquad
A'_{ij}=D_{ij}-\frac{c'_i c'_j}{z+w}\quad(i\ne j\text{ in }S).
$$

For physical data, $y_i\ge\sqrt2 a_i$ and $w+\tfrac12\sum_i y_i=d$. Thus the two omitted degrees equal $d$ exactly for balanced choices, $\sum_i c'_i=0$. Relative to a physical reference with signed column $c$, the sensor block changes by $(cc^{\mathsf T}-c'c'^{\mathsf T})/(z+w)$, which has zero diagonal and zero row sums by common squares and balance. The remaining test is nonnegativity of the sensor off-diagonal weights. Every passing choice gives the same $D$ by the Schur formula, and every physical candidate arises from the displayed weights. Swapping $p,q$ negates the column, and the two cross weights recover it, so the classes correspond exactly to passing sign vectors modulo global negation.

Let $m$ be the number of positive magnitudes. At $m=0$ the candidate is unique, and $m=1$ cannot balance. For $m\ge2$ the positive sign sets of balanced columns form an antichain of subsets of $[m]$, each having half the total weight. Complementation pairs them without fixed points. For $m=2r$, the events that a uniform random maximal chain visits the individual sets are disjoint. The probability of visiting a prescribed $j$-set is $1/\binom mj$, so there are at most $\binom{2r}{r}$ such sets before complement pairing.

For $m=2r+1$, take the smaller member of each pair to form an antichain $\mathcal A$ on levels at most $r$. Two disjoint members would exhaust the total weight with at most $2r$ labels, impossible with strictly positive magnitudes. Let $\mathcal U$ be the intersecting family of $r$-sets containing a member of $\mathcal A$. Whenever a random maximal chain visits $\mathcal A$, its $r$-set is in $\mathcal U$. Hence

$$
\frac{|\mathcal U|}{\binom mr}
\ \ge\sum_{I\in\mathcal A}\frac1{\binom m{|I|}}
\ \ge\frac{|\mathcal A|}{\binom mr}.
$$

In a cyclic placement of the $m$ labels, at most $r$ consecutive $r$-intervals can belong to $\mathcal U$. If one such interval starts at $0$, every other intersecting interval starts at $j$ or $j-r$ modulo $m$ for $1\le j\le r-1$. These two starts yield disjoint intervals, so each pair contributes at most one. Averaging over uniform placements gives $m|\mathcal U|/\binom mr\le r$, and hence $|\mathcal A|\le\binom{m-1}{r-1}$. This is the cyclic Erdős–Ko–Rado argument. For $r\ge1$ the successive ratios of the two formulas are $M_{2r+1}/M_{2r}=2r/(r+1)$ and $M_{2r+2}/M_{2r+1}=(2r+1)/r$. With $M_2=1$, every feasible support size gives at most $M_n$ candidates.

For even $n$, all magnitudes equal to one give the half-size subsets. For odd $n=2r+1$, use a doubled first magnitude and $2r$ unit magnitudes. The positive side of the representative containing the doubled label must add exactly $r-1$ unit labels. These choices give the asserted counts. Let $x_j$ denote the resulting balanced columns with first coordinate positive, one per class, and choose a reference $x_0$ from them. All have the same squares and entries of absolute value at most two.

Put $w=d/2$, $y_i=d/n$ and $c=t x_j$ for $0<t\le d/(8n)$. The weights to the omitted vertices are $(d/n\pm\sqrt2 t x_{j,i})/2>0$ and yield degree $d$ at both omitted labels. Let $B_0$ have zero diagonal and off-diagonal sensor weights $d/n$. At the prescribed $s$ use the sensor block

$$
B_j=B_0+\chi(s)(x_0x_0^{\mathsf T}-x_jx_j^{\mathsf T}),
\qquad \chi(s)=\frac{t^2}{z(s)+w}.
$$

The perturbation has zero diagonal and zero row sums and entries of magnitude at most $8\chi(s)\le 16t^2/(3d)\le d/(12n^2)$. Hence all sensor edges are positive and all degrees are $d$. The retained sensor block is the common $B_0+\chi(s)x_0x_0^{\mathsf T}$, and the remaining retained entries are common by construction. The $M_n$ distinct classes exhaust the fiber by the upper bound. The graph using $x_0$ always has sensor block $B_0$. These are actual conductivities with densities $\nu A_{ij}$ and with the common attachments and vertex parameters. The hidden edge count in this fiber is $\binom k2$, so it has one Betti value.

### Theorem 10.2. Exact one-frequency minimax error for every input-independent law

For any probability law $\mu$ on $s>0$, suppose the entire seed, including frequency selection, is independent of the graph. The infimum over measurable one-query protocols of law $\mu$ of the supremum over fixed physical inputs of the exact class error is $1-1/M_n$. The same value holds when the input space is restricted to strictly positive hidden adjacencies.

At each $s$ use the finite reconstruction list from Theorem 10.1. Enumerate signs in a fixed order with first nonzero coordinate positive and one choice when all coordinates vanish. Positive definiteness, square root domains, nonnegativity and the degree conditions are Borel tests, so the list and its size are Borel. With a default for invalid data, choose uniformly from the nonempty list using a fresh private uniform variable. The success probability conditional on $s$ and the input is at least $1/M_n$.

For the reverse bound let $\mathcal V$ be the real space of symmetric zero-diagonal sensor blocks with zero row sums. Its dimension $\ell=\binom n2-n$ is positive. Indeed a linear dependency among row-sum constraints would have coefficients $\alpha_i+\alpha_j=0$ for all $i\ne j$, which forces all coefficients to vanish. Let $L_0:\mathbb R^\ell\to\mathcal V$ be a Frobenius isometry and put $C=[-b_0,b_0]^\ell$, where $b_0=d/(4n\sqrt\ell)$. For each fixed $0<t\le d/(8n)$, choose $j$ uniformly over the $M_n$ classes and $y$ independently uniformly on $C$. Give the input the same cross weights as in Theorem 10.1 with column $t x_j$ and the sensor block $B_0+L_0y$. Every such graph is strictly positive since $\|L_0y\|_F\le d/(4n)$. This prior is fixed before the seed and works for every law $\mu$.

At $s$ the retained sensor block is $B_0+\chi(s)x_0x_0^{\mathsf T}+L_0(y+\delta_j(s))$ with

$$
\delta_j(s)=\chi(s)L_0^{-1}(x_jx_j^{\mathsf T}-x_0x_0^{\mathsf T}),
\qquad
\|\delta_j(s)\|_\infty\le \frac{16nt^2}{3d}=\varepsilon_t .
$$

The norm bound uses $\|x_jx_j^{\mathsf T}\|_F\le4n$. The shifts lie in the cube coordinates because the differences of outer products lie in $\mathcal V$. For $\varepsilon_t<b_0$, all shifted cubes contain $C_t=[-b_0+\varepsilon_t,b_0-\varepsilon_t]^\ell$. Fix a complete seed $r$ with query $s(r)$. For each $Y\in C_t$ the inputs indexed by $(j,Y-\delta_j(s(r)))$ give the same full observation, and the returned class succeeds on at most one. A randomized decoder can include its private draw in $r$, since canonical representatives for these finite swap orbits form a standard Borel space. If $e_j(r,y)$ denotes the error indicator, translation and summation give

$$
\frac{1}{M_n|C|}\sum_j\int_C e_j(r,y)\,dy
\ \ge\frac{1}{M_n|C|}\int_{C_t}\sum_j e_j(r,Y-\delta_j(s(r)))\,dY
\ \ge (1-1/M_n)(1-\varepsilon_t/b_0)^\ell .
$$

Assembly and inversion are continuous on these inputs, and class equality tests the two possible labelings, so the integrand is jointly measurable. Tonelli under the independent product of seed and input laws identifies the averaged left side with a prior average of fixed-input error probabilities. Their supremum dominates it for every sufficiently small $t>0$. Letting $t\downarrow0$ gives the claimed error. The limit is a bound on the supremum, and each prior used in the argument is strictly positive and independent of the seed. In comparison, Theorem 9.4 recovers Betti almost surely for each fixed graph under every atomless law. Two distinct exact frequencies recover the weighted class by Lemma 3.1.

### Theorem 10.3. Hardness of counting and deciding a second class

With $n$ variable, counting all physical classes compatible with a full exact response is #P-hard under a polynomial-time metric reduction using one count. With one compatible class supplied, counting the other classes is #P-hard by a parsimonious reduction and deciding whether there is a second is NP-hard by a many-one reduction. The reduction produces fibers in which all hidden adjacencies are strictly positive and rational, at the fixed physical frequency $s_0=(\log 2)^2$ in the calibration below. The full response has a rational encoding of polynomial bit size in a fixed known unit.

Start with indexed positive binary integers $a_1,\ldots,a_m$, total $U$, and $1\le T_0\le U$. Add a distinct index of weight $T_0$ so the augmented total is $W=U+T_0$. Add two anchor labels of weights $B=2W+1$ and $C=B+W-2T_0$. Then $C\ge B>2W$. In the resulting $n=m+3$ labels the half-weight is $B+U$. Each balanced sign class has a unique representative positive on the designated $B$ label. Its positive side cannot contain the $C$ label, so it selects augmented indices of total $U$. Their complement in the augmented list has weight $T_0$. Such a complement either is the new singleton of weight $T_0$, which gives a known class $x_0$, or gives a subset sum on the original labels. This bijection also works when anchor weights coincide, since the labels are distinct.

Fix $\lambda_0=\log 2$. Use one port with a unit attachment of conductivity and density one to each hidden vertex, zero grounds, $d=\nu=1$, and the fixed capacity $1/\lambda_0$ at every vertex. Let $K_{\rm cond}$ be the full conductivity adjacency including the attachments. The rational scaled vertex matrix and the exact encoded full response are

$$
N=\frac{M(s_0)}{\lambda_0}
 = I+\frac53\operatorname{diag}(K_{\rm cond}\mathbf 1)-\frac43 K_{\rm cond},
\qquad
G_{\rm scaled}=\lambda_0 G_A(s_0)=(N^{-1})_{O,O}.
$$

Indeed $s_0/\lambda_0=\lambda_0$, and the unit density-to-conductivity ratio on every edge gives $\coth\lambda_0=5/3$ and $\operatorname{csch}\lambda_0=4/3$. The hidden diagonal of $N$ is $13/3$ with off-diagonal coefficient $-4/3$, giving $z=13/4$. The scale and the transcendental capacity are fixed exactly and are independent of the input. The edges, their lengths and densities, the grounds, and the scaled response have rational encodings.

Let $P$ be the largest of the integer weights, $\eta=1/(4nP)$, $w=1/2$ and $g_0=\eta^2/(2(z+w))=2\eta^2/15$. For every balanced representative $x$ positive on the $B$ label use

$$
A_{pq}=\tfrac12,\qquad
A_{ip}=\frac{1/n+\eta x_i}{2},\qquad
A_{iq}=\frac{1/n-\eta x_i}{2},\qquad
A_{ij}=\frac1n+g_0(x_{0,i}x_{0,j}-x_i x_j)\quad(i\ne j\text{ in }S).
$$

The links to $p,q$ are at least $3/(8n)$, and the sensor entries differ from $1/n$ by at most $2g_0P^2=1/(60n^2)$. Balance and common squares give degree one at every hidden vertex as in Theorem 10.1. The signed column is $\eta x/\sqrt2$, so the Schur correction on the sensors is $g_0xx^{\mathsf T}$. It cancels the change in the sensor block and all the other entries of $D$ are common. The reconstruction proof in Theorem 10.1 exhausts every compatible real adjacency via these signs. Hence all compatible classes have the same complete hidden support, so Betti is constant throughout the fiber.

The reduction builds only the reference $A_0$ from $x_0$, whose denominators divide $8nP$. The matrix $Z=24nP N$ for this reference is integral, nonsingular, of order $n+3$, and has entries bounded in magnitude by $O(n^2P)$. Hadamard's bound gives $O(n(\log n+\log P))$ bits for its determinants and cofactors. Fraction-free elimination computes the scaled response as the appropriate submatrix of $24nP\operatorname{adj}(Z)/\det Z$ in polynomial time. All anchor weights have polynomial bit length, and the denominators of every realized adjacency divide $120n^2P^2$.

For completeness, indexed #SUBSET-SUM with these restrictions is #P-hard parsimoniously. Encode a polynomial verifier circuit as a CNF with at most three literals per clause, with one variable for each gate, clauses for its equivalence to its inputs, and a unit clause forcing acceptance. Each witness has exactly one possible extension to the gate values. For each formula variable make two integers indexed by truth values, with digit $1$ in its own decimal column and, in each clause column, the number of literal occurrences made true by that value. Give each clause two additional integers with a single nonzero digit $1$ or $2$ in that clause column. Target digit $1$ in each variable column and $4$ in each clause column. There are no carries even in the sum of the whole list, since the respective totals are at most $2$ and $6$. A target subset chooses one truth value per variable. With $j$ true literal occurrences in a clause, the slack sum $4-j$ is representable exactly once for $j=1,2,3$ and is unavailable for $j=0$. The nonempty clauses ensure the target is at most the total digitwise. A forced variable can ensure there is at least one variable. The integers have polynomial binary length, and the same reduction gives NP-hardness of subset existence.

Therefore the count including the known class is $1+\#\mathrm{SUBSET\text{-}SUM}(a,T_0)$ and the count excluding it is exactly $\#\mathrm{SUBSET\text{-}SUM}(a,T_0)$. Subtracting one from a single call gives the metric reduction for the total. Testing for a second class tests existence of an original solution. Supplying the rational reference preserves the hardness, and omitting it gives the response-only promise versions.

In this unit-ratio calibration the fixed capacity matters. With rational positive capacities $m_i$ and rational grounds $g_i$, the scaled matrix would have the form $H(\lambda_0)$ with

$$
H(X)=X\operatorname{diag}(m)+\tfrac53\operatorname{diag}(K_{\rm cond}\mathbf 1)
      -\tfrac43 K_{\rm cond}+X^{-1}\operatorname{diag}(g).
$$

For a port $o$ and measured sensor $i$ its conductivity $K_{{\rm cond},oi}$ is positive. The ratio $(H(X)^{-1})_{oi}/(H(X)^{-1})_{oo}$ has leading term $4K_{{\rm cond},oi}/(3m_i X)$ at infinity, by expanding the inverse about $X\operatorname{diag}(m)$. It is a nonconstant rational function with rational coefficients, defined at $\lambda_0$ by positive definiteness. Its value there is irrational because $\lambda_0$ is transcendental by Lindemann's theorem. Indeed a rational value would give a nonzero polynomial over the rationals vanishing at $\lambda_0$. A scalar change of units preserves the ratio.

## 11. Gaussian observations at the same fixed sensors

Use $N$ queries and keep $n=k-2$ for the sensor count. At frequency $s_j>0$ the reply is $Y_j=G_A(s_j)+\sigma E_j$, where all $M=|O|^2$ ordered entries of each $E_j$ are independent standard normals and the matrices are independent between queries. In particular the two copies of an off-diagonal mean have independent noise. The protocol has an input-independent seed, knows $\sigma$, and selects $s_j$ from the seed and past replies, before its fresh noise. Let $r_N=\sigma/\sqrt N$ and let $X_\gamma$ denote graphs with all positive hidden weights at least $\gamma$, including the full parameter space at $\gamma=0$. Use the quotient Frobenius distance $\rho(A,A')$ of §9 for expected adjacency loss. Betti risk is the probability of an incorrect integer, with the prescribed floor available to the estimator.

### Theorem 11.1. Exact binary Gaussian comparison

For two fixed inputs write $\mu_i(s)=\operatorname{vec}G_{A_i}(s)$, $\Delta_s=\mu_1(s)-\mu_0(s)$, and $\Delta_* =\sup_{s>0}\|\Delta_s\|_2$. For $\sigma>0$ the transcript laws with the seed included satisfy

$$
D_{\rm KL}(P_0\Vert P_1)=\frac{1}{2\sigma^2}\mathbb E_0
    \sum_{j=1}^N\|\Delta_{s_j}\|_2^2.
$$

The chain rule gives the identity since the seed has a common law and the same query rule selects the same $s_j$ at a given history. Conditional on that history the two reply distributions are normal with common covariance $\sigma^2 I$. The transcript may include the queries since they are functions of the seed and replies. Omitting the seed gives the corresponding upper bound by data processing.

If $0<\Delta_*<\infty$, the experiment of $N$ independent scalar normals with means $\pm\Delta_*/2$ and variance $\sigma^2$ Blackwell-dominates every adaptive transcript for the pair. Given the scalar data $X_j$ and fresh independent standard normal vectors $Z_j$, run the protocol with its own seed and generate its replies in sequence by

$$
\operatorname{vec}Y_j=
 \frac{\mu_1(s_j)+\mu_0(s_j)}2+u_jX_j
 +\sigma(I-u_ju_j^{\mathsf T})^{1/2}Z_j,qquad
 u_j=\Delta_{s_j}/\Delta_* .
$$

The square root exists and is a continuous function of the positive semidefinite matrix. Conditional on the simulated history the mean is $\mu_i(s_j)$ under input $i$, and the covariance is $\sigma^2 I$. Thus the same randomized simulation produces the respective transcripts under both inputs. The equal-prior likelihood ratio test for the scalar experiment uses the sign of the sum and has equal type errors $\Phi(-\sqrt N\Delta_* /(2\sigma))$. Consequently this is a lower bound on the larger of the two errors of any adaptive test. Repeating a fixed $s$ gives the exact balanced error $\Phi(-\sqrt N\|\Delta_s\|_2/(2\sigma))$ by projection in the direction of $\Delta_s$, with random guessing at zero separation. Taking a sequence of frequencies with separation approaching $\Delta_*$ gives the exact binary minimax infimum

$$
\inf_{\rm protocols}\max_{i=0,1}P_i(\mathrm{error})=\Phi(-\sqrt N\Delta_* /(2\sigma)).
$$

At $\Delta_*=0$ it is $1/2$. For the physical pair of Lemma 9.3, with parameter denoted here by $g_*>0$ in place of that lemma's $\gamma$, the response difference is a scalar multiple of $t_0t_0^{\mathsf T}$ with $\|t_0\|_2=1$. Thus the Frobenius separation is twice the entrywise maximum there. With the eigenvalues and $a_0=d+L$ of that lemma,

$$
\Delta_*=
 \frac{4g_*^2}{(a_0-\lambda)\big((a_0-\lambda)(a_0-e)-4g_*^2\big)}
 \ le\frac{4g_*^2}{L^3}.
$$

The Frobenius separation is strictly decreasing on positive frequencies and attains its supremum in the limit $s\downarrow0$. The two physical inputs are fixed before the seed. The bounded-error midpoint pair of §9 remains the pre-seed construction for that separate error model.

### Theorem 11.2. Two-frequency Gaussian minimax rates

For $N\ge2$ the minimax expected adjacency loss is of order $\min\{d,\sqrt{r_N}\}$, with positive comparison constants depending only on the fixed calibration and $k$. For $0<\gamma\le d/2$ and $\sigma>0$ the minimax Betti error $R_\beta$ over $X_\gamma$ satisfies

$$
\Phi(-c_1\gamma^2/r_N)\le R_\beta(N,\sigma,\gamma)
     \le \min\{1,c_2\exp(-c_3\gamma^4/r_N^2)\}
$$

for positive constants of the same dependence. As $N\gamma^4/\sigma^2$ grows, the error is $\exp[-\Theta(N\gamma^4/\sigma^2)]$. Two fixed positive frequencies attain the upper bounds. They give exact recovery at $\sigma=0$, even on $X_0$. At positive noise and $\gamma=0$ the finite-query worst-case Betti error is at least $1/2$. For $d/2<\gamma\le d$, every nonempty class has constant Betti number since each vertex belongs to one hidden edge of weight $d$. This requires even $k$, and $X_\gamma$ is empty for $\gamma>d$.

Use $N_1=\lfloor N/2\rfloor$, $N_2=N-N_1$ samples at two fixed distinct frequencies and average each group. The largest absolute entrywise noise $E_*$ among the two averages has distribution and expectation

$$
\Pr(E_*\le t)=\prod_{i=1}^2[1-2\Phi(-t\sqrt{N_i}/\sigma)]^M\quad(t\ge0),
\qquad \mathbb E E_*\le C r_N .
$$

The expectation uses $N_i\ge N/3$ and the expected maximum of $2M$ absolute standard normals. For any tolerance $\varepsilon>0$, take a finite $\varepsilon$-net of the compact physical two-frequency response image in the maximum entry norm. Retain a physical representative per point and choose the nearest point to the averages with deterministic tie breaking. This Borel fit gives a physical response within $2E_*+\varepsilon$ of the true pair. By Lemma 9.2, its quotient error is at most $H_0\sqrt{2E_*+\varepsilon}$ for some $H_0>0$. Taking $\varepsilon=r_N$ and applying Jensen's inequality gives the adjacency upper rate, with saturation from the diameter $\sqrt{2k}d$. For Betti choose $\varepsilon=\gamma^2/(48H_0^2)$ and threshold fitted edges at $\gamma/2$. On $E_*\le\varepsilon$ the quotient error is at most $\gamma/4$, giving exact support up to the omitted swap. The displayed distribution and the Gaussian union bound give an error at most $\min\{1,4M\exp[-N\varepsilon^2/(6\sigma^2)]\}$. At $\sigma=0$ the exact inverse of Lemmas 3.1 and 9.2 supplies a Borel representative and its true support.

For the adjacency lower bound use the pair of Lemma 9.3 with $g_*=\min\{d/[3(k-3)],c\sqrt{r_N}\}$ at any fixed $c>0$. Then $\Delta_* /(2r_N)\le2c^2/L^3$ and the pair's quotient separation is $2\sqrt2 g_*$. Choosing the closer class to an adjacency estimate gives a binary test. On an error of this test the metric loss is at least half the separation by the triangle inequality, so Theorem 11.1 gives the claimed lower order. For Betti take $g_*=\gamma$ when $0<\gamma\le d/[3(k-3)]$. An incorrect binary decision from a Betti estimate is possible only when the estimate is incorrect because the values for the two inputs are distinct. Theorem 11.1 bounds the error below by $\Phi(-2\gamma^2/(L^3r_N))$. At $\gamma=0$ the same inequality with $g_*\downarrow0$ gives the stated lower bound.

For the remaining range up to $d/2$, take a pair in $X_{d/2}$ with distinct support counts. For even $k$ compare a perfect matching to a four-cycle with a matching on the remaining vertices. For odd $k$ compare a triangle with a matching to a five-cycle with a matching. Set cycle weights to $d/2$ and matching weights to $d$. The two counts differ in each case and all degrees equal $d$. On the common constant and port subspace the responses cancel. On the complementary subspace the inverse difference identity followed by compression bounds their separation by $b(s)\|A-A'\|_F/(a(s)-b(s)d)^2\le\sqrt{2k}d/L^2$. This is at most $C\gamma^2$ on the remaining range, with a constant depending on $k,d,L$. The binary formula and elementary Gaussian tail bounds complete the comparison. All lower-bound pairs depend only on the calibration and risk parameters and are fixed before any protocol seed.

### Proposition 11.3. Confidence from one independent random frequency repeated

Fix a nondegenerate compact interval $I=[z_-,z_+]\subset(d+L,\infty)$ and independently draw $Z$ uniformly on $I$. Repeat $s=z^{-1}(Z)$ at all $N\ge1$ queries. For $\sigma>0$, $0<\gamma\le d$ and nonempty $X_\gamma$, this design has a Betti estimator with uniform error at most

$$
C\min\{1,(r_N/\gamma^2)\sqrt{\log(e+\gamma^2/r_N)}\}.
$$

For every such $I$ and all sufficiently small $\gamma>0$, the same design has worst-case Betti error at least $c\min\{1,r_N/\gamma\}$. The constants may depend on the calibration and $I$. Thus at fixed such $\gamma$ and fixed positive $\sigma$ this design has at most a polynomial confidence improvement with $N$, while two frequencies give exponential improvement. The sharp dependence on the margin and the logarithmic factor in the upper bound remains open. In the noiseless case one draw recovers Betti almost surely separately for each fixed graph, by Theorem 9.4.

In the retained coordinates of Theorem 9.4, a sensor pair has detector $H_{ij}=D_{ij}^2-D_{ii}D_{jj}$. It vanishes identically on an absent edge. On a positive edge it equals $A_{ij}^2(Z-z_*)/(Z+w)$ where $z_*=-w-2c_ic_j/A_{ij}$. On $X_\gamma$ the event $|H_{ij}|\le t$ is contained in the interval of radius $(z_++d)t/\gamma^2$ about $z_*$, so its probability is at most $\min\{1,2(z_++d)t/(|I|\gamma^2)\}$. The omitted edge weight $w$ and the cross-link statistics $S_i=\sqrt2 D_{iu}$ and $P_i=S_i^2-2(Z+w)D_{ii}=4A_{ip}A_{iq}$ have positive margins $\gamma,\gamma,4\gamma^2$ respectively.

Average the noisy replies, symmetrize the sensor block, and form $F_{\rm raw}$ by the affine map (2). Project in Frobenius norm onto the closed convex set $(z_++d)^{-1}I_{n}\preceq F\preceq(z_--d)^{-1}I_n$, which contains the true $F$. This continuous spectral clipping and the symmetrization are nonexpansive. With $E$ the largest absolute entry of the raw mean noise, the projected $F$ is within $C E$ of the truth in Frobenius norm. Both projected and physical matrices have uniformly bounded inverses. The inverse difference identity gives the same bound for the inverses, and hence for $\widehat D$ using the affine formula of Theorem 9.4 in $F^{-1}$. The retained matrices stay in a fixed bounded set, so the polynomial plug-in statistics $\widehat w,\widehat S_i,\widehat P_i,\widehat H_{ij}$ have absolute errors at most $L_1 E$ for a fixed $L_1>0$.

Choose $0<\tau\le\min\{1,1/(4d)\}\gamma^2$ and count sensor edges with $|\widehat H_{ij}|>\tau$. Use the thresholds $\gamma/2,\gamma/2,2\gamma^2$ for $\widehat w,\widehat S_i,\widehat P_i$. On $E\le\tau/L_1$, these last three tests are correct, absent sensor edges are rejected, and present sensor edges pass whenever $|H_{ij}|>2\tau$. The Gaussian tail of $E$ and the union bound for the detector sublevel events give error at most

$$
\min\{1,1-[1-2\Phi(-\tau/(L_1r_N))]^M+C\tau/\gamma^2\}.
$$

For sufficiently small $r_N/\gamma^2$, take $\tau=L_1r_N\sqrt{2\log(2M\gamma^2/r_N)}$, which satisfies the threshold constraint and bounds the Gaussian term by $r_N/\gamma^2$. The bound by one covers larger ratios with a fixed change of constant. All operations are Borel.

For the lower bound fix $z_0$ in the interior of $I$ before drawing $Z$. Use the four special sensors and the sign columns $\xi,\eta$ of Theorem 9.5, with $H=\xi\xi^{\mathsf T}-\eta\eta^{\mathsf T}$, $w=d/2$, $u_0=d/4$, and the same completion off those sensors. Let $\delta$ be the total completion weight incident to each special sensor. Set $t^2=\gamma(z_0+w)/2$. For small enough $\gamma$, $t\le d/16$. In the $\xi$ graph set pairs $13,24$ to weight $\gamma$ and pairs $12,34,14,23$ to $(d-u_0-\delta-\gamma)/2$. In the $\eta$ graph add $(\gamma/2)H$ to the special block. The special rows keep the same degree since $H$ has zero row sums. The change removes $13,24$ and increases $12,34$ by $\gamma$, so the Betti values differ by two. The cross links, positive completion edges and surviving special pairs are bounded below by positive constants as $\gamma\downarrow0$. Both graphs therefore belong to $X_\gamma$ for small enough $\gamma$.

By the retained matrix formula their difference is zero outside the special sensor block, where it is $(\gamma/2)[(Z-z_0)/(Z+w)]H$. Recover $F^{-1}$ by compression of this difference, apply the inverse difference identity, and recover the physical response via (2). The bounds on $F$ and the positive minimum of $b(s)$ on the compact frequency interval give $\|G_\eta(s)-G_\xi(s)\|_F\le C\gamma|Z-z_0|$. Conditional on $Z$, the optimal equal-prior error for the fixed pair is $\Phi(-\|G_\eta(s)-G_\xi(s)\|_F/(2r_N))$. Its average over $I$ is bounded below by $c\min\{1,r_N/\gamma\}$ by integrating over a subinterval centered at $z_0$ of length proportional to $\min\{1,r_N/\gamma\}$. The same lower bound holds for worst-case Betti error. The pair depends on $I$ and the floor, and is fixed before the draw.

For adjacency, the same prior from Theorem 9.5 also bounds expected loss for every input-independent repeated single-frequency law, including a single query. The two sign families with $t=d/16$ have quotient distance at least $4t$ between any two inputs in different families, because the Frobenius distance contributed just by the $p,q$ cross blocks is $\sqrt2\min\{\|t\xi-t\eta\|_2,\|t\xi+t\eta\|_2\}=4t$. On the translated overlap of relative length at least $47/48$ the full responses agree at the selected frequency, so their noisy repetition laws agree there as well. The triangle inequality gives sum of expected losses at least $4t$ on each paired input. Integrating over the overlap and the independent seed yields worst-case expected loss at least $(47/48)2t$, including at zero noise. The physical diameter supplies the order-$d$ upper bound.

## 12. Source attribution and verification for §§10–11

The common model, inverse, physical separation pair and two-family prior are from the manuscript through §9. [Theory #178](https://github.com/the-omega-institute/trureturing-source-theories/pull/178)

The chain and cyclic arguments use the classical antichain and intersection bounds. The complexity proof gives a count-preserving verifier-to-subset-sum construction. The exact response construction uses integer-preserving elimination and the rationality observation uses Lindemann's theorem. [Sperner](https://doi.org/10.1007/BF01171114) · [Erdős–Ko–Rado](https://doi.org/10.1093/qmath/12.1.313) · [Katona](https://doi.org/10.1016/0095-8956(72)90054-8) · [Valiant](https://doi.org/10.1137/0208032) · [Cook](https://doi.org/10.1145/800157.805047) · [Karp](https://doi.org/10.1007/978-1-4684-2001-2_9) · [Bareiss](https://doi.org/10.1090/S0025-5718-1968-0226829-0) · [Lindemann](https://doi.org/10.1007/BF01446522)

The candidate-count audit enumerated extremizers for $4\le n\le12$, checked the bound on 1,996 multisets of magnitudes, and verified full responses by exact rational elimination on the two frequency-specific families for $4\le n\le9$. It also replayed 210 anchor instances with 526 adjacency classes, including equal anchor weights and zero original solutions. The separate Gaussian checks covered 12 physical quadratic pairs at four frequencies each and eight sign pairs, including degree and margin tests, full physical responses, the two-frequency inverse, and detector and cross-link formulas. The Gaussian checks also exercised the adaptive relative entropy and detector sublevel formulas. The displayed arguments establish the uniform bounds and exact minimax statements.

The retained local proof inputs have the following SHA-256 digests.

- `exact-candidate-count-proof.txt` · `b63f233225f6bb98ad07ccc295c3a7ccda634cb247cc50c5f4a1ac07e003d0e4`
- `candidate-count-audit.txt` · `3a04f833c0a6356066e5f15b165bcc380dcca1a510f66a95f571ee7fc8b4e388`
- `candidate-count-audit-result.txt` · `363511bc3260120f5e9286d7743ea8e935c09e1b3ed142671aaf7d0281c81139`
- `gaussian-proof.txt` · `b712e100cb1758a03b216f1e64bbf7cadd924922b5c81b2eb2101a7c13bcf3b0`
- `gaussian-result.txt` · `df208a35e1842d5dcf1acb97fa05804d1be2fe2741d45f2e4cf7191ad66694ad`

## 追加锚（本行以下为增补区）

## 13. One repeated frequency with Gaussian noise

Use the calibrated positive-capacity graph family of §§1–2 with $k\ge6$, known hidden weighted degree $d>0$, and exactly $k-2$ fixed named hidden sensors $S$. Write $p,q$ for the omitted hidden labels and $O$ for the ports and $S$ together. The physical graph remains connected through the attachments. Its first Betti number $\beta(A)$ is a common known constant plus the number of positive unordered hidden pairs. Let $X_\gamma$ be the class with every positive hidden edge weight at least $\gamma$.

The design draws one positive Laplace frequency independently of the graph and noise, reveals it, and repeats it $N\ge1$ times at the same measured labels. Each reply adds independent $\mathcal N(0,\sigma^2)$ noise on every ordered entry of the full physical response $G_A(s)=(M_s^{-1})_{O,O}$. Set $\rho=\sigma/\sqrt N$ and $M=|O|^2$. For $\rho>0$ the conditional experiment is equivalent to observing the vectorized sample mean with covariance $\rho^2 I_M$. An orthogonal transformation across repetitions has the scaled mean as its first coordinate and independent centered Gaussian residuals whose law is common to all graphs. Hence the residuals can be simulated from the mean experiment. Decoder randomization is allowed. Additional seed information independent of graph and noise adds only such randomization conditional on the frequency.

Write $R_\mu(\rho,\gamma)$ for the infimum over decoders of the worst-case error probability for Betti over $X_\gamma$ when the transformed frequency $Z=z(s)$ has law $\mu$. Let $R_*(\rho,\gamma)$ be the infimum of $R_\mu$ over atomless laws on the physical $z$ range. The design may depend on $\gamma,\rho$ and the calibration. Define

$$
f(r)=\min\{1,r\sqrt{\log(e+1/r)}\},\qquad
H_\gamma=\frac{\gamma^4}{\log^2(e+d/\gamma)}.
$$

### Lemma 13.1. Full physical and retained separations

In the calibrated family the physical $z$ range is $(z_b,\infty)$, where $z_b=d+L$ and $L>0$ is the hidden ground conductance plus the sum of the attachment conductivities at one hidden vertex. For $z$ in this range and graph pairs with degree $d$, let $D_A(z)$ be the retained Schur adjacency of Theorem 9.4. Then

$$
\begin{aligned}
\|G_A(s(z))-G_B(s(z))\|_F
&\asymp \frac{\|D_A(z)-D_B(z)\|_F}{a(z)z},\\
a(z)&\asymp [1+\log(z/z_b)]^2,\\
\|G_A(s(z))-G_B(s(z))\|_F
&\le L^{-2}\|A-B\|_F .
\end{aligned}
$$

Here and below the comparison constants may depend on the fixed calibration and $k$. They are uniform in $z$ and the graph pair.

Indeed, write $x=\sqrt{\nu s}$, $b=x\,\mathrm{csch}\,x$, and $a=sm+g+D_{\mathrm{att}}(s)+d x\coth x$ with the common attachment diagonal $D_{\mathrm{att}}$. The exact flux formula in §2 makes each attachment diagonal term a positive multiple of the corresponding $\theta\coth\theta$. Since this function increases and $b$ decreases, $z=a/b$ increases continuously from $z_b$ to infinity. Also $0<b\le1$ and $a-bd=sm+g+D_{\mathrm{att}}(s)+d x\tanh(x/2)\ge L$. As $x$ tends to infinity, $a=(m/\nu)x^2+O(x+1)$ because the hidden vertex capacity $m$ is positive, and $b\sim2x e^{-x}$. Thus $\log z\sim x$. Together with continuity and the positive limit of $a$ at $z_b$, this gives the estimate on $a(z)$.

Let $h=\mathbf 1/\sqrt{k}$, $v=(e_p-e_q)/\sqrt2$ and $u=(e_p+e_q)/\sqrt2$. Let the columns of $T$ be $(e_i)_{i\in S},u$, and let $Q$ have orthonormal columns spanning $h^\perp\cap v^\perp$ within the hidden space. The ports and $h$ form a common reducing subspace, so the entries involving a port cancel in differences. On $h^\perp$ the physical inverse is $b^{-1}(zI-A|_{h^\perp})^{-1}$. Its normalized $Q$ compression $F_A$ is obtained from the sensor block by

$$
F_A=b R^{-\mathsf T}\bigl(G_{A,SS}-(\alpha(s)/k)\mathbf 1\mathbf 1^{\mathsf T}\bigr)R^{-1},
$$

where $R$ has columns $Q^{\mathsf T}(e_i-h/\sqrt{k})$ and $\alpha(s)$ is the common inverse entry in the $h$ direction. The eigenvalues of $R^{\mathsf T}R=I-\mathbf1\mathbf1^{\mathsf T}/k$ are $1$ and $2/k$. With $w=A_{pq}$ and $c=T^{\mathsf T}Av$, eliminating $v$ from $zI-A$ gives

$$
D_A=T^{\mathsf T}AT+\frac{cc^{\mathsf T}}{z+w}
=T^{\mathsf T}\bigl[d hh^{\mathsf T}+Q(zI-F_A^{-1})Q^{\mathsf T}\bigr]T.
$$

The common $h$ term cancels, so $\|D_A-D_B\|_F=\|F_B^{-1}-F_A^{-1}\|_F$. The eigenvalues of $F_A$ lie in $[(z+d)^{-1},(z-d)^{-1}]$ since $\|A\|_{\rm op}=d$. Both endpoints are comparable to $1/z$ since $z_b>d$. Multiplying the inverse difference on the left and right by $F_A,F_B$ and transforming back with $R$ and $1/b$ yields the factor $1/(bz^2)=1/(az)$. This holds even when the common inverse entry diverges at zero frequency. Finally, the resolvent identity on the common reducing complement and compression to $O$ bound the raw difference by $b\|A-B\|_F/(a-bd)^2$, giving the uniform Lipschitz bound.

## 14. Sharp risk on a compact frequency interval

### Theorem 14.1. Compact one-frequency minimax rate

For each fixed nondegenerate compact $I\subset(z_b,\infty)$, there is $\gamma_I>0$ such that, for all $0<\gamma\le\gamma_I$ and $\rho>0$,

$$
R_{\mathrm{Unif}(I)}(\rho,\gamma)\asymp_I
f(\rho/\gamma^2)
=\min\left\{1,\frac{\rho}{\gamma^2}\sqrt{\log(e+\gamma^2/\rho)}\right\}.
$$

For every law supported on $I$ the same lower bound holds with one constant depending on $I$ and the calibration. Thus the square root of the logarithm is necessary even when the atomless law is optimized on $I$. At zero noise any atomless law recovers Betti almost surely for each fixed graph, including on $X_0$.

For the upper bound reuse the detectors of Proposition 11.3. In the retained coordinates, $c_u=0$, $c_i=(A_{ip}-A_{iq})/\sqrt2$, and

$$
D_{uu}=w,\qquad
S_i=\sqrt2 D_{iu}=A_{ip}+A_{iq},\qquad
P_i=S_i^2-2(z+w)D_{ii}=4A_{ip}A_{iq}.
$$

Count $pq$ by $\mathbf 1_{\{w>0\}}$ and the cross edges at sensor $i$ by $\mathbf 1_{\{S_i>0\}}+\mathbf 1_{\{P_i>0\}}$. The positive gaps for $w,S_i,P_i$ are $\gamma,\gamma,4\gamma^2$. For sensed $i\ne j$ use $H_{ij}=D_{ij}^2-D_{ii}D_{jj}$. This vanishes on an absent edge. On a present edge it is $A_{ij}^2(z-z_*)/(z+w)$ with $z_*=-w-2c_ic_j/A_{ij}$. Thus for $Z$ uniform on $I=[z_-,z_+]$, the sublevel event $|H_{ij}|\le t$ for a present edge has probability at most $2(z_++d)t/(|I|\gamma^2)$.

Symmetrize the sensor mean, form $F$ by the affine map in Lemma 13.1 and project it in Frobenius norm onto the closed convex spectral band $[(z_++d)^{-1},(z_--d)^{-1}]$. The true $F$ belongs to that band, and inversion there is uniformly Lipschitz. The plug-in errors in $w,S_i,P_i,H_{ij}$ are therefore bounded by $K E$, with $E$ the largest absolute raw mean noise entry and $K$ uniform on $I$. Use thresholds $\gamma/2,\gamma/2,2\gamma^2$ for the first three detectors and test $|\widehat H_{ij}|>\tau$ for sensed edges. If $0<\tau\le c\gamma^2$ for a sufficiently small $c$ and $E\le\tau/K$, only present sensed edges with $|H_{ij}|\le2\tau$ can be misclassified. A union bound gives error at most $2M\exp[-\tau^2/(2K^2\rho^2)]+C_I\tau/\gamma^2$. For small $\rho/\gamma^2$ take $\tau=K\rho\sqrt{2\log(\gamma^2/\rho)}$. For larger ratios the bound by one suffices. With zero noise, strict tests at zero are correct except at finitely many frequencies for each graph. This also proves the pointwise assertion on $X_0$.

For the lower bound, use the graph prior of Lemma 14.2 on each of the finitely many half-open dyadic bands $[2^jz_b,2^{j+1}z_b)$ meeting $I$. Decrease $\gamma_I$ so every needed band is admissible and mix their priors with equal weights before the frequency draw. At any $z\in I$, every decoder incurs conditional prior error at least the error for the component covering $z$, times its fixed prior mass. The function $f$ is nondecreasing. Its unsaturated part has derivative $\sqrt{\log(e+1/r)}-[2(er+1)\sqrt{\log(e+1/r)}]^{-1}>0$. The lemma thus gives a lower bound proportional to $f(\rho/\gamma^2)$ at every $z\in I$. Averaging over any law on $I$ and bounding worst-case error below by prior error proves the result.

### Lemma 14.2. Continuous graph prior on a frequency band

Put $a_c=d/16$. For sufficiently small $0<\gamma\le\gamma_0$, and $z_b\le U\le a_c^2/(4\gamma)$, there is a single prior on $X_\gamma$ chosen before the seed and independent of $\rho$. At every physical $z\in[U,2U]$, its conditional Bayes Betti error is at least $c f(\rho[1+\log(U/z_b)]^2/\gamma^2)$ for a constant $c>0$ independent of $U,\rho,\gamma$.

Use four special sensed labels $1,2,3,4$. Set $w=d/2$ and give each special row total weight $u_0=d/4$ to $p,q$. All other sensed rows have zero cross weight to $p,q$. With no extra sensor the completion is empty. With one extra sensor join it to all four special labels at weight $d/4$, and with at least two extras put a separate weighted degree $d$ clique on the extras. Write $\delta=d/4$ in the one-extra case and $\delta=0$ otherwise. Define $\ell=(1,-1,0,0)^{\mathsf T}$, $j=(0,0,1,-1)^{\mathsf T}$ and $J=\ell j^{\mathsf T}+j\ell^{\mathsf T}$ on the special labels, extended by zero. The matrix $J$ has zero diagonal and row sums. Its positive entries on unordered pairs are $13,24$, and its negative entries are $14,23$. The base block has weight $B_0=(d-u_0-\delta)/2$ on $12,34,14,23$ and zero on $13,24$.

Family 0 uses the base block and $c=a_c\ell+t j$. Family 1 adds $\lambda J$ to the block and uses $c=a_c\ell-t'j$. The cross weights in each special row are $(u_0\pm\sqrt2 c_i)/2$. They sum to $u_0$ and the cross differences sum to zero across the special rows. The degree of each omitted label is $w+2u_0=d$, and the degree of each special sensor is $2B_0+u_0+\delta=d$. The completion gives degree $d$ on the other rows. For $0<t,t'\le a_c$ all eight special cross weights are at least $d/8-a_c/\sqrt2>0$. If $\gamma\le\lambda\le 8\gamma$ and $9\gamma\le B_0$, the reduced edges still meet the floor. Choose $\gamma_0$ also below the fixed positive cross, completion and $pq$ weights. Family 1 gains exactly two edges, so its physical Betti number is two greater.

Set $T_0=\gamma U/a_c$ and give the two families equal mass. In family 0 take $x_0$ uniform on $[2,3]$ and $t=T_0 x_0$. In family 1 take $x_1$ and $y$ independently uniform on $[1,4]$ and $[1,8]$ respectively, and set $t'=T_0x_1$, $\lambda=\gamma y$. The bound on $U$ ensures $4T_0\le a_c$.

At the realized $z$, reveal also the coefficient of $J$ in the retained adjacency after subtracting the common retained block and the common $\ell\ell^{\mathsf T}$ term, scaled by $(z+w)/(a_cT_0)$. Denote it by $V$. The Schur formula gives

$$
V=x_0\quad\text{in family 0},\qquad
V=b_U y-x_1\quad\text{in family 1},\qquad b_U=(z+w)/U\in[1,5/2].
$$

The first family's density in $V$ is one on $[2,3]$. The second family's joint density in $(V,x_1)$ is $1/(21 b_U)$ on the transformed rectangle, which contains all $V\in[2,3]$ with $|x_1-V|\le1/2$. Indeed $x_1\in[3/2,7/2]$ there and $y=(V+x_1)/b_U$ lies between $3.5/2.5$ and $6.5$. At equal $V=v_0$ the sole retained difference is $T_0^2(x_1^2-v_0^2)jj^{\mathsf T}/(z+w)$. At $x_1=v_0$ the full physical means coincide. By Lemma 13.1 the raw mean gap throughout the strip satisfies

$$
\|m_1(v_0,x_1;z)-m_0(v_0;z)\|_2
\le K_1\,\frac{\gamma^2|x_1-v_0|}{[1+\log(U/z_b)]^2}.
$$

Here the retained gap is bounded by a constant times $T_0^2|x_1-v_0|/U$ and the physical factor is at most a constant times $1/(U[1+\log(U/z_b)]^2)$.

For the overlap in the experiment augmented by $V$, put $r_U=\rho[1+\log(U/z_b)]^2/\gamma^2$ and $h_0=\varepsilon f(r_U)\le1/2$. At each $v_0\in[2,3]$ keep the second-family subdensity from $|x_1-v_0|\le h_0$. In the observation ball of radius $\rho(1+K_1h_0/r_U)$ about $m_0$, the likelihood ratio of each kept Gaussian to the first-family Gaussian is at most $\exp[(1+K_1h_0/r_U)^2/2]$ by the Gaussian density formula. The joint subdensity ratio there is at most $(2h_0/21)\exp[(1+K_1h_0/r_U)^2/2]$. Using $(1+t)^2/2\le1+t^2$, this is bounded by

$$
\frac{2e\varepsilon}{21}\, f(r_U)(e+1/r_U)^{K_1^2\varepsilon^2}.
$$

For $K_1^2\varepsilon^2\le1/4$ the factor after the prefactor is bounded uniformly, tending to zero as $r_U\downarrow0$. One fixed small $\varepsilon$ makes the ratio at most one. The ball contains the radius-$\rho$ ball about each kept mean by the gap estimate, so each kept Gaussian puts at least $\Pr(\|\mathcal N(0,I_M)\|\le1)>0$ inside. Integrating the dominated subdensity over $v_0\in[2,3]$ and the strip of width $2h_0$ gives overlap at least a constant times $h_0$, since $b_U\le5/2$. The equal-prior Bayes error for the two Betti values is half the overlap. Revealing $V$ can only reduce Bayes error. The same lower bound holds in the original experiment at every $z$ in the band for the single graph prior just constructed.

## 15. Optimized frequency design and margin crossover

For $0<\gamma\le d/2$ define the minimum raw separation of the Betti classes at physical frequency $z$ by

$$
\Delta_\gamma(z)=\min_{\substack{A,B\in X_\gamma\\\beta(A)\ne\beta(B)}}\|G_A(s(z))-G_B(s(z))\|_F,\qquad
\Delta_\gamma^*=\sup_{z>z_b}\Delta_\gamma(z).
$$

Each Betti class is compact because it is a finite union of closed bounded weight polytopes with specified supports. There are distinct Betti classes throughout this range, as shown by the pairs below. Minima are attained at every $z$ and $\Delta_\gamma$ is continuous by minimization over a fixed compact set. Let $\Phi$ denote the standard normal distribution function.

### Theorem 15.1. Uniform risk bounds and crossover

For all $0<\gamma\le d/2$ and $\rho>0$, there are calibration-dependent constants $c,C>0$ such that

$$
c\min\{f(\rho/\gamma^2),\Phi(-C H_\gamma/\rho)\}
\le R_*(\rho,\gamma)
\le C\min\{f(\rho/\gamma^2),\exp[-c(H_\gamma/\rho)^2]\}.
$$

The lower bound holds for every input-independent law, and the upper bound uses either one draw on a fixed compact interval or one draw on $[C_0/\gamma,2C_0/\gamma]$, each uniform and chosen before observations. For small $\gamma$ the crossover scale is of order

$$
\frac{H_\gamma}{\sqrt{\log(e+\gamma^2/H_\gamma)}}
\asymp \frac{\gamma^4}{\log^{5/2}(e+d/\gamma)} .
$$

At or above a sufficiently large constant times this scale, $R_*\asymp f(\rho/\gamma^2)$. At or below a sufficiently small constant times it, $R_*=\exp[-\Theta((H_\gamma/\rho)^2)]$. These are order estimates. The exact fixed-margin exponent is given in Theorem 16.1.

For the upper bound the compact design follows from the estimator in Theorem 14.1. A fixed interval gives its upper bound also for the remaining margins through $d/2$ because the detector estimates hold uniformly on that interval. For the second design, choose $C_0$ large enough that $z\ge C_0/\gamma$ implies $z\ge2z_b$ and $|c_i c_j|/(z+w)\le\gamma/8$ for every graph and sensor pair, using $|c_i|\le d/\sqrt2$. A sensed edge that changes support then yields a retained entry gap at least $3\gamma/4$. A change in whether $w$ or $S_i$ is positive also gives a gap of at least a fixed multiple of $\gamma$. If the indicator for $P_i>0$ changes, the difference of $P_i$ is at least $4\gamma^2$, and its formula in §14 and the boundedness of the retained entries give $|P_i(A)-P_i(B)|\le Cz\|D_A-D_B\|_F$. If the Betti numbers differ, at least one of these indicators differs. Using Lemma 13.1 gives

$$
\Delta_\gamma(z)\ge \frac{c\gamma^2}{a(z)z^2}\quad (z\ge C_0/\gamma),
\qquad
\Delta_\gamma(z)\ge c' H_\gamma\quad (C_0/\gamma\le z\le 2C_0/\gamma).
$$

At the measured frequency return the closest Betti class image to the raw sample mean, with deterministic ties. The class distances are continuous in $(z,\text{mean})$ by compactness, so this rule is Borel. Noise of Frobenius norm less than $\Delta_\gamma(z)/2$ guarantees the correct class. A fixed-dimensional Gaussian norm tail on this band gives the exponential upper bound.

For the lower bound at small $\gamma$, use the fixed pair of Lemma 9.3 with $g_*=\gamma$. The pair gains two edges and has equal retained adjacency before the Schur update, equal $w$, and cross vector changing from zero to a vector of norm $2\gamma$. Thus the retained update has norm $4\gamma^2/(z+w)$ and Lemma 13.1 gives

$$
\|G_A(s(z))-G_B(s(z))\|_F\le \frac{K_2\gamma^2}{a(z)z^2}.
$$

This holds when $\gamma\le d/[3(k-3)]$. By the binary Gaussian testing formula of Theorem 11.1, the fixed pair's conditional equal-prior error is at least $\Phi(-C H_\gamma/\rho)$ for $z\ge a_c^2/(4\gamma)$, using the lower bound on $a(z)$ from Lemma 13.1. For $z\ge z_b\max\{1,(\rho/\gamma^2)^{-1/2}\}$ the same pair gives a positive constant lower bound because $a(z)$ is bounded below.

Assign the pair at least half the graph prior. For every dyadic band with left endpoint $U_j=2^j z_b\le a_c^2/(4\gamma)$, assign its Lemma 14.2 prior weight $c_1/(1+j)^2$ with $c_1$ fixed small enough that the sum is at most one half. Put the remaining mass on the fixed pair. This prior is chosen before the draw and works for every noise level. Write $r=\rho/\gamma^2$. If the left endpoint of a frequency's band meets both bounds $U_j\le a_c^2/(4\gamma)$ and $U_j\le z_b\max\{1,r^{-1/2}\}$, that band component gives conditional error at least a constant times

$$
(1+j)^{-2} f\bigl(r(1+j)^2\bigr)\ge c' f(r).
$$

For $r\downarrow0$ the latter threshold gives $j=O(1+\log(1/r))$, so $r(1+j)^2$ tends uniformly to zero and $\log(e+1/[r(1+j)^2])$ is comparable to $\log(e+1/r)$. This cancels the mixture weight against the quadratic factor in the unsaturated part of $f$. For $r$ bounded away from zero the allowed $j$ are bounded and monotonicity of $f$ gives the comparison. The constant factors relating $[1+\log(U_j/z_b)]^2$ to $(1+j)^2$ are harmless since $f(tr)\ge t f(r)$ for $0<t\le1$. If either endpoint bound fails, $z$ exceeds that threshold and the fixed pair component supplies a lower bound proportional to $\Phi(-C H_\gamma/\rho)$. Taking the smaller bound and averaging over the law of $Z$ proves the small-margin lower estimate for any decoder.

For the remaining margins up to $d/2$, choose a pair in $X_{d/2}$. For even $k$ compare a matching to a four-cycle plus a matching. For odd $k$ compare a triangle plus a matching to a five-cycle plus a matching. Cycle edges have weight $d/2$ and matching edges weight $d$. Their hidden edge counts differ by two and one respectively. The uniform Lipschitz bound of Lemma 13.1 bounds their raw separation at all frequencies. Since $H_\gamma$ is bounded below away from $\gamma=0$, binary testing gives the lower bound $\Phi(-C H_\gamma/\rho)$ after adjusting $C$. For $d/2<\gamma\le d$ every vertex must have a single incident edge of weight $d$. Thus only even $k$ has any such graphs and they have constant Betti number. The class is empty for $\gamma>d$.

For the crossover, put $s_0=H_\gamma/\gamma^2$ and $t_0=H_\gamma/\rho$. Then $s_0\to0$ as $\gamma\downarrow0$ and the compact term is $f(s_0/t_0)$. For $t_0\le1$ the lower Gaussian tail term is bounded below by a positive constant. For $1\le t_0\le c_2\sqrt{\log(e+1/s_0)}$ with $c_2$ small, normal tail bounds give $\Phi(-Ct_0)\ge c_3\sqrt{s_0}$, while $f(s_0/t_0)\le f(s_0)=o(\sqrt{s_0})$. This proves the compact order above a sufficiently large multiple of the crossover noise. For $t_0\ge C_2\sqrt{\log(e+1/s_0)}$ with $C_2$ large, $f(s_0/t_0)\ge s_0/t_0$ and $\log(t_0/s_0)=O(t_0^2)$. Both lower terms then exceed $\exp(-C_3t_0^2)$ after changing constants, and the exponential upper bound has the same order in its exponent. Between these two regimes the displayed bounds give the two risk envelopes.

## 16. Exact small-noise exponent at fixed margin

### Theorem 16.1. Variational Gaussian exponent

For each fixed $0<\gamma\le d/2$, one has $0<\Delta_\gamma^*\asymp H_\gamma$. The exact normalized exponent of the optimized atomless design is

$$
\lim_{\rho\downarrow0}-8\rho^2\log R_*(\rho,\gamma)=(\Delta_\gamma^*)^2.
$$

For every fixed input-independent frequency law $\mu$ the corresponding limit is $(\operatorname{ess\,inf}_{Z\sim\mu}\Delta_\gamma(Z))^2$. The constants in the order bound on $\Delta_\gamma^*$ are uniform for $0<\gamma\le d/2$. Consequently the optimized coefficient is of order $\gamma^8/\log^4(e+d/\gamma)$ as $\gamma\downarrow0$, and its exact value is the squared supremum of the raw physical gaps. A high-frequency band gives the correct order, with its own exact coefficient given by the fixed-law formula.

The high-frequency estimate in Theorem 15.1 gives $\Delta_\gamma^*\ge c H_\gamma$. For small $\gamma$, every physical $z\le a_c^2/(4\gamma)$ is covered by Lemma 14.2's collision construction with $x_1=V$. Above this threshold the fixed small-margin pair of Theorem 15.1 has separation at most $C H_\gamma$. At the remaining margins use the even or odd pairs and the uniform resolvent bound from that theorem. This proves $\Delta_\gamma^*\le C H_\gamma$.

Given $0<\varepsilon<\Delta_\gamma^*$, continuity and the supremum definition give a nondegenerate compact interval where $\Delta_\gamma\ge\Delta_\gamma^*-\varepsilon$. Uniform sampling there and nearest-class estimation give a risk at most the standard $M$-dimensional Gaussian norm tail at threshold $(\Delta_\gamma^*-\varepsilon)/(2\rho)$. Existence of a frequency attaining the supremum is unnecessary.

For the converse, take finite nets in adjacency Frobenius norm inside each compact Betti class. By the uniform Lipschitz bound of Lemma 13.1, meshes of radius at most $\varepsilon L^2/2$ give a finite collection of distinct-Betti pairs whose events of having separation at most $\Delta_\gamma^*+\varepsilon$ cover the physical range. If there are $J_\varepsilon$ such pairs, at least one pair's event has $\mu$-mass at least $1/J_\varepsilon$ for every design law $\mu$. The chosen pair can depend on the law and is fixed before the seed. Its averaged binary testing error is at least $J_\varepsilon^{-1}\Phi(-(\Delta_\gamma^*+\varepsilon)/(2\rho))$. This bound is uniform in the law, including laws depending on $\rho$. The Gaussian norm tail in fixed dimension and the scalar Gaussian tail both have logarithm asymptotic to $-t^2/2$ at threshold $t\to\infty$. Letting $\rho\downarrow0$ and then $\varepsilon\downarrow0$ proves the limit, with the factor $8$ coming from the half-separation threshold and the Gaussian tail exponent.

For fixed $\mu$ put $\delta_\mu=\operatorname{ess\,inf}_{Z\sim\mu}\Delta_\gamma(Z)$. The nearest-class upper bound uses $\delta_\mu$ if positive. For the converse restrict to the positive-mass frequency set where $\Delta_\gamma\le\delta_\mu+\varepsilon$. The same finite-net construction covers this set by pair events with gap at most $\delta_\mu+2\varepsilon$. One pre-seed pair then gives the corresponding Gaussian tail times a positive factor independent of $\rho$. If $\delta_\mu=0$, this lower bound on the risk and nonnegativity of the normalized negative logarithm give the zero exponent. In particular, a compact collision-free interval gives a positive exponent, and on a fixed compact interval at sufficiently small margin the pointwise gap is zero and the uniform design has the risk of Theorem 14.1.

## 17. Source attribution and independent verification for §§13–16

The calibrated model and the raw observation are those of §§1–2. Lemma 9.3 supplies the fixed pair, Theorem 9.4 the noiseless detector, and Theorem 11.1 the raw Gaussian testing normalization. The compact upper bound reuses Proposition 11.3. The continuous graph prior and its overlap calculation give the matching compact lower bound. The high-frequency estimate, dyadic mixture and uniform finite nets give the optimized risk bounds and exact exponent. In the upper separation inequality following Theorem 11.1, the mistyped relation is $\le$. It follows by lower bounding each of the three denominator factors from Lemma 9.3 by $L$. [Theory #183](https://github.com/the-omega-institute/trureturing-source-theories/pull/183)

The independent audit checked the proof, the source calibration, and the exact full-response replays. For the one-port fixture take $d=\nu=1$, unit attachment conductivities and densities, zero grounds, and vertex masses $1/\log 2$. At $s=(n\log 2)^2$, the full current matrix divided by $n\log 2$ has entries in $\mathbb Q(\sqrt2)$. Its pre-edge vertex diagonal is $n$, the edge diagonal coefficient per unit conductivity is $(2^{2n}+1)/(2^{2n}-1)$, and the negated off-diagonal coefficient is $2^{n+1}/(2^{2n}-1)$. The inverse compressed to the port and sensors is $(n\log 2)G_A$.

| $n$ | $z$ | Dyadic left endpoint $U$ |
| --- | --- | --- |
| $1$ | $13/4$ | $2$ |
| $2$ | $8$ | $8$ |
| $4$ | $767/16$ | $32$ |
| $9$ | $2883577/1024$ | $2048$ |

At each table row and $k=6,7,8,11$, the audit used $\gamma=1/(10000z)$, $V=5/2$ and $y=(V+x_1)U/(z+w)$. The 32 exact inversions checked the band conditions, symmetry, zero diagonal, degree, edge floor and the two-edge gain. At $x_1=V$ all 16 full measured pairs agreed. At $x_1=V+1/4$ all 16 measured differences had rank one with zero port rows and columns and the stated retained difference. The audit additionally recovered the raw rank-one formula of Lemma 9.3 in 16 full-response checks at $\gamma=1/[3(k-3)]$ and checked the even and odd large-margin support pairs at $\gamma=1/2$. The finite replays verify the fixtures. The uniform bounds and limits follow from the arguments above.

The retained proof and independent audit have SHA-256 digests `234c7fffd82732ae41ae55c53f3903291bc13e4fcf08cae87a6d604c58789228` and `20fdae3c456d94832cd2559c8643f70439c422c1a770b36b6a8a0e3415389dd0`, respectively. The merged prior manuscript at `747324791172976f0477cd4aef8626ff6b895821` has SHA-256 `88ec2249bcf093bcf665b0c2f2bf5aea9844471ca395d89dc13d37f2d01c0873`. The earlier proof inputs retain the attribution and digests in §§8 and 12.

## 追加锚（本行以下为增补区）

## 18. The exact global spectrum missing from the port data

This append keeps the calibration and the actual reflection pair of §§1–4 at [the prior source revision](https://github.com/the-omega-institute/trureturing-source-theories/blob/22a421d4bdf03b9f0c782827cd828ed485f65d7e/docs/develop/theory/METRIC_HIDDEN_BETTI_SENSOR_AND_FREQUENCY_COUNTS.md). All edges have unit length and positive physical parameters when present. Write $L_A$ for the scalar heat operator, $N(A)$ for the number of hidden edges, and

$$
\lambda_j=\pi^2j^2/\nu,\qquad
r_\nu(s)=\sum_{j\ge1}(s+\lambda_j)^{-1},\qquad
\Theta_\nu(t)=\sum_{j\ge1}e^{-t\lambda_j}.
$$

### Lemma 18.1. Physical resolvent trace with dynamic vertex masses

For every graph of §1 and $s>0$, let $R_D(s)$ be the direct sum of its edge Dirichlet resolvents, extended by zero on the vertex summand. Let $P_s$ send Euclidean vertex values to their edge solutions of $c_eu_e''=s\rho_eu_e$ and to the same vertex values in the physical heat Hilbert space $H_0$. Then, with the current matrix of Lemma 2.1,

$$
\begin{aligned}
(s+L_A)^{-1}&=R_D(s)+P_sM_A(s)^{-1}P_s^*,\\
M_A'(s)&=P_s^*P_s,\\
\operatorname{Tr}(s+L_A)^{-1}
&=\operatorname{Tr}R_D(s)+\frac{d}{ds}\log\det M_A(s).
\end{aligned} \tag{18.1}
$$

The adjoints here use the physical inner product, including all vertex masses. The resolvent is trace class.

Proof. Put $q_s=q+s\langle\cdot,\cdot\rangle_{H_0}$. Integration by parts gives $q_s(P_sx,P_sy)=\langle x,M_A(s)y\rangle$ and $q_s(P_sx,v)=0$ for every zero-vertex-trace form vector $v$. Every form vector decomposes uniquely as such a vector plus a harmonic extension. Solving the two variational equations gives the first identity. The derivative of $P_sx$ has zero vertex trace, so differentiating the form identity eliminates both extension derivatives and gives the second identity. In particular differentiating $sm_v$ includes exactly the vertex part of $P_s^*P_s$. The edge Dirichlet resolvents have summable $O(j^{-2})$ eigenvalues; the correction has finite rank. Finite-rank trace cyclicity and differentiation of the positive determinant give the last identity. These arguments take place at $s>0$, without excluding coincident edge Dirichlet levels.

### Theorem 18.2. All-spectral multiplicity discrepancy of the reflection twins

For the actual pair $A_+,A_-$ of Lemma 4.1, including any common calibration allowed there, the scalar multiplicity functions satisfy, at every real $\lambda$,

$$
\begin{aligned}
m_+(\lambda)-m_-(\lambda)
 &=3\sum_{j\ge1}\mathbf 1_{\{\lambda=\lambda_j\}},\\
\operatorname{Tr}(s+L_+)^{-1}-\operatorname{Tr}(s+L_-)^{-1}
 &=3r_\nu(s),\\
\operatorname{Tr}e^{-tL_+}-\operatorname{Tr}e^{-tL_-}
 &=3\Theta_\nu(t)\quad(t>0).
\end{aligned} \tag{18.2}
$$

Thus the three-edge discrepancy is exactly three Dirichlet spectral towers, even at collisions with common-edge or vertex-coupled levels.

Proof. The orthogonal reflection in Lemma 4.1, extended by the identity off the omitted triple, conjugates the full current matrices for every $s>0$. Their determinant derivatives in (18.1) agree. All fixed-edge Dirichlet traces cancel. Every present hidden edge has $\rho_e/c_e=\nu$, independently of its positive weight, and $N(A_+)-N(A_-)=3$. This proves the resolvent identity.

Each physical heat trace is finite at positive time, since $e^{-t\lambda}\le C_{s,t}/(s+\lambda)$ for $\lambda\ge0$. Its Laplace transform is its resolvent trace by Tonelli; convergence is locally uniform at positive time. Uniqueness of the Laplace transform therefore gives the heat identity, using absolute integrability after multiplication by $e^{-st}$. To obtain multiplicities, subtract the asserted Dirichlet measure from the difference of the discrete physical spectral measures. If a coefficient were nonzero, its support would have a least point $\lambda_0$. Multiply the zero heat transform by $e^{t\lambda_0}$ and let $t\to\infty$. Summability at one fixed positive time dominates the higher terms and leaves the nonzero coefficient, a contradiction. This argument includes every pole collision.

## 19. Hodge pairing and one global heat observation

### Theorem 19.1. Physical Hodge index and the pair's exact Gaussian risk

Assume all grounds vanish. Orient the edges and let $d:\mathcal D(q)\subset H_0\to H_1$ be the edge derivative, where $H_1=\bigoplus_e L^2((0,1),c_e\,dx)$. Its closed domain is the original continuous-temperature form domain, including the dynamic vertex coordinates. Put $L_0=d^*d=L_A$ and $L_1=dd^*$. Then

$$
\dim\ker L_0=1,\quad \dim\ker L_1=\beta_1,\quad
\operatorname{Tr}e^{-tL_0}-\operatorname{Tr}e^{-tL_1}=1-\beta_1.
$$

All positive spectral multiplicities pair. For the reflection twins,

$$
\operatorname{Tr}e^{-tL_{1,+}}-\operatorname{Tr}e^{-tL_{1,-}}
=3+3\Theta_\nu(t).
$$

For one observation of the scalar global heat trace of these two known candidates at any fixed $t>0$, with Gaussian noise of variance $\sigma^2>0$ and equal priors, the optimal error is

$$
\Phi\!\left(-\frac{3\Theta_\nu(t)}{2\sigma}\right).
$$

Proof. Density and closedness follow from the domain argument in Lemma 2.1 and $\|du\|_{H_1}^2=q(u)$. For an oriented edge let $n_{ev}=-1$ at its initial endpoint and $+1$ at its terminal endpoint, and set $b_v(\zeta)=\sum_{e\ni v}n_{ev}c_e\zeta_e(v)$. Integration by parts gives $\mathcal D(d^*)=\bigoplus_e H^1(0,1)$, with edge component $-(c_e/\rho_e)\zeta_e'$ and vertex component $b_v(\zeta)/m_v$. Thus $\mathcal D(dd^*)$ consists of edgewise $H^2$ fields satisfying $-(c_e/\rho_e)\zeta_e'(v)=b_v(\zeta)/m_v$ at every incidence, and its edge action is $-(c_e/\rho_e)\zeta_e''$. Incidence balance is required in $\ker d^*$, rather than in all of $\mathcal D(d^*)$. Physical connectedness gives $\ker d$ equal to the constants. Interior tests show that a vector in $\ker d^*$ is constant on each edge; independent variation of vertex values gives the oriented incidence condition $\operatorname{div}(c_e\zeta_e)=0$. Conversely these conditions annihilate the derivative pairing. Their dimension is $E-V+1$; vertex masses affect the inner product but introduce no extra incidence constraints. Polar decomposition pairs the positive spectra of $d^*d$ and $dd^*$, with multiplicities. This proves the supertrace and, by (18.2), the relative one-form trace. The scalar trace separation is $3\Theta_\nu(t)>0$. The midpoint likelihood threshold for two Gaussian means gives the displayed risk. With deterministic absolute error bound $\eta$, uniform distinction is possible exactly when $\eta<3\Theta_\nu(t)/2$; at equality the midpoint is compatible with either candidate. For the same scalar observation and common nonzero grounds the Gaussian conclusion still follows from Theorem 18.2.

## 20. Normalized collapse retains Dirichlet and Neumann edges

### Theorem 20.1. Two-degree norm-resolvent and trace-norm heat limits

Fix one graph of §1 with zero grounds. Scale every hidden edge's $c_e$ and $\rho_e$ by $\epsilon\in(0,1]$ and keep all base parameters fixed. The base graph consists of the external edges and attachments and all original vertices and is connected; every hidden-hidden edge is removed, including edges common to the twins. Let $h=N(A)$. Normalize both scalar and one-form hidden-edge fields by $u_e\mapsto\sqrt\epsilon\,u_e$ into their spaces at $\epsilon=1$, leaving base and vertex coordinates fixed. On these fixed Hilbert spaces,

$$
\begin{aligned}
L_{0,\epsilon}&\longrightarrow L_{0,\mathrm{base}}\oplus\bigoplus_{e=1}^h D_e,\\
L_{1,\epsilon}&\longrightarrow L_{1,\mathrm{base}}\oplus\bigoplus_{e=1}^h N_e,
\end{aligned} \tag{20.1}
$$

in norm resolvent, with resolvent error $O_s(\sqrt\epsilon)$ at each fixed $s>0$. Here $D_e=-\nu^{-1}\partial_x^2$ has scalar Dirichlet domain and $N_e=-\nu^{-1}\partial_x^2$ has one-form Neumann domain. For each degree and each $t>0$, the normalized heat semigroups converge in trace norm. The limiting one-form kernel has dimension $\beta_1(\mathrm{base})+h=\beta_1(A)$.

Proof. The normalized scalar trace constraints are $u_e(v)=\sqrt\epsilon\,u_v$ on hidden edges. In (18.1), $R_D(s)$ is constant under normalization,

$$
P_s^\epsilon=(P_s^{\mathrm{base}},\sqrt\epsilon\,P_s^{\mathrm{hidden}}),
\qquad M_\epsilon(s)=M_{\mathrm{base}}(s)+\epsilon K_s.
$$

The base current matrix is positive definite. Its inverse changes by $O_s(\epsilon)$, so the operator formula gives the first norm-resolvent limit with error $O_s(\sqrt\epsilon)$. The trace difference is $O_s(\epsilon)$ by the determinant formula, including its $s$ derivative. The vertex response converges to $M_{\mathrm{base}}(s)^{-1}$.

For the degree-one limit, define $d_0$ on the base trace domain direct sum the hidden $H^1_0(0,1)$ domains. Let $Vx$ have zero base and vertex coordinates and be the linear interpolation of $x$'s vertex coordinates along every hidden edge. This is bounded on $H_0$, $V^2=0$, and $W=\partial_xV:H_0\to H_1$ is bounded. The map $T_\epsilon=I+\sqrt\epsilon V$ bijects $\mathcal D(d_0)$ onto $\mathcal D(d_\epsilon)$, with inverse $I-\sqrt\epsilon V$, and

$$
D_\epsilon:=d_\epsilon T_\epsilon=d_0+\sqrt\epsilon W.
$$

On $X=\mathcal D(d_0)$ with norm squared $s\|x\|^2+\|d_0x\|^2$, the coercive form

$$
a_\epsilon(x,y)=s\langle T_\epsilon x,T_\epsilon y\rangle+
\langle D_\epsilon x,D_\epsilon y\rangle
$$

differs from $a_0$ by $O_s(\sqrt\epsilon)$ in form norm and stays uniformly coercive for small $\epsilon$. For $g\in H_1$, solve $a_\epsilon(x_\epsilon,y)=\langle g,D_\epsilon y\rangle$ for all $y\in X$. Subtracting the equations and testing with $x_\epsilon-x_0$ gives

$$
\|x_\epsilon-x_0\|_X+\|D_\epsilon x_\epsilon-d_0x_0\|
\le C_s\sqrt\epsilon\,\|g\|.
$$

Put $u_\epsilon=T_\epsilon x_\epsilon$. The variational equation implies $g-d_\epsilon u_\epsilon\in\mathcal D(d_\epsilon^*)$ with $d_\epsilon^*(g-d_\epsilon u_\epsilon)=su_\epsilon$. Thus

$$
(s+L_{1,\epsilon})^{-1}g=(g-D_\epsilon x_\epsilon)/s,
$$

which proves the second norm-resolvent limit. On a hidden edge, $D:H^1_0\subset L^2(\rho_e\,dx)\to L^2(c_e\,dx)$ has adjoint $D^*\zeta=-(c_e/\rho_e)\zeta'$ on $H^1$. Consequently $D^*D$ is Dirichlet and $DD^*$ is Neumann: its domain requires $\zeta'(0)=\zeta'(1)=0$. Each Neumann edge has one constant zero mode and positive levels $\lambda_j$. The connected base and the unchanged vertex set give the asserted kernel count at the limit and at every $\epsilon>0$.

It remains to justify trace-norm convergence. The scalar resolvent is the fixed Dirichlet resolvent plus a positive correction of rank at most $|V|$. Listing only positive Dirichlet-resolvent eigenvalues, with the finite vertex zero space excluded, min-max bounds the scalar resolvent's $(j+|V|)$th decreasing eigenvalue by $C_s/j^2$, uniformly in $\epsilon$. Compact norm-resolvent convergence gives convergence of each eigenvalue; this uniform bound dominates the heat sums at every $t>0$. The resulting heat tail is bounded by the summable sequence $e^{ts}e^{-tj^2/C_s}$. Scalar heat traces therefore converge. The positive spectral pairing and the equal limiting kernel counts give degree-one heat trace convergence. Norm-resolvent convergence also gives operator-norm heat convergence by continuous functional calculus, using the continuous value zero at the zero end of the compact resolvent spectrum.

For positive trace-class heat operators $T_\epsilon\to T$ in norm with convergent traces, choose a finite-rank spectral projection $P$ of $T$ with small complementary trace and put $Q=I-P$. Norm convergence controls the $P$ block, while total trace convergence makes $\operatorname{Tr}(QT_\epsilon Q)$ uniformly small. Schatten Cauchy–Schwarz gives

$$
\|PT_\epsilon Q\|_1\le
\bigl(\operatorname{Tr}(PT_\epsilon P)\operatorname{Tr}(QT_\epsilon Q)\bigr)^{1/2}.
$$

The four block estimates prove $\|T_\epsilon-T\|_1\to0$ in both degrees. The normalized limits retain the full Hodge supertrace. Removing the hidden edges before forming the limiting operator instead discards their Dirichlet and Neumann summands. In particular for the reflection twins, (18.2) persists for every $\epsilon>0$ even as their hidden heat capacities vanish together.

## 21. One calibrated global resolvent trace recovers the edge count

### Theorem 21.1. Uniform one-query recovery and complete scalar spectral characterization

Keep the fixed known calibration of §1, now allowing its nonnegative grounds, and let $A$ range over the entire admissible regular class. Define $n=k-1$, $h=\mathbf1/\sqrt k$, and $P_A(z)=\det(zI-A|_{h^\perp})$. A single scalar observation $\operatorname{Tr}(s+L_A)^{-1}$ at a sufficiently large frequency chosen solely from the calibration determines $N(A)$ and hence $\beta_1$. The rounding rule below tolerates absolute observation error strictly less than $r_\nu(s)/4$ uniformly over the class. With a fixed set of $k-3$ hidden sensors as in Lemma 4.1, exactly one additional global resolvent query is necessary and sufficient for uniform Betti recovery.

Two graphs in this same calibrated class have identical full scalar spectra, with multiplicities, if and only if their hidden weighted adjacency spectra and hidden edge counts agree. In zero grounds these data also determine the full degree-one Hodge spectrum.

Proof. The reducing decomposition in Lemma 2.1 gives, with the known restriction $M_{\rm vis}(s)=M_A(s)|_{V_0}$,

$$
\det M_A(s)=\det M_{\rm vis}(s)\,b(s)^nP_A(z(s)).
$$

Let $R_{\rm fix}(s)$ be the sum of the Dirichlet resolvent traces of the fixed edges. Formula (18.1) yields

$$
\operatorname{Tr}(s+L_A)^{-1}
=R_{\rm fix}(s)+N(A)r_\nu(s)
 +(\log\det M_{\rm vis}(s))'+n b'(s)/b(s)
 +z'(s)\frac{P_A'(z(s))}{P_A(z(s))}. \tag{21.1}
$$

The roots $\xi_1,\ldots,\xi_n$ of $P_A$ satisfy $|\xi_j|\le d$ and $\sum_j\xi_j=-d$: the full adjacency has zero trace and $Ah=dh$. The bound $\|A\|\le d$ follows from its absolute row sums and holds even when the hidden graph is disconnected; no simplicity of the eigenvalue $d$ is assumed. Write $z=z(s)>d$ and define the known functions

$$
\begin{aligned}
K(s)&=R_{\rm fix}(s)+(\log\det M_{\rm vis}(s))'
 +n b'(s)/b(s)+z'(s)(n/z-d/z^2),\\
B(s)&=\frac{nd^2z'(s)}{z(s)^2(z(s)-d)}.
\end{aligned}
$$

Expanding $(z-\xi)^{-1}=z^{-1}+\xi z^{-2}+\xi^2/[z^2(z-\xi)]$ and using $z'(s)>0$ gives the uniform estimate

$$
\left|\operatorname{Tr}(s+L_A)^{-1}-K(s)-N(A)r_\nu(s)\right|\le B(s). \tag{21.2}
$$

In fact $B(s)=o(r_\nu(s))$. To check the required quantitative scale, put $\tau=\sqrt{\nu s}$. The calibrated formulas give $a(s)\ge ms$, $b(s)=\tau\operatorname{csch}\tau$, hence $z(s)\ge c\sqrt{s}\,e^{\sqrt{\nu s}}$ for large $s$. Every attachment contributes a fixed multiple of $\sqrt{s}\coth(c'\sqrt{s})$, so $a'(s)=m+O(s^{-1/2})$, while $|b'(s)/b(s)|=O(s^{-1/2})$. Thus $z'/z=O(s^{-1/2})$ and $B(s)=O(s^{-1/2}z^{-2})$. Retaining the first $\lfloor\sqrt{s}\rfloor$ terms of the positive sum gives $r_\nu(s)\ge c''s^{-1/2}$ for large $s$. Choose one calibrated $s$ with $B(s)<r_\nu(s)/4$. For an observed trace $Y$ with $|Y-\operatorname{Tr}(s+L_A)^{-1}|<r_\nu(s)/4$, return

$$
\widehat N=\operatorname{round}\!\left(\frac{Y-K(s)}{r_\nu(s)}\right).
$$

Its distance from the integer $N(A)$ is strictly less than $1/2$, so recovery is exact. All fixed edge and vertex counts are known. The all-frequency twins at the stated coordinate budget have different $N$; without an additional observable they cannot be distinguished. This supplies the one-query lower bound in that budget, while the rounding rule supplies the upper bound over the whole class.

For the spectral characterization, equality of scalar heat spectra gives equality of resolvent traces and therefore equal $N$ by rounding. Equation (21.1) then identifies $P_A'/P_A$ on the open tail of values $z(s)$, since $z'(s)>0$. Equal logarithmic derivatives imply a constant polynomial ratio there; polynomial identity and monicity force equality of $P_A$. Conversely equal $N$ and $P_A$ give equal resolvent traces by (21.1); the Laplace and least-support argument of Theorem 18.2 gives equal scalar spectral multiplicities. Finally the full adjacency characteristic polynomial is $(z-d)P_A(z)$, including repeated $d$ eigenvalues. In zero grounds the physical graph is connected, its Hodge zero multiplicity is determined by $N$, and every positive degree-one multiplicity pairs with the scalar spectrum by Theorem 19.1.

## 22. Sources, scope and verification for §§18–21

The physical family, vertex flux matrix and actual reflection twins are those of §§1–4, first published in [Theory #176](https://github.com/the-omega-institute/trureturing-source-theories/pull/176). The edge Dirichlet and vertex-matrix viewpoint is standard in metric graph spectral analysis; see Olaf Post, *Spectral analysis of metric graphs and related spaces*, [arXiv:0712.1507v2](https://arxiv.org/abs/0712.1507v2). The physical trace identity above is derived directly to retain dynamic vertex masses. The exact tower for this fixture, the two-degree normalized collapse, and the one-query calibrated recovery and spectral characterization are the ordinary mathematical contributions of this append. They concern the fixed known regular calibration of §1. Recovery with unknown edge ratios or vertex parameters and universal inverse questions outside this family remain outside these conclusions.

The source proofs are *Exact spectral location of the cycles hidden from metric-graph heat sensors* (`proof.txt`, SHA-256 `587c05abe5da84299ebfcddf00037383928070df17fefffbf37d28521503f35b`), *Degree-one norm-resolvent limit on the same fixed edge spaces* (`hodge-collapse.txt`, `0a507d56b09dd687bbc74d87946b63d3476f6a56d1dc7cf6908e1fca4d2c751a`), and *Recovery of hidden edge count from one actual total resolvent trace* (`global-trace-recovery.txt`, `cc3f7f4b381fd7fa1c475e3cbcac7bfde2106d277a429aced07cbaa40b2e7131`). The retained GPT Pro review (`oracle-audit.txt`, `11053e435e747ccc18a81b20274c8da38ed61d760a18afb1eb690d62867651e9`) approved the spectral, Hodge and scalar-collapse proof and requested explicit constant one-form modes in the collapse limit. Theorem 20.1 includes them and supplies the degree-one operator and trace-norm arguments. That review did not independently execute the repository fixture and did not review the later uniform one-query supplement.

The independent Codex audit (`audit/result.json`, SHA-256 `4366815ddc1b4a61ffae4de65c2a0c602fa8f09e48bbfbe84afca84bcc0b7b17`) also approved the original spectral, Hodge and scalar-collapse proof after checking the pinned fixture. Its domain, positive-eigenvalue enumeration and strict deterministic-radius clarifications are made explicit above. Its scope did not include the later supplements.

The exact source replay (`replay.py`, SHA-256 `1b26d87dfc12c202f2ad77358c466eca6852799b6c9791792189acb2ab37b9a0`) was executed again for this append. It uses $k=6,7,8,11$, $d=\nu=1$, one port with identical unit attachments, zero grounds and vertex masses $1/\log2$. At each $s=(j\log2)^2$, $j=1,2,3$, it assembles $M/\log2$ and the rational coefficient matrices of $M'$ and verifies the orthogonal reflection, both physical current matrices and derivatives, equality of the full measured inverses, equality of $\operatorname{Tr}(M^{-1}M')$, regularity, and the three-edge difference. The edge counts are $(15,12),(18,15),(16,13),(25,22)$ respectively. Using the rational bounds $69/100<\log2<70/100$ from its positive power series, the replay additionally certifies $B(s)<r_\nu(s)/4$ at $s=9\log^2 2$ for all four sizes (indeed for $k\le11$ in this calibration), with $r_1(s)=(\sqrt{s}\coth\sqrt{s}-1)/(2s)$, obtained by the Dirichlet sine expansion. These twelve exact calibrated instances and the rounding inequality check the fixture and determinant cancellation; the proofs above establish all-frequency multiplicities, collapse limits and uniform recovery. The results and review provenance are linked in [Requests #1179](https://github.com/the-omega-institute/trureturing-requests/issues/1179#issuecomment-7427444682). This is an ordinary proof contribution, without a Lean formalization or a claim to resolve an external universal open conjecture.

## 追加锚（本行以下为增补区）

## 23. Exact global trace counts for every hidden size

This continuation preserves the calibration and all source bytes through §22. It uses the pinned Theory revision
[22a421d4bdf03b9f0c782827cd828ed485f65d7e](https://github.com/the-omega-institute/trureturing-source-theories/tree/22a421d4bdf03b9f0c782827cd828ed485f65d7e)
and main source pin
[72f05fcf8ac325627b584d0ff2432ec0dce87562](https://github.com/the-omega-institute/trureturing-source-theories/tree/72f05fcf8ac325627b584d0ff2432ec0dce87562).
Put $n=k-1$ and let $P_A$ denote the monic characteristic polynomial on $\mathbf1^\perp$.

### Theorem 23.1. Full-dimensional charts and the exact \(k-2\) count

For every $k\ge6$ the positive complete hidden graphs contain a nonempty open chart of the $k-2$-dimensional affine space of monic degree-$n$ polynomials with second coefficient $d$. Exactly $k-2=n-1$ scalar global resolvent traces at distinct positive shifts recover the hidden edge count and $P_A$, hence the complete scalar spectrum. Any Borel causal randomized policy with at most $k-3$ readings has zero exact-success probability under a fixed independent physical prior.

**Proof.** Let $C$ be the weighted $k$-cycle with weights $d/2$, $h=k^{-1/2}\mathbf1$, and $P=I-hh^{\mathsf T}$. If $X$ is diagonal and $P[C,X]P=0$, every skew matrix with $PSP=0$ is $hv^{\mathsf T}-vh^{\mathsf T}$ with $v\perp h$. The commutator is zero on the connected complement of the cycle, so $v=0$; its cycle entries then force $X$ scalar. For
$$
A_*=(1-\varepsilon)C+\varepsilon\frac d{k-1}(J-I)
$$
all off-diagonal entries are positive, $A_*h=dh$, and the same annihilator statement holds. The derivative of $R\mapsto\operatorname{diag}(RA_*R^{\mathsf T})$ on orthogonal matrices fixing $h$ has pairing $\operatorname{Tr}([A_*,X]K)$ with a skew $K$. Hence it is onto the zero-sum diagonal space. Applying the analytic implicit function theorem in an eigenbasis, while varying lower eigenvalues with sum $-d$, produces a positive zero-diagonal chart. The simple-root part maps locally diffeomorphically to the lower coefficients.

For distinct shifts, equality of the corrected traces gives
$$
r'(z_i)-\frac{q'(z_i)}{q(z_i)}r(z_i)=0,\qquad
r=P-q,\quad\deg r\le n-2.
$$
With $t=z-d$, $u=t^{-1}$ and $q(d+t)=\prod_s(t+s)^{m_s}$, partial fractions reduce this to a combination of
$$
u^{\ell-1}(1+su)^{-\ell-1}.
$$
Their prefix Wronskians are nonzero: distinct parameters give a Vandermonde in $s/(1+su)$, and repeated parameters are consecutive divided differences. Rolle induction gives the extended Chebyshev zero bound. The $n-1$ query zeros and the zero at $u=0$ force $r=0$, proving invertibility even with repeated hidden eigenvalues.

For the lower bound choose an absolutely continuous prior in the chart. Condition on the private seed and a transcript. Each new response is a nonconstant linear-fractional function on the current affine fibre, with positive denominator. Coarea lowers dimension by one and preserves absolute continuity; the first nonzero affine minor gives a measurable Gaussian-elimination chart. After $n-1$ readings the fibre still has dimension one, hence is atomless, so any transcript-measurable proposed polynomial is hit with conditional probability zero. Integrating over the seed proves the claim. ∎

### Theorem 23.2. One high shift and arbitrary other shifts

If $N(A)$ is unknown, one shift can be chosen so that
$$
B(s)=\frac{nd^2z'(s)}{z(s)^2(z(s)-d)}<\frac14r_\nu(s),
\qquad r_\nu(s)=\sum_{j\ge1}(s+\pi^2j^2/\nu)^{-1}.
$$
The corrected trace then rounds to $N(A)$, and the remaining $n-2$ arbitrary distinct positive shifts recover $P_A$. Thus exactly $k-2$ traces suffice for all $k\ge6.

**Proof.** The roots lie in $[-d,d]$ and sum to $-d$. Expanding $(z-\xi)^{-1}=z^{-1}+\xi z^{-2}+\xi^2/[z^2(z-\xi)]$ gives the residual $B(s)$. Calibrated $z(s)$ grows exponentially in $\sqrt s$ while $r_\nu(s)\asymp s^{-1/2}$, so one high shift satisfies the inequality; integer counts are separated by $r_\nu(s)$. ∎

## 24. Entire characteristic functions, resonances, and Hodge collapse

### Theorem 24.1. Exact characteristic identity at every frequency

For the reflection twins, including dynamic vertex masses, arbitrary common calibrated edges, and coincident edge poles,
$$
F_+(z)=\left(\frac{\sin\sqrt{\nu z}}{\sqrt{\nu z}}\right)^3F_-(z).
$$
The zero order of $F_G$ is the physical multiplicity. If $J$ is the resonant edge set at $\lambda$, $r=|J|$, $\sigma_e=\cos\sqrt{\nu_e\lambda}$, $b_e=-e_a+\sigma_e e_b$, $B_\lambda=[b_e]$, $X_\lambda=\ker B_\lambda^{\mathsf T}$, and $K_\lambda$ is the finite vertex matrix from nonresonant edges plus $\operatorname{diag}(g_v-\lambda m_v)$, then
$$
\operatorname{mult}_G(\lambda)=r-\operatorname{rank}B_\lambda+
\dim\ker(P_{X_\lambda}K_\lambda P_{X_\lambda}|_{X_\lambda}).
$$

**Proof.** Put $C_e(z)=\cos\sqrt{\nu_ez}$ and $S_e(z)=\sin\sqrt{\nu_ez}/\sqrt{\nu_ez}$. With endpoint values $x_v$ and initial fluxes $p_e=c_eu'_e(0)$, the entire system is
$$
x_b-C_ex_a-\frac{S_e}{c_e}p_e=0,
$$
$$
(g_v-zm_v)x_v+\sum_{e:a=v}(-p_e)
+\sum_{e:b=v}(-c_e\nu_ezS_ex_a+C_ep_e)=0.
$$
Its determinant is, up to $(-1)^E\prod_ec_e$, $\prod_eS_e(z)\det M(-z)$, so it remains entire at simultaneous poles and its real kernel is the physical eigenspace. On the negative axis, differentiating $\log S_e(-s)$ gives the edge Dirichlet trace; (18.1) therefore yields
$$
F_G'(z)/F_G(z)=-\operatorname{Tr}(L_G-z)^{-1}.
$$
Meromorphic continuation and residues identify zero orders with physical multiplicities.

For the twins, the hidden constant vector and its orthogonal complement block diagonalize the full matrix: identical attachments, masses, grounds and regular degree make the complement independent of $A$, while the hidden zero-sum block is $a(-z)I-b(-z)A|_{\mathbf1^\perp}$. Thus
$$
F_A(z)=G(z)\prod_\ell(a(-z)-b(-z)\xi_\ell),
$$
with $G$ independent of $A$ at fixed hidden edge count. The reflection conjugates the complementary block and changes the hidden edge count by three, proving the identity. The finite system above handles every coincident resonance. ∎

### Theorem 24.2. Normalized collapse in both Hodge degrees

With zero grounds, scale every present hidden edge's conductivity and density by $\epsilon$ and identify hidden fields by multiplication by $\sqrt\epsilon$. Then for $s>0$
$$
(s+L_{0,\epsilon})^{-1}\to(s+L_{0,B})^{-1}\oplus\bigoplus_{e\in H}(s+D_e)^{-1},
$$
$$
(s+L_{1,\epsilon})^{-1}\to(s+L_{1,B})^{-1}\oplus\bigoplus_{e\in H}(s+N_e)^{-1},
$$
in norm with error $O_s(\sqrt\epsilon)$ and signed trace error $O_s(\epsilon)$. Heat traces converge in trace norm, and the supertrace is $V-E$.

**Proof.** Degree zero has normalized extension $(P_B,\sqrt\epsilon P_H)$ and current matrix $M_B+\epsilon K_H$. In degree one, with $\delta=\sqrt\epsilon$, integration by parts gives the form
$$
b_\delta(z)=\sum_e(c_e^2/\rho_e)\int|z'_e|^2+
\|M_v^{-1/2}(B_Bz_B+\delta B_Hz_H)\|^2.
$$
The resolvent is a fixed coercive form inverse plus $\delta$ and $\delta^2$ finite-rank terms. Its first-order term is off diagonal between base and hidden blocks, so its signed trace vanishes; the remainder is $O_s(\epsilon)$. The limits are Dirichlet in degree zero and Neumann in degree one. Uniform quadratic eigenvalue bounds and compact norm-resolvent convergence imply trace-norm heat convergence. Positive spectra of $d^*d$ and $dd^*$ pair, while incidence ranks give $\dim\ker d=1$ and $\dim\ker d^*=E-V+1$, so the supertrace is $V-E$ and hidden Neumann constants remain. ∎

## 25. Gaussian minimax rates and an actual low spectral cluster

### Theorem 25.1. Sharp causal Gaussian rates

For $m\ge2(n-1)$ readings
$$
Y_j=\operatorname{Tr}(s_j+L_A)^{-1}+\sigma Z_j,\qquad\epsilon=\sigma/\sqrt m,
$$
the minimax coefficient risk is $\asymp\epsilon$ in every fixed norm, and the expected maximum matching error of the hidden zero-sum eigenvalues is $\asymp\epsilon^{1/n}$. One high shift and any other $n-2$ distinct shifts, repeated, attain the rates; edge-count error is $O(e^{-c/\epsilon^2})$.

**Proof.** On the compact real-rooted surrogate, the corrected high trace has residual at most $nd^2z'/(z^2(z-d))<r_\nu/4$. The Chebyshev matrix is uniformly invertible, so averaging repeated readings and choosing the first member of a countable dense parameter set within the least-fit tolerance gives a Borel estimator with coefficient error $O(\epsilon)$. If coefficient error is $e$, disks of radius $(C_0e)^{1/n}$ around the roots and Rouché's theorem give matching error $O(e^{1/n})$; Jensen gives the upper rate.

For the lower bound choose strictly positive complete graphs $B_0,B_1$ with disjoint simple spectra in the physical chart and set
$$
A_i(\delta)=(1-\delta)\frac d n(J-I)+\delta B_i.
$$
The edge count and visible response are common, root separation is proportional to $\delta$, and the polynomial difference is $c_0\delta^n$. Uniformly in every $s>0$, trace separation is at most $C\delta^n$ because $z'/(z-d)^{n+1}$ is bounded at zero, on compact intervals, and at infinity. The adaptive Gaussian transcript KL is at most $Cm\delta^{2n}/\sigma^2$. Taking $\delta=a\epsilon^{1/n}$ and using Pinsker–Le Cam gives both lower rates, with the alternatives fixed before the seed.

For the actual low cluster, near the uniform graph
$$
F_A(\lambda)=G(\lambda)\prod_\ell f_{\xi_\ell}(\lambda),\qquad
f_\xi(\lambda)=a(-\lambda)-b(-\lambda)\xi.
$$
The common analytic factor includes all fixed edge and external-pole multiplicities. At $\xi=-d/n$, $f_\xi$ decreases through a simple zero before the first hidden/attachment Dirichlet level, so its branch is bi-Lipschitz on a small interval. Clipping estimated roots to that interval and applying the branch gives the upper rate. The moving roots of the two alternatives stay separated from one another and the common atoms by $c\delta$, so every matching has the lower rate; in zero grounds this also applies to the positive degree-one cluster. ∎

## 26. Jointly unknown diffusivity

### Theorem 26.1. \(k-1\) traces recover topology, diffusivity, and the full spectrum

Let $\nu$ lie in a known nontrivial compact interval $I\subset(0,\infty)$, with all other parameters known and $N>0$. Then $n=k-1$ fixed exact scalar traces identify $(N,\nu,P_A)$. Any Borel causal randomized policy with at most $n-1=k-2$ readings has zero exact success under a fixed independent prior in the positive physical chart. The complete scalar heat spectrum identifies the same triple; with zero grounds it identifies the degree-one spectrum and index.

**Proof.** Subtracting the known fixed-edge trace gives, uniformly on $I$,
$$
U(s)=\frac{N\sqrt\nu}{2\sqrt s}+\frac{V-N/2}{s}+O(s^{-3/2}),
$$
including the $\nu$ derivative. This follows from
$$
r_\nu(s)=\frac{\sqrt{\nu s}\coth\sqrt{\nu s}-1}{2s}
$$
and $M(s)=sD+\sqrt s\,C+E(s)$, where $D$ is the positive vertex-capacity diagonal, each hidden vertex contributes $d\sqrt\nu$ to $C$, and the differentiated remainder is $O(s^{-3/2})$. The two coefficients recover $N$ and $\nu$.

For a finite design choose the first $n-1$ distinct shifts, including $s_0$, and fix their compact inverse constant. Then choose the last shift $s_1$ larger than every previous shift and with $s_1\ge4s_0$. The combination
$$
\frac{\sqrt{s_0}U(s_0)-\sqrt{s_1}U(s_1)}
{1/\sqrt{s_0}-1/\sqrt{s_1}}
$$
differs from $V-N/2$ by at most $5K/(2\sqrt{s_0})$ when the uniform remainder is bounded by $K s^{-3/2}$. Choose $\sqrt{s_0}>10K$ and recover $N$ by $N=2V-\operatorname{round}(2Q)$, where $Q$ denotes the displayed quotient. At fixed $N$, the first $n-1$ shifts give a uniformly invertible Chebyshev system; equality of those readings implies $\|P_1-P_2\|\le C|\nu_1-\nu_2|$. At the high shift, varying $\nu$ with $P$ fixed changes the trace by $N/(4\sqrt\nu\sqrt{s_1})+O(s_1^{-3/2})$, whereas changing $P$ contributes $O(z'(s_1)\|P_1-P_2\|/z(s_1)^3)=o(s_1^{-1/2})$. Thus $\nu_1=\nu_2$, then $P_1=P_2$. The trace map on the compact surrogate is continuous and injective, so its inverse on its compact image is continuous and gives a Borel exact estimator.

For the lower bound, take an absolutely continuous coefficient prior in an interior positive chart and push it through the analytic physical adjacency section furnished by the simple-root chart; take its product with an absolutely continuous prior in the interior of $I$, fixed before the policy and private seed. After $r<n-1$ distinct shifts, the fibre equations
$$
P'(z_i(\nu))-h_i(\nu)P(z_i(\nu))=0
$$
are independent affine equations in the $n-1$ polynomial coefficients by the Chebyshev nonsingularity. Partition by the first nonzero affine minor and the first nonzero free-coordinate derivative on a countable local cover. Coarea for the restricted densities preserves an absolutely continuous conditional law on a fibre of dimension $n-r\ge1$; stopping before any reading is handled directly by the initial atomless prior. A proposed triple is therefore hit with conditional probability zero; integrate over seed. Distinct triples have distinct scalar spectra by the finite recovery argument, and Hodge pairing applies in zero grounds. ∎

## 27. Sources, scope, and exact verification for §§23–26

The proofs are ordinary mathematics based on the §18 trace lemma, the §21 determinant formula, and the source files arbitrary-spectrum-frequencies.txt (SHA-256 ca6f8826b4951a7cb6ad94013a30866798dc255501fac04f06de151b050e9734), all-sizes-spectrum-chart.txt (SHA-256 39df84424eb28f154b06c9474604bfa066309d0dc78eb1b0e8c1aa43ffc616ef), finite-spectrum-recovery.txt (SHA-256 75f6ad2a64d20d0bea2da4513cdda9add7a2629f9a79c21323ad49cbeb7259c0), and spectral-transfer/proof.txt (SHA-256 278857b21ed2b71c8135d29bf26860632a44092bfaa93a172192dc6c363c3ff9).

The noisy proof is noisy-spectrum-recovery.txt (SHA-256 68622d9958848518218e2c27b819bc5ed2290ed3050f0dda3210e95e40717640) together with noisy-oracle-audit.txt (SHA-256 b1e16f4591d8e9cb8edad67d510ff7695d23f43de76f8c41625b041518e4626e). The exact replays were run with python3 spectrum-replay.py and python3 noisy-spectrum-replay.py: the first reports exact current, derivative, inverse, and log-determinant agreement for twelve instances, chart ranks for $6\le k\le13$, and arbitrary-shift recovery; the second reports positive physical alternatives and exact $\delta^7$ separation at $\delta=1/2,1/3,1/5$. These are finite arithmetic checks, not Lean claims.

The diffusivity theorem is staged only if the independent review in ../diffusivity-audit returns no blocking gap; its source is unknown-diffusivity-spectrum.txt (SHA-256 11ed081a579575599e35b1e038422a87e7c081d78575c8d08583ebb14d187516). This continuation makes no first-solve or universal claim, does not alter the pinned calibration, and does not assert Lean or Blueprint acceptance. Requests #1179 and the prior sections provide the source linkage.

## 追加锚（本行以下为增补区）

## 28. A derivative clarification for jointly unknown inverse diffusivity

This append continues §§23–27 after Theory PR #436, merged at `cf1f904d3f175b18faddcb8f248ffbda61d138b2`. It preserves all earlier source bytes. Here $\nu$ is the hidden density/conductivity ratio, hence inverse diffusivity; the hidden adjacency remains unknown. Sections 29–30 address known physical collapse, §§31–33 a restricted low-frequency experiment, and §§34–35 arbitrary connected graphs with positive dynamic vertex masses.

### Proposition 28.1. The common difference factor in the proof of Theorem 26.1

In the high-shift argument of §26.1, the displayed expression $N/(4\sqrt\nu\sqrt{s_1})+O(s_1^{-3/2})$ is the **partial derivative in $\nu$ at fixed $P$** of the corrected trace. Integrating it gives a lower bound proportional to $|\nu_1-\nu_2|/\sqrt{s_1}$. The competing polynomial change retains the same absolute difference factor.

Proof. Keep the compact interval $I\subset(0,\infty)$ and fixed $N>0$ of §26.1. Uniformly for $\nu\in I$ and the compact polynomial surrogate,
$$
\partial_\nu U(s;\nu,P)=\frac{N}{4\sqrt\nu\sqrt s}+O(s^{-3/2}).
$$
For sufficiently large $s_1$, integration at fixed $P_1$ therefore gives
$$
|U(s_1;\nu_1,P_1)-U(s_1;\nu_2,P_1)|
\ge c\,s_1^{-1/2}|\nu_1-\nu_2|.
$$
Equality at the first $n-1$ shifts, whose inverse constant was fixed before choosing $s_1$, gives $\|P_1-P_2\|\le C|\nu_1-\nu_2|$. The polynomial contribution at fixed $\nu_2$ is at most
$$
C\frac{z'(s_1)}{z(s_1)^3}|\nu_1-\nu_2|
=o(s_1^{-1/2})|\nu_1-\nu_2|,
$$
uniformly on $I$. Equality also at the last trace is impossible unless $\nu_1=\nu_2$; the first readings then give $P_1=P_2$. This supplies the explicit difference factor in that proof without changing its theorem or any earlier bytes. ∎

## 29. Sharp Gaussian information through known physical collapse

Use the calibrated family of §1, put $n=k-1\ge5$, and multiply every present hidden edge's conductivity and density by a known $t\in(0,1]$. Its support is unchanged. The unscaled adjacency is $A$, with weighted degree $d$. Let
$$
\begin{aligned}
\tau&=\sqrt{\nu s},& b(s)&=\tau\operatorname{csch}\tau,\\
a_0(s)&=sm+g+D_{\rm att}(s),&
w_t(s)&=a_0(s)/b(s)+td\cosh\tau,\\
H_t(w)&=t^nP_A(w/t).
\end{aligned}
$$
The roots of $H_t$ are $t$ times the hidden zero-sum eigenvalues; its second coefficient is $td$.

### Theorem 29.1. Uniform collapse rates and exponential topological confidence

For $q\ge2(n-1)$ independent scalar global trace readings with Gaussian noise standard deviation $\sigma$, write $e=\sigma/\sqrt q$. Over all Borel causal randomized choices of positive shifts, the sharp minimax expected errors, uniformly for $0<t\le1$ and sufficiently small $e>0$, are
$$
\begin{aligned}
\mathcal R_{\rm coeff}(P_A)&\asymp\min(1,e/t^n),\\
\mathcal R_{\rm roots}(P_A)&\asymp\min(1,e^{1/n}/t),\\
\mathcal R_{\rm roots}(H_t)&\asymp\min(t,e^{1/n}).
\end{aligned}
$$
Here coefficient loss uses any fixed norm and root loss is maximum matching distance. Constants depend only on $k$ and the fixed calibration. A fixed design with repetition attains these orders and has edge-count, hence Betti-number, error at most $C\exp(-c/e^2)$ uniformly in $t$. The reflected pair gives a lower error bound $c\exp(-C/e^2)$ uniformly in $t$. All lower alternatives are physical and fixed before the private seed, and their external port data agree.

Proof. The exact physical trace, including the dynamic vertex masses, is
$$
T_t(s)=K_t(s)+N r_\nu(s)+w_t'(s)\frac{H_t'(w_t(s))}{H_t(w_t(s))},
$$
where $N$ is the hidden support count, $K_t$ is calibrated and includes $nb'/b$, and $r_\nu(s)=\sum_{j\ge1}(s+\pi^2j^2/\nu)^{-1}$. Indeed the hidden zero-sum current block is $b(s)[w_t(s)I-tA]$. In particular there is no prefactor $t$ on $N r_\nu$.

For $0\le t\le1$, $w_t,w_t'>0$ and $w_t-td\ge a_0/b>0$. The positive summands $a_0/b$ and $td\cosh\tau$ give, uniformly at large $s$,
$$
w_t\ge c\sqrt s\,e^{\sqrt{\nu s}},\qquad w_t'/w_t=O(s^{-1/2}).
$$
Expand the root resolvents through their linear term, using $\sum\xi_j=-d$. After subtracting $w_t'(n/w_t-td/w_t^2)$ the remaining term is at most
$$
\frac{n(td)^2w_t'}{w_t^2(w_t-td)}.
$$
Its ratio to $r_\nu(s)\asymp s^{-1/2}$ tends uniformly to zero. Thus one sufficiently high fixed shift separates successive $N$ by at least half its fixed positive $r_\nu$ value. Round the averaged reading there to recover $N$ with the stated Gaussian tail.

Choose any other $n-2$ distinct positive shifts. At fixed $N$ differences $R$ of two $H_t$ have degree at most $n-2$, and the exact difference of logarithmic derivatives reduces to the square system
$$
R\longmapsto\left(R'(w_t(s_i))-\frac{Q'(w_t(s_i))}{Q(w_t(s_i))}R(w_t(s_i))\right)_{i=1}^{n-1}.
$$
The confluent Cauchy zero-count proof of §23.1 makes it invertible. Its inverse is uniformly bounded on the compact real-rooted surrogate and $0\le t\le1$: evaluation gaps stay positive, the nodes remain distinct, and at $t=0$, $Q=w^n$, its coefficient entries are $(j-n)w_i^{j-1}$ for $0\le j\le n-2$, a nonsingular scaled Vandermonde. The exact difference identity therefore bounds $H_t$ coefficient error by a constant times trace error. Repeating the $n-1$ shifts with balanced allocation and using the Borel approximate minimum-distance estimator of §25.1 gives coefficient risk $O(e)$. Dividing its coefficient of $w^j$ by $t^{n-j}$ gives $O(e/t^n)$ for $P_A$; boundedness of the surrogate gives saturation at $O(1)$. Rouché root matching gives $O(e^{1/n})$ for $H_t$, while its root interval $[-td,td]$ gives $O(t)$. Divide by $t$ for $P_A$. On the wrong-$N$ event use these bounded diameters, so its Gaussian tail does not spoil uniformity.

For the matching lower bounds take positive complete physical matrices $B_0,B_1$ in the chart of §23.1 whose zero-sum polynomials differ only by a nonzero constant and have disjoint simple roots. Such a pair exists by a small constant perturbation at an interior simple polynomial. Put
$$
A_i(\delta)=(1-\delta)\frac d n(J-I)+\delta B_i,\qquad0<\delta\le1.
$$
Their polynomial difference is $c_0\delta^n$ and root maximum matching separation is $c_1\delta$. After physical scaling, the corresponding differences are $c_0(t\delta)^n$ and $c_1t\delta$. Their trace difference at every $s>0$ is bounded by
$$
C(t\delta)^n\frac{w_t'(s)}{(w_t(s)-td)^{n+1}}\le C'(t\delta)^n.
$$
Uniformity follows at zero from $a_0(0)>0$, on compact intervals by continuity, and at infinity by the exponential bound. The conditional Gaussian chain rule, including the independent seed in the transcript, bounds KL by $C(t\delta)^{2n}/e^2$ for any causal policy. Choose $\delta=c\min(1,e^{1/n}/t)$ with $c$ small and fixed. Two-point testing proves all three orders with alternatives selected independently of the seed.

For topology the original reflected pair has exact mean difference $3r_\nu(s)$ at every $t>0$, bounded by $3r_\nu(0)=\nu/2$. Its KL is at most $C/e^2$ for every policy, and the relative-entropy testing inequality gives $c\exp(-C/e^2)$. The port block depends only on the calibration, $t$ and the fixed degree, so the compared graphs agree in all port observations. ∎

## 30. The complete actual low Hodge cluster through collapse

### Theorem 30.1. Moving visible levels preserve the sharp cluster rate

Suppose the first zero $\lambda_B$ of $a_0(-\lambda)$ below all attachment Dirichlet levels satisfies the pole gap $\lambda_B<\pi^2/\nu$. This holds, for example, if $\nu$ is at most the largest attachment density/conductivity ratio. Fix the complete hidden topology and known $N$ and $t$. For sufficiently small positive $t$, there is a fixed spectral window around $\lambda_B$ containing exactly the $n$ hidden branches, with multiplicity, and a uniformly bounded number of known common visible levels. Its full scalar cluster has minimax expected maximum matching error
$$
\asymp\min(t,e^{1/n})
$$
under the experiment of Theorem 29.1. With zero grounds the same is true of the complete positive degree-one cluster. Common levels may move with $t$ and coincide with hidden levels.

Proof. The edge extension norm identity gives $a_0'(s)>0$ below the first attachment pole. Thus $a_0(-\lambda)$ decreases from a positive value to minus infinity at that pole, and its first zero is positive and simple. The assumed hidden pole gap keeps $b(-\lambda)$ positive and bounded near that zero. The hidden branch solves
$$
f(\lambda,t,\xi)=a_0(-\lambda)+t b(-\lambda)[d\cos\sqrt{\nu\lambda}-\xi]=0.
$$
Uniform implicit differentiation for $\xi\in[-d,d]$ gives a strictly decreasing branch $l_t(\xi)$ with
$$
\partial_\xi l_t=\frac{t b(-l_t)}{\partial_\lambda f},\qquad
ct\le|\partial_\xi l_t|\le Ct,
$$
since $\partial_\lambda f=-a_0'(-\lambda)+O(t)$ stays negative and bounded away from zero.

To count the entire physical cluster, eliminate hidden and attachment edge fluxes, whose sine factors are nonzero in this neighborhood, but retain endpoint and initial-flux equations for every external edge, including resonant ones, as in §24.1. The resulting finite system splits into the hidden zero-sum block and a visible system $J_{\rm vis}(\lambda,t)$: identical attachments couple the external variables only to the hidden constant vector, and external endpoint rows have no hidden coefficients. Its entries are jointly analytic in $\lambda,t$, and it is independent of $A$. The characteristic normalization cancels any eliminated hidden conductivity factors; the remaining currents are linear in $t$. Thus locally
$$
F_{A,t}(\lambda)=G_t(\lambda)\prod_{j=1}^n f(\lambda,t,\xi_j),
$$
where $G_t$ is jointly analytic even at external resonances and at $t=0$. It equals a fixed nonzero constant times $\det J_{\rm vis}$ and the nonvanishing hidden and attachment sine factors. At $t=0$ it is not identically zero: continuation to negative $\lambda$ gives a positive definite base current and nonzero sine factors.

Choose a small disk around $\lambda_B$ on whose boundary $G_0$ is nonzero and where the implicit branch bounds hold. Uniform analytic convergence and the argument principle give a fixed finite number $r$ of common visible zeros there for all small $t$. These zeros are real because they belong to the physical characteristic function. The real window therefore contains precisely these levels and the $n$ branches, counted with multiplicity. Clip root estimates to $[-d,d]$, apply $l_t$, and append the known common levels; Theorem 29.1 proves the upper rate.

For the lower rate let $X,Y$ be two $n$-point real multisets and $B$ an identical $r$-point multiset appended to each. The unnormalized one-dimensional matching identity is
$$
W_1(X,Y)=\int_{\mathbb R}|F_X(u)-F_Y(u)|\,du,
$$
where $F$ is the counting function. Consequently
$$
W_1(X+B,Y+B)=W_1(X,Y),\qquad
 d_\infty(X+B,Y+B)\ge\frac{W_1(X,Y)}{n+r}
 \ge\frac{d_\infty(X,Y)}{n+r}.
$$
For the alternatives in Theorem 29.1, monotonicity and the lower derivative bound give hidden-branch separation at least $ct\delta$. Appending common levels retains this order since $r$ is bounded uniformly in $t$, even if those levels move or coincide. The same KL lower bound proves the claimed rate. The window is positive; with zero grounds positive spectra of $d^*d$ and $dd^*$ agree with multiplicity, giving the degree-one assertion. ∎

## 31. Two physical support classes and four low-band matches

The calibrated $k-2$ trace theorem permits a high shift. The following $k=6$ experiment restricts every exact scalar global trace to $s=u/M$, $u\in[a,b]$, where $0<a<b<\infty$ and the known hidden vertex mass $M$ is sufficiently large but finite. No internal coordinate sensors are available. All external port responses are common.

### Lemma 31.1. Exact sparse and complete analytic physical charts

There are row-regular zero-diagonal hidden adjacencies of degree one with support counts $12$ and $15$, the same degree-five zero-sum polynomial, and analytic physical selectors over a common open ball of its four free coefficients. Take $d=\nu=1$, one external port, unit attachments, zero grounds, and any fixed positive external vertex capacity. Start with the sparse reflection twin of §4 at $k=6$, on labels $0,\ldots,5$ with omitted labels $3,4,5$. Its two triangles have edge weight $3/8$ and its off-diagonal cross edges weight $1/8$; the three matching cross edges are absent. Add alternating perturbations $1/1000$ along $(0,1,2,4,0)$ and $2/1000$ along $(0,1,3,2,0)$, starting positive. Reflect by $\operatorname{diag}(I_3,2J_3/3-I_3)$ to get the complete member. Their common polynomial is
$$
P_*(z)=\frac{250000000000z^5+250000000000z^4+15619000000z^3-54691631000z^2-19531286495z-1952860499}{250000000000}.
$$

Proof. The cycle perturbations are symmetric, zero-diagonal and degree preserving, supported on present edges. Their magnitudes preserve positive weights. Reflection preserves the row sums and characteristic polynomial and gives strictly positive weights on every complete edge; its unperturbed minimum is $1/24$, exceeding the perturbation operator norm. Exact rational calculation gives the polynomial above after removing the constant eigenvalue one.

For a reproducible rank certificate, order present edges $(i,j)$ by $i$ then $j$ for $i>j$. Let $B$ be their unsigned incidence matrix and take its rational elimination basis of $\ker B$ by increasing free coordinate. The derivative rows for $\operatorname{Tr}(A^j)$, $j=2,3,4,5$, before restriction are $2j(A^{j-1})_{ij}$. The first four columns after restriction have determinants
$$
\frac{26406677601}{24414062500000000000000},\qquad
-\frac{56427852450879}{781250000000000000000000}
$$
for the sparse and complete members respectively. Thus both have rank four. Newton identities transfer this rank to the four free coefficients of $P$, since its degree and second coefficient are fixed. Freeze the other tangent coordinates and apply the analytic inverse function theorem. In small neighborhoods all present edges remain positive and missing edges stay absent. Intersect the two coefficient neighborhoods to obtain the common ball and its analytic selectors. Every polynomial in its closure, after shrinking, is physically realized and has all roots in $[-1,1]$. ∎

### Theorem 31.2. Uniform exact matching for any four low-band queries

One sufficiently large finite $M$, depending only on the band and fixed nested coefficient balls, works simultaneously for every list of at most four band nodes: every sparse reference in the smaller ball has a complete member in the larger ball with the same exact trace at all those nodes. Their coefficient displacement is $O(1/M)$ uniformly, without a node-spacing condition. Consequently every deterministic causal policy with at most four band queries has a transcript shared by two physical graphs whose Betti numbers differ by three.

Proof. Put $v=1/M$. Direct edge assembly gives
$$
Z_v(u)=\frac{u+2\sqrt{vu}\coth\sqrt{vu}}{\sqrt{vu}\operatorname{csch}\sqrt{vu}}
=u\frac{\sinh\sqrt{vu}}{\sqrt{vu}}+2\cosh\sqrt{vu}.
$$
It extends analytically to $v=0$, $Z_0(u)=u+2$, with $Z_v'>0$ uniformly near zero. The derivative with respect to physical $s=vu$ is $z'(s)=Z_v'(u)/v$. After subtracting common calibrated terms and dividing by this known positive derivative, the normalized trace in support class $N$ is
$$
F_N(u,x)=\frac{P_x'(Z_v(u))}{P_x(Z_v(u))}+Na_v(u),\qquad
 a_v(u)=\frac{v r_1(vu)}{Z_v'(u)}=\frac v6+O(v^2).
$$
The dynamic vertex masses are retained in $Z_v$ and the common terms. To match sparse $P_-$ with complete $P=P_-+R$, $\deg R\le3$, set
$$
H_v(u)=\frac{P_-'(Z_v(u))}{P_-(Z_v(u))}-3a_v(u).
$$
The four equations are linear in $R$:
$$
R'(Z_v(u_i))-H_v(u_i)R(Z_v(u_i))
=H_v(u_i)P_-(Z_v(u_i))-P_-'(Z_v(u_i)).
$$
Replace their rows by successive Newton divided differences in sorted $u_i$. The integral formula extends entries continuously to coincident nodes, uniformly with their first coefficient derivatives. At $v=0$ the homogeneous matrix is nonsingular on the entire closed node simplex by Lemma 32.1 below. Compactness over that simplex and the larger physical coefficient ball gives a uniform inverse bound for small $v$. The forcing and its first three $u$ derivatives are $O(v)$, hence its divided differences are uniformly $O(v)$. Thus the unique $R$ has coefficients $O(v)$ and lies in the complete physical selector neighborhood. Choose $M$ so this displacement is smaller than the gap between the nested balls. For fewer than four distinct nodes, pad by additional distinct band nodes only to construct the matching alternative.

Run a deterministic causal policy on a sparse reference. Match its visited nodes by this construction. Causal induction then reproduces its choices, every observation, stopping time and answer on the complete member. The support counts differ by three, so at least one answer is wrong. This argument alone concerns deterministic policies; the seed-independent randomized assertion is proved in §33. ∎

## 32. An explicit confluent certificate with no spacing hypothesis

### Lemma 32.1. Hermite nonsingularity throughout the common physical chart

Let $Q$ be a monic degree-five physical polynomial in the compact common chart of §31. For four band nodes with arbitrary repetitions, the Hermite system for
$$
R'(u+2)-\frac{Q'(u+2)}{Q(u+2)}R(u+2),\qquad \deg R\le3,
$$
has trivial kernel. The normalized divided-difference determinants and their first coefficient derivatives are uniformly controlled on the compact coefficient ball and closed ordered-node simplex. Four distinct normalized trace responses within either support class identify the coefficient point globally on that chart.

Proof. Write the roots of $Q$ as $1-s$, with distinct nonnegative $s$ and multiplicities $m_s$ summing to five. Put $z=1+t$ and expand
$$
(R/Q)(1+t)=\sum_s\sum_{\ell=1}^{m_s}\frac{a_{s,\ell}}{(t+s)^\ell}.
$$
Since $\deg R\le3$, this is $O(t^{-2})$, hence $\sum_s a_{s,1}=0$. Multiplying its $t$ derivative by $t^2$ and substituting $w=1/t$ gives
$$
f(w)=-\sum_s\sum_{\ell=1}^{m_s}\ell a_{s,\ell}
\frac{w^{\ell-1}}{(1+sw)^{\ell+1}},\qquad f(0)=0.
$$
For completeness consider any prefix of $j$ functions in this five-function system, ordered by increasing $s$ and then increasing $\ell$. If its parameters are $s_1<\cdots<s_q$ with multiplicities $m_1,\ldots,m_q$, its basis is $b_{a,k}(w)=w^k/(1+s_aw)^{k+2}$, $0\le k<m_a$, and its Wronskian is
$$
W_j(w)=\frac{C_j}{\prod_a(-1)^{m_a(m_a-1)/2}m_a!}
\prod_{a<b}(s_b-s_a)^{m_am_b}
\prod_a(1+s_aw)^{-m_a(j+1)},
\qquad C_j=\prod_{r=0}^{j-1}(-1)^r(r+1)!.
$$
For distinct parameters this follows by factoring the derivative matrix into row factors $(-1)^r(r+1)!$, column factors $(1+sw)^{-2}$, and the Vandermonde in $s/(1+sw)$. Divide by within-group parameter Vandermondes and take coincident limits. The new columns are
$$
\frac{\partial_s^k(1+sw)^{-2}}{k!}=(-1)^k(k+1)b_{s,k}(w),
$$
which gives exactly the displayed constants. Every prefix has this form. All factors are nonzero for $w\ge0$, including $w=0$ and $s=0$.

Nonzero leading Wronskians imply the needed zero count by induction, not merely by dimension. Divide a linear combination by its first nonvanishing basis function and differentiate. A leading Wronskian of $r$ differentiated ratios equals the old leading Wronskian of size $r+1$ divided by the first function to power $r+1$, as follows from triangular product-rule row operations and expansion along the constant first column. Thus the differentiated system has the same property. A zero of multiplicity $m$ contributes $m-1$ derivative zeros there, and Rolle gives one between each pair of distinct zeros. Induction proves at most $j-1$ zeros counting multiplicity for a nonzero combination of $j$ functions, including endpoints.

Four vanishing Hermite data in the band would give four positive zeros of $f$, counted with multiplicity, in addition to $f(0)=0$. The five-function zero bound forbids this unless $f$ vanishes identically. Then $R/Q$ is constant and its decay at infinity forces $R=0$. Multiplication by the nonvanishing denominators and the smooth band coordinate change preserve zero orders. Vanishing successive Newton divided differences means precisely vanishing the corresponding Hermite data, so the same conclusion holds for every partial collision pattern.

The determinants are continuous and nowhere zero on a compact product; their absolute values have a positive minimum. The integral formula for divided differences bounds first coefficient derivatives using ordinary mixed derivatives through order three. This also proves continuity at $v=0$ and extends nonsingularity to small $v$. For two polynomials giving the same four distinct responses in one support class, their difference satisfies the homogeneous equations with one true logarithmic derivative. Apply the same zero argument at their four physical $z>1$ to obtain zero difference. This proves global injectivity on the chart as well as local rank. ∎

## 33. Near-random-guessing risk for four exact Borel causal queries

### Theorem 33.1. A seed-independent physical prior with error at least one half minus order one over mass

Fix the band and common physical chart of §31. Choose one smooth probability density $f$ compactly supported in a smaller coefficient ball contained in both charts, push it through the two analytic physical selectors, and give the support classes $N_-=12$ and $N_+=15$ equal probability. This prior is fixed before the policy and its independent private seed. For every Borel randomized causal procedure with at most four exact global traces at $s=u/M$, $u\in[a,b]$, its Bayes edge-count error satisfies
$$
\operatorname{error}\ge\frac12-\frac C M
$$
for all sufficiently large finite $M$, with $C$ independent of the policy, its node spacing and seed. The same holds for the binary Betti-number task. Thus the minimax error for deciding between these two support classes tends to $1/2$ as $M\to\infty$.

Proof. Condition on the seed. Simulate repeated queries from stored replies and, after stopping, pad to four distinct nodes using the first unused point of a fixed countable dense band sequence. These are Borel operations; the original output is a Borel function of the enlarged transcript. Subtracting common calibrated terms and dividing by the known $z'(s)>0$ induces a Borel policy in the normalized responses $F_N$ of §31.

For a fixed distinct four-node design let $J_N(x,u)$ be the absolute coefficient Jacobian determinant of its four responses. Its row in coefficient coordinate $x_j$, $j=0,1,2,3$, is
$$
\frac{\left[jz^{j-1}-h_x(u)z^j\right]_{z=Z_v(u)}}{P_x(Z_v(u))},\qquad
 h_x(u)=P_x'(Z_v(u))/P_x(Z_v(u)).
$$
It is independent of the label $N$ except through $x$. Divide the determinant by the Vandermonde in the sorted nodes by replacing the rows with successive Newton divided differences. Lemma 32.1 gives a uniform positive lower bound for the resulting absolute determinant and bounds its first coefficient derivatives, also as nodes collide. For the matching points $x_-,x_+$ of §31, $|x_+-x_-|\le Cv$, hence
$$
\frac{J_+(x_+,u)}{J_-(x_-,u)}=1+O(v),\qquad v=M^{-1},
$$
uniformly even for arbitrarily close nodes. Their small common Vandermonde cancels in this ratio; no lower bound on the raw Jacobian independent of spacing is asserted. Absolute determinants also remove any query-order sign.

We next justify the density formula for arbitrary Borel adaptivity. Fix a transcript prefix $y_{1:i}$. The policy fixes its nodes on that history. For label $N$ the coefficient fibre is the affine slice given by
$$
P_x'(Z_v(u_j))-[y_j-Na_v(u_j)]P_x(Z_v(u_j))=0,\qquad1\le j\le i.
$$
Its rank is $i$: the corresponding fixed-design derivative rows are independent by completing to four nodes and using Lemma 32.1. Let $J_i$ be their normal Jacobian, $J_0=1$. Conditional coarea gives fibre density proportional to $f(x)/J_i(x)$ relative to affine Hausdorff measure; the integral of this quantity on the fibre is the prefix likelihood density. Inductively, at this prefix the next node is fixed and its tangential gradient satisfies the Gram identity
$$
J_{i+1}=J_i\,|\nabla_{\rm fibre}F_N(u_{i+1},x)|.
$$
Coarea on this fixed affine fibre divides by precisely this gradient. Multiplication by the preceding likelihood cancels its normalizer, leaving the next fibre density integral of $f/J_{i+1}$. All slice coordinates can be selected by the first nonzero minors followed by Borel elimination and orthonormalization; the kernel integrals are measurable. This argument differentiates only a fixed next response on a fixed history fibre, and never differentiates the policy or assumes the composed adaptive map is smooth.

At $i=4$ the fibre has at most one point in the physical ball by global injectivity. The full transcript density is therefore
$$
g_N(y)=\frac{f(x_N(y))}{J_N(x_N(y),u(y))}
$$
when its inverse point exists, and zero otherwise. The same calculation holds for every integrable unnormalized prior on the chart.

Take a larger compact common physical ball $K$ containing the support of $f$ and all its matching points for small $v$. For almost every $y$ with $g_-(y)>0$, causal induction shows that its matching complete point reproduces the whole transcript. Extend $f$ by zero; it is globally Lipschitz. The displacement and Jacobian ratio imply
$$
(g_-(y)-g_+(y))_+\le\frac{C'v}{J_-(x_-(y),u(y))},
$$
also when the matching point lies outside the support of $f$. Apply the density formula to the sparse unnormalized prior $1_K$. Its density on these transcripts is exactly the reciprocal Jacobian on the right and its total mass is $\operatorname{Vol}(K)$. Integrating thus gives $\operatorname{TV}(g_-,g_+)\le C'v\operatorname{Vol}(K)$. This avoids an invalid pointwise bound on inverse Vandermondes. Integrate over the common independent seed law to retain the same bound for seed and transcript jointly. The optimal equal-prior binary testing error is $(1-\operatorname{TV})/2$, proving the result. A fair guess has error $1/2$ on every input, giving the limiting minimax assertion.

This is an exact-observation, four-query, scaled-band result. The fixed prior and physical selectors are not chosen after seeing the seed. It makes no claim about additional queries, internal sensors or shifts outside the band. ∎

## 34. Global scalar topology on arbitrary dynamic-mass metric graphs

Now let $G$ be any connected finite metric graph with at least one edge and no isolated vertices. Loops and multiple edges are permitted. An edge $e$ has length $\ell_e>0$, constant conductivity $c_e>0$ and density $\rho_e>0$; every vertex has positive dynamic mass $m_v$ and zero ground. Continuity and physical vertex flux define $L=d^*d$ in the edge-plus-vertex heat Hilbert space. Put
$$
A_e=\ell_e\sqrt{\rho_e/c_e},\qquad C_e=\sqrt{c_e\rho_e},\qquad
h_v=\frac{\sum_{e\text{ incident to }v}C_e}{m_v},\qquad A=\sum_e A_e.
$$
A loop contributes both incidences. Vertex and edge counts and all these parameters may be unknown.

### Theorem 34.1. The scalar spectrum identifies both counts and the impedance multiset

The full scalar spectrum, with multiplicities and its zero eigenvalue, determines $V$, $E$ and the multiset of positive $h_v$, including multiplicities. In particular it determines $\beta_1=E-V+1$. No commensurability, regularity, common edge diffusivity, distinctness of the $h_v$, or known count is assumed.

Proof. For $x=\sqrt s$, an edge contributes the endpoint current matrix
$$
x C_e\begin{pmatrix}\coth(A_ex)&-\operatorname{csch}(A_ex)\\-\operatorname{csch}(A_ex)&\coth(A_ex)\end{pmatrix}.
$$
Assemble endpoints, including both rows for a loop, and add $x^2D$, $D=\operatorname{diag}(m_v)$, to get $M(x^2)$. Its Dirichlet edge resolvent trace is $(A_ex\coth(A_ex)-1)/(2x^2)$. To see that dynamic masses are fully included, let $P_s$ extend vertex values by homogeneous edge solutions and retain the vertex component. Orthogonality of this extension to zero-endpoint variations for the form $q+s\langle\cdot,\cdot\rangle$ gives
$$
(s+L)^{-1}=R_D(s)+P_sM(s)^{-1}P_s^*,\qquad M'(s)=P_s^*P_s.
$$
The second identity follows by differentiating the extension form: derivatives of $P_s$ have zero endpoints, so their cross terms vanish. Taking traces yields
$$
2x\operatorname{Tr}(x^2+L)^{-1}
=\sum_e[A_e\coth(A_ex)-1/x]+\frac d{dx}\log\det M(x^2).
$$
Normalize the current matrix:
$$
D^{-1/2}M(x^2)D^{-1/2}=x^2I+x\operatorname{diag}(h_v)+R(x).
$$
Hyperbolic expansions make $R$ and its derivative exponentially small times a polynomial in $x$. For a loop the assembled term is $2xC_e\tanh(A_ex/2)$, with leading incidence $2C_e/m_v$ and the same type of exponential remainder. The leading inverse is $O(x^{-2})$; determinant differentiation and the resolvent identity give
$$
\frac d{dx}\log\det M(x^2)=\frac Vx+\sum_v\frac1{x+h_v}+O(e^{-bx}).
$$
Consequently
$$
2x\operatorname{Tr}(x^2+L)^{-1}
=A+\frac{V-E}{x}+\sum_v\frac1{x+h_v}+O(e^{-bx}). \tag{34.1}
$$
The full spectrum gives the trace for all $x>0$ and its limit gives $A$. If two graphs are isospectral, the difference of the displayed rational parts decays exponentially at positive infinity. A nonzero rational function has a first nonzero Laurent power there and cannot do so; the rational functions must agree. Every $h_v>0$. Thus the residue at zero is $V-E$ and each pole at $-h<0$ has positive integer residue equal to the multiplicity of $h$. There is no cancellation. Sum the negative-pole residues to recover $V$, then recover $E$. ∎

## 35. A fixed finite bounded-error design for arbitrary topology

### Theorem 35.1. Uniform recovery from finitely many high scalar traces

On the class in §34, suppose the following bounds are known:
$$
V\le V_{\max},\quad E\le E_{\max},\quad
0<a_{\min}\le A_e\le a_{\max},\quad
0<h_{\min}\le h_v\le h_{\max}.
$$
There is a finite fixed design of positive scalar global resolvent traces and a positive uniform tolerance for bounded additive reading errors that recovers $V$, $E$ and $\beta_1$. Choose any $J\ge1$ with
$$
V_{\max}(1-h_{\min}/h_{\max})^J<1/8.
$$
Then $J+2$ readings suffice. Alternatively $V_{\max}+2$ suffice, so one may take two plus the smaller of these degrees. No individual positive lower bound on $m_v$, $c_e$ or $\rho_e$ is required. This is a sufficiency result, without a claim of optimal count for this general class.

Proof. First (34.1) is uniform on this class. Each normalized nonloop off-diagonal coefficient obeys
$$
\frac{C_e}{\sqrt{m_vm_w}}\le\sqrt{h_vh_w},
$$
and the diagonal incidence sums equal $h_v$. The bounds on $E$, $A_e$ and $h_v$ therefore control the normalized remainder and its derivative uniformly, even as individual masses, conductivities or densities approach zero. The leading inverse remains $O(x^{-2})$ uniformly. Absorb polynomial factors into a smaller positive exponential rate in (34.1).

Let $p_j=\sum_vh_v^j$. The polynomial $Q(h)=1-(1-h/h_{\max})^J=\sum_{j=1}^Jq_jh^j$ has zero constant term and
$$
\left|V-\sum_{j=1}^Jq_jp_j\right|<1/8.
$$
Uniform finite geometric expansion of (34.1) gives
$$
2x\operatorname{Tr}(x^2+L)^{-1}
=A+\frac Bx+\sum_{j=1}^J\frac{(-1)^jp_j}{x^{j+1}}+O(x^{-J-2}),
\qquad B=2V-E\in\mathbb Z.
$$
Choose $J+2$ fixed distinct $c_i>0$ and $x_i=Rc_i$. Invert the fixed Vandermonde with rows $1,c_i^{-1},\ldots,c_i^{-J-1}$ on the observed values of $2x_i\operatorname{Tr}(x_i^2+L)^{-1}$. Its coefficients estimate $A,B/R,-p_1/R^2,\ldots,(-1)^Jp_J/R^{J+1}$. Rescaling back gives maximum truncation error $O(R^{-1})$. If each original trace has error at most $\delta$, the coefficient error is at most
$$
C(R^{-1}+\delta R^{J+2}),\qquad R\ge1.
$$
Choose $R$ first, large enough that the $B$ error is below $1/4$ and the error in $\sum q_jp_j$ is below $1/8$, and then choose a sufficiently small fixed $\delta>0$ retaining strict margins. Round $B$ and $\sum q_jp_j$ to obtain the integers $B,V$. The corrected decoder is
$$
E=2V-B,\qquad \beta_1=V-B+1.
$$
Thus increasing the high shift is not asserted to tolerate a previously prescribed arbitrary noise level; the design and its positive tolerance are chosen in that order from the stated bounds.

For the alternative count use $J=V_{\max}$ and pad the $h$ multiset with zeros to that length. Its first $V_{\max}$ power sums identify the padded polynomial by Newton identities, with repetitions allowed. For each fixed $V$ the moment image of $[h_{\min},h_{\max}]^V$ is compact. Images for different $V$ are disjoint, since the padded polynomial has exactly $V_{\max}-V$ zero roots. Finitely many such compact images have positive separation. The same Vandermonde extraction, with large $R$ and then small positive tolerance, permits a nearest-image decoder for $V$ and rounding for $B$.

The higher terms are necessary information when $V$ is unknown. A single interval of length three and a triangle of three unit intervals, with all $c_e=\rho_e=m_v=1$, both have $A=3$ and $B=3$. Their rational parts in (34.1) are respectively $1/x+2/(x+1)$ and $3/(x+2)$, and their $(V,E,\beta_1)$ are $(2,1,0)$ and $(3,3,1)$. Their next coefficients are $-2/x^2$ and $-6/x^2$. This also directly checks the sign in the decoder. ∎

## 36. Sources, scope and verification for sections 28–35

These sections publish ordinary mathematics derived from the calibrated physical model and the following retained source proofs: `collapse-noise-transition.txt` §§1–3; `low-frequency-spectrum-obstruction.txt` §§1–2 with its rank fixture; `low-frequency-spectrum-quantitative.txt`, including its explicit confluent certificate and sequential coarea proof; and `dynamic-mass-topology-from-spectrum.txt`. The linked clarification in §28 follows `continuation-publication/final-math-readback-note.txt`. These are author-pipeline source artifacts, rather than external literature citations. The earlier source attribution, authorship and license remain in force. No external first-solve or priority claim is made.

The independent `collapse-band-audit/audit.txt` checked the uniform collapse, physical cluster, deterministic matching and conditional Borel coarea arguments. The independent `topology-quantitative-audit/audit.txt` checked the rational asymptotic, finite design and quantitative Borel-risk proof, and requested the Betti sign correction incorporated in §35. Its final confluent verification addresses the explicit-proof request from `low-band-oracle-audit.txt`. The exact source replay `low-frequency-spectrum-replay.py` verifies both physical support counts, the common polynomial and the rank minors. These checks provide ordinary proof and exact-algebra evidence, without a Lean/kernel claim.

For §§29–30, $t>0$ is known and the physical calibration and common $\nu$ are fixed. The value $t=0$ is only a compactification used for uniform estimates. The actual low-cluster conclusion additionally requires the stated pole gap, small positive $t$, complete hidden topology and known $N$; its degree-one transfer requires zero grounds. Sections 31–33 concern at most four exact scalar traces in the prescribed scaled band, without internal coordinate sensors, under one prior fixed independently of the policy and seed. Sections 34–35 require positive dynamic vertex masses, zero grounds, connectedness and at least one edge; finite-design uniformity additionally requires the displayed bounds. There is no conflict between the two frequency conclusions: in the low-band family $h_v=2/M$ at hidden vertices, so no positive $h_{\min}$ persists as $M\to\infty$.

This publication uses Theory's checked-in append and intake skills, source-scoped native ingestion and new-atom readbacks, old-byte preservation, capacity and diff checks, and the ordinary required-check publication path. Lean declarations and freezing are separate future work in the main repository; no such mutation or completed formalization is asserted here.

## 追加锚（本行以下为增补区）

## 37. Uniform finite recovery without a lower incident ratio

Keep the physical model of §34: a connected finite metric multigraph with at least one edge, positive constant edge conductivity and capacity density, positive dynamic vertex masses, zero grounds, continuity and physical vertex flux. Loops count twice in every incidence sum. Write
$$
A_e=\ell_e\sqrt{\rho_e/c_e},\qquad C_e=\sqrt{c_e\rho_e},\qquad
h_v=\sum_{e\ni v}\frac{C_e}{m_v}.
$$
The bounds in this section are
$$
V\le V_{\max},\qquad E\le E_{\max},\qquad
0<a_{\min}\le A_e\le a_{\max}<\infty,\qquad
h_v\le h_{\max}<\infty. \tag{37.1}
$$
There is no positive lower bound on $h_v$ or on individual normalized incidences. Every physical graph still has $h_v>0$; zero incidences will enter only through a compact response extension.

### Theorem 37.1. Counts and effective lengths remain uniformly recoverable

Under (37.1), a finite common set of positive global scalar resolvent frequencies and a positive common additive error tolerance determine $V$, $E$ and $\beta_1=E-V+1$. The frequencies and tolerance depend only on the bounds in (37.1). For any prescribed positive accuracy, a finite common design also recovers the sorted effective edge lengths and sorted incident ratios to that accuracy, jointly with the counts.

The complete exact response determines both multisets, with multiplicities, throughout the compact response extension defined below, including the number of zero incident ratios. For an individual physical graph, the complete scalar spectrum therefore determines the effective length multiset in addition to the invariants in Theorem 34.1. This last exact assertion needs no uniform bounds on a class: bounds can be chosen for the two fixed finite graphs being compared.

This theorem asserts the existence of a design and its own positive tolerance. It supplies neither a sharp number of readings nor an explicit noise modulus. In particular it does not retain the $J+2$ bound or the polynomial decoder of §35 after setting $h_{\min}=0$.

### 37.2. A compact family retaining the physical trace identity

For each connected labelled topology $\tau$ permitted by the count bounds, give each endpoint incidence of $e$ the parameter $d_{e,v}\ge0$, with
$$
h_v=\sum_{e\ni v}d_{e,v}\le h_{\max}.
$$
For a loop its two endpoint parameters are equal. Let $K_\tau$ consist of these parameters and all lengths in $[a_{\min},a_{\max}]$. It is compact, and there are only finitely many such labelled topologies. The disjoint union $K=\coprod_\tau K_\tau$ is compact. Empty physical classes require no recovery assertion.

The actual physical parameters map into this space by $d_{e,v}=C_e/m_v$. We deliberately use a larger compact surrogate: arbitrary incidence data need not satisfy all compatibility conditions for common physical edge coefficients and vertex masses. Alternatively, one can take the closure of the realized parameter image in each $K_\tau$. The argument below holds on the larger space and therefore on that closure.

For an edge with endpoint labels $v,w$, start with the two-coordinate block
$$
B_e(x)=
\begin{pmatrix}
d_{e,v}\coth(A_ex)&-\sqrt{d_{e,v}d_{e,w}}\operatorname{csch}(A_ex)\\
-\sqrt{d_{e,v}d_{e,w}}\operatorname{csch}(A_ex)&d_{e,w}\coth(A_ex)
\end{pmatrix}.
$$
Let $J_e:\mathbb R^V\to\mathbb R^2$ read the two endpoint values; its two rows coincide for a loop. Define
$$
\widetilde M_p(x)=x^2I+x\sum_eJ_e^{\mathsf T}B_e(x)J_e,
\qquad p\in K. \tag{37.2}
$$
The central hyperbolic matrix is positive definite: its eigenvalues are $\tanh(A_ex/2)$ and $\coth(A_ex/2)$. Congruence by $\operatorname{diag}(\sqrt{d_{e,v}},\sqrt{d_{e,w}})$ makes $B_e$ positive semidefinite, including zero incidences. Endpoint assembly preserves this inequality. Thus
$$
\widetilde M_p(x)\succeq x^2I\qquad(x>0). \tag{37.3}
$$
In particular a loop with incidence parameter $d$ contributes exactly
$$
2xd\,[\coth(A_ex)-\operatorname{csch}(A_ex)]
=2xd\tanh(A_ex/2)
$$
to its vertex diagonal. Its contribution to $h_v$ is $2d$, not $d$.

On physical points, (37.2) is $D^{-1/2}M(x^2)D^{-1/2}$, where $D=\operatorname{diag}(m_v)$. The determinant changes by the $x$-independent factor $\det D$. Lemma 18.1 and the general-topology derivation in §34 therefore give the actual observable
$$
\begin{aligned}
F_p(x)&=2x\operatorname{Tr}(x^2+L_p)^{-1}\\
&=\sum_e[A_e\coth(A_ex)-1/x]
  +\frac d{dx}\log\det\widetilde M_p(x). \tag{37.4}
\end{aligned}
$$
On every other point of $K$, the second line defines $F_p$. Inequality (37.3) makes it well-defined, continuous jointly in $(p,x)$ for $x>0$, and real analytic in $x$. These statements also hold for its $x$ derivatives, locally uniformly away from $x=0$; no differentiability in $d$ at zero is needed. In particular subsequential compact limits of physical responses are represented by this formula.

We do not infer an operator limit on changing physical Hilbert spaces. Some surrogate points are not physical realizations at all. The topology label is that of the original graph; deleting zero-coupling edges or counting zero modes of an asserted limiting operator would change the question. The actual operator limits in Theorems 20.1 and 24.2 concern their stated, more specific collapse families.

## 38. An exact exponential expansion with rational coefficients

### Lemma 38.1. Expansion and absolute tail control

For every $p\in K$, set $A=\sum_eA_e$ and $H=\operatorname{diag}(h_v)$. For all sufficiently large $x$ there is an absolutely convergent expansion
$$
F_p(x)=q_p(x)+\sum_{\gamma\in\mathcal S_p\setminus\{0\}}
       [C_{p,\gamma}+r_{p,\gamma}(x)]e^{-\gamma x}, \tag{38.1}
$$
where
$$
\begin{aligned}
q_p(x)&=A+\frac{V-E}{x}+\sum_v\frac1{x+h_v},\\
\mathcal S_p&=\left\{\sum_e n_eA_e:n_e\in\mathbb Z_{\ge0}\right\},\\
C_{p,\gamma}&=2\sum_{\substack{e,\ m\ge1\\2mA_e=\gamma}}A_e,
\qquad r_{p,\gamma}(x)\text{ is rational and }O(x^{-1}).
\end{aligned} \tag{38.2}
$$
For a sufficiently large fixed $x_0$ there is $M_0<\infty$ such that, for every cutoff $L>0$ and $x\ge x_0$,
$$
\sum_{\substack{\gamma\in\mathcal S_p\\\gamma\ge L}}
 |C_{p,\gamma}+r_{p,\gamma}(x)|e^{-\gamma x}
 \le M_0e^{-L(x-x_0)}. \tag{38.3}
$$
No rational dependence or global separation between the lengths is required.

Proof. Put $G=x^2I+xH$ and $N=G^{-1}(\widetilde M-G)$. The exact series
$$
\coth(A_ex)-1=2\sum_{m\ge1}e^{-2mA_ex},\qquad
\operatorname{csch}(A_ex)=2\sum_{m\ge0}e^{-(2m+1)A_ex}
$$
write $N$ as a sum of atomic matrix terms $B_\alpha(x)e^{-\lambda_\alpha x}$. Every $\lambda_\alpha$ is a positive integral multiple of one $A_e$, and every nonzero entry of $B_\alpha$ is a real constant divided by $x+h_v$, using its row label $v$. This follows from $G^{-1}x=\operatorname{diag}((x+h_v)^{-1})$. Assembly of a loop merely adds its diagonal atoms with their signs. The coefficients and their derivatives are rational; each coefficient is $O(x^{-1})$ and its derivative is $O(x^{-2})$.

Here is an absolute majorant that also justifies differentiation and regrouping. Replace the constants in each atomic entry by their absolute values. At a sufficiently large $x_0$, the sum $S_0$ of the norms of these majorant matrices times $e^{-\lambda_\alpha x_0}$ is less than $1/2$. The sum $T_0$ of the corresponding derivative majorants is finite: their entries are
$$
|b|\left[\frac1{(x_0+h_v)^2}
          +\frac{\lambda_\alpha}{x_0+h_v}\right]
 e^{-\lambda_\alpha x_0}.
$$
Both claims follow from geometric series and their first derivatives, since all lengths are positive. Use a fixed submultiplicative matrix norm dominated by entrywise absolute values. Thus $\|N\|<1$ for $x\ge x_0$, and
$$
\log\det\widetilde M
=\log\det G+\sum_{j\ge1}\frac{(-1)^{j+1}}j\operatorname{Tr}(N^j). \tag{38.4}
$$
The determinant ratio is positive by (37.3); the convergent series is its real logarithm. The absolute majorant for the differentiated $j$th trace term is at most $V S_0^{j-1}T_0$: differentiation has $j$ positions, cancelling the divisor $j$. Their sum is finite. This proves termwise differentiation as well as absolute convergence of the expanded products.

A differentiated product of $j\ge1$ coefficient factors still has at least one factor $(x+h_v)^{-1}$. Differentiating its exponential multiplies it by its fixed total exponent; differentiating a rational factor adds another denominator. At each fixed exponent the resulting rational coefficient is therefore $O(x^{-1})$. There are only finitely many terms at that exponent: $j$ and every harmonic index are bounded by the exponent divided by the smallest length. Meanwhile
$$
\frac d{dx}\log\det G=\frac Vx+\sum_v\frac1{x+h_v},
$$
and the edge part of (37.4) supplies exactly the constants $C_{p,\gamma}$ in (38.2). This proves (38.1).

For the tail, keep the uncollected atomic products in the differentiated series. Their rational absolute majorants decrease for $x\ge x_0$, because every denominator is a product of positive $x+h_v$. A term of total exponent $\gamma$ gains at most $e^{-\gamma(x-x_0)}$ relative to its majorant at $x_0$. The differentiated logarithm majorants have finite total mass by the preceding argument, as do the edge series majorants. Summing those with $\gamma\ge L$ gives (38.3); collecting equal exponents can only reduce this absolute bound. This uses majorants before cancellation, not an unproved monotonicity of the collected rational functions. ∎

### Lemma 38.2. Uniqueness, including noncommensurate lengths

If $F_p=F_{p'}$ on $x>0$, their rational terms and every collected exponential coefficient agree. In particular $C_{p,\gamma}=C_{p',\gamma}$ at every exponent, with missing coefficients interpreted as zero.

Proof. Work in the semigroup generated by both finite length lists. It is locally finite: below any finite cutoff, each nonnegative integer coefficient is bounded by that cutoff divided by the smallest generator. This remains true for rationally independent generators. There need not be a uniform lower gap between all consecutive exponents, and none is used.

Subtract the two expansions. Their positive-exponent tails decay exponentially, so $q_p-q_{p'}$ does too. A nonzero rational function has a nonzero leading Laurent term at infinity and cannot decay exponentially; hence the rational terms agree identically.

If any remaining rational coefficient differs, local finiteness supplies a least such exponent $\gamma_*$. The later exponents have a next possible value strictly above $\gamma_*$, say at least $\gamma_*+\eta$ with $\eta>0$. Applying (38.3) to those tails and dividing the identity by $e^{-\gamma_*x}$ makes the nonzero rational coefficient at $\gamma_*$ exponentially small, a contradiction. Thus the coefficient functions agree. Their limits at infinity are exactly $C_{p,\gamma}$, since the determinant corrections are $O(x^{-1})$. ∎

The argument requires the gap after one fixed exponent, not an unjustified global spacing assumption or a passage from a finite asymptotic truncation to an exact identity.

## 39. Recovering the effective geometry and the closed count invariant

### Proposition 39.1. Exact invariants of the compact response

Equality of two responses in $K$ implies equality of $E$, the entire effective edge length multiset, $V$, and the entire multiset of $h_v\ge0$.

Proof. If two finite length lists differ, let $A_*$ be their smallest length with different multiplicities. At $\gamma=2A_*$, all contributions to $C_\gamma$ from smaller lengths agree, and larger lengths cannot contribute. The remaining difference is $2A_*$ times the multiplicity difference. This contradicts Lemma 38.2. Thus the length lists, and in particular $E$, agree.

The rational term has expansion
$$
q_p(x)=A+\frac{B}{x}+O(x^{-2}),\qquad B=2V-E, \tag{39.1}
$$
even when some $h_v=0$. Its equality and the recovered $E$ give $V=(B+E)/2$. Each pole at $-h<0$ has residue equal to the multiplicity of the positive incident ratio $h$. The number of zero ratios is $V$ minus the sum of these residues. Equivalently the residue at zero is $V-E+n_0$, where $n_0$ is the zero-ratio multiplicity. Reading that residue as $V-E$ at a boundary point would be incorrect. ∎

For the connected physical graphs the decoded first Betti number is $E-V+1$, also $V-B+1$. The zero-incidence boundary does not change the topology label whose counts are decoded. These statements recover counts and impedance invariants; they do not reconstruct adjacency, identify which length belongs to which edge, or recover individual physical masses, conductivities or densities. In particular the negative poles recover incident ratios, not vertex masses.

## 40. Compact separation produces a common finite noisy design

Proof of Theorem 37.1. Use the continuous raw response
$$
T_p(x)=F_p(x)/(2x),
$$
which is the actual scalar resolvent trace on physical points. Consider the finite union of compact products $K_\tau\times K_\sigma$ whose count pairs $(V,E)$ differ. For every point of this union, Proposition 39.1 gives a positive $x$ at which the two responses differ. Continuity in $x$ gives such a positive rational $x$ as well. The sets
$$
\{(p,p'):|T_p(x)-T_{p'}(x)|>0\},\qquad x\in\mathbb Q_{>0},
$$
are an open cover. A finite subcover selects $x_1,\ldots,x_N$, common to all models. The continuous function
$$
\max_{1\le i\le N}|T_p(x_i)-T_{p'}(x_i)|
$$
is positive on this compact union, so its minimum $\delta$ is positive. If there are no different count pairs, count recovery is already trivial. The resolvent shifts are $s_i=x_i^2$.

For each count pair form its compact sampled response image. Return the pair with smallest distance in maximum norm from the observed vector, breaking ties in a fixed order. These distances are continuous functions of the data, so the decoder is Borel. If every raw reading error is at most $\delta/4$, the true image is within $\delta/4$, whereas every different count image is at least $3\delta/4$ away. Thus all three counts are recovered uniformly.

For approximate lengths fix $\epsilon_A>0$. Add to the cover's domain all pairs with equal $(V,E)$ whose sorted length lists differ by at least $\epsilon_A$ in maximum norm. These subsets are compact, including collisions of lengths. For incident-ratio recovery with accuracy $\epsilon_h>0$, also add the equal-count pairs whose sorted $h$ lists differ by at least $\epsilon_h$. They too are compact, including zero entries and repetitions. Proposition 39.1 excludes equality of full responses on any of these pairs. The same finite-subcover and positive-minimum argument applies to the enlarged domain.

A nearest sampled-response fit in $K$ then gives the desired approximate invariants. If a Borel finite-output rule is preferred, take a finite catalogue of parameter representatives whose sampled images form a net of radius $\zeta<\delta/4$ for the compact sampled image of $K$. Choose the nearest catalogue image, with fixed ties. Its response vector differs from the truth by at most twice the reading error plus $\zeta$, hence by less than $\delta$ when the error is at most $\delta/4$. It consequently has the same counts and both sorted-list errors strictly below their prescribed accuracies. This also proves the joint approximate assertion without a measurable-minimizer assumption. ∎

Compactness here supplies a finite design for fixed bounds and accuracies; it does not quantify the size of the design or its separation margin. No uniform spacing between distinct lengths, positive lower vertex mass, or positive lower individual coupling was inserted. The tolerance may be extremely small, because the proof distinguishes exponentially small terms. It is not a tolerance uniform over unbounded rescalings of the chosen frequencies, nor a promise of exact continuous-parameter recovery from bounded-error data. The four-query scaled-band statements in §§31–33 are unaffected: they restrict the number and location of queries, whereas this theorem gives an unspecified finite number.

## 41. A separate physical obstruction to polynomial truncation

### Proposition 41.1. Positive physical models with collapsing algebraic data

Compare one interval of length three, $G_{\mathrm I}$, to a triangle of three unit edges, $G_\triangle$. For $0<t\le1$, give every edge conductivity and density $c_e=\rho_e=t$. Give the interval vertices mass $1$ and the triangle vertices mass $2$. All parameters are strictly positive at each $t>0$, all masses and lengths are fixed, and every edge diffusivity is one. The effective lengths are respectively $\{3\}$ and $\{1,1,1\}$; all incident ratios are $t$. Both graphs have
$$
A=3,\qquad B=2V-E=3,
$$
but their $(V,E,\beta_1)$ are $(2,1,0)$ and $(3,3,1)$.

For their rational terms in (38.2),
$$
q_{\mathrm I,t}(x)=3+\frac1x+\frac2{x+t},\qquad
q_{\triangle,t}(x)=3+\frac3{x+t},
$$
so
$$
q_{\mathrm I,t}(x)-q_{\triangle,t}(x)=\frac{t}{x(x+t)}. \tag{41.1}
$$
Their positive-order vertex moments satisfy
$$
p_j(G_{\mathrm I})=2t^j,\qquad p_j(G_\triangle)=3t^j,
\qquad \max_{1\le j\le J}|p_j(G_{\mathrm I})-p_j(G_\triangle)|=t\to0 \tag{41.2}
$$
for every fixed $J\ge1$. The displayed maximum uses $0<t\le1$. More generally, every fixed polynomial $P$ with $P(0)=0$ has discrepancy $|P(t)|\to0$. Thus the finite algebraic coefficient vectors $(A,B,p_1,\ldots,p_J)$ have no positive inter-topology separation on a class containing these models. For $t$ sufficiently small they obey any prescribed positive $h_{\max}$, provided the count and length bounds admit the two supports.

In particular $Q(h)=1-(1-h/h_{\max})^J$ tends to zero at $h=t$, so $\sum_vQ(h_v)$ tends to zero on each graph instead of approximating its positive vertex count. This rules out a uniform bounded-error integer margin for this fixed-degree method when $h_{\min}$ is removed. It is closeness of exact coefficient vectors, not exact equality of all their entries; it makes no impossibility assertion about noiseless finite-moment inversion.

### Proposition 41.2. What happens to the actual scalar traces

For these very physical models the normalized matrices are
$$
\widetilde M_{G,t}(x)=x^2I+tK_G(x),
$$
where $K_G$ and its derivative are bounded on each compact positive $x$ interval. Hence, locally uniformly there,
$$
\frac d{dx}\log\det\widetilde M_{G,t}(x)=\frac{2V_G}{x}+O(t).
$$
Substituting the actual edge contributions in (37.4) gives
$$
\lim_{t\downarrow0}[F_{\mathrm I,t}(x)-F_{\triangle,t}(x)]
=3[\coth(3x)-\coth x]<0\qquad(x>0). \tag{41.3}
$$
This limiting difference is nonzero at every fixed finite frequency. Its magnitude is $O(e^{-2x})$ as $x\to\infty$.

For any fixed finite list $c_i>0$, with $c_*=\min_i c_i$, it follows that
$$
\begin{aligned}
\limsup_{t\downarrow0}\max_i
 |F_{\mathrm I,t}(Rc_i)-F_{\triangle,t}(Rc_i)|
 &=O(e^{-2Rc_*}),\\
\limsup_{t\downarrow0}\max_i
 |T_{\mathrm I,t}(Rc_i)-T_{\triangle,t}(Rc_i)|
 &=O(R^{-1}e^{-2Rc_*})
\end{aligned} \tag{41.4}
$$
as $R\to\infty$. These are iterated limits: first $t\downarrow0$ at each fixed $R$, then $R\to\infty$. Equivalently one can choose a sufficiently small positive $t$ for each large $R$. No uniform estimate in an arbitrary joint path $(R,t)$ is being inferred from the local $O(t)$ estimate.

Consequently no positive additive error radius can work uniformly over all these unbounded frequency rescalings. This is compatible with Theorem 37.1, whose particular fixed design has its own separation margin. Moreover shrinking absolute raw traces at large shifts is not specific to vanishing incident ratios; the obstruction specific to the polynomial argument is (41.2). Neither (41.3) nor (41.4) says that every fixed finite set of exact scalar readings fails, or that these two graphs are isospectral. Their remaining edge signature is precisely information retained in §§38–40.

One may instead take $c_e=\rho_e=1$ and masses $t^{-1}$ on the interval and $2t^{-1}$ on the triangle. It gives the same normalized incidences and responses. The bounded-mass realization above establishes that mass blowup is unnecessary.

## 42. Antecedents, audit corrections and scope

The direct antecedents in this manuscript are Lemma 18.1 and (18.1), which include dynamic masses in the actual trace identity; Theorem 34.1 and (34.1), which extract the rational incident-ratio invariant on arbitrary positive physical graphs; and Theorem 35.1, which uses a positive lower incident ratio to turn finitely many algebraic coefficients into a uniform count decoder. Theorems 20.1 and 24.2 explain, on their specific physical collapse families, why removing an edge before taking a normalized limit discards retained spectral summands. None of those operator-limit theorems is assumed for the larger surrogate in §37.2. The interval/triangle comparison in the last paragraph of §35 is the physical antecedent of §41, now scaled to make the incident ratios vanish.

The conormal and loop assembly also appear in [*Finite data and static dissipation in passive metric-graph diffusion*](PASSIVE_METRIC_GRAPH_DIFFUSION.md), Theorem 1.1 and its proof. That construction has an edgewise heat-capacity measure and port observables; its design masses are not a substitute for the positive dynamic vertex masses used here. Its prescribed-port aliases, Theorem 2.1, do not imply an alias for the global scalar trace. The general metric-graph spectral background cited in §22 remains applicable. The new step here is the exact expansion with rational coefficients, including its absolute tail estimate, followed by compact separation. No claim of external priority or of a universal graph-isomorphism inverse theorem is made.

The recovery source is the author-pipeline proof `crossdomain-dec06-round5/hodge-zero-incidence-recovery.txt`; its earlier source is `metric-hidden-dirichlet-hodge-20261205/dynamic-mass-topology-from-spectrum.txt`. The separate Pro response `crossdomain-dec06-round5/hodge-oracle-answer.txt` supplies the physical degeneration in §41. An independent audit checked these sources against Theory revision `ce715f744f469326e01f7426e0b5ab824f28a81f`, with main-repository reference `b7e2e8f22ff7b502289e8498361ce77b7ff98afd`. The present append makes explicit the local, rather than global, exponent gap; uses uncollected absolute majorants for rational coefficient tails; assembles both loop incidences; separates surrogate response limits from physical operator limits; and corrects “positive masses” to “positive incident ratios” when reading negative-pole residues. It also restricts the moment maximum in (41.2) to $0<t\le1$ and preserves the iterated-limit and fixed-design scope of the Pro example.

These are ordinary mathematical results and independent analytic checks. Exact-algebra and numerical replays can check the displayed fixtures but do not replace the proofs. No Lean/kernel formalization is claimed.

## 追加锚（本行以下为增补区）

## 43. A universal number of exact physical trace samples

Continue the zero-incidence response extension of §§37–41, at the current published baseline. The physical model remains that of §34: positive constant edge conductivity and capacity density, positive dynamic vertex masses, zero grounds, continuity, and physical flux balance on a connected finite metric multigraph with at least one edge. Both incidences of a loop are retained. Write
$$
A_e=\ell_e\sqrt{\rho_e/c_e},\qquad C_e=\sqrt{c_e\rho_e},\qquad
d_{e,v}=C_e/m_v,\qquad h_v=\sum_{e\ni v}d_{e,v}.
$$
The identifiable incidence invariant below is the multiset of vertex totals $h_v$, not the individual endpoint values $d_{e,v}$.

Fix positive integer bounds $V_{\max},E_{\max}$ and, for the uniform noisy assertion, bounds
$$
0<a_{\min}\le A_e\le a_{\max}<\infty,\qquad
0\le h_v\le h_{\max}<\infty. \tag{43.1}
$$
As in §37.2, for each permitted labelled topology take all nonnegative endpoint incidences with these total bounds, imposing equality of the two incidences of a loop. This is a compact surrogate containing the closure of the physical parameter image. The finite disjoint union over topologies is denoted $K$. Using the larger surrogate makes no assertion that all its points have physical realizations or represent operator limits.

Let $J_e$ read an edge's two endpoint coordinates, with identical rows for a loop, and set
$$
\begin{aligned}
B_e(x)&=\begin{pmatrix}
d_{e,v}\coth(A_ex)&-\sqrt{d_{e,v}d_{e,w}}\operatorname{csch}(A_ex)\\
-\sqrt{d_{e,v}d_{e,w}}\operatorname{csch}(A_ex)&d_{e,w}\coth(A_ex)
\end{pmatrix},\\
\widetilde M_p(x)&=x^2I+x\sum_eJ_e^{\mathsf T}B_e(x)J_e,\\
F_p(x)&=\sum_e[A_e\coth(A_ex)-1/x]
                  +\frac d{dx}\log\det\widetilde M_p(x),\qquad
T_p(x)=\frac{F_p(x)}{2x}. \tag{43.2}
\end{aligned}
$$
Every $B_e$ is positive semidefinite, since it is a diagonal congruence of the positive matrix with diagonal $\coth(A_ex)$ and off-diagonal $-\operatorname{csch}(A_ex)$. Consequently $\widetilde M_p(x)\succeq x^2I$ for $x>0$, also at zero incidence. On physical points $T_p(x)=\operatorname{Tr}(x^2+L_p)^{-1}$ by Lemma 18.1 and the general-topology derivation of (34.1). Formula (43.2) defines its continuous extension on $K$.

### Theorem 43.1. Any prescribed design of the stated size suffices

Put
$$
L_*=(2V_{\max}+3)^{2E_{\max}},\qquad
M_*=(4V_{\max}+2)L_*. \tag{43.3}
$$
For **any prescribed $M_*$ distinct positive numbers** $x_1,\ldots,x_{M_*}$, exact agreement of the raw scalar traces $T_p(x_i)=T_{p'}(x_i)$ implies $F_p=F_{p'}$ on $(0,\infty)$. It therefore implies equality of $V,E,\beta_1=E-V+1$, the effective edge-length multiset, and the vertex-total multiset, with all multiplicities and zero totals included. The physical resolvent shifts are $s_i=x_i^2$; thus the assertion also allows any prescribed $M_*$ distinct positive shifts. For example, one may fix $x_i=i x_*$ for any fixed $x_*>0$.

On the compact class (43.1), each such fixed design admits a Borel count decoder and a strictly positive uniform additive-noise tolerance for the raw readings. For each prescribed positive accuracy in the two sorted multisets, the **same design and sample count** admit a Borel decoder with a positive uniform tolerance giving that accuracy and the exact counts jointly. The tolerances may depend on the chosen design and, for continuous invariants, on the requested accuracies. No positive lower bound on incidence, spacing of lengths, commensurability, or distinctness of totals is required.

The bound is a universal sufficiency bound, not a minimal sample count or an explicit noise modulus. The exact-equality implication uses only the count bounds, positive edge lengths, and finite nonnegative incidences; the compact bounds in (43.1) are needed for its uniform noisy consequence.

## 44. Clearing the exact physical characteristic expression

For one parameter point, suppress its subscript and define
$$
S(x)=\prod_{e=1}^E\sinh(A_ex),\qquad
\mathcal D(x)=S(x)\det\widetilde M(x),\qquad
N(x)=S(x)\widetilde M(x),\qquad P(x)=\det N(x). \tag{44.1}
$$
The scalar functions $S$, $\mathcal D$ and $P$ are positive on $x>0$. Direct differentiation of the physical identity (43.2), without discarding any edge contribution, gives
$$
F(x)=\frac{\mathcal D'(x)}{\mathcal D(x)}-\frac Ex,
\qquad
\mathcal D(x)=\frac{P(x)}{S(x)^{V-1}},
\qquad
F(x)=\frac{P'}P-(V-1)\frac{S'}S-\frac Ex. \tag{44.2}
$$
Equivalently $F=(\log(x^{-E}\mathcal D))'$. The normalization $x^{-E}$ must not be dropped. It is the same edge-Dirichlet normalization underlying the characteristic construction of §24.1. For the finite-zero argument it is enough to use $P$, which clears every entry denominator before taking a determinant; no polynomial assertion about a quotient in (44.2) is needed.

Each entry of $N$ is a real exponential polynomial
$$
\sum_{\lambda}p_{\lambda}(x)e^{\lambda x},\qquad
\deg p_{\lambda}\le2,\qquad
\lambda\in\left\{\sum_{e=1}^E\epsilon_eA_e:
                          \epsilon_e\in\{-1,0,1\}\right\}. \tag{44.3}
$$
Indeed, the free diagonal term is $x^2S$. A $\coth(A_ex)$ term becomes $x\cosh(A_ex)\prod_{f\ne e}\sinh(A_fx)$ times its incidence coefficient. A $\operatorname{csch}(A_ex)$ term becomes $x\prod_{f\ne e}\sinh(A_fx)$ times its coefficient. These are exact expressions on $x>0$ and finite exponential expressions on the whole real axis.

The determinant therefore has a representation
$$
P(x)=\sum_{m\in\{-V,\ldots,V\}^E}
             p_m(x)\exp\!\left(x\sum_e m_eA_e\right),
\qquad \deg p_m\le2V. \tag{44.4}
$$
After collecting equal real exponents its support has at most $(2V+1)^E$ elements. Its highest polynomial-degree part is exactly $x^{2V}S(x)^V$: obtaining $2V$ requires the free $x^2S$ term in every determinant row. Since $S^V\not\equiv0$, the collected exponential-polynomial degree is exactly $2V$. We will only need the upper bound. Relations or collisions among the lengths can identify exponent vectors; they cannot increase the degree or the number of distinct exponents.

For two models $G,H$, multiplication of $F_G-F_H$ by the positive quantity $xP_GP_HS_GS_H$ gives the exact numerator
$$
\begin{aligned}
\mathcal R_{G,H}(x)={}&x\bigl[
P_G'P_HS_GS_H-P_H'P_GS_GS_H\\
&\quad -(V_G-1)S_G'S_HP_GP_H
             +(V_H-1)S_H'S_GP_GP_H\bigr]\\
&\quad +(E_H-E_G)P_GP_HS_GS_H. \tag{44.5}
\end{aligned}
$$
Its polynomial degree and number of distinct real exponents satisfy
$$
\begin{aligned}
\deg_{\rm pol}\mathcal R_{G,H}&\le2(V_G+V_H)+1\le4V_{\max}+1,\\
\#\operatorname{supp}\mathcal R_{G,H}
&\le(2V_G+3)^{E_G}(2V_H+3)^{E_H}\le L_*. \tag{44.6}
\end{aligned}
$$
For the second inequality, temporarily regard the two edge lists as separate generators. Every exponent is of the form
$$
\sum_{e\in G}m_eA_e+\sum_{f\in H}n_fA_f,
\qquad |m_e|\le V_G+1,\quad |n_f|\le V_H+1.
$$
Differentiation changes polynomial coefficients but introduces no new exponent. Collection is then performed in the real numbers, including coincidences between the two models.

The added $1$ in the degree bound in (44.6) cannot generally be removed for this numerator. Its coefficient at polynomial degree $2(V_G+V_H)+1$, regarded as a finite exponential sum, is
$$
S_G^{V_G}S_H^{V_H}(S_G'S_H-S_H'S_G). \tag{44.7}
$$
For example, compare two physical one-vertex, one-loop graphs of different effective lengths $A,B>0$. Then $S_G=\sinh(Ax)$ and $S_H=\sinh(Bx)$, and the last factor is nonzero when $A\ne B$. Thus this numerator really has degree $5$ when $V_G=V_H=1$, even with strictly positive masses and conductivities. This corrects the degree-reduction comment in the Pro audit. Additional factorizations can yield other valid bounds; no such reduction is used in (43.3).

Loops and parallel edges require no exceptions in this calculation. A loop with its common endpoint incidence $d$ contributes
$$
2xd[\coth(A_ex)-\operatorname{csch}(A_ex)]
=2xd\tanh(A_ex/2) \tag{44.8}
$$
to one vertex diagonal and contributes $2d$ to $h_v$. After multiplication by $S$ it is $2xd(\cosh(A_ex)-1)\prod_{f\ne e}\sinh(A_fx)$, still of form (44.3). Each parallel edge is kept as its own factor in $S$, including when lengths coincide. Neither merging equal-length edges nor treating a loop as two independent vertices is permitted.

## 45. A real-zero bound with multiplicities

### Lemma 45.1. Real exponential polynomials

Let
$$
f(x)=\sum_{j=1}^{\ell}e^{\lambda_jx}p_j(x),
\qquad \lambda_1<\cdots<\lambda_\ell\in\mathbb R,
\qquad 0\ne p_j\in\mathbb R[x],\quad d_j=\deg p_j.
$$
If $f\not\equiv0$, its real zeros on any interval, counted with their analytic multiplicities, number at most
$$
\sum_{j=1}^{\ell}(d_j+1)-1. \tag{45.1}
$$
In particular a common degree bound $d_j\le D$ gives $\ell(D+1)-1$.

Proof. For one exponent this is the polynomial zero bound, since a nonvanishing exponential preserves multiplicities. For more exponents divide by $e^{\lambda_1x}$ and differentiate $r=d_1+1$ times. The first polynomial disappears. Each remaining term becomes
$$
e^{(\lambda_j-\lambda_1)x}
   (\partial_x+\lambda_j-\lambda_1)^r p_j(x),\qquad j\ge2.
$$
For $c\ne0$, $(\partial_x+c)^r$ is triangular on polynomials, with nonzero diagonal $c^r$. It preserves the degree and nonzeroness of each $p_j$. A sum with distinct real exponents and nonzero polynomial coefficients cannot vanish identically: divide by its largest exponential and use polynomial growth at positive infinity. Thus the induction hypothesis applies to this derivative.

For a finite collection of ordered zeros of total multiplicity $Z$, one derivative retains multiplicity at least $m-1$ at each zero of multiplicity $m$ and has a zero between consecutive distinct zeros. Repeated Rolle's theorem therefore gives at least $Z-r$ zeros counted with multiplicity after $r$ derivatives whenever $Z\ge r$. The induction bound yields
$$
Z\le r+\sum_{j=2}^{\ell}(d_j+1)-1
     =\sum_{j=1}^{\ell}(d_j+1)-1.
$$
The case $Z<r$ already satisfies the bound. Applying the argument to arbitrary finite selections proves it on unbounded intervals as well. ∎

Apply Lemma 45.1 to the collected numerator (44.5). If it is nonzero, it has at most
$$
L_*(4V_{\max}+2)-1=M_*-1 \tag{45.2}
$$
real zeros counted with multiplicity. Agreement of $M_*$ distinct positive raw readings supplies $M_*$ distinct zeros, since $2x$ and the clearing denominator are nonzero there. Hence $\mathcal R_{G,H}\equiv0$ and (44.2) gives equality of the full responses on $x>0$.

This argument also allows equality of jets with total multiplicity at least $M_*$, when derivatives are actually observed. Multiplication by a nonzero analytic factor and the coordinate change $s=x^2$ preserve zero order on the positive axis. Repeated readings of the same value without derivative information do not count as higher multiplicity measurements.

No rate-separation assumption is hidden in this proof. At any collision of lengths or exponent sums, collect identical exponents and add their polynomial coefficients, dropping zero coefficients. The number of exponent groups can only decrease, and the bound on each polynomial degree remains valid. Arbitrarily close distinct exponents are covered by exactly the same Rolle argument. The universal bound thus includes repeated lengths, rational dependencies, rationally independent lengths and their coalescing limits; it supplies no uniform numerical conditioning as exponents approach each other.

To finish the exact invariant assertion of Theorem 43.1, recall explicitly the full-response uniqueness mechanism from §§38–39. For sufficiently large $x$, the exact response has the absolutely convergent expansion
$$
\begin{aligned}
F_p(x)&=q_p(x)+\sum_{\gamma>0}[C_{p,\gamma}+r_{p,\gamma}(x)]e^{-\gamma x},\\
q_p(x)&=A_{\rm tot}+\frac{V-E}{x}+\sum_v\frac1{x+h_v},\\
C_{p,\gamma}&=2\sum_{e,\,k\ge1:\ 2kA_e=\gamma}A_e,
\qquad r_{p,\gamma}\text{ rational and }O(x^{-1}). \tag{45.3}
\end{aligned}
$$
The determinant corrections have no constant coefficient at infinity: writing $G=x\operatorname{diag}(x+h_v)$, every coefficient of $G^{-1}(\widetilde M-G)$ has a factor $(x+h_v)^{-1}$. Expanding and differentiating $\log\det(I+G^{-1}(\widetilde M-G))$ preserves at least one such factor. Absolute majorants of the uncollected products justify regrouping and give an exponentially decreasing tail beyond each fixed exponent cutoff, as in Lemma 38.1.

The semigroup generated by the two finite positive length lists is locally finite, even for noncommensurate lengths. A rational difference cannot decay exponentially at infinity; subtracting the rational parts and then taking the least differing exponent therefore identifies every coefficient in (45.3). Only the positive gap after that one exponent is used, not a global spacing of the semigroup. At the smallest length $A_*$ with unequal multiplicities, the coefficient $C_{2A_*}$ would differ by $2A_*$ times their multiplicity difference, after cancellation of contributions from shorter lengths. Thus the length multiset, including $E$, agrees. The Laurent coefficient of $q_p$ at infinity is $2V-E$, so $V$ agrees as well. The vertex-total recovery is detailed in §47.1. This supplies the needed implication on the compact surrogate as well as on physical points.

## 46. Measurable decoding and uniform noise for the same design

Fix one of the designs in Theorem 43.1 and use raw observations
$$
\Phi(p)=(T_p(x_i))_{i=1}^{M_*}\in\mathbb R^{M_*}.
$$
This map is continuous on $K$. For each nonempty count class $c=(V,E)$ let $K_c$ be the finite union of the corresponding compact parameter sets and $Y_c=\Phi(K_c)$. Theorem 43.1 makes $Y_c$ and $Y_{c'}$ disjoint when $c\ne c'$. If at least two count classes occur, then
$$
\delta_{\rm count}=
\min_{c\ne c'}\operatorname{dist}_{\infty}(Y_c,Y_{c'})>0. \tag{46.1}
$$
Only finitely many nonempty classes occur. For one class the count decoder is constant and any positive tolerance can be used.

Choose a fixed order of the count classes and define
$$
\widehat c(y)=\text{first minimizer of }
             \{\operatorname{dist}_{\infty}(y,Y_c):c\}. \tag{46.2}
$$
Each distance is a continuous, $1$-Lipschitz function of $y$. With finitely many choices and fixed ties, (46.2) is Borel measurable. If $p\in K_c$ and $\|y-\Phi(p)\|_\infty<\delta_{\rm count}/2$, the distance to $Y_c$ is strictly smaller than the distance to every different count image. In particular reading errors at most $\delta_{\rm count}/4$ guarantee the exact count pair and hence $\beta_1$. The distances here are defined for the original raw trace units; a noise bound for $F$ must first be converted using its fixed factors $2x_i$.

For joint approximate recovery let $\epsilon_A,\epsilon_h>0$. Form the finite union of compact sets of pairs in $K\times K$ with different count pairs, or with equal counts but sorted length vectors at maximum distance at least $\epsilon_A$, or with equal counts but sorted vertex-total vectors at maximum distance at least $\epsilon_h$. Sorting is continuous on each fixed-size vector space, including repeated entries and zeros. Every pair in this compact union has different sampled responses, by Theorem 43.1. If the union is nonempty, the minimum
$$
\delta_\epsilon=
\min\{\|\Phi(p)-\Phi(p')\|_\infty:
                      (p,p')\text{ in this union}\}>0 \tag{46.3}
$$
exists. If it is empty, all proposed output invariants are already within their required accuracies and have the same counts.

A finite-output Borel rule avoids a measurable-selection assumption. Choose finitely many representatives $p_1,\ldots,p_N\in K$ whose images form a net of radius $\zeta<\delta_\epsilon/4$ in $\Phi(K)$. Choose the nearest representative image, with a fixed rule for ties, and return its counts and sorted vectors. If $p$ is the truth and the reading error is at most $\eta=\delta_\epsilon/4$, the selected representative $p_j$ satisfies
$$
\|\Phi(p_j)-\Phi(p)\|_\infty
\le\zeta+2\eta<\delta_\epsilon. \tag{46.4}
$$
Its counts therefore agree with those of $p$, and its two sorted-vector errors are strictly below $\epsilon_A,\epsilon_h$. Every comparison defining this finite rule uses continuous distances, so it is Borel. This establishes the noisy assertion without assuming that individual physical parameters are identifiable or that an optimizer can be computed effectively.

The sample count and any fixed chosen locations are independent of $\epsilon_A,\epsilon_h$; the catalogue and tolerance need not be. Neither (46.1) nor (46.3) is an effective lower bound for the margin. Sections 41 and 35 already explain why the tolerance cannot be held fixed while all frequencies are sent arbitrarily high, and why the lower-bound-free result does not follow by truncating to finitely many algebraic high-frequency coefficients.

## 47. Vertex totals and a physical parallel-edge ambiguity

### 47.1. The poles belong to the rational component

The three distinct quantities obtained from (45.3) are
$$
\begin{aligned}
q_p(x)&=A_{\rm tot}+\frac{V-E}{x}+\sum_v\frac1{x+h_v},\\
q_p(x)&=A_{\rm tot}+\frac{2V-E}{x}+O(x^{-2})
                                      &&(x\to+\infty),\\
\operatorname*{Res}_{x=0}q_p(x)&=V-E+n_0,
                  \qquad n_0=\#\{v:h_v=0\}. \tag{47.1}
\end{aligned}
$$
Once the lengths give $E$, the coefficient $B=\lim_{x\to\infty}x(q_p(x)-A_{\rm tot})=2V-E$ gives $V=(B+E)/2$. At each distinct $h>0$, the rational function $q_p$ has a pole at $-h$ with residue equal to the multiplicity of $h$. There are no negative terms that could cancel those poles. The remaining number of totals is $n_0=V-\sum_{h>0}\operatorname{Res}_{-h}q_p$, equivalently
$$
n_0=\operatorname{Res}_{0}q_p-(V-E). \tag{47.2}
$$
This recovers the multiset of **vertex totals** $h_v$, including its zero entries. The poles do not recover individual vertex masses $m_v$, endpoint incidences $d_{e,v}$, conductivities or densities.

The negative real poles in this argument are poles of the uniquely identified rational zero-exponent component $q_p(x)$. They are not being identified as poles of the full physical resolvent trace. In particular, on a connected positive physical graph $L$ has one zero eigenvalue, so $F_p(x)=2/x+O(x)$ as $x\downarrow0$, whereas the residue of $q_p$ at zero is $V-E$ there. The large-$x$ expansion (45.3) does not justify evaluating its infinite tail at zero. Confusing that rational residue with the small-$x$ physical pole, or with the Laurent coefficient at infinity, gives incorrect count formulas.

### Proposition 47.2. Distinct positive endpoint incidences with the same complete spectrum

Take two vertices with fixed masses $m_1=m_2=1$, joined by two parallel edges. Give both edges physical length $A>0$ and set
$$
c_i=\rho_i=C_i>0,\qquad C_1+C_2=C\quad\text{fixed}. \tag{47.3}
$$
Every edge has diffusivity $c_i/\rho_i=1$, effective length $A_i=A$, and positive actual physical coefficients. At both endpoints $d_{i,1}=d_{i,2}=C_i$, so the shared-vertex physical consistency constraints hold exactly. The normalized current matrix is
$$
\widetilde M(x)=x^2I+xC
\begin{pmatrix}
\coth(Ax)&-\operatorname{csch}(Ax)\\
-\operatorname{csch}(Ax)&\coth(Ax)
\end{pmatrix}. \tag{47.4}
$$
It depends only on the sum $C$. The full edge contribution is always $2[A\coth(Ax)-1/x]$. Hence the complete actual scalar trace is independent of the positive split in (47.3). Equality of these scalar resolvent traces for all positive shifts implies equality of the spectra with multiplicities: their meromorphic continuations have the same poles and residues at the negatives of the discrete eigenvalues.

For example, $(C_1,C_2)=(1,3)$ and $(2,2)$ give the same full trace and spectrum with $C=4$, while their individual endpoint incidences differ even modulo edge permutation and vertex relabelling. More generally a continuous family of inequivalent positive splits exists. The total distributed capacity $A(C_1+C_2)$, vertex masses, physical lengths, diffusivities, count pair $(2,2)$, length multiset $\{A,A\}$, and total multiset $\{C,C\}$ all agree. Thus this ambiguity is compatible with, and sharply limits the interpretation of, Theorem 43.1.

An arbitrary pair of positive endpoint vectors in the enlarged surrogate need not be physical. For parallel edges between the same vertices, common masses require
$$
\frac{d_{i,1}}{d_{i,2}}=\frac{m_2}{m_1}
\quad\text{for every }i. \tag{47.5}
$$
In particular the audit's starting vectors $u=(1,2)$ and $r=(2,1)$, interpreted as $d_{i,1}=u_i^2$ and $d_{i,2}=r_i^2$, have ratios $1/4$ and $4$. No shared pair of positive vertex masses realizes them. Their common orthogonal-rotation invariance is an algebraic surrogate example, not that claimed physical construction. The fixed-sum family (47.3) supplies a fully physical replacement.

## 48. Antecedents, corrected audit attribution and scope

The direct physical antecedents are Lemma 18.1 and (18.1), Theorem 24.1's characteristic normalization, and the arbitrary-topology trace calculation (34.1). Theorem 35.1 supplies a different finite-design argument under a positive lower incident ratio. The lower-bound-free full-response uniqueness and compact extension used here are the development in §§37–41 from `crossdomain-dec06-round5/hodge-zero-incidence-recovery.txt`, independently rechecked through its local exponent ordering and uncollected absolute tail majorants. Its independent review is a separate, live source; the numbering here starts provisionally at §43 and does not assert that either append has already been integrated.

The determinant construction and the universal bound (43.3) come from the author-pipeline source `crossdomain-dec06-round5/hodge-exp-polynomial-sampling.txt`. The multiplicity version of the real exponential-polynomial zero bound is the classical Rolle/Chebyshev argument proved in Lemma 45.1. The finite exponential representation here comes from the actual normalized physical current matrix, rather than independent invented moment coordinates. The contribution is a sufficient universal finite count for those physical traces, including their compact zero-incidence response extension. No sharpness or external priority claim is made.

The separate [Pro audit](https://chatgpt.com/c/6b151c13-06bc-83ec-a975-5d11675b4324), retained as `crossdomain-dec06-round5/hodge-audit-oracle-answer.txt` with task identifier `573eb447-ad62-476d-b853-174596adde50`, supported the determinant comparison and compact separation, but contains errors that must not be inherited. In its rational calculation, $\log\det[x\operatorname{diag}(x+h_v)]$ differentiates to $V/x+\sum_v1/(x+h_v)$, not $2V/x+\sum_v1/(x+h_v)$. Thus the rational term, infinity coefficient and zero residue are precisely (47.1); its proposed $3V-E$ infinity coefficient and $2V-E+n_0$ zero residue are incorrect. Its claim that the degree in (44.5) could always be reduced to $2(V_G+V_H)$ is refuted by (44.7). Its rotated-vector construction does not obey (47.5) and is replaced by Proposition 47.2. The audit correctly warns against individual-endpoint recovery, but the term “incident ratios” in the antecedent's invariant theorem means the totals $h_v$ throughout. The proofs above, rather than uncorrected audit approval, support the present conclusions.

The physical loop conormal calculation also appears in [*Finite data and static dissipation in passive metric-graph diffusion*](PASSIVE_METRIC_GRAPH_DIFFUSION.md), Theorem 1.1 and its proof. Its port observables and purely edgewise heat measure differ from the dynamic-vertex scalar trace used here; its prescribed-port aliases do not furnish a global-scalar-trace alias. Proposition 47.2 is instead an explicit alias inside the physical model at issue.

The fixed references checked for this continuation are Theory `ce715f744f469326e01f7426e0b5ab824f28a81f` and main repository `b7e2e8f22ff7b502289e8498361ce77b7ff98afd`. This preparation contains ordinary analytic proofs, with separate native exact-algebra and numerical diagnostics. It does not claim Lean/kernel verification, graph-isomorphism recovery, reconstruction of individual physical coefficients, an effective noise margin, or completed source publication.

## 追加锚（本行以下为增补区）

## 49. Splitting the isospectral parallel-edge fiber by a local flux

Keep the exact physical family of Proposition 47.2. The two labelled edges have common length $A$, diffusivity one and conductivity equal to density, with positive values $C_1,C_2$ and known total $C=C_1+C_2$. Both dynamic vertex masses are one.

**Theorem 49.1 (One edge conormal value recovers the split).** At positive Laplace shift $x^2$, apply the balanced vertex current $J=(1,-1)^\top$. Read the conormal flux $q_1(x)$ into the named edge $e_1$ at the first endpoint, with sign convention $-C_1u'_1(0)$. Then
$$
q_1(x)=\frac{C_1 k_A(x)}{x+Ck_A(x)},\qquad k_A(x)=\coth(Ax)+\operatorname{csch}(Ax).
$$
One such scalar recovers both endpoint incidences on each edge. The exact inverse Lipschitz constant is $C+x/k_A(x)$. The full vertex heat and resolvent matrices are constant on this fiber.

Given endpoint values $U_1,U_2$, the interval solution is
$$
u_i(r)=\frac{U_1\sinh(x(A-r))+U_2\sinh(xr)}{\sinh(Ax)} .
$$
Therefore the two edge conormal matrices are $C_i xK_A(x)$ with $K_A(x)$ as in (47.4). They enter the vertex equation through their sum. The vector $J$ is an eigenvector of this matrix pencil, and its endpoint temperature is $U=J/(x^2+Cxk_A(x))$. Evaluating the first conormal of $e_1$ now gives the stated formula. Inverting its positive scalar multiplier gives the constant and $C_2=C-C_1$. At $x=1/A$, $k_A(x)=\coth(1/2)$. On $A\ge A_{\min}>0$ and $C\le C_{\max}$ the inverse constant is bounded above by $C_{\max}+1/(A_{\min}\coth(1/2))$. All vertex resolvent data use the same matrix (47.4), so their heat data agree by the Laplace correspondence.

The scalar is necessary in the sense that the original complete spectrum together with any vertex-only data has a continuum of positive splits. With a known interval $C_1\in[l,u]\subset(0,C)$ and one deterministic error of modulus at most $\delta$, the exact minimax absolute estimation error for the flux readout is
$$
\min\bigl((u-l)/2,\ \delta(C+x/k_A(x))\bigr).
$$
Compatible values form an interval of length at most twice the displayed quantity, and two attaining values have flux gap at most $2\delta$ and share a reading after choosing opposite bounded errors. The midpoint attains the bound. $\square$

## 50. The relative Dirichlet heat sector is visible to a local temperature source and readout

**Theorem 50.1 (Point-source heat and resolvent inverse).** In the same family, fix a point $a\in(0,A)$ on the named edge $e_1$. Let $G_{11}(s;a,a)$ be the diagonal thermal Green response to a unit point heat source at that point at shift $s>0$, and $K_{11}(t;a,a)$ the corresponding heat kernel value at age $t>0$. Define $G_{\rm av},K_{\rm av}$ using the single edge with conductivity and density $C$, the same length and the two original vertex masses. Then
$$
\begin{aligned}
G_{11}(x^2;a,a)&=G_{\rm av}(x^2;a,a)+(C_1^{-1}-C^{-1})g_D(x^2;a,a),\\
K_{11}(t;a,a)&=K_{\rm av}(t;a,a)+(C_1^{-1}-C^{-1})k_D(t;a,a),
\end{aligned}
$$
where the unweighted interval Dirichlet kernels are
$$
\begin{aligned}
g_D(x^2;a,a)&=\frac{\sinh(xa)\sinh(x(A-a))}{x\sinh(xA)},\\
k_D(t;a,a)&=\frac{2}{A}\sum_{n=1}^{\infty}e^{-(n\pi/A)^2t}\sin^2(n\pi a/A).
\end{aligned}
$$
Each multiplier is strictly positive. Any one of these local values recovers the labelled split, with exact difference law $|F(C_1)-F(C'_1)|=d|C_1-C'_1|/(C_1C'_1)$, where $d=g_D$ or $k_D$. For any pure vertex forcing, the interior temperature response at every edge point is independent of the split.

For the proof write
$$
v=(C_1u_1+C_2u_2)/C,\qquad r=u_1-u_2 .
$$
Both edges meet the same dynamic vertices, so $v$ shares the vertex values and $r$ vanishes at the endpoints. Both the heat-capacity inner product on edge functions and the energy form split. For the derivative part the identity is
$$
C_1|u'_1|^2+C_2|u'_2|^2=C|v'|^2+(C_1C_2/C)|r'|^2 ,
$$
and the identical weighted identity holds for the bulk inner product. The vertex coordinates are coupled only to $v$, with their original masses. The form domain therefore gives exactly the orthogonal sum of the single-edge dynamic-vertex problem and the Dirichlet interval. This proves invariance under vertex forcing, whose functional vanishes on the second summand.

Since $u_1(a)=v(a)+(C_2/C)r(a)$, the point source and the same point evaluation have coefficients $1,C_2/C$ in the two summands. The inverse or heat kernel for $r$ carries $(C_1C_2/C)^{-1}$ from its inner product. The resulting relative coefficient is $(C_2/C)^2(C_1C_2/C)^{-1}=C_1^{-1}-C^{-1}$. The Dirichlet Green formula follows from the two homogeneous solutions and the unit derivative jump. Expanding in the sine eigenfunctions gives the heat formula. Point evaluation is continuous on the interval form domain. For the positive-age kernel the spectral smoothing yields the displayed ordinary convergent expansion. In particular the first sine term is strictly positive at $a$. This proves both formulas. $\square$

**Corollary 50.2 (Sharp deterministic noise loss).** For $C_1\in[l,u]\subset(0,C)$, one observation of either scalar of Theorem 50.1 with absolute error at most $\delta$ has minimax absolute error
$$
\frac12\left[u-\max\left(l,(u^{-1}+2\delta/d)^{-1}\right)\right].
$$
For an interval of width $h$ the signal difference is smallest for the pair $u-h,u$, since the denominator $C_1C'_1$ is largest there. The largest compatible width thus has endpoint $u$ and is given by the displayed relation. Two extreme compatible values attain the lower bound and the compatible-range midpoint attains the upper bound. At large heat age the multiplier satisfies
$$
k_D(t;a,a)\sim (2/A)\sin^2(\pi a/A)e^{-(\pi/A)^2t},
$$
by the positive first term and exponential decay of the higher sine modes. The same deterministic noise budget therefore yields an exponentially deteriorating local sensitivity until the interval-width bound is reached. $\square$

## 51. Source and scope of the local measurements

A Codex CLI worker derived the edge conormal recovery on the actual Proposition 47.2 family. The orthogonal form splitting identifies the additional local heat inverse and the complete Dirichlet sector that the aggregate vertex experiment cannot excite. The geometry, dynamic masses and diffusivity are those of the original physical alias. General incidence recovery on arbitrary topologies remains open.

## 追加锚（本行以下为增补区）

## 52. Scalar spectral recovery with mixed finite grounds

Extend the physical model of §34 by finite conductances $g_v\ge0$ to ground, allowing zero and positive grounds on the same graph. Every vertex retains its positive dynamic mass. The graph is connected and has at least one edge; loops retain both incidences and parallel edges remain separate. In the physical heat Hilbert space and on its continuous-temperature form domain, put

$$
\begin{aligned}
H_0&=\bigoplus_eL^2((0,\ell_e),\rho_e\,dr)
          \oplus\mathbb C^V,\qquad
\|u\|_{H_0}^2=\sum_e\int_0^{\ell_e}\rho_e|u_e|^2\,dr
                        +\sum_vm_v|u_v|^2,\\
q_g(u)&=\sum_e\int_0^{\ell_e}c_e|u_e'|^2\,dr
                         +\sum_vg_v|u_v|^2,\\
A_e&=\ell_e\sqrt{\rho_e/c_e},\qquad
 d_{e,v}=\sqrt{c_e\rho_e}/m_v,\qquad
 h_v=\sum_{e\ni v}d_{e,v},\qquad j_v=g_v/m_v,\\
G&=\#\{v:g_v>0\},\qquad V_0=V-G.
\end{aligned} \tag{52.1}
$$

Here $c_e,\rho_e,\ell_e,m_v$ are positive, and $L_g$ is the nonnegative self-adjoint operator associated with $q_g$. Thus $h_v>0$ at every physical vertex. The count $G$ refers to finite grounds, not to Dirichlet clamps.

**Theorem 52.1 (Exact invariants for mixed finite grounds).** The full scalar spectrum of $L_g$, including multiplicities, determines the multiset of effective lengths $\{A_e\}$, $E,V,\beta_1=E-V+1$, $G$, and the unpaired multiset of all roots of

$$
P_v(x)=x^2+h_vx+j_v\qquad(v\in V). \tag{52.2}
$$

The root multiset includes repeated, coincident and nonreal roots. The assertion does not identify their pairing into vertex polynomials. Equality of the extended responses below also determines $E,V$ and both multisets when some incidences vanish; the ground-count assertion holds there whenever every $h_v>0$.

Proof. Use the endpoint blocks $B_e(x)$ and endpoint maps $J_e$ of (43.2), and define

$$
\begin{aligned}
M_p(x)&=x^2I+\operatorname{diag}(j_v)
                         +x\sum_eJ_e^{\mathsf T}B_e(x)J_e,\\
T_p(x)&=\operatorname{Tr}(x^2+L_g)^{-1},\qquad F_p(x)=2xT_p(x)\\
&=\sum_e[A_e\coth(A_ex)-1/x]
                         +\operatorname{Tr}(M_p(x)^{-1}M_p'(x)).
\end{aligned} \tag{52.3}
$$

For physical parameters this is Lemma 18.1 with the finite ground diagonal retained. Indeed the unnormalized current matrix acquires $\operatorname{diag}(g_v)$. Its derivative in $s=x^2$ is still $P_s^*P_s$: derivatives of the homogeneous extension have zero vertex values, and the constant ground form contributes no derivative. Normalization by $D^{-1/2}$, $D=\operatorname{diag}(m_v)$, gives $M_p(x)$ and changes the determinant only by an $x$-independent factor. The Dirichlet edge traces are unchanged.

For formal nonnegative incidences and $j_v\ge0$, the last line of (52.3) defines the extended response. The positivity calculation of §37.2 gives $M_p(x)\succeq x^2I$ for real $x>0$. Hence this response is continuous in all parameters there, also at zero incidence. Its entries, determinant and logarithmic derivative have meromorphic continuations in $x$; the determinant is not identically zero because it is positive on the positive real axis. Equal responses there are consequently identical as meromorphic functions. At physical points (52.3) also agrees with the continued spectral trace in $\operatorname{Re}x>0$. The edge Dirichlet denominators have no zeros in that half-plane; a kernel of the physical current matrix there would produce an eigenfunction at $-x^2$, outside the nonnegative spectrum.

Fix $\sigma>0$. Along $x=\sigma+it$ each hyperbolic entry and its $x$ derivative is bounded: in particular $|\sinh(A_ex)|\ge\sinh(A_e\sigma)>0$. Thus, as $|t|\to\infty$,

$$
M_p(x)=x^2(I+O(|t|^{-1})),\qquad M_p(x)^{-1}=O(|t|^{-2}),\qquad
M_p'(x)=O(|t|),\qquad
F_p(\sigma+it)=\sum_eA_e\coth(A_e(\sigma+it))+O(|t|^{-1}).
\tag{52.4}
$$

These estimates apply to each fixed surrogate point as well. Suppose two responses agree. Let $H(t)$ be the difference of their hyperbolic sums in (52.4); then $H(t)=O(t^{-1})$ as $t\to+\infty$. Each sum has the uniformly absolutely convergent expansion

$$
\sum_eA_e\coth(A_e(\sigma+it))
 =\sum_eA_e+2\sum_e\sum_{n\ge1}A_e e^{-2nA_e\sigma}e^{-2inA_et}.
\tag{52.5}
$$

For every real $\omega$, $T^{-1}\int_0^T H(t)e^{i\omega t}\,dt\to0$, since $H$ is locally bounded and tends to zero. Uniform absolute convergence permits taking this mean term by term in (52.5). At $\omega>0$ it gives equality of the Bohr coefficients

$$
2e^{-\sigma\omega}\sum_{e,n\ge1:\,2nA_e=\omega}A_e.
\tag{52.6}
$$

If the length multisets differ, choose their smallest length $A_*$ with different multiplicities. At $\omega=2A_*$ all shorter-length contributions cancel and longer lengths cannot contribute. The remaining coefficient difference is $2A_*e^{-2\sigma A_*}$ times that nonzero multiplicity difference, a contradiction. This recovers the entire length multiset and $E$, including all harmonic collisions.

For the vertex information return to the positive real axis. Put $A_{\rm tot}=\sum_eA_e$ and $M_0(x)=\operatorname{diag}(P_v(x))$. The difference $M_p-M_0$ and its derivative are exponentially small times a polynomial in $x$, whereas $M_0^{-1}=O(x^{-2})$. The inverse identity and determinant differentiation give, for some $b>0$,

$$
\begin{aligned}
F_p(x)&=q_p(x)+O(e^{-bx}),\\
q_p(x)&=A_{\rm tot}-\frac Ex+\sum_v\frac{2x+h_v}{x^2+h_vx+j_v},\\
q_p(x)&=A_{\rm tot}+\frac{2V-E}{x}+O(x^{-2})\qquad(x\to+\infty).
\end{aligned} \tag{52.7}
$$

A nonzero rational function cannot be exponentially small at positive infinity. Thus equal full responses have identical rational parts $q_p$. Since $E$ is already known, their $x^{-1}$ coefficient at infinity gives $V$. Moreover

$$
q_p(x)-A_{\rm tot}+E/x=\sum_vP_v'(x)/P_v(x)
\tag{52.8}
$$

has at each root a simple pole whose residue is its total root multiplicity, including multiplicity two within a quadratic. These positive integer residues cannot cancel, so unique partial fractions recover the unpaired root multiset. If $h_v>0$, $j_v=0$ gives exactly one zero root and $j_v>0$ gives none. Consequently

$$
V_0=\operatorname*{Res}_{x=0}(q_p(x)+E/x),\qquad G=V-V_0.
\tag{52.9}
$$

This completes the proof. $\square$

The residue in (52.9) belongs to the rational component, not to the full spectral trace near zero. A formal vertex with $h_v=j_v=0$ contributes two zero roots, so the same formula does not count its zero ground once. The vertical-line argument is an exact uniqueness proof; the finite noisy design below neither measures complex frequencies nor continues noisy observations analytically.

## 53. The same universal finite design and compact noise separation

**Theorem 53.1 (Finite exact samples and uniform noisy counts).** Keep the count bounds of §43 and the unchanged bound

$$
L_*=(2V_{\max}+3)^{2E_{\max}},\qquad
M_*=(4V_{\max}+2)L_*.
\tag{53.1}
$$

Any $M_*$ distinct positive raw scalar resolvent readings, at shifts $s_i=x_i^2$, determine the exact invariants of Theorem 52.1 on physical graphs with arbitrary finite mixed grounds. This exact assertion requires no class-wide upper bounds on lengths, incidences or grounds. On the compact surrogate of (43.1) with $0\le j_v\le j_{\max}<\infty$, every such fixed design has a Borel decoder and a positive uniform additive error tolerance for $E,V,\beta_1$, including the zero-incidence closure. If in addition

$$
h_v\ge h_{\min}>0,\qquad
j_v\in\{0\}\cup[j_{\min},j_{\max}],\qquad j_{\min}>0,
\tag{53.2}
$$

the same assertion holds jointly for $G$. The gap is in $j_v=g_v/m_v$. No lower bound on individual conductivities, masses or incidences is imposed.

Proof. Define $S,N,P$ exactly as in (44.1), now using $M_p$ from (52.3). The added term in $N$ is $S\operatorname{diag}(j_v)$. It has polynomial degree zero in $x$ and exponents already in (44.3). Hence the entry degree remains at most two, the determinant degree at most $2V$, and (44.2) holds verbatim:

$$
F=P'/P-(V-1)S'/S-E/x.
\tag{53.3}
$$

Here $S,P>0$ on $x>0$. The exact comparison numerator (44.5), with these grounded determinants, therefore still has polynomial degree at most $4V_{\max}+1$ and at most $L_*$ distinct real exponents. Lemma 45.1 bounds its real zeros by $M_*-1$ unless it vanishes identically. Agreement at $M_*$ distinct positive nodes forces full-response equality, and Theorem 52.1 supplies the invariants. Both loop incidences and every parallel-edge factor in $S$ are retained. Thus neither the bound nor the real-zero argument in §§43–45 needs enlargement.

For noise, let $K^g$ be the finite disjoint union of the compact parameter sets of §37.2 with $j\in[0,j_{\max}]^V$. The raw sample map

$$
\Phi(p)=(F_p(x_i)/(2x_i))_{i=1}^{M_*}
\tag{53.4}
$$

is continuous by $M_p(x_i)\succeq x_i^2I$. For each nonempty count class $c=(V,E)$, its image $Y_c$ is compact. The exact implication just proved and Theorem 52.1 on the entire surrogate make distinct count images disjoint. There are finitely many, so, if at least two occur,

$$
\delta=\min_{c\ne c'}\operatorname{dist}_\infty(Y_c,Y_{c'})>0.
\tag{53.5}
$$

Return the first nearest image in a fixed ordering. Distance to each compact image is continuous, so this finite rule is Borel. If each raw reading error is at most $\delta/4$, the true image is within $\delta/4$ and any other count image is at least $3\delta/4$ away. This gives the claimed counts and their connected-topology value $\beta_1=E-V+1$. A single possible count class needs only the constant decoder.

Under (53.2), restrict $K^g$ by those closed conditions and instead label its compact classes by $c=(V,E,G)$. A fixed ground pattern is closed because of the gap in $j$; a fixed ground count is a finite union of such sets. Every $h_v$ stays positive, so (52.9) separates differing $G$ labels even at zero individual incidences. The same compact-image and nearest-image proof applies. $\square$

The labels at zero incidence are the original topology labels, as in §37.2; no limiting physical operator is asserted. The tolerance depends on the compact bounds and chosen nodes and is not quantified here. The design has only positive real shifts. The count bound is sufficient, not asserted minimal, and no exact pairing of roots or bounded-error recovery of individual physical coefficients follows.

## 54. Physical grounded flux Hodge pairing and the hard-clamp boundary

**Theorem 54.1 (The flux complex with finite ground currents).** For the actual physical model (52.1), let $\Gamma=\{v:g_v>0\}$ and

$$
H_1^g=\bigoplus_eL^2((0,\ell_e),c_e\,dr)\oplus\mathbb C^{\Gamma},\qquad
d_gu=((u_e')_e,(\sqrt{g_v}u_v)_{v\in\Gamma})
\tag{54.1}
$$

with domain the continuous-temperature form domain in $H_0$. Then $L_g=d_g^*d_g$ and, writing $L_1^g=d_gd_g^*$,

$$
\begin{aligned}
\dim\ker L_g&=\mathbf1_{\{G=0\}},\\
\dim\ker L_1^g&=E+G-V+\mathbf1_{\{G=0\}},\\
\operatorname{Tr}e^{-tL_g}-\operatorname{Tr}e^{-tL_1^g}
 &=V-E-G\qquad(t>0).
\end{aligned} \tag{54.2}
$$

All positive spectral multiplicities pair. Therefore the scalar spectrum determines the entire degree-one spectrum for this flux complex, including its zero multiplicity.

Proof. Density follows by edge-interior approximation and arbitrarily narrow endpoint interpolations realizing independent vertex values. The squared graph norm of $d_g$ is the closed form norm squared $\|u\|_{H_0}^2+q_g(u)$, so $d_g$ is closed and densely defined and its squared norm is $q_g$. Orient each edge and let $n_{e,v}$ be $-1$ at its initial endpoint and $+1$ at its terminal endpoint. For $\zeta_e\in H^1(0,\ell_e)$ put $b_v(\zeta)=\sum_{e\ni v}n_{e,v}c_e\zeta_e(v)$, summing both incidences of a loop. Integration by parts gives

$$
\begin{aligned}
\mathcal D(d_g^*)&=\bigoplus_eH^1(0,\ell_e)\oplus\mathbb C^{\Gamma},\\
(d_g^*(\zeta,z))_e&=-(c_e/\rho_e)\zeta_e',\\
(d_g^*(\zeta,z))_v&=
 \bigl(b_v(\zeta)+\mathbf1_{\{v\in\Gamma\}}\sqrt{g_v}z_v\bigr)/m_v.
\end{aligned} \tag{54.3}
$$

There is no incidence-balance condition on the full adjoint domain; it is a kernel condition. Interior tests in $\ker d_g^*$ make each $\zeta_e$ constant. Independent vertex values then impose

$$
B J+I=0,\qquad J_e=c_e\zeta_e,\qquad
I_v=\sqrt{g_v}z_v\ (v\in\Gamma),\quad I_v=0\ (v\notin\Gamma),
\tag{54.4}
$$

where $B$ is the oriented vertex-edge incidence matrix. These are actual edge and ground current variables. Since the graph is connected, $\operatorname{rank}B=V-1$ and $\operatorname{ran}B$ is the zero-sum subspace. Adding one or more ground columns $\sqrt{g_v}\mathbf e_v$ raises the rank to $V$. The kernel dimension of this $V$ by $(E+G)$ matrix is precisely the second line of (54.2). The kernel of $d_g$ consists of constants on the connected graph that vanish at every positive ground, giving its first line. Polar decomposition pairs the positive spectra with multiplicities. The scalar resolvent is trace class by the grounded version of Lemma 18.1, and its heat trace is finite for $t>0$. Pairing and the finite kernels give the supertrace and the spectral assertion, using the recovered $E,V,G$. $\square$

The ground coordinates in (54.1) are essential: omitting them changes the factorization of the finite-ground form. At $G=0$, this reduces to §19. This theorem concerns actual physical parameters, not arbitrary surrogate points.

**Proposition 54.2 (An explicit four-edge hard-clamp unitary).** In a different boundary model, hard-clamped vertices have value zero and have no dynamic coordinate. Consider the path

$$
p_0\xrightarrow{e_1}p_1\xrightarrow{e_2}p_2
       \xrightarrow{e_3}p_3\xrightarrow{e_4}p_4
\tag{54.5}
$$

with $p_0,p_4$ clamped. Give all four edges length, conductivity and density one, and the three internal vertices dynamic mass one and zero finite ground. Identify $p_0,p_4$ to one clamped vertex $q_0$, obtaining the simple cycle with oriented edges $q_0\to q_1\to q_2\to q_3\to q_0$. The scalar operators are unitarily equivalent, although their underlying cycle counts are $0$ and $1$, and their clamp counts are $2$ and $1$.

Proof. Both scalar Hilbert spaces are explicitly $L^2(0,1)^4\oplus\mathbb C^3$. With the displayed orientations the unitary is

$$
U(u_1,u_2,u_3,u_4;a_1,a_2,a_3)
       =(u_1,u_2,u_3,u_4;a_1,a_2,a_3),
\tag{54.6}
$$

where edge $e_i$ of the path maps to edge $q_{i-1}\to q_i$ of the cycle, with $q_4=q_0$. Its inverse is the same coordinate identification. In both graphs the form domain is exactly the edgewise $H^1$ vectors with

$$
u_1(0)=u_4(1)=0,\qquad
u_1(1)=u_2(0)=a_1,\qquad
u_2(1)=u_3(0)=a_2,\qquad
u_3(1)=u_4(0)=a_3,
\tag{54.7}
$$

and the form is $\sum_{i=1}^4\int_0^1|u_i'|^2\,dr$. Hence $U$ preserves the Hilbert inner product and form, and $L_{\rm cycle}U=UL_{\rm path}$ with the corresponding operator domains. For the relative derivative $d_Du=(u_i')_{i=1}^4$, the identity unitary on $L^2(0,1)^4$ also intertwines $d_D$. Its scalar kernel is zero. Edgewise constant fluxes satisfy only the three internal balances, whose matrix in both models is

$$
B_{\rm dyn}=\begin{pmatrix}
1&-1&0&0\\0&1&-1&0\\0&0&1&-1
\end{pmatrix}.
\tag{54.8}
$$

Thus each relative flux kernel is $\mathbb C(1,1,1,1)$, of dimension one. This preserves the relative Hodge invariant, as unitary equivalence requires, while the original underlying counts differ. The hard-clamp pair is outside (52.1), where every vertex has positive dynamic mass and every ground is finite. $\square$

The proof source for §§52–54 is `metric-mixed-ground-trace-proof.txt` from the author pipeline. This continuation was independently checked and written by a Codex CLI worker against Theory revision `af95dc92348afb8c70e6ce55fbb279529a04cea3`, especially Lemma 18.1 and §§34,37–47,49–51. The vertical-line means supply the mixed-ground length argument; §§43–45 supply the unchanged finite-sample bound. Sections 49–51 concern additional local observations on a specific parallel-edge family and make no general individual-incidence inverse claim.

For external background, Olaf Post, [*Spectral analysis of metric graphs and related spaces*, arXiv:0712.1507v2](https://arxiv.org/abs/0712.1507v2), §3 and Theorem 4.3, treats edgewise metric-graph Laplacians and their cohomological index. Michał Ławniczak, Pavel Kurasov, Szymon Bauch, Małgorzata Białous, Vitalii Yunko and Leszek Sirko, [*Hearing Euler characteristic of graphs*, arXiv:2007.10654v1](https://arxiv.org/abs/2007.10654v1), §I and the Appendix, treats standard Kirchhoff quantum graphs and Euler-characteristic recovery using finitely many low eigenenergies. These original texts were checked; their arXiv histories list v2 and v1, respectively, as the latest versions at that check. Their scalar Hilbert spaces are edge-only, whereas (52.1) includes dynamic vertex masses and mixed finite grounds; their results are background rather than proofs of this extension. No external priority, minimal sample count, effective noise modulus, graph-isomorphism recovery or Lean/kernel verification is asserted.

## 追加锚（本行以下为增补区）

## 55. A ground gap alone does not give uniform noisy ground-count recovery

All observations in this section are of the raw scalar resolvent trace $T(s)=\operatorname{Tr}(s+L_g)^{-1}$ at positive real shifts $s$. The physical masses and ground conductances are unknown parameters, not additional observed data. We construct a family on one fixed unit interval with conductivity and heat-capacity density both one. Its two endpoints have positive finite dynamic masses $m_1,m_2$ and finite ground conductances $g_1,g_2\ge0$. Thus

$$
\begin{aligned}
H_0&=L^2(0,1)\oplus\mathbb C^2,\qquad
\|u\|_{H_0}^2=\int_0^1|u(r)|^2\,dr+m_1|u_1|^2+m_2|u_2|^2,\\
\mathcal D(q_g)&=\{(u,u_1,u_2):u\in H^1(0,1),\ u(0)=u_1,\ u(1)=u_2\},\\
q_g(u)&=\int_0^1|u'(r)|^2\,dr+g_1|u_1|^2+g_2|u_2|^2.
\end{aligned} \tag{55.1}
$$

The associated nonnegative self-adjoint operator is $L_g$. Every graph here has $(V,E,\beta_1)=(2,1,0)$; the binary label to be recovered is $G=\#\{i:g_i>0\}$. The proof below uses the physical trace identity of Lemma 18.1 and supplies the remaining calculations, including the flux index, within this section.

### Proposition 55.1. Exact physical determinant and signed trace separation

Put $\alpha=1/m_1$, $\beta=1/m_2$, $j_i=g_i/m_i$ and $x=\sqrt s>0$. If $D(x)$ denotes the determinant of the mass-normalized physical current matrix, then

$$
\begin{aligned}
\widetilde M(x)&=
\begin{pmatrix}
x^2+j_1+\alpha x\coth x&-\sqrt{\alpha\beta}\,x\operatorname{csch}x\\
-\sqrt{\alpha\beta}\,x\operatorname{csch}x&x^2+j_2+\beta x\coth x
\end{pmatrix},\\
D(x)&=x^4+(\alpha+\beta)x^3\coth x
+(\alpha\beta+j_1+j_2)x^2
+(\alpha j_2+\beta j_1)x\coth x+j_1j_2.
\end{aligned} \tag{55.2}
$$

Let $A$ have $m_1=m_2=1$ and $g_1=g_2=0$. For $0<\varepsilon<1/2$, let $B_\varepsilon$ have the actual physical parameters

$$
m_1=\varepsilon^{-1},\qquad m_2=(2-\varepsilon)^{-1},\qquad
g_1=0,\qquad g_2=\frac{(1-\varepsilon)^2}{2-\varepsilon}.
\tag{55.3}
$$

Writing $a_\varepsilon=\varepsilon(1-\varepsilon)^2$, their determinants satisfy

$$
\begin{aligned}
D_A(x)&=x^2(x^2+2x\coth x+1),\\
D_{B_\varepsilon}(x)&=D_A(x)+a_\varepsilon x\coth x.
\end{aligned} \tag{55.4}
$$

Define

$$
\begin{aligned}
H(x)&=x\bigl((x^2+1)\tanh x+2x\bigr),\qquad f(x)=H(x)^{-1},\\
\Delta_\varepsilon(s)&=T_{B_\varepsilon}(s)-T_A(s).
\end{aligned}
$$

Then at every $s=x^2>0$,

$$
\Delta_\varepsilon(x^2)
=\frac{a_\varepsilon f'(x)}{2x(1+a_\varepsilon f(x))}
=-\frac{a_\varepsilon H'(x)}{2xH(x)(H(x)+a_\varepsilon)}<0.
\tag{55.5}
$$

For each $s_*>0$ there is a finite constant $C_{s_*}$ independent of $\varepsilon$ such that

$$
\sup_{s\ge s_*}|\Delta_\varepsilon(s)|\le C_{s_*}\varepsilon.
\tag{55.6}
$$

In fact $\Delta_\varepsilon(s)/\varepsilon$ converges uniformly on that entire half-line to $f'(\sqrt s)/(2\sqrt s)$. On each compact band $[s_*,s^*]\subset(0,\infty)$ there are $c,C>0$ such that, for all sufficiently small $\varepsilon$,

$$
c\varepsilon\le T_A(s)-T_{B_\varepsilon}(s)\le C\varepsilon
\qquad(s_*\le s\le s^*).
\tag{55.7}
$$

Proof. The unnormalized current matrix is

$$
M(s)=\begin{pmatrix}sm_1+g_1+x\coth x&-x\operatorname{csch}x\\
-x\operatorname{csch}x&sm_2+g_2+x\coth x\end{pmatrix}.
$$

Conjugating by $\operatorname{diag}(m_1,m_2)^{-1/2}$ gives (55.2), and $\det M=m_1m_2D$. Expanding its determinant and using $\coth^2x-\operatorname{csch}^2x=1$ proves (55.2). For (55.3), $\alpha=\varepsilon$, $\beta=2-\varepsilon$, $j_1=0$, $j_2=(1-\varepsilon)^2$. In particular $\alpha+\beta=2$ and $\alpha\beta+j_2=1$, which proves (55.4). Both masses are positive and finite at every member of the family. Its only positive normalized leakage satisfies $j_2\ge1/4$, its positive physical conductance satisfies $g_2\ge1/8$, and both incident totals $h_1=\alpha$, $h_2=\beta$ are at most two. Edge parameters and graph counts remain fixed. The incident total $h_1=\varepsilon$ has no positive uniform lower bound.

Lemma 18.1 applies to (55.1): the constant ground term does not change $M'(s)=P_s^*P_s$, because derivatives of the harmonic extension have zero endpoint values. The common edge Dirichlet trace is

$$
r_D(s)=\sum_{n\ge1}(s+\pi^2n^2)^{-1}
=\frac{x\coth x-1}{2x^2}.
$$

The mass factor $m_1m_2$ has zero logarithmic derivative in $s$, even though it varies between graphs. Consequently

$$
T_g(s)=r_D(s)+\frac{d}{ds}\log D(\sqrt s),\qquad
\Delta_\varepsilon(s)=\frac{d}{ds}\log\frac{D_{B_\varepsilon}(\sqrt s)}{D_A(\sqrt s)}.
\tag{55.8}
$$

The determinant ratio is $1+a_\varepsilon f(x)$, giving (55.5), since

$$
H'(x)=(3x^2+1)\tanh x+(x^3+x)\operatorname{sech}^2x+4x>0.
$$

For an explicit bound, $H(x)\ge2x^2$ and $H'(x)\le x^3+3x^2+5x+1$. Hence, with $x_*=\sqrt{s_*}$, one may take

$$
C_{s_*}=\frac18\bigl(x_*^{-2}+3x_*^{-3}+5x_*^{-4}+x_*^{-5}\bigr),
\qquad
\sup_{x\ge x_*}\frac{H'(x)}{2xH(x)^2}\le C_{s_*}.
\tag{55.9}
$$

Now $a_\varepsilon\le\varepsilon$, $f(x)\le1/(2x_*^2)$ on this half-line, and $a_\varepsilon/\varepsilon\to1$. These facts prove (55.6) and the uniform normalized limit in (55.5). Its limiting negative function is continuous and strictly negative on every compact positive band, proving (55.7). $\square$

### Theorem 55.2. Fixed-band noise and arbitrary finite adaptive positive queries

An admissible error table is a deterministic Borel function $\eta:(0,\infty)\to\mathbb R$ with $|\eta(s)|\le\delta$, where $\delta>0$ is fixed. A query returns $T_g(s)+\eta(s)$. Thus a repeated query reads the same table entry. A procedure may choose its positive shifts and stopping decision adaptively from its observed history and an independent private seed. Assume the procedure is measurable.

On every prescribed band $s\ge s_*>0$, for sufficiently small single $\varepsilon>0$ the two candidates $A,B_\varepsilon$ admit one common response function within error $\delta$ of each trace. Their worst binary ground-count error is therefore at least $1/2$, even if arbitrarily many band queries are allowed.

With no prescribed frequency floor, let $\Pi$ be any such procedure which stops after finitely many positive queries almost surely on the noiseless $A$ transcript. For every $0<\kappa<1$, there are a single $B_\varepsilon$ and an admissible error table $\eta_B$, both chosen before the private seed is drawn, such that

$$
\mathbb P_{A,0}\{\widehat G\ne0\}
+\mathbb P_{B_\varepsilon,\eta_B}\{\widehat G\ne1\}\ge1-\kappa.
\tag{55.10}
$$

In particular, over the physical family $\mathcal C=\{A\}\cup\{B_\varepsilon:0<\varepsilon<1/2\}$, the minimax binary error is

$$
\inf_{\Pi}\ \sup_{p\in\mathcal C}\ \sup_{\substack{\eta\ \mathrm{Borel}\\|\eta(s)|\le\delta\ \forall s>0}}
\mathbb P_{p,\eta}\{\widehat G\ne G(p)\}=\frac12,
\tag{55.11}
$$

where the infimum may be restricted to procedures stopping almost surely under every admissible input and table. No positive uniform bounded-error tolerance gives reliable binary recovery on this family by almost surely finite adaptive positive queries.

Proof. For the fixed band choose $\varepsilon$ so that $C_{s_*}\varepsilon\le2\delta$. On that band use the common response

$$
Y(s)=\tfrac12\bigl(T_A(s)+T_{B_\varepsilon}(s)\bigr).
$$

The two error tables $Y-T_A$ and $Y-T_{B_\varepsilon}$ have magnitude at most $\delta$ there; extend each by zero below $s_*$. They are fixed functions, and the same seed produces identical full band transcripts and outputs. The sum of the two binary error probabilities is at least one. This proves the fixed-band assertion, independently of the number of readings.

For unrestricted positive queries, run $\Pi$ conceptually against the exact $A$ oracle. If its finite query list is $s_1,\ldots,s_N$, put $S_{\min}=\min_i s_i$, and put $S_{\min}=+\infty$ if $N=0$. Since $N<\infty$ and every queried shift is positive almost surely, $S_{\min}>0$ almost surely. Thus one can choose a deterministic $s_*>0$, depending on $\Pi$ and $\kappa$ but not on its realized seed, such that

$$
\mathbb P_{A,0}(\mathcal E)\ge1-\kappa,\qquad
\mathcal E=\{S_{\min}\ge s_*\}.
\tag{55.12}
$$

Next choose one $0<\varepsilon<1/2$ with $C_{s_*}\varepsilon\le\delta$, and fix

$$
\eta_A(s)=0,\qquad
\eta_B(s)=\begin{cases}
T_A(s)-T_{B_\varepsilon}(s),&s\ge s_*,\\
0,&0<s<s_*.
\end{cases} \tag{55.13}
$$

These are admissible Borel tables, chosen once for all seeds. Couple the two runs with the same private seed. On $\mathcal E$, induction on the noiseless $A$ transcript shows that each next query, its reply, and the stopping decision agree: the query remains at or above $s_*$ and (55.13) makes its $B_\varepsilon$ reply exactly $T_A(s)$. This includes $N=0$. Hence the final outputs agree on $\mathcal E$, although the true labels are different. Their two error indicators sum to at least one there. Integrating over the common seed proves (55.10). For procedures not terminating on some other transcript, count nontermination as failure; the same lower bound still holds.

For every procedure and every $\kappa>0$, its supremum error over $\mathcal C$ and the admissible tables is at least $(1-\kappa)/2$. Taking $\kappa\downarrow0$ proves the lower bound $1/2$ in (55.11). A fair private coin guessing $G=0$ or $G=1$, without queries, attains the upper bound. The alternative $\varepsilon$ may depend on the procedure, $\delta$ and $\kappa$; it never depends on the realized private seed. This is a uniform minimax assertion over the family, not a claim that every fixed known pair remains indistinguishable when arbitrarily small shifts are available. $\square$

### Proposition 55.3. The small positive eigenvalue and its critical scale

For sufficiently small $\varepsilon>0$, $L_{B_\varepsilon}$ has a simple positive eigenvalue

$$
\lambda_\varepsilon=\frac{\varepsilon}{3}+O(\varepsilon^2).
\tag{55.14}
$$

The scalar trace has a simple pole of residue one at the negative shift $s=-\lambda_\varepsilon$. At the missing positive observation scale $s=u\varepsilon$,

$$
\varepsilon\bigl[T_{B_\varepsilon}(u\varepsilon)-T_A(u\varepsilon)\bigr]
\longrightarrow\frac1{u+1/3}-\frac1u,
\tag{55.15}
$$

uniformly for $u$ in any compact subinterval of $(0,\infty)$.

Proof. Write $k(s)=\sqrt s\coth\sqrt s$ for its single-valued analytic continuation near $s=0$. Its series is $k(s)=1+s/3+O(s^2)$. Put $\mathscr D_p(s)=D_p(\sqrt s)$. The exact formulas (55.4) give analytic expansions, with their differentiated remainders,

$$
\begin{aligned}
\mathscr D_A(s)&=s^2+2sk(s)+s=3s+O(s^2),
&\mathscr D_A'(s)&=3+O(|s|),\\
\mathscr D_{B_\varepsilon}(s)&=\mathscr D_A(s)+a_\varepsilon k(s)
=3s+\varepsilon+O(s^2+\varepsilon|s|+\varepsilon^2),
&\mathscr D_{B_\varepsilon}'(s)&=3+O(|s|+\varepsilon).
\end{aligned} \tag{55.16}
$$

At $(s,\varepsilon)=(0,0)$ the $s$ derivative is three. The analytic implicit function theorem therefore gives a unique nearby simple zero $s_\varepsilon=-\varepsilon/3+O(\varepsilon^2)$, real for real $\varepsilon$. Although $\varepsilon=0$ is not a physical member, the displayed determinant is analytic there, which is all the theorem requires.

The interval Dirichlet problem is invertible near zero: its first Dirichlet eigenvalue is $\pi^2$. At $s_\varepsilon$ a nonzero current-matrix null vector consequently extends to a nonzero homogeneous edge solution satisfying the dynamic endpoint equations. It is a genuine eigenfunction at $\lambda_\varepsilon=-s_\varepsilon>0$. Equivalently, the meromorphic continuation of (55.8) near zero has the logarithmic-derivative pole of this simple determinant zero; $r_D$ is analytic there. Its residue one gives eigenvalue multiplicity one. The form (55.1) has no scalar kernel when $g_2>0$, whereas $A$ has one constant zero mode.

For $s=u\varepsilon$, (55.16) yields, uniformly on compact positive $u$ intervals,

$$
\mathscr D_A(u\varepsilon)=3u\varepsilon+O(\varepsilon^2),\qquad
\mathscr D_{B_\varepsilon}(u\varepsilon)=(3u+1)\varepsilon+O(\varepsilon^2),\qquad
\mathscr D_A',\mathscr D_{B_\varepsilon}'=3+O(\varepsilon).
$$

Substitution in (55.8) proves (55.15). In particular the limiting scaled gap at $u=1$ is $-1/4$. The positive eigenvalue gives a pole at a negative shift; the positive queries in (55.15) read its effect without crossing a pole. $\square$

### Corollary 55.4. The physical grounded flux index has the same obstruction

On these same physical graphs, include one ground-current coordinate for each positive finite ground. More precisely put

$$
H_1^g=L^2(0,1)\oplus\mathbb C^{\{i:g_i>0\}},\qquad
d_gu=\bigl(u',(\sqrt{g_i}u_i)_{g_i>0}\bigr),\qquad
L_1^g=d_gd_g^*.
\tag{55.17}
$$

The domain of $d_g$ is that in (55.1), $L_g=d_g^*d_g$, and for every $t>0$ the actual heat supertrace is

$$
\operatorname{Tr}e^{-tL_g}-\operatorname{Tr}e^{-tL_1^g}
=\begin{cases}1,&p=A,\\0,&p=B_\varepsilon.
\end{cases} \tag{55.18}
$$

Theorem 55.2 therefore also forbids uniform bounded-error recovery of this binary index from the scalar resolvent queries specified there. The positive eigenvalue in Proposition 55.3 is paired in the scalar and grounded flux spectra.

Proof. The form domain is dense, and its form norm is exactly the graph norm of the closed operator $d_g$. Thus $d_g^*d_g=L_g$. Integration by parts shows that an adjoint kernel vector has constant edge field $\zeta$ and endpoint balances

$$
-\zeta+\mathbf1_{\{g_1>0\}}\sqrt{g_1}z_1=0,\qquad
\zeta+\mathbf1_{\{g_2>0\}}\sqrt{g_2}z_2=0.
$$

For $A$ these force $\zeta=0$. For $B_\varepsilon$ the ungrounded left endpoint first forces $\zeta=0$, and the right balance then forces $z_2=0$. Thus both flux kernels are zero. The scalar kernels have dimensions one and zero, respectively, as noted above. Polar decomposition pairs all positive eigenvalues with multiplicities. Lemma 18.1 gives a trace-class scalar resolvent and hence a finite scalar heat trace for $t>0$; pairing and the finite kernels give the same property for the flux heat trace. Their difference is precisely the kernel-dimension difference (55.18). The two index labels are $1-G$ on this family, so (55.10) transfers by relabelling. $\square$

The proof source for this section is the author-pipeline note `metric-ground-noise-obstruction.txt`, with its companion `metric-ground-noise-replay.txt`. This append was audited and written by a Codex CLI worker against Theory revision `af95dc92348afb8c70e6ce55fbb279529a04cea3`. The audit checked the physical determinant, the sign and half-line estimate, the eigenvalue and critical-scale expansions, and the seed-independent adaptive coupling; a separate symbolic and high-precision replay supports the algebra and asymptotics. The replay is numerical evidence, not a substitute for the proofs above. No Lean/kernel verification or external priority claim is made.

The family retains a uniform positive gap in every nonzero $j_i$, and even in every nonzero physical $g_i$, but loses the lower bound on $h_1$. It therefore explains why that ground gap alone cannot replace all additional restrictions in a uniform noisy ground-count theorem. It leaves exact spectral recovery intact: (55.5) separates each actual pair at every positive shift, while (55.15) identifies the nonuniform near-zero scale. The observation model here consists of scalar trace queries with arbitrary bounded additive tables; it does not include separate mass measurements or direct observations of the flux heat supertrace.

## 追加锚（本行以下为增补区）

## 56. Matched lowest poles and full-response noise on finite-ground paths

This section strengthens the noisy obstruction in §55 by using two already grounded physical graphs with the same simple lowest scalar eigenvalue. Their raw scalar resolvent traces are uniformly close on the entire positive shift axis, including shifts tending to zero. The underlying rooted path and its physical first Betti number are the same. The differing labels are the number of positive finite grounds and the grounded flux index of §54. No statement of §§52–55 is changed.

### Proposition 56.1. A positive connector and its exact physical determinant

Take the labelled path $1\!-!2\!-!3$, rooted at vertex $3$, with two edges of length one. On edge $12$ put $c_{12}=\rho_{12}=1$, and on edge $23$ put $c_{23}=\rho_{23}=\varepsilon>0$. Both diffusivities $c_e/\rho_e$ and both effective lengths are one. The vertex parameters of two candidates are

$$
\begin{aligned}
A_\varepsilon:&\quad (m_1,m_2,m_3)=(1,1,1),
 & (g_1,g_2,g_3)&=(0,0,1),\\
B_{\varepsilon,a}:&\quad (m_1,m_2,m_3)=(a^{-1},(2-a)^{-1},1),
 & (g_1,g_2,g_3)&=\left(0,\frac{(1-a)^2}{2-a},1\right),
\qquad 0<a<\tfrac12.
\end{aligned} \tag{56.1}
$$

Thus $G(A_\varepsilon)=1$ and $G(B_{\varepsilon,a})=2$. Every mass is positive and finite, every edge parameter is positive, and all grounds other than the displayed zero grounds are positive and finite. For $\varepsilon<1/2$, every positive physical ground is at least $1/8$ and every positive normalized ground $j_v=g_v/m_v$ is at least $1/4$. All upper incidence totals are at most three, whereas no positive uniform lower bound on all incidence totals is claimed.

Write, as functions of the shift $s$,

$$
H(s)=\sqrt s\coth\sqrt s,\qquad
K(s)=\sqrt s\operatorname{csch}\sqrt s,\qquad
C(s,\varepsilon)=s+1+\varepsilon H(s).
\tag{56.2}
$$

Both $H$ and $K$ have single-valued analytic continuations near zero, with $H(0)=K(0)=1$ and $H^2-K^2=s$. Put $\alpha=1/m_1$, $\beta=1/m_2$, $p=s+j_1+\alpha H$, and let $d$ be the determinant of the normalized current matrix for edge $12$ alone. The determinant of the full normalized current matrix is exactly

$$
\mathcal D=dC+\beta p\bigl[\varepsilon H(s+1)+\varepsilon^2s\bigr].
\tag{56.3}
$$

In particular, putting $d_0=s(s+2H+1)$,

$$
\begin{aligned}
\mathcal D_A(s,\varepsilon)
 &=d_0C+(s+H)\bigl[\varepsilon H(s+1)+\varepsilon^2s\bigr],\\
\mathcal D_B(s,\varepsilon,a)
 &=[d_0+a(1-a)^2H]C
 +(2-a)(s+aH)\bigl[\varepsilon H(s+1)+\varepsilon^2s\bigr].
\end{aligned} \tag{56.4}
$$

For the actual scalar operators associated with (52.1), their raw traces satisfy

$$
T_i(s)=\operatorname{Tr}(s+L_i)^{-1}
 =2r_D(s)+\partial_s\log\mathcal D_i(s),\qquad
r_D(s)=\sum_{n\ge1}\frac1{s+\pi^2n^2}
 =\frac{H(s)-1}{2s},\qquad s>0.
\tag{56.5}
$$

Proof. The unnormalized physical current matrix and its mass normalization are

$$
\begin{aligned}
N(s)&=\begin{pmatrix}
sm_1+g_1+H&-K&0\\
-K&sm_2+g_2+(1+\varepsilon)H&-\varepsilon K\\
0&-\varepsilon K&s+1+\varepsilon H
\end{pmatrix},\\
M(s)&=W^{-1/2}N(s)W^{-1/2}
 =\begin{pmatrix}
p&-\sqrt{\alpha\beta}K&0\\
-\sqrt{\alpha\beta}K&s+j_2+\beta(1+\varepsilon)H&-\varepsilon\sqrt\beta K\\
0&-\varepsilon\sqrt\beta K&C
\end{pmatrix},\qquad W=\operatorname{diag}(m_1,m_2,1).
\end{aligned} \tag{56.6}
$$

The factor $\varepsilon$ on the connector comes from $\sqrt{c_{23}\rho_{23}}=\varepsilon$, rather than from its diffusivity, which remains one. The connector adds $\varepsilon\beta H$ to the middle diagonal. Expanding the determinant gives

$$
\det M=dC+\varepsilon\beta HpC-\varepsilon^2\beta K^2p
 =dC+\beta p[\varepsilon H(s+1)+\varepsilon^2s].
$$

For $A$, $(\alpha,\beta,j_1,j_2)=(1,1,0,0)$, so $d=d_0$. For $B$ these parameters are $(a,2-a,0,(1-a)^2)$, so §55's two-vertex calculation gives $d=d_0+a(1-a)^2H$. This proves (56.4).

For either edge, imposing Dirichlet values gives the operator $-\partial_r^2$ in its constant-density Hilbert space, with eigenvalues $\pi^2n^2$. Constant rescaling of that Hilbert norm does not change the eigenvalues or their multiplicities. The two Dirichlet traces in (56.5) are therefore identical between candidates. The physical trace identity of Theorem 52.1 gives the remaining logarithmic derivative. Indeed $\det N=m_1m_2\mathcal D$, and the positive mass factor is independent of $s$ for each fixed graph, including when $a$ is subsequently chosen as a function of $\varepsilon$. Its logarithmic derivative in $s$ is zero.

Finally, the incidence totals are $(1,1+\varepsilon,\varepsilon)$ for $A$, and $(a,(2-a)(1+\varepsilon),\varepsilon)$ for $B$. The stated bounds and positive-ground gaps follow directly from (56.1). $\square$

### Proposition 56.2. Exact pairing of a simple lowest eigenvalue

There are $\varepsilon_0>0$ and a real analytic function $a(\varepsilon)$ near zero such that $0<a(\varepsilon)<1/2$ for $0<\varepsilon<\varepsilon_0$ and the two physical operators $L_{A_\varepsilon}$ and $L_{B_{\varepsilon,a(\varepsilon)}}$ have exactly the same simple lowest eigenvalue $\lambda_\varepsilon>0$. More explicitly,

$$
\begin{aligned}
a(\varepsilon)&=\varepsilon-\frac79\varepsilon^2+O(\varepsilon^3),\\
\lambda_\varepsilon&=\frac{\varepsilon}{3}-\frac{37}{81}\varepsilon^2+O(\varepsilon^3).
\end{aligned} \tag{56.7}
$$

All other scalar eigenvalues stay outside a fixed neighborhood of zero. Both continued scalar traces have residue one at the common negative shift $s=-\lambda_\varepsilon$.

Proof. The determinants, rather than the entries involving $\sqrt a$, are analytic in $(s,\varepsilon,a)$ near zero. At the nonphysical boundary point $\varepsilon=a=0$ they agree with

$$
\mathcal D_0(s)=s(s+2H(s)+1)(s+1),\qquad
\mathcal D_0'(0)=3.
\tag{56.8}
$$

At the origin, $\partial_\varepsilon\mathcal D_A=1$, whereas $\partial_\varepsilon\mathcal D_B=0$ and $\partial_a\mathcal D_B=1$. The analytic implicit function theorem first gives the unique nearby simple zero

$$
s_A(\varepsilon)=-\varepsilon/3+O(\varepsilon^2)
$$

of $\mathcal D_A$. Apply it a second time to $F(\varepsilon,a)=\mathcal D_B(s_A(\varepsilon),\varepsilon,a)$. Here $F_a(0,0)=1$ and $F_\varepsilon(0,0)=-1$, so there is a unique analytic $a(\varepsilon)$ with $a(0)=0$ and $a'(0)=1$ for which $F=0$. Reality follows from the real coefficients and uniqueness. In particular this choice is physical for sufficiently small positive $\varepsilon$.

For completeness, $H(s)=1+s/3-s^2/45+O(s^3)$ gives the joint second-order expansions

$$
\begin{aligned}
\mathcal D_A&=3s+\varepsilon+\tfrac{14}{3}s^2
                  +\tfrac{17}{3}\varepsilon s+O((|s|+|\varepsilon|)^3),\\
\mathcal D_B&=3s+a+\tfrac{14}{3}s^2+5\varepsilon s
                  +\tfrac43as+3a\varepsilon-2a^2
                  +O((|s|+|\varepsilon|+|a|)^3).
\end{aligned} \tag{56.9}
$$

Substituting $s=s_A=-\varepsilon/3+b\varepsilon^2+O(\varepsilon^3)$ into the first line gives $b=37/81$. Substitution into the second gives the coefficient $-7/9$ of $\varepsilon^2$ in $a$, proving (56.7).

Choose a fixed small complex disk about zero contained in $|s|<\pi^2$. Analytic division by the common root gives, after shrinking the disk and the parameter interval,

$$
\mathcal D_i(s,\varepsilon)=(s-s_A(\varepsilon))U_i(s,\varepsilon),
\qquad U_i(0,0)=3,
\tag{56.10}
$$

with both $U_i$ analytic and nonvanishing on that disk, uniformly for the chosen parameters. One formula for $U_i$ is the integral of $\partial_s\mathcal D_i$ along the segment from $s_A$ to $s$. At $\varepsilon=0$ both units are $(s+2H+1)(s+1)$, so their nonvanishing follows by continuity on a smaller closed disk. There are no other determinant zeros there.

Each actual physical graph is connected and has a positive ground at vertex $3$. Vanishing form energy forces a common constant temperature and then forces that constant to vanish. The scalar kernel is therefore zero. The compact metric graph with its finitely many dynamic coordinates has compact resolvent, so its nonnegative spectrum is strictly positive. The edge Dirichlet problem is invertible in the chosen disk. A null vector of the current matrix at $s_A$ consequently extends to an actual eigenfunction, or equivalently (56.5) has a spectral pole there because $r_D$ is analytic. The simple determinant zero makes its trace residue one and hence its eigenvalue multiplicity one. Any smaller positive eigenvalue would give another determinant zero between $s_A$ and zero, which (56.10) excludes. The same argument excludes all other eigenvalues in a fixed sufficiently small neighborhood of zero. Thus $\lambda_\varepsilon=-s_A(\varepsilon)$ has all the asserted properties. The analytic boundary point was used only to construct physical members; it was not treated as a physical operator. $\square$

### Theorem 56.3. Sharp uniform comparison on every positive shift

From now on set $B_\varepsilon=B_{\varepsilon,a(\varepsilon)}$ and

$$
\Delta_\varepsilon(s)=T_{B_\varepsilon}(s)-T_{A_\varepsilon}(s),\qquad
Q(s)=\frac{H(s)(1+s-H(s))}{s(s+2H(s)+1)}.
\tag{56.11}
$$

The function $Q$ extends analytically to zero, and

$$
\begin{aligned}
&\sup_{s>0}\left|\frac{\Delta_\varepsilon(s)}{\varepsilon}-Q'(s)\right|
 \longrightarrow0,\\
&0<c\varepsilon\le\sup_{s>0}|\Delta_\varepsilon(s)|\le C\varepsilon
 \qquad(0<\varepsilon<\varepsilon_1),\\
&Q(s)=\frac29-\frac{17}{405}s+O(s^2)\quad(s\to0),\qquad
 Q(s)\longrightarrow0\quad(s\to+\infty).
\end{aligned} \tag{56.12}
$$

Here $c,C,\varepsilon_1>0$ are absolute constants for this fixed family. In particular the exact first-order supremum is

$$
\lim_{\varepsilon\downarrow0}\varepsilon^{-1}\sup_{s>0}|\Delta_\varepsilon(s)|
 =\sup_{s\ge0}|Q'(s)|\in(0,\infty).
\tag{56.13}
$$

On the small-shift scale, for each compact set of $u\ge0$,

$$
\begin{aligned}
\varepsilon T_{A_\varepsilon}(u\varepsilon),
\varepsilon T_{B_\varepsilon}(u\varepsilon)
 &\longrightarrow\frac1{u+1/3},\\
\frac{\Delta_\varepsilon(u\varepsilon)}{\varepsilon}
 &\longrightarrow-\frac{17}{405},
\end{aligned} \tag{56.14}
$$

uniformly on that set. Values at $u=0$ mean continuous endpoint extensions of the traces for each fixed physical $\varepsilon$, not an additional allowed observation shift.

Proof. The common Dirichlet terms in (56.5) cancel. Near zero, (56.10) cancels the entire common pole, including its residue:

$$
\Delta_\varepsilon(s)=\partial_s\log\frac{U_B(s,\varepsilon)}{U_A(s,\varepsilon)}.
\tag{56.15}
$$

The right side is analytic jointly near $(s,\varepsilon)=(0,0)$ and vanishes for $\varepsilon=0$. Its magnitude is therefore $O(\varepsilon)$ uniformly on a fixed real neighborhood of zero. On each positive compact interval away from zero, (56.4) and positivity give the same conclusion, with all necessary parameter and shift derivatives. This argument uses exact equality of the root locations; matching only the leading term $\lambda\sim\varepsilon/3$ would not cancel the pole and would not justify this bound.

We give the separate estimate needed for an unbounded shift axis. For $s\ge1$, hyperbolic differentiation gives $H=O(s^{1/2})$, $H'=O(s^{-1/2})$. From (56.4), with $a=O(\varepsilon)$, the exact determinant difference is

$$
R:=\mathcal D_B-\mathcal D_A
 =a(1-a)^2HC+(1-a)[s-(1-a)H]
       [\varepsilon H(s+1)+\varepsilon^2s].
\tag{56.16}
$$

Consequently, uniformly for small positive $\varepsilon$,

$$
|R|\le C\varepsilon s^{5/2},\qquad
|R'|\le C\varepsilon s^{3/2},\qquad
|\mathcal D_A'|\le Cs^2,\qquad s\ge1.
\tag{56.17}
$$

Every edge contribution in the normalized current matrix is positive semidefinite on $s>0$: the unscaled two-endpoint block has eigenvalues $H\pm K>0$. The grounds are nonnegative, so $M_i(s)\succeq sI$ and $\mathcal D_i(s)\ge s^3$. Using (56.17),

$$
\left|\Delta_\varepsilon(s)\right|
 =\left|\frac{R'}{\mathcal D_B}
       -\frac{\mathcal D_A'R}{\mathcal D_A\mathcal D_B}\right|
 \le C\varepsilon s^{-3/2}\qquad(s\ge1).
\tag{56.18}
$$

This proves the uniform upper bound across all positive shifts.

Differentiate (56.4) along the paired family at $\varepsilon=0$, using $a'(0)=1$. Direct cancellation gives

$$
\left.\partial_\varepsilon(\mathcal D_B-\mathcal D_A)\right|_{\varepsilon=0}
 =H(s)(s+1)(1+s-H(s)).
$$

Division by $\mathcal D_0=s(s+2H+1)(s+1)$ and differentiation in $s$ prove, for every fixed $s>0$,

$$
\left.\partial_\varepsilon\Delta_\varepsilon(s)\right|_{\varepsilon=0}=Q'(s).
\tag{56.19}
$$

The analyticity in (56.15) extends this identity to zero and makes the normalized convergence uniform on every compact interval $[0,R]$. Expansion of $H$ gives the displayed Taylor series for $Q$; in particular $Q'(0)=-17/405\ne0$. At infinity the same hyperbolic formulas give

$$
Q(s)=s^{-1/2}+O(s^{-1}),\qquad
Q'(s)=-\tfrac12s^{-3/2}+O(s^{-2}).
$$

Together with (56.18), this makes both $\Delta_\varepsilon/\varepsilon$ and $Q'$ uniformly small on $s\ge R$ when $R$ is large. Combining the compact interval convergence with these tails proves the full uniform convergence in (56.12). Uniform convergence implies (56.13); its limit is finite by continuity and the tail bound, and positive because $Q'(0)\ne0$. This proves the sharp lower bound as well. No pointwise sign assertion for every shift is needed.

Finally (56.5) and (56.10) give

$$
T_i(s)=\frac1{s+\lambda_\varepsilon}
          +2r_D(s)+\frac{\partial_sU_i(s,\varepsilon)}{U_i(s,\varepsilon)}
$$

near zero, with the last two terms uniformly bounded. Combining this with (56.7) proves the first line of (56.14). The analytic expansion (56.15) gives $\Delta_\varepsilon(s)=\varepsilon Q'(s)+O(\varepsilon^2)$ uniformly near zero. Set $s=u\varepsilon$ to obtain the second line, with an $O(\varepsilon)$ remainder after division by $\varepsilon$, uniformly for bounded $u\ge0$. Thus the $1/\varepsilon$ singular behavior of the individual traces cancels from their difference even on this critical scale. $\square$

### Theorem 56.4. Minimax error with the entire noisy trace and the exact lowest eigenvalue

Fix any absolute additive noise level $\delta>0$. A candidate is any member of

$$
\mathcal C=\{A_\varepsilon,B_\varepsilon:0<\varepsilon<\varepsilon_1\}.
$$

Give a measurable randomized procedure the entire function $Y(s)=T_p(s)+\eta(s)$ on $s>0$, as well as the exact scalar lowest eigenvalue $\lambda_{\min}(L_p)$. The error table is a deterministic continuous function with $\sup_{s>0}|\eta(s)|\le\delta$, chosen before the procedure's private seed. Then the minimax probability of an incorrect binary ground count is exactly

$$
\inf_\Pi\ \sup_{p\in\mathcal C}
\sup_{\substack{\eta\ \mathrm{continuous}\\\sup_{s>0}|\eta(s)|\le\delta}}
\mathbb P_{p,\eta}\{\widehat G\ne G(p)\}=\frac12.
\tag{56.20}
$$

The same equality holds if all bounded Borel error tables are allowed. It therefore also applies to procedures accessing the function through adaptive positive queries, with no finite-query or positive-frequency-floor restriction.

Proof. Choose one sufficiently small $\varepsilon>0$ so that $\sup_{s>0}|T_{B_\varepsilon}(s)-T_{A_\varepsilon}(s)|\le2\delta$, as permitted by (56.12). This choice can be made before specifying the procedure or drawing its seed. On the entire positive axis put

$$
Y(s)=\tfrac12[T_{A_\varepsilon}(s)+T_{B_\varepsilon}(s)],\qquad
\eta_A(s)=\tfrac12\Delta_\varepsilon(s),\qquad
\eta_B(s)=-\tfrac12\Delta_\varepsilon(s).
\tag{56.21}
$$

These are two admissible continuous deterministic error tables. Both experiments provide exactly the same function $Y$ and exactly the same numerical side datum $\lambda_\varepsilon$. Couple them with the same private seed. Their outputs agree, whereas their true labels are $1$ and $2$, so their error indicators sum to at least one. The sum of their error probabilities is at least one and their maximum is at least $1/2$. This proves the lower bound even with full function access; there is no stopping-time qualification. A fair private coin guessing $1$ or $2$ attains error $1/2$ for every candidate and table, proving equality. The proof uses continuous tables, so enlarging the adversary to Borel tables preserves both bounds. $\square$

### Corollary 56.5. Transfer to the actual finite-ground flux complex

Use the physical flux spaces and derivative of Theorem 54.1, including a current coordinate for every positive finite ground. For the present path they are

$$
H_1^g=L^2((0,1),dr)\oplus L^2((0,1),\varepsilon\,dr)
                \oplus\mathbb C^{\Gamma},\qquad
d_gu=(u_{12}',u_{23}',(\sqrt{g_v}u_v)_{v\in\Gamma}).
\tag{56.22}
$$

With $L_g=d_g^*d_g$ and $L_1^g=d_gd_g^*$, the two scalar kernels both vanish, while

$$
\begin{aligned}
\dim\ker L_{1,A_\varepsilon}^g&=0,&
\operatorname{Tr}e^{-tL_{A_\varepsilon}}-\operatorname{Tr}e^{-tL_{1,A_\varepsilon}^g}&=0,\\
\dim\ker L_{1,B_\varepsilon}^g&=1,&
\operatorname{Tr}e^{-tL_{B_\varepsilon}}-\operatorname{Tr}e^{-tL_{1,B_\varepsilon}^g}&=-1
\qquad(t>0).
\end{aligned} \tag{56.23}
$$

The common simple scalar lowest eigenvalue $\lambda_\varepsilon$ is the simple lowest positive flux eigenvalue in both candidates. Thus the minimax error (56.20) also holds for recovery of the binary flux zero multiplicity or the binary grounded heat supertrace from the specified scalar data and side datum.

Proof. Here $(V,E)=(3,2)$ and $G=1,2$. Theorem 54.1 gives scalar kernel dimension zero, flux kernel dimension $E+G-V=G-1$, and heat supertrace $V-E-G=1-G$. It also pairs all positive eigenvalues with multiplicity, with finite heat traces. An explicit kernel check keeps track of the connector weight. Orient both edges towards vertex $3$ and write $J_{12}=\zeta_{12}$, $J_{23}=\varepsilon\zeta_{23}$ for a constant flux field. The ungrounded vertex $1$ forces $J_{12}=0$. In $A$, vertex $2$ then forces $J_{23}=0$, and the ground balance at $3$ forces its ground coordinate to vanish. In $B$, the remaining balances are

$$
-J_{23}+\sqrt{g_2}z_2=0,\qquad J_{23}+z_3=0.
$$

The flux kernel is therefore spanned by $(\zeta_{12},\zeta_{23};z_2,z_3)=(0,\varepsilon^{-1};g_2^{-1/2},-1)$, a legitimate finite-norm vector for each physical $\varepsilon>0$. This verifies the zero multiplicities directly. Relabelling $G$ by $G-1$ or $1-G$ transfers the two-experiment argument without changing its error. In $B$ the flux operator also has its zero eigenvalue; $\lambda_\varepsilon$ is its lowest positive eigenvalue, not its lowest eigenvalue. $\square$

The family has one fixed rooted topology, with $(V,E,\beta_1)=(3,2,0)$ throughout. Its positive-ground gaps and upper normalized parameter bounds do not supply the missing lower bound in (53.2): $h_3=\varepsilon$ in both candidates and $h_1=a(\varepsilon)$ in $B$ tend to zero. The connector coefficients tend to zero and $m_{1,B}$ tends to infinity, but neither is zero or infinite at a physical member. No hard clamp, omitted dynamic mass, disconnected physical graph, or ungrounded scalar zero mode is used. The boundary values $\varepsilon=a=0$ are analytic devices, not a claimed limiting physical operator. Theorem 52.1 still separates the exact full traces by their different ground counts; for all sufficiently small physical $\varepsilon$, (56.12) also proves their separation quantitatively. One common lowest eigenvalue does not assert isospectrality.

The noise conclusion concerns adversarial absolute additive response errors that may differ between the two hypotheses but are each fixed independently of all private randomness. It does not assert the corresponding impossibility for a specified stochastic noise law or for observations of the masses, ground conductances, or flux heat trace. The lowest-eigenvalue side datum is exact and is already included in the impossibility statement.

The proof source is the author-pipeline note `metric-paired-ground-owner.txt`. This section was independently audited and written by a Codex CLI worker against Theory revision `03a180946e56065fd99164c6b631ee71c1e634be`, using §§52–55 and the repository's append template. The audit derived the actual three-vertex mass normalization, the determinant identity, both analytic implicit-function steps, uniform pole cancellation and the large-shift tail, the first-order and critical-scale limits, and the finite-ground Hodge transfer. A local symbolic and high-precision replay supports the algebra and asymptotics; its sampled shifts do not prove a continuum supremum or exact equality of eigenvalues. Those assertions are proved above. This worker did not rely on the separately dispatched metric seat, use another worker, run Lean, or modify the repository. No Lean/kernel verification or external priority claim is made.

## 追加锚（本行以下为增补区）

## 57. All-time heat separation after matching the lowest physical pole

Use the matched pair of §56, with scalar operators $L_{A,\varepsilon},L_{B,\varepsilon}$. Both are the path $1$--$2$--$3$ with unit edge lengths, conductivity and density one on $12$, and conductivity and density $\varepsilon$ on $23$. Their vertex masses and finite ground conductances are

$$
\begin{aligned}
m_A&=(1,1,1),&g_A&=(0,0,1),\\
m_B&=(a^{-1},(2-a)^{-1},1),&
g_B&=(0,(1-a)^2/(2-a),1).
\end{aligned}
\tag{57.1}
$$

Here $a=a(\varepsilon)=\varepsilon+O(\varepsilon^2)$ is the analytic choice in §56 giving exactly the same simple lowest eigenvalue $\lambda_\varepsilon=\varepsilon/3+O(\varepsilon^2)>0$. Every parameter in (57.1) is physical at each sufficiently small positive $\varepsilon$. Put

$$
\begin{aligned}
Q_i(t)&=\operatorname{Tr}e^{-tL_{i,\varepsilon}},&
T_i(s)&=\operatorname{Tr}(s+L_{i,\varepsilon})^{-1},\\
h_\varepsilon(t)&=Q_B(t)-Q_A(t),&
R_\varepsilon(s)&=T_B(s)-T_A(s).
\end{aligned}
$$

**Theorem 57.1 (Actual heat traces, uniformly over all positive times).** There are absolute $\varepsilon_0,c,C>0$ such that, for $0<\varepsilon<\varepsilon_0$,

$$
\begin{aligned}
|h_\varepsilon(t)|&\le C\varepsilon\min\{\sqrt t,1\}e^{-t/2}
&& (t>0),\\
c\varepsilon&\le\sup_{t>0}|h_\varepsilon(t)|\le C\varepsilon.
\end{aligned}
\tag{57.2}
$$

More precisely, uniformly for $0<t\le1$,

$$
h_\varepsilon(t)
=-\frac{\varepsilon(1-a(\varepsilon))}{\sqrt\pi}\sqrt t
  +O(\varepsilon t).
\tag{57.3}
$$

The continued resolvent difference is holomorphic across the common slow pole on a neighborhood of $\{\operatorname{Re}s\ge-1/2\}$ and satisfies

$$
|R_\varepsilon(s)|\le C\varepsilon(1+|s|)^{-3/2}
\qquad(\operatorname{Re}s\ge-1/2).
\tag{57.4}
$$

In particular its positive real values obey

$$
R_\varepsilon(s)=\int_0^\infty e^{-st}h_\varepsilon(t)\,dt,
\qquad |R_\varepsilon(s)|\le\frac{C\varepsilon}{s+1/2}
\quad(s>0).
\tag{57.5}
$$

Proof. Write $H(s)=\sqrt s\coth\sqrt s$ and $K(s)=\sqrt s\operatorname{csch}\sqrt s$. Both expressions are even in $\sqrt s$, extend analytically through $s=0$, and are single-valued meromorphic functions of $s$ with possible poles only at $-\pi^2n^2$, $n\ge1$. Thus the negative real axis is not a branch cut for $H,K$; in particular $H(-k^2)=k\cot k$ and $K(-k^2)=k\csc k$ away from their poles.

The physical determinant calculation of §56, also obtained directly by expanding the three-by-three current matrix, is

$$
\begin{aligned}
d_0&=s(s+2H+1),& C_0&=s+1+\varepsilon H,\\
J&=\varepsilon H(s+1)+\varepsilon^2s,\\
D_A&=d_0C_0+(s+H)J,\\
D_B&=[d_0+a(1-a)^2H]C_0+(2-a)(s+aH)J.
\end{aligned}
\tag{57.6}
$$

Since the two edge Dirichlet spectra are the same in both graphs, the trace identity (52.3) gives

$$
T_i(s)=2r_D(s)+D_i'(s)/D_i(s),\qquad
R_\varepsilon(s)=D_B'(s)/D_B(s)-D_A'(s)/D_A(s).
\tag{57.7}
$$

The prime here denotes the $s$ derivative, so no choice of a logarithm is needed. At $\varepsilon=0$, $a=0$, both determinants become

$$
D_0=s(s+2H+1)(s+1).
\tag{57.8}
$$

There are no zeros of $D_0$ in $\operatorname{Re}s\ge-1/2$ other than its simple zero at zero. To check the nontrivial factor, $d_0$ is the current determinant of the ungrounded unit interval with endpoint masses one. Away from the Dirichlet levels, a determinant zero extends by the invertible edge Dirichlet problem to an actual eigenfunction. That self-adjoint operator has one constant zero mode. Its first positive eigenvalue is at least $2/3$: for $d\mu=dr+\delta_0+\delta_1$, of total mass three, the variance identity gives

$$
\int|u-\bar u|^2\,d\mu
=\frac16\iint|u(x)-u(y)|^2\,d\mu(x)d\mu(y)
\le\frac32\int_0^1|u'|^2\,dr.
$$

The remaining factor $s+1$ and the Dirichlet levels also lie strictly to the left of this half-plane.

For large $|s|$ in that half-plane use the principal square root only to estimate the even functions: $\operatorname{Re}\sqrt s\ge\sqrt{|s|}/2$ for $|s|\ge1$. Hyperbolic differentiation therefore gives $H=O(|s|^{1/2})$, $H'=O(|s|^{-1/2})$. Formula (57.6), with $a=O(\varepsilon)$, yields uniformly

$$
\begin{aligned}
D_i&=s^3(1+O(|s|^{-1/2})),&D_i'&=O(|s|^2),\\
D_B-D_A&=O(\varepsilon|s|^{5/2}),&
D_B'-D_A'&=O(\varepsilon|s|^{3/2}).
\end{aligned}
$$

Consequently the determinants have no large zeros there, and (57.7) is $O(\varepsilon|s|^{-3/2})$. On the remaining compact set outside a small disk about zero, (57.8) is bounded away from zero, so the same perturbation argument excludes every other zero. In the disk, the analytic implicit function theorem and the exact matching give

$$
D_i=(s+\lambda_\varepsilon)U_i,\qquad
|U_i|\ge c_0>0,\qquad
U_B-U_A=O(\varepsilon),\quad U_B'-U_A'=O(\varepsilon).
$$

Thus the two residue-one poles cancel exactly in (57.7). These local and large-parameter bounds prove (57.4). They also show that every other physical scalar eigenvalue exceeds $1/2$ for small $\varepsilon$. No cancellation of those other poles is required: they and the edge Dirichlet levels stay to the left of the inversion line. A slightly wider half-plane is available because $1/2<2/3$.

Each actual scalar resolvent is trace class by Lemma 18.1 and its grounded extension. Spectral summation then makes $Q_i$ finite and continuous for $t>0$, and Tonelli gives its Laplace transform $T_i$ for real $s>0$, hence also for $\operatorname{Re}s>0$ by absolute convergence. For every $b>0$, the function

$$
f_b(t)=\mathbf1_{\{t>0\}}e^{-bt}h_\varepsilon(t)
$$

belongs to $L^1(\mathbb R)$, and its Fourier transform is $R_\varepsilon(b+i\xi)\in L^1(\mathbb R)$. Fourier inversion at each $t>0$, followed by a rectangular contour shift justified by (57.4), gives

$$
h_\varepsilon(t)=\frac1{2\pi}\int_{\mathbb R}
e^{(-1/2+i\xi)t}R_\varepsilon(-1/2+i\xi)\,d\xi.
\tag{57.9}
$$

Indeed the horizontal integrals vanish like $O(\varepsilon Y^{-3/2})$ for fixed $t,b$ as their heights $Y$ tend to infinity. Absolute integration in (57.9) proves $|h_\varepsilon(t)|\le C\varepsilon e^{-t/2}$. For $0<t\le1$, invert instead on $b=1/t$; (57.4) gives $C\varepsilon b^{-1/2}=C\varepsilon\sqrt t$. Combining the two bounds, and increasing $C$ by a fixed factor on $0<t\le1$, proves the upper bound in (57.2).

For the precise early boundary, the coefficient of $s^{5/2}$ in $D_i$ is the sum of normalized incident totals. These sums are $2+2\varepsilon$ for $A$ and $2+(3-a)\varepsilon$ for $B$. Expanding (57.6) and its derivative one order further gives, uniformly for large $|s|$ with $\operatorname{Re}s\ge1$,

$$
R_\varepsilon(s)
=-\frac{\varepsilon(1-a)}2s^{-3/2}
  +O(\varepsilon|s|^{-2}).
\tag{57.10}
$$

Here the power uses the principal branch in the right half-plane. The inverse Laplace transform of $s^{-3/2}$ is $\mathbf1_{\{t>0\}}2\sqrt{t/\pi}$. Subtract that term and invert on $b=1/t$; the remainder has integral at most $C\varepsilon b^{-1}=C\varepsilon t$. This proves (57.3), first for sufficiently small $t$ and then, by (57.2), uniformly for $0<t\le1$. Since $1-a\ge1/2$, a sufficiently small fixed positive $t_*$ in (57.3) gives $|h_\varepsilon(t_*)|\ge c\varepsilon$, proving the lower bound. Formula (57.5) follows from the Laplace identity and (57.2). $\square$

Both time boundaries matter. The difference has continuous extension $h_\varepsilon(0)=0$, while each individual heat trace diverges as $t\downarrow0$; this extension is not a trace of the identity or a subtraction of infinite traces. At the other boundary both scalar heat traces tend to zero. The common contribution $e^{-\lambda_\varepsilon t}$ cancels for every $t$, including $t$ of order $\varepsilon^{-1}$ and larger. In fact $Q_i(t)=e^{-\lambda_\varepsilon t}+O(e^{-t/2})$ uniformly for $t\ge1$: the remaining spectral gap was proved above, and $T_i(1)$ is uniformly bounded by (57.6)–(57.7). Thus (57.2) is an all-time supremum statement, not a positive lower gap at every time. The point $\varepsilon=0$ is used only for analytic determinant calculations, not as a physical member.

**Corollary 57.2 (One pair hides joint noisy heat and resolvent data).** Fix any two positive absolute error tolerances $\delta_H,\delta_R$. There is a single $0<\varepsilon<\varepsilon_0$, chosen independently of a procedure and its private seed, such that the two graphs (57.1) admit identical noisy scalar heat responses at every $t>0$ and identical noisy raw scalar resolvent responses at every $s>0$, within the respective tolerances. This remains true when the exact common lowest eigenvalue is also supplied. On this two-input experiment the minimax binary ground-count error, over deterministic bounded additive error tables and measurable randomized procedures, is exactly $1/2$.

Proof. Choose $\varepsilon$ so that $\|h_\varepsilon\|_\infty\le2\delta_H$ and $\|R_\varepsilon\|_\infty\le2\delta_R$, using (57.2) and (57.5). Set

$$
Y_H(t)=\tfrac12[Q_A(t)+Q_B(t)],\qquad
Y_R(s)=\tfrac12[T_A(s)+T_B(s)].
$$

For each label use the error tables $Y_H-Q_i$ and $Y_R-T_i$. These continuous tables and the physical pair are fixed before the seed is drawn. They satisfy the two bounds separately and give the very same entire response functions. Coupling by the same seed therefore gives identical transcripts under any adaptive interleaving, repeated queries or stopping rule, and even if both full functions are supplied. The two error probabilities sum to at least one because $G_A=1$ and $G_B=2$. A fair guess attains worst error $1/2$.

By Theorem 54.1 the actual grounded flux supertraces are $0$ and $-1$, and the flux zero multiplicities are $0$ and $1$. Relabelling gives the same minimax conclusion for either binary target; the common positive lowest scalar eigenvalue is paired in degree one. These targets are inferred from noisy scalar observations here. Direct flux or supertrace measurements are different observations. $\square$

This section was independently audited and written by a Codex CLI worker from `metric-paired-ground-owner.txt` and `metric-paired-ground-heat-transfer.txt`, against Theory revision `03a180946e56065fd99164c6b631ee71c1e634be`, using Lemma 18.1 and §§52–55 of this volume. The matched §56 is the companion author-pipeline argument, not part of that pinned checkout. The present proof adds a fixed exponential rate, the uniform square-root early bound and coefficient, and the joint midpoint construction. The noise model is bounded additive tables with fixed positive absolute tolerances; it does not assert the same obstruction for specified stochastic noise laws, relative errors or vanishing tolerances. No Lean/kernel verification or external priority claim is made.

## 追加锚（本行以下为增补区）

## 58. A prescribed finite low spectrum does not stabilize the grounded flux index

This append extends §§56–57. Any fixed finite list of distinct rates in $(0,3/2)$ can be prescribed exactly above the common small eigenvalue. The physical scalar traces and finite-ground flux complex are those of §§52 and 54.

**Theorem 58.1 (Prescribed initial spectral block on actual metric trees).** Fix an integer $m\ge1$ and real numbers $0<g_1<\cdots<g_m<3/2$. There is $\lambda_0\in(0,g_1)$ such that, for every $0<\lambda<\lambda_0$, two positive dynamic-mass metric trees $A_\lambda,B_\lambda$ on the same labelled topology have exactly the same first $m+1$ scalar eigenvalues

$$
\lambda,g_1,\ldots,g_m,
\tag{58.1}
$$

all simple, and every remaining scalar eigenvalue exceeds $3/2$. Both trees have $V=m+2$, $E=m+1$, physical cycle rank zero, and all edge lengths and diffusivities equal to one. Their numbers of positive finite grounds are $m$ and $m+1$. Every mass is positive and finite at each physical member, and every nonzero physical or normalized ground has a positive lower bound independent of $\lambda$. The bounds and $\lambda_0$ may depend on $m$ and the fixed rates.

Proof. Attach $m$ labelled leaves $v_j$ to vertex $2$ of a unit edge $12$. On $12$ set $c=\rho=1$; on every leaf edge set $c=\rho=\varepsilon>0$. Denote physical ground conductances by $\gamma_v$, to distinguish them from the prescribed rates $g_j$. Choose

$$
\begin{aligned}
A:&\quad (m_1,m_2,m_{v_j})=(1,1,1),
& (\gamma_1,\gamma_2,\gamma_{v_j})&=(0,0,b^A_j),\\
B:&\quad (m_1,m_2,m_{v_j})=(a^{-1},(2-a)^{-1},1),
& (\gamma_1,\gamma_2,\gamma_{v_j})&=\left(0,\frac{(1-a)^2}{2-a},b^B_j\right).
\end{aligned}
\tag{58.2}
$$

Here the same $\varepsilon$ is used in both trees. We shall obtain real analytic parameter functions near zero with

$$
\varepsilon(\lambda)=\frac3m\lambda+O(\lambda^2),\qquad
a(\lambda)=3\lambda+O(\lambda^2),\qquad
b^i_j(\lambda)=g_j+O(\lambda),\qquad
b^B_j-b^A_j=O(\lambda^2).
\tag{58.3}
$$

Use $H(s)=\sqrt s\coth\sqrt s$, $K(s)=\sqrt s\operatorname{csch}\sqrt s$, with $H(0)=K(0)=1$ and $H^2-K^2=s$. Set

$$
\begin{aligned}
P_i&=s+\alpha_iH,& C_{j,i}&=s+b^i_j+\varepsilon H,\\
(\alpha_A,\beta_A,j_{2,A})&=(1,1,0),&
(\alpha_B,\beta_B,j_{2,B})&=(a,2-a,(1-a)^2),\\
d_A&=s(s+2H+1),&d_B&=d_A+a(1-a)^2H.
\end{aligned}
$$

If $N_i$ is the physical current matrix and $W_i$ the diagonal mass matrix, the matrix $\widehat M_i=W_i^{-1}N_i$ is similar to its symmetric mass normalization and has the same determinant. Explicitly,

$$
\widehat M_i=
\begin{pmatrix}
P_i&-\alpha_iK&0\\
-\beta_iK&s+j_{2,i}+\beta_i(1+m\varepsilon)H&-\beta_i\varepsilon K\mathbf1^{\mathsf T}\\
0&-\varepsilon K\mathbf1&\operatorname{diag}(C_{j,i})
\end{pmatrix}.
$$

Its entries, unlike entries containing $\sqrt a$, are analytic in the parameters at zero. Expanding the leaf block gives the exact determinant

$$
D_i=d_i\prod_jC_{j,i}
 +\beta_iP_i\left[m\varepsilon H\prod_jC_{j,i}
 -\varepsilon^2K^2\sum_j\prod_{\ell\ne j}C_{\ell,i}\right].
\tag{58.4}
$$

All connector endpoints are included. By the physical trace identity,

$$
T_i(s):=\operatorname{Tr}(s+L_i)^{-1}
 =(m+1)r_D(s)+\frac{\partial_sD_i(s)}{D_i(s)},\qquad
r_D(s)=\frac{H(s)-1}{2s}.
\tag{58.5}
$$

Each density-rescaled edge still contributes its full unit-interval Dirichlet spectrum. The mass factor $\det W_i$ is independent of $s$, so its logarithmic derivative vanishes.

At the analytic boundary $\varepsilon=a=0$, $b^i_j=g_j$, both determinants equal

$$
D_0(s)=d_A(s)\prod_j(s+g_j),\qquad
\partial_sD_0(0)=3\Pi_g,\qquad \Pi_g=\prod_jg_j>0.
$$

The ungrounded one-edge operator with unit endpoint masses has no positive eigenvalue at most $3/2$. Indeed its non-Dirichlet determinant is $d_A$; self-adjointness excludes nonreal spectral zeros. For $0<u\le3/2$, putting $k=\sqrt u<\pi/2$ gives

$$
H(-u)=k\cot k>1-u/2,\qquad
-u+2H(-u)+1>3-2u\ge0.
$$

The first inequality follows from $\sin k<k$, $\cos k>1-k^2/2>0$. There are no Dirichlet poles in $\operatorname{Re}s\ge-3/2$. Thus the only zeros of $D_0$ in that half-plane are the simple zeros $0,-g_1,\ldots,-g_m$.

Put $F_j=d_A(-g_j)\prod_{\ell\ne j}(g_\ell-g_j)\ne0$. First solve the exact equations $D_A(-\lambda)=D_A(-g_1)=\cdots=D_A(-g_m)=0$ for $(\varepsilon,b^A_1,\ldots,b^A_m)$. At zero the first Jacobian row is $(m\Pi_g,0,\ldots,0)$ and the lower $b^A$ block is $\operatorname{diag}(F_j)$. The analytic implicit function theorem applies, and differentiation of the first equation gives $\varepsilon'(0)=3/m$. With this $\varepsilon(\lambda)$, solve the corresponding $B$ equations for $(a,b^B_1,\ldots,b^B_m)$. Its first row is $(\Pi_g,0,\ldots,0)$ and its lower $b^B$ block is the same. Here $\partial_\varepsilon D_B(0)=0$, so $a'(0)=3$. At $s=-g_j$ both $\varepsilon$ derivatives are $H(-g_j)F_j$, while the $a$ derivative vanishes. Hence

$$
(b^A_j)'(0)=(b^B_j)'(0)=-\frac3mH(-g_j),
$$

which proves (58.3). For small positive $\lambda$, $\varepsilon>0$, $0<a<1/2$, and $b^i_j\ge g_1/2$. The extra $B$ ground has $j_2\ge1/4$ and $\gamma_2\ge1/8$. This verifies all physical and ground-gap assertions.

For completeness, these matched zeros are the entire initial spectrum. Uniformly for large $|s|$ in $\operatorname{Re}s\ge-3/2$, hyperbolic estimates give $D_i=s^{m+2}(1+O(|s|^{-1/2}))$, excluding large zeros. On the remaining compact set, convergence to $D_0$ excludes zeros away from small disjoint disks about its zeros; Rouché's theorem gives exactly one simple zero in each disk. The exact equations place them at $-\lambda,-g_j$. Harmonic extension of current-matrix nullvectors gives actual eigenfunctions, and (58.5) gives multiplicity one. Connectedness and a positive ground make the scalar kernel trivial. Shrinking $\lambda_0$ establishes (58.1) and the strict next-eigenvalue bound. The boundary point itself is used only analytically. $\square$

**Theorem 58.2 (Sharp uniform scalar trace gaps).** For the pair in Theorem 58.1 put $R_\lambda=T_B-T_A$ and $h_\lambda(t)=\operatorname{Tr}e^{-tL_B}-\operatorname{Tr}e^{-tL_A}$. There are constants $c,C>0$, independent of $0<\lambda<\lambda_0$ after shrinking $\lambda_0$, such that

$$
\begin{aligned}
|R_\lambda(s)|&\le C\lambda(1+|s|)^{-3/2}
 &&(\operatorname{Re}s\ge-3/2),\\
c\lambda\le\sup_{s>0}|R_\lambda(s)|&\le C\lambda,\qquad
c\lambda\le\sup_{t>0}|h_\lambda(t)|\le C\lambda,\\
|h_\lambda(t)|&\le C\lambda\min(\sqrt t,1)e^{-3t/2}
 &&(t>0),\\
h_\lambda(t)&=-m\varepsilon(1-a)\sqrt{t/\pi}+O(\lambda t)
 &&(0<t\le1).
\end{aligned}
\tag{58.6}
$$

The first line uses the holomorphic extension across every common spectral pole; the last remainder is uniform in both variables.

Proof. The Dirichlet terms in (58.5) cancel. Near each common simple zero divide both determinants by its common linear factor. Their analytic nonvanishing factors agree at $\lambda=0$ and stay bounded away from zero on smaller closed disks. Their logarithmic-derivative difference is therefore $O(\lambda)$ there, including at the removed poles. Off those disks the same conclusion follows directly from a compact lower bound for $|D_0|$.

For large $|s|$ in the half-plane, use the analytic matrix above in the form

$$
\widehat M_i=sI+\sqrt s\operatorname{diag}(h_{v,i})
                  +\operatorname{diag}(j_{v,i})+E_i(s).
$$

Here $h_{v,i}=m_{v,i}^{-1}\sum_{e\ni v}\sqrt{c_e\rho_e}$. The entries of $E_i$, their $s$ derivatives and their first two $\lambda$ derivatives decay exponentially in $\sqrt{|s|}$ up to fixed polynomial factors. All diagonal parameters and their first two derivatives remain bounded. The convergent Neumann expansion of $\widehat M_i^{-1}$ thus gives

$$
R_\lambda(s)=-\frac{\delta h_\lambda}{2s^{3/2}}
                       +O(\lambda|s|^{-2}),\qquad
\delta h_\lambda=\sum_v(h_{v,B}-h_{v,A})
                =m\varepsilon(1-a)=3\lambda+O(\lambda^2).
\tag{58.7}
$$

The remainder difference is $O(\lambda)$ because the two logarithmic derivatives agree at zero; their matrices need not agree there. This proves the first line of (58.6). A sufficiently large fixed positive shift in (58.7) proves the resolvent lower bound.

Trace summability gives the Laplace identity $R_\lambda(s)=\int_0^\infty e^{-st}h_\lambda(t)\,dt$ on $\operatorname{Re}s>0$. Absolute Fourier inversion on a positive vertical line, followed by a rectangular contour shift to $\operatorname{Re}s=-3/2$, is justified by the first bound in (58.6); horizontal sides vanish as their heights tend to infinity. It yields $|h_\lambda(t)|\le C\lambda e^{-3t/2}$. For $0<t\le1$, invert instead on $\operatorname{Re}s=1/t$. Integrating $|s|^{-3/2}$ gives $C\lambda\sqrt t$. Subtracting the leading term of (58.7) and integrating its $O(\lambda|s|^{-2})$ remainder gives $O(\lambda t)$, since $\mathcal L^{-1}(s^{-3/2})=2\sqrt{t/\pi}$. This proves the remaining upper bounds and early coefficient. A sufficiently small fixed time gives the heat lower bound because $\delta h_\lambda/\lambda\to3$. $\square$

**Corollary 58.3 (Degree-one index and bounded additive errors).** Let $L^i_1=d_{\gamma,i}d_{\gamma,i}^*$ be the actual grounded flux operator of §54, retaining every positive ground-current coordinate. Then, for every $t>0$,

$$
\begin{array}{c|cc}
 &A_\lambda&B_\lambda\\ \hline
\dim\ker L_i&0&0\\
\dim\ker L^i_1&m-1&m\\
\mathcal I_i:=\operatorname{Tr}e^{-tL_i}-\operatorname{Tr}e^{-tL^i_1}&1-m&-m\\
\nu^{\rm norm}_{1,i}:=\dim\ker L^i_1-(m-1)&0&1\\
\mathcal I^{\rm norm}_i:=\mathcal I_i+(m-1)=-\nu^{\rm norm}_{1,i}&0&-1
\end{array}
\tag{58.8}
$$

This normalization subtracts a known background kernel count; the measured scalar traces remain raw. The block (58.1) is also the common first $m+1$ positive degree-one eigenvalues, with multiplicities; the degree-one zero modes precede it.

For every fixed $\delta_R,\delta_H>0$, there is a single sufficiently small $\lambda>0$, depending only on these tolerances and the fixed construction, for which binary recovery of either index in (58.8) has minimax error exactly $1/2$, even given the exact vector (58.1) and both entire scalar response functions with bounded additive error tables.

Proof. Theorem 54.1 gives $\dim\ker L_1=E+G-V=G-1$ and positive spectral pairing, proving (58.8). Choose $\lambda$ so that $\|R_\lambda\|_\infty\le2\delta_R$ and $\|h_\lambda\|_\infty\le2\delta_H$. For each modality supply the midpoint of its two exact trace functions. The errors relative to each model are continuous deterministic tables within the respective bounds, fixed before any private randomness and independently of the procedure. The entire observed functions and exact calibration vector coincide. Consequently every measurable randomized procedure has sum of its two error probabilities at least one, whether it uses adaptive interleavings, repeats, stopping, or the entire tables. Nontermination, if allowed, counts as failure. Taking the infimum over procedures of the maximum over the two labels and their admissible deterministic Borel error tables gives $1/2$: the lower bound just proved is attained by a fair private guess. Exact noiseless traces still distinguish the pair by Theorem 58.2. $\square$

## 59. Exact Gaussian query risk and the calibration-independent local experiment

**Theorem 59.1 (Exact risk for every finite adaptive Gaussian budget).** Fix a known pair $A_\lambda,B_\lambda$ from §58, with its common exact spectral vector supplied. Let the query space be the disjoint union $\mathcal Q=(\{R\}\times(0,\infty))\sqcup(\{H\}\times(0,\infty))$. Set $f_i(R,s)=T_i(s)$ and $f_i(H,t)=\operatorname{Tr}e^{-tL_i}$. Let $\sigma:\mathcal Q\to(0,\infty)$ be known and Borel, the same under both hypotheses, and suppose

$$
0<M_\lambda:=\sup_{q\in\mathcal Q}
 \frac{|f_B(q)-f_A(q)|}{\sigma(q)}<\infty.
\tag{59.1}
$$

For every integer $n\ge0$, allow every measurable causal randomized policy using at most $n$ readings. Its private seed is independent of the unknown label and the noise. At step $k$ it selects a query from the past and its seed and receives

$$
Y_k=f_i(q_k)+\sigma(q_k)Z_k,
\qquad Z_k\overset{\rm iid}{\sim}N(0,1),
\tag{59.2}
$$

with each $Z_k$ independent of all previous observations and all private randomization. For every such known pair and variance function the infimum binary worst-case error is exactly

$$
\inf_{\pi,\widehat i}\ \max_{i\in\{A,B\}}
 \mathbb P_i^{\pi}\{\widehat i\ne i\}
 =\Phi\!\left(-\frac{\sqrt n\,M_\lambda}{2}\right),
\tag{59.3}
$$

where $\Phi$ is the standard normal distribution function. The same formula holds for either index label in (58.8). The infimum need not be attained if the supremum in (59.1) is not attained.

Proof. Write $\theta=-1$ under $A$, $\theta=+1$ under $B$, and $d(q)=(f_B(q)-f_A(q))/\sigma(q)$. Centering a reading at the midpoint and dividing by $\sigma(q)$ gives $N(\theta d(q)/2,1)$. Start instead with $n$ independent master readings $X_k\sim N(\theta M_\lambda/2,1)$ and independent $U_k\sim N(0,1)$. Simulate any policy recursively by feeding it the centered standardized response

$$
\frac{d(q_k)}{M_\lambda}X_k
 +\sqrt{1-\frac{d(q_k)^2}{M_\lambda^2}}\,U_k.
\tag{59.4}
$$

The unused $X_k,U_k$ are independent of the simulated past. Thus this model-independent randomization has exactly the conditional laws (59.2), including randomized query choices and stopping. Every allowed adaptive experiment is therefore a randomization of the master experiment. Its minimax risk is at least the master's symmetric likelihood-ratio risk, the right side of (59.3). Conversely, repeating any fixed query gives equal errors $\Phi(-\sqrt n\,|d(q)|/2)$ under its likelihood-ratio rule. Choose queries with $|d(q)|\uparrow M_\lambda$ to prove the matching infimum. The $n=0$ value is the fair-guess risk $1/2$. This is a two-hypothesis experiment with known candidate responses; it supplies a lower bound for any larger physical class containing the pair. $\square$

**Proposition 59.2 (Universal first variation and local Gaussian limit).** Now fix $\sigma(R,s)=\sigma_R>0$ and $\sigma(H,t)=\sigma_H>0$. For every fixed $m$ and prescribed block as in Theorem 58.1, the same functions

$$
Q(s)=\frac{H(s)(1+s-H(s))}{s(s+2H(s)+1)},\qquad
r_0(s)=3Q'(s),\qquad h_0=\mathcal L^{-1}r_0
\tag{59.5}
$$

give, uniformly on the stated domains,

$$
\begin{aligned}
R_\lambda(s)&=\lambda r_0(s)
       +O\!\left(\lambda^2(1+|s|)^{-3/2}\right)
 &&(\operatorname{Re}s\ge-3/2),\\
h_\lambda(t)&=\lambda h_0(t)+O(\lambda^2e^{-3t/2})
 &&(t>0),\\
\frac{M_\lambda}{\lambda}&\longrightarrow
M_0:=\max\left\{\frac{\sup_{s>0}|r_0(s)|}{\sigma_R},
                  \frac{\sup_{t>0}|h_0(t)|}{\sigma_H}\right\}
\in(0,\infty).
\end{aligned}
\tag{59.6}
$$

Constants in the remainders may depend on the fixed block and $m$; $r_0,h_0,M_0$ do not. Apparent singularities in (59.5) in this half-plane are removable. For every sequence $\lambda_k\downarrow0$ and nonnegative integer budgets $n_k$ such that $n_k\lambda_k^2\to\rho\in[0,\infty]$, the exact pair risks tend to

$$
\Phi(-M_0\sqrt\rho/2),
\tag{59.7}
$$

with value $1/2$ at $\rho=0$ and $0$ at $\rho=\infty$. For $0<\rho<\infty$, the master experiment has sufficient statistic converging to $N(\theta M_0\sqrt\rho/2,1)$, and repeated deterministic queries approaching the optimal standardized gap realize the same local experiment.

Proof. Differentiate (58.4) at zero, initially away from its limiting zeros. The first derivatives of the leaf products agree by (58.3) and cancel. Crucially, the limiting center factors are different:

$$
(\beta_AP_A)|_0=s+H,\qquad (\beta_BP_B)|_0=2s.
$$

Since $a'(0)=3$ and $m\varepsilon'(0)=3$, their contribution gives

$$
\left.\partial_\lambda\log\frac{D_B}{D_A}\right|_0
 =\frac{3H+3H[2s-(s+H)]}{d_A}
 =3Q(s).
\tag{59.8}
$$

Differentiation in $s$ proves (59.5). Analytic division by the shared factors $s+\lambda$ and $s+g_j$ makes the logarithmic-derivative difference jointly analytic near each limiting zero. The parameter functions extend to a fixed complex neighborhood of zero; the divided factors stay uniformly nonzero on the compact disks. Taylor's theorem there, and off the disks, gives a uniform $O(\lambda^2)$ remainder. The large-$s$ Neumann series used in (58.7), with two bounded parameter derivatives of the analytic matrix $\widehat M_i$, gives its weighted version in (59.6). Contour inversion as in Theorem 58.2 gives the heat remainder and defines $h_0$ by an absolutely convergent vertical integral. In particular $h_0$ is bounded, and

$$
r_0(s)=-\frac{3}{2s^{3/2}}+O(s^{-2})\quad(s\to+\infty),
\qquad h_0(t)=-3\sqrt{t/\pi}+O(t)\quad(t\downarrow0).
$$

Thus $M_0$ is positive and finite. Uniform convergence of the standardized gaps gives $M_\lambda/\lambda\to M_0$, so Theorem 59.1 proves (59.7). The standardized sum of the master readings is exactly $N(\theta\sqrt{n_k}M_{\lambda_k}/2,1)$. Choose deterministic $q_k$ with $|d_{\lambda_k}(q_k)|\ge M_{\lambda_k}-\lambda_k^2$; the signed standardized sum of $n_k$ repeats has the same finite-$\rho$ limit. This establishes the attainable local experiment as well as the lower bound for every adaptive policy. For $\rho=0$ or $\infty$, (59.3) gives the stated endpoint risks directly. In particular, for every fixed finite budget, minimax error over the whole small-$\lambda$ family is $1/2$, even when the policy may use the supplied exact $\lambda$ and prescribed block. $\square$

### 59.3. Sources and verification boundary

The literature status of this append is `repo-derived`, using Lemma 18.1 and §§52,54–57 at Theory revision `d1a5eba8fcfa9f681e050707ad937a81e7546e21`. The owner supplied the analytic general-block and Gaussian proof in `metric-prescribed-low-spectrum-proof.txt`; the finished independent Codex CLI construction in `metric-two-poles-independent-proof.txt` supplies a separate two-pole result and the one-edge gap argument. This Codex CLI preparation is a serial synthesis using the source `theory-volume-template` skill. Supporting evidence supplied by the owner comprises exact symbolic determinant checks for 1–5 connectors and independent mpmath consistency checks, including `metric-prescribed-low-spectrum-replay.txt` at $m=1,2,4$. Finite checks support the algebra; the analytic arguments above establish the universal statements. A GPT Pro audit independently checked the Gaussian simulation and, in a focused follow-up using the distinct limiting center factors, the simultaneous root slopes and the first variation (59.8). No Lean/kernel verification or external priority is claimed. Fresh Gaussian readings in §59 and fixed bounded additive tables in Corollary 58.3 are distinct experiments; direct flux measurements are additional observables.

## 追加锚（本行以下为增补区）

## 60. Exact finite scalar calibration with a physical boundary gap

This section adds exact matching at arbitrary prescribed finite scalar heat ages and resolvent shifts to the initial-spectrum construction of §58. It uses the physical heat space of §52 and the actual finite-ground flux complex of §54. The premises and earlier conclusions are unchanged; all references to §§52–59 are to [Theory revision `4b076e62638806427e76296759b81d5bb6be1a1b`](https://github.com/the-omega-institute/trureturing-source-theories/blob/4b076e62638806427e76296759b81d5bb6be1a1b/docs/develop/theory/METRIC_HIDDEN_BETTI_SENSOR_AND_FREQUENCY_COUNTS.md).

**Theorem 60.1 (Exact mixed scalar samples and initial eigenvalues).** Fix $m\ge1$, $0<g_1<\cdots<g_m<d:=3/2$, distinct positive heat ages $t_1,\ldots,t_k$, and distinct positive scalar resolvent shifts $s_1,\ldots,s_\ell$, where $k,\ell\ge0$ and $n:=k+\ell\ge1$. Put $r=m+n$. There is $\lambda_0\in(0,g_1)$ such that, for each $0<\lambda<\lambda_0$, two connected dynamic-mass metric trees $A_\lambda,B_\lambda$ on the same labelled topology have $V=r+2$, $E=r+1$, and exactly the same first $m+1$ scalar eigenvalues

$$
\lambda,g_1,\ldots,g_m,
\qquad \text{all simple, with every other scalar eigenvalue greater than }d.
\tag{60.1}
$$

Writing $Q_i(t)=\operatorname{Tr}e^{-tL_i}$ and $T_i(s)=\operatorname{Tr}(s+L_i)^{-1}$ for the raw traces on the full edge-plus-dynamic-vertex space, one has exactly

$$
Q_A(t_j)=Q_B(t_j)\quad(1\le j\le k),\qquad
T_A(s_u)=T_B(s_u)\quad(1\le u\le\ell).
\tag{60.2}
$$

Every edge length and diffusivity is one. All conductivities, densities and vertex masses are strictly positive and finite at each physical member. Grounds are nonnegative and finite; the positive physical grounds and their mass-normalized values have a positive lower bound independent of $\lambda$. Physical masses vary between the candidates. The common values in (60.2) are produced by the construction, rather than being arbitrary prescribed numerical trace values. Constants and $\lambda_0$ may depend on the entire fixed design, including its spacings.

Proof. Attach $r$ labelled leaves $v_j$ to vertex $2$ of the unit edge $12$. On $12$ set $c=\rho=1$; on every leaf edge set $c=\rho=\varepsilon$. Leaf masses are one. With physical ground conductances denoted by $\gamma$, choose

$$
\begin{aligned}
A:&\quad (m_1,m_2)=(1,1),
&& (\gamma_1,\gamma_2,\gamma_{v_j})=(0,0,b^A_j),\\
B:&\quad (m_1,m_2)=(a^{-1},(2-a)^{-1}),
&& (\gamma_1,\gamma_2,\gamma_{v_j})=
       \left(0,\frac{(1-a)^2}{2-a},b^B_j\right).
\end{aligned}
\tag{60.3}
$$

Both candidates use the same $\varepsilon$. Let $H(s)=\sqrt s\coth\sqrt s$, $K(s)=\sqrt s\operatorname{csch}\sqrt s$, with $H(0)=K(0)=1$ and $H^2-K^2=s$. For each candidate put

$$
\begin{aligned}
(\alpha_A,\beta_A,j_{2,A})&=(1,1,0),&
(\alpha_B,\beta_B,j_{2,B})&=(a,2-a,(1-a)^2),\\
P_i&=s+\alpha_iH,& C_{j,i}&=s+b^i_j+\varepsilon H,\\
d_A&=s(s+2H+1),&d_B&=d_A+a(1-a)^2H.
\end{aligned}
$$

If $N_i(s)$ is the physical current matrix and $W_i=\operatorname{diag}(m_v)$, direct current balance gives

$$
W_i^{-1}N_i=
\begin{pmatrix}
P_i&-\alpha_iK&0\\
-\beta_iK&s+j_{2,i}+\beta_i(1+r\varepsilon)H&-\beta_i\varepsilon K\mathbf1^{\mathsf T}\\
0&-\varepsilon K\mathbf1&\operatorname{diag}(C_{j,i})
\end{pmatrix}.
$$

The two-by-two determinant before attaching leaves is $d_i$, using $H^2-K^2=s$. Expanding the leaf Schur complement therefore gives the exact determinant

$$
D_i:=\det(W_i^{-1}N_i)
=d_i\prod_j C_{j,i}
 +\beta_iP_i\left[r\varepsilon H\prod_j C_{j,i}
 -\varepsilon^2K^2\sum_j\prod_{v\ne j}C_{v,i}\right].
\tag{60.4}
$$

This polynomial expression retains every endpoint and is analytic in $a,\varepsilon,b$ at zero. By (52.3), equivalently (58.5),

$$
T_i(s)=(r+1)r_D(s)+\partial_s\log D_i(s),
\qquad r_D(s)=\frac{H(s)-1}{2s}.
\tag{60.5}
$$

Indeed $\det N_i=(\det W_i)D_i$ and the physical mass factor is constant in $s$, even when masses subsequently depend on $\lambda$. Each density-rescaled leaf edge still contributes its full unit-interval Dirichlet trace $r_D$.

Choose distinct high base grounds $h_1,\ldots,h_n\in(d,d+1)$ as specified below, and let $c=(g_1,\ldots,g_m,h_1,\ldots,h_n)$. At the analytic base $p_0$, where $a=\varepsilon=0$ and $b=c$, both determinants equal

$$
D_0(s)=d_A(s)\prod_{j=1}^r(s+c_j).
$$

To apply the implicit function theorem to heat constraints, an extension of the actual heat trace is necessary. Fix $b_*>0$. On $\operatorname{Re}s\ge b_*$, $D_0$ has no zeros or Dirichlet poles. This remains true in a small complex parameter neighborhood: compact lower bounds handle bounded $s$, while uniformly at infinity

$$
D_i(s)=s^{r+2}(1+O(|s|^{-1/2})),\qquad
\partial_s\log D_i(s)=\frac{r+2}{s}
 -\frac{\alpha_i+\beta_i+(\beta_i+1)r\varepsilon}{2s^{3/2}}
 +O(|s|^{-2}).
$$

The convergent large-$s$ matrix expansion and holomorphic parameter bounds give the same uniform control after parameter differentiation on a smaller neighborhood. In particular $F_i(s;p):=\partial_s\log D_i(s;p)-\partial_s\log D_0(s)$ is jointly holomorphic there and is $O(\|p-p_0\|(1+|s|)^{-3/2})$ on the vertical line. Define, for $t>0$,

$$
q_i(t;p)=q_0(t)+\frac{1}{2\pi i}
 \int_{b_*-i\infty}^{b_*+i\infty}e^{st}F_i(s;p)\,ds.
\tag{60.6}
$$

Here $q_0$ is the heat trace of the direct sum of the ungrounded unit edge with unit dynamic endpoint masses, $r$ Dirichlet unit intervals, and $r$ scalar atoms at the rates $c_j$. Its resolvent is precisely (60.5) with $D_0$. The integral is absolutely and locally normally convergent in $p$, hence defines a holomorphic extension, real on real parameters. At physical parameters, (60.5) identifies $F_i$ as the Laplace transform of $Q_i-q_0$. These heat traces are continuous for $t>0$ and integrable after multiplication by $e^{-b_*t}$; Fourier inversion with the integrable transform $F_i(b_*+iy;p)$ proves $q_i=Q_i$. Thus (60.6) extends the full metric-graph heat trace. The base is an analytic device, not a physical zero-conductivity or infinite-mass member. Differentiating the normally convergent integral yields

$$
\left.\partial_{b_j}\partial_s\log D_i\right|_{p_0}
 =-(s+c_j)^{-2},\qquad
\left.\partial_{b_j}q_i(t;p)\right|_{p_0}
 =-t e^{-c_jt}.
\tag{60.7}
$$

The high grounds can be chosen so that the $n$ by $n$ matrix

$$
J_{ij}=-t_i e^{-h_jt_i}\quad(1\le i\le k),\qquad
J_{k+u,j}=-(s_u+h_j)^{-2}\quad(1\le u\le\ell)
\tag{60.8}
$$

is invertible. The row functions of $h$ are independent on every open interval in $(d,d+1)$: an identically vanishing combination continues to the complex plane away from the points $-s_u$, where its double-pole principal parts force all rational coefficients to vanish. The remaining distinct exponentials are independent, by repeated differentiation or the Rolle zero bound. Their evaluation vectors therefore span $\mathbb R^n$, so choose $n$ forming a basis; these nodes are necessarily distinct. For heat-only designs any distinct high nodes work: a nonzero combination of $n$ distinct real exponentials has at most $n-1$ distinct real zeros, by division by one exponential, differentiation, and induction using Rolle's theorem.

Hold $b^A_{m+j}=h_j$ fixed. Set $\Pi=\prod_vc_v>0$ and $F_j=d_A(-g_j)\prod_{v\ne j}(c_v-g_j)\ne0$ for $j\le m$. The nonvanishing uses the one-edge gap from §58: for $0<u\le d$, $H(-u)>1-u/2$, so $-u+2H(-u)+1>3-2u\ge0$. Hence $D_0$ has only the simple zeros $0,-g_1,\ldots,-g_m$ in $\operatorname{Re}s\ge-d$.

First impose $D_A(-\lambda)=D_A(-g_1)=\cdots=D_A(-g_m)=0$ in the variables $(\varepsilon,b^A_1,\ldots,b^A_m)$. At zero the first Jacobian row is $(r\Pi,0,\ldots,0)$ and the lower ground block is $\operatorname{diag}(F_j)$. The analytic implicit function theorem applies. With this analytic $A(\lambda)$ and $\varepsilon(\lambda)$ fixed, impose on $B$

$$
D_B(-\lambda)=D_B(-g_j)=0\ (1\le j\le m),\qquad
q_B(t_i)=q_A(t_i),\qquad T_B(s_u)=T_A(s_u)
\tag{60.9}
$$

in the $1+m+n$ variables $(a,b^B_1,\ldots,b^B_m,b^B_{m+1},\ldots,b^B_r)$. The spectral rows have first row $(\Pi,0,\ldots,0)$, lower low-ground block $\operatorname{diag}(F_j)$, and zero high-ground columns. By (60.7) the remaining high-ground block is $J$. The full Jacobian is block lower triangular with invertible diagonal blocks, so the analytic implicit function theorem proves all of (60.9) exactly, using the genuine extension (60.6).

Since $D_0'(0)=3\Pi$, $\partial_\varepsilon D_B(0)|_{p_0}=0$, and the $a$ derivative vanishes at $-g_j$, differentiation gives

$$
\begin{aligned}
\varepsilon&=3\lambda/r+O(\lambda^2),&a&=3\lambda+O(\lambda^2),\\
(b^A_j)'(0)&=(b^B_j)'(0)=-3H(-g_j)/r\quad(j\le m),&
b^B_{m+j}&=h_j+O(\lambda).
\end{aligned}
\tag{60.10}
$$

Thus $b^B_j-b^A_j=O(\lambda^2)$ for $j\le m$. For small positive $\lambda$, $\varepsilon>0$, $0<a<1/2$, and all leaf grounds exceed half their base values. The extra $B$ ground obeys $j_{2,B}\ge1/4$ and $\gamma_{2,B}\ge1/8$, proving the asserted positivity and ground gaps.

Finally these determinant zeros are the entire initial spectrum. The uniform large-$s$ expansion in $\operatorname{Re}s\ge-d$ excludes zeros outside a fixed compact set. On the remaining compact set, convergence to $D_0$ and Rouché's theorem give exactly one simple zero near each listed base zero and no others; (60.9) locates them exactly. There is no Dirichlet level in this half-plane, since $\pi^2>d$. Harmonic extension of current-matrix nullvectors gives actual edge eigenfunctions, and (60.5) gives residue one at each simple zero. Connectedness and a positive ground give scalar kernel zero. This proves (60.1)–(60.2). $\square$

**Proposition 60.2 (Named physical boundary and actual grounded indices).** For the pair above, inject a unit physical Laplace-domain current at the same named degree-one vertex $1$, at shift $1$, and measure its temperature $Z_i(1)$. Then

$$
Z_A(1)\longrightarrow\tfrac12,\qquad
Z_B(1)=3\lambda+O(\lambda^2),\qquad
|Z_A(1)-Z_B(1)|\ge\tfrac14
\tag{60.11}
$$

after reducing $\lambda_0$. Retaining every positive ground-current coordinate as in §54, the actual ground counts, flux zero multiplicities, and heat supertraces are respectively

$$
\begin{array}{c|cc}
 &A_\lambda&B_\lambda\\ \hline
G&r&r+1\\
\dim\ker L_0&0&0\\
\dim\ker L_1&r-1&r\\
\mathcal I:=\operatorname{Tr}e^{-tL_0}-\operatorname{Tr}e^{-tL_1}&1-r&-r
\end{array}
\tag{60.12}
$$

All positive scalar and flux eigenvalues pair with multiplicity. At every calibrated heat age the $B$ flux heat trace exceeds the $A$ flux heat trace by exactly one.

Proof. Eliminate the leaves at a fixed positive $s$, and put

$$
\mathcal B_i=s+j_{2,i}+\beta_i(1+r\varepsilon)H
 -\beta_i\varepsilon^2K^2\sum_j C_{j,i}^{-1},\qquad
Z_i(s)=(N_i^{-1})_{11}
 =\frac{\alpha_i\mathcal B_i}{P_i\mathcal B_i-\alpha_i\beta_iK^2}.
\tag{60.13}
$$

The factor $\alpha_i=m_{1,i}^{-1}$ follows from $N_i^{-1}=(W_i^{-1}N_i)^{-1}W_i^{-1}$ and is essential for the physical unit-current normalization. For $A$, (60.13) tends to $(s+H)/[s(s+2H+1)]$, whose value at $s=1$ is exactly $1/2$. For $B$, $\mathcal B_B\to s+1+2H$ and $P_B\to s$, giving $Z_B(s)=a/s+O(\lambda^2)$ for each fixed $s>0$. Equation (60.10) proves (60.11). These are positive passive responses of the physical PDE with dynamic vertex balance; temperature evaluation is continuous on its form domain and vertex $1$ remains a degree-one boundary point.

For the flux calculation use

$$
H_1^\gamma=\bigoplus_eL^2((0,1),c_e\,dr)\oplus\mathbb C^\Gamma,
\qquad d_\gamma u=((u'_e)_e,(\sqrt{\gamma_v}u_v)_{v\in\Gamma}),
\quad \Gamma=\{v:\gamma_v>0\}.
$$

Then $L_0=d_\gamma^*d_\gamma$ is exactly the scalar operator and $L_1=d_\gamma d_\gamma^*$. In the flux kernel the edge fields are constant and the augmented incidence equation is $B_{\rm inc}J+I_\Gamma\operatorname{diag}(\sqrt\gamma)z=0$. Connectedness and at least one positive ground give this matrix rank $V$. Thus $\dim\ker L_1=E+G-V=G-1$; polar decomposition pairs the positive spectra and gives $\mathcal I=V-E-G=1-G$, as in Theorem 54.1. Here $G_A=r$, $G_B=r+1$, proving (60.12). In particular $\operatorname{Tr}e^{-tL_{1,B}}-\operatorname{Tr}e^{-tL_{1,A}}=Q_B(t)-Q_A(t)+1$. The underlying physical first Betti number remains zero in both trees; no ground coordinate or dynamic vertex is removed. $\square$

**Proposition 60.3 (Uniform trace scale and calibrated first variation).** Set $R_\lambda=T_B-T_A$, $h_\lambda=Q_B-Q_A$, and $\Delta_\lambda=r\varepsilon(1-a)=3\lambda+O(\lambda^2)$. There are $c,C>0$, depending on the fixed construction, such that

$$
\begin{aligned}
|R_\lambda(s)|&\le C\lambda(1+|s|)^{-3/2}
 &&(\operatorname{Re}s\ge-d),\\
|h_\lambda(t)|&\le C\lambda\min(\sqrt t,1)e^{-dt}
 &&(t>0),\\
c\lambda\le\sup_{s>0}|R_\lambda(s)|&\le C\lambda,\qquad
c\lambda\le\sup_{t>0}|h_\lambda(t)|\le C\lambda,\\
R_\lambda(s)&=-\frac{\Delta_\lambda}{2s^{3/2}}
                  +O(\lambda|s|^{-2}) &&(|s|\to\infty,\ \operatorname{Re}s\ge-d),\\
h_\lambda(t)&=-\Delta_\lambda\sqrt{t/\pi}+O(\lambda t)
 &&(0<t\le1).
\end{aligned}
\tag{60.14}
$$

The first line means the holomorphic extension after removal of the common low poles. In particular finite exact matching is compatible with a nonzero full scalar trace difference of uniform order $\lambda$.

Proof. Divide both determinants by their common simple factors $s+\lambda,s+g_j$. The remaining nonvanishing factors coincide at zero and are uniformly bounded away from zero on compact disks about the removed poles. Compact lower bounds elsewhere and analytic parameter estimates give an $O(\lambda)$ logarithmic-derivative difference on the bounded part of the half-plane. The large-$s$ expansion used above gives

$$
\sum_v(h_{v,B}-h_{v,A})=r\varepsilon(1-a)=\Delta_\lambda,
\qquad h_{v,i}=m_{v,i}^{-1}\sum_{e\ni v}\sqrt{c_e\rho_e}.
$$

Changing leaf grounds affects the $s^{-2}$ remainder, not this $s^{-3/2}$ coefficient. Holomorphic bounds on the parameter curve give the factor $\lambda$ in the remainder, since the two logarithmic derivatives agree at zero. This proves the resolvent bounds exactly as in Theorem 58.2. Absolute inversion on a positive line and a contour shift to $\operatorname{Re}s=-d$ give $C\lambda e^{-dt}$. Inversion on $\operatorname{Re}s=1/t$ additionally gives $C\lambda\sqrt t$ for $t\le1$. Subtracting the leading term and using $\mathcal L^{-1}(s^{-3/2})=2\sqrt{t/\pi}$ gives the uniform $O(\lambda t)$ remainder. The two heat upper estimates combine into (60.14), after changing $C$. A sufficiently large fixed positive shift and a sufficiently small fixed heat age give the respective lower bounds because $\Delta_\lambda/\lambda\to3$.

More precisely, let $r_0,h_0$ be the already established functions of Proposition 59.2,

$$
r_0(s)=3\partial_s\left[\frac{H(s)(1+s-H(s))}{s(s+2H(s)+1)}\right],
\qquad h_0=\mathcal L^{-1}r_0,
$$

and set $\eta_j=(b^B_{m+j})'(0)$. The calibrated first variations are

$$
\begin{aligned}
r_{\rm cal}(s)&=r_0(s)-\sum_{j=1}^n\frac{\eta_j}{(s+h_j)^2},\\
h_{\rm cal}(t)&=h_0(t)-t\sum_{j=1}^n\eta_j e^{-h_jt},\\
J\eta&=-\bigl(h_0(t_1),\ldots,h_0(t_k),r_0(s_1),\ldots,r_0(s_\ell)\bigr)^{\mathsf T}.
\end{aligned}
\tag{60.15}
$$

Indeed the low-ground first derivatives cancel by (60.10), while $a'(0)=r\varepsilon'(0)=3$. The distinct limiting center factors are $(\beta_AP_A)|_0=s+H$ and $(\beta_BP_B)|_0=2s$, so differentiating (60.4) gives

$$
\left.\partial_\lambda\log(D_B/D_A)\right|_0
 =\frac{3H(1+s-H)}{s(s+2H+1)}+\sum_j\frac{\eta_j}{s+h_j}.
$$

Differentiation in $s$ and inversion prove (60.15). The same analytic division and large-$s$ estimates give $R_\lambda=\lambda r_{\rm cal}+O(\lambda^2(1+|s|)^{-3/2})$ and $h_\lambda=\lambda h_{\rm cal}+O(\lambda^2e^{-dt})$ uniformly on the respective domains. The finite rational correction cannot remove the nonzero $s^{-3/2}$ coefficient. For fixed high nodes and design these first variations do not depend on the prescribed low excited block. The Gaussian experiment theorem is still Theorem 59.1, applied to these candidate responses if additional noisy probes are allowed; no new all-policy noiseless conclusion follows from (60.2). $\square$

**Corollary 60.4 (Finite-query minimax and boundary nonidentifiability).** Supply the exact spectral vector (60.1) and only the exact scalar readings at the prescribed finite sets in (60.2). Even for the known binary pair, the minimax error for identifying $G$, $\dim\ker L_1$, or $\mathcal I$ is $1/2$. The minimax expected absolute loss for the physical boundary target $Z(1)$ is exactly

$$
\inf_{\widehat Z}\max_{i=A,B}\mathbb E_i|\widehat Z-Z_i(1)|
 =\frac{|Z_A(1)-Z_B(1)|}{2}\ge\frac18.
\tag{60.16}
$$

These conclusions allow private randomness, repeated queries, stopping and adaptive choice within the prescribed sets.

Proof. Every allowed query returns the same value under both candidates. Coupling the private seeds makes the entire transcripts identical, including stopping. Thus the two data laws coincide. Binary error probabilities have sum at least one, with a fair guess attaining worst-case error $1/2$. Under the common output law the triangle inequality gives $\mathbb E|\widehat Z-Z_A(1)|+\mathbb E|\widehat Z-Z_B(1)|\ge|Z_A(1)-Z_B(1)|$; the deterministic midpoint attains equality in the worst-case bound. This proves (60.16), and hence absence of an inverse modulus for this boundary target from these exact finite data.

There is also a bounded-noise consequence for both entire scalar trace tables. Given positive tolerances $\delta_R,\delta_H$, choose $\lambda$ so that the two sup-norm gaps in (60.14) are at most $2\delta_R,2\delta_H$. Supply their midpoint tables. The errors under either model are fixed continuous functions, chosen before the private seed, bounded by the respective tolerances, and zero at every calibrated sample. The complete noisy tables and exact side data coincide, while (60.11) still gives the boundary gap. Thus the worst-case absolute-loss lower bound $1/8$ persists in this different observation experiment, by the same proof. $\square$

### 60.5. Scope, scaling and sources

The order of quantifiers is: fix the finite ages, shifts and low excited rates; choose the high leaves and a sufficiently small $\lambda$; then construct the pair. Duplicated queries add no constraints. Exact equality is asserted at the fixed scalar samples, not on a continuum or for one pair against every randomized adaptive policy with unrestricted real query points. The supplied spectral data contain eigenvalues and multiplicities, not eigenvectors, boundary residues, physical masses or ground locations. The boundary response and flux measurements are additional observations. There is no contradiction with §§43 and 53: here graph size grows as $V=m+k+\ell+2$.

The family leaves bounded-mass, positive-incidence compact classes: $m_{1,B}\sim(3\lambda)^{-1}$ and $\varepsilon\sim3\lambda/r$. Each individual physical member nevertheless has positive finite masses and positive connector coefficients, with no hard clamps. The construction requires a sufficiently small lowest rate; it does not prescribe a lowest rate bounded away from zero. If unit diffusivity is relaxed, any distinct positive excited rates can be realized: choose $\kappa$ with $\max_jg_j/\kappa<3/2$, apply the theorem to rates $g_j/\kappa,\lambda/\kappa$, ages $\kappa t_i$ and shifts $s_u/\kappa$, then multiply all conductivities and grounds by $\kappa$. This gives $L\mapsto\kappa L$, $Q(t)\mapsto Q(\kappa t)$, $T(s)\mapsto\kappa^{-1}T(s/\kappa)$, and a boundary gap tending to $1/(2\kappa)$ at shift $\kappa$.

This is a `repo-derived` extension of [Theory #858](https://github.com/the-omega-institute/trureturing-source-theories/pull/858), using (52.3), Theorem 54.1 and §§58–59 at the immutable revision linked above. The construction source is `paired-marginal-wu-heat-20261209/heat/runner/89c7b3cb0eac8ae09c1260d5/attempt-1/proof.txt`. For original metric-graph cohomological background see Olaf Post, [*Spectral analysis of metric graphs and related spaces*, arXiv:0712.1507v2](https://arxiv.org/abs/0712.1507v2), §3 and Theorem 4.3; the distinction between its edge-only setting and the present dynamic-mass finite-ground space remains as stated in §54. The new conjunction here is exact finite global scalar matching, the prescribed initial spectrum, differing actual grounded indices, and a nonvanishing physical named-boundary gap; the uniform scale and Gaussian simulation mechanism are inherited and adapted from §§58–59.

Prepared serially by Codex CLI from the supplied analytic proof, using the repository's `theory-volume-template` writing skill. The supplied replay supports the determinant, mixed Jacobian, nonlinear matching and physical boundary normalization numerically; separate symbolic checks of the center determinant and arrowhead formula for one through three leaves also passed. The arguments above, rather than those finite diagnostics, establish the exact statements. No Lean/kernel verification or external priority is asserted.

## 追加锚（本行以下为增补区）

## 61. Fixed masses, an added ground, and an all-shift boundary order

This continuation uses the `generic-v1` atomizer and starts after the append anchor of the immutable Theory base `07e2d05c0af925630170bef88a56b0ec126a1d9a`. It extends §§54, 58, and 60. The new ground changes only ground conductances; every mass and every edge parameter is conserved.

**Theorem 61.1 (Fixed-mass finite-data ambiguity with a ground-controlled boundary order).** Fix $m\ge1$, distinct rates $0<g_1<\cdots<g_m<d:=3/2$, distinct positive ages $t_1,\ldots,t_k$, and distinct positive shifts $s_1,\ldots,s_\ell$, with $n:=k+\ell\ge1$. Put $r=m+n$. For all sufficiently small $\lambda\in(0,g_1)$ there is a fixed labelled tree and a pair of physical candidates $A=A_{\lambda}$ and $B=B_{\lambda,x}$ with the following properties.

They have the same $V=r+2$ vertices and $E=r+1$ edges, all edge lengths equal to one, all vertex masses equal to one, and identical positive edge conductivities and densities. The central edge has conductivity and density one. Each of the $r$ leaves has a common conductivity and density $\varepsilon>0$. Candidate $A$ has no ground at vertex $1$; candidate $B$ has an additional ground of conductance $x>0$ there. All other ground conductances are positive and finite in both candidates, and may be compensated along the construction.

The scalar operators have the same simple initial spectrum
$$
\lambda,g_1,\ldots,g_m,
\qquad
\text{and every other scalar eigenvalue is greater than }d.
\tag{61.1}
$$
Their raw scalar traces agree at the prescribed finite queries:
$$
Q_A(t_i)=Q_B(t_i)\quad(1\le i\le k),\qquad
T_A(s_u)=T_B(s_u)\quad(1\le u\le\ell).
\tag{61.2}
$$
Their actual finite-ground flux complexes satisfy
$$
G_A=r+1,\quad G_B=r+2,\qquad
\dim\ker L_{1,A}=r,\quad \dim\ker L_{1,B}=r+1,
\tag{61.3}
$$
and the true grounded superindices are
$$
\mathcal I_A=-(r),\qquad \mathcal I_B=-(r+1).
\tag{61.4}
$$

At the named degree-one vertex $1$, let $Z_i(s)$ be the physical temperature produced by a unit physical current at shift $s\ge0$ (the endpoint thermal impedance). For each fixed design there is a neighbourhood $0<x<x_0$ such that
$$
Z_B(s)<Z_A(s)\qquad(s\ge0).
\tag{61.5}
$$
For every compact interval $I\subset[0,\infty)$ there are design-dependent constants $0<c_I\le C_I<\infty$ with
$$
c_Ix\le Z_A(s)-Z_B(s)\le C_Ix
\qquad(s\in I,\ 0<x<x_I).
\tag{61.6}
$$
Thus the all-shift order is strict, while its compact-shift size is exactly of order $x$.

*Proof.* Use one edge $12$ and attach $r$ labelled leaves to vertex $2$. Let $H(s)=\sqrt{s}\coth\sqrt{s}$ and $K(s)=\sqrt{s}\operatorname{csch}\sqrt{s}$, with their removable values $H(0)=K(0)=1$ and identity $H^2-K^2=s$. Set
$$
P(s)=s+H(s),\qquad C_j(s)=s+h_j+\varepsilon H(s),
$$
where the $h_j$ are the leaf ground conductances. With central ground conductances $x$ at vertex $1$ and $b$ at vertex $2$, the mass-divided current matrix has the arrowhead determinant
$$
\begin{aligned}
D(s;x,b,h,\varepsilon)
&=D_c(s;x,b)\prod_{j=1}^{r}C_j(s)\\
&\quad +(P(s)+x)\left[
 r\varepsilon H(s)\prod_{j=1}^{r}C_j(s)
 -\varepsilon^2K(s)^2
   \sum_{j=1}^{r}\prod_{v\ne j}C_v(s)\right],\\
D_c(s;x,b)&=(P(s)+x)(P(s)+b)-K(s)^2 .
\end{aligned}
\tag{61.7}
$$
Direct expansion of the $(r+2)\times(r+2)$ arrowhead matrix gives (61.7); in particular no connector endpoint is omitted. Since the mass matrix is constant in $s$, the raw scalar resolvent identity inherited from §60 is
$$
T(s)=(r+1)\,r_D(s)+\partial_s\log D(s),
\qquad
r_D(s)=\frac{H(s)-1}{2s}.
\tag{61.8}
$$
The same formula is valid for the physical determinant because all masses are one.

At $\varepsilon=0$, $x=0$, and $b=0$, the central factor is $s(s+2H+1)$. The argument of §58 shows that it has no other zero in $\operatorname{Re}s\ge-d$. For a chosen small $\lambda$, set
$$
b_* =\frac{K(-\lambda)^2}{P(-\lambda)}-P(-\lambda)
     =3\lambda+O(\lambda^2)>0.
\tag{61.9}
$$
Then $D_c(-\lambda;0,b_*)=0$. Since $P(-\lambda)>1/2$ and $b_*=O(\lambda)$, compact analytic convergence and the large-$s$ estimate
$$
D(s)=s^{r+2}\bigl(1+O(|s|^{-1/2})\bigr)
\qquad(\operatorname{Re}s\ge-d)
\tag{61.10}
$$
give exactly one simple central zero near $-\lambda$ and no other zeros in this half-plane after the remaining leaf grounds are chosen near $g_1,\ldots,g_m,h_1,\ldots,h_n$. There are no interval Dirichlet poles there because $\pi^2>d$.

Choose distinct high base grounds $h_{m+1},\ldots,h_r\in(d,d+1)$. After removing the common simple factors at $-\lambda,-g_1,\ldots,-g_m$, the difference of the logarithmic derivatives in (61.8) is holomorphic and $O((1+|s|)^{-3/2})$ on a right vertical line, uniformly in a small complex parameter neighbourhood. The absolutely convergent difference-of-resolvents inversion used in (60.6) therefore supplies a jointly analytic heat-trace extension. At the zero-incidence base, the derivatives with respect to the high grounds are
$$
-t_i e^{-h_jt_i},\qquad -(s_u+h_j)^{-2}.
\tag{61.11}
$$
The corresponding $n$ row functions of $h$ are linearly independent, so the high grounds can be chosen so that this Jacobian is invertible.

First use the implicit function theorem to choose $b_A$ and the $m$ low leaf grounds of $A$, with $\varepsilon$ small and positive, so that the $m+1$ roots in (61.1) are exact. Then introduce $x$ for $B$ and solve for $b_B$ and all $r$ leaf grounds using those same $m+1$ root equations and the $n$ equalities in (61.2). The spectral Jacobian has an invertible low-ground diagonal block; its high-ground columns are zero. The remaining block is (61.11), exactly the high-ground Jacobian of §60. Hence the full Jacobian is invertible. At $x=0$ the $B$ branch equals $A$, and for small $x>0$ all masses, lengths, conductivities, densities, and edge topology remain literally unchanged. Only ground conductances move, with the new $x$ at vertex $1$.

For the index, all positive ground-current coordinates are retained. Since $V=r+2$, $E=r+1$, and both candidates have $G>0$, §54 gives
$$
\dim\ker L_1=E+G-V=G-1,\qquad
\mathcal I=V-E-G=1-G,
$$
which proves (61.3)--(61.4). This is the actual grounded index; no ground coordinate is discarded and no dynamic vertex is converted into a clamp.

It remains to prove the order of the physical boundary response. At $\varepsilon=0$, $x=0$, and $b=b_*$, differentiating $D_c(-\lambda;0,b(x))=0$ gives
$$
b'(0)=-\kappa,\qquad
\kappa=\frac{K(-\lambda)^2}{P(-\lambda)^2}
      =1+\frac{b_*}{P(-\lambda)}.
\tag{61.12}
$$
The leaf compensators are decoupled from vertex $1$ at this base. Writing $Z=(N^{-1})_{11}$ for the physical current inverse, its first variation along the branch is
$$
Z'_{11}(s)=-Z_{11}(s)^2+\kappa Z_{12}(s)^2
=-Z_{11}(s)^2\left(
 1-\kappa\frac{K(s)^2}{(P(s)+b_*)^2}\right).
\tag{61.13}
$$
For $s\ge0$, $H(s)\ge1$, $K(s)\le1$, $P(s)\ge1$, and $\kappa<1+2b_*<(1+b_*)^2$. Thus (61.13) is strictly negative at every nonnegative shift.

For the full graph, this strict sign persists on every compact shift interval by analytic continuity. For large shifts, the direct $+x$ term dominates the bounded derivatives of the other ground compensators. More explicitly, with $N_{[-1]}$ the deleted-vertex principal block, positivity gives $N_{[-1]}(s)\succeq sI$ for $s>0$, and the Schur inverse yields
$$
\left|\frac{Z_{1j}(s)}{Z_{11}(s)}\right|
\le \frac{K(s)}{s}\qquad(j\ne1).
\tag{61.14}
$$
If $B_0$ bounds the finitely many compensator derivatives in the chosen neighbourhood, then for one fixed design
$$
\frac{Z'_{11}(s)}{Z_{11}(s)^2}
\le -1+\frac{(r+1)B_0K(s)^2}{s^2}
\le-\frac12
$$
for all sufficiently large $s$. Shrinking the parameter neighbourhood gives a uniform $\eta>0$ with
$-Z'_{11}(s)/Z_{11}(s)^2\ge\eta$ for all $s\ge0$. Integration gives the
admittance gap $Z_B(s)^{-1}-Z_A(s)^{-1}\ge\eta x$ simultaneously on
the half-line, which implies (61.5). The compact uniform first variation gives (61.6).

**Corollary 61.2 (Fixed finite scalar-query risk).** Under the experiment that reveals the exact vector (61.1) and only the fixed finite scalar readings (61.2), the minimax error for identifying $G$, $\dim\ker L_1$, or $\mathcal I$ is exactly $1/2$. This remains true with private randomness, adaptive ordering within the prescribed finite list, repeated queries, or stopping.

*Proof.* Every allowed scalar reply is identical under $A$ and $B$. Coupling the private seeds makes the complete transcript identical. The two binary error probabilities therefore sum to at least one, and a fair guess attains the bound. The boundary observation is a different target: (61.5) separates it at every shift, but (61.6) shows that its gap vanishes linearly with the added ground.

### 61.3. Scope and source

This is a `repo-derived` continuation from the supplied `heat-fixed-masses-owner-proof.txt`, using the determinant and analytic inversion framework of §60 and the grounded flux identity of §54. An independent Pro review confirmed the spectral calibration and the uniform derivative bound, including the resulting admittance gap. The finite-query statement concerns the fixed design chosen before the pair is constructed. Constants in (61.6), the admissible $\lambda$, and the neighbourhood in $x$ may depend on the rates, query locations, and selected high grounds. No positive lower bound for the boundary gap independent of the design or of $x$ is claimed. No Lean or kernel verification is asserted.

## 追加锚（本行以下为增补区）

## 62. Joint scaling: quadratic scalar gaps and a linear boundary gap

This append-only continuation of Theory `948c30a8d5a0ea207b06033143dfebb4dd1876e3` uses the analytic determinant, full trace identity, and calibration equations of §61 to refine their joint small-parameter behaviour.

**Theorem 62.1 (Calibrated second variation).** Fix the rates and finite scalar-query design of Theorem 61.1, and fix high base grounds $h_1,\ldots,h_n\in(d,d+1)$ for which (61.11) is invertible. Here $d=3/2$, $n=k+\ell$, and $r=m+n$. The jointly analytic calibrated branches can be chosen on the physical path
$$
\varepsilon=\lambda/r,\qquad x=\lambda>0.
\tag{62.1}
$$
For every sufficiently small $\lambda$, all vertex masses are exactly one, all labelled edge data agree within the pair, and (61.1)--(61.4) hold exactly: the entire initial simple scalar block is $\lambda,g_1,\ldots,g_m$, all remaining eigenvalues exceed $d$, the prescribed raw heat and resolvent samples agree, and the grounded flux indices differ by one. The common sample values are generated by the construction, not arbitrary prescribed targets.

Write $R_\lambda=T_B-T_A$, $q_\lambda=Q_B-Q_A$, and $\Delta Z_\lambda=Z_A(1)-Z_B(1)$. Then
$$
\begin{gathered}
\Delta Z_\lambda=c_Z\lambda+O(\lambda^2),\qquad
c_Z=\frac1{2(1+\coth1)}=\frac{1-e^{-2}}4>0,\\
\|R_\lambda\|_{\infty,(0,\infty)}\asymp\lambda^2,
\qquad \|q_\lambda\|_{\infty,(0,\infty)}\asymp\lambda^2,\\
|q_\lambda(t)|\le C\lambda^2\min(t,1)e^{-dt}\qquad(t>0).
\end{gathered}
\tag{62.2}
$$
Both sides of each $\asymp$ have positive constants independent of small $\lambda$, for this fixed design.

*Proof.* Retain $H,K,P=s+H$ from §61, and call the actual leaf grounds $a_j$. Its implicit equations are jointly analytic at $(\lambda,\varepsilon,x)=(0,0,0)$: the spectral block is invertible there, as is the high-ground block (61.11), and the heat rows have the analytic inversion supplied in §61. This origin is an analytic reference only. At positive $\varepsilon$ the intervals and all their Dirichlet towers are retained by (61.8).

Put $p=P(-\lambda)$, $H_\lambda=H(-\lambda)$, and $K_\lambda=K(-\lambda)$. Schur elimination of (61.7) at the common root $-\lambda$ gives, exactly,
$$
b_i=\frac{K_\lambda^2}{p+x_i}-p-r\varepsilon H_\lambda
 +\varepsilon^2K_\lambda^2\sum_{j=1}^r
 (a_j^i-\lambda+\varepsilon H_\lambda)^{-1},
\quad x_A=0,\quad x_B=x.
\tag{62.3}
$$
At each low root $-g_j$, eliminating the other coordinates gives $a_j^i=g_j-\varepsilon H(-g_j)+\varepsilon^2$ times an analytic function. Since $B=A$ at $x=0$, its difference between candidates is $O(\varepsilon^2x)$. At the joint origin the root-preserving derivative is $b_{B,x}=-1$, with zero low-leaf derivatives. The central scalar trace derivative vanishes by interchange of the two ungrounded endpoints; invertibility of (61.11) forces the high-leaf derivatives to vanish too. Keep $a_{m+j}^A=h_j$. Consequently, on (62.1),
$$
\begin{gathered}
b_A=2\lambda+O(\lambda^2),\qquad b_B=\lambda+O(\lambda^2),\\
a_j^A=g_j-(\lambda/r)H(-g_j)+O(\lambda^2),\quad
a_j^B-a_j^A=O(\lambda^3)\quad(j\le m),\\
a_{m+j}^B=h_j+\tau_j\lambda^2+O(\lambda^3)\quad(j\le n),\qquad
b_B-b_A=-\lambda-2\lambda^2+O(\lambda^3).
\end{gathered}
\tag{62.4}
$$
For the last equality use $p=1-4\lambda/3+O(\lambda^2)$ and $K_\lambda^2=1+\lambda/3+O(\lambda^2)$ in (62.3). All required grounds are therefore positive. The simple-root separation argument of §61 applies jointly near the origin, giving exactly the stated initial spectrum and gap.

Here is the second variation explicitly. Set $d_0=P^2-K^2=s(s+2H+1)$. After eliminating leaves, $A$'s second central diagonal is $P+(2+H)\lambda+O(\lambda^2)$. By (62.4), the difference of the two central determinants is
$\lambda^2(1+H-2P)+O(\lambda^3)=\lambda^2(1-2s-H)+O(\lambda^3)$.
The leaf-product contribution then yields
$$
\log\frac{D_B(s)}{D_A(s)}
=\lambda^2\left[W(s)+\sum_{j=1}^n\frac{\tau_j}{s+h_j}\right]+O(\lambda^3),
\qquad W(s)=\frac{1-2s-H(s)}{s(s+2H(s)+1)}.
\tag{62.5}
$$
The common low-root factors are cancelled when taking this ratio; $W(0)=-7/9$ is removable. Thus the displayed coefficient is one half of the second $\lambda$ derivative of the log ratio, and its first derivative is zero.

Let $w=W'$, $v=\mathcal L^{-1}w$, and let $J$ be (61.11), with columns indexed by these $h_j$. Exact calibration determines the coefficients uniquely:
$$
\begin{aligned}
J\tau&=-\bigl(v(t_1),\ldots,v(t_k),w(s_1),\ldots,w(s_\ell)\bigr)^{\mathsf T},\\
R_2(s)&=w(s)-\sum_j\frac{\tau_j}{(s+h_j)^2},\qquad
q_2(t)=v(t)-t\sum_j\tau_j e^{-h_jt}.
\end{aligned}
\tag{62.6}
$$
In particular these limit functions vanish at their respective calibrated probes.

For completeness, this is a uniform full-trace variation, rather than only a pointwise determinant expansion. Cancel $(s+\lambda)\prod_{j\le m}(s+g_j)$ in both determinants. The remaining factors are nonzero on $\operatorname{Re}s\ge-d$ near the analytic origin. On compact subsets their logarithmic derivatives are normally analytic in $\lambda$. At infinity the identical masses and incident edge coefficients cancel the $s^{-1}$ and $s^{-3/2}$ differences in (61.8), uniformly with parameter derivatives. The scalar first variation at the joint origin is zero, as proved above. Taylor's formula on compact sets and this uniform large-$s$ expansion therefore give
$$
\begin{aligned}
R_\lambda(s)&=\lambda^2R_2(s)
 +O\!\left(\lambda^3(1+|s|)^{-2}\right)
 &&(\operatorname{Re}s\ge-d),\\
q_\lambda(t)&=\lambda^2q_2(t)
 +O\!\left(\lambda^3\min(t,1)e^{-dt}\right)
 &&(t>0).
\end{aligned}
\tag{62.7}
$$
Indeed absolute Bromwich inversion on $\operatorname{Re}s=1/t$ bounds the remainder by $O(\lambda^3t)$ for $t\le1$; shifting to $\operatorname{Re}s=-d$ bounds it by $O(\lambda^3e^{-dt})$ for $t\ge1$. The same estimates apply to the limit functions.

Neither limit function is zero. Uniformly at large $s$ in this half-plane, $H(s)=\sqrt{s}$ up to exponential errors, whence
$$
\begin{aligned}
W(s)&=-2s^{-1}+3s^{-3/2}+O(s^{-2}),\\
R_2(s)&=(2-\textstyle\sum_j\tau_j)s^{-2}
 -\tfrac92s^{-5/2}+O(s^{-3}),\\
q_2(t)&=(2-\textstyle\sum_j\tau_j)t
 -\frac6{\sqrt\pi}t^{3/2}+O(t^2)\qquad(t\downarrow0).
\end{aligned}
\tag{62.8}
$$
The last line follows by the same inversion, using $\Gamma(5/2)=3\sqrt\pi/4$. Finite rational corrections in (62.6) have only integer powers at infinity, so cannot cancel the coefficient $-9/2$. For the actual pair, each current diagonal is $s+A_v\sqrt{s}+\gamma_v$ up to exponential errors. Expanding its logarithmic derivative gives the $s^{-5/2}$ difference coefficient $3C_\lambda/2$, where, writing $\Delta\gamma_v=\gamma_v^B-\gamma_v^A$,
$$
C_\lambda=\Delta\gamma_1+(1+\lambda)\Delta\gamma_2
 +(\lambda/r)\sum_{\mathrm{leaves}}\Delta\gamma_v
=-3\lambda^2+O(\lambda^3).
$$
Here the weights are the incident conductivity sums; the $s^{-3/2}$ difference is exactly zero. Thus $R_2$ is nonzero on the positive axis and $q_2$ is nonzero for some positive time. Evaluating (62.7) at one fixed nonzero point for each gives the lower bounds in (62.2); its uniform estimates give the upper bounds.

Finally $Z(1)$ is analytic at the joint origin. Formula (61.13), there with $\kappa=1$, gives
$$
\left.\partial_x Z(1)\right|_{(0,0,0)}
=-\frac1{2(1+H(1))}=-c_Z.
\tag{62.9}
$$
Since $B=A$ when $x=0$, Taylor expansion along (62.1) proves the boundary formula in (62.2). All masses being one, this is the physical unit-current temperature without any mass renormalization. $\square$

**Corollary 62.2 (Ratios and bounded-noise lower bounds).** Set
$\delta_\lambda=\max\{\|R_\lambda\|_\infty,\|q_\lambda\|_\infty\}$.
For the fixed design,
$$
\frac{\Delta Z_\lambda}{\|R_\lambda\|_\infty}
\asymp\frac{\Delta Z_\lambda}{\|q_\lambda\|_\infty}
\asymp\lambda^{-1},\qquad
\Delta Z_\lambda\asymp\sqrt{\delta_\lambda}.
\tag{62.10}
$$
In particular neither scalar sup gap gives a uniform Lipschitz bound for the boundary gap on this family.

In the exact finite-query experiment of Corollary 61.2, with the common edge data, masses, and initial roots also revealed, the binary minimax expected absolute loss for estimating $Z(1)$ is exactly $\Delta Z_\lambda/2$; the index-identification error remains exactly $1/2$.

Even if both entire scalar tables are available, allow adversarial absolute error at most $\eta$ in each table's sup norm. Whenever $\delta_\lambda\le2\eta$, their midpoint tables are admissible under both candidates, with zero error at every calibrated probe. They give identical transcripts for arbitrary table queries, including adaptive queries and stopping. The triangle inequality gives boundary expected absolute loss at least $\Delta Z_\lambda/2$ for one candidate, and binary index error at least $1/2$; midpoint estimation and fair guessing attain these bounds for this known pair. If $\delta_\lambda\le C_*\lambda^2$, choosing $\lambda=\sqrt{2\eta/C_*}$ proves, for all sufficiently small $\eta$,
$$
\text{minimax boundary expected absolute loss}\ \ge c_*\sqrt\eta
\tag{62.11}
$$
over any parameter class containing these pairs, with a fixed $c_*>0$ depending on the design. Expectation here is over the estimator's private randomness; the errors are bounded adversarial functions, not independent samples from an unspecified noise law.

### 62.3. Scope and source

All constants except the explicit $c_Z$ and fractional coefficients may depend on the fixed rates, finite query locations, chosen high grounds, and calibration matrix $J$; they are uniform only in sufficiently small $\lambda$ (and $\eta$ in (62.11)). Exact ambiguity concerns the prescribed finite scalar list; the full-table consequence uses the stated bounded-error experiment. No distributional statistical lower bound follows without an observation law. The family approaches zero connector conductivity/density and zero central grounds as $\lambda\downarrow0$, so this is not a uniform claim on a class bounded away from those strata. Ordinary cycle rank is zero in both trees; the differing invariant is the actual grounded flux index. This is a `repo-derived` refinement of §61 from §§5--10 of `fixed-mass-petz-wu-20261209/heat/runner/6282ed695166211f314cce64/attempt-1/proof.txt`, not an external priority claim or a Lean/kernel-verified result.

## 追加锚（本行以下为增补区）

## 63. Physical heat recovery on a fixed metric graph with finite Robin grounds

This continuation uses Theory pin `a7b3339f93a21346679b419a6676164d15fba675`, particularly (52.1)–(52.3) and §§54, 60–62. It adds physical vertex impulse observations to the scalar-trace experiment of §61. On a fixed graph, all vertex self-responses at one positive age identify all Robin grounds; on the exact calibrated path of §61, one sufficiently early endpoint self-response suffices. Both statements have sharp deterministic inverse moduli for the actual impedance and a fractional inverse reading. The existing scalar-trace ambiguities and their quantifiers remain unchanged.

### 63.1. Fixed physical model and the current-to-temperature correspondence

Fix a finite connected labelled metric graph with $N$ vertices and positive edge lengths $\ell_e$, conductivities $c_e$, densities $\rho_e$, and dynamic vertex masses $m_v$. Loops retain both incidences. All these quantities, the graph and the named ports remain fixed. Only the finite Robin grounds $g\in[0,\infty)^N$ vary. Use exactly the Hilbert space and continuous-temperature form domain of (52.1):

$$
\begin{aligned}
\mathcal H&=\bigoplus_e L^2((0,\ell_e),\rho_e\,dx)\oplus\mathbb R^V,\\
\|u\|_{\mathcal H}^2&=\sum_e\int_0^{\ell_e}\rho_e|u_e|^2\,dx+\sum_vm_v|u_v|^2,\\
q_g[u]&=\sum_e\int_0^{\ell_e}c_e|u_e'|^2\,dx+\sum_vg_v|u_v|^2.
\end{aligned}
\tag{63.1}
$$

The form domain consists of edgewise $H^1$ functions whose endpoint traces agree with their incident vertex coordinates. Let $A_g$ be its nonnegative self-adjoint generator. Write $b_v$ for the vector with vertex coordinate $1/m_v$ at $v$ and zero elsewhere, including on every edge, and let $B:\mathbb R^N\to\mathcal H$ have columns $b_v$. Thus $\langle b_v,u\rangle=u_v$, $\|b_v\|^2=1/m_v$, and

$$
A_g=A_0+B\operatorname{diag}(g)B^*,\qquad
K_g(t)=B^*e^{-tA_g}B,\qquad K_g(0)=\operatorname{diag}(m_v^{-1}).
\tag{63.2}
$$

Here $K_g(t;v,w)$ is the temperature at $v$ after a unit physical current impulse at $w$. These are unrenormalized physical units. Positive dynamic masses make $B$ bounded and injective; no distributional port on an edge-only $L^2$ space is being assumed. The ground term is a bounded finite-rank perturbation, so the form and operator domains are independent of $g$.

**Lemma 63.1 (Actual boundary impedance).** For $s>0$, the physical current-to-temperature matrix is

$$
\begin{aligned}
Z_g(s)&=B^*(A_g+s)^{-1}B
       =\int_0^\infty e^{-st}K_g(t)\,dt=N_g(s)^{-1},\\
N_g(s)&=s\operatorname{diag}(m)+\operatorname{diag}(g)
                  +\sum_eJ_e^*D_e(s)J_e,\\
D_e(s)&=c_ek_e
 \begin{pmatrix}\coth(k_e\ell_e)&-\operatorname{csch}(k_e\ell_e)\\
 -\operatorname{csch}(k_e\ell_e)&\coth(k_e\ell_e)\end{pmatrix},
 \qquad k_e=\sqrt{s\rho_e/c_e}.
\end{aligned}
\tag{63.3}
$$

Here $J_e$ takes the two endpoint temperatures, including both endpoints of a loop. At $s=0$, $D_e(0)=(c_e/\ell_e)\left(\begin{smallmatrix}1&-1\\-1&1\end{smallmatrix}\right)$; the formula for $Z_g(0)$ holds when $A_g$ has a positive spectral gap.

*Proof.* A unit current vector $f$ couples to the temperature as $\langle Bf,u\rangle$. Solve $-c_eu_e''+s\rho_eu_e=0$ with prescribed endpoint temperatures. Its two conormal currents are precisely $D_e(s)$ times those temperatures. Testing the weak resolvent equation with arbitrary vertex values therefore gives $N_g(s)\theta=f$, including the terms $sm_v\theta_v+g_v\theta_v$. This proves the physical normalization and the inverse in (63.3). The spectral theorem gives the Laplace identity, also at zero when there is a gap. $\square$

The edge matrix $D_e$ is a Dirichlet-to-Neumann matrix. The full $N_g$ also includes dynamic masses and grounds. At a subset $P$ of current ports, the measured impedance is $(N_g^{-1})_{PP}$; its inverse is the Schur complement over the hidden vertices. None of these frequency matrices is the impulse heat matrix $K_g(t)$. In particular, this argument never replaces the distributed-edge heat by $e^{-tN_g(0)}$, and finitely many heat values do not supply a full Dirichlet-to-Neumann function.

### 63.2. The actual heat derivative, strict Schur positivity, and global recovery

**Theorem 63.2 (One-age diagonal recovery and minimal scalar count).** For every fixed graph (63.1) and every $t>0$, the $N$ real readings

$$
d_t(g)=\bigl(K_g(t;v,v)\bigr)_{v\in V}
\tag{63.4}
$$

identify every finite nonnegative ground vector $g$. On any compact ground box $C=\prod_v[\underline g_v,\overline g_v]\subset[0,\infty)^N$, put

$$
\kappa_C(t)=\min_{g\in C}\lambda_{\min}(K_g(t))>0,
\qquad c_C=t\kappa_C(t)^2.
\tag{63.5}
$$

Then the following global compact stability bound holds:

$$
\|g-h\|_2\le c_C^{-1}\|d_t(g)-d_t(h)\|_2\qquad(g,h\in C).
\tag{63.6}
$$

No continuous real observation map with fewer than $N$ scalar coordinates can identify the unrestricted grounds on a nonempty open subset of $(0,\infty)^N$. Thus the scalar count in (63.4) is minimal for that parameter-identification task.

*Proof.* For a real direction $h$, let $V_h=B\operatorname{diag}(h)B^*$. Bounded-perturbation differentiation gives the actual semigroup identity

$$
D_he^{-tA_g}=-\int_0^t e^{-(t-u)A_g}V_he^{-uA_g}\,du.
\tag{63.7}
$$

For example, differentiate $e^{-(t-u)A_{g+\eta h}}e^{-uA_g}$ in $u$ on the common operator domain, integrate, extend by density, and divide the resulting difference identity by $\eta$. Bounded perturbation convergence gives (63.7). Iteration gives a norm-convergent Dyson expansion, bounded termwise by $t^j\|V_h\|^j/j!$ about a nonnegative generator, and hence the parameter smoothness used below. At boundary grounds these derivatives can be read in the bounded-perturbation extension to a neighbourhood.

Real symmetry of $K_g$ now yields

$$
\begin{aligned}
\partial_{g_w}K_g(t;v,v)
 &=-\int_0^tK_g(t-u;v,w)K_g(u;w,v)\,du,\\
\mathsf G_t(g)_{vw}
 &:=\int_0^tK_g(t-u;v,w)K_g(u;v,w)\,du,\\
Dd_t(g)&=-\mathsf G_t(g).
\end{aligned}
\tag{63.8}
$$

The sign and positivity needed here concern this integral, not a finite-network approximation. For $z\ne0$,

$$
z^*K_g(t)z=\|e^{-tA_g/2}Bz\|^2>0.
\tag{63.9}
$$

Indeed $B$ is injective and the exponential has zero kernel by spectral calculus. Also $K_g(u)\succeq K_g(t)$ for $0\le u\le t$. If $C\succeq\alpha I$ and $D\succeq\beta I$ are positive definite matrices, the Schur product theorem gives

$$
C\circ D\succeq\alpha\operatorname{diag}(D)\succeq\alpha\beta I.
\tag{63.10}
$$

The theorem follows directly by taking tensor products of Gram vectors; no entrywise sign assumption is needed. Applying (63.10) to $K_g(t-u)$ and $K_g(u)$ proves

$$
\mathsf G_t(g)\succeq t\lambda_{\min}(K_g(t))^2I\succ0.
\tag{63.11}
$$

There is also a scalar potential for this Jacobian. The whole-space heat trace $Q_t(g)=\operatorname{Tr}e^{-tA_g}$ is finite: restricting the form to zero vertex values has codimension at most $N$ and leaves disjoint Dirichlet intervals, whose eigenvalues grow quadratically. Min–max gives the same growth after a finite shift of the counting function. In the trace differentiation, the perturbation in (63.7) is finite rank, giving uniformly bounded trace norms on the time simplex. Cyclicity therefore gives

$$
\partial_{g_v}Q_t(g)=-tK_g(t;v,v),\qquad
\nabla^2Q_t(g)=t\mathsf G_t(g)\succ0.
\tag{63.12}
$$

This whole-space scalar trace is an auxiliary potential; its value is not an additional measured input.

For $v=g-h\ne0$, integrate (63.8) along the ground segment:

$$
-v\cdot(d_t(g)-d_t(h))
 =\int_0^1v^*\mathsf G_t(h+av)v\,da>0.
\tag{63.13}
$$

This proves global injectivity throughout the nonnegative orthant, including ungrounded points. Duhamel continuity and compactness make (63.5) positive. Equations (63.11)–(63.13), followed by Cauchy–Schwarz, prove (63.6).

Finally, an injective continuous map from an open $U\subset\mathbb R^N$ into $\mathbb R^p$, $p<N$, padded by $N-p$ zeros, would contradict invariance of domain: its image in $\mathbb R^N$ would be open and contained in a proper linear subspace. $\square$

Equality of the full all-vertex heat matrices at even one positive age implies equal diagonals, hence identical grounds, operators and boundary responses. The minimal count is a count of continuous real scalar coordinates, not a necessity of $N$ physical ports: cross responses or several ages can supply several coordinates per port. On a regular $d$-dimensional constrained chart the dimension argument gives only $d$. It alone says nothing about constancy of a specified scalar target on a partial-data fibre.

### 63.3. Physical impedance and the fractional inverse target

**Proposition 63.3 (Target derivatives in physical units).** Fix a named vertex $v_*$ and let

$$
q_s(g)=Z_g(s;v_*,v_*),\qquad
(a_s(g))_v:=\partial_{g_v}q_s(g)=-Z_g(s;v_*,v)^2.
\tag{63.14}
$$

This holds for every fixed $s>0$, and for $s=0$ on a gap-positive set. For any fixed known load $b\in\mathcal H$, define, where $A_g\succeq\alpha I$ with $\alpha>0$,

$$
\begin{aligned}
q_{\mathrm{frac}}(g)&=\langle b,A_g^{-1/2}b\rangle
 =\frac1\pi\int_0^\infty s^{-1/2}\langle b,(A_g+s)^{-1}b\rangle\,ds,\\
(a_{\mathrm{frac}}(g))_v&=-\frac1\pi\int_0^\infty
 s^{-1/2}|\langle b_v,(A_g+s)^{-1}b\rangle|^2\,ds,\\
\|a_{\mathrm{frac}}(g)\|_2&\le\frac{\|B\|^2\|b\|^2}{2\alpha^{3/2}}.
\end{aligned}
\tag{63.15}
$$

For the physical endpoint load $b=b_{v_*}$ the squared integrand is $Z_g(s;v_*,v)^2$.

*Proof.* Differentiate the resolvent using (63.2), equivalently the inverse $N_g(s)^{-1}$, to obtain (63.14). The spectral theorem gives the fractional integral. Differentiation under it is dominated by a constant times $s^{-1/2}(s+\alpha)^{-2}$, whose integral is $\pi/(2\alpha^{3/2})$. For the vector bound, the Euclidean norm of the vector of squared moduli is at most the sum of those squared moduli, which is bounded by $\|B\|^2\|b\|^2/(s+\alpha)^2$. This proves (63.15). $\square$

These gradients are continuous and bounded on the stated compact sets. Together with (63.6) and a mean-value bound they give a Lipschitz target inverse on an enclosing gap-positive box. For compact constrained sets without such a box, the local chart argument below applies. The gap condition is required for the DC and fractional targets, not for Theorem 63.2. All interval modes remain in (63.15).

### 63.4. Exact deterministic minimax modulus and its sharp local coefficient

**Theorem 63.4 (Exact finite-data minimax identity).** Let $S$ be a compact parameter set, $F:S\to\mathbb R^p$ continuous, and $q:S\to\mathbb R$ continuous. Observe $y=F(\theta)+e$ with $\|e\|_2\le\delta$. With expected absolute loss if private randomization is allowed, define

$$
\begin{aligned}
\omega_{F,q}(\epsilon)&=\max_{\substack{\theta,\eta\in S\\
 \|F(\theta)-F(\eta)\|_2\le\epsilon}}|q(\theta)-q(\eta)|,\\
R_{F,q}(\delta)&=\inf_{\widehat q}\sup_{\theta\in S,\ \|e\|_2\le\delta}
 \mathbb E|\widehat q(F(\theta)+e)-q(\theta)|
 =\tfrac12\omega_{F,q}(2\delta).
\end{aligned}
\tag{63.16}
$$

*Proof.* For feasible $y$, the compact set $S_y=\{\theta:\|F(\theta)-y\|_2\le\delta\}$ has target diameter at most $\omega_{F,q}(2\delta)$. Its extreme target values have a midpoint giving the upper bound. This estimator can be taken Borel: the sets expressing existence of a feasible parameter with target at least or at most a fixed level are closed projections from compact $S$, so the extrema are Borel on the closed feasible-data set. Define it arbitrarily elsewhere.

Compactness also supplies a pair attaining $\omega_{F,q}(2\delta)$. Its data midpoint is feasible for both parameters. At that identical reply, any possibly random estimate $T$ satisfies

$$
\mathbb E|T-q(\theta)|+\mathbb E|T-q(\eta)|
 \ge|q(\theta)-q(\eta)|.
$$

Its worst risk is at least half the gap, proving equality. The adversarial error vectors and parameters do not depend on the private seed. $\square$

**Theorem 63.5 (Sharp coefficient on the same constrained physical manifold).** Let $U$ be a compact $d$-dimensional rectangle with nonempty interior, and let $\Gamma$ be a $C^2$ injective chart on a neighbourhood of $U$, with full-rank differential and locally Lipschitz inverse. Suppose $\Gamma(U)$ lies in a compact nonnegative ground box. The chart may preserve specified initial eigenvalues and additional exact scalar-trace constraints. Let $q$ be (63.14) or (63.15), smooth near this chart; assume a positive spectral gap there for the DC or fractional target. For $F=d_t\circ\Gamma$, $t>0$ fixed, write

$$
T=D\Gamma(u),\quad \mathsf G=\mathsf G_t(\Gamma(u)),\quad
 a=\nabla_gq(\Gamma(u)),\quad k=T^*a.
$$

Then

$$
\begin{aligned}
L_U&=\max_{u\in U}\sqrt{k^*(T^*\mathsf G^2T)^{-1}k},\\
\omega_{F,q\circ\Gamma}(\epsilon)&=L_U\epsilon+o(\epsilon),\qquad
R_{F,q\circ\Gamma}(\delta)=L_U\delta+o(\delta).
\end{aligned}
\tag{63.17}
$$

The expression is intrinsic: at a point it is the maximum of $|a\cdot v|/\|\mathsf Gv\|_2$ over nonzero allowed tangent vectors. For an ambient box $C$ with nonempty interior and a smooth target near it, take $\Gamma$ to be the identity to obtain

$$
L_C=\max_{g\in C}\|\mathsf G_t(g)^{-1}\nabla q(g)\|_2.
\tag{63.18}
$$

The inverse exponent is exactly one when the displayed coefficient is positive. The exact identity (63.16) applies at every noise radius, independently of these small-noise expansions.

*Proof.* The data differential is $J=-\mathsf GT$ and has full column rank by (63.11). The maximal linear target change per unit linear data change is

$$
\sup_{z\ne0}\frac{|k^*z|}{\|Jz\|_2}
 =\sqrt{k^*(J^*J)^{-1}k}.
$$

Theorem 63.2 and compactness imply that data-close pairs have coordinate-close preimages. The locally Lipschitz inverse and finite compact covering make their coordinate distance $O(\epsilon)$. Uniform first-order expansions of $F$ and $q\circ\Gamma$ consequently give the upper bound $(L_U+o(1))\epsilon$ for the modulus. For the lower bound, choose an interior point whose displayed ratio is arbitrarily close to $L_U$; interior points approximate boundary maxima by continuity. Perturb in a maximizing coordinate direction and shorten the step by $1+o(1)$ if necessary to put its data distance below $\epsilon$. The target gap divided by $\epsilon$ approaches that ratio. First send $\epsilon$ to zero and then approximate the maximum. This proves (63.17); (63.16) transfers it to the risk. $\square$

For the fixed-$\lambda$, fixed-$\varepsilon$ family of §61, the $m+1$ simple-root equations have independent derivatives in the central ground $b$ and the $m$ low leaf grounds. At the zero-incidence analytic reference this is the nonzero central derivative times nonzero diagonal leaf derivatives; it persists at sufficiently small positive $\varepsilon$. Thus these grounds solve analytically in $x$ and the $n$ high grounds, giving a regular fixed-initial-spectrum manifold of dimension $n+1$. Formula (63.17) applies on each sufficiently small compact coordinate rectangle of this very manifold. Its sharp constant uses only allowed tangents; the ambient constant (63.18) is not automatically sharp after imposing spectral constraints.

### 63.5. One early physical self-response on the identical calibrated path

**Theorem 63.6 (Fixed masses, fixed poles, identical scalar traces, and one-port inversion).** Fix the rates and finite query design of Theorem 61.1: $m\ge1$, $0<g_1<\cdots<g_m<d:=3/2$, distinct positive scalar heat ages $t_1,\ldots,t_k$ and distinct positive scalar trace-resolvent shifts $s_1,\ldots,s_\ell$, where $n=k+\ell\ge1$ and $r=m+n$.

Choose sufficiently small $\lambda\in(0,g_1)$ and $\varepsilon>0$ as in §61 and then keep both fixed. The labelled graph is exactly one unit edge $12$ and $r$ unit edges $2v_j$. Every vertex mass is one; $c=\rho=1$ on $12$ and $c=\rho=\varepsilon$ on every leaf edge. The total heat capacity is the fixed number $r+3+r\varepsilon$. There is a sufficiently short compact interval $0\le x\le a$ of the analytic calibrated ground path

$$
\gamma(x)=(x,b(x),a_1(x),\ldots,a_r(x)),
\qquad \gamma_1'(x)=1,
\tag{63.19}
$$

with every other ground positive and finite. Throughout this interval the following are literal equalities:

$$
\begin{gathered}
\text{initial simple scalar spectrum }=\lambda,g_1,\ldots,g_m,
\qquad\text{all other scalar eigenvalues}>d,\\
\operatorname{Tr}e^{-t_iA_{\gamma(x)}}
 =\operatorname{Tr}e^{-t_iA_{\gamma(0)}}\quad(1\le i\le k),\\
\operatorname{Tr}(A_{\gamma(x)}+s_u)^{-1}
 =\operatorname{Tr}(A_{\gamma(0)}+s_u)^{-1}\quad(1\le u\le\ell).
\end{gathered}
\tag{63.20}
$$

In particular the prescribed low resolvent poles stay exactly at $-\lambda,-g_1,\ldots,-g_m$. The common trace values are generated by the construction; they are not arbitrary externally prescribed target values. No equality of the entire scalar heat curve or of the unprescribed spectrum is asserted.

There is $t_0>0$ such that for every $0<t\le t_0$ the single actual endpoint reading

$$
h_t(x)=K_{\gamma(x)}(t;1,1)
\tag{63.21}
$$

identifies $x$ on the entire interval, and

$$
-\tfrac32t\le h_t'(x)\le-\tfrac12t,\qquad
|x-y|\le\frac2t|h_t(x)-h_t(y)|.
\tag{63.22}
$$

For $q(x)=Z_{\gamma(x)}(s;1,1)$ at any fixed $s\ge0$, or $q(x)=\langle b_1,A_{\gamma(x)}^{-1/2}b_1\rangle$, define

$$
\omega_{t,q}(\epsilon)=\max_{\substack{x,y\in[0,a]\\
 |h_t(x)-h_t(y)|\le\epsilon}}|q(x)-q(y)|.
$$

In the one-scalar bounded-error experiment $y=h_t(x)+e$, $|e|\le\delta$, the exact and first-order minimax errors are

$$
R_{t,q}(\delta)=\tfrac12\omega_{t,q}(2\delta)
 =L_{t,q}\delta+o(\delta),\qquad
L_{t,q}=\max_{x\in[0,a]}\frac{|q'(x)|}{|h_t'(x)|}>0.
\tag{63.23}
$$

For the parameter $x$ itself the sharp coefficient is $\max_x|h_t'(x)|^{-1}$, lying between $2/(3t)$ and $2/t$. One scalar is minimal on this nonconstant one-dimensional path, for parameter recovery and for these nonconstant targets.

*Proof.* The exact physical vertex current matrix, with $H(s)=\sqrt{s}\coth\sqrt{s}$, $K(s)=\sqrt{s}\operatorname{csch}\sqrt{s}$ and $P(s)=s+H(s)$ as in §61, is

$$
N_{\gamma(x)}(s)=
\begin{pmatrix}
P+x&-K&0\\
-K&P+b+r\varepsilon H&-\varepsilon K\mathbf1^*\\
0&-\varepsilon K\mathbf1&\operatorname{diag}(s+a_j+\varepsilon H)
\end{pmatrix}.
\tag{63.24}
$$

At the analytic reference $\varepsilon=0$, $x=0$, put $p=P(-\lambda)>1/2$ and $b_*=K(-\lambda)^2/p-p>0$. The central root is exactly $\lambda$. Choose $n$ distinct high grounds $h_j\in(d,d+1)$ for which the mixed evaluation matrix with rows

$$
-t_i e^{-h_jt_i},\qquad -(s_u+h_j)^{-2}
\tag{63.25}
$$

is invertible. Such nodes exist on this interval: a vanishing linear combination of these analytic row functions has zero rational double-pole principal parts, followed by a zero combination of distinct exponentials. Hence its coefficients vanish and the evaluation vectors span $\mathbb R^n$.

The root-equation block in $b$ and the low grounds is invertible, with zero high-ground columns at this reference. The remaining high-ground block is (63.25). The analytic implicit-function construction of §61 therefore solves for $b$ and all leaf grounds as $x$ varies, preserving both the low roots and all original scalar readings exactly. Its continuum heat rows are those of §§60–61: the actual scalar resolvent trace is

$$
\operatorname{Tr}(A_g+s)^{-1}
 =(r+1)\frac{H(s)-1}{2s}+\partial_s\log\det N_g(s).
\tag{63.26}
$$

The normally convergent difference-resolvent inversion there supplies the analytic heat-trace extension; its large-$s$ difference is $O(|s|^{-3/2})$ on a positive vertical line. All interval Dirichlet towers are retained by (63.26). Zero incidence is only the analytic reference for that construction, never a physical candidate. At the fixed positive $\varepsilon$ the original graph, masses and all edge coefficients remain unchanged. Restricting $a$ preserves positivity, the simple roots, the remaining spectral gap, and bounded compensator derivatives. This proves (63.19)–(63.20).

We also need that the named targets are nonconstant on this same path. At the reference, root preservation gives

$$
b'(0)=-\kappa,\qquad
\kappa=\frac{K(-\lambda)^2}{p^2}=1+\frac{b_*}{p}
 <1+2b_*<(1+b_*)^2.
$$

The leaves are decoupled from port $1$ there, so (63.14) gives

$$
\left.\frac{d}{dx}Z_{\gamma(x)}(s;1,1)\right|_{x=0,\varepsilon=0}
=-Z_{11}(s)^2\left[1-\kappa\frac{K(s)^2}{(P(s)+b_*)^2}\right]<0
\qquad(s\ge0).
\tag{63.27}
$$

Here $H(s)\ge1$, $K(s)\le1$ and $P(s)\ge1$. The sign persists on compact shift intervals after choosing $\varepsilon$ and $a$ small. For large $s$, let $D(s)$ be the deleted-port principal block of (63.24). Positivity of each edge conormal matrix gives $D(s)\succeq sI$. The block inverse consequently gives $|Z_{1v}/Z_{11}|\le K(s)/s$ for $v\ne1$. If $B_0$ bounds the absolute compensator derivatives, then

$$
\frac{q_s'(x)}{Z_{11}(s)^2}
 \le-1+(r+1)B_0\frac{K(s)^2}{s^2}\le-\tfrac12
\tag{63.28}
$$

for all sufficiently large $s$, uniformly on the shortened path. Combined with compact-shift continuity this proves $q_s'(x)<0$ for every $s\ge0$ on that fixed path. Integrating these derivatives in (63.15), justified by the fixed gap $\lambda$, gives $q_{\mathrm{frac}}'(x)<0$ for $b=b_1$ as well.

Finally, strong semigroup continuity on the finite-dimensional range of $B$, together with the unit masses, gives

$$
K_{\gamma(x)}(u)\longrightarrow I_N\qquad(u\downarrow0)
\tag{63.29}
$$

uniformly in $x$. To see the uniformity, take a finite covering of the compact ground path and use the bounded-perturbation estimate $\|e^{-uA_g}-e^{-uA_h}\|\le u\|V_g-V_h\|$ for nonnegative generators. Substituting $u=\beta t$, $0\le\beta\le1$, in (63.8) therefore gives

$$
\mathsf G_t(\gamma(x))/t\longrightarrow I_N,\qquad
h_t'(x)=-e_1^*\mathsf G_t(\gamma(x))\gamma'(x)=-t+o(t),
\tag{63.30}
$$

uniformly on $[0,a]$. This proves (63.22). Theorem 63.4 gives the exact risk in (63.23). Since $h_t$ is a $C^1$ diffeomorphism onto its image, the derivative of $q\circ h_t^{-1}$ is $q'/h_t'$. The mean-value upper bound and interior perturbations approaching its maximal absolute derivative give the same sharp coefficient in both directions. Strict negativity of the target derivatives makes it positive. With no reading, a nonconstant target on this compact interval has a fixed positive error floor; one reading has error tending to zero. $\square$

The old scalar trace table can still be revealed, but is constant on this path and does not change its modulus. The early age is chosen after the fixed path has been specified. The theorem does not assert monotonicity of an arbitrary-age one-port reading on the unrestricted ground manifold. Nor is its constant uniform as $\lambda$ or $\varepsilon$ tend to zero: in particular it does not turn the degenerating family of §62 into a uniformly stable experiment.

### 63.6. Discontinuous ground counts and the all-time endpoint boundary

**Corollary 63.7 (Count obstruction and a ground-gap remedy).** On the path of Theorem 63.6, $x=0$ has $G=r+1$ positive grounds and $x>0$ has $G=r+2$. With the actual finite-ground flux complex of §54,

$$
\begin{array}{c|cc}
 &x=0&x>0\\ \hline
\dim\ker L_1&r&r+1\\
\mathcal I=V-E-G&-r&-(r+1)
\end{array}
\tag{63.31}
$$

The ordinary cycle rank is zero throughout. For every positive bounded-noise radius, binary classification of these two ground-presence strata has minimax error exactly $1/2$ from any fixed finite vector of continuous heat entries, even if the common roots and original scalar trace table are supplied exactly. This includes the one-port reading above and finitely many full all-vertex heat matrices.

Conversely, in a compact box $C$ where each ground is either zero or at least $\eta>0$, different count strata have $d_t$-data distance at least $c_C\eta$. Noise radius $\delta<c_C\eta/2$ therefore permits exact count decoding.

*Proof.* Here $V=r+2$, $E=r+1$ and $G>0$, so (54.2) gives (63.31). For a fixed finite continuous heat vector $F$, continuity permits $x>0$ with $\|F(\gamma(x))-F(\gamma(0))\|_2\le2\delta$. The midpoint is admissible under both inputs, while their labels differ. Their two randomized error probabilities sum to at least one. A fair guess between these two labels attains $1/2$ on this path. For the converse, ground vectors in different count strata differ in at least one coordinate by $\eta$, and (63.6) separates their data by $c_C\eta$. The radius-$\delta$ feasible sets cannot overlap. $\square$

This obstruction concerns a discontinuous count at zero. It is compatible with exact noiseless recovery of all grounds and with a vanishing error for the continuous impedance and fractional inverse targets. It is stated for a fixed finite observation vector and its specified norm; it is not an unstated theorem about every randomized causal heat-query policy.

**Proposition 63.8 (No all-time endpoint alias changing the added ground).** On the fixed-edge star of Theorem 63.6, even allowing other nonnegative grounds to vary, the complete physical heat curve at port $1$ determines its own ground:

$$
\begin{aligned}
Z_g(s;1,1)^{-1}&=s+H(s)+g_1-K(s)^2(D(s)^{-1})_{22},\\
g_1&=\lim_{s\to\infty}\bigl[Z_g(s;1,1)^{-1}-s-H(s)\bigr].
\end{aligned}
\tag{63.32}
$$

*Proof.* Schur complementation of (63.24) gives the first identity. Since $D(s)\succeq sI$, its last term has absolute value at most $K(s)^2/s\to0$. Equality of endpoint heat curves for all positive ages gives equality of their Laplace transforms, hence equality of $g_1$. Equality on any open positive-age interval also suffices, since bounded-port semigroup pairings are analytic there. $\square$

This is an exact all-time uniqueness boundary, not a stable recovery algorithm for the high-frequency limit from finitely many noisy samples.

### 63.7. Sources, attributions, and the unresolved partial-port question

The ordinary mathematical source is `coherent-flags-continuum-heat-20261209/heat/runner/6b184d327f0878b6aec850a7/attempt-1/proof.txt` (9 December 2026). This is a `repo-derived` continuation: the fixed physical form and trace identity come from §52, the flux index from §54, and the exact fixed-mass, fixed-low-spectrum, finite-trace path from §§60–61. The new delivery is the actual diagonal-heat differential, its global recovery and compact inverse, and the exact deterministic target moduli, including the one-port result on that unchanged path. The Schur product theorem, invariance of domain, bounded perturbation calculus and trace-convexity mechanism are standard tools; no external priority claim for those tools is made.

The fractional target is the infinite-dimensional physical counterpart of the reading in [§65 of the heat-inversion continuation](ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION_CONTINUATION_I.md#65-signed-heat-differences-with-sharp-directional-mode-counts). That section fixes collocated spectral mass $\|g\|^2=1$ in finite networks; this does not fix all physical masses and edge coefficients. Its finite-visible-mode coefficient is not asserted for the infinitely many interval modes here. Equations (63.15)–(63.23) instead use the actual physical operator and the stated positive gap.

The finite-network realization ambiguity in [§6.2 of the original heat-inversion volume](ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION.md) and `D5/S3/Combinatorics/SpectralGraph/BoundaryHeatFullVisibilityObstruction.lean`, examined at main source pin `aab1c2a8a9fb3dd95bdeb6813c0f3f41bd5364bf`, is a different antecedent. Its unit-mass weighted $K_4$ pair has identical cyclic one-port heat but changes edge conductances. Its port-preserving orthogonal gauge therefore does not supply an alias on this fixed-edge, grounds-only manifold. The main `DysonPhillipsPerturbation.lean` module, adapted from Zayn Blore’s CsdLean4 bounded-perturbation source, supplies formal bounded-perturbation context; no compiled application to the present PDE is claimed. No checkout-identity or fresh build claim is inferred from reading pinned source objects.

Primary-source context was checked in the following versions. [Post, *Spectral analysis of metric graphs and related spaces*, arXiv:0712.1507v2](https://arxiv.org/abs/0712.1507v2), especially §§3–4 and Theorem 4.3, treats edge-only metric-graph spaces and their index correspondence; the dynamic vertex masses and mixed finite grounds here require (63.1)–(63.3). [Ławniczak, Kurasov, Bauch, Białous, Yunko and Sirko, *Hearing Euler characteristic of graphs*, arXiv:2007.10654v1](https://arxiv.org/abs/2007.10654v1), concerns the edge-only standard Kirchhoff Laplacian and ordinary $V-E$, not the changing grounded flux index in (63.31). Its low-eigenenergy result is not used to invert this Robin heat experiment.

[Avdonin, Mikhaylov and Nurtazina, *On inverse dynamical and spectral problems for the wave and Schrödinger equations on finite trees. The leaf peeling method*, arXiv:2505.07466v1](https://arxiv.org/html/2505.07466v1), introduction and §2, distinguishes reduced Titchmarsh–Weyl data from a dynamical Dirichlet-to-Neumann response over an exact-controllability time interval. Those prescribed-value-to-derivative data are not finitely many current-to-temperature Robin heat impulses. No tree-reconstruction theorem is transferred without its observation and vertex hypotheses. Likewise the edge-only Kirchhoff lift in [*Passive metric-graph diffusion*, §1](PASSIVE_METRIC_GRAPH_DIFFUSION.md) supplies correspondence context, not the bounded dynamic-mass port assertion proved here.

The resolved alternative is a matching inverse modulus in the explicitly specified finite physical heat experiments. **Exact alias construction for an arbitrary prescribed fixed partial-port finite heat design, with a changed specified target on this same fixed-edge manifold, remains open here.** Neither the dimension count nor a variable-edge gauge settles it. Unknown-edge recovery, optimal physical-port placement and uniform constants across degenerating $\lambda,\varepsilon$ families are also outside these claims. The proofs are analytic; no numerical certification, new Lean/kernel verification, formal acceptance, or independent review of this new section is asserted.

## 追加锚（本行以下为增补区）

## 64. Exact finite-age one-port aliases on a common physical metric star

This continuation uses §63 at Theory pin
2a7dc0efbbdac101344b051f97e7da7bd1f851d3, especially the physical
normalization (63.1)–(63.3), heat derivative (63.8), and impedance
derivative (63.14). Section 63.7 left target-changing finite partial-port
aliases unresolved. Here the graph is constructed after the finite age
list and target shift are prescribed, and is then held fixed.

### 64.1. The actual physical alias

**Theorem 64.1 (Prescribed finite heat ages and prescribed impedance shift).**
Let $m\ge1$, let $t_1,\ldots,t_m>0$ be distinct prescribed ages, and
let $s\ge0$ be prescribed. There exist $\varepsilon,\nu,a>0$ and a
labelled metric star with center $0$ and $n=m+1$ leaves such that:
every edge has length one, conductivity $\varepsilon$, and density
$\nu$; every dynamic vertex mass is one; and the center ground is $a$.
There are an open interval $I$ and a nonconstant real analytic curve of
strictly positive finite leaf grounds $\gamma:I\to(0,\infty)^n$ for which

$$
\begin{aligned}
F(\gamma(\tau))
 &:=\bigl(K_{(a,\gamma(\tau))}(t_i;0,0)\bigr)_{i=1}^m=F_0,\\
q(\gamma(\tau))
 &:=Z_{(a,\gamma(\tau))}(s;0,0)=q_0+\tau .
\end{aligned}
\tag{64.1}
$$

These are the actual current-to-temperature heat impulses and
collocated impedance of (63.2)–(63.3), with all distributed-edge modes.
On a neighborhood of this curve, $DF$ on the $n$ leaf-ground coordinates
has rank exactly $m$, and $D(F,q)$ is invertible. All lengths,
conductivities, densities, masses, port labels, ages, and the shift are
common along the curve. In particular the total heat capacity is the
fixed number $n+1+n\nu$.

Choose any two distinct points of the curve and let their target
separation be $\Delta>0$. Every estimator of this impedance from the
specified heat vector has worst-case absolute error at least
$\Delta/2$, already at zero noise and hence at every nonnegative
bounded-noise radius. This also holds for randomized estimators with
expected absolute loss.

### 64.2. A finite-star joint-rank calculation

**Lemma 64.2 (Independent heat and impedance derivatives).**
For the prescribed ages and shift, a unit-mass finite star with
generator

$$
L_\varepsilon
 =\operatorname{diag}(a,b_1,\ldots,b_n)
       +\varepsilon L_{\mathrm{star}}
\tag{64.2}
$$

where $L_{\mathrm{star}}$ is the unweighted combinatorial star
Laplacian, has an invertible joint Jacobian of its $m$ center heat readings and
center impedance with respect to the $n=m+1$ leaf grounds, for suitable
positive $b_j$ and sufficiently small positive $\varepsilon$.

*Proof.* Fix any $a>0$. Write
$K^d_\varepsilon(t)=e^{-tL_\varepsilon}$ and
$Z^d_\varepsilon(r)=(rI+L_\varepsilon)^{-1}$. The bounded matrix
perturbation formula and the resolvent identity give

$$
\begin{aligned}
-\partial_{b_j}K^d_\varepsilon(t)_{00}
 &=\int_0^t K^d_\varepsilon(u)_{0j}
                K^d_\varepsilon(t-u)_{0j}\,du,\\
-\partial_{b_j}Z^d_\varepsilon(s)_{00}
 &=Z^d_\varepsilon(s)_{0j}^{\,2}.
\end{aligned}
\tag{64.3}
$$

The off-diagonal entry of $L_{\mathrm{star}}$ is $-1$. Thus, for fixed
positive grounds and $T=\max_i t_i$, the expansion as $\varepsilon\to0$ is

$$
\begin{aligned}
K^d_\varepsilon(t)_{0j}
 &=\varepsilon f_{a,b_j}(t)+O(\varepsilon^2)
                   &&(0\le t\le T),\\
f_{a,b}(t)&=\frac{e^{-at}-e^{-bt}}{b-a},\\
Z^d_\varepsilon(s)_{0j}
 &=\frac{\varepsilon}{(s+a)(s+b_j)}+O(\varepsilon^2).
\end{aligned}
\tag{64.4}
$$

The first remainder is uniform on $[0,T]$; at $b=a$ the quotient is
$te^{-at}$. The resolvent expansion also holds at $s=0$, since the
positive diagonal reference is invertible. Substitution in (64.3)
shows that the joint Jacobian divided entrywise by $-\varepsilon^2$
has columns converging to

$$
v(b)=
\begin{pmatrix}H_{t_1}(b)\\ \vdots\\ H_{t_m}(b)\\ T_s(b)\end{pmatrix},
\qquad
H_t(b)=\int_0^t f_{a,b}(u)f_{a,b}(t-u)\,du,\qquad
T_s(b)=\frac{1}{(s+a)^2(s+b)^2}.
\tag{64.5}
$$

The functions in this column are linearly independent on $(0,\infty)$.
Indeed $f_{a,b}(u)=\int_0^u e^{-a(u-v)}e^{-bv}\,dv$ is entire in
$b$, locally uniformly for $u\in[0,T]$, so each $H_t$ is entire.
A vanishing linear combination with $T_s$ extends holomorphically
to $\mathbb C\setminus\{-s\}$. Its double pole at $-s$, including
$-s=0$, forces the coefficient of $T_s$ to vanish.

For the remaining functions, direct integration gives

$$
H_t(b)=\frac{te^{-at}+te^{-bt}-2f_{a,b}(t)}{(b-a)^2}
\quad(b\ne a).
\tag{64.6}
$$

In particular, for $R\to+\infty$,

$$
H_t(-R)=
\frac{\bigl(t-\frac{2}{R+a}\bigr)e^{Rt}
      +\bigl(t+\frac{2}{R+a}\bigr)e^{-at}}{(R+a)^2}.
\tag{64.7}
$$

In a nonzero relation among the $H_{t_i}$, take its largest age $t_*$
with nonzero coefficient, evaluate at $b=-R$, and multiply by
$(R+a)^2e^{-Rt_*}$. Formula (64.7) leaves that nonzero coefficient
multiplied by $t_*>0$, a contradiction. Negative $b$ is used only for this
analytic independence argument; all selected physical grounds are
positive.

Consequently the vectors $v(b)$ for positive $b$ span $\mathbb R^n$:
otherwise a nonzero annihilating row would be a functional relation.
Choose positive $b_1,\ldots,b_n$ giving an invertible evaluation matrix
$E=(v(b_1),\ldots,v(b_n))$. They are necessarily distinct.
For these fixed nodes the joint Jacobian is
$-\varepsilon^2(E+O(\varepsilon))$; its determinant is
$(-\varepsilon^2)^n(\det E+O(\varepsilon))$.
Choose and fix a sufficiently small $\varepsilon>0$.
All remainder assertions here concern these fixed ages, nodes, and
shift; no uniform estimate over all designs is required. $\square$

### 64.3. Transfer of rank with strictly positive edge density

**Lemma 64.3 (Physical heat and derivative convergence, including age zero).**
Fix the positive grounds and $\varepsilon$ from Lemma 64.2. Replace
each finite branch by a unit interval of conductivity $\varepsilon$
and density $\nu>0$, keeping all vertex masses one. In the physical
space (63.1), let $A_{\nu,g}$ be the generator and $B_\nu$ its vertex
current map. Put
$K_{\nu,g}(t)=B_\nu^{\ast}e^{-tA_{\nu,g}}B_\nu$ and
$Z_{\nu,g}(r)=B_\nu^{\ast}(A_{\nu,g}+r)^{-1}B_\nu$.
At the selected ground vector, for every finite $T$,

$$
\begin{aligned}
\sup_{0\le t\le T}\|K_{\nu,g}(t)-K^d_\varepsilon(t)\|&\longrightarrow0,\\
\sup_{0\le t\le T}
\left|\partial_{b_j}K_{\nu,g}(t;0,0)
       -\partial_{b_j}K^d_\varepsilon(t)_{00}\right|
 &\longrightarrow0 \quad(1\le j\le n).
\end{aligned}
\tag{64.8}
$$

The impedance and its leaf-ground derivatives converge at every fixed
$r\ge0$, and at $r=0$ the impedance is exactly $L_\varepsilon^{-1}$
for every $\nu>0$.

*Proof.* For $r>0$, (63.3) assembles the exact vertex matrix

$$
\begin{aligned}
Z_{\nu,g}(r)&=[rI+\operatorname{diag}(g)+D_\nu(r)]^{-1},\\
D_{\nu,e}(r)&=\varepsilon k
\begin{pmatrix}\coth k&-\operatorname{csch}k\\
-\operatorname{csch}k&\coth k\end{pmatrix},
\qquad k=\sqrt{r\nu/\varepsilon}.
\end{aligned}
\tag{64.9}
$$

As $\nu\downarrow0$, $k\coth k=1+k^2/3+O(k^4)$ and
$k\operatorname{csch}k=1-k^2/6+O(k^4)$.
Thus each edge matrix tends to
$\varepsilon\left(\begin{smallmatrix}1&-1\\-1&1\end{smallmatrix}\right)$,
and $Z_{\nu,g}(r)\to(rI+L_\varepsilon)^{-1}$ for every $r>0$.
At $r=0$ the edge solutions are exactly linear, giving
$Z_{\nu,g}(0)=L_\varepsilon^{-1}$ once invertibility of $A_{\nu,g}$
is established.

Here is the needed positivity, without discarding edge mass.
Orient every branch from the center. For $u$ in the continuous form
domain,
$\int_0^1|u_e|^2\le2|u_0|^2+2\int_0^1|u_e'|^2$.
Writing $g_{\min}=\min_v g_v>0$, this yields

$$
\begin{aligned}
\|u\|_{\mathcal H_\nu}^2
 &\le(1+2n\nu)\sum_v|u_v|^2
                   +2\nu\sum_e\int_0^1|u_e'|^2,\\
A_{\nu,g}&\succeq\alpha_\nu I,\qquad
\alpha_\nu=\min\left\{\frac{g_{\min}}{1+2n\nu},
                         \frac{\varepsilon}{2\nu}\right\}>0.
\end{aligned}
\tag{64.10}
$$

The bound remains positive uniformly on a small positive ground
neighborhood for fixed $\nu$. In particular the DC operator inverse
exists and $Z_{\nu,g}(0;0,0)>0$.

To pass from compressed resolvents to heat, take real vertex inputs
$x$ and their positive scalar spectral measures
$\mu_{\nu,x}$ for $B_\nu x$. Unit masses give
$B_\nu^{\ast}B_\nu=I$ and
$\mu_{\nu,x}([0,\infty))=\|x\|^2$ for every $\nu$.
Let $\mu_{d,x}$ be the spectral measure of $x$ for $L_\varepsilon$.
Equation (64.9) gives convergence of their Stieltjes transforms at
every positive shift.

For completeness this implies tightness, rather than merely vague
convergence. On the compactification $[0,\infty]$, any sequence
$\nu\downarrow0$ has a weakly convergent subsequence of these
constant-mass measures. The tests $(\lambda+r)^{-1}$, assigned zero
at infinity, identify the finite part of its limit with $\mu_{d,x}$.
Indeed products at distinct shifts are linear combinations of
resolvents; repeated shifts follow by uniform limits. The uniform
closure of their linear span is therefore an algebra, separates finite points, and
vanishes nowhere on $[0,\infty)$. The locally compact
Stone–Weierstrass theorem makes it all of $C_0([0,\infty))$.
The limiting finite measure already has total mass $\|x\|^2$,
so the compactified limit has no mass at infinity. This proves
weak convergence and tightness of the original family as $\nu\to0$.

On a compact spectral interval the functions
$\lambda\mapsto e^{-t\lambda}$, $0\le t\le T$, form a norm-compact
family. A finite uniform net there, and the uniformly small tight
tails, give

$$
\sup_{0\le t\le T}
\left|\int e^{-t\lambda}\,d\mu_{\nu,x}
       -\int e^{-t\lambda}\,d\mu_{d,x}\right|\longrightarrow0.
\tag{64.11}
$$

This argument includes $t=0$; it uses constant total mass to exclude
an initial boundary layer. Real polarization, for finitely many
coordinate sums and differences, gives the first line of (64.8).
The Hilbert spaces may vary with $\nu$; the argument compares only
their physical vertex compressions and scalar spectral measures.

For each positive $\nu$, the bounded ground perturbation identity
(63.8) is exact:

$$
-\partial_{b_j}K_{\nu,g}(t;0,0)
 =\int_0^t K_{\nu,g}(u;0,j)K_{\nu,g}(t-u;0,j)\,du.
\tag{64.12}
$$

All compressed heat matrices have norm at most one. If $\eta_\nu$
is the maximum entrywise heat error on $[0,T]$, the difference of
the two integrals in (64.12) and (64.3) is bounded by
$2T\eta_\nu\to0$, uniformly in $0\le t\le T$. This proves the
second line of (64.8), at every prescribed age and including zero.
By (63.14) the impedance derivative is
$-\partial_{b_j}Z_{\nu,g}(r;0,0)=Z_{\nu,g}(r;0,j)^2$.
Equation (64.9) proves convergence for $r>0$; the DC equality and
(64.10) prove it for $r=0$. All interval eigenmodes are retained in
these identities. $\square$

### 64.4. Exact analytic fiber on one positive-density graph

*Proof of Theorem 64.1.* First choose the positive $b_j$ and then
$\varepsilon>0$ by Lemma 64.2. Keeping them fixed, let $\nu\downarrow0$.
Lemma 64.3 makes the physical joint Jacobian converge to the
invertible finite-star Jacobian. Choose and fix a strictly positive
$\nu$ for which the physical determinant is nonzero. These two small
parameter choices are sequential; the final experiment has neither
zero conductivities nor zero densities.

Only the leaf grounds now vary. Their perturbations are the bounded
finite-rank operators $B_\nu\operatorname{diag}(0,h)B_\nu^{\ast}$.
The norm-convergent Dyson expansion gives real analytic heat
dependence at each prescribed age. The resolvent is real analytic
near the selected positive vector, also at $s=0$ by (64.10).
Consequently
$\Psi=(F,q):(0,\infty)^n\to\mathbb R^n$ is real analytic there.
The analytic inverse function theorem gives positive neighborhoods
on which it is a diffeomorphism. Shrink so that $D\Psi$ stays
invertible. Its first $m$ rows are independent, proving
$\operatorname{rank}DF=m$ on this neighborhood.

The open image contains a line segment $(F_0,q_0+\tau)$ for
$\tau$ in a nonempty interval about zero. Define
$\gamma(\tau)=\Psi^{-1}(F_0,q_0+\tau)$.
Then (64.1) holds exactly, and
$D\Psi(\gamma(\tau))\gamma'(\tau)=(0,\ldots,0,1)$, so the
curve is nonconstant and its target is strictly increasing.
Shortening the interval keeps every ground strictly positive and
finite, with all physical coefficients fixed.

Finally, at the shared noiseless reply, any deterministic estimate
has absolute errors whose sum is at least $\Delta$. For a randomized
estimate the same triangle inequality holds after expectation,
because its distribution at that reply is the same for both inputs.
The maximum risk is therefore at least $\Delta/2$.
The zero error vector is admissible at every bounded-noise radius,
so the same lower bound applies there. $\square$


**Corollary 64.4 (Several prescribed center impedance shifts).**
Fix the distinct positive heat ages and any finite list of distinct
nonnegative impedance shifts $s_1,\ldots,s_r$, where $r\ge1$. A single
strictly positive metric star with $m+r$ leaves has a local chart in which
these $m+r$ physical center readings are coordinates. In particular one may
prescribe a finite heat and impedance table and vary an additional distinct
target impedance through a nonempty interval along its exact local fiber.

*Proof.* Replace the single limit sensitivity $T_s(b)$ in the proof of
Lemma 64.2 by the $r$ functions $T_{s_j}(b)$. Each has a double pole
at its own point $-s_j$, with nonzero leading coefficient. The heat
sensitivities are entire in $b$. Meromorphic continuation of any linear
dependence forces all the impedance coefficients to vanish, one pole at a
time. The proof of heat independence then applies to the remaining terms.
Choose $m+r$ distinct positive leaf grounds by the same evaluation-span
argument. Lemma 64.3 applies to each of the finitely many distinct shifts
at the common star, including zero. The joint derivative remains invertible
for sufficiently small positive edge density. The inverse function theorem
gives the asserted chart and its coordinate fibers. $\square$

### 64.5. Sources, attribution, and the remaining quantifiers

The owner-supplied mathematical source is
<code>normal-channel-and-partial-port-20261209/heat-single-port-finite-alias-owner-proof.txt</code>,
“Exact finite one-port heat aliases on a fixed physical metric star,”
9 December 2026; SHA-256
ec6bcf5d6bfd1ac7811bba2c5b9d9d9265a4255d1d05a6f4bdbec2f9ff723a93.
This is a repo-derived continuation of §63, independently checked
analytically for this appendix. The finite-star rank construction,
positive-density transfer, and exact-fiber argument are attributed
to that source. Equations (64.7), (64.10), and (64.11) make explicit
the parameter asymptotic, DC coercivity, and uniform-in-age transfer
needed for its proof. Bounded perturbation calculus,
Stone–Weierstrass, and the analytic inverse function theorem are
standard tools; no external priority claim for them is made.

The result is existential for a physical star constructed for each
prescribed finite one-port design. It does not prove the alias for
every preassigned graph, for arbitrary multiple ports, or on the
specific calibrated path of Theorem 63.6 with its additional fixed
spectral and trace constraints. Nor does it supply a single graph or
prior uniform over all age lists, or a lower bound for arbitrary
adaptive policies. These portions of the partial-port question in
§63.7 remain open here. The all-vertex one-age uniqueness of
Theorem 63.2 and the all-time endpoint boundary of Proposition 63.8
retain their original scopes. All grounds here remain positive,
so their supported count is unchanged; the star has ordinary
cycle rank zero throughout. The claim concerns a continuous physical
impedance target, not a changed topological or ground-support count.
This is an analytic proof, with no new Lean/kernel verification or
formal acceptance asserted.

## 追加锚（本行以下为增补区）
