# Finite SU(2) Wilson ambiguity and connection heat on a CSS mask

Three completed holonomy windows on one doubled triangle can have exactly the same Wilson data on every pair of windows and different ordered triple traces. This companion realizes both orientations by smooth, arbitrarily small edge potentials that also agree on any finite family of framed linear Weyl probes prescribed in advance. The same six physical edges carry a primitive cycle of prescribed Smith filling depth and form a correctable CSS erasure. The finite connection heat trace distinguishes the two realizations at every positive time, on the mask and on the full graph.

## Theorem 1. Flat realizations for prescribed finite Weyl probes

Fix a prime $p$, an integer $e\ge 1$, and a cancellation order $d\ge 2$. The complex $X$ has vertices $0,1,2$ and two cyclically oriented physical edges $(r_\ell,f_\ell)$ on each side $\ell=1,2,3$ of the triangle, with $r_1,r_2$ a tree. These six edges are the mask $E$. At vertex $0$ add seven exterior loops $a_\ell,b_\ell$ for $\ell=1,2,3$, and $u$. Let $x_0=r_1r_2r_3$ and let $x_\ell$ be $f_\ell r_\ell^{-1}$ based at $0$ by the reference tree. In paths the commutator convention is $[g,h]=ghg^{-1}h^{-1}$. Attach five faces $F_0,F_1,F_2,F_3,F_u$ along the words

$$
x_0,\qquad x_1[a_1,b_1]^{-1}u^{-p},\qquad
x_2[a_2,b_2]^{-1},\qquad x_3[a_3,b_3]^{-1},\qquad u^{p^{e+1}}.
$$

For any prescribed finite family $\mathcal P$ of framed linear probes of the form below on the full physical edge graph and any prescribed finite set $\mathcal C$ of edge cuts, there are two flat $\mathrm{SU}(2)$ realizations on $X$. In both, the reference and $u$ transports are identity. The three marked transports are $U_{\ell,\pm}=\cos\theta+n_{\ell,\pm}\sin\theta$, with $(n_{1,\pm},n_{2,\pm},n_{3,\pm})=(i,j,\pm k)$ in the unit quaternions, where $ij=k$. All prescribed linear readings vanish exactly. The homogeneous log-transport terms of degrees $1,\ldots,d-1$ vanish in both arms on every path assembled from segments with endpoints at vertices or declared cuts. In particular this holds for every word in completed physical edges.

For each $\mathcal P,\mathcal C,d$ the potentials are smooth, supported away from vertices, and satisfy $\|A_{\pm,\varepsilon}\|_{C^k}\le C_{k,\mathcal P,\mathcal C,d}\varepsilon$ for each fixed $k$ and all sufficiently small $\varepsilon>0$. The orientations have the same angle $\theta\sim 2^{2d-1}\varepsilon^{2d}$. The profiles and their norm constants depend on the prescribed probes and cuts. The finite register dimensions, number of probes, and cut locations are fixed before choosing these profiles.

On an oriented edge with parameter $v\in[0,1]$ use $T'=TA$, $T(0)=1$, so successive transports multiply in path order. Permitted probes are finite real linear combinations of coordinate readings of $\int f(v)A(v)\,dv$ in fixed edge frames. The real and imaginary parts of $f$ are analytic on the interior of each of finitely many pieces. Reverse parametrizations are covered by reflecting the cuts and kernels and taking the reverse generator with opposite sign. For an $N$-state register let $W|j\rangle=|j+1\rangle$, $V|j\rangle=\exp(2\pi i j/N)|j\rangle$ and $D(a,b)=W^a V^b$. A Weyl readout of a prescribed piecewise analytic register kernel $K(v)$ uses the scalar kernel

$$
f_{a,b}(v)=\frac{1}{N}\operatorname{Tr}\bigl(D(a,b)^{\dagger}K(v)\bigr).
$$

