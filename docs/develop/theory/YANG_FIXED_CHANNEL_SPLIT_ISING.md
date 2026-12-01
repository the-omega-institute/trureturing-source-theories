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

