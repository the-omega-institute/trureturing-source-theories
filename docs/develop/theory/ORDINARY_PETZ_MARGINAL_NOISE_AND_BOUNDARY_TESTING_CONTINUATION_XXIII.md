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
