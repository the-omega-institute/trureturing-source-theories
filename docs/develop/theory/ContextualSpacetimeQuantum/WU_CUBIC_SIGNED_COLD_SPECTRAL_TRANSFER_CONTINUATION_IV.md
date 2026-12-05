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