The construction covers the entire finite table, any finite collection of such tables, and linear combinations across edges. Taking $K(v)=|j\rangle\langle j|$ on bin $j$ yields the clock Fourier data of the bin integrals. The identity between the two arms is an equality of framed linear readings of the time-dependent potentials.

For the proof, on each edge refine its parameter interval by all kernel breaks and cuts. Choose one open cell $J$ and a point $v_0\in J$. Let $S$ be the real span on $J$ of the restricted real and imaginary kernel parts and $1$. For each letter of a prescribed word choose a disjoint subinterval $I$ compactly contained in $J$, in word order. For a basis $(h_j)$ of $S$ take a nonnegative smooth bump $\psi$ supported in $I$ and positive on an open interval. The matrix $M_{jk}=\int\psi h_j h_k$ is positive definite because a nonzero analytic linear combination cannot vanish on that interval. Set

$$
\gamma=M^{-1}(h_j(v_0))_j,\qquad b_I=\psi\sum_j\gamma_j h_j.
$$

Then $\int b_I h=h(v_0)$ for every $h\in S$, including $\int b_I=1$. A letter with generator $Y$ uses the potential $z b_I Y$ and has transport $\exp(zY)$ exactly, including for signed $b_I$. Each inverse word reverses the letters and changes their signs. Consequently any commutator of words, including words with separately fixed conjugations, has zero total signed generator and zero moments against all prescribed kernels for every amplitude $z$. A segment delimited by declared cuts contains either a whole word or no active support. The bumps are fixed once the probes, cuts and words are given.

Define $C_1(z)=\exp(zj)$ and $C_{\ell+1}(z)=[\exp(zi),C_\ell(z)]$. Near $z=0$,

$$
C_\ell(z)=1+z^\ell\operatorname{ad}_i^{\,\ell-1}(j)+O(z^{\ell+1}).
$$

Indeed conjugation by $\exp(zi)$ changes the leading term of $C_\ell$ by $z^{\ell+1}[i,\operatorname{ad}_i^{\,\ell-1}(j)]$, and right multiplication by $C_\ell^{-1}$ gives the next commutator. The successive leading vectors have norms $2^{\ell-1}$ by $[i,j]=2k$ and $[i,k]=-2j$. At $z=\varepsilon>0$ small, $C_d(\varepsilon)$ therefore has angle $\eta\sim 2^{d-1}\varepsilon^d$. Each of $P=\exp(\eta i)$ and $Q=\exp(\eta j)$ is a conjugate of $C_d(\varepsilon)$. The scalar of $[P,Q]$ is $1-2\sin^4\eta$ by the commutator identity in Theorem 2. Its angle is

$$
\theta=2\arcsin(\sin^2\eta)\sim 2^{2d-1}\varepsilon^{2d}.
$$

Jointly rotate each copy of $(P,Q)$ to put its commutator axis along $n_{\ell,\pm}$. Write $P_\ell,Q_\ell$ for the rotated pair in each arm. Realize $a_\ell,b_\ell$ by the corresponding conjugates of the word $C_d(z)$ and $f_\ell$ by their literal commutator, using its own interpolation bumps. The other edge potentials are zero. At $z=\varepsilon$ the $f_\ell$ labels are the desired $U_{\ell,\pm}$. At each chosen $\varepsilon$, hold the conjugations fixed while taking homogeneous coefficients in $z$. Each exterior word is $1+O(z^d)$, each marked word is $1+O(z^{2d})$, and all five relators hold identically in $z$. The leading exterior vectors are the chosen conjugates of $\operatorname{ad}_i^{\,d-1}(j)$. After undoing the joint rotation of a pair, they approach $2^{d-1}i$ and $2^{d-1}j$ as $\varepsilon\downarrow0$, since the axis of $C_d(\varepsilon)$ approaches its normalized leading vector. Their Lie bracket is nonzero for small $\varepsilon$, giving exact leading degree $2d$ on each marked edge. Finite products, inverses and the analytic logarithm at identity preserve the required vanishing. Uniform boundedness of the rotated letter generators gives the stated norm estimate. The relators define flat local systems on $X$. On each attaching circle the smooth pullback has a periodic parallel frame, which extends to the disk because $\mathrm{SU}(2)$ is simply connected. Its flat trivialization realizes the prescribed boundary connection.

