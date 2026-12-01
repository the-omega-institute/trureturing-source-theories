# Boundary tightness for a fixed normal channel on split Ising intervals

For a fixed normal channel and normal state pairs with matched modular kernel masses, the intrinsic common-shift loss is the sum of two Mellin boundary energies on the actual supports. Under predual convergence and strong convergence of the supports, convergence to a finite loss is equivalent to tightness at zero of the lower boundary measure, or of the resolvent measure. On two split Ising intervals a fixed local channel and a norm-convergent reference sequence with exactly constant retained reference produce an arbitrary excess $c\delta_0$ in both measures. Two cutoffs of the same expectation chain give different limiting losses while the exact binary decision gap stays fixed.

## 1. Actual supports and the Mellin identity

Let $T:N\to M$ be normal unital completely positive in the Heisenberg direction and let $\Phi=T_*$, so $\Phi\omega=\omega\circ T$. All logarithms are natural. For normal states $\rho,\sigma$ on $M$ let $p,e$ be their supports and let $q,f$ be the supports of $\Phi\rho,\Phi\sigma$ in that order. Use full standard forms $(H_M,J_M)$ and $(H_N,J_N)$ and natural cone vectors $\xi=\xi_\rho$, $\eta=\xi_{\Phi\rho}$, $\zeta=\xi_\sigma$, $\upsilon=\xi_{\Phi\sigma}$. Put

$$
A=\Delta_{\sigma,\rho},\qquad B=\Delta_{\Phi\sigma,\Phi\rho},
\qquad P_A=eJ_MpJ_M,\qquad P_B=fJ_NqJ_N.
$$

