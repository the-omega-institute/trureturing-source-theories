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

## 1056. Joint balanced ordinary Petz recovery at a pure-reference scale

This append-only section continues Continuation XVII, §§1050–1054, and
Continuation XVIII, §1055, at Theory commit
`a4e737ee70cc697a5e20bc185ddd421b4e92675c`.
Traces are physical, logarithms natural, fidelity is root fidelity
$\mathrm F(\eta,\xi)=\|\sqrt\eta\sqrt\xi\|_1$, and the trace norm is unhalved.
Here $D(\eta\Vert\xi)=\operatorname{Tr}\eta(\log\eta-\log\xi)$.
Write $L_AZ=AZ$, $R_AZ=ZA$, $\langle U,V\rangle=\operatorname{Tr}U^*V$,
and $\mathcal N_A(Z)^2=\langle Z,(L_A+R_A)^{-1}Z\rangle$.
For $q=1-p>p>0$ put $Q=\operatorname{diag}(q,p)$,
$C=\begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}$ and $P_e=Q+eC$, with real $e$.
The exact balanced transverse optimum of Theorem 1053.2 is

```math
\begin{gathered}
\delta=q-p,\quad a=2\sqrt{pq},\quad
\mu=a^2\frac{\operatorname{atanh}\delta}{\delta},\quad
\nu=\frac{a^2}{2}(1+\mu),\qquad
K_*(p)=\frac12\left(1+\frac{(a-\mu)^2}{\nu-\mu^2}\right),\\
4K_*(p)<6,\qquad 6-4K_*(p)\sim8\sqrt p\log(1/p).
\tag{1056.1}
\end{gathered}
```

**Theorem 1056.1 (Absolute joint finite bound).** There are absolute
$p_0,c,M>0$ such that, for $0<p\le p_0$, $0<|e|\le c\sqrt p$ and
$0\le\alpha\le c$, the following holds on every finite environment $E$.
Let $B$ be any faithful density and let densities $\rho,\sigma$ satisfy

```math
\begin{gathered}
\operatorname{Tr}_E\rho=P_e,\quad \operatorname{Tr}_E\sigma=Q,\\
-\alpha(P_e\otimes B)\le\rho-P_e\otimes B\le\alpha(P_e\otimes B),\qquad
-\alpha(Q\otimes B)\le\sigma-Q\otimes B\le\alpha(Q\otimes B).
\tag{1056.2}
\end{gathered}
```

All three states $P_e,\rho,\sigma$ are faithful. Define the actual ordinary return,
true loss, and product-center loss Hessian by

```math
\begin{gathered}
Y=\sqrt\sigma\,(Q^{-1/2}P_eQ^{-1/2}\otimes I_E)\sqrt\sigma,\qquad
\Delta=D(\rho\Vert\sigma)-D(P_e\Vert Q),\\
B'=\operatorname{Tr}_R\sigma,\quad A_0=Q\otimes B',\quad R_0=P_e\otimes B',
\quad X=\rho-R_0,\quad W=\sigma-A_0,\quad \beta=\frac{2\alpha}{1-\alpha},\\
K_t=(L_Q+tR_{P_e})^{-1}P_e,\quad
\mathcal E_t=(I-tK_t)X-WK_t,\quad
H=2\int_0^\infty\langle\mathcal E_t,(L_{A_0}+tR_{R_0})^{-1}\mathcal E_t\rangle\,dt.
\tag{1056.3}
\end{gathered}
```

Here $R$ denotes the retained qubit. Retained matrices in joint formulas are lifted by $I_E$.
Then

```math
\begin{gathered}
\frac{H}{2(1+\beta)}\le\Delta\le\frac{H}{2(1-\beta)},\\
-2\log\mathrm F(\rho,Y)\le
 [K_*(p)+M(|e|/\sqrt p+\alpha)]\Delta,\\
\|\rho-Y\|_1^2\le4[K_*(p)+M(|e|/\sqrt p+\alpha)]\Delta.
\tag{1056.4}
\end{gathered}
```

These constants have no environmental dimension, eigenvalue, or contrast dependence;
there is no condition on the rate of $\Delta$. Zero loss gives exact return.
Along $p\downarrow0$, $e=o(\sqrt p)$, $\alpha\to0$, the limsup of the
positive-loss fidelity score is at most $3/2$, and that of the squared full trace
score is at most $6$. Both constants are attained on physical two-dimensional
environments, even under any prescribed strictly positive upper radii for $|e|$ and $\alpha$.

*Proof.* Recentring gives $(1-\alpha)B\le B'\le(1+\alpha)B$ and
$-\beta R_0\le X\le\beta R_0$, $-\beta A_0\le W\le\beta A_0$.
Also $\operatorname{Tr}_R W=0$ and $\operatorname{Tr}_E X=\operatorname{Tr}_E W=0$;
no condition is imposed on $\operatorname{Tr}_R X$.
The exact finite loss comparison of Proposition 1046.1, as in (1054.3),
gives the first line of (1056.4). We prove the estimates below with absolute
constants, shrinking $p_0,c$ finitely many times.

*The exact all-ratio Hessian comparison.* For a positive matrix $A$ and
a Hermitian $D$ with $R_0=A+eD>0$, put $M_A(u)=uL_A+(1-u)R_A$ and
$F_e(u)=(M_A(u)+eM_D(u))^{-1}$. The logarithmic derivative
$\Omega_A=D\log_A$ equals $\int_0^1F_0(u)\,du$ by scalar divided
differences in an eigenbasis of $A$. The Hessian of $D(R_0\Vert A)$
in the Hermitian pair of directions $(X,W)$ is

$$
 \langle X,\Omega_{R_0}X\rangle
 -2\operatorname{Re}\langle X,\Omega_A W\rangle
 +\langle W,\Omega_A W\rangle-e\langle W,\Omega'_A[D]W\rangle.
$$

This follows by differentiating the Bregman expression
$\operatorname{Tr}(R_0\log R_0)-\operatorname{Tr}(A\log A)
-\operatorname{Tr}[(\log A+I)(R_0-A)]$, using symmetry of its scalar
generator's third derivative in the last term. Take
$J=X-W$ and $z=eW$. Resolvent subtraction gives
$F_e-F_0=-eF_eM_DF_0$ and
$F_e-F_0+eF_0M_DF_0=e^2 F_0M_DF_eM_DF_0$ at each $u$.
Substitution completes the square exactly as

$$
 H_e(J,z)=\int_0^1\langle J-M_DF_0z,F_e(J-M_DF_0z)\rangle\,du.
 \tag{1056.5}
$$

Apply this with $A=A_0$ and $D=C\otimes B'$. This is the same physical
loss Hessian as in (1056.3), since both retained marginals are fixed.
For $h=|e|/\sqrt{pq}<1$, we have $(1-h)A_0\le R_0\le(1+h)A_0$.
Thus

$$
 (1+h)^{-1}H_0(J,z)\le H_e(J,z)\le(1-h)^{-1}H_0(J,z).
 \tag{1056.6}
$$

The identity also holds on every physical adjoint pair of environmental
links by restricting the Hermitian directions in (1056.5). Their two
complex blocks are precisely the two orientations of (1050.10).
In the coordinates $J=X-W,z=eW$ the tangent return difference is
$J-(L_zTS_0+S_0TL_z)$, with $S_0=\sqrt{A_0}$,
$T=Q^{-1/2}CQ^{-1/2}\otimes I_E$, and
$L_z=(L_{S_0}+R_{S_0})^{-1}z$. Its weighted square at $R_0$ satisfies
the same comparison with the weight at $A_0$ by inverse order.
The zero forms are the extended balanced forms of §§1051–1053.
Consequently $K(P_e,Q)\le a_h K_*(p)$, where $a_h=(1+h)/(1-h)$.

*Uniform coercivity for the square-root derivative.* Consider one
adjoint link with normalized environmental eigenvalues $(r,1)$,
$r\le1$. Write $z=\begin{psmallmatrix}d&a\\ b&-d\end{psmallmatrix}$ and
$U_r=(\sqrt r L_{\sqrt Q}+R_{\sqrt Q})^{-1}z$. Use the combined
baseline integral (1053.2) in the equivalent coordinates $(J,z)$.
Here its residual is $J-uT_uz-(1-u)zT_u$, with
$(T_u)_{01}=1/d_{01}$, $(T_u)_{10}=1/d_{10}$,
$d_{ij}=q_i(1-u)+q_j u$, and diagonal entries zero.
Each denominator is at most its value at $r=1$ and hence at most
one. In entry $00$, projection away from constants in unweighted
$L^2[0,1]$ gives a centered Gram for $u/d_{01}$ and $(1-u)/d_{10}$
which, multiplied by $p$, tends to the identity. Indeed their
squared moments have leading value $1/p$ by scaling at opposite
endpoints, their product is bounded by $(q-p)^{-2}$, and their means
are $O(\log(1/p))$. This gives $|b|^2\le CpH_{0,r}$.

On $0\le u\le p$, the denominator of entry $10$ is at most $2p$ and
its only varying term is proportional to $d(1-2u)/d_{10}$. Its
centered unweighted squared norm is at least $c|d|^2/p$, because after
$u=ps$ the rescaled function converges uniformly to $(1+s)^{-1}$.
Therefore $|d|^2\le Cp^2H_{0,r}$. On the same interval, the denominator
of entry $00$ is at most $r+p$. The centered unweighted norm of
$(1-u)/d_{10}$ is at least $c/\sqrt p$ by the same scaling. The other
term $b u/d_{01}$ has unweighted norm at most $Cp^{3/2}|b|$ there.
Projecting away the constant $J_{00}$ and using the triangle
inequality now gives $|a|^2\le Cp(r+p)H_{0,r}$. All constants are absolute.
The squared denominators of $U_r$ in positions $00,01,10,11$ are
bounded below respectively by $q,q(r+p),q,p$. Thus

$$
 \|U_r\|_2^2\le CpH_{0,r}.
 \tag{1056.7}
$$

Exchange the link positions and take adjoints for $r>1$. For actual
environmental weights $a_i\le a_j$ the pair cost is
$H_{e,r}/a_j$ and its two contributions to the squared
Hilbert–Schmidt derivative norm sum to $2\|U_r\|_2^2/a_j$. A diagonal
environmental term is half of its equal-weight paired embedding.
Summing (1056.6)–(1056.7) gives the full bound
$|e|\|L\|_2\le C\sqrt{p(1+h)H}$ for
$L=(L_{S_0}+R_{S_0})^{-1}W$.

Write $S_0=\sqrt{A_0}$, $G=\sqrt\sigma-S_0$, $R=G-L$,
$T=Q^{-1/2}CQ^{-1/2}\otimes I_E$, so $\|T\|=1/\sqrt{pq}$.
The general positive root defect (1054.6) gives $-R\ge0$ and
$\|R\|_2\le\beta\|L\|_2/[2(1-\beta)]$.
The exact return expansion is $Y=R_0+W+e(LTS_0+S_0TL)+E$,
where $E=e(RTS_0+S_0TR+GTG)$.
Direct entries give $\mathcal N_{A_0}(ZS_0),\mathcal N_{A_0}(S_0Z)\le\|Z\|_2$.
For $\mathcal S=(L_{S_0}+R_{S_0})^{-1}$, squaring gives
$\mathcal S(G^2)=-R$, whence positivity gives
$\pm\mathcal S(GTG)\le\|T\|(-R)$ and
$\|\mathcal S(GTG)\|_2\le\|T\|\|R\|_2$.
Here $-Z\le U\le Z$ implies $\operatorname{Tr}U^2\le\operatorname{Tr}Z^2$;
also $\mathcal N_{A_0}(U)\le\sqrt2\|\mathcal S(U)\|_2$.
Since $R_0\ge(1-h)A_0$, this proves

```math
\mathcal N_{R_0}(E)\le C\beta\sqrt H=\eta\sqrt H,\qquad
\mathcal N_{R_0}(Y-\rho)\le[\sqrt{K(P_e,Q)}+\eta]\sqrt H.
\tag{1056.12}
```

The tangent term in the latter inequality is exactly the paired numerator above.
To retain its sharp normalization, put $m=(1-\beta)(1-h)/(1+h)$.
Both $\rho$ and $Y$ dominate $mR_0$ because
$Y=\sqrt\sigma(I+eT)\sqrt\sigma\ge(1-h)\sigma$.
On $A_s=(1-s)\rho+sY$, the amplitude equation
$\dot Z_s=(L_{A_s}+R_{A_s})^{-1}(Y-\rho)Z_s$, $Z_0=\sqrt\rho$,
has $Z_sZ_s^*=A_s$ and squared speed $\mathcal N_{A_s}(Y-\rho)^2/2$.
Inverse order and the amplitude variational identity imply
$2(1-\mathrm F)\le\mathcal N_{R_0}(Y-\rho)^2/(2m)$.
Joint concavity on the common density component gives $\mathrm F\ge m$.
Using $-\log f\le(1-f)/f$ gives the exact finite estimate

```math
-2\log\mathrm F(\rho,Y)\le
\frac{1+\beta}{m^2}[\sqrt{K(P_e,Q)}+\eta]^2\Delta
\le[K_*(p)+C(|e|/\sqrt p+\alpha)]\Delta.
\tag{1056.13}
```

All small quantities are bounded absolutely on the stated region.
No step divided by $H$ or $\Delta$. If $\Delta=0$, the weighted bound gives $\rho=Y$. Finally
$\|\rho-Y\|_1^2\le4(1-\mathrm F^2)\le4[-2\log\mathrm F]$ proves the trace bound.

For sharpness fix each small $p$ and take the real optimizing direction
$(V,z)$ of §1052, where $V$ is diagonal and $z=\omega C$.
The physical states of §1051.3 have diagonal environment products
$P_e\otimes I_2/2,Q\otimes I_2/2$ and respective $01$ links
$b[zQ^{-1}P_e+eV]/2,bz/2$, with adjoints at $10$.
They are faithful for small $e,b$, have the exact marginals, and satisfy
(1056.2) with $\alpha=O_p(|b|)$. At each fixed $p$, as nonzero $(e,b)\to(0,0)$,
$\Delta=e^2b^2[H_p/4+o_p(1)]$, $H_p>0$,
the fidelity score tends to $K_*(p)$ and the full trace score to $4K_*(p)$.
Given any positive upper radii $E(p),A(p)$ and $p_j\downarrow0$, choose
$e_j,b_j$ small enough that $|e_j|\le\min(E(p_j),\sqrt{p_j}/j)$,
$\alpha_j\le\min(A(p_j),1/j)$, $0<\Delta_j<1/j$,
and both score errors are below $1/j$. This is a diagonal selection,
not a uniform fixed-$p$ Taylor remainder. Equation (1056.1) proves both joint sharp limits. $\square$

**Corollary 1056.2 (Sharp physical product-fidelity window).** For every
sequence in Theorem 1056.1 with $p_j\downarrow0$, $e_j=o(\sqrt{p_j})$,
$\alpha_j\to0$ and integers $N_j\ge1$ satisfying
$N_j\Delta_j\to\lambda\in[0,\infty)$,

```math
\liminf_j\mathrm F(\rho_j^{\otimes N_j},Y_j^{\otimes N_j})
\ge\exp(-3\lambda/4).
\tag{1056.14}
```

This is attained for every finite $\lambda\ge0$ by the preceding physical
dimension-two family. Indeed multiplicativity gives the bound directly from
(1056.4). For the selected positive-loss witnesses let
$s_j=(-2\log\mathrm F(\rho_j,Y_j))/\Delta_j\to3/2$.
For $\lambda>0$ set $N_j=\lceil\lambda/\Delta_j\rceil$; then
$\lambda\le N_j\Delta_j<\lambda+\Delta_j$ and the actual product fidelity is
$\exp[-s_jN_j\Delta_j/2]\to\exp(-3\lambda/4)$.
For $\lambda=0$ take $N_j=\lceil\Delta_j^{-1/2}\rceil$ instead.
Thus integer rounding and joint selection suffice without a uniform expansion in $N$.
$\square$

**Corollary 1056.3 (An attained collective risk under joint collapse).**
For every $\lambda>0$ there is a sequence of the equal-weight
two-position experiments, indexed by all sufficiently large integers $N$,
with $p_N\to0$, $|e_N|/\sqrt{p_N}+\alpha_N\to0$ and $N\Delta_N\to\lambda$.
The product root fidelity tends to $\exp(-3\lambda/4)$. The optimal
equal-prior error for the actual source and returned product states
tends to $\Phi(-\sqrt{3\lambda/2})$, where $\Phi$ is the standard
normal distribution function. A four-outcome projective measurement
on each copy followed by the classical likelihood test attains the
same limit on this family.

*Proof.* Fix a sufficiently small $p>0$ and take a real optimizing
direction from §§1052–1053. Its scaled reference link is a multiple
of $C$ and its source difference link is diagonal. The source links
in the physical realization of §1051.3 are Hermitian because the
remaining term $CQ^{-1}C$ is real diagonal. The actual source,
reference and returned state are therefore block diagonal in the
eigenbasis of the environmental Pauli matrix $S_x$. Write $b$
for the physical link amplitude and $h=eb$. The analytic physical
expansions of §1051.3 give a real diagonal retained matrix $D_p$ and
$H_p>0$ such that

```math
\rho-Y=\frac{h}{2}D_p\otimes S_x+o_p(h),\qquad
\Delta=\frac{h^2}{4}H_p+o_p(h^2),\qquad
\sum_i\frac{(D_p)_{ii}^2}{q_i}=K_*(p)H_p.
```

For this fixed $p$ set $e=b=(4\lambda/(N H_p))^{1/4}$. In each
environmental block measure in the retained eigenbasis of the actual
return. These bases tend to the eigenbasis of $Q$, since the two
retained eigenvalues are distinct. The associated dephasing fixes
$Y$ and changes $\rho$ by $o_p(h)$ in Hilbert–Schmidt norm, by the
diagonal form of the leading difference. At fixed $p$ the four
eigenvalues stay bounded below for all large $N$. The square-root
Sylvester estimate and the overlap of canonical amplitudes
therefore give root fidelity $1-o_p(h^2)$ between $\rho$ and its
dephased state. By multiplicativity and the fidelity-to-trace
inequality the corresponding product states differ by $o_p(1)$ in
trace norm, since $Nh^2=4\lambda/H_p$. Thus the measurement loses
$o_p(1)$ in optimal testing risk.

Under the returned state the four outcome probabilities tend to
$q_i/2$ at both signs. Under the source their increments are
$\pm h(D_p)_{ii}/2+o_p(h)$. The increments sum to zero exactly.
The log likelihood for $N$ copies has limiting means $-\mathcal I_p/2$
and $\mathcal I_p/2$ under the return and source, and variance
$\mathcal I_p=4\lambda K_*(p)$ under either label. This follows by
expanding $\log(1+x)$ through order two with the relative probability
increments. The sum of third absolute centered moments is
$O_p(N|h|^3)=o_p(1)$. The triangular-array central limit theorem
at the zero threshold thus gives the fixed-$p$ limit
$\Phi(-\sqrt{\lambda K_*(p)})$, by the same physical measurement
argument as §1051.4.

Choose $p_k\downarrow0$ in the range of §1053.2 and increasing
thresholds $N_k$ such that for the fixed-$p_k$ experiment treated above
and every $N\ge N_k$, the two parameter errors and $|N\Delta-\lambda|$
are at most $1/k$, and its fidelity and risks are within $1/k$ of
their fixed-$p_k$ limits. For $N_k\le N<N_{k+1}$ use the corresponding
row at $p_k$. Then $K_*(p_k)\to3/2$, giving all the limits. $\square$

**Proposition 1056.4 (Fixed-fraction obstruction to convergence of the forms).**
Fix $0<c_0<1$ and let $e=c_0\sqrt{pq}$. On an equal-weight physical two-position link set $z=0$ and $J=E_{11}$ in the minority retained basis. Then both $H_{e,1}/H_{0,1}$ and $B_{e,1}/B_{0,1}$ tend to $(1-c_0^2)^{-1}$ as $p\downarrow0$.

*Proof.* The minority eigenvalue of $P_e$ is $(1-c_0^2)p(1+o(1))$, by the determinant and unit trace. Its eigenvector tends to the minority vector of $Q$ and its opposite overlap is $O(\sqrt p)$. In the spectral sums for the logarithmic divided difference and inverse Sylvester form on $E_{11}$, the minority diagonal term therefore supplies the full leading value in each case. Mixed weights are $O(\log(1/p))$ for the logarithmic divided difference, and bounded for the Sylvester inverse. At $e=0$ the corresponding eigenvalue is $p$. The same ratios hold for the physical pair because each orientation contributes equally. $\square$

## 追加锚（本行以下为增补区）

## 1057. Fixed-fraction boundary law for the physical ordinary return

This section uses Continuation XVII, §§1050–1054, and
Continuation XVIII, §§1055–1056, at the fixed Theory revision
`22967a32c7237606910e58d86f7d4eba12d104c0`. Traces are physical, logarithms
natural, fidelity is root fidelity, and the trace norm is unhalved.
Write $L_A Z=AZ$, $R_A Z=ZA$, and $\mathcal N_A(Z)^2=\langle Z,(L_A+R_A)^{-1}Z\rangle$.

**Theorem 1057.1 (Sharp finite trace law and compact-ratio fidelity law).**
Put $q=1-p>p>0$, $Q=\operatorname{diag}(q,p)$, $C=\begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}$, and $P=P_e=Q+eC$, where $e=h\sqrt{pq}$ and $0<h<1$.

```math
 k=1-h^2,\qquad A_h=\frac{-\log(1-h^2)}{h^2},\qquad
 C_h=\frac12+\frac1{A_h}.                                      \tag{1057.1}
```

Let E be any finite-dimensional environment, B any faithful density, and
let densities rho,sigma have retained marginals P,Q and satisfy the
faithful relative chart

```math
 -\alpha(P\otimes B)\le\rho-P\otimes B\le\alpha(P\otimes B),\qquad
 -\alpha(Q\otimes B)\le\sigma-Q\otimes B\le\alpha(Q\otimes B),
 \qquad 0\le\alpha<1.                                        \tag{1057.2}
```

Set Y=sqrt(sigma)(Q^(-1/2) P Q^(-1/2) tensor I)sqrt(sigma) and
Delta=D(rho||sigma)-D(P||Q). For p_n down to zero, h_n to h_0 in (0,1),
and alpha_n to zero, with no restrictions on the finite dimensions or
environmental eigenvalue ratios,

```math
 \limsup_{n:\Delta_n>0}\frac{\|\rho_n-Y_n\|_1^2}{\Delta_n}
 \le 4C_{h_0}=2+\frac4{A_{h_0}}<6.                            \tag{1057.3}
```

The constant is attained with a physical two-dimensional environment
B=I_2/2. More precisely, for every compact K contained in (0,1), there
are a modulus eps_K(p) tending to zero and a constant c_K such that,
uniformly for h in K, all environments and sufficiently small alpha,
the quotient in (1057.3) is at most
4C_h+eps_K(p)+c_K alpha. The statement requires positive loss only when
forming a quotient; zero loss gives rho=Y.

If, additionally, every eigenvalue ratio of B'=Tr_R sigma belongs to
[eta,eta^(-1)] for some fixed eta>0, then

```math
 \frac{-2\log F(\rho,Y)}{\Delta}
 \le C_h+\varepsilon_{K,\eta}(p)+c_K\alpha,\qquad \Delta>0,
 \quad\varepsilon_{K,\eta}(p)\longrightarrow0.                \tag{1057.4}
```

Its common compact-ratio coefficient C_h is sharp at equal weights.
Conjugating by the retained unitary $\operatorname{diag}(1,-1)$ reduces negative $e$ to the displayed convention.

*Proof.* We give the link calculation, all escape cases, the physical
trace aggregation, and the finite transfer.

*Centers, orientation, and normalization.* Recenter exactly as in §1056:

```math
 B'=\operatorname{Tr}_R\sigma,\quad A_0=Q\otimes B',\quad R_0=P\otimes B',
 X=\rho-R_0,\quad W=\sigma-A_0,\quad J=X-W,\quad z=eW,
 \qquad\beta=2\alpha/(1-\alpha).
```

Then the relative radii about A_0,R_0 are at most beta,
Tr_R W=0, and Tr_E X=Tr_E W=0. There is no constraint Tr_R X=0.
The genuine product-center loss Hessian H of (1056.3) obeys

```math
 \frac{H}{2(1+\beta)}\le\Delta\le\frac{H}{2(1-\beta)}.         \tag{1057.5}
```

In particular a displacement t has Delta_t=t^2 H/2+o(t^2).
These facts hold for every h<1: their proof uses positivity and relative
comparison, not the small absolute h restriction used for (1056.4).

For one environmental link with normalized eigenvalues (r,1), put
v=1-u and use the forward orientation (row eigenvalue r, column 1).
The adjoint link has the reversed orientation. The exact square (1056.5),
adjunction and u<->v combine the two physical orientations into

```math
 \mathcal H_{e,r}:=H_{e,r}/2
   =\int_0^1\sum_{i,j=0}^1
       \frac{|Z'_{ij}(u)|^2}{r\lambda_i v+\lambda_j u}\,du,
 \quad Z=J-(rvL_C+uR_C)(rvL_Q+uR_Q)^{-1}z,\quad Z'=O^*ZO,
 \mathcal B_{e,r}:=B_{e,r}/2
   =\sum_{i,j=0}^1\frac{|D'_{ij}|^2}{r\lambda_i+\lambda_j},
 \quad U=(\sqrt r L_{\sqrt Q}+R_{\sqrt Q})^{-1}z,
 \quad D=J-UQ^{-1/2}C-\sqrt r\,CQ^{-1/2}U,\quad D'=O^*DO.
                                                                    \tag{1057.6}
```

Here O has the ordered high,low eigenvectors of P as columns. In the
global problem B_{e,r} is the contribution to N_{R_0}(D_tan)^2, where
D_tan is the derivative of rho-Y; thus the quotient B_{e,r}/H_{e,r}
is the fidelity coefficient, with no extra factor two. In particular,
2(1-F_t)=t^2 N_{R_0}(D_tan)^2/2+o(t^2).
Reciprocal adjunction gives H_{e,1/r}(J^*,z^*)=rH_{e,r}(J,z) and the
same identity for B. Consequently we may orient r<=1 in escape arguments.

The determinants and small eigenvalue are explicitly

```math
 \det Q=pq,\quad \det P=pq-e^2=kpq>0,\quad
 \lambda_{0,1}=\frac{1\pm\sqrt{(q-p)^2+4h^2pq}}2,
 \quad\lambda_1=kpq/\lambda_0=kp(1+O_K(p)),\quad\lambda_0=1-O_K(p),
 O=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix},
 \quad\tan(2\theta)=2e/(q-p),\quad\sin\theta/\sqrt p\longrightarrow h.
                                                                    \tag{1057.7}
```

Every inverse in (1057.6) is therefore legitimate. For clarity, writing
D_uv=rv+u, D_01=rqv+pu and D_10=rpv+qu, the four eigenvalues of
rvL_Q+uR_Q are qD_uv,D_01,D_10,pD_uv; its determinant is
pq D_uv^2 D_01 D_10. The determinant for P is
lambda_0 lambda_1 D_uv^2(r lambda_0 v+lambda_1 u)
(r lambda_1 v+lambda_0 u). The root Sylvester determinant is
(1+sqrt(r))^2 sqrt(pq)(sqrt(rq)+sqrt(p))(sqrt(rp)+sqrt(q)).
All endpoint integrals below are understood by their one-sided limits.

We use two baseline consequences already proved in §§1053 and 1056:

```math
 H_{0,r}\le(1+h)H_{e,r},\quad
 \mathcal B_{e,r}\le(1-h)^{-1}\mathcal B_{0,r},\quad
 B_{0,r}\le K_*(p)H_{0,r},\qquad \sup_{p\ {
m small}}K_*(p)<\infty.
                                                                    \tag{1057.8}
```

The first two are inverse order, using (1-h)Q<=P<=(1+h)Q. The baseline
H_{0,r} is exactly the integrated form (1053.2) in J=M+S(z) coordinates;
the two pointwise residual representations need not coincide. Both
are obtained by differentiating the same physical Hessian, or by
expanding the square and integrating the divided differences. This
identification is also the one used in (1056.6)–(1056.7).

Normalize mathcal H_{e,r}=1 when extracting subsequences. With s=sqrt(p),
the short-window coercivity (1056.7), in the orientation of (1057.6), gives

```math
 z=\begin{pmatrix}pd&a_*\\b_*&-pd\end{pmatrix},\qquad
 |d|\le c_K,\quad |a_*|\le c_K\sqrt{p(r+p)},\quad |b_*|\le c_Ks.
                                                                    \tag{1057.9}
```

The trace constraint on z follows from Tr_R W=0. The constants in this
proof are uniform for h in K. Without normalization, multiply these
bounds by sqrt(mathcal H_{e,r}). A useful exact residual in Q coordinates is

```math
 Z_{00}=x-u a_*/D_{01}-rv b_*/D_{10},\qquad
 Z_{11}=J_{11}-rv a_*/D_{01}-u b_*/D_{10},
 Z_{01}=j_*+d\frac{rv-up/q}{D_{uv}},\qquad
 Z_{10}=l_*+d\frac{u-rvp/q}{D_{uv}},\quad
 x=J_{00},\ j_*=J_{01},\ l_*=J_{10}.                           \tag{1057.10}
```

*Positive compact ratios.* Suppose r tends to r_0 in (0,infinity).
Middle-interval coercivity and (1057.9) allow a subsequence with
a_*/s->a, b_*/s->b, J_11/s->y, x->x, and d->d, all bounded.
The mixed baseline residual near v=0 is j_*+O_K(|d|(v+p)), and near
u=0 is l_*+O_K(|d|(u+p)). Their weights have logarithmically divergent
mass, whereas those remainders have bounded weighted square. Hence
j_*,l_*->0. On every closed interior interval, (1057.7)–(1057.10) give

```math
 Z'_{00}\to x,\quad Z'_{11}/s\to w:=y-a-b-hd,\quad
 Z'_{01}\to d\frac{rv}{rv+u},\quad Z'_{10}\to d\frac{u}{rv+u}.
```

The sum of the mixed bulk costs is exactly |d|^2/(rv+u).
Put J_r=int_0^1 du/(rv+u)=log(r)/(r-1), with J_1=1. At u=pt,

```math
 sZ'_{00}\to-\frac{rb}{r+t},\quad Z'_{10}\to\frac{hrb}{r+t},
 \quad r\lambda_0 v+\lambda_0u\to r,\quad
 (r\lambda_1v+\lambda_0u)/p\to rk+t.
```

At v=pt the corresponding limits are
sZ'_{00}->-a/(1+rt), Z'_{01}->ha/(1+rt), with denominators tending to
1 and, after division by p, k+rt. Integrate disjoint windows of length
pL and a closed interior interval, then take p->0, L->infinity, and
exhaust the interior. Positivity and Fatou give the full liminf

```math
 \liminf\mathcal H_{e,r}\ge
 J_r\bigl(|x|^2+|w|^2/k+|d|^2\bigr)
       +A_h\bigl(|b|^2+|a|^2/r\bigr),
 I(k)=\int_0^\infty\frac{dt}{(1+t)^2(k+t)}
      =\frac{-\log k-(1-k)}{(1-k)^2},\qquad 1+h^2 I(k)=A_h.
                                                                    \tag{1057.11}
```

Thus the high diagonal endpoint costs are |b|^2,|a|^2/r, and their
rotation-induced mixed costs are h^2 I(k) times those same quantities.
The exact U entries in (1057.6) give, with all low weights included,

```math
 \mathcal B_{e,r}\longrightarrow
 \frac{|x-a/\sqrt r-\sqrt r b|^2}{1+r}
 +\frac{|w|^2}{k(1+r)}+\frac{2|d|^2}{(1+\sqrt r)^2}.          \tag{1057.12}
```

The high scalar block is bounded by
[1/((1+r)J_r)+1/A_h] times its block in (1057.11), by weighted
Cauchy–Schwarz. The low scalar block has quotient 1/((1+r)J_r),
and the d block has quotient 2/((1+sqrt(r))^2 J_r). The logarithmic
mean inequalities

```math
 J_r^{-1}\le(1+r)/2,\qquad
 J_r^{-1}\le(1+\sqrt r)^2/4
```

bound the last two by 1/2 and the first by C_h. These follow from
log x>=2(x-1)/(x+1) at x>=1 and reciprocity. In particular the d
block must be retained: the high-block expression alone need not
bound the full fixed-unequal-r profile. Sequential compactness proves
the uniform compact-ratio upper bound C_h+o_{K,eta}(1). We assert
sharpness here at r=1, where the high block gives C_h.

For the matching calculation take fixed x,a,b, d=j_*=l_*=0 and
J_11=s(a+b). In Q coordinates Z is diagonal:

```math
 Z_{00}=x-A_p-B_p,\quad A_p=sa\,u/D_{01},\quad B_p=sb\,rv/D_{10},
 Z_{11}=s\{a+b-a\,rv/D_{01}-b\,u/D_{10}\}.                   \tag{1057.13}
```

For compact r, D_01 is comparable to v+p and D_10 to u+p.
The L^2 norms of A_p,B_p are bounded, their L^1 norms are
O_K(s log(1/p)), and |A_p B_p|=O_K(p). Also Z_11/s is bounded and
converges to zero in L^2. Rotation changes Z_00 by O_K(p) in L^2,
and Z'_11/s still tends to zero in L^2. Hence the diagonal costs
converge to J_r|x|^2+|b|^2+|a|^2/r. For the 01 mixed cost the
constant part costs O_K(p log(1/p)); the B_p endpoint costs at most
c_K p^2 int_0^1 v/(p+u)^2 du=O_K(p). The A_p endpoint, after v=pt,
converges to h^2|a|^2 I(k)/r, dominated by c_K/(1+t)^3. Reverse
u,v and a,b for the 10 cost, obtaining h^2|b|^2 I(k). All other
cross terms vanish by Cauchy–Schwarz. This proves equality in
(1057.11) for this family, rather than just a lower semicontinuity bound.
At r=1 choose

```math
 x=1,\qquad a=b=-1/A_h,\qquad y=a+b=-2/A_h.                  \tag{1057.14}
```

Then mathcal H_{e,1}->L:=1+2/A_h, mathcal B_{e,1}->L^2/2, and
D->diag(L,0) in ordinary matrix norm. In particular its trace norm
tends to L; weighted mixed entries have already been accounted for.

*Escaping ratios: discarded entries.* Orient r->0. The baseline
Bures bound in (1057.8) implies
D_00=O_K(1), D_01=O_K(sqrt(r+p)), D_11=O_K(s).
From the root denominators in (1057.6), J_11=O_K(s), and then
Z_11=O_K(s) uniformly in u by (1057.9)–(1057.10).
In baseline entry 10, the function
f_d=(u-rvp/q)/(rv+u) is at most 1/4 on [2rp,r/8] and at least
3/4 on [8r,1/4], for all sufficiently small p,r. Its inverse Q weight
is comparable to 1/u on both windows. The masses are comparable to
L_1=log(1/p) and L_2=log(1/r). Minimizing over the constant l_* gives
energy at least c|d|^2 L_1 L_2/(L_1+L_2), so d->0. Since f_d is
uniformly bounded and the total mixed weight diverges, l_*->0 as well.
The exact root formulas now give D_10->0. Rotation by O_K(s) changes
no conclusion: all three raw entries of D' other than 00 tend to zero.
The variables x,j_*,l_*,J_11 and D are bounded by the same estimates.

If r>=c_0 p, one also has x->0. On u<=1/2 the a_* term in Z_00 is
O_{K,c_0}(u), while the b_* term has bounded square in the high weight:

```math
 \int_0^{1/2}\frac{p r^2\,du}{(rp+u)^2(r+u)}
 \le p r\int_0^{1/2}\frac{du}{(rp+u)^2}\le1.                 \tag{1057.15}
```

The constant x is therefore bounded in the same norm by a fixed
constant. Its weight has mass comparable to log(1/r), which diverges.
This proves x->0. There are precisely three subsequential cases.

*Case r/p->0.* This case is controlled by the existing *full* baseline
tails of §1053, not by a compact-r approximation. In (1053.4) its
diagonal-sector covariance satisfies
Sigma_00 >= c log(p/r)log(1/p)/(log(p/r)+log(1/p)) -> infinity,
Sigma_11~p, and Sigma_01=o(sqrt(p Sigma_00)); thus
det Sigma=(1+o(1))p Sigma_00>0. The first centered evaluation is
bounded, the second is o(sqrt(p)), and J_r->infinity, so K_d(p,r)->0.
In (1053.5), both 1/(e_i I_i) tend to zero. Its centered variance
mathcal V diverges by the two windows specified in §1053, and
sum_i (A_i-m_i)^2/e_i stays bounded, so its rank-one term tends to
zero as well. Thus K_o(p,r)->0 and the *full* K_*(p,r)->0. By
(1057.8), B_{e,r}/H_{e,r} <= ((1+h)/(1-h))K_*(p,r)->0.
This includes every relative rate with r/p->0 and proves more than
the required high-entry estimate in this case.

*Case r/p->infinity, r->0.* Extract a_*/sqrt(pr)->a. On
v in [p/r,1/2] the 01 baseline weight has mass comparable to
log(r/p)/r, while
|Z_01-j_*| <= c_K |d|(rv+p) has bounded weighted square.
It follows that j_*/sqrt(r)->0. Set v=(p/r)t. On each compact t interval,

```math
 \sqrt{p/r}\,Z'_{00}\to-\frac a{1+t},\quad
 Z'_{01}/\sqrt r\to\frac{ha}{1+t},\quad
 r\lambda_0v+\lambda_0u\to1,\quad
 (r\lambda_0v+\lambda_1u)/p\to k+t.
```

The other terms vanish using Z_11=O_K(s), d bounded and x->0.
Truncation followed by Fatou therefore gives
liminf mathcal H_{e,r}>=A_h |a|^2. The high output satisfies
D'_00->-a, so its Bures quotient is at most 1/A_h<C_h.

*Case r/p->c in (0,infinity).* Extract a_*/p->a and j_*/s->j;
the latter is bounded by the 01 root estimate and (1057.9).
For fixed 0<u<1 put f=u/(cv+u). Then

```math
 Z'_{00}\to-af,\quad Z'_{01}/s\to j+haf,\quad
 r\lambda_0v+\lambda_0u\to u,\quad
 (r\lambda_0v+\lambda_1u)/p\to cv+ku,\quad
 D'_{00}\to-ag,\qquad g=(1+\sqrt c)^{-1}.
```

Keeping just these two entries and using Fatou gives

```math
 \liminf\mathcal H_{e,r}\ge
 |a|^2 I_c+\int_0^1\frac{|j+haf|^2}{cv+ku}\,du
 =\ell|j|^2+M_1|a+hj|^2,\qquad
 I_c=\frac{c-1-\log c}{(c-1)^2},\quad
 \ell=\frac{\log c}{c-1},\quad M_0=\frac{\log(c/k)}{c-k},\quad
 M_1=\frac{M_0-\ell}{h^2}>0.                                \tag{1057.16}
```

All confluent values are limits (in particular I_1=1/2 and ell_1=1).
For an explicit verification, t=f(u) gives u=ct/D_c(t),
du=c dt/D_c(t)^2, D_c(t)=1+(c-1)t. The combined integrand becomes

```math
 \frac{|j|^2+2ht\operatorname{Re}(\bar j a)+t|a|^2}
 {D_c(t)(1-h^2t)}.
```

Here int 1/[D_c(1-h^2t)]=M_0, int 1/D_c=ell, and
int t/[D_c(1-h^2t)]=M_1. The Gram in (a,j) is
[[M_1,hM_1],[hM_1,M_0]], with determinant ell M_1>0.
Consequently the high-output quotient is bounded by

```math
 g^2\left(\frac{h^2}{\ell}+\frac1{M_1}\right).                \tag{1057.17}
```

We record a quantitative scalar bound to remove any optimization gap.
If A=A_h<=2, the first nonnegative term |a|^2 I_c in (1057.16)
already bounds the quotient by g^2/I_c<=1<=C_h. Indeed
c-1-log c >= (sqrt(c)-1)^2, with the confluent convention at c=1.
If A>=2, the logarithmic mean inequality gives g^2/ell<=1/4.
Since t/D_c(t)>=g^2 exactly when t>=g/2,

```math
 M_1\ge g^2\int_{g/2}^1\frac{dt}{1-h^2t}
     \ge g^2(A-\log2).
```

Thus (1057.17) is at most h^2/4+1/(A-log 2). Its excess over 1/A
is at most h^2/4+log 2/[A(A-log 2)], which is strictly below 1/2:
for A>=21/10, log 2<7/10 bounds it by 41/84<1/2; for
2<=A<=21/10, monotonicity of A in h^2 and A at h^2=9/10 being
greater than 21/10 imply h^2<9/10, giving 257/520<1/2.
This proves the required high-output upper bound C_h in every case.

*Physical full trace; arbitrary spectra and dimension.* The preceding
subsequence arguments imply the following uniform statements. First,
on eta<=r<=1 the entire paired Bures quotient is <=C_h+o_{K,eta}(1).
Second, on r<eta, the high-high Bures quotient is <=C_h+delta and
the sum of the squared *raw* other three entries is <=delta H_{e,r},
once eta and then p are sufficiently small, uniformly in h in K.
A failure would provide eta_n->0,p_n->0 and an escaping normalized
sequence contradicting one of the three cases. No bound on the
weighted Bures costs of those discarded entries is being asserted.

Diagonalize B' with eigenvalues b_i>0, orient every unordered pair
b_i<=b_j, and set r=b_i/b_j. The physical pair cost is H_{e,r}/b_j;
the retained numerator costs scale by the same 1/b_j. Keep all four
entries of D'_ij for r>=eta and only its high-high entry for r<eta;
keep the adjoint entries at ji. This defines Hermitian matrices V
(kept) and U (discarded), with D_tan=V+U. Diagonal environmental
links are always in the compact class: a Hermitian diagonal link is
half of its equal-weight paired embedding, for both quadratic costs.
Thus

```math
 N_{R_0}(V)^2\le(C_h+o_K(1))H,\qquad
 N_{I_R\otimes B'}(U)^2\le o_K(1)H.                          \tag{1057.18}
```

Indeed the discarded norm uses weights 1/(b_i+b_j)<=1/b_j, so the
raw-entry bound sums directly, including both orientations. This
argument has no factor depending on the number of links.
For any positive center A and Hermitian T, weighted duality gives

```math
 \|T\|_1^2\le2\operatorname{Tr}(A)N_A(T)^2.                  \tag{1057.19}
```

To check the constant, pair T with its Hermitian sign S, apply
Cauchy–Schwarz for L_A+R_A, and use
<S,(L_A+R_A)S>=2 Tr(A S^2)<=2 Tr A.
Now Tr R_0=1 whereas Tr(I_R tensor B')=2. Therefore
||V||_1<=sqrt(2(C_h+o_K(1))H) and ||U||_1<=2sqrt(o_K(1)H).
The triangle inequality proves

```math
 \|D_{\rm tan}\|_1^2\le[2C_h+o_K(1)]H.                      \tag{1057.20}
```

This is a bound for the full physical trace, without inferring an
all-ratio fidelity estimate from the retained-entry calculation.

*Finite return and the amplitude gauge.* The proof of (1056.12),
retaining the constants (1-h)^(-1), gives for the actual return

```math
 \rho-Y=D_{\rm tan}+E,\qquad N_{R_0}(E)\le c_K\alpha\sqrt H.  \tag{1057.21}
```

Here the useful uniform estimate is
|e| ||L_A||_2 <= c_K sqrt(pH),
L_A=(L_sqrt(A_0)+R_sqrt(A_0))^(-1)W, from (1056.7).
Since |e| is comparable to sqrt(p) for h in K, ||L_A||_2<=c_K sqrt(H).
The square-root defect is at most beta/[2(1-beta)] times the derivative
in Hilbert–Schmidt norm. Expanding the actual sqrt(sigma) on both
sides of the return gives (1057.21); the quadratic root term is
controlled by the positive Sylvester defect exactly as in (1056.12).
Applying (1057.19), then (1057.5), proves the uniform finite trace
bound and (1057.3). If H=0 the same nondivided estimates give rho=Y.

For completeness, the sharp compact-ratio *finite* fidelity bound
requires the following gauge repair. The simple common-component
path from (1056.13) has m=(1-beta)(1-h)/(1+h), which does not tend
to one at fixed h and cannot give (1057.4). Instead put

```math
 S=\sqrt{R_0},\quad M=(Q^{-1/2}\sqrt P)\otimes I,\quad
 \sqrt{A_0}M=S,\quad\|M\|=\sqrt{1+h},\quad
 L_R=(L_S+R_S)^{-1}X,\quad G=L_A M,
 \mathscr A=\sqrt\rho=S+L_R+E_R,\quad
 \mathscr G=\sqrt\sigma M=S+G+E_G.                            \tag{1057.22}
```

Both amplitudes have Hilbert–Schmidt norm one and
mathscr G mathscr G^*=Y. In addition to the bound for L_A,
||L_R||_2<=c_K sqrt(H): the linear return term has N_{R_0} norm
at most c_K |e| ||Q^(-1/2) C Q^(-1/2)|| ||L_A||_2<=c_K sqrt(H);
the tangent difference is bounded by (1057.8), and
N_{R_0}(W)<=c_K ||L_A||_2. Hence N_{R_0}(X)<=c_K sqrt(H), which
controls its root derivative. The positive root defect now gives
||E_R||_2+||E_G||_2<=c_K alpha sqrt(H), uniformly in p and E.

Use the horizontal skew-adjoint gauge of §1055, or equivalently the
explicit Fourier gauge (1050.7). In an eigenbasis S=diag(s_i), put
V_0=G-L_R and

```math
 T_{ij}=-\frac{s_i(V_0)_{ij}-s_j\overline{(V_0)_{ji}}}
                    {s_i^2+s_j^2},\quad T^*=-T,\quad
 \|V_0+ST\|_2^2=N_{R_0}(D_{\rm tan})^2/2,\quad
 \|ST\|_2\le\|V_0\|_2\le c_K\sqrt H.                       \tag{1057.23}
```

The operator norm bound ||T||<=c_K beta is independent of p and the
environment. One direct verification uses the kernels already displayed
in §1050: the source kernel is tanh((t+c)/2)/(2cosh(t+c)), and each
reference term is -O_au conjugate(O_bv)
tanh((t+d_uv)/2)/(2cosh(t+c)), where
t=log(sqrt(b_i/b_j)), c=(log(lambda_a/lambda_b))/2 and
d_uv=(log(q_u/q_v))/2. Writing x=t+c, these are translates of
g_b(x)=tanh((x-b)/2)/(2cosh x). The bounds
||g_b||_1<=pi/2, ||g_b''||_1<=5pi/4 imply Fourier L^1 multiplier
norm <=7/4, uniformly even when the shifts diverge as p->0.
There are only four source and sixteen reference retained terms;
the estimate ||T||<=35 beta of §1050 therefore applies here directly.
This also implements the bounded mixed-product gauge of (1055.15).

Expand the actual unitary exp(T), using
||S(exp(T)-I-T)||_2<=||ST||_2 ||T||/2 and
||exp(T)-I||<=||T||. Equations (1057.22)–(1057.23) imply

```math
 2(1-F(\rho,Y))\le
 \left[\sqrt{N_{R_0}(D_{\rm tan})^2/2}+c_K\alpha\sqrt H\right]^2.
                                                                    \tag{1057.24}
```

The identity gauge and the absolute relative derivative bounds also
give F>=1-c_K alpha^2. On compact environmental ratios use
N_{R_0}(D_tan)^2<=[C_h+eps_{K,eta}(p)]H, already proved above.
Finally -log F<=(1-F)/F and (1057.5) give exactly (1057.4), with
error relative to the loss, even if Delta vanishes arbitrarily fast.

*Faithful finite attainment and factors of two.* At each p use the
Hermitian matrices J_p,z_p from (1057.14), and set W_p=z_p/e,
X_p=J_p+W_p. With S_x=[[0,1],[1,0]], define actual states

```math
 \sigma_t=Q\otimes I_2/2+tW_p\otimes S_x/2,\qquad
 \rho_t=P\otimes I_2/2+tX_p\otimes S_x/2.                    \tag{1057.25}
```

For sufficiently small nonzero t these are faithful densities, with
exact retained marginals Q,P and reference environmental marginal
I_2/2. Indeed Tr S_x=0 and Tr W_p=0; Tr X_p need not vanish.
Their chart radius tends to zero with t at every fixed p.
The actual eigenvalues are those of (Q +/- tW_p)/2 and
(P +/- tX_p)/2; choosing
|t| max{||Q^(-1/2)W_pQ^(-1/2)||,
||P^(-1/2)X_pP^(-1/2)||}<alpha<1 proves positivity and (1057.2).

The forward raw link is t(X_p,W_p)/2 and b_j=1/2, so its full
physical Hessian is H_phys=H_{e,1}/2=mathcal H_{e,1}, and its
weighted numerator is B_phys=B_{e,1}/2=mathcal B_{e,1}. Consequently

```math
 \Delta_t=\tfrac12t^2\mathcal H_{e,1}+o_p(t^2),\qquad
 \rho_t-Y_t=\tfrac t2 D_p\otimes S_x+o_p(t),
 \frac{\|\rho_t-Y_t\|_1^2}{\Delta_t}
       \longrightarrow\frac{2\|D_p\|_1^2}{\mathcal H_{e,1}},\qquad
 \frac{-2\log F(\rho_t,Y_t)}{\Delta_t}
       \longrightarrow\frac{\mathcal B_{e,1}}{\mathcal H_{e,1}}.
                                                                    \tag{1057.26}
```

Here ||S_x||_1=2 accounts for the unhalved trace convention.
The matching limits after (1057.14) give 2L=4C_h and L/2=C_h.
For any p_n->0, h_n->h_0, and prescribed strictly positive chart
upper radii tending to zero, choose nonzero t_n sufficiently small
at each fixed p_n so that both score errors tend to zero, the chart
is within its prescribed radius, and 0<Delta_n<1/n. This is a
diagonal amplitude choice; no uniform fixed-p Taylor remainder is
assumed. It proves sharp finite attainment of both claims. All
limits, truncations, comparisons and scalar bounds used above are
uniform for h in K, proving also the stated varying-$h$ result. $\square$

**Corollary 1057.2 (All-ratio fidelity reduced to an elementary pencil).**
For every fixed $0<h<1$, put $k=1-h^2$ and
$A_h=\log(1/k)/h^2$. For $c>0$ let
$g_c=(1+\sqrt c)^{-1}$, $\ell_c=\log(c)/(c-1)$ and
$M_c=[\log(c/k)/(c-k)-\ell_c]/h^2$, with confluent values by
continuity. Define

$$
 \mathcal K(c,h)=
 \max_{(a,j)\ne(0,0)}
 \frac{g_c^2|a|^2+|j+h g_c a|^2/(c+k)}
      {\ell_c|j|^2+M_c|a+h j|^2}.
$$

For the full environment class of the theorem, the sharp limiting
coefficient of $-2\log\mathrm F/\Delta$ is

$$
 \mathcal K_h=\max\left\{\frac12+\frac1{A_h},
                            \sup_{c>0}\mathcal K(c,h)\right\}.
$$

The two endpoint values of the scalar pencil are $0$ as $c\to0$
and $1/A_h$ as $c\to\infty$. In the critical window
$N\Delta\to\lambda\ge0$, the product root fidelity has sharp lower
limit $\exp(-\mathcal K_h\lambda/2)$.

*Proof.* Use the notation of the main proof, with the paired physical
loss form divided by two normalized to one. For every escaping
$r\to0$, the low diagonal return satisfies $D'_{11}/\sqrt p\to0$.
In fact in the baseline loss, for $r\le u\le1/2$ the residual
$Z_{11}/\sqrt p$ differs from
$J_{11}/\sqrt p-z_{10}/(\sqrt p\,q)$ by a uniformly vanishing term.
Here $|z_{01}|/\sqrt p=O(\sqrt{r+p})$ and
$u/(rp(1-u)+qu)=1/q+O(p)$ on this interval.
The normalized inverse weight for this residual is
$[r(1-u)+u]^{-1}$, whose mass on the interval diverges. Thus the
constant difference tends to zero. In the Sylvester return formula
the $10$ derivative term divided by $\sqrt p$ has the same leading
value $z_{10}/(\sqrt p\,q)$, and the other term is $O(\sqrt r)$.
Rotation changes the divided low diagonal by
$O(|D_{01}|+|D_{10}|+\sqrt p\,|D_{00}|)$, which tends to zero.

When $r/p\to\infty$, the $01$ entry in the $P_e$ basis divided by
$\sqrt r$ also tends to zero. The source term has this property by the
baseline $01$ estimate from the upper endpoint. In the divided
return derivative the two terms are $O(p/\sqrt r)$ and
$O(|z_{00}|/p)$, respectively. Rotation contributes
$O(\sqrt{p/r})$ since all unweighted return entries are bounded.
The opposite mixed entry vanishes in its bounded weight. Therefore
only the high diagonal survives and the limiting quotient in this
case is at most $1/A_h$. When $r/p\to0$, the baseline comparison gives
a vanishing quotient for the whole numerator.

If $r/p\to c\in(0,\infty)$, the only additional contribution is the
$01$ term, with denominator asymptotic to $p(c+k)$ and with
$D'_{01}/\sqrt p\to j+h g_c a$. The two derivative terms in the
unrotated $01$ entry divided by $\sqrt p$ tend to zero because
$z_{00}/p\to0$. Rotation of the high diagonal gives $h g_c a$.
The lower loss bound from the main proof now gives exactly the
pencil in the statement. It is attained for each $c$ by setting
$r=cp$, $z_{01}=pa$, and $J_{01}=\sqrt p\,j$, with all other
entries of these two retained blocks zero. Embed the block with its
adjoint in the two-position environment. The unrotated residual in
the four positions is
$(-a f_p,\sqrt p\,j,0,-p a c(1-u)/(c q(1-u)+u))$ in row order,
where $f_p=u/(c q(1-u)+u)$. After rotation the $00$ and normalized
$01$ entries converge to the two functions in the limiting loss.
The $00$ denominator is bounded below by a constant times $p+u$
and $f_p=O(u)$. The $O(p)$ rotation error contributes
$O(p^2\log(1/p))$. The normalized $01$ denominator has a fixed
positive lower bound. The $11$ amplitude is $O(p)$ with denominator
bounded below by a constant times $p(p+u)$, and the $10$ amplitude
is $O(\sqrt p)$ with denominator bounded below by a constant times
$p^2+u$. Both integrals tend to zero. This gives equality in the
limiting two-entry loss and numerator.

Every physical aggregate is bounded by its largest individual
paired quotient. For any escaping sequence, the preceding cases
exhaust subsequences of $r/p$. They give the upper bound in the
statement together with the compact-ratio result. All maximizing
individual forms can be approximated on physical two-position links,
using a sufficiently small actual displacement for each $p$. The
finite-state transfer uses the same exponential amplitude gauge as
in the compact-ratio proof, with constants uniform over $r$. In
particular the reference square-root derivative estimate
(1056.7) controls the Hilbert–Schmidt derivatives of both
amplitudes against the true Hessian at fixed $h$. Their canonical
root defects and the gauge remainder are $O_h(\alpha)\sqrt H$,
using comparability of $P_e$ and $Q$. Thus the first-order limiting
fidelity coefficient remains sharp for actual finite displacements.
Multiplicativity gives the product inequality. For attainment at
$\lambda>0$ choose positive-loss states whose ratio tends to
$\mathcal K_h$ and set $N=\lceil\lambda/\Delta\rceil$.
At $\lambda=0$ one may take $N=\lceil\Delta^{-1/2}\rceil$.

As $c\to0$, both $\ell_c,M_c$ grow proportionally to $\log(1/c)$
and the numerator coefficients stay bounded. As $c\to\infty$,
$\ell_c\sim(\log c)/c$ and $M_c\sim A_h/c$. In the variables
$(a+h j,j)$ the numerator coefficients are all $O(1/c)$,
with first diagonal coefficient asymptotic to $1/c$. Whitening by
the two denominator coefficients gives the other stated endpoint.
$\square$

**Corollary 1057.3 (Attained collective risk on the trace-sharp family).**
For every $\lambda>0$, the equal-weight achieving family admits
positive losses with $N\Delta\to\lambda$ along all sufficiently
large integers $N$. Its optimal equal-prior error tends to
$\Phi(-\sqrt{\lambda(1/2+1/A_h)})$, where $\Phi$ is the standard
normal distribution function. A four-outcome projective measurement
on each copy followed by the likelihood test gives the same limit.

*Proof.* At each fixed $p$, the links of the equal-weight family are
Hermitian, so the states and return split in the eigenbasis of the
environmental Pauli matrix. Denote the common scalar displacement by
$t$ and the limiting return-difference link in the $P_e$ basis by
$D'$. The physical loss is $t^2H_{e,1}/4+o_p(t^2)$ and the difference
on each environmental sign has leading link $\pm t D'/2$.
Within each sign, dephase the source in the actual returned
block's eigenbasis. This fixes the return. At fixed $p$ the two
eigenbases tend to the retained $P_e$ basis as $t\to0$.
The only leading entries changed by dephasing are the mixed ones.
On this family $D'_{01},D'_{10}=O(\sqrt p)$, by the diagonal
unrotated return and the small rotation. The Bures path comparison
in the fixed positive center $P_e\otimes I_2/2$ bounds the squared
root distance between the source and its dephasing by
$Ct^2p+o_p(t^2)$, because the mixed weights use
$\lambda_0+\lambda_1=1$. Consequently changing to the measured
product states costs at most $C_\lambda\sqrt p+o_p(1)$ in trace
norm when $Nt^2=4\lambda/H_{e,1}$.

For the four outcome probabilities, the return tends to
$\lambda_i/2$ at both signs, and the increments are
$\pm t D'_{ii}/2+o_p(t)$. The limiting variance of the log
likelihood is $\mathcal I_p=4\lambda\sum_i|D'_{ii}|^2/
(\lambda_i H_{e,1})$, and the limiting means are
$\pm\mathcal I_p/2$. Expanding $\log(1+x)$ using the exact zero sum
of increments and applying the triangular-array central limit
theorem gives the limiting classical error
$\Phi(-\sqrt{\mathcal I_p}/2)$ at fixed $p$.
The trace-sharp link has $\mathcal I_p\to4\lambda(1/2+1/A_h)$.
Choose decreasing $p$ along a sequence, then increasing integer
thresholds so that the fixed-$p$ errors hold beyond each threshold,
as in Corollary 1056.3. The dephasing loss tends to zero along
that joint sequence, proving the collective claim. $\square$

## 追加锚（本行以下为增补区）

## 1058. Sharp fixed-fraction fidelity at every environmental weight ratio

**Theorem 1058.1 (The escaping fidelity pencil is strictly subcritical).**
Use the notation of Corollary 1057.2. For every $0<h<1$ and every
$c>0$ one has $\mathcal K(c,h)<C_h$, where $C_h=1/2+1/A_h$.
For $0<c<1$ the stronger quadratic comparison holds for all complex
$a,j$, with $g=g_c$, $L=\ell_c$, $M=M_c$, and $k=1-h^2$.

$$
 g^2|a|^2+\frac{|j+hga|^2}{c+k}
 \le \frac L2 |j|^2+C_h M|a+hj|^2 .
$$

*Proof.* Write $A=A_h$, $q=C_h$, and $x=\sqrt c$. In the ordered
coordinates $(v,j)=(a+hj,j)$ the numerator matrix $B$ is positive
definite. Its entries after division by $g^2$ are

$$
 g^{-2}B=
 \begin{pmatrix}
 (c+1)/(c+k) & h(x-c)/(c+k)\\
 h(x-c)/(c+k) & 2-k(1-x)^2/(c+k)
 \end{pmatrix}.
$$

Set $L(t)=-\log t/(1-t)$ with $L(1)=1$. Thus $L=L(c)$ and $A=L(k)$.
The divided difference and its integral give

$$
 M=\frac{A-L}{c-k}
 =\int_0^1\frac{t\,dt}{(1+(c-1)t)(1+(k-1)t)}
 \ge A I(c),\qquad
 I(c)=\int_0^1\frac{t\,dt}{1+(c-1)t}.
$$

The inequality follows from the nonnegative covariance of the
increasing functions $t/(1+(c-1)t)$ and $1/(1+(k-1)t)$ under uniform
measure. In particular $I(c)\ge g^2$, since for $c\ne1$ this is
equivalent to $2\sqrt c-2-\log c\ge0$. The same bound holds at $c=1$
by continuity. The integral expression for $L(x)$ and Jensen's
inequality give $L(x)\ge 2/(x+1)$, so $L(c)=2L(x)/(x+1)\ge4g^2$.

*The range $c\ge1$.* In $g^{-2}(\operatorname{diag}(qM,qL)-B)$,
the first diagonal is at least $A/2-h^2/(c+k)$ and the second is at
least $4/A$. The inequality $-\log(1-u)\ge9u^2/4$ for $0<u<1$
gives $h^2/A\le4/9$. Indeed the derivative of
$-\log(1-u)-9u^2/4$ changes sign only at $1/3$ and $2/3$, and at the
nonzero local minimum its value is $\log 3-1>0$.
The first diagonal is positive and the product of the two
diagonals is at least $2-4h^2/[A(c+k)]$. For $1\le c\le2$ the
product is at least $2/9$, while the squared off-diagonal is at most
$(1-1/\sqrt2)^2<2/9$. For $c\ge2$ the product is at least $10/9$,
while the squared off-diagonal is less than $1$. This proves the
strict comparison, including $c=1$.

*The range $0<c<1$.* Direct inversion gives

$$
 B^{-1}=
 \begin{pmatrix}
  k(1+x)^2+2(1-k)c & -h(x-c)\\
  -h(x-c) & 1+c
 \end{pmatrix}.
$$

Define $w=1+c-2/L$, $E=(1-x)^2$ and $D(c)=2-E/w$. Comparing
$B^{-1}$ with $\operatorname{diag}(1/(qM),2/L)$ and using the Schur
complement reduces strict positivity to

$$
 qMH>1,\qquad H=k(1+x)^2+(1-k)cD(c).
$$

Here $D(c)\ge1/2$ and $D$ decreases in $c\in(0,1)$, with its
continuous value $D(1)=1/2$. To see this, set $z=(1-x)/(1+x)$ and
$F(z)=\operatorname{arctanh}(z)/z$. Then

$$
 \frac{w}{E}=\frac12+\frac12\frac{J(z)}{F(z)},\qquad
 F(z)=\sum_{n\ge0}\frac{z^{2n}}{2n+1},\qquad
 J(z)=\sum_{n\ge0}\frac{z^{2n}}{2n+3}.
$$

The ratios $(2n+1)/(2n+3)$ increase in $n$. Multiplying the
derivative of $J/F$ by $F^2$ and pairing the terms with
indices $i>j$ gives nonnegative terms. The ratio therefore increases
from $1/3$. This also proves $w>0$ for $c<1$.

Let $m=\max(c,k)$ and $s=\min(c,k)/m$. The logarithmic divided
difference $T=\log(c/k)/(c-k)$ obeys

$$
 Tm=L(s),\qquad Mm=\frac{L(s)-mL(m)}{1-ms}.
$$

*Separated ratios.* If $s\le 2^{-9}$, then $L(s)\ge-\log s>6$
and $mL(m)\le1$. Thus $Mm>5$. When $c=m$, $H/m\ge(1-k)/2
\ge511/1024$. When $k=m$, $H/m\ge1$. In both cases $q>1/2$
proves the desired inequality.

*The simultaneous small corner.* Suppose $m\le2^{-96}$ and put
$\ell=-\log m\ge64$. Since $L(c)\ge\ell$ and $E\le1+c$,

$$
 w\ge(1+c)(1-2/\ell),\qquad
 \frac{H}{c+k}\ge(1-m)
 \left(1-\frac{2c}{(c+k)(\ell-2)}\right).
$$

Moreover $M\ge T-\ell/(1-m)$, and $T(c+k)/2\ge1$ by Jensen.
Combining the positive factors gives

$$
 qMH\ge
 \left(1+\frac2A\right)
 \left(1-\frac{2c}{(c+k)(\ell-2)}\right)
 [1-m(1+\ell)]\frac{T(c+k)}2 .
$$

For $s\le1/2$, set $u=|c-k|/(c+k)\ge1/3$. The two first terms
of $\operatorname{arctanh}(u)/u$ give $T(c+k)/2\ge28/27$.
The displayed bound is then at least
$(30/31)(639/640)(28/27)>1$. Here and below
$m(1+\ell)\le24(1+\ell)/\ell^4\le1/(10\ell)$ follows from the
exponential series. If $s\ge1/2$, one has
$A\le(\ell+1)/(1-m)$ and $c/(c+k)\le2/3$. The first factor in
the display is at least $1+19/(10\ell)$ and the second is at least
$1-7/(5\ell)$. Their product is at least $1+2/(5\ell)$ for
$\ell\ge64$. Multiplication by $1-1/(10\ell)$ still gives a
strict bound above one.

*Bounded parameter region.* The remaining rectangle in $(m,s)$
is $[2^{-96},1]\times[2^{-9},1]$, with the two orderings of
$c,k$ considered separately. The [exact rational replay](../petz-fixed-fraction-fidelity-1058/replay.py)
proves $qMH>1$ on every box of a finite subdivision of this
rectangle. The program uses the following box bounds. In the
formulas the subscripts $-$ and $+$ denote lower and upper endpoints.
For $c=m$ use

$$
 \frac{H}{m}\ge s_-(1+\sqrt{c_-})^2+(1-k_+)D(c_+).
$$

For $k=m$ use

$$
 \frac{H}{m}\ge (1+\sqrt{c_-})^2+(1-k_+)s_-D(c_+).
$$

In either ordering, $q\ge1/2+1/L(k_-)$, and

$$
 Mm\ge \frac{L(s_+)-m_+L(m_+)}{1-m_-s_-},
 \qquad
 qMm\ge [1+L(k_+)/2] I(c_+)m_- .
$$

The first lower bound uses that $L$ is decreasing and $tL(t)$
increasing, both of which also follow from their integral formulas.
When its numerator is negative, it remains a lower bound by
$M>0$. The second bound uses the covariance estimate above.
For $c_+=1$ the program uses $I(1)=1/2$.
All endpoints of logs are enclosed by summing sixteen terms of
the atanh series for the argument reduced to $[1,2]$, with the
remaining terms bounded by a geometric series. Square roots use
an integer lower bound on a dyadic grid. For $D(c_+)$ the program
takes the greater of $1/2$ and the lower bound obtained from the
enclosed $w$ and $E$ whenever the lower endpoint of $w$ is positive.
Every accepted box has rational lower product strictly above one.
The replay completes with 14,715 accepted boxes for $c\ge k$ and
7,933 for $k\ge c$. Its strict bound proves the stronger quadratic
comparison and finishes the proof. $\square$

**Corollary 1058.2 (Sharp fidelity and its testing consequence).**
Under the hypotheses of Theorem 1057.1, the limiting optimal
coefficient of $-2\log\mathrm F/\Delta$ over all finite environmental
dimensions and spectra is precisely $C_h$. When $N\Delta\to\lambda$,
the sharp lower limit of product root fidelity is
$\exp(-C_h\lambda/2)$. For every such sequence of source and
ordinary-return states the equal-prior collective testing error
satisfies

$$
 \liminf P_{\mathrm{err},N}
 \ \ge\ \tfrac12\left(1-\sqrt{1-e^{-C_h\lambda}}\right).
$$

*Proof.* Substitute Theorem 1058.1 in Corollary 1057.2. Its
compact-ratio lower construction in (1057.25) uses two equal
environmental weights and attains $C_h$ for actual finite states.
Multiplicativity of root fidelity gives the product value with
the same attaining sequence. Helstrom's formula and the upper
Fuchs–van de Graaf bound on trace distance give the error lower
bound. Corollary 1057.3 supplies a separate attained Gaussian
error on the equal-weight family. The scope is the fixed-interior
fraction regime of §1057, including varying fractions in a
compact subset of $(0,1)$. $\square$

**Corollary 1058.3 (Exact reverse randomization for the collapsed pair).**
Consider the genuine binary experiment with labels $\rho^{\otimes N}$
and $Y^{\otimes N}$. Both labels have the same retained marginal
$P^{\otimes N}$. Measure the error of a reverse channel $\mathcal D$ by
the worst-label root infidelity to its decoded state,

$$
 \varepsilon_N=\inf_{\mathcal D\ {\rm CPTP}}
 \max_{S\in\{\rho,Y\}}
 \big[1-\mathrm F(S^{\otimes N},\mathcal D(P^{\otimes N}))\big].
$$

Then $\varepsilon_N=1-\sqrt{(1+\mathrm F(\rho,Y)^N)/2}$ exactly.
In the critical window of Corollary 1058.2 the largest possible
limiting value is $1-\sqrt{(1+e^{-C_h\lambda/2})/2}$, attained by
the same equal-weight family.

*Proof.* Every reverse channel sends both labels to one common state,
and a constant preparation channel realizes any such state. The Bures
angle $\arccos\mathrm F$ obeys the triangle inequality, so every common
state has worst-label angle at least half the angle between the labels.
Choose purifications $\psi,\phi$ of the product states with overlap
equal to their root fidelity, real and nonnegative. The normalized
sum of these purifications has overlap
$\sqrt{(1+\mathrm F(\rho,Y)^N)/2}$ with each of them. Its reduced
state attains the half-angle bound by Uhlmann's theorem. Now apply
the attained product fidelity from Corollary 1058.2. $\square$

The scalar inequality and its fixed-fraction application are
repository-derived from §1057. The proof uses the Schur-complement
form, analytic tail estimates and a standalone rational replay
for the remaining bounded region.

## 追加锚（本行以下为增补区）

## 1059. Sharp common reverse fidelity under one entropy-loss budget

Corollary 1058.3 fixes two labels to be a source and its ordinary
Petz return. Here the labels are sources with one actual reference
and one retained marginal. Each label is charged its own true
entropy loss against that reference. The common reverse channel
may act jointly on all copies.

**Theorem 1059.1 (A finite-copy common recovery bound with a sharp critical limit).**
Let $\rho_1,\ldots,\rho_m$ and $\sigma$ be faithful densities on a
finite system $R\otimes E$, with $m\ge2$. Write $\mathcal N=\operatorname{Tr}_E$,
assume $\mathcal N(\rho_i)=P$ for all $i$, and set
$Q=\mathcal N(\sigma)$ and
$\delta=\max_i[D(\rho_i\Vert\sigma)-D(P\Vert Q)]$.
Assume that for some faithful density $A$ and $0\le\alpha<1$,
all the sources lie between $(1-\alpha)A$ and $(1+\alpha)A$ in
operator order. Define the reverse error in root infidelity by

$$
 \varepsilon_{m,N}
 =
 \inf_{\mathcal D\ {\rm CPTP}}\max_i
 \left[1-\mathrm F\big(\rho_i^{\otimes N},\mathcal D(P^{\otimes N})\big)\right],
 \qquad N\ge1.
$$

With $y_m=1-1/m$, $\kappa=(1+\alpha)/(1-\alpha)$, and
$u_+=\max(u,0)$ one has

$$
 \varepsilon_{m,N}\le
 1-\sqrt{\frac1m+y_m\left(1-\frac{\kappa\delta}{2y_m}\right)_+^N}.
 \tag{1059.1}
$$

For fixed $m$, if $\alpha\to0$, $\delta\to0$, and $N\delta\to\lambda$
for finite $\lambda\ge0$, the sharp largest limit is

$$
 1-\sqrt{\frac1m+\left(1-\frac1m\right)
               e^{-m\lambda/(2(m-1))}} .
 \tag{1059.2}
$$

It is attained with an $m$-dimensional commuting environment
and the genuine product reference $Q\otimes I_m/m$. In particular,
one can take $P,Q$ of §1057 for any fixed $h\in(0,1)$ and any
sequence $p\to0$. The estimate also allows $P,Q$ and the
environmental spectrum to approach singularity.

*Proof.* Every label has output $P^{\otimes N}$, so a constant
preparation realizes any candidate common state. For a probability
vector $w=(w_i)$ write $\bar\rho_w=\sum_i w_i\rho_i$ and
$\Delta_i=D(\rho_i\Vert\sigma)-D(P\Vert Q)$. The entropy mixture
identity and data processing give

$$
 \sum_i w_i D(\rho_i\Vert\bar\rho_w)
 = \sum_i w_i\Delta_i-
      [D(\bar\rho_w\Vert\sigma)-D(P\Vert Q)]\le\delta.
 \tag{1059.3}
$$

For clarity, the identity follows by expanding the traces and using
$\sum_i w_i\rho_i=\bar\rho_w$. Data processing applies to
$\mathcal N(\bar\rho_w)=P$. Both steps use the same reference $\sigma$.

For a faithful $S$ and a Hermitian $X$ define its logarithmic
quadratic form by

$$
 G_S(X)=\int_0^\infty
   \operatorname{Tr}\!\left[X(S+tI)^{-1}X(S+tI)^{-1}\right]\,dt .
$$

This is the Hessian of $\operatorname{Tr}S\log S$.
If $S\ge a A$ with $a>0$, then $G_S\le a^{-1}G_A$.
If $S\le b A$, then $G_S\ge b^{-1}G_A$. In fact the inverse
resolvents have the reversed operator order, and the quadratic form
of a positive resolvent $M$ in the integrand has matrix
$\overline M\otimes M$ under vectorization. Tensoring the
positive resolvent order preserves it. The substitution $t=a u$
in the integral for $aA$ gives $G_{aA}=a^{-1}G_A$.

In an eigenbasis of $S$, the square-root derivative has entries
$X_{ij}/(\sqrt{s_i}+\sqrt{s_j})$ by the Sylvester equation.
The scalar inequality

$$
 \frac{\log x-\log y}{x-y}\ \ge\
 \frac4{(\sqrt x+\sqrt y)^2}\qquad (x,y>0)
$$

follows by applying the logarithmic-mean bound
$(\log u-\log v)/(u-v)\ge2/(u+v)$ to $u=\sqrt x$, $v=\sqrt y$.
All confluent coefficients are continuous. Thus the
Hilbert–Schmidt norm squared of the derivative is at most $G_S(X)/4$.
Integrate the derivative along the affine segment from $\rho_i$
to $\rho_j$ and use Hilbert-space Cauchy–Schwarz and the relative
lower bound in the chart. Similarly, integrate the entropy Hessian
along the segment from $\bar\rho_w$ to $\rho_i$, with weight $1-t$
from Taylor's formula. The relative upper bound and the density
trace normalization give

$$
 \begin{aligned}
 \|\sqrt{\rho_i}-\sqrt{\rho_j}\|_2^2
   &\le \frac{G_A(\rho_i-\rho_j)}{4(1-\alpha)},\\
 D(\rho_i\Vert\bar\rho_w)
   &\ge \frac{G_A(\rho_i-\bar\rho_w)}{2(1+\alpha)}.
 \end{aligned}
 \tag{1059.4}
$$

Here $\|\cdot\|_2$ is the Hilbert–Schmidt norm. The weighted variance
identity for $G_A$, (1059.3), and
$1-\operatorname{Tr}(\sqrt{\rho_i}\sqrt{\rho_j})
=\|\sqrt{\rho_i}-\sqrt{\rho_j}\|_2^2/2$ imply

$$
 \sum_{i,j}w_iw_j\big[1-\operatorname{Tr}(\sqrt{\rho_i}\sqrt{\rho_j})\big]
 \le \frac{\kappa\delta}{2}.
 \tag{1059.5}
$$

Only the positive affine segments of the sources are used in this
calculation. No spectral ratio enters the chart comparison.

In the real Hilbert space of Hermitian matrices, let $V$
be the minimum-norm point of the convex hull of
$V_i=(\sqrt{\rho_i})^{\otimes N}$. It is positive, nonzero,
and satisfies $\operatorname{Tr}(V_i V)\ge\|V\|_2^2$ for every
$i$ by the projection inequality. The density $V^2/\|V\|_2^2$
has root fidelity at least $\|V\|_2$ to every label, since
$\mathrm F(\rho,\omega)=\|\sqrt\rho\sqrt\omega\|_1
\ge\operatorname{Tr}(\sqrt\rho\sqrt\omega)$.

For any weights let $s=\sum_iw_i^2$ and $y=1-s$. The squared
norm of $\sum_i w_iV_i$ is $\sum_{i,j}w_iw_j
[\operatorname{Tr}(\sqrt{\rho_i}\sqrt{\rho_j})]^N$. Diagonal
terms sum to $s$. For $y>0$, use Jensen on the normalized
off-diagonal weights and (1059.5). The lower bound is

$$
 1-y+y(1-z/y)_+^N,\qquad z=\kappa\delta/2.
$$

At $y=0$ the bound is one. This expression is nonincreasing on
$[0,1]$. For $0<y\le z$ it is $1-y$, and for $y>z$
the derivative is $-1+r^{N-1}[N-(N-1)r]$ for
$r=1-z/y$. The factor following $-1$ is at most one,
as can be seen by differentiating it on $[0,1]$ for $N>1$.
For $N=1$ it is one. Since $y\le y_m$, the squared norm
of $V$ is at least the expression at $y_m$. This proves (1059.1).
The limit of this expression gives the bound in (1059.2).

For attainment let $u=(1/m,\ldots,1/m)$ and put
$b_i(t)=u+t(e_i-u)$ for small $t>0$. Take
$\rho_i=P\otimes\operatorname{diag}b_i(t)$ and
$\sigma=Q\otimes\operatorname{diag}u$. The retained output is
$P$ and the actual ordinary Petz return of $P$ for this
reference is $P\otimes\operatorname{diag}u$. Relative to
$A=P\otimes\operatorname{diag}u$ one may take
$\alpha=(m-1)t$. The true losses are independent of $i$ and
satisfy

$$
 \Delta_i=D(b_i(t)\Vert u)=\frac{m-1}{2}t^2+O_m(t^3).
$$

The off-diagonal single-copy fidelities are all equal to
$a_t=\sum_j\sqrt{b_i(t)_j b_k(t)_j}$ for $i\ne k$.
Expanding at $u$ gives
$a_t=1-mt^2/4+O_m(t^3)$. For example, the squared
difference of the derivatives of the two square-root
vectors is $\sum_j(e_i-e_k)_j^2/(4u_j)=m/2$.
The product fidelities are therefore $a_t^N$.

To compute the exact common center of this physical experiment,
dephase any candidate state in a common eigenbasis of the
labels. Fidelity can only increase. In the resulting classical
Hilbert space of amplitudes, the overlap of any unit nonnegative
amplitude with the average of all label amplitudes is at most
its norm, so the minimum overlap with a label has the same
upper bound. The normalized average achieves the bound
for every label, since all row sums of the Gram matrix agree.
It follows that $\varepsilon_{m,N}=1-\sqrt{1/m+y_m a_t^N}$
on this family. Taking $N\Delta_i\to\lambda$ gives precisely
(1059.2), with any allowed varying retained densities.
$\square$

**Corollary 1059.2 (Three labels exceed every binary restriction).**
For $m=3$ and $N\delta\to\lambda>0$ the above family has limiting
error $1-\sqrt{(1+2b)/3}$, where $b=e^{-3\lambda/4}$. Every
two-label restriction has limiting error
$1-\sqrt{(1+b)/2}$, which is strictly smaller. Its common
optimal center uses the full three-label mixture of amplitudes.

*Proof.* The product Gram matrix is equilateral. The same
classical amplitude argument for two of the labels gives
the binary value. The difference between the squared
optimal worst-label fidelities is $(1-b)/6>0$.
Each center is the square of the corresponding normalized
amplitude average. $\square$

**Corollary 1059.3 (The same states attain a Gaussian comparison law).**
On the attaining family of Theorem 1059.1, let $N\to\infty$ and
$N\delta\to\lambda\in[0,\infty)$. The optimal uniform-prior
probability of correct identification from the full quantum
experiment tends to

$$
 \int_{\mathbb R}\varphi(x)\Phi\!\left(x+
       \sqrt{\frac{2m\lambda}{m-1}}\right)^{m-1}\,dx ,
 \tag{1059.6}
$$

where $\varphi$ and $\Phi$ are the standard normal density and
distribution function. The Gaussian shift experiment with the
matching simplex means has the same limiting root-infidelity
radius (1059.2), with center given by the normalized square
of the sum of the Gaussian square-root densities.

*Proof.* Measuring the environmental word gives the full
classical information, because one can prepare the joint
states from these word distributions with the same
label-independent retained factor $P^{\otimes N}$. If $C_j$
denotes the number of occurrences of $j$, the likelihood of
label $i$ is proportional, uniformly over $i$, to
$[(1+(m-1)t)/(1-t)]^{C_i}$. Thus an optimal rule chooses a
coordinate of maximum count.

Let $G$ have $m$ independent standard normal coordinates,
let $\mathbf1$ denote the all-ones vector, and
$\bar G=m^{-1}\sum_iG_i$. Under label $i$ the centered and scaled
count vector $\sqrt{m/N}(C-Nu)$ converges in distribution to

$$
 G-\bar G\mathbf1+\mu(e_i-u),\qquad
 \mu=\sqrt{\frac{2m\lambda}{m-1}} .
$$

The mean follows from $N(m-1)t^2/2\to\lambda$. The covariance of
the centered array converges to the projection onto the
zero-sum hyperplane, and the Lindeberg condition holds by
boundedness of the single-copy count vectors. There are no ties
between different coordinates in the limit. The common shift
does not affect the argmax. Conditional on $G_i=x$, the
probability that $G_i+\mu$ exceeds all other coordinates is
$\Phi(x+\mu)^{m-1}$, which gives (1059.6).

On the zero-sum hyperplane the Gaussian labels have identity
covariance and means $\mu(e_i-u)$. Their pairwise squared
distances are $2\mu^2$, so completing the square gives the
common overlap $e^{-\mu^2/4}=e^{-m\lambda/(2(m-1))}$. The
equal-row-sum amplitude argument in Theorem 1059.1 applies
directly to these densities. It yields the stated center and
radius, including $\lambda=0$. $\square$

The dimension-independent estimate combines the entropy mixture
identity with the square-root derivative and a common preparation.
The sharp example reduces to a simultaneous probability experiment
after an actual partial trace. It uses the single reference and
relative chart specified in Theorem 1059.1.

## 追加锚（本行以下为增补区）

## 1060. Uniform passage from the Hessian to finite states at the near-pure endpoint

Retain the notation of §§1056–1058, including the recentered
products $A_0=Q\otimes B'$ and $R_0=P\otimes B'$,
$W=\sigma-A_0$, $X=\rho-R_0$, and $B'=\operatorname{Tr}_R\sigma$.
The exact loss is $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$, and $H$
denotes its product-center Hessian in the directions $(X,W)$.
Write $S=\sqrt{R_0}$ and $M=(Q^{-1/2}\sqrt P)\otimes I$. Put

$$
 L=(L_S+R_S)^{-1}X,\qquad
 K_1=(L_{\sqrt{A_0}}+R_{\sqrt{A_0}})^{-1}W,\qquad
 G=K_1M,\qquad
 D_{\rm tan}=X-GS-SG^* .
$$

**Theorem 1060.1 (Absolute finite transfer at every environmental ratio).**
There are absolute $p_0,\alpha_0,C>0$ such that in the relative
chart (1057.2), for $p\le p_0$, $1/2\le h<1$, and
$\alpha\le\alpha_0$, one has, whenever $\Delta>0$,

$$
 \begin{aligned}
 \frac{-2\log\mathrm F(\rho,Y)}{\Delta}
     &\le \frac{\mathcal N_{R_0}(D_{\rm tan})^2}{H}+C\alpha,\\
 \left|\frac{\|\rho-Y\|_1^2}{\Delta}
        -\frac{2\|D_{\rm tan}\|_1^2}{H}\right|&\le C\alpha .
 \end{aligned}
 \tag{1060.1}
$$

The constants are independent of $1-h^2$, environmental dimension,
all environmental eigenvalue ratios, and the rate of $\Delta$.
If $\Delta=0$, then $\rho=Y$.

*Proof.* The loss comparison (1057.5) holds with
$\beta=2\alpha/(1-\alpha)$. From (1056.6)–(1056.7) and the
environmental link sum in §1056,

$$
 |e|\,\|K_1\|_2\le C_1\sqrt{p(1+h)H}.
$$

Since $h\ge1/2$ and $q=1-p\ge3/4$ for small $p$, this gives
$\|K_1\|_2\le C_2\sqrt H$. The remaining derivative to estimate
at a collapsing $P$ is $L$.

Write $\Omega_A=\mathrm D\log_A$ and introduce the Hermitian
matrix $X_*=\Omega_{R_0}^{-1}\Omega_{A_0}W$. The exact Hessian
expression in §1056 is a quadratic in $X$ with leading form
$\Omega_{R_0}$ and linear term $-2\operatorname{Re}\langle
X,\Omega_{A_0}W\rangle$. Completing the square gives

$$
 H=\langle X-X_*,\Omega_{R_0}(X-X_*)\rangle
    + H_e(X_*,W).
$$

The last term is nonnegative because the unconstrained
relative-entropy Hessian is nonnegative, as is also explicit
in the square (1056.5). The same scalar logarithmic divided
difference as in (1059.4) bounds the source root derivative of
$X-X_*$ by $\sqrt H/2$ in Hilbert–Schmidt norm.

The root derivative of $X_*$ is bounded by $C_3\|K_1\|_2$.
To see this, let $\lambda_a$ be the high and low eigenvalues
of $P$, let $q_0=q,\ q_1=p$, and write $O_{au}$ for the overlaps
between their ordered eigenvectors. In one environmental block
with weights $b_i,b_j$, use the logarithmic mean
$\mathcal L(x,y)=(x-y)/(\log x-\log y)$ with its continuous
diagonal value. The exact matrix coefficient of $(K_1)_{uv,ij}$
in the $ab,ij$ entry of $(L_S+R_S)^{-1}X_*$ is

$$
 O_{au}\overline{O_{bv}}\,
 \frac{\mathcal L(\sqrt{b_i\lambda_a},\sqrt{b_j\lambda_b})}
      {\mathcal L(\sqrt{b_iq_u},\sqrt{b_jq_v})}.
 \tag{1060.2}
$$

Indeed multiplication by $\Omega_{A_0}$ turns the square-root
derivative entry back into $2/\mathcal L(\sqrt{b_iq_u},
\sqrt{b_jq_v})$ times that entry, and the inverse logarithmic
derivative followed by the other root derivative contributes
$\mathcal L(\sqrt{b_i\lambda_a},\sqrt{b_j\lambda_b})/2$.
The ratio in (1060.2) is at most
$\max(\sqrt{\lambda_a/q_u},\sqrt{\lambda_b/q_v})$ by homogeneity
and coordinate monotonicity of the logarithmic mean, which
follows from its integral of weighted geometric means.
If $a=u,\ b=v$, this is at most $\sqrt2$ from
$\lambda_1\le p$ and $\lambda_0\le1$. Otherwise it is at most
$p^{-1/2}$, and at least one overlap has magnitude at most
$2\sqrt p$ by (1057.7) with $p\le1/4$ and $h\le1$.
Thus all sixteen entries are bounded by an absolute constant.
The bound passes to the whole Hilbert–Schmidt norm by summing the
independent environmental blocks. In particular

$$
 \|L\|_2+\|K_1\|_2\le C_4\sqrt H .
 \tag{1060.3}
$$

For the actual amplitudes use $\sqrt\rho=S+L+E_\rho$ and
$\sqrt\sigma M=S+G+E_Y$. The positive root defect (1050.6)
gives $\|E_\rho\|_2+\|E_Y\|_2\le C_5\beta\sqrt H$, since
$\|M\|\le\sqrt2$. Also $\|L\|_2,\|K_1\|_2\le\beta$
by the relative chart: in an eigenbasis of a center $A$ with
root eigenvalues $s_i$, the derivative on
$A^{1/2}BA^{1/2}$ has entries $s_i s_j B_{ij}/(s_i+s_j)$,
whose Hilbert–Schmidt norm is at most
$\|A^{1/2}B\|_2\le\|B\|_{\rm op}$. Here each center has trace one.

The skew-adjoint horizontal gauge from (1050.7), with $V=G-L$,
satisfies $\|V+ST\|_2^2=\mathcal N_{R_0}(D_{\rm tan})^2/2$
and $\|ST\|_2\le\|V\|_2$. Its bound $\|T\|_{\rm op}\le35\beta$
is independent of the retained spectral ratios. The kernels
and their uniform Fourier integral bound are displayed in
§1050 and allow arbitrary real shifts of the log spectral
variables. Expanding the actual amplitude $\sqrt\sigma M e^T$
against $\sqrt\rho$, with the unitary remainder of (1050.8),
therefore gives

$$
 2(1-\mathrm F)\le
 \left[\sqrt{\mathcal N_{R_0}(D_{\rm tan})^2/2}
       + C_6\beta\sqrt H\right]^2 .
$$

The ungauged amplitudes have distance at most $C_7\beta$, hence
$\mathrm F\ge1-C_8\beta^2$. By (1060.3) and the orthogonal
projection identity in (1050.7), the leading squared term is
at most $C_9 H$. Now $-\log F\le(1-F)/F$ and (1057.5) give
the first bound of (1060.1).

For trace norm, multiply the two actual amplitudes by their
adjoints and expand. The linear difference is $D_{\rm tan}$.
Every other term has trace norm at most $C_{10}\beta\sqrt H$
in total, by the amplitude defect bounds, $\|S\|_2=1$, and
$\|UV^*\|_1\le\|U\|_2\|V\|_2$. Linear derivative norms are both
$O(\sqrt H)$ and $O(\beta)$. Also
$\|D_{\rm tan}\|_1\le2(\|L\|_2+\|G\|_2)=O(\sqrt H)$.
Squaring after the trace norm triangle inequality and using both
inequalities in (1057.5) proves the second bound. If $\Delta=0$,
then $H=0$ and the same amplitude estimates give exact recovery.
$\square$

**Theorem 1060.2 (Sharp near-pure endpoint with bounded environmental ratios).**
Suppose $p\to0$, $h\to1$, $\alpha\to0$ in the chart (1057.2),
and every eigenvalue ratio of $B'$ belongs to $[\eta,\eta^{-1}]$
for fixed $\eta>0$. Along positive losses the limiting upper
coefficients of $-2\log \mathrm F/\Delta$ and
$\|\rho-Y\|_1^2/\Delta$ are respectively $1/2$ and $2$.
Both are attained by faithful states of environmental dimension two.

*Proof.* It suffices to prove the upper Hessian fidelity quotient
$1/2+o_\eta(1)$ uniformly on $\eta\le r\le1$ for (1057.6).
Consider a sequence of normalized links with
$\mathcal H_{e,r}=1$, take $r\to r_0\in[\eta,1]$, and put
$s=\sqrt p$. The comparison $H_{0,r}\le(1+h)H_{e,r}$
and (1056.7) give the compact-ratio bounds
$z_{00}=pd,\ z_{11}=-pd,\ z_{01}=sa,\ z_{10}=sb$ with
$a,b,d$ bounded. The same comparison and (1057.10) on a fixed
middle interval give $J_{00}=O(1)$ and $J_{11}=O(s)$.
Moreover $J_{01}, J_{10}\to0$. For instance near $v=0$ the
remainder to $J_{01}$ in (1057.10) is $O(v+p)$, with bounded
weighted square in the baseline form. The weight
$1/(rqv+pu)$ has divergent mass there. The same argument near
$u=0$ applies to $J_{10}$.

The endpoint intervals force $a,b\to0$. Along any subsequence
where $a,b,d$ converge, at $u=pt$ with fixed $t>0$,
(1057.10) and $\sin\theta/s\to1$ give
$Z'_{10}\to r_0 b/(r_0+t)$. The corresponding denominator divided
by $p$ tends to $t$, since $\lambda_1/p\to0$.
Fatou's lemma on each compact subinterval of $t>0$ bounds
$|b|^2\int r_0^2/(t(r_0+t)^2)\,dt$ by one. This integral
diverges at zero, giving $b=0$. At $v=pt$ the analogous
$Z'_{01}\to a/(1+r_0t)$ and its denominator divided by $p$
tends to $r_0t$, so $a=0$.

In the interior of $u\in(0,1)$, the high and mixed residual
entries of (1057.10) therefore tend to $x= \lim J_{00}$,
$d r_0v/(r_0v+u)$ and $d u/(r_0v+u)$. To keep the scale of the
low diagonal without dividing an error by $\sqrt{1-h^2}$, write
the exact identity

$$
 Z=X-(rvL_P+uR_P)(rvL_Q+uR_Q)^{-1}W .
$$

In the rotated low diagonal the second term divided by
$\sqrt{\lambda_1}$ is $\sqrt{\lambda_1}(rv+u)$ times the
rotated $11$ entry of $(rvL_Q+uR_Q)^{-1}W$. On any compact
subinterval of $(0,1)$ this entry is $O_\eta(p^{-1/2})$, by
the explicit four denominators and $W=z/e$. The scaled term
is thus $O_\eta(\sqrt{1-h^2})$. The normalization of the
integral now bounds $X'_{11}/\sqrt{\lambda_1}$, from which
extract a subsequential limit $f$. Fatou on compact interior
intervals and then exhaustion give

$$
 1\ge J_{r_0}(|x|^2+|d|^2+|f|^2),
 \qquad J_r=\int_0^1\frac{du}{rv+u}.
$$

The two mixed costs sum to $|d|^2/(r_0v+u)$ before integration.

For the return, the forward block of the reference root
derivative $K_1$ in the $Q$ basis tends to the matrix with
sole entry $-d/(1+\sqrt{r_0})$ in position $11$, by the
Sylvester denominators. This also specifies the adjoint block.
In the $P$ basis the forward amplitude derivative is
$O^*K_1 Q^{-1/2} O\sqrt{\Lambda}$, with $O$ the real
rotation taking the $P$ eigenvectors as columns. The columns
of $Q^{-1/2}O\sqrt{\Lambda}$ tend respectively to $(1,1)^{\mathsf T}$
and zero. The second has norm $O(\sqrt{1-h^2})$.
Thus the high diagonal derivative of the return tends to zero.
Its scaled low diagonal derivative also tends to zero, since
dividing the derivative of $GS+SG^*$ there by $\sqrt{\lambda_1}$
leaves only the low-column entries of these amplitude derivatives.
In the mixed entries the return derivatives tend to
$-\sqrt{r_0}d/(1+\sqrt{r_0})$ and $-d/(1+\sqrt{r_0})$,
with the first term from the adjoint amplitude multiplied by
the high root $\sqrt{r_0\lambda_0}$. The source mixed entries
tend to zero. Hence the normalized numerator tends to

$$
 \frac{|x|^2+|f|^2}{1+r_0}
 +\frac{2|d|^2}{(1+\sqrt{r_0})^2}
 \ \le\ \frac12 J_{r_0}(|x|^2+|d|^2+|f|^2)\ \le\ \frac12
$$

by the two logarithmic-mean inequalities of §1057. This proves
the uniform upper bound by subsequences. Global summation
preserves it, including diagonal environmental blocks from the
equal-weight formula. Theorem 1060.1 gives the finite fidelity
bound. The fidelity upper bound on squared full trace distance
then gives the coefficient $2$.

For attainment take $\sigma=Q\otimes I_2/2$ and
$\rho=P\otimes\operatorname{diag}((1+t)/2,(1-t)/2)$, with
$t\to0$. The return is $P\otimes I_2/2$, the true loss is
$t^2/2+O(t^4)$, the squared full trace distance is $t^2$, and
the root fidelity is $1-t^2/8+O(t^4)$. The retained parameters
may approach their endpoint at arbitrary rates within these
faithful data. $\square$

The reduction (1060.1) is uniform even for escaping environmental
ratios. A sharp bound for the remaining directional Hessian with
$h\to1$ and environmental ratios escaping jointly is outstanding.

## 追加锚（本行以下为增补区）

## 1061. The full simultaneous near-pure boundary

Use the finite chart (1057.2) and the notation of §1060.
In particular $k=1-h^2$, $p$ is the smaller eigenvalue of $Q$,
and the actual loss is $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$.

**Theorem 1061.1 (Sharp finite transfer through both environmental crossovers).**
There is a nonnegative function $\omega(p,k)\to0$ as $(p,k)\to(0,0)$
and an absolute constant $C$ such that, for all sufficiently small
$p,k,\alpha$ in the chart (1057.2),

$$
 -2\log \mathrm F(\rho,Y)\le[1/2+\omega(p,k)+C\alpha]\Delta,\qquad
 \|\rho-Y\|_1^2\le[2+4\omega(p,k)+4C\alpha]\Delta .
$$

The bounds hold in all finite environmental dimensions with arbitrary
positive eigenvalue ratios. The leading constants are sharp.
In particular at $N\Delta\to\lambda<\infty$ the sharp lower product
root fidelity is $\exp(-\lambda/4)$.

*Proof.* The finite transfer is (1060.1), and Theorem 1060.2
treats bounded environmental ratios. We prove the remaining
directional upper bound using the exact link forms (1057.6).
Orient the environmental ratio $r\le1$ and normalize
$\mathcal H_{e,r}=1$. In a sequence with $r\to0$ write
$s=\sqrt p$ and $z=(pd,a_*;b_*,-pd)$ in row order, and
write $x=J_{00}$, $j=J_{01}$, $l=J_{10}$.
The baseline comparison (1057.8), the reference derivative
estimate (1056.7), and (1057.10) give the initial bounds

$$
 |d|=O(1),\quad |a_*|=O(\sqrt{p(r+p)}),\quad |b_*|=O(s),\quad
 |x|+|l|=O(1),\quad |j|=O(\sqrt{r+p}),\quad |J_{11}|=O(s).
$$

For the last four bounds one can use the baseline numerator
$\mathcal B_{0,r}\le C\mathcal H_{0,r}$ to bound the raw return
difference, then recover $J$ from its Sylvester return terms.
All constants above are absolute. The proof of (1060.3) also
gives, on the paired link,
$\sum_{a,b}|X'_{ab}|^2/(r\lambda_a+\lambda_b)\le C$.
Indeed that proof works on the two orientations individually
with the same reciprocal rescaling as (1057.6).

On the two windows $2rp\le u\le r/8$ and $8r\le u\le1/4$,
the function $(u-rvp/q)/(rv+u)$ in the baseline term $Z_{10}$
is respectively at most $1/4$ and at least $3/4$ for small
$p,r$. Its weight is comparable to $1/u$ on both windows.
Minimizing over the constant $l$ yields an energy lower bound
$c|d|^2 L_1L_2/(L_1+L_2)$ with
$L_1=\log(1/p)$ and $L_2=\log(1/r)$. Thus $d\to0$.
The divergent mass of that same baseline weight and the bounded
coefficient of $d$ then force $l\to0$. The exact root denominators
give $D_{10}\to0$, hence $D'_{10}\to0$.

We first remove the low diagonal on every escape.
Write $K_W=(\sqrt r L_{\sqrt Q}+R_{\sqrt Q})^{-1}W$ and
$A_{\rm ret}=X-D$ for the derivative of the return in this link.
If $O$ has the eigenvectors of $P$ as columns, then

$$
 (A_{\rm ret})'_{ab}
 =\lambda_b (O^* K_W Q^{-1/2}O)_{ab}
 +\sqrt r\,\lambda_a(O^*Q^{-1/2}K_W O)_{ab}.
 \tag{1061.1}
$$

The entries of $K_W$ in row order are
$O(s|d|),O(1),O(1),O(|d|)$. These bounds and the rotation
angle $O(s)$ give $(A_{\rm ret})'_{11}/\sqrt{\lambda_1}
=O(\sqrt k(|d|+s))$. In the identity
$Z=X-(rvL_P+uR_P)(rvL_Q+uR_Q)^{-1}W$, evaluate the second
term on a compact interior interval of $u$. The entries of
$(rvL_Q+uR_Q)^{-1}W$ there are respectively
$O(s|d|),O(1/\sqrt{r+p}),O(1),O(|d|/s)$.
After rotation, the low diagonal multiplied by
$\sqrt{\lambda_1}(rv+u)$ is $O(\sqrt k(|d|+s))$.
Consequently a subsequential limit $w$ of
$X'_{11}/\sqrt{\lambda_1}$ would contribute
$|w|^2\int du/u$ to the normalized loss by Fatou and interior
exhaustion. Hence $w=0$ and $D'_{11}/\sqrt{\lambda_1}\to0$.

For $r\ge c_0p$ with fixed $c_0>0$, the two nonconstant terms
in $Z_{00}$ in (1057.10) have bounded squared norm with weight
$1/(r+u)$ on $u\le1/2$. For the term with $a_*$ use
$|u a_*/D_{01}|\le C_{c_0}u$. For the other term the integral is
bounded by a constant times
$p r\int_0^{1/2}(rp+u)^{-2}du\le1$. The constant component is
therefore bounded in a weight of mass growing as $\log(1/r)$.
Thus $x\to0$ in this range.

*When $r/p\to\infty$.* The baseline weight in entry $01$ on
$p/r\le v\le1/2$ has mass comparable to $\log(r/p)/r$.
The varying term $d(rv-up/q)/(rv+u)$ there is bounded by
$C|d|(rv+p)$, with bounded squared weighted norm. Hence
$j/\sqrt r\to0$. Extract $a=\lim a_*/\sqrt{pr}$. At
$v=(p/r)t$ for fixed $t>0$, the high entry satisfies
$\sqrt{p/r}Z'_{00}\to-a/(1+t)$ and rotation gives
$Z'_{01}/\sqrt r\to a/(1+t)$. The denominator of the latter
entry divided by $p$ tends to $t$. Keeping its normalized
energy on compact $t$ intervals gives
$1\ge |a|^2\int dt/[t(1+t)^2]$. Exhaustion at zero
forces $a=0$. Now $D'_{00}\to0$ and $D'_{01}/\sqrt r\to0$
by the exact Sylvester entries. In the latter the raw terms
are $j/\sqrt r$, $O(d)$, and $O(pd/\sqrt r)$, and the rotation
error is $O(\sqrt{p/r})$. The numerator tends to zero.

*When $r/p\to c\in(0,\infty)$.* Extract $a=\lim a_*/p$ and
$j_0=\lim j/s$. For fixed interior $u$, put
$f=u/(cv+u)$. Equation (1057.10) gives $Z'_{00}\to-af$
and $Z'_{01}/s\to j_0+af$. In the second entry the denominator
divided by $p$ tends to $cv$. Fatou and exhaustion at $v=0$
force $j_0+a=0$. The sum of these two energies gives

$$
 1\ge |a|^2\int_0^1[f^2/u+(1-f)^2/(cv)]\,du
       =|a|^2\ell_c,\qquad \ell_c=\frac{\log c}{c-1}.
$$

The exact returned derivatives with $g=(1+\sqrt c)^{-1}$
give $D'_{00}\to-ag$ and $D'_{01}/s\to j_0+ag$.
The low diagonal and opposite mixed entry give zero.
The limiting numerator is
$|a|^2[g^2+(1-g)^2/c]=2g^2|a|^2\le1/2$
by $\ell_c(1+\sqrt c)^2\ge4$.

*When $r/p\to0$.* Put $a=a_*/p$, which is bounded. In the
unrotated high entry on $r\le u\le r/p$, the modulus of
$u a_*/D_{01}$ is at most $C|a|pu/r$ and the squared
weighted norm of both varying terms is bounded.
The weight mass is $\log(1/p)+O(1)$, forcing $x\to0$.
On $r/p\le u\le1/2$, the first term differs from $a$ by
at most $C|a|(r/p)/u$, with bounded squared weighted norm.
The second term is also bounded in this norm. Now the
weight mass is $\log(p/r)+O(1)$, forcing $x-a\to0$ and
therefore $a\to0$. It follows that $D'_{00}\to0$.

For entry $01$, the $K_W$ bounds strengthen to
$O(s|d|),O(|a|),O(1),O(|d|)$ in row order. Substitution in
(1061.1) gives

$$
 \frac{|(A_{\rm ret})'_{01}|}{\sqrt{r\lambda_0+\lambda_1}}
 \le C[(1+\sqrt k)|a|+(1+\sqrt{\lambda_1})|d|+s]\longrightarrow0 .
$$

Here the first term of (1061.1) uses
$\lambda_1/\sqrt{r\lambda_0+\lambda_1}\le\sqrt{\lambda_1}$
and the second uses
$\sqrt r/\sqrt{r\lambda_0+\lambda_1}\le C$.
For fixed interior $u$, the $01$ entry of the rotated
$(rvL_Q+uR_Q)^{-1}W$ is $O(|a|/s+|d|+p)$.
Its product with $(r\lambda_0 v+\lambda_1u)/
\sqrt{r\lambda_0+\lambda_1}$ tends to zero. Thus the normalized
source, residual and return difference in this entry have the
same subsequential limits on every compact interior interval.

Let $\eta=r\lambda_0/\lambda_1$, asymptotic to $r/(pk)$.
If $\eta$ tends to a positive finite $\eta_0$, the normalized
weight of this entry integrates to
$(1+\eta_0)\log(\eta_0)/(\eta_0-1)$.
If it tends to zero or infinity, the limiting weight is
$1/u$ or $1/v$, which has infinite integral.
Fatou and exhaustion therefore bound the limiting numerator
by

$$
 \phi(\eta_0)=\frac{\eta_0-1}{(1+\eta_0)\log\eta_0},
 \quad \phi(1)=1/2,\qquad \phi(0)=\phi(\infty)=0.
$$

This is at most $1/2$ by the logarithmic-mean bound.

The bounded ratios and the three escaping cases are
subsequentially exhaustive, with reciprocity for $r>1$.
This yields a joint modulus $\omega(p,k)$ for the supremum
of the normalized quotient. The absolute bound on the
quotient follows already from (1060.3) and the gauge
projection. Summing the links uses identical physical weights
for the numerator and loss as in §1057. Now (1060.1) and the
fidelity upper bound for squared full trace distance give the
two assertions. The commuting construction in Theorem 1060.2
attains both coefficients along arbitrary joint limits.
Multiplicativity gives the product result with the same
attaining family. $\square$

**Proposition 1061.2 (A faithful attaining family in the smaller crossover).**
The profile $\phi(\eta)$ for $r/p\to0$ is attained for each
fixed $\eta\in(0,\infty)$ by a two-dimensional environment,
with $W=0$. At $\eta=1$ the actual finite fidelity has an
elementary exact form, and the squared full trace coefficient
on this family tends to zero.

*Proof.* Set $r=\eta\lambda_1/\lambda_0$ and take
$B=\operatorname{diag}(r,1)/(1+r)$, $\sigma=Q\otimes B$.
Use the $P$ eigenbasis and perturb $R_0=P\otimes B$ across
$(\text{high},0)$ and $(\text{low},1)$, together with the
adjoint entry. This Hermitian perturbation has zero retained
partial trace. Its relative chart radius can be chosen
arbitrarily small and it is faithful for radius less than
one. The actual return is $R_0$. The Hessian ratio in this
single link is the inverse of $(r\lambda_0+\lambda_1)$ times
the reciprocal logarithmic divided difference at
$(r\lambda_0,\lambda_1)$, exactly $\phi(\eta)$.
At each choice of the faithful scales take a sufficiently
small positive displacement to approximate this directional
value to arbitrary precision.

At $\eta=1$ one has $B=\operatorname{diag}(\lambda_1,\lambda_0)$.
The affected two eigenvalues of $R_0$ both equal $a=\lambda_0\lambda_1$.
With off-diagonal perturbation $ta$, $|t|<1$, these become
$a(1+t),a(1-t)$, so

$$
 \begin{aligned}
 \Delta&=a[(1+t)\log(1+t)+(1-t)\log(1-t)],\\
 \mathrm F(\rho,Y)&=1-a[2-\sqrt{1+t}-\sqrt{1-t}],\\
 \|\rho-Y\|_1^2&=4a^2t^2 .
 \end{aligned}
$$

For $p,k,t\to0$ the first two expressions give fidelity score
$1/2+o(1)$ and the third gives trace score $o(1)$.
$\square$

## 追加锚（本行以下为增补区）

## 1062. Retained drift and sharp comparison with the actual ordinary return

**Correction to Corollary 1058.3.** Its finite formula applies to
labels whose retained states coincide exactly. For the ordinary
Petz return of the equal-weight family (1057.25), the retained
state generally differs from $P$. The finite drift is given below.
The sharp critical-window value in Corollary 1058.3 still holds for
the actual binary experiment. The comparison below uses its
two distinct finite retained states.

**Proposition 1062.1 (Exact retained drift and binary critical radius).**
Let $0<h<1$ be fixed, $0<p<1/2$, $q=1-p$, $Q=\operatorname{diag}(q,p)$
and $P=Q+h\sqrt{pq}C$, with $C$ the off-diagonal Pauli matrix.
Use the attaining equal-weight direction of (1057.14)–(1057.25)
in the diagonal flag basis. Explicitly set

$$
 \begin{gathered}
 W=wC,\quad w=-1/(A_hh\sqrt q),\quad
 J=\operatorname{diag}(1,-2\sqrt p/A_h),\quad X=J+W,\\
 \sigma_t=(Q\otimes I_2+t W\otimes Z)/2,\qquad
 \rho_t=(P\otimes I_2+t X\otimes Z)/2,\qquad Z=\operatorname{diag}(1,-1).
 \end{gathered}
$$

For every sufficiently small nonzero $t$ the actual return $Y_t$
has retained state

$$
 M_t=\operatorname{Tr}_E Y_t=P-\eta_t C,\qquad
 \eta_t=\frac{h(1-2\sqrt{pq})t^2 w^2}
 {(\sqrt{pq}+\sqrt{pq-t^2w^2})(1+2\sqrt{pq-t^2w^2})}>0 .
 \tag{1062.1}
$$

There are faithful sequences $p\to0$, $t\to0$ and
$N\Delta_t\to\lambda>0$ on which the optimal binary reverse
root-infidelity from $\{P^{\otimes N},M_t^{\otimes N}\}$ to
$\{\rho_t^{\otimes N},Y_t^{\otimes N}\}$ tends to

$$
 1-\sqrt{(1+e^{-C_h\lambda/2})/2}.
$$

This is the largest possible limiting binary error in the
fixed-interior chart of Corollary 1058.2.

*Proof.* Both physical block states are faithful for small $t$
at each $p$, and their exact retained marginals are $P,Q$.
For signs $s=\pm1$ the return blocks are $Y_s/2$, where
$Y_s=\sqrt{Q+stW}(I+hC)\sqrt{Q+stW}$. The positive two by two
square-root formula is $\sqrt B=(B+\sqrt{\det B}I)/
\sqrt{\operatorname{Tr}B+2\sqrt{\det B}}$. With
$d=\sqrt{pq-t^2w^2}$ it gives that the contribution from $C$
after averaging the signs is
$[(d+2pq)/(1+2d)]C$. The other part averages to $Q$.
Subtracting from $P$ and rationalizing $\sqrt{pq}-d$ proves
(1062.1).

Use the sharp family in §1057 and let
$f_t=\mathrm F(\rho_t,Y_t)$. At each fixed $p$, the loss is
$\Delta_t=t^2H_p/2+o_p(t^2)$ with $H_p>0$ for small $p$,
and the fidelity coefficient tends to $C_h$ as $t\to0$ and
then $p\to0$. Thus one can choose a diagonal sequence with
$f_t^N\to c=e^{-C_h\lambda/2}$, $N=\lceil\lambda/\Delta_t\rceil$.
Also $1-\mathrm F(P,M_t)=O_p(t^4)$ by (1062.1) and the
faithful Bures expansion at each fixed $P$. The trace distance
$\tau_N=\tfrac12\|P^{\otimes N}-M_t^{\otimes N}\|_1$
is at most $\sqrt{1-\mathrm F(P,M_t)^{2N}}=O_p(t)$.
The diagonal choice can enforce $\tau_N\to0$ and the chart
radii tending to zero simultaneously.

For a finite experiment with retained outputs within trace
distance $\tau$ of a selected output, any reverse channel has
all its decoded states within $\tau$ of one common preparation.
The change of fidelity when replacing by that preparation
is bounded by $\sqrt{2\tau}$, since
$|\mathrm F(A,B)-\mathrm F(A,B')|\le
\|\sqrt B-\sqrt {B'}\|_2\le\sqrt{\|B-B'\|_1}$ by the
trace norm inequality, Schatten Hölder and Powers–Størmer.
Thus its optimum differs from the optimal constant-preparation
error by at most $\sqrt{2\tau}$. The binary constant-preparation
value follows from the purification midpoint in Corollary 1058.3,
independent of the retained outputs. This gives the claimed
attainment for the actual experiment. A constant decoder is
admissible in the full class, and the upper bound in Corollary
1058.2 supplies the sharp largest limiting error.
$\square$

**Theorem 1062.2 (Exact common fidelity for three tensor-product labels).**
For any four densities $A,B,C,D$, let
$S_0=A\otimes B$, $S_1=C\otimes B$ and $S_2=A\otimes D$.
Put $a=\mathrm F(A,C)$, $b=\mathrm F(B,D)$. The optimal constant
preparation has worst-label root fidelity

$$
 \max_Z\min_i\mathrm F(S_i,Z)
     =\sqrt{\frac{(1+a)(1+b)}{3+a+b-ab}}.
 \tag{1062.2}
$$

For $a,b<1$ this is strictly smaller than the best worst-label
fidelity for the hardest two-label restriction.

*Proof.* For general labels let $G_{ij}=\mathrm F(S_i,S_j)$.
Fix any $Z$ and independently choose purifications of each $S_i$
with positive overlaps $\mathrm F(S_i,Z)$ with a purification of
$Z$. For probability weights $\pi$, the norm of their weighted
sum is at most $\sqrt{\pi^{\mathsf T}G\pi}$ by the pairwise
overlap bounds. Its overlap with the purification of $Z$
dominates the minimum of the label fidelities. For the stated
tensor products, choose pairwise optimal purifications of
$(A,C)$ and $(B,D)$, and take their respective tensor products.
They realize simultaneously the real Gram matrix

$$
 G=\begin{pmatrix}1&a&b\\a&1&ab\\b&ab&1\end{pmatrix}.
$$

The weights $\pi=(1-ab,1+b,1+a)/(3+a+b-ab)$ obey
$G\pi=v\mathbf1$ where $v=(1+a)(1+b)/(3+a+b-ab)$.
The normalized sum of these compatible purifications with
weights $\pi$ has overlap $\sqrt v$ with each one. Its
reduced state reaches the upper bound. For the hardest pair
the squared optimal fidelity is $(1+ab)/2$. Its difference
from $v$ is $(1-a)(1-b)(1-ab)/(2(3+a+b-ab))$.
$\square$

**Corollary 1062.3 (A strict three-label gap with the physical drift).**
Use the family in Proposition 1062.1 and append an erased qubit
with $B=I_2/2$. For $f=f_t>1/\sqrt2$ set
$u=2f\sqrt{1-f^2}$ and $B_u=\operatorname{diag}(1+u,1-u)/2$.
Take the one common reference $\Sigma_t=\sigma_t\otimes B$ and
the physical labels

$$
 S_0=Y_t\otimes B,\qquad S_1=\rho_t\otimes B,\qquad
 S_2=Y_t\otimes B_u.
$$

The actual retained labels are $M_t,P,M_t$. On the sharp
critical sequence, the optimal common reverse root-infidelity
tends to $1-\sqrt{(1+c)/(3-c)}$, where $c=e^{-C_h\lambda/2}$.
The hardest pair has smaller limiting error
$1-\sqrt{(1+c^2)/2}$.

*Proof.* The ordinary return of $P$ for $\Sigma_t$ is $S_0$.
The output states follow from partial trace. By the bias
choice $\mathrm F(B,B_u)=f$. Regrouping the $N$ copies gives
the tensor experiment of Theorem 1062.2 with $a=b=f^N$.
Its constant-preparation value bounds the actual error from
above, and the drift comparison in Proposition 1062.1 gives
a lower bound differing by at most $\sqrt{2\tau_N}$.
Every pair has the same comparison and the pairwise overlaps
are $f^N,f^N,f^{2N}$. The limits and the strict inequality now
follow from (1062.2).

For an exact finite collapse, replace the return label in the
displayed three sources by $\bar Y_t=Y_t+\eta_t C\otimes I_2/2$
and choose the bias from $\mathrm F(\bar Y_t,\rho_t)$.
This is a faithful physical density for sufficiently small $t$
at each $p$, and its retained state is exactly $P$.
The reference remains $\Sigma_t$, whose ordinary return of
$P$ is $Y_t\otimes B$. The exact common error of the repaired
experiment is (1062.2) with the corresponding product overlap.
Since the repair has vanishing product trace distance to
$Y_t$ along a suitable diagonal choice by the same quadratic
fidelity expansion, it has the same critical-window value.
$\square$

A rational fixture with $p=1/101$, $h=1/2$, $t=10^{-12}$,
$N=10^{24}$, $W=-(7/4)C$, and
$J=\operatorname{diag}(1,-7/40)$ verifies a finite strict gap
greater than $1/100$ for the actual retained experiment.
The replay encloses the true two by two block overlaps and the
retained drift with outward rational bounds.
[Exact replay](../petz-three-label-1062/replay.py)

## 追加锚（本行以下为增补区）

## 1063. A sharp coherence contribution for block-diagonal references

Let $\mathcal P$ be an environmental pinching (tensored with the retained
identity), let $\mathcal P\sigma=\sigma$, and let
$\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. Define
$\rho_0=\mathcal P\rho$ and use the actual retained output pair $P,Q$ and
ordinary return $Y=\sqrt{\sigma}(Q^{-1/2}PQ^{-1/2}\otimes I)\sqrt{\sigma}$.
Supported inverses are understood. Both the retained outputs and $Y$
are the same for the pair with source $\rho_0$. In particular
$\mathcal P Y=Y$. Write

$$
 \chi=D(\rho\Vert\rho_0),\qquad
 \Delta_0=D(\rho_0\Vert\sigma)-D(P\Vert Q),\qquad
 e=\|\rho-Y\|_1,\quad e_0=\|\rho_0-Y\|_1,\quad F_0=\mathrm F(\rho_0,Y).
$$

The actual loss is $\Delta=\Delta_0+\chi$ by the entropy identity
in Proposition 1018.2. All trace norms here are unhalved.

**Theorem 1063.1 (A dimension-independent weighted coherence bound).**
One has the finite estimate

$$
 e^2\le [8(1-F_0)+2\chi]\,
          [1+2e_0+\tfrac43\sqrt{2\chi}].
 \tag{1063.1}
$$

If $\mathcal P$ has $m\ge2$ blocks, one also has

$$
 e^2\le8(1-F_0)+\frac{2\chi}{I(m-1)},\qquad
 I(s)=\int_0^1\frac{1-t}{1+(s-1)t}\,dt.
 \tag{1063.2}
$$

Consequently, for two or three environmental blocks the finite diagonal
estimate $-2\log F_0\le(3/2)\Delta_0$ implies $e^2\le6\Delta$ for any
supported source. For arbitrary numbers and dimensions of blocks,
on a sequence with $\Delta\to0$, $\chi/\Delta\to\theta$, and
$-2\log F_0\le (K+o(1))\Delta_0$ with finite $K$, one has

$$
 \limsup\frac{e^2}{\Delta}\le4K(1-\theta)+2\theta .
 \tag{1063.3}
$$

*Proof.* Let $H=\operatorname{sign}(\rho-Y)$,
$D=\mathcal P H$, and $O=H-D$. Put $B=(\rho_0+Y)/2$.
The two parts of the exact Helstrom bias are
$x=\operatorname{Tr}D(\rho_0-Y)$ and
$y=\operatorname{Tr}O(\rho-\rho_0)$. They sum to $e$.
Define $v_d=\operatorname{Tr}BD^2$ and
$v_o=\operatorname{Tr}BO^2$. The cross terms vanish under
$\mathcal P$, as $D$ is block diagonal and $\mathcal P O=0$.
Hence $v_d+v_o=\operatorname{Tr}BH^2\le1$.

Choose Hilbert–Schmidt amplitudes $A_0,A_1$ for $\rho_0,Y$
with real overlap $F_0$, by the fidelity variational identity.
Then $x=\operatorname{Re}\langle A_0-A_1,D(A_0+A_1)\rangle$.
The first vector has squared norm $2(1-F_0)$, and the squared
norm of the second is at most
$2\operatorname{Tr}D^2(\rho_0+Y)=4v_d$.
Thus $|x|\le\sqrt{8(1-F_0)v_d}$.

Let $Z=\rho-\rho_0$, $S_t=\rho_0+tZ$, and
$G_{S_t}(Z)=\operatorname{Tr}Z\,\mathrm D\log_{S_t}[Z]$.
On the support of $\rho_0$ this form is positive definite for $t<1$.
The inverse of the logarithmic derivative has scalar logarithmic
means in an eigenbasis of $S_t$. These means are bounded by the
arithmetic means, so duality gives
$y^2\le G_{S_t}(Z)\operatorname{Tr}S_t O^2$. For a compression of
$O$ to that support the same upper bound holds, since its square
is bounded by the compression of $O^2$.
Taylor's integral formula for the entropy yields
$\chi=\int_0^1(1-t)G_{S_t}(Z)dt$. When $\rho$ is singular this identity
follows by first stopping the segment short of $t=1$ and then taking
the limit. Specifically for an endpoint $s<1$ the integral has kernel
$(s-t)_+$, which increases to $(1-t)$, while the entropy converges on
the support of $\rho_0$. Applying weighted Cauchy–Schwarz to the
reciprocal denominators gives

$$
 y^2\le 2\chi\operatorname{Tr}\!\left[\frac{2\rho_0+\rho}{3}\,O^2\right].
 \tag{1063.4}
$$

If a denominator vanishes for an interior $t$, then $y=0$ by
the same duality and the estimate holds directly.
Now $\|O\|_{\mathrm{op}}\le2$. Since
$(2\rho_0+\rho)/3-B=(\rho_0-Y)/2+Z/3$ and
$\|Z\|_1\le\sqrt{2\chi}$ by Pinsker, the trace on the right of
(1063.4) is bounded by $v_o+2e_0+(4/3)\sqrt{2\chi}$.
Summing the bounds on $|x|,|y|$ and applying Cauchy–Schwarz
with $v_d+v_o\le1$ proves (1063.1).

For the other estimate let $\Pi_i$ be the projections of the
pinching. At each output row $i$, the vector
$\Pi_i O\sqrt\rho$ is the sum of the $m-1$ off-diagonal terms
$\Pi_i H\Pi_j\sqrt\rho$ for $j\ne i$. Cauchy–Schwarz in each row gives
$\operatorname{Tr}\rho O^2\le(m-1)\operatorname{Tr}\rho_0 O^2$.
In the integral for $\chi$ one may therefore bound the denominator
by $[1+(m-2)t]\operatorname{Tr}\rho_0 O^2$.
This gives $y^2\le\chi\operatorname{Tr}\rho_0 O^2/I(m-1)
\le2\chi v_o/I(m-1)$. Combining with the bound on $x$ proves (1063.2).
The values $I(1)=1/2$ and $I(2)=2\log2-1>1/3$ give the finite
consequence for two and three blocks. For (1063.3) use
$8(1-F_0)\le4[-2\log F_0]$ and
$e_0\le 2\sqrt{1-F_0^2}=O(\sqrt{\Delta_0})$. $\square$

**Corollary 1063.2 (A strict-score necessary condition after pinching).**
For a retained qubit and $\Delta\to0$, let $\chi/\Delta=\theta$.
If $e^2>(6+\eta)\Delta$ for a fixed $\eta>0$, then eventually

$$
 \frac{-2\log F_0}{\Delta_0}
 \ \ge\ \frac{6+\eta/2-2\theta}{4(1-\theta)}>\frac32 .
 \tag{1063.5}
$$

*Proof.* The dimension-independent retained-qubit estimate
$e_0^2\le10\Delta_0$ of Theorem 741.1 and $\chi\le\Delta$ bound the
second factor of (1063.1) by $1+O(\sqrt{\Delta})$. Rearrangement
gives (1063.5). If $\Delta_0=0$, equality in data processing
gives $\rho_0=Y$ and (1063.1) excludes the strict score at small
$\Delta$. With zero fidelity the lower bound in (1063.5) holds
in the extended sense. $\square$

**Proposition 1063.3 (Attainment at any coherence fraction).**
For every $\theta\in[0,1]$, the bound (1063.3) with $K=3/2$ is
attained by physical retained-qubit pairs with four one-dimensional
environmental blocks. The displayed limiting value is
$6(1-\theta)+2\theta$.

*Proof.* Take the equal-weight sharp-six physical family of
§1056, using its two diagonal environmental flag positions.
Denote its source, reference, loss and residual by
$\rho_6,\sigma_6,\delta_6,e_6$. Thus $\delta_6\to0$,
$e_6^2/\delta_6\to6$ and its ordinary fidelity loss ratio tends
to $3/2$. Use its actual varying retained marginals $P,Q$ on
another two-position environment with reference $Q\otimes I_2/2$
and source $P\otimes(I_2+tX_2)/2$, where $X_2$ is the off-diagonal
Pauli matrix on the new positions. Their retained states are
exactly the same $P,Q$. Pinching the two new positions gives
source and ordinary return both equal to $P\otimes I_2/2$.
The coherence loss there is
$\delta_2(t)=[(1+t)\log(1+t)+(1-t)\log(1-t)]/2$ and the full
trace residual is $|t|$, giving $t^2/\delta_2\to2$.
Both components are faithful at small amplitudes.

Take the common direct-sum weight
$\lambda=6(1-\theta)/(6(1-\theta)+2\theta)$ on the first
experiment and $1-\lambda$ on the second. The blocks of the
ordinary return scale with those exact weights because the
retained likelihood is shared. For $0<\theta<1$ choose $t>0$
so that $\delta_2(t)=\theta\lambda\delta_6/
[(1-\theta)(1-\lambda)]$. This is possible by monotonicity near
zero. The total loss is $\lambda\delta_6+(1-\lambda)\delta_2$
and the pinching loses precisely $(1-\lambda)\delta_2$.
The pinched-label fidelity is the weighted sum of the original
first-block fidelity and one. Its logarithmic ratio tends to
$3/2$ against $\Delta_0=\lambda\delta_6$. The full residual
is $\lambda e_6+(1-\lambda)|t|$. Dividing by the square root
of the total loss gives the limit
$\sqrt{6\lambda(1-\theta)}+\sqrt{2(1-\lambda)\theta}$.
Our choice of $\lambda$ makes its square equal to the claimed
value. At the endpoints use the respective component and,
if needed, split either position into positive identical
copies to keep the four-position description. $\square$

## 追加锚（本行以下为增补区）

## 1064. Loss compensation when merging nearly coincident Petz Kraus factors

Use the ordinary Petz score $S=e^2/\Delta$ for a retained qubit,
where $e=\|\rho-Y\|_1$, $Y=\mathcal R_{\sigma,\operatorname{Tr}_E}(P)$
and $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$. The retained marginals are
$P=\operatorname{Tr}_E\rho$ and $Q=\operatorname{Tr}_E\sigma$.
This section uses the actual recomputed return $Y_{\mathcal C}$ after
an environmental channel $\mathcal C$, and writes $\Delta_{\mathcal C}$
and $S_{\mathcal C}$ for its loss and score.

**Theorem 1064.1 (A physical two-output merge with loss-scale drift and rising score).**
Fix $0<f<1$ and a finitely supported positive profile $a_j$ in a compact
subinterval of $(0,\infty)$ with probabilities $w_j>0$. Put
$A=\sum_j w_j a_j^2$, $\mu=\sum_j w_j a_j$,
$\eta=\mu/\sqrt A$ and $v=1-\eta^2$. If the profile is nonconstant,
there are faithful finite-dimensional source and reference states,
with arbitrarily many environmental flags, and a two-output flag
merge $\mathcal C$, such that as $x\downarrow0$,
$$
 \begin{aligned}
 \Delta &\sim x^2,\qquad
 \Delta_{\mathcal C}/\Delta\to\eta^2,\qquad
 S,S_{\mathcal C}\to4f,\\
 S_{\mathcal C}-S
     &=4\sqrt f(1-f)(\eta^{-1}-1)x+o(x),\\
 \|\mathcal C(Y)-Y_{\mathcal C}\|_1/\sqrt\Delta
     &\to2\sqrt f(1-\eta).
 \end{aligned}
$$

The ordinary reference decoder $\mathcal D$ for $\mathcal C$ satisfies
$\mathcal D(Y_{\mathcal C})=Y$ exactly and
$$
 \|\rho-\mathcal D\mathcal C(\rho)\|_1/\sqrt\Delta
     \longrightarrow 2\sqrt f\sum_j w_j|1-a_j\mu/A|>0.
$$

The fine Kraus matrices in the merged cell, divided by $\sqrt{w_j}$,
have operator-norm diameter $O(x^2)=o(\sqrt\Delta)$. Thus a diameter
bound at a scale smaller than the square root of the loss permits a
nonzero recomputation drift at that scale. The loss decreases by the
precise leading fraction that compensates the contrast reduction.

**Proof.** Use the high and low retained coordinates $H,L$.
Set $t=x^2$, $s=x^{24}$, $D_s=\operatorname{diag}(1,s)$,
$Q=D_s/(1+s)$ and initially $P=|L\rangle\langle L|$. Let
$$
 M_j=w_j\begin{pmatrix}t^2a_j^2&ta_j x\\ta_jx&f+x^2\end{pmatrix},\qquad
 M_0=I-\sum_{j>0}M_j .
$$

All effects are positive definite for small $x$. Write
$b_0=1-t^2A$, $c_0=-t\mu x$, $d_0=1-f-x^2$ and
$f_0=d_0-c_0^2/b_0$. Put $F=f+f_0$. Take $\sigma$ with blocks
$B_j=Q^{1/2}M_jQ^{1/2}$, and $\rho$ with blocks $\alpha_jP$,
where $\alpha_0=f_0/F$ and $\alpha_j=w_j f/F$ for $j>0$.
These states have the stated retained marginals. The environmental
Kraus maps $|g\rangle\langle j|$ for $j>0$ and $|0\rangle\langle0|$
merge the active flags and preserve the pad.

For an effect $M=\left(\begin{smallmatrix}b&c\\c&d\end{smallmatrix}\right)$
let $h=d-c^2/b$ and $H_s=D_s^{1/2}M D_s^{1/2}$. The ordinary Kraus
matrix is
$$
 K(M)=\sqrt{H_s}D_s^{-1/2}
 =\frac{\begin{pmatrix} b+\sqrt{sbh}&c\\
                 \sqrt s\,c&\sqrt s\,d+\sqrt{bh}\end{pmatrix}}
              {\sqrt{b+sd+2\sqrt{sbh}}}.
$$

In particular $K(M)^*K(M)=M$. The Schur values after removing the
scalar weight from each active block are all $f$. The merged block
has effect $M_g=\sum_{j>0}M_j$ with Schur value $f+v x^2$.
Factoring $\sqrt b$ from the displayed denominator gives
$$
 \begin{aligned}
 K(M_j)/\sqrt{w_j}
     &=\begin{pmatrix}t a_j&x\\0&\sqrt f\end{pmatrix}+O(x^{10}),\\
 K(M_g)&=\begin{pmatrix}t\sqrt A&\eta x\\0&\sqrt{f+v x^2}\end{pmatrix}
            +O(x^{10}),\\
 K(M_0)&=\begin{pmatrix}\sqrt{b_0}&c_0/\sqrt{b_0}\\0&\sqrt{f_0}\end{pmatrix}
            +O(x^{10}).
 \end{aligned}
$$

The errors are uniform in the number and weights of the flags for
the fixed profile interval and $f$. After factoring the weights,
each active $H_s$ has larger eigenvalue $b+O(x^{26})$, with weight
$O(x^{22})$ in the low coordinate. Its determinant is $sbh$.
The low logarithm expectation is therefore
$\langle L,\log H_s\,L\rangle=\log(sh)+O(x^{22}|\log x|)$.
The pad gives a smaller error since $b_0$ is bounded away from zero.
The retained entropy subtraction cancels $\log s-\log(1+s)$,
and each active block's $\log w_j$ cancels with the source weight
term. Thus the true losses satisfy
$$
 \Delta=-\log F+O(x^{22}|\log x|),\qquad
 \Delta_{\mathcal C}=-\log F-(f/F)\log(1+v x^2/f)
                                     +O(x^{22}|\log x|).
$$

In particular they are $x^2+O(x^4)$ and $\eta^2 x^2+O(x^4)$.
For each block, a residual $\alpha P-|u\rangle\langle u|$ has norm
$\sqrt{(\alpha-\|u\|^2)^2+4\alpha|u_H|^2}$. Apply this to the displayed
ordinary return vectors $K(M)L$. The total active norm is
$2\sqrt f\,x+O(x^3)$ before the merge and $2\sqrt f\,\eta x+O(x^3)$
after it. The pad gives $(1-f)x^2+O(x^4)$ in both cases. Squaring
and dividing by the true losses gives the stated score difference.
The forward drift has equal trace in both merged blocks by
$K(M)^*K(M)=M$. Its off-diagonal difference is
$\sqrt f(1-\eta)x+O(x^3)$ and the diagonal difference is $O(x^2)$,
giving the drift asymptotic.

The ordinary decoder for the merged block uses the branch matrices
$U_j=\sqrt{B_j}B_g^{-1/2}=K(M_j)K(M_g)^{-1}$, and it fixes the pad.
The adjoint squares sum to identity and cancellation gives
$\mathcal D(Y_{\mathcal C})=Y$. Put $z_j=1-a_j\mu/A$.
Inverting the triangular comparison matrices gives
$$
 U_j/\sqrt{w_j}
 =\begin{pmatrix}
 a_j/\sqrt A & x z_j/\sqrt{f+vx^2}\\
 0 & \sqrt f/\sqrt{f+vx^2}
 \end{pmatrix}+O(x^6).
$$

The error follows by the inverse identity and inverse norms $O(x^{-2})$.
On applying these branches to $(f/F)P$, the residual off-diagonal
entry has absolute value $w_j\sqrt f\,|z_j|x+O(w_jx^2)$, and
the diagonal entries are $O(w_jx^2)$. Summing norms gives the decoder
asymptotic, with positivity from $\sum_j w_j z_j^2=v>0$.

To make the source faithful, replace it by
$\rho_\epsilon=(1-\epsilon)\rho+\epsilon\sigma$ with $\epsilon=x^6$.
Each residual, forward drift and decoder error scales by $1-\epsilon$,
since the reference is fixed and the maps are linear. Using the two
mixture Holevo informations before and after the retained trace gives
$0\le(1-\epsilon)\Delta-\Delta_\epsilon\le h_2(\epsilon)$,
where $h_2$ is binary entropy. The same argument applies after the
merge, and $h_2(x^6)=O(x^6|\log x|)$ preserves the strict score
coefficient. This proves the assertions for faithful inputs, with
source rank twice the number of input flags. $\square$

The regime in Theorem 1064.1 has limiting score $4f<4$. It shows how
loss can pay for a recomputation or reconstruction error when the
reference spectrum and loss vanish together. The compression problem
restricted to actual scores exceeding six remains open.

## 追加锚（本行以下为增补区）

## 1065. The sharp moving-weight deficit on the aligned ordinary Petz boundary

Use the opposite-pure aligned classical-flag boundary of
[Volume IV §351](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_IV.md#351-arbitrary-coherent-environments-at-the-opposite-pure-boundary).
Let $a,b$ be positive probability laws on any finite flag set,
$r_i=\sqrt{b_i/a_i}$, $D=D(a\Vert b)>0$, and use $\mathbb E$ for
expectation under $a$. For complex $g_i$ and real $v_i$ with both
sums zero, define
$$
 \begin{aligned}
 d_i&=a_i(1-r_i)+g_i/r_i,\qquad N=\sum_i\sqrt{4|d_i|^2+v_i^2},\\
 L&=D+\sum_i |g_i|^2/b_i+\sum_i v_i^2/(2a_i),\qquad
 C(a,b)=\sup_{g,v}N^2/L .
 \end{aligned}
$$

**Theorem 1065.1 (Sharp quadratic deficit with moving flag weights).**
Take $s_i\in\{-1,1\}$ and let $u_i=b_i/a_i-1
=\epsilon s_i+\epsilon^2 V_i$, where $\epsilon>0$,
$|V_i|\le K$ and $\mathbb E(su)=\epsilon$. Put
$\theta=\mathbb E s/\epsilon=-\mathbb E V$. Uniformly as
$\epsilon\downarrow0$ with fixed $K$,
$$
 C(a,b)=6-\epsilon^2\left[
  2\operatorname{Var}_a(V)+6(\theta+17/36)^2+35/216
 \right]+O_K(\epsilon^3).
$$

The optimal contrast permits all complex coherence directions subject
to the exact marginal sums. The number of flags and their positive
weights can vary with $\epsilon$. The universal coefficient $35/216$
within this class is attained in the limit by two sign groups, which
may have arbitrarily many individual flags.

**Proof.** For each block, write its trace norm as the maximum pairing
with $(x_i,z_i)$ where $x_i$ is complex, $z_i$ is real, and
$|x_i|^2+z_i^2\le1$. The pairing is
$2\operatorname{Re}(\overline{x_i}d_i)+z_i v_i$.
Projecting the linear coefficients onto the constraints
$\sum_i g_i=\sum_i v_i=0$ in the two quadratic metrics in $L$,
and maximizing the resulting linear functional plus its constant
over $g,v$, gives
$$
 C(a,b)=\max\left\{
 \frac{4(\operatorname{Re}\mathbb E[(1-r)x])^2}{D}
 +4(\mathbb E|x|^2-|\mathbb E(rx)|^2)
 +2(\mathbb E z^2-(\mathbb E z)^2)\right\}
$$

over these block contractions. The maximization uses the identity
$\sup_h(c+\langle \ell,h\rangle)^2/(D+\|h\|^2)=c^2/D+\|\ell\|^2$.
The case $c=0$ follows by increasing the scale of $h$. Sign reversal of
the block contractions supplies the absolute pairing. In particular
$$
 C(a,b)\le4+4\max_{|X_i|\le1}q(X),\qquad
 q(X)=\frac{(\mathbb E[(1-r)X])^2}{D}-(\mathbb E(rX))^2 .
$$

Here $X=\operatorname{Re}x$. The omitted terms are nonpositive since
$|x|^2+z^2\le1$. Write $A=\mathbb E[(1-r)s]$ and $B=\mathbb E(rs)$.
The amplitude conditions give $\mathbb E(sV)=0$ and
$\mathbb E s=-\epsilon\mathbb E V$. Uniform Taylor expansions yield
$D/\epsilon^2\to1/2$, $\mathbb E(1-r)^2/\epsilon^2\to1/4$,
$A/\epsilon\to-1/2$ and $B\to0$.
For any maximizer $X$, Cauchy–Schwarz bounds $q(X)$ by
$\mathbb E(1-r)^2/D$, while $q(X)\ge q(s)\to1/2$.
After a possible sign reversal,
$\mathbb E[(1-r)X]/D=-\epsilon^{-1}(1+o_K(1))$ and
$\mathbb E(rX)=o_K(1)$. The derivative of $q$ in coordinate $i$,
divided by $2a_i$ and multiplied by $s_i$, is therefore
$1/2+o_K(1)$ uniformly. It is strictly positive, which forces
$X_i=s_i$ by the optimality inequalities on the cube. The bound
is attained by the contraction $x=s,z=0$. Equivalently the
optimizing physical coherence is
$g_i=(D/A)b_i(s_i/r_i-B)$ with $v_i=0$. Thus $C=4+4A^2/D-4B^2$.

Expanding the three scalar functions gives
$$
 \begin{aligned}
 D&=\epsilon^2/2+\epsilon^4\bigl(\mathbb E V^2/2+2\theta/3+1/4\bigr)
                +O_K(\epsilon^5),\\
 A&=-\epsilon/2-\epsilon^3(\theta/8+1/16)+O_K(\epsilon^4),\\
 B&=\epsilon(\theta+1/2)+O_K(\epsilon^3).
 \end{aligned}
$$

For instance the exact normalization and amplitude conditions give
$\mathbb E u^2=\epsilon^2+\epsilon^4\mathbb E V^2$ and
$\mathbb E u^3=-2\epsilon^4\theta+O_K(\epsilon^5)$.
Substituting gives the deficit coefficient
$2\mathbb E V^2+4\theta^2+17\theta/3+3/2$, which completes
to the displayed square. For sharpness choose the two sign masses
$a_\pm=(1\pm m)/2$ with $m=-17\epsilon/36$, and
$b_\pm=a_\pm\pm\epsilon/2$. Then
$u_i=\epsilon(s_i-m)/(1-m^2)$ and
$V_i=(17/36)(1-m s_i)/(1-m^2)$, so that
$\operatorname{Var}(V)=O(\epsilon^2)$. Splitting either sign group
into proportional flags leaves all the moments unchanged.
$\square$

**Corollary 1065.2 (Faithful finite transfer).**
Fix $0<k<1$, set $\ell=1-k^2$, and let $c$ be a positive law
with $c_i/a_i$ in a fixed compact subinterval of $(0,\infty)$.
For $|g_i|/a_i+|v_i|/a_i=O(\epsilon)$ with both sums zero, take
$q=1-p$, $h=k\sqrt{pq}$, $t_i=a_i+k\sqrt p\,v_i$ and the
actual blocks
$$
 \begin{aligned}
 P&=\begin{pmatrix}p&h\\h&q\end{pmatrix},&
 Q_\tau&=\operatorname{diag}(1-\tau,\tau),\\
 X_i&=\begin{pmatrix}p(k^2t_i+\ell c_i)&h t_i\\h t_i&q t_i\end{pmatrix},&
 M_i&=\begin{pmatrix}b_i&-k\sqrt p\,g_i\\
             -k\sqrt p\,\overline{g_i}&a_i\end{pmatrix},\quad
 B_i=Q_\tau^{1/2}M_iQ_\tau^{1/2}.
 \end{aligned}
$$

The joint block states are faithful for sufficiently small positive
parameters and have retained states $P,Q_\tau$. If
$\sqrt p(1+|\log p|)=o(\epsilon^4)$ and
$\sqrt\tau(1+|\log\tau|)=o(p\epsilon^4)$, their actual ordinary
Petz scores are bounded above by the expansion in Theorem 1065.1
plus $o(\epsilon^2)$. Choosing $c=b$ and its optimizer attains the
sharp coefficient within the specified scales.

**Proof.** The blocks sum to $P$ and $Q_\tau$, and the block
determinants are positive by $c_i,t_i>0$ and the coherence bound.
The physical return is $Y_i=K_i P K_i^*$ with
$K_i=\sqrt{B_i}Q_\tau^{-1/2}$. At fixed $p$, write
$f_i=a_i-k^2p|g_i|^2/b_i$. Then $K_i$ tends to
$\left(\begin{smallmatrix}\sqrt{b_i}&-k\sqrt p\,g_i/\sqrt{b_i}\\0&\sqrt{f_i}\end{smallmatrix}\right)$.
The two-by-two square-root formula gives a norm error
$O(\sqrt\tau)$ for the total return. The two eigenvalues of
$B_i$ and their eigenvectors give entropy error
$O(\sqrt\tau(1+|\log\tau|))$ after subtracting the retained loss.
Indeed, first divide the blocks by $a_i$ so their pivots and
Schur complements have uniform bounds. The $\log a_i$ factors
cancel in each block loss, and the common $\log\tau$ cancels
against the retained contribution. The errors then sum with
weights $a_i$.

At $\tau\downarrow0$ the limiting residual is
$k\sqrt p\,N+O(p)$ by expanding the two-by-two return blocks.
For the loss the limit is
$$
 k^2p\left[L+\frac{\ell}{k^2}D(c\Vert b)\right]
       +O\bigl(p^{3/2}(1+|\log p|)\bigr).
$$

To obtain the latter, the two eigenvalues of $X_i$ are
$\ell p c_i+O(a_i p^2)$ and $(1-\ell p)t_i+O(a_i p^2)$.
Use their entropy, subtract the retained eigenvalues, and subtract
the log-pivot terms $(X_i)_{11}\log b_i+(X_i)_{22}\log f_i$.
The $p\log p$ terms cancel, and the remaining scalar input loss
$D(t\Vert a)$ expands as $k^2p\sum_i v_i^2/(2a_i)+O(p^{3/2})$.
Also $\log f_i-\log a_i=-k^2p|g_i|^2/(a_i b_i)+O(p^2)$.
The estimates are uniform because all entries are first normalized
by their flag weights. Since $L\ge D\sim\epsilon^2/2$, the two
scale assumptions make the quotient errors $o(\epsilon^2)$.
Dropping the nonnegative $D(c\Vert b)$ gives the bound. The stated
choices make that term zero and attain the boundary optimum.
$\square$

The sharp deficit controls this aligned moving-weight boundary and its
faithful finite realization. The coefficient-six problem with general
joint source coherences and competing population scales remains open.

## 追加锚（本行以下为增补区）

## 1066. The simultaneous source-population correction on the moving optimizer

Keep the conventions of Theorem 1065.1. Use its exact maximizing real
coherence $g_i=(D/A)b_i(s_i/r_i-B)$ and $v_i=0$ in the faithful states
of Corollary 1065.2, with $c=b$ and fixed $0<k<1$. Set $\ell=1-k^2$.
The weights $a_i>0$, signs and bounded second jets $V_i$ may all move
with $\epsilon$. The two small physical population parameters are
$p$ for the source and $\tau$ for the reference as in that corollary.

**Theorem 1066.1 (Signed joint correction on the aligned optimizer).**
For any joint limit $\epsilon,p\downarrow0$ assume
$$
 \sqrt{\tau}(1+|\log\tau|)=o(p\epsilon^2(p+\epsilon^2)).
$$

Then the actual Petz score of the faithful finite-dimensional pair is
$$
 \frac{\|\rho-Y\|_1^2}{\Delta}
  =6-\epsilon^2\left[
     2\operatorname{Var}_a(V)+6(\theta+17/36)^2+35/216
      \right]-4(1-k^2)p+o(p+\epsilon^2).
$$

The bounds are uniform under the fixed jet bound and $k$. In
particular the first comparable source scale $p/\epsilon^2\to c_*>0$
adds the strictly positive deficit coefficient $4(1-k^2)c_*$. The
smallest second-jet coefficient at this scale is attained by the
moving split sign groups of Theorem 1065.1.

**Proof.** Take the controlled $\tau\downarrow0$ quantities first,
as in Corollary 1065.2, writing $q=1-p$. For each flag divide its
blocks by its actual weight. Use $u=b_i/a_i-1$ and $j=g_i/a_i$.
The normalized source and root factors are
$$
 X=P+\ell p u E_{00},\qquad
 K_0=\begin{pmatrix}
  \sqrt{1+u}&-k\sqrt p\,j/\sqrt{1+u}\\
 0&\sqrt{1-k^2p j^2/(1+u)}
 \end{pmatrix}.
$$

Here $E_{00}$ is the projection onto the first basis vector.
The optimizer formula and the bound in Theorem 1065.1 give
$u/\epsilon=s_i+O_K(\epsilon)$ and
$j/\epsilon=-s_i+O_K(\epsilon)$ uniformly, while
$\mathbb E u=\mathbb E j=0$. Let $R=X-K_0 P K_0^*$.

The functions $R_{00}/p,R_{11}/p,R_{01}/\sqrt p$ are real analytic
in $(p,u,j)$ near the origin and vanish at $(u,j)=(0,0)$.
This follows by multiplying the displayed factors, with
$P_{01}=k\sqrt{pq}$. Their versions divided by $\epsilon$
therefore have uniform analytic expansions in $p$ after substituting
$u=\epsilon U$, $j=\epsilon J$ with $U,J$ bounded. The last
scaled entry at $p=\epsilon=0$ is $k(J-U/2)$ and has absolute
value bounded away from zero near $U=s_i,J=-s_i$.
Thus each block determinant is negative at small positive
$p,\epsilon$. Its trace norm squared is
$(R_{00}-R_{11})^2+4R_{01}^2$. The trace norm divided by
$\sqrt p\,\epsilon$ is a smooth function there, including after extending
to $p=0$ in the scaled coordinates. Its Taylor constants are
uniform in the weights and signs.

To compute the coefficient of $p$ in the scaled squared contrast,
it suffices by this uniform smoothness to use the linear terms in
$(u,j)=(\epsilon s_i,-\epsilon s_i)$. In this direction one gets
$$
 R_{00}=-k^2p(1+2\sqrt q)u,\quad R_{11}=0,\quad
 R_{01}=-k\sqrt p(\sqrt q/2+q)u
$$

to first order. The common squared norm divided by $p\epsilon^2$
at $\epsilon=0$ is
$k^2(1+2\sqrt q)^2(q+k^2p)=9k^2-k^2(6+9\ell)p+O(p^2)$.
After summing the actual weighted norms and squaring, this gives
$$
 \frac{e_0^2}{p\epsilon^2}
  =\frac{k^2 N^2}{\epsilon^2}-k^2(6+9\ell)p
          +O(p\epsilon+p^2).
$$

The constant term at $p=0$ uses the full original optimizer
$N$ in Theorem 1065.1.

The limiting entropy loss, with the logarithm of $\tau$ canceled
by the actual retained marginal, is
$$
 \Delta_0=\mathbb E\!\left[
   \operatorname{Tr}X\log X-\operatorname{Tr}P\log P
   -p(1+\ell u)\log(1+u)
   -q\log(1-k^2p j^2/(1+u))\right].
$$

Write $\lambda_p(u)$ for the small eigenvalue of $X$. The trace
and determinant are $1+\ell p u$ and $\ell p(1-p)(1+u)$.
They give the uniform analytic expansion
$$
 \lambda_p(u)=\ell p(1+u)-k^2\ell p^2(1+u)+p^3 G(p,u)
$$

near $(p,u)=(0,0)$. With the large eigenvalue and
$\lambda_p(u)/p$ positive and analytic, the only nonanalytic term
in the entropy is $\lambda_p(u)\log p$. After subtracting the
retained entropy and averaging it contributes only
$O(p^3\epsilon^2|\log p|)$, since the first two coefficients
are affine in $u$ and $\mathbb E u=0$. The analytic part can be
Taylor expanded in $p$ uniformly after dividing by $p\epsilon^2$.
Indeed its constant term in $p$ vanishes and its terms at
$(u,j)=(0,0)$ cancel exactly. The terms linear in $u,j$
vanish upon averaging. Uniform bounded second derivatives in these
variables bound each averaged remainder by a constant times
$\epsilon^2$. The constant term at $p=0$ is
$k^2 L/\epsilon^2$ by evaluating the limiting entropy expression.

For the next coefficient use the quadratic variation in direction
$j=-u$. Put $J_p=\operatorname{Tr}E_{00}\,\mathrm D\log_P[E_{00}]$.
At $\epsilon=0$ the expression for $\Delta_0/(p\epsilon^2)$ becomes
$$
 k^2-\tfrac12+q k^2+\ell^2 p J_p/2 .
$$

The small eigenvalue of $P$ is $\ell p-\ell k^2p^2+O(p^3)$ and
the squared overlap of its eigenvector with the first coordinate is
$1-k^2p+O(p^2)$. In the eigenbasis the diagonal terms of $J_p$ use
the reciprocal eigenvalues, while its off-diagonal terms use the
logarithmic divided difference. Thus
$J_p=1/(\ell p)-k^2/\ell+O(p(1+|\log p|))$. Consequently
$$
 \frac{\Delta_0}{p\epsilon^2}
 =\frac{k^2 L}{\epsilon^2}-k^2(1+\ell/2)p
        +O(p\epsilon+p^2(1+|\log p|)).
$$

Here the $O(p\epsilon)$ bound uses the bounded normalized jets
and the analytic second derivatives just described. In particular
$\Delta_0$ is positive and comparable to $p\epsilon^2$.
Since $N^2/\epsilon^2=9+O(\epsilon)$ and $L/\epsilon^2=3/2+O(\epsilon)$,
the quotient of the two expansions is
$$
 \frac{e_0^2}{\Delta_0}
 =C(a,b)-4\ell p+O(p\epsilon+p^2(1+|\log p|)).
$$

The true finite-$\tau$ entropy differs by
$O(\sqrt\tau(1+|\log\tau|))$ and the contrast by $O(\sqrt\tau)$
with the same weight-uniform bounds as in Corollary 1065.2.
The stated scale assumption changes the quotient by $o(p+\epsilon^2)$.
Inserting the sharp expansion of $C(a,b)$ proves the result. $\square$

The two scale terms refine the separated-scale transfer for the
specified optimizer. General nonaligned source coherences and the
competing reference population remain open.

## 追加锚（本行以下为增补区）

## 1067. The simultaneous finite reference correction on the moving optimizer

Keep the physical states and moving optimizer of Theorem 1066.1. Put
$t=\sqrt{\tau/(1-\tau)}$ and take any joint limit $\epsilon,p,t\downarrow0$.

**Theorem 1067.1 (Signed reference and source corrections at all relative rates).**
The actual normalized faithful score satisfies
$$
 \frac{\|\rho-Y\|_1^2}{\Delta}=
 6-\epsilon^2\left[
  2\operatorname{Var}_a(V)+6(\theta+17/36)^2+35/216\right]
    -4(1-k^2)p-8t|\log t^2|
    +o(\epsilon^2+p+t|\log t^2|).
$$

The remainder is uniform over the fixed bound on the second jets.
In particular, both populations can contribute on the same scale
as the moving-weight deficit with explicit signs. The result concerns
the physical optimizer with $c=b$ and $v=0$ of Theorem 1066.1.

**Proof.** Use the normalized flag variables $u,j$ of §1066 and write
$w=1+u$, $f=1-k^2p j^2/w$ and $q=1-p$.
After removing the scalar $a_i(1-\tau)$ from the reference block,
the matrix under its square root is
$$
 H_t=\begin{pmatrix}w&-k\sqrt p\,j t\\-k\sqrt p\,j t&t^2\end{pmatrix}.
$$

The physical Kraus matrix after division by $\sqrt{a_i}$ is
$$
 K_t=
 \frac{1}{\sqrt{w+t^2+2t\sqrt{wf}}}
 \begin{pmatrix}
 w+t\sqrt{wf}&-k\sqrt p\,j\\
 -k\sqrt p\,jt&t+\sqrt{wf}
 \end{pmatrix}.
$$

The root formula is exact at every positive $t$.
For $R_t=X-K_t P K_t^*$, the functions
$(R_t)_{00}/p$, $(R_t)_{11}/p$ and $(R_t)_{01}/\sqrt p$
are analytic in $(p,t,u,j)$ near the origin. The diagonal
divisibility follows by evaluation at $p=0$ after using the common
$\sqrt p$ factor from the off-diagonal terms. Each function vanishes
at $u=j=0$ for every $p,t$. Substituting $u=\epsilon U$ and
$j=\epsilon J$, their versions divided by $\epsilon$ have uniformly
bounded first $t$ derivatives. The scaled off-diagonal stays
bounded away from zero for $U=s_i+O(\epsilon)$ and
$J=-s_i+O(\epsilon)$ near $p=t=0$. The negative-determinant
trace-norm formula in §1066 gives
$$
 \frac{e_t^2-e_0^2}{p\epsilon^2}=O(t)
$$

uniformly, including after summing over the moving weights.

Let $\mu_\pm$ be the large and small eigenvalues of $H_t$ in that
order. The large eigenvalue stays positive and
$\mu_-/t^2=wf/\mu_+$ is positive and analytic.
The small eigenprojection is $\Pi_-=(\mu_+I-H_t)/(\mu_+-\mu_-)$.
Write
$$
 \log H_t=(\log\mu_+)I+
       \bigl(\log(\mu_-/t^2)-\log\mu_+\bigr)\Pi_-
       +(\log t^2)\Pi_- .
$$

The scalar $\log(a_i)$ cancels within each flag. The common
$\log(1-\tau)$ and the retained lower-coordinate logarithm cancel
in the true difference. Thus the change of loss from the controlled
$t=0$ expression in §1066 is the negative averaged pairing of $X$
with $\log H_t-\operatorname{diag}(\log w,\log f)-(\log t^2)E_{11}$,
where $E_{11}$ is the second coordinate projection.

The pairing with its analytic part is $O(pt\epsilon^2)$.
Indeed it is analytic in $(p,t,u,j)$ after multiplication of the
off-diagonal terms by the source entry $k\sqrt{pq}$.
It vanishes at $p=0$ because $H_t$ is then diagonal, and
at $t=0$ by the displayed diagonal subtraction. After factoring
$pt$, the result vanishes at $u=j=0$. Its first-order terms in
$u,j$ cancel under $\mathbb E u=\mathbb E j=0$, and its
bounded second derivatives give the claimed estimate.

For the logarithmic part the diagonal change in $\Pi_-$ costs
$O(pt^2j^2)$, by the gap-bounded two-by-two spectral projection.
Its off-diagonal contribution to the source pairing is
$2k^2p\sqrt q\,t j/(\mu_+-\mu_-)$.
The gap and its derivatives in $u,j$ differ from those of $w$
by $O(t^2)$. Thus
$$
 \mathbb E\frac{j}{\mu_+-\mu_-}
  =\mathbb E\frac{j}{w}+O(t^2\epsilon^2)
  =-\mathbb E\frac{ju}{w}+O(t^2\epsilon^2)
  =\epsilon^2(1+O(\epsilon+t^2)).
$$

In the first equality the part linear in $j$ at $u=j=0$
cancels on averaging. The last equality uses the actual optimizer
directions and is independent of the number of flags.
Consequently
$$
 \frac{\Delta_t-\Delta_0}{p\epsilon^2}
  =2k^2t|\log t^2|(1+O(p+\epsilon+t))+O(t).
$$

The loss remains comparable to $p\epsilon^2$.
Combine this correction and the $O(t)$ contrast correction with
the scaled $p$ expansions in §1066. The limiting scaled numerator
is $9k^2$, and the scaled denominator tends to $3k^2/2$, so its
positive logarithmic correction lowers the score by
$8t|\log t^2|+o(t|\log t^2|)$. The other terms give the claimed
joint expansion. $\square$

## 追加锚（本行以下为增补区）

## 1068. Complex source and reference perturbations at comparable source populations

Use the moving flag laws and boundary optimizer of Theorem 1065.1. In particular $w_i=b_i/a_i=1+u_i$, $u_i=\epsilon s_i+\epsilon^2V_i$, $s_i\in\{-1,1\}$, $\mathbb E_a u=0$, $\mathbb E_a(su)=\epsilon$ and $\theta=-\mathbb E_a V$. Write $G_i=g_i^*/a_i$ for the real boundary optimizer. Put $\ell=1-k^2$, $p=R\epsilon^2$, $q=1-p$, $h=k\sqrt{pq}$, $L=\log(1/p)$, and $\tau=\epsilon^{20}$. Take $k$ and $R$ in fixed compact subintervals of $(0,1)$ and $(0,\infty)$ respectively.

**Theorem 1068.1 (Joint quadratic deficit and a uniform nonalignment bound).**
Let $W_i$ be complex and $T_i,C_i$ real, uniformly bounded along with $V_i$, and with $\mathbb E_a W=\mathbb E_a T=\mathbb E_a C=0$. Put $j_i=G_i+\epsilon^2W_i$, $\eta_i=k\sqrt p\,\epsilon^2T_i$, $v_i=w_i+\epsilon^2C_i$. For complex $\delta_i$ of mean zero define source and reference blocks by
$$
\begin{aligned}
 X_i&=a_i\begin{pmatrix}
 p[k^2(1+\eta_i)+\ell v_i+2k^2\operatorname{Re}\delta_i]&h(1+\eta_i+\delta_i)\\
 h(1+\eta_i+\bar\delta_i)&q(1+\eta_i)
 \end{pmatrix},\\
 M_i&=a_i\begin{pmatrix}w_i&-k\sqrt p\,j_i\\-k\sqrt p\,\bar j_i&1\end{pmatrix},
 \qquad B_i=Q^{1/2}M_iQ^{1/2},
 \qquad Q=\operatorname{diag}(1-\tau,\tau).
\end{aligned}
$$

These give faithful states and retained marginals $P=\begin{pmatrix}p&h\\h&q\end{pmatrix}$ and $Q$ for all sufficiently small $\epsilon$ and $\max_i|\delta_i|\le K\epsilon$. Use the physical ordinary Petz return and the true relative entropy drop as in §1067. Write $S(\delta)=\|\rho-Y\|_1^2/\Delta$ for their quotient. Define
$$
\begin{aligned}
 J_W &=4\mathbb E_a[(\operatorname{Re}W)^2]
 +\tfrac43\mathbb E_a[(\operatorname{Im}W)^2]
 -\tfrac83(\mathbb E_a[s\operatorname{Re}W])^2,\\
 B &= 2\operatorname{Var}_a(V)+6(\theta+17/36)^2+35/216
       +4\ell R+J_W+\tfrac43\mathbb E_a T^2
                         +\tfrac{2\ell}{k^2}\mathbb E_a C^2 .
\end{aligned}
$$

For bounded complex $Z$ of mean zero, take $\delta=\epsilon^2Z/\sqrt L$. Then
$$
 S(\delta)=6-\epsilon^2(B+4\mathbb E_a|Z|^2)+o(\epsilon^2),
 \qquad \Delta/(k^2p\epsilon^2)\longrightarrow \tfrac32 .
$$
For the entire ball $\max_i|\delta_i|\le K\epsilon$, one has
$S(\delta)\le S(0)+O_K(\epsilon^2/L)$. In particular the supremum over that ball is $6-\epsilon^2B+o(\epsilon^2)$. All bounds are uniform under the stated bounds and allow arbitrary moving flag numbers and positive weights. The coefficient $35/216+4\ell R$ is attained by the aligned two-sign sequence in Theorem 1065.1 with $W=T=C=Z=0$, $\theta=-17/36$ and $\operatorname{Var}_a(V)=O(\epsilon^2)$.

**Proof.**
The bottom Schur complement of $X_i/a_i$ is $p[\ell v_i-k^2|\delta_i|^2/(1+\eta_i)]$. This is positive uniformly after division by $p$. Also $F_i=1-k^2p|j_i|^2/w_i$ is positive. The mean constraints give $\sum_i X_i=P$ and $\sum_i M_i=I$. In the remainder of the proof $\mathbb E$ denotes $\mathbb E_a$.

For the faithful reference comparison, put $t=\sqrt{\tau/(1-\tau)}$ in the two-dimensional square-root formula of §1067. The normalized Kraus matrix extends analytically in $t$ to
$$
 \begin{pmatrix}\sqrt{w_i}&-k\sqrt p\,j_i/\sqrt{w_i}\\
 0&\sqrt{F_i}\end{pmatrix}.
$$
Call the corresponding block return $Y_i^0$, including the factor $a_i$. Let $N_0=\sum_i\|X_i-Y_i^0\|_1$ and write the limiting drop as
$$
 \Delta_0=\mathbb E\operatorname{Tr}(X_i/a_i)\log(X_i/a_i)
 -\operatorname{Tr}P\log P
 -\mathbb E\left[(X_i/a_i)_{00}\log w_i+(X_i/a_i)_{11}\log F_i\right].
$$
The spectral projection formula of §1067 applies to complex $j_i$ by using the adjoint off-diagonal entry. The large eigenvalue of the normalized reference matrix stays bounded below and its small eigenvalue divided by $t^2$ tends to $F_i$. Its small spectral projection differs from the second coordinate projection by $O(t)$ uniformly. The scalar $\log a_i$ cancels within each flag, and the common retained logarithms cancel by $\sum_iX_i=P$. Consequently
$$
 |\|\rho-Y\|_1-N_0|=O(t),\qquad
 |\Delta-\Delta_0|=O(t(1+|\log t|)).
$$
The estimates are uniform on the full ball because the normalized source blocks have bounded norm. Put $n=N_0/(k\sqrt p)$, $l=\Delta_0/(k^2p)$ and write $S_0=n^2/l$ in the collapsed formula. Below $n=O(\epsilon)$ and $l\gtrsim\epsilon^2$ throughout the ball. The displayed reference errors then give a uniform score error $O(\epsilon^6(1+|\log\epsilon|))$.

First set $\delta=0$. At $W=T=C=0$, Theorem 1066.1 supplies the aligned score, $n=3\epsilon+O(\epsilon^2)$ and $l=\tfrac32\epsilon^2+O(\epsilon^3)$. For the $W$ variation the $p=0$ expressions are
$$
 n=2\mathbb E|1-\sqrt w+j/\sqrt w|,
 \qquad l=-\mathbb E\log w+\mathbb E|j|^2/w .
$$
The optimizer of §1065 has $G/w=(D/A)(s/\sqrt w-b_*)$, where $D=-\mathbb E\log w$, $A=\mathbb E[(1-\sqrt w)s]$ and $b_*=\mathbb E[s\sqrt w]$. If $n_*,l_*$ denote the $p=0$ values at $j=G$, then $n_*=-n_*^2D/(2Al_*)$. The baseline residual has sign $-s_i$ and magnitude $3\epsilon/2+O(\epsilon^2)$. Thus the first variations $dn=-2\epsilon^2\mathbb E[s\operatorname{Re}W/\sqrt w]$ and $dl=2(D/A)\epsilon^2\mathbb E[s\operatorname{Re}W/\sqrt w]$ satisfy $2n_*dn=(n_*^2/l_*)dl$ exactly. The second changes are $(2/3)\epsilon^3\mathbb E[(\operatorname{Im}W)^2]+O(\epsilon^4)$ in $n$ and $\epsilon^4\mathbb E|W|^2+O(\epsilon^5)$ in $l$. The square $(dn)^2$ contributes $4\epsilon^4(\mathbb E[s\operatorname{Re}W])^2+O(\epsilon^5)$. These give the score change $-\epsilon^2 J_W+o(\epsilon^2)$. At finite $p$, the norm's off-diagonal coordinate differs from the boundary expression by $O(p\epsilon)$ and its $j$ derivative differs by $O(p)$. The scaled diagonal coordinate is $O(\sqrt p\,\epsilon)$ with $j$ derivative $O(\sqrt p)$. The resulting change of the norm correction under $j-G=O(\epsilon^2)$ is $O(p\epsilon^2)$. In the loss the $j$-dependent term is exactly $-q\log F/(k^2p)$ per flag at $\eta=0$, whose change beyond the boundary expression is $O(p\epsilon^3)$. All these additional contributions are of smaller order in the score.

For the population variations, let $\lambda$ be the smaller eigenvalue of $P$ and $\Phi(z)=z\log z$. At $\delta=0$, the exact trace and determinant of $X_i/a_i$ are $(1-\ell p)(1+\eta_i)+\ell p v_i$ and $\ell pq(1+\eta_i)v_i$. By factoring out $1+\eta_i$, the two roots are
$$
 z_-=\lambda v_i+E_i,\qquad
 z_+=(1-\ell p)(1+\eta_i)+(\ell p-\lambda)v_i-E_i,\qquad
 E_i=p^3(1+\eta_i)r(p,v_i/(1+\eta_i)-1),
$$
where $r$ is analytic with uniformly bounded derivatives in these variables. Indeed the small-root formula at $\eta=0$ has coefficients $\ell p v_i-\ell k^2p^2 v_i$ through order two. In the averaged entropy variation, the contribution of $E_i$ changes by $O(p^3(1+L)(\epsilon^2+\epsilon^3))$ using bounded first derivatives in $\eta,v$ after factoring $p^3(1+L)$. The high root without $E_i$ has coefficient $O(p^2)$ on $v_i$. Its averaged entropy variation is $\tfrac12\mathbb E\eta^2+o(p\epsilon^4)$ by Taylor's formula, the zero means, and $w_i=1+O(\epsilon)$. The low root without $E_i$, combined with the $v_i$ part of the $\log w_i$ pivot, contributes $\ell p\mathbb E[v_i\log(v_i/w_i)]+o(p\epsilon^4)$. Here the error from replacing $\lambda$ by $\ell p$ is bounded by $O(p^2\epsilon^3)$ after using the mean constraint on $v-w$. The $\eta_i$ part of the same pivot contributes $-k^2p\,\mathbb E[\eta u]+o(p\epsilon^4)$. The remaining $\log F_i$ term changes by $O(p\epsilon^2\max|\eta|)$. These estimates give
$$
 dl_{\rm pop}=-k\sqrt p\,\epsilon^3\mathbb E[sT]
       +\tfrac12\epsilon^4\mathbb E T^2
       +\tfrac{\ell}{2k^2}\epsilon^4\mathbb E C^2+o(\epsilon^4).
$$

For the norm, use the vector of twice the real and imaginary off-diagonal and the diagonal difference, with all coordinates scaled by $a_i k\sqrt p$. At $W=T=C=\delta=0$ these are
$(-3\epsilon s_i+O(\epsilon^2),0,-3k\sqrt p\,\epsilon s_i+O(\epsilon^3))$ by the return formula of §1066. With bounded $W$, the first two coordinates change by $O(\epsilon^2)$ and the third by $O(\sqrt p\,\epsilon^2)$. The normalized residual has negative determinant. Its trace is $O(\epsilon^2)$ and its off-diagonal coordinates have size comparable to $\epsilon$. Changing $\eta,v$ adds $2\sqrt q\,\eta_i$, zero, and $-\epsilon^2T_i+O(\epsilon^3)$, respectively. The off-diagonal linear term in the Euclidean norm is $-2k\sqrt p\,\epsilon^2s_iT_i+O(\epsilon^4)$. The diagonal cross term is $k\sqrt p\,\epsilon^2s_iT_i+O(\epsilon^4)$ and the diagonal square contributes $\epsilon^3T_i^2/6+O(\epsilon^4)$. In particular the $O(\epsilon^3)$ perturbation of the diagonal from $C$ only changes the norm by $O(\epsilon^4)$. This proves
$$
 dn_{\rm pop}=-k\sqrt p\,\epsilon^2\mathbb E[sT]
                     +\tfrac16\epsilon^3\mathbb E T^2+o(\epsilon^3).
$$
The terms linear in $\mathbb E[sT]$ cancel in $n^2-6l$. Combining with the $W$ calculation yields $S_0(0)=6-\epsilon^2 B+o(\epsilon^2)$.

Now treat the whole complex ball. In a direction $H$ the normalized source block derivative is the Hermitian matrix
$$
 J_i(H)=\begin{pmatrix}2k^2 p\operatorname{Re}H_i&hH_i\\h\bar H_i&0\end{pmatrix}.
$$
At $\delta=0$ the determinant derivative vanishes exactly. Thus the two root derivatives are $-2k^2p z_-\operatorname{Re}H_i/(z_+-z_-)$ and $2k^2p z_+\operatorname{Re}H_i/(z_+-z_-)$ in increasing order. After differentiating $\Phi$ and subtracting the reference pivot, the constant in the gradient cancels on mean-zero directions. The varying entropy part is $O((p\epsilon(1+L)+\max|\eta|)\mathbb E|H|)$. This follows from $z_-= \lambda+O(p\epsilon)$, $z_+=1-\lambda+O(\max|\eta|+p^2\epsilon)$ and the derivative bounds $O(1+L)$ and $O(1)$ in the two roots, respectively, for the divided difference of $z\Phi'(z)$. The reference adds $-2\mathbb E[(\log w)\operatorname{Re}H]$. Hence
$$
 Dl(0)[H]=-2\epsilon\mathbb E[s\operatorname{Re}H]+O(\epsilon^2)\|H\|_a,
 \qquad \|H\|_a^2=\mathbb E|H|^2.
$$

The Hessian of the loss comes solely from the source entropy. For every block throughout the ball the small root is comparable to $p$ by the Schur formula, and the large root is comparable to one. Its spectral basis differs from the retained coordinate basis by a rotation with off-diagonal entry $O(\sqrt p)$. The off-diagonal entry of $J_i(H)$ in that basis is $h H_i+O(p^{3/2}|H_i|)$ up to the choice of eigenvector phases, and both diagonal entries are $O(p|H_i|)$. In the formula $\operatorname{Tr}J_i D\log_{X_i/a_i}[J_i]$, the off-diagonal coefficient is the logarithmic divided difference $L+O(1)$ and the diagonal coefficients are the reciprocals of the two eigenvalues. This gives the uniform Hessian estimate
$$
 D^2l(\delta)[H,H]=(2L+O(1+pL))\|H\|_a^2.
$$

The norm tangent at zero is $Dn(0)[H]=-2\mathbb E[s\operatorname{Re}H]+O(\epsilon)\|H\|_a$. The pointwise error above the tangent is bounded by $O(|H_i|^2/\epsilon)$ for a perturbation $H_i$. For $|H_i|\le c\epsilon$ with sufficiently small $c$, the residual stays indefinite and this follows from the Euclidean norm of its three coordinates. For larger $|H_i|$ it follows from the trace norm triangle inequality and the bound on its tangent. Summing and squaring gives $n(\delta)^2\le n(0)^2+D(n^2)(0)[\delta]+O(\|\delta\|_a^2)$ throughout the ball, and an absolute bound of the same order for the Taylor error at the critical scale.

At $\delta=\epsilon^2 Z/\sqrt L$, the gradient contributions to $n^2-S_0(0)l$ cancel to $o(\epsilon^4)$. The Hessian contributes $L\|\delta\|_a^2$ to $l$ and the error in $n^2$ is $O(\|\delta\|_a^2)=o(\epsilon^4)$. Division by $l\sim 3\epsilon^2/2$ gives the additional $-4\epsilon^2\mathbb E|Z|^2$ in the score. Over the full ball the Hessian and loss gradient give $l\ge l(0)-O(\epsilon^2/L)\gtrsim\epsilon^2$. The function $l-n^2/S_0(0)$ is zero at zero, has gradient bounded by $O(\epsilon^2)$ on the mean-zero space, and is bounded below by
$$
 -O(\epsilon^2)\|\delta\|_a+c L\|\delta\|_a^2\ge -O(\epsilon^4/L)
$$
with a constant $c>0$. Dividing by $l$ gives the uniform score bound. Cauchy–Schwarz gives $J_W\ge\tfrac43\mathbb E|W|^2$. The faithful comparison transfers all the conclusions. $\square$

The moving-weight boundary optimization and the aligned source and reference corrections are from §§1065–1067. The joint perturbation calculation was developed by an independent Codex CLI seat and checked against the physical two-root and square-root formulas. The scope is the comparable-population classical flag family above. General quantum environments and unrestricted collapse rates remain open.

## 追加锚（本行以下为增补区）

## 1069. The optimal nonaligned perturbation in the bounded complex ball

Use the physical states, parameters and ball of Theorem 1068.1, fixing $W,T,C$ when optimizing over $\delta$. Define the mean-zero complex vector
$$
 f=-2(V-\mathbb EV)-\frac43 M_W(s-\mathbb Es)-\frac43\,\mathrm{i}\operatorname{Im} W,
 \qquad M_W=\mathbb E[s\operatorname{Re} W].
$$

**Proposition 1069.1 (Sharp logarithmic score improvement).**
Uniformly under the bounds of Theorem 1068.1, for any fixed positive radius constant $K$,
$$
 \sup_{\mathbb E\delta=0,\ \max_i|\delta_i|\le K\epsilon}
       S(\delta)
 = S(0)+\frac{\epsilon^2}{L}\mathbb E|f|^2+o(\epsilon^2/L).
$$
The physical perturbation $\delta_*=-\epsilon^2 f/(2L)$ attains this precision. For the aligned sharp sequence of Theorem 1068.1, the coefficient tends to zero.

**Proof.**
Use $n,l,S_0=n^2/l$ from §1068 and the real inner product
$\langle f,H\rangle_a=\operatorname{Re}\mathbb E[\bar f H]$. The faithful approximation error $O(\epsilon^6(1+|\log\epsilon|))$ is $o(\epsilon^2/L)$ uniformly. It suffices to work with $S_0$.

The entropy gradient estimate in §1068 gives its second coefficient directly. The varying source contribution there is
$O((p\epsilon(1+L)+\max|\eta|)\|H\|_a)=o(\epsilon^2)\|H\|_a$. Expand $\log w=\epsilon s+\epsilon^2(V-1/2)+O(\epsilon^3)$ and use $\mathbb EH=0$. This yields
$$
 Dl(0)[H]=-2\epsilon\mathbb E[s\operatorname{Re}H]
          -2\epsilon^2\mathbb E[V\operatorname{Re}H]+o(\epsilon^2)\|H\|_a.
$$

For the norm, $D/A=-\epsilon+O(\epsilon^3)$, $b_*=\epsilon(\theta+1/2)+O(\epsilon^3)$, and
$$
 1-\sqrt w+G/\sqrt w=-\tfrac32\epsilon s
                +\epsilon^2(\theta+5/8-V/2)+O(\epsilon^3).
$$
The expansion uses $\mathbb E(sV)=0$ and $\mathbb Es=\epsilon\theta$. From the residual vector of §1068 its first two coordinates at $\delta=0$ are twice the real and imaginary parts of $1-\sqrt w+(G+\epsilon^2 W)/\sqrt w+O(\epsilon^3)$, with imaginary part $\epsilon^2\operatorname{Im}W+O(\epsilon^3)$ before doubling. The third coordinate is $O(\epsilon^2)$. The norm of the vector to second order is the absolute value of the first coordinate. Its average is $n(0)=3\epsilon-2\epsilon^2M_W+O(\epsilon^3)$ by the mean identities. Its unit vector has first coordinate $-s+O(\epsilon^2)$ and second coordinate $(2/3)\epsilon\operatorname{Im}W+O(\epsilon^2)$. The first two perturbation coordinates are $2\sqrt q\,\operatorname{Re}H$ and $2\sqrt q\,\operatorname{Im}H$. The third is $2k\sqrt p\,\operatorname{Re}H$. This proves
$$
 Dn(0)[H]=-2\mathbb E[s\operatorname{Re}H]
           +\tfrac43\epsilon\mathbb E[(\operatorname{Im}W)(\operatorname{Im}H)]
           +O(\epsilon^2)\|H\|_a .
$$

Put $F(\delta)=l(\delta)-n(\delta)^2/S_0(0)$. Since $S_0(0)=6+O(\epsilon^2)$, these two gradients give
$DF(0)[H]=\epsilon^2\langle f,H\rangle_a+o(\epsilon^2)\|H\|_a$. The entropy Hessian and the trace norm Taylor bound in §1068 give the two-sided estimate
$$
 F(\delta)=\epsilon^2\langle f,\delta\rangle_a+L\|\delta\|_a^2
              +o(\epsilon^2)\|\delta\|_a+O(1+pL)\|\delta\|_a^2 .
$$
For the two-sided norm bound throughout the ball, convexity gives a lower tangent bound for the squared norm and §1068 gives the upper tangent bound. Any point improving $S_0(0)$ has $F(\delta)\le0$ and therefore $\|\delta\|_a=O(\epsilon^2/L)$. On this smaller weighted ball $l=(3/2+o(1))\epsilon^2$ by its gradient and Hessian. Completing the square gives
$$
 F(\delta)=L\|\delta+\epsilon^2 f/(2L)\|_a^2
       -\frac{\epsilon^4}{4L}\|f\|_a^2+o(\epsilon^4/L).
$$
The indicated $\delta_*$ is in the pointwise ball for small $\epsilon$ since $f$ is pointwise bounded. The equality $S_0(\delta)-S_0(0)=-S_0(0)F(\delta)/l(\delta)$ gives the upper bound and attainment, including when $\|f\|_a\to0$. On the sharp aligned sequence $W=0$ and $\operatorname{Var}_a(V)=O(\epsilon^2)$, so $\|f\|_a^2=O(\epsilon^2)$. $\square$

## 追加锚（本行以下为增补区）

## 1070. Joint source and reference collapse without a rate constraint

Keep the physical classical-flag blocks and bounded perturbations of Theorem 1068.1, now with arbitrary positive $p,\epsilon,t\to0$. The reference population is $\tau=t^2/(1+t^2)$, and the source and reference marginals remain $P,Q$. Use $L=\log(1/p)$, $r=t|\log t^2|$, $d=\epsilon^2+p+r$, and $b=\epsilon+p(1+L)+r$. Write $B_0$ for the coefficient $B$ of §1068 with its $4(1-k^2)R$ term removed.

**Theorem 1070.1 (Uniform sign and critical source penalty).**
On the mean-zero ball $\max_i|\delta_i|\le K\epsilon$ for fixed $K>0$, the faithful ordinary Petz score satisfies
$$
 S_t(0)=6-\epsilon^2B_0-4(1-k^2)p-8r+o(d),
 \qquad
 0\le\sup_\delta S_t(\delta)-S_t(0)\le O(b^2/L)=o(d).
$$
The score is therefore strictly below six throughout the ball for sufficiently small parameters. For bounded mean-zero $Z$ the perturbation $\delta=\epsilon\sqrt{d/L}\,Z$ adds the sharp term $-4d\,\mathbb E|Z|^2+o(d)$ to $S_t(0)$. All estimates are uniform over the stated bounds, including moving positive flag laws.

**Proof.**
Keep $w=1+u$, $j=G+\epsilon^2W$, $z=1+\eta$, and the other flag coordinates from §1068. Put $F=1-k^2p|j|^2/w$ and let $x$ denote $X_i/a_i$. The Schur complement proof of faithfulness in §1068 is uniform in these parameters. The physical reference matrix after removing $a_i(1-\tau)$ is
$$
 H_t=\begin{pmatrix}w&-k\sqrt p\,jt\\-k\sqrt p\,\bar jt&t^2\end{pmatrix}.
$$
Its two-dimensional root formula gives the continuous Kraus limit in §1068. At positive $t$, its normalized Kraus matrix is
$$
 \frac{1}{\sqrt{w+t^2+2t\sqrt{wF}}}
 \begin{pmatrix} w+t\sqrt{wF}&-k\sqrt p\,j\\
                 -k\sqrt p\,\bar jt&t+\sqrt{wF}\end{pmatrix}.
$$
Write $n_t=\|\rho-Y\|_1/(k\sqrt p)$ and $l_t=\Delta/(k^2p)$, with $n_0,l_0$ their limits as $t\to0$. The scalar block logarithms cancel by the exact marginals.

We first expand the aligned tilt at $t=0$. In the baseline $W=T=C=0$ use Theorem 1066.1, and write $(n_a,l_a)$ for the corresponding scaled norm and loss. Let $dn_W,dl_W$ be the exact $p=0$ differences from changing $j=G$ to $j=G+\epsilon^2W$ in the two boundary expressions of §1068. Direct expansion yields
$$
\begin{aligned}
 n_0(0)-n_a
 &=dn_W-k\sqrt p\,\epsilon^2\mathbb E[sT]+\epsilon^3\mathbb E T^2/6
       +O(\epsilon^4+p\epsilon^2+\sqrt p\,\epsilon^3),\\
 l_0(0)-l_a
 &=dl_W-k\sqrt p\,\epsilon^3\mathbb E[sT]+\epsilon^4\mathbb E T^2/2
             +\ell\epsilon^4\mathbb E C^2/(2k^2)
       +O(\epsilon^5+p\epsilon^3+\sqrt p\,\epsilon^4+p^2(1+L)\epsilon^2).
\end{aligned}
$$
For the first line, the two real off-diagonal coordinates and the diagonal difference have aligned values $(-3\epsilon s+O(\epsilon^2+p\epsilon),0,-3k\sqrt p\,\epsilon s+O(\sqrt p\,\epsilon^2+p^{3/2}\epsilon))$. The $T$ shift adds $2\sqrt q\,\eta$ to the real coordinate and $-\epsilon^2T+O(p\epsilon^2)$ to the last one. The $C$ shift adds $O(\sqrt p\,\epsilon^2)$ to the last one. Expanding the Euclidean norm on residuals of length comparable to $\epsilon$ gives the displayed linear pairing and transverse square. The finite-$p$ correction to the $W$ difference is $O(p\epsilon^2)$ by the coordinate derivatives in §1068.

For the second line, the two roots are $\lambda v+p^3zR(p,v/z-1)$ and $(1-\ell p)z+(\ell p-\lambda)v-p^3 zR(p,v/z-1)$, with the analytic bounded $R$ of §1068. Average the entropy expansions against the flag law. The affine terms in the $p^3(1+L)$ remainder cancel by the means, leaving $O(p^3(1+L)\epsilon^2)$ in the unscaled loss. The high-root variation starts with $\mathbb E\eta^2/2$. The low-root and reference pivot variation starts with $\ell p\,\mathbb E[v\log(v/w)]$, with correction $O(p^2\epsilon^3)$ from replacing $\lambda$ by $\ell p$. The remaining source pivot contributes $-k^2p\,\mathbb E(\eta u)$ at first order, and the $\log F$ pivot gives $dl_W$ in the scaled loss up to $O(p\epsilon^3+\sqrt p\,\epsilon^4)$. These bounds use derivatives on compact intervals for both the low root divided by $p$ and the high root.

The boundary optimizer cancels the first $W$ variations exactly. The two linear $T$ terms also cancel at leading order in $n^2-S_a l$, where $S_a=n_a^2/l_a$. The quadratic terms give exactly the penalties of §1068. The resulting score error is $O(\epsilon^3+p\epsilon+\sqrt p\,\epsilon^2+p^2(1+L))=o(\epsilon^2+p)$. Thus $S_0(0)=6-\epsilon^2B_0-4\ell p+o(\epsilon^2+p)$, with $n_0(0)/\epsilon\to3$ and $l_0(0)/\epsilon^2\to3/2$.

For the signed reference correction, write $\gamma=\sqrt{(w-t^2)^2+4k^2p|j|^2t^2}$ and $\Pi_-$ for the projection on the small eigenvalue of $H_t$. Its actual complex pairing is
$$
 \operatorname{Tr}[x(\Pi_--E_{11})]
 =\frac{2k^2p\sqrt q\,t\,\operatorname{Re}[(z+\delta)\bar j]}{\gamma}
 +\frac{2k^2p|j|^2t^2(x_{00}-x_{11})}{\gamma(\gamma+w-t^2)} .
$$
The first term includes the product $(\operatorname{Im}\delta)(\operatorname{Im}j)$. After splitting off $(\log t^2)\Pi_-$ in the spectral logarithm as in §1067, the remaining analytic pairing has mean $O(pt\epsilon^2)$ at $\delta=0$. It factors $pt$ and its linear flag variations cancel by the means. Its derivative in the direction $H$ of the complex source is $O(pt\epsilon)\|H\|_a$ by the off-diagonal factor $\sqrt p\,j$. The diagonal term in the displayed equation contributes $O(tr\epsilon^2)$ after scaling. Since $\mathbb E j=0$ and $j=-\epsilon s+O(\epsilon^2)$, the averaged leading off-diagonal pairing at zero has $\mathbb E\operatorname{Re}(z\bar j)/\gamma=\epsilon^2(1+O(\epsilon+t^2+\sqrt p\,\epsilon))$. It follows that
$$
 l_t(0)-l_0(0)=2r\epsilon^2(1+o(1)),\qquad n_t(0)-n_0(0)=O(t\epsilon).
$$
The norm estimate follows by differentiating the displayed Kraus matrix. The scaled residual vector at zero has coordinates varying by $O(t\epsilon)$, since the variation vanishes at the zero flag jets. As $t=o(r)$, the loss increases the denominator by the stated relative amount and the score changes by $-8r+o(r)$.

For $\delta$ in the full ball the shift in loss from the reference logarithm is affine. The true source entropy Hessian estimate in §1068 therefore holds with no change of coefficient, $D^2l_t=(2L+O(1+pL))I$ in the weighted real quadratic form. In its spectral proof the roots are comparable to $p$ and one, the rotation angle is $O(\sqrt p)$, and the error $pL$ stays bounded at arbitrary rates. With $S_b=S_t(0)$, put $G_t(\delta)=l_t(\delta)-n_t(\delta)^2/S_b$. The squared norm has the two-sided global tangent remainder $O(\|\delta\|_a^2)$ by the indefinite-block estimate and the triangle inequality of §1068. Those estimates are uniform because the baseline scaled contrast is comparable to $\epsilon$. Thus
$$
 G_t(\delta)=\langle g_t,\delta\rangle_a+L\|\delta\|_a^2+O(\|\delta\|_a^2),
$$
where $g_t$ is the projected gradient at zero. The loss-gradient argument in §1068 yields $Dl_0=-2\epsilon\mathbb E[s\operatorname{Re}H]+O(\epsilon^2+p(1+L)\epsilon)\|H\|_a$. Its reference change is $O(r\epsilon)\|H\|_a$ by the complex pairing. The norm gradient has $Dn_t=-2\mathbb E[s\operatorname{Re}H]+O(\epsilon+p+t)\|H\|_a$, by the same residual unit vector and the $O(t)$ change of its tangent. These estimates also hold pointwise for the coefficients of the weighted pairings. Since $2n_t(0)/S_b=\epsilon+O(\epsilon b)$, the leading gradients cancel and $\|g_t\|_\infty=O(\epsilon b)$.

The loss itself satisfies $l_t(\delta)\ge l_t(0)-O(\epsilon^2/L)\gtrsim\epsilon^2$ by its gradient bound and the entropy Hessian. Completing the square in $G_t$ and using $S_t(\delta)-S_b=-S_b G_t(\delta)/l_t(\delta)$ yields the asserted bound because $b^2/L=o(d)$. The positive constant part of $B_0$, the positive population coefficient, and the signed $8r$ coefficient give strict exclusion. At the critical scale the linear term in $G_t$ is $o(\epsilon^2d)$ and its Hessian contributes $L\|\delta\|_a^2$. There $l_t(\delta)\sim3\epsilon^2/2$, giving the stated coefficient. $\square$

**Proposition 1070.2 (Reference contribution to the optimal perturbation).**
If $p=R\epsilon^2$ with $R$ in a positive compact interval, and $f$ is the mean-zero vector of §1069, then the optimal gain above $S_t(0)$ is
$$
 \frac{1}{L}\mathbb E\left|\epsilon f+\tfrac23r(s-\mathbb Es)\right|^2
       +o((\epsilon^2+r^2)/L).
$$
The negative of $\epsilon/(2L)$ times the vector inside the modulus gives an attaining physical perturbation to this precision.

**Proof.**
Section 1069 gives $g_0=\epsilon^2f+o(\epsilon^2)$. The projected loss gradient change from the reference pairing is $-2r\epsilon(s-\mathbb Es)+o(r\epsilon)$. The norm and its gradient change by $O(t\epsilon)$ and $O(t)$ respectively. In $2n_t(0)Dn_t(0)/S_b$, the change from $1/S_b-1/S_0(0)=(2/9)r+o(r)$ contributes $-(8/3)r\epsilon(s-\mathbb Es)+o(r\epsilon)$. Hence $g_t=\epsilon^2f+\frac23r\epsilon(s-\mathbb Es)+o(\epsilon^2+r\epsilon)$. Completing the square as above confines improving points to $\|\delta\|_a=O(\|g_t\|_a/L)$ and gives the optimal gain $(1+o(1))\|g_t\|_a^2/(\epsilon^2L)$. This also covers $g_t=0$, when the quadratic bound is nonnegative throughout the ball. Substitution of the approximate gradient gives the absolute error and the claimed perturbation. $\square$

The ordinary proof extends §§1067–1069 for the same faithful classical-flag family. It retains both physical marginals and the actual complex reference projection. The unrestricted retained-qubit optimum remains open.

## 追加锚（本行以下为增补区）

## 1071. Sharp testing with an exactly matched environmental record

Write $T(A,C)=\|A-C\|_1/2$ for the simulation error, and use the product-source notation of [Volume XIV §§952–954](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XIV.md). Denote the physical source, reference and ordinary Petz return by $A,B,Y$. Put $S=\operatorname{Tr}_E Y$ and write $\Delta$ for the actual loss of relative entropy from $A$ to $B$ under environmental erasure.

**Theorem 1071.1 (Critical curve with exact equality of source and return environment).**
For each $\lambda>0$ there are real two-qubit physical tuples with $\operatorname{Tr}_E A=P$, $\operatorname{Tr}_E B=Q$, and $\operatorname{Tr}_H A=\operatorname{Tr}_H Y=I/2$ at every step. Along a sequence of $N$ copies the relative radius tends to zero and $N\Delta\to\lambda$. They attain the sharp upper curve of Theorem 953.1,
$$
 T(A^{\otimes N},Y^{\otimes N})\longrightarrow \sqrt{1-g},\qquad
 T(P^{\otimes N},S^{\otimes N})\longrightarrow 1-g,\qquad
 g=\exp(-3\lambda/2).
$$
The upper curve therefore stays sharp with exact equality of the two environmental records, even for faithful sources.

**Proof.**
In the real two-qubit construction of §953 use $\psi=(\sqrt{1-p},\sqrt p)^{\mathsf T}$, $P=\psi\psi^{\mathsf T}$, $Q=\operatorname{diag}(\delta,1)/(1+\delta)$, $\tau=I/2$, and replace the relative direction by
$$
 W=\begin{pmatrix}
 -3\sqrt p/(1-p)&(1-p)^{-1/2}\\
 (1-p)^{-1/2}&p^{-1/2}
 \end{pmatrix}.
$$
For $B=Q\otimes\tau+(t/2)Q^{1/2}WQ^{1/2}\otimes\sigma_x$ the true retained reference marginal is $Q$. In the environmental sign basis the two return blocks are $u(st)u(st)^{\mathsf T}/2$, where
$u(a)=\sqrt{Q+a Q^{1/2}WQ^{1/2}}\,Q^{-1/2}\psi$.
The identity $\psi^{\mathsf T}W\psi=0$ gives $\|u(a)\|^2=1$ exactly. The flag weights of the source and of the actual return are therefore both fair.

At fixed $p,\delta$, the mixed Sylvester derivative is
$$
 u'(0)=\frac{K_\delta}{\sqrt{1-p}}(-\sqrt p,\sqrt{1-p})^{\mathsf T},
 \qquad K_\delta=(1+\sqrt\delta)^{-1}+\tfrac12 .
$$
Write $h=\|u'(0)\|^2$. The loss energy $\mathcal E$ is the quadratic form of (952.5) evaluated on the physical direction. For the old direction in §953 its value $\mathcal E_{\rm old}$ tends to $3/2$ as $\delta\downarrow0$ at fixed $p$. For the added diagonal direction its value is $(1-p)W_{00}^2/2=9p/(2(1-p))$. This follows in the small retained row by integrating the scalar kernel $\delta^2/(s+\delta)^3$ with integral $1/2$, after the common normalization of (953.3). The triangle inequality for the square root of the positive quadratic form therefore gives
$$
 |\sqrt{\mathcal E}-\sqrt{\mathcal E_{\rm old}}|
 \le 3\sqrt{p/(2(1-p))}.
$$
Consequently $h/\mathcal E\to3/2$ in the successive limits $\delta\downarrow0$, $p\downarrow0$. For fixed parameters with $\mathcal E>0$ take $t_N=\sqrt{\lambda/(N\mathcal E)}$. The true loss satisfies $N\Delta\to\lambda$ by the relative-order comparison in §952. In every sign string the squared conditional overlap tends uniformly to $g_{p,\delta}=\exp(-\lambda h/\mathcal E)$ by $|\psi^{\mathsf T}u(\pm t)|^2=1-h t^2+O_{p,\delta}(|t|^3)$. The exact direct-sum Helstrom formula with equal weights yields the first distance at fixed parameters. The retained return
$S=(u(t)u(t)^{\mathsf T}+u(-t)u(-t)^{\mathsf T})/2$
has the smaller eigenvalue $h t^2+O(t^3)$ and an eigenbasis differing from the $P$ basis by $O(t^2)$. On $N$ copies its trace distance to its dephased-spectrum version in that basis is $O(\sqrt N\,t^2)$ by the square-root purification comparison of Corollary 953.2. The resulting commuting distance tends to $1-g_{p,\delta}$. The threshold construction in §953 permits both limits together and gives the stated $g$.

For faithfulness replace $P$ at each chosen finite tuple by its strictly positive mixture with $I/2$. Adjust only $W_{00}$ to solve $\operatorname{Tr}(PW)=0$ for the new $P$. Its coefficient in this equation is $P_{00}>0$, and both changes tend to zero with the mixing weight. The marginals, including the equality of source and return environments, follow from the same exact traces. Finite-dimensional continuity of the physical states, roots and relative entropy at the faithful reference permits the weights so small that the sum of the $N$-copy state errors and $N$ times the loss error tends to zero. $\square$

**Proposition 1071.2 (Exact reverse simulation after a one-sided projection).**
Consider two pure states with squared overlap $g\in(0,1)$ and a classical two-outcome experiment whose null law is $(1,0)$ and whose alternative law is $(g,1-g)$. The reverse state-simulation deficiency and the largest binary Bayes gap over priors both equal
$$
 d(g)=\frac{\sqrt{(1-g)(1+3g)}-(1-g)}{2(1+g)}.
$$

**Proof.**
Compress any proposed output channel to the two-dimensional span by a trace-preserving projection with a replacement state there. This fixes the targets and weakly improves both errors. Write $a,b$ for their unit Bloch vectors, so $a\cdot b=2g-1$. Classical input makes the two output vectors $u,gu+(1-g)v$ with $|u|,|v|\le1$. If the maximum error is $e$, triangle inequalities give
$$
 |b-ga|\le 2(1+g)e+1-g,\qquad |b-ga|=\sqrt{(1-g)(1+3g)}.
$$
Let $H=|b-ga|$, $e=d(g)$ and take $u=a+2e(b-ga)/H$. This vector belongs to the unit ball because $a\cdot(b-ga)=-(1-g)$ and $2e\le 2(1-g)/H$. The latter inequality is equivalent to $g-1\le H$. Take $v=(b-gu)/|b-gu|$. Then $|b-gu|=H-2ge=1-g+2e$, so both errors equal $e$. Measuring the classical bit and preparing these two densities attains the bound.

For the Bayes gap choose null prior $g/(1+g)$. In the retained classical comparison the weighted alternative minus the weighted null is positive. For the pure pair, the corresponding signed matrix has trace $(1-g)/(1+g)$ and Bloch part $(b-ga)/(1+g)$, so the gap by the Helstrom formula equals the negative trace mass $d(g)$. The attaining simulator bounds the gap from above for all priors. $\square$

**Theorem 1071.3 (Common reverse deficiency with the actual reference label).**
For the physical sequence in Theorem 1071.1 the three-label experiment $(A^{\otimes N},Y^{\otimes N},B^{\otimes N})$ and its retained partial-trace experiment have optimized reverse deficiency tending to $d(g)$. The binary source-return comparison has the same limiting deficiency and largest Bayes gap. The same conclusions hold for the all-marginals-matched family of (954.7) with $g=\exp(-\lambda)$, and its binary reverse deficiency equals $d(|\langle L,u(t)\rangle|^{2N})$ exactly at finite $N$.

**Proof.**
For the supported construction of Theorem 1071.1 first use fixed $p,\delta$. On every negative flag apply the retained reflection $2P-I$. It fixes $\psi$ and sends $u(-t)$ to a vector differing by $O(t^2)$ from $u(t)$ because the derivative is orthogonal to $\psi$. Unit-vector overlaps and the tensor product formula bound the resulting joint return error from replacing every block by $u(t)^{\otimes N}$ by $O(\sqrt N\,t^2)$, uniformly over the sign strings. Discarding and inserting the common fair flag now gives channels in both directions to the pure binary experiment. On the retained side the spectral-basis comparison in Theorem 1071.1 produces a commuting pair. Projecting onto the all-$P$ event reduces it to the classical one-sided experiment. A reverse classical channel inserts the exact conditional alternative law on the complementary event. The squared overlap of the pure pair and the classical alternative mass of the all-$P$ event both tend to $g_{p,\delta}$. A vanishing difference of these two parameters changes the classical state-simulation error by a vanishing amount. Composition and the trace triangle inequality transfer Proposition 1071.2 to the physical binary comparison, including its prior-uniform risk bound and the matching prior.

For the reference label use a third outcome on the retained space. Define $F=P^{\otimes N}$ and let $M$ project onto strings with at most $N/2$ sites in $I-P$. The three effects are $F,M-F,I-M$. Under the return, the expected proportion of $I-P$ sites is $O(t^2)$ and hence the third outcome has probability $O(t^2)$. Its probability is zero under the source. Under $Q^{\otimes N}$ the third outcome has probability tending to one whenever $\operatorname{Tr}(PQ)<1/2$, by the binomial variance bound. This spectral condition holds along the small-$p,\delta$ sequence. On the first two outcomes use the two preparations from Proposition 1071.2, insert the fair flag and undo the controlled reflection in the output. On the third prepare $B^{\otimes N}$. The null and return errors have the binary bound up to a vanishing term. The reference error vanishes. Restriction to the binary labels proves the converse for a single common decoder. Diagonal thresholds can include these errors and the maximizing Bayes gap, and faithful approximation transfers all conclusions by state-simulation contraction.

For (954.7) the two conditional pure vectors are related exactly by the retained sign reflection, and the retained return is diagonal in the $P$ basis. Its all-$P$ alternative mass equals the squared pure-pair overlap at every finite $N$. Proposition 1071.2 therefore applies without binary approximation. The critical overlap tends to $\exp(-\lambda)$ by Corollary 954.2 and the same three-outcome decoder treats its reference label. The environment is exactly the fair tensor flag on all three labels. $\square$

The physical inputs derive from Volume XIV §§953–954. The comparison uses the Helstrom formula and the state-simulation convention of Volume XV §981. It identifies the additional reverse cost of keeping the ordinary return as an actual comparison label.

## 追加锚（本行以下为增补区）

## 1072. A Helstrom measurement can lose more for simulation than for binary testing

**Proposition 1072.1 (Exact simulation and testing losses for a symmetric record).**
Let two pure states have squared overlap $f\in(0,1)$ and write $s=\sqrt{1-f}$ and $c=\sqrt f$. In a basis of their plane their Bloch vectors are $(s,0,c)$ and $(-s,0,c)$. Measure with the two effects $(I\pm(v/s)X)/2$, where $0<v\le s$ and $X$ is the Pauli matrix in the horizontal direction. The resulting laws are $((1+v)/2,(1-v)/2)$ and its swap. The reverse state-simulation deficiency is
$$
 e_{\rm sim}=\tfrac12\operatorname{dist}\left((s,c),
                                   \{(x,z):x^2/v^2+z^2\le1\}\right).
$$
The largest binary zero-one Bayes gap over all priors is
$$
 e_{\rm test}=\tfrac12\bigl(\sqrt{s^2+c^2v^2}-v\bigr).
$$
Both quantities give optimized losses for the same classical record.

**Proof.**
Project all candidate outputs into the pure-pair span with a fixed replacement state for leakage. This CPTP compression fixes both targets, so it weakly improves the maximum error. Symmetrize the decoder over the swap of the two outcomes and the rotation by $\pi$ about the vertical Bloch axis. Convexity of the trace norm gives a decoder of no larger worst-label error. Thus its two prepared states can be taken to have Bloch vectors $(u,w,z)$ and $(-u,-w,z)$ with $u^2+w^2+z^2\le1$. Removing $w$ weakly improves both distances. The decoded null vector is $(vu,0,z)$, and the alternative is mirrored. Minimizing over the disk gives the ellipse formula, with an attaining measure-and-prepare channel at the nearest point. For example the nearest point is $(v^2s/(v^2+\alpha),c/(1+\alpha))$, where $\alpha>0$ uniquely solves
$$
 \frac{v^2s^2}{(v^2+\alpha)^2}+\frac{c^2}{(1+\alpha)^2}=1 .
$$
Indeed the target is outside the ellipse, the left side decreases strictly from a value above one to zero, and the formula is the normal equation of the projection.

For prior $\pi$ on the null, put $q=|2\pi-1|$. The two weighted signed trace norms are $\sqrt{s^2+c^2q^2}$ for the pure experiment and $\max(v,q)$ for the measured experiment. For the pure norm use $s^2+c^2q^2\ge q^2$, and for the measured norm use the two classical coordinates. Their difference increases for $q\le v$. For $q\ge v$ its derivative is $c^2q/\sqrt{s^2+c^2q^2}-1<0$. Hence the largest Bayes gap occurs at $q=v$ and equals the stated expression. $\square$

**Corollary 1072.2 (Strict separation on physical matched Petz returns).**
Use the all-environment-marginals-matched family (954.7) with $N\Delta\to\log2$ along the attaining critical sequence. There is an actual collective equal-prior Helstrom measurement for the source and ordinary return such that the resulting reverse state-simulation deficiency exceeds its largest binary Bayes gap in the limit. The limiting gap is bounded below by
$$
 \frac{3+\sqrt3-\sqrt5-\sqrt6}{4\sqrt2}>0.
$$

**Proof.**
The controlled flag reflection in §1071 aligns the source and return exactly to a common independent fair environmental flag and a pure pair at each $N$. The pair overlap tends to $f=1/2$ by Corollary 954.2. Apply the physical two-outcome pure Helstrom projector on the pair span, completing it to a POVM on the whole retained tensor space. The common independent flag leaves every testing criterion and state-simulation error unchanged by the insertion and discard channels. Thus Proposition 1072.1 applies at the actual overlaps with $v=s$ and gives the limits by continuity. At $s=c=v=1/\sqrt2$, the unit direction $(\sqrt3/2,1/2)$ gives a support lower bound for the Euclidean distance to the ellipse. Its inner product with the target is $(1+\sqrt3)/(2\sqrt2)$ and its support on the ellipse is $\sqrt5/(2\sqrt2)$. Half their difference bounds $e_{\rm sim}$ below, while $e_{\rm test}=(\sqrt6-2)/(4\sqrt2)$. Subtraction gives the claimed positive constant. $\square$

This measurement has the same optimal equal-prior binary risk as the joint Petz experiment. The reverse simulation criterion probes whether the two quantum states can be re-prepared together from the classical output. The result uses the same physical pair as §954 and a different collective measurement from the one-sided projection of §1071.

## 追加锚（本行以下为增补区）

## 1073. Two-output compression with exact loss and a changed testing experiment

**Theorem 1073.1 (Controlled physical compression).**
Let $U$ be a Hermitian involution on a finite environment, with spectral projections $\Pi_s$ for $s\in\{+1,-1\}$. Let $\tau$ be an environmental density and $w_s=\operatorname{Tr}\tau\Pi_s>0$, with $m=w_+-w_-$. On the retained qubit put $V_+=I$, $V_-=Z$, and let $W$ be the controlled unitary $\operatorname{diag}(I,U)$. For qubit densities $A,B$ with $B>0$, take the actual pair $\rho=W(A\otimes\tau)W^*$, $\sigma=W(B\otimes\tau)W^*$. The environment-only channel $C(X)=\sum_s\operatorname{Tr}(\Pi_s X)|s\rangle\langle s|$ preserves the true loss exactly and weakly increases the recomputed residual. It therefore preserves every strict ordinary-Petz score margin present in this family.

**Proof.**
The retained marginals are $P=\Phi_m(A)$ and $Q=\Phi_m(B)$ for the qubit dephasing map multiplying off-diagonals by $m$. The compressed pair has blocks $w_sV_s A V_s^*$ and $w_sV_s B V_s^*$. Direct-sum entropy cancellation shows that before and after compression the joint relative entropy is $D(A\Vert B)$. Thus the loss is $\Delta=D(A\Vert B)-D(P\Vert Q)$ on both sides. Write $L=Q^{-1/2}P Q^{-1/2}$ and $T_s=\sqrt B V_s^* L V_s\sqrt B$. The actual compressed return has blocks $w_s V_s T_s V_s^*$. Define a common decoder on the diagonal blocks $X_s$ by
$$
 \mathcal D(X)=W\left[\sum_s V_s^* X_s V_s\otimes
                     \frac{\sqrt\tau\Pi_s\sqrt\tau}{w_s}\right]W^* .
$$
It measures the flag and prepares the indicated normalized environmental state, so it is CPTP. It recovers the source and reference by summing the two environmental numerators. Since $W^*(L\otimes I)W=\sum_s V_s^*LV_s\otimes\Pi_s$, it also recovers the actual ordinary return from the compressed one. Contractivity gives the claimed score control. $\square$

**Proposition 1073.2 (Sharp finite recomputation drift with equal residuals).**
Write $h=1-q$ for $0<q<1$. Use the subfamily
$$
 B=\begin{pmatrix}q&\mathrm{i}r\sqrt{qh}\\-\mathrm{i}r\sqrt{qh}&h\end{pmatrix},
 \qquad A=B+t\sqrt{qh}\,X,\qquad r^2+t^2<1.
$$
Let $\beta=\|\Pi_+\sqrt\tau\Pi_-\|_2^2$ and $k=m\sqrt{(1-r^2)/(1-m^2r^2)}$. With unhalved trace norms, the original and recomputed compressed residuals both equal $2|t|\sqrt{qh}(1-mk)$. The forward recomputation drift is $d_F=8\beta|tk|\sqrt{qh}$. For positive loss,
$$
 d_F^2/\Delta\le 1/\ell(|1-2q|)\le\tfrac12,\qquad
 \ell(x)=\log((1+x)/(1-x))/x,\quad \ell(0)=2 .
$$
The constant $1/2$ is sharp. The source and reference environmental marginals are exactly the common density $q\tau+hU\tau U$.

**Proof.**
The traceless parts of $B$ and $Q$ anticommute with $X$, so $\sqrt B X\sqrt B=\sqrt{\det B}X$ and $Q^{-1/2}XQ^{-1/2}=X/\sqrt{\det Q}$. It follows that $T_s=B+stk\sqrt{qh}\,X$. The output residuals after undoing $V_s$ are $w_st\sqrt{qh}(1-sk)X$. The input residual is the unitary conjugate of $t\sqrt{qh}\,X\otimes\sqrt\tau(I-kU)\sqrt\tau$. Positivity of the environmental factor and $|k|<1$ give equal trace norms. Forward measurement of the decoded return changes each undone diagonal block from $w_s T_s$ to $(w_s-\beta)T_s+\beta T_{-s}$, giving the exact drift. Positivity of $\operatorname{Tr}[\sqrt\tau(\Pi_+-w_+I)\sqrt\tau(\Pi_+-w_+I)]$ gives $\beta\le(1-m^2)/4$.

The expectation of the perturbation against $\log B$ vanishes by the same anticommutation, as does its retained counterpart against $\log Q$. With $R_q(v)=\sqrt{(1-2q)^2+4qhv}$, differentiating the qubit entropy with respect to $v$ gives the exact loss
$$
 \Delta=qh\int_{r^2}^{r^2+t^2}\bigl(\ell(R_q(v))-m^2\ell(R_q(m^2v))\bigr)\,dv .
$$
By the positive series $\ell(x)=2\sum_{n\ge0}x^{2n}/(2n+1)$, the integrand is at least $(1-m^2)\ell(|1-2q|)$. Now $|k|\le |m|$ and $4m^2(1-m^2)\le1$ give the bound. At $q=1/2$, $m^2=1/2$, and $\tau$ pure with the stated weights, $\beta=(1-m^2)/4$. Sending $r,t\to0$ gives $\Delta/t^2\to(1-m^2)/2$ and $k\to m$, yielding equality in the limit. Faithful approaching values of $\tau$ preserve the same limit by continuity. The marginal identity follows from the equal diagonal populations of $A,B$. $\square$

**Corollary 1073.3 (Strict critical-copy experiment separation).**
There are faithful entangled pairs in Proposition 1073.2 with noncommuting actual retained marginals and scalar environmental commutants. The loss and residual agree exactly on the two sides of compression. The compressed source-return experiment simulates the original at every copy number. Along $N\Delta\to\lambda\in(0,\infty)$, the original and compressed equal-prior risks converge respectively to
$$
 \Phi\!\left(-\sqrt{\lambda(1-m^2)/2}\right),\qquad
 \Phi\!\left(-\sqrt{\lambda/2}\right)
$$
for a fixed $0<|m|<1$, where $\Phi$ is the standard normal distribution function. State simulation in the other direction has strictly positive limiting lower error.

**Proof.**
Take $q=1/2$, $r=t^4$ and $U=Z$ on an environmental qubit. Give $\tau$ diagonal weights $w_\pm$ and real off-diagonal $(1-\varepsilon)\sqrt{w_+w_-}$ with $\varepsilon=t^{24}$. The two environmental blocks $\tau,U\tau U$ have opposite nonzero transverse components and the same nonzero diagonal imbalance, hence scalar common commutant. The two retained Bloch vectors have a nonzero common $Y$ component and differ in $X$. For a retained off-diagonal of modulus $a>0$, direct partial transposition gives determinant
$$
 \frac{w_+^2w_-^2}{16}(2a\varepsilon-4a-\varepsilon)(2a\varepsilon-4a+\varepsilon)
               (2a\varepsilon-\varepsilon+2)(2a\varepsilon+\varepsilon-2).
$$
The four factors have signs $-,-,+,-$ for both $a=t^4/2$ and $a=\sqrt{t^8+t^2}/2$ when $0<t<1/4$. The two actual states are faithful and NPT.

The integral gives $\Delta/t^2\to(1-m^2)/2$. Replace $\tau$ by the pure state with the same two weights for the testing calculation. The source and return change by $O(\sqrt\varepsilon)$ per copy, using the two-dimensional square-root formula and the bounded $L$, so the total changes vanish. The compressed pair is independent of the off-diagonal of $\tau$. In the pure-factor model undo $W$ in the original pair, and undo $V_s$ on the compressed flag. The original retained pair has states $A$ and $\sum_s w_s T_s$, while the compressed conditional pair has $A,T_s$. Replace $B$ by $I/2$ and $k$ by $m$, with total tensor error $O(Nt^4)=o(1)$. The two pairs now commute. In the original record the $X$ means are $t,m^2t$. In the compressed record the flag has the two weights $w_s$ and the conditional means are $t,sm t$. The likelihood increment has variance $I t^2+O(t^3)$ and means $\pm I t^2/2+O(t^3)$ under the two hypotheses, with $I=(1-m^2)^2$ or $I=1-m^2$, respectively. This follows by the Taylor expansion of the two Bernoulli log ratios, conditional on the flag where applicable. Bounded triangular increments give the Gaussian likelihood limits and the displayed equal-prior risks. The decoder of Theorem 1073.1 simulates the ordered experiment exactly. In the other direction, pulling back the compressed optimal test shows that every maximum half-trace simulation error is at least the difference of the two optimal risks. This difference has a strictly positive limit. $\square$

The family supplies a finite-width physical compression and tests of its recomputed return. General strict-excess compression remains open.

## 追加锚（本行以下为增补区）

## 1074. Exact common reverse deficiency for a physical circle of return phases

Use the two-qubit family (954.7) with retained source $P=|L\rangle\langle L|$ and the exact product source $A=P\otimes I/2$. Keep $Q$ and the environmental Pauli matrix fixed. In the physical reference replace the retained Pauli $X$ by its conjugate under $U_\phi=\operatorname{diag}(1,e^{\mathrm{i}\phi})$ for each $\phi\in[0,2\pi)$. Denote the respective ordinary Petz returns by $Y_\phi$. Each actual reference has both prescribed marginals, and each source and return also has the same fair environmental flag. The retained partial trace observes the two-label laws of §1071 with every return phase sharing its alternative law.

**Theorem 1074.1 (One common channel for all phases).**
After $N$ copies write $\theta$ for the squared high-coordinate amplitude in the sign-aligned normalized one-copy return. Put $p_k=\binom Nk(1-\theta)^{N-k}\theta^k$ and $g=p_0$. The reverse deficiency in half trace norm from the retained experiment to the full experiment $(A^{\otimes N},(Y_\phi^{\otimes N})_\phi)$ is the unique $e\in(0,1)$ solving
$$
 \min_{\substack{q_k\ge0,\ \sum_k q_k=1\\ q_0\ge g(1-e)}}
                 \ \sum_k\frac{p_k}{e+q_k}=1 .
$$
At the minimizing vector,
$$
 q_0=\max\{g(1-e),\sqrt{p_0/\gamma}-e\},\qquad
 q_k=\max\{0,\sqrt{p_k/\gamma}-e\}\quad(k\ge1),
$$
with $\gamma>0$ chosen to normalize the sum. A common measure-and-prepare decoder attains the value. The same finite-copy value is obtained by using only the $N+1$ evenly spaced phases. Along the attaining critical sequence of (954.7) with $N\Delta\to\lambda>0$, the deficiency converges to the same formula with $p_k=e^{-\lambda}\lambda^k/k!$ on $k\ge0$.

**Proof.**
In the actual environmental sign basis, each ordinary return has fair weights and two rank-one conditional retained states. The negative sign is the conjugate of the positive sign by $Z$, which also fixes the source. Apply this reflection controlled by the sign, independently of $\phi$. The resulting experiment has a common independent fair flag and the pure retained return vector $(\sqrt{1-\theta}, e^{\mathrm{i}\phi}\sqrt\theta)^{\mathsf T}$, with an irrelevant common phase chosen consistently. These identities follow directly from the covariance of the two-dimensional root under $U_\phi$ and $Z$ and from both commuting with $P,Q$. Thus on $N$ copies, dropping and inserting the fair flag gives exact simulation in both directions to a pure phase experiment. In its symmetric occupation basis the null is $|0\rangle$ and the alternatives are
$$
 |\psi_\phi\rangle=\sum_k\sqrt{p_k}\,e^{\mathrm{i}k\phi}|k\rangle .
$$
The actual retained partial trace without using the flags has diagonal one-copy return $\operatorname{diag}(1-\theta,\theta)$ independently of $\phi$. The all-low event therefore gives an equivalent classical experiment, with null law $(1,0)$ and alternative law $(g,1-g)$. Reverse equivalence is obtained by appending the conditional alternative law on the other event.

Any candidate simulator can be compressed to the occupation span with a replacement state there. This fixes all targets and can only help the errors. Average the simulator output by all phase rotations. The source is fixed and the alternative inputs are identical. Convexity and unitary invariance of the trace norm imply that the averaged simulator has no larger worst error. Its two prepared densities are diagonal. With the $N+1$ equally spaced phases the same averaging leaves only diagonal entries, since all characters $0,\ldots,N$ are distinct on that group.

Let $r$ be the distribution prepared at the all-low event and $q$ the simulated alternative distribution. Error at the source is $1-r_0$. A diagonal simulator with source error at most $e$ produces exactly those alternative distributions satisfying $q_0\ge g(1-e)$. Necessity follows from $q=gr+(1-g)r'$ for the other preparation $r'$. For sufficiency put $r_0=\min(1,q_0/g)$ and distribute the remaining mass among other coordinates subject to $gr_k\le q_k$. The available mass suffices because $\sum q_k=1$. Then $r'=(q-gr)/(1-g)$ is a probability distribution.

The self-adjoint trace-zero difference $|\psi_\phi\rangle\langle\psi_\phi|-\operatorname{diag}(q)$ has at most one positive eigenvalue. Its half trace norm is that eigenvalue, or zero in the equality case. At $e>0$ this error is at most $e$ precisely when the difference is bounded above by $eI$. Conjugating that rank-one inequality by $(eI+\operatorname{diag}(q))^{-1/2}$ gives $\sum p_k/(e+q_k)\le1$. This criterion includes all phases with the same $q$.

For fixed $e$, the displayed minimizing coordinates sum to one for a unique $\gamma>0$. The sum is continuous and strictly decreasing while above the floor $g(1-e)$, with limiting values above and below one. In the infinite case each fixed positive $\gamma$ gives only finitely many positive coordinates because $p_k\to0$. The derivatives of the objective are $-p_k/(e+q_k)^2$. At each free positive coordinate they equal $-\gamma$, and at a coordinate held at zero or at the floor they are at least $-\gamma$. The convex tangent inequality thus proves optimality under the sum constraint. The minimized objective is strictly decreasing and continuous in $e\in(0,1]$. Continuity follows by changing the lower constraint on $q_0$ by at most $g$ times the change of $e$ and moving just that mass. The objective has bounded derivatives on each positive $e$ interval. For sufficiently small $e$ its value exceeds one, by applying Cauchy–Schwarz to any finite subset with $\sum\sqrt{p_k}>1$. At $e=1$ a distribution with positive mass on a positive $p_k$ gives a value below one. The unique root is therefore precisely the attained optimum.

On the critical sequence Corollary 954.2 gives $N\theta\to\lambda$, with the exact loss. The binomial distributions converge in $\ell^1$ to the Poisson law. Their square-root occupation vectors converge in norm uniformly in the phase, since common multiplication by the phase factors leaves the norm unchanged. One can embed the finite spaces in $\ell^2$ and use projection with replacement for the reverse approximate simulation. The classical experiment converges by $g\to e^{-\lambda}$. Composing these channels in both directions bounds the change in optimized deficiency by the sum of their vanishing errors. The same criterion on the limiting occupation space gives the claimed root and its attaining diagonal preparation. $\square$

Every return in this experiment is recomputed from its own faithful physical reference and the same actual source marginal. The common reverse loss concerns all phase labels at once. Its equality and attaining channel account for the information that the retained observation loses about the coherent phase.

## 追加锚（本行以下为增补区）

## 1075. Sharp small-loss and large-loss laws for the coherent phase circle

**Proposition 1075.1 (Critical phase-circle asymptotics).**
Let $e(\lambda)$ denote the Poisson-limit deficiency of Theorem 1074.1. For all sufficiently small $\lambda>0$, put $k=e^{-\lambda}\sqrt{\lambda}$ and $r=1-(1+\lambda)e^{-\lambda}$. Then
$$
 e(\lambda)=\frac{2k+r+\sqrt{(2k+r)^2+8r}}4
           =\sqrt{\lambda}-\tfrac34\lambda^{3/2}+O(\lambda^2).
$$
As $\lambda\to\infty$ one has
$$
 1-e(\lambda)\sim (2\pi\lambda)^{-1/2}.
$$

**Proof.**
Write $p_n=e^{-\lambda}\lambda^n/n!$. For small $\lambda$ consider the positive root displayed in the statement. It solves
$$
 \frac{(\sqrt{p_0}+\sqrt{p_1})^2}{1+2e}
           +\frac{r}{e}=1,
$$
as follows by clearing denominators and using $(\sqrt{p_0}+\sqrt{p_1})^2=1-r+2k$. With $A=(1+2e)/(\sqrt{p_0}+\sqrt{p_1})$, the two candidate positive coordinates are $q_i=A\sqrt{p_i}-e$ for $i=0,1$. Expansion of the root gives $e=\sqrt\lambda-\frac34\lambda^{3/2}+O(\lambda^2)$ and $A=1+\sqrt\lambda+O(\lambda)$. Hence $q_1=\lambda+O(\lambda^{3/2})>0$ and $q_0=1-\lambda+O(\lambda^{3/2})>p_0(1-e)$. For $n\ge2$, $A\sqrt{p_n}=O(\lambda)$ uniformly, which is below $e$. Thus exactly these two coordinates are active in Theorem 1074.1 and the root gives the actual optimum.

For large $\lambda$ let $p_*=\max_n p_n$. The rank-one effect on the true coherent alternative gives error at least $1-\sum p_nq_n\ge1-p_*$ for any diagonal preparation. On the other hand choose a contiguous window of $K$ integers around a mode with $K\to\infty$ and $K^2/\lambda\to0$. The exact adjacent probability ratios $\lambda/(n+1)$ imply $p_n=(1-o(1))p_*$ uniformly on that window. Prepare the vacuum on the null input. Allocate the entire other preparation uniformly to the window, excluding the vacuum. The resulting alternative distribution $q$ has $q_0=p_0$ and satisfies $\sum p_nq_n=(1-o(1))p_*$ and $\max q_n=o(1)$. If its alternative error is $e_q$, then $1-p_*\le e_q\le1$ and its rank-one equation gives exactly
$$
 1-e_q=\sum_n\frac{p_n q_n}{e_q+q_n}.
$$
Thus $1-e_q\sim p_*$. The bound for every preparation and the attaining order of this explicit one imply $1-e(\lambda)\sim p_*$. Stirling's formula at a Poisson mode gives the stated limit. $\square$

Both asymptotic laws use the common reverse channel criterion of §1074 and therefore retain the full physical phase orbit.

## 追加锚（本行以下为增补区）

## 1076. Multiphase physical compression, sharp finite four and exact three-label deficiency

All logarithms are natural. For the retained qubit and erased environment write $P=\operatorname{Tr}_E\rho$, $Q=\operatorname{Tr}_E\sigma$, $L=Q^{-1/2}PQ^{-1/2}$, $Y=\sqrt\sigma(L\otimes I)\sqrt\sigma$, and $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$. For an environment channel $C$, put $M=\operatorname{id}\otimes C$ and recompute $Y_C$ from $\sigma_C=M\sigma$ and the same $P,Q$. The residuals $e=\|\rho-Y\|_1$, $e_C=\|\rho_C-Y_C\|_1$ and forward drift $d_F=\|M(Y)-Y_C\|_1$ use unhalved trace norm; simulation distances below use half trace norm.

**Theorem 1076.1 (Global decoder for every finite phase spectrum).** Let $U=\sum_jz_j\Pi_j$ be unitary, $|z_j|=1$, let $\tau$ be a density with $w_j=\operatorname{Tr}\tau\Pi_j>0$, and set $\mu=\operatorname{Tr}\tau U$, $V_j=\operatorname{diag}(1,z_j)$, $W=\operatorname{diag}(I,U)$. For arbitrary qubit densities $A,B$ with $B>0$, take $\rho=W(A\otimes\tau)W^*$ and $\sigma=W(B\otimes\tau)W^*$. Spectral measurement $C(X)=\sum_j\operatorname{Tr}(\Pi_jX)|j\rangle\langle j|$ has a common global CPTP decoder recovering $\rho,\sigma,Y$ exactly from $\rho_C,\sigma_C,Y_C$. Moreover $\Delta_C=\Delta$ and $e\le e_C$.

*Proof.* The true retained marginals are $P=\Phi_\mu(A)$, $Q=\Phi_\mu(B)>0$, where $\Phi_\mu$ multiplies the upper-right entry by $\bar\mu$. The output blocks and recomputed return are
$$
 \rho_{C,j}=w_jV_jAV_j^*,\qquad \sigma_{C,j}=w_jV_jBV_j^*,\qquad
 T_j=\sqrt B V_j^*LV_j\sqrt B,\qquad Y_{C,j}=w_jV_jT_jV_j^*.
$$
For every operator $X$ on the entire retained-qubit/flag space, let $X_j=(I\otimes\langle j|)X(I\otimes|j\rangle)$ and define
$$
 \mathcal D(X)=W\left[\sum_j V_j^*X_jV_j\otimes\frac{\sqrt\tau\Pi_j\sqrt\tau}{w_j}\right]W^* .
$$
This measures the flag, applies a conditional unitary and prepares a trace-one environmental density; it is CPTP on all inputs, including inputs with flag coherences. Summing the environmental numerators recovers $\rho,\sigma$. The identity $W^*(L\otimes I)W=\sum_jV_j^*LV_j\otimes\Pi_j$ also gives $\mathcal D(Y_C)=Y$. Zero-weight outcomes, if present, may be retained with arbitrary trace-one preparations: positivity of $\tau$ makes all their target blocks zero. Unitary/product and direct-sum relative entropy identities give
$$
 D(\rho\Vert\sigma)=D(A\Vert B)=D(\rho_C\Vert\sigma_C),\qquad
 \Delta_C=\Delta=D(A\Vert B)-D(P\Vert Q).
$$
Trace-norm contraction proves the assertion. The decoder acts jointly on the retained qubit and flag; only the compressor is environment-only. Its output width is the number of phases. $\square$

**Theorem 1076.2 (Sharp finite constants with the physical shared marginal).** Assume $\mu=m\in[0,1)$ is real. For $q\in(0,1)$, $h_0=1-q$, $0\le r<1$ and real $t$ with $r^2+t^2<1$, put
$$
 B=\begin{pmatrix}q&\mathrm{i}r\sqrt{qh_0}\\-\mathrm{i}r\sqrt{qh_0}&h_0\end{pmatrix},\qquad
 A=B+t\sqrt{qh_0}X,\qquad s=m^2,\quad v=r^2,\quad a=\sqrt{\frac{1-v}{1-sv}},\quad k=ma,\quad c=\frac{tm}{\sqrt{1-sv}}.
$$
Then $e^2\le e_C^2\le4\Delta$ and $d_F^2\le4\Delta$. Each ratio has supremum four, already among faithful coherent three-phase examples. Both actual environmental marginals are exactly $\nu=q\tau+h_0U\tau U^*$, and $C(\nu)$ has weights $w_j$.

*Proof.* Put $G_{ij}=\operatorname{Tr}(\Pi_i\sqrt\tau\Pi_j\sqrt\tau)=\|\Pi_i\sqrt\tau\Pi_j\|_2^2$, $D_w=\operatorname{diag}(w)$ and $H=D_w-G$. These retain the full environmental coherence. The Gram representation by $\tau^{1/4}\Pi_j\tau^{1/4}$ and projection onto their sum $\sqrt\tau$ give $G\succeq ww^{\mathsf T}$; the Laplacian identity gives $G\preceq D_w$. Hence, for $h=Gz-D_wz$,
$$
 G\mathbf1=w,\qquad ww^{\mathsf T}\preceq G\preceq D_w,\qquad
 HD_w^{-1}H\preceq H\preceq D_w-ww^{\mathsf T},\qquad
 \left(\sum_i|h_i|\right)^2\le\sum_i\frac{|h_i|^2}{w_i}\le z^*Hz\le1-s.
$$
Indeed $x^*Hx=\tfrac12\sum_{ij}G_{ij}|x_i-x_j|^2$. Pure $\tau$ gives $G=ww^{\mathsf T}$, whereas phase-diagonal $\tau$ gives $G=D_w$; neither substitution is made in the estimates. After undoing $V_i$, the measured original return has block $\sum_jG_{ij}T_j$, while recomputation has block $w_iT_i$.

Anticommutation of $X$ with the traceless parts of $B,Q$ gives $L=I+cX$, $T_j=B+c\sqrt B Z(z_j)\sqrt B$, where $Z(u)=\left(\begin{smallmatrix}0&u\\\bar u&0\end{smallmatrix}\right)$. Determinant and trace give
$$
 \sqrt B X\sqrt B=\sqrt{qh_0(1-v)}X,\qquad
 \|\sqrt B Z(u)\sqrt B\|_1=2\sqrt{qh_0}\sqrt{(1-v)(\operatorname{Re}u)^2+(\operatorname{Im}u)^2}.
$$
Consequently the exact, genuinely recomputed quantities are
$$
 \begin{aligned}
 e_C&=2|t|\sqrt{qh_0}\sum_jw_j\sqrt{(1-k\operatorname{Re}z_j)^2+\frac{k^2(\operatorname{Im}z_j)^2}{1-v}},\\
 W^*(\rho-Y)W&=\frac{t}{\sqrt{1-v}}(\sqrt B\otimes\sqrt\tau)
       \begin{pmatrix}0&I-kU\\I-kU^*&0\end{pmatrix}(\sqrt B\otimes\sqrt\tau),\\
 d_F&=\frac{2|tm|\sqrt{qh_0}}{\sqrt{1-sv}}
       \sum_i\sqrt{(1-v)(\operatorname{Re}h_i)^2+(\operatorname{Im}h_i)^2}.
 \end{aligned}
$$
The covariance bound and weighted Cauchy--Schwarz imply, with $N(v,s)=1+s-2sa$,
$$
 d_F^2\le\frac{4t^2qh_0s(1-s)}{1-sv},\qquad
 e^2\le e_C^2\le4t^2qh_0N(v,s).
$$
For the second bound, the mean of the squared summand is $1-2sa+s[1-v\mathbb E(\operatorname{Re}z)^2]/(1-sv)\le N(v,s)$, since $\mathbb E\operatorname{Re}z=m$. Both envelopes are attained at fixed $m,v$ by equal weights at $m\pm\mathrm{i}\sqrt{1-m^2}$, with pure $\tau$ for drift and phase-diagonal $\tau$ for $e=e_C$.

Let $\ell(x)=\log((1+x)/(1-x))/x$, $\ell(0)=2$, $R_q(u)=\sqrt{(1-2q)^2+4qh_0u}$, and $F_q(u,s)=\ell(R_q(u))-s\ell(R_q(su))$. Perpendicularity gives $\operatorname{Tr}((A-B)\log B)=0$ and its retained analogue. Differentiating the two qubit entropies therefore gives the true finite loss
$$
 \Delta=qh_0\int_v^{v+t^2}F_q(u,s)\,du\ge qh_0t^2F_q(v,s).
$$
The inequality follows from the positive power series for $\ell$: each coefficient of $u^j$ in $F_q$ contains $1-s^{j+1}\ge0$. To pay the two envelopes, set $g(u)=u\ell(R_q(u))$ and $\beta=(1-2q)^2$. Direct differentiation, interpreted continuously at $R=0$, gives
$$
 g'(u)-\frac1{1-u}=\frac{R^2+\beta}{R^3}\operatorname{atanh}R-\frac\beta{R^2}\ge1,\qquad R=R_q(u).
$$
For $v>0$, integrate from $sv$ to $v$ and use $-\log a\ge1-a$, $sv\le1$ to obtain
$$
 F_q(v,s)\ge(1-s)-\frac{2\log a}{v}\ge N(v,s),\qquad
 F_q(v,s)\ge(1-s)\left(1+\frac1{1-sv}\right),\qquad
 \frac{d_F^2}{\Delta}\le\frac{4s}{2-sv}\le4.
$$
At $v=0$, $F_q(0,s)=(1-s)\ell(|1-2q|)\ge2(1-s)$ proves the same conclusions. If $t=0$ all quantities vanish; otherwise $\Delta>0$. Equal diagonals of $A,B$ prove the asserted physical marginal identity. No rank, eigenvalue, phase-spacing or finite-loss floor was imposed. $\square$

**Proposition 1076.3 (Faithful coherent three-phase sharpness).** Let $\theta\downarrow0$, $w=(1/2,1/4,1/4)$ and take raw phases $e^{-\mathrm{i}\theta},e^{\mathrm{i}\theta},e^{\mathrm{i}(\theta+\theta^2)}$. Rotate all three by the conjugate phase of their mean, so their new mean is $m>0$. Put $q=1/2$, $r^2=1-\theta$, $t=\theta^2$, $v_0=(\sqrt{w_j})_j$, $D_0=\operatorname{diag}(w)$ and $\kappa=\theta^{40}$. Then $\tau_d=(1-\kappa)D_0+\kappa v_0v_0^*$ attains $e^2/\Delta,e_C^2/\Delta\to4$, while $\tau_p=(1-\kappa)v_0v_0^*+\kappa D_0$ attains $d_F^2/\Delta,e_C^2/\Delta\to4$. On the latter path both physical states are faithful and entangled and $[P,Q]\ne0$.

*Proof.* The three phases are distinct, have arguments $-\theta+O(\theta^2),\theta+O(\theta^2),\theta+O(\theta^2)$, and satisfy
$$
 1-s\sim\theta^2,\quad 1-sv\sim\theta,\quad k=1-\theta/2+O(\theta^2),\quad
 F_{1/2}(u,s)\sim\theta\ \text{uniformly on }[v,v+t^2],\quad
 \Delta\sim\theta^5/4,\quad e_C\sim\theta^{5/2}.
$$
The uniform estimate follows from $g'(u)=1/(1-u)+\operatorname{atanh}(\sqrt u)/\sqrt u$ and the mean value theorem. At $\tau=D_0$, $e=e_C$; square-root Lipschitz continuity near $D_0$ changes the original residual by $O(|t|\kappa/\sqrt\theta)=o(\theta^{5/2})$. At $\tau=v_0v_0^*$, $h_i=w_i(m-z_i)$ and $\sum_i|\operatorname{Im}h_i|\sim\theta$, giving $d_F\sim\theta^{5/2}$. Passing to $\tau_p$ changes $G$ by $O(\sqrt\kappa)$ and the drift by $O(\theta^{3/2}\sqrt\kappa)=o(\theta^{5/2})$. On this pure endpoint, however, $e=|t|(1-mk)=O(\theta^3)$; the two original-score and drift sharpness paths are distinct.

Both environmental densities are faithful, have exactly the prescribed diagonal $w$, and have nonzero coherence. Their square roots have strictly positive off-diagonal entries: apply the resolvent integral for the square root and the rank-one inverse formula to a positive diagonal matrix plus a positive rank-one matrix. Thus every $G_{ij}>0$, and $H$ has kernel $\operatorname{span}(\mathbf1)$ and rank two. The actual shared marginal is always $(\tau+U\tau U^*)/2$. At the pure endpoint put $u_0=Uv_0$, $x=(u_0-mv_0)/\sqrt{1-s}$ and $y=v_0$. The retained partial transpose of $\sigma$, compressed to $|0\rangle x,|1\rangle y$, has diagonal $0,s/2$ and determinant $-|B_{01}|^2(1-s)\sim-\theta^2/4$. The source has the same calculation with $A_{01}$. Perturbation by $O(\kappa)$ preserves negativity for $\tau_p$; faithfulness and $mrt\ne0$ give the remaining assertions. $\square$

**Theorem 1076.4 (Exact critical deficiency of the actual triple).** On the $\tau_p$ path of Proposition 1076.3 let $N\Delta\to\lambda\in(0,\infty)$. Write $O_N=(\rho^{\otimes N},\sigma^{\otimes N},Y^{\otimes N})$, $C_N=(\rho_C^{\otimes N},\sigma_C^{\otimes N},Y_C^{\otimes N})$, and define $\delta(O_N\to C_N)=\inf_K\max_j\tfrac12\|K(O_{N,j})-C_{N,j}\|_1$, over common CPTP maps. Then
$$
 \delta(C_N\to O_N)=0\quad\text{for every }N,\qquad
 \lim\delta(O_N\to C_N)=\frac12-\Phi(-\sqrt\lambda).
$$
*Proof.* First use pure $\tau=v_0v_0^*$. Undoing $W$ gives the original source and return as $A,S_0$ tensored with that pure state, where $S_0=B+tmkX/2$. For qubit Bloch vectors $a,b$, squared root fidelity obeys $1-F_2=(|a-b|^2+[\sqrt{1-|a|^2}-\sqrt{1-|b|^2}]^2)/4$. Here $a=(t,-r,0)$, $b=(tmk,-r,0)$, and $1-F_2(A,S_0)=O(\theta^6)$. Since $N=\Theta(\theta^{-5})$, tensor fidelity implies $d(\rho^{\otimes N},Y^{\otimes N})\to0$, where $d$ denotes half trace distance.

Undo $V_i$ on compressed flag $i$, write $z_i=e^{\mathrm{i}\phi_i}$ and $\zeta_i=cr\sin\phi_i$. The source has flag law $w_i$ and conditional state $A$; the return has law $w_i(1+\zeta_i)$ and conditional state $T_i/(1+\zeta_i)$. In particular
$$
 \sum_iw_i\zeta_i=0,\quad \max_i|\zeta_i|=O(\theta^{5/2}),\quad
 J=\sum_iw_i\zeta_i^2\sim\theta^5,\quad J/\Delta\to4.
$$
The conditional return Bloch vector is $(tk\cos\phi_i,-r-c\sin\phi_i,0)/(1+\zeta_i)$. Its differences from $A$ are $O(\theta^3)$ and $O(\theta^{7/2})$ in the two coordinates. Its determinant gap is exactly $1-|b_i|^2=\theta(1-c^2)/(1+\zeta_i)^2$, while $1-|a|^2=\theta-t^2$; their square roots differ by $O(\theta^3)$. The same fidelity identity therefore gives $1-F_2(A,T_i/(1+\zeta_i))=O(\theta^6)$ uniformly. Replacing every conditional return qubit by $A$ changes the $N$-copy state by $o(1)$ in half trace norm.

The full compressed binary experiment consequently has the flag-only limit. Its log-likelihood increments $\log(1+\zeta_i)$ have means $\mp J/2+o(J)$ and variance $J+o(J)$ under source and return. Bounded triangular increments satisfy Lindeberg, and $NJ\max_i|\zeta_i|\to0$ controls the cubic remainder. The equal-prior risk tends to $\Phi(-\sqrt\lambda)$, so $d(\rho_C^{\otimes N},Y_C^{\otimes N})\to1-2\Phi(-\sqrt\lambda)$. Restoring $\tau_p$ leaves the compressed states unchanged and changes each original state or return by $O(\sqrt\kappa)$ per copy, because $L=I+cX$ stays bounded. Since $N\sqrt\kappa\to0$, all these limits hold for the faithful physical path.

For the matching upper bound, the original source and reference, after undoing $W$ and tracing $E$, are exactly $A,B$, even for $\tau_p$. Independently measure $X$ on every retained qubit and compare its sample mean with $t/2$. The means are $t$ and $0$ and the variance of each sample mean is at most $1/N$; Chebyshev bounds each error by $4/(Nt^2)=o(1)$ since $Nt^2\to\infty$. The original return is $o(1)$ from the source, so the same measurement groups source/return against reference with vanishing error. On the reference outcome prepare the actual $\sigma_C^{\otimes N}$, and on the other outcome prepare $(\rho_C^{\otimes N}+Y_C^{\otimes N})/2$. This global measure-and-prepare channel has reference error $o(1)$ and both other errors at most $\tfrac12d(\rho_C^{\otimes N},Y_C^{\otimes N})+o(1)$.

Conversely, half-norm triangle and contraction give $d(\rho_C^{\otimes N},Y_C^{\otimes N})\le2\varepsilon+d(\rho^{\otimes N},Y^{\otimes N})$ for every simulator with maximum triple error $\varepsilon$. This matches the upper limit. Theorem 1076.1 tensorizes to give the exact opposite direction, including the actual reference label. $\square$

The controlled-involution mechanism of §1073 is reused; the finite-four comparison and triple limit above concern the stated perpendicular-source family. Arbitrary joint-source coefficient-six bounds, arbitrary-$A,B$ multiphase score bounds and dimension-uniform strict-excess compression remain open.

## 追加锚（本行以下为增补区）

## 1077. Exact three-phase extremization, affine certificates and a sharp diagonal-reference bound

All logarithms are natural and all residual norms are unhalved. Fix qubit densities $A\ge0$, $B>0$ and a physical phase mean $m\in\mathbb C$, $|m|\le1$.
For $|z|=1$ put $V_z=\operatorname{diag}(1,z)$, and let $\Phi_m$ preserve diagonal entries and multiply the upper-right entry by $\bar m$. Define

$$
 P=\Phi_m(A),\qquad Q=\Phi_m(B)>0,\qquad L=Q^{-1/2}PQ^{-1/2},\qquad
 T_z=\sqrt B\,V_z^*LV_z\sqrt B,\qquad f(z)=\|A-T_z\|_1 .
$$

**Theorem 1077.1 (Exact maximum over actual phase laws).** Let $\mathcal P_m$ be the probability measures $\pi$ on the unit circle satisfying $\int z\,d\pi(z)=m$. Then

$$
 E(A,B,m):=\max_{\pi\in\mathcal P_m}\int f(z)\,d\pi(z)
 =\max_{\substack{1\le n\le3,\ w_j\ge0,\ |z_j|=1\\
                         \sum_jw_j=1,\ \sum_jw_jz_j=m}}\sum_jw_jf(z_j).
$$

This is also the exact maximum physical ordinary-Petz residual over all finite controlled-unitary models of §1076.1 with these $A,B,m$.
Every such model has the same actual entropy loss $\Delta=D(A\Vert B)-D(P\Vert Q)$. If $|m|<1$, its affine dual is attained:

$$
 E(A,B,m)=\min_{\substack{a\in\mathbb R,\ h\in\mathbb R^2\\
 a+h_1\operatorname{Re}z+h_2\operatorname{Im}z\ge f(z)\ (|z|=1)}}
                 \bigl(a+h_1\operatorname{Re}m+h_2\operatorname{Im}m\bigr).
$$

*Proof.* The function $f$ is continuous. The convex hull $K$ of $(\operatorname{Re}z,\operatorname{Im}z,f(z))$ is compact in $\mathbb R^3$.
Every probability-law barycenter belongs to $K$, by approximation or separation; conversely every point of $K$ is a finite such barycenter.
Thus the top height $F(x)$ of $K$ above each point $x$ of the closed unit disk exists, is finite and concave, and $E=F((\operatorname{Re}m,\operatorname{Im}m))$.
Its hypograph is closed and convex. At an interior $m$, a supporting plane at $(m,F(m))$ has normal $(u,\beta)$ with $\beta\ge0$, since the hypograph extends downwards.
If $\beta=0$, the supporting inequality on the entire disk and interiority of $m$ force $u=0$, impossible for a supporting normal. Hence $\beta>0$.
Dividing by $\beta$ produces an affine function $g(x)=a+h\cdot x$ with $F(x)\le g(x)$ on the disk and $F(m)=g(m)$.
In particular $g(z)\ge f(z)$ on the circle. In any finite representation of $(m,F(m))$, the nonnegative slacks $g(z)-f(z)$ have weighted sum zero.
All positive-weight points therefore lie on its contact plane. Carathéodory's theorem within that plane, of affine dimension at most two, reduces the representation to at most three actual circle points.
Every affine majorant bounds every phase-law integral by $g(m)$, while this contact representation attains that bound; this proves the maximum and the attained dual.

For the physical assertion, take any finite $U=\sum_jz_j\Pi_j$, density $\tau$, weights $w_j=\operatorname{Tr}\tau\Pi_j$ and $\operatorname{Tr}\tau U=m$.
Set $W=\operatorname{diag}(I,U)$, $\rho=W(A\otimes\tau)W^*$ and $\sigma=W(B\otimes\tau)W^*$. These are the actual joint states, with retained marginals $P,Q$.
Theorem 1076.1 gives spectral-measurement blocks $\rho_{C,j}=w_jV_jAV_j^*$, $Y_{C,j}=w_jV_jT_jV_j^*$ and a global CPTP decoder recovering $\rho,\sigma,Y$ exactly.
Consequently $e=\|\rho-Y\|_1\le e_C=\sum_jw_jf(z_j)\le E$, and unitary/product and direct-sum entropy cancellation give the stated $\Delta$.
Conversely use an attaining law with at most three positive weights, $U=\operatorname{diag}(z_j)$ and $\tau=\operatorname{diag}(w_j)$. The joint states and their actual return are already flag diagonal, so $e=e_C=E$.
For $|m|=1$, $\int|z-m|^2\,d\pi=0$ forces $\pi=\delta_m$; then $P=V_mAV_m^*$, $Q=V_mBV_m^*$ and $T_m=A$, so $E=\Delta=0$. $\square$

**Theorem 1077.2 (A finite semidefinite certificate).** For $|m|<1$ the dual above is an exact finite SDP, without a spectral floor on $B$.
Write $A-T_z=(s(z)I+r(z)\cdot\boldsymbol\sigma)/2$, where $\boldsymbol\sigma$ is the Pauli triple. The real scalar $s$ and real vector $r$ are affine in $\operatorname{Re}z,\operatorname{Im}z$.
For a variable real affine $g(z)=a+h_1\operatorname{Re}z+h_2\operatorname{Im}z$, form $M(z)=g(z)I+r(z)\cdot\boldsymbol\sigma=M_0+M_1z+M_1^*z^{-1}$.
Expand $g\pm s=c_\pm+u_\pm\operatorname{Re}z+v_\pm\operatorname{Im}z$. Minimize $g(m)$ subject to

$$
 \begin{pmatrix}c_\pm+u_\pm&v_\pm\\v_\pm&c_\pm-u_\pm\end{pmatrix}\succeq0,\qquad
 G=\begin{pmatrix}G_{00}&G_{01}\\G_{01}^*&G_{11}\end{pmatrix}\succeq0,\qquad
 G_{00}+G_{11}=M_0,\quad G_{01}=M_1 ,
$$

where $G_{00},G_{11}$ are Hermitian $2\times2$ matrices. Complex Hermitian constraints may equivalently be written as real symmetric constraints.

*Proof.* The two eigenvalues of $A-T_z$ are $(s\pm\|r\|_2)/2$, so $f(z)=\max\{|s(z)|,\|r(z)\|_2\}$.
Thus $g\ge f$ is equivalent to $g+s\ge0$, $g-s\ge0$ and $M(z)\succeq0$ on the circle. This uses no assertion that each $T_z$ has trace one.
A real affine scalar $c+u\operatorname{Re}z+v\operatorname{Im}z$ is nonnegative there exactly when $c\ge\sqrt{u^2+v^2}$, which is precisely its displayed $2\times2$ LMI.
For the matrix condition, the degree-one matrix Fejér–Riesz theorem factors a strictly positive $M$ as $(F_0+zF_1)^*(F_0+zF_1)$.
Its coefficient Gram matrix $G_{ij}=F_i^*F_j$ satisfies the displayed constraints. For a merely positive semidefinite $M$, factor $M+\varepsilon I$ instead.
The resulting positive Grams have $\operatorname{Tr}G=\operatorname{Tr}M_0+2\varepsilon$, hence are bounded; along $\varepsilon\downarrow0$ a convergent subsequence supplies the required Gram for $M$.
Conversely $[I\ \bar z I]G[I\ zI]^{\mathsf T}=M(z)\succeq0$ for every $|z|=1$, where the column has blocks $I,zI$.
All coefficient equalities and matrix inequalities are affine in the decision variables, so this is a finite SDP; Theorem 1077.1 proves its exact value and attainment.
At $|m|=1$ the physical maximum is instead the singleton value already proved; attainment of the affine dual is not asserted at that boundary. $\square$

**Theorem 1077.3 (Diagonal reference, arbitrary source rank, sharp constant two).** If $B=\operatorname{diag}(\beta,1-\beta)$, $0<\beta<1$, every model of Theorem 1077.1 satisfies $e^2\le e_C^2\le2\Delta$.
The constant two is sharp over this class, already with faithful sources and references.

*Proof.* Here $Q=B$ and $T_z=V_z^*PV_z$. Put $x=2|A_{01}|$, $b=A_{00}-A_{11}$ and $\eta=|m|^2$. Then

$$
 f(z)=x|1-\bar m z|,\qquad e_C^2\le x^2\int|1-\bar m z|^2\,d\pi=x^2(1-\eta).
$$

Since $\log B$ is diagonal and $A,P$ have equal diagonals, $\Delta=S(P)-S(A)$. For $H(R)=h((1-R)/2)$, binary entropy in natural units, $H'(R)=-\operatorname{atanh}R$.
For faithful $A$, the exact Bloch radii are $\sqrt{b^2+x^2}$ and $\sqrt{b^2+\eta x^2}$, and differentiation gives

$$
 \Delta=\frac{x^2}{2}\int_\eta^1
 \frac{\operatorname{atanh}\sqrt{b^2+t x^2}}{\sqrt{b^2+t x^2}}\,dt
 \ge\frac{x^2}{2}(1-\eta).
$$

The integrand has value one at zero and is at least one elsewhere. For singular $A$, apply the inequality to $(1-\varepsilon)A+\varepsilon I/2$ and pass to the limit.
Entropy and $e_C$ are continuous at fixed $B>0$, so the result holds at every source rank, with no uniform lower eigenvalue bound; the decoder gives the assertion for coherent $\tau$ as well.
For sharpness take $B=I/2$, $m=0$, phases $1,-1$ with equal weights, diagonal $\tau$, and $A_\epsilon=(I+\epsilon X)/2$.
Then $e=e_C=\epsilon$ and $\Delta=\log2-h((1-\epsilon)/2)=\epsilon^2/2+O(\epsilon^4)$, giving $e^2/\Delta\to2$. $\square$

The three-flag result concerns maximization over phase laws at fixed $A,B,m$. The original-state compression problem fixes the input and asks for a channel acting only on its environment.
For arbitrary non-diagonal $B$, the controlled-family coefficient-six inequality remains unresolved; the extremal reduction and SDP do not prove it. General original-state score-preserving compression also remains open.

## 追加锚（本行以下为增补区）

## 1078. Positive entropy loss, the zero-mean six bound and a sharp reference boundary

The source pin is 54cde85e6bbeea98d80cc894fffa660b81076cee, at docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XVIII.md; the physical reduction is Theorem 1076.1.
All logarithms are natural, all trace norms are unhalved, and $A\ge0$, $B>0$ are arbitrary qubit densities. Source faithfulness is not assumed.
Let $U=\sum_jz_j\Pi_j$ be a finite-dimensional unitary, $\tau$ any environment density, $w_j=\operatorname{Tr}(\tau\Pi_j)$ and $\mu=\sum_jw_jz_j$. Omit zero weights.
Set $W=\operatorname{diag}(I,U)$, $\rho=W(A\otimes\tau)W^*$, $\sigma=W(B\otimes\tau)W^*$ and $\Phi_\mu(X)_{01}=\bar\mu X_{01}$, with diagonal entries preserved. Thus
$$
 P=\operatorname{Tr}_E\rho=\Phi_\mu(A),\quad Q=\operatorname{Tr}_E\sigma=\Phi_\mu(B)>0,\quad
 L=Q^{-1/2}PQ^{-1/2},\quad Y=\sqrt\sigma(L\otimes I)\sqrt\sigma,\quad e=\|\rho-Y\|_1.
$$
Unitary/product cancellation gives the actual loss $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)=D(A\Vert B)-D(P\Vert Q)$, also when $\tau$ is singular.
The decoder of Theorem 1076.1 gives $e\le e_C:=\sum_jw_j\|A-T_j\|_1$, where $T_j=\sqrt B\,V_j^*LV_j\sqrt B$ and $V_j=\operatorname{diag}(1,z_j)$.
These are the actual returns; individual $T_j$ need not have trace one. The phase-law extremization and diagonal-reference coefficient two are treated in §1077.
If $|\mu|=1$, $\sum_jw_j|z_j-\mu|^2=0$ forces every retained phase to equal $\mu$; then $T_j=A$ and $\Delta=e=e_C=0$.

**Theorem 1078.1 (Actual two-square Bregman loss).** Write $A=(I+a\cdot\boldsymbol\sigma)/2$, $B=(I+b\cdot\boldsymbol\sigma)/2$, so $|a|\le1$, $|b|<1$.
Put $m=|\mu|$, $s=m^2$, $M=\operatorname{diag}(m,m,1)$ and
$$
 f(r)=\tfrac12[(1+r)\log((1+r)/2)+(1-r)\log((1-r)/2)],\quad
 h(r)=\operatorname{atanh}(r)/r,\quad h(0)=1,\qquad F_m(x)=f(|x|)-f(|Mx|).
$$
Write $x=(u_x,z_x)\in\mathbb R^2\times\mathbb R$, $d=a-b$, $d_v=(\sqrt v\,d_u,d_z)$ and $k_x(t,v)=1-t^2(z_x^2+v|u_x|^2)$. For $m<1$,
$$
 \Delta=F_m(a)-F_m(b)-\nabla F_m(b)\cdot(a-b),\qquad
 \nabla F_m(b)=h(|b|)b-h(|Mb|)M^2b,
$$
$$
 \boxed{\displaystyle\Delta=\frac12\int_s^1\!\int_0^1
 \left[\frac{|u_a-(k_a/k_b)u_b|^2}{k_a}
       +\frac{t^2|u_b|^2|d_v|^2}{k_b^2}\right]dt\,dv.}
$$
The integrand is nonnegative, interpreted by its improper integral at $k_a=0$; throughout $k_b\ge1-|b|^2>0$.

*Proof.* The common output diagonal unitary removing $\arg\mu$ leaves relative entropy unchanged, so the output Bloch vectors can be taken as $Ma,Mb$.
Since $\operatorname{Tr}X\log X=f(|x|)$ and $\nabla_x f(|x|)=h(|x|)x$, direct expansion of both relative entropies gives the displayed Bregman identity at the original $b$.
Using $h(r)=\int_0^1(1-t^2r^2)^{-1}dt$ and differentiating in the transverse attenuation parameter gives
$$
 F_m(x)=\frac12\int_s^1\!\int_0^1\frac{|u_x|^2}{k_x(t,v)}dt\,dv.
$$
For fixed $t,v$, set $g(x)=|u_x|^2/k_x$ and $Dk_b[d]=-2t^2(\sqrt v\,u_b,z_b)\cdot d_v$. Expansion of one square gives the exact identity
$$
 g(a)-g(b)-Dg(b)[d]
 =\frac{|u_a-(k_a/k_b)u_b|^2}{k_a}
  +\frac{|u_b|^2}{k_b^2}\bigl(k_b-k_a+Dk_b[d]\bigr)
 =\frac{|u_a-(k_a/k_b)u_b|^2}{k_a}+\frac{t^2|u_b|^2|d_v|^2}{k_b^2}.
$$
The last equality uses the exact quadratic remainder of $k$. Integrating proves the formula for $|a|<1$.
For $|a|=1$, first integrate over $0\le t\le r<1$, then let $r\uparrow1$. The nonnegative right side increases, while the integral for $F_m(a)$ converges to its finite endpoint value, with $0\log0=0$.
The reference integral and its first derivative converge uniformly by $k_b\ge1-|b|^2$. This proves the same identity for every source rank.
For $s<1$, equality holds precisely when $a=b$ if $u_b\ne0$, and precisely when $u_a=0$ if $u_b=0$, directly from the two nonnegative terms. $\square$

**Theorem 1078.2 (Uniform six at zero complex mean).** If $\operatorname{Tr}(\tau U)=0$, every physical pair above satisfies $e^2=e_C^2\le6\Delta$, with arbitrary coherent or singular $\tau$.
For $0<p=A_{00}<1$, let $\Omega$ minimize $D(X\Vert B)$ over densities with diagonal $(p,1-p)$, and put
$$
 d_*=D(A\Vert\Omega),\qquad \delta_*=D(\Omega\Vert B)-D(\operatorname{diag}A\Vert\operatorname{diag}B).
$$
Then $\Delta=d_*+\delta_*$, and the stronger comparison is
$$
 e_C\le\sqrt{\frac{2d_*}{h(|2p-1|)}}+2\sqrt{1-e^{-\delta_*}},\qquad
 e_C^2\le\left(4+\frac2{h(|2p-1|)}\right)\Delta\le6\Delta.
$$

*Proof.* Here $P=\operatorname{diag}A$, $Q=\operatorname{diag}B$ and $L$ is diagonal. Hence every $T_j$ equals the density $T=\sqrt B L\sqrt B$.
Moreover $[W,L\otimes I]=0$, so $Y=W(T\otimes\tau)W^*$ and $e=e_C=\|A-T\|_1$ exactly. This preserves the original $A,B,\tau$, including environment coherence.
The constraint set for $\Omega$ is compact, and strict convexity of $\operatorname{Tr}X\log X$ gives uniqueness. The minimizer is faithful: mixing a singular candidate with $\operatorname{diag}(p,1-p)>0$ creates an eigenvalue of order $\varepsilon$.
Its entropy derivative is $-\infty$, whereas $-\operatorname{Tr}X\log B$ has bounded derivative, excluding a singular minimum. Off-diagonal first variation therefore gives
$$
 (\log\Omega)_{01}=(\log B)_{01}.
$$
Thus $\log\Omega-\log B$ is diagonal and $\operatorname{Tr}(A-\Omega)(\log\Omega-\log B)=0$. Expanding relative entropies proves $\Delta=d_*+\delta_*$, and $\delta_*\ge0$ by dephasing monotonicity.
We use Wilde, *Recoverability in quantum information theory*, arXiv:1505.04661v5, Theorem 4, (3.18)–(3.20), https://arxiv.org/html/1505.04661v5:
$$
 D(X\Vert B)-D(\mathcal NX\Vert\mathcal NB)
 \ge-\log\!\sup_{\theta\in\mathbb R}F_2\bigl(X,\mathcal R_{B,\mathcal N}^{P,\theta}(\mathcal NX)\bigr),\qquad
 F_2(X,Z)=\|\sqrt X\sqrt Z\|_1^2.
$$
This $F_2$ is precisely Wilde's $F$, the squared fidelity. The rotated maps are $\mathcal R^{P,\theta}=\operatorname{Ad}_{B^{i\theta}}\circ\mathcal R^P\circ\operatorname{Ad}_{(\mathcal NB)^{-i\theta}}$, where $\operatorname{Ad}_K(X)=KXK^*$.
For complete dephasing, the input $P$ commutes with $Q$, so these returns are exactly $B^{i\theta}TB^{-i\theta}$ for all real $\theta$.

We show that the ordinary angle zero maximizes their fidelity to $\Omega$. A diagonal unitary permits $b=(x,0,z)$, $x\ge0$. If $x=0$, $\Omega=T=P$, and the assertion follows immediately.
Otherwise put $g=\sqrt{1-|b|^2}$, $z'=2p-1$ and let $t,\omega$ be the Bloch vectors of $T,\Omega$. The identity $\sqrt B=(B+gI/2)/\sqrt{1+g}$ gives
$$
 t=b+(z'-z)v,\qquad v=\frac g{1-z^2}\left(e_z-\frac{zb}{1+g}\right).
$$
The logarithmic constraint gives $h(|\omega|)\omega_x=h(|b|)x=:k>0$, $\omega_y=0$. Parameterize this fixed transverse logarithmic field by
$$
 (\omega_x,\omega_z)=\frac{\tanh R}{R}(k,l),\quad R=\sqrt{k^2+l^2},\qquad
 \frac{d\omega_z}{dl}=\frac{k^2\tanh R}{R^3}+\frac{l^2\operatorname{sech}^2R}{R^2}>0.
$$
Consequently $l_\Omega-l_B$ has the sign of $z'-z$, where $l_B=h(|b|)z$. For $C(y)=zy_x-xy_z$, the preceding formulas give
$$
 C(t)=-\frac{(z'-z)gx}{1-z^2},\qquad C(\omega)=\frac{x}{h(|\omega|)}(l_B-l_\Omega),\qquad C(t)C(\omega)\ge0.
$$
Both vectors lie in the $xz$ plane. Their components perpendicular to $b$ therefore point in the same direction or vanish; rotating $t$ about $b$ maximizes $\omega\cdot t$ at angle zero.
Conjugation by $B^{i\theta}$ gives precisely such rotations, and the exact qubit fidelity is
$$
 F_2(\Omega,T)=\tfrac12\left(1+\omega\cdot t+\sqrt{1-|\omega|^2}\sqrt{1-|t|^2}\right).
$$
The determinant term is rotation invariant. Thus the supremum over every real $\theta$ equals $F_2(\Omega,T)$.
Applying Wilde to $\Omega$ gives $F_2(\Omega,T)\ge e^{-\delta_*}$; the fidelity/trace-distance inequality yields $\|\Omega-T\|_1\le2\sqrt{1-e^{-\delta_*}}$.
On the fixed diagonal, write $X_{01}=c\in\mathbb C\simeq\mathbb R^2$. For $r=\sqrt{z'^2+4|c|^2}$ the entropy function $\varphi(c)=f(r)$ satisfies
$$
 \nabla\varphi(c)=4h(r)c,\qquad \nabla^2\varphi(c)=4h(r)I+\frac{16h'(r)}r cc^{\mathsf T}\succeq4h(|z'|)I.
$$
Here $h$ is increasing by its positive integral representation, and the formula at $r=0$ is continuous. The Bregman divergence of $\varphi$ based at $\Omega_{01}$ equals $D(A\Vert\Omega)$.
The Hessian bound therefore gives $\|A-\Omega\|_1^2=4|A_{01}-\Omega_{01}|^2\le2d_*/h(|z'|)$, also for singular $A$ by continuity.
Triangle inequality proves the stronger comparison. With $\alpha=2/h(|z'|)$, use $1-e^{-\delta_*}\le\delta_*$ and $(\sqrt{\alpha d_*}+2\sqrt{\delta_*})^2\le(\alpha+4)(d_*+\delta_*)$ to obtain the squared bound.
Finally, when $p=0$ or $1$, apply the uniform bound to $(1-\varepsilon)A+\varepsilon I/2$ at fixed faithful $B$ and pass to the limit in $e,\Delta$. No eigenvalue floor uniform across tuples is used. $\square$

**Theorem 1078.3 (Sharp opposite-pure-reference limiting chart).** Fix $0<p<1$, $|c|^2\le p(1-p)$, $\beta\ge0$, and define, for $\varepsilon>0$,
$$
 A=\begin{pmatrix}p&c\\\bar c&1-p\end{pmatrix},\quad
 B_\varepsilon=\frac1S\begin{pmatrix}\varepsilon^2&\beta\varepsilon\\\beta\varepsilon&1+\beta^2\end{pmatrix},\quad S=1+\beta^2+\varepsilon^2,
 \qquad\rho=\tfrac12(A\oplus ZAZ),\quad\sigma=\tfrac12(B_\varepsilon\oplus ZB_\varepsilon Z),\quad Z=\operatorname{diag}(1,-1).
$$
These are actual fair two-phase states, with marginals $\operatorname{diag}A,\operatorname{diag}B_\varepsilon$ and $\det B_\varepsilon=\varepsilon^2/S^2>0$.
Put $z=2p-1$ and $C_p(c)=f(\sqrt{z^2+4|c|^2})-f(|z|)$. The limits of the actual loss and squared residual are
$$
 \Delta_0=C_p(c)+p\log(1+\beta^2),\qquad
 E_0=4\left(|c|^2-\frac{2p\beta\operatorname{Re}c}{1+\beta^2}+\frac{p^2\beta^2}{1+\beta^2}\right).
$$
For $\Delta_0>0$ their sharp bound, including arbitrary allowed complex $c$ and every finite $\beta$, is
$$
 \frac{E_0}{\Delta_0}\le K(p):=4p+\frac2{h(|2p-1|)},\qquad
 \sup_{p,c,\beta}\frac{E_0}{\Delta_0}=K_*:=\max_{-1\le z\le1}\left(2+2z+\frac{2z}{\operatorname{atanh}z}\right).
$$

*Proof.* The small eigenvalue of $B_\varepsilon$ is $\varepsilon^2/S^2(1+O(\varepsilon^2))$, while its small marginal entry is $\varepsilon^2/S$.
Indeed, with $R=\sqrt{1-4\varepsilon^2/S^2}$, $\lambda_\pm=(1\pm R)/2$ and $\Pi_-=(\lambda_+I-B_\varepsilon)/R$, one has
$$
 \log B_\varepsilon=(\log\lambda_+)I+\log(\lambda_-/\lambda_+)\Pi_-,\quad
 (\Pi_-)_{01}=-\frac{\beta\varepsilon}{SR},\quad
 (\Pi_-)_{11}=1-(\Pi_-)_{00}=O(\beta^2\varepsilon^2).
$$
Spectral projectors give $(\log B_\varepsilon)_{01}=O(\beta\varepsilon|\log\varepsilon|)$, $\log Q_{00}-(\log B_\varepsilon)_{00}\to\log(1+\beta^2)$ and $\log Q_{11}-(\log B_\varepsilon)_{11}\to0$.
Substituting these differences in $\Delta=C_p(c)+\operatorname{Tr}A(\log Q-\log B_\varepsilon)$ proves the limit directly from faithful tuples.
The square-root identity gives $T_{00}\to p/(1+\beta^2)$, $T_{01}\to p\beta/(1+\beta^2)$, and $\operatorname{Tr}T=1$, proving $E_0$.
More quantitatively, uniformly on bounded $\beta$, these spectral formulas give $\Delta-\Delta_0=O(\varepsilon^2|\log\varepsilon|+|c|\beta\varepsilon|\log\varepsilon|)$, and the rational return gives $e^2-E_0=O(\varepsilon)$.
For the upper bound set $x=\beta/\sqrt{1+\beta^2}$ and $H=h(|z|)$. Integration of $f'$ gives $C_p(c)\ge2H|c|^2$, and $\log(1+\beta^2)\ge x^2$. Hence
$$
 E_0/4\le(|c|+px)^2\le\left(\frac1{2H}+p\right)(2H|c|^2+px^2)
 \le\left(\frac1{2H}+p\right)\Delta_0.
$$
For sharpness at each fixed $p$, let $\beta\downarrow0$ and $c=-\beta/(2H)$, which is admissible with $A>0$ for small $\beta$. Taylor expansion gives
$$
 \Delta_0=\beta^2\left(p+\frac1{2H}\right)+O(\beta^4),\qquad
 E_0=4\beta^2\left(p+\frac1{2H}\right)^2+O(\beta^4).
$$
The faithful physical path $\varepsilon=\beta^4$ has the same leading terms by the explicit error bounds. Thus $K(p)$ is approached by actual faithful states with their actual finite losses.
For $z>0$, $J(z)=z/\operatorname{atanh}z$ satisfies $J''(z)=2(z-\operatorname{atanh}z)/[(1-z^2)^2\operatorname{atanh}(z)^3]<0$.
Thus $2+2z+2J(z)$ is strictly concave, with derivative $2$ at $0+$ and derivative tending to $-\infty$ at $1-$. Its unique maximum solves
$$
 \operatorname{atanh}(z_*)^2+\operatorname{atanh}(z_*)=\frac{z_*}{1-z_*^2},\qquad
 z_*=0.81851507927815725887\ldots,\quad K_*=5.05769147617487649477\ldots .
$$
For $z\le0$, $J(z)\le1$ gives $K(z)\le4$, so this is the global maximum, with continuous values at $0,\pm1$. This sharpness concerns exactly the specified limiting chart. $\square$

**Corollary 1078.4 (Certified faithful rational score above five).** In Theorem 1078.3 take $p=9/10$, $c=-1/275$, $\beta=1/100$ and $\varepsilon=1/10^8$.
Every joint and marginal entry is rational. Since $p(1-p)>c^2$ and $\det B_\varepsilon>0$, both four-dimensional states are faithful.
Here the following are exact finite formulas, with $R=\sqrt{1-4\varepsilon^2/S^2}$, $r_A=\sqrt{(2p-1)^2+4c^2}$ and $q=[4c\beta\varepsilon+(2p-1)(\varepsilon^2-1-\beta^2)]/S$:
$$
 \Delta=f(r_A)-f(2p-1)+(2p-1)\log\varepsilon+(1-p)\log(1+\beta^2)-\frac{\operatorname{atanh}R}{R}q,
$$
$$
 T_{00}=\frac{p(1+\varepsilon)^2+(1-p)\beta^2\varepsilon^2/(1+\beta^2)}{S+2\varepsilon},\quad
 T_{01}=\frac{\beta[p(1+\varepsilon)+(1-p)\varepsilon(1+\beta^2+\varepsilon)/(1+\beta^2)]}{S+2\varepsilon},\quad
 e^2=e_C^2=4[(p-T_{00})^2+(c-T_{01})^2].
$$
They follow from $\log B_\varepsilon=\log(\varepsilon/S)I+h(R)b\cdot\boldsymbol\sigma$ and $\sqrt B_\varepsilon=(B_\varepsilon+\varepsilon I/S)/\sqrt{1+2\varepsilon/S}$. Directed interval evaluation gives
$$
 0.00012631405618335216<\Delta<0.00012631405618335218,\qquad
 0.00063865215975570257<e^2<0.00063865215975570258,\qquad
 5.05606564346775<e^2/\Delta<5.05606564346776.
$$
For an entirely rational certificate, round every arithmetic endpoint outwards to multiples of $10^{-100}$ and bracket square roots by integer square roots at that scale.
Reduce each positive logarithm argument to $2^k y$, $1\le y\le2$, and use $w=(y-1)/(y+1)$ and
$$
 \log y=2\sum_{j=0}^{119}\frac{w^{2j+1}}{2j+1}+r,\qquad
 0\le r\le\frac{2w^{241}}{241(1-w^2)}\le\frac9{4\cdot241\cdot3^{241}};
$$
apply the same formula to $\log2$. This directed rational calculation yields the displayed enclosures.
It also gives opposite signs for $G(z)=\operatorname{atanh}(z)^2+\operatorname{atanh}(z)-z/(1-z^2)$ at the rational decimals
$0.8185150792781572588757806477845102522943126038348164223171912611400768649447947$ and $0.8185150792781572588757806477845102522943126038348164223171912611400768649447949$, respectively positive and negative.
Together with uniqueness, substitution brackets $K_*$ strictly between $5.05769147617487649477$ and $5.05769147617487649478$. The finite example in particular disproves coefficient four for arbitrary $A,B$ in the controlled model. $\square$

The uniform six theorem is restricted to zero complex phase mean. A coefficient-six bound for arbitrary nonzero means, the optimum over the full controlled family, unrestricted $C(2)=6$, and environment-only compression of an arbitrary original joint input remain unresolved.

## 追加锚（本行以下为增补区）

## 1079. Exact nonzero-mean reference boundary and its uniform sharp first-order chart

All logarithms are natural and trace norms are unhalved. Use $f,h$ of Theorem 1078.1, so $f'(r)=\operatorname{atanh}r$ and $h(r)=\operatorname{atanh}(r)/r$, with $h(0)=1$.
Let $\pi=\sum_jw_j\delta_{z_j}$ be a finite phase law, $w_j>0$, $|z_j|=1$, $\mathbb Ez=m\in[0,1)$. A common phase rotation makes the mean real without changing the scores.
Put $V_z=\operatorname{diag}(1,z)$ and let $\Phi_m$ preserve diagonals and multiply the upper-right entry by $m$. The actual flag-diagonal experiment is
$$
 \rho_C=\bigoplus_jw_jV_{z_j}AV_{z_j}^*,\quad \sigma_C=\bigoplus_jw_jV_{z_j}B_\varepsilon V_{z_j}^*,\quad
 P=\Phi_m(A),\quad Q=\Phi_m(B_\varepsilon),\quad L=Q^{-1/2}PQ^{-1/2},
$$
$$
 Y_C=\sqrt{\sigma_C}(L\otimes I)\sqrt{\sigma_C}=\bigoplus_jw_jV_{z_j}T_{\varepsilon,z_j}V_{z_j}^*,\quad
 T_{\varepsilon,z}=K_{\varepsilon,z}PK_{\varepsilon,z}^*,\quad K_{\varepsilon,z}=\sqrt{B_\varepsilon}V_z^*Q^{-1/2}.
$$
Thus $e_C=\|\rho_C-Y_C\|_1=\mathbb E\|A-T_{\varepsilon,z}\|_1$ and $\Delta=D(\rho_C\Vert\sigma_C)-D(P\Vert Q)=D(A\Vert B_\varepsilon)-D(P\Vert Q)$.

**Theorem 1079.1 (Exact boundary at every fixed phase mean).** Fix $0\le p\le1$, $|c|^2\le p(1-p)$ and $\beta\ge0$. Set
$$
 A=\begin{pmatrix}p&c\\\bar c&1-p\end{pmatrix},\quad s=1-m^2,\quad a=1+\beta^2,\quad d=\sqrt{1+s\beta^2},\quad S=a+\varepsilon^2,\qquad
 B_\varepsilon=S^{-1}\begin{pmatrix}\varepsilon^2&\beta\varepsilon\\\beta\varepsilon&a\end{pmatrix},\quad\varepsilon>0.
$$
With $\widetilde B=SB_\varepsilon$ and $\widetilde Q=SQ$, the exact finite formula and its boundary are
$$
 K_{\varepsilon,z}=\sqrt{\frac{S+2\varepsilon d}{S+2\varepsilon}}(\widetilde B+\varepsilon I)V_z^*(\widetilde Q+\varepsilon dI)^{-1}
 =K_z^0+O(\varepsilon),\qquad
 K_z^0=\begin{pmatrix}d^{-1}&0\\\beta(1-m\bar z)/d&\bar z\end{pmatrix}.
$$
The error is uniform for bounded $\beta$, all $m\in[0,1]$ and all $|z|=1$. The limiting actual conditional return $T_z^0=K_z^0P(K_z^0)^*$ has entries
$$
 (T_z^0)_{00}=p/d^2,\qquad (T_z^0)_{01}=p\beta(1-mz)/d^2+mc z/d,
$$
$$
 (T_z^0)_{11}=1-p+p\beta^2|1-mz|^2/d^2+2\beta m\operatorname{Re}[c(z-m)]/d.
$$
Individual traces can depend on $z$; $\mathbb E\operatorname{Tr}T_z^0=1$. The exact limiting actual loss is
$$
 \Delta_0=f\!\left(\sqrt{(2p-1)^2+4|c|^2}\right)-f\!\left(\sqrt{(2p-1)^2+4m^2|c|^2}\right)+p\log d^2.
$$
More quantitatively, uniformly over these means and phase laws on bounded $\beta$ sets, as $\varepsilon\downarrow0$,
$$
 \Delta-\Delta_0=O\!\left([\varepsilon^2+|c|\beta\varepsilon](1+|\log\varepsilon|)\right),\qquad
 e_C=\mathbb E\|A-T_z^0\|_1+O(\varepsilon).
$$

*Proof.* The determinants are $\det B_\varepsilon=\varepsilon^2/S^2$ and $\det Q=\varepsilon^2d^2/S^2$.
The density identity $\sqrt X=(X+\sqrt{\det X}I)/\sqrt{1+2\sqrt{\det X}}$ proves the finite formula.
In its rational inverse, $\det(\widetilde Q+\varepsilon dI)=\varepsilon d(S+2\varepsilon d)$; every numerator has a factor $\varepsilon$.
Canceling it leaves denominator $d(S+2\varepsilon d)\ge1$, proving the uniform limit. Multiplication by $P$ and the adjoint proves all three entries and the residual estimate.
The small eigenvalues of $B_\varepsilon,Q$ are respectively $\varepsilon^2/a^2(1+O(\varepsilon^2))$ and $\varepsilon^2d^2/a^2(1+O(\varepsilon^2))$.
Their small-eigenvalue projectors have diagonal errors $O(\varepsilon^2)$ from $\operatorname{diag}(1,0)$ and off-diagonal entries $O(\beta\varepsilon)$, uniformly in $m$.
Consequently $\operatorname{Tr}P\log Q-\operatorname{Tr}A\log B_\varepsilon=p\log d^2+O([\varepsilon^2+|c|\beta\varepsilon](1+|\log\varepsilon|))$.
Adding $\operatorname{Tr}A\log A-\operatorname{Tr}P\log P$ gives the claimed actual loss, including singular $A$ by $0\log0=0$. $\square$

**Theorem 1079.2 (Uniform sharp first-order coefficient).** Fix $0<p<1$ and a slope $\lambda\in\mathbb C$. Let $\beta\downarrow0$, set $c=\lambda\beta$ and $\varepsilon=s^2\beta^4$, and allow any sequence $m=m_\beta\in[0,1)$.
Write $H=h(|2p-1|)$. Uniformly over $m$ and all finite phase laws with that mean, including $m\to1$ at arbitrary speed,
$$
 \Delta=s\beta^2[p+2H|\lambda|^2+o(1)],\qquad
 e_C=2\beta|\lambda-p|\,\mathbb E|1-mz|+o(\beta\sqrt s).
$$
For every prescribed mean sequence, the sharp supremum of $\limsup e_C^2/\Delta$ over fixed slopes and such phase laws is
$$
 K(p)=\max_{\lambda\in\mathbb C}\frac{4|\lambda-p|^2}{p+2H|\lambda|^2}=4p+\frac2H.
$$
The same sharp value holds for the original physical residual $e$ in the controlled construction of Theorem 1076.1.

*Proof.* Differentiating $f$ in the transverse square radius gives the exact identity
$$
 \Delta_0=2|\lambda|^2\beta^2\int_{m^2}^1h\!\left(\sqrt{(2p-1)^2+4t|\lambda|^2\beta^2}\right)dt+p\log(1+s\beta^2)
 =s\beta^2[p+2H|\lambda|^2+O(\beta^2)].
$$
The finite-$\varepsilon$ error of Theorem 1079.1 divided by $s\beta^2$ is $O(\beta^4(1+|\log\beta|))$, uniformly: use $\sup_{0<s\le1}s|\log s|<\infty$ and $\varepsilon=s^2\beta^4$.
For $R_z=A-T_z^0$, direct expansion, with the conjugates exactly as displayed above, gives
$$
 (R_z)_{01}=\beta(\lambda-p)(1-mz)+O(s\beta^3),\qquad
 (R_z)_{00}=O(s\beta^2),\qquad \mathbb E|(R_z)_{11}|=O(\beta^2(s+\sqrt s)).
$$
Here $\mathbb E|1-mz|^2=\mathbb E|z-m|^2=s$. Removing the diagonal changes trace norm by at most its absolute sum, while the off-diagonal matrix has norm $2|(R_z)_{01}|$.
Thus the residual remainder is $O(\beta^2\sqrt s)+O(\varepsilon)=o(\beta\sqrt s)$ uniformly. Cauchy--Schwarz gives $\mathbb E|1-mz|\le\sqrt s$.
Weighted Cauchy--Schwarz also gives $|\lambda-p|^2\le(p+1/(2H))(p+2H|\lambda|^2)$, with equality at $\lambda=-1/(2H)$.
Choose precisely the fair phases $z_\pm=m\pm\mathrm i\sqrt s$, $w_\pm=1/2$. They have mean $m$ and $|1-mz_\pm|=\sqrt s$ exactly, proving attainment of the limiting coefficient for every mean sequence.
Take $U=\operatorname{diag}(z_+,z_-)$, $\tau=I_2/2$ and $W=\operatorname{diag}(I,U)$: the same actual states $\rho=W(A\otimes\tau)W^*$, $\sigma=W(B_\varepsilon\otimes\tau)W^*$ and return are the flag blocks above, so $e=e_C$.
They are faithful for every sufficiently small $\beta>0$, since $A>0$, $\det B_\varepsilon>0$ and $\tau>0$; $B_\varepsilon\to|1\rangle\langle1|$ gives genuine reference support collapse.
For arbitrary coherent $\tau$ with the same phase weights, the decoder in Theorem 1076.1 gives $e\le e_C$ and the same actual $\Delta$, proving the physical upper bound too. $\square$

Optimizing $p$ gives exactly the unique optimizer of Theorem 1078.3: $p_*=(1+z_*)/2$, $z_*=0.81851507927815725887\ldots$, and $K_*=5.05769147617487649477\ldots$.
This is sharpness only in the specified first-order boundary chart. The full arbitrary-$A,B$ optimum at nonzero mean, a uniform coefficient-six theorem there, unrestricted $C(2)=6$, and environment-only compression of arbitrary original inputs remain unresolved.


**Corollary 1079.3 (Exact diagonal-source limit, including the opposite pure source).** In Theorem 1079.1 take $c=0$, $0<p\le1$, $\beta>0$ and $0\le m<1$. The largest boundary residual over all phase laws of mean $m$ is $2p\beta\sqrt{s}/d$. The limiting loss is $p\log d^2$, so the largest limiting ratio is $4p(1-d^{-2})/\log d^2\le4p$. It approaches $4p$ as $\beta\downarrow0$. At $p=1$ and fixed $\beta>0$, the actual loss converges to the strictly positive $\log d^2$.

*Proof.* Put $v=|1-mz|^2$ and use the entries in Theorem 1079.1 for $R=A-T_z^0$. They give $R_{00}=ps\beta^2/d^2$, $R_{11}=-p\beta^2v/d^2$ and $R_{01}=-p\beta(1-mz)/d^2$. The determinant is nonpositive, so
$$
 \|R\|_1=\frac p{d^2}\sqrt{\beta^4(s+v)^2+4\beta^2v}.
$$
This is concave as a function of $v\ge0$. Indeed the second derivative of the square root of $av^2+bv+c$ has the sign of $4ac-b^2<0$, here with $a=\beta^4$, $b=2\beta^4s+4\beta^2$ and $c=\beta^4s^2$. Jensen's inequality and $\mathbb Ev=s$ give the maximum, attained at the fair phases $m\pm\mathrm i\sqrt{s}$ which make $v=s$ identically. The ratio follows from $1-d^{-2}\le\log d^2$. $\square$

## 追加锚（本行以下为增补区）

## 1080. A reference-uniform fixed-mean bound, an exact finite phase optimum and improved rotated fidelity

All logarithms are natural and trace norms are unhalved. Continue the controlled-qubit setting of §§1076–1079: $A\ge0$, $B>0$ are qubit densities, $U=\sum_jz_j\Pi_j$, $\tau$ is any environment density, $w_j=\operatorname{Tr}(\tau\Pi_j)>0$, and $\mu=\mathbb Ez$. A common rotation of the phases conjugates the physical states on the retained qubit, so assume $\mu=m\in[0,1)$. Write $V_z=\operatorname{diag}(1,z)$ and
$$
 J(X)=\bigoplus_jw_jV_{z_j}XV_{z_j}^*,\qquad P=\Phi_m(A),\quad Q=\Phi_m(B),\qquad
 T_z=\sqrt B\,V_z^*Q^{-1/2}PQ^{-1/2}V_z\sqrt B.
$$
Here $\Phi_m$ preserves diagonals and multiplies off-diagonal entries by $m$. For $W=\operatorname{diag}(I,U)$, the actual states are $\rho=W(A\otimes\tau)W^*$ and $\sigma=W(B\otimes\tau)W^*$. Theorem 1076.1 gives
$$
 \Delta=D(\rho\Vert\sigma)-D(P\Vert Q)=D(A\Vert B)-D(P\Vert Q),\qquad
 e=\|\rho-\sqrt\sigma(Q^{-1/2}PQ^{-1/2}\otimes I)\sqrt\sigma\|_1
 \le e_C:=\mathbb E\|A-T_z\|_1.
$$
For diagonal $\tau$ the states are $J(A),J(B)$ and $e=e_C$. Individual $T_z$ need not have trace one.

**Theorem 1080.1 (Finite bound at every fixed mean, without a reference spectral floor).** Every such model satisfies
$$
 e^2\le e_C^2\le6\frac{1+m}{1-m}\,\Delta.
$$
If $0<p=A_{00}<1$, the factor six can be replaced by $c_p=4+2/h(|2p-1|)$, where $h(r)=\operatorname{atanh}(r)/r$ and $h(0)=1$.

*Proof.* Let $\mathcal N$ erase the flag, $\mathcal N(X)=\sum_jX_{jj}$, and let $\mathcal D$ be complete qubit dephasing. Both are CPTP; $J$ is a CPTP preparation with $\mathcal NJ=\Phi_m$ and $\mathcal D\Phi_m=\mathcal D$. Since $B>0$, also $Q>0$ and $D_B:=\mathcal D(B)>0$. Put $D_A=\mathcal D(A)$ and
$$
 L_0=D_B^{-1/2}D_AD_B^{-1/2},\quad T=\sqrt B L_0\sqrt B,\quad S=\sqrt Q L_0\sqrt Q,
$$
$$
 \delta=D(P\Vert Q)-D(D_A\Vert D_B)\ge0,\qquad
 \Delta_0=D(A\Vert B)-D(D_A\Vert D_B)=\Delta+\delta.
$$
The inequality is data processing under $\mathcal D$, since $\mathcal D(P)=D_A$ and $\mathcal D(Q)=D_B$. The matrices $T,S$ are densities, being the ordinary Petz returns for complete dephasing at $B,Q$.

The actual Petz map of flag erasure at $\sigma_C=J(B)$ is
$$
 \mathcal R(Z)=\bigoplus_jw_j V_{z_j}\sqrt B V_{z_j}^*Q^{-1/2}ZQ^{-1/2}V_{z_j}\sqrt B V_{z_j}^*.
$$
Its Kraus operators into the flag blocks are $K_j=\sqrt{w_j}V_{z_j}\sqrt B V_{z_j}^*Q^{-1/2}$, and $\sum_jK_j^*K_j=Q^{-1/2}QQ^{-1/2}=I$, so it is CPTP. For a channel $\mathcal E$ write
$$
 \mathcal R_{H,\mathcal E}(Z)=\sqrt H\,\mathcal E^*((\mathcal EH)^{-1/2}Z(\mathcal EH)^{-1/2})\sqrt H.
$$
Cancellation of $Q^{-1/2}\sqrt Q$ gives the exact Petz composition
$$
 \mathcal R\circ\mathcal R_{Q,\mathcal D}=\mathcal R_{J(B),\mathcal D\circ\mathcal N},\qquad
 \mathcal R_{B,\Phi_m}\circ\mathcal R_{Q,\mathcal D}=\mathcal R_{B,\mathcal D}.
$$
In particular $\mathcal R(P)$ is the requested flagged return, while $\mathcal R(S)=J(T)$: after cancellation, $L_0$ commutes with every $V_z$. Since $\|J(H)\|_1=\|H\|_1$ for Hermitian $H$, triangle inequality and contraction of $\mathcal R$ give
$$
 e_C\le\|A-T\|_1+\|P-S\|_1
 \le\sqrt{c_p}\bigl(\sqrt{\Delta+\delta}+\sqrt\delta\bigr).                 \tag{1080.1}
$$
The last step is the dephasing comparison of Theorem 1078.2, applied separately to $(A,B)$ and $(P,Q)$, which have the same source diagonal. Use $c_p=6$ at $p=0,1$. Thus composition retains, and bounds, the extra $\|P-S\|_1$ term.

It remains to compare the two actual losses. Write the Bloch vectors as $x=(u_x,z_x)$, with $a,b$ for $A,B$. For $0\le t<1$ and $0\le v\le1$ set
$$
 k_x=1-t^2(z_x^2+v|u_x|^2),\qquad g_{t,v}(x)=\frac{|u_x|^2}{k_x},\qquad
 H_t(v)=g_{t,v}(a)-g_{t,v}(b)-Dg_{t,v}(b)[a-b].
$$
The two-square identity of Theorem 1078.1 proves that $g_{t,v}$ is nonnegative and convex. Moreover
$$
 \partial_v g_{t,v}=t^2g_{t,v}^2,\qquad
 H_t'(v)=t^2\bigl(g_{t,v}(a)^2-g_{t,v}(b)^2-D(g_{t,v}^2)(b)[a-b]\bigr)\ge0,
$$
because the square of a nonnegative convex function is convex. First suppose $A>0$, so these differentiations and the following integrations extend to the compact parameter rectangle. Then $G(v)=\frac12\int_0^1H_t(v)\,dt$ is nonnegative and nondecreasing. Applying Theorem 1078.1 at mean $m$ and at mean zero gives exactly
$$
 \Delta=\int_{m^2}^1G(v)\,dv,\qquad
 \Delta_0=\int_0^1G(v)\,dv,\qquad \delta=\int_0^{m^2}G(v)\,dv.
$$
Comparison of the averages of $G$ on the adjacent intervals yields
$$
 (1-m^2)\delta\le m^2\Delta,\qquad \Delta_0\le\frac{\Delta}{1-m^2}.       \tag{1080.2}
$$
For singular $A$, pass to the limit from $(1-\varepsilon)A+\varepsilon I/2$ at fixed $B>0$; all four relative entropies are continuous there. Substitution in (1080.1) proves
$$
 e_C^2\le c_p\frac{(1+m)^2}{1-m^2}\Delta=c_p\frac{1+m}{1-m}\Delta.
$$
The coefficient is independent of the eigenvalues of $B,Q$; those references retain their actual values throughout. At $m=1$ the phase law is a singleton and $e=\Delta=0$ by §1077. The displayed coefficient diverges as $m\uparrow1$, so it supplies no uniform coefficient six over nonzero means. $\square$

**Proposition 1080.2 (A certified finite score and its exact phase-law optimum).** Take exactly
$$
 p=\frac9{10},\quad c=-\frac1{275},\quad\beta=\frac1{100},\quad\varepsilon=10^{-8},\quad m=\frac35,\qquad
 A=\begin{pmatrix}p&c\\c&1-p\end{pmatrix},\quad
 B=\frac1{1+\beta^2+\varepsilon^2}\begin{pmatrix}\varepsilon^2&\beta\varepsilon\\\beta\varepsilon&1+\beta^2\end{pmatrix}.
$$
The fair two-phase law $z_\pm=(3\pm4\mathrm i)/5$ gives faithful rational four-dimensional states $\rho=J(A),\sigma=J(B)$, and their actual ordinary-Petz score obeys the strict rational enclosures
$$
 0.00008084220947571032<\Delta<0.00008084220947571033,
$$
$$
 0.00040875087730069871<e^2<0.00040875087730069872,
$$
$$
 5.05615667794818417002<e^2/\Delta<5.05615667794818417003.             \tag{1080.3}
$$
This two-phase law maximizes $\mathbb E\|A-T_z\|_1$ over every probability law on the circle with mean $3/5$, for these fixed $A,B$.

*Proof.* Faithfulness follows from $\det A=p(1-p)-c^2>0$ and $\det B=\varepsilon^2/(1+\beta^2+\varepsilon^2)^2>0$. All entries of $J(A),J(B)$ have rational real and imaginary parts. The certified evaluations below use $\Delta=D(A\Vert B)-D(P\Vert Q)$ and the finite matrices $T_z$ themselves.

For an exact affine certificate in the dual of §1077, write $R_z=A-T_z=(s(z)I+r(z)\cdot\boldsymbol\sigma)/2$, with the usual Pauli matrices. Reality of $A,B,P,Q$ gives, for $x=\operatorname{Re}z$, $y=\operatorname{Im}z$,
$$
 s(z)=s_0+s_1x,\qquad r(z)=(r_{x0}+r_{x1}x,r_y y,r_{z0}+r_{z1}x),
$$
$$
 q(x)=|r(z)|^2=q_0+q_1x+q_2x^2,\quad
 q_0=r_{x0}^2+r_{z0}^2+r_y^2,\quad q_1=2(r_{x0}r_{x1}+r_{z0}r_{z1}),\quad q_2=r_{x1}^2+r_{z1}^2-r_y^2.
$$
These coefficients are exact algebraic numbers: take half-sums and half-differences of $s(1),s(-1)$ and of $r_\alpha(1),r_\alpha(-1)$ for $\alpha=x,z$, and take $r_y=r_y(\mathrm i)$. Define
$$
 v=\sqrt{q(m)},\qquad g_1=\frac{q_1+2mq_2}{2v},\quad g_0=v-mg_1,\qquad g(x)=g_0+g_1x.
$$
Directed rational evaluation certifies
$$
 0.03159002619201073913<g_0<0.03159002619201073914,
$$
$$
 -0.01895406312728474403<g_1<-0.01895406312728474402,
$$
$$
 0.00035923351796608595<g_1^2-q_2<0.00035923351796608596,
$$
and $g(\xi)>0$, $g(\xi)\pm s(\xi)>1/80$ for both $\xi=\pm1$ and both signs. Affineness extends these inequalities to $[-1,1]$. The exact polynomial identity
$$
 g(x)^2-q(x)=(g_1^2-q_2)(x-m)^2
$$
therefore proves $g(x)\ge\max\{|s(x)|,\sqrt{q(x)}\}=\|A-T_z\|_1$ on the whole circle. At $z_\pm$ equality holds with value $v$. Every law of mean $m$ consequently has residual at most $g(m)=v$, and the fair law attains it. Indeed these are the only contact phases, so the mean constraint also forces the fair weights. Theorem 1076.1 gives the same upper bound for every coherent controlled model with these $A,B,m$. $\square$

**Corollary 1080.3 (A faithful three-phase witness with exactly the same mean).** Keep the matrices of Proposition 1080.2, put $\eta=10^{-8}$, $x=(m-\eta)/(1-\eta)$, $y=\sqrt{1-x^2}$, and use phases $x+\mathrm i y,x-\mathrm i y,1$ with weights $(1-\eta)/2,(1-\eta)/2,\eta$. Their mean is exactly $m$. With diagonal environment density these are faithful six-dimensional states, their actual loss is exactly the $\Delta$ of (1080.3), and
$$
 0.00040875087627888310<e_3^2<0.00040875087627888311,
$$
$$
 5.05615666530855425580<e_3^2/\Delta<5.05615666530855425581.           \tag{1080.4}
$$
*Proof.* All weights are positive and the three phases are distinct. Their weighted mean is $(1-\eta)x+\eta=m$, so $P,Q$, and hence $\Delta$, are unchanged. Positivity of each weighted unitary conjugate of $A,B$ gives faithfulness; evaluating their actual three conditional returns gives the stated enclosures. This constructs a new model in a different environment dimension; it makes no compression claim for an arbitrary prescribed joint input. $\square$

**Proposition 1080.4 (Strict improvement at a nonzero rotated-Petz angle).** Use the same fair phases $z_\pm=(3\pm4\mathrm i)/5$, but now set
$$
 A=\begin{pmatrix}2/5&1/20-3\mathrm i/40\\1/20+3\mathrm i/40&3/5\end{pmatrix},\qquad
 B=\begin{pmatrix}11/20&3\mathrm i/20\\-3\mathrm i/20&9/20\end{pmatrix}.
$$
These give faithful rational physical states $\rho=J(A),\sigma=J(B)$. Let $F_2(t)$ be the squared fidelity between $\rho$ and its actual rotated-Petz return at parameter $t$. Then
$$
 0.96406734109135231795<F_2(0)<0.96406734109135231796,
$$
$$
 0.96687777490194878939<F_2(-3/4)<0.96687777490194878940,
$$
$$
 0.00281043381059647143<F_2(-3/4)-F_2(0)<0.00281043381059647144.      \tag{1080.5}
$$
*Proof.* Here $\det A=371/1600$ and $\det B=9/40$. The rotated recovery map is $\operatorname{Ad}_{\sigma^{\mathrm it}}\circ\mathcal R\circ\operatorname{Ad}_{Q^{-\mathrm it}}$, where $\operatorname{Ad}_K(Z)=KZK^*$; it is CPTP because both added conjugations are unitary. After undoing $V_z$ in each flag its conditional return is exactly
$$
 T_z(t)=B^{1/2+\mathrm it}V_z^*Q^{-1/2-\mathrm it}P Q^{-1/2+\mathrm it}V_z B^{1/2-\mathrm it}.
$$
The flag-weight phases in $\sigma^{\mathrm it}$ cancel. Also $\det T_z(t)=\det B\det P/\det Q$, independently of $z,t$. The qubit identity $\|\sqrt A\sqrt T\|_1^2=\operatorname{Tr}(AT)+2\sqrt{\det A\det T}$, valid for positive $T$ of arbitrary trace, and the direct-sum fidelity identity give
$$
 F_2(t)=\left[\mathbb E\sqrt{\operatorname{Tr}(AT_z(t))+2\sqrt{\det A\det B\det P/\det Q}}\right]^2.
$$
Thus no conditional normalization is made. Certified evaluation yields (1080.5), proving that the ordinary angle does not maximize fidelity for these inputs. This concerns arbitrary inputs at nonzero mean; the angle-zero lemma in Theorem 1078.2 concerns its special constrained minimizer $\Omega$, with commuting dephased outputs. For $0<m<1$, $\Phi_m$ is invertible, so fixing the full output $P$ fixes $A$ and supplies no corresponding free minimization. $\square$

For completeness, all interval endpoints above are exact rational decimals. They are obtained by rounding every real arithmetic endpoint outwards to multiples of $10^{-110}$ and enclosing square roots by integer square roots at that scale. The finite matrix formulas used are, for a faithful qubit density $X$,
$$
 d_X=\sqrt{\det X},\quad r_X=\sqrt{1-4\det X},\quad\lambda_\pm=(1\pm r_X)/2,\qquad
 \sqrt X=\frac{X+d_XI}{\sqrt{1+2d_X}},\quad
 X^{-1/2}=\frac{(1+d_X)I-X}{d_X\sqrt{1+2d_X}},
$$
$$
 \log X=(\log\lambda_+)I+\log(\lambda_-/\lambda_+)\frac{\lambda_+I-X}{r_X}.
$$
Every $r_X$ used here is nonzero. Reduce a positive logarithm argument to $2^k y$, $1\le y\le2$, evaluate $\log2$ by the same rule, and use $w=(y-1)/(y+1)$ and
$$
 \log y=2\sum_{j=0}^{149}\frac{w^{2j+1}}{2j+1}+R,\qquad
 0\le R\le\frac{2(167/500)^{301}}{301[1-(167/500)^2]},\qquad 0\le w\le167/500.
$$
For rotations one may discard a scalar phase and evaluate
$$
 X^{\mathrm it}\sim\cos\theta_X I+\mathrm i\sin\theta_X\frac{2X-I}{r_X},\qquad
 \theta_X=\frac t2\log(\lambda_+/\lambda_-).
$$
For $t=-3/4$ in Proposition 1080.4, interval evaluation gives $|\theta_B|<1/4$ and $|\theta_Q|<1/6$. Sine and cosine Taylor polynomials through degree 79 each have remainder bounded in absolute value by $1/80!$ for $|\theta|\le1$. These rational rules certify (1080.3)–(1080.5), $q(m)>0$, and all affine-certificate margins, without a numerical optimization assumption.

Theorem 1080.1 is a finite bound uniform over references at each fixed $m<1$. The finite phase optimum holds at the specified $A,B,m$, and the rotated witness only shows strict improvement over angle zero. The full controlled coefficient-six problem at nonzero mean, unrestricted $C(2)=6$, and environment-only compression of arbitrary original inputs remain unresolved.

## 追加锚（本行以下为增补区）

## 1081. Near-unitary tangent geometry, a sharp equatorial slice and the conditional second-moment obstruction

Continue §§1076–1080 of ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XVIII.md at Theory source pin 74def0e1d0cbdaa89f515a484df796aa7381cf80. All logarithms are natural and all trace norms are unhalved. Use the standard Pauli matrices, in particular $Y=\left(\begin{smallmatrix}0&-\mathrm i\\\mathrm i&0\end{smallmatrix}\right)$ and $Z=\operatorname{diag}(1,-1)$.

Fix qubit densities $A\ge0$, $B>0$. For a finite phase law $\pi=\sum_jw_j\delta_{z_j}$ with $w_j>0$, $|z_j|=1$ and $\mathbb Ez=m\in[0,1)$, put
$$
 s=1-m^2,\qquad V_z=\operatorname{diag}(1,z),\qquad
 P=\Phi_m(A),\quad Q=\Phi_m(B)>0,\quad N_m=Q^{-1/2}PQ^{-1/2},\qquad
 T_z=\sqrt B\,V_z^*N_mV_z\sqrt B.
$$
Here $\Phi_m$ preserves diagonal entries and multiplies off-diagonal entries by $m$. For any physical realization $U=\sum_jz_j\Pi_j$, $w_j=\operatorname{Tr}(\tau\Pi_j)$, $W=\operatorname{diag}(I,U)$, the actual states and ordinary-Petz return are
$$
 \rho=W(A\otimes\tau)W^*,\qquad \sigma=W(B\otimes\tau)W^*,\qquad
 Y_{\rm P}=\sqrt\sigma(N_m\otimes I)\sqrt\sigma.
$$
Spectral measurement of the environment gives the actual flag blocks
$$
 \rho_{C,j}=w_jV_{z_j}AV_{z_j}^*,\qquad
 \sigma_{C,j}=w_jV_{z_j}BV_{z_j}^*,\qquad
 Y_{C,j}=w_jV_{z_j}T_{z_j}V_{z_j}^*.
$$
By Theorem 1076.1,
$$
 e:=\|\rho-Y_{\rm P}\|_1\le e_C:=\mathbb E\|A-T_z\|_1,\qquad
 \Delta=D(\rho\Vert\sigma)-D(P\Vert Q)
       =D(A\Vert B)-D(P\Vert Q).
                                                        \tag{1081.1}
$$
These identities hold for coherent or singular $\tau$. The return is normalized globally: $\operatorname{Tr}Y_{\rm P}=\operatorname{Tr}Y_C=\mathbb E\operatorname{Tr}T_z=1$. Individual $T_z$ need not be normalized. If $U=\operatorname{diag}(z_j)$ and $\tau=\operatorname{diag}(w_j)$, these flag blocks are already the original physical states and return, so $e=e_C$. Write $E(A,B,m)=\max_\pi e_C$, as in Theorem 1077.1; it is also the maximum original physical residual over this controlled family at fixed $A,B,m$.

**Theorem 1081.1 (Fixed-pair first-order reduction, including singular sources).** Keep $A,B$ fixed as $m\uparrow1$. Set
$$
 D_0=\operatorname{diag}(0,1),\qquad L=\sqrt B D_0B^{-1/2},\qquad
 H=\mathrm i(AL^*-LA).
$$
Uniformly over all phase laws of the stated mean,
$$
 e_C=\mathbb E|\operatorname{Im}z|\,\|H\|_1+O_{A,B}(1-m),\qquad
 E(A,B,m)=\sqrt s\,\|H\|_1+O_{A,B}(s),\qquad
 E(A,B,m)^2=s\|H\|_1^2+o_{A,B}(s).                    \tag{1081.2}
$$
The leading optimum is attained by the fair phases $z_\pm=m\pm\mathrm i\sqrt s$ and diagonal environment density $I_2/2$.

Write $A=(I+a\cdot\boldsymbol\sigma)/2$, $B=(I+b\cdot\boldsymbol\sigma)/2$, and $x=(u_x,z_x)\in\mathbb R^2\times\mathbb R$. Define
$$
 h(r)=\frac{\operatorname{atanh}r}{r},\quad h(0)=1,\qquad
 g(x)=\frac12\int_0^1\frac{|u_x|^2}{1-t^2|x|^2}\,dt.
$$
On the open Bloch ball, $g(x)=|u_x|^2h(|x|)/2$. On its boundary this integral assigns $g(x)=+\infty$ to a pure coherent state ($|u_x|>0$), and $g(\pm e_z)=0$ to a pure diagonal state. The pole values use the defining integral. Let
$$
 \mathcal B_g(a,b)=g(a)-g(b)-\nabla g(b)\cdot(a-b).
$$
Then, in the extended sense,
$$
 \lim_{m\uparrow1}\frac{\Delta}{s}=\mathcal B_g(a,b).      \tag{1081.3}
$$
For faithful $A$, or pure diagonal $A$, this number is finite. Except when $A=B$ or both $A,B$ are diagonal, it is strictly positive, and in these finite cases
$$
 \lim_{m\uparrow1}\frac{E(A,B,m)^2}{\Delta}
       =\frac{\|H\|_1^2}{\mathcal B_g(a,b)}.              \tag{1081.4}
$$
For pure coherent $A$, $\Delta/s\to+\infty$ and $E(A,B,m)^2/\Delta\to0$. In the excluded zero-loss cases every actual residual vanishes identically.

*Proof.* At fixed faithful $B$, $Q^{-1/2}=B^{-1/2}+O_B(1-m)$ and $P=A+O_A(1-m)$. Consequently, uniformly on $|z|=1$,
$$
 K_z:=\sqrt B V_z^*Q^{-1/2}
     =I+(\bar z-1)L+O_B(1-m),\qquad T_z=K_zPK_z^*.
$$
Writing $z=x+\mathrm i y$, expansion gives
$$
 T_z-A=yH+(x-1)(LA+AL^*)+|1-z|^2LAL^*+O_{A,B}(1-m).
$$
Since $\mathbb E(1-x)=1-m$ and $\mathbb E|1-z|^2=2(1-m)$, the last three terms have expected trace norm $O_{A,B}(1-m)$. The reverse triangle inequality proves the first assertion. Moreover
$$
 \mathbb E|y|\le\sqrt{\mathbb Ey^2}\le\sqrt{1-(\mathbb Ex)^2}=\sqrt s,
$$
with equality for the fair phases above. This proves (1081.2), including uniformity over the number and positions of phases.

For the loss use the actual Bregman representation of Theorem 1078.1 and the monotonicity established in Theorem 1080.1. Explicitly, with $d=a-b$,
$$
 k_x(t,v)=1-t^2(z_x^2+v|u_x|^2),\qquad
 d_v=(\sqrt v\,d_u,d_z),
$$
$$
 H_t(v)=\frac{|u_a-(k_a/k_b)u_b|^2}{k_a}
              +\frac{t^2|u_b|^2|d_v|^2}{k_b^2},\qquad
 G(v)=\frac12\int_0^1H_t(v)\,dt,\qquad
 \Delta=\int_{m^2}^1G(v)\,dv.                           \tag{1081.5}
$$
For $t<1$, $H_t(v)$ is nonnegative and nondecreasing in $v$: it is the Bregman remainder of $g_{t,v}(x)=|u_x|^2/k_x(t,v)$, and $\partial_vg_{t,v}=t^2g_{t,v}^2$ is convex, since $g_{t,v}$ is nonnegative and convex. Monotone convergence applied to $H_t(v)$ therefore identifies $G(1-)$ with $\mathcal B_g(a,b)$, allowing infinity. The reference terms and their derivatives are integrable because $k_b\ge1-|b|^2>0$. Averaging $G$ over $[m^2,1]$ proves (1081.3).

For pure coherent $a$, $k_a(t,1)=1-t^2$ and the numerator in the first square tends to $|u_a|^2>0$ at $t=1$, so its integral diverges. For pure diagonal $a$, that square instead equals $k_a|u_b|^2/k_b^2$ for $t<1$, and both terms are integrable. The same two squares at $v=1$ show strict positivity unless $a=b$ or $u_a=u_b=0$. Combining with (1081.2) proves the ratio assertions. If $A=B$, $N_m=I$ and $T_z=A$; if both states are diagonal, direct substitution also gives $T_z=A$. The physical residuals vanish by (1081.1). $\square$

**Proposition 1081.2 (Exact Bloch norm with its trace retained).** Put
$$
 \gamma=\sqrt{1-|b|^2}>0,\qquad
 R=\frac{e_z}{\gamma}-\frac{b_zb}{\gamma(1+\gamma)},\qquad
 S=\frac{b\times e_z}{\gamma},\qquad d=a-b.
$$
Then
$$
 \sqrt B ZB^{-1/2}=R\cdot\boldsymbol\sigma+\mathrm iS\cdot\boldsymbol\sigma,
 \qquad R\times b+S=0,
$$
$$
 H=\frac{-(a\cdot S)I-[R\times(a-b)]\cdot\boldsymbol\sigma}{2},\qquad
 \operatorname{Tr}H=-a\cdot S,\qquad
 \boxed{\ \|H\|_1=|R\times(a-b)|\ }.                   \tag{1081.6}
$$
Equivalently, for $M=B^{-1/2}AB^{-1/2}$,
$$
 \|H\|_1^2=(\operatorname{Tr}H)^2+4\det(B)|M_{01}|^2. \tag{1081.7}
$$
In particular the first term in (1081.7) cannot in general be discarded.

*Proof.* The qubit square root is proportional to $I+b\cdot\boldsymbol\sigma/(1+\gamma)$. Pauli multiplication gives the displayed similarity and then (1081.6)'s matrix formula, using $D_0=(I-Z)/2$. Also
$$
 H=\sqrt B\,\mathrm i[M,D_0]\sqrt B,\qquad
 \det H=-\det(B)|M_{01}|^2\le0.
$$
For Hermitian $H=(h_0I+h\cdot\boldsymbol\sigma)/2$, its norm is $\max\{|h_0|,|h|\}$. The determinant inequality gives $|h|\ge|h_0|$, proving both norm formulas. The sandwich need not be traceless: for $B=(I+rX)/2$, $A=(I+yY)/2$, $0<r<1$, $|y|\le1$, its trace is $ry/\sqrt{1-r^2}$. This also fixes the cross-product sign in (1081.6). $\square$

**Theorem 1081.3 (Sharp diagonal-source tangent constant four).** If $A$ is diagonal and $B$ is not, let $r=|b|$, $\gamma=\sqrt{1-r^2}$ and $q=b_za_z$. Then
$$
 \|H\|_1^2=\frac{|u_b|^2}{\gamma^2}
                  \left(1-\frac q{1+\gamma}\right)^2,\qquad
 \mathcal B_g(a,b)=\frac{|u_b|^2}{2r^2}
        \left[h(r)q+\frac{r^2-q}{\gamma^2}\right],
$$
$$
 \lim_{m\uparrow1}\frac{E(A,B,m)^2}{\Delta}
 =\frac{2r^2[1-q/(1+\gamma)]^2}
             {r^2-q+\gamma^2h(r)q}\le4.                \tag{1081.8}
$$
The supremum over these fixed-pair tangent limits is exactly four, including pure diagonal sources. If $B$ is diagonal too, the experiment is exactly recoverable instead.

*Proof.* Since $u_a=0$, differentiation of $g$ and (1081.6) give the two formulas; one may use $h'(r)=[\gamma^{-2}-h(r)]/r$. Here $|q|\le r<1$ and
$$
 1\le h(r)\le\gamma^{-1}.
$$
The upper bound follows by setting $r=\tanh t$: $\operatorname{atanh}r\le r/\gamma$ is $t\le\sinh t$.
If $q\le0$, the denominator in (1081.8) is at least
$$
 r^2+|q|(1-\gamma)=r^2\left(1+\frac{|q|}{1+\gamma}\right),
$$
so the quotient is at most $2[1+|q|/(1+\gamma)]\le4$. If $q\ge0$, its denominator is at least $r^2(1-q)$. On $0\le q\le r$,
$$
 \left(1-\frac q{1+\gamma}\right)^2\le2(1-q):
$$
the difference of the two sides is convex, is $-1$ at $q=0$, and at $q=r$ equals $-2\gamma(1-r)/(1+\gamma)\le0$. Thus the quotient is again at most four.

For sharpness take $a=e_z$ and
$$
 b_r=(r\sin(1-r),0,-r\cos(1-r)),\qquad 0<r<1.
$$
Every $B_r$ is faithful and non-diagonal. First take $m\uparrow1$ at each fixed $r$, using the fair phases and diagonal flags. Then take $r\uparrow1$. In (1081.8), $q\to-1$, $\gamma\to0$ and $\gamma^2h(r)\to0$, giving four. This is a sharp tangent statement in this order of limits, not a finite-$m$ theorem for all diagonal-source/reference pairs. $\square$

**Theorem 1081.4 (Exact finite equatorial-reference optimum and sharp constant two).** Let
$$
 A=I/2,\qquad B=(I+rX)/2,\qquad 0<r<1,\quad 0\le m<1,\qquad
 \gamma^2=1-r^2,\quad \eta^2=1-m^2r^2=\gamma^2+r^2s.
$$
For $z=x+\mathrm i y$ the actual conditional return, its residual trace and its full trace norm are
$$
 T_z=\frac{(1-mr^2x)I+r(1-mx)X+mr\gamma yY}{2\eta^2},\qquad
 \operatorname{Tr}(A-T_z)=\frac{mr^2(x-m)}{\eta^2},
$$
$$
 f(x):=\|A-T_z\|_1
      =\frac r{\eta^2}\sqrt{(1-mx)^2+m^2\gamma^2(1-x^2)}.           \tag{1081.9}
$$
Over all phase laws of mean $m$, and hence over all corresponding controlled physical models,
$$
 E(A,B,m)=f(m)=\frac{r\sqrt s}{\eta},\qquad
 \Delta=\frac12\log\frac{\eta^2}{\gamma^2},\qquad
 \frac{E(A,B,m)^2}{\Delta}
       =\frac{2(1-\gamma^2/\eta^2)}{\log(\eta^2/\gamma^2)}\le2.    \tag{1081.10}
$$
The fair phases $m\pm\mathrm i\sqrt s$ with diagonal environment density attain this optimum as faithful four-dimensional physical states. For $0<m<1$ this phase law is the unique optimizer (up to splitting identical phases). The constant two is sharp as $m\uparrow1$ at any fixed $r>0$; the reference remains faithful and non-diagonal throughout.

*Proof.* Here $P=I/2$, $Q=(I+mrX)/2$, so $N_m=(I-mrX)/\eta^2$. The sign follows from $V_z^*XV_z=xX-yY$. The congruences
$$
 \sqrt B X\sqrt B=(X+rI)/2,\qquad
 \sqrt B Y\sqrt B=\gamma Y/2
$$
give the return and trace formulas. In the convention $A-T_z=(t_zI+v_z\cdot\boldsymbol\sigma)/2$, its squared vector length exceeds its squared trace by
$$
 |v_z|^2-t_z^2
 =\frac{r^2}{\eta^4}\left[(1-mx)^2+m^2\gamma^2(1-x^2)
                              -m^2r^2(x-m)^2\right]\ge0.
$$
Indeed $(1-mx)^2-m^2(x-m)^2=s(1+m^2-2mx)\ge0$, and $r^2\le1$. Thus the vector length, with the trace checked rather than suppressed, is the full norm in (1081.9).

The quadratic under the square root has coefficients
$$
 a=m^2r^2,\quad b=-2m,\quad c=1+m^2\gamma^2,\qquad
 4ac-b^2=-4m^2\gamma^2\eta^2\le0.
$$
It is positive on $[-1,1]$, and its square root is concave, strictly so if $m>0$. Jensen gives $e_C\le f(\mathbb Ex)=f(m)$. Equality for $m>0$ forces $x=m$ almost surely, and $\mathbb Ey=0$ forces equal weights on the two stated phases. At $m=0$, $f$ is constant, so every zero-mean law is optimal. Diagonal flags give $e=e_C$; for arbitrary coherent $\tau$, (1081.1) gives the same upper bound. Because $A=I/2$,
$$
 \Delta=-\tfrac12\log\det B+\tfrac12\log\det Q
       =\tfrac12\log(\eta^2/\gamma^2),
$$
the true relative-entropy difference. For $u=\eta^2/\gamma^2>1$, $1-u^{-1}\le\log u$ proves (1081.10), with ratio tending to two as $u\downarrow1$. In the coherent realization both actual environmental marginals are $(\tau+U\tau U^*)/2$, since $A,B$ have equal diagonal $1/2$; for the diagonal realization this is precisely $\tau$. No reference or marginal has been replaced. $\square$

**Proposition 1081.5 (Unbounded conditional mean square at the same actual states).** In the same equatorial slice take instead
$$
 z_+=1,\quad z_-=-1,\qquad
 w_+=\frac{1+m}{2},\quad w_-=\frac{1-m}{2},\qquad
 U=\operatorname{diag}(1,-1),\quad \tau=\operatorname{diag}(w_+,w_-).
$$
Both weights are positive for $m<1$, their phase mean is exactly $m$, and the actual faithful physical states and return, written in the two environmental flags, are
$$
 \rho=w_+A\oplus w_-A,\qquad
 \sigma=w_+B\oplus w_-ZBZ,\qquad
 Y_{\rm P}=w_+T_+\oplus w_-ZT_-Z,
$$
$$
 T_\pm=\frac{(1\mp mr^2)I+r(1\mp m)X}{2\eta^2},\qquad
 \operatorname{Tr}T_\pm=\frac{1\mp mr^2}{\eta^2},\qquad
 w_+\operatorname{Tr}T_++w_-\operatorname{Tr}T_-=1.          \tag{1081.11}
$$
Thus both physical return flags are retained, including their nontrivial masses. Their weighted residual traces are respectively $mr^2s/(2\eta^2)$ and $-mr^2s/(2\eta^2)$; they cancel globally. Without renormalizing either conditional matrix, let
$$
 M_2=\mathbb E\|A-T_z\|_1^2.
$$
At these very states,
$$
 \|A-T_\pm\|_1=\frac{r(1\mp m)}{\eta^2},\qquad
 e=e_C=\frac{rs}{\eta^2},\qquad
 M_2=\frac{r^2s}{\eta^4},\qquad
 \Delta=\frac12\log\frac{\eta^2}{\gamma^2},               \tag{1081.12}
$$
and, for each fixed $0<r<1$,
$$
 \lim_{m\uparrow1}\frac{M_2}{\Delta}=\frac2{1-r^2},\qquad
 \lim_{m\uparrow1}\frac{e^2}{\Delta}=0.                  \tag{1081.13}
$$
Consequently there is no finite constant $K$ such that $M_2\le K\Delta$ uniformly even on this faithful four-dimensional slice, although its actual squared residual satisfies the sharp bound $e^2\le2\Delta$ of Theorem 1081.4.

*Proof.* Substitute $x=\pm1$ into (1081.9) and average with both stated weights. The first moment gives $rs/\eta^2$, and the second gives $r^2s/\eta^4$. All formulas refer to the same two states, their actual return and their actual loss. Since $\eta^2=\gamma^2+r^2s$,
$$
 \Delta=\frac{r^2s}{2\gamma^2}+O_r(s^2),
$$
which proves (1081.13). First taking $m\uparrow1$ at fixed faithful $B$, then $r\uparrow1$, makes the second-moment ratio arbitrarily large.

There is also an exact finite rational witness above ten. Take $r=9/10$ and $m=999/1000$. Then
$$
 \gamma^2=\frac{19}{100},\quad s=\frac{1999}{1000000},\quad
 \eta^2=\frac{19161919}{100000000}.
$$
Using $\log(1+x)\le x$ in the true loss gives
$$
 \frac{M_2}{\Delta}\ge\frac{2\gamma^2}{\eta^4}
 =\frac{3800000000000000}{367179139762561}>10,
$$
where the numerator minus ten times the denominator is exactly $128208602374390>0$. The physical matrices $\rho,\sigma$ in (1081.11) have rational entries and are faithful; their return is exactly the normalized joint matrix displayed there. This is a finite obstruction, with no singular-state substitution or limiting definition of entropy. $\square$

The unbounded conditional second moment rules out a uniform loss estimate through Jensen's inequality. The general controlled coefficient at nonzero mean and the unrestricted compression problem remain open.

## 追加锚（本行以下为增补区）
