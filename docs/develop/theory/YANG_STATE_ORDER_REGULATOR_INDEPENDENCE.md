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

## 9. A fixed noncentralizer experiment on split Ising intervals

Take two intervals with disjoint closures in the vacuum representation of the Ising net. The split multiplication isomorphism identifies their join with the spatial tensor product of their local factors. The split type I factor for the inclusion of the first interval in the commutant of the second implements the split geometry. The inclusion used here takes the first interval into the join. The states below are prepared normal states on these local algebras. The separably acting interval factors are injective of type $\mathrm{III}_1$. Take faithful product states $\omega_A,\omega_B$ on separable ITPFI models $A_0,B_0$ of type $\mathrm{III}_1$, with matrix prefixes $A_j,B_j$ and product tail expectations. Araki–Woods supplies the ITPFI model. Haagerup uniqueness identifies its type I amplifications with the respective local factors. Transport the following algebras and states through these normal isomorphisms. [Theory #153, Proposition 3.1](https://github.com/the-omega-institute/trureturing-source-theories/blob/8bcd87bb597ed2aad9a8bbe16631e9114f83bb83/docs/develop/theory/YANG_FIXED_CHANNEL_SPLIT_ISING.md) · [Araki–Woods](https://doi.org/10.2977/prims/1195195263) · [Haagerup](https://doi.org/10.1007/BF02392257)

**Proposition 9.1 (Actual retained intersection and ordinary return).** Let $H=\ell^2(\mathbb N_{\ge1})$. In the transported coordinates the retained algebra is $N=B(H)\bar\otimes M_2^a\bar\otimes A_0$, the second interval algebra is $M_2^{b'}\bar\otimes M_2^b\bar\otimes B_0$, and $T$ is the first-factor inclusion into their join $M$. Denote the first $m$ number projection by $P_m$ and write $L_m=B(P_mH)\oplus\mathbb C(1-P_m)$. For even $2\le m\le n$, the unital subalgebra $C_{nm}$ of the number and lag-bit coordinates has the full head on $P_mH\otimes\mathbb C^2_{b'}$, scalar bit-zero singletons at $m<i\le n$, a merged scalar bit-zero tail after $n$, and one scalar bit-one tail after $m$. Set
$$
M_{nm}=C_{nm}\otimes M_2^a\otimes M_2^b\otimes A_m\otimes B_m,\qquad
N_m=L_m\otimes M_2^a\otimes A_m.
$$

Take strictly positive probability vectors $(p_i),(q_i)$, set $Q=\operatorname{diag}(q_i)$ and $P=(\operatorname{diag}(p_i)+|u\rangle\langle u|)/2$, where $u_i=\sqrt{p_i}$. Use the two-qubit density $K_\theta=I_4/16+(3/4)|B_\theta\rangle\langle B_\theta|$, with $B_\theta=(|00\rangle+e^{i\theta}|11\rangle)/\sqrt2$ and $\theta=\pi/2$. The source $\rho$ and reference $\sigma$ have number densities $P$ and $Q$ and two-qubit densities $K_\theta$ and $K_0$, respectively. Both have the independent fair lag bit $b'$ and the common factors $\omega_A,\omega_B$. These fixed faithful states are entangled across the intervals. They admit reference-preserving cutoff expectations $E_{nm}:M\to M_{nm}$ and $F_m:N\to N_m$, with $M_{nm}\cap T(N)=T(N_m)$. Each increasing chain with $m\to\infty$ is ultraweakly dense on both sides. The ambient ordinary Petz return $\tau=(\rho\circ T)\circ R$ replaces $K_\theta$ by $K_0$ in $\rho$.

Writing $p_{>m}=\sum_{i>m}p_i$ and $q_{>m}=\sum_{i>m}q_i$, the actual finite ordinary return $\tau_{nm}$ has qubit density $K_0$. Its number-bit head and bit-one tail agree with those of $\rho_{nm}=\rho|_{M_{nm}}$. Its bit-zero tail cell $A$ has mass $p_{>m}q_A/(2q_{>m})$, against $p_A/2$ under $\rho_{nm}$. The lifted returns converge in predual norm for every lag and the unhalved residual norm tends to $3/(2\sqrt2)$.

**Proof.** The action of a retained number operator on the entire bit-one tail forces a scalar on $(1-P_m)H$. Membership in the full head plus scalar cells forces zero head-to-tail entries. This gives $C_{nm}\cap(B(H)\otimes 1)=L_m\otimes 1$. In the tensor product, take a normal state slice on the second interval factors and on the $A_0$ tail to see that any element of the intersection is in $B(H)\otimes M_2^a\otimes A_m$ in retained coordinates. Further matrix coefficient slices in $M_2^a\otimes A_m$ put each number coefficient in $L_m$. Conversely all such coefficients give operators in the intersection. For $n>m$, the bit-zero singleton at site $m+1$ is present in $C_{nm}$, while its retained counterpart tensored with the bit identity is outside it. Increasing $m,n$ embeds heads and refines cells. The unions contain the finite matrix units on the type I factors and generate both ITPFI factors.

Compression to the head and the normalized $Q$ tail slice give the number expectation $E_m^Q$ onto $L_m$. The expectation onto $C_{nm}$ uses the full head and the normalized $Q\otimes I_2/2$ mean in each scalar cell. Each cell reduces that reference density. Tensor with the qubit identities and the applicable product tail slices to get $E_{nm}$ and $F_m$. They preserve $\sigma$ and $\widehat\sigma=\sigma\circ T$, respectively. On each nested chain both compositions equal the coarser expectation. The cutoff expectations can change the source. In fact the off-diagonal entry $P_{ij}=\sqrt{p_ip_j}/2$ across any nonempty proper number cut proves that every such ambient cut is outside the source centralizer. On $T(N_m)$ the input expectation is the identity. On the retained site $m+1$ when $n>m$, the maps $E_{nm}T$ and $TF_m$ differ because the former retains its bit-zero singleton. Both qubit densities have spectrum $(13,1,1,1)/16$, retained marginal $I_2/2$ and partial-transpose spectrum $(7,7,7,-5)/16$. Their restriction to the internal qubits witnesses entanglement, and $P\ge\operatorname{diag}(p_i)/2$ gives faithfulness. A normal conditional expectation onto the full retained factor would be the identity tensored with a state by bimodularity and factoriality. Preservation of the entangled reference would then force it to be a product.

Use the symmetric KMS pairing $K_\omega(y,x)=\langle\xi_\omega,yJx^*J\xi_\omega\rangle$ with the inner product linear in the second variable. The ordinary transpose is characterized by $K_{\widehat\sigma}(y,R(x))=K_\sigma(T(y),x)$. The reference-preserving expectations compress the pairings, hence $R_{nm}=F_m R|_{M_{nm}}$ by §3. The pairing factors on products. The number-bit transpose for $Q\otimes I_2/2$ is the fair bit slice, and the retained qubit marginal $I_2/2$ returns precisely $K_0$. In finite cutoff coordinates the number density is obtained by applying $E_m^Q$ in the predual and restricting the resulting number-bit state to $C_{nm}$. This leaves the full coherent head $P_mPP_m\otimes I_2/2$, and the returned number law on the tail is proportional to $Q$ with total mass $p_{>m}$. The reported cell masses follow, including the merged bit-zero cell. This calculation uses the complete finite density even when $P_mPP_m$ and $P_mQP_m$ fail to commute.

The lift $\tau_{nm}\circ E_{nm}$ has the same qubit, bit and ITPFI factors as $\tau$, with number density $P_mPP_m+(p_{>m}/q_{>m})(1-P_m)Q(1-P_m)$. Its distance to $P$ is at most $2\sqrt{p_{>m}}+2p_{>m}$ by bounding the head-tail coherences and the equal-trace positive tails. The same bound applies to the source lift since it keeps the same full head and distributes total mass $p_{>m}$ among positive tail blocks. The expected lift is isometric on the cutoff preduals. The trace norm of the difference of the Bell densities is $(3/2)|\sin(\theta/2)|$.

## 10. Sharp entropy and two-boundary criteria

For $m=2K$ and $n=2(K+h)$ with $h\ge0$, choose the fixed site laws
$$
\begin{aligned}
w_k&=\frac{1}{k(k+1)}, & r_k&=2^{-k}, & c&=\frac5{24}, & \delta_k&=\frac{e^{-ck}}{2},\\
(p_{2k-1},p_{2k})&=w_k(\delta_k,1-\delta_k),&
(q_{2k-1},q_{2k})&=r_k(\beta_k,1-\beta_k),
\end{aligned}
$$
where each $\beta_k$ is chosen once from $\{3/5,2^{-k-1/2}\}$. In every fixed choice the $q_i$ are distinct. The two rational constant-choice subsequences are individually injective and compare across sites by $3/2$, which is no power of two. The geometric rare site masses are distinct irrational multiples of $1/\sqrt2$ with rational coefficients, and the geometric common sites have distinct rational parts $2^{-k}$ plus an irrational part of the opposite sign. Thus the common centralizer on the number factor $B(H)$ is scalar. Commuting with $Q$ fixes a diagonal operator, and commuting with $P$ forces its diagonal entries to agree.

Write $a_A=p_A/p_{>m}$ and $b_A=q_A/q_{>m}$ for the conditional laws on the actual bit-zero tail cells. Let $F=p_{>m}D(a\|b)$ and $G=p_{>m}D(b\|a)$, with $D$ denoting Araki entropy or classical KL as appropriate. All logarithms are natural. Set $L=(3/8)\log 13$.

**Theorem 10.1 (Sharp noncentralizer regulator criterion).** For any fixed spectrum above, both ambient reference entropies $D_M(\rho\|\sigma)$ and $D_N(\widehat\rho\|\widehat\sigma)$ are infinite and the finite reference entropies increase to infinity separately along increasing exhaustions. The intrinsic common additive shift loss and the two ambient ordinary-return entropies are all $L$. At finite stages the reference loss and the two ordinary-return entropies satisfy
$$
\operatorname{loss}_{nm}=D(\rho_{nm}\|\tau_{nm})=L+F/2,\qquad
D(\tau_{nm}\|\rho_{nm})=L+G/2.
\tag{20}
$$
As $K\to\infty$ along any increasing exhaustion, each of the following is equivalent to $h/K\to0$: convergence of the loss to $L$, convergence of $D(\rho_{nm}\|\tau_{nm})$ to $L$, $L^1$ convergence of the nonnegative resolvent gap, and $L^1$ convergence of the weighted lower boundary density. The weighted upper boundary density converges in $L^1$ for every lag. Both Schwarz defects vanish identically. Thus convergence of the two weighted boundary densities together, including all their nonnegative components, has the same sublinear criterion. The reverse entropy converges to $L$ exactly when $\sum_{i=1}^h2^{-i}\beta_{K+i}\to0$. In particular all these convergences together hold exactly when both conditions hold.

**Proof of the finite identities and lag estimates.** The Bell log density is $-(\log 16)I+(\log 13)|B_\theta\rangle\langle B_\theta|$ and the squared overlap at $\theta=\pi/2$ is $1/2$. This gives $L$ in both Bell orientations. The head and bit-one block give zero number contribution to the two recovered entropies. On the reference comparison the head term $\operatorname{Tr}U(\log U-\log V)$, for $U=P_mPP_m$ and $V=P_mQP_m$ on the head, cancels even for a noncommuting pair. Both bit tails share the overall reference term $p_{>m}\log(p_{>m}/q_{>m})$ with the retained tail. The conditional bit-zero label term gives $F/2$ in the reference loss. These direct-sum identities prove (20). In either conditional orientation the negative log contribution is bounded by $1/e$ using $-x\log(x/y)\le y/e$ for $0<x<y$. Hence $F\to0$ and $G\to0$ are respectively the tests $\sum_A p_A[\log(a_A/b_A)]_+\to0$ and $\sum_A p_{>m}b_A[\log(b_A/a_A)]_+\to0$.

The total tails are $p_{>m}=1/(K+1)$ and $q_{>m}=2^{-K}$. For $1\le i\le h$ the conditional pair-label probabilities are
$$
A_i=\frac{K+1}{(K+i)(K+i+1)},\qquad B_i=2^{-i},\qquad
A_*=\frac{K+1}{K+h+1},\qquad B_*=2^{-h}.
\tag{21}
$$
Use the indicated Bernoulli weights to split each resolved label into its two sites. The exact forward pair-label cross entropy is $(\log 2)(\sum_i i A_i+hA_*)=(\log 2)(K+1)\sum_{i=1}^h1/(K+i)$ by the tail-sum identity for the truncated offset. The grouped source label entropy after division by $K+1$ is bounded by $\sum_{k>K}w_k\log(1/w_k)=O(\log(K+1)/(K+1))$. Each forward Bernoulli divergence is uniformly bounded since $\delta_k\log(1/\beta_k)=O(k e^{-ck})$ for the geometric choice and both common-site cross terms are bounded. The reverse label divergence is bounded above by its cross entropy, using $-\log A_i\le\log(K+1)+2\log(1+i)$, $-\log A_*=\log(1+h/(K+1))$ and geometric summability. The reverse Bernoulli divergence equals
$$
ck\beta_k+\beta_k\log2+(1-\beta_k)[-\log(1-\delta_k)]-H(\operatorname{Ber}(\beta_k)),
$$
where the last three terms are bounded uniformly. The KL chain rule, the harmonic sum estimate and $\sum_{i\ge1}i2^{-i}=2$ give, uniformly in $h$,
$$
F=(\log2)\log(1+h/K)+O\!\left(\frac{\log(K+1)}{K+1}\right),
\qquad
\frac G2=\frac c2\sum_{i=1}^h2^{-i}\beta_{K+i}
 +O\!\left(\frac{\log(K+1)}{K+1}\right).
\tag{22}
$$
In particular a finite limit $h/K\to r\ge0$ gives loss $L+(\log 2)\log(1+r)/2$, and $h/K\to\infty$ gives divergent loss.

**Proof of the intrinsic loss and boundary assertions.** Already the pair-label measurement of the number factor has finite source Shannon entropy and infinite cross entropy since $\sum_k k w_k=\infty$. Finite head-plus-tail versions of this measurement and data processing give both ambient infinite reference entropies. For the relative modular orientation $\Delta_{\sigma,\rho}$ let $R_{\rho,\sigma}(s)=\langle\xi_\rho,(\Delta_{\sigma,\rho}+s)^{-1}\xi_\rho\rangle$, and let $d(s)=R_{\rho,\sigma}(s)-R_{\widehat\rho,\widehat\sigma}(s)$. The product rule on the tensor Tomita cores gives the spectral law at the actual natural vector. The shared number law $\mu$ dilates the Bell resolvent gap $d_B$, so
$$
d(s)=\int_{(0,\infty)}\lambda^{-1} d_B(s/\lambda)\,d\mu(\lambda).
$$
The identical factors have unit point masses at their natural vectors. The retained qubit law is a unit point mass and the full Bell law has first moment one, giving $d_B\ge0$ by Jensen. Faithfulness excludes an atom at zero. Tonelli gives $\int_0^\infty d(s)\,ds=\int_0^\infty d_B(s)\,ds=L$. More explicitly, for any spectral law $\nu$ of this pair and any $z>0$, the common additive shift satisfies
$$
\int [\log(\lambda+z)-\log z]\,d\nu(\lambda)
=\int_z^\infty\left[\frac1s-\int\frac{d\nu(\lambda)}{\lambda+s}\right]ds.
$$
The integrand before averaging is nonnegative and the shifted mean is finite by the first moment. Subtract the full shifted mean from the retained one at the same $z$ to obtain $\int_z^\infty d(s)\,ds\uparrow L$ as $z\downarrow0$. In the ambient recovered comparison all factors except the Bell pair agree, so its two entropies also equal $L$.

In each algebra the variational expression
$$
R_{\rho,\sigma}(s)=\sup_x\{2\operatorname{Re}\rho(x)-s\rho(x^*x)-\sigma(xx^*)\}
$$
comes from completing the square on the relative Tomita form core. Kaplansky approximation gives monotone pointwise convergence of each scalar resolvent from its cutoff values on both sides, and $d_{nm}(s)\to d(s)$. At first moment one the centered resolvent $R(s)-(1+s)^{-1}$ is nonnegative by Jensen. Its integral is the separate entropy, by the scalar log integral and the bound $\int\log^+\lambda\,d\nu\le1$ on the log-positive part. Monotone convergence therefore proves the separate entropy limits. At each finite stage $\int d_{nm}=L+F/2$ by the same scalar log integral.

For the boundary normalization put $A=\Delta_{\sigma,\rho}$, $B=\Delta_{\widehat\sigma,\widehat\rho}$, $\xi=\xi_\rho$, $\eta=\xi_{\widehat\rho}$. Use the comparison maps given by $C_0(x\eta)=T(x)\xi$ and $C_1=J_M V_\sigma J_N$, where $V_\sigma(x\xi_{\widehat\sigma})=T(x)\xi_\sigma$. They are isometries for all these inclusions, so the two Schwarz densities are zero. The relative Tomita core gives $A^{1/2}C_0=C_1B^{1/2}$ on the form domain. With $v=(A+s)^{-1}\xi$ and $u=(B+s)^{-1}\eta$, expansion and $(A+s)v=\xi$ show that the gap is $s\|v-C_0u\|^2+\|A^{1/2}v-C_1B^{1/2}u\|^2$. The faithful Mellin–Plancherel identity of §2 and Theory #153, Theorem 1.1, yields
$$
\begin{aligned}
\int_0^\infty d(s)\,ds&=\int_{\mathbb R} w_0(t)H_0(t)\,dt+\int_{\mathbb R} w_1(t)H_1(t)\,dt,\\
H_j(t)&=\|A^{-it}\xi-C_jB^{-it}\eta\|^2,\qquad
w_j(t)=\frac{\pi}{\cosh(2\pi t)-(-1)^j}.
\end{aligned}
\tag{23}
$$
The two Mellin multipliers are $\pi/(i\sinh\pi t)$ after cancellation by $C_0\eta=\xi$, and $\pi/\cosh\pi t$, respectively, with Fourier Plancherel factor $1/(2\pi)$. This applies also to the finite cutoffs. In finite matrix standard form Yang's strip vector is $\Gamma(z)=A^z C_0 B^{-z}\eta$. The lower mismatch here is $\|\xi-\Gamma(it)\|^2$ and matches Yang's lower edge after $t\mapsto-t$ with its even weight. The upper edge is $\Gamma(1/2+it)=A^{it}C_1B^{-it}\eta$ with the same variable as in (23). These are almost-everywhere boundary formulas. [Theory #153](https://github.com/the-omega-institute/trureturing-source-theories/blob/8bcd87bb597ed2aad9a8bbe16631e9114f83bb83/docs/develop/theory/YANG_FIXED_CHANNEL_SPLIT_ISING.md) · [Yang v2, Theorem II.1](https://arxiv.org/html/2609.33815v2#S2.Thmtheorem1)

For pointwise boundary convergence use the reference-vector standard-form subspace at each cutoff. Its projection implements the reference expectation, commutes with the modular conjugation and sends $x\xi_\sigma$ to $E_{nm}(x)\xi_\sigma$ on the input (and similarly on the retained side). As in §3, expectation bimodularity intertwines the relative Tomita action for the lifted states on their core. The projection and its complement preserve the graph, and the same is true for the real adjoint, giving reduction of both summands and the natural cone embedding. The finite relative modular operators are the restrictions of the lifted ones. The natural vectors converge by the Powers–Størmer bound. In the fixed ambient standard forms the Tomita core pairs $(x\xi_{\rho_{nm}\circ E_{nm}},x^*\xi_\sigma)$ converge to the corresponding limiting core pairs. Conjugation by the fixed $J$ gives real-adjoint core pairs as well. Approximating the graph and its orthogonal complement with these cores gives strong convergence of the graph projections, including for each fixed positive scaling of the Tomita maps. The first-coordinate compression of the scaled graph projection is a relative modular resolvent. Strong resolvent convergence followed by spectral truncation away from zero and infinity gives strong convergence of the imaginary powers, since the limiting operators are injective. Test the cutoff comparison maps extended by zero on fixed-stage vectors $x\xi_{\widehat\rho_{nm}\circ F_m}$, mapping to $T(x)\xi_{\rho_{nm}\circ E_{nm}}$. The two vectors converge and their limiting test vectors span a dense subspace, which proves strong convergence by the common contraction bound. Apply the same argument to the reference comparison and use the restricted conjugations for $C_1$. This gives pointwise convergence of the mismatches.

The upper density in (23) is bounded by $4w_1$, with $\int w_1=1$, so it converges in $L^1$ for every lag. The gap and the lower density are nonnegative, converge pointwise almost everywhere, and have convergent integrals exactly when $F\to0$, by (20) and (23). Scheffé's lemma gives their claimed $L^1$ equivalences. This completes the boundary and entropy claims.

**Corollary 10.2 (Opposite reverse limits for one fixed experiment).** If $\beta_k=3/5$ everywhere, the reverse excess is $(1-2^{-h})/16+o(1)$ uniformly in $h$. Thus convergence to $L$ is equivalent to eventual alignment $h=0$, the fixed half-lag $h=1$ gives excess $1/32$, and $h\to\infty$ gives excess $1/16$. With the everywhere geometric choice, the reverse excess tends to zero for every lag. For a single fixed mixed reference choose $\beta_k=3/5$ on $[2^{2j},2^{2j+1})$ and $\beta_k=2^{-k-1/2}$ on $[2^{2j+1},2^{2j+2})$ for $j\ge0$. Take the two chains $K=2^{2j}$ and $K=2^{2j+1}$, $j\ge1$, both with $h=\lfloor\sqrt K\rfloor$, $m=2K$ and $n=2(K+h)$. Both remove the forward regulators, and their reverse limits are $L+1/16$ and $L$, respectively.

**Proof.** Equation (22) gives the homogeneous assertions and applies on the mixed windows since $K+h<2K$. Both chains are increasing and have positive lag at every stage. In the constant window at a fixed offset $i$, the reverse modular law on the rare site has weight $2^{-i}(3/5)/[2(K+1)]$ and a negative log eigenvalue of size $cK+O(\log(K+1))$ up to the bounded Bell log spectrum. This is the contribution to reverse log integrability retained by (22) even though the ordinary lifts converge in norm.

**Proposition 10.3 (Failure of uniform normalized state order in all matched partitions).** The two-sided comparison of Theorem 1.1 fails uniformly on any exhaustion of this family with infinitely many positive half-lags.

**Proof.** In any matched partition with $e=T(f)$, some retained block $f$ has a nonzero component $g$ on the coarse number tail with retained qubits and prefix. At a positive lag the images in the two central singleton cells of the first resolved pair $k=K+1$ have positive masses proportional to $p_{2k-1}/2,p_{2k}/2$ under the source and $q_{2k-1}/2,q_{2k}/2$ under the reference. The proportionality factor $(\alpha^a\otimes\omega_A|_{A_m})(g)>0$ is shared. Normalization within the matched corner multiplies both likelihood ratios by the same factor. A two-sided order constant $C$ would require
$$
C^2\ge\max\{Z_k,Z_k^{-1}\},\qquad Z_k=\frac{\delta_k/(1-\delta_k)}{\beta_k/(1-\beta_k)}.
$$
Here $Z_k$ tends exponentially to zero on constant-spectrum stages and to infinity on geometric-spectrum stages, since $c<\log 2$. This argument bounds the order constant even if the matching projections are allowed outside the common centralizer.

## 11. Reverse Petz Rényi regulator thresholds

**Theorem 11.1 (Exact reverse Petz Rényi transfer).** Let $D^P_\alpha(\tau\|\rho)$ be the Petz Rényi divergence of order $\alpha>0$, $\alpha\ne1$, using the moment at $\xi_\tau$ of $\Delta_{\rho,\tau}^{1-\alpha}$ in standard form and the logarithm divided by $\alpha-1$. On the two chains in Corollary 10.2 the ambient divergence is the fixed Bell divergence. At each finite cutoff the exact reverse moment satisfies
$$
\begin{aligned}
\operatorname{Tr}(\tau_{nm}^{\alpha}\rho_{nm}^{1-\alpha})
 &=M_B(\alpha)\left[1+\frac{S_K(\alpha)-1}{2(K+1)}\right],\\
M_B(\alpha)&=\frac{9+(13^\alpha+13^{1-\alpha})/2}{16},\qquad
S_K(\alpha)=\sum_A b_A(b_A/a_A)^{\alpha-1}.
\end{aligned}
\tag{24}
$$
Here the trace uses the finite state densities and $A$ ranges over the actual bit-zero tail cells. At order $\alpha_K=1+x/K$, fixed real $x\ne0$, the limit on the constant-spectrum chain is
$$
L+\frac{3}{10}\frac{e^{cx}-1}{x}.
\tag{25}
$$
The limit on the geometric-spectrum chain is $L$. The continuous value of the excess in (25) at $x=0$ is $1/16$.

At a fixed $0<\alpha<1$ both chains recover the ambient Bell divergence. At fixed $\alpha>1$ the constant-spectrum chain diverges. For the geometric-spectrum chain the finite divergence converges to the ambient value for $1<\alpha<2$, has excess $\log(7/6)$ at $\alpha=2$, and diverges for $\alpha>2$. In particular the geometric-chain limit at order two is $\log(266/39)$.

**Proof.** For the two spectral projections of each Bell density, the overlaps of the upper-upper, upper-lower, lower-upper and lower-lower pairs are $1/2,1/2,1/2,5/2$. Their eigenvalues are $13/16$ and $1/16$. The resulting Bell moment is $M_B(\alpha)$, and its logarithm divided by $\alpha-1$ tends to $L$. Tensor product factors identical in the two experiments contribute unit moments. Direct-sum and product rules on the actual finite densities give (24), since only the conditional bit-zero tail law differs on the number-bit factor.

For $\alpha_K=1+x/K$, the resolved pair-label log ratio $\log(B_i/A_i)$ has size $O(\sqrt K+\log K)$ uniformly, as does the merged-cell log ratio. Common-site Bernoulli log ratios stay bounded. On the constant-spectrum rare sites the within-pair log ratio is $c(K+i)+\log(6/5)$, so $(b_A/a_A)^{x/K}$ tends uniformly to $e^{cx}$ there and to one elsewhere. The constant rare sites have conditional return mass tending to $3/5$. On the geometric-spectrum chain the within-pair rare log ratio is $(c-\log2)(K+i)+(\log2)/2$. Its rescaled magnitude is bounded, while the rare return mass tends to zero. Thus the conditional moment tends to $1+(3/5)(e^{cx}-1)$ or $1$, respectively. The expansion of the logarithm of the bracket in (24), multiplied by $K/x$, gives (25).

For fixed $\alpha>1$ on the geometric-spectrum chain the common site of pair $K+i$ contributes to $S_K(\alpha)/K^{\alpha-1}$ the term
$$
2^{-\alpha i}(1-\beta_{K+i})^\alpha
\left[\frac{(K+i)(K+i+1)}{K(K+1)(1-\delta_{K+i})}\right]^{\alpha-1}.
$$
The bracket tends uniformly to one and geometric summability allows passage to the infinite sum. The rare-site contribution after the same scaling is $O(e^{-[\alpha\log 2-(\alpha-1)c]K})$, by the exact rare weights, with positive exponent coefficient. The scaled merged-cell contribution vanishes by (21). Hence $S_K(\alpha)/K^{\alpha-1}\to(2^\alpha-1)^{-1}$, and the bracket of (24) tends respectively to $1$, $7/6$, or infinity in the three order ranges. At order two $M_B(2)=76/13$. On the constant-spectrum chain the first resolved rare site has conditional returned mass bounded below and conditional source mass of order $e^{-cK}/K$, which forces divergence for every fixed $\alpha>1$. At $0<\alpha<1$, Hölder gives $0<S_K(\alpha)\le1$, so the number contribution to the log moment vanishes on both chains.

## 12. Collective Stein testing as the cutoffs grow

Write $N_{\!c}$ for the number of fresh copies to distinguish it from the retained algebra $N$. A binary effect accepts the null when it fires. Let $\beta_\varepsilon$ be the minimum type II probability over all effects with type I error at most $\varepsilon$. Define the constant-spectrum mark intensity by
$$
b_K=\sum_{i=1}^h 2^{-i}\beta_{K+i}\,\mathbf 1_{\{\beta_{K+i}=3/5\}}.
$$

**Theorem 12.1 (Joint copy and cutoff Stein exponent).** In the fixed mixed experiment of Corollary 10.2, use the actual $\rho_{nm},\tau_{nm}$ for $h=o(K)$ with $K,N_{\!c}\to\infty$. For the reverse null $\tau_{nm}$ and alternative $\rho_{nm}$ suppose $b_K\to b$. For each $0<\varepsilon<1$ write $e=-N_{\!c}^{-1}\log\beta_\varepsilon$. If $N_{\!c}/K\to0$, then $e\to L$. If $N_{\!c}/K\to\infty$, then $e\to L+cb/2$. If $N_{\!c}/K\to\lambda\in(0,\infty)$ and $b>0$, set
$$
s_j=cj/\lambda,\qquad F_j=\Pr(\operatorname{Pois}(\lambda b/2)\le j),\qquad F_{-1}=0.
$$
For $F_{j-1}<\varepsilon<F_j$ the exponent tends to $L+s_j$. At $\varepsilon=F_j$ it satisfies
$$
L+s_j\le\liminf e\le\limsup e\le L+s_{j+1}.
\tag{26}
$$
The two outer bounds are attained by copy schedules with the same limiting $\lambda$ along subsequences of the given cutoff chain. On the constant-spectrum chain the explicit schedules in Proposition 12.2 attain them. For $b=0$ the exponent tends to $L$ at every interior level at any copy scale. With source null $\rho_{nm}$ and alternative $\tau_{nm}$, $e\to L$ at every interior level for all joint sequences with $h=o(K)$. At $\varepsilon=0$ faithfulness gives $\beta_0=1$. At $\varepsilon=1$ the zero effect gives $\beta_1=0$.

**Proof of the reduction and classical limit.** Read the central block record of $C_{nm}$, taking the coherent head as one block. Compression to each block string and a positive unital slice with its common conditional number density and common prefix densities sends every effect to a collective effect on the $N_{\!c}$ two-qubit factors for each record. Both expectations are preserved. Conversely, tensor such effects with identities on the sliced coordinates and take their block sum. This correspondence applies also to POVMs. The experiment is exactly the product of an independent classical record and the fixed faithful Bell pair $K_0$ versus $K_\theta$ in the reverse orientation.

Let $\mathsf A_K,\mathsf B_K$ be the full one-copy classical laws under the source and return. Common blocks have zero log likelihood. The differing bit-zero tail has mass $p=1/[2(K+1)]$ under either law and has conditional laws $a,b$ of (21). Under $\mathsf B_K$ the classical log likelihood $\ell=\log(\mathsf B_K/\mathsf A_K)$ is, on each resolved site, the label term $-i\log 2+\log((K+i)(K+i+1)/(K+1))$ plus the within-pair log ratio. The merged term is $-h\log 2+\log((K+h+1)/(K+1))$. The constant-spectrum rare site adds $c(K+i)+\log(6/5)$, while the geometric-spectrum rare site adds $(c-\log 2)(K+i)+(\log 2)/2$. Common-site terms stay bounded. If $I$ marks the constant-spectrum rare sites, $\Pr_{\mathsf B_K}(I=1)=p b_K$ and $\ell=cK I+U$, with
$$
\mathbb E_{\mathsf B_K}|U|
=O\left(p\left[1+\log(K+1)+b_K(h+\log(K+1))
     +2^{-K-1/2}(K+h+\log(K+1))\right]\right).
\tag{27}
$$
For the common and merged terms use $\sum_i i2^{-i}\le2$ and $h2^{-h}\le1$. The contribution of the average remainder over $N_{\!c}$ copies therefore vanishes in $L^1$ uniformly in $N_{\!c}$. For $h=0$ the two laws agree exactly.

The count of marks has law $\operatorname{Bin}(N_{\!c},p b_K)$. For $N_{\!c}/K\to0$ the probability of at least one mark vanishes. For a finite positive limit $\lambda$ the count converges to $\operatorname{Pois}(\lambda b/2)$ and each mark contributes $cK/N_{\!c}\to c/\lambda$ to the average log likelihood. For $N_{\!c}/K\to\infty$ the mean of the mark contribution tends to $cb/2$ and the variance is $O(K/N_{\!c})$. When $b=0$, the mean of the nonnegative mark contribution is $cKp b_K	o0$ regardless of the copy schedule. In the forward orientation the one-copy log likelihood has mean $F/2$ and its negative part has expectation at most $p$ by $x\log(y/x)\le y-x$ on the bit-zero tail cells with $x\le y$. Its absolute expectation is at most $F/2+2p\to0$, so the forward average converges to zero in $L^1$ for every copy schedule.

**Proof of the optimal exponent.** Write $\ell_{N_{\!c}}$ for the total classical log likelihood, $P_J,S_J$ for the classical null and alternative probabilities of record $J$, and $\omega,\nu$ for the fixed qubit null and alternative. The qubit entropy is $L$ in either orientation. A direct quantum Stein test of alternative exponent at least $L-\zeta$ and null rejection $o(1)$ can be gated on $\ell_{N_{\!c}}/N_{\!c}\ge a$. The combined type II probability is at most $e^{-N_{\!c}(L+a-\zeta)}$ and type I is at most $\Pr(\ell_{N_{\!c}}/N_{\!c}<a)+o(1)$.

For the converse suppose an effect with type II at most $e^{-N_{\!c}(L+a+\zeta)}$ uses the arbitrary collective qubit effect $Q_J$ at record $J$. On $E=\{J:\ell_{N_{\!c}}/N_{\!c}\le a\}$ the weighted sum $\sum_{J\in E}P_JQ_J$ is itself an effect. Its qubit alternative acceptance is at most $e^{N_{\!c}a}\beta_\varepsilon$ when the original effect is optimal, since $P_J=S_J e^{\ell_{N_{\!c}}(J)}$. The qubit strong converse forces its null acceptance to zero on any subsequence obeying the exponent bound. The combined test has null acceptance at most $\Pr(E^c)+o(1)$. Finite-dimensional compactness gives an optimal effect and faithfulness gives positive type II at interior levels. Thresholds above and below a deterministic limit or the relevant Poisson support point now give the stated conclusions, using continuity thresholds strictly between support points where applicable. At $\varepsilon=F_j$ use a threshold just below $s_j$ for the direct bound and just above $s_{j+1}$ for the converse. [Hiai–Petz](https://doi.org/10.1007/BF02630087) · [Ogawa–Nagaoka](https://arxiv.org/abs/quant-ph/9906090)

For sharpness of (26) on a chain with $b>0$, $F_j$ as a function of the limiting ratio has strictly negative derivative $-(b/2)\Pr(\operatorname{Pois}(\lambda b/2)=j)$. Ratios sufficiently close from below place the fixed level inside the atom $j$ interval, and ratios from above place it inside the atom $j+1$ interval. For ratios tending to $\lambda$ on each side, choose successively larger cutoffs from the same chain where the interior exponent for the corresponding fixed ratio is within a vanishing tolerance of its limit. This diagonal procedure attains both adjacent exponents. Interleaving the two subsequences can make the exponent fail to have a limit at equality.

**Proposition 12.2 (Explicit copy schedules at a Poisson boundary).** In the mixed constant-spectrum chain $K=2^{2j}$ with $h=\lfloor\sqrt K\rfloor$, let $\varepsilon=\Pr(\operatorname{Pois}(3\lambda/10)\le l)$ for fixed $\lambda>0$ and $l\ge0$ an integer. For
$$
N_{\!c,\pm}(K)=\left\lfloor K(\lambda\pm K^{-1/8})\right\rfloor,
$$
the reverse exponent tends to $L+(l+1)c/\lambda$ on the plus schedule and $L+lc/\lambda$ on the minus schedule.

**Proof.** The mark count has mean $3\lambda/10\pm(3/10)K^{-1/8}+O(K^{-1})$, since $b_K=(3/5)(1-2^{-h})$. Le Cam's bound is $O(K^{-1})$ in total variation for approximation by a Poisson law at that mean. The derivative of its CDF at $l$ with respect to the mean is the negative of the Poisson mass at $l$. Consequently the probability of count at most $l$ is $\varepsilon\mp a_1 K^{-1/8}+o(K^{-1/8})$ for $a_1>0$. For any threshold $a_0$ strictly between neighboring points $lc/\lambda$ and $(l+1)c/\lambda$, the event $\ell_{N_{\!c}}/N_{\!c}\le a_0$ differs from count at most $l$ with probability $O(K^{-1/2})$. This follows from the fixed separation of the adjacent points for large $K$ and (27) with Markov's inequality. The CDF deficit or surplus therefore dominates the classification error.

For fixed slack $\zeta>0$, the direct qubit test at rate $L-\zeta$ has exponentially small type I error by the quantum Hoeffding bound. For example its threshold test has a bound $e^{-N_{\!c}(1-s)(D^P_s(\omega\|\nu)-L+\zeta)}$ for a fixed $s<1$ sufficiently near one. This preserves the plus schedule's deficit at threshold $a_0$. For the minus schedule and rate above $L+a_0+\zeta$, apply binary data processing for sandwiched Rényi divergence at an order $\alpha>1$ sufficiently close to one to the averaged qubit effect. Its null acceptance is at most $e^{-N_{\!c}(\alpha-1)\zeta/(2\alpha)}$, since its alternative acceptance is at most $e^{-N_{\!c}(L+\zeta)}$ and the one-copy sandwiched divergence is below $L+\zeta/2$. This cannot offset the classical surplus. Let $a_0$ tend to the appropriate adjacent point and $\zeta\downarrow0$, then use (26) for the opposite bounds. [Le Cam](https://doi.org/10.2140/pjm.1960.10.1181) · [Audenaert, Nussbaum, Szkoła and Verstraete](https://arxiv.org/abs/0708.4282)

On the geometric chain $b_K=0$. The reverse discrepancy between the two chains is absent for $N_{\!c}=o(K)$ and equals $1/16$ for $K=o(N_{\!c})$. At a finite positive ratio it is governed by the type I level. For example the two chains give the same exponent when $0<\varepsilon<e^{-3\lambda/10}$, and equality at that first Poisson CDF boundary already allows the two limits in Proposition 12.2.

## 13. Source scope and reproduction

Yang v2 §II.1 defines the strip notation and the averaged recovery. Theorem II.1 is in §II.2. Its (II.5) is the scalar weighted two-boundary formula, with the lower-edge reflection specified in §10 here. Its (II.6) gives the rotated recovery estimate. The return used in §§9–12 is the ordinary transpose at rotation zero. For the faithful experiment constructed here, §10 proves precisely the weighted boundary identity and its cutoff limits under the stated criterion, including the case of two infinite separate reference entropies. The separate Green surface identity (II.7), the test-operator identity in §II.2 Theorem II.2, and the general setting of §V.3 remain outstanding beyond this family and these claims. The independent audit used the archived v2 HTML with SHA-256 0f168c7fb0180e349f5ab1583ed07c7596f8f517dc216f5ea0709081e2e99a5d. The precursor records the v2 TeX source and its digest. [Theorem II.1](https://arxiv.org/html/2609.33815v2#S2.Thmtheorem1) · [Yang v2 §V.3](https://arxiv.org/html/2609.33815v2#S5.SS3) · [v2 submission](https://arxiv.org/src/2609.33815v2)

Theory #153 supplies the split geometry, common-shift and Mellin identities, and local testing on a moving-reference construction. Its #179 continuation, §§10–12, already proves exact all-copy reduction and Poisson and Gaussian cutoff scales for equal-prior risk in that experiment. Theory #201, the preceding part of this volume, supplies the expected-cutoff transpose and the sufficient normalized state-order criterion. Its §8 and the earlier Powers example supply an exact-intersection construction and a forward harmonic lag mechanism. Theory #143 gives positive finite co-infinite loss in reference replacement, and #189 §§90–92 concerns a separate retained-rank-two obstruction. The contribution here is the fixed-pair sharp forward and reverse criterion, the two reverse entropy limits inside sublinear lag, and their exact Rényi transfer. [Theory #153](https://github.com/the-omega-institute/trureturing-source-theories/pull/153) · [Theory #179](https://github.com/the-omega-institute/trureturing-source-theories/pull/179) · [Theory #201](https://github.com/the-omega-institute/trureturing-source-theories/pull/201) · [Theory #143](https://github.com/the-omega-institute/trureturing-source-theories/pull/143) · [Theory #189](https://github.com/the-omega-institute/trureturing-source-theories/pull/189)

Theory #125 §69 and #197 §96 give Poisson testing limits for other actual Petz pairs, and #166 gives fixed-error information-spectrum thresholds for a different compound testing problem. The noncentralizer proof accompanying this continuation supplies the rare-site mechanism and the full cutoff fixture. Section 12 extends this construction to the joint fixed-type-I Stein exponent on this fixture for arbitrary collective tests, including the orientation dependence and the attainable equality bounds. The attribution is to the checked sources. [Theory #125](https://github.com/the-omega-institute/trureturing-source-theories/pull/125) · [Theory #197](https://github.com/the-omega-institute/trureturing-source-theories/pull/197) · [Theory #166](https://github.com/the-omega-institute/trureturing-source-theories/pull/166)

The research proof and its independent audit were written in separate runs. Section 11 uses the transfer proved in §7 of the regulator audit. The subsequent testing proof and critical-boundary companion were independently audited in a further run. The regulator replay includes 48 small finite-matrix Petz and entropy checks. The audited revision of the Stein replay checks the actual two dyadic schedules, crossing windows and scalar zero-count probabilities at $N_{\!c}=K$. The independent audits check scalar quantities separately, while the proofs establish the operator and limiting claims. The accompanying files preserve those research and audit inputs as received. [Regulator proof](../yang-typeiii-noncentralizer-regulators-20261202/proof.txt) · [Regulator audit](../yang-typeiii-noncentralizer-regulators-20261202/audit.txt) · [Regulator replay](../yang-typeiii-noncentralizer-regulators-20261202/replay.py) · [Stein proof](../yang-typeiii-noncentralizer-regulators-20261202/stein/proof.txt) · [Critical boundary](../yang-typeiii-noncentralizer-regulators-20261202/stein/critical-boundary.txt) · [Stein audit](../yang-typeiii-noncentralizer-regulators-20261202/stein/audit.txt) · [Stein replay](../yang-typeiii-noncentralizer-regulators-20261202/stein/replay.py)

## 追加锚（本行以下为增补区）

## 14. Synchronized copy counts at a Poisson boundary

Use the actual high stays of Theory #222 §§9–12, with $K=4^k$, $h=\lfloor\sqrt K\rfloor$, $m=2K$ and $n=2(K+h)$. The null is the ordinary Petz return $\tau_{nm}$ and the alternative is the source $\rho_{nm}$. Write $N_{\!c}=\lambda K+s_K$ for the integer copy count, where $\lambda>0$ and $s_K$ is bounded. Put $c=5/24$, $D=(3/8)\log 13$ (the Bell-pair entropy denoted by $L$ in §12) and $\nu=3/10$. Fix an integer $j\ge0$, set $\mu=\nu\lambda$, and take type I level $\varepsilon=F_j(\mu)=\Pr(\operatorname{Pois}(\mu)\le j)$ and exponent $e=-N_{\!c}^{-1}\log\beta_\varepsilon$. Here $\pi_j=e^{-\mu}\mu^j/j!$. The proof and independent audit derive the coefficients by different methods. The Decimal replay checks their signs and sizes. [Theory #222](https://github.com/the-omega-institute/trureturing-source-theories/pull/222) · [Proof](../yang-stein-synchronized-boundary-20261202/proof.txt) · [Independent audit](../yang-stein-synchronized-boundary-20261202/audit.txt) · [Replay](../yang-stein-synchronized-boundary-20261202/replay.py)

**Lemma 14.1 (Superpolynomial classification by the rare count).** The count $J$ of resolved rare sites in the bit-zero tail has null law $\operatorname{Bin}(N_{\!c},p_K)$ with $p_K=\nu(1-2^{-h})/(K+1)$. For each fixed $a$ strictly between $jc/\lambda$ and $(j+1)c/\lambda$, either null event $\ell_{N_{\!c}}/N_{\!c}<a$ or $\ell_{N_{\!c}}/N_{\!c}\le a$ differs from $J\le j$ with probability at most $\exp(-C_0\sqrt K\log K)$ for some $C_0>0$ and all sufficiently large $K$, hence $o(K^{-d})$ for every fixed $d>0$.

Proof. The resolved window lies in a single high stay, with conditional return pair weights $2^{-i}$ and rare share $3/5$. Multiply their geometric sum by the null bit-zero tail mass $1/[2(K+1)]$ to get $p_K$. By (21) and the site log ratios in §12, the one-copy log likelihood is $cKI+U$, where $I$ marks these rare sites, $U$ vanishes off the bit-zero tail, and $|U|\le C(h+\log(K+1))$. The threshold has a fixed positive gap from all $cKJ/N_{\!c}$ for large $K$. Crossing that gap via $\sum U$ requires at least $M_K\asymp\sqrt K$ tail visits. The visit count is binomial with bounded mean, so the Chernoff bound $(\mathrm e C_1/M_K)^{M_K}$ gives the stated rate.

**Proposition 14.2 (The binomial correction at bounded offsets).** Put $s_*=(1-\nu/2)\lambda+j/2$ and $B=j^2+j\mu+2j-2\mu^2$. Uniformly for bounded $s_K$,
$$
\Pr(J\le j)-F_j(\mu)=\frac{\nu\pi_j(s_*-s_K)}{K}+O(K^{-2}).
\tag{28}
$$
Along exact alignment $s_K=s_*$,
$$
\Pr(J\le j)-F_j(\mu)=\frac{\nu^2\pi_j B}{24\mu K^2}+O(K^{-3}),
\tag{29}
$$
and integer copy counts exclude $B=0$ at alignment.

Proof. Write $Z=z-1$. Since $2^{-h}$ is smaller than every fixed inverse power of $K$, expansion of $N_{\!c}\log(1+p_K Z)$ on a fixed disk gives
$$
\mu Z+\frac{a_1 Z+b_1Z^2}{K}
+\frac{-a_1 Z+b_2Z^2+c_2Z^3}{K^2}+O(K^{-3}),
$$
where $a_1=\nu(s_K-\lambda)$, $b_1=-\mu\nu/2$, $b_2=-\nu^2(s_K-2\lambda)/2$ and $c_2=\mu\nu^2/3$. Exponentiate and sum the coefficients of $z^0$ through $z^j$. Cauchy's formula preserves the uniform remainder, and each factor $Z^r$ multiplying $e^{\mu Z}$ acts as $\partial_\mu^r$ on $F_j(\mu)$. Thus the first coefficient is $a_1F_j'+b_1F_j''$, which gives (28) using $F_j'=-\pi_j$ and $\pi_j'/\pi_j=(j-\mu)/\mu$.

At alignment $a_1=\nu(j-\mu)/2$. The second coefficient is $-a_1F_j'+(b_2+a_1^2/2)F_j''+(c_2+a_1b_1)F_j'''+(b_1^2/2)F_j^{(4)}$. With $d=j-\mu$, the remaining derivative ratios are $\pi_j''/\pi_j=(d^2-j)/\mu^2$ and $\pi_j'''/\pi_j=(d^3-3jd+2j)/\mu^3$. Substitution yields (29).

At alignment, $N_{\!c}=(K+17/20)\lambda+j/2$ forces $\mu$ rational. For $j=0$, $B=-2\mu^2$. For $j\ge2$, the discriminant $9j^2+16j$ of the equation $B=0$ lies strictly between $(3j+2)^2$ and $(3j+3)^2$. For $j=1$, the positive root $\mu=3/2$ gives $N_{\!c}=5K+19/4$, which is nonintegral.

**Theorem 14.3 (Selection of the adjacent Stein exponents).** At the stated type I level the following limits apply over arbitrary collective effects.

- For $N_{\!c}=\lfloor\lambda K\rfloor$, the exponent converges to $D+jc/\lambda$.
- For bounded offsets at a fixed positive distance below $s_*$, the limit is $D+jc/\lambda$. For bounded offsets at a fixed positive distance above $s_*$, the limit is $D+(j+1)c/\lambda$. Each rule applies along any subsequence satisfying its separation.
- Along exact alignment the limit is $D+jc/\lambda$ when $B>0$ and $D+(j+1)c/\lambda$ when $B<0$.

Proof. Lemma 14.1 transfers the sign and leading size of the CDF gap in (28) or (29) to either classical threshold between adjacent points. A negative gap leaves polynomial slack in the type I budget. Gate the fixed Bell-pair Hoeffding test of type II exponent at least $D-\zeta$ on $\ell_{N_{\!c}}/N_{\!c}\ge a$. Its exponentially small null rejection fits within that slack, and the change of classical measure gives type II exponent at least $D+a-\zeta$.

For a positive gap, let $E=\{\ell_{N_{\!c}}/N_{\!c}\le a\}$. If a collective test had type II probability at most $e^{-N_{\!c}(D+a+\zeta)}$, the null-weighted sum of its conditional Bell effects over $E$ would have Bell alternative acceptance at most $e^{-N_{\!c}(D+\zeta)}$. Binary data processing at a sandwiched Rényi order slightly above one gives exponentially small Bell null acceptance for this sum, as in Proposition 12.2. Its contribution cannot compensate the polynomial surplus $\Pr_{\rm null}(E)-\varepsilon$, so the test would exceed the type I budget. Let $a$ tend to the upper point for the direct bound or the lower point for the converse, and let $\zeta\downarrow0$. The opposite inequalities follow from (26). Finally, rounding down gives $-1<s_K\le0<s_*$, so (28) has positive sign uniformly.

## 追加锚（本行以下为增补区）

## 15. Observed Poisson copy clocks at the Stein boundary

Use the high stays of §§9–12 and §14, with $K=4^k$ for integers $k\ge1$, $h=\lfloor\sqrt K\rfloor$, $m=2K$ and $n=2(K+h)$. The ordinary Petz return $\tau_{nm}$ is the null and the source $\rho_{nm}$ is the alternative. Under both hypotheses the same state-independent clock draws $N\sim\operatorname{Pois}(\Lambda_K)$, and the test receives $N$ together with the $N$ copies. The budget is a single unconditional type I bound over the direct sum of copy-count sectors. Fix $\lambda>0$ and an integer $j\ge0$. Set $M=\lambda K$, $\nu=3/10$, $c=5/24$, $\mu=\nu\lambda$, and $\varepsilon=F_j(\mu)$, where $F_j(v)=\Pr(\operatorname{Pois}(v)\le j)$. Write $D=(3/8)\log 13$, $a_0=jc/\lambda$, $a_1=(j+1)c/\lambda$, $E_i=D+a_i$, and $e_K=-M^{-1}\log\beta_K$, where $\beta_K$ is the optimal type II error at this budget.

The signed calibration proof uses the finite states of Theory #222 and the number law of Theory #228. The exactly calibrated clock has a separate proof and independent audit. [Theory #222](https://github.com/the-omega-institute/trureturing-source-theories/pull/222) · [Theory #228](https://github.com/the-omega-institute/trureturing-source-theories/pull/228) · [Signed proof](../yang-poisson-clock-calibration-20261202/proof.txt) · [Signed audit](../yang-poisson-clock-calibration-20261202/audit.txt) · [Exact-calibration proof](../yang-poisson-clock-calibration-20261202/exact-calibration.txt) · [Exact-calibration audit](../yang-poisson-clock-calibration-20261202/exact-calibration-audit.txt)

**Lemma 15.1 (Exact mark law and exponential likelihood classification).** Let $P,Q$ be the null and alternative laws of the full classical record formed by $N$ and the string of central number-bit blocks. Write $S=\log(dP/dQ)$ and let $J$ count the resolved rare sites in the bit-zero tail. Under $P$,
$$
J\sim\operatorname{Pois}(\Lambda_K p_K),\qquad
p_K=\frac{\nu(1-2^{-h})}{K+1}.
$$
If $\Lambda_K/M\to1$, then for every fixed $u>0$ and $0<t<1$,
$$
P(|S-cKJ|>uM)\le \exp[-tuM+O_t(K^t)].
$$
For every fixed integer $l\ge0$ and fixed $a$ strictly between $lc/\lambda$ and $(l+1)c/\lambda$, the null probabilities of the symmetric differences of $\{J\le l\}$ with $\{S/M<a\}$ and with $\{S/M\le a\}$ are exponentially small in $M$.

Proof. Keep the coherent head as one block. The common Poisson weight for $N$ cancels in the likelihood ratio, so $S$ is the sum of the one-copy number log likelihoods. The null bit-zero tail has mass $1/[2(K+1)]$. Its conditional pair weights are $2^{-i}$ for $1\le i\le h$, with resolved rare share $3/5$, and its merged weight is $2^{-h}$. The probability of a mark is therefore $p_K$. Conditional on $N$, the count is binomial with parameters $N,p_K$. Averaging its generating function $(1+p_K(z-1))^N$ over the clock gives $\exp(\Lambda_K p_K(z-1))$.

Write the one-copy log likelihood as $cK$ times the mark indicator plus $U$. At resolved offset $i$ the label contributes $-i\log 2+\log((K+i)(K+i+1)/(K+1))$. The residual within-pair term is uniformly bounded at a common site and equals $ci+\log(6/5)$ at a marked site. Since $0<c<\log 2$, the resolved remainders obey $|U|\le\log K+i\log 2+C$ for a constant $C$ independent of $K,i$. At the merged site $U=-h\log 2+\log(1+h/(K+1))$, and off the bit-zero tail $U=0$. For fixed $0<t<1$ the conditional moment of $\exp(t|U|)$ given a tail visit is $O_t(K^t)$, using the sum of $2^{-(1-t)i}$ and the merged contribution. The visit count is Poisson with mean $\Lambda_K/[2(K+1)]=O(1)$. The compound Poisson moment then gives $\log\mathbb E_P\exp(t\sum|U|)=O_t(K^t)$. Markov's inequality yields the bound, and choosing $u$ below both distances to the endpoints of the gap proves the classification. At a fixed negative threshold the same estimate gives exponentially small null mass because $J\ge0$.

**Theorem 15.2 (Endpoint selection for nonzero subexponential calibration gaps).** Suppose $\Lambda_K/M\to1$ and put $\zeta_K=\Lambda_K p_K-\mu$. If $\zeta_K\to0$, is eventually strictly negative, and $-\log|\zeta_K|=o(K)$, then $e_K\to E_0$. Under the same convergence and rate assumptions with eventually strictly positive $\zeta_K$, one has $e_K\to E_1$. Each conclusion also holds on any subsequence meeting the corresponding assumptions.

Proof. For a fixed $a\in(a_0,a_1)$ put $B_a=\{S/M<a\}$. With $\pi_j(v)=e^{-v}v^j/j!$, differentiation gives $F_j'(v)=-\pi_j(v)$. Lemma 15.1 therefore gives
$$
P(B_a)-\varepsilon=-\pi_j(\mu)\zeta_K(1+o(1)).
$$
Its magnitude dominates $\exp(-qM)$ for every fixed $q>0$. For each fixed $0<\delta<1$, Poisson Chernoff bounds give exponentially small $P(A_\delta^c)$ for $A_\delta=\{|N/M-1|\le\delta\}$. Intersecting $B_a$ with $A_\delta$ preserves the signed asymptotic. With thresholds in the adjacent gaps below $a_0$ or above $a_1$, classification gives a deficit or surplus with a strictly positive limiting magnitude. At $j=0$ the negative threshold below $a_0$ uses the last observation of Lemma 15.1.

For any effect, pinching in $N$ and the central block strings and slicing with the common conditional number and prefix densities preserve both errors, as in §12. The resulting effect for each record $x$ acts on the $N$ copies of the faithful Bell pair $\omega=K_0$, $\sigma=K_{\pi/2}$, with $D(\omega\|\sigma)=D$. Conversely, a family of such effects lifts to a physical effect by taking the block sum with identities on the sliced factors. The zero-copy sector is scalar. Write $f(x),g(x)$ for the conditional null and alternative acceptances on record $x$, $A(H)=\int_H f\,dP$ for an event $H$, and $\beta=\int g\,dQ$. The optimum is attained because the record set is countable with compact effect sets, and a diagonal subsequence of a minimizing sequence converges record by record. Bounded convergence preserves both errors. Faithfulness and $\varepsilon<1$ imply $\beta_K>0$.

For $0<\eta<D$ the fixed Bell pair admits tests at every sufficiently large $N$ with null rejection at most $\exp(-\gamma_\eta N)$ for some $\gamma_\eta>0$ and alternative acceptance at most $\exp[-N(D-\eta)]$ by the quantum Hoeffding bound. If $P(B_a)$ has a deficit of the above size, reject on $B_a\cup A_\delta^c$ and use those tests on the other records. Their null rejection together with $P(A_\delta^c)$ fits within the deficit for large $K$. Since $dQ=e^{-S}dP$, the type II error is at most $\exp[-M(a+(1-\delta)(D-\eta))]$. Taking $\delta,\eta\downarrow0$ gives a liminf of at least $D+a$.

For the converse let $D_\alpha$ be the sandwiched Rényi divergence of $\omega$ relative to $\sigma$ at order $\alpha>1$, and put $r=(\alpha-1)/\alpha$. Additivity and binary data processing give $f(x)\le e^{rND_\alpha}g(x)^r$. This includes $g(x)=0$ by faithfulness. On any event $H$ with $N\le n_*$ and $S\le s_*$, Hölder's inequality and $dP=e^S dQ$ give
$$
A(H)\le e^{r n_*D_\alpha}P(H)^{1-r}[e^{s_*}\beta]^r .
$$
If $P(B_a\cap A_\delta)$ has the stated surplus, the type I constraint forces $A(B_a\cap A_\delta)\ge P(B_a\cap A_\delta)-\varepsilon$. For any fixed $\eta>0$, choose $\delta$ small and $\alpha$ close enough to one that $(1+\delta)D_\alpha<D+\eta/2$. If $\beta\le e^{-M(D+a+\eta)}$, the bound with $n_*=(1+\delta)M$ and $s_*=aM$ makes that acceptance exponentially small, contradicting the surplus. Thus the limsup is at most $D+a$.

The neighboring gaps give the outer bounds $E_0$ and $E_1$. In the critical interval, $\zeta_K>0$ gives a deficit so the direct threshold can approach $a_1$, and $\zeta_K<0$ gives a surplus so the converse threshold can approach $a_0$. The same limits hold with normalization by $\Lambda_K$ because $\Lambda_K/M\to1$.

**Corollary 15.3 (Exact signed law for the fixed-parameter clock).** Let $x_K=2^{-h}$ and $\Lambda_K=\lambda(K+1)(1+b x_K)$ for fixed $b\in\mathbb R$, using the clock for sufficiently large $K$ so its mean is positive. Then the exact calibration gap is
$$
\zeta_K=\mu\big[(b-1)x_K-bx_K^2\big].
$$
The limit of $e_K$ is $E_0$ for $b\le1$ and $E_1$ for $b>1$. At $b=1$ the gap is exactly $-\mu\,2^{-2h}$.

Proof. The product $(1+b x_K)(1-x_K)$ in $\Lambda_Kp_K/\mu$ gives the identity. For $b\ne1$ the linear term determines the eventual sign. In every case $-\log|\zeta_K|=O(\sqrt K)$, so Theorem 15.2 applies.

**Theorem 15.4 (Strict interior bounds at exact calibration).** Use $\Lambda_K=\lambda(K+1)/(1-2^{-h})$, so $\zeta_K=0$ and $P(J\le j)=\varepsilon$ for every $K$. For every fixed $\lambda>0$ and integer $j\ge0$ there are constants $\kappa_-,\kappa_+>0$ such that
$$
E_0+\kappa_-\le\liminf_{K\to\infty}e_K
\le\limsup_{K\to\infty}e_K\le E_1-\kappa_+ .
$$

Proof. Put $G_-=\{J\le j\}$, $G_+=\{J\ge j+1\}$ and $\Delta=a_1-a_0$. The type I error is exactly $\varepsilon+\int_{G_+}(1-f)\,dP-A(G_-)$. Thus feasibility is equivalent to rejection on $G_+$ being at most acceptance on $G_-$.

For a fixed integer $l\ge0$ and $|d|<1$ define $C_{l,d}$ by requiring $l$ visits to the first marked cell, no other visits to the bit-zero tail, and $m_K=\lfloor(1+d)M\rfloor-l$ visits outside that tail. Here $m_K\ge0$ for all sufficiently large $K$. The three independent Poisson counts have means $u_K=3\lambda/[20(1-2^{-h})]$, $\theta_K-u_K$ and $v_K=\lambda(K+1/2)/(1-2^{-h})$, where $\theta_K=\lambda/[2(1-2^{-h})]$. On this event $N=\lfloor(1+d)M\rfloor$, $J=l$ and $S=l[c(K+1)+\log((3/5)(K+2))]$. The term for outside-tail visits vanishes. The null mass is $e^{-\theta_K}u_K^l/l!\,\cdot e^{-v_K}v_K^{m_K}/m_K!$. Since the first factor tends to a positive constant and $v_K=M+O(1)$, Stirling's formula gives
$$
P(C_{l,d})=\exp[-M I(1+d)+O(\log M)],\qquad
I(z)=z\log z-z+1.
$$
In particular $I(1+d)=O(d^2)$ as $d\to0$.

For the lower bound choose $0<d_0<1/2$ and $0<\eta_0<D$ small enough that $(1-d_0)(D-\eta_0)+a_1-\eta_0\ge E_0+\Delta/2$. On $G_+$ reject unless $|N/M-1|\le d_0$ and $S/M\ge a_1-\eta_0$, and use the Bell test at exponent $D-\eta_0$ on the retained records. The two restrictions and the Bell test cost total null rejection at most $e^{-b_0M}$ on $G_+$ for some $b_0>0$, by Poisson concentration and Lemma 15.1. The alternative acceptance on $G_+$ is at most $e^{-M(E_0+\Delta/2)}$ by change of measure.

Choose a fixed $d_+>0$ small enough that $I(1+d_+)<b_0$ and $d_+D/2<\Delta/2$. On $G_-$ accept only through the Bell test on $C_{j,d_+}$ with per-copy exponent $D-\eta_1$, where $\eta_1=d_+D/[4(1+d_+)]$. Its null acceptance is at least $(1-o(1))P(C_{j,d_+})$, which exceeds $e^{-b_0M}$ eventually. Hence the exact type I budget holds. Its alternative cost is at most $\exp[-M(a_0+(1+d_+)(D-\eta_1)+o(1))]$. Since $(1+d_+)(D-\eta_1)=D+3d_+D/4$, the combined test gives $\kappa_-=d_+D/2$.

For the upper bound consider effects with $\beta\le e^{-RM}$ for $R\ge E_0+\Delta/2$. Choose $\eta>0$, $0<d_1<1/2$ and $\alpha>1$ so that $\eta+(1+d_1)D_\alpha\le D+\Delta/4$. On $G_-$ the records with $S/M>a_0+\eta$ or $N/M>1+d_1$ have exponentially small null mass. The integrated Rényi inequality on the other records bounds their null acceptance by $e^{-r\Delta M/4}$. Consequently $A(G_-)\le e^{-b_1M}$ for some $b_1>0$ uniformly over these effects for large $K$.

Take $d_->0$ small with $d_-D/2<\Delta/2$, $I(1-d_-)<b_1$ and $I(1-d_-)<d_-D/8$. Set $R=E_1-d_-D/2$ and $H=C_{j+1,-d_-}\subseteq G_+$. Dividing the integrated Rényi bound by $P(H)$ and using constant $S,N$ on $H$ gives, for $\alpha'>1$ and $r'=(\alpha'-1)/\alpha'$,
$$
\frac{A(H)}{P(H)}
\le \exp\!\left(r'M\big[(1-d_-)D_{\alpha'}+a_1-R+I(1-d_-)+o(1)\big]\right).
$$
Take $\alpha'$ close enough to one that $(1-d_-)(D_{\alpha'}-D)<d_-D/8$. The bracket is eventually less than $-d_-D/4$. Rejection on $G_+$ is therefore at least $(1-o(1))P(H)$, which exceeds $e^{-b_1M}$ eventually. This contradicts feasibility and yields $\kappa_+=d_-D/2$.

The existence and value of the exactly calibrated limit remain open. The signed endpoint theorem requires a subexponential gap and the strict interior theorem assumes exact equality of the null mark mean to $\mu$. [Signed audit](../yang-poisson-clock-calibration-20261202/audit.txt) · [Exact-calibration audit](../yang-poisson-clock-calibration-20261202/exact-calibration-audit.txt)

## 追加锚（本行以下为增补区）

## 16. Exact collective rates for the calibrated Poisson clock

This section resolves the exact-calibration limit left open in §15. Use the same high-stay split Ising experiment and fixed unconditional type I budget $\varepsilon=F_j(\mu)$. The test receives the common independent count $N\sim\operatorname{Pois}(\Lambda_K)$ together with the copies. The ordinary Petz return is the null and the source is the alternative. Use $M=\lambda K$, $K=4^k$, $h=\lfloor\sqrt K\rfloor$, $\mu=(3/10)\lambda$, $c=5/24$, $a_i=(j+i)c/\lambda$, and $E_i=D+a_i$ for $i=0,1$. The conditional Bell states are $\tau=K_0$ and $\rho=K_{\pi/2}$, with $D=(3/8)\log 13$. [Pinned Theory #222, §§9–12](https://github.com/the-omega-institute/trureturing-source-theories/blob/5f4325f6aa87dbe33a87adc41ee6d9b919e45665/docs/develop/theory/YANG_STATE_ORDER_REGULATOR_INDEPENDENCE.md#9-a-fixed-noncentralizer-experiment-on-split-ising-intervals) · [Pinned Theory #228, §14](https://github.com/the-omega-institute/trureturing-source-theories/blob/dd68e0e2a06653b7244d60253cc4d518273c0d46/docs/develop/theory/YANG_STATE_ORDER_REGULATOR_INDEPENDENCE.md#14-synchronized-copy-counts-at-a-poisson-boundary) · [Pinned Theory #232, §15](https://github.com/the-omega-institute/trureturing-source-theories/blob/96979134b2f15670aa0ec377ddff7171ff7b0b25/docs/develop/theory/YANG_STATE_ORDER_REGULATOR_INDEPENDENCE.md#15-observed-poisson-copy-clocks-at-the-stein-boundary)

**Theorem 16.1 (Exact collective exponent at zero calibration).** For every $\lambda>0$ and integer $j\ge0$, take $\Lambda_K=\lambda(K+1)/(1-2^{-h})$, so the null mark count has mean $\mu$ exactly. For $0\le t\le1$ set
$$
\begin{aligned}
C(t)&=\operatorname{Tr}(\tau^{1-t}\rho^t)=\frac{9}{16}+\frac{13^t+13^{1-t}}{32},\\
Q(t)&=\operatorname{Tr}\!\left[\left(\rho^{-t/(2(1+t))}\tau\rho^{-t/(2(1+t))}\right)^{1+t}\right],\\
H(r)&=\max_{0\le t\le1}\{1-C(t)-t(r-a_1)\},\\
G(r)&=\max_{0\le t\le1}\{1-Q(t)+t(r-a_0)\}.
\end{aligned}
$$

The Petz trace governs $H$ and the sandwiched Rényi trace of order $1+t$ governs $G$. Their unique crossover in $(E_0,E_1)$ is the Bayes threshold $r_\star$ with $H(r_\star)=G(r_\star)=d_\star>0$. The optimal type II error $\beta_K$ over all collective effects has exponent
$$
\lim_{K\to\infty}-M^{-1}\log\beta_K=r_\star+d_\star\in(E_0,E_1).
$$

Proof. The record reduction in §12 preserves both errors, including the scalar zero-copy block. Write $S$ for the classical log likelihood of the null relative to the alternative and $J$ for the mark count. At threshold $r$ minimize $\alpha+e^{rM}\beta$ and call its value $L_K(r)$. On each record the conditional minimum is the Bell Bayesian cost $h_N(rM-S)$, with complementary positive-part payoff $g_N=1-h_N$. Let $A_K$ be the null average of $h_N$ over $J\ge j+1$ and $B_K$ the null average of $g_N$ over $J\le j$. Then $L_K(r)-\varepsilon=A_K(r)-B_K(r)$. The Petz Chernoff bound with the tilted spectral-overlap lower estimate and the sandwiched Rényi bound with its pinching lower estimate give the conditional testing rates in the proof. [Exact-rate proof, §2](../yang-poisson-clock-exact-rate-20261202/proof.txt) · [Independent audit](../yang-poisson-clock-exact-rate-20261202/audit.txt)

For the Poisson average, the log moment per $M$ of the nonmark process with count weight $B^{N_{\rm nonmark}}$ and likelihood weight $e^{tU_{\rm nonmark}}$ tends to $B-1$ for $|t|<1$. Here $U_{\rm nonmark}$ is the nonmarked contribution to the remainder $S-cKJ$. The matching count saddle uses the actual null event with $\ell$ first marked visits, $\lfloor uM/\log K\rfloor$ first common visits, no other tail visits, and enough off-tail visits to give $N=\lfloor zM\rfloor$. The null mass is $\exp[-M(I(z)+u)+o(M)]$, where $I(z)=z\log z-z+1$, and the event has $S/M\to\ell c/\lambda+u$. The saddle for $H$ uses $(\ell,z,u)=(j+1,C(t),0)$. For $G$ it uses $\ell=j$, $z=Q(t)$ and the residual shift $u=r-a_0-Q'(t)$, with a positive slack sent to zero after the pinched estimate. Here $t$ maximizes the corresponding rate. The residual shift vanishes for an interior $G$ optimizer. The endpoint $t=1$ maximizes $G$ exactly when $r-a_0\ge Q'(1)$. The residual shift can then be positive, and repeated visits to the first common site realize its unit rate cost. Taking the moment bound from $t<1$ and using these events gives rates $H$ and $G$ up to the endpoint. [Exact-rate proof, §3](../yang-poisson-clock-exact-rate-20261202/proof.txt) · [Independent audit, §3](../yang-poisson-clock-exact-rate-20261202/audit.txt)

On $(E_0,E_1)$, $H$ decreases strictly and $G$ increases strictly, with $G(E_0)=H(E_1)=0$. The signs of $A_K-B_K$ on the two sides therefore bracket the Bayes threshold. The dual identity $\beta_K=\sup_r e^{-rM}[L_K(r)-\varepsilon]$ supplies the additional factor $e^{-rM}$ in the error exponent. At fixed $r>r_\star$ the bracket is positive with rate $H(r)$. At fixed $r_0<r_\star$ monotonicity of $L_K$ excludes smaller multipliers, and the weighted $A_K$ is nonincreasing on $r\ge r_0$. These bounds converge to $r_\star+d_\star$ without using a rate for the difference at the crossover. The supporting line of $C$ at zero and $C(1)=1$ give $H(r_\star)<E_1-r_\star$. [Exact-rate proof, §4](../yang-poisson-clock-exact-rate-20261202/proof.txt)

**Theorem 16.2 (Signed exponential calibration windows).** Let $p_K=(3/10)(1-2^{-h})/(K+1)$, assume $\Lambda_K/M\to1$, and let $\zeta_K=\Lambda_Kp_K-\mu\to0$ be eventually nonzero with a fixed sign. If $-M^{-1}\log|\zeta_K|\to b\in[0,\infty]$, then the exponent equals $r_\star+d_\star$ for $b\ge d_\star$. For $0<b<d_\star$ it equals $r_b+b$, with $r_b$ given by
$$
\begin{aligned}
&H(r_b)=b,\quad r_\star<r_b<E_1 &&(\zeta_K>0),\\
&G(r_b)=b,\quad E_0<r_b<r_\star &&(\zeta_K<0).
\end{aligned}
$$

For $b=0$ the positive sign gives $E_1$ and the negative sign gives $E_0$. The conclusions apply on any subsequence with the stated sign and rate limit. In both theorems normalization by $\Lambda_K$ gives the same exponent.

Proof. The Poisson moments and saddle events retain their rates under this change of intensity. The dual bracket gains the signed term $\delta_K=F_j(\mu+\zeta_K)-F_j(\mu)$, of magnitude rate $b$ and sign opposite to $\zeta_K$ because $F_j'(\mu)=-e^{-\mu}\mu^j/j!$. A positive offset balances $H$ against $\min(G,b)$, and a negative offset balances $\min(H,b)$ against $G$. Strict comparisons on either side of the root give the dual bounds also at $b=d_\star$ and $b=\infty$. The $b=0$ limits follow from Theorem 15.2 and the direct dual argument in the audit. [Exponential-calibration proof](../yang-poisson-clock-exact-rate-20261202/exponential-calibration.txt) · [Independent exponential-calibration audit](../yang-poisson-clock-exact-rate-20261202/exponential-calibration-audit.txt)

**Corollary 16.3 (Exact large-gap plateau).** Put $g=c/\lambda$ and $G_0(x)=G(a_0+x)$. Let $x_c>D$ be the unique solution of $G_0(x_c)=D$ and set $g_c=x_c+D$. The exact-calibration exponent is $a_1$ for $g\ge g_c$ and strictly exceeds $a_1$ for $g<g_c$. The positive-offset exponent first reaches the exact-calibration value at $b=D$ when $g>g_c$ and at $b=d_\star$ when $g\le g_c$. For negative offsets the first equality is at $b=d_\star$ for every $g$.

Proof. For $x=r-a_0$, the $H$ optimizer is $t=1$ exactly when $g-x\ge C'(1)=D$, and then $H(r)=g-x$. The crossing in this regime solves $x+G_0(x)=g$ with $x\ge x_c$. Strict increase of $G_0$ for $x>D$ gives the criterion $g\ge g_c$. Outside that regime the $H$ maximum at the crossing strictly exceeds its $t=1$ value. For $g>g_c$ one has $d_\star>D$. The positive-offset root for $D\le b<d_\star$ lies in the $t=1$ regime and has $r_b=a_1-b$. The function $r+H(r)$ is strictly increasing above $a_1-D$ and constant at $a_1$ below it, by evaluating the maximizing affine functions of slopes $1-t$. This gives the first equality for positive offsets. The negative-offset root increases strictly with $b$ up to $r_\star$. For the physical Bell pair,
$$
Q(1)=\frac{49(1+1/13)+72/\sqrt{13}+2}{16}.
$$

This identity follows by squaring the conjugated two-dimensional block of $\tau$ in the $\rho$ eigenbasis and adding the trace on the common complement. [Plateau proof](../yang-poisson-clock-exact-rate-20261202/exponential-calibration.txt) · [Independent exponential-calibration audit, §§4–5](../yang-poisson-clock-exact-rate-20261202/exponential-calibration-audit.txt)

The two research proofs and their independent audits were produced in separate runs on 2 December 2026. The exact-rate proof incorporates the audit’s clarification that the tilted-window estimate is a lower bound on Bayesian cost and an upper bound on its negative-log rate. The new results concern the observed Poisson experiment on this fixed split Ising pair. [Chernoff trace inequality](https://arxiv.org/abs/quant-ph/0610027) · [Sandwiched Rényi data processing](https://arxiv.org/abs/1306.5920)

## 追加锚（本行以下为增补区）
