# Ordinary Petz marginal noise and boundary testing, continuation XXIII

> This reference manuscript uses `generic-v1`. Published bytes are append-only;
> corrections and additions follow the terminal append anchor. Ordinary proofs
> and finite certificates here are separate from Lean/kernel and frozen coverage.

This volume continues the score-paid-erasure results of
[XXII §§1190–1193](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XXII.md#1190-score-paid-erasure-physical-setup-and-a-signed-block-estimate).
All antecedent comparisons are fixed at Theory
[`a96cb6b2dda5d2195d0cfbc398ed4807e2d0c2e1`](https://github.com/the-omega-institute/trureturing-source-theories/tree/a96cb6b2dda5d2195d0cfbc398ed4807e2d0c2e1/docs/develop/theory).
XXII already contains the distinct §§1194–1198; numbering continues at 1199.
The new results treat unrestricted tail amplitudes with a block diagonal
reference, arbitrary coherent references at small actual global residual,
and one aligned coherent family at all amplitudes. They also give the sharp
retained-diagonal constants, an exact coherent finite counterexample to two
proposed globalizations, and the sharp fixed-head aligned threshold.
They change no earlier theorem.

## 1199. Physical one-flag erasure and the exact global budget

Use finite spaces, natural logarithms, full unhalved trace norms and
supported logarithms/inverses. For a supported pair of densities write

$$
p=\operatorname{Tr}_E\rho,\quad q=\operatorname{Tr}_E\sigma,\quad
L=q^{-1/2}pq^{-1/2},\quad Y=\sqrt\sigma(L\otimes I_E)\sqrt\sigma,
\quad e=\|\rho-Y\|_1,\quad
\Delta=D(\rho\Vert\sigma)-D(p\Vert q).
\tag{1199.1}
$$

The hypotheses inherited from XXII §1190 are a common reducing
environmental split $E=E_h\oplus E_t$, $r=\dim E_h\ge1$,
$n=\dim E_t\ge1$, $0<\theta<1$, and

$$
\rho=A_h\oplus\theta U,\qquad \sigma=B_h\oplus\theta S,\qquad
\operatorname{Tr}A_h=\operatorname{Tr}B_h=1-\theta,\qquad
\operatorname{Tr}_{E_t}U=\operatorname{Tr}_{E_t}S=I_R/2.
\tag{1199.2}
$$

Here $R=\mathbb C^2$, $U,S$ are normalized densities,
$\operatorname{supp}A_h\subseteq\operatorname{supp}B_h$,
$D(U\Vert S)<\infty$, and the head may be correlated, singular and
noncommuting. There is no coherence across the reducing split. Both
actual retained states are faithful. In the actual likelihood eigenbasis
write $L=(1-\alpha)P+(1+\beta)Q$, where $P,Q$ are complementary
rank-one retained projections, $0<\alpha<1$, $\beta>0$, and $g=\alpha+\beta$.
Retained operators are lifted by environmental identities when required.
This change of coordinates is not an encoder on $R$.

The environmental channel $\mathcal T$ keeps $E_h$ and sends the entire
tail to one orthogonal flag. Its Kraus operators are the kept-head
inclusion and $|f\rangle\langle j|$ for an orthonormal tail basis.
Their adjoint products sum to $I_E$, defining a CPTP map on all matrices,
including cross-summand matrices. Put $M=\mathrm{id}_R\otimes\mathcal T$.
Both actual global marginals $p,q$ are unchanged, so the actual $L$ is
unchanged. Recompute $Y_T=\sqrt{M\sigma}(L\otimes I)\sqrt{M\sigma}$,
$e_T=\|M\rho-Y_T\|_1$ and the true $\Delta_T$ with the same $D(p\Vert q)$.

With $G=\sqrt S$, $Y_h=\sqrt{B_h}L\sqrt{B_h}$,
$a_h=\|A_h-Y_h\|_1$, $v=\|U-GLG\|_1$ and $z=g/2$, the exact identities are

$$
\begin{gathered}
Y=Y_h\oplus\theta GLG,\qquad Y_T=Y_h\oplus\theta L/2,\\
e=a_h+\theta v,\qquad e_T=a_h+\theta z,\qquad
\ell=e-e_T=\theta(v-z),\\
\Delta_T=D(A_h\Vert B_h)-D(p\Vert q),\qquad
\delta=\Delta-\Delta_T=\theta D(U\Vert S),\\
F_{c,T}-F_c=c\delta-(e+e_T)\ell,\qquad F_c=e^2-c\Delta.
\tag{1199.3}
\end{gathered}
$$

Direct-sum logarithms prove the entropy identities, using the ordinary
trace formula on equal-trace head blocks. DPI for the full normalized
output gives $\Delta_T\ge0$; its equality case gives exact ordinary
recovery. Since $e_T\ge\theta g/2>0$, in fact $\Delta_T>0$.
The full returns have trace $\operatorname{Tr}qL=1$, so $e,e_T\le2$.
The source tail mass is $\theta$, while each return tail mass is
$\theta\operatorname{Tr}L/2$, generally different. Head returns supply
the remaining normalization. No identity $M(Y)=Y_T$ is assumed.
The output environment has dimension $r+1$.

All results below allow singular $U$. An estimate proved first for
faithful $S$ extends at finite entropy by
$S_\varepsilon=(1-\varepsilon)S+\varepsilon I/(2n)$, with $U$ fixed.
This preserves both centered marginals, the fixed head and actual $L$,
and any retained block diagonality. On $\operatorname{supp}S$ its
logarithm converges to $\log S$ in the eigenbasis of $S$; finite entropy
places $U$ on that support. Thus $D(U\Vert S_\varepsilon)\to D(U\Vert S)$,
and square roots and trace norms converge. Apply the final estimates
before taking the limit; no continuity of a spectral witness is needed.

## 1200. Finite amplitudes with block diagonal reference and coherent source

**theorem 1200.1 (reference-block exponential payment).** Under §1199
assume only $[S,L]=0$, with no commutation imposed on $U$. Define
$b(t)=(e^t-1-t)/t$. If $0<t\le4$, $\alpha\ge t/2$ and $\beta\ge b(t)$, then

$$
v-z\le\frac{2}{t}D(U\Vert S),\qquad
\ell_+\le\frac{2}{t}\delta,\qquad
F_{c,T}-F_c\ge(c-8/t)\delta\quad(c\ge0).
\tag{1200.1}
$$

There is no relative-amplitude bound, spectral floor or dimension constant;
the source may have arbitrary coherence within the tail. Physical
nonemptiness forces $t<2$ because $\alpha<1$. For $t\ge4/3$ this
preserves coefficient-six surplus. At $\alpha=3/4$, $\beta=3/2$ one
may take $t=3/2$, giving gain at least $2\delta/3$.

Proof. Put $J=I-L=\alpha P-\beta Q$, $H=U-GLG$,
$T=1_{(0,\infty)}(H)$, $X=T-P$, $A=P(I-T)P$ and $B=QTQ$.
The witness $2T-I$ attains the trace norm. Since both block traces of
$U-S$ vanish and $G$ commutes with $P,Q$, direct cyclic trace expansion gives

$$
v-z=2\{\operatorname{Tr}X(U-S)-\alpha\operatorname{Tr}SA
                                      -\beta\operatorname{Tr}SB\}.
\tag{1200.2}
$$

Projection multiplication gives $X^2=A\oplus B$. Its even diagonal
powers are $A^j,B^j$ and its odd diagonal powers are
$-A^{j+1},B^{j+1}$ for $j\ge1$, with $PXP=-A$, $QXQ=B$.
Consequently the $P$ compression of $e^{tX}-I-tX$ is

$$
\frac{t^2}{2}A+\sum_{j\ge2}
\left[\frac{t^{2j}}{(2j)!}-\frac{t^{2j-1}}{(2j-1)!}\right]A^j
\le\frac{t^2}{2}A \quad(0<t\le4).
$$

The $Q$ compression is at most $(e^t-1-t)B$, using $0\le B\le I$.
Block diagonality of $S$ therefore implies

$$
\operatorname{Tr}S(e^{tX}-I-tX)
\le(t^2/2)\operatorname{Tr}SA+(e^t-1-t)\operatorname{Tr}SB.
\tag{1200.3}
$$

For faithful $S$, Gibbs variational, Golden–Thompson and $\log x\le x-1$ give

$$
\begin{aligned}
t\operatorname{Tr}UX
&\le D(U\Vert S)+\log\operatorname{Tr}\exp(\log S+tX)\\
&\le D(U\Vert S)+\log\operatorname{Tr}Se^{tX},\\
\operatorname{Tr}X(U-S)
&\le D(U\Vert S)/t+(t/2)\operatorname{Tr}SA+b(t)\operatorname{Tr}SB.
\end{aligned}
$$

Insert this into (1200.2); both penalty coefficients are nonpositive.
Use (1199.3) and $e+e_T\le4$, treating $\ell\le0$ directly, to obtain
(1200.1). The supported limit was proved in §1199. An exact parameter
certificate is

$$
e^{3/2}\le\sum_{k=0}^{5}\frac{(3/2)^k}{k!}
+\frac{(3/2)^6/6!}{1-3/14}
=\frac{126209}{28160}<\frac92,
$$

so $b(3/2)<4/3<3/2$. $\square$

The physical family $q=\operatorname{diag}(2/3,1/3)$,
$p=\operatorname{diag}(1/6,5/6)$,
$A_h=(p-\theta I/2)\otimes\tau_h$,
$B_h=(q-\theta I/2)\otimes\tau_h$, $0<\theta<1/3$, realizes this
likelihood for every centered tail. This is the family already used
in XXII §1192. It establishes nonemptiness, not an above-six seed;
its erased pair satisfies the classical conditional Pinsker bound two.

## 1201. Arbitrary coherent reference at small actual global residual

**lemma 1201.1 (square-root projection geometry).** For projections
$T,P$ and $G\ge0$, put $X=T-P$, $W=T+P-I$ and
$C_0=\|(I-T)GP\|_2^2+\|TG(I-P)\|_2^2$. Then

$$
\operatorname{Tr}G^2X^2\le2C_0.
\tag{1201.1}
$$

Proof. The two displayed transition blocks are Hilbert–Schmidt
orthogonal, so $C_0=\|TG-GP\|_2^2$. The identity
$2(TG-GP)=[W,G]+XG+GX$ splits into an anti-Hermitian and a Hermitian
term, orthogonal in the real Hilbert–Schmidt product. Expansion gives

$$
C_0=\tfrac14\|[W,G]\|_2^2+\tfrac12\operatorname{Tr}G^2X^2
                       +\tfrac12\operatorname{Tr}XGXG.
$$

The last trace is $\|G^{1/2}XG^{1/2}\|_2^2\ge0$.
The constant two is sharp even with $\operatorname{Tr}_E G^2=I_R/2$:
take $G$ the projection onto a maximally entangled two-qubit vector,
$P$ the first retained sector and $T=I-P$. Then the left side is one
and $C_0=1/2$. Mixing $G^2$ with $I/4$ gives faithful balanced
approximants. This is sharpness of the projection lemma, not a claim
that this $T$ is an actual residual witness or the final window is optimal. $\square$

**theorem 1201.2 (coherent erasure window).** In §1199 let $S$ be
arbitrary. For any $t>0$ with $2b(t)\le m:=\min(\alpha,\beta)$,

$$
\begin{gathered}
\ell_+\le2\delta/t,\\
F_{c,T}-F_c\ge[c-2(e+e_T)/t]\delta\quad(\ell>0),\qquad
F_{c,T}-F_c\ge c\delta\quad(\ell\le0,\ c\ge0).
\tag{1201.2}
\end{gathered}
$$

In particular $e\le3t/2$ suffices to preserve $F_6$ and every
supplied strict threshold $6+\eta$. All coherence within the tail,
arbitrary finite rank and supported singular reference limits are allowed.

Proof. With $H=U-GLG$, $T=1_{(0,\infty)}(H)$ and $X=T-P$, the exact
trace witness, without any commutation, gives

$$
v-z=2\operatorname{Tr}(U-S)X-2C,\qquad
C=\alpha\|(I-T)GP\|_2^2+\beta\|TGQ\|_2^2.
\tag{1201.3}
$$

Indeed $\operatorname{Tr}P(U-S)=0$, $\operatorname{Tr}SP=
\operatorname{Tr}SQ=1/2$; expanding the two squares gives (1201.3).
Keep both directed penalties: they need not equal compressed traces of $S$.
Lemma 1201.1 gives $\operatorname{Tr}SX^2\le2C/m$.
As $-I\le X\le I$, functional calculus and the scalar identity

$$
\frac{e^{tx}-1-tx}{x^2}
=t^2\int_0^1(1-u)e^{tux}\,du\le e^t-1-t\quad(-1\le x\le1)
$$

(with its continuous value at zero) bound the exponential remainder.
The Gibbs argument of §1200 now gives

$$
\operatorname{Tr}(U-S)X
\le D(U\Vert S)/t+b(t)\operatorname{Tr}SX^2
\le D(U\Vert S)/t+2b(t)C/m.
$$

Equation (1201.3) proves the tail estimate; (1199.3) proves the physical
claims. If $\ell>0$, then $e_T<e$, so $e\le3t/2$ implies
$e+e_T<3t$, including the endpoint. The same argument applies to all
$c\ge6$, hence to $c=e^2/\Delta$ for a supplied strict seed.
If $\ell\le0$, use its sign directly. Apply §1199 for singular $S$. $\square$

A positive $t$ exists for every $m>0$, since $2b(t)=t+O(t^2)$.
At $\alpha=3/4$, $\beta=3/2$ take $t=3/5$; the exact certificate

$$
e^{3/5}<1+\frac35+\frac{(3/5)^2}{2}
+\frac{(3/5)^3/6}{1-3/20}
=\frac{1549}{850}<\frac{73}{40}
=1+\frac35+\frac38\frac35
$$

gives $2b(3/5)<3/4$ and the sufficient actual global window $e\le9/10$.
At zero debit $U=S$ and the conclusion is $\ell\le0$; coherent benchmark
drift may increase the output residual, as already possible in VI §526.

## 1202. One aligned coherent involution at all amplitudes

**theorem 1202.1 (aligned-family global payment).** In §1199 take
$n\ge2$, a traceless unitary $V$ on $\mathbb C^n$, and

$$
F=\begin{pmatrix}0&V\\V^*&0\end{pmatrix},\qquad
U=\frac{I+aF}{2n},\quad S=\frac{I+bF}{2n},\qquad
-1\le a\le1,\quad -1<b<1.
\tag{1202.1}
$$

Then the tail marginals are $I_R/2$, and, with $k=\alpha\beta$,
$c_0=\alpha-\beta$, $d_0=a-b$ and $q_0=d_0^2+c_0bd_0-kb^2$,

$$
\begin{gathered}
v=\max\{|c_0|/2,\sqrt{z^2+q_0}\},\qquad
D(U\Vert S)=d_{\rm Ber}((1+a)/2\Vert(1+b)/2),\\
(v-z)_+\le\frac{g}{2k}D(U\Vert S),\qquad
\ell_+\le\frac{g}{2k}\delta,\\
F_{c,T}-F_c\ge\left[c-\frac2\alpha-\frac2\beta\right]\delta
\quad(c\ge0).
\tag{1202.2}
\end{gathered}
$$

The linear loss/debit constant $g/(2k)$ is sharp within this family,
even requiring $b\ne0$. The sufficient likelihood condition
$1/\alpha+1/\beta\le3$ preserves $F_6$ at every amplitude in this
family; at $\alpha=3/4$, $\beta=3/2$ its gain is at least $2\delta$.
The labels $U,S$ commute with each other, but $S$ is coherent with $L$
when $b\ne0$. This is a special family, not arbitrary coherent references.

Proof. Set $Z=P-Q$. Then $F^2=I$, $FZ=-ZF$ and
$\operatorname{Tr}_E F=0$. Write $G_0=\sqrt{I+bF}=uI+wF$, where
$u^2+w^2=1$, $2uw=b$, $u^2-w^2=\sqrt{1-b^2}$. Thus
$G_0ZG_0=\sqrt{1-b^2}Z$. The unnormalized residual is exactly

$$
H_0=\frac{c_0}{2}I+(d_0+c_0b/2)F
                      +\frac g2\sqrt{1-b^2}Z.
\tag{1202.3}
$$

Its eigenvalues are $(c_0\pm\sqrt{g^2+4q_0})/2$, each with
multiplicity $n$, proving the norm formula, including same-sign inertia.
The radical is real by (1202.3). Since $g>|c_0|$, if $v>z$ the square-root
branch is active and

$$
v^2-z^2=q_0
=\frac{g^2}{4k}d_0^2-k\left(b-\frac{c_0d_0}{2k}\right)^2
\le\frac{g^2}{4k}d_0^2\le\frac{g^2}{2k}D(U\Vert S).
\tag{1202.4}
$$

The binary entropy formula follows from the two equal-multiplicity
eigenspaces of $F$. Its second derivative in $a$ is $1/(1-a^2)\ge1$,
so $D(U\Vert S)\ge d_0^2/2$, also at $a=\pm1$ by continuity.
Divide (1202.4) by $v+z\ge g$ for the linear bound and use (1199.3).
If $v\le z$, the signed surplus bound follows directly.
For sharpness take $d_0\to0$, $b=c_0d_0/(2k)$ and $a=b+d_0$.
Then $v-z=gd_0^2/(4k)+O(d_0^4)$ and
$D(U\Vert S)=d_0^2/2+O(d_0^4)$. At $c_0=0$ use $b=d_0^2$
to retain coherence with the same limit. This attaining direction
is inherited from XXII Proposition 1193.1. $\square$

An algebraic decomposition used to calculate these eigenvalues is not
an environmental operation on the retained qubit. The encoder remains
the one flag map, its cap remains $r+1$, and its benchmark is recomputed.
This single statement includes the aligned special case from the supplied
exponential audit; no second copy is asserted as an additional result.

## 1203. Attribution, verification and outstanding scope

These results are `repo-derived` ordinary mathematics. [Base Definition
2.1 and Open Problem 8.1](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md) supply the ordinary return and unrestricted
coefficient problem; [VI §§486, 521, 525–526](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_VI.md) supply supported recovery,
the signed global surplus balance, correlated-tail debit and benchmark
drift. VI §§522–523 already give high-amplitude special erasure and
conditional strict twins. Gibbs variational, Golden–Thompson, binary
Pinsker and difference-of-projections algebra are standard tools.

XXII §1190 supplies the physical head, centered tail, both actual
marginals, channel and positive output gap. Sections 1191–1192 prove
their own low-amplitude tracial and general coherent estimates.
Proposition 1193.1 supplies the sharp local ratio and attaining direction.
Theorem 1200.1 removes amplitude restrictions in the separate
block diagonal reference class while retaining full source coherence;
Theorem 1201.2 allows arbitrary reference coherence with a small actual
global residual; Theorem 1202.1 globalizes the aligned-family estimate.
None replaces the general coherent local theorem or its sharpness.

In particular, [XXII Theorem 1192.1](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XXII.md#1192-general-noncommuting-perturbations-and-coherent-reference-tails)
requires centered Hermitian $A,B$ with $\|A\|,\|B\|\le1$,
$0<\varepsilon<1/2$, and normalized tails $(I+\varepsilon A)/(2n)$,
$(I+\varepsilon B)/(2n)$. It sets
$K=2+2\max(\alpha,\beta)$, $g_0=g-2K\varepsilon$,
$b_0=|\alpha-\beta|+g\varepsilon$, $C_*=g_0-b_0^2/g$, and assumes
$\alpha,\beta>K\varepsilon$ and $C_*>0$; coefficient-six surplus
payment further requires $C_*>4(1+\varepsilon)/3$.
The separate [tracial Theorem 1191.1](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XXII.md#1191-quadratic-witness-loss-on-the-inherited-balanced-tracial-tail)
uses its specified expander perturbation, $0<\varepsilon\le1/32$,
$\alpha,\beta\ge1/4$ and $g\ge1$. These original hypotheses remain in force.

The supplied author notes are [the block-reference note](../../../replay/petz-finite-erasure/commuting-reference-author.txt)
and [the coherent-residual note](../../../replay/petz-finite-erasure/coherent-residual-author.txt). Their independently
approving ordinary audits are [the exponential audit](../../../replay/petz-finite-erasure/exponential-audit.txt) and
[the geometry audit](../../../replay/petz-finite-erasure/coherent-geometry-audit.txt); the former also supplies the
all-amplitude aligned-family argument of §1202. Their authorship and
exact proofs remain credited to those packets. The first audit reports
598 numerical physical fixtures, including inertia changes and benchmark
drift; these corroborate, rather than prove, the quantified results.
The geometry audit verifies the directed penalties and supported limits.
Exact rational exponential certificates are displayed above.

This manuscript is a single Codex editorial implementation in a
`consensus-rnd:sshx` implementation attempt, using the Theory volume
template. It read the fixed antecedents and the supplied independent
audits; it did not commission another reviewer or use a new Pro response.
Model diversity of the supplied audits is not established here. Their
independence is the separate execution recorded in their own artifacts,
not an editorial claim of kernel acceptance. No external priority claim
or exhaustive literature novelty certification is made.

Every strict-score statement is conditional on an actual supplied
supported full pair with $\Delta>0$ satisfying the displayed hypotheses.
For any such pair of score $s>6+\eta$, use $c=s$ in the applicable
surplus bound to retain its score threshold at the recomputed output.
No strict seed is constructed. The cap $r+1$ depends on the supplied
head dimension, with no uniform $k(\eta)$ or decomposition for arbitrary
strict seeds. XXII Open hypothesis 1183.1 and unrestricted $C(2)=6$
remain open. Requests #1751's original unrestricted finite-CPTP
retained-rank-two coefficient and Blueprint target remain outstanding;
#1152 is a distinct specified Gibbs obstruction. Ordinary publication,
canonical atoms, Requests supplementation, Lean/kernel formalization
and frozen coverage are separate steps.

## 追加锚（本行以下为增补区）
## 1204. Sharp finite retained-diagonal loss/debit bound

The independent [finite-erasure audit](../../../replay/petz-finite-erasure/finite-erasure-audit.txt)
records terminal APPROVE for the [exact-tail proof](../../../replay/petz-finite-erasure/exact-tail-proof.txt),
sharp diagonal constants and aligned exact threshold. Its inclusion
condition is met by the owner's publication instruction. All notation and
physical hypotheses are those of §1199. These additions do not weaken
XXII §1192's amplitude or floor hypotheses.

**lemma 1204.1 (sharp conditional likelihood excess).** Fix
$\lambda>0$, $\lambda\ne1$. Let $t_\lambda\ne0$ be the unique root
of $e^t-1=\lambda t$, and put $\kappa(\lambda)=2/|t_\lambda|$.
For every finite supported pair of density operators $u,s$ of finite entropy,

$$
\|u-\lambda s\|_1-|1-\lambda|
\le\kappa(\lambda)D(u\Vert s).
\tag{1204.1}
$$

The constant is sharp even among faithful classical binary pairs.

Proof. The function $(e^t-1)/t=\int_0^1e^{xt}\,dx$ is strictly increasing
from zero to infinity, with value one at zero. This proves existence,
uniqueness and $\operatorname{sign}t_\lambda=\operatorname{sign}(\lambda-1)$.
If $\lambda>1$ let $E$ be the positive spectral projection of
$u-\lambda s$; if $\lambda<1$, use that of $\lambda s-u$.
Set $x=\operatorname{Tr}Eu$, $y=\operatorname{Tr}Es$.
Binary measurement DPI and the scalar variational formula give

$$
D(u\Vert s)\ge d_{\rm Ber}(x\Vert y)
\ge tx-\log(1+y(e^t-1))\ge tx-y(e^t-1).
$$

At $t=t_\lambda$ this is $t_\lambda(x-\lambda y)$.
The norm excess is $2(x-\lambda y)$ for $\lambda>1$ and
$2(\lambda y-x)$ for $\lambda<1$, proving (1204.1).
Supported endpoints follow by continuity. For sharpness put
$K=e^{t_\lambda}$, $s=(q,1-q)$, $u=(Kq,1-Kq)$ and $q\downarrow0$.
The rare event has the required sign, and

$$
D(u\Vert s)=q(K\log K-K+1)+O(q^2),\qquad
\text{norm excess}=2|K-\lambda|q,
\quad K\log K-K+1=(K-\lambda)t_\lambda.
$$

All entries are positive for small $q$ and the ratio tends to
$2/|t_\lambda|$. $\square$

**theorem 1204.2 (sharp retained-diagonal constant).** If the normalized
tail labels are both retained block diagonal,
$U=\tfrac12\operatorname{diag}(u_0,u_1)$ and
$S=\tfrac12\operatorname{diag}(s_0,s_1)$, where the four conditional
operators are environmental densities, then

$$
(v-z)_+\le K_{\rm diag}D(U\Vert S),\qquad
K_{\rm diag}=\max\{\kappa(1-\alpha),\kappa(1+\beta)\}.
\tag{1204.2}
$$

This constant is sharp uniformly over finite tail dimensions, already at
$n=2$; the $n=1$ sector is trivial. Conditional operators within a
retained block need not commute. In particular
$\ell_+\le K_{\rm diag}\delta$ and
$F_{c,T}-F_c\ge(c-4K_{\rm diag})\delta$ for $c\ge0$.

Proof. In this class $GLG=\tfrac12\operatorname{diag}((1-\alpha)s_0,
(1+\beta)s_1)$. Thus $v-z$ is half the sum of the two nonnegative
excesses in (1204.1), while $D(U\Vert S)$ is half the sum of the two
conditional entropies. Apply the lemma. Vary only a maximizing retained
conditional along its faithful binary sharpness family and keep the
other conditional identical to attain the supremum. Attach the tails
to any compatible fixed head, which leaves its actual $L$ unchanged.
For every $\alpha,\beta$ such a head exists: XXII §1193 gives
$q=\operatorname{diag}(\beta/g,\alpha/g)$,
$p=\operatorname{diag}((1-\alpha)\beta/g,(1+\beta)\alpha/g)$ and
heads $p-\theta I/2$, $q-\theta I/2$ for sufficiently small positive
$\theta$. Use (1199.3) for the physical conclusions. $\square$

This exact constant concerns the class where both labels are retained
block diagonal. The broader Theorem 1200.1 permits source coherence
and supplies a sufficient exponential bound rather than this sharp constant.

## 1205. A faithful rational coherent counterexample to globalizing the local bound

**proposition 1205.1 (finite failure of a prescribed-erasure comparator).**
Removing the quantitative small-amplitude hypotheses of XXII §1192
invalidates both proposed universal extensions

$$
(v-z)_+\le\frac{g}{2\alpha\beta}D(U\Vert S),\qquad
\left(\frac1\alpha+\frac1\beta<3\right)\Longrightarrow F_{6,T}\ge F_6.
\tag{1205.1}
$$

They fail for a faithful coherent pair with retained dimension two,
input environmental dimension four and output dimension three, with
both actual entropy gaps positive and both scores below one.

Proof. Use $r=n=2$, $\theta=1/100$, $h=\eta=1/1000$ and

$$
\begin{gathered}
p=\operatorname{diag}(1/19,18/19),\quad
q=\operatorname{diag}(10/19,9/19),\quad L=\operatorname{diag}(1/10,2),\\
A_R=p-I/200=\operatorname{diag}(181/3800,3581/3800),\\
B_R=q-I/200=\operatorname{diag}(1981/3800,1781/3800),\\
A_h=A_R\otimes\operatorname{diag}(1-h,h),\qquad
B_h=B_R\otimes\operatorname{diag}(h,1-h).
\tag{1205.2}
\end{gathered}
$$

In retained-first tail order $(R0E0,R0E1,R1E0,R1E1)$ put

$$
\widehat U=\operatorname{diag}(1,1,7/100,193/100),\qquad
\widehat S=\begin{pmatrix}
1&0&\eta&0\\0&1&0&-\eta\\
\eta&0&1/50&0\\0&-\eta&0&99/50
\end{pmatrix},\qquad U=\widehat U/4,\quad S=\widehat S/4.
\tag{1205.3}
$$

The head traces are $99/100$, and the unnormalized tail partial traces
are $2I_R$. Thus $\rho=A_h\oplus\theta U$ and
$\sigma=B_h\oplus\theta S$ are full densities with exactly the $p,q$
in (1205.2), and $q^{-1/2}pq^{-1/2}=L$ exactly.
The environmental sector blocks of $\widehat S$ are
$S(w,t)=\left(\begin{smallmatrix}1&t\\t&w\end{smallmatrix}\right)$
at $(w,t)=(1/50,\eta),(99/50,-\eta)$. Their determinants
$w-\eta^2>0$ prove faithfulness. The same two-by-two minor test gives

$$
\tfrac1{100}I<\widehat U,\widehat S<\tfrac{199}{100}I.
\tag{1205.4}
$$

For $\widehat S$, the shifted minors have diagonal entries
$99/100,w-1/100$ and $99/100,199/100-w$, respectively;
their products exceed $\eta^2$. Hence these are centered norm-bounded
perturbations $I+(99/100)A$, $I+(99/100)B$, with norms less than one,
at finite amplitude. Both $[\widehat S,L]$ and
$[\widehat U,\widehat S]$ are nonzero. The prior amplitude/floor
hypotheses are not satisfied; no accepted theorem is contradicted.

Here is an exact evaluation prescription. Cayley–Hamilton gives the positive root

$$
G(w,t)=\frac{S(w,t)+\sqrt{w-t^2}I}{\sqrt{1+w+2\sqrt{w-t^2}}}.
\tag{1205.5}
$$

For $(w,u,t)=(1/50,7/100,\eta),(99/50,193/100,-\eta)$ form
$H(w,u,t)=\operatorname{diag}(1,u)-G(w,t)L G(w,t)$.
The rare block is positive definite and has trace $93/100$;
the common block has one eigenvalue of each sign, with norm
$\sqrt{(H_{00}-H_{11})^2+4H_{01}^2}$. The normalized $v$ is one
fourth of the sum of these two norms.

For each reference block set

$$
s_\pm=\frac{1+w\pm\sqrt{(1-w)^2+4t^2}}2,\quad
q_w=\frac{\log s_+-\log s_-}{s_+-s_-},\quad
p_w=\frac{s_+\log s_--s_-\log s_+}{s_+-s_-}.
$$

Since $\log S(w,t)=p_wI+q_w S(w,t)$, its unnormalized entropy
contribution is $u\log u-(p_w+q_w)-u(p_w+q_ww)$.
One fourth the sum of the two contributions is exactly $d=D(U\Vert S)$.
Head residual signs, positive on its environmental zero sector and
negative on its one sector for both retained coordinates, give

$$
\begin{gathered}
a_h=(1-2h)[2-\theta(1+\operatorname{Tr}L/2)]
=1975541/1000000,\qquad e_T=1985041/1000000,\\
\Delta_T=\sum_i(A_R)_i\log\frac{(A_R)_i}{(B_R)_i}
+(1-\theta)(1-2h)\log\frac{1-h}{h}
-\sum_i p_i\log\frac{p_i}{q_i},\\
e=a_h+\theta v,\quad\Delta=\Delta_T+\theta d,\quad
\delta=\theta d,\quad\ell=\theta(v-19/20).
\tag{1205.6}
\end{gathered}
$$

The exact standard-library replay, using only outward rational
intervals, proves the strict enclosures

$$
\begin{aligned}
v&\in(0.96500008617022,0.96500008617024),\\
d&\in(0.00958428243124,0.00958428243125),\\
v-19/20-(19/18)d&\in(0.00488334360391,0.00488334360392),\\
\ell/\delta&\in(1.56507138409535,1.56507138409536),\\
e&\in(1.98519100086170,1.98519100086171),\\
\Delta_T&\in(6.83277242042502,6.83277242042504),\\
\Delta&\in(6.83286826324933,6.83286826324935),\\
F_{6,T}-F_6&\in(-0.000020482,-0.000020480),\\
e^2/\Delta&\in(0.57676851917355,0.57676851917356),\\
e_T^2/\Delta_T&\in(0.57668945037626,0.57668945037627).
\tag{1205.7}
\end{aligned}
$$

All interval endpoints are finite rationals. Here $\alpha=9/10$,
$\beta=1$, so $g/(2\alpha\beta)=19/18$ and
$1/\alpha+1/\beta=19/9<3$. The inequalities in (1205.7) refute
both extensions (1205.1) at one fixed finite point.

The return tail mass is $21/2000$, whereas its source mass is $1/100$.
There is genuine benchmark drift: the flag-block matrix element
$\langle0,f|M(Y)-Y_T|1,f\rangle$ lies in
$(-0.000002188179235323,-0.000002188179235321)$.
The calculation uses the actual root returns, not transported substitutes.
The Kraus map of §1199 keeps this two-dimensional head and maps both
tail basis vectors to one flag, giving the stated $4\to3$ environmental
compression while preserving both marginals. $\square$

At $\eta=0$ the rare environmental conditional ratio is $7/2>2$,
crossing the high-likelihood residual sign. This explains why the local
signed-floor argument cannot simply be integrated through arbitrary
positive tails. The nonzero rational $\eta$ certifies a coherent failure
without an unspecified continuity tolerance. Tensoring both hatted
tail operators with $I_m$ and normalizing by $4m$ preserves all listed
norms and entropies for every even tail dimension $n=2m$.
This is a failure of the specified erasure's universal surplus mechanism.
It does not refute strict-only compression, all-encoder localization,
or the weaker implication from an output bound six to an input bound six:
both fixture surpluses are negative and both scores are below one.

## 1206. Sharp fixed-head surplus threshold for the one-involution family

**theorem 1206.1 (exact family threshold).** Fix any compatible head,
$\theta$ and actual $\alpha,\beta$ in §1199. For the entire aligned
family (1202.1), the assertion $F_{c,T}\ge F_c$ for every amplitude
holds exactly when

$$
c\ge c_*:=\frac{e_Tg}{\alpha\beta},\qquad
e_T=a_h+\theta g/2.
\tag{1206.1}
$$

The threshold is unchanged if $|a|<1$ or genuine reference coherence
$b\ne0$ is required. It concerns this fixed head, not a universal
sharp coefficient for arbitrary coherent tails.

Proof. Use the single spectral law already proved in §1202; no second
aligned-family theorem is needed. If $v>z$, its (1202.4) and linear
bound give

$$
\begin{aligned}
e^2-e_T^2
&=2a_h\theta(v-z)+\theta^2(v^2-z^2)\\
&\le\left[\frac{a_hg}{\alpha\beta}
          +\frac{\theta g^2}{2\alpha\beta}\right]\theta D(U\Vert S)
=c_*\delta.
\end{aligned}
$$

If $v\le z$, then $e\le e_T$ and every $c\ge c_*>0$ suffices
directly. For necessity take the local attaining direction from
XXII §1193 and §1202: $d_0\to0$, $b=c_0d_0/(2\alpha\beta)$,
$a=b+d_0$. Its exact spectral formula gives

$$
\frac{e^2-e_T^2}{\theta D(U\Vert S)}
\longrightarrow\frac{e_Tg}{\alpha\beta}=c_*.
$$

Every $c<c_*$ therefore fails at sufficiently small nonzero amplitude.
At $c_0=0$ use $b=d_0^2$ for the same limit with $b\ne0$.
The amplitudes can be strictly interior. This proves both directions,
including the endpoint $c=c_*$. $\square$

The threshold improves the sufficient head-free value $2g/(\alpha\beta)$
obtained from $e+e_T\le4$, because $e_T\le2$. At coefficient six it
reads $e_Tg/(\alpha\beta)\le6$ for this fixed-head family. It must not
be extended to all centered tails: §1205 gives a physical counterexample
to the local-constant globalization outside this spectral law.

## 1207. Exact-tail provenance and verification boundary

The sharp bound, rational coherent fixture and fixed-head threshold
are credited to the supplied [exact-tail proof](../../../replay/petz-finite-erasure/exact-tail-proof.txt), with its
unchanged [replay.py](../../../replay/petz-finite-erasure/replay.py) and
[replay-output.json](../../../replay/petz-finite-erasure/replay-output.json). The aligned all-amplitude
bound was also independently supplied in `petz-exponential-audit/audit.txt`
and is already consolidated in §1202. The exact-tail packet's sharp fixed-head threshold is the only
additional aligned claim here.
The local constant, optimizer, physical compatible heads and global
budget retain their XXII §1193 and VI/XXII attributions. The elementary
binary variational argument is standard. All additions are
`repo-derived`; no external priority claim is made.

For the finite fixture, from the repository root run
`python3 -I -B replay/petz-finite-erasure/replay.py` with assertions
enabled. It uses `Fraction`, integer square roots and outward rounding
to the rational grid $10^{-60}$. For a logarithm, reduce to $x\in[1,2]$,
set $y=(x-1)/(x+1)$ and use the 80-term series

$$
\log x=2\sum_{j=0}^{79}\frac{y^{2j+1}}{2j+1}+R,\qquad
0\le R\le\frac{2}{161\,3^{161}(1-1/9)}.
$$

Integer square-root bounds and all arithmetic round outward; decimal
printing also rounds outward. This certifies the physical matrices,
centered marginals, amplitude bounds, actual likelihood, Kraus map,
both true gaps, the surplus sign and drift. The editorial rerun passed
and reproduced the supplied output JSON exactly. The analytic proofs
establish the quantified sharp results; this finite replay does not
prove a global optimum outside those subclasses. The independent
[finite-erasure audit](../../../replay/petz-finite-erasure/finite-erasure-audit.txt) records APPROVE with no required
correction; the owner accepted its inclusion for this publication. The
publication worker reran the unchanged portable certificate and checked
every displayed strict enclosure against the resulting rational bounds.

No unrestricted above-six seed, head-independent cap, all-encoder
obstruction, solution of XXII Open hypothesis 1183.1 or $C(2)=6$ follows.
The original Requests #1751 coefficient/Blueprint target remains open,
as do Lean/kernel formalization and frozen coverage. The negative
surplus fixture does not contradict any accepted low-amplitude theorem.

## 追加锚（本行以下为增补区）

## 1208. Positive-opening Poisson reverse: a strict constant-decoder bound

This batch appends after XXIII §1207 at Theory
`00bb34842134603e1af7f818fe50d52e4878fc91`. Use the actual joint and
retained experiments of I §§121–125, at fixed known
$\lambda>0$, $0\le\nu<\infty$, with the **full trace norm**. Set

$$
\begin{gathered}
q=e^{-\lambda/2},\quad u=(1+q^2)/2,\quad v=1-u,\quad h=q/u,
\quad d=2\sqrt{uv},\\
P=\sqrt h\,E+\sqrt{1-h}\,F,\qquad
Q_\pm=\sqrt u\,E\pm\sqrt v\,O,\\
p_k=e^{-\nu/2}(\nu/2)^k/k!,\qquad
r_k=e^{-(\nu+\lambda)/2}((\nu+\lambda)/2)^k/k!.
\tag{1208.1}
\end{gathered}
$$

Here $E,F,O$ are orthonormal and $\Pi_z=|z\rangle\langle z|$;
at $\nu=0$, interpret $p$ as the point mass at zero.
The observed laws are $p,r,r$: both distinct recovered targets have
the same count law. Write $\delta=\delta_3(\lambda,\nu)$ for the
minimum, over density preparations $C_k$ on this qutrit, of

$$
\max\left\{\left\|\Pi_P-\sum_kp_kC_k\right\|_1,
\left\|\Pi_{Q_+}-\sum_kr_kC_k\right\|_1,
\left\|\Pi_{Q_-}-\sum_kr_kC_k\right\|_1\right\}.
\tag{1208.2}
$$

Let $J=\Pi_E+\Pi_F-\Pi_O$ and
$\mathcal E_J(H)=(H+JHJ)/2$. Symmetry averaging permits $JC_kJ=C_k$;
entrywise conjugation also permits real preparations. Put

$$
\begin{gathered}
W=u\Pi_E+v\Pi_O,\qquad
F=v+\sqrt{v^2+2(1-q)^2},\qquad R=2\sqrt{1-q},\\
D=\max\{2F/3,(2d+R)/3\},\qquad
\eta=(2\sqrt v-D)/2.
\tag{1208.3}
\end{gathered}
$$

**proposition 1208.1 (Strict bound and forced odd mass).** For every
stated parameter pair,
$d\le\delta\le D<2\sqrt v$ and $\eta>0$.
Every parity-invariant optimal recovery mixture
$B_1=\sum_kr_kC_k$ has odd weight at least $\eta$.

Proof. The constant preparation $2W/3+\Pi_P/3$ has source error
$2F/3$, since
$\|\Pi_P-W\|_1=v+\sqrt{(1+u)^2-4q}=F$.
Its recovered errors are at most $(2d+R)/3$, by the triangle inequality
and $\|\Pi_{Q_\pm}-\Pi_P\|_1=R$.
Moreover

$$
\frac F{\sqrt v}=\sqrt v+
\sqrt{v+\frac{4(1-q)}{1+q}}\le2\sqrt2<3.
$$

The function
$g(q)=(2d+R)/(2\sqrt v)
=\sqrt2\sqrt{1+q^2}+\sqrt2/\sqrt{1+q}$
has second derivative
$g''(q)=\sqrt2[(1+q^2)^{-3/2}+(3/4)(1+q)^{-5/2}]>0$ on $[0,1]$.
Its endpoint values are $2\sqrt2,3$, so $g(q)<3$ for $0<q<1$.
Both terms defining $D$ are therefore strictly below $2\sqrt v$.
The pair bound $\delta\ge d$ is I Theorem 122.1.

Every even-supported density $B$ has error at least $2\sqrt v$
against $\Pi_{Q_+}$. Indeed its $E,O$ residual compression is
$\left(\begin{smallmatrix}u-x&\sqrt{uv}\\\sqrt{uv}&v\end{smallmatrix}\right)$
with $x=\langle E,BE\rangle\le1$; its largest eigenvalue is at least
that at $x=1$, namely $\sqrt v$. A pure projector minus a density
has trace zero and at most one positive eigenvalue, so its norm is
twice its largest eigenvalue. If $w_O=\langle O,B_1O\rangle<1$,
normalize the even block of $B_1$ to a density $B$.
Then $\|B_1-B\|_1=2w_O$, whence
$2\sqrt v\le\|\Pi_{Q_+}-B_1\|_1+2w_O\le D+2w_O$.
If $w_O=1$, the conclusion follows from $\eta<\sqrt v<1$.
$\square$

## 1209. Attained full-witness dual and the rank-one structure

**theorem 1209.1 (Exact dual, including the target coherence).** The
preparation minimum is attained, and

$$
\frac\delta2=\max_{\substack{H_0,H_1\succeq0\\
\operatorname{Tr}(H_0+H_1)=1}}
\left\{\operatorname{Tr}(H_0\Pi_P)+\operatorname{Tr}(H_1\Pi_{Q_+})
-\sum_{k\ge0}\lambda_{\max}
\bigl(\mathcal E_J(p_kH_0+r_kH_1)\bigr)\right\}.
\tag{1209.1}
$$

The maximum is attained. At any optimal primal–dual pair,
$C_k$ is supported on the top eigenspace of
$\mathcal E_J(p_kH_0+r_kH_1)$ for every $k$.
If $\delta>d$, both witnesses are nonzero and rank one. More precisely,

$$
H_0=a\Pi_\psi,\qquad
\mathcal E_J(H_1)=b\Pi_w+c\Pi_O,
\quad a,b,c>0,\quad a+b+c=1,
\tag{1209.2}
$$

where $\psi,w\in\operatorname{span}\{E,F\}$ are unit vectors, while
$H_1$ itself is rank one and has nonzero even–odd coherence.
For $\nu>0$, put

$$
\ell_k=p_k/r_k=q^{-1}\left(\frac\nu{\nu+\lambda}\right)^k,
\quad A=a\Pi_\psi,\quad B=b\Pi_w,\quad
\Gamma(\ell)=\lambda_{\max}(B+\ell A).
\tag{1209.3}
$$

The maximizing preparation spaces are exactly those determined by
comparing the even eigenvalue $\Gamma(\ell_k)$ with the odd eigenvalue
$c$; equality retains the full tied eigenspace.

Proof. For any density $C$ and pure $\Pi_z$, the residual is nonpositive
on $z^\perp$. Thus it has at most one positive eigenvalue and
$\|\Pi_z-C\|_1=2\lambda_{\max}(\Pi_z-C)$, including zero residual.
The primal half-value is consequently the minimum $s$ with
$\Pi_P-\sum p_kC_k\preceq sI$ and
$\Pi_{Q_+}-\sum r_kC_k\preceq sI$, over parity-invariant densities.
The third inequality follows by $J$ conjugation.

The product of the preparation state spaces is compact. Both mixtures
converge uniformly in the preparations because the probability tails
vanish. The witness domain in (1209.1) is compact convex, and the paired
payoff is continuous and affine in each variable. Compact convex
minimax and the density support function give (1209.1), with attainment
on both sides. Equality forces each nonnegative countwise support
deficit to vanish, proving the top-eigenspace assertion. Importantly,
only the decoder-dependent term is pinched: the target pairing uses
the full $H_1$. Replacing it by $\mathcal E_J(H_1)$ would discard the
$Q_+$ even–odd term and would not give this dual.

If $H_1=0$, the constant preparation $\Pi_P$ bounds the dual by zero.
If $H_0=0$, the constant preparation $W$ bounds it by $d/2$.
Above $d$ neither witness vanishes. Complementary slackness supports
each $H_i$ on the $s=\delta/2>0$ eigenspace of its corresponding
pure-state residual. That positive eigenspace is one dimensional,
so both witnesses have rank one. The source residual's odd block is
nonpositive, hence its positive eigenvector $\psi$ is even.
For the recovery residual, an entirely even positive eigenvector
$\chi$ would have $\langle Q_+,\chi\rangle=0$ by its odd eigen-equation,
and then nonpositive residual expectation. An entirely odd vector
is excluded by the even eigen-equation in the same way.
This proves (1209.2); the block spectrum gives (1209.3).
$\square$

## 1210. A prescribed exact finite SDP, including every tail tie

For $m\ge1$, set $P_m=\sum_{k\ge m}p_k$, $R_m=\sum_{k\ge m}r_k$.
Let $\bar p=(p_0,\ldots,p_{m-1},P_m)$ and
$\bar r=(r_0,\ldots,r_{m-1},R_m)$, with final index $\infty$.
With real symmetric $3\times3$ preparation variables and $s\in\mathbb R$,
define the attained finite SDP

$$
\begin{aligned}
\delta_m=\min\ &2s,\\
C_j&\succeq0,\quad\operatorname{Tr}C_j=1,\quad JC_jJ=C_j
\quad(j=0,\ldots,m-1,\infty),\\
\Pi_P-\sum_j\bar p_jC_j&\preceq sI_3,\qquad
\Pi_{Q_+}-\sum_j\bar r_jC_j\preceq sI_3.
\tag{1210.1}
\end{aligned}
$$

This is the exact restriction to a single preparation at every count
$k\ge m$, with unrestricted density outputs within the displayed
symmetry reduction.

**theorem 1210.1 (A priori exact cutoff for all fixed parameters).**
If $\nu>0$, every integer $m\ge1$ satisfying

$$
R_m<\min\{\eta,v\}
\tag{1210.2}
$$

obeys $\delta_m=\delta$. In particular one may prescribe, before
optimizing any preparation or dual witness,

$$
m=\min\left\{n\ge1:
\frac{((\nu+\lambda)/2)^n}{n!}<\min\{\eta,v\}\right\}.
\tag{1210.3}
$$

The set is nonempty. At $\nu=0$ take $m=1$, with no tail condition.
Thus the entire limiting optimum, including the above-floor region,
equals a finite SDP with a parameter-prescribed exact cutoff.

Proof. Composition with count coarsening always gives $\delta_m\ge\delta$.
First suppose $\nu>0$ and $\delta=d$. By I Proposition 122.2 an
optimal floor decoder is a randomized lower-tail test at $r$-level $u$,
preparing $f_k\Pi_E+(1-f_k)\Pi_O$. Since
$\sum_{k<m}r_k=1-R_m>1-v=u$, its boundary lies below $m$.
Its entire tail already prepares $\Pi_O$.

Suppose instead $\delta>d$, and choose an optimal pair from Theorem
1209.1. Proposition 1208.1 and $R_m<\eta$ imply that some $k_0<m$
has a positive odd preparation weight. Complementarity gives
$\Gamma(\ell_{k_0})\le c$, and hence $c\ge b$.
If $c>b$, then $\Gamma(\ell_k)<c$ for every $k\ge m$.
Indeed, otherwise a top even vector $x$ at $\ell_k<\ell_{k_0}$
would have $\langle x,Ax\rangle>0$, since its $B$ expectation is at
most $b<c$. Its Rayleigh quotient at $\ell_{k_0}$ would exceed $c$,
a contradiction. Thus every such $C_k$ is exactly $\Pi_O$.

If $c=b$, the Rayleigh quotient at $w$ gives
$b+\ell_{k_0}a|\langle w,\psi\rangle|^2\le b$.
Therefore $w\perp\psi$, and $a\ell_{k_0}\le b$.
Strict likelihood ordering implies $a\ell_k<b$ for $k\ge m$,
so every tail preparation has the form
$f_k\Pi_w+(1-f_k)\Pi_O$.
Replace the whole tail by

$$
C_\infty=\bar f\Pi_w+(1-\bar f)\Pi_O,
\qquad \bar f=R_m^{-1}\sum_{k\ge m}r_kf_k.
\tag{1210.4}
$$

This preserves the recovery mixture exactly. The change in the source
mixture is a scalar multiple of $\Pi_w-\Pi_O$, which annihilates
$\psi$. Its positive residual eigenpair $(\psi,\delta/2)$ is therefore
preserved. The new residual is still a pure projector minus a density;
it has at most one positive eigenvalue and trace zero, so its full
error is still exactly $\delta$. This treats persistent ties without
requiring preservation of a second tail moment. All earlier ties were
retained in the finite optimization. For this dual, the infinite tail
support sum also equals $cR_m$: each tail matrix is bounded by
$cr_kI$ and has that odd eigenvalue, and the same holds after summing.

For $\nu=0$, the source count is zero almost surely. Replacing all
positive-count preparations by their conditional $r$ average preserves
both decoded mixtures, for every decoder. Equivalently the two-outcome
laws are $(1,0)$ and $(q,1-q)$, the endpoint of IX §§757–761.
Finally, for $K\sim\operatorname{Poi}(\mu)$, $\mu=(\nu+\lambda)/2$,
$\Pr(K\ge m)\le\mathbb E(K)_m/m!=\mu^m/m!$.
The latter tends to zero, proving (1210.3) and termination.
$\square$

For a smaller exploratory cutoff $n\ge1$, a concise certified enclosure
is $0\le\delta_n-\delta\le2R_n\le2\mu^n/n!$:
replace any optimal tail by a fixed density and use the triangle
inequality; $P_n\le R_n$ by independent Poisson addition.
This bound controls coarsening only. Numerical SDP certificates must
also enclose coefficient and feasibility errors; computable parameter
representations and outward bounds can certify a strict cutoff test.

## 1211. An exact above-floor example and actual joint physical inverses

**corollary 1211.1 (A ten-output above-floor program).** At
$q=1/2$, $\nu=4$, $\lambda=2\log2$, one has

$$
\frac{\sqrt{15}}4=d<\delta=\delta_9
\le D=\frac{\sqrt{15}}6+\frac{\sqrt2}3
<\sqrt{\frac32}.
\tag{1211.1}
$$

Proof. Here $u=5/8$, $v=3/8$, $h=4/5$ and the Poisson means are
$2,2+\log2$. Their affinity is $e^{-\Delta_\mu^2/2}$ with
$\Delta_\mu=\sqrt{2+\log2}-\sqrt2$. Cauchy–Schwarz gives
$\operatorname{TV}(p,r)\le\sqrt{1-e^{-\Delta_\mu^2}}<\Delta_\mu$,
and $\log2<7/10$ implies
$\Delta_\mu<7/(20\sqrt2)<1/4$.
Consequently the maximum source mass of an $r$-level-$u$ test satisfies
$x_\nu(u)\le u+\operatorname{TV}(p,r)<7/8$.
The strictly decreasing floor source error of I §122 obeys

$$
f(7/8)=\frac18+\sqrt{\frac{229}{320}}
>\frac{\sqrt{15}}4,
$$

where the last comparison is equivalent to
$\sqrt{15}>19/5$, and $15>361/25$. I Theorem 122.1 therefore gives
$\delta>d$. This is a strict comparison, not a numerical value of
$\delta-d$.

Here $F=(3+\sqrt{41})/8$, and the larger term in (1208.3) is the
displayed $D$: $2F/3<5/6<(2d+R)/3$.
Moreover

$$
\eta=\frac{\sqrt6}4-\frac{\sqrt{15}}{12}-\frac{\sqrt2}6
>\frac{61}{100}-\frac{31}{96}-\frac{17}{72}
=\frac{367}{7200}>\frac1{20},\qquad
\frac{(2+\log2)^9}{9!}<\frac{(27/10)^9}{9!}<\frac1{20}<v.
$$

The square-root bounds follow by squaring the positive rationals
$61/25$, $31/8$, $17/12$. Also
$e^{7/10}>1+7/10+(7/10)^2/2+(7/10)^3/6>2$.
Thus $m=9$ satisfies the exact cutoff condition. It is a sufficient
cutoff; minimality is not asserted. $\square$

**corollary 1211.2 (Asymptotically optimal common physical reverse).**
In the faithful experiment (121.1), with actual encoder
$T=\operatorname{Tr}_E$, actual ordinary-Petz targets
$A_{N,0}=\rho^{\otimes N}$, $A_{N,\pm}=(Y^{(\pm)})^{\otimes N}$,
and sequences $N\Delta\to\lambda$, $N(1-b)\to\nu$,
the physical full-norm reverse deficiency satisfies
$\delta_N\to\delta=\delta_m$. An optimizer of (1210.1) gives one
label-independent joint-output CPTP inverse with maximum error
$\delta+o(1)$.

Proof. Compose the retained-to-Poisson channel of I Theorem 121.1,
the finite count coarsening, the optimal qutrit preparation, and that
theorem's qutrit-to-physical-joint inverse channel. The latter restores
the joint spin blocks, multiplicities and flags; it is the joint inverse,
not a preparation of retained marginals alone. Contractivity bounds the
physical error by $\delta$ plus the two vanishing comparison errors.
Conversely, compose any physical inverse with the Poisson-to-retained
and physical-joint-to-qutrit channels of §121. This gives
$\delta\le\delta_N+o(1)$, proving convergence and optimality.
All maps may depend on the fixed known parameters and sequence, never
on the label. The two returned labels still share one retained law.
$\square$

## 1212. Poisson-cutoff antecedents, attribution and formalization scope

The physical two-way experiment, pair floor, exact floor criterion
and support transition belong to I §§121–125. II Proposition 140.1
already supplies the exact finite count/Schur SDP, and II Theorem 141.1
the inclusive eventual physical-floor result on its specified sequence.
IX §§757–761 own the sharp zero-opening scalar solution, rank transitions
and faithful transfer. XXII §§1194–1198 own the finite faithful rare-count
certificates and strict cost of merging positive counts. The present
`repo-derived` extension is the positive-opening full-witness dual and
the prescribed exact finite limiting SDP, including tied optimal tails.
Within fixed known parameters this supplies the above-floor variational
characterization left outstanding in I §125 and XXII §1198.
It adds no external priority claim.

The supplied `poisson-finite-tail-dual-proof.txt` is the author input;
its independent `poisson-finite-tail-audit/result.json` records APPROVE
for the base finite-tail theorem. The stronger prescribed cutoff and
tied conditional replacement are supplied in
`poisson-explicit-exact-cutoff.txt` and `poisson-tie-tail-constant.txt`.
The one-constant trial is credited to the supplied Oracle-derived
`poisson-constant-trial-simplification.txt`; its proposed sign-invariant
dual is not used. The base audit does not certify these later
strengthenings. The supplied `poisson-explicit-cutoff-audit/review.txt`
now records terminal independent APPROVE for the prescribed cutoff and
tied conditional replacement, using the earlier piecewise strict
constant bound. Proposition 1208.1 uses the simpler constant trial,
whose complete strict-bound proof is given above. The overlapping
same-turn dual/rank arguments and the additional certificate are
credited distinctly in §1213. The exact reviews are preserved in
`replay/poisson-exact-cutoff/`. No new Oracle call or delegated review
was obtained for this publication.

The exact additional targets for existing Requests #1285 are
`proposition/1208.1`, `theorem/1209.1`, `theorem/1210.1`,
`corollary/1211.1` and `corollary/1211.2`, with their displayed
hypotheses and full-norm convention. Canonical atom IDs and contexts are generated by the scoped native
intake accompanying this publication. These ordinary mathematical
results do not assert Lean/kernel acceptance or frozen coverage.
The fixed-parameter limiting value is characterized exactly by a finite
SDP; an elementary scalar formula at general positive opening, uniform
simulation with unknown parameters, simultaneous physical unbounded
opening, and unrestricted ordinary $C(2)=6$ remain outside this result.
Exact finite-$N$ attainment retains the hypotheses of II §§140–141;
the present asymptotic transfer alone adds no such assertion.

## 1213. Four real parameters and a certified positive-opening coarsening loss

Keep exactly the fixed known parameters, full norm, targets and actual
labels of (1208.1)–(1208.2). The following parametrizes the same dual;
it does not supply a second proof of Theorem 1209.1.

**proposition 1213.1 (Compact four-real-parameter value).** Put
$\beta=2-\alpha$, let $\xi\in S^1\subset\operatorname{span}\{E,F\}$
and $z=(z_e,z_o)\in S^2\subset\mathbb R^3$, and define

$$
\begin{gathered}
e(\ell)=\frac{\alpha\ell+\beta\|z_e\|^2+
\sqrt{(\alpha\ell-\beta\|z_e\|^2)^2+
4\alpha\beta\ell(\xi\mathbin{\cdot}z_e)^2}}2,\qquad
c=\beta z_o^2,\\
\delta=\max_{\substack{0\le\alpha\le2\\\xi\in S^1,\ z\in S^2}}
\left\{\alpha|\langle P,\xi\rangle|^2+
\beta|\langle Q_+,z\rangle|^2-
\sum_{k\ge0}r_k\max\{c,e(\ell_k)\}\right\},\qquad
\ell_k=p_k/r_k.
\tag{1213.1}
\end{gathered}
$$

Here the overlaps use the vectors in (1208.1). For $\nu>0$ the
likelihood ratios are (1209.3); at $\nu=0$ they are
$\ell_0=q^{-1}$ and $\ell_k=0$ for $k>0$, so the sum has just two
aggregated terms. The four real parameters are $\alpha$, one circle
angle and two sphere angles. The maximum is attained.

Proof. Since $\delta\ge d>0$, at every optimal primal–dual pair
each nonzero witness is supported on the one-dimensional positive
eigenspace of its pure-target residual, by the same slackness argument
as in Theorem 1209.1. This argument also holds at $\delta=d$;
zero witnesses are allowed. The source eigenvector is even. Real
preparations permit real witnesses by conjugation averaging. Thus an
optimal pair has $2H_0=\alpha\Pi_\xi$,
$2H_1=\beta\Pi_z$, with an arbitrary unit vector assigned to a zero
multiplier. Every such pair is dual feasible. The even top eigenvalue
of $\alpha\ell\Pi_\xi+\beta|z_e\rangle\langle z_e|$ is the
displayed $e(\ell)$; its odd competitor is $c$. Substitution in
(1209.1), retaining the full target pairing with $z$, proves (1213.1).
Compactness and uniform probability-tail convergence give attainment.
This is an exact value reduction, with no elementary closed-form or
unique-optimizer assertion. $\square$

**theorem 1213.2 (Exact count-zero/positive separation).** At
$\lambda=\nu=2\log2$, let $\delta_{\rm full}$ be (1208.2) and
$\delta_{\rm merge}$ the optimum when the only observed record is
$K=0$ versus $K>0$. Then

$$
\begin{aligned}
0.9683054805&\le\delta_{\rm full}\le0.9683054812,\\
0.9713016958&\le\delta_{\rm merge}\le0.9713016965,\\
\delta_{\rm merge}-\delta_{\rm full}
&\ge\frac{14981073}{5000000000}=0.0029962146,\\
\delta_{\rm full}-\frac{\sqrt{15}}4&>0.0000596439.
\tag{1213.2}
\end{aligned}
$$

The maximum pairwise deficiency is exactly $d=\sqrt{15}/4$.
Both value intervals have width $7/10^{10}$. These are exact rational
enclosures of the original infinite Poisson optimum and of its stated
two-outcome coarsening, over all common quantum decoders.

Proof. Write $L=\log2$. Here $q=1/2$, $u=5/8$, $v=3/8$, $h=4/5$,
and the target projectors in the ordered basis $E,F,O$ are

$$
\Pi_P=\begin{pmatrix}4/5&2/5&0\\2/5&1/5&0\\0&0&0\end{pmatrix},
\quad
\Pi_{Q_+}=\begin{pmatrix}5/8&0&\sqrt{15}/8\\0&0&0\\
\sqrt{15}/8&0&3/8\end{pmatrix},\quad
\Pi_{Q_-}=J\Pi_{Q_+}J.
\tag{1213.3}
$$

The source and recovery means are $L,2L$, respectively, with
$(p_0,p_1,p_2)=(1/2,L/2,L^2/4)$ and
$(r_0,r_1,r_2)=(1/4,L/2,L^2/2)$; the tails are their exact
complements to one. The merged laws are exactly $(1/2,1/2)$ and
$(1/4,3/4)$, with the latter law on BOTH recovery labels.

The complete finite rational witness is
`replay/poisson-exact-cutoff/exact-poisson/certificate.json`.
Its full primal prepares the supplied densities $A_0,A_1,A_2$ and
$\Pi_O$ at every $k\ge3$; the merged primal uses its two supplied
densities. Its duals are rational $X,Y\succeq0$ with
$\operatorname{Tr}(X+Y)=2$, $X$ even, and $B=\mathcal E_J(Y)$.
The full support caps obey

$$
c_jI-\ell_jX-B\succeq0\quad(j=0,1,2),\qquad
c_TI-X/4-B\succeq0,\qquad c_T=B_{OO},
\tag{1213.4}
$$

where $(\ell_0,\ell_1,\ell_2)=(2,1,1/2)$ and
$\ell_k=2^{1-k}\le1/4$ for every $k\ge3$.
Thus the last cap holds at every tail count by adding
$(1/4-\ell_k)X\succeq0$, and is attained on $O$. The full
all-decoder lower bound is consequently
$\operatorname{Tr}(X\Pi_P)+\operatorname{Tr}(Y\Pi_{Q_+})
-\sum_{j=0}^2r_jc_j-r_{\ge3}c_T$.
The merged dual uses the two ratios $2,2/3$. These are feasible
witnesses in twice (1209.1); neither dual target is parity-pinched.
The infinite-tail converse does not presume a constant-tail optimizer.

Run `python3 -B replay/poisson-exact-cutoff/exact-poisson/verify_certificate.py`
from the repository root. The unchanged standard-library verifier
checks all 140 nonempty principal minors of 20 symmetric matrices,
exact density and dual normalizations, and all support caps. Its 208
checks use the positive 80-term series
$L=2\sum_{n\ge0}3^{-2n-1}/(2n+1)$ with remainder bounded by
$2\,3^{-161}/(161(1-1/9))$, and an integer-square-root bracket
for $\sqrt{15}$ at denominator $10^{60}$. It checks the nominal
primal residuals exactly and bounds their true coefficient/target
perturbations by $10^{-30}$ in operator norm. Adding this to each
supplied $s$ gives the rigorous full-norm upper bound $2(s+10^{-30})$.
Outward rational rounding gives precisely the two intervals in
(1213.2); subtracting their endpoints gives the displayed gap.

The recovered pair's identical law gives exact deficiency $d$, while
each source/recovery pair has the constant midpoint upper bound
$\sqrt{1-q}=1/\sqrt2<d$. The full certified lower endpoint squared
exceeds $15/16$; subtracting the upper $\sqrt{15}/4$ bracket gives
the stated strict excess. Independently, the exact floor test has
boundary count 2 and power $11/16+L/4$, strictly below
$d(2-d)/(2d-4/5)$; the verifier certifies this inequality too.
Thus the full observation itself is above its pair floor.
The source and both actual joint physical returns retain the fixed-
parameter asymptotic interpretation of Corollary 1211.2. For the
zero/positive record, convergence of the two physical zero-count
probabilities gives the same coarsened limiting experiment.
$\square$

This fixture has $\nu=2\log2$, distinct from the $\nu=4$ example
of §1211 and from the faithful finite-$N$ certificate in XXII.
Its full witness uses an odd tail starting at 3; the nonzero-width
enclosures alone do not assert $\delta_{\rm full}=\delta_3$.
The prescribed exact finite equality at every parameter remains
Theorem 1210.1, including its tied branch and $\nu=0$ endpoint.

The supplied `ternary-reverse/exact-poisson-research/proof.txt` owns
this explicit parametrization and separation certificate;
`poisson-separation-audit/audit.txt` records terminal independent
APPROVE, including independent rational replay (259 checks, 161
principal minors). The shared dual/rank arguments overlap the
same-turn finite-cutoff derivation; no priority between them is
assigned. The full research proof, exact certificate, unchanged
verifier and exact output are preserved in the portable `exact-poisson/`
packet above. `replay/poisson-exact-cutoff/provenance.json` records
the exact supplied input hashes and reviews. These are repo-derived
ordinary mathematical results. All original physical assumptions,
both phase targets and source attributions remain in force; no
finite-$N$ equality/rate, unknown-parameter simulator, simultaneous
unbounded-opening theorem, Lean acceptance or unrestricted ordinary
$C(2)=6$ claim is added.

## 追加锚（本行以下为增补区）

## 1214. Retained-diagonal tails: physical data and complementary reductions

This batch extends the ordinary finite-tail results of Theory [#1277](https://github.com/the-omega-institute/trureturing-source-theories/pull/1277), §§1199–1207. It retains the actual marginal and recomputed-return requirements of VI §486, the signed surplus identity of VI §521, and the compensated-head construction of VI §523 (also IV §368). No earlier atom or claim is changed. The sharp linear crossing constant of §1204 and the below-six coherent fixture of §1205 retain their original attribution. The new results concern an exact nonlinear envelope, exact two-sign decision compression, and a uniform approximate compressor of the supplied pair.

**Definition 1214.1 (finite physical subclass).** Use natural logarithms and unhalved trace norms. Let $R=\mathbb C^2$, $E=E_h\oplus E_t$, $r=\dim E_h\ge1$, $n=\dim E_t<\infty$, and $0<\theta<1$. On the reducing environmental summands put

$$
\rho=A_h\oplus\theta U,\qquad \sigma=B_h\oplus\theta S,
\qquad U=\tfrac12\operatorname{diag}(u_0,u_1),\quad
S=\tfrac12\operatorname{diag}(s_0,s_1).
$$

The positive head blocks have equal trace $1-\theta$, supported source and finite relative entropy. Each $u_i,s_i$ is an environmental density with $D(u_i\Vert s_i)<\infty$. Both tails have retained marginal $I_2/2$. Their common retained diagonal basis is the eigenbasis of the **actual** global likelihood

$$
P=\operatorname{Tr}_E\rho,\quad Q=\operatorname{Tr}_E\sigma,\quad
L=Q^{-1/2}PQ^{-1/2}=\operatorname{diag}(\lambda_0,\lambda_1),
\qquad 0<\lambda_0<1<\lambda_1.
$$

The head is arbitrary subject to these compatibility conditions; in particular $P,Q$ need not commute. Balanced positive tail mass makes both marginals faithful. No commutation within or between environmental conditionals is imposed. All dimensions in this batch are finite. Let $T$ erase only $E_t$ to one flag, keeping $E_h$, and define

$$
\begin{aligned}
H_i&=u_i-\lambda_i s_i,&d_i&=D(u_i\Vert s_i),\\
z&=(\lambda_1-\lambda_0)/2,&
a&=\|A_h-\sqrt{B_h}(L\otimes I_r)\sqrt{B_h}\|_1,\\
e_T&=a+\theta z,&\Delta_T&=D(A_h\Vert B_h)-D(P\Vert Q).
\end{aligned}
$$

**Proposition 1214.2 (actual benchmark and gap).** The ordinary return is $Y=\sqrt\sigma(L\otimes I_E)\sqrt\sigma$. Its tail blocks are $\theta\lambda_i s_i/2$ and its erased tail is $\theta L/2$. Consequently

$$
\begin{aligned}
e&=\|\rho-Y\|_1=a+\tfrac\theta2(\|H_0\|_1+\|H_1\|_1)
=e_T+\theta(h_0+h_1),\\
\Delta&=D(\rho\Vert\sigma)-D(P\Vert Q)
=\Delta_T+\tfrac\theta2(d_0+d_1),\qquad
h_i=\tfrac12(\|H_i\|_1-|1-\lambda_i|),\\
0&<\Delta_T\le\Delta<\infty,\qquad 0\le e,e_T\le2.
\end{aligned}
$$

Proof. Direct-sum roots give the stated actual returns, including supported singular tail blocks. Direct-sum logarithms cancel the common $\theta/2$ factors. The head entropy is unnormalized, with equal head traces; no separate head-only DPI is used. The kept-head inclusion and tail Kraus operators $|f\rangle\langle j|$ define $T$ and preserve both retained marginals on all operators. Full-output DPI gives $\Delta_T\ge0$. If equality held, supported Petz equality in VI §486 would give $e_T=0$, contrary to $e_T\ge\theta z>0$. Both returns have trace $\operatorname{Tr}QL=1$, giving the norm bounds. The same direct calculation applies after any single environmental tail CPTP map, with head and tail kept orthogonal: the recomputed tail return is $\theta\operatorname{diag}(\lambda_i C(s_i))/2$. Thus benchmark transport is proved here from retained diagonality. $\square$

## 1215. Exact finite-entropy conjugate and binary physical replacement

**Lemma 1215.1 (exact binary entropy conjugate).** For $\lambda>0$, $\lambda\ne1$, $k\ge0$, and $h_\lambda(u,s)=(\|u-\lambda s\|_1-|1-\lambda|)/2$,

$$
\sup_{u,s}\{kh_\lambda(u,s)-D(u\Vert s)\}=C_\lambda(k),
$$

where the supremum runs over all finite supported density pairs. Put $C_\lambda(0)=0$. For $k>0$ set

$$
\begin{array}{c|c|c}
& R & C_\lambda(k)\\ \hline
\lambda>1 & k\lambda/(e^k-1) & 0\ (R\ge1),\quad R-1-\log R\ (R<1)\\
0<\lambda<1 & k\lambda/(1-e^{-k}) & 0\ (R\le1),\quad R-1-\log R\ (R>1).
\end{array}
$$

Faithful classical binary pairs attain every value, including the branch endpoints. In an active branch, write $u=(x,1-x)$, $s=(y,1-y)$ and take

$$
\begin{aligned}
\lambda>1:&\quad A=e^k-1,\ B=k\lambda,\quad
 y=B^{-1}-A^{-1},\quad x=e^ky/(1+Ay),\\
\lambda<1:&\quad A=1-e^{-k},\ B=k\lambda,\quad
 y=A^{-1}-B^{-1},\quad x=e^{-k}y/(1-Ay).
\end{aligned}
$$

Proof. Measure the positive event of $u-\lambda s$ for $\lambda>1$, and the negative event for $\lambda<1$. Binary DPI bounds the objective by, respectively,

$$
\max_{0\le y\le1}\{\log(1+(e^k-1)y)-k\lambda y\},\qquad
\max_{0\le y\le1}\{\log(1-(1-e^{-k})y)+k\lambda y\}.
$$

Gibbs optimization over the first binary probability gives these formulas exactly. Both are concave scalar problems. An inactive derivative at zero gives value zero; otherwise the critical point is the displayed $y$ and substitution gives $R-1-\log R$. It lies below one: in the first case $B>A/(1+A)$ follows from $k\lambda>k>1-e^{-k}$; in the second $B<A/(1-A)$ follows from $k\lambda<k<e^k-1$. Activity makes $y>0$, and the tilted $x$ lies strictly between zero and one. The selected residual crossing is positive, by $k>1-e^{-k}$ or $1-e^{-k}>ke^{-k}$ respectively; its complementary outcome has the opposite sign. Hence its excess is the full trace-norm excess, proving attainment rather than a relaxed binary bound. On every inactive branch, at $k=0$, and at activation equality, use $u=s=(1/2,1/2)$. $\square$

The zero interval recovers the inherited rare-event root $e^{t_\lambda}-1=\lambda t_\lambda$ of §1204. The formula above retains the entire finite entropy cost beyond that linear threshold.

**Theorem 1215.2 (sharp fixed-head envelope).** Fix the compatible head, $\theta,P,Q,L$ of Definition 1214.1. For every $c>0$, over all finite tails of that model,

$$
\begin{aligned}
\sup(e^2-c\Delta)&=\max_{0\le w\le2}\Psi_c(w),\\
\Psi_c(w)&=2we_T-w^2-c\Delta_T
+\tfrac{c\theta}2\left[C_{\lambda_0}(4w/c)+C_{\lambda_1}(4w/c)\right].
\end{aligned}
$$

Faithful binary environmental tails attain the maximum. Equivalently, put

$$
\begin{aligned}
R_c&=\max_{0\le w\le2}\left\{-(w-e_T)^2+
\tfrac{c\theta}2[C_{\lambda_0}(4w/c)+C_{\lambda_1}(4w/c)]\right\},\\
M_c&=c\Delta_T-e_T^2.
\end{aligned}
$$

Then $\sup(e^2-c\Delta)=R_c-M_c$: coefficient $c$ holds for every such tail if and only if $M_c\ge R_c$. If $R_c>M_c$, this constructs a faithful-tail physical pair above $c$, with the unchanged compatible head and actual marginals.

Proof. Use $e^2=\max_{0\le w\le2}(2we-w^2)$ and Proposition 1214.2. The contribution of row $i$ is $2w\theta h_i-c\theta d_i/2$, so Lemma 1215.1 has argument $4w/c$. Interchanging two suprema gives the formula without a minimax assertion. Continuity on $[0,2]$ gives a maximizer $w_*$. Choose both binary conditional maximizers at this same $w_*$, on one common binary environmental alphabet. They define a new physical pair and need not be two measurements of the supplied pair. Its affine surplus at $w_*$ equals $\Psi_c(w_*)$; its actual squared surplus is larger by $(e'-w_*)^2$. The universal upper bound forces this square to vanish, proving exact attainment even at endpoints. Completion of the square gives $R_c-M_c$. All constructed gaps satisfy $\Delta'\ge\Delta_T>0$. $\square$

**Corollary 1215.3 (replacement at least as good as the input).** Every input of Definition 1214.1 with score $q=e^2/\Delta>0$ has a replacement with the same head, $\theta,P,Q$ and environmental tail dimension two, whose score is at least $q$.

Proof. Apply Theorem 1215.2 with $c=q$; the original surplus is zero, so the attained maximum is nonnegative. Divide by its positive gap. $\square$

This is replacement of the pair for an extremal problem. It does not give an environmental channel on that input. It supplies neither a physically strict seed nor the unrestricted localization assertion XXII §1183.1. The feasibility relation between actual head data and $M_6\ge R_6$ remains open.

## 1216. Exact physical preservation of both conditional signs

**Theorem 1216.1 (contrast quotient and exact minimum).** Let $\Pi_i=1_{(0,\infty)}(H_i)$ and $\mathcal A=\operatorname{alg}^*(I,\Pi_0,\Pi_1)$. An environmental tail CPTP quotient of this algebra preserves both conditional norms and the actual $e$, while decreasing $\Delta$. It has quantum width at most two. If **both $H_i$ are invertible**, its least total output tail dimension, among all head-preserving environmental CPTP encoders with $e_C=e$, is

$$
\mathcal A=\bigoplus_b M_{d_b}\otimes I_{f_b},\qquad
 d_{\min}=\sum_b d_b=j+2m.
$$

Here $j\le4$ counts nonempty common scalar sectors $(0,0),(0,1),(1,0),(1,1)$, and $m$ counts distinct interior Jordan angles, with repeated angles contributing multiplicity only. Under the same invertibility hypothesis, a classical-output tail encoder preserves $e$ exactly if and only if $[\Pi_0,\Pi_1]=0$; at most four classical flags then suffice. For supplied positive-loss inputs with $e>0$, the exact quotient has positive loss and score at least the original score.

Proof. In a Wedderburn decomposition send each diagonal block to its partial trace over the multiplicity space. This is CPTP, and its unital adjoint pulls both $\Pi_i$ back exactly. The positive-effect variational formula and contraction therefore preserve each norm. The actual-return calculation of Proposition 1214.2 and global DPI give the claims for $e,\Delta$; zero output gap would force zero residual by VI §486.

For necessity, equality of the two-norm sum forces equality termwise. An invertible Hermitian input has a unique optimal effect, its positive spectral projection. Thus output optimal effects $E_i$ obey $C^*(E_i)=\Pi_i$. Restrict output to $\operatorname{supp}C(I)$, where $C(I)$ is faithful. Schwarz and $0\le E_i\le I$ give

$$
\Pi_i=(C^*E_i)^2\le C^*(E_i^2)\le C^*(E_i)=\Pi_i.
$$

Taking the trace of $C^*(E_i-E_i^2)=0$ against $I$ and using that faithfulness proves $E_i^2=E_i$. Equality in Schwarz puts these effects in the multiplicative domain, hence gives a surjective star homomorphism $\operatorname{alg}^*(I,E_0,E_1)\to\mathcal A$. A finite-dimensional algebra quotient retains each simple summand of its image. A faithful representation on the output therefore needs dimension at least $\sum_b d_b$, attained by the quotient. A classical output has commutative image, proving necessity of commutation; the joint sector measurement proves sufficiency.

For completeness, diagonalize $\Pi_0\Pi_1\Pi_0$ on $\operatorname{ran}\Pi_0$. Every interior eigenvalue $t$ gives planes with

$$
\Pi_0=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
\Pi_1=\begin{pmatrix}t&\sqrt{t(1-t)}\\\sqrt{t(1-t)}&1-t\end{pmatrix}.
$$

Each distinct interior $t$ gives one $M_2$ summand; equal angles give multiplicities. Endpoints give the four possible scalar sectors. This proves the formula. $\square$

For singular residuals the chosen sign-projection quotient still supplies an upper bound; this minimum and the classical iff are not asserted for singular inputs. Width two with many classical sectors is not a bound of two on their sum dimension. This theorem concerns fixed norm contrasts, not the exact entropy-retention algebras of VI §§527–530.

## 1217. Certified all-classical separator below six

**Proposition 1217.1 (faithful physical fixture).** Let $r=1$, $n=2$, $\theta=1/10$, and

$$
\begin{aligned}
Q&=\begin{pmatrix}1/2&1/10\\1/10&1/2\end{pmatrix},&
L&=\operatorname{diag}(1/2,3/2),\\
P&=\begin{pmatrix}1/2-\sqrt6/10&1/10\\1/10&1/2+\sqrt6/10\end{pmatrix},&
A_h&=P-I/20,\quad B_h=Q-I/20,\\
s_0&=s_1=I/2,&u_0&=(I+4Z/5)/2,\quad u_1=(I+4X/5)/2.
\end{aligned}
$$

Here $X,Z$ are Pauli matrices. These data give faithful six-dimensional global states with actual marginals $P,Q$, $P=\sqrt QL\sqrt Q$, and $[P,Q]\ne0$. For every classical tail CPTP encoder, regardless of alphabet size,

$$
v_C\le\sqrt{57}/10<4/5=v,\qquad
 e-e_C\ge(8-\sqrt{57})/100>0.
$$

Their exact quantum tail minimum is two. Both the original score and the one-flag erased score are below six.

Proof. Cayley–Hamilton gives $\sqrt Q=(Q+\sqrt{\det Q}I)/\sqrt{1+2\sqrt{\det Q}}$, verifying $P=\sqrt QL\sqrt Q$. The spectra of $P,Q$ are $(5\pm\sqrt7)/10$ and $3/5,2/5$. Subtracting $I/20$ leaves faithful heads, and $[P,Q]_{12}=-\sqrt6/50$. Both $u_i$ have spectrum $1/10,9/10$. Directly

$$
H_0=I/4+(2/5)Z,\quad H_1=-I/4+(2/5)X,
\quad \Pi_0=(I+Z)/2,\quad\Pi_1=(I+X)/2.
$$

Thus $v=4/5$, $z=1/2$, and Theorem 1216.1 gives the minimum. For a classical encoder write its POVM effects as $E_j=w_j(I+n_j\cdot\sigma)$ with $\sum w_j=1$, $\sum w_jn_j=0$, and $|n_j|\le1$. Then

$$
4v_C=\sum_jw_j\bigl(|1+(8/5)n_{j,z}|+|1-(8/5)n_{j,x}|\bigr).
$$

Cauchy–Schwarz within each outcome and over the weights gives

$$
(4v_C)^2\le2\sum_jw_j\bigl[(1+(8/5)n_{j,z})^2+(1-(8/5)n_{j,x})^2\bigr]
\le228/25.
$$

The linear means vanish and $n_x^2+n_z^2\le1$. The strict rational comparison $57<64$ proves the separator uniformly in the alphabet.

To certify the actual scores, set $a=(4\sqrt6-\sqrt{77})/20$, $p_\pm=(5\pm\sqrt7)/10$, $a_\pm=(9\pm2\sqrt7)/20$, and $d=(9/10)\log(9/5)+(1/10)\log(1/5)$. Exact pinching identities give

$$
\begin{aligned}
\Delta_T={}&\sum_\pm a_\pm\log a_\pm-(11/20)\log(11/20)-(7/20)\log(7/20)\\
&-\sum_\pm p_\pm\log p_\pm+(3/5)\log(3/5)+(2/5)\log(2/5),\\
e_T&=a+1/20,\quad e=a+2/25,\quad\Delta=\Delta_T+d/10.
\end{aligned}
$$

The preserved outward Arb replay gives $0.016379<\Delta_T<0.016380$, $0.053185<\Delta<0.053186$, $0.323399<e^2/\Delta<0.323400$ and $0.624643<e_T^2/\Delta_T<0.624644$. The independent audit also certifies these signs by rational outward intervals. $\square$

This is a residual separator, not a strict-score seed or a classical-score obstruction: erasure actually increases this fixture's score while losing residual.

## 1218. Conditional exact dimension obstruction in the strict class

**Theorem 1218.1 (conditional attachment).** Assume a faithful finite seed on $R\otimes E_h$ with $0<\Delta_s<\infty$ and score $q_s>6+\eta$, $\eta>0$. Then one can choose a single $\theta>0$ such that, for every $m\ge1$, a faithful input of Definition 1214.1 has the seed's original $P,Q$, the same positive finite score above $6+\eta$ independently of $m$, and exact head-preserving residual-preservation minimum tail dimension $2m$.

Proof. The inherited commuting-marginal bound (Base Theorem 13.1) forces noncommuting $P,Q$; the actual eigenvalues of $L$ straddle one. Choose $m$ distinct interior angles and their two rank-$m$ projections $\Pi_0,\Pi_1$ on $\mathbb C^{2m}$ as in Theorem 1216.1. Put

$$
\begin{aligned}
s_i&=[b_i\Pi_i+(1-b_i)(I-\Pi_i)]/m,\quad
u_i=[a_i\Pi_i+(1-a_i)(I-\Pi_i)]/m,\\
(a_0,b_0)&=(1-\lambda_0/4,1/2),\quad
(a_1,b_1)=(3/4,1/(2\lambda_1)).
\end{aligned}
$$

All probabilities are interior. The eigenvalues of $mH_0$ are $1-3\lambda_0/4>0,-\lambda_0/4<0$, and those of $mH_1$ are $1/4>0,3/4-\lambda_1<0$. Thus their unique positive sign projections are exactly the selected ones, and the exact minimum is $2m$. Their norms and entropies $d_i=d_{\rm Ber}(a_i\Vert b_i)$ are independent of both $m$ and the angles: rank multiplicities cancel $m$ and the entropy's $\log m$ terms cancel.

Use the already established VI §523 compensated attachment, $\xi=(I_R/2)\otimes I_{E_h}/r$, with $A_h=\rho_s-\theta\xi$, $B_h=\sigma_s-\theta\xi$. For $\theta<\min(1,2r\lambda_{\min}(\rho_s),2r\lambda_{\min}(\sigma_s))$ both heads are faithful. The heads lose exactly $\theta I_2/2$ in each marginal and the balanced tails add it back. Only the two dimension-independent tail scalars enter $e,\Delta$; finite faithful head continuity as $\theta\downarrow0$ therefore gives one $\theta$ retaining the seed's strict margin for all $m$. Apply Theorem 1216.1. $\square$

The seed remains hypothetical. An encoder below $2m$ strictly loses residual, but entropy removal can compensate that loss in its score. This is neither a strict-score impossibility nor a bound for encoders mixing head and tail.

## 1219. Uniform same-input strict-threshold tail compression

**Lemma 1219.1 (quadratic angle grouping).** For every integer $N\ge1$ put $s=\sin(\pi/(4N))$. Given either choice $j$ of exact sign and the other index $k$, one environmental tail CPTP map has output dimension at most $4+2N$, preserves $\|H_j\|_1$, and satisfies

$$
0\le e-e_C\le\theta s^2\|H_k\|_1,\qquad \Delta_C\le\Delta.
$$

It applies also to singular supported conditionals and singular residuals.

Proof. Decompose the two sign projections into their at most four common scalar types and Jordan planes. Choose each plane's basis so that the exact sign is $\operatorname{diag}(1,0)$ and the other is projection onto $(\cos\phi,\sin\phi)$. Partition $[0,\pi/2]$ into $N$ bins and use midpoint angles. Send every plane isometrically onto the qubit of its bin, adding its diagonal block there; trace each common scalar sector to its flag. The projected isometries form Kraus operators with adjoint-products summing to $I$. Multiplicities affect the number of Kraus operators, not output dimension. This is one environmental map for both retained rows and both labels.

The first output test pulls back exactly to its sign. The other pulls back to a projection $Q'$ at angle error at most $\pi/(4N)$ from $P'=\Pi_k$. On the entire direct sum,

$$
P'(I-Q')P'\le s^2P',\qquad
(I-P')Q'(I-P')\le s^2(I-P').
$$

Since $P'$ is spectral for $H_k$, these imply $0\le\operatorname{Tr}((P'-Q')H_k)\le s^2\|H_k\|_1$, including cross-plane matrix entries and kernels. The identity $\|H\|_1=2\max_{0\le F\le I}\operatorname{Tr}(FH)-\operatorname{Tr}H$ bounds the conditional norm deficit by $2s^2\|H_k\|_1$. Its physical weight is $\theta/2$, giving the claimed constant. Contraction, actual-return transport and DPI finish the proof. $\square$

**Theorem 1219.2 (uniform entropy-charged compressor).** For every finite input of Definition 1214.1 and every $N\ge1$, one head-preserving environmental CPTP channel satisfies

$$
\dim E'_t\le4+2N,\qquad \Delta_C\le\Delta,\qquad
0\le e-e_C\le(s+2s^2)\sqrt\Delta.
$$

For every $\eta>0$ choose $N=N(\eta)$ with

$$
s+2s^2<\delta_\eta:=\sqrt{6+\eta}-\sqrt{6+\eta/2}.
$$

Every supplied strict input $e^2>(6+\eta)\Delta$, $0<\Delta<\infty$, then has an actual output with

$$
0<\Delta_C\le\Delta,\qquad e_C^2>(6+\eta/2)\Delta_C,
\qquad \dim E'\le\dim E_h+4+2N,
$$

and the original $P,Q$. The added tail cap depends only on $\eta$, uniformly in loss, $\theta$, finite tail dimension, and all marginal and conditional spectral scales. No lower spectral floor is required. It is a strict-threshold guarantee, not a guarantee of the original numerical score.

Proof. Write $\lambda_0=1-\alpha$, $0<\alpha<1$. Keep the positive sign of $H_1$ exactly in both candidate channels. The angle channel of Lemma 1219.1, rounding $H_0$, loses at most

$$
\theta s^2\|H_0\|_1\le\theta s^2(\alpha+\sqrt{2d_0}),
$$

by the triangle inequality and natural-log quantum Pinsker. The second candidate measures only the positive sign of $H_1$ into two flags. For $H_0$ its output norm is at least $\operatorname{Tr}H_0=\alpha$, so its residual loss is at most $\theta h$, where $h=(\|H_0\|_1-\alpha)/2$.

The actual entropy charge is $d_0\ge2\alpha h$. Indeed, measure the negative spectral event of $H_0$, with probabilities $x=\operatorname{Tr}Eu_0$, $y=\operatorname{Tr}Es_0$, so $h=(1-\alpha)y-x$. Binary DPI and Gibbs, at $t=2\alpha$, give

$$
d_0\ge-tx-\log(1-(1-e^{-t})y)
\ge-tx+(1-e^{-t})y\ge t[(1-\alpha)y-x].
$$

The last inequality uses $e^{-t}\le1-t+t^2/2$. Endpoint probabilities and supported singulars are allowed. If $d_0=0$, choose the second channel, with zero loss. Otherwise, when $\alpha\le\sqrt{d_0}/(\sqrt2s)$ choose the first; its loss is at most $\theta\sqrt{d_0}(s/\sqrt2+\sqrt2s^2)$. For larger $\alpha$ choose the second; its loss is less than $\theta\sqrt{d_0}s/\sqrt2$. This chooses a map from the known experiment before application, never from an unknown row or label. Since $\Delta\ge\theta d_0/2$ and $\theta\le1$, we have $\theta\sqrt{d_0}\le\sqrt{2\Delta}$, proving the bound.

Both maps preserve actual marginals and transport the actual return as in Proposition 1214.2; full-label DPI gives $\Delta_C\le\Delta$. For a strict input the choice of $N$ yields $e_C>\sqrt{(6+\eta/2)\Delta}\ge\sqrt{(6+\eta/2)\Delta_C}$. Zero output gap would imply zero actual residual by supported Petz equality, a contradiction. Alternatively, erasure after compression gives the same $T$-output, hence $\Delta_C\ge\Delta_T>0$.

Finally $s+2s^2\le(\pi/4+\pi^2/8)/N$, so any integer $N>(\pi/4+\pi^2/8)/\delta_\eta$ suffices. As $\eta\downarrow0$, $\delta_\eta\sim\eta/(4\sqrt6)$ and this is $N=O(1/\eta)$. $\square$

If $P=Q$, then $L=I$, $e=\|\rho-\sigma\|_1$, and $\Delta=D(\rho\Vert\sigma)$, so Pinsker excludes above-six strict inputs. The angle construction also gives the separate bound $e-e_C\le2s^2\sqrt\Delta$ in that case. The uniform theorem removes the earlier sufficient condition $\theta\le M\sqrt\Delta$ of the angle-only argument, with $\eta>0$ and fixed finite $M>0$ understood in that earlier score clause.

## 1220. Provenance, portable evidence and remaining formalization targets

The unchanged release proof and replay of #1277 remain at `replay/petz-finite-erasure/exact-tail-proof.txt` and their existing sibling paths; they are antecedents, not duplicated dependencies. The new author text is preserved verbatim at `replay/petz-retained-diagonal/proof.txt`, alongside `audit.txt` (independent APPROVE), `approximate-two-signs.txt` and `approximate-audit.txt` (PASS), and `uniform-tail-compression.txt` and `uniform-audit.txt` (terminal APPROVE WITH SCOPE CLARIFICATIONS; no material correction). The finite-input, unchanged-head, invertibility and threshold qualifications above implement those audit clarifications. The original author replay `replay.py` and `replay-output.txt` are retained in the same packet. Run `python3 -B replay/petz-retained-diagonal/replay.py` with SymPy and python-flint/Arb; its exact identities and outward 256-bit intervals certify the finite fixture, conjugate normalizations and representative Jordan algebras. The universal statements have the analytical proofs above, not a sampling-based justification. The replay writes no files.

The release proof fixes the source comparison at Theory commit `cfe7c178694016d48d41ba83ce53f87604cfae83`. Original antecedents additionally include I §60.3 (retained Gibbs defect), VI §§491–493 and §525 (drift and budgets), XVI §1024.2 (classical-flag compression at a reference floor), and XXII §1183.1 (unrestricted localization). The binary Gibbs formula, quantum DPI, trace-norm duality, multiplicative domain and two-projection Jordan decomposition are standard inputs. These are repo-derived ordinary mathematical results, with no exhaustive external novelty claim or formal/kernel acceptance. The separately retained Pro advice supplied elementary bounds overlapping earlier budgets; it did not supply or audit these reductions and is not a proof dependency.

Formalization targets are the actual-return identities of Proposition 1214.2; the finite supported binary conjugate with faithful endpoint attainment and exact envelope of §1215; the CPTP quotient and invertible two-sign minimum/classical iff of §1216; the all-alphabet separator and certified true scores of §1217; the conditional compensated attachment of §1218; and the singular-safe angle channel, entropy-charge selection and uniform strict-threshold transfer of §1219. These statements retain their hypotheses and quantifiers. The exact compressor may require unbounded sum dimension; the approximate one spends controlled residual and may remove entropy. The replacement changes the pair. Their conclusions are complementary.

The unchanged head still contributes its entire $\dim E_h$ to the cap. General retained-coherent tails need actual benchmark-drift control. No unconditional faithful strict seed, head-independent environmental cap, unrestricted strict-score localization, or unrestricted $C(2)=6$ resolution is asserted.

## 追加锚（本行以下为增补区）

## 1221. Arbitrary tail populations: actual physical data and entropy charges

This follow-up extends the balanced retained-diagonal compressor of §1219 to arbitrary tail populations, then treats quantified genuinely retained-coherent tails of the same supplied input. The signed tests and Jordan-plane channel of §§1204 and 1219 are antecedents. No earlier manuscript bytes or claims are changed.

**Definition 1221.1 (actual finite head and tail).** Use natural logarithms and unhalved trace norms. Let $R=\mathbb C^2$ and let $E=E_h\oplus E_t$ be a common reducing environmental split for finite-dimensional density operators

$$
\rho=A_h\oplus A,\qquad \sigma=B_h\oplus B,
\qquad D(\rho\Vert\sigma)<\infty.
$$

The positive blocks are unnormalized; their source and reference traces need not agree. The head blocks $A_h,B_h$ may have arbitrary internal coherence. There is no head/tail cross-coherence. Assume the actual retained states

$$
P=\operatorname{Tr}_E\rho>0,\quad Q=\operatorname{Tr}_E\sigma>0,
\quad L=Q^{-1/2}PQ^{-1/2}>0
$$

are faithful. Fix an orthonormal eigenbasis of $L$, including when $L$ is degenerate, and let $\mathcal D$ pinch the retained qubit in this basis. Write $A^d=\mathcal D(A)$, $B^d=\mathcal D(B)$ and $A_R=\operatorname{Tr}_{E_t}A$, $B_R=\operatorname{Tr}_{E_t}B$. Superscript $d$ on retained marginals denotes the same pinch. Diagonal always means invariant under this chosen pinch, which is stronger than commuting with a scalar $L$.

Define the actual ordinary return, residual and entropy loss by

$$
Y=\sqrt\sigma(L\otimes I_E)\sqrt\sigma,\qquad
 e=\|\rho-Y\|_1,\qquad
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q).
$$

For subnormalized blocks use $D(X\Vert Z)=\operatorname{Tr}X(\log X-\log Z)$ on their supports; zero source terms are omitted. Finite entropy means source-support containment. Only the faithful retained $Q$ is inverted. For every environmental tail CPTP map $C_t$, extend it by identity on the head, with orthogonal output head and tail and with head/tail off-diagonal operators discarded. Denote this full CPTP map by $C$, its actual output quantities by $e_C,\Delta_C$, and its actual output return by $Y_C=\sqrt{C(\sigma)}(L\otimes I_{E'})\sqrt{C(\sigma)}$, where retained identity factors on $C$ are suppressed. This map preserves $P,Q$ on every input. Let $T$ keep the head and erase the tail to one environmental flag; $\Delta_T$ is its actual global loss.

**Proposition 1221.2 (physical entropy and return masses).** In Definition 1221.1,

$$
\Delta=\Delta_T+D(A\Vert B)-D(A_R\Vert B_R),\qquad \Delta_T\ge0.
$$

If $A=A^d$ and $B=B^d$, write their retained rows as $r_i u_i,w_i v_i$ for $i=0,1$, with normalized positive-weight conditionals (a zero-weight row denotes the zero operator) and retained eigenvalues $\lambda_i$. Put $b_i=\lambda_i w_i$ and $H_i=r_i u_i-b_i v_i$. Then

$$
\begin{aligned}
Y&=\sqrt{B_h}(L\otimes I_h)\sqrt{B_h}
 \ \oplus\ \operatorname{diag}_R(b_0v_0,b_1v_1),\\
e&=\|A_h-\sqrt{B_h}(L\otimes I_h)\sqrt{B_h}\|_1+
 \sum_i\|H_i\|_1,\\
\Delta&=\Delta_T+\sum_{i:r_i>0}r_i D(u_i\Vert v_i),\qquad
0\le r_i,b_i\le1.
\end{aligned}
$$

Every tail channel exactly transports this diagonal-tail return: $Y_C=C(Y)$ and $0\le e-e_C$, while $0\le\Delta_C\le\Delta$. No such return-transport identity is assumed for a coherent reference tail.

Proof. Direct-sum logarithms cancel the unchanged head and retained-entropy terms between the original pair and its actual erased pair. This gives the first identity, and full-label DPI gives $\Delta_T\ge0$. In a diagonal retained row, supported functional calculus gives the displayed root and the entropy contribution $r_i\log(r_i/w_i)+r_iD(u_i\Vert v_i)$. Erasure removes exactly its conditional term, preserving the row-mass logarithm. If $r_i>0$ then finite entropy forces $w_i>0$ and supported finite conditional entropy. Zero source rows contribute no entropy. The row-root identity holds without any commutation of $u_i,v_i$. It remains true after every environmental channel because the output tail is still retained-diagonal. Trace-norm contraction gives residual contraction. Environmental DPI and preservation of $P,Q$ give the loss inequalities. Finally $\operatorname{Tr}Y=\operatorname{Tr}QL=\operatorname{Tr}P=1$, so each positive return block has trace $b_i\le1$; similarly $r_i\le1$. These are actual physical masses, not assumed bounds on $\lambda_i$ or $b_i/r_i$. $\square$

## 1222. Uniform compression without either balance assumption

**Theorem 1222.1 (same-input unbalanced diagonal-tail compressor).** Under Definition 1221.1 with $A=A^d,B=B^d$, for each integer $N\ge1$ put

$$
s_N=\sin\frac{\pi}{4N},\qquad c_N=2s_N+2\sqrt2s_N^2.
$$

There exists one environmental CPTP map, the same on both labels and retained rows, keeping the actual head, such that

$$
\dim E'_t\le4+2N,\qquad 0\le\Delta_C\le\Delta,
\qquad 0\le e-e_C\le c_N\sqrt\Delta.
$$

For every $\eta>0$, choose $N$ with $c_N<\delta_\eta:=\sqrt{6+\eta}-\sqrt{6+\eta/2}$. Every supplied input in this class with $0<\Delta<\infty$ and $e^2>(6+\eta)\Delta$ then has an actual output with

$$
0<\Delta_C\le\Delta,\quad e_C^2>(6+\eta/2)\Delta_C,
\quad \dim E'\le\dim E_h+4+2N,
$$

and exactly the original $P,Q$. The added tail cap is uniform in all row masses, spectra, finite tail dimensions and loss scales; $N=O(1/\eta)$ as $\eta\downarrow0$. It preserves a strict threshold, not necessarily the input's numerical score.

Proof. Keep the positive spectral test of $H_1$ exact. If $H_0$ is semidefinite, measuring this test into two flags preserves both norms: a positive trace-preserving map preserves the norm of a semidefinite Hermitian operator. Otherwise $r=r_0>0,b=b_0>0$; write $k=b/r$, $d=D(u_0\Vert v_0)$, $\alpha=|1-k|$, and $H_0=r(u_0-kv_0)$.

The two-sign angle channel of Lemma 1219.1 applies to any two finite Hermitian operators, without the old physical balance assumption. For completeness, take the Jordan decomposition of their positive spectral projections into at most four scalar sector types and two-dimensional planes. On each plane choose a basis making the exact test $\operatorname{diag}(1,0)$ and the other projection the line at angle $\phi\in[0,\pi/2]$. Partition this interval into $N$ equal bins; send each plane isometrically into its bin's output qubit and each scalar sector to its flag. Summing the resulting projected Kraus maps is trace preserving. The exact output test pulls back to the original exact test; midpoint rounding gives an approximate test $F$ for $\Pi_0=1_{(0,\infty)}(H_0)$ with

$$
\Pi_0(I-F)\Pi_0\le s_N^2\Pi_0,
\qquad (I-\Pi_0)F(I-\Pi_0)\le s_N^2(I-\Pi_0).
$$

The spectral positive/negative blocks of $H_0$ and trace-norm duality bound its unhalved norm loss by $2s_N^2\|H_0\|_1$. This argument includes off-plane entries and kernels. The dimension is at most $4+2N$. Pinsker and the triangle inequality give this first candidate's bound

$$
e-e_C\le2rs_N^2(\alpha+\sqrt{2d}).
$$

The second candidate records only the exact $H_1$ test. Its $H_0$ output norm is at least $|\operatorname{Tr}H_0|$, so its loss is at most $2rh$, where $h=(\|u_0-kv_0\|_1-|1-k|)/2$.

If $k<1$, use the negative spectral event of $u_0-kv_0$. Its probabilities $x,y$ under $u_0,v_0$ obey $h=ky-x$. Binary DPI and the Gibbs variational bound at $-t$, with $t=2(1-k)$, give

$$
d\ge-tx-\log(1-(1-e^{-t})y)
\ge-tx+(1-e^{-t})y\ge t(ky-x)=th,
$$

because $1-e^{-t}\ge t-t^2/2=tk$. If $k>1$, use the positive spectral event, so $h=x-ky$. At $t=\log k$ the same variational argument gives

$$
d\ge tx-\log(1+(e^t-1)y)
\ge tx-(e^t-1)y\ge t(x-ky)=th,
$$

using $k-1\le k\log k$. Thus the second candidate loses at most $2rd/t$ in either case. Select the smaller certified bound for the fixed known pair; the selected channel still acts identically on the unknown label and both rows. The elementary inequality $\min(A,B+C)\le\sqrt{AB}+C$ yields

$$
e-e_C\le2r\left[s_N\sqrt{\alpha d/t}+\sqrt2s_N^2\sqrt d\right].
$$

For $k<1$, $r\alpha/t=r/2\le1/2$. For $k>1$,

$$
r\alpha/t=b\frac{k-1}{k\log k}\le b\le1.
$$

Together with $r\le1$ and $rd\le\Delta$ from Proposition 1221.2, this proves $e-e_C\le c_N\sqrt\Delta$. At $k=1$, the angle bound alone gives the result. Zero rows and all semidefinite residuals were already covered. Supported singular conditionals are permitted in all binary tests.

The actual marginal and loss statements follow from Proposition 1221.2. For a strict input, $e_C>\sqrt{(6+\eta/2)\Delta}\ge\sqrt{(6+\eta/2)\Delta_C}$. A zero output gap would force zero actual ordinary residual by supported equality in DPI, a contradiction. Since $c_N\le(\pi/2+\sqrt2\pi^2/8)/N$ and $\delta_\eta\sim\eta/(4\sqrt6)$, the asserted asymptotic cap follows. $\square$

The proof also establishes a row-comparison fact used below: for any two retained-diagonal positive tail blocks at a fixed positive $L$, with $r_i,b_i\le1$ and $S=\sum_i r_iD(u_i\Vert v_i)$ finite, the same map loses at most $c_N\sqrt S$ in the virtual residual $\sum_i\|r_i u_i-b_i v_i\|_1$. This fact needs no claim that the virtual pair has global likelihood $L$.

## 1223. Weighted root affinity and an actual coherent-tail bound

**Lemma 1223.1 (retained-weighted root contraction).** Let $B\ge0$ be finite, $B^d=\mathcal D(B)$, and $M=\sqrt L\otimes I$. For every environmental CPTP map $C_t$, put $B_C=(\operatorname{id}_R\otimes C_t)(B)$ and $B_C^d=(\operatorname{id}_R\otimes C_t)(B^d)=\mathcal D(B_C)$. Then, with the corresponding retained multiplier on the output,

$$
\|(\sqrt{B_C}-\sqrt{B_C^d})M\|_2
\le\|(\sqrt B-\sqrt{B^d})M\|_2.
$$

Proof. For a commuting comparison $Z=B^d$, expansion gives

$$
\|(\sqrt B-\sqrt Z)M\|_2^2
=\operatorname{Tr}L(B+Z)-2F_M(B,Z),\qquad
F_M(X,Z)=\operatorname{Tr}(M\sqrt X M\sqrt Z).
$$

The cross-term identity uses $[Z,L]=0$. The affinity is real nonnegative because it pairs two positive operators in trace. Lieb's joint concavity of $\operatorname{Tr}(K^*X^p KZ^{1-p})$, at $p=1/2$ and fixed $K=M$, applies, extending to semidefinite inputs by continuity. An environmental Stinespring isometry intertwines the input and output retained multipliers; root functional calculus on its range therefore preserves this affinity. On the dilation, average over a finite depolarizing unitary family on the discarded factor $G$. Every such unitary commutes with the retained multiplier. Concavity gives

$$
F_{M_F}(\operatorname{Tr}_G X,\operatorname{Tr}_G Z)
=F_{M_{FG}}((\operatorname{Tr}_G X)\otimes I_G/\dim G,
 (\operatorname{Tr}_G Z)\otimes I_G/\dim G)
\ge F_{M_{FG}}(X,Z).
$$

The equality follows by tracing the product of the normalized-identity square roots. Environmental trace preservation leaves $\operatorname{Tr}LB$ and $\operatorname{Tr}LZ$ unchanged. The output comparison still commutes with $L$. Substituting into the root-distance expansion proves the result. This is the retained-weight extension of the unweighted affinity argument of XII Lemma 927.2, not a general assertion for arbitrary channels and multipliers. $\square$

**Theorem 1223.2 (quantified actual coherent-tail compression).** Under Definition 1221.1, allow arbitrary coherent positive $A,B$ and put

$$
\begin{aligned}
g&=D(A_R\Vert B_R)-D(A_R^d\Vert B_R^d)\ge0,\\
u&=\|A-A^d\|_1,\qquad
v=\|(\sqrt B-\sqrt{B^d})(\sqrt L\otimes I)\|_2,\\
b&=\operatorname{Tr}(B(L\otimes I))\le1.
\end{aligned}
$$

For each $N\ge1$, one actual environmental CPTP map keeps the head and the actual $P,Q$, has $\dim E'_t\le4+2N$, and obeys

$$
0\le\Delta_C\le\Delta,\qquad
e-e_C\le c_N\sqrt{\Delta+g}+2u+4\sqrt b\,v.
$$

The output residual uses the genuinely recomputed ordinary return of the original coherent reference after the channel. Residual contraction is not asserted. If $A_R,B_R$ are diagonal under the chosen pinch, then $g=0$. No reference spectral floor is required.

Proof. The actual erasure identity of Proposition 1221.2 and pinching DPI give

$$
\begin{aligned}
S&:=D(A^d\Vert B^d)-D(A_R^d\Vert B_R^d)
=\sum_{i:r_i>0}r_iD(u_i\Vert v_i)\ge0,\\
S&\le D(A\Vert B)-D(A_R\Vert B_R)+g
=\Delta-\Delta_T+g\le\Delta+g.
\end{aligned}
$$

The same pinch DPI on retained marginals gives $g\ge0$. All subnormalized DPI statements follow by adding the usual linear trace corrections, which cancel between the two sides. For the virtual diagonal tail pair $A^d,B^d$ at the true fixed $L$, its row masses satisfy

$$
\sum_i r_i=\operatorname{Tr}A\le1,\qquad
\sum_i b_i=\operatorname{Tr}LB^d=\operatorname{Tr}LB=b
\le\operatorname{Tr}LQ=1.
$$

The row-comparison conclusion following Theorem 1222.1 therefore supplies a single tail channel with virtual residual loss at most $c_N\sqrt S$. No retained pinch is physically implemented. Nor is $L$ recomputed from a virtual global pair: this comparison merely selects an environmental channel, which is applied to the actual original pair.

Set $Y(B)=\sqrt B(L\otimes I)\sqrt B$ on the tail and $X=\sqrt B M$, $X_d=\sqrt{B^d}M$. Both $X,X_d$ have Hilbert--Schmidt norm $\sqrt b$. Factoring the difference of their products and applying Schatten Holder gives

$$
\|Y(B)-Y(B^d)\|_1
=\|XX^*-X_dX_d^*\|_1\le2\sqrt b\,v.
$$

Lemma 1223.1 proves the identical bound after the selected channel. Source trace-norm contraction gives $\|A_C-A_C^d\|_1\le u$. Consequently the actual and virtual tail residual norms differ by at most $u+2\sqrt b\,v$ at each of the input and output. Their head source and head benchmark are identical and unchanged, so the head terms cancel in the loss comparison. Adding the two endpoint bounds to the virtual loss proves the displayed actual residual bound. Full-label DPI gives the actual loss inequality independently of this comparison. Finite support containment survives erasure, pinching and channels; no inverse reference eigenvalue enters. If $b=0$, faithfulness of $L$ forces $B=0$ and finite entropy forces $A=0$, so the tail terms vanish. $\square$

**Corollary 1223.3 (conditional same-input strict-score transfer).** Fix $\eta>0$ and $0<a<\delta_\eta$. If an actual input of Theorem 1223.2 satisfies $0<\Delta<\infty$, $e^2>(6+\eta)\Delta$, and

$$
c_N\sqrt{\Delta+g}+2u+4\sqrt b\,v\le a\sqrt\Delta,
$$

then its actual output obeys $0<\Delta_C\le\Delta$ and $e_C^2>(6+\eta/2)\Delta_C$, with total environmental dimension at most $\dim E_h+4+2N$ and original $P,Q$.

Proof. The theorem gives $e_C\ge e-a\sqrt\Delta>(\sqrt{6+\eta}-a)\sqrt\Delta>\sqrt{(6+\eta/2)\Delta}$. Supported equality in DPI rules out $\Delta_C=0$, because it would force the actual $e_C=0$. Now use $\Delta_C\le\Delta$. $\square$

## 1224. Source coherence paid by genuine entropy at diagonal reference

**Corollary 1224.1 (source-coherence payment).** In Definition 1221.1 suppose $B=B^d$ and $A_R=A_R^d$, allowing arbitrary retained coherence in the joint source tail $A$. Put $\theta=\operatorname{Tr}A$ and

$$
d_{\rm diag}=D(A^d\Vert B)-D(A_R\Vert B_R),\qquad
 d_{\rm coh}=D(A\Vert A^d).
$$

Then $d_{\rm diag},d_{\rm coh}\ge0$ and

$$
\Delta=\Delta_T+d_{\rm diag}+d_{\rm coh}.
$$

For every $N\ge1$, one actual head-preserving environmental CPTP map, preserving $P,Q$ and with $\dim E'_t\le4+2N$, satisfies

$$
\begin{aligned}
0&\le\Delta_C\le\Delta,\\
e-e_C&\le c_N\sqrt{d_{\rm diag}}+2\sqrt{2\theta d_{\rm coh}}
\le\sqrt{c_N^2+8\theta}\sqrt\Delta.
\end{aligned}
$$

For fixed $\eta>0$ and any $0\le\theta_0\le1$ with $8\theta_0<\delta_\eta^2$, choose $N=N(\eta,\theta_0)$ with $c_N^2+8\theta_0<\delta_\eta^2$. Every supplied actual strict input in this class with $\theta\le\theta_0$, $0<\Delta<\infty$ and $e^2>(6+\eta)\Delta$ then transfers to $0<\Delta_C\le\Delta$ and score $e_C^2/\Delta_C>6+\eta/2$ in total environmental dimension at most $\dim E_h+4+2N$. No scaling of $\theta$ with $\Delta$ and no separate upper bound on the amount of source coherence are assumed.

Proof. Pinching gives $A\le2A^d$ and thus $\operatorname{supp}A\subseteq\operatorname{supp}A^d$. Because $B$ is diagonal, its support is invariant under the pinch and finite $D(A\Vert B)$ also implies $\operatorname{supp}A^d\subseteq\operatorname{supp}B$. The supported logarithms of $B,A^d$ belong to the diagonal algebra. Their trace pairings against $A$ equal those against $A^d$. Subtracting yields the exact identity

$$
D(A\Vert B)=D(A\Vert A^d)+D(A^d\Vert B).
$$

There are no hidden tail-mass logarithms in this identity. Since $A_R,B_R$ are diagonal, $d_{\rm diag}$ is exactly the nonnegative sum of row conditional entropies multiplied by their actual source masses. The source and its pinch have equal trace, so $d_{\rm coh}\ge0$. Actual erasure and the identity above give the claimed global decomposition.

Use the row-comparison channel with budget $S=d_{\rm diag}$ at the original fixed $L$. Since $B=B^d$ and its environmental image stays diagonal, the actual and virtual benchmarks agree at both ends: there is no reference-root defect. The two source-norm comparisons cost at most $2\|A-A^d\|_1$. For $\theta>0$, apply natural-log Pinsker to $A/\theta,A^d/\theta$ to obtain

$$
\|A-A^d\|_1^2\le2\theta D(A\Vert A^d)=2\theta d_{\rm coh}.
$$

For $\theta=0$, $A=0$; $B$ need not vanish. The tail residual is $-Y(B)$, whose norm equals its trace and is preserved by exact diagonal benchmark transport. Thus the zero-source-mass case also has zero residual loss. Cauchy--Schwarz on $d_{\rm diag},d_{\rm coh}$, followed by $\Delta_T\ge0$, proves the second bound. The strict threshold has positive room for $c_N\to0$. Its stated choice of $N$ gives $e_C>\sqrt{(6+\eta/2)\Delta}$; actual supported equality in DPI and $\Delta_C\le\Delta$ give the positive-gap strict-score conclusion as before. $\square$

## 1225. Attribution and the precise remaining coherent and head problem

These are ordinary analytical results, not Lean/kernel or frozen acceptance. The original research texts are preserved verbatim in `replay/petz-coherent-tails/`: `unbalanced-tail-compression.txt`, `coherent-tail-stability.txt`, and `coherent-source-budget.txt`. The first two proofs were authored in the ongoing Petz research line and independently audited in `unbalanced-audit.txt` (terminal APPROVE) and `coherent-audit.txt` (terminal APPROVE); those original audit texts are retained with them. The follow-up publication author independently checked the short source-coherence corollary and the displayed derivations, recording `source-budget-review.txt`; the explicit fixed-pinch and zero-source-mass explanations above make its supported edge cases precise. Publication exposition does not replace the original researcher texts or reattribute their proofs. No unrelated experiment or proof is included.

The source comparison of the author/auditor work is fixed at Theory `cfe7c178694016d48d41ba83ce53f87604cfae83`. The immediate antecedents are the retained-diagonal balanced compressor and signed tests of §§1219 and 1204, actual marginal preservation and supported Petz equality in VI §486, correlated unequal-mass erasure cancellation and the return-transport boundary in VI §525, and the Lieb/Stinespring/twirling root-affinity argument of XII Lemma 927.2. Lieb joint concavity, Pinsker, DPI, binary Gibbs bounds, trace-norm duality and the Jordan two-projection decomposition are standard inputs. This is a scoped repo-derived extension, with no exhaustive external novelty claim. The unbalanced physical return mass $b_i$, rather than an artificial likelihood coefficient, is essential to its entropy charge. The balanced theorem retains its better coefficient.

The strict conclusions are implications for a supplied physical above-six input. They neither construct such a seed nor prove coefficient six universally. For the arbitrary retained-coherent case, the exact remaining issue is whether every actual strict input admits a common reducing environmental split with head dimension bounded solely by the desired strict margin, and either loss-scale bounds on $u,v,g$ satisfying Corollary 1223.3 at uniformly controlled $N$, or a different actual-benchmark construction with the same effect. Increasing $N$ reduces $c_N$ but does not reduce $u$ or $v$. The head remains the actual original head with all its dimension charged; an arbitrary head has not been compressed. A small commutator alone supplies none of these missing estimates. The special small-source-tail-mass corollary pays source coherence but does not resolve an arbitrary coherent reference or head. The unrestricted bounded-localization question of XXII Open hypothesis 1183.1 remains open.

## 追加锚（本行以下为增补区）

## 1226. Coherent equatorial controlled species at the actual likelihood

This appendix extends §§1221–1225 in a specific retained-coherent class. All spaces are finite, logarithms natural, norms unhalved and inverse powers supported. For the actual normalized pair set

$$
P=\operatorname{Tr}_E\rho,\quad Q=\operatorname{Tr}_E\sigma>0,\quad L=Q^{-1/2}PQ^{-1/2},\quad Y=\sqrt\sigma(L\otimes I)\sqrt\sigma,\quad e=\|\rho-Y\|_1,\quad \Delta=D(\rho\Vert\sigma)-D(P\Vert Q)<\infty.
$$

The retained space is a qubit. In an eigenbasis of this actual $L$, either $L=I$, or $L=\operatorname{diag}(1-\alpha,1+\beta)$ with $0<\alpha\le1$, $\beta>0$: faithfulness of $Q$ and $\operatorname{Tr}QL=1$ force any nonconstant spectrum to straddle one. Put $c=\alpha-\beta$, $g=\alpha+\beta$, $z=g/2$, $k=\alpha\beta$, $m=1-c/2$, $C=|c|/2$. For $L=I$ put $\alpha=\beta=c=g=z=k=C=0$, $m=1$. A singular $P$ is allowed.

Write $A(w)=\frac12\left(\begin{smallmatrix}1&w\\\overline w&1\end{smallmatrix}\right)$. The physical hypothesis is a common reducing environmental split $E=E_h\oplus\bigoplus_j E_j$, $r=\dim E_h$, with

$$
\begin{aligned}
\rho&=A_h\oplus\bigoplus_j\theta_j U_j,&\sigma&=B_h\oplus\bigoplus_j\theta_j S_j,\\
U_j&=W_j(A(a_j)\otimes\tau_j)W_j^*,&S_j&=W_j(A(b_j)\otimes\tau_j)W_j^*,\qquad W_j=\operatorname{diag}(I,V_j).
\end{aligned}
$$

Here $\theta_j>0$, $\Theta=\sum_j\theta_j\le1$, $|a_j|,|b_j|\le1$, $\tau_j$ is any environmental density, $V_j$ any environmental unitary, and $D(A(a_j)\Vert A(b_j))<\infty$. The arbitrary supported head pair has equal trace $1-\Theta$ and finite relative entropy; a zero head may be omitted. No commutation of $\tau_j,V_j$, reference spectral floor, or species-count bound is assumed. This representation must hold in the true $L$ basis computed from the entire pair, not from a tail or virtual pair. Assume exactly equal aggregate retained tail matrices:

$$
\operatorname{Tr}_{E_t}\bigoplus_j\theta_j U_j=\operatorname{Tr}_{E_t}\bigoplus_j\theta_j S_j=R_t,
\qquad \sum_j\theta_j(a_j-b_j)\operatorname{Tr}(\tau_j V_j^*)=0.
$$

The diagonal of $R_t$ is $\Theta/2$; it can have retained coherence. The source and reference species can be noncommuting. Diagonalizing $L$ or conjugating a retained qubit below is only analysis, never an allowed retained encoding operation.

**proposition 1226.1 (true entropy budget and physical spectral flags).** Erase the entire tail to one environmental flag, leaving the head and the common tail matrix $R_t$. If its actual marginal loss is $\Delta_0$, then

$$
\Delta=\Delta_0+\sum_j\theta_jD(A(a_j)\Vert A(b_j)),\qquad
\sum_j\theta_j|a_j-b_j|^2\le2(\Delta-\Delta_0)\le2\Delta.
$$

For $V_j=\sum_l\xi_{jl}\Pi_{jl}$, environmental spectral measurement with output flags $(j,l)$ gives tail weights $p_{jl}=\theta_j\operatorname{Tr}(\tau_j\Pi_{jl})$ and equatorial coordinates $a_{jl}=a_j\overline{\xi}_{jl}$, $b_{jl}=b_j\overline{\xi}_{jl}$. Zero-weight flags are omitted. This actual CPTP map preserves $P,Q,e,\Delta$ exactly.

Proof. Product/unitary and direct-sum entropy identities cancel the matching species weights before erasure; the erased tail contributes $D(R_t\Vert R_t)=0$. Full-output DPI gives $\Delta_0\ge0$. There is no head-only DPI at the global marginals and no missing mass logarithm. Natural-log Pinsker and $\|A(a)-A(b)\|_1=|a-b|$ give the second statement. Measurement traces the actual off-diagonal block $\tau_jV_j^*$; no reduction of $\tau_j$ by $\Pi_{jl}$ is needed. Since $W_j$ commutes with $L\otimes I$, the original species residual is the unitary image of $(A(a_j)-\sqrt{A(b_j)}L\sqrt{A(b_j)})\otimes\tau_j$. Every measured flag has its same normalized norm by diagonal retained phase conjugation commuting with $L$. Weighted direct-sum norms thus preserve $e$. The same product and phase-conjugation identities preserve joint relative entropy; environmental trace preservation preserves the true marginals. This is the commuting-$L$ specialization of XVIII §1076.1's exact spectral measurement. $\square$

## 1227. Signed concavity of the genuine equatorial return

**lemma 1227.1 (signed grouping at fixed difference).** For $|a|,|b|\le1$, $d=a-b$, define the actual fixed-$L$ residual

$$
v(a,b)=\|A(a)-\sqrt{A(b)}L\sqrt{A(b)}\|_1
=\max\{C,\sqrt{f_d(b)}\},\qquad
f_d(b)=z^2+|d|^2+c\operatorname{Re}(d\overline b)-k|b|^2.
$$

For any fixed complex $d$, $b\mapsto\sqrt{f_d(b)}$ is concave on the closed unit disk and is 1-Lipschitz in $d$. Consequently for probabilities $q_i$, means $\bar a,\bar b,\bar d$, a group entirely on the vector branch satisfies

$$
\sum_iq_i v(a_i,b_i)-v(\bar a,\bar b)\le\sum_iq_i|d_i-\bar d|.
$$

A group entirely on the constant branch $v=C$ has signed loss at most zero. Assign ties to that branch.

Proof. With $L=mI-zZ$, root calculus gives the transverse return coordinate $mb$ and its $Z$ coefficient $-z\sqrt{1-|b|^2}$. The scalar residual alternative is $|1-m|=C$. Expanding its vector length gives the formula since $c^2/4-z^2=-k$. Equivalently

$$
f_d(b)=|d+(c/2)b|^2+z^2(1-|b|^2)\ge0.
$$

The quadratic is concave in the two real coordinates of $b$, because $k\ge0$, and square root preserves concavity of a nonnegative concave function. Its displayed Euclidean-vector representation proves the Lipschitz statement, even when $b+d$ would not be a density. Replace each $d_i$ by $\bar d$ in the vector branch, pay $|d_i-\bar d|$, and apply Jensen. The output norm dominates its vector length. On the constant branch its norm is always at least $C$. All root identities extend to pure references by continuity. The favorable reference variation is signed; an absolute reference-root perturbation would lose this inference. $\square$

## 1228. A uniform physical tail cap, and its adaptive improvement

**theorem 1228.1 (coherent equatorial species compressor).** Every pair of §1226 with $0<\Delta<\infty$ and every $a>0$ admit one head-preserving environmental CPTP map $T$ with

$$
P_T=P,\quad Q_T=Q,\quad 0\le\Delta_T\le\Delta,\quad e-e_T\le a\sqrt\Delta,\quad \dim E'_t\le 2+(\lceil32\sqrt2/a^2\rceil+1)^2.
$$

Here $e_T$ is computed from $Y_T=\sqrt{\sigma_T}(L\otimes I)\sqrt{\sigma_T}$, not from $T(Y)$. The total dimension is $r+\dim E'_t$.

Proof. After Proposition 1226.1, $\sum_i p_i|d_i|^2\le2\Delta$, $\sum_i p_i=\Theta\le1$. Put constant-branch flags into one sector. On the vector branch put $|d_i|>R\sqrt\Delta$, $R=8/a$, into one outlier sector. Partition the remaining difference square into half-open cells of side $a\sqrt\Delta/(2\sqrt2)$ with closed outer endpoints. There are at most $(\lceil32\sqrt2/a^2\rceil+1)^2$ cells. Each costs at most its diameter times its probability, hence in total $(a/2)\sqrt\Delta$. The outlier cost is at most

$$
\sum_Gp_i|d_i-\bar d_G|\le2\sum_Gp_i|d_i|
\le\frac{2}{R\sqrt\Delta}\sum_Gp_i|d_i|^2\le\frac4R\sqrt\Delta.
$$

Lemma 1227.1 gives zero cost for the constant sector. For any group the physical output is $p_GA(\bar a_G),p_GA(\bar b_G)$, whose actual return is $p_G\sqrt{A(\bar b_G)}L\sqrt{A(\bar b_G)}$. The lemma therefore applies to the recomputed output. Explicit Kraus operators are $|f(j,l)\rangle\langle u|$ for orthonormal $u$ in each original spectral subspace $\Pi_{jl}$, together with the head inclusion composed with its projection. Their adjoint products sum to $I_E$. This defines one map on all environmental operators, including coherences, and acts identically on both unknown labels. Its actual head residual cancels; trace preservation fixes $P,Q$ and full DPI gives the loss bounds. $\square$

**corollary 1228.2 (adaptive annuli: quadratic added cap).** For $0<a\le1$ the same conclusion holds with

$$
\begin{aligned}
J&=\lceil\log_2(8/a)\rceil,\\
K_{\rm ad}(a)&=2+(\lceil12\sqrt2/a\rceil+2)^2
 +\sum_{j=0}^{J-1}(\lceil24\sqrt2/(a2^j)\rceil+2)^2
=O(a^{-2}).
\end{aligned}
$$

Proof. Normalize $x_i=d_i/\sqrt\Delta$ so $\sum p_i|x_i|^2\le2$. Keep one constant sector and one vector-branch outlier sector $|x_i|\ge2^J$. Its signed cost is at most $2\sum_{\rm out}p_i|x_i|\le4/2^J\le a/2$. For $|x_i|<1$ use cells of side $a/(6\sqrt2)$, costing at most $a/6$. For annulus $2^j\le|x_i|<2^{j+1}$ use a separate grid of side $a2^{2j}/(6\sqrt2)$. Its cell means remain in the cell closure even when outside the annulus. The annular costs sum to at most $(a/6)\sum p_i|x_i|^2\le a/3$. Thus total cost is at most $a$, multiplied back by $\sqrt\Delta$. An interval of length $h$ meets at most $\lceil h/s\rceil+2$ cells of a grid of side $s$. The inner bounding square has side 2 and annulus $j$ fits in a square of side $2^{j+2}$, giving the stated count. Since $(x+3)^2\le2x^2+18$ and $\sum_{j\ge0}2^{-2j}=4/3$, the count is at most $3648/a^2+20+18J=O(a^{-2})$. Each group is a deterministic partition of the physical spectral flags; use exactly the preceding Kraus construction and actual-output calculation. $\square$

**corollary 1228.3 (same-input strict score).** Put $\delta_\eta=\sqrt{6+\eta}-\sqrt{6+\eta/2}$ for $\eta>0$. For any supplied pair of §1226 with $0<\Delta<\infty$ and $e^2>(6+\eta)\Delta$, choose $a=\min\{1,\delta_\eta/2\}<\delta_\eta$. The adaptive compressor gives

$$
0<\Delta_T\le\Delta,\qquad e_T^2>(6+\eta/2)\Delta_T,\qquad \dim E'\le r+K_{\rm ad}(a).
$$

Proof. $e_T\ge e-a\sqrt\Delta>(\sqrt{6+\eta}-a)\sqrt\Delta>\sqrt{(6+\eta/2)\Delta}$. If $\Delta_T=0$, supported equality in actual marginal DPI (VI §486) would force $e_T=0$, a contradiction. Use $\Delta_T\le\Delta$. Since $\delta_\eta\sim\eta/(4\sqrt6)$, the added cap is $O(\eta^{-2})$ as $\eta\downarrow0$. $\square$

## 1229. One controlled species: a faster phase-bin estimate

**theorem 1229.1 (single-species cap).** If §1226 has a single species of weight $\theta$, one physical environmental arc measurement, for every integer $M\ge2$, keeps the actual head and marginals and satisfies

$$
\dim E'_t\le M,\qquad 0\le\Delta_T\le\Delta,\qquad
 e-e_T\le\theta\sin^2(\pi/M)|a-b|\le\sqrt{2\theta}\sin^2(\pi/M)\sqrt\Delta.
$$

Thus $\sqrt2\sin^2(\pi/M)<\delta_\eta$ gives Corollary 1228.3's strict transfer with total dimension $r+M$, and $M=O(\eta^{-1/2})$. This is a proved cap order, not a dimension lower bound or an optimality assertion among all encoders.

Proof. Divide the unit circle into $M$ arcs of width $2\pi/M$ and measure the sums of the actual spectral projections of $V$ in each arc. Its weighted phase mean has modulus $s\ge\cos(\pi/M)$, and each nonempty output has shapes $A(sa),A(sb)$ up to a diagonal retained phase used only in calculation. Let $d=|a-b|$ and $q=d^2+c\operatorname{Re}((a-b)\overline b)-k|b|^2$. Lemma 1227.1 gives $v(a,b)=\max(C,\sqrt{z^2+q})$ and $v(sa,sb)=\max(C,\sqrt{z^2+s^2q})$. If $q\le0$ the signed loss is nonpositive. If $q>0$, both vector branches dominate $C$ since $z\ge C$; moreover $q\le d^2+2zd$. Hence

$$
\begin{aligned}
v(a,b)-v(sa,sb)
&=\frac{(1-s^2)q}{\sqrt{z^2+q}+\sqrt{z^2+s^2q}}\\
&\le(1-s^2)(\sqrt{z^2+q}-z)\le(1-s^2)d.
\end{aligned}
$$

The bound includes $z=0$ without division by likelihood or reference eigenvalues. Sum the arc weights, use $1-s^2\le\sin^2(\pi/M)$, and apply $\theta d^2\le2\Delta$ from Proposition 1226.1. The map is environmental on all operators; DPI concerns its true output. No likelihood separation or one-flag fixed-head surplus hypothesis such as §1206.1 is needed. $\square$

## 1230. Provenance, reproducible evidence and exact remaining scope

The species representation, signed-concavity inference, square-grid compressor and single-species phase-bin proof originate in the 12 December 2026 Codex author text `replay/petz-equatorial-species/proof.txt`, read against Theory `27670b791901b9399bd7304529419775ffc4e8d9`. That text is preserved verbatim, rather than reattributed to this publication exposition. Root's separate `adaptive-grid.txt` supplies the annular improvement; the publication preparer independently verified its cell counts, signed grouping, entropy payment, Kraus implementation and strict-score argument in Corollaries 1228.2–1228.3. The independent author-proof audit returned terminal APPROVE against proof SHA-256 `48335737e4d0781d10b55d112b4995bb0a829c2b1f92a8d598bea2c198fb3c7f` and corrected replay SHA-256 `27c6f4a43b3b1d04ea2e67cfdd8ec8d59622df0025e79c684cf9bfcdcbeff492`; it also independently inspected the adaptive corollary. Those exact evidence files are retained alongside it.

The antecedents are VI §§486, 521 and 525 for actual returns, signed accounting and erased-tail entropy; IV §288 for classical common-chart grouping; XVI §1022 for diagonal reference flags; XVIII §1076.1 for physical controlled-spectrum measurement; XIX §§1089–1094 for the distinction between entropy retention and actual scores; and §§1200–1206 and 1216–1225 for one-flag, retained-diagonal, root-stability and source-coherence results. In particular §1223's additive charges need not decrease with its cap; the present signed reference concavity avoids those charges within the explicit equatorial class. Standard inputs are spectral calculus, concavity, Pinsker and marginal DPI. This is a scoped repo-derived result with no exhaustive external novelty claim.

The compact evidence packet contains the author proof, its independent terminal audit, `adaptive-grid.txt`, and the author's corrected `replay.py` and `replay-output.json`. From that directory run `python3.12 -B replay.py`; it requires SymPy and mpmath. Exact symbolic/rational checks cover the root identity, noncommutation, genuine original marginals and likelihood, Kraus completeness and returns; 2,369 finite diagnostics at 90 decimal digits check entropy and signed inequalities; the corrected replay passed all 31 exact checks and these diagnostics both in the independent audit and in the publication preparer's terminal rerun, whose JSON matched the saved author output. The portable output and audit distinguish exact identities from numerical diagnostics. Finite replay does not certify universal quantifiers, construct an above-six seed, or constitute Lean/kernel or frozen acceptance; the analytic proofs above supply the universal arguments.

The actual unrepresented head is retained with its full dimension $r$ charged. A supplied large part can be included in the compressible tail only if it satisfies the representation and equal aggregate tail marginals in §1226; no such decomposition is proved for an arbitrary head. There is no claim of a head cap depending solely on the strict margin, unrestricted coefficient six, an above-six physical seed, or unrestricted XXII Open hypothesis 1183.1. Nor does this score bound identify $T(Y)$ with $Y_T$ or give bidirectional product-experiment simulation at bounded $N\Delta$. All strict-score statements are conditional on a supplied actual strict input. No all-encoder dimension obstruction follows from failure of the class hypotheses.

## 追加锚（本行以下为增补区）

## 1231. Actual coherent phase heads and Bures recomputation

This batch appends to §§1226–1230 without changing their hypotheses or conclusions. The source comparison is Theory `c5a957637755ccb5119337671879ac03efc33e2c`. The new core is a dimension-free comparison of genuinely recomputed returns after every environmental encoder, and its critical-scaling triangular-array limit for irreducible heads with fixed nonzero phase coherence. Scores use the unhalved trace norm; testing uses $d(X,Z)=\|X-Z\|_1/2$. All logarithms are natural and inverses supported.

Let $A,B$ be qubit densities, $B>0$, and let $V|l\rangle=z_l|l\rangle$ be an environmental unitary. For any environmental density $\tau$ with $w_l=\tau_{ll}>0$, put

$$
\begin{gathered}
W=\operatorname{diag}(I,V),\quad U_l=\operatorname{diag}(1,z_l),\quad
\rho=W(A\otimes\tau)W^*,\quad\sigma=W(B\otimes\tau)W^*,\\
\tau_0=\operatorname{diag}(w_l),\quad
\rho_0=\bigoplus_l w_lU_lAU_l^*,\quad\sigma_0=\bigoplus_l w_lU_lBU_l^*,\\
P=\sum_lw_lU_lAU_l^*,\quad Q=\sum_lw_lU_lBU_l^*>0,\quad
L=Q^{-1/2}PQ^{-1/2},\quad\ell=\|L\|_{\rm op},\\
Y=\sqrt\sigma(L\otimes I)\sqrt\sigma,\quad
Y_0=\bigoplus_lw_lU_l\sqrt B U_l^*LU_l\sqrt B U_l^*,\quad
q=\|[V,\sqrt\tau]\|_2^2.
\end{gathered}
$$

These are actual normalized states and ordinary returns with the same actual retained $P,Q$. Both losses equal $\Delta=D(A\Vert B)-D(P\Vert Q)$. Environmental phase dephasing $M$ sends $(\rho,\sigma)$ to $(\rho_0,\sigma_0)$, but generally $M(Y)\ne Y_0$.

**lemma 1231.1 (uniform actual-return continuity).** For normalized states write $f(X,Z)=\|\sqrt X\sqrt Z\|_1$ and $h(X,Z)^2=2(1-f(X,Z))$. If normalized references $\Sigma_1,\Sigma_2$ have the same retained $Q$, and $Z_i=\sqrt{\Sigma_i}(L\otimes I)\sqrt{\Sigma_i}$ for the fixed actual retained source $P$, then

$$
h(Z_1,Z_2)\le\sqrt{2\ell}\,h(\Sigma_1,\Sigma_2).
$$

Proof. Schatten Hölder with exponents $4,2,4$ gives $f(X,Z)\le\sqrt{\operatorname{Tr}\sqrt X\sqrt Z}$, hence $\|\sqrt X-\sqrt Z\|_2^2\le2h(X,Z)^2$. For normalized amplitudes $T_iT_i^*=X_i$, $h(X_1,X_2)\le\|T_1-T_2\|_2$, by the trace-norm fidelity formula and its real-trace lower bound. Apply this to $T_i=\sqrt{\Sigma_i}(\sqrt L\otimes I)$; they are normalized because $\operatorname{Tr}QL=1$. This proof allows singular output supports and has no output spectral-floor or dimension factor. Also fidelity tensorization and $d^2\le1-f^2$ give $d(X^{\otimes N},Z^{\otimes N})\le\sqrt N h(X,Z)$. $\square$

## 1232. Two physical simulations, uniform over all subsequent encoders

**theorem 1232.1 (coherent-to-diagonal comparison with actual recomputation).** Write $S=\sqrt\tau$, $a_1=A_{11}$, $b_1=B_{11}$ and define one environmental CPTP channel

$$
J(X)=\sum_l\langle l|X|l\rangle\frac{S|l\rangle\langle l|S}{w_l}.
$$

Then

$$
\begin{gathered}
h(\rho,J\rho_0)^2\le a_1q,\quad h(\sigma,J\sigma_0)^2\le b_1q,\quad
h(Y,JY_0)^2\le\ell b_1q,\\
M\rho=\rho_0,\qquad h(MY,Y_0)^2\le\ell b_1q.
\end{gathered}
$$

Identity factors on retained systems are suppressed. The forward and reverse $N$-copy simulations of the binary source–return experiments therefore have maximum per-label errors at most $\sqrt{N\ell b_1q}$ and $\sqrt{Nq\max(a_1,\ell b_1)}$, respectively. For **every** environmental CPTP encoder $C$, let $Y_C$ be the return recomputed from $C\sigma$ and the true $L$, and let $\widehat Y_C$ be the return recomputed from $CJ\sigma_0$ and that same $L$. Uniformly over $C$, including pair-dependent maps and singular quantum outputs,

$$
h(C\rho,CJ\rho_0)^2\le a_1q,\qquad
h(Y_C,\widehat Y_C)^2\le2\ell b_1q.
$$

Thus the two encoded binary experiments differ at $N$ copies by maximum per-label error at most $\sqrt{Nq\max(a_1,2\ell b_1)}$ under the identity channel on their common output. This compares recomputations, rather than replacing them by transported returns.

Proof. The Kraus operators $S|l\rangle\langle l|/\sqrt{w_l}$ have adjoint products summing to $I$. In particular $J$ is one channel for both labels, and $J\rho_0=(I\otimes S)W(A\otimes I)W^*(I\otimes S)$, with the analogous reference identity. Amplitudes $W(\sqrt A\otimes S)$ and $(I\otimes S)W(\sqrt A\otimes I)$ differ in squared Hilbert–Schmidt norm by $a_1q$, since $[W,I\otimes S]=\operatorname{diag}(0,[V,S])$. Replace $A$ by $B$ for the reference bound. Amplitudes for $Y,JY_0$ are $W(\sqrt B\otimes S)W^*(\sqrt L\otimes I)$ and $(I\otimes S)W(\sqrt B\otimes I)W^*(\sqrt L\otimes I)$; their squared difference is at most $\ell b_1q$.

For the $l$-th dephased return block use horizontal amplitude columns $H_{lm}=S_{lm}U_l\sqrt B U_m^*\sqrt L$, and comparison columns $G_{lm}=S_{lm}U_l\sqrt B U_l^*\sqrt L$. Their Gram matrices are exactly the $l$-th blocks of $MY,Y_0$, since $\sum_m|S_{lm}|^2=w_l$. The summed squared difference is at most

$$
\ell\sum_{lm}|S_{lm}|^2\|\sqrt B(U_m^*-U_l^*)\|_2^2
=\ell b_1\sum_{lm}|S_{lm}|^2|z_l-z_m|^2=\ell b_1q.
$$

This proves the forward bound without assuming return transport. Contract the source and reference bounds under $C$, and apply Lemma 1231.1 to $C\sigma,CJ\sigma_0$. Environmental trace preservation fixes their actual retained $P,Q$. Tensorization proves all asserted errors. $\square$

**lemma 1232.2 (phase-variance coherence charge).** If $\tau=(1-\varepsilon)\tau_0+\varepsilon\eta$ with $\operatorname{diag}\eta=\tau_0$, then $q\le2\varepsilon(1-|\mu|^2)$, where $\mu=\operatorname{Tr}\tau_0V$. More generally $q(\tau)$ is convex at fixed $V$.

Proof. Lieb joint concavity at exponent $1/2$ makes $\operatorname{Tr}\sqrt\tau V\sqrt\tau V^*$ concave in $\tau$, so $q=2(1-\operatorname{Tr}\sqrt\tau V\sqrt\tau V^*)$ is convex and vanishes at $\tau_0$. In an eigenbasis of $\eta$ with eigenvalues $\lambda_i$, its affinity is $\sum_{ij}\sqrt{\lambda_i\lambda_j}|V_{ij}|^2\ge\sum_i\lambda_i|V_{ii}|^2\ge|\operatorname{Tr}\eta V|^2$. This proves the estimate, including singular $\eta$. $\square$

## 1233. All-encoder critical reverse deficiency for irreducible coherent heads

**theorem 1233.1 (loss-scale coherent extension).** Fix $0<b<1$, $A=I/2$, $B=(I+bX)/2$. For $n\ge2$ set

$$
Z_n=\sum_{j=1}^n4^{-j},\quad w_{j,\pm}=\frac{4^{-j}}{2Z_n},\quad
\theta_n=4^{-n},\quad\phi_{j,\pm}=\pm\theta_n2^j,\quad
V_n=\operatorname{diag}(e^{i\phi_l}),\quad\mu_n=\sum_lw_l\cos\phi_l.
$$

Use the actual controlled pair of §1231 with any $\tau_n$ having diagonal $w_l$ and $q_n=o(\Delta_n)$, where

$$
P=I/2,\quad Q_n=(I+b\mu_nX)/2,\quad
\Delta_n=\tfrac12\log\left(1+\frac{b^2(1-\mu_n^2)}{1-b^2}\right)>0,\quad
\ell_n\le(1-b)^{-1}.
$$

If $N_n\Delta_n\to\lambda\in(0,\infty)$, then, uniformly over all copywise environmental CPTP maps $C_n$ with **total** output dimension $k_n=o(n)$,

$$
\begin{aligned}
d(\rho_n^{\otimes N_n},Y_n^{\otimes N_n})&\longrightarrow d_\lambda=1-2\Phi(-\sqrt{\lambda/2}),\\
d((C_n\rho_n)^{\otimes N_n},Y_{C_n}^{\otimes N_n})&\longrightarrow0,\\
\delta(\mathcal F_n\to\mathcal E_n)&\longrightarrow d_\lambda/2.
\end{aligned}
$$

Here $\Phi$ is the standard normal cdf, $\mathcal E_n=(\rho_n^{\otimes N_n},Y_n^{\otimes N_n})$, $\mathcal F_n=((C_n\rho_n)^{\otimes N_n},Y_{C_n}^{\otimes N_n})$, and reverse deficiency is the infimum over a **common** CPTP decoder of its maximum half-trace error on the two labels. The decoder may act jointly on all encoded retained and environmental systems. Each encoder may depend on the full pair and $n,N_n$; arbitrary quantum outputs are allowed and classical registers count toward $k_n$. This does not assert a bound for joint encoders on $E_n^{\otimes N_n}$.

Proof. Actual unitary/product entropy and marginal identities give the displayed loss. Since $\max_l|\phi_l|\le2^{-n}$ and $m_{2,n}=\theta_n^2n/Z_n$, one has $1-\mu_n^2\sim m_{2,n}$ and $\Delta_n\sim b^2m_{2,n}/(2(1-b^2))$. XIX Theorem 1094.1 supplies the diagonal full-testing limit. Theorem 1232.1 transfers it in both directions with error $O_b(\sqrt{N_nq_n})=o(1)$. For every $C$ to dimension $k$, its comparison encoder $CJ$ on the diagonal input has exactly the same output dimension. XIX §§1093.1 and 1094.1 give its actual recomputed-return estimate. Consequently, for a finite constant $H_b$ independent of $n,N,C,\tau_n$,

$$
d((C\rho_n)^{\otimes N},Y_C^{\otimes N})
\le H_b\sqrt{N\Delta_n\min(1,k/n)}
 +(1/\sqrt2+\sqrt{\ell_n})\sqrt{Nq_n}.
$$

The second coefficient is the sum of the two endpoint errors from Theorem 1232.1, not a false return-transport identity. This proves uniform collapse. If $d_{\rm full},d_{\rm enc}$ are the full and encoded distances, contraction and the triangle inequality give $(d_{\rm full}-d_{\rm enc})/2\le\delta\le d_{\rm full}/2$; the upper bound uses the constant channel preparing the midpoint of the full targets. This proves the exact deficiency limit. Returns tensorize because roots, retained inverses and retained sources factor on products. $\square$

For example $\tau_n=(1-\varepsilon_n)\operatorname{diag}(w_l)+\varepsilon_n|\chi_n\rangle\langle\chi_n|$, $\chi_n=\sum_l\sqrt{w_l}|l\rangle$, $0<\varepsilon_n<1$, $\varepsilon_n\to0$, satisfies $q_n\le4\varepsilon_n\Delta_n/b^2$. Indeed $\log(1+(b^2/(1-b^2))x)\ge b^2x$ for $0\le x\le1$. Thus $\varepsilon_n=1/n$ is allowed, with encoded distance bounded by $K_b\sqrt{N\Delta_n}(\sqrt{\min(1,k/n)}+\sqrt{\varepsilon_n})$.

## 1234. Fixed nonzero phase coherence at the same critical obstruction

**theorem 1234.1 (fixed-coherence irreducible heads).** Keep the seeds and weights of Theorem 1233.1. Fix $0<c<1$, let $\tau_c=(I+cX)/2$ on a two-dimensional copy index, and put $\delta_n=\theta_n^2$. On the $4n$ environmental coordinates $(l,j)$, $j=\pm1$, define

$$
\begin{gathered}
V'_n=\operatorname{diag}(e^{i(\phi_l+j\delta_n)}),\quad
\tau_{\rm prod,n}=\operatorname{diag}(w_l)\otimes\tau_c,\quad
\chi'_n=\sum_{l,j}\sqrt{w_l/2}|l,j\rangle,\\
\tau'_n=(1-\varepsilon_n)\tau_{\rm prod,n}+\varepsilon_n|\chi'_n\rangle\langle\chi'_n|,
\qquad0<\varepsilon_n<1,\quad\varepsilon_n\to0.
\end{gathered}
$$

The actual pair is $\rho'_n=W'_n(A\otimes\tau'_n)W_n'^*$, $\sigma'_n=W'_n(B\otimes\tau'_n)W_n'^*$, $W'_n=\operatorname{diag}(I,V'_n)$. Both are faithful and have no nontrivial common reducing environmental subspace. For full phase dephasing $M'$, both unhalved distances $\|\rho'_n-M'\rho'_n\|_1$, $\|\sigma'_n-M'\sigma'_n\|_1$ tend to $c$. Nevertheless all three limits of Theorem 1233.1 hold for this new actual pair whenever $N_n\Delta'_n\to\lambda$, using its **new actual** loss and recomputed returns:

$$
\mu'_n=\mu_n\cos\delta_n,\quad Q'_n=(I+b\mu'_nX)/2,\quad
\Delta'_n=\tfrac12\log\left(1+\frac{b^2(1-(\mu'_n)^2)}{1-b^2}\right).
$$

Proof. Dephasing commutes with $W'_n$, so both distances equal $\|\tau'_n-M'\tau'_n\|_1$. The product state's distance is exactly $c$, and its difference from $\tau'_n$ is at most $2\varepsilon_n$, with unchanged diagonal. The old phases have separation at least $2\theta_n$, so the split phases are simple, with no circle wrap. All off-diagonal entries of $\tau'_n$ are strictly positive. If an environmental projection reduces both joint states, the source $00$ block forces commutation with $\tau'_n$ and the reference $01$ block forces commutation with $\tau'_nV_n'^*$. Faithfulness implies commutation with $V'_n$. Simplicity then makes the projection diagonal, and its commutation with the fully connected $\tau'_n$ forces it to be $0$ or $I$.

The actual marginal identity gives $\Delta'_n=\Delta_n+O_b(\delta_n^2)\sim\Delta_n$, and hence $N_n\delta_n^2\to0$. Convexity from Lemma 1232.2, at the fixed $V'_n$, gives

$$
q'_n\le4\delta_n^2+2\varepsilon_n(1-(\mu'_n)^2)
=O_b(\delta_n^2+\varepsilon_n\Delta'_n)=o(\Delta'_n).
$$

For the product component this follows directly from the entrywise root-commutator formula on $\tau_c$ and $|e^{i\delta_n}-e^{-i\delta_n}|\le2\delta_n$; for the pure component $q=2(1-|\mu'_n|^2)$ exactly. Theorem 1232.1 therefore compares the new pair to its split diagonal pair at tensor error $O_b(\sqrt{N_nq'_n})$, including after every encoder $C$ via $CJ$.

Compare that split diagonal pair to the old diagonal model with an independent uniform copy index. Their source/reference blocks have equal weights $w_l/2$ and control unitaries differing by operator norm at most $\delta_n$. The direct-sum amplitudes $\sqrt{w_l/2}U\sqrt A$ (or $\sqrt B$) give Bures distances at most $\delta_n$, also after any common encoder $C_0$. The retained likelihoods differ: their eigenvalues are $1/(1\pm b\mu'_n)$ and $1/(1\pm b\mu_n)$, so $\|\sqrt{L'_n}-\sqrt{L_n}\|_{\rm op}=O_b(\delta_n^2)$. Actual recomputed-return amplitudes after $C_0$ thus differ by at most

$$
\sqrt2\|\sqrt{L'_n}\|_{\rm op}h(\Sigma',\Sigma)
 +\|\sqrt{L'_n}-\sqrt{L_n}\|_{\rm op}=O_b(\delta_n).
$$

This uses normalized reference amplitudes and remains valid at rank loss. The tensor errors are $O_b(\sqrt{N_n}\delta_n)=o(1)$. The old uniform flag can be inserted and discarded by channels; for encoded testing apply XIX's all-encoder bound to $C_0$ composed with flag insertion, and take $C_0=CJ$. Full testing and encoded collapse transfer, and the same midpoint/contraction bounds prove the deficiency limit. All final dimensions are charged unchanged. $\square$

## 1235. Provenance, exact replay and the remaining strict-score question

These are repo-derived ordinary analytical deductions. The controlled physical pair and entropy identities are inherited from XVIII §1076.1/XIX §1089.1; the arbitrary-quantum-output geometric loss bound, diagonal critical experiment and deficiency limit are inherited from XIX §§1093–1094. VI §§486 and 527–530 supply supported equality/decoder identities. Lieb joint concavity (E. H. Lieb, *Adv. Math.* 11 (1973), 267–288, doi:10.1016/0001-8708(73)90011-9), Schatten Hölder, amplitude fidelity, CPTP contraction and fidelity tensorization are standard inputs. §§1231–1234 prove the coherent simulation, actual endpoint recomputation and fixed-coherence extension; no external priority claim is made.

The packet `replay/petz-coherent-critical-1231/` preserves the research author's `proof.txt`, the supplied `constant-coherence.txt`, the exact SymPy replay and actual author/publication/audit evidence. Run `python3 -B replay/petz-coherent-critical-1231/replay.py` with SymPy installed. Its 51 exact assertions check faithful physical matrices, actual $P,Q,L$, CPTP completeness, amplitude bounds, and a genuine encoder's recomputed return. In its rational fixture $q=32/625$, $\ell=125/104$, the backward and forward squared amplitude errors are $16/625$ and $25/949$, both below $2/65$; the nonzero forward benchmark drift has squared Hilbert–Schmidt norm $3969/562875625$. Finite replay supports these identities; universal quantifiers and limits are established by the proofs above.

Production used the existing `consensus-rnd:sshx` research seat, supplied companion strengthening, an independent audit seat (its model identity is not recorded in the supplied audit), and this serial publication editor; there was no new Oracle or invented multi-model consensus. The archived audit gives its exact reviewed scope. No Lean/kernel or frozen acceptance is asserted. Existing source authorship and license are preserved.

The control here is not generally the actual $L$ eigenbasis and $P\ne Q$, so §§1226–1230's equal aggregate retained tail hypothesis does not cover these irreducible heads. Yet these examples have vanishing ordinary score: the diagonal model has $e_0^2/\Delta=O_b(1/n)$ by XIX §1093.3, and the one-copy comparisons above bound the new score by $O_b(1/n+\varepsilon_n+\delta_n^2/\Delta'_n)\to0$ (omit the split term for §1233). Thus they obstruct uniform sublinear-width critical **experiment** simulation for all coherent heads, while strict $e^2/\Delta>6+\eta$ score localization of XXII Open hypothesis 1183.1 remains open. No above-six seed, universal coefficient-six theorem, or first solution of the full original problem is claimed.

## 追加锚（本行以下为增补区）

## 1236. Gaussian experiments and prior-uniform risks for the fixed-coherence head

This continuation of §§1231–1235 uses the actual fixed-coherence family of Theorem 1234.1, with $0<b,c<1$, $\varepsilon_n\to0$, and $N_n\Delta'_n\to\lambda\in(0,\infty)$. Write $d=\|\cdot\|_1/2$, $a=\sqrt{\lambda/2}$, and $\mathcal G_a=(N(+a,1),N(-a,1))$. Deficiency always uses a common channel for the two labels and maximum per-label error. The new conclusions concern the whole binary experiment and all priors, extending the equal-prior distance conclusions already published in #1294.

**theorem 1236.1 (two-way Gaussian limit and all-prior testing).** The actual coherent experiment $\mathcal E'_n=((\rho'_n)^{\otimes N_n},(Y'_n)^{\otimes N_n})$, with its ordinary return genuinely recomputed from the actual reference and marginals, converges in both directions of deficiency to $\mathcal G_a$. With prior $\pi$ on its source label, the optimal Bayes error converges uniformly for $\pi\in[0,1]$ to

$$
R_a(\pi)=\pi\Phi(u-a)+(1-\pi)\Phi(-u-a),\qquad
u=\frac{\log((1-\pi)/\pi)}{2a}.
$$

The endpoints are continuous limits. Uniformly over all copywise environmental CPTP encoders of total output dimension $k_n=o(n)$, the Bayes error of the encoded source and its recomputed return converges uniformly in $\pi$ to $\min(\pi,1-\pi)$. Encoders may depend on the full pair and on $n,N_n$, quantum outputs are allowed, and collective decoders are unrestricted; every retained classical record counts in $k_n$.

Proof. The physical channels $M,J$ of Theorem 1232.1 compare the coherent source–return experiment and its phase-dephased counterpart in both directions at error $O_b(\sqrt{N_nq'_n})$. The split-phase comparison in Theorem 1234.1 then compares the dephased pair with the old diagonal experiment augmented by an independent uniform duplicate flag, in both directions at error $O_b(\sqrt{N_n}\delta_n)$. Both errors vanish. These comparisons concern actual return labels, including the change from $L$ to $L'$, and $\Delta'_n/\Delta_n^0\to1$ preserves the critical parameter. Appending and discarding the independent flag is an exact equivalence.

The proof of XIX Theorem 1094.2 establishes convergence of the old experiment itself. Its commuting phase-block eigenbasis is an exact classical representation; the binary likelihood is sufficient. Under source-law quantile coupling the likelihoods satisfy $L_n\to L$ almost surely and $\mathbb E L_n=\mathbb E L=1$, so

$$
\mathbb E|L_n-L|=2-2\mathbb E\min(L_n,L)\longrightarrow0.
$$

The conditional coupling kernels carry the source laws exactly in both directions and carry the return laws with error at most $\mathbb E|L_n-L|/2$. Composition gives the asserted two-way convergence for the coherent experiment. Maximum per-label simulation error bounds the change of every prior-weighted testing risk by that same error, independently of $\pi$. The Gaussian likelihood threshold is $u$, yielding the displayed risk. For the encoded pair, Theorem 1234.1 gives uniform coalescence of its two labels. Preparing their midpoint and discarding the observation compare it with a constant experiment at maximum error half their distance; its risk is $\min(\pi,1-\pi)$. $\square$

**theorem 1236.2 (physical linear-width interpolation).** For each $\gamma\in[0,1]$ there are explicit copywise environmental channels on the same coherent family whose encoded actual source–return experiment $\mathcal F'_{n,\gamma}$ converges in both directions to $\mathcal G_{a_\gamma}$, where $a_\gamma=\sqrt{\gamma\lambda/2}$. Their reverse deficiency to the original coherent experiment obeys

$$
\delta(\mathcal F'_{n,\gamma}\to\mathcal E'_n)
\longrightarrow\Phi(-a_\gamma)-\Phi(-a).
$$

Their Bayes risks converge uniformly in the prior to $R_{a_\gamma}$, interpreted as $\min(\pi,1-\pi)$ when $\gamma=0$. Choose $m_n$ retained scales with $m_n/n\to\gamma$: the encoder records both signs at those scales and pools the rest, using at most $2m_n+1$ environmental records, or $2n$ when all scales are retained.

Proof. First dephase the actual environment in its split phase basis, discard its duplicate index, and apply XIX Theorem 1094.2's sign-paired scale encoder. This composition is a physical environment-only channel. Dephasing sends the actual source and reference exactly to their split diagonal counterparts. Recomputing the return after this channel with the actual new retained likelihood $L'$ is therefore exactly the physical encoded return; no identity $M(Y')=Y'_{\rm deph}$ is used. The uniform split-phase source/reference and recomputed-return comparison of Theorem 1234.1 bounds both output labels against the old sign-paired experiment by $O_b(\sqrt{N_n}\delta_n)=o(1)$. The duplicate index has been discarded, not retained as a free output register.

XIX Theorem 1094.2 gives two-way convergence of the old sign-paired experiment to $\mathcal G_{a_\gamma}$ and the exact Gaussian reverse deficiency $\Phi(-a_\gamma)-\Phi(-a)$. Theorem 1236.1 gives the corresponding two-way comparison for the target coherent experiment. Composing the common simulations in the two directions bounds the difference of the physical and Gaussian deficiencies by the sum of the vanishing endpoint errors. The same comparisons transfer every prior-weighted risk. At $\gamma=0$ the deficiency is $d_\lambda/2$; at $\gamma=1$ it is zero. $\square$

## 1237. Attribution and scope of the Gaussian continuation

The diagonal Gaussian-experiment limit, likelihood-coupling argument and sign-paired Gaussian reverse formula are inherited from XIX §1094.2. The new repo-derived deductions are their transfer through the actual physical maps to the fixed-coherence irreducible head, the resulting prior-uniform risks, and the explicit recomputed-return interpolation. Standard statistical ingredients are binary likelihood sufficiency, coupling and contraction; no new general Gaussian comparison theorem or worldwide priority is claimed.

The supplied research continuation `gaussian-experiment.txt` was independently approved without mathematical repair in the kernel-free downstream audit of 12 December 2026. Production used the existing `consensus-rnd:sshx` research seat, that independent audit (model identity not recorded in its artifact), and this serial publication editor following the repository writing and scoped-intake skills. The audit reuses the previously approved dependencies. Existing source authorship and license remain intact. The [already-published proof and finite replay](../../../replay/petz-coherent-critical-1231/) from #1294 support those dependencies; they are linked rather than copied or rerun as evidence of these new asymptotic quantifiers. The proofs above supply the new implications.

These are critical-scaling limits for the stated copywise encoders. Joint environment encoders, arbitrary coherent heads and strict ordinary-score localization above six remain outside these conclusions. They do not resolve the full coefficient problem on Requests #1751 or assert Lean/kernel or frozen acceptance. Earlier sections retain their original scope and bytes.

## 追加锚（本行以下为增补区）

## 1238. General controlled-species localization with the true entropy charge

The exact analytical derivation below is preserved in the research author’s ASCII notation; $e$ is the full trace-norm error and $\Delta$ is the actual relative-entropy loss. Equations (1)–(33) use natural logarithms and supported powers. This extends XXIII §§1226–1230; IV §§296–299 and XVIII §1076.1 supply the near-pure grouping and spectral decoder antecedents.

**theorem 1238.1 (general controlled-species localization with the true entropy charge).** General qubit source/reference species in different control bases admit one physical environmental compressor, a common completed joint decoder, exact recovery of the reference and genuinely recomputed return, and source decoding error at most $t\sqrt S$. The full actual head is retained. Equal aggregate retained tails imply $S\le\Delta$; a specified $S\le B\Delta$ gives the corresponding fixed-ratio conclusion. No general strict seed or unrestricted coefficient is asserted.

Proof and full specification, in the author’s notation:

```text
Use R=C^2, finite environmental spaces, natural logarithms, and the full,
unhalved trace norm. Inverse powers and logarithms are supported. For actual
normalized states rho,sigma with supp rho contained in supp sigma put

  P=Tr_E rho, Q=Tr_E sigma,
  L=Q^(-1/2) P Q^(-1/2),
  Y=sqrt(sigma)(L tensor I_E)sqrt(sigma),
  e=||rho-Y||_1,
  Delta=D(rho||sigma)-D(P||Q).
                                                        (1)

We allow singular P and singular global references. We take Q>0, with no
uniform lower bound. This loses no strict retained-rank-two input: if Q has
rank one, positivity confines both states to that retained line, P=Q,
Y=sigma, and Pinsker gives e^2<=2 Delta.

Assume a common reducing environmental split

  E=E_h direct-sum (direct-sum over j of E_j), r=dim E_h,
  rho=A_h direct-sum (direct-sum_j theta_j rho_j),
  sigma=B_h direct-sum (direct-sum_j theta_j sigma_j),
  theta_j>0, Theta=sum_j theta_j<=1,
  Tr A_h=Tr B_h=1-Theta.                           (2)

The head is arbitrary, supported and of finite entropy. It can be omitted
when r=0 and Theta=1. There is no coherence across this reducing split.
For every species choose complementary rank-one retained projections
F_j,G_j, an environmental unitary V_j, an environmental density tau_j,
and arbitrary qubit densities a_j,b_j with D(a_j||b_j)<infinity. Set

  W_j=F_j tensor I + G_j tensor V_j,
  rho_j=W_j(a_j tensor tau_j)W_j^*,
  sigma_j=W_j(b_j tensor tau_j)W_j^*.               (3)

In particular [tau_j,V_j] need not vanish. The a_j,b_j need not commute,
need not have the same diagonals, and may be singular. Different species
may use different F_j,G_j. There is NO requirement [W_j,L tensor I]=0.
All quantities in (1) are computed from the entire actual pair (2).

Write the true controlled-species entropy charge as

  S=sum_j theta_j D(a_j||b_j).                      (4)

For 0<t<=1 define the following finite, deliberately nonoptimal cap:

  d(t)=1/(1+exp(256/t^2)),
  H(t)=1+(ceil(128 sqrt(3)/t^2)+1)^3,
  J(t)=(ceil(12 sqrt(3)/(t d(t)))+1)^3,
  K(t)=1+H(t) J(t).                               (5)

THEOREM A (general controlled-species entropy-charged localization).
For every pair (1)--(3), every 0<t<=1, and every finite S, there is ONE
environment-only CPTP map T into E_h direct-sum C^k, k<=K(t), and a common
CPTP decoder D on the full retained/output system such that, with
C=id_R tensor T and genuinely recomputed output quantities,

  P_T=P, Q_T=Q,
  Y_T=sqrt(C sigma)(L tensor I)sqrt(C sigma),
  Delta_T=D(C rho||C sigma)-D(P||Q),
  0<=Delta_T<=Delta,
  D(C sigma)=sigma, D(Y_T)=Y,
  ||rho-D(C rho)||_1<=t sqrt(S),
  e_T=||C rho-Y_T||_1 >= e-t sqrt(S).              (6)

The map keeps the actual head, and dim E'<=r+K(t). No spectral floor,
control-basis alignment, species-count bound or phase-count bound occurs.
The encoder is the same on the two unknown labels; the decoder is allowed
to act jointly on the retained qubit and environment. The decoder is a
proof of the score estimate, not an extra operation available to T.

COROLLARY A1 (equal aggregate retained tails, fixed strict margin).
Assume additionally the equality of ACTUAL retained tail matrices

  sum_j theta_j Tr_{E_j} rho_j
       =sum_j theta_j Tr_{E_j} sigma_j=R_t.         (7)

For eta>0 put

  u_eta=sqrt(6+eta)-sqrt(6+eta/2),
  t_eta=min(1,u_eta/2).

Every actual supplied pair with 0<Delta<infinity and
e^2>(6+eta)Delta then admits T as above with

  0<Delta_T<=Delta,
  e_T^2>(6+eta/2)Delta_T,
  dim E'<=r+K(t_eta).                             (8)

The cap depends only on eta in addition to the unchanged actual head.
It is uniform as Delta tends to zero and reference spectra collapse.
Its logarithm is O(eta^(-2)) as eta tends to zero. The better polynomial
equatorial cap of XXIII 1228 remains better within its narrower class.

COROLLARY A2 (an entire controlled head at fixed retained-entropy ratio).
More generally, if S<=B Delta for a specified B>=1, replace t in Theorem A
by t_eta/sqrt(B). Then (8) holds with cap r+K(t_eta/sqrt(B)). In particular,
if there is no unrepresented head and the whole pair has form (2)--(3),
the actual condition

  D(P||Q)<=(B-1)Delta                             (9)

implies S=Delta+D(P||Q)<=B Delta. Its TOTAL environmental cap is therefore
K(t_eta/sqrt(B)), independent of the original environmental dimension.
Neither (7) nor (9) is claimed for an arbitrary strict input.

2. A SHARP FINITE QUBIT REFERENCE PINSKER INEQUALITY

LEMMA 1. Let b be a qubit density with eigenvalues 1-s,s, 0<s<=1/2.
For every qubit density a,

  D(a||b)>=c(s)||a-b||_1^2,
  c(s)=log((1-s)/s)/(4(1-2s)), c(1/2)=1/2.         (10)

For 0<s<1/2 the constant is attained by every nontrivial unitary
conjugate of b. At s=0 finite entropy forces a=b. In particular (10)
improves the asymptotic pure-boundary modulus of IV 297 to an exact
finite-parameter inequality; the leading constant four is inherited.

Proof. Write b=(I+b_0 n dot sigma)/2 with b_0=1-2s in [0,1), |n|=1,
and a=(I+x dot sigma)/2 with |x|=z<=1. Let

  f(z)=[(1+z)log(1+z)+(1-z)log(1-z)]/2.

Use 0 log 0=0. Direct diagonalization gives

  D(a||b)=f(z)-f(b_0)-atanh(b_0)(n dot x-b_0),
  ||a-b||_1^2=|x-b_0 n|^2.                       (11)

The function g(v)=f(sqrt(v)) on [0,1] is convex. Indeed
g'(v)=atanh(sqrt(v))/(2 sqrt(v)), and
atanh(z)/z=sum_{m>=0} z^(2m)/(2m+1) is increasing; its endpoint at
zero is interpreted continuously. The tangent inequality at b_0^2
therefore gives

  f(z)-f(b_0)>=atanh(b_0)(z^2-b_0^2)/(2b_0).

Insert this in (11) to obtain (10), including b_0=0 by continuity.
For |x|=b_0 the tangent inequality is equality; changing its direction
gives the stated attainment. A rank-one b has one-dimensional support,
so finite relative entropy forces a=b. This proves the lemma. END.

For later use, if s<=d(t), (10) implies

  ||a-b||_1^2<=(t^2/64) D(a||b),                 (12)

because log((1-s)/s)>=256/t^2 and 1-2s<=1.

3. A COUNT-FREE QUBIT FLAG GROUPING LEMMA

LEMMA 2 (source decoding with arbitrary fixed retained multiplier).
Let p_i>0, sum_i p_i=Theta<=1, and let a_i,b_i be arbitrary qubit
densities of finite relative entropy. Set

  S=sum_i p_i D(a_i||b_i), H_i=a_i-b_i.

For 0<t<=1 the flags can be deterministically grouped into at most K(t)
groups, with one completed reference CPTP decoder R_g satisfying

  ||direct-sum_i p_i a_i - R_g(direct-sum_G p_G a_G)||_1
        <=t sqrt(S),                            (13)
  R_g(direct-sum_G p_G b_G)=direct-sum_i p_i b_i,
  R_g(direct-sum_G p_G sqrt(b_G)L sqrt(b_G))
        =direct-sum_i p_i sqrt(b_i)L sqrt(b_i)   (14)

for EVERY positive semidefinite qubit multiplier L, without any bound on
||L||.
Here p_G=sum_{i in G}p_i and a_G,b_G are actual p_i/p_G weighted means.
These identities concern subnormalized tail blocks; the decoder is
trace preserving on the entire qubit/flag space after completion.

Proof of decoder and support statements. For i in G set

  B_i=sqrt(b_i)b_G^(-1/2), lambda_i=p_i/p_G,
  Pi_G=supp b_G.

Positivity implies supp b_i,supp a_i contained in supp b_G. The branches
sqrt(lambda_i) B_i obey

  sum_{i in G} lambda_i B_i^*B_i=Pi_G,
  B_i b_G B_i^*=b_i.                             (15)

Measure the output group, use these branches to prepare its original
flags, and reset the component on I-Pi_G to any fixed density in the
original flag space. This is a single CPTP channel on all inputs; the
reset is zero on the present supported inputs. Equation (15) proves
reference recovery. For the last assertion of (14) multiply out:

  B_i sqrt(b_G)L sqrt(b_G)B_i^*
     =sqrt(b_i) Pi_G L Pi_G sqrt(b_i)
     =sqrt(b_i)L sqrt(b_i).                      (16)

No commutation of L with Pi_G or b_i has been used. This is the precise
reverse identity needed here. No forward return-transport identity is
claimed.

Since a_G=b_G+H_G, the decoded source error in any group is exactly

  q_G=sum_{i in G} p_i ||H_i-B_i H_G B_i^*||_1.  (17)

The weighted branching channel in (15) contracts the trace norm of a
Hermitian supported input. In particular

  sum_{i in G}p_i ||B_i H_G B_i^*||_1
       <=p_G||H_G||_1<=sum_{i in G}p_i||H_i||_1. (18)

Only this weighted contraction is used; individual B_i need not be
contractions.

Near-pure sector. Put all indices with lambda_min(b_i)<=d(t) into a
single group. Equations (12), (17)--(18) and weighted Cauchy--Schwarz give

  q_near<=2 sum_near p_i||H_i||_1
     <=(t/4) sqrt(Theta_near S_near)
     <=(t/4) sqrt(S).                            (19)

Pure b_i contribute H_i=0. Thus this grouping is valid even when its
references have different rank-one supports and its mean has rank loss.

Regular sector. Every remaining b_i has lambda_min(b_i)>d=d(t).
Partition its Bloch vector y_i in [-1,1]^3 into half-open cubes of side
2h/sqrt(3), h=t d/12, with closed exterior endpoints. This takes at most
J(t) cells. Any cell has reference operator-norm diameter at most h.
Every weighted mean b_G in any refinement satisfies b_G>=d I and
||b_i-b_G||_op<=h.

The elementary Sylvester bound

  ||sqrt(X)-sqrt(Z)||_op<=||X-Z||_op/(2 sqrt(d))
                                                        (20)

for X,Z>=d I follows from
sqrt(X)K+K sqrt(Z)=X-Z, K=sqrt(X)-sqrt(Z), and the integral solution
K=integral_0^infinity exp(-u sqrt(X))(X-Z)exp(-u sqrt(Z)) du.
Consequently

  ||B_i-I||_op<=h/(2d)=t/24=:v,
  ||H_G-B_i H_G B_i^*||_1<=(2v+v^2)||H_G||_1.   (21)

Pinsker and weighted Cauchy--Schwarz give

  sum_i p_i||H_i||_1^2<=2S,
  sum_G p_G||H_G||_1<=sqrt(2S).                  (22)

Since v<=1, the total contribution of the second term in

  ||H_i-B_i H_G B_i^*||_1
       <=||H_i-H_G||_1+||H_G-B_i H_G B_i^*||_1   (23)

is at most 3(t/24)sqrt(2S)<=(t/4)sqrt(S).

Loss-scale difference partition. If S=0, all H_i=0; grouping all flags
already gives zero source error. Suppose S>0. Express
H_i=(x_i dot sigma)sqrt(S)/2; then ||H_i||_1=sqrt(S)|x_i| and
sum_i p_i|x_i|^2<=2. Put |x_i|>16/t into one outlier class. In every
refinement of this class, error to the actual weighted means is bounded by

  sum_out p_i||H_i-H_G||_1
     <=2 sum_out p_i||H_i||_1
     <=(t/4)sqrt(S).                             (24)

For the remaining x_i in [-16/t,16/t]^3 use cubes of side t/(4 sqrt(3)).
There are at most (ceil(128 sqrt(3)/t^2)+1)^3 such cubes, each of Euclidean
diameter at most t/4. A weighted cell mean remains in the cell closure.
Thus, even after intersecting with the reference cells, their total
contribution to the first term of (23) is at most (t/4)sqrt(S).
Together (24) and this estimate contribute at most (t/2)sqrt(S).

Intersect these H(t) difference classes with the J(t) regular-reference
classes. The regular error is at most (3t/4)sqrt(S), and (19) supplies
the remaining t/4. At most 1+H(t)J(t)=K(t) nonempty groups are used.
The case S=0 was handled separately. This proves (13)--(14). END.

Remarks on the scope of this lemma. It uses the entropy S of the actual
conditional pairs, not a presumed global marginal loss. Its use with
the physical Delta is justified separately below. The cutoff d(t) is
chosen inside the proof, not imposed as a hypothesis on the input. No
upper bound on S is required because the weights of the two labels
match on each original flag and the three-dimensional difference budget
in (22) is available. The argument behind IV 299 is credited for the
near-pure/regular split; (10) supplies an exact finite modulus and the
present matched-weight construction gives the explicit count (5).

4. SPECTRAL FLATTENING WITHOUT ANY LIKELIHOOD ALIGNMENT

We prove Theorem A. Write V_j=sum_l z_jl Pi_jl, |z_jl|=1, and set

  w_jl=Tr(tau_j Pi_jl), U_jl=F_j+z_jl G_j.

Environmental spectral measurement, keeping the head, gives actual
qubit blocks

  theta_j w_jl U_jl a_j U_jl^*,
  theta_j w_jl U_jl b_j U_jl^*.                  (25)

This is a physical CPTP map M_s=id_R tensor T_s. To verify exact source,
reference and reverse-return recovery, for an input flag block X_jl use

  D_s(X)|_{E_j}=
    W_j [sum_l U_jl^* X_jl U_jl tensor
              (sqrt(tau_j) Pi_jl sqrt(tau_j)/w_jl)] W_j^*,
                                                        (26)

and retain the head unchanged. Each prepared environmental matrix has
trace one. Measuring the input flag, conjugating a retained unitary and
preparing this density is CPTP, as is the outer unitary W_j. Thus (26),
with the head channel, is one common CPTP decoder on all inputs,
including inputs with flag coherences (which it discards).

Zero w_jl outcomes have zero actual blocks and zero prepared numerator;
omit them and map their original environmental subspaces to any remaining
flag. This extends the encoder to all environmental operators without
changing any actual state. There is at least one positive outcome in
every species. The corresponding decoder is only defined on the positive
flags and is CPTP there and on the full retained/flag carrier.

The identity sum_l sqrt(tau_j)Pi_jl sqrt(tau_j)=tau_j proves

  D_s(M_s rho)=rho, D_s(M_s sigma)=sigma.         (27)

Let Y_s be the return genuinely recomputed from M_s sigma and the same
actual P,Q,L. Its flag block is

  theta_j w_jl U_jl sqrt(b_j) U_jl^* L
                             U_jl sqrt(b_j)U_jl^*.

Substitution in (26) and

  W_j^*(L tensor I)W_j
      =sum_l U_jl^* L U_jl tensor Pi_jl          (28)

give D_s(Y_s)=Y, with arbitrary L. This is the decoder calculation of
XVIII Theorem 1076.1, repeated here for species-dependent control bases.
It does not say M_s(Y)=Y_s. Trace contraction gives e_s>=e.

Product/unitary and direct-sum logarithms give

  D(rho||sigma)=D(A_h||B_h)+sum_j theta_j D(a_j||b_j)
              =D(M_s rho||M_s sigma).           (29)

The head entropy uses the ordinary equal-trace block formula; matching
theta_j and w_jl cancel every weight logarithm. Environmental trace
preservation fixes P,Q, so Delta_s=Delta exactly. The measured tail
blocks (25) have matching weights p_jl=theta_j w_jl, total Theta<=1,
and their conditional entropy sum is exactly S in (4).

Apply Lemma 2 to these actual blocks, with L from (1), and leave the
head untouched. Denote grouping by M_g and its completed decoder by D_g.
It yields

  D_g(M_g M_s sigma)=M_s sigma,
  D_g(Y_T)=Y_s,
  ||M_s rho-D_g(M_g M_s rho)||_1<=t sqrt(S),     (30)

where Y_T is recomputed from M_g M_s sigma, P,Q. Combining (27)--(30)
with CPTP contraction proves (6) with D=D_s composed with D_g.

For clarity, the final encoder does NOT have to retain a large
intermediate species or phase record. If g(j,l) is the selected group,
its environmental Kraus operators are the head inclusion composed with
the head projection, and

  |g(j,l)><u|  for each orthonormal u in ran Pi_jl.       (31)

Include the arbitrary assignments of zero-weight subspaces as above.
Their adjoint products sum to I_E. They define a channel on ALL matrices,
including interspecies and head/tail coherences, keep the head, and use
only the k final group flags. Thus dim E'=r+k and no intermediate
classical register is being kept for free. The qubit conjugations in
(26) are in the joint decoder, not in the encoder.

For this actual full map, environmental trace preservation proves
P_T=P,Q_T=Q for every input. DPI first to C, then from its output to R,
gives 0<=Delta_T<=Delta. Finite support containment survives both maps.
The actual Y,Y_T have trace Tr(QL)=Tr P=1. Thus the final residual bound
follows explicitly from

  e<=||rho-D(C rho)||_1+||D(C rho)-D(Y_T)||_1
    <=t sqrt(S)+e_T.

This completes the proof of Theorem A.

5. PAYING WITH THE TRUE LOSS AND RETAINING A STRICT THRESHOLD

Under (7), erase the entire tail to one environmental flag, keep the
actual head, and denote its actual loss by Delta_0. The output pair is

  A_h direct-sum R_t, B_h direct-sum R_t.

Both retained states are still the original P,Q. Direct-sum logarithms,
not a head-only DPI assertion, give the exact identity

  Delta=Delta_0+S, Delta_0>=0.                    (32)

Here the inequality follows from DPI for this FULL actual output pair.
In particular S<=Delta. There are no unaccounted tail-mass logarithms.
Equations (6) and (32) give

  e_T>=e-t_eta sqrt(Delta)
      >(sqrt(6+eta)-t_eta)sqrt(Delta)
      >sqrt(6+eta/2)sqrt(Delta).                (33)

Because t_eta<u_eta, the last inequality is strict. Supported equality
in actual retained marginal DPI gives Delta_T=0 => C rho=Y_T (VI 486).
This contradicts (33); hence Delta_T>0. Now Delta_T<=Delta proves (8).
The count (5) has log K(t)=O(t^(-2)+log(1/t)), and
u_eta~eta/(4 sqrt(6)), proving the stated asymptotic cap.

For Corollary A2, set t=t_eta/sqrt(B); then t sqrt(S)<=t_eta sqrt(Delta)
and the same proof applies. With no head, (29) says D(rho||sigma)=S,
so (9) is exactly the required physical entropy-charge condition. This
proves A2 without changing the actual definition of Delta.
```

## 1239. Transverse commuting-cq coarsening and the sign-only diagnostic

**theorem 1239.1 (quantitative transverse cq coarsening).** For the actual normalized qubit/classical pair with commuting reference blocks, $Q=I/2$ and $P=(I+\ell X)/2$ transverse to the common reference basis, a single environment CPTP coarsening preserves the genuine marginals, has $0\le\Delta_T\le\Delta$, and obeys

$$
e_T\ge(1-\epsilon)e-18\sqrt3\,h\sqrt\Delta.
$$

A sufficient number of output flags is $(\lceil8/\epsilon\rceil+2)3\lceil\pi/(6h)\rceil$. Source blocks, flag masses and positive spectra are otherwise unrestricted in the finite-dimensional supported setting. The general error/loss estimate holds for every finite loss; its formal above-six corollary has no inputs here, because IV §§323–324 already give $e^2\le(97/20)\Delta$ for tracial $Q$, and more generally lifted-centralizer references. This is not a new six bound. The exact sign-only merge example diagnoses a false premise in the advisory Pro response: transported and genuinely recomputed returns need not agree. It does not obstruct all physical encoders.

Proof and exact diagnostic, in the independently audited author’s notation:

```text
Use unhalved trace norms, natural logs and genuine ordinary Petz recovery
after tracing the environment. Both physical joint states are classical
on the original environmental flag i, with arbitrary subnormalized source
blocks rho_i and reference blocks sigma_i. Assume the reference
blocks commute in a common retained qubit basis,
  sigma_i=diag(a_i,b_i), w_i=a_i+b_i>0,
and the two actual marginals have the form
  Q=sum_i sigma_i=I/2, P=sum_i rho_i=(I+ell X)/2,
where X is any fixed equatorial Pauli matrix and 0<=ell<=1. Thus
L=I+ell X. The sigma_i need not be diagonal in L's eigenbasis.
There are no bounds on the number of flags, their masses, any positive
eigenvalues or Delta=D(rho||sigma)-D(P||Q)<infinity. Let
  e=||rho-sqrt(sigma)(L tensor I)sqrt(sigma)||_1.

Theorem. For 0<epsilon,h<1 there is one actual environment-only CPTP
coarsening T, with O(epsilon^(-1) h^(-1)) classical output flags, such
that P_T=P and Q_T=Q, Delta_T<=Delta, and its recomputed ordinary error
obeys
  e_T >= (1-epsilon)e - 18 sqrt(3) h sqrt(Delta).             (1)
The dimension is that of the entire compressed environment. The formal
above-six implication is vacuous in this tracial-Q slice, by the existing
Theory IV Sections 323--324 bound e^2 <= (97/20) Delta < 6 Delta.
Its value here is the general error/loss estimate (1), not a strict seed.

Proof.

1. Genuine entropy pays the transverse reference dispersion.

Define p_i=a_i/w_i and
  d=sum_i w_i[1-2 sqrt(p_i(1-p_i))] in [0,1].
We claim
  Delta >= (ell^2/3)d.                                       (2)
First assume all sigma_i faithful and ell<1. The Gibbs variational
formula with H=(log P-log Q) tensor I gives
  Delta >= -log Z >= 1-Z,
  Z=sum_i Tr exp(log sigma_i+log P-log Q).
Here exact P is the retained datum, so its entropy cancels from the
first inequality. Put u_i=(log(a_i/b_i))/2 and
r=artanh ell. In the qubit basis sigma_i is
w_i exp(u_i Z_qubit)/(2 cosh u_i), while log P-log Q=rX-log cosh r.
The anticommutation of X and Z_qubit gives
  Z=sum_i w_i cosh(sqrt(u_i^2+r^2))/(cosh u_i cosh r).

For every real u,r, compare the power series of cosh(sqrt(u^2+r^2))
and cosh u cosh r. The ratio of their coefficients of u^(2k) r^(2l)
is binom(k+l,k)/binom(2(k+l),2k). It is one if either exponent index
vanishes and at most 1/3 for k,l>=1. For k=l=1 this is 2/6.
Otherwise binom(k+l,k)>=3, and the denominator is at least the
square of the numerator by counting choices taking k elements from
each of two halves of length k+l. Thus
  1-cosh(sqrt(u^2+r^2))/(cosh u cosh r)
     >=(2/3)(1-sech u)(1-sech r).
Use sech u_i=2 sqrt(p_i(1-p_i)) and
1-sech r=1-sqrt(1-ell^2)>=ell^2/2 to prove (2).
Singular references follow by replacing sigma_i by
(1-t)sigma_i+t w_i I/2, t down to zero, with unchanged Q.
Finite divergence forces rho_i to be supported in sigma_i, so
its log terms converge in that step. An ell=1 source follows first
by mixing rho with sigma at any fixed faithful reference. Its
marginal remains in the stated form, and entropy converges as
mixing goes to zero. This proves (2) on the entire stated domain.

2. One coarsening controls the witness and the true recomputation.

For each old flag let
  X_i=rho_i-sqrt(sigma_i)Lsqrt(sigma_i),
and retain one finite label for its trace-norm witness. If X_i is
semidefinite use I or -I accordingly. Otherwise sign X_i=n_i dot
Pauli with real unit n_i. A spherical net of Euclidean radius
sqrt(2 epsilon) has O(epsilon^(-1)) points, by disjoint smaller
spherical caps and a maximal separated set. For an indefinite
qubit matrix, the inequalities and identities
  Tr[(n_b dot Pauli) X_i]=(n_b dot n_i)||X_i||_1
       >=(1-epsilon)||X_i||_1
follow from its Bloch decomposition. Assign old flags to these
witness labels and also to an angle bin for v_i=arcsin(sqrt(p_i))
in [0,pi/2]. Use angle width at most h and split at pi/6,pi/3.
The total number is O(epsilon^(-1) h^(-1)). The instrument reads
the original classical flag and prepares the pair of labels,
an environment-only CPTP map.

Each bin b uses the sums of all input matrices there, and
W_b=sum_{i in b} w_i, p_b=sum_{i in b}w_i p_i/W_b for nonempty bins.
If f(p)=sqrt(p(1-p)), its recomputed return differs from the sum of
old returns only by an off-diagonal matrix of coefficient
ell E_b, where
  E_b=W_b f(p_b)-sum_{i in b}w_i f(p_i)>=0.
This uses the actual Q and L after the map. In particular no
linearity of the square root map under merging is needed.
Summing trace duality over bins in the retained witness directions
gives
  e_T >= (1-epsilon)e -2 ell sum_b E_b.                       (3)

The total sum of E_b is at most d/2 because f(p_b)<=1/2.
For central bins p_i in [1/4,3/4], angular width h implies p-width
at most h since the derivative of sin^2(v) is at most one. Also
|f''(p)|=1/[4(p(1-p))^(3/2)]<=4. Taylor about p_b and summing
then bounds each E_b by 2h^2 W_b. Therefore the central total is at
most min(d/2,2h^2)<=h sqrt(d). For edge bins the angle for p_b
also belongs to the bin and f(sin^2 v)=sin v cos v has derivative
bounded by one. Thus each E_b<=h W_b. The combined edge masses
are at most 8d, since outside the central range
1-2 f(p_i)>=1-sqrt(3)/2>=1/8. Adding gives
  sum_b E_b <= 9 h sqrt(d).
Combine (2) and (3) to prove (1), also when ell=0.
DPI for the physical T preserves the retained marginals and gives
Delta_T<=Delta. Choose positive epsilon,h both proportional to eta
small enough that
(1-epsilon) sqrt(6+eta)-18 sqrt(3) h > sqrt(6+eta/2).
This is possible uniformly for eta in (0,1], for example by the
difference-of-squares identity between the two target roots. The
bound implies positive output error. If Delta_T were zero, the
Petz equality theorem would give zero output error. This proves
the strict comparison and dimension estimate.

3. Exact test of the necessity of the recomputation term.

Take two flags, sigma_1=diag(3/8,1/8), sigma_2=diag(1/8,3/8),
and rho_i=sigma_i+X/8. They are faithful, have Q=I/2 and ell=1/2.
Every old residual equals (2-sqrt(3))X/16, so their sign matrices
are exactly identical and their total error is (2-sqrt(3))/4>0.
Merging the two flags gives one retained qubit and zero recomputed
error, while the sum of the old residuals is nonzero. This disproves
the claim that recomputation commutes with sign-only merging. It
does not obstruct a physical encoder using the reference shape as
in the theorem. The example is a verification of the issue in the
advisory Pro reply, whose assumed equality between new and summed
old return blocks was false.
```

The separate `six-bound.txt` and `two-projections.txt` are not published as novel bounds. Precise antecedents include II §190 (the arbitrary-conditional product separation), XII §§913 and 935 (supported Gibbs gap and nonproduct-cq recomputation obstruction), XVII §1033 and §§1052–1054, and XXIII §§1221–1237. The present whole-environment estimate has its stated tracial-marginal and common commuting-reference restrictions.

## 1240. Provenance and verification boundary

Research author: the independently assigned petz research seat, 12 December 2026. Theory comparisons use immutable `8d87be68f9f2ed17b8799411fafba68c58151c61`. The full supplied proof is retained in the persistent research workspace at `dec12-marginal-and-exact/petz/proof.txt`, SHA-256 `d6e89b123f344cfbff96c3731cd1d5a5332898e5ede86243ba386db63f897fc5`. This is an ordinary analytical Theory result; no Lean/kernel, frozen or full-conjecture acceptance is claimed. The transverse proof is retained at `dec12-marginal-and-exact/petz-transverse/proof.txt`, SHA-256 `38ede13dd31a83689b088371f137b0949e860cfe529857ad654e6ac665c255b7`, approved by `new-audit/audit.txt`.  Independently APPROVED in `petz-second-audit/controlled-species-verdict.txt` (SHA-256 `47b7f25365fee4762626a3f44ac4856731cdb6673980f79a131e756fb8c2c791`), `new-audit/audit.txt` (SHA-256 `cb4cfb652049287a5cafcde2d42e8234ba065759b9b3cd9d694bd73fcf48fe2f`). Existing manuscript and atom bytes are preserved.

## 追加锚（本行以下为增补区）

## 1241. Nonproduct sources in the controlled spectral measurement fibre

This extends §1238's source sector at the actual ordinary Petz loss; the controlled reference and the charged head remain explicit. The notation and complete proof below are supplied by the Petz research author at immutable Theory pin `3472de2ad6214a9a769b006ce3b4c710349bfa9a`. Pinsker, the controlled spectral decoder, and the bounded flag grouping are inherited ingredients. Literature status is `repo-derived` relative to those stated antecedents; no external priority is asserted.

**theorem 1241.1 (exact source-fibre debit and conditional strict-score localization).** In the finite supported qubit setting, let the reference have the controlled species form (2) below and let the actual source satisfy the measured-block condition (7), with matching species masses and arbitrary positive-compatible cross-head/species coherences. With the actual retained $P,Q$ and ordinary return recomputed after the physical environmental channel, the auxiliary controlled source $\rho_0$ satisfies $\chi=D(\rho\Vert\rho_0)=\Delta-\Delta_M$. The decoder reconstructs the actual source within $\sqrt{2\chi}+t\sqrt S$, exactly recovers the reference and genuine return, and has output environment dimension at most $r+K(t)$. Under the explicit entropy budget and small true-loss debit in (16),(18),(19), a supplied score above $6+\eta$ localizes above $6+\eta/2$. With no head, (17) supplies the stated whole-environment budget. The refined head/tail estimate (21a), its small-tail-mass corollary, and the quantified obstruction (23)–(25) have exactly the hypotheses below. No above-six seed is assumed or exhibited.

Proof. Complete author text follows; its own internal numbering is local to this proof.

```text
ORDINARY PETZ LOCALIZATION WITH NONPRODUCT SOURCES IN A CONTROLLED
SPECTRAL MEASUREMENT FIBER
12 December 2026. Ordinary finite-dimensional mathematics.

READ PIN AND THE PREVIOUSLY OPEN INFERENCE

All shared Theory reads were from /Users/macstudio/omega/trureturing-source-
theories at HEAD 3472de2ad6214a9a769b006ce3b4c710349bfa9a, checked before
reading. No repository mutation, Lean, Oracle, or additional agent was used.
The recent prior was read first: XXIII 1221--1240, especially 1238 and
1231--1235, and the author/audit records in dec12-marginal-and-exact.
The older source-coherence statement XVI Proposition 1018.2 was also read.

The new inference is an actual bounded-output CPTP localization theorem
for a larger source sector than XXIII 1238 (the recent controlled-species
delivery referred to as #1299 in the brief). Only the reference and an
auxiliary source have the controlled product form. The actual source may
have arbitrary cross-species/head coherences and arbitrary nonproduct
correlations inside a species, subject to the measured-block condition
(7). Its departure from the auxiliary source has an EXACT entropy debit
chi, including for a coherent reference. The ordinary reference decoder
then has error at most sqrt(2 chi), and chi is part of the TRUE loss,
not a reference eigenvalue floor or an unscaled norm tolerance.

The six-threshold conclusion has an explicit small chi/Delta condition.
An entire environment is compressed when there is no unrepresented head
and the stated retained-entropy/loss ratio is bounded. No above-six seed
is assumed or constructed. The arbitrary coherent-reference/head problem
and unrestricted C(2)=6 remain open. A sharp quantified example below
also shows why chi=o(Delta) cannot simply be inferred for all actual
pairs, even at a fixed faithful reference.

1. CONVENTIONS AND THE PINNED INGREDIENT

All spaces are finite; R=C^2. Logs are natural, ||.||_1 is unhalved, and
all inverse powers and logarithms are supported. For actual normalized
rho,sigma with supp rho contained in supp sigma, set

 P=Tr_E rho, Q=Tr_E sigma>0, L=Q^(-1/2) P Q^(-1/2),
 Y=sqrt(sigma)(L tensor I)sqrt(sigma),
 e=||rho-Y||_1, Delta=D(rho||sigma)-D(P||Q).                 (1)

Only Q is inverted; P and global states may be singular. There is no
uniform positive spectral minimum. If Q has rank one, the joint states
live on that retained line, P=Q, Y=sigma, and e^2<=2 Delta; such inputs
are irrelevant to a strict score above six.

The following is the pinned XXIII 1238 Theorem A and its proof, used
as an ingredient, not claimed anew. Suppose

 rho_0=A_h direct-sum direct-sum_j theta_j W_j(a_j tensor tau_j)W_j*,
 sigma=B_h direct-sum direct-sum_j theta_j W_j(b_j tensor tau_j)W_j*,
 W_j=F_j tensor I+G_j tensor V_j, F_j+G_j=I_R,             (2)

where F_j,G_j are rank-one orthogonal projections, V_j is unitary,
tau_j,a_j,b_j are densities, D(a_j||b_j)<infinity, theta_j>0,
Theta=sum theta_j<=1, Tr A_h=Tr B_h=1-Theta. Put r=dim E_h and

 S=sum_j theta_j D(a_j||b_j).

For 0<t<=1 define

 d(t)=1/(1+exp(256/t^2)),
 H(t)=1+(ceil(128 sqrt(3)/t^2)+1)^3,
 J(t)=(ceil(12 sqrt(3)/(t d(t)))+1)^3,
 K(t)=1+H(t)J(t).                                         (3)

There is ONE environmental CPTP encoder C=id_R tensor T with output
environment dimension at most r+K(t), and a common completed JOINT
CPTP decoder D, such that the actual recomputed return Y_C satisfies

 D(C sigma)=sigma, D(Y_C)=Y,
 ||rho_0-D(C rho_0)||_1<=t sqrt(S),
 0<=Delta_C<=Delta_0,
 ||C rho_0-Y_C||_1>=||rho_0-Y||_1-t sqrt(S).                (4)

Here P,Q,L in (4) are those of rho_0,sigma, and
Delta_0=D(rho_0||sigma)-D(P||Q). The encoder is the controlled spectral
measurement, followed by deterministic flag grouping, retaining the
actual head. It discards all cross-summand operators.

Two exact facts from the pinned proof matter. If
V_j=sum_l z_jl Pi_jl, set w_jl=Tr tau_j Pi_jl and
U_jl=F_j+z_jl G_j. The spectral output blocks of (2) are
theta_j w_jl U_jl a_j U_jl* and theta_j w_jl U_jl b_j U_jl*.
The spectral decoder on a flag X_jl prepares

 W_j[U_jl* X_jl U_jl tensor
       sqrt(tau_j)Pi_jl sqrt(tau_j)/w_jl]W_j*.             (5)

It recovers rho_0,sigma and the genuinely recomputed spectral return
exactly, for arbitrary L, with no likelihood/control alignment. It also
preserves the joint relative entropy of rho_0,sigma exactly. Zero w
outcomes have zero actual matrices and can be assigned to another flag.

In grouping qubit reference flags b_i with weights p_i, b_G is their
weighted mean. The decoder branches are sqrt(p_i/p_G) B_i, with
B_i=sqrt(b_i)b_G^(-1/2); a reset on the orthogonal support completes a
CPTP map. For EVERY positive L,

 B_i sqrt(b_G)Lsqrt(b_G)B_i*=sqrt(b_i)Lsqrt(b_i).            (6)

Thus reverse recovery is exact even when forward return transport fails.
The flag count (3) and source error in (4) use the pinned sharp qubit
reference Pinsker constant
 D(a||b)>=log((1-s)/s)/(4(1-2s)) ||a-b||_1^2,
 s=lambda_min(b), with continuous value 1/2 at s=1/2.
It puts all nearly pure references into one group, then groups regular
reference Bloch vectors and source differences at scale sqrt(S).
This gives the finite cap without a source entropy ceiling, species
count, phase count, spectral floor, or a bound on ||L||. For completeness,
the sharp constant follows by convexity of f(sqrt(v)), where
f(z)=((1+z)log(1+z)+(1-z)log(1-z))/2: its derivative in v is
atanh(sqrt(v))/(2sqrt(v)), an increasing function. Its tangent at
(1-2s)^2 is exactly the displayed inequality. For pure b, finite
entropy forces a=b. We use this established grouping with its actual
source-entropy S; we do not replace S by Delta without a proof below.

2. THE LARGER SOURCE SECTOR

Fix the actual reference sigma in (2). The actual source rho is NOT
required to reduce on E=E_h direct-sum direct-sum_j E_j. Assume its
diagonal head block is A_h, its diagonal j block has trace theta_j,
and write that block as theta_j W_j x_j W_j*, where x_j is ANY density
on R tensor E_j. Across these blocks rho can have arbitrary entries
consistent with positivity and its supported finite entropy.

The only within-species source condition is that there is a qubit
density a_j with, for every spectral projector of V_j,

 Tr_E[(I tensor Pi_jl)x_j(I tensor Pi_jl)]=w_jl a_j.
                                                               (7)

No product assumption on x_j is made. Summing (7) gives Tr_E x_j=a_j.
No condition Tr_R x_j=tau_j is imposed: that environmental marginal
may differ coherently from tau_j. Degenerate phase spaces may contain
arbitrary correlations that their trace in (7) does not see. There
is no bound on their dimension. Source coherences between species and
the head are not constrained separately.

Define rho_0 by (2) using these a_j and the actual A_h. Define

 chi=D(rho||rho_0).                                        (8)

It is finite under the stated assumptions, as proved below. This is an
actual, computable entropy charge, not a presumed approximation error.

THEOREM 1 (exact debit and source reconstruction).
For EVERY such actual pair, at its true P,Q,L, and EVERY 0<t<=1, the
same physical encoder and decoder supplied by (3)--(6) obey

 C rho=C rho_0, P_0=P, Q_C=Q, P_C=P,
 D(C sigma)=sigma, D(Y_C)=Y,
 Delta_0=Delta-chi>=0,
 0<=Delta_C<=Delta-chi,
 ||rho-D(C rho)||_1<=sqrt(2 chi)+t sqrt(S),
 e_C>=e-sqrt(2 chi)-t sqrt(S),
 dim E'<=r+K(t).                                          (9)

All Y_C and Delta_C are recomputed from C rho,C sigma. In particular
Delta-chi is the loss immediately after the controlled spectral
measurement; chi is EXACTLY its entropy debit for the actual pair.
The reconstruction decoder is a proof device acting jointly on R,E';
the encoder acts on E alone and identically on the two labels.

More explicitly, let P_split be the environmental pinching into the
head and species and put nu_j=Tr_R x_j. Then

 chi=D(rho||P_split rho)
       +sum_j theta_j [ I(R:E)_(x_j)+D(nu_j||tau_j) ],     (10)

where I(R:E)_x=D(x||x_R tensor x_E). Every term is nonnegative. Thus
(9) quantifies both cross-head/species coherence and non-controlled
within-species residual at the true physical loss scale.

PROOF.
First consider supports. Finite D(rho||sigma) implies supported head
and species blocks. In the controlled coordinates x_j is supported
on supp b_j tensor supp tau_j, hence a_j is supported on b_j and
D(a_j||b_j)<infinity. Positivity of any bipartite density confines it
to the tensor product of its marginal supports: if a vector is in
the kernel of a marginal, the corresponding positive diagonal
compression has zero trace, so its square-root rows and columns
vanish. Consequently
 supp x_j subset supp a_j tensor supp nu_j
          subset supp a_j tensor supp tau_j.
Pinching also gives supp rho subset supp(P_split rho); for example
rho<=m P_split rho for m nonzero summands. Hence supp rho subset
supp rho_0. Every relative entropy below is finite on its support.

In controlled coordinates,
 log(a_j tensor tau_j)-log(b_j tensor tau_j)
      =(log a_j-log b_j) tensor I
on the source support. Trace pairing this expression against x_j
depends only on Tr_E x_j=a_j. On the head rho_0 equals the actual
source block. Cross-summand entries do not pair with block-diagonal
logarithms. Therefore direct subtraction gives the EXACT identity

 D(rho||sigma)-D(rho||rho_0)=D(rho_0||sigma).              (11)

No theta_j logarithm is missing: both logs in each subtraction have
the same theta_j. The head term is exactly D(A_h||B_h).

The same trace argument with P_split rho in place of sigma gives
 D(rho||rho_0)=D(rho||P_split rho)
                 +sum_j theta_j D(x_j||a_j tensor tau_j).
The ordinary product-reference entropy identity gives
 D(x_j||a_j tensor tau_j)=I(R:E)_(x_j)+D(nu_j||tau_j),
proving (10), including singular marginal supports.

Let M be the controlled spectral measurement, preserving the head,
and tracing each Pi_jl subspace into its flag. W_j acts on that
subspace as U_jl tensor I. Condition (7) consequently gives

 (M rho)_jl=theta_j w_jl U_jl a_j U_jl*=(M rho_0)_jl.     (12)

Both sources have the same head output, and all cross-head/species
entries are discarded. Thus M rho=M rho_0. Since environmental
channels preserve retained partial traces on EVERY input, P_0=P.
The actual likelihood and actual input benchmark are therefore the
same for rho and rho_0. Entropy preservation for the controlled pair
in (2) and (11) imply

 D(M rho||M sigma)=D(rho_0||sigma),
 Delta_M=Delta-chi.                                     (13)

Full-output DPI gives Delta_M>=0. Grouping the measured flags yields
C rho=C rho_0, and DPI gives 0<=Delta_C<=Delta_M.

The reference and genuine return identities in (9) are (5),(6);
they depend on sigma and the ACTUAL L and are unaffected by changing
the source inside the fiber (12). Natural-log Pinsker applied to the
normalized actual rho,rho_0 gives ||rho-rho_0||_1<=sqrt(2 chi).
Use (4), C rho=C rho_0, and the trace triangle inequality to obtain
 ||rho-D(C rho)||_1<=sqrt(2 chi)+t sqrt(S).
Finally, because D is CPTP and D(Y_C)=Y,
 e<=||rho-D(C rho)||_1+||D(C rho)-D(Y_C)||_1
   <=sqrt(2 chi)+t sqrt(S)+e_C.
This proves all of (9). No identity C(Y)=Y_C was used. END PROOF.

3. THE TRUE ENTROPY BUDGET AND STRICT-SCORE LOCALIZATION

Two alternative physical budgets suffice; neither is assumed for
arbitrary inputs outside this sector.

(A) Equal aggregate retained tails. If

 sum_j theta_j Tr_E W_j(a_j tensor tau_j)W_j*
   =sum_j theta_j Tr_E W_j(b_j tensor tau_j)W_j*=R_t,     (14)

then S<=Delta-chi. Indeed erase the whole tail to one flag, keeping
the head. For rho_0,sigma the output is A_h direct-sum R_t,
B_h direct-sum R_t, at the same ACTUAL P,Q. Its loss Delta_er>=0
by DPI, and direct-sum logarithms give

 Delta=chi+S+Delta_er.                                   (15)

The actual rho has the same erased output by (12), so Delta_er is
also its actual erased loss. This pays S with genuine loss, without
using a head-only DPI statement at the wrong marginal.

(B) A supplied entropy ratio. More generally assume, for a specified
B>=1,

 S<=B Delta.                                             (16)

If there is NO unrepresented head (r=0), this follows from the
actual retained condition

 D(P||Q)<=(B-1)Delta,                                     (17)

because D(rho_0||sigma)=S=Delta-chi+D(P||Q)<=Delta+D(P||Q).
Thus the entire-environment conclusion uses the same actual retained-
entropy/true-loss ratio as the old controlled theorem. Case (A) uses B=1.

THEOREM 2 (uniform strict-score preservation in the larger sector).
Fix eta>0, B>=1, and put

 g_eta=sqrt(6+eta)-sqrt(6+eta/2),
 t_eta,B=min(1,g_eta/(4 sqrt(B))),
 c_eta=min(1/2,g_eta^2/8).                                (18)

EVERY actual pair of Theorem 1 satisfying (16),

 0<Delta<infinity, e^2>(6+eta)Delta, chi<=c_eta Delta      (19)

has ONE environmental CPTP output with

 0<Delta_C<=Delta-chi,
 e_C^2>(6+eta/2)Delta_C,
 dim E'<=r+K(t_eta,B), P_C=P, Q_C=Q.                     (20)

For r=0 and (17), this is a cap on the ENTIRE original environment,
independent of its dimension, all phase/species counts, Delta and
every positive reference eigenvalue. The actual source need not
have ANY controlled product representation. With r>0 its full
unrepresented head dimension is still charged.

PROOF.
Equations (16),(18),(19) imply
 sqrt(2 chi)<=g_eta sqrt(Delta)/2,
 t_eta,B sqrt(S)<=g_eta sqrt(Delta)/4.
Theorem 1 yields
 e_C>(sqrt(6+eta)-3g_eta/4)sqrt(Delta)
     >sqrt(6+eta/2)sqrt(Delta).
If Delta_C=0, supported equality in relative-entropy DPI gives the
ordinary Petz equality C rho=Y_C, contrary to this positive residual.
Thus Delta_C>0; Delta_C<=Delta gives (20). END PROOF.

There is also an exact, less conservative debit test. Under the
STRONGER budget S<=B(Delta-chi), which includes case (A), for a fixed
pair, t and x=chi/Delta<1, Theorem 1 preserves the target threshold
whenever

 sqrt(2x)+(t sqrt(B)+sqrt(6+eta/2))sqrt(1-x)
       <=sqrt(6+eta).                                    (21)

The strict input makes the output conclusion strict even at equality
in (21). In any strict input under consideration x<1 automatically:
if x=1 then Delta_M=0, M rho=Y_M and the exact decoder gives
rho_0=Y, whence e<=sqrt(2 chi)=sqrt(2 Delta), a contradiction.

For fixed B and eta down to zero, c_eta is of order eta^2 and
log K(t_eta,B)=O(B eta^(-2)+log(B/eta)). The numerical constants
are deliberately conservative. Crucially the hypothesis is a fixed
fraction of TRUE loss, rather than chi small in absolute terms.

Under this stronger budget, without the small-chi hypothesis there is
a weaker uniform conclusion: for ANY k>=0 and eta>0, an input score
above k+2+eta transfers to
a score above k+eta/2, using
 t=min(1,(sqrt(k+eta)-sqrt(k+eta/2))/(2 sqrt(B))).
Indeed Cauchy--Schwarz bounds the right side of
 sqrt(2 chi)+(t sqrt(B)+sqrt(k+eta/2))sqrt(Delta-chi)
by sqrt(2+(t sqrt(B)+sqrt(k+eta/2))^2)sqrt(Delta), strictly below
sqrt(k+2+eta)sqrt(Delta). This observation does not remove the two
units required by the present source-reconstruction argument at an
arbitrary debit fraction, and does not settle the six threshold.

There is a useful stronger mass estimate, with a separate accounting
of cross-HEAD coherence. Let P_ht pinch only the head versus the
entire tail, keeping all coherences BETWEEN tail species. Write
A_t for the actual source tail block, A_t0 for the auxiliary source
tail, and define

 chi_h=D(rho||P_ht rho), chi_t=D(A_t||A_t0).

The support and logarithm arguments above give chi=chi_h+chi_t.
Both A_t,A_t0 have trace Theta. Pinsker first on rho,P_ht rho,
then on A_t/Theta,A_t0/Theta, proves the REFINED estimate

 ||rho-D(C rho)||_1
   <=sqrt(2 chi_h)+sqrt(2 Theta chi_t)+t sqrt(S).          (21a)

If Theta=0 the tail contribution is zero. This estimate uses the
actual entropy of source coherences across the head, while only the
remaining within-tail debit pays the small tail-mass factor.

COROLLARY 3 (small tail mass without a small within-tail debit).
Fix eta,B and t_eta,B,c_eta as in (18). Under (16), suppose the source
reduces across head/tail, but allow arbitrary correlations and
cross-species coherences INSIDE the tail as in Theorem 1. If
Theta<=c_eta, EVERY supplied actual input with score above 6+eta
has the output (20), with no additional bound on chi/Delta.

Indeed chi_h=0 and chi_t=chi<=Delta, so the first two terms in
(21a) are at most sqrt(2 Theta Delta)<=g_eta sqrt(Delta)/2.
The source-grouping error is at most g_eta sqrt(Delta)/4, and
the proof of Theorem 2 applies verbatim. This extends the small-
source-tail-mass mechanism of XXIII 1224 to the present coherent,
potentially environment-irreducible REFERENCE tails. Its source
coherence coefficient is sqrt(2 Theta), rather than 2 sqrt(2 Theta)
from comparing both endpoints of a pinched virtual residual: here
the actual encoder kills the residual and a common decoder recovers
the genuine reference and return exactly. This comparison is only
under the present measurement-fiber hypotheses.

4. STRICT INCLUSION AND A PHYSICAL NONCOMMUTING FIXTURE

Here is a faithful example in the larger sector whose source is not
of the old controlled product form within its specified tail. Let
one arbitrary head have environmental dimension one, and one tail
have dimension two, with theta=2/5. On the tail put

 F=|0><0|, G=|1><1|, V=Z, W=diag(I_2,Z),
 tau=(I+X/2)/2, a=diag(3/5,2/5),
 b=[[3/5,1/10+i/20],[1/10-i/20,2/5]],
 x=a tensor tau+(1/100) Z tensor X.                      (22)

x is positive: its eigenvalues are 46/100,29/100,14/100,11/100.
Its retained marginal is a and its phase-diagonal blocks are a/2,
so (7) holds with w_0=w_1=1/2. It is not a product. More strongly,
its spectrum is NOT that of ANY two-qubit product density: ordered
product eigenvalues necessarily satisfy lambda_1 lambda_4=
lambda_2 lambda_3, whereas 46*11 !=29*14. Thus W x W* cannot be
W'(a' tensor tau')W'* for any unitary W', even without the old
controlled restriction, on this tail.

The reference tail is genuinely coherent. Its retained blocks include
positive multiples of tau and a nonzero multiple of tau Z. Any
environmental projection commuting with tau has its eigenspaces in
the X basis. Neither nontrivial such projection commutes with tau Z,
because X anticommutes with Z and tau is invertible. Thus no nontrivial
environmental projection reduces this tail reference. Thus refining
this tail into smaller common reducing species does not recover the
old source-product hypothesis either.

Use head blocks
 A_h=(3/5)(I+(1/5)X+(1/10)Y-(1/10)Z)/2,
 B_h=(3/5)(I-(1/10)X+(3/20)Y+(1/4)Z)/2.
The aggregate retained tail source/reference matrices both equal
theta a; (14) holds. The full retained P,Q do not commute. Arbitrary
sufficiently small source coherences between the head and tail can
be added: they do not change the diagonal blocks, (7), P, or Q;
faithfulness is preserved by a small operator-norm perturbation.

This example can obey ANY prescribed positive upper bound on chi/Delta
while retaining its nonproduct source and the same genuine noncommuting
retained pair. Replace 1/100 in (22) by epsilon>0 and scale the added
head/tail coherence to zero with epsilon. For 0<epsilon<1/40 the ordered
tail eigenvalues are 9/20+epsilon,3/10-epsilon,3/20-epsilon,1/10+epsilon;
their extreme-product minus middle-product is exactly epsilon. Thus
the source remains outside the product spectrum class for every such
epsilon. Entropy continuity at these faithful fixed reference states
gives chi->0 and Delta->Delta_0>0. This is a nonempty small-debit sector,
not an assertion that any member is a strict above-six seed.

This verifies nonempty genuinely coherent-reference/nonproduct-source
scope, not a strict seed. The companion check.py checks this example
with a nonzero head/tail source coherence and the actual return and
entropy identities. It does not enumerate the enormous cap (3),
and its finite numerics are not a substitute for the proof.

5. A SHARP QUANTIFIED LIMIT ON AUTOMATIC COHERENCE PAYMENT

The small-debit hypothesis is substantive. There is no uniform
o(sqrt(Delta)) estimate for the non-controlled source residual over
all actual supported pairs, even inside the measurement fibers here,
with fixed dimension and fixed faithful sigma. This obstruction is
to that inference, NOT to all environmental compressors or to strict
above-six localization.

Precisely, for EVERY u in [0,1] and EVERY 0<t<1 on two qubits take

 sigma=I_4/4,
 rho_(t,u)=[I_4+t(sqrt(1-u) Z_R tensor Z_E
                       +sqrt(u) I_R tensor X_E)]/4,       (23)
 rho_0=[I_4+t sqrt(1-u) Z_R tensor Z_E]/4.

The two Hermitian summands in parentheses anticommute and their
squared sum is I. Hence rho is faithful with eigenvalues (1+t)/4,
(1-t)/4, each twice; its retained P=Q=I_2/2, its actual ordinary
return is sigma and e=t. Pinching the environment in the Z basis
gives rho_0. This is a two-species instance of (7), each species of
environmental dimension one, matching masses 1/2, with no head.
Define f(t)=((1+t)log(1+t)+(1-t)log(1-t))/2. Exactly,

 Delta=f(t), S=f(t sqrt(1-u)),
 chi=f(t)-f(t sqrt(1-u)),
 ||rho-rho_0||_1=t sqrt(u).                               (24)

Since f(t)=t^2/2+O(t^4), for EVERY fixed u,

 Delta ->0, chi/Delta ->u,
 ||rho-rho_0||_1^2/Delta ->2u as t down to zero.           (25)

For u=1, chi=Delta and ||rho-rho_0||_1/sqrt(chi)->sqrt(2).
Consequently for EVERY c<sqrt(2) and EVERY delta>0 there is such a
faithful pair with 0<Delta<delta and source reconstruction residual
greater than c sqrt(chi). No nonnegative function omega with
lim_(s down to zero) omega(s)=0 can bound that residual by
omega(Delta)sqrt(Delta) on all these pairs. Any desired asymptotic
debit fraction u is attained at the same fixed reference. Their
scores tend to TWO; this is expressly not a strict-score no-go or
an above-six seed. Nor does it claim sharpness of the combined
triangle inequality or of the fraction chosen in (18).

6. WHAT IS INHERITED AND WHAT REMAINS OPEN

XXIII 1238 supplies the sharp qubit reference Pinsker estimate,
count-free matched-weight grouping, arbitrary-L exact reverse return
decoder, controlled spectral decoder, and entropy budgets for the
controlled auxiliary source. Those results are reused, not rebranded.
XVI 1018.2 already gives environmental pinching, its Pythagorean
coherence debit and the square-root strict-score test when the
REFERENCE reduces in that partition; its smaller witness is a
reweighted pair, not a bounded-output channel on the original pair.
XXIII 1224 similarly pays source coherence at retained-diagonal
reference. XXIII 1231--1235 supply different coherent-reference
simulation bounds and critical-experiment obstructions with scores
tending to zero; they do not give the present measurement-fiber debit.

The new step is (11)--(13): product conditional logarithms and (7)
identify the TRUE measurement debit with D(rho||rho_0) even though
the reference may be environment-irreducible inside every species
and the actual source is nonproduct there. This permits the pinned
exact decoder and bounded-output grouping to act on the ACTUAL
source, with (9),(10),(20) and all dimensions charged. The prior
source product hypothesis and exclusion of cross-species source
coherence are removed under the displayed entropy-fraction condition.

No assertion is made that every strict input satisfies (7), admits a
controlled reference, has bounded r, obeys (16)/(17), or has small
chi/Delta. The example (23) disproves the last inference for general
pairs, but says nothing against it on an as-yet-uncharacterized
strict-score class. An arbitrary reference perturbation or an
arbitrary coherent head is not compressed by this proof. The full
XXII Open hypothesis 1183.1 and Base Open Problem 8.1 remain open.

The completed finite replay passed 112 checks at 90 decimal digits,
including the exact rational spectrum, (10)--(13), a nonzero source
cross-head block, noncommuting actual P,Q, common reverse decoding of
the genuine return, the true erased loss budget, and the sharp debit
fraction family. Its fixture has Delta approximately 0.03784222661,
chi approximately 0.0004543573571 and score approximately 1.62043.
The forward-return drift is approximately 0.01045642363, so reverse
recovery has not silently been replaced by forward transport.

This delivery is a scoped analytical proposal for proof review. It
does not claim independent audit, Lean/kernel verification, official
acceptance, or worldwide novelty. Persistent proof and finite check
are kept in this own research directory; no worktree, build cache,
download, or disposable source tree was created.
```

## 1242. Attribution, independent review and the remaining scope

The exact author manuscript and numerical companion are retained in the persistent `dec12-private-heat-and-recovery/petz` research directory. Publication-seat execution of the companion passed 112 checks at 90 decimal digits, with a genuinely noncommuting retained pair, nonzero cross-head source coherence and nonproduct tail spectrum. Its source score is about 1.62043, so this is an identity fixture rather than a strict seed. Finite checks supplement the analytical proof and do not enumerate the enormous output cap.

The measured-block fibre condition, controlled reference, entropy budget, small $\chi/\Delta$ requirement for the general near-six transfer, and head dimension $r$ must all be retained. The alternative small-tail-mass conclusion requires source reduction across head versus tail. Arbitrary coherent-reference/head localization, an above-six seed and unrestricted $C(2)=6$ remain open. This is ordinary analytical publication, with no Lean/kernel or frozen acceptance. Formalization targets are additive to [Requests #1751](https://github.com/the-omega-institute/trureturing-requests/issues/1751).

Author/replay input `proof.txt`: SHA-256 `b2bc1ba94d072a5bef0d34a32e8ca4dd729dc8b4c92ef6006806a2dbfe97ae5d`.

Author/replay input `check.py`: SHA-256 `aafd6f5ef427dd1099489bfd74d7e5ed89bfbbeb31364a90b68beb427e6e95fb`.

Author/replay input `petz-check.json`: SHA-256 `1fc7741f5307825c6a9d398c54f9a8abcfe8bcad9de4932bd54d86a2e077328a`.

Independent ordinary-mathematical audit `other-audit/petz-audit.txt`: SHA-256 `a3529af7d4ff6db420e695bb9606192ce898c0962c95f7aab841009d484b4706`. The audit approves its stated conditional scope and requires preservation of the displayed hypotheses.

## 追加锚（本行以下为增补区）

## 1243. Unmatched qubit flags with a universal entropy-relative count

This batch extends §§1238 and 1241–1242, the latter accepted in [Theory #1304](https://github.com/the-omega-institute/trureturing-source-theories/pull/1304). IV §§296–299 already supply unequal conditional masses at equal retained marginals, scalar near-pure partitions, four-real-coordinate signed partitions and the actual supported decoder. VI Proposition 486.2 supplies general supported reverse recovery and the zero-loss equality endpoint; VI §525 supplies unequal-mass erasure accounting. XVIII Theorem 1076.1 and XXIII §1238 supply the coherent spectral decoder and genuine-return identities. These antecedents are reused explicitly. The extension here uses generalized block entropy for unmatched flags and arbitrary actual sources at product-block references, together with the separately specified weighted coherent measurement fibre.

All carriers are finite, $R=\mathbb C^2$, logarithms are natural, and $\|\cdot\|_1$ is the full, unhalved trace norm. Powers and logarithms are supported. For positive supported $X,Z$, put $D(X\Vert Z)=\operatorname{Tr}X(\log X-\log Z)$ and

$$
H(X\Vert Z)=D(X\Vert Z)-\operatorname{Tr}X+\operatorname{Tr}Z,
\qquad g(v)=v\log v-v+1,\quad g(0)=1.
\tag{1243.1}
$$

For $x=\operatorname{Tr}X$, $z=\operatorname{Tr}Z>0$, this is $z g(x/z)+xD(X/x\Vert Z/z)\ge0$, with the second term zero at $x=0$. Set $D(0\Vert Z)=0$, $H(0\Vert Z)=z$ and $H(0\Vert0)=0$. Supportedness forces $Z=0\Rightarrow X=0$. Ordinary $D$ of unequal-trace blocks can be negative; it is never used as a nonnegative head charge.

For $0<t\le1$ and a supplied $0\le S_{\max}<\infty$, define the following sufficient count for this batch:

$$
\begin{aligned}
R_0&=\exp(2+16\sqrt{S_{\max}}/t),& M_0&=64R_0/t,& d_0&=(1+\exp(1024/t^2))^{-1},\\
N_s&=\lceil32M_0/t\rceil+1,&
N_x&=(\lceil16\sqrt3 M_0/t\rceil+1)^4,&
N_b&=(\lceil12\sqrt3 M_0/(t d_0)\rceil+1)^3,\\
K(t,S_{\max})&=2+N_s+N_bN_x,&
\widehat K(t)&=K(t,4/t^2).
\end{aligned}
\tag{1243.2}
$$

**theorem 1243.1 (unmatched supported flags, uniformly in entropy).** Let $B_i=q_i b_i$, $q_i>0$, be positive qubit blocks with density conditionals $b_i$, and let $A_i=p_i\alpha_i$ be positive blocks supported on $B_i$, where $p_i=\operatorname{Tr}A_i\ge0$ and $\alpha_i$ is a density when $p_i>0$. Assume separately $\sum_i p_i\le1$ and $\sum_i q_i\le1$, allowing unequal sums and zero $p_i$; at $p_i=0$ set $\alpha_i=b_i$. Write

$$
r_i=p_i/q_i,\qquad
S=\sum_i H(A_i\Vert B_i)
 =\sum_i q_i[g(r_i)+r_iD(\alpha_i\Vert b_i)].
\tag{1243.3}
$$

For every $0<t\le1$ there is a deterministic grouping into $k\le\widehat K(t)$ nonempty flags and one completed joint CPTP decoder $J$, independent of the multiplier, such that with the actual sums $A_g=\sum_{i\in g}A_i$, $B_g=\sum_{i\in g}B_i$,

$$
\begin{aligned}
\left\|\bigoplus_i A_i-J\left(\bigoplus_g A_g\right)\right\|_1&\le t\sqrt S,\\
J\left(\bigoplus_g B_g\right)&=\bigoplus_i B_i,\\
J\left(\bigoplus_g\sqrt{B_g}L\sqrt{B_g}\right)
 &=\bigoplus_i\sqrt{B_i}L\sqrt{B_i}\quad\text{for every }L\succeq0.
\end{aligned}
\tag{1243.4}
$$

The encoder is environmental, with Kraus matrices $|g(i)\rangle\langle i|$; the decoder may act jointly on the retained qubit and flag. No entropy ceiling, lower mass bound, reference spectral floor, likelihood norm bound or original flag-count bound is assumed. If $S\le S_{\max}$ is supplied, $K(t,S_{\max})$ is also a valid bound. A zero tail is omitted.

Proof. For a nonempty group put $q_g=\sum_{i\in g}q_i$, $b_g=B_g/q_g$ and $\Pi_g=\operatorname{supp}B_g$. The supported branches are

$$
K_i=\sqrt{B_i}B_g^{-1/2}=\sqrt{q_i/q_g}\,C_i,
\qquad C_i=\sqrt{b_i}b_g^{-1/2}.
\tag{1243.5}
$$

Positivity gives $\operatorname{supp}A_i,\operatorname{supp}B_i\subseteq\Pi_g$. Thus $\sum_{i\in g}K_i^*K_i=\Pi_g$ and $K_iB_gK_i^*=B_i$. Measure the input group, apply these branches into the original flags, discard flag coherences, and add the CP reset $\sum_g\operatorname{Tr}((I-\Pi_g)X_{gg})\omega$ for one fixed output density $\omega$. This is one CPTP map on the entire input algebra; the reset vanishes on the actual blocks and benchmarks. For every $L\succeq0$,

$$
K_i\sqrt{B_g}L\sqrt{B_g}K_i^*
 =\sqrt{B_i}\Pi_g L\Pi_g\sqrt{B_i}
 =\sqrt{B_i}L\sqrt{B_i}.
\tag{1243.6}
$$

Neither commutation with $L$ nor invertibility of $b_i$ is required. These exact identities hold for every partition. They assert reverse recovery of the recomputed benchmark; grouping need not transport the old benchmark forward.

Set $d_i=A_i/q_i-b_i=(r_i-1)b_i+r_i(\alpha_i-b_i)$ and $d_g=\sum_{i\in g}(q_i/q_g)d_i$. The exact source error of a group is

$$
E_g=\sum_{i\in g}q_i\|d_i-C_id_gC_i^*\|_1.
\tag{1243.7}
$$

For supported Hermitian $Z$, contraction of the completed channel gives $\sum_{i\in g}q_i\|C_iZC_i^*\|_1\le q_g\|Z\|_1$. Consequently $E_g\le2\sum_{i\in g}q_i\|d_i\|_1$. More generally, if supported Hermitian surrogates $z_i$ satisfy $C_i z_g C_i^*=z_i$ for their weighted mean $z_g$, then

$$
E_g\le2\sum_{i\in g}q_i\|d_i-z_i\|_1.
\tag{1243.8}
$$

This uses contraction of the full branch channel, without assuming that individual $C_i$ contract. If $S=0$, nonnegativity in (1243.3) forces $A_i=B_i$ for every flag; one group suffices. Suppose next $0<S\le S_{\max}$ and use (1243.2).

Put every $r_i>R_0$ into one group. Since $g(r)\ge r(\log R_0-1)$ and $\|d_i\|_1\le r_i+1\le2r_i$ there,

$$
E_{\rm high}\le\frac{4S}{\log R_0-1}\le\frac t4\sqrt S.
\tag{1243.9}
$$

For $0\le r\le R_0$, integration of $g''(r)=1/r\ge1/R_0$, continued at zero, gives $(r-1)^2\le2R_0g(r)$. Density Pinsker then gives

$$
\|d_i\|_1^2\le4R_0[g(r_i)+r_iD(\alpha_i\Vert b_i)],
\qquad \sum_{r_i\le R_0}q_i\|d_i\|_1^2\le8R_0S.
\tag{1243.10}
$$

Put the remaining indices with $\|d_i\|_1>M_0\sqrt S$ into a second group. Its error is at most $16R_0\sqrt S/M_0=(t/4)\sqrt S$. Both exceptional groups may contain arbitrary reference types. Every surviving index has $\|d_i\|_1\le M_0\sqrt S$.

For a qubit reference with eigenvalues $1-s,s$, $0<s\le1/2$, use the finite sharp bound from §1238:

$$
D(\alpha\Vert b)\ge c(s)\|\alpha-b\|_1^2,
\qquad c(s)=\frac{\log((1-s)/s)}{4(1-2s)},\quad c(1/2)=1/2.
\tag{1243.11}
$$

For completeness, write $b=(I+u n\cdot\sigma)/2$, $u=1-2s$, $\alpha=(I+x\cdot\sigma)/2$, and $f(z)=((1+z)\log(1+z)+(1-z)\log(1-z))/2$. Then $D=f(|x|)-f(u)-\operatorname{atanh}(u)(n\cdot x-u)$ and $\|\alpha-b\|_1^2=|x-un|^2$. Convexity of $v\mapsto f(\sqrt v)$ follows because its derivative $\operatorname{atanh}(\sqrt v)/(2\sqrt v)$ is increasing, by the positive power series for $\operatorname{atanh}(z)/z$. Its tangent at $u^2$ proves (1243.11), with $u=0$ obtained by continuity. At $s=0$ finite supported density entropy forces $\alpha=b$.

For surviving near-pure indices $\lambda_{\min}(b_i)\le d_0$, (1243.11) gives coefficient at least $A_0=256/t^2$. Put $h_i=r_i(\alpha_i-b_i)$ and $u_i=(r_i-1)/\sqrt S$. Trace duality gives $|u_i|\le M_0$, and Cauchy–Schwarz with the actual source masses gives

$$
\sum_{\rm near}q_i\|h_i\|_1
 =\sum_{\rm near}p_i\|\alpha_i-b_i\|_1
 \le\sqrt{\frac{(\sum_{\rm near}p_i)(\sum_{\rm near}p_iD(\alpha_i\Vert b_i))}{A_0}}
 \le\sqrt{S/A_0}.
\tag{1243.12}
$$

Partition $[-M_0,M_0]$ into intervals of width at most $t/16$, assigning endpoints once. There are at most $N_s$ intervals. Group by $u_i$ alone, choose one $u_*$ in each nonempty interval, and use $z_i=\sqrt S u_* b_i$. Its weighted mean is $\sqrt S u_*b_g$, reproduced exactly by (1243.5). Equation (1243.8) bounds the near error by $2\sqrt{S/A_0}+2(t/16)\sqrt S\sum_{\rm near}q_i\le(t/4)\sqrt S$. The scalar term $(r_i-1)b_i$ has been retained, even for differently oriented rank-one references; discarding the entire near-pure deviation would be invalid.

For regular references $b_i>d_0I$, partition their Bloch vectors in $[-1,1]^3$ into cubes of side $2h_0/\sqrt3$, where $h_0=t d_0/(12M_0)$. There are at most $N_b$ cells of operator-norm diameter $h_0$. Any refined group's actual mean satisfies $b_g\ge d_0I$ and $\|b_i-b_g\|_{\rm op}\le h_0$. For $X,Z\ge d_0I$, the Sylvester equation for $\sqrt X-\sqrt Z$ has integral solution $\int_0^\infty e^{-v\sqrt X}(X-Z)e^{-v\sqrt Z}\,dv$. Hence

$$
\|\sqrt X-\sqrt Z\|_{\rm op}\le\frac{\|X-Z\|_{\rm op}}{2\sqrt{d_0}},
\quad \|C_i-I\|_{\rm op}\le v_0:=\frac{h_0}{2d_0}=\frac{t}{24M_0},
\quad \|C_id_gC_i^*-d_g\|_1\le(2v_0+v_0^2)\|d_g\|_1.
\tag{1243.13}
$$

Write $x_i=d_i/\sqrt S=(x_{i0}I+\sum_{a=1}^3x_{ia}\sigma_a)/2$. Each of the four real coordinates has magnitude at most $M_0$; its trace norm is $\max(|x_{i0}|,\sqrt{x_{i1}^2+x_{i2}^2+x_{i3}^2})$. Cubes in $[-M_0,M_0]^4$ of side $t/(8\sqrt3)$ have trace-norm diameter at most $t/8$ and number at most $N_x$. Intersect them with the reference cells. Actual weighted means remain in cell closures. Thus the $\|d_i-d_g\|_1$ part of (1243.7) costs at most $(t/8)\sqrt S$, and the conjugation part costs at most $3v_0M_0\sqrt S=(t/8)\sqrt S$, using $v_0\le1$ and $\sum_gq_g\le1$. These regular groups number at most $N_bN_x$. The four error budgets sum to $t\sqrt S$, proving the ceiling-dependent count.

To remove the ceiling, apply that count with $S_{\max}=4/t^2$ when $0<S<4/t^2$. If $S\ge4/t^2$, use one group and the same completed decoder. Its positive reconstructed source has the same tail trace $a=\sum_i p_i\le1$, so

$$
\left\|\bigoplus_iA_i-J\left(\sum_iA_i\right)\right\|_1
 \le2a\le2\le t\sqrt S.
\tag{1243.14}
$$

The equality endpoint $S=4/t^2$ is included. All exact identities hold for this partition as well. This proves the audit-approved universal bound $\widehat K(t)$ for arbitrary finite supported entropy. Here $R_*=\exp(2+32/t^2)$ and $M_*=64R_*/t$, so $\log\widehat K(t)=O(t^{-2}+\log(1/t))$ as $t\downarrow0$; optimality is not asserted. Zero-reference flags also have zero source blocks; remove them from the actual pair and assign their unused environmental subspaces to an existing output flag to complete the encoder. Zero source masses and singular nonzero references require no removal. This completes the proof.

## 1244. Arbitrary actual source at a product-block reference

For normalized supported actual states define

$$
\begin{aligned}
P&=\operatorname{Tr}_E\rho,& Q&=\operatorname{Tr}_E\sigma,&
L&=Q^{-1/2}PQ^{-1/2},\\
Y&=\sqrt\sigma(L\otimes I_E)\sqrt\sigma,&
e&=\|\rho-Y\|_1,&
\Delta&=D(\rho\Vert\sigma)-D(P\Vert Q).
\end{aligned}
\tag{1244.1}
$$

Restrict the retained carrier to $\operatorname{supp}Q$. No uniform spectral floor is imposed. If $Q$ has rank one, positivity confines both states to that retained line, $P=Q$, $Y=\sigma$, and Pinsker gives $e^2\le2\Delta$; such an input cannot be strictly above six.

For any environmental channel $N$, subscripts refer to the actual output pair: $\rho_N=N\rho$, $\sigma_N=N\sigma$, $Y_N=\sqrt{\sigma_N}(L\otimes I)\sqrt{\sigma_N}$, $e_N=\|\rho_N-Y_N\|_1$ and $\Delta_N=D(\rho_N\Vert\sigma_N)-D(P\Vert Q)$. Here $N$ includes the retained identity, so its actual retained states remain $P,Q$.

**theorem 1244.1 (exact product-block debit for an arbitrary supported source).** Let $E=E_h\oplus\bigoplus_iE_i$, $r=\dim E_h$, and suppose only the actual reference has the form

$$
\sigma=B_h\oplus\bigoplus_i(B_i\otimes\tau_i),
\qquad B_i=q_i b_i,\quad q_i>0,\quad
\operatorname{Tr}B_h+\sum_iq_i=1,
\tag{1244.2}
$$

where $b_i,\tau_i$ are densities and $B_h$ is an arbitrary positive head on $R\otimes E_h$. Let $\rho$ be any normalized density with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$, including arbitrary within-sector correlations, unmatched sector masses and arbitrary positive-compatible cross-sector/head coherences. Put $A_h=\Pi_h\rho\Pi_h$, $X_i=\Pi_i\rho\Pi_i$ and $A_i=\operatorname{Tr}_{E_i}X_i$. Environmental measurement $M$ keeps the head and traces each $E_i$ to a flag, giving $\rho_M=A_h\oplus\bigoplus_iA_i$, $\sigma_M=B_h\oplus\bigoplus_iB_i$. Let

$$
\rho_0=A_h\oplus\bigoplus_i(A_i\otimes\tau_i),
\qquad \chi=D(\rho\Vert\rho_0),\qquad S=\sum_iH(A_i\Vert B_i).
\tag{1244.3}
$$

Then $\chi$ is finite, $\rho_0$ has the actual $P$, and

$$
D(\rho\Vert\sigma)=\chi+D(\rho_M\Vert\sigma_M),
\qquad \Delta_M=\Delta-\chi\ge0.
\tag{1244.4}
$$

For every $0<t\le1$ there is one environmental $C=\mathrm{id}_R\otimes T$ with output environment dimension at most $r+\widehat K(t)$ and one common completed joint CPTP decoder $\mathcal D$ such that the actual outputs satisfy

$$
\begin{aligned}
P_C&=P,&Q_C&=Q,&Y_C&=\sqrt{C\sigma}(L\otimes I)\sqrt{C\sigma},\\
\mathcal D(C\sigma)&=\sigma,&\mathcal D(Y_C)&=Y,\\
\|\rho-\mathcal D(C\rho)\|_1&\le\sqrt{2\chi}+t\sqrt S,&
e_C&\ge e-\sqrt{2\chi}-t\sqrt S,&
0\le\Delta_C&\le\Delta-\chi.
\end{aligned}
\tag{1244.5}
$$

The exact reference/return recovery holds simultaneously for every positive retained multiplier, with a partition and decoder independent of it. The whole head dimension is charged. A supplied $S\le S_{\max}$ also permits $r+K(t,S_{\max})$.

Proof. The reference support gives $\operatorname{supp}X_i\subseteq\operatorname{supp}B_i\otimes\operatorname{supp}\tau_i$ and $\operatorname{supp}A_i\subseteq\operatorname{supp}B_i$. Positivity also confines $X_i$ to its retained marginal support: a zero marginal vector gives a positive diagonal compression of trace zero and therefore zero rows and columns in the positive square root. Thus $\operatorname{supp}X_i\subseteq\operatorname{supp}A_i\otimes\operatorname{supp}\tau_i$. The pinching inequality $\rho\le m\,\operatorname{Pinch}\rho$ for the finite number $m$ of sectors now shows $\operatorname{supp}\rho\subseteq\operatorname{supp}\rho_0\subseteq\operatorname{supp}\sigma$.

On each tail support, $\log(A_i\otimes\tau_i)-\log(B_i\otimes\tau_i)=(\log A_i-\log B_i)\otimes I$. Pairing with the actual $X_i$ leaves $D(A_i\Vert B_i)$; the head contributes $D(A_h\Vert B_h)$, and cross-sector entries do not pair with block-diagonal logarithms. Therefore

$$
D(\rho\Vert\sigma)-D(\rho\Vert\rho_0)
 =D(A_h\Vert B_h)+\sum_iD(A_i\Vert B_i)
 =D(\rho_M\Vert\sigma_M).
\tag{1244.6}
$$

All $p_i\log(p_i/q_i)$ terms remain, and the unequal-trace head term has no presumed sign. The environmental product decoder $\mathcal D_M$ keeps the head, reads flag $i$, and prepares $\tau_i$, sending $Z_i$ to $Z_i\otimes\tau_i$. It is CPTP on all matrices after discarding output-sector coherences, and sends $\rho_M$ to $\rho_0$ and $\sigma_M$ to $\sigma$. Both stages preserve the retained partial trace. Subtracting $D(P\Vert Q)$ in (1244.6) and applying DPI to the entire normalized measured pair proves (1244.4).

For $p_i=\operatorname{Tr}X_i>0$, let $\nu_i=\operatorname{Tr}_R(X_i/p_i)$. The same logarithm calculation gives the nonnegative decomposition

$$
\chi=D(\rho\Vert\operatorname{Pinch}\rho)
 +\sum_{p_i>0}p_i\left[I(R:E_i)_{X_i/p_i}+D(\nu_i\Vert\tau_i)\right],
\qquad I(R:E)_x=D(x\Vert x_R\otimes x_E).
\tag{1244.7}
$$

Thus source masses pay coherence, correlation and environmental mismatch. Product square roots show $\mathcal D_M(Y_M)=Y$ for every multiplier. Apply Theorem 1243.1 to the actual $A_i,B_i$, extend its $G,J$ by the head identity, and set $C=GM$, $\mathcal D=\mathcal D_MJ$. Then $\|\rho_0-\mathcal D(C\rho)\|_1\le t\sqrt S$. Pinsker on normalized $\rho,\rho_0$ gives $\|\rho-\rho_0\|_1\le\sqrt{2\chi}$. Triangle inequality and decoder contraction yield $e\le\sqrt{2\chi}+t\sqrt S+e_C$. DPI gives $0\le\Delta_C\le\Delta_M$. Direct environmental Kraus matrices are the head inclusion and $|g(i)\rangle\langle e_{ia}|$ for a basis of each $E_i$, with unused reference-zero subspaces assigned as above. Their adjoint products sum to $I_E$, and the final output has dimension $r+k$; no intermediate flag register is retained for free.

In particular, a phase-invariant controlled reference is covered with an arbitrary supported source. If $W_j=F_j\otimes I+G_j\otimes V_j$, where $F_j,G_j$ are orthogonal rank-one retained projections summing to $I$, $V_j=\sum_l z_{jl}\Pi_{jl}$ is unitary and $[\tau_j,V_j]=0$, put $w_{jl}=\operatorname{Tr}\tau_j\Pi_{jl}$ and $U_{jl}=F_j+z_{jl}G_j$. Then

$$
q_jW_j(b_j\otimes\tau_j)W_j^*
 =\bigoplus_{l:w_{jl}>0}q_jw_{jl}(U_{jl}b_jU_{jl}^*)\otimes
       \frac{\Pi_{jl}\tau_j\Pi_{jl}}{w_{jl}}.
\tag{1244.8}
$$

This is exactly (1244.2) after refinement. The actual refined source phase masses, conditional retained states, internal correlations and cross-phase/species/head coherences remain arbitrary; $S$ is computed from those actual refined outputs. No common conditional source state or prescribed phase weights are imposed. A common environmental unitary change of coordinates can be included in the encoder. This completes the proof.

## 1245. Weighted coherent controlled measurement fibre and its boundary

**theorem 1245.1 (unmatched species masses in the coherent measurement fibre).** Keep the actual definitions (1244.1), let $E=E_h\oplus\bigoplus_jE_j$, $r=\dim E_h$, and let

$$
\sigma=B_h\oplus\bigoplus_j q_jW_j(b_j\otimes\tau_j)W_j^*,
\quad W_j=F_j\otimes I+G_j\otimes V_j,
\quad V_j=\sum_l z_{jl}\Pi_{jl},\quad U_{jl}=F_j+z_{jl}G_j,
\quad w_{jl}=\operatorname{Tr}\tau_j\Pi_{jl},
\tag{1245.1}
$$

with normalized full reference, arbitrary positive head $B_h$ on $R\otimes E_h$, $q_j>0$, density $b_j,\tau_j$, and retained projections as in (1244.8), now allowing $[\tau_j,V_j]\ne0$. The actual normalized source $\rho$, with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$, has head $A_h$ and diagonal species blocks $p_jW_jx_jW_j^*$, where $p_j\ge0$ may differ from $q_j$ and $x_j$ is a density when $p_j>0$. Arbitrary positive-compatible cross-head/species coherences are allowed. For each $p_j>0$, require a qubit density $a_j$ supported on $b_j$ such that

$$
\operatorname{Tr}_{E_j}\left[(I\otimes\Pi_{jl})x_j(I\otimes\Pi_{jl})\right]
       =w_{jl}a_j\quad\text{for every }l.
\tag{1245.2}
$$

Put $a_j=b_j$ at $p_j=0$, and define

$$
\rho_0=A_h\oplus\bigoplus_jp_jW_j(a_j\otimes\tau_j)W_j^*,
\quad\chi=D(\rho\Vert\rho_0),\qquad
S=\sum_jq_jg(p_j/q_j)+\sum_jp_jD(a_j\Vert b_j).
\tag{1245.3}
$$

For spectral measurement $M_s$ keeping the head and tracing each phase subspace to a flag, $\chi$ is finite and $\Delta_s=\Delta-\chi\ge0$. All reconstruction, exact recovery and dimension conclusions (1244.5) hold, with this $S$ and $r+\widehat K(t)$. The common decoder recovers the genuine return for every positive multiplier. The reference may be coherent and environmentally irreducible inside a species; removal of (1245.2) is not asserted.

Proof. Summing (1245.2) gives $\operatorname{Tr}_{E_j}x_j=a_j$. The actual measured blocks are

$$
(M_s\rho)_{jl}=p_jw_{jl}U_{jl}a_jU_{jl}^*,
\qquad (M_s\sigma)_{jl}=q_jw_{jl}U_{jl}b_jU_{jl}^*.
\tag{1245.4}
$$

Their generalized entropy sum is exactly (1245.3): the shared phase factor cancels in the mass ratio and $\sum_lw_{jl}=1$. At $p_j=0$ the summand is $q_j$. Zero-$w$ outcomes have zero reference and source output by supportedness and can be removed, with the environmental channel completed on their unused subspaces.

The joint spectral decoder, with head identity and all flag coherences discarded, is

$$
\mathcal D_s(Z)|_{E_j}
 =W_j\left[\sum_{l:w_{jl}>0}U_{jl}^*Z_{jl}U_{jl}\otimes
 \frac{\sqrt{\tau_j}\Pi_{jl}\sqrt{\tau_j}}{w_{jl}}\right]W_j^*.
\tag{1245.5}
$$

Every prepared environmental matrix is positive of trace one; thus this is a CPTP decoder on all inputs. It sends the actual measured source to $\rho_0$ and the reference to $\sigma$. Moreover

$$
W_j^*(L\otimes I)W_j=\sum_lU_{jl}^*LU_{jl}\otimes\Pi_{jl}.
\tag{1245.6}
$$

Inserting the genuine measured return with block $q_jw_{jl}U_{jl}\sqrt{b_j}U_{jl}^*LU_{jl}\sqrt{b_j}U_{jl}^*$ into (1245.5) gives $\mathcal D_s(Y_s)=Y$ for every $L\succeq0$. This uses no forward-return transport identity.

The marginal support argument of §1244 applied to $x_j$, conjugated by $W_j$, together with sector pinching gives $\operatorname{supp}\rho\subseteq\operatorname{supp}\rho_0\subseteq\operatorname{supp}\sigma$. In controlled coordinates the logarithm difference is $[\log(p_ja_j)-\log(q_jb_j)]\otimes I$. Pairing with $p_jx_j$, using its actual retained marginal $a_j$, and including the actual unequal-trace head gives

$$
D(\rho\Vert\sigma)-D(\rho\Vert\rho_0)
 =D(\rho_0\Vert\sigma)
 =D(M_s\rho\Vert M_s\sigma).
\tag{1245.7}
$$

All mass logarithms are retained. The actual $\rho$ and $\rho_0$ have the same measured outputs and hence the same $P$. This proves the exact true-loss debit. One also has $\chi=D(\rho\Vert\operatorname{Pinch}\rho)+\sum_{p_j>0}p_j[I(R:E_j)_{x_j}+D((x_j)_{E_j}\Vert\tau_j)]$, where the pinching is across the head and species. Apply Theorem 1243.1 to (1245.4) and compose with (1245.5). Pinsker, contraction and DPI prove (1244.5). Direct environmental Kraus matrices $|g(j,l)\rangle\langle e_{jla}|$, together with the head inclusion, give output dimension $r+k$. This proves the theorem. In the commuting case, (1244.8) gives the stronger arbitrary-source conclusion without (1245.2).

The following exact boundary fixture shows why the coherent fibre cannot simply be dropped. Take retained and environmental qubits, no head, $0<a<1$, and Pauli matrices $X,Z$. Put

$$
b=(I+X/2)/2,\quad\tau=(I+aX)/2,\quad
W=|0\rangle\langle0|\otimes I+|1\rangle\langle1|\otimes Z,
\quad \sigma=W(b\otimes\tau)W^*,\quad
\rho=W(b\otimes|0\rangle\langle0|)W^*.
\tag{1245.8}
$$

The reference is faithful and the source supported, with $P=b$, $Q=I/2$. Environmental $Z$ measurement has reference phase probabilities $(1/2,1/2)$ and source probabilities $(1,0)$, violating (1245.2). Product logarithms give

$$
D(\rho\Vert\sigma)=\log2-\tfrac12\log(1-a^2),\qquad
D(M_s\rho\Vert M_s\sigma)=\log2,\qquad
\Delta-\Delta_s=-\tfrac12\log(1-a^2)<\infty.
\tag{1245.9}
$$

But (1245.5) sends the source to $W(b\otimes|v\rangle\langle v|)W^*$ with $|v\rangle=\sqrt2\sqrt\tau|0\rangle$ normalized and $|\langle0|v\rangle|^2=(1+\sqrt{1-a^2})/2<1$. Thus $\operatorname{supp}\rho$ is not contained in the recovered-source support, and $D(\rho\Vert\mathcal D_sM_s\rho)=\infty$. At $a=3/5$ the source mass outside that support is exactly $1/10$. The measurement debit remains finite and exact reference/return recovery still holds. This reference has retained blocks including nonzero multiples of $\tau$ and $\tau Z$; a reducing environmental projection must commute with both, hence with $Z$ since $\tau$ is invertible, and with $X$. Only $0,I$ do. It is not a single product either, since $\tau\ne Z\tau Z$. Thus this is outside the product-block reference scope as well. The example disproves that particular arbitrary-source exact-debit inference; it neither obstructs every compressor nor supplies an above-six seed or a strict-six no-go theorem.

## 1246. Actual entropy budgets and loss-relative strict-six transfer

For either Theorem 1244.1 or Theorem 1245.1, let $M$ denote its first measurement. Both full measured states have trace one, so their head and tail trace corrections cancel exactly:

$$
D(M\rho\Vert M\sigma)=H(A_h\Vert B_h)+S,
\qquad S\le\Delta-\chi+D(P\Vert Q).
\tag{1246.1}
$$

In particular, for specified $B\ge1$, $D(P\Vert Q)\le(B-1)\Delta$ suffices for $S\le B\Delta$, even with an arbitrary nonzero head and unequal head masses. The budget $S\le B\Delta$ may instead be supplied directly. It is not inferred for all inputs.

Write $A_t,B_t$ for the sums of the actual measured tail matrices and let $\Delta_{\rm er}$ be the true loss after keeping the head and erasing that measured tail to one flag. Direct-sum logarithms give

$$
\Delta_M-\Delta_{\rm er}=S-H(A_t\Vert B_t)\ge0.
\tag{1246.2}
$$

If $A_t=B_t$, then $\Delta=\chi+S+\Delta_{\rm er}$ and $S\le\Delta-\chi$. Individual species or phase masses need not match. Without aggregate equality the generalized aggregate defect in (1246.2) must be retained.

**corollary 1246.1 (conditional strict-six preservation with universal flag count).** Fix $\eta>0$, $B\ge1$, and an actual pair in either Theorem 1244.1 or Theorem 1245.1, retaining all of that theorem's hypotheses. Suppose

$$
0<\Delta<\infty,\qquad e^2>(6+\eta)\Delta,\qquad S\le B\Delta.
\tag{1246.3}
$$

Set

$$
a_\eta=\sqrt{6+\eta}-\sqrt{6+\eta/2},\qquad
t_* =\min(1,a_\eta/(4\sqrt B)),\qquad
c_\eta=\min(1/2,a_\eta^2/8).
\tag{1246.4}
$$

If $\chi\le c_\eta\Delta$, there is one environmental compressor for which

$$
0<\Delta_C\le\Delta-\chi,\qquad
e_C^2>(6+\eta/2)\Delta_C,\qquad
\dim E'\le r+\widehat K(t_*).
\tag{1246.5}
$$

The actual $P,Q$, actual compressed reference and genuinely recomputed return are used throughout. When $r=0$ this bounds the entire output environment independently of original dimensions, label/phase counts, positive reference eigenvalues and the size of the positive loss. When $r>0$ the whole actual head remains charged. The optional ceiling-dependent bound $r+K(t_*,4B/(6+\eta))$ is valid as well.

Proof. Equations (1244.5), (1246.3) and (1246.4) give $\sqrt{2\chi}\le a_\eta\sqrt\Delta/2$ and $t_*\sqrt S\le a_\eta\sqrt\Delta/4$. Therefore

$$
e_C>(\sqrt{6+\eta}-3a_\eta/4)\sqrt\Delta
   >\sqrt{6+\eta/2}\sqrt\Delta>0.
\tag{1246.6}
$$

If $\Delta_C=0$, supported Petz equality for the actual output partial trace gives $C\rho=Y_C$ by VI Proposition 486.2, contradicting (1246.6). Hence $\Delta_C>0$, and $\Delta_C\le\Delta-\chi\le\Delta$ proves the strict score. Since $\operatorname{Tr}Y=\operatorname{Tr}QL=1$, $e\le2$, so (1246.3) also implies $\Delta<4/(6+\eta)$ and $S<4B/(6+\eta)$, justifying the optional count. For fixed $B$ and $\eta\downarrow0$, $\log\widehat K(t_*)=O(B\eta^{-2}+\log(B/\eta))$.

There is also an exact sufficient test at any prescribed $t$, with $c=6+\eta/2$:

$$
e>\sqrt{2\chi}+t\sqrt S+\sqrt{c(\Delta-\chi)}.
\tag{1246.7}
$$

Under (1246.3), write $x=\chi/\Delta$. It suffices that

$$
\sqrt{2x}+t\sqrt B+\sqrt{c(1-x)}\le\sqrt{6+\eta}.
\tag{1246.8}
$$

Under the stronger $S\le B(\Delta-\chi)$, it suffices instead that

$$
\sqrt{2x}+(t\sqrt B+\sqrt c)\sqrt{1-x}\le\sqrt{6+\eta}.
\tag{1246.9}
$$

The strict input makes the conclusion strict even at equality in these sufficient tests; a non-strict input is not substituted. In fact $0\le\chi<\Delta$ for such an input: if $\chi=\Delta$, then $\Delta_M=0$, $M\rho=Y_M$, $\rho_0=Y$, and Pinsker gives $e^2\le2\Delta$, a contradiction. The same argument proves positivity of $\Delta_C$ under (1246.7); its final square root may also use the actually computed $\Delta_C$. Removing the entropy ceiling from the flag count leaves the substantive requirement to control $t\sqrt S$ relative to $\sqrt\Delta$ in these tests. This completes the proof.

## 1247. Provenance, independent approval and remaining scope

This is repo-derived ordinary finite-dimensional mathematics. The prior comparison for the author and independent auditor was pinned at Theory `3472de2ad6214a9a769b006ce3b4c710349bfa9a`. Attribution includes IV §§296–299 for unequal masses, scalar/four-coordinate partitions and the supported decoder; VI Proposition 486.2 for general exact reverse recovery and supported equality, and §525 for unequal-mass erasure/debit accounting; XVIII Theorem 1076.1 for coherent spectral decoding; XXIII §1238 for the finite sharp qubit estimate, matched grouping and arbitrary-multiplier reverse identities. Accepted [#1304](https://github.com/the-omega-institute/trureturing-source-theories/pull/1304), merge `da7be05e85be2e550a62d9810faf0bf4627f1015`, supplies §§1241–1242: the matched source-fibre debit, coherence/correlation payment and conditional strict transfer. These are antecedents, not new claims of this batch. The present extensions are the generalized-entropy unmatched grouping, its universal count, arbitrary-source product-block debit and the separately stated weighted coherent fibre. No external priority or optimal count is asserted.

The complete 812-line author proof is retained as `dec12-private-heat-and-recovery/petz-unmatched/proof.txt`, SHA-256 `48164c284aa09d3a2992d3cd5bb6a6f6fbfe69605a56ba8078d12595ab7fb8c5`. The independent `petz-unmatched-audit/audit.txt`, SHA-256 `b48bfb7b2f49b9671539d7513b3e5bab484b02bfa2b615466cbb4a403cc2f500`, approves all stated mathematical claims and proves the ceiling-free strengthening $\widehat K(t)=K(t,4/t^2)$, including the large-entropy equality endpoint. Its reported 2445 independent finite checks corroborate the identities and support endpoints and do not replace the universal proofs or enumerate the enormous count. This editorial preparation adds no numerical replay, Lean/kernel verification or frozen acceptance.

The arbitrary-source scope in §1244 is relative to the displayed product-block reference; phase-invariant controlled references enter through its exact refinement. A genuinely coherent controlled reference uses the explicit weighted fibre (1245.2). Near-six preservation retains a supplied entropy-to-loss budget and the quantitative debit test; neither small $\chi/\Delta$ nor that budget is inferred for every strict input. The sharp debit-fraction family already in §1241 remains applicable. No arbitrary coherent-reference/head localization, universal six bound, unrestricted $C(2)=6$ solution or above-six seed is proved. This batch gives four native formalizable statements, Theorems 1243.1, 1244.1, 1245.1 and Corollary 1246.1, additive to [Requests #1751](https://github.com/the-omega-institute/trureturing-requests/issues/1751); the boundary fixture and attribution paragraphs introduce no additional labelled claim. Existing manuscript bytes, numbering and acceptance statements are preserved by appending after §1242 and its terminal anchor.

## 追加锚（本行以下为增补区）

## 1248. Total environment dimension for the original multiscale Petz pair

This append sharpens the total-output estimate in [IV §371](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_IV.md#371-one-total-collective-environmental-output-for-the-multiscale-physical-pair) for precisely the physical pair of [IV §§281–286](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_IV.md#281-multiscale-obstruction-in-the-product-forward-testing-window). The different access model in [IV §372](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_IV.md#372-retained-controlled-streaming-memory-and-a-common-reverse-on-the-whole-interval) uses actual retained control. All three antecedents are read at Theory [`78bdcf5b00ffd914a49cd967eeb58b8adf86266c`](https://github.com/the-omega-institute/trureturing-source-theories/tree/78bdcf5b00ffd914a49cd967eeb58b8adf86266c/docs/develop/theory). Here the encoder acts on the environment alone, collectively across copies, and preserves the original retained system by the identity channel on every input. Its entire accessible environmental output, including any classical alphabet, is counted. The untouched $R^{N_m}$ is additional: the complete physical output has dimension at most $D_m2^{N_m}$, not $D_m$.

Use natural logarithms, $d(\alpha,\beta)=\|\alpha-\beta\|_1/2$, and relative entropy $D(\alpha\Vert\beta)$. For $m\ge1$, $x=(i,e)$ with $1\le i\le m$ and $e=\pm1$, put

$$
S_m=\sum_{i=1}^m4^i,\qquad q_m(i,e)=\frac{4^i}{2S_m},\qquad
f(i,e)=e2^{-i},\qquad I_m=\mathbb E_{q_m}f^2=\frac m{S_m}.
\tag{1248.1}
$$

The literal retained Pauli-$Z$ eigenvalue is $z=\pm1$. The diagonal reference and source densities have laws

$$
p_{m,0}(x,z)=q_m(x)/2,\qquad
p_{m,1}(x,z)=q_m(x)(1+zf(x))/2.
\tag{1248.2}
$$

Both densities are faithful; both environment marginals are $q_m$, and both retained marginals are $I_R/2$. Their actual channel is $\operatorname{Tr}_{E_m}$. Its ordinary reference Petz map is $Y\mapsto\sigma_{E_m}\otimes Y$, so the genuine return of the source retained marginal is the reference $\rho_{m,0}$. Thus the actual entropy loss is

$$
\Delta_m=D(\rho_{m,1}\Vert\rho_{m,0})
 =\frac1{S_m}\sum_{i=1}^m4^ih(2^{-i}),\qquad
h(a)=\frac{(1+a)\log(1+a)+(1-a)\log(1-a)}2,
\qquad \Delta_m=\frac{I_m}2+O(S_m^{-1}).
\tag{1248.3}
$$

Fix integers $N_m$ with $N_m\Delta_m\to\Lambda\in(0,\infty)$ and write $P_{m,\theta}=\rho_{m,\theta}^{\otimes N_m}$, $\theta=0,1$. For one common collective CPTP encoder $T_m:E_m^{\otimes N_m}\to A_m$, let

$$
Q_{m,\theta}=(T_m\otimes\operatorname{id}_{R^{\otimes N_m}})P_{m,\theta},\qquad
\delta(Q_m,P_m)=\inf_K\max_{\theta=0,1}d(KQ_{m,\theta},P_{m,\theta}),
\tag{1248.4}
$$

where $K$ is one common arbitrary joint CPTP reverse. More generally $\delta(E,F)$ means simulation of target experiment $F$ from observed experiment $E$ in this same maximum half-trace norm. For classical experiments this is maximum total variation. A reverse between diagonal experiments can be dephased without increasing error, so its quantum and classical optima agree. Define

$$
q(t)=2\Phi(\sqrt{t/2})-1\quad(t\ge0),\qquad q(0)=0.
\tag{1248.5}
$$

Sections 1249–1253 prove the tools used in the exact optimized limits of Theorem 1254.1. No source marginal, retained observation or entropy normalization is replaced.

## 1249. Conditional binary entropy contraction with quantum side information

**lemma 1249.1 (binary symmetric contraction and its conditional product form).** Let a finite classical variable $X$ have law $q$, let $A$ be prepared in arbitrary conditional density matrices $\tau_x$, and generate $Z=\pm1$ conditionally independently of $A$ given $X$, with $\Pr(Z=z\mid X=x)=(1+zf(x))/2$. If $\mathbb E_q f=0$ and $|f|\le a\le1$, then

$$
I(A:Z)\le a^2 I(A:X).
\tag{1249.1}
$$

For independent $X_1,\ldots,X_N$, independent channels of this form with per-coordinate bound at most $a$, and any quantum $A$ prepared from the whole $X$ word,

$$
I(A:Z^N)\le a^2 I(A:X^N)\le a^2\log\dim A.
\tag{1249.2}
$$

These assertions apply branchwise after conditioning on any classical flag under which the displayed independence, zero-mean and amplitude hypotheses hold.

Proof. If $a=0$, $Z$ is independent of $A$. Otherwise first generate a fair bit $B$ with conditional bias $f(x)/a$, then pass it through a binary symmetric channel of bias multiplier $a$. The resulting $Z$ has the required conditional law. Write the equal-prior conditional densities of $A$ given $B$ as $\omega+Y,\omega-Y$. The conditional densities given $Z$ are $\omega\pm aY$. Therefore, with

$$
J(t)=\tfrac12\{D(\omega+tY\Vert\omega)+D(\omega-tY\Vert\omega)\},
\tag{1249.3}
$$

we have $I(A:B)=J(1)$ and $I(A:Z)=J(a)$. Restrict to $\operatorname{supp}\omega$, on which $\omega>0$ and $-\omega\le Y\le\omega$. For $0\le t<1$, differentiating the resolvent representation of the matrix logarithm gives

$$
\begin{aligned}
J''(t)&=\frac12\int_0^\infty\operatorname{Tr}\bigl[
Y(\omega+tY+vI)^{-1}Y(\omega+tY+vI)^{-1}\\
&\hspace{43mm}+Y(\omega-tY+vI)^{-1}Y(\omega-tY+vI)^{-1}\bigr],dv.
\end{aligned}
\tag{1249.4}
$$

At each $v\ge0$ put $K_v=(\omega+vI)^{-1/2}Y(\omega+vI)^{-1/2}$. Cyclicity cancels the congruence factors inside each trace in (1249.4). Thus its integrand is

$$
\frac12\sum_{k\in\operatorname{spec}K_v}k^2\{(1+tk)^{-2}+(1-tk)^{-2}\}.
\tag{1249.5}
$$

Here $|k|\le1$. The even power series has nonnegative coefficients, so this integrand, and hence $J''(t)$, is nondecreasing for $t\ge0$. Since $J(0)=J'(0)=0$,

$$
\frac{J(t)}{t^2}=\int_0^1(1-r)J''(rt),dr
\tag{1249.6}
$$

is nondecreasing. Continuity of supported finite-dimensional entropy extends the comparison to $t=1$, including singular $\omega\pm Y$. Consequently $J(a)\le a^2J(1)$. Data processing along $A-X-B$ gives $I(A:B)\le I(A:X)$, proving (1249.1).

For the product statement, condition on each previous classical output $Z_{<j}$. The law of $X_j$ remains its original law, since $X_j$ is independent of $X_{<j}$ and the previous channel noises. The conditional preparation of $A$ can be arbitrary; the channel from $X_j$ to $Z_j$ is unchanged. Apply (1249.1) on each branch and use the chain rule. Independence and data processing also give

$$
\begin{aligned}
I(A:X_j\mid Z_{<j})&=I(AZ_{<j}:X_j)\\
&\le I(AX_{<j}:X_j)=I(A:X_j\mid X_{<j}),
\end{aligned}
\tag{1249.7}
$$

because $AZ_{<j}$ is obtained from $AX_{<j}$ by the previous independent channels. Summing yields (1249.2). Finally $I(A:X^N)=S(A)-\mathbb E S(\tau_{X^N})\le\log\dim A$. All conditional systems in this argument are classical on the stated flags and quantum on $A$. This proves the lemma.

## 1250. A scale mask simulates every quantum environmental encoder

**lemma 1250.1 (common mask garbling with the original retained word).** Fix $m,N$ and $J\in\{0,\ldots,m\}$. Let $L$ record each coordinate's position and its exact $(i,e)$ if $i\le J$, and an erasure symbol otherwise. Let $E_J$ be the classical binary experiment consisting of $(L,z^N)$ under the two physical laws. For every common environment-only CPTP encoder $T:E_m^{\otimes N}\to A$ of dimension at most $D$, there is one common garbling $G:E_J\to Q$ preserving $z^N$ with

$$
d(GE_{J,0},Q_0)=0,\qquad d(GE_{J,1},Q_1)\le e_J,
\qquad e_J=2^{-J-1}\sqrt{\log D/2}\quad(J<m).
\tag{1250.1}
$$

For $J=m$ the garbling is exact and take $e_m=0$. In particular, for the full physical experiment $P$,

$$
d(Q_0,Q_1)\le d(E_{J,0},E_{J,1})+e_J,\qquad
\delta(Q,P)\ge\delta(E_J,P)-e_J.
\tag{1250.2}
$$

Proof. Write $\tau(x^N)=T(|x^N\rangle\langle x^N|)$. The environment marginal is exactly $q_m^N$ under both labels, so the law of $L$ is common. Given $L$, the missing coordinates $X_j$ are independent with law $q_m$ conditioned on $i>J$. Their $e$ signs are fair, so their mean score is zero and their retained signs are independent fair bits after averaging the missing inputs, under both labels. Revealed retained signs have the actual conditional source biases and are independent of the missing inputs and their signs given $L$.

The garbling passes through the entire observed $z^N$ and prepares $\omega_L=\mathbb E[\tau(X^N)\mid L]$ using the conditional reference law of the missing inputs. This is a common CPTP preparation, exact for the reference. Compare it with the true encoded source enlarged by a classical copy of $L$ solely for this proof. Conditional on $L$, the $A$ marginal is $\omega_L$ under the source too, because the original environment marginal is unchanged. The missing retained signs are marginally uniform. The revealed retained signs factor out of the conditional comparison. Thus the relative entropy of true and simulated conditional states is exactly $I(A:Z_{\rm missing}\mid L=l)$.

If missing coordinates exist, their scores satisfy $|f|\le2^{-J-1}$. Lemma 1249.1, applied to those independent inputs with $A$ prepared from them and the fixed revealed inputs, bounds this relative entropy on every branch by $4^{-J-1}\log D$. If there are no missing coordinates it is zero. Quantum Pinsker gives the half-trace bound $\sqrt{4^{-J-1}\log D/2}$; averaging over $L$ and forgetting its extra copy proves (1250.1). This argument covers all joint measurements on $A,R^N$ and noncommuting $\tau(x^N)$.

The first inequality of (1250.2) follows by contraction and the triangle inequality, with zero error on the reference. Composing $G$ with any common reverse from $Q$ to $P$ gives $\delta(E_J,P)\le e_J+\delta(Q,P)$. This proves the second inequality for unrestricted collective quantum reverses as well. When $J=m$, $L$ contains the full input and preparation of $\tau(x^N)$ is exact.

## 1251. A counted rare-mark code attains each proper fraction of scales

**proposition 1251.1 (environment-only realization of the scale-mask experiment).** For each fixed $0<s<1$ and $J_m=\lfloor sm\rfloor$, a common classical environment-only encoder with total output dimension $M_m$ satisfies $\log M_m=O(4^{J_m})$, and its output together with the untouched $R^{N_m}$ is equivalent to $E_{J_m}$ up to an error tending to zero in both deficiencies. Its discrimination distance and reverse deficiency to $P_m$ differ from those of $E_{J_m}$ by $o(1)$.

Proof. Under either label the number $K$ of revealed positions is binomial with mean

$$
\mu_m=N_m\frac{S_{J_m}}{S_m}=\Theta(4^{J_m}/m)\longrightarrow\infty,
\qquad S_0=0,\qquad \log N_m=O(m).
\tag{1251.1}
$$

Here $N_m/S_m\sim2\Lambda/m$ by (1248.3). Encode $L$ exactly when $K\le k_m=\lceil2\mu_m\rceil$; otherwise send a single overflow symbol. Chebyshev gives $\Pr(K>k_m)\le1/\mu_m\to0$, under both labels. The number of possible messages is at most

$$
M_m\le1+\sum_{\ell=0}^{\min(N_m,k_m)}\binom{N_m}{\ell}(2J_m)^\ell,
\qquad \log M_m=O(\mu_m\log(2J_mN_m))=O(4^{J_m}).
\tag{1251.2}
$$

For all sufficiently large $m$, $J_m\ge1$ and $k_m\le N_m$; the crude bound by $(2J_mN_m)^\ell$ proves the logarithmic estimate. Positions, exact scale/sign marks and the overflow symbol are all counted. Assigning orthogonal states to these finitely many messages gives a physical CPTP map on the environment alone: measure the environment word in its original basis, output its code symbol, and discard it. The final output contains this single message and the unchanged retained system; it stores no free intermediate record.

The code experiment is an exact garbling of $E_{J_m}$. Conversely, from its message and $z^N$, reconstruct $L$ exactly on success and choose a fixed valid mask on overflow. Coupling with the original word gives maximum total-variation error at most $1/\mu_m$. Composition and contraction imply the stated deficiency comparisons; the discrimination distances differ by at most $2/\mu_m$. This proves the proposition.

## 1252. The truncated physical experiments converge in both deficiencies

**theorem 1252.1 (mask LAN as experiment equivalence).** For each fixed $0\le s\le1$, with $J_m=\lfloor sm\rfloor$, the binary experiments $E_{J_m}$ converge in both deficiencies to

$$
G_b=(\mathcal N(-b,1),\mathcal N(b,1)),\qquad
b=\sqrt{\Lambda s/2}.
\tag{1252.1}
$$

The full physical experiment $P_m$ is exactly equivalent to $E_m$ and hence converges in both deficiencies to $G_c$, $c=\sqrt{\Lambda/2}$. In particular

$$
d(E_{J_m,0},E_{J_m,1})\longrightarrow q(\Lambda s).
\tag{1252.2}
$$

Proof. On a missing position, summing over the independent $e$ sign gives source-to-reference likelihood ratio one. On a revealed position the ratio is $1+zf(x)$. Thus the exact likelihood on the mask experiment is

$$
L_{m,J}=\prod_{j=1}^{N_m}\{1+z_jf(X_j)\mathbf1_{i_j\le J}\}.
\tag{1252.3}
$$

Missing scores in this formula are zero and need not be observed. For one reference score $W=zf(X)\mathbf1_{i\le J}$, symmetry gives zero mean and

$$
\mathbb E_0W^2=J/S_m,\quad
\mathbb E_0|W|^3=\frac{\sum_{i\le J}2^{-i}}{S_m}\le S_m^{-1},\quad
\mathbb E_0W^4=\frac{\sum_{i\le J}4^{-i}}{S_m}\le(3S_m)^{-1}.
\tag{1252.4}
$$

Under the source its distribution is tilted by $1+W$, including the missing-score atom. Uniform Taylor bounds for $|W|\le1/2$, the same as [IV §285](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_IV.md#285-exact-triangular-array-testing-limit), give for $\ell=\log(1+W)$

$$
\mathbb E_\theta\ell=(2\theta-1)J/(2S_m)+O(S_m^{-1}),\quad
\operatorname{Var}_\theta\ell=J/S_m+O(S_m^{-1}),\quad
\mathbb E_\theta|\ell-\mathbb E_\theta\ell|^3=O(S_m^{-1}).
\tag{1252.5}
$$

The constants are uniform in $0\le J\le m$; the squared-mean subtraction is absorbed since $m^2/S_m$ is bounded. For fixed $s>0$, $N_mJ_m/S_m\to2\Lambda s$ and $N_m/S_m\to0$. Lyapunov's theorem therefore yields the two normal limits for $\log L_{m,J_m}$, of means $-\Lambda s,+\Lambda s$ and variance $2\Lambda s$. Thresholding at zero gives (1252.2) by Neyman–Pearson. At $s=1$ the entire $(x^N,z^N)$ is observed, so $E_m$ is the original diagonal physical experiment.

We now prove the stronger equivalence, since weak convergence alone is not a total-variation approximation. The exact log likelihood $V=\log L$ is sufficient: under both labels its conditional observation law given $V$ is the reference conditional law. Choose a finite partition of a compact interval $[-M,M]$ into intervals of width at most $h$, and one outside bin. All finite endpoints are continuity points of the limiting normals. The observed-bin experiment is an exact garbling of the original. The common reverse prepares the reference conditional on the bin, reconstructing the reference exactly. On a central bin, $L=e^V$ varies by a factor at most $e^h$, so the source half-trace error there is at most $(e^h-1)/2$ times its source mass. On the outside bin the error is at most its source probability. Empty reference bins have zero source mass and can use any default preparation. Thus the reverse error is at most

$$
(e^h-1)/2+\Pr_1(|V|>M).
\tag{1252.6}
$$

In $G_b$ the log likelihood is $2bX$; its reference and source laws have exactly the limiting means and variance above. The same finite-bin reconstruction has the same error bound. For fixed $M,h$ the two finite-bin probability vectors converge under both labels, hence converge in total variation. Their identity kernels in either direction then have errors tending to zero. First choose $M$ to make both limiting tails small, then $h$ small; weak convergence makes the physical tails small too. Composing the bin kernels with both conditional-reference reconstructions proves convergence in both deficiencies. For $s=0$, $E_0$ consists only of label-independent retained fair signs and a fixed erasure mask; it is exactly equivalent to $G_0$, whose two laws also agree. This proves all endpoints and the theorem.

## 1253. Exact symmetric Gaussian binary reverse deficiency

The Gaussian comparison and two-way experiment method were already established in [XIX Theorem 1094.2](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XIX.md#1094-critical-testing-and-reverse-deficiency-for-geometric-phase-compression) and reused in XXIII Theorem 1236.2. The following bounded-loss proof is an alternative derivation of that inherited comparison; the new conclusion is the sharp collective environmental dimension law for the original IV pair.

**lemma 1253.1 (Gaussian comparison including the zero-information endpoint).** If $0\le b\le c<\infty$, then

$$
\delta(G_b,G_c)=\Phi(c)-\Phi(b)
 =\frac{d(G_{c,0},G_{c,1})-d(G_{b,0},G_{b,1})}{2}.
\tag{1253.1}
$$

Consequently Theorem 1252.1 gives $\delta(E_{\lfloor sm\rfloor},P_m)\to\Phi(\sqrt{\Lambda/2})-\Phi(\sqrt{\Lambda s/2})$ for every fixed $0\le s\le1$.

Proof. We first justify the binary comparison rule, with this exact normalization. For finite binary experiments $E,F$, write $R_E(\pi)$ for optimal $0$–$1$ testing risk at prior $\Pr(\theta=1)=\pi$. Then

$$
\delta(E,F)=\sup_{0\le\pi\le1}\{R_E(\pi)-R_F(\pi)\}.
\tag{1253.2}
$$

The testing lower bound follows from contraction and the fact that a $[0,1]$ loss changes by at most total variation. For the converse, express maximum total variation as the maximum over priors and state-specific effects. If the target outcome set is $Y$, the variables $w_{\theta y}$ obey $0\le w_{\theta y}\le\pi_\theta$ and $\pi_0+\pi_1=1$. This joint set is compact and convex, as is the set of kernels from $E$ to $Y$. Finite-dimensional minimax therefore interchanges the minimum over kernels and the maximum over these weights. Writing $w_{\theta y}=\pi_\theta l_{\theta y}$ (arbitrarily when $\pi_\theta=0$), with $0\le l_{\theta y}\le1$, the resulting minimum is the optimal Bayes loss in $E$ for the decision problem with actions $Y$, minus the loss in $F$ of choosing its observed $y$ as action. That last loss is at least the optimal Bayes loss in $F$. Thus $\delta(E,F)$ is at most the supremum of all Bayes decision gaps with losses in $[0,1]$. The reverse inequality for each such decision problem follows by composing any approximating kernel with an optimal decision rule in $F$.

It remains to bound every decision gap by the right side of (1253.2). For any finite action set the posterior Bayes loss is the concave lower envelope of affine functions $(1-p)l_{0a}+pl_{1a}$, whose endpoint values lie in $[0,1]$. It is an affine function plus

$$
\sum_{0<t<1}\mu_t\min\{(1-t)p,t(1-p)\},\qquad \mu_t\ge0.
\tag{1253.3}
$$

Here $\mu_t$ is the slope drop at a breakpoint. Comparing the first and last active lines at endpoints gives

$$
\sum_t t\mu_t\le1,\qquad \sum_t(1-t)\mu_t\le1.
\tag{1253.4}
$$

Indeed those sums are respectively the increases of the active lines' intercepts at $p=0$ and decreases of their values at $p=1$. For prior $\pi$, the expected hinge in (1253.3) is $w_tR_E(\pi_t)$, where

$$
w_t=t(1-\pi)+(1-t)\pi,\qquad \pi_t=(1-t)\pi/w_t.
\tag{1253.5}
$$

The affine part cancels between experiments, because their posterior means equal the same prior. By (1253.4), $\sum_t w_t\mu_t\le1$. Therefore every decision gap is at most the maximum testing gap, proving (1253.2). Finite likelihood binning as in (1252.6) approximates each Gaussian experiment in both deficiencies. Its common reverse controls all priors and all $[0,1]$ losses uniformly; hence (1253.2) passes to these Gaussian pairs.

For $b>0$ and $0<\pi<1$, the optimal test in $G_b$ thresholds $X$ at $t_b=\log((1-\pi)/\pi)/(2b)$, with risk

$$
R_b(\pi)=(1-\pi)\Phi(-t_b-b)+\pi\Phi(t_b-b).
\tag{1253.6}
$$

Differentiation with respect to $b$ cancels the moving-threshold terms, since the two weighted densities agree at $t_b$. With $\phi$ the standard normal density,

$$
\frac{\partial}{\partial b}R_b(\pi)
 =-2\sqrt{\pi(1-\pi)}\,\phi(b)\exp(-t_b^2/2).
\tag{1253.7}
$$

Its magnitude is at most $\phi(b)$, with equality at $\pi=1/2$ for every $b>0$. Integrating from $b$ to $c$ and applying (1253.2) gives $\delta(G_b,G_c)=\int_b^c\phi(v),dv=\Phi(c)-\Phi(b)$. Continuity at $b=0$ follows from total-variation continuity of translated normal laws; priors $0,1$ have zero gap. Finally $d(G_{b,0},G_{b,1})=2\Phi(b)-1$. Convergence in both deficiencies and the triangle inequality transfer this value to $\delta(E_{\lfloor sm\rfloor},P_m)$, proving the lemma.

## 1254. Sharp optimized testing and reverse curves at every dimension endpoint

**theorem 1254.1 (sharp total environment-only output dimension).** Let $D_m\ge1$ be integers and suppose

$$
\gamma_m=\frac{\log_4(1+\log D_m)}m\longrightarrow\gamma\in[0,\infty],
\qquad g=\min(1,\gamma),
\tag{1254.1}
$$

where $\gamma=\infty$ is allowed. Among all common collective environment-only CPTP encoders in (1248.4) with $\dim A_m\le D_m$, preserving every original retained factor by identity,

$$
\begin{aligned}
\sup_{T_m:\,\dim A_m\le D_m}d(Q_{m,0},Q_{m,1})
 &\longrightarrow q(g\Lambda),\\
\inf_{T_m:\,\dim A_m\le D_m}\delta(Q_m,P_m)
 &\longrightarrow\frac{q(\Lambda)-q(g\Lambda)}2.
\end{aligned}
\tag{1254.2}
$$

Classical environmental encoders attain both limits. The reverse is one arbitrary common collective joint CPTP map; it need not preserve the reference exactly. The cap counts the entire environmental output and every stored classical message. No actual retained control is available to the encoder.

Proof. First let $0\le\gamma<1$ and fix $\gamma<s<1$. From (1254.1),

$$
\frac{\log D_m}{4^{\lfloor sm\rfloor}}\longrightarrow0.
\tag{1254.3}
$$

Lemma 1250.1 therefore has $e_{\lfloor sm\rfloor}\to0$, uniformly over all quantum encoders within the cap. By Theorem 1252.1 and Lemma 1253.1,

$$
\begin{aligned}
\limsup_m\sup_{T_m}d(Q_{m,0},Q_{m,1})&\le q(s\Lambda),\\
\liminf_m\inf_{T_m}\delta(Q_m,P_m)&\ge\{q(\Lambda)-q(s\Lambda)\}/2.
\end{aligned}
\tag{1254.4}
$$

Decrease $s$ to $\gamma$, using continuity of $q$. This proves the required upper discrimination and lower deficiency bounds, including $\gamma=0$. For $\gamma\ge1$, including $\infty$, contraction gives the full-data upper bound $q(\Lambda)$ and nonnegativity gives the deficiency lower bound zero.

If $\gamma>0$, fix any $0<s<\min(1,\gamma)$. There is $r$ with $s<r<\gamma$, so eventually $\log D_m\ge4^{rm}-1$. The counted code of Proposition 1251.1 has $\log M_m=O(4^{\lfloor sm\rfloor})$ and therefore fits the actual integer cap $M_m\le D_m$. Its distance tends to $q(s\Lambda)$ and its reverse deficiency tends to $\{q(\Lambda)-q(s\Lambda)\}/2$. Increase $s$ to $g$, establishing the opposite bounds in (1254.2), including $\gamma=1$ and $\infty$. A single attaining sequence can be selected by a slow diagonal choice of these fixed-$s$ codes: successively use $s_k\uparrow g$ only after all dimension and approximation bounds for that code hold within $1/k$ for every subsequent $m$.

At $\gamma=0$, a one-dimensional constant environmental encoder leaves only the independent fair retained word, so its encoded distance is exactly zero. The constant joint reverse preparing $(P_{m,0}+P_{m,1})/2$ has error exactly $d(P_{m,0},P_{m,1})/2\to q(\Lambda)/2$. It is permitted for every cap $D_m\ge1$. This completes both endpoint optimizations.

In particular, under (1254.1) the optimal asymptotic binary discrimination distance is positive exactly when $\gamma>0$. For $0<\gamma<\infty$ the scale is $\log D_m=4^{\gamma m+o(m)}$, and $\gamma\ge1$ saturates the full testing and zero-deficiency limits. This is a total-output dimension statement for the original binary pair and the fixed finite local window $N_m\Delta_m\to\Lambda$; the per-copy product-forward dimension in IV §286 and the retained-controlled streaming model in IV §372 retain their own resource meanings.

## 1255. Sources and scope of the sharp total-dimension result

The source is `crossdomain-open-anchor-01a1da1d/dec12-arbitrary-clocks-and-entropy/petz/dimension-tradeoff.txt`, SHA-256 `ecf0f47a349e2e569d27826379f01ef4f3866f998d216db76f17723d033685cb`, read alongside official canonical Theory pin `78bdcf5b00ffd914a49cd967eeb58b8adf86266c`. Its author proof supplies the conditional entropy contraction, mask simulation, rare-mark code, experiment equivalence, Gaussian binary comparison and endpoint optimization. The editor supplies the native numbered presentation and explicit minimax, binning and diagonal-attainment details. The attribution of the original physical family and previous results in IV §§281–286,371–373 is retained. These are repo-derived ordinary analytic claims; no external priority, Lean/kernel proof or frozen coverage is asserted.

The independent `petz-audit/audit.txt`, SHA-256 `ff653616c51430e5039267af1f95f47b8a217901a160e9d0bff703245217ee8f`, gives terminal APPROVE for the complete supplied proof (source SHA-256 `ecf0f47a349e2e569d27826379f01ef4f3866f998d216db76f17723d033685cb`) and all stated endpoints, with no essential mathematical repair. Its scope is ordinary analytic review, distinct from repository acceptance. Its attribution clarification is included here: XIX Theorem 1094.2 already proves the exact Gaussian reverse comparison and two-way experiment transfer, and XXIII Theorem 1236.2 reuses it. The new inference is the sharp collective environment-only information fraction and its fully counted attaining code for the original IV physical pair. The audited source and report are retained in the persistent research workspace. Approval applies to those exact inputs; this edited numbered presentation is not represented as a separately audited artifact.

The exact sharp curves concern two specified physical hypotheses, their original environment and retained marginals, and one fixed positive finite local window. The environmental output is quantum in the lower bound and can be classical in the attaining construction. The reverse may prepare the entire original joint state. The Gaussian comparison proves the binary deficiency equality, without a continuum-parameter deficiency claim. The retained-controlled fixed-memory construction of IV §372 uses a different allowed encoder. No gate complexity, coherent-family extension, optimal retained-controlled memory, strict Petz score above six, or unrestricted Petz coefficient is proved here. The six labelled statements, Lemmas 1249.1, 1250.1, Proposition 1251.1, Theorem 1252.1, Lemma 1253.1 and Theorem 1254.1, are additive to [Requests #1751](https://github.com/the-omega-institute/trureturing-requests/issues/1751).

## 追加锚（本行以下为增补区）

## 1256. Parameter-uniform dimension comparison on the original Petz interval

Continue §§1248–1255 for exactly the original family of [IV §§281–286](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_IV.md#281-multiscale-obstruction-in-the-product-forward-testing-window), with collective environment-only access as in IV §371. At the shared reader pin `78bdcf5b00ffd914a49cd967eeb58b8adf86266c`, IV §372 already proves a uniform likelihood argument for its different retained-controlled encoder, and XIX Theorem 1094.2 supplies the binary Gaussian reverse formula. Those results are inherited. This append extends the immediately preceding sharp counted-output construction uniformly to the actual physical interval and proves a calibrated same-family ternary excess over every binary restriction.

Put $S_m=\sum_{i=1}^m4^i$, $q_m(i,e)=4^i/(2S_m)$ for $e\in\{-1,1\}$, $f(i,e)=e2^{-i}$, and

$$
P_{m,u}(i,e,z)=q_m(i,e)\frac{1+uzf(i,e)}2,\qquad -1\le u\le1,\quad z\in\{-1,1\}.
$$

These diagonal states are faithful, including at both endpoints. For every label the environment marginal is exactly $q_m$ and the actual retained marginal exactly $I/2$. The ordinary partial-trace Petz return is the reference label $u=0$. Thus the three labels below are distinct physical states, although reference and Petz return coincide at $0$. Keep the original $u=1$ loss $\Delta_m=m/(2S_m)+O(S_m^{-1})$ for every label and pair; let any integer copy sequence satisfy $N_m\Delta_m\to\Lambda\in(0,\infty)$. Then $N_m/S_m\sim2\Lambda/m$.

Every forward encoder has the channel form $T_m\otimes\mathrm{id}_{R^{N_m}}$ on all inputs, with one entire environmental output of dimension at most $D_m\ge1$. All saved classical messages/registers count toward $D_m$; the passed-through $R^{N_m}$ is additional, so total physical output dimension is at most $D_m2^{N_m}$. Outputs may be noncommuting quantum states. The reverse is any one common collective joint CPTP map. Set

$$
\gamma_m=\frac{\log_4(1+\log D_m)}m\longrightarrow\gamma\in[0,\infty],\qquad g=\min(1,\gamma).
$$

For experiments on any nonempty $U\subseteq[-1,1]$, define $\delta(E,F)=\inf_K\sup_{u\in U}\|KE_u-F_u\|_1/2$ and $H_m(U)=\inf_{T_m}\delta(Q_{T_m}(U),P_m^{\otimes N_m}(U))$. Write $G_b(U)=(N(bu,1):u\in U)$. A supremum, rather than a maximum, is intended for arbitrary $U$.

## 1257. A common mask simulation and a fully counted code

**lemma 1257.1 (uniform mask channels).** Let $E_J=(L,z^{N_m})$, where $L$ records each exact environment value and position with scale $i\le J$ and erases the other marks. For every allowed environmental encoder of output dimension $D$, a single common garbling from $E_J$ approximates its output experiment with

$$
\sup_{|u|\le1}d(S_JE_{J,u},Q_{T,u})\le e_J:=2^{-J-1}\sqrt{\log D/2}.
$$

For fixed $0<s<1$, $J=\lfloor sm\rfloor$, a classical environment-only code with $\log D=O(4^J)$ is equivalent to $E_J$ up to uniform error $o(1)$, counting its entire alphabet.

Proof. Condition on $L$ alone, not on missing retained signs. Its law is common to every $u$. Missing environment marks are independent with prior $q_m$ restricted to $i>J$, with mean-zero $f$. Their sign channel has bias $uf(X)$ of magnitude at most $|u|2^{-J-1}$. Revealed signs are independent of missing inputs on each such branch. The conditional quantum entropy contraction of §§1249–1250 and its product tensorization give, for encoded register $A$,

$$
I(A:Z_{\rm missing}\mid L=l)\le u^2 4^{-J-1}I(A:X_{\rm missing}\mid L=l)\le u^2 4^{-J-1}\log D.
$$

The last step is the cq Holevo bound and includes noncommuting outputs. Explicitly the contraction uses the symmetrized entropy Hessian: with $k$ the eigenvalues of $(\omega+vI)^{-1/2}Y(\omega+vI)^{-1/2}$, its resolvent integrand is $\sum_k k^2[(1+tk)^{-2}+(1-tk)^{-2}]/2$. Its even power series makes $J(t)/t^2$ nondecreasing, hence $J(a)\le a^2J(1)$; no commutation is assumed. Tensorization uses the product missing-mark prior and independent sign channels.

Prepare $\omega_L=\mathbb E_{q_m^{N_m}}[T(|X^{N_m}\rangle\langle X^{N_m}|)\mid L]$ and pass the entire literal retained word through. This preparation is the same for every $u$. Conditional on $L$, its product with the uniform missing signs has the two true marginals; the discarded correlation is exactly the displayed mutual information. Pinsker, averaging, and forgetting the proof-only extra $L$ give $e_J$. Simulation is exact at $u=0$. The missing prior given $(L,z_{\rm missing})$ would be tilted; it is not used. At $J=m$ there are no missing marks and preparation is exact; at $J=0$ all retained signs have the common uniform law, so $E_0$ is uninformative.

For the code, the low-mark count has common mean $\mu=N_mS_J/S_m=\Theta(4^J/m)\to\infty$. Record exact $L$ up to $M=\lceil2\mu\rceil$ marks, and one overflow symbol. The entire alphabet has size at most $1+\sum_{l=0}^{M}\binom{N_m}{l}(2J)^l$, whose logarithm is $O(4^J)$ because $\log N_m=O(m)$. Positions, scales, signs, lengths and overflow are included. Chebyshev gives overflow probability at most $1/\mu=o(1)$ uniformly in $u$. This environment-only measurement/preparation is an exact garbling of $E_J$; its reverse recovers $L$ on success and has error at most the overflow probability. $\square$

## 1258. Uniform two-way convergence of the masked experiments

**lemma 1258.1 (common interval experiment convergence).** For fixed $s\in(0,1]$, $J=\lfloor sm\rfloor$, $E_J$ converges in both deficiencies, uniformly on the whole closed interval, to $G_{\sqrt{2\Lambda s}}$. At $s=0$, $E_0$ is exactly equivalent to $G_0$.

Proof. Under the reference $u=0$, let $Y_j=z_jf(X_j)1_{i_j\le J}$, $A_m=\sum Y_j$, $B_m=\sum Y_j^2$ and $v=2\Lambda s$. The exact likelihood is $L_u=\prod_j(1+uY_j)$. The independent increments are centered, with

$$
\mathbb EY_j^2=J/S_m,\quad \mathbb E|Y_j|^3\le1/S_m,\quad \mathbb EY_j^4\le1/(3S_m),\quad \mathbb E|Y_j|^6\le1/(15S_m),\quad N_mJ/S_m\to v.
$$

Thus $B_m\to v$ in $L^2$, $\sum|Y_j|^3\to0$ in $L^2$, and Lyapunov gives $A_m\Rightarrow N(0,v)$. Since $|uY_j|\le1/2$, Taylor's estimate gives simultaneously for every $u$,

$$
\sup_{|u|\le1}|\log L_u-(uA_m-vu^2/2)|\le |B_m-v|/2+(2/3)\sum|Y_j|^3=:r_m,\qquad \|r_m\|_2\to0.
$$

Both likelihoods are bounded by $e^{|A_m|}$. For fixed $c>0$, centered bounded increments give $\mathbb Ee^{c|A_m|}\le2\exp(K_cN_mJ/S_m)$, with $K_c=(c^2/2)e^{c/2}$. The mean-value inequality and Cauchy–Schwarz therefore give $\mathbb E\sup_{|u|\le1}|L_u-e^{uA_m-vu^2/2}|\to0$.

Partition a fixed central interval for $A_m$ into finitely many bins of width at most $h$ and add a tail bin. Reconstruct full records with reference conditionals in each bin. Its uniform $L^1$ error is bounded by twice the likelihood approximation error, plus $(e^h-1)$ times a bounded reference likelihood expectation, plus twice the integrated envelope $e^{|A_m|}$ on the tail. This follows because $e^{uA_m-vu^2/2}$ varies by a relative factor at most $e^h$ inside a central bin. The Gaussian statistic $N(vu,v)$ has the same accurate reference-bin reconstruction. Choose Gaussian-null boundaries; fix a disjoint endpoint convention for finite-sample atoms. Empty reference bins are null at every label and may prepare any fixed state.

For these fixed bins, replace actual likelihoods by their approximation, truncate tails, and apply reference weak convergence; a finite net in $u$, using uniform Lipschitz dependence on the central interval, makes bin probability convergence uniform in $u$. Normalization handles the tail bin. The finite bin experiments therefore converge in TV in both directions. Send tail and $h$ errors to zero, then standardize the Gaussian statistic to obtain the claim. At $s=1$ this is the full original experiment $E_m$; at zero use fresh preparation of the identical reference laws. Dephasing any quantum reverse into the diagonal target basis shows classical and CPTP deficiencies coincide here. $\square$

## 1259. The sharp parameter-uniform total-dimension curve

**theorem 1259.1 (optimized common reverse at every parameter set).** With the physical access, loss and sequence limits of §1256, for every fixed nonempty $U\subseteq[-1,1]$,

$$
H_m(U)\longrightarrow\delta\bigl(G_{\sqrt{2\Lambda g}}(U),G_{\sqrt{2\Lambda}}(U)\bigr).
$$

The comparison errors are independent of $U$, so convergence is uniform under arbitrary restrictions, including pairs depending on $m$ and sets not containing $0$. It includes $\gamma=0,1,\infty$. Quantum environmental outputs are covered by the lower bound and classical environmental encoders attain the curve.

Proof. For $\gamma<1$, choose fixed $\gamma<s<1$ and $J=\lfloor sm\rfloor$. Then $\log D_m/4^J\to0$, so Lemma 1257.1 and composition give for every encoder $\delta(Q_T(U),E_m(U))\ge\delta(E_J(U),E_m(U))-e_J$. Lemma 1258.1 supplies the Gaussian limit on the right. For $\gamma\ge1$ use the zero lower bound. For fixed $0<s<\min(1,\gamma)$, $\log D_m/4^J\to\infty$; the fully counted code fits eventually and gives the matching upper bound with $\delta(E_J(U),E_m(U))+o(1)$. For $\gamma=0$ the constant environmental encoder is exactly equivalent to $E_0$; its optimal reverse for $U$ is an optimal common center, with no binary-midpoint assumption.

On the standardized Gaussian space the identity kernel gives in both directions

$$
\sup_{|u|\le1}\operatorname{TV}(N(bu,1),N(b'u,1))\le2\Phi(|b-b'|/2)-1\le |b-b'|/\sqrt{2\pi}.
$$

Send $s$ to $g$ from the applicable sides, including zero and one. A diagonal choice of codes attains the endpoints, including $g=1$, without assuming the literal full environment word fits. Every comparison was made on the whole interval before restriction and has error independent of $U$; this proves the asserted uniformity. No convergence rate over unspecified input sequences is asserted. $\square$

## 1260. A strict three-label excess over the strongest physical binary pair

**theorem 1260.1 (same-family calibrated ternary separation).** At $\Lambda=2$, $\gamma=1/4$,

$$
\liminf_m\left[H_m(\{-1,0,1\})-\sup_{u,v\in[-1,1]}H_m(\{u,v\})\right]
\ge\frac{476149}{30375000\sqrt{2\pi}}>0.
$$

Each binary pair may choose its own best environmental encoder and common reverse at the same copy numbers and dimension caps. Thus the strict inequality holds for all sufficiently large $m$ on every sequence with the stated limits. This is an excess lower bound, not a closed formula for the ternary optimum.

Proof. The limiting slopes are $1$ and $2$. For equally likely labels $-1,0,1$, nearest-mean Gaussian classification has error $R_b=(4/3)\Phi(-b/2)$ at slope $b$. Any common simulation of error $\varepsilon$ transfers a bounded-loss decision rule with risk increase at most $\varepsilon$. Hence the ternary deficiency is at least $(4/3)[\Phi(1)-\Phi(1/2)]$.

For any two parameters translate each Gaussian experiment by its own scaled midpoint. With $x=|u-v|/2\in[0,1]$, XIX Theorem 1094.2 gives the exact independently optimized binary reverse error $B(x)=\Phi(2x)-\Phi(x)$. Its derivative is $2\phi(2x)-\phi(x)$, so its unique positive maximizer is $x_*=(2\log2/3)^{1/2}$. The positive atanh series gives $2/3<\log2<25/36<7/10$, whence $2/3<x_*<7/10$.

Cancel the common Gaussian density factor $1/\sqrt{2\pi}$. The signed Taylor remainders $1-r\le e^{-r}\le1-r+r^2/2$ for $r\ge0$ yield

$$
\begin{aligned}
\frac43\int_{1/2}^1e^{-t^2/2}\,dt&\ge\frac43\int_{1/2}^1(1-t^2/2)\,dt=\frac{17}{36},\\
\int_{x_*}^{2x_*}e^{-t^2/2}\,dt&\le\int_{2/3}^{7/5}(1-t^2/2+t^4/8)\,dt=\frac{13867601}{30375000},\\
\frac{17}{36}-\frac{13867601}{30375000}&=\frac{476149}{30375000}>0.
\end{aligned}
$$

The binary formula is the full minimax common-channel deficiency, including all priors and bounded decision problems. The uniform-restriction conclusion of Theorem 1259.1 gives $\sup_{u,v}|H_m(\{u,v\})-B(|u-v|/2)|\to0$, so taking the supremum even after pairwise optimization and allowing varying pairs is justified. Combine with the ternary limit. $\square$

## 1261. Attribution, independent scope and retained evidence

The supplied research author owns the deductions and the serial publication editor compacts them. IV §281 supplies this entire physical interval and its unchanged marginals; IV §§285–286 and 371 supply the binary/product and collective antecedents. IV §372's uniform score/bin reconstruction, XIX 1094.2's Gaussian binary formula and XXIII §1236's binary transfer are inherited. Earlier strict ternary separations elsewhere in VII §604, VIII §623, XXII §1197 and XXIII §1213 concern different experiments; XVIII §1059 uses root-infidelity. No first general ternary, Gaussian-comparison or literature-priority claim is made. Relative to the accepted binary dimension append, the new claims are the uniform original-interval mask/code, two-way experiment convergence, optimized parameter-set curve and calibrated excess over every same-family binary pair.

The complete author proof and independent `VERDICT: APPROVE.` audit remain in persistent research storage. Exact input digests: `petz/ternary-dimension.txt` SHA-256 `55bb77543ff5e549c932ca0c03620e35eb18e8352682a36bb09c12ca2fd99c84`; `petz/dimension-tradeoff.txt` SHA-256 `ecf0f47a349e2e569d27826379f01ef4f3866f998d216db76f17723d033685cb`; `ternary-audit/audit.txt` SHA-256 `1ccf94c95ec6c4922b07c42ad3e3ea324eb7d1850173b53112a60ea1fafbd1b4`. The audit independently checks the quantum conditioning, endpoints, full-interval restriction quantifier, Gaussian comparison attribution and rational excess. No independent model identity is asserted. Publication uses the existing native source-only flow and one serial writer; no extra agent, Oracle or Lean is used.

This theorem uses $N_m\Delta_m\to\Lambda\in(0,\infty)$ and the stated dimension-scale limit. It asserts no finite-$m$ exact dimension law or convergence rate, no assertion that each suboptimal encoder has a ternary gap, no retained-control access, no reference-exact reverse, no coherent-family extension and no Lean/kernel or frozen coverage. The general unrestricted ordinary Petz problem retains its prior scope.

## 追加锚（本行以下为增补区）

## 1262. A faithful irreducible coherent pair at every environmental rank

This append uses Theory read pin `083131d03947731637f8a985caae1ae197795992` and continues §§1243–1247 after §1261. Traces are ordinary, logarithms natural, and trace norms unhalved. The retained system is $R=\mathbb C^2$; the environment is $E=\mathbb C^n$. The construction obstructs the phase-pinching reduction at genuine vanishing ordinary Petz loss. The precise encoder class is stated in §1265.

**lemma 1262.1 (exact faithful inputs and genuine reverse decoder).** For every integer $n,m\ge2$, both joint inputs and the decoded source below are faithful, the joint ranks are $2n$, and the reference has no nontrivial reducing environmental subspace. The decoder is one source-independent CPTP map, recovers the reference and the genuinely recomputed ordinary return, and has a faithful decoded source.

Proof. Put $a=1/m$, $\epsilon=2^{-m^4}$, $c=1-2\epsilon^2$, $r=1-2\epsilon$. On $E$ let $\Pi=|0\rangle\langle0|$, $V=\Pi-\Pi^\perp$. For $n=2$ take $d_1=1/2$. For $n\ge3$ take $d_1=1/3$, $Z_n=\sum_{j=2}^{n-1}2^{-j}$, and $d_j=2^{-j}/(6Z_n)$ for $j\ge2$. These positive distinct rationals sum to $1/2$. Define

$$
\begin{aligned}
D_E&=\operatorname{diag}(d_1,\ldots,d_{n-1}),&T&=\operatorname{diag}(1/2,D_E),\\
H&=\sum_jd_j(|0\rangle\langle j|+|j\rangle\langle0|),&\tau&=T+aH,\quad G=\sqrt\tau,\\
\eta&=0\oplus2D_E,&\omega&=(1-\epsilon)\Pi+\epsilon\eta,\\
b&=(I+cX_R)/2,&W&=|0\rangle\langle0|_R\otimes I+|1\rangle\langle1|_R\otimes V,\\
\sigma&=W(b\otimes\tau)W^*,&\rho&=W(b\otimes\omega)W^*.
\end{aligned} \tag{1262.1}
$$

All input entries are exactly rational. The arrowhead $T^{-1/2}HT^{-1/2}$ has off-diagonal vector $(\sqrt{2d_j})_j$ of norm one, so

$$
(1-a)T\le\tau\le(1+a)T. \tag{1262.2}
$$

Thus $b,\tau,\omega,\rho,\sigma$ are faithful densities. If an environmental projection $F$ commutes with $\sigma$, its retained blocks force commutation with $\tau$ and $\tau V$; invertibility gives $[F,V]=0$. The simple spectrum of $D_E$ then makes its $\Pi^\perp$ block diagonal, and the nonzero couplings $ad_j$ force all diagonal entries to equal its $\Pi$ entry. Hence $F=0,I$. Also $\tau\ne V\tau V$, so the reference is nonproduct, including after an environmental basis change. This excludes a head-free product-block representation and every decomposition with a nonzero product-block tail, even after an environmental unitary change of coordinates. Theorem 1244.1 still formally applies by retaining the entire environment as its arbitrary head, with charged dimension $r=n$; that application gives no uniform bound on the whole output dimension as $n$ grows.

The actual marginals, likelihood, return and loss are

$$
Q=I/2,\quad P=(I+crX_R)/2,\quad L=I+crX_R,\quad
Y=\sqrt\sigma(L\otimes I)\sqrt\sigma,\quad
e=\|\rho-Y\|_1,\quad\Delta=D(\rho\Vert\sigma)-D(P\Vert Q).
\tag{1262.3}
$$

Indeed $\operatorname{Tr}\tau V=0$, $\operatorname{Tr}\omega V=r$. The smaller eigenvalue of $P$ is $u=\epsilon+\epsilon^2(1-2\epsilon)$. No eigenvalue floor is uniform in $n,m$.

Let $M$ have environmental Kraus matrices $|f_0\rangle\langle0|$ and $|f_1\rangle\langle j|$, $1\le j<n$. It is CPTP on all matrices, with entire output dimension two, and

$$
M\rho=(1-\epsilon)b\oplus\epsilon Z_RbZ_R,\qquad
M\sigma=b/2\oplus Z_RbZ_R/2. \tag{1262.4}
$$

Set $U_0=I_R,U_1=Z_R$, $\Pi_0=\Pi,\Pi_1=\Pi^\perp$. The controlled decoder inherited from XVIII §1076 and XXIII §1245 is

$$
J(Z)=W\left[\sum_{l=0}^1U_l^*Z_{ll}U_l\otimes2G\Pi_lG\right]W^*.
\tag{1262.5}
$$

Each $2G\Pi_lG$ is a density since $\operatorname{Tr}\tau\Pi_l=1/2$. This defines a CPTP map on every input by discarding flag coherences. It gives $J(M\sigma)=\sigma$ and $J(Y_M)=Y$, where $Y_M$ uses $M\sigma$ and the same actual $P,Q$. To check cancellation, use $W^*(L\otimes I)W=\sum_lU_l^*LU_l\otimes\Pi_l$ and insert the return block $U_l\sqrt b\,U_l^*LU_l\sqrt b\,U_l^*/2$ into (1262.5). There is no forward-return identity $M(Y)=Y_M$ asserted. Moreover

$$
J(M\rho)=W(b\otimes\kappa)W^*,\qquad
\kappa=2G[(1-\epsilon)\Pi+\epsilon\Pi^\perp]G>0. \tag{1262.6}
$$

The source phase masses $(1-\epsilon,\epsilon)$ differ from the reference masses $(1/2,1/2)$, so the weighted fibre condition §1245.2 fails. $\square$

## 1263. Exact true entropy loss and rank-uniform resolvent bounds

**proposition 1263.1 (true loss tends to zero uniformly in rank).** The pair of §1262 obeys $a^2/8\le\Delta\le3a^2$. Its true removed loss is $\delta$ below, whereas the measured loss $\beta$ is negligible relative to $a^2$, uniformly in $n$.

Proof. Write $h(x)=-x\log x-(1-x)\log(1-x)$ and

$$
\begin{aligned}
\beta&=h(u)-h(\epsilon)>0,\\
\delta_0&=-\log2-\langle0|\log\tau|0\rangle,\\
\delta_1&=\operatorname{Tr}_{\Pi^\perp}\eta[\log D_E-(\log\tau)_{\Pi^\perp}],\\
\delta&=(1-\epsilon)\delta_0+\epsilon\delta_1.
\end{aligned}
$$

Unitary/product logarithms and the diagonal $\omega$ give exactly

$$
\begin{aligned}
D(\rho\Vert\sigma)&=D(\omega\Vert\tau)=\log2-h(\epsilon)+\delta,\\
D(P\Vert Q)&=\log2-h(u),&\Delta&=\delta+\beta,\\
\Delta_M&=\beta,&\Delta-\Delta_M&=\delta,\\
S:=D(M\rho\Vert M\sigma)&=\log2-h(\epsilon),&e_M&=r(1-c^2).
\end{aligned} \tag{1263.1}
$$

The last identity follows because the two residual blocks are respectively plus and minus $r(1-c^2)I_R/4$. All mass logarithms and the actual marginal subtraction are retained. Since $u\le2\epsilon$, $u-\epsilon=\epsilon^2r\ge\epsilon^2/2$ and $h'(2\epsilon)\ge\log(1/\epsilon)/2$ for $\epsilon\le1/16$, integration gives

$$
\tfrac14\epsilon^2\log(1/\epsilon)\le\beta\le\epsilon^2\log(1/\epsilon).
\tag{1263.2}
$$

Define the finite positive scalar integrals

$$
B_n=\sum_jd_j^2\int_0^\infty\frac{ds}{(s+1/2)^2(s+d_j)},\qquad
C_n=\sum_j2d_j^3\int_0^\infty\frac{ds}{(s+d_j)^2(s+1/2)}.
$$

Since $\sum d_j=1/2$, $d_j\le1/2$ and $\sum d_j^2\ge1/9$,

$$
2/9\le2\sum_jd_j^2\le B_n\le1/2,\qquad0<C_n\le4\sum_jd_j^2\le1.
\tag{1263.3}
$$

For the lower $B_n$ bound replace $s+d_j$ by $s+1/2$; for the upper use $s+d_j\ge2d_j(s+1/2)$ and $\int_0^\infty(s+1/2)^{-3}ds=2$. For $C_n$ use $(s+1/2)^{-1}\le2$ and integrate $(s+d_j)^{-2}$.

Let $R_0=(T+sI)^{-1}$, $R_a=(\tau+sI)^{-1}$. The exact identity

$$
R_a-R_0=-aR_0HR_0+a^2R_0HR_aHR_0
$$

has linear term of zero trace against both $\Pi$ and $\eta$. Integrating the logarithm formula, (1262.2) gives $R_0/(1+a)\le R_a\le R_0/(1-a)$ and therefore

$$
\frac{a^2B_n}{1+a}\le\delta_0\le\frac{a^2B_n}{1-a},\qquad
\frac{a^2C_n}{1+a}\le\delta_1\le\frac{a^2C_n}{1-a}. \tag{1263.4}
$$

The positive quadratic integrands have exactly the displayed traces. Thus $\delta\ge(15/16)(2/9)(2/3)a^2=5a^2/36>a^2/8$ and $\delta\le2a^2$. Equation (1263.2) gives $\beta\le a^2$ and $\beta/a^2\le m^6\log2\,2^{-2m^4}\to0$. For instance $2^k\ge k^2$ for integers $k\ge4$ suffices. These prove all bounds without a smallest-$d_j$ factor. $\square$

## 1264. Genuine residual scale and divergent faithful decoded-source entropy

**theorem 1264.1 (faithful small-loss obstruction).** For every sequence of ranks $n=n_m\ge2$, including diverging ranks, the actual pair satisfies

$$
\Delta\to0,\qquad
\frac49\le\liminf\frac{e^2}{\Delta}\le\limsup\frac{e^2}{\Delta}\le4,\qquad
\chi_{\rm dec}:=D(\rho\Vert J(M\rho))\to\infty.
\tag{1264.1}
$$

The source-decoding trace error has the same nonzero $\sqrt\Delta$ order. Every finite point is faithful; no universal finite $K$ bounds $\chi_{\rm dec}$ by either $K\Delta$ or $K(\Delta-\Delta_M)$ on this family.

Proof. Set $v=\sqrt2G|0\rangle$, $\kappa_0=|v\rangle\langle v|=2G\Pi G$, $g=\Pi^\perp G|0\rangle$, $e_0=\|\Pi-\kappa_0\|_1$. Since $\|v\|=1$, the pure-state trace formula gives

$$
e_0^2=4(1-2G_{00}^2)=8\|g\|^2\ge2a^2\sum_jd_j^2\ge2a^2/9.
\tag{1264.2}
$$

For the inequality, the off-diagonal column of $G^2=\tau$ is $a(d_j)_j=(G_{00}I+\Pi^\perp G\Pi^\perp)g$; both summands have norm at most one. Jensen's scalar exponential inequality in a $\tau$ eigenbasis gives $G_{00}\ge\exp(\langle0|\log\tau|0\rangle/2)$, hence $2G_{00}^2\ge e^{-\delta_0}$ and

$$
e_0^2\le4\delta_0. \tag{1264.3}
$$

After undoing $W$ and using the $X_R$ eigenbasis, $\sqrt bX_R\sqrt b=bX_R$ gives the exact actual residual

$$
e=(1-\epsilon^2)\|\omega-\tau-crGVG\|_1+
\epsilon^2\|\omega-\tau+crGVG\|_1. \tag{1264.4}
$$

The matrices $\tau\pm crGVG$ are normalized densities. Also $\|GVG\|_1\le1$, $\|\omega-\Pi\|_1=2\epsilon$, $1-cr\le2\epsilon+2\epsilon^2$, so comparison with $\Pi-(\tau+GVG)=\Pi-\kappa_0$ gives $|e-e_0|\le8\epsilon$. In fact $e\ge a/3$, $e^2/\Delta\ge1/27$ at every finite point: $8\epsilon\le a/12$ follows from $2^{m^4}\ge m^8\ge96m$. For the asymptotic lower bound, (1263.4) gives

$$
\Delta/a^2\le(1+\epsilon)/(2(1-a))+\beta/a^2\longrightarrow\text{at most }1/2,
$$

while (1264.2) gives $\liminf e^2/a^2\ge2/9$. For the upper bound use $\Delta\ge(1-\epsilon)\delta_0$, (1264.3), $\delta_0\ge2a^2/[9(1+a)]$ and $|e-e_0|\le8\epsilon$. All errors are uniform in rank. Convex decompositions in (1262.6) similarly give $|\|\rho-J(M\rho)\|_1-e_0|\le4\epsilon$.

To prove entropy divergence, measure $\omega,\kappa$ by $F=I-|v\rangle\langle v|$ and $I-F$. The decoded probability $q=\operatorname{Tr}F\kappa$ obeys $0<q\le\epsilon$, whereas the source probability obeys $p=\operatorname{Tr}F\omega\ge(1-\epsilon)e_0^2/4\ge(1-\epsilon)a^2/18$. Binary DPI yields

$$
\chi_{\rm dec}=D(\omega\Vert\kappa)\ge p\log(1/q)-h(p)
\ge(1-\epsilon)m^2\log2/18-\log2\longrightarrow\infty.
\tag{1264.5}
$$

Thus small true loss and faithfulness cannot pay this source entropy. Also $S\to\log2$, so $S/\Delta\to\infty$. The product auxiliary source with controlled-coordinate retained marginal $b$ is $\sigma$ itself; its entropy from the actual source is $S+\delta\to\log2$, not the removed loss $\delta$. This preserves §1245's fibre theorem and identifies its missing phase charge. $\square$

## 1265. The full quantum-output phase-pinching class loses the scale

**theorem 1265.1 (all phase-discarding environmental encoders).** Let $\mathcal P_V(X)=\Pi X\Pi+\Pi^\perp X\Pi^\perp$. For every environmental CPTP encoder $T_{\rm out}=T_{\rm out}\mathcal P_V$, of any finite output dimension and allowed to depend on $n,m$, recompute the ordinary return from its actual output reference and the same $P,Q$. Uniformly over these encoders, ranks and output dimensions,

$$
0\le\Delta_T\le\beta,\qquad e_T^2\le2\Delta_T,\qquad
\frac{\Delta_T}{\Delta}\to0,\qquad\frac{e_T}{\sqrt\Delta}\to0.
\tag{1265.1}
$$

All output registers count, and the encoder has no retained-control access. This class includes refinements within the phase spaces, spectral measurement, flag grouping and quantum postprocessing; it excludes encoders preserving the relevant phase coherence.

Proof. Let $\eta_0=T_{\rm out}(\Pi)$ and $\eta_1=T_{\rm out}(\eta)$. The actual output pair is exactly

$$
\rho_T=(1-\epsilon)b\otimes\eta_0+\epsilon Z_RbZ_R\otimes\eta_1,\qquad
\sigma_T=(b\otimes\eta_0+Z_RbZ_R\otimes\eta_1)/2.
$$

These states are classical in the retained $X_R$ basis; the environmental conditionals may be quantum and noncommuting. The actual lifted likelihood $L\otimes I$ commutes with both states, so the inherited coefficient-two theorem VI 470.1 applies to the genuinely recomputed return and gives $e_T^2\le2\Delta_T$. The output pair is a CPTP preparation of (1262.4), with $f_l\mapsto\eta_l$, so actual pair DPI and the unchanged marginal subtraction give $0\le\Delta_T\le\Delta_M=\beta$. Consequently

$$
e_T/\sqrt\Delta\le\sqrt{2\beta/\Delta}\to0,\qquad
\Delta_T/\Delta\le\beta/\Delta\to0.
$$

When $\Delta_T>0$, $e_T^2/\Delta_T\le2$. For $M$ itself (1263.1)–(1263.2) give $e_M^2/\Delta_M\le64\epsilon^2/\log(1/\epsilon)\to0$. No forward transport of a return is used. $\square$

## 1266. Closed two-qubit formulas and exact asymptotics

**corollary 1266.1 (the rank-two environment subfamily).** For $n=2$ the genuine score tends to two, and $\chi_{\rm dec}=(\log2)m^2/4+o(m^2)$.

Proof. Here $\tau=(I+aX_E)/2$. Put $s=\sqrt{1-a^2}$; direct two-dimensional functional calculus in the formulas above gives

$$
\begin{aligned}
\delta&=-\tfrac12\log(1-a^2),&\Delta&=\delta+h(u)-h(\epsilon),\\
e&=(1-\epsilon^2)\sqrt{a^2+r^2(1-cs)^2}+\epsilon^2\sqrt{a^2+r^2(1+cs)^2},\\
\kappa&=(I+aX_E+rsZ_E)/2.
\end{aligned}
$$

Set $R_*=(a^2+r^2s^2)^{1/2}$, $\lambda_\pm=(1\pm R_*)/2$, $w_*=(1-r^2s/R_*)/2$. Spectral evaluation gives

$$
\chi_{\rm dec}=-h(\epsilon)-(1-w_*)\log\lambda_+-w_*\log\lambda_-.
$$

Since $w_*=a^2/4+O(a^4+\epsilon)$, $\lambda_-=\epsilon(1-a^2)(1+O(\epsilon))$ and $\log(1/\epsilon)=m^4\log2$, the stated entropy asymptotic follows. The source entropy and $\lambda_+$ contribution have lower order. The displayed exact residual and $\delta\sim a^2/2$, $\beta=o(a^2)$ give $e^2/\Delta\to2$, $e/\sqrt\Delta\to\sqrt2$ and $\delta/\Delta\to1$. These are finite radical/logarithm expressions in exact rational inputs; for stable evaluation one may use $\lambda_-=\epsilon(1-\epsilon)(1-a^2)/\lambda_+$. $\square$

## 1267. Attribution, audit pins and the remaining unrestricted question

The Omega Institute's existing authorship and CC-BY-4.0 license remain. Base Definition 2.1 and Open Problem 8.1 supply the ordinary return and unrestricted $C(2)$ question. XVIII §1076 and XXIII §§1245–1246 supply the controlled decoder and entropy-relative fibre route; its singular boundary fixture is antecedent. VI §§535–541 already establish sharp square-root decoding order, and VI 470.1 supplies the retained-classical coefficient two used here. The present research contribution is their fully faithful irreducible arbitrary-rank boundary at true $\Delta\to0$, divergent finite decoded-source entropy and uniform failure of the specified entire phase-pinching class. It does not claim a first square-root decoder counterexample or alter the original multiscale results §§1248–1261.

Compact publication of the retained research source `petz/obstruction.txt` (SHA-256 `0d92083aaaff4dabdd254e7e1019e939bec7fca5bd18367ed74256118eec0884`), independently reviewed in `petz-audit/audit.txt` (SHA-256 `3055791cb9b14ad0a5e5517421fa89233ec58344a58a11b500b6ed3b987cd534`). The audit approves the mathematical core subject to the exact §1244 all-head wording qualification, adopted in §1262 and explicitly authorized by the caller marker. Irreducibility concerns the reference and the common pair, not the source alone: rho has its two product phase flags. No uniform quantitative irreducibility gap or positive eigenvalue floor is assumed. The caller marker pins these exact files before publication. The long source and audit remain byte-retained; the compact source preserves their physical inputs, entropy subtractions, loss and output quantifiers.

There is no above-six seed: the two-qubit score tends to two and every rank sequence has limsup at most four. This neither refutes XXII hypothesis 1183.1 nor settles unrestricted $C(2)=6$. It gives no arbitrary-compression or all-environmental-encoder obstruction: the identity encoder preserves the coherence. It does not assert a Gaussian/dimension law, external priority, Lean/kernel verification or frozen coverage. Exact analytic proofs establish the quantifiers; the author's finite numerical diagnostics are corroboration. Long original research and independent audit bytes remain in persistent research storage. This publisher uses their approved scope and one serial native writer, with no Lean, Oracle or additional agent.

## 追加锚（本行以下为增补区）

## 1268. Uniform derivatives for actual environmental encoders

We use the faithful retained-qubit family of §§1262–1266 at Theory commit `68de81b4275c9cbc3232c24d5fa666ec93ff3500`. Write $\sigma_0=(\mathrm{id}\otimes\mathcal P_V)(\sigma)$ and $\sigma=\sigma_0+aH$, where $a=1/m$. The source $\rho$ is phase-pinched. From (1262.1)–(1262.3), $-\sigma_0\le H\le\sigma_0$, $\rho\le2\sigma_0$, and $\sigma_0+tH$ has the same retained marginal $Q=I/2$ for all $|t|\le1/2$. Indeed the corresponding environmental coupling satisfies $-T\le H_E\le T$ and the source environmental density satisfies $\omega\le2T$. Both inequalities pass through the same controlled unitary. The source retained density $P$ is fixed and $L=(Q^{-1/2}PQ^{-1/2})\otimes I$ has norm at most two. The pinched loss $\beta$ satisfies $\beta=o(a^2)$ uniformly in the environmental rank. The unpinched loss and residual satisfy $a^2/8\le\Delta\le3a^2$ and $e\ge a/3$.

**theorem 1268.1 (uniform curvature and ordinary return).** Let $T_{\mathrm{out}}$ be any environmental CPTP map of finite output dimension. It may vary with $n,m$. Apply it with the retained identity to $\rho,\sigma_0,H$ to obtain $R,B,K$, and put $A_t=B+tK$. On the support of $B$ define $G_s=(B+sI)^{-1}$. Use the compression of $L$ to that support in root products. Let

$$
\begin{aligned}
\ell(t)&=D(R\Vert A_t)-D(P\Vert Q),&
Y_t&=\sqrt{A_t}L\sqrt{A_t},&
e_t&=\|R-Y_t\|_1,\\
J&=\int_0^\infty\operatorname{Tr}(G_sKG_sK)\,ds,&
M&=\int_0^\infty\operatorname{Tr}(RG_sKG_sKG_s)\,ds,\\
X&=\frac1\pi\int_0^\infty\sqrt{s}\,G_sKG_s\,ds,&
F&=XL\sqrt{B}+\sqrt B LX .
\end{aligned}
$$

Here $\sqrt B X+X\sqrt B=K$. We have $0\le M\le2J\le2\|K\|_1\le2$. With an absolute constant $C$, independent of all ranks and eigenvalues,

$$
\begin{aligned}
|\ell(a)-a^2M|&\le C\bigl(a^3M+a\sqrt{\beta M}+\beta\bigr),&
|e_a-a\|F\|_1|&\le C a^2\sqrt J+\sqrt{2\beta},\\
\ell(a)&\le C(\beta+a^2 J),&
e_a&\le\sqrt{2\beta}+C a\sqrt J .
\end{aligned} \tag{1268.1}
$$

Proof. Positivity gives $-B\le K\le B$ and $R\le2B$. The support of $B$ contains $R$ and is the support of each $A_t$ for $|t|<1$. The output retained marginals are $P,Q$. Physical data processing under partial trace gives $\ell(t)\ge0$ for both signs of $t$. Data processing under the output encoder applied to the phase-pinched pair gives $\ell(0)\le\beta$.

The derivative $D\log(B)[K]=\int_0^\infty G_sKG_s\,ds$ is positive as a linear map on its argument and sends $B$ to the support identity. Its value on $K$ has operator norm at most one. Hence $0\le J=\operatorname{Tr}(K D\log(B)[K])\le\|K\|_1$. Tracing the bounds on $K$ over its positive and negative spectral projections gives $\|K\|_1\le\operatorname{Tr}B=1$. The product $G_sKG_sKG_s$ is positive. In its trace against $R$ use $R\le2B$, then cycle and use $BG_s\le I$ against the positive factor $G_s^{1/2}KG_sKG_s^{1/2}$ to obtain $M\le2J$.

Writing $C_s=G_s^{1/2}KG_s^{1/2}$ gives a Hermitian contraction. For $G_{s,t}=(A_t+sI)^{-1}$ the integrand of $\ell''(t)/2$ is the trace against $R$ of

$$
G_{s,t}KG_{s,t}KG_{s,t}
=G_s^{1/2}C_s^2(I+tC_s)^{-3}G_s^{1/2}.
$$

By spectral calculus this is bounded below and above by $(1+|t|)^{-3}$ and $(1-|t|)^{-3}$ times its value at zero in matrix order. It follows that $\ell(a)=\ell(0)+a\ell'(0)+a^2 M+O(a^3 M)$. For $0<b\le1/2$, Taylor's upper bound at the sign opposite $\ell'(0)$ and $\ell(\pm b)\ge0$ give $|\ell'(0)|\le\beta/b+8Mb$. If $\beta=0$ the derivative vanishes at the minimum. Otherwise take $b=\min(1/2,\sqrt{\beta/M})$ when $M>0$ and $b=1/2$ when $M=0$. This proves the loss expansion. The upper bound follows from $2a\sqrt{\beta M}\le\beta+a^2M$.

In an eigenbasis of $B$ with eigenvalues $b_i>0$, the integral for $X$ gives $X_{ij}=K_{ij}/(\sqrt{b_i}+\sqrt{b_j})$. This proves the Sylvester equation. For positive $x,y$,

$$
\frac{1}{(\sqrt x+\sqrt y)^2}
\le\frac{\log x-\log y}{4(x-y)}
$$

with the continuous diagonal convention. This follows from $\log r\ge2(r-1)/(r+1)$ at $r=\sqrt{\max(x,y)/\min(x,y)}$. The eigenbasis expression for $J$ now gives $\|X\|_2^2\le J/4$. The exact resolvent identity for the square root gives

$$
\sqrt{A_t}=\sqrt B+tX-t^2P_t,\qquad
P_t=\frac1\pi\int_0^\infty\sqrt{s}\,G_sKG_{s,t}KG_s\,ds\ge0.
$$

The bounds $G_{s,t}\le G_s/(1-|t|)$ and $KG_sK\le B$ hold on the support. The latter follows by writing $K=B^{1/2}CB^{1/2}$ with $C$ a Hermitian contraction and using $B^{1/2}G_sB^{1/2}\le I$. Thus $P_t\le\sqrt B/(2(1-|t|))$ by the root integral. Also, after cycling trace, $\sqrt{s}\sqrt B G_s\le I/2$ against $G_s^{1/2}KG_sKG_s^{1/2}\ge0$ shows

$$
\operatorname{Tr}(\sqrt B P_t)\le\frac{J}{2\pi(1-|t|)},\qquad
\|P_t\|_2^2\le\frac{J}{4\pi(1-|t|)^2}.
$$

The second inequality uses the matrix upper bound on $P_t$ traced against $P_t$. Multiplying the two root expansions and using Schatten Hölder with $\|L\|\le2$, $\|\sqrt B\|_2=1$ and $J\le1$ gives $\|Y_a-Y_0-aF\|_1\le Ca^2\sqrt J$ and $\|F\|_1\le C\sqrt J$.

The two pinched output densities are block diagonal in the retained $X_R$ basis because $\rho,\sigma_0$ are. Write their blocks as $P_i R_i$ and $Q_i B_i$ for conditional densities $R_i,B_i$. The actual return $Y_0$ has blocks $P_iB_i$. Consequently $D(R\Vert Y_0)=\sum_i P_i D(R_i\Vert B_i)=\ell(0)$. Pinsker gives $e_0\le\sqrt{2\beta}$. Applying the triangle inequality to the matrix expansion proves the residual estimates. $\square$

## 1269. Failure of reverse statistical recovery after near phase pinching

**corollary 1269.1 (critical many-copy testing).** For the same encoders and physical pairs, let $d(S,U)=\|S-U\|_1/2$. For every integer $N\ge1$,

$$
d(R^{\otimes N},Y_a^{\otimes N})
\le\sqrt{N\beta/2}+Ca\sqrt{NJ},
\qquad
d(\rho^{\otimes N},Y^{\otimes N})\ge 1-\exp(-Na^2/72).
\tag{1269.1}
$$

In particular, suppose $m\to\infty$, $0<\liminf Na^2\le\limsup Na^2<\infty$ and $\|K\|_1\to0$. For any common reverse CPTP maps from the two encoded testing states to the original experiment, the maximum half trace error has lower limit at least $(1-\exp(-\liminf Na^2/72))/2$.

Proof. The amplitudes $\sqrt{A_t}\sqrt L$ are unit purifications of $Y_t$, since $\operatorname{Tr}(LA_t)=1$. Here one may use the positive compressed $L$ on the support. At $t=a,0$ their Hilbert-space difference has norm at most $Ca\sqrt J$ by the root estimate. For unit vectors with inner product $z$ and difference of norm $d_0$, $1-|z|^2\le2(1-\operatorname{Re}z)=d_0^2$. Tensoring the purifications and using $1-|z|^{2N}\le N(1-|z|^2)$ and contractivity bounds the distance between the returns by $Ca\sqrt{NJ}$. Pinsker, applied to the product of the pinched pair $(R,Y_0)$, gives $\sqrt{N\beta/2}$ for the other term. In the original experiment $d(\rho,Y)\ge a/6$ by §1264. The root fidelity is at most $\sqrt{1-a^2/36}$. Its multiplicativity and the complementary fidelity inequality give the original lower bound. For a common reverse map with maximum error $\eta$, the triangle inequality and contractivity imply $d(\rho^{\otimes N},Y^{\otimes N})\le2\eta+d(R^{\otimes N},Y_a^{\otimes N})$. The encoded distance tends to zero by $J\le\|K\|_1$ and $\beta=o(a^2)$. $\square$

## 1270. Equal coupling retention with different loss attenuation

**proposition 1270.1 (coherent dephasing and flagged erasure).** The two common environmental encoders below retain the same coupling norm $\theta\|H\|_1$ for each $\theta\in[0,1]$. Coherent dephasing gives $J_\theta=\theta^2 J_{\mathrm{id}}$, $M_\theta=\theta^2 M_{\mathrm{id}}$ and $F_\theta=\theta F_{\mathrm{id}}$. At each fixed $\theta>0$ its loss and residual have leading terms $\theta^2 a^2 M_{\mathrm{id}}$ and $\theta a\|F_{\mathrm{id}}\|_1$, uniformly in rank as $m\to\infty$. Flagged erasure gives exactly $\theta\Delta$ and $\theta e$.

Proof. Coherent dephasing is $\theta\,\mathrm{id}+(1-\theta)\mathcal P_V$. It leaves $R=\rho$ and $B=\sigma_0$ fixed and sends $H$ to $\theta H$. The three scaling identities and the expansions follow from §1268. The coefficients $M_{\mathrm{id}},\|F_{\mathrm{id}}\|_1$ are bounded below for large $m$ by the original bounds on $\Delta/a^2,e/a$ and the rank-uniform errors in (1268.1).

Flagged erasure sends an environmental matrix $U$ to $\theta U\oplus(1-\theta)\operatorname{Tr}U$, with a one-dimensional environment in the second summand. This is CPTP. The coupling has zero environmental partial trace and is sent to $\theta H\oplus0$. The outputs have two blocks with common masses $\theta,1-\theta$, with the original joint pair in the first block and the retained densities $P,Q$ in the second. The retained marginals of the whole pair are still $P,Q$. Hence the recomputed return has blocks $\theta Y$ and $(1-\theta)P$. The common-mass relative entropy formula and trace norm additivity give $\theta\Delta$ and $\theta e$, also at the endpoints by the zero-block convention. Thus the linear estimate in coupling norm for the loss is attained in order, while phase dephasing on the same source family has quadratic dependence on the retention parameter in its leading loss. $\square$

## 1271. Attribution and remaining question

The physical inputs and original lower bounds are from §§1262–1266. Sections 1268–1270 derive the output-uniform estimates and the reverse statistical lower bound for those inputs. The testing benchmark throughout is the ordinary return recomputed from the actual encoded reference and retained densities. The unrestricted coefficient $C(2)$ and localization of strictly above-six scores remain open.

## 追加锚（本行以下为增补区）

## 1272. Coherent compression with noncommuting retained densities

**theorem 1272.1 (coherent compression with noncommuting retained densities).** For the faithful rational arrowhead family below, the physical retained marginals satisfy $[P,Q]\ne0$. An explicit environment-only CPTP encoder has entire output dimension two, preserves the transverse coupling, and maximizes actual output entropy loss over the specified endpoint-preserving binary class. It is score-optimal to a rank-uniform vanishing error in that class. Along any rank sequence its loss ratio has lower limit at least $4/9$. For all ranks $n\ge3$ and all sufficiently large $m$ with a rank-independent cutoff, its actual score exceeds the input score by at least $238/7771$. The finite endpoint compression theorem also allows fixed nontracial retained marginals under the stated hypotheses.

Proof. The environmental profile and controlled unitary continue §1262. The proof below derives the actual marginal entropy term, endpoint-class optimum and rank-uniform score separation.

```text
COHERENCE-PRESERVING TWO-DIMENSIONAL COMPRESSION AT THE TRUE PETZ LOSS
A noncentralizer, faithful, irreducible arbitrary-rank boundary after XXIII 1266
12 December 2026. Ordinary analytical proof; submitted for independent review.

0. SCOPE, QUANTIFIERS, SOURCE ATTRIBUTION

All Theory source reads used the shared read-only checkout
  /Users/macstudio/omega/trureturing-source-theories
at immutable HEAD 68de81b4275c9cbc3232c24d5fa666ec93ff3500.
All Theory section references below mean that pin. No repository mutation,
build, worktree, additional agent, or Oracle was used.

The new conclusion is an EXACT binary-output coherent compression and an
exhaustive optimization of its TRUE LOSS over a specified class of binary
encoders, together with a UNIFORM asymptotic optimization of their actual
ordinary Petz scores. The supplied physical family is faithful, has arbitrary
environmental rank, has no reducing environmental subspace, and satisfies
[P,Q] != 0 and [sigma,Q tensor I] != 0 at every finite point. An explicit
binary encoder preserves a positive fraction of the true loss scale and
strictly improves the actual numerical score uniformly over every rank >=3
for all sufficiently large m. It does not measure the phase before encoding.
This is an exact boundary/compression result, NOT an above-six seed and NOT
an unrestricted strict-excess localization theorem.

Precise new quantified statements are Theorems 1--3 below. In particular,
there is an integer M independent of n such that for all m>=M and ALL n>=3
there is a dimension-TWO environment-only encoder for the ORIGINAL actual
pair with output score exceeding input score by at least 238/7771. Its true
loss ratio has liminf >=4/9 along EVERY rank sequence. Within the specified
endpoint-preserving binary encoder class it maximizes true output loss
exactly at every finite n,m and is score-optimal up to an error tending to
zero uniformly in n and in the encoder. All output registers count.

Attribution and prior comparison (no external priority claim):
* Base Definition 2.1 and Open Problem 8.1 define the actual ordinary return
  and the coefficient-six question. XXII Open hypothesis 1183.1 asks for a
  bound k(eta) on EVERY above-(6+eta) input. That remains open here.
* XXIII 1262 supplies the rational arrowhead environmental densities, their
  relative-order bound, the controlled unitary, the faithful-source choice,
  and environmental irreducibility. XXIII 1263 supplies the exact delta0,
  delta1 resolvent formulas and their rank-uniform bounds. XXIII 1264 supplies
  the pure-column residual identity and its coarse [4/9,4] score window;
  1265 treats ALL phase-discarding encoders; 1266 supplies two-qubit formulas.
  These ingredients and the original untitled arrowhead family are credited
  to that accepted research, not claimed here.
* Older sources were inspected, including II Theorem 190.1 (product-reference
  arbitrary label conditionals), VI 487.2 (kept projection plus erasure),
  VI 536--541 (true removed loss, reverse benchmarks and sharp square-root
  decoder order), XII 931.1 (bounded-main chart with unrestricted source
  coherence), and XXIII 1238,1241,1243--1247 (controlled fibres and budgets).
  None of those inspected statements gives the endpoint-class binary
  optimization or the uniform score comparison proved here. Our channel's
  CPTP construction is an elementary variant of the old kept-subspace/erasure
  construction, not a new general channel construction. It folds the erased
  sector into an EXISTING output phase rather than keeping an extra flag.
* XVIII 1076 and XXIII 1245,1262 already explain controlled decoders and
  the importance of genuine recomputation. No decoder entropy payment or
  return-transport identity is presumed in this proof.
* The new parts relative to these inspected antecedents are the rational
  retained tilt into a noncentralizer family, its exact true-loss accounting,
  the coherent cap-two map (also for arbitrary fixed noncentralizer b) and
  exhaustive endpoint characterization,
  the rank-uniform leading coefficient A_n and scalar comparison, and the
  resulting finite-rank-uniform score improvement. These are repo-derived
  ordinary deductions with no external literature-priority claim, Lean/kernel
  verification, independent-audit claim, or publication claim.

1. ACTUAL PHYSICAL FAMILY AND EXACT MARGINAL SUBTRACTION

Every trace is ordinary, every logarithm natural, every trace norm unhalved.
Let integers n,m>=2 be arbitrary. Set
  a=1/m, epsilon=2^(-m^4), c=1-2 epsilon^2, r=1-2 epsilon,
  t=a/20, z=2t/(1+t^2), v=(1-t^2)/(1+t^2).
Thus z>0, v>0, z^2+v^2=1, z/a -> 1/10, and
  1-v = a^2/(200(1+a^2/400)).                                  (1)
Let R=C^2 and E=C^n with basis |0>,|1>,...,|n-1>. Let Pi=|0><0|,
V=2Pi-I. Use EXACTLY the positive rational profile of XXIII 1262:
  n=2: d_1=1/2;
  n>=3: d_1=1/3,
         Z_n=sum_{j=2}^{n-1}2^(-j), d_j=2^(-j)/(6 Z_n), j>=2.
Put
  D=diag(d_1,...,d_{n-1}), T0=(1/2)Pi direct-sum D,
  d=sum_{j=1}^{n-1}d_j |j>, N_n=||d||^2=sum_j d_j^2,
  H=|0><d|+|d><0|, tau=T0+aH, G=sqrt(tau),
  eta=0 direct-sum 2D, omega=(1-epsilon)Pi+epsilon eta.
The numerical bounds, uniform in n, are
  sum_j d_j=1/2, 1/9<=N_n<=1/4,
  (1-a)T0<=tau<=(1+a)T0.                                      (2)
For n>=3 all d_j<=1/3 and the d_j are distinct.
For the retained qubit define
  b0=(I+v X_R+z Z_R)/2, b=(I+c(v X_R+z Z_R))/2,
  W=|0><0|_R tensor I_E+|1><1|_R tensor V,
  rho=W(b tensor omega)W*, sigma=W(b tensor tau)W*.              (3)
b0 is a rank-one density and
  b=(1-epsilon^2)b0+epsilon^2(I-b0).
All entries of rho,sigma are exactly rational; both are positive definite
of rank 2n. Equation (2) proves tau>0; all other factors are faithful.

The actual retained marginals, with no freely assigned likelihood, are
  Q=(I+c z Z_R)/2,
  P=(I+c(v r X_R+z Z_R))/2,
  L=Q^(-1/2)P Q^(-1/2)=I+ell X_R,
  ell=c r v/sqrt(1-c^2 z^2), 0<ell<1.                         (4)
Indeed Tr tau V=0, Tr omega V=r, and the two diagonals agree.
In particular [P,Q] !=0 and [sigma,Q tensor I] !=0: Q has two distinct
diagonal entries and sigma has nonzero retained off-diagonal block
(b_01 tau V). Also [rho,L tensor I] !=0 because its retained diagonal
blocks differ by c z omega. Thus the construction is outside both the
lifted-Q-centralizer reference class and the source-likelihood centralizer
class. It is not just the tracial-Q slice of 1262 relabeled by a unitary.

There is no nontrivial environmental reducing projection F for sigma.
Its 00 and 01 retained blocks imply [F,tau]=[F,tau V]=0; tau invertible
then implies [F,V]=0. Commutation with the simple diagonal D makes the
Pi-perpendicular block of F diagonal. All nonzero a d_j couplings force
these diagonal entries to equal F_00. For n=2 the same proof is immediate.
This is the irreducibility argument of 1262, valid with the new b since
b_00,b_01 are both nonzero. In particular no nonzero product-block tail
can be split off by an environmental unitary.

Define the ACTUAL data
  Y=sqrt(sigma)(L tensor I)sqrt(sigma), e=||rho-Y||_1,
  Delta=D(rho||sigma)-D(P||Q).                                (5)
Write h(x)=-x log x-(1-x)log(1-x), and set
  q=(1+c z)/2,
  u=(1-c sqrt(z^2+r^2 v^2))/2,
  gamma_m=log 2-h(epsilon)-h(q)+h(u).                          (6)
For the environmental matrices, retain the exact quantities of 1263:
  delta0=-log 2-<0|log tau|0>,
  delta1=Tr_eta[log D-(log tau)_{Pi-perp}],
  delta=(1-epsilon)delta0+epsilon delta1.
Here Tr_eta means trace against the lower block 2D. Direct product and
unitary logarithms give the exact identity
  D(rho||sigma)=D(omega||tau)=log 2-h(epsilon)+delta,
  D(P||Q)=h(q)-h(u),
  Delta=delta+gamma_m.                                       (7)
All source mass logarithms and the true retained subtraction are present.

Let M be the two-output phase measurement from 1262: it sends Pi to |0'><0'|
and every lower diagonal matrix to its trace times |1'><1'| and kills the
cross phase. Then
  rho_M=(1-epsilon)b direct-sum epsilon Z_R b Z_R,
  sigma_M=b/2 direct-sum Z_R b Z_R/2,
  Delta_M=gamma_m.                                           (8)
These are actual normalized pairs with the same P,Q. Consequently
  0<=gamma_m<=Delta.
In fact gamma_m>0. The actual recomputed residual of (8) is exactly
  e_M=||r b-ell sqrt(b)X_R sqrt(b)||_1.                        (9)
The trace inside the norm is r-ell c v>0. To see strict positivity,
  ell c v/r = c^2 v^2/sqrt(1-c^2 z^2)
             <=sqrt(1-c^2 z^2)<1.
Hence e_M>0. Equality in retained DPI at zero true loss would give e_M=0
(Base Petz equality, VI 486.2), so gamma_m>0 and Delta>0 at EVERY point.

2. EXACT COHERENT CAP TWO AND ENDPOINT-CLASS CHARACTERIZATION

Theorem 1 (finite coherent compression and exact true-loss optimum).
For every n,m>=2 let f=d/sqrt(N_n) and choose any orthonormal completion
f,u_2,...,u_{n-1} of Pi-perp E. Define an environmental channel C by
  K_0=|0'><0|+|1'><f|,
  K_j=|1'><u_j|, 2<=j<=n-1,
  C(A)=sum K_j A K_j*.                                      (10)
For n=2 there is only K_0. Its entire output environment is C^2.
Let V'=|0'><0'|-|1'><1'|, W' controlled by V' as in (3), and put
  s=2a sqrt(N_n),
  tau_s=(I+s X_E')/2, omega'=(I+r Z_E')/2, G_s=sqrt(tau_s),
  B=sqrt(b)X_R sqrt(b).
Then, EXACTLY,
  rho_C=W'(b tensor omega')W'*,
  sigma_C=W'(b tensor tau_s)W'*,
  Y_C=W'[b tensor tau_s+ell B tensor G_s V' G_s]W'*,
  Delta_C=-log(1-s^2)/2+gamma_m,
  e_C=||b tensor(omega'-tau_s)-ell B tensor G_s V'G_s||_1.      (11)
In particular 0<Delta_C<=Delta. This is the ordinary return recomputed
from sigma_C and the unchanged ACTUAL P,Q,L, not a transported old return.

Let Endpoint(n) be the class of ALL environmental CPTP maps S:M_n -> M_2 with
  S(Pi)=|0'><0'|, S(eta)=|1'><1'|.                            (12)
Maps can depend arbitrarily on n,m. For every S in Endpoint(n) its actual output
pair, up to a diagonal environmental unitary, is precisely (11) with s
replaced by some s_S in [0,2a sqrt(N_n)]. Every value in that interval
occurs. Consequently the exact maximum TRUE output loss is
  max_{S in Endpoint(n)} Delta_S=-log(1-4a^2 N_n)/2+gamma_m,           (13)
and C attains it. Equivalently its exact removed loss is
  Delta-Delta_C=delta+log(1-4a^2 N_n)/2>=0.                  (14)
No claim of optimizing over all environmental channels is made.

Proof. Sum K_j*K_j=Pi+|f><f|+sum_{j>=2}|u_j><u_j|=I_E.
The channel preserves the upper diagonal, traces the lower diagonal,
and maps |0><d| to sqrt(N_n)|0'><1'|. Thus C(tau)=tau_s and
C(omega)=omega'. Moreover K_j V=V'K_j for EVERY Kraus operator, so
C(VA)=V'C(A), C(AV)=C(A)V' on every input matrix. Applying this to
each of the four retained blocks proves the first two identities (11)
without retained-control access. Square-root functional calculus on
W'(b tensor tau_s)W'* and W'*(L tensor I)W'=I+ell X_R tensor V'
proves the displayed Y_C and e_C. Also
  log tau_s=(-log 2+log(1-s^2)/2)I+atanh(s)X,
while omega' has zero X expectation. This proves the exact entropy
formula (11), including the same gamma_m subtraction. DPI proves
Delta_C<=Delta, and gamma_m>0 proves positivity.

For the exhaustive statement, take ANY Kraus representation S(A)=sum A_k A A_k*.
Since the image of Pi is the pure upper output, each A_k|0> lies in that
output line. Since eta is positive definite on Pi-perp and its image is
the pure lower output, every A_k maps Pi-perp into the lower output line.
Thus necessarily
  A_k=alpha_k |0'><0|+|1'><w_k|,
  sum_k |alpha_k|^2=1, sum_k |w_k><w_k|=I_{Pi-perp}.           (15)
The map from the lower input to its Kraus amplitudes is an isometry.
Cauchy--Schwarz now gives
  S(tau)=[[1/2,a xi],[a conjugate(xi),1/2]], |xi|<=||d||.
It also gives S(omega)=omega'. These Kraus operators have the same
intertwining property as (10), so the actual full pair is the claimed
controlled pair. A diagonal output phase makes xi nonnegative without
changing any score or marginal. Formula (11) applies with s_S=2a|xi|.
Its output loss increases strictly with s_S. The channel (10), diagonal
phase rotations, and their convex mixtures with M realize the full disk
|xi|<=||d||. This proves (13), with no uncounted intermediate register.
END.

The endpoint-class restriction is substantive. It requires orthogonal
pure images of both original phase populations; it does not require phase
pinching, and includes C, which retains C(|0><f|)=|0'><1'|. In particular
C != C P_V, whereas XXIII 1265 requires exactly that equality. The theorem
is not an all-encoder lower bound.

Theorem 1b (the finite mechanism does not require proximity to a centralizer).
The WHOLE finite statement of Theorem 1, including its exact endpoint-class
loss optimization, remains valid with these more general quantifiers:
  every integer n>=2, every real 0<a<1, every 0<epsilon<1/2,
  and every real faithful qubit density b=[[p,h],[h,1-p]] with
  0<p<1 and 0<h<sqrt(p(1-p)).
Use the same d-profile, tau,omega,eta and W, and define the actual states
by (3), but do not impose any relation between b,a,epsilon. Now use
  Q=diag(p,1-p), P=[[p,r h],[r h,1-p]],
  L=I+ell X, ell=r h/sqrt(p(1-p)),
  gamma=log 2-h(epsilon)-D(P||Q)
in (11)--(14). The output reference, source, return and loss formulas are
EXACT. For p!=1/2 these references are noncentralizer at arbitrary rank,
including for FIXED p,h with no limit toward tracial Q. Irreducibility
holds by the same block argument.

Proof. All CPTP, intertwining, square-root and product-log calculations
in Theorem 1 are independent of the particular choice of b. The phase
measurement (8) again has true loss gamma. Its actual residual is (9)
and has strictly positive trace inside the norm, because
  Tr(r b-ell sqrt(b)X sqrt(b))
    =r[1-2h^2/sqrt(p(1-p))]>0.
Here 2h^2/sqrt(p(1-p))<2sqrt(p(1-p))<=1. Thus gamma>0 by Petz equality.
The exact loss interval and maximizer (13) follow unchanged. No small-loss
asymptotic or score improvement is claimed in this generality; Theorems
2--3 use the specifically chosen rational tilt (1). END.

3. UNIFORM LEADING COEFFICIENTS AT THE TRUE LOSS SCALE

Define, for all n,
  I(d)=integral_0^infinity du/((u+1/2)^2(u+d)),
  B_n=sum_j d_j^2 I(d_j),
  A_n=8 sum_j d_j^2/(sqrt(1/2)+sqrt(d_j))^2.                  (16)

Theorem 2 (uniform actual-score formula and binary optimum).
As m -> infinity, ALL of the following errors tend to zero UNIFORMLY
over n>=2. For the supremum they are also uniform over S in Endpoint(n):
  Delta/a^2 = B_n+1/200+o(1),
  e^2/a^2 = A_n+o(1),
  Delta_C/a^2 = 2N_n+1/200+o(1),
  e_C^2/a^2 = 4N_n+o(1),                                    (17)
  sup_{S in Endpoint(n)} e_S^2/Delta_S
       =4N_n/(2N_n+1/200)+o(1),                             (18)
and C attains the right side up to o(1).
The phase measurement alone satisfies
  Delta_M/a^2 ->1/200,
  e_M/a^2 ->1/200,
  e_M/sqrt(Delta) ->0, e_M^2/Delta_M ->0.                    (19)
Every ratio in (17)--(19) is computed from its actual physical pair.

Proof of the entropy statements. By XXIII 1263.3--1263.4, whose hypotheses
only concern tau,omega and hence remain identical here,
  2N_n<=B_n<=1/2, 0<C_n<=1,
  a^2 B_n/(1+a)<=delta0<=a^2 B_n/(1-a),
  a^2 C_n/(1+a)<=delta1<=a^2 C_n/(1-a),                       (20)
where C_n=sum_j 2d_j^3 integral_0^infinity
[(u+d_j)^2(u+1/2)]^(-1) du. These follow by integrating the exact resolvent
identity R_a-R_0=-a R_0 H R_0+a^2 R_0 H R_a H R_0 and (2); the linear
term has zero trace against Pi and eta. Thus delta/a^2=B_n+O(a+epsilon)
with an absolute constant, independent of the least d_j.

Since r<=sqrt(z^2+r^2 v^2)<=1,
  epsilon^2<=u<=(1-cr)/2<=2epsilon.
It follows that |h(u)-h(epsilon)|=O(epsilon log(1/epsilon)).
Taylor expansion at 1/2, uniformly since z<=1/20, gives
  log 2-h(q)=c^2 z^2/2+O(z^4),
  gamma_m/a^2=1/200+O(a^2+epsilon log(1/epsilon)/a^2).         (21)
This proves the input-loss assertion. Since 0<=s_S<=a, uniformly
  -log(1-s_S^2)/2=s_S^2/2+O(a^4),
proving all output-loss assertions in (17)--(19).

Proof of the residual statements without a spectral floor.
Let g=Pi-perp G|0> and e0=||Pi-2G Pi G||_1. The pure-state trace formula,
with ||sqrt(2)G|0>||=1, gives exactly
  e0^2=8||g||^2.                                             (22)
Let hvec=(sqrt(1/2)I+sqrt(D))^(-1)d. The off-diagonal column of G^2=tau is
  a d=(G_00 I+G_{lower})g.                                   (23)
Monotonicity of the positive square root applied to (2) yields
  sqrt(1-a)sqrt(T0)<=G<=sqrt(1+a)sqrt(T0).
Consequently ||G-sqrt(T0)||_op=O(a) with an absolute constant, and
G_00>=sqrt((1-a)/2)>=1/2. The two inverses in (23) and in the definition
of hvec are bounded absolutely. The elementary inverse difference
identity thus gives
  ||g/a-hvec||=O(a)||d||,                                   (24)
uniformly in n, despite arbitrarily small lower eigenvalues. Equations
(22)--(24) imply e0^2/a^2=A_n+O(a).

To relate this to the ACTUAL return, undo W in (5). Its exact residual is
  b tensor(omega-tau)-ell B tensor G V G,
  B=sqrt(b)X_R sqrt(b).                                     (25)
The explicit spectral decomposition of b gives
  ||b-b0||_1=2epsilon^2,
  ||sqrt(b)-b0||_op<=2epsilon,
  ||B-v b0||_1=O(epsilon),                                  (26)
because b0 X_R b0=v b0 and sqrt(b) has norm at most one.
Also ||G V G||_1<=Tr tau=1, ||omega-Pi||_1=2epsilon, and
  |1-ell|=O(epsilon)
with an absolute constant (z<=1/20 and c=1-2epsilon^2, r=1-2epsilon).
Using trace-norm multiplicativity and the triangle inequality in (25),
  |e-||Pi-tau-v G V G||_1|=O(epsilon).
Since tau+G V G=2G Pi G and 1-v=O(a^2),
  |e-e0|=O(a^2+epsilon).                                    (27)
This proves e^2/a^2=A_n+o(1) uniformly.

The identical calculation applies to EVERY endpoint-class output, since
its actual tau_s has dimension two and s_S<=a. For a pure source and b0,
  Pi'-tau_s-v G_s V'G_s
    =[-s_S X+(1-v sqrt(1-s_S^2))Z]/2,
using G_s V'G_s=sqrt(1-s_S^2)Z/2. Therefore uniformly,
  e_S=sqrt(s_S^2+(1-v sqrt(1-s_S^2))^2)+O(epsilon)
      =s_S+O(a^2+epsilon).                                 (28)
Together with (21) and the output entropy formula this proves
  e_S^2/a^2=(s_S/a)^2+o(1),
  Delta_S/a^2=(s_S/a)^2/2+1/200+o(1).                        (29)
The denominator is bounded below by 1/400 for all sufficiently large m,
independently of n and S. Division and maximization are therefore uniform.
The function x/(x/2+1/200) is increasing for x>=0 and
(s_S/a)^2<=4N_n, attained by C. This proves (18).
At s_S=0, (9), (26) give e_M=1-v+O(epsilon), which by (1) proves (19).
END.

4. A UNIFORM STRICT NUMERICAL SCORE IMPROVEMENT

Theorem 3 (all ranks and a finite eventual improvement).
Along EVERY sequence n=n_m>=2,
  liminf Delta_C/Delta >=4/9,
  liminf e_C^2/Delta >=800/909.                              (30)
Along EVERY sequence n=n_m>=3,
  limsup e^2/Delta <=36/19,
  liminf e_C^2/Delta_C >=800/409,
  liminf [(e_C^2/Delta_C)-(e^2/Delta)] >=476/7771>0.           (31)
Equivalently there exists M<infinity such that for ALL m>=M and ALL n>=3,
  (e_C^2/Delta_C)-(e^2/Delta) >=238/7771.                     (32)
The identity/unitary case n=2 is included in (17),(18),(30), but (31),(32)
are correctly restricted to n>=3. No original above-six quantifier is
claimed settled. The precise settled condition is the possible failure
of bounded coherent compression on this faithful noncentralizer,
irreducible family, and the stated endpoint-class optimum.

Proof. We need a sharper comparison than the inherited coarse bound four.
Set x=1/2 and y=d, and w=sqrt(y/x). For y<x, direct integration yields
  I(y)=[log(x/y)-(x-y)/x]/(x-y)^2,
  [8/(sqrt(x)+sqrt(y))^2]/I(y)
     =4(1-w)^2/[-2log w-1+w^2].                             (33)
The continuous value at w=1 is 2. For 0<w<1,
  -2log w-1+w^2
    =2(1-w)^2+2 integral_w^1 (1-u)^2/u du
    >=2(1-w)^2+(2/3)(1-w)^3.
Hence the ratio in (33) is at most 6/(4-w), and at most 2.
For n>=3, EVERY d_j<=1/3, so w<=sqrt(2/3)<5/6; therefore
  A_n/B_n<=36/19.                                          (34)
Indeed A_n/B_n is a positive weighted average of the ratios (33), with
weights d_j^2 I(d_j)/B_n. This also proves the sharper general A_n<=2B_n.

From N_n>=1/9 and B_n<=1/2,
  (2N_n+1/200)/(B_n+1/200)>=4/9,
  4N_n/(B_n+1/200)>=800/909,
  4N_n/(2N_n+1/200)>=800/409.                               (35)
Use (17), the denominator bounds B_n>=2/9, and the uniform errors.
For n>=3, (34) gives A_n/(B_n+1/200)<=36/19. The difference of the
last bound in (35) and this upper bound is exactly
  800/409-36/19=476/7771.
Uniform convergence gives (30)--(32). No fixed-n limit is substituted
for an arbitrary varying-rank statement. END.

5. INTERPRETATION AND REMAINING ORIGINAL QUESTION

The accepted 1265 obstruction is about maps T=T P_V, with arbitrary quantum
outputs; it does not address a channel retaining |0><f|. Here the explicit
cap-two coherent channel keeps that matrix exactly and retains a positive
fraction of the TRUE Delta even on a noncentralizer variant with [P,Q]!=0.
For n>=3 it improves the actual score uniformly. The dimension reduction
comes from concentrating a SINGLE transverse coupling vector while merging
all other lower modes into the same existing output phase. There is no
head, no uncharged species register, no source-dependent retained operation,
no entropic auxiliary replacement, and no loss-scale pinching hypothesis.
The exact formulas use gamma_m from the actual marginal entropy, which is
of the SAME a^2 order here as the environmental loss; dropping it would
change the limiting score and the claimed optimization.

This also sharpens the old family's coarse asymptotic window: setting the
retained tilt to zero in the proof gives e^2/Delta=A_n/B_n+o(1)<=2+o(1),
uniform in n, and <=36/19+o(1) for n>=3. The zero-tilt coherent binary
output has score 2+o(1). This follows from the same argument and is not
used to relabel a tracial-Q theorem as a noncentralizer theorem.

No score here approaches six: (17),(34) put the input below two and (18)
puts this binary output below two. We have not exhibited, ruled out, or
localized a supplied e^2>(6+eta)Delta input. In particular, neither full
hypothesis 1183.1, unrestricted C(2)=6, an all-encoder lower bound, nor
optimality over channels violating (12) is asserted. A proof for genuine
strict excess still needs a mechanism applying to more than this single
transverse-coupling family. The finite mechanism in Theorem 1b allows fixed nontracial marginals; the
small-loss score comparison uses Q tending to I/2 and asserts no uniform
distance from the centralizer class. This result identifies an exact coherent
boundary beyond phase-discarding and shows that irreducibility and growing
rank in themselves do not block a whole-environment cap two.

A finite replay in this directory checks physical marginals, actual returns,
CPTP completeness and exact scalar identities; numerical outputs are only
corroboration. The uniform quantifiers and optimization are established by
the analytical proof above and are subject to the coordinator's independent
review. Publication belongs to the coordinator.
```

$\square$

## 1273. Source and scope of the append

The environmental profile and controlled unitary continue §1262. The proof below derives the actual marginal entropy term, endpoint-class optimum and rank-uniform score separation.

The mathematical proof and its independent audit have SHA-256 digests `ff38d26f74c74ed2ee5227ca685b7288b88a22fe0e0215ecd7138b544f86d167` and `c023ea592c9b384a1b7b6ca6b29121a80d621539a86e3db9540643c1df555a41`. The asymptotic score result concerns the endpoint-preserving class and the displayed retained tilt. The unrestricted coefficient and above-six localization remain open.

## 追加锚（本行以下为增补区）