## Theorem 2. Exact two-window Wilson data and signed three-window separation

Write $\chi(g)=\tfrac12\operatorname{Tr}_{\mathbb C}g=\operatorname{Re}g$ and set $c=\cos\theta$, $s=\sin\theta$, with $0<\theta<\pi/4$. Every Wilson character of every word supported on at most two of $x_1,x_2,x_3$ agrees across the two arms, including words with inverses, powers and pair commutators. The reference loop may also appear. For the pair $(1,2)$ the labels coincide. For a pair containing $3$, a half-turn about the preserved axis fixes that label and sends $k$ to $-k$. Thus each ordered pair is jointly conjugate, and every function of the common scalar readings agrees.

The gauge classes of flat **masked restrictions** with these data form exactly two points. Tree gauge leaves simultaneous conjugation and the four generators $x_0,x_1,x_2,x_3$. The face $F_0$ fixes $x_0$ to identity. For unit quaternions $g_\ell=(a_\ell,v_\ell)$, the singles give $a_\ell$ and the pair-product characters give the Gram matrix $G_{\ell m}=v_\ell\cdot v_m$, with

$$
G_{\ell\ell}=1-a_\ell^2,\qquad G_{\ell m}=a_\ell a_m-\chi(g_\ell g_m)\quad(\ell\ne m).
$$

An isometry taking one tuple of vectors with this Gram matrix to another is defined on their span by preservation of norms of all linear combinations. At rank at most two it extends to a proper rotation using an unused direction. At rank three the two proper-rotation orbits are distinguished by the sign of $\det(v_1,v_2,v_3)$, whose magnitude is $\sqrt{\det G}$. Here $G=s^2I$ and both signs occur. Smooth edge potentials with fixed endpoints and the same transports are intertwined by their parallel frames, so the masked classification also holds under edge gauge. The full gauge fiber can be continuous. Conjugating one exterior pair by $\exp(\beta n_\ell)$ fixes its commutator and therefore every marked label. The pair moves because they have a nonidentity commutator while the centralizer of their marked label is Abelian. Simultaneous conjugations fixing all three marks lie in the center, so this variation gives distinct full local systems locally in $\beta$.

Quaternion multiplication has scalar $ab-v\cdot w$ and vector $aw+bv+v\times w$ for $(a,v)(b,w)$. It gives

$$
\begin{aligned}
\chi(g_1g_2g_3)&=a_1a_2a_3-a_3G_{12}-a_2G_{13}-a_1G_{23}-\det(v_1,v_2,v_3),\\
\chi_+(U_1U_2U_3)&=c^3-s^3,\qquad
\chi_-(U_1U_2U_3)=c^3+s^3 .
\end{aligned}
$$

For the actual group commutator, $gh-hg=2v\times w$ and $[g,h]=(gh)(hg)^{-1}$ give

$$
\chi([g,h])=1-\tfrac12|gh-hg|^2=1-2|v\times w|^2.
$$

For $g=U_1U_2$ and $h=U_2U_3$ the two vectors are $(cs,cs,s^2)$ and $(\pm s^2,cs,\pm cs)$. Their norms agree across the arms, and their dot products are $c^2s^2\pm2cs^3$. Hence

$$
\chi_+([U_1U_2,U_2U_3])-\chi_-([U_1U_2,U_2U_3])=16c^3s^5>0.
$$

The simpler word $[U_1U_2,U_3]$ has equal character because the squared cross product is invariant under reversing the third vector. Each arm has noncommuting masked holonomy since $\chi([U_1,U_2])=1-2s^4<1$.

