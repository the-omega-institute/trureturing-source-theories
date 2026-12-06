# Wu signed cold spectral transfer, continuation IV: measured information and phase experiments

> This linked continuation uses the native `generic-v1` atomizer. Once published, its source text and existing atoms are append-only; corrections belong after the final append anchor. It is mathematical prose with finite exact replays, without Lean/kernel verification or frozen membership.

## 187. Fixed predecessor, conventions and provenance

This volume continues [continuation III](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md), specifically its [§171 phase experiment](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md#171-exact-binary-cyclic-and-continuous-phase-decisions) and [§§178–186 physical POVM cut](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md#178-cold-povms-in-the-actual-all-real-wu-problem), at exact Wu source pin `df7f18989f0cdb3aa7dbd904c2190ef3049b5d79`. Continuation III ended at 4,871 lines; this batch receives a new source identity rather than exceeding its 5,000-line capacity. The original sources, old numbering and old atom bytes remain intact. All statements below retain the actual physical marginals, and the full general signed Wu inequality remains outstanding.

Use warm-first order $00,01,10,11$, ordinary matrix traces, natural logarithms, $S(\rho)=-\operatorname{Tr}\rho\log\rho$, $h(x)=-x\log x-(1-x)\log(1-x)$, and unhalved trace-norm error. Put $\tau=\operatorname{Tr}_C\rho$, $\sigma=\operatorname{Tr}_W\rho$. The physical energies $E_j$ and one-mode energies $E_j^{(1)}$ are exactly continuation III (178.1), with signed jumps $J_w=e\otimes I$, $J_c=Z\otimes e$, $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$. In the cubic applications $t_w=2,t_c=16$,

$$
d_w=\operatorname{diag}(1,8)/9,\quad d_c=\operatorname{diag}(1,4096)/4097,\quad
\alpha=\frac{255}{1456\log2},\quad A_w=\frac9{28\log2},\quad \vartheta=1-\alpha/A_w=\frac{71}{156}.
$$

Here $\Delta_{\rm Wu}=E_w+E_c-\alpha D(\rho\Vert d_w\otimes d_c)$, $\delta_c=E_c^{(1)}(\sigma)-\alpha D(\sigma\Vert d_c)$ and $H=D(\rho\Vert d_w\otimes\sigma)$. For a finite cold POVM $M$, let $p_i\tau_i=\operatorname{Tr}_C[(I\otimes M_i)\rho]$, $J_M=S(\tau)-\sum_i p_iS(\tau_i)$ and $L_M=I(W:C)-J_M$. Continuation III §§179–182 prove contraction of the warm energy, the exact actual-marginal entropy chain and

$$
B_{\rm simp}(M)=\delta_c+\vartheta E_w-\alpha L_M\le\Delta_{\rm Wu},\qquad
B_{\rm full}(M)=\delta_c+\vartheta E_w+\frac\alpha{A_w}(E_w-E_w^M)-\alpha L_M\le\Delta_{\rm Wu},
\quad E_w^M=\sum_i p_iE_w^{(1)}(\tau_i).
$$

The warm role in the collapsing ancillary obstruction of §191 is passive; its warm energy alone is not the original two-mode deficit. The relative entropy losses $\mathcal D,\mathcal D_T$ of §193 compare phase hypotheses and are distinct from $\Delta_{\rm Wu}$.

The native skills are `theory-volume-template` and `codex-theory-ingest`. The theorem labels continue III rather than restarting its mathematical sequence. The supplied frontier author developed the optimization/collapse/phase arguments; the independent signed-fixture author supplied the rational states and genuine energy replay. Two already running independent Codex CLI reviews cover the POVM/collapse and faithful-phase/collective claims respectively. The publishing Codex editor checks the active-plane signed argument and reruns finite arithmetic. The Pro response is advisory; its original terminal stream and answer are archived, with the qualifications in §195. No new review worker or Lean job is part of this delivery. Exact terminal verdicts, source hashes and repair resolutions accompany the final archive.

## 188. Known posterior reduction and a sufficient faithful curvature criterion

Take a faithful two-qubit density with diagonal $(a,b,c,d)>0$ of sum one, corner $k$ at $(00,11)$, its adjoint corner and no other off-diagonal entries; $0<|k|^2<ad$. Set $s=a+c$. In its actual cold eigenbasis a rank-one cold effect is $w(I+n\cdot\boldsymbol\sigma)$, $|n|=1$, $z=n_z$. Its probability is $\pi=wp(z)$, $p(z)=1+(2s-1)z$, and its posterior zero-sector probability is $t=s(1+z)/p(z)$. Its warm squared Bloch length is

$$
q(t)=(A+Bt)^2+Kt(1-t),\qquad
A=\frac{2b}{1-s}-1,\quad B=\frac{2a}{s}-1-A,\quad K=\frac{4|k|^2}{s(1-s)}.
$$

Let $F(x)=h((1-\sqrt x)/2)$. The all-finite-POVM conditional entropy minimum is the lower convex envelope of $F\circ q$ at $s$. Indeed refinement into rank-one effects lowers average conditional entropy. The exact moment is $\sum_i\pi_it_i=s$. Conversely any finite posterior law of mean $s$ is realized: solve the monotone bijection for $z$, use total weight $w=\pi/p(z)$ and split it into opposite azimuths. Since

$$
\frac1{p(z)}=\frac12\left(\frac ts+\frac{1-t}{1-s}\right),\qquad
\frac z{p(z)}=\frac12\left(\frac ts-\frac{1-t}{1-s}\right),
$$

all POVM moments hold. Azimuth changes only the warm off-diagonal phase. A subsequent physical cold unitary conjugates the measurement and preserves this optimum. The covariant posterior/convex-envelope geometry is anteceded by Shi et al., arXiv:1110.6681v1, Proposition 2, and Sabapathy–Simon, arXiv:1311.0210v1, Theorem 1 and (5.2)–(5.3). Shi v1 Corollary 1 is a printed scalar assertion subject to the exact correction in §195; it is not a premise of the optimizer proof here. They are not claimed as new general discord theorems.

**Lemma 188.1 (strict curvature criterion).** Suppose the quadratic coefficient of $q$ is $-\mu<0$, and its vertex value $V$ on the full real line satisfies $V\le1$. Then $F\circ q$ is strictly convex on $[0,1]$, the exact conditional entropy minimum is $F(q(s))$, and every optimal rank-one POVM has equatorial support.

Proof. Faithfulness gives $0\le q(t)<1$. With $r=\sqrt x$,

$$
F'(x)=-\frac{\operatorname{atanh}r}{2r},\quad F''(x)<0,\qquad
\frac{2|F''(x)|}{|F'(x)|}
=\frac{r/[(1-x)\operatorname{atanh}r]-1}{x}<\frac1{1-x}.
$$

The inequality follows from $\operatorname{atanh}r>r$; its continuous limit at $x=0$ is $2/3<1$. Since $(q')^2=4\mu(V-q)$,

$$
(F\circ q)''=2\mu|F'(q)|\left[1-2(V-q)\frac{|F''(q)|}{|F'(q)|}\right]>0,
$$

using $0\le(V-q)/(1-q)\le1$. Jensen gives the minimum; the equatorial projective pair has $t=s$, probabilities $1/2$, and attains it. Equality in strict Jensen gives $t_i=s$, equivalently $z_i=0$. If instead $q$ has nonnegative quadratic coefficient, concavity and monotonic decrease of $F$ make $F\circ q$ concave; its endpoint chord gives the cold-eigenbasis optimum. No universal projective optimum is asserted outside these criteria. $\square$

## 189. Two signed certificates at one exact state and the whole complex orbit

Use roots $r=(3/40,1,1/8,2)$ in base coordinate order, $T=\sum r_i^3=72019/8000$, and let $R$ act as $\left(\begin{smallmatrix}9999&-200\\200&9999\end{smallmatrix}\right)/10001$ on the ordered $(00,11)$ plane and as identity on $01,10$. Set $\rho_0=R\operatorname{diag}(r_i^3)R^{\ast}/T$ and $\rho_O=(I\otimes O)\rho_0(I\otimes O^{\ast})$. Its sole corner is real and negative before $O$. Write $(a,b,c,d)=\operatorname{diag}\rho_0$, $k=(\rho_0)_{03}$, $s=a+c$, $w=a+b$. The actual marginals are $\tau=\operatorname{diag}(w,1-w)$ and $\sigma_O=O\operatorname{diag}(s,1-s)O^{\ast}$.

**Proposition 189.1 (strict separation of optimized certificates).** At $O_2=\left(\begin{smallmatrix}60&11\\-11&60\end{smallmatrix}\right)/61$, with the original signed energies and natural-log entropies,

$$
\sup_M B_{\rm simp}(M)<-10^{-5},\qquad
198\cdot10^{-6}<\sup_M B_{\rm full}(M)<199\cdot10^{-6}.
$$

In particular the actual $\Delta_{\rm Wu}(\rho_{O_2})$ is positive. The one-effect POVM gives the displayed lower certificate for $B_{\rm full}$; its optimality is not required or claimed.

Proof. The byte-preserved rational replay checks faithfulness, the algebraic inequality $|k|>|ad-bc|$ (with the v1-source qualification in §195), quadratic coefficient in $(-89/100,-88/100)$ and vertex in $(64/100,65/100)$. Lemma 188.1 gives the exact entropy optimum. Its conjugated transverse projectors have actual warm conditionals $\left(\begin{smallmatrix}w&\pm k\\\pm k&1-w\end{smallmatrix}\right)$ and probabilities $1/2$. Thus $L_*=h(s)-S(\rho_0)+F((2w-1)^2+4k^2)$, using the warm marginal $w$ in the conditional state.

For $R(\eta)=E_w^{(1)}(\eta)-A_wD(\eta\Vert d_w)\ge0$, the exact entropy chain rewrites the stronger certificate as

$$
B_{\rm full}(M)=\delta_c+E_w-\alpha H-\frac\alpha{A_w}\sum_i p_iR(\tau_i).
$$

Consequently

$$
\delta_c+E_w-\alpha H-\frac\alpha{A_w}R(\tau)
\le\sup_M B_{\rm full}(M)\le\delta_c+E_w-\alpha H.
$$

The lower bound uses $M=(I)$. The upper quantity $\delta_c+E_w-\alpha H$ was already an available actual-marginal lower bound for the original deficit in occupation-transfer §45.1; this comparison is not a first positivity proof for a previously wholly uncertified state. The replay bounds its left endpoint above $198/10^6$, the upper endpoint below $199/10^6$, and the entropy-optimized simplified expression below $-1/100000$, all by rational root isolation and outward logarithm bounds. This does not replace the physical cold marginal with its eigenvalues in an energy field. The independent author's first fixture $O_1=\left(\begin{smallmatrix}437&84\\-84&437\end{smallmatrix}\right)/445$ has the same entropy optimum and warm energy, $B_{\rm simp}>1/50000$ and $79/100000<\Delta_{\rm Wu}<81/100000$. Its original chosen-measurement qualification is superseded only by the independently proved all-POVM optimum here. $\square$

**Theorem 189.2 (complete specified complex cold orbit).** For every $O\in U(2)$, at fixed $t_w=2,t_c=16$ and the roots and $R$ above,

$$
\Delta_{\rm Wu}(\rho_O)=D_0+D_1v+D_2v^2,\quad v=|O_{01}|^2,\qquad
622\cdot10^{-6}<D_0<623\cdot10^{-6},\quad
18\cdot10^{-6}<D_1<19\cdot10^{-6},\quad
139/1000<D_2<140/1000.
$$

The true minimum on this entire complex orbit is $D_0$, attained exactly by diagonal $O$, and is greater than $622\cdot10^{-6}$.

Proof. Pull the literal signed cold jump into the $\rho_0$ frame. It becomes $Z\otimes B$, $B=O^{\ast}eO$, $\operatorname{Tr}B=0$. Its compression to $\operatorname{span}(00,11)$ is $\operatorname{diag}(B_{00},-B_{11})=B_{00}I$. Conjugating by $R$ leaves that scalar active-plane compression unchanged; there is no off-diagonal jump between the two active eigenvectors. The inactive vectors $01,10$ have different warm labels, so their cross jump vanishes. A jump between an inactive vector and an active eigenvector has exactly one contributing warm component: its squared modulus is the fixed eigenvector weight times $|B_{01}|^2$ or $|B_{10}|^2$. Inactive diagonal elements have modulus $|B_{00}|$.

For a general complex $O\in U(2)$, these three squared moduli are $v(1-v),(1-v)^2,v^2$. In the joint eigenbasis each mixed trace is a sum of fixed spectral powers times such squared moduli, hence a quadratic in $v$, with no remaining phase dependence. The affine cold energy and Gibbs field are affine in the actual occupation $q=s+(1-2s)v$. The warm energy is cold-unitary invariant; joint entropy and warm marginal are fixed. Thus the full physical deficit has the asserted quadratic form on all $U(2)$, before any real interpolation is used.

The unchanged signed rational replay evaluates $E_c$ at $v=0,9/25,1$, using cosine/sine $(1,0),(4/5,3/5),(0,1)$. This determines the exact quadratic. The Gibbs slope contributes $-12(255/1456)(1-2s)$ because $\log4096=12\log2$. It verifies the rational bounds on $D_1,D_2$ and the outward enclosure

$$
0.00062224129430071021250<D_0<0.00062224129430071021251.
$$

Both coefficients are positive; $v\in[0,1]$, proving the exact minimum and equality set. The scalar compression specifically uses the physical $Z$ sign; a commuting-jump substitution is not part of this theorem. Both fixtures in Proposition 189.1 belong to this orbit. $\square$

## 190. Exact all-POVM quadratic posterior variation in arbitrary warm dimension

**Theorem 190.1 (three-dimensional maximum and $6s/m$ bound).** Let $\rho$ be any density on a finite warm space and a cold qubit, with actual $\tau\ge mI$, $m>0$. Write the cold Bloch vector as $b$, its least eigenvalue as $s\in(0,1/2]$, and

$$
K_j=\operatorname{Tr}_C[(I\otimes\sigma_j)\rho]-b_j\tau,\qquad
G_{ij}=\operatorname{Re}\operatorname{Tr}(K_iK_j),\qquad
\kappa=\lambda_{\max}(G,I-bb^{\mathsf T}).
$$

For every finite cold POVM, put $V_M=\sum_i p_i\|\tau_i-\tau\|_{\rm HS}^2$. Then

$$
\max_M V_M=\kappa,\qquad \kappa\le\max_M J_M\le\kappa/m\le6s/m.
$$

A two-outcome projective axis attains the quadratic maximum. At $s=0$ the state is a product and all these quantities vanish.

Proof. Write arbitrary effects $w_i(I+n_i\cdot\boldsymbol\sigma)$, $|n_i|\le1$, with $\sum w_i=1$, $\sum w_in_i=0$. The actual conditional deviation is $K(n)/(1+b\cdot n)$ and

$$
V_M=\sum_i w_i\frac{n_i^{\mathsf T}Gn_i}{1+b\cdot n_i}.
$$

The generalized Rayleigh bound gives $n^{\mathsf T}Gn\le\kappa[|n|^2-(b\cdot n)^2]\le\kappa[1-(b\cdot n)^2]$. Divide and sum to get $V_M\le\kappa$. For a maximizing unit axis $n$, both signs attain the termwise bounds; weights $1/2$ give equality.

The measured entropy optimum is also attained: rank-one refinement and the compact four-moment convex-hull argument of III §181 apply to a qubit cold system in any finite warm dimension. For densities $A,T$ with $T\ge mI$, expansion in their two eigenbases and $\log x\le x-1$ give $D(A\Vert T)\le\operatorname{Tr}[(A-T)^2T^{-1}]\le\|A-T\|_{\rm HS}^2/m$, including zero eigenvalues by continuity. Thus $J_M\le V_M/m$. A trace-zero Hermitian matrix has $\|H\|_1^2\ge2\|H\|_{\rm HS}^2$, since its positive and negative trace masses agree. Natural-log quantum Pinsker therefore gives $J_M\ge V_M$, proving the entropy sandwich.

In the actual cold eigenbasis put the dominant sector first and write $\rho=\left(\begin{smallmatrix}A&X\\X^{\ast}&B\end{smallmatrix}\right)$, $\operatorname{Tr}B=s$. Then $K_z=2(s\tau-B)$, $\|K_z\|_{\rm HS}^2\le8s^2$, because $s\tau$ and $B$ are positive of trace $s$. Positivity factors $X=A^{1/2}VB^{1/2}$ with a contraction $V$, whence $\|X\|_{\rm HS}^2\le s(1-s)$. The transverse Gram trace is exactly $4\|X\|_{\rm HS}^2$, and so

$$
\kappa\le\operatorname{Tr}[(I-bb^{\mathsf T})^{-1}G]
=4\|X\|_{\rm HS}^2+\frac{\|K_z\|_{\rm HS}^2}{4s(1-s)}
\le4s(1-s)+\frac{2s}{1-s}\le6s.
$$

For the last inequality divide by $s$ and use convexity of $4r+2/r$ on $r=1-s\in[1/2,1]$, whose endpoint values are six. If $s=0$, positivity kills the rare block and offblock. This extends the earlier warm-qubit lower certificate of III §183 to the exact quadratic maximum and an arbitrary finite warm dimension; it does not identify the entropy maximum with $\kappa$. $\square$

## 191. Exact faithful collapsing optimum and stable logarithmic residual

Fix $a,b>0$, $a+b=1$. Start with $\operatorname{diag}(a,b)\otimes\operatorname{diag}(1-\epsilon,\epsilon)$ and rotate only $|10\rangle,|01\rangle$, with squared sine $u$. Put $g=b-\epsilon$, $s=\epsilon+gu$, $w=a+gu$. Then $\sigma=\operatorname{diag}(1-s,s)$, $\tau=\operatorname{diag}(w,1-w)$, the corner between the rotated levels has modulus $|g|\sqrt{u(1-u)}$, and $S(\rho)=h(a)+h(\epsilon)$. Every positive $\epsilon<1$ gives a faithful state.

**Theorem 191.1 (faithful exact entropy optimum).** For fixed $a,b>0$, $a+b=1$, and $0<u,\epsilon<1$ with $\epsilon\ne b$, equatorial projective measurements minimize conditional warm entropy over every finite cold POVM. In particular this includes all sufficiently small positive $\epsilon/u$. At $\epsilon=b$ the state is a product and every measurement gives zero information. With $Q=(2w-1)^2+4g^2u(1-u)$,

$$
J_*(u,\epsilon)=h(w)-F(Q),\qquad
L_*(u,\epsilon)=h(s)-h(\epsilon)+F(Q)-h(a).
$$

At $\epsilon=u^3$, uniformly as $u\downarrow0$ for these fixed $a,b$,

$$
\begin{aligned}
J_*(u,u^3)&=b^2\frac{\log(b/a)}{b-a}\,u+O(u^2),\\
L_*(u,u^3)&=bu\log(1/u)+\left[b(1-\log b)-ab\frac{\log(b/a)}{b-a}\right]u+O(u^2).
\end{aligned}
$$

The quotient is continuously $2$ at $a=b=1/2$, giving measured coefficient $1/2$. More precisely, $J_*(u,\epsilon)-J_*(u,0)=O(\epsilon u)$, and at $\epsilon=u^3$,

$$
L_*(u,u^3)=h(bu)+F((b-a)^2+4ab u)-h(a)+O(u^3\log(1/u)).
$$

Proof. Permute the cold basis to make the rare sector first, and, if needed, permute the warm labels, turning the rotated middle block into the one-corner form of §188. For posterior rare probability $t$, the squared warm Bloch length is

$$
q(t)=[A+(D-A)t]^2+Kt(1-t),\quad
A=\frac{2a(1-\epsilon)}{1-s}-1,\quad D=1-\frac{2b\epsilon}s,\quad
K=\frac{4g^2u(1-u)}{s(1-s)}.
$$

An exact factorization supplied and independently verified by the faithful-phase reviewer makes the criterion explicit. Put $H_0=ab u+\epsilon(1-\epsilon)(1-u)>0$ and $\mu=K-(D-A)^2$. Direct rational simplification gives

$$
\mu=\frac{4u(1-u)g^2H_0}{s^2(1-s)^2}>0,\qquad
q'(1)=-\frac{8b\epsilon u(1-u)g^2}{s^2(1-s)},\qquad
V=D^2+\frac{q'(1)^2}{4\mu}=1-\frac{4ab\epsilon(1-\epsilon)}{H_0}<1.
$$

Lemma 188.1 therefore gives the claimed faithful optimum throughout this nondegenerate family, including the linear PPT rate of §194. The equatorial conditional warm states have diagonal $(w,1-w)$ and opposite corners of modulus $|g|\sqrt{u(1-u)}$, proving the exact formulas. At $g=0$ the initial active pair has equal eigenvalues, the rotation leaves the product unchanged and $J_*=0$ directly.

At $\epsilon=0$ the squared argument is $(b-a)^2+4ab u$. The function $F$ is analytic in its squared argument near $(b-a)^2<1$, including zero when $a=b$. Both $w$ and that squared argument change by $O(\epsilon u)$, giving the sharper measured stability. Expanding the exact $\epsilon=0$ formula yields the displayed coefficients; no ordering $a\le b$ is needed. For the residual, $s-bu=\epsilon(1-u)$, so $h(s)-h(bu)=O(\epsilon\log(1/u))$, while $h(\epsilon)=O(\epsilon\log(1/\epsilon))$. This proves the stable remainder and the first two residual terms. $\square$

For attribution, the rotating family and passive sparse logarithmic obstruction precede this optimization; see the byte-preserved [complete-conditional-obstruction source](../../wu-phase-complete-orbit-20261205/povm-frontier/inherited/complete-conditional-obstruction.txt) and the sparse-passive context of [Bardet–Rouzé, arXiv:1803.05379v3, Theorem 5.1](https://arxiv.org/abs/1803.05379v3), within their stated generator setting. At $\epsilon=0$ its complementary $WR$ state is $|v\rangle\langle v|+bu|01\rangle\langle01|$, $v=\sqrt a|00\rangle+\sqrt{b(1-u)}|11\rangle$. The standard rank-two concurrence/HJW argument gives average concurrence $2\sqrt{ab(1-u)}$ in every pure decomposition, and convexity of the pure entropy gives the same optimum, attained by equal superpositions $v\pm\sqrt{bu}|01\rangle$. This classical concurrence input is not claimed as new. The positive-$\epsilon$ curvature proof above proves the faithful optimum itself. When $a=1/(1+t^p)$, $b=t^p/(1+t^p)$, $t\ge1$, the inherited passive warm spectral energy has $E_w=(pp'/2)bu+o(u)$ for fixed real $p>1$, whereas $L_*=s\log(1/s)+O(s)$. Cold energy must be retained in actual signed Wu applications; this limit is not a negative original deficit.

## 192. Same-state phase decisions, all-POVM fidelity and SLD Fisher loss

For the one-corner family of §188, vary only the corner to $ke^{i\phi}$. Put $c_*=|k|>0$, $m_*=a+d$, $s=a+c$ and $x=4c_*^2\sin^2((\phi-\psi)/2)$. All marginals are independent of $\phi$. Write $\mathsf F(X,Y)=\|\sqrt X\sqrt Y\|_1$ for root fidelity, also for unnormalized positive blocks.

**Theorem 192.1 (decisions retained, fidelity and Fisher information lost).** One phase-independent equatorial cold projective measurement, keeping its record and warm qubit, retains optimal uniform-prior success $(1+2c_*)/\ell$ for every $\ell\ge2$ equally spaced phases, and uniform-circle cosine loss $1-c_*$. In particular it retains opposite-phase equal-prior Helstrom success $1/2+c_*$. However

$$
\mathsf F_{\rm in}=1-m_*+\sqrt{m_*^2-x},\qquad
\min_{\text{all cold POVMs}}\mathsf F_{\rm enc}=\sqrt{1-x}.
$$

For distinct phases modulo $2\pi$ the latter is strictly larger; every nonzero optimal effect is rank-one and equatorial. The SLD Fisher information is $4c_*^2/m_*$ before encoding, with optimal encoded value $4c_*^2$.

Proof. The equatorial outcomes are fair. An outcome-dependent warm $Z$ makes both conditional states identical, with warm diagonal $(a+b,c+d)$ and corner $ke^{i\phi}$. The common diagonal part contributes exactly $1/\ell$ to uniform decoding success. Positive two-by-two effect minors and Cauchy–Schwarz bound the sum of their cross moduli by one, giving the extra $2c_*/\ell$; the covariant phase effects attain it. The same calculation on the active input plane with uniform completion on its complement, or III Theorem 171.1 with $\|X\|_1=c_*$, gives the global value. The circle covariant seed gives mean cosine $c_*$. Thus the same cold encoder works for all these experiments.

For two equal-diagonal blocks of trace $q$ and cross modulus $r$, the two-dimensional identity $\mathsf F^2=\operatorname{Tr}(XY)+2\sqrt{\det X\det Y}$ gives $\mathsf F=\sqrt{q^2-4r^2\sin^2((\phi-\psi)/2)}$. The unchanged complement contributes $1-m_*$ to the input formula.

For any cold effect $w_i(I+n_i\cdot\boldsymbol\sigma)$, its unnormalized warm block has trace $w_i(1+(2s-1)n_{iz})$ and cross modulus $w_ic_*\sqrt{n_{ix}^2+n_{iy}^2}$. Fidelity adds across records, hence is at least $\sum_iw_if(n_{iz})$, where

$$
f(z)=\sqrt{(1+(2s-1)z)^2-x(1-z^2)}.
$$

Faithfulness makes the radicand positive. For $x>0$, the sign of $f''$ is that of $x(4s(1-s)-x)>0$, because $c_*^2<ad\le s(1-s)$. Completeness gives $\sum w_i=1$, $\sum w_in_{iz}=0$, so strict Jensen proves $\mathsf F_{\rm enc}\ge f(0)$ and forces equatorial support; the earlier transverse-modulus inequality forces rank-one effects. The equatorial pair attains equality for every phase pair. Finally $q-\sqrt{q^2-x}=x/(q+\sqrt{q^2-x})$ strictly decreases in $q$; $m_*<1$ proves the strict gap. Expanding root fidelity as $1-I_{\rm SLD}\,d\phi^2/8+o(d\phi^2)$ gives the Fisher values. $\square$

## 193. Adaptive copywise encoders, actual Petz residual and the two windows

**Theorem 193.1 (copywise adaptive reverse deficiency).** On $N$ independent copies of the phase family, allow finite local cold POVMs chosen from preceding cold classical records. Retain all warm systems untouched until a later arbitrary collective CPTP decoder common to the hypotheses; partial erasure of records is allowed. For each pair of labels,

$$
\mathsf F_{\rm enc}\ge(\sqrt{1-x})^N,\qquad
\mathsf F_{\rm in}=(1-m_*+\sqrt{m_*^2-x})^N.
$$

If $e_\phi,e_\psi$ are the decoder's unhalved trace errors, then

$$
\max(e_\phi,e_\psi)\ge\frac14\left[(\sqrt{1-x})^N-(1-m_*+\sqrt{m_*^2-x})^N\right]^2.
$$

For the rotating faithful family of §191, use opposite phases and $\epsilon=u^3$. If $Nu\to\lambda\in(0,\infty)$, this lower bound tends to $(e^{-2b^2\lambda}-e^{-2b\lambda})^2/4>0$.

Proof. Along each classical record, warm blocks tensorize. Fidelity is multiplicative for tensors and additive for direct sums. Apply the single-copy bound at each record-tree node and sum backward to get the encoded inequality; repeated equatorial measurements attain it. Erasing records increases fidelity. For any states $A,A',B,B'$, Powers–Størmer and Hilbert–Schmidt Hölder give $|\mathsf F(A,B)-\mathsf F(A',B')|\le\sqrt{\|A-A'\|_1}+\sqrt{\|B-B'\|_1}$. Decoder monotonicity then yields the error bound. In the rotating family the active block is $\operatorname{span}(10,01)$, $m_*=b(1-\epsilon)+a\epsilon\to b$, and $c_*^2=(b-\epsilon)^2u(1-u)\sim b^2u$. Substitution gives the stated exponential limits. $\square$

**Proposition 193.2 (true ordinary Petz residual and entropy scales).** For the same physical phase states, use $\rho_\psi$ as reference and the retained channel $\operatorname{Tr}_C$. The actual ordinary Petz return of $\rho_\phi$ is $\rho_\psi$, and its unhalved residual is $2\sqrt x$. For the uncorrected equatorial encoded state on warm system and classical record, use the encoded reference and the channel that forgets that record; its Petz return is the encoded reference and its residual is again $2\sqrt x$. With the record kept, the pair's relative entropy is the encoded divergence below. On the rotating family, for small $u$ put $r_+=b(1-\epsilon)$, $r_-=a\epsilon$ and $g_T=\sqrt{(2w-1)^2+4c_*^2}$. The actual loss under cold partial trace and its equatorial encoded counterpart are

$$
\mathcal D=x\frac{\log(r_+/r_-)}{r_+-r_-},\qquad
\mathcal D_T=x\frac{\log((1+g_T)/(1-g_T))}{g_T},
$$

where the latter ratio has continuous value $2$ at zero. For opposite phases and $\epsilon=u^3$,

$$
\mathcal D=12bu\log(1/u)+O(u),\qquad
\frac{\mathcal D_T}{u}\longrightarrow4b^2\frac{\log((1+|a-b|)/(1-|a-b|))}{|a-b|},
$$

with continuous ratio $2$ at $a=b$. If $N\mathcal D$ stays bounded then $Nu\to0$ and the original product hypotheses coalesce in trace norm; in the nontrivial window $Nu\to\lambda>0$, $N\mathcal D\to\infty$ and Theorem 193.1 still gives positive reverse deficiency.

Proof. Both phase states have exactly the same warm marginal. The ordinary Petz map with reference $R$ always returns $R$ on its own retained marginal, directly from $R^{1/2}\Phi^{\ast}(\Phi(R)^{-1/2}\Phi(R)\Phi(R)^{-1/2})R^{1/2}=R$; faithfulness avoids support ambiguity. Their difference has two active eigenvalues $\pm\sqrt x$, proving the residual. The uncorrected equatorial record has two fair warm blocks with opposite corners. Forgetting the record returns the same actual $\tau$ for both labels, and the sum of the unhalved block contrast norms is $2\sqrt x$. Thus the same Petz argument applies to that encoded experiment. The conditional warm $Z$ used to exhibit phase-decision attainment in §192 is an invertible change of the retained experiment, not part of this record-forgetting channel.

On the active input block, $\log R$ is affine in $R$ with slope $\log(r_+/r_-)/(r_+-r_-)$. The trace of $\rho_\phi(\rho_\phi-\rho_\psi)$ on that block is $x$. The complement is unchanged, giving $D(\rho_\phi\Vert\rho_\psi)=\mathcal D$, since the retained marginals agree. Apply the same affine-log calculation to the normalized encoded warm states to get $\mathcal D_T$. The two record blocks have weights $1/2$ and are unitarily equivalent, so their divergence sums to that value. The asymptotic formulas follow from $x\sim4b^2u$, $r_+\to b$, $r_-=au^3$. Finally the exact input fidelity tends to one when $Nu\to0$, and the fidelity/trace-distance inequality gives coalescence. The measurement channel itself loses $\mathcal D-\mathcal D_T$; its loss is not $\mathcal D_T$. These are absolute residual and actual divergence statements, with no normalized-score substitution. $\square$

## 194. Joint cold measurements in a faithful PPT regime

**Theorem 194.1 (arbitrary finite joint cold record and collective reverse).** Use the same rotating family, now $a=3/4$, $b=1/4$, $\epsilon=u$, $0<u<1/4$, and opposite phases when taking the limit. An encoder may measure all $N$ cold systems jointly with any finite classical output, retain every warm system, and later apply any collective CPTP decoder common to the hypotheses to warm systems and record. For every pair of phase labels, put $m_*=b+(a-b)u$ and $x=4(b-u)^2u(1-u)\sin^2((\phi-\psi)/2)$. Then

$$
\mathsf F_\Gamma=m_*+\sqrt{(1-m_*)^2-x}>\mathsf F_{\rm in}^{(1)}
\quad(x>0),\qquad
\max(e_\phi,e_\psi)\ge\frac14\left[\mathsf F_\Gamma^N-(\mathsf F_{\rm in}^{(1)})^N\right]^2.
$$

If $Nu\to\lambda\in(0,\infty)$ for opposite phases, the bound tends to

$$
\frac14\left[e^{-2b^2\lambda/(1-b)}-e^{-2b\lambda}\right]^2
=\frac14\left[e^{-\lambda/6}-e^{-\lambda/2}\right]^2>0.
$$

Proof. Partial transpose $\Gamma$ on the physical cold occupation basis moves the corner to the complementary two levels. Their diagonal product is $ab u(1-u)$, strictly larger than $(b-u)^2u(1-u)$, so the partial transpose is faithful positive. Its active trace is $1-m_*$, whereas $m_*<1/2$. The two-dimensional fidelity identity gives $\mathsf F_\Gamma$; the strictly decreasing function $q-\sqrt{q^2-x}$ shows its strict gap from the untransposed fidelity.

For a joint cold POVM $(M_i)$, any later finite warm-and-record measurement has pulled-back effects $\sum_i L_{y|i}\otimes M_i$. They are separable across $W^N:C^N$; partial transpose leaves them positive and summing to identity. Applied to $(\rho_\phi^\Gamma)^{\otimes N},(\rho_\psi^\Gamma)^{\otimes N}$ they give precisely the same distributions. Their classical affinity is therefore at least $\mathsf F_\Gamma^N$. The minimum-affinity characterization of root fidelity over final measurements proves $\mathsf F_{\rm enc}\ge\mathsf F_\Gamma^N$. The continuity and decoder argument of Theorem 193.1 proves the error bound, for every subsequent collective CPTP decoder, not just a measurement decoder. The same proof covers an encoder whenever every pulled-back final effect is PPT in this cut; it makes no claim for unrestricted joint quantum encoders.

Here $c_*^2\sim b^2u$, giving exponents $2b^2/(1-b)=1/6$ and $2b=1/2$. The one-copy Helstrom attainment, ordinary residual and affine-log loss of §§192–193 still apply, with $\mathcal D=4bu\log(1/u)+O(u)$. The exact factorization in Theorem 191.1 also gives the equatorial entropy optimum on these same $\epsilon=u$ states. The collective PPT conclusion does not need that entropy optimum. $\square$

## 195. Sources, qualifications and remaining Wu sign

Wu, [arXiv:2610.33686v1, Theorem 3.1 and (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3), retains credit for the original signed problem, coefficient and one-mode theorem. The actual energy normalization, marginal comparison, entropy chain, Koashi–Winter identification and four-effect objectives are the linked continuation III §§178–186, with earlier cubic antecedents in [occupation-transfer §§40.6,45–46](WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md). The exact uniform phase decision input is III §171; its global decoder must be distinguished from the cold encoder constructed here. The present finite orbit proof treats the declared cubic CAR orbit only, not arbitrary eigenframes or the residual box.

Shi, Sun, Jiang, Yan and Du, [arXiv:1110.6681v1, Proposition 2 and Corollary 1](https://arxiv.org/abs/1110.6681v1), and Sabapathy–Simon, [arXiv:1311.0210v1, Theorem 1 and (5.2)–(5.3)](https://arxiv.org/abs/1311.0210v1), antecede the posterior geometry and horizontal optimizer. Shi et al. measure the first tensor factor, so exchange factors to match our measured cold qubit; Sabapathy–Simon measure their $B$ factor, matching our order already. The rational fixture satisfies the algebraic inequality printed in Shi v1, $u+v\ge|ad-bc|$ (strictly here), which reduces to $|k|>|ad-bc|$ for one corner. That printed condition is not used as a validated sufficient theorem. The independent POVM reviewer checked the official v1 TeX and supplied a faithful counterexample to that printed general criterion: diagonal $(2/5,1/10,1/10,2/5)$ and corners $4/25,1/1000$ have eigenvalues $14/25,6/25,101/1000,99/1000$ and both marginals $I/2$. Yet $u+v=161/1000>3/20=|ad-bc|$, while the vertical conditional Bloch radius is $3/5$ and the best horizontal radius is only $161/500$. Strict decrease of binary entropy makes vertical strictly better. Thus the v1 scalar assertion is qualified, while Proposition 2 supplies the correct convex-geometric antecedent. Lemma 188.1 independently proves the fixture optimizer. The posterior construction in §188 is an explicit derivation in the present units, not a claim that all X states have projective discord optima. Koashi–Winter and HJW, and the rank-two concurrence/convex-roof argument associated with [Wootters, arXiv:quant-ph/9709029, Physical Review Letters 80 (1998), 2245–2248](https://arxiv.org/abs/quant-ph/9709029), are classical inputs. The passive rotating sparse obstruction is existing source material. The new scoped deductions are the two optimized Wu certificates at the identical physical state, its complete signed cold orbit, the exact quadratic variation with dimension-independent $6s/m$, faithful small-ratio entropy optimum and stable residual, and the specified phase/fidelity/recovery transfers. No exhaustive literature-priority claim is made.

The original [frontier author files](../../wu-phase-complete-orbit-20261205/povm-frontier/wu-discord-frontier-20261205/x-state-all-povm.txt), signed-fixture author proof, replays and reviewers are retained with their relative dependencies. The original Pro [terminal SSE stream](../../wu-phase-complete-orbit-20261205/povm-frontier/wu-discord-frontier-20261205/oracle-x-optimum.sse), request and answer are unedited. Its observed terminal is `stop` followed by `[DONE]`; it suggested the correct equatorial line but its curvature identity contains a spurious $2(P')^2P/(P^2-v^2)$ term. The actual natural-log perspective derivative, for affine $P$ and $f=P h((1-v/P)/2)$, is

$$
f''=-\operatorname{atanh}(v/P)v''-\frac{(v'-(v/P)P')^2}{P(1-(v/P)^2)}.
$$

Also $J_*=S(\tau)-f(0)=h(a+b)-f(0)$, using the actual warm marginal, whereas the answer subtracts from the cold entropy $h(s)$. Its answer uses bits; natural entropy is bits times $\log2$, and the displayed $\alpha$ multiplies natural entropy. Its preliminary reconstruction of both small masses has an inconsistent printed factor: the actual masses are $(3/40)^3/T=27/576152$ and $(1/8)^3/T=125/576152$, as verified by the exact replay. The later rational rotated state is the intended one. The Pro answer explicitly did not certify either signed energy margin. Lemma 188.1 and the rational replays supply independent proofs; none of the erroneous advisory formulas is a premise.

For formalization, existing Theory III §176 records Mathlib's Hermitian spectral theorem and matrix trace foundations, and main `PartialTraceMutualInformation` and `FiniteTraceDistance` supply physical partial traces and complex trace norm/SVD interfaces. Main `WuCubicConditionalTensorization` is prior conditional-energy context. These suppliers are not proofs of the new all-POVM or collective claims. Standard additional inputs here are quantum Pinsker, two-dimensional fidelity, root-fidelity data processing and minimum classical affinity, Powers–Størmer, and positivity under partial transpose. The two original terminal reviews are archived unedited. The phase review is `approve`; the POVM review approves both mathematical cores but returns `comment` for the required literature correction X1, resolved by the preceding exact counterexample and removal of the invalid sufficient-condition invocation. Its disclosed procedural deviation rewrote a regenerable worker replay output once, without changing source; no prior byte identity of that output is claimed. The editor preserves all author proof/replay sources, reruns the independent rational checker, and attributes the phase reviewer’s stronger exact factorization separately. These scoped reviews do not certify every later editorial line or the original general Wu sign. The source archive and acceptance record identify inspected supplier files; no Lean compilation was launched.

The new substantive proof targets for [Requests #1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256) are Proposition 189.1, Theorem 189.2, Theorem 190.1, Theorem 191.1, Theorem 192.1, Theorem 193.1, Proposition 193.2 and Theorem 194.1, with their exact quantifiers and encoder classes. The Petz/statistics cross reference is [Requests #1363](https://github.com/the-omega-institute/trureturing-requests/issues/1363), following its separate exact-score delivery. The curvature lemma is supplied as a dependency; the known posterior and concurrence facts are not relabeled as new targets. Native ingestion keeps these as outstanding proof candidates; neither mathematical prose review nor replay is kernel or official Wu acceptance.

The general faithful original signed Wu deficit, the full arbitrary-sign/multimode (3.54), and Conjecture 3.14 remain open. Both finite signed fixtures here have positive actual deficit. The measured warm information estimates, phase decisions and recovery obstructions do not settle that remaining general sign.

## 追加锚（本行以下为增补区）

## 196. Exact parity-commuting last-mode rotation: physical conventions

This append follows §§187–195 at Theory PR [#458](https://github.com/the-omega-institute/trureturing-source-theories/pull/458), merge `79d29999d346bd10620123527cfc1f872f3936d2`. It preserves every predecessor byte, atom and context version. Theory III §§81–82 already give a general complex one-site quadratic and sphere solver. The local one-corner antecedent is the independently checked orbit in Theorem 189.2; the explicit two-corner cross coefficient, sharp phase-curvature structure and strict shared-axis gap below specialize and extend these inputs. The [author proof](../../wu-parity-rotation-20261205/author/proof.txt) and its replay are retained unedited. The new results optimize the original physical deficit on the stated orbit; the general sign in Wu (3.54) remains outstanding.

Fix any finite $n\ge1$, real $p>1$, $p'=p/(p-1)$, and finite $\beta_j\ge0$. Put $r=1/p$, $t_j=e^{\beta_j/p}$, $\gamma_j=pp'/[2(1+t_j^p)]$, $d_j=\operatorname{diag}(1,t_j^p)/(1+t_j^p)$, $D=\bigotimes_jd_j$, and $\alpha=A_p(\max_j\beta_j)$, where

$$
A_p(b)=\frac{pp'\sinh(b/(2p))\sinh(b/(2p'))}{b\sinh(b/2)}\quad(b>0),\qquad A_p(0)=\tfrac12.
$$

Use the actual occupation CAR jumps $J_j=Z^{\otimes(j-1)}\otimes e\otimes I^{\otimes(n-j)}$, $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$, and total parity $T=Z^{\otimes n}$. For a trace-one positive semidefinite $\rho$, define

$$
\begin{aligned}
E_j(\rho)&=\gamma_j\left[\operatorname{Tr}\rho(t_j^pJ_jJ_j^\ast+J_j^\ast J_j)
-t_j^{p-1}\operatorname{Tr}(\rho^{1-r}J_j\rho^rJ_j^\ast)
-t_j\operatorname{Tr}(\rho^rJ_j\rho^{1-r}J_j^\ast)\right],\\
\Delta(\rho)&=\sum_jE_j(\rho)-\alpha D_{\rm rel}(\rho\Vert D).
\end{aligned}
$$

These are Wu v1 (3.54)–(3.55) in ordinary-trace density coordinates, as in [the real-power normalization, Definitions 2.1–2.2 and Lemma 3.2](WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md): take $M=\rho^{1/p}$, $\operatorname{Tr}M^p=1$, and $X=D^{-1/(2p)}MD^{-1/(2p)}\ge0$. The directed cell expansion gives the displayed energy, in any mode count, because each jump has the same source/target Gibbs ratio. All logarithms are natural; $0^a=0$ for $a>0$ and $0\log0=0$. Thus arbitrary ranks, complex entries and repeated eigenvalues are included. No ordering of the temperatures is needed. Denote the last mode by $C$, and abbreviate $J=J_n$, $t=t_n$, $\gamma=\gamma_n$, $W=t^{p-1}+t$.

## 197. Exact azimuth elimination and last-mode minimum

**Theorem 197.1 (parity-commuting physical last-mode minimum).** Suppose $[\rho,T]=0$. For $O\in U(2)$ put $\rho_O=(I\otimes O)\rho(I\otimes O)^\ast$, $v=|O_{01}|^2$, and $s=(\operatorname{Tr}_{1,\ldots,n-1}\rho)_{00}$. Define

$$
\begin{gathered}
B=\operatorname{Tr}(\rho^rJ\rho^{1-r}J^\ast),\quad
C=\operatorname{Tr}(\rho^{1-r}J\rho^rJ^\ast),\quad
K=\operatorname{Tr}(\rho^rJ\rho^{1-r}J),\\
F=[\gamma(t^p-1)-\alpha\beta_n](1-2s),\quad A=1+2|K|,\\
D_0=\Delta(\rho),\qquad
D_1=F-\gamma\{t^{p-1}(A-2C)+t(A-2B)\},\qquad
D_2=\gamma W(A-B-C).
\end{gathered}
$$

At each fixed $v\in[0,1]$, $\min_O\Delta(\rho_O)=D_0+D_1v+D_2v^2$, with the minimum taken over the physical azimuths at that $v$. If $D_2>0$, the global minimum is this polynomial at $v_*=\min(1,\max(0,-D_1/(2D_2)))$, uniquely in $v$. If $D_2=0$, the deficit is constant on the entire last-mode orbit. In an interior nonzero-$K$ case, attainment is exactly the phase condition $a\overline bK=|abK|$ below; at the endpoints or $K=0$ every azimuth attains the fixed-$v$ minimum.

Proof. Every earlier physical $J_j$ commutes with $I\otimes O$, so its full energy is invariant. Taking the previous-mode trace of $T\rho T=\rho$ shows the actual last marginal commutes with $Z$. Its rotated zero occupation is exactly $s+(1-2s)v$. All earlier marginals and the joint entropy are invariant. Hence the relative entropy increases by $\beta_n(1-2s)v$, and the affine last-energy term increases by $\gamma(t^p-1)(1-2s)v$.

The literal conjugated jump is

$$
(I\otimes O)^\ast J(I\otimes O)=hT+aJ+bJ^\ast,\qquad
|h|^2=v(1-v),\quad |a|=1-v,\quad |b|=v.
$$

Conjugating a trace by $T$ kills the mixed terms between $T$ and $J$ or $J^\ast$. The $T,T$ mixed trace is $\operatorname{Tr}\rho=1$. Cyclicity identifies $\operatorname{Tr}(\rho^rJ^\ast\rho^{1-r}J)=C$ and identifies $K$ with its $r\leftrightarrow1-r$ version. Thus the first directed mixed trace becomes

$$
v(1-v)+(1-v)^2B+v^2C+2\operatorname{Re}(a\overline bK),
$$

and the other exchanges $B,C$ with the same cross term. Their negative coefficients sum to $-\gamma W$. Both are therefore optimized by maximizing the real part. Every required phase is realized by

$$
O=\begin{pmatrix}\sqrt{1-v}&-e^{-i\chi}\sqrt v\\e^{i\chi}\sqrt v&\sqrt{1-v}\end{pmatrix},
\quad a=1-v,\quad b=-e^{2i\chi}v,
$$

choosing $2\chi=\arg K+\pi$ when $K\ne0$. The attained real part is $v(1-v)|K|$. Substitution proves the quadratic; §198 proves its curvature and degenerate clauses. All arguments use positive powers, so zero eigenvalues introduce no inverse or support restriction. $\square$

## 198. Sharp curvature, equality and endpoint order

**Theorem 198.1 (sharp phase-curvature bound and degeneracy).** In Theorem 197.1,

$$
B+C+2|K|\le1,\qquad D_2\ge4\gamma W|K|\ge0.
$$

Equality in the first inequality, equivalently in the sharp curvature bound, holds precisely when $\rho$ commutes with a maximizing unitary $V_\eta=J+e^{i\eta}J^\ast$, where $\operatorname{Re}(e^{-i\eta}K)=|K|$. Moreover $D_2=0$ holds exactly when $[\rho,J]=0$; then $K=0$, $B=C=s=1/2$ and $D_1=0$. Sharpness with $|K|>0$ occurs for every $p>1$ on the faithful two-mode states $\rho=I/4-kY\otimes Y$, $0<k<1/4$, with corners $k,-k$ and $Y=\left(\begin{smallmatrix}0&-i\\i&0\end{smallmatrix}\right)$.

Proof. For any unitary $V$, diagonalize $\rho$ and apply $x^ry^{1-r}\le rx+(1-r)y$ to $\sum_{i,j}\lambda_i^r\lambda_j^{1-r}|V_{ij}|^2$. Both squared-entry sums are one, so the result is at most $\operatorname{Tr}\rho=1$. Since $0<r<1$, equality holds exactly when every nonzero $V_{ij}$ connects equal eigenvalues, that is, $[\rho,V]=0$, including zero eigenvalues. The CAR identities $J^2=0$ and $JJ^\ast+J^\ast J=I$ make $V_\eta$ unitary, and its mixed trace is $B+C+2\operatorname{Re}(e^{-i\eta}K)$. Maximizing proves the bound and its equality assertion.

The same scalar argument applied to the combined squared entries of $J,J^\ast$ gives $B+C\le1$, with equality exactly when $[\rho,J]=0$: the combined row and column sums are one. Since $D_2=\gamma W(1-B-C+2|K|)$, zero curvature forces this commutation and $K=0$. Conversely commutation gives $K=\operatorname{Tr}(\rho J^2)=0$, and cyclicity gives $B=C=1/2$. Also $s=\operatorname{Tr}(\rho JJ^\ast)=1/2$, proving $D_1=0$ and full-orbit constancy. In the faithful sharpness example, $\rho$ commutes with $V_0=Z\otimes X$, and the two-block formula in §199 gives $K>0$, proving equality with a nonzero cross coefficient. $\square$

**Corollary 198.2 (endpoint order and phase effect).** The endpoint difference is

$$
D_1+D_2=F+\gamma(t^{p-1}-t)(C-B),
\qquad
v_*=\operatorname{clip}_{[0,1]}\left(\frac12-\frac{D_1+D_2}{2D_2}\right)\quad(D_2>0).
$$

It is independent of $K$. At $\beta_n=0$ the positive-curvature optimum is $v_*=1/2$. Relative to deleting the cross term, the exact fixed-$v$ minimum decreases by $2\gamma W|K|v(1-v)$. At fixed $s,B,C$ this brings the optimal $v$ weakly toward $1/2$ as $|K|$ increases.

Proof. Add the two coefficients, then complete the square. The deleted-cross polynomial has $A=1$; subtraction gives the stated improvement. $\square$

## 199. Two physical corners and the exact shared-marginal phase interval

**Proposition 199.1 (two-corner cross coefficient and complete phase range).** For two modes, write $\rho$ in physical warm-first order $00,01,10,11$, with parity blocks $(00,11)$ and $(01,10)$, and corners $k=\rho_{00,11}$, $\ell=\rho_{01,10}$. Let $L_a^e,L_a^o$ be the divided differences of $x^a$ on the eigenvalues of the even and odd blocks. Then

$$
K=-\overline k\ell\,[L_r^eL_{1-r}^o+L_{1-r}^eL_r^o].
$$

For a scalar zero block use its zero off-diagonal matrix-power entry directly rather than an undefined derivative. If either corner vanishes, $K=0$, recovering the one-corner antecedent. Writing the four diagonal entries as $a,b,c,d$ in occupation order, equality in Theorem 198.1 is exactly $a=b$, $c=d$, $|k|=|\ell|$, while $D_2=0$ is exactly $\rho=\operatorname{diag}(a,a,c,c)$. Fix the actual two seed marginals, the two assigned parity-block spectra, and one physical last-mode $O$ with parameter $v$. Across all such seeds, the actual rotated marginals and joint spectrum agree, and their full deficits fill exactly the interval of half-width $2\gamma W|K|v(1-v)$ centered at the zero-cross value. In particular the full interval width is $4\gamma W|K|v(1-v)$.

Proof. Direct expansion of $\operatorname{Tr}(\rho^rJ\rho^{1-r}J)$ gives the displayed expression, or its literal matrix-entry form at a zero block. The direct commutator condition $[\rho,J+\xi J^\ast]=0$, $|\xi|=1$, is $a=b$, $c=d$, $\ell=-\xi k$, giving the equality sets. The sharp trace bound also makes every fixed-phase quadratic convex: its curvature is $\gamma W[1-B-C-2\operatorname{Re}(\eta K)]\ge0$, where $|\eta|=1$. The marginal diagonals, total trace and one parity-block trace determine the four diagonal entries. The block determinants then fix $|k|,|\ell|$, so every diagonal entry of both powers, $s,B,C$ and $|K|$ is fixed. The seed energies and entropy are also fixed: the directed mixed traces of both physical jumps use only those diagonal power entries. Independent local diagonal phases vary the relative phase of $k,\ell$ through a full circle while preserving these data. Applying the same $O$ leaves the warm marginal unchanged and conjugates the same cold marginal, so both actual output marginals agree throughout. Theorem 197.1's unoptimized cross term is $-2\gamma W\operatorname{Re}(a\overline bK)$, whose range is exactly the claimed interval. This is a phase range at fixed assigned block spectra and fixed $O$, not an optimization over unrelated marginals. $\square$

## 200. Faithful cubic fixture with an indispensable azimuth

**Proposition 200.1 (positive original deficit and strict interior angle).** Let $p=3$, $(t_w,t_c)=(2,16)$, with four positive roots $(3/40,1,1/8,2)$ cubed and normalized by their cube sum. Before the cold unitary, conjugate the even and odd planes by the rational rotations $R(u)=\left(\begin{smallmatrix}(1-u^2)/(1+u^2)&-2u/(1+u^2)\\2u/(1+u^2)&(1-u^2)/(1+u^2)\end{smallmatrix}\right)$ at $u=1/100,3/100$ respectively. For this faithful physical density,

$$
\frac{247}{10^6}<v_*<\frac{249}{10^6},\qquad
\frac8{10^9}<\Delta(\rho)-\min_O\Delta(\rho_O)<\frac9{10^9},
$$

and the actual minimum satisfies

$$
0.0015373711646266063212<\min_O\Delta(\rho_O)<0.0015373711646266063213.
$$

For the opposite azimuth the minimum is uniquely at $v=0$. The phase-extreme states at $v_*$ have identical actual marginals and joint spectrum but distinct original deficits, separated by $4\gamma W|K|v_*(1-v_*)>0$.

Proof. The [unaltered author replay](../../wu-parity-rotation-20261205/author/replay.py) computes both powers, both literal jumps, rational $B,C,K,F,D_1,D_2$, and $v_*=-D_1/(2D_2)$. It proves the first two bounds by rational inequalities. Its actual energy evaluation and outward rational logarithm intervals prove the displayed minimum bounds, not merely its positivity. Here $K>0$. Replacing $A=1+2|K|$ by $1-2|K|$ for the opposite azimuth gives strictly positive linear coefficient and nonnegative curvature, so its minimum is at zero. Apply Proposition 199.1 for the shared-marginal statement. Explicitly the local one-particle phases $\pi/2,-\pi/2$ fix the even corner and negate the odd corner; the same optimizing $O$ then realizes the opposite extreme. The replay has been rerun, with its dependency resolved against the exact existing #458 archive. $\square$

## 201. Strict common warm-axis gap and its spectator lift

**Theorem 201.1 (strict physical shared-axis gap).** For cubic $p=3$, $(t_w,t_c)=(2,16)$, use the faithful physical product seed $\tau_w\otimes I/2$, $\tau_w=\operatorname{diag}(512,1)/513$. Allow every warm $U\in U(2)$ and every cold unitary. Write $x\in[-1,1]$ for the $Z$ coordinate of $U^\ast ZU$ in this seed eigenbasis; every $x$ is attained. Split the original product deficit as $F_w=E_w-\alpha D_{\rm rel}(U\tau_wU^\ast\Vert d_w)$ and $F_c=E_c-\alpha D_{\rm rel}(I/2\Vert d_c)$. Then

$$
F_w(x)=c_w+Lx+A_wx^2,\quad F_c(x)=c_c-T_cx^2,\qquad
L=\frac{4605}{7904},\quad A_w=\frac{49}{152},\quad T_c=\frac{294}{4579},
$$

and the exact strict relaxation gap is

$$
\min_x(F_w+F_c)-\min_xF_w-\min_xF_c
=A_w\left(1-\frac{4605}{5096}\right)^2
=\frac{241081}{80557568}>0.
$$

The separate warm optimum has $x=-4605/5096$, whereas the physical sum is uniquely minimized in polar coordinate at $x=-1$. A cold unitary has no effect. For every $n\ge2$, prepend $n-2$ maximally mixed spectators at $\beta_j=0$, and place these warm and cold modes last. The same gap holds over product local rotations, with the spectators remaining flat and the physical CAR parity strings retained.

Proof. Put $m=511/513$, $B_w=8/513$, $C_w=64/513$, $G=B_w+C_w$. The actual warm zero occupation is $(1+mx)/2$. The squared diagonal modulus of $U^\ast eU$ is $(1-x^2)/4$ and its directed off-diagonal squared moduli are $(1+x)^2/4,(1-x)^2/4$. Substitute these into the two directed warm mixed traces and retain the Gibbs field. This gives

$$
L=\frac{m[\gamma_w(t_w^p-1)-\alpha\beta_w]-\gamma_w(t_w^{p-1}-t_w)(C_w-B_w)}2,
\qquad A_w=\frac{\gamma_w(t_w^{p-1}+t_w)(1-G)}4.
$$

In these units $\gamma_w=1/4$, $\alpha\log2=255/1456$, $\beta_w=3\log2$, and the displayed fractions follow. The notation $A_w$ here is only the quadratic coefficient, not Wu's one-mode logarithmic Sobolev coefficient.

The physical cold jump contains the same warm axis: in the seed frame it is $(U^\ast ZU)\otimes e$, and

$$
\operatorname{Tr}\bigl(\tau_w^r(U^\ast ZU)\tau_w^{1-r}(U^\ast ZU)\bigr)=x^2+(1-x^2)G.
$$

The flat cold factor gives $1/2$ in either directed mixed trace, its occupation is $1/2$, and its entropy field is constant. Thus $T_c=\gamma_c(t_c^{p-1}+t_c)(1-G)/2=294/4579$. Here $A_w-T_c>0$, and the unconstrained vertex of the sum is $-L/[2(A_w-T_c)]=-1109805/983528<-1$, proving its endpoint minimum. The separate warm vertex is interior, and $F_c$ is minimized at both poles. Subtract the minima to obtain the exact gap.

For the lift, each flat spectator contributes mixed moment $\operatorname{Tr}((I/2)^rZ(I/2)^{1-r}Z)=1$. The earlier zero-temperature jumps commute with the product state, hence have zero energy, and the spectators have zero relative entropy to their flat Gibbs states. Both active energies and entropy terms are consequently exactly the two-mode quantities. This proves the lift for every $n$ without a dimension-dependent approximation. The statement concerns these product local rotations, not arbitrary entangling rotations of the preceding modes. $\square$

## 202. Sources, separate evidence and remaining sign

Wu, [arXiv:2610.33686v1, Theorem 3.1 and (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3), retains credit for the signed problem, normalization, coefficient and one-mode theorem. The repository normalization cited in §196 and the one-corner Theorem 189.2 at #458 are the checked local antecedents. The general one-site sphere solver in Theory III §§81–82 retains its antecedent status. The explicit $n$-mode parity-commuting quadratic, two-corner phase range and strict shared-axis deductions are `repo-derived`; no exhaustive literature-priority claim is made.

Proof credit for the general last-mode formula, faithful cubic fixture and strict gap belongs to the supplied author task `wu-parity-rotation-20261205`. The separate native sshx inquiry `wu-parity-rotation-audit-01a1da1d-20261205` reached a genuine `COMPLETE` terminal with carrier exit zero and verdict `propose`, reporting a complete scoped independent two-corner proof in a fixed warm basis, not an approval of this later editorial append. Its [proof](../../wu-parity-rotation-20261205/audit/proof.txt), original checker, recorded output and native terminal envelope are preserved separately. It independently derives the same real-$p$ two-mode coefficients, phase and equality conditions, and isolates the interior sign obligation. Its symbolic identities and 108 exact signed rational cases have been rerun through the portable entry point; its 500 high-precision orbit identities and 100 attained minima remain explicitly diagnostic evidence. The editor integrated those supported fixed-basis conclusions and directly checked the general $n$-mode parity proof and the strict common-axis lift, which are outside that inquiry’s stated two-mode scope. No new worker or review seat was dispatched, and no blind multi-model consensus is claimed.

The unedited [Oracle SSE](../../wu-parity-rotation-20261205/author/oracle.sse), request and parsed answer have observed model `gpt_6_pro`, terminal `stop` and `[DONE]`. Its structural observation $U^\ast ZU=(U^\ast eU)(U^\ast eU)^\ast-(U^\ast eU)^\ast(U^\ast eU)$ is valid and explains the shared-axis constraint. Its displayed equation (2) omits the necessary diagonal $hZ$ term and misnormalizes the conjugated lowering jump: at an equatorial angle its displayed off-diagonal matrix is invertible, while an actual conjugate of $e$ has rank one. Consequently its subsequent affine occupation and polar formula do not calculate the original physical deficit. Only the checked shared-axis direction is used; the physical minimization and strict gap above are independently derived.

The [evidence manifest and runnable instructions](../../wu-parity-rotation-20261205/evidence.json) bind raw inputs, prior dependency bytes, read-only source comparisons and exact outputs. The author replay uses Python's standard library and the existing #458 rational-interval module, reached by a small relative forwarding module; the original replay bytes are unchanged. The portable independent replay entry point and editor's finite $n=1,2,3$ CAR calculations use SymPy and mpmath as specified in the archive. The editor directly checked the universal parity argument and the exact strict product/spectator lift. Finite checks supplement those proofs; decimal diagnostic agreement is not a universal certificate. Main was inspected read only at `9421942dbd5dc6c552c260985ac3447ff267ed5b`. Existing `WuParityOrbit`, `WuParityCoherence`, `WuAlignedRealPowerOrbit`, `WuCubicConditionalTensorization` and `Matrix/SpectralPower` supply prior orbit and matrix context, not formal coverage of these new targets.

The substantive new proof candidates for [Requests #1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256) are Theorems 197.1 and 198.1, Corollary 198.2, Propositions 199.1 and 200.1, and Theorem 201.1, with exact atom IDs supplied by native scoped ingestion. On an interior positive-curvature branch, the still-needed sign inequality is $4D_2D_0\ge D_1^2$; the exact minimizer does not prove it universally. These are mathematical prose and exact finite replay results, not Lean/kernel or official Wu acceptance. The general faithful signed deficit, full arbitrary-sign/multimode (3.54), and Conjecture 3.14 remain open; optimizing this fixed last-mode orbit does not establish their sign.

## 追加锚（本行以下为增补区）

## 203. Fixed assigned parity spectra: family and physical normalization

This append follows [Theory #459](https://github.com/the-omega-institute/trureturing-source-theories/pull/459), merge `71efe6e0f890ce9f25fba96d818242053af9c08c`, §§196–202. It leaves those bytes and claims intact. It adds simultaneous optimization of both complex parity-block eigenframes and the entire cold unitary, with the two block spectra separately fixed. The one-site Pauli sphere optimization for arbitrary seeds is already [Theory III §§81–82](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md); it is not a new result here. The [original author text](../../wu-parity-rotation-20261205/author/fixed-parity-spectra.txt) and [independent audit](../../wu-parity-rotation-20261205/fixed-spectra-audit/audit.txt) retain their provenance.

Use exactly §196 with two CAR modes: warm-first occupation order $00,01,10,11$, $J_w=e\otimes I=E_{02}+E_{13}$, $J_c=Z\otimes e=E_{01}-E_{23}$, $T=Z\otimes Z$, $r=1/p$, $b=1-r$, real $p>1$, finite $\beta_w,\beta_c\ge0$, $t_j=e^{\beta_j/p}$, $\gamma_j=pp'/[2(1+t_j^p)]$, $d_j=\operatorname{diag}(1,t_j^p)/(1+t_j^p)$ and $\alpha=A_p(\max(\beta_w,\beta_c))$, including $A_p(0)=1/2$. With actual empty occupations $z_j$ and ordinary traces, the physical deficit is

$$
\begin{aligned}
E_j(\rho)&=\gamma_j\left[1+(t_j^p-1)z_j-t_j^{p-1}\operatorname{Tr}(\rho^bJ_j\rho^rJ_j^\ast)-t_j\operatorname{Tr}(\rho^rJ_j\rho^bJ_j^\ast)\right],\\
\Delta(\rho)&=E_w(\rho)+E_c(\rho)-\alpha D_{\rm rel}(\rho\Vert d_w\otimes d_c).
\end{aligned}
$$

Fix separately assigned spectra $\lambda_e^+\ge\lambda_e^-\ge0$ on $(00,11)$ and $\lambda_o^+\ge\lambda_o^-\ge0$ on $(01,10)$, whose four values sum to one. The family consists of every seed $[\rho,T]=0$ with these block spectra, followed by every physical $(I\otimes O)\rho(I\otimes O)^\ast$, $O\in U(2)$. There is no independent choice of marginal data. All these densities are physical inputs to the original homogeneous inequality: recover its positive input by the inverse Gibbs sandwich in §196. At mass $m>0$ its deficit is $m\Delta$.

For $a>0$ set $s_a^e=(\lambda_e^+)^a+(\lambda_e^-)^a$, $d_a^e=(\lambda_e^+)^a-(\lambda_e^-)^a$, and analogously for $o$. In a seed eigenframe write

$$
E_a^\pm=(s_a^e\pm d_a^e x)/2,\qquad O_a^\pm=(s_a^o\pm d_a^o y)/2,\qquad -1\le x,y\le1.
$$

These are the power diagonals in the ordered even and odd blocks. Their corner moduli are $d_a^e\sqrt{1-x^2}/2$ and $d_a^o\sqrt{1-y^2}/2$; all positive powers share the phase of their block's corner. Every such coordinate and phase is realized by a complex block eigenframe. If a block is scalar its coordinate is redundant.

## 204. Exact elimination of physical phases and block geometry

**Theorem 204.1 (fixed-spectrum physical reduction).** For the family in §203 and fixed $v=|O_{01}|^2\in[0,1]$, the minimum over physical azimuths at prescribed $x,y$ is attained and equals

$$
f_v(x,y)=C(v)+A(v)x+B(v)y+K(v)xy-L(v)\sqrt{1-x^2}\sqrt{1-y^2},
$$

where $C,A,B,K$ are polynomials of degree at most two in $v$, and

$$
L(v)=\frac{\gamma_c(t_c^{p-1}+t_c)}2
\left(d_r^ed_b^o+d_b^ed_r^o\right)v(1-v)\ge0.
$$

Explicitly let $D_{\epsilon,\eta}(v)$ be the actual deficit of the diagonal seed with $(x,y)=(\epsilon,\eta)$ after a cold rotation of magnitude $v$, for $\epsilon,\eta\in\{-1,1\}$. Then $(C,A,B,K)=\frac14\sum_{\epsilon,\eta}D_{\epsilon,\eta}(v)(1,\epsilon,\eta,\epsilon\eta)$. Consequently the entire family minimum is $\min_{(v,x,y)\in[0,1]\times[-1,1]^2}f_v(x,y)$, with physical attainment.

Proof. Literal expansion of the two signed jumps gives, before the cold rotation,

$$
\begin{aligned}
\operatorname{Tr}(\rho^aJ_w\rho^{1-a}J_w^\ast)&=E_a^+O_{1-a}^-+O_a^+E_{1-a}^-,\\
\operatorname{Tr}(\rho^aJ_c\rho^{1-a}J_c^\ast)&=E_a^+O_{1-a}^++O_a^-E_{1-a}^-.
\end{aligned}
$$

The distinct target rows have opposite parity, as do the distinct source columns; their cross entries vanish. These traces are bilinear in $x,y$. The seed occupations are $w=E_1^++O_1^+$ and $s=E_1^++O_1^-$; the rotated actual cold occupation is $q=s+(1-2s)v$. Warm energy is unchanged by $I\otimes O$. The entropy is exactly

$$
D_{\rm rel}=-S(\rho)+\log(1+t_w^p)+\log(1+t_c^p)-\beta_w(1-w)-\beta_c(1-q).
$$

Its intrinsic term $S(\rho)$ is fixed by the four assigned eigenvalues. Thus all occupation fields are affine in $x,y$ at fixed $v$, and no marginal entropy replaces the joint entropy.

Put $B_a=\operatorname{Tr}(\rho^aJ_c\rho^{1-a}J_c^\ast)$, $\kappa=\operatorname{Tr}(\rho^rJ_c\rho^bJ_c)$ and $k_a=(\rho^a)_{03}$, $\ell_a=(\rho^a)_{12}$. Including the relative minus sign of $J_c$, §199 or direct entry expansion yields

$$
\kappa=-\overline{k_r}\ell_b-\overline{k_b}\ell_r,\qquad
|\kappa|=\frac{d_r^ed_b^o+d_b^ed_r^o}{4}\sqrt{1-x^2}\sqrt{1-y^2}.
$$

The pullback is $hT+aJ_c+b_cJ_c^\ast$, with $|h|^2=v(1-v)$, $|a|=1-v$, $|b_c|=v$. Its mixed $T,J_c$ traces vanish by parity; its $T,T$ trace is one. The remaining directed trace is $v(1-v)+(1-v)^2B_r+v^2B_b+2\operatorname{Re}(a\overline{b_c}\kappa)$. Exchanging $r,b$ exchanges the two $B$ terms and keeps the cross term. Their negative energy coefficients sum to $-\gamma_c(t_c^{p-1}+t_c)$. A physical cold azimuth attains $\operatorname{Re}(a\overline{b_c}\kappa)=v(1-v)|\kappa|$, as explicitly realized in §197. This proves precisely the displayed $-L$ term. The rest is bilinear, determined by the four diagonal endpoints, and quadratic in $v$. Compactness and the realizing phases prove attainment, not a relaxation. $\square$

## 205. Scalar minimum and equivalent univariate polynomial inequalities

**Theorem 205.1 (exact scalar elimination and reversible sign test).** In Theorem 204.1, for each $v$ the exact minimum over both block frames and all cold azimuths is

$$
m(v)=\min_{-1\le y\le1}\left[C+By-\sqrt{(A+Ky)^2+L^2(1-y^2)}\right].
$$

For any real requested margin $d$, the entire physical family has $\Delta\ge d$ if and only if, for every $v\in[0,1]$, both $C-d+B\ge0$ and $C-d-B\ge0$, both $U+V+W\ge0$ and $U-V+W\ge0$, and the following implication hold:

$$
\begin{gathered}
U=B^2-K^2+L^2,\quad V=2[(C-d)B-AK],\quad W=(C-d)^2-A^2-L^2,\\
\bigl(U>0\ \text{and}\ -2U<V<2U\bigr)\ \Longrightarrow\ 4UW-V^2\ge0.
\end{gathered}
$$

The two unsquared sign polynomials have degree at most two in $v$; $U,V,W$, endpoint tests and vertex selectors have degree at most four; the discriminator has degree at most eight. These are univariate polynomial interval tests, with the branch implication retained.

Proof. At fixed $y$, scalar Cauchy–Schwarz on the upper unit semicircle gives

$$
\min_{-1\le x\le1}\bigl[(A+Ky)x-L\sqrt{1-y^2}\sqrt{1-x^2}\bigr]
=-R,\qquad R=\sqrt{(A+Ky)^2+L^2(1-y^2)}.
$$

For $R>0$ the minimizing vector is $(x,\sqrt{1-x^2})=(-(A+Ky),L\sqrt{1-y^2})/R$, which belongs to that semicircle. If $R=0$ every $x$ works. For the scalar minimum one can test $y=\pm1$ and any isolated interior stationary point satisfying $2B\sqrt{Q(y)}=Q'(y)$, where $Q(y)=(A+Ky)^2+L^2(1-y^2)$. When $L>0$, $Q>0$ in the interior, and

$$
\frac{d^2}{dy^2}[-\sqrt Q]=\frac{(Q')^2-2Q''Q}{4Q^{3/2}}
$$

has constant-sign numerator. Hence there is at most one isolated stationary point; an affine or constant degeneracy is covered by endpoints. Squaring the stationary equation requires retaining its original sign condition. If $L=0$, the function is affine minus an absolute value, so an endpoint minimizes it.

The inequality $C-d+By\ge\sqrt{Q(y)}$ for every $y$ is equivalent to $C-d\ge|B|$ together with $(C-d+By)^2-Q(y)\ge0$ throughout $[-1,1]$. The first condition is necessary and makes squaring reversible. The second polynomial is exactly $Uy^2+Vy+W$. A concave or affine quadratic, or a convex one whose vertex lies outside the interval, is minimized at an endpoint. Only if $U>0$ and $|V|<2U$ must its vertex also be tested; its value is $(4UW-V^2)/(4U)$. At equality $|V|=2U$ the endpoint test suffices. This proves necessity and sufficiency, including zero coefficients.

No division by a spectral gap occurs. Scalar or zero blocks have $d_a=0$, redundant coordinates and $L=0$; individual zero eigenvalues use $r,b>0$ and $0\log0=0$. Repetition between blocks causes no difficulty and does not change their assigned spectra. The all-$v$ requirement cannot be replaced by finitely many samples. For unspecified real spectra or exponents the polynomial coefficients need not be algebraic; this equivalence alone is not an automatic exact sign algorithm for arbitrary real constants. $\square$

## 206. Uniform endpoint gap and a strictly positive attained cubic minimum

**Lemma 206.1 (endpoint gap dominates physical interference).** Suppose at each $v$ the three endpoints other than $(-1,1)$ exceed $D_{-1,1}(v)$ by at least $\delta>0$, and $\delta>4L(v)$. Then $f_v$ is minimized uniquely in $(x,y)$ at $(-1,1)$.

Proof. Set $a=(1+x)/2$, $b_0=(1-y)/2$. Bilinear interpolation puts total nonpreferred weight $a+b_0-ab_0\ge(a+b_0)/2$. Also

$$
\sqrt{1-x^2}\sqrt{1-y^2}\le\frac{(1-x^2)+(1-y^2)}2\le2(a+b_0).
$$

Thus $f_v-D_{-1,1}(v)\ge(\delta/2-2L(v))(a+b_0)$, positive unless $a=b_0=0$. $\square$

**Theorem 206.2 (exact full fixed-spectrum minimum).** Fix $p=3$, $(t_w,t_c)=(2,16)$, the even block eigenvalues $2^3/\mathcal T,(3/40)^3/\mathcal T$ and odd block eigenvalues $1/\mathcal T,(1/8)^3/\mathcal T$, where the cube sum is $\mathcal T=72019/8000$. Over every complex eigenframe of both assigned blocks and every cold $U(2)$, the minimum of the original physical deficit is attained at $(x,y,v)=(-1,1,0)$, by

$$
\rho_\ast=\operatorname{diag}(27,64000,125,512000)/576152.
$$

It equals exactly

$$
\begin{gathered}
\Delta_\ast=\frac{95755}{9441978976}-\frac{255}{1456\log2}D_\ast,\\
D_\ast=\sum_i\lambda_i\log\lambda_i+w\log9+(1-w)\log(9/8)
+s\log4097+(1-s)\log(4097/4096),\\
\lambda=(27,64000,125,512000)/576152,\quad w=64027/576152,\quad s=152/576152,
\end{gathered}
$$

and has the rigorous enclosure

$$
0.0000086534507414991444121095752513975
\le\Delta_\ast\le
0.0000086534507414991444121095752513976.
$$

In particular $865/10^8<\Delta_\ast<866/10^8$. The minimizing density is unique within the declared family; diagonal cold phases and eigenvector phase choices give the same density.

Proof. Exact rational power matrices give $D_{\epsilon,\eta}(v)=D_{\epsilon,\eta}(0)+a_{\epsilon,\eta}v+b_{\epsilon,\eta}v^2$, with

$$
\begin{array}{c|rr}
(\epsilon,\eta)&a_{\epsilon,\eta}&b_{\epsilon,\eta}\\\hline
(-1,1)&21312/295061843&2416464/17356579\\
(-1,-1)&135973926/3835803959&864144/17356579\\
(1,1)&-517925574/3835803959&864144/17356579\\
(1,-1)&-82181088/295061843&2416464/17356579
\end{array}
$$

The preferred endpoint is strictly increasing in $v$. The other endpoint gaps, after subtracting its polynomial, have exact full-interval lower bounds respectively

$$
\frac{98651080405}{490982906752},\qquad
\frac{643061530749}{490982906752},\qquad
\frac{172337344937}{245491453376},
$$

all greater than $11/100$. These gaps are rational: the common intrinsic entropy cancels and $\alpha\beta_j$ is rational at these temperatures. The exact maximum of $L(v)$ is $194040/17356579<3/250$. Thus $\delta=11/100>4\max L$ in Lemma 206.1 forces $x=-1,y=1$, and the preferred endpoint's positive slope and curvature force $v=0$. Direct rational energy evaluation at that density gives $95755/9441978976$; the actual Gibbs relative entropy is the displayed $D_\ast$.

The [byte-preserved author replay](../../wu-parity-rotation-20261205/author/fixed-parity-spectra-replay.py) determines each endpoint polynomial from physical $v=0,9/25,1$ after its quadratic form has been proved. It bounds the preferred endpoint above by $7/50$ and each other endpoint below by $1/4$, also yielding the sufficient gap $11/100$. The [independent exact checker](../../wu-parity-rotation-20261205/fixed-spectra-audit/exact-check.py) separately certifies the rational gap minima just displayed and encloses $\Delta_\ast$ using outward rational logarithms. Its positive atanh-series remainder is bounded by $2z^{2n+1}/[(2n+1)(1-z^2)]$ after $n$ terms, with exact range reduction and tolerance $10^{-75}$. The enclosure, unlike decimal minimization, is proof evidence; the uniform continuum argument is the endpoint-gap estimate above. $\square$

## 207. Provenance, exact evidence and the remaining sign problem

The normalization and original all-sign problem are Wu, [arXiv:2610.33686v1, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3), with the all-real density-coordinate derivation in the linked real-power volume and §196. The last-mode pullback, attainable phase and two-corner identity are inherited from §§197–199. The new scoped deductions are Theorems 204.1 and 205.1, Lemma 206.1 and Theorem 206.2: simultaneous fixed-block-frame reduction, its exact scalar/polynomial tests, and the attained positive minimum on the specified fixed-spectrum family. These are `repo-derived` ordinary mathematics; no exhaustive literature-priority claim is made. The arbitrary-seed Pauli sphere reduction of III §§81–82 remains prior work.

The source author is the supplied `wu-parity-rotation-20261205` task. The existing independent native review `wu-fixed-parity-spectra-audit-01a1da1d-20261205` ended `COMPLETE`, verdict `approve`, carrier exit zero. Its [terminal envelope](../../wu-parity-rotation-20261205/fixed-spectra-audit/terminal/result.json), unedited audit, standalone checker and original successful output are archived separately from the author. The publishing editor consumed that terminal evidence, checked the physical derivation and reran both exact checkers. This delivery started no additional seat or Lean job; the independent review concerns the supplied fixed-spectrum argument, not a claim of blind consensus on every editorial sentence. The native writing/intake skills are `theory-volume-template` and `codex-theory-ingest`.

The independent checker imports none of the author's helpers. Its 96 exact complex physical cases include ranks one through four, scalar/repeated blocks, a zero block and the fully repeated state; they corroborate signed cells versus mixed traces, bilinear interpolation, the two-corner coefficient and physically realized phase equality. They do not replace the continuum proof. The unchanged author replay reuses the already archived #458 exact supplier through the existing relative forwarding module; no second helper or absolute local import is needed. [The evidence manifest](../../wu-parity-rotation-20261205/fixed-spectra-evidence.json) binds original inputs, consumed terminal artifacts, fresh outputs and runnable commands. The prior main repository was consulted only at `9421942dbd5dc6c552c260985ac3447ff267ed5b`: `WuParityCoherence`, `TwistedTwoModeOUComparison` and `WuConjugateExponentEnergy` provide signed-jump and normalization context, not formal coverage of these new statements. Main's overall $-Z$ convention for the cold jump cancels in paired traces and does not remove the relative sign between its two transitions.

The criterion of Theorem 205.1 applies to each separately fixed assigned spectrum, real $p>1$ and finite nonnegative temperatures after recomputing its physical coefficients. Only Theorem 206.2's declared spectrum and temperatures receive the numerical sign certificate above. Strict positivity and continuity on the compact rotation family imply some neighborhood of that spectrum and those parameters also has positive minimum; no explicit radius or verified uniform numerical margin on a neighborhood is asserted. The displayed numerical margins concern the stated orbit and endpoint-gap calculation only.

Substantive proof targets for [Requests #1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256) are Theorems 204.1, 205.1, 206.2 and Lemma 206.1, with their exact native atoms and source revision supplied in the registration. The first missing step within this physical class is uniform control of the interval tests as the actual assigned block eigenvalues vary. Generic $U(4)$ eigenframes, independent warm rotations and other signed systems can leave the declared family. This append proves no full $U(4)$ isospectral minimum, universal two-mode sign, all-mode/all-sign Wu (3.54), or Conjecture 3.14. The full sign remains open; these ordinary proofs and exact replays claim no Lean/kernel or official Wu acceptance.

## 追加锚（本行以下为增补区）

## 208. Exact four-gap product positivity and a physical PPT certificate

This append continues §§203–207 of [Theory #463](https://github.com/the-omega-institute/trureturing-source-theories/pull/463), source revision `36b6d7d4169f01483e1db267221c04631df4d306`, and the contribution registered at [Requests #1256, comment 7436530276](https://github.com/the-omega-institute/trureturing-requests/issues/1256#issuecomment-7436915584). It retains the physical family and normalization of §203: warm-first order $00,01,10,11$, signed jumps $J_w=E_{02}+E_{13}$ and $J_c=E_{01}-E_{23}$, every complex eigenframe of each assigned parity block, and every subsequent local cold $U(2)$. The main extension is the exact all-temperature two-branch minimum in Theorem 209.1 and its original-sign consequence in Theorem 210.1. Neither an independently rotated warm frame nor a generic $U(4)$ eigenframe is added to this family.

Use real $p>1$, $p'=p/(p-1)$, $r=1/p$, $b=1-r$, finite $\beta_w,\beta_c\ge0$, $t_j=e^{\beta_j/p}$, $\gamma_j=pp'/[2(1+t_j^p)]$, $d_j=\operatorname{diag}(1,t_j^p)/(1+t_j^p)$ and $\alpha=A_p(\max_j\beta_j)$. Here $A_p$ is Wu v1 [(3.55)](https://arxiv.org/html/2610.33686v1#S3.E55), with $A_p(0)=1/2$. All deficits below are the actual

$$
\Delta(\rho)=E_w(\rho)+E_c(\rho)-\alpha D_{\rm rel}(\rho\Vert d_w\otimes d_c)
$$

of §203, with ordinary traces and natural logarithms. In particular no marginal entropy replaces the joint Gibbs relative entropy. Zero eigenvalues use $0^s=0$ for $s>0$ and $0\log0=0$.

**Theorem 208.1 (four-gap iff and exact PPT minimum).** Fix any separately assigned parity spectra allowed in §203 and a cold magnitude $v\in[0,1]$. Let $f_v$ be the attained phase minimum in Theorem 204.1. For a requested real margin $d$, put $\epsilon_i=(-1)^i$ and

$$
D_{ij}=f_v(\epsilon_i,\epsilon_j),\qquad g_{ij}=D_{ij}-d,\qquad
H_d=\begin{pmatrix}
g_{00}&0&0&-L\\
0&g_{01}&-L&0\\
0&-L&g_{10}&0\\
-L&0&0&g_{11}
\end{pmatrix},\quad L=L(v)\ge0.
$$

The following are equivalent: every physical frame and azimuth at this $v$ has $\Delta\ge d$; $H_d$ is nonnegative on every product vector; $H_d$ is nonnegative on every normalized PPT state; and

$$
\boxed{\quad g_{ij}\ge0\quad(i,j\in\{0,1\}),\qquad
\sqrt{g_{00}g_{11}}+\sqrt{g_{01}g_{10}}\ge2L.\quad}
$$

Here PPT means $\sigma\ge0$, $\operatorname{Tr}\sigma=1$, $\sigma^{\Gamma_2}\ge0$, with partial transpose on the second auxiliary coordinate. Consequently minimization of $H_0$ over PPT states has exactly the physical minimum at this fixed $v$.

Proof. Set $u=(1+x)/2$, $q=(1+y)/2$, $P=(u,1-u)$ and $Q=(q,1-q)$. Bilinear endpoint interpolation gives

$$
f_v(x,y)-d=\sum_{i,j}g_{ij}P_iQ_j-4L\sqrt{P_0P_1Q_0Q_1}.
$$

This is precisely the phase-minimized product expectation of $H_d$. Both off-diagonal pairs simultaneously attain their negative contributions on real nonnegative product spinors. Conversely all product phases have expectation at least this value. The physical attainability in Theorem 204.1 identifies its minimum with the physical one.

Basis products require $g_{ij}\ge0$. These conditions suffice on the boundary, where the interference vanishes. In the interior divide by $\sqrt{P_0P_1Q_0Q_1}$ and put

$$
R=\sqrt{\frac{P_0Q_0}{P_1Q_1}},\qquad
S=\sqrt{\frac{P_0Q_1}{P_1Q_0}}.
$$

The result is $g_{00}R+g_{11}/R+g_{01}S+g_{10}/S-4L$. Every $R,S>0$ is realized, since $P_0/P_1=RS$ and $Q_0/Q_1=R/S$. Each opposite pair has infimum twice its geometric mean. This remains true with a zero coefficient, by taking the corresponding ratio to zero or infinity. If the displayed criterion fails, finite positive ratios already make the expectation strictly negative; §204 lifts them to actual physical frames. This proves necessity and sufficiency for product positivity, including all degeneracies.

For the PPT certificate put $U=\sqrt{g_{00}g_{11}}$, $V=\sqrt{g_{01}g_{10}}$, $s=\min(U,2L)$ and $t=2L-s$. The criterion gives $0\le s\le U$, $0\le t\le V$. Let $M$ have diagonal $g$, off-diagonal entries $-s$ on $(00,11)$ and $-t$ on $(01,10)$, and no others. Its two $2\times2$ blocks are positive semidefinite by their diagonal and determinant tests, and

$$
H_d=\frac12(M+M^{\Gamma_2}).
$$

Thus $\operatorname{Tr}(H_d\sigma)\ge0$ for every PPT state. Every product projector is PPT, giving the converse. At the attained physical minimum $d_*$ this certificate gives $\operatorname{Tr}(H_0\sigma)\ge d_*$, and a minimizing product projector attains equality. No separability theorem or division by an endpoint gap is needed. $\square$

**Corollary 208.2 (symmetric interval test and sharp endpoint stability).** The whole separately assigned-spectrum family has $\Delta\ge d$ if and only if the four $g_{ij}(v)$ are nonnegative on $[0,1]$ and, with

$$
P(v)=g_{00}g_{11},\quad Q(v)=g_{01}g_{10},\quad
R(v)=4L(v)^2-P(v)-Q(v),
$$

one has $R(v)\le0$ or $R(v)^2\le4P(v)Q(v)$ at every $v$. The $g_{ij}$ have degree at most two, $P,Q,R$ at most four, and the final inequality at most eight. At a candidate endpoint with value $d$, minimality is equivalent to nonnegative other gaps and the product of the two adjacent gaps being at least $4L^2$. Strict failure of that adjacent-product test gives an arbitrarily nearby physical descent. If the adjacent gaps are nonnegative, their product strictly exceeds $4L^2$, and the opposite gap is positive, the endpoint is the unique minimizing coordinate pair.

Proof. The interval criterion is obtained by squaring $\sqrt P+\sqrt Q\ge2L$ only on the branch $R>0$; all signs are retained. At a candidate endpoint one opposite-product term is zero, yielding the adjacent-product test. With flip probabilities $\varepsilon a,\varepsilon b$, the first variation is

$$
\varepsilon\bigl(\eta_1a+\eta_2b-4L\sqrt{ab}\bigr)+O(\varepsilon^2),
$$

where $\eta_1,\eta_2$ are the adjacent gaps. If $\eta_1\eta_2<4L^2$, finite $a,b>0$ make this coefficient negative, also if one adjacent gap vanishes. If $\eta_1\eta_2>4L^2$, both adjacent gaps are positive and their weighted arithmetic-geometric mean strictly exceeds the interference whenever both flips are interior. Edge points are strictly higher except possibly the opposite corner; its assumed positive gap excludes that case. $\square$

## 209. Exact common-assigned-spectrum minimum at arbitrary two temperatures

Assign the same spectrum $(\lambda,\mu)$ to both parity blocks, with $\lambda\ge\mu\ge0$ and $\lambda+\mu=1/2$. Write

$$
d_s=\lambda^s-\mu^s,\quad s_s=\lambda^s+\mu^s,\quad
W_j=t_j^{p-1}+t_j,\quad S_\rho=-2(\lambda\log\lambda+\mu\log\mu).
$$

The common coefficient $\alpha$ still uses the larger of the two actual temperatures; no ordering of the warm and cold labels is imposed. Define

$$
\begin{aligned}
a_j&=\frac{\lambda-\mu}{2}\bigl[\gamma_j(t_j^p-1)-\alpha\beta_j\bigr]
-\frac{\gamma_j(t_j^{p-1}-t_j)}4(d_b s_r-s_b d_r),\\
k_j&=\frac{\gamma_j W_j d_r d_b}{4},\\
C_0&=\frac12\sum_{j=w,c}\gamma_j(1+t_j^p-W_j s_r s_b)
+\alpha\left[S_\rho-\sum_{j=w,c}\log(1+t_j^p)+\frac{\beta_w+\beta_c}{2}\right].
\end{aligned}
$$

This $C_0$ is the constant term at zero cold mixing, including the intrinsic entropy and actual product Gibbs reference. For $k,A\ge0$ put

$$
q(k,A)=\min_{0\le z\le1}(2kz^2-2Az)
=\begin{cases}
-A^2/(2k),&k>0,\ A\le2k,\\
2k-2A,&A\ge2k.
\end{cases}
$$

The second branch includes $k=0$.

**Theorem 209.1 (attained all-temperature two-branch formula).** For every real $p>1$, every finite $\beta_w,\beta_c\ge0$, and every common assigned spectrum above, the minimum of the original physical deficit over both complex parity eigenframes and every cold $U(2)$ is

$$
\boxed{\quad
\min\left\{
C_0-2k_c+q(k_w,|a_w|),\quad
C_0-2k_w+q(k_c,|a_c|)
\right\}.\quad}
$$

Both entries are physical attained values. The first is attained with the same real frame in both blocks followed by a cold Hadamard; the second with opposite diagonal block frames followed by a single cold rotation. Thus the theorem includes a choice between two actual physical families, rather than a lower-bound relaxation.

Proof. Let $w=1-2v$. Direct substitution in the signed traces of §204 gives

$$
\begin{gathered}
C=C_0-L,\quad L=k_c(1-w^2),\quad K=2(k_w-k_c)+L,\\
A=a_w+a_cw,\qquad B=a_w-a_cw.
\end{gathered}
$$

For completeness put $D=d_rd_b$, $H=s_rs_b$ and $T=d_bs_r-s_bd_r$. The identity $H+D=2(\lambda+\mu)=1$ follows by multiplying the two power sums. With phase-minimizing real corners, the directed traces $F_j=\operatorname{Tr}(\rho^bJ_j\rho^rJ_j^\ast)$ and $G_j=\operatorname{Tr}(\rho^rJ_j\rho^bJ_j^\ast)$ are

$$
\begin{aligned}
F_w&=H/2+T(x+y)/4-Dxy/2,\\
G_w&=H/2-T(x+y)/4-Dxy/2,\\
F_c&=H/2+Dv(1-v)+\tfrac D2[(1-v)^2+v^2]xy
+Tw(x-y)/4+Dv(1-v)\sqrt{1-x^2}\sqrt{1-y^2},\\
G_c&=F_c-Tw(x-y)/2.
\end{aligned}
$$

The occupations are $z_w=1/2+(\lambda-\mu)(x+y)/2$ and $z_c=1/2+(\lambda-\mu)w(x-y)/2$. These formulas follow by multiplying the two parity power blocks and retaining the relative minus sign in $J_c$. Positive real corners and

$$
O_v=\begin{pmatrix}\sqrt{1-v}&\sqrt v\\\sqrt v&-\sqrt{1-v}\end{pmatrix}
$$

realize the displayed phase minimum. Substitution in §203's energy and joint entropy gives exactly the stated coefficients and $C_0$.

Write $x=\cos(m+\delta)$, $y=\cos(m-\delta)$, where $0\le m\pm\delta\le\pi$. Introduce

$$
s=|\sin\delta|,\qquad z=|\cos m|,\qquad u=|w\sin m|.
$$

Their exact feasible region is

$$
0\le s\le1,\qquad z,u\ge0,\qquad z^2+s^2\le1,\qquad z^2+u^2\le1.
$$

The first quadratic constraint expresses $|\delta|\le\min(m,\pi-m)$; the second expresses $|w|\le1$. Conversely any such triple is realized by choosing the sign of $\cos m$, that of $\sin\delta$, and that of $w$. The signs minimizing the two linear terms can be chosen simultaneously. If $\sin m=0$, both $s$ and $u$ are zero. Since $\cos\delta=\sqrt{1-s^2}$, exact angular substitution reduces the minimum to that of

$$
C_0-2k_c+2k_wz^2+2k_cu^2-2(k_w-k_c)s^2
-2|a_w|z\sqrt{1-s^2}-2|a_c|us.
$$

On $s=0$, minimize $u$ at zero and then minimize over $z\in[0,1]$, giving the first entry. On $s=1$, necessarily $z=0$; minimizing over $u\in[0,1]$ gives the second entry.

If $\lambda>\mu$, then $k_w,k_c>0$. Consider a global minimizer with $0<s<1$ and both quadratic constraints strict. Minimization in $z,u\ge0$, also when a linear coefficient vanishes, gives

$$
z=\frac{|a_w|\sqrt{1-s^2}}{2k_w},\qquad
u=\frac{|a_c|s}{2k_c}.
$$

These choices remain feasible in a neighborhood of $s$. Their value is affine in $s^2$, with slope

$$
G=\frac{a_w^2}{2k_w}-\frac{a_c^2}{2k_c}-2(k_w-k_c).
$$

An interior minimum therefore has $G=0$. The strict inequality $z^2+s^2<1$ then implies $|a_w|/(2k_w)<1$, and the same value is attained at $s=u=0$, $z=|a_w|/(2k_w)$.

If $z^2+s^2=1$, at least one original coordinate $x,y$ is $\pm1$. At that fixed coordinate and the same $v$, the objective is affine in the other coordinate, so a joint endpoint has no larger value. If $z^2+u^2=1$ and $\sin m>0$, then $|w|=1$ and the objective is bilinear in $x,y$, again permitting a joint endpoint of no larger value. The case $\sin m=0$ already lies on $s=0$.

At joint endpoints $x=y$, the seed is a warm diagonal qubit tensored with $I_c/2$, so cold rotation leaves it invariant; this value occurs on $s=0$. Joint endpoints $x=-y$ have $m=\pi/2$, $|\delta|=\pi/2$, hence $s=1$, and their cold-rotated values occur on that face. Compactness and these exhaustive cases show that neither an interior point nor an active boundary can improve on the two face minima.

Explicitly the first face has $w=\delta=0$ and $x=y$ equal to $-a_w/(2k_w)$ clipped to $[-1,1]$. The second has $(x,y)=(-1,1)$ and $w=a_c/(2k_c)$ clipped to $[-1,1]$. These are the announced physical attainments. If $\lambda=\mu=1/4$, all $a_j,k_j$ vanish and the only density is $I/4$, with deficit $C_0$; the formula still holds. $\square$

For equal temperatures put $a_w=a_c=a$, $k_w=k_c=k$. The theorem specializes to the exact common-spectrum minimum

$$
\Delta_{\min}=\begin{cases}
C_0-2k-a^2/(2k),&k>0,\ |a|\le2k,\\
C_0-2|a|,&|a|\ge2k,
\end{cases}
$$

with the uniform-spectrum value $C_0$ when $k=a=0$. The two-temperature theorem removes any need to assume that the equal-frame Hadamard branch remains optimal when the temperatures split.

## 210. All-real Wu sign and an explicit unequal-spectrum neighborhood

**Theorem 210.1 (original sign on every common assigned spectrum).** Under Theorem 209.1's assumptions, $\Delta(\rho)\ge0$ throughout the declared physical family, for every real $p>1$ and arbitrary finite nonnegative two temperatures, including rank loss and the tracial endpoints.

Proof. For a one-mode density $\tau$ define $\delta_j(\tau)=E_j^{(1)}(\tau)-\alpha D_{\rm rel}(\tau\Vert d_j)$, using the same signed-trace normalization. On the first attaining face, the density after the cold Hadamard is

$$
\rho_H=\frac{\sigma\otimes|0\rangle\langle0|+Z\sigma Z\otimes|1\rangle\langle1|}{2},\qquad
\sigma=\frac I2+(\lambda-\mu)\bigl(xZ+\sqrt{1-x^2}X\bigr).
$$

The eigenvalues of $\sigma$ are $(2\lambda,2\mu)$. Warm directed traces average the one-mode traces of $\sigma$ and $Z\sigma Z$, which agree since $ZeZ=-e$. For the signed cold jump $Z\otimes e$ the two directed traces equal $1/2$: for example

$$
\frac12\operatorname{Tr}\bigl(\sigma^b Z(Z\sigma Z)^rZ\bigr)
=\frac12\operatorname{Tr}\sigma=\frac12.
$$

Its occupation is $1/2$, so its energy is $E_c^{(1)}(I/2)$. The actual entropy is

$$
D_{\rm rel}(\rho_H\Vert d_w\otimes d_c)
=D_{\rm rel}(\sigma\Vert d_w)+D_{\rm rel}(I/2\Vert d_c),
$$

because $Z$ commutes with $d_w$ and $S(\rho_H)=S(\sigma)+\log2$. Hence the first branch value is $\delta_w(\sigma)+\delta_c(I/2)$.

On the second face the rotated density is $I_w/2\otimes\tau$, with eigenvalues $(2\lambda,2\mu)$ on $\tau$. The signed cold traces reduce to its one-mode traces because the warm factor is uniform; the warm energy is $E_w^{(1)}(I/2)$. Entropy splits against the actual product Gibbs state, so this branch value is $\delta_w(I/2)+\delta_c(\tau)$.

Wu v1 [Theorem 3.1, (3.4)](https://arxiv.org/html/2610.33686v1#S3.Thmtheorem1), with $h=\beta_j/2$, proves the one-mode inequality with coefficient $A_p(\beta_j)$. This theorem is the one-mode input; the general signed inequality [(3.54)](https://arxiv.org/html/2610.33686v1#S3.E54) is not assumed. To compare the coefficients, for $\beta>0$ put $B=\beta/2$. Equation (3.55) is equivalently

$$
A_p(\beta)=\frac{pp'}{\beta[\coth(rB)+\coth(bB)]}.
$$

For each $c>0$, the derivative of $\beta\coth(c\beta)$ has the sign of $\sinh(2c\beta)/2-c\beta$, which is positive for $\beta>0$. Thus $A_p$ decreases, with continuous value $1/2$ at zero, and $\alpha\le A_p(\beta_j)$. Relative entropy is nonnegative, so the one-mode theorem gives $\delta_j(\tau)\ge0$. Both attained branches are therefore nonnegative, and Theorem 209.1 proves the claimed sign for the entire family. Continuity includes $\mu=0$ and zero temperatures. $\square$

**Theorem 210.2 (explicit uniform margin and unequal-spectrum extension).** Fix $p>1$ and strictly positive finite $\beta_w,\beta_c$. Set $B_j=\beta_j/2$ and

$$
m_j=A_p(\beta_j)\bigl[B_j\tanh B_j-\log\cosh B_j\bigr],\qquad
m=\min(m_w,m_c)>0.
$$

Every common-spectrum family in Theorem 209.1 has $\Delta\ge m$, uniformly over its spectrum and physical frames. More generally, assign sorted spectra $(\lambda_e,\mu_e)$ and $(\lambda_o,\mu_o)$ to the two blocks, with all four eigenvalues nonnegative and summing to one. Put

$$
\begin{aligned}
\varepsilon&=|\lambda_e-\lambda_o|+|\mu_e-\mu_o|\le1,\\
R_p(\varepsilon)&=4^{1-r}\varepsilon^r+4^{1-b}\varepsilon^b,\\
\mathcal E(\varepsilon)&=\frac\varepsilon2\sum_{j=w,c}\gamma_j(t_j^p-1)
+R_p(\varepsilon)\sum_{j=w,c}\gamma_j(t_j^{p-1}+t_j)\\
&\hspace{1em}+\alpha\left[h_2(\varepsilon/2)+\frac\varepsilon2(\log3+\beta_w+\beta_c)\right],\\
h_2(q)&=-q\log q-(1-q)\log(1-q).
\end{aligned}
$$

Then every physical frame and cold rotation of these separately assigned spectra satisfies

$$
\boxed{\qquad\Delta(\rho)\ge m-\mathcal E(\varepsilon).\qquad}
$$

In particular $\mathcal E(\varepsilon)\le m$ is an explicit sufficient neighborhood for the original sign. Strict inequality defines a neighborhood containing the whole common-spectrum locus, with no lower bound on retained eigenvalues.

Proof. For the uniform one-mode qubit,

$$
D_{\rm rel}(I/2\Vert d_j)=\log\cosh B_j,\qquad
E_j^{(1)}(I/2)=\frac{\gamma_j}2(t_j-1)(t_j^{p-1}-1)
=A_p(\beta_j)B_j\tanh B_j.
$$

Since $\alpha\le A_p(\beta_j)$, its deficit is at least $m_j$. The bracket defining $m_j$ vanishes at $B_j=0$ and has derivative $B_j\operatorname{sech}^2B_j>0$. Each minimizing branch in Theorem 210.1 contains one uniform qubit and another nonnegative one-mode deficit. This proves the uniform common-spectrum margin $m$.

Average the sorted block eigenvalues coordinatewise and keep the two eigenframes and the final cold unitary. The resulting density $\bar\rho$ has a common spectrum in both blocks, shares an eigenbasis with $\rho$, and satisfies $\|\rho-\bar\rho\|_1=\varepsilon$. For $0<s<1$, the scalar inequality $|a^s-b^s|\le|a-b|^s$ and concavity give

$$
\|\rho^s-\bar\rho^s\|_1\le4^{1-s}\varepsilon^s.
$$

Inserting one intermediate product in each directed trace, and using $\|J_j\|=1$ and $\|\rho^s\|,\|\bar\rho^s\|\le1$, bounds its change by $R_p(\varepsilon)$. Since $\rho-\bar\rho$ has trace zero, each projection occupation changes by at most $\varepsilon/2$. These estimates bound the energy change by the first two terms of $\mathcal E$.

The logarithm of the product Gibbs reference has spectral spread $\beta_w+\beta_c$, so its trace pairing changes by at most $\varepsilon(\beta_w+\beta_c)/2$. For the common-basis eigenvalue distributions, total variation is $q=\varepsilon/2$. Couple them maximally, with disagreement probability $q$. Conditional on agreement one variable determines the other; conditional on disagreement there are at most three alternatives. Each conditional entropy is therefore at most $h_2(q)+q\log3$, bounding the entropy difference in either direction. This proves the last term of $\mathcal E$ and hence the displayed bound. Finally $\mathcal E(0)=0$ and continuity give the asserted neighborhood, including near rank loss. $\square$

## 211. An exact strict switch between the two physical branches

**Proposition 211.1 (split-temperature branch switch).** For $p=3$, common assigned spectra $(8/18,1/18)$, $t_w=5/4$ and $t_c=25/16$, the second branch of Theorem 209.1 is strictly smaller than the equal-frame cold-Hadamard branch. The latter loses by exactly

$$
\frac{17548955556191}{242617977987840}>0.
$$

Proof. Both temperatures are strictly positive and $\beta_w=\beta_c/2$. Using the single common coefficient $\alpha=A_3(\beta_c)$ in the definitions of §209 gives

$$
(a_w,k_w)=\left(\frac{2663}{40992},\frac5{56}\right),\qquad
(a_c,k_c)=\left(\frac{128625}{1202981},\frac{75}{962}\right).
$$

Both $0<a_j<2k_j$, so the second branch minus the first is exactly

$$
G=\frac{a_w^2}{2k_w}-\frac{a_c^2}{2k_c}-2(k_w-k_c)
=-\frac{17548955556191}{242617977987840}.
$$

The first attains $C_0-2k_c-a_w^2/(2k_w)$ at $x=y=-a_w/(2k_w)$ and $v=1/2$. The second attains $C_0-2k_w-a_c^2/(2k_c)$ at $(x,y)=(-1,1)$ and $v=(1-a_c/(2k_c))/2$. These are both physical, proving the strict global branch switch.

The same quantity also controls local departure from the first branch. With $x=\cos(m+\delta)$, $y=\cos(m-\delta)$, exact square completion gives

$$
\begin{aligned}
f={}&C_0-2k_c-\frac{a_w^2}{2k_w}+G\sin^2\delta\\
&+2k_w\left(\cos m+\frac{a_w\cos\delta}{2k_w}\right)^2
+2k_c\left(w\sin m-\frac{a_c\sin\delta}{2k_c}\right)^2.
\end{aligned}
$$

For sufficiently small nonzero $\delta$, choose $\cos m=-a_w\cos\delta/(2k_w)$ and $w=a_c\sin\delta/(2k_c\sin m)$. The strict bound $a_w<2k_w$ makes these coordinates feasible with $|w|<1$ and $0<m\pm\delta<\pi$. Both squares vanish and $G\sin^2\delta<0$. Thus the switch also explains the physical local descent from the symmetric candidate. Theorem 210.1 still makes the new minimum nonnegative; a loss of that candidate's optimality is not a negative Wu deficit. $\square$

## 212. Exact spectral separation, including Wu's original zero margin

The auxiliary coordinate operator is

$$
H_v=C(v)I+A(v)Z\otimes I+B(v)I\otimes Z+K(v)Z\otimes Z-L(v)X\otimes X.
$$

Its product and PPT minima equal the physical minimum at fixed $v$ by Theorem 208.1. Its unrestricted eigenvectors belong to auxiliary coordinates for the two parity eigenframes; an entangled auxiliary vector need not represent any allowed physical frame.

**Theorem 212.1 (equal-temperature relaxation is strictly weaker).** For every nonconstant common assigned spectrum, every real $p>1$ and every finite equal temperature, the minimum over unrestricted auxiliary vectors and all $v$ is strictly below the physical minimum. Write $a_w=a_c=a$, $k_w=k_c=k>0$ and $h=|a|/k$. If $0\le h\le1$, the exact unrestricted minimum is $C_0-3k$ and the exact physical-minus-spectral gap is $k-a^2/(2k)>0$.

Proof. Put $u=w^2$. The smaller eigenvalues of the even and odd auxiliary blocks are respectively

$$
\begin{aligned}
e_e(u)&=C_0-\sqrt{4a^2+k^2(1-u)^2},\\
e_o(u)&=C_0-2k(1-u)-\sqrt{4a^2u+k^2(1-u)^2}.
\end{aligned}
$$

These follow directly from the blocks with diagonal pairs $(C_0+2a,C_0-2a)$ and $(C_0-2k(1-u)+2aw,C_0-2k(1-u)-2aw)$, both having off-diagonal $-k(1-u)$. For $|a|\le k$,

$$
e_e\ge C_0-\sqrt5\,k>C_0-3k,\qquad
k^2(1+u)^2-[4a^2u+k^2(1-u)^2]=4u(k^2-a^2)\ge0.
$$

Hence $e_o\ge C_0-3k+ku\ge C_0-3k$. At $u=0$ the odd Bell vector $(|01\rangle+|10\rangle)/\sqrt2$ attains equality. The physical minimum from Theorem 209.1 is $C_0-2k-a^2/(2k)$, proving the exact gap in this range.

For arbitrary $h$, compare gains below $C_0$, divided by $k$. The physical gain is $2+h^2/2$ for $h\le2$, and $2h$ for $h\ge2$. At $w=0$, the odd Bell gain is $3$ and the even gain is $\sqrt{4h^2+1}$. The former is strictly larger for $h<\sqrt2$. For $\sqrt2<h\le2$, the latter is larger because

$$
4h^2+1-(2+h^2/2)^2=\frac{(h^2-2)(6-h^2)}4>0.
$$

For $h\ge2$, $\sqrt{4h^2+1}>2h$. At $h=\sqrt2$, take $w^2=1/4$; the odd gain is $3/2+\sqrt{41}/4>3$, again strictly larger than the physical gain. These witnesses exhaust all $h\ge0$. $\square$

**Proposition 212.2 (faithful cubic exact endpoints and zero-margin separation).** Take $p=3$ and the common assigned spectrum $(8/18,1/18)$. At $t_w=t_c=3/2$, fixed $v=1/2$, the exact physical-minus-spectral gap is $2449/144400$. At $t_w=t_c=4/3$, allowing every $v$, it is $354511/6976424$. At $t_w=t_c=5/4$, the actual physical minimum over every $v$ is strictly positive and the unrestricted auxiliary minimum is strictly negative at the same original margin zero:

$$
\frac{37}{1000}<\Delta_{\min}<\frac{39}{1000},\qquad
-\frac{29}{1000}<\min_{v}\lambda_{\min}(H_v)<-\frac{28}{1000}.
$$

Proof. Here $d_r d_b=1/6$, $d_bs_r-s_bd_r=2/9$ and $s_rs_b=5/6$. For a common $t$ put $\beta=3\log t$ and

$$
\begin{aligned}
\gamma&=\frac9{4(1+t^3)},\qquad q_t:=\alpha\beta=\frac94\frac{(t-1)(t^2-1)}{t^3-1},\\
a&=\frac7{36}[\gamma(t^3-1)-q_t]-\frac{\gamma(t^2-t)}{18},\qquad
k=\frac{\gamma(t^2+t)}{24},\\
S&=2\left[\frac49\log\frac94+\frac1{18}\log18\right],\qquad
\Omega=\alpha[S-2\log(1+t^3)+2\beta].
\end{aligned}
$$

Subtracting only the common offset $\Omega$ leaves the exact physical endpoint table at $t=3/2$, $v=1/2$:

$$
\begin{array}{c|rrrr}
(x,y)&(-1,-1)&(-1,1)&(1,-1)&(1,1)\\\hline
D_{x,y}-\Omega&-201/1330&-117/1064&-117/1064&24/95
\end{array}
$$

Walsh inversion gives $A=B=a=537/5320$, $K=L=k=9/112$ and $C=C_0-k$. The physical minimum is $C-k-a^2/(2k)$ at $x=y=-179/285$. The auxiliary eigenvalues at this $v$ are $C$, $C-2k$ and $C+k\pm\sqrt{4a^2+k^2}$. Since $a^2<2k^2$, the smallest is $C-2k$ on the odd Bell vector. Subtraction gives $k-a^2/(2k)=2449/144400$. Theorem 209.1 also proves that this physical minimum is the minimum over all cold magnitudes; the spectral minimum quoted here is at fixed $v=1/2$.

At the physical minimum $d_*=C-k-a^2/(2k)$ the four gaps are nonnegative and

$$
\sqrt{g_{00}g_{11}}=2k-\frac{a^2}{2k},\qquad
\sqrt{g_{01}g_{10}}=\frac{a^2}{2k}.
$$

They sum to $2k$, giving the saturated explicit PPT certificate of Theorem 208.1, while the Bell expectation of $H_{d_*}$ is $-2449/144400$.

At $t=4/3$, direct substitution gives $a=1059/13468$, $k=9/104$, $0<a<k$ and $x=y=-353/777$. Theorem 212.1 now applies to the global spectral minimum and gives $k-a^2/(2k)=354511/6976424$.

Finally at $t=5/4$ one has $a=325/5124$, $k=5/56$, $0<a<k$. Exact endpoint evaluation at $v=0$ gives

$$
V_0:=C_0-\Omega=\frac{3(t^3+t^2-11t+12)}{8(t^2-t+1)(t^2+t+1)},\qquad
C_0=V_0+q_t\left[2+\frac{S-2\log(1+t^3)}{3\log t}\right].
$$

Thus the actual physical and spectral minima are $C_0-2k-a^2/(2k)$ and $C_0-3k$. To enclose them using rational arithmetic only, for each positive logarithm $\log z$ above set $h=(z-1)/(z+1)\in[0,1)$ and use

$$
2\sum_{j=0}^{59}\frac{h^{2j+1}}{2j+1}
\ \le\ \log z\ \le\
2\sum_{j=0}^{59}\frac{h^{2j+1}}{2j+1}
+\frac{2h^{121}}{121(1-h^2)}.
$$

The upper remainder follows by bounding every denominator in the remaining positive series by $121$ and summing a geometric series. The [author replay](../../wu-parity-block-positive-20261205/author/replay.py) and [editorial replay](../../wu-parity-block-positive-20261205/editor/replay.py) substitute these bounds for $z=t,9/4,18,1+t^3$, retain both bounds of the positive denominator $3\log t$, and check the stated strict rational enclosures. The coefficient formulas and the continuum minimum proofs establish coverage of every cold magnitude; these finite exact substitutions only establish the displayed arithmetic. This is a separation at the actual zero margin of Wu (3.54), with its Gibbs and entropy offset restored. $\square$

## 213. Sources, proof provenance and physical boundary

Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1), retains authorship of the original signed problem (3.54), its coefficient (3.55), and the one-mode Theorem 3.1 used here with $h=\beta/2$. The density-coordinate normalization and signed CAR representation are §196 and [Theory #463](https://github.com/the-omega-institute/trureturing-source-theories/pull/463), §§203–205, at the pin in §208. The prior `wu-parity-rotation-20261205` author retains attribution for that physical reduction; III §§81–82 retain their earlier arbitrary-seed one-site sphere reduction. The present supplied `wu-parity-block-positive-20261205` [author proof](../../wu-parity-block-positive-20261205/author/proof.txt) supplies the four-gap certificate, common-spectrum deductions and cubic separation. Its [unequal-temperature continuation](../../wu-parity-block-positive-20261205/author/unequal-temperature-minimum.txt) supplies the main two-branch formula, sign transfer, strict switch and explicit unequal-spectrum neighborhood, extending its earlier equal-temperature result. These deductions are `repo-derived` ordinary mathematics, with no exhaustive literature-priority claim.

The partial transpose convention is the standard one of [Peres](https://arxiv.org/abs/quant-ph/9604005) and [Horodecki–Horodecki–Horodecki](https://arxiv.org/abs/quant-ph/9605038). The special matrix certificate in Theorem 208.1 is proved explicitly here. The supplied [oracle advisory](../../wu-parity-block-positive-20261205/advisory/oracle-audit.txt) establishes the abstract geometric-mean test but leaves the proposed physical linear coefficients conditional. Its source-citation objection is not adopted: the pinned Wu v1 contains the cited Theorem 3.1 and (3.54)–(3.55), with precisely the coefficient displayed above.

The earlier native independent review `wu-parity-ppt-global-audit-01a1da1d-20261205`, attempt 1, records `APPROVE` for the physically normalized cubic proof with common assigned spectrum $(8/18,1/18)$. Its [review](../../wu-parity-block-positive-20261205/cubic-audit/independent-review.txt) and independently written [checker](../../wu-parity-block-positive-20261205/cubic-audit/independent-check.py) derive the signed CAR traces for all cold magnitudes, the physical square identity, the fixed-$v$ $t=3/2$ comparison and the all-$v$ $t=4/3$ comparison; at those two temperatures the checker also constructs all 16 source Wick-word degrees and evaluates the source Dirichlet form directly. That approval is cited only for this cubic physically normalized scope. The publishing editor independently checked the two-temperature argument's feasible region, exhaustive minimum cases, branch realizations, coefficient comparison and perturbation estimate. The standalone [editorial replay and output](../../wu-parity-block-positive-20261205/editor/replay-output.txt) additionally check the general common-spectrum trace coefficients symbolically, the affine interior identity, strict rational branch switch, cubic endpoints, saturated PPT certificate and original-zero-margin logarithm bounds, without importing author helpers.

The native independent review `wu-common-split-minimum-audit-01a1da1d-20261205`, attempt 1, returned `APPROVE` with carrier exit 0. Its [ordinary verification](../../wu-parity-block-positive-20261205/split-audit/fidelity-unequal-audit.txt) checks the signed traces, physical feasible region, all active-boundary cases, monotone coefficient comparison, and both physical attainments. The [independent replay](../../wu-parity-block-positive-20261205/split-audit/fidelity-unequal-replay.py) verifies the symbolic identities, the rational switch, and a genuinely complex input with physical corner phases.

The new substantive proof targets for [Requests #1256, comment 7436915584](https://github.com/the-omega-institute/trureturing-requests/issues/1256#issuecomment-7436915584) are Theorem 208.1, Corollary 208.2, Theorems 209.1, 210.1, 210.2 and 212.1, and Propositions 211.1 and 212.2. The original sign is proved here for all common assigned spectra at all finite nonnegative two temperatures and real $p>1$, and for separately assigned spectra satisfying Theorem 210.2's explicit bound at strictly positive temperatures. Arbitrary separately assigned spectra outside that neighborhood, independently rotated warm frames, generic $U(4)$ eigenframes, the universal two-mode and higher-mode/all-sign inequality (3.54), and Conjecture 3.14 remain open on this line. No Lean/kernel verification, frozen membership or official Wu acceptance is claimed.

## 追加锚（本行以下为增补区）

## 214. Crossed rank two: pinned family and actual endpoint deficits

This append continues [Theory #463](https://github.com/the-omega-institute/trureturing-source-theories/pull/463), §§203–207, at source revision `36b6d7d4169f01483e1db267221c04631df4d306`, and [Theory #464](https://github.com/the-omega-institute/trureturing-source-theories/pull/464), §§208–213, at release `45d1468f4aeb1ae131b21011f2fe0ca6d4030d6b`. It extends the sign to crossed rank-two spectra in two temperature sectors and bounds the remaining temperature domain for each fixed exponent. It leaves all predecessor bytes and claims intact. The earlier small-spectator sector, previously recorded only in Requests, is proved in Theorem 216.1. The new main statements are Lemmas 215.1–215.2, Theorem 216.2 and Theorem 218.1.

Use Jinsong Wu, [arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1), Theorem 3.1 and [(3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54), with exactly the density normalization of §203. Put

$$
\begin{gathered}
p>1,\quad p'=p/(p-1),\quad r=1/p,\quad b=1-r,\quad P=pp'=1/(rb)\ge4,\\
0\le\beta_w,\beta_c<\infty,\quad X_j=e^{\beta_j},\quad t_j=e^{\beta_j/p},\quad
\gamma_j=\frac{P}{2(1+X_j)},\quad T_j=t_j^{p-1}+t_j,\quad U_j=\gamma_jT_j,\\
d_j=\frac{\operatorname{diag}(1,X_j)}{1+X_j},\qquad
\alpha_j=A_p(\beta_j),\quad \alpha=\min(\alpha_w,\alpha_c),\\
A_p(\beta)=\frac{P}{\beta[\coth(r\beta/2)+\coth(b\beta/2)]}\quad(\beta>0),\qquad A_p(0)=\frac12.
\end{gathered}
$$

The labels $w,c$ mean spectator and subsequently rotated mode; both are actual finite inverse temperatures. The signed jumps in warm-first order $00,01,10,11$ are $J_w=e\otimes I=E_{02}+E_{13}$ and $J_c=Z\otimes e=E_{01}-E_{23}$, with $e=|0\rangle\langle1|$ and $Z=\operatorname{diag}(1,-1)$. For a normalized density $\rho$, actual empty occupation $z_j$, ordinary traces, and natural logarithms, retain

$$
\begin{aligned}
E_j(\rho)&=\gamma_j\left[1+(X_j-1)z_j-t_j^{p-1}\operatorname{Tr}(\rho^bJ_j\rho^rJ_j^\ast)-t_j\operatorname{Tr}(\rho^rJ_j\rho^bJ_j^\ast)\right],\\
\Delta(\rho)&=E_w(\rho)+E_c(\rho)-\alpha D_{\rm rel}(\rho\Vert d_w\otimes d_c).
\end{aligned}
$$

Assign spectrum $(\lambda,0)$ to the even block $(00,11)$ and $(1-\lambda,0)$ to the odd block $(01,10)$, for every $\lambda\in[0,1]$. Allow every complex eigenframe within each block and every subsequent physical $I\otimes O$, $O\in U(2)$. This is the entire family used below. Write $P_i=|i\rangle\langle i|$, $\tau=\operatorname{diag}(\lambda,1-\lambda)$, $\sigma=O\tau O^\ast$, $Q_i=OP_iO^\ast$, and $v=|O_{01}|^2$. The four actual frame endpoints, in order $(++),(--),(+-),(-+)$, are

$$
P_0\otimes\sigma,\quad P_1\otimes(I-\sigma),\quad
\tau\otimes Q_0,\quad (I-\tau)\otimes Q_1.
$$

For a qubit state $a$, let $\delta_{j,\alpha}(a)=E_j^{(1)}(a)-\alpha D_{\rm rel}(a\Vert d_j)$ use the same energy formula with jump $e$. Wu's one-mode Theorem 3.1 and $\alpha\le\alpha_j$ give $\delta_{j,\alpha}\ge0$. Each displayed warm factor commutes with $Z$. Thus the cold directed trace factors with $\operatorname{Tr}(a^bZa^rZ)=\operatorname{Tr}a=1$; the warm trace factors with the unit trace of the cold factor. Joint relative entropy is additive on these products. Consequently the physical corner gaps are exactly

$$
\begin{aligned}
g_{++}&=\delta_w(P_0)+\delta_c(\sigma),&
g_{--}&=\delta_w(P_1)+\delta_c(I-\sigma),\\
g_{+-}&=\delta_w(\tau)+\delta_c(Q_0),&
g_{-+}&=\delta_w(I-\tau)+\delta_c(Q_1),
\end{aligned}
$$

where $\delta_j=\delta_{j,\alpha}$. In particular all four are nonnegative, including at $\lambda=0,1$. Set

$$
M=\lambda^r(1-\lambda)^b+\lambda^b(1-\lambda)^r\le1.
$$

The actual interference in Theorem 204.1 satisfies $2L(v)=U_cMv(1-v)$. The exact, physically attained four-gap criterion of Theorem 208.1 says that the entire frame family has $\Delta\ge0$ if and only if

$$
\mathcal G(v):=\sqrt{g_{++}g_{--}}+\sqrt{g_{+-}g_{-+}}\ \ge\ U_cMv(1-v)
\qquad(0\le v\le1).
$$

This uses actual corners and the full joint Gibbs entropy. The auxiliary product/PPT criterion supplies an exact test, with no enlarged physical rotation domain. Rank loss uses $0^a=0$ for $a>0$ and $0\log0=0$. Positive homogeneous input mass multiplies $\Delta$ by that mass.

## 215. Exact complementary pure shortfall and a sharp Gibbs-entropy floor

For one mode suppress its subscript. The identities

$$
\alpha_*\beta=\frac{P(X+1-T)}{2(X-1)},\qquad
\frac P4-\frac U2=\alpha_*\frac\beta2\tanh(\beta/2),\qquad \alpha_*=A_p(\beta)
$$

follow directly from (3.55), with continuous limits at zero. The function $A_p$ is nonincreasing: for $c>0$, the derivative of $\beta\coth(c\beta)$ has the sign of $\sinh(c\beta)\cosh(c\beta)-c\beta\ge0$. Hence $0<\alpha_*\le1/2$. Also $T\le X+1$, since $(e^{r\beta}-1)(e^{b\beta}-1)\ge0$, and $T\ge2\sqrt X$ by AM–GM.

**Lemma 215.1 (exact nonnegative complementary pure shortfall).** Fix any real $p>1$, finite $\beta\ge0$, and $0\le\alpha\le\alpha_*$. A pure state of empty occupation $z$ has deficit

$$
q(z)=D_1+Hz-Uz(1-z),\quad
D_1=\gamma-\alpha\log(1+X^{-1}),\quad
D_0=\gamma X-\alpha\log(1+X),\quad H=D_0-D_1.
$$

Its complementary pair has the exact nonnegative maximal shortfall

$$
\begin{aligned}
\max\left(0,\max_{0\le z\le1}\{Uz(1-z)-\sqrt{q(z)q(1-z)}\}\right)
&=B_\alpha:=\max\{0,U/4-q(1/2)\}\\
&=\max\left\{0,\alpha_*S(d)-(\alpha_*-\alpha)\log(2\cosh(\beta/2))\right\}.
\end{aligned}
$$

In particular $B_{\alpha_*}=\alpha_*S(d)$.

Proof. For a rank-one projection both directed traces equal $z(1-z)$, and its relative entropy is $\log(1+X)-\beta(1-z)$. This gives $q$. All its values are nonnegative by the one-mode theorem. Put $h_0=z(1-z)\in[0,1/4]$. Exact multiplication gives

$$
q(z)q(1-z)=D_0D_1+[H^2-U(D_0+D_1)]h_0+U^2h_0^2.
$$

Write $B=B_\alpha$. If $B\ge U/4$, or if $h_0\le B/U$, then $Uh_0-\sqrt{q(z)q(1-z)}\le B$ immediately. Otherwise subtract $(Uh_0-B)^2$ from the displayed product. The difference is affine in $h_0$; at $h_0=B/U$ it is the nonnegative product, and at $h_0=1/4$ it is $q(1/2)^2-(U/4-B)^2\ge0$ by the definition of $B$. It is therefore nonnegative between them, and squaring is reversible since $Uh_0-B\ge0$. This proves the upper bound. When $B>0$, $z=1/2$ attains it; when $B=0$, the external maximum with zero is necessary and gives the stated exact quantity.

The midpoint is $q(1/2)=P/4-U/4-\alpha\log(2\cosh(\beta/2))$. Using the identities preceding the lemma and

$$
S(d)=\log(2\cosh(\beta/2))-(\beta/2)\tanh(\beta/2)
$$

gives the second formula. All quantities extend continuously to $\beta=0$. $\square$

**Lemma 215.2 (pure occupation geometric mean dominates sharp Gibbs entropy).** At the mode's own coefficient $\alpha_*=A_p(\beta)$, the two occupation projections have deficits $D_0,D_1$ satisfying

$$
\sqrt{D_0D_1}\ge\alpha_*S(d)
\qquad(p>1,\ 0\le\beta<\infty).
$$

The inequality is strict for $\beta>0$. At any smaller coefficient each occupation deficit increases, so the same lower bound remains valid.

Proof. For $\beta>0$ put $y=\sqrt X>1$, $z=(y-1)/(y+1)$ and $u=\alpha_*\log(1+X^{-1})/\gamma$. Direct substitution of $\alpha_*\beta$ gives

$$
\frac{D_1}{\gamma}=1-u,\qquad
\frac{D_0-D_1}{\gamma}=\frac{(X+1)T-4X}{X-1}\ge2yz,
\qquad
\frac{\alpha_*S(d)}\gamma=\frac{X+1-T}{X-1}+u\le z+u.
$$

Both comparisons use $T\ge2y$. Since $\alpha_*\le1/2$, $P\ge4$ and $\log(1+s)\le s$,

$$
0\le u\le u_*:=\frac{1+y^{-2}}4\le\frac12.
$$

The difference $F(u)=(1-u)(1-u+2yz)-(z+u)^2$ has derivative $-2y<0$, and exact factorization gives

$$
F(u_*)=\frac{(y-1)(3y+1)(y^2+1)}{2y(y+1)^2}>0.
$$

Thus $D_0D_1/\gamma^2\ge(1-u)(1-u+2yz)>(z+u)^2$, proving the strict claim. Continuity proves the tracial boundary. Decreasing the coefficient adds the nonnegative relative entropy times $\alpha_*-\alpha$ to each deficit. $\square$

## 216. The enlarged small-spectator sector and the whole ordered sector

**Theorem 216.1 (crossed rank-two sign for $\beta_w\le\log7$).** For every real $p>1$, every $0\le\beta_w\le\log7$, every finite $\beta_c\ge0$ and every $\lambda\in[0,1]$, the entire physical crossed family of §214 has $\Delta\ge0$.

Proof. Put $X=e^{\beta_w}\in[1,7]$. Since $\alpha\le1/2$ and $P\ge4$, the actual spectator occupation deficits obey

$$
\frac{\delta_w(P_0)}P\ge f_0(X):=\frac{X}{2(1+X)}-\frac{\log(1+X)}8,\qquad
\frac{\delta_w(P_1)}P\ge f_1(X):=\frac1{2(1+X)}-\frac{\log(1+X^{-1})}8.
$$

The derivatives are $f_0'=(3-X)/[8(1+X)^2]$ and $f_1'=(1-3X)/[8X(1+X)^2]<0$. On $[1,2]$ the endpoint bounds are $f_0>13/80$ and $f_1>5/48$, using $\log2<7/10$ and $\log(3/2)<1/2$. On $[2,3]$ they are $f_0>37/192$ and $f_1>1/12$, using $\log3<9/8$ and $\log(4/3)<1/3$. The exponential series through degrees three and four gives the respective bounds on $\log2$ and $\log3$. The other bounds use $\log(1+s)<s$. Both products $65/3840$ and $37/2304$ exceed $1/64$.

On $[3,7]$ both functions are decreasing. At $X=7$, the bounds $\log8<21/10$ and $\log(8/7)<1/7$ give $f_0>7/40$ and $f_1>5/112$. Their product equals $1/128$. Thus throughout $[1,7]$,

$$
G_w:=\sqrt{\delta_w(P_0)\delta_w(P_1)}>
P/\sqrt{128}\ge1/\sqrt8>\log2/2.
$$

The last strict inequality follows from $1/8>49/400$ and $\log2<7/10$. Lemma 215.1 gives the cold shortfall $B_{c,\alpha}=[\alpha\log2-\delta_c(I/2)]_+\le\log2/2$, using the one-mode sign. The four actual corners are nonnegative by §214. Their two geometric means together are at least $G_w+\sqrt{\delta_c(Q_0)\delta_c(Q_1)}$, hence at least $U_cv(1-v)\ge U_cMv(1-v)$. Theorem 208.1 proves the sign throughout the declared interval. $\square$

**Theorem 216.2 (crossed rank-two sign for the full order $\beta_w\le\beta_c$).** For every real $p>1$, every $0\le\beta_w\le\beta_c<\infty$ and every $\lambda\in[0,1]$, the entire physical crossed family of §214 has $\Delta\ge0$.

Proof. The elementary inequality

$$
\sqrt{(a+c)(b+d)}\ge\sqrt{ab}+\sqrt{cd}\qquad(a,b,c,d\ge0)
$$

follows on squaring from $(\sqrt{ad}-\sqrt{bc})^2\ge0$. Apply it to the actual corners and discard only nonnegative terms. With $G_w=\sqrt{\delta_w(P_0)\delta_w(P_1)}$ this gives

$$
\mathcal G(v)\ge G_w+\sqrt{\delta_c(Q_0)\delta_c(Q_1)}.
$$

Now $\alpha=\alpha_c\le\alpha_w$. Lemma 215.2 gives $G_w\ge\alpha_wS(d_w)\ge\alpha_cS(d_c)$. The second comparison holds because both $A_p(\beta)$ and $S(d_\beta)$ are nonnegative and nonincreasing; the entropy derivative is $-\beta e^\beta/(1+e^\beta)^2$. The cold pure empty occupations are $v,1-v$, in either order. Lemma 215.1 therefore gives

$$
\sqrt{\delta_c(Q_0)\delta_c(Q_1)}\ge U_cv(1-v)-\alpha_cS(d_c).
$$

Consequently $\mathcal G(v)\ge U_cv(1-v)\ge U_cMv(1-v)$. Apply Theorem 208.1. No spectral-gap division or independent optimization of complementary states was used. $\square$

The same proof gives the useful sufficient condition $G_w\ge B_{c,\alpha}$ at arbitrary temperature order, with $B_{c,\alpha}$ the exact shortfall in Lemma 215.1. The high-spectator proof below also retains the mixed-state terms when that simpler condition is insufficient.

## 217. Two scalar inequalities and the tracial rotated-mode prototype

Put $h=2\lambda-1$, $S_\lambda=-\lambda\log\lambda-(1-\lambda)\log(1-\lambda)$ and $\ell=\log2$. Use $D=\lambda^b(1-\lambda)^r-\lambda^r(1-\lambda)^b$ and $e(h)=\ell-S_\lambda$.

**Lemma 217.1 (overlap and entropy bounds).** For every real $p>1$ and every $h\in[-1,1]$,

$$
1-M\ge2rbh^2=2h^2/P,\qquad e(h)\le\ell h^2,\qquad |D|\le|h|.
$$

Proof. In the open interval direct differentiation gives $M''(h)=-4rbM(h)/(1-h^2)^2$. AM–GM gives $M(h)\ge\sqrt{1-h^2}$, so $M''\le-4rb$. Since $M(0)=1$ and $M'(0)=0$, integration on either side of zero gives the first bound. For the second,

$$
e(h)=\sum_{n\ge1}\frac{h^{2n}}{(2n)(2n-1)},\qquad
\sum_{n\ge1}\frac1{(2n)(2n-1)}=\log2.
$$

Each $h^{2n}\le h^2$. Limits give both endpoint claims. Finally both weighted products defining $D$ lie between $\lambda$ and $1-\lambda$, so their difference has magnitude at most $|h|$. $\square$

For completeness the exact one-qubit substitution used in both following proofs is recorded here. A state with eigenvalues $\lambda,1-\lambda$ and Bloch direction of $Z$-coordinate $w=1-2v$ has power diagonals $(s_a\pm d_aw)/2$, where $s_a=\lambda^a+(1-\lambda)^a$ and $d_a=\lambda^a-(1-\lambda)^a$. Thus

$$
\operatorname{Tr}(\rho^be\rho^re^\ast)
=\frac{1+M-(1-M)w^2+2Dw}{4};
$$

the other directed trace changes $D$ to $-D$. Its relative entropy is $\log(2\cosh(\beta/2))-S_\lambda+\beta hw/2$. Write

$$
H=\gamma(X-1)-\alpha\beta,\qquad
\phi=\frac P4-\frac U2-\alpha\log\cosh(\beta/2)=\delta_{\alpha}(I/2)\ge0.
$$

The pair of complementary mixed deficits has mean and half difference

$$
m=\phi+\frac U4(1-M)(1+w^2)-\alpha e(h),\qquad
\eta=\frac w2[Hh-\gamma(t^{p-1}-t)D].
$$

For the complementary pure pair these become

$$
m_P=\phi+U/4-\alpha\ell+Uw^2/4,\qquad \eta_P=Hw/2.
$$

At the spectator's own sharp coefficient, its diagonal mixed pair has

$$
m_w=\alpha(\ell-S(d_w))+U_w(1-M)/2-\alpha e(h),\qquad |\eta_w|\le U_w|h|/2.
$$

Indeed $P/4-U_w/2=\alpha(\beta_w/2)\tanh(\beta_w/2)$, so its uniform-input deficit is $\alpha(\ell-S(d_w))$. For the difference bound suppose $h\ge0$. The two terms $H_wh$ and $\gamma_w(t_w^{p-1}-t_w)D$ are nonnegative: $D$ has the same sign as $b-r$, as does $t_w^{p-1}-t_w$. At the sharp coefficient,

$$
0\le H_w/\gamma_w=\frac{(X_w+1)T_w-4X_w}{X_w-1}\le T_w,
$$

using $2\sqrt{X_w}\le T_w\le X_w+1\le2X_w$. Each term is at most $U_wh$, since $|D|\le h$. Their difference has that same bound. Exchanging the spectral labels treats $h<0$; zero inverse temperature follows by continuity.

**Proposition 217.2 (sufficient high-spectator condition at $\beta_c=0$).** Fix real $p>1$ and $\beta_w>0$. Set $\alpha=\alpha_w$ and $C=P/8-\alpha\ell>0$. If

$$
2\alpha\ell+\frac{U_w^2}{4C}\le\frac12,
$$

then the entire crossed family has $\Delta\ge0$ at $\beta_c=0$. The condition holds for all sufficiently large $\beta_w$ at fixed $p$. Each such $\beta_w$ also has an interval $0\le\beta_c<\varepsilon_w$ on which the entire family has the sign.

Proof. At $\beta_c=0$ the cold mixed pair has equal deficits $C_m(w)=P(1-M)(1+w^2)/8-\alpha e(h)$, and the cold pure pair has equal deficits $C_P(w)=C+Pw^2/8$. All are nonnegative. Therefore each of the two actual-corner geometric means is nondecreasing in $w^2$, while its required threshold $PM(1-w^2)/8$ decreases. It suffices to take $w=0$.

The first mean is at least $G_w+C_m(0)$ by the product inequality in §216. The second equals $\sqrt{(C+m_w)^2-\eta_w^2}$ and is at least $C+m_w-\eta_w^2/C$. Here $m_w\ge0$ and the estimate follows from

$$
\sqrt{a^2-d^2}=a-\frac{d^2}{a+\sqrt{a^2-d^2}}\ge a-\frac{d^2}{a}\qquad(a>0,\ |d|\le a).
$$

Subtracting $PM/8$ and substituting the exact means gives the lower bound

$$
[G_w-\alpha S(d_w)]+(P/4+U_w/2)(1-M)-2\alpha e(h)-\frac{U_w^2h^2}{4C}.
$$

Lemma 215.2 makes the first bracket strictly positive. Lemma 217.1 bounds the rest below by $[1/2-2\alpha\ell-U_w^2/(4C)]h^2\ge0$. This proves a strict four-gap margin, uniformly in the compact $(\lambda,v)$ domain. Since $\alpha_w,U_w\to0$ at fixed $p$ as $\beta_w\to\infty$, the displayed sufficient condition eventually holds. Continuity of the actual four gaps and threshold preserves the uniform strict margin for a small interval of positive $\beta_c$ at the fixed $\beta_w$. This continuity assertion alone is local in $\beta_c$; the next theorem supplies a uniform tail. $\square$

## 218. A sufficient spectator cutoff and a bounded remaining temperature domain

**Theorem 218.1 (fixed-exponent high-spectator coverage).** For every fixed real $p>1$ there is a finite sufficient cutoff $B(p)$ such that, for every $\beta_w\ge B(p)$ and every finite $\beta_c\ge0$, the entire physical crossed family of §214 has $\Delta\ge0$, uniformly for $\lambda\in[0,1]$ and all its complex frames and cold unitaries. This is a compactification of the remaining temperature domain at fixed $p$.

A cutoff can be chosen by the following explicit scalar conditions. Put $s=\min(r,b)>0$, $A=P/4$, and

$$
\varepsilon=[8(P+4)]^{-1/2},\qquad
R=\max\{\varepsilon,(\log8)/s\},\qquad
\eta=\min_{\varepsilon\le x\le R}\{P/4-U(x)/2\}>0.
$$

Here $U(x)=P(e^{rx}+e^{bx})/[2(1+e^x)]$. Choose $B$ large enough that

$$
\begin{gathered}
B\ge\max\{2R,2,8\ell,2/s\},\qquad
A_p(B)\le\min\{1/(16\ell),P/(32\ell)\},\\
P^2e^{-2sB}\le P/128,\qquad
A_p(B)\log(2\cosh(R/2))\le\eta,\\
2e^{-B/2}+2Be^{-sB/2}\le1,\qquad
\sqrt{1/4+y_Bz_B}\ge3\exp(1)/2,\\
y_B=e^{B/2},\qquad z_B=(y_B-1)/(y_B+1).
\end{gathered}
$$

Every condition is attainable at fixed $p$. This is a sufficient cutoff, with no claim of optimality or uniformity as $p\downarrow1$ or $p\to\infty$.

Proof. The bound $U(x)\le Pe^{-sx}$ follows immediately by bounding the two numerator terms separately. Moreover $U(x)<P/2$ for $x>0$, since $(e^{rx}-1)(e^{bx}-1)>0$; thus $\eta>0$. The coefficient $A_p$ decreases to zero, and $y_Bz_B\to\infty$. The exponential conditions hold on the entire tail: $Be^{-sB/2}$ is nonincreasing for $B\ge2/s$. Hence the displayed inequalities hold for every spectator inverse temperature $W\ge B$ after replacing $B$ by $W$, with $U_w^2\le P^2e^{-2sW}\le P/128$.

Theorem 216.2 already treats $\beta_c\ge W$. It remains to take $x=\beta_c\le W$, so the common coefficient is $\alpha=\alpha_w$.

First consider $0\le x\le\varepsilon$. For every $\alpha\in[0,1/2]$,

$$
\gamma(X-1)=\frac P2\tanh(x/2)\le Px/4,\qquad
\gamma|t^{p-1}-t|\le\gamma(X-1)\le Px/4.
$$

Since $|a-b|\le\max(a,b)$ for $a,b\ge0$, these imply $|H|\le Px/4$, $|H|/2\le Ax$, and $(|H|+\gamma|t^{p-1}-t|)/2\le Ax$. Also $\varepsilon<1<\log3$, so $U_c\ge P/(1+e^x)\ge P/4$, and

$$
(16+64/P)A^2\varepsilon^2=P/8.
$$

Use the exact mixed and pure means $m_c,m_P$ and half differences $\eta_c,\eta_P$ from §217. They obey

$$
|\eta_c|\le Ax|hw|,\qquad |\eta_P|\le Ax|w|,\qquad
m_c\ge h^2/16,\qquad m_P\ge P/32,\qquad m_w\ge0.
$$

Indeed $m_c\ge[U_c/(2P)-\alpha\ell]h^2\ge h^2/16$ by Lemma 217.1 and $\phi_c\ge0$. Likewise $m_P\ge U_c/4-\alpha\ell\ge P/32$. The spectator mixed mean is nonnegative by the one-mode theorem.

For $h\ne0$, the difference-of-squares inequality of §217 gives $\sqrt{m_c^2-\eta_c^2}\ge m_c-16A^2x^2w^2$. At $h=0$, $\eta_c=0$ and the same bound holds directly, without division. Applying the product inequality to the first pair of physical corners yields

$$
\sqrt{g_{++}g_{--}}\ge G_w+m_c-16A^2x^2w^2.
$$

For the second pair the mean is $m_P+m_w\ge P/32$, and its half difference is $\eta_P+\eta_w$. Thus

$$
\sqrt{g_{+-}g_{-+}}\ge m_P+m_w-\frac{32}P\left(2A^2x^2w^2+\frac{U_w^2h^2}{2}\right).
$$

Substitute the exact means before estimating. Subtracting the actual threshold $U_cM(1-w^2)/4$ leaves at least

$$
\begin{aligned}
&G_w-\alpha S(d_w)+2\phi_c\\
&\quad+\frac{U_c+U_w}{2}(1-M)-2\alpha e(h)-\frac{16U_w^2}P h^2\\
&\quad+\left[\frac{U_c}{2}-(16+64/P)A^2x^2\right]w^2.
\end{aligned}
$$

The first line is nonnegative by Lemma 215.2. In the second line the three terms are bounded below respectively by $h^2/4$, $-h^2/8$, and $-h^2/8$. The final coefficient is nonnegative by the choice of $\varepsilon$. This proves the sign uniformly for $x\in[0,\varepsilon]$, retaining both actual corner sums.

Next consider intermediate $x$. Lemma 215.1 writes the pure-cold shortfall as $B_{c,\alpha}=\max(0,B^{\rm raw})$, where

$$
B^{\rm raw}=\alpha\log(2\cosh(x/2))-P/4+U_c/2.
$$

It suffices to show $B^{\rm raw}\le0$, because the sufficient condition following Theorem 216.2 then applies. On $[\varepsilon,R]$ this follows from $\alpha\log(2\cosh(R/2))\le\eta$. On $[R,W/2]$, use $U_c\le P/8$, $\alpha\le P/(2W)$, and $\log(2\cosh(x/2))\le x/2+\ell$ to obtain

$$
\alpha\log(2\cosh(x/2))\le P/8+P\ell/(2W)\le3P/16\le P/4-U_c/2.
$$

On $[W/2,W-1]$, which is nonempty when $W\ge2$, the sharper inequality $\log(2\cosh(x/2))\le x/2+e^{-x}$ gives

$$
B^{\rm raw}\le-\frac{P}{4W}+\frac{Pe^{-W/2}}{2W}+\frac P2e^{-sW/2}\le0.
$$

The last step is precisely the exponential cutoff condition. The interval requirements are consistent because $W\ge2R$ and $W\ge2$.

Finally take $W-1\le x\le W$. Since $\alpha\le\alpha_c$, Lemma 215.1 and the proof of Lemma 215.2 give

$$
B_{c,\alpha}\le\alpha_cS(d_c)\le\tfrac32\gamma_c\le\tfrac32\exp(1)\gamma_w.
$$

Here $(X_c+1-T_c)/(X_c-1)+u_c\le z_c+u_c\le3/2$, and $\gamma_c/\gamma_w=(1+e^W)/(1+e^x)\le\exp(1)$. The lower bound in Lemma 215.2, with $u_w\le1/2$, gives

$$
\frac{G_w}{\gamma_w}\ge\sqrt{(1-u_w)(1-u_w+2y_wz_w)}
\ge\sqrt{1/4+y_wz_w}\ge3\exp(1)/2.
$$

Thus $G_w\ge B_{c,\alpha}$ on this last interval. All intervals have now been covered, and the four-gap test proves the theorem. Every estimate is uniform in $\lambda,v$; endpoints are included directly or by the continuous formulas already specified. $\square$

**Corollary 218.2 (bounded residual temperature triangle at fixed $p$).** At each fixed real $p>1$, any temperature pair in the crossed family not covered by Theorems 216.1, 216.2 and 218.1 lies in

$$
\log7<\beta_w<B(p),\qquad 0\le\beta_c<\beta_w.
$$

Its closure is compact in the temperature plane. This does not assert the sign throughout that remaining domain.

Proof. Exclude in turn the small-spectator sector, the ordered sector, and the sufficient high-spectator tail. $\square$

## 219. Sources, archival handoff and remaining scope

Wu retains authorship of the original signed-system problem and the sharp one-mode result: Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1), Theorem 3.1 and (3.54)–(3.55). The physical normalization and attained reduction remain those of Theory #463 at `36b6d7d4169f01483e1db267221c04631df4d306`; the four-gap test and earlier common-spectrum sign remain those of Theory #464 at `45d1468f4aeb1ae131b21011f2fe0ca6d4030d6b`. The new deductions are `repo-derived` ordinary mathematics, without an exhaustive literature-priority claim.

Proof credit belongs to the supplied `wu-parity-block-positive-20261205/rank-two-temperature` author: [ordered proof](../../wu-parity-block-positive-20261205/rank-two-temperature/author/ordered-proof.txt), [tracial reverse-order prototype](../../wu-parity-block-positive-20261205/rank-two-temperature/author/reverse-proof.txt), and [uniform high-spectator continuation](../../wu-parity-block-positive-20261205/rank-two-temperature/author/high-spectator-proof.txt). The earlier [crossed-rank-two frontier](../../wu-parity-block-positive-20261205/rank-two-temperature/author/crossed-rank-two-frontier.txt) supplies the earlier log-three bound and an ongoing separate obstruction to the two common-spectrum attaining branches after mass imbalance. That obstruction concerns attainments and is cited without an acceptance claim; no new unequal-spectrum global minimum follows from this append. The editorial synthesis makes the sufficient cutoff checklist explicit and uses $A=P/4$ in its near-tracial estimate.

Both independent Codex CLI reviews returned `APPROVE` at carrier exit 0. The [ordered review](../../wu-parity-block-positive-20261205/rank-two-temperature/ordered-audit/independent-review.txt) verified the pure shortfall, Gibbs-entropy floor and ordered sign. Its [checker](../../wu-parity-block-positive-20261205/rank-two-temperature/ordered-audit/independent-check.py) independently evaluates the actual signed corner traces. The [high-spectator review](../../wu-parity-block-positive-20261205/rank-two-temperature/high-audit/audit.txt) verified the mixed and pure orientations, coupled cancellation and coverage of all finite rotated inverse temperatures. Its [replay](../../wu-parity-block-positive-20261205/rank-two-temperature/high-audit/audit_replay.py) combines symbolic identities with direct physical matrix diagnostics. The enlargement to the spectator interval through $\log7$ follows from the rational estimates in Theorem 216.1.

The [Pro advisory](../../wu-parity-block-positive-20261205/rank-two-temperature/advisory/oracle-answer.txt) recommends retaining the coupled physical margins and explicitly does not prove the ordered or all-temperature crossed result. It supplies no assent to Theorems 216.2 or 218.1. The proofs here use the additional quantitative spectator floor and the near-tracial coupled estimate; advisory discussion is not an independent certificate.

A minimal exact replay can independently substitute the four physical corner products into both literal signed jumps, verify the complementary-product polynomial, the factorization in Lemma 215.2, the directed-trace and half-difference formulas of §217, and the exact cancellation in Theorem 218.1. For rational roots at $p=3$, these matrix checks use exact Gaussian-rational frames; any required logarithms can reuse the outward rational atanh-series bounds archived with [the earlier replay](../../wu-parity-block-positive-20261205/editor/replay.py). Finite substitutions supplement the continuum proofs and do not certify arbitrary real exponents or the cutoff by sampling. The drafting editor symbolically checked the complementary product, the spectator factorization (including its derivative $-2y$), and the near-tracial cancellation. No standalone new exact signed-matrix replay is claimed in this draft.

The editorial synthesis follows `theory-volume-template` and `codex-theory-ingest` from the pinned Theory checkout. The substantive new proof targets are Lemmas 215.1–215.2, Theorems 216.1–216.2, Lemma 217.1, Proposition 217.2, Theorem 218.1 and Corollary 218.2. All retain real $p>1$, the full interval $\lambda\in[0,1]$, finite nonnegative inverse temperatures and the original assigned-block/complex-frame/cold-unitary family. Neither $p=1,\infty$ nor an infinite inverse temperature is included. The residual triangle in Corollary 218.2, general separately assigned spectra, independent warm rotations, generic $U(4)$ eigenframes, the global all-temperature crossed sign, the arbitrary-mode/all-sign assertion (3.54), and Conjecture 3.14 are not proved here. No Lean/kernel verification, frozen membership or official Wu acceptance is claimed.

## 追加锚（本行以下为增补区）

## 220. Rank-two support leakage in the original physical normalization

This append follows §219 at Theory pin `32617536d6231a24a8eb72298d11c45b2fd46d2c` ([Theory #465](https://github.com/the-omega-institute/trureturing-source-theories/pull/465)). It adds a finite-temperature-cap exponent-end theorem for every two-mode density of rank at most two, a classification with a sharp stability exponent for raising-invariant supports, their all-temperature physical sign, and localization in a specified joint exponent/temperature limit. The signed normalization remains that of [Theory #463](https://github.com/the-omega-institute/trureturing-source-theories/pull/463), §§203–205. Existing claims and source bytes are unchanged.

Use physical occupation order $00,01,10,11$, $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$, $J_1=e\otimes I$, $J_2=Z\otimes e$, and $C_j=J_j^\ast$. Put $f=|00\rangle$, $g=|11\rangle$ and $R=|10\rangle\langle10|+|01\rangle\langle01|$. All supports and subspaces are complex. For a density $\rho$, let $P_S$ be its actual support projection and $Q=I-P_S$; powers at zero eigenvalues are zero for every positive exponent. Write

$$
\begin{gathered}
p'=p/(p-1),\qquad r=\min(1/p,1/p')\in(0,1/2],\qquad b=1-r,\qquad P=pp'=1/(rb),\\
X_j=e^{\beta_j},\qquad \gamma_j=\frac{P}{2(1+X_j)},\qquad
d_j=\frac{\operatorname{diag}(1,X_j)}{1+X_j},\qquad
z_j=\operatorname{Tr}(\rho J_jJ_j^\ast),\qquad \beta_*=\max_j\beta_j,\\
\alpha=A_p(\beta_*),\qquad
A_p(\beta)=\frac{P(1-e^{-r\beta})(1-e^{-b\beta})}{2\beta(1-e^{-\beta})}\quad(\beta>0),\qquad A_p(0)=\tfrac12.
\end{gathered}
$$

Exchanging $p,p'$ swaps the two directed terms and leaves the original expression invariant, so using the smaller reciprocal exponent does not change it. Wu v1 (3.54)–(3.55) becomes exactly

$$
\begin{aligned}
E_j(\rho)&=\gamma_j\left[1+(X_j-1)z_j
-X_j^b\operatorname{Tr}(\rho^bJ_j\rho^rJ_j^\ast)
-X_j^r\operatorname{Tr}(\rho^rJ_j\rho^bJ_j^\ast)\right],\\
\Delta(\rho)&=E_1(\rho)+E_2(\rho)-\alpha D(\rho\Vert d_1\otimes d_2),\\
D(\rho\Vert d_1\otimes d_2)&=-S(\rho)+\sum_{j=1}^2\left[\beta_jz_j+\log(1+e^{-\beta_j})\right].
\end{aligned}
\tag{220.1}
$$

The coefficient is the original absolute coefficient: $0<\alpha\le1/2$ at finite temperatures. Indeed

$$
A_p(\beta)=\frac{P}{\beta[\coth(r\beta/2)+\coth(b\beta/2)]}.
$$

For $c>0$, $\beta\coth(c\beta)$ increases, because $\sinh x\cosh x>x$ for $x>0$ (differentiate their difference). Its limit at zero is $1/c$. Thus $A_p$ is nonincreasing from $1/2$, and $\alpha\le A_p(\beta_j)$. No coefficient renormalization or commuting replacement for $J_2$ is made.

## 221. Sharp bidirectional leakage and uniform finite-cap exponent-end sign

**Lemma 221.1 (sharp two-mode bidirectional support leakage).** If $P_S$ is any complex orthogonal projection with $1\le\operatorname{rank}P_S\le2$, $Q=I-P_S$, and $\psi\in\operatorname{ran}P_S$ is unit, then

$$
\sum_{j=1}^2\left(\|QJ_j\psi\|^2+\|QC_j\psi\|^2\right)\ge\tfrac12.
\tag{221.1}
$$

The same inequality holds after averaging any density supported on this subspace, and the constant $1/2$ is attained even with actual rank two.

Proof. The four self-adjoint Majoranas $M_{2j-1}=J_j+C_j$, $M_{2j}=i(J_j-C_j)$ obey $M_iM_k+M_kM_i=2\delta_{ik}I$. Therefore $\operatorname{Re}\langle M_i\psi,M_k\psi\rangle=\delta_{ik}$. Each expectation $\langle\psi,M_i\psi\rangle$ is real. A real orthogonal change of the four Majoranas puts their expectation vector on its first axis. The remaining three vectors are real orthonormal and complex orthogonal to $\psi$. The space $W=\operatorname{ran}P_S\cap\psi^\perp$ has real dimension at most two; real Bessel gives a total squared projection onto $W$ of at most two. Thus the squared $Q$-norms of these three vectors sum to at least one. Include the nonnegative first term and undo the orthogonal change. The parallelogram identity gives $\sum_i\|QM_i\psi\|^2=2\sum_j(\|QJ_j\psi\|^2+\|QC_j\psi\|^2)$, proving (221.1). Averaging preserves it.

For sharpness take $\psi=(f+|10\rangle)/\sqrt2$, $\chi=(|01\rangle-g)/\sqrt2$, and $P_S=|\psi\rangle\langle\psi|+|\chi\rangle\langle\chi|$. For each of $\psi,\chi$, the two mode-1 leakages are $1/4$ each and the two mode-2 leakages vanish. Hence the density $P_S/2$ attains $1/2$ on its actual support. $\square$

**Theorem 221.2 (all-frame rank-at-most-two sign at the exponent ends).** Fix a finite cap $B\ge0$. For every real $p>1$, every $\beta_1,\beta_2\in[0,B]$, and every physical two-mode density of rank at most two, with no parity or eigenframe restriction,

$$
\Delta(\rho)\ge\frac{pp'}{4(1+e^B)}-10-\log(1+e^B).
\tag{221.2}
$$

In particular $\Delta(\rho)>0$ uniformly throughout this rank-restricted domain whenever

$$
pp'>4(1+e^B)\,[10+\log(1+e^B)].
\tag{221.3}
$$

Proof. For $0<\lambda\le1$, $\sup_\lambda(-\lambda^t\log\lambda)=1/[\exp(1)t]$. Integration over $b\le t\le1$ and $b\ge1/2$ give $0\le\lambda^b-\lambda\le r/[\exp(1)b]\le r$; the zero eigenvalue is immediate. Hence $\|\rho^b-\rho\|_1\le2r$, while $0\le\rho^r\le P_S$. Put

$$
\begin{gathered}
u_j=\operatorname{Tr}(\rho J_jP_SJ_j^\ast),\qquad
v_j=\operatorname{Tr}(\rho J_j^\ast P_SJ_j),\\
\ell_j^+=\operatorname{Tr}(\rho J_jQJ_j^\ast)=z_j-u_j,\qquad
\ell_j^-=\operatorname{Tr}(\rho J_j^\ast QJ_j)=1-z_j-v_j.
\end{gathered}
$$

Positivity, cyclicity and $\|J_j\|=1$ bound the two directed traces in (220.1) above by $u_j+2r$ and $v_j+2r$, respectively. Since $X_j\ge1$, $X_j^b\le X_j$, $X_j^r\le1+r(X_j-1)$ by concavity, and $v_j\le1$, it follows that

$$
E_j/\gamma_j\ge X_j\ell_j^++\ell_j^--4X_jr-r(X_j-1).
$$

The last two terms, multiplied by $\gamma_j$, have magnitude at most $5Pr/2$. Since $Pr=1/b\le2$, their sum over the two modes is at most ten. Also $\gamma_j\ge P/[2(1+e^B)]$ and $X_j\ge1$. Lemma 221.1 averaged in $\rho$ therefore gives $E_1+E_2\ge P/[4(1+e^B)]-10$. The least eigenvalue of $d_1\otimes d_2$ is at least $(1+e^B)^{-2}$, so $D(\rho\Vert d_1\otimes d_2)\le2\log(1+e^B)$, using $S(\rho)\ge0$. Apply $\alpha\le1/2$ to finish. This includes rank one and all complex supports; no limiting support-power substitution was used. $\square$

## 222. Raising-invariant supports and the sharp stability exponent

Define the compact union of density families

$$
\mathcal I=\bigcup_{u\in\operatorname{ran}R,\ \|u\|=1}
\{\sigma\ge0:\operatorname{Tr}\sigma=1,\ \operatorname{ran}\sigma\subseteq\operatorname{span}\{g,u\}\},
\qquad d_1(\rho,\mathcal I)=\inf_{\sigma\in\mathcal I}\|\rho-\sigma\|_1.
$$

For rank at most two, retain the actual $P_S$ in the one-directional raising leakage

$$
L(\rho)=\sum_j\operatorname{Tr}(\rho J_jQJ_j^\ast)
=\sum_i\lambda_i\sum_j\|QC_j\psi_i\|^2,
\quad \rho=\sum_i\lambda_i|\psi_i\rangle\langle\psi_i|,\quad\lambda_i>0.
$$

**Theorem 222.1 (raising classification with optimal distance exponent).** Every density of rank at most two satisfies

$$
d_1(\rho,\mathcal I)\le2\sqrt2\,L(\rho)^{1/4}.
\tag{222.1}
$$

The exponent $1/4$ cannot be increased, even restricting to actual rank two; no optimality of the displayed prefactor is asserted. The two-dimensional subspaces invariant under both $C_1,C_2$ are exactly $\operatorname{span}\{g,u\}$ with unit one-particle $u$. Thus at rank two, $L=0$ is equivalent to $\rho\in\mathcal I$. At rank one, $L=0$ holds only for $|g\rangle\langle g|$.

Proof. Put $a=\langle f,\rho f\rangle$, $\mu=\lambda_{\min}(R\rho R|_{\operatorname{ran}R})$ and $q=\|Qg\|^2$. We first prove $a^2\le L$ and $\mu^2\le L$.

For a unit $\psi\in\operatorname{ran}P_S$, temporarily order its coordinates as $(f,|10\rangle,|01\rangle,g)$ and write $\psi=(s,u_1,u_2,z)$. The signed creation columns are $C_1\psi=(0,s,0,u_2)$ and $C_2\psi=(0,0,s,-u_1)$. The four three-row minors of $[\psi,C_1\psi,C_2\psi]$ are $s^3,-s^2u_1,-s^2u_2,s^2z$. Their squared absolute values sum to $|s|^4$. By the Gram determinant identity this is the determinant of the two-column Gram matrix after projecting the creation columns off $\psi$. That Gram matrix is at most $I$: the CAR relation bounds $\|c_1C_1+c_2C_2\|\le\|(c_1,c_2)\|_2$. Its smaller eigenvalue is consequently at least $|s|^4$, including determinant zero. The support has at most one additional line orthogonal to $\psi$, which can remove at most the larger eigenvalue from the total squared column norms. Thus $\sum_j\|QC_j\psi\|^2\ge|s|^4$. Averaging in the eigenvectors and Jensen yield $L\ge\sum_i\lambda_i|\langle f,\psi_i\rangle|^4\ge a^2$.

If $q>0$, take the unit $\xi=Qg/\sqrt q\in\operatorname{ran}Q$, so $\langle\xi,g\rangle=\sqrt q$. Its two creation overlaps form the row

$$
s(\langle\xi,10\rangle,\langle\xi,01\rangle)+\sqrt q\,(u_2,-u_1).
$$

Apply this row to a unit column annihilated by its first fixed row. The resulting squared absolute value is $q$ times a squared overlap of $R\psi$ with a fixed unit one-particle vector. It is bounded above by $\sum_j\|QC_j\psi\|^2$. Averaging shows $L\ge q\mu$.

Also $\mu\le q$. At rank one $\mu=0$, and at $q=1$ the assertion follows from $\rho\le I$. At rank two with $q<1$, let $p_g=P_Sg/\sqrt{1-q}$ and choose unit $\chi\in\operatorname{ran}P_S$ orthogonal to $p_g$; then $\chi\perp g$. Choose a unit one-particle vector $v$ perpendicular to $R\chi$. Since $\rho\le P_S$,

$$
\mu\le\langle v,\rho v\rangle\le\|P_Sv\|^2
=|\langle p_g,v\rangle|^2\le q,
$$

the last inequality following because the component of $p_g$ perpendicular to $g$ has squared norm $q$. This includes $q=0$, where $\mu=0$. Combining the cases proves $\mu^2\le L$.

Let $\Pi$ project onto $g$ and a largest eigenvector of $R\rho R$. Its discarded mass is $\delta=1-\operatorname{Tr}(\Pi\rho)=a+\mu\le2\sqrt L$. If $\delta<1$, the density $\Pi\rho\Pi/(1-\delta)$ belongs to $\mathcal I$. Projecting and normalizing a purification of $\rho$ gives overlap $\sqrt{1-\delta}$, hence trace distance at most $2\sqrt\delta$ after partial trace. If $\delta=1$, any density in $\mathcal I$ has distance at most two. This proves (222.1).

Every plane $\operatorname{span}\{g,u\}$ is creation-invariant. Conversely $L=0$ makes each positive-eigenvalue support vector leak zero, so its actual support is creation-invariant; the discarded-mass argument places $\rho$ in $\mathcal I$. At rank two its actual support must be the whole indicated plane. Applying this argument to the normalized projection onto any invariant two-plane proves the claimed classification of planes. An invariant line is killed by both creations, since each is nilpotent; their joint kernel is exactly $\mathbb Cg$, proving the rank-one assertion.

For optimality let $0<s<1$, $b_s=\sqrt{1-s^2}$ and

$$
\psi_s=sf+b_s|10\rangle,\qquad \chi_s=s|01\rangle-b_sg,\qquad
\rho_s=(1-s^4)|\psi_s\rangle\langle\psi_s|+s^4|\chi_s\rangle\langle\chi_s|.
$$

These support vectors are orthonormal and both weights are positive. Here $C_2\psi_s=\chi_s$, $C_1\psi_s=s|10\rangle$ has leakage $s^4$, $C_2\chi_s=0$, and $C_1\chi_s=sg$ has leakage $s^4$, because $\|Qg\|^2=s^2$. Thus $L(\rho_s)=s^4$. Every $\sigma\in\mathcal I$ has zero vacuum row. The norm-one Hermitian test $|f\rangle\langle10|+|10\rangle\langle f|$ gives

$$
\|\rho_s-\sigma\|_1\ge2(1-s^4)s\sqrt{1-s^2}.
$$

As $s\downarrow0$ this excludes any bound $C L^\theta$ with fixed $C$ and $\theta>1/4$. $\square$

Membership in $\mathcal I$ does not itself imply zero actual-support leakage at rank one. For a unit $v=cu+dg$ in one of the planes, $|c|^2+|d|^2=1$, direct creation gives $L(|v\rangle\langle v|)=|c|^4$. For example $|10\rangle\langle10|\in\mathcal I$ has $L=1$. Its containing two-plane is invariant; its actual one-dimensional support is not.

## 223. The actual all-temperature sign on the invariant family

**Theorem 223.1 (physical sign on every raising-invariant two-plane).** For every $\rho\in\mathcal I$, every real $p>1$ and every finite $\beta_1,\beta_2\ge0$, the original physical deficit (220.1) satisfies $\Delta(\rho)\ge0$. This includes every rank-one density belonging to $\mathcal I$, regardless of its actual-support leakage.

Proof. Write $u=a_1|01\rangle+a_2|10\rangle$, $|a_1|^2+|a_2|^2=1$, and identify $\rho$ on the ordered basis $(u,g)$ with a qubit density $\tau$. Put $z=\tau_{00}$ and $P_1=|1\rangle\langle1|$. The compressed jumps are $\overline{a_1}e$ and $-\overline{a_2}e$, while the actual empty occupations are $z_1=|a_1|^2z$, $z_2=|a_2|^2z$. The powers of $\rho$ stay on this plane, so both directed traces have the same respective factors $|a_j|^2$. Consequently each physical energy equals $|a_j|^2 E_j^{(1)}(\tau)+(1-|a_j|^2)E_j^{(1)}(P_1)$, with its original $\beta_j,p$.

For the joint entropy, $S(\rho)=S(\tau)$ and the Gibbs logarithmic expectation in (220.1) is affine in the two specified occupations. Thus, writing $\delta_j(\eta)=E_j^{(1)}(\eta)-\alpha D(\eta\Vert d_j)$ with the common absolute $\alpha=A_p(\beta_*)$, the exact identity is

$$
\Delta(\rho)=|a_1|^2[\delta_1(\tau)+\delta_2(P_1)]
+|a_2|^2[\delta_1(P_1)+\delta_2(\tau)].
\tag{223.1}
$$

Each bracket contains the intrinsic entropy $S(\tau)$ once; no marginal entropy or freely chosen marginal was substituted. Wu's sharp one-mode Theorem 3.1 gives $E_j^{(1)}(\eta)\ge A_p(\beta_j)D(\eta\Vert d_j)$ for every qubit density, including pure states by continuity at fixed positive exponents. Since $\alpha\le A_p(\beta_j)$ and relative entropy is nonnegative, each $\delta_j\ge0$. Apply (223.1). $\square$

## 224. Weighted localization for comparable scaled-temperature co-escape

**Theorem 224.1 (uniform weighted physical bound).** For every real $p>1$, every finite nonnegative temperature pair and every density of rank at most two, retain the original absolute coefficient $\alpha=A_p(\beta_*)\le1/2$ and put

$$
s_j=e^{-\beta_j},\qquad A_j=e^{-r\beta_j},\qquad B_j=e^{-b\beta_j},\qquad
\ell_j=\operatorname{Tr}(\rho J_jQJ_j^\ast).
$$

Then

$$
\frac{\Delta(\rho)}P\ge\frac12\sum_{j=1}^2[A_j\ell_j-2rA_j-3B_j].
\tag{224.1}
$$

In particular, a negative deficit entails

$$
L(\rho)\le\sum_{j=1}^2e^{r(\beta_*-\beta_j)}
\left[2r+3e^{-(b-r)\beta_j}\right].
\tag{224.2}
$$

Proof. For $\beta_*>0$, the exact coefficient gives

$$
\frac{\alpha\beta_j}P
=\frac{\beta_j}{\beta_*}\frac{(1-e^{-r\beta_*})(1-e^{-b\beta_*})}{2(1-e^{-\beta_*})}
\le\frac{\beta_j}{2\beta_*}(1-e^{-r\beta_*})
\le\frac{1-e^{-r\beta_j}}2.
\tag{224.3}
$$

The first inequality uses $b\le1$; the second uses concavity of $1-e^{-rx}$ and its zero value at zero. At $\beta_*=0$ both temperature-field sides vanish.

Set $T_j=\operatorname{Tr}(\rho^bJ_j\rho^rJ_j^\ast)$ and $V_j=\operatorname{Tr}(\rho^rJ_j\rho^bJ_j^\ast)$. The rank-two power estimate used in Theorem 221.2 yields

$$
0\le T_j\le\operatorname{Tr}(\rho J_jP_SJ_j^\ast)+2r,
\qquad 0\le V_j\le1.
$$

For the second bound, Schatten Hölder with reciprocal exponents $r,b$ gives $|\operatorname{Tr}(\rho^rJ_j\rho^bJ_j^\ast)|\le\|\rho^r\|_{1/r}\|J_j\rho^bJ_j^\ast\|_{1/b}\le1$; positivity gives its sign. Divide the exact energy (220.1) by $P/2$ to obtain

$$
\frac{2E_j}P=\frac{z_j+s_j(1-z_j)-A_jT_j-B_jV_j}{1+s_j}
\ge z_j-A_j\operatorname{Tr}(\rho J_jP_SJ_j^\ast)-2rA_j-B_j-s_j.
$$

Indeed dropping $s_j(1-z_j)$ is harmless, and division of a numerator at most one by $1+s_j$ loses at most $s_j$. On subtracting the exact joint relative entropy, (224.3) bounds its occupation field by $(1-A_j)z_j$. Its intrinsic contribution is nonnegative. The absolute bound $\alpha\le1/2$ gives $2\alpha/P\le1/P=rb\le r$, so its logarithmic term costs at most $rs_j$. Since $z_j-\operatorname{Tr}(\rho J_jP_SJ_j^\ast)=\ell_j$ and $s_j\le B_j$, the total remaining error $B_j+(1+r)s_j$ is at most $3B_j$. This proves (224.1). If $\Delta<0$, divide the resulting weighted leakage bound by $\min_jA_j=e^{-r\beta_*}$ to obtain (224.2). $\square$

**Corollary 224.2 (localization with explicit scaled-temperature hypotheses).** Let $p_k>1$ be real, let each $\beta_{j,k}\ge0$ be finite, and let each $\rho_k$ have rank at most two. Use the original coefficient $\alpha_k=A_{p_k}(\max_j\beta_{j,k})$, in particular the absolute bound $\alpha_k\le1/2$. Assume

$$
r_k=\min(1/p_k,1/p'_k)\longrightarrow0,\qquad
\beta_{\min,k}=\min_j\beta_{j,k}\longrightarrow\infty,\qquad
r_k(\max_j\beta_{j,k}-\min_j\beta_{j,k})\le C<\infty.
\tag{224.4}
$$

For every $k$ with $\Delta(\rho_k)<0$,

$$
d_1(\rho_k,\mathcal I)\le
2\sqrt2\left\{2e^C\left[2r_k+3e^{-(1-2r_k)\beta_{\min,k}}\right]\right\}^{1/4}\longrightarrow0.
\tag{224.5}
$$

For each fixed $\varepsilon>0$, sufficiently late parameters in (224.4) give strict $\Delta>0$ for every rank-at-most-two density with $d_1(\rho,\mathcal I)\ge\varepsilon$. There is no required bound on $r_k\beta_{\min,k}$ or $r_k\beta_{*,k}$ separately.

Proof. In (224.2) each exponential prefactor is at most $e^C$ and $b-r=1-2r$. Sum the two modes and apply (222.1), giving (224.5). Eventually $r_k\le1/4$, so the error tends to zero. More directly, if $d_1\ge\varepsilon$, then $L\ge\varepsilon^4/64$. Inequality (224.1) gives

$$
\frac{2\Delta}P\ge e^{-r\beta_*}
\left\{L-2e^C[2r+3e^{-(1-2r)\beta_{\min}}]\right\}>0
$$

once the error is smaller than $\varepsilon^4/64$. This proves the strict statement even though its positive prefactor may tend to zero. $\square$

Theorem 223.1 supplies the exact sign on $\mathcal I$. Convergence to this nonnegative family does not establish nonnegativity in the shrinking neighborhood (224.5): the deficit and its parameters vary together, and continuity supplies no uniform error comparison there. Sign inside that neighborhood, and joint escape with unbounded scaled-temperature separation, remain outstanding.

## 225. Equal-temperature sign on the full no-vacuum subspace

**Theorem 225.1 (equal-temperature no-vacuum sign).** Let both physical modes have the same finite inverse temperature $\beta\ge0$ and let $p>1$ be real. In the signed CAR representation of §203, every density supported on $\operatorname{span}\{|01\rangle,|10\rangle,|11\rangle\}$ has nonnegative original Wu deficit at $\alpha=A_p(\beta)$. This includes every rank and arbitrary complex coherences.

Proof. Write $g=|11\rangle$, $u_1=|01\rangle$, $u_2=|10\rangle$. The compressed jumps are $|u_1\rangle\langle g|$ and $-|u_2\rangle\langle g|$. For any fixed spectrum $(\lambda_1,\lambda_2,\lambda_3)$ on this three-dimensional space, let $x_i$ be the squared overlaps of $g$ with its orthonormal eigenvectors. All $x$ in the probability simplex occur by extending the unit row $(\sqrt{x_i})$ to a unitary. Set

$$
a=\sum_i\lambda_i^r x_i,\quad c=\sum_i\lambda_i^b x_i,\quad q=\sum_i\lambda_i x_i,\quad S_r=\sum_i\lambda_i^r,\quad S_b=\sum_i\lambda_i^b,
$$

where $r=1/p$ and $b=1-r$. Summing the actual directed traces over the modes gives $a(S_b-c)$ and $c(S_r-a)$. The signs of the compressed jumps cancel in each directed trace. The actual empty occupations sum to $1-q$. With $X=e^\beta$, $t=e^{\beta/p}$, $\gamma=pp'/[2(1+X)]$, $U=\gamma(t^{p-1}+t)$, and $H=\gamma(X-1)-\alpha\beta$, the exact deficit is

$$
C+H(1-q)-\gamma[t^{p-1}aS_b+t cS_r]+Uac,\qquad
C=2\gamma-2\alpha\log(1+e^{-\beta})+\alpha S(\rho).
$$

If the linear parts of $a,c$ are independent on the simplex tangent, their product has a negative quadratic direction in the interior. If they are dependent, a common null direction leaves an affine function along a segment through each interior point. In either case the minimum is attained on the boundary. This includes dependent forms arising from repeated or zero eigenvalues and from $p=2$.

At a boundary point, place the two eigenvectors whose overlaps may be nonzero in $\operatorname{span}\{g,u_1\}$ with the prescribed $g$ row, and the remaining vector along $u_2$. This realization gives the same deficit, as the formula depends only on $x$ and the fixed spectrum. The realized density is block diagonal in the cold occupation. Write it as $q_c\tau_0\otimes P_0+(1-q_c)\tau_1\otimes P_1$ using normalized warm states on the occupied blocks. The warm energy is their weighted one-mode energy. The cold energy is bounded below by the cold diagonal one-mode energy at $\operatorname{diag}(q_c,1-q_c)$, because its directed trace has the form

$$
q_c^b(1-q_c)^r\operatorname{Tr}(\tau_0^b Z\tau_1^r Z)
\le q_c^b(1-q_c)^r
$$

by Schatten Hölder, with the other power order treated by exchanging $r,b$. The joint Gibbs relative entropy splits exactly into the classical cold relative entropy and the weighted warm conditional relative entropies. Wu v1 Theorem 3.1 proves nonnegativity at the attaining boundary realization. Continuity covers zero occupation blocks. The original minimum therefore has the asserted sign. $\square$

The occupation conditioning step itself permits distinct finite inverse temperatures by $\alpha\le A_p(\beta_j)$. Equality of temperatures was used in summing the two modes to the same spectral-row function.

## 226. Sources and proof scope

Wu retains authorship of the original problem and sharp one-mode input: Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1), Theorem 3.1 and (3.54)–(3.55). Theory #463 provides the exact signed physical normalization; Theory #465 supplies the preceding temperature-sector results for its specified crossed family. The support, localization and no-vacuum deductions are `repo-derived`.

Proof credit belongs to the supplied author of [the raising-leakage and co-escape proof](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/author/proof.txt) and [the finite-cap exponent-end proof](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/author/rank-two-exponent-ends.txt). The drafting Codex editor checked the Gram-minor identity, the two discarded-mass estimates, the actual-support rank-one distinction, the sharp rank-two sequence, the signed compression and the weighted error constants. The skill context is the pinned `theory-volume-template` and `codex-theory-ingest`; the editor prepared this append without repository mutation, ingestion, Lean or publication.

The [finite replay](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/author/replay.py) checks the signed CAR, exterior minors, exact leakage saturation, sharp-sequence identities and physical invariant-plane energy/entropy decomposition. Its [output](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/author/replay-output.txt) records finite algebraic checks, which supplement the continuum proofs rather than certify all real parameters by sampling.

The independent raising-leakage and no-vacuum reviews both returned `APPROVE` with carrier exit 0. The [raising-leakage review](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/audit/review.txt) and its [replay](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/audit/replay.py) check the Gram minors, sharp sequence, signed energy and entropy split, and the weighted Gibbs bound. The [no-vacuum review](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/vacuum-audit/audit.txt) and its [replay](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/vacuum-audit/replay.py) verify the spectral-row minimization and occupation conditioning for every rank in the stated space. The [no-vacuum author proof](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/author/equal-temperature-no-vacuum.txt) gives the attaining boundary construction.

The proof targets are Lemma 221.1, Theorem 221.2, Theorems 222.1 and 223.1, Theorem 224.1, Corollary 224.2 and Theorem 225.1. The finite-cap sign covers arbitrary complex rank-at-most-two densities; the all-temperature sign is restricted to $\mathcal I$; the joint-escape assertion has exactly (224.4) and the original absolute coefficient. The sign at higher rank outside the equal-temperature no-vacuum subspace, uniform sign in the shrinking neighborhood, unbounded scaled-temperature separation, arbitrary-mode/all-sign (3.54), and Conjecture 3.14 are not proved here. Neither an endpoint exponent nor an infinite inverse temperature is included in the theorems. No Lean/kernel verification, frozen membership or official Wu acceptance is claimed.

## 追加锚（本行以下为增补区）

## 227. Unequal-temperature no-vacuum compression with physical attainment

This append continues §§220–226 at shared Theory revision `9eec8dcdb5a15d714772ed846a6810514860648c`, without changing their statements or bytes. It extends the spectral-row reduction of §225 to unequal temperatures, proves sign on every repeated-spectrum orbit, and gives explicit positive margins and sufficient neighborhoods. Section 228 gives an exact obstruction to minimizing the deficit on a spectral boundary. Section 229 reduces the remaining sign to one quartic inequality.

Retain Wu's original signed normalization from §§196, 203 and 220. In occupation order $00,01,10,11$, the actual jumps are $J_1=e\otimes I=E_{02}+E_{13}$ and $J_2=Z\otimes e=E_{01}-E_{23}$, where $e=|0\rangle\langle1|$ and $Z=\operatorname{diag}(1,-1)$. Fix real $p>1$, $p'=p/(p-1)$, $r=1/p$, $b=1-r$, and finite $\beta_1,\beta_2\ge0$. Set

$$
\begin{gathered}
X_j=e^{\beta_j},\qquad t_j=e^{\beta_j/p},\qquad
\gamma_j=\frac{pp'}{2(1+X_j)},\qquad
G_j=\frac{\operatorname{diag}(1,X_j)}{1+X_j},\qquad D=G_1\otimes G_2,\\
\alpha=A_p(\max_j\beta_j),\qquad
A_p(\beta)=\frac{pp'\sinh(r\beta/2)\sinh(b\beta/2)}{\beta\sinh(\beta/2)}\quad(\beta>0),\qquad A_p(0)=\tfrac12,\\
A_j=\gamma_jt_j^{p-1},\qquad B_j=\gamma_jt_j,\qquad
U_j=A_j+B_j,\qquad H_j=\gamma_j(X_j-1)-\alpha\beta_j.
\end{gathered}
$$

All states below are trace-one PSD matrices supported on the fixed three-dimensional space $\mathcal H_{\rm nv}=\operatorname{span}\{u_1,u_2,g\}$, with $u_1=|01\rangle$, $u_2=|10\rangle$, $g=|11\rangle$. There is no vacuum row or column. All complex coherences and ranks one, two and three on this space are allowed unless a further condition is stated. With actual empty occupations $z_j=\operatorname{Tr}(\rho J_jJ_j^\ast)$, ordinary traces and natural logarithms, the deficit is exactly

$$
\begin{aligned}
E_j(\rho)&=\gamma_j[1+(X_j-1)z_j]
-A_j\operatorname{Tr}(\rho^bJ_j\rho^rJ_j^\ast)
-B_j\operatorname{Tr}(\rho^rJ_j\rho^bJ_j^\ast),\\
D_{\rm rel}(\rho\Vert D)&=-S(\rho)+\sum_j[\log(1+e^{-\beta_j})+\beta_jz_j],\\
\Delta(\rho)&=E_1(\rho)+E_2(\rho)-\alpha D_{\rm rel}(\rho\Vert D).
\end{aligned}
$$

Use $0^a=0$ for $a>0$ and $0\log0=0$. The entropy in the deficit is the joint Gibbs relative entropy.

**Theorem 227.1 (exact fixed-spectrum compression and sign test).** Fix any triple $\lambda_i\ge0$, $\sum_i\lambda_i=1$, including zero and repeated eigenvalues. For $x_i=|\langle g,v_i\rangle|^2$ in an orthonormal eigenframe, put

$$
\begin{gathered}
a=\sum_i\lambda_i^r x_i,\quad c=\sum_i\lambda_i^b x_i,\quad q=\sum_i\lambda_i x_i,\quad
S_r=\sum_i\lambda_i^r,\quad S_b=\sum_i\lambda_i^b,\\
C=\gamma_1+\gamma_2+\alpha S(\rho)-\alpha\sum_j\log(1+e^{-\beta_j}),\\
F(x)=C+H_2(1-q)-A_2a(S_b-c)-B_2c(S_r-a),\\
D_i(x)=(H_1-H_2)\lambda_i-(A_1-A_2)a\lambda_i^b-(B_1-B_2)c\lambda_i^r.
\end{gathered}
$$

Every $x$ in the closed probability simplex is physical. Let $M_x$ be the compression of $\operatorname{diag}(D_1(x),D_2(x),D_3(x))$ to $(\sqrt x)^\perp\subset\mathbb C^3$. The minimum deficit at this $x$ is attained and equals $F(x)+\lambda_{\min}(M_x)$. Its nonnegativity on the entire fixed-spectrum orbit is equivalent to the following inequalities at every point of the closed simplex:

$$
\begin{gathered}
2F(x)+s(x)\ge0,\qquad F(x)^2+F(x)s(x)+d(x)\ge0,\\
s(x)=\sum_i(1-x_i)D_i(x),\qquad
d(x)=\sum_i x_iD_j(x)D_k(x),\quad \{i,j,k\}=\{1,2,3\}.
\end{gathered}
$$

These are real polynomial inequalities in $x$ of degrees at most two and four, respectively, for the fixed spectrum and parameters.

Proof. On $\mathcal H_{\rm nv}$ the jumps compress to $|u_1\rangle\langle g|$ and $-|u_2\rangle\langle g|$. The sign of the second jump cancels against its adjoint in each directed trace. Thus the two directed traces for mode $j$ are exactly $a\langle u_j,\rho^bu_j\rangle$ and $c\langle u_j,\rho^ru_j\rangle$. Write $y_i=|\langle u_1,v_i\rangle|^2$; the $u_2$ row has squares $1-x_i-y_i$. The actual occupations are the corresponding $u_j$ diagonals of $\rho$. Substitution in the physical energy and joint entropy gives $\Delta=F(x)+\sum_iD_i(x)y_i$.

Choose spectral-column phases so that the $g$ row is $\sqrt x$. Every unit vector perpendicular to this row can be the $u_1$ row, because the two rows complete to a complex unitary. This also proves that every simplex point occurs, including its boundary. The Rayleigh minimum is therefore exactly the stated compression eigenvalue and is physically attained. Degenerate eigenvalues cause only redundant frames.

The compression trace is the full diagonal trace minus the $\sqrt x$ Rayleigh quotient, giving $s$. For its determinant choose a $3\times2$ orthonormal basis matrix for $(\sqrt x)^\perp$. Cauchy–Binet expands the determinant as the sum of $D_jD_k$ times the squared modulus of the complementary two-row minor. Completing the basis by $\sqrt x$ to a unitary shows, by its cofactor identities, that this squared modulus is $x_i$. This proves $d$, without requiring the $D_i$ to be positive. Finally $F I_2+M_x$ is Hermitian. Both its eigenvalues are nonnegative exactly when their sum and product are nonnegative, which gives the two tests. $F$ has degree at most two, each $D_i$ at most one, and $s,d$ at most two and three, proving the degree bounds. $\square$

On a face $x_k=0$ (an edge of this two-dimensional simplex), the compression plane is the orthogonal sum of the $k$ coordinate and the line in the other two coordinates perpendicular to $\sqrt x$. Its eigenvalues are exactly $D_k$ and $x_jD_i+x_iD_j$. Consequently the edge minimum is the minimum of the two physical quadratics $F+D_k$ and $F+x_jD_i+x_iD_j$. The attaining frames put the omitted eigenvector on $u_1$ or $u_2$, respectively, with the other two eigenvectors in the plane containing $g$ and the remaining one-particle direction.

## 228. A rational strict obstruction to spectral-boundary minimization

**Proposition 228.1 (an interior row beats every boundary row).** At $p=6$, take $t_1=33/32$, $t_2=t_1^2$, $\beta_j=6\log t_j$, and spectrum $(0,64,729)/793$ on $\mathcal H_{\rm nv}$. There is a physical interior spectral row whose deficit is strictly less than that of every physical boundary row by more than $17/5000$. The exhibited state's original deficit is nevertheless greater than $17/20$.

Proof. Here $pp'=36/5$ and the actual common coefficient satisfies

$$
\alpha\beta_2=\frac{pp'(1+t_2^6-t_2^5-t_2)}{2(t_2^6-1)},\qquad
\alpha\beta_1=\frac{\alpha\beta_2}{2}.
$$

For the rational orientation-dependent coefficients, use root vectors $R=(0,2,3)$ and $B=(0,32,243)$, whose complementary-power products have denominator $793$. For rows of squares $x,y,z=1-x-y$, define the exact shifted deficit

$$
W(x,y)=\sum_{j=1}^2\left[H_j\sum_i\lambda_iw_{ji}
-\frac{\gamma_jt_j^5}{793}(R\cdot x)(B\cdot w_j)
-\frac{\gamma_jt_j}{793}(B\cdot x)(R\cdot w_j)\right],\qquad (w_1,w_2)=(y,z).
$$

Then $\Delta=C+W$. The real matrix with rows $u_1,u_2,g$ and spectral columns

$$
V=\frac1{49}\begin{pmatrix}23&-36&24\\36&31&12\\-24&12&41\end{pmatrix}
$$

has pairwise orthonormal rows. Its $g$ row squares are $(576,144,1681)/2401$, all positive. Substitution of its squared rows gives

$$
W_{\rm int}=-\frac{15043138756190306756089657377076229048247744}{10424910094839187764311995373025617523390605},\qquad
-\frac{29}{20}<W_{\rm int}<-\frac{14429}{10000}.
$$

Six exact rational edge quadratics give the entire boundary comparison. For each omitted index $k$, let $i<j$ be the other two indices and set $x_i=s$, $x_j=1-s$. The two branches have either $y_k=1$ or $(y_i,y_j)=(1-s,s)$. Evaluate each resulting quadratic at $s=0,1/2,1$, obtaining $L,M,R_1$. Its coefficients are $a_2=2(L+R_1-2M)$, $a_1=R_1-L-a_2$, $a_0=L$. Its minimum is the smaller endpoint value, also compared with $L-a_1^2/(4a_2)$ precisely when $a_2>0$ and $0<-a_1<2a_2$. Exact substitution gives the lower bounds in the table.

| Omitted index $k$ | $y_k=1$ | $(y_i,y_j)=(1-s,s)$ |
| --- | --- | --- |
| 1 | $-1318206/10^6$ | $-1439453/10^6$ |
| 2 | $-1434748/10^6$ | $-1430889/10^6$ |
| 3 | $-1152310/10^6$ | $-981399/10^6$ |

In particular $W_{\rm boundary}\ge-2879/2000$. Theorem 227.1's edge eigenvalues show that these six branches exhaust all complex physical boundary orientations. Therefore $W_{\rm boundary}-W_{\rm int}>17/5000$. The same fixed-spectrum $C$ applies throughout. The rational formulas and comparisons are reproduced by the archived [exact replay](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/unequal-no-vacuum/replay.py).

Finally $\gamma_1+\gamma_2>3$ by rational arithmetic. The coefficient obeys $0<\alpha\le1/2$, $S(\rho)\ge0$, and $\log(1+e^{-\beta_j})\le\log2<7/10$; the last bound follows from $1+7/10+(7/10)^2/2+(7/10)^3/6>2$. Hence $C>23/10$ and $\Delta(\rho_{\rm int})>23/10-29/20=17/20$. $\square$

Thus the equal-temperature boundary-minimum method of §225 cannot simply be extended to unequal temperatures. Compactness implies that a global minimizer for this fixture has an interior row; the displayed frame need not itself be a minimizer. This fixture has rank two and strictly positive physical deficit.

## 229. Repeated spectra and a uniform positive boundary margin

Use the same $\alpha$ in every one-mode deficit $\delta_j(\tau)=E_j^{(1)}(\tau)-\alpha D_{\rm rel}(\tau\Vert G_j)$. Wu v1 Theorem 3.1 gives $\delta_j\ge0$: indeed

$$
A_p(\beta)=\frac{pp'}{\beta[\coth(r\beta/2)+\coth(b\beta/2)]}
$$

is nonincreasing on $\beta\ge0$, with value $1/2$ at zero. To check this, for $c>0$ the derivative of $\beta\coth(c\beta)$ has the sign of $\sinh(c\beta)\cosh(c\beta)-c\beta\ge0$. Thus $0<\alpha\le A_p(\beta_j)\le1/2$, and lowering the sharp one-mode coefficient preserves nonnegativity by $D_{\rm rel}\ge0$.

**Lemma 229.1 (two-temperature occupation conditioning).** A state block diagonal in occupation of either mode $j$, with other mode $i$, satisfies

$$
\Delta(\rho)\ge q\delta_i(\tau_0)+(1-q)\delta_i(\tau_1)
+\delta_j(\operatorname{diag}(q,1-q)),
$$

where $q$ is its empty-block weight and $\tau_0,\tau_1$ are its conditional other-mode densities. In $\mathcal H_{\rm nv}$, $\tau_0=P_1$ whenever $q>0$.

Proof. First condition on the second mode, writing $\rho=q\tau_0\otimes P_0+(1-q)\tau_1\otimes P_1$. Since $r+b=1$, the first-mode energy is the weighted sum of its conditional one-mode energies. Each second-mode mixed trace is bounded above by the corresponding diagonal marginal trace: for example it is

$$
q^b(1-q)^r\operatorname{Tr}(\tau_0^b Z\tau_1^r Z)
\le q^b(1-q)^r.
$$

Schatten Hölder gives the bound since $\|\tau_0^b\|_{1/b}=\|Z\tau_1^rZ\|_{1/r}=1$; the other order exchanges $r,b$. The occupations are unchanged. The exact block entropy identity is

$$
D_{\rm rel}(\rho\Vert G_i\otimes G_j)
=qD_{\rm rel}(\tau_0\Vert G_i)+(1-q)D_{\rm rel}(\tau_1\Vert G_i)
+D_{\rm rel}(\operatorname{diag}(q,1-q)\Vert G_j).
$$

Combining these facts proves the inequality. The fermionic swap $|ab\rangle\mapsto(-1)^{ab}|ba\rangle$ interchanges the two actual jumps and the two Gibbs factors, proving the other conditioning order. No-vacuum support forces the empty conditioned block onto the occupied projection of the other mode. Empty blocks are handled by continuity, without choosing a conditional density there. $\square$

**Theorem 229.2 (all-real two-temperature repeated-spectrum sign).** For every real $p>1$ and finite nonnegative temperature pair, every density on $\mathcal H_{\rm nv}$ whose three eigenvalues contain a repetition has $\Delta\ge0$, on its entire complex physical orbit.

Proof. Write $\rho=\lambda I_{\mathcal H_{\rm nv}}+(\mu-\lambda)|v\rangle\langle v|$, where $2\lambda+\mu=1$ and $\lambda,\mu\ge0$. Every positive power has the same form, with powered eigenvalues. At fixed $|\langle g,v\rangle|^2$, the $g$ power diagonals are fixed, and the actual deficit is affine in $|\langle u_1,v\rangle|^2$ and $|\langle u_2,v\rangle|^2$, whose sum is fixed. All these splits occur physically, including the endpoints. The minimum is attained with one of these two moduli zero. Then the state has a two-dimensional block on $\operatorname{span}\{g,u_i\}$ and a scalar on the remaining one-particle vector, hence is block diagonal in occupation of the other mode. Lemma 229.1 and the one-mode sign prove nonnegativity at both endpoints, and therefore throughout. The argument uses squared moduli only and includes complex $v$, rank one, the maximally mixed rank-two support, the fully scalar state and every positive rank-three spectrum with a repeated value. $\square$

**Theorem 229.3 (explicit positive margin).** Put

$$
\begin{gathered}
r_0=\min(r,b),\qquad d_j=\delta_j(P_1)=\gamma_j-\alpha\log(1+e^{-\beta_j}),\\
q_j=\left(\frac{d_j}{2U_j}\right)^{1/r_0},\qquad
m=\min\{d_1/2,d_2/2,q_1d_2,q_2d_1\}.
\end{gathered}
$$

Then $m>0$. Every physical boundary row $x_k=0$, for every spectrum on $\mathcal H_{\rm nv}$, has $\Delta\ge m$. The same margin holds on every repeated-spectrum orbit of Theorem 229.2.

Proof. Since $X_j\ge1$, $pp'\ge4$, $\alpha\le1/2$ and $\log(1+s)\le s$,

$$
d_j\ge(pp'/4-1/2)e^{-\beta_j}>0.
$$

Also $d_j\le\gamma_j$ and $U_j\ge2\gamma_j$, so $0<q_j\le1$. The combined occupation field is nonnegative. At the local sharp coefficient $\alpha_j=A_p(\beta_j)$, direct substitution gives, for $\beta_j>0$,

$$
\frac{\gamma_j(X_j-1)-\alpha_j\beta_j}{\gamma_j}
=\frac{(X_j+1)(t_j^{p-1}+t_j)-4X_j}{X_j-1}\ge0.
$$

Indeed $t_j^{p-1}+t_j\ge2\sqrt{X_j}$ makes the numerator at least $2\sqrt{X_j}(\sqrt{X_j}-1)^2$. Lowering the coefficient to $\alpha$ increases this field. At $\beta_j=0$, $H_j=0$. Thus $H_j\ge0$ in all cases.

Writing $h_2(q)=-q\log q-(1-q)\log(1-q)$, the exact diagonal one-mode formula is

$$
\delta_j(\operatorname{diag}(q,1-q))
=d_j+H_jq+\alpha h_2(q)-A_jq^b(1-q)^r-B_jq^r(1-q)^b
\ge d_j-U_jq^{r_0}.
$$

For a no-vacuum state conditioned in mode $j$, Lemma 229.1 therefore gives $\Delta\ge qd_i+\delta_j(\operatorname{diag}(q,1-q))$, after discarding only the nonnegative occupied-block conditional deficit. If $q\le q_j$, this is at least $d_j/2$. If $q\ge q_j$, use instead $\delta_j\ge0$ to obtain $q_jd_i$. Both conditioning orders consequently give the common lower bound $m$.

The two attaining edge frames from §227 have exactly these conditioning forms. Every other physical orientation of the same boundary row has at least their minimum, so also has deficit at least $m$. The repeated-spectrum proof likewise minimizes over two states of precisely these forms; its affine interpolation gives the same margin on the full repeated orbit. Nothing in this argument imposes a rank-two restriction. $\square$

**Corollary 229.4 (strictly positive trace and one quartic test).** At every physical parameter pair and fixed spectrum of Theorem 227.1,
$$
2F(x)+s(x)\ge2m>0
$$
on the entire simplex. The original sign on the fixed-spectrum orbit is equivalent to $F^2+Fs+d\ge0$ on that simplex. For distinct eigenvalues this is a quartic test on the triangle with vertices $(\lambda_i,\lambda_i^r)$ in the $(q,a)$ plane, for every real $p>1$.

Proof. The exact fields and the normalization $\sum_i\lambda_i=1$ give
$$
2F+s=2C+(H_1+H_2)(1-q)
-(A_1+A_2)a(S_b-c)-(B_1+B_2)c(S_r-a).
$$
The only quadratic term is $(U_1+U_2)ac$, with a positive coefficient. If the linear parts of $a,c$ are independent on the simplex tangent, choose a direction in which $a$ increases and $c$ decreases at unit rate. The second derivative is strictly negative, ruling out an interior minimum. If the linear parts are dependent, choose a common nonzero null direction. The trace is affine along that direction. At least one endpoint of the maximal segment through any interior point has trace no larger than its initial value. In all cases an edge attains the global minimum. Both eigenvalues of $F I_2+M_x$ on an edge are at least $m$ by physical attainment and Theorem 229.3. Their sum bounds the trace below by $2m$ throughout. A Hermitian two-dimensional matrix with positive trace has a positive larger eigenvalue, so the determinant decides the sign of the smaller eigenvalue.

For the last assertion, strict concavity of $z^r$ makes the three vertices $(\lambda_i,\lambda_i^r)$ noncollinear, including when an eigenvalue is zero. Thus $x\mapsto(q,a)$ is an affine bijection onto their triangle. At the vertices, interpolate $\lambda_i^b$ by an affine function of $(\lambda_i,\lambda_i^r)$. Averaging with $x$ gives $c$ as the same affine function of $(q,a)$. The degree bound follows from Theorem 227.1 and the affine inverse. $\square$

## 230. Explicit neighborhoods of faces and repeated spectra

**Theorem 230.1 (face strip at the same spectrum).** Define

$$
K=H_1+H_2+2(U_1+U_2)\bigl(3^{1-r}+3^{1-b}\bigr).
$$

For an actual eigenframe of any no-vacuum density, if $\sqrt{2x_k}\,K\le m$ for some $k$, then $\Delta(\rho)\ge0$.

Proof. Align the spectral phases so that the $g$ row is $\sqrt x$. If $x_k<1$, project this unit row to the coordinate plane $k=0$ and normalize. Its inner product with the original row is $\sqrt{1-x_k}$. A real rotation in the plane of these two rows maps one to the other, is the identity on its orthogonal complement, and has operator distance

$$
d=\sqrt{2-2\sqrt{1-x_k}}\le\sqrt{2x_k}
$$

from the identity. If $x_k=1$, choose any unit row in that coordinate plane and a right-angle rotation, giving $d=\sqrt2$ and the same bound. Rotate the entire eigenframe on its spectral coordinates. This constructs a physical density $\sigma$ with the same spectrum and a boundary row.

For any positive exponent $a$, telescoping the conjugation gives $\|\rho^a-\sigma^a\|_1\le2dS_a$. In particular $\|\rho-\sigma\|_1\le2d$. A traceless Hermitian difference has pairing with any projection bounded by half its trace norm, so each actual occupation changes by at most $d$. For either directed trace, telescoping its two power factors and using $\|J_j\|_\infty\le1$, $\|\rho^a\|_\infty,\|\sigma^a\|_\infty\le1$ gives a change at most $2d(S_r+S_b)$. Intrinsic entropy is identical at this fixed spectrum; the Gibbs occupation change has already been combined with the energy in $H_j$. Hence

$$
|\Delta(\rho)-\Delta(\sigma)|
\le d[H_1+H_2+2(U_1+U_2)(S_r+S_b)]\le dK,
$$

where $S_a\le3^{1-a}$ for $0<a<1$ by concavity and trace one. Theorem 229.3 gives $\Delta(\sigma)\ge m$, proving the assertion. $\square$

**Theorem 230.2 (repeated-spectrum strip, including rank loss).** For any two eigenvalues of a no-vacuum density put $\varepsilon=|\lambda_i-\lambda_j|$. The original deficit is nonnegative whenever

$$
\frac\varepsilon2(H_1+H_2)
+(U_1+U_2)\bigl[2^{1-r}\varepsilon^r+2^{1-b}\varepsilon^b\bigr]
+\alpha\bigl[h_2(\varepsilon/2)+(\varepsilon/2)\log2\bigr]\le m.
$$

Proof. Average those two eigenvalues in the actual eigenbasis, leaving the third fixed, to obtain a repeated-spectrum density $\sigma$ on the same space. The unhalved norm is $\|\rho-\sigma\|_1=\varepsilon$, so each occupation changes by at most $\varepsilon/2$. The scalar inequality $|s^a-t^a|\le|s-t|^a$ for $0<a<1$ gives

$$
\|\rho^a-\sigma^a\|_1\le2(\varepsilon/2)^a=2^{1-a}\varepsilon^a.
$$

Telescoping each directed trace, as in Theorem 230.1, bounds its change by the sum of these errors for $a=r,b$. Its two coefficients sum to $U_j$.

The eigenvalue distributions have total variation $q=\varepsilon/2$. Couple them maximally, with disagreement probability $q$. The disagreement indicator has entropy $h_2(q)$; on disagreement, given either outcome there are at most two possible values for the other, since there are three spectral coordinates. Thus both conditional entropies are at most $h_2(q)+q\log2$. Their difference is the difference of the two marginal entropies, proving $|S(\rho)-S(\sigma)|\le h_2(q)+q\log2$. This includes zero eigenvalues. Combining this with the occupation coefficients $H_j\ge0$ proves that the displayed left side bounds $|\Delta(\rho)-\Delta(\sigma)|$. Apply $\Delta(\sigma)\ge m$ from Theorem 229.3. $\square$

The constants depend on the fixed finite temperatures and fixed $p>1$, not on the spectrum, its smallest eigenvalue or the frame. They are valid for rank three as well as ranks one and two, within $\mathcal H_{\rm nv}$. Both neighborhood error bounds tend to zero at their respective loci, so they give positive-width sufficient neighborhoods at every such fixed parameter pair. They do not supply a uniform radius as temperatures or exponents escape.

## 231. Separate sources, proof scopes and outstanding sign

Jinsong Wu retains authorship of the original problem, its coefficient and the one-mode input: *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1), Theorem 3.1 and (3.54)–(3.55). Theory #463 supplies the signed density normalization; Theory #466, §§220–226, supplies the preceding support/localization results and equal-temperature no-vacuum theorem. The results in this append are `repo-derived` deductions, without an exhaustive literature-priority claim.

The supplied first local [proof](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/unequal-no-vacuum/proof.txt) supplies the exact physical compression, rational boundary obstruction and repeated-spectrum sign. The distinct supplemental local [margin proof](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/unequal-no-vacuum/uniform-margins.txt) supplies the common positive margin and the face and repeated-spectrum neighborhoods. These are two local mathematical contributions, not two independent-review approvals. The [rational replay](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/unequal-no-vacuum/replay.py) verifies the fixture, its orthogonal frame, all six complete boundary quadratics, the strict comparison and the positive original deficit. It does not by itself verify the continuum margin or repeated-spectrum theorems.

The drafting Codex editor used the native `theory-volume-template` and `codex-theory-ingest` instructions at the shared pin and reran the exact replay. Separately, the editor evaluated the rational witness using the full signed four-dimensional matrices, reproduced all six boundary minima by a separate diagonal calculation, and checked every rational lower bound printed above. The editor independently checked the supplemental derivation: the exact conditioning entropy identity, $H_j\ge0$, positivity of $d_j$ and $m$, physical face projection and its operator-distance bound, half-trace-norm occupation constants, the two scalar power errors, the three-outcome entropy constant $\log2$, and rank-three applicability. These are local editorial checks, with no claim to be the primary native independent audit. No repository mutation, ingestion, Lean run, new seat or publication was performed by this drafting task.

The native independent Codex review returned APPROVE for the attained compression, the strict boundary obstruction and the repeated-spectrum sign. It derived those claims independently from the pinned Theory revision and replayed the signed four-dimensional jump matrices. See the [review](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/unequal-no-vacuum/audit/review.txt), [independent replay](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/unequal-no-vacuum/audit/replay.py) and [exact output](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/unequal-no-vacuum/audit/replay-output.json). The drafting Codex independently checked the positive-margin and continuity estimates. The NyxID Pro review confirmed the compression and supplied the two-moment interpolation used in Corollary 229.4. The owner proved the positive trace bound from the occupation-conditioned margin.

The substantive proof targets are Theorem 227.1, Proposition 228.1, Lemma 229.1, Theorems 229.2–229.3 and Theorems 230.1–230.2. The exact reduction covers every spectrum on the fixed no-vacuum space; original sign is established for repeated spectra, all boundary rows and the two stated sufficient neighborhoods, as well as the inherited equal-temperature theorem. A general rank-three state with vacuum support is outside this family. The global distinct-spectrum unequal-temperature sign outside the proved subsets remains open, as do unrestricted signed multi-mode (3.54) and Conjecture 3.14. No Lean/kernel verification, frozen membership or official acceptance is asserted.

## 追加锚（本行以下为增补区）

## 232. A hot inverse-temperature sum with a uniform deficit margin

Use the signed CAR jumps, density support, and joint Gibbs coefficient of §227 throughout. The estimates below retain both endpoint ranks and every real $p>1$.

**Theorem 232.1 (uniform sign on the hot temperature simplex).** Every density supported on $\mathcal H_{\rm nv}$, with arbitrary complex entries, satisfies
$$
\Delta_p(\rho;\beta_1,\beta_2)\ \ge\ \frac{16387}{45000000}
\qquad\text{if }\beta_1,\beta_2\ge0,\quad \beta_1+\beta_2\le\frac45 .
$$
For every fixed spectrum and spectral row in this sector, the smaller eigenvalue and the determinant of the shifted compression in Corollary 229.4 are therefore strictly positive.

Proof. Write $r=1/p$, $b=1-r$ and $X=e^\beta$ for one mode. Expand the energy in a full eigenframe of $\rho$, using $\lambda_i$ for its eigenvalues and $J_{ik}$ for the signed jump entries. The diagonal terms use $JJ^\ast+J^\ast J=I$. For each $(i,k)$, their combined scalar and the two mixed traces give exactly
$$
\frac{|J_{ik}|^2}{2(1+X)}
  \frac{(u^r-v^r)(u^b-v^b)}{rb},\qquad u=X\lambda_i,\quad v=\lambda_k .
$$
For $u\ge v$, apply Cauchy–Schwarz to the two integrals of $t^{r-1}$ and $t^{b-1}$ over $[v,u]$. The product bounds the square of the integral of $t^{-1/2}$, which is $4(\sqrt u-\sqrt v)^2$. Interchanging the endpoints and taking the integrable zero limit gives the bound for all $u,v$. Each original mode energy therefore bounds its $p=2$ energy at the same temperature. Relative entropy is nonnegative, and the actual coefficient is at most $1/2$ by §229. Thus $\Delta_p\ge E_2-D_\beta/2$, with $D_\beta=D_{\rm rel}(\rho\Vert G_1\otimes G_2)$ for the actual pair.

At $\beta_1=\beta_2=0$ and $p=2$, the minimum for each spectrum is attained at a spectral boundary as in §225. Use the attaining occupation-conditioned density in Lemma 229.1. Its conditional state in the block of empty selected occupation is the occupied projection of the other mode. Its one-mode deficit is $d=1-\log(2)/2\ge13/20$, using $\exp(7/10)>2$ from the first four terms of its series. For its empty occupation $q$, the lemma gives
$$
\Delta_2\ \ge\ qd+1-2\sqrt{q(1-q)}-\frac{\log2-h_2(q)}2 .
$$
For $v=|1-2q|$, compare the binary relative entropy $\log2-h_2(q)$ to $1-\sqrt{1-v^2}$. Both vanish at zero. Their derivatives with respect to $v$ are $\operatorname{artanh}v$ and $v/\sqrt{1-v^2}$, respectively, with the first at most the second by integrating $1/(1-v^2)\le(1-v^2)^{-3/2}$. Continuity covers $v=1$. The tracial deficit is consequently at least $(13/20)q+(q-1/2)^2$, whose minimum on $[0,1]$ is $351/1600$.

To control the thermal change at $p=2$, write $t=\beta/2$, $z=\operatorname{Tr}(\rho JJ^\ast)$ and $T=\operatorname{Tr}(\rho^{1/2}J\rho^{1/2}J^\ast)\ge0$ in one mode. Its energy is
$$
1+\tanh(t)(2z-1)-2\operatorname{sech}(t)T .
$$
The mode change of $D_\beta$ from its tracial value is $\log\cosh(t)+2t(z-1/2)$. Hence the change in $E_2-D_\beta/2$ from this mode is
$$
(2\tanh t-t)(z-1/2)+2(1-\operatorname{sech}t)T-\tfrac12\log\cosh t .
$$
On $[0,2/5]$, the differential identity for $\tanh$ gives $t-t^3/3\le\tanh t\le t$. Inserting the lower bound into $1-\tanh^2t$ gives $\tanh t\le t-t^3/3+2t^5/15$ after integration. This also gives an upper bound on $\log\cosh t$ by integrating once more. Since $2\tanh t-t\ge0$, the displayed change is at least $-L(t)$, where
$$
L(t)=\frac t2+\frac{t^2}4-\frac{t^3}3-\frac{t^4}{24}+\frac{2t^5}{15}+\frac{t^6}{90}.
$$
Here $L'(t)\ge1/2-t^2-t^3/6>0$. For $t_1+t_2\le2/5$, increase one argument to reach equality. Writing the arguments as $1/5+s,1/5-s$ gives
$$
L(t_1)+L(t_2)\le L(2/5)=\frac{153992}{703125},
\qquad
L(1/5+s)+L(1/5-s)=\frac{603619}{2812500}+\frac{191s^2}{1875}+\frac{59s^4}{300}+\frac{s^6}{45}.
$$
The positive margin is $351/1600-153992/703125=16387/45000000$. The attained fixed-row minimum in Theorem 227.1 transfers it to both compressed eigenvalues and hence to their product. $\square$

## 233. Marginal and spectral readouts of the same physical deficit

**Theorem 233.1 (exact recovery from marginal and spectral readouts).** Both full qubit marginals, the purity $m_2=\operatorname{Tr}\rho^2$, and the determinant of $\rho$ on the fixed three-dimensional space $\mathcal H_{\rm nv}$ determine the original deficit of §227 for all its parameters. The two single-mode CAR restrictions supply the same data on this support. The determinant is determined by the expectation of a three-copy observable with the third moment $m_3=\operatorname{Tr}\rho^3$ together and the swap expectation $m_2$.

Proof. In the basis $u_1,u_2,g$, the two empty probabilities give the first two diagonal entries, and trace one gives the third. The marginal off-diagonals give the $u_j,g$ coherences. In the CAR restrictions $J_1$ and $J_2$ read those same coherences with the known sign from §227. Purity supplies the remaining squared modulus $|\rho_{12}|^2$, by subtracting all diagonal squares and twice the two known coherence squares. This determines every diagonal of $\rho^2$. The trace, purity and determinant give the characteristic polynomial
$$
z^3-z^2+\tfrac12(1-m_2)z-\det\rho.
$$
For each power $a\in(0,1)$, interpolate $z^a$ on the distinct eigenvalues by a polynomial of degree at most two. Its three diagonals are computable from the identity, $\rho$ and $\rho^2$. This interpolation also covers zero and repeated eigenvalues. Each directed jump term in §227 is a product of two such diagonals, and the intrinsic entropy is determined by the spectrum. The occupation probabilities determine the rest of the Gibbs entropy. Equivalently, for $s>0$ the diagonal resolvent has numerator $(s+\rho_{ii})(s+\rho_{jj})-|\rho_{ij}|^2$ for the complementary indices, over the known $\det(sI+\rho)$.

The swap $S$ on two copies satisfies $\operatorname{Tr}(S\rho^{\otimes2})=m_2$, and the Hermitian part $(C+C^\ast)/2$ of the three-cycle on three copies similarly has expectation $m_3$. Newton's identity gives $\det\rho=(1-3m_2+2m_3)/6$. These are bounded observables on full copies, and the formulas concern their expectations. $\square$

**Proposition 233.2 (missing readouts give distinct deficits).** The two occupations with the full spectrum can give distinct deficits. Each full marginal is necessary for a universal recovery rule even given the other full marginal and the spectrum. Both full marginals with only purity, or with only determinant, can also give distinct deficits.

Proof. For occupations and spectrum, take $p=2$, $\beta=(0,\log4)$, all three diagonal entries $1/3$ and a single real coherence $1/3$ on $u_1,g$ or on $u_2,g$. Both spectra are $(0,1/3,2/3)$. The directed products for the paired mode and other mode are $1/6,\sqrt2/6$, respectively. The two coefficients $A_j+B_j$ are $2,8/5$. The first state's deficit exceeds the second by $(\sqrt2-1)/15$.

To keep one full marginal, compare either of those two states to the same diagonal with its sole real coherence $1/3$ on $u_1,u_2$. The latter state has the same spectrum and both marginal off-diagonals vanish. Comparing it to the state paired on $u_j,g$ leaves the other mode's full marginal unchanged. At $p=2$, $eta=(0,0)$, the respective energies of the $u_1,u_2$ and $u_j,g$ states are $2-2\sqrt2/3$ and $5/3-\sqrt2/3$, so the second deficit exceeds the first by $(\sqrt2-1)/3$.

For purity, set all diagonals to $1/3$, put each $u_j,g$ coherence at $1/6$, and choose $u_1,u_2$ coherence $+1/6$ or $-1/6$. Call the states $\rho_+$ and $\rho_-$, respectively. They have the same marginals and purity $1/2$, and their spectra are $(2/3,1/6,1/6)$ and $(0,1/2,1/2)$. Every diagonal of the square root equals one third of its trace in each state, since each exceptional spectral vector has constant modulus. At $p=2,\beta=(0,0)$ the energy difference in the order minus versus plus is $8/27$, and the entropy difference is $(4/3)\log2-\log3$. Thus the deficit difference is $8/27+(2/3)\log2-(1/2)\log3>0$, using $\log3<2\log2$ and $\log2<7/10$.

For determinant, take the plane of $u_1,u_2$, with diagonal $(1/2,1/2)$ and either zero coherence or coherence $1/4$. Both states have equal marginals and zero determinant on $\mathcal H_{\rm nv}$. All mixed traces vanish as the $g$ power diagonals are zero. At $p=2,\beta=(0,0)$ the deficit difference is $(\log2-h_2(1/4))/2>0$ in the order incoherent versus coherent. $\square$

## 234. The same marginal fiber in single-copy and collective testing

**Theorem 234.1 (matched marginal testing and the collective parity exponent).** For the equal-purity pair $\rho_\pm$ in Proposition 233.2 with equal priors, adaptive classical selection and retention of either one-mode marginal per independent copy has error $1/2$. The optimal single-copy joint error is $1/3$ and is attained by a total-parity-preserving effect. The optimal equal-prior error on $N$ full independent copies is of order $(7/9)^N$ and its exponent is $\log(9/7)$, including under the requirement that the POVM commute with total parity.

Proof. Each mode restriction agrees for both labels, so conditioning on any earlier outcome and on the chosen mode gives identical conditional transcript laws. The induction holds for randomized choices and for retaining the resulting one-mode registers for subsequent joint processing. The labels have the same purity and the same two-outcome swap law on fresh pairs measured separately. The full difference is $(|u_1\rangle\langle u_2|+|u_2\rangle\langle u_1|)/3$, with eigenvalues $\pm1/3$ and zero. Its positive and negative eigenspaces lie in one-particle parity, so the Helstrom effect yields the stated joint error. The third moments differ, giving outcome-one probabilities $29/54$ and $1/2$ for the Hermitian three-cycle observable, whose remaining eigenvalue is $-1/2$.

For the collective exponent, set $v_+=(1,1,1)/\sqrt3$ and $v_-=(1,1,-1)/\sqrt3$ in the given basis. The states are $\rho_+=I/6+|v_+\rangle\langle v_+|/2$ and $\rho_-=(I-|v_-\rangle\langle v_-|)/2$. The squared overlap of the two special vectors is $1/9$, giving the quantum Chernoff moment
$$
M(s)=\operatorname{Tr}(\rho_+^s\rho_-^{1-s})
  =\frac49(4/3)^s+\frac59(1/3)^s,\qquad 0\le s\le1 ,
$$
with exponent zero interpreted as the actual support projection. The moment is strictly convex and $M'(1)<0$ by $4^{16}<3^{21}$. Its minimum is $7/9$ at $s=1$. The quantum Chernoff theorem now bounds the error exponent above by $\log(9/7)$ even for unrestricted joint effects. [Achievability and theorem](https://arxiv.org/abs/quant-ph/0610027) · [Converse](https://arxiv.org/abs/quant-ph/0607216)

Let $\Pi=\operatorname{diag}(-1,-1,1)$, $P_A=I-|v_-\rangle\langle v_-|$, and $P_B=\Pi P_A\Pi=I-|v_+\rangle\langle v_+|$. On $N$ copies, project onto the sum of the ranges of $P_A^{\otimes N}$ and $P_B^{\otimes N}$. Call this effect $Q_N$. It commutes with $\Pi^{\otimes N}$ because parity switches the two ranges. It is always accepted under $\rho_-^{\otimes N}$. The two single-copy planes share $w=(1,-1,0)/\sqrt2$. In $w^\perp$ their remaining unit generators are $(1,1,2)/\sqrt6$ and $(1,1,-2)/\sqrt6$, with overlap of modulus $1/3$. In the tensor sector where exactly $k$ specified positions lie in $w^\perp$, the ranges on that sector are lines with overlap $3^{-k}$ in modulus. For $k\ge1$, the sum of the two line projections has smallest eigenvalue $1-3^{-k}\ge2/3$ on the range of their join. For $k=0$ it is twice the common projection. This proves $Q_N\le\frac32(P_A^{\otimes N}+P_B^{\otimes N})$. Extension by zero on basis sectors with vacuum in any copy keeps the commutation and inequality.

Finally $\operatorname{Tr}(\rho_+P_A)=7/9$ and $\operatorname{Tr}(\rho_+P_B)=1/3$. The parity-preserving test that assigns the minus label on $Q_N$ has error at most $\frac34[(7/9)^N+(1/3)^N]$. The collective audit also gives a direct lower bound on the finite-copy risk. For densities $A,B$ with eigenvalues $\lambda_i,\mu_j$ and eigenbases $e_i,f_j$, split $\langle e_i,f_j\rangle$ into the contributions from any minus effect $T$ and from $I-T$. Squaring and using $\min(\lambda_i,\mu_j)\le\lambda_i,\mu_j$, followed by $T^2\le T$ and $(I-T)^2\le I-T$, gives
$$
\sum_{i,j}\min(\lambda_i,\mu_j)|\langle e_i,f_j\rangle|^2
  \le 2\operatorname{Tr}(AT)+2\operatorname{Tr}(B(I-T))=4R(T).
$$
For $A=\rho_+^{\otimes N}$ and $B=\rho_-^{\otimes N}$, the diagonal weights of $P_A$ in the eigenbasis of $\rho_+$ are $8/9,1,1/9$, in the order $v_+,w,(1,1,-2)/\sqrt6$. The nonzero eigenvalues of $B$ all equal $2^{-N}$. Counting the $k$ factors along $v_+$ shows that the sum on the left is
$$
\sum_{k=0}^N\binom Nk(8/9)^k(10/9)^{N-k}
  \min\{(2/3)^k(1/6)^{N-k},2^{-N}\}
  =(7/9)^N\,\mathbb E\min\{1,3^N/4^{K_N}\},
$$
where $K_N$ is binomial with parameters $N,16/21$. Since $16/21<\log3/\log4$, the expectation tends to one by the law of large numbers. This supplies the matching order of the risk for unrestricted and total-parity-preserving effects. The same sector projections give an exact finite attained risk, recorded in the collective review. The signed matrix inputs here allow coherence between different parity subspaces, and the displayed attaining effects commute with the total parity. $\square$

## 235. Sources and scope of the new deductions

Wu v1 supplies (3.54), its coefficient and the sharp one-mode inequality. The temperature-sum theorem uses the signed normalization in §227 and the attained tracial boundary conditioning in §§225 and 229. The thermal sector and the statistical transfer are repository-derived. General unequal-temperature interior positivity beyond the proved sectors remains open. Blueprint and Lean coverage are pending. [Wu v1](https://arxiv.org/html/2610.33686v1#S3.E54) · [Preceding Theory #467](https://github.com/the-omega-institute/trureturing-source-theories/pull/467)

Three native Codex audits approved the thermal bound, the reconstruction and its strict witnesses, and the collective parity exponent, respectively. The first checked the signed spectral expansion and the rational temperature inequality. The second supplied the exact witnesses for omitting either marginal and checked the permutation readout and single-copy effect. The third independently checked the quantum Chernoff moment and the tensor support projection. [Thermal proof](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/unequal-no-vacuum/hot-sum-and-readouts/hot-sum-proof.txt) · [Thermal audit](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/unequal-no-vacuum/hot-sum-and-readouts/hot-sum/review.txt) · [Readout proof](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/unequal-no-vacuum/hot-sum-and-readouts/marginal-readout.txt) · [Readout audit](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/unequal-no-vacuum/hot-sum-and-readouts/readout/review.txt) · [Collective proof](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/unequal-no-vacuum/hot-sum-and-readouts/marginal-collective-testing.txt) · [Collective audit](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/unequal-no-vacuum/hot-sum-and-readouts/collective/review.txt)

## 追加锚（本行以下为增补区）

## 236. Notation correction to Proposition 233.2

The comparison that omits one full marginal uses $p=2$ and the tracial pair $\beta=(0,0)$. This is the temperature indicated by the malformed symbol in the second proof paragraph of Proposition 233.2. At these parameters the $u_1,u_2$ coherence state and the $u_j,g$ coherence state have energies $2-2\sqrt{2}/3$ and $5/3-\sqrt{2}/3$, respectively. Their spectra and occupations agree, so the second state's deficit exceeds the first by $(\sqrt{2}-1)/3$.

## 追加锚（本行以下为增补区）

## 237. Chernoff parameter at a newly positive eigenvalue

Use the densities $\rho_+,\rho_-$ of §234 on the fixed no-vacuum space, and put $A_\varepsilon=(1-\varepsilon)\rho_++\varepsilon I_3/3$ and $B_\varepsilon=(1-\varepsilon)\rho_-+\varepsilon I_3/3$. For $0<\varepsilon<1$ both are faithful on this three-dimensional space. The two one-mode marginals still agree between labels. Their common purity is $(1-\varepsilon)^2/2+(2\varepsilon-\varepsilon^2)/3$.

**Theorem 237.1 (fixed-parameter Chernoff expansion).** Let $C_\varepsilon$ be the unrestricted equal-prior Chernoff exponent at fixed $\varepsilon$. Write
$$
m=\frac79,\qquad h=\frac29,\qquad
\tau=\log3-\frac{16}{21}\log4>0,\qquad
g=m\tau,\qquad L=\log(3/\varepsilon).
$$
If $s_\varepsilon$ minimizes the Chernoff moment, then, as $\varepsilon\downarrow0$,
$$
L(1-s_\varepsilon)=\log L+\log(h/g)+o(1),\qquad
C_\varepsilon=-\log m-\frac{\tau}{L}\bigl[\log L+\log(h/g)+1\bigr]+o(L^{-1}).
$$

Proof. Use $a=(2-\varepsilon)/3,b=(1+\varepsilon)/6,c=(3-\varepsilon)/6,d=\varepsilon/3$. The spectral overlap weights in the order $(a,b)$ by $(c,d)$ are
$$
\begin{pmatrix}8/9&1/9\\10/9&8/9\end{pmatrix},
$$
since the exceptional directions have squared overlap $1/9$ and the complementary spectral projections have rank two. Put $t=1-s$. The moment is $A(t)+e^{-Lt}B(t)$, where
$$
A(t)=c^t[(8/9)a^{1-t}+(10/9)b^{1-t}],\qquad
B(t)=(1/9)a^{1-t}+(8/9)b^{1-t}.
$$
These two functions and their first two derivatives approach the $\varepsilon=0$ coefficients uniformly to order $O(\varepsilon)$ for $0\le t\le1$. The limiting values at zero are $A(0)=m$, $B(0)=h$, and $A'(0)=[5\log3-16\log(4/3)]/27=g$. Its strict sign follows from $4^{16}<3^{21}$. Convexity gives $A'(t)\ge g/2$ for all sufficiently small $\varepsilon$.

Comparison with $t=\log L/L$ confines every minimizer to $t=O(\log L/L)$. The derivative at zero is negative for large $L$ and the derivative at one is positive, so the strictly convex moment has a unique interior minimizer. Its stationarity equation is
$$
Lt_\varepsilon=\log L+
\log\!\left(\frac{B(t_\varepsilon)-B'(t_\varepsilon)/L}{A'(t_\varepsilon)}\right).
$$
It yields $Lt_\varepsilon=\log L+\log(h/g)+o(1)$ and $e^{-Lt_\varepsilon}B(t_\varepsilon)=g/L+o(L^{-1})$. Taylor expansion of $A$ gives the minimum $m+(g/L)[\log L+\log(h/g)+1]+o(L^{-1})$. Taking the negative logarithm proves the claim by the quantum Chernoff theorem. [Chernoff theorem](https://arxiv.org/abs/quant-ph/0610027) · [Converse](https://arxiv.org/abs/quant-ph/0607216)

## 238. Binary projection with finitely many alternative spectral layers

**Lemma 238.1 (finite-layer projection).** Let $A=\sum_i a_i P_i$ and $B=\sum_j b_jQ_j$ be finite-dimensional density matrices. Use positive $B$ layers to form $B'=\sum_{j\in I} b_jQ_j$, with $J=|I|\ge1$. For these decompositions set $\mathcal L(A,B)=\sum_{i,j}\min(a_i,b_j)\operatorname{Tr}(P_iQ_j)$, and define $\mathcal L(A,B')$ by keeping the selected $j$. With the decision for $B$ on effect $T$ and equal-prior risk $R(T)$, there is a binary projection satisfying
$$
\frac14\mathcal L(A,B)\ \le\ \inf_T R(T)\ \le\ R(T_{\rm proj})\
\le\frac12\left[(1+16J)\mathcal L(A,B')+\operatorname{Tr}(B-B')\right].
$$

Proof. For each pair of eigenvectors split their inner product into the matrix elements of $T$ and of $I-T$. Bound the squared sum by twice the sum of the two squares. Weight each first square by its $A$ eigenvalue and each second by its $B$ eigenvalue, both of which dominate their minimum. Sum and apply $T^2\le T$ and $(I-T)^2\le I-T$ to obtain the left inequality.

For $j\in I$, put $F_j=1_{(b_j,\infty)}(A)$ and let $R_j$ project onto the spectral subspace of $Q_j F_j Q_j$ inside $\operatorname{ran}Q_j$ with eigenvalues at most $\delta=1/(16J)$. On the orthogonal direct sum of the $V_j=\operatorname{ran}R_j$ define $U(v_j)=\sum_j(I-F_j)v_j$. This map differs from the isometric addition map by norm at most $\sqrt{J\delta}=1/4$. Hence $U^\ast U\ge(9/16)I$ and the range projection $T_{\rm proj}$ is bounded above by $(16/9)UU^\ast$. The $A$ cost satisfies
$$
\operatorname{Tr}(AT_{\rm proj})
\le \tfrac{16}{9}\sum_{j\in I}\operatorname{Tr}\bigl(A(I-F_j)Q_j(I-F_j)\bigr)
=\tfrac{16}{9}\sum_{j\in I,\ i:\,a_i\le b_j}a_i\operatorname{Tr}(P_iQ_j).
$$
For each unit basis vector $v\in V_j$, the squared projection error onto $\operatorname{ran}U$ is at most $\|F_jv\|^2$, since $(I-F_j)v\in\operatorname{ran}U$. The removed dimension is at most $\delta^{-1}\operatorname{Tr}(Q_jF_j)$. Summing over a basis of $\operatorname{ran}Q_j$ bounds the $j$th unweighted miss by $(1+16J)\operatorname{Tr}(Q_jF_j)$. The discarded layers cost at most their trace. Together these estimates give the right inequality.

The unrestricted optimal measurement also has dimension-free risk between $\mathcal L(A,B)/4$ and $\mathcal L(A,B)$ by Cheng and Liu's harmonic-mean theorem. Lemma 238.1 gives a direct alternative projection after a specified truncation of $B$. [Cheng–Liu, arXiv:2606.06246v1, equations (59) and (65)](https://arxiv.org/html/2606.06246v1#S4.Thmshadetheorem1)

## 239. Integer powers in the joint copy-number and eigenvalue limit

**Theorem 239.1 (sharp joint risk and critical drift).** With the same density matrices, set $\varepsilon_N=e^{-\sigma N}$ for fixed $\sigma>0$ and let $e_N$ be their optimal unrestricted equal-prior risk on $N$ copies. Then
$$
e_N=\Theta_\sigma\!\left((7/9)^N N^{\lfloor\tau/\sigma\rfloor}\right).
$$
The order is attained by the projection in Lemma 238.1. At $\sigma=\tau/k$ with $k\ge1$, the leading coefficient of the spectral overlap $\mathcal L$ has a factor $1/2$. If instead $\sqrt N(\sigma_N-\tau/k)\to z\in\mathbb R$, that factor is $\Phi(-kz/(\log4\sqrt{p_0(1-p_0)}))$ where $p_0=16/21$ and $\Phi$ is the standard normal CDF. The bounds apply to the physical binary test of the two density matrices. Their marginal and purity equality, and the error $1/2$ under adaptive one-mode retention, hold at each $N$.

Proof. Write $P=I-|v_-\rangle\langle v_-|$ and $D=|v_-\rangle\langle v_-|$. The spectral projection of $B_\varepsilon^{\otimes N}$ for eigenvalue $\mu_j=c^{N-j}d^j$ sums over placements of exactly $j$ copies of $D$. Let $m_\varepsilon=\operatorname{Tr}A_\varepsilon P$, $h_\varepsilon=\operatorname{Tr}A_\varepsilon D$, $p_\varepsilon=(8a/9)/m_\varepsilon$, and $q_\varepsilon=(a/9)/h_\varepsilon$. By weighting each placement with the eigenvalues of $A_\varepsilon^{\otimes N}$ and using the overlap table in §237, the exact contribution from this layer is
$$
\mathcal L_{N,j}=\binom Nj m_\varepsilon^{N-j}h_\varepsilon^j
\mathbb E\min\!\left(1,\frac{\mu_j}{a^K b^{N-K}}\right),\qquad
K\ \sim\ \operatorname{Bin}(N-j,p_\varepsilon)+\operatorname{Bin}(j,q_\varepsilon)
$$
with independent summands. This identity follows from tensoring the two-column spectral overlap table. It also handles equal eigenvalues after collecting their weights.

At $\varepsilon_N=e^{-\sigma_N N}$ with $\sigma_N$ bounded below by a positive constant, for fixed $j$ the factor outside the expectation is asymptotic to $(7/9)^N N^j(2/7)^j/j!$. Since $p_\varepsilon=p_0+O(\varepsilon)$, the log ratio in the expectation has the uniform expansion
$$
N(\tau-j\sigma_N)-(K-Np_0)\log4+j\log(2/3)+O(N\varepsilon).
$$
For fixed $\sigma$, concentration makes the expectation tend to one when $j\sigma<\tau$. When $j\sigma>\tau$, it is exponentially small by a bounded-Bernoulli tail estimate and the uniformly negative log ratio on the complement of that tail. For $j\sigma=\tau$, use the central limit theorem on $(K-Np_0)/\sqrt N$. Replacing the $N-j$ common-slot Bernoulli variables by ones of parameter $p_0$ changes the joint law by at most $O(N\varepsilon)$. The fixed $j$ rare slots do not affect the centered limit. Splitting on the two sides at distance $\eta\sqrt N$ from the log-ratio threshold, then sending $\eta$ to zero, gives limit $1/2$. Under the specified drift, the threshold is shifted by $-jz/\log4$ on this normalized scale and gives the stated $\Phi$ value.

Retain the layers $0\le j\le M$ for a fixed integer $M$ with $(M+1)\inf_N\sigma_N>\log(9/7)$, increasing it if needed to cover $k=\lfloor\tau/\sigma\rfloor$. The union bound on $M+1$ rare positions gives discarded $B$ trace at most $\binom{N}{M+1}d^{M+1}=o((7/9)^N)$. Each discarded overlap contribution is bounded by its corresponding $B$ trace. The $j=0$ layer alone has order $(7/9)^N$. Thus the layer formula with this finite cutoff gives a constant-factor estimate of the optimal risk for every such sequence. At fixed $\sigma$ its leading layer is $j=k$, with coefficient $(2/7)^k/k!$ in $\mathcal L$, including the additional factor $1/2$ at threshold. Lemma 238.1 gives the claimed matching quantum order. The marginal experiment has identical retained states conditional on the selection of either mode in each copy, so the adaptive error follows as in §234.

**Corollary 239.2 (polynomial loss in the moving Chernoff bound).** For fixed $\sigma>0$ the true quantum risk divided by $\exp[-N C_{\varepsilon_N}]$ is of order
$$
N^{\lfloor\tau/\sigma\rfloor-\tau/\sigma}.
$$
Indeed Theorem 237.1 with $L=\sigma N+\log3$ gives $\exp[-N C_{\varepsilon_N}]=\Theta_\sigma((7/9)^N N^{\tau/\sigma})$, while Theorem 239.1 supplies the finite-copy risk.

## 240. Opening the same spectral direction by a loop phase

**Theorem 240.1 (phase opening on the fixed marginal and purity fiber).** In the ordered basis $(u_1,u_2,g)$ put
$$
R(\phi)=\frac16\begin{pmatrix}2&e^{i\phi}&1\\ e^{-i\phi}&2&1\\1&1&2\end{pmatrix}.
$$
The two signed single-mode restrictions, the purity, and the absolute values of all matrix entries are constant in $\phi$. The states $R(0)$ and $R(\pi)$ are the pair in §234. In the comparison of $R(0)$ to $R(\pi+\delta)$, the Chernoff expansion is that of Theorem 237.1 with $L=\log(54/\delta^2)+O(\delta^2)$. If $\delta_N=e^{-\sigma N}$ for fixed $\sigma>0$, the optimal unrestricted equal-prior risk is
$$
\Theta_\sigma\!\left((7/9)^N N^{\lfloor\tau/(2\sigma)\rfloor}\right).
$$
The same binary projection after the spectral truncation attains this order. The overlap has the half-normal probability factor $1/2$ at $2k\sigma=\tau$ for integers $k\ge1$. If $\sqrt N(\sigma_N-\tau/(2k))\to z$, the overlap factor is $\Phi(-2kz/(\log4\sqrt{p_0(1-p_0)}))$.

Proof. The only changing entry joins $u_1,u_2$, so it disappears in either one-mode reduction. The eigenvalues are $[1+\cos((\phi+2\pi j)/3)]/3$ for $j=0,1,2$. To see this, the cubic for $6R-2I$ is $x^3-3x-2\cos\phi$ and the stated roots follow by the triple-angle formula. It follows that the states are positive. Directly $\operatorname{Tr}R(\phi)^2=1/2$. For small nonzero $\delta$ the eigenvalue that opens is
$$
d_\delta=(1-\cos(\delta/3))/3=\delta^2/54+O(\delta^4).
$$
Its unit eigenvector is $v_\delta=(e^{i\delta/3},e^{-i\delta/3},-1)/\sqrt3$, whose squared overlap with $v_+$ is $(2\cos(\delta/3)-1)^2/9$. The two common eigenvalues are $1/2+O(|\delta|)$. In the exact Chernoff moment separate the term with factor $d_\delta^t$ for $t=1-s$. The gapped spectral sum and the coefficient of this rare term, with their first two $t$ derivatives, approach the functions in §237 to order $O(|\delta|)$ on $[0,1]$. This follows by summing the orthogonal projections of the two gapped eigenvalues and comparing their scalar factors to those at $1/2$. The sum of those projections is $I-|v_\delta\rangle\langle v_\delta|$. The stationarity and localization argument from §237 therefore applies unchanged, since $|\delta|=o(L^{-1})$.

For the simultaneous limit, set both common eigenvalues of $R(\pi+\delta)$ equal to $c_\delta=(1-d_\delta)/2$ and retain all its eigenvectors. Call the resulting density $\widetilde R_\delta$. Spectral comparison gives $(1-C|\delta|)\widetilde R_\delta\le R(\pi+\delta)\le(1+C|\delta|)\widetilde R_\delta$ for small $\delta$ and an absolute $C$. Tensoring the inequalities shows that the true risk and the risk of the flattened pair are within factors $1+o(1)$ whenever $N|\delta_N|\to0$, since the null is the same and each alternative error is linear in the alternative. For the flattened pair the proof of §239 applies with column overlap $|\langle v_+,v_\delta\rangle|^2=1/9+O(\delta^2)$ and $\log d_\delta=-2\sigma_N N-\log54+O(\delta^2)$. The error terms are uniform in the count $K$. The constant $j\log(2/3)$ in the log ratio for the mixing path becomes $-j\log27$, which does not enter the normalized central limit. The layer cutoff and all estimates in §239 then give the asserted risk and overlap factors.

**Corollary 240.2 (leading exponent under total parity).** For either opening, every sequence of opening parameters tending to zero has limiting equal-prior per-copy exponent $\log(9/7)$ even under total-parity-preserving effects.

Proof. For the lower bound on the risk, keep the layer with no rare roots and apply the spectral-overlap lower bound. On the mixing path that layer has mass $m_\varepsilon^N$ times a tilted expectation tending to one. Its log ratio divided by $N$ tends in probability to $\tau>0$, because the common-slot tilted frequency tends to $16/21$. For the phase path the same argument applies to the flattened state, and the spectral comparison contributes only a factor $e^{o(N)}$ for every $\delta_N\to0$. These bounds give the upper bound $\log(9/7)$ on the exponent.

For the matching test, fix a block length $\ell$ and apply the total-parity-preserving support projection of §234 separately on $\lfloor N/\ell\rfloor$ blocks. Denote the zero-parameter probability of the minus outcome under the plus state by $\alpha_\ell$. Under the minus state it is one, while $\alpha_\ell\le(3/2)[(7/9)^\ell+(1/3)^\ell]$. For each fixed $\ell$ the two block probabilities converge to their zero-parameter values along either path. For any fixed $s$ with $0<s<1$, the binary classical Chernoff moment tends to $\alpha_\ell^s$. Classical decoding of the block outcomes therefore achieves the exponent $-s\log(\alpha_\ell)/\ell$ in the limit. Take $s\uparrow1$ and then $\ell\to\infty$. The block effects commute with block parity, so the entire test commutes with total parity.

## 241. Sources, replays, and scope

The matrix pair and its zero-eigenvalue parity test come from §§233–234. The moving-eigenvalue proofs give the unrestricted polynomial order and the total-parity leading exponent for the mixing and loop-phase paths. The total-parity polynomial order and fixed-parameter opening correction remain open here. Cheng and Liu's 2026 result supplies the stronger unrestricted one-shot constants. The finite-layer construction, evaluated joint limit, and critical drift are repository-derived. [Cheng–Liu v1](https://arxiv.org/abs/2606.06246v1)

The fixed-parameter audit approved Theorem 237.1 and supplied the loop-phase opening and the block test for the leading parity exponent. The independent joint investigation derived the same polynomial order with a separate spectral filter and replay. A further native Codex audit approved the direct finite-layer construction and the joint asymptotic. The Pro seat located the dimension-free Cheng–Liu comparison, which was checked in the original v1 text. [Fixed-parameter audit](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/unequal-no-vacuum/joint-support/opening-audit/review.txt) · [Joint derivation](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/unequal-no-vacuum/joint-support/joint-audit/review.txt) · [Joint proof audit](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/unequal-no-vacuum/joint-support/joint-proof-audit/review.txt) · [Local exact replay](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/unequal-no-vacuum/joint-support/replay.py)

## 追加锚（本行以下为增补区）

## 242. Count cutoffs in the two parity orientations

Retain the no-vacuum qutrit and the two opening paths of §§237 and 240. Write $m=7/9$, $C=-\log m$, $p_0=16/21$, and $\tau=\log3-p_0\log4$. In the phase path conjugate both states by $D_\delta^\ast$ with $D_\delta=\operatorname{diag}(e^{i\delta/3},e^{-i\delta/3},1)$. This diagonal change of coordinates commutes with parity. It puts the rare line and its parity image at the fixed lines $v_-$ and $v_+$ from §234. Write $A,B$ for the resulting $N$-copy states, $S=\Pi^{\otimes N}$ for total parity, and $A'=SAS$. A spectral layer $Q_\nu$ of $B$ has weight $\mu_\nu$ and parity image $Q'_\nu=SQ_\nu S$. One may keep separate orthogonal tensor count layers when their eigenvalues coincide. The null has one-slot high line $u$, high eigenvalue $a$, and two equal low eigenvalues $b$. Its parity image has high line $\Pi u$ with $|\langle u,\Pi u\rangle|=1/3$. The null count-$n$ eigenvalue is $\lambda_n=a^n b^{N-n}$. All estimates below use positive openings sufficiently close to the original pair.

**Lemma 242.1 (even cutoffs with two orientation bounds).** Fix $2/3<q_0<q_*<p_0$ and retain alternative layers whose rare count is at most $M\le \rho N$ for a sufficiently small fixed $\rho>0$. For a retained layer let $F_\nu$ be the null high-count projection at the first threshold $n_\nu$ with $\lambda_{n_\nu}>\mu_\nu$, increased if necessary to $\lceil q_*N\rceil$. Write $F'_\nu=SF_\nu S$, $G_\nu=F_\nu\vee F'_\nu$, $X_\nu=I-F_\nu$, and $\theta_\nu=\lambda_{n_\nu}$. Then $G_\nu$ is even. For some $c>0$, uniformly in the retained layers and all sufficiently small openings,
$$
\begin{aligned}
\operatorname{Tr}\bigl[A(I-G_\nu)Q_\nu(I-G_\nu)\bigr]
 &\le 2\operatorname{Tr}(AX_\nu Q_\nu)+O(e^{-cN}\operatorname{Tr}(AQ_\nu))+O(e^{-DN}),\\
\operatorname{Tr}\bigl[A(I-G_\nu)Q'_\nu(I-G_\nu)\bigr]
 &\le 2\operatorname{Tr}(AQ'_\nu)+O(e^{-cN}\operatorname{Tr}(AQ_\nu))+O(e^{-DN}),\\
\mu_\nu\operatorname{Tr}(Q_\nu G_\nu)
 &\le 2\mu_\nu\operatorname{Tr}(Q_\nu F_\nu)+O(e^{-DN}).
\end{aligned}
$$
Here any desired fixed $D>0$ is allowed by reducing the admissible opening.

Proof. For high-line projections $P,P'$ onto $u,\Pi u$, and their corresponding tensor count cutoffs $E_1,E_2$ at fractions $q_1,q_2$, respectively, insertion of their exponential count weights gives
$$
\|E_1E_2\|\le
 e^{-t(q_1+q_2)N/2}\|e^{tP/2}e^{tP'/2}\|^N,\qquad t>0 .
$$
The logarithm of the one-slot norm is $2t/3+O(t^2)$ since the largest eigenvalue of $P+P'$ is $4/3$. Thus the angle between $F_\nu$ and $F'_\nu$ is exponentially small uniformly in $\nu$. The same holds for $F_0$ and $F'_\nu$ where $F_0$ is the null cutoff at fraction $q_0$. The addition map on the two high-count spaces has Gram lower bound $1-\|F_\nu F'_\nu\|$. Its range projection consequently obeys $G_\nu\le2(F_\nu+F'_\nu)$ for large $N$.

In the mixing path, $F'_\nu Q_\nu$ and $F_\nu Q'_\nu$ vanish because their high-line count would have to be at once at most $M$ and at least $q_*N$. In the rotated phase path, the high lines of the cross orientations are within $O(|\delta|)$ of the respective rare lines. Expand both coarse count projections by selected positions. At least $\lceil q_*N\rceil-M$ slots in each product pair a high line with the orthogonal complement of its nearby rare line. Its total norm is bounded by $4^N(O(|\delta|))^{\lceil q_*N\rceil-M}$, even for a finer subprojection of a count layer. This gives arbitrarily fast exponential decay at small fixed $|\delta|$ and also bounds the Hilbert–Schmidt norms after a factor at most $3^{N/2}$.

On the range of $F'_\nu$, let $V_\nu=F'_\nu X_\nu F'_\nu$, whose lower bound is $1-\|F_\nu F'_\nu\|^2$. The complementary join projection is
$$
I-G_\nu=X_\nu-X_\nu F'_\nu V_\nu^{-1}F'_\nu X_\nu.
$$
On $Q_\nu$ the correction uses $F'_\nu X_\nu Q_\nu=F'_\nu Q_\nu-F'_\nu F_\nu Q_\nu$. The first term has the arbitrarily fast decay just proved. For the second use $\|A^{1/2}X_\nu\|^2\le\theta_\nu$ and $\theta_\nu\operatorname{Tr}(F_\nu Q_\nu)\le\operatorname{Tr}(AQ_\nu)$. This yields the first bound. On $Q'_\nu$, the contribution $X_\nu Q'_\nu$ has the same leading trace bound as $Q'_\nu$, by the cross-product estimate. For the correction use
$$
\|A^{1/2}X_\nu F'_\nu\|^2
 \le \lambda_{\lceil q_0N\rceil}+\theta_\nu\|F_0F'_\nu\|^2
 =O(e^{-cN}\theta_\nu)
$$
and $\theta_\nu\operatorname{Tr}(F'_\nu Q'_\nu)\le\operatorname{Tr}(A'Q'_\nu)=\operatorname{Tr}(AQ_\nu)$. Apply the squared-triangle bound with leading term $A^{1/2}Q'_\nu$ and combine the two corrections before bounding their squared norm. Taking the trace of the join bound proves the last inequality. $\square$

## 243. One parity measurement for the retained likelihood layers

**Theorem 243.1 (parity preserves the joint risk order and the small-opening Chernoff exponent).** For either opening, if its opening parameter is $e^{-\sigma_N N}$ with $\inf_N\sigma_N>0$, the optimal parity-preserving equal-prior risk is comparable to the unrestricted risk with constants independent of $N$ and of the sequence subject to that lower bound. This gives the integer powers and the normal drift of §§239–240 under total parity. For each sufficiently small fixed positive mixing parameter and each sufficiently small fixed nonzero phase displacement, the limiting parity-preserving exponent equals the unrestricted Chernoff exponent of the actual states. The fixed-parameter expansion in §§237 and 240 therefore also holds for parity.

Proof. Put $w=(1,-1,0)/\sqrt2$ and let $W$ project onto the tensor sectors with at most $\lfloor r_0N\rfloor$ positions outside the $w$ line, where $r_0>0$ is fixed and small. The two full truncated alternative supports commute with $W$. In a sector with $\ell>r_0 N$ positions outside that line, they have product bases in which at most $M$ positions use a rare line. For both orientations the remaining common lines have inner product of modulus $1/3$. The product of the two truncated support projections in this sector therefore has norm at most
$$
\left(\sum_{j\le M}\binom{\ell}{j}\right)3^{-(\ell-2M)} .
$$
For $M\le\rho N$, choose $\rho$ small enough that $h_{\rm bin}(\rho)+2\rho\log3<r_0\log3$ with $h_{\rm bin}$ the binary entropy. The last bound is then at most $1/4$ for all large $N$ after restricting to $I-W$.

Let $J$ be the number of retained layers in each orientation and set $\eta=1/(128J)$. In each full layer $Q$ of either orientation retain the spectral subspace $U_Q$ of $Q(W+G_\nu)Q$ inside $\operatorname{ran} Q$ at eigenvalues at most $\eta$. Form the addition map with columns
$$
v\in U_Q\longmapsto (I-W)(I-G_\nu)v .
$$
Within each orientation the unmodified addition map is isometric. Its $W$ component has norm at most $\sqrt{J\eta}$, by the column bound and Cauchy–Schwarz. The cross Gram block of the two unmodified addition maps consequently has norm at most $1/4+J\eta$, by splitting at $W$. Modifying the columns changes the full addition map by norm at most $2\sqrt{2J\eta}=1/4$. It follows that the modified map has a uniform positive Gram lower bound. Define $T$ to project onto its range and onto $\operatorname{ran}W$, which are orthogonal. Parity permutes the two sets of columns and fixes their spectral cutoffs, so $T$ commutes with $S$.

The $A$ cost is bounded by a constant times the sum of the $A$ costs of the columns plus $\operatorname{Tr}(AW)$. Inserting $I-W$ gives at most twice the unprojected column cost plus $2\operatorname{Tr}(AW)$ per column map. In fact, for $Y=(I-G_\nu)R_{U_Q}$ one has $WYY^\ast W\le W$, and the squared-triangle bound applied to $A^{1/2}Y-A^{1/2}WY$ gives the claim. Lemma 242.1 bounds the remaining column costs. For the $B$ cost, a retained unit vector has squared distance from the range at most $2(\|Wv\|^2+\|G_\nu v\|^2)$. The removed dimension in $Q$ is at most $\eta^{-1}\operatorname{Tr}[Q(W+G_\nu)]$. Hence the total retained $B$ cost is bounded by a constant times
$$
J\operatorname{Tr}(BW)+J\sum_{\nu}\mu_\nu\operatorname{Tr}(Q_\nu F_\nu)+O(\operatorname{poly}(N)e^{-DN}).
$$
Discarded layers cost at most their total $B$ trace. The two costs involving $W$ decay exponentially faster than $m^N$ for small $r_0$ and small openings. Indeed the one-slot $w$ probabilities under $A,B$ tend to $1/6,1/2$, respectively. The total $\sum_\nu\operatorname{Tr}(AQ'_\nu)$ has the same decay for small $\rho$, since its one-slot common probability tends to $1/3$.

Use the exact cutoff $\lambda_n>\mu_\nu$ before clamping. Its two weighted terms $\operatorname{Tr}(AX_\nu Q_\nu)+\mu_\nu\operatorname{Tr}(F_\nu Q_\nu)$ give the spectral minimum overlap from the layer. When clamped at $q_*$, the second term remains bounded by that overlap because the high projection shrinks. The first term is an exponentially small fraction of $\operatorname{Tr}(AQ_\nu)$ on every clamped layer. Under the null-weighted overlap law each common slot has high-line probability tending to $p_0>q_*$, the rare count is at most $\rho N$, and Hoeffding's bound gives the uniform lower-tail estimate. In the flattened phase and mixing models this follows directly from the two-column overlap table. In the exact phase model use its three common/rare species before diagonal conjugation. The normalized eigenvectors are $(e^{i\theta},e^{-i\theta},1)/\sqrt3$ with $\theta=(\phi+2\pi j)/3$, by the three row equations. Both common angles have cosine $1/2$ at $\phi=\pi$, and their squared overlaps with $v_+$ each tend to $4/9$. The high probability in a null-weighted common slot therefore tends to $4a/(4a+5b)=16/21$. This gives the same estimate for every fine count layer.

For the moving schedules, flatten the phase common roots as in §240 and retain a fixed number of rare-count layers such that the discarded rare-binomial tail is $o(m^N)$. The number of columns is bounded, their total $\sum_\nu\operatorname{Tr}(AQ_\nu)$ is $O(N^M m^N)$, and the layer with zero rare count alone gives overlap of order $m^N$. The preceding exponentially small errors are negligible relative to this, and the projection cost is bounded by a constant times the overlap. Lemma 238.1 gives the converse. Comparison in the common eigenbasis with relative tensor factors $1+o(1)$ transfers both the risk and overlap back to the actual phase states.

For fixed openings, retain rare counts at most $\lfloor\rho N\rfloor$. Use the actual common spectral species without flattening in the phase path. There are at most $(N+1)^2$ layers, including orthogonal refinements if eigenvalues coincide. The discarded binomial tail has exponent at least $D_{\rm Ber}(\rho\Vert d)$, where $d$ is the small one-slot rare probability, so its exponent exceeds $C+1$ for sufficiently small openings. The total null mass of retained layers is at most $(N+1)\exp[N h_{\rm bin}(\rho)](m+o(1))^N$ where $o(1)$ here tends to zero with the opening. Choose $q_0,q_*$ first, then $r_0$, and then $\rho$ small compared to the angle and lower-tail exponents. Finally reduce the openings. Each error multiplied by the retained null mass then has exponent strictly greater than $C$ uniformly at sufficiently small openings. On the other hand the overlap at zero rare count has rate $C+o(1)$ as the opening tends to zero. Indeed under the null-weighted law its log-likelihood ratio per slot tends to $\tau>0$, since both common alternative roots tend to $1/2$ and the tilted high probability tends to $p_0$. The risk is therefore bounded above by a polynomial factor times the exact overlap with an exponentially negligible remainder, and below by one quarter of it. Cheng–Liu's comparison and the unrestricted Chernoff theorem give the exact fixed-parameter parity exponent. $\square$

## 244. Logarithmic drift where two adjacent layers contribute

**Theorem 244.1 (two-layer moderate drift).** In the mixing path write $s_N=\sigma_N$ and in the phase path write $s_N=2\sigma_N$. Let $s_N\to\tau/k$ from above for an integer $k\ge1$. Set $v_0=p_0(1-p_0)$ and
$$
z_N=\frac{k\sqrt N(s_N-\tau/k)}{\log4\sqrt{v_0}} .
$$
If $z_N\to\infty$ and $z_N=O(\sqrt{\log N})$, the $k$th overlap layer has asymptotic
$$
\mathcal L_{N,k}\sim
 m^N N^k\frac{(2/7)^k}{k!}\frac{e^{-z_N^2/2}}{\sqrt{2\pi}\,z_N}.
$$
In the crossover window $z_N^2=2\log N-\log\log N+c+o(1)$ the full overlap has limit
$$
\frac{\mathcal L_N}{m^N N^{k-1}}\longrightarrow
\frac{(2/7)^{k-1}}{(k-1)!}+\frac{(2/7)^k}{k!}\frac{e^{-c/2}}{\sqrt{4\pi}} .
$$
For both measurement classes the actual risk is comparable to this spectral overlap. The displayed coefficient belongs to the overlap.

Proof. Keep the exact $k$th-layer expression from §239. Conditional on the finitely many rare-slot successes, the cutoff of its geometric likelihood at one is an integer $T=np_0-z_N\sqrt{nv_0}+O(1)$ with $n=N-k$. The square-root substitution changes the unnormalized cutoff by $o(1)$. The centering change contributes the bounded shift $kp_0$. Replacing the common-slot Bernoulli variables by ones with parameter $p_0$ has exponentially small total variation cost. The phase flattening and its fixed likelihood offset from §240 do not change this cutoff beyond $O(1)$. Let $f$ be the binomial mass with parameters $n,p_0$. For $j$ at most a fixed multiple of $\sqrt n/z_N$,
$$
\frac{f(T-j)}{f(T)}
 =\exp\!\left[-\frac{z_N j}{\sqrt{nv_0}}+o(1)\right]
$$
uniformly, by multiplying the consecutive ratios $(T-i)(1-p_0)/[(n-T+i+1)p_0]$. Those ratios decrease as one moves left, so a geometric tail bounds the remainder past a large fixed multiple of $\sqrt n/z_N$. Thus the lower tail is asymptotic to $f(T)\sqrt{nv_0}/z_N$. Stirling's formula gives $f(T)\sim e^{-z_N^2/2}/\sqrt{2\pi nv_0}$, since the cubic remainder is $O(z_N^3/\sqrt n)=o(1)$. For the terms above the cutoff, the likelihood decreases geometrically at a rate bounded away from one. The successive binomial growth ratios there are at most $1+O(z_N/\sqrt n)$, so their weighted sum is $O(f(T))$, negligible against the lower tail. These estimates are uniform in the finitely many rare-slot successes.

Use the outside normalization of the $k$th layer from §239. All $j>k$ within a fixed truncation cost exponentially less, the tail beyond it is negligible, and $j=k-1$ has expectation tending to one. At the displayed drift, $N e^{-z_N^2/2}/(\sqrt{2\pi}z_N)\to e^{-c/2}/\sqrt{4\pi}$. The same result holds on the actual phase path by the relative spectral comparison in §240. Theorem 243.1 gives the corresponding risk order under total parity. $\square$

## 245. Sources, replays, and scope

The actual states and unrestricted overlap estimates come from §§237–240. The new estimates use the parity exchange of the exceptional lines and a two-orientation measurement, and lift the overlap comparison to total parity for the specified limits. The fixed-opening result holds in a neighborhood of the originating pair. For the unrestricted one-shot constants the input is Cheng–Liu's harmonic-mean comparison. [Cheng–Liu v1](https://arxiv.org/html/2606.06246v1#S4.Thmshadetheorem1) · [Predecessor #470](https://github.com/the-omega-institute/trureturing-source-theories/pull/470)

The native reviews approved the fixed-rate and central-window parity construction, the moderate-deviation calculation, the moving likelihood cutoff, and the exact phase result with separate common roots. The Pro review independently checked the weighted join correction, the clamped likelihood threshold, and the polynomial cost of spectral subdivision. [Parity review](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/unequal-no-vacuum/parity-likelihood/parity-growth-audit/review.txt) · [Moderate drift review](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/unequal-no-vacuum/parity-likelihood/moderate-drift-audit/review.txt) · [Likelihood review](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/unequal-no-vacuum/parity-likelihood/likelihood-parity-audit/review.txt) · [Exact phase review](../../wu-parity-block-positive-20261205/rank-two-temperature/coescape/unequal-no-vacuum/parity-likelihood/fixed-phase-parity-audit/review.txt)

## 追加锚（本行以下为增补区）

## 246. The physical warm-classical family and its common rotation

The warm-classical proof in §§246–248 transcribes the prepared 6 December 2026 `warm-classical-thermal.txt`. It extends continuation III §§153–163 in the literal physical model, using the one-qubit inequality and coefficient ordering of [all-real Lemmas 11.1 and 3.1](WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md). No marginal eigenvalue is substituted for an occupation.

Use warm-first occupation order $00,01,10,11$, $e=|0\rangle\langle1|$ and $Z=\operatorname{diag}(1,-1)$. The actual root odds are $2$ and $R\ge16$, with exact temperatures $\beta_w=3\log2$, $\beta_c=3\log R$ and common cap $\beta_*=\beta_c$. Put

$$
\begin{gathered}
 J_w=e\otimes I,\qquad J_c=V\otimes e,\qquad V=Z\ \text{(CAR)}\quad\text{or}\quad V=I\ \text{(commuting)},\\
 d_w=\operatorname{diag}(1,8)/9,\qquad
 d_c=\operatorname{diag}(1,R^3)/(1+R^3),\qquad D=d_w\otimes d_c,\\
 \gamma_R=\frac9{4(1+R^3)},\qquad
 \alpha_R=\frac{3(R^2-1)}{4(R^2+R+1)\log R},\\
 E_t(\rho;J)=\frac9{4(1+t^3)}\left\{
 \operatorname{Tr}\rho(t^3JJ^\ast+J^\ast J)
 -t^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^\ast)
 -t\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^\ast)\right\},\\
 \Delta_R(\rho)=E_2(\rho;J_w)+E_R(\rho;J_c)
             -\alpha_R D_{\rm rel}(\rho\Vert D).
 \tag{246.1}
\end{gathered}
$$

All powers are physical positive matrix powers, extended continuously to singular densities. As in continuation III (101.2), for positive $X$ set $Y=D^{1/6}XD^{1/6}$, $T_X=\operatorname{Tr}Y^3$ and $\rho=Y^3/T_X$. The original homogeneous deficit is $T_X\Delta_R(\rho)$. Conversely each density is represented by $X=D^{-1/6}\rho^{1/3}D^{-1/6}$. The original positive-invertible observable domain and its continuous positive-semidefinite extension are distinguished in this way.

A state classical in some warm qubit basis has exactly the form

$$
 \rho=(U\otimes I)\operatorname{diag}(a\sigma_0,b\sigma_1)(U^\ast\otimes I),\qquad
 0\le a\le\tfrac12,\quad b=1-a,\quad
 \tau=U\operatorname{diag}(a,b)U^\ast,\quad
 p=|U_{01}|^2=|U_{10}|^2.
 \tag{246.2}
$$

Here $U$ is any complex unitary and $\sigma_0,\sigma_1$ are any cold qubit densities, independently chosen and possibly noncommuting or singular. Relabeling the two blocks ensures $a\le1/2$; a zero-mass block may be assigned any conditional density. The actual cold marginal is $a\sigma_0+b\sigma_1$. When $\tau=I/2$, warm classicality still requires the existence of such a block basis; the commutator with $\tau\otimes I$ alone is insufficient.

Write $E_j^{(1)}$ for the one-qubit functional with jump $e$ at the actual odds of site $j$, and set $\delta_j(T)=E_j^{(1)}(T)-\alpha_R D_{\rm rel}(T\Vert d_j)$. The inherited one-qubit result and coefficient ordering give

$$
 \delta_c(T)\ge0,\qquad \delta_c(T)=0\ \Longleftrightarrow\ T=d_c,\qquad
 \delta_w(\tau)\ge(\alpha_w-\alpha_R)D_{\rm rel}(\tau\Vert d_w)
                    \ge cD_{\rm rel}(\tau\Vert d_w),
 \quad
 \alpha_w=\frac9{28\log2},\quad c=\frac{639}{4368\log2}>0.
 \tag{246.3}
$$

Indeed $\alpha_R\le\alpha_{16}=255/(1456\log2)$ and $c=\alpha_w-\alpha_{16}$. These are the actual temperature coefficients, with no rounded temperature input.

**lemma 246.1 (exact identity for the common physical warm rotation).** For (246.2) put $u=a^{2/3}b^{1/3}$, $v=a^{1/3}b^{2/3}$, $k=4p(1-p)$ and use the nonnegative real diagonal entries

$$
 A_i=(\sigma_i^{2/3})_{00},\quad B_i=(\sigma_i^{2/3})_{11},\quad
 C_i=(\sigma_i^{1/3})_{00},\quad D_i=(\sigma_i^{1/3})_{11}.
$$

Define

$$
\begin{aligned}
 R_c=\gamma_R\{&R^2[aA_0D_0+bA_1D_1-uA_0D_1-vA_1D_0]\\
              &+R[aC_0B_0+bC_1B_1-vC_0B_1-uC_1B_0]\},\\
 G_w&=E_2(\rho;J_w)-E_w^{(1)}(\tau)\ge0.
\end{aligned}
$$

Then the CAR identity and the commuting identity are, respectively,

$$
\begin{aligned}
 \Delta_R(\rho)&=G_w+\delta_w(\tau)+a\delta_c(\sigma_0)+b\delta_c(\sigma_1)+kR_c,\\
 \Delta_R(\rho)&=G_w+\delta_w(\tau)+a\delta_c(\sigma_0)+b\delta_c(\sigma_1).
 \tag{246.4}
\end{aligned}
$$

Proof. In the warm block basis the $r$th powers of the blocks are $a^r\sigma_0^r$ and $b^r\sigma_1^r$. Each warm mixed-trace summand is its qubit summand times $\operatorname{Tr}(\sigma_i^r\sigma_j^{1-r})\le1$ by Schatten Hölder, for $r=1/3,2/3$. The traces are nonnegative, and their coefficients in the energy are negative. The affine trace depends only on $\tau$. This proves $G_w\ge0$, also for complex noncommuting conditionals and by continuity at zero eigenvalues.

For CAR, unitarity gives $|(U^\ast ZU)_{ii}|^2=(1-2p)^2=1-k$ and $|(U^\ast ZU)_{ij}|^2=k$ for $i\ne j$. The literal rank-one cold jump gives

$$
 \operatorname{Tr}(\sigma_i^{2/3}e\sigma_j^{1/3}e^\ast)=A_iD_j,\qquad
 \operatorname{Tr}(\sigma_i^{1/3}e\sigma_j^{2/3}e^\ast)=C_iB_j.
$$

Subtract the unrotated cold mixed traces to get exactly $kR_c$. Its affine trace is unchanged because it uses the true cold marginal. For $V=I$ the cold energy is invariant under the warm rotation, so this correction vanishes. Finally the direct-sum entropy and the actual two Gibbs fields give exactly

$$
 D_{\rm rel}(\rho\Vert D)=D_{\rm rel}(\tau\Vert d_w)
              +aD_{\rm rel}(\sigma_0\Vert d_c)+bD_{\rm rel}(\sigma_1\Vert d_c).
$$

Combining these identities proves (246.4). $\square$

**lemma 246.2 (physical cold loss and its colder half-line).** For every family (246.2),

$$
 R_c\ge-M_R(a),\qquad
 M_R(a)=\begin{cases}
 \gamma_R(Ru+R^2v),&0\le a\le1/9,\\
 \gamma_R(2R^2+R)(u+v)/3,&1/9\le a\le1/2.
 \end{cases}
 \qquad M_R(a)\le M_{16}(a)=:M(a).
 \tag{246.5}
$$

At $a=1/9$, $R=16$, the bound $M=264/4097$ for this cold rotation term is sharp.

Proof. Put $x_i=(\sigma_i)_{00}$. Jensen on the spectral measures of the physical matrices gives $A_i\le x_i^{2/3}$, $C_i\le x_i^{1/3}$, $B_i\le(1-x_i)^{2/3}$ and $D_i\le(1-x_i)^{1/3}$. Drop the nonnegative diagonal products in $R_c$. Apply $x^{2/3}y^{1/3}\le(2x+y)/3$ and its reversed-exponent version to its four negative products. Their unsigned sum before multiplication by $\gamma_R$ is at most

$$
 \frac{(R^2+2R)(u+v)+(R^2-R)(2u-v)x_0+(R^2-R)(2v-u)x_1}{3}.
 \tag{246.6}
$$

Because $v\ge u$, the coefficient of $x_1$ is nonnegative. The coefficient of $x_0$ changes sign at $v=2u$, equivalently $a=1/9$ in the interior. Maximizing on $[0,1]^2$ gives $Ru+R^2v$ on the first branch and $(2R^2+R)(u+v)/3$ on the second. At $a=0$ both are zero by continuity. The derivatives of $R/(1+R^3)$ and $R^2/(1+R^3)$ have numerators $1-2R^3$ and $R(2-R^3)$, so both decrease for $R\ge16$. This proves (246.5).

For $a=1/9$, $u=2/9$, $v=4/9$. At $R=16$ the Young bound (246.6) is $(576+480x_1)/9\le1056/9$ and $\gamma_{16}(1056/9)=264/4097$. The physical pair $\sigma_0=|1\rangle\langle1|$, $\sigma_1=|0\rangle\langle0|$ attains $R_c=-264/4097$. No sharpness is asserted for general $a$. $\square$

## 247. Full analytic warm-classical proof and the exact scalar cover

**theorem 247.1 (all complex warm-classical states at cold odds at least sixteen).** At actual warm root odds $2$ and every actual cold root odds $R\ge16$, the original equal-cap cubic Wu deficit (246.1) is nonnegative on every density classical in some warm qubit basis. Both interaction signs, every rank, arbitrary warm eigenvalues and arbitrary independent complex cold conditionals are included. Equality holds exactly at $\rho=D$. Equivalently, on this family the original positive homogeneous observable has equality exactly at $X=c_0I$, $c_0\ge0$.

Proof. Set $D_{\rm bin}(a\Vert1/9)=a\log(9a)+b\log(9b/8)$, with the continuous value at $a=0$. The actual warm relative entropy is

$$
 D_{\rm rel}(\tau\Vert d_w)=D_{\rm bin}(a\Vert1/9)+\log8\,(1-2a)p.
$$

Let $A(a)=639(1-2a)/1456=c\log8\,(1-2a)$ and $H=G_w+a\delta_c(\sigma_0)+b\delta_c(\sigma_1)\ge0$. Lemmas 246.1–246.2 and (246.3) imply, for both signs,

$$
 \Delta_R(\rho)\ge H+cD_{\rm bin}(a\Vert1/9)+A(a)p-4M(a)p(1-p).
 \tag{247.1}
$$

For the commuting sign this follows by subtracting the additional nonnegative quantity $4M(a)p(1-p)$ from its stronger bound.

First suppose $0\le a\le1/8$. Then $u\le1/4$, $v\le1/2$, and either branch of (246.5) yields $M(a)\le297/4097$. Also $A(a)\ge1917/5824$. Since $p\in[0,1]$, (247.1) gives

$$
 \Delta_R(\rho)\ge H+cD_{\rm bin}(a\Vert1/9)
       +\frac{935037}{23860928}p+\frac{1188}{4097}p^2,
 \qquad \frac{935037}{23860928}>\frac1{26}.
 \tag{247.2}
$$

All terms are nonnegative. Equality requires $a=1/9$, $p=0$, and then the positive weights in $H$ and the strict one-qubit equality force $\sigma_0=\sigma_1=d_c$. This is precisely $\rho=D$.

For $1/8\le a\le1/2$, put $x=(a/(1-a))^{1/3}$. Then $13/25<x\le1$, and

$$
 s(x)=\frac{x^3}{1+x^3}=a,\qquad
 M(x)=\frac{396}{4097}\frac{x+x^2}{1+x^3},\qquad
 A(x)=\frac{639}{1456}\frac{1-x^3}{1+x^3}.
$$

For $A\ge0$ and $M>0$, completing the square on $p\in[0,1]$ gives the exact minimum

$$
 \min_{0\le p\le1}\{Ap-4Mp(1-p)\}
       =-\frac{\max(0,4M-A)^2}{16M}.
 \tag{247.3}
$$

The following rational cover proves

$$
 cD_{\rm bin}(s(x)\Vert1/9)-\frac{\max(0,4M(x)-A(x))^2}{16M(x)}
       >\frac1{100000}\quad(13/25\le x\le1).
 \tag{247.4}
$$

Here are the complete enclosure and acceptance conditions. For rational $1\le y\le2$, put $z=(y-1)/(y+1)$ and define

$$
 L(y)=2\sum_{j=0}^{31}\frac{z^{2j+1}}{2j+1},\qquad
 U(y)=L(y)+\frac{2z^{65}}{65(1-z^2)}.
$$

The positive atanh series and its geometric tail give $L(y)\le\log y\le U(y)$. Extend these rational brackets to every rational $y>0$: for $y<1$ use $L(y)=-U(1/y)$, $U(y)=-L(1/y)$; for $y>2$ divide by $2^m$ until the result lies in $[1,2]$, adding $mL(2)$ and $mU(2)$ to the respective endpoints. Define $c_{\rm lo}=639/(4368U(2))>0$.

On a rational closed interval $[l,h]\subseteq[13/25,1]$, set

$$
\begin{aligned}
 s_l&=s(l),\\
 B_l&=s_lL(9s_l)+(1-s_l)L(9(1-s_l)/8),\\
 F(l,h)&=c_{\rm lo}B_l-
       \frac{\max(0,4M(h)-A(h))^2}{16M(h)}.
 \tag{247.5}
\end{aligned}
$$

Require $B_l>0$, $A(h)\ge0$ and $M(h)>0$. Since $s_l>1/9$ and $s$ increases, the binary divergence increases throughout this interval: its derivative with respect to $s$ is $\log(8s/(1-s))>0$. The two positive weights in $B_l$ preserve the downward log bounds. Thus $D_{\rm bin}(s(x)\Vert1/9)\ge B_l>0$, allowing multiplication by $c_{\rm lo}\le c$. Furthermore $A$ decreases, and $M$ increases because

$$
 \frac{d}{dx}\frac{x+x^2}{1+x^3}
       =\frac{(1-x)(x+1)^3}{(1+x^3)^2}\ge0.
$$

For $A\ge0$, $M>0$, the loss in (247.3) increases with $M$ and decreases with $A$; this also follows directly by minimizing $Ap-4Mp(1-p)$ over the fixed interval $p\in[0,1]$. Consequently $F(l,h)$ is a lower bound for the left side of (247.4) at every point of $[l,h]$.

Start with $[13/25,1]$ at depth zero. Accept a closed interval only if all the preceding conditions hold and its exact rational $F(l,h)>1/100000$. Otherwise replace it by both closed midpoint children, requiring depth less than $24$ before a split. The exact replay `warm_classical_cover.py` terminates with $56$ accepted leaves and maximum depth $7$. Sorting the leaves verifies that the first left endpoint is $13/25$, the last right endpoint is $1$, and each right endpoint equals the next left endpoint. It also checks $(13/25)^3/(1+(13/25)^3)<1/8$, so the low-$a$ and covered regions overlap. Every acceptance decision is a comparison of fractions; no optimizer, sample grid or floating-point predicate enters this cover. These conditions prove (247.4) on the whole closed interval.

Equations (247.1), (247.3) and (247.4) make the remaining range strictly positive. Together with (247.2) this proves the theorem, including the singular endpoints. Direct substitution gives $\Delta_R(D)=0$. Under the density-to-observable transformation in §246, this is exactly scalar positive $X$, with $X=0$ added by homogeneity. $\square$

**corollary 247.2 (sharper thermal-warm floor).** If the warm block masses are $a=1/9$, $b=8/9$, then for both signs and every $R\ge16$,

$$
 \Delta_R(\rho)\ge
 \frac{7p(92248p+10177)}{852176}
       +G_w+\tfrac19\delta_c(\sigma_0)+\tfrac89\delta_c(\sigma_1).
 \tag{247.6}
$$

Proof. At $R=16$ the exact warm qubit deficit is $\delta_w(\tau)=p(104p+71)/208$. Lemma 246.2 gives the sharp cold loss $264/4097$. Subtracting $4p(1-p)(264/4097)$ from this exact warm deficit factors as the displayed floor. For $R\ge16$, coefficient ordering only increases the warm deficit and decreases the cold loss bound. The retained cold deficits use their actual $R$. $\square$

## 248. A physical interior fixture and the remaining coherent obligation

The shared-axis mechanism already appears in Theorem 201.1. The present CAR bound controls the rotation cost uniformly over both physical cold conditional densities and all warmer block spectra at warm odds two and cold odds at least sixteen. The commuting sign also follows by exchanging the tensor factors in the earlier cold-classical comparison.

**proposition 248.1 (faithful Gibbs-spectrum point outside the prior cold strips).** At $(2,16)$ in the CAR model, put

$$
\begin{gathered}
 p=1/10000,\qquad \eta=1/1000,\qquad
 U=\begin{pmatrix}\sqrt{1-p}&i\sqrt p\\i\sqrt p&\sqrt{1-p}\end{pmatrix},\\
 a_c=1/4097,\qquad d=4095/4097,\qquad
 \xi_0=(0,1)^{\mathsf T},\quad \xi_1=(i\sqrt\eta,\sqrt{1-\eta})^{\mathsf T},\\
 \sigma_i=a_cI+d|\xi_i\rangle\langle\xi_i|,\qquad
 \rho=(U\otimes I)\operatorname{diag}(\sigma_0/9,8\sigma_1/9)(U^\ast\otimes I).
 \tag{248.1}
\end{gathered}
$$

This is faithful, has all six occupation off-diagonal entries nonzero, and has joint spectrum $(32768,4096,8,1)/36873$. Its ordered root ratios are $(2,1,1/8,1/16)$ in the old residual root box. It is warm classical, but is neither warm occupation-block diagonal nor classical in any cold basis. With the actual cold marginal $\sigma=\operatorname{Tr}_w\rho$, set $q=\sigma_{00}$, $s=\lambda_{\min}(\sigma)$ and $L=\lambda_3(\rho)+\lambda_4(\rho)$. Then

$$
\begin{gathered}
 q=\frac{116}{102425}<\frac1{25},\qquad L=\frac1{4097},\\
 s-L=\frac{4095}{8194}\left(1-\sqrt{1-\frac{32}{81000}}\right)
       >\frac{(q-1/4097)^2}{100}>0,\\
 \Delta_{16}(\rho)=\frac{49020026776337133}{109105158500000000000}>0,\qquad
 \frac{7p(92248p+10177)}{852176}
       =\frac{89129467}{10652200000000}>\frac8{1000000}.
 \tag{248.2}
\end{gathered}
$$

Proof. Both conditionals have eigenvalues $(1,4096)/4097$. Unitary conjugation in (248.1) preserves positivity, normalization and the stated joint spectrum. Direct substitution gives every nonzero off-diagonal entry. The cold conditionals do not commute. A common cold classical basis would diagonalize both, which is impossible. The off-diagonal warm occupation block is nonzero since $p>0$ and $\sigma_0\ne8\sigma_1$.

The actual cold marginal is $\sigma_0/9+8\sigma_1/9$, independent of the warm rotation, and its two eigenvalues give the first two lines of (248.2). The strict lower bound on $s-L$ follows already from $1-\sqrt{1-t}\ge t/2$ at $t=32/81000$ and an exact rational comparison. Thus the point is outside the $q\ge1/25$ uniform strips and the parabolic strip of continuation III Theorem 163.1, with genuinely positive displacement.

For a direct exact physical energy evaluation let $C_0=\operatorname{diag}(1,16)$, $C_1=I+15|\xi_1\rangle\langle\xi_1|$, and

$$
 Q=(U\otimes I)\operatorname{diag}(C_0,2C_1)(U^\ast\otimes I).
$$

Then $Q^3=36873\rho$, so both mixed traces in (246.1) are computed exactly by cubic matrix multiplication with common denominator $36873$. The spectrum equals the product Gibbs spectrum; hence its entropy cancels the Gibbs entropy and the remaining entropy term is the true occupation field. With $w=\operatorname{Tr}\rho(|0\rangle\langle0|\otimes I)=1/9+(7/9)p$, this gives

$$
 \alpha_{16}D_{\rm rel}(\rho\Vert D)
       =\frac{765}{1456}(w-1/9)+\frac{765}{364}(q-1/4097).
$$

Substitution of $J_w=e\otimes I$ and the literal signed $J_c=Z\otimes e$ into (246.1) gives exactly the deficit in (248.2), and (247.6) gives its floor. This uses physical occupations, exact roots and both original mixed traces. $\square$

The low-mass argument (247.2) already covers every warm-classical point in the inherited faithful residual box: its joint spectrum splits into two two-element warm blocks. The smaller block cannot contain $\lambda_1>22/25$, so its mass is at most $\lambda_2+L<59/500+3/2000=239/2000<1/8$. The complete theorem also covers all other warm-classical spectra, not only this box.

**corollary 248.2 (necessary coherent warm block in the inherited residual problem).** Every hypothetical non-Gibbs nonpositive-deficit candidate at these odds has positive warm discord, meaning that no rank-one warm projective measurement leaves it unchanged. In the inherited CAR residual problem it necessarily satisfies $[\rho,\tau\otimes I]\ne0$.

Proof. Theorem 247.1 excludes exactly every warm-classical candidate except Gibbs. In the inherited residual problem the prior bulk bound gives $E_w<9477/1136000$. If $\tau=I/2$, spectator twirling and convexity of the literal warm energy instead give $E_w\ge E_w^{(1)}(I/2)=3/8$. Thus $\tau$ is nondegenerate there. A zero commutator would then be precisely a warm block decomposition in its eigenbasis, already excluded. $\square$

The one-qubit inequality is the inherited literature input; the shared-rotation estimate, scalar cover and fixture are the prepared repository-derived warm-classical argument. The commuting-sign conclusion is also obtainable from the prior cold-classical comparison by swapping factors. The exact replay `warm_classical_thermal.py` checks the surplus, cold-loss factorization and sharp bound, positive floor and algebraic fixture. Its direct matrix diagnostics test the original formula on $128$ arbitrary complex conditional pairs at thermal warm spectrum and $64$ more at arbitrary warm spectrum, for both signs; those diagnostics verify identities and do not certify a continuum inequality. The continuum conclusion uses the analytic inequalities and rational cover above. The following §§249–250 are the byte-preserved prepared occupation-partition append.

The unrestricted Wu conjecture and the remaining arbitrary full-rank $(2,16)$ case remain open. A further argument must control the off-diagonal cold operator block in the warm marginal eigenbasis, with its common phases and actual Gibbs field. Positive discord is a necessary condition for a hypothetical violation, not a sufficient cause of one. These are ordinary analytic proofs with symbolic and rational replays; no Lean/kernel verification or frozen theorem is asserted.

## 249. Exact interpolation on partitions of the occupation cube

Use continuation III (142.1), with $n\ge2$, real $p>1$, all finite $0\le\beta_j\le\beta$, arbitrary source exchange signs, physical monomial jumps, product Gibbs state $D$ and actual directed cell $C_j$. The occupation jump of mode $j$ sends $y$ with $y_j=1$ to $x=y\oplus e_j$ with a unit-modulus coefficient and kills the other vertices. Denote the sharp diagonal coefficient from continuation III Lemma 143.1 by $c_*(p)$. The original deficit subtracts $A_p(\beta)D_{\rm rel}(\rho\Vert D)$.

**theorem 249.1 (independent spectral permutations of occupation blocks).** Let $\mathscr P$ partition the occupation vertices. Assume that no directed occupation edge is internal to a block, and for each mode $j$ and each ordered pair of distinct blocks there is at most one directed $j$ edge from the second block to the first. Every complex density block diagonal in this partition admits a distribution of diagonal densities with exactly the same spectrum, for which every mode energy and the actual relative entropy to $D$ agree in expectation:

$$
 E_j(\rho)=\mathbb E E_j(Q_\omega),\qquad
 D_{\rm rel}(\rho\Vert D)=\mathbb E D_{\rm rel}(Q_\omega\Vert D).
 \tag{249.1}
$$

Consequently the best energy-to-entropy coefficient in this partition class is $c_*(p)$, and the original Wu deficit is at least $(c_*(p)-A_p(\beta))D_{\rm rel}(\rho\Vert D)$. The original inequality has equality only at $\rho=D$, or $X=cI$ for $c\ge0$ in the homogeneous physical observable. This includes degenerate and singular block spectra with no restriction on their phases.

Proof. In each block $A$ choose an orthonormal spectral basis, including a completed basis of the kernel. The squared moduli of its change-of-basis entries from occupation vertices form a bistochastic matrix. Decompose it as a convex combination of permutation matrices. Independently in each block, sample a corresponding permutation of its eigenvalues onto the vertices. This preserves the complete spectrum and gives the physical power diagonals in expectation, for every positive power. In particular the entropy agrees because spectral entropy is fixed and the Gibbs field uses the expected diagonal.

For mode $j$ between distinct blocks $A,B$, either the jump vanishes or it is a single signed monomial $s|x\rangle\langle y|$ with $x\in A$ and $y\in B$. In the spectral bases the squared transition strength between eigenvectors $u,v$ is $|\langle x,u\rangle|^2|\langle y,v\rangle|^2$. This is also the probability that their two eigenvalues are assigned to $x,y$ by the independent permutations. Multiply by the directed cell for those eigenvalues and sum over the two bases and all ordered block pairs. There are no internal edges. This proves the original energy identity, including the two different mixed powers and every phase of the monomial signs. Now apply the sharp diagonal inequality of Lemma 143.1. The partition class contains every diagonal density, in particular the faithful diagonal product minimizing sequences of that lemma, so its coefficient is sharp. The strict coefficient gap there and relative-entropy equality prove the claimed zero set, with the zero observable added by homogeneity. $\square$

**corollary 249.2 (one coherent block on an independent set).** For any independent set $S$ in the occupation cube, allow any positive matrix on the span of $S$ and diagonal singleton blocks on its complement. Theorem 249.1 holds for this class. In three modes one may take all four even vertices in $S$ and all odd vertices as singleton blocks. This allows all three nonzero even occupation differences in one state and covers arbitrary finite temperatures and signs.

Proof. An independent set has no internal occupation edge. If at least one block is a singleton, at most one edge of any fixed mode can join the ordered pair, because a mode is a partial matching. Every pair of distinct blocks in this partition has a singleton. With three modes the even set consists of $000,011,101,110$, whose pair differences include $011,101,110$. Arbitrary faithful complex matrices on this block can have all six off-diagonal entries nonzero, while the remaining positive occupation weights are independently specified. $\square$

## 250. Why both edge conditions enter the interpolation

**proposition 250.1 (failure of independent interpolation without the edge conditions).** If there is an internal occupation edge or two distinct edges of one mode between the same ordered pair of distinct blocks, the independent within-block spectral permutation mechanism of Theorem 249.1 does not reproduce every mode energy for all physical densities. This failure persists with faithful densities, real exponent $p>1$ and any finite temperature of the affected mode.

Proof. In the internal case select one directed edge $y\to x$ of mode $j$ in one block. Use distinct positive eigenvalues $h>l$ on their span, mixed by a two-level rotation with probabilities $u,1-u$ and $0<u<1$. Use diagonal positive entries elsewhere, and normalize all eigenvalues together. Every other edge of this mode pairs vertices outside the selected span, since the mode is a matching. For $a+b=1$ with $a,b>0$, the actual mixed trace from the edge is
$$
 (u h^a+(1-u)l^a)((1-u)h^b+u l^b).
$$
The permutation average at the fixed eigenprojection probabilities is
$u h^a l^b+(1-u)l^a h^b$. The original value minus that average equals
$u(1-u)(h^a-l^a)(h^b-l^b)>0$. Both original mixed terms carry negative coefficients in the energy. The affine term is preserved. This gives a strict difference for every allowed within-block permutation law with these projection probabilities, since the two distinguished eigenvalues are confined to the selected span.

In the second case, select two directed edges $y_i\to x_i$ with distinct $y_i$ in one block and $x_i$ in the other. Use faithful two-level rotations with nonzero coherences on both selected spans and positive diagonal entries elsewhere. Change the phase on the $x_1,x_2$ coherence by a sign. The block eigenvalues, all their squared occupation overlaps and the affine field terms are fixed. In each original mixed trace, the two physical jumps contribute a cross term
$2\operatorname{Re}((\rho^a)_{x_2x_1}s_1\overline{s_2}(\rho^b)_{y_1y_2})$,
where $s_i$ are the physical jump signs. Choose phases to make this term strictly positive before the sign change. Positive powers of a two-by-two block multiply the original off-diagonal entry by a strictly positive divided difference, so both mixed terms change in the same direction. No other cross term of that mode can cancel because its directed edges are disjoint and the selected coherences are the only ones present. Any independent spectral permutations with the given occupation overlaps give the same averaged energy at both phases. Hence they cannot reproduce both energies. $\square$

Theorem 249.1 extends the fixed-difference interpolation in continuation III Theorem 144.1 by using the separate rank-one interfaces of the physical jumps. Proposition 250.1 concerns exact interpolation with independent spectral permutations. The commuting three-mode state of continuation III Proposition 146.1 supplies a stronger isospectral deficit separation on a different partition.

## 追加锚（本行以下为增补区）

## 251. Which interpolation algebras are invariant under the semigroup

**theorem 251.1 (invariance criterion within the interpolation class).** Under the partition and finite-temperature hypotheses of Theorem 249.1, the signed physical semigroup preserves the occupation-block algebra if and only if every nonsingleton block consists of one bitwise-complement pair. This holds for all permitted choices of the physical signs.

Proof. For vertices $x\ne y$ in a block and a coordinate $j$ with $x_j=y_j$, one of the two jump orientations of mode $j$ sends the matrix unit $|x\rangle\langle y|$ to a nonzero multiple of $|x\oplus e_j\rangle\langle y\oplus e_j|$. Both thermal rates are strictly positive at finite temperature. The two flipped vertices are outside the original block by the no-internal-edge condition. They belong to different blocks by the single-edge condition for the ordered pair, applied in the actual lowering direction. Other modes send the original matrix unit to different ordered pairs, and anticommutator terms are diagonal on the matrix-unit basis. Hence the derivative leaves the algebra. One may also use the positive input $I+\epsilon(|x\rangle\langle y|+|y\rangle\langle x|)$, $0<\epsilon<1$, whose two resulting entries are adjoints. Therefore every pair in an invariant block must differ in every bit. Each vertex has one bitwise complement, forcing the stated block sizes.

Conversely, on an off-diagonal matrix unit between complements, each jump term is zero because the two occupations differ in its active bit. The anticommutator terms preserve its span. The diagonal algebra is invariant for all the monomial jumps. Thus the stated block algebra is invariant under the generator and its exponential. This uses the same weighted observable evolution as in continuation III §150. $\square$

**proposition 251.2 (invariant closure of the even-block example).** For $n\ge3$, take the partition with one block of all even occupations and all odd vertices singleton. The smallest unital star algebra containing this partition algebra and invariant under the physical semigroup is the full occupation-parity commuting algebra. In three modes at zero cap and commuting signs, this closure has positive-input $2\to4$ time strictly greater than $\log(3)/4$, while Theorem 249.1 gives the sharp tracial static energy-to-entropy coefficient one on the original partition algebra.

Proof. The full parity algebra is invariant because every jump flips both occupations of a transferred matrix unit and hence preserves equality of parity of its indices. For the reverse inclusion, fix distinct odd vertices $x,y$ with some common bit. Flipping that bit gives an even matrix unit in the starting algebra. Applying the generator and extracting the $x,y$ entry by the diagonal rank-one projections gives a nonzero multiple of $|x\rangle\langle y|$, as in Theorem 251.1. The only remaining pairs could be complements. For odd $n$ their parities differ. For even $n\ge4$, choose a third odd vertex other than the given pair. It shares some bit with each of them. Multiplying the two already obtained matrix units gives the missing one. This proves the closure.

For the tracial commuting three-mode signs, continuation III Proposition 151.1 gives a positive abelian subalgebra of the full parity algebra with exact time strictly greater than $\log(3)/4$. Its lower bound applies to the closure. The sharper static coefficient in Theorem 249.1 comes from Lemma 143.1 at zero cap. The partition fails invariance exactly at its physical first derivatives, so the invariant-sector integration in §150 cannot use that coefficient on the whole closure. $\square$

## 追加锚（本行以下为增补区）

## 252. A fixed-marginal coherent line through a warm-classical state

This append continues §§246–251 at Theory pin `4cb19158a404a096394670f5011e9605fe941cb5`, with main-repository context pinned at `a5ec62f4bd0fe9710315c168f871a11c80b401c5`. It supplies two different conclusions: a signed oscillation about a fixed warm eigenpinch, and an all-eigenframe positive upper slab of the residual four-root box. The original problem and coefficient are those of Jinsong Wu, [arXiv:2610.33686v1, Remark 3.15, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54). No earlier statement or atom is replaced.

Keep ordinary trace, natural logarithms, warm-first order $00,01,10,11$, and the literal CAR jumps

$$
\begin{gathered}
 e=|0\rangle\langle1|,\quad Z=\operatorname{diag}(1,-1),\quad
 J_w=e\otimes I,\quad J_c=Z\otimes e,\\
 d_w=\operatorname{diag}(1,8)/9,\quad
 d_{c,R}=\operatorname{diag}(1,R^3)/(1+R^3),\quad D_R=d_w\otimes d_{c,R},\\
 \gamma_t=\frac9{4(1+t^3)},\qquad
 \alpha_R=\frac{3(R^2-1)}{4(R^2+R+1)\log R},\\
 E_t(S;J)=\gamma_t\left\{\operatorname{Tr}S(t^3JJ^\ast+J^\ast J)
 -t^2\operatorname{Tr}(S^{2/3}JS^{1/3}J^\ast)
 -t\operatorname{Tr}(S^{1/3}JS^{2/3}J^\ast)\right\},\\
 \Delta_R(S)=E_2(S;J_w)+E_R(S;J_c)-\alpha_R D_{\rm rel}(S\Vert D_R).
 \tag{252.1}
\end{gathered}
$$

These are exactly (246.1), with actual root odds $(2,R)$, actual temperatures $(3\log2,3\log R)$ and common cap $3\log R$. In particular both mixed powers and both Gibbs fields are retained. Set

$$
\begin{gathered}
 b=\frac{200}{10001},\quad c=\frac{9999}{10001},\quad
 f=\frac{128}{4097},\quad d=\frac{4095}{4097},\quad
 p=b^2,\quad h=f^2,\\
 U=\begin{pmatrix}c&ib\\ib&c\end{pmatrix},\quad
 V=\begin{pmatrix}d&if\\if&d\end{pmatrix},\quad
 \zeta=\frac{3+4i}{5},\quad X=Z+\zeta e,\\
 s=(1/16,1,1/8,2),\quad F_k=\operatorname{diag}(s_i^k),\quad
 T=\operatorname{Tr}F_3=\frac{36873}{4096},\\
 B=U\otimes I,\quad C=\operatorname{diag}(I,V),\quad K=BC,\\
 P_0=KF_3K^\ast,\quad H_0=B\begin{pmatrix}0&X\\X^\ast&0\end{pmatrix}B^\ast,
 \quad P=P_0/T,\quad L=H_0/T,\quad \rho_v=P+vL.
 \tag{252.2}
\end{gathered}
$$

**lemma 252.1 (one faithful fixed-marginal fiber).** For every real $|v|\le2^{-15}$, (252.2) is a faithful density with $\lambda_{\min}(\rho_v)>2^{-16}$. Both actual marginals are independent of $v$:

$$
 \tau=U\operatorname{diag}(1/9,8/9)U^\ast,\qquad
 \sigma=\tfrac19d_{c,16}+\tfrac89 Vd_{c,16}V^\ast.
 \tag{252.3}
$$

The pinch in the nondegenerate warm marginal's eigenbasis is always $\Pi_\tau(\rho_v)=P$. For $v\ne0$ these states are classical in neither factor.

Proof. The identities $b^2+c^2=f^2+d^2=1$ make $U,V$ unitary, and the explicit matrix in that warm basis is

$$
 B^\ast\rho_vB=\frac1T
 \begin{pmatrix}
  \operatorname{diag}(1/4096,1)&vX\\
  vX^\ast&V\operatorname{diag}(1/512,8)V^\ast
 \end{pmatrix}.
 \tag{252.4}
$$

The two diagonal block traces are $T/9$ and $8T/9$. Since $\operatorname{Tr}X=0$, the cold partial trace of the off-block vanishes. Its warm partial trace also vanishes, and that partial trace is invariant under conjugation by $B$. This proves (252.3), trace one and the pinch assertion. The $d_{c,16}$ in this state formula stays fixed as $R$ varies; the physical jump coefficient and reference in (252.1) still use the actual $R$.

The eigenvalues of $P$ in the displayed root order are $(1,4096,8,32768)/36873$. Moreover

$$
 4I-X^\ast X=\begin{pmatrix}3&-\zeta\\-\bar\zeta&2\end{pmatrix}>0
$$

by its first minor and determinant $5$. Hence $\|H_0\|_{\rm op}=\|X\|_{\rm op}<2$, and $T>8$ gives $\|L\|_{\rm op}<1/4$. Weyl's inequality now gives

$$
 \lambda_{\min}(\rho_v)>\frac1{36873}-2^{-17}>2^{-16}.
 \tag{252.5}
$$

For $v\ne0$ the commutator with $\tau\otimes I$ has a nonzero off-block, since the two warm eigenvalues differ by $7/9$. A state classical in a factor commutes with its own marginal on that factor. The upper-left block of the cold commutator in (252.4) is $[\operatorname{diag}(1/4096,1)/T,\sigma]$, which is nonzero for every $v$: indeed $\sigma_{01}=i(8/9)(4095/4097)df\ne0$. This proves the two nonclassicality assertions. The complex entries are not merely removable coordinate phases: writing $\rho'_v=B^\ast\rho_vB$ gives the rephasing invariant

$$
 \operatorname{Im}\big[(\rho'_v)_{02}(\rho'_v)_{23}(\rho'_v)_{30}\big]
 =\frac{3v^2df}{5T^3}\frac{4095}{512}>0\quad(v\ne0).
 \tag{252.6}
$$

Here and below matrix indices in explicit four-by-four calculations are $0,1,2,3$. $\square$

## 253. The full signed first variation in that fiber

**lemma 253.1 (nonzero linear term, uniformly in the cold half-line).** For the line (252.2),

$$
 \left.\frac{d}{dv}\Delta_R(\rho_v)\right|_{v=0}=k_R
 =\frac35 A\left[(8-19p)
 +(1-2p)\frac{42(8-15h)R^2+90(64-85h)R}{1+R^3}\right],
 \quad A=\frac{81920bcdf}{4330529}.
 \tag{253.1}
$$

For every $R\ge16$, $k_R>2^{-15}$.

Proof. Work first at the unnormalized $P_0$. In its root eigenbasis put $H=K^\ast H_0K$, $j=K^\ast JK$ and $F=F_1$. Differentiating the identity $(P_0^{1/3})^3=P_0$ gives the unique solution of

$$
 F^2L_1+FL_1F+L_1F^2=H,\qquad
 (L_1)_{ij}=\frac{H_{ij}}{s_i^2+s_is_j+s_j^2},\qquad
 (L_2)_{ij}=\frac{(s_i+s_j)H_{ij}}{s_i^2+s_is_j+s_j^2}.
 \tag{253.2}
$$

Thus $L_1=D(P_0^{1/3})[H_0]$ and $L_2=D(P_0^{2/3})[H_0]$ in that basis. This is the cubic specialization of continuation III (164.1), including its equal-root limit. Differentiating each of the two original mixed traces, homogeneity gives the density derivatives

$$
\begin{aligned}
 M'_{21}(J)&=T^{-1}\operatorname{Tr}(L_2jFj^\ast+F^2jL_1j^\ast),\\
 M'_{12}(J)&=T^{-1}\operatorname{Tr}(L_1jF^2j^\ast+FjL_2j^\ast).
 \tag{253.3}
\end{aligned}
$$

For clarity, the following supplies the complete finite multiplication yielding (253.1). Put $\ell=c^2-b^2$. Direct conjugation of the literal jumps gives

$$
 j_w=\begin{pmatrix}ibcI&c^2V\\b^2V^\ast&-ibcI\end{pmatrix},\qquad
 j_c=\begin{pmatrix}\ell e&2ibc\,eV\\-2ibc\,V^\ast e&-\ell V^\ast eV\end{pmatrix},\qquad
 H=\begin{pmatrix}0&XV\\V^\ast X^\ast&0\end{pmatrix}.
 \tag{253.4}
$$

One may perform (253.3) by the explicit sums

$$
\begin{aligned}
 TM'_{21}(J)&=\sum_{a,b,q}\big[(L_2)_{ab}j_{bq}s_q\bar j_{aq}
                         +s_a^2j_{ab}(L_1)_{bq}\bar j_{aq}\big],\\
 TM'_{12}(J)&=\sum_{a,b,q}\big[(L_1)_{ab}j_{bq}s_q^2\bar j_{aq}
                         +s_aj_{ab}(L_2)_{bq}\bar j_{aq}\big].
 \tag{253.5}
\end{aligned}
$$

These sums run over $0\le a,b,q\le3$ and involve rational complex arithmetic only. For the off-block direction $X=e$, the only nonzero upper-triangle entries of $H$ are $H_{02}=if$, $H_{03}=d$. Consequently

$$
 (L_1)_{02}=256if/7,\quad (L_1)_{03}=256d/1057,\quad
 (L_2)_{02}=48if/7,\quad (L_2)_{03}=528d/1057,
$$

with their adjoints as the other nonzero entries. Substitution in (253.5), collecting with $c^2=1-b^2$, $d^2=1-f^2$, gives

$$
\begin{array}{c|ccc}
 X&-M'_{21}(J_w)-\tfrac12M'_{12}(J_w)&-\tfrac94M'_{21}(J_c)&-\tfrac94M'_{12}(J_c)\\ \hline
 e&A(8-19p)&42A(1-2p)(8-15h)&90A(1-2p)(64-85h)\\
 Z&0&0&0\\
 ie&0&0&0
\end{array}
 \tag{253.6}
$$

For the second row use $XV=\left(\begin{smallmatrix}d&if\\-if&-d\end{smallmatrix}\right)$ in (253.2); for the third use $XV=\left(\begin{smallmatrix}-f&id\\0&0\end{smallmatrix}\right)$. Equations (253.2), (253.4), (253.5) specify every entry and summand of this table; the denominator in $A$ is $4330529=7\cdot151\cdot4097$. The three columns are respectively the warm derivative and the coefficients of $R^2/(1+R^3)$ and $R/(1+R^3)$ in the cold derivative. In particular the two cold mixed powers have not been merged or discarded.

All diagonal entries of $H$ vanish, so $\operatorname{Tr}L=\operatorname{Tr}(L\log P)=0$. The entropy first variation is therefore zero. Lemma 252.1 makes both Gibbs-field variations zero. Each affine energy term also depends only on the corresponding actual occupation and has zero variation. Apply real linearity to $X=Z+(3/5)e+(4/5)ie$ in (253.6) to obtain (253.1). All its cold coefficients are positive, because $p<1/2$, $8-19p>0$, $8-15h>0$, $64-85h>0$. Finally its warm term alone is

$$
 k_\infty=\frac35 A(8-19p)
 =\frac{5883797834148750557184000}{103883972418877625074907841623}
 >2^{-15}.
 \tag{253.7}
$$

This proves the asserted uniform strict bound by an exact rational comparison. $\square$

## 254. Quantitative oscillation and failure of a quadratic pinching price

**theorem 254.1 (two-sided oscillation at the same physical eigenpinch).** For every actual $R\ge16$ and every $0<u\le2^{-52}$, the fixed-marginal family (252.2) satisfies

$$
 \Delta_R(\rho_{-u})<\Delta_R(P)-2^{-16}u,
 \qquad
 \Delta_R(\rho_u)>\Delta_R(P)+2^{-16}u.
 \tag{254.1}
$$

In particular $S_n=\rho_{(-1)^n2^{-n}}$, $n\ge52$, converges to $P$ with the same two actual marginals and the same warm eigenpinch, and $\Delta_R(S_n)-\Delta_R(P)$ alternates in sign with magnitude greater than $2^{-n-16}$. At $R=16$ all these states have $\Delta_{16}(S_n)>541/10^6$.

Proof. On the whole segment $|v|\le2^{-15}$, Lemma 252.1 gives $\rho_v\ge mI$, $m=2^{-16}$, $\|\rho_v\|_{\rm op}\le1$ and $\|L\|_{\rm op}<1/4$. For $0<q<1$ the positive-resolvent integral for $S^q$ gives

$$
\begin{aligned}
 \|D(S^q)[L]\|_{\rm op}&\le q m^{q-1}\|L\|_{\rm op},\\
 \|D^2(S^q)[L,L]\|_{\rm op}&\le q(1-q)m^{q-2}\|L\|_{\rm op}^2.
 \tag{254.2}
\end{aligned}
$$

Indeed differentiation of $S(S+tI)^{-1}=I-t(S+tI)^{-1}$ gives integrands bounded by $t^q\|L\|/(m+t)^2$ and $2t^q\|L\|^2/(m+t)^3$ after multiplication by $\sin(\pi q)/\pi$. Their scalar integrals are $qm^{q-1}$ and $q(1-q)m^{q-2}$, respectively. This proves the bounds without any commutation assumption. At $q=1/3,2/3$ they are less than $2^{14}$ and $2^{28}$. The second derivative of each mixed trace has terms with coefficients $1,2,1$. Since the dimension is four and $\|J\|_{\rm op}=1$, its absolute value is at most

$$
 4(2^{28}+2\cdot2^{28}+2^{28})=2^{32}.
$$

The total magnitude of the four mixed-trace coefficients is at most $1+1/2+9/4+9/4=6$ for $R\ge16$. The log-resolvent formula also gives

$$
 0\le\frac{d^2}{dv^2}\operatorname{Tr}(\rho_v\log\rho_v)
 =\operatorname{Tr}L\,D\log(\rho_v)[L]
 \le\frac{4\|L\|_{\rm op}^2}{m}<2^{14}.
 \tag{254.3}
$$

For example, the integrand is $\operatorname{Tr}L(\rho_v+tI)^{-1}L(\rho_v+tI)^{-1}$, nonnegative after a symmetric conjugation and at most $4\|L\|^2/(m+t)^2$. All other field and energy terms are affine. Since $0<\alpha_R<3/(4\log R)<1$, these estimates imply

$$
 \left|\frac{d^2}{dv^2}\Delta_R(\rho_v)\right|<6\cdot2^{32}+2^{14}<2^{37}.
$$

Taylor's integral remainder and Lemma 253.1 therefore give

$$
 \big|\Delta_R(\rho_v)-\Delta_R(P)-k_Rv\big|<2^{36}v^2
 \le2^{-16}|v|\quad(0<|v|\le2^{-52}).
 \tag{254.4}
$$

Together with $k_R>2^{-15}$ this proves both signs in (254.1), and hence the alternating sequence.

For the positivity assertion let $a=1/4097$ and $q=\sigma_{00}=76423169/68769820673$. The spectrum of $P$ is exactly that of $D_{16}$, so

$$
 D_{\rm rel}(P\Vert D_{16})=3\log2\,\frac{7p}{9}+12\log2\,(q-a).
$$

In the root basis, direct expansion of (252.1) gives the exact rational energy formula

$$
 E_t(P;J)=\frac{\gamma_t}{T}\sum_{i,j}(ts_i-s_j)^2(ts_i+s_j)|j_{ij}|^2.
 \tag{254.5}
$$

Use (253.4) in this finite sum and $\alpha_{16}\log2=255/1456$ to obtain

$$
 \Delta_{16}(P)=
 \frac{1153683150190435093811713404183900}{2128212562216966477516350649313630893}
 >\frac{542}{10^6}.
 \tag{254.6}
$$

Formula (253.1) also gives $k_{16}=2601165271148144935393604564680704000/7144082154045092316333540460415195272279<1/1000$. Thus (254.4) bounds either signed change by less than $10^{-6}$ on the stated segment, proving $\Delta_{16}(S_n)>541/10^6$. The oscillation is about a strictly positive original deficit. $\square$

**corollary 254.2 (no locally uniform quadratic correction at the warm eigenpinch).** For any fixed $R\ge16$ there is no finite constant $C$, valid on a relative neighborhood of $P$ in its fixed-actual-marginal fiber, such that

$$
 \Delta_R(\rho)\ge\Delta_R(\Pi_\tau\rho)-C D_{\rm rel}(\rho\Vert\Pi_\tau\rho).
 \tag{254.7}
$$

The same failure holds with relative entropy replaced by squared Hilbert–Schmidt distance, squared warm off-block norm, or squared commutator with the actual warm marginal. In particular monotonicity under that pinch fails.

Proof. Since $\operatorname{Tr}X^\ast X=3$, (252.4) gives exactly

$$
 \|\rho_v-P\|_{\rm HS}^2=6v^2/T^2,\quad
 \|(\rho'_v)_{01}^{\rm block}\|_{\rm HS}^2=3v^2/T^2,\quad
 \|[\rho_v,\tau\otimes I]\|_{\rm HS}^2=(7/9)^2\,6v^2/T^2.
 \tag{254.8}
$$

Here the block is the full two-by-two warm off-block $vX/T$. Because $\log P$ is block diagonal in that basis,

$$
 D_{\rm rel}(\rho_v\Vert P)=\operatorname{Tr}(\rho_v\log\rho_v)-\operatorname{Tr}(P\log P).
$$

Its first derivative vanishes at zero, and (254.3) gives $0<D_{\rm rel}(\rho_v\Vert P)\le2^{13}v^2$ for $v\ne0$. Positivity is strict by the equality condition in relative entropy. Along $\rho_{-u}$, (254.1) implies

$$
 \frac{\Delta_R(P)-\Delta_R(\rho_{-u})}{D_{\rm rel}(\rho_{-u}\Vert P)}
 >\frac{2^{-29}}{u}\longrightarrow\infty.
$$

Equations (254.8) prove the other failures in the same way. This extends the cold-eigenpinch obstruction of continuation III Proposition 164.1 to the actual warm eigenpinch after Theorem 247.1; unequal Gibbs fields prevent obtaining this assertion merely by exchanging the two factors. It obstructs a proof strategy, not the Wu inequality. $\square$

## 255. A coupled physical-transition lower bound

For the rest of this append fix actual odds $(2,16)$, so $\gamma_w=1/4$, $\gamma_c=9/16388$, $\alpha=255/(1456\log2)$ and $\Delta=\Delta_{16}$. Independently of the letters used in (252.2), write an ordered root list as $x=(r,1,c,cu)$, put $m_i=x_i^3$, $T=\sum_i m_i$, and $\lambda_i=m_i/T$.

**lemma 255.1 (exact costs and shared CAR budgets).** For any orthonormal complex eigenframe $\psi_i$ of the physical density, set

$$
 W_{ij}=|\langle\psi_i,J_w\psi_j\rangle|^2,\qquad
 C_{ij}=|\langle\psi_i,J_c\psi_j\rangle|^2.
$$

With target index first, the full original deficit is

$$
\begin{aligned}
 T\Delta(\rho)&=\sum_{ij}a^w_{ij}W_{ij}+\sum_{ij}a^c_{ij}C_{ij}+\alpha\mathcal H,\\
 a^w_{ij}&=\tfrac14(2x_i-x_j)^2(2x_i+x_j)-\tfrac{765}{1456}x_i^3,\\
 a^c_{ij}&=\tfrac9{16388}(16x_i-x_j)^2(16x_i+x_j)-\tfrac{765}{364}x_i^3,\\
 \mathcal H&=T\log T-\sum_i m_i\log m_i
 -T\left[\log(9/8)+\log(4097/4096)\right].
 \tag{255.1}
\end{aligned}
$$

In addition to nonnegativity, the two transition matrices of this same eigenframe satisfy

$$
\begin{gathered}
 \sum_j(W_{ij}+W_{ji})=\sum_j(C_{ij}+C_{ji})=1\quad(0\le i\le3),\\
 W_{ii}+C_{ii}\le\tfrac14,\\
 W_{ij}+W_{ji}+C_{ij}+C_{ji}\le1\quad(i<j).
 \tag{255.2}
\end{gathered}
$$

Proof. Spectral expansion gives (254.5) with the roots $x_i$ for each mode, because

$$
 (tx_i-x_j)^2(tx_i+x_j)=t^3x_i^3+x_j^3-t^2x_i^2x_j-tx_ix_j^2.
$$

The actual empty occupations are $w=T^{-1}\sum_{ij}m_iW_{ij}$ and $q=T^{-1}\sum_{ij}m_iC_{ij}$. The physical Gibbs matrix therefore gives exactly

$$
 D_{\rm rel}(\rho\Vert D_{16})=
 \sum_i\lambda_i\log\lambda_i+\log(9/8)+\log(4097/4096)
 +3(\log2)w+12(\log2)q.
$$

Insert the energies and $\alpha\log2=255/1456$ to get (255.1). Neither actual occupation has been replaced by spectral mass or a marginal eigenvalue.

The identities $J_jJ_j^\ast+J_j^\ast J_j=I$ give the eight equalities in (255.2), and summing shows that each transition matrix has total mass two. For the inequalities, write $\psi=(a,b,c,d)$ and $\phi=(x,y,z,t)$, and let $\mathcal S$ be the sum of the four squared transition amplitudes, two orientations for each of the literal jumps. Direct expansion, as in continuation III Lemma 125.1, gives

$$
 \|\psi\|^2\|\phi\|^2-\mathcal S
 =|at-dx-bz+cy|^2+|\bar a x+\bar d t|^2+|\bar b y+\bar c z|^2.
 \tag{255.3}
$$

For unit vectors this proves each pair bound. For $\phi=\psi$ the first square is zero and the other two sum to $A^2+(1-A)^2\ge1/2$, where $A=|a|^2+|d|^2$. Now $\mathcal S=2(W_{ii}+C_{ii})$, giving the loop bound. This also explains why the two transitions must share one physical frame; two independently optimized transition systems need not satisfy these budgets. $\square$

## 256. Exact finite proof for every eigenframe in the upper slab

**theorem 256.1 (closed upper slab with a strict original deficit margin).** Every faithful complex two-mode density whose ordered cubic roots, divided by the second root, are $(r,1,c,cu)$ with

$$
 (r,c,u)\in\Omega=
 [49/25,51/25]\times[3/20,1/5]\times[4/25,41/50]
 \tag{256.1}
$$

satisfies $\Delta_{16}(\rho)>1/100000$. There is no restriction on its joint eigenframe, either actual marginal, either occupation, or either coherence.

Proof. The analytic reduction and all finite acceptance rules are specified here. The finite rational data are the six polynomial dual families and 517 leaves in [coupled-dual-certificate.json](../wu-warm-coherence-evidence/dual/coupled-dual-certificate.json); the standard-library [audit_certificate.py](../wu-warm-coherence-evidence/dual/audit_certificate.py) implements the recurrence below without an optimizer or imports from the proposer.

Put the sixteen entries of $W$ in row-major order, followed by the sixteen entries of $C$, in a vector $v\ge0$. Let $Av=\mathbf1$ be the eight equalities in (255.2), with warm rows $0,1,2,3$ first and cold rows second. Let $Bv\le b$ contain the ten shared inequalities in the exact order

$$
 (\mathrm{loop}\ 0),\ (\mathrm{loop}\ 1),\ (\mathrm{pair}\ 1,0),\
 (\mathrm{loop}\ 2),\ (\mathrm{pair}\ 2,0),\ (\mathrm{pair}\ 2,1),\
 (\mathrm{loop}\ 3),\ (\mathrm{pair}\ 3,0),\ (\mathrm{pair}\ 3,1),\ (\mathrm{pair}\ 3,2).
 \tag{256.2}
$$

Each loop row has right side $1/4$ and each pair row has right side $1$. All entries of $B$ are nonnegative. Each column belonging to one jump has column sum two in that jump's four rows of $A$, including a diagonal column, whose single row entry is two. The cost vector $a$ is the corresponding ordering of (255.1).

Each JSON polynomial is a list of rows $[n_1,n_2,n_3,q]$ representing $q r^{n_1}c^{n_2}u^{n_3}$; $q$ is an exact rational string and an empty list is zero. Each family contains eight `eq` polynomials $y_i$ and ten `ub` polynomials $z_l$. Their coordinate degrees, as well as those of all polynomials bounded below, are at most $(3,3,3)$.

Here is an exact polynomial bounding operation. On a closed cell $Q=\prod_j[l_j,l_j+h_j]$, write $p(x)=\sum_n p_nx^n$ and form

$$
 q_a=\sum_{n\ge a}p_n\prod_{j=1}^3\binom{n_j}{a_j}l_j^{n_j-a_j}h_j^{a_j},\qquad
 \beta_k=\sum_{a\le k}q_a\prod_{j=1}^3\frac{\binom{k_j}{a_j}}{\binom3{a_j}}
 \quad(0\le k_j\le3).
 \tag{256.3}
$$

The first formula substitutes $x_j=l_j+h_jt_j$ in the power basis; the second converts that basis to tensor Bernstein degree $(3,3,3)$. Define $\operatorname{lo}_Q(p)=\min_k\beta_k$, $\operatorname{hi}_Q(p)=\max_k\beta_k$. The Bernstein basis is nonnegative and sums to one on $[0,1]^3$, so these are rigorous pointwise bounds on $p$, obtained by rational arithmetic.

For a leaf $Q$ using one stored family, compute

$$
\begin{gathered}
 \delta_l=\max(0,\operatorname{hi}_Q(z_l)),\qquad
 s_k=a_k-\sum_i y_iA_{ik}-\sum_l z_lB_{lk},\\
 \epsilon_m=\max\bigl(0,\max_{k\text{ in jump }m}[-\operatorname{lo}_Q(s_k)]\bigr),\\
 O_Q=\sum_i y_i+\sum_l b_lz_l,\qquad
 R_Q=\sum_l b_l\delta_l+2\epsilon_w+2\epsilon_c.
 \tag{256.4}
\end{gathered}
$$

These corrections turn the proposed dual into an exact feasible dual at every point of the cell: replace $z_l$ by $z_l-\delta_l\le0$ and each of the four equality multipliers of jump $m$ by $y_i-\epsilon_m/2$. The corrected slack in column $k$ is

$$
 s_k+\epsilon_m+\sum_l\delta_lB_{lk}\ge0.
$$

Multiply $Av=\mathbf1$, $Bv\le b$, $v\ge0$ by these corrected multipliers and slacks. Negative upper multipliers reverse the upper inequalities, giving the rigorous lower bound

$$
 a\cdot v\ge O_Q-R_Q.
 \tag{256.5}
$$

No physical realizability of an arbitrary feasible $v$ is assumed: enlarging the physical set is valid for this lower bound.

The entropy term is enclosed as follows, using only rational logarithm brackets. For $1\le y\le2$, put $z=(y-1)/(y+1)$ and iterate $w_0=z$, $S_0=0$,

$$
 S_{j+1}=S_j+\frac{2w_j}{2j+1},\qquad w_{j+1}=w_jz^2\quad(0\le j<40).
$$

The positive atanh series gives

$$
 S_{40}\le\log y\le S_{40}+\frac{2w_{40}}{81(1-z^2)}.
 \tag{256.6}
$$

First enclose $\log2$ by this formula at $y=2$. For any rational $x\ge1$, write exactly $x=2^ey$ with integer $e\ge0$ and $1\le y<2$, and add $e$ times the respective bounds for $\log2$. For $0<x<1$ negate and reverse the bounds for $1/x$. Round lower bounds down and upper bounds up to the grid $10^{-36}\mathbb Z$, by integer floor and ceiling. Denote the resulting brackets by $\ell(x),h(x)$. These operations and (256.6) are a complete finite logarithm recurrence; no floating-point predicate is involved.

If $Q=[r_-,r_+]\times[c_-,c_+]\times[u_-,u_+]$, the exact mass ranges $[a_i,b_i]$ are

$$
 [r_-^3,r_+^3],\quad[1,1],\quad[c_-^3,c_+^3],\quad[(c_-u_-)^3,(c_+u_+)^3].
$$

Set $T_0=\tfrac12\sum_i(a_i+b_i)$. For $a_i<b_i$ let $L_i(m)$ be the affine chord with endpoint values $-a_ih(a_i)$ and $-b_ih(b_i)$; for equal endpoints use that constant value. Concavity of $-m\log m$ gives $-m_i\log m_i\ge L_i(m_i)$. Convexity of $T\log T$ gives its tangent lower bound at $T_0$. Consequently the rational polynomial

$$
 Q_Q=T\left[\ell(T_0)+1-h(9/8)-h(4097/4096)\right]-T_0+\sum_i L_i(m_i)
 \tag{256.7}
$$

satisfies $Q_Q\le\mathcal H$ throughout the cell. This estimate keeps the mass dependence coupled to the transition costs. The checker requires $\operatorname{lo}_Q(Q_Q)>0$. Thus $\mathcal H\ge Q_Q>0$ and, with $\alpha_-=255/(1456h(2))\le\alpha$, (255.1) and (256.5) give

$$
 T\Delta\ge O_Q-R_Q+\alpha_-Q_Q.
$$

The final acceptance test on each leaf is exactly

$$
 \operatorname{lo}_Q\left(O_Q-R_Q+\alpha_-Q_Q-\frac{T}{100000}\right)>0.
 \tag{256.8}
$$

For completeness the leaf boxes themselves are reconstructed by an exact recurrence. Start at $\Omega$. At each path bit choose the coordinate maximizing current side length divided by its original side length, breaking ties by the first coordinate in $(r,c,u)$ order. Bisect that side at its rational midpoint; bit `0` takes the lower closed half and bit `1` the upper closed half. Check that all paths are distinct binary words, no leaf is a prefix of another, and every internal prefix has both children among the prefixes or leaves. The empty path must be present as a prefix or leaf. Induction up this finite tree proves that the closed leaves cover $\Omega$, including every shared boundary.

The complete finite checker is therefore: parse the rational families; check this tree; for each leaf reconstruct its box, compute (256.3)–(256.4), check $R_Q$ against its stored `correction`, construct (256.7), and require its positive lower bound and (256.8). Stored `lower` fields are not premises: the audit recomputes the bounds using (256.6). On the linked certificate this computation has six families, 517 leaves, maximum depth 18, exact Kraft sum $\sum_Q2^{-\mathrm{depth}(Q)}=1$, and minimum value in (256.8)

$$
 \frac{126148308991845679005730498344864863486520889562679931}
 {168401031208150762174204155797649423935067352596480000000000}>0.
 \tag{256.9}
$$

The JSON bytes have SHA-256 `fa24be37bff04af6919c741ece7f586c61039b9250952714adbaad77fce1b0aa`. From the directory containing this manuscript the finite replay is

```sh
cd ../wu-warm-coherence-evidence/dual
python3 audit_certificate.py
```

It reads the certificate in its current directory and uses Python's standard-library exact fractions. The recurrence and the data, rather than the floating-point process that proposed the families, constitute the finite proof. Every point of $\Omega$ belongs to a passing leaf, so $T\Delta>T/100000$ there. Since $T>0$, the theorem follows for every physical complex eigenframe. $\square$

## 257. Dependencies, original-observable scope, and the open frontier

The fixed-marginal formulas, divided differences, resolvent estimates and Taylor argument in §§252–254 give the analytic proof of the oscillation without reference to a private filesystem. Continuation III §164 retains priority for its different cold-eigenpinch obstruction and divided-difference method. The warm-classical positivity input remains Theorem 247.1; the oscillation adds no negative-deficit state. The coupled slab argument in §§255–256 uses the physical normalization and complex CAR identity already present in continuation III §§124–125, the residual box in §136, and the actual Gibbs fields throughout. It does not assume an entropy-optimized POVM cut, a warm-classical decomposition, or the general Wu sign.

These are the prepared 6 December 2026 fixed-marginal and coupled-dual arguments, with the analytic derivation and exact finite recurrence included here. The source proofs' symbolic/rational coherent replay and the standard-library slab audit were run successfully in preparing this append. Those replays check algebra and the finite inequalities; the continuum claims also use the analytic arguments above. The controller's separate review, acceptance and publication are distinct steps. No Lean/kernel verification or frozen declaration is asserted.

For a positive invertible observable, use exactly the normalization of §246: $Y=D_R^{1/6}XD_R^{1/6}$, $T_X=\operatorname{Tr}Y^3$ and $\rho=Y^3/T_X$. Its original homogeneous deficit is $T_X\Delta_R(\rho)$. Conversely every faithful density displayed here is realized by $X=D_R^{-1/6}\rho^{1/3}D_R^{-1/6}$ with $T_X=1$. Thus the conclusions concern the original positive-invertible domain and its stated coefficient, not an independently chosen scalar objective.

The slab theorem removes the entire $c\ge3/20$ part of the inherited residual box at odds $(2,16)$, for every eigenframe. Combining it with continuation III §136 leaves the possible full-rank nonpositive case inside

$$
 49/25<r<51/25,\qquad 7/100<c<3/20,\qquad 4/25<u<41/50,
 \tag{257.1}
$$

subject also to all previously proved physical cuts. Theorem 247.1 excludes warm-classical states there. No arbitrary-coherent positivity theorem for the remaining region is supplied: the family in §§252–254 itself has middle-low root ratio near $1/8<3/20$. Its linear signed term shows that a quadratic price relative to its own warm eigenpinch cannot bridge that gap. A further method must control that signed first-order contribution or choose a different comparison. Arbitrary temperatures, general exponents, and Wu's unrestricted conjecture remain open here.

## 追加锚（本行以下为增补区）

## 258. A physical rank-two projection cut below the upper slab

This append continues §§252–257 at published Theory merge `25080e2a6ee62e37a24fc8512005a82223e394f8`, with main-repository context `a5ec62f4bd0fe9710315c168f871a11c80b401c5`. It adds a strict lower closed slab to Theorem 256.1 by strengthening its necessary physical-transition constraints. Earlier text, numbering, authorship and atom bytes remain unchanged. The original problem is Jinsong Wu, [arXiv:2610.33686v1, Remark 3.15, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54).

Keep ordinary trace, natural logarithms, warm-first order $00,01,10,11$, and exactly the physical cubic functional of (252.1) at actual root odds $(2,16)$:

$$
\begin{gathered}
 e=|0\rangle\langle1|,\quad Z=\operatorname{diag}(1,-1),\quad
 J_w=e\otimes I,\quad J_c=Z\otimes e,\\
 D=\frac{\operatorname{diag}(1,8)}9\otimes
       \frac{\operatorname{diag}(1,4096)}{4097},\qquad
 \gamma_t=\frac9{4(1+t^3)},\qquad \alpha=\frac{255}{1456\log2},\\
 E_t(\rho;J)=\gamma_t\left\{\operatorname{Tr}\rho(t^3JJ^\ast+J^\ast J)
 -t^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^\ast)
 -t\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^\ast)\right\},\\
 \Delta(\rho)=E_2(\rho;J_w)+E_{16}(\rho;J_c)
 -\alpha\operatorname{Tr}\rho(\log\rho-\log D).
 \tag{258.1}
\end{gathered}
$$

For an actual orthonormal complex eigenframe $\psi_0,\ldots,\psi_3$, use the target-first transitions $W,C$ of Lemma 255.1. The spectral variable $r$ in $x=(r,1,c,cu)$ is not a change of the fixed physical odds. Put $m_i=x_i^3$, $T=\sum_i m_i$ and $\lambda_i=m_i/T$. We use (255.1) without alteration:

$$
 T\Delta=a\cdot v+\alpha\mathcal H,\qquad
 v=(W_{00},\ldots,W_{33},C_{00},\ldots,C_{33}),\qquad
 \mathcal H=T\log T-\sum_i m_i\log m_i-T\log K,
 \quad K=\frac98\frac{4097}{4096}.
 \tag{258.2}
$$

In particular its warm and cold field coefficients remain $765/1456$ and $765/364$. Indeed the actual empty occupations are $w=T^{-1}\sum_{ij}m_iW_{ij}$ and $q=T^{-1}\sum_{ij}m_iC_{ij}$, and

$$
 D_{\rm rel}(\rho\Vert D)=\sum_i\lambda_i\log\lambda_i+\log K
                         +3(\log2)w+12(\log2)q.
 \tag{258.3}
$$

**lemma 258.1 (shared projection cut for every complex eigenframe).** Every physical pair $W,C$ satisfies, in addition to (255.2),

$$
 4(W_{10}+W_{32})+
 \sum_{i\in\{1,3\},\ j\in\{0,2\}}(C_{ij}+C_{ji})\le8.
 \tag{258.4}
$$

Proof. Let $R$ be the orthogonal projection onto $\operatorname{span}(\psi_1,\psi_3)$ and $P=J_wJ_w^\ast=|0\rangle\langle0|\otimes I$. Both have rank two. Set $\eta=2-\operatorname{Tr}(RP)\ge0$. Since $P$ commutes with the literal cold jump, $[J_c,R]=[J_c,R-P]$. For any Hermitian $H$,

$$
\begin{aligned}
 \|[J_c,H]\|_{\rm HS}^2
 &\le2\|J_cH\|_{\rm HS}^2+2\|HJ_c\|_{\rm HS}^2\\
 &=2\operatorname{Tr}\bigl(H^2(J_c^\ast J_c+J_cJ_c^\ast)\bigr)
 =2\operatorname{Tr}H^2.
\end{aligned}
$$

Here $J_c^\ast J_c+J_cJ_c^\ast=I$. Also

$$
 \operatorname{Tr}(R-P)^2=4-2\operatorname{Tr}(RP)=2\eta.
$$

In the actual $\psi$ basis the entries of $[J_c,R]$ are the entries of $J_c$ multiplied by the difference of the two corresponding projection indicators. Thus its squared Hilbert–Schmidt norm is exactly the cold cross sum $L_C$ in (258.4), and $L_C\le4\eta$. Cauchy–Schwarz gives

$$
 W_{10}\le\|J_w^\ast\psi_1\|^2=\langle\psi_1,P\psi_1\rangle,
 \qquad
 W_{32}\le\|J_w^\ast\psi_3\|^2=\langle\psi_3,P\psi_3\rangle.
$$

Consequently $W_{10}+W_{32}\le\operatorname{Tr}(RP)=2-\eta$, and adding the two bounds proves (258.4). Both estimates use the same rank-two projection in the same physical frame. The proof applies to arbitrary complex phases and requires no parity or marginal commutation. It gives a necessary cut, not a characterization of realizable transition tables. $\square$

## 259. An exact strict inequality on the lower closed slab

**theorem 259.1 (all-complex-eigenframe lower slab).** Every faithful complex trace-one two-mode density whose ordered cubic roots, divided by the second root, are $(r,1,c,cu)$ with

$$
 (r,c,u)\in\Omega_-=
 [49/25,51/25]\times[73/500,3/20]\times[4/25,41/50]
 \tag{259.1}
$$

satisfies the full original inequality $\Delta(\rho)>1/10000000$. Its joint eigenframe, actual marginals, occupations and coherences are unrestricted.

Proof. Retain the eight equality rows $A$ and the ten upper rows $B$ in the exact ordering (256.2). Append (258.4) as upper row $10$, with right side $8$, obtaining $\widetilde Bv\le\widetilde b$. Its warm entries at row-major columns $4$ and $14$ are $4$; its cold entries are $1$ on precisely the cross pairs in (258.4). All other new entries are zero. Lemmas 255.1 and 258.1 show that every physical frame belongs to this enlarged linear feasible set.

The finite proof objects and replay, relative to this manuscript, are:

[Exact 1,642-leaf lower certificate](../wu-warm-coherence-evidence/lower/lower-certificate.json)

[Exact standard-library replay](../wu-warm-coherence-evidence/lower/exact_replay.py)

Here are the precise changes to the finite proof of Theorem 256.1. Each stored family now has eight `eq` polynomials $y_i$ and eleven `ub` polynomials $z_l$, encoded by the same rational monomial rows. Define the bounds $L_Q,U_Q$ by (256.3), using the actual coordinate degree $d_j$ of each polynomial in place of $3$ in both the binomial denominator and the range $0\le k_j\le d_j$. For the zero polynomial both bounds are zero. Substitution into the power basis followed by this Bernstein conversion still gives rigorous rational bounds, since its basis is nonnegative and sums to one; every coordinate degree is at most three.

Use exactly (256.4)–(256.5), with $(B,b)$ replaced by $(\widetilde B,\widetilde b)$:

$$
\begin{gathered}
 s_k=a_k-\sum_i A_{ik}y_i-\sum_{l=0}^{10}\widetilde B_{lk}z_l,
 \qquad \delta_l=\max(0,U_Q(z_l)),\\
 \epsilon_m=\max\left(0,\max_{k\text{ in jump }m}[-L_Q(s_k)]\right),\\
 O_Q=\sum_i y_i+\sum_{l=0}^{10}\widetilde b_lz_l,\qquad
 R_Q=\sum_{l=0}^{10}\widetilde b_l\delta_l+2\epsilon_w+2\epsilon_c.
 \tag{259.2}
\end{gathered}
$$

Subtracting $\delta_l$ from each upper multiplier makes it nonpositive. Subtracting $\epsilon_m/2$ from the four equality multipliers of jump $m$ increases each of that jump's slacks by $\epsilon_m$, because its equality-column sum is two, including for loops. The additional changes of slack are $\sum_l\delta_l\widetilde B_{lk}\ge0$. The corrected dual is therefore feasible throughout the cell and gives $a\cdot v\ge O_Q-R_Q$. In particular the new upper row contributes $8\delta_{10}$ to the correction; its coefficients $4$ do not alter this argument.

For entropy use the mass ranges, lowered chords and tangent polynomial $Q_Q$ of (256.7), with logarithms enclosed by the forty-term recurrence (256.6) and outward rounding to $10^{-36}\mathbb Z$. More explicitly, for a rational $x>2$ the replay repeatedly divides by two until $1\le y\le2$ and adds the corresponding enclosed multiples of $\log2$; for $x<1$ it negates and reverses the brackets for $1/x$. The endpoint $y=2$ is allowed. This specifies the exact convention used in the readback below. Concavity of $-m\log m$ and convexity of $T\log T$ prove $Q_Q\le\mathcal H$, just as before. The replay requires $L_Q(Q_Q)>0$ before using $\alpha_-=255/(1456h(2))\le\alpha$. Its acceptance predicate is

$$
 L_Q\left(O_Q-R_Q+\alpha_-Q_Q-\frac{T}{10000000}\right)>0.
 \tag{259.3}
$$

All polynomial operations, logarithm bounds and comparisons are operations on integers and exact fractions. Neither `discovery_lower` nor `discovery_repair` stored in a leaf is an acceptance premise: the replay recomputes the slacks, repairs, entropy bound and (259.3). No optimizer is imported on this path.

Starting at the closed box $\Omega_-$, reconstruct each leaf by the bisection rule of Theorem 256.1: split the largest side relative to its original side length, with $(r,c,u)$ tie order; a binary bit selects the lower or upper closed half. The replay checks distinct binary leaf paths, prefix freedom and exact Kraft sum one. To see that these checks imply coverage, extend every path to the common maximum depth. Prefix freedom makes the extensions disjoint, and Kraft sum one says they exhaust all words of that depth. Every closed child remains in its parent and the two closed children cover it. Thus the leaves cover all of $\Omega_-$, including its boundary and shared faces.

The certificate's exact byte pin is SHA-256 `f09db7a3ec078415350c2d5279441a41a9a650b589630ffec5eb9d94f9851152`, with length $416619$ bytes. Readback gives version $1$, precisely the domain (259.1), margin $1/10000000$, five families, $1642$ leaves, maximum depth $21$ and Kraft sum $1$. The replay's SHA-256 is `db2bae8a54cc6176a0a09ad55f9a7f2244ab88e3a4086416f17f96edfea23e8f`. For these bytes the minimum recomputed left side of (259.3), over all leaves, is exactly

$$
 \frac{1390604262822489032850611770957548889004085749118082663069499}
 {9408930115552059569460507084459125261764853760000000000000000000000}>0.
 \tag{259.4}
$$

This is an unnormalized excess above $T/10000000$, not a claim of an attained minimum over physical states. Every physical density with roots in (259.1) belongs to a passing closed leaf, where (258.2), the corrected dual and the entropy bound give $T\Delta>T/10000000$. Division by $T>0$ proves the theorem. $\square$

## 260. Exact separation of the old relaxation, replay, and the remaining frontier

**proposition 260.1 (a rational witness that the physical cut changes the sign).** At the same root parameters

$$
 (r,c,u)=(2,147/1000,2/5),\qquad
 T_\ast=\frac{1125422477559}{125000000000},
 \tag{260.1}
$$

the old relaxation (255.2) has a strictly negative full normalized optimum, whereas adding (258.4) gives an optimum strictly greater than $8/1000000$. Neither asserted optimizer is claimed to be a physical eigenframe.

Proof. All unlisted entries of the following two tables are zero. The old feasible table is

$$
 W_{10}=W_{32}=1,\qquad
 C_{00}=C_{33}=\tfrac14,\qquad
 C_{20}=C_{21}=C_{31}=\tfrac12.
 \tag{260.2}
$$

Direct substitution verifies all eight equalities and ten upper inequalities of (255.2). Its left side in (258.4) is $17/2>8$, so it is excluded by the new physical cut. For the enlarged relaxation a feasible table is

$$
\begin{gathered}
 W_{10}=1,\quad W_{22}=W_{33}=\tfrac1{20},\quad W_{32}=\tfrac9{10},\\
 C_{00}=C_{33}=\tfrac15,\quad C_{20}=C_{31}=\tfrac35,\quad C_{21}=\tfrac25.
 \tag{260.3}
\end{gathered}
$$

Its new cut is saturated: $4(1+9/10)+2/5=8$. Here is a complete pointwise rational dual check of both optimality claims. Use the row order of (256.2), zero-based indices, and the cost vector $a$ of (255.1) evaluated at (260.1). For the old table take

$$
\begin{aligned}
 y^{(0)}=\big(&-34152609789/93206750000,\ 0,\ -322643979/6500000000000,\ 0,\\
             &-90/21931,\ -24117291/23301687500,\
              -199661454639/87724000000000,\ 14248458583137/23301687500000000\big),\\
 z^{(0)}_2&=-264631131/1664406250,\qquad
 z^{(0)}_6=-111335067369/91022216796875,
 \tag{260.4}
\end{aligned}
$$

with every other upper multiplier zero. For the new table take

$$
\begin{aligned}
 y^{(1)}=\big(&-40088241931873959/109655000000000000,\ 0,\ 148389003/416000000000,\\
             &3178427349973023/7456540000000000000,\ -90/21931,\\
             &-6165450181857303/7456540000000000000,\
              -199661454639/87724000000000,\
              3007423808461143/7456540000000000000\big),\\
 z^{(1)}_2&=-264631131/1664406250,\\
 z^{(1)}_6&=-3008201421291543/3728270000000000000,\\
 z^{(1)}_{10}&=-1552082938142697/7456540000000000000,
 \tag{260.5}
\end{aligned}
$$

again with the remaining upper multipliers zero. All displayed $z$ are negative. Substitution into $s=a-A^{\mathsf T}y-B^{\mathsf T}z$ (using $\widetilde B$ for the new table) gives zero slacks exactly at columns

$$
\begin{aligned}
 Z_0&=\{4,14,16,20,24,25,29,31\},\\
 Z_1&=\{4,10,14,15,16,20,24,25,29,31\}.
\end{aligned}
$$

Every other slack is positive; their respective minima are $21129777207/26000000000000$ and $2340450181857303/3728270000000000000$. These are finite rational checks using the explicit costs (255.1). The table supports lie in the corresponding zero sets, and every upper row with nonzero multiplier is saturated. Primal and dual costs consequently agree. Their exact values are

$$
 d_0=-\frac{12409799270201181}{23301687500000000},\qquad
 d_1=-\frac{610824573076201011}{1147160000000000000}.
 \tag{260.6}
$$

For the fixed masses $(8,1,3176523/1000000000,3176523/15625000000)$ let $\mathcal H_\ast$ be exactly (258.2). Entropy does not depend on the relaxed table at these roots, so the two full normalized optima are exactly $(d_j+\alpha\mathcal H_\ast)/T_\ast$. Applying (256.6) with the stated forty-term, outward-rounded convention gives the rational comparisons

$$
 -\frac4{1000000}<\frac{d_0+\alpha\mathcal H_\ast}{T_\ast}
 <-\frac3{1000000},\qquad
 \frac8{1000000}<\frac{d_1+\alpha\mathcal H_\ast}{T_\ast}
 <\frac9{1000000}.
 \tag{260.7}
$$

Thus the earlier relaxation cannot prove even nonnegativity at this point, whereas the shared projection cut gives a positive lower bound for every physical frame there. The negative table is a relaxation obstruction, not a physical counterexample. Theorem 259.1 supplies the uniform result over the whole closed slab, beyond this pointwise separation. $\square$

For a standard replay, run `python3 exact_replay.py` in the directory containing the linked script. Its no-option branch selects the adjacent lower certificate through the script's own location; it does not open the earlier upper certificate. Its source contains a relative path reserved for the optional `--old` branch, and numerical discovery imports occur only in `--generate`. Neither is needed for the theorem's standard replay. A no-option execution with all writes denied and reads restricted to the linked script, its adjacent certificate and the Python standard library reaches terminal `PASS`, returning the byte pin and exact excess (259.4). No private research-tree dependency is needed on that execution path. The finite proof is the analytic reduction and these rational checks; independent review, ingestion and publication remain separate owner steps, and no Lean/kernel acceptance is asserted.

The original-observable interpretation is unchanged from §257. For $X>0$, set $Y=D^{1/6}XD^{1/6}$, $T_X=\operatorname{Tr}Y^3$ and $\rho=Y^3/T_X$. The original homogeneous Wu deficit is $T_X\Delta(\rho)$, so Theorem 259.1 gives a strict lower bound $T_X/10000000$ whenever this normalized density has roots in (259.1). Conversely $X=D^{-1/6}\rho^{1/3}D^{-1/6}$ realizes every density of the theorem with $T_X=1$. Both mixed-power energy terms and both actual Gibbs fields are retained throughout.

Theorems 256.1 and 259.1 now give strict positivity for all eigenframes over the closed union $73/500\le c\le1/5$ under the stated $r,u$ bounds, with the stronger old margin retained on $c\ge3/20$. Together with continuation III §136, the remaining spectral region for an unresolved arbitrary-coherent sign is

$$
 49/25<r<51/25,\qquad 7/100<c<73/500,\qquad
 4/25<u<41/50,
 \tag{260.8}
$$

subject also to all previously proved physical cuts. The lower slab has $c$-width $1/250$, one twentieth of the requested interval $[7/100,3/20]$; this is only a coordinate-width comparison, not a measure of physical states. Warm-classical states are already nonnegative by Theorem 247.1, with equality exactly at $D$. In particular that known equality must remain in any description of the nonpositive sector: it is not excluded by a strict-positivity argument.

Explicitly,

$$
 D=\frac{\operatorname{diag}(1,4096,8,32768)}{36873},\qquad
 x_D=(2,1,1/8,1/16),\qquad (r,c,u)=(2,1/8,1/2).
 \tag{260.9}
$$

In descending eigenvalue order its only nonzero transitions are $W_{10}=W_{32}=C_{20}=C_{31}=1$. Every directed energy factor $(tx_i-x_j)^2(tx_i+x_j)$ on that support vanishes; also $D_{\rm rel}(D\Vert D)=0$. Hence $\Delta(D)=0$ exactly inside (260.8). A strictly positive uniform theorem over the entire requested lower box is therefore impossible. Nonnegativity on its remaining arbitrary-coherent portion, and the classification of any additional coherent equality cases, are unresolved here. No negative physical deficit has been certified.

Wu retains attribution for the original functional and coefficient; §§255–256 retain attribution for the inherited transition reduction and finite-dual method. The supplied lower-slab proof and exact certificate contribute the projection coupling, the separated relaxation witness and the new slab; the Hilbert–Schmidt estimate itself is elementary, with no literature-wide novelty claim. This append organizes those arguments at the stated published pin. It does not extend the result to arbitrary temperatures, general exponents, additional signed modes, or Wu's unrestricted conjecture.

## 追加锚（本行以下为增补区）

## 261. The exact leading entropy price on a physical fixed-pinch fiber

All traces are ordinary and logarithms natural. Retain Wu's original
functional, coefficients, literal CAR jumps, and physical normalization from
§§246 and 252–255. Work in the actual nondegenerate warm marginal eigenbasis,
conjugating the jumps by the same local unitary. For a faithful warm-classical
seed write P=diag(A_0,B_0), and put

```text
  T(X)=[[0,X],[X*,0]],  V_0={X in M_2(C): tr X=0},
  K_P(X)=integral_0^infinity (A_0+tI)^(-1) X (B_0+tI)^(-1) dt.       (261.1)
```

Fixing the warm pinch fixes both diagonal blocks and the cold marginal;
fixing the warm marginal additionally imposes precisely tr X=0. Thus the
entire physical fixed-pinch, fixed-two-marginal fiber is
{P+T(X)>=0: X in V_0}. Its warm marginal and its actual eigenbasis are fixed.
In separate orthonormal eigenbases of A_0 and B_0, K_P has positive real
multipliers

```text
  k_ij=(log a_i-log b_j)/(a_i-b_j),  k_ij=1/a_i if a_i=b_j.         (261.2)
```

It is therefore positive definite and self-adjoint for the complex
Hilbert–Schmidt inner product <X,Y>=tr X*Y. The log-resolvent derivative gives

```text
  D(P+T(X)||P)=<X,K_P X>+O(||X||_HS^4).                           (261.3)
```

Indeed the first derivative vanishes and the second derivative is
2<X,K_P X>. Smoothness on a fixed positive spectral neighborhood gives a
uniform Taylor remainder. Conjugation by diag(I,-I) fixes P and takes
T(X) to -T(X); relative entropy is unchanged, so the cubic term also vanishes.

**theorem 261.1 (sharp local price and a matching physical direction).**
Fix the actual temperatures and let F be the original deficit. Represent
its first derivative by F'(P)[T(X)]=2 Re<G,X>. Define, over complex matrices,

```text
  lambda=tr K_P^(-1)(G)/tr K_P^(-1)(I),
  H=K_P^(-1)(G-lambda I),  beta^2=<H,K_P H>.                       (261.4)
```

Then tr H=0, the denominator is strictly positive, and

```text
  sup { F(P)-F(P+T(X)) : X in V_0, P+T(X)>=0,
                          D(P+T(X)||P)<=epsilon }
       =2 beta sqrt(epsilon)+O(epsilon).                         (261.5)
```

For beta>0 a matching direction is X_epsilon=-t_epsilon H, where
t_epsilon>0 is the small solution of
D(P-t_epsilon T(H)||P)=epsilon. It is physical, and
t_epsilon=sqrt(epsilon)/beta+O(epsilon^(3/2)). The constants here can
depend on P and the fixed temperatures.

Proof. Positivity and self-adjointness of K_P^(-1) give
tr K_P^(-1)(I)=<I,K_P^(-1)I>>0. Equations (261.4) give tr H=0 and, on V_0,
<G,X>=<H,K_P X>. Quantum Pinsker implies
||T(X)||_HS<=||T(X)||_1<=sqrt(2 epsilon), so every sufficiently small
entropy sublevel lies in the faithful neighborhood. Taylor's theorem gives
F(P+T(X))=F(P)+2 Re<H,K_P X>+O(||X||_HS^2).
Equation (261.3) and Cauchy–Schwarz for K_P give the upper bound.
On the ray -H, (261.3) gives D=beta^2 t^2+O(t^4), with positive derivative
for small t>0. Its unique small inverse defines t_epsilon and supplies the
matching lower bound. If beta=0, X=0 gives the lower bound zero and
Taylor's theorem gives an O(epsilon) upper bound. Consequently a locally
finite linear-in-entropy price on this fiber exists exactly when G is a
complex scalar multiple of I. The multiplier lambda need not be real. □

Here is a finite exact recipe for G in the family of §252. It also makes
(261.4) reusable without numerical differentiation. Set
s=(1/16,1,1/8,2), F_1=diag(s), F_2=diag(s^2),
C_0=diag(I,V), B=U tensor I and K_0=B C_0, with U,V as in §252.
For j=K_0* J K_0 define the self-adjoint divided-difference maps

```text
  (L_1 A)_ij=A_ij/(s_i^2+s_i s_j+s_j^2),
  (L_2 A)_ij=(s_i+s_j)A_ij/(s_i^2+s_i s_j+s_j^2),
  M_21(j)=L_2(j F_1 j*)+L_1(j* F_2 j),
  M_12(j)=L_1(j F_2 j*)+L_2(j* F_1 j).                            (261.6)
```

Write [M]_01 for the upper warm two-by-two block, and put

```text
  G_w=[C_0(-M_21(j_w)-M_12(j_w)/2)C_0*]_01,
  G_2=[C_0(-9 M_21(j_c)/4)C_0*]_01,
  G_1=[C_0(-9 M_12(j_c)/4)C_0*]_01,
  G_R=G_w+(R^2 G_2+R G_1)/(1+R^3).                               (261.7)
```

These are rational complex matrices for rational R. Homogeneity cancels the
normalizing trace in their gradient calculation. On V_0 all affine energy
and Gibbs-field variations vanish, while log P is warm-block diagonal;
hence (261.7) represents the full original deficit derivative. Equations
(253.1) and (261.7) give 2 Re<G_R,Q>/T=k_R>2^(-15) for
Q=Z+((3+4i)/5)e and every R>=16. Thus beta_R>0 and the exponent 1/2 in
(261.5) is sharp for this same physical seed at every fixed R>=16.
For orientation, beta_16 is approximately 0.000759616486959786898;
this decimal is not a premise of the theorem.

## 262. Entropy curvature and actual experiments on the same affine line

To distinguish the decreasing branch from the signed parameter in §252,
write rho_u=P-u B T(Q)B*/T=rho_{-u}^{(252)}, u>=0. Here

```text
  T=36873/4096,  N_0=36873,
  f=128/4097, d=4095/4097, V=[[d,if],[if,d]],
  a=(1,4096)/N_0, b=(8,32768)/N_0,
  S_ij=|(QV)_ij|^2,
  S=[[1-8df/5,1+8df/5],[f^2,d^2]],
  L_0=[[3/7,15/32767],[9/4088,3/28672]].                          (262.1)
```

The blocks have separate eigenbases I,V. Thus (261.2) has multipliers
N_0(log 2)(L_0)_ij, and the exact leading entropy curvature is

```text
  D(rho_u||P)=chi u^2+O(u^4),
  chi=(N_0 log 2/T^2) sum_ij S_ij (L_0)_ij,
  chi/log 2=30518165965909897216/164496792121429943.                (262.2)
```

The even remainder follows from the same block-sign symmetry as (261.3).
In particular chi is approximately 128.595703431806478.

Measure U sigma_x U* on the warm factor and Z on the cold factor, in the
physical tensor product, retaining the product of their two signs. The
mean is zero at P and exactly -4u/T at rho_u, because tr ZQ=tr ZQ*=2.
The two-outcome parity information at u=0 is

```text
  I_par=16/T^2=268435456/1359618129<1/4.                          (262.3)
```

If both local outcomes are retained, the four probabilities at zero are
q_c/2 for each warm sign, with q_0=q and q_1=1-q. Their derivatives are
-s/T for c=0 and s/T for c=1, where s is the warm sign. Consequently

```text
  q=76423169/68769820673,
  I_res=(4/T^2)(1/q+1/(1-q))
       =4616191267590651904/103816195619438961<100.                (262.4)
```

Here 1/1000<q<1/2 and T>8 prove the displayed bound without rounding.
Also I_res>I_par, since q!=1/2. Numerically I_par is approximately
0.197434448890024 and I_res approximately 44.4650397758006.

For u_N=kappa/sqrt(N), kappa>0, the midpoint test using independent parity
readouts has equal-prior risk tending to Phi(-2 kappa/T). This follows
from the bounded triangular-array CLT. Hoeffding gives vanishing risk when
N u_N^2 tends to infinity, for 0<u_N<=2^(-52). Conversely the entropy bound
D(rho_u||P)<=2^13 u^2 from §254, tensor additivity, and quantum Pinsker give
risk tending to 1/2 for every collective POVM when N u_N^2 tends to zero.
More generally when N u_N^2<=C, root fidelity and trace distance give the
strictly positive universal floor

```text
  risk >= [1-sqrt(1-exp(-2^13 C))]/2.                            (262.5)
```

Indeed D>=-2 log F_root and (1/2)||rho-sigma||_1<=sqrt(1-F_root^2).
Thus this physical product experiment attains the scale separating
vanishing from nonvanishing collective risk. Both actual marginals are
identical throughout the family: any experiment confined to one factor,
even jointly across arbitrarily many copies of that factor, has risk 1/2.

## 263. A nonnormal SLD and a uniform gap for separable POVMs

**theorem 263.1 (strict single-copy separable Fisher separation).** Let
L be the SLD at u=0 for the physical affine model of §262, so that
(PL+LP)/2=dot rho_0. In the separate block eigenbases I,V its upper block is

```text
  (L_01)_ij=-2(QV)_ij/[T(a_i+b_j)],
  I_Q=tr P L^2=(4/T^2) sum_ij S_ij/(a_i+b_j)
     =222224491050393419776/1156054864114004481>100.              (263.1)
```

Its diagonal blocks vanish. The spectral projective measurement of L
attains I_Q, whereas every separable single-copy POVM, with any number of
outcomes, has Fisher information at most I_Q-4 delta for some delta>0
depending only on this physical pair (P,dot rho_0).

Proof. The displayed entries solve the Sylvester equation, including its
normalization and minus sign. Since S_00>19/20, a_0+b_0=9/36873 and T<10,
that corner alone proves I_Q>100. To inspect entanglement use one common
cold basis in both warm blocks. In that basis the SLD upper block is
-8192Y, where

```text
  Y=[(QV)_ij/(a_i^num+b_j^num)] V*,
  a^num=(1,4096), b^num=(8,32768),
  Y=[[59529682489/550041067521+127196160i/61115674169,
      76423169/916735112535-9234019324i/2750205337605],
     [-207025i/30616586016,-964223033/35270307090432]].            (263.2)
```

The right factor V* is essential: separately changing the cold basis in
the two blocks is a controlled unitary and need not preserve the physical
warm/cold tensor cut. Exact multiplication in the common basis gives

```text
  (YY*-Y*Y)_00
    =1261579415170288313550439/111840059925944834531168461824>0,
  det Y=-3393390150833/1155772693046366208
        -18839275i/334424969052768.                              (263.3)
```

Thus Y is invertible and nonnormal. Its two singular values are positive
and distinct; equality of them would imply YY*=Y*Y is scalar. No matched
pair of left and right singular vectors is collinear: if one pair were
collinear, their one-dimensional orthogonal complements would be collinear
too, making Y unitarily diagonalizable. Consequently all four simple
eigenvectors (left_j,+/-right_j)/sqrt(2) of L are entangled across the
physical tensor cut. The common warm change of basis B is local and
preserves this conclusion.

For a unit vector v put p(v)=<v,Pv> and

```text
  d(v)=<v,LPLv>-(Re<v,PLv>)^2/p(v)
      =min_{c in R} <(L-cI)v,P(L-cI)v>.                         (263.4)
```

Faithfulness gives d(v)>=0, with equality precisely when Lv=cv for real c.
No product unit vector has equality. Compactness and continuity give
delta=min_{v product, ||v||=1} d(v)>0. Refine any finite separable POVM
into effects t_k |v_k><v_k| with product unit vectors. Scalar
Cauchy–Schwarz shows that refinement cannot decrease Fisher information.
Completeness gives sum t_k=tr I=4 and hence

```text
  I_refined=sum_k t_k (Re<v_k,PLv_k>)^2/p(v_k)
           =I_Q-sum_k t_k d(v_k)<=I_Q-4 delta.                   (263.5)
```

For a general outcome measure take the trace measure of the POVM; its
almost-everywhere density is a trace-one separable positive matrix. Its
finite product decomposition obeys the same homogeneous pointwise
inequality. Integrating proves (263.5) independently of the number of
outcomes. Equivalently, the separable cone in this finite dimension is
closed. This includes single-copy LOCC measurements. The spectral
measurement attains I_Q because dot p_l=l p_l in each SLD eigenspace. □

For completeness, an explicit finite radical bound replaces the compact
minimum. For this physical model use the following quantities.

```text
  M=YY*, N=Y*Y, tau=tr M, eta=det M, Delta=tau^2-4 eta,
  s_+/-=sqrt((tau+/-sqrt(Delta))/2),
  h^2=[tr(MN)-2 eta]/Delta,
  mu=(1+h)/2,  g=8192 min(2s_-,s_+-s_-),
  delta_0=(1/36873)g^2(1-mu)/2.                                (263.6)
```

Here 0<=h<1, g>0, and delta>=delta_0>0. Indeed h is the absolute inner
product of either matched singular-vector pair: their spectral-projector
overlap equals the formula for h^2. Each SLD eigenvector has largest
Schmidt coefficient squared mu. Thus for product v its spectral weights
p_j obey max p_j<=mu. The spectral variance is at least
g^2 sum_{i<j}p_i p_j>=g^2(1-mu)/2, and (263.4) is at least 1/36873 times
that variance. For this witness, exactly

```text
  h^2=445357356799017193577928214497726024586224139585929496205 /
      445788038357013659002387146627563667074506374254517913229. (263.7)
```

This supplies a reusable exact, strictly positive gap 4 delta_0; its small
size makes it a conservative certificate, not an optimization claim.
For any invertible nonnormal two-by-two SLD block the same formula applies
with its actual block factor and minimum seed eigenvalue in place of
8192 and 1/36873, respectively.

Numerically I_Q is approximately 192.226595768623250. The bounded SLD
readout has mean zero and variance I_Q at P and mean I_Q u exactly at
rho_u. Its iid midpoint test at u_N=kappa/sqrt(N) therefore has limiting
risk Phi(-kappa sqrt(I_Q)/2), strictly improving both particular product
readouts in §262. The optimal collective local risk remains open. For
independent copies measured one at a time with classical feedforward and
a conditional separable POVM at each step, the conditional scores have
zero conditional mean. They are orthogonal in the second moment, so the
N-copy Fisher information at u=0 is at most N(I_Q-4 delta_0). Repeating
the spectral SLD measurement attains N I_Q. A bound for measurements
that retain quantum memory across copies remains open.

## 264. Common two-mode occupations do not close the lower relaxation

Fix actual odds (2,16) and retain the exact costs a^w,a^c and entropy term
H from (255.1), with target index first. Write a_i=sum_j W_ij and
b_i=sum_j C_ij. A physical common eigenframe also gives
p_i=<psi_i,P_w P_c psi_i>, where P_j=J_j J_j*. Hence the four occupation
columns p,a-p,b-p,1-a-b+p are nonnegative, each row sums to one, and each
column sums to one. This condition is a necessary strengthening of the
coupled-CAR relaxation in (255.2).

**proposition 264.1 (explicit feasible negative relaxation value).** At
(r,c,u)=(2,2/25,49/100), the strengthened relaxation admits

```text
  W=[[0,0,0,0],[1,0,0,0],[0,0,1/12,0],[0,0,5/6,1/12]],
  C=[[1/4,0,0,0],[0,1/12,0,0],[1/2,1/3,0,0],
     [0,1/2,1/6,1/6]],
  p=(0,1/12,1/12,5/6).                                         (264.1)
```

It has normalized relaxed original deficit below -17/100000.

Proof. All entries are nonnegative. Direct row-plus-column sums give one
for each of the eight CAR equations. The four loop budgets and six pair
budgets in (255.2) hold. The common occupation matrix is explicitly

```text
  [[0,0,1/4,3/4], [1/12,11/12,0,0],
   [1/12,0,3/4,1/6], [5/6,1/12,0,1/12]],                       (264.2)
```

which has all required row and column sums. Substitution of x=(2,1,2/25,
49/1250) into the exact cubic costs gives

```text
  T=17579242649/1953125000,
  sum_ij(a^w_ij W_ij+a^c_ij C_ij)
       =-24604953647139209/46603375000000000.                    (264.3)
```

For explicit rational logarithm certification, reduce z>0 by inversion
and powers of two to 1<=y<2, and set q=(y-1)/(y+1). Use

```text
  l(y)=2 sum_{j=0}^{47} q^(2j+1)/(2j+1),
  l(y)<=log y<=l(y)+2 q^97/[97(1-q^2)].                         (264.4)
```

Enclose log 2 by the same series with q=1/3, add the power-of-two multiple,
and negate reversed endpoints for inversion. Bound the entropy numerator
H=T log T-sum m_i log m_i-T log((9/8)(4097/4096)) from both sides with
these rational intervals. Its lower bound is positive. Multiplying by
the corresponding bounds for 255/(1456 log 2), and using (264.3), gives

```text
  -170515571587/10^15 < [sum(a^w W+a^c C)+alpha H]/T
                     < -170515571586/10^15 < -17/100000.         (264.5)
```

Every comparison uses rational arithmetic. This is a negative feasible
relaxation value, rather than a negative physical deficit. □

## 265. A physical spectator cut separating that assignment

**proposition 265.1 (transition–spectator compatibility).** Every actual
orthonormal eigenframe of the literal two-mode CAR representation satisfies

```text
  (b_i-b_j)^2+(sqrt(W_ij)+sqrt(W_ji))^2<=1,
  (a_i-a_j)^2+(sqrt(C_ij)+sqrt(C_ji))^2<=1.                       (265.1)
```

In particular, for each rational t it satisfies the rational linear cuts

```text
  W_ij+W_ji+2t(b_i-b_j)<=1+t^2,
  C_ij+C_ji+2t(a_i-a_j)<=1+t^2.                                 (265.2)
```

Proof. For any theta, U_theta=J_w+exp(i theta)J_w* is unitary, since
J_w^2=0 and {J_w,J_w*}=I. It commutes with the cold empty projection P_c.
Choose theta to align the two transition amplitudes; then
|<psi_i,U_theta psi_j>|=sqrt(W_ij)+sqrt(W_ji).
The two unit vectors psi_i,U_theta psi_j have P_c expectations b_i,b_j.
The projection expectation difference is at most their trace distance,
sqrt(1-|<psi_i,U_theta psi_j>|^2), proving the first inequality. The
same argument with J_c uses [J_c,P_w]=0 and proves the second, including
the physical CAR sign in J_c=Z tensor e. Dropping the nonnegative square
root cross term and applying x^2>=2tx-t^2 gives (265.2). □

For (264.1), W_01+W_10=1 and b_0-b_1=1/6. Taking t=1/6 gives

```text
  W_01+W_10+2t(b_0-b_1)-(1+t^2)=1/36>0.                        (265.3)
```

Thus even the common doubly stochastic occupation matrix misses a
necessary compatibility between the spectator readout and transitions
of one physical jump. The exact separator also proves this relaxation
assignment cannot arise from a physical eigenframe. It does not establish
positivity for the relaxation after all spectator cuts have been imposed.

## 266. Dependencies, independent replay, and the retained frontier

These conclusions continue the fixed physical family of §§252–254 and
the shared-transition identity of §255. The exact leading entropy price
uses the positive-resolvent path Hessian and pinching trace identity;
the pinned main sources are UmegakiBKMPath.lean and
WuPinchingEntropyResolvent.lean at a5ec62f4bd0fe9710315c168f871a11c80b401c5.
The antecedent manuscript was read at Theory merge
25080e2a6ee62e37a24fc8512005a82223e394f8 (Theory #512). Wu retains
attribution for the original model and open inequality (arXiv:2610.33686v1,
Remark 3.15 and (3.54)–(3.55)); the physical normalization remains §246.

The [exact replay](../wu-warm-coherence-evidence/transfer/replay.py) checks CAR, partial traces, the SLD equation, the Fisher values, the common-basis nonnormal block, the entropy curvature, the divided-difference gradient on six real traceless directions, the BKM projection, and the relaxed witness. Run it with Python and SymPy. Its exact finite arithmetic accompanies the analytic proofs above.

For the original positive-invertible observable use
Y=D_R^(1/6)X D_R^(1/6), T_X=tr Y^3, rho=Y^3/T_X. Its homogeneous deficit
is T_X Delta_R(rho); conversely X=D_R^(-1/6)rho^(1/3)D_R^(-1/6)
realizes every faithful density here with T_X=1. Thus the local price,
testing experiment and physical cuts refer to the original same-object
CAR problem. The family still has positive original deficit at R=16.
The new negative value is explicitly nonphysical. The results certify
the sharp local entropy price, a separable single-copy Fisher gap, and
a missing compatibility constraint; they do not decide the remaining
arbitrary-coherent lower region or Wu's unrestricted conjecture.

## 追加锚（本行以下为增补区）

## 267. Sharp full rank-two projection coupling for the literal CAR jumps

This append continues §§261–266 at immutable Theory pin `673324704a0e18d59c465c26ac6a7b177ffde7e4`, after its final append anchor. Keep ordinary trace, natural logarithms, warm-first order $00,01,10,11$, and the anticommuting two-mode model of §§255 and 258:

$$
\begin{gathered}
 e=|0\rangle\langle1|,\quad Z=\operatorname{diag}(1,-1),\quad
 J_w=e\otimes I,\quad J_c=Z\otimes e,\\
 D=\frac{\operatorname{diag}(1,8)}9\otimes
       \frac{\operatorname{diag}(1,4096)}{4097},\qquad
 \gamma_t=\frac9{4(1+t^3)},\quad \alpha_0=\frac{255}{1456\log2},\\
 E_t(\rho;J)=\gamma_t\left\{\operatorname{Tr}\rho(t^3JJ^\ast+J^\ast J)
 -t^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^\ast)
 -t\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^\ast)\right\},\\
 \Delta(\rho)=E_2(\rho;J_w)+E_{16}(\rho;J_c)
 -\alpha_0\operatorname{Tr}\rho(\log\rho-\log D).
 \tag{267.1}
\end{gathered}
$$

Thus the exponent is $3$, the actual temperatures are $(3\log2,12\log2)$ and the common cap is $12\log2$. Both mixed powers and both actual Gibbs fields are retained. The projection statement below itself has no temperature or density hypothesis.

**theorem 267.1 (sharp four-transition projection inequality).** For every complex rank-two orthogonal projection $R$ on $\mathbb C^4$, put

$$
 S=\|RJ_w(I-R)\|_{\rm HS}^2,\qquad
 L=\|[J_c,R]\|_{\rm HS}^2.
 \quad\text{Then}\quad 2S+L\le4.
 \tag{267.2}
$$

Proof. Write $d_i=R_{ii}$. Projection and trace identities, followed by the literal signed jump expansion, give

$$
\begin{aligned}
 q_w&=\|RJ_wR\|_{\rm HS}^2
     =d_0d_2+d_1d_3+2\operatorname{Re}(R_{01}\overline{R_{23}}),\\
 q_c&=\|RJ_cR\|_{\rm HS}^2
     =d_0d_1+d_2d_3-2\operatorname{Re}(R_{02}\overline{R_{13}}),\\
 S&=d_0+d_1-q_w,\qquad L=2-2q_c.
 \tag{267.3}
\end{aligned}
$$

For the last identity the two off-diagonal blocks of $[J_c,R]$ have orthogonal Hilbert–Schmidt supports; their squared norms sum to $\operatorname{Tr}R(J_c^\ast J_c+J_cJ_c^\ast)-2q_c$. The CAR anticommutator and $\operatorname{Tr}R=2$ give the assertion.

Let $E$ be the principal block on the even coordinates $0,3$, and $O$ the block on the odd coordinates $1,2$. If $\alpha\ge\beta$ are the eigenvalues of $E$, then

$$
 0\le\beta\le\alpha\le1,\qquad
 \operatorname{spec}O=\{1-\beta,1-\alpha\}.
 \tag{267.4}
$$

Indeed, write $R=VV^\ast$ with $V^\ast V=I_2$, and split its rows into $V_E,V_O$. Then $V_E^\ast V_E+V_O^\ast V_O=I_2$. Each square row block has the same eigenvalues as its Gram matrix, including zero eigenvalues. This proves (267.4) also at rank-deficient boundaries, without assuming that $R$ commutes with parity.

Put $s=d_0+d_3=\alpha+\beta$. From $R^2=R$, the squared norm of its cross-parity block is $\operatorname{Tr}(E-E^2)$. Also $d_1+d_2=2-s$, and (267.3) gives $q_w+q_c=s(2-s)+2\operatorname{Re}(R_{01}\overline{R_{23}}-R_{02}\overline{R_{13}})$. Consequently

$$
\begin{aligned}
 2-S-L/2={}&|R_{01}+R_{23}|^2+|R_{02}-R_{13}|^2\\
 &+(\alpha-d_0)+(1-\beta-d_1)+2\beta(1-\alpha).
 \tag{267.5}
\end{aligned}
$$

To check the subtraction, use $s(2-s)-\operatorname{Tr}(E-E^2)=\alpha+\beta-2\alpha\beta$. Rayleigh's principle gives $d_0\le\alpha$ and $d_1\le1-\beta$, so every term in (267.5) is nonnegative. This proves (267.2) over the complex field. The even-parity projection $R=\operatorname{diag}(1,0,0,1)$ has $S=1,L=2$, attaining the bound with nonzero leakage. $\square$

## 268. Every spectral two-element target set, both modes, and the sharp physical slope

For any actual common orthonormal complex eigenframe $\psi_0,\ldots,\psi_3$, use target-first transitions $W_{ij}=|\langle\psi_i,J_w\psi_j\rangle|^2$ and $C_{ij}=|\langle\psi_i,J_c\psi_j\rangle|^2$. For each two-element set $A\subset\{0,1,2,3\}$ put

$$
 S_W(A)=\sum_{i\in A,j\notin A}W_{ij},\qquad
 L_C(A)=\sum_{i\in A,j\notin A}(C_{ij}+C_{ji}),
 \tag{268.1}
$$

and define $S_C,L_W$ by exchanging the transition letters. Applying Theorem 267.1 to $R_A=\sum_{i\in A}|\psi_i\rangle\langle\psi_i|$ proves the first inequality below for each target set, giving twelve inequalities in total:

$$
 2S_W(A)+L_C(A)\le4,\qquad
 2S_C(A)+L_W(A)\le4\qquad(|A|=2).
 \tag{268.2}
$$

For the second use the literal fermionic swap

$$
 F|00\rangle=|00\rangle,\quad F|01\rangle=|10\rangle,\quad
 F|10\rangle=|01\rangle,\quad F|11\rangle=-|11\rangle.
$$

Direct multiplication gives $F=F^\ast=F^{-1}$, $FJ_wF^\ast=J_c$ and $FJ_cF^\ast=J_w$. Apply (267.2) to $FR_AF^\ast$. The fixed physical energy coefficients in (267.1) retain their stated values. Every complex frame, including every choice within a degenerate spectral subspace, is allowed.

In particular, for $A=\{1,3\}$ the full warm mass is $S=W_{10}+W_{12}+W_{30}+W_{32}$. Thus (267.2) also gives $2M+L\le4$ for $M=W_{10}+W_{32}\le S$, strengthening the earlier projection cut (258.4).

The coefficient $2$ in $L\le2(2-M)$, and likewise in $L\le2(2-S)$, is the sharp physical slope at maximal warm mass. Let

$$
 U_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}\otimes I,
 \quad (\psi_0,\psi_1,\psi_2,\psi_3)
 =U_\theta(|10\rangle,|00\rangle,|11\rangle,|01\rangle).
$$

With $p=\sin^2\theta$, exact multiplication of the same two jumps gives

$$
 M=S=2(1-p)^2,\qquad L=8p(1-p),\qquad
 \frac{L}{2-M}=\frac{4(1-p)}{2-p}\longrightarrow2
 \quad(p\downarrow0).
 \tag{268.3}
$$

These are physical eigenframes for every prescribed faithful ordered spectrum. Hence even arbitrarily near $M=2$ the slope cannot be decreased. Applying $F$ supplies the same sharpness with the modes exchanged.

## 269. Exact lower slab and the original-observable scope

**theorem 269.1 (all-complex-eigenframe sharp-cut slab).** Every faithful complex trace-one two-mode density whose ordered cubic roots, divided by the second root, are $x=(r,1,c,cu)$ with

$$
 (r,c,u)\in\Omega_\sharp=
 [49/25,51/25]\times[29/200,73/500]\times[4/25,41/50]
 \tag{269.1}
$$

satisfies the full original deficit bound $\Delta(\rho)>10^{-6}$. Its common eigenframe, both actual marginals, occupations and coherences are unrestricted.

Proof. Use exactly the costs and entropy numerator in (255.1): $m_i=x_i^3$, $T=\sum_i m_i$, $T\Delta=a\cdot v+\alpha_0\mathcal H$. Retain the eight equality rows $Av=\mathbf1$ and ten upper rows in (256.2). Append all twelve rows (268.2), ordered first by mode $w,c$, then by target sets $(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)$. This gives $B^\sharp v\le b^\sharp$ with twenty-two nonnegative rows. Each new row has coefficient $2$ on its four directed transitions of the selected mode, coefficient $1$ on the eight cross transitions of the other mode, and right side $4$. Every physical frame satisfies these constraints by §§255 and 267–268.

The finite data are [sharp-certificate.json](../wu-warm-coherence-evidence/sharp/sharp-certificate.json). The [sharp_cover.py checker](../wu-warm-coherence-evidence/sharp/sharp_cover.py) uses the adjacent [cuts.py](../wu-warm-coherence-evidence/sharp/cuts.py) and the existing [exact_replay.py backend](../wu-warm-coherence-evidence/lower/exact_replay.py). Run `python3 -B sharp_cover.py` from its directory. The no-option verification path uses exact fractions and the standard library; its separate numerical generation branch selects candidate families.

Each family has eight `eq` and twenty-two `ub` rational polynomials, with the monomial encoding of §256. Use Bernstein bounds $\operatorname{lo}_Q,\operatorname{hi}_Q$ from (256.3), with each polynomial's actual coordinate degrees in place of $3$, as in §259. For a closed leaf $Q$ define

$$
\begin{gathered}
 s_k=a_k-\sum_i A_{ik}y_i-\sum_l B^\sharp_{lk}z_l,
 \qquad \delta_l=\max(0,\operatorname{hi}_Q(z_l)),\\
 \epsilon_m=\max\bigl(0,\max_{k\text{ in mode }m}[-\operatorname{lo}_Q(s_k)]\bigr),\\
 O_Q=\sum_i y_i+\sum_l b^\sharp_lz_l,\qquad
 R_Q=\sum_l b^\sharp_l\delta_l+2\epsilon_w+2\epsilon_c.
 \tag{269.2}
\end{gathered}
$$

Replace $z_l$ by $z_l-\delta_l$ and each of the four equality multipliers of mode $m$ by $y_i-\epsilon_m/2$. Every equality-column sum within its mode is two, including loops. The corrected slacks are therefore $s_k+\epsilon_m+\sum_l\delta_lB^\sharp_{lk}\ge0$, and the corrected upper multipliers are nonpositive. This proves $a\cdot v\ge O_Q-R_Q$ throughout $Q$.

Construct the entropy polynomial $Q_Q\le\mathcal H$ by the mass ranges, lowered chords and tangent in (256.7). Use exactly the forty-term logarithm brackets (256.6), reducing to $1\le y\le2$ by powers of two and inversion, with outward rounding to $10^{-36}\mathbb Z$, as in §259. Set $\alpha_-=255/(1456h(2))$. The two exact leaf tests are

$$
 \operatorname{lo}_Q(Q_Q)>0,\qquad
 \operatorname{lo}_Q\left(O_Q-R_Q+\alpha_-Q_Q-\frac{T}{10^6}\right)>0.
 \tag{269.3}
$$

The first allows $\alpha_0\mathcal H\ge\alpha_-Q_Q$; the second then gives $T\Delta>T/10^6$. All bounds and repairs are recomputed from rational coefficients.

Starting at (269.1), reconstruct each binary leaf by bisecting the longest relative side, with $(r,c,u)$ tie order and lower/upper closed halves selected by bits $0/1$. Check the exact domain and margin, valid family indices, distinct binary paths, prefix freedom and Kraft sum one. Extending the paths to their common maximum depth shows that they exhaust that depth; the corresponding closed boxes therefore cover the whole slab, including shared faces.

The saved certificate is $9923$ bytes, SHA-256 `45f0c5f9419c213f513717020db7b4a4d0de6b7e6695442d56e7e9e2259fd1ab`. It contains exactly (269.1), margin $1/1000000$, three families and $309$ leaves, with maximum depth $15$ and exact Kraft sum $1$. The checker is $6997$ bytes, SHA-256 `576e1badc109d2f07cff49415fb7652a2b2318a6a687f25095e99f46690b00c0`; `cuts.py` is $562$ bytes, SHA-256 `0ddec1b0d6bdbff54dd5535d7ce193726232256849c97c2d12abd80ebc519356`; the inherited backend is $9810$ bytes, SHA-256 `db2bae8a54cc6176a0a09ad55f9a7f2244ab88e3a4086416f17f96edfea23e8f`. A fresh read-only no-option replay of these saved bytes reached terminal `PASS`, with minimum recomputed left side of (269.3)

$$
 \frac{1424426475900339228742256033894905997221418361140960480474047362762571}
 {982402085712617421692077190438445929759758759167400647168000000000000000000}>0.
 \tag{269.4}
$$

This is an unnormalized certified excess above $T/10^6$, not an attained physical minimum. Every leaf passes, so division by $T>0$ proves the theorem. $\square$

For the original positive-invertible observable $X$, put $Y=D^{1/6}XD^{1/6}$, $T_X=\operatorname{Tr}Y^3$ and $\rho=Y^3/T_X$. The homogeneous original Wu deficit is $T_X\Delta(\rho)$, so Theorem 269.1 gives a strict bound $T_X/10^6$ on these observables. Conversely $X=D^{-1/6}\rho^{1/3}D^{-1/6}$ realizes every density in (269.1) with $T_X=1$.

Wu retains attribution for the original functional and coefficient, [arXiv:2610.33686v1, Remark 3.15 and (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54). The supplied rank-two projection identity gives the argument of §267; its complex expansions, complementary parity spectra and physical sharpness were checked directly. The finite-dual method is inherited from §§255–259. This slab extends the lower endpoint from $73/500$ to $29/200$ at the fixed physical parameters. The remaining arbitrary-coherent region and Wu's unrestricted signed-system inequality remain open; the known equality $\Delta(D)=0$ at $(r,c,u)=(2,1/8,1/2)$ is preserved. These ordinary proofs and exact finite replays assert no inferred review approval or Lean/kernel verification.

## 追加锚（本行以下为增补区）

## 270. The actual other-mode CAR algebra and its joint Bloch bound

This append continues §§267–269 at Theory #515, immutable commit `6feccedc7bd8e2f9ba49e8706bb3ec3dc38e3e49`, with main-repository context `90789112339253a9b91369309f6d6429de354358`. Keep ordinary trace, natural logarithms, warm-first occupation order $00,01,10,11$, and precisely the original cubic functional $\Delta$ in (267.1). In particular

$$
\begin{gathered}
 e=|0\rangle\langle1|,\quad Z=\operatorname{diag}(1,-1),\quad
 J_w=e\otimes I,\quad J_c=Z\otimes e,\\
 D=\frac{\operatorname{diag}(1,8)}9\otimes
       \frac{\operatorname{diag}(1,4096)}{4097},\qquad
 \alpha_0=\frac{255}{1456\log2}.
 \tag{270.1}
\end{gathered}
$$

The physical root odds remain $(2,16)$, hence the actual fields remain $(3\log2,12\log2)$. Both mixed powers and both actual Gibbs-field terms of (267.1) are retained. Let $\psi_0,\ldots,\psi_3$ be the same arbitrary complex orthonormal eigenframe for both transitions, and write

$$
 W^w_{ij}=W_{ij}=|\langle\psi_i,J_w\psi_j\rangle|^2,\quad
 W^c_{ij}=C_{ij}=|\langle\psi_i,J_c\psi_j\rangle|^2,\quad
 q_i^b=\langle\psi_i,J_bJ_b^*\psi_i\rangle=\sum_k W^b_{ik},\quad
 z_i^b=\langle\psi_i,J_b\psi_i\rangle.
 \tag{270.2}
$$

Thus $|z_i^b|^2=W^b_{ii}$; a diagonal transition is the squared loop amplitude, not the empty probability $q_i^b$.

**theorem 270.1 (joint spectator-Bloch constraint over the complex field).** For distinct modes $a,b$ and distinct eigenframe indices $i,j$,

$$
 \left(\sqrt{W^a_{ij}}+\sqrt{W^a_{ji}}\right)^2
 +(q_i^b-q_j^b)^2+|z_i^b+z_j^b|^2\le1.
 \tag{270.3}
$$

Proof. The literal CAR give $J_a^2=0$, $J_a^*J_a+J_aJ_a^*=I$ and anticommutation of $J_a,J_a^*$ with $J_b,J_b^*$. Therefore

$$
 U=J_a+e^{i\theta}J_a^*,\qquad
 U^*U=UU^*=I,\qquad
 U^*J_bU=-J_b,\qquad U^*J_bJ_b^*U=J_bJ_b^*.
 \tag{270.4}
$$

Choose $\theta$ to align the two complex summands in $\langle\psi_i,U\psi_j\rangle$. Their magnitudes are $\sqrt{W^a_{ij}}$ and $\sqrt{W^a_{ji}}$, so its absolute value is their sum. A zero summand causes no difficulty.

The restriction used next is to the actual algebra generated by $J_b$. Its matrix units are

$$
 E_{00}=J_bJ_b^*,\quad E_{11}=J_b^*J_b,\quad
 E_{01}=J_b,\quad E_{10}=J_b^*.
 \tag{270.5}
$$

For completeness, put $\mathcal K=\operatorname{ran}E_{00}$ and define the unitary $V:\mathbb C^2\otimes\mathcal K\longrightarrow\mathcal H$ by $V(|0\rangle\otimes\eta)=\eta$ and $V(|1\rangle\otimes\eta)=J_b^*\eta$. Complementarity of the two projections and the partial-isometry identities prove unitarity and $V^*J_bV=e\otimes I_{\mathcal K}$. Consequently restriction to this algebra is the channel $\Gamma_b(X)=\operatorname{Tr}_{\mathcal K}(V^*XV)$. In the physical four-dimensional representation $\dim\mathcal K=2$; the same argument allows further spectator multiplicity. In particular for the cold jump this construction includes its $Z$ parity string.

Using the loop convention in (270.2), the reduced densities of $\psi_i$ and $U\psi_j$ are respectively

$$
 \rho_i^b=\begin{pmatrix}q_i^b&\overline{z_i^b}\\z_i^b&1-q_i^b\end{pmatrix},\qquad
 \rho_{Uj}^b=\begin{pmatrix}q_j^b&-\overline{z_j^b}\\-z_j^b&1-q_j^b\end{pmatrix}.
 \tag{270.6}
$$

These densities may be mixed. The two eigenvalues of their difference are $\pm\sqrt{(q_i^b-q_j^b)^2+|z_i^b+z_j^b|^2}$. Partial trace contracts the trace norm of Hermitian differences: its dual pairs a contraction on $\mathbb C^2$ with that contraction tensored with $I_{\mathcal K}$. Applying this to the two pure input states and using the pure-state trace-distance identity gives

$$
 \sqrt{(q_i^b-q_j^b)^2+|z_i^b+z_j^b|^2}
 =\tfrac12\|\rho_i^b-\rho_{Uj}^b\|_1
 \le\sqrt{1-|\langle\psi_i,U\psi_j\rangle|^2}.
$$

Squaring proves (270.3). No reality, parity invariance, marginal commutation or spectral nondegeneracy was assumed. $\square$

In particular a saturated directed transition $W^a_{ij}=1$ forces

$$
 W^a_{ji}=0,\qquad q_i^b=q_j^b,\qquad z_i^b=-z_j^b,
 \qquad W^b_{ii}=W^b_{jj}.
 \tag{270.7}
$$

The loop relation is an equality of full complex amplitudes, including their relative phase.

## 271. Rational Bloch cuts, spectator cuts and common occupations

For any $t\in\mathbb Q$ and $s\in\mathbb Q_{>0}$, (270.3) implies the rational linear inequality

$$
 W^a_{ij}+W^a_{ji}+2t(q_i^b-q_j^b)
 +(1-s)W^b_{ii}+(1-s^{-1})W^b_{jj}\le1+t^2.
 \tag{271.1}
$$

Indeed $2tx-t^2\le x^2$, while, with $A=|z_i^b|$ and $B=|z_j^b|$,

$$
 (1-s)A^2+(1-s^{-1})B^2
 =(A-B)^2-(\sqrt{s}A-B/\sqrt{s})^2
 \le(A-B)^2\le|z_i^b+z_j^b|^2.
$$

Also $W^a_{ij}+W^a_{ji}\le(\sqrt{W^a_{ij}}+\sqrt{W^a_{ji}})^2$. These three bounds prove (271.1). Reversing $i,j$ gives the opposite orientation; in the fixed $i<j$ convention this is $(t,s)\mapsto(-t,s^{-1})$. For $s=1$ one recovers the earlier spectator cuts

$$
 W^a_{ij}+W^a_{ji}+2t(q_i^b-q_j^b)\le1+t^2.
 \tag{271.2}
$$

All these are necessary physical constraints. A finite selection need not capture the full complex phase information of (270.3).

Here are also the precise common-occupation constraints used below. Set $a_i=q_i^w$, $b_i=q_i^c$ and $p_i=|\langle00|\psi_i\rangle|^2$. The four physical occupation probabilities of $\psi_i$ are

$$
 (p_i,\ a_i-p_i,\ b_i-p_i,\ 1-a_i-b_i+p_i).
 \tag{271.3}
$$

They are nonnegative, and orthonormal completeness makes each occupation column sum to one. Thus $\sum_i p_i=1$, $\sum_i a_i=\sum_i b_i=2$ and, for every nonempty proper subset $I\subset\{0,1,2,3\}$,

$$
 \sum_{i\in I}(a_i+b_i)\le |I|+1,\qquad
 \sum_{i\in I}a_i+\sum_{i\notin I}b_i\ge1.
 \tag{271.4}
$$

The first follows by $a_i+b_i\le1+p_i$ and $\sum_{i\in I}p_i\le1$; the second follows by $a_i,b_i\ge p_i$. Conversely, under $0\le a_i,b_i\le1$ and their stated totals, existence of such $p_i$ is equivalent to

$$
 \sum_i\max(0,a_i+b_i-1)\le1\le\sum_i\min(a_i,b_i).
$$

The left condition is exactly the family of first inequalities in (271.4), and the right condition is exactly the family of second inequalities: expand respectively a maximum and a minimum over all subsets. Empty and full subsets supply only redundant bounds. Choosing points in the four closed intervals $[\max(0,a_i+b_i-1),\min(a_i,b_i)]$ with sum one then gives (271.3). This proves that the twenty-eight rows in (271.4) retain precisely this projected common-occupation condition; it makes no assertion that every table satisfying it is a physical eigenframe.

Use the row-major vector $v=(W_{00},\ldots,W_{33},C_{00},\ldots,C_{33})$ and the eight balance rows $Av=\mathbf1$ of (255.2). Define the joint upper system by appending to the ten rows (256.2), in order:

1. The twelve rank-two projection rows (268.2), with their order fixed in §269.
2. The $120$ spectator rows (271.2), ordered by mode $a=w,c$, then lexicographic $i<j$, then $t\in(-1,-3/4,-1/2,-1/4,-1/8,1/8,1/4,1/2,3/4,1)$ in this order.
3. The twenty-eight occupation rows (271.4), ordered by increasing $|I|$, lexicographic $I$, first the upper inequality and then the negative of the lower inequality.

The joint system has $170$ upper rows.

## 272. Balance-equivalent row shifts and the inherited exact acceptance rules

Some of the displayed necessary inequalities have signed coefficients. Their installed representatives are nonnegative rows, as follows. For a raw row $dv\le\beta$ set

$$
 h_w=\max(0,-\min_{k<16}d_k),\qquad
 h_c=\max(0,-\min_{k\ge16}d_k),\qquad
 \widehat d_k=d_k+h_m\quad(k\text{ in mode }m),\qquad
 \widehat\beta=\beta+2h_w+2h_c.
 \tag{272.1}
$$

Summing the four balance equalities of either mode gives twice that mode's total transition mass, so $\sum_{ij}W_{ij}=\sum_{ij}C_{ij}=2$, including the diagonal terms. Thus (272.1) adds only known equalities. The raw and shifted rows define identical feasible sets on $Av=\mathbf1$. The concrete shifted coefficients and right sides used here are nonnegative.

This equivalence also preserves the exact rational dual proof. More generally, if $\widehat B=B+GA$ and $\widehat b=b+G\mathbf1$, set $\widehat y=y-G^{\mathsf T}z$ and retain $z$. Then

$$
 a-A^{\mathsf T}\widehat y-\widehat B^{\mathsf T}z
 =a-A^{\mathsf T}y-B^{\mathsf T}z,\qquad
 \mathbf1^{\mathsf T}\widehat y+\widehat b^{\mathsf T}z
 =\mathbf1^{\mathsf T}y+b^{\mathsf T}z.
 \tag{272.2}
$$

For (272.1), the row of $G$ has entries $h_w/2$ in the four warm balance positions and $h_c/2$ in the four cold positions. Formula (272.2) is a polynomial identity over $\mathbb Q$, also for polynomial multipliers. It applies to the already corrected multipliers as well: every accepted rational slack, its Bernstein bounds, the upper-multiplier signs and the corrected objective are preserved exactly under this transport. The repair below is evaluated on the specified installed nonnegative representatives. This does not require the numerical active basis to remain the same under a row change. Direct rational readback of the nine supplied joint families verifies (272.2) for all $288$ slack polynomials and all nine objective polynomials.

Let $B_*v\le b_*$ denote the installed joint system of $170$ rows. Keep exactly the costs of (255.1), with $x=(r,1,c,cu)$, $m_i=x_i^3$, $T=\sum_i m_i$:

$$
 T\Delta(\rho)=a\cdot v+\alpha_0\mathcal H,\qquad
 \mathcal H=T\log T-\sum_i m_i\log m_i
       -T[\log(9/8)+\log(4097/4096)].
 \tag{272.3}
$$

In particular the warm and cold field coefficients in the costs remain $765/1456$ and $765/364$.

Each stored dual family has eight `eq` and the appropriate number of `ub` polynomials, encoded by the rational monomial rows of §256. On a closed leaf $Q$ use the exact tensor Bernstein bounds $\operatorname{lo}_Q,\operatorname{hi}_Q$ of (256.3), with each polynomial's actual coordinate degrees as in §§259 and 269; for zero both bounds are zero. For its proposed multipliers $y,z$ compute

$$
\begin{gathered}
 s_k=a_k-\sum_iA_{ik}y_i-\sum_l(B_*)_{lk}z_l,\qquad
 \delta_l=\max(0,\operatorname{hi}_Q(z_l)),\\
 \epsilon_m=\max\bigl(0,\max_{k\text{ in mode }m}[-\operatorname{lo}_Q(s_k)]\bigr),\\
 O_Q=\sum_i y_i+\sum_l(b_*)_lz_l,\qquad
 R_Q=\sum_l(b_*)_l\delta_l+2\epsilon_w+2\epsilon_c.
 \tag{272.4}
\end{gathered}
$$

Subtract $\delta_l$ from the upper multiplier $z_l$, and $\epsilon_m/2$ from each of that mode's four equality multipliers. The corrected upper multipliers are nonpositive; the corrected column slacks are

$$
 s_k+\epsilon_m+\sum_l\delta_l(B_*)_{lk}\ge0.
$$

Here the equality-column sum is two even for a loop column, and all installed upper coefficients are nonnegative. Multiplying the constraints by these corrected multipliers proves $a\cdot v\ge O_Q-R_Q$ throughout the leaf.

For completeness the entropy polynomial is unchanged. The mass ranges on $Q=[r_-,r_+]\times[c_-,c_+]\times[u_-,u_+]$ are $[r_-^3,r_+^3]$, $[1,1]$, $[c_-^3,c_+^3]$, $[(c_-u_-)^3,(c_+u_+)^3]$. Write these as $[a_i,b_i]$ and put $T_0=\tfrac12\sum_i(a_i+b_i)$. Let $L_i(m)$ be the affine chord through $-a_i h(a_i)$ and $-b_i h(b_i)$, or the corresponding constant when the endpoints coincide. Use exactly the forty-term logarithm brackets $\ell,h$ of (256.6), powers-of-two reduction to $1\le y\le2$, inversion for arguments below one, and outward rounding to $10^{-36}\mathbb Z$. Concavity of $-m\log m$ and the tangent bound for $T\log T$ give

$$
 Q_Q=T[\ell(T_0)+1-h(9/8)-h(4097/4096)]-T_0+\sum_iL_i(m_i)
 \le\mathcal H.
 \tag{272.5}
$$

Set $\alpha_-=255/(1456h(2))$. Both exact leaf tests must hold:

$$
 \operatorname{lo}_Q(Q_Q)>0,\qquad
 \operatorname{lo}_Q\left(O_Q-R_Q+\alpha_-Q_Q-\frac{T}{10^6}\right)>0.
 \tag{272.6}
$$

The first justifies $\alpha_0\mathcal H\ge\alpha_-Q_Q$; the second proves $T\Delta>T/10^6$. These are rational inequalities, recomputed from the saved families. The floating-point discovery and generation branches only propose data.

For each slab start from its exact closed domain. Decode a leaf path by bisecting the longest side relative to its original side length, breaking ties in $(r,c,u)$ order; bits $0,1$ select the lower and upper closed halves. Check the exact domain and margin $1/1000000$, family lengths and indices, distinct binary paths, prefix freedom, and Kraft sum $\sum_p2^{-|p|}=1$. Extending the paths to their common maximum depth gives disjoint word sets whose cardinalities sum to every word of that depth. Thus the closed leaves cover the entire original domain, including shared faces and all outer boundaries. Passing (272.6) on every leaf proves the strict margin on the whole slab for every physical complex eigenframe.

## 273. The closed joint-constraint slab

**theorem 273.1 (closed joint-constraint slab for every complex eigenframe).** Every faithful complex trace-one two-mode density whose ordered cubic roots, divided by the second root, are $(r,1,c,cu)$ with

$$
 (r,c,u)\in\Omega_J=[49/25,51/25]\times[71/500,29/200]\times[4/25,41/50],
 \tag{273.1}
$$

satisfies $\Delta(\rho)>10^{-6}$. Its joint eigenframe, actual marginals, occupations and coherences are unrestricted.

Proof. Use the $170$-row joint system of §271 and its shifts (272.1). All physical frames satisfy it. The exact replay below verifies every leaf. Equations (272.3)–(272.6) give $T\Delta>T/10^6$ there, and the checked closed cover contains every point of (273.1). Divide by $T>0$. $\square$

The replay entry point is [joint_cover.py](../wu-warm-coherence-evidence/sharp/joint_cover.py), using adjacent [joint_cuts.py](../wu-warm-coherence-evidence/sharp/joint_cuts.py), [sharp_cover.py](../wu-warm-coherence-evidence/sharp/sharp_cover.py), [cuts.py](../wu-warm-coherence-evidence/sharp/cuts.py), and the published [exact_replay.py](../wu-warm-coherence-evidence/lower/exact_replay.py) backend. From the evidence directory run `python3 -B joint_cover.py`. This no-option path uses the standard library and exact fractions.

The finite data are [joint-certificate.json](../wu-warm-coherence-evidence/sharp/joint-certificate.json), $84171$ bytes, SHA-256 `f606a2a842ed1fba17b87a811ac102f969495e02f8259f3eb4ca15b24f1095a2`. Its nine families each have eight equality and $170$ upper multipliers. It has $2413$ leaves, maximum depth $24$, the exact domain (273.1), margin $1/1000000$, and exact Kraft sum $1$.

The exact replay returns `PASS`. The minimum recomputed second expression in (272.6) is

$$
 \frac{36867802107660630643616832451628452326033147291312009178982267137}
 {505138089208069960453458978641603160600593576767782912000000000000000000}>0.
 \tag{273.2}
$$

This is an unnormalized certified excess above $T/10^6$, not an attained physical minimum. The independently checked prefix/Kraft conditions give the closed cover used in the proof. The replay sources have the following exact byte pins:

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `joint_cover.py` | 609 | `f7e913b84fcba0714527ac73b9f3c325480c37e032cd852a1a0439f0e32766e8` |
| `joint_cuts.py` | 1386 | `dda031757335135efd0185318ae50ceb89273693191d545c299cdda15dbbd078` |
| `sharp_cover.py` | 6997 | `576e1badc109d2f07cff49415fb7652a2b2318a6a687f25095e99f46690b00c0` |
| `cuts.py` | 562 | `0ddec1b0d6bdbff54dd5535d7ce193726232256849c97c2d12abd80ebc519356` |
| `exact_replay.py` | 9803 | `f51227f40e4e2d62a173f6d1f7e44cedaae9e962f7c5af5f5baafe6688639bea` |

## 274. Original-observable interpretation, attribution and certified scope

For the original positive-invertible observable $X$, set $Y=D^{1/6}XD^{1/6}$, $T_X=\operatorname{Tr}Y^3$, and $\rho=Y^3/T_X$. The original homogeneous Wu deficit is $T_X\Delta(\rho)$. Theorem 273.1 therefore bounds the homogeneous deficit below by $T_X/10^6$ in the stated normalized-root sector. Conversely $X=D^{-1/6}\rho^{1/3}D^{-1/6}$ realizes every faithful density in the slab with $T_X=1$.

Together with Theorem 269.1, Theorem 273.1 certifies $71/500\le c\le73/500$ with margin $10^{-6}$ under the inherited $r,u$ bounds. The older slabs extend strict positivity to $c=1/5$ with their own margins. The general sign for arbitrary coherent roots below $71/500$ remains open, with Gibbs equality at $(r,c,u)=(2,1/8,1/2)$.

Jinsong Wu retains attribution for the original functional and coefficient: [arXiv:2610.33686v1, Remark 3.15 and (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54). The transition costs, rational Bernstein/entropy method and repair mechanism are inherited from §§255–259; the full rank-two cuts are those of §§267–268. The supplied spectator-Bloch argument, checked in the supplied Pro audit, yields §§270–271; that mathematical audit is separate from the owner's finite slab replay. No literature-wide novelty, inferred publication approval, or Lean/kernel verification is asserted here.

## 追加锚（本行以下为增补区）

## 275. An exact Gibbs-spectrum witness for the full pairwise phase-blind relaxation

This append continues §§270–274 at Theory main pin `546a032ad54b7de82ff60011e729a6e6fdb8c9d2`, with read-only main-repository context `90789112339253a9b91369309f6d6429de354358`. Keep the literal jumps, ordinary trace, natural logarithms, physical root odds $(2,16)$ and original deficit of (270.1)–(272.3). Indices are zero-based and target-first. A transition table is called physical only when both tables come from one orthonormal complex frame in $\mathbb C^2\otimes\mathbb C^2$.

For either mode $a$, write $V^w=W$, $V^c=C$ and $q_i^a=\sum_k V^a_{ik}$. The full pairwise phase-blind relaxation considered here is, for both ordered mode choices $a\ne b$ and every $i<j$,

$$
 (\sqrt{V^a_{ij}}+\sqrt{V^a_{ji}})^2
 +(q_i^b-q_j^b)^2+(\sqrt{V^b_{ii}}-\sqrt{V^b_{jj}})^2\le1.
 \tag{275.1}
$$

This is (270.3) with the loop sum minimized separately for each pair, retaining both oriented transition roots. It does not require a simultaneous assignment of all complex loop phases.

**proposition 275.1 (strict relaxed negativity at the exact Gibbs spectrum).** Put $z=27/200$ and $t=1/8+z/2=77/400$. The nonnegative rational tables

$$
 W=\begin{pmatrix}
 0&0&0&0\\1&0&0&0\\0&0&z&0\\0&0&1-2z&z
 \end{pmatrix},\qquad
 C=\begin{pmatrix}
 t&0&0&0\\0&t&0&0\\1-2t&1/2-2t&0&0\\0&1/2&2z&1/4-z
 \end{pmatrix}
 \tag{275.2}
$$

satisfy all eight balance equalities, all $170$ joint upper rows of §271, all $51$ additional rows in the finite Bloch list below, and the entire nonlinear system (275.1). At $(r,c,u)=(2,1/8,1/2)$ their relaxed original objective is exactly

$$
 \Delta_{\mathrm{rel}}=-\frac{10295939}{698273014400}
 <-\frac{14}{10^6}.
 \tag{275.3}
$$

Proof. The balance equalities are $\sum_j(V^a_{ij}+V^a_{ji})=1$, counting a loop twice. The four loop sums $W_{ii}+C_{ii}$ are $(t,t,z,1/4)$; the six combined unoriented pair sums, in order $01,02,03,12,13,23$, are $(1,123/200,0,23/200,1/2,1)$. Thus the ten original upper rows hold. Substitution in the twelve rank-two rows (268.2) gives maximum left side $769/200$ for the warm choice and $327/100$ for the cold choice, both below $4$. The row sums are

$$
 q^w=(0,1,z,1-z),\qquad q^c=(t,t,1-2z,3/4+z).
$$

The common-occupation intervals in §271 admit $p=(0,t,0,1-t)$, with $\sum_i p_i=1$, so all twenty-eight occupation rows hold.

For (275.1), every pair in either mode has $V^a_{ij}V^a_{ji}=0$. Set $A=V^b_{ii}$, $B=V^b_{jj}$, $q=q_i^b-q_j^b$ and $s=1-V^a_{ij}-V^a_{ji}-q^2-A-B$. The required inequality is exactly $s+2\sqrt{AB}\ge0$. In the same pair order the six values of $s$ are

$$
\begin{aligned}
 a=w:\quad&(-77/200,\ 3319/6400,\ 34071/160000,\ 3319/6400,\ 34071/160000,\ 5239/40000),\\
 a=c:\quad&(0,\ 9271/40000,\ 4671/40000,\ 71/40000,\ 13871/40000,\ -729/10000).
\end{aligned}
 \tag{275.4}
$$

Every entry is nonnegative except the warm pair $01$ and cold pair $23$. In those two cases $A=B$, respectively $77/400$ and $27/200$; the left sides of (275.1) are respectively $1$ and $8029/10000$. This proves all twelve nonlinear assertions. Every rational cut (271.1), for every rational cut parameter and positive rational scale, follows by its displayed tangent and square inequalities. In particular all spectator rows and every member of the finite $51$-cut list hold. Balance-equivalent shifts (272.1) preserve these conclusions.

Here is a direct evaluation of the objective, independent of logarithm rounding. For $x=(2,1,1/8,1/16)$, $m_i=x_i^3$ and $T=\sum_i m_i=36873/4096$, the costs of (272.3) can be written

$$
 a^b_{ij}=g_b(t_b^3m_i+m_j-t_b^2x_i^2x_j-t_bx_ix_j^2)-f_bm_i,
 \quad
 (t_b,g_b,f_b)=
 \begin{cases}
 (2,1/4,765/1456),&b=w,\\
 (16,9/16388,765/364),&b=c.
 \end{cases}
 \tag{275.5}
$$

The entropy numerator is $\mathcal H=T\log T-\sum_i m_i\log m_i-T\log(9\cdot4097/(8\cdot4096))$. Since $T=9\cdot4097/4096$ and $m=(8,1,1/512,1/4096)$, it reduces to $\mathcal H=(12399/4096)\log2$. With $v$ the row-major concatenation of (275.2), exact rational arithmetic gives

$$
 a\cdot v=-\frac{2591382497157}{4886718054400},\qquad
 \alpha_0\mathcal H=\frac{3161745}{5963776},\qquad
 \frac{a\cdot v+\alpha_0\mathcal H}{T}
 =-\frac{10295939}{698273014400}.
 \tag{275.6}
$$

This proves (275.3) for the relaxed objective with both original Gibbs fields and both mixed powers intact. $\square$

## 276. Genuine saturation forces four common-frame identities

**theorem 276.1 (physical compatibility at a saturated warm transition).** For an actual common orthonormal complex frame of the two literal jumps, $W_{10}=1$ implies

$$
 C_{21}=C_{30},\qquad C_{20}=C_{31},\qquad
 C_{12}=C_{03},\qquad C_{02}=C_{13}.
 \tag{276.1}
$$

Proof. The chain $1=|\langle\psi_1,J_w\psi_0\rangle|\le\|J_w\psi_0\|\le1$ forces $\psi_0$ into the initial space of $J_w$ and $\psi_1$ to be its image, up to phase. Rephase to write $\psi_0=|1\rangle\otimes v$ and $\psi_1=|0\rangle\otimes v$ for a unit cold vector $v$. Choose a unit cold vector $w\perp v$. Completeness of this four-dimensional frame gives

$$
 \psi_k=a_k|0\rangle\otimes w+b_k|1\rangle\otimes w\quad(k=2,3),
 \qquad
 U=\begin{pmatrix}a_2&a_3\\b_2&b_3\end{pmatrix}\in U(2).
 \tag{276.2}
$$

Let $A=\langle w,ev\rangle$ and $B=\langle v,ew\rangle$. The actual parity sign in $J_c=Z\otimes e$ gives, for $k=2,3$,

$$
 C_{k0}=|A|^2|b_k|^2,\quad C_{k1}=|A|^2|a_k|^2,\qquad
 C_{0k}=|B|^2|b_k|^2,\quad C_{1k}=|B|^2|a_k|^2.
 \tag{276.3}
$$

The row and column norms of $U$ imply $|a_2|^2=|b_3|^2$ and $|b_2|^2=|a_3|^2$. These give exactly the four equalities (276.1), including the two reverse-transition companions. No real-frame assumption is used. $\square$

In (275.2), $W_{10}=1$ but

$$
 C_{21}-C_{30}=\frac12-2t=\frac{23}{200},\qquad
 C_{20}-C_{31}=\frac{23}{200},\qquad
 C_{12}-C_{03}=C_{02}-C_{13}=0.
 \tag{276.4}
$$

Thus $23/200$ is the exact violation of a necessary physical identity, not a negative physical deficit. This obstruction persists after imposing the saturated-pair loop relation (270.7): that pair has $q_0^c=q_1^c=t$ and equal loop squares $t$, so opposite loop amplitudes can satisfy that relation algebraically. Identity (276.1) additionally tests compatibility with the same remaining two frame vectors. No physical realization of the loop data is inferred.

## 277. A uniform stability bound near genuine saturation

**theorem 277.1 (uniform common-frame stability).** For every physical two-mode frame and each of the four differences $d$ in (276.1),

$$
 d^2\le288(1-W_{10}).
 \tag{277.1}
$$

The same assertion holds after relabelling the frame, or interchanging physical modes by the fermionic swap of §268. The constant is a uniform bound; optimality is not asserted.

Proof. Write $w_0=W_{10}>0$ and rephase $\psi_1$ so $\langle\psi_1,J_w\psi_0\rangle=\sqrt{w_0}$. Put $P=J_w^\ast J_w$, $p=\|P\psi_0\|^2$ and

$$
 \phi_0=P\psi_0/\sqrt p,\qquad \phi_1=J_w\phi_0,\qquad
 h=\sqrt{2(1-\sqrt{w_0})}.
$$

Here $w_0\le p\le1$, the vectors $\phi_0,\phi_1$ are orthonormal, and $\langle\phi_0,\psi_0\rangle=\sqrt p$, $\langle\psi_1,\phi_1\rangle=\sqrt{w_0/p}$ are both at least $\sqrt{w_0}$. Consequently $\|\psi_i-\phi_i\|\le h$ for $i=0,1$.

For any two unit vectors $a,b$, a unitary $R$ mapping $a$ to $b$ and fixing their span's orthogonal complement can be chosen with $\|R-I\|=\|a-b\|$. Indeed, if $b=\alpha a+\beta v$, $\beta\ge0$, $v\perp a$, use $\left(\begin{smallmatrix}\alpha&-\beta\\\beta&\overline\alpha\end{smallmatrix}\right)$ on $(a,v)$. It is unitary and $R+R^\ast=2\operatorname{Re}(\alpha)I$ on that plane, proving the norm formula. For collinear vectors multiply their common line by $\alpha$.

First apply this rotation to send $\psi_0$ to $\phi_0$, at cost at most $h$. Its image of $\psi_1$ lies in $\phi_0^\perp$ and is within $2h$ of $\phi_1$. A second such rotation inside $\phi_0^\perp$ fixes $\phi_0$ and sends that image to $\phi_1$, at cost at most $2h$. Their product $R$ satisfies $\|R-I\|\le3h$. The adjusted frame $\widetilde\psi_i=R\psi_i$ is genuinely saturated, since $J_w\widetilde\psi_0=\widetilde\psi_1$.

For unit vectors, the half trace distance of their vector states is at most their vector distance. Hence each endpoint state's half trace distance under this adjustment is at most $3h$. For fixed source, a squared transition is the target expectation of the positive contraction $J|\psi_j\rangle\langle\psi_j|J^\ast$; for fixed target it is the source expectation of $J^\ast|\psi_i\rangle\langle\psi_i|J$. Changing the endpoints in succession therefore changes each transition probability by at most $6h$. Each matched difference vanishes in the saturated frame by Theorem 276.1, so $|d|\le12h$. Thus

$$
 d^2\le144h^2=288(1-\sqrt{w_0})\le288(1-w_0).
$$

For $w_0=0$, $|d|\le1$ proves (277.1) directly. $\square$

For every rational $\lambda$, a necessary rational linear cut follows:

$$
 2\lambda d-\lambda^2\le288(1-W_{10}),
 \tag{277.2}
$$

because $2\lambda d-\lambda^2\le d^2$. Taking $d=C_{21}-C_{30}$ and $\lambda=23/200$ makes (275.2) violate (277.2) by $529/40000$. Thus the uniform estimate also supplies an exact linear separator for this witness.

The square-root order in the stability estimate is sharp. Put $v=(|0\rangle+|1\rangle)/\sqrt2$ and $w=(|0\rangle-|1\rangle)/\sqrt2$. Take the vectors $|1\rangle\otimes v$, $|0\rangle\otimes v$, $|0\rangle\otimes w$, $|1\rangle\otimes w$ in that order. Rotate only the middle two vectors by the real coefficients $(\cos\theta,\sin\theta)$ and $(-\sin\theta,\cos\theta)$, respectively. Direct substitution of the literal jumps gives

$$
W_{10}=\cos^2\theta,\qquad C_{30}=\frac14,\qquad C_{21}=\frac{(\cos\theta-\sin\theta)^4}{4}.
$$

Hence $(C_{21}-C_{30})/\sqrt{1-W_{10}}\to-1$ as $\theta\downarrow0$. Assigning any ordered positive trace-one spectrum to the rotated orthonormal frame gives a faithful physical state. The example rules out a uniform bound of smaller order than $\sqrt{1-W_{10}}$ for this entry difference.

## 278. Finite replay, provenance and the open original sign

The evidence entry point is [gibbs_relaxation_witness.py](../wu-warm-coherence-evidence/sharp/gibbs_relaxation_witness.py), using adjacent [bloch_cover.py](../wu-warm-coherence-evidence/sharp/bloch_cover.py) and [bloch-cuts.json](../wu-warm-coherence-evidence/sharp/bloch-cuts.json). The latter contains exactly $51$ tuples $(a,i,j,t,s)$ specifying (271.1), with mode $0=w$, $1=c$, $i<j$ and rational strings for $t,s$. Installation uses (272.1). The dependencies are adjacent [joint_cover.py](../wu-warm-coherence-evidence/sharp/joint_cover.py), [joint_cuts.py](../wu-warm-coherence-evidence/sharp/joint_cuts.py), [sharp_cover.py](../wu-warm-coherence-evidence/sharp/sharp_cover.py), [cuts.py](../wu-warm-coherence-evidence/sharp/cuts.py), and the already certified sibling [lower/exact_replay.py](../wu-warm-coherence-evidence/lower/exact_replay.py).

Run `python3 -B gibbs_relaxation_witness.py` from the `sharp` directory. The no-option path uses exact fractions and the standard library. It installs $170+51=221$ upper rows, checks all balances and installed inequalities, and checks all twelve instances of (275.1) by $s\ge0$ or $s^2\le4AB$. Its outward entropy upper bound also gives $\Delta_{\mathrm{rel}}<-14/10^6$. A fresh terminal replay returned `PASS` with identity gap `23/200`; replay with the published entropy backend also returned `PASS`. No separate slab computation is needed for these pointwise assertions.

The checker additionally contains a different rational table with upper bound $-1/40000$ that satisfies the $221$ selected rows but violates the further individual cut $(a,i,j,t,s)=(0,0,1,0,127/128)$ by $15/1806448$. That first table proves only insufficiency of the finite list. It is the second table (275.2), with the proof in §275, that survives the entire nonlinear phase-blind pairwise family.

| New evidence file | Bytes | SHA-256 |
| --- | ---: | --- |
| `gibbs_relaxation_witness.py` | 3156 | `5b1028d9a4195a734f128d16203b8de0ada362aae435727ce673a7455fd3d6c3` |
| `bloch_cover.py` | 3000 | `02d87e46c47aacdd10634ecd2eac8bc426efa8fa4e26fdad70a6a8c54e403170` |
| `bloch-cuts.json` | 1397 | `3b6eb250d8972f6434221b9c7bf94b28658d1bc52a143ef339fb583e5eaf91f6` |

Wu retains attribution for the original functional and coefficient, [arXiv:2610.33686v1, Remark 3.15 and (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54). The supplied Gibbs-saturation proof and rational checker provide the constructions here; the four identities, uniform rotation estimate and exact arithmetic were independently checked for this append. The pairwise Bloch theorem and finite-cut conventions are inherited from §§270–272.

The original sign for arbitrary coherent physical states remains open. The negative number (275.3) is attained by a nonphysical transition table, so it gives no negative state on the physical orbit with this spectrum. The actual Gibbs state $D$ of (270.1) has these ordered roots and $\Delta(D)=0$. The original-observable transformation in §274 and all previously certified slabs retain their stated scope; this append adds no positive slab and no physical counterexample. These are ordinary mathematical proofs and exact finite arithmetic, without a Lean/kernel verification claim.

## 追加锚（本行以下为增补区）

## 279. A fixed saturated CAR plane and the exact other-mode block

This append continues §§275–278 at Theory pin `62783a8eedb59d9e74f5ee7cae7cd5f89264ef76`. Work in the literal $n$-mode CAR representation, $n\ge2$, with target-first transition entries. Write $\mathcal H=\mathbb C^2\otimes H$, $d=\dim H=2^{n-1}$, $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$ and $J_a=e\otimes I_H$. Fix one other mode $b$.

**lemma 279.1 (CAR block and saturated columns).** The other jump has exactly the form

$$
J_b=Z\otimes K,\qquad K^2=0,\qquad K^\ast K+KK^\ast=I_H.
\tag{279.1}
$$

If an orthonormal frame satisfies $W^a_{10}=|\langle\psi_1,J_a\psi_0\rangle|^2=1$, phases can be chosen so that

$$
\psi_0=|1\rangle\otimes v,\qquad \psi_1=|0\rangle\otimes v,\qquad \|v\|=1.
\tag{279.2}
$$

Fix these vectors pointwise. Put $S=\operatorname{span}(\psi_0,\psi_1)$, $E=S^\perp=\mathbb C^2\otimes v^\perp$, $m=\dim E=2(d-1)$ and $\mathcal I=\{2,\ldots,2d-1\}$. Define

$$
\zeta=\langle v,Kv\rangle,\qquad x=Kv-\zeta v,\qquad h=\|x\|^2.
\tag{279.3}
$$

For $C_{ij}=|\langle\psi_i,J_b\psi_j\rangle|^2$, the fixed source rows and the two projected outgoing vectors are

$$
C_{00}=C_{11}=|\zeta|^2,\quad C_{10}=C_{01}=0,\qquad
P_EJ_b\psi_0=-|1\rangle\otimes x,\quad
P_EJ_b\psi_1=|0\rangle\otimes x.
\tag{279.4}
$$

Proof. If $J_b=\left(\begin{smallmatrix}A&B\\D&F\end{smallmatrix}\right)$ in the first-mode tensor decomposition, anticommutation with $e\otimes I_H$ gives $D=0$ and $F=-A$; anticommutation with $e^\ast\otimes I_H$ also gives $B=0$. Thus $K=A$ and the remaining CAR relations give (279.1). The equality chain $1=|\langle\psi_1,J_a\psi_0\rangle|\le\|J_a\psi_0\|\le1$ forces (279.2). Applying $Z\otimes K$ now gives (279.4), including its minus sign. $\square$

Only the common orthonormal completion $(\psi_k)_{k\in\mathcal I}$ in $E$ will vary below; $J_a,J_b,v,S,\zeta,h$ remain fixed. This specifies a projection of actual common-frame data onto two outgoing columns of one other mode.

## 280. Exact joint outgoing compatibility by a polygon condition

**theorem 280.1 (two-vector unistochastic completion).** If $h=0$, both outgoing columns on $\mathcal I$ vanish. If $h>0$, a prescribed pair $A_k=C_{k0}$, $B_k=C_{k1}$ on $\mathcal I$ is realized by a common orthonormal completion of (279.2) if and only if $p=A/h$, $q=B/h$ satisfy

$$
p_k,q_k\ge0,\qquad \sum_kp_k=\sum_kq_k=1,\qquad
2\max_k\sqrt{p_kq_k}\le\sum_k\sqrt{p_kq_k}.
\tag{280.1}
$$

Equivalently, $p,q$ are the first two columns of the entrywise squared moduli of some $m\times m$ unitary. This equivalence concerns the two columns jointly.

Proof. For $h>0$, the vectors $u=-|1\rangle\otimes x/\sqrt h$ and $w=|0\rangle\otimes x/\sqrt h$ are orthonormal in $E$. Their coordinates $\alpha_k,\beta_k$ in any common completion satisfy $|\alpha_k|^2=p_k$, $|\beta_k|^2=q_k$ and $\sum_k\overline{\alpha_k}\beta_k=0$. The triangle inequality gives the last condition in (280.1).

Conversely, nonnegative lengths $\ell_k$ admit complex segments of those lengths summing to zero precisely when $2\max_k\ell_k\le\sum_k\ell_k$. For completeness, the attainable magnitudes of their sum form

$$
\left[\max\left(0,2\max_k\ell_k-\sum_k\ell_k\right),\ \sum_k\ell_k\right].
\tag{280.2}
$$

Starting with one segment, adding a segment of length $a$ changes an attainable interval $[L,U]$ into $[\max(0,L-a,a-U),U+a]$: at magnitude $r\in[L,U]$, rotation of the new segment gives $[|r-a|,r+a]$, and continuity fills the resulting interval. Induction gives (280.2), including zero lengths.

Apply this with $\ell_k=\sqrt{p_kq_k}$ and choose phases $\theta_k$ with $\sum_k\ell_ke^{i\theta_k}=0$. Then $\alpha_k=\sqrt{p_k}$ and $\beta_k=\sqrt{q_k}e^{i\theta_k}$ form an orthonormal pair. The isometry $u\mapsto\alpha$, $w\mapsto\beta$ extends to a unitary $E\to\mathbb C^m$; its inverse coordinate basis is the required completion. Thus the fixed source vectors are unaffected. The case $h=0$ follows directly from (279.4). $\square$

For two physical modes, $m=2$. The polygon condition is $p_2q_2=p_3q_3$; normalization turns this into $p_2+q_2=1$, hence $p_2=q_3$ and $p_3=q_2$. Therefore $C_{20}=C_{31}$ and $C_{30}=C_{21}$, exactly the two outgoing identities of Theorem 276.1. Applying the same argument separately to $K^\ast$ gives its incoming companions $C_{02}=C_{13}$ and $C_{03}=C_{12}$. If the corresponding projected norm vanishes, those identities are automatic. Separate outgoing and incoming realizability does not assert that arbitrary prescribed pairs of both kinds share one completion.

## 281. A three-mode obstruction inside the exact convex hull

Let $\mathcal F_v$ be the set of normalized pairs $(p,q)$ physically realized in Theorem 280.1 for the fixed $v$ and $h>0$.

**theorem 281.1 (precise convex hull and nonlinear obstruction).** For these same physical data,

$$
\begin{aligned}
\operatorname{conv}\mathcal F_v
&=\left\{(p,q):p,q\ge0,\ \sum_kp_k=\sum_kq_k=1,\ p_k+q_k\le1\ \text{for every }k\right\}\\
&=\operatorname{conv}\{(\delta_r,\delta_s):r,s\in\mathcal I,\ r\ne s\},
\end{aligned}
\tag{281.1}
$$

where $\delta_r$ is the coordinate probability vector. In unnormalized coordinates the hull is exactly

$$
A,B\ge0,\qquad \sum_kA_k=\sum_kB_k=h,\qquad A_k+B_k\le h\quad(k\in\mathcal I),
\tag{281.2}
$$

with the fixed source rows (279.4) adjoined. For $h=0$ it is the singleton with $A=B=0$.

Proof. For an orthonormal pair $\alpha,\beta$, the diagonal entries of its rank-two orthogonal projection give $p_k+q_k\le1$. This proves necessity for the hull. Conversely, when $m>2$, append $m-2$ identical columns with entries $(1-p_k-q_k)/(m-2)$. Each new column sums to one, and every row of the completed nonnegative $m\times m$ matrix sums to one. Birkhoff–von Neumann decomposes it into a convex combination of permutation matrices. Their first two columns are $(\delta_r,\delta_s)$ with $r\ne s$, each realized by a completion of the fixed orthonormal pair $u,w$. When $m=2$, the two row bounds and total sum force both row sums to equal one, so the same decomposition applies directly. Scaling by $h$ proves (281.2). $\square$

For a concrete three-mode instance, take $J_a=e\otimes I\otimes I$, $J_b=Z\otimes e\otimes I$ and $v=|10\rangle$. Then $\psi_0=|110\rangle$, $\psi_1=|010\rangle$, $\zeta=0$, $h=1$, and $m=6$. Prescribe, in the complementary spectral-label order $2,3,4,5,6,7$,

$$
p=(1/2,1/2,0,0,0,0),\qquad
q=(1/2,0,1/2,0,0,0).
\tag{281.3}
$$

Both sums equal one and all row bounds hold. Yet the overlap lengths are $(1/2,0,0,0,0,0)$, so (280.1) would require $1\le1/2$. Thus (281.3) has no common physical completion. Zero padding gives the same obstruction for more modes, choosing mode $b$ occupied and all other occupations fixed in $v$.

Nevertheless the exact pair has the decomposition

$$
(p,q)=\tfrac12(\delta_2,\delta_4)+\tfrac12(\delta_3,\delta_2).
\tag{281.4}
$$

Both summands are physical for the very same fixed source vectors: put the two orthogonal projected jump vectors at the indicated distinct complementary labels and complete the basis. Any affine linear inequality valid for all physical two-column data is valid on their convex hull, hence on (281.4), including the fixed source rows. Consequently no valid linear inequality on just these two outgoing probability columns separates this exact nonphysical pair. The polygon obstruction detects nonconvex compatibility that their complete family of linear inequalities cannot detect. A linear separation using further common-frame observables is a different question; (281.1) assumes no independence of the omitted data.

## 282. Approximate completion of the same two-column data

**proposition 282.1 (physical correction of noisy columns).** Let $d=(2\max_k\sqrt{p_kq_k}-\sum_k\sqrt{p_kq_k})_+$. The interval of attainable polygon moduli gives $d$ as the exact least inner-product modulus of two unit vectors with probability columns $p,q$. A physical completion exists with its first column still $p$ and with a second column $q'$ satisfying $\|q-q'\|_1\le2d$. Conversely, for every physically completed pair $(p',q')$,
$$
\|p-p'\|_1+\|q-q'\|_1\ge d^2/2.
$$

For the upper bound, choose unit amplitudes $a,b$ attaining $d$. If $d<1$, project $b$ orthogonally to $a$ and normalize. The resulting $b'$ has overlap $\sqrt{1-d^2}$ with $b$. The pure-state trace-distance formula and the same coordinate measurement give the bound $2d$. At $d=1$ any orthogonal unit vector gives the bound $2$. Complete the resulting orthonormal pair in the fixed physical complement. For the lower bound, use the phases of a realizing pair of $(p',q')$ to construct amplitudes for $(p,q)$. Their overlap is at most $\|\sqrt{p}-\sqrt{p'}\|_2+\|\sqrt{q}-\sqrt{q'}\|_2$, since the starting amplitudes are orthogonal. Apply $(\sqrt{x}-\sqrt{y})^2\le |x-y|$ and Cauchy–Schwarz.

For the separated pair $p=(1/2,1/2,0,\ldots)$ and $q=(1/2,0,1/2,\ldots)$, the exact minimum at fixed $p$ is $\|q-q'\|_1=1/2$. Orthogonality forces the first two entries of $q'$ to agree. The pair with $q'=(1/4,1/4,1/2,\ldots)$ realizes equality by opposite relative phases in its first two entries.

## 283. Simultaneous incoming and outgoing columns in the same three-mode frame

**proposition 283.1 (pairwise completion fails for four actual jump observables).** In the literal three-mode CAR model there is a fixed saturated source pair and a rational list of the four normalized incoming and outgoing probability columns of a second mode such that each choice of two columns is physically realizable. The entire list is in the convex hull of physical lists and has no common orthonormal realization.

Proof. Write $J_a=e\otimes I$ and $J_b=Z\otimes K$, with $K=e\otimes I$ on the remaining two qubits. For $0<q<1$ set $v=\sqrt q|00\rangle+\sqrt{1-q}|11\rangle$. The projections of the two $J_b$ images and the two $J_b^*$ images of the saturated pair onto its six-dimensional orthogonal complement are $-|1\rangle\otimes Kv$, $|0\rangle\otimes Kv$, $-|1\rangle\otimes K^*v$, and $|0\rangle\otimes K^*v$. Here $Kv=\sqrt{1-q}|01\rangle$ and $K^*v=\sqrt q|10\rangle$ are orthogonal to one another and to $v$. The four normalized images are orthonormal. A common completion therefore realizes exactly the squared moduli of a six-by-four isometry. Each such isometry is attained by extending its columns and rotating the complement while fixing the saturated source pair.

The list is
$$
B=\frac13\begin{pmatrix}
1&1&1&0\\
1&1&1&0\\
1&0&0&0\\
0&1&0&0\\
0&0&1&0\\
0&0&0&3
\end{pmatrix}.
$$
Any two of the first three columns overlap in exactly the first two rows, at equal lengths $1/3$. Opposite relative phases attain pairwise orthogonality there. The last column is disjoint from the first three. A common realization would require the first three columns to have mutually orthogonal, nonzero restrictions to the first two rows. The private rows have disjoint supports, so they contribute zero to those inner products. Three orthogonal nonzero vectors in $\mathbb C^2$ are impossible.

Number the rows from one to six. The lists that assign the four columns to $(3,1,2,6)$, $(2,4,1,6)$, and $(1,2,5,6)$ are physical isometries. Their average gives $B$. For the unnormalized jump probabilities the outgoing columns have common factor $1-q$ and the incoming columns have common factor $q$. Thus the same physical model separates simultaneous realizability from every test using one pair of columns. $\square$

## 284. Verified antecedents and the original Wu sign

At read-only main pin `490229878638df6830fa07b4d9715cd88927c930`, the squared-amplitude transition law and double stochasticity are supplied by `D5/S3/Quantum/Decoherence/ProjectedUnistochasticDynamics.lean`, theorem `projected_dynamics_is_unistochastic`, using `RHLinalg.normSqMatrix_mem_doublyStochastic_of_unitary`. The polygon closure and orthogonal-amplitude lift already occur as the private lemmas `polygon` and `amplitudes` in `D5/S3/Quantum/Matrix/Unistochastic/BraceletMonoid.lean`; they are inherited ingredients here. The classical Birkhoff–von Neumann theorem is used as `exists_eq_sum_perm_of_mem_doublyStochastic` and `doublyStochastic_eq_convexHull_permMatrix` in `Mathlib/Analysis/Convex/Birkhoff.lean`, whose file credits Bhavik Mehta, at the manifest-pinned Mathlib revision `56a005855ea17e0b0958f73ec801ae140b0a1679`. The former is also used in `D5/S3/Weil/ZetaLinear/VonNeumann.lean`.

The supplied higher-CAR saturation argument gives the fixed-plane reduction, its exact two-column projection, and the convex-hull application above. These are ordinary mathematical proofs; no new Lean/kernel verification or literature-wide novelty is asserted. The criterion in Theorem 280.1 concerns the two outgoing columns of one other mode. Proposition 283.1 concerns the joint incoming and outgoing columns in a fixed three-mode example. Assigning a positive trace-one spectrum to an actual completed frame gives a faithful physical state, but the nonphysical pair (281.3) supplies none.

Wu retains attribution for the original functional and coefficient, [arXiv:2610.33686v1, Remark 3.15 and (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54). The general signed Wu inequality remains open.

## 追加锚（本行以下为增补区）

## 285. The full complex frame at a saturated warm transition

This append continues §§279–284 at Theory pin `b175cae8c4fa99d94b2a6bd1fcf5148f894c50cc`. Retain the original deficit $\Delta=\Delta_{16}$ of (246.1), ordinary trace, natural logarithms, warm-first occupation order $00,01,10,11$, and the literal CAR jumps

$$
 J_w=e\otimes I,\qquad J_c=Z\otimes e,\qquad
 e=|0\rangle\langle1|,\quad Z=\operatorname{diag}(1,-1).
$$

The physical root odds remain $(2,16)$ throughout. The variable roots are the ordered cubic roots of a trace-one density, divided by their second root:

$$
\begin{gathered}
 x=(r,1,c,cu),\qquad m_i=x_i^3,\quad T=\sum_i m_i,\qquad
 \rho=T^{-1}\sum_i m_i|\psi_i\rangle\langle\psi_i|,\\
 \mathcal B=[49/25,51/25]\times[7/100,1/5]\times[4/25,41/50].
 \tag{285.1}
\end{gathered}
$$

Every frame here is an actual orthonormal complex frame, and $W_{ij}=|\langle\psi_i,J_w\psi_j\rangle|^2$, $C_{ij}=|\langle\psi_i,J_c\psi_j\rangle|^2$ have target index first.

**lemma 285.1 (both transition tables, with all phases retained).** If $W_{10}=1$, rephase the first two vectors as in Theorem 276.1 to obtain

$$
\begin{gathered}
 \psi_0=|1\rangle\otimes v,\qquad \psi_1=|0\rangle\otimes v,\qquad
 \psi_k=a_k|0\rangle\otimes w+b_k|1\rangle\otimes w\quad(k=2,3),\\
 \|v\|=\|w\|=1,\quad w\perp v,\qquad
 U=\begin{pmatrix}a_2&a_3\\b_2&b_3\end{pmatrix}\in U(2).
 \tag{285.2}
\end{gathered}
$$

Set $q=|\langle0,v\rangle|^2$, $p=|a_2|^2$, $d=q(1-q)$ and $z=p(1-p)$. Then $0\le p,q\le1$ and

$$
 W=\begin{pmatrix}
 0&0&0&0\\
 1&0&0&0\\
 0&0&z&p^2\\
 0&0&(1-p)^2&z
 \end{pmatrix},
 \tag{285.3}
$$

$$
 C=\begin{pmatrix}
 d&0&(1-p)q^2&pq^2\\
 0&d&pq^2&(1-p)q^2\\
 (1-p)(1-q)^2&p(1-q)^2&d(1-2p)^2&4dz\\
 p(1-q)^2&(1-p)(1-q)^2&4dz&d(1-2p)^2
 \end{pmatrix}.
 \tag{285.4}
$$

Proof. The equality chain $1=|\langle\psi_1,J_w\psi_0\rangle|\le\|J_w\psi_0\|\le1$ gives (285.2). The warm jump preserves the cold line, so its cross blocks vanish and its residual block is $U^*eU$. Unitarity gives

$$
 |a_2|^2=|b_3|^2=p,\qquad |b_2|^2=|a_3|^2=1-p,
$$

which proves (285.3). For the cold jump put $A=\langle w,ev\rangle$, $B=\langle v,ew\rangle$. Its cross amplitudes are exactly

$$
 \langle\psi_k,J_c\psi_0\rangle=-\overline b_k A,\quad
 \langle\psi_k,J_c\psi_1\rangle=\overline a_k A,\quad
 \langle\psi_0,J_c\psi_k\rangle=-b_kB,\quad
 \langle\psi_1,J_c\psi_k\rangle=a_kB.
$$

Since $v,w$ are an orthonormal cold basis,

$$
 |A|^2=(1-q)^2,\quad |B|^2=q^2,\quad
 |\langle v,ev\rangle|^2=|\langle w,ew\rangle|^2=d.
$$

The cold block on the residual plane is $\langle w,ew\rangle U^*ZU$. Its diagonal squared moduli are $(1-2p)^2$ and its off-diagonal squared moduli are $4p(1-p)$: indeed $\overline a_2a_3+\overline b_2b_3=0$, so the off-diagonal entry of $U^*ZU$ is $2\overline a_2a_3$. The first block is $\operatorname{diag}(-\langle v,ev\rangle,\langle v,ev\rangle)$. This proves every entry of (285.4), including the loops. All phase cancellation follows from these identities for arbitrary complex vectors; no real-frame restriction has been imposed. $\square$

## 286. An exact positive rotation price on the entire original closed root box

For fixed roots and the same cold lines $v,w$, replace only the residual warm basis by $p=0$. The resulting density is

$$
 \rho_0=\frac1T\left[
 |0\rangle\langle0|\otimes(m_1|v\rangle\langle v|+m_3|w\rangle\langle w|)
 +|1\rangle\langle1|\otimes(m_0|v\rangle\langle v|+m_2|w\rangle\langle w|)
 \right].
 \tag{286.1}
$$

It is classical in the actual warm occupation basis. The full complex warm-classical Theorem 247.1 therefore gives $\Delta(\rho_0)\ge0$, with equality exactly at the true Gibbs density $D=d_w\otimes d_c$.

**theorem 286.1 (full-box saturated positivity and a residual mixing penalty).** For every $(r,c,u)\in\mathcal B$ and every actual complex frame with $W_{10}=1$,

$$
 T\,[\Delta(\rho)-\Delta(\rho_0)]\ge\frac{p}{20000},\qquad
 \Delta(\rho)\ge0,\qquad
 \Delta(\rho)=0\ \Longleftrightarrow\ \rho=D.
 \tag{286.2}
$$

Proof. Use precisely the rational costs $a^w_{ij},a^c_{ij}$ of (255.1), including both actual Gibbs fields and both directed mixed traces. Namely

$$
 a^w_{ij}=\tfrac14(2x_i-x_j)^2(2x_i+x_j)-\tfrac{765}{1456}x_i^3,
 \qquad
 a^c_{ij}=\tfrac9{16388}(16x_i-x_j)^2(16x_i+x_j)-\tfrac{765}{364}x_i^3.
$$

The fixed-root entropy numerator in (255.1) cancels from the difference. Define the following polynomials in $(r,c,u)$:

$$
\begin{aligned}
 A_0&=a^w_{22}-2a^w_{32}+a^w_{33},&
 A_1&=a^w_{23}-a^w_{32},\\
 \mathsf O&=-a^c_{20}+a^c_{21}+a^c_{30}-a^c_{31},&
 \mathsf I&=-a^c_{02}+a^c_{03}+a^c_{12}-a^c_{13},\\
 H&=-a^c_{22}+a^c_{23}+a^c_{32}-a^c_{33}.&&
\end{aligned}
$$

Substitution of both tables gives the polynomial identity

$$
\begin{aligned}
 T[\Delta(\rho)-\Delta(\rho_0)]&=pF(p,q),\\
 F(p,q)&=(1-p)A_0+pA_1
       +(1-q)^2\mathsf O+q^2\mathsf I+4(1-p)q(1-q)H.
 \tag{286.3}
\end{aligned}
$$

This identity includes $p=0$, without division by a numerical value of $p$. Writing $B_k^n(t)=\binom nk t^k(1-t)^{n-k}$, its degree $(1,2)$ tensor Bernstein representation is

$$
 F(p,q)=\sum_{i=0}^1\sum_{j=0}^2 b_{ij}B_i^1(p)B_j^2(q),\qquad
 (b_{ij})=\begin{pmatrix}
 A_0+\mathsf O&A_0+2H&A_0+\mathsf I\\
 A_1+\mathsf O&A_1&A_1+\mathsf I
 \end{pmatrix}.
 \tag{286.4}
$$

Here is the exact finite root-box check, specified independently of executable code. Expand each $b=b_{ij}$ as $\sum_n b_n r^{n_1}c^{n_2}u^{n_3}$. Its actual coordinate degree is $d=(2,3,3)$ for $j=0,2$ and $d=(0,3,3)$ for $j=1$. Let $l=(49/25,7/100,4/25)$ and $h=(2/25,13/100,33/50)$, the lower corner and side lengths of $\mathcal B$. Substitute $(r,c,u)=l+h\,t$ and convert to tensor Bernstein degree $d$ by

$$
 \widetilde b_\nu=\sum_{n\ge\nu}b_n
       \prod_{a=1}^3\binom{n_a}{\nu_a}l_a^{n_a-\nu_a}h_a^{\nu_a},\qquad
 \beta_k=\sum_{\nu\le k}\widetilde b_\nu
       \prod_{a=1}^3\frac{\binom{k_a}{\nu_a}}{\binom{d_a}{\nu_a}}
 \quad(0\le k\le d).
 \tag{286.5}
$$

The six exact minima of these rational coefficient lists are

| $(i,j)$ | $\min_k\beta_k$ for $b_{ij}$ |
|---|---|
| $(0,0)$ | $70736019252129/106522000000000000$ |
| $(0,1)$ | $699155079/12050000000000$ |
| $(0,2)$ | $551790358836129/106522000000000000$ |
| $(1,0)$ | $73967794044921/106522000000000000$ |
| $(1,1)$ | $4241305593/26000000000000$ |
| $(1,2)$ | $555022133628921/106522000000000000$ |

These are minima of the coefficient lists, not asserted minima of the polynomials. Formula (286.5) uses $48$ coefficients for each outer column and $16$ for each middle-column entry, hence $224$ rational coefficients in total. Every listed minimum exceeds $1/20000$. Tensor Bernstein bases are nonnegative and sum to one on the full closed cube; first apply this fact to $(r,c,u)$ and then to $(p,q)$. Thus $F(p,q)>1/20000$ on $\mathcal B\times[0,1]^2$, including every boundary face. Equations (286.1) and (286.3) prove (286.2): equality first forces $p=0$, and Theorem 247.1 then forces $\rho=D$. Conversely $\Delta(D)=0$. In the present ordering $D$ has $(r,c,u)=(2,1/8,1/2)$ and $p=q=0$, so its equality is included. $\square$

## 287. A uniform near-saturated sector for every complex eigenframe

**theorem 287.1 (uniform width over the full original closed box).** There exists $\epsilon>0$, depending only on the fixed physical odds and $\mathcal B$, such that every density in (285.1) with an actual complex eigenframe satisfying

$$
 W_{10}\ge1-\epsilon
 \tag{287.1}
$$

has $\Delta(\rho)\ge0$, with equality exactly at $\rho=D$. In particular every non-Gibbs density in this sector has strictly positive original deficit.

Proof. The needed neighborhood of the possible equality point comes from the inherited full-complex local Gibbs theorem, [all-real Theorem 15.1](WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md#15-a-common-local-wu-neighborhood-through-saturation-changes), specialized to two CAR modes, $s=3$, actual biases $(3\log2,12\log2)$ and cap $12\log2$. Its normalization is $\operatorname{Tr}(D\widehat X)=1$. For a faithful trace-one density define

$$
 X(\rho)=D^{-1/6}\rho^{1/3}D^{-1/6},\qquad
 \widehat X(\rho)=\frac{X(\rho)}{\operatorname{Tr}(DX(\rho))}.
 \tag{287.2}
$$

Both maps are continuous, and $X(D)=\widehat X(D)=I$. For the radius $\eta>0$ in that theorem, let $\mathcal U$ be the relatively open set of faithful trace-one densities with $\|\widehat X(\rho)-I\|_{\rm op}<\eta$. It contains $D$. The theorem applies to unrestricted complex Hermitian perturbations. Its parity transport (15.2), with $C=\operatorname{diag}(1,1,1,-1)$ here, commutes with $D$ and preserves centering and this norm, so its conclusion applies to the literal jumps of §285.

The homogeneous observable deficit of $X(\rho)$ is precisely $\Delta(\rho)$, since its sandwiched cube is $\rho$ and has trace one. Positive cubic homogeneity transfers the local theorem from $\widehat X$ to $X$. Equality there is equivalent to $X$ being a positive scalar multiple of $I$, hence, after trace-one normalization, to $\rho=D$. Thus $\Delta\ge0$ in $\mathcal U$, strictly away from $D$.

Now use the compact parameter space $\mathcal K=\mathcal B\times U(4)$, with its columns furnishing the labeled frame. The density map, $W_{10}$, and $\Delta$ are continuous on $\mathcal K$. In particular all densities have a common positive lower spectral bound, for example

$$
 \lambda_{\min}(\rho)\ge
 \frac{(7/625)^3}{(51/25)^3+1+(1/5)^3+(41/250)^3}>0.
 \tag{287.3}
$$

Let $\mathcal N$ be the inverse image of $\mathcal U$ and form the compact set

$$
 \mathcal E=\{k\in\mathcal K\setminus\mathcal N:\ \Delta(\rho(k))\le0\}.
$$

It has no point with $W_{10}=1$: Theorem 286.1 would force $\rho=D\in\mathcal U$. If $\mathcal E$ is nonempty, continuity gives $a=\max_{\mathcal E}W_{10}<1$; choose $\epsilon=(1-a)/2$. If it is empty choose $\epsilon=1/2$. A point satisfying (287.1) cannot lie in $\mathcal E$. Outside $\mathcal N$ it therefore has strictly positive deficit, and inside $\mathcal N$ the local theorem gives nonnegativity with equality only at $D$. This proves a single positive width for every root triple in the original closed box and every complex frame. $\square$

The argument supplies existence of a uniform $\epsilon$, without an explicit numerical width or a positive deficit margin at the Gibbs zero. For any positive invertible original observable $X$, put $Y=D^{1/6}XD^{1/6}$, $T_X=\operatorname{Tr}Y^3$ and $\rho=Y^3/T_X$ as in §246. If this normalized density satisfies the hypotheses, its original homogeneous deficit $T_X\Delta(\rho)$ is nonnegative, with equality exactly for positive scalar $X$.

## 288. Exact replay, inherited inputs, and the remaining frontier

The finite arithmetic in §286 has a portable exact replay, [saturated_warm_sector.py](../wu-warm-coherence-evidence/sharp/saturated_warm_sector.py), with the adjacent [integer_bernstein.py](../wu-warm-coherence-evidence/sharp/integer_bernstein.py). From their directory run

```sh
python3 -B saturated_warm_sector.py
```

It uses only Python's standard library, constructs the original rational costs, forms exactly the six polynomials (286.4), and recomputes the $224$ root-box coefficients by an integer-scaled version of (286.5). It checks the six displayed minima and their strict comparison with $1/20000$. Its completed replay returns `PASS` on the exact full domain (285.1). No floating-point predicate, optimizer, logarithm enclosure, external certificate, or private path is needed. The supplied symbolic replay and its independent power-substitution Bernstein transform were also checked against these same six polynomials and minima. The replay verifies the finite arithmetic; the all-complex table proof, warm-classical equality, and compactness argument supply the continuum conclusions.

The supplied `saturated-warm-sector.txt` and `saturated_warm_sector.py` provide the saturated-sector argument and exact costs application. The full complex warm-classical input is the published Theorem 247.1, not a scalar or fixed-conditional substitute. The neighborhood input is the published all-real Theorem 15.1 and its literal-generator transport (15.2). At read-only main pin `0da1b39ca35429c3fc870afa4b4a848ad0a7095f`, the physical normalization and operator/spectral bridge are already present in `WuTwoTemperatureCubicPhysicalBridge` and `WuTwoTemperatureCubicDeficit.deficit_eq_operator`; they are compatible inherited context, not a formalization of the new claims. These are ordinary mathematical proofs with exact finite replay, without a new Lean/kernel acceptance claim.

Wu retains attribution for the original functional and coefficient, [arXiv:2610.33686v1, Remark 3.15 and (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54). This append proves the entire saturated sector and a uniform neighborhood of it over the full original closed root box. It uses no result from the separate pending Bloch-slab calculation. Physical sectors outside the established neighborhoods and earlier certified regions, and the general signed Wu inequality, remain open.

## 289. The saturated comparison at every colder bias

**theorem 289.1 (uniform saturated rotation price at all cold root odds at least sixteen).** Retain the original closed root box and the exactly saturated frame above. At warm root odds $2$ and every actual cold root odds $R\ge16$, one has
$$
T\bigl[\Delta_R(p,q)-\Delta_R(0,q)\bigr]\ge p/250000.
$$
Consequently $\Delta_R\ge0$ at exact saturation, with equality exactly at the actual Gibbs state. On every compact interval $R\in[16,R_*]$ there is also one positive neighborhood width in $1-W_{10}$ with that same sign and equality characterization.

Proof. The cold marginal is constant along the warm rotation. The cold Gibbs field and both affine cold energy terms cancel in the difference. For each of the two cold mixed traces, the cross terms at $p=0$ pair the two higher roots in the first cold line with the two higher roots in the second cold line. The difference of the $p=0$ trace and the $p$ trace on either directed cross block is $p$ times an ordering product $(x_0^a-x_1^a)(x_2^b-x_3^b)$ or its transpose, times $q^2$ or $(1-q)^2$. Here $(a,b)=(1,2)$ or $(2,1)$, according to the powers and the direction. On the block corresponding to the second cold line, the trace difference is $4p(1-p)q(1-q)(x_2^a-x_3^a)(x_2^b-x_3^b)$. The first cold line is fixed. Thus both cold mixed-trace contributions to the energy difference are nonnegative for all physical $p,q$.

The warm Gibbs field contributes $-p c^3(1-u^3)k_R$ to the unnormalized difference, where
$$
k_R=\frac94\frac{R^2-1}{R^2+R+1}\frac{\log 2}{\log R}.
$$
It decreases on $[16,\infty)$. In fact for $g(R)=(R^2-1)/(R^2+R+1)$ one has $Rg'(R)/g(R)<2/R$ since the difference after cross multiplication factors as $(R^2+1)(R^2-2R-2)>0$. Also $2\log(R)/R<1$ there. Both cold coefficients $\gamma_R R$ and $\gamma_R R^2$, with $\gamma_R=9/[4(1+R^3)]$, decrease there. For a closed interval $[a,b]$, a polynomial lower bound on the difference divided by $p$ uses an outward rational upper bound for $k_a$ and the two exact cold coefficients at $b$. The signs shown above justify each endpoint substitution.

On $[16,28]$, $[28,40]$, and $[40,64]$, apply the same six Bernstein coefficients in $p,q$ and the same root-box bounds to those lower polynomials. The [exact replay](../wu-warm-coherence-evidence/sharp/saturated_cold_extension.py) gives a minimum coefficient strictly greater than $1/100000$. It uses the rational logarithm enclosures from the earlier spectral certificates. For $R\ge64$ one has $k_R\le3/8$. Directly evaluating the warm terms from the saturated transition table gives the warm part of the difference divided by $p$ as
$$
c^3(1-u)\left[
\frac{13u^2}{4}+\frac{5u}{4}+\frac14-k_R(1+u+u^2)
+\frac32 p(1-u^2)
\right].
$$
The bracket is bounded below by $(23/8)u^2+(7/8)u-1/8$. This polynomial increases on the required $u$ interval and its value at $4/25$ exceeds $2/25$. Hence the warm part exceeds $(7/100)^3(1-41/50)(2/25)>1/250000$. The cold part is nonnegative. Theorem 247.1 applies to the $p=0$ state at each $R$ and gives the equality characterization.

For a compact cold interval, the normalized-observable Gibbs neighborhood of the inherited local theorem can be taken uniformly over the temperature range. Its preimage in the product of the root box, the complex unitary group and the temperature interval is relatively open. Its complement is compact. The exact saturated sign is strict on this complement. The same sequence argument at fixed temperature therefore gives one near-saturation width for all $R$ in the interval. $\square$

## 追加锚（本行以下为增补区）