The last two projections are the positive spectral projections. The right support is the source support and the left support is the reference support. The relative Tomita operator $S_M$ has graph core $M\xi\oplus\overline{M\xi}^{\,\perp}$, sends $x\xi$ to $p x^*\zeta$, and is zero on that orthogonal complement. Its polar form with the full conjugation is $S_M=J_M A^{1/2}$. The analogous formula holds for $S_N$. In particular the positive spectral compression still uses the original source right support and vector. [Hiai, Definition 12.1 and Proposition 12.3](https://arxiv.org/html/2004.02383#S12.SS1)

**Theorem 1.1 (Common shift and both boundary measures).** Define, for $s,h>0$,

$$
\begin{aligned}
d(s)&=\langle\xi,(A+s)^{-1}\xi\rangle-\langle\eta,(B+s)^{-1}\eta\rangle,\\
\Lambda(h)&=\langle\eta,\log(B+h)\eta\rangle-\langle\xi,\log(A+h)\xi\rangle,\qquad
\Lambda=\lim_{h\downarrow 0}\Lambda(h).
\end{aligned}
$$

Then $0\le d(s)\le\min(s^{-1},s^{-2})$, $\Lambda(h)=\int_h^\infty d(s)\,ds$ and $\Lambda\in[0,\infty]$. When the retained Araki entropy is finite, $\Lambda=D(\rho\|\sigma)-D(\Phi\rho\|\Phi\sigma)$, including the case of infinite input entropy. Set $\kappa=\Phi\rho(f)-\rho(e)$. Then $\kappa\ge0$ and $s d(s)\to\kappa$ at zero. For $\kappa>0$, $\Lambda(h)=\kappa\log(1/h)+o(\log(1/h))$.

For $\kappa=0$ put $m=\rho(e)=\Phi\rho(f)$ and $\xi_+=P_A\xi$, $\eta_+=P_B\eta$. Write $A_+,B_+$ for the injective restrictions to the positive spectral spaces. Define $V$ on the source core by $V(b\eta)=T(b)\xi$, with zero extension off the cyclic space, and define $V_\sigma$ in the same way for the references. Use the contractions from $P_BH_N$ to $P_AH_M$

$$
C_0=P_A V|_{P_BH_N},\qquad
C_1=W|_{P_BH_N},\qquad
W=(J_MpJ_M)J_M V_\sigma J_N(J_NqJ_N).
$$

For $j=0,1$ let $U_j y=(C_jy,(I-C_j^*C_j)^{1/2}y)$, an isometry into $P_AH_M\oplus P_BH_N$. Define

$$
\begin{aligned}
E_j(t)&=\|(A_+^{-it}\xi_+,0)-U_j B_+^{-it}\eta_+\|^2\\
&=\|A_+^{-it}\xi_+-C_j B_+^{-it}\eta_+\|^2
  +\|(I-C_j^*C_j)^{1/2}B_+^{-it}\eta_+\|^2\\
&=2m-2\operatorname{Re}\langle A_+^{-it}\xi_+,C_j B_+^{-it}\eta_+\rangle .
\end{aligned}
$$

Then the identity holds in $[0,\infty]$,

$$
\Lambda=\int_0^\infty d(s)\,ds
       =\int_{\mathbb R} w_0(t)E_0(t)\,dt+\int_{\mathbb R} w_1(t)E_1(t)\,dt,
\qquad
w_0(t)=\frac{\pi}{\cosh(2\pi t)-1},\quad
w_1(t)=\frac{\pi}{\cosh(2\pi t)+1}.                       \tag{1}
$$

Here $\int_{\mathbb R} w_1\,dt=1$ and the value assigned to the weighted lower integrand at the single point zero is immaterial. For $m=0$, $d$ and both energies vanish.

*Proof.* Schwarz gives the two contractions and $V\eta=\xi$, $V^*\xi=\eta$. From $\rho(T(1-q))=0$ we get $pT(1-q)p=0$. If $z=(1-q)b^*$, then $T(z)T(z)^*\le T(zz^*)\le\|b\|^2 T(1-q)$, so $pT(z)=0$. Consequently $S_MV(b\eta)=p V_\sigma S_N(b\eta)$. The two sides vanish on the orthogonal complement of the source cyclic space. Closedness on the core and the polar forms give the domain inclusion and equality

$$
V\operatorname{Dom}B^{1/2}\subseteq\operatorname{Dom}A^{1/2},
\qquad A^{1/2}V=WB^{1/2}\quad\text{on }\operatorname{Dom}B^{1/2}.
$$

The reference contraction sends the reference cyclic space into the corresponding input space. Hence the formula for $W$ sends $P_BH_N$ into $P_AH_M$. The form equality also gives $V\ker B\subseteq\ker A$.

In the full spaces put $a_s=(A+s)^{-1}\xi$ and $b_s=(B+s)^{-1}\eta$ and write $U_C y=(Cy,(I-C^*C)^{1/2}y)$ for either full contraction $C=V,W$. Then

$$
d(s)=s\|(a_s,0)-U_V b_s\|^2+
        \|(A^{1/2}a_s,0)-U_W B^{1/2}b_s\|^2.              \tag{2}
$$

The diagonal terms give the sum of the two resolvent expectations. The cross terms, by the form equality, add to $-2\operatorname{Re}\langle(A+s)a_s,V b_s\rangle=-2\langle\eta,b_s\rangle$. The first moments of the spectral laws at $\xi,\eta$ are $\sigma(p)$ and $\Phi\sigma(q)$, by evaluating the Tomita maps at the units. The bound $d(s)\le s^{-1}$ follows from the first resolvent. The bound $d(s)\le s^{-2}$ follows from replacing the first resolvent expectation by $1/s$ and using the output first moment. Integrating $\log(\lambda+h)=\log h+\int_h^\infty (1/s-1/(\lambda+s))\,ds$ against each spectral law gives the formula for $\Lambda(h)$. The first moments justify both scalar integrals. Each shifted log expectation decreases to its spectral log expectation, with value $-\infty$ allowed, by monotone convergence of $\log(\lambda+1)-\log(\lambda+h)$ for $0<h\le1$. A finite retained entropy therefore gives the stated extended Araki difference.

The atom weights at zero are $1-\rho(e)$ and $1-\Phi\rho(f)$, since $J_MpJ_M\xi=\xi$ and similarly on $N$. Spectral dominated convergence gives $sd(s)\to\kappa$. Integrating the asymptotics near zero gives the logarithmic divergence when $\kappa>0$. When the weights match, $V(I-P_B)\eta$ lies in $\ker A$ and pairs with $\xi$ to give $\|(I-P_B)\eta\|^2$. Equality of the atom weights and contractivity force $V(I-P_B)\eta=(I-P_A)\xi$. Thus $V\eta_+=\xi_+$, and $U_0\eta_+=(\xi_+,0)$. The two terms $(1-m)/s$ cancel in $d(s)$ for every $s$. Formula (2) holds on the positive spaces with $a_s=(A_++s)^{-1}\xi_+$, $b_s=(B_++s)^{-1}\eta_+$ and with $C_0,C_1$ in the isometries. The same expansion proves it using the compressed form equality. For $y\in P_BH_N$ the lower Schwarz correction is

$$
\|(I-C_0^*C_0)^{1/2}y\|^2
  =\|y\|^2-\|Vy\|^2+\|(I-P_A)Vy\|^2 .
$$

The last summand accounts for leakage out of the actual positive spectral space.

For $x=\log s$, set $G_0(x)=s[(a_s,0)-U_0 b_s]$ and $G_1(x)=\sqrt s[(A_+^{1/2}a_s,0)-U_1 B_+^{1/2}b_s]$. Equation (2) gives $\int d(s)\,ds=\|G_0\|_2^2+\|G_1\|_2^2$. For the Fourier convention $\widehat G(t)=\int e^{-itx}G(x)\,dx$, the scalar beta integrals at $\lambda>0$ are

$$
\begin{aligned}
\int_0^\infty s^{-it}\left(\frac1{\lambda+s}-\frac1{1+s}\right)ds
 &=\frac{\pi(\lambda^{-it}-1)}{i\sinh(\pi t)}\quad(t\ne 0),\\
\int_0^\infty s^{-1/2-it}\frac{\sqrt\lambda}{\lambda+s}\,ds
 &=\frac{\pi\lambda^{-it}}{\cosh(\pi t)} .
\end{aligned}
$$

The first follows by subtracting at $\lambda=1$ in the beta formula and continuing the combined integral to exponent $1-it$. The second uses exponent $1/2-it$. The subtracted term in the first transform cancels by $U_0\eta_+=(\xi_+,0)$. The resulting transforms are the corresponding dilated orbit differences times $\pi/(i\sinh\pi t)$ and $\pi/\cosh\pi t$.

For the extended identity, first truncate in $x$. The first truncated scalar integral is bounded by $4/|t|$ uniformly in $\lambda$ and in the truncation. Integration by parts uses the bound one and total variation at most two for $s/(\lambda+s)-s/(1+s)$ as a function of $x$. The second is bounded by $\pi$ by absolute integration. Spectral dominated convergence and testing against smooth compactly supported functions of $t$ identify the Fourier transforms as distributions off zero on the lower boundary and everywhere on the upper boundary. Both $G_j$ are bounded and tend to zero as $x\to\pm\infty$ by the spectral theorem. At $x\to+\infty$ this uses the lower subtraction. If the candidate lower transform belongs to $L^2$, subtract its inverse $L^2$ transform from $G_0$. After scalar testing the difference is a polynomial, because its Fourier transform is supported at zero. A bounded function tending to zero at both ends cannot differ from a nonzero polynomial by an $L^2$ function, so the difference vanishes. Conversely an $L^2$ function $G_0$ has its Plancherel transform given almost everywhere by the identified function off zero. On the upper boundary the identification already holds on the whole line. Plancherel therefore gives each identity in the extended sense. The factor $1/(2\pi)$ changes the squared multipliers into $w_0$ and $w_1$ in (1). $\square$

## 2. The tightness criterion on fixed algebras

**Theorem 2.1 (Continuity exactly under tightness at zero).** On fixed $M,N,T$ suppose $(\rho_n,\sigma_n)\to(\rho,\sigma)$ in predual norm, the four actual supports $p_n,e_n,q_n,f_n$ converge strongly to the respective supports, and the two kernel masses match at every $n$ and at the limit. Use the notation of Theorem 1.1 with subscript $n$. Then $d_n(s)\to d(s)$ for every $s>0$, and $E_{j,n}(t)\to E_j(t)$ for every $t\in\mathbb R$. The upper densities converge in $L^1$. If $\Lambda<\infty$, the following are equivalent.

$$
\begin{aligned}
&\Lambda_n\longrightarrow\Lambda,\\
&\lim_{a\downarrow0}\limsup_n\int_0^a d_n(s)\,ds=0,\\
&\lim_{a\downarrow0}\limsup_n\int_{|t|<a} w_0(t)E_{0,n}(t)\,dt=0 .
\end{aligned}                                                   \tag{3}
$$

Either tightness condition yields $L^1$ convergence of the corresponding densities. Along a subsequence with $\Lambda_n\to\Lambda+c<\infty$, the resolvent measures on $[0,\infty)$ and lower boundary measures on $\mathbb R$ converge weakly to their respective limiting densities plus $c\delta_0$. If $\Lambda=\infty$ then $\Lambda_n\to\infty$.

*Proof.* The Powers–Størmer natural vector bound gives $\|\xi_{\omega_n}-\xi_\omega\|^2\le\|\omega_n-\omega\|$. Pullback is contractive, so all four vectors converge in norm. For the input relative Tomita core, $(x\xi_n,p_n x^*\zeta_n)\to(x\xi,p x^*\zeta)$ in graph coordinates. Approximate $(y,0)$ with $y\perp\overline{M\xi}$ by $((I-J_Mp_nJ_M)y,0)$. These approximations apply also to the operators scaled by $1/\sqrt s$. Regard the graphs as real Hilbert subspaces. The real adjoint of $S=JA^{1/2}$ is $JSJ$ and the orthogonal graph complement is the set of $(-S^*y,y)$ for $y$ in its domain. Conjugation transfers core approximation to the adjoint graphs and hence to the graph complements. Approximation in both subspaces gives strong convergence of the graph projections, by first testing on the limiting graph and complement separately. The first coordinate of the projection of $(v,0)$ onto the scaled graph is $(I+A/s)^{-1}v$, by minimizing the squared distance to the graph. This gives strong resolvent convergence for $A_n$ and, by the output argument, for $B_n$.

The positive projections converge strongly. Assigning eigenvalue one temporarily to $\ker A_n$ adds $((1+s)^{-1}-s^{-1})(I-P_{A_n})$ to its resolvent, and likewise for $B_n$. The filled operators converge in strong resolvent sense with injective limits. Continuous spectral cutoffs away from zero and infinity give convergence for their cut-off imaginary powers. The cutoffs can be removed on each fixed vector by convergence of its spectral measures, the absence of a limiting zero atom and tightness at infinity. Multiplying by the positive projections gives strong convergence of $A_{n,+}^{-it}P_{A_n}$ and $B_{n,+}^{-it}P_{B_n}$, including $t=0$. The common-shift logarithms and the resolvent defect still use the original operators.

The contractions $V_n$ converge strongly by testing first on $b\eta_n\to b\eta$, with $V_n(b\eta_n)=T(b)\xi_n$, and then using the strong convergence of the source-cyclic projections on the orthogonal complements. The same proof applies to the reference contractions. Taking products gives strong convergence of the compressed comparison maps extended by zero. The overlap formula in Theorem 1.1 now gives pointwise convergence of the energies and the resolvents give pointwise convergence of $d_n$.

For each $a>0$ the bounds from Theorem 1.1 and dominated convergence give $L^1$ convergence of the resolvent densities on $[a,\infty)$ and of the lower densities on $|t|\ge a$. The upper density converges in $L^1$ on the entire line since $E_{j,n}\le4$ and $\int w_1=1$. For finite $\Lambda$ the limiting densities are integrable. Comparing each total mass with the mass off a neighborhood of zero proves both directions of (3). If tightness holds, the $L^1$ difference on the neighborhood is bounded by the sum of the two masses there. For the subsequential weak limits, apply the off-zero convergence and subtract from the convergent total masses. A bounded continuous test function has arbitrarily small oscillation in a sufficiently small neighborhood of zero, so the excess $c$ contributes $c$ times its value at zero. Fatou applied to $d_n$ gives the infinite-loss assertion. $\square$


### 2.2 A sufficient centered modular bound

Suppose countable orthogonal partitions $(P_k)$ of $1_M$ and $(Q_k)$ of $1_N$ satisfy $T(Q_k)=P_k$, and the states are diagonal for these partitions. The two normal pinchings intertwine with $T$ by the multiplicative domain. A finite partition that separates the first few projections and merges the rest gives a compatible pinching on each side. Successive pinchings compose to the finer one.

Assume each source and reference conditional state is faithful on its occupied block, on both sides. On a block with source and reference weights $u_k,v_k>0$, let $\mu_k,\nu_k$ be the laws of the logarithms of the normalized local relative operators at the unit source vectors. The diagonal subspace reduces the actual Tomita operators and comparison maps. Indeed each number projection belongs to both state centralizers, so the Hilbert space projection $\sum_k P_k J_MP_kJ_M$ implements the pinching on both state cores. On the source core it commutes with $S_M$ by the formula in §1 and commutation of $p$ with the $P_k$. It also commutes with $J_M$ and preserves the zero-extended core. The same argument applies to individual diagonal projections and on $N$. The comparison maps respect these projections by block bimodularity on the source and reference cores. The corresponding normalized operator on each side is scaled by the same $v_k/u_k$, as is seen by rescaling the Tomita core vectors. Thus the block phase $(v_k/u_k)^{-it}$ cancels in the dilated norm, and the lower energy is a sum with weights $u_k$. Blocks of zero reference weight give the matching kernel contributions, and blocks of zero source weight carry no source vector.

For a family of such decompositions, weighted uniform integrability of the normalized absolute log moments suffices for (3). In precise terms, assume

$$
\lim_{R\to\infty}\sup_n\sum_{k}u_{n,k}
       \int_{|\ell|>R}|\ell|\,d(\mu_{n,k}+\nu_{n,k})(\ell)=0
$$

on the positive blocks. On each block $U_0$ takes the unit output source vector to the embedded unit input source vector. The squared lower difference is bounded by twice the sum of the two squared increments of the centered vector orbits. For each log value $\ell$, integrate $|e^{-it\ell}-1|^2\le\min(t^2\ell^2,4)$ against $w_0(t)\le 1/(2\pi t^2)$ over $|t|<a$. The result is bounded by a universal constant times $\min(a\ell^2,|\ell|)$. Split the log laws at $|\ell|=R$ and then let $a\downarrow0$ to get tightness. The same argument works with a common scalar centering of the two logarithms on each block. A uniform bound $H|t|^\gamma$ on the actual dilated lower orbit difference, for $\gamma>1/2$, also suffices by direct integration.

## 3. The two-interval construction

**Proposition 3.1 (Ambient split and local channel).** Take two intervals $I_A,I_B$ with disjoint closures in the vacuum Ising conformal net, the $c_{\mathrm{Vir}}=1/2$ discrete-series Virasoro net. Write $A_{\rm loc}=\mathcal A(I_A)$ and $B_{\rm loc}=\mathcal A(I_B)$. These are type $\mathrm{III}_1$ factors, and the split isomorphism identifies their join with their spatial tensor product by multiplication on simple tensors. In split coordinates the intermediate type I factor lies in the ambient commutant inclusion
$A_{\rm loc}\otimes1\subset B(H_A)\otimes1\subset(1\otimes B_{\rm loc})'$.
The inclusion $A_{\rm loc}\otimes1\subset A_{\rm loc}\bar\otimes B_{\rm loc}$ has no intermediate type I factor. The states used below are normal states of the vacuum representation's local algebras. [Kawahigashi–Longo, §2.1 and Corollary 3.4](https://arxiv.org/html/math-ph/0201015#S3.Thmtheorem4) · [Kawahigashi–Longo–Müger, §§1–2](https://arxiv.org/html/math/9903104#S2)

*Proof of the obstruction.* A normal slice expectation $\mathrm{id}\otimes\varphi$ from the join would restrict to a normal conditional expectation $E$ from an intermediate type I factor $F\simeq B(K)$ onto $A_{\rm loc}\otimes1$. Normality and unitality give a rank-one projection $q_v=|v\rangle\langle v|$ with $E(q_v)\ne0$ for some unit vector $v$ in $K$. For a suitable $\epsilon>0$ the spectral projection of $E(q_v)$ for $[\epsilon,\infty)$ is nonzero. In this type III projection choose infinitely many pairwise orthogonal nonzero subprojections $e_j$. Bimodularity gives $\epsilon e_j\le E(e_jq_ve_j)$, while $\|E(e_jq_ve_j)\|\le\|e_jv\|^2$. This contradicts $\sum_j\|e_jv\|^2\le1$. $\square$

Use matrix units internal to the interval factors. Partition the unit of $A_{\rm loc}$ into a countable family of equivalent nonzero projections indexed by $J=\{s,t,1,2,\ldots\}$. Their matrix units give $B(\ell^2(J))$, and a two-piece partition in the common corner gives $M_2^A$. Do the two-piece splitting also in $B_{\rm loc}$. The remaining nonzero corners $A_0,B_0$ are type $\mathrm{III}_1$. Use the resulting tensor coordinates

$$
N=A_{\rm loc}= B(\ell^2(J))\bar\otimes M_2^A\bar\otimes A_0,\qquad
M=A_{\rm loc}\bar\otimes B_{\rm loc},\quad
B_{\rm loc}=M_2^B\bar\otimes B_0 .
$$

Fix $\theta=1/2$ and set $D_\theta(x)=\theta x+(1-\theta)\operatorname{Tr}(x)I_2/2$, with unnormalized matrix trace. The channel is

$$
T(b)=[(\mathrm{id}\bar\otimes D_\theta\bar\otimes\mathrm{id})(b)]\otimes 1_{B_{\rm loc}}.       \tag{4}
$$

It is normal UCP and faithful on positives because $\theta>0$. It is nonmultiplicative because $D_\theta(Z^2)=I_2$ and $D_\theta(Z)^2=\theta^2 I_2$ for the Pauli matrix $Z=\operatorname{diag}(1,-1)$. Its linear range is the retained interval algebra, since $D_\theta$ is invertible as a linear map. The predual is restriction to that interval followed by depolarization on its qubit.

Choose faithful normal states $\varphi_A,\varphi_B$ on $A_0,B_0$. There is a self-adjoint contraction $k\in B_0'$ moved by the modular dynamics of $\varphi_B$ in standard form. Trivial modular action on the commutant would give trivial action on $B_0$ by conjugation and would make $\varphi_B$ a trace. Set $h_B=I+k/2$ and define

$$
\chi_B(y)=\frac{\langle\xi_{\varphi_B},y h_B\xi_{\varphi_B}\rangle}
                {\langle\xi_{\varphi_B}, h_B\xi_{\varphi_B}\rangle}.
$$

This faithful normal state lies between $\varphi_B/3$ and $3\varphi_B$. It is moved by the same dynamics since the map $h\mapsto\langle\xi_{\varphi_B},(\cdot)h\xi_{\varphi_B}\rangle$ is injective on the commutant by cyclicity and separation. For $C_B=\Delta_{\chi_B,\varphi_B}$ the Tomita forms give $C_B\ge\Delta_{\varphi_B,\varphi_B}/3$ as forms. The first positive moment at $\xi_{\varphi_B}$ is one. The inverse first moment is at most three by shifted resolvent order, since $\Delta_{\varphi_B,\varphi_B}\xi_{\varphi_B}=\xi_{\varphi_B}$. Thus the log law has finite second moment by $(\log\lambda)^2\le C(\lambda+\lambda^{-1})$ for a numerical constant $C$. Set $d_B=D(\varphi_B\|\chi_B)$. Strict Jensen for $-\log$ gives $d_B>0$, since equality would make the spectral law $\delta_1$, giving $\xi_{\chi_B}=C_B^{1/2}\xi_{\varphi_B}=\xi_{\varphi_B}$ by Tomita at the unit. The erased type III factor therefore contributes a nonconstant relative modular law of finite entropy.

Put $\Omega=(|00\rangle+|11\rangle)/\sqrt2$, $P=|\Omega\rangle\langle\Omega|$, and $a_*=5/8$. Use the faithful matrix densities

$$
R_\pm=\frac14\left[I_4\pm\frac{Z\otimes Z+Z\otimes I_2}{4}\right],\qquad
S_a=aP+\frac{1-a}{3}(I_4-P),\quad 0<a<1.
$$

Under $T_0(x)=D_\theta(x)\otimes I_2$ their retained densities are

$$
r_\pm=\frac{I_2\pm\theta Z/4}{2},\qquad \operatorname{Tr}_B S_a=I_2/2 .
$$

The latter equality uses $\operatorname{Tr}_B P=I_2/2$. In the product basis $R_+=\operatorname{diag}(3/8,1/4,1/8,1/4)$ and $w:=\operatorname{Tr}(R_+P)=5/16$. The reference and source matrices fail to commute for $a\ne1/4$, since the $00,11$ entry of $[P,R_+]$ is $-1/16$. The partial transpose of $S_{a_*}$ has eigenvalue $(1-2a_*)/2=-1/8$, so its qubits are entangled. The reference modular derivative of $Z\otimes I_2$ has $00,11$ entry $-i\log5$ there, whereas that entry vanishes on retained qubit observables. An expectation onto the retained interval would have the form $\mathrm{id}\otimes\chi$ by bimodularity and factoriality. Its state lift would be a product across the split and cannot give this block reference. The same obstruction applies within the reference corner.

**Proposition 3.2 (A normal reference path with fixed supports and retained reference).** Let $F_j$ be the number projection on $N$ and $\widehat F_j=T(F_j)$ on $M$. Fix $m,v\in(0,1)$ and define $\alpha_k=1/[k(k+1)]$, $\beta_k=2^{-k}$ for $k\ge1$. All states below vanish on off-diagonal number entries. The source hypotheses $\rho_\pm$ have mass $m\alpha_k$ and conditional state $R_\pm\otimes\varphi_A\otimes\varphi_B$ on $k\ge1$, with factors placed in their tensor coordinates. Give both mass $1-m$ and the same faithful conditional state on $s$, for example the two trace states tensored with $\varphi_A,\varphi_B$. Give them zero mass on $t$. The reference $\sigma$ has mass $v\beta_k$ and conditional state $S_{a_*}\otimes\varphi_A\otimes\chi_B$ on $k\ge1$. Give it mass $1-v$ with a fixed faithful conditional state on $t$ and zero mass on $s$.

For $c>0$, set $u_n=m\alpha_n$ and replace $S_{a_*}$ only on block $n$ by $S_{a_n}$, where

$$
L_n=-\log a_*+\frac{c}{u_n w},\qquad a_n=e^{-L_n}.             \tag{5}
$$

Call the resulting reference $\sigma_n^{(c)}$. For $c=0$ use the constant path. The outputs obey $\Phi\sigma_n^{(c)}=\Phi\sigma$, and
$\|\sigma_n^{(c)}-\sigma\|=2v\beta_n(a_*-a_n)\to0$. The actual fixed supports on $M,N$ are

$$
p=1-\widehat F_t,\quad e=1-\widehat F_s,\qquad
q=1-F_t,\quad f=1-F_s,\qquad
\rho_\pm(e)=\Phi\rho_\pm(f)=m.                                \tag{6}
$$

*Proof.* The diagonal functionals are countable positive norm sums and hence normal states. Each conditional state on an occupied sector is faithful, also after pullback by (4). If a positive operator has zero state value, its compressions on all occupied sectors vanish by faithfulness, and its square root therefore kills their sum. This gives precisely the projections in (6), which are incomparable on each side. The common marginal $I_2/2$ on block $n$ gives equality of the entire retained references. The eigenvalues of $S_{a_n}-S_{a_*}$ are $a_n-a_*$ and three copies of $-(a_n-a_*)/3$, giving the predual norm formula. $\square$

### 3.3 The physical relative operators on the number sectors

For a local side algebra $\mathcal D$, the number representation in standard form is $\mathrm{HS}(\ell^2(J))\otimes H_\mathcal D$. Let $\xi_k$ and $\zeta_\ell$ be unit natural source and reference vectors in occupied conditional blocks with total weights $u_k$ and $v_\ell$. For a matrix unit $e_{\ell k}$ the Tomita graph sends

$$
e_{\ell k}\otimes\sqrt{u_k}\,x\xi_k
    \ \longmapsto\ e_{k\ell}\otimes\sqrt{v_\ell}\,x^*\zeta_\ell
\qquad(u_k,v_\ell>0).
$$

A zero reference row has zero image, and a zero source column is in the added kernel. Finite matrix corners approximate bounded operators strongly* and give a graph core by the Tomita formula. After conjugation this gives the actual relative operator $(v_\ell/u_k)\Delta_{\sigma_\ell,\rho_k}$ on sector $(\ell,k)$. The source vectors are diagonal. The maps $V$ and $W$ on the diagonal are the normalized local maps by the source and reference core formulas and block bimodularity of $T$. Thus the original right and left supports are used throughout. In particular the common $s$ source branch gives the kernel mass $1-m$ on each side.

On a positive diagonal block of $\rho_+$ with parameter $a$, the normalized input operator has matrix factor $L_{S_a}R_{R_+^{-1}}$ on $\mathrm{HS}(M_4)$, factor $C_B$ on $B_0$, and the ordinary $\varphi_A$ modular operator on $A_0$. Here $L$ and $R$ denote left and right multiplication. The normalized output operator has matrix factor $L_{I_2/2}R_{r_+^{-1}}$ on $\mathrm{HS}(M_2)$ and the same $\varphi_A$ factor. These product formulas follow on elementary Tomita tensors and then by closure. One can first truncate to finite spectral bands in each factor and approximate there by finite sums of tensor vectors. Then approximate each factor in the graph norm of its half power using the individual Tomita cores. Conversely, each bounded observable in the full block algebra is a strong* limit of bounded algebraic tensor approximants. Acting with the approximants on the source vector and with their adjoints on the reference vector gives convergence in the Tomita graph. This identifies the product closure with the actual operator. The ordinary modular law on $A_0$ is $\delta_0$ in the log coordinate at its state vector.

The local matrix comparison maps are those of $T_0$. The lower one is tensored with the identity on $H_{A_0}$ and the isometry that adjoins $\xi_{\varphi_B}$. The upper one adjoins $\xi_{\chi_B}$, by the reference core formula and the standard conjugations. In particular $\varphi_B$ and $\chi_B$ occur in their actual modular orbits.

For use below, put $b=(1-a)/3$. The normalized input matrix law at $\sqrt{R_+}$ has the following atoms, with equal locations combined when necessary.

| $\lambda$ | $8a/3$ | $4a$ | $8b/3$ | $4b$ | $8b$ |
| --- | --- | --- | --- | --- | --- |
| mass | $3/16$ | $1/8$ | $3/16$ | $3/8$ | $1/8$ |

Indeed the Hilbert–Schmidt eigenoperators are left reference eigenvectors times adjoints of right source eigenvectors, with masses given by the squared overlaps with $\sqrt{R_+}$. For $\theta=1/2$ the retained matrix law has weights $9/16,7/16$ at $8/9,8/7$. To obtain the physical diagonal log laws, add the common scalar $\log(v_k/u_k)$ on both sides and the independent log law of $C_B$ on the input. Each separate Araki entropy in this example is infinite because its source has mass on the zero spectral part. Additionally the positive-sector contribution to each entropy diverges, since

$$
\sum_{k\ge1}\alpha_k k=\infty,\qquad
\sum_{k\ge1}\alpha_k|\log\alpha_k|<\infty,\qquad
-\log(v\beta_k/(m\alpha_k))=k\log2+\log(m\alpha_k/v).
$$

The conditional absolute first log moments are uniform at baseline. Changing one block at a fixed $n$ preserves the divergence on the positive spectra because the changed block still has finite absolute log moment.


## 4. Arbitrary concentration with the channel fixed

**Theorem 4.1 (Prescribed mass at zero).** For the pair $(\rho_+,\sigma_n^{(c)})$ of §3 and its limit $(\rho_+,\sigma)$, denote the losses by $\Lambda_n^{(c)},\Lambda_*$. For every $c>0$ and every fixed $h>0$ the shifted losses converge to $\Lambda_*(h)$, but the full losses converge to $\Lambda_*+c$, with $0<\Lambda_*<\infty$. The lower boundary and resolvent measures converge weakly to the baseline measures plus $c\delta_0$. After pushing the new block's lower boundary measure to $u=L_nt$, its density converges in $L^1$ to $c(1-\cos u)/(\pi u^2)$.

*Proof of the loss formula.* On an occupied diagonal block the scale is $\tau_k=v\beta_k/(m\alpha_k)$ and the scalar phase cancels in the two boundary energies as in §2.2. The actual contribution to $d(s)$ is $u_k\tau_k^{-1}d_a(s/\tau_k)$ for $u_k=m\alpha_k$, where $d_a$ is the normalized local defect. This follows directly from the actual sector operators. In the integral make the substitution $s=\tau_k x$. The countable sum can be integrated by Tonelli since each local defect is nonnegative. The integrated normalized loss is

$$
C(a)=D(R_+\|S_a)-D(r_+\|I_2/2)+d_B .
$$

This follows from finite entropy on the block, the product modular laws and the entropy formula in Theorem 1.1. The two matching terms from the source kernel cancel for every $s$. Therefore

$$
\begin{aligned}
\Lambda_*&=mC(a_*),\\
\Lambda_n^{(c)}-\Lambda_*&=u_n[C(a_n)-C(a_*)]\\
 &=c+u_n(1-w)\log\frac{1-a_*}{1-a_n}.                        \tag{7}
\end{aligned}
$$

In the last line the Bell term is $u_n w\log(a_*/a_n)=c$, and the other Bell eigenvalues give the displayed correction. In particular
$0\le c-(\Lambda_n^{(c)}-\Lambda_*)\le u_n(1-w)\log(8/3)$ at finite $n$. Matrix data processing and $d_B>0$ give positivity of $\Lambda_*$. Fixed-shift convergence follows from Theorem 2.1 and dominated convergence on $[h,\infty)$. Thus the two iterated limits are

$$
\lim_{h\downarrow0}\lim_{n\to\infty}\Lambda_n^{(c)}(h)=\Lambda_*,
\qquad
\lim_{n\to\infty}\lim_{h\downarrow0}\Lambda_n^{(c)}(h)=\Lambda_*+c.     \tag{8}
$$

*Proof of the lower boundary profile.* Write $e_{j,a}(t)$ for the normalized block energies. They are bounded by four. The weighted upper difference has $L^1$ norm at most $8u_n$. At the lower boundary use the isometry $U_0$ on the block. The output orbit is within $O(|t|)$ of its initial vector for $|t|\le1$, uniformly in $a$, by the two fixed retained ratios. The erased orbit differs from its initial vector by $O(|t|)$ by its log second moment. The qubit input orbit is $S_{a_n}^{-it}\sqrt{R_+}R_+^{it}$. Uniformly in $n$ it differs by $O(|t|)$ in Hilbert–Schmidt norm from

$$
[e^{itL_n}P+(I_4-P)]\sqrt{R_+},
$$

since $\log((1-a_n)/3)$ is bounded and $R_+$ is fixed and strictly positive. The common $\varphi_A$ orbit at its state vector is constant. In the dilation the output orbit starts at the input source vector with auxiliary part zero, so at $t=u/L_n$ the limiting squared displacement is

$$
e_{0,a_n}(u/L_n)\longrightarrow |e^{iu}-1|^2\,\operatorname{Tr}(R_+P)
                                     =2w(1-\cos u).
$$

For $|u|\le1$ the difference is $O(|u|)$ in norm using the same estimates and $|e^{iu}-1|\le |u|$. For $|u|>1$ use $e_{0,a_n}\le4$. This gives $e_{0,a_n}(u/L_n)\le C\min(u^2,1)$ for sufficiently large $n$ and all $u$. The Schwarz term is included in the dilation. In fact, writing $r_0,r_1$ for the entries of $r_+$ and $z_j=((1/2)/r_j)^{-it}$, the squared lower Schwarz correction equals $(1-\theta^2)|z_0-z_1|^2/4$. Each row of the diagonal depolarizing transition averages the two phases with weights $(1\pm\theta)/2$, and the variance in each row is this same expression. It is positive whenever the phases differ.

The pushed-forward density and the two normalization limits are

$$
g_n(u)=\frac{u_n}{L_n}\,w_0(u/L_n)e_{0,a_n}(u/L_n),\qquad
u_n L_n=\frac{c}{w}-u_n\log a_*\longrightarrow \frac{c}{w},\qquad
\frac{w_0(u/L_n)}{L_n^2}\longrightarrow\frac{1}{2\pi u^2}\quad(u\ne0).
$$

The factor $w$ cancels against the Bell energy. The bound $w_0(t)\le1/(2\pi t^2)$ gives an integrable majorant proportional to $\min(1,u^{-2})$. Thus $g_n$ converges in $L^1$ to $g(u)=c(1-\cos u)/(\pi u^2)$, with continuous value $c/(2\pi)$ at zero. The square of the absolute Fourier transform of $\mathbf 1_{[0,1]}$ is $2(1-\cos u)/u^2$, so Plancherel gives total mass $c$ on the whole line. The old block's weighted lower measure has total mass at most $u_n C(a_*)\to0$. For a bounded continuous test in the original coordinate, testing the new block gives $\int \psi(u/L_n)g_n(u)\,du\to c\psi(0)$. Hence the limit has the stated atom and fails (3).

*Proof on the resolvent scale.* Theorem 2.1 and (7) already identify the weak resolvent limit. The new block also has an explicit profile. For $\tau_n=v\beta_n/u_n$ use $x=-\log(s/\tau_n)/L_n$. With $y=e^{-L_n x}$ the pushed-forward density of the new block is

$$
u_n L_n\left(\int\frac{y}{y+\lambda}\,d\mu_{a_n}^{\rm in}(\lambda)
                 -\int\frac{y}{y+\lambda}\,d\mu^{\rm out}(\lambda)\right),
$$

where the measures are the normalized laws of the positive relative operators, before taking logs. For $x<0$ both expectations tend to one. For $0<x<1$, the input expectation tends to $w$ from the two exceptional atoms proportional to $a_n$, multiplied by the fixed strictly positive spectral variable of $C_B$. All other input terms and all output terms tend to zero. For $x>1$ both expectations tend to zero. Each spectral expectation admits dominated convergence since its integrand lies in $[0,1]$. The densities are nonnegative and their masses $u_n C(a_n)$ tend to $c$. Scheffé's lemma gives $L^1$ convergence on the $x$-line to $c\,\mathbf 1_{(0,1)}(x)$. The old block has mass $u_n C(a_*)\to0$, and $\tau_ne^{-L_nx}\to0$ for $0<x<1$. This gives the same $c\delta_0$ on the closed resolvent half-line. $\square$

## 5. One expectation chain and two moving cutoffs

**Proposition 5.1 (Exact finite-cutoff loss and failure of uniqueness of the limit).** On each side let $H_K$ be the number projection retaining $s,t,1,\ldots,K$. Write $\mathcal D_M=M_4\bar\otimes A_0\bar\otimes B_0$ and $\mathcal D_N=M_2\bar\otimes A_0$ for the respective local side algebras. The increasing cutoff algebras have the form $(M_{K+2}\bar\otimes\mathcal D)\oplus\mathcal D$ with $\mathcal D$ the local side algebra. They have normal compatible conditional expectations intertwining (4), and their union is strong* dense in the ambient algebra. Denote by $\Lambda^{(c)}_{n,K}$ the common-shift loss of the actual restricted pair and the stage channel $T$ restricted to the retained cutoff algebra. Then

$$
\Lambda^{(c)}_{n,K}-\Lambda_*=
\begin{cases}
 c+u_n(1-w)\log\big((1-a_*)/(1-a_n)\big), & n\le K,\\
 m\alpha_{>K}\,[C(\bar a)-C(a_*)], & n>K,
\end{cases}                                                  \tag{9}
$$

where $\alpha_{>K}=1/(K+1)$ and $\bar a=(1-b)a_*+ba_n$ with $b=2^{K-n}$ in the second case. Thus $K_n=n$ gives $\Lambda_*+c$ and $K_n=n-1$ gives $\Lambda_*$. For any integer cutoffs $K_n\to\infty$ these are the limits along the corresponding infinite subsequences $n\le K_n$ and $n>K_n$.

*Proof.* Let $\beta_{>K}=\sum_{k>K}\beta_k=2^{-K}$. The expectation keeps $H_K xH_K$ with all its matrix entries, removes the head–tail entries, and takes the normalized diagonal $\beta$-average in the tail. On the tail algebra it acts as

$$
x\longmapsto I_{\ell^2(k>K)}\otimes
               \frac{\sum_{k>K}\beta_k x_{kk}}{\beta_{>K}} .
$$

The weighted slice is normal UCP, and the full map fixes its range and is bimodular over it. The expectations at nested cutoffs compose in either order to the coarser one, because the finer one preserves the coarse tail mean and the coarse range is inside the finer range. Since $H_K x H_K\to x$ strongly*, the union is strong* dense. Intertwining holds on every matrix entry and under the tail slice because $T$ acts on the local coordinates alone. In particular this is a shared chain for a single ambient channel. Both summands remain type III.

The states restrict diagonally across the individual head blocks and the tail. The exact desired reduction is the block calculation of §3.3, also in the full head matrix algebra. The baseline tail has the same conditional states as the baseline head blocks numbered $k\ge1$. The reference output is fixed at each cutoff. If $n\le K$, the changed block is present with its original weight, giving the exact expression (7). If $n>K$, the source tail still has its conditional source matrix $R_+$ and the reference tail has matrix $S_{\bar a}$ by the linear dependence on $a$. The reference weight of block $n$ relative to the tail is $b=\beta_n/\beta_{>K}\le1/2$. Thus $\bar a\in[a_*/2,a_*]$ and the second line of (9) is bounded in absolute value by a constant times $m/(K+1)$ by continuity of $C$. This proves the two limits. The supports for the incomparable pair are the projections in (6) in each cutoff algebra. Its ordinary Araki entropies remain infinite because of the branch outside the reference support. $\square$

**Corollary 5.2 (Co-infinite entropies on a common-support corner).** On the same algebras and channel, place all masses on $k\ge1$ by setting $m=v=1$ and keeping all occupied conditional states as before. Then $p=e=1-\widehat F_s-\widehat F_t$ and $q=f=1-F_s-F_t$. The sources and references are faithful on these common corners and both full Araki entropies are infinite for each $n$ and at the limit by the positive-sector divergence of §3.3. Both actual kernel atom weights are zero. At any finite number cutoff the two ordinary Araki entropies are finite. Their differences along $K_n=n$ and $K_n=n-1$ converge to $\Lambda_*+c$ and $\Lambda_*$.

*Proof.* Formula (9) still applies with $m=v=1$. At a finite cutoff the finitely many occupied flag weights are positive and the relative logs have finite absolute means because all conditional matrices are faithful and the $B_0$ contribution has finite second log moment. The ordinary difference agrees with the intrinsic loss by Theorem 1.1. The two-stage algebras still contain the type III side factors. $\square$

## 6. Exact decision risks on the local algebras

**Proposition 6.1 (Helstrom gap for the retained observer).** Give the source hypotheses $\rho_\pm$ equal prior probability. Optimize effects over all of $M$ for the two-interval observer and all of $N$ for the observer of the outputs $\Phi\rho_\pm$. The optimal errors are

$$
\operatorname{err}_M=\frac12-\frac m8,\qquad
\operatorname{err}_N=\frac12-\frac{m\theta}{8},\qquad
\operatorname{err}_N-\operatorname{err}_M=\frac m{16}\quad(\theta=1/2). \tag{10}
$$

They are also the exact risks at every common cutoff, and the common-support version has $m=1$. A common normal channel reconstructing both outputs as $\nu_\pm$ has average predual error at least $m(1-\theta)/4$.

*Proof.* The normal Jordan decomposition of the state difference gives the optimal error $1/2-\|\omega_+-\omega_-\|/4$, attained by the positive support effect. Here $R_+-R_-=\operatorname{diag}(1/4,0,-1/4,0)$ with trace norm $1/2$. The retained difference is $\theta Z/4$ with trace norm $\theta/2$. Tensoring the common side states preserves the norms because the Jordan parts keep their orthogonal supports. Contributions from disjoint number blocks add, while $s$ is common and $t$ is null for both sources. Thus the two predual norms are $m/2$ and $m\theta/2$. The effects $|00\rangle\langle00|$ and $|0\rangle\langle0|$ on each occupied common number block attain the corresponding positive masses. Those effects are constant across the tail, so they belong to every cutoff and attain the same risks there. Finally use
$\|\rho_+-\rho_-\|\le\|\rho_+-\nu_+\|+\|\rho_--\nu_-\|+\|\Phi\rho_+-\Phi\rho_-\|$
by the triangle inequality and predual contractivity of reconstruction. The regulator tuning in §4 is for $\rho_+$, whereas the binary risks use both fixed hypotheses. With plain restriction, $\theta=1$, the loss construction persists and this pair has zero decision gap. $\square$

**Proposition 6.2 (Stability of reference-corner Petz reconstruction).** On the actual reference corner use the ordinary normal Petz adjoint for the reference $\sigma_n^{(c)}$ or $\sigma$. Extend its reconstruction in the incomparable-support case by preparing the common source-conditional state on $s$ from the mass of $1-f$. For each retained hypothesis the Petz-reconstructed full state changes in predual norm by at most $2u_n$ under the regulator. This bound also holds for each fixed modular rotation or fixed probability mixture of these maps. Thus the equal-prior error for testing an original hypothesis against its own reconstruction varies by at most $u_n/2$.

*Proof.* The corner map is the compression of (4) from $fNf$ to $eMe$, where the reference supports are faithful for the respective references and $T(f)=e$. On a block $k\ge1$, the recovered qubit density from a retained density $r$ is

$$
K_a(r)=S_a^{1/2}T_0(2r)S_a^{1/2}.
$$

The symmetric KMS pairing gives this formula from the retained reference $I_2/2$. The $A_0$ part passes through and the $B_0$ part prepares $\chi_B$, by splitting that pairing on elementary tensors. The number projections are in the reference centralizers, and $T$ carries them multiplicatively. Their diagonal pinchings reduce the reference Tomita maps, hence the KMS pairing with diagonal retained states sees only the diagonal input blocks. The common reference block weight $v\beta_k$ cancels in the block adjoint. This identifies the recovered diagonal states by normality. The normalized recovered block has trace one since $\operatorname{Tr}(S_a T_0(2r))=\operatorname{Tr}r$. The extension off $f$ is normal UCP in the Heisenberg direction by summing the corner map with scalar evaluation on $s$ times $1-f$. It is common to both hypotheses. Only branch $n$ changes, with weight $u_n$, and the predual distance between any two normalized states is at most two. Modular rotations fix the number projections and preserve the block weights. Integrating a fixed probability mixture preserves the bound by convexity. Apply the Helstrom formula and the triangle inequality to get $u_n/2$. [Faulkner–Hollands, symmetric KMS pairing, Eq. (12)](https://arxiv.org/html/2010.05513#S2.SS3) $\square$


## 7. Scope and provenance

**Yang's open scope.** Tai-Hsuan Yang's *Quantum data processing equality*, arXiv:2609.33815v2, uses faithful finite-dimensional density matrices in §II.1. Theorem II.1 gives the Umegaki relative entropy loss as a two-boundary Poisson integral with both Schwarz terms, a surface integral identity, and a comparison with rotated Petz recovery. In §V.3 Yang suggests that the finite-dimensional nonfaithful treatment should extend under $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$, and leaves its support conventions and limiting arguments to future work. The same section explicitly leaves the relative-entropy-loss identity for general von Neumann algebras and its scope in quantum field theory open. Theorem 1.1 here establishes the scalar two-boundary identity for the intrinsic common-shift loss under matched actual kernel masses, with ordinary entropy interpretation in its domain. The type III example establishes failure of uniform regulator removal from pointwise boundary convergence and a shared expectation chain. The general surface and measured-recovery extensions in Yang's setting are outside these claims. When both Araki entropies are infinite the loss in (1) is defined by the common shift, since the ordinary subtraction is undefined. [arXiv record](https://arxiv.org/abs/2609.33815) · [Theorem II.1](https://arxiv.org/html/2609.33815v2#S2.Thmtheorem1) · [§V.3](https://arxiv.org/html/2609.33815v2#S5.SS3)

**Relation to Theory PR #143.** *Normal Petz reference replacement on expected subalgebras* gives full-strip, loss and Petz-adjoint invariance for references lifted from a shared modularly invariant subalgebra passed in the multiplicative domain (Theorem 1.1). It classifies faithful references sharing the adjoint (Theorem 2.1), separates integrated and pointwise invariance (Proposition 3.1), and describes failure without the preserving expectation (Proposition 3.2). Its type III example retains a uniform conditional reference floor $2/5$ on the noisy qubit and preserves a positive finite loss with co-infinite entropies (Proposition 4.1). Here the perturbation changes a Bell eigenvalue outside the passed coordinates and makes it tend to zero, while both retained references coincide. Indeed equality of their ordinary reference-corner Petz adjoints would force equality of the two input references by the identity $(\Phi\sigma)P_{\sigma,T}=\sigma$ on the faithful reference corners. This distinguishes the present concentration mechanism from the protected replacements in #143. [Merged PR #143](https://github.com/the-omega-institute/trureturing-source-theories/pull/143) · [Pinned Theory volume](https://github.com/the-omega-institute/trureturing-source-theories/blob/3dbec1037b60c3e78a5d758de0f9e5920e9c9616/docs/develop/theory/PETZ_REFERENCE_REPLACEMENT_ON_EXPECTED_SUBALGEBRAS.md)

**Proof origin and verification.** The standard-form conventions, the split-net realization, the symmetric KMS pairing and Yang's finite-dimensional result are literature-attested in the references above. The supported identity, continuity criterion, Ising construction, and cutoff and testing formulas are derived in §§1–6 from the workspace proofs and the independent audit of 1 December 2026. The present volume was prepared from the corrected proof in the Theory volume format. The audit reviewed a submitted version, corrected the ambient split geometry, and checked the two scaling calculations and the local decision comparison. The completed focused GPT-6 Pro review independently checked the lower profile and moving cutoffs. Its normalization readback supplies the two corrections used in (7) and the rescaling in §4. The longer streamed request ended at the response-body boundary, so the focused retry is the review evidence. The finite arithmetic replay covers matrix and normalization checks. The general operator statements use the proofs in the body.

The primary source was read from the versioned arXiv TeX archive. The SHA-256 of revised_main.tex for v2, posted 4 October 2026, is 6b65764733b3836e0ae74c8ccddb35eed533b848be89355e0994d79e4e071b20. Theory #143 was read at merge 3dbec1037b60c3e78a5d758de0f9e5920e9c9616, 1 December 2026 at 07:35:36 UTC. [Yang v2 source](https://arxiv.org/src/2609.33815v2) · [Merged PR #143](https://github.com/the-omega-institute/trureturing-source-theories/pull/143)

| Workspace source | SHA-256 | Contribution |
| --- | --- | --- |
| yang-split-ising-independent-20261201/proof.txt | da220d3c85a8b3749cd7eab3639a9d4603784e07572fc758262e3e2c5a6b5c93 | Corrected basis for §§1–6 |
| yang-split-ising-independent-20261201/audit.txt | f152676bfa2fac4136cc46128d6bee7333ccb5725521fd6493b1c5879ae5fff0 | Independent audit of submitted manuscript digest c405903b90efa16d5a3bf4362d4e2411fd1c61fbda91e2df554a6d715dccf6a4, with the geometry correction and checks |
| yang-co-infinite-local-decision-20261201/focused-oracle-review.txt | 14ad2cd49a0c5c0e65334cae3f49d2b737941e9913c392da9269727c4d1c417b | Raw focused mass and cutoff review |
| yang-co-infinite-local-decision-20261201/focused-oracle-normalization.txt | d1127251f0820a8a80c4e12ffd86f36d699c35640dc22cefa510d8737f3ea83f | Readback correcting the factor $w$ and exact finite-$n$ excess |
| petz-nonfaithful-reference-strip.proof.txt | d6dce7742ad9b1c6ddd45cccf6ac1eb8872721ecf3f6009e4aabaf7fcca88990 | Earlier support and Mellin analysis |
| petz-matched-zero-atom-regulator-independence.proof.txt | 7de7ea5de54e97b2cb2ca0acba6a1a34e8dc7939e25e841ffe6618beffbe722e | Earlier matched-zero-atom regulator analysis |

## 追加锚（本行以下为增补区）


## 8. The same split channel and its actual cutoff states

The two moving cutoffs in Proposition 5.1 give different limits of the co-infinite loss. This appendix computes the experiments carried by those same cutoffs. The source-sign decision problem on each side of the channel is equivalent at either cutoff. When the hypotheses are two different reference strengths, the joint observations have equal one-copy risks at equal priors and strictly different risks at every larger copy number. The limiting risks occur at different sample sizes. The joint cutoff loss, the three decision problems, and the tensor loss below all use the same physical realization. [Pinned Theory #153, §§1–7](https://github.com/the-omega-institute/trureturing-source-theories/blob/8bcd87bb597ed2aad9a8bbe16631e9114f83bb83/docs/develop/theory/YANG_FIXED_CHANNEL_SPLIT_ISING.md)

### 8.1 Ambient inclusion and local observables

Take intervals $I_A,I_B$ with disjoint closures in the vacuum Ising net. The multiplication isomorphism identifies $M=A_{\rm loc}\vee B_{\rm loc}$ with $A_{\rm loc}\bar\otimes B_{\rm loc}$, where $A_{\rm loc}=\mathcal A(I_A)$ and $B_{\rm loc}=\mathcal A(I_B)$ are type $\mathrm{III}_1$. The intermediate type I factor is in the ambient inclusion $A_{\rm loc}\subset B_{\rm loc}'$. In split representation coordinates this is $A_{\rm loc}\otimes1\subset B(H_A)\otimes1\subset(1\otimes B_{\rm loc})'$. An intermediate type I factor inside the join would admit a normal expectation onto $A_{\rm loc}$ by restricting a slice expectation. By normality and unitality it would have a rank-one projection with nonzero expectation. A nonzero spectral projection of that expectation above some $\epsilon>0$ contains infinitely many nonzero orthogonal subprojections $e_j$. Writing the rank-one projection as $|v\rangle\langle v|$, bimodularity gives $\epsilon\le\|E(e_j|v\rangle\langle v|e_j)\|\le\|e_j v\|^2$. Summing contradicts $\|v\|=1$. [Kawahigashi–Longo, §2.1 and Corollary 3.4](https://arxiv.org/html/math-ph/0201015#S3.Thmtheorem4) · [Kawahigashi–Longo–Müger, §§1–2](https://arxiv.org/abs/math/9903104)

Use the internal number and qubit units of Proposition 3.1. In the retained algebra $N=A_{\rm loc}$ they give $B(\ell^2(\{s,t,1,2,\ldots\}))\bar\otimes M_2^A\bar\otimes A_0$, and on the other interval they give $B_{\rm loc}=M_2^B\bar\otimes B_0$. The nonzero remainder corners $A_0,B_0$ are type $\mathrm{III}_1$. The Heisenberg channel $T:N\to M$ acts by $\mathrm{id}\bar\otimes D_\theta\bar\otimes\mathrm{id}$ followed by tensoring with $1_{B_{\rm loc}}$, where $D_\theta(x)=\theta x+(1-\theta)\operatorname{Tr}(x)I_2/2$ and $\theta=1/2$. Write $\Phi=T_*$. Its number units are in the multiplicative domain. If $e_{ij}$ and $f_{ij}$ are the respective local qubit matrix units, the Bell projection is $P=\frac12\sum_{i,j=0}^1 e_{ij}f_{ij}$. The matrix-unit relations give $P^2=P=P^\ast$ and the two partial traces are $I_2/2$. Consequently the number-flag Bell effects are projections in the actual joint algebra. Their observation assumes joint access to both intervals. An optimum using operations separately localized in the two intervals would require a separate analysis. The vacuum representation provides the split geometry and the hypotheses are normal states of its local algebras.

### 8.2 Restrictions, supports and common expectations

Fix $0<m,v<1$, or take the common-support choice $m=v=1$. For $k\ge1$ let $\alpha_k=1/[k(k+1)]$ and $\beta_k=2^{-k}$. The number-diagonal sources $\rho_\pm$ have masses $m\alpha_k$ with qubit and remainder states $R_\pm\otimes\varphi_A\otimes\varphi_B$, and mass $1-m$ on $s$ with a common faithful conditional state. The baseline reference $\sigma$ has masses $v\beta_k$ with conditionals $S_{a_\ast}\otimes\varphi_A\otimes\chi_B$ and mass $1-v$ on $t$ with a fixed faithful conditional state. Unspecified masses vanish. With $Z=\operatorname{diag}(1,-1)$ the qubit matrices and their retained images are

$$
\begin{aligned}
R_\pm &= \tfrac14[I_4\pm (Z\otimes Z+Z\otimes I_2)/4],
& r_\pm &= \tfrac12(I_2\pm\theta Z/4),\\
S_a &= aP+(1-a)(I_4-P)/3,
& \Phi(S_a)\big|_{\rm qubit} &= I_2/2,\qquad a_\ast=5/8 .
\end{aligned}
$$

Let $u_n=m\alpha_n$, $b_n=v\beta_n$, $w_\pm=\operatorname{Tr}(R_\pm P)$ and $w=w_+=5/16$. The reference $\sigma_n^{(c)}$ for finite $c\ge0$ replaces only the $n$-th qubit density by $S_{a_n(c)}$, where

$$
a_n(c)=a_\ast \exp[-c/(u_n w)].
$$

In particular $\sigma_n^{(0)}=\sigma$, $\|\sigma_n^{(c)}-\sigma\|=2b_n|a_n(c)-a_\ast|$, and $\Phi\sigma_n^{(c)}=\Phi\sigma$ exactly. Write $F_j$ for the number projections on $N$ and $\widehat F_j=T(F_j)$ on $M$. A positive operator of expectation zero has zero compression to every occupied flag by faithfulness of its conditional state. Its square root then kills each such flag. This gives the joint supports $p=1-\widehat F_t$, $e=1-\widehat F_s$ for the incomparable-support choice, and $p=e=1-\widehat F_s-\widehat F_t$ for the common-support choice. On $N$ use the same formulas with unhatted projections, denoting the supports by $q,f$. The retained conditionals are faithful because $D_\theta\ge\theta\,\mathrm{id}$ in completely positive order. The matched positive spectral mass is $\rho_\pm(e)=(\Phi\rho_\pm)(f)=m$.

Let $H_K$ keep $s,t,1,\ldots,K$, for $K\ge0$. The number algebra at stage $K$ is $B(H_K\ell^2)\oplus\mathbb C(1-H_K)$. Tensor it with the full qubit and type III remainder algebras on each side, writing $M_K,N_K$ for the resulting algebras. The $\beta$-weighted normal tail slice uses weights $\beta_k/\beta_{>K}$ for $k>K$, where $\beta_{>K}=2^{-K}$. Keeping the full head compression and applying that slice on the tail gives a normal conditional expectation on each side. The expectations compose to the coarser expectation in both orders by nesting and preservation of the tail mean. They intertwine $T$, which acts only in the local side coordinates. The stages have strong* dense union by head compression. The actual restrictions of the states to the cutoff algebras sum each state's own tail weights and conditionals. In particular the source tail has mass $m/(K+1)$ with qubits $R_\pm$. The reference tail has mass $v2^{-K}$ and its qubit density pools the $S_a$ by their affine dependence on $a$. These stages retain type III factors even at finite $K$, as well as the full head off-diagonal matrix units. The same support projections belong to every cutoff and are the actual restricted supports.

The exceptional observed reference block has reference mass $r$ and conditional Bell probability $x(c)$ given by

$$
(r,x(c))=
\begin{cases}
(b_n,a_n(c)), & K\ge n,\\
(v2^{-K},\ a_\ast+2^{K-n}(a_n(c)-a_\ast)), & K<n .
\end{cases}                                                     \tag{8}
$$

In particular the resolved cutoff $K=n$ isolates flag $n$, while the merged cutoff $K=n-1$ has $r=2b_n$ and $x=(a_\ast+a_n(c))/2$. At any fixed stage the retained reference law is independent of $c$. Between stages its flag alphabets differ, and the two constant experiments are equivalent by normal preparation.

Finite strengths keep every $S_{a_n(c)}$ faithful. Taking $a_n=0$ at a fixed resolved stage would instead remove $\widehat F_nP$ from the reference support on $M$, without changing the retained support. For $\rho_\pm$ it would increase the input kernel mass by $u_n w_\pm$ and give the logarithmically divergent loss of Theorem 1.1. At the merged stage the baseline half of the pooled tail keeps it faithful. All results here use finite strengths.

## 9. Simultaneous cutoff losses and both boundary profiles

**Theorem 9.1 (Loss and zero-angle concentration for both source signs).** At a common normalized number flag define

$$
C_\pm(a)=D(R_\pm\|S_a)-D(r_\pm\|I_2/2)+d_B,\qquad
d_B=D(\varphi_B\|\chi_B)>0,\qquad \Lambda_{\pm,\ast}=m C_\pm(a_\ast).
$$

The actual common-shift loss under the stage channel is denoted $\Lambda_{\pm,n,K}(c)$. With $w_-=3/16$, the exact excesses over $\Lambda_{\pm,\ast}$ are

$$
\begin{aligned}
\Lambda_{\pm,n,n}(c)-\Lambda_{\pm,\ast}
 &= (w_\pm/w)c+
     u_n(1-w_\pm)\log\frac{1-a_\ast}{1-a_n(c)},\\
\Lambda_{\pm,n,n-1}(c)-\Lambda_{\pm,\ast}
 &= \frac mn\left[C_\pm\!\left(\frac{a_\ast+a_n(c)}2\right)-C_\pm(a_\ast)\right].
\end{aligned}                                                     \tag{9}
$$

The first identity also holds in the ambient algebra. For fixed $c$, the excesses converge to $(w_\pm/w)c$ and zero. In the resolved sequence the lower Mellin and resolvent measures converge weakly to the respective baseline measures plus $(w_\pm/w)c\,\delta_0$. In the merged sequence the same measures tend in $L^1$ to baseline. The upper densities converge in $L^1$ at both cutoffs. The added mass for the identical regulator is $c$ against $\rho_+$ and $3c/5$ against $\rho_-$.

*Proof.* In the actual standard forms the positive projections are $eJ_MpJ_M$ and $fJ_NqJ_N$, with the stage conjugations used at each cutoff. Both resolvents have zero-atom term $(1-m)/s$ at shift $s>0$, so it cancels before integration. The number diagonal sectors reduce the Tomita operators and the comparison maps by §3.3. Equivalently, the projection $\sum_j\widehat F_j J_M\widehat F_j J_M$ implements number pinching on the source and reference cores and commutes there with the relative Tomita map $x\xi_\rho\mapsto p x^\ast\xi_\sigma$. It commutes with conjugation and preserves the zero extension on the source-core orthogonal complement. The stage tail is one projection for this argument. Number bimodularity intertwines the corresponding sectors on both sides.

On a common block of weights $u_j,v_j>0$, both normalized relative operators get the factor $\tau_j=v_j/u_j$ by rescaling the Tomita vectors. The physical resolvent defect is $u_j/\tau_j$ times the normalized defect at $s/\tau_j$, and the phases $\tau_j^{-it}$ cancel on each Mellin edge. The input normalized operator has qubit factor $L_{S_a}R_{R_\pm^{-1}}$ and the independent $(\chi_B,\varphi_B)$ relative operator on the erased $B_0$. The retained operator has qubit factor $L_{I_2/2}R_{r_\pm^{-1}}$. The common $A_0$ factor has modular law concentrated at eigenvalue one at its source vector. The fixed commutant tilt of §3 has $\varphi_B/3\le\chi_B\le3\varphi_B$. The first spectral moment on $\xi_{\varphi_B}$ is one, and the inverse moment is bounded by three by the form comparison with $\Delta_{\varphi_B,\varphi_B}/3$ and the shifted resolvent inequality. Thus the relative log law has finite second moment. Strict Jensen for $-\log$ gives $d_B>0$ because equality would fix the source vector under the relative half power and hence give $\chi_B=\varphi_B$. [Hiai, §12.1](https://arxiv.org/html/2004.02383#S12.SS1)

At finite $a>0$ the normalized log laws are integrable and the block loss is $C_\pm(a)$. Nonnegativity of each block resolvent defect allows the block integrals to be summed by Tonelli before subtracting any global log integrals. The variable part of the loss is $-w_\pm\log a-(1-w_\pm)\log[(1-a)/3]$. The diagonal entries of $R_+$ are $(3/8,1/4,1/8,1/4)$ and $R_-$ swaps the first and third. The Bell projection averages the first and fourth entries, giving $5/16$ and $3/16$. The exceptional source mass is $u_n$ when resolved and $m/n$ when merged, which yields (9). The logarithmic correction on the first line is nonpositive and $O(u_n)$, and the full finite-$n$ excess can be negative for small positive $c$ since $C_\pm'(a_\ast)>0$. On the merged path the argument belongs to $[a_\ast/2,a_\ast]$, where $C_\pm$ is bounded.

At a finite cutoff the positive-sector log integrals are finite on each side. For incomparable supports the ordinary Araki entropies are infinite even there because of the $s$ branch. For $m=v=1$ the cutoff states are faithful in their common corners and their finite ordinary entropy differences equal (9) plus the baseline. In the ambient algebras the positive-spectrum log divergence follows from $-\log(v\beta_j/(m\alpha_j))=j\log 2+\log(m\alpha_j/v)$, $\sum_j\alpha_j j=\infty$, and $\sum_j\alpha_j|\log\alpha_j|<\infty$. The normalized log means are bounded at baseline and only one block changes at fixed $(n,c)$. This proves divergence on the positive sector on both sides in both support choices. In the ambient common-support case the ordinary subtraction is undefined, while the common-shift definition gives the finite loss. Discarding the type III sides would discard $d_B$.

For the resolved profile take $c>0$ and set $\ell_n=-\log a_n(c)$, so $u_nw\ell_n\to c$. In the lower isometric dilation of Theorem 1.1 the unit retained source vector maps to the embedded unit input source vector at time zero. Its normalized retained orbit has an $O(|t|)$ increment, as does the erased side input orbit by the second log moment. The qubit orbit is $S_a^{-it}\sqrt{R_\pm}R_\pm^{it}$. At $a=a_n(c)$ it equals $[e^{it\ell_n}P+1-P]\sqrt{R_\pm}+O(|t|)$ for $|t|\le1$, with uniform error since the complementary eigenvalue stays bounded away from zero. It follows that the normalized lower energy $e_{0,\pm,a_n(c)}(z/\ell_n)$ tends to $2w_\pm(1-\cos z)$ and is bounded by a constant times $\min(z^2,1)$. This uses the dilated norm and includes the lower Schwarz defect. Since $w_0(t)\le 1/(2\pi t^2)$, the new block's lower measure pushed to $z=\ell_nt$ has density $(u_n/\ell_n)w_0(z/\ell_n)e_{0,\pm,a_n(c)}(z/\ell_n)$ converging in $L^1$ to

$$
\frac{(w_\pm/w)c(1-\cos z)}{\pi z^2}.
$$

The dominating function is a constant times $\min(1,z^{-2})$, and the integral of $(1-\cos z)/z^2$ is $\pi$. The upper block densities have mass at most $4u_n$ on either path since the normalized upper energy is bounded by four and $\int w_1=1$.

For the new block's resolvent measure keep the physical scale $\tau_n=b_n/u_n$ and push to $x=-\log(s/\tau_n)/\ell_n$. Its density is $u_n\ell_n$ times the input-minus-output expectation of $y/(y+\lambda)$ in the normalized positive laws at $y=e^{-\ell_n x}$. For $x<0$ both expectations tend to one. For $0<x<1$ only the input qubit branch proportional to $a_n(c)$ survives in the difference, with weight $w_\pm$ and a fixed strictly positive side variable. For $x>1$ both expectations tend to zero. Bounded convergence in the conditional laws proves these limits. The densities are nonnegative and their integrals $u_n C_\pm(a_n(c))$ tend to $(w_\pm/w)c$. Scheffé's lemma gives $L^1$ convergence to $(w_\pm/w)c\,\mathbf 1_{(0,1)}(x)$. On this support $s=\tau_n e^{-\ell_n x}\to0$, giving the claimed atom in the original closed half-line. The lower profile gives the atom at $t=0$ in the same way.

The baseline strip measures at every stage agree with ambient baseline, since all their normalized energies agree and the source weights sum to $m$. For the baseline resolvent the cutoff change is supported in the sum over replaced blocks and is bounded in $L^1$ by $2m C_\pm(a_\ast)/(K+1)$, the sum of the original and new tail masses as measures. A baseline $n$ block contributes only $O(u_n)$ to each measure. The baseline and perturbed merged tail contributions are each bounded in mass by $(m/n)\sup_{[a_\ast/2,a_\ast]}C_\pm$, by Theorem 1.1. These estimates prove the assertions at both cutoffs. For the difference of two fixed strengths in the order $c_1$ minus $c_0$, the weak limits of the signed measure differences are $(w_\pm/w)(c_1-c_0)\delta_0$ at the resolved cutoff and zero at the merged cutoff. At $c=0$ there is only the baseline. $\square$

### 9.2 Fixed-algebra formulation of the cutoffs

Lift the restrictions by the expectations of §8.2. On each tail flag $k>K$, the lifted source and reference weights are their respective restricted tail weights times $\beta_k/\beta_{>K}$. All tail conditionals are the corresponding pooled conditionals. The mass ratio is therefore constant on the tail, equal to the cutoff mass ratio. Summing the lifted tail defects recovers the stage defect at every shift, with the same physical scale, and similarly recovers both strip measures and the kernel terms. The lifts retain the actual supports. The source lift differs from the original by at most $2m/(K+1)$ in predual norm, and the reference lift differs from baseline by at most $2b_n|a_n(c)-a_\ast|$ since the expectation preserves baseline and is contractive. The lift of the pulled-back state agrees with the pullback of the lift by intertwining. This verifies the fixed-algebra hypotheses of Theorem 2.1 along both moving cutoffs. In particular pointwise convergence at fixed resolvent shift and away from the lower singularity allows the loss of tightness in Theorem 9.1. The escaping centered log moment on the Bell branch is $u_n w_\pm\ell_n\to(w_\pm/w)c$.

## 10. Exact collective decisions on the joint and retained algebras

**Lemma 10.1 (Normal reduction to a finite experiment).** Suppose orthogonal projections $(E_i)$ sum to one, and a family of normal states is $\omega_h=\sum_i p_h(i)\eta_i$ for fixed normal states $\eta_i$ carried by $E_i$. Measuring $(E_i)$ and normally preparing $(\eta_i)$ implement both directions of statistical equivalence, also on any finite spatial tensor power. In particular the optimum over all collective POVMs equals the optimum over randomized rules on the classical product records.

*Proof.* A POVM $(B_a)$ on the algebra gives the classical rule $i\mapsto(\eta_i(B_a))_a$ with identical risks. Conversely such a rule gives the effects $\sum_i\eta_i(B_a)E_i$, or the analogous linear combination for any prescribed classical rule. Evaluation at fixed normal states and the embedding by the projections are normal completely positive maps. On the product use products of the projections and the normal conditional states, with the same argument for arbitrary collective POVMs. A grouping with parameter-independent within-cell probabilities is reversible by preparation of the corresponding mixture. A zero-probability cell can be omitted from the experiment. This reduction uses the full algebra, including the type III coordinates and head off-diagonal observables. Related sufficiency results for hypothesis testing are developed by Jenčová. [Quantum Hypothesis Testing and Sufficient Subalgebras](https://doi.org/10.1007/s11005-010-0398-0) · [Recoverability of quantum channels via hypothesis testing](https://arxiv.org/abs/2303.11707) $\square$

Write $B_j(k;x)=\binom jk x^k(1-x)^{j-k}$ for the binomial mass, and $H_j(x,y)=\frac12\sum_{k=0}^j\min\{B_j(k;x),B_j(k;y)\}$. The zero-trial law is a point mass at zero.

**Proposition 10.2 (The source-sign experiment is cutoff-invariant).** On each side of the channel the binary family indexed by $\rho_\pm$ gives equivalent normal experiments on the ambient algebra and every stage $K$, for all copy numbers $L\ge1$ and every prior. The exact equal-prior joint and retained errors are

$$
\sum_{j=0}^L B_L(j;m/2)H_j(3/4,1/4),\qquad
\sum_{j=0}^L B_L(j;m)H_j(1/2+\theta/8,1/2-\theta/8).
$$

*Proof.* In the joint algebra group the numeric qubit cells $00$, $10$, and everything else. The first two carry total probability $m/2$ for both signs, and the conditional probability of $00$ is $3/4$ for the plus state and $1/4$ for the minus state. The remaining qubit entries and the source state on $s$ agree. In the retained algebra group the numeric qubit cells $0$, $1$, and everything else. The first two carry mass $m$ and their conditional qubit-0 probabilities are $1/2\pm\theta/8$. Each of these partitions belongs to every stage and has fixed normal conditional preparations within each stage. In particular the number law within the sign-bearing cells is the same for both signs, with its own source tail sum. Lemma 10.1 gives equivalence and reduces the risks to the binomial count of sign-bearing records followed by the count of the first kind. The equal-prior rule is majority on those records with arbitrary randomization at a tie. At one copy the errors are $1/2-m/8$ and $1/2-m\theta/8$, with gap $m/16$. The equivalences apply to any regulator-dependent choice of finite $L$. $\square$

**Theorem 10.3 (Exact optimal collective effect and endpoint composite risk).** Fix $n,K$ and let $\sigma_c$ denote the joint restriction of $\sigma_n^{(c)}$. For two strengths $0\le c_0<c_1<\infty$, write $x_i=x(c_i)$ and use $r$ in (8). Let $Q$ be $\widehat F_n$ for $K\ge n$ and $\widehat F_{>K}$ for $K<n$. On the joint stage the projections $1-Q,QP,Q(1-P)$ give the laws

$$
(1-r,\ rx(c),\ r(1-x(c))).                                   \tag{10}
$$

On $L$ copies let $E_{j,k}$ be the sum of all product readout projections having $j$ visits to $Q$ and $k$ Bell successes. For class priors $\pi_0+\pi_1=1$, $\pi_i\ge0$, an optimal collective effect deciding class 0 is

$$
B_0=\sum_{j=0}^L\sum_{k=0}^j d_{j,k} E_{j,k},\qquad
d_{j,k}=
\begin{cases}
1,& \pi_0 B_j(k;x_0)>\pi_1 B_j(k;x_1),\\
0,& \pi_0 B_j(k;x_0)<\pi_1 B_j(k;x_1),\\
\gamma_{j,k}\in[0,1],& \text{at equality}.
\end{cases}                                                 \tag{11}
$$

Its optimal risk is

$$
E_\pi(L;r,x_0,x_1)=\sum_{j=0}^L B_L(j;r)
   \sum_{k=0}^j\min\{\pi_0 B_j(k;x_0),\ \pi_1 B_j(k;x_1)\}.    \tag{12}
$$

For class sets $I_0,I_1\subset[0,\infty)$ with attained finite endpoints $c_0=\max I_0<c_1=\min I_1$, the same effect solves

$$
\inf_{0\le B\le1}
\left[\pi_0\sup_{c\in I_0}\sigma_c^{\otimes L}(1-B)
      +\pi_1\sup_{c\in I_1}\sigma_c^{\otimes L}(B)\right]
=E_\pi(L;r,x_0,x_1).
$$

The test uses a single unknown strength per class, common to the $L$ copies. The retained optimum in both problems is $\min(\pi_0,\pi_1)$.

*Proof.* Conditional on either inside outcome of (10) the reference has fixed Bell density $P$ or $(1-P)/3$ and fixed side states. On the outside it has a common normal conditional state whenever the outside mass is positive. Lemma 10.1 therefore applies to all collective effects. The joint count law is $B_L(j;r)B_j(k;x(c))$. Within a count class the order is uniform, independently of $c$. On each product string the two weighted errors of a randomized rule add to at least the smaller weighted mass. The coefficient in (11) attains that lower bound, proving (12).

For the composite objective the endpoint pair lower-bounds every effect's risk. With positive priors and $j$ fixed, the likelihood ratio for class 0 increases in $k$ by the factor $x_0(1-x_1)/(x_1(1-x_0))>1$. Thus (11) is increasing in $k$ at each visit count, including any randomization at the threshold. Coupling the $j$ Bernoulli marks by common uniform variables makes the expectation of this decision probability increasing in $x(c)$. Since $x(c)$ decreases in $c$ and the visit law is common, the classwise worst errors occur at $c_0,c_1$. A zero prior gives a constant optimal decision. The retained states are equal within each stage, giving the stated retained optimum. $\square$

**Corollary 10.4 (Equal one-copy risk and strict loss from two copies onward).** At equal priors, the resolved and merged risks for the two reference strengths agree at $L=1$, where both equal $(1-b_n[a_n(c_0)-a_n(c_1)])/2$. For every $L\ge2$ the merged risk is strictly larger. This holds for the composite risks in Theorem 10.3 at equal priors as well.

*Proof.* The one-copy total variation is $r(x_0-x_1)$, the same at both cutoffs. At $K=n$ refine the sufficient observation to outside, $n+$, $n-$, tail$+$, tail$-$, where $+$ is a Bell success and the tail is $>n$. The laws have masses $(1-2b,ba_i,b(1-a_i),ba_\ast,b(1-a_\ast))$, with $b=b_n$ and $a_i=a_n(c_i)$. The coarse observation merges the matching Bell marks. In the fiber of the ordered coarse pair $(+,-)$, the fine strings $(n+,\mathrm{tail}-)$ and $(\mathrm{tail}+ ,n-)$ have signed mass differences $b^2(a_0-a_1)(1-a_\ast)>0$ and $-b^2(a_0-a_1)a_\ast<0$. Pad both strings, if needed, by $L-2$ common tail$+$ outcomes of positive mass. They still lie in the same coarse fiber and have strictly opposite signed differences. This works even if the outside mass vanishes. The triangle inequality is strict on this fiber, hence total variation strictly contracts. At equal priors the risk is half of one minus the variation. For general priors (12) uses weighted masses, which can already differ at one copy. For instance $b=1/8$, $a_0=1/7$, $a_1=1/29$, $\pi_0=1/4$ give resolved risk $101/406$ and merged risk $1/4$. $\square$

## 11. Sharp simultaneous rare-reference tests

**Theorem 11.1 (Resolved Poisson and merged Gaussian scales).** Fix strengths $0<c_0<c_1<\infty$. Put $A_n=a_n(c_0)$, $A'_n=a_n(c_1)$, $\Delta_n=A_n-A'_n$, and $q_\ast=a_\ast/2=5/16$. Let $L_n\ge1$ be an integer copy number, used at both cutoffs, and denote the respective optimal equal-prior risks by $E_f,E_c$. Then

$$
\begin{aligned}
L_n b_n A_n\to t\in[0,\infty]
 &\ \Longrightarrow\ E_f\to e^{-t}/2,\\
I_n=\frac{L_n(2b_n)(\Delta_n/2)^2}{q_n(1-q_n)}\to I\in[0,\infty],
\qquad q_n=(a_\ast+A'_n)/2
 &\ \Longrightarrow\ E_c\to G(-\sqrt I/2),
\end{aligned}                                                  \tag{13}
$$

where $G$ is the standard normal CDF, and both limits are zero at the infinite endpoint of their own scale. In the merged formula $I_n\sim (128/55)L_n b_n A_n^2$. In the resolved critical window $0<t<\infty$ the merged risk tends to $1/2$. In the merged critical window $0<I<\infty$ the resolved risk tends to zero. There is an intermediate window with $(E_f,E_c)\to(0,1/2)$ whenever $L_n b_n A_n\to\infty$ and $L_n b_n A_n^2\to0$.

*Proof.* Here $A_n\to0$ and $A'_n/A_n\to0$. At the resolved cutoff the one-record variation is $d=b_n\Delta_n$. The independent product of maximal one-record couplings shows that the product variation is at most $1-(1-d)^{L_n}$. The event of any Bell success gives the lower bound $(1-b_n A'_n)^{L_n}-(1-b_n A_n)^{L_n}$. Both tend to $1-e^{-t}$ for finite $t$ because $L_n b_n A'_n\to0$. For $t_n=L_n b_n A_n\to\infty$, decide $c_0$ when the success count is at least $t_n/2$. Under $c_0$ the count has variance at most $t_n$, and under $c_1$ its mean is $t_n A'_n/A_n$. Chebyshev and Markov bound the conditional errors by $4/t_n$ and $2A'_n/A_n$.

At the merged cutoff write $r_n=2b_n$ and $\delta_n=\Delta_n/2$. Its one-record affinity, the sum of the square roots of paired masses, is

$$
F_n=1-r_n+r_n\big[\sqrt{q_n(q_n+\delta_n)}
             +\sqrt{(1-q_n)(1-q_n-\delta_n)}\big].
$$

Uniform Taylor expansion on the interior probability interval yields $1-F_n=r_n\delta_n^2/[8q_n(1-q_n)]+O(r_n|\delta_n|^3)$. The product affinity is $F_n^{L_n}$. For any affinity $F$ the total variation is at most $\sqrt{1-F^2}$ by Cauchy–Schwarz and the equal-prior error is at most $F/2$ by the bound of the smaller mass by the geometric mean. These estimates prove the zero and infinite information limits.

For $0<I<\infty$ the log likelihood of $q_n+\delta_n$ against $q_n$ is zero on an outside record and is

$$
Y\log(1+\delta_n/q_n)+(1-Y)\log(1-\delta_n/(1-q_n))
$$

on a visit with mark $Y\in\{0,1\}$. Under the higher and lower rows the respective means are $\pm r_n\delta_n^2/[2q_n(1-q_n)]+O(r_n|\delta_n|^3)$. Squaring the leading score on a visit gives variance $r_n\delta_n^2/[q_n(1-q_n)]+O(r_n|\delta_n|^3)$ under both rows. The centered third absolute moment is $O(r_n|\delta_n|^3)$ since the uncentered observation is $O(|\delta_n|)$ on a visit and zero elsewhere. For fixed real $u$ the centered one-record characteristic function is $1-u^2\operatorname{Var}/2+O(|u|^3r_n|\delta_n|^3)$. Its $L_n$-th power tends to $e^{-u^2I/2}$ because $L_nr_n|\delta_n|^3\to0$, the individual variance tends to zero and the sum of variances tends to $I$. The two log likelihoods converge to normals with means $I/2,-I/2$ and variance $I$. Their sign is the optimal decision by (11), and the limits have zero mass at zero. Hence both conditional errors tend to $G(-\sqrt I/2)$. More generally, fixed positive unequal priors set the threshold $h=\log(\pi_1/\pi_0)$ and the limiting risk is $\pi_0G((h-I/2)/\sqrt I)+\pi_1G((-h-I/2)/\sqrt I)$.

Since $2q_\ast(1-q_\ast)=55/128$, these limits give (13) and the simultaneous comparisons. For example $L_n\sim(b_n A_n^{3/2})^{-1}$ realizes the intermediate window, and the ratio of the two sample scales is of order $A_n^{-1}$. For any unresolved cutoff $K<n$ the same merged likelihood proof uses $r_n=v2^{-K}$, $q_n=x(c_1)$ and $\delta_n=2^{K-n}\Delta_n$, with $q_\ast\le q_n\le a_\ast$ ensuring the uniform Taylor bounds. For $K\ge n$ the resolved experiment is exact. [Tsang, Poisson Quantum Information](https://doi.org/10.22331/q-2021-08-19-527) · [Le Cam, An Approximation Theorem for the Poisson Binomial Distribution](https://doi.org/10.2140/pjm.1960.10.1181) $\square$

**Proposition 11.2 (Fisher information at the cutoff).** With $a=a_n(c)$ and $x=(a_\ast+a)/2$, the respective one-copy Fisher informations for $c$ are

$$
\frac{b_n a}{(u_n w)^2(1-a)},\qquad
\frac{b_n a^2}{2(u_n w)^2x(1-x)}
$$

on the resolved and merged joint algebras. The retained information is zero.

*Proof.* By (10) the outside record has zero score and the visit information is $r(\partial_c x)^2/[x(1-x)]$. Substituting (8) proves the formulas. Equation (9) gives a resolved excess derivative tending to one for $\rho_+$ at each fixed $c>0$, while the merged derivative is $O(n a_n(c))$. The latter goes to zero at each fixed positive strength. At $c=0$ the derivative limits cannot be obtained from these fixed-positive-strength estimates. $\square$

**Proposition 11.3 (Baseline and local strength windows).** For $c_0=0<c_1$ and $L_n b_n\to\lambda<\infty$, the resolved risk tends to $e^{-\lambda a_\ast}/2$ and the merged risk tends to $\sum_{j\ge0}e^{-2\lambda}(2\lambda)^j H_j(a_\ast,q_\ast)/j!$. The merged limit is strictly larger for $\lambda>0$. Both risks tend to zero for $L_n b_n\to\infty$.

Fix instead $c_\ast>0$ and $h_0<h_1$ bounded and independent of $n$. For the two strengths $c_n(h_i)=c_\ast+u_n w h_i$, put $A_n=a_n(c_\ast)$. At $L_n b_n A_n\to t<\infty$ the resolved risk tends to half the overlap of $\operatorname{Pois}(te^{-h_0})$ and $\operatorname{Pois}(te^{-h_1})$. The merged Gaussian limit is (13) with $I_n\sim (128/55)L_n b_n A_n^2(e^{-h_0}-e^{-h_1})^2$. These nearby strengths give the same limiting excess against $\rho_+$.

*Proof.* In the baseline comparison the two resolved coupling bounds in Theorem 11.1 apply with $A_n=a_\ast$. On the merged side the visit count tends in total variation to $\operatorname{Pois}(2\lambda)$ and the two mark probabilities tend to $a_\ast,q_\ast$. The binomial laws converge at each fixed count, and tightness follows from the bounded visit mean, giving the displayed sum. For strictness, the resolved counts in $n$ and $>n$ converge to independent $\operatorname{Pois}(\lambda)$ counts by the joint multinomial generating function. Their conditional independent marks use probabilities $a_\ast,0$ in $n$ under the two hypotheses and $a_\ast$ on $>n$ under both. The signed masses of the two allocations in the fiber with one success and one failure have opposite nonzero signs when $\lambda>0$, as in Corollary 10.4. Merging the counts strictly contracts variation. If $L_n b_n\to\infty$, the fixed nonzero limiting differences of conditional mark probabilities yield one-copy affinity $1-\Theta(b_n)$ on each side, hence zero limiting risk.

In the local window the exact Bell probabilities are $A_ne^{-h_i}$. Keep the success indicator of each resolved record. Given no success, the conditional probability of a visit failure is $f(a)=b_n(1-a)/(1-b_n a)$ at parameter $a$. For $a,a'=O(A_n)$ these probabilities are comparable to $b_n$ and differ by $O(b_n A_n)$. Using $(\sqrt x-\sqrt y)^2\le(x-y)^2/\min(x,y)$ on both binary outcomes bounds one minus the conditional affinity by $O(b_n A_n^2)$. Simulating all failures from a common conditional law after the success readout gives a total variation error $O(\sqrt{L_n b_n A_n^2})$, by the product affinity bound, uniformly on bounded sets of $h$. This error tends to zero on the local resolved scale. The binomial success count tends in total variation to the indicated Poisson law, for instance by Le Cam's bound of order $L_n(b_n A_ne^{-h})^2$ followed by continuity in the Poisson parameter. This proves the resolved risk including its lower bound. For the merged limit substitute $\Delta_n=A_n(e^{-h_0}-e^{-h_1})$ into the likelihood proof of (13). In (9), $c_n(h_i)\to c_\ast$ and the correction is $O(u_n)$, giving the last assertion. $\square$

## 12. Product supports, intrinsic loss and comparison of experiments

**Theorem 12.1 (Exact tensor loss on the actual supports).** For either source sign, any finite strength and any integer $L\ge1$, the $L$-fold product states and stage channel have intrinsic loss

$$
\Lambda^{(L)}_{\pm,n,K}(c)
     = Lm^{L-1}\Lambda_{\pm,n,K}(c).                         \tag{14}
$$

The same identity holds in the ambient algebra with its ambient one-copy loss. The matched kernel masses are $1-m^L$. Conditioning to the common numeric branch yields $L\Lambda_{\pm,n,K}(c)/m$.

*Proof.* The product states have actual support projections $p^{\otimes L}$ and $e^{\otimes L}$, and similarly on the retained side. On the joint standard form the positive spectral projection is $e^{\otimes L} J_{M^{\bar\otimes L}} p^{\otimes L} J_{M^{\bar\otimes L}}$. Its source weight is $\rho_\pm(e)^L=m^L$, also the retained positive weight. In number coordinates a tuple with $t$ has zero source mass, while a source tuple with any $s$ has zero reference mass. It lies in the relative kernel and contributes the same term on each side. Consequently the kernel cancels at every positive shift.

On a common flag tuple $(j_1,\ldots,j_L)$ the diagonal relative operator is the tensor product of the normalized block operators scaled by $\prod_i(v_{j_i}/u_{j_i})$, by the relative Tomita product cores of §3.3. The corresponding source weight is $\prod_i u_{j_i}$. The product spectral law is the multiplicative pushforward of the conditional laws and has integrable log on this tuple. Its log integrates as a sum, and the common scalar shift cancels. Each tuple has a nonnegative resolvent defect by the product block channel. Its integral equals $\big(\prod_i u_{j_i}\big)\sum_i C_\pm(a_{j_i})$, where $a_{j_i}$ is that flag's observed parameter. Tonelli applies after kernel cancellation, including to the ambient countable sum. For each summand indexed by $i$, summing the remaining source weights gives $m^{L-1}$. This proves (14). Conditioning on common flags multiplies the source mass by $m^{-L}$. Normalizing the reference there by $v^{-L}$ only changes the common scalar in the relative operators, so the conditioned loss is the claimed value.

For fixed finite strengths and $m<1$, the one-copy losses at the two cutoffs are bounded by (9). Hence every sequence $L_n\to\infty$ has vanishing unconditioned product loss, including the windows with nontrivial or vanishing optimal reference risk in Theorem 11.1. The positive resolvent measure has exactly that total mass and the two nonnegative Mellin measures have that mass in sum by Theorem 1.1. In the common-support version $m=v=1$, (14) is additive and agrees with ordinary entropy subtraction at each finite number cutoff. $\square$

**Proposition 12.2 (A fixed flag separates the source from the reference).** There is $k\in\{1,2\}$ such that for both moving cutoffs, all sufficiently large $n$ and any finite strength $c$, the $L$-copy source-versus-reference test on either side has both conditional errors at most $1/[L(m\alpha_k-v\beta_k)^2]$, uniformly over the two signs and all such strengths.

*Proof.* The ratios $\alpha_1/\beta_1=1$ and $\alpha_2/\beta_2=2/3$ differ, so at least one of the flag probabilities $m\alpha_k,v\beta_k$ differs. Both cutoffs eventually retain the flag and $T(F_k)=\widehat F_k$. Comparing its empirical frequency to the midpoint and using the Bernoulli variance bound $1/4$ proves the assertion by Chebyshev. This experiment already separates on a retained flag at every diverging copy scale. $\square$

**Proposition 12.3 (Reverse statistical reconstruction).** For the two reference hypotheses at a fixed stage and copy count, let $D$ be the infimum, over common normal reconstructions from the merged observation to the resolved observation, of the maximum half-predual-norm error on the two hypotheses. Then

$$
E_c-E_f\le D\le 1/2-E_f .
$$

For fixed positive strengths the limits of $D$ in the resolved critical, intermediate and merged critical windows of Theorem 11.1 are respectively $(1-e^{-t})/2$, $1/2$ and $G(-\sqrt I/2)$. If the merged test is consistent the reverse error tends to zero. From the retained observation the corresponding reconstruction error is exactly $1/2-E_f$.

*Proof.* The distance in half-predual norm between the resolved pair is at most the distance between the merged pair plus twice the worst reconstruction error, by contraction and the triangle inequality. The sufficient experiments identify these distances with total variation. Preparing the resolved midpoint gives the upper bound. On the resolved critical and intermediate scales the bounds meet in the limit. At the merged critical scale the two conditional errors of the merged likelihood test converge to the same Gaussian value. Measuring that test and normally preparing the selected resolved product state yields worst reconstruction error at most the larger conditional testing error, so the lower bound is attained in the limit. The same preparation works for a consistent merged test. With constant retained observations the lower bound equals the midpoint upper bound. The normal preparations are statistical comparison maps. The reference-corner Petz map and its stability estimate have their own support and quantifiers in Proposition 6.2. $\square$

## 13. Relation to Yang's identities and provenance

### 13.1 Boundary identity and the general surface problem

In Yang's faithful finite-dimensional setting, with output restricted to the common output support, let $\Omega=\sqrt{\rho}$ and let $\Phi^\dagger$ be the adjoint of the channel on observables. Yang's strip vector is

$$
\Gamma(z)=\sigma^z\Phi^\dagger[(\Phi\sigma)^{-z}(\Phi\rho)^z]\rho^{1/2-z}.
$$

On the relative standard forms of Theorem 1.1 this is the finite-dimensional expression $A^zVB^{-z}\eta$. The two edge values use $C_0$ and $C_1$, the latter by the half-power form identity. Imaginary modular powers identify the squared difference from $\Omega$ with the vector mismatch on each edge. Schwarz gives the separate squared dilation term there, and even weights absorb the reversal of the lower boundary argument. Thus (1) gives the scalar total-boundary identity on the shared finite-dimensional domain of Yang's Theorem II.1. [Yang v2, Theorem II.1](https://arxiv.org/html/2609.33815v2#S2.Thmtheorem1)

Yang's surface formula (II.7) adds the separate boundary Schwarz integrals to the area term

$$
2\int_0^{1/2}\!\int_{\mathbb R}
  \frac{\sin(2\pi x)}{\cosh(2\pi t)-\cos(2\pi x)}
      \|\Gamma'(x+it)\|^2\,dt\,dx .
$$

It uses the Green representation for $\|\Gamma(z)-\Omega\|^2$, whose Laplacian is $4\|\Gamma'(z)\|^2$, and takes the pole to the lower edge after division by its distance to that edge. The appendix's $L^1$ kernel convergence combines with the bounded derivative in the faithful finite-matrix setting. On the general matched-kernel standard forms, imaginary powers define the two boundary vectors using $A_+,B_+,C_0,C_1$ of Theorem 1.1, and the lower Schwarz term includes positive-space leakage. Finiteness of the scalar loss bounds these separate nonnegative edge integrals. The general surface extension still needs a supported analytic interior vector with those traces, its domain and boundary regularity, and a Green limiting argument controlling the weighted derivative, both edge terms and the exhaustion at infinity. A regularization proof would need convergence of the individual mismatch and Schwarz contributions or an identification of their defects. Equality of total boundary mass alone supplies no such identification. The resolved example exhibits lower-edge mass escaping to zero under pointwise convergence with a fixed normal channel, fixed actual supports and compatible cutoffs. It leaves open a fixed-pair Green identity or a uniform one under stronger bounds. Yang's §V.3 poses the von Neumann and AQFT extension and leaves the detailed finite-dimensional nonfaithful argument under $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$ for further work. [Yang v2, §V.3 and Appendix](https://arxiv.org/html/2609.33815v2#S5.SS3)

### 13.2 Measured recovery and the support obstruction

Yang's Theorem II.2 is a separate identity for a strictly positive test operator $\omega$. Its variational term is $\rho(\log\omega)+1-\tau(\omega)$ with $\tau$ the weighted average of the rotated Petz recovered states. The infimum of the nonnegative remainder is the loss minus $D_{\mathrm{meas}}(\rho\|\tau)$. The normal variational supremum for measured relative entropy itself follows from operator concavity of $\log$. For a finite POVM $(E_i)$ and scalars $t_i>0$, $\log(\sum_i t_iE_i)\ge\sum_i(\log t_i)E_i$, bounding the measurement's classical variational values by the algebra supremum on bounded strictly positive observables. In the other direction, finite spectral step approximations of a bounded observable bounded away from zero converge in norm for both the observable and its logarithm. Their variational values are bounded by the corresponding measured supremum, including when it is infinite. The separate extension of II.2 requires the supported $\omega$-dependent boundary identity, an actual normal averaged recovered state with the specified support convention, and the upper Schwarz completion. [Yang v2, Theorem II.2](https://arxiv.org/html/2609.33815v2#S2.Thmtheorem2) · [Faulkner–Hollands, symmetric KMS pairing for normal maps](https://arxiv.org/abs/2010.05513)

On the incomparable-support fixture every state recovered solely through $eMe$, including any average of corner-recovered states, gives zero to $\widehat F_s$, whereas the unconditioned source gives it $1-m$. The two-cell measurement of this flag then gives infinite measured relative entropy, even though the intrinsic common-shift loss is finite. A version for this fixture needs conditioning or an extension beyond the reference corner. Proposition 6.2 uses a normal extension preparing the common source state on $s$ and proves its own stability estimate. Poisson and Gaussian testing in §11 concern pairs of references. In the common-support fixture the finite number cutoffs give ordinary finite Araki differences, whereas the two ambient entropies are infinite. This demonstrates nonuniform cutoff removal in a shared support and leaves Yang's finite-dimensional theorem intact.

### 13.3 Sources and audit

The published construction and its antecedents are in §§1–7 at the merge of Theory #153, including the relative modular and split-net inputs, the corrected split factor placement, the co-infinite entropy example, and the one-copy source decision gap. The new proofs derive the many-copy laws from the same states and cutoffs. The Bell perturbation is erased by the channel, which is a different mechanism from the passed reference sectors of Theory #143. The Poisson approximation, relative modular conventions, normal recovery framework and sufficiency background are literature inputs cited where used. [Pinned Theory #153](https://github.com/the-omega-institute/trureturing-source-theories/blob/8bcd87bb597ed2aad9a8bbe16631e9114f83bb83/docs/develop/theory/YANG_FIXED_CHANNEL_SPLIT_ISING.md) · [Theory #143](https://github.com/the-omega-institute/trureturing-source-theories/blob/3dbec1037b60c3e78a5d758de0f9e5920e9c9616/docs/develop/theory/PETZ_REFERENCE_REPLACEMENT_ON_EXPECTED_SUBALGEBRAS.md) · [Original formalization request #1102](https://github.com/the-omega-institute/trureturing-requests/issues/1102)

The independent transfer audit dated 1 December 2026 checked the normal collective lower bound and effect, ordered class endpoints, equal-prior strictness, both rare scales and the tensor support computation. It replayed 45 exact rational risk comparisons by two methods, 180 class-endpoint and effect cases on fixed-strength paths, and 24 tensor-weight identities. For example $b=1/8$, $a_0=1/7$, $a_1=1/29$ and $L=2$ give equal-prior resolved and merged errors $320839/659344$ and $5144589/10549504$. The audit also checked the matrix modular weights and isolated the scope corrections incorporated in §§8–13. The rational cases check the finite formulas, while the analytic claims use the proofs in the text. The versioned Yang TeX read in the audit has SHA-256 $6b65764733b3836e0ae74c8ccddb35eed533b848be89355e0994d79e4e071b20$ for the principal TeX file. [Versioned Yang source](https://arxiv.org/src/2609.33815v2)

| Archived source | SHA-256 | Role |
| --- | --- | --- |
| Original co-infinite proof | c405903b90efa16d5a3bf4362d4e2411fd1c61fbda91e2df554a6d715dccf6a4 | Submitted original construction subsequently published in corrected form |
| Transfer proof | 8d8be735434d0d4ad713495cc1c1133a03a39ba551e7b9fdc3d28fb4d184f740 | Many-copy derivation and tests |
| Independent transfer audit | fb4e59ecf8be96cb9bf0dc9f0a957d474f1838a50fa2a33bd7f160ee1af2fa85 | Mathematical review, scope corrections and exact replays |
| Transfer audit result | 23cf01a029fde06bf615a62eeaefdda3560bd8c88473011a0e5eb0fa639342e0 | Audit summary |

## 追加锚（本行以下为增补区）