For any fixed word, the scalar expansion through order $\theta^2$ uses only pairwise axis dot products. This follows by expanding each signed letter as $1\pm\theta n_\ell-\theta^2/2+O(\theta^3)$. The first-order vector of a word is the signed sum of its axes times $\theta$. For a commutator of two fixed words the first possible nonconstant scalar term has order $\theta^4$, with coefficient $-2$ times the squared cross product of the two signed sums. That coefficient also depends only on their Gram data. The exhibited gaps thus attain the sharp orders $\theta^3$ for fixed words and $\theta^5$ for commutators of fixed words, with constants $2$ and $16$ in their respective positive directions. Either scalar is a minimum supplement for exact discrimination of the masked classes.

## Proposition 3. The shared Smith filling cutoff and CSS erasure

In the integral cycle lattice, tree elimination gives the basis $x_0,x_1,x_2,x_3,a_1,b_1,a_2,b_2,a_3,b_3,u$. As chains, $x_0=r_1+r_2+r_3$ and $x_\ell=f_\ell-r_\ell$. Abelianizing the actual five attaching words gives

$$
\partial_2=(x_0,\ x_1-pu,\ x_2,\ x_3,\ p^{e+1}u).
$$

Replacing $x_1$ by $x_1-pu$ is unimodular, giving the nonzero Smith factors $1,1,1,1,p^{e+1}$ and $H_1(X;\mathbb Z)=\mathbb Z^6\oplus\mathbb Z/(p^{e+1})$, with torsion generator $[u]$. The primitive cycle $b=p^{e-1}x_1+x_2+x_3$ has all six mask coefficients nonzero and has class $p^e[u]$. The chain $p^{e-1}F_1+F_2+F_3+p^{-1}F_u$ fills $b$ rationally. A modular filling lifts to $b-\partial_2 w=p^j z$ with $z$ integral and $\partial_1 z=0$ by torsion-freeness of $C_0$. Conversely this identity gives a modular filling. Thus $b$ fills modulo $p^j$ exactly for $1\le j\le e$, and its nonzero class obstructs integral filling.

Use one $\mathbb F_p$ qudit per edge, $X$ checks from $\operatorname{im}\partial_1^{\mathsf T}$ and $Z$ checks from $\operatorname{im}\partial_2$. These check spaces are orthogonal since $\partial_1\partial_2=0$. Their ranks are respectively $2$ and $4$, giving $13-2-4=7$ encoded qudits. Every mask-supported cycle is a combination of the four mask cycles, whose classes vanish modulo $p$. Every mask-supported cocycle evaluates to zero on the seven surviving loops, which span $H_1(X;\mathbb F_p)$. The perfect cohomology–homology pairing makes these cocycles trivial in cohomology. A Pauli on $E$ either acquires a nontrivial commutation phase with a check and compresses to zero, or acts as a scalar on the code. Products of errors supported in $E$ are still supported there. Their Pauli span therefore satisfies the erasure correction criterion for all errors on $E$. The incidence maps, conductances, vertex masses and erasure support are identical in the two realizations.

## Theorem 4. Finite connection spectra and heat separation

Use a fundamental complex two-dimensional fiber at each vertex. The energy is the sum of $\|F(v)-T_{vw}F(w)\|^2$ over physical unoriented edges of unit conductance, with each self-loop counted once and each vertex mass one. On the mask the Laplacian $L$ has diagonal $4I$ and the forward adjacency blocks sum to $I+U_\ell=r S_\ell$, where $r=2\cos(\theta/2)$ and $S_\ell=\cos(\theta/2)+n_\ell\sin(\theta/2)$. On the full graph each of the six exterior nonidentity loops adds $2(1-\cos\eta)I$ to the diagonal at vertex $0$. The identity loop has zero energy. Write $V=12(1-\cos\eta)$ for the full graph and $V=0$ for the mask.

