# Ordinary Petz marginal noise and boundary testing — continuation VII

> **Permanent source contract.** This volume uses `generic-v1`. Subsequent additions begin after the final append anchor. Keep published bytes and numbering stable. Formal status is recorded in the main repository.

This volume follows [Continuation VI, §§535–541](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_VI.md#535-a-source-exact-physical-quotient-and-its-supported-reference-decoder) at Theory revision `039de9a31f6bd0fbd4b5e9188d5bd178009d5751`. The predecessor has 4,645 lines. The proof below starts at §542 in a new volume and uses the predecessor's actual environmental quotient and reference decoder. Its sharpness claim is for that decoder, with physical source states and the two successive genuine partial traces. [Earlier general coefficient-four example, VI §469](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_VI.md#469-centralizing-the-source-coefficient-four-and-its-physical-sharpness)

## 542. Sharp coefficient and full curve for the specified ordinary decoder

This append continues §§535–541 (#517), read at Theory pin
`039de9a31f6bd0fbd4b5e9188d5bd178009d5751`; the main-repository
read-only context is `450f36a1b729d372818198480fa763c56077ce92`, in
particular `PetzBenchmarkDecoder.lean`. All logarithms are natural and
trace norms are unhalved. The decoder is precisely (535.6), with the
physical quotient and its reference fixed for each example.

**Theorem 542.1 (optimal decoder curve).** In the nonnegative-weight,
source-exact class of Theorem 536.1, neither the coefficient four nor
any point of the curve

$$q_{\rm dec}^2\le4(1-e^{-\delta})\le4\delta$$

can be uniformly improved. Sharpness holds along faithful physical
examples with a retained qubit, noncommuting actual marginals, unbounded
retained likelihood and positive actual output loss. More precisely,
for every $D_*>0$ there are such examples with
$\delta\to D_*$ and $q_{\rm dec}^2\to4(1-e^{-D_*})$; they can also
be chosen with $\delta=D_*$ exactly. There is a faithful small-loss
sequence with $q_{\rm dec}^2/\delta\to4$.

Proof. First use a rank-one source; §543 makes it faithful with explicit
error bounds. Take $0<t\le1/2$, $0<z<1$, and, in retained-first order
$00,01,10,11$ on $R\otimes L$, set

$$
\begin{gathered}
a=t^4,\quad d=az^2,\quad b=(1-a-d)/2,\quad
c=(1-a^2)/(1+a^2),\quad s_u=2a/(1+a^2),\\
U=\begin{pmatrix}c&-s_u\\s_u&c\end{pmatrix},\qquad
F=I_R\otimes|0\rangle\langle0|_L
       +U\otimes|1\rangle\langle1|_L,\\
s_{\rm ref}=F\operatorname{diag}(a,d,b,b)F^*,\qquad
r_0=|00\rangle\langle00|,\\
\varepsilon=az^2,\quad \lambda=a-\varepsilon,
\quad\mu=b+\varepsilon,\quad
x=\sqrt{\varepsilon(b-a+\varepsilon)}.
\tag{542.1}
\end{gathered}
$$

Here $b>a>0$, $d>0$, and $\lambda>0$. Define $T_\pm$ by replacing
the $00,10$ block of $s_{\rm ref}$ by
$M_\pm=\left(\begin{smallmatrix}a&\pm x\\\pm x&b\end{smallmatrix}\right)$,
leaving the $L=1$ block $U\operatorname{diag}(d,b)U^*$ unchanged.
The eigenvalues of $M_\pm$ are exactly $\lambda,\mu$, since
$\det M_\pm=ab-x^2=\lambda\mu$ and its trace is $a+b$.
Thus $T_\pm$ are faithful densities. Introduce an environmental sign
bit $M$ and put

$$
\rho_0=(r_0/2)\oplus(r_0/2),\qquad
\sigma=(T_+/2)\oplus(T_-/2).
\tag{542.2}
$$

This direct sum is the sign-basis representation of a state on
$R\otimes L\otimes M$. Let $C$ trace $M$, and let $J$ append $I_M/2$.
Then $C\rho_0=r_0$, $C\sigma=s_{\rm ref}$, $\rho_0=Jr_0$, and
$[r_0,s_{\rm ref}]=0$. It is a physical source-exact quotient with
nonnegative weights as in Theorem 536.1.

The spectral weight of $|00\rangle$ on the $\mu$ eigenline of $M_\pm$
is $\kappa=(a-\lambda)/(\mu-\lambda)
=\varepsilon/(b-a+2\varepsilon)$. Cancellation of the fair-bit
logarithms gives the ACTUAL removed entropy

$$
\delta_0=\log a-\langle00|\log T_\pm|00\rangle
=-\log(1-z^2)-\kappa\log(\mu/\lambda)>0.
\tag{542.3}
$$

Strict positivity also follows directly from strict concavity of $\log$:
the two positive spectral weights have mean eigenvalue $a$, and $x>0$.
Since $s_{\rm ref}$ is faithful, the actual ordinary decoder has no
support-completion contribution and, for every $Z$, is

$$
\mathcal D_\sigma(Z)=\bigoplus_{\pm}\frac12
 \sqrt{T_\pm}s_{\rm ref}^{-1/2}Zs_{\rm ref}^{-1/2}\sqrt{T_\pm}.
\tag{542.4}
$$

Its trace is $\operatorname{Tr}Z$, because $(T_++T_-)/2=s_{\rm ref}$;
in particular $\mathcal D_\sigma(s_{\rm ref})=\sigma$ exactly. At $r_0$
it returns $(|v_+\rangle\langle v_+|/2)\oplus
(|v_-\rangle\langle v_-|/2)$, where
$v_\pm=\sqrt{T_\pm}|00\rangle/\sqrt a$ are unit vectors in $L=0$.
For a positive two-by-two matrix,
$\sqrt{M_\pm}=(M_\pm+\sqrt{\lambda\mu}I)/(\sqrt\lambda+\sqrt\mu)$.
Consequently

$$
\begin{aligned}
p:=|\langle10|v_\pm\rangle|^2
 &=\frac{x^2}{a(\sqrt\lambda+\sqrt\mu)^2}
 =z^2\frac{b-\lambda}{a+b+2\sqrt{\lambda\mu}},\\
q_{{\rm dec},0}^{\,2}&=4p.
\tag{542.5}
\end{aligned}
$$

The last equality is the trace distance between unit pure states in
each sign block, followed by summation of the block norms. For fixed
$z\in(0,1)$, writing $D_z=-\log(1-z^2)$,

$$
\delta_0=D_z+O_z(t^4|\log t|),\qquad
p=z^2\{1-2\sqrt{2(1-z^2)}t^2+O_z(t^4)\}.
\tag{542.6}
$$

These estimates are uniform when $z$ ranges over a compact subinterval
of $(0,1)$. Indeed $\kappa=O_z(a)$, $\log(\mu/\lambda)=O_z(|\log t|)$,
and expansion of the denominator in (542.5) gives the stated root term.
Thus every positive scale $D_z$ attains the upper curve in the limit.
The mechanism mixes a sector with reference mass $a\downarrow0$,
carrying order-one source mass, with a sector of reference mass
$b\to1/2$; here $x\sim z\sqrt{a/2}$. It is not equal-mass rare-sector
mixing as in §539.

## 543. Actual marginal loss, noncommutativity and faithful sources

The original physical retained marginals of (542.2) are exactly

$$
P=|0\rangle\langle0|,\qquad
Q=\operatorname{diag}(a,b)+U\operatorname{diag}(d,b)U^*,\qquad
[P,Q]_{01}=(d-b)c s_u\ne0.
\tag{543.1}
$$

Here is an exact eigenvalue calculation that controls the diverging
logarithms without assuming continuity at a singular reference. Set
$A_0=a+d$, $h=2b-a-d=1-2A_0$, $k=b-d$, and
$g=\sqrt{h^2-4k(b-a)s_u^2}$. The small eigenvalue $q$ of $Q$ and
the mass $\eta$ of $|0\rangle$ on its high eigenline obey

$$
\begin{gathered}
q=(1-g)/2
 =A_0+\frac{2k(b-a)s_u^2}{h+g}>A_0>a,\\
\eta=\frac{Q_{00}-q}{1-2q}=O(a^2),\qquad
q=a(1+z^2)+O(a^2),\qquad q<1/2.
\tag{543.2}
\end{gathered}
$$

For example $\det Q=2bA_0+k(b-a)s_u^2$, which proves the expression
for $g$. The diagonal gap is $h+O(a^2)$ and the off-diagonal is $O(a)$,
so the high-line mass is $O(a^2)$; all these estimates are uniform in
$0<z<1$ for sufficiently small $t$. The actual output loss and
likelihood norm therefore satisfy

$$
\begin{aligned}
\Delta_{C,0}
 &=-\log a-D(P\Vert Q)
 =\log(q/a)+\eta\log((1-q)/q)>0,\\
\|Q^{-1/2}PQ^{-1/2}\|
 &=\langle0|Q^{-1}|0\rangle
 =\frac{1-\eta}{q}+\frac{\eta}{1-q}
 \sim\frac1{a(1+z^2)}.
\tag{543.3}
\end{aligned}
$$

In particular, at fixed $z$,
$\Delta_{C,0}=\log(1+z^2)+O_z(t^4)$ and
$\Delta_0=\log((1+z^2)/(1-z^2))+O_z(t^4|\log t|)$.
Along $z=t$ the sharper small-loss information needed below is

$$
\begin{gathered}
\delta_0=t^2+\tfrac12t^4+O(t^6|\log t|),\qquad
p=t^2-2\sqrt2\,t^4+O(t^6),\\
\Delta_{C,0}=t^2+O(t^4),\qquad
\Delta_0=2t^2+O(t^4).
\tag{543.4}
\end{gathered}
$$

For example $\kappa=O(t^6)$ in this regime, whereas $q/a=1+t^2+O(t^4)$.

For faithful physical sources keep the SAME reference, quotient and
decoder and set

$$
\zeta=t^8,\qquad r_\zeta=(1-\zeta)r_0+\zeta I_4/4,\qquad
\rho_\zeta=(r_\zeta/2)\oplus(r_\zeta/2).
\tag{543.5}
$$

Then $\rho_\zeta,\sigma$ are faithful, $\rho_\zeta=Jr_\zeta$ and
$[r_\zeta,s_{\rm ref}]=0$. The actual retained source is
$P_\zeta=(1-\zeta)P+\zeta I_2/2$, so
$[P_\zeta,Q]=(1-\zeta)[P,Q]\ne0$. Positivity and the triangle inequality
for the positive likelihood matrices show that the likelihood
asymptotic in (543.3) is unchanged.

For completeness, the removed entropy is affine in this source:

$$
\begin{gathered}
\delta_\zeta=(1-\zeta)\delta_0+\zeta\delta_{\rm mix},\qquad
\delta_{\rm mix}=\frac14\log\frac{ab}{\lambda\mu}
 =\frac14\{D_z-\log(1+az^2/b)\}.
\tag{543.6}
\end{gathered}
$$

This follows either from (535.5) or from the determinants of $T_\pm$.
Thus $\delta_\zeta-\delta_0=O_z(\zeta)$ at fixed $z$, and it is
$O(\zeta t^2)$ for $z=t$. To bound the output-loss change directly,
let $h_2$ be binary entropy. The source entropies are
$S(r_\zeta)=h_2(3\zeta/4)+(3\zeta/4)\log3$ and
$S(P_\zeta)=h_2(\zeta/2)$. Therefore

$$
\begin{aligned}
|\Delta_{C,\zeta}-\Delta_{C,0}|
\le{}&S(r_\zeta)+S(P_\zeta)
  +\tfrac32\zeta\|\log s_{\rm ref}\|
  +\zeta\|\log Q\|\\
={}&O_z\big(\zeta|\log t|+\zeta\log(1/\zeta)\big).
\tag{543.7}
\end{aligned}
$$

The same estimate holds along $z=t$, with an absolute constant.
Indeed all relevant reference log norms are $O_z(|\log t|)$ at fixed
$z$, and $O(|\log t|)$ along $z=t$: the reference eigenvalues are
$\lambda,\mu,d,b$ (halved for $\sigma$), with $d=t^6$ in the latter
regime, while $q\asymp t^4$. The positive source eigenvalues in (543.5)
also have logarithms $O(|\log t|)$. No logarithm of a zero source
eigenvalue is needed in the rank-one calculation.

Finally $\|r_\zeta-r_0\|_1=3\zeta/2$, and $J$ preserves this norm.
For each fixed reference $\mathcal D_\sigma$ is a linear CPTP map;
contractivity gives

$$
|q_{{\rm dec},\zeta}-q_{{\rm dec},0}|\le3\zeta.
\tag{543.8}
$$

At fixed $z$ the faithful quantities thus obey
$\delta_\zeta=D_z+O_z(t^4|\log t|)$,
$\Delta_{C,\zeta}=\log(1+z^2)+O_z(t^4)$ and
$q_{{\rm dec},\zeta}^2=4z^2+O_z(t^2)$.
Along $z=t$, (543.4) holds for the faithful losses too, and
$q_{{\rm dec},\zeta}^2=4t^2+O(t^4)$.
Both regimes have positive actual output loss for sufficiently small
$t$ and diverging likelihood; the latter regime proves the coefficient
four is sharp.

If an exactly prescribed removed entropy $D_*>0$ is desired, put
$z_*^2=1-e^{-D_*}$ and choose $z_-<z_*<z_+$ in $(0,1)$. For small $t$,
continuity and the uniform convergence
$\delta_\zeta(t,z)\to D_z$ on $[z_-,z_+]$ give, by the intermediate
value theorem, a $z(t)$ with $\delta_\zeta(t,z(t))=D_*$. Uniform
convergence and strict monotonicity of $D_z$ imply $z(t)\to z_*$.
Equations (542.6), (543.7) and (543.8), uniformly on this interval,
give all the asserted faithful full-curve limits. This completes
Theorem 542.1. $\square$

## 544. Exact product formula and bounded-total-loss sharp asymptotics

**Proposition 544.1 (products of the actual decoder).** For the
rank-one-source fixture (542.1)–(542.2), at every integer $N\ge1$,

$$
q_{{\rm dec},0,N}^{\,2}=4\{1-(1-p)^N\}.
\tag{544.1}
$$

For every source-exact nonnegative-weight instance of §535, the
specified product decoder satisfies, at arbitrary $N$,

$$
q_{{\rm dec},N}^{\,2}\le4(1-e^{-N\delta}).
\tag{544.2}
$$

For the faithful fixture $z=t$, for each finite $K>0$, uniformly in
integers $N\ge1$ with $N\Delta_\zeta\le K$,

$$
\frac{q_{{\rm dec},\zeta,N}^{\,2}}{4(1-e^{-N\delta_\zeta})}
 =1+O_K(t^2),\qquad
\frac{q_{{\rm dec},\zeta,N}^{\,2}}{4(1-e^{-N\Delta_\zeta/2})}
 =1+O_K(t^2).
\tag{544.3}
$$

The first ratio is at most one. In particular, if $Nt^2\to\Lambda>0$,

$$
N\delta_\zeta\to\Lambda,\quad N\Delta_\zeta\to2\Lambda,\quad
q_{{\rm dec},\zeta,N}^{\,2}\to4(1-e^{-\Lambda}).
\tag{544.4}
$$

Proof. Square roots and inverse square roots tensorize, so the product
decoder is the actual ordinary reference-Petz decoder for
$C^{\otimes N},\sigma^{\otimes N}$ on supported inputs. Completions
are immaterial at $r^{\otimes N},s^{\otimes N}$, and the fixture has
faithful $s_{\rm ref}$ in any case. Relative entropy is additive, so
the actual total and removed product losses are exactly $N\Delta$
and $N\delta$. In the rank-one fixture every
sign string has weight $2^{-N}$; in each block both compared states
are pure and their squared overlap is $(1-p)^N$. Summing their
unhalved trace distances proves (544.1).

For (544.2), use the unit Hilbert–Schmidt purifications in Theorem 536.1.
Their one-copy overlap $\omega$ has
$\operatorname{Re}\omega\ge e^{-\delta/2}$; the product overlap is
$\omega^N$, whose modulus is at least $e^{-N\delta/2}$. Partial trace
then proves (544.2). This argument avoids any issue from degeneracies
in the product spectral projections. The product decoder is also
exact on the product reference, by $\mathcal D_\sigma(s)=\sigma$.

For the faithful products, telescoping products of densities and using
contractivity give the explicit stability estimates

$$
|q_{{\rm dec},\zeta,N}-q_{{\rm dec},0,N}|\le3N\zeta,\qquad
|q_{{\rm dec},\zeta,N}^{\,2}-q_{{\rm dec},0,N}^{\,2}|\le12N\zeta.
\tag{544.5}
$$

Along $z=t$, $p=t^2+O(t^4)$,
$-\log(1-p)=t^2+O(t^4)$,
$\delta_\zeta=t^2+O(t^4)$ and
$\Delta_\zeta/2=t^2+O(t^4)$. Also
$\Delta_\zeta\asymp t^2$, so $N\Delta_\zeta\le K$ bounds $Nt^2$.
Replacing either exponent in (544.1) changes it by $O_K(Nt^4)$;
the faithful squared-error change is $O(Nt^8)$ by (544.5).
On a bounded interval of $Nt^2$ the denominators in (544.3) are
bounded below by a positive $K$-dependent multiple of $Nt^2$.
Division proves the uniform relative errors, including when $Nt^2$
tends to zero. Equation (544.4) follows. $\square$

Scope and proof credit. The quotient, support cancellation, decoder
normalization and purification/Jensen bound are those of §§535–536
and the source-exact quotient proof `petz-source-exact-quotient-evidence/proof.txt`
(also supplied as `../petz/proof.txt`); the scalar overlap precedent is
continuation I, Theorem 38.1. The reviewer checks linked after §541
concern that earlier result, not a new review of this append. The
rare-to-order-one spectral fixture (542.1) and the intended sharp limits
were supplied in the present task brief; the displayed root,
marginal, faithful-source and uniform product calculations verify
them independently. The separate small numerical diagnostic checks
the full physical matrices and is not a proof of the limits.

The exact pure-block formula (544.1) applies before faithful mixing;
the faithful conclusion uses (544.5), not a claim of pure faithful
blocks. Uniformity is stated at fixed $z$ away from its endpoints,
or on $z=t$, not on arbitrary paths $z\uparrow1$. The exponential
decoder bound uses removed entropy $N\delta$; replacing it by
$N\Delta$ would miss the factor two in (544.4). These statements
concern this specified reference-ordinary-Petz decoder, not an
infimum over reverse channels. They supply no above-six source,
no universal quotient-selection result and no global assertion about
$C(2)$. Product retained systems are $R^{\otimes N}$, not a single
retained qubit. This is an ordinary analytic append with no Lean or
kernel-verification claim; neither pinned repository was modified.

## 545. Strictly positive retained loss below the decoder-loss scale

**proposition 545.1 (sharp ordinary-decoder curve in total-loss normalization for this family).** In the same source-exact quotient construction take $a=t^4$, $d=at^4$, $b=(1-a-d)/2$ and use the rotation with rational parameter $a^2$ in place of $a$. Keep the environmental perturbation at $\epsilon=az^2$, with its two reference eigenvalues $\lambda=a-\epsilon$ and $\mu=b+\epsilon$. For a fixed $z\in(0,1)$ the total loss $\Delta_\zeta$ after faithful regularization converges to $-\log(1-z^2)$ and the squared decoder error converges to $4z^2$. For $z=t$, the retained loss is strictly positive and asymptotic to $t^4$, while $\delta_\zeta\sim\Delta_\zeta\sim t^2$ and $q_{\rm dec}^2/\Delta_\zeta\to4$. On any bounded $N\Delta_\zeta$ window, the actual product decoder satisfies
$$
q_{{\rm dec},N}^2=4(1-e^{-N\Delta_\zeta})(1+o(1)),
$$
with the relative error uniform over positive integers $N$ in the window.

Proof. The environmental block calculation depends on $d$ and the rotation only through $b\to1/2$. In particular the exact formulas in §542 hold with the new parameters, and on $z=t$ one has $\delta=t^2+O(t^4)$, $p=t^2+O(t^4)$ as before. The actual qubit marginal is $Q=\operatorname{diag}(a,b)+U\operatorname{diag}(d,b)U^*$. Its diagonal shift from $\operatorname{diag}(a+d,2b)$ is $O(a^4)$, the off-diagonal is nonzero of order $a^2$, and the diagonal gap tends to one. The two-dimensional eigenvalue formula therefore gives $\lambda_{\min}Q=a+d+O(a^4)$ and mass $O(a^4)$ of $|0\rangle$ in the upper eigenline. Thus the pure-source retained loss satisfies
$$
\Delta_C=\log(1+t^4+O(a^3))+O(a^4|\log t|)=t^4+o(t^4).
$$
The smallest reference and compressed eigenvalues remain bounded below by a fixed power of $t$ on both regimes, so the same faithful regularization $\zeta=t^8$ changes each relative-entropy loss by $O(t^8|\log t|)$ and preserves the displayed limits. It also preserves the noncommuting retained marginals and diverging retained likelihood. At fixed $z$ this yields the total-loss limit. On $z=t$, $\Delta_\zeta=t^2+O(t^4)$ and $-\log(1-p)=t^2+O(t^4)$. The product squared-error perturbation is $O(Nt^8)$. On bounded $N\Delta_\zeta$, the exponential difference is $O(Nt^4)$ while $1-e^{-N\Delta_\zeta}$ is bounded below by a window-dependent positive multiple of $Nt^2$. Division proves the uniform relative approximation, including the regime $Nt^2\to0$. $\square$

The decoder still acts on the physical quotient output $R\otimes L$, and $\Delta_C$ comes from the further physical trace to $R$. The total-loss equality scale here concerns the same prescribed decoder and supplies a second regime alongside §544.


## 546. Attained collective testing risk for the same source and return

**corollary 546.1 (all priors).** Test the physical source against its return under the specified ordinary decoder, with source prior $\pi\in[0,1]$. Before faithful mixing, for $N$ copies the least Bayes error is
$$
\frac{1-\sqrt{1-4\pi(1-\pi)(1-p)^N}}2 .
$$
In the faithful family of §545 along $z=t$ and $N\Delta_\zeta\to\Lambda\in[0,\infty)$, this converges uniformly in $\pi$ to the same expression with $(1-p)^N$ replaced by $e^{-\Lambda}$.

Proof. The sign-word flags have the same probabilities under the two hypotheses. After reading them, the conditional states are pure and their squared overlap is $(1-p)^N$. On their span the difference of the two prior-weighted projections has determinant $-\pi(1-\pi)[1-(1-p)^N]$ and trace $2\pi-1$. Its trace norm gives the displayed risk, attained by measuring its positive and negative spectral projections with arbitrary completion on the orthogonal complement. Allowing joint measurements across flags cannot lower the risk because the hypotheses are block diagonal in those flags. After faithful mixing, the trace perturbation of each hypothesis is $O(N\zeta)$, so the optimal risk changes by at most $O(N\zeta)$ uniformly in the prior. Section 545 gives $(1-p)^N\to e^{-\Lambda}$ and $N\zeta\to0$. $\square$

## 追加锚（本行以下为增补区）

## 547. Native and recomputed ordinary-Petz experiments: the comparison being obstructed

This append continues §§542–546. Its fixed Theory reference is ccaaf0f412b0353fadb90bb08b6f2fca4f0f09b4 in /Users/macstudio/omega/trureturing-source-theories. The specific antecedents are continuation VI, §§504–506 and §§535–541, and continuation VII, §§542–546. All logarithms are natural; all displayed trace norms are unhalved unless a factor one half is written.

For physical densities $\rho,\sigma$ on $R\otimes E$, let

$$
\begin{gathered}
P=\operatorname{Tr}_E\rho,\qquad Q=\operatorname{Tr}_E\sigma,\qquad
B=Q^{-1/2}PQ^{-1/2},\qquad W=B\otimes I_E,\\
Y=\sqrt{\sigma}W\sqrt{\sigma},\qquad
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q).
\end{gathered}
\tag{547.1}
$$

All inverses are supported inverses; the examples below have faithful $Q$ and faithful references. The native binary experiment has labels $(\rho,Y)$. An environment-only quotient $C$ leaves $R$ untouched. Write $r=C\rho$, $s=C\sigma$, and recompute the ordinary benchmark

$$
Y_C=\sqrt{s}(B\otimes I_{E'})\sqrt{s},\quad
\Delta_C=D(r\Vert s)-D(P\Vert Q),\quad
\delta=\Delta-\Delta_C.
\tag{547.2}
$$

The quotient experiment has labels $(r,Y_C)$. Marginal preservation by $C$ explains the same $P,Q,B$ in both definitions. These are normalized experiments: for example $\operatorname{Tr}Y=\operatorname{Tr}(W\sigma)=\operatorname{Tr}(BQ)=1$.

**Definition 547.1 (arbitrary common forward deficiency).** For $N\ge1$ put

$$
\begin{aligned}
\alpha_N^\to
&=\inf_{\Phi\ {\rm CPTP}}\max\left\{
\frac12\|\Phi(\rho^{\otimes N})-r^{\otimes N}\|_1,\
\frac12\|\Phi(Y^{\otimes N})-Y_C^{\otimes N}\|_1
\right\},\\
\alpha_N^\leftarrow
&=\inf_{\Psi\ {\rm CPTP}}\max\left\{
\frac12\|\Psi(r^{\otimes N})-\rho^{\otimes N}\|_1,\
\frac12\|\Psi(Y_C^{\otimes N})-Y^{\otimes N}\|_1
\right\}.
\end{aligned}
\tag{547.3}
$$

A channel in each infimum is the same for the two labels. It may act jointly on all available systems, change the retained registers, randomize flags, and couple copies. Thus a lower bound on $\alpha_N^\to$ also holds for any more restrictive class of physical comparison channels. The construction of the experiments themselves always uses one fixed physical retained qubit $R$ per copy. In products the retained register is $R^{\otimes N}$.

**Lemma 547.2 (testing obstruction).** Define

$$
G_N=\|r^{\otimes N}-Y_C^{\otimes N}\|_1
       -\|\rho^{\otimes N}-Y^{\otimes N}\|_1.
\tag{547.4}
$$

Then $\alpha_N^\to\ge(G_N)_+/4$. The equal-prior optimal Bayes error in the native experiment minus that in the quotient experiment is exactly $G_N/4$.

Proof. If a common forward channel has both half-trace errors at most $a$, the triangle inequality and trace contraction on Hermitian operators give

$$
\|r^{\otimes N}-Y_C^{\otimes N}\|_1
\le 2a+\|\Phi(\rho^{\otimes N}-Y^{\otimes N})\|_1+2a
\le 4a+\|\rho^{\otimes N}-Y^{\otimes N}\|_1.
$$

Take the infimum. For normalized densities $u,v$, the equal-prior optimal error is $1/2-\|u-v\|_1/4$, attained by the positive spectral projection of $u-v$. Subtraction gives the risk identity. $\square$

## 548. A physical hard block with zero removed entropy and an exact ordinary reverse decoder

Let $R,L$ be qubits, in retained-first order $00,01,10,11$, and let $G$ be an environmental classical sign bit with orthonormal labels $+,-$. Set

$$
\begin{gathered}
p=\frac34,\quad
\psi=\sqrt{p}\,|00\rangle+\sqrt{1-p}\,|11\rangle,\quad
\psi'=\sqrt{1-p}\,|00\rangle-\sqrt{p}\,|11\rangle,\\
r=|\psi\rangle\langle\psi|,\qquad s=I_4/4,\qquad
H=|\psi'\rangle\langle\psi'|-|01\rangle\langle01|,\qquad h=\frac12,\\
K_\pm=\sqrt{I_4\pm hH},\qquad
T_\pm=(I_4\pm hH)/4,\qquad
\sigma_h=(T_+/2)\oplus(T_-/2),\\
Jx=(x/2)\oplus(x/2),\qquad \rho_h=Jr.
\end{gathered}
\tag{548.1}
$$

The direct sums are the sign-basis representation on $R\otimes L\otimes G$. Here $C=\operatorname{id}_{RL}\otimes\operatorname{Tr}_G$ traces only $G$, and $J$ appends $I_G/2$. In particular $CJ=\operatorname{id}$, $C\sigma_h=s$ and $C\rho_h=r$. Since $H$ has eigenvalues $0,1,-1,0$ in the basis $\psi,\psi',01,10$, both $T_\pm$ are faithful densities. The reference $\sigma_h$ has smallest eigenvalue $1/16$.

**Proposition 548.1 (true marginals, benchmarks and reverse map).** The actual retained marginals are

$$
P=\begin{pmatrix}3/4&0\\0&1/4\end{pmatrix},\qquad
Q=I_2/2,\qquad
W_C=(2P)\otimes I_L=\operatorname{diag}(3/2,3/2,1/2,1/2).
\tag{548.2}
$$

Thus $[P,Q]=0$ and $[r,s]=0$. Write

$$
y=Y_{C,h}=sW_C=P\otimes I_L/2
       =\operatorname{diag}(3/8,3/8,1/8,1/8).
\tag{548.3}
$$

The actual ordinary reference-Petz decoder for $C,\sigma_h$ is the CPTP instrument

$$
\mathcal D_h(x)=\frac12 K_+xK_+\ \oplus\ \frac12 K_-xK_-,
\qquad
\mathcal D_h(r)=\rho_h,\qquad
\mathcal D_h(y)=Y_h,
\tag{548.4}
$$

where $Y_h=\sqrt{\sigma_h}(W_C\oplus W_C)\sqrt{\sigma_h}$. Consequently it maps both quotient labels to the native labels exactly.

Proof. Tracing $r$ over $L$ gives (548.2); tracing $s$ gives $Q$. These are also the original marginals because $C$ traces only an environmental bit. In each sign block $\sqrt{\sigma_h}=K_\pm/(2\sqrt2)$, whereas $s^{-1/2}=2I_4$. Substitution into

$$
\mathcal D_h(x)=\sqrt{\sigma_h}\,
C^*(s^{-1/2}xs^{-1/2})\sqrt{\sigma_h}
$$

gives (548.4) on every operator, with no support completion needed. The map is CP and trace preserving because $(K_+^2+K_-^2)/2=I_4$. Since $H\psi=0$, both $K_\pm$ fix $\psi$, so $\mathcal D_h(r)=Jr$. Formula (548.3) gives the benchmark identity by direct multiplication. The decoder is generally a joint reference-dependent channel; the quotient and reset, rather than this decoder, are asserted to act only on the environment. $\square$

**Proposition 548.2 (actual entropy losses).** With $H_2(p)=-p\log p-(1-p)\log(1-p)$,

$$
\begin{gathered}
D(\rho_h\Vert\sigma_h)=D(r\Vert s)=\log4,\qquad \delta_h=0,\\
D(P\Vert Q)=\log2-H_2(p),\\
\Delta_h=\Delta_{C,h}=\log2+H_2(3/4)
       =\frac34\log(16/3)>0.
\end{gathered}
\tag{548.5}
$$

Proof. In each sign block $\psi$ is an eigenvector of $\sigma_h$ with eigenvalue $1/8$, while the corresponding nonzero source eigenvalue is $1/2$. Their ratio is four. The quotient calculation uses the eigenvalue $1/4$ of $s$ on $\psi$. The retained relative entropy is the displayed binary formula. Subtraction proves (548.5), using the actual total loss rather than an auxiliary parameter. $\square$

## 549. Exact strict contraction of the source–benchmark contrast

**Theorem 549.1 (single-copy obstruction to every forward channel).** For (548.1),

$$
\begin{gathered}
e_{C,h}:=\|r-y\|_1=\frac12+\frac{\sqrt{13}}4,\qquad
e_h:=\|\rho_h-Y_h\|_1
       =\frac12+\frac{\sqrt{649}+\sqrt{1033}}{64},\\
g:=e_{C,h}-e_h
=\frac{4\sqrt{13}-(\sqrt{649}+\sqrt{1033})/4}{16}>0,\\
\alpha_1^\to\ge g/4,\qquad \alpha_1^\leftarrow=0.
\end{gathered}
\tag{549.1}
$$

Numerically $g=0.0011410100270849988\ldots$ and $g/4=0.0002852525067712497\ldots$.

Proof. In the orthonormal basis $\psi,\psi',01,10$, the difference $D=r-y$ has its first block

$$
D_{\rm even}=\frac1{16}
\begin{pmatrix}11&-\sqrt3\\-\sqrt3&-3\end{pmatrix},
\tag{549.2}
$$

and its remaining entries are $-3/8,-1/8$. On the even block $K_\pm=\operatorname{diag}(1,\sqrt{1\pm h})$. At a scalar $u>0$ the congruence of (549.2) is

$$
D(u)=\frac1{16}
\begin{pmatrix}11&-\sqrt{3u}\\-\sqrt{3u}&-3u\end{pmatrix}.
$$

Its determinant is $-36u/256<0$, so its two eigenvalues have opposite signs. Consequently

$$
\|D(u)\|_1=\frac{f(u)}{16},\qquad
f(u)=\sqrt{9u^2+78u+121},\qquad
f''(u)=-\frac{432}{f(u)^3}<0.
\tag{549.3}
$$

The two native sign blocks of $\rho_h-Y_h$ are $K_\pm D K_\pm/2$. Their even-block norm contributions sum to $[f(1+h)+f(1-h)]/32$. On $01$ the negative contributions are $-(3/8)(1\mp h)$ before the factor one half; their averaged absolute contribution is $3/8$. On $10$ the total absolute contribution is $1/8$. Thus all off-block contributions sum to $1/2$ in both experiments.

Finally

$$
f(1)=4\sqrt{13},\qquad
f(1/2)=\sqrt{649}/2,\qquad
f(3/2)=\sqrt{1033}/2.
$$

Strict concavity at the two distinct points $1-h,1+h$ proves $g>0$ and all norm formulas. Lemma 547.2 yields the forward lower bound; (548.4) yields the zero reverse deficiency. The forward argument imposes no requirement that the channel be the prescribed $C$. $\square$

## 550. An exact rare environmental flag preserving both retained marginals

Introduce an environmental flag $F$ with orthonormal labels $h,c$. It is retained by $C$. In the hard sector use (548.1). In the common sector use

$$
r_c=y=P\otimes I_L/2,\qquad s_c=s=I_4/4,\qquad
\rho_c=Jy,\qquad \sigma_c=Js=I_8/8.
\tag{550.1}
$$

The common retained source and reference marginals are again $P,Q$. Its quotient benchmark is $y$, and its native benchmark is $Jy=\rho_c$. Since $D(y\Vert s)=D(P\Vert Q)$, both its actual total loss and its removed entropy vanish.

For $0<t<1$ define, in flag order,

$$
\begin{aligned}
\rho_t&=t\rho_h\oplus(1-t)Jy,&
\sigma_t&=t\sigma_h\oplus(1-t)Js,\\
r_t=C\rho_t&=tr\oplus(1-t)y,&
s_t=C\sigma_t&=ts\oplus(1-t)s.
\end{aligned}
\tag{550.2}
$$

This is a state construction on the fixed physical space $R\otimes L\otimes F\otimes G$, with $R$ still a qubit. The direct sums describe states diagonal in $F$; they do not replace $R$ by a selected subspace. The quotient traces only $G$, and $J$ resets only $G$ to its fair law. On general operators $C$ keeps all coherences in $F$.

**Proposition 550.1 (flag laws and exact losses).** The actual retained marginals of (550.2) are exactly $P,Q$, independently of $t$. The native and recomputed benchmarks are

$$
Y_t=tY_h\oplus(1-t)Jy,\qquad
Y_{C,t}=ty\oplus(1-t)y.
\tag{550.3}
$$

All four experiment labels $\rho_t,Y_t,r_t,Y_{C,t}$ have the same retained flag law $(t,1-t)$. Moreover

$$
\rho_t=Jr_t,\qquad [r_t,s_t]=0,\qquad
\delta_t=0,\qquad \Delta_t=\Delta_{C,t}=t\Delta_h.
\tag{550.4}
$$

The actual reference-Petz decoder $\mathcal D_t$ acts as $\mathcal D_h$ in the hard flag block and $J$ in the common flag block, and maps both labels exactly.

Proof. Both conditional source marginals equal $P$ and both conditional reference marginals equal $Q$, so mixing does not change them or $W$. Square roots of a flagged reference show that its native benchmark has exactly the weights in (550.3); each conditional benchmark has trace one. The same calculation applies after $C$.

For equal flag laws, relative entropy of flagged densities is the weighted sum of the conditional relative entropies: the $\log t$ and $\log(1-t)$ terms cancel. In particular

$$
D(\rho_t\Vert\sigma_t)
=t\log4+(1-t)D(P\Vert Q)
=D(r_t\Vert s_t).
$$

Subtracting the same $D(P\Vert Q)$ proves (550.4). For the decoder, cancellation of the reference flag weights gives, on the entire quotient matrix algebra and in sign-ordered output coordinates,

$$
\widehat K_\pm=K_\pm\oplus I_4,\qquad
\mathcal D_t(Z)=
\frac12\widehat K_+Z\widehat K_+
\ \oplus\ \frac12\widehat K_-Z\widehat K_-.
\tag{550.5}
$$

Here the inner direct sums index the hard/common flag. This formula is CPTP because the averaged squared Kraus factors sum to identity. It is the actual reference-Petz decoder and needs no flag dephasing. Its restriction to the prepared flag-diagonal labels is the asserted blockwise map. $\square$

## 551. Arbitrary collective forward obstruction and its exact Poisson testing limit

For $k\ge1$ define the hard conditional contrast gap

$$
d_k=\|r^{\otimes k}-y^{\otimes k}\|_1
       -\|\rho_h^{\otimes k}-Y_h^{\otimes k}\|_1,
\qquad d_0=0.
\tag{551.1}
$$

The exact reverse channel $\mathcal D_h^{\otimes k}$ implies $0\le d_k\le2$ for every $k$, and $d_1=g$.

**Theorem 551.1 (exact flagged contrast and Poisson limit).** For the experiments (550.2)–(550.3),

$$
\begin{aligned}
G_{N,t}
&=\sum_{k=0}^N {N\choose k}t^k(1-t)^{N-k}d_k\\
&\ge Nt(1-t)^{N-1}g,\qquad
\alpha_{N,t}^\to\ge\frac{Nt(1-t)^{N-1}g}{4},\qquad
\alpha_{N,t}^\leftarrow=0.
\end{aligned}
\tag{551.2}
$$

If $t\downarrow0$ and integers $N=N(t)$ satisfy $Nt\to\lambda\in(0,\infty)$, then

$$
\begin{gathered}
N\Delta_t\longrightarrow\lambda\Delta_h,\qquad
G_{N,t}\longrightarrow
\mathcal G(\lambda):=e^{-\lambda}\sum_{k=0}^\infty\frac{\lambda^k}{k!}d_k,\\
\mathcal G(\lambda)\ge\lambda e^{-\lambda}g>0,\qquad
\liminf\alpha_{N,t}^\to\ge\frac{\mathcal G(\lambda)}4
\ge\frac{\lambda e^{-\lambda}g}{4}.
\end{gathered}
\tag{551.3}
$$

The equal-prior optimal Bayes risk difference converges exactly to $\mathcal G(\lambda)/4$. This series specifies the exact testing limit; it is not asserted to equal the optimal channel deficiency.

Proof. Read the retained environmental flag word. Its probability under either label is $t^k(1-t)^{N-k}$ if it contains $k$ hard positions. After permuting tensor factors into hard and common groups, the quotient conditional labels are

$$
r^{\otimes k}\otimes y^{\otimes(N-k)},\qquad
y^{\otimes k}\otimes y^{\otimes(N-k)}.
$$

The native conditional labels are

$$
\rho_h^{\otimes k}\otimes(Jy)^{\otimes(N-k)},\qquad
Y_h^{\otimes k}\otimes(Jy)^{\otimes(N-k)}.
$$

Tensoring a Hermitian difference with a density preserves its trace norm. Norms add over the orthogonal flag blocks. There are $\binom{N}{k}$ words with hard count $k$, proving the exact sum in (551.2). Every summand is nonnegative by the exact reverse decoder; the $k=1$ term alone gives the lower bound. Lemma 547.2 applies even to channels that do not preserve the flags.

The binomial hard count converges in distribution to a Poisson variable of mean $\lambda$. For each fixed $k$ its mass converges to $e^{-\lambda}\lambda^k/k!$. Tightness of the counts, together with $0\le d_k\le2$, permits truncation of the sum uniformly and proves (551.3). For example, the tail beyond $M$ contributes at most twice the count-tail probability, which is uniformly small by the bounded mean and then $M\to\infty$. The $k=1$ Poisson term gives strict positivity.

The optimal effects are physical collective effects conditional on the kept flag word. In each quotient word use the positive spectral projection of $r^{\otimes k}-y^{\otimes k}$ on the hard positions, tensored with identity on the common positions, then undo the permutation. In each native word use the positive spectral projection of $\rho_h^{\otimes k}-Y_h^{\otimes k}$, again tensored with the common identity. Choose any effect on zero contrast blocks. Their direct sums over words attain the two global Helstrom norms. The native effects can also be chosen block diagonal in the sign labels. Off-diagonal effects between distinct flag words cannot improve either risk because both labels are block diagonal. $\square$

## 552. Faithful regularization with unchanged marginals and unchanged benchmarks

Keep the references, channels, flag law and $y$ fixed. In the hard block replace $r$ by

$$
x_\varepsilon=(1-\varepsilon)r+\varepsilon y,\qquad
0<\varepsilon<1.
\tag{552.1}
$$

Set

$$
\begin{aligned}
\rho_{t,\varepsilon}&=tJx_\varepsilon\oplus(1-t)Jy,&
r_{t,\varepsilon}&=tx_\varepsilon\oplus(1-t)y,\\
\sigma_{t,\varepsilon}&=\sigma_t,&s_{t,\varepsilon}&=s_t.
\end{aligned}
\tag{552.2}
$$

Since $y\ge I_4/8$, $x_\varepsilon\ge\varepsilon I_4/8$. Hence $\rho_{t,\varepsilon}$ is faithful, as are $\sigma_t,r_{t,\varepsilon},s_t$. Every conditional source still has retained marginal $P$. Thus the actual $P,Q,W$ and both benchmarks (550.3) are exactly unchanged. Also $\rho_{t,\varepsilon}=Jr_{t,\varepsilon}$ and $[r_{t,\varepsilon},s_t]=0$.

**Lemma 552.1 (exact linear source-reset log identity).** For any normalized density $x$ on $R\otimes L$, define the hard removed entropy for the same reference by

$$
\delta_h(x)=D(Jx\Vert\sigma_h)-D(x\Vert s).
$$

Then

$$
\begin{aligned}
\delta_h(x)
&=\operatorname{Tr}Jx(\log Js-\log\sigma_h)\\
&=-\frac12\operatorname{Tr}x\{\log(I_4+hH)+\log(I_4-hH)\}\\
&=-\frac12\log(1-h^2)\operatorname{Tr}(xH^2).
\end{aligned}
\tag{552.3}
$$

In particular

$$
\operatorname{Tr}(yH^2)=\frac9{16},\qquad
c_0:=\delta_h(y)=\frac9{32}\log(4/3)>0,\qquad
\delta_{t,\varepsilon}=t\varepsilon c_0.
\tag{552.4}
$$

Proof. As in VI Lemma 535.1, $D(Jx\Vert Js)=D(x\Vert s)$ because the fair-sign logarithms cancel. Subtracting relative entropies proves the first line of (552.3). This makes the removed entropy linear in the reset source, even though neither individual relative entropy is linear. Here $Js=I_8/8$ and the sign blocks of $\sigma_h$ are $(I_4\pm hH)/8$, proving the second line. The two logarithms commute as functions of $H$; their sum is $\log(I_4-h^2H^2)$. Since $H^2$ is the projection onto $\operatorname{span}\{\psi',01\}$, the last line follows. Finally

$$
\langle\psi',y\psi'\rangle=\frac3{16},\qquad
\langle01,y01\rangle=\frac38,\qquad
\operatorname{Tr}(rH^2)=0.
$$

These give (552.4), including the hard flag weight $t$. This calculation does not assume that $x_\varepsilon$ commutes with $r$ or with $\sigma_h$. $\square$

**Proposition 552.2 (exact actual total and quotient losses).** With $S(x)=-\operatorname{Tr}x\log x$,

$$
\begin{aligned}
\Delta_{C,t,\varepsilon}
 &=t\{\Delta_h-S(x_\varepsilon)\},\\
\Delta_{t,\varepsilon}
 &=t\{\Delta_h-S(x_\varepsilon)+\varepsilon c_0\}.
\end{aligned}
\tag{552.5}
$$

Consequently, for $\varepsilon=t^3$,

$$
\frac{\Delta_{t,t^3}}t\longrightarrow\Delta_h>0,\qquad
\delta_{t,t^3}=c_0t^4=o(\Delta_{t,t^3}).
\tag{552.6}
$$

Both losses in (552.5) are positive for all sufficiently small $t$.

Proof. The scalar quotient reference gives $D(x_\varepsilon\Vert s)=\log4-S(x_\varepsilon)$. The retained relative entropy remains exactly $D(P\Vert Q)$, and the common block contributes precisely that value before subtraction. The hard entropy identity (552.3) proves both formulas. No flag-entropy term survives, since source and reference have identical flag laws.

The elementary entropy-of-mixture bound gives

$$
0\le S(x_\varepsilon)
\le H_2(\varepsilon)+\varepsilon S(y)
=H_2(\varepsilon)+\varepsilon\Delta_h
=O(\varepsilon\log(1/\varepsilon)).
\tag{552.7}
$$

Thus $S(x_\varepsilon)\to0$, proving positivity and (552.6).

For a fully explicit spectral evaluation, the four eigenvalues of $x_\varepsilon$ are $3\varepsilon/8,\varepsilon/8$ and

$$
\ell_\pm(\varepsilon)
=\frac{1-\varepsilon/2
\pm\sqrt{1-7\varepsilon/4+13\varepsilon^2/16}}2.
\tag{552.8}
$$

Indeed its even block in the $\psi,\psi'$ basis is
$\left(\begin{smallmatrix}1-11\varepsilon/16&\sqrt3\,\varepsilon/16\\
\sqrt3\,\varepsilon/16&3\varepsilon/16\end{smallmatrix}\right)$.
Formula (552.8), with $S=-\sum\ell\log\ell$, also makes (552.5) an explicit scalar expression. $\square$

## 553. Stability of the collective testing obstruction under faithful mixing

**Theorem 553.1 (faithful forward lower bound and the same Poisson limit).** With the benchmarks fixed as in (550.3),

$$
\begin{aligned}
\|r_{t,\varepsilon}^{\otimes N}-r_t^{\otimes N}\|_1
&\le Nt\varepsilon e_{C,h}\le2Nt\varepsilon,\\
\|\rho_{t,\varepsilon}^{\otimes N}-\rho_t^{\otimes N}\|_1
&\le Nt\varepsilon e_{C,h}\le2Nt\varepsilon.
\end{aligned}
\tag{553.1}
$$

If $G_{N,t,\varepsilon}$ denotes the faithful testing contrast, then

$$
\begin{gathered}
|G_{N,t,\varepsilon}-G_{N,t}|
\le2Nt\varepsilon e_{C,h}\le4Nt\varepsilon,\\
\alpha_{N,t,\varepsilon}^\to
\ge\frac14\left[
Nt(1-t)^{N-1}g-2Nt\varepsilon e_{C,h}
\right]_+.
\end{gathered}
\tag{553.2}
$$

In particular, for $\varepsilon=t^3$ and $Nt\to\lambda>0$,

$$
G_{N,t,t^3}\longrightarrow\mathcal G(\lambda),\qquad
\liminf\alpha_{N,t,t^3}^\to
\ge\mathcal G(\lambda)/4
\ge\lambda e^{-\lambda}g/4>0.
\tag{553.3}
$$

Proof. The one-copy quotient perturbation is exactly
$t\varepsilon\|y-r\|_1=t\varepsilon e_{C,h}$.
The reset $J$ preserves the trace norm of a Hermitian operator, so the native perturbation has the same norm. Telescope the difference of the two $N$-fold products into $N$ terms. Each remaining tensor factor is a density with trace norm one, proving (553.1). Apply the reverse triangle inequality separately to the two source–benchmark norms; the benchmarks did not change. This proves the first line of (553.2), and Lemma 547.2 proves its second line. Finally $Nt\varepsilon=(Nt)t^3\to0$, so the exact ideal limit in Theorem 551.1 also holds after regularization. $\square$

This perturbative proof is needed: the faithful hard decoder no longer maps the hard source exactly, so nonnegativity of every faithful conditional $d_k$ has not been assumed.

## 554. Vanishing ordinary reverse error on the same faithful loss window

**Theorem 554.1 (faithful directional asymmetry).** Use the actual ordinary reference-Petz decoder $\mathcal D_t$ for $C,\sigma_t$, and its $N$-fold product. It maps $Y_{C,t}^{\otimes N}$ to $Y_t^{\otimes N}$ exactly. Its source half-trace error satisfies

$$
\begin{aligned}
\frac12\|\mathcal D_t^{\otimes N}
 (r_{t,\varepsilon}^{\otimes N})-\rho_{t,\varepsilon}^{\otimes N}\|_1
&\le\sqrt{1-e^{-N\delta_{t,\varepsilon}}}\\
&\le\min\{1,\sqrt{N\delta_{t,\varepsilon}}\}.
\end{aligned}
\tag{554.1}
$$

For $\varepsilon=t^3$ and $Nt\to\lambda\in(0,\infty)$,

$$
\begin{gathered}
\Delta_{t,t^3}\to0,\quad
N\Delta_{t,t^3}\to\lambda\Delta_h,\quad
N\delta_{t,t^3}=c_0(Nt)t^3\to0,\\
\alpha_{N,t,t^3}^\leftarrow\to0,\qquad
\liminf\alpha_{N,t,t^3}^\to
\ge\lambda e^{-\lambda}g/4>0.
\end{gathered}
\tag{554.2}
$$

Every source and reference in this sequence is faithful, and every actual retained source/reference marginal equals the fixed $P,Q$ in (548.2).

Proof. The decoder still consists of $\mathcal D_h$ in the hard block and $J$ in the common block; it depends on the unchanged reference, not the regularized source. Benchmark transitivity is exact as in (548.4).

For completeness, its product source estimate can be proved by an explicit overlap. Choose unit Hilbert–Schmidt amplitudes, with columns allowed to carry a sign label, whose hard-block components for the original and decoded states are respectively

$$
N_\pm=\sqrt{t/2}\sqrt{x_\varepsilon},\qquad
M_\pm=\sqrt{t/2}K_\pm\sqrt{x_\varepsilon}.
$$

Their common-block components coincide and have squared norm $1-t$. Thus their Gram states are respectively $\rho_{t,\varepsilon}$ and $\mathcal D_t(r_{t,\varepsilon})$, and both total amplitudes have norm one. Their real overlap is exactly

$$
\begin{gathered}
z_{t,\varepsilon}
=1-t\varepsilon\frac9{16}(1-a_h),\qquad
a_h=\frac{\sqrt{1+h}+\sqrt{1-h}}2,\\
z_{t,\varepsilon}\ge e^{-\delta_{t,\varepsilon}/2}>0.
\end{gathered}
\tag{554.3}
$$

Indeed $(K_++K_-)/2=I_4-(1-a_h)H^2$ and
$\operatorname{Tr}(x_\varepsilon H^2)=9\varepsilon/16$.
If $b_h=-\frac12\log(1-h^2)$, the arithmetic–geometric mean inequality gives $a_h\ge e^{-b_h/2}$. For $\eta=t\varepsilon(9/16)\in[0,1]$, scalar convexity of the exponential gives

$$
z_{t,\varepsilon}=1-\eta+\eta a_h
\ge1-\eta+\eta e^{-b_h/2}
\ge e^{-\eta b_h/2}
=e^{-\delta_{t,\varepsilon}/2}.
$$

Vectorizing the amplitudes provides unit purifications. The $N$-copy overlap is $z_{t,\varepsilon}^N$. Pure-state half-trace distance is $\sqrt{1-z_{t,\varepsilon}^{2N}}$; partial trace contracts it. This proves (554.1), and also verifies directly the overlap-product mechanism of VI Theorem 536.1 and VII Proposition 544.1 in the present faithful family. Equations (552.6), (553.3) and (552.4) now imply (554.2). $\square$

Thus source exactness, commuting quotient source/reference, $\delta=o(\Delta)$, and vanishing ordinary reverse error do not imply two-direction comparison of the native and recomputed benchmark experiments on bounded actual $N\Delta$ windows. The failure persists for arbitrary collective forward channels.

## 555. A complementary dimension-free sufficient condition from benchmark domination

Here return to the general source-exact setting of VI §§535–536: $\rho=Jr$, $s=C\sigma$, $A=Js$, and the real spectral weights for $\rho,A,\sigma$ are nonnegative. In particular $[r,s]=0$ is sufficient. The joint source/reference need not have a spectral floor.

**Proposition 555.1 (dominated benchmark).** Suppose in addition that, for a finite $\kappa\ge1$,

$$
Y_C\le\kappa r.
\tag{555.1}
$$

Let

$$
v_\kappa=2\kappa(1-e^{-\delta/2})\le\kappa\delta,\qquad
Y_A=JY_C.
$$

For every $N\ge1$, the environment-only common channels $C^{\otimes N}$ and $J^{\otimes N}$ map the source labels exactly and satisfy

$$
\begin{aligned}
\frac12\|C^{\otimes N}(Y^{\otimes N})-Y_C^{\otimes N}\|_1
&\le\min\{1,\sqrt{Nv_\kappa}\},\\
\frac12\|J^{\otimes N}(Y_C^{\otimes N})-Y^{\otimes N}\|_1
&\le\min\{1,\sqrt{Nv_\kappa}\}.
\end{aligned}
\tag{555.2}
$$

Consequently $N\kappa\delta\to0$ is a dimension-free sufficient condition for vanishing two-direction errors in this class.

Proof. On $\operatorname{supp}A$ put $K=A^{-1/2}\rho A^{-1/2}$ and $D_0=\sqrt{\sigma}-\sqrt A$. The source-reset identities give $\operatorname{Tr}(KA)=\operatorname{Tr}(K\sigma)=1$, so the source amplitudes $\sqrt A\sqrt K,\sqrt{\sigma}\sqrt K$ have norm one. To recall the nonnegative-weight argument in full, let $E_a,\Pi_\lambda$ be the full positive spectral projections of $A,\sigma$ and put $w_{\lambda,a}=\operatorname{Re}\operatorname{Tr}(\rho\Pi_\lambda E_a)$. The supported source-reset log identity gives

$$
\sum w_{\lambda,a}=1,\qquad
\sum w_{\lambda,a}\log\sqrt{\lambda/a}=-\delta/2,\qquad
\operatorname{Re}\operatorname{Tr}(K\sqrt A\sqrt{\sigma})
=\sum w_{\lambda,a}\sqrt{\lambda/a}.
$$

For nonnegative $w_{\lambda,a}$, scalar Jensen gives real overlap at least $e^{-\delta/2}$. If $[r,s]=0$ then $[\rho,A]=0$, and $w_{\lambda,a}=\operatorname{Tr}(\Pi_\lambda E_a\rho)\ge0$, proving the stated sufficient case. Hence

$$
\operatorname{Tr}(KD_0^2)
=2-2\operatorname{Re}\operatorname{Tr}(K\sqrt A\sqrt{\sigma})
\le2(1-e^{-\delta/2}).
\tag{555.3}
$$

Let $H_s$ be the quotient reference support and $H_A$ the support of $A$. Congruencing (555.1) by $s^{-1/2}$ gives
$H_sW_CH_s\le\kappa s^{-1/2}rs^{-1/2}$.
Lifting blockwise by $C^*$ and restricting to $H_A$ yields
$H_AWH_A\le\kappa K$.
Both roots in $D_0$ vanish on the complement of $H_A$, by the support lemma in VI §535. Positivity therefore gives

$$
\|D_0\sqrt W\|_2^2
=\operatorname{Tr}(WD_0^2)
\le\kappa\operatorname{Tr}(KD_0^2)
\le v_\kappa.
\tag{555.4}
$$

The benchmark amplitudes $\sqrt{\sigma}\sqrt W,\sqrt A\sqrt W$ have norm one and Gram states $Y,Y_A$. Their real overlap is at least $1-v_\kappa/2$. Thus their Gram-state root fidelity is at least $(1-v_\kappa/2)_+$, and their product half-trace distance is at most

$$
\sqrt{1-(1-v_\kappa/2)_+^{2N}}
\le\min\{1,\sqrt{Nv_\kappa}\}.
$$

The block product root gives $Y_A=JY_C$, as in VI Theorem 505.2. Apply trace contraction by $C^{\otimes N}$ and $CY_A=Y_C$ for the forward bound; use $JY_C=Y_A$ for the reverse bound. Both source bounds are zero because $C\rho=r$ and $Jr=\rho$. No dimension or likelihood norm enters. $\square$

The singular hard source admits no finite $\kappa$ in (555.1), because $y$ has support outside $r$. For the faithful flagged family, the smallest possible domination constant is exactly $\kappa=1/\varepsilon$: the inequality follows from $x_\varepsilon\ge\varepsilon y$, and equality of the ratio on $|01\rangle$ proves necessity in the hard block. Therefore

$$
N\kappa\delta_{t,\varepsilon}=c_0Nt\longrightarrow c_0\lambda>0.
$$

The sufficient smallness condition in Proposition 555.1 fails on the window where the obstruction persists. This is consistent with, and complementary to, the bounded-core relative-order sufficient bounds of VI §§504–506.

## 556. Scope, provenance and audit boundary

The result is an obstruction to comparison of the native ordinary benchmark experiment $(\rho,Y)$ with the physically quotiented experiment $(C\rho,Y_C)$ whose benchmark is recomputed from the actual quotient reference and unchanged physical retained marginals. It is not an obstruction for the reference-pair experiments $(\rho,\sigma)$ and $(C\rho,C\sigma)$: the prescribed $C$ maps that pair forward exactly, and the ordinary reverse decoder maps the reference exactly and the source with error tending to zero here.

The forward lower bound holds over all common joint CPTP channels, including collective channels and channels that alter the kept flags. Exact reverse recovery in the singular model and asymptotically exact reverse recovery in the faithful model are supplied by the specified ordinary reference-Petz decoder.

The retained-qubit strict-excess problem and the unrestricted coefficient-six question $C(2)\le6$ remain unresolved by this append. The hard scores are approximately $e_h^2/\Delta_h=1.56170348745$ and $e_{C,h}^2/\Delta_h=1.56424967479$. In the ideal flagged model the one-copy scores are these values multiplied by $t$. In the faithful flagged model, both one-copy errors are $O(t)$ and $\Delta_{t,t^3}\sim t\Delta_h$, so both scores tend to zero. Thus the exhibited family does not belong to a strict-above-six class and does not settle bidirectional comparison restricted to that class. It supplies no universal selection of environmental quotients.

The proof ingredients inherited from the fixed Theory reference are the physical source-reset entropy identity and supported ordinary decoder in VI §535, the nonnegative spectral-weight overlap bound in VI §536, reverse benchmark transitivity in VI §538, the benchmark amplitude method in VI §§505–506, and the product overlap mechanism and distinction between prescribed-decoder error and optimized deficiency in VII §§542–546. The hard fixture, proposed gap and rare-flag strategy were supplied in the task brief. This append independently derives the physical matrices, entropy identities, strict contraction, arbitrary-channel deficiency bound, exact flagged product/Poisson testing limit, fixed-marginal faithful regularization and complementary domination criterion.

A direct finite-matrix diagnostic checked the hard source decoder, the independently formed ordinary benchmark, both physical marginals, the zero removed entropy and the actual total loss. The largest absolute residual among those identities was $2.96\times10^{-16}$ in double precision. The conditional contrast gaps for $k=1,2,3$ were respectively approximately $0.001141010027085$, $0.000083715864106$, and $0.000005112160096$. Direct faithful-matrix entropy calculations at $t=0.2,0.1,0.03$ with $\varepsilon=t^3$ agreed with (552.4)–(552.5) within $10^{-14}$. These diagnostics are supplementary; the equalities, strict positivity, product bounds and limits are proved above analytically. No Git mutation, worktree creation, build, ingestion, Lean verification or kernel verification was performed.

The deliverable consists of this manuscript and the required runner result envelope and completion sentinel. No additional manuscript report, copied source tree or generated test file was created.

## 557. A strict collective testing gap at every interior prior

For the hard block above, write $R_k=|\psi\rangle\langle\psi|^{\otimes k}$ and $Y_k=y^{\otimes k}$. For a source prior $\pi\in[0,1]$, let $D_k(\pi)=\pi R_k-(1-\pi)Y_k$. Set
$$
g_k(\pi)=\|D_k(\pi)\|_1-
\|\mathcal D_h^{\otimes k}(D_k(\pi))\|_1
$$
for the hard-block reverse instrument and put $g_0(\pi)=0$.

**Proposition 557.1 (exact prior threshold).** For $k\ge1$, one has $g_k(\pi)>0$ exactly when $1/(1+4^k)<\pi<1$. For the rare-flag family with $Nt\to\lambda>0$, the optimal native Bayes error minus the optimal quotient Bayes error converges uniformly over priors to
$$
\frac{e^{-\lambda}}2\sum_{k\ge1}\frac{\lambda^k}{k!}\,g_k(\pi).
$$
The limit is strictly positive for every $0<\pi<1$ and applies also to the faithful family.

Proof. For $\pi<1$ the rank-one update has one strictly positive eigenvalue precisely when $\pi\langle\psi^{\otimes k},Y_k^{-1}\psi^{\otimes k}\rangle>1-\pi$. The one-copy inverse expectation is $p/(p/2)+(1-p)/((1-p)/2)=4$. Below the threshold and at equality the contrast is nonpositive, so every trace-preserving positive map preserves its trace norm. At $\pi=1$ the same holds by positivity.

Above the threshold, the strictly positive eigenline has a strictly negative orthogonal complement. Let $K_{\mathbf s}$ be the product of the positive, invertible $K_+$ and $K_-$ matrices in a sign word $\mathbf s$. Equality of the total trace contrast under the instrument would require equality in each sign word's trace-norm triangle inequality for the positive and negative parts. Their images have orthogonal support exactly when $K_{\mathbf s}^*K_{\mathbf s}$ leaves the positive line invariant. Averaging over the other signs and taking the difference at the chosen sign shows that each local $H$ must preserve that line.

If $b>0$ is the positive eigenvalue, its eigenvector is proportional to $(bI+(1-\pi)Y_k)^{-1}\psi^{\otimes k}$. It has strictly positive coefficients in every computational word made of $|00\rangle,|11\rangle$. Within this plane in each factor, the local $H$ has simple eigenvectors $\psi,\psi'$. A joint eigenline is a product of these choices. A $\psi'$ factor has opposite signs in its two coordinates, excluding every such product except $\psi^{\otimes k}$. But $\psi^{\otimes k}$ fails to be an eigenvector of $Y_k$ because $p\ne1/2$ and $\pi<1$. This proves strictness.

For the collective risk, measure the kept flag word and then use the conditional Helstrom effect in each flag block. Since both hypotheses are block diagonal with the same flag law, this attains the optimal risks. The binomial hard-count law converges in total variation to Poisson, and all $g_k(\pi)$ are bounded by one. This gives uniform convergence in $\pi$. Each interior prior exceeds the threshold for some $k$ with positive Poisson mass. Faithful source mixing changes the risks by $O(Nt\epsilon)$ uniformly in $\pi$, which proves the assertion for the faithful family. Any collective forward simulator with maximal per-label half-trace error $e$ can increase the quotient risk by at most $e$ when its optimal effect is pulled back. Hence the displayed risk difference is also a lower bound on the asymptotic forward deficiency. $\square$

## 追加锚（本行以下为增补区）

## 558. Appendix · Complete collapse of the sharp two-flag family

This appendix continues §557 at Theory revision `24128d5cd50dddc39e0b7507890bd1aef336feed`. It resolves the degenerating-environment case of the family in V §§372–377 with diagonal environmental directions $C=D=\operatorname{diag}(-1,1)$, $W=kD$, $U=uD$, $V=vD$ and $Z=0$. Logarithms are natural and trace norms are unhalved.

Fix $0<k<1$ and $u,v\in\mathbb R$. Write

$$
p=t^2,\quad s=\sqrt{1-p},\quad h=kts,\quad q=1-k^2,\quad
b=1-a,\quad r=e/a,\quad \tau=(te)^{12},
\qquad 0<a\le\tfrac12,\quad 0<t<1,\quad 0<e<a.
\tag{558.1}
$$

For an environmental label $j=0,1$, put $(a_0,a_1)=(a,b)$ and $(x_0,x_1)=(-r,ar/b)$. For a scalar $x$, abbreviate

$$
B=1+x,\quad A_v=1+tvx,\quad A_u=1+tux,\quad
F=A_u-\frac{k^2p x^2}{B},\quad m=BF,
$$

$$
\begin{gathered}
P=\begin{pmatrix}p&h\\h&s^2\end{pmatrix},\qquad
Q=\operatorname{diag}(1-\tau,\tau),\\
X(x)=\begin{pmatrix}p(k^2A_v+qB)&hA_v\\hA_v&s^2A_v\end{pmatrix},\qquad
M(x)=\begin{pmatrix}B&ktx\\ktx&A_u\end{pmatrix},\qquad
S_\tau(x)=\sqrt Q\,M(x)\sqrt Q,\\
\rho=\bigoplus_{j=0}^1 a_jX(x_j),\qquad
\sigma=\bigoplus_{j=0}^1 a_jS_\tau(x_j).
\tag{558.2}
\end{gathered}
$$

The direct sums display environmental flag order on the physical space $R\otimes E$, with $R$ a retained qubit. The individual $X(x_j)$ and $S_\tau(x_j)$ need not have trace one.

**Theorem 558.1 (all faithful collapsing paths).** Let $a,t\to0$ at arbitrary relative rates, with $0<r<1$, and require the actual blocks in (558.2) to be positive: $A_v(x_j)>0$ and $F(x_j)>0$. Define the ordinary Petz return and actual loss by

$$
Y=\sqrt\sigma\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt\sigma,
\qquad N=\|\rho-Y\|_1,\qquad
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q).
\tag{558.3}
$$

Then $\Delta>0$ eventually and $N^2/\Delta\to0$ on every such path. There is no restriction on $e/a$ beyond its stated range and actual Schur positivity. The exact small-deformation, intermediate, critical and Schur-edge asymptotics are (560.4)–(560.5), (562.1), (562.3) and (563.1), respectively.

## 559. Physical marginals and exact positive-reference formulas

The identity $\sum_j a_jx_j=0$ gives, exactly,

$$
\operatorname{Tr}_E\rho=P,\qquad \operatorname{Tr}_E\sigma=Q,
\qquad \sum_j a_jM(x_j)=I.
\tag{559.1}
$$

Thus both states are normalized with both physical retained marginals intact. Their environmental marginals, with $A=\operatorname{diag}(a,b)$, are also explicit:

$$
\rho_E=A+te(1-qp)vD+qp eD,\qquad
\sigma_E=A+(1-\tau)eD+\tau te uD.
\tag{559.2}
$$

The source Schur complement at its bottom pivot is $qpB$, and

$$
\det X=qp s^2BA_v,\quad \det P=qp s^2,\quad
\det M=BF,\quad \det S_\tau=\tau(1-\tau)BF.
\tag{559.3}
$$

These prove faithfulness under the stated conditions. For small $a,t$, all conditions except the rare reference Schur complement are automatic; that remaining condition is the exact inequality

$$
F_0=1-tu r-\frac{k^2p r^2}{1-r}>0.
\tag{559.4}
$$

The positive two-dimensional root formula gives the actual factor

$$
\begin{gathered}
K_\tau(x)=\sqrt{S_\tau(x)}Q^{-1/2}
=\frac1{\sqrt{T_\tau}}
\begin{pmatrix}
\sqrt{1-\tau}B+\sqrt\tau\sqrt m&\sqrt{1-\tau}ktx\\
\sqrt\tau ktx&\sqrt\tau A_u+\sqrt{1-\tau}\sqrt m
\end{pmatrix},\\
T_\tau=(1-\tau)B+\tau A_u+2\sqrt{\tau(1-\tau)m},\\
Y=\bigoplus_j a_jK_\tau(x_j)P K_\tau(x_j)^\ast,\qquad
N=\sum_j a_j\|X(x_j)-K_\tau(x_j)P K_\tau(x_j)^\ast\|_1.
\tag{559.5}
\end{gathered}
$$

In particular $K_\tau^\ast K_\tau=M$ and $\operatorname{Tr}Y=1$. Put $H_t(x)=\operatorname{Tr}X(x)\log X(x)$, $\alpha=X_{00}$ and $\gamma=X_{11}=s^2A_v$. A useful exact block loss is

$$
\begin{aligned}
\Psi_\tau(x)&=H_t(x)-H_t(0)-\operatorname{Tr}X(x)\log S_\tau(x)
                   +\alpha\log(1-\tau)+\gamma\log\tau,\\
\Delta&=\sum_j a_j\Psi_\tau(x_j).
\tag{559.6}
\end{aligned}
$$

The scalar $\log a_j$ cancels inside each joint relative-entropy block. Consequently no $|\log a|$ enters the block estimates through this normalization.

Use only as auxiliary calculational limits

$$
\begin{gathered}
K_0(x)=\begin{pmatrix}\sqrt B&ktx/\sqrt B\\0&\sqrt F\end{pmatrix},\quad
E_0(x)=X(x)-K_0(x)P K_0(x)^\ast,\\
\Phi_t(x)=H_t(x)-H_t(0)-\alpha\log B-\gamma\log F,\quad
\Delta_0=\sum_j a_j\Phi_t(x_j),\quad
N_0=\sum_j a_j\|E_0(x_j)\|_1.
\tag{559.7}
\end{gathered}
$$

Here $\Phi_t(0)=0$ and $E_0(0)=0$. Direct multiplication yields

$$
\begin{aligned}
(E_0)_{00}&=\alpha-pB-2hktx-s^2k^2p x^2/B,\\
(E_0)_{11}&=s^2(A_v-F),\\
(E_0)_{01}&=hA_v-\sqrt F\bigl(\sqrt B\,h+s^2ktx/\sqrt B\bigr).
\tag{559.8}
\end{aligned}
$$

No relative entropy or physical Petz map at $\tau=0$ is being substituted for (558.3).

## 560. Compact relative amplitudes and the exact small limit

Let $d=v-u$, and define

$$
\begin{gathered}
f(x)=x-\log(1+x)+\frac{x^2}{1+x},\qquad
g(x)=\frac{1+2x}{\sqrt{1+x}}-1,\qquad
L_d(x)=\sqrt{4k^2g(x)^2+d^2x^2},\\
V_*:=\sum_j a_jx_j^2=\frac{e^2}{ab},\qquad
F_*:=\sum_j a_j f(x_j),\qquad H_*:=\sum_j a_j L_d(x_j).
\end{gathered}
$$

**Lemma 560.1 (uniform centered expansion).** For every fixed $r_0<1$, uniformly on $|x|\le r_0$,

$$
\begin{gathered}
\frac{\Phi_t''(x)}p=k^2f''(x)+d^2+O(\varepsilon_t),\qquad
f''(x)=\frac{x+3}{(1+x)^3},\qquad
\varepsilon_t=t+p(1+|\log p|)\longrightarrow0,\\
\Delta_0=p\{k^2F_*+\tfrac12d^2V_*+O(\varepsilon_tV_*)\},\qquad
N_0=t\{H_*+O(t\sum_j a_j|x_j|)\}.
\tag{560.1}
\end{gathered}
$$

Proof. The affine derivative $J_t=X'(x)$ is

$$
J_t=\begin{pmatrix}p(q+k^2tv)&kt^2sv\\kt^2sv&ts^2v\end{pmatrix}.
$$

The exact entropy Hessian is the BKM form

$$
H_t''(x)=\operatorname{Tr}J_tD\log_X[J_t]
=\sum_{i,l}|(J_t)_{il}|^2\frac{\log\lambda_i-\log\lambda_l}{\lambda_i-\lambda_l},
\tag{560.2}
$$

with diagonal quotient $1/\lambda_i$ in an eigenbasis of $X$. On the compact interval, its eigenvalues are $qpB+O(p^2)$ and $A_v+O(p)$, with positive coefficient floors, and its rotation angle is $O(t)$. In that frame $J_{ll}=qp+O(t^3)$, $J_{hh}=tv+O(p)$ and $J_{lh}=O(p)$. Hence $H_t''/p=q/B+v^2+O(\varepsilon_t)$. Differentiating the two reference terms in (559.7) gives, respectively,

$$
\frac{(-\alpha\log B)''}p=-\frac{2q}{B}+\frac{k^2+qB}{B^2}+O(t),\qquad
\frac{(-s^2A_v\log F)''}p=u^2-2uv+k^2\left(\frac{x^2}{B}\right)''+O(t).
$$

Their sum proves the first line of (560.1). For any scalar function define its centered remainder by

$$
\mathcal C\varphi(x)=\varphi(x)-\varphi(0)-x\varphi'(0)
=x^2\int_0^1(1-y)\varphi''(yx)\,dy.
\tag{560.3}
$$

The exact mean-zero identity removes the linear terms, retaining the factor $V_*$ in the loss error even when $r\to0$. Finally (559.8) gives $E_0(x)/t=\left(\begin{smallmatrix}0&-kg(x)\\-kg(x)&dx\end{smallmatrix}\right)+O(t|x|)$; the $|x|$ factor follows by differentiating on the compact interval and using $E_0(0)=0$. The leading trace norm is $L_d(x)$. This proves the norm expansion. $\square$

For this compact regime the exact root and spectral formulas give $|N-N_0|\le C\sqrt\tau$ and $|\Delta-\Delta_0|\le C\sqrt\tau(1+|\log\tau|)$. Indeed the reference eigenvalues are $(1-\tau)B+O(\tau)$ and $\tau F(1+O(\tau))$, and their eigenlines rotate by $O(\sqrt\tau)$. In (559.6) the scalar retained logarithms cancel exactly. These errors are $o(te)$ and $o(pV_*)$: their respective ratios are bounded by $(te)^5$ and $Cab(te)^4(1+|\log(te)|)$.

On $|x|\le r_0$, $f(x)\asymp x^2$ and $L_d(x)\asymp|x|$, since $k>0$. Thus $\Delta\ge cpV_*>0$, $N\le Cte$, and $N^2/\Delta\le Cab$. More precisely, uniformly for $0<r\le r_0$ as $a,t\to0$,

$$
\frac{N^2}{\Delta}
=\frac{H_*^2}{k^2F_*+d^2V_*/2}(1+o(1))
=a\,\frac{[L_d(-r)+r\sqrt{9k^2+d^2}]^2}
              {k^2f(-r)+d^2r^2/2}(1+o(1)).
\tag{560.4}
$$

For the last equality use $x_1=ar/b$ and the expansions at zero; the common-flag cost errors are $O(a^2r^2)$ and the denominator is bounded below by $car^2$. In particular, if $r\to0$,

$$
\Delta\sim\frac{3k^2+d^2}{2}\frac{t^2e^2}{a(1-a)},\qquad
N\sim2te\sqrt{9k^2+d^2},\qquad
\frac{N^2}{\Delta}\sim8a(1-a)\frac{9k^2+d^2}{3k^2+d^2}.
\tag{560.5}
$$

For $u=v$ the last expression is $24a(1-a)$.

## 561. Uniform centered entropy at the disappearing upper pivot

The next regimes have $r\to1$. Write

$$
\beta=1-r,\qquad z_t=\frac{k^2p r^2}{\beta},\qquad F_0=1-tu r-z_t>0.
\tag{561.1}
$$

Positivity implies $\beta\ge cp$ eventually, with $c>0$ depending only on $k,u$. The following estimate prevents a spurious $p|\log p|$ error in the intermediate window.

**Lemma 561.1 (theta-centered source entropy).** Uniformly for $-1<x\le0$ and small $t$,

$$
\lambda_l(X(x))=qp(1+x)\theta_t(x),\qquad
\theta_t(x)=1+O(p),\qquad \theta_t'(0)=O(p),\qquad
|\mathcal C H_t(x)|\le Cp.
\tag{561.2}
$$

Proof. Let $\lambda_h$ be the high eigenvalue. The exact trace and determinant give

$$
\operatorname{Tr}X=A_v+qp(B-A_v),\qquad
\theta_t(x)=\frac{s^2A_v}{\lambda_h(x)}.
$$

The high eigenvalue has a uniform positive floor and a fixed spectral gap throughout $-1<x\le0$. The quadratic formula gives $\lambda_h=A_v+O(p)$; differentiating its quadratic equation gives $\lambda_h'(0)=tv+O(p)$. These imply both theta estimates, including the derivative needed for centering. Spectral entropy can therefore be written

$$
H_t(x)=A_v\log A_v+qpB\log p+R_t(x),\qquad
\sup_{-1<x\le0}|R_t(x)|+|R_t'(0)|\le Cp.
\tag{561.3}
$$

To check the remainder explicitly, the high-root entropy differs from $A_v\log A_v$ by $O(p)$, also after one derivative at zero. The low-root remainder is

$$
qpB(\theta_t-1)\log p
+qpB\theta_t(\log q+\log B+\log\theta_t).
$$

Use $B|\log B|\le1$, $p^2|\log p|=O(p)$ and the derivative estimate at $B=1$. The term $qpB\log p$ is exactly affine in $x$ and disappears under $\mathcal C$; the centered $A_v\log A_v$ is $O(t^2)$. This proves (561.2). $\square$

We also need a positive-reference estimate with a moving upper pivot. Whenever $\beta\ge cp$ and $F_0$ has a positive lower bound, (559.5) and the exact reference spectrum imply

$$
|N-N_0|\le C\frac{\sqrt\tau}{t},\qquad
|\Delta-\Delta_0|\le C\frac{\sqrt\tau}{t}
                   (1+|\log\tau|+|\log t|).
\tag{561.4}
$$

For completeness, the rare high eigenvalue is $(1-\tau)\beta(1+O(\tau/p))$, the low one is $\tau F_0(1+O(\tau/p))$, and the eigenline angle is $O(\sqrt\tau/t)$. The low eigenvalue identity follows by dividing the exact determinant by the high eigenvalue, so its relative error contains no inverse $F_0$. With a floor on $F_0$, rotation of the logarithm costs at most the angle times $C(1+|\log\tau|+|\log t|)$. The common flag has compact pivots. The root estimate follows directly from $T_\tau/\beta=1+O(\sqrt\tau/t+\tau/p)$ and bounded entries of $K_0$.

Since $e\sim a$ here, the norm error in (561.4) is $o(at)$ and its loss error is $o(ap)$: after division their bounds are $Ct^4a^5$ and $Ct^3a^5(1+|\log t|+|\log a|)$. These tend to zero for every relative rate of $a,t$. The logarithmic estimate (561.4) will not be used when $F_0\to0$.

## 562. The intermediate and critical windows

**Proposition 562.1 (intermediate window).** If $r\to1$ and $\beta/p\to\infty$, then

$$
\frac{\Delta}{a z_t}\longrightarrow1,\qquad
\frac{N}{2a\sqrt{z_t}}\longrightarrow1,\qquad
\frac{N^2}{a\Delta}\longrightarrow4.
\tag{562.1}
$$

Proof. Here $z_t\to0$, $F_0\to1$, and $p=o(z_t)$. Lemma 561.1 controls the rare centered source entropy by $Cp$. The rare centered upper reference term is bounded by $Cp(1+|\log\beta|)=o(z_t)$, because $p/z_t=\beta/(k^2r^2)$. For the lower reference term the exact centered expression at $x=-r$ is

$$
-s^2(1-tv r)\log(1-tu r-z_t)-s^2tu r
=z_t+O(tz_t+z_t^2+p).
\tag{562.2}
$$

Consequently $\mathcal C\Phi_t(-r)=z_t+O(p(1+|\log\beta|)+tz_t+z_t^2)\sim z_t$. The common centered cost is $O(px_1^2)$ by Lemma 560.1. Its weighted contribution is $O(pa^2)=o(az_t)$, and the linear terms cancel exactly.

In (559.8) the rare diagonal residual entries are $O(t+z_t)$, whereas its off-diagonal entry is $\sqrt{z_t}(1+o(1))$: indeed $kt r/\sqrt\beta=\sqrt{z_t}$, $F_0\to1$, and $t/\sqrt{z_t}=\sqrt\beta/(kr)\to0$. Thus its trace norm is $2\sqrt{z_t}(1+o(1))$. The common norm contribution is $O(at)=o(a\sqrt{z_t})$. Finally (561.4), with $z_t\ge cp$, transfers both limits to the actual positive-reference quantities. $\square$

**Proposition 562.2 (critical window).** If $\beta/p\to c\in(k^2,\infty)$ and $z=k^2/c$, then

$$
\frac{\Delta}{a}\longrightarrow-\log(1-z),\qquad
\frac{N}{a}\longrightarrow2\sqrt z,\qquad
\frac{N^2}{a\Delta}\longrightarrow\frac{4z}{-\log(1-z)}<4.
\tag{562.3}
$$

In particular these are the exact limits on $e=a(1-ct^2)$; convergence there is uniform for $c$ in every compact subset of $(k^2,\infty)$.

Proof. Now $F_0\to1-z>0$. Lemma 561.1 makes the rare centered source contribution $O(p)$, and the centered upper reference contribution is $O(p(1+|\log p|))$. The lower one tends to $-\log(1-z)$. The common centered contribution divided by $a$ is $O(pa)$, so $\Delta_0/a$ has the asserted limit. Also

$$
K_0(-r)\longrightarrow
\begin{pmatrix}0&-\sqrt z\\0&\sqrt{1-z}\end{pmatrix},\qquad
E_0(-r)\longrightarrow
\begin{pmatrix}-z&\sqrt{z(1-z)}\\\sqrt{z(1-z)}&z\end{pmatrix}.
\tag{562.4}
$$

The latter squares to $zI$ and has norm $2\sqrt z$. The common norm divided by $a$ is $O(t)$, and (561.4) transfers the limits. All estimates have uniform floors on the stated compact sets of $c$. Finally $-\log(1-z)=\int_0^z(1-y)^{-1}\,dy>z$. $\square$

## 563. The Schur edge and an arbitrarily large exact logarithm

**Proposition 563.1 (Schur edge).** Suppose $r\to1$, $\beta/p\to k^2$, and retain the exact condition $F_0>0$. Then $F_0\to0$ and

$$
\frac{\Delta}{a\log(1/F_0)}\longrightarrow1,\qquad
\frac{N}{a}\longrightarrow2,\qquad
\frac{N^2}{\Delta}\sim\frac{4a}{\log(1/F_0)}.
\tag{563.1}
$$

Proof. The root formula (559.5) gives, uniformly down to arbitrarily small positive $F_0$,

$$
K_\tau(-r)\longrightarrow\begin{pmatrix}0&-1\\0&0\end{pmatrix}.
$$

For example $\tau/\beta\to0$ and $\sqrt{\tau F_0/\beta}\to0$ in its denominator. Since $X(-r),P\to|1\rangle\langle1|$, the rare return tends to $|0\rangle\langle0|$, giving norm two. The common contribution is $O(at)+O(\sqrt\tau)=o(a)$.

For the loss, keep the actual rare reference eigenvalues $\lambda_H,\lambda_L$ and spectral weights $w_H=\operatorname{Tr}(X(-r)\Pi_H)$, $w_L=\operatorname{Tr}(X(-r)\Pi_L)$. The gap between its two diagonal entries is comparable to $\beta\asymp p$. Its off-diagonal entry is $O(\sqrt\tau\,t)$; hence its eigenline angle is $O(\sqrt\tau/t)$. The high eigenvalue and exact determinant give

$$
\begin{gathered}
\lambda_H=(1-\tau)\beta(1+O(\tau/p)),\qquad
\lambda_L=\tau F_0(1+O(\tau/p)),\\
|w_H-\alpha(-r)|\le C\sqrt\tau/t,\qquad w_L\longrightarrow1.
\tag{563.2}
\end{gathered}
$$

All constants are independent of $F_0>0$. Write $L=\log(1/F_0)\to\infty$. The reference part of the exact block loss (559.6) is precisely

$$
\begin{aligned}
&-w_H\log\frac{\lambda_H}{1-\tau}
 -w_L\log\frac{\lambda_L}{\tau}
 +(\alpha-w_H)\{\log(1-\tau)-\log\tau\}\\
&\hspace{2em}=w_L L+o(1).
\tag{563.3}
\end{aligned}
$$

Indeed the upper term is $O((p+\sqrt\tau/t)|\log p|+\tau/p)=o(1)$, the lower term equals $w_LL+O(\tau/p)$, and the last term is bounded by $C(\sqrt\tau/t)(1+|\log\tau|)=o(1)$. These estimates hold for arbitrary relative rates of $a,t$ since $\sqrt\tau/t=O(t^5a^6)$. Crucially, the multiplier $w_L$ has not been replaced by one inside an additive error involving the unbounded $L$.

The source entropy $H_t(-r)-H_t(0)=o(1)$. Also $c_t:=\Phi_t'(0)=O(t+p(1+|\log p|))=o(1)$: differentiate (559.7), using the low source weight $O(p)$ and high source weight $O(t)$ in $\operatorname{Tr}J_t(\log P+I)$. Thus $\Psi_\tau(-r)+r c_t=w_L L+o(1)$. Center the common flag using this same $c_t$. Its centered collapsed cost is $O(pa^2)$ after weighting, and its exact-to-collapsed error is $O(\sqrt\tau(1+|\log\tau|))=o(a)$. The mean-zero identity therefore gives the stronger useful formula

$$
\Delta=a w_L\log(1/F_0)+o(a),\qquad w_L\longrightarrow1.
\tag{563.4}
$$

Divide only now by $aL$. This proves the loss limit irrespective of how large $L$ is, and completes (563.1). $\square$

## 564. Exhaustion of paths, provenance and scope

To prove Theorem 558.1, take any sequence of admissible parameters. After subsequence extraction either $r$ converges to a value below one, where §560 applies with a fixed $r_0<1$, or $r\to1$. In the latter case extract an extended limit of $\beta/p$. Exact positivity (559.4) forces that limit to lie in $[k^2,\infty]$. The limit $\infty$ is Proposition 562.1; an interior finite limit is Proposition 562.2; the endpoint $k^2$ is Proposition 563.1. In each case the actual loss is eventually positive and the score tends to zero. The subsequence criterion proves the assertion for all paths, including oscillating ones. In particular every admissible path eventually has score strictly below six.

The physical construction and BKM/root method are inherited from IV §§360–362 and V §§372–376. The supplied manuscript `petz-degenerate-sharp-flag-codex/proof.txt` provides the compact-amplitude and fixed-critical results; `petz-degenerate-sharp-complete-bridge.txt` provides the two adjacent-window arguments. This appendix integrates them and verifies the uniform centered-entropy step through the exact theta factor (561.2)–(561.3), and the tiny-Schur-complement step through the actual spectral multiplier (563.2)–(563.4). Its status is an ordinary analytic, repository-derived proof, without a Lean or kernel-verification claim.

The quantifiers keep $k,u,v$ fixed, $Z=0$, these two commuting environmental flags and the positive schedule $\tau=(te)^{12}$. Noncommuting lower directions, moving $k$, additional source coherences and other rank schedules are outside this theorem. This exclusion result for a specified physical family neither proves the unrestricted coefficient-six assertion for $C(2)$ nor supplies a strict-above-six example.

## 追加锚（本行以下为增补区）

## 565. Appendix · Uniform collapse with moving source coherence

This appendix extends Theorem 558.1 and §§558–564 ([Theory #529](https://github.com/the-omega-institute/trureturing-source-theories/pull/529)), read at Theory revision `60ba15962911c678ef2b6df018524d27dba88bdc`. The main-repository context is fixed at `1869731339c566e740ccccea03dabd1da4419389`. The physical family, ordinary Petz convention and fixed-coherence analysis are inherited from IV §§360–362, V §§372–377 and VII §§558–564. All logarithms are natural and trace norms are unhalved.

**Theorem 565.1 (uniform moving-coherence exclusion).** Fix $k_*\in(0,1)$ and $u,v\in\mathbb R$. In exactly the two-flag family (558.1)–(558.3), allow $k$ to vary over $[k_*,1)$, keep $Z=0$ and $\tau=(te)^{12}$, and impose the actual positivity conditions $A_v(x_j)>0$ and $F(x_j)>0$. Uniformly over all such parameters and $0<r=e/a<1$, as $a,t\to0$,

$$
\Delta>0\quad\hbox{eventually},\qquad
\frac{N^2}{\Delta}\longrightarrow0.
\tag{565.1}
$$

Explicitly, for every $\epsilon>0$ there is $\delta>0$, depending only on $\epsilon,k_*,u,v$, such that every admissible tuple with $0<a,t<\delta$ and $k_*\le k<1$ has $\Delta>0$ and $N^2/\Delta<\epsilon$. This includes every path $k\to1$ with $q=1-k^2>0$ at each point, arbitrarily small $r$, and arbitrary correlations among $q,a,t,r$ and the exact Schur complement. No condition such as $p|\log q|\to0$ is imposed.

The proof below establishes the missing uniform source-entropy estimates at $q=0$ and checks the positive-reference estimates uniformly. It does not substitute a moving parameter into a fixed-$k$ little-$o$ term. Constants may depend on $k_*,u,v$ and an explicitly stated compact amplitude bound; they do not depend on $q$ or a positive Schur complement unless a floor for that complement is stated.

## 566. Exact physical objects and the two auxiliary limits

Retain the notation of §§558–559:

$$
\begin{gathered}
p=t^2,\quad s=\sqrt{1-p},\quad q=1-k^2,\quad h=kts,\quad
b=1-a,\quad e=ar,\quad\tau=(te)^{12},\\
0<a\le\tfrac12,\quad0<t<1,\quad0<r<1,\quad k_*\le k<1,\\
(a_0,a_1)=(a,b),\qquad(x_0,x_1)=(-r,ar/b),\\
B=1+x,\quad A_v=1+tvx,\quad A_u=1+tux,\quad
F=A_u-\frac{k^2p x^2}{B},\quad m=BF.
\tag{566.1}
\end{gathered}
$$

The matrices are

$$
\begin{gathered}
P=\begin{pmatrix}p&h\\h&s^2\end{pmatrix},\qquad
Q=\operatorname{diag}(1-\tau,\tau),\\
X(x)=\begin{pmatrix}p(k^2A_v+qB)&hA_v\\hA_v&s^2A_v\end{pmatrix},\qquad
M(x)=\begin{pmatrix}B&ktx\\ktx&A_u\end{pmatrix},\qquad
S_\tau(x)=\sqrt Q\,M(x)\sqrt Q,\\
\rho=\bigoplus_j a_jX(x_j),\qquad
\sigma=\bigoplus_j a_jS_\tau(x_j),\\
Y=\sqrt\sigma\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt\sigma,\qquad
N=\|\rho-Y\|_1,\qquad
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q).
\tag{566.2}
\end{gathered}
$$

The direct sums display environmental flag order on $R\otimes E$, with $R=E=\mathbb C^2$. Since $\sum_j a_jx_j=0$,

$$
\operatorname{Tr}_E\rho=P,\qquad\operatorname{Tr}_E\sigma=Q,\qquad
\sum_j a_jM(x_j)=I.
\tag{566.3}
$$

Both traces are one. The positive pivots and the exact determinants

$$
\det P=qp s^2,\quad\det X=qp s^2BA_v,\quad
\det M=BF,\quad\det S_\tau=\tau(1-\tau)BF
\tag{566.4}
$$

prove faithfulness of both joint states and their actual retained marginals. Their environmental marginals are faithful by partial tracing positive definite states. The value $q=0$ is never a physical point. For small $t$, both $A_u,A_v$ are uniformly close to one and the common flag is automatically positive. The only nonautomatic condition is

$$
\beta=1-r>0,\qquad z_t=\frac{k^2p r^2}{\beta},\qquad
F_0=F(-r)=1-tu r-z_t>0.
\tag{566.5}
$$

The actual positive-root factor is exactly

$$
\begin{gathered}
K_\tau(x)=\sqrt{S_\tau(x)}Q^{-1/2}
=\frac1{\sqrt{T_\tau}}
\begin{pmatrix}
\sqrt{1-\tau}B+\sqrt\tau\sqrt m&\sqrt{1-\tau}ktx\\
\sqrt\tau ktx&\sqrt\tau A_u+\sqrt{1-\tau}\sqrt m
\end{pmatrix},\\
T_\tau=(1-\tau)B+\tau A_u+2\sqrt{\tau(1-\tau)m}.
\tag{566.6}
\end{gathered}
$$

Thus $K_\tau^*K_\tau=M$, $Y=\bigoplus_j a_jK_\tau P K_\tau^*$ and $\operatorname{Tr}Y=1$. Put $H_t(x)=\operatorname{Tr}X(x)\log X(x)$, $\alpha=X_{00}$ and $\gamma=X_{11}=s^2A_v$. The exact loss is

$$
\begin{aligned}
\Psi_\tau(x)&=H_t(x)-H_t(0)-\operatorname{Tr}X(x)\log S_\tau(x)
                   +\alpha\log(1-\tau)+\gamma\log\tau,\\
\Delta&=\sum_j a_j\Psi_\tau(x_j).
\tag{566.7}
\end{aligned}
$$

The scalar $\log a_j$ cancels within each joint relative-entropy block. Define only auxiliary expressions

$$
\begin{gathered}
K_0(x)=\begin{pmatrix}\sqrt B&ktx/\sqrt B\\0&\sqrt F\end{pmatrix},\qquad
E_0=X-K_0PK_0^*,\\
\Phi_t(x)=H_t(x)-H_t(0)-\alpha\log B-\gamma\log F,\qquad
\Delta_0=\sum_j a_j\Phi_t(x_j),\qquad N_0=\sum_j a_j\|E_0(x_j)\|_1.
\tag{566.8}
\end{gathered}
$$

Here $\Phi_t(0)=0$ and $E_0(0)=0$, and multiplication gives

$$
\begin{aligned}
(E_0)_{00}&=\alpha-pB-2hktx-s^2k^2p x^2/B,\\
(E_0)_{11}&=s^2(A_v-F),\\
(E_0)_{01}&=hA_v-\sqrt F\bigl(\sqrt B\,h+s^2ktx/\sqrt B\bigr).
\tag{566.9}
\end{aligned}
$$

No rank-deficient physical reference, entropy loss or Petz map at $\tau=0$ is used.

## 567. Uniform source entropy: the exact low root and its Hessian

Fix $0<r_0<1$ and first consider the entire interval $-1\le x\le r_0$. The source trace and determinant are

$$
T=A_v+qp(B-A_v),\qquad d=qp(1-p)BA_v.
\tag{567.1}
$$

Temporarily allow $0\le q\le1-k_*^2$ in these algebraic coefficients. For small $p,t$, uniformly on that closed interval, the high quadratic root

$$
\Lambda=\frac{T+\sqrt{T^2-4d}}2
$$

has a positive floor and a fixed gap from the other root. To justify derivative bounds without dividing by $q$, treat $p,t$ as independent variables: at $p=0$ the discriminant is $A_v^2$, bounded away from zero on a compact neighborhood, and $\Lambda=A_v$. Smoothness of the quadratic formula on that neighborhood gives

$$
\Lambda=A_v+O_{C_x^2}(p),\qquad
\theta=\frac{(1-p)A_v}{\Lambda}=1+O_{C_x^2}(p).
\tag{567.2}
$$

The notation controls the function and its first two $x$ derivatives, with constants independent of $q$. Set $p=t^2$ again. For physical $q>0$ and $B>0$, the low eigenvalue factors **exactly** as

$$
\ell=qpB\theta.
\tag{567.3}
$$

There is no additive eigenvalue error to divide by $q$. We will repeatedly use

$$
q|\log q|\le e^{-1},\qquad
qp|\log(qp)|\le p|\log p|+p/e.
\tag{567.4}
$$

**Lemma 567.1 (compact Hessian uniform in $q$).** On $|x|\le r_0$,

$$
\frac{H_t''(x)}p=\frac qB+v^2+O(\varepsilon_t),\qquad
\varepsilon_t=t+p(1+|\log p|)\longrightarrow0,
\tag{567.5}
$$

uniformly for $k_*\le k<1$.

Proof. Write $J=B\theta$. Then $J=B+O_{C_x^2}(p)$, $J$ has a positive floor and $J''=O(p)$. Exact differentiation gives

$$
\frac{(\ell\log\ell)''}p
=qJ''[\log(qp)+\log J+1]+q\frac{(J')^2}{J}
=\frac qB+O\bigl(p(1+|\log p|)\bigr).
\tag{567.6}
$$

Every $\log q$ retains its factor $q$ in this estimate. Since $T$ is affine in $x$, $\Lambda''=-\ell''=O(qp^2)$. Also $\Lambda'=tv+O(p)$ and $\Lambda=1+O(t+p)$; hence

$$
\frac{(\Lambda\log\Lambda)''}p
=\frac{\Lambda''(\log\Lambda+1)}p+
  \frac{(\Lambda')^2}{p\Lambda}
=v^2+O(t+p).
$$

This proves (567.5), even when, for example, $q=\exp[-\exp(1/(at))]$. $\square$

**Lemma 567.2 (centered entropy at a disappearing $B$).** Define

$$
\mathcal C\varphi(x)=\varphi(x)-\varphi(0)-x\varphi'(0).
$$

Uniformly on $-1<x\le0$ and in $q$,

$$
\begin{gathered}
H_t(x)=A_v\log A_v+qpB\log(qp)+R_t(x),\\
\sup_{-1<x\le0}|R_t(x)|+|R_t'(0)|\le Cp,\qquad
|\mathcal C H_t(x)|\le Cp.
\tag{567.7}
\end{gathered}
$$

Proof. By (567.2), the high-root entropy differs from $A_v\log A_v$ by $O(p)$, including its derivative at zero. After subtracting $qpB\log(qp)$, the low-root entropy is

$$
qpB(\theta-1)\log(qp)+qpB\theta(\log B+\log\theta).
$$

The first term and its derivative at zero are $O(p)$ by (567.2)–(567.4). The second is $O(p)$ because $B|\log B|$ is bounded, $\theta$ stays close to one and $\log\theta=O(p)$; its derivative at zero is also $O(p)$. This proves the remainder bound. The term $qpB\log(qp)$ is exactly affine in $x$ and vanishes under $\mathcal C$, while $\mathcal C(A_v\log A_v)=O(t^2)$. The centered estimate follows. $\square$

The same decomposition gives, uniformly in $q$,

$$
|H_t(-r)-H_t(0)|\le C[t+p(1+|\log p|)]=o(1),\qquad
c_t:=\Phi_t'(0)=O(t+p(1+|\log p|))=o(1).
\tag{567.8}
$$

For the last statement, $H_t'(0)$ has this bound, and the two reference derivatives in $\Phi_t'(0)$ are $-\alpha(0)$ and $-\gamma(0)tu$, of orders $p$ and $t$. No unweighted $\log q$ occurs.

## 568. Compact amplitudes, including arbitrarily fast vanishing of $r$

Fix $0<r_0<1$ and take $0<r\le r_0$. Both flags and their segments from zero lie in $|x|\le r_0$. Put

$$
\begin{gathered}
d_0=v-u,\qquad f(x)=x-\log(1+x)+\frac{x^2}{1+x},\qquad
g(x)=\frac{1+2x}{\sqrt{1+x}}-1,\\
L_k(x)=\sqrt{4k^2g(x)^2+d_0^2x^2},\qquad
V_*:=\sum_j a_jx_j^2=\frac{e^2}{ab},\\
F_*:=\sum_j a_jf(x_j),\qquad H_*:=\sum_j a_jL_k(x_j).
\tag{568.1}
\end{gathered}
$$

The reference pivots have fixed floors on this compact interval. Exactly,

$$
\frac{(-\alpha\log B)''}p
=-\frac{2(q+k^2tv)}B+\frac{k^2A_v+qB}{B^2}.
$$

In $C_x^2$ norm, uniformly in $k$,

$$
\log F=tux-p\left(\frac{k^2x^2}{B}+\frac{u^2x^2}2\right)+O(t^3),
\qquad
\frac{(-\gamma\log F)''}p
=u^2-2uv+k^2\left(\frac{x^2}{B}\right)''+O(t).
$$

Adding Lemma 567.1 proves the required uniform Hessian identity

$$
\frac{\Phi_t''(x)}p=k^2f''(x)+d_0^2+O(\varepsilon_t),\qquad
f''(x)=\frac{x+3}{(1+x)^3}.
\tag{568.2}
$$

For any twice differentiable scalar function,

$$
\mathcal C\varphi(x)=x^2\int_0^1(1-y)\varphi''(yx)\,dy.
\tag{568.3}
$$

The identity $\sum_j a_jx_j=0$ therefore preserves the full variance factor in the loss error:

$$
\Delta_0=p\left[k^2F_*+\frac{d_0^2}2V_*+O(\varepsilon_t V_*)\right].
\tag{568.4}
$$

This remains a relative error when $r$ tends to zero faster than every other parameter. Differentiating (566.9) on the same compact interval and using $E_0(0)=0$ yields

$$
\frac{E_0(x)}t=
\begin{pmatrix}0&-kg(x)\\-kg(x)&d_0x\end{pmatrix}+O(t|x|),\qquad
N_0=t\left[H_*+O\left(t\sum_j a_j|x_j|\right)\right].
\tag{568.5}
$$

The leading matrix has nonpositive determinant, so its trace norm is $L_k(x)$, and $\sum_j a_j|x_j|=2e$.

We transfer these estimates to the actual positive reference without using source logarithms. Formula (566.6) gives $K_\tau-K_0=O(\sqrt\tau)$. The reference eigenvalues are $(1-\tau)B(1+O(\tau))$ and $\tau F(1+O(\tau))$, and their eigenlines rotate by $O(\sqrt\tau)$. The source matrices are uniformly bounded. Expanding the reference logarithm in (566.7), with the scalar retained logarithms canceled, gives

$$
|N-N_0|\le C\sqrt\tau,\qquad
|\Delta-\Delta_0|\le C\sqrt\tau(1+|\log\tau|).
\tag{568.6}
$$

Only reference logarithms enter these differences; neither bound contains $\log q$. Their ratios to $te$ and $pV_*$ are bounded by $C(te)^5$ and $Cab(te)^4(1+|\log(te)|)$, respectively, and tend to zero along every joint path. Since $f(x)\asymp x^2$ and $L_k(x)\asymp|x|$ uniformly for $k\ge k_*$ on this interval, (568.4)–(568.6) give

$$
\Delta\ge cpV_*>0,\qquad N\le Cte,\qquad N^2/\Delta\le Cab.
$$

More precisely, uniformly in $0<r\le r_0$ and $k_*\le k<1$,

$$
\frac{N^2}{\Delta}
=\frac{H_*^2}{k^2F_*+d_0^2V_*/2}(1+o(1))
=a\,\frac{[L_k(-r)+r\sqrt{9k^2+d_0^2}]^2}
             {k^2f(-r)+d_0^2r^2/2}(1+o(1)).
\tag{568.7}
$$

For the last equality, $bL_k(x_1)=ar\sqrt{9k^2+d_0^2}+O(a^2r^2)$, while $bf(x_1)=O(a^2r^2)$ and $bx_1^2=O(a^2r^2)$. The rare denominator is at least $car^2$ and the leading numerator amplitude at least $car$, so all these relative errors are uniform even as $r\to0$. In that limit,

$$
\Delta\sim\frac{3k^2+d_0^2}2\frac{t^2e^2}{a(1-a)},\qquad
N\sim2te\sqrt{9k^2+d_0^2},\qquad
\frac{N^2}{\Delta}\sim8a(1-a)\frac{9k^2+d_0^2}{3k^2+d_0^2}.
\tag{568.8}
$$

For $u=v$, the last expression is $24a(1-a)$, including arbitrarily fast $k\to1$. For general fixed $u,v$ and $k\to1$, its coefficient divided by $a$ tends to $8(9+d_0^2)/(3+d_0^2)$.

## 569. Positive-reference estimates at a disappearing upper pivot

Suppose $r\to1$. Exact positivity (566.5) implies $\beta\ge cp$ for a constant depending only on $k_*,u$, and $0<F_0\le C$. Also $e\sim a$ and $\tau/p\to0$. Write the actual rare reference eigenvalues as $\lambda_H,\lambda_L$, with projections $\Pi_H,\Pi_L$ and weights $w_H=\operatorname{Tr}X(-r)\Pi_H$, $w_L=\operatorname{Tr}X(-r)\Pi_L$.

The two diagonal entries of $S_\tau(-r)$ are $(1-\tau)\beta$ and $\tau A_u$, with gap comparable to $\beta$. The off-diagonal is $O(\sqrt\tau\,t)$. The quadratic formula and exact determinant give, uniformly for every $F_0>0$,

$$
\begin{gathered}
\lambda_H=(1-\tau)\beta(1+O(\tau/p)),\qquad
\lambda_L=\tau F_0(1+O(\tau/p)),\\
\text{eigenline angle}=O(\sqrt\tau/t),\qquad
|w_H-\alpha(-r)|\le C\sqrt\tau/t.
\tag{569.1}
\end{gathered}
$$

Indeed $\lambda_H-(1-\tau)\beta=O(\tau p/\beta)$, whose relative error is $O(\tau p/\beta^2)=O(\tau/p)$. Dividing the exact determinant by $\lambda_H$ proves the **relative** low-root estimate with no inverse $F_0$. Projection rotation and boundedness of $X$ give the weight bound. No lower source eigenvalue bound is needed.

If $F_0\ge f_*>0$, then

$$
|N-N_0|\le C\frac{\sqrt\tau}{t},\qquad
|\Delta-\Delta_0|\le C\frac{\sqrt\tau}{t}
                 (1+|\log\tau|+|\log t|).
\tag{569.2}
$$

For the root estimate, divide $T_\tau$ in (566.6) by $B$. Relative to $1-\tau$, its change is $O(\sqrt{\tau/B}+\tau/B)$, bounded by $O(\sqrt\tau/t)$. The entries of $K_0$ are uniformly bounded, since $(ktx/\sqrt B)^2=A_u-F\le C$. The added numerator entries after division by $\sqrt B$ are at most $C\sqrt\tau/t$. For the loss, expand the reference logarithms using (569.1). The bounds $|\log\beta|=O(1+|\log t|)$ and $|\log F_0|\le C$ control the projection rotation. Relative eigenvalue errors cost $O(\tau/p)$, dominated by the displayed bound. The common flag uses (568.6). This proves (569.2) uniformly in $q$.

Since $\sqrt\tau/t=O(t^5a^6)$, the norm error divided by $at$ and the loss error divided by $ap$ are bounded by

$$
Ct^4a^5,\qquad Ct^3a^5(1+|\log t|+|\log a|),
\tag{569.3}
$$

and vanish at every relative rate. Estimate (569.2) is used only with a positive floor on $F_0$. The Schur edge instead uses (569.1) and retains its exact spectral multiplier.

## 570. The intermediate window uniformly in source coherence

**Proposition 570.1.** If $r\to1$ and $\beta/p\to\infty$, then

$$
\frac{\Delta}{az_t}\longrightarrow1,\qquad
\frac{N}{2a\sqrt{z_t}}\longrightarrow1,\qquad
\frac{N^2}{a\Delta}\longrightarrow4.
\tag{570.1}
$$

Proof. Here $z_t\to0$, $F_0\to1$ and $p=o(z_t)$, uniformly for $k\ge k_*$. Lemma 567.2 bounds the rare centered source contribution by $Cp$. The rare centered upper reference term is $O(p(1+|\log\beta|))=o(z_t)$, since $p/z_t=\beta/(k^2r^2)$ and $\beta(1+|\log\beta|)\to0$. The exact centered lower reference contribution is

$$
\mathcal C(-\gamma\log F)(-r)
=-s^2(1-tv r)\log(1-tu r-z_t)-s^2tu r
=z_t+O(p+tz_t+z_t^2).
\tag{570.2}
$$

Thus $\mathcal C\Phi_t(-r)\sim z_t$. By (568.2), the weighted common centered contribution is $O(pa^2)=o(az_t)$. The linear terms cancel exactly, giving $\Delta_0\sim az_t$.

In (566.9), the rare diagonal entries are $O(t+z_t)$, while the off-diagonal is $\sqrt{z_t}(1+o(1))$. This follows from $ktr/\sqrt\beta=\sqrt{z_t}$, $F_0\to1$ and $t/\sqrt{z_t}=\sqrt\beta/(kr)\to0$. Both diagonal entries are $o(\sqrt{z_t})$, so the rare norm is $2\sqrt{z_t}(1+o(1))$. The common norm contribution is $O(at)=o(a\sqrt{z_t})$. Finally (569.2) transfers both limits to the actual quantities, since $z_t\ge cp$ eventually. $\square$

## 571. The critical window with a moving limit of $k$

**Proposition 571.1.** Suppose $k\to\kappa\in[k_*,1]$ and $\beta/p\to c$ with $\kappa^2<c<\infty$. Set $z=\kappa^2/c\in(0,1)$. Then

$$
\frac{\Delta}{a}\longrightarrow-\log(1-z),\qquad
\frac{N}{a}\longrightarrow2\sqrt z,\qquad
\frac{N^2}{a\Delta}\longrightarrow\frac{4z}{-\log(1-z)}<4.
\tag{571.1}
$$

Proof. Now $F_0\to1-z>0$. The rare centered source is $O(p)$ by Lemma 567.2, the centered upper reference term is $O(p(1+|\log p|))$, and the exact lower expression in (570.2), before its Taylor expansion, tends to $-\log(1-z)$. The weighted common centered contribution divided by $a$ is $O(pa)$, proving the collapsed loss limit. Exactly from (566.8),

$$
K_0(-r)\longrightarrow
\begin{pmatrix}0&-\sqrt z\\0&\sqrt{1-z}\end{pmatrix},\qquad
E_0(-r)\longrightarrow
\begin{pmatrix}-z&\sqrt{z(1-z)}\\\sqrt{z(1-z)}&z\end{pmatrix}.
\tag{571.2}
$$

The latter matrix squares to $zI$ and has trace norm $2\sqrt z$. The common norm divided by $a$ is $O(t)$. Equation (569.2) transfers the limits to the actual positive reference. Finally $-\log(1-z)=\int_0^z(1-y)^{-1}\,dy>z$. $\square$

For $k\to1$, the admissible interior window is $c>1$ and $z=1/c$. These limits are uniform as $c$ ranges over a compact subset of $(1,\infty)$ and $k\to1$, with no restriction on the rate of $q$. The analogous compact-uniform statement holds at every $\kappa\in[k_*,1]$.

## 572. The exact Schur edge with an unrestricted logarithm

**Proposition 572.1.** Suppose $k\to\kappa\in[k_*,1]$, $r\to1$, $\beta/p\to\kappa^2$, and retain the exact inequality $F_0>0$. Then $z_t\to1$, $F_0\to0$ and, with $L=\log(1/F_0)\to\infty$,

$$
\frac{\Delta}{aL}\longrightarrow1,\qquad
\frac Na\longrightarrow2,\qquad
\frac{N^2}{\Delta}\sim\frac{4a}{L}.
\tag{572.1}
$$

There is no upper bound on $L$, including in relation to $q$.

Proof. Formula (566.6) gives directly, for every positive $F_0$,

$$
\frac{T_\tau(-r)}\beta
=1+O\left(\frac\tau\beta+\sqrt{\frac{\tau F_0}\beta}\right)\longrightarrow1,
\qquad K_\tau(-r)\longrightarrow\begin{pmatrix}0&-1\\0&0\end{pmatrix}.
\tag{572.2}
$$

Here $\beta\asymp p$, $\tau/\beta\to0$ and $F_0$ is bounded; no inverse $F_0$ occurs. Since $X(-r),P\to\operatorname{diag}(0,1)$, the actual rare return tends to $\operatorname{diag}(1,0)$ and its residual norm tends to two. The common contribution is $O(at)+O(\sqrt\tau)=o(a)$, proving the norm limit.

For the loss keep the actual weights of (569.1). The rare reference contribution is exactly

$$
\begin{aligned}
&-\operatorname{Tr}X(-r)\log S_\tau(-r)
  +\alpha\log(1-\tau)+\gamma\log\tau\\
&\quad=-w_H\log\frac{\lambda_H}{1-\tau}
        -w_L\log\frac{\lambda_L}\tau
        +(\alpha-w_H)[\log(1-\tau)-\log\tau].
\tag{572.3}
\end{aligned}
$$

The upper term has magnitude at most $C[(p+\sqrt\tau/t)|\log p|+\tau/p]=o(1)$ because $\alpha(-r)=O(p)$. The lower term equals $w_LL+O(\tau/p)$ by the relative low-root estimate. The last term is at most $C(\sqrt\tau/t)(1+|\log\tau|)=o(1)$. All constants are independent of $F_0$ and $q$. Moreover $w_L\to1$, since $\operatorname{Tr}X(-r)\to1$ and $w_H=O(p)+O(\sqrt\tau/t)$. Thus (567.8) and (572.3) give

$$
\Psi_\tau(-r)+r c_t=w_LL+o(1).
\tag{572.4}
$$

Center the common block with this same $c_t=\Phi_t'(0)$. Its collapsed centered value after weighting by $b$ is $O(pa^2)$ by (568.2), while its actual-to-collapsed error is $O(\sqrt\tau(1+|\log\tau|))=o(a)$. Since $bx_1=ar$, these linear centerings cancel exactly in (566.7), giving

$$
\Delta=a w_L\log(1/F_0)+o(a),\qquad w_L\longrightarrow1.
\tag{572.5}
$$

Divide only now by $aL$. This proves the loss limit and (572.1). In particular, no assertion $\Delta=aL+o(a)$ is made: the product $(w_L-1)L$ can be arbitrarily large. The exact multiplier in (572.5) handles those paths. The reference remainder contains no $\log q$, and the source part is uniform by (567.7)–(567.8). Consequently arbitrary simultaneous correlations among $q,t,a,F_0$ are covered, including $L$ larger than every inverse power of $q$. $\square$

For $k\to1$ the edge condition is $\beta/p\to1$. The exact $F_0$ in (566.5), with its actual moving $k$, must still be used. Replacing $k$ by one before forming $F_0$ would invalidate finely tuned paths.

## 573. Exhaustion, source attribution and scope

Take any sequence $a,t\to0$ with admissible $k\in[k_*,1)$ and $r\in(0,1)$. From every subsequence extract $k\to\kappa\in[k_*,1]$ and a limit for $r$. If that limit is below one, some fixed compact interval of §568 contains the extracted tail, giving eventual positivity and score tending to zero. Otherwise $r\to1$; extract an extended limit $c$ of $\beta/p$. Positivity (566.5) forces $c\ge\kappa^2>0$. The cases $c=\infty$, $\kappa^2<c<\infty$ and $c=\kappa^2$ are §§570, 571 and 572. Each gives eventual $\Delta>0$ and $N^2/\Delta\to0$.

The subsequence criterion proves (565.1), including oscillating $k,r,\beta/p$. It also proves its stated uniform formulation: failure would give admissible tuples with $a,t<1/n$ violating positivity or a fixed positive score bound; the preceding extraction would give a contradiction. This completes Theorem 565.1.

The supplied source is `round4/petz-moving/proof.txt` (SHA-256 `9333df0a1d74227a06a34537ac24970b59d7981b53375ab1506105a31b2a110c`), relative to the research directory `wu-warm-coherence-20261206`. Its original fixed-$k$ reference, `round3/petz-collapsing-manuscript.txt` (SHA-256 `3f0b850d2bfef6d66c854f9c152d3f679e291203d660760c8f19b17a574a6a3c`), is exactly the published suffix §§558–564 and final anchor at the pinned Theory revision. That revision is the merged proof #529. Section 564 explicitly excludes moving $k$; the addition here is the uniform extension, with the exact source factor and compact Hessian estimates (567.2)–(568.4), uniform positive-reference control and the unrestricted Schur logarithm.

The existing `petz-variable-coherence-20261205/author/variable-coherence-proof.txt` and `strict-physical-proof.txt` concern variation of the extra matrix $Z$ with fixed $k$ and fixed faithful environment, rather than this simultaneous collapse. At the stated main pin, `PetzTwoFlagContraction.lean`, `PetzPhysicalQubitRoot.lean` and `PetzQubitBoundaryEstimates.lean` supply algebraic contraction, normalized-root and mixed spectral estimates, respectively; they do not establish the simultaneous limit proved here. This is a comparison with inspected repository coverage, without an external priority claim.

The result keeps fixed $u,v$, $Z=0$, $C=D=\operatorname{diag}(-1,1)$, $W=kD$, the two commuting environmental flags and $\tau=(te)^{12}$. Both actual marginals, the actual ordinary Petz return and the actual entropy loss are retained throughout. Every admissible collapsing path in this family eventually has score below six, even with moving source coherence. The result does not settle unrestricted $C(2)$, other directions, additional coherences, other reference schedules or finite points outside this limit. Its status is an ordinary analytic proof, without a Lean, kernel or official-acceptance claim.

## 追加锚（本行以下为增补区）

## 574. Appendix · Positive-reference pivot crossover as source coherence vanishes

This appendix continues §§558–573, including the moving-coherence result [Theory #532](https://github.com/the-omega-institute/trureturing-source-theories/pull/532), at the exact Theory revision `2e412136a3a6307e32f8c57dbf3d55cfecd72139`. Sections 558–564 establish fixed-$k$ collapse; §§565–573 extend it uniformly to $k\ge k_*>0$, including $k\to1$. Neither result asserts uniformity as $k\to0$. Here the two rare reference pivots are comparable and positive, and $k$ necessarily tends to zero. We establish the fixed-positive-$z$ window for arbitrary fixed $u,v$, and a relative small-$z$ endpoint for $u=v$.

Retain precisely the physical family of IV §§360–362, V §§372–377 and VII (558.1)–(559.6), equivalently (566.1)–(566.7): $C=D=\operatorname{diag}(-1,1)$, $W=kD$, $U=uD$, $V=vD$, $Z=0$, two commuting environmental flags, natural logarithms and unhalved trace norm. To distinguish a flag pivot from the rare pivot, write

$$
\begin{gathered}
p=t^2,\quad s=\sqrt{1-p},\quad b=1-a,\quad e=ar,\quad
\tau=(te)^{12}=(tar)^{12},\\
0<a\le\tfrac12,\quad0<t<1,\quad0<r<1,\quad0<k<1,\\
(a_0,a_1)=(a,b),\quad(x_0,x_1)=(-r,ar/b),\\
B_x=1+x,\quad A_u(x)=1+tux,\quad A_v(x)=1+tvx,\quad
c=kt,\quad\xi=c^2=k^2p,\\
B=\beta=1-r,\quad \ell=B/\tau,\quad z=\xi r^2/B,\quad
F(x)=A_u(x)-\xi x^2/B_x.
\tag{574.1}
\end{gathered}
$$

Thus $z$ is the earlier $z_t$, with its actual moving $k$. The source blocks, reference blocks and ordinary Petz return are

$$
\begin{gathered}
P_c=\begin{pmatrix}p&cs\\cs&s^2\end{pmatrix},\qquad Q=\operatorname{diag}(1-\tau,\tau),\\
X_c(x)=\begin{pmatrix}pB_x+\xi(A_v-B_x)&csA_v\\csA_v&s^2A_v\end{pmatrix},\qquad
M_c(x)=\begin{pmatrix}B_x&cx\\cx&A_u\end{pmatrix},\\
S_c(x)=\sqrt Q\,M_c(x)\sqrt Q,\quad K_c(x)=\sqrt{S_c(x)}Q^{-1/2},\\
\rho=\bigoplus_j a_jX_c(x_j),\quad\sigma=\bigoplus_j a_jS_c(x_j),\quad
Y=\bigoplus_j a_jK_c(x_j)P_cK_c(x_j)^*,\\
E_c(x)=X_c(x)-K_c(x)P_cK_c(x)^*,\quad
N=\sum_j a_j\|E_c(x_j)\|_1,\quad
\Delta=D(\rho\Vert\sigma)-D(P_c\Vert Q).
\tag{574.2}
\end{gathered}
$$

The exact identities $\sum_j a_jx_j=0$, $\sum_j a_jM_c(x_j)=I$ and $K_c^*K_c=M_c$ retain $\operatorname{Tr}_E\rho=P_c$, $\operatorname{Tr}_E\sigma=Q$ and $\operatorname{Tr}Y=1$. With $A_E=\operatorname{diag}(a,b)$, the actual environmental marginals are still

$$
\rho_E=A_E+te\bigl(1-(1-k^2)p\bigr)vD+(1-k^2)peD,\qquad
\sigma_E=A_E+(1-\tau)eD+\tau te uD.
\tag{574.3}
$$

Require the exact conditions $A_v(x_j)>0$ and $F(x_j)>0$, as in §§558 and 566. For fixed $u,v$ and small $t$, all except the rare reference Schur condition are automatic. Faithfulness follows from the positive diagonal pivots and

$$
\begin{gathered}
\det P_c=(p-\xi)s^2,\quad
\det X_c=(p-\xi)s^2B_xA_v,\\
\det S_c=\tau(1-\tau)B_xF(x),\qquad
F(-r)=1-tu r-z>0.
\tag{574.4}
\end{gathered}
$$

All statements below concern these faithful matrices with $\tau>0$ at every point. The exact loss representation (559.6)/(566.7) will be used throughout, with $H_c(x)=\operatorname{Tr}X_c(x)\log X_c(x)$:

$$
\begin{aligned}
\Psi_c(x)&=H_c(x)-H_c(0)-\operatorname{Tr}X_c(x)\log S_c(x)
 +(X_c)_{00}\log(1-\tau)+(X_c)_{11}\log\tau,\\
\Delta&=a\Psi_c(-r)+b\Psi_c(ar/b).
\tag{574.5}
\end{aligned}
$$

## 575. Comparable pivots with a fixed positive coherence scale

**Theorem 575.1.** Fix $u,v\in\mathbb R$. Suppose $a,t\to0$, $\ell\to\ell_0\in(0,\infty)$ and $z\to z_0\in(0,1)$. Define

$$
\begin{gathered}
\mathcal M(\ell,z)=\begin{pmatrix}\ell&-\sqrt{\ell z}\\-\sqrt{\ell z}&1\end{pmatrix},\qquad
\mathcal U(\ell,z)=\sqrt{\mathcal M(\ell,z)},\\
\mathcal D(\ell,z)=-(\log\mathcal M(\ell,z))_{11},\qquad
\nu(\ell,z)=2|\mathcal U(\ell,z)_{01}|.
\tag{575.1}
\end{gathered}
$$

Indices $0,1$ refer to the first and second coordinates. Then

$$
\frac\Delta a\longrightarrow\mathcal D(\ell_0,z_0)>0,\qquad
\frac Na\longrightarrow\nu(\ell_0,z_0)>0,\qquad
\frac{N^2}{a\Delta}\longrightarrow
\frac{4|\mathcal U(\ell_0,z_0)_{01}|^2}{\mathcal D(\ell_0,z_0)}\in(0,4).
\tag{575.2}
$$

In particular $N^2/\Delta\to0$. More quantitatively, uniformly for $\ell$ in a fixed positive compact interval and $z$ in a fixed compact subinterval of $(0,1)$,

$$
\begin{gathered}
\frac\Delta a=\mathcal D(\ell,z)+O(\varepsilon_D^+),\qquad
\frac Na=\nu(\ell,z)+O(\varepsilon_N^+),\\
\varepsilon_D^+=t+p(1+|\log p|)+\frac{\sqrt\tau}{a}(1+|\log\tau|),\qquad
\varepsilon_N^+=t+p+\frac{\sqrt\tau}{a}.
\tag{575.3}
\end{gathered}
$$

Constants depend only on those compact intervals and the fixed $u,v$. These estimates are absolute on this positive-$z$ window; they are not divided by a vanishing $z$. Such division would not justify the endpoint of §578.

For the strict bound in (575.2), put $h=|\mathcal U_{01}|$. Since $\mathcal M_{11}=1$, $\|\mathcal U e_1\|^2=1$ and $\mathcal U_{11}^2=1-h^2$. Also $h>0$. Scalar log Jensen on the spectral distribution of $\mathcal U$ in $e_1$ gives

$$
\mathcal D=-2\langle e_1,\log\mathcal U\,e_1\rangle
\ge-2\log\mathcal U_{11}=-\log(1-h^2)>h^2.
\tag{575.4}
$$

This proves both positivity and the strict coefficient bound without invoking an unrestricted recovery inequality.

## 576. Fixed-positive-scale proof with the finite reference retained

The conditions imply $r\to1$ and

$$
k^2=\ell z\,t^{10}a^{12}r^{10}\longrightarrow0.
\tag{576.1}
$$

Thus $q=1-k^2\ge1/2$ eventually. Put $A_u^0=1-tu r$ and $A_v^0=1-tv r$. The exact scaled rare reference, with $d=(1-\tau)\ell$, is

$$
S_c(-r)=\tau T_z,\qquad
T_z=\begin{pmatrix}d&-\sqrt{dz}\\-\sqrt{dz}&A_u^0\end{pmatrix}.
\tag{576.2}
$$

Its determinant is $d(A_u^0-z)>0$. On the stated compact windows its spectrum has a uniform positive floor, $T_z-\mathcal M(\ell,z)=O(t+\tau)$ and both its root and logarithm vary by $O(t+\tau)$. The source entries satisfy

$$
\alpha=(X_c(-r))_{00}=pB+\xi(A_v^0-B)=O(\tau),\quad
(X_c(-r))_{01}=O(\sqrt\tau),\quad
\gamma=s^2A_v^0=1+O(t+p).
\tag{576.3}
$$

The exact scalar-log cancellation in (574.5) is

$$
\Psi_c(-r)=H_c(-r)-H_c(0)-\operatorname{Tr}X_c(-r)\log T_z
 +\alpha\log\frac{1-\tau}{\tau}.
\tag{576.4}
$$

The high source root stays near $A_v$, while the low root is exactly $qpB_x\theta(x)$ with $\theta=1+O(p)$, as in §§561 and 567. With $q\ge1/2$ these formulas give $|H_c(-r)-H_c(0)|\le C[t+p(1+|\log p|)]$, uniformly in the present small $k$. Consequently

$$
\Psi_c(-r)=\mathcal D(\ell,z)
 +O\bigl(t+p(1+|\log p|)+\sqrt\tau+\tau|\log\tau|\bigr).
\tag{576.5}
$$

For completeness the common flag requires no lower bound on $k$. On $|x|\le1/2$, the low source root is comparable to $pB_x$ for $q\ge1/2$, so the compact BKM/root calculation of (560.1) is uniform on this $q$ interval. Equivalently, the high-root smooth factorization in (567.2)–(567.6) extends to $1/2\le q\le1$. For the auxiliary $\Phi_t$ of (566.8), it gives

$$
\Phi_t''(x)=O(p),\qquad
c_t:=\Phi_t'(0)=O\bigl(t+p(1+|\log p|)\bigr),\qquad
\|E_0(x)\|_1\le Ct|x|.
\tag{576.6}
$$

Indeed the same differentiation gives $\Phi_t''/p=k^2f''+(v-u)^2+O(t+p(1+|\log p|))$, and all denominators have fixed compact-pivot floors. The finite-reference estimates, directly from (566.6) and its two eigenvalues, are uniformly $O(\sqrt\tau)$ for the return and $O(\sqrt\tau(1+|\log\tau|))$ for the loss. Hence

$$
\begin{aligned}
b\Psi_c(ar/b)&=ar c_t+O(pa^2)+O\bigl(\sqrt\tau(1+|\log\tau|)\bigr),\\
b\|E_c(ar/b)\|_1&=O(at)+O(\sqrt\tau).
\tag{576.7}
\end{aligned}
$$

The first line divided by $a$ tends to zero. This explicitly retains the common affine term rather than applying a centered estimate to an uncentered block.

For the rare return put $U_z=\sqrt{T_z}$ and $\delta=\sqrt{\tau/(1-\tau)}$. Exactly,

$$
K_c(-r)=U_z\operatorname{diag}(\delta,1)
 \longrightarrow [\,0,\mathcal U(\ell_0,z_0)e_1\,].
\tag{576.8}
$$

Both the limiting source $e_1e_1^*$ and the limiting return $\mathcal U e_1e_1^*\mathcal U$ have trace one. Their norm difference is $2|\mathcal U_{01}|$. Uniform root bounds give

$$
\|E_c(-r)\|_1=\nu(\ell,z)+O(t+p+\sqrt\tau).
\tag{576.9}
$$

Combining (576.5), (576.7) and (576.9) proves (575.3), and then (575.2). The prescribed schedule makes every displayed normalized remainder vanish, since $\sqrt\tau/a=t^6a^5r^6$ and $r\to1$.

## 577. The exact commuting family and its subtraction

At $k=0$ the physical reference remains positive. For arbitrary fixed $u,v$, blockwise diagonal evaluation gives the exact identities

$$
\begin{gathered}
\Delta_{\rm cl}=s^2\sum_j a_jA_v(x_j)\log\frac{A_v(x_j)}{A_u(x_j)},\qquad
N_{\rm cl}=2s^2te|v-u|.
\tag{577.1}
\end{gathered}
$$

In particular, for $u=v=w$,

$$
Y_{\rm cl}=\rho_{\rm cl},\qquad N_{\rm cl}=0,\qquad\Delta_{\rm cl}=0
\tag{577.2}
$$

exactly, at every faithful point, not just asymptotically. No ratio is assigned to this $0/0$ point. Equation (577.1) also records the nonzero diagonal contribution that a general $u\ne v$ small-$z$ analysis would have to retain.

From now through §581 assume $u=v=w$ and write $A_x=1+twx$. A superscript ${\rm cl}$ means $c=0$ at the same $a,t,r,\tau,w$. Then

$$
\begin{gathered}
X_{\rm cl}(x)=\operatorname{diag}(pB_x,s^2A_x),\quad
S_{\rm cl}(x)=\operatorname{diag}((1-\tau)B_x,\tau A_x),\\
K_{\rm cl}(x)=\operatorname{diag}(\sqrt{B_x},\sqrt{A_x}),\quad E_{\rm cl}(x)=0,\\
\Psi_{\rm cl}(x)=x\bigl[p\log p+s^2tw\log(s^2)\bigr].
\tag{577.3}
\end{gathered}
$$

The last expression sums to zero by the exact mean-zero identity. Set $\delta H(x)=H_c(x)-H_{\rm cl}(x)$ and $L_x=\log S_c(x)-\log S_{\rm cl}(x)$. Subtraction of (574.5), including the retained-marginal logarithms, gives exactly

$$
\begin{aligned}
G(x)&:=\Psi_c(x)-\Psi_{\rm cl}(x)\\
 &=\delta H(x)-\delta H(0)-\xi(A_x-B_x)\log B_x-\operatorname{Tr}X_c(x)L_x,\\
\Delta&=aG(-r)+bG(ar/b).
\tag{577.4}
\end{aligned}
$$

All subsequent errors vanish with coherence. In particular an additive finite-reference error independent of $k$ is not divided by $z$.

## 578. Uniform relative estimates at arbitrarily small positive coherence

**Theorem 578.1.** Fix $w\in\mathbb R$ and $0<L_-\le L_+<\infty$. In (574.1)–(574.5) take $u=v=w$, $L_-\le\ell\le L_+$ and $z>0$ with $z\to0$, while $a,t\to0$ at arbitrary relative rates. No rate condition relates $z$ or $k$ to $a,t$, and $\ell$ need not converge. Define the continuous functions

$$
\begin{gathered}
C(\ell)=\frac{\sqrt\ell}{1+\sqrt\ell},\qquad
J(\ell)=\frac{\ell(\ell-1-\log\ell)}{(\ell-1)^2},\quad J(1)=\tfrac12,\\
R(\ell)=\frac{4(\sqrt\ell-1)^2}{\ell-1-\log\ell},\quad R(1)=2.
\tag{578.1}
\end{gathered}
$$

Then, with constants depending only on $w,L_-,L_+$,

$$
\begin{gathered}
\frac{\Delta}{az}=J(\ell)+O(\eta_D),\qquad
\frac{N}{a\sqrt z}=2C(\ell)+O(\eta_N),\\
\eta_D=t+p+z+\sqrt\tau+\frac\tau a(1+|\log(p\tau)|),\qquad
\eta_N=t+p+\sqrt z+\frac{\sqrt\tau}{a}.
\tag{578.2}
\end{gathered}
$$

Both remainders tend to zero for every such path, including arbitrarily fast decay of $z$ relative to $a,t$. Consequently

$$
\frac{N^2}{a\Delta}=R(\ell)+O(\eta_D+\eta_N),\qquad
\frac{N^2}{\Delta}=aR(\ell)+O\bigl(a(\eta_D+\eta_N)\bigr)\longrightarrow0.
\tag{578.3}
$$

There are constants $d_\pm,n_\pm>0$ independent of vanishing $k,z$ such that eventually

$$
d_-a\frac{k^2pr^2}{B}\le\Delta\le d_+a\frac{k^2pr^2}{B},\qquad
n_-a\frac{ktr}{\sqrt B}\le N\le n_+a\frac{ktr}{\sqrt B}.
\tag{578.4}
$$

The coefficient $R$ is uniformly bounded strictly between zero and four on the fixed $\ell$ interval; at equal scaled pivots $\ell=1$ it is two.

## 579. Rare loss: uniform source derivative and positive-pivot logarithm

First, for the rare and common flags and at $x=0$,

$$
|\delta H(x)|\le C\xi\bigl(1+|\log(pB_x)|\bigr).
\tag{579.1}
$$

To prove this, interpolate $\xi$ by $h\in[0,\xi]$ in the source, replacing its off-diagonal by $sA_x\sqrt h$. The trace and determinant become

$$
T_h=pB_x+h(A_x-B_x)+s^2A_x,\qquad
D_h=(p-h)s^2B_xA_x.
\tag{579.2}
$$

For $h\le\xi\le p/2$, the high root has a fixed positive floor and a uniform gap, and its derivative in $h$ is bounded by differentiation of its quadratic equation. The low root $D_h/\lambda_H$ is comparable to $pB_x$, with derivative $O(B_x)$. Thus the derivative of spectral entropy is at most $C(1+|\log(pB_x)|)$, including at $h=0$. Integration proves (579.1). In particular no $\log k$ or inverse coherence enters this estimate.

For the rare reference set $A=1-twr$ and $d=(1-\tau)\ell$. Equation (576.2) becomes

$$
T_z=\begin{pmatrix}d&-\sqrt{dz}\\-\sqrt{dz}&A\end{pmatrix},\qquad
L_{-r}=\log T_z-\operatorname{diag}(\log d,\log A).
\tag{579.3}
$$

The scalar $\log\tau$ cancels exactly. Here $d$ lies in a fixed positive compact interval and $A-z\ge1/4$ eventually. Resolvent expansion, or matrix Taylor expansion with parity in $\sqrt z$, gives uniformly

$$
\begin{gathered}
(L_{-r})_{11}=-zJ_*(d,A)+O(z^2),\qquad
(L_{-r})_{00}=O(z),\qquad (L_{-r})_{01}=O(\sqrt z),\\
J_*(d,A)=d\int_0^\infty\frac{dy}{(d+y)(A+y)^2}
=\frac{d[(d-A)/A-\log(d/A)]}{(d-A)^2},\qquad
J_*(A,A)=\frac1{2A}.
\tag{579.4}
\end{gathered}
$$

Indeed in $\log T=\int_0^\infty[(1+y)^{-1}I-(T+yI)^{-1}]dy$, the second-diagonal resolvent correction is $dz/[(d+y)(A+y)^2]$. The sign in (579.4) follows from the preceding minus sign. Uniform positive spectral floors control the Taylor remainders without an eigenvalue-gap hypothesis, including $d=A$. Also $J_*(d,A)=J(\ell)+O(t+\tau)$.

The rare source entries are exactly

$$
\alpha=pB+\xi(A-B),\quad\gamma=s^2A,\quad(X_c)_{01}=csA,\qquad
\xi=zB/r^2,\quad c=\sqrt{zB}/r.
\tag{579.5}
$$

Thus

$$
-\operatorname{Tr}X_c(-r)L_{-r}
=\gamma zJ_*(d,A)+O(z^2+\alpha z+c\sqrt z).
\tag{579.6}
$$

Equations (577.4), (579.1) and (579.4)–(579.6) prove the relative estimate

$$
\left|\frac{G(-r)}z-J(\ell)\right|
\le C\bigl[t+p+\tau+z+\sqrt B+B(1+|\log(pB)|)\bigr].
\tag{579.7}
$$

Specifically, the source entropies cost at most $CzB(1+|\log(pB)|)$, the exactly subtracted upper logarithm costs $CzB|\log B|$, and the off-diagonal term costs $Cz\sqrt B$. All are proportional to $z$ before normalization.

## 580. Common loss and the ordinary residual relative to coherence

For $|x|\le1/2$ and $\xi\le p/2$ the following coarse bounds suffice:

$$
|G(x)|\le C\xi(1+|\log(p\tau)|),\qquad
\|E_c(x)\|_1\le Cc.
\tag{580.1}
$$

To check the small reference eigenvalue, write $\beta_x=(1-\tau)B_x$, $\epsilon_x=\tau A_x$ and $v_x=\sqrt{\tau(1-\tau)}cx$. The high reference eigenvalue is $\beta_x+O(\tau\xi)$, the low one is $\epsilon_x(1+O(\xi))$ by the exact determinant, and the eigenline angle is $O(\sqrt\tau c)$. Consequently

$$
\begin{gathered}
|(L_x)_{00}|\le C\tau\xi(1+|\log\tau|),\quad
|(L_x)_{11}|\le C\xi(1+|\log\tau|),\\
|(L_x)_{01}|\le C\sqrt\tau c(1+|\log\tau|).
\tag{580.2}
\end{gathered}
$$

Multiplication by $X_c$, together with (577.4) and (579.1), proves the loss bound in (580.1). No inverse $\tau$ is introduced. For the root bound use the exact formula (566.6), now with $m=B_xA_x-\xi x^2$ and $T=(1-\tau)B_x+\tau A_x+2\sqrt{\tau(1-\tau)m}$:

$$
K_c(x)=\frac1{\sqrt T}
\begin{pmatrix}
\sqrt{1-\tau}B_x+\sqrt\tau\sqrt m&\sqrt{1-\tau}cx\\
\sqrt\tau cx&\sqrt\tau A_x+\sqrt{1-\tau}\sqrt m
\end{pmatrix}.
\tag{580.3}
$$

Its denominator has a fixed positive floor here. Diagonal differences from $K_{\rm cl}$ are $O(\xi)$ and off-diagonal entries are $O(c)$, $O(\sqrt\tau c)$. Hence $K_c-K_{\rm cl}=O(c)$; likewise $X_c-X_{\rm cl}=O(c)$ and $P_c-P_{\rm cl}=O(c)$. Since $E_{\rm cl}=0$ and all factors are bounded, the norm bound in (580.1) follows. At the common flag,

$$
\frac{|bG(ar/b)|}{az}\le C\frac Ba(1+|\log(p\tau)|),\qquad
\frac{b\|E_c(ar/b)\|_1}{a\sqrt z}\le C\frac{\sqrt B}{a}.
\tag{580.4}
$$

These vanish with $B\asymp\tau$ even without exploiting the extra factor $x_1=O(a)$.

For the rare norm, $U_z=\sqrt{T_z}$ and $\delta=\sqrt{\tau/(1-\tau)}$ give exactly

$$
\begin{aligned}
K_cP_cK_c^*={}&p\delta^2U_ze_0e_0^*U_z
 +cs\delta U_z(e_0e_1^*+e_1e_0^*)U_z
 +s^2U_ze_1e_1^*U_z.
\tag{580.5}
\end{aligned}
$$

Compact positive functional calculus gives

$$
(U_z)_{01}=-\frac{\sqrt{dz}}{\sqrt d+\sqrt A}+O(z^{3/2}),\quad
(U_z)_{00}=\sqrt d+O(z),\quad(U_z)_{11}=\sqrt A+O(z).
\tag{580.6}
$$

At $z=0$ the returned diagonal in (580.5) is exactly $(pB,s^2A)$, equal to the source. Subtract this identity before estimating. Then

$$
\begin{gathered}
\frac{(E_c(-r))_{01}}{\sqrt z}
=\frac{s^2\sqrt{dA}}{\sqrt d+\sqrt A}+O(z+\sqrt B+\tau),\\
|(E_c(-r))_{00}|+|(E_c(-r))_{11}|\le Cz.
\tag{580.7}
\end{gathered}
$$

For example the first term of (580.5) has off-diagonal $O(p\tau\sqrt z)$; the cross term contributes $O(c\sqrt\tau)$ and the source off-diagonal is $O(c)$. Every diagonal difference vanishes at $z=0$, including in these terms; there is no additive $O(p\tau)$ remainder. Since the matrix with off-diagonal $q$ and zero diagonal has trace norm $2|q|$, norm Lipschitz continuity proves

$$
\frac{\|E_c(-r)\|_1}{\sqrt z}
=2C(\ell)+O(t+p+\sqrt z+\sqrt\tau).
\tag{580.8}
$$

Combining (579.7), (580.4) and (580.8), with $B=\ell\tau$, proves exactly the quantitative errors in (578.2).

## 581. Uniform limits, strict coefficient and physical attainability

The prescribed schedule implies $1-r\le L_+(ta)^{12}$, so $r\to1$ and

$$
\frac{\sqrt\tau}{a}=t^6a^5r^6\longrightarrow0,\qquad
\frac\tau a(1+|\log(p\tau)|)
=t^{12}a^{11}r^{12}\bigl[1+|\log(t^{14}a^{12}r^{12})|\bigr]\longrightarrow0.
\tag{581.1}
$$

These limits hold at arbitrary relative rates of $a,t$. The positive continuous functions $C,J$ have positive floors on $[L_-,L_+]$. Thus (578.2) yields eventual $\Delta>0$, (578.4) and (578.3). Algebra gives $R=4C^2/J$. For $\ell\ne1$, setting $y=\sqrt\ell$ gives

$$
\ell-1-\log\ell-(\sqrt\ell-1)^2=2(y-1-\log y)>0.
\tag{581.2}
$$

Hence $0<R(\ell)<4$, including the continuous value $R(1)=2$. Compactness makes both endpoint separations uniform.

The fixed-positive-$z$ matrix has the expansions

$$
\mathcal D(\ell,z)=zJ(\ell)+O(z^2),\qquad
\mathcal U(\ell,z)_{01}=-\sqrt z\,C(\ell)+O(z^{3/2}),
\tag{581.3}
$$

uniformly on the same positive compact $\ell$ interval. Thus Theorem 578.1 realizes its continuous small-$z$ coefficient in the physical family. The relative error analysis in §§577–580 is essential: the absolute common error $O(pa^2)$ from the fixed-positive-scale argument could otherwise exceed $az$.

Both windows are nonempty. Given small $a,t$, any positive compact $\ell$ and any desired $z\in(0,1)$ (bounded below one in the fixed-positive-scale case), solve

$$
1-r=\ell(ta r)^{12},\qquad
k^2=\frac{z(1-r)}{pr^2}=\ell z\,t^{10}a^{12}r^{10}.
\tag{581.4}
$$

The first equation has a unique solution in $(0,1)$ by strict monotonicity. The second gives $0<k<1$ eventually, and all exact determinants in (574.4) are positive. At $z\to0$ with $u=v$, this holds for arbitrarily fast positive approaches to zero. A fixed positive $k$ cannot reach $B\asymp\tau$ because (576.1) would force $k\to0$. Finally, the actual scale identity is $\tau/(k^2p)=t^{10}e^{12}/k^2$; $t^{22}e^{24}/k^2$ would instead equal $\tau^2/(k^2p)$.

## 582. Remaining endpoints, source attribution and acceptance scope

The new results close the comparable-positive-pivot interior for fixed $z_0\in(0,1)$ with arbitrary fixed $u,v$, and its entire relative $z\to0$ endpoint when $u=v$. They complement the fixed-$k$ theorem in §§558–564 and the $k\ge k_*>0$ exhaustion in §§565–573. They do not provide an exhaustion of all moving-$k\to0$ paths. In particular the following remain outside the proved relative estimates:

- $z\to0$ with $u\ne v$, where the exact diagonal contribution (577.1) can compete with coherence and must be retained;
- $B/\tau\to0$ or $B/\tau\to\infty$ while $k\to0$, including simultaneous degeneracy of other parameters; the uniform compact spectral floors used here do not cover these pivot endpoints;
- the moving-$k\to0$ Schur edge $F_0=1-tu r-z\to0^+$, including $z\to1$ at comparable pivots and an arbitrarily large $\log(1/F_0)$. The exact $F_0$, its eigenvalue and its actual source spectral multiplier must be retained, as in §§563 and 572; replacing $F_0$ by $1-z$ or absorbing that unbounded logarithm into an additive little-$o$ is unjustified.

Other simultaneous small-coherence regimes, including compact $r$ without a positive lower bound for $k$, are not certified by substituting a moving $k$ into §§560 or 568. Nor do these results treat noncommuting environmental directions, $Z\ne0$, other reference schedules or finite points outside the stated limits. Every proved positive-loss path here eventually has $N^2/\Delta<6$; the exactly commuting equality point has zero loss and zero residual. This supplies neither an unrestricted coefficient-six theorem for $C(2)$ nor a strict-above-six physical example.

The supplied fixed-positive-scale source is `round4/petz-zero-coherence-pivot-crossover.txt` (SHA-256 `d8dbd3f20b03f6bfcfbc5c1dd991a2c12762f89375e0e3c4ffc96ec483a24b3a`). The relative endpoint source is `round4/petz-small-coherence/proof.txt` (SHA-256 `58243bb64fe05d22e6bf8ba2466c6ff088ac9075eff2448558b44c0ca9e06191`), relative to `wu-warm-coherence-20261206`. That source records its independent analytic derivation before oracle comparison. The present audit checked its algebra independently, including the exact commuting subtraction, the logarithm coefficient at coinciding pivots and the absence of a coherence-independent residual error. It also made explicit the fixed-positive-scale quantitative bounds (575.3) and the common affine contribution (576.7).

The original fixed-$k$ manuscript `round3/petz-collapsing-manuscript.txt` (SHA-256 `3f0b850d2bfef6d66c854f9c152d3f679e291203d660760c8f19b17a574a6a3c`) agrees with §§558–564 and their original anchor at the current exact Theory pin. The supplied `round4/petz-moving-delivery/append.txt` agrees with the current suffix §§565–573 and its final anchor. Its underlying `round4/petz-moving/proof.txt` has SHA-256 `9333df0a1d74227a06a34537ac24970b59d7981b53375ab1506105a31b2a110c`. The small-coherence source used Theory pin `51e79ee1eb3b215c55f3b0fad17786fe36e9952f` and main-repository context `1869731339c566e740ccccea03dabd1da4419389`; the append here is anchored to the later explicit Theory revision containing #532, not to an assumed live branch tip. Source-family attribution in §573 remains in force. No external priority or exhaustive literature-search claim is made.

Supplementary direct arithmetic at 500 decimal digits checked 27 actual physical fixed-positive-$z$ cases with $u\ne v$, 15 positive small-$z$ cases down to $10^{-160}$ with equal and unequal rates of $a,t$, nine exact commuting cases, and the integral and root/log coefficients. Both retained marginals, $K_c^*K_c=M_c$, $\operatorname{Tr}Y=1$, the true entropy difference and exact subtraction identities were checked; the largest absolute identity error was below $4\times10^{-499}$. These finite diagnostics support the algebra and sampled convergence; the uniform assertions rest on the estimates proved above. This is an ordinary finite-matrix analytic proof, without a Lean, kernel or official-acceptance claim.

## 追加锚（本行以下为增补区）

## 583. Appendix · The moving-coherence Schur edge at unrestricted positive pivots

This appendix continues §§574–582 at the exact Theory revision
ce715f744f469326e01f7426e0b5ab824f28a81f, with main-repository context
b7e2e8f22ff7b502289e8498361ce77b7ff98afd. It closes the moving-$k$
Schur edge left open in §582, including both escaping-pivot limits.
It independently audits the supplied crossdomain-dec06-round5/petz-schur/proof.txt;
source attribution and acceptance scope are recorded in §590.
Logarithms are natural and trace norms are unhalved.

Retain exactly the physical family (574.1)–(574.5), including
$C=D=\operatorname{diag}(-1,1)$, $W=kD$, $U=uD$, $V=vD$ and
$Z=0$. Fix real $u,v$, and suppose

$$
\begin{gathered}
a,t,k\longrightarrow0,\quad 0<a\le\tfrac12,\quad 0<t,k<1,\quad
0<r<1,\quad r\longrightarrow1,\\
b=1-a,\quad p=t^2,\quad s=\sqrt{1-p},\quad e=ar,\quad
\tau=(te)^{12},\quad B=1-r,\quad \ell=B/\tau,\\
c=kt,\quad \xi=c^2,\quad z=\xi r^2/B,\quad
A=1-tu r,\quad V=1-tv r,\quad
F_0=A-z>0,\quad F_0\longrightarrow0.
\tag{583.1}
\end{gathered}
$$

Here $z\to1$ is equivalent to $F_0\to0$. There is no rate
restriction on $F_0$, no compactness restriction on $\ell>0$, and
no relation between the rates of $a,t$. Write

$$
d=(1-\tau)\ell,\quad L=\log(1/F_0),\quad
j=\log_+(1/d),\quad H=L+j,\quad
D_0=s^2 t r|v-u|.
\tag{583.2}
$$

For precision, the matrices being evaluated are

$$
\begin{gathered}
(a_0,a_1)=(a,b),\qquad (x_0,x_1)=(-r,ar/b),\\
B_x=1+x,\quad A_u(x)=1+tux,\quad A_v(x)=1+tvx,\\
P_c=\begin{pmatrix}p&cs\\cs&s^2\end{pmatrix},
\quad Q=\operatorname{diag}(1-\tau,\tau),\\
X_c(x)=\begin{pmatrix}
pB_x+\xi(A_v(x)-B_x)&csA_v(x)\\
csA_v(x)&s^2A_v(x)
\end{pmatrix},\\
M_c(x)=\begin{pmatrix}B_x&cx\\cx&A_u(x)\end{pmatrix},\quad
S_c(x)=\sqrt Q M_c(x)\sqrt Q,\quad
K_c(x)=\sqrt{S_c(x)}Q^{-1/2},\\
\rho=\bigoplus_j a_jX_c(x_j),\quad
\sigma=\bigoplus_j a_jS_c(x_j),\quad
Y=\bigoplus_j a_jK_c(x_j)P_cK_c(x_j)^*,\\
N=\|\rho-Y\|_1,\qquad
\Delta=D(\rho\Vert\sigma)-D(P_c\Vert Q).
\tag{583.3}
\end{gathered}
$$

All blocks are faithful eventually: the only nonautomatic reference
condition is precisely $F_0>0$. The identities (574.3)–(574.4) apply
unchanged. In particular,
$\sum a_jX_c(x_j)=P_c$, $\sum a_jS_c(x_j)=Q$,
$K_c^*K_c=M_c$, $\sum a_jM_c(x_j)=I$ and
$\operatorname{Tr}Y=1$. With $A_E=\operatorname{diag}(a,b)$ the
actual environmental marginals are still

$$
\rho_E=A_E+te(1-(1-k^2)p)vD+(1-k^2)peD,\qquad
\sigma_E=A_E+(1-\tau)eD+\tau te uD.
\tag{583.4}
$$

Thus no physical marginal is replaced by a limiting model.

Let $\Pi_L$ be the low spectral projection of the exact scaled rare
reference

$$
T=S_c(-r)/\tau=
\begin{pmatrix}d&-\sqrt{dz}\\-\sqrt{dz}&A\end{pmatrix},
\qquad w=\operatorname{Tr}(X_c(-r)\Pi_L).
\tag{583.5}
$$

This $w$ is the actual source spectral weight, not merely the
second-coordinate weight of $\Pi_L$. Define the commuting chemical
baseline using the same $a,t,r,\tau,u,v$ at $c=0$:

$$
\Delta_{\rm cl}=s^2\sum_j a_j A_v(x_j)
                  \log\frac{A_v(x_j)}{A_u(x_j)},\qquad
N_{\rm cl}=2aD_0.
\tag{583.6}
$$

**Theorem 583.1 (uniform Schur-edge expansion).** Along every path
(583.1), with constants depending only on fixed $u,v$,

$$
\begin{aligned}
\Delta&=\Delta_{\rm cl}
 +a\{wL+(w-pB)j+O(w)\},\\
w&=\frac{d}{1+d}(1+o(1)),\qquad \frac{pB}{w}=o(1),\\
N&=a\{\sqrt{D_0^2+4w}+D_0\}
          +o\bigl(a(D_0+\sqrt w)\bigr).
\tag{583.7}
\end{aligned}
$$

The $O(w)$ constant is independent of $d,F_0$. In particular the
coefficient of the potentially arbitrarily large $L$ is the exact
$w$. Equivalently,

$$
\begin{gathered}
\Delta=\Delta_{\rm cl}+awH(1+o(1)),\\
\Delta_{\rm cl}=\tfrac a2D_0^2(1+o(1))\quad(u\ne v),
\qquad \Delta_{\rm cl}=0\quad(u=v),\\
\Delta>0,\qquad 0<\frac{N^2}{\Delta}\le(8+o(1))a\longrightarrow0.
\tag{583.8}
\end{gathered}
$$

All little-$o$ statements hold along arbitrary allowed joint
limits, including nonconvergent $\ell$. The constant eight is
attained asymptotically in this physical family when $u\ne v$.

## 584. Uniform spectrum and the actual rare eigenweight

Since $\xi=k^2p=o(p)$ and $z\to1$, one has $\xi\sim B=o(p)$.
Let $h>l>0$ be the eigenvalues of $T$. Exactly,

$$
h+l=d+A,\qquad hl=dF_0,\qquad l=dF_0/h,\qquad
\Pi_L=(hI-T)/(h-l).
\tag{584.1}
$$

The bounds $h\ge\max(d,A)$, $A=1+O(t)$ imply
$l/d=O(F_0)$, $l/(d+A)=O(F_0)$ and
$h-l\asymp d+A$, uniformly for all $d>0$. Consequently

$$
\theta:=(\Pi_L)_{11}
 =\frac{d-l}{d+A-2l}
 =\frac d{d+A}(1+O(F_0)),\qquad
(\Pi_L)_{01}=\frac{\sqrt{dz}}{h-l}>0.
\tag{584.2}
$$

Put $\alpha=(X_c(-r))_{00}=pB+\xi(V-B)$,
$\gamma=(X_c(-r))_{11}=s^2V$, and
$\eta=(X_c(-r))_{01}=csV$. Then
$\alpha=O(B)$, $\eta=O(\sqrt B)>0$ and
$\gamma=1+O(t+p)$, while

$$
\begin{gathered}
w=\alpha(1-\theta)+\gamma\theta+2\eta(\Pi_L)_{01},\\
\frac{\alpha}{\theta}\le C(\tau+B),\qquad
\frac{\eta(\Pi_L)_{01}}{\theta}\le C\sqrt\tau.
\tag{584.3}
\end{gathered}
$$

For example $B/d=\tau/(1-\tau)$, so the first estimate follows
by dividing $O(B)$ by $d/(d+A)$; the second follows by dividing
$O(\sqrt B\sqrt d/(d+A))$ by the same quantity. Thus

$$
w=\frac d{1+d}
 \{1+O(t+p+F_0+B+\sqrt\tau)\},\qquad
\frac{\alpha}{w}+\frac{\xi}{w}\le C(\tau+B).
\tag{584.4}
$$

This proves the weight assertions in (583.7). It does not replace
$w$ in the additive term $wL$ by an asymptotic surrogate.

## 585. Exact chemical subtraction and a stronger source-entropy estimate

At $c=0$,
$X_{\rm cl}(x)=\operatorname{diag}(pB_x,s^2A_v(x))$,
$S_{\rm cl}(x)=\operatorname{diag}((1-\tau)B_x,\tau A_u(x))$
and $K_{\rm cl}(x)=\operatorname{diag}(\sqrt{B_x},\sqrt{A_u(x)})$.
Diagonal evaluation and $\sum a_jx_j=0$ give (583.6), including
the factor two in the unhalved norm.

Let $H_c(x)=\operatorname{Tr}X_c(x)\log X_c(x)$,
$\delta H(x)=H_c(x)-H_{\rm cl}(x)$,
$J_x=\log S_c(x)-\log S_{\rm cl}(x)$, and use the exact block
loss $\Psi_c$ of (574.5). The identity (577.4) extends to unequal
$u,v$ without changing its form except for $A_v$:

$$
\begin{aligned}
G(x)&:=\Psi_c(x)-\Psi_{\rm cl}(x)\\
 &=\delta H(x)-\delta H(0)
   -\xi(A_v(x)-B_x)\log B_x-\operatorname{Tr}X_c(x)J_x,\\
\Delta-\Delta_{\rm cl}&=aG(-r)+bG(ar/b).
\tag{585.1}
\end{aligned}
$$

This is an exact subtraction, with the retained-marginal logarithms
included; it does not impose $u=v$.

Uniformly for $-r\le x\le1/2$,

$$
|\delta H(x)|\le C\xi(1+|\log p|).
\tag{585.2}
$$

On $|x|\le1/2$ one also has the difference bound

$$
|\delta H(x)-\delta H(0)|
 \le C\xi|x|(1+|\log p|).
\tag{585.3}
$$

To prove them, interpolate $\xi$ by $y\in[0,\xi]$, replacing
the source off-diagonal by $sA_v(x)\sqrt y$. The trace and
determinant are

$$
pB_x+s^2A_v(x)+y(A_v(x)-B_x),\qquad
(p-y)s^2B_xA_v(x).
\tag{585.4}
$$

Eventually $\xi\le p/2$. The high root has a fixed positive floor
and gap, and its $y$ derivative is $O(1)$. The low root is
comparable to $pB_x$, and its $y$ derivative is $O(B_x)$, by
dividing the determinant by the high root. Thus the entropy
derivative is bounded by
$C[1+B_x|\log(pB_x)|]\le C(1+|\log p|)$.
Integration proves (585.2), retaining the small factor $B_x$
that removes an otherwise unnecessary $|\log B_x|$.

On the compact $x$ interval, the low-root $x$ derivative is
$O(p)$, its mixed $x,y$ derivative is $O(1)$, and all pivots
are bounded below before the factor $p$. Differentiating the
entropy derivative therefore gives the same
$C(1+|\log p|)$ bound. Integrating first in $y$, then from
zero to $x$, proves (585.3). Trace and determinant make these
derivatives regular at $y=0$; no differentiation of $\sqrt y$
at zero is required.

For later use set $g(q)=q\log q-q+1$. Since
$\sum a_j(A_v(x_j)-A_u(x_j))=0$,

$$
\begin{aligned}
\Delta_{\rm cl}
 &=s^2\sum_j a_jA_u(x_j)
            g\!\left(\frac{A_v(x_j)}{A_u(x_j)}\right)\\
 &=\frac{s^2p(v-u)^2ar^2}{2b}(1+O(t))
  =\tfrac a2D_0^2(1+o(1))\quad(u\ne v).
\tag{585.5}
\end{aligned}
$$

Here $g(1+h)=h^2(1+O(h))/2$ and
$\sum a_jx_j^2=ar^2/b$. If $u=v$, both the chemical loss and
the commuting residual vanish exactly.

## 586. Rare loss with unrestricted Schur and pivot logarithms

The scalar $\log\tau$ cancels in $J_{-r}$, leaving
$J_{-r}=\log T-\operatorname{diag}(\log d,\log A)$. From
$l=dF_0/h$, the exact spectral decomposition gives

$$
\begin{aligned}
-\operatorname{Tr}X_c(-r)\log T+\alpha\log d+\gamma\log A
 &=wL+R,\\
R&=w\log(h^2/d)+\alpha\log d+\gamma\log A
                 -(\alpha+\gamma)\log h,\\
G(-r)&=wL+R-\xi(V-B)\log B+\delta H(-r)-\delta H(0).
\tag{586.1}
\end{aligned}
$$

These formulas keep the exact multiplier of $L$, for every
positive $F_0$.

If $d\le1$, then $h=A+d-l$,
$\log h-\log A=O(d)$, $d=O(w)$ and $\alpha=O(w)$.
Rearrange, without changing $w$, as

$$
\begin{aligned}
R&=(w-\alpha)\log(1/d)+(2w-\alpha)\log A\\
 &\hspace{12mm}+(2w-\alpha-\gamma)(\log h-\log A)\\
 &=(w-\alpha)j+O(w).
\tag{586.2}
\end{aligned}
$$

Because $\xi(V-B)=\alpha-pB$ and
$B=\tau d/(1-\tau)$, substituting in (586.1) yields

$$
\begin{aligned}
G(-r)={}&wL+(w-pB)j+O(w)\\
 &+(\alpha-pB)\log((1-\tau)/\tau)
                  +\delta H(-r)-\delta H(0).
\tag{586.3}
\end{aligned}
$$

For $d\le1$, (584.4) bounds the second line, divided by $w$,
by

$$
C\tau(1+|\log\tau|)+C\tau(1+|\log p|)=o(1).
\tag{586.4}
$$

The prescribed $\tau=(tar)^{12}$, with $r\to1$, justifies
both limits at arbitrary relative rates of $a,t$.
There is no assumption comparing $j$ with $L$.

If $d\ge1$, instead write

$$
R=(w-\gamma)\log d
 +(2w-\alpha-\gamma)\log(h/d)+\gamma\log A.
\tag{586.5}
$$

Here $w$ has a positive lower bound,
$|w-\gamma|\le C/(1+d)+C\sqrt\tau$, and
$\log(h/d)=O(1/d)$. Since $d<(1-\tau)/\tau$,
$\sqrt\tau\log d\le\sqrt\tau\log(1/\tau)=o(1)$.
Thus $R=O(w)$. The other terms in (586.1) satisfy

$$
\xi|V-B||\log B|=O(B|\log B|)=o(w),\qquad
|\delta H(-r)-\delta H(0)|
 \le CB(1+|\log p|)=o(w),
\tag{586.6}
$$

using $B=o(p)$. Combining the two cases proves

$$
G(-r)=wL+(w-pB)j+O(w)
\tag{586.7}
$$

uniformly over every $d>0$ and unrestricted positive $F_0\to0$.
In particular neither $F_0$ is replaced by $1-z$, nor is an
unbounded logarithm absorbed into an additive little-$o$.

## 587. Common flag estimates relative to the rare weight

On $|x|\le1/2$, the unscaled diagonal pivots have fixed floors.
The high reference eigenvalue is
$(1-\tau)B_x+O(\tau\xi x^2)$; the low one divided by $\tau$
is $A_u(x)+O(\xi x^2)$, by the determinant; and its eigenline
angle is $O(\sqrt\tau c|x|)$. Spectral interpolation of the
logarithm gives

$$
\begin{aligned}
|(J_x)_{00}|&\le C\tau\xi x^2(1+|\log\tau|),\\
|(J_x)_{11}|&\le C\xi x^2+C\tau\xi x^2(1+|\log\tau|),\\
|(J_x)_{01}|&\le C\sqrt\tau c|x|(1+|\log\tau|).
\tag{587.1}
\end{aligned}
$$

In the second line the low-eigenvalue logarithm changes by
$O(\xi x^2)$; a factor $|\log\tau|$ occurs only with the
small eigenline rotation. This distinction avoids a spurious
large unweighted logarithm.

Multiply by $X_{00}=O(p)$, $X_{11}=O(1)$,
$X_{01}=O(c)$ and use (585.3) and
$|(A_v(x)-B_x)\log B_x|\le Cx^2$. Since
$\sqrt\tau(1+|\log\tau|)$ is bounded, (585.1) gives

$$
|G(x)|\le C\xi|x|(1+|\log p|),\qquad
|bG(ar/b)|\le Ca\xi(1+|\log p|)=o(aw).
\tag{587.2}
$$

The final step uses $\xi/w\le C(\tau+B)$,
$B=o(p)$ and $\tau|\log p|\to0$.
Thus the common error is relative to the possibly arbitrarily
small $w$. An absolute $O(\sqrt\tau)$ estimate would not
justify division by $w$ when $d\to0$.

For the norm, let $E_c=X_c-K_cP_cK_c^*$. The exact root formula
(580.3) has denominator uniformly bounded below on this compact
interval. Its diagonal differences from $K_{\rm cl}$ are
$O(\xi x^2)$, with $x$ derivatives $O(\xi|x|)$;
its off-diagonal entries and their derivatives are respectively
$O(c|x|)$ and $O(c)$, uniformly in $\tau$. The same entrywise
calculation gives
$\|\partial_x(E_c-E_{\rm cl})\|_1\le Cc$.
Both residuals vanish at $x=0$, including when $u\ne v$.
Integration and norm Lipschitz continuity therefore give

$$
\begin{gathered}
\|E_c(x)-E_{\rm cl}(x)\|_1\le Cc|x|,\\
b\|E_c(ar/b)\|_1=aD_0+O(ac)
                     =aD_0+o(a\sqrt w).
\tag{587.3}
\end{gathered}
$$

Here $E_{\rm cl}(x)=\operatorname{diag}(0,s^2t(v-u)x)$, and
$c/\sqrt w\le C\sqrt{\tau+B}\to0$.
Equations (586.7) and (587.2) already prove the loss expansion
in (583.7).

## 588. Rare ordinary norm without an absolute small-pivot error

Put $U_T=\sqrt T$. The positive two-dimensional root identity gives

$$
\begin{gathered}
K_c(-r)=U_T\operatorname{diag}
       \bigl(\sqrt{\tau/(1-\tau)},1\bigr),\\
|(U_T)_{01}|^2=\frac{dz}{d+A+2\sqrt{dF_0}}
            =\frac d{1+d}(1+o(1))=w(1+o(1)),\\
\|U_Te_1\|^2=A.
\tag{588.1}
\end{gathered}
$$

The relative error is uniform in $d$, since
$2\sqrt{dF_0}/(d+A)=O(\sqrt{F_0})$.
Write the columns of $K_c(-r)$ as $f_0,f_1$.
Exactly $\|f_0\|^2=B$, $f_1=U_Te_1$ and
$\|f_1\|^2=A$. The $f_0f_0^*$ term in $K_cP_cK_c^*$
has norm $pB$, and the cross term has norm at most
$2cs\sqrt{BA}=O(B)$. Also

$$
\|X_c(-r)-s^2Ve_1e_1^*\|_1\le C(c+pB).
\tag{588.2}
$$

All these errors are $o(\sqrt w)$:
$c/\sqrt w\le C\sqrt{\tau+B}\to0$ and
$pB/\sqrt w\to0$.
The remaining matrix $Ve_1e_1^*-f_1f_1^*$ has trace $V-A$
and determinant $-V|(U_T)_{01}|^2<0$, so its trace norm is
exactly

$$
\sqrt{(V-A)^2+4V|(U_T)_{01}|^2}.
\tag{588.3}
$$

Multiplying by $s^2$, applying (588.1) and recalling
$D_0=s^2|V-A|$ proves

$$
\|E_c(-r)\|_1
 =\sqrt{D_0^2+4w}+o(D_0+\sqrt w).
\tag{588.4}
$$

Together with (587.3) this proves the norm expansion in (583.7).
No absolute error independent of $w$ has been divided by a
vanishing rare weight.

## 589. Uniform collapse, the necessary extra logarithm and attained eight

Since $pB/w=o(1)$, $j\le H$ and $L\to\infty$, the loss formula
(583.7) implies
$\Delta=\Delta_{\rm cl}+awH(1+o(1))$. In conjunction with
(585.5), for equal as well as unequal $u,v$ this gives

$$
\Delta=a(D_0^2/2+wH)(1+o(1))>0.
\tag{589.1}
$$

From the norm expansion,
$N\le2a(D_0+\sqrt w)(1+o(1))$. Weighted Cauchy–Schwarz yields

$$
(D_0+\sqrt w)^2
 \le(D_0^2/2+wH)(2+1/H),
\tag{589.2}
$$

which proves $N^2/\Delta\le(8+o(1))a\to0$.
The rare norm is eventually positive by (588.4), so the score is
strictly positive too.

If $D_0=o(\sqrt w)$, in particular if $u=v$, the sharper result is

$$
\frac{N^2}{\Delta}\sim\frac{4a}{H},\qquad
H=\log(1/F_0)+\log_+(1/\ell)+o(1).
\tag{589.3}
$$

The replacement of $j$ by $\log_+(1/\ell)$ costs $o(1)$,
because $d=(1-\tau)\ell$ and the positive-part function is
Lipschitz. If $\ell$ stays in a fixed positive compact interval,
then

$$
\Delta=awL+O(a),\qquad
\frac Na=2\sqrt{\frac{\ell}{1+\ell}}+o(1),\qquad
\frac{N^2}{\Delta}\sim\frac{4a}{L}.
\tag{589.4}
$$

If $\ell\to\infty$, the same loss and score conclusions hold and
$w\to1$, $N/a\to2$. More generally (589.3) holds whenever
$\ell$ is bounded away from zero, since $D_0\to0$.

The extra small-pivot logarithm is necessary. Take $u=v=0$,
$a=t\to0$, $\tau_0=(ta)^{12}$, and prescribe

$$
B=\tau_0e^{-1/a},\quad r=1-B,\quad \tau=(tar)^{12},\quad
F_0=e^{-1/\sqrt a},\quad z=1-F_0,\quad
k^2=\frac{Bz}{pr^2}.
\tag{589.5}
$$

These are faithful physical points with $0<k<1$ eventually.
Here $\ell\sim e^{-1/a}$, $j=a^{-1}+o(1)$ and $L=a^{-1/2}$.
Consequently

$$
\frac{N^2/\Delta}{4a/L}\sim\frac{L}{L+j}\longrightarrow0.
\tag{589.6}
$$

Thus the compact-pivot equivalent $4a/L$ cannot be asserted at
arbitrary small pivots, even for equal $u,v$.

For attained eight, fix any unequal $u,v$, put $a=t\to0$,
$\tau_0=(ta)^{12}$, and take

$$
\begin{gathered}
B=\tau_0e^{-1/t^4},\quad r=1-B,\quad \tau=(tar)^{12},\\
F_0=e^{-1/t},\quad z=1-tu r-F_0,\quad
k^2=\frac{Bz}{pr^2}.
\tag{589.7}
\end{gathered}
$$

Eventually $z>0$, $0<k<1$, and the actual rare Schur
complement is exactly the displayed $F_0>0$; all other
determinants are positive. Further,
$w\sim e^{-1/t^4}$, $H=t^{-4}+t^{-1}+o(1)$, so
$wH=o(p)$, whereas $D_0^2\sim p(v-u)^2$. Hence

$$
N\sim2aD_0,\qquad
\Delta\sim\tfrac a2D_0^2,\qquad
\frac{N^2}{\Delta}\sim8a.
\tag{589.8}
$$

This is asymptotic attainment of the coefficient eight in the
vanishing score bound, not a finite-point score of eight or an
above-six example. It also shows why a bound of order $a/L$
cannot cover all unequal-$u,v$ small-pivot paths: on (589.7) the
ratio to $a/L$ diverges.

## 590. Independent audit, provenance and acceptance scope

The audited source is crossdomain-dec06-round5/petz-schur/proof.txt,
SHA-256 e1b7cb8ea197b5cf7e0a1578f1443c5be48502809a9384c26e0b0be19f053402,
relative to the research workspace crossdomain-open-anchor-01a1da1d.
Its comparable-pivot predecessor is
wu-warm-coherence-20261206/round4/petz-comparable-pivot-schur-edge.txt,
SHA-256 3d62beb4308defeba478b037d6f20303c3e9d5ab7085a218be4e77573a7cc47c;
the companion positive-pivot crossover note has SHA-256
d8dbd3f20b03f6bfcfbc5c1dd991a2c12762f89375e0e3c4ffc96ec483a24b3a.
The supplied proof is the source of the unrestricted-pivot extension,
the additional logarithm, the chemical-baseline comparison and both
example paths. This append independently checked their algebra and
uniform errors, and provides their complete analytic justification
in the continuation's notation. It confirms the source conclusions
under exactly (583.1).

At the exact main pin stated in §583, repository-first inspection
read PetzPhysicalQubitRoot.lean, PetzPhysicalFirstVariation.lean,
PetzTwoFlagContraction.lean and PetzQubitBoundaryEstimates.lean in
D5/S3/Quantum/Recovery. The positive two-dimensional root identity
underlying normalizedRoot_formula and the physical_firstVariation
declaration provide existing related machinery; the inspected
declarations do not state Theorem 583.1. The physical family,
marginal identities, finite-reference loss and chemical subtraction
are reused from Theory §§558–559 and §§574–582. All source claims
refer to the specified exact revision blobs, independently of later
shared-checkout HEADs. This is not an exhaustive library or external
literature priority claim.

Fresh independent direct arithmetic checked 26 actual physical
two-by-two cases: 18 cases across small, comparable and large pivots
with three unequal rate pairs for $a,t$ and equal or unequal
$u,v$; two cases with opposite orderings of the pivot and Schur
logarithms; three points on (589.5); and three on the exact
exponential path (589.7). Precision ranged from 420 to 2005 decimal
digits. Checks included both retained and environmental marginals,
determinants, $K_c^*K_c=M_c$, $\operatorname{Tr}Y=1$, the true
relative-entropy difference, the unequal-$u,v$ subtraction,
the actual eigenweight, the exact rare logarithm identity and the
rank-one residual norm formula. The largest checked normalized
identity error was below $4.1\times10^{-203}$. The native
diagnostic command exited with code zero; its actual terminal log
and structured result accompany the append package.

These finite diagnostics support the algebra and sampled behavior;
the unrestricted limits and asymptotic attainment rely on
§§584–589, not sampling. This is an ordinary analytic proof, without
a Lean, kernel or official-acceptance claim. The package was
prepared read-only against both repositories, without a build,
Git mutation, worktree creation or publication.

The result closes the full Schur edge (583.1), including its
escaping-pivot limits. It does not close $z\to0$ with arbitrary
unequal $u,v$, other moving-$k$ regimes away from this edge,
noncommuting environmental directions, $Z\ne0$, other reference
schedules, finite-point optimal constants, or unrestricted $C(2)$.
Earlier source-family attribution remains in force.

## 追加锚（本行以下为增补区）

## 591. Appendix · Relative coherence estimates and exhaustion of the sharp two-flag family

This appendix continues §§574–590 at the exact Theory revision
`4a3f1f5480b61f40770372ee1027321aa82c5a7e`, with main-repository
context `0da862f062a83cd7423caea6c1e6420b45310b97`. It closes the
moving-$k\to0$ regimes left open in §582 outside the Schur edge already
proved in Theorem 583.1. The supplied source and the independent audit
are identified in §601. All logarithms are natural and trace norms
are unhalved.

Retain exactly the physical family (574.1)–(574.5), equivalently
(583.3): $C=D=\operatorname{diag}(-1,1)$, $W=kD$, $U=uD$,
$V=vD$, $Z=0$, and two environmental flags. In the notation below
$V_x$ denotes the scalar $1+tvx$, rather than the environmental matrix.
Fix real $u,v$. Set

$$
\begin{gathered}
b=1-a,\quad e=ar,\quad p=t^2,\quad s=\sqrt{1-p},\quad
c=kt,\quad\xi=c^2,\quad\tau=(tar)^{12}>0,\\
0<a\le\tfrac12,\quad0<t,k<1,\quad0<r<1,\qquad
(a_0,a_1)=(a,b),\quad(x_0,x_1)=(-r,ar/b),\\
B_x=1+x,\quad U_x=1+tux,\quad V_x=1+tvx,\quad
F_x=U_x-\xi x^2/B_x.
\tag{591.1}
\end{gathered}
$$

The exact matrices, displayed to fix the ordinary recovery convention, are

$$
\begin{gathered}
P_c=\begin{pmatrix}p&cs\\cs&s^2\end{pmatrix},\quad
Q=\operatorname{diag}(1-\tau,\tau),\\
X_c(x)=\begin{pmatrix}pB_x+\xi(V_x-B_x)&csV_x\\csV_x&s^2V_x\end{pmatrix},
\quad M_c(x)=\begin{pmatrix}B_x&cx\\cx&U_x\end{pmatrix},\\
S_c(x)=\sqrt Q M_c(x)\sqrt Q,\quad K_c(x)=\sqrt{S_c(x)}Q^{-1/2},\\
\rho=\bigoplus_j a_jX_c(x_j),\quad\sigma=\bigoplus_j a_jS_c(x_j),
\quad Y=\bigoplus_j a_jK_c(x_j)P_cK_c(x_j)^*,\\
E_c(x)=X_c(x)-K_c(x)P_cK_c(x)^*,\quad
N=\sum_j a_j\|E_c(x_j)\|_1,\quad
\Delta=D(\rho\Vert\sigma)-D(P_c\Vert Q).
\tag{591.2}
\end{gathered}
$$

Impose $V_{x_j}>0$ and $F_{x_j}>0$. Since $B_{x_j}>0$,
the determinants

$$
\det P_c=(p-\xi)s^2,\quad
\det X_c(x)=(p-\xi)s^2B_xV_x,\quad
\det S_c(x)=\tau(1-\tau)B_xF_x
\tag{591.3}
$$

and the positive lower source pivot prove faithfulness. The reference
condition also implies $U_x>0$. The identity $\sum a_jx_j=0$ gives

$$
\sum a_jX_c(x_j)=P_c,\quad\sum a_jS_c(x_j)=Q,\quad
\sum a_jM_c(x_j)=I,\quad K_c^*K_c=M_c,\quad\operatorname{Tr}Y=1.
\tag{591.4}
$$

Thus $\rho,\sigma$ are normalized and their retained marginals are exactly
$P_c,Q$. Their environmental marginals are, with $A_E=\operatorname{diag}(a,b)$,

$$
\rho_E=A_E+te[1-(1-k^2)p]vD+(1-k^2)peD,\qquad
\sigma_E=A_E+(1-\tau)eD+\tau te uD.
\tag{591.5}
$$

Indeed $\operatorname{Tr}X_c=(p-\xi)B_x+(s^2+\xi)V_x$ and
$\operatorname{Tr}S_c=(1-\tau)B_x+\tau U_x$, proving both formulas
without changing any physical marginal.

**Theorem 591.1 (complete moving-coherence collapse in this family).**
Fix $u,v$. Along every faithful path (591.1)–(591.2) with $a,t,k\to0$
at arbitrary rates, one has eventually $\Delta>0$ and
$N^2/\Delta\to0$. No lower bound on $r,k$, rare pivot ratio or positive
coherence scale is required. Combining this assertion with Theorem 565.1
gives the same conclusion uniformly over all admissible $0<k<1$ as
$a,t\to0$.

The proof is given in §§592–600. It supplies relative compact-amplitude
and non-Schur estimates before invoking Theorem 583.1 on its exact
Schur-edge domain. It does not substitute moving parameters into
fixed-parameter errors. The exactly commuting point $k=0,u=v$ has
$\Delta=N=0$ and is not assigned a score.

## 592. Exact commuting subtraction and the chemical baseline

Every subscript ${\rm cl}$ below means $c=0$ with the same positive
$a,t,r,\tau,u,v$. It never means $\tau=0$. Direct diagonal evaluation gives

$$
\begin{gathered}
E_{\rm cl}(x)=\operatorname{diag}(0,s^2t(v-u)x),\\
\Delta_{\rm cl}=s^2\sum_j a_j V_{x_j}\log(V_{x_j}/U_{x_j}),\qquad
N_{\rm cl}=2s^2te|v-u|.
\tag{592.1}
\end{gathered}
$$

In particular both vanish exactly when $u=v$. Put $d_{\rm chem}=v-u$ and
$V_*=\sum a_jx_j^2=ar^2/b=e^2/(ab)$. The exact identity

$$
[V_x\log(V_x/U_x)]''=\frac{p d_{\rm chem}^2}{V_xU_x^2}
\tag{592.2}
$$

follows by two derivatives and $vU_x-uV_x=v-u$. Taylor's formula and
$\sum a_jx_j=0$ therefore imply, uniformly for the two flags,

$$
\Delta_{\rm cl}=\frac{s^2p d_{\rm chem}^2}{2}V_*[1+O(t)].
\tag{592.3}
$$

For $d_{\rm chem}=0$ this is an exact zero, rather than division by a
vanishing baseline.

Define $H_c(x)=\operatorname{Tr}X_c(x)\log X_c(x)$,
$\delta H=H_c-H_{\rm cl}$ and
$J_x=\log S_c(x)-\operatorname{diag}(\log((1-\tau)B_x),\log(\tau U_x))$.
The exact retained-logarithm cancellation (585.1) reads

$$
G(x)=\delta H(x)-\delta H(0)-\xi(V_x-B_x)\log B_x
                       -\operatorname{Tr}X_c(x)J_x,\qquad
\Delta-\Delta_{\rm cl}=\sum_j a_jG(x_j).
\tag{592.4}
$$

For $\mathcal C f(x)=f(x)-f(0)-xf'(0)$, the weighted sum of $G$
equals that of $\mathcal C G$. All $x$ derivatives in this appendix
hold $a,t,c,\tau$ fixed, so this centering uses the same positive
reference at both flags.

## 593. Source entropy: remove the affine logarithm before estimating

Interpolate $\xi$ by $y\in[0,\xi]$ in $X_c(x)$, including the source
off-diagonal $sV_x\sqrt y$. Eventually $\xi\le p/2$. Its trace and
determinant are exactly

$$
T_y=pB_x+s^2V_x+y(V_x-B_x),\qquad
D_y=(p-y)s^2B_xV_x.
\tag{593.1}
$$

Uniformly for $-1\le x\le1$, small $t$ and $0\le y\le p/2$, the high
root $\lambda_H$ has a fixed positive floor and gap and is smooth in
$x,y,p,t$ up to $B_x=0$. Factor the low root as

$$
\lambda_L=(p-y)B_x\theta,\qquad\theta=s^2V_x/\lambda_H.
\tag{593.2}
$$

At $y=0$, $\lambda_H=s^2V_x$ and $\theta=1$. The high-root quadratic
formula has a denominator bounded away from zero; its derivatives
of every fixed order are bounded on this small closed parameter domain.
Consequently $\theta-1=O(p)$ and $\partial_y\theta=O(1)$, also after
up to two $x$ derivatives. In particular

$$
\partial_y\lambda_L=-B_x+B_xR,\quad R=O_{C^2}(p),\qquad
\partial_y\lambda_H=V_x-B_xR.
\tag{593.3}
$$

Differentiating spectral entropy and using (593.2) gives

$$
\partial_y H_y(x)=-B_x\log(p-y)-B_x\log B_x-B_x
                    +V_x(\log V_x+1)+R_y(x),
\tag{593.4}
$$

where $B\log B$ is extended continuously at zero and

$$
\sup_{-1\le x\le1}|R_y(x)|+|R_y'(0)|
       \le Cp(1+|\log p|).
\tag{593.5}
$$

On any fixed interval $B_x\ge\beta_*>0$, including the common-flag
interval $|x|\le1/2$, the same bound holds for the $C^2$ norm.
To check the potentially singular term explicitly, the low contribution is

$$
(-B_x+B_xR)[\log(p-y)+\log B_x+\log\theta+1].
$$

After removing the first three terms of (593.4), its absolute remainder
is at most $Cp[B_x(1+|\log p|)+B_x|\log B_x|]$. The remaining high
contribution differs from $V_x(\log V_x+1)$ by $O(p)$ with the indicated
derivatives. This proves (593.4)–(593.5) with constants independent of
$y/p$. The factorization also justifies the continuous entropy derivative
at $B_x=0$; physical points themselves have $B_x>0$.

On $B_x\ge\beta_*$, integration in $y$ followed by two $x$ derivatives
removes the affine term $-B_x\log(p-y)$ exactly. The second derivative
of $V_x(\log V_x+1)$ is $(tv)^2/V_x=O(p)$. Hence

$$
\delta H''(x)=\xi[-B_x^{-1}+O(p(1+|\log p|))].
\tag{593.6}
$$

For $r\ge1/2$ and small $a$, instead center (593.4) before summing.
The affine logarithm and $-B_x$ disappear exactly. The centered
$B_x\log B_x$ is bounded at $-r$ and is $O(x_1^2)$ at $x_1=ar/b$;
the centered $V_x$ term is $O(px^2)$. By (593.5), the centered remainder
is $O(p(1+|\log p|))$ at $-r$ and
$O(p(1+|\log p|)x_1^2)$ at the common flag. Since $bx_1^2=O(a^2)$,
integration gives the stronger uniform bound

$$
\left|\sum_j a_j[\delta H(x_j)-\delta H(0)]\right|\le Ca\xi.
\tag{593.7}
$$

There is no unbounded $|\log p|$ in (593.7). No assumption
$(1-r)|\log p|\to0$ has been used.

## 594. Compact amplitudes: the relative entropy estimate

Fix $r_0<1$ and take $0<r\le r_0$. Set

$$
\begin{gathered}
f(x)=x-\log(1+x)+x^2/(1+x),\quad F_*=\sum_j a_j f(x_j),\\
\epsilon_D=t+p(1+|\log p|)+\sqrt\tau(1+|\log\tau|),\qquad
\epsilon_N=t+\sqrt\tau.
\tag{594.1}
\end{gathered}
$$

**Proposition 594.1.** Uniformly for $0<k\le1/\sqrt2$, small $a,t$ and
$0<r\le r_0$,

$$
|\Delta-\Delta_{\rm cl}-\xi F_*|
                         \le C\xi\epsilon_D V_*.
\tag{594.2}
$$

Here and through §595 constants depend only on $r_0,u,v$.

Proof. All unscaled compact pivots have fixed positive floors. The high
reference root is $(1-\tau)B_x+O(\tau\xi x^2)$; the low root, by the
exact determinant, is $\tau F_x[1+O(\tau\xi x^2)]$. The eigenline
angle is $O(\sqrt\tau cx)$. These estimates hold through two $x$
derivatives. Indeed the large diagonal pivot is separated from the
small one, and the high-root shift is the off-diagonal square times a
smooth bounded function of the trace and gap. The determinant then
factors the low root without an inverse $\tau$ loss. Spectral
interpolation gives

$$
\begin{aligned}
(J_x)_{00}&=O_{C^2}(\tau\xi(1+|\log\tau|)),\\
(J_x)_{11}&=\log(F_x/U_x)+O_{C^2}(\tau\xi(1+|\log\tau|)),\\
(J_x)_{01}&=O_{C^2}(\sqrt\tau c(1+|\log\tau|)).
\tag{594.3}
\end{aligned}
$$

The diagonal eigenvalue changes are even in $cx$, and the off-diagonal
logarithm is odd. Multiplication of the last line by $X_{01}=csV_x$
supplies a second factor $c$. Therefore

$$
-\operatorname{Tr}X_cJ_x=-s^2V_x\log(F_x/U_x)
                +O_{C^2}(\xi\sqrt\tau(1+|\log\tau|)).
\tag{594.4}
$$

Since $F_x/U_x=1-\xi x^2/(B_xU_x)$ and $\xi\le p/2$,

$$
-s^2V_x\log(F_x/U_x)=\xi x^2/B_x+O_{C^2}(\xi(t+p)),\quad
-\xi(V_x-B_x)\log B_x=\xi x\log B_x+O_{C^2}(\xi t).
$$

Combining these with (593.6) and (592.4) yields

$$
G''(x)=\xi[f''(x)+O(\epsilon_D)],\qquad
f''(x)=\frac{x+3}{(1+x)^3}.
\tag{594.5}
$$

The second derivatives of $-B_x\log B_x+x\log B_x+x^2/B_x$
and $f$ agree. Now $f(0)=f'(0)=0$, $G(0)=0$ and
$\mathcal C G(x)=x^2\int_0^1(1-y)G''(yx)\,dy$.
Center and sum, using $\sum a_jx_j=0$, to obtain (594.2) with the
factor $\xi V_*$ intact. $\square$

## 595. Compact residuals and simultaneous $r,k\to0$

Define

$$
g(x)=\frac{1+2x}{\sqrt{1+x}}-1,\quad
L_d(x)=\sqrt{4k^2g(x)^2+d_{\rm chem}^2x^2},\quad
H_*=\sum_j a_jL_d(x_j).
\tag{595.1}
$$

**Proposition 595.1.** On the domain of Proposition 594.1,

$$
\left\|E_c(x)-E_{\rm cl}(x)
       -c\begin{pmatrix}0&-g(x)\\-g(x)&0\end{pmatrix}\right\|_1
                     \le Cc\epsilon_N|x|\qquad(|x|\le r_0).
\tag{595.2}
$$

Proof. With $m=B_xU_x-\xi x^2$ and
$T=(1-\tau)B_x+\tau U_x+2\sqrt{\tau(1-\tau)m}$, the exact root is

$$
K_c(x)=\frac1{\sqrt T}
\begin{pmatrix}
\sqrt{1-\tau}B_x+\sqrt\tau\sqrt m&\sqrt{1-\tau}cx\\
\sqrt\tau cx&\sqrt\tau U_x+\sqrt{1-\tau}\sqrt m
\end{pmatrix}.
\tag{595.3}
$$

Its denominator and $m$ have fixed positive floors here. It is smooth
in $x,c,t,h_\tau=\sqrt\tau$ through $h_\tau=0$. Subtract $c=0$ first.
Diagonal root differences are $O(c^2x^2)$ and off-diagonal differences
are $O(c|x|)$, with the corresponding derivative bounds. Multiplication
shows that the diagonal differences in $E_c-E_{\rm cl}$ are
$O(c^2|x|)\le O(ct|x|)$. After factoring $c$ from the off-diagonal,
the limit at $c=t=h_\tau=0$ is

$$
\frac{(E_c-E_{\rm cl})_{01}}c
   =1-\frac{1+2x}{\sqrt{1+x}}=-g(x)
\quad\hbox{at the limiting parameters}.
$$

The factored expression has uniformly bounded mixed derivatives on
the compact domain. It and $-g$ vanish at $x=0$ for every parameter;
their difference is consequently $O((t+h_\tau)|x|)$, since $c\le t$.
This proves (595.2). Only the rational root formula is evaluated at
$h_\tau=0$ to calculate a coefficient; physical entropy and recovery
throughout retain $\tau>0$. $\square$

The matrix with diagonal $(0,s^2t d_{\rm chem}x)$ and off-diagonal
$-cg(x)$ has trace norm
$\sqrt{s^4p d_{\rm chem}^2x^2+4c^2g(x)^2}$.
Replacing $s^2$ by one costs at most $pt|d_{\rm chem}x|$.
Thus (592.3), (594.2), norm Lipschitz continuity and (595.2) give

$$
\begin{aligned}
\Delta&=p\{k^2F_*+d_{\rm chem}^2V_*/2
            +O(\epsilon_D(k^2+d_{\rm chem}^2)V_*)\},\\
N&=t\{H_*+O(\epsilon_N\sqrt{k^2+d_{\rm chem}^2}
                                  \sum_j a_j|x_j|)\}.
\tag{595.4}
\end{aligned}
$$

On $[-r_0,r_0]$, $f(x)\asymp x^2$ and $|g(x)|\asymp|x|$.
For $f$ this follows from (594.5). For $g$, its only zero is $0$,
$g'(0)=3/2$, and its sign agrees with $x$. Also $\sum a_j|x_j|=2e$.
Hence the displayed leading terms have uniform positive floors relative
to $(k^2+d_{\rm chem}^2)V_*$ and
$\sqrt{k^2+d_{\rm chem}^2}e$. Since $\epsilon_N\le\epsilon_D$
eventually, the errors are relative even for arbitrarily fast $k,r\to0$:

$$
\Delta>0,\qquad
\frac{N^2}{\Delta}
 =\frac{H_*^2}{k^2F_*+d_{\rm chem}^2V_*/2}
       [1+O(\epsilon_D)]=O(ab).
\tag{595.5}
$$

Expanding only the common flag at zero further yields, uniformly in
$0<r\le r_0$ and positive $k$ in this domain,

$$
\frac{N^2}{\Delta}
 =a\frac{[L_d(-r)+r\sqrt{9k^2+d_{\rm chem}^2}]^2}
             {k^2f(-r)+d_{\rm chem}^2r^2/2}
                 [1+O(a+\epsilon_D)].
\tag{595.6}
$$

The common loss dropped from the denominator is
$O(a^2(k^2+d_{\rm chem}^2)r^2)$, relative $O(a)$ to the retained rare
term; the common norm is
$ar\sqrt{9k^2+d_{\rm chem}^2}[1+O(a)]$. These facts justify (595.6)
even when both denominator scales tend to zero.

At $r\to0$, $f(x)=3x^2/2+O(|x|^3)$ and
$g(x)=3x/2+O(x^2)$ sharpen the result to

$$
\begin{gathered}
\Delta=\tfrac p2(3k^2+d_{\rm chem}^2)V_*[1+O(r+\epsilon_D)],\\
N=2te\sqrt{9k^2+d_{\rm chem}^2}[1+O(r+\epsilon_N)],\\
\frac{N^2}{\Delta}
 =8ab\frac{9k^2+d_{\rm chem}^2}{3k^2+d_{\rm chem}^2}
                          [1+O(r+\epsilon_D)].
\tag{595.7}
\end{gathered}
$$

For $u=v$ this is $24ab[1+o(1)]$, uniformly as positive $k$ and $r$
vanish together. No coherence-independent error is divided by $k$.

## 596. All positive rare pivots away from the actual Schur edge

Now take $r\to1$, $a,t,k\to0$, and assume the actual rare complement
has a fixed positive floor $f_*$. Define

$$
\begin{gathered}
B=1-r,\quad A=1-tu r,\quad V=1-tv r,\quad
z=\xi r^2/B>0,\quad F=A-z\ge f_*>0,\\
d=(1-\tau)B/\tau>0,\quad
T=S_c(-r)/\tau=\begin{pmatrix}d&-\sqrt{dz}\\-\sqrt{dz}&A\end{pmatrix},\\
\mathcal D=\log A-(\log T)_{11},\quad
h^2=\frac{dz}{d+A+2\sqrt{dF}},\quad h>0,\quad
D_0=s^2t\,r|v-u|,\\
\omega_D=B(1+|\log B|)+\sqrt\tau(1+|\log\tau|).
\tag{596.1}
\end{gathered}
$$

The scalar $\mathcal D$ is distinguished from the environmental direction $D$.
There is no compactness assumption on $d$, and $z$ may tend to zero
at any positive rate. Constants in §§596–599 depend only on $f_*,u,v$.

**Theorem 596.1 (uniform relative non-Schur estimates).** On this domain,
eventually and uniformly over all positive physical $d,z$,

$$
\begin{aligned}
|\Delta-\Delta_{\rm cl}-a s^2V\mathcal D|
       &\le Ca\mathcal D\omega_D,\\
\left|N-a\{\sqrt{D_0^2+4s^4Vh^2}+D_0\}\right|
       &\le Ca h\sqrt{B+\tau}.
\tag{596.2}
\end{aligned}
$$

In particular

$$
\begin{gathered}
\Delta=\Delta_{\rm cl}+a\mathcal D[1+o(1)]
       =a(D_0^2/2+\mathcal D)[1+o(1)]>0,\\
N=a\{\sqrt{D_0^2+4h^2}+D_0\}+o(ah),\qquad
\frac{N^2}{\Delta}\le(8+o(1))a\longrightarrow0.
\tag{596.3}
\end{gathered}
$$

When $u=v$ the stronger relative formula is

$$
\frac{N^2}{\Delta}=4a s^2\frac{h^2}{\mathcal D}[1+o(1)]
                                  \le(4+o(1))a.
\tag{596.4}
$$

All little-$o$ statements hold along arbitrary allowed joint limits,
including escaping or oscillating $d$ and arbitrarily small $z$.

The necessary resolvent controls require no uniform spectral floor for
$T$. For $y\ge0$ put $R_y=(d+y)(A+y)-dz$. Since $F/A$ has a positive
floor, for some $\varepsilon>0$,

$$
\varepsilon(d+y)(A+y)\le R_y\le(d+y)(A+y).
\tag{596.5}
$$

The exact log resolvent gives the positive quantities

$$
\begin{aligned}
\mathcal D&=dz\int_0^\infty\frac{dy}{(A+y)R_y},\\
\mathcal D_{00}:=\log d-(\log T)_{00}
       &=dz\int_0^\infty\frac{dy}{(d+y)R_y},\\
\mathcal O_{01}:=-(\log T)_{01}
       &=\sqrt{dz}\int_0^\infty\frac{dy}{R_y}.
\tag{596.6}
\end{aligned}
$$

Let

$$
J_*(d,A)=d\int_0^\infty\frac{dy}{(d+y)(A+y)^2}
          =\frac{J(d/A)}A,\qquad
J(\lambda)=\frac{\lambda(\lambda-1-\log\lambda)}{(\lambda-1)^2},
\quad J(1)=\tfrac12.
$$

Then

$$
\begin{gathered}
zJ_*(d,A)\le\mathcal D\le\varepsilon^{-1}zJ_*(d,A),\quad
\frac{\mathcal D_{00}}{\mathcal D}\le\max(1,A/d),\\
\frac{\mathcal O_{01}}{\mathcal D}
       \le\frac{C[1+\log_+(d/A)]}{\sqrt{dz}}.
\tag{596.7}
\end{gathered}
$$

The second bound is pointwise in the integrands. For the third, (596.5)
reduces the comparison to

$$
L_*=\int_0^\infty\frac{dy}{(d+y)(A+y)}=\frac{\log(d/A)}{d-A},\qquad
I_*=J_*(d,A)/d.
$$

Their ratio obeys $L_*/I_*\le CA[1+\log_+(d/A)]$, by these explicit
formulas, their continuous values at $d=A$, and their endpoint limits.
This proves (596.7), including coincident pivots.

The exact root has $| (\sqrt T)_{01}|=h$ and
$\|\sqrt T e_1\|^2=A$. Scalar Jensen for the spectral measure of
$\sqrt T$ in $e_1$ therefore implies

$$
\mathcal D=\log A-2\langle e_1,\log(\sqrt T)e_1\rangle
 \ge-\log(1-h^2/A)\ge h^2/A>0.
\tag{596.8}
$$

Finally, $J(\lambda)\asymp\lambda(1+\log(1/\lambda))$ for
$0<\lambda\le1$, and $J(\lambda)\asymp1$ for $\lambda\ge1$.
Together with $B=\tau d/(1-\tau)$, this gives

$$
\begin{aligned}
\frac{B}{J(d/A)}&\le C(B+\tau),\\
\frac{B(1+|\log B|)}{J(d/A)}
 &\le C[B(1+|\log B|)+\tau(1+|\log\tau|)].
\tag{596.9}
\end{aligned}
$$

For $d/A\le1$, use
$|\log B|\le|\log\tau|+|\log(d/A)|+C$ and cancel $d$ against
$J(d/A)\ge C^{-1}d[1+\log_+(1/d)]$; for $d/A\ge1$, $J$ has a floor.
Thus no comparison between the sizes of $|\log d|$, $|\log p|$ and
$|\log\tau|$ is needed.

## 597. Rare loss with the coherence scale retained before division

At $x=-r$, the scalar $\log\tau$ cancels exactly:

$$
J_{-r}=\log T-\operatorname{diag}(\log d,\log A).
\tag{597.1}
$$

Write $\alpha=pB+\xi(V-B)$, $\gamma=s^2V$ and $\eta=csV>0$.
Equation (596.6) yields the exact identity

$$
-\operatorname{Tr}X_c(-r)J_{-r}
      =\gamma\mathcal D+\alpha\mathcal D_{00}
                                  +2\eta\mathcal O_{01}.
\tag{597.2}
$$

For $r\ge1/2$, $\alpha\le CB(p+z)$ and $z\le A-f_*$ is bounded.
Thus (596.7) and $B/d=\tau/(1-\tau)$ imply

$$
\alpha\mathcal D_{00}\le C\mathcal D(B+\tau),\qquad
\eta\mathcal O_{01}
 \le C\mathcal D\sqrt\tau(1+|\log\tau|).
\tag{597.3}
$$

For the second estimate,
$\eta/\sqrt{dz}=sV\sqrt{B/d}/r=O(\sqrt\tau)$ and
$d<(1-\tau)/\tau$, so $\log_+d\le|\log\tau|$ eventually.
These estimates already retain the positive $z$ factor through
$\mathcal D$.

The summed source-entropy term in (592.4) is $O(a\xi)$ by (593.7).
The summed upper logarithm is bounded by

$$
\left|\sum_j a_j\xi(V_{x_j}-B_{x_j})\log B_{x_j}\right|
                             \le Ca\xi(1+|\log B|).
\tag{597.4}
$$

Use $V_x-B_x=(tv-1)x$ and $x\log(1+x)=O(x^2)$ at the common flag.
Since $\xi=zB/r^2$, (596.7) and (596.9) bound both these contributions
by $Ca\mathcal D\omega_D$. This is the step that would fail if an
uncentered absolute source bound containing $\xi|\log p|$ were used.

At the common flag $|x_1|\le1/2$, retaining the $x$ factors in
(594.3) gives

$$
\begin{aligned}
|(J_x)_{00}|&\le C\tau\xi x^2(1+|\log\tau|),\\
|(J_x)_{11}|&\le C\xi x^2+C\tau\xi x^2(1+|\log\tau|),\\
|(J_x)_{01}|&\le C\sqrt\tau c|x|(1+|\log\tau|).
\tag{597.5}
\end{aligned}
$$

The eigenvalue shifts are even in $cx$ and quadratic in $x$; the
eigenline angle is odd and linear in $x$. This proves the displayed
powers directly from the root and logarithm interpolation. Multiplying
by $X_{00}=O(p)$, $X_{11}=O(1)$ and $X_{01}=O(c)$ gives

$$
b|\operatorname{Tr}X_c(x_1)J_{x_1}|
 \le Ca\xi[a+\sqrt\tau(1+|\log\tau|)].
\tag{597.6}
$$

Divide by $a\mathcal D$ only now. By (596.7)–(596.9),
$\xi/\mathcal D\le CB/J(d/A)\le C(B+\tau)$, so (597.6) is again
$O(a\mathcal D\omega_D)$. Equations (592.4) and (597.2)–(597.6)
prove the first line of (596.2). No coherence-independent term has been
divided by $\mathcal D,z$ or $\xi$.

## 598. Zero-coherence column subtraction and the rare score

Let $U_T=\sqrt T$ and $\delta=\sqrt{\tau/(1-\tau)}$. The actual columns
of $K_c(-r)$ are $f_0=\delta U_Te_0$ and $f_1=U_Te_1$. They obey

$$
\|f_0\|^2=B,\quad\|f_1\|^2=A,\quad(f_1)_0=-h,\quad(f_0)_1=-\delta h.
\tag{598.1}
$$

At $c=0$ the column outer products are $Be_0e_0^*$ and $Ae_1e_1^*$.
The exact equal-norm rank-one difference formula gives

$$
\|f_0f_0^*-Be_0e_0^*\|_1=2\sqrt B\,\delta h.
\tag{598.2}
$$

This is relative in coherence; an absolute $O(pB)$ remainder would
not suffice when $z$ is arbitrarily small. Expanding the actual source
and return, with this commuting term subtracted, gives exactly

$$
\begin{aligned}
E_c(-r)&=s^2[Ve_1e_1^*-f_1f_1^*]+R,\\
R&=\xi(V-B)e_0e_0^*+csV(e_0e_1^*+e_1e_0^*)\\
 &\quad-p(f_0f_0^*-Be_0e_0^*)-cs(f_0f_1^*+f_1f_0^*).
\tag{598.3}
\end{aligned}
$$

The exact root formula implies, for $r\ge1/2$,

$$
\frac c h=\frac1r\sqrt{\frac Bd[d+A+2\sqrt{dF}]}
                                  \le C\sqrt{B+\tau}.
\tag{598.4}
$$

Indeed $2\sqrt{dF}\le d+F$, $A,F=O(1)$ and
$B/d=\tau/(1-\tau)$. The four terms of $R$ cost respectively
$Cc^2$, $Cc$, $2p\sqrt B\delta h$ and $Cc\sqrt B$.
Equations (598.2)–(598.4) thus prove
$\|R\|_1\le Ch\sqrt{B+\tau}$. The leading rank-one difference in
(598.3) has trace $s^2(V-A)$ and determinant $-s^4Vh^2<0$, so its
norm is exactly $\sqrt{D_0^2+4s^4Vh^2}$.

At the common flag, differentiating the compact root formula and
subtracting $c=0$ gives
$\|E_c(x)-E_{\rm cl}(x)\|_1\le Cc|x|$; both residuals vanish at zero.
Since $bx_1=ar$,

$$
b\|E_c(x_1)\|_1=aD_0+O(ac)
                       =aD_0+O(ah\sqrt{B+\tau}).
\tag{598.5}
$$

Norm Lipschitz continuity now proves the second line of (596.2).
Replacing $s^4V$ by one costs at most $C(t+p)ah$, even if $D_0/h$
is unbounded, by rationalizing the two square roots. This justifies
the $o(ah)$ error in (596.3).

By (592.3), $r\to1$ and $a,t\to0$,
$\Delta_{\rm cl}=aD_0^2[1+O(a+t+p)]/2$ for $u\ne v$, with exact
zero for $u=v$. All errors in (596.2) tend to zero at the allowed
joint rates. Combining this fact with (596.8) gives the loss and
positivity assertions of (596.3). For $x,y\ge0$,

$$
(\sqrt{x^2+4y^2}+x)^2\le8(x^2/2+y^2).
\tag{598.6}
$$

To verify it, $x\sqrt{x^2+4y^2}\le x^2+2y^2$ follows by squaring.
Apply (598.6) with $x=D_0,y=h$ and use
$\mathcal D\ge h^2/A$, $A=1+o(1)$. This proves the coefficient eight.
For $D_0=0$, the exact $V$ factors cancel between the two lines of
(596.2), giving $4as^2h^2/\mathcal D[1+o(1)]$ and the coefficient four.
This completes the proof of Theorem 596.1. $\square$

The coefficient eight can also be attained entirely inside this
non-Schur regime when $u\ne v$. Take $a=t\to0$,
$B=(ta)^{12}\exp(-1/t^4)$, $r=1-B$, $z=0.3$, and
$k^2=zB/(pr^2)$. The actual $F=1-tu r-0.3$ stays above a fixed
positive floor, $d\sim\exp(-1/t^4)$, and the estimates in §599 give
$\mathcal D=o(p)$ and $h^2=o(p)$. Thus
$\Delta\sim aD_0^2/2$, $N\sim2aD_0$, and $N^2/\Delta\sim8a$.
All points are faithful with $0<k<1$ eventually. This is attainment
of the vanishing-score coefficient, not a finite-point score of eight.

## 599. Escaping non-Schur pivots with arbitrarily small positive $z$

The estimates also identify both escaping-pivot endpoints, uniformly
for $0<z\le A-f_*$.

If $d\to0$, then

$$
\begin{gathered}
\mathcal D=\frac{dz}{A^2}[\log(A/d)+O(1)],\qquad
h^2=\frac{dz}{A}[1+O(\sqrt d)],\\
\frac{4h^2}{\mathcal D}
 =\frac{4A}{\log(A/d)}
       [1+O(\sqrt d+1/\log(A/d))].
\tag{599.1}
\end{gathered}
$$

For the first line compare (596.6) with $zJ_*(d,A)$. The difference is

$$
(dz)^2\int_0^\infty
\frac{dy}{(d+y)^2(A+y)^3[1-dz/((d+y)(A+y))]}=O(dz^2),
$$

using (596.5) and $\int_0^\infty(d+y)^{-2}\,dy=1/d$.
The explicit formula for $J_*$ is
$(d/A^2)[\log(A/d)-1+O(d|\log d|)]$. This proves the entropy
expansion with its $dz$ factor before division; the root formula gives
the other assertions. Since $A\to1$, for $u=v$,

$$
\frac{N^2}{\Delta}\sim\frac{4a}{\log(1/d)}.
\tag{599.2}
$$

If $d\to\infty$, then

$$
\mathcal D=\log\frac{A}{A-z}
                   +O\!\left(\frac{z(1+\log d)}d\right),\qquad
h^2=z[1+O(d^{-1/2})].
\tag{599.3}
$$

For an explicit relative justification, if $H,l$ are the high and low
roots of $T$, then for large $d$, $H=d+O(z)$,
$l=F[1+O(z/d)]$, and the high spectral projection has $11$ entry
$O(z/d)$. These follow from
$(H-d)(H-A)=dz$, $Hl=dF$, and $H-l\ge d-A\ge d/2$.
Substitute them into $(\log T)_{11}$, using the fixed floor for $F$,
to obtain the error in (599.3). It vanishes with $z$ before division.
Since $\log(A/(A-z))\ge z/A$, this is a relative estimate even for
arbitrarily fast $z\to0$. Consequently, when $u=v$,

$$
\frac{N^2}{a\Delta}
 =\frac{4z}{\log(A/(A-z))}[1+o(1)].
\tag{599.4}
$$

Its limit is $4z_0/[-\log(1-z_0)]$ for $z\to z_0\in(0,1)$, and
is four for $z\to0$.

For any fixed positive $d$, as $z\to0$, resolvent comparison and the
root formula give

$$
\mathcal D=zJ_*(d,A)[1+O(z)],\qquad
h^2=\frac{dz}{(\sqrt d+\sqrt A)^2}[1+O(z)].
\tag{599.5}
$$

Together with $A\to1$ and $d=(1-\tau)\ell$, this recovers the
coefficient $R(\ell)$ of §§578–581 on compact positive pivots; (599.1)
and (599.3) provide the two noncompact endpoints. The unequal-direction
chemical contribution is retained throughout in Theorem 596.1.

## 600. Exact seam with Theorem 583.1 and subsequence exhaustion

First consider a path with $a,t,k\to0$ as in Theorem 591.1. To prove
eventual positive loss and convergence of the score, suppose there is
a bad sequence, meaning infinitely many nonpositive losses or a fixed
positive lower bound for the score on positive-loss points. Extract
a subsequence on which $r$ converges in $[0,1]$.

If its limit is below one, some fixed $r_0<1$ contains the tail.
Propositions 594.1 and 595.1 apply because $k\le1/\sqrt2$ eventually;
(595.5) gives eventual positivity and score $O(ab)\to0$. This includes
$r\to0$, $u=v$ and arbitrarily small positive $k$.

Otherwise $r\to1$. The actual rare complement $F=A-z$ is positive
and bounded, since $A=1+O(t)$ and $z>0$. Extract a further subsequence
on which $F$ converges in $[0,1]$. If its limit is positive, it has a
fixed positive floor, and Theorem 596.1 applies without extracting any
limit for $d$ or $z$.

If the limit is zero, every hypothesis of the pinned Theorem 583.1
is satisfied: it is the same faithful family, $a,t,k\to0$, $r\to1$,
the same strictly positive $\tau=(tar)^{12}$ and the same exact
$F=1-tu r-z\to0^+$. In particular that theorem has no lower or upper
bound on the pivot ratio. Write

$$
L=\log(1/F),\quad j=\log_+(1/d),\quad
w=\operatorname{Tr}(X_c(-r)\Pi_L),
$$

where $\Pi_L$ is the exact low spectral projection of $T$. Its proved
loss formula is

$$
\Delta=\Delta_{\rm cl}
       +a\{wL+(w-pB)j+O(w)\}
       =\Delta_{\rm cl}+aw(L+j)[1+o(1)],
\tag{600.1}
$$

with its exact multiplier $w$ on the unrestricted logarithm, and its
proved score bound is $(8+o(1))a$. The hypotheses imply
$z\to1$, as required there. No replacement of $F$ by $1-z$ or of
$wL$ by a surrogate plus an additive small error is made.

Each case contradicts the bad sequence. This proves the first assertion
of Theorem 591.1, including eventual positivity, which follows by
applying the same contradiction to any hypothetical sequence of
nonpositive losses. No estimate with constants uniform in a shrinking
floor $f_*$ was needed: a positive limiting $F$ selects a fixed floor,
and a zero limiting $F$ selects exactly Theorem 583.1.

For the full $0<k<1$ assertion, take any bad sequence with $a,t\to0$
and extract $k\to\kappa\in[0,1]$. If $\kappa=0$, use the result just
proved. If $\kappa>0$, choose $k_*\in(0,\kappa)$ and apply the pinned
Theorem 565.1, which includes $k\to1$ with $1-k^2>0$ at every point.
Both cases contradict badness. Equivalently, for every $\epsilon>0$
there is $\delta>0$ depending only on $\epsilon,u,v$ such that all
faithful tuples in (591.1) with $0<a,t<\delta$ and $0<k,r<1$ have
$\Delta>0$ and $N^2/\Delta<\epsilon$. This completes the theorem.
$\square$

The conclusion concerns this specified two-flag physical family and
its ordinary decoder. It does not concern noncommuting environmental
directions, $Z\ne0$, additional flags, other reference schedules,
finite-point optimal constants, unrestricted $C(2)$ or an above-six
example. The Schur edge and the endpoint $k\to1$ are inherited from
the cited published theorems, with their original attribution intact.

## 601. Independent audit, exact sources and acceptance scope

The source of the new relative compact estimates, centered source
entropy argument, non-Schur resolvent comparisons, zero-coherence
column subtraction and exhaustion strategy is
`crossdomain-dec06-round8/petz/proof.txt`, relative to the research
workspace `crossdomain-open-anchor-01a1da1d`, SHA-256
`d9e9d30303aa5190bf3e8835ce7a18e11003434df4b86c64966630791be375f8`.
Its diagnostic `check.py` has SHA-256
`a6247a9c1adef76fea4d9c539262f0a77f7a3ea4cbce64b79075a9f91a1e443e`.
This append independently checked its identities, relative error
arguments and exact seam with §§583–590, and supplies the connected
proof in the continuation's notation. The explicit non-Schur
attainment path in §598 is an additional consequence of these estimates.
No mathematical repair or weakening of the source conclusion was needed.

The physical family and chemical directions are inherited from V
§§372–377. The exact two-flag formulas, positive reference, commuting
subtraction and earlier endpoints are inherited from VII §§558–590.
Theorem 583.1 and Theorem 565.1 are used on their stated domains;
their proofs are not claimed as new. All Theory references here were
read as exact blobs at the pin in §591, independently of the current
shared-checkout tip.

At the stated main pin, the independent repository comparison read
`PetzPhysicalQubitRoot.lean`, `PetzPhysicalMarginalMismatch.lean`,
`PetzPhysicalWeightedCoordinates.lean`, `PetzQubitBoundaryEstimates.lean`
and `PetzTwoFlagContraction.lean` in `D5/S3/Quantum/Recovery`.
These supply related exact-root, variation, marginal, spectral and
contraction machinery; the inspected declarations do not state the
uniform relative theorem or the exhaustion proved here. This is a
scoped comparison, without an exhaustive library or external priority claim.

An unmodified native rerun of the source `check.py` passed all 31 cases
at 360 decimal digits, with largest checked absolute identity error
`7.87997676852e-359`. A separate direct spectral implementation,
`crossdomain-dec06-round8/petz-review/independent_check.py`, passed 36
further physical cases at 600–1900 decimal digits. It used eigensystem
functional calculus independently of the source's rational root
implementation. It checked retained and environmental marginals,
normalization, source and reference determinants, $K_c^*K_c=M_c$,
$\operatorname{Tr}Y=1$, the actual entropy difference, exact equal and
unequal commuting subtraction, scaled relative remainder expressions,
resolvent comparisons, Jensen's bound and the exact-weight Schur seam.
The largest checked identity discrepancy, including relative determinant
and coherence-subtraction discrepancies, was below $3.04\times10^{-550}$.
The cases include $r=10^{-80}$, $k=10^{-140}$, $z=10^{-600}$, pivots
near $10^{-1000}$ and $10^{30}$, paths with increasing $B|\log p|$,
and exact Schur complements $\exp(-600)$.

Both final diagnostic commands exited with code zero. An earlier run
of the independent checker used only 600 digits for a compact point
whose positive reference pivot was below $10^{-1000}$; the generic
determinant routine treated that unresolved pivot as zero. The native
log preserves that failed diagnostic attempt. Raising that case's
precision to 1800 digits resolved the numerical boundary without
changing the physical formulas, proof or source diagnostic.

These finite checks support algebra and sampled behavior; arbitrary
rates follow from §§593–600, not from sampling. This is an ordinary
analytic proof, without a Lean, kernel or official-acceptance claim.
The preparation made no repository mutation, build, worktree, external
post or new dispatch. The publication candidate is a local file at the
actual Continuation VII relative path, with the entire pinned blob
retained as an exact byte prefix; its detached append, native terminal
and structured evidence accompany it. Publication has not occurred.

## 追加锚（本行以下为增补区）

## 602. Appendix · Exact common reverse radius of noncommuting ternary rare marks

This appendix continues the same physical Petz volume after §601,
with the underlying source and audit pinned at Theory revision
4a3f1f5480b61f40770372ee1027321aa82c5a7e. The main-library
reference revision is 0da862f062a83cd7423caea6c1e6420b45310b97.
Sections were renumbered after the independent moving-coherence
append merged in Theory #550. All errors in §§602–611 are HALF trace distance
$$
 d(A,B)=\tfrac12\|A-B\|_1.
 \tag{602.1}
$$
The unhalved normalization of the older recovered-reference theorem
must be converted before numerical comparison.

Fix $B=\mathbb C^2$, $E=\mathbb C^3$, the physical partial trace
$T=\operatorname{Tr}_E$, and the faithful, parameter-independent reference
$$
 \tau=I_3/3,\qquad \sigma_B=\operatorname{diag}(2/3,1/3),
 \qquad \sigma=\sigma_B\otimes\tau.
 \tag{602.2}
$$
The order $B\otimes E$ used here is related to an $E\otimes B$
convention by the fixed tensor-swap unitary. In the first two
environmental basis directions put
$$
 \omega=e^{2\pi i/3},\quad
 \psi_j=(|0\rangle+\omega^j|1\rangle)/\sqrt2,\quad
 P_j=|\psi_j\rangle\langle\psi_j|,\quad j=0,1,2,
$$
and for every $0<q<1$ define the actual joint states
$$
 \rho_j(q)=(1-q)|0\rangle\langle0|_B\otimes\tau
                   +q|1\rangle\langle1|_B\otimes P_j.
 \tag{602.3}
$$
These joint states are mixed, distinct and noncommuting:
$|\langle\psi_j,\psi_\ell\rangle|=1/2$ for $j\ne\ell$, and
$$
 [\rho_j,\rho_\ell]=q^2|1\rangle\langle1|_B
                          \otimes[P_j,P_\ell]\ne0.
 \tag{602.4}
$$
They have EXACTLY the same retained state. Substitution into the
ordinary Petz formula, with $T\sigma=\sigma_B$, gives
$$
 T\rho_j=P_q=\operatorname{diag}(1-q,q),\quad
 \mathcal R_{\sigma,T}(A)=A\otimes\tau,\quad
 \mathcal R_{\sigma,T}T\rho_j=P_q\otimes\tau.
 \tag{602.5}
$$
Block additivity of Umegaki relative entropy, with natural logarithms,
also gives the actual entropy loss
$$
 \Delta_j=D(\rho_j\Vert\sigma)-D(P_q\Vert\sigma_B)
          =qD(P_j\Vert\tau)=q\log3.
 \tag{602.6}
$$
The reference is faithful, so these quantities are finite even though
the marked block of (602.3) is singular. Faithful physical labels are
treated separately in §610.

Throughout, $N\ge1$ is an integer and ONE unknown label $j$ is held
fixed across all $N$ copies. A reverse is an arbitrary single CPTP
channel on the full observed $N$-copy space, independent of $j$;
its definition may depend on the known $N,q$. It need not be a
product channel, measure its input, or preserve any output marginal.
The reverse deficiencies from either the retained experiment or the
ordinary recovered experiment to the joint experiment are identical:
$$
 \delta_N(q)=
 \inf_{\mathcal D\ {\rm CPTP}}\max_j
       d(\rho_j(q)^{\otimes N},\mathcal D(P_q^{\otimes N}))
 =\min_{W\ {\rm density}}\max_j d(\rho_j(q)^{\otimes N},W).
 \tag{602.7}
$$
For the recovered experiment replace the input in the infimum by
$(P_q\otimes\tau)^{\otimes N}$. To prove (602.7), every common
channel on a constant experiment has one common output $W$, while
every density $W$ is attained by the CPTP preparation
$X\mapsto\operatorname{Tr}(X)W$. Finite-dimensional compactness gives
the minimum. The forward deficiencies are zero, using $T^{\otimes N}$
or $(\mathcal R_{\sigma,T}T)^{\otimes N}$, respectively.

This uses the same physical carrier, reference, unmarked conditional,
and retained rare-bit law as the older asymmetric rare-support note.
Only its environmental marked conditionals have been replaced by
the three nonorthogonal trine projectors. In particular, this
appendix does not identify these labels with a source and two
different ordinary Petz recoveries. Their ordinary Petz returns here
are all identical.

## 603. Exact quantum count-and-span equivalence

Define
$$
 w_k=\binom Nkq^k(1-q)^{N-k},\qquad
 a_{kr}=2^{-k}\!\!\sum_{\substack{0\le m\le k\\m\equiv r\ (3)}}\binom km .
 \tag{603.1}
$$
For $k\ge1$, let $e_{kr}$ be the normalized sum of all binary
words of length $k$ with number of ones congruent to $r$ modulo
three, omitting empty classes. These vectors are orthonormal and
$$
 \psi_j^{\otimes k}
   =\sum_r\sqrt{a_{kr}}\,\omega^{jr}e_{kr}
   =:\phi_{j,k}.
 \tag{603.2}
$$
For $k=0$ take a common unit vector $\phi_{j,0}=e_0$. On the
direct sum of these spans set
$$
 R_j=\bigoplus_{k=0}^N w_k
              |\phi_{j,k}\rangle\langle\phi_{j,k}|.
 \tag{603.3}
$$
There are common CPTP channels $C_N,I_N$ such that
$$
 C_N(\rho_j^{\otimes N})=R_j,\qquad
 I_N(R_j)=\rho_j^{\otimes N}\quad(j=0,1,2).
 \tag{603.4}
$$
Indeed, $C_N$ reads the already classical $B$-word, records its
count $k$, discards its unmarked environmental factors, orders the
marked factors, and compresses to the span in (603.2). For a literal
channel on arbitrary inputs, the span compression is
$$
 X\longmapsto V_k^*X V_k+
       \operatorname{Tr}((I-V_kV_k^*)X)\,\zeta_k ,
 \tag{603.5}
$$
where $V_k$ is the span isometry and $\zeta_k$ is any fixed
density in the compressed space. This is CPTP. The reverse reads
$k$, samples a uniform $k$-subset of the $N$ positions, inserts
the quantum block through $V_k$, and prepares $\tau$ on every
unmarked environmental factor. The conditional subset law is uniform
and label independent, proving (603.4). Both channels pinch the count
register on arbitrary inputs. On block-diagonal reduced inputs,
$C_NI_N$ is the identity.

Contractivity in both directions proves
$$
 \delta_N=\min_\Gamma\max_j d(R_j,\Gamma),
 \tag{603.6}
$$
and preserves optimal risks for all decision problems with common
procedures. The reduced mark has not been measured in the $e_{kr}$
basis: doing so would erase the phases and would make all labels
identical. Thus this is a quantum equivalence, not a classicalization
of the source experiment.

The dimensions are $d_0=1,d_1=2,d_k=3$ for $k\ge2$. For $k\ge2$,
$$
 \frac14\le a_{kr}\le\frac12,\qquad S_k:=\sum_r\sqrt{a_{kr}}\le\sqrt3.
 \tag{603.7}
$$
At $k=2$ the weights are $(1/4,1/2,1/4)$; averaging consecutive
residue weights gives
$a_{k+1,r}=(a_{kr}+a_{k,r-1})/2$, proving the bounds inductively.
Also $S_0=1,S_1=\sqrt2$.

Count mass is FREE in (603.6). A block-diagonal density
$\Gamma=\bigoplus_k\operatorname{diag}(y_{kr})$ has only the
constraint $\sum_{k,r}y_{kr}=1$; it is not required that
$\sum_r y_{kr}=w_k$. Such a constraint would change the problem.

## 604. Exact collective identification risk and every binary restriction

In each block let
$$
 v_{j,k}=\sum_r\omega^{jr}e_{kr},\qquad
 M_{j,k}=\tfrac13|v_{j,k}\rangle\langle v_{j,k}|.
 \tag{604.1}
$$
Character orthogonality gives $\sum_jM_{j,k}=I$, also when
$k=0,1$. Its uniform-prior success is $S_k^2/3$. This is optimal,
as follows directly from the positive diagonal majorant
$$
 D_k=\tfrac{S_k}{3}\operatorname{diag}_r\sqrt{a_{kr}}
       \succeq\tfrac13|\phi_{j,k}\rangle\langle\phi_{j,k}|,
 \qquad \operatorname{Tr}D_k=S_k^2/3.
 \tag{604.2}
$$
For a positive diagonal $D$, $D\succeq uu^*$ if and only if
$u^*D^{-1}u\le1$, by conjugating with $D^{-1/2}$. That test equals
one in (604.2). Any POVM's average success is consequently at most
$\operatorname{Tr}D_k$, attained by (604.1).

The physical collective POVM is the pullback of (604.1) through $C_N$.
The exact uniform-prior errors and their gap are
$$
 e_{\rm joint}=1-\tfrac13\sum_kw_kS_k^2,\qquad
 e_{\rm retained}=e_{\rm recovered}=\tfrac23,\qquad
 G_N=\tfrac13\sum_kw_k(S_k^2-1).
 \tag{604.3}
$$
Every constant experiment has success $1/3$ for this prior and any
three-outcome POVM. Applying the physical optimal POVM to any common
reverse output, and using the variational formula
$d(A,B)=\max_{0\le F\le I}\operatorname{Tr}F(A-B)$, proves
$\delta_N\ge G_N$.

For distinct $j,\ell$,
$$
 d(R_j,R_\ell)=\sum_{k\ge1}w_k\sqrt{1-4^{-k}},
 \qquad
 \beta_N:=\delta_N|_{\{j,\ell\}}
       =\tfrac12\sum_{k\ge1}w_k\sqrt{1-4^{-k}}.
 \tag{604.4}
$$
The first formula is the pure-state trace-distance identity in each
block. The second follows from the triangle-inequality lower bound
for a two-point radius and its attaining midpoint. Thus all three
binary restrictions have this same exact value. Below we prove
$$
 \delta_N\ge(1-w_0)/2>\beta_N
 \quad(N\ge1,\ 0<q<1).
 \tag{604.5}
$$
The strict inequality follows because some $w_k$, $k\ge1$, is
positive and every factor $\sqrt{1-4^{-k}}$ is strictly below one.

## 605. Capped-vector formula and effects against an arbitrary quantum output

For $1/3\le c\le1/2$ put $f_0(c)=c,f_1(c)=2c$, and for $k\ge2$
put
$$
 f_k(c)=\max_{\substack{0\le z_r\le\sqrt c\\\sum_rz_r^2\le1}}
                    \left(\sum_r\sqrt{a_{kr}}z_r\right)^2.
 \tag{605.1}
$$
If $c\ge\max_ra_{kr}$, then $z_r=\sqrt{a_{kr}}$ and $f_k=1$.
For $1/3<c<\max_ra_{kr}$, there is a unique positive $\kappa_k$
with
$$
 \sum_r\min(c,a_{kr}/\kappa_k^2)=1,\quad
 z_r=\min(\sqrt c,\sqrt{a_{kr}}/\kappa_k),\quad
 L_k=\sum_r\sqrt{a_{kr}}z_r,\quad f_k=L_k^2.
 \tag{605.2}
$$
Existence and uniqueness follow from monotonicity of the left side
in $\kappa_k$, which is strictly decreasing at its level one since
$3c>1$. The multiplier equations for maximizing the positive linear
form $\sum_r\sqrt{a_{kr}}z_r$ on the capped ball give (605.2).
Equivalently, for a proposed capped set $C$, $m=|C|$,
$A=\sum_{r\notin C}a_{kr}$, the exact active-set expression is
$$
 L_k=\sqrt c\sum_{r\in C}\sqrt{a_{kr}}
                 +\sqrt{A(1-mc)},\qquad
 \kappa_k=\sqrt{A/(1-mc)}.
 \tag{605.3}
$$
The cap inequalities select the feasible set(s); descriptions
coincide at ties. At $c=1/3$, all $z_r=1/\sqrt3$ and
$f_k=S_k^2/3$. In an uncapped block use $\kappa_k=L_k=1$.

These functions are continuous and concave. One direct proof is the
equivalent expression
$$
 f_k(c)=\max\{\langle\phi_{0,k},F\phi_{0,k}\rangle:
     F\succeq0,\ \operatorname{Tr}F\le1,\ F_{rr}\le c\}.
 \tag{605.4}
$$
Positivity bounds $|F_{rs}|\le\sqrt{F_{rr}F_{ss}}$, and a rank-one
$F=zz^*$ attains the resulting bound, proving equivalence. Mixing
feasible matrices proves concavity. On the interior the derivative is
$$
 f'_k(c)=L_k\sum_r
       \left(\frac{\sqrt{a_{kr}}}{\sqrt c}-\kappa_k\right)_+
 \tag{605.5}
$$
in a capped block and zero in an uncapped one. This follows by
differentiating (605.3), and it agrees at every cap change. The
one-sided endpoint derivatives are
$$
 f'_k(1/3+)=S_k(S_k-3\sqrt{a_{k,\min}}),\qquad
 f'_k(1/2-)=0 \quad(k\ge2).
 \tag{605.6}
$$
For example, just to the right of $1/3$, the uncapped coordinates
are precisely the minimum-weight ones, including all ties; putting
$\kappa_k=\sqrt{3a_{k,\min}}$ in (605.5) gives the first formula.
The bound $\max a_{kr}\le1/2$ gives the second, including a tie
at $1/2$.

**Theorem 605.1 (exact unrestricted radius).** For the physical family
(602.3), at every $N\ge1$ and $0<q<1$,
$$
 \boxed{\quad
 \delta_N(q)=\max_{1/3\le c\le1/2}H_N(c),\qquad
 H_N(c)=\sum_{k=0}^Nw_kf_k(c)-c.
 \quad}
 \tag{605.7}
$$
The common physical CPTP reverses attaining it are given in §606.

Here is the lower bound, with no structural restriction on a
competitor $\Gamma$. For $k\ge2$, use a maximizing $z$ from
(605.1); for $k=1$ use its two coordinates $z_r=\sqrt c$, and
for $k=0$ use the scalar $z=\sqrt c$. Set
$$
 z_{j,k}=\sum_rz_r\omega^{jr}e_{kr},\qquad
 F_j=\bigoplus_k|z_{j,k}\rangle\langle z_{j,k}|.
 \tag{605.8}
$$
Since $\sum z_r^2\le1$ in each block, these are effects.
Character averaging gives
$$
 \overline F:=\tfrac13\sum_jF_j
     =\bigoplus_{k,r}z_{kr}^2\le cI,\qquad
 \operatorname{Tr}F_jR_j=\sum_kw_kf_k(c).
 \tag{605.9}
$$
For EVERY density $\Gamma$, including one with inter-block
coherences,
$$
 \max_jd(R_j,\Gamma)
 \ge\tfrac13\sum_j\operatorname{Tr}F_j(R_j-\Gamma)
 \ge\sum_kw_kf_k(c)-c=H_N(c).
 \tag{605.10}
$$
On the original physical output space take $C_N^*(F_j)$. The
adjoint of a CPTP channel is positive and unital, so these are literal
collective effects obeying the same bound for every physical output
density. In particular the proof covers arbitrary common quantum
reverse channels, not just diagonal preparations.

At $c=1/3$ these effects are exactly the POVM (604.1), and
$H_N(1/3)=G_N$. At $c=1/2$, $f_k=1$ for every $k\ge1$, so
$$
 H_N(1/2)=(1-w_0)/2,
 \tag{605.11}
$$
proving (604.5). The effects at $c>1/3$ generally do not sum to the
identity and are not being presented as one classical POVM.

## 606. Attaining centers, count redistribution and all regime boundaries

Write
$$
 M_N=w_0+2w_1+
   \sum_{k\ge2}w_kS_k(S_k-3\sqrt{a_{k,\min}}).
 \tag{606.1}
$$
Concavity and (605.6) give
$$
 H'_N(1/3+)=M_N-1,\qquad
 H'_N(1/2-)=w_0+2w_1-1.
 \tag{606.2}
$$
We construct a diagonal reduced density
$\Gamma=\bigoplus_k\operatorname{diag}_r y_{kr}$. In each case the
literal physical reverse is
$$
 \mathcal D_N(X)=\operatorname{Tr}(X)\,I_N(\Gamma).
 \tag{606.3}
$$
It is one CPTP map on all inputs and works equally for the retained
and ordinary recovered constant experiments.

We repeatedly use two elementary facts. First, a rank-one positive
matrix minus a positive matrix has at most one strictly positive
eigenvalue. Second, for a TOTAL traceless Hermitian matrix,
half its trace norm is the sum of its positive eigenvalues.
The differences in individual count blocks need not be traceless.
Using their positive eigenvalues and normalizing the total center
is essential when the count masses move.

**High range: $M_N\le1$.** Here $c=1/3$ is maximizing and
$\delta_N=G_N$. This case has $N\ge2$. Set
$$
 B_N=\sum_{k\ge2}w_kS_k\sqrt{a_{k,\min}},\qquad
 \theta=G_N/B_N,
$$
$$
 y_0=w_0,\quad y_{1r}=w_1,\quad
 y_{kr}=w_kS_k
      (\sqrt{a_{kr}}-\theta\sqrt{a_{k,\min}})\quad(k\ge2).
 \tag{606.4}
$$
The identity $M_N=\sum_kw_kS_k^2-3B_N$ shows $0<\theta\le1$.
Thus all entries are nonnegative and
$$
 \sum_{k,r}y_{kr}=\sum_kw_kS_k^2-3\theta B_N=1.
$$
For $k\ge2$ let $t_k=w_k\theta S_k\sqrt{a_{k,\min}}>0$.
Then $y_{kr}+t_k=w_kS_k\sqrt{a_{kr}}$, whence
$$
 \sum_r\frac{w_ka_{kr}}{y_{kr}+t_k}=1.
 \tag{606.5}
$$
The diagonal rank-one criterion proves that
$w_k|\phi_{j,k}\rangle\langle\phi_{j,k}|-\operatorname{diag}y_k$
has largest eigenvalue exactly $t_k$: the majorant is positive
and singular. There is at most one positive eigenvalue, so its
positive trace is $t_k$. The count-zero difference is zero. The
count-one difference has eigenvalues $0,-w_1$. The total difference
has trace zero, so its half norm is
$\sum_{k\ge2}t_k=\theta B_N=G_N$, proving exact attainment.

A convenient sufficient, but not necessary, condition is
$$
 w_0+3w_1\le1.
 \tag{606.6}
$$
Indeed $0\le S_k(S_k-3\sqrt{a_{k,\min}})
\le3-3\sqrt3/2<1/2$, by (603.7); the upper bound follows by
maximizing the increasing function $S(S-3/2)$ for
$3/2\le S\le\sqrt3$. Consequently
$$
 M_N\le w_0+2w_1+\tfrac12(1-w_0-w_1)
       =\tfrac12(1+w_0+3w_1)\le1.
$$

**Low range: $w_0+2w_1\ge1$.** Here $c=1/2$ is maximizing and
$$
 \delta_N=(1-w_0)/2.
 \tag{606.7}
$$
Put $r=1-w_0$, prepare $y_0=w_0$, the two count-one entries
$y_{1r}=r/2$, and all later entries zero. The total trace is one.
The count-one difference has positive trace $w_1-r/2\ge0$.
Later blocks have positive traces $w_k$. Summing gives
$w_1-r/2+(r-w_1)=r/2$, which matches (605.11). This includes
$N=1$, for which the value is $q/2$.

**Intermediate range: $w_0+2w_1<1<M_N$.** By continuity of the
derivative, there is a maximizing $c\in(1/3,1/2)$ with
$$
 w_0+2w_1+\sum_{k\ge2}w_kf'_k(c)=1.
 \tag{606.8}
$$
Uniqueness of $c$ is not needed. Use (605.2), and in an uncapped
block use $z=\sqrt a,\kappa=L=1$. Set
$$
 y_0=w_0,\quad y_{1r}=w_1,\quad
 y_{kr}=w_kL_k
       \left(\frac{\sqrt{a_{kr}}}{\sqrt c}-\kappa_k\right)_+
       \quad(k\ge2).
 \tag{606.9}
$$
Equation (606.8) and (605.5) show that these nonnegative entries
sum to one. Put $t_k=w_kL_k\kappa_k>0$. For every coordinate,
$$
 y_{kr}+t_k=w_kL_k\frac{\sqrt{a_{kr}}}{z_{kr}},\qquad
 \sum_r\frac{w_ka_{kr}}{y_{kr}+t_k}=1.
 \tag{606.10}
$$
Thus $t_k$ is the sole positive eigenvalue in that block. Its unit
eigenvector is $z_{j,k}$; its norm is one because the ball
constraint is active, also in an uncapped block. For $y_{kr}>0$
the cap is active, $z_{kr}^2=c$. Taking its Rayleigh quotient gives
$$
 t_k=w_kf_k(c)-c\sum_ry_{kr}.
 \tag{606.11}
$$
In count-zero and count-one the same right side is zero and there
is no positive eigenvalue. Summing (606.11) and using total trace
one gives half trace distance $\sum_{k\ge2}t_k=H_N(c)$, matching
(605.10).

These cases exhaust all parameters. When $M_N=1$, use the high
center, including $\theta=1$. When $w_0+2w_1=1$, use the low
center. If a cap changes, $z,L,f'$ and (606.9) agree at the tie.
The cases cannot conflict at $N\ge2$, because the $k=2$
contribution makes $M_N>w_0+2w_1$. For $N=1$ the low inequality
is strict. The converse plus these constructions proves (605.7)
without an assumption of numerical optimization or SDP duality.

It also proves the exact equality criterion
$$
 \delta_N=G_N\quad\Longleftrightarrow\quad M_N\le1.
 \tag{606.12}
$$
If $M_N>1$, the positive right derivative at $1/3$ makes the
maximum strictly larger than $G_N$.

## 607. Quantum-action witness and exact finite examples

At a maximizing $c$, let $F_j$ be (605.8) and $\Gamma$ an
attaining center from §606. Every positive coordinate of $\Gamma$
has $z_{kr}^2=c$. This is immediate at $c=1/3$, follows from the
support of the low center at $c=1/2$, and follows from (606.9) in
the intermediate case. Hence
$$
 \operatorname{Tr}\overline F\Gamma=c,\qquad
 \operatorname{Tr}F_jR_j=c+\delta_N.
 \tag{607.1}
$$
Consider the precise quantum-action decision game: the label is
uniform, an action is a density $A$ on the reduced output space,
and the referee accepts it with probability $\operatorname{Tr}F_jA$.
Procedures are arbitrary common CPTP maps from the observed experiment
to this action space. The constant experiment's optimal acceptance is
exactly $c$, by $\overline F\le cI$ and (607.1). Identity on $R_j$
attains $c+\delta_N$.

To prove optimality even among all full-experiment procedures
$\Lambda$, compare $\Lambda(R_j)$ with the common action
$\Lambda(\Gamma)$. Contractivity and the effect variational formula
give
$$
 \tfrac13\sum_j\operatorname{Tr}F_j\Lambda(R_j)
 \le \operatorname{Tr}\overline F\Lambda(\Gamma)
           +\tfrac13\sum_jd(R_j,\Gamma)
 \le c+\delta_N.
 \tag{607.2}
$$
Composing with $C_N,I_N$ makes these procedures physical on
$(B\otimes E)^{\otimes N}$. Thus the optimal quantum-action risk
gap equals $\delta_N$ for EVERY $N,q$. The effects need not form
a single POVM; the game specifies a quantum output and a
label-dependent referee effect. In contrast, the ordinary classical
identification gap is $G_N$, and equals $\delta_N$ precisely in
(606.12). These are distinct decision assertions.

For an exact physical example take $N=2,q=17/20$. Then
$$
 (w_0,w_1,w_2)=(9,102,289)/400,\quad
 w_0+3w_1=315/400<1,
$$
$$
 \delta_2=G_2=\frac{493+578\sqrt2}{2400},\qquad
 \beta_2=\frac{204\sqrt3+289\sqrt{15}}{3200}.
 \tag{607.3}
$$
An attaining reduced center has entries
$$
 y_0=\frac9{400},\quad
 y_1=(102/400,102/400),\quad
 y_2=\left(\frac{748-289\sqrt2}{4800},
           \frac{374+289\sqrt2}{2400},
           \frac{748-289\sqrt2}{4800}\right).
 \tag{607.4}
$$
The physical density $I_2(\Gamma)$ on the 36-dimensional joint
carrier has $B$-word masses
$$
 (9,102,102,187)/400,
 \quad\hbox{whereas the targets have }(9,51,51,289)/400.
 \tag{607.5}
$$
This is an explicit illustration of valid unrestricted count-mass
redistribution, not a claim of retained-marginal preservation.
Independent 80-digit arithmetic reproduces
$\delta_2=0.5460064329381870575864067010805\ldots$ and
$\beta_2=0.4601970474368732649051271106888\ldots$.

The full $N=2$ phase diagram can be written without a root:
$$
 q_{\rm low}=2/3,\qquad q_{\rm high}=\frac8{12-\sqrt2}.
 \tag{607.6}
$$
For $q\le q_{\rm low}$ use (606.7), and for $q\ge q_{\rm high}$
use $G_2$. Between them set $A=q(3q-2)>0$, $b=A/q^2$. Since
$a_2=(1/4,1/2,1/4)$,
$$
 f_2(c)=\frac12+\sqrt{c(1-c)},\quad
 c_*=\frac12\left(1-\frac b{\sqrt{1+b^2}}\right),\quad
 \delta_2=\frac{q^2-A+\sqrt{q^4+A^2}}2.
 \tag{607.7}
$$
These follow by differentiating the explicit concave objective.
At $q=7/10$,
$$
 c_*=\frac12-\frac{\sqrt2}{20},\qquad
 \delta_2=\frac{42+35\sqrt2}{200}
          =0.45748737341529163354\ldots>G_2.
 \tag{607.8}
$$
The exact two-copy thresholds and both endpoint formulas agree at
their ties. This provides a separate algebraic check of the
intermediate range.

## 608. The stronger output-marginal constraint has a different exact value

Define
$$
 \delta_N^{\rm fix}
    =\min_{\substack{W\ {\rm density}\\
                 T^{\otimes N}W=P_q^{\otimes N}}}
                          \max_jd(\rho_j^{\otimes N},W).
 \tag{608.1}
$$
This condition is additional to the fixed physical forward channel
and the equality of the target marginals. It was not imposed in
(602.7). Its exact value is
$$
 \boxed{\quad
 \delta_N^{\rm fix}
      =\frac{w_1}{2}+\sum_{k\ge2}
                     w_k\frac{S_k^2-1}{3}
      =G_N+\frac{w_1}{6}.
 \quad}
 \tag{608.2}
$$

To prove this, pinch the $B$-word of any feasible $W$.
This fixes all targets and preserves its stipulated marginal.
Every word must then have its exact target word mass. Within each
word discard the common unmarked environmental factors and apply
the trace-preserving compression (603.5) to the marked span. The
reverse inserts those factors and fixes all targets. Thus only a
normalized center for the trine orbit in that word remains to be
chosen, with the word mass fixed. Average the center by the cyclic
unitary $e_{kr}\mapsto\omega^re_{kr}$, globally for all words.
The averaged center is diagonal, and the three label errors are
equal within every word. This averaging cannot increase the maximum
total error. Consequently independent per-word center minima add;
this additivity would be unjustified without the averaging and
fixed word masses.

Here is the per-word calculation. For positive weights $a_i$ in
a span of dimension $d$, $S=\sum_i\sqrt{a_i}$, and a diagonal
density $x$, let $t$ be half trace distance from the pure orbit
state. The difference is traceless and has at most one positive
eigenvalue, so that eigenvalue is $t$. The majorant
$\operatorname{diag}x+tI\succeq|\phi\rangle\langle\phi|$ and
Cauchy–Schwarz give
$$
 S^2\le
 \left(\sum_i\frac{a_i}{t+x_i}\right)
 \left(\sum_i(t+x_i)\right)
 \le1+dt,\quad
 t\ge\frac{S^2-1}{d}.
 \tag{608.3}
$$
If necessary the singular case is obtained by continuity; $d=1$
is trivial. Equality is attained, when the entries are nonnegative,
by
$$
 x_i=S\sqrt{a_i}-\frac{S^2-1}{d}.
 \tag{608.4}
$$
They sum to one, and the diagonal rank-one criterion is saturated
because $x_i+t=S\sqrt{a_i}$. In count one this gives
$x=(1/2,1/2)$, $t=1/2$. In counts $k\ge2$ positivity follows
from (603.7): $S\ge3/2$, $\sqrt{a_i}\ge1/2$, $S^2\le3$, so
every entry in (608.4) is at least $3/4-2/3>0$. Count zero has
error zero. Summing with the fixed word weights proves (608.2).

An explicit CPTP reverse reads the retained $B$-word, keeps that
word, prepares (608.4) on the corresponding marked span, and prepares
$\tau$ on the unmarked factors. Pinching first defines it on all
inputs, and in fact its output marginal is the pinched input
marginal for every input. On $P_q^{\otimes N}$ it has exactly the
constraint in (608.1). From the ordinary recovered experiment,
discard its old environments and use the same channel.

For example (607.3) has
$\delta_2^{\rm fix}=\delta_2+17/400
 =0.5885064329381870575864\ldots$, which strictly exceeds the
unrestricted value on that same physical experiment.

## 609. Exact Poisson window, all limiting regimes and the actual loss scale

Let $q\to0$ and $Nq\to\lambda\in(0,\infty)$. Put
$p_k(\lambda)=e^{-\lambda}\lambda^k/k!$. With total variation
defined as half the $\ell^1$ distance,
$$
 \operatorname{TV}(\operatorname{Bin}(N,q),\operatorname{Pois}(\lambda))
       \le Nq^2+|Nq-\lambda|.
 \tag{609.1}
$$
Indeed a Bernoulli($q$) law and a Poisson($q$) law differ by
$q(1-e^{-q})\le q^2$ in total variation. Couple $N$ independent
pairs, sum them, and then couple two Poisson laws by adding a
Poisson variable with the difference of their means.

Because $0\le f_k(c)\le1$, (609.1) gives UNIFORM convergence of
the objectives on the entire compact cap interval. Maximizing
therefore commutes with the limit:
$$
 \delta(\lambda)=\max_{1/3\le c\le1/2}
       \left\{\sum_{k\ge0}p_k(\lambda)f_k(c)-c\right\},
 \qquad
 G(\lambda)=\frac13\sum_{k\ge0}p_k(\lambda)(S_k^2-1).
 \tag{609.2}
$$
In particular $\delta_N\to\delta(\lambda)$ and $G_N\to G(\lambda)$.
Truncating the objective after count $K$ has error at most
$\mathbb P(\operatorname{Pois}(\lambda)>K)$, uniformly in $c$,
and the same bound holds for $G$.

For a complete specification of all limiting regimes define
$$
 M(\lambda)=p_0+2p_1+
 \sum_{k\ge2}p_kS_k(S_k-3\sqrt{a_{k,\min}}).
 \tag{609.3}
$$
The low range is $p_0+2p_1\ge1$, the high range is
$M(\lambda)\le1$, and otherwise the maximizing interior cap
satisfies
$$
 p_0+2p_1+\sum_{k\ge2}p_kf'_k(c)=1.
 \tag{609.4}
$$
There are no missing boundary cases: use the corresponding endpoint
cap at equality. The derivative assertions follow by dominated
convergence from $0\le f'_k(c)\le3$, which follows from (605.5),
$L_k\le1$, $S_k\le\sqrt3$, and $c\ge1/3$.
The same center formulas in §606, with $p_k$ in place of $w_k$,
have summable nonnegative entries of total trace one and attain the
infinite direct-sum Poisson experiment. Alternatively the values
already follow from uniform convergence, without asserting an
uncontrolled limit of finite-dimensional optimizers.

In the low range,
$$
 e^\lambda\le1+2\lambda,\qquad
 \delta(\lambda)=(1-e^{-\lambda})/2.
 \tag{609.5}
$$
For $\lambda>0$ this holds precisely up to the unique positive
root $\lambda_0$ of $e^\lambda=1+2\lambda$.
Strict convexity, derivative $-1$ at zero, and divergence at
infinity prove the existence and uniqueness of this positive root.
For $\lambda>\lambda_0$ the left derivative of the objective at
$1/2$ is negative, so the value is strictly above the right side
of (609.5).

For every $\lambda\ge2$,
$$
 e^{-\lambda}(1+3\lambda)<1,
$$
because $e^2>7$ and the left side is decreasing for
$\lambda\ge2$. Thus (606.6) holds eventually along EVERY physical
sequence with this limiting intensity. We obtain the matched exact
finite-copy identity $\delta_N=G_N$ eventually, and
$$
 \boxed{\quad
 \delta(\lambda)=G(\lambda)
     =\frac13\left(e^{-\lambda}
             \sum_{k\ge0}\frac{\lambda^kS_k^2}{k!}-1\right),
                 \qquad\lambda\ge2.
 \quad}
 \tag{609.6}
$$
The exact high-range condition is $M(\lambda)\le1$;
$\lambda\ge2$ is a sufficient range, not its claimed sharp
threshold. In particular, no uniqueness claim for a numerical
high-boundary root is needed.

Both the constrained radius and every binary radius converge:
$$
 \delta^{\rm fix}(\lambda)=G(\lambda)+\lambda e^{-\lambda}/6,\qquad
 \beta(\lambda)=\frac12\sum_{k\ge1}p_k(\lambda)\sqrt{1-4^{-k}},
$$
$$
 \delta(\lambda)\ge(1-e^{-\lambda})/2>\beta(\lambda)
       \quad(\lambda>0).
 \tag{609.7}
$$
Thus strict ternary separation remains in the Poisson window.

For all finite $N,q$,
$$
 \frac{1-w_0}{2}\le\delta_N
       \le\delta_N^{\rm fix}\le\frac{2(1-w_0)}3,\qquad
 \frac{1-w_0}{3}\le G_N\le\frac{2(1-w_0)}3.
 \tag{609.8}
$$
For the lower bound on $G_N$, $\max_r a_{kr}\le1/2$ implies
$\sum_r\sqrt{a_{kr}}\ge\sqrt2$ for $k\ge1$, since
$\sqrt a\ge\sqrt2\,a$ on $[0,1/2]$. The upper bounds follow
from $S_k^2\le d_k$, with the count-one contribution treated as
in (608.2). Along $Nq\to0$, the exact low condition holds
eventually: $w_1=(Nq)(1+O(Nq))$,
$1-w_0=Nq+O((Nq)^2)$. Counts at least two have total mass
$O((Nq)^2)$. Hence
$$
 G_N=Nq/3+O((Nq)^2),\qquad
 \delta_N=Nq/2+O((Nq)^2).
 \tag{609.9}
$$
Finally the roots-of-unity identity
$$
 a_{kr}=\frac13\left(1+2^{1-k}
             \cos(k\pi/3-2\pi r/3)\right)
 \tag{609.10}
$$
shows $S_k^2\to3$. As $\lambda\to\infty$ the Poisson count
escapes every finite set, so $G(\lambda)\to2/3$, and (609.8)
squeezes $\delta(\lambda)\to2/3$.

At every physical point $N\Delta_j=(\log3)Nq$ exactly by
(602.6). These are statements on the actual entropy-loss scale,
not on a surrogate recovered-reference loss.

## 610. Faithful noncommuting transfer with the exact same marginal

For $0<\eta<1$, replace the marked projector by
$$
 P_{j,\eta}=(1-\eta)P_j+\eta\tau,\qquad
 \rho_{j,\eta}=(1-q)|0\rangle\langle0|\otimes\tau
                       +q|1\rangle\langle1|\otimes P_{j,\eta}.
 \tag{610.1}
$$
All three joint labels are now faithful and distinct, and their
commutators equal $(1-\eta)^2$ times (602.4). Their physical
retained states and ordinary Petz returns remain EXACTLY (602.5).
Since $d(P_j,\tau)=2/3$, there is the slightly stronger bound
$$
 d(\rho_{j,\eta},\rho_j)=2q\eta/3,\qquad
 d(\rho_{j,\eta}^{\otimes N},\rho_j^{\otimes N})
                  \le\epsilon_{N,\eta}:=2Nq\eta/3.
 \tag{610.2}
$$
The tensor bound follows by telescoping and multiplicativity of the
trace norm with a density tensor factor.

The observed constant experiments and the feasible constraint set
in (608.1) do not change. The triangle inequality for every common
output and the effect variational formula for every fixed decision
procedure, followed by infima or suprema in both directions, give
$$
 |\delta_{N,\eta}-\delta_N|\le\epsilon_{N,\eta},\qquad
 |\delta_{N,\eta}^{\rm fix}-\delta_N^{\rm fix}|
               \le\epsilon_{N,\eta},\qquad
 |G_{N,\eta}-G_N|\le\epsilon_{N,\eta}.
 \tag{610.3}
$$
The same radius bound holds for every binary restriction.
Here $G_{N,\eta}$ is defined using the actual optimal uniform-prior
identification risk for the faithful labels; its exact finite-$\eta$
value has not been asserted. The pure-mark preparation gives a common
physical reverse with error at most $\delta_N+\epsilon_{N,\eta}$;
the pure-mark optimal collective POVM has faithful success within
$\epsilon_{N,\eta}$ of (604.3). The converse lower witnesses transfer
with the same tolerance.

For fixed $N,q$, a sufficient explicit condition for faithful
strict ternary separation is
$$
 2\epsilon_{N,\eta}<\delta_N-\beta_N.
 \tag{610.4}
$$
In particular, along $q\to0$, $Nq\to\lambda\in(0,\infty)$,
$\eta\to0$, (609.7) makes this true eventually. These faithful
sequences have exactly the same limiting radius and risk gap as in
(609.2). In the high range,
$$
 |\delta_{N,\eta}-G_{N,\eta}|\le2\epsilon_{N,\eta}.
 \tag{610.5}
$$
An exact equality at fixed positive $\eta$ is not claimed.

The eigenvalues of $P_{j,\eta}$ are
$1-2\eta/3,\eta/3,\eta/3$. The ACTUAL faithful loss is exactly
$$
 \Delta_{j,\eta}
       =q\,[\log3-H(P_{j,\eta})].
 \tag{610.6}
$$
Thus $N\Delta_{j,\eta}\to\lambda\log3$ on the stated paths.
The reference, partial trace, physical dimensions, common-label
quantifier and exact retained marginal have all been preserved.

## 611. Source attribution, independent audit and remaining scope

The source of the new trine-radius construction is
crossdomain-dec06-round8/decision/proof.txt, titled
“Noncommuting ternary rare marks: exact common reverse deficiency,
an attaining CPTP channel, and matched collective risk,”
6 December 2026, SHA-256
5a0f345da2ffd3a1101177d69351b6f6cd3270750522caf70e788588243755e1.
The independent read-only decision-review audit confirms its
mathematical assertions under their stated physical quantifiers,
with no material gap found. Sections 602–610 give the complete
proof, spell out all endpoint choices, display the actual count
redistribution, and make the quantum-action and classical-risk
claims separate. Formula (607.7) is an additional independent
two-copy algebraic check; (610.2) sharpens the source's conservative
$Nq\eta$ transfer tolerance.

The physical rare-support predecessor is
petz-rare-support-asymmetric-multilabel-deficiency-proof.txt,
SHA-256
1228e36ccbe046df2255587d856eaa728e626ff7f4875f50b0de9481643f4552.
It supplies the fixed $B=\mathbb C^2,E=\mathbb C^3$ apparatus
when $n=2$, product reference, exact constant retained law and
rare scale; its environmental marks are commuting. The present
optimization replaces those marks by noncommuting pure trine
conditionals and retains their quantum span.

The DIFFERENT recovered-reference physical experiment is recorded
in petz-recovered-reference-collective-deficiency.txt, SHA-256
758cc1a8b5b8c4625d958b7e813af0d960cddb725173683cfb1ebc3ad11934cb.
At the pinned Theory revision, Theorem 28.4 states its ternary
floor threshold, and Continuation I, §§121–125, studies support
opening and lists its above-floor value as outstanding. The older
LOCAL note petz-three-state-sharp-collective/proof.txt, SHA-256
ffe956dc2d073ee9f181f3e42f3a5b9307dcfbc7e82e763041a86d43578be93a,
separately gives a scalar/quartic solution for that pure-endpoint
problem with faithful transfer. That note uses full trace norm;
its retained source law is $(1,0)$, while its two retained
alternative laws are $(q,1-q)$. Its result is credited as prior
local work, and is neither attributed to the pinned Theory text
nor claimed as a new consequence of this appendix. The present
three retained laws are ALL $P_q^{\otimes N}$. These are different
optimization problems, and no older opening statement has silently
been replaced.

Pinned repository-first inspection read the exact definition of
partialTracePetz, the declaration partialTracePetz_joint, the
traceNorm_joint identity and entropy-block interface in
D5/S3/Quantum/Recovery/BKMFlagRefinementPetz.lean, at the main
revision stated in §602. Related inspected modules
DiagonalRecordCapacity.lean,
LocalCompression/SignedTestRecordDimension.lean and
PetzTwoFlagContraction.lean concern different statements.
A search of the pinned ordinary-Petz manuscript and all seven
continuations found the trine POVM/Jensen example in Continuation I,
§42; it does not give the radius (605.7). This is a bounded source
comparison, not an exhaustive library or worldwide-priority claim.
Live checkout HEADs moved during the audit; every repository
mathematical citation above was read from the specified commit blob.

For background the supplied proof cites Jenčová–Petz,
“Sufficiency in quantum statistical inference,”
arXiv:math-ph/0412093; Jenčová, “Recoverability of quantum channels
via hypothesis testing,” DOI 10.1007/s11005-024-01775-2; and
Eldar–Forney, “On Quantum Detection and the Square-Root Measurement,”
arXiv:quant-ph/0005132. The decision convention, lower effects,
measurement optimality and attaining radius are all proved directly
here, so no exact conclusion relies on an uninspected external
theorem.

The independent native terminal command was
/opt/homebrew/bin/python3.12 -B audit.py in decision-review.
It exited zero. The accompanying native-terminal.txt and
verification.json record exact pins and hashes, ten finite block
checks covering all three regimes, nine separate direct convex
primal eigenvalue optimizations, 80 capped-ball optimizations using
a spherical parametrization independently of (605.2), finite
derivative checks, and literal physical insertions up to dimension
36. All three physical labels, the physical marginal, actual
ordinary Petz map, entropy difference, constrained center and
faithful regularization were checked. Independent 80-digit
arithmetic reproduced (607.3), (607.8), the two-copy high threshold
and the positive low-intensity root
$$
 \lambda_0=1.256431208626169676982737616609\ldots.
$$
Poisson summation used count 120 and explicit tail bounds; at
$\lambda=2$ it gave
$$
 G(2)=0.4767698831078446664749107593390\ldots,
 \quad \hbox{omitted-tail bound }<4.6\cdot10^{-166}.
$$
The 80-digit arithmetic precision remains distinct from the much
smaller truncation bound. The diagnostics also locate a root of
$M(\lambda)=1$ near $1.59904399942808767$; they do not certify
uniqueness of such a high-boundary root, and the exact theorems use
(609.3) rather than that diagnostic. Initial Cartesian constrained
optimizations reported a numerical line-search tolerance failure
near the unit sphere. Their actual logs are retained; switching
the independent checker to exact spherical normalization resolved
that numerical boundary, with no alteration of the mathematical
problem. These diagnostics support the algebra and do not replace
the proofs in §§602–610.

This package is an ordinary finite-dimensional analytic proof and
its countable Poisson limit. It makes no Lean, kernel, freezing,
official-acceptance or worldwide-priority claim. The full exact
fixed-positive-$\eta$ mixed-mark radius, a reverse uniform over
unknown $q$ or $\lambda$, the different older recovered-reference
experiment beyond its credited local result, and unrestricted
ordinary finite-loss questions are outside this theorem. No
inference about an unrestricted Petz conjecture is drawn.

The author and independent audit used read-only pinned repository
inputs. The independent native audit and analytic proof are preserved
as research evidence. The publication renumbers the audited assertions
and retains their mathematical content.

## 追加锚（本行以下为增补区）
