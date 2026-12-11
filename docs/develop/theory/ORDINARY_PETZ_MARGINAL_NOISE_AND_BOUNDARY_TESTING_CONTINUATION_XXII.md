# Ordinary Petz marginal noise and boundary testing, continuation XXII

This volume continues [XXI §§1145–1146](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XXI.md#1145-finite-six-for-every-controlled-retained-qubit-reference).
Its antecedent audit is fixed at Theory `354387b7e9f2f994d6df26a5a2bc07b94e7ed625`
(PR #1183). Earlier manuscript and atom bytes are unchanged. New claims
use the native `generic-v1` intake and retain their full proofs.
All spaces are finite dimensional, logarithms natural, and trace norms
are full norms. Inverses and logarithms use the stated supports.
This is ordinary mathematical prose with finite exact certificates;
Lean formalization and frozen coverage are separate resources.

## 1147. Conditional commutation, a common receiver, and an orbit obstruction

Let $R$ have a fixed basis of size $d$ and let $E$ be an environment.
Write $N=\operatorname{Tr}_E$. A controlled reference is
$B=\operatorname{diag}_i(q_i\tau_i)$, with $q_i>0$, $\sum_iq_i=1$,
and environmental densities $\tau_i$. Set $M=\operatorname{diag}_i\tau_i$,
$Q=N(B)$, $P=N(\rho)$ and $D_0=P\otimes I_E$. The actual ordinary
Petz return and true data-processing loss are

$$
Y=\mathcal R_B(P)=\sqrt M D_0\sqrt M,\qquad
\Delta=D(\rho\Vert B)-D(P\Vert Q).
$$

The map $\mathcal R_B(X)=\sqrt M(X\otimes I_E)\sqrt M$ is CPTP,
since $\operatorname{Tr}_E M=I_R$. Both formulas are independent of
the positive $q_i$: on the reference support,
$\log B=\log M+(\log Q)\otimes I_E$.

**Theorem 1147.1 (Conditional commutation and the fixed receiver).**
If $[\rho,M]=0$ and the true loss is finite, then

$$
\|\rho-Y\|_1\le2\sqrt{1-e^{-\Delta}},\qquad
\|\rho^{\otimes n}-Y^{\otimes n}\|_1
\le2\sqrt{1-e^{-n\Delta}}. \tag{1147.1}
$$

For any finite labelled experiment $\{\rho_j\}$ with one such fixed
reference and $[\rho_j,M]=0$ for every label, $N^{\otimes n}$ gives
an exact forward simulation and the single receiver
$\mathcal R_B^{\otimes n}$ has maximum error at most
$2\sqrt{1-e^{-n\max_j\Delta_j}}$. For every prior, collective decision
and loss in $[0,1]$, the optimal retained risk minus the optimal joint
risk lies in $[0,\sqrt{1-e^{-n\max_j\Delta_j}}]$.
If also $[M,D_0]=0$, then $D(\rho\Vert Y)=\Delta$ and
$\|\rho-Y\|_1^2\le2\Delta$.

**Proof.** On $\operatorname{supp}M$ define
$A=M^{-1/2}\rho M^{-1/2}$, and set it to zero on the complement.
Then $[A,M]=0$, $\rho=MA$, $\operatorname{Tr}MA=\operatorname{Tr}MD_0=1$,
and $\Delta=\operatorname{Tr}MA(\log A-\log D_0)$.
Take joint eigenvectors $v_a$ of $M,A$ with eigenvalues $m_a,a_a$,
and eigenvectors $u_b$ of $D_0$ with eigenvalues $b_b$. The weights
$w_{ab}=m_aa_a|\langle v_a,u_b\rangle|^2$ sum to one. Scalar Jensen gives

$$
c:=\operatorname{Tr}M\sqrt A\sqrt{D_0}
=\sum_{w_{ab}>0}w_{ab}e^{-(\log a_a-\log b_b)/2}
\ge e^{-\Delta/2}.
$$

The two unit Hilbert–Schmidt amplitudes $\sqrt M\sqrt A$ and
$\sqrt M\sqrt{D_0}$ have row states $\rho,Y$ and overlap $c$.
Vectorizing them, contracting pure-state trace distance and tensoring
the same amplitudes prove (1147.1). For singular states,
$\operatorname{supp}\rho\subseteq\operatorname{supp}P\otimes E$:
positivity makes every joint vector over $\ker P$ lie in $\ker\rho$.
Thus $w_{ab}>0$ never meets $a_a=0$ or $b_b=0$. Finite loss also
places $\rho$ in $\operatorname{supp}M$, so the same weighted proof applies.
Zero reference populations can be treated only on the common supported
retained domain; a fixed reset supplies an ambient channel extension.
For decisions, pull a joint POVM back through the common receiver.
Each label's loss operator is an effect, so its expectation changes
by at most half the full trace norm. Data processing gives the other
risk inequality. This uses every actual $P_j$; it does not assert
$N(Y_j)=P_j$. The extra commutation permits product logarithms in $Y$;
their cancellation gives the relative-entropy identity, then Pinsker. $\square$

The coefficient-four bound is a specialization of continuation V,
Theorem 462.1, using the normalized reference $M/d$; changing the $q_i$
does not change $Y$ or $\Delta$. Tensorization and collective-risk
antecedents are V Corollary 465.1 and VI Corollary 474.1.
The proof above displays the conditional-matrix hypothesis and extends
the same fixed receiver to arbitrary finite label families.

For controlled $W=\operatorname{diag}_iU_i$, take
$\rho=W(Z\otimes\omega)W^*$ and $\tau_i=U_i\omega U_i^*$.
Then $M=W(I\otimes\omega)W^*$ commutes with $\rho$, even if distinct
$\tau_i$ do not commute. Direct partial trace and entropy cancellation give

$$
P_{ij}=Z_{ij}\operatorname{Tr}(\omega U_j^*U_i),\qquad
\Delta=H(P)-H(Z). \tag{1147.2}
$$

One fixed $W,\omega$ works for every source $Z$ in an experiment.
Theorem 1147.1 also covers conditionals outside this common-unitary orbit
and several environmental spectral sectors, provided $[\rho,M]=0$.
For pure $\omega$, the isometry $V|i\rangle=|i\rangle U_i|\omega\rangle$
identifies $\rho$ with $Z$ and $Y$ with $\Phi^*\Phi(Z)$, where
$\Phi(Z)=Z\circ G$, $G_{ij}=\operatorname{Tr}(\omega U_j^*U_i)$.
The Schur channel and its adjoint are unital and trace preserving.
Operator Jensen gives $\log\Phi^*(P)\succeq\Phi^*(\log P)$, whence
$D(\rho\Vert Y)\le H(P)-H(Z)$ and coefficient two by Pinsker.
Identity regularization and lower semicontinuity give the supported limit.
This is also a rank-one instance of VIII Theorem 651.1.

**Proposition 1147.2 (A faithful physical mixed-orbit entropy obstruction).**
Inside the $d=3$, $\dim E=2$ orbit above there are faithful states with

$$
\frac{349}{100000}<D(\rho\Vert Y)-\Delta<\frac{351}{100000}. \tag{1147.3}
$$

**Proof.** Put $Z=(TT^{\mathsf t}+2I_3)/68$ and use

$$
T=\begin{pmatrix}-2&-1&3\\-3&-4&1\\-3&-3&2\end{pmatrix},\quad
\sqrt\omega=\operatorname{diag}(8/17,15/17),\quad U_0=I_2,
\quad U_1=\frac1{29}\begin{pmatrix}20&21\\-21&20\end{pmatrix},\quad
U_2=\frac1{13}\begin{pmatrix}5&12\\12&-5\end{pmatrix}.
$$

The matrices $U_i$ are exactly orthogonal. $Z,\omega$ are positive
densities, and any positive $q$ gives a faithful physical reference.
Choosing $q=(4,7,6)/17=\operatorname{diag}Z$ also makes the source and
reference environment marginals identical, without changing $Y$ or $\Delta$.
In the $W^*$ frame set $R=Z\otimes\omega$ and
$\widetilde Y_{ij}=P_{ij}\sqrt\omega U_i^*U_j\sqrt\omega$.
Cancellation of $\operatorname{Tr}Z\log Z$ gives exactly

$$
D(\rho\Vert Y)-\Delta
=\operatorname{Tr}P\log P+\operatorname{Tr}\omega\log\omega
-\operatorname{Tr}R\log\widetilde Y.
$$

The supplied [exact rational certificate](../../../replay/petz-dimension/orbit/exact_gap.py)
constructs these matrices without floating point. Exact positive
Schur pivots certify trace one and positivity, and certify $X>I/32$
for $X=P,\omega,\widetilde Y$. Hence $0\preceq I-X\preceq31I/32$.
Truncating $\log X=-\sum_{k\ge1}(I-X)^k/k$ at $k=320$ leaves a tail
between $-32(31/32)^{321}I/321$ and zero. All three trace weights are
positive and trace one, so the same scalar bounds apply without
commutation. The exact fractions in the certificate satisfy (1147.3).
The existing independent review reconstructs the original-frame
$\rho,M,B,P,Y$ exactly and certifies the gap by 192-bit outward
spectral-projector balls, enclosing it strictly between
$0.003500049205971701523442636858948443577879007804$ and
$0.003500049205971701523442636858948443577879007805$. $\square$

VIII Proposition 653.1 already obstructs the entropy shortcut for
general controlled references. Here the obstruction is inside the
common-spectrum mixed controlled-unitary orbit. It does not refute
the orbit trace-norm coefficient two, which remains open at $d\ge3$.
The $d=2$ orbit result retains XVIII Theorem 1077.3 credit.

## 1148. Sparse retained coherence and a conditional mutual information budget

**Theorem 1148.1 (Weighted sparse-graph transfer).**
For an arbitrary joint density $\rho$, let $p_i=\operatorname{Tr}\rho_{ii}$
and $\sigma_i=\rho_{ii}/p_i$ at occupied vertices. Let $G$ have an edge
$e=\{i,j\}$ precisely when $\rho_{ij}\ne0$, and put $p_e=p_i+p_j$.
Set $Y_*=\operatorname{diag}(\sqrt{\sigma_i})(P\otimes I)
\operatorname{diag}(\sqrt{\sigma_i})$ and
$g=H(P)+\sum_i p_iH(\sigma_i)-H(\rho)$. For positive incident weights
$t_e$ satisfying $\sum_{e\ni i}t_e\le1$, put
$K=2\inf_t\sum_e p_e/t_e$. For an empty graph set $K=0$.
Then

$$
\|\rho-Y_*\|_1^2\le Kg.
$$

For any fixed controlled reference with conditionals $\tau_i$ and
finite $d_0=\sum_i p_iD(\sigma_i\Vert\tau_i)$, its actual return $Y$
and true loss $\Delta=g+d_0$ satisfy

$$
\|\rho-Y\|_1\le\sqrt{Kg}+2\sqrt{1-e^{-d_0}},\qquad
\|\rho-Y\|_1^2\le(K+4)\Delta. \tag{1148.1}
$$

At positive maximum degree $k$, $K\le2k\sum_ip_i\deg(i)\le2k^2$.
A matching has $K\le2$, so coefficient six is uniform even as $d$ grows.
No commutation of $\rho,M$ or of the conditionals is assumed here.

**Proof.** Zero populations have no incident edges by block positivity.
For each occupied pair, normalize its retained projection by $p_e$.
Its actual pair marginal and conditional matrices are the restrictions
of $P$ and $\sigma_i$. Write $g_e,e_e$ for its matched entropy gap and
full trace-norm error. The exact finite matched result, XXI Lemma 1145.3
at the stated pin, gives $e_e^2\le2g_e$, including unequal populations,
complex coherences and singular blocks. The full residual's diagonal
vanishes. Each edge-supported residual is $p_e$ times the normalized
pair residual, so $\|\rho-Y_*\|_1\le\sum_ep_ee_e$.

Coherently copy the retained basis by $|i\rangle_R\mapsto|i\rangle_C|i\rangle_R$.
For the resulting $CRE$ state, the four marginal entropies give

$$
I(C:E\mid R)=H(P)+\sum_ip_iH(\sigma_i)-H(\rho)=g.
$$

On $C$, apply the instrument with pair Kraus operators
$\sqrt{t_e}\Pi_e$ and singleton Kraus operators
$\sqrt{1-\sum_{e\ni i}t_e}\,|i\rangle\langle i|$.
Keep the post-instrument register $C'$ and classical flag $F$.
Data processing on $C$ and the CMI chain rule imply
$g\ge I(C'F:E\mid R)\ge I(C':E\mid RF)$.
The pair branch has probability $t_ep_e$ and is the copied normalized
pair state; a singleton has zero CMI. Therefore
$\sum_et_ep_eg_e\le g$. Weighted Cauchy now gives

$$
(\sum_ep_ee_e)^2\le2(\sum_ep_e\sqrt{g_e})^2
\le2(\sum_ep_e/t_e)(\sum_et_ep_eg_e)\le2g\sum_ep_e/t_e.
$$

Choose $t_e=1/k$ for the degree estimate and $t_e=1$ for a matching.
The empty graph recovers exactly. Finally the two amplitudes
$\operatorname{diag}(\sqrt{\sigma_i})\sqrt{P\otimes I}$ and
$\operatorname{diag}(\sqrt{\tau_i})\sqrt{P\otimes I}$ have row states
$Y_*,Y$ and overlap $\sum_ip_i\operatorname{Tr}\sqrt{\sigma_i}\sqrt{\tau_i}$.
Spectral-weight Jensen in each block, then scalar Jensen across $i$,
bounds this overlap below by $e^{-d_0/2}$. Pure-state contraction gives
$\|Y_*-Y\|_1\le2\sqrt{1-e^{-d_0}}$ also on compatible singular supports.
Entropy expansion gives the exact $\Delta=g+d_0$. The triangle inequality,
$1-e^{-d_0}\le d_0$ and scalar Cauchy prove (1148.1). $\square$

III Theorem 229.1 already uses mass-weighted pair projections and
matching decompositions for product-basis references. The quantum
conditional CMI instrument above supplies the stated incident-weight
budget. Its local input is the stronger XXI Lemma 1145.3, rather than
an orbit-only qubit theorem.

## 1149. Sharp balanced Hessians and the cubic finite-reduction obstruction

**Theorem 1149.1 (Balanced matched Hessian coefficient two).**
Let $R_0=\operatorname{diag}_i A_i$ be faithful with
$\operatorname{Tr}A_i=1/d$, $d\ge2$. For a Hermitian retained-off-diagonal
$C$, put $R(t)=R_0+tC$ and match the controlled reference conditionals
to $\sigma_i=dA_i$. Define

$$
\mathcal M_{ij}=\operatorname{LM}(L_{A_i},R_{A_j}),\quad \ell=1/d,\quad
S_{ij}=\sqrt{\sigma_i}\sqrt{\sigma_j},\quad
X_{ij}=C_{ij}-(\operatorname{Tr}C_{ij})S_{ij},\quad X_{ii}=0.
$$

For the actual ordinary return, $R(t)-Y(t)=tX$, and its true loss has
expansion $\Delta(t)=t^2Q(C)+O(t^3)$, where

$$
Q(C)=\sum_{i<j}\bigl[\langle C_{ij},\mathcal M_{ij}^{-1}C_{ij}\rangle
-|\operatorname{Tr}C_{ij}|^2/\ell\bigr],\qquad
\|X\|_1^2\le2Q(C). \tag{1149.1}
$$

The coefficient is sharp at every fixed $d\ge2$, independently of the
environmental dimension and mutual commutators of its conditionals.

**Proof.** The BKM second derivative of $\operatorname{Tr}R\log R$ at
the block-diagonal base, minus that of its actual marginal $I_d/d$,
gives $Q(C)$. The factor $1/2$ in Taylor cancels the two ordered
off-diagonal blocks. First derivatives vanish. The return is affine
in $P(t)$ with fixed diagonal blocks, giving the exact residual $tX$.
Use Hilbert–Schmidt inner products conjugate-linear in the first entry.
For one pair abbreviate $\mathcal M=\mathcal M_{ij}$ and put

$$
\mathcal J=(L_{A_i}+R_{A_j})/2,\quad
\mathcal G(Z)=\sqrt{A_i}Z\sqrt{A_j},\quad
\mathcal B=\mathcal J-\mathcal M,\quad \mathcal H=\mathcal M-\mathcal G.
$$

These operators diagonalize together. For positive scalars $x,y$,
$\sqrt{xy}\le\operatorname{LM}(x,y)\le((x+y)/2+\sqrt{xy})/2$.
The upper inequality, writing $x/y=e^{2u}$, is
$2\sinh u/u\le\cosh u+1$, equivalent to $2\tanh(u/2)\le u$
for $u\ge0$; evenness covers $u<0$. The lower inequality follows
from $\sinh u/u\ge1$. Consequently $0\preceq\mathcal H\preceq\mathcal B$
and $\mathcal H^2\preceq\mathcal B^2$.

For an arbitrary matrix witness $U$, not necessarily unitary, set
$\alpha=\langle U,S_{ij}\rangle$, $b=U-\bar\alpha I$,
$s=\langle I,\mathcal MI\rangle$, $z=\langle I,\mathcal MU\rangle$,
$\nu=\langle U,\mathcal MU\rangle$, and $j=\langle U,\mathcal JU\rangle$.
Here $\langle I,\mathcal JI\rangle=\ell$ and $\mathcal GI=\ell S_{ij}$.
Cauchy in the common eigenbasis yields
$|z-\ell\bar\alpha|^2\le(\ell-s)(j-\nu)$.
For $K=\mathcal M^{-1}-|I\rangle\langle I|/\ell\succeq0$ and $s<\ell$,
the rank-one inverse formula therefore gives

$$
\langle b,K^{-1}b\rangle
=\nu-\ell|\alpha|^2+\frac{|z-\ell\bar\alpha|^2}{\ell-s}
\le j-\ell|\alpha|^2\le j. \tag{1149.2}
$$

If $s=\ell$, then $\mathcal BI=\mathcal HI=0$,
$\mathcal MI=\ell S_{ij}$ and $\langle I,\mathcal Mb\rangle=0$.
Thus $K\mathcal Mb=b$ and positive quadratic Cauchy gives the same bound,
with $\langle b,\mathcal Mb\rangle=\nu-\ell|\alpha|^2\le j$.
In either case
$|\langle U,X_{ij}\rangle|^2\le
\langle C_{ij},KC_{ij}\rangle\langle U,\mathcal JU\rangle$.

Now take one global Hermitian unitary $U$ with
$\operatorname{Tr}UX=\|X\|_1$, extending the sign by $+1$ on the kernel.
Pair summation and Cauchy give
$\|X\|_1^2\le4Q(C)\sum_{i<j}\langle U_{ij},\mathcal J_{ij}U_{ij}\rangle$.
The last sum is

$$
\frac12\sum_i\operatorname{Tr}A_i\sum_{j\ne i}U_{ij}U_{ij}^*
\le\frac12\sum_i\operatorname{Tr}A_i=\frac12,
$$

because $U_{ji}=U_{ij}^*$ and the global unitary has normalized block
rows. This proves (1149.1). For sharpness at every $d$, let $E$ have
dimension two, take the product base $I_{2d}/(2d)$ and, in environment-first
order, take $C=\left(\begin{smallmatrix}0&S\\S^*&0\end{smallmatrix}\right)$
with $S$ a cyclic permutation on the $d$ retained labels. It has zero
retained diagonal blocks and zero retained marginal, and $C^2=I_{2d}$.
The return stays the base, the squared error is $4d^2t^2$, and
$Q(C)=2d^2$, including odd $d$. $\square$

**Proposition 1149.2 (An explicit cubic obstruction).**
The finite lower bound $\Delta(t)\ge t^2Q(C)$ does not follow from this
Hessian, even with commuting conditionals and balanced populations.
It fails for every $0<t\le1/100$ in the following faithful $3\times2$ family.

**Proof.** In a classical environment with masses $1/3,2/3$, let the
retained conditional states be $Z_1=I_3/3+tH$ and
$Z_2=I_3/3-(t/2)H$, where $H=J_3-I_3$ has eigenvalues $2,-1,-1$.
The joint state's retained marginal is $I_3/3$, and its three diagonal
conditional environment laws are all $\omega=\operatorname{diag}(1/3,2/3)$.
The matched return is $I_3/3\otimes\omega$. All states are faithful
for $0<t<1/3$. The true matched loss is

$$
\Delta(t)=\tfrac13D(Z_1\Vert I_3/3)+\tfrac23D(Z_2\Vert I_3/3)
=\tfrac92t^2-\tfrac94t^3+O(t^4).
$$

Indeed $\operatorname{Tr}H^2=\operatorname{Tr}H^3=6$.
For $0<t\le1/100$, all eigenvalues lie in $[1/6,1/2]$.
For $f(x)=x\log x$, $|f^{(4)}(x)|=2/x^3\le432$ there.
Since $\operatorname{Tr}H^4=18$, the weighted fourth-order remainder is
at most $18\cdot18(1/3+(2/3)/16)t^4=(243/2)t^4<(9/4)t^3$.
Thus $\Delta(t)<(9/2)t^2=t^2Q(C)$ on the whole displayed interval.
Here coefficient two for the finite trace error still follows from
Pinsker for the displayed product reference. The counterexample targets
the finite quadratic intermediate estimate, not that trace inequality. $\square$

## 1150. Sources, verification, and remaining scope

The author inputs are preserved verbatim in the [portable source bundle](../../../replay/petz-dimension/provenance.json):
[orbit proof](../../../replay/petz-dimension/orbit/proof.txt),
[exact orbit certificate](../../../replay/petz-dimension/orbit/exact_gap.py),
and [balanced Hessian proof](../../../replay/petz-dimension/hessian/proof.txt).
The existing [independent orbit review](../../../replay/petz-dimension/audit/orbit-review-evidence.txt)
and its recovered original-frame executable/output are reused rather
than commissioning a duplicate entropy audit. Its older-pin graph
dependency is supplied here by XXI Lemma 1145.3 at PR #1183.
The [publication audit](../../../replay/petz-dimension/audit/independent-audit.txt)
checks that dependency, the arbitrary-witness quadratic dual and global
block row sum. The [exact Hessian supplement](../../../replay/petz-dimension/audit/hessian_check.py)
checks the cubic coefficients, explicit remainder and cyclic witnesses.

Provenance: the root research author supplied the orbit, graph and
balanced Hessian proofs and rational entropy witness; a separate Codex
reviewer supplied the original-frame exact/ball orbit evidence; the
publication owner independently derived the balanced dual and checked
the pinned matched-qubit dependency. The earlier GPT Pro orbit answer
did not establish coefficient two or the later entropy obstruction and
is not evidence for either. This publication is `repo-derived` with the
antecedents cited above; no external novelty determination is claimed.
The native writing/intake skills are used for publication only.

The mixed-orbit trace coefficient two at $d\ge3$ remains open. A balanced
Hessian estimate does not by itself yield a finite nonlinear $C(d)$.
The graph theorem supplies a finite controlled-reference bound at fixed
degree (in particular at fixed $d$), not a bound for arbitrary joint
references. Unrestricted ordinary-Petz $C(d)$ and this request's Lean
formalization are not settled by these prose results.

## 追加锚（本行以下为增补区）

## 1151. Exact spectral-profile control for every product source

This append uses the fixed Theory audit revision
`334b046c5e1e16858903e8624921d4f1c949d094`. All Hilbert spaces are
finite dimensional, all densities have trace one, logarithms are natural,
and trace norms are unhalved. Root fidelity means
$F(A,B)=\|\sqrt A\sqrt B\|_1$. The source is a product; the joint
reference may have arbitrary coherence and different environmental
marginal. No perturbation radius or positive spectral floor is imposed.

The spectral-count bound below already appears in XIII Theorem 949.1;
the exact pole identity is XIII Lemma 951.1, reused in XIV Lemma 952.2
and XV (976.7). We give a direct compression proof and the exact
fixed-spectrum coefficient for this comparison. The same spectral
function occurs for the different Schur bridge in XVII Theorem 1029.1.
These antecedents retain credit; neither the identity nor the count-only
product-source theorem is claimed as first proved here.

For distinct positive nodes $q_1,\ldots,q_r$ define
$$
C(q,t)=\int_0^\infty\frac{ds}{(q+s)(t+s)},\quad
G_{ij}=\sqrt{q_iq_j}\,C(q_i,q_j)
=\frac{\theta_{ij}}{\sinh\theta_{ij}},\quad
\theta_{ij}=\tfrac12\log(q_i/q_j),\quad
c(Q)=\mathbf1^TG^{-1}\mathbf1. \tag{1151.1}
$$
The diagonal value of $G$ is one. Repeated eigenvalues are combined,
so $r$ counts distinct positive eigenvalues, not their multiplicities.
Inverses on a retained support always mean supported inverses.

**Lemma 1151.1 (Exact profile and a square-root Gram proof).**
For every $x>0$ put
$$
(B_x)_{ij}=\int_0^\infty\frac{ds}{(x+s)(q_i+s)(q_j+s)},\qquad
\ell_i(x)=\frac1{\sqrt{q_i}(\sqrt x+\sqrt{q_i})}.
$$
Then $G$ is positive definite, $1\le c(Q)\le r$, and
$\ell(x)\ell(x)^T\preceq c(Q)B_x$. The least constant valid for
all $x>0$ at these fixed nodes is exactly $c(Q)$.
For two distinct nodes, with
$k=\sqrt{q_1q_2}\log(q_2/q_1)/(q_2-q_1)$, it is $2/(1+k)$.
At a single node it is one. The supremum over spectra of $r$
distinct nodes is $r$.

Proof. The normalized Cauchy functions
$\sqrt{q_i}/(s+q_i)$ are linearly independent in $L^2(ds)$: a
vanishing linear combination is a rational function with distinct
poles and zero residues. Their Gram is $G$, proving strict positivity.
Scale $s=xu$, write $a_i=\sqrt{q_i/x}$, and use the exact identity
$$
(1+a)(1+b)B_1(a^2,b^2)=C(a^2,b^2)+2B_1(a,b). \tag{1151.2}
$$
Here is an independent distinct-pole verification of XIII (951.1).
Subtract $C$ from the left side. Its integrand is
$(a+b+ab-u)/[(1+u)(a^2+u)(b^2+u)]$.
For distinct $1,a,b$, its residues at $-1,-a^2,-b^2$ are
$$
\frac1{(a-1)(b-1)},\quad
\frac1{(1-a)(b-a)},\quad
\frac1{(1-b)(a-b)}. \tag{1151.3}
$$
The residues of $[(1+u)(a+u)(b+u)]^{-1}$ at $-1,-a,-b$
are the same, and sum to zero. The convergent integral of either
partial-fraction sum is minus the sum of each residue times the
logarithm of its positive pole magnitude. Squaring those magnitudes
doubles their logarithms, proving (1151.2). Local domination of the
integrands gives continuity at every positive coincidence, including
$a=b$, $a=1$ and $b=1$.

The matrix $[B_1(a_i,a_j)]$ is a Gram in $L^2(du/(1+u))$.
Thus with $D=\operatorname{diag}(1+a_i)$,
$D[B_1(a_i^2,a_j^2)]D\succeq[C(a_i^2,a_j^2)]$.
The normalized vector $D\ell$ at $x=1$ has entries $1/a_i$.
Congruence by $\operatorname{diag}(a_i)$ gives precisely $G$.
The rank-one criterion $G\succeq\mathbf1\mathbf1^T/c(Q)$
then proves the asserted bound, after scaling back by $x^{-2}$.
This works for complex test vectors as well as real ones.

For completeness, the bound $c(Q)\le r$ has a short alternative
proof that uses only classical Euler products and Gaussian Grams.
The entrywise square-root kernel is positive definite, since
$$
\left(\frac{t}{\sinh t}\right)^{1/2}
=\prod_{n=1}^\infty\left(1+\frac{t^2}{\pi^2n^2}\right)^{-1/2}.
$$
Indeed each factor is the gamma average
$\pi^{-1/2}\int_0^\infty u^{-1/2}e^{-u}
 e^{-ut^2/(\pi n)^2}\,du$ of positive definite Gaussian kernels
of a real difference. Finite Schur products and their pointwise
limits preserve positivity. Realize this square-root matrix as
$[\langle u_i,u_j\rangle]$ for unit vectors in a space of dimension
$d\le r$. Then $G$ is the Hilbert–Schmidt Gram of
$P_i=u_i u_i^*$. For arbitrary complex $z_i$,
$$
\left|\sum_i z_i\right|^2
=\left|\left\langle I_d,\sum_i z_iP_i\right\rangle_{\rm HS}\right|^2
\le d\left\|\sum_i z_iP_i\right\|_{\rm HS}^2
\le r z^*Gz.
$$
Repeated nodes have identical Gram vectors and are combined first.
This proves $G\succeq\mathbf1\mathbf1^T/r$. Testing a coordinate
vector in $G\succeq\mathbf1\mathbf1^T/c(Q)$ gives $c(Q)\ge1$.

As $x\to\infty$, dominated convergence gives
$xB_x\to[C(q_i,q_j)]$, because $x/(x+s)\le1$, and
$\sqrt x\,\ell_i(x)\to1/\sqrt{q_i}$. Any constant valid for all
$x$ must therefore dominate $\mathbf1^TG^{-1}\mathbf1$ by the
same rank-one criterion. For two nodes $G$ has diagonal one and
off-diagonal $k$, yielding $c=2/(1+k)$ by its sum and difference
eigenvectors. At coincidence combine the nodes, obtaining $c=1$.
For $q_i$ proportional to $e^{2Li}$, all off-diagonal entries tend
to zero as $L\to\infty$, so $c(Q)\to r$. This last sharpness is
for pointwise kernels, not a physical trace-score lower bound. $\square$

**Theorem 1151.2 (Ordinary product-source recovery at the exact profile).**
Let $\rho=p\otimes\tau$ and let $\sigma$ be any joint density on
$R\otimes E$ with $D(\rho\Vert\sigma)<\infty$. Put
$$
Q=\operatorname{Tr}_E\sigma,\quad
\Delta=D(\rho\Vert\sigma)-D(p\Vert Q),\quad
Y=\mathcal R_\sigma(p),\quad
\mathcal R_\sigma(X)=\sqrt\sigma
 ((Q^{-1/2}XQ^{-1/2})\otimes I_E)\sqrt\sigma.
$$
On $\operatorname{supp}Q$ the map is CPTP. With $c=c(Q)$ from
(1151.1), $\gamma=\max(0,1-c\Delta/2)$, and $r$ the number of
distinct positive eigenvalues of $Q$, one has
$$
F(\rho,Y)\ge\gamma,\qquad
\|\rho-Y\|_1^2\le4(1-\gamma^2)\le4c\Delta\le4r\Delta.
\tag{1151.4}
$$
In particular for a faithful retained qubit
$$
\|\rho-Y\|_1^2\le\frac8{1+k}\Delta,\qquad
F(\rho,Y)\ge\max(0,1-\Delta/(1+k)). \tag{1151.5}
$$
The formula uses $k=1$ at equal eigenvalues. It gives coefficient
six throughout $k\ge1/3$, for every product source and every joint
reference, with no environmental-marginal or perturbation condition.
The uniform coefficient eight persists along arbitrary supported
spectral collapse; the rank-one supported endpoint has coefficient four.

Proof. First suppose $\sigma,\tau$ faithful and restrict $R$ to
$\operatorname{supp}Q$. Vectorize environmental matrices in $E\otimes F$
using one fixed orthonormal basis, and define
$$
M=\sigma\otimes(\tau^T)^{-1},\qquad
V\psi=\psi\otimes|\sqrt\tau\rangle,\qquad
W=\sqrt M\,VQ^{-1/2},\qquad K=\log Q-V^*\log M V.
$$
Since $\operatorname{Tr}\tau=1$, $V$ is an isometry. Evaluating the
inverse ancillary density against $|\sqrt\tau\rangle$ gives
$V^*MV=\operatorname{Tr}_E\sigma=Q$. Also
$$
V^*\log M V
=\operatorname{Tr}_E[(I\otimes\tau)\log\sigma]
 -\operatorname{Tr}(\tau\log\tau)I,\qquad
\Delta=\operatorname{Tr}(pK). \tag{1151.6}
$$
The latter is exactly the product logarithm cancellation. The displayed
partial trace is Hermitian; it equals the sandwich by $\sqrt\tau$
under the environmental partial trace.

Now $W^*W=I$. In an eigenbasis of $\tau$ the inverse square root
cancels the ancillary $\sqrt\tau$, giving
$$
W\psi=(\sqrt\sigma\otimes I_F)
 (Q^{-1/2}\psi\otimes|I_E\rangle).
$$
Consequently $\operatorname{Tr}_F(VpV^*)=\rho$ and
$\operatorname{Tr}_F(WpW^*)=Y$ for the actual ordinary Petz return.
The Kraus trace identity is
$\sum_e L_e^*L_e=Q^{-1/2}(\operatorname{Tr}_E\sigma)Q^{-1/2}=I$,
where $L_e=\sqrt\sigma(Q^{-1/2}\otimes|e\rangle)$.
No marginal of $Y$ is prescribed or replaced.

Let $H=(V-W)^*(V-W)$ and take a common purification of $p$.
The resulting unit purifications have overlap
$z=\operatorname{Tr}(pV^*W)$ and
$\operatorname{Re}z=1-\operatorname{Tr}(pH)/2$.
The overlap need not be real. Root fidelity dominates $|z|$, hence
its real part; pure-state trace distance followed by partial trace gives
$$
F(\rho,Y)\ge\max(0,1-\operatorname{Tr}(pH)/2),\qquad
\|\rho-Y\|_1^2\le4\operatorname{Tr}(pH). \tag{1151.7}
$$

To compare $H,K$, use the positive spectral matrix measure
$A(dx)=V^*1_M(dx)V$. Its exact moments are $\int A=I$ and
$\int xA=Q$. In a full $Q$ eigenbasis, including multiplicities,
these moments give
$$
H_{ij}=\int A_{ij}(dx)h_i(x)h_j(x),\qquad
h_i(x)=1-\sqrt{x/q_i}=-(x-q_i)\ell_i(x). \tag{1151.8}
$$
Let $L_{ij}(x)$ be the linear interpolant of $\log x$ at $q_i,q_j$,
or its tangent when $q_i=q_j$. The moments give
$K_{ij}=\int A_{ij}(dx)[L_{ij}(x)-\log x]$ exactly.
The resolvent interpolation remainder, with its sign explicit, is
$$
\frac1{x+s}-\left[\frac{q_j-x}{q_j-q_i}\frac1{q_i+s}
 +\frac{x-q_i}{q_j-q_i}\frac1{q_j+s}\right]
=\frac{(x-q_i)(x-q_j)}{(x+s)(q_i+s)(q_j+s)}.
$$
Integrating the logarithm representation therefore gives
$$
K_{ij}=\int A_{ij}(dx)(x-q_i)(x-q_j)(B_x)_{ij}. \tag{1151.9}
$$
The tangent follows continuously. Lemma 1151.1 extends to repeated
nodes by combining equal-node coordinates. At each $x$, Schur multiply
$cB_x-\ell\ell^T\succeq0$ by the positive matrix
$\operatorname{diag}(x-q_i)A(dx)\operatorname{diag}(x-q_i)$.
Summation over the finite spectrum of $M$ proves $H\preceq cK$.
No division by $x-q_i$ is used; physical spectral coincidences are
included. Trace against any $p\succeq0$ and apply (1151.7).
The stronger nonlinear bound in (1151.4) follows from root fidelity
and Fuchs–van de Graaf. The scalar inequality
$1-\max(0,1-t/2)^2\le t$ for $t\ge0$ gives its linear form.

Here are the supported limits. Positivity and the partial trace imply
$\operatorname{supp}\sigma\subseteq\operatorname{supp}Q\otimes E$.
Finite $D(\rho\Vert\sigma)$ puts $\rho$ there and makes
$D(p\Vert Q)$ finite. Restrict to that retained support. For faithful
$\sigma$ and singular $\tau$, replace $\tau$ by faithful densities;
finite-dimensional entropy continuity and the fixed bounded
$\log\sigma$ give convergence of the true loss. The recovered state
is independent of $\tau$, so all state bounds pass to the limit.
For singular $\sigma$, after this step use
$\sigma_\varepsilon=(1-\varepsilon)\sigma+
\varepsilon I/(\dim R\dim E)$ on the restricted joint space.
Its marginal is $Q_\varepsilon=(1-\varepsilon)Q+
\varepsilon I/\dim R$, preserving all positive multiplicities and
all distinct-node groups. In a $\sigma$ eigenbasis the finite-source
support condition removes zero-eigenvalue contributions, so
$D(\rho\Vert\sigma_\varepsilon)\to D(\rho\Vert\sigma)$.
On this retained support $Q_\varepsilon^{-1/2}\to Q^{-1/2}$;
square roots and the ordinary return converge. Distinct nodes stay
distinct, and strict positivity of their $G$ gives
$c(Q_\varepsilon)\to c(Q)$. Thus every bound survives.
An ambient CPTP completion is obtained by projecting onto
$\operatorname{supp}Q$ and sending the complementary trace to one fixed
density. It agrees with the displayed map on every source here.
All constants are pointwise independent of spectral floors, so the
uniform qubit bound also holds along sequences collapsing on either
side. $\square$

**Proposition 1151.3 (Sharp abstract compression coefficient).**
The constant $c(Q)$ is also the least uniform constant in
$H\preceq cK$ for all positive finite-dimensional compressions
$V^*MV=Q$ at this fixed positive $Q$. This does not assert sharpness
of the physical trace coefficient $4c(Q)$.

Proof. The upper bound was proved above without using the tensor form
of $M,V$. Choose one vector per distinct eigenvalue and let
$V=(e_1,\ldots,e_r)$ in dimension $r+1$. With fixed $x>0$ set
$$
M_\varepsilon=\operatorname{diag}(q_1,\ldots,q_r,x)
 +\varepsilon\sum_{i=1}^r(|i\rangle\langle r+1|
 +|r+1\rangle\langle i|).
$$
The Schur complement gives positivity whenever
$\varepsilon^2\sum_i q_i^{-1}<x$, and the compression is exactly $Q$.
The resolvent expansion under the convergent logarithm integral gives
$K_\varepsilon/\varepsilon^2\to B_x$ in norm.
For the positive square root its derivative solves the Sylvester
 equation; the $(r+1,i)$ entry is
$1/(\sqrt x+\sqrt{q_i})$ and the compressed derivative is zero.
Thus $H_\varepsilon/\varepsilon^2\to\ell(x)\ell(x)^T$.
Every uniform compression constant must bound
$\ell(x)^TB_x^{-1}\ell(x)$ for every $x$. Lemma 1151.1's
$x\to\infty$ limit gives $c(Q)$. Multiplicity is restored by
adding untouched coordinates. In the two-node case, sufficiently
separated nodes have $2/(1+k)>3/2$; hence a uniform $3/2$
comparison fails in this abstract class. The tensor form of the physical
experiment and its final partial trace impose extra constraints, so
this witness supplies no physical trace-score lower bound. $\square$

**Corollary 1151.4 (One actual receiver and bounded collective risk).**
Fix $\sigma,\tau$ and any finite labelled family
$\rho_j=p_j\otimes\tau$ with finite supported losses
$\Delta_j\le\delta$. For every integer $n\ge1$, the actual partial
trace simulates the retained experiment exactly, while the single
ordinary receiver $\mathcal R_\sigma^{\otimes n}$ satisfies
$$
\frac12\|\rho_j^{\otimes n}-\mathcal R_\sigma(p_j)^{\otimes n}\|_1
\le\sqrt{1-\max(0,1-c(Q)\delta/2)^{2n}}. \tag{1151.10}
$$
For every prior and every loss in $[0,1]$, including collective
measurements, the optimal retained risk minus the optimal joint risk
lies between zero and the right side of (1151.10). It tends to zero
whenever $n\delta\to0$ with bounded $c(Q)$. For nonidentical product
experiments the product of their nonnegative fidelity lower bounds
replaces the $n$th power.

Proof. Use the common completed channel just constructed; it depends
only on $\sigma$ and not on the label. Root fidelity is multiplicative
on tensor products, and Fuchs–van de Graaf gives (1151.10) for the
actual returned states. Pull a joint decision POVM back through this
same channel on every label. Each label's loss operator is an effect,
so its expectation changes by at most half the full trace distance.
Forward simulation gives the opposite risk inequality. Finally
$1-(1-u)^{2n}\le2nu$ for $u\in[0,1]$ proves the stated limit.
The same argument gives the heterogeneous product formula. $\square$

### 1151.1. Antecedents, exact replay and attribution

The complete supplied root [proof](../../../replay/petz-spectrum-1151/proof.txt)
is preserved unchanged. Its phrase "real overlap" is corrected in
(1151.7) to "real part of the overlap"; the theorem is unchanged.
The independently written [exact replay](../../../replay/petz-spectrum-1151/exact_replay.py)
checks the two rational residue decompositions, zero sum of residues,
logarithm doubling, interpolation sign and tangent, scaling, two-node
rank-one algebra, a coherent physical compression and its actual return,
an exact nonreal-overlap witness, and the star square-root derivative.
Run `python3 -B exact_replay.py` with assertions enabled, Python 3 and
SymPy 1.14.0; its [output](../../../replay/petz-spectrum-1151/exact-output.json)
is deterministic. Infinite products, supported limits and universal
quantifiers are proved above, not inferred from numerical examples.

The prior-source comparison is fixed at the stated audit SHA.
I Theorem 40.1 and XXI Theorem 1144.1 concern a retained off-diagonal
reference slice; the latter removes an environmental-label restriction
but keeps a relative-radius hypothesis. XXII Theorem 1147.1 assumes
conditional-matrix commutation for a controlled reference. These are
useful stronger estimates in their own classes and do not alone cover
an arbitrary coherent joint reference at a product source.
XIII Corollary 948.6 and Theorem 949.1 already supply the unrestricted
spectral-count product-source bound and normalized tensor consequence.
XIII Lemma 951.1 is exactly (1151.2); XIV (952.8) and XV (976.8)
already give the two-node bare Gram coefficient $2/(1+k)$.
XV (976.22) even refines the physical estimate using environmental
columns under its additional hypotheses. XVII Theorem 1029.1 already
identifies the same inverse normalized-Cauchy Gram functional for a
Schur bridge. The present contribution is its application to arbitrary
positive compressions and arbitrary product-source Petz experiments,
with the exact uniform-in-$x$ optimality, the square-root-Gram count
proof and explicit supported endpoints. It is `repo-derived`; no
external-priority claim is made for the identity, the count bound, the
two-node coefficient, Euler's product, or Gaussian/gamma positivity.

For literature scope, the publication auditor read
Carlen–Vershynina, [*Recovery and the Data Processing Inequality for
quasi-entropies*, (1.6)](https://arxiv.org/html/1710.08080v3), which
has a quartic error and a modular-operator-dependent constant, and
Wilde, [*Recoverability in quantum information theory*, Theorem 4,
(3.18)–(3.20)](https://arxiv.org/html/1505.04661v5), which optimizes
over rotated Petz maps. These are distinct statements, and this bounded
comparison is not an exhaustive literature-priority certification.
Petz's quasi-entropy/Jensen framework, finite spectral calculus,
Schur products, Cauchy–Schwarz, purification and Fuchs–van de Graaf
are standard antecedents rather than newly claimed ingredients.

Authorship: the root research author supplied the product compression,
distinct-pole residue proof, square-root-Gram argument, profile formula
and abstract witness. This independent publication auditor checked those
arguments, corrected the overlap wording, expanded the supported and
operational proofs, supplied the exact replay, and established the
older-source attributions above. The supplied [oracle answer](../../../replay/petz-spectrum-1151/oracle-answer.txt)
only reduced the two-node problem and left the distinct-pole inequality
unproved. Its displayed functional line drops the measure weight and is
not used; no oracle proof or fresh oracle review is claimed. The
[provenance bundle](../../../replay/petz-spectrum-1151/provenance.json)
records exact artifact hashes. General correlated sources, unrestricted
$C(2)=6$, and physical sharpness of $4c(Q)$ remain unproved here.
This is a proof-bearing ordinary Theory publication, with native intake;
no Lean/kernel verification or frozen coverage is asserted.

## 追加锚（本行以下为增补区）

## 1152. Sharp bounded-spectrum canonical comparison

This append continues §1151, published in Theory #1189 at
`edd91da3b688a63e3819650aac49b68ff1b4402b`, and uses the
fixed antecedent audit revision `334b046c5e1e16858903e8624921d4f1c949d094`.
All spaces are finite dimensional, logarithms natural, trace norms full,
and fidelity is root fidelity. The channel is the actual environmental
partial trace, the source is $\rho=p\otimes\tau$, the reference is
$\sigma$, and $Q=\operatorname{Tr}_E\sigma$,
$\Delta=D(\rho\Vert\sigma)-D(p\Vert Q)<\infty$,
$Y=\mathcal R_\sigma(p)$. The return and loss are those of §1151.2.
The hypotheses below concern the actual compressed spectral measure,
not merely the spectrum of the retained marginal. No earlier source
bytes or claims are changed by this addition.

At the fixed audit pin, XV Theorem 980.1 already proves the actual
trace bound $e^2\le6\Delta$ for EVERY retained-qubit product source,
and XV Corollary 980.3 proves its sharp supremum six. XV Corollary
979.2 already includes $\Delta\ge1/2$. Accordingly the new bounded
kernel result below is a sharp statement about the canonical
amplitude comparison, with its separate fidelity consequence; the
six trace corollary is not a new global trace theorem. The larger
ceiling's trace coefficient $20/3$ is weaker than that prior six,
while its canonical amplitude/fidelity conclusion is a different
comparison. In particular the supplied amplitude manuscript's closing
phrase "unresolved product-source improvement" does not describe the
state of the fixed-pin repository. General correlated-source six is
a separate question.

**Lemma 1152.1 (The physical Schur and purification bridge).**
For faithful $\tau,\sigma$, define on $R\otimes E\otimes F$
$M=\sigma\otimes(\tau^T)^{-1}$,
$V\psi=\psi\otimes|\sqrt\tau\rangle$,
$W=\sqrt M VQ^{-1/2}$, $A(dx)=V^*1_M(dx)V$,
$H=(V-W)^*(V-W)$ and $K=\log Q-V^*\log M V$.
If $\ell(x)\ell(x)^T\preceq c B_x$ for every point in the support
of $A$, with $B_x,\ell$ as in Lemma 1151.1, then
$$
H\preceq cK,\quad \operatorname{Tr}(pK)=\Delta,\quad
F(\rho,Y)\ge\gamma=(1-c\Delta/2)_+,\quad
\|\rho-Y\|_1^2\le4(1-\gamma^2)\le4c\Delta. \tag{1152.1}
$$

Proof. Vectorization gives $V^*V=W^*W=I$, $V^*MV=Q$ and
$V^*\log M V=\operatorname{Tr}_E[(I\otimes\tau)\log\sigma]
-\operatorname{Tr}(\tau\log\tau)I$. Product-log cancellation gives
the loss identity. In a $\tau$ eigenbasis, cancellation of the ancillary
square root gives
$W\psi=(\sqrt\sigma\otimes I_F)(Q^{-1/2}\psi\otimes|I_E\rangle)$.
Thus $\operatorname{Tr}_F VpV^*=\rho$ and
$\operatorname{Tr}_F WpW^*=Y$, with the actual ordinary Petz formula.
The matrix measure is positive and has exact moments $\int A=I$,
$\int xA=Q$. In a full $Q$ eigenbasis these imply
$$
H_{ij}=\int (x-q_i)(x-q_j)\ell_i(x)\ell_j(x)A_{ij}(dx),\qquad
K_{ij}=\int (x-q_i)(x-q_j)(B_x)_{ij}A_{ij}(dx). \tag{1152.2}
$$
For the second identity interpolate $\log$ at $q_i,q_j$, using the
tangent at equality. The resolvent remainder is
$1/(x+s)-L_{ij}[1/(\cdot+s)](x)
=(x-q_i)(x-q_j)/[(x+s)(q_i+s)(q_j+s)]$;
integrating fixes the stated sign. Schur multiply the hypothesized
positive matrix by
$\operatorname{diag}(x-q_i)A(dx)\operatorname{diag}(x-q_i)$ and sum.
This proves $cK-H\succeq0$ without dividing by $x-q_i$.
Purify $p$ once and use $V,W$ on the same purification. Their overlap
$z=\operatorname{Tr}(pV^*W)$ satisfies
$\operatorname{Re}z=1-\operatorname{Tr}(pH)/2$. Fidelity dominates
$|z|$ and hence this real part; the overlap need not itself be real.
Fuchs–van de Graaf and $1-(1-u/2)_+^2\le u$ for $u\ge0$ give
(1152.1). In particular the fidelity bound comes directly from these
physical purifications. $\square$

**Lemma 1152.2 (Sharp pointwise bounded-spectrum comparison).**
For retained qubit eigenvalues $q_1,q_2>0$, $q_1+q_2=1$, and
$0<x\le1$, one has $\ell\ell^T\preceq(3/2)B_x$.
The uniform pointwise coefficient $3/2$ is sharp. More generally,
for each ceiling $L\ge1$ and $0<x\le L$,
$$
\ell\ell^T\preceq c_L B_x,\qquad
c_L=\frac{2+\nu}{1+\nu},\qquad \nu=1/L. \tag{1152.3}
$$
Sharpness is asserted for $L=1$, not for the larger-ceiling formula.

Proof. Order $a=\sqrt{q_1/x}\le b=\sqrt{q_2/x}$. Congruence by
$\operatorname{diag}(a(1+a),b(1+b))$ after scaling to $x=1$ turns
the claim into $R\succeq\alpha\mathbf1\mathbf1^T$, where
$$
R=G+2\operatorname{diag}(a,b)[B_1(a_i,a_j)]\operatorname{diag}(a,b),
\quad G=\begin{pmatrix}1&k\\k&1\end{pmatrix},\quad
k=\frac{2ab\log(b/a)}{b^2-a^2},\quad
\alpha=\frac{1+\nu}{2+\nu}. \tag{1152.4}
$$
Here $a_1=a,a_2=b$, $B_1(u,v)=\int_0^\infty
[(1+s)(u+s)(v+s)]^{-1}ds$, and $k=1$ at equality.
This is the exact square-root pole identity (1151.2), independently
verified there by its squared and unsquared residues (1151.3).
The added term is a positive Gram. Since $R$ is real symmetric,
real test vectors suffice; a complex quadratic form is the sum of its
real and imaginary quadratic forms. For $uv\le0$,
$(u,v)G(u,v)^T=(1-k)(u^2+v^2)+k(u+v)^2\ge(u+v)^2$.
On $uv\ge0$ use the entrywise bounds
$$
R_{11}\ge1,\quad R_{12}\ge k,\quad
R_{22}\ge1+\min(b^2,1), \tag{1152.5}
$$
since $b/(b+s)\ge\min(b,1)/(1+s)$ and
$2\int_0^\infty(1+s)^{-3}ds=1$.
If $k\ge2\alpha-1$, the two eigenvectors of $G$ already give
$G\succeq\alpha\mathbf1\mathbf1^T$. Otherwise, if $b^2\ge\nu$,
(1152.5) and weighted Cauchy–Schwarz give the claim on the same-sign
cone, because $\nu\le1$ and
$(u+v)^2\le(2+\nu)(u^2+(1+\nu)v^2)/(1+\nu)$.
In the remaining case set $\delta=\nu-b^2>0$.
Then $a^2+b^2=1/x\ge\nu$ and $a\le b<1$, so
$\delta\le a^2\le a/b\le k$. The last inequality follows from
$\log(1/t)\ge(1-t^2)/2$ at $t=a/b\le1$.
Subtract $\alpha\mathbf1\mathbf1^T$ from the same-sign lower matrix
$\left(\begin{smallmatrix}1&k\\k&1+\nu-\delta\end{smallmatrix}\right)$.
Its diagonals are nonnegative, and its determinant is
$$
2\alpha k-k^2-(1-\alpha)\delta
\ge k(3\alpha-1-k)\ge0, \tag{1152.6}
$$
where $k<2\alpha-1$ gives the last sign. This proves (1152.3),
including $\nu=1$, where $c_L=3/2$.
For sharpness set $x=1$, $q_1\downarrow0$, $q_2\uparrow1$.
Then $k\to0$ and $R\to\operatorname{diag}(1,2)$.
Indeed $a^2B_1(a,a)\to0$ by dominated convergence, using for $a\le1$
$(a/(a+s))^2/(1+s)\le(1+s)^{-3}$; the mixed term vanishes by Gram
Cauchy–Schwarz and the second added diagonal tends to one.
Thus $\mathbf1^TR^{-1}\mathbf1\to3/2$, the exact rank-one comparison
criterion. All positive coincident poles follow by continuity. $\square$

**Theorem 1152.3 (Physical bounded-spectrum sectors).**
Let the retained space be a qubit and $\tau$ faithful. If its actual
compressed spectral measure $A$ is supported in $[0,L]$, $L\ge1$,
then, for every retained density $p$ and every reference with finite
loss,
$$
\|\rho-Y\|_1^2\le4c_L\Delta,\qquad
F(\rho,Y)\ge(1-c_L\Delta/2)_+. \tag{1152.7}
$$
In particular $L=1$ gives $e^2\le6\Delta$ and
$F\ge(1-3\Delta/4)_+$, with no marginal eigenvalue floor.
A sufficient physical condition is
$[\sigma,I\otimes\tau]=0$ and $\sigma\preceq L I\otimes\tau$.
It includes classical matched flags with arbitrary coherent retained
conditional densities at $L=1$. In the commuting sector with the
reference's environmental marginal also exactly $\tau$, $L=2$ always
suffices, yielding $e^2\le(20/3)\Delta$.

Proof. For faithful data apply Lemmas 1152.1–1152.2. To verify the
sufficient condition, write $\tau=\sum_t tP_t$. The reference preserves
$R\otimes P_t E$. The vectorized $V$ pairs the environmental and
ancillary copies only within equal-$t$ blocks, and $M$ preserves these
blocks. On them its eigenvalues are those of $\sigma_t/t$, bounded
by $L$. Cross-block eigenvalues of $M$ have zero compressed measure.
This proves the hypothesis on the actual $A$, including degenerate
quantum environmental blocks. For classical flags,
$\sigma=\sum_j\tau_j\sigma_j\otimes|j\rangle\langle j|$ and
$\sigma_j\preceq I$, regardless of retained coherence.
If $\operatorname{Tr}_R\sigma=\tau$, the two retained diagonal blocks
of $\sigma$ are each bounded by $\tau$. Positive-block
Cauchy–Schwarz gives $\sigma\preceq2\,\operatorname{pinch}_R\sigma
\preceq2I\otimes\tau$. Commutation then supplies the asserted $L=2$
compression bound. No separability of $\sigma$ was used.

For singular $\sigma$ and faithful $\tau$, one can preserve the
compressed ceiling without presuming that a physical regularization
does so: use the abstract positive compression
$M_\eta=(1-\eta)M+\eta I/2$, with the same $V$ and
$Q_\eta=(1-\eta)Q+\eta I/2$. Its compressed measure has support in
$[0,L]$, and $\operatorname{Tr}Q_\eta=1$. The bridge proof through
$H_\eta\preceq c_LK_\eta$ only uses these compression moments.
For $Q>0$, $W_\eta=\sqrt{M_\eta}VQ_\eta^{-1/2}\to W$.
Finite relative entropy gives
$\operatorname{Tr}(VpV^*1_{\ker M})=0$, since its environmental
partial trace is $\rho$ supported by $\sigma$.
Spectral calculus therefore gives
$\operatorname{Tr}(pK_\eta)\to\Delta$ and $\operatorname{Tr}(pH_\eta)
\to\operatorname{Tr}(pH)$. The limiting $W$ is the actual ordinary
Petz isometry. Applying its purification bound proves (1152.7).
If $Q$ is singular, positivity confines $\sigma$ to its retained
support and finite loss confines $p$ there. This is a one-dimensional
retained problem, with coefficient four by §1151, hence also (1152.7).
For the stated sufficient condition with singular $\tau$,
$\sigma\preceq L I\otimes\tau$ confines both states to
$R\otimes\operatorname{supp}\tau$; restrict there first. This is also
the zero-weight rule for matched classical flags. No unrestricted
singular-$\tau$ compression identification is assumed. $\square$

## 1153. Actual rare flags attain the canonical amplitude coefficient

The constant $c(Q)$ is the inverse normalized-Cauchy Gram functional
(1151.1). The next result strengthens abstract compression sharpness
to the canonical amplitudes of actual product-source states. It does
not establish trace-score sharpness.

**Proposition 1153.1 (Physical amplitude attainment at fixed spectrum).**
For each faithful retained density $Q$, the least constant valid in
$\operatorname{Tr}(pH)\le c\Delta$ for all physical product-source
experiments with this $Q$ is exactly $c(Q)$. Faithful references on
two classical environmental flags suffice to approach it. Their true
squared trace-error score tends to zero in the first limit.

Proof. First let all $d$ eigenvalues be distinct. In their basis take
$\psi=d^{-1/2}\mathbf1$, $p=\psi\psi^*$ and the real unit vector
$v$ proportional to $\operatorname{diag}(\sqrt{q_i})G^{-1}\mathbf1$.
For fixed $x>0$ put $X_x=I+xvv^*$ and choose
$0<\varepsilon<\min(1,\|Q^{-1/2}X_xQ^{-1/2}\|^{-1})$.
The actual source and reference are
$$
\tau_\varepsilon=\operatorname{diag}(1-\varepsilon,\varepsilon),
\quad \rho_\varepsilon=p\otimes\tau_\varepsilon,\quad
\sigma_\varepsilon=(Q-\varepsilon X_x)\otimes|0\rangle\langle0|
+\varepsilon X_x\otimes|1\rangle\langle1|. \tag{1153.1}
$$
The reference is faithful, positive, trace one and has exact retained
marginal $Q$. Its environmental marginal can differ from the source's;
$X_x$ is a conditional matrix, not a conditional density.
The actual compression has matrices
$M_0=(Q-\varepsilon X_x)/(1-\varepsilon)$ and $M_1=X_x$ at the
source flag weights. Their weighted average is exactly $Q$.
With $h_\varepsilon=\operatorname{Tr}(pH_\varepsilon)$,
Fréchet differentiation at fixed $x$ gives
$$
\frac{\Delta_\varepsilon}{\varepsilon}\longrightarrow
A_x=\langle\psi,[\log Q-\log X_x+
\mathrm D\log_Q(X_x-Q)]\psi\rangle,\qquad
\frac{h_\varepsilon}{\varepsilon}\longrightarrow
B_x=\|(I-\sqrt{X_x}Q^{-1/2})\psi\|^2. \tag{1153.2}
$$
The abundant-flag contribution to $h_\varepsilon$ is $O_x(\varepsilon^2)$.
Now $\log X_x=\log(1+x)vv^*$ and
$\sqrt{X_x}=I+(\sqrt{1+x}-1)vv^*$. Hence
$$
A_x/x\to\langle\psi,\mathrm D\log_Q(vv^*)\psi\rangle,
\qquad B_x/x\to|v^*Q^{-1/2}\psi|^2. \tag{1153.3}
$$
For $c_i=v_i\psi_i/\sqrt{q_i}$ the numerator is
$|\mathbf1^Tc|^2$, the denominator is $c^*Gc$, by
$\mathrm D\log_Q(T)=\int_0^\infty(Q+s)^{-1}T(Q+s)^{-1}ds$.
The chosen vector makes $c$ proportional to $G^{-1}\mathbf1$, so
$$
\lim_{x\to\infty}\lim_{\varepsilon\downarrow0}
\frac{h_\varepsilon}{\Delta_\varepsilon}=c(Q). \tag{1153.4}
$$
The limiting denominator in (1153.3) is positive; thus $A_x>0$ for
all sufficiently large fixed $x$, as needed for the quotients.
For repeated eigenvalues choose one vector per eigenspace, support
$\psi$ there, and use the same construction; keep the other directions
of $X_x$ equal to one. This includes the scalar spectrum, where $c=1$.
The upper bound is Theorem 1151.2.
Finally the true returned flag blocks are
$w_j\sqrt{M_j}Q^{-1/2}pQ^{-1/2}\sqrt{M_j}$.
For each fixed $x$, smoothness at $M_0=Q$ bounds the abundant-block
trace error by $O_x(\varepsilon)$, while the rare block has its explicit
factor $\varepsilon$. Thus $e_\varepsilon=O_x(\varepsilon)$ and
$e_\varepsilon^2/\Delta_\varepsilon\to0$ whenever $A_x>0$.
This is an amplitude obstruction in the actual Petz model, with no
trace-score lower bound inferred from it. $\square$

**Corollary 1153.2 (A direct nonlinear route to a prior six range).**
For arbitrary product-source retained-qubit data, without a compressed
ceiling, coefficient six holds whenever $\Delta\ge1/2$. More precisely,
if $c=c(Q)>3/2$, it suffices that
$\Delta\ge4/c-6/c^2$; if $c\le3/2$, it holds at every loss.

Proof. Use $1\le c\le2$ and the actual purification bound
$e^2\le4[1-(1-c\Delta/2)_+^2]$ from Theorem 1151.2.
For $\Delta\le2/c$ this is $4c\Delta-c^2\Delta^2$; solving its
comparison with $6\Delta$ gives the stated threshold.
For $\Delta\ge2/c\ge1$, the bound $e^2\le4\le6\Delta$ suffices.
The threshold is increasing on $[3/2,2]$ and equals $1/2$ at two.
The scalar and singular supported cases have $c=1$. $\square$

## 1154. Exact confluent coefficient and logarithmic canonical growth

**Theorem 1154.1 (Legendre evaluation of the confluent profile).**
Fix $r\ge1$ and let the distinct retained eigenvalues of $Q_\epsilon$
be proportional to $e^{2j\epsilon}$, $0\le j<r$, with
$\epsilon>0$. Then
$$
\lim_{\epsilon\downarrow0}c(Q_\epsilon)
=S_r=\sum_{m=0}^{\lfloor(r-1)/2\rfloor}
\frac{(4m+1)\binom{2m}{m}^{4}}{256^m}
=\frac4{\pi^2}\log r+O(1). \tag{1154.1}
$$
For every prescribed condition-number cap strictly greater than one,
physical product-source canonical amplitude coefficients are unbounded
as retained dimension grows, even within that cap. This does not assert
unbounded physical trace scores in this class.

Proof. The probability measure
$d\mu(\xi)=(\pi/4)\operatorname{sech}^2(\pi\xi/2)d\xi$ has
characteristic function $t/\sinh t$. Substitution $y=e^{\pi\xi}$
gives $d\mu=dy/(1+y)^2$ and the beta integral
$B(1+it/\pi,1-it/\pi)=t/\sinh t$ by reflection of Gamma.
Thus $G$ is the Gram of $e^{it_j\xi}$, where
$t_j=\tfrac12\log q_j$. Common translation is unitary and does not
change evaluation at zero, so take $t_j=j\epsilon$.
The squared norm of evaluation at zero on this exponential span is
$\mathbf1^TG^{-1}\mathbf1$. In the finite-difference basis
$b_n=((e^{i\epsilon\xi}-1)/\epsilon)^n$, $0\le n<r$, evaluation
has coordinates $(1,0,\ldots,0)$. The inequality
$|e^{iy}-1|\le|y|$ and finite logistic moments give
$b_n\to(i\xi)^n$ in $L^2(\mu)$. The polynomial Gram limit is positive
definite, since its density is positive everywhere. Finite-dimensional
inversion is continuous. The desired limit is therefore the squared
norm of evaluation at zero on polynomials of degree less than $r$.

Put $x=\xi/2$, with density
$w(x)=(\pi/2)\operatorname{sech}^2(\pi x)$. For shifted Legendre
polynomials $L_n(t)=P_n(1-2t)$ define
$$
f_n(x)=i^n n!\frac{\cosh(\pi x)}\pi
\int_0^1 t^{-1/2+ix}(1-t)^{-1/2-ix}L_n(t)\,dt. \tag{1154.2}
$$
For a monomial $t^k$ the normalized integral equals
$(1/2+ix)_k/k!$, by the beta formula. Thus $f_n$ is a polynomial
of exact degree $n$. With $t=e^s/(1+e^s)$ the integral in (1154.2)
is the Fourier transform, using $e^{ixs}$, of
$g_n(s)=\sqrt{t(1-t)}L_n(t)$. Plancherel with factor $2\pi$ gives
$$
\int_{\mathbb R} f_n(x)\overline{f_m(x)}w(x)dx
=i^{n-m}n!m!\int_{\mathbb R}g_n(s)g_m(s)ds
=\frac{(n!)^2}{2n+1}\,1_{n=m}. \tag{1154.3}
$$
Indeed the multiplying factor before Fourier integration is
$1/(2\pi)$, and $g_ng_m\,ds=L_n(t)L_m(t)\,dt$.
These functions decay exponentially, so Plancherel applies directly.
At zero the normalized integral is
$\pi^{-1}\int_0^\pi P_n(\cos\theta)d\theta$.
Factor the generating function as
$(1-z e^{i\theta})^{-1/2}(1-z e^{-i\theta})^{-1/2}$ for $|z|<1$.
The half-circle average equals the full-period average by reflection;
only equal Fourier indices survive. Thus the average is zero for odd
$n$ and $\binom{2m}{m}^2/16^m$ for $n=2m$.
The polynomials $f_0,\ldots,f_{r-1}$ form an orthogonal basis, and
summing $|f_n(0)|^2/\|f_n\|^2$ gives exactly $S_r$ in (1154.1).
Stirling gives $\binom{2m}{m}=4^m(\pi m)^{-1/2}(1+O(m^{-1}))$,
so the $m$th nonzero summand is $4/(\pi^2m)+O(m^{-2})$ for $m\ge1$.
Summing proves the logarithmic rate, including its coefficient.

Given a cap $\kappa>1$, for each fixed $r>1$ choose
$0<\epsilon<\log\kappa/[2(r-1)]$ small enough that
$|c(Q_\epsilon)-S_r|<1$. Its condition number is then less than
$\kappa$. Proposition 1153.1 gives faithful two-flag references with
canonical ratio arbitrarily close to this $c(Q_\epsilon)$.
As $S_r\to\infty$ this proves the physical amplitude assertion.
Exactly scalar $Q$ has one distinct eigenvalue and $c(Q)=1$; merging
nodes at equality discards derivative directions retained by the
confluent limit. There is no continuity claim across that rank change.
$\square$

### 1154.1. Audit, replay, antecedents and scope

The supplied [bounded-spectrum proof](../../../replay/petz-refinements/bounded-spectrum-six.txt),
[physical amplitude proof](../../../replay/petz-refinements/physical-amplitude-obstruction.txt),
and [confluent proof](../../../replay/petz-refinements/confluent-log-growth.txt)
are preserved unchanged. The independent [audit](../../../replay/petz-refinements/audit.txt)
checks the entire chain. The supplied [Pro audit](../../../replay/petz-refinements/six-audit-answer.txt)
certified the bounded pointwise argument conditionally on the pole identity
and physical bridge; Lemma 1151.1 proves that identity and Lemma 1152.1
displays the bridge. It is not represented as a Pro audit of the later
rare-flag or Legendre results. Its receipt is preserved in the bundle.
The source's integrable domination at $a\downarrow0$ is made explicit
above. Abstract regularization closes the actual compressed-ceiling
endpoint without assuming it is preserved by arbitrary physical mixing.

Run `python3 -B confluent_replay.py` and
`python3 -B independent_replay.py` in the
[replay directory](../../../replay/petz-refinements), with assertions
enabled, Python 3 and SymPy 1.14.0. The supplied replay obtains 24 exact
confluent coefficients from characteristic moments. The independently
written replay checks both residue identities, the ceiling determinants,
121 Legendre cross-moment identities through degree ten, eleven full
Hankel evaluation coefficients, and the rare-flag optimizer algebra.
Their committed outputs are exact finite certificates. The universal
kernel inequality, physical bridge, supported limits and logarithmic
asymptotic are proved above, not inferred from these finite cases.

This is `repo-derived` ordinary Theory mathematics. §1151 and its
explicit antecedents retain credit for the exact pole identity,
product compression, inverse-Gram functional and spectral-count bound.
XIV Theorem 975.1 already treats a different finite spectral-ceiling
sector using both actual marginals and an environmental condition ratio.
XV Theorem 980.1 and Corollary 980.3 already give the global sharp
product-source trace six; XV Corollary 979.2 already contains the
positive-loss range of Corollary 1153.2. These trace antecedents retain
credit and are stronger in trace scope than the bounded sector here.
XVII Proposition 1029.2 already uses logistic Fourier Grams and confluent
bases in the Schur-decoder setting; the normalized-Cauchy functional is
XVII Theorem 1029.1. The new supplied results here are the sharp all-ratio
bounded-compression amplitude coefficient, its ceiling continuation
and fidelity consequence, actual rare-flag
canonical attainment, and the exact confluent Legendre sum and rate.
Beta/reflection identities, Plancherel, Legendre orthogonality and
Stirling are classical tools; no exhaustive external-priority claim is
made. The root research author supplied these three proofs and the
moment replay. This publication auditor independently checked them,
wrote the second replay, and expanded the physical and support proofs.
Exact input/output hashes and the parent binding are in the
[provenance bundle](../../../replay/petz-refinements/provenance.json).

The proof here recovers coefficient six in the stated bounded-compression
sector and positive-loss qubit range, with global product-source trace
six already credited to XV §980. General correlated-source six and
physical trace sharpness of $4c(Q)$ are not proved here. For qubits
with $c(Q)>3/2$, the prior trace six already rules out optimality of
$4c(Q)$. The canonical amplitude obstruction and
its logarithmic growth supply none of those missing trace conclusions.
This append does not complete request #1751's Lean formalization and
asserts no Lean/kernel verification or frozen coverage.

## 追加锚（本行以下为增补区）

## 1155. Source-sector charges and actual-mass refinement with coherent references

The antecedent audit for this append is fixed at Theory
`128731aaafb1d3cf8100a0767498d4d5475dc534`. Earlier source and atom
bytes are preserved. All spaces are finite dimensional, logarithms are
natural, trace norms are full, and $F$ denotes root fidelity.
XV Theorem 980.1 and Corollary 980.3 already give the global sharp
product-source qubit trace coefficient six. This append allocates the
true loss to Kraus input sectors and retains their actual return masses;
it does not claim that earlier global theorem or general $C(2)$.

Let $R$ be a qubit, $\rho=p\otimes\tau$, and let $\sigma$ be any joint
density with $D(\rho\Vert\sigma)<\infty$. Write

$$
Q=\operatorname{Tr}_E\sigma,\quad
\Delta=D(\rho\Vert\sigma)-D(p\Vert Q),\quad
Y=\sqrt\sigma(Q^{-1/2}pQ^{-1/2}\otimes I_E)\sqrt\sigma,\quad
e=\|\rho-Y\|_1.
$$

All retained operators below act on $\operatorname{supp}Q$. Positivity
puts $\sigma$ in $\operatorname{supp}Q\otimes E$ and finite entropy puts
$p$ in $\operatorname{supp}Q$, so $Q>0$ on this domain. Let
$E=G\oplus B$ reduce $\tau$, with $G\subseteq\operatorname{supp}\tau$;
empty $G$ is allowed. Set $\epsilon=\operatorname{Tr}\tau_B$ and, for
$T=G,B$, define the positive contributions

$$
\rho_T=p\otimes\tau_T,\qquad
Y_T=\sqrt\sigma(Q^{-1/2}pQ^{-1/2}\otimes P_T)\sqrt\sigma,\qquad
\beta_T=\operatorname{Tr}Y_T.
$$

They sum to $\rho,Y$ respectively, without any assumption that $\sigma$
reduces $G\oplus B$. These are input Kraus sectors, not presumed output
blocks. Suppose the compressed measure $A_G$ in the next lemma is
supported in $[0,L]$, $L\ge1$; the requirement is vacuous for empty $G$.
Put $c_L=(2L+1)/(L+1)$.

**Lemma 1155.1 (Actual Kraus sectors and nonnegative affine log charges).**
Split $B$ into $B\cap\operatorname{supp}\tau$ and $B\cap\ker\tau$.
For each nonempty positive-source sector $j$, let
$m_j=\operatorname{Tr}\tau_j$, $Q_j=\operatorname{Tr}_E(P_j\sigma P_j)$
(with environmental projections understood), and on
$R\otimes E\otimes\overline{j}$ set

$$
M_j=\sigma\otimes(\tau_j^T)^{-1},\quad
V_jv=v\otimes|\sqrt{\tau_j}\rangle,\quad
W_j=\sqrt{M_j}V_jQ^{-1/2},\quad A_j(dx)=V_j^*1_{M_j}(dx)V_j.
$$

Let $\mathcal L_Q=D\log(Q)$ be the Fréchet derivative and define

$$
\delta_j=\operatorname{Tr}p\{m_j\log Q+
 \mathcal L_Q(Q_j-m_jQ)\}
 -\int_{x>0}\log x\,\operatorname{Tr}(pA_j(dx)),\qquad
h_j=\operatorname{Tr}p(V_j-W_j)^*(V_j-W_j).
\tag{1155.1}
$$

On the zero-source sector use $\delta_j=\operatorname{Tr}p\mathcal L_Q(Q_j)$
and $h_j=\beta_j=\operatorname{Tr}Y_j$. These are finite nonnegative
charges, their sum is $\Delta$, and, on grouping the bad sectors,

$$
h_G\le c_L\delta_G,\qquad h_B\le2\delta_B,\qquad
\delta_G+\delta_B=\Delta.
\tag{1155.2}
$$

Proof. In an eigenbasis of $\tau_j$, direct contraction gives
$V_j^*V_j=m_jI$, $V_j^*M_jV_j=Q_j$, and
$W_j^*W_j=Q^{-1/2}Q_jQ^{-1/2}$. Cancellation of the ancillary inverse
square root gives Kraus columns
$\sqrt\sigma(Q^{-1/2}\otimes|f\rangle)$, one for each basis vector
$f$ of $j$. Hence tracing the ancillary space from $V_jpV_j^*$ and
$W_jpW_j^*$ gives exactly $\rho_j,Y_j$. This calculation inserts
$P_j$ between the two square roots; it never moves it through
$\sqrt\sigma$. In particular $\sum m_j=\sum\beta_j=1$.

The logarithmic integral is
$\operatorname{Tr}(\rho_j\log\sigma)-\operatorname{Tr}(\tau_j\log\tau_j)$,
using the logarithm of the commuting tensor factors on their support.
It is finite: $0\preceq\rho_j\preceq\rho$ and finite relative entropy
imply $\operatorname{supp}\rho_j\subseteq\operatorname{supp}\sigma$.
Equivalently $\operatorname{Tr}(pA_j(\{0\}))=0$. Summing (1155.1),
using $\sum Q_j=Q$ and $\mathcal L_Q(Q)=I$, gives precisely $\Delta$;
the two $\operatorname{Tr}p\log p$ terms in the loss cancel.

Here is the affine comparison, including repeated nodes and the singular
endpoint. Diagonalize $Q$ with positive eigenvalues $q_i$. Its logarithmic
derivative multiplies entry $(i,k)$ by
$(\log q_i-\log q_k)/(q_i-q_k)$, with value $1/q_i$ at equal nodes.
For $x>0$ write $L_{ik}(x)$ for the linear interpolant of $\log$ at
$q_i,q_k$, or its tangent at equality, and let $B_x,\ell(x)$ be as
in Lemma 1151.1. The resolvent remainder there gives exactly

$$
L_{ik}(x)-\log x=(x-q_i)(x-q_k)(B_x)_{ik}.
\tag{1155.3}
$$

The matrix on the right is a positive Gram. Its Schur product with
$A_j(dx)$ is positive. The two moments $\int A_j=m_jI$ and
$\int xA_j=Q_j$ identify its integral paired against $p$ with
(1155.1), including the affine derivative term. Likewise the amplitude
integrand is $A_{j,ik}(dx)(1-\sqrt{x/q_i})(1-\sqrt{x/q_k})$.
Lemma 1151.1 gives $h_j\le c(Q)\delta_j$ with $c(Q)\le2$, and
Lemma 1152.2 gives $h_G\le c_L\delta_G$ under its measure ceiling.
When the retained support has dimension one the scalar coefficient one
suffices. Equal eigenvalues are combined as in §1151.

At a zero spectral atom $A_0$, apply these pointwise comparisons with
$x=\eta>0$ and let $\eta\downarrow0$. The divergent part in the paired
charge is exactly $-\log\eta\operatorname{Tr}(pA_0)=0$. The interpolant
part and amplitude part have finite limits, giving exactly (1155.1)
and $\operatorname{Tr}(pA_0)=0$ for that amplitude atom. This proves
nonnegativity and the comparison at the endpoint. A finite matrix
$\log M_j$ on its kernel is not asserted or needed.

For a zero-source sector, $\mathcal L_Q(Q_j)\succeq0$ by its resolvent
integral. Its multiplier is $G_{ik}/\sqrt{q_iq_k}$, where
$G_{ik}=t/\sinh t$, $t=(\log q_i-\log q_k)/2$, including value one
at coincidence. The exact profile inequality
$c(Q)G-\mathbf1\mathbf1^T\succeq0$, Schur multiplied by
$Q^{-1/2}Q_jQ^{-1/2}\succeq0$ and paired with $p$, gives
$\beta_j\le c(Q)\delta_j\le2\delta_j$. Summing the bad components
proves (1155.2). $\square$

**Theorem 1155.2 (Actual-mass bound, pure slack, and near-pure arrays).**
Under the preceding hypotheses,

$$
\begin{aligned}
e^2&\le4c_L\delta_G+2\min(4\delta_B,\epsilon+\beta_B)\\
&\le4c_L\delta_G+
 \min\{8\delta_B,\,2[\epsilon+(\sqrt\epsilon+\sqrt{2\delta_B})^2]\},\\
\beta_B&\le(\sqrt\epsilon+\sqrt{2\delta_B})^2.
\end{aligned}
\tag{1155.4}
$$

At $L=1$ the first bound is strictly below $6\Delta$ whenever
$6\delta_B>2(\epsilon+\beta_B)$. A sufficient charge-only condition
is $\delta_B>0$ and
$\epsilon<((3-2\sqrt2)/2)\delta_B$. If $\tau$ is pure, take
$G=\operatorname{supp}\tau$. Then $L=1$, $\epsilon=0$, and

$$
e^2\le6\Delta-6\delta_B+2\beta_B
 \le6\Delta-2\delta_B.
\tag{1155.5}
$$

Thus the slack is strict when $\delta_B>0$, including coherent
references. In every case retain the minimum with the prior $6\Delta$.
If $\lambda_{\max}(\tau)=1-\epsilon$, take a one-dimensional top
eigenspace $G$ and $L=1/(1-\epsilon)$. Then

$$
e^2\le\left(6+\frac{2\epsilon}{2-\epsilon}\right)\Delta
 -2\delta_B+4\epsilon+4\sqrt{2\epsilon\delta_B}.
\tag{1155.6}
$$

For arrays with positive $\Delta$, $\epsilon\to0$,
$\epsilon=o(\Delta)$, and $\delta_B/\Delta\to s>0$, this yields
$\limsup e^2/\Delta\le6-2s$, with no retained spectral-gap floor.

Proof. Purify $p$ once and apply each $V_j,W_j$. For a zero-source
sector use zero and any purification of $Y_j$. Attach orthogonal
ancillary sector labels and trace them away. The resulting vectors
$u_T,v_T$ purify $\rho_T,Y_T$ even when distinct $Y_j$ overlap, and
have squared norms $m_T,\beta_T$ and squared difference $h_T$.
For $z_T=\langle u_T,v_T\rangle$, $a_T=m_T+\beta_T$, contraction
of the unnormalized rank-two pure-state difference gives

$$
e_T^2\le a_T^2-4|z_T|^2\le2a_Th_T-h_T^2\le2a_Th_T,
\quad e_T\le a_T,\quad
\sqrt{\beta_T}\le\sqrt{m_T}+\sqrt{h_T}.
\tag{1155.7}
$$

These hold for zero masses as well. With $a_G+a_B=2$, weighted Cauchy
and $e\le e_G+e_B$ give
$e^2\le4h_G+2\min(2h_B,a_B)$. Insert (1155.2) and $m_B=\epsilon$
to prove (1155.4). Its mass branch also gives

$$
e^2-4c_L\Delta
 \le(4-4c_L)\delta_B+4\epsilon+4\sqrt{2\epsilon\delta_B}
 \le4\epsilon+4\sqrt{2\epsilon\delta_B}-2\delta_B
 =8\epsilon-2(\sqrt{\delta_B}-\sqrt{2\epsilon})^2.
$$

Here $c_L\ge3/2$. The positive root of $4t+4\sqrt{2t}-2=0$ is
$t=(3-2\sqrt2)/2$. For pure $\tau$, $M_G=\sigma$ and its spectrum
is at most one, giving (1155.5). For a top eigenvector,
$M_G=\sigma/(1-\epsilon)$, so the ceiling is automatic.
Now $4c_L=6+2\epsilon/(2-\epsilon)$ proves (1155.6). Dividing by
$\Delta$ proves the array statement; in particular
$\sqrt{\epsilon\delta_B}/\Delta\to0$. $\square$

**Proposition 1155.3 (Tensor Helstrom bound and an observable reducing case).**
Put $m=1-\epsilon$, $\nu=1-\beta_B$. For every integer $n\ge1$,

$$
\begin{aligned}
e_n:=\|\rho^{\otimes n}-Y^{\otimes n}\|_1&\le U_n,\\
U_n&=2-m^n-\nu^n+
\sqrt{(m^n+\nu^n)^2-4\left(\frac{(m+\nu-c_L\delta_G)_+}{2}\right)^{2n}}.
\end{aligned}
\tag{1155.8}
$$

In particular the optimal equal-prior error satisfies
$R_n^*=1/2-e_n/4\ge1/2-U_n/4$.
This upper trace bound needs no environmental measurement or reduction
of $\sigma$. If $\sigma$ also reduces $G\oplus B$, the actual projection
onto $G^{\otimes n}$ gives

$$
e_n\ge2|m^n-\nu^n|,\qquad
R_n^*\le R_{n,\mathrm{proj}}=\frac{1-|m^n-\nu^n|}{2},
\tag{1155.9}
$$

where the decision direction is chosen according to the sign of
$m^n-\nu^n$. In this reducing case with $\epsilon=0$,

$$
e_n=1-\nu^n+\|\rho_G^{\otimes n}-Y_G^{\otimes n}\|_1.
\tag{1155.10}
$$

If also $L=1$, $n\beta_B\to b$ and $n\delta_G\to g$ are finite,
then $\liminf e_n\ge2(1-e^{-b})$ and

$$
\limsup e_n\le1-e^{-b}+
\sqrt{(1+e^{-b})^2-4e^{-b-3g/2}}.
\tag{1155.11}
$$

The bounds agree at $g=0$, so $R_n^*\to e^{-b}/2$ there.

Proof. Tensor expansion of a sum of positive operators shows that
$\rho^{\otimes n}-\rho_G^{\otimes n}$ and
$Y^{\otimes n}-Y_G^{\otimes n}$ are positive, with traces
$1-m^n$ and $1-\nu^n$. Tensor the $G$ purifications from (1155.7).
Their overlap is $z_G^n$ and
$\operatorname{Re}z_G=(m+\nu-h_G)/2\ge(m+\nu-c_L\delta_G)/2$.
The pure-state norm formula, contraction and triangle inequality give
(1155.8). Its radicand is nonnegative because the overlap lower bound
is at most $|z_G|\le\sqrt{m\nu}$. The standard Helstrom identity gives
the stated lower bound on optimal risk.

Under reduction, $Y_G,Y_B$ really are supported on the observable
$G,B$ output blocks. The two-outcome projection has source and return
probabilities $m^n,\nu^n$. Its classical full trace difference is
$2|m^n-\nu^n|$, and its optimal binary decision risk is (1155.9).
This is an attainable upper bound on optimal risk, distinct from the
lower risk bound following (1155.8). Without reduction, Kraus sector
labels alone do not supply this measurement. At $\epsilon=0$ every
block with a $B$ outcome has zero source and positive returned mass;
norm additivity proves (1155.10). Finally $\nu^n\to e^{-b}$ and
$[(1+\nu-(3/2)\delta_G)/2]^{2n}\to e^{-b-3g/2}$, giving (1155.11).

For actual attainment, let $\tau$ be pure on $G$, let $\omega$ be any
density on $B$, and take
$\sigma=(1-\beta)Q\otimes\tau+\beta Q\otimes\omega$, $0<\beta<1$.
Its actual marginal is $Q$ and $Y_G=(1-\beta)\rho$,
$\delta_B=\beta$, $\delta_G=-\log(1-\beta)-\beta$.
The projection is optimal since the difference is positive on
$G^{\otimes n}$ and negative on its complement. Exactly
$e_n=2[1-(1-\beta)^n]$ and $R_n^*=(1-\beta)^n/2$.
For $\beta=b/n$, $n\delta_G\to0$ and the risk tends to $e^{-b}/2$.
The case $b=0$ follows by the zero-perturbation limit. $\square$

### 1155.1. Antecedents, authorship, replay, and scope

The supplied root [proof](../../../replay/petz-sector-1155/proof.txt)
is preserved byte for byte. The publication auditor independently checked
the Kraus contraction, affine remainder, singular pairing, mass Cauchy
step, and tensor and observable calculations, and wrote the
[exact replay](../../../replay/petz-sector-1155/exact_replay.py).
Run `python3 -B exact_replay.py` with assertions enabled, Python 3 and
SymPy 1.14.0. Its deterministic [output](../../../replay/petz-sector-1155/exact-output.json)
checks the resolvent identity and tangent, a rational coherent reference
with complex noncommuting source, both Kraus moments and actual return,
charge summation, supported and unsupported charges using rational log
enclosures, a nonzero singular zero atom annihilating the source,
near-pure coefficient and threshold algebra, complex tensor overlaps
through four copies, and the actual reducing projection and rare-flag
risk. Universal matrix inequalities and limits are proved above rather
than inferred from these finite checks. The [audit](../../../replay/petz-sector-1155/audit.txt)
and [provenance](../../../replay/petz-sector-1155/provenance.json) give the
fixed-source comparison and exact input hashes.

At the fixed pin, XXII §§1151–1152 already give the physical Kraus
compression, exact profile/logarithmic-mean Gram, divided differences,
support limits, and the ceiling coefficient $c_L$. XV Theorem 976.2,
especially (976.22), already retains good/bad environmental columns and
actual amplitude masses under its prescribed-environmental-marginal
hypotheses. It is an antecedent to sector improvements, not the present
subnormalized affine charge identity for arbitrary coherent references.
XV Theorem 980.1 and Corollary 980.3 retain credit for the global sharp
trace six, including a source environment different from the reference's.
XXII Corollary 1151.4 already tensorizes normalized fidelity bounds.
XIX Theorem 1098.2 and XX (1122.16) already give the subnormalized
rank-two Helstrom formula and physical flag measurements. Purification,
Schur products, the Fréchet derivative of log, and Helstrom's identity
are standard ingredients. No exact antecedent to the charge allocation
and actual-mass combination (1155.1)–(1155.6) was found in the pinned
Petz manuscripts; this is `repo-derived`, with no exhaustive external
novelty claim. The reducing reappend example is an elementary attainment
example, not a claimed new testing mechanism.

The root research author supplied the sector-charge proof and proposed
bounds; the publication auditor supplied the independent audit/replay
and the explicit endpoint and risk-direction details above. No oracle
or additional reviewer participation is claimed. The native writing and
intake skills are publication tools, not mathematical referees.
This is ordinary proof-bearing Theory prose. Lean formalization remains
pending in request #1751; no kernel acceptance or frozen coverage is
asserted. General correlated-source $C(2)$ is outside this append.

## 追加锚（本行以下为增补区）

## 1156. Faithful-marginal inputs and the actual singular-space record

This append follows §1155 at Theory `cb798ea16b683bf3a20e8de0a91b48eb1a8d4084`.
The research antecedent comparison is fixed independently at
`c13819a851b589e65a6fff633c57f36d07c76b61`. It concerns a prescribed
singular-space selection rule, and preserves all earlier manuscript bytes,
numbering and atom metadata. In particular, “faithful” below describes
the retained marginals and likelihood, not the ambient joint reference.

For densities on $R\otimes E$, put

$$
P=\operatorname{Tr}_E\rho,\quad Q=\operatorname{Tr}_E\sigma,\quad
W=(Q^{-1/2}PQ^{-1/2})\otimes I_E,\quad
S=\sqrt W\sqrt\sigma,\quad Y=S^*S,\quad
e=\|\rho-Y\|_1,\quad
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q).
\tag{1156.1}
$$

All logarithms are natural and norms unhalved. Source support is contained
in reference support. For an environmental channel $T$, use the actual
$\rho_T,\sigma_T$ and recompute
$Y_T=\sqrt{\sigma_T}W_T\sqrt{\sigma_T}$ and $\Delta_T$.

**Lemma 1156.1 (The positive cut and the physical record).**
If $\rho=|\psi\rangle\langle\psi|$ and $Y$ is a density different from
$\rho$, then $\rho-Y$ has exactly one positive eigenvalue
$\mu=e/2$, and its positive spectral projection has rank one.
For any environmental subspace $K$, with projection $\Pi$, the formula

$$
T_K(X)=\Pi X\Pi\big|_K\ \oplus\
\operatorname{Tr}((I_E-\Pi)X)|\perp\rangle\langle\perp|,
\qquad E_T=K\oplus\mathbb C\perp
\tag{1156.2}
$$

is CPTP. It preserves the retained partial trace of every joint operator,
so $P_T=P,Q_T=Q$ and $0\le\Delta_T\le\Delta$.
If both environmental coefficients of $\psi$ belong to $K$, it retains
$\rho$ exactly under the kept inclusion.

Proof. A positive subspace of dimension two would meet $\psi^\perp$,
where the quadratic form of $\rho-Y$ equals that of $-Y\le0$.
Thus there is at most one positive eigenvalue. Since the nonzero Hermitian
difference has trace zero, there is exactly one, equal to half its trace
norm. This argument includes a source coherent with a spectator and rules
out a second positive spectator eigenvalue. For (1156.2), take the kept
inclusion/projection and $|\perp\rangle\langle u_j|$ for an orthonormal
basis of $K^\perp$ as Kraus operators. Their adjoint squares sum to $I_E$.
Testing against an arbitrary retained operator proves partial-trace
preservation. Support containment survives a CP map, and data processing
through $\mathrm{id}_R\otimes T_K$ and then the retained partial trace
proves the loss inequalities. The source assertion follows by substitution.
The flag is omitted only when the discarded subspace is zero. $\square$

Here is the physical family used throughout the append. Let $k\ge2$,
$f=k-1$, $n>f$, and

$$
\begin{gathered}
E=\mathbb Ce_0\oplus H\oplus F\oplus F',\quad
\dim H=4,\quad\dim F=f,\quad\dim F'=n,\\
A_0=\operatorname{diag}(1,4,16,64),\quad
\nu=(1,1,1,1)^{\mathsf T}/2,\quad v=\theta\nu,\quad M=1+\theta^2,\\
A=0_{e_0}\oplus sA_0\oplus f^{-1/2}I_F\oplus n^{-1/2}I_{F'},\\
G_t=\begin{pmatrix}A&tve_0^*\\te_0v^*&te_0e_0^*\end{pmatrix},\quad
\sigma_t=G_t^2/Z_t,\quad
\psi=\sqrt{1-p}|r,e_0\rangle+\sqrt p|b,e_*\rangle,\quad
\rho=|\psi\rangle\langle\psi|,
\end{gathered}
\tag{1156.3}
$$

where $e_*$ is a unit vector in $F$, $R=\operatorname{span}(b,r)$,
$0<p<1$, and $s,t,\theta>0$. The displayed block matrix acts on
$(b\otimes E)\oplus(r\otimes E)$, not on $E$. Its five-dimensional
active joint subspace is $(b\otimes H)\oplus\mathbb C(r,e_0)$.

**Proposition 1156.2 (Actual marginals, likelihood and ranks).**
If $1>t\langle v,(sA_0)^{-1}v\rangle$, then (1156.3) is supported
physical data, with pure entangled source and faithful $P,Q$. Precisely,

$$
\begin{aligned}
b_t&=2+s^2\operatorname{Tr}A_0^2+t^2\theta^2,&
Z_t&=2+s^2\operatorname{Tr}A_0^2+t^2(1+2\theta^2),\\
P&=\operatorname{diag}(p,1-p),&
Q&=Z_t^{-1}\operatorname{diag}(b_t,t^2M),\\
W&=\operatorname{diag}\left(\frac{pZ_t}{b_t},
\frac{(1-p)Z_t}{t^2M}\right)\otimes I_E.
\end{aligned}
\tag{1156.4}
$$

Writing $m=k+4+n$, the input environment has dimension $m$,
$\operatorname{rank}\sigma_t=\operatorname{rank}S_t=
\operatorname{rank}Y_t=m$, and $\operatorname{rank}W=2m$.
The source has rank one and Schmidt rank two; both retained marginals
have rank two. The environmental marginal of $\sigma_t$ has rank $m$.

Proof. The active block has Schur complement
$t-t^2\langle v,(sA_0)^{-1}v\rangle>0$. The bright $F,F'$ blocks
are positive, and all remaining joint directions are null. Both source
coordinates lie in this support. Squaring gives

$$
(G_t^2)_{br}=t(sA_0v+tv)e_0^*\ne0,\qquad
\operatorname{Tr}_E(G_t^2)_{br}
=t\langle e_0,sA_0v+tv\rangle=0.
\tag{1156.5}
$$

Thus nonzero physical coherence does not give an off-diagonal retained
marginal. The source coherence likewise has distinct environmental
endpoints $e_0,e_*$. The diagonal traces give (1156.4). Since $G_t\ge0$,
$\sqrt{\sigma_t}=G_t/\sqrt{Z_t}$. On the active joint block the actual
weighted root, with $\beta_t=\sqrt{p/b_t}$ and
$\gamma=\sqrt{(1-p)/M}$, is

$$
S_t^{\mathrm{act}}=
\begin{pmatrix}\beta_t sA_0&\beta_t tv\\\gamma v^*&\gamma\end{pmatrix}.
\tag{1156.6}
$$

Its bright spectator blocks are $\beta_t I_F/\sqrt f$ and
$\beta_t I_{F'}/\sqrt n$, and it is zero elsewhere.
$\|S_t\|_2^2=\operatorname{Tr}(W\sigma_t)=\operatorname{Tr}P=1$.
The positive support has dimensions $5+f+n=m$; invertibility of $W$
preserves this rank. The rare $e_0$ population and positive bright
populations on $H,F,F'$ prove full environmental occupation.
The intentional joint kernel has dimension $m$. $\square$

The prescribed rule keeps the environmental coefficients of the largest
$k$ left and right singular vectors of the actual $S_t$, the source
vector, and the entire positive cut of $\rho-Y_t$. By Lemma 1156.1 the
last cut is a single vector. No limiting surrogate is used for selection.

**Lemma 1156.3 (Three actual coefficients and their successive span).**
Fix $k,p,\theta$ with $p$ sufficiently small that
$\theta/\sqrt M>\sqrt p+p$. For every sufficiently small $s>0$,
and then sufficiently small $t>0$, the selected singular space consists
of one simple active pair and all $F$. Its kept environment is

$$
K_{s,t}=\mathbb Ce_0\oplus F\oplus L_{s,t},\quad \dim L_{s,t}=3,
\qquad
\lim_{s\downarrow0}\lim_{t\downarrow0}\Pi_{L_{s,t}}
=\Pi_{K_0},\quad K_0=\operatorname{span}(\nu,A_0\nu,A_0^2\nu).
\tag{1156.7}
$$

The conclusion is independent of the chosen singular basis within $F$.

Proof. At fixed $s$, let $t\downarrow0$ in (1156.6), put
$\beta=\beta_0$, $h=\beta^2s^2$ and $D=hA_0^2$. Its right Gram is

$$
Y_0^{\mathrm{act}}=\operatorname{diag}(D,0)
+\gamma^2(v,1)(v,1)^*.
\tag{1156.8}
$$

Its top eigenvalue $\lambda\ge1-p$ is simple once
$\|D\|<1-p$, since rank-one interlacing bounds every other active
eigenvalue by $\|D\|$. Choose $4096s^2<1/f$. Then these eigenvalues
are below $\beta^2/f$, whereas $\beta^2/n<\beta^2/f$.
For small $p$ the latter cluster is below $\lambda$. These strict
inequalities persist for positive small $t$, and exactly the full
$f$-dimensional cluster is selected.

Split $Y_t$ into the rare and bright weighted-row Grams, of traces
$1-p$ and $p$. The normalized rare Gram is the fixed pure state of
$(v,1)/\sqrt M$ on the active block. Replacing the source by
$|r,e_0\rangle\langle r,e_0|$ costs $2\sqrt p$ in trace norm,
and replacing $Y_t$ by this pure rare Gram costs at most $2p$.
Therefore, at every physical $t$ and also in the limit,

$$
\left|e-\frac{2\theta}{\sqrt M}\right|
\le\epsilon_p:=2\sqrt p+2p.
\tag{1156.9}
$$

In particular the positive eigenvalue $\mu=e/2$ stays positive.
On the active block, the limiting right singular vector, its left partner,
and the Helstrom vector have nonzero bright $H$ coefficients proportional
to, respectively,

$$
x_1=(\lambda I-D)^{-1}\nu,\quad x_2=A_0x_1,
\quad x_3=(D+\mu I)^{-1}\nu.
\tag{1156.10}
$$

The first follows from the rank-one eigenvalue equation; applying $S_0$
gives the second, with nonzero factor $\beta s$. For the third use
$f_+\propto(Y_0+\mu I)^{-1}\psi$. If its active inner product with
$(v,1)$ were zero, its active part would be a nonzero rare vector,
contradicting that zero inner product. Thus its bright coefficient is
nonzero. Its possible $e_*$ component is already in $F$.
The source supplies $e_0,e_*$, and the cluster supplies all $F$.
Each active singular vector has only a bright $H$ coefficient and a rare
$e_0$ coefficient; the Helstrom vector has that same pattern plus $e_*$.
Their finite-$t$ supports have the same pattern. Hence there are at most
three $H$ directions, with no hidden fourth coefficient.

As $s\downarrow0$, $\lambda,\mu$ have positive fixed-parameter floors,
and the convergent resolvent expansions give

$$
\lambda x_1=\nu+(h/\lambda)A_0^2\nu+O(h^2),\quad
\mu x_3=\nu-(h/\mu)A_0^2\nu+O(h^2),\quad
\lambda x_2=A_0\nu+O(h).
\tag{1156.11}
$$

The difference of the first two vectors divided by
$h(1/\lambda+1/\mu)$ tends to $A_0^2\nu$. Together with the other
two columns this gives the independent limits
$\nu,A_0\nu,A_0^2\nu$, by the four distinct nodes.
Thus the three directions have rank three for all sufficiently small
positive $s$. Their projection tends to $\Pi_{K_0}$; merely taking
individual column limits would miss this assertion.
At each such fixed $s$, simplicity and rank-three continuity give the
finite-$t$ projection limit in (1156.7). This proves the stated order
of limits through physical $t>0$. $\square$

## 1157. Recomputed roots, actual output entropy, and the uniform gap

**Lemma 1157.1 (The actual kept root and its logarithmic expectation).**
For the record in Lemma 1156.3, write $L_s=\lim_{t\downarrow0}L_{s,t}$
and $\Gamma_s^2=\|\Pi_{A_0L_s}v\|^2$. The flag has exactly zero
rare population and zero source population. At fixed $k,p,\theta,s$,

$$
\begin{aligned}
\limsup_{t\downarrow0}\left|e_T-2\Gamma_s/\sqrt M\right|&\le\epsilon_p,\\
\lim_{t\downarrow0}\Delta&=(1-p)\log M+H_2(p)+p\log(fb_0),\\
\lim_{t\downarrow0}\Delta_T&=(1-p)\log\frac{M}{M-\Gamma_s^2}
+H_2(p)+p\log(fb_0),\quad b_0=2+s^2\operatorname{Tr}A_0^2.
\end{aligned}
\tag{1157.1}
$$

Here $H_2(p)=-p\log p-(1-p)\log(1-p)$, and
$\Gamma_s^2\to\theta^2(1-L)$ as $s\downarrow0$, where

$$
L=\frac{8037225}{74362436}>0.
\tag{1157.2}
$$

Proof. Choose orthonormal frames $V_t\to V$ for the three-dimensional
kept $H$ ranges. Applying the channel to $G_t^2$, before normalization,
gives the exact kept active reference

$$
N_t=\begin{pmatrix}
s^2V_t^*A_0^2V_t+t^2V_t^*vv^*V_t&tsV_t^*A_0v+t^2V_t^*v\\
\text{adjoint}&t^2M
\end{pmatrix}.
\tag{1157.3}
$$

The other blocks are untouched bright $F$ and a bright-only flag.
Since $e_0$ is kept, the discarded rare block and the discarded
bright--rare partial trace are exactly zero. The flag is nevertheless
required for trace preservation.
Write $\sqrt{N_t}=\left(\begin{smallmatrix}D_t&X_t\\X_t^*&d_t\end{smallmatrix}\right)$.
Its rare-column square norm is $t^2M$, so $X_t,d_t=O(t)$, while
$D_t\to s\sqrt{V^*A_0^2V}>0$. The off-diagonal square equation gives

$$
\frac{X_t}{t}\longrightarrow(V^*A_0^2V)^{-1/2}V^*A_0v,\qquad
\left\|(V^*A_0^2V)^{-1/2}V^*A_0v\right\|^2
=v^*A_0V(V^*A_0^2V)^{-1}V^*A_0v=\Gamma_s^2.
\tag{1157.4}
$$

The last equality is the orthogonal range projection of $A_0V$.
The factors $s$ cancel. Also $d_t/t\to\sqrt{M-\Gamma_s^2}$.
The normalized rare-row Gram of the recomputed return is the pure state
of $\sqrt{N_t}|\mathrm{rare}\rangle/(t\sqrt M)$. Its pure rare-source
trace residual tends to $2\Gamma_s/\sqrt M$. The other weighted rows,
including the flag, have trace $p$, by the unchanged actual marginal.
The same source/bright-row comparison as (1156.9) proves the first line.
Every inverse used here is on the kept bright range, not on ambient
joint null directions.

For entropy, the small active positive eigenvalue of $G_t$ is
$t+O(t^2)$, with rare-source weight $1-O(t^2)$. The other positive
eigenvalues have floors at fixed $s$. The source's bright vector $e_*$
is an exact invariant reference eigenvector with eigenvalue $1/(fZ_t)$.
Thus

$$
D(\rho\Vert\sigma_t)=\log Z_t-2(1-p)\log t+p\log f+o(1).
\tag{1157.5}
$$

The source coherence has zero expectation against the cross terms of
$\log\sigma_t$, because the reference blocks are invariant; the source
itself has not been replaced by a block-diagonal mixture. Subtracting
$p\log(pZ_t/b_t)+(1-p)\log((1-p)Z_t/(t^2M))$ proves the input limit.
For (1157.3), the small eigenvalue divided by $t^2$ tends to
$M-\Gamma_s^2\ge1$, by its Schur complement. To see the eigenvalue
claim directly, its bright inverse at the small eigenvalue differs
from the zero-shift inverse by $o(1)$, since the bright block has a
fixed positive floor. Its eigenvector has rare weight $1-O(t^2)$.
The logarithmic expectation error is $O(t^2|\log t|)+o(1)$.
The bright source eigenvalue is unchanged. This proves the actual
output entropy limit, without compressing the old benchmark or old root.

For $a=(1,4,16,64)$ the interpolation weights

$$
w=(4096/2835,-64/135,4/135,-1/2835)
\tag{1157.6}
$$

satisfy $\sum_iw_i=1$ and $\sum_iw_ia_i^j=0$ for $j=1,2,3$.
They span $(A_0K_0)^\perp$. Since $\nu_i=1/2$,
$\|\Pi_{(A_0K_0)^\perp}\nu\|^2=1/(4\|w\|^2)=L$.
Projection continuity in (1156.7) finishes the proof. $\square$

**Theorem 1157.2 (Arbitrarily large-$k$ failure with faithful marginals).**
For every integer $k\ge256$ there are strictly positive $s_k,t_k$ such
that, for every integer $n>k-1$, the actual inputs (1156.3) with
$\theta=1,p=(k+10)^{-2}$ have the strict top-$k$ separation of
Lemma 1156.3, and the prescribed record satisfies

$$
\frac{\log2}{2}\le\Delta\le2\log2,\qquad e-e_T>\frac1{32}.
\tag{1157.7}
$$

It keeps both singular spaces, the exact source and the whole positive
cut. Its kept environment has dimension $k+3$, and its output dimension
is $k+4$ with reference rank $k+4$ and likelihood rank $2(k+4)$.
The input environment has dimension $k+4+n$ and full reference occupation,
with the ranks in Proposition 1156.2. The selected squared singular mass
is at least $1-p\to1$, but the residual discrepancy does not vanish.
The physical source and reference may depend on $k$.

Parameters can be chosen with the successive limiting values

$$
\begin{aligned}
(e,e_T)&\longrightarrow(\sqrt2,\sqrt{2(1-L)}),\\
(\Delta,\Delta_T)&\longrightarrow
\left(\log2,\log\frac2{1+L}\right).
\end{aligned}
\tag{1157.8}
$$

Proof. For fixed $k$ first choose sufficiently small $s$, then sufficiently
small positive $t$. All support and strict singular-gap conditions then
hold. Put $d_0=\sqrt2(1-\sqrt{1-L})$. The exact inequality
$L>39/400$ gives $d_0>7/100$. For $k\ge256$,
$2\epsilon_p\le4/266+4/266^2<1/64$. Choose $s$ and then $t$ so the
rare output comparison is within $1/64$ of $\sqrt{2(1-L)}$.
The two trace comparisons give
$e-e_T>d_0-2\epsilon_p-1/64>d_0-1/32>1/32$.
The entropy limits (1157.1), with $H_2(p)+p\log(2f)\to0$,
permit the stated fixed positive window at the same parameters.
The choices can be refined to inner-limit errors tending to zero with
$k$, proving (1157.8). They can also keep both actual scores below four.
This is a diagonal existence argument, not convergence at $t=0$ physical
states or a rate uniform in $k$.

These choices work for all $n>f$: all active/source-bearing blocks and
all total discarded masses depend on $F'$ only through its total squared
reference weight one. Each of its singular values is strictly below the
selected $F$ cluster. The discarded reference mass from $F'$ alone is
$1/Z_t\to1/2$ as $t,s\downarrow0$, not a zero padding. The output rank
is four positive kept active directions, $f$ bright spectators and one
positive bright flag. This proves the counts and arbitrary dimension
reduction as $n$ grows. Finally the rare-row Gram alone has top eigenvalue
$1-p$, proving the retained singular-mass bound. $\square$

The limiting scores are $2/\log2$ and
$2(1-L)/\log(2/(1+L))=3.020805651579\ldots$. The latter is larger:
$x/[-\log(1-x)]$ decreases on $(0,1)$, and $x$ drops from $1/2$
to $(1-L)/2$. This is a residual and experiment obstruction for the
specified rule, not an actual score-decrease or above-six example.

## 1158. Reverse deficiency and the collective small-loss window

Write $h(A,B)=\|A-B\|_1/2$, and define reverse deficiency of the actual
binary pairs as
$\delta_{\mathrm{rev}}=\inf_D\max\{h(D\rho_T,\rho),h(DY_T,Y)\}$,
where $D$ is any common CPTP map between the joint carriers.

**Corollary 1158.1 (One-copy and fixed-copy operational gaps).**
The increase in optimal equal-prior Bayes risk is $(e-e_T)/4$,
and $\delta_{\mathrm{rev}}\ge(e-e_T)/4>1/128$ in Theorem 1157.2.
For every fixed positive integer $N$, the refined sequence in (1157.8)
has limiting $N$-copy Bayes-risk increase

$$
\frac{\sqrt{1-2^{-N}}-
\sqrt{1-((1+L)/2)^N}}2>0,
\tag{1158.1}
$$

and this is a lower bound on the liminf of its reverse deficiency.

Proof. Helstrom's formula for a density pair is $R^*=1/2-e/4$.
Contraction and two triangle inequalities give
$e\le e_T+2h(D\rho_T,\rho)+2h(DY_T,Y)$ for every common $D$.
These statements concern the pair $(\rho,Y)$ and its actual recomputed
pair, not $(\rho,\sigma)$ testing. The pure comparison squared overlaps
are $1/2$ initially and $(1+L)/2$ after the successive limits.
For unit vectors of squared overlap $a$, the $N$-copy full trace norm
is $2\sqrt{1-a^N}$: their projector difference has trace zero,
rank at most two, and squared trace norm determined by
$\operatorname{Tr}(P-Q)^2=2(1-a^N)$. Tensor telescoping changes each experiment's trace separation
from its pure comparison by at most $2N(\sqrt p+p)$.
This vanishes for fixed $N$, proving (1158.1). Apply the same contraction
argument at each $N$ to obtain the deficiency liminf. $\square$

**Theorem 1158.2 (An actual $N\Delta$ gap at vanishing loss).**
In (1156.3) instead set $\theta=1/k$, $p=k^{-10}$. There are physical
choices of $s_k$ and then $t_k$ for which the same finite-$t$ top-$k$
rule and ranks hold and

$$
\frac{\Delta_k}{\theta^2}\to1,\quad
\frac{\Delta_{T,k}}{\theta^2}\to1-L,\quad
\frac{e_k}{\theta}\to2,\quad
\frac{e_{T,k}}{\theta}\to2\sqrt{1-L}.
\tag{1158.2}
$$

Both actual squared-residual scores tend to four. If integers $N_k$
satisfy $N_k\Delta_k\to\lambda\in(0,\infty)$, the actual collective
Bayes-risk increase tends to

$$
\frac{\sqrt{1-e^{-\lambda}}-
\sqrt{1-e^{-(1-L)\lambda}}}2>0.
\tag{1158.3}
$$

The liminf of the optimal common-channel reverse deficiency is at least
(1158.3). No restriction to product reverse decoders is imposed.

Proof. For each fixed $k$, hold $\theta>0$ fixed while taking the inner
$t$ then $s$ limits. Lemma 1156.3 still applies since
$\theta/\sqrt M>\sqrt p+p$ for large $k$. Multiplying $\nu$ by
$\theta$ changes none of the three coefficient spans. The rare Schur
coefficient becomes $1+L\theta^2$. Choose the inner-limit entropy and
squared-overlap errors to be $o(\theta^2)$; each fixed-$k$ successive
limit permits this refinement. The input and output rare logarithms are
$\log(1+\theta^2)$ and
$\log((1+\theta^2)/(1+L\theta^2))$.
The other terms $H_2(p)+p\log(fb_0)$ are $o(\theta^2)$ after choosing
$s$ small, as is $\sqrt p+p$. Expanding these logarithms and the pure
residual comparisons proves (1158.2).

The actual pure-comparison squared overlaps $a_k,b_k$ satisfy
$1-a_k=\theta^2+o(\theta^2)$ and
$1-b_k=(1-L)\theta^2+o(\theta^2)$. Since
$N_k=O(\theta^{-2})$, the telescoping error
$2N_k(\sqrt p+p)$ vanishes. Meanwhile
$a_k^{N_k}\to e^{-\lambda}$ and
$b_k^{N_k}\to e^{-(1-L)\lambda}$. The pure-state norm formula proves
the true risk limit (1158.3), and the common-channel contraction proof
of Corollary 1158.1 gives its reverse-deficiency bound. $\square$

## 1159. A bounded exact alternative and the rational precursor

**Proposition 1159.1 (Seven dimensions restore the same experiments exactly).**
For every finite physical input above, keep
$K_{\mathrm{ex}}=\mathbb Ce_0\oplus H\oplus\mathbb Ce_*$ and use
(1156.2) on its complement. This environmental output has dimension at
most seven and exactly preserves $e,\Delta$ and the actual score.
One common environmental decoder restores $\rho,\sigma,Y$ exactly
from the source, reference and recomputed benchmark of this record.

Proof. The six-dimensional kept environment reduces the reference and
contains the source coefficients. The discarded reference is
$|b\rangle\langle b|\otimes\tau$, with $\tau\ge0$, and the discarded
benchmark is $w_b|b\rangle\langle b|\otimes\tau$, where $w_b=pZ_t/b_t$.
The actual kept root and return are unchanged. The discarded source is
zero; hence its negative residual norm is $w_b\operatorname{Tr}\tau$
before and after flagging. The source logarithmic expectation is unchanged,
as are $P,Q$, proving exact loss and residual preservation. The decoder
embeds the kept block, discards kept/flag cross terms, and prepares
$\tau/\operatorname{Tr}\tau$ on an environmental flag input.
This is CPTP and recovers all three states by substitution; the zero-tail
case omits the flag and preparation branch. It also proves exact collective
experiment equivalence. $\square$

**Proposition 1159.2 (Exact rank-one witness and inverse-direction repair).**
There are supported data with rank-one retained likelihood and rank-one
weighted amplitude for which keeping every nonzero left/right singular
direction and the positive cut still changes the recomputed residual.
For $A=\operatorname{diag}(1,1,2)$, $u=e_1+e_2$, $c=1$, define on the
joint bright/rare decomposition

$$
H_t=\begin{pmatrix}A&tu e_0^*\\te_0u^*&tc e_0e_0^*\end{pmatrix},\quad
\sigma=H_t^2/\operatorname{Tr}H_t^2,\quad
\rho=|r,e_0\rangle\langle r,e_0|,\quad 0<t<2/3.
\tag{1159.1}
$$

The minimal coefficient space is $K=\operatorname{span}(e_0,u)$.
At $t=1/2$, the exact values are

$$
e^2=8/3,\quad e_T^2=128/57,\quad e^2-e_T^2=8/19,
\quad \frac{\operatorname{Tr}F(\rho_T-Y_T)}{\operatorname{Tr}F(\rho-Y)}
=52/57,
\tag{1159.2}
$$

where $F$ is the original positive cut. As $t\downarrow0$,
$\Delta\to\log3$ and $\Delta_T\to\log(5/2)$.
For the same general block construction with positive $A$, nonzero $u$
perpendicular to $e_0$, $c>0$ and $M=\|u\|^2+c^2$, keeping also
$A^{-1}u$ recovers both original residual and entropy limits.

Proof. The Schur condition is $c>t\langle u,A^{-1}u\rangle$.
The actual retained rare population is $t^2M/Z$, the cross marginal
vanishes, and direct multiplication gives

$$
S=|r,e_0\rangle\langle v|,\quad
v=(|b,u\rangle+c|r,e_0\rangle)/\sqrt M,\quad e=2\|u\|/\sqrt M.
\tag{1159.3}
$$

Thus both original singular directions and the positive cut have exactly
the claimed coefficient span; $JSJ=S$ and $JSS^*J=SS^*$.
Put $U=\|u\|$, $\alpha=\langle\widehat u,A^2\widehat u\rangle$,
$\beta=\langle\widehat u,Au\rangle$. The actual kept reference block is
$N_t=\left(\begin{smallmatrix}\alpha+t^2U^2&t\beta+t^2cU\\
t\beta+t^2cU&t^2M\end{smallmatrix}\right)$ before normalization.
Its positive root is
$(N_t+\sqrt{\det N_t}I)/\sqrt{\operatorname{Tr}N_t+2\sqrt{\det N_t}}$.
The actual return is the pure state of $\sqrt{N_t}|\mathrm{rare}\rangle/
(t\sqrt M)$; the flag has zero rare mass and zero return.
For the specified rational witness $Z=29/4$, the joint reference in
$(b0,b1,b2,r0,r1,r2)$ is

$$
\sigma=\frac1{29}\begin{pmatrix}
4&0&0&0&0&0\\0&5&1&3&0&0\\0&1&17&5&0&0\\
0&3&5&3&0&0\\0&0&0&0&0&0\\0&0&0&0&0&0
\end{pmatrix}.
\tag{1159.4}
$$

The output vector is $(4b1+4b2+5r0)/\sqrt{57}$ under the kept
inclusion, giving (1159.2) by the pure-state formula and
$F=(I_{\mathrm{plane}}+(\rho-Y)/\sqrt{2/3})/2$.
The flag reference has bright mass $10/29$ and zero rare mass.
The small eigenvalue/root argument used in Lemma 1157.1 gives, generally,

$$
\Delta\to\log(M/c^2),\quad
e_T\to\frac{2\beta}{\sqrt{M\alpha}},\quad
\Delta_T\to\log\frac{M}{M-\beta^2/\alpha}.
\tag{1159.5}
$$

For any kept $K'=\mathbb Ce_0\oplus L$ containing $u$, the same
block equation replaces $\beta^2/\alpha$ by
$\Gamma_L^2=\|\Pi_{AL}u\|^2$. Taking
$L=\operatorname{span}(u,A^{-1}u)$ gives $\Gamma_L=U$ and recovers
both limits. If $A\ge0$ and $u\in\operatorname{ran}A$, use $A^+u$:
for an inclusion $V$ of $L$, the range projector is
$AV(V^*A^2V)^+V^*A$. Every vector in the kernel of $V^*A^2V$ maps
under $V$ into $\ker A$ and is orthogonal to $u,Au$; it is an exact
null direction of the kept reference for all $t$. Restricting the root
block equation to the complementary support justifies the Moore--Penrose
formula without an ambient inverse or a logarithm on the kernel. $\square$

The precursor's actual score increases too; its limiting input/output
scores are $(8/3)/\log3$ and $(12/5)/\log(5/2)$, both below four.
Jensen gives $\Delta\ge\log(M/c^2)$ and
$\Delta_T\ge-\log(1-e_T^2/4)$. Its three-dimensional input and
keep-plus-flag output have the same dimension, unlike Theorem 1157.2.

## 1160. Antecedents, bibliography, independent checks and scope

At the fixed research pin, VI §§489–490 already preserve an actual signed
cut by adding reference resolvent directions. VI §§496–497 require a
reference-reducing corner; VI §498 gives a square-root-tail obstruction
for a different prescribed map with vanishing residual. VI §§504–505,510,
IX §§699,703,715 and XII §§921–930 retain explicit reference-root,
resolvent or corner hypotheses. XII §928 has a different isometric-decoder
rank quantifier. They retain their attribution and are not contradicted.
In (1159.3), the left Gram projection onto $r,e_0$ does not reduce the
reference: its weighted $\sigma$ tail is zero while its actual $Y$ tail
is $U^2/M$. Applying a reducing-corner identity there would violate its
hypothesis. The current result instead proves failure of the specific
original finite-$t$ top-$k$/source/positive-cut rule, at faithful retained
marginals, positive entropy and arbitrarily large occupied inputs.
No exhaustive external-priority claim is made.

The external ingredients and their precise uses are standard:

| Reference | Use here |
| --- | --- |
| G. Lindblad, “Completely positive maps and entropy inequalities,” *Communications in Mathematical Physics* 40 (1975), 147–151, [DOI 10.1007/BF01609396](https://doi.org/10.1007/BF01609396) | Finite CPTP relative-entropy data processing in Lemma 1156.1. |
| C. W. Helstrom, “Quantum detection and estimation theory,” *Journal of Statistical Physics* 1 (1969), 231–252, [DOI 10.1007/BF01007479](https://doi.org/10.1007/BF01007479) | The equal-prior binary-risk identity; the pure rank-two norm and simulation inequalities are explicitly proved here. |
| Finite spectral calculus, rank-one min–max interlacing, Schur complements and Lagrange interpolation | The elementary matrix steps displayed in §§1156–1159; these standard tools are not novelty claims. |

The two DOI bibliographic records were checked against Crossref at
publication. The supplied root research manuscripts are preserved unchanged
as [the full-rank proof](../../../replay/petz-singular-compression-1156/full-rank-source.txt)
and [rank-one source](../../../replay/petz-singular-compression-1156/rank-one-source.txt).
The independent publication owner rederived the physical tensor trace,
rank-one positive cut, finite singular spaces, moving-span limit, output
root/entropy, exact interpolation constant, quantified deficiency and
collective limits; its [combined audit](../../../replay/petz-singular-compression-1156/independent-appendix.txt)
preserves the audit-stage provenance.

The [CLI-brokered Pro rereview](../../../replay/petz-singular-compression-1156/pro-physical-review.txt)
and its [receipt](../../../replay/petz-singular-compression-1156/pro-physical-review-receipt.json)
checked the main physical chain after correcting an earlier interpretation
of the joint operator as environmental. Its suggestion of a second positive
spectator eigenvalue is not used: Lemma 1156.1 proves the opposite for a pure
source. Its isolated numerical output-entropy approximation is replaced by
the exact formula (1157.8), approximately $0.590516779595457$.
The later small-loss collective addendum is independently derived here;
the supplied rereview is not represented as reviewing that later addendum.
The earlier polar response was advisory and did not derive either obstruction.
Its conditioned Gram bound can be sharpened: fixing top left singulars gives
$G-JGJ=R-JRJ$, $0\le R\le s_{k+1}^2I$, so
$\|G-JGJ\|\le s_{k+1}^2$, without right-singular retention.
This does not remove the present unbounded likelihood conditioning.

Run the unchanged [standard-library exact replay](../../../replay/petz-singular-compression-1156/independent_exact_replay.py)
and [finite physical replay](../../../replay/petz-singular-compression-1156/full_rank_physical_replay.py)
with assertions enabled, using Python 3 and mpmath for the latter.
The [exact output](../../../replay/petz-singular-compression-1156/independent-replay-output.txt)
certifies the rational witness, Kraus completeness, every matrix-unit partial
trace, actual positive root, signed cut, null-support repair and rational
logarithm enclosures. The [physical output](../../../replay/petz-singular-compression-1156/full-rank-replay-output.txt)
uses 140–260 decimal digits and populates up to 5,260 ORIGINAL occupied
environmental modes on a 10,520-dimensional joint carrier. It computes the
actual finite singular/Helstrom coefficients before compression and then
recomputes the positive root and supported entropies. It obtains at
$k=256,n=5000,s=10^{-6},t=10^{-40}$ the residual gap
$0.07860788133826048\ldots$, actual losses
$0.6933974526089353\ldots$ and $0.5907685021278122\ldots$.
For the small-loss case with $t=10^{-60}$, $N=65536$, the evaluated
pure-comparison risk gap is $0.01343017943865734\ldots$, with analytic
risk-gap error at most $N(\sqrt p+p)<5.961\cdot10^{-8}$.
These are high-precision diagnostics, not interval-certified general
matrix theorems. Universal assertions and limits are proved above.
The [provenance manifest](../../../replay/petz-singular-compression-1156/provenance.json)
records exact input and replay hashes and distinguishes the supplied root
proof, independent CLI audit and Pro's limited review role.

The mathematical status is `repo-derived` ordinary proof. The reverse
lower bounds quantify over every common simulator of the prescribed output
experiment; they do not quantify over every original compression rule.
Proposition 1159.1 supplies an exact bounded alternative. No general
correlated-source $C(2)=6$, strict-above-six obstruction, Lean/kernel
acceptance or frozen coverage is asserted. Formalization of these exact
scoped statements remains pending. The existing [request #1751](https://github.com/the-omega-institute/trureturing-requests/issues/1751)
has an original uniform-coefficient target and later actual-compression
supplements. The binary small-loss [request #1152](https://github.com/the-omega-institute/trureturing-requests/issues/1152)
targets the distinct Gibbs family of I Theorem 89.1, including arbitrary
copywise caps and a collective decoder. The present prescribed-encoder
corollary is a related scoped formalization supplement; it neither replaces
that all-encoder theorem nor completes either request.

## 追加锚（本行以下为增补区）

## 1161. Actual Schur limits across distinct retained scales

This append uses Theory pin `2d094fc83ee81b573a4d462a0dea28b780aa6316`.
All spaces are finite, logs natural, and errors full trace norms. For a physical reference $\sigma$, write $Q=\operatorname{Tr}_E\sigma$, $P=\operatorname{Tr}_E\rho$, $Y=\sqrt\sigma(Q^{-1/2}PQ^{-1/2}\otimes I)\sqrt\sigma$, $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$ and $e=\|\rho-Y\|_1$. Singular source populations use their supports; references below are faithful. The [supplied derivation](../../../replay/petz-schur-1161/source.txt) is retained separately from these statements and proofs.

**Lemma 1161.1 (Finite root-diagonal certificate).** Suppose $[P,Q]=0$, and fix a common retained eigenbasis, with populations $p_i,q_i$. Put $Z=\sqrt\sigma$, let $\Pi$ pinch that basis, and define

$$
\Omega=\operatorname{diag}_i((p_i/q_i)Z_{ii}^2),\quad m=\operatorname{Tr}\Omega,\quad\eta=-\log m,\quad
\beta=\operatorname{Tr}(\rho-\Pi\rho)\log\sigma,\quad
\Gamma=\sum_i\operatorname{Tr}\rho_{ii}[2\log Z_{ii}-(\log\sigma)_{ii}].
$$

Then $0<m\le1$, $\Gamma\ge0$, and $\Delta_{\rm eff}:=D(\rho\Vert\Omega)=\Delta+\beta-\Gamma$. Moreover

$$
e\le\sqrt{2(\Delta_{\rm eff}-\eta)}+2\sqrt{1-e^{-\eta}},\qquad e^2\le6\Delta_{\rm eff}.
$$

Thus $\beta\le\Gamma$ is a finite physical coefficient-six sector. For $0\le\Delta_{\rm eff}\le1$, $e^2\le(6-\Delta_{\rm eff}/3)\Delta_{\rm eff}$.

Proof. Trace expansion gives the identity, since $\sum_ip_i\log(p_i/q_i)=D(P\Vert Q)$. Compression Jensen for $\log Z$ gives $\Gamma\ge0$. The amplitude $T=Z\operatorname{diag}_i\sqrt{p_i/q_i}$ has row Gram $Y$ and squared Hilbert–Schmidt norm one. Its diagonal truncation $T_0$ has row Gram $\Omega$, squared norm $m$, and $\langle T_0,T\rangle=m$. Vectorization therefore gives root fidelity $F(\Omega/m,Y)\ge\sqrt m$. Pinsker for $D(\rho\Vert\Omega/m)=\Delta_{\rm eff}-\eta$ and pure-state trace contraction give the two terms. Cauchy and $1-e^{-\eta}\le\eta$ give six. For a total budget $x\le1$, if $\eta\ge x/4$, use $1-e^{-\eta}\le\eta(1-\eta/3)$ to obtain $(6-4\eta/3)x\le(6-x/3)x$. Otherwise the squared sum divided by $x$ is at most $(\sqrt{3/2}+1)^2<17/3\le6-x/3$. The exponential inequality follows from its cubic Taylor lower bound on $[0,1]$. Zero populations remove the corresponding source blocks by positivity. $\square$

**Theorem 1161.2 (Physical multiscale Schur limit).** Fix $M=(M_{ij})>0$ on $\mathbb C^d\otimes E$, $a_i=\operatorname{Tr}M_{ii}$, $\operatorname{Tr}M_{ij}=0$ for $i\ne j$, and real $\alpha_1<\cdots<\alpha_d$. Set $D_t=\operatorname{diag}_i(t^{\alpha_i}I)$ and $\sigma_t=D_tMD_t/\operatorname{Tr}(D_tMD_t)$. Its actual marginal is $Q_t=\operatorname{diag}_i(a_it^{2\alpha_i})/\sum_ja_jt^{2\alpha_j}$. For every joint source of arbitrary rank with diagonal $P=\operatorname{diag}(p_i)$, including correlated mixed sources, write $M=L^*L$ for the upper block Cholesky factor with positive diagonal $L_{ii}=\sqrt{S_i}$. Then

$$
Y_t\longrightarrow Y=L\operatorname{diag}_i(p_i/a_i)L^*,\quad
\Delta_t\longrightarrow\Delta=D(\rho\Vert\Omega),\quad
\Omega=\operatorname{diag}_i(p_iS_i/a_i),\quad\eta=-\log\operatorname{Tr}\Omega,
$$

and $e=\|\rho-Y\|_1\le\sqrt{2(\Delta-\eta)}+2\sqrt{1-e^{-\eta}}$, $e^2\le6\Delta$, with $e^2\le(6-\Delta/3)\Delta$ on $[0,1]$. With $\gamma=\min_i(\alpha_{i+1}-\alpha_i)>0$, return errors are $O(t^\gamma)$ in trace norm and loss errors $O(t^\gamma(1+|\log t|))$, uniformly over these sources at fixed shape and dimension.

Proof. Set $H_t=\sqrt{D_tMD_t}D_t^{-1}$. Exactly $H_t^*H_t=M$, so $H_t$ is bounded; Hermiticity gives $(H_t)_{ij}=t^{\alpha_i-\alpha_j}(H_t)_{ji}^*$ for $i>j$. Its upper truncation has Gram $M+O(t^\gamma)$ and positive diagonal. Successive positive Schur pivots make the upper Cholesky map locally Lipschitz, hence $H_t=L+O(t^\gamma)$. The exact return is $H_t\operatorname{diag}(p_i/a_i)H_t^*$: reference normalization cancels against the actual $Q_t$.

For the logarithm put $A_t=\operatorname{diag}_i(t^{2\alpha_i}S_i)$ and $W_t=(D_t\operatorname{diag}_i\sqrt{S_i})^{-1}LD_t=I+O(t^\gamma)$; then $D_tMD_t=W_t^*A_tW_t$. Along $W_u=I+u(W_t-I)$, the derivative is $V^*M_u+M_uV$, $V=W_u^{-1}(W_t-I)$. In an eigenbasis of $M_u$, the log divided difference multiplied by either eigenvalue is at most $1+\log\kappa(M_u)$. Thus the Hilbert–Schmidt norm of the log derivative is at most $2(1+\log\kappa(M_u))\|V\|_2=O(t^\gamma(1+|\log t|))$. Integration proves $\log(D_tMD_t)=\operatorname{diag}_i(2\alpha_i\log t+\log S_i)+O(t^\gamma(1+|\log t|))$. Exact partial trace cancels all singular log terms in the loss. Apply the amplitude argument of Lemma 1161.1 to $L\operatorname{diag}\sqrt{p_i/a_i}$ and its diagonal truncation; their squared norms are $1,m$ and overlap $m$. This proves the inequalities and uniformity, including zero populations. $\square$

For varying sources in one fixed shape, $e_t\le\sqrt{6(\Delta_t+\varepsilon_t)}+O(t^\gamma)$ with $\varepsilon_t=Ct^\gamma(1+|\log t|)$. In particular six is an upper limiting score when $\varepsilon_t=o(\Delta_t)$. A positive limiting loss gives a strict gap: use the refinement for losses at most one and $e\le2$ above one. No uniform error constants for moving shapes are asserted.

## 1162. Coherent retained inputs in the qubit chart

Specialize to $M=(\begin{smallmatrix}A&B\\B^*&C\end{smallmatrix})>0$, $S=C-B^*A^{-1}B>0$, $a=\operatorname{Tr}A$, $c=\operatorname{Tr}C$, $\operatorname{Tr}B=0$, with exponents $0,1$. In the lower-factor convention

$$
H=\begin{pmatrix}\sqrt{A/a}&0\\B^*A^{-1/2}/\sqrt c&\sqrt{S/c}\end{pmatrix},\qquad Y=H^*(P\otimes I)H.
$$

The log/root calculations above also apply to coherent $P$: the true loss limit is $\operatorname{Tr}\rho\log\rho-\operatorname{Tr}P\log P-\operatorname{Tr}\rho\operatorname{diag}(\log(A/a),\log(S/c))$. The return error is $O(t)$ and the loss error $O(t(1+|\log t|))$ uniformly in the source. This does not identify the limiting Gibbs operator with a diagonal pinching.

**Theorem 1162.1 (Common normalized Schur conditional).** If $A/a=\tau$ and $S/c=s\tau$, with a faithful environmental density $\tau$ and $0<s\le1$, every source with actual retained marginal $P$ satisfies, writing $q=P_{rr}$ and $d_0=-q\log s$,

$$
\Delta=D(\rho\Vert P\otimes\tau)+d_0,\qquad
e\le\sqrt{2(\Delta-d_0)}+2\sqrt{1-e^{-d_0}}\le\sqrt{6\Delta}.
$$

The strict refinement of Theorem 1161.2 holds. This includes singular $P$ and requires neither a product source nor $[P,Q_t]=0$.

Proof. The entropy formula gives the identity on $\operatorname{supp}P\otimes E$, which contains $\operatorname{supp}\rho$. The unit row amplitudes $(I\otimes\sqrt\tau)\sqrt{P\otimes I}$ and $H^*\sqrt{P\otimes I}$ have overlap $p+q\sqrt s$: the extra bridge contribution is a retained offdiagonal entry times $\operatorname{Tr}B/\sqrt{ac}=0$. Weighted arithmetic–geometric mean gives $p+q\sqrt s\ge s^{q/2}$. Pinsker, vectorized pure-state contraction and the scalar argument above prove the bounds. For each fixed tensor power $N$, the two component bounds become $\sqrt{2N(\Delta-d_0)}$ and $2\sqrt{1-e^{-Nd_0}}$; the diagonal multiscale analogue uses $d_0=\eta$ and $\Omega/m$. $\square$

**Proposition 1162.2 (Retained-coherence debit).** More generally let $A/a=\tau_b$, $S/c=s\tau_r$, and $\rho_{ii}=p_i\eta_i$. For $p,q>0$ set $\chi=|P_{br}|/\sqrt{pq}$,

$$
g=H(P)-H(\rho)+pH(\eta_b)+qH(\eta_r),\qquad
d_0=pD(\eta_b\Vert\tau_b)+qD(\eta_r\Vert\tau_r)-q\log s.
$$

Then $\Delta=g+d_0$ and $e^2\le(6+4\chi)\Delta$. A zero population reduces to the diagonal case.

Proof. Matched-source XXI Lemma 1145.3 gives $\|\rho-Y_\eta\|_1\le\sqrt{2g}$. The real overlap of its unit amplitude with $H^*\sqrt{P\otimes I}$ is at least $p\operatorname{Tr}\sqrt{\eta_b}\sqrt{\tau_b}+q\sqrt s\operatorname{Tr}\sqrt{\eta_r}\sqrt{\tau_r}-|P_{br}|\|\sqrt{\eta_b}-\sqrt{\tau_b}\|_2\sqrt{1-s}$. The subtraction of $\sqrt{\tau_b}$ is exact by $\operatorname{Tr}B=0$. Spectral Jensen bounds the first two terms below by $e^{-d_0/2}$ and the squared Hilbert–Schmidt difference by $D(\eta_b\Vert\tau_b)$. Since $1-s\le-\log s$, the debit is at most $\chi\sqrt{pD(\eta_b\Vert\tau_b)(-q\log s)}\le\chi d_0/2$. Therefore root fidelity is at least $\max(0,e^{-d_0/2}-\chi d_0/2)$, and $1-F^2\le\min(1,(1+\chi)d_0)$. Triangle and Cauchy give the coefficient $2+4(1+\chi)$. $\square$

## 1163. A bounded-source-rank physical record for one test

**Theorem 1163.1 (One-sided keep-and-flag compression).** In the qubit chart with diagonal $P$, let $\operatorname{rank}\rho\le r$ and $0<\tau_0<1$. There is an environmental CPTP keep-and-flag map with output dimension at most $3r+3/\tau_0+1$. It preserves the retained source and reference marginals exactly, so its actual recomputed loss satisfies $\Delta_{T,t}\le\Delta_t$ for every $t>0$. At fixed shape and source its actual limiting residual satisfies

$$
e_T\ge e-8\sqrt{\frac{\Delta+\log r}{\log(1/\tau_0)}}.
$$

For $\Delta\ge\delta>0$, the additive error divided by $\sqrt\Delta$ is at most $8\sqrt{(1+\log r/\delta)/\log(1/\tau_0)}$. For a pure source the $\log r$ term vanishes. This is preservation of a possibly changed test, without decoder equivalence.

Proof. Let $F$ be the positive projection of $\rho-Y$. Its rank is at most $r$, since any larger positive subspace meets $\ker\rho$. For an orthonormal basis $f_\ell$ of its range, keep in $K\subset E$: the at most $2r$ environmental source coefficients; $A^{-1/2}(f_\ell)_b$; the eigenvectors of $A/a$ and $S/c$ of eigenvalue at least $\tau_0$; and $A^{-1}Bv$ for each such $S/c$ eigenvector. The last three lists contribute at most $r+3/\tau_0$. Keep $K$ and trace its complement into one orthogonal flag (omit an empty flag). This is CPTP; partial trace preserves both stated marginals, and entropy data processing proves the finite-$t$ loss inequality.

For the inclusion $\iota:K\to E$ set $A_K=\iota^*A\iota$, $B_K=\iota^*B\iota$, $C_K=\iota^*C\iota$, $S_K=C_K-B_K^*A_K^{-1}B_K$, $V_A=A^{1/2}\iota A_K^{-1/2}$ and $V_S=S^{1/2}\iota S_K^{-1/2}$. Exactly

$$
S_K=\iota^*S\iota+\iota^*B^*A^{-1/2}(I-V_AV_A^*)A^{-1/2}B\iota.
$$

Thus $V_A$ is isometric and $V_S$ contractive. $V=V_A\oplus V_S$ fixes the kept spectral heads: the extra inverse directions annihilate the Schur defect on every $S$ head. The included $A^{-1/2}(f_\ell)_b$ ensures $V_AV_A^*(f_\ell)_b=(f_\ell)_b$. If $T=\sqrt{P\otimes I}H$ and $T_K$ is formed from the actual compressed pivots using the original global $a,c$, direct multiplication gives $T_KV^*f_\ell=\iota_{\rm joint}^*Tf_\ell$. Consequently the output effect $V^*FV$, zero on the flag, has benchmark expectation at most $\operatorname{Tr}FY$.

Let $E_h$ be the bright $A/a$ and rare $S/c$ head projection. The exact entropy identity gives $w=\operatorname{Tr}\rho(I-E_h)\le[\Delta+H(\rho)-H(P)]/\log(1/\tau_0)\le(\Delta+\log r)/\log(1/\tau_0)$. Since $V\iota_{\rm joint}^*$ is contractive and fixes the heads, its action on $\sqrt\rho$ changes that amplitude by at most $2\sqrt w$ in Hilbert–Schmidt norm and its Gram by at most $4\sqrt w$ in trace norm. Helstrom's full-norm formula doubles the test error, giving eight. All kept pivots are positive and are rooted after actual reference compression. Generally $\operatorname{Tr}B_K\ne0$: the physical flag carries the compensating trace, so the global $Q_t$ and the global denominators remain exact. $\square$

## 1164. A directed physical Gibbs-affinity obstruction and scope

**Proposition 1164.1 (The normalized Gibbs shortcut fails).** In the qubit chart take $a=c=1$,

$$
A=\operatorname{diag}(21/25,4/25),\quad S=\operatorname{diag}(1/50,12/25),\quad U=\operatorname{diag}(\sqrt{2/25},-\sqrt{21/50}),\quad B=A^{1/2}U,\quad C=S+U^*U,
\quad P=\begin{pmatrix}1/5&19/50\\19/50&4/5\end{pmatrix}.
$$

For $\rho=P\otimes|0\rangle\langle0|$ the reference is faithful at every $t>0$, $Q_t=\operatorname{diag}(1,t^2)/(1+t^2)$, and the limiting Gibbs operator $\Omega_G=\exp(\log(P\otimes I)+\operatorname{diag}(\log A,\log S))$ has $m=\operatorname{Tr}\Omega_G\in(0.494,0.496)$ and unnormalized root fidelity $f=\|\sqrt{\Omega_G}\sqrt Y\|_1\in(0.465,0.467)$, with $m-f>0.028$. Hence $F(\Omega_G/m,Y)<\sqrt m$.

Proof. Exactly $\operatorname{Tr}B=\sqrt{42}/25-\sqrt{42}/25=0$, $\operatorname{Tr}C=1$ and $\det P=39/2500>0$; $A,S>0$ imply $M>0$. The two environmental flags split $\Omega_G,Y$ into positive retained $2\times2$ blocks. In each block the unnormalized fidelity is $\sqrt{\operatorname{Tr}(\Omega_iY_i)+2\sqrt{\det\Omega_i\det Y_i}}$; sum these two values. The [independent rational certificate](../../../replay/petz-schur-1161/independent_interval.py) evaluates matrix Mercator and Taylor series with explicit remainders and dyadic outward rounding, proving the stated strict intervals. The [supplied Arb certificate](../../../replay/petz-schur-1161/check_gibbs_bridge.py) independently encloses the same values. Both also certify a second physical fixture with limiting product-source loss in $(0.434,0.435)$ and $m-f>0.043$, specified in the linked derivation. Strict separation persists for sufficiently small finite $t$ by the actual log/root limits. This refutes that sufficient affinity comparison, not coefficient six. $\square$

At the fixed pin, XXI §1145 already supplies finite controlled-reference six for arbitrary correlated mixed sources; XXII §1147 supplies conditional-commutation and tensor receiver bounds. VI §§489–490 already use actual signed cuts and source-rank bounds, and XXII §1159.2 supplies inverse-direction repair. The new compression uses Schur heads and a contracted test, so it neither invokes decoder equivalence nor contradicts the prescribed-rule obstruction in §§1156–1159 or XII §928. XII §§918–924,926,929–931 have different bounded-reference-main and sector hypotheses; XII §913 controls a partition gap, not the failed affinity comparison. The finite certificate extends XVII §1039.2's pinching interaction by the explicit Jensen defect $\Gamma$; its aligned block-diagonal-source specialization already has a stronger coefficient-four bound from XVII §1032.4 by orthogonal mixing. Standard ingredients here are finite spectral calculus, Cholesky/Schur complements, Pinsker, purification fidelity and CPTP data processing; no external-priority claim is made.

The root research author supplied the [frozen derivation](../../../replay/petz-schur-1161/source.txt) and Arb fixtures. The publication owner independently checked the algebra, limits, constants, supports and antecedents, supplied the rational interval and finite physical replays, and clarified the global flag normalization and error scale. The [Pro response](../../../replay/petz-schur-1161/pro-answer.txt) independently proposes a different rational complex counterexample, explicitly without interval certification; it is advisory and is not represented as auditing the other results. Run `python3 -B independent_interval.py` (standard library), `python3 -B physical_replay.py` (mpmath), and `python3 -B check_gibbs_bridge.py` (python-flint), with assertions enabled. The saved physical output checks complex correlated mixed sources, three scales, a zero retained population, coherent overlap and an actual compressed reference; these finite numerical checks supplement the analytic proofs. [Provenance and hashes](../../../replay/petz-schur-1161/provenance.json) distinguish these roles. This is `repo-derived` ordinary proof; Lean/kernel acceptance and frozen coverage remain pending. The scoped supplements belong to existing requests #1751 and #1152 without replacing their original targets. No unrestricted $C(2)=6$ or general decoder claim is asserted.

## 追加锚（本行以下为增补区）

## 1165. A strict chart-wide improvement for diagonal qubit marginals

The qubit Schur log/root limit itself already appears, with the retained orientation reversed and arbitrary joint sources, in XX Lemma 1117.1. Theorem 1161.2 supplies the distinct-scale extension; its diagonal-source estimate and the following stronger chart-wide bound are separate assertions. The [late supplied addendum](../../../replay/petz-schur-1161/source-addendum.txt) is preserved byte for byte with its extraction provenance.

**Theorem 1165.1 (Uniform sub-six bound in the diagonal-marginal chart).** In the fixed qubit chart of §1162 with $P=\operatorname{diag}(p,q)$ and arbitrary joint source, let $\ell(p,q)=(p-q)/(\log p-\log q)$, with $\ell(p,p)=p$ and continuous zero-population value zero. The actual limiting loss and full residual obey

$$
e^2\le[4\ell(p,q)+2p+4q]\Delta\le\frac{43}{8}\Delta.
$$

Proof. Let $g=D(\rho\Vert\Pi\rho)$, $D_b=D(\rho_{bb}/p\Vert A/a)$ and $D_r=D(\rho_{rr}/q\Vert S/c)$, the latter with an unnormalized second argument. Exactly $\Delta=g+pD_b+qD_r$, with all terms nonnegative. Write $X=\rho_{br}$ and $x=\|X\|_1$. A retained-controlled environmental unitary from the polar decomposition of $X$, then actual partial trace, sends $\rho,\Pi\rho$ to $\left(\begin{smallmatrix}p&x\\x&q\end{smallmatrix}\right),\operatorname{diag}(p,q)$. Data processing bounds $g$ below by their relative entropy. Its derivative with respect to $x^2$ is $\log((1+v)/(1-v))/v$, $v=\sqrt{(p-q)^2+4x^2}$; the positive atanh series makes this increasing and its value at zero is $1/\ell(p,q)$. Hence $\|\rho-\Pi\rho\|_1=2x\le\sqrt{4\ell g}$. The bright branch of the actual return has mass $p$ and normalized state $|b\rangle\langle b|\otimes A/a$, costing at most $p\sqrt{2D_b}$. The rare branch has mass $q$ and unit column amplitude $(A^{-1/2}B/\sqrt c,\sqrt{S/c})^{\mathsf t}$. Its overlap with $(0,\sqrt{\rho_{rr}/q})^{\mathsf t}$ is at least $e^{-D_r/2}$ by spectral Jensen, so its trace cost is at most $2q\sqrt{D_r}$. Triangle and Cauchy give the first coefficient. Zero populations follow directly from their single branch or by continuity. For $u=q-p$, that coefficient is $3+u+2u/\operatorname{atanh}u$. It is at most five for $u<0$. For $0\le u<1$, the termwise inequality $3^n\ge2n+1$ gives $\operatorname{atanh}(u)/u\ge(1-u^2/3)^{-1}$, hence the coefficient is at most $5+u-2u^2/3\le43/8$. $\square$

For comparison, the addendum gives a particularly simple actual realization of the lower value $4(9/10+4/(5\log9))=5.0563827626\ldots>5$: set $p=1/10$, $q=9/10$, $A=\operatorname{diag}(1-\epsilon,\epsilon)$, $T=\operatorname{diag}(\epsilon,1-\epsilon)$, $S=(1-u)T$, $U=\sqrt u|0\rangle\langle1|$, $B=\sqrt A U$, $C=S+U^*U$, and source diagonal blocks $pA,qT$ with offdiagonal $-\kappa\sqrt u|0\rangle\langle1|$. It is faithful at sufficiently small positive $u$. For $w=1-\epsilon$, direct two-state entropy expansion gives $\Delta/u\to\kappa^2/(w\ell)+q$, while the opposing actual coherences give $e/\sqrt u\to2(\kappa+q\sqrt w)$. Choosing $\kappa=\ell\sqrt w$ yields $4w(\ell+q)$. Take the physical retained collapse first at each fixed $u,\epsilon$, then $u\downarrow0$ and $\epsilon\downarrow0$. The strict sign follows from $\exp(16/7)>9$, already certified by its rational Taylor polynomial through degree six. This coefficient value has the antecedent XVII Theorem 1043.1; this explicit fixture and limit order are a replay, not a new lower bound or sharpness claim. The [independent physical and rational replay](../../../replay/petz-schur-1161/diagonal_chart_replay.py) checks the fixture and strict rational sign. The new upper bound covers the entire fixed-profile diagonal-marginal qubit limit, beyond that antecedent's differential regime. It does not cover arbitrary coherent retained $P$ or uncontrolled moving shapes, and does not change the pending formalization status above.

## 追加锚（本行以下为增补区）

## 1166. Exact small-loss allocation in an ordered Schur hierarchy

This append keeps §§1161–1165 unchanged. Use Theorem 1161.2 with a fixed finite environment and strictly ordered real exponents. Normalize Cholesky column $j$ by $\sqrt{a_j}$: its diagonal block is $\sqrt{(1-u_j)T_j}$, where $T_j>0$, $\operatorname{Tr}T_j=1$, and $u_j=\sum_{i<j}\|U_{ij}\|_2^2<1$. Denote the resulting unit column by $V_j$. For every joint density $\rho$ with actual marginal $P=\operatorname{diag}(p_i)$,

$$
Y=\sum_jp_jV_jV_j^\dagger,\qquad X=\operatorname{diag}_i(p_iT_i),\qquad
\Delta=D(\rho\Vert X)+\delta,\quad
\delta=-\sum_ip_i\log(1-u_i),\quad e=\|\rho-Y\|_1.
$$

These are the actual return and loss limits, not substitutes for finite-$t$ values. The list $p$ is ordered in the reference scale basis; zero populations are allowed. Logarithms are natural, the norm is full, and the logarithmic mean $\ell$ has its continuous values $\ell(x,x)=x$, $\ell(x,0)=\ell(0,y)=0$.

**Theorem 1166.1 (Sharp fixed-marginal allocation coefficient).** Let $\mathcal F(p)$ consist of nonnegative $x_{ij},y_{ij}$, $i<j$, satisfying $\sum_{j>i}x_{ij}+\sum_{k<i}y_{ki}\le p_i$. Put

$$
C(p)=\max_{\mathcal F(p)}
\left\{2+\sum_{i<j}\bigl[-2x_{ij}+2y_{ij}+4\ell(x_{ij},y_{ij})\bigr]\right\}.
$$

Uniformly in all finite dimensions, source ranks and profiles in this limiting model,

$$
e\le\sqrt{C(p)\Delta}+4\Delta.
$$

For every fixed ordered $p$ and every fixed strictly ordered exponent list, $C(p)$ is the exact leading small-loss coefficient: $\lim_{\varepsilon\downarrow0}\sup_{0<\Delta\le\varepsilon}e^2/\Delta=C(p)$, where the supremum ranges over these physical Schur-limit data with exact $P$. Sharpness does not mean attainment at one immutable profile or in every fixed environmental dimension.

Proof of the upper bound. For one ambient Hermitian contraction $M$, set $x_{ij}=p_i\operatorname{Tr}T_iM_{ij}M_{ji}$ and $y_{ij}=p_j\operatorname{Tr}T_jM_{ji}M_{ij}$. The diagonal blocks of $M^2\le I$ prove feasibility. Compress $M$ to $\operatorname{supp}X$ only inside $f(s)=\log\operatorname{Tr}\exp(\log X+sM)$. Positivity of $\rho$ places it on that support. In block spectral bases the BKM Hessian $W=f''(0)$ is bounded by

$$
W\le1-\sum_{i<j}(x_{ij}+y_{ij})+2\sum_{i<j}\ell(x_{ij},y_{ij}).
$$

Indeed diagonal contributions use $\ell(v,w)\le(v+w)/2$, and weighted Hölder at each exponent in $\ell(v,w)=\int_0^1v^rw^{1-r}\,dr$ bounds each cross pair by $2\ell(x_{ij},y_{ij})$. Subtracting the squared mean only decreases the variance. A zero population gives no off-support Hessian term, while the full ambient contraction still charges the corresponding positive vertex's budget.

For $Z(s)=\operatorname{Tr}e^{\log X+sM}$, the $j$th Duhamel derivative is $j!$ times a simplex integral of traces with $j$ copies of $M$. Schatten Hölder bounds each integrand by $Z(s)$; the simplex volume is $1/j!$. Thus $|Z^{(j)}/Z|\le1$ for $j=1,2,3$, and $|f'''|\le6$, independently of spectra and dimension. Gibbs variational duality gives $\operatorname{Tr}M(\rho-X)\le D(\rho\Vert X)/s+sW/2+s^2$ for $s>0$.

For column $j$, its upper Gram and removed diagonal mass cost at most $2p_ju_j$ in trace norm. The cross term with its diagonal part costs at most $2\sqrt{p_ju_j}\sqrt{\sum_{i<j}y_{ij}}$ in pairing with the same $M$, by direct-sum Hilbert–Schmidt Cauchy–Schwarz and $\sqrt{1-u_j}\le1$. Young's inequality and $\sum p_ju_j\le\delta$ give

$$
\operatorname{Tr}M(\rho-Y)\le\frac{\Delta}{s}
+s\left(\frac W2+\sum y_{ij}\right)+2\Delta+s^2.
$$

The allocation objective bounds $2W+4\sum y_{ij}$. Its maximum exists by compactness and continuity, and $C(p)\ge2$ by the zero allocation. Choose $s=2\sqrt{\Delta/C(p)}$; the remainder is $(2+4/C(p))\Delta\le4\Delta$. At $\Delta=0$ let $s\downarrow0$. Supremizing over the full ambient $M$ proves the bound; sharpness is proved next. $\square$

## 1167. An explicit physical realization of every feasible allocation

**Lemma 1167.1 (Common-label Cholesky realization).** Every feasible allocation in Theorem 1166.1 is realized as a spectral-profile limit of the following actual physical families. The source has exact $P$; the reference has exact $Q_t$ separately. When all $p_i>0$, the source and reference can both be faithful at finite positive parameters.

Proof. Give each edge $i<j$ two globally distinct environmental labels $a_{ij},b_{ij}$, and each vertex two further distinct signed labels. A common environment of dimension $d(d+1)$ suffices. For $p_i>0$, put $T_i$ mass $x_{ij}/p_i$ at outgoing $a_{ij}$, mass $y_{ki}/p_i$ at incoming $b_{ki}$, and split its leftover mass equally on its two signed labels. For $p_i=0$ choose any faithful density, for example uniform. Mix the limiting diagonal densities with an arbitrarily small positive uniform density. This keeps the signed weights equal at positive vertices.

Let $M$ swap joint coordinates $(i,a_{ij})$ and $(j,b_{ij})$ for every edge and act with opposite unit signs on each vertex's signed pair. It vanishes elsewhere. These orthogonal sectors make it a contraction with zero $X$-mean. At a fixed positive profile write $X_{ij}=p_iT_i(a_{ij})$, $Y_{ij}=p_jb_{ij}^{\,0}$, $b_{ij}^{\,0}=T_j(b_{ij})$, and let $m_{\rm sign}$ be the total $X$ mass on signed labels. Then

$$
W=m_{\rm sign}+2\sum_{i<j}\ell(X_{ij},Y_{ij}),\qquad
\rho_h=X+h\mathcal T_X(M),\quad
\mathcal T_X(M)=\int_0^1X^rMX^{1-r}\,dr.
$$

Define $\mathcal T_X$ on the support with zero extension. Its partial trace vanishes: each edge uses different environmental ket and bra labels, while each signed pair cancels at its own vertex. Thus $\operatorname{Tr}_E\rho_h=P$ exactly. It is faithful on $\operatorname{supp}P\otimes E$ for $h<1$ and $h^2\ell(X_{ij},Y_{ij})^2<X_{ij}Y_{ij}$ on positive endpoint pairs. If an endpoint population vanishes its edge tangent is zero.

Set $U_{ij}=-h\sqrt{b_{ij}^{\,0}}|a_{ij}\rangle\langle b_{ij}|$, $u_j=h^2\sum_{i<j}b_{ij}^{\,0}<1$, and $(L_h)_{jj}=\sqrt{(1-u_j)T_j}$. Its columns have squared norm one. For $i<j$, the diagonal-edge term in $(L_h^\dagger L_h)_{ij}$ has trace zero, and products of two edges in a shared row vanish because their output labels differ. Hence

$$
\operatorname{Tr}_E(L_h^\dagger L_h)=I_d,\quad
\sigma_{t,h}=\frac{D_tL_h^\dagger L_hD_t}{\sum_it^{2\alpha_i}}>0,\quad
Q_t=\frac{\operatorname{diag}(t^{2\alpha_i})}{\sum_it^{2\alpha_i}}.
$$

The return is the distinct row Gram $Y_h=L_h(P\otimes I)L_h^\dagger$. Its retained masses are

$$
\pi_i=p_i(1-u_i)+\sum_{j>i}p_j\|U_{ij}\|_2^2,
$$

and need not equal $p_i$. For example $P=(0,1)$, $A=T=I/2$, $S=3I/8$, $U=|0\rangle\langle1|/2$ give $\operatorname{Tr}_E L^\dagger L=I$, source marginal $(0,1)$ and return marginal $(1/4,3/4)$. Requiring the return marginal to equal $P$ would impose an extraneous acyclic-flow conservation law, not a constraint on the physical source or reference.

At the fixed positive profile, entropy differentiation gives $D(\rho_h\Vert X)=h^2W/2+O(h^3)$. With $y_0=\sum Y_{ij}$, $\delta/h^2\to y_0$ and $\operatorname{Tr}M(Y_h-X)=-2hy_0+O(h^3)$. Consequently

$$
\liminf_{h\downarrow0}\frac{e_h^2}{\Delta_h}
\ge\frac{(W+2y_0)^2}{W/2+y_0}=2W+4y_0
$$

when the denominator is positive. As positive mixing decreases to zero, $m_{\rm sign}\to1-\sum(x+y)$, so this coefficient tends to the allocation objective. A maximizing allocation has value at least two, ensuring positive quadratic cost at sufficiently close profiles. This proves the sharpness in Theorem 1166.1, including zero populations. For $d=1$ use the two balanced signed labels; the coefficient is two.

The order is fixed positive profile, $h\downarrow0$, then improved profile approximation. For each chosen profile and nonzero $h$, choose finite $t>0$ last using Theorem 1161.2, with loss error $o(h^2)$ and return error $o(h)$ along a diagonal sequence. Both exact marginals persist. No uniform spectral-floor cutoff or uniform finite-$t$ rate is used. $\square$

**Corollary 1167.2 (Qubit specialization and universal small-loss constant).** For $p+q=1$,

$$
C(p,q)=
\begin{cases}4(q+\ell(p,q)),&p\le q,\\2+4q,&p\ge q,\end{cases}
\qquad
C_*=\sup_{d,p}C(p)=\max_{1/2\le q\le1}4(q+\ell(1-q,q)).
$$

The maximum is unique at $q_*=0.9092575396390786\ldots$, with $C_*=5.0576914761748764\ldots$. Endpoint coefficients are $C(1,0)=2$ and $C(0,1)=4$.

Proof. For one edge the objective increases with $y$, so take $y=q$. Strict concavity of $\ell(x,q)$ and $\partial_x\ell(q,q)=1/2$ give $x=\min(p,q)$. In any dimension weighted Hölder gives $\sum\ell(x,y)\le\ell(X_0,Y_0)$, where $X_0=\sum x$, $Y_0=\sum y$ and $X_0+Y_0\le1$. Homogeneity reduces the upper maximum to the boundary expression in the statement or the value two. The $q<1/2$ boundary is at most four. Strict concavity of $\ell(1-q,q)$ gives a unique maximizing derivative zero above $1/2$; in $z=2q-1$ the expression is $2+2z+2z/\operatorname{atanh}z$. Lemma 1167.1 realizes the qubit allocations and therefore the universal supremum. Supported endpoints are legitimate; full-joint faithful sources are asserted only for positive retained populations. The numerical values are directed evaluations of the exact scalar maximum. The older above-five lower value in XVII Theorem 1043.1 and §1165 is an antecedent, not a new lower-bound claim here. $\square$

## 1168. Fixed-weight equality, uniform retained weights, and an all-loss gap

**Proposition 1168.1 (Exact equality test and uniform specialization).** Put $r=(1-q_*)/q_*$. For any ordered probability list, $C(p)=C_*$ if and only if nonnegative $z_{ij}$, $i<j$, satisfy

$$
r\sum_{j>i}z_{ij}+\sum_{k<i}z_{ki}=p_i\quad\text{for all }i.
$$

An exact one-dimensional feasibility recursion starts at $[l,h]=[0,0]$. At vertex $i$ replace this interval by

$$
\left[g_i(\operatorname{clamp}(p_i,l,h)),\,h+p_i/r\right],
\qquad g_i(A)=\max\{A-p_i,(p_i-A)/r\}.
$$

Feasibility is equivalent to zero belonging to the final interval. For uniform weights and $d\ge2$, with $q_d=\min(q_*,1-1/d)$,

$$
C(1/d,\ldots,1/d)=4\bigl(q_d+\ell(1-q_d,q_d)\bigr).
$$

Separately $C((1))=2$. At uniform retained weights the universal coefficient is reached exactly for integer $d\ge12$.

Proof. Equality in the aggregate bound requires full budget use since $C_*>2$, the unique aggregate ratio $(1-q_*,q_*)$, and equality in Hölder. At an interior integration exponent the latter forces $x_{ij}=r y_{ij}$ on every edge, including simultaneous zero entries. Saturation of all vertex budgets gives the displayed flow equations with $z=y$; conversely they give equality. Their sum already implies $\sum z=q_*$.

At vertex $i$ let $A$ be outstanding $y$-mass from earlier vertices. Consume $y\in[0,\min(A,p_i)]$ and make $(p_i-y)/r$ available for later vertices. Every earlier vertex can send to the present one, so only the total $A$ matters. The new total is $A+p_i/r-(1+1/r)y$. Its image over the convex feasible $(A,y)$ set is an interval: its minimum is the stated clamped V-shaped function and its maximum is $h+p_i/r$. Finishing at zero accounts for all edges, including the last vertex. A zero population leaves the interval unchanged.

For uniform weights $Y_0\le1-1/d$. At fixed $Y_0$, the aggregate objective is maximized at $X_0=\min(Y_0,1-Y_0)$, giving $2+4Y_0$ below $1/2$ and $4(Y_0+\ell(1-Y_0,Y_0))$ above it. For $q_d=1-1/d$, the star allocation $x_{1j}=1/[d(d-1)]$, $y_{1j}=1/d$ attains the bound. If $q_d=q_*$, after vertex one the available total is $m/r$, $m=1/d$. The upper endpoint stays at least $m$; the lower decreases by $m$ until it becomes zero. Final feasibility is exactly $d-1\ge1/r$, or $1-1/d\ge q_*$. Directed signs for the scalar derivative give $S'(10/11)>0$ and $S'(11/12)<0$, so $10/11<q_*<11/12$. Thus the threshold is twelve. The separate $d=1$ value cannot be obtained by substituting into the displayed $d\ge2$ formula. $\square$

**Corollary 1168.2 (Dimension-independent strict all-loss gap).** Throughout the limiting model, for every finite $d$, ordered $p$, source rank and spectrum,

$$
e^2\le(6-1/3072)\Delta.
$$

Proof. The scalar series comparison $\operatorname{atanh}(z)/z\ge(1-z^2/3)^{-1}$ follows from $3^n\ge2n+1$ and gives $C_*\le16/3$. If $0<\Delta\le1/1024$, Theorem 1166.1 gives $e/\sqrt\Delta\le\sqrt{16/3}+1/8<39/16$, whose square is less than $6-1/3072$. For $1/1024\le\Delta\le1$ apply the unchanged refinement $e^2\le(6-\Delta/3)\Delta$ of Theorem 1161.2; above one use $e\le2$. The zero case was already proved. This holds uniformly over limiting shapes; transfer to finite moving inputs requires return error $o(\sqrt{\Delta_t})$ and loss error $o(\Delta_t)$. $\square$

## 1169. Critical-window decisions with the attaining qubit observable

Use the four-dimensional qubit family in Lemma 1167.1 specialized as follows. Fix positive diagonal densities $A,T$, $a=A_{00}$, $b=T_{11}$, $A_{22}=A_{33}$ and $0<p,q<1$. Let $M$ swap $(b,0),(r,1)$ and have bright signs $+1,-1$ on environmental labels $2,3$, vanishing elsewhere. Set $\rho_h=X+h\mathcal T_X(M)$ and $U=-h\sqrt b|0\rangle\langle1|$. Define

$$
x=pa,\quad y=qb,\quad v=p(1-a-A_{11})+2\ell(x,y),\quad
\alpha=v/2+y,\quad w=p(1-A_{11})+y.
$$

Then $\Delta(h)=\alpha h^2+O(h^3)$. These fixed positive profiles approach the qubit optima of Corollary 1167.2 by $b\to1$, $A_{11}\to0$, $a\to\min(1,q/p)$ with equal remaining bright weights.

**Theorem 1169.1 (Measured and equal-active collective risks).** At a fixed faithful profile, if $h\downarrow0$ and integer $N$ satisfy $N\Delta(h)\to\lambda\in(0,\infty)$, the optimal equal-prior likelihood test of the repeated three-outcome spectral measurement of $M$ has limiting risk

$$
\Phi\!\left(-\frac12\sqrt{\lambda I_M/\alpha}\right),
\qquad I_M=4\alpha^2/w.
$$

After this limit, the attaining profile approximation gives $I_M/\alpha\to C(p,q)$. If $p\ge q>0$ and $a=qb/p$, so the active masses satisfy $x=y$, the optimal collective quantum risk itself tends to

$$
\Phi\!\left(-\frac12\sqrt{\lambda I_{\rm full}/\alpha}\right),
\qquad I_{\rm full}=8x+p(1-a-A_{11}).
$$

In its subsequent attaining profile limit $I_{\rm full}/\alpha\to(1+6q)/(1/2+q)$, equal to four at $p=q$. Equal active masses do not require equal retained populations.

Proof. Under $X$ the measured baseline is $(w/2,w/2,1-w)>0$. The source and return probability derivatives are $(v/2,-v/2,0)$ and $(-y,y,0)$, respectively. Their difference is $(\alpha,-\alpha,0)$, giving $I_M$. The per-copy log likelihood has means $\pm h^2I_M/2+O(h^3)$ and variances $h^2I_M+O(h^3)$ under the two hypotheses. Its absolute size is $O(h)$, so the triangular-array Lindeberg condition holds. Since $Nh^2\to\lambda/\alpha$, the sum has normal limiting means $\pm\lambda I_M/(2\alpha)$ and variance $\lambda I_M/\alpha$. Threshold zero gives the stated risk; the limiting normal has no atom there. This establishes optimality for this specified measured experiment.

When $x=y$, $X,\rho_h$ are diagonal in the coupled-pair symmetric/antisymmetric basis and the untouched coordinate basis. The linear tangent of $Y_h$ is diagonal there too. Pinch its remaining $O(h^2)$ offdiagonal to $\overline Y_h$. A fixed positive spectral floor and Taylor expansion in the first relative-entropy argument give $D(Y_h\Vert\overline Y_h)=O(h^4)$; the first derivative vanishes by the zero trace of their difference. Hence $\|Y_h^{\otimes N}-\overline Y_h^{\otimes N}\|_1\le\sqrt{2ND(Y_h\Vert\overline Y_h)}=o(1)$. The commuting pair's optimal quantum risk is its common-eigenbasis likelihood risk. The coupled baseline weights $x,x$ have derivative differences $2x,-2x$, and the two signed bright entries each contribute their baseline mass to the information; all others have zero first derivative. This gives $I_{\rm full}$ and the same normal calculation. Taking $b\to1$, $a\to q/p$, $A_{11}\to0$ gives the stated ratio.

For actual finite-$t$ sources and returns, choose $t$ separately after each fixed profile and $h$, with return error $o(h^2)$ and loss error $o(h^2)$. Tensor telescoping over $N=O(h^{-2})$ changes either experiment by $o(1)$. The exact source $P$ and reference $Q_t$ are retained. No collective-optimality assertion for unequal active masses is made in this theorem; the next theorem treats a different, two-coordinate family. $\square$

## 1170. Unequal active masses: a thermal Helstrom transfer

For this theorem omit the signed source tangent and use only the swap on $(b,0),(r,1)$, with a two-dimensional environment. Fix $0<p<q<1$ and faithful diagonal $A,T$ such that $x=pa<y=qb$, where $a=A_{00}$, $b=T_{11}$. Keep the same physical $U=-h\sqrt b|0\rangle\langle1|$, $S=(1-h^2b)T$, $B=\sqrt A U$, $C=S+U^\dagger U$. The source is $X$ plus coupled coherence $h\ell(x,y)$. Put $w=x+y$, $\beta=y-x$, $\alpha=\ell(x,y)+y$.

**Theorem 1170.1 (Thermal risk and common reverse deficiency for this physical pair).** At this fixed profile, $\Delta(h)=\alpha h^2+O(h^3)$ and $e_h^2/\Delta(h)\to4\alpha$. If $N\Delta(h)\to\lambda\in(0,\infty)$, the optimal equal-prior collective risk tends to

$$
\frac12-\frac14\|\theta_s-D(d)\theta_sD(d)^\dagger\|_1,\quad
\theta_s=(1-s)\sum_{k\ge0}s^k|k\rangle\langle k|,\quad
s=x/y,\quad d=\sqrt{\lambda\alpha/\beta}.
$$

Here $D$ is coherent-amplitude Weyl displacement. This risk is strictly below the midpoint position risk $\Phi(-\sqrt{\lambda\alpha/w})$, which is also the limit from repeated swap measurement. The infimum, over one common collective CPTP decoder observing only the original retained systems, of the maximum per-hypothesis half-trace reconstruction error tends to the displayed oscillator norm divided by four.

Proof. The two coupled source eigenvalues give $D(\rho_h\Vert X)=h^2\ell(x,y)+O(h^4)$, and the Schur debit is $yh^2+O(h^4)$. The return coherence is $-hy\sqrt{1-h^2b}$; all diagonal changes are $O(h^2)$. Thus $(\rho_h-Y_h)/h$ tends to $\alpha$ times the swap, proving the exact trace coefficient. As $a,b\to1$ after the fixed-profile limit, it approaches the sharp value $4(\ell(p,q)+q)$.

Replace $Y_h$ by its common-baseline linear comparator $X-hyM$, with $M$ the coupled swap. A fixed positive spectral floor makes the one-copy relative entropy $O(h^4)$ and the product trace error $O(\sqrt N h^2)=o(1)$. The pair splits into the coupled block of common mass $w$ and identical untouched lines. Observing these block labels preserves both states. Conditional on the active positions, $m\sim\operatorname{Bin}(N,w)$ qubits have diagonal $(y/w,x/w)$ and offdiagonals $h\ell(x,y)/w,-hy/w$. The exact half trace distance is the expectation of the conditional distances, with no extra factor $w$.

In Guţă–Kahn v3 (1.1)–(1.2), $U(v)=\exp(i(v_x\sigma_x+v_y\sigma_y))$ and oscillator amplitude is $\sqrt{2\mu-1}(-u_y+iu_x)$, with $\mu=y/w$. Put $b_Q=\beta/w$. Rotation angles $-h\ell(x,y)/(wb_Q)$ and $hy/(wb_Q)$ give the stated coherences to first order. Replacing the conditional qubits by these orbit states again costs $O(\sqrt m h^2)=o(1)$. Take local parameters $\sqrt m$ times those angles. The oscillator displacement difference is

$$
\frac{\sqrt m\,h\alpha}{\sqrt{w\beta}}
\longrightarrow\sqrt{\lambda\alpha/\beta},
\qquad m/N\longrightarrow w,\quad Nh^2\longrightarrow\lambda/\alpha.
$$

The actual two channels in v3 Theorem 1.1 are uniform on bounded parameter boxes. On typical active-count events the parameters stay bounded and $m\to\infty$; the complement has vanishing probability and norm at most two. Trace contraction in both channel directions and trace-class continuity of Weyl displacement prove the matching trace-norm limit. Conditioning on active positions and pulling back oscillator Helstrom effects through the forward channel supplies physical collective POVMs.

The inherited I §52 strictness argument applies with position variance $w/(2\beta)$. For completeness, Mehler's kernel is $K_s(u,v)=C_s\exp[-A_s(u^2+v^2)+B_suv]$, with $C_s>0$, $A_s=(1+s^2)/(2(1-s^2))$, $B_s=2s/(1-s^2)$ and $2A_s-B_s=\beta/w$. With position shift $z=\sqrt2d$, the displaced/original kernel ratio is $\exp[(\beta/w)z(u+v-z)]$. It differs from one on an open rectangle across the midpoint half-lines, for example around $(z/4,z)$. Thus the midpoint projection does not reduce the Hermitian kernel difference. Equality in the Helstrom variational bound would force that projection to contain the positive part and annihilate the negative part, hence reduce the difference. Strict improvement follows for every fixed $\lambda>0$. Its Gaussian midpoint risk has standardized half-separation $d\sqrt{\beta/w}=\sqrt{\lambda\alpha/w}$. The swap outcomes have local information $4\alpha^2/w$, giving the same classical limit.

The retained source and return laws are $(p,q)$ and $(p+yh^2,q-yh^2)$, both with a fixed positive floor. Their one-copy relative entropy is $O(h^4)$, hence retained product half distance $D_{\rm ret}=o(1)$. If $D_{\rm joint}$ is the joint half distance, every common decoder has maximal half-trace error at least $(D_{\rm joint}-D_{\rm ret})/2$, while constant midpoint preparation gives at most $D_{\rm joint}/2$. These bounds prove the exact deficiency limit, by the inherited I §53 argument. This observation experiment uses source and return marginals; the reference law $Q_t$ is a separate object.

As in Theorem 1169.1, choose finite $t$ last with one-copy return and loss errors $o(h^2)$. First take the fixed-profile critical-window limit, then the spectral-profile approximation; there is no uniform LAN estimate at a closing eigenvalue gap. $\square$

## 1171. Sources, reproducible evidence, and the delivered scope

The supplied research author proofs are preserved unchanged: [allocation and physical family](../../../replay/petz-sharp-1166/multiscale-schur-sharp-small-loss.txt), [uniform specialization](../../../replay/petz-sharp-1166/multiscale-uniform-marginal-threshold.txt), [measured and equal-active decisions](../../../replay/petz-sharp-1166/diagonal-schur-sharp-decision-transfer.txt), [qubit derivation](../../../replay/petz-sharp-1166/diagonal-schur-sharp-small-loss.txt), and [thermal transfer](../../../replay/petz-sharp-1166/diagonal-schur-thermal-helstrom.txt). The uniform source's missing $d\ge2$ qualifier is corrected in Proposition 1168.1, with $d=1$ stated separately. The [provenance manifest](../../../replay/petz-sharp-1166/provenance.json) records their exact SHA-256 values and separates the unchanged earlier audit inputs from the subsequently updated qubit proof.

The physical log/root antecedents are XX Lemma 1117.1, I Theorem 77.1 and the unchanged Theorem 1161.2. The coefficient-four commutation theorem I §58 does not apply merely because retained $P,Q_t$ commute. I §§52–53 already give the Mehler and reverse-deficiency methods for a different physical pair; Theorem 1170.1 contributes the present active-copy normalization and transfer, not those general methods. [Guţă–Kahn, Local asymptotic normality for qubit states, v3, Eqs. (1.1)–(1.4), Theorem 1.1](https://arxiv.org/html/quant-ph/0512075v3) is the literature-attested LAN input; its locally checked contract and official-source hash are in the [source extract](../../../replay/petz-sharp-1166/audit/guta-kahn-v3-contract.txt). The allocation, physical realization and applications here are repo-derived ordinary mathematics. No exhaustive external-priority claim is made.

The publication owner independently derived the allocation, support and common-label construction, exact three-marginal example, all-loss constants, equality recursion, threshold and conditional risks. Its [original audit](../../../replay/petz-sharp-1166/audit/multiscale-audit.txt) and [corrections](../../../replay/petz-sharp-1166/audit/proof-corrections.txt) retain the review-stage scope. The first supplied Pro review mistakenly imposed $\operatorname{Tr}_E Y=P$; the corrected Pro review withdraws that obstruction. Both are archived as attribution evidence, not substitutes for the column-Gram calculation. The separate [Pro thermal review](../../../replay/petz-sharp-1166/audit/thermal-helstrom-oracle-answer.txt) verifies active-copy LAN and deficiency but explicitly does not verify the trace witness or Mehler step. The [independent thermal audit](../../../replay/petz-sharp-1166/audit/thermal-independent-audit.txt) verifies those inherited dependencies as well.

Run Python 3 with python-flint and assertions enabled: [portable replay](../../../replay/petz-sharp-1166/independent_replay.py), using 512-bit directed Arb and one thread. Its [output](../../../replay/petz-sharp-1166/replay-output.txt) certifies derivative signs at $10/11,11/12$, actual finite three-level returns with exponents $(0,1,3)$ and shared-row/shared-column edges, source and reference marginals, returned mass in zero-source rows, risk moments and the thermal calibration. The unchanged [original replay](../../../replay/petz-sharp-1166/audit/original_multiscale_replay.py) still reproduces its [original receipt](../../../replay/petz-sharp-1166/audit/original-multiscale-output.txt) byte for byte against the three preserved input manuscripts. Numerical fixtures supplement the general analytic proofs and do not establish uniform convergence rates.

Formal Lean/kernel coverage remains outstanding. The scoped coefficient and all-loss results supplement request #1751, without replacing its unrestricted finite-channel target; the critical-window risk and original-retained-observation deficiency results supplement #1152 without proving its all-encoder memory obstruction for this different family. This append does not assert a uniform finite-$t$ coefficient, repeated-scale extension, arbitrary unequal-active-profile collective formula outside Theorem 1170.1, or unrestricted $C(d)$ solution.

## 追加锚（本行以下为增补区）

## 1172. Finite Schur stability without an environmental spectral floor

This append uses Theory `013b719c03379627d4afb6152c666f40ed6ed67f` and preserves §§1161–1171. All spaces are finite, logs natural, fidelity is root fidelity, and trace norms have no factor $1/2$. For $A,C>0$ on one environment, assume $\operatorname{Tr}A=\operatorname{Tr}C=1$, $\operatorname{Tr}B=0$, and $S=C-B^\dagger A^{-1}B>0$. Put

$$
\begin{gathered}
U=A^{-1/2}B,\quad R=A^{-1}B,\quad
M_t=\begin{pmatrix}A&tB\\tB^\dagger&t^2C\end{pmatrix},\quad
\sigma_t=M_t/(1+t^2),\quad Q_t=\operatorname{diag}(1,t^2)/(1+t^2),\quad 0<t\le1,\\
H_t=\sqrt{M_t}\operatorname{diag}(I,t^{-1}I)
=\begin{pmatrix}D_t&X_t\\tX_t^\dagger&F_t\end{pmatrix},\quad
H=\begin{pmatrix}\sqrt A&U\\0&\sqrt S\end{pmatrix}.
\end{gathered}
$$

For any joint density $\rho$ with its actual retained marginal $P$, including coherent or singular $P$, let $W=P\otimes I$, $Y_t=H_tWH_t^\dagger$, $Y_0=HWH^\dagger$, and

$$
\Delta_0=\operatorname{Tr}\rho\log\rho-\operatorname{Tr}P\log P
-\operatorname{Tr}\rho\operatorname{diag}(\log A,\log S).
$$

The actual ordinary loss is $\Delta_t=D(\rho\Vert\sigma_t)-D(P\Vert Q_t)$. Exactly $H_t^\dagger H_t=H^\dagger H=(\begin{smallmatrix}A&B\\B^\dagger&C\end{smallmatrix})$, so both return amplitudes have unit Hilbert–Schmidt norm. Reference normalization cancels against the actual $Q_t$ in the Petz formula even for coherent $P$. With $N_t=\operatorname{diag}(A,t^2S)$,

$$
\Delta_t-\Delta_0=-\operatorname{Tr}\rho\,[\log M_t-\log N_t].
\tag{1172.1}
$$

Indeed the singular scalar term is $P_{rr}\log t^2$ on both sides. Zero eigenvalues of $P$ use $0\log0=0$; no logarithm is taken outside the source support. For diagonal $P=\operatorname{diag}(p,q)$, $\Delta_0=D(\rho\Vert\operatorname{diag}(pA,qS))$, where unnormalized relative entropy has no added trace correction. The returned marginal need not equal $P$.

**Lemma 1172.1 (Moving spectral tails and a relative bridge bound).** Write $\|\cdot\|_2$ for the Hilbert–Schmidt norm and $\|\cdot\|$ for the operator norm. For $E_a=\mathbf1_{[a,\infty)}(A)$,

$$
\|H_t-H\|_2^2\le2t^2\|U\|_2^2
+2t\|A^{-1/2}E_aU\|_2\|U\|_2
+4\|(I-E_a)U\|_2\|U\|_2.
\tag{1172.2}
$$

Consequently, on any sequence of changing finite environments and faithful shapes with $t\to0$, the condition $\|\mathbf1_{[0,Mt^2)}(A)U\|_2\to0$ for every fixed $M>0$ implies $\|H_t-H\|_2\to0$. Separately, if $R^\dagger R\le\kappa S$, then

$$
\begin{gathered}
\|H_t-H\|_2\le a_\kappa=t\sqrt{2+\kappa+(4\kappa/\pi)^2},\\
\|\log M_t-\log N_t\|\le b_\kappa
=t\sqrt\kappa(2+\log t^{-2})+\kappa t^2(1+\log(1+t^{-2})).
\end{gathered}
\tag{1172.3}
$$

Proof. The square identities give $D_t^2=A-t^2X_tX_t^\dagger$ and $F_t^2=C-X_t^\dagger X_t$. Compression Jensen, first for inversion and then for the square root on $M_t^{-1}$, gives $(tF_t)^{-1}\le(M_t^{-1/2})_{22}\le t^{-1}S^{-1/2}$. Hence $F_t\ge\sqrt S$, $D_t\le\sqrt A$, $\|X_t\|_2\le\|U\|_2\le1$, and

$$
\|D_t-\sqrt A\|_2^2\le t^2\|X_t\|_2^2,\qquad
\|U-X_t\|_2^2+\|F_t-\sqrt S\|_2^2
\le2\Re\operatorname{Tr}U^\dagger(U-X_t).
$$

Put $S_r=C-B^\dagger(A+rI)^{-1}B$, $J_r=(rI+t^2S_r)^{-1}$. Block inversion and the positive-root integral give the exact noncommutative identities

$$
\begin{aligned}
X_t&=\pi^{-1}\int_0^\infty r^{1/2}(A+rI)^{-1}B J_r\,dr,\\
U-X_t&=\pi^{-1}\int_0^\infty r^{-1/2}(A+rI)^{-1}B\,t^2S_rJ_r\,dr.
\end{aligned}
\tag{1172.4}
$$

The second follows by subtracting from the inverse-root formula for $U$ and using $I-rJ_r=t^2S_rJ_r$. Since $S\le S_r\le C\le I$, $\|t^2S_rJ_r\|\le t^2/(r+t^2)$, whose integral against $r^{-1/2}$ is $\pi t$. Thus $\|E'(U-X_t)\|_2\le t\|E'R\|_2$ for every spectral row projection of $A$. Split the last pairing at $E_a$; on low rows use $\|U-X_t\|_2\le2\|U\|_2$. The two remaining blocks cost at most $2t^2\|U\|_2^2$, proving (1172.2). Set $a=Mt^2$, take the sequence limit at fixed $M$, then let $M\to\infty$; the high-row contribution is at most $2/\sqrt M$.

For (1172.3), $\|R\|_2^2\le\kappa\operatorname{Tr}S\le\kappa$. Put $V_x=S_{t^2x}-S\le\kappa\min(t^2x,1)S$. The rare-root difference is
$\pi^{-1}\int_0^\infty x^{1/2}[(xI+S)^{-1}-(xI+S+V_x)^{-1}]\,dx$, between zero and $(4\kappa/\pi)tS$ by the inverse inequality $K^{-1}-(K+V)^{-1}\le K^{-1}VK^{-1}$ and $\int_0^\infty x^{-3/2}\min(t^2x,1)\,dx=4t$. Its HS norm is at most $(4\kappa/\pi)t$; add the other three squared block bounds.

For $L=\log M_t-\log N_t$ and $R_r=(A+rI)^{-1}B$,

$$
L_{11}=-t^2\int R_rJ_rR_r^\dagger\,dr\le0,\quad
L_{12}=t\int R_rJ_r\,dr,\quad
L_{22}=\int[(rI+t^2S)^{-1}-J_r]\,dr\ge0.
$$

The 11 norm is at most $\kappa t^2[\log(1+t^{-2})+1/2]$, using $R_r=A(A+rI)^{-1}R$ and $\|RJ_rR^\dagger\|\le\kappa/(r+t^2)$. The 22 norm is at most $\kappa t^2[1+\log(1+t^{-2})]$, by the inverse inequality, $V_x$ above and increasing $s\log(1+t^{-2}/s)$ on $0<s\le1$. For 12 use $\|RJ_r\|\le\sqrt\kappa\max_{0\le s\le1}\sqrt{s}/(r+t^2s)$: its scalar maximum is $1/(2t\sqrt r)$ below $t^2$ and $1/(r+t^2)$ above. Splitting at $t^2,1$ gives $t\sqrt\kappa(2+\log t^{-2})$. The Hermitian off-diagonal block norm is $\|L_{12}\|$, and the diagonal block norm is the maximum of its two norms. This proves $b_\kappa$. $\square$

## 1173. Scale-invariant logarithms and the source coherence distinction

Set $K=\|A^{-1}B\|$, $J=\|A^{-1/2}BS^{-1/2}\|$, $\varepsilon=tK$. These operator norms are unchanged by common positive scalar rescaling, faithful normalized environmental tensor spectators, or adjoining a faithful uncoupled spectator. Uniform blockwise bounds also survive direct sums with arbitrary common positive weights. They require no common spectral basis. The condition in (1172.3) can deteriorate under such spectators.

**Theorem 1173.1 (Congruence log bounds).** If $\varepsilon>0$, put $m=\max(2,\log_+(J/\varepsilon))$ and $b=2e\varepsilon m$. Then

$$
\|H_t-H\|_2^2\le2t^2+4\varepsilon,\qquad
\|L\|\le b,\qquad
\max(\|L_{11}\|,\|L_{22}\|)\le b_{\rm diag}
=2\varepsilon^2\log(1+J^2/\varepsilon^2).
\tag{1173.1}
$$

For arbitrary joint source, $|\Delta_t-\Delta_0|\le\min\{b,b_{\rm diag}+2\|\rho_{12}\|_1b\}$. In particular $b_{\rm diag}$ alone applies when $\rho_{12}=0$, a stronger assumption than diagonal $P$. If $K=0$ both errors vanish exactly.

Proof. From the off-diagonal square identity,
$\sqrt A(U-X_t)=(D_t-\sqrt A)X_t+tX_tF_t$. Since $U=\sqrt A R$, trace Hölder and the previous diagonal estimate bound $|\operatorname{Tr}U^\dagger(U-X_t)|$ by $tK(\|X_t\|_2^2+\|X_t\|_2\|F_t\|_2)\le2tK$. Add the two other squared block errors to obtain the root bound.

For $X>0$, any $V$ and $0<v<1$, the log differential satisfies

$$
\|D\log_X(XV+V^\dagger X)\|
\le2\mathrm B(v,2-v)\|X^{v/2}VX^{-v/2}\|,
\qquad \mathrm B(v,2-v)\le1/v.
\tag{1173.2}
$$

Indeed factor the resolvent integral for one half around $T=X^{v/2}VX^{-v/2}$ with square functions $r^{(v-1)/2}X^{1-v/2}(X+rI)^{-1}$ and $r^{(1-v)/2}X^{v/2}(X+rI)^{-1}$. The integrals of their squares both equal $\mathrm B(v,2-v)I$. Cauchy–Schwarz on two unit test vectors and the adjoint half prove the inequality. Substitution $r=x/(1-x)$ bounds the beta integral by $1/v$.

Now $N=N_t$, $\Theta=(\begin{smallmatrix}0&tR\\0&0\end{smallmatrix})$ and $X_u=(I+u\Theta)^\dagger N(I+u\Theta)$ interpolate $N$ to $M_t$. Here $\Theta^2=0$, $X'_u=X_u\Theta+\Theta^\dagger X_u$, and $N^{1/2}(I+u\Theta)X_u^{-1/2}$ is unitary. Its conjugacy gives $\|X_u^{1/2}\Theta X_u^{-1/2}\|=J$, while $\|\Theta\|=\varepsilon$. Three-lines on $X_u^{z/2}\Theta X_u^{-z/2}$ therefore bounds the interpolated norm by $\varepsilon^{1-v}J^v$. Integrating (1173.2) gives $\|L\|\le(2/v)\varepsilon^{1-v}J^v$; choose $v=1/m$.

For the diagonal refinement, if $0\le Z\le X,Y$ with $X,Y>0$, inverse order and regularization give $Z\le2(X^{-1}+Y^{-1})^{-1}$. When $X,Y$ commute this is at most twice their joint spectral minimum. For the rare correction, $V_x\le\varepsilon^2xI$ and $V_x\le J^2S$. These two upper bounds commute. The inverse inequality bounds $L_{22}$ by a function of $S$ whose value at eigenvalue $s$, after $x=sy$, is at most

$$
2\int_0^\infty\frac{\min(\varepsilon^2y,J^2)}{(1+y)^2}\,dy
=2\varepsilon^2\log(1+J^2/\varepsilon^2).
$$

For the bright correction put $G_r=A(A+rI)^{-1}$. Its positive integrand is bounded above by both $(\varepsilon^2/r)G_r^2$ and $J^2A(A+rI)^{-2}$, which commute. On eigenvalue $a$, substitute $r=ay$, then $y\mapsto1/y$ to obtain the same integral. Thus $-L_{11},L_{22}\ge0$ with the asserted norms. The source off-diagonal expectation costs at most $2\|\rho_{12}\|_1\|L_{12}\|\le2\|\rho_{12}\|_1b$. Apply (1172.1). $\square$

The source distinction is necessary even at fixed faithful shape. Take $A=C=I_2/2$, $B=\beta|0\rangle\langle1|$, $0<\beta<1/2$, and $a=1/2$. In the coupled coordinates the log off-diagonal divided by $t\log(1/t)$ tends to $2\beta/a$. Its rare diagonal discrepancy divided by $t^2\log(1/t)$ tends to $2(\beta/a)^2$: the exact eigenvalues satisfy $\lambda_+\to a$, $\lambda_-/t^2\to a-\beta^2/a$, and the mixing angle is $t\beta/a+O(t^3)$. The determinant makes the remaining rare log term $O(t^2)$. A pure rare source exhibits the second order. The faithful source $I_4/4+z(|b,0\rangle\langle r,1|+\mathrm{adjoint})$, $0<z<1/4$, has exact $P=I_2/2$ and $(\Delta_0-\Delta_t)/(t\log(1/t))\to4z\beta/a$. Hence diagonal retained populations alone do not justify a second-order loss scale.

## 1174. Modular polar control and its Fourier refinement

Use an upper block Cholesky factor $L$ on $\mathbb C^d\otimes E$, with diagonal $\sqrt{S_i}>0$, $M=L^\dagger L$, $\operatorname{Tr}M_{ii}=1$ and $\operatorname{Tr}M_{ij}=0$ for $i\ne j$. For any $D=\operatorname{diag}(d_iI)$, $d_i>0$, the physical reference is $\sigma_D=DMD/\sum_i d_i^2$, with exact marginal $Q_D=\operatorname{diag}(d_i^2)/\sum_i d_i^2$. Define

$$
\begin{gathered}
N=\operatorname{diag}(d_i^2S_i),\quad N^{1/2}(I+\Theta)=LD,\quad
\widetilde\Theta=N^{1/2}\Theta N^{-1/2},\\
\Theta_{ij}=(d_j/d_i)S_i^{-1/2}L_{ij},\quad
\widetilde\Theta_{ij}=L_{ij}S_j^{-1/2}\quad(i<j),\\
\varepsilon=\|\Theta\|,\quad J=\|\widetilde\Theta\|,\quad
\varepsilon_d=\sum_{j=1}^{d-1}\varepsilon^j,\quad J_d=\sum_{j=1}^{d-1}J^j.
\end{gathered}
$$

All lower blocks of the shears vanish. For any actual retained density $P$, set $W=P\otimes I$, $H_D=\sqrt{DMD}D^{-1}$, $Y_D=H_DWH_D^\dagger$, $Y_0=LWL^\dagger$ and $\Delta_0=\operatorname{Tr}\rho\log\rho-\operatorname{Tr}P\log P-\operatorname{Tr}\rho\operatorname{diag}(\log S_i)$. The exact normalization and entropy identity (1172.1) hold with these quantities.

**Theorem 1174.1 (Environment-independent polar and log comparison).** If $\Theta\ne0$, put $m=\max(2,\log_+(J_d/\varepsilon_d))$ and

$$
\begin{gathered}
b=2e m\varepsilon_d,\qquad
a=\min\left\{\frac e2\sqrt{\pi m}\,\varepsilon_d,
2e\varepsilon_d\left[\frac{\log(1+\pi m)}\pi+\frac1{10}\right]\right\}.
\end{gathered}
\tag{1174.1}
$$

Then $\|(H_D-L)\sqrt W\|_2\le a$ and $\|\log(DMD)-\log N\|\le b$, so $|\Delta_D-\Delta_0|\le b$. If $\Theta=0$ both errors are zero. These bounds are uniform in environmental dimension, source rank and spectra for the displayed shear quantities; growing retained dimension requires control of $\varepsilon_d,J_d$ themselves.

Proof. Put $L_u=I+u\Theta$, $A_u=N^{1/2}L_u=V_u B_u$ with $B_u=(A_u^\dagger A_u)^{1/2}$ and unitary $V_u$. Nilpotence gives

$$
K_u=L_u^{-1}\Theta=\sum_{j=1}^{d-1}(-u)^{j-1}\Theta^j,\quad
A'_u=A_uK_u,\quad \|K_u\|\le\varepsilon_d,\quad
\|B_uK_uB_u^{-1}\|=\|N^{1/2}K_uN^{-1/2}\|\le J_d.
$$

The equality follows by unitary conjugacy with $V_u$ and the commutation of $K_u,L_u$. Three-lines gives $\|B_u^vK_uB_u^{-v}\|\le\varepsilon_d^{1-v}J_d^v$. Apply (1173.2) to $X_u=B_u^2$, take $v=1/m$ and integrate for the log bound.

For the polar derivative $\Omega_u=V_u^\dagger V'_u$, subtract adjoints to obtain

$$
B_u\Omega_u+\Omega_uB_u=B_uK_u-K_u^\dagger B_u,\quad
\Omega_u=\int_0^\infty e^{-rB_u}(B_uK_u-K_u^\dagger B_u)e^{-rB_u}\,dr.
$$

Around $T=B_u^vK_uB_u^{-v}$, the first half has square functions $r^{(1-2v)/2}B_u^{1-v}e^{-rB_u}$ and $r^{(2v-1)/2}B_u^ve^{-rB_u}$. Their squared integrals are $\Gamma(2-2v)I/2^{2-2v}$ and $\Gamma(2v)I/2^{2v}$. The product of their norm square roots is $\sqrt{\Gamma(2v)\Gamma(2-2v)}/2$; the adjoint half supplies the factor two. For $0<v\le1/2$, the reflection formula and $\sin(\pi z)\ge2\min(z,1-z)$ give $\Gamma(2v)\Gamma(2-2v)\le\pi/(4v)$. With $v=1/m$, $\|\Omega_u\|\le(e/2)\sqrt{\pi m}\varepsilon_d$.

For the sharper bound, in a spectral basis of $B_u$ the first half is the Schur multiplier of $T$ by $g_v(\log\lambda_i-\log\lambda_j)$, where $g_v(x)=e^{(1-v)x}/(1+e^x)$. In the Fourier convention $\widehat g(w)=\int g(x)e^{-iwx}\,dx$, the convergent Euler beta integral gives $\widehat g_v(w)=\pi/\sin(\pi(v+iw))$. Fourier inversion expresses the multiplier as an integral of unitary conjugations of $T$, of norm at most

$$
C_v\|T\|,\quad C_v=\int_0^\infty
\frac{dw}{\sqrt{\sin^2(\pi v)+\sinh^2(\pi w)}}
\le\frac{\log(1+\pi/v)}\pi+\frac1{10}.
$$

On $[0,1]$ use $\sin(\pi v)\ge2v$, $\sinh(\pi w)\ge\pi w$ and $\operatorname{asinh}(\pi/(2v))\le\log(1+\pi/v)$. Above one use $2e^{-\pi w}/(1-e^{-2\pi})$, whose integral is less than $1/10$. Adding the adjoint half and taking $v=1/m$ proves the second bound in the minimum. Since $V_0=I$, integration bounds $\|V_1-I\|$ by $a$. Finally $LD=V_1\sqrt{DMD}$, so $H_D=V_1^\dagger L$ and $\|L\sqrt W\|_2=1$ proves the amplitude estimate. $\square$

For bounded retained size and bounded $J$, the Fourier amplitude bound is $O(\varepsilon\log(2+|\log\varepsilon|))$ as $\varepsilon\to0$. No matching lower bound for this logarithmic factor is asserted. The log bound remains first order up to a logarithm.

## 1175. Actual scores, coherent sectors, tensor transfer and an obstruction

**Corollary 1175.1 (Finite physical and moving-profile transfer).** Let $a$ bound the difference of the two normalized amplitudes, as above, and let $b$ bound the actual loss difference. For diagonal $P$, in either the qubit or multiscale setting,

$$
\begin{aligned}
\|\rho-Y_D\|_1&\le\sqrt{C(P)(\Delta_D+b)}+4(\Delta_D+b)+2a,\\
\|\rho-Y_D\|_1&\le\sqrt{(6-1/3072)(\Delta_D+b)}+2a.
\end{aligned}
\tag{1175.1}
$$

Here $C(P)$ is precisely §1166.1's allocation coefficient. For positive actual losses, $a=o(\sqrt{\Delta_D})$ and $b=o(\Delta_D)$ imply an eventual strict score below six. In the qubit case with bounded $J$ and $\varepsilon\to0$, the sufficient rate $\varepsilon^2(1+|\log\varepsilon|)=o(\Delta_t)$ is available when the JOINT source is block diagonal: use $b_{\rm diag}$ from (1173.1) and the polar amplitude. For a general coherent joint source use the first-order $b$, or the displayed source-coherence expectation bound, rather than substituting $b_{\rm diag}$.

For arbitrary coherent $P$ in the qubit chart, the stability estimates still hold. If $S=sA$, $0<s\le1$, put $d_0=-P_{rr}\log s$. The inherited common-conditional theorem gives

$$
\|\rho-Y_t\|_1\le\sqrt{2(\Delta_t+b-d_0)}
+2\sqrt{1-e^{-d_0}}+2a.
\tag{1175.2}
$$

Thus the limiting score is at most six under the same relative errors. For general conditionals, §1162.2 instead gives $\sqrt{(6+4\chi)(\Delta_t+b)}+2a$ with its exact retained-coherence parameter $\chi$; a uniform sub-six coherent-sector claim does not follow.

For $n$ copies the actual and Schur binary experiments, with the identical true source, have two-way identity-channel unhalved trace error at most

$$
2\sqrt{1-\max(0,1-a^2/2)^{2n}}\le\min(2,2\sqrt n\,a).
\tag{1175.3}
$$

Proof. The two amplitudes $T_D,T_0$ have unit HS norm, real overlap $1-\|T_D-T_0\|_2^2/2$, and root fidelity at least $\max(0,1-a^2/2)$. Their Gram difference has trace norm at most $2a$. Apply §§1166.1,1168.2 or the stated coherent-sector bound, and $\Delta_0\le\Delta_D+b$, for the one-copy inequalities. Fidelity multiplicativity proves (1175.3). If $n\Delta_D$ stays bounded and the relative errors vanish, then $\sqrt n a\to0$ and $n|\Delta_D-\Delta_0|\to0$. Any limit independently proved for that moving Schur sequence therefore transfers to the actual sequence. These estimates do not establish uniform moving-profile LAN or extend the fixed-profile Gaussian/thermal formulas of §§1169–1170 to closing profile gaps. $\square$

**Proposition 1175.2 (Failure of unrestricted uniform Schur replacement).** On $E=\mathbb C^2$ take $A=\operatorname{diag}(t^4,1-t^4)$, $C=I/2$, $B=(t^2/2)|0\rangle\langle1|$, $p=q=1/2$ and the faithful source $\rho_t=\operatorname{diag}(pA,qC)$. Then $U=|0\rangle\langle1|/2$, $S=\operatorname{diag}(1/2,1/4)$ and

$$
\|H_t-H\|_2^2\longrightarrow1-1/\sqrt2,\quad
\|Y_t-Y_0\|_1\longrightarrow1/(2\sqrt2),\quad
\Delta_t\longrightarrow0,\quad\Delta_0=(\log2)/4.
$$

Proof. The coupled coordinates of $M_t$ have entries $t^4,t^3/2,t^2/2$, determinant $t^6/4$ and positive-root denominator $g=\sqrt{t^4+t^2/2+t^3}$. Thus the only $X_t$ entry is $(t^2/2)/g\to0$ and $F_{t,11}\to1/\sqrt2$, proving the root limit. On this pair, $Y_0-Y_t\to(q/4)(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix})$, giving the trace norm $q/\sqrt2$. The actual bright mass tends to $p$, whereas the Schur bright mass is $p+q/4$; even their binary projection gives the lower bound $q/2$. The exact two-eigenvalue log formula gives $\Delta_t\to0$, while $qD(C\Vert S)=(q/2)\log2$. For each fixed $M>0$ the low-row tail norm eventually equals $1/2$, and the minimal $\kappa$ in (1172.3) is $t^{-4}$. Faithful spectator padding with core weight $w$ scales the squared root error, return norm and losses by $w$, preserving the obstruction in dimensions three and five. This is not an above-six physical-score claim. $\square$

## 1176. Sources, checks and scope of the stability append

The five [author proofs](../../../replay/petz-schur-stability-1172/provenance.json) are preserved byte for byte. The publication owner independently checked the resolvent identities and norm orders, both diagonal logarithmic orders, nilpotent shear conjugacy, polar square-function constants, Fourier normalization and integrable multiplier bound, coherent-source cancellation, exact physical marginals, fidelity tensorization and obstruction. The two archived broker reviews independently validate the scale-invariant log/diagonal estimate and modular polar core; the first explicitly does not audit the inherited root theorem, and neither is represented as auditing the later Fourier refinement. The earlier audit's broad critical-window wording is qualified in Corollary 1175.1. The Fourier refinement is proved here, rather than left as a conjectural improvement.

Run Python 3 with python-flint and assertions enabled: [complex directed replay](../../../replay/petz-schur-stability-1172/complex_replay.py) and [shear/diagonal replay](../../../replay/petz-schur-stability-1172/stability_replay.py). The former retains the separately derived 256-bit, single-thread complex checks in environmental dimensions 2–5, 36 actual physical source cases, both certified full matrix resolvent integrals, zero populations, a two-copy comparison, closing pivots at fixed $\kappa$, and faithful dimensional changes of the exact obstruction. The latter checks the new scale-invariant, diagonal-source, multiscale and Fourier estimates with actual noncommuting blocks and coherent retained inputs. Their outputs, input hashes, independent audit and distinct review roles are linked in the provenance manifest. Directed finite fixtures supplement the analytic proofs; they do not prove uniform statistical asymptotics.

The fixed-shape actual Schur limit and normalization cancellation already occur in VIII §660, XX Lemma 1117.1 and §1161.2. The sharp limiting coefficients and strict all-loss gap belong to §§1166–1168; the present append supplies finite error bounds under explicit moving spectral/shear control. XI §§896–905 already treat noncommuting tails, measured actual bridges, localized spectra and common finite-copy recovery in their own charts. No blanket inclusion of those hypotheses is asserted. The resonance obstructions of VIII §662 and XIII §943.2 prevent unjustified coefficient-two/four or exponential-affinity substitutions; none is used here. Standard ingredients are positive-matrix functional calculus, three-lines interpolation, polar/Sylvester differentiation and Fourier inversion. These scoped results are repo-derived ordinary mathematics, with no exhaustive external-priority assertion.

Lean/kernel formalization and frozen coverage remain pending. The finite diagonal-sector exclusion and coherent-sector comparisons supplement request #1751 without resolving its unrestricted finite-channel target. The identity-channel copy comparison supplements #1152 without proving its original all-encoder environment-cap obstruction, a new moving-profile LAN theorem, or any unrestricted collective-risk formula. Exact physical source/reference marginals and actual reference roots remain part of every statement.

## 追加锚（本行以下为增补区）

## 1177. Appendix: block defects, actual entropy debit and a source/return separation

This corrected synthesis of the 11 December 2026 author manuscript
`petz-score-only/proof.txt` and its independent `petz-score-audit/review.txt`
preserves their physical matrices and reviewed formulas. The original author
files, authorship and source licenses are unchanged. The explicit sharp defect
fixture and faithful source/actual-return separation are the principal finite
deliveries; the cap-two result is an inherited corollary, and the debit results
combine inherited mechanisms. This is ordinary mathematics with exact finite
replay, not Lean verification or official acceptance.

All Theory references use commit
`2fba20d035998416ada971aa25f377d643cbb477` in
[`the-omega-institute/trureturing-source-theories`](https://github.com/the-omega-institute/trureturing-source-theories/tree/2fba20d035998416ada971aa25f377d643cbb477/docs/develop/theory).
Write **Base** for `ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md`
and **VI**, for example, for its `_CONTINUATION_VI.md` volume.
Base, IV, VI, XVI and XXII were checked byte for byte at this pin; these
files also equal their versions at the inputs' pin
`f7793740bb84fe42c7b0242c5f57b55d00445f38`.
The intended placement is after XXII §1176 and its existing append anchor,
using the provisional consecutive numbers 1177–1183. XXII has 2,781 lines
at the pin; the complete candidate stays below the 5,000-line volume limit.
This portable draft does not reserve numbers or alter the repository.

Let $R,E$ be finite dimensional and let $\rho,\sigma$ be densities on
$R\otimes E$ with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$.
Restrict $R$ to $\operatorname{supp}Q$. Positivity puts both states on this
product carrier, so $Q$ is faithful there. Set

$$
\begin{gathered}
P=\operatorname{Tr}_E\rho,\quad Q=\operatorname{Tr}_E\sigma,\quad
L=Q^{-1/2}PQ^{-1/2},\quad W=L\otimes I_E,\\
Y=\sqrt\sigma W\sqrt\sigma,\quad e=\|\rho-Y\|_1,\quad
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q).
\end{gathered}
$$

Logarithms are natural, norms unhalved and inverse roots supported.
For positive subdensities use $D(A\Vert B)=\operatorname{Tr}A(\log A-\log B)$
without a trace correction; zero-source terms are zero. The source, likelihood
and joint reference may be singular. The return has trace $\operatorname{Tr}LQ=1$,
but its retained marginal need not be $P$.

For any environmental CPTP map $T$, put $M=\mathrm{id}_R\otimes T$,
$\rho_T=M\rho$, $\sigma_T=M\sigma$, and always recompute

$$
Y_T=\sqrt{\sigma_T}(L\otimes I)\sqrt{\sigma_T},\quad
e_T=\|\rho_T-Y_T\|_1,\quad
\Delta_T=D(\rho_T\Vert\sigma_T)-D(P\Vert Q),\quad
\delta=\Delta-\Delta_T.
$$

The same channel preserves both actual $P,Q$ on every input. Finite support
domination survives it. DPI and supported Petz equality give
$0\le\Delta_T\le\Delta$ and $\Delta_T=0\Rightarrow e_T=0$
(VI Definition 486.1 and Proposition 486.2). Scores are used only at positive
loss. No identity $M(Y)=Y_T$ is assumed.

## 1178. The inherited two-flag bound and its sharp defect fixture

Suppose $E=\bigoplus_iE_i$, $\rho=\bigoplus_iA_i$ and
$\sigma=\bigoplus_iB_i$, with arbitrary finite block dimensions. Define

$$
Y_i=\sqrt{B_i}(L\otimes I_{E_i})\sqrt{B_i},\quad F_i=A_i-Y_i,\quad
\tau_i=\operatorname{Tr}F_i,\quad
c_i=\|F_i\|_1-|\tau_i|,\quad C=\sum_i c_i.
$$

**Corollary 1178.1 (VI Theorem 491.1 and Corollary 491.2, block specialization).**
One environmental channel with output dimension at most two satisfies

$$
e_T\ge\sum_i|\tau_i|=e-C,\qquad 0\le C\le e. \tag{1178.1}
$$

Here $c_i=2\min\{\operatorname{Tr}(F_i)_+,\operatorname{Tr}(F_i)_-\}$,
so $C=0$ precisely when every physical residual block is semidefinite.
In that case every positive score is preserved or increased. This holds in
every finite retained dimension; the qubit restriction enters the original
threshold-six problem, not this bound. There is no spectral floor, source-rank
bound, common conditional reference or commutation hypothesis.

Proof. Group indices by the sign of $\tau_i$; zero-trace indices can go
in either group. In an orthonormal basis $(u_{ia})$ of $E_i$, the Kraus
operators $|g(i)\rangle\langle u_{ia}|$ sum in adjoint products to $I_E$.
Thus they specify one CPTP map on the whole environment algebra. Its blocks are
$A_g=\sum_{i\in g}\operatorname{Tr}_{E_i}A_i$ and
$B_g=\sum_{i\in g}\operatorname{Tr}_{E_i}B_i$. Cyclicity, valid on kernels,
gives

$$
\operatorname{Tr}(\sqrt{B_g}L\sqrt{B_g})
=\operatorname{Tr}LB_g=\sum_{i\in g}\operatorname{Tr}Y_i.
$$

Taking absolute traces of output residual blocks proves (1178.1). Jordan
decomposition gives the claims about $c_i$. A zero $B_i$ has zero $A_i,Y_i$;
a zero $\tau_i$ can have nonzero $F_i$, whose whole norm is charged in $C$.
If $e>0$ and $C=0$, then $e_T>0$, hence $0<\Delta_T\le\Delta$.

For the exact antecedent, take $F=I_R\otimes\Pi_+$ in VI 491.1, where
$\Pi_+$ sums the positive-trace sectors and any assigned zero sectors.
Then $K=F\sqrt\sigma(I-F)=0$, $j=0$, and
$t=\operatorname{Tr}F(\rho-Y)=(e-C)/2$ because $\sum_i\tau_i=0$.
VI's sign deficit is $e/2-t=C/2$, so its (491.4) is exactly (1178.1).
When $C=0$, VI 491.2 already supplies score preservation. The trace
calculation itself is already in that proof; it is not a new invariant.
$\square$

**Proposition 1178.2 (sharp coefficient for this encoder).** On four scalar
environmental flags take $B_i=I_2/8$, $A_i=B_i+F_i$, where

$$
F_1=\operatorname{diag}(a,-b),\quad F_2=\operatorname{diag}(-b,a),\quad
F_3=-F_1,\quad F_4=-F_2,\qquad a=1/16,\ b=1/32.
$$

All inputs are faithful and $P=Q=I_2/2$, so the actual likelihood is $I_2$
and $Y_i=B_i$. Exactly $e=3/8$, $C=1/4$, and sign grouping gives
$e_T=1/8=e-C$. Thus the coefficient one multiplying $C$ in (1178.1)
cannot be reduced for this guarantee. This is not an obstruction to other
encoders and is not a strict-score seed. Proof: sum the displayed diagonal
residuals within each sign group; each resulting block is scalar. $\square$

## 1179. Two flags with the actual entropy debit

VI Lemma 521.1 gives, for any target $s>0$ and signed $\ell=e-e_T$,

$$
(e_T^2-s\Delta_T)-(e^2-s\Delta)=s\delta-2e\ell+\ell^2.
\tag{1179.1}
$$

For a bound $e_T\ge e-h\ge0$, its guaranteed surplus satisfies

$$
e_T^2-s\Delta_T\ge e^2-s\Delta+s\delta-2eh+h^2.
\tag{1179.2}
$$

This lower bound can be less conservative than a threshold based only on
a prescribed input margin. Those two sufficient tests are not asserted to
be equivalent. In particular, with $h=C$, (1179.2) applies since $C\le e$.
For the two-flag channel its debit is the exact quantity

$$
\delta=\sum_g\left[\sum_{i\in g}D(A_i\Vert B_i)-D(A_g\Vert B_g)\right]\ge0.
\tag{1179.3}
$$

For each group, normalize its entire input and output by their respective
total source and reference masses. DPI applies to this normalized pair;
the unequal scalar mass terms cancel. Thus (1179.3) never uses DPI on an
incorrectly normalized subdensity pair.

**Corollary 1179.1 (explicit debit synthesis).** Let $R$ be a qubit,
$\eta>0$, $\Delta>0$, $e^2>(6+\eta)\Delta$, and $s=6+\eta/2$.
For the two-flag encoder, write $r=\delta/\Delta$. The sufficient test

$$
\frac C{\sqrt\Delta}\le\sqrt{6+\eta}-\sqrt{s}\sqrt{1-r}
\tag{1179.4}
$$

implies $\Delta_T>0$ and $e_T^2/\Delta_T>s$. Indeed the strict input
inequality and (1178.1) give $e_T>\sqrt{s(\Delta-\delta)}$.
They force $e_T>0$ even at the formal endpoint $\delta=\Delta$; supported
equality excludes that endpoint under these hypotheses. $\square$

At $r=0$ the allowed defect is $a_\eta\sqrt\Delta$, where

$$
a_\eta=\sqrt{6+\eta}-\sqrt{6+\eta/2}
=\frac{\eta/2}{\sqrt{6+\eta}+\sqrt{6+\eta/2}}.
$$

For $r\ge3/4$ the allowed $C/\sqrt\Delta$ is at least
$\sqrt{6+\eta}-\tfrac12\sqrt{6+\eta/2}$. Also every such strict input
has $0<\Delta<4/(6+\eta)$, since $e\le2$. If this particular encoder fails
to attain score $>s$, then necessarily
$C\ge e-\sqrt{s(\Delta-\delta)}$, including the zero-output-loss case.
This does not test other encoders. An output environment of dimension one
has source $P$, reference $Q$, return $P$ and loss zero; two is therefore
minimal for retaining a positive score, not an above-six lower bound.
The equal-prior source/return Helstrom risks obey $R_T\le R+C/4$.

## 1180. Three flags with an unequal-mass correlated tail

Split the physical indices into head $H$ and tail $U$. Put
$A_U=\bigoplus_{i\in U}A_i$, $B_U=\bigoplus_{i\in U}B_i$,
$a=\operatorname{Tr}A_U>0$, $b=\operatorname{Tr}B_U>0$, and

$$
\begin{gathered}
p_U=\operatorname{Tr}_{E_U}A_U/a,\quad q_U=\operatorname{Tr}_{E_U}B_U/b,\\
d_U=D(A_U/a\Vert B_U/b)-D(p_U\Vert q_U),\quad \delta_U=a d_U,\\
f_U=\sum_{i\in U}\|F_i\|_1,\quad
z_U=\|a p_U-b\sqrt{q_U}L\sqrt{q_U}\|_1,\quad
\ell_U=f_U-z_U,\quad C_H=\sum_{i\in H}c_i.
\end{gathered}
$$

The $L$ here is the original global likelihood, compressed inside supported
formulas to $\operatorname{supp}q_U$. It is never replaced by the normalized
tail's likelihood.

**Proposition 1180.1 (VI 491 plus VI Theorem 525.1).** Group the head by
trace sign and erase the whole tail into a distinct third flag. This
environmental CPTP map has dimension at most three and satisfies

$$
e_T\ge e-C_H-\ell_U=\sum_{i\in H}|\tau_i|+z_U\ge0,
\qquad \delta\ge\delta_U\ge0. \tag{1180.1}
$$

Proof. The head bound is (1178.1); the output tail is exactly
$(a p_U,b q_U)$ with the displayed recomputed return. Direct-sum logarithms give

$$
\begin{aligned}
D(A_U\Vert B_U)&=aD(A_U/a\Vert B_U/b)+a\log(a/b),\\
D(a p_U\Vert b q_U)&=aD(p_U\Vert q_U)+a\log(a/b).
\end{aligned}
$$

The tail removes exactly $\delta_U$, and head groups add nonnegative DPI
defects as in (1179.3). This is precisely the unequal-weight cancellation
of VI 525.1, combined with VI's binary head record. $\square$

For the strict input of Corollary 1179.1, its conclusion follows if

$$
\frac{C_H+\ell_U}{\sqrt\Delta}
\le\sqrt{6+\eta}-\sqrt{s}\sqrt{1-\delta/\Delta}. \tag{1180.2}
$$

The signed $\ell_U$, and hence $C_H+\ell_U$, can be negative; VI
Proposition 526.1 already exhibits this phenomenon. For a simpler bound,
let $y_U=\operatorname{Tr}[(L\otimes I)B_U]$ and let $\mathcal R_U$ be
the ordinary Petz channel of the normalized reference $B_U/b$, completed
off $\operatorname{supp}q_U$ by a reset. Set
$q_{\rm err}=\|A_U/a-\mathcal R_U(p_U)\|_1$. Then

$$
\ell_U\le b_U:=\min\{f_U,\ a q_{\rm err},\ 2\min(a,y_U)\},
\qquad 0\le C_H+b_U\le e. \tag{1180.3}
$$

Indeed $z_U\ge0$ and $f_U\le a+y_U$, $z_U\ge|a-y_U|$ give two bounds.
For the decoder bound, $B_U$ is supported on
$\operatorname{supp}q_U\otimes E_U$. Supported root cancellation gives

$$
\mathcal R_U(b\sqrt{q_U}L\sqrt{q_U})=\bigoplus_{i\in U}Y_i.
$$

It also maps $a p_U$ to $a\mathcal R_U(p_U)$, so contraction and the
triangle inequality give $f_U\le z_U+a q_{\rm err}$. This reuses exactly
VI 525.1's local decoder argument and imposes no decoder condition on the
head. Since $b_U\le f_U$ and $C_H\le e-f_U$, (1180.3) follows.
Consequently the fully explicit sufficient test

$$
\frac{C_H+b_U}{\sqrt\Delta}
\le\sqrt{6+\eta}-\sqrt{s}\sqrt{1-\delta_U/\Delta} \tag{1180.4}
$$

spends just the known tail debit. No theorem says every strict pair admits
such a split. If $a=0<b$, keep the reference-only tail in the physical
pair: its old and new residuals are negative semidefinite with the same
trace, so $\ell_U=\delta_U=0$, without defining $p_U$. If $b=0$, support
containment also gives $a=0$ and that whole sector may be omitted.

## 1181. A faithful fixture with an exact reverse-deficiency lower bound

Let $X,Z,J$ be the Pauli matrices, with
$J=\begin{pmatrix}0&-i\\i&0\end{pmatrix}$. On four scalar physical flags
take $V_i=Z,-Z,X,-X$ respectively and

$$
\begin{gathered}
S_i=(3I+V_i)/(4\sqrt5),\quad B_i=S_i^2=(5I+3V_i)/40,\\
L=I+J/4,\quad Y_i=S_iLS_i=B_i+J/40,\\
A_1=Y_1+(I+J)/80,\quad A_2=Y_2-(I-J)/80,\quad A_3=Y_3,\ A_4=Y_4.
\end{gathered} \tag{1181.1}
$$

The eigenvalues of $S_i$ are $1/\sqrt5,1/(2\sqrt5)$, so these are the
literal positive reference roots. The source determinants are
$19/1600,9/1600,3/320,3/320$ and the traces are positive; both joint
inputs are faithful. Their actual marginals satisfy
$Q=\sum B_i=I/2$, $P=\sum A_i=I/2+J/8$, hence
$Q^{-1/2}PQ^{-1/2}=L$. The conditional references
$(I+(3/5)V_i)/2$ vary, do not all commute, and do not commute with $L$.

The residual blocks have signs positive, negative, zero, zero. Thus
$C=0$ and $e=1/20$. Assign zero flags to form $g_+=\{1,3\}$ and
$g_-=\{2,4\}$. The actual outputs obey

$$
\begin{gathered}
B_\pm=I/4\pm3(Z+X)/40,\quad \det B_\pm=82/1600,\\
\sqrt{B_g}=\frac{B_g+(\sqrt{82}/40)I}
 {\sqrt{\operatorname{Tr}B_g+\sqrt{82}/20}},\quad
Y_{T,g}=B_g+\sqrt{82}J/160,\\
A_\pm=B_\pm\pm I/80+J/16,\quad
A_g-Y_{T,g}=\pm I/80+(10-\sqrt{82})J/160.
\end{gathered} \tag{1181.2}
$$

Because $0<10-\sqrt{82}<2$, these residuals are semidefinite with their
shown signs and $e_T=e=1/20$ exactly. In contrast,
$M(Y)_g=B_g+J/20\ne Y_{T,g}$. The reference reverse has Kraus blocks
$S_iB_g^{-1/2}$, $i\in g$: their adjoint products sum to $I_R$, and they
send $B_g$ to $B_i$ and $Y_{T,g}$ to $Y_i$ exactly. Reverse benchmark
transport and forward benchmark covariance are different statements.

**Proposition 1181.1 (source/actual-return separation for this encoder).**
For $\pi=9/20$, the input weighted contrast norms on the four flags are
$13/800,29/800,1/40,1/40$, totaling $41/400$. The corresponding two output
norms are $31/800,49/800$, totaling $1/10$. Therefore

$$
\inf_{\mathcal D\ {m CPTP}}\max\left\{
\tfrac12\|\mathcal D(\rho_T)-\rho\|_1,
\tfrac12\|\mathcal D(Y_T)-Y\|_1\right\}\ge\frac1{800}. \tag{1181.3}
$$

The infimum permits every joint decoder, including access to $R$.
This is an exact lower bound, not a computation of the infimum's value,
and quantifies only over decoders of this specified encoder.

Proof. The first two input contrasts are
$(-11I-12Z+5J)/1600$ and $(-29I+12Z+5J)/1600$;
the former has eigenvalues $(-11\pm13)/1600$, the latter is negative
definite. The other contrasts are $-Y_i/10$. After multiplication by
$3200$, the output contrasts have scalar parts $-62,-98$ and Pauli
parts $\mp24(Z+X)+(90-11\sqrt{82})J$. Their squared Pauli lengths are
less than $2\cdot24^2+20^2=1552<62^2$, using $9<\sqrt{82}<10$.
Both are negative definite, proving all stated norms.
If a decoder's maximum half-trace error is $\epsilon$, contraction and
the triangle inequality imply $41/400\le1/10+2\epsilon$.
This proves (1181.3). $\square$

The Helstrom risk rises from $359/800$ to $360/800$ at this prior,
although it is exactly $39/80$ on both experiments at prior $1/2$.
Thus preserving the equal-prior numerator does not imply equivalence
of the source/return binary experiments. The broad separation between
score and recovery criteria is inherited from IV §§366–370; IV §369's
consumer tests source/reference, whereas this fixture tests source/actual
return. No all-encoder obstruction or external-priority claim follows.

The entropy debit is strictly positive without numerics: if $\delta=0$,
supported equality recovers $\rho,\sigma$ by the same reference reverse
that always transports $Y_T$ to $Y$ (Base §10; IV (366.2)–(366.3)).
That contradicts (1181.3). Since $e_T>0$, also $\Delta_T>0$, so the
numerical score strictly increases. Directed 256-bit replay encloses

$$
\begin{aligned}
\Delta&=0.01129075505906376995671844146794548884\ldots,\\
\Delta_T&=0.00385157407119944657176934665543493019\ldots,\\
\delta&=0.00743918098786432338494909481251055865\ldots,\\
e^2/\Delta&=0.22142008988080024298503453601964024614\ldots,\\
e_T^2/\Delta_T&=0.64908527105684271491756430822739958476\ldots.
\end{aligned}
$$

Both scores are below six. For every integer $n\ge1$, replacing each
flag by $n$ copies of $A_i/n,B_i/n$ preserves all these quantities and
the contrasts: roots scale by $1/\sqrt n$, and the $\log n$ terms cancel
in relative entropy. Ranks become $8n$, the smallest reference eigenvalue
is $1/(20n)$, and the two-group output is still (1181.2). This gives
arbitrarily large rank, not a strict seed by padding.

## 1182. Qualified near-flag stability

Let $\Pi$ pinch an arbitrary physical pair in an environmental orthogonal
decomposition, and put $\bar\rho=\Pi\rho$, $\bar\sigma=\Pi\sigma$.
They have the same actual $P,Q,L$, and support domination survives
pinching. Define $\bar Y,\bar e,\bar C$ from this pair and set

$$
a_0=\|(\sqrt\sigma-\sqrt{\bar\sigma})\sqrt W\|_2,\qquad
\xi=\|\rho-\bar\rho\|_1+2a_0.
$$

**Proposition 1182.1 (weighted amplitude extension).** The two-flag
channel chosen from the pinched pair has identical outputs on the original
pair, and $e_T\ge e-\xi-\bar C$. Under the original strict input
hypotheses of Corollary 1179.1, it suffices that

$$
\frac{\xi+\bar C}{\sqrt\Delta}
\le\sqrt{6+\eta}-\sqrt{s}\sqrt{1-\delta/\Delta}. \tag{1182.1}
$$

Proof. The channel satisfies $M\Pi=M$ on every matrix. The amplitudes
$U=\sqrt\sigma\sqrt W$, $V=\sqrt{\bar\sigma}\sqrt W$ each have squared
Hilbert–Schmidt norm $\operatorname{Tr}LQ=1$. The factorization
$UU^*-VV^*=(U-V)U^*+V(U-V)^*$ and Schatten Hölder give
$\|Y-\bar Y\|_1\le2a_0$, hence $|e-\bar e|\le\xi$.
Apply (1178.1) to the pinched pair, then the strict-surplus argument to
the original actual loss and output. This normalized-amplitude argument
has antecedents in VI Theorem 505.2 and XXII's root-stability discussion.
$\square$

Powers–Størmer gives
$a_0^2\le\|L\|\|\sigma-\bar\sigma\|_1$. Without using any debit it
therefore suffices to require

$$
\bar C\le\frac{a_\eta\sqrt\Delta}{3},\quad
\|\rho-\bar\rho\|_1\le\frac{a_\eta\sqrt\Delta}{3},\quad
\|\sigma-\bar\sigma\|_1\le\frac{a_\eta^2\Delta}{36\|L\|}.
\tag{1182.2}
$$

No entropy-continuity estimate replaces the actual debit. The factor
$\|L\|$ cannot be deleted: moving $Q$ can make it unbounded. The exact
weighted-amplitude condition (1182.1) remains meaningful in that regime;
there is no asserted uniform unweighted near-flag estimate.

## 1183. Attribution, replay and the open endpoint

The arbitrary-rank, arbitrary-block cap two and its semidefinite case
are direct corollaries of VI 491.1–491.2, including support inverses and
unbounded likelihood; VI 492.1 also already computes effective flag
probabilities. VI 521.1 supplies the signed surplus identity and VI 525.1
the unequal-mass correlated-tail debit and local-decoder bound. The
two/three-flag tests here are their explicit defect/debit synthesis.
VI §§501–506 concern stronger exact-algebra/spectator hypotheses; none
is inserted here. XVI §§1022–1024 give other grouping/recovery results,
with exact $\pm I$ tests in 1024.2; comparing only with that later result
would miss the decisive VI antecedent. XXII §§1159–1176 retain their
specified Schur/profile/coherence hypotheses, which this appendix neither
removes nor generalizes wholesale.

The exact fixtures in 1178.2 and 1181 were not located in those inspected
antecedents. This is a scoped source comparison, not an exhaustive external
novelty search. Standard inputs are finite-dimensional DPI, supported
Petz equality, positive-root functional calculus, Schatten Hölder,
Powers–Størmer and the Holevo–Helstrom formula. The equality references
are Petz, *Sufficient subalgebras and the relative entropy of states of a
von Neumann algebra*, CMP 105 (1986), 123–131, and *Sufficiency of channels
over von Neumann algebras*, QJM 39 (1988), 97–108, as cited in Base §10.

The accompanying `replay.py` is self-contained and adapted, with credit,
from the independent audit's exact implementation. Run `python3 -B replay.py`
with assertions enabled and SymPy plus python-flint installed. It derives
the likelihood from physical marginals, verifies roots, contrasts, reverse
transport, sharpness and singular-support edge cases, and evaluates entropy
outward from exact input at 256 bits. It neither imports either input
script nor writes files. Finite replay supports the analytic proofs;
it does not establish their universal quantifiers by sampling.

Input provenance (SHA-256; original bytes retained at their supplied paths):

| Input | SHA-256 |
| --- | --- |
| `petz-score-only/proof.txt` | `e2c5c844b888c84b358b73e1d6fd98e7e24fa106b496e3b6f71f895f9558200b` |
| `petz-score-only/replay.py` | `ae2907e8d17c4ad5a82b5ae717aa499bae948588dc0c68dca3d3179d75417c50` |
| `petz-score-audit/review.txt` | `697e168af3f7ffbfbd215c62acdb6f216d6d2f41f3e23f507b266704264e1690` |
| `petz-score-audit/replay.py` | `e66165252be116f94691a2010d87a1dca8290c0dd2a373e6a4bbf1a51b4248b7` |

**Open hypothesis 1183.1 (unrestricted strict-excess localization).**
For every $\eta>0$, is there a finite $k(\eta)$ such that every supported
retained-qubit pair with $\Delta>0$ and $e^2>(6+\eta)\Delta$ admits one
environmental CPTP encoder of output dimension at most $k(\eta)$ with
$\Delta_T>0$ and $e_T^2>(6+\eta/2)\Delta_T$? No physical flagging or
head/tail split satisfying the displayed budgets is proved to exist for
an arbitrary such pair. Failure of a budget is not an all-encoder no-go.
Neither existence nor exclusion of strict seeds, nor unrestricted
$C(2)=6$ in Base Open Problem 8.1, is established. The inherited cap-two
subcase is not a newly resolved original condition; the deliveries are
the sharp finite fixture, explicit debit synthesis and certified
source/actual-return separation under precisely stated hypotheses.

## 追加锚（本行以下为增补区）

## 1184. Publication artifacts and request scope

The [portable exact replay](../../../replay/petz-entropy-debit-1177/replay.py),
[independent mathematical and overlap audit](../../../replay/petz-entropy-debit-1177/audit-review.txt)
and [input hashes and role attribution](../../../replay/petz-entropy-debit-1177/provenance.json)
accompany §§1177–1183. The supplied corrected appendix is appended verbatim;
its preparatory placement language records its origin, while these section
numbers are now its published location. Existing manuscript, authorship,
source-license and ledger bytes are preserved; append-only context versions
record the new source revision. Ordinary proof and exact replay do not supply
Lean/kernel coverage or official acceptance.

[Request #1751](https://github.com/the-omega-institute/trureturing-requests/issues/1751)
asks for the unrestricted finite-channel retained-rank-two coefficient of
§§735–737. The conditional debit criteria here neither prove that coefficient
nor ensure a bounded encoder for every strict-score input.
[Request #1152](https://github.com/the-omega-institute/trureturing-requests/issues/1152)
asks for the exact binary Gibbs family's copywise-cap obstruction of I §89.
Proposition 1181.1 concerns one different four-flag pair and one specified
encoder, with source/actual-return labels and a joint decoder; it does not
replace that family's all-encoder, copywise or collective quantifiers.
Both requests and unrestricted Base Open Problem 8.1 remain outstanding.

## 追加锚（本行以下为增补区）

## 1185. Four-outcome decoding of a collapsing filtered expander tail

This append renders Theorem A and Corollaries A.1–A.2 of the 11 December
2026 manuscript `petz-decoder/proof.txt`, with the qualifications of the
independent `petz-tail-audit/audit.txt`. It supplies a positive codec for
a specified reducing head/tail class: the head has bounded environmental
dimension, the tail reference is environmentally tracial, and the tail's
dominant retained block has four spectral values. The source reconstruction
error and the actual Umegaki debit vanish on their respective loss scales
as the tail's retained population collapses. No earlier claim is amended.

All Theory locators in this append refer to
[`88a0f6fefcc0336b510499074308610a5435762b`](https://github.com/the-omega-institute/trureturing-source-theories/tree/88a0f6fefcc0336b510499074308610a5435762b/docs/develop/theory).
As in the [#1235 publication](https://github.com/the-omega-institute/trureturing-source-theories/pull/1235),
**Base** denotes `ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md`,
and **VI**, for example, denotes its `_CONTINUATION_VI.md` volume.
The latest location at this pin is XXII §1184. This prepared append follows
its final append anchor, with provisional consecutive §§1185–1189; preparation
does not reserve these numbers. The six cited manuscript/Library files are
byte-identical to the author/audit pin
`18c7dafc4c75c5f2d8b3f353e89c9a69581ed6a5`.

Use retained-first order $R\otimes E$, with $R=\mathbb C^2$, natural
logarithms, unhalved trace norm, and $h(A,B)=\|A-B\|_1/2$. A density has
trace one; inverses and logarithms are evaluated on their supports.
For densities with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$,
put

$$
\begin{gathered}
P=\operatorname{Tr}_E\rho,\qquad Q=\operatorname{Tr}_E\sigma,\qquad
L=Q^{-1/2}PQ^{-1/2},\qquad W=L\otimes I_E,\\
Y=\sqrt\sigma W\sqrt\sigma,\qquad
e=\|\rho-Y\|_1,\qquad
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q).
\end{gathered} \tag{1185.1}
$$

Here $D(A\Vert B)=\operatorname{Tr}A(\log A-\log B)$ on supported
positive matrices. For an environmental CPTP map $T$ put
$M=\mathrm{id}_R\otimes T$, $\rho_T=M\rho$, $\sigma_T=M\sigma$ and
recompute the ordinary return:

$$
Y_T=\sqrt{\sigma_T}(L\otimes I_{E_T})\sqrt{\sigma_T},\qquad
e_T=\|\rho_T-Y_T\|_1,\qquad
\Delta_T=D(\rho_T\Vert\sigma_T)-D(P\Vert Q),\qquad
\delta=\Delta-\Delta_T.
\tag{1185.2}
$$

The actual global $P,Q,L$ are unchanged by $T$, even on inputs other than
the selected pair. Both returns have trace $\operatorname{Tr}LQ=1$.
The general inherited identities are $0\le\Delta_T\le\Delta$ and
$\Delta_T=0\Rightarrow\rho_T=Y_T$ (VI 486.1–486.2). In general
$M(Y)$ need not be $Y_T$.

The completed reference decoder is the inherited supported Petz map,
with a specified ambient completion. Writing $p_T=\operatorname{supp}\sigma_T$,
set

$$
\mathcal D_\sigma(Z)=\sqrt\sigma\,
 M^*(\sigma_T^{-1/2}Z\sigma_T^{-1/2})\sqrt\sigma
 +\operatorname{Tr}((I-p_T)Z)\sigma.
\tag{1185.3}
$$

Both terms are CP. The adjoint of the first takes identity to
$\sigma_T^{-1/2}M(\sigma)\sigma_T^{-1/2}=p_T$, so its trace is
$\operatorname{Tr}p_T Z$; the second supplies the missing trace.
Thus this map is CPTP on the ambient output algebra, including singular
references. If $K_a=I_R\otimes V_a$ are Kraus operators of $M$, positivity
of $\sigma_T=\sum_aK_a\sigma K_a^*$ gives
$p_TK_a\sqrt\sigma=K_a\sqrt\sigma$. This cancels the supported
projections in (1185.3). Moreover
$(L\otimes I_{E_T})K_a=K_a(L\otimes I_E)$ and
$M^*(L\otimes I_{E_T})=L\otimes I_E$. Consequently

$$
\mathcal D_\sigma(\sigma_T)=\sigma,\qquad
\mathcal D_\sigma(Y_T)=Y,\qquad
q_{\rm dec}:=\|\rho-\mathcal D_\sigma(\rho_T)\|_1,
\qquad e_T\ge e-q_{\rm dec}.
\tag{1185.4}
$$

The last inequality follows by the triangle inequality and CPTP trace
contraction applied to $\rho_T-Y_T$. It concerns source reconstruction,
not the score residual $\rho-Y$.

The physical normalization distinction of VI 525.1 remains in force.
On a flag with source $A_i=\alpha_i\rho_i$ and reference
$B_i=\beta_i\sigma_i$, define
$Y_i=\sqrt{\sigma_i}(L\otimes I)\sqrt{\sigma_i}$. For positive weights,

$$
A_i-\sqrt{B_i}(L\otimes I)\sqrt{B_i}
=\beta_i[(\alpha_i/\beta_i)\rho_i-Y_i]
=\alpha_i[\rho_i-(\beta_i/\alpha_i)Y_i].
\tag{1185.5}
$$

The normalized bracketed matrices differ; only the weighted physical
products agree. In the tail below, the source rare mass is $\theta q$
whereas the return rare mass is $\theta qL_{00}$. The proof never
substitutes one for the other.

## 1186. The explicit cap and its source-error and actual-debit bounds

**theorem 1186.1 (four-outcome filtered-tail codec).** Let $d\ge1$,
$n=4d$, and let $V_1,V_2$ be arbitrary unitary $d\times d$ matrices.
On $E_h=\mathbb C^4\otimes\mathbb C^d$ define

$$
\begin{gathered}
D=\operatorname{diag}(-3/4,-1/4,1/4,3/4)\otimes I_d,\qquad
R_0=\sqrt{I_n-D^2},\\
C_4=\frac1{\sqrt3}
\begin{pmatrix}0&1&1&1\\-1&0&1&-1\\-1&-1&0&1\\-1&1&-1&0\end{pmatrix},\\
U=(C_4\otimes I_d)\operatorname{diag}(I_d,V_1,V_2,I_d),\qquad
C=R_0U,\qquad
S=\begin{pmatrix}D&C\\C^*&-U^*DU\end{pmatrix}.
\end{gathered} \tag{1186.1}
$$

Choose $0<q\le1/2$, $0<t<1$, put $Q_q=\operatorname{diag}(q,1-q)$,
$A_q=\sqrt{Q_q}\otimes I_n$, and set

$$
\begin{aligned}
\sigma_h&=Q_q\otimes I_n/n,\\
\rho_h&=A_q(I_{2n}+tS)A_q/n=\sigma_h+tH_q,\\
H_q&=\frac1n\begin{pmatrix}
qD&\sqrt{q(1-q)}C\\
\sqrt{q(1-q)}C^*&-(1-q)U^*DU
\end{pmatrix}.
\end{aligned} \tag{1186.2}
$$

Let $E=E_c\oplus E_h$, $\dim E_c=r<\infty$. For $0<\theta<1$, let
$A_c,B_c$ be positive operators on $R\otimes E_c$, each of trace
$1-\theta$, with $\operatorname{supp}A_c\subseteq\operatorname{supp}B_c$.
They may be singular, correlated and noncommuting. Define
$\rho=A_c\oplus\theta\rho_h$ and
$\sigma=B_c\oplus\theta\sigma_h$. For $\theta=1$ omit the head and
take $r=0$. Use their actual global quantities (1185.1), not the isolated
tail likelihood $I_R$.

There is an environmental CPTP map to dimension $r+4$ and a CPTP reverse
such that the completed decoder (1185.3) satisfies

$$
\begin{gathered}
P_T=P,\quad Q_T=Q,\quad 0\le\Delta_T\le\Delta,\quad
\mathcal D_\sigma(\sigma_T)=\sigma,\quad
\mathcal D_\sigma(Y_T)=Y,\quad M(Y)=Y_T,\\
\Delta\ge\theta d_D(t)\ge\frac5{32}\theta t^2>0,\qquad
 d_D(t)=\frac{d(3t/4)+d(t/4)}2,\\
 d(x)=\frac{(1+x)\log(1+x)+(1-x)\log(1-x)}2,\\
q_{\rm dec}\le\theta t\left[q+4\bar r\sqrt{q(1-q)}\right]
\le5\theta t\sqrt q\le\sqrt{160\theta q}\sqrt\Delta,
\qquad \bar r=\frac{\sqrt7+\sqrt{15}}8\le1,\\
\delta=\theta D(\rho_h\Vert\mathcal E_h\rho_h)
\le\frac{\theta t^2B(q)}{2(1-t)},\qquad
\frac\delta\Delta\le\frac{16B(q)}{5(1-t)},\\
B(q)=\frac{5q}{16}+\frac{11}{8}q(1-q)\ell(q),\qquad
\ell(q)=\frac{\log((1-q)/q)}{1-2q},\qquad \ell(1/2)=2.
\end{gathered} \tag{1186.3}
$$

Here $\mathcal E_h$ is the expectation constructed in the proof, extended
as identity on the retained factor when acting on joint matrices.
All bounds are uniform in $d,V_1,V_2$, the head spectra, $\|L\|$ and
the smallest eigenvalue of the global retained reference. In particular
$B(q)=O(q\log(1/q))$ as $q\downarrow0$. No expander-gap hypothesis is
required; inherited expander choices are among the allowed unitaries.

Proof. First verify physical attainability. Direct multiplication gives
$C_4C_4^*=I_4$, hence $U$ is unitary. Since $R_0$ commutes with $D$,
$S=S^*$ and $S^2=I_{2n}$. Its diagonal retained traces vanish because
$\operatorname{Tr}D=\operatorname{Tr}U^*DU=0$. The diagonal
$d\times d$ blocks of $U$ vanish, so $\operatorname{Tr}R_0U=0$ also.
Thus $\operatorname{Tr}_{E_h}S=0$. Both tail states are faithful
densities with actual marginal $Q_q$, and

$$
(1-t)\sigma_h\le\rho_h\le(1+t)\sigma_h,\qquad
\frac{\|D\|_1}{n}=\frac12,\quad
\frac{\|D\|_2^2}{n}=\frac5{16},\quad
\frac{\|C\|_1}{n}=\bar r,\quad
\frac{\|C\|_2^2}{n}=\frac{11}{16}.
\tag{1186.4}
$$

For the channel, let $P_j=U^*(|j\rangle\langle j|\otimes I_d)U$,
$j=1,\ldots,4$. These are orthogonal rank-$d$ projections summing to
$I_n$, the spectral projections of $U^*DU$. Set

$$
\begin{aligned}
T_h(X)&=\sum_{j=1}^4\operatorname{Tr}(P_jX)|j\rangle\langle j|,\\
J_h(Z)&=\sum_{j=1}^4\langle j|Z|j\rangle P_j/d,\\
\mathcal E_h(X)=J_hT_h(X)&=\sum_{j=1}^4
 \frac{\operatorname{Tr}(P_jX)}dP_j.
\end{aligned} \tag{1186.5}
$$

Measurement and state preparation make $T_h,J_h$ CPTP.
Their composite is the unital trace-preserving Hilbert–Schmidt orthogonal
conditional expectation onto $\operatorname{span}\{P_j\}$. It fixes
$I_n$ and $U^*DU$.
On the whole environment, first measure the orthogonal head/tail split,
retain the head isometrically, and apply $T_h$ to the tail. This defines
$T$ on all matrices, discarding cross-summand coherences. A Kraus family
is the head projection into the output head and
$|j\rangle\langle u_{ja}|$, for an orthonormal basis $(u_{ja})_{a=1}^d$
of each $\operatorname{ran}P_j$; their adjoint products sum to $I_E$.
The output dimension is $r+4$. Define $J$ by the reverse split, retaining
the head and applying $J_h$ on tail labels; it too is CPTP on all output
matrices. Write $\mathcal E=\mathrm{id}_R\otimes JT$.

Environmental trace preservation proves the marginal assertion for every
joint input. On the selected pair, $\mathcal E$ fixes $\sigma$ and is
the tracial expectation onto the direct sum of the full head algebra and
$\mathcal B(R)\otimes\operatorname{span}\{P_j\}$. On the tail,
$T_h(I_n/n)=I_4/4$. Substitution in the supported term of (1185.3)
cancels the $Q_q$ roots and gives $\mathrm{id}_R\otimes J_h$;
on the head it is identity on $\operatorname{supp}B_c$. Source support
containment and the outside reference roots put $\rho_T,\sigma_T,Y_T$
in these supported sectors. Consequently

$$
\mathcal D_\sigma(\rho_T)=\mathcal E\rho,\qquad
\mathcal D_\sigma(\sigma_T)=\sigma,\qquad
\mathcal D_\sigma(Y_T)=Y.
\tag{1186.6}
$$

Agreement with $\mathrm{id}_R\otimes J$ is asserted on these physical
labels; the ambient completed decoder need not agree with it on arbitrary
off-support operators. Direct evaluation of the actual tail return gives

$$
Y_{h,\mathrm{global}}=
\theta\sqrt{Q_q}L\sqrt{Q_q}\otimes I_n/n,\qquad
Y_{T,h}=\theta\sqrt{Q_q}L\sqrt{Q_q}\otimes I_4/4.
\tag{1186.7}
$$

The head is unchanged. Thus this class also has the forward identity
$M(Y)=Y_T$, while $\mathcal E(Y)=Y$. The remaining general decoder and
entropy assertions follow from (1185.3)–(1185.4).

To bound the true loss below, pinch the tail source in the retained
$Q_q$ eigenbasis. The reference is fixed, so DPI bounds its divergence
below by that of the pinched source. Its two conditional states are
$(I+tD)/n$ and $(I-tU^*DU)/n$. The spectrum of $D$ is symmetric, so each
conditional divergence is exactly $d_D(t)$. Since $d(0)=d'(0)=0$ and
$d''(x)=1/(1-x^2)\ge1$, one obtains $d_D(t)\ge5t^2/32$.
For $\theta<1$, write
$p_c=\operatorname{Tr}_{E_c}A_c/(1-\theta)$ and
$q_c=\operatorname{Tr}_{E_c}B_c/(1-\theta)$. Direct-sum entropy and
joint convexity at the actual retained pair give

$$
\begin{aligned}
\Delta
&=(1-\theta)D\left(\frac{A_c}{1-\theta}\middle\Vert
                         \frac{B_c}{1-\theta}\right)
  +\theta D(\rho_h\Vert\sigma_h)-D(P\Vert Q)\\
&\ge(1-\theta)\left[
D\left(\frac{A_c}{1-\theta}\middle\Vert\frac{B_c}{1-\theta}\right)
-D(p_c\Vert q_c)\right]+\theta D(\rho_h\Vert\sigma_h)\\
&\ge\theta d_D(t).
\end{aligned} \tag{1186.8}
$$

The bracket is nonnegative by partial-trace DPI. Head logarithms are on
their supports and both terms are finite. At $\theta=1$ only the tail
term remains. Global equality $P=Q$ was not used.

For source reconstruction the head is exact, and the bottom tail residual
vanishes because $\mathcal E_h(U^*DU)=U^*DU$. The normalized tail residual is

$$
\rho_h-\mathcal E_h\rho_h
=\frac tn\begin{pmatrix}
q(D-\mathcal E_hD)&\sqrt{q(1-q)}(C-\mathcal E_hC)\\
\sqrt{q(1-q)}(C-\mathcal E_hC)^*&0
\end{pmatrix}.
\tag{1186.9}
$$

The actual joint residual is $\theta$ times this matrix, with zero head.
Trace-norm contraction gives
$\|D-\mathcal E_hD\|_1\le2\|D\|_1=n$ and
$\|C-\mathcal E_hC\|_1\le2\|C\|_1=2n\bar r$.
For complex non-Hermitian $C$, contraction follows by trace-norm duality
from operator-norm contraction of the adjoint unital CP map. A Hermitian
off-diagonal block matrix with entries $B,B^*$ has trace norm
$2\|B\|_1$. The block triangle inequality therefore proves the first
source bound in (1186.3). Use $q\le\sqrt q$, $1-q\le1$, $\bar r\le1$
for the second. Squaring and applying (1186.8) gives
$q_{\rm dec}^2\le160\theta q\Delta$. No bound on the return's rare
population or on $L$ enters this calculation.

For the actual debit, the decoded tail states have blocks
$\sum_j X_j\otimes P_j/d$. The compressed states have the same retained
matrices $X_j$ on scalar labels. Their relative entropies agree because
the $\log d$ multiplicity terms cancel. The head is unchanged, so

$$
D(\rho_T\Vert\sigma_T)=D(\mathcal E\rho\Vert\sigma),\qquad
\delta=D(\rho\Vert\mathcal E\rho)
       =\theta D(\rho_h\Vert\mathcal E_h\rho_h).
\tag{1186.10}
$$

Indeed the supported logarithms of $\sigma$ and $\mathcal E\rho$
belong to the expectation algebra. Trace orthogonality gives
$D(\rho\Vert\sigma)-D(\mathcal E\rho\Vert\sigma)
=D(\rho\Vert\mathcal E\rho)$; the direct sums cancel common masses.
Support containment on the head and faithfulness on the tail justify
all logarithms. The retained subtraction $D(P\Vert Q)$ is identical
before and after compression. Thus (1186.10) is the removed Umegaki
loss itself.

For the quantitative bound let
$g_Z(X)=\operatorname{Tr}X\,\mathrm D\log_Z[X]$ for Hermitian $X$ and
$Z>0$. In a $Z$ eigenbasis its coefficients are
$(\log z_a-\log z_b)/(z_a-z_b)$, continued as $1/z_a$ at equality.
Equivalently,

$$
g_Z(X)=\int_0^\infty
\operatorname{Tr}X(Z+sI)^{-1}X(Z+sI)^{-1}\,ds.
\tag{1186.11}
$$

If $Z\ge c\sigma_h$, inverse order gives
$(Z+sI)^{-1}\le c^{-1}(\sigma_h+(s/c)I)^{-1}$.
Vectorizing the quadratic form in (1186.11) represents it by the positive
tensor product of this inverse and its transpose. Tensor-product order
bounds the integrand by $c^{-2}$ times the reference integrand at $s/c$;
the change of variable $s=cu$ yields
$g_Z(X)\le c^{-1}g_{\sigma_h}(X)$, without a commutativity assumption.

Put $X=H_q-\mathcal E_hH_q$. Both endpoints $\rho_h$ and
$\mathcal E_h\rho_h$, and their joining segment, are at least
$(1-t)\sigma_h$. For $f(Z)=\operatorname{Tr}Z\log Z$, the Bregman
remainder between equal-trace endpoints is their relative entropy.
Taylor integration has second derivative $t^2g_Z(X)$ and kernel integral
$1/2$, hence

$$
D(\rho_h\Vert\mathcal E_h\rho_h)
\le\frac{t^2}{2(1-t)}g_{\sigma_h}(X).
\tag{1186.12}
$$

In the retained eigenbasis the surviving diagonal metric weight is $n/q$,
and the off-diagonal weight is $n\ell(q)$. Consequently the exact metric is

$$
\begin{aligned}
g_{\sigma_h}(X)
&=\frac qn\|D-\mathcal E_hD\|_2^2
 +\frac{2q(1-q)\ell(q)}n\|C-\mathcal E_hC\|_2^2\\
&\le\frac{5q}{16}+\frac{11}{8}q(1-q)\ell(q)=B(q).
\end{aligned} \tag{1186.13}
$$

The inequality uses Hilbert–Schmidt projection contraction and (1186.4).
The diagonal weight $q$ and coherent weight $q(1-q)\ell(q)$ are distinct.
The logarithm cannot be discarded when $q\downarrow0$. Combining
(1186.10)–(1186.13) proves the debit bound; dividing by (1186.8) proves
the ratio bound. This completes the ordinary proof. $\square$

## 1187. Conditional strict-score transfer and one common tensor reverse

**corollary 1187.1 (strict transfer under a supplied premise).** For the
actual full pair of Theorem 1186.1, suppose
$e^2>(6+\eta)\Delta$, $\eta>0$. Set
$a_\eta=\sqrt{6+\eta}-\sqrt{6+\eta/2}$. If

$$
\sqrt{160\theta q}\le a_\eta,
\tag{1187.1}
$$

then the displayed cap-$r+4$ codec has $\Delta_T>0$ and
$e_T^2/\Delta_T>6+\eta/2$. A more permissive sufficient condition is

$$
\frac{q_{\rm dec}}{\sqrt\Delta}
\le\sqrt{6+\eta}
-\sqrt{6+\eta/2}\sqrt{1-\delta/\Delta}.
\tag{1187.2}
$$

Proof. Equations (1185.4) and (1186.3), under (1187.1), give
$e_T\ge e-a_\eta\sqrt\Delta>
\sqrt{6+\eta/2}\sqrt\Delta$. Zero output loss would force $e_T=0$.
Divide by $0<\Delta_T\le\Delta$. Under (1187.2) the same argument gives
$e_T>\sqrt{(6+\eta/2)(\Delta-\delta)}$, and again excludes zero loss.
The exact inherited signed-surplus identity (VI Lemma 521.1), with
$\lambda=e-e_T$ and any threshold $s>0$, is

$$
(e_T^2-s\Delta_T)-(e^2-s\Delta)
=s\delta-2e\lambda+\lambda^2.
\tag{1187.3}
$$

The debit has a positive sign. These are sufficient tests; failure of a
test gives no obstruction. This strict-transfer algebra consumes the
previous decoder/error-budget mechanism and supplies no strict seed.
$\square$

**corollary 1187.2 (explicit common reverse in a bounded true-loss window).**
For every integer $N\ge1$, the same completed decoder tensor power is
exact on $\sigma_T^{\otimes N}$ and $Y_T^{\otimes N}$, and

$$
\begin{aligned}
h\left(\rho^{\otimes N},
 \mathcal D_\sigma^{\otimes N}(\rho_T^{\otimes N})\right)
&\le\sqrt{N\delta/2}\\
&\le\sqrt{\frac{8B(q)}{5(1-t)}\,N\Delta}.
\end{aligned} \tag{1187.4}
$$

This bounds the optimized common reverse deficiency for either binary
experiment $(\rho_T^{\otimes N},Y_T^{\otimes N})$ toward
$(\rho^{\otimes N},Y^{\otimes N})$, or the analogous source/reference
experiment. Here deficiency means the infimum over one common CPTP reverse
of the maximum half-trace label error; joint decoders are allowed.
The forward deficiency is zero for both experiments. More strongly, one
common reverse supplies the displayed error bound simultaneously for the
source, reference and actual-return triple.

Proof. Equation (1186.6) gives the decoded source $(\mathcal E\rho)^{\otimes N}$.
Relative-entropy additivity and (1186.10) give
$D(\rho^{\otimes N}\Vert(\mathcal E\rho)^{\otimes N})=N\delta$.
Natural-log Pinsker gives the first inequality, and (1186.3) the second.
The other two labels are exact by (1185.4). The common forward
$M^{\otimes N}$ is exact on all labels because this class has
$M(Y)=Y_T$. The environment-only reverse
$(\mathrm{id}_R\otimes J)^{\otimes N}$ also agrees on the physical labels.
No tensor conclusion is inferred merely from small one-copy trace error.
$\square$

For any array in this class with $r$ uniformly bounded, $q\to0$,
$t\le t_*<1$ and bounded $N\Delta$, the right side of (1187.4) tends
to zero uniformly in the tail dimension and the global reference spectrum.
This includes simultaneous $\Delta\to0$ and arbitrary rank escape.
The cap $r+4$ is per copy: the displayed tensor encoder has total output
environment dimension $(r+4)^N$, not a fixed joint register for all $N$.
Thus retained filtering of this particular balanced-expander construction
cannot supply a positive reverse-deficiency floor in that window.

## 1188. Nonvacuity, the two populations, and the conditional seed boundary

**proposition 1188.1 (faithful simultaneous-collapse arrays below six).**
Take $\theta=1$, $r=0$, $q_j=j^{-2}$, $t_j=j^{-1}$, $j\ge2$, and
arbitrary $d_j\to\infty$. Then the physical pair of Theorem 1186.1 has
both joint ranks $2n_j$, global $\lambda_{\min}(Q)=q_j\to0$, and

$$
\Delta_j\asymp j^{-2},\qquad
q_{{\rm dec},j}/\sqrt{\Delta_j}\le\sqrt{160}/j,\qquad
\delta_j/\Delta_j=O(\log j/j^2).
\tag{1188.1}
$$

For every fixed $\Lambda>0$,
$N_j=\lfloor\Lambda/\Delta_j\rfloor$ is positive for all sufficiently
large $j$, has $N_j\Delta_j\to\Lambda$, and has vanishing common reverse deficiency under
(1187.4). Its ordinary score is at most two.

Proof. The lower loss bound is (1186.3). The same entropy-Hessian integration
starting at $\sigma_h$ gives
$D(\rho_h\Vert\sigma_h)\le t^2/[2(1-t)]$:
$g_{\sigma_h}(H_q)\le\operatorname{Tr}H_q\sigma_h^{-1}H_q=1$.
For the first inequality, the reciprocal logarithmic mean is bounded by
the arithmetic mean of reciprocals, applied to the symmetric eigenbasis
sum. For the equality, substitute $H_q=A_qSA_q/n$ and $S^2=I$.
Here $P=Q_q$, so $\Delta=D(\rho_h\Vert\sigma_h)$ and the two-sided
bounds give $\Delta_j\asymp j^{-2}$. Faithfulness, ranks and the other
bounds follow from Theorem 1186.1. Since $\Delta_j\to0$, rounding the
copy count changes $N_j\Delta_j$ by at most $\Delta_j$.
The tail's actual return is $\sigma_h$, and Pinsker gives
$\|\rho_h-\sigma_h\|_1^2/\Delta\le2$. This is no above-six witness.
$\square$

**example 1188.2 (source and return populations).** The populations can
separate even with a bounded head.
Take $r=1$, $\theta=1/2$, $B_c=Q_q/2$ and
$A_c=|0\rangle\langle0|/2$. The actual global marginals are
$Q=Q_q$ and $P=\operatorname{diag}((1+q)/2,(1-q)/2)$, so
$L_{00}=(1+q)/(2q)$. The tail's rare source mass is $q/2\to0$, while
its actual rare return mass is $(1+q)/4\to1/4$. The head is supported
and the reference is faithful. The codec bounds remain valid because
the return is transported exactly, without a small-return-tail estimate.
This fixture supplies no strict seed either.

**remark 1188.3 (conditional seed attachment).** Suppose
a faithful finite seed $(\rho_0,\sigma_0)$ on
$R\otimes\mathbb C^r$ is supplied, with positive true loss and score
strictly above six. Put $\xi_q=Q_q\otimes I_r/r$ and

$$
A_c=\rho_0-\theta\xi_q,\qquad
B_c=\sigma_0-\theta\xi_q,\qquad
0<\theta<\min\{1,r\lambda_{\min}(\rho_0),
                    r\lambda_{\min}(\sigma_0)\}.
\tag{1188.2}
$$

Since $\|\xi_q\|\le1/r$, both head blocks are positive with mass
$1-\theta$, uniformly in $q$. Appending the $\theta$ tail restores
exactly the seed's original retained $P,Q$. As $\theta\downarrow0$,
head roots and supported logarithms converge uniformly for
$0<q\le1/2$; the actual likelihood is the seed's fixed $L$.
For $0<t\le t_*<1$, the tail divergence is bounded by
$\theta t_*^2/[2(1-t_*)]$, its source trace is $\theta$, and its return
trace is $\theta\operatorname{Tr}(Q_qL)\le\theta\|L\|$.
Thus the actual loss and error converge uniformly to those of the seed.
A strict margin persists for sufficiently small fixed $\theta$.
Taking $q$ small enough for (1187.1) then proves strict-score retention
at cap $r+4$ for arbitrary $n$. This is conditional nonemptiness of the
strict subcase, not construction of a seed. Its global $Q$ stays fixed.
A variable strict head producing simultaneous global marginal collapse,
small loss and rank escape would need a separate positivity and strictness
proof; no such strict array is supplied here.

## 1189. Antecedents, reviewed provenance, target and outstanding scope

**文献表态。** Theorem 1186.1 and its displayed consumers are
`repo-derived`. The specific additional content is the four-spectral-value
measurement preserving $U^*DU$, attached to an arbitrary bounded head,
with the global-likelihood-independent normalized source bound
$\sqrt{160\theta q}$, relative actual-debit bound
$16B(q)/[5(1-t)]$, and explicit bounded-$N\Delta$ reverse bound.
The independent audit did not locate this filtered-tail statement in the
specified antecedents. That is a local source comparison, not an exhaustive
Theory search or an external-priority claim.

VI 486.1–486.2 supplies the actual retained quantities and supported
completed reference decoder. VI 491.1–491.2 already gives the signed binary
drift $t_F-j$ and conditional two-flag strict transfer, with the original
joint-cut sign deficit. XXII Corollary 1178.1 explicitly credits that
antecedent, including arbitrary block dimensions and singular support.
The present cap-$r+4$ construction neither replaces those hypotheses nor
reproves cap two as a new result. VI §§504–506 supplies quotient Pythagoras,
source stability and the common collective-decoder mechanism. VI §514
already uses tracial conditional expectations, exact entropy cancellation,
Hessian integration and tensor Pinsker. VI Lemma 521.1 supplies (1187.3),
VI §523 already exhibits strict-score improvement with positive decoder
error, and VI 525.1 supplies correlated-tail mass normalization and the
local source-decoder mechanism. These mechanisms retain their attribution.

IV §§367–370 gives the inherited balanced hard block, all-small-cap
recovery obstructions and conditional strict twins. VI §§511–515 proves
actual loss and copywise reverse-deficiency floors in its balanced
$Q=I/2$ window; VI §§516–519 treats joint environmental acquisition.
Their hypotheses differ from this retained filter: the preserved dominant
bottom block leaves residual metric weights $q$ and
$q(1-q)\ell(q)$, both tending to zero. There is no contradiction and
no new expander construction or gap proof. The positive theorem holds
for every displayed unitary choice.

In particular IV Theorem 368.1 already proves, conditional on a finite
above-six seed, hard twins defeating every bounded-cap reference-exact
reverse at the specified small coefficient $a_\eta$, for one fixed
positive margin chosen there. Its preliminary faithful-seed smoothing
reduction is explicit at the pin. This known conditional decoder obstruction
is not a new theorem of this append. The same theorem's item 4 and
(368.6)–(368.7) gives a cap-$r+1$ encoder retaining strict score while
violating that decoder budget. Thus decoder-budget obstruction does not
refute score-only localization. The author's logical reduction of a
universal decoder assertion at that coefficient to absence of strict seeds
is inherited; it is not a resolution of $C(2)=6$.

The author records Library antecedents
`Library/Divergence/meiburg2026relative.md` (supported DPI) and
`Library/QuantumStates/meiburg2026singulartensorrecovery.md`
(product-reference supports and tensor logarithms). Its
`literature-check.json` records landing-page checks for Petz
[quant-ph/0209053](https://arxiv.org/abs/quant-ph/0209053), Hastings
[0706.0556](https://arxiv.org/abs/0706.0556), Frenkel
[2208.12194](https://arxiv.org/abs/2208.12194), and
Junge–Renner–Sutter–Wilde–Winter
[1509.07127](https://arxiv.org/abs/1509.07127).
Their recorded roles are equality/recovery, expander existence, entropy
calculus and the ordinary-versus-averaged recovery distinction. This
rendering performs no new external-literature verification; it attributes
the actual hard construction and gap to IV §367 and its audit, rather
than directly to Hastings.

**产地。** The ordinary argument is by the Codex CLI author identified in
`petz-decoder/proof.txt`; the separate Codex CLI audit in
`petz-tail-audit/audit.txt` approves the restricted theorem and both
corollaries with scope and novelty qualifications. The sequence was author
proof, independent audit, then this single Codex CLI editorial rendering.
This preparation uses the local `theory-volume-template` and
`codex-theory-ingest` instructions in the runner's implementation stage.
No additional reviewer, Pro or delegation was used for this rendering;
the supplied audit is not represented as a new review or a different-model
consensus. Original author/reviewer bytes and source licenses remain at
their supplied durable paths; no authorship is reassigned.

Reviewed byte identities (SHA-256; file names relative to the supplied
`continuation-dec12` input directory) are:

| Input | Bytes | SHA-256 |
| --- | ---: | --- |
| `petz-decoder/proof.txt` | 25466 | `29702b7a65c83bd2f803d89a0f0ab92f707b30e4bfcd3cdb7809876369b5efef` |
| `petz-decoder/replay.py` | 9444 | `4734e2bb11306130c36d652f4a33e5064cfb736230e7610e762b5602ef0967b4` |
| `petz-tail-audit/audit.txt` | 15549 | `75643dc9cea02f1de44fcb4e13f1594af34e85f1926aed85f343b147a26c4a86` |
| `petz-tail-audit/independent_check.py` | 7842 | `ec90d1d17287c228b183b41601ee4c41d678aa7284e8d8a6a06b380302d496b5` |

**核验边界。** The supplied audit actually reran the author replay and
records 6,031 exact scalar/entry checks at $n=4,8$, including the global
likelihood, both populations, physical return, decoder and HS constants.
Its additional independent singular-head fixture records 1,608 exact
entry equalities: $r=2$, head reference rank three, global $P\ne Q$,
off-diagonal $L$, and output reference rank eleven in dimension twelve,
including the completion on the support complement. Independent rational
log bounds check the displayed scalar enclosures at $q=10^{-2},10^{-4},
10^{-8}$. These are the supplied audit's execution results, not fresh
replays by this rendering attempt. Finite checks do not prove the
quantified entropy inequalities, expander gaps, strict seeds or novelty;
the ordinary proofs above supply the quantified statements. Exact Git
blob comparison at the new pin confirms all six cited manuscript/Library
hashes from the audit manifest. No Lean/kernel verification, frozen
coverage, intake or official acceptance is claimed by preparation.

**Formalization target and queue.** The precise proposed primary target is
Theorem 1186.1: for every displayed finite physical pair and arbitrary
$V_1,V_2$, construct the common environmental CPTP encoder and completed
reference reverse, prove transport of all physical labels, the true-loss
lower bound and every source/debit constant in (1186.3). Corollary 1187.2
is its tensor consequence. This is a proposed ordinary-proof formalization
target, not an existing frozen declaration or registered atom. Source intake
and a canonical atom ID remain for a publication owner; no queue entry is
created here.

The reducing environmental split, bounded head dimension, tracial tail
reference and specified four-valued dominant block are substantive
hypotheses. The uniform tensor-window limit additionally requires
$t\le t_*<1$. No argument puts arbitrary strict inputs in this class or
approximates them with the required weighted errors. Cross-summand reference
coherence, arbitrary dominant spectral complexity and arbitrary correlated
tails remain outside the result. A strict simultaneous global-collapse,
small-loss, rank-escape obstruction has not been constructed.
XXII Open hypothesis 1183.1 (unrestricted strict-excess score localization),
existence or exclusion of above-six seeds, and Base Open Problem 8.1
($C(2)=6$) remain open. As in #1235, this is a scoped supplement to
[request #1751](https://github.com/the-omega-institute/trureturing-requests/issues/1751)
(the unrestricted finite-channel retained-rank-two coefficient) and
[request #1152](https://github.com/the-omega-institute/trureturing-requests/issues/1152)
(the specified binary Gibbs copywise-cap obstruction), and resolves
neither request. No request or external publication state is changed.

## 追加锚（本行以下为增补区）

## 1190. Score-paid erasure: physical setup and a signed block estimate

This append gives two complementary, independently approved ordinary
proofs from `petz-score-witness-budget/proof.txt` and
`petz-coherent-paid-erasure/proof.txt`, followed by an exact verification
of the latter's `sharp-ratio.txt`. All antecedent locators refer to Theory
[`aca843a789e4e279346b38c349f39ba24a06f3fd`](https://github.com/the-omega-institute/trureturing-source-theories/tree/aca843a789e4e279346b38c349f39ba24a06f3fd/docs/develop/theory).
Base denotes `ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md`;
IV, VI and XXII denote its corresponding continuation volumes. This batch
follows XXII §1189 and changes no prior assertion or byte.

Use retained-first order $R\otimes E$, $R=\mathbb C^2$, natural logarithms,
unhalved trace norms, and supported inverses and logarithms. For densities
with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$, set

$$
\begin{gathered}
P=\operatorname{Tr}_E\rho,\quad Q=\operatorname{Tr}_E\sigma,\quad
L=Q^{-1/2}PQ^{-1/2},\quad Y=\sqrt\sigma(L\otimes I_E)\sqrt\sigma,\\
e=\|\rho-Y\|_1,\qquad
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q).
\end{gathered} \tag{1190.1}
$$

For environmental CPTP $T$ and $M=\mathrm{id}_R\otimes T$, recompute
$Y_T=\sqrt{M\sigma}(L\otimes I)\sqrt{M\sigma}$, $e_T=\|M\rho-Y_T\|_1$,
and $\Delta_T=D(M\rho\Vert M\sigma)-D(P\Vert Q)$. Write
$\delta=\Delta-\Delta_T$, $\ell=e-e_T$ and $F_c=e^2-c\Delta$.
Both actual marginals are unchanged, both full returns are densities,
$0\le\Delta_T\le\Delta$, and supported Petz equality gives
$\Delta_T=0\Rightarrow e_T=0$ (VI 486). The inherited balance is

$$
F_{c,T}-F_c=c\delta-(e+e_T)\ell,\qquad e,e_T\le2.
\tag{1190.2}
$$

Throughout, $E=E_h\oplus\mathbb C^n$, $r=\dim E_h\ge1$,
$0<\theta<1$, and the head blocks $A_h,B_h\ge0$ have trace $1-\theta$
and $\operatorname{supp}A_h\subseteq\operatorname{supp}B_h$.
They may be singular, correlated and noncommuting. Both labels reduce
this environmental split; coherence across the split is excluded.
The tail labels below have marginal $I_R/2$. Thus the actual $P,Q$ are
faithful and depend on the head and $\theta$, not on tail size or
perturbations. In their actual likelihood eigenbasis write
$L=\operatorname{diag}(1-\alpha,1+\beta)$, with
$0<\alpha<1$, $\beta>0$, $g=\alpha+\beta$. Choosing this algebraic
basis does not authorize the encoder to act on $R$.

The inherited one-flag erasure keeps the head and traces out the tail:

$$
T(X)=(\Pi_hX\Pi_h)|_{E_h}\oplus
       \operatorname{Tr}(\Pi_nX\Pi_n)|f\rangle\langle f|.
\tag{1190.3}
$$

The kept inclusion and $|f\rangle\langle u|$ for a tail orthonormal basis
are Kraus operators whose adjoint products sum to $I_E$. This is
environmental CPTP on all matrices, including cross-summand inputs, with
output dimension $r+1$. On either class below its output labels are
$A_h\oplus\theta I_R/2$ and $B_h\oplus\theta I_R/2$.
Put $Y_h=\sqrt{B_h}(L\otimes I_r)\sqrt{B_h}$ and
$a_h=\|A_h-Y_h\|_1$. Then

$$
Y_T=Y_h\oplus\theta L/2,\quad
e_T=a_h+\theta g/2>0,\quad
\Delta_T=D(A_h\Vert B_h)-D(P\Vert Q)>0.
\tag{1190.4}
$$

Here relative entropy on the equal-trace supported head blocks has its
usual trace formula; positivity of the displayed difference follows
from DPI for the full normalized output and its equality case, not DPI
with the wrong head marginals. All losses are finite. There is no uniform
lower bound on $\Delta_T$ as the head and $\theta$ vary.

**lemma 1190.1 (signed block excess).** If $C,D\ge0$ are $n$ by $n$
with $C\ge uI$, $D\ge wI$, $u,w>0$, and $Z$ is arbitrary, then

$$
0\le\left\|\begin{pmatrix}C&Z\\Z^*&-D\end{pmatrix}\right\|_1
       -\operatorname{Tr}C-\operatorname{Tr}D
\le\frac{2\|Z\|_2^2}{u+w}. \tag{1190.5}
$$

The first inequality is strict if $Z\ne0$; $\|\cdot\|_2$ is the
Hilbert--Schmidt norm. No blocks need commute.

Proof. The Schur complement gives inertia $(n,n)$. For the rank-$n$
positive spectral projection $V$, let
$t=\operatorname{Tr}V_{22}=\operatorname{Tr}(I-V_{11})$.
Projection multiplication gives $\|V_{21}\|_2^2\le t$. Hence the positive
spectral trace minus $\operatorname{Tr}C$ is at most
$-(u+w)t+2\|Z\|_2\sqrt t\le\|Z\|_2^2/(u+w)$.
Converting to trace norm doubles this bound. The trial projection
$\operatorname{diag}(I,0)$ gives nonnegativity. Equality would make it
the unique positive spectral projection, forcing $Z=0$.

## 1191. Quadratic witness loss on the inherited balanced tracial tail

For $n=4d$, $d\ge1$, use the IV 367 involution, written explicitly as

$$
\begin{gathered}
D_0=\operatorname{diag}(-3/4,-1/4,1/4,3/4)\otimes I_d,
\quad R_0=\sqrt{I-D_0^2},\\
C_4=\frac1{\sqrt3}\begin{pmatrix}
0&1&1&1\\-1&0&1&-1\\-1&-1&0&1\\-1&1&-1&0
\end{pmatrix},\quad
V=(C_4\otimes I_d)\operatorname{diag}(I_d,V_1,V_2,I_d),\\
S_n=\begin{pmatrix}D_0&R_0V\\V^*R_0&-V^*D_0V\end{pmatrix},
\qquad V_1,V_2\text{ arbitrary unitary}.
\end{gathered} \tag{1191.1}
$$

Direct multiplication gives $S_n=S_n^*$, $S_n^2=I$,
$\operatorname{Tr}_E S_n=0$, $\|D_0\|=3/4$ and
$\|R_0V\|_2^2=11n/16$. No expander assumption is used in the next theorem.

**theorem 1191.1 (tracial low-amplitude paid erasure).** In the setup of
§1190 take
$\rho=A_h\oplus\theta(I+\varepsilon S_n)/(2n)$ and
$\sigma=B_h\oplus\theta I/(2n)$, orienting (1191.1) in the actual $L$
basis. Suppose $0<\varepsilon\le1/32$,
$\alpha,\beta\ge1/4$ and $g\ge1$. The channel (1190.3) satisfies

$$
\begin{gathered}
M(Y)=Y_T,\quad 0<\Delta_T<\Delta<\infty,\quad
\delta=\theta d(\varepsilon)>\theta\varepsilon^2/2,\\
0<\ell\le\frac{11\theta\varepsilon^2}{16(g-3\varepsilon/2)}
             \le\frac{44}{61}\theta\varepsilon^2,\\
F_{c,T}-F_c>\theta\varepsilon^2(c/2-176/61)
            \ge\frac7{61}\theta\varepsilon^2\quad(c\ge6),\\
d(x)=\tfrac12[(1+x)\log(1+x)+(1-x)\log(1-x)].
\end{gathered} \tag{1191.2}
$$

Proof. Recomputing gives $Y=Y_h\oplus\theta(L\otimes I_n)/(2n)$,
so benchmark transport holds here. Direct-sum logarithms and the $n$
eigenvalues of each sign of $S_n$ give the exact debit
$\delta=\theta d(\varepsilon)$. Since $d(0)=d'(0)=0$ and
$d''(x)=1/(1-x^2)$, integration gives the strict inequality
$d(\varepsilon)>\varepsilon^2/2$ for positive $\varepsilon$.
This is the strictness clarification required by the independent audit.
The residual tail matrix is

$$
\begin{pmatrix}
\alpha I+\varepsilon D_0&\varepsilon R_0V\\
\varepsilon V^*R_0&-\beta I-\varepsilon V^*D_0V
\end{pmatrix}. \tag{1191.3}
$$

Its positive/negative diagonal floors are
$\alpha-3\varepsilon/4$, $\beta-3\varepsilon/4>0$; both diagonal
perturbations have trace zero. Apply Lemma 1190.1 and divide by $2n$.
The off-diagonal HS square is $11n\varepsilon^2/16$ and
$g-3\varepsilon/2\ge61/64$. Strict loss follows from $R_0V\ne0$.
Equation (1190.2), $e+e_T\le4$ and the strict debit bound prove (1191.2).

For a supplied actual score $s=e^2/\Delta\ge6$, taking $c=s$ yields
$S_T=e_T^2/\Delta_T>s+7\theta\varepsilon^2/(61\Delta_T)>s$.
Conversely, an actual output bound $e_T^2\le6\Delta_T$ implies
$e^2<6\Delta-(7/61)\theta\varepsilon^2$. Finite cap alone does not
supply that output bound.

For a physical example take $r=1$, $\theta=1/10$,
$A_h=\operatorname{diag}(1/5,7/10)$ and $B_h=(9/20)I_R$.
Then $P=\operatorname{diag}(1/4,3/4)$, $Q=I_R/2$ and
$\alpha=\beta=1/2$. Its classical output satisfies
$e_T^2\le2\Delta_T$ by Pinsker, so these inputs remain below six.

The inherited completed reference reverse (VI 486) reconstructs the
physical kept head and appends $I_n/n$ on the erased tail; its source
error here is exactly $\theta\varepsilon$, distinct from the quadratic
score-witness loss. For IV 367's available expander choices, its inherited
all-small-cap contrast contraction has $g_{\rm exp}=1/1280000$:
for every cap $k$, available $n\ge2k$, and environmental encoder $T'$ of
that cap, every joint decoder $J$ obeys

$$
\|\rho-J(\mathrm{id}\otimes T')\rho\|_1+
\|\sigma-J(\mathrm{id}\otimes T')\sigma\|_1
\ge\theta\varepsilon g_{\rm exp}. \tag{1191.4}
$$

This follows by contraction on the head and the inherited contrast gap
on the tail, then the triangle inequality. For reference-exact $J$ it
is a source-error bound; it is not a score obstruction. Conditional on
a fixed strict input in this class, its score is independent of the
twists and $d$: joint conjugation by $\operatorname{diag}(I,V^*)$ gives
$v=\frac18\sum_{t\in\{-3/4,-1/4,1/4,3/4\}}
\sqrt{g^2+4g\varepsilon t+4\varepsilon^2}$ and $e=a_h+\theta v$.
That conjugation is not an environmental encoder. Choose one $\eta>0$
with $\eta<s-6$ and
$(\sqrt{6+\eta}-\sqrt{6+\eta/2})\sqrt\Delta
 <\theta\varepsilon g_{\rm exp}$ before quantifying over $k,n,T'$.
Then (1191.4) defeats this sufficient source-decoder margin, while the
cap-$r+1$ erasure increases the actual score. No strict input or one
fixed $n$ against all caps is inferred; expander existence and the gap
remain attributed to IV 367–368, not to this append.

## 1192. General noncommuting perturbations and coherent reference tails

**theorem 1192.1 (coherent signed loss paid by the actual debit).** In
§1190 let $n\ge1$, $A=A^*$, $B=B^*$, $\|A\|,\|B\|\le1$ and
$\operatorname{Tr}_E A=\operatorname{Tr}_E B=0$. With
$0<\varepsilon<1/2$, put $U=I+\varepsilon A$, $S=I+\varepsilon B$,
$G=\sqrt S$ and
$\rho=A_h\oplus\theta U/(2n)$,
$\sigma=B_h\oplus\theta S/(2n)$. No commutation between $A,B,L$
or their blocks is assumed. Define

$$
K=2+2\max(\alpha,\beta),\quad
g_0=g-2K\varepsilon,\quad b_0=|\alpha-\beta|+g\varepsilon,\quad
C_*=g_0-b_0^2/g. \tag{1192.1}
$$

Assume $\alpha>K\varepsilon$, $\beta>K\varepsilon$, $C_*>0$.
The same channel (1190.3) preserves both actual $P,Q$ and satisfies

$$
\begin{gathered}
0<\Delta_T\le\Delta<\infty,\qquad
\delta=\theta D(U/(2n)\Vert S/(2n)),\\
\frac{\theta\varepsilon^2\|A-B\|_2^2}{4n(1+\varepsilon)}
\le\delta\le
\frac{\theta\varepsilon^2\|A-B\|_2^2}{4n(1-\varepsilon)},\qquad
\ell_+\le\frac{2(1+\varepsilon)}{C_*}\delta.
\end{gathered} \tag{1192.2}
$$

If also $C_*>4(1+\varepsilon)/3$, then for every $c\ge6$,

$$
F_{c,T}-F_c\ge
\left[c-\frac{8(1+\varepsilon)}{C_*}\right]\delta.
\tag{1192.3}
$$

This is strictly positive when $A\ne B$. At $A=B$, $\delta=0$ and
nondecrease still holds; the signed loss need not be positive.

Proof. Direct roots give
$Y=Y_h\oplus\theta G(L\otimes I_n)G/(2n)$, whereas $Y_T$ is
(1190.4). In general $M(Y)\ne Y_T$. Put $D=A-B$,
$J=\operatorname{diag}(\alpha I_n,-\beta I_n)$,
$H=U-G(L\otimes I_n)G=\varepsilon D+GJG$, and $Z=G_{-+}$.
Centering gives $\operatorname{Tr}D_{ii}=0$ and
$\operatorname{Tr}(G^2)_{ii}=n$. Exact block multiplication yields

$$
\operatorname{Tr}H_{--}=\alpha n-g\|Z\|_2^2,\quad
\operatorname{Tr}H_{++}=-\beta n+g\|Z\|_2^2,\quad
\ell=\theta\left(\frac{\|H\|_1}{2n}-\frac g2\right).
\tag{1192.4}
$$

Thus the signed diagonal trace is $ng-2g\|Z\|_2^2$. Its negative
correction must be retained even when the benchmark drifts.
Functional calculus gives
$\|G-I\|\le\varepsilon/(1+\sqrt{1-\varepsilon})\le\varepsilon$,
$\|G\|\le\sqrt{1+\varepsilon}$ and
$\|GJG-J\|\le2\max(\alpha,\beta)\varepsilon$.
The last inequality uses
$(1+\sqrt{1+\varepsilon})/(1+\sqrt{1-\varepsilon})<2$.
Hence $\|H-J\|\le K\varepsilon$, giving the asserted positive
diagonal floors. The exact off-diagonal formula is
$H_{-+}=\varepsilon D_{-+}+\alpha G_{--}Z-\beta ZG_{++}$.
Subtracting $I$ from its diagonal $G$ blocks proves
$\|H_{-+}\|_2\le x+b_0y$, where
$x=\varepsilon\|D_{-+}\|_2$, $y=\|Z\|_2$. Lemma 1190.1 now gives

$$
\frac{\|H\|_1}{2n}-\frac g2
\le\frac1n\left[\frac{(x+b_0y)^2}{g_0}-gy^2\right]
\le\frac{x^2}{nC_*}. \tag{1192.5}
$$

The final concave quadratic has maximizer
$y=xb_0/(gg_0-b_0^2)$ and maximum $x^2/C_*$. In particular the
bound remains valid at $D=0$, without dividing by $\delta$.
The entropy debit is exact by direct sums and unchanged retained
subtraction. For $X_t=S+t\varepsilon D$ all eigenvalues are in
$[1-\varepsilon,1+\varepsilon]$. In an $X_t$ eigenbasis the Hessian
of $\operatorname{Tr}X\log X$ is
$\sum_{ij}|(\varepsilon D)_{ij}|^2\log[x_i,x_j]$, with divided
differences between $1/(1+\varepsilon)$ and $1/(1-\varepsilon)$.
Its exact Bregman integral has weight $1-t$ and integral $1/2$;
division by $2n$ proves the two entropy bounds. Use
$\|D\|_2^2\ge2\|D_{-+}\|_2^2$ in (1192.5) to obtain (1192.2),
then (1190.2) to obtain (1192.3). Equation (1190.4) supplies the
positive output gap independently of any strict-input premise.

Under the strict $C_*$ condition, a supplied score $s\ge6$ satisfies
$S_T\ge s+[s-8(1+\varepsilon)/C_*]\delta/\Delta_T\ge s$,
strictly if $A\ne B$. Thus a supplied $s>6+\eta$ keeps that threshold.
An actual output bound $e_T^2\le6\Delta_T$ instead yields
$e^2\le6\Delta-[6-8(1+\varepsilon)/C_*]\delta$.
All constants are uniform in $n$ and in coalescing noncommuting
perturbations; the cap $r+1$ retains its head dependence.

Since $C_*(0)=4\alpha\beta/g$, the convenient sufficient condition
$1/\alpha+1/\beta<3$ gives a nonempty sufficiently small amplitude
interval. It is more restrictive than Theorem 1191.1: its example
$\alpha=\beta=1/2$ fails this coherent surplus criterion. Physical
nonemptiness follows from
$P=\operatorname{diag}(1/6,5/6)$,
$Q=\operatorname{diag}(2/3,1/3)$, $0<\theta<1/3$, and heads
$(P-\theta I/2)\otimes\tau$, $(Q-\theta I/2)\otimes\tau$ for any
environmental head density $\tau$. Here $\alpha=3/4$, $\beta=3/2$,
$K=5$, $C_*=2-(23/2)\varepsilon-(9/4)\varepsilon^2$; every
$0<\varepsilon\le1/32$ satisfies the strict criterion. For instance
$A=Z_R\otimes Z_E$, $B=X_R\otimes Z_E$ are centered, norm-one,
anticommuting perturbations with coherent reference. At $\theta=1/10$,
$\varepsilon=1/100$, the supplied independent audit computes an actual
surplus increment about $5.87517\,10^{-5}$ and scores about $0.724982$
and $0.725068$. This is a nonempty gain example, not a strict seed.

## 1193. Sharp local loss/debit ratio, attribution and outstanding scope

**proposition 1193.1 (sharp asymptotic ratio).** Fix any
$0<\alpha<1$, $\beta>0$. Let $R_\varepsilon$ be the supremum of
$\ell_+/\delta$ at $\delta>0$ over the centered perturbations of
Theorem 1192.1, allowing every finite tail dimension, for a compatible
fixed head and $\theta$. Then

$$
\lim_{\varepsilon\downarrow0}R_\varepsilon
=\frac{\alpha+\beta}{2\alpha\beta}. \tag{1193.1}
$$

Every such likelihood admits a physical fixed head. No surplus criterion
is assumed for this ratio statement.

Proof. For sufficiently small $\varepsilon$, the floors and $C_*>0$
hold uniformly over the perturbations. Theorem 1192.1 gives
$\limsup R_\varepsilon\le2/C_*(0)=g/(2\alpha\beta)$.
For the converse use $n=2$, $Z_E=\operatorname{diag}(1,-1)$ and
$F=\begin{pmatrix}0&Z_E\\Z_E&0\end{pmatrix}$, and put
$B=bF$, $A=aF$, $d=a-b\ne0$, $c=\alpha-\beta$.
Choose $b=dc/(2\alpha\beta)$, $a=b+d$ and scale $d$ to make
$|a|,|b|\le1$. These are centered Hermitian perturbations.
Write $G=uI+vF$ with
$u=(\sqrt{1+\varepsilon b}+\sqrt{1-\varepsilon b})/2$,
$v=(\sqrt{1+\varepsilon b}-\sqrt{1-\varepsilon b})/2$.
Thus $u^2+v^2=1$, $2uv=\varepsilon b$ and
$(u^2-v^2)^2=1-\varepsilon^2b^2$. Each environmental sector of
$H=\varepsilon dF+GJG$ has trace $c$, diagonal difference
$g(u^2-v^2)$ and off-diagonal entry
$\pm\varepsilon(d+cb/2)$. Its eigenvalues have opposite signs
for sufficiently small $\varepsilon$. Consequently the exact norm is

$$
\begin{aligned}
\frac{\|H\|_1}{2n}
&=\tfrac12\sqrt{g^2+4\varepsilon^2(d^2+cdb-\alpha\beta b^2)}\\
&=\frac g2\sqrt{1+\frac{\varepsilon^2d^2}{\alpha\beta}}
=\frac g2+\frac{g d^2}{4\alpha\beta}\varepsilon^2
 +O(\varepsilon^4).
\end{aligned} \tag{1193.2}
$$

The commuting tail labels have the binary divergence

$$
\frac\delta\theta=
\frac{1+\varepsilon a}{2}\log\frac{1+\varepsilon a}{1+\varepsilon b}
+\frac{1-\varepsilon a}{2}\log\frac{1-\varepsilon a}{1-\varepsilon b}
=\frac{d^2}{2}\varepsilon^2+O(\varepsilon^4).
\tag{1193.3}
$$

Since $\ell=\theta(\|H\|_1/(2n)-g/2)$, the ratio tends to (1193.1).
These special commuting perturbations witness sharpness only; the upper
bound and Theorem 1192.1 retain arbitrary noncommuting $A,B$.
For a physical realization take
$Q=\operatorname{diag}(\beta/g,\alpha/g)$ and
$P=\operatorname{diag}((1-\alpha)\beta/g,(1+\beta)\alpha/g)$.
They are faithful densities with exactly this $L$. Choose
$0<\theta<\min(1,2\lambda_{\min}(P),2\lambda_{\min}(Q))$;
the $r=1$ heads $P-\theta I/2$, $Q-\theta I/2$ are positive and
restore exactly the full marginals after attachment. At $\alpha=\beta$
the optimizer has $b=0$; nonzero $b/d$ tending to zero approaches the
same supremum if genuine reference coherence is required. This sharp
ratio does not determine the sharp surplus comparator: the global factor
$e+e_T$ need not approach four.

The return/source normalization distinction is essential in both
theorems: source tail mass is $\theta$, while the input and output return
tail masses are $\theta\operatorname{Tr}L/2$, generally different from
$\theta$. The head return supplies the remaining mass. The coherent
theorem accounts for benchmark drift through (1192.4); it does not borrow
the tracial theorem's transport or its source-reconstruction formula.

Antecedents and provenance. VI 486 supplies the supported physical reverse
and equality case; VI 491 the signed binary drift; VI 521 the surplus
identity; VI 522–523 the one-flag tracial erasure and high-amplitude
conditional mechanisms; VI 525–526 correlated-tail entropy/source bounds
and drift examples. IV 367–368 supplies the hard involution, inherited
expander gap and conditional source/score separation. XXII 1178–1183
already synthesizes block defects and actual debit. XXII 1185–1189
(Theory #1250) is a different four-outcome, collapsing-population source
codec: here the normalized tail marginal stays $I_R/2$ and there is one
tail flag. New repo-derived content is the finite-amplitude quadratic
tracial estimate, the coherent signed-trace/$C_*$ control, and the sharp
local ratio just checked by exact block algebra. No outside-priority
claim is made for these estimates or their elementary methods.

The supplied Codex CLI author proofs were separately reviewed in
`petz-score-witness-budget-audit/audit.txt` and
`petz-coherent-paid-erasure-audit/audit.txt`; both approve the scoped
ordinary mathematics. The tracial strictness clarification is included
above. This single Codex editorial preparation independently checked
the sharp-ratio supplement; it used no Oracle or delegated reviewer and
does not attribute that supplement's review to the earlier auditors.
Original input byte identities, source pin, exact algebra and finite
physical replays accompany the preparation packet. These are not
Lean/kernel verification, frozen coverage or official acceptance.

The proposed formalization targets are Lemma 1190.1, Theorems 1191.1
and 1192.1, and Proposition 1193.1 with their displayed hypotheses.
Canonical intake, atom IDs, publication and queue decisions remain with
the owner. In particular no claim is made that strict inputs admit this
reducing split, these likelihood restrictions, or a head bounded only by
their strict margin. Both caps are $r+1$ with supplied, unbounded $r$;
neither provides $k(\eta)$ independent of $r$. Attaching a tail to a
supplied strict seed must preserve its exact $P,Q$ and satisfy the
relevant theorem's own likelihood restrictions; no strict seed is
constructed. No all-encoder source obstruction is asserted for general
coherent $B$, and no obstruction to all signed score budgets follows.
XXII Open hypothesis 1183.1 and Base Open Problem 8.1 remain outstanding.
As in the Petz antecedent, the exact Requests follow-up target is
[the-omega-institute/trureturing-requests#1751](https://github.com/the-omega-institute/trureturing-requests/issues/1751)
(unrestricted finite-channel retained-rank-two coefficient); related
[request #1152](https://github.com/the-omega-institute/trureturing-requests/issues/1152)
is the specified binary Gibbs copywise-cap obstruction. Neither is
resolved by this append; no Requests or publication state is changed.

## 追加锚（本行以下为增补区）

## 1194. A faithful rare-count experiment with one common physical reverse

This append uses immutable Theory `39dd831c3a0b1db8eb3c8801ab9e869103029c79`.
It continues XXII §1193 without revising earlier claims. The physical
antecedents are main §28, I §§121–125, II §§140–143 and IX §§757–761.
All errors below use the **full trace norm**. The new content is a
certified finite faithful optimum interval and a strictly positive cost
of merging nonzero counts. Neither count sufficiency nor the endpoint
solution is claimed as new. The observation identifies source versus
recoveries; it contains no information about the recovery's phase sign.

Let $E=R=\mathbb C^2$, let $X,Z$ be Pauli matrices on $R$, and let
$T=\operatorname{Tr}_E$ be the actual physical encoder. For $0<c,b<1$
put $a=\sqrt{1-c^2}$ and, for $s\in\{+1,-1\}$, set

$$
\begin{aligned}
\rho&=\sum_{j=\pm1}|j\rangle\langle j|\otimes(I+bX)/4,\\
\sigma^{(s)}&=\sum_{j=\pm1}|j\rangle\langle j|\otimes(I+sj aZ)/4,\\
Y^{(s)}&=\mathcal R_{\sigma^{(s)},T}(T\rho)
 =\sum_{j=\pm1}|j\rangle\langle j|\otimes(I+cbX+sj aZ)/4.
\end{aligned} \tag{1194.1}
$$

Here the ordinary Petz map is
$\mathcal R_{\sigma,T}(B)=\sqrt\sigma[I_E\otimes
(T\sigma)^{-1/2}B(T\sigma)^{-1/2}]\sqrt\sigma$.
Since $T\sigma^{(s)}=I/2$, direct multiplication gives (1194.1).
Every state displayed is faithful and has trace one: the source,
reference and return block determinants are respectively
$(1-b^2)/16$, $c^2/16$ and $c^2(1-b^2)/16$.
The actual retained states are $T\rho=(I+bX)/2$ and
$TY^{(+)}=TY^{(-)}=(I+cbX)/2$. The source therefore differs from
either return, and the two joint returns are distinct and noncommuting:
their controlled qubit Bloch vectors $(cb,0,\pm a)$ are not parallel.
The actual prescribed-reference loss is $\Delta=-\log c$ for either
reference. Indeed the source joint-minus-retained entropy term is
$-\log2$, the reference log expectation is $-\log4+\log c$,
and the retained reference log expectation is $-\log2$.

For $N\ge1$ put $A_0=\rho$, $A_\pm=Y^{(\pm)}$ and define

$$
\delta_f(N,c,b)=\inf_{K\ {\rm CPTP}}\max_{i=0,+,-}
 \|K((TA_i)^{\otimes N})-A_i^{\otimes N}\|_1. \tag{1194.2}
$$

The same unknown label is used on all copies; $K$ is one global channel
from dimension $2^N$ to dimension $4^N$. Define $\delta_m$ by allowing
the reverse to read only whether the retained $X$-basis minus count is
zero. This is an extra observation restriction after $T^{\otimes N}$.
There is no change to the physical encoder or to its preparations.

**proposition 1194.1 (Exact full-count formulation and endpoint coarsening).**
Write $P_b=(I+bX)/2$, $Q_s=(I+cbX+saZ)/2$,
$S_N=P_b^{\otimes N}$, $Q_{s,N}=Q_s^{\otimes N}$ and

$$
p_k=\binom Nk m^k(1-m)^{N-k},\quad m=(1-b)/2,\qquad
r_k=\binom Nk n^k(1-n)^{N-k},\quad n=(1-cb)/2.
\tag{1194.3}
$$

Then $\delta_f$ equals the attained minimum over density matrices
$B_0,\ldots,B_N$ on $R^{\otimes N}$ of

$$
\max\left\{\left\|S_N-\sum_kp_kB_k\right\|_1,
 \left\|Q_{+,N}-\sum_kr_kB_k\right\|_1,
 \left\|Q_{-,N}-\sum_kr_kB_k\right\|_1\right\}. \tag{1194.4}
$$

For $\delta_m$ impose $B_1=\cdots=B_N$. At the auxiliary endpoint
$b=1$, $\delta_f(N,c,1)=\delta_m(N,c,1)$ for every $N\ge1$, $0<c<1$.
At every faithful point and every $N$, retained phase-sign testing has
equal-prior error exactly $1/2$.

Proof. The controlled unitary $U=|+1\rangle\langle+1|\otimes I+
|-1\rangle\langle-1|\otimes X$ fixes $\rho$ and sends each return to
the product of a fair flag and $Q_s$. Discarding flags and, conversely,
reinserting independent fair flags and undoing $U^{\otimes N}$ are
exact channels on this entire labelled experiment. Retained states
are diagonal Bernoulli products with count laws $p,r,r$. Measure the
count; its reverse prepares the uniform mixture of all $X$-basis words
with that count, under either law. These are CPTP maps on whole carriers.

Given any physical reverse, precede it by this word preparation and
follow it by controlled flag removal. Its outputs on the classical
counts are arbitrary densities $B_k$, and contractivity bounds its
reduced errors by the physical errors. Conversely measure count,
prepare $B_k$, reinsert fair flags and undo $U^{\otimes N}$; this is
one physical CPTP reverse attaining the reduced errors. This proves
both inequalities in (1194.4), with no restriction on quantum outputs
or on flag coherences of competitors. Compactness gives attainment.
The merged decoder has exactly two densities, giving the stated equality
constraint. At $b=1$ the source is concentrated at zero. On a positive
merged record sample $r$ conditioned on positive count; on zero return
zero. This reverses the merge for all three labels, including $N=1$.
Finally $TY^{(+)}=TY^{(-)}=(I+cbX)/2$, so every retained POVM has identical
phase laws at every copy number. $\square$

## 1195. Exact trace-norm certificates against all quantum decoders

**lemma 1195.1 (Finite primal and dual certificates).** Let $S,Q$ be
densities, let $V=V^*=V^{-1}$ fix $S$, and let the three targets
$(S,Q,VQV)$ have observed probability laws $(p,r,r)$ on finitely many
outcomes. Suppose densities $B_k$ satisfy $VB_kV=B_k$. Set
$H_0=S-\sum p_kB_k$, $H_1=Q-\sum r_kB_k$.
If rational Hermitian matrices $Z_j$ satisfy $Z_j\succeq0$ and
$Z_j-H_j\succeq0$ for $j=0,1$, the common preparation channel has
maximum full-norm error at most $U=\max_j2\operatorname{Tr}Z_j$.
Independently, if $\eta\in[0,1]$, Hermitian $D_0,D_1$ and real
$\gamma_k$ satisfy

$$
\begin{aligned}
-\eta I&\preceq D_0\preceq\eta I,&
-(1-\eta)I&\preceq D_1\preceq(1-\eta)I,\\
G_k:=p_kD_0+r_k(D_1+VD_1V)/2&\preceq\gamma_kI,
\end{aligned} \tag{1195.1}
$$

every common decoder has maximum error at least

$$
L=\operatorname{Tr}(D_0S)+\operatorname{Tr}(D_1Q)-\sum_k\gamma_k.
\tag{1195.2}
$$

Proof. Each $H_j$ has trace zero. Its positive spectral projection $\Pi$
gives $\operatorname{Tr}(H_j)_+=\operatorname{Tr}\Pi H_j
\le\operatorname{Tr}\Pi Z_j\le\operatorname{Tr}Z_j$, hence
$\|H_j\|_1\le2\operatorname{Tr}Z_j$. Parity makes the third error
equal to the second. For arbitrary decoder densities $C_k$, put
$S'=\sum p_kC_k$, $W=\sum r_kC_k$ and denote its three errors by
$e_0,e_+,e_-$. Trace-norm duality and (1195.1) give

$$
\begin{aligned}
\max_i e_i&\ge\eta e_0+(1-\eta)(e_++e_-)/2\\
&\ge\operatorname{Tr}D_0(S-S')+
 \tfrac12\operatorname{Tr}D_1(Q-W)
 +\tfrac12\operatorname{Tr}(VD_1V)(VQV-W)\\
&=\operatorname{Tr}D_0S+\operatorname{Tr}D_1Q-
  \sum_k\operatorname{Tr}G_kC_k\ge L.
\end{aligned}
$$

Only positivity and unit trace of $C_k$ enter the last inequality.
The converse covers complex Hermitian outputs without a parity or reality
ansatz. Negative $\gamma_k$ are permitted. Real symmetric PSD witnesses
are also Hermitian PSD, so exact rational principal-minor checks suffice.
No strong duality or optimizer accuracy is assumed. $\square$

## 1196. A finite faithful optimum interval and a strict cost of merging counts

Fix

$$
N=2,\qquad (a_0,c_0,b_0)=(399/401,40/401,9/10),\qquad
D=6432040000000000000000000000.
\tag{1196.1}
$$

In the $X$-basis word order $++,+-,-+,--$, controlled flag removal gives

$$
\begin{gathered}
P=\operatorname{diag}(19/20,1/20),\quad
Q_+=\frac1{802}\begin{pmatrix}437&399\\399&365\end{pmatrix},\\
S=P\otimes P,\quad Q=Q_+\otimes Q_+,\quad
V=\operatorname{diag}(1,-1,-1,1),\quad Q_{-,2}=VQV,\\
p=(361,38,1)/400,\qquad r=(190969,319010,133225)/643204.
\end{gathered} \tag{1196.2}
$$

**theorem 1196.1 (Certified finite rare-count separation).** For the
original physical states (1194.1) at (1196.1), put

$$
\begin{aligned}
L_f&=6490270810971408320567780753/D,&
U_f&=2522633139/2500000000,\\
L_m&=6491187469693691657607278303/D,&
U_m&=126149471223/125000000000.
\end{aligned} \tag{1196.3}
$$

Then $L_f\le\delta_f\le U_f$ and $L_m\le\delta_m\le U_m$.
Both interval widths are less than $1.5\cdot10^{-8}$. In particular,

$$
\begin{gathered}
1.00905324<\delta_f<1.00905326,\qquad
1.00919575<\delta_m<1.00919578,\\
\delta_m-\delta_f\ge
\frac{916567544267657607278303}{D}>0.0001425.
\end{gathered} \tag{1196.4}
$$

Each upper bound is achieved or improved by one explicitly specified
CPTP reverse. Its exact rational preparations and all primal/dual
witnesses are the complete [certificate](../../../replay/petz-rare-count-1194/certificate.json).

Proof. Apply Proposition 1194.1 and Lemma 1195.1 to (1196.2).
The certificate's `full` packet supplies three $4\times4$ preparations,
two positive-part majorants, $\eta,D_0,D_1$ and three $\gamma_k$.
Its `collapsed` packet supplies two preparations and two $\gamma_k$,
using exactly $(p_0,p_1+p_2)$ and $(r_0,r_1+r_2)$.
Every preparation has trace one and is fixed by $V$. The five density
PSD tests, eight $Z_j,Z_j-H_j$ tests, eight contraction tests and five
outcome-cap tests are 26 symmetric $4\times4$ inequalities. All 15
nonempty principal minors of each are nonnegative rational numbers;
the [standalone replay](../../../replay/petz-rare-count-1194/replay.py)
checks all 390, every matrix shape and every outcome cardinality.
It additionally reconstructs both actual Petz returns, reference roots,
normalizations, all four retained words and the tensor targets using
exact fractions. Its complete finite matrix data, not rounded eigenvalues,
are the numerical premises of this certificate proof.

The individual $2\operatorname{Tr}Z_j$ values are

$$
\begin{aligned}
\text{full: }&252263311397/250000000000,\quad
              2522633139/2500000000,\\
\text{merged: }&504597879893/500000000000,\quad
                126149471223/125000000000.
\end{aligned}
$$

Their maxima are $U_f,U_m$; evaluating (1195.2) gives $L_f,L_m$.
The exact widths are respectively $91178015679432219247/D$ and
$89387787702392721697/D$. Subtracting the full upper bound from
the merged lower bound proves (1196.4).

For completeness the physical full reverse measures count effects of
ranks $1,2,1$, prepares the three certified two-qubit densities,
inserts the two-flag density $I_4/4$ and undoes $U$ on each flag/qubit
pair, with the fixed tensor permutation restoring pair order. The merged
reverse uses effects of ranks $1,3$ and its two densities. Both recipes
are CPTP on every retained input and serve all three labels. The reduced
quantum output dimension is four; the physical output dimension is 16.

The source minus probability is $1/20$, $Nm=1/10$,
$p_1+p_2=39/400$, $p_2=1/400$ and $N\Delta=2\log(401/40)>0$.
Thus no rare outcome is missing. The two positive counts have different
source/return likelihood ratios. More strongly, a stochastic reverse of
the merge would have zero-record column
$(1,365/11989,-365/11989)$, obtained by solving its two input-law equations,
which is impossible. A quantum reverse would give such a map by measuring
its output count. The certified deficiency gap additionally proves that
this lost information matters for the common reconstruction objective.
$\square$

## 1197. Every binary restriction, a robust physical window and a decision witness

**corollary 1197.1 (Strict ternary separation throughout a nearby window).**
For any $0<c,b<1$, $a=\sqrt{1-c^2}$, put
$R=|a-a_0|+|b-b_0|+|c-c_0|$. For $R\le10^{-6}$,

$$
\begin{aligned}
L_f-4R&\le\delta_f(2,c,b)\le U_f+4R,\\
L_m-4R&\le\delta_m(2,c,b)\le U_m+4R,\\
\delta_m-\delta_f&>0.000134,\\
\delta_f-\max_{J\subset\{0,+,-\},\ |J|=2}\delta_J&>0.009049.
\end{aligned} \tag{1197.1}
$$

Here each $\delta_J$ is separately optimized over one common reverse for
that pair. At the base point the last gap is $>0.009053$. The base
certified channels realize the displayed perturbed upper bounds.

Proof. For any two density targets $A,B$, the constant channel preparing
$(A+B)/2$ has maximum error $\|A-B\|_1/2\le1$. This covers exactly the
three pairs $\{0,+\},\{0,-\},\{+,-\}$, while $L_f-1>0.009053$.
The recovered pair alone has value $a\sqrt{1+(cb)^2}$: the difference
of its two tensor targets has eigenvalues $\pm a\sqrt{1+(cb)^2},0,0$.
Identical retained laws force the midpoint radius, and a constant channel
attains it. At the fixture its square is $25806004497/25856961601<1$;
the replay checks the cubic spectral identity and squared trace exactly.

Under the fixed controlled unitary the one-copy source changes by
$|b-b_0|$ and each recovered target by at most
$|a-a_0|+|cb-c_0b_0|\le R$. Tensor telescoping bounds each two-copy
target change by $2R$; partial trace and the fixed count merge give the
same input bound. Every fixed reverse's worst error changes by at most
$4R$, uniformly over channels. Infima in both directions give the first
two lines. Thus the gaps are at least $L_m-U_f-8R>0.000134$ and
$L_f-1-4R>0.009049$. This window contains a relative open neighborhood
on the faithful physical parameter surface. $\square$

**proposition 1197.2 (A source/return decision gap, separately scoped).**
At (1196.1), the retained-minus-joint equal-prior source/return Bayes
error at two copies is greater than $442559/25728160>0.01720$.

Proof. Direct block eigenvalues give
$\|\rho-Y^{(s)}\|_1^2=a^2+(1-c)^2b^2=26476101/16080100>(32/25)^2$.
Joint two-copy distance is at least this one-copy distance by contraction.
Exact retained count sufficiency gives two-copy distance
$\sum_k|p_k-r_k|=38952261/32160200<32/25$.
The equal-prior error is $1/2-\|A-B\|_1/4$; subtraction proves the
bound. This binary testing witness is distinct from every reverse
deficiency in (1197.1). $\square$

## 1198. Antecedents, the actual phase law, provenance and precise targets

The current endpoint ordinary proof is IX §§757–761, including the
credited sharp scalar/quartic solution, rank transition, uniform
fourth-order refinement and faithful transfer. Its observed laws are
$(1,0)$ and $(q_N,1-q_N)$, with
$q_N=((1+c)/2)^N$, $t_N=c^N$, and its finite faithful tolerance is
$2N(1-b)$. At our fixture that tolerance is $0.4$, whereas Theorem
1196.1 directly bounds the faithful optimum within $1.5\cdot10^{-8}$
and separates count coarsening. No endpoint coefficient or rank transition
is reattributed here. In particular $t_N$ is not replaced by $q_N^2$
at finite $N$.

I §§121–125 already identify, in both CPTP directions at fixed known
$N\Delta\to\lambda$, $N(1-b)\to\nu<\infty$, the retained laws
$\operatorname{Poi}(\nu/2)$ versus
$\operatorname{Poi}((\nu+\lambda)/2)$, identical for both returns.
Their floor-attainment phase law is exactly the criterion
$f(x_\nu(u))\le\sqrt{1-q^4}$ and the regimes of I §§123–124,
with $q=e^{-\lambda/2}$. It is not a phase-sign observation law.
II Proposition 140.1 already supplies an exact finite count/Schur SDP;
II Theorem 141.1 proves inclusive eventual physical floor attainment
on its specified known-support sequence. II §§144–165 address common
decoders across varying supports and retain the actual source law.
Those advances supersede the historical blanket finite-attainment
open remarks in I §125 within their own hypotheses. Our finite-$N=2$
certificates neither reprove them nor determine a general finite-$b$
formula, the positive-opening above-floor limiting value, or an
unknown-parameter simulator.

IX §756 instead concerns the commuting triple source/reference/return,
with coincident retained source/return laws and half-norm deficiency.
XVIII Theorem 1076.4 has a different triple and a compressed phase
register in addition to the qubit. Its stated Gaussian deficiency law
applies to that physical path and that register. Neither result permits
adding a readable phase sign after the complete partial trace here.
The latest XXII §§1190–1193 concern score-paid environment erasure with
their own head/tail and likelihood hypotheses; they do not evaluate
the present swapped-reference ternary minimax problem. XXII is the
current append volume at this pin, while the relevant endpoint proof
remains in IX and the positive-support criterion in I.

The mathematical status is `repo-derived`. The supplied author proof
is preserved as [author-proof.txt](../../../replay/petz-rare-count-1194/author-proof.txt),
SHA-256 `252fa00bfdae521481a0da6469c41d0ba22cbb198a5f71c529ebc80d20611093`.
The independently approving [audit](../../../replay/petz-rare-count-1194/audit.txt)
checks the physical model, both converse packets, all binary restrictions
and the window. The certificate is unchanged, SHA-256
`3ee25e40aacacda068e2c7cc8bea90815998053789ac1a26bf506f42e5c75e77`.
Its original replay passed 477 checks and 402 minors; the independent
validator passed 700 checks and 519 minors, including all 390 critical
ones. The portable replay preserves the latter validation with only
input/output paths and explanatory documentation adapted. All acceptance
arithmetic uses standard-library fractions and permutation determinants.
The author's older Theory pin and the requested pin have identical bytes
for the four audited antecedent volumes, as recorded in the receipts.

The original source comparison distinguishes Jenčová's 2024 pairwise
recoverability results (Theorems 2 and 5), Jenčová–Petz's exact sufficiency
structure (2006, Theorem 5), and Frenkel's affine-pencil entropy integral
(2023, Theorem 6) from this three-target minimax certificate. These are
antecedents, not outside-priority claims. A future main-repository proof
can reuse `partialTracePetz`, `partialTracePetz_joint` and `traceNorm_joint`
in `D5/S3/Quantum/Recovery/BKMFlagRefinementPetz.lean`; independent binary
profile integrals and a perfect label-record dilation do not supply a
common ternary decoder. No Poisson approximation is needed here.

The matching existing [Requests #1285](https://github.com/the-omega-institute/trureturing-requests/issues/1285)
tracks I §§121–124 and its latest endpoint supplement explicitly lists
IX §§757–761. Proposed additional formalization targets are
`proposition/1194.1` (both exact channel directions and endpoint reversal),
`lemma/1195.1` (full trace-norm certificates for arbitrary quantum outputs),
`theorem/1196.1` (the complete rational fixture and physical decoders),
`corollary/1197.1` (all three binary restrictions and the quantified window),
and `proposition/1197.2` (the separate decision witness), with precisely
the displayed hypotheses. Their numbers and locators are provisional;
canonical atom IDs and queue updates require owner publication/intake.
The original Poisson, spin and threshold formalization targets remain.
Requests #1751 (unrestricted retained-rank-two coefficient) and #1152
(the specified binary Gibbs copywise-cap obstruction) are different
targets, and neither is resolved. Unrestricted $C(2)=6$, global priority,
Lean/kernel acceptance and frozen coverage are not asserted.

The author proof and independently supplied audit retain their authorship
and source attribution. This single Codex editorial preparation checked
the pinned successors and reran the portable exact packet; it obtained
no new reviewer or Pro response. Publication remains the owner's decision.

## 追加锚（本行以下为增补区）
