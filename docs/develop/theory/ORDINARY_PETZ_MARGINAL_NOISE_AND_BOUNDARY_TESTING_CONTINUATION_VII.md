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
