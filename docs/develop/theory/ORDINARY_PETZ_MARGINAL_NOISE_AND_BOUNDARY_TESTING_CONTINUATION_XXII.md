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