Gauge the two tree blocks of $4I-L$ to $rI$ and diagonalize $S_1S_2S_3$. The two conjugate scalar sectors have cyclic phases $\exp(\pm i\phi)$ with
$x_\pm=\cos\phi_\pm=\cos^3(\theta/2)\mp\sin^3(\theta/2)$.
For either phase the sector determinant gives the common cubic

$$
P_x(z)=z^3+Vz^2-3r^2z-Vr^2-2r^3x,\qquad x\in[x_+,x_-].
$$

The sector is Hermitian. If an eigenvalue were repeated, subtracting it from the sector would give rank at most one and a real cyclic product of off-diagonal entries. The cyclic product here is $r^3\exp(\pm i\phi)$, which is nonreal because $|x|<1$. Thus the roots satisfy $z_1<z_2<z_3$, and the complex spectrum of $L$ consists of $4-z_i$ each with multiplicity two. Since $z_3'(x)=2r^3/P_x'(z_3)>0$, the least eigenvalue is larger in arm $+$ by $z_3(x_-)-z_3(x_+)$. As $\theta\downarrow0$, $r\to2$, $V\to0$ and the roots tend uniformly to $(-2,-2,4)$ over the interval. Hence $z_3'\to4/9$. With $x_--x_+=2\sin^3(\theta/2)\sim\theta^3/4$, the least-eigenvalue gap is asymptotic to $\theta^3/9$ on both graphs.

Let $H(x,t)=2e^{-4t}\sum_i e^{tz_i(x)}$ and write $H_\pm(t)=H(x_\pm,t)$. Differentiating the roots gives

$$
\partial_x H(x,t)=4r^3t e^{-4t}
\sum_i\frac{e^{tz_i}}{\prod_{j\ne i}(z_i-z_j)}.
$$

The sum is the second divided difference of $z\mapsto e^{tz}$. Interpolation followed by Rolle's theorem twice gives $(t^2/2)e^{t\xi}$ for $\xi$ between the outer roots. The sector's adjacency part has norm at most $2r$, so $-V-2r\le z_i\le2r$. Integration in $x$, using $r^3(x_--x_+)=2\sin^3\theta$, gives for every $t>0$

$$
4\sin^3\theta\,t^3 e^{-(4+V+2r)t}
\ \le H_-(t)-H_+(t)\le\
4\sin^3\theta\,t^3 e^{-(4-2r)t}.
$$

This yields the exact short-time leading coefficient $4\sin^3\theta$ and strict separation for every positive heat time. For fixed $t>0$, as the lower two roots coalesce, the divided difference tends to
$\big((e^{4t}-e^{-2t})/6-t e^{-2t}\big)/6$.
Thus on both graphs

$$
\lim_{\theta\downarrow0}\frac{H_-(t)-H_+(t)}{\theta^3}
=\frac{2t}{9}\bigl[1-(1+6t)e^{-6t}\bigr].
$$

For the profiles of Theorem 1 this gives order $\varepsilon^{6d}$ for fixed-time heat and for the triple character, and order $\varepsilon^{10d}$ for the commutator character, while the prescribed linear readings equal zero for every $\varepsilon$.

For optimized time, put $a=\lambda_{\min}(L_-)$ and $b=\lambda_{\min}(L_+)-a$. On the mask, $z_3=2r\cos(\phi_-/3)$ and $\phi_-^2\sim3\theta^2/4$, so $a\sim2\theta^2/3$. On the full graph $\partial_V z_3=-(z_3^2-r^2)/P_x'(z_3)\to-1/3$ uniformly from $V=0$ to the actual potential. Since $V\sim3\theta$, the full graph has $a\sim\theta$. In both cases $b\sim\theta^3/9$.

