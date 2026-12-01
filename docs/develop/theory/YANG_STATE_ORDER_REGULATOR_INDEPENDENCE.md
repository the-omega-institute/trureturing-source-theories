# State order and regulator independence for Yang’s two-boundary identity

This continuation of *Boundary tightness for a fixed normal channel on split Ising intervals* gives a state-order hypothesis for removing finite regulators in the weighted two-boundary identity of Yang v2 §II.1, within the von Neumann algebra problem of §V.3. Uniform comparison of the normalized states on matching labels controls the endpoint even when the label likelihoods have infinite log expectation. The theorem also gives convergence to the ordinary Petz return in predual norm and in both orientations of relative entropy. [Original Theory manuscript](YANG_FIXED_CHANNEL_SPLIT_ISING.md) · [Yang v2 §V.3](https://arxiv.org/html/2609.33815v2#S5.SS3)

## 1. State-order criterion on expected finite exhaustions

**Theorem 1.1 (Regulator independence under normalized state order).** Let $T:N\to M$ be a normal unital completely positive map on observables and write $\widehat\omega=\omega\circ T$. Take faithful normal states $\rho,\sigma$ on $M$ with faithful pullbacks $\widehat\rho,\widehat\sigma$. Let $M_n,N_n$ be increasing unital finite-dimensional subalgebras with ultraweakly dense unions. Suppose that $T(N_n)\subset M_n$ and that normal conditional expectations $E_n:M\to M_n$ and $F_n:N\to N_n$ preserve $\sigma$ and $\widehat\sigma$, respectively. Subscript $n$ denotes the actual restrictions, including $T_n=T|_{N_n}$. Use natural vectors $\xi=\xi_\rho$, $\eta=\xi_{\widehat\rho}$ in the standard forms and set
$$
A=\Delta_{\sigma,\rho},\qquad B=\Delta_{\widehat\sigma,\widehat\rho},\qquad
d(s)=\langle\xi,(A+s)^{-1}\xi\rangle-\langle\eta,(B+s)^{-1}\eta\rangle,\qquad
\Lambda=\int_0^\infty d(s)\,ds.
$$

At each stage let $e_{nk}\in(M_n)_{\rho_n}\cap(M_n)_{\sigma_n}$ and $f_{nk}\in(N_n)_{\widehat\rho_n}\cap(N_n)_{\widehat\sigma_n}$ be partitions of the two units into nonzero projections, with $T_n(f_{nk})=e_{nk}$. Here the subscript on an algebra denotes a state centralizer. Write $u_{nk}=\rho(e_{nk})$ and $v_{nk}=\sigma(e_{nk})$. The normalized states $\rho_{nk},\sigma_{nk}$ are the restrictions of the cutoff states to $e_{nk}M_ne_{nk}$ divided by $u_{nk},v_{nk}$, respectively. Define the retained conditional states on $f_{nk}N_nf_{nk}$ in the same way. For a single constant $L\ge1$ assume
$$
L^{-1}\rho_{nk}\le \sigma_{nk}\le L\rho_{nk} \tag{1}
$$
as positive functionals for all $n,k$. The retained states inherit (1) by pullback. The partitions may vary with $n$ and the ratios $v_{nk}/u_{nk}$ may be unbounded in either direction.

Define the contractions $V_\rho(b\eta)=T(b)\xi$ and $V_\sigma(b\xi_{\widehat\sigma})=T(b)\xi_\sigma$ on the GNS cores. With $C_0=V_\rho$, $C_1=J_M V_\sigma J_N$, let $U_j y=(C_jy,(1-C_j^*C_j)^{1/2}y)$, an isometry into $H_M\oplus H_N$. Set
$$
H_j(t)=\|(A^{-it}\xi,0)-U_jB^{-it}\eta\|^2,\qquad
w_0(t)=\frac{\pi}{\cosh(2\pi t)-1},\qquad
w_1(t)=\frac{\pi}{\cosh(2\pi t)+1}.
$$
The densities are understood almost everywhere, with $\int_{\mathbb R}w_1(t)\,dt=1$. The two summands of $H_j$ are the squared vector mismatch and the squared Schwarz defect. Then $d_n\to d$ in $L^1(0,\infty)$, and the weighted boundary densities and each of their four weighted summands converge in $L^1(\mathbb R)$. In particular
$$
\Lambda
=\lim_{n\to\infty}\bigl[D_{M_n}(\rho_n\|\sigma_n)-D_{N_n}(\widehat\rho_n\|\widehat\sigma_n)\bigr]
=\int_{\mathbb R} w_0H_0\,dt+\int_{\mathbb R} w_1H_1\,dt<\infty. \tag{2}
$$

Let $R:M\to N$ be the ordinary zero-rotation Petz transpose for the true reference $\sigma$, and $R_n$ its cutoff counterpart. The states $\tau=\widehat\rho\circ R$ and $\tau_n=\widehat\rho_n\circ R_n$ satisfy, in full predual norms,
$$
\begin{aligned}
\|\tau_n\circ E_n-\tau\|&\longrightarrow0,&
\|\rho_n-\tau_n\|&\longrightarrow\|\rho-\tau\|,\\
D_{M_n}(\rho_n\|\tau_n)&\longrightarrow D_M(\rho\|\tau)<\infty,&
D_{M_n}(\tau_n\|\rho_n)&\longrightarrow D_M(\tau\|\rho)<\infty.
\end{aligned} \tag{3}
$$
The norm conclusions hold under the exhaustion and expectation hypotheses alone. Each input/reference relative entropy separately increases to its Araki value, allowing $+\infty$. With finite retained entropy, $\Lambda$ is the ordinary difference. In the co-infinite case $\Lambda$ is defined by the resolvent integral, or equivalently by the common additive shift in (6). Every exhaustion satisfying the hypotheses gives the same limits for the fixed channel and state pair.

**Corollary 1.2 (Actual common-support corners).** If $s(\rho)=s(\sigma)=e$, set $f=s(\widehat\sigma)$. Then $s(\widehat\rho)=f$ and the map $T_{e,f}:fNf\to eMe$ given by $b\mapsto eT(b)e$ is normal UCP for the units $f,e$. Theorem 1.1 applies with all of its finite-algebra, inclusion, expectation and state-order hypotheses imposed inside these corner algebras. Zero extensions preserve predual norms and the relative entropies of states supported in the same corner. The relative powers on the full standard forms use the actual positive spectral projections $eJ_M eJ_M$ and $fJ_N fJ_N$.

**Proof.** For $b\ge0$, faithfulness on $eMe$ makes $eT(b)e=0$ equivalent to either pullback vanishing on $b$. The pullbacks thus have the same support. The UCP map $b\mapsto eT(b)e$ from $N$ sends $f$ to its unit $e$. The projection $f$ is in its multiplicative domain, so $eT(b)e=eT(fbf)e$ and the corner map gives the original pullbacks by zero extension. Compression and restriction give the norm isometry. For entropy, data processing in both directions uses the compression and its normal UCP section $y\mapsto y+\lambda(y)(1-e)$ with any normal state $\lambda$ on $eMe$. The full-form positive spectral projection for general supports is $s(\mathrm{reference})J\,s(\mathrm{source})J$, which gives the stated projections here. Faithful relative operators are injective even when zero is in the continuous spectrum. [Hiai, §12.1](https://arxiv.org/html/2004.02383#S12.SS1)

The requirement to construct finite algebras inside the corners matters. In $M_3$, let $e$ project orthogonally to $(1,1,1)$ and compress the diagonal algebra. The first two coordinate projections compress to noncommuting real rank-one matrices in the real symmetric compression space, and their product leaves that space.

## 2. Relative modular resolvents and the two-boundary formula

Use the inner product linear in its second variable. The relative Tomita graph for $A$ has core $x\xi\mapsto x^*\xi_\sigma$ and polar form $S_M=J_MA^{1/2}$, with the analogous construction on $N$. Schwarz gives the two GNS contractions. The core equality $S_M C_0=V_\sigma S_N$ and closedness give $A^{1/2}C_0=C_1B^{1/2}$ on $\operatorname{Dom}(B^{1/2})$. Since $C_0\eta=\xi$ and both vectors have norm one, $C_0^*\xi=\eta$.

For $a=(A+s)^{-1}\xi$, $b=(B+s)^{-1}\eta$, expand the two squares to obtain
$$
d(s)=s\|(a,0)-U_0 b\|^2
+\|(A^{1/2}a,0)-U_1B^{1/2}b\|^2. \tag{4}
$$
The isometries give the sum of the scalar resolvents on the diagonal. The cross terms before subtraction sum to
$$
2\operatorname{Re}\big[s\langle a,C_0b\rangle
+\langle A^{1/2}a,C_1B^{1/2}b\rangle\big]
=2\operatorname{Re}\langle\xi,C_0b\rangle=2\langle\eta,b\rangle .
$$
The core at the unit gives first spectral moment one at each natural vector. Jensen and the scalar resolvent bound place each scalar resolvent in $[1/(1+s),1/s]$. Thus $0\le d(s)\le 1/[s(1+s)]$.

For a faithful pair on an algebra $K$, completing the square on the closed relative form and using the Tomita core gives its scalar resolvent
$$
R_K(s)=\sup_{x\in K}\{2\operatorname{Re}\rho(x)-s\rho(x^*x)-\sigma(xx^*)\}. \tag{5}
$$
Bounded strong-* approximation from the increasing union makes every term converge, so $R_{K_n}(s)\uparrow R_K(s)$. In the Araki formula $D_K=\int_0^\infty[R_K(s)-1/(1+s)]\,ds$ the subtracted scalar resolvent is nonnegative by Jensen. At spectral value $\lambda>1$ the integral of the negative part of the kernel is $\log\lambda$. Its expectation is at most the first moment. Splitting into positive and negative parts justifies the extended integral and proves the two separate monotone entropy limits.

For $h>0$ the identity
$$
\log(\lambda+h)-\log h=\int_h^\infty [1/s-1/(s+\lambda)]\,ds
$$
has a nonnegative integrand and integral at most $\lambda/h$. The expectations are finite and the two $\log h$ terms cancel, giving
$$
\langle\eta,\log(B+h)\eta\rangle-\langle\xi,\log(A+h)\xi\rangle
=\int_h^\infty d(s)\,ds. \tag{6}
$$
This increases to $\Lambda$ as $h\downarrow0$. When the retained entropy is finite the separate log limits give the usual extended difference. A finite $\Lambda$ and infinite source entropy force infinite retained entropy. Then both unshifted log expectations are $-\infty$ and the common shift determines the loss.

For a finite cutoff, put $x=\log s$, $G_0(x)=s[(a,0)-U_0b]$ and $G_1(x)=\sqrt{s}[(A^{1/2}a,0)-U_1B^{1/2}b]$. The integral of (4) is the sum of their squared $L^2(dx)$ norms. For the Fourier convention $e^{-itx}$ the scalar integrals are
$$
\begin{aligned}
\int_0^\infty s^{-it}\big[(\lambda+s)^{-1}-(1+s)^{-1}\big]\,ds
   &=\frac{\pi(\lambda^{-it}-1)}{i\sinh(\pi t)},\\
\int_0^\infty s^{-1/2-it}\frac{\sqrt{\lambda}}{\lambda+s}\,ds
   &=\frac{\pi\lambda^{-it}}{\cosh(\pi t)} .
\end{aligned}
$$
The second integral is Euler’s beta integral. For the first, subtract at $\lambda=1$ in its open convergence strip and continue to exponent $1-it$. The subtracted kernel is bounded at zero and decays as $s^{-2}$ at infinity. At $t=0$ the scalar value is $-\log\lambda$. The unit term cancels in the vector transform because $U_0\eta=(\xi,0)$. Finite positive spectra give integrability of these Fourier integrands and (4) gives $L^2$. Plancherel gives $w_0$ and $w_1$ through the squared multipliers divided by $2\pi$. In particular $w_1(t)=\pi/(2\cosh^2(\pi t))$ integrates to one.

In Yang’s matrix standard form $A^z=L_{\sigma^z}R_{\rho^{-z}}$ with $L,R$ here denoting left and right multiplication, and $T=\Phi^\dagger$. Then $A^zC_0B^{-z}\eta=\Gamma(z)$. Multiplication by $A^{it}$ identifies the lower mismatch with $\xi-\Gamma(it)$ and its defect with $1-\|\Gamma(it)\|^2$. Yang uses $\Gamma(-it)$ on that edge, so the integral agrees by evenness of $w_0$. The form identity gives $A^{it}C_1B^{-it}\eta=\Gamma(1/2+it)$, with upper defect $1-\|\Gamma(1/2+it)\|^2$. Yang’s upper recovery estimate uses rotation $t$ and his averaged recovery uses $w_1$. The state in (3) uses $t=0$. [Yang v2 §II.1](https://arxiv.org/html/2609.33815v2#S2.Thmtheorem1)

## 3. Expected embeddings and the actual Petz transpose

Write $P_n$ for the orthogonal projection onto $K_n=\overline{M_n\xi_\sigma}$. By bimodularity and reference preservation, $\langle a\xi_\sigma,(x-E_n(x))\xi_\sigma\rangle=0$ for $a\in M_n$. Thus $P_n(x\xi_\sigma)=E_n(x)\xi_\sigma$. Testing with two vectors of this kind gives $P_n x|_{K_n}=E_n(x)|_{K_n}$. The expectation preserves adjoints, so $P_n$ commutes with the reference Tomita operator on the graph core. Closedness extends commutation to its entire domain. Both $P_n$ and $1-P_n$ preserve that domain, so they reduce the operator and its real adjoint. Polar decomposition and injectivity identify the restrictions of $J_M$ and $\Delta_\sigma$ with those of the cutoff. In particular the natural cone, generated by $\Delta_\sigma^{1/4}a\xi_\sigma$ for positive $a\in M_n$, embeds into the ambient cone. The compression identity then makes the embedded cutoff natural vector of $\omega_n$ the ambient natural vector of $\omega_n\circ E_n$.

Kaplansky density gives $P_n\to I$ strongly. Vector functionals using vectors in $K_m$ are fixed by $E_n$ for $n\ge m$. These span a norm-dense subspace as $m$ varies, by approximation of natural vectors of normal positive functionals. Therefore $\omega\circ E_n\to\omega$ in norm for every normal functional. The same compression, cone and predual arguments apply to $F_n$.

For faithful pairs $(\phi_n,\psi_n)\to(\phi,\psi)$ in predual norm in one standard form, the natural vectors converge by $\|\xi_\phi-\xi_\psi\|^2\le\|\phi-\psi\|$. Each core point $(x\xi_\phi,x^*\xi_\psi)$ is the limit of its analogues for the relative Tomita operators $S_n$. By core density every point in the limiting graph can be approximated in the graphs. On the underlying real Hilbert spaces the adjoints satisfy $S_n^*=JS_nJ$ and $S^*=JSJ$. Applying the same approximation to the adjoint graphs approximates the orthogonal complements, which consist of vectors $(-S^*y,y)$. Decomposition of a fixed vector into its graph and complement parts proves strong convergence of the graph projections. This applies also to $S_n/\sqrt{s}$. The first coordinate of the projection of $(v,0)$ is $(I+\Delta_{\psi_n,\phi_n}/s)^{-1}v$, by minimization of squared distance. We obtain strong resolvent convergence. Continuous spectral cutoffs on compact intervals in $(0,\infty)$ give strong convergence of the imaginary powers for each $t$. The cutoffs can be removed because the limiting law of any fixed vector has no atom at zero and its spectral mass is tight at infinity. The spectral laws of norm-convergent natural vectors thus converge against bounded continuous tests on $(0,\infty)$.

Apply this to $(\rho_n\circ E_n,\sigma)$ and $(\widehat\rho_n\circ F_n,\widehat\sigma)$. The lifts are faithful since the expectations preserve faithful references. Their natural vectors are the embedded finite vectors and are cyclic for the cutoff algebras on their embedded forms. The compression formulas give $P_n(x\xi_{\rho_n\circ E_n})=E_n(x)\xi_{\rho_n\circ E_n}$ and $P_nx^*\xi_\sigma=E_n(x)^*\xi_\sigma$. This reduces the lifted relative Tomita graph on both summands as above. Its restricted core is exactly the cutoff core and its relative positive operator restricts to $A_n$. The retained argument gives $B_n$. Consequently the modular orbit vectors of the actual cutoffs converge in norm for each fixed $t$. Their GNS contractions, extended by zero, converge strongly by testing on $b\eta_n$ for $b$ in the dense increasing union and using uniform contractivity and convergence of both vectors in the defining GNS formula. The same test with reference vectors proves convergence for $V_\sigma$. Conjugation restricts, giving strong convergence for $C_j$. Each mismatch and defect therefore converges pointwise, using $\|y\|^2-\|C_jy\|^2$ for the squared defect.

For a faithful $\omega$ let $K_\omega(b,x)=\langle\xi_\omega,bJx^*J\xi_\omega\rangle$. The ordinary Petz transpose is characterized by
$$
K_{\widehat\sigma}(b,R(x))=K_\sigma(T(b),x). \tag{7}
$$
The commutant Radon–Nikodym theorem identifies $0\le x\le1$ bijectively with $0\le K_\omega(\cdot,x)\le\omega$. Pulling back through $T$ gives existence and uniqueness on positive contractions and then a positive linear map by separation. Applying the construction to $\mathrm{id}_{M_d}\otimes T$ for the references $\operatorname{tr}_d\otimes\sigma$ and $\operatorname{tr}_d\otimes\widehat\sigma$, with normalized matrix trace, proves complete positivity. The pairing factors on elementary tensors, so uniqueness identifies its amplified transpose with $\mathrm{id}_{M_d}\otimes R$. Monotone testing gives normality. The pairing gives $R(1)=1$ and $\widehat\sigma\circ R=\sigma$. In matrices it is $\operatorname{Tr}(\sqrt{\omega}\,b\sqrt{\omega}\,x)$, yielding the adjoint of ordinary Petz for the true reference.

The compression identity and commutation with $J_M$ give $K_\sigma(b,E_n x)=K_\sigma(b,x)$ for $b\in M_n$, and likewise for $F_n$. Testing (7) with $b\in N_n$ and using $T(b)\in M_n$ gives
$$
R_n=F_nR|_{M_n},\qquad
\|\tau_n\circ E_n-\tau\|\le \|\widehat\rho\circ F_n-\widehat\rho\|+\|\tau\circ E_n-\tau\|\longrightarrow 0 .
$$
Restriction reverses the contractive expectation lift, so that lift is isometric on the cutoff predual. Combining both lifted-state limits proves the residual norm limit in (3).

**Proposition 3.1 (Zero-angle upper-edge estimate).** For the ambient faithful pair and each cutoff, the ordinary return satisfies
$$
\|\rho-\tau\|^2\le 4H_1(0). \tag{8}
$$
In Theorem 1.1, $\Lambda=0$ implies $\tau=\rho$.

**Proof.** Take a minimal Stinespring dilation $T(b)=L^*\pi(b)L$ with $L$ an isometry and define the isometry $I(b\xi_{\widehat\sigma})=\pi(b)L\xi_\sigma$. Then $L^*I=V_\sigma$. The commutant of $M$ acts by $\pi(b)Lv\mapsto\pi(b)Lx'v$ for $x'\in M'$. Positivity of the Stinespring Gram matrix and its commutation with the diagonal action of $x'$ give boundedness, and testing on the defining span gives normality. For $x'=J_M x^*J_M$, its represented operator compressed by $I$ commutes with the retained algebra and has pairing (7). It equals $J_N R(x)^*J_N$. The vectors $L\xi,I\eta$ induce $\rho,\tau$ on these right actions. Their squared distance is $2-2\operatorname{Re}\langle\xi,C_1\eta\rangle=H_1(0)$, using that $J_M\xi=\xi$ and $J_N\eta=\eta$. The norm distance between unit-vector states is at most twice the vector distance. This yields (8), the standard-form version of Yang’s finite pointwise upper-edge bound. Continuity of $H_1$ and strict positivity of $w_1$ give the exact recovery claim from (2). [Yang v2 §II.1](https://arxiv.org/html/2609.33815v2#S2.Thmtheorem1)

## 4. Moving label blocks and endpoint control

We prove the remaining assertions of Theorem 1.1. Temporarily suppress $n$. For a label projection $e_k$ in both cutoff centralizers, the orthogonal projection $Q_k=e_kJ_Me_kJ_M$ on the cutoff standard form acts by $x\xi\mapsto e_kxe_k\xi$ and by the same compression on the reference core. It commutes with the conjugation and reduces the relative Tomita operator and $A$. This is the diagonal standard form of $e_kM_ne_k$. Its components of the source and reference vectors are the unit conditional vectors times $\sqrt{u_k}$ and $\sqrt{v_k}$, respectively. Thus the relative Tomita map is scaled by $\sqrt{c_k}$ and the relative modular operator by $c_k=v_k/u_k$. The same masses occur on the retained side by $T_n(f_k)=e_k$. The projection $f_k$ is in the multiplicative domain of $T_n$, so diagonal compressions intertwine both comparison maps on their state cores and also the conjugated comparison map. The diagonal components exhaust both source vectors, including when the label projections are noncentral in the algebras. Orthogonality, cancellation of the common phase $c_k^{-it}$, and the scalar resolvent dilation give
$$
H_{j,n}(t)=\sum_k u_k H_{j,nk}(t),\qquad
d_n(s)=\sum_k \frac{u_k}{c_k}\,d_{nk}(s/c_k). \tag{9}
$$
The mismatch and defect split separately by the first rule. For the defect, subtract the squared norms of the orthogonal components and their images.

For normalized faithful states $\phi,\psi$ with $\psi\ge L^{-1}\phi$, the closed relative forms satisfy $q_{\psi,\phi}\ge L^{-1}q_{\phi,\phi}$ on the first form domain. The inequality holds on the common core $x\xi_\phi$. Form closure gives inclusion of this domain in the second and extends the inequality. Shifted inverse order tested at $\xi_\phi$, and $\Delta_{\phi,\phi}\xi_\phi=\xi_\phi$, give the inverse moment by monotone convergence. The unit gives the first moment. For the relative spectral law $\mu$ at $\xi_\phi$,
$$
\int \lambda^{-1}\,d\mu\le L,\qquad
\int \lambda\,d\mu=1,\qquad
\int(\log\lambda)^2\,d\mu\le K_L=\frac{4}{\exp(2)}(1+L).
$$
The last bound follows from maximizing $x^2e^{-x}$ for $x\ge0$. In particular the absolute log tails outside $|\log\lambda|\le R$ are at most $K_L/R$. Both normalized block laws satisfy these estimates, by (1) and its pullback. They are centered block laws, while the full uncentered laws below have infinite absolute log expectation.

On a normalized block $U_0\eta=(\xi,0)$. Center both orbits at their natural vectors and use $|e^{-it\log\lambda}-1|\le |t\log\lambda|$ to obtain $H_{0,nk}(t)\le 4K_Lt^2$. Both edge energies are at most four and their summands are nonnegative. Formula (9) therefore bounds the lower densities by $w_0\min(4,4K_Lt^2)$ and the upper densities by $4w_1$. The first bound is integrable since $w_0\le1/(2\pi t^2)$ and decays exponentially at infinity. With the pointwise limits of §3, dominated convergence proves the four weighted $L^1$ limits.

By (4) and the inverse first moment, $0\le d_{nk}(s)\le\min(L,1/[s(1+s)])$. Its integral is at most $K'_L=L+\log 2$ by splitting at one. Dilation in (9) may move a gap toward $s=0$. For any projection $p\in M$, approximate $\xi$ by $x'\xi_\sigma$ with $x'\in M'$ using commutant cyclicity. Then $\sqrt{\rho(p)}\le\|\xi-x'\xi_\sigma\|+\|x'\|\sqrt{\sigma(p)}$, so
$$
a(\delta)=\sup\{\rho(p):p\text{ a projection},\ \sigma(p)\le\delta\}\longrightarrow0
\quad(\delta\downarrow0).
$$
The sum of labels with $c_k<\delta$ is a projection of $\sigma$ mass at most $\delta$. By (9) those blocks contribute at most $K'_L a(\delta)$ to $\int_0^h d_n(s)\,ds$. Each other block contributes at most $u_k Lh/c_k$, giving
$$
\int_0^h d_n(s)\,ds\le K'_L a(\delta)+Lh/\delta .
$$
Send $h$ to zero at fixed $\delta$ and then send $\delta$ to zero. Fatou gives the same small-endpoint bound for $d$. Pointwise convergence and domination by $1/[s(1+s)]$ on $[h,\infty)$ now give full $L^1$ convergence. Integration of the finite identity proves (2). The lower order bound in (1) alone suffices for this step.

## 5. Both relative entropies to the ordinary return

The centralizers and the multiplicative domain give
$$
K_{\sigma_n}(T_n(b),e_k)=\sigma_n(T_n(b)e_k)
=\widehat\sigma_n(bf_k)=K_{\widehat\sigma_n}(b,f_k).
$$
By (7), $R_n(e_k)=f_k$. The multiplicative domain of $R_n$ then supplies label bimodularity. Compressing (7) to these corners cancels the common reference mass $v_k$ and identifies the conditional map as the ordinary conditional Petz transpose. The actual return on the label has mass $u_k$ and conditional state $\tau_k=\widehat\rho_k\circ R_k$. Both sides of (1) give $L^{-1}\widehat\sigma_k\le\widehat\rho_k\le L\widehat\sigma_k$, hence $L^{-1}\sigma_k\le\tau_k\le L\sigma_k$. The source and retained source are diagonal on their labels. Bimodularity makes the return diagonal as well, so summing the conditional comparisons gives $L^{-2}\tau_n\le\rho_n\le L^2\tau_n$.

The lifted states obey the same comparison and it passes to their predual limits. In particular $\tau$ is faithful on the working support. For both orientations of each lifted pair, the inverse moment is at most $L^2$ by §4. Thus the absolute log tails vanish uniformly. The strong resolvent and spectral-law convergence of §3 applies to the lifted pairs as both states vary. Bounded continuous truncations of $\log$ converge in expectation, with omitted tails bounded by $K_{L^2}/R$. This proves both entropy limits. Data processing first for the expectation and then for restriction identifies the lifted entropies exactly with the finite ones, because restriction reverses the lift.

## 6. Regulators from ambient state order

**Proposition 6.1 (Number heads and scalar tail cells).** Let $M=B(\ell^2(J))\overline\otimes M_0$ and $N=B(\ell^2(J))\overline\otimes N_0$ with $J$ countable and $T=\mathrm{id}\otimes T_0$ for a normal UCP map $T_0$. Let
$$
\rho=\sum_j u_j\delta_j\otimes\alpha_j,\qquad
\sigma=\sum_j v_j\delta_j\otimes\kappa ,
$$
where $\delta_j$ is the $j$th number vector state, $u,v$ are strictly positive probability laws, and $\kappa$ and $\widehat\kappa_0=\kappa\circ T_0$ are faithful normal states. Suppose $L^{-1}\kappa\le\alpha_j\le L\kappa$ for all $j$. Take an exhausting sequence of finite heads $J_n$ and finite partitions of their complements into scalar tail cells. Assume the resulting number algebras $\mathcal L_n$, with full matrix heads, are nested. Let $D_n,G_n$ be unital increasing finite-dimensional quantum algebras with ultraweakly dense unions, $T_0(G_n)\subset D_n$, and respective $\kappa$- and $\widehat\kappa_0$-preserving normal expectations. Then $M_n=\mathcal L_n\otimes D_n$, $N_n=\mathcal L_n\otimes G_n$ satisfy Theorem 1.1. The normalized head-only restrictions also have the same density, predual and return-entropy limits, with the head return lifted by compression and the corner expectation. The two separate reference entropies of the normalized heads converge to their Araki values.

**Proof.** Let $P_n$ be the number head projection and $p_C=\sum_{j\in C}|j\rangle\langle j|$ the projection of a tail cell. The normal number expectation compresses to the head and sends the diagonal values on each cell to their normalized $v$-weighted average times $p_C$. This is unital, completely positive, idempotent and bimodular, and preserves the diagonal reference. Tensor it with the two quantum expectations. All finite matrix units eventually occur in the heads, which proves density together with the dense quantum unions. Head singleton projections and scalar tail projections belong to both centralizers of the respective cutoff pairs and are preserved by $T_n$. A head label has the restrictions of $\alpha_j,\kappa$. A tail cell has the $u$-weighted mixture of the $\alpha_j$ on that cell and the reference $\kappa$, restricted to $D_n$. Positivity preserves the same order constant on every cell. Thus the number and quantum schedules may grow at independent rates subject to the cutoff inclusion.

For a normalized nonunital head, adjoin one scalar summand on the entire complement, with unit $(1-P_n)\otimes 1$ on each side. These augmented algebras are nested and dense. The scalar part of the expectation takes the normalized full reference-tail state, including the $\kappa$ or $\widehat\kappa_0$ slice on the quantum algebra. Each tail is one dimensional and the two sides have the same respective tail masses. It adds zero loss and zero residual. Write $u_F=\sum_{j\in J_n}u_j$, $v_F=\sum_{j\in J_n}v_j$, $c_F=v_F/u_F$. The augmented boundary densities and each summand are $u_F$ times the corresponding head densities, and $d_{\mathrm{aug}}(s)=(u_F/c_F)d_{\mathrm{head}}(s/c_F)$ by diagonal reduction. Since $u_F,v_F\to1$, continuity of dilations on $L^1(0,\infty)$ gives the head density limits, using continuous compactly supported functions and then density.

The normalized head return lifts through the head compression followed by the conditional expectation on its supported corner. The norm distance of this lift from the augmented lift is exactly $2(1-u_F)$ by orthogonality of the head and tail supports. The augmented residual and both orientations of return entropy are exactly $u_F$ times their normalized head values. Indeed both augmented states agree on the scalar tail and give their heads the same mass $u_F$. This proves the remaining head limits of (2) and (3).

For the reference entropy on either side the diagonal block log formula gives
$$
D_{\mathrm{head}}=\frac{1}{u_F}\sum_{j\in J_n}u_j\log(u_j/v_j)
+\log(v_F/u_F)+\frac{1}{u_F}\sum_{j\in J_n}u_jD_{j,n}, \tag{10}
$$
where $D_{j,n}$ is the corresponding conditional relative entropy. Its limit $D_j$ follows from (5), uniformly bounded in $j,n$ by the log moment bound. The conditional term therefore converges by dominated convergence. The negative terms of the first sum have magnitude at most $v_j/e$ with $e=\exp(1)$, so the signed sum converges to the full classical divergence, possibly infinite. For the ambient pair, the same formula without head renormalization follows from the countable diagonal reducing spaces. The conditional log laws are shifted by $\log(v_j/u_j)$, with uniformly bounded normalized absolute moments and summable negative classical part. This identifies both limits with the absolute Araki values without using monotonicity of normalized heads.

## 7. Faithful entangled type III example

**Proposition 7.1 (Positive co-infinite loss and a nonzero ordinary residual).** There is a fixed proper inclusion of type $\mathrm{III}_{1/2}$ factors with faithful entangled source and reference, both ambient reference entropies infinite, and compatible regulators as in Proposition 6.1. The limiting loss is $\Lambda=3\log(13)(1+\log 2)/16+(\log 2)/144=0.8190954169994178\ldots$. The full predual Petz residual is at least $0.9653332221814512\ldots$.

**Proof.** Set $J=\mathbb N$, $u_j=1/[j(j+1)]$ and $v_j=2^{-j}$. Let $R_A,R_B$ be two independent Powers factors for the one-site density $s=\operatorname{diag}(2/3,1/3)$, with product states $\omega_A,\omega_B$. Use
$$
N_0=M_2^a\overline\otimes R_A,\qquad
M_0=M_2^a\overline\otimes M_2^b\overline\otimes R_A\overline\otimes R_B .
$$
The inclusion retains number, qubit $a$ and $R_A$, and discards qubit $b$ and $R_B$. The two chains interleave into one constant-ratio product. The Powers classification gives type $\mathrm{III}_{1/2}$, which is preserved by the finite matrix factors and separable type I amplifications. [Powers, 1967](https://doi.org/10.2307/1970364)

For $\ell\ge1$, let $\varepsilon_\ell=2^{-\ell-2}$ and let $U_\ell$ be a real rotation of sine $\varepsilon_\ell$ and positive cosine. Put $s'_\ell=U_\ell sU_\ell^*$. The two upper eigenprojections differ in norm by $\varepsilon_\ell$, giving $\|s'_\ell-s\|=\varepsilon_\ell/3$ and $(1-\varepsilon_\ell)s\le s'_\ell\le(1+\varepsilon_\ell)s$. Changing the first $k$ spins and keeping the reference tail gives normal states which are Cauchy in predual norm by telescoping and summability of $2\varepsilon_\ell/3$. The products of the order factors give positive finite comparison constants, so the limit $\chi_B$ is normal and faithful. Its actual finite marginals are the product restrictions of the $s'_\ell$. By finite additivity and (5),
$$
D(\chi_B\|\omega_B)
=\sum_{\ell\ge1}D(s'_\ell\|s)
=\frac{\log 2}{3}\sum_{\ell\ge1}\varepsilon_\ell^2
=\frac{\log 2}{144}. \tag{11}
$$
The local logarithms differ by $\log 2$ times the difference of the upper projections, whose expectations differ by $\varepsilon_\ell^2/3$. Every discarded spin changes and contributes positively.

Let $a_*=3/4$, $\psi_\theta=(|00\rangle+e^{i\theta}|11\rangle)/\sqrt2$, and $Q_\theta=(1-a_*)I_4/4+a_*|\psi_\theta\rangle\langle\psi_\theta|$. Use
$$
\kappa=Q_0\otimes\omega_A\otimes\omega_B,\qquad
\alpha_j=Q_{\theta_j}\otimes\omega_A\otimes\chi_B,\qquad
\theta_j=\begin{cases}\pi/2&j\text{ odd},\\ \pi/3&j\text{ even}.\end{cases}
$$
The eigenvalues $13/16,1/16,1/16,1/16$ give uniform comparison with $Q_0$, and spin order gives the claimed ambient comparison. The $a$ marginal is always $I_2/2$. Each partial transpose has eigenvalue $-5/16$, proving entanglement across the retained–discarded cut even after selecting a label, a local operation on the retained algebra. The distinct nonorthogonal Bell projectors also give noncommuting matrix conditionals. A reference-preserving expectation onto the full retained inclusion would act as a scalar state on the discarded factor by bimodularity and factoriality of the retained algebra. It would force a product reference, contrary to the Bell conditional. For the required separate finite expectations, take the matrix qubits and growing spin prefixes with product-reference tail slices. The lengths of the number and spin cutoffs may vary subject to inclusion.

The conditional retained source and reference agree on every label, also after adjoining or merging tail cells at finite cutoffs. The shared classical relative entropy is infinite since $\sum_j u_j|\log u_j|<\infty$ and $\sum_j j u_j=\infty$. This gives both infinite reference entropies. The ordinary transpose preserves the number labels and returns $\kappa$ from its retained conditional reference, so the actual ambient return is
$$
\tau=\sum_j u_j\delta_j\otimes\kappa . \tag{12}
$$
Here the retained conditional equalities make the entire surviving finite loss the conditional entropy to the ordinary return. The same value follows directly by applying (9) to the countable diagonal spaces and Tonelli, since the normalized retained laws are point masses at one. For the qubits, $\log Q_\theta$ differs from $\log(1/16)I$ by $\log(13)|\psi_\theta\rangle\langle\psi_\theta|$. Taking the expectation of the log difference in $Q_\theta$ gives $a_*\log(13)\sin^2(\theta/2)$. The total odd-label mass is $\sum_{j\ {\rm odd}}(1/j-1/(j+1))=\log 2$. Combining these with (11) yields
$$
\Lambda=D_M(\rho\|\tau)=\sum_j u_j\left[a_*\log(13)\sin^2(\theta_j/2)+\frac{\log 2}{144}\right]
=\frac{3\log(13)(1+\log 2)}{16}+\frac{\log 2}{144}. \tag{13}
$$
For the full residual, block diagonality gives $\|\rho-\tau\|=\sum_j u_j\|\alpha_j-\kappa\|$ by using contractions optimized independently on the blocks. Restricting to the qubits gives the lower bound from their rank-one trace norm difference,
$$
\|\rho-\tau\|\ge\sum_j 2a_* u_j|\sin(\theta_j/2)|
=\frac{3}{2}\left[\frac{\log 2}{\sqrt{2}}+\frac{1-\log 2}{2}\right].
$$
This is also a lower bound on the limiting finite residual by (3) and Proposition 6.1.

In these explicit prefix cutoffs the ordinary finite von Neumann entropies use the unnormalized traces on the matrix summands. The reference and rotated one-site densities have the same positive entropy. The label Shannon terms and the qubit terms are bounded, while retained and discarded prefix spin terms grow with their respective lengths. Thus the finite von Neumann entropies diverge, including for normalized heads. The ambient type III factors have no faithful normal semifinite trace for defining density-matrix entropy. Equations (10) and (13) concern relative entropy and loss.

## 8. Prior results and the scope of the criterion

Theory #153 §§1–2.2 gives the intrinsic common-shift loss, the two-boundary identity on the actual supports, the endpoint tightness equivalence, and the normalized-block scaling and centered-log argument. Its §6 also gives ordinary Petz norm stability for the fixed split Ising family. The state-order criterion here implies the earlier centered-log hypothesis, gives the explicit quadratic bound at the lower edge, and handles the small-resolvent endpoint by normal absolute continuity. The moving-exhaustion argument identifies the actual cutoff transpose and proves convergence in both orientations of relative entropy to the ordinary return. The references for these claims are the original Theory #153 merge and the present proof. [Theory #153](https://github.com/the-omega-institute/trureturing-source-theories/pull/153) · [Pinned original manuscript](https://github.com/the-omega-institute/trureturing-source-theories/blob/8bcd87bb597ed2aad9a8bbe16631e9114f83bb83/docs/develop/theory/YANG_FIXED_CHANNEL_SPLIT_ISING.md)

Yang §II.1 supplies the finite pointwise upper-edge recovery estimate used for comparison with (8). Theory #189 §§90–92 gives a separate integrated estimate for the ordinary return at retained reference rank two using retained spectral populations. The estimate (8) concerns only $H_1(0)$. Earlier type III positive co-infinite losses include Theory #143, Proposition 4.1. Proposition 7.1 combines varying entangled, noncommuting Bell conditionals and summable changes on every discarded spin with explicit positive loss and an ordinary residual bound. [Yang v2 §II.1](https://arxiv.org/html/2609.33815v2#S2.Thmtheorem1) · [Theory #189](https://github.com/the-omega-institute/trureturing-source-theories/pull/189) · [Theory #143](https://github.com/the-omega-institute/trureturing-source-theories/pull/143)

An earlier independently audited Powers-factor example fixes a faithful co-infinite pair with intrinsic loss zero and ordinary return equal to the source. It has a common fair bit erased by a normal expectation preserving both states, and its two allowed cutoffs have exact retained intersection and compatible reference expectations. The round-$n$ full and retained entropies are $(D_n+D_m)/2+d_R$ and $D_m+d_R$, where $d_R$ is the common spin term. Both the finite loss and the finite relative entropy to the actual return equal $(D_n-D_m)/2$. Here $D_k=c\log(2)\log k+C+O(\log(k)/k)$. For $m=n$ the value is zero. For $m/n\to\theta\in(0,1)$ it tends to $c\log(2)\log(1/\theta)/2$. For $m=\lfloor\sqrt n\rfloor$ it diverges with leading term $c\log(2)\log n/4$. Throughout, the lifted ordinary recovery error tends to zero.

In the two lagged cases, any matching cutoff partition contains a retained projection with a nonzero spin component $r$ on the entire coarse tail. Its image under inclusion has the same $r$ on the input tail cells. Within this input label, compare the projection at the bit-zero singleton $j=n$ with the projection on the full bit-one tail, tensored with $r$ in both tests. For $n>m$ the ratio of their source/reference likelihoods is $(w_n/W_m)2^{n-m}$, where $w_n=c/n^2$ and $W_m=\sum_{j>m}w_j\sim c/m$. The common label normalization and spin factor cancel. Condition (1) would bound the ratio by $L^2$, but it diverges in both lagged cases. This verifies the obstruction for every matching relabeling and exhibits how norm convergence alone can coexist with different limits for the loss and return entropy. The archived proof and independent audit have SHA-256 values 4513bbb2ecab4a590d805a24d6043dbb3747897cfaf42e3a4daa9004067bef52 and b250054e0e07421d055edeac9eea9fbde1404dfcd70dcb35256071112893a1a8, respectively.

The conclusions address the weighted boundary formula and the ordinary zero-rotation return under the stated hypotheses. Unrestricted regulator removal, general unequal supports, Yang’s interior Green surface formula and the §II.2 test-operator identity remain outside this result. The checked v2 file was revised_main.tex with SHA-256 6b65764733b3836e0ae74c8ccddb35eed533b848be89355e0994d79e4e071b20. The current proof and independent audit of 2 December 2026 have SHA-256 values b1dcce34bf596632eb937ff1e7aeac668a014d80a029b1c187825c1473fbb8f9 and afb2327f12a92980bc0ee04b4c48dc26cdfad70ae90eb04025e512327f8d7016. The standard inputs are Araki entropy and data processing, the relative Tomita core and the natural cone, the Powers–Størmer natural-vector bound, reference-preserving expectations and Petz’s symmetric transpose. [Yang v2 source](https://arxiv.org/src/2609.33815v2) · [Araki](https://doi.org/10.2977/prims/1195191148) · [Hiai](https://arxiv.org/abs/2004.02383) · [Petz](https://doi.org/10.1093/qmath/39.1.97)

## 追加锚（本行以下为增补区）
