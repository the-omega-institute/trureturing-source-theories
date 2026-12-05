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
