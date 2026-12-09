# Ordinary Petz marginal noise and boundary testing, continuation XVIII

This volume continues the finite ordinary Petz estimates in
[Continuation XVII, §§1045–1054](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XVII.md#1054-uniform-finite-recovery-in-the-balanced-transverse-limit).
The manuscript records repository-derived proofs for actual finite-dimensional states and their tensor powers.

## 1055. Finite ordinary recovery at an unequal commuting transverse base

This section continues §§1045–1046 and §§1050–1051 of Continuation XVII
in Theory revision `0cd6f40dc043790c27854980f4bb573d8d1a5866`.
Traces are physical, logarithms are natural, and fidelity is root fidelity.

```math
D(\eta\Vert\xi)=\operatorname{Tr}\eta(\log\eta-\log\xi),\qquad
\mathrm F(\eta,\xi)=\|\sqrt\eta\sqrt\xi\|_1.
```

The trace norm is unhalved. Write $\|\cdot\|_2$ for the Hilbert–Schmidt
norm, $\|\cdot\|$ for the operator norm, $L_AU=AU$, $R_AU=UA$, and

```math
\mathcal N_A(U)^2=\langle U,(L_A+R_A)^{-1}U\rangle,\qquad
\langle U,V\rangle=\operatorname{Tr}U^*V.
```

Fix commuting faithful qubit densities
$Q=\operatorname{diag}(q_0,q_1)$ and
$P_0=\operatorname{diag}(p_0,p_1)$ with $q_0\ne q_1$ and $P_0\ne Q$.
Fix a nonzero Hermitian off-diagonal $C$ in this common basis and put
$P_e=P_0+eC$. Denote by $K_\star$ the transverse coefficient of
Theorem 1051.1 for these fixed data. Precisely, if $H^{(e)}_r,B^{(e)}_r$
are the physical paired forms (1050.10), set

```math
\begin{gathered}
w_e=w_\perp+e^{-1}z,\qquad x_e=v+w_eQ^{-1}P_e,\\
\widehat H_{e,r}(v,w_\perp,z)=H^{(e)}_r(x_e,w_e),\qquad
\widehat B_{e,r}(v,w_\perp,z)=B^{(e)}_r(x_e,w_e),\\
K_\star=\max_{r>0}\ \max_{(v,w_\perp,z)\ne0}
       \frac{\widehat B_{0,r}(v,w_\perp,z)}
            {\widehat H_{0,r}(v,w_\perp,z)}.
\end{gathered}
```

Here $v$ is any complex $2\times2$ matrix, $w_\perp$ is complex
off-diagonal, and $z$ is complex diagonal traceless. The zero subscripts
mean the analytic extensions in §1051. The denominator is positive
definite, the maximum is attained at a finite positive $r$, and
$K(P_e,Q)=K_\star+O(|e|)$. No trace condition is imposed on $v$ or $x_e$.

**Theorem 1055.1 (Finite unequal-base transverse recovery).**
For the fixed $P_0,Q,C$ above there are $e_0,\alpha_0>0$ and $M<\infty$
such that the following holds. Let $0<|e|\le e_0$, $0\le\alpha\le\alpha_0$,
let $B$ be a faithful density on any finite environment $E$, and suppose
the densities $\rho,\sigma$ on $\mathbb C^2\otimes E$ satisfy

```math
\begin{gathered}
\operatorname{Tr}_E\rho=P_e,\qquad\operatorname{Tr}_E\sigma=Q,\\
-\alpha(P_e\otimes B)\le\rho-P_e\otimes B\le\alpha(P_e\otimes B),\\
-\alpha(Q\otimes B)\le\sigma-Q\otimes B\le\alpha(Q\otimes B).
\end{gathered}                                                     \tag{1055.1}
```

Then $P_e,\rho,\sigma$ are faithful. The actual ordinary return and true
partial-trace loss

```math
Y=\sqrt\sigma\,(Q^{-1/2}P_eQ^{-1/2}\otimes I_E)\sqrt\sigma,\qquad
\Delta=D(\rho\Vert\sigma)-D(P_e\Vert Q)
```

obey

```math
\begin{aligned}
-2\log\mathrm F(\rho,Y)&\le[K_\star+M(|e|+\alpha)]\Delta,\\
\|\rho-Y\|_1^2&\le4[K_\star+M(|e|+\alpha)]\Delta.
\end{aligned}                                                     \tag{1055.2}
```

The constants are independent of the dimension and spectrum of $E$.
There is no restriction on the relative rates of $e,\alpha,\Delta$ or
on escaping environmental eigenvalue ratios. Zero loss gives exact
return. The leading fidelity coefficient $K_\star$ is sharp already
for $\dim E=2$. The smallness thresholds and error constants depend on the fixed retained data.

*Proof.* All constants below depend only on these fixed retained data;
they may be enlarged on a sufficiently small fixed $(e,\alpha)$ rectangle.
Recenter at the actual environmental marginal of the reference:

```math
\begin{gathered}
B'=\operatorname{Tr}_R\sigma,\quad A_0=Q\otimes B',\quad
R_0=P_e\otimes B',\quad X=\rho-R_0,\quad W=\sigma-A_0,\quad
\beta=\frac{2\alpha}{1-\alpha},\\
-\beta R_0\le X\le\beta R_0,\qquad
-\beta A_0\le W\le\beta A_0,\\
\operatorname{Tr}_R W=0,\qquad
\operatorname{Tr}_E X=\operatorname{Tr}_E W=0.
\end{gathered}                                                     \tag{1055.3}
```

Indeed $(1-\alpha)B\le B'\le(1+\alpha)B$; subtracting the product
centers proves the two relative bounds. In particular relative source
closeness in (1055.3) comes from the explicit hypothesis (1055.1).
The environmental marginal of $X$ may be nonzero. Shrink $\alpha_0$ so that
$\beta\le1/16$; subsequent shrinkings preserve this condition.

Set $K_t=(L_Q+tR_{P_e})^{-1}P_e$ and
$\mathcal E_t=(I-tK_t)X-WK_t$, lifting retained matrices to the joint
space. The exact resolvent loss identity and Proposition 1046.1 give

```math
H=2\int_0^\infty\langle\mathcal E_t,
            (L_{A_0}+tR_{R_0})^{-1}\mathcal E_t\rangle\,dt,\qquad
\frac{H}{2(1+\beta)}\le\Delta\le\frac{H}{2(1-\beta)}.
                                                                    \tag{1055.4}
```

Thus $H$ is the Hessian of the true loss at the product pair, with both
actual retained outputs fixed. Pinch $W$ in the common retained basis,
writing $W=W_d+W_\perp$. Every environmental block of $W_d$ is diagonal
traceless. In a $B'$ eigenbasis with eigenvalues $a_i$, the forward Gram
on $1\le t\le2$ in §1051, in coordinates
$(V_{ij},(W_\perp)_{ij},e(W_d)_{ij})$ with
$V=X-W(Q^{-1}P_e\otimes I_E)$, is uniformly positive for small $e$.
This is the forward coercivity proved by (1051.3)–(1051.5): rational
continuation first forces $V=0$, and the varying off-diagonal ratios
then force both remaining coordinates to vanish. The block resolvent
denominator is at most $2(a_i+a_j)I$ on this interval. Hence

```math
H\ge c_0\sum_{i,j}
 \frac{\|V_{ij}\|_2^2+\|(W_\perp)_{ij}\|_2^2
                         +e^2\|(W_d)_{ij}\|_2^2}{a_i+a_j},\qquad
\mathcal N_{A_0}(W_\perp)+|e|\mathcal N_{A_0}(W)\le c_1\sqrt H.
                                                                    \tag{1055.5}
```

The second inequality uses $q_{\min}(a_i+a_j)$ as a lower bound for
the Bures denominators and $|e|\le1$. It has no environmental contrast
constant.

We record the finite return estimate, including the change of tangent
center needed for unequal $P_0$. For a positive $A$ and Hermitian $U$
with $-\delta A\le U\le\delta A$, $\delta<1$, put

```math
S_A=\sqrt A,\quad L=(L_{S_A}+R_{S_A})^{-1}U,\quad
G=\sqrt{A+U}-S_A,\quad D=G-L.
```

The positive defect (1045.8)–(1045.10), valid for arbitrary Hermitian
relative perturbations, says
$-D\ge0$ and $\|D\|_2\le\delta\|L\|_2/[2(1-\delta)]$.
For any fixed Hermitian $T$ define $\mathcal Y_T(A)=\sqrt A\,T\sqrt A$
and $J_{T,A}(U)=LTS_A+S_ATL$. Then

```math
\mathcal N_A\big(\mathcal Y_T(A+U)-\mathcal Y_T(A)-J_{T,A}(U)\big)
 \le(2+\sqrt2)\|T\|\,\|D\|_2.
                                                                    \tag{1055.6}
```

To check this weighted bound, the remainder is $DTS_A+S_ATD+GTG$.
Direct entries give $\mathcal N_A(ZS_A),\mathcal N_A(S_AZ)\le\|Z\|_2$.
The positive Sylvester inverse $\mathcal S=(L_{S_A}+R_{S_A})^{-1}$
satisfies $\mathcal S(G^2)=-D$ and
$\pm\mathcal S(GTG)\le\|T\|(-D)$. If $-Z\le U\le Z$, then
$\operatorname{Tr}U^2\le\operatorname{Tr}Z^2$, by taking the trace
of $(Z-U)(Z+U)$. Thus
$\|\mathcal S(GTG)\|_2\le\|T\|\|D\|_2$.
Finally $\mathcal N_A(U)\le\sqrt2\|\mathcal S(U)\|_2$, proving (1055.6).

Write, with the environmental identity understood,

```math
T_0=Q^{-1/2}P_0Q^{-1/2},\quad T_1=Q^{-1/2}CQ^{-1/2},\quad
T_e=T_0+eT_1,\quad A_d=A_0+W_d.
```

The $eT_1$ remainder at $A_0$ is $O(\beta\sqrt H)$ by (1055.5)–(1055.6)
and $\|L\|_2\le\mathcal N_{A_0}(W)$. For $T_0$, use
$[T_0,A_0]=[T_0,A_d]=0$ and the exact identity

```math
\mathcal Y_{T_0}(A_d)-\mathcal Y_{T_0}(A_0)
       =W_dT_0=J_{T_0,A_0}(W_d).
```

Pinching preserves the relative $\beta$ bound, so
$(1-\beta)A_0\le A_d\le(1+\beta)A_0$, while $W_\perp$ is relatively
at most $2\beta/(1-\beta)$ at $A_d$. Applying (1055.6) there gives
an $O(\beta\mathcal N_{A_0}(W_\perp))$ remainder. It remains to compare
$J_{T_0,A_d}$ and $J_{T_0,A_0}$ in this same weighted norm.

Here is a contrast-independent comparison. On retained block $ij$, let
$A=L_{(A_d)_{ii}}$, $B=R_{(A_d)_{jj}}$, with $A_b,B_b$ the corresponding
superoperators at $A_0$, and $M_b=A_b+B_b$. If $t_i$ are the diagonal
entries of $T_0$, the tangent map on that block is

```math
J_{T_0,A_d}=[t_jI+(t_i-t_j)f(AB^{-1})],\qquad
f(x)=\frac{\sqrt x}{1+\sqrt x}
    =\int_0^\infty\frac{x}{x+t}\,
                       \frac{dt}{\pi\sqrt t(1+t)}.
                                                                    \tag{1055.7}
```

The measure has total mass one. Each left/right pair commutes, but no
commutation between displaced and original operators is assumed. Put
$h=A(A+tB)^{-1}$ and $h_b=A_b(A_b+tB_b)^{-1}$. The exact resolvent
identity in the required order is

```math
h-h_b=[(I-h_b)(A-A_b)-th_b(B-B_b)](A+tB)^{-1}.
```

Factor $A-A_b=A_b^{1/2}E_AA^{1/2}$, where
$\|E_A\|\le\beta/\sqrt{1-\beta}$, and similarly for $B$.
In $M_b^{-1/2}(h-h_b)M_b^{1/2}$ replace the final $M_b^{1/2}$ by
$(A+B)^{1/2}$ followed by a factor of norm at most $(1-\beta)^{-1/2}$.
Joint functional calculus within each pair bounds the left and right
factors in the two terms by the following scalar bounds, for $a,b,t>0$:

```math
\begin{array}{ll}
\displaystyle\frac{tb}{a+tb}\sqrt{\frac a{a+b}}
       \le\min(1,\sqrt t/2),&
\displaystyle\frac{\sqrt{a(a+b)}}{a+tb}\le\sqrt{1+\frac1{4t}},\\[6pt]
\displaystyle\frac a{a+tb}\sqrt{\frac b{a+b}}
       \le\min(1,1/(2\sqrt t)),&
\displaystyle\frac{t\sqrt{b(a+b)}}{a+tb}\le\sqrt{1+\frac t4}.
\end{array}                                                       \tag{1055.8}
```

These follow by squaring and using $(a+tb)^2\ge4tab$; both products
are at most $\sqrt{17}/4$. Consequently

```math
\|M_b^{-1/2}(h-h_b)M_b^{1/2}\|
 \le\frac{\sqrt{17}\,\beta}{2(1-\beta)}.
```

Integrate against the probability measure in (1055.7) and sum the
orthogonal retained blocks. This proves
$\mathcal N_{A_0}((J_{T_0,A_d}-J_{T_0,A_0})(W_\perp))
\le c\beta\mathcal N_{A_0}(W_\perp)$.
Combining the two return pieces and using the fixed spectral comparison
between $R_0$ and $A_0$ proves

```math
\begin{gathered}
J_{\rm old}=J_{T_e,A_0}(W),\quad D_{\rm old}=X-J_{\rm old},\\
E_{\rm old}=Y-R_0-J_{\rm old},\qquad
\mathcal N_{R_0}(E_{\rm old})\le c\beta\sqrt H,\qquad
\mathcal N_{R_0}(D_{\rm old})^2\le K(P_e,Q)H.
\end{gathered}                                                     \tag{1055.9}
```

The last inequality is exactly the physical paired-form comparison
(1050.10), including both ordered loss integrals. A diagonal environment
term embeds between two equal-weight positions and doubles both forms,
so it too is covered. All complex links with $\operatorname{Tr}w=0$
are retained; no condition $\operatorname{Tr}x=0$ has been introduced.

For sharp fidelity control we now use amplitudes centered at the
displaced diagonal reference. Put

```math
S_d=\sqrt{A_d},\qquad R_d=S_dT_eS_d,\qquad S=\sqrt{R_d}.
```

These are physical centers: $\operatorname{Tr}_EA_d=Q$ implies
$\operatorname{Tr}R_d=\operatorname{Tr}T_eQ=1$.
The following relative comparison is essential. Let

```math
h_e=|e|\|T_0^{-1/2}T_1T_0^{-1/2}\|\le1/16,\quad Z_0=A_0T_0,\quad
\ell=\frac{(1-\beta)(1-h_e)}{1+h_e},\quad
u=\frac{(1+\beta)(1+h_e)}{1-h_e}.
```

Since $(1-h_e)T_0\le T_e\le(1+h_e)T_0$, conjugation by $S_d$ and
by $\sqrt{A_0}$, separately, gives

```math
\begin{gathered}
(1-h_e)(1-\beta)Z_0\le R_d\le(1+h_e)(1+\beta)Z_0,\\
(1-h_e)Z_0\le R_0\le(1+h_e)Z_0,\qquad
\ell R_0\le R_d\le uR_0.
\end{gathered}                                                     \tag{1055.10}
```

Here $S_dT_0S_d=A_dT_0$ and $\sqrt{A_0}T_0\sqrt{A_0}=A_0T_0$;
the common commuting product is what makes the factors tend to one.
Multiplying these scalar Loewner factors by the assumed source bounds
in (1055.3), rather than inferring relative order from a Bures estimate,
now yields explicitly

```math
\kappa^{-1}R_d\le\rho\le\kappa R_d,\qquad
\kappa=\frac{(1+\beta)(1+h_e)}{(1-\beta)(1-h_e)},\qquad
\|R_d^{-1/2}(\rho-R_d)R_d^{-1/2}\|\le\kappa-1
       =O(\beta+|e|).
                                                                    \tag{1055.11}
```

Also $\sigma-A_d=W_\perp$ has relative size $O(\beta)$ at $A_d$.
The matrices $R_d,A_d$ are comparable by fixed positive constants
because the spectrum of $T_e$ stays in a fixed compact subset of
$(0,\infty)$. None of these comparisons uses an environmental lower
eigenvalue bound.

Let $M_e=(Q^{-1/2}\sqrt{P_e})\otimes I_E$, and choose a unitary $U$ with
$S_dM_eU=S$. This is possible since $(S_dM_e)(S_dM_e)^*=R_d$. Thus
$M_eU=S_d^{-1}S$ and $\|M_eU\|^2=\|T_e\|$.
With

```math
L_{\rm ref}=(L_{S_d}+R_{S_d})^{-1}W_\perp,\quad
G=L_{\rm ref}S_d^{-1}S,\quad
J_{\rm new}=GS+SG^*,\quad
D_{\rm new}=(\rho-R_d)-J_{\rm new},
```

(1055.5) gives $\|L_{\rm ref}\|_2+\|G\|_2\le c\sqrt H$.
By (1055.6) at $A_d$, followed by fixed comparability,
$E_{\rm new}=Y-R_d-J_{\rm new}$ satisfies
$\mathcal N_{R_d}(E_{\rm new})\le c\beta\sqrt H$.
Since $D_{\rm new}=D_{\rm old}-E_{\rm old}+E_{\rm new}$, (1055.9)–(1055.10)
give

```math
\mathcal N_{R_d}(D_{\rm new})
 \le[\ell^{-1/2}\sqrt{K(P_e,Q)}+c\beta]\sqrt H.
                                                                    \tag{1055.12}
```

The bound $\mathcal N_{R_d}(GS+SG^*)\le2\|G\|_2$ now implies
$\mathcal N_{R_d}(\rho-R_d)\le c\sqrt H$. In particular, putting
$L=(L_S+R_S)^{-1}(\rho-R_d)$, we have $\|L\|_2\le c\sqrt H$.
The two actual amplitudes therefore have the expansions

```math
\mathscr A=\sqrt\rho=S+L+E_A,\qquad
\mathscr B=\sqrt\sigma M_eU=S+G+E_B,\qquad
\|E_A\|_2+\|E_B\|_2\le c\varepsilon\sqrt H,\quad
\varepsilon=\beta+|e|.
                                                                    \tag{1055.13}
```

This is the general positive root defect applied separately using the
relative bounds (1055.11) and $O(\beta)$ at the two centers. Both
amplitudes have Hilbert–Schmidt norm one, with products $\rho,Y$.

For completeness, the least-squares gauge of §1050 has a dimension-free
operator bound at these centers too. Set $V=G-L$. In an $S$ eigenbasis
with eigenvalues $s_i$, take the skew-adjoint matrix

```math
T_{ij}=-\frac{s_iV_{ij}-s_j\overline{V_{ji}}}{s_i^2+s_j^2}.
```

The same two-entry minimization as (1050.7) gives exactly

```math
\|V+ST\|_2^2=\tfrac12\mathcal N_{R_d}(D_{\rm new})^2,\qquad
\|ST\|_2\le\|V\|_2\le c\sqrt H.
                                                                    \tag{1055.14}
```

We must bound $\|T\|$, not just its entries. Write
$g(x)=\tanh(x/2)$, $h(x)=(2\cosh x)^{-1}$, and
$\operatorname{ad}H(B)=HB-BH$. The source contribution to $T$ is,
up to sign, $(hg)(\operatorname{ad}\log S)$ applied to
$R_d^{-1/2}(\rho-R_d)R_d^{-1/2}$, of norm $O(\varepsilon)$.
For the reference part let $B_\perp=S_d^{-1}W_\perp S_d^{-1}$, so
$\|B_\perp\|=O(\beta)$. Direct entries in an $S_d$ eigenbasis give

```math
L_{\rm ref}S_d^{-1}-S_d^{-1}L_{\rm ref}
       =g(\operatorname{ad}\log S_d)B_\perp,\qquad
SG-G^*S=S\,g(\operatorname{ad}\log S_d)B_\perp\,S.
```

Its gauge contribution is consequently, up to sign,
$h(\operatorname{ad}\log S)g(\operatorname{ad}\log S_d)B_\perp$.
Here are explicit reasons this composite map is bounded uniformly.
With Fourier convention $\widehat f(\xi)=\int f(x)e^{-i\xi x}\,dx$,
the transforms of $g',h,hg$ belong to $L^1$: each of these three
functions and its second derivative is integrable. Thus their Schur
maps are bounded by Fourier integrals of unitary conjugations.
Although $g$ itself is not integrable, for Hermitian $H_0,H_1$ one has

```math
g(\operatorname{ad}H_1)-g(\operatorname{ad}H_0)
 =\frac1{2\pi}\int_{\mathbb R}\frac{\widehat{g'}(\xi)}{i\xi}
  [\operatorname{Ad}e^{i\xi H_1}-\operatorname{Ad}e^{i\xi H_0}]\,d\xi.
                                                                    \tag{1055.15}
```

Indeed integrate Fourier inversion of $g'$ from $0$ to each scalar
argument in the individual spectral calculus; the constant terms
cancel. Duhamel's formula bounds the bracket, as an operator-norm map,
by $2|\xi|\|H_1-H_0\|$, so (1055.15) is bounded by
$c\|H_1-H_0\|$. The fixed Loewner comparability of $A_d,R_d$ and
operator monotonicity of $\log$ imply
$\|\log S_d-\log S\|\le c$.
Replace $g(\operatorname{ad}\log S_d)$ by
$g(\operatorname{ad}\log S)$ plus this bounded difference; the first
composition is $(hg)(\operatorname{ad}\log S)$.
The reference gauge is therefore $O(\beta)$, proving
$\|T\|\le c\varepsilon$. This argument needs neither matched
eigenspaces of the centers nor any control of their spectral contrast.

Use the actual unitary $e^T$. The exact expansion is

```math
\mathscr B e^T-\mathscr A
 =V+ST+(E_B-E_A)+S(e^T-I-T)+(\mathscr B-S)(e^T-I).
```

Skew-adjointness gives $\|e^T-I\|\le\|T\|$ and
$\|S(e^T-I-T)\|_2\le\|ST\|_2\|T\|/2$.
Equations (1055.12)–(1055.14) and the amplitude variational identity give

```math
2(1-\mathrm F(\rho,Y))
 \le[\ell^{-1/2}\sqrt{K(P_e,Q)/2}+c\varepsilon]^2 H.
                                                                    \tag{1055.16}
```

To pass to the logarithm uniformly, use the relative column bounds
at the two density centers: $\|L\|_2\le\kappa-1$ and
$\|L_{\rm ref}\|_2\le2\beta/(1-\beta)$. The defects and the identity
gauge thus give $\mathrm F(\rho,Y)\ge1-c\varepsilon^2$.
After shrinking the parameter rectangle, $-\log f\le(1-f)/f$ and
(1055.4), (1055.16) yield the finite bound

```math
-2\log\mathrm F(\rho,Y)
 \le\frac{1+\beta}{1-c\varepsilon^2}
       [\ell^{-1/2}\sqrt{K(P_e,Q)}+c\varepsilon]^2\Delta
 \le[K_\star+O(\beta+|e|)]\Delta.
                                                                    \tag{1055.17}
```

All constants are bounded on a fixed sufficiently small rectangle,
and $\beta=O(\alpha)$, proving the first inequality of (1055.2).
No estimate divided by $H$ or $\Delta$ was used. If $\Delta=0$,
(1055.4)–(1055.5) and $e\ne0$ force $W=V=X=0$, hence $\rho=Y$.
Finally Fuchs–van de Graaf and $1-f^2\le-2\log f$ give
$\|\rho-Y\|_1^2\le4(1-\mathrm F^2)\le4[-2\log\mathrm F]$.

To prove sharpness, choose an attaining $r>0$ and nonzero scaled
direction $(v,w_\perp,z)$ for the extended quotient defining
$K_\star$, with limiting forms $H_*>0$ and $B_*=K_\star H_*$.
Use the simultaneous physical realization of §1051.3, denoting its
physical size parameter by $b$ to distinguish it from the recentering
bound $\beta$. Explicitly, set $B_r=\operatorname{diag}(r,1)/(1+r)$
and give the reference and source their respective $01$ environment
links

```math
\frac{b(z+ew_\perp)}{1+r},\qquad
\frac{b[(z+ew_\perp)Q^{-1}P_e+ev]}{1+r},
                                                                    \tag{1055.18}
```

with adjoints at $10$ and diagonal products $Q\otimes B_r,P_e\otimes B_r$.
These states are faithful for small $(e,b)$, have the exact retained
marginals and $\operatorname{Tr}_R\sigma=B_r$, and satisfy (1055.1)
with $\alpha=O(|b|)$. Both axes are sufficient pairs: at $b=0$ they
are products; at $e=0$ they have common conditional environmental
states in each retained diagonal block. As proved in §1051.3,
nonnegative analyticity makes the loss and logarithmic fidelity factor
as $e^2b^2$ times analytic functions. Their leading coefficients give

```math
\begin{gathered}
c=\frac{H_*}{2(1+r)}>0,\qquad
\Delta(e,b)=e^2b^2[c+O(|e|+|b|)],\\
-2\log\mathrm F(\rho(e,b),Y(e,b))
       =e^2b^2[cK_\star+O(|e|+|b|)].
\end{gathered}                                                     \tag{1055.19}
```

Thus the fidelity-to-loss score tends to $K_\star$ along every path
with $e,b\ne0$ and $(e,b)\to(0,0)$. This proves sharpness of the
leading finite coefficient. $\square$

**Corollary 1055.2 (Sharp critical product fidelity, along every integer).**
For any sequence satisfying Theorem 1055.1 with $e_j\ne0$, $e_j\to0$,
$\alpha_j\to0$, and positive integers $N_j$ with
$N_j\Delta_j\to\lambda\in[0,\infty)$, one has

```math
\liminf_j\mathrm F(\rho_j^{\otimes N_j},Y_j^{\otimes N_j})
       \ge e^{-K_\star\lambda/2}.
                                                                    \tag{1055.20}
```

This is attainable with a two-dimensional environment along the full
sequence of integers $N\to\infty$, for every $\lambda\ge0$.
The equal-prior optimal Helstrom error obeys the guaranteed consequence

```math
\liminf_j P_{\mathrm e,j}
       \ge\frac{1-\sqrt{1-e^{-K_\star\lambda}}}{2}.
                                                                    \tag{1055.21}
```

*Proof.* Multiplicativity and (1055.2) give directly
$\mathrm F(\rho_j^{\otimes N_j},Y_j^{\otimes N_j})
\ge\exp[-(K_\star+M(|e_j|+\alpha_j))N_j\Delta_j/2]$.
Taking the lower limit proves (1055.20), including exact zero-loss
rows. The Helstrom formula and Fuchs–van de Graaf give (1055.21),
as in the balanced transfer of Corollary 1054.2.

For full-integer attainment use the single fixed maximizing physical
link (1055.18) and its $c$ in (1055.19). For $\lambda>0$, take, for
every sufficiently large integer $N$,

```math
e_N=b_N=\left(\frac{\lambda}{cN}\right)^{1/4}.
```

Then $\alpha_N=O(b_N)\to0$, $N\Delta_N\to\lambda$, and the score
$s_N=(-2\log\mathrm F(\rho_N,Y_N))/\Delta_N\to K_\star$.
Consequently the actual product fidelity is exactly
$\exp[-s_NN\Delta_N/2]\to e^{-K_\star\lambda/2}$.
For $\lambda=0$, choose $e_N=b_N=N^{-1/2}$. Then
$\Delta_N=cN^{-2}(1+o(1))$, $N\Delta_N\to0$, and product root fidelity
tends to one. A finite initial set of integers can be filled by any admissible states. $\square$

The proof uses the specified Theory revision for the exact loss,
positive root defect, paired forms and transverse physical witnesses.
The weighted tangent-center comparison and displaced-center Fourier
gauge above give the unequal-base finite extension. The accompanying
exact-rational scalar replay checks (1055.8); the environmental
uniformity and limiting assertions are established by the proof.

**Proposition 1055.3 (Failure of near-identity relative order for the actual return).**
Fix $Q=\operatorname{diag}(4/5,1/5)$, $P_0=\operatorname{diag}(1/5,4/5)$
and any fixed nonzero Hermitian off-diagonal $C$. For every $L>0$ there
are admissible examples with arbitrarily small $\alpha>0$ and
$e=\alpha^2$ that violate $Y\ge[1-L(\alpha+|e|)]P_e\otimes B$.
The source is exactly $P_e\otimes B$ and the environmental marginal
of the reference is exactly $B$.

*Proof.* Fix $n\ge2$ and use environmental probabilities
$b_i=16^i/(\sum_{j=0}^{n-1}16^j)$ for $0\le i<n$. Let $B$ be their
diagonal matrix and $K$ have entries $K_{ij}=1/(i-j)$ for $i\ne j$,
with zero diagonal. This finite compression of the discrete Hilbert
transform has $\|K\|\le\pi$. The Fourier multiplier for convolution
by $1/k$ on the nonzero integers is $i(\pi-\theta)$ up to sign, for
$0<\theta<2\pi$. This follows by taking the radial limit of
$\sum_{k\ge1}r^k\sin(k\theta)/k$ from the power series of
$-\log(1-re^{i\theta})$. Parseval gives the stated norm bound.

Put $A_0=Q\otimes B$, $\sigma_\alpha=A_0+\alpha A_0^{1/2}H A_0^{1/2}$
with $H=\begin{psmallmatrix}0&K/4\\K^*/4&0\end{psmallmatrix}$,
and $\rho_\alpha=P_{\alpha^2}\otimes B$. The norm of $H$ is at most
$\pi/4<1$. Its diagonal retained blocks vanish and its off-diagonal
blocks have zero diagonal environmental entries. Thus both specified
partial traces and the relative $\alpha$ bound hold exactly.

At each fixed $n$, set $R_\alpha=P_{\alpha^2}\otimes B$. The
square-root Sylvester derivative gives

```math
\begin{aligned}
R_\alpha^{-1/2}Y_\alpha R_\alpha^{-1/2}
 &=I+\alpha
 \begin{pmatrix}0&D_n\\D_n^*&0\end{pmatrix}+O_n(\alpha^2),\\
(D_n)_{ij}&=\frac{c_{ij}}{4(i-j)},\qquad
c_{ij}=\frac{\tfrac12\,4^i+4\cdot4^j}{2\cdot4^i+4^j}\quad(i\ne j),\qquad
(D_n)_{ii}=0 .
\end{aligned}
```

Indeed the return derivative uses $T_0=\operatorname{diag}(1/4,4)$.
The relative normalization introduces the factor
$\sqrt{q_0q_1/(p_0p_1)}=1$. The retained displacement $e=\alpha^2$
first enters at second order. For $i-j=d>0$ put $r=4^d$. Then

```math
c_{ji}-c_{ij}
 =\frac{15}{4}\left(\frac{r}{r+2}-\frac{1}{2r+1}\right)
 \ge \frac{25}{12}.
```

Testing $D_n$ on the normalized all-ones vector and pairing the two
orders of each off-diagonal entry gives

```math
\|D_n\|\ge\frac{25}{48}\sum_{d=1}^{n-1}\frac{n-d}{nd}
        =\frac{25}{48}\left(\sum_{k=1}^n\frac1k-1\right).
```

This grows without bound. The first derivative of the relative return
has minimum eigenvalue $-\|D_n\|$. For any prescribed $L$, fix $n$
with $\|D_n\|>L$ and then take $\alpha$ to zero. The derivative
contradicts the claimed relative lower bound. $\square$

## 追加锚（本行以下为增补区）