In $\partial_x H$, the two terms for $z_1,z_2$ combine to the first divided difference of $y\mapsto e^{ty}/(y-z_3)$. On $[z_1,z_2]$ one has $y\le-1$ and $z_3-y$ bounded below for small $\theta$. The derivative in $y$ is bounded by $C(1+t)e^{-t}$. Integration over $x$ bounds the excited contribution to $H_--H_+$ by $C'\theta^3 t(1+t)e^{-5t}$, uniformly $O(\theta^3)$ over $t\ge0$. The ground contribution is $2e^{-at}(1-e^{-bt})$, maximized at $t_*=\log(1+b/a)/b\sim1/a$, with peak asymptotic to $2e^{-1}b/a$. The uniform excited bound gives

$$
\sup_{t>0}(H_-(t)-H_+(t))\sim
\begin{cases}
e^{-1}\theta/3 & \text{on the mask},\\
2e^{-1}\theta^2/9 & \text{on the full graph}.
\end{cases}
$$

The time $t_*$ attains these leading constants. It scales as $3/(2\theta^2)$ and $1/\theta$ respectively.

## Corollary 5. One-sample discrimination

The common baseline gives minimax error $1/2$ on the two realized arms, even after common randomization of the data. A scalar with gap $\Delta>0$ permits uniform classification by the midpoint when an additive error has magnitude at most $\rho<\Delta/2$. At $\rho\ge\Delta/2$ the closed reading intervals overlap and the worst-case randomized error is $1/2$. The supremal uniform radii are therefore $s^3$ for the ordered triple, $8c^3s^5$ for the displayed commutator, and $(H_-(t)-H_+(t))/2$ for either heat sample. For a single Gaussian perturbation of known standard deviation $\sigma>0$, the midpoint has equal arm errors $\Phi(-\Delta/(2\sigma))$ and is Bayes optimal for the equal prior, so that value is minimax.

A bounded deterministic adaptive protocol using the permitted linear readings, pair-supported Wilson words and log coefficients of the specified orders follows the same branch in both arms. Run the protocol on the synthetic zero linear and log answers and the common pair characters at a fixed sufficiently small $\varepsilon$. That branch specifies a finite list of probes and cuts, to which the construction applies. The realizing connections reproduce the transcript by induction on its queries. Full simultaneous three-mark framed matrices determine the triple products directly, and allowing three-mark Wilson words gives the separating observations in Theorem 2.

## Provenance

This companion develops the December 1, 2026 research manuscript *Finite Weyl windows, Wilson commutators and connection heat on one flat SU(2) mask* and incorporates the scope established by the independent audit *Independent audit of finite Weyl windows, Wilson commutators and SU(2) heat*. The archived manuscript and audit are the respective `proof.txt` and `audit.txt` in the research packets `nonabelian-holonomy-theory-20261201` and `su2-wilson-audit-20261201`. Their SHA-256 values are `c53723324bdb4098ed4bf9b9e70c786d600f401628ac8cb6f06bc511decb1225` and `b22bee77c7f5dc9427ceacdb30b2f489dbfc04178f3b2a5b84d6af6ccf7fc389`. The audit records the earlier 492-line snapshot `5eaf6978ab06671ad9ebaf346eaf252d7fe82a1457ee6da2d5ad05aa1fa50d88`. The delivered source adds the smooth disk-frame argument and amplitude-flatness detail and revises two scope passages.

The two-orientation Gram calculation is the $\mathrm{SU}(2)$ instance of classical Fricke trace geometry. The finite result here is its simultaneous realization with exact prescribed Weyl moments, a delayed log-transport profile, the common Smith/CSS mask, and strictly separating finite connection heat. [Goldman, *Trace Coordinates on Fricke spaces of some simple hyperbolic surfaces*, §5.1](https://arxiv.org/abs/0901.1404v1) · [Shared-edge theta readouts](SHARED_EDGE_THETA_SMITH_READOUTS.md)

## 追加锚（本行以下为增补区）
