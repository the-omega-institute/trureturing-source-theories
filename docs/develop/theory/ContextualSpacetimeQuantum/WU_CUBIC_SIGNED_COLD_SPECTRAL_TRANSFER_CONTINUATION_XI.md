# Wu signed spectral transfer, continuation XI — sharp flag cost, active-copy equivalence and same-time norm transfer

This volume continues [Continuation X, §§498–500][X] at immutable
Theory revision `00bb34842134603e1af7f818fe50d52e4878fc91`. It uses
`generic-v1`, continues the section numbering, and ends with the standard
append anchor. Published manuscript bytes and numbering remain unchanged;
this new volume adds the complete independently approved realification work.

The supplied sibling authors and three independent APPROVE reviews are
attributed in §510. Sections 501–504 preserve the prepared base mathematics;
§§506–509 add active-copy amplification, even all-CAR amplification,
direct same-time positive-input norm transfer and the Chernoff connection.
Fixed-active-copy sharpness in §502 does not prevent amplification of the
active system. The full real-input inequality remains an unproved premise.
These are `repo-derived` ordinary proofs, with no Lean/kernel acceptance,
frozen coverage or assertion that Wu's unrestricted conjecture is solved.

## 501. Original Wu target, signed modes and density normalization

Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods
Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1][wu], is the original
source. Remark 3.15 proposes, for every finite signed-spin system with
$1\le\mu_j^4\le e^\beta$, every choice of commutation signs, every real
$1<s<\infty$, and every positive invertible $x$ in its algebra,

$$
\mathcal E_{s,\tau_n^\varepsilon}(x)
\ge\alpha_s^*(\beta)\operatorname{Ent}_{s,\tau_n^\varepsilon}(x).
\tag{Wu 3.54}
$$

Here, exactly as in Wu (3.55),

$$
\alpha_s^*(\beta)=
\frac{ss'\sinh(\beta/(2s))\sinh(\beta/(2s'))}
{\beta\sinh(\beta/2)},\qquad
s'=\frac{s}{s-1},\qquad \alpha_s^*(0)=\frac12.
\tag{Wu 3.55}
$$

Wu retains credit for the model, coefficient, one-mode theorem, established
crossing range and tracial case, and Conjecture 3.14's sharp norm/time
equivalence. These statements are not new results here.

Use ordinary trace, natural logarithms and entrywise occupation conjugation
$\rho\mapsto\bar\rho$. For $m\ge1$, $d=2^m$, arbitrary symmetric signs
$\varepsilon_{ij}\in\{-1,+1\}$, and finite
$0\le\beta_j\le\beta$, put

$$
\begin{gathered}
e=|0\rangle\langle1|,\quad N=e^\ast e,\quad Z=I-2N,\qquad
J_j=\left(\prod_{i<j:\,\varepsilon_{ij}=-1}Z_i\right)e_j,\\
z_j=e^{\beta_j},\qquad
D=\bigotimes_j\frac{\operatorname{diag}(1,z_j)}{1+z_j},\qquad
\mathcal K_V(X)=\tfrac12\{V^\ast V,X\}-V^\ast XV,\\
L=\sum_j\frac{2(\mathcal K_{J_j}+z_j\mathcal K_{J_j^\ast})}{1+z_j}.
\tag{501.1}
\end{gathered}
$$

This is the inherited forward signed-Wick realization. The real diagonal
unitary $C_\varepsilon=\prod_{i<j:\,\varepsilon_{ij}=-1}(-1)^{N_iN_j}$
commutes with $D$ and changes it to the backward convention by conjugating
both the input and every jump. For two CAR modes it is
$\operatorname{diag}(1,1,1,-1)$. No active sign is removed at fixed input.
All jumps and $D$ are real, but inputs range over complex matrices.
For an exact real $s>1$ set $\theta=1/s$, $a=1-\theta$,
$K=ss'=1/(a\theta)$, $G=D^{1/(2s)}$, $M=GXG$,
$T=\operatorname{Tr}M^s$, $\rho=M^s/T$, and $\alpha_s=\alpha_s^*(\beta)$.
The original energy, both entropy subtractions, and normalized deficit are

$$
\begin{aligned}
E_s(X)&=\frac K4\operatorname{Tr}[M^{s-1}GL(X)G],\\
H_D(X)&=\operatorname{Tr}(M^s\log M^s)-T\log T
-\operatorname{Tr}(M^s\log D),\\
\Phi_s(\rho)&=(E_s(X)-\alpha_sH_D(X))/T
=\sum_jE_j(\rho)-\alpha_sD_{\rm rel}(\rho\Vert D),\\
E_j(\rho)&=\frac K{2(1+z_j)}\left\{
z_j\operatorname{Tr}(\rho J_jJ_j^\ast)
+\operatorname{Tr}(\rho J_j^\ast J_j)\right.\\
&\hspace{23mm}\left.
-z_j^a\operatorname{Tr}(\rho^aJ_j\rho^\theta J_j^\ast)
-z_j^\theta\operatorname{Tr}(\rho^\theta J_j\rho^aJ_j^\ast)
\right\}.
\tag{501.2}
\end{aligned}
$$

These are the native identities of X.(498.3), (499.1)–(499.3), not a
replacement functional. Indeed $GJ_jG^{-1}=z_j^{-\theta/2}J_j$;
sandwiching (501.1) gives the two pure terms and the two displayed
mixed powers. Every density has input
$X=G^{-1}\rho^\theta G^{-1}$ with $T=1$; faithfulness is equivalent to
positive invertibility. Powers and entropy extend continuously to singular
densities, with $0\log0=0$. No integer-exponent interpolation is used.

## 502. Sharp cost of actual real conjugate-pair flags

Take $n\ge1$ additional **tracial** modes, $k=2^n$, with any internal
signs, and place them before the active modes. Specify every flag/active
cross-sign to be $+1$. Their actual jumps and reference are

$$
F_\ell\otimes I_d,\quad I_k\otimes J_j,\qquad
D_{\rm ext}=(I_k/k)\otimes D.
\tag{502.1}
$$

Every original active sign, rate and field is preserved, as are the cap
$\beta$ and $\alpha_s$. These are legitimate arbitrary-sign Wu systems.
For an orthogonal projection $P$ on the flag space with
$\bar P=I_k-P$, define

$$
\Omega_P(\rho)=\frac{P\otimes\rho+(I_k-P)\otimes\bar\rho}{k},\qquad
F_\theta(\rho)=\operatorname{Tr}(\rho^a\bar\rho^\theta),\qquad
B_F(P)=\sum_\ell\|[P,F_\ell]\|_{\rm HS}^2.
\tag{502.2}
$$

**theorem 502.1 (Exact realification formula and sharp cost).** For every
system in §501, every real $s>1$, every density $\rho$, every flag system
(502.1), and every such $P$, the encoded state is real symmetric, positive,
trace one, and faithful exactly when $\rho$ is faithful. Moreover

$$
\begin{aligned}
\Phi_{{\rm ext},s}(\Omega_P(\rho))
&=\Phi_s(\rho)+\frac K{2k}B_F(P)[1-F_\theta(\rho)],\\
0\le F_\theta(\rho)&\le1,\qquad
F_\theta(\rho)=1\ \Longleftrightarrow\ \rho=\bar\rho,\qquad
B_F(P)\ge k/4.
\tag{502.3}
\end{aligned}
$$

The bound on $B_F$ is attained for every $n$ and every internal flag sign
pattern. Thus the least added deficit among all these encodings is exactly

$$
\operatorname{Tax}_s(\rho)=\frac{s^2}{8(s-1)}
\left[1-\operatorname{Tr}(\rho^{1-1/s}\bar\rho^{1/s})\right],
\tag{502.4}
$$

already attained with $n=1$, $P=(I+Y)/2$, $Y=i(e^\ast-e)$.
For faithful inputs, $D_{\rm ext}^{-1/(2s)}\Omega_P(\rho)^{1/s}
D_{\rm ext}^{-1/(2s)}$ is an actual real positive invertible Wu input.

Proof. Conjugation exchanges the two summands in (502.2), and
$\operatorname{rank}P=k/2$. Orthogonal flag blocks give, for every $r>0$,

$$
\Omega_P^r=k^{-r}[P\otimes\rho^r+(I-P)\otimes\bar\rho^r].
\tag{502.5}
$$

This proves positivity, reality, normalization and the faithfulness claim.
The entropy identities, including their exact scalar cancellations, are

$$
\operatorname{Tr}(\Omega_P\log\Omega_P)
=\operatorname{Tr}(\rho\log\rho)-\log k,\qquad
\operatorname{Tr}(\Omega_P\log D_{\rm ext})
=\operatorname{Tr}(\rho\log D)-\log k.
\tag{502.6}
$$

Every active mixed trace in (501.2) is unchanged: the two flag traces are
$k/2$ and the active contributions are conjugate and individually real
nonnegative, since $\operatorname{Tr}(A J B J^\ast)\ge0$ for $A,B\succeq0$.
The active pure terms are unchanged as well.

For a flag jump $F$, write $P_+=P$, $P_-=I-P$ and
$A=\sum_{u=v}\|P_uFP_v\|_{\rm HS}^2$,
$B=\sum_{u\ne v}\|P_uFP_v\|_{\rm HS}^2=\|[P,F]\|_{\rm HS}^2$.
Then $A+B=\operatorname{Tr}F^\ast F=k/2$. Both same-block overlaps
are one. Both crossing overlaps are $F_\theta$: transposition and
cyclicity give
$\operatorname{Tr}(\rho^\theta\bar\rho^a)
=\operatorname{Tr}(\rho^a\bar\rho^\theta)$.
Thus both flag mixed traces are $(A+BF_\theta)/k$. At the actual flag
odds $z=1$, its energy is exactly

$$
\frac K4\left[1-\frac{2(A+BF_\theta)}k\right]
=\frac K{2k}B(1-F_\theta).
\tag{502.7}
$$

Summation and (502.6) prove the formula. Nonnegativity of $F_\theta$
follows from positivity; Schatten Hölder bounds it by one. For the
equality case, diagonalize $\rho$ with eigenpairs $(p_i,u_i)$ and put
$W_{il}=|\langle u_i,\bar u_l\rangle|^2$.
This matrix is symmetric and bistochastic, and

$$
1-F_\theta=\frac12\sum_{i,l}
[p_i+p_l-p_i^ap_l^\theta-p_i^\theta p_l^a]W_{il}.
\tag{502.8}
$$

Weighted AM–GM makes each bracket nonnegative, with equality exactly when
$p_i=p_l$. Vanishing therefore implies
$\|\rho-\bar\rho\|_{\rm HS}^2=\sum_{i,l}(p_i-p_l)^2W_{il}=0$.
The converse is immediate; zero eigenvalues are included.

For a projection, direct expansion gives
$B_F(P)=\operatorname{Tr}(P L_F(P))$,
$L_F=\sum_\ell(\mathcal K_{F_\ell}+\mathcal K_{F_\ell^\ast})$.
The inherited same-jump tracial gap, IX.Theorem 474.4 and X.(498.8), is

$$
\operatorname{Tr}(H L_F(H))
\ge\operatorname{Tr}H^2-(\operatorname{Tr}H)^2/k\qquad(H=H^\ast).
\tag{502.9}
$$

Its elementary signed-Pauli verification retains all internal signs:
the $\ell$-summand has eigenvalue $1$ on a Pauli word with local $X$ or
$Y$, and $1-\chi_\ell$ or $1+\chi_\ell$ on local $I$ or $Z$,
where $\chi_\ell=\pm1$ is the earlier-string parity. A word containing
$X$ or $Y$ has total eigenvalue at least one. Otherwise all parities are
one and every $Z$ contributes two. The identity is the sole zero mode.
Orthogonal expansion proves (502.9). Applying it to $P$ gives $B_F\ge k/4$.

For attainment take $Q=I_{2^{n-1}}\otimes Y$ on the last flag site and
$P=(I+Q)/2$. Then $Q=Q^\ast$, $Q^2=I$, $\bar Q=-Q$ and
$\operatorname{Tr}Q=0$. Earlier jumps commute with $Q$; the last jump
has the form $S\otimes e$, $S^2=I$, and its generator sends $Q$ to $Q$.
Hence $L_F(Q)=Q$ and $B_F(P)=k/4$ for every internal sign pattern.
Finally real functional calculus and real Gibbs congruence prove the
claim about the observable. $\square$

**corollary 502.2 (Exact corrected sign and minimum reduction).** Fix one
original system and one real $s>1$, and use the optimal one-mode encoding
$\Omega=\Omega_{(I+Y)/2}$. Then

$$
\begin{aligned}
\Phi_s(\rho)\ge0\text{ for every density }\rho
&\ \Longleftrightarrow\
\Phi_{{\rm ext},s}(\Omega(\rho))\ge\operatorname{Tax}_s(\rho)
\text{ for every density }\rho,\\
\min_\rho\Phi_s(\rho)
&=\min_\rho[\Phi_{{\rm ext},s}(\Omega(\rho))
-\operatorname{Tax}_s(\rho)].
\tag{502.10}
\end{aligned}
$$

Both minima attain. The analogous sign equivalence restricted to faithful
densities holds and is the positive-invertible portion of Wu (3.54).

Proof. Subtract (502.4) from (502.3) pointwise. Continuity on the compact
density space gives attainment; Gibbs congruence gives the faithful-input
identification. The encoding duplicates every eigenvalue with the same
factor $1/2$, so it preserves the spectral ratio. $\square$

Plain nonnegativity on real enlarged inputs yields only
$\Phi_s(\rho)\ge-\operatorname{Tax}_s(\rho)$ through this construction.
Arbitrarily many tracial flag modes cannot reduce this cost. This statement
concerns the specified conjugate-pair scheme; it is not an impossibility
theorem for all real reductions. A minimizer of the corrected objective
need not be stationary for the uncorrected enlarged deficit.

The cross-sign restriction is substantive. If the added flag instead
anticommutes with every active mode, its active jumps are
$Z\otimes J_j$. Since $Z$ exchanges the two eigenspaces of $Y$, an active
mixed trace becomes

$$
\operatorname{Re}\operatorname{Tr}(\rho^aJ_j\bar\rho^\theta J_j^\ast),
\tag{502.11}
$$

which generally differs from the trace in (501.2). Formula (502.3) is
not asserted for that all-CAR extension. The original active CAR minus
signs are preserved in (502.1); the new positive cross-signs are explicit.

## 503. A positive cost uniform in the real exponent

**proposition 503.1 (Metric bound, conjugate exponent and endpoint).** For
every density $\rho$, every real $s>1$, and $M_\rho=\lambda_{\max}(\rho)$,

$$
\operatorname{Tax}_s(\rho)
\ge\frac14\|\sqrt\rho-\sqrt{\bar\rho}\|_{\rm HS}^2
\ge\frac{\|\rho-\bar\rho\|_{\rm HS}^2}{16M_\rho}.
\tag{503.1}
$$

The first bound is equality at $s=2$. Also
$\operatorname{Tax}_{s/(s-1)}=\operatorname{Tax}_s$.
For faithful $\rho$,

$$
\lim_{s\to\infty}\operatorname{Tax}_s(\rho)
=\tfrac18D_{\rm rel}(\rho\Vert\bar\rho).
\tag{503.2}
$$

Proof. For $x,y\ge0$ and $a=1-\theta\in(0,1)$,

$$
x+y-x^ay^\theta-x^\theta y^a
\ge4a\theta(\sqrt x-\sqrt y)^2.
\tag{503.3}
$$

For positive $x,y$, put $v=\tfrac12\log(x/y)$, $c=1-2\theta$.
The power series gives
$\cosh(cv)\le1+c^2(\cosh v-1)$, because $c^{2j}\le c^2$ for $j\ge1$.
Multiply by $2\sqrt{xy}$ to obtain (503.3); extend to zero by continuity.
Insert it into (502.8). Since
$\sum_{i,l}(\sqrt{p_i}-\sqrt{p_l})^2W_{il}
=\|\sqrt\rho-\sqrt{\bar\rho}\|_{\rm HS}^2$ and $Ka\theta=1$,
the first bound follows. At $\theta=1/2$ all these scalar bounds are
equalities. With $B=\sqrt\rho-\sqrt{\bar\rho}$, the exact identity
$\rho-\bar\rho=\sqrt\rho B+B\sqrt{\bar\rho}$ gives
$\|\rho-\bar\rho\|_{\rm HS}\le2\sqrt{M_\rho}\|B\|_{\rm HS}$,
proving the second bound.

Transposition exchanges $\theta,a$ in $F_\theta$, while $K$ is unchanged,
proving conjugate-exponent invariance. For faithful $\rho$, differentiation
at $\theta=0$ gives
$F_\theta=1-\theta D_{\rm rel}(\rho\Vert\bar\rho)+O(\theta^2)$.
Use $K=1/[\theta(1-\theta)]$ to obtain (503.2). This endpoint limit is
not a new endpoint proof or interpolation theorem for Wu. $\square$

## 504. Conjugation averaging strictly raises the physical deficit

Fix the actual two-CAR data, with warm coordinate first,

$$
\begin{gathered}
J_w=e\otimes I=E_{02}+E_{13},\qquad
J_c=Z\otimes e=E_{01}-E_{23},\\
(\beta_w,\beta_c)=(3\log2,12\log2),\quad
(z_w,z_c)=(8,4096),\quad\beta=12\log2,\\
D=\operatorname{diag}(1,4096,8,32768)/36873,\\
X_0=e+e^\ast,\quad Y=i(e^\ast-e),\quad
H=I\otimes Y+\tfrac3{10}X_0\otimes Y+\tfrac25Y\otimes I,\qquad
\rho(t)=I_4/4+tH.
\tag{504.1}
\end{gathered}
$$

**theorem 504.1 (Failure on an entire real exponent interval).** For every
real $s\in[3,4]$ and every real $0<|t|\le1/100$, $\rho(t)$ is a faithful
nonreal density with four distinct eigenvalues, spectral ratio at least
$47/53$, and $[\rho(t),D]\ne0$. Its conjugate average is $I_4/4$, and

$$
\Phi_s(\rho(t))<\Phi_s(I_4/4)-t^2/2.
\tag{504.2}
$$

No diagonal unitary rephasing makes $\rho(t)$ real. At $s=3$,
$\Phi_3(\rho(t))>21/50$; these states are not Wu counterexamples.

Proof. The first term of $H$ commutes with the other two; those two
anticommute and their sum squares to $I/4$. In each two-dimensional
eigenspace of $I\otimes Y$, this sum is traceless and has eigenvalues
$\pm1/2$. Thus $H$ has eigenvalues $-3/2,-1/2,1/2,3/2$.
The masses of $\rho(t)$ lie in $[47/200,53/200]$ and are distinct for
$t\ne0$. Since $\bar H=-H$, its conjugate average is $I/4$.
Its $01$ entry is nonzero and connects unequal diagonal entries of $D$.
Direct multiplication gives

$$
\operatorname{Tr}H^2=5,\quad
\|[H,J_w]\|_{\rm HS}^2=1,\quad
\|[H,J_c]\|_{\rm HS}^2=141/25,\quad
\rho_{01}\rho_{12}\rho_{20}=(3i/25)t^3.
\tag{504.3}
$$

The triangle product is invariant under diagonal rephasing. It is nonreal,
whereas every real matrix has real triangle products, proving the claim.
The cold minus sign is retained in both commutators.

Here is the real-power curvature calculation, with no exponent sampling.
In an $H$-eigenframe write $b_i$ for its eigenvalues,
$p_i(t)=p_0+tb_i$, $p_0=1/4$, $f_i=b_i/p_i(t)$, and
$w^j_{il}=|(U^\ast J_jU)_{il}|^2$. Twice differentiating each mixed
monomial in (501.2), using $Ka\theta=1$, gives exactly

$$
\begin{aligned}
\Phi_s''(t)&=
\sum_{j,i,l}\frac{w^j_{il}}{2(1+z_j)}
[z_j^ap_i^ap_l^\theta+z_j^\theta p_i^\theta p_l^a]
(f_i-f_l)^2-\alpha_s\sum_i\frac{b_i^2}{p_i},\\
f_i-f_l&=\frac{p_0(b_i-b_l)}{p_ip_l},\\
\Phi_s''(0)&=4\left\{
\sum_jh_j(s)\|[H,J_j]\|_{\rm HS}^2-\alpha_s\operatorname{Tr}H^2\right\},
\quad h_j(s)=\frac{z_j^\theta+z_j^a}{2(1+z_j)}.
\tag{504.4}
\end{aligned}
$$

The pure energy and Gibbs field terms are affine in $t$. For completeness,
$(p_i^ap_l^\theta)''=-a\theta p_i^ap_l^\theta(f_i-f_l)^2$,
which proves the positive energy cells in (504.4).

On $[3,4]$, $\theta\in[1/4,1/3]$. Convexity and symmetry of
$z^\theta+z^{1-\theta}$ put its maximum at $\theta=1/4$, giving

$$
h_w<136/375,\qquad h_c\le260/4097,\qquad
1/4<\alpha_s\le1/2.
\tag{504.5}
$$

For the warm bound put $u=2^{1/4}<6/5$ and use
$(4u+u^3)/18<136/375$; for the cold bound use $4096^{1/4}=8$.
The upper coefficient bound is the inherited all-real Lemma 3.1:
$\alpha_s^{-1}=(\beta/K)[\coth(\beta\theta/2)+\coth(\beta a/2)]\ge2$,
using $\coth u\ge1/u$ and $Ka\theta=1$.
Its lower bound follows from $\alpha_s\ge\alpha_3=255/(1456\log2)>1/4$,
using $\log2<7/10$. To check the required monotonicity directly, put
$g(v)=(\beta/2)\coth(\beta v/2)-1/v$; then
$g'(v)=1/v^2-(\beta/2)^2\operatorname{csch}^2(\beta v/2)>0$ and
$d\log\alpha_s/ds=[g(a)-g(\theta)]/s^2\ge0$ for $s\ge2$.

For $|t|\le1/100$, every $p_i/p_0$ lies in $[47/50,53/50]$.
After using the second identity of (504.4), a positive energy cell contains
$p_0^2p_i^{a-2}p_l^{\theta-2}(b_i-b_l)^2$, or its exchanged-power version.
Both exponents are negative and sum to $-3$, so each energy cell is at
most $(50/47)^3$ times its value at zero. The entropy curvature is at most
$-4\alpha_s\operatorname{Tr}H^2/(53/50)$. Consequently, with
$A=136/375+(141/25)(260/4097)=1107092/1536375$,

$$
\Phi_s''(t)<4\left[(50/47)^3A-125/106\right]
=-\frac{84318619250}{67632690129}<-1.
\tag{504.6}
$$

Real jumps and $D$ imply $\Phi_s(\bar\rho)=\Phi_s(\rho)$.
Thus $t\mapsto\Phi_s(\rho(t))$ is even and has derivative zero at zero.
Integrating (504.6) twice proves (504.2), for either sign of $t$.

Finally, at $s=3$ the uniform state's exact native terms are

$$
E_3(I/4)=\tfrac94(1-1/3-136/4097),\qquad
D_{\rm rel}(I/4\Vert D)=\log36873-\tfrac{19}2\log2,\qquad
\tfrac{43}{100}<\Phi_3(I/4)<\tfrac9{20}.
\tag{504.7}
$$

The last rational enclosure follows without a numerical logarithm oracle:
for $y=(x-1)/(x+1)$, $x\ge1$, use
$L_N(x)=2\sum_{r=0}^{N-1}y^{2r+1}/(2r+1)$ and
$0\le\log x-L_N(x)\le2y^{2N+1}/[(2N+1)(1-y^2)]$.
Apply $N=128$ to $x=2$ and $x=36873/32768$ and use
$\log36873=15\log2+\log(36873/32768)$; exact rational substitution
in (504.7) gives the displayed enclosure, as in the retained replay.
The energy curvature in (504.4) is nonnegative; since $\alpha_s\le1/2$
and $p_i\ge47/200$, its total curvature is at least $-500/47$.
Integration therefore yields

$$
\Phi_3(\rho(t))\ge\Phi_3(I/4)-(250/47)t^2
>43/100-1/1880>21/50.
\tag{504.8}
$$

For each exponent the physical input is
$G^{-1}\rho(t)^{1/s}G^{-1}$; the observable is not held fixed while
varying $s$. $\square$

**corollary 504.2 (Cost survives phase optimization).** For every state of
Theorem 504.1, every diagonal unitary $V$ and every real $s>1$, writing
$M_t=1/4+(3/2)|t|$,

$$
\operatorname{Tax}_s(V\rho(t)V^\ast)
\ge\frac{18}{661M_t}t^2\ge\frac{3600}{35033}t^2.
\tag{504.9}
$$

For physical product phases
$V=\operatorname{diag}(1,e^{i\phi_w})\otimes
\operatorname{diag}(1,e^{i\phi_c})$, the original deficit is unchanged.

Proof. The directed triangle entries $u,v,w$ after rephasing have moduli
$|t|,(3/10)|t|,(2/5)|t|$ and $|\operatorname{Im}(uvw)|=(3/25)|t|^3$.
Telescoping $uvw-\bar u\bar v\bar w$ and applying Cauchy–Schwarz gives

$$
|\operatorname{Im}(uvw)|^2
\le(|vw|^2+|uw|^2+|uv|^2)
[(\operatorname{Im}u)^2+(\operatorname{Im}v)^2+(\operatorname{Im}w)^2].
$$

The first factor is $(661/2500)t^4$, so the second is at least
$(36/661)t^2$. Including the adjoint entries gives
$\|V\rho V^\ast-\overline{V\rho V^\ast}\|_{\rm HS}^2
\ge(288/661)t^2$. Apply (503.1) and $M_t\le53/200$.
For product phases, $D$ is fixed and each jump acquires only a scalar
phase, which cancels from (501.2). Arbitrary diagonal unitaries need not
preserve the deficit; the cost bound itself requires no such invariance.
$\square$

## 505. Attribution, replay, conditional intake and remaining Wu obligations

The native density energy and entropy, signed-Wick transport, tracial gap,
faithful minimizer floor and spectral curvature belong to [X §§498–499][X]
and their [IX §474][IX] and [all-real][real] antecedents. The accepted Bell
stationarity, binary-cut improvement, multilevel separation and spectral-only
Hessian obstruction belong to X §500 and its attributed author/reviewer.
The present author input contributes the exact flag cost and corrected
reduction, exponent-uniform metric cost, cross-sign boundary, and the explicit
averaging and phase obstructions proved above. No exhaustive external
priority claim or fresh official-source status check is made.

The supplied author input `wu-sign/proof.txt` has SHA-256
`054a7bf11a45dc56891ece07b3e8026273353821dcaeb11d79cbbc03ab9f658b`.
Its unchanged standard-library exact replay checks 195 supporting identities:
literal signed jumps, real encoding, physical transformed energy, one- and
two-flag costs, an all-CAR mismatch, the distinct spectrum and triangle,
metric fixtures, curvature constants and rigorous native-value enclosures.
The retained independent exact checker also verifies the phase constants.
Fixture exponents do not establish continuum quantifiers; those use the
proofs in §§502–504. Final review attribution and replay are in §510.

The strengthened corrected one-copy estimate (502.10) is an exact
reformulation for a fixed original system, and its sign is not established
here. It is not needed as a premise for the full dimension-unrestricted
real class: Theorem 506.1 proves ordinary real nonnegativity on the enlarged
lists suffices. Additional flags with fixed active input cannot dilute the
tax, whereas additional active copies make its cost per copy vanish.
Conjugation averaging is not a general minimizing operation. The remaining
full real-input sign and Wu's unrestricted conjecture are still open.

The original norm and clock retain every normalization:

$$
\begin{aligned}
N_s(X)&=\|D^{1/(2s)}XD^{1/(2s)}\|_s,\qquad
B_s(\beta)=\frac{\sinh((1-1/s)\beta/2)}{\sinh(\beta/(2s))},\quad
B_s(0)=s-1,\\
\tau(s,r,\beta)&=\tfrac12\log[B_r(\beta)/B_s(\beta)],\\
\left.\frac d{d\eta}\log N_{s+\eta}
(e^{-\tau(s,s+\eta,\beta)L}X)\right|_0
&=-\frac{\Phi_s(\rho)}{s^2\alpha_s}.
\tag{505.1}
\end{aligned}
$$

No unproved sign is integrated, and no rate, cap, norm or time is rescaled.

[wu]: https://arxiv.org/abs/2610.33686v1
[X]: https://github.com/the-omega-institute/trureturing-source-theories/blob/00bb34842134603e1af7f818fe50d52e4878fc91/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_X.md
[IX]: https://github.com/the-omega-institute/trureturing-source-theories/blob/00bb34842134603e1af7f818fe50d52e4878fc91/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_IX.md
[real]: https://github.com/the-omega-institute/trureturing-source-theories/blob/00bb34842134603e1af7f818fe50d52e4878fc91/docs/develop/theory/ContextualSpacetimeQuantum/WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md

## 追加锚（本行以下为增补区）

## 506. Active copies remove the bounded flag debt per copy

Section 502 keeps the active system fixed while varying the tracial flags.
Here the active system itself grows. These are different optimizations:
sharpness in §502 does not obstruct the following exact equivalence.
All notation, ordinary traces, native rates, signs and entropy subtractions
are those of §501, with the same finite cap $\beta$ and real $s>1$.

**theorem 506.1 (Exact active-copy amplification and sign equivalence).**
Fix an arbitrary-sign $m$-mode list and a density $\rho$. For an integer
$N\ge1$, take $N$ copies with the original signs and fields within each
copy and every between-copy sign $+1$. Put one field-zero flag first,
with every flag/active sign $+1$, and set

$$
\begin{gathered}
R_N=\rho^{\otimes N},\quad P=(I+Y)/2,\quad
D_{{\rm ext},N}=(I_2/2)\otimes D^{\otimes N},\\
\Omega_N(\rho)=\tfrac12[P\otimes R_N+(I-P)\otimes\bar R_N].
\tag{506.1}
\end{gathered}
$$

These are actual $Nm+1$-mode Wu lists. The encoded state is real,
trace one and positive, faithful exactly when $\rho$ is faithful, and

$$
\Phi_{{\rm ext},s}(\Omega_N(\rho))
=N\Phi_s(\rho)+\frac K8[1-F_\theta(\rho)^N].
\tag{506.2}
$$

Consequently, at each fixed real $s>1$ and finite $\beta\ge0$, real
positive-invertible nonnegativity of Wu (3.54) on every finite
arbitrary-sign list is equivalent to complex positive-invertible
nonnegativity on every such list. For one original list it suffices to
assume real nonnegativity on its displayed encoded families for an
unbounded sequence of integers $N$. A faithful complex violation
$\Phi_s(\rho)=-\gamma<0$ gives a faithful real violation for every
integer $N>K/(8\gamma)$, at the identical $s$ and $\beta$.

Proof. The literal active jumps are
$I\otimes\cdots\otimes J_j\otimes\cdots\otimes I$; no original
negative sign is changed. Every spectator in either mixed trace of
(501.2) contributes $\operatorname{Tr}(\rho^a\rho^\theta)=1$;
the pure terms also factor with trace one. The tensor logarithm on the
support gives additive relative entropy. Thus
$\Phi_{s,N}(R_N)=N\Phi_s(\rho)$ and
$F_\theta(R_N)=F_\theta(\rho)^N$. Apply the exact one-flag formula
(502.3), including its entropy cancellation, to obtain (506.2).
All copied fields lie in $[0,\beta]$ and the flag field is zero;
Wu's cap bounds each mode's log odds, not the total Gibbs spread.

Writing $R_N=A+iB$ gives the literal real occupation matrix
$\Omega_N=\tfrac12\left[\begin{smallmatrix}A&B\\-B&A\end{smallmatrix}\right]$.
Each eigenvalue of $R_N/2$ occurs twice. In particular
$\lambda_{\min}(\Omega_N)=\lambda_{\min}(\rho)^N/2$.
The real Gibbs congruence in §501 produces an actual real positive
invertible input from every faithful $\rho$.

Since $0\le F_\theta\le1$, real nonnegativity implies
$\Phi_s(\rho)\ge-K/(8N)$ for faithful $\rho$. Let $N$ grow, then use
continuity for the density closure. The converse is restriction to real
inputs. If $\Phi_s=-\gamma$, (506.2) is at most $-N\gamma+K/8<0$
for the asserted finite $N$. For a singular strict violation, first choose
such an $N$ and margin $\delta=N\gamma-K/8>0$. Approximate by
$\rho_\eta=(1-\eta)\rho+\eta I/d$ with
$|\Phi_s(\rho_\eta)-\Phi_s(\rho)|<\delta/(2N)$; the same encoding
is faithful and still violates with margin at least $\delta/2$.
A homogeneous deficit of size $\gamma_0$ at mass $T$ uses the normalized
$\gamma=\gamma_0/T$. No infinite-dimensional input is introduced. $\square$

**corollary 506.2 (Uniform encoded-minimum approximation).** For this fixed
list and exponent put $m_s=\min_\rho\Phi_s(\rho)$ and
$e_N=\min_\rho\Phi_{{\rm ext},s}(\Omega_N(\rho))$, on density closures.
Then both minima attain and

$$
m_s\le e_N/N\le m_s+K/(8N).
\tag{506.3}
$$

The faithful infima have the same values. A bound
$\Phi_{{\rm ext},s}(\Omega_N(\rho))\ge-\epsilon_N$ for every encoded
state, with $\epsilon_N/N\to0$, also implies the complex sign.

Proof. Pointwise, (506.2) gives
$0\le\Phi_{{\rm ext},s}(\Omega_N(\rho))/N-\Phi_s(\rho)\le K/(8N)$.
Minimize on the compact density space; continuity gives attainment and
density of faithful states gives the infima. Divide the approximate real
bound by $N$ and pass to the limit. These minima are over the encoded
family, not all enlarged real states. The estimate is pointwise in finite
$s>1$, with no uniform endpoint assertion. $\square$

## 507. Parity-even all-CAR amplification with two terminal flags

The $+1$ enlargements in §506 leave the all-CAR subclass. For a separate
all-CAR result assume every original sign is $-1$ and write
$\Pi=Z_1\cdots Z_m$. An even matrix commutes with $\Pi$.
Order $N$ active copies first and two field-zero flags last, and keep
**every** distinct-mode sign $-1$. Let

$$
\begin{gathered}
F_1=e\otimes I,\quad F_2=Z\otimes e,\quad
Q_F=Y\otimes X_0,\quad X_0=e+e^\ast,\quad P_F=(I_4+Q_F)/2,\\
D_{{\rm ext},N}=D^{\otimes N}\otimes I_4/4.
\tag{507.1}
\end{gathered}
$$

**lemma 507.1 (The precise invariant even tensor algebra).** In this actual
all-CAR system let $\mathcal B_c^+$ be the even algebra of active copy $c$
and $\mathcal F^+$ the even flag algebra. On
$\mathcal A=(\bigotimes_{c=1}^N\mathcal B_c^+)\otimes\mathcal F^+$,
the generator restricts to the sum of the local active and flag generators;
$\mathcal A$ is invariant and the physical semigroup tensorizes there.
Gibbs congruence and positive powers preserve each factor's evenness.

Proof. The actual jump in active copy $c$ is
$\Pi_1\otimes\cdots\otimes\Pi_{c-1}\otimes J_j$ with identities
on later factors; each flag jump is $\Pi^{\otimes N}\otimes F_\ell$.
For a simple tensor $H\in\mathcal A$, every preceding parity string $S$
commutes with its preceding factors and satisfies $S^2=I$.
Substitution into $\mathcal K_{S\otimes j}$ removes $S$:
$(S\otimes j)^\ast(S\otimes j)=I\otimes j^\ast j$, and the two
preceding factors in $(S\otimes j)^\ast H(S\otimes j)$ cancel.
Linear extension proves the restriction identity. Each local generator
preserves evenness because conjugation by local parity changes a jump to
its negative and leaves $\mathcal K$ unchanged. Exponentiating the
commuting factor generators gives the semigroup assertion. Finally $D$
commutes with parity, so its congruences and spectral powers preserve the
commutant. In particular evenness of a density and its associated input
are equivalent. $\square$

Total evenness alone does not give this tensorization. On four tracial CAR
modes $S=X_0\otimes I\otimes X_0\otimes I$ is total even, but its actual
generator gives $4S$, whereas the sum of two independent two-mode CAR
generators gives $6S$. Lemma 507.1 uses per-copy evenness, not this larger
algebra.

**theorem 507.2 (Sharp even flag cost and real-even equivalence).** For every
even original all-CAR density $\rho$, real $s>1$, finite cap $\beta\ge0$
and integer $N\ge1$, the actual all-CAR encoding

$$
\Omega_N^{\rm ev}(\rho)
=\tfrac14[R_N\otimes P_F+\bar R_N\otimes(I-P_F)]
\tag{507.2}
$$

is real, even and trace one, faithful exactly when $\rho$ is, and

$$
\Phi_{{\rm ext},s}(\Omega_N^{\rm ev}(\rho))
=N\Phi_s(\rho)+\frac K4[1-F_\theta(\rho)^N].
\tag{507.3}
$$

The coefficient $K/4$ is sharp among tracial even complementary-conjugate
projection flags. Real-even and complex-even nonnegativity are equivalent
across all finite all-CAR lists at each identical $s,\beta$.
A faithful even violation $-\gamma$ gives a faithful real-even violation
for every integer $N>K/(4\gamma)$. The encoded-minimum estimate (506.3)
holds on the even domain with $K/4$ replacing $K/8$.

Proof. Direct multiplication gives $Q_F^\ast=Q_F$, $Q_F^2=I$,
$\bar Q_F=-Q_F$ and $[Q_F,Z\otimes Z]=0$. Thus $P_F$ is even, has
rank two and $\bar P_F=I-P_F$. The two flag blocks in (507.2) each have
multiplicity two; the full blocks have rank $2\operatorname{rank}R_N$.
Powers split orthogonally. The $-\log4$ in its entropy cancels the
$-\log4$ in its reference term, leaving
$ND_{\rm rel}(\rho\Vert D)$. Lemma 507.1, or cancellation of preceding
parities in each pure and mixed trace, gives the active energy
$N\sum_jE_j(\rho)$. In every terminal flag mixed trace the total active
parity commutes with both $R_N$ and $\bar R_N$ and cancels even in the
crossing terms. The same block expansion as (502.7) gives flag energy
$KB_F(P_F)[1-F_\theta(\rho)^N]/(2k)$ with $k=4$.

Here each actual flag summand sends $Q_F$ to $Q_F$, so
$L_F(Q_F)=2Q_F$ and $B_F(P_F)=\operatorname{Tr}(P_FL_F(P_F))=2=k/2$.
The Wick sign also agrees: $(Y\otimes Z)(I\otimes Y)=-iY\otimes X_0$,
so $Q_F=i(Y\otimes Z)(I\otimes Y)$ has degree two.

For sharpness in any tracial $n$-mode CAR flag, apply the Pauli calculation
of (502.9). If $\chi_j=(-1)^{\#\text{ preceding }X_0/Y}$, the local
eigenvalues on a word are $1$ on $X_0,Y$, $1-\chi_j$ on $I$, and
$1+\chi_j$ on $Z$. An even nonidentity word either has at least two
$X_0/Y$ letters, or none and at least one $Z$. Its eigenvalue is at least
two in both cases; a single $Z$ attains two. These orthogonal words span
the even algebra, whose traceless gap is exactly two. For any even
projection $P$ with $\bar P=I-P$ and $k=2^n$, put $H=P-I/2$ to obtain

$$
B_F(P)=\operatorname{Tr}(HL_F(H))
\ge2\operatorname{Tr}H^2=k/2.
\tag{507.4}
$$

The last-two-mode $Q_F$ attains this for every $n\ge2$; for $n=1$ no
such even projection exists. Hence the coefficient is precisely $K/4$
in this specified encoding class, with no assertion about unrelated
embeddings. Formula (507.3) now follows. Dividing by $N$, or using its
finite strict margin, proves the sign, minimum and violation assertions
exactly as in §506. Singular states follow by continuity, with a faithful
even perturbation if a faithful witness is required. Every CAR sign,
original field, cap and coefficient is retained. This result makes no
claim for parity-breaking all-CAR inputs. $\square$

## 508. Direct positive-input norm transfer at exactly the same time

Put $T_t=e^{-tL}$ and
$N_{q,D}(X)=\|D^{1/(2q)}XD^{1/(2q)}\|_q$ for $1\le q<\infty$.
The following proof is pointwise in the norm exponents and time.

**theorem 508.1 (Same-time real-to-complex positive-input transfer).** Fix
$1\le p,r<\infty$, $t\ge0$ and finite $\beta\ge0$. In the arbitrary-sign
class, suppose $N_{r,D_{\rm ext}}(T_{{\rm ext},t}W)
\le N_{p,D_{\rm ext}}(W)$ for every real positive input on all the
one-flag enlarged lists in §506 (an unbounded sequence of $N$ suffices).
Then $N_{r,D}(T_tX)\le N_{p,D}(X)$ for every complex positive input on
each original list, at the same $p,r,t,\beta$. The same implication holds
from real-even to complex-even positive inputs within all-CAR lists,
using §507's two terminal flags and per-copy even algebra. In each class,
real and complex positive-input contractivity across all finite lists are
therefore equivalent.

Proof. For $X\succeq0$, use the observable encoding, with **no** density
normalization factor,

$$
W_N=P\otimes X^{\otimes N}+(I-P)\otimes\bar X^{\otimes N}
\tag{508.1}
$$

in §506. It is real positive, and invertible if $X$ is.
Each flag block has rank $k/2$, and the reference contains $I_k/k$.
For every finite $u\ge1$ the weighted block spectra give exactly

$$
N_{u,D_{\rm ext}}(W_N)^u
=\tfrac12N_{u,D}(X)^{uN}
+\tfrac12N_{u,D}(\bar X)^{uN}=N_{u,D}(X)^{uN}.
\tag{508.2}
$$

The actual one-flag generator sends $Y$ to $Y$, so
$T_{F,t}(P)=b_tP+(1-b_t)(I-P)$ with $b_t=(1+e^{-t})/2$.
Independence of the literal active jumps and reality of $T_t$ show that,
writing $A_N=(T_tX)^{\otimes N}$, the output blocks are
$U_N=b_tA_N+(1-b_t)\bar A_N$ and its conjugate.
Both are positive, and Gibbs congruence preserves
$U_N\succeq b_tA_N$. Eigenvalue monotonicity gives monotonicity of the
Schatten $r$ norm for positive matrices; no operator-monotonicity claim
for the map $H\mapsto H^r$ is used. The equal block multiplicities give

$$
b_tN_{r,D}(T_tX)^N
\le N_{r,D_{\rm ext}}(T_{{\rm ext},t}W_N)
\le N_{p,D}(X)^N.
\tag{508.3}
$$

Take $N$th roots and let $N$ grow, since $b_t>0$ is independent of $N$.
A strict original ratio $C=N_{r,D}(T_tX)/N_{p,D}(X)>1$ gives a real
violation for every integer $N>\log(1/b_t)/\log C$.
Semidefinite inputs follow by continuity if the hypothesis is stated
only for positive invertible inputs; $X=0$ is immediate.

For even all-CAR $X$, instead set
$W_N=X^{\otimes N}\otimes P_F+\bar X^{\otimes N}\otimes(I-P_F)$.
It belongs to the invariant per-copy even algebra of Lemma 507.1, where
the actual semigroup tensorizes. Formula (508.2) still holds with $k=4$.
Since $L_F(Q_F)=2Q_F$, replace $b_t$ in (508.3) and the violation
threshold by $b_t^{\rm ev}=(1+e^{-2t})/2$. All CAR signs remain $-1$.
The converse follows by restriction. This proves positive-input transfer;
no arbitrary-operator or completely bounded assertion is included. $\square$

**corollary 508.2 (The original Wu clock is unchanged).** In the original
range $1<p\le r<\infty$, let

$$
\begin{gathered}
B_q(\beta)=\frac{\sinh((1-1/q)\beta/2)}{\sinh(\beta/(2q))},
\quad B_q(0)=q-1,\\
t_*(p,r;\beta)=\tfrac12\log\frac{B_r(\beta)}{B_p(\beta)},\qquad
e^{-2t}\le\frac{B_p(\beta)}{B_r(\beta)}
\ \Longleftrightarrow\ t\ge t_*.
\tag{508.4}
\end{gathered}
$$

Real positive-input estimates on the required enlarged lists at any such
$t$, including exactly $t=t_*$, transfer at the identical $p,r,t,\beta$.
The same is true in the even all-CAR subclass. Alternatively, real
nonnegativity of (3.54) at every finite real $s>1$ on all arbitrary-sign
lists supplies, through Theorem 506.1, the complex hypothesis of Wu's
Remark 3.15 and therefore that remark's sufficient route to Conjecture 3.14.

Proof. Apply Theorem 508.1 at the specified time; its positive factor
$b_t$ has no effect after $N$th roots. The alternative uses Theorem 506.1
separately at each $s$, followed by the cited implication in Wu's remark.
Neither argument proves the required real premise. Wu's Conjecture 3.14
concerns a q-Araki-Woods Ornstein–Uhlenbeck semigroup with bounded
$\|A\|$, and states its full norm/time equivalence in (3.53).
The finite-spin hypothesis of Remark 3.15 is a sufficient route, not an
asserted converse from that conjecture to every finite-spin inequality.
No optimal-time assertion is added for each particular subcap system or
the even restriction, and the even result does not settle unrestricted
inputs. Norms, rates, caps and physical time have not been rescaled. $\square$

## 509. The flag saturation gap and conjugate-pair binary testing

**proposition 509.1 (Exact Chernoff identification).** For the original
complex conjugate densities $\rho,\bar\rho$, define
$Q=\inf_{0\le\theta\le1}\operatorname{Tr}(\rho^{1-\theta}\bar\rho^\theta)$,
with endpoint powers interpreted as support projections. Then

$$
Q=F_{1/2}(\rho),\qquad \xi_Q=-\log F_{1/2}(\rho).
\tag{509.1}
$$

At $s=2$, the one-flag correction in (506.2) is
$c_N=(1-F_{1/2}^N)/2$, and its gap from the uniform ceiling is exactly
$g_N=1/2-c_N=F_{1/2}^N/2$. For equal-prior collective testing on the
original pair's $N$ copies, the actual minimum error is

$$
\begin{aligned}
P_e^*(N)&=\min_{0\preceq M\preceq I}\tfrac12\{
\operatorname{Tr}[(I-M)\rho^{\otimes N}]
+\operatorname{Tr}[M\bar\rho^{\otimes N}]\}\\
&=\tfrac12(1-\tfrac12\|\rho^{\otimes N}-\bar\rho^{\otimes N}\|_1),\\
P_e^*(N)&\le g_N,\qquad
\lim_{N\to\infty}-N^{-1}\log P_e^*(N)
=\lim_{N\to\infty}-N^{-1}\log g_N=\xi_Q.
\tag{509.2}
\end{aligned}
$$

Proof. Diagonalize $\rho=\sum_i p_i|u_i\rangle\langle u_i|$ and put
$W_{ij}=|\langle u_i,\bar u_j\rangle|^2$. This is symmetric and
bistochastic, so
$F_\theta=\sum_{ij}W_{ij}p_i^{1-\theta}p_j^\theta=F_{1-\theta}$.
For faithful states this positive exponential sum is log convex; reflection
symmetry puts its minimum at $1/2$. The spectral sum with support
conventions gives the same result for singular states, or one can take
interior limits. Tensor powers multiply the overlap, proving the exact
formula for $g_N$. The variational trace-norm formula is the equal-prior
binary testing formula. The finite-copy Chernoff inequality and the
asymptotic optimal-error theorem [QCB] give the bound and first limit in
(509.2); the second follows directly from $g_N=Q^N/2$.

For real $\rho$, $Q=1$, $P_e^*=1/2$ and $\xi_Q=0$; orthogonal conjugate
supports have $Q=0$, perfect finite-copy discrimination and exponent
$+\infty$. Generally $g_N$ is a bound, not the exact finite-copy error,
and $F_{1/2}$ is not squared Uhlmann fidelity. At general $s$ the gap is
$KF_\theta^N/8$ with rate $-\log F_\theta\le\xi_Q$; equality of the
optimal rate is asserted at $s=2$. In §507's even construction the $s=2$
gap is $F_{1/2}^N$, twice the one-flag gap. This tests the original pair,
not distinguishability of the encoded real state. $\square$

The symmetric-overlap midpoint method already appears in Theory III §99.2,
and a physical phase-conjugate collective-testing exponent in VI §435
at the inherited Theory pin. The additional connection here is its exact
identification with this flag tax. [QCB] is K. M. R. Audenaert et al.,
*The Quantum Chernoff Bound*, Physical Review Letters **98**, 160501 (2007),
[doi:10.1103/PhysRevLett.98.160501](https://doi.org/10.1103/PhysRevLett.98.160501),
[arXiv:quant-ph/0610027](https://arxiv.org/abs/quant-ph/0610027),
Eqs. (1)–(2), Theorem 1 and Eq. (4). Those external results supply the
finite-copy bound and asymptotic optimal-error exponent.

## 510. Approved scope, maintainable replay and remaining obligations

Sections 501–504 retain the supplied base mathematical text. Section 502's
sharp fixed-active-copy tax and no-dilution result remain true. They do
not make its strengthened corrected one-copy estimate necessary for the
full real class: §506 proves that the ordinary dimension-unrestricted
real sign suffices. Section 507 separately retains all CAR signs for even
inputs. Section 508 transfers positive-input norm bounds directly at the
same time, including boundary times. Section 504's exact failure of
conjugation averaging remains a positive-deficit obstruction, not a Wu
counterexample or a claim that global minimizers must be nonreal.

The mathematical inputs are the supplied sibling `wu-sign/proof.txt`,
`wu-tensor-realification-reduction.txt`, `wu-car-even-realification.txt`
and `wu-direct-norm-realification.txt`. The editorial base is
`wu-realification-prep`, with the further exposition supplied by
`wu-tensor-realification-prep/theory-supplement.txt`. The independent
`wu-realification-audit` approves §§502–504;
`wu-tensor-realification-audit` approves the tensor reduction and Chernoff
scope; `wu-car-norm-audit` approves the even CAR and same-time norm results,
including the precise invariant algebra and direct even-gap proof used
above. Each terminal verdict is APPROVE. These are distinct review tasks;
model-family diversity is not asserted. The present publication agent
integrated the approved work and reran the retained programs; it supplied
no further independent referee verdict. Production used the runner's
`consensus-rnd:sshx` implementation attempt
`rh-dec12-wu-realification-publication-01a1da1d/attempt-1`, applying the
repository's writing and intake skills. Existing authorship and licensing
are retained; no personal identity for a sibling author is invented.

The portable source packet is `replay/wu-realification/`. Run
`python3 -B replay/wu-realification/verify.py` from the repository, with
NumPy, SciPy and SymPy installed. It runs the unchanged 195-check exact
author program, the independent 1,239-check exact verifier, 36 faithful
and nine singular tensor/clock diagnostics, and the four direct CAR/norm
fixtures, including all 340 Pauli words through four CAR modes and the
$4S$ versus $6S$ boundary. It also checks exact binomial binary-testing
fixtures for $\rho=(I+(3/5)Y)/2$, whose $Q=4/5$; at one copy the actual
error is $1/5$ while $g_1=2/5$. Input hashes, reviewer scope, original Wu
source receipts and portable-program adaptations are in `provenance.json`.
Replay writes no repository products. Exact finite identities and floating
physical semigroup diagnostics support the displayed proofs; sampling
proves no continuum or all-dimension quantifier.

Wu's original arbitrary-mode, arbitrary-sign, arbitrary-field-cap and
all-real-$s>1$ inequality remains open here: the full real-input premise
has not been proved. Nor have its equality theory, general full-matrix
stationary/Hessian sign, unrestricted four-root two-CAR case or unrestricted
Conjecture 3.14 been settled. Evenness and enlarged sizes are substantive
hypotheses. The results are `repo-derived` ordinary mathematics, with the
external results and antecedents credited above. No worldwide priority,
Lean/kernel acceptance or frozen coverage is claimed. The native intake
locates exact claims; it does not formally prove them. Requests #1256
retains its original target and remains open.

## 追加锚（本行以下为增补区）

## 511. Real-to-even all-CAR lift: scope, sources and native normalization

This batch appends to §§501–510 at Theory commit `cfe7c178694016d48d41ba83ce53f87604cfae83` (accepted #1280), preserving all preceding bytes and claims. Sections 512–514 give a sharp real-to-even lift with actual terminal CAR modes; §515 retains its exact semigroup damping; §516 records the extensive correction for arbitrary CAR copies; §§517–519 give a faithful real density-parity-pinching obstruction for every real $s\in[3,4]$; §520 records provenance, replay and the remaining original positivity obligation. These results do not assert Wu's sign.

The antecedents retain their authorship: §§501–502 supply the physical normalization and conjugation-flag cost; §506's independent active copies have positive cross-signs; §§507–508 retain all CAR signs on the specified even algebra and transfer its norms at the same time. Continuation X §§497–500 supplies native real-power curvature and the faithful full-matrix minimum problem. Continuation IX §474 and XI (502.9) supply the Hermitian tracial CAR gap one. *Wu all-real repeated-middle and four-root thickening* §§2–7 supplies existing analytic spectral sectors; *Wu cubic rank-two and unequal temperatures* §34 and Continuation IV §§196–210 supply parity orientation and last-mode orbit results, without a density-pinching minimum theorem. Continuation V §§299–302 supplies all-real cold-compact positivity, without removing the parity-breaking qualification. The original model, coefficient, known one-mode/tracial/crossing results and sharp clock belong to Jinsong Wu, [arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686), Conjecture 3.14, Remark 3.15 and (3.54)–(3.55).

Use ordinary trace and natural logarithms. For $m$ original CAR modes put

$$
\begin{aligned}
e&=|0\rangle\langle1|,\quad Z=\operatorname{diag}(1,-1),\quad \Pi=Z^{\otimes m},\\
J_j&=Z^{\otimes(j-1)}\otimes e\otimes I^{\otimes(m-j)},\quad z_j=e^{\beta_j},\\
D&=\bigotimes_j\frac{\operatorname{diag}(1,z_j)}{1+z_j},\quad
K_V(A)=\tfrac12\{V^*V,A\}-V^*AV,\\
\mathcal L&=\sum_j\frac{2}{1+z_j}(K_{J_j}+z_jK_{J_j^*}).
\tag{511.1}
\end{aligned}
$$

Throughout $0\le\beta_j\le\beta<\infty$, $s>1$, $\theta=1/s$, $a=1-\theta$, $K=s^2/(s-1)=1/(a\theta)$ and

$$
\alpha=A_s(\beta)=K\frac{\sinh(\beta\theta/2)\sinh(\beta a/2)}{\beta\sinh(\beta/2)},\qquad A_s(0)=\tfrac12.
\tag{511.2}
$$

Every trace-one $\rho\succeq0$ is the native density for $X=D^{-1/(2s)}\rho^\theta D^{-1/(2s)}$. This input is positive invertible and real exactly when $\rho$ is faithful and real. Write

$$
\begin{aligned}
E_j(\rho)&=\frac{K}{2(1+z_j)}\bigl\{z_j\operatorname{Tr}(\rho J_jJ_j^*)+\operatorname{Tr}(\rho J_j^*J_j)\\
&\hspace{13mm}-z_j^a\operatorname{Tr}(\rho^aJ_j\rho^\theta J_j^*)-z_j^\theta\operatorname{Tr}(\rho^\theta J_j\rho^aJ_j^*)\bigr\},\\
\Phi_s(\rho)&=\sum_jE_j(\rho)-\alpha D_{\rm rel}(\rho\Vert D).
\tag{511.3}
\end{aligned}
$$

This is exactly the normalized homogeneous deficit of Wu (3.54), including both entropy subtractions, not a surrogate energy or rate. All added flag fields below are zero, which is within Wu's allowed interval and changes neither the original cap nor $\alpha$.

## 512. The terminal tracial homomorphic encoding

Take any $n\ge1$ terminal tracial CAR flags, $k=2^n$, total flag parity $\Pi_F$ and forward jumps $F_\ell$. All old/new and new/new exchange signs are $-1$. The actual enlarged jumps and reference are

$$
J_j\otimes I_k,\qquad R_\ell=\Pi\otimes F_\ell,\qquad D_{\rm ext}=D\otimes I_k/k.
\tag{512.1}
$$

Choose any self-adjoint involution $Q$ on the flags with $\Pi_FQ\Pi_F=-Q$. Then $\operatorname{Tr}Q=0$, with both spectral projections of rank $k/2$. For any active matrix set

$$
A_\pm=\tfrac12(A\pm\Pi A\Pi),\quad
\iota_Q(A)=A_+\otimes I_k+A_-\otimes Q,\quad
\Omega_Q(\rho)=\iota_Q(\rho)/k.
\tag{512.2}
$$

**theorem 512.1 (Positive real-even homomorphic lift and entropy identity).** For every finite original system, every $n,Q$ specified above and every density $\rho$, the map $\iota_Q$ is an injective unital $*$-homomorphism with $\operatorname{Tr}\iota_Q(A)=k\operatorname{Tr}A$. The density $\Omega_Q(\rho)$ is positive, total-parity even and faithful exactly when $\rho$ is faithful. It is real when $\rho,Q$ are real; $n=1$, $Q=X=e+e^*$ suffices. Each eigenvalue of $\rho/k$ occurs $k$ times, and

$$
D_{\rm rel}(\Omega_Q(\rho)\Vert D_{\rm ext})=D_{\rm rel}(\rho\Vert D).
\tag{512.3}
$$

Its physical positive input is exactly $\iota_Q(X)$, with no scalar factor.

Proof. The parity product rule and $Q^2=I$ prove multiplicativity in (512.2), and the adjoint rule is immediate. In the $Q=+1$ block the map is $A$, and in the $Q=-1$ block it is $\Pi A\Pi$, each repeated $k/2$ times. This proves injectivity, the trace rule, positivity, powers, spectrum and faithfulness. Oddness of $Q$ proves invariance under $\Pi\otimes\Pi_F$. Since $D$ is even, $\iota_Q(D)=D\otimes I_k$. The two $-\log k$ shifts in the density and reference logarithms cancel, proving (512.3), also for singular densities by continuity. In the physical input, $\Omega^\theta$ contributes $k^{-\theta}$ and the inverse Gibbs factors each contribute $k^{\theta/2}$, so their scalars cancel. $\square$

## 513. Exact all-CAR flag cost

Put $\mathcal L_F=\sum_\ell(K_{F_\ell}+K_{F_\ell^*})$, $B_F(Q)=\operatorname{Tr}(Q\mathcal L_F(Q))$ and

$$
f=F^{\rm par}_\theta(\rho)=\operatorname{Tr}(\rho^a\Pi\rho^\theta\Pi).
\tag{513.1}
$$

**theorem 513.1 (Native deficit identity for every allowed flag involution).** For every density and all parameters in §§511–512, with all physical CAR signs retained,

$$
\Phi_{{\rm ext},s}(\Omega_Q(\rho))
=\Phi_s(\rho)+\frac K8\left(2n-\frac{B_F(Q)}k\right)(1-f).
\tag{513.2}
$$

Moreover $0\le f\le1$, and $f=1$ if and only if $[\rho,\Pi]=0$. These identities hold for every real $s>1$, including singular densities by continuity.

Proof. Since $\iota_Q(J_j)=J_j\otimes Q$, the physical active jump $J_j\otimes I_k$ differs by the commuting involution $I\otimes Q$ in the embedded commutant. The pure terms and both mixed traces for every active jump are therefore unchanged after division by $k$. The entropy is unchanged by (512.3).

For flags put $A=\rho^a$, $B=\rho^\theta$, $u=\operatorname{Tr}(A_+B_+)$ and $v=\operatorname{Tr}(A_-B_-)$. Cross-parity traces vanish; $AB=\rho$ gives $u+v=1$, and $u-v=f$, hence $v=(1-f)/2$. Literal multiplication using the actual $R_\ell=\Pi\otimes F_\ell$ gives

$$
\operatorname{Tr}(\Omega^aR_\ell\Omega^\theta R_\ell^*)
=\frac u2-\frac vk t_\ell,\qquad
t_\ell=\operatorname{Tr}(QF_\ell QF_\ell^*).
\tag{513.3}
$$

The other mixed trace has the same value because exchanging $a,\theta$ leaves $u,v$ unchanged. The number $t_\ell$ is real: it is the trace of the two Hermitian matrices $Q$ and $F_\ell QF_\ell^*$. Both pure flag occupations are $1/2$. Its energy is therefore $Kv(1+2t_\ell/k)/4$. Directly from the Lindblad definition and $Q^2=I$,

$$
B_F(Q)=nk-2\sum_\ell t_\ell.
\tag{513.4}
$$

Summation proves (513.2), including every prefix parity in (512.1).

The positive-product trace gives $f\ge0$, and Schatten Hölder gives $f\le1$. To verify equality also on the boundary, diagonalize $\rho$: the matrix of squared moduli of $\Pi$ is symmetric and bistochastic. Symmetrized weighted Young inequalities show that equality requires every nonzero overlap entry to join equal eigenvalues, including zero eigenvalues. This is exactly $\rho=\Pi\rho\Pi$. The converse is immediate. All formulas extend continuously to zero eigenvalues. $\square$

## 514. Sharp flag-independent floor in the stated homomorphic class

**theorem 514.1 (Exact optimal parity tax, not a universal no-go).** Over exactly the terminal tracial homomorphic encodings (512.1)–(512.2), allowing every $n\ge1$ and every odd self-adjoint involution $Q$,

$$
2n-B_F(Q)/k\ge1.
\tag{514.1}
$$

Equality is attained for every $n$ by the real $Q=X\otimes I^{\otimes(n-1)}$. Thus the exact minimum additional deficit for any fixed original $\rho$ is

$$
\operatorname{Tax}^{\rm par}_s(\rho)
=\frac{s^2}{8(s-1)}\left[1-\operatorname{Tr}(\rho^{1-1/s}\Pi\rho^{1/s}\Pi)\right].
\tag{514.2}
$$

It is strictly positive exactly when $\rho$ breaks parity. More tracial flags cannot lower this coefficient in this encoding class; no lower bound for unrelated embeddings or collective reductions is asserted.

Proof. Put $R=i\Pi_FQ$. Oddness of $Q$ makes $R$ a traceless Hermitian involution. CAR anticommutation with $\Pi_F$ gives $\operatorname{Tr}(RF_\ell RF_\ell^*)=-t_\ell$, and (513.4) implies

$$
B_F(R)=2nk-B_F(Q).
\tag{514.3}
$$

The inherited Hermitian tracial CAR gap one (IX Theorem 474.4; XI (502.9)) yields $B_F(R)\ge\operatorname{Tr}R^2=k$, proving (514.1). For $Q=X$ on the first flag, its first generator contribution to $B_F(Q)$ is $k$ and each of the other $n-1$ forward CAR jumps contributes $2k$. Hence $B_F(Q)=(2n-1)k$, attaining equality with real $Q$. Equations (513.2) and (513.1)'s equality case prove (514.2). $\square$

For any fixed original system, compactness and the one-flag real lift give the exact corrected minimum identity

$$
\min_{\substack{\rho\ {
m real}\\\rho\succeq0,\ \operatorname{Tr}\rho=1}}\Phi_s(\rho)
=\min_{\substack{\rho\ {
m real}\\\rho\succeq0,\ \operatorname{Tr}\rho=1}}
\left[\Phi_{{\rm ext},s}(\Omega_X(\rho))-\operatorname{Tax}^{\rm par}_s(\rho)\right].
\tag{514.4}
$$

Nonnegativity merely on real-even densities would give only $\Phi_s(\rho)\ge-\operatorname{Tax}^{\rm par}_s(\rho)$ through this construction. Removing that explicit debt is a missing estimate. The optimum in (514.1) does not rule out a different argument or negate §507.

## 515. Exact semigroup identity and the original clock

**theorem 515.1 (The lift retains parity damping at rate one).** For one terminal flag $Q=X$, on the entire embedded matrix algebra,

$$
\begin{aligned}
\mathcal L_{\rm ext}(\iota_X(A))&=\iota_X(\mathcal L(A)+A_-),\\
e^{-t\mathcal L_{\rm ext}}\iota_X(A)&=\iota_X(T_t\mathcal R_t(A)),\qquad T_t=e^{-t\mathcal L},\\
\mathcal R_t(A)&=A_++e^{-t}A_-\\
&=\tfrac12(1+e^{-t})A+\tfrac12(1-e^{-t})\Pi A\Pi.
\tag{515.1}
\end{aligned}
$$

For every finite $q\ge1$ and every matrix $A$,

$$
N_{q,D_{\rm ext}}(\iota_X(A))=N_{q,D}(A),\qquad
N_{q,D}(A)=\|D^{1/(2q)}AD^{1/(2q)}\|_q.
\tag{515.2}
$$

Thus a real-even norm estimate on the enlarged system at time $t$ implies exactly $N_{r,D}(T_t\mathcal R_t(A))\le N_{p,D}(A)$ through this lift. It does not license omission of $\mathcal R_t$.

Proof. Multiply by the actual flag jump $\Pi\otimes e$. Its generator contribution is zero on $A_+\otimes I$ and equals $A_-\otimes X$ on the odd part; its two jump-contraction terms vanish on that part. The active contribution intertwines as in §513, and $\mathcal L$ preserves parity. Exponentiating these commuting actions proves (515.1). The map $\mathcal R_t$ is positive and unital, being the displayed convex combination. The two weighted blocks are unitarily equivalent and $D_{\rm ext}$ supplies the factor $1/k$ in their Schatten $q$-th powers, proving (515.2). Taking tensor roots of a per-copy lift retains $\mathcal R_t$ on every copy, so this extra damping persists. $\square$

The original physical clock remains

$$
\begin{aligned}
B_q(\beta)&=\frac{\sinh((1-1/q)\beta/2)}{\sinh(\beta/(2q))},\qquad B_q(0)=q-1,\\
t_*(p,r,\beta)&=\tfrac12\log\frac{B_r(\beta)}{B_p(\beta)}.
\tag{515.3}
\end{aligned}
$$

The identities hold at this exact $t$, as at any $t\ge0$, with the original generator rates. Neither another time nor a same-time unrestricted CAR transfer with the damping deleted is asserted.

## 516. The extensive correction for original all-CAR tensor copies

**theorem 516.1 (A final flag does not remove preceding-copy parity factors).** Place $N\ge1$ copies of the original CAR list in order, keep all cross-copy signs $-1$, and take the real product density $\rho^{\otimes N}$. Put $f=F^{\rm par}_\theta(\rho)$ and

$$
M_s(\rho)=\sum_j\frac K{2(1+z_j)}\left\{
 z_j^a\operatorname{Tr}(\rho^aJ_j\rho^\theta J_j^*)+
 z_j^\theta\operatorname{Tr}(\rho^\theta J_j\rho^aJ_j^*)\right\}\ge0.
\tag{516.1}
$$

For the actual $N$-copy native deficit,

$$
\Phi_{s,N}(\rho^{\otimes N})
=N\Phi_s(\rho)+M_s(\rho)\sum_{q=1}^N(1-f^{q-1}).
\tag{516.2}
$$

If $f<1$, the sum is $N-(1-f^N)/(1-f)$. It is extensive, with $M_s(\rho)>0$ for faithful $\rho$ in a nonempty original CAR system. If $f=1$, the correction vanishes, recovering the even-copy case of §507. A final one-flag lift of the entire product adds exactly $K(1-f^N)/8$ but leaves (516.2)'s extensive term.

Proof. The actual jump in copy $q$ has preceding prefix $\Pi^{\otimes(q-1)}$. Each preceding spectator mixed trace equals $f$, for either mixed-power ordering, whereas every pure spectator trace is one. Subsequent spectator traces are also one. Thus the mixed energy in copy $q$ is multiplied by $f^{q-1}$. Relative entropy is additive, proving (516.2). The geometric sum gives the displayed expression for $f<1$. For faithful $\rho$, each nonzero physical jump has strictly positive mixed trace, hence $M_s>0$. Tensor factorization of the total parity overlap gives $f^N$, so §514 supplies the final cost. $\square$

Consequently division by $N$ after this construction does not infer $\Phi_s(\rho)\ge0$ from an even-input premise alone. This is the precise failed factorization behind simply reusing §506's independent-copy limit in an all-CAR list. It does not exclude other collective CAR states or prove that all possible CAR amplification fails. No positive cross-sign is inserted.

## 517. A faithful real four-root witness in the original two-CAR system

Return to two original CAR modes with no flags, original fields $(\beta_w,\beta_c)=(3\log2,12\log2)$ and cap $\beta=12\log2$. In the occupation order $00,01,10,11$ put

$$
\begin{aligned}
J_w&=e\otimes I=E_{02}+E_{13},\quad J_c=Z\otimes e=E_{01}-E_{23},\\
z_w&=8,\quad z_c=4096,\quad D=\operatorname{diag}(1,4096,8,32768)/36873,\\
\Pi&=Z\otimes Z,\quad X=e+e^*,\\
H&=I\otimes X+\tfrac3{20}X\otimes I+\tfrac15Z\otimes X,\qquad
\rho(t)=I_4/4+tH.
\tag{517.1}
\end{aligned}
$$

**theorem 517.1 (Uniform real density-parity-pinching obstruction).** For every real $s\in[3,4]$ and every $0<|t|\le1/100$, the matrix $\rho(t)$ is real symmetric, faithful, has four distinct eigenvalues and commutes with neither $D$ nor $\Pi$. Its density parity pinch is $I_4/4$, and

$$
\Phi_s\!\left(\tfrac12(\rho(t)+\Pi\rho(t)\Pi)\right)
>\Phi_s(\rho(t))+\tfrac12t^2.
\tag{517.2}
$$

Moreover $\Phi_3(\rho(t))>21/50$. Thus both deficits at $s=3$ are positive. No unitary commuting with $\Pi$, in particular no physical occupation-phase symmetry, can make $\rho(t)$ parity even. This is an obstruction to density parity pinching as a general deficit-minimizing reduction, not a counterexample to Wu.

Proof of the structural assertions. Put $U=I\otimes X$ and $V=(3/5)X\otimes I+(4/5)Z\otimes X$. These are commuting involutions with trace zero and $\operatorname{Tr}(UV)=0$, and $H=U+V/4$. The rational rank-one projections $(I+\varepsilon U)(I+\eta V)/4$, for $\varepsilon,\eta\in\{\pm1\}$, give the four simple eigenvalues $b_i=5/4,-5/4,3/4,-3/4$. Hence the masses $p_i=1/4+tb_i$ lie in $[19/80,21/80]$ and are distinct for nonzero $t$. The matrix $H$ is parity odd, so its pinch is zero. The 01 and 23 coherences connect unequal Gibbs masses and opposite parity sectors. A $\Pi$-commuting unitary preserves whether the parity commutator vanishes.

Literal signed multiplication gives

$$
\operatorname{Tr}H^2=\tfrac{17}4,\qquad
\|[H,J_w]\|_{\rm HS}^2=\tfrac{41}{100},\qquad
\|[H,J_c]\|_{\rm HS}^2=\tfrac{217}{50}.
\tag{517.3}
$$

In particular the $(3/20)X\otimes I$ term contributes $8(3/20)^2=9/50$ to the cold commutator norm and would contribute zero for $I\otimes e$. The cold minus sign in (517.1) is retained throughout. This state also has warm coherences: the warm Bloch component is along $X$, while the nonzero warm/cold correlation is along $Z\otimes X$, so no common warm basis makes the density block diagonal at nonzero $t$. Sections 518–519 complete the proof of the two deficit assertions. $\square$

## 518. Analytic curvature bound for every real exponent in the band

**lemma 518.1 (Exact real-power curvature and a strict uniform upper bound).** For the family (517.1), every real $s\in[3,4]$ and $|t|\le1/100$,

$$
\Phi_s''(t)<-\frac{30523688719}{14753194575}<-1.
\tag{518.1}
$$

Consequently (517.2) holds for both signs of $t$ throughout the stated interval.

Proof. In the fixed $H$ eigenframe write $f_i=b_i/p_i$, $w^j_{i\ell}=|(W^*J_jW)_{i\ell}|^2$, where $W$ diagonalizes $H$, and $p_0=1/4$. Differentiate the native formula (511.3), rather than infer real-exponent behavior from cubic values:

$$
\begin{aligned}
\Phi_s''(t)&=\sum_{j,i,\ell}\frac{w^j_{i\ell}}{2(1+z_j)}
\left[z_j^ap_i^ap_\ell^\theta+z_j^\theta p_i^\theta p_\ell^a\right](f_i-f_\ell)^2
-\alpha\sum_i\frac{b_i^2}{p_i},\\
f_i-f_\ell&=\frac{p_0(b_i-b_\ell)}{p_ip_\ell},\\
\Phi_s''(0)&=4\left[\sum_j h_j(s)\|[H,J_j]\|_{\rm HS}^2-\alpha\operatorname{Tr}H^2\right],\\
h_j(s)&=\frac{z_j^\theta+z_j^a}{2(1+z_j)}.
\tag{518.2}
\end{aligned}
$$

Indeed $(p_i^ap_\ell^\theta)''=-a\theta p_i^ap_\ell^\theta(f_i-f_\ell)^2$, and $Ka\theta=1$; pure energy and Gibbs terms are affine. This is the native curvature method of (504.4), here on a wholly real parity-breaking direction with different invariants.

For the entire real band, convexity and symmetry in $\theta\in[1/4,1/3]$ give

$$
h_w<\tfrac{136}{375},\qquad h_c\le\tfrac{260}{4097},\qquad
\tfrac14<\alpha\le\tfrac12.
\tag{518.3}
$$

The maxima of $h_w,h_c$ occur at $\theta=1/4$. The warm estimate uses $2^{1/4}<6/5$ and the cold one uses $4096^{1/4}=8$. For the coefficient lower bound, set

$$
g(v)=\tfrac\beta2\coth(\beta v/2)-1/v,\quad
g'(v)=1/v^2-(\beta/2)^2\operatorname{csch}^2(\beta v/2)>0.
$$

Then $d(\log\alpha)/ds=[g(a)-g(\theta)]/s^2\ge0$ for $s\ge2$, and $\alpha_3=255/(1456\log2)>1/4$, using $\log2<7/10$. For the upper bound,

$$
\alpha^{-1}=(\beta/K)[\coth(\beta\theta/2)+\coth(\beta a/2)]\ge2
$$

by $\coth u\ge1/u$. These are real-parameter inequalities, not sampled-exponent observations.

On the whole $t$ interval $p_i/p_0\in[19/20,21/20]$. After the second identity of (518.2) is substituted, each nonnegative energy-curvature cell is a constant times $p_0^2p_i^{a-2}p_\ell^{\theta-2}(b_i-b_\ell)^2$, or the exchanged expression. Both mass exponents are negative and sum to $-3$, so its ratio to the zero-time cell is at most $(20/19)^3$. Bound the negative entropy curvature above using $p_i\le21/80$ and $\alpha>1/4$. With

$$
A=\tfrac{41}{100}\tfrac{136}{375}+\tfrac{217}{50}\tfrac{260}{4097}
=\tfrac{16289968}{38409375},
$$

one obtains

$$
\Phi_s''(t)<4\left[(20/19)^3A-\tfrac{17}{16}\tfrac{20}{21}\right]
=-\tfrac{30523688719}{14753194575}<-1.
\tag{518.4}
$$

Conjugation by $\Pi$ negates both physical jumps without changing their Lindblad terms, so the actual functional is parity invariant. It follows that $\Phi_s(\rho(t))$ is even in $t$ and has zero derivative at zero. Integrating the strict bound twice proves (517.2) for positive and negative $t$. $\square$

## 519. Positive original native deficit at the cubic endpoint

**lemma 519.1 (The obstruction has positive deficits, not a negative Wu input).** With all original fields and signs in (517.1),

$$
\tfrac{43}{100}<\Phi_3(I_4/4)<\tfrac9{20},\qquad
\Phi_3(\rho(t))>\tfrac{16323}{38000}>\tfrac{21}{50}
\quad(0<|t|\le1/100).
\tag{519.1}
$$

Proof. Direct evaluation of the native energy and relative entropy gives

$$
E_3(I_4/4)=\tfrac94(1-\tfrac13-\tfrac{136}{4097}),\qquad
D_{\rm rel}(I_4/4\Vert D)=\log36873-\tfrac{19}2\log2.
\tag{519.2}
$$

Here $E_3$ denotes the sum of the two mode energies. The exact logarithm enclosure in §520's replay proves the first enclosure in (519.1), with $\alpha_3=255/(1456\log2)$. The energy curvature in (518.2) is nonnegative. The bounds $\alpha\le1/2$ and $p_i\ge19/80$ imply $\Phi_s''(t)\ge-170/19$. Integration from the zero derivative at zero therefore yields

$$
\Phi_3(\rho(t))\ge\Phi_3(I_4/4)-\tfrac{85}{19}t^2
>\tfrac{43}{100}-\tfrac{17}{38000}
=\tfrac{16323}{38000}>\tfrac{21}{50}.
\tag{519.3}
$$

This completes the deficit claims of Theorem 517.1. $\square$

For each $s,t$ the native real positive input is $D^{-1/(2s)}\rho(t)^{1/s}D^{-1/(2s)}$. It varies with $s$ exactly as the density parametrization requires. The obstruction concerns pinching the full native density minimization variable $\rho$, not pinching the unweighted input $X$. No comparison with a pinch of $X$ is silently substituted.

## 520. Approved scope, portable exact replay and remaining original positivity conjecture

The new `repo-derived` ordinary mathematical statements relative to the pinned antecedents are the real-to-even all-CAR homomorphic cost and its flag-independent optimum, the exact original semigroup parity damping, the extensive all-CAR copy correction, and the real faithful four-root density-pinching obstruction on a full real exponent band. Section 504's nonreal conjugation-averaging obstruction supplies a method, not this parity assertion; §507 starts with even inputs and does not already contain this unrestricted lift. The preceding sections retain their original domains and hypotheses. The external Wu model and inherited tracial gap remain credited to their sources; no external priority search or worldwide novelty claim is made.

Production and review are the supplied research siblings `wu/proof.txt` and `wu/audit.txt` dated 12 December 2026. The proof SHA-256 is `fbfe5c6cd628e78e408e2b5db5f163cd95fc4497a3fddcb4f9ef6791f6d415d3`; the independent terminal verdict is APPROVE, covering both theorems and all original equations (1)–(19), including the copy correction, with no mathematical repair required. The author and independent audit were distinct runner tasks; model-family diversity is not asserted. The audit reran the exact author replay and a separate checker importing no proposal code. The publication agent applies the repository writing/intake skills, integrates those arguments into §§511–520 and reruns both retained exact programs; this is not a third independent referee verdict. Existing authorship and source licensing are retained; no personal author identity is invented. There is no new consultation, delegation, Lean invocation or official-acceptance claim.

The compact portable packet is `replay/wu-parity-lift/`. From the repository run `python3 -B replay/wu-parity-lift/replay.py` and `python3 -B replay/wu-parity-lift/audit-independent.py`; both use only the Python standard library. The first program is the unchanged audited author replay, SHA-256 `76823058dc12686f2a9cab8a5b3aedd5b95d501836217b41f4ca1d1b93ba5471`. Its saved `replay-output.json` matches the author and audit receipts. Its reference to `proof.txt` denotes the mathematical arguments republished in §§511–519, rather than a runtime dependency. It checks CAR signs and total parity, the homomorphism, active-energy preservation, sharp and strict flag costs at 12 exact integer-exponent fixtures, generator intertwining, direct Gibbs-conjugated native Lindblad energy readbacks, the two-copy correction, signed witness invariants and exact curvature arithmetic. Rational cube-root bisection and atanh-logarithm intervals certify the native cubic deficit values. Every acceptance comparison uses exact fractions; decimal displays are diagnostic only.

The independent checker retains all mathematical checks unchanged; only its final research-directory file-hash print loop is removed for portability, with those input hashes retained in the packet provenance. It verifies generator intertwining on all 16 real matrix units; native Gibbs-conjugated normalization, active energy and sharp/strict taxes at noninteger $s=5/2$ for three encodings; the two-copy correction at $s=5/2$; the real witness's rational spectral projections and signed norms; and the tracial/odd spectral bounds for all 84 Pauli words through three flags. These are supporting finite exact checks, not proofs of continuum or all-dimension quantifiers; the analytic proofs above establish those quantifiers. The packet provenance records exact program, proof, audit, output and pinned-source hashes. Programs create no repository products.

**Remaining original positivity conjecture.** No negative native input has been found. The assertion still required is $\Phi_s(\rho)\ge0$ for every finite original mode count, every permitted original sign pattern, every $0\le\beta_j\le\beta<\infty$, every real $s>1$ and every trace-one positive density, equivalently Wu's original normalized positive-input inequality, with the original coefficient and clock. The real-input premise identified in §§506–508 has not been proved. Theorem 514.1 only optimizes the stated homomorphic class, and (514.4) needs its explicit debt removed; a real-even sign theorem alone or a parity-pinch step with the wrong inequality direction would leave the unrestricted real all-CAR problem open. Neither unrestricted real four-root sign, the entire two-CAR cubic cold/warm gap, general full-matrix stationary/Hessian sign, arbitrary-sign all-mode positivity, equality theory nor Conjecture 3.14 is resolved here. Different even reductions or collective arguments remain possible. Native intake identifies exact theorem atoms but supplies no Lean/kernel proof, frozen coverage or official acceptance. Requests #1256 retains the original conjecture and its original physical quantifiers.

## 追加锚（本行以下为增补区）

## 521. Original signed Wu model and the real-exponent warm-classical sector

This append follows §§501–520 without changing their bytes or claims. Jinsong Wu, [arXiv:2610.33686v1](https://arxiv.org/html/2610.33686v1), Theorem 3.1, Conjecture 3.14, Remark 3.15 and (3.54)–(3.55), supplies the original model, coefficient, one-qubit sign and conjecture. The claims below are repo-derived relative to the pinned antecedents, with no exhaustive literature-priority assertion. The full argument and exact rational evidence are preserved in [the portable packet](../../../../replay/wu-warm-real-band/proof.txt).

Use ordinary trace, natural logarithms, occupation order $00,01,10,11$, and $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$. Retain the literal two-CAR jumps, including the cold sign and both orientations:

$$
J_w=e\otimes I=E_{02}+E_{13},\quad J_c=Z\otimes e=E_{01}-E_{23},\quad
z_j=e^{\beta_j},\quad d_j=\operatorname{diag}(1,z_j)/(1+z_j),\quad D=d_w\otimes d_c.
$$

For $s>1$ put $\theta=1/s$, $a=1-\theta$, $K=(a\theta)^{-1}$ and

$$
\alpha=A_s(\beta_c)=\frac{K\sinh(\beta_c\theta/2)\sinh(\beta_ca/2)}{\beta_c\sinh(\beta_c/2)},\qquad
\Phi_s(\rho)=E_w(\rho)+E_c(\rho)-\alpha D_{\rm rel}(\rho\Vert D),
$$

$$
E_j(\rho)=\frac{K}{2(1+z_j)}\left[z_j\operatorname{Tr}(\rho J_jJ_j^*)+\operatorname{Tr}(\rho J_j^*J_j)
-z_j^a\operatorname{Tr}(\rho^aJ_j\rho^\theta J_j^*)-z_j^\theta\operatorname{Tr}(\rho^\theta J_j\rho^aJ_j^*)\right].
$$

This is the native normalization of §§501, 511, not a replacement functional. In fact, with $G=D^{\theta/2}$, $X=D^{-\theta/2}\rho^\theta D^{-\theta/2}$, $M=GXG$, $T=\operatorname{Tr}M^s$ and

$$
\mathcal K_V(X)=\{V^*V,X\}/2-V^*XV,\qquad
\mathcal L=\sum_{j=w,c}\frac{2(\mathcal K_{J_j}+z_j\mathcal K_{J_j^*})}{1+z_j},
$$

its original homogeneous deficit is

$$
\frac K4\operatorname{Tr}(M^{s-1}G\mathcal L(X)G)
-\alpha\left[\operatorname{Tr}(M^s\log M^s)-T\log T-\operatorname{Tr}(M^s\log D)\right].
$$

For $T=1$ this equals $\Phi_s(\rho)$; in general it is $T\Phi_s(M^s/T)$. Both entropy subtractions are present. Faithful densities correspond to positive invertible inputs; singular densities are included only by continuous extension, with $0\log0=0$. Exchange of $a,\theta$ gives $\Phi_s=\Phi_{s/(s-1)}$ with the corresponding original input.

**theorem 521.1 (Complete warm-classical real-exponent sector).** Fix $\beta_w=3\log2$ and any finite $\beta_c\ge12\log2$, with the actual cap $\beta_c$ in $\alpha$. For every real $s\in[25/17,25/8]$, every $U\in U(2)$, arbitrary independent cold qubit densities $\sigma_0,\sigma_1$, and every $t\in[0,1/2]$, put $b=1-t$, $p=|U_{01}|^2=|U_{10}|^2$ and

$$
\rho=(U\otimes I)\operatorname{diag}(t\sigma_0,b\sigma_1)(U^*\otimes I).
$$

Then $\Phi_s(\rho)\ge0$, with equality exactly at $\rho=D$. All ranks, arbitrary conditional spectra, independent complex conditional frames and arbitrary common complex warm bases are allowed; no repeated-middle restriction applies. Uniformly over all these choices, if $t\ge1/8$ then $\Phi_s(\rho)>1/100000$. If $t\le1/8$, then

$$
\Phi_s(\rho)\ge H_s+\frac{211}{1500\log2}D_{\rm bin}(t\Vert1/9)+\frac{57}{1000000}p,
\qquad H_s\ge0,
$$

where $H_s$ is defined in §522. Both estimates apply at $t=1/8$. No infinite-field or zero-temperature limit is taken.

Proof. Sections 522–524 establish the statement directly for $s\in[2,25/8]$ and hence, by conjugate symmetry, on the whole closed band. The proof does not interpolate the old cubic Young bound. $\square$

## 522. Exact common rotation and the improved cold loss

**lemma 522.1 (Real-power identity and uniform loss).** Set $\tau=U\operatorname{diag}(t,b)U^*$, $\delta_j(S)=E_j^{(1)}(S)-\alpha D_{\rm rel}(S\Vert d_j)$ and

$$
G_w=E_w(\rho)-E_w^{(1)}(\tau),\qquad H_s=G_w+t\delta_c(\sigma_0)+b\delta_c(\sigma_1).
$$

Then $H_s\ge0$ and, with $k=4p(1-p)$,

$$
\Phi_s(\rho)=H_s+\delta_w(\tau)+kR_c,
$$

$$
R_c=\frac K{2(1+z_c)}\left[
 z_c^a(t^aA_0-b^aA_1)(t^\theta D_0-b^\theta D_1)
+z_c^\theta(t^\theta C_0-b^\theta C_1)(t^aB_0-b^aB_1)\right],
$$

where $A_i=(\sigma_i^a)_{00}$, $B_i=(\sigma_i^a)_{11}$, $C_i=(\sigma_i^\theta)_{00}$ and $D_i=(\sigma_i^\theta)_{11}$. For $\theta\in[8/25,1/2]$,

$$
R_c\ge-\mu(s,z_c)t^\theta(1-t)^{1-\theta},\quad
\mu(s,z)=\frac{K(z^a+z^\theta)}{2(1+z)}<\frac{337}{2000},\quad
 t^\theta(1-t)^{1-\theta}\le V(t):=t^{8/25}(1-t)^{17/25}.
$$

Proof. Direct-sum entropy gives

$$
D_{\rm rel}(\rho\Vert D)=D_{\rm rel}(\tau\Vert d_w)+\sum_i t_iD_{\rm rel}(\sigma_i\Vert d_c),\qquad
D_{\rm rel}(\tau\Vert d_w)=D_{\rm bin}(t\Vert1/9)+(3\log2)(1-2t)p.
$$

Each warm mixed qubit term acquires a factor $\operatorname{Tr}(\sigma_i^a\sigma_j^\theta)\in[0,1]$ by positivity and Schatten Hölder. Its coefficient is negative, while the pure term depends only on $\tau$; thus $G_w\ge0$. Wu's sharp one-qubit theorem and coefficient order give $\delta_c\ge0$ and

$$
\delta_w(\tau)\ge[A_s(\beta_w)-A_s(\beta_c)]D_{\rm rel}(\tau\Vert d_w).
$$

The squared entries of $U^*ZU$ are $1-k$ on the diagonal and $k$ off it. Substitution of $\operatorname{Tr}(\sigma_i^a e\sigma_j^\theta e^*)=A_iD_j$ gives the displayed identity, retaining the actual signed cold jump. The affine term is unchanged because the cold marginal is unchanged. This derives the identity for every real exponent directly, extending IV.246.1's cubic identity.

All $A_i,B_i,C_i,D_i$ lie in $[0,1]$. The first pair of factors lies in $[-b^a,t^a]\times[-b^\theta,t^\theta]$, whose product is bounded below by $-t^\theta b^a$; the other pair has the same bound. At $t=1/2$ the bound is sharp for every finite cold field and every real $s>1$: take $\sigma_0=|1\rangle\langle1|$, $\sigma_1=|0\rangle\langle0|$, giving both products $-1/2$. It improves IV.246.2's high-mass cubic loss.

For $z\ge4096$ and $r\in[8/25,17/25]$, $z^r/(1+z)$ decreases, since its derivative has sign $r-(1-r)z<0$. Also $K$ and $z^\theta+z^{1-\theta}$ increase as $s$ runs from $2$ to $25/8$. Thus with $K_*=625/136$, $U_*=4096^{17/25}+4096^{8/25}$, one has $\mu\le K_*U_*/(2\cdot4097)<337/2000$. The last inequality is certified in §524. $\square$

## 523. Warm surplus and the full scalar interval

**lemma 523.1 (Uniform surplus and scalar completion).** On the entire physical and exponent range of Theorem 521.1, with $c_0=211/(1500\log2)$, $\kappa_0=211/500$ and $\mu_0=337/2000$,

$$
\Phi_s(\rho)\ge H_s+c_0D_{\rm bin}(t\Vert1/9)+\kappa_0(1-2t)p-4\mu_0V(t)p(1-p).
$$

Proof. It suffices to work with $s\ge2$. The identity

$$
A_s(\beta)^{-1}=\frac\beta K[\coth(\beta\theta/2)+\coth(\beta a/2)]
$$

and increase of $x\coth x$ imply decrease in $\beta$ and $A_s\le1/2$. For fixed $\beta>0$, define $g(v)=(\beta/2)\coth(\beta v/2)-1/v$. Then $g'(v)=1/v^2-(\beta/2)^2\operatorname{csch}^2(\beta v/2)>0$, and $d\log A_s/ds=[g(a)-g(\theta)]/s^2\ge0$. This is the coefficient monotonicity used in XI.518. Consequently

$$
3\log2[A_s(\beta_w)-A_s(\beta_c)]\ge\kappa_*=
\frac{2(\sqrt8-1)}{\sqrt8+1}-\frac{K_*(4097-U_*)}{8\cdot4095}>\kappa_0.
$$

Here the exact identity $\beta A_s(\beta)=K(z+1-z^a-z^\theta)/(2(z-1))$ proves the formula. Combining §522 gives the claimed bound.

For $t\le1/8$, $V$ increases and $V(1/8)<939/2000$. Hence

$$
\kappa_0(1-2t)-4\mu_0V(t)\ge\frac34\frac{211}{500}-4\frac{337}{2000}\frac{939}{2000}=\frac{57}{1000000}.
$$

Drop the nonnegative quadratic term in $p$ to obtain Theorem 521.1's low-mass estimate. For $t\in[1/8,1/2]$, set $A=\kappa_0(1-2t)$, $M=\mu_0V(t)>0$. Completing the square over the full interval gives

$$
\min_{0\le p\le1}\{Ap-4Mp(1-p)\}=-\frac{\max(0,4M-A)^2}{16M}.
$$

When $4M>A$ the vertex lies in $[0,1/2]$. Section 524 proves on the whole closed interval, without an unverified optimizer,

$$
c_0D_{\rm bin}(t\Vert1/9)-\frac{\max(0,4M-A)^2}{16M}>1/100000.
$$

If equality $\Phi_s=0$ holds, the high-mass bound excludes $t\ge1/8$, and the low-mass bound forces $t=1/9$, $p=0$, $H_s=0$. Both weights are positive, so both cold one-qubit deficits vanish. The inherited sharp equality case gives $\sigma_0=\sigma_1=d_c$, hence $\rho=D$; conversely $D$ has zero energy and entropy deficit. Conjugate symmetry completes the band. $\square$

## 524. Independently reproducible rational continuum certificate

The packet's `replay.py` uses only standard-library fractions and integer arithmetic. For the constant comparisons put $r_l=1028113826656066/10^{15}$, $r_h=1028113826656067/10^{15}$, $s_l=2828427124746190/10^{15}$ and $s_h=2828427124746191/10^{15}$. Integer powers verify $r_l^{25}<2<r_h^{25}$ and $s_l^2<8<s_h^2$. Set $U_l=256r_l^4+8r_l^{21}$ and $U_h=256r_h^4+8r_h^{21}$. Exact rational comparisons give

$$
\frac{2(s_l-1)}{s_l+1}-\frac{K_*(4097-U_l)}{8\cdot4095}>\frac{211}{500},\qquad
\frac{K_*U_h}{2\cdot4097}<\frac{337}{2000},\qquad
(1/8)^8(7/8)^{17}<(939/2000)^{25}.
$$

For $1\le x\le2$, $q=(x-1)/(x+1)$, use

$$
L(x)=2\sum_{j=0}^{39}\frac{q^{2j+1}}{2j+1},\qquad
U(x)=L(x)+\frac{2q^{81}}{81(1-q^2)},\qquad L(x)\le\log x\le U(x).
$$

For $x<1$ invert and negate; for $x>2$ reduce by powers of two and add the corresponding brackets at two. These positive-series bounds work at every rational argument used here. On a closed rational interval $[l,h]\subset[1/8,1/2]$, put

$$
\begin{aligned}
B_l&=lL(9l)+(1-l)L(9(1-l)/8),& C_l&=211B_l/(1500U(2)),\\
t_*&=\min(\max(8/25,l),h),& M_h&=(337/2000)v_h,\\
A_h&=(211/500)(1-2h),& F(l,h)&=C_l-\max(0,4M_h-A_h)^2/(16M_h).
\end{aligned}
$$

Here $v_h$ is the upper dyadic bracket, denominator $2^{64}$, of $(t_*^8(1-t_*)^{17})^{1/25}$; integer bisection verifies both 25th-power bounds. The maximum of $V$ is at $8/25$. Also $D_{\rm bin}(t\Vert1/9)$ increases above $1/9$, and the loss increases with $M$ and decreases with $A\ge0$. Thus, requiring $B_l>0$, $M_h>0$, $A_h\ge0$, $F(l,h)>1/100000$ certifies the entire interval.

Start with $[1/8,1/2]$ and bisect exact midpoints whenever a leaf fails, with permitted depth below 22. The exact run terminates at 90 accepted closed leaves, maximum depth 8. The saved receipt lists them all; replay verifies the first and last endpoints and every exact adjacency. There is no uncovered boundary or sampled-exponent inference. This finite certificate proves the continuum inequality in §523.

## 525. An explicit coherent full real four-spectrum ball

For $a^2+b^2=c^2$ let $R(a,b;c)=c^{-1}\left(\begin{smallmatrix}a&-b\\b&a\end{smallmatrix}\right)$. Define

$$
U=V_0=R(9999,200;10001),\quad V_1=R(2499,100;2501),\quad
W=(U\otimes I)\operatorname{diag}(V_0,V_1),\quad
\rho_*=W\operatorname{diag}(1,1024,32,7776)W^T/8833.
$$

Its warm-classical parameters are $t=1025/8833$, $b=7808/8833$, $p=40000/100020001$,
$\sigma_0=V_0\operatorname{diag}(1,1024)V_0^T/1025$ and $\sigma_1=V_1\operatorname{diag}(32,7776)V_1^T/7808$. Here $1/9<t<1/8$, and the same rational logarithm brackets certify

$$
c_0D_{\rm bin}(1025/8833\Vert1/9)+(57/1000000)p>1/100000.
$$

Thus Theorem 521.1 gives this strict lower bound at the center uniformly over the real band and the whole stated finite cold half-line. For the following ball fix the cold field at its original value.

**theorem 525.1 (Full real four-spectrum positive ball).** At $\beta_w=3\log2$, $\beta_c=12\log2$, every real trace-one symmetric $4\times4$ matrix satisfying

$$
\|\rho-\rho_*\|_{\rm op}\le10^{-11}
$$

is faithful with four distinct eigenvalues and satisfies $\Phi_s(\rho)>1/200000$ for every real $s\in[25/17,25/8]$. In particular the result contains an open ball in the full real trace-one symmetric space; it does not require a warm-classical decomposition.

Proof. The center's least eigenvalue and smallest gap are $1/8833$ and $31/8833$. Weyl's inequality preserves positivity and simple spectrum in the closed ball. On the whole line segment the least eigenvalue is at least $m=1/17666$, and the operator norm is at most one. The positive resolvent formula for $0<r<1$ gives

$$
A^r=\frac{\sin\pi r}{\pi}\int_0^\infty u^{r-1}A(A+u)^{-1}\,du,\qquad
\|A^r-B^r\|_{\rm op}\le rm^{r-1}\|A-B\|_{\rm op}\le m^{-1}\|A-B\|_{\rm op}.
$$

Differentiate along the positive segment; the resolvent norm bound integrates to the scalar derivative at $m$. No commutation assumption is needed. Write $\delta=\|\rho-\rho_*\|_{\rm op}$. Each jump has rank two and norm one. Its pure trace braces change by at most $2(1+z_j)\delta$. Changing the powers one at a time bounds each mixed trace by $4\delta/m$. Young's inequality $z^a+z^\theta\le z+1$ bounds each energy change by $K(1+2/m)\delta$.

Since $|\log\lambda|\le\log17666<10$, trace differentiation bounds the entropy change by $44\delta$. The exact Gibbs matrix is $D=\operatorname{diag}(1,4096,8,32768)/36873$ and $\|\log D\|_{\rm op}=\log36873<11$, so the Gibbs term changes by at most $44\delta$. The rational series checks these logarithm bounds. Since $\alpha\le1/2$ and $K\le625/136<5$ on the entire conjugate band,

$$
|\Phi_s(\rho)-\Phi_s(\rho_*)|\le[2K(1+35332)+44]\delta<400000\delta.
$$

Consequently $\Phi_s(\rho)>10^{-5}-400000\cdot10^{-11}=6\cdot10^{-6}>1/200000$, uniformly on the entire band. $\square$

**proposition 525.2 (Explicit coherent state outside every warm-classical basis).** With $X=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ and $\varepsilon=1/(2\cdot10^{11})$, the state

$$
\rho_\varepsilon=\rho_*+\varepsilon(UXU^T\otimes Z)
$$

lies in Theorem 525.1's ball and has positive warm discord and nonzero occupation-parity commutator.

Proof. The perturbation is traceless and has norm $\varepsilon$. In the warm $U$ basis its off-diagonal cold block is $\varepsilon Z$. Since $\operatorname{Tr}Z=0$, its warm marginal stays $U\operatorname{diag}(t,b)U^T$, with $t\ne b$, and

$$
\|[\rho_\varepsilon,(\operatorname{Tr}_c\rho_\varepsilon)\otimes I]\|_{\rm HS}^2=4\varepsilon^2(b-t)^2>0.
$$

Every warm-classical density commutes with its warm marginal tensored with $I$, so no warm basis removes this coherence. The exact matrix checker verifies this equality and nonzero occupation-parity commutators for both the center and perturbation. $\square$

## 526. Antecedents, exact native receipts and remaining scope

The pinned source revision is `27670b791901b9399bd7304529419775ffc4e8d9`. XI.501 and XI.511 supply the exact native density normalization and signed jumps; IV.246.1 supplies the earlier cubic common-warm-rotation identity and entropy split, IV.246.2 the older loss bound, and IV.247.1 the full cubic warm-classical theorem. The all-real repeated-middle volume, Lemmas 3.1 and 11.1, supplies coefficient order and the sharp one-qubit inequality including equality; Wu v1 Theorem 3.1 is the original one-qubit source. XI.518 supplies coefficient monotonicity, rederived here. The new cases relative to those inputs are the stated noninteger real band for all warm-classical spectra and finite cold fields at least $12\log2$, and the explicit full-dimensional real ball at the fixed original fields. Existing cubic results, and their conjugate $s=3/2$ cases under the inherited symmetry, are antecedents, not newly claimed results. Other pinned antecedents include III.154–155 and IX.472 (cold-qubit classical comparisons), IV.209–210 (assigned block spectra), V.299–302 (sufficiently-cold compact sectors), VI.403 and X.489–490 (other cubic neighborhoods), VIII.467 (small warm fields), and the all-real volume’s repeated-middle, four-root thickening, exceptional-orbit and Gibbs-ray local sectors, especially 4.4, 6.1, 7.1–7.2, 11.2–12.3 and 15.1–16.1. Full-matrix neighborhoods and four-root positive states already exist there. No first-existence claim is made for such states, and some points of the present band or ball may overlap earlier sufficient sectors; no disjointness from their union is asserted.

With Python 3.12 or newer, run `python3.12 -B replay/wu-warm-real-band/replay.py` and `python3.12 -B replay/wu-warm-real-band/audit-portable.py` from the repository. The standard-library-only packet preserves the original proof, checker, exact output, source-read hashes, terminal independent audit and its essential exact evidence. The checker regenerates the 90-leaf continuum certificate and all constant and ball comparisons. At $s=5/2$, putting $Q=W\operatorname{diag}(1,4,2,6)W^T$ gives $\rho_*=Q^5/8833$, so both mixed trace orientations are rational traces of $Q^3,J,Q^2,J^*$ divided by 8833. Direct signed matrix multiplication checks the cold rotation identity in both orientations and all CAR anticommutators.

The checker also applies the actual homogeneous Lindblad operator to the Gibbs-unsandwiched input at $M=Q^2$ in $\mathbb Q[r]/(r^5-2)$, $r=2^{1/5}$. The common scalar in $D^{1/5}=36873^{-1/5}\operatorname{diag}(1,r^{12},r^3,r^{15})$ cancels in the sandwich. Equality of the normalized energy with the density formula is checked coefficient by coefficient. Fifth-root bisection and rational logarithm brackets independently certify $\Phi_{5/2}(\rho_*)>1/1000$ (diagnostic value about $0.0031873458971266354$). The actual empty occupations are about $q_c=0.00518392525716$, $w=0.116349219681$; they are diagonal occupations, not marginal eigenvalues. Acceptance predicates use no floating point. These exact finite checks support the analytic proofs; they alone do not replace continuum quantifiers.

The independent audit gives APPROVE for these static quantified sectors, with no mathematical repair required. Its boundary wording clarification is incorporated: both bounds apply at $t=1/8$, without asserting equality of their numerical right-hand sides. Its time-scope and precedence qualifications are incorporated above and below. The full verdict and exact byte hashes are recorded in the portable provenance before remote publication. Preparation is a source-publication task; no Lean/kernel proof, frozen declaration or official mathematical acceptance is asserted. Existing authorship and source licensing remain intact; no personal author identity or external priority is invented.

The unrestricted real four-spectrum sign, the rest of the cubic cold/warm gap, arbitrary full real densities outside these sectors, arbitrary sign patterns and mode counts, and Wu's full Conjecture 3.14 remain open. XI.511–520's parity-pinch and all-CAR amplification obstructions remain in force; no pinching minimizer or removal of the parity tax is claimed. These are static instances of Wu (3.54). The symbol $t$ is a warm block mass; elapsed time is $u$ in the unchanged semigroup $e^{-u\mathcal L}$. Neither sector is proved invariant along an exponent-changing semigroup trajectory, so integrating the static result does not supply a sharp-time norm theorem. Backward signed-Wick coordinates require simultaneous conjugation of input and jumps by $C=\operatorname{diag}(1,1,1,-1)$, never deletion of a CAR sign at a fixed state. Requests #1256 retains the original physical quantifiers and conjecture; the publication supplement identifies only the new native theorem atoms.

## 追加锚（本行以下为增补区）

## 527. Literal signed deficit and a centered coherence debit

This batch appends after #1290's §§521–526 without changing their statements. The source comparison is Theory `c5a957637755ccb5119337671879ac03efc33e2c`. The original problem is Jinsong Wu, arXiv:2610.33686v1, Conjecture 3.14 and Remark 3.15, equations (3.54)–(3.55). We prove static sectors on $I=[25/17,25/8]$: an anisotropic complex tube, a relative-coherence budget with arbitrarily signed spectators, and an unrestricted positive coherence fiber for a specified strong warm anchor and warm-parity signs.

Use ordinary trace, natural logarithms, occupation order, $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$. For symmetric signs $\epsilon_{ij}\in\{-1,+1\}$ and finite $0\le\beta_j\le B$, the actual signed generator and reference are

$$
\begin{gathered}
J_j=\left(\prod_{i<j:\epsilon_{ij}=-1}Z_i\right)e_j,\quad
z_j=e^{\beta_j},\quad d_j=\operatorname{diag}(1,z_j)/(1+z_j),\quad D=\bigotimes_jd_j,\\
K_V(X)=\{V^*V,X\}/2-V^*XV,\qquad
\mathcal L=\sum_j\frac{2}{1+z_j}(K_{J_j}+z_jK_{J_j^*}).
\end{gathered}
$$

For $s>1$ put $\theta=1/s$, $a=1-\theta$, $K=1/(a\theta)$, and

$$
\begin{gathered}
\alpha=A_s(B)=\frac{K\sinh(B\theta/2)\sinh(Ba/2)}{B\sinh(B/2)},\quad A_s(0)=1/2,\\
E_j(\rho)=\frac K{2(1+z_j)}\left\{
z_j\operatorname{Tr}(\rho J_jJ_j^*)+\operatorname{Tr}(\rho J_j^*J_j)
-z_j^a\operatorname{Tr}(\rho^aJ_j\rho^\theta J_j^*)
-z_j^\theta\operatorname{Tr}(\rho^\theta J_j\rho^aJ_j^*)\right\},\\
E(\rho)=\sum_jE_j(\rho),\qquad\Phi_s(\rho)=E(\rho)-\alpha D_{\rm rel}(\rho\Vert D).
\end{gathered}
$$

This is the literal native normalization of XI §§501 and 511. If $G=D^{\theta/2}$, $M=GXG$, $T=\operatorname{Tr}M^s$, then the original homogeneous deficit is

$$
\frac K4\operatorname{Tr}(M^{s-1}G\mathcal L(X)G)
-\alpha[\operatorname{Tr}(M^s\log M^s)-T\log T-\operatorname{Tr}(M^s\log D)]
=T\Phi_s(M^s/T).
$$

For every faithful density below the actual positive invertible input is $X=D^{-1/(2s)}\rho^{1/s}D^{-1/(2s)}$, with $T=1$. Both entropy subtractions and the actual field cap remain. The two active CAR jumps are literally $e\otimes I=E_{02}+E_{13}$ and $Z\otimes e=E_{01}-E_{23}$.

**lemma 527.1 (energy convexity with its entropy debit).** Each $E_j$ is convex, invariant under occupation complex conjugation, and invariant under unitaries commuting with $D$ that conjugate every physical jump to a phase multiple of itself. If $\Sigma>0$, $H=\rho-\Sigma$, $E(\rho)\ge E(\Sigma)$ and $\operatorname{Tr}H\log\Sigma=\operatorname{Tr}H\log D=0$, then

$$
\begin{gathered}
\Phi_s(\rho)\ge\Phi_s(\Sigma)-\alpha D_{\rm rel}(\rho\Vert\Sigma)
\ge\Phi_s(\Sigma)-\alpha\log(1+\chi^2),\\
\chi^2=\operatorname{Tr}(H\Sigma^{-1}H)
=\operatorname{Tr}(\Sigma C^2)\le\|C\|_{\rm op}^2,\quad
C=\Sigma^{-1/2}H\Sigma^{-1/2},\quad0<\alpha\le1/2.
\end{gathered}
$$

The hypotheses hold (i) for $\Sigma=(\rho+\bar\rho)/2$ when faithful, or (ii) for $\Sigma=\mathcal P\rho$ when faithful, where $\mathcal P$ is occupation dephasing of any subset of modes.

Proof. Lieb joint concavity of $\operatorname{Tr}(A^rCB^{1-r}C^*)$, $0<r<1$, makes each negatively weighted mixed trace in $E_j$ convex upon setting $A=B=\rho$; the pure traces are affine. All jumps and $D$ are real; the mixed traces are real nonnegative. Cyclicity proves phase covariance. For (i), convexity applies to the ordinary real-linear average; no complex CP map is claimed for conjugation. Imaginary Hermitian $H$ pairs to zero with real symmetric logarithms. For (ii), each dephasing $Z$ conjugation changes every actual signed jump only by a sign, and both logarithms belong to the fixed block algebra. In either case the entropy difference is exactly $D_{\rm rel}(\rho\Vert D)-D_{\rm rel}(\Sigma\Vert D)=D_{\rm rel}(\rho\Vert\Sigma)$.

To bound this debit, diagonalize $\rho=\sum_ip_i|u_i\rangle\langle u_i|$, $\Sigma=\sum_jq_j|v_j\rangle\langle v_j|$. Scalar Jensen with weights $p_i|\langle u_i,v_j\rangle|^2$ gives $D_{\rm rel}(\rho\Vert\Sigma)\le\log\operatorname{Tr}(\rho^2\Sigma^{-1})=\log(1+\chi^2)$. Zero $p_i$ follow by continuity. Substitution of $H=\Sigma^{1/2}C\Sigma^{1/2}$ gives the stated norm bound. Finally $\alpha^{-1}=(B/K)[\coth(B\theta/2)+\coth(Ba/2)]\ge2$, using $\coth x\ge1/x$; at $B=0$ use the limit. $\square$

## 528. A complex four-spectrum tube at the exact center

For $u^2+v^2=w^2$ set $R(u,v;w)=w^{-1}\left(\begin{smallmatrix}u&-v\\v&u\end{smallmatrix}\right)$. Use #1290's exact center

$$
U=V_0=R(9999,200;10001),\quad V_1=R(2499,100;2501),\quad
W=(U\otimes I)\operatorname{diag}(V_0,V_1),\quad
\rho_*=W\operatorname{diag}(1,1024,32,7776)W^T/8833.
$$

**theorem 528.1 (anisotropic complex tube).** Fix actual fields $(3\log2,12\log2)$ and the two CAR jumps. Every Hermitian trace-one $\rho=R+H$, with $R$ real symmetric, $H$ imaginary Hermitian, and

$$
\delta=\|R-\rho_*\|_{\rm op}\le10^{-11},\qquad
\eta=\|H\|_{\rm op}\le1/200000,
$$

is faithful with four distinct eigenvalues and, for every real $s\in I$, satisfies

$$
\Phi_s(\rho)>\frac1{100000}-400000\delta-20000\eta^2
\ge\frac{11}{2000000}>\frac1{200000}.
$$

Proof. XI §§521 and 525 give $\Phi_s(\rho_*)>1/100000$ uniformly on $I$, minimum eigenvalue $1/8833$, minimum gap $31/8833$, and the real-ball Lipschitz constant below $400000$. Weyl gives $\lambda_{\min}(R)>1/10000$ and $\lambda_{\min}(\rho)>1/10000-1/200000>0$; $31/8833>2(10^{-11}+1/200000)$ preserves all gaps. Since $R=(\rho+\bar\rho)/2$, Lemma 527.1 gives $\chi^2=\operatorname{Tr}(HR^{-1}H)\le10000\operatorname{Tr}H^2\le40000\eta^2$. Use $\log(1+x)\le x$ and $\alpha\le1/2$. Exact rational subtraction gives the displayed $11/2000000$. $\square$

The interior is open in all 15 real trace-one Hermitian directions (9 real symmetric, 6 imaginary). The imaginary width is 500000 times the inherited real radius; this is an anisotropic tube. For an explicit nonrephasable correlated member take $\rho_\dagger=\rho_*+i(E_{03}-E_{30})/400000$. Its warm marginal remains $\tau=U\operatorname{diag}(t,b)U^T$, $t=1025/8833$, $b=7808/8833$. Writing $p=40000/100020001$ and $\varepsilon=1/400000$ gives

$$
[\rho_\dagger,\tau\otimes I]_{03}=i\varepsilon(b-t)(1-2p)\ne0,\quad
\operatorname{Im}[(\rho_\dagger)_{01}(\rho_\dagger)_{13}(\rho_\dagger)_{30}]
=-\varepsilon(\rho_*)_{01}(\rho_*)_{13}\ne0.
$$

The first excludes every warm-classical basis; the second is invariant under diagonal unitary rephasing and excludes a real matrix under any such rephasing. It is not a claim about arbitrary unitary diagonalization.

## 529. Relative coherence with arbitrary signed spectators

Put any faithful active density $\sigma_A$ before $k\ge1$ spectators, with original active reference $D_A$ and cap $B$. Every spectator field $\beta_r\in[0,B]$, cross sign and internal spectator sign is arbitrary. Set $D_S=\bigotimes_rd_r$, $\Sigma=\sigma_A\otimes D_S$. Its literal spectator jump is $J_r=P_r\otimes F_r$, where $P_r=\prod_{i\ {
m active}:\epsilon_{ir}=-1}Z_i$, and $F_r$ contains exactly its earlier spectator parity string and $e_r$. Active jumps are $J_i^A\otimes I$.

**lemma 529.1 (signed product baseline at every real exponent).** For every $s>1$,

$$
\Phi_{{\rm full},s}(\Sigma)=\Phi_{A,s}(\sigma_A)+\sum_rq_r,\quad
q_r=K\frac{z_r}{(1+z_r)^2}(1-f_r)\ge0,\quad
f_r=\operatorname{Tr}(\sigma_A^aP_r\sigma_A^\theta P_r)\in[0,1].
$$

Proof. Active traces factor with $\operatorname{Tr}D_S=1$; relative entropy is $D_{\rm rel}(\sigma_A\Vert D_A)$. Earlier spectator Gibbs parity strings commute with Gibbs powers and square to $I$. Both active mixed overlaps equal $f_r$ by cyclicity; positivity and Schatten Hölder place it in $[0,1]$. The pure spectator braces are $2z_r/(1+z_r)$; before their $z$ weights the mixed traces are $f_rz_r^\theta/(1+z_r)$ and $f_rz_r^a/(1+z_r)$. Substitution proves the identity. In particular the all-CAR active parity is retained, not replaced by $I$. This extends VI §400's cubic signed calculation. $\square$

**theorem 529.2 (dimension-independent relative allowance).** For every faithful density with spectator occupation dephasing $\mathcal P_S\rho=\Sigma$,

$$
\Phi_{{\rm full},s}(\rho)\ge\Phi_{A,s}(\sigma_A)+\sum_rq_r
-\alpha\log(1+\chi^2),\quad
\chi^2=\operatorname{Tr}[(\rho-\Sigma)\Sigma^{-1}(\rho-\Sigma)].
$$

If $\Phi_{A,s}(\sigma_A)>1/100000$ for all $s\in I$ and $\chi^2\le1/160000$, then uniformly on $I$,

$$
\Phi_{{\rm full},s}(\rho)>11/1600000>1/200000.
$$

A sufficient condition is $\rho=\Sigma^{1/2}(I+C)\Sigma^{1/2}$, $C=C^*$, $\|C\|_{\rm op}\le1/400$, with $\mathcal P_S(\Sigma^{1/2}C\Sigma^{1/2})=0$. This automatically gives faithfulness and trace one.

Proof. Spectator $Z$ conjugations preserve every actual signed jump up to sign. Apply Lemma 527.1(ii) and Lemma 529.1. The debit is at most $\chi^2/2$, and $1/100000-1/320000=11/1600000$. The relative norm implies $\chi^2\le1/160000$. No spectator dimension or Gibbs spectral floor enters. $\square$

For the stated application use active fields $(3\log2,B)$ with any finite $B\ge12\log2$ and either #1290's $\rho_*$ or its warm-classical anchors $(U_0\otimes I)\operatorname{diag}(t\sigma_0,(1-t)\sigma_1)(U_0^*\otimes I)$, $1/8\le t\le1/2$, arbitrary $U_0\in U(2)$ and independent faithful complex cold densities $\sigma_0,\sigma_1$. XI.521.1/525 provide the active strict margin. All cross and internal spectator signs, including all-CAR, are allowed. The fixed dephasing permits all off-diagonal spectator blocks within the relative budget, but fixes their diagonal conditional active state. At cap $12\log2$ one may instead take any Theorem 528.1 anchor; $\chi^2\le1/640000$ (sufficient relative norm $1/800$) gives $\Phi_{{\rm full},s}>27/6400000>1/250000$.

A concrete complex, correlated, nontracial three-CAR-mode input is obtained with $A=W(E_{01}+E_{10})W^T$, $Y=\left(\begin{smallmatrix}0&-i\\i&0\end{smallmatrix}\right)$, $d=\operatorname{diag}(1,4)/5$:

$$
\Omega=\rho_*\otimes d+\frac1{400}\frac{64}{5\cdot8833}A\otimes Y.
$$

The fields are $(3\log2,12\log2,2\log2)$ and jumps $e\otimes I\otimes I$, $Z\otimes e\otimes I$, $Z\otimes Z\otimes e$. Since $\rho_*^{1/2}A\rho_*^{1/2}=32A/8833$ and $d^{1/2}Yd^{1/2}=2Y/5$, its relative perturbation is $C=A\otimes Y/400$. Both perturbation partial traces vanish and both marginal-algebra commutators are nonzero. Its exact $\chi^2=41/56531200<1/160000$. The baseline eigenvalues in units $1/44165$ are $(1,4,1024,4096,32,128,7776,31104)$; perturbation norm $64/(400\cdot44165)$ is below the minimum and half the smallest gap. Weyl proves eight distinct positive eigenvalues, and Theorem 529.2 proves the full-band strict inequality.

## 530. The entire positive coherence fiber of a strong warm anchor

**theorem 530.1 (unrestricted coherence under the actual warm-parity signs).** Fix active fields $\beta_w=3\log2$, $\beta_c=B\ge12\log2$ finite, and their original CAR sign. Set

$$
t=2^{-16},\quad |\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2,\quad
\tau=t|+\rangle\langle+|+(1-t)|-\rangle\langle-|,\quad
\sigma_A=\tau\otimes d_c.
$$

Append any finite $k\ge1$ spectators with arbitrary fields $\beta_r\in[0,B]$. Require $\epsilon_{w,r}=-1$ for **each** spectator. Cold-to-spectator signs and all internal spectator signs are arbitrary, including the full original all-CAR choice. For every positive trace-one $\rho$ satisfying $\mathcal P_S\rho=\sigma_A\otimes D_S$ and every $s\in I$,

$$
\Phi_{{\rm full},s}(\rho)\ge\Phi_{A,s}(\sigma_A)
+A_s(B)(7B/8-5)\sum_r\frac{z_r}{(1+z_r)^2}
\ge\frac{57}{2000000}.
$$

There is no size restriction on its off-diagonal spectator blocks beyond positivity. Faithful $\rho$ gives the original positive invertible input of §527; singular $\rho$ is included only by the continuous extension of this same functional.

Proof. XI.521.1 applies with warm block mass $t\le1/8$, rotation $p=1/2$ and both cold conditionals $d_c$. Its low-mass lower bound gives $\Phi_{A,s}\ge57/(2\cdot10^6)$, since all other terms are nonnegative. Put $\Sigma=\sigma_A\otimes D_S$. Lemma 527.1 yields $\Phi_{{\rm full},s}(\rho)\ge\Phi_{{\rm full},s}(\Sigma)-\alpha D_{\rm rel}(\rho\Vert\Sigma)$. The debit is exactly $S(\Sigma)-S(\rho)$ and is at most $S(D_S)$. Indeed the isometry copying the spectator occupation label into an auxiliary register has old-system marginal $\Sigma$, auxiliary marginal the literal Gibbs occupation distribution, and joint entropy $S(\rho)$. Araki–Lieb gives $S(\Sigma)-S(\rho)\le S(D_S)$, including singular $\rho$.

Every physical active prefix $P_r$ equals $Z_w$ times either $I_c$ or $Z_c$. The cold factor commutes with $d_c$ and contributes one. Warm $Z$ exchanges $|+\rangle,|-\rangle$, so, throughout $I$,

$$
f_r=t^a(1-t)^\theta+(1-t)^at^\theta
\le2t^{8/25}=2^{-103/25}<1/16.
$$

Moreover $K/\alpha=B[\coth(Ba/2)+\coth(B\theta/2)]\ge2B$. With $w_r=z_r/(1+z_r)^2$, Lemma 529.1 gives $q_r/\alpha\ge(15B/8)w_r$. For a spectator field $b=\beta_r$ its Gibbs entropy is $H_r=\log(1+e^{-b})+b/(1+e^b)$. Since $w_r=e^{-b}/(1+e^{-b})^2$,

$$
\frac{\log(1+e^{-b})}{w_r}\le(1+e^{-b})^2\le4,\qquad
\frac{b/(1+e^b)}{w_r}=b(1+e^{-b})\le b+1\le B+1.
$$

Here $\log(1+u)\le u$ and $be^{-b}\le1$. Therefore $S(D_S)=\sum_rH_r\le(B+5)\sum_rw_r$. Paying the **entire** attainable coherence entropy from the actual parity energy leaves $\sum_rq_r-\alpha S(D_S)\ge\alpha(7B/8-5)\sum_rw_r$. Finally $B\ge12\log2\ge6$ (integrate $1/x$ on $[1,2]$), so $7B/8-5\ge1/4>0$. This proves the result with all actual signs intact. $\square$

Theorem 530.1 removes the relative-coherence budget for this particular strong warm anchor and warm-parity class. Theorem 529.2 remains the conclusion for arbitrary cross signs and the other active anchors. Neither fixes arbitrary diagonal correlations outside its stated dephasing fiber.

## 531. Attribution, portable exact replay and remaining scope

The original Wu functional and conjecture are literature-attested in the cited version. Standard inputs are the copying-isometry/Araki–Lieb bound already used in occupation-transfer §41, equation (5), Lieb joint trace concavity (E. H. Lieb, *Adv. Math.* 11 (1973), 267–288, doi:10.1016/0001-8708(73)90011-9), scalar Jensen, conditional-expectation entropy identities, Araki–Lieb, Schatten Hölder and Weyl perturbation bounds. The warm-classical band, center and real-ball estimates are inherited from XI §§521–525 (#1290); the cubic signed product spectator calculation is inherited from VI §400. Other complex neighborhoods and positive four-spectrum sectors already occur in earlier volumes. No first-existence claim or disjointness from their union is made.

The centered complex debit and full-band tube, quantified arbitrary-sign relative spectator allowance and the full-entropy-versus-parity-energy comparison for the strong anchor are repo-derived deductions proved here. The latter inference is attributed to the supplied `unrestricted-spectator-coherence.txt`, verified in the research author's companion proof and independently audited; the publication editor does not claim its authorship. Production used the existing `consensus-rnd:sshx` research seat, supplied companion, independent audit seat (its model identity is not recorded in the supplied audit) and serial publication editor, with no additional Oracle or invented cross-model consensus. The archived terminal audit records its exact scope.

The compact packet `replay/wu-coherence-fiber-527/` preserves the original proof and supplied note, the original author checker and evidence, the inherited #1290 replay receipt, and a portable adaptation of the finite arithmetic. Run `python3.12 -B replay/wu-coherence-fiber-527/replay.py`; it uses standard-library rational arithmetic, writes no files, and checks local provenance hashes before the finite identities. The adaptation changes source-location/provenance plumbing, leaving the mathematical checks intact. The actual replay checks the exact margins, complex triangle and marginal commutator, all eight three-mode sign patterns and dephasing covariance, the noninteger $s=5/2$ signed product-prefix identities, the explicit Gaussian-rational correlated spectator matrix, its unchanged marginals, relative norm and exact chi-square, and the strong anchor's exact constant comparisons. The archived inherited independent replay gives PASS for its 256-cell rational continuum cover and the author's 90-leaf certificate. Finite substitutions support these identities; the proofs above supply all real-exponent and arbitrary-mode quantifiers.

These static sectors do not prove semigroup invariance or a sharp-time norm theorem, do not discard an entropy debit or any CAR parity string, and do not solve arbitrary full densities, arbitrary dephased fibers or Wu's full Conjecture 3.14. The unrestricted coherence theorem retains its explicit warm-parity hypothesis. No Lean/kernel, frozen acceptance or first solution of the original problem is asserted. Existing source authorship and license remain intact; Requests #1256 retains the full original physical quantifiers.

## 追加锚（本行以下为增补区）

## 532. Arbitrary spectator occupations over polarized conditional active states

This continuation of §§527–531 keeps the literal native functional $\Phi_s=E-\alpha D_{\rm rel}(\cdot\Vert D)$, its normalization, cap and every physical parity sign. It extends the fixed Gibbs-dephasing fiber of Theorem 530.1 to arbitrary correlated occupation laws, at the price of stronger conditional warm polarization. Set

$$
I=[25/17,25/8],\quad a=1-1/s,\quad\theta=1/s,\quad K=1/(a\theta),
\qquad t_B=2^{-16}e^{-2B},\quad\alpha=A_s(B).
$$

**theorem 532.1 (arbitrary-occupation coherence fiber).** Fix two active fields $(3\log2,B)$ with any finite $B\ge12\log2$, keeping their original CAR sign. Append any finite collection of spectator modes with fields $\beta_r\in[0,B]$. Every spectator jump contains warm parity $Z_w$; its cold parity and all earlier spectator parity factors are arbitrary, including every actual all-CAR string. Let $\rho$ be any positive trace-one density with spectator occupation dephasing

$$
\mathcal P_S\rho=\Sigma=\sum_xw_x\sigma_x\otimes|x\rangle\langle x|,
\qquad\sum_xw_x=1,\quad w_x\ge0,
$$

where, for every $w_x>0$,

$$
\sigma_x=t_x|+\rangle\langle+|\otimes\kappa_{x,+}
 +(1-t_x)|-\rangle\langle-|\otimes\kappa_{x,-},\qquad 0\le t_x\le t_B.
$$

Here $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$, and the independent $\kappa_{x,\pm}$ are arbitrary complex qubit densities. The probability law $w$ may have arbitrary correlations; all off-diagonal spectator blocks of $\rho$ are unrestricted beyond positivity. Then, simultaneously for every real $s\in I$,

$$
\Phi_{{\rm full},s}(\rho)\ge\frac{57}{2000000}.
$$

Faithful $\rho$ gives the original positive invertible input through §527's literal normalization. Singular densities enter by continuity of that same native functional.

Proof. Lieb joint concavity makes each exact signed energy convex in the density. Occupation dephasing averages phase rotations that preserve every actual jump up to phase, so $E(\rho)\ge E(\Sigma)$. The entropy identity and copying-isometry/Araki–Lieb bound give

$$
\begin{aligned}
D_{\rm rel}(\rho\Vert D)
 &=D_{\rm rel}(\Sigma\Vert D)+S(\Sigma)-S(\rho),\\
S(\Sigma)-S(\rho)&\le H(w),\\
D_{\rm rel}(\rho\Vert D)
 &\le\sum_xw_xD_{\rm rel}(\sigma_x\Vert D_A)
      +\sum_xw_x[-\log d_x^G].
\end{aligned}
$$

Here $d^G$ is the actual spectator product Gibbs law, since $D_{\rm rel}(w\Vert d^G)+H(w)$ is its cross entropy. Active energies split with exactly the same $w_x$ because $a+\theta=1$. XI Theorem 521.1 applies to every positive-weight active conditional with rotation $p=1/2$ and $t_x\le t_B<1/8$, giving deficit at least $57/2000000$. Their weighted active contribution retains that margin. It suffices to pay the full spectator cross entropy from the actual spectator energies.

Fix spectator $r$, write $z=e^{\beta_r}$, and in each context of the other bits let $w_0,w_1$ denote its two masses. Direct substitution into §527's native energy gives this context's contribution

$$
\frac{K}{2(1+z)}\left[z w_0+w_1
 -(z w_0)^a w_1^\theta f_x
 -(z w_0)^\theta w_1^a f'_x\right],
$$

where $f_x=\operatorname{Tr}(\sigma_{x,0}^aP\sigma_{x,1}^\theta P)$, $f'_x=\operatorname{Tr}(\sigma_{x,0}^\theta P\sigma_{x,1}^aP)$ and $P=Z_w\otimes Q_c$, $Q_c\in\{I,Z_c\}$. Earlier spectator parities occur twice and square to one. Zero masses give zero mixed terms. Warm $Z$ exchanges the fixed $X$ eigenvectors. Each overlap therefore splits into two warm terms, such as $t_0^a(1-t_1)^\theta$ and $(1-t_0)^at_1^\theta$. Each cold trace is at most one by Schatten Hölder, even with different complex conditionals and cold parity. Since $\min(a,\theta)\ge8/25$,

$$
0\le f_x,f'_x\le f_*:=2t_B^{8/25}<u/4,\qquad u=e^{-B/2}.
$$

Indeed $f_*=2^{-103/25}e^{-16B/25}$, and $f_*/u<2^{-103/25}<1/4$. Young's inequality bounds the sum of the two bare weighted powers by $z w_0+w_1$. Summing contexts gives, for the marginal probabilities $p_0,p_1$ of this spectator,

$$
E_r(\Sigma)\ge\frac K2(1-f_*)\frac{z p_0+p_1}{1+z}.
$$

The strengthened exact coefficient, convexity of $\coth$ and $a+\theta=1$ yield

$$
\frac{K}{2\alpha}
 =\frac B2\left[\coth(aB/2)+\coth(\theta B/2)\right]
 \ge B\coth(B/4)\ge B(1+2u).
$$

For $g(b)=(1+e^{-b})\log(1+e^b)$, differentiation gives $g'(b)=1-e^{-b}\log(1+e^b)>0$. The Gibbs cross-entropy costs for occupations zero and one, divided respectively by $z/(1+z)$ and $1/(1+z)$, are $g(\beta_r)$ and $g(-\beta_r)$, both at most $g(B)$. Since $B\ge12\log2\ge6$ and $\log(1+x)\le x$,

$$
g(B)\le B+(B+2)e^{-B}\le B(1+u),\qquad
(1+2u)(1-u/4)-(1+u)=u(3/4-u/2)\ge0.
$$

Thus $(K/(2\alpha))(1-f_*)\ge B(1+u)\ge g(B)$, and $E_r(\Sigma)/\alpha$ pays its entire marginal cross entropy

$$
p_0\log(1+z)+p_1\log((1+z)/z).
$$

Cross entropy against a product Gibbs law is the sum of these marginal terms even for correlated $w$. Summing over spectators and adding the weighted active margin proves the result. All arguments extend continuously to zero masses and singular conditional densities. $\square$

## 533. Attribution and limits of the occupation continuation

XI §521.1 supplies the active margin; §§527 and 530 supply the physical dephasing and fixed-fiber antecedents. The copying-isometry entropy estimate is already present in occupation-transfer §41, equation (5). Lieb joint concavity, Schatten Hölder, Young's inequality and scalar convexity are standard inputs. The new repo-derived step uses the exact weighted parity energy and its stronger $\coth$ surplus to pay arbitrary-occupation cross entropy. The supplied research continuation `arbitrary-occupation-fiber.txt` was independently approved without mathematical repair in the kernel-free downstream audit of 12 December 2026. The publication editor preserves the research author's attribution and does not claim this proof as its own.

Production used the existing `consensus-rnd:sshx` research seat, the independent downstream audit (model identity not recorded), and this serial publication editor following the repository writing and scoped-intake skills. The [already-published proof and finite replay](../../../../replay/wu-coherence-fiber-527/) from #1295 preserve the antecedents and are linked rather than duplicated or rerun. Their finite checks are not claimed to certify the arbitrary-mode and real-exponent quantifiers proved above. Existing source authorship and license remain intact.

The arbitrary occupation law, its correlations, conditional cold densities and all physical coherences are allowed within the displayed polarized conditional-active sector. Its $t_B$ decreases with $B$; Theorem 530.1 retains a fixed $t$ for its more restricted Gibbs dephasing. These are static sectors of original Wu (3.54), with the active CAR sign and each required warm parity retained. The full Conjecture 3.14, unrestricted active states, semigroup invariance and a sharp-time norm theorem remain open on Requests #1256. No full solution, first positive sector, Lean/kernel or frozen acceptance is claimed. Earlier sections retain their original scope and bytes.

## 追加锚（本行以下为增补区）

## 534. A single actual marginal gives an all-real sector at every finite cap

This continuation of §§532–533 uses the original signed-spin model of
Jinsong Wu, [arXiv:2610.33686v1][wu], (3.54)–(3.55), with the density
normalization of §§501 and 511. All traces are ordinary and logarithms
are natural. There are finitely many physical qubit modes, ordered with
the distinguished mode $w$ first. For arbitrary symmetric exchange signs,
put

$$
e=|0\rangle\langle1|,\quad Z=I-2e^*e,\quad
J_j=\left(\prod_{i<j:\,\varepsilon_{ij}=-1}Z_i\right)e_j,\quad
z_j=e^{\beta_j},\quad
D=\bigotimes_j d_j,\quad d_j=\frac{\operatorname{diag}(1,z_j)}{1+z_j}.
$$

Fix any finite cap $B\ge0$ and fields $\beta_j\in[0,B]$. For a real
$s>1$, set $\theta=1/s$, $a=1-\theta$, $m=\min(a,\theta)$,
$K=1/(a\theta)$ and $\alpha=A_s(B)$, where the literal Wu coefficient is

$$
A_s(B)=\frac{ss'\sinh(B/(2s))\sinh(B/(2s'))}{B\sinh(B/2)},
\qquad s'=\frac{s}{s-1},\qquad A_s(0)=\frac12.
$$

For an arbitrary complex positive trace-one joint density $\rho$, retain
the exact physical energies

$$
\begin{aligned}
E_j(\rho)=\frac{K}{2(1+z_j)}\bigl\{&
z_j\operatorname{Tr}(\rho J_jJ_j^*)+
\operatorname{Tr}(\rho J_j^*J_j)\\
&-z_j^a\operatorname{Tr}(\rho^aJ_j\rho^\theta J_j^*)
-z_j^\theta\operatorname{Tr}(\rho^\theta J_j\rho^aJ_j^*)\bigr\},\\
\Phi_s(\rho)&=\sum_j E_j(\rho)-\alpha D_{\rm rel}(\rho\Vert D).
\end{aligned}
$$

These definitions include zero eigenvalues by finite-dimensional
continuity at each fixed $s$. Define the cap functions

$$
\begin{gathered}
C(B)=B\coth(B/4)\quad(B>0),\qquad C(0)=4,\\
g(t)=(1+e^{-t})\log(1+e^t),\qquad
\chi(B)=1-\frac{g(B)}{C(B)}.
\end{gathered}
$$

**theorem 534.1 (one-polarized-marginal all-real sector).** Require that
each later physical jump contains $Z_w$, equivalently
$\varepsilon_{w,r}=-1$ for every $r>w$. All signs among the later modes
are arbitrary, so in particular all ordered CAR modes are included. Let
$v$ be any equatorial complex unit vector of the first qubit; thus
$v$ and $Zv$ are orthogonal. Use only the actual marginal
$\rho_w=\operatorname{Tr}_{r>w}\rho$ and its bad mass
$\epsilon=\langle Zv|\rho_w|Zv\rangle$. Then $0<\chi(B)<1$, and the
single condition

$$
\epsilon\le e^{-B}\left(\frac{\chi(B)}4\right)^{C(B)}
\tag{534.1}
$$

implies, simultaneously for every real $s>1$,

$$
\Phi_s(\rho)\ge
\frac{A_s(B)}2\bigl(C(B)-g(B)\bigr)
\sum_{r>w}\frac{z_rp_{r,0}+p_{r,1}}{1+z_r},
\qquad
p_{r,i}=\langle i|\rho_r|i\rangle.
\tag{534.2}
$$

In particular the bound is strictly positive when there is a later mode.
For one specified $s$, condition (534.1) may instead be replaced by
$\epsilon\le e^{-B}(\chi(B)/4)^{1/m}$ whenever that is larger. Both
radii are independent of the number of modes, occupation correlations,
joint coherences and spectral floors. The simultaneous radius is also
independent of $s$. No conditional block commutation, conditional
polarization, second active anchor or Gibbs law for the actual occupation
populations is assumed. With no later mode the inherited one-mode
theorem gives $\Phi_s\ge0$. The proof of the ambient joint-state assertion
is given in §§535–537.

For clarity about the physical quantifiers, put
$M=D^{1/(2s)}XD^{1/(2s)}$, $T=\operatorname{Tr}M^s$ and $\rho=M^s/T$.
The original homogeneous Wu deficit equals $T\Phi_s(\rho)$, including
both $-T\log T$ and $-\operatorname{Tr}(M^s\log D)$ in its entropy.
Conversely every faithful $\rho$ gives the actual positive invertible
input

$$
X_s=D^{-1/(2s)}\rho^{1/s}D^{-1/(2s)},\qquad T=1.
$$

The simultaneous statement fixes the density $\rho$ as $s$ varies; its
physical Gibbs-sandwiched observable $X_s$ varies with $s$. It makes no
trajectory-invariance assertion. The theorem includes $B=0$ and every
positive finite cap, without a radius uniform over unbounded $B$.

## 535. Occupation dephasing and the entire one-mode entropy budget

Proof of Theorem 534.1, first step. Lieb joint concavity of
$\operatorname{Tr}(A^rJB^{1-r}J^*)$, $0<r<1$, makes each exact signed
energy convex. Dephase all modes other than $w$ in their occupation
bases. This averages conjugations by their $Z$ matrices, each of which
preserves every physical jump up to sign. Hence, separately for each $j$,

$$
E_j(\rho)\ge E_j(\Sigma),\qquad
\Sigma=\sum_x M_x\otimes|x\rangle\langle x|,\quad
M_x=w_x\sigma_x,\quad w_x=\operatorname{Tr}M_x,
\quad\rho_w=\sum_xM_x.
$$

When $w_x>0$, $\sigma_x$ is a normalized qubit density. No restriction
is imposed on these conditional states. Write $d_x^G$ for the product
spectator Gibbs law. Relative entropy under this dephasing satisfies

$$
\begin{aligned}
D_{\rm rel}(\rho\Vert D)
 &=D_{\rm rel}(\Sigma\Vert D)+S(\Sigma)-S(\rho),\\
D_{\rm rel}(\Sigma\Vert D)
 &=\sum_xw_xD_{\rm rel}(\sigma_x\Vert d_w)-H(w)
   +\sum_xw_x[-\log d_x^G].
\end{aligned}
$$

The isometry copying the spectator occupation into an auxiliary register
has old-system marginal $\Sigma$ and copied-register marginal
$\operatorname{diag}(w)$. Its off-diagonal entry is
$\operatorname{Tr}(P_x\rho P_y)=0$ for $x\ne y$, by the orthogonal
occupation projections. The joint entropy is $S(\rho)$, so Araki–Lieb
gives $S(\Sigma)-S(\rho)\le H(w)$. Thus

$$
D_{\rm rel}(\rho\Vert D)\le
\sum_xw_xD_{\rm rel}(\sigma_x\Vert d_w)
+\sum_xw_x[-\log d_x^G].
\tag{535.1}
$$

The second term is the actual cross entropy, even when the law $w$ is
arbitrarily correlated. The first jump is $e_w\otimes I$, so homogeneity
$a+\theta=1$ gives $E_w(\Sigma)=\sum_xw_xE_w(\sigma_x)$. Wu v1
Theorem 3.1, with $p=s$ and $h=\beta_w/2$ and the two occupation basis
states interchanged, supplies the qubit inequality with constant
$A_s(\beta_w)$ in precisely this energy normalization; see also
[the all-real source][real], Lemmas 4.3 and 11.1. It applies to arbitrary
complex qubits and, by continuity, to zero ranks and zero field. The
identity

$$
\frac{K}{2A_s(B)}=
\frac B2\left[\coth(aB/2)+\coth(\theta B/2)\right]\quad(B>0)
\tag{535.2}
$$

and the increase of $x\coth x$ show
$A_s(\beta_w)\ge A_s(B)=\alpha$. At zero cap use $K/(2\alpha)=K$.
Nonnegativity of relative entropy shows that the first-mode energies
pay $\alpha$ times the entire first term of (535.1), including conditional
qubits with no polarization. It remains to pay the cross entropy from
the later signed energies.

## 536. Weighted parity overlaps charged only to the actual marginal

Fix a later mode $r$, write $z=z_r$, and group the other spectator
occupations into contexts $x$. Let $M_{x,0},M_{x,1}$ be the two
unnormalized qubit blocks on $w$. Spectator parity signs cancel in each
mixed trace; the retained warm parity is $Z$. Thus the linear braces
sum to $D_r=zp_{r,0}+p_{r,1}\ge1$, and the mixed braces sum exactly to

$$
F_r=\sum_x\left\{
\operatorname{Tr}[(zM_{x,0})^aZM_{x,1}^\theta Z]
+\operatorname{Tr}[(zM_{x,0})^\theta ZM_{x,1}^aZ]\right\},
\qquad E_r(\Sigma)=\frac{K(D_r-F_r)}{2(1+z)}.
\tag{536.1}
$$

Rank-one pinching $\mathcal P$ in the basis $(v,Zv)$, applied to both
positive arguments, increases $\operatorname{Tr}(X^aY^\theta)$ by joint
concavity and simultaneous unitary invariance. Apply this with
$X=zM_{x,0}$ and $Y=ZM_{x,1}Z$. Since $Z$ exchanges the two basis
projections, with

$$
b_{x,i}=\langle Zv|M_{x,i}|Zv\rangle,\qquad
c_{x,i}=\langle v|M_{x,i}|v\rangle,
$$

the first overlap is at most
$(zb_{x,0})^ac_{x,1}^\theta+(zc_{x,0})^ab_{x,1}^\theta$.
The other overlap exchanges $a$ and $\theta$. This pinching bounds
overlaps only; it does not pinch the physical warm density, entropy or
deficit. Put

$$
q=\frac{z\sum_xb_{x,0}+\sum_xb_{x,1}}{D_r}
\le e^B\epsilon.
\tag{536.2}
$$

Indeed $\sum_{x,i}b_{x,i}=\epsilon$, $z\ge1$ and $D_r\ge1$.
Group the scalar mixed terms by the exponent on their bad factor.
The group with exponent $a$ is

$$
\sum_x\left[(zb_{x,0})^ac_{x,1}^\theta
+b_{x,1}^a(zc_{x,0})^\theta\right].
$$

Hölder on these concatenated lists uses total bad mass $qD_r$ and
total good mass $(1-q)D_r$, bounding this group by
$D_rq^a(1-q)^\theta$. The other group gives
$D_rq^\theta(1-q)^a$. Consequently

$$
F_r\le D_rH_m(q),\qquad
H_m(q)=q^m(1-q)^{1-m}+q^{1-m}(1-q)^m.
\tag{536.3}
$$

The aggregation precedes the marginal estimate. A rare conditional
block may lie entirely in the bad line; its conditional polarization is
never assumed small. Zero blocks cause no difficulty, and all
conditional coherences may be complex.

## 537. One exponent-independent radius and the strict scalar cap gap

Continue the proof of Theorem 534.1. Write $C_s(B)=K/(2\alpha)$.
Convexity of $\coth$ and $\coth x\ge1/x$ in (535.2) give

$$
C_s(B)\ge C(B),\qquad C_s(B)\ge K\ge1/m.
\tag{537.1}
$$

At $B=0$, $C_s(0)=K\ge4=C(0)$ gives the same bounds. Positivity of
$g(B)$ is immediate. Its derivative
$g'(t)=1-e^{-t}\log(1+e^t)>0$ proves that it is increasing for real
$t$. To prove the required strict gap, $\log(1+x)\le x$ gives
$g(B)\le B+(B+2)e^{-B}$. On $0<B\le1$ this last expression is at most
$1+3/e<4\le C(B)$, since its derivative is
$1-(B+1)e^{-B}\ge0$. At zero, $g(0)=2\log2<4$. For $B\ge1$ set
$u=e^{-B/2}$; then

$$
g(B)\le B+(B+2)u^2,\qquad
C(B)=B+\frac{2Bu}{1-u},\qquad
(B+2)u(1-u)\le3B/4<2B.
$$

Thus $0<g(B)<C(B)$ and $0<\chi(B)<1$ for every finite cap. Set
$m_0=1/C(B)\le1/4$ and $\delta=(\chi(B)/4)^{C(B)}$. Condition
(534.1) and (536.2) imply $0\le q\le\delta<1$. For $m\ge m_0$,

$$
H_m(q)\le2q^m\le2\delta^{m_0}=\chi(B)/2.
$$

For $0<q<1$, the function of $t$

$$
H_t(q)=(1-q)\exp\left[t\log\frac q{1-q}\right]
+q\exp\left[t\log\frac{1-q}q\right]
$$

is convex and $H_0(q)=1$. Its chord on $[0,m_0]$ gives
$1-H_m(q)\ge(m/m_0)(1-H_{m_0}(q))$ when $0<m<m_0$.
Together with (537.1), the two ranges yield

$$
C_s(B)(1-H_m(q))\ge C(B)(1-\chi(B)/2).
\tag{537.2}
$$

For $q=0$ use $H_m(0)=0$ for each $m>0$ directly. This avoids any
assignment to $0^0$. The chord is the step that keeps one radius as
$s\downarrow1$ or $s\to\infty$. For a specified exponent, the alternative
radius in the theorem gives $H_m(q)\le\chi(B)/2$ directly and again
implies (537.2).

For a field $\beta_r\in[0,B]$, its two cross-entropy costs, divided
respectively by $z_r/(1+z_r)$ and $1/(1+z_r)$, are $g(\beta_r)$ and
$g(-\beta_r)$. Both are at most $g(B)$. The entire spectator cross
entropy in (535.1) is the sum of these actual marginal costs against
the product Gibbs reference, so its mode-$r$ term is at most
$g(B)D_r/(1+z_r)$. Equations (536.1)–(537.2) therefore leave

$$
E_r(\Sigma)-\alpha\,\text{(mode-$r$ cross entropy)}
\ge\alpha\left[C(B)(1-\chi(B)/2)-g(B)\right]\frac{D_r}{1+z_r}
=\frac\alpha2(C(B)-g(B))\frac{D_r}{1+z_r}.
$$

Summing and using the one-mode budget in §535 proves (534.2), first for
faithful inputs and then for every rank by continuity. Each summand is
positive whenever a later mode exists. This completes the proof. $\square$

## 538. Attribution, inherited references and the remaining original problem

Wu v1 supplies (3.54)–(3.55), the signed-spin model and the all-real
one-mode Theorem 3.1. The retained primary-source record is
[source-evidence.json](https://github.com/the-omega-institute/trureturing-source-theories/blob/8d87be68f9f2ed17b8799411fafba68c58151c61/docs/develop/wu-real-exponents-20261203/nontracial-ou-primary-source-check-20261117/source-evidence.json).
The density normalization and one-qubit substitutions are inherited from
XI §§501, 511 and [the all-real source][real], §§2–4, Lemmas 3.1, 4.3
and 11.1. XI §§527–533 supply separate energy dephasing, mixed parity
traces, the copying-isometry entropy debit and the arbitrary-occupation
cross-entropy comparison. Occupation-transfer §41, equation (5), already
uses the copying-isometry/Araki–Lieb estimate. Lieb joint trace concavity
is from E. H. Lieb, *Adv. Math.* 11 (1973), 267–288,
doi:10.1016/0001-8708(73)90011-9; Hölder, Araki–Lieb and scalar convexity
are standard inputs. All existing reference definitions remain in force.

Theorem 532.1 requires every conditional active state to be
warm-classical and strongly polarized, active fields $(3\log2,B)$ with
$B\ge12\log2$ and $s\in[25/17,25/8]$. The repo-derived inference in
Theorem 534.1 is instead the global concatenated weighted Hölder charge
from one actual marginal, followed by the one-mode warm budget, the
strict scalar cap gap and the exponent chord. These remove the
conditional-state hypotheses, second anchor, lower cap threshold and
compact exponent band. The radius is permitted to depend on the finite
cap. No exhaustive literature-priority claim is made.

The supplied research author owns this deduction; the publication editor
does not claim its authorship. The exact supplied proof and independent
APPROVE audit of 12 December 2026 are preserved in
[the custody packet](../../../../replay/wu-one-marginal-534/).
The audit binds proof SHA-256
`c3ece363e2d9bbab10f7291b6b4520188909fd18f4ce605d5facef46be82c8cf`
and Theory comparison revision
`8d87be68f9f2ed17b8799411fafba68c58151c61`.
Production used the existing `consensus-rnd:sshx` research seat, the
supplied independent audit (its model identity is not recorded) and
this serial publication editor with native scoped Theory intake.
The audit's finite numerical diagnostics support identities only; the
analytic proof above supplies the arbitrary-mode and real-exponent
quantifiers. No additional audit or cross-model consensus is invented.

This is a static sufficient sector of the original unassisted Wu
inequality. Its actual warm-parity signs are essential to this proof.
It does not establish preservation of the sector along an
exponent-changing semigroup trajectory, the sharp-time conjecture or
the unrestricted complex-input assertion for all sign patterns.
Requests #1256 retains those original physical quantifiers. Existing
source authorship, licenses, manuscript bytes and atom identities are
preserved. No Lean/kernel or frozen acceptance is asserted.

## 追加锚（本行以下为增补区）

## 539. The exact conditional-power threshold on the occupation-Schmidt family

This section concerns a conditional finite-power extension, with a
different entropy from the original unassisted Wu (3.54). Keep one
physical qubit with gap $B>0$, its actual jump $e=|0\rangle\langle1|$,
and a passive qubit memory. Put $z=e^B$, $d_B=\operatorname{diag}(1,z)/(1+z)$,
$\theta=1/s$, $a=1-\theta$, $m=\min(a,\theta)$, $K=1/(a\theta)$,
$\alpha=A_s(B)$ and $C_s=K/(2\alpha)$ as in §534. The extended jump is
$e\otimes I$. For a system-memory density $\rho$, define

$$
\Psi_s(\rho)=E_s(\rho)-\alpha D_{\rm rel}
(\rho\Vert d_B\otimes\rho_M),\qquad
\rho_M=\operatorname{Tr}_{\rm system}\rho,
$$

using the exact energy of §534 for this jump and the actual memory
marginal in the reference. Relative entropy at singular memory is
interpreted on its support.

**theorem 539.1 (occupation-Schmidt conditional-power threshold).**
For $|\psi_p\rangle=\sqrt p|00\rangle+\sqrt{1-p}|11\rangle$,
$0\le p\le1$, with system first, set

$$
c_0=\frac{C_sz}{1+z}-\log(1+z),\qquad
c_1=\frac{C_s}{1+z}-\log(1+1/z),\qquad
Z_c=e^{-c_0}+e^{-c_1}.
$$

Then

$$
\min_{0\le p\le1}\frac{\Psi_s(|\psi_p\rangle\langle\psi_p|)}\alpha
=-\log Z_c,\qquad
p_{\rm opt}=\frac{e^{-c_0}}{Z_c},
\tag{539.1}
$$

with a unique optimizer. A strict negative on this exact pure family
exists if and only if $Z_c>1$. Every such strict negative has a faithful
perturbation preserving both actual marginals, and hence an actual
positive definite Gibbs-sandwiched input for this conditional extension.
For every $B\ge6\log2$ there is a unique $m_*(B)\in(0,1/2)$, and this
family has a negative precisely when $m>m_*(B)$. As $B\to\infty$,

$$
m_*(B)B=\log2+\frac{\log(2B)}{2B}
+O\!\left(\frac{(\log B)^2}{B^2}\right),\qquad
p_{\rm opt}=2Be^{-B}(1+o(1))\quad\text{at the crossing}.
\tag{539.2}
$$

In contrast, for the fixed Bell population $p=1/2$ the unique threshold
in the same cap range satisfies
$m_{\rm Bell}(B)B=\log B-\log(2\log2)+o(1)$.

Proof. All positive powers of the pure density equal the density, and
$\langle\psi_p|e\otimes I|\psi_p\rangle=0$. Both mixed overlaps vanish.
The exact energy and conditional entropy are therefore

$$
E_s=\frac K2\frac{zp+1-p}{1+z},\qquad
D_{\rm rel}(\rho\Vert d_B\otimes\rho_M)
=p\log(1+z)+(1-p)\log(1+1/z)+h(p).
$$

Writing the normalized deficit as
$pc_0+(1-p)c_1-h(p)$ gives the relative entropy to the normalized
weights $(e^{-c_0},e^{-c_1})/Z_c$, minus $\log Z_c$. This proves
(539.1) and uniqueness. The optimizer always has both masses positive.
For a strict negative, mix its pure density with a sufficiently small
positive fraction of $\rho_S\otimes\rho_M$. The product is faithful,
both marginals stay fixed, and continuity preserves strict negativity.
The congruence by $(d_B\otimes\rho_M)^{-1/(2s)}$ then gives the claimed
positive definite input with the same normalization as §534.

At $p=m=1/2$ the normalized deficit is
$B/(e^{B/2}-1)-\log2-\log(1+e^{-B})$. The first term decreases with
$B$ and equals $(6/7)\log2$ at $B=6\log2$, so this is strictly negative
throughout the stated cap range. On $0<m<1/2$,

$$
C_s=\frac B2\left[\coth(mB/2)+\coth((1-m)B/2)\right]
$$

is strictly decreasing, by strict convexity of $\coth$, and tends to
infinity as $m\downarrow0$. The sum $Z_c$ is strictly decreasing in
$C_s$ and tends to zero there. Continuity and the strict midpoint
negative prove the unique crossing and the stated sign region.

At this crossing put $C=C_s$, $D=C-B$, $u=e^{-B}$. Exactly,

$$
c_0=D-\frac{Cu}{1+u}-\log(1+u),\qquad
c_1=\frac{Cu}{1+u}-\log(1+u).
$$

For $C\in[3B/2,3B]$,
$e^{-c_0}=e^{-D}(1+O(Bu))$ and
$1-e^{-c_1}=(C-1)u(1+O(Bu))$, uniformly. The difference
$Z_c-1$ is positive at $C=3B/2$ and negative at $C=3B$ for large $B$,
so the unique crossing lies between them. Equality and logarithms yield
$D=B-\log(C-1)+O(Bu)$, hence
$C=2B+O(\log B)$ and $D=B-\log(2B)+O(\log B/B)$. The coefficient identity
is

$$
\frac DB=\frac1{e^{mB}-1}+\frac1{e^{(1-m)B}-1}.
$$

Its second term is $O(e^{-B/2})$. Solving for $mB$ and expanding at
$D/B=1$ proves (539.2). At equality $Z_c=1$, the formula for $c_1$
also gives $p_{\rm opt}=1-e^{-c_1}=2Bu(1+o(1))$.
For fixed $p=1/2$ the crossing instead has
$D=2\log2+2\log(1+u)$; the same coefficient identity gives the Bell
asymptotic. Monotonicity and the same strict midpoint calculation give
uniqueness of that threshold as well. $\square$

## 540. Scope and antecedents of the conditional family calculation

The already formalized `WuCompleteCubicRefutation` gives a faithful
separable one-mode tracial cubic counterexample to a complete extension.
`WuConditionalPowerRefutation` gives a faithful two-physical-mode
conditional $s=2$ counterexample at $\log4$ acting only on one physical
mode. Theory V §§328–331 treat a different crossed family and its
moving-eigenvalue endpoint obstruction to conditional peeling.
The exact negative region, optimizer and endpoint comparison for the
occupation-Schmidt family are the repo-derived deductions here.

The supplied research author owns the deduction. The independent audit
of 12 December 2026 approves precisely this conditional convention and
occupation-Schmidt family. The original [proof packet](../../../../replay/wu-schmidt-539/proof.txt)
is preserved byte-for-byte, SHA-256
`00cc160ba395b8515b8cfe0b827528696b00e5bd470dd9734816cc0715a4c55d`.
The complete [independent audit](../../../../replay/wu-schmidt-539/audit.txt)
has SHA-256
`cb4cfb652049287a5cafcde2d42e8234ba065759b9b3cd9d694bd73fcf48fe2f`.
The coefficient definitions and the main marginal theorem precede this
appendix in [Theory #1298](https://github.com/the-omega-institute/trureturing-source-theories/pull/1298),
XI §§534–538. Production used the existing `consensus-rnd:sshx` research
seat, the supplied independent audit (model identity unrecorded) and the
serial publication editor; no further consensus or formal acceptance is
asserted. At equality, (539.1) concerns
only the specified pure family. The original unassisted one-mode
theorem, Wu §4's complete modified endpoint, unrestricted conditional
inputs and the original sharp-time problem have their prior scope.
No Lean/kernel or frozen acceptance is asserted.

## 追加锚（本行以下为增补区）

## 541. Original Wu normalization on a balanced occupation fibre

This append concerns the original unassisted inequality (3.54) in Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1](https://arxiv.org/html/2610.33686v1), Theorem 3.1, Conjecture 3.14 and Remark 3.15. Antecedents are read at Theory `78bdcf5b00ffd914a49cd967eeb58b8adf86266c`: X §§491–500, XI §§501, 511–540, the all-real repeated-middle/four-root thickening, and Global marginal sectors, Theorem 39.1 in §39.2. The directed-cell normalization and physical clock are inherited. The new deduction is a strict full-complex arbitrary-spectrum occupation box over an entire real exponent interval at explicit finite unequal fields.

Use occupation order $00,01,10,11$, ordinary trace and natural logarithms. Put $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$, $N=e^*e$, $J_w=e\otimes I$, and either $J_c=Z\otimes e$ (CAR) or $J_c=I\otimes e$ (positive exchange). Thus the CAR jump is $E_{01}-E_{23}$ and the warm jump is $E_{02}+E_{13}$. Fix

$$
z_w=8,\quad z_c=4096,\quad B=12\log2,\quad D=\frac{\operatorname{diag}(1,4096,8,32768)}{36873},\qquad
L=\sum_{j=w,c}\frac{2(K_{J_j}+z_jK_{J_j^*})}{1+z_j},\quad
K_V(X)=\tfrac12\{V^*V,X\}-V^*XV.
$$

At the CAR sign, $C=\operatorname{diag}(1,1,1,-1)$ transfers this forward gauge to Wu's backward signed-Wick gauge: conjugate both input and jumps by $C$. Since $CD=DC$, occupations, functionals and time are preserved. One never removes the minus sign at fixed input.

**proposition 541.1 (literal homogeneous original deficit).** For real $s>1$, let $\theta=1/s$, $a=1-\theta$, $K=1/(a\theta)=ss'$, $G=D^{\theta/2}$, $M=GXG$, $T=\operatorname{Tr}M^s$ and $\rho=M^s/T$. With

$$
\alpha=\alpha_s^*(B)=\frac{ss'\sinh(B/(2s))\sinh(B/(2s'))}{B\sinh(B/2)},
$$

the original deficit is

$$
\begin{aligned}
\Delta_s(X)&=\frac K4\operatorname{Tr}(M^{s-1}GL(X)G)
-\alpha\{\operatorname{Tr}(M^s\log M^s)-T\log T-\operatorname{Tr}(M^s\log D)\}\\
&=T\Phi_s(\rho),\qquad \Phi_s(\rho)=E_w(\rho)+E_c(\rho)-\alpha D(\rho\Vert D),\\
E_j(\rho)&=\frac K{2(1+z_j)}\{z_j\operatorname{Tr}(\rho J_jJ_j^*)+\operatorname{Tr}(\rho J_j^*J_j)
-z_j^a\operatorname{Tr}(\rho^aJ_j\rho^\theta J_j^*)-z_j^\theta\operatorname{Tr}(\rho^\theta J_j\rho^aJ_j^*)\}.
\end{aligned}
$$

Proof. The identity $GJ_jG^{-1}=z_j^{-\theta/2}J_j$ gives the two gain terms $-2z_j^\theta J_j^*MJ_j/(1+z_j)$ and $-2z_j^aJ_jMJ_j^*/(1+z_j)$ after sandwiching $L$. The anticommutators give the displayed pure terms. Trace against $(K/4)M^{s-1}$, and use $M^s=T\rho$ for the entropy. Both mass-normalization and Gibbs subtractions are retained. Every faithful density is realized by the positive invertible original input $X_s=D^{-\theta/2}\rho^\theta D^{-\theta/2}$ with $T=1$. Powers and $t\log t$ extend continuously to zero. The actual empty occupation is $q_j=\operatorname{Tr}(\rho J_jJ_j^*)$; for either sign $J_jJ_j^*=I-N_j$, $J_j^*J_j=N_j$, so the other occupation is $1-q_j$. $\square$

## 542. An occupation estimate without a spectral or coherence hypothesis

**lemma 542.1 (physical weighted Hölder bound).** For every complex density $\rho$, every physical jump with $JJ^*+J^*J=I$, $q=\operatorname{Tr}(\rho JJ^*)$ and $0<\theta<1$, $a=1-\theta$,

$$
\operatorname{Tr}(\rho^aJ\rho^\theta J^*)\le q^a(1-q)^\theta,\qquad
\operatorname{Tr}(\rho^\theta J\rho^aJ^*)\le q^\theta(1-q)^a.
$$

Proof. In any complex eigenframe $\rho=U\operatorname{diag}(p_i)U^*$ put $w_{ik}=|(U^*JU)_{ik}|^2$. Scalar weighted Hölder bounds $\sum_{ik}w_{ik}p_i^ap_k^\theta$ by $(\sum w_{ik}p_i)^a(\sum w_{ik}p_k)^\theta=q^a(1-q)^\theta$. Exchange the exponents for the second bound. Zero eigenvalues are allowed. The weights come from the actual jump; they are not independent transition tables. $\square$

Write $C_s=K/2$ and

$$
r_s=\frac\alpha{C_s}=\frac{4097-4096^a-4096^\theta}{4095B},\qquad 0<r_sB<1.
$$

The identity is the hyperbolic coefficient identity; strict convexity gives $4096^a+4096^\theta<4097$ and AM–GM gives this sum at least $128>2$. Define

$$
\begin{aligned}
f_z(q)&=\frac{zq+1-q-z^aq^a(1-q)^\theta-z^\theta q^\theta(1-q)^a}{1+z},\\
H(q_w,q_c)&=\log36873-3(\log2)(1-q_w)-12(\log2)(1-q_c),\\
F_s(q_w,q_c)&=f_8(q_w)+f_{4096}(q_c)-r_sH(q_w,q_c).
\end{aligned}
$$

Since $D(\rho\Vert D)=H(q_w,q_c)-S(\rho)$ and $S(\rho)\ge0$, Proposition 541.1 and Lemma 542.1 give $\Phi_s(\rho)\ge C_sF_s(q_w,q_c)$. This is an estimate of the original entropy, paid for by both actual mode energies.

## 543. A continuum certificate and the full complex balanced box

**theorem 543.1 (strict original balanced-occupation sector).** For every real $s\in[5/4,5]$ and every complex $4\times4$ density $\rho$ satisfying $q_w,q_c\in[499/1000,501/1000]$, for either literal exchange sign,

$$
\Phi_s(\rho)>\frac{413}{50000}>\frac1{125}.
$$

There is no assumption on eigenvectors, spectrum, multiplicities, rank, marginal coherence, parity or classical decomposition. Equivalently, for every nonzero positive $X$ whose weighted density lies in this box, $\Delta_s(X)>(413/50000)\operatorname{Tr}((GXG)^s)$; faithful densities give the original positive invertible inputs. Singular densities use the continuous extension of the same functionals. Around any faithful density with both occupations strictly inside the box, the sector contains an open set in the full 15-dimensional trace-one Hermitian space.

Proof. Now $\theta,a\in[1/5,4/5]$. Set $\ell=\log2$, $x=8^\theta+8^a$, $P(x)=x^4-32x^2+128$, and

$$
A_0=\frac{4097[\log36873-(15/2)\ell]}{4095\cdot12\ell}.
$$

Since $8^\theta8^a=8$, $4096^\theta+4096^a=P(x)$, and exactly

$$
F_s(1/2,1/2)=F(A_0,x),\qquad F(A,x)=1-A-\frac{x}{18}+\frac{(2A-1)P(x)}{8194}.
$$

Here $1/2<A_0<16/25$. For a rational upper certificate put $u=4105/32768$, so $36873=32768(1+u)$. The positive atanh series gives $\log2>56/81$, and the alternating logarithm series gives $\log(1+u)<u-u^2/2+u^3/3$. Hence

$$
A_0<\frac{4097}{4095}\left(\frac58+\frac{u-u^2/2+u^3/3}{12(56/81)}\right)
=\frac{4128127755915940333}{6454784165928763392}<\frac{16}{25}.
$$

The lower bound follows from $\log36873>15\log2$. Convexity and symmetry give $4\sqrt2\le x\le2^{3/5}+2^{12/5}<3397/500<7$: for $r_+=1148699/10^6$, exact integer arithmetic gives $r_+^5>2$ and $r_+^3+4r_+^2<3397/500$. On $4\sqrt2\le x\le7$, $P(x)\le P(7)=961<4097$ and $0<P'(x)=4x^3-64x\le924$. For $1/2\le A\le2/3$,

$$
\partial_AF=-1+P(x)/4097<0,\qquad \partial_xF\le-1/18+924/(3\cdot8194)<0.
$$

Consequently the entire real exponent interval, including both endpoints, satisfies

$$
F_s(1/2,1/2)>F(16/25,3397/500)=\frac{1067188718991503}{115228125000000000}>\frac9{1000}.
$$

For $q\in[499/1000,501/1000]$ and $h(q)=q^a(1-q)^\theta$, weighted AM–GM gives $h(q)\le501/1000$, while

$$
|h'(q)|=h(q)\left|\frac aq-\frac\theta{1-q}\right|\le\frac{501}{1000}\frac{800}{499}=\frac{2004}{2495}.
$$

Use $|v-w|\le\max(v,w)$ for nonnegative $v,w$; the exchanged exponents have the same bound. Since $z^a+z^\theta\le z+1$, $|f_z'(q)|\le1+2004/2495<181/100$. Also $r_s(3\ell+12\ell)<5/4$. Moving both occupations from $1/2$ along a segment in the box gives

$$
F_s(q_w,q_c)>\frac9{1000}-\left(2\frac{181}{100}+\frac54\right)\frac1{1000}=\frac{413}{100000}.
$$

Finally $K\ge4$, so $C_s\ge2$. Apply §542. $\square$

## 544. A faithful nonreal four-root input and an older-certificate obstruction

**proposition 544.1 (an explicit original input at exponent five).** Let

$$
H=\tfrac12\begin{pmatrix}1&1&1&1\\1&-1&1&-1\\1&1&-1&-1\\1&-1&-1&1\end{pmatrix},\quad
U=\operatorname{diag}(1,1,1,i)H,\quad Q=U\operatorname{diag}(1,2,9,10)U^*,\quad \rho_*=Q^5/159082.
$$

This is faithful with distinct eigenvalues $(1,32,59049,100000)/159082$ and both empty occupations $1/2$. It is neither warm-classical in any basis nor occupation-parity diagonal. Its positive invertible original input is $X_*=D^{-1/10}(Q/159082^{1/5})D^{-1/10}$, with $T=1$. For both physical signs,

$$
\frac{862086018}{10^9}<\Phi_5(\rho_*)<\frac{862086019}{10^9}.
$$

Proof. Every diagonal entry of $\rho_*$ is $1/4$. Direct exact multiplication, with $\rho_w=\operatorname{Tr}_c\rho_*$ and $\Pi=Z\otimes Z$, gives

$$
\|[\rho_*,\rho_w\otimes I]\|_{\rm HS}^2=\frac{22012359877808105}{330810142561662841}>0,\quad
\|[\rho_*,\Pi]\|_{\rm HS}^2=\frac{6741403145}{6326770681}>0.
$$

Warm-classical states commute with their own warm marginal tensored with $I$. The spectrum also differs from Gibbs, repeated-middle and two-plus-two spectra. For the native energy identity put $t=2^{1/10}$, $G_0=\operatorname{diag}(1,t^{12},t^3,t^{15})$, $X_0=G_0^{-1}QG_0^{-1}$. In $\mathbb Q[i,t]/(i^2+1,t^{10}-2)$, coefficientwise calculation of the literal jumps and $L$ identifies $[25/(16\cdot159082)]\operatorname{Tr}(Q^4G_0L(X_0)G_0)$ with the two energies of §541; the mixed traces are $\operatorname{Tr}(Q^4JQJ^*)/159082$ and $\operatorname{Tr}(QJQ^4J^*)/159082$. The scalar difference between $G_0$ and $D^{1/10}$ cancels. Each sign is checked separately, retaining CAR anticommutation. Rational root/logarithm enclosures give the displayed interval (diagnostically, $\alpha_5\simeq0.3042015163$, $D(\rho_*\Vert D)\simeq4.6551485932$, energy $\simeq2.2781892789$). $\square$

There is a stronger comparison than failure of exact repeated-middle membership. For the same frame and $M=Q$, let $M_+=U\operatorname{diag}(1,9,9,10)U^*$, $d=59017$, $S=159050$, $f(v)=v\log v$, and $J_+=f(S+9^5)-f(S+2^5)-f(9^5)+f(2^5)$. In the older all-real root-opening notation, $\sum_jk_j=(25/8)(8/9+4096/4097)-\alpha_5\log36873$. Exact rational enclosures give

$$
\frac{\Delta_5(M_+)-d\sum_jk_j-\alpha_5J_+}{159082}<-\frac14
$$

(diagnostically $-0.2915962030\ldots$). Here $\Delta_5(M_+)$ means the homogeneous deficit with weighted root $M_+$. Thus even that older exact-anchor first-line certificate is negative; its smaller frame-independent bounds cannot certify this input. The original deficit is positive by §543. This is an obstruction to a certificate, not a counterexample to the original inequality.

## 545. Strict contraction at the unchanged native infinitesimal gate

**corollary 545.1 (static native gate derivative).** At every faithful input covered by Theorem 543.1, let $N_s(X)=\|D^{1/(2s)}XD^{1/(2s)}\|_s$ and

$$
B_p(B)=\frac{\sinh((1-1/p)B/2)}{\sinh(B/(2p))},\quad
u(\varepsilon)=\tfrac12\log\frac{B_{s+\varepsilon}(B)}{B_s(B)}.
$$

Then

$$
\left.\frac d{d\varepsilon}\log N_{s+\varepsilon}(e^{-u(\varepsilon)L}X)\right|_0
=-\frac{\Phi_s(\rho)}{s^2\alpha_s^*(B)}<-\frac2{3125}.
$$

Proof. Direct differentiation gives $u'(0)=1/[4(s-1)\alpha_s^*(B)]$, $\partial_s\log N_s=H_D/(s^2T)$ and $\partial_u\log N_s(e^{-uL}X)|_0=-4E_s/(ss'T)$, with $H_D$ and $E_s$ exactly the homogeneous entropy and energy in §541. Substitution gives $-\Delta_s/(s^2\alpha T)$. The identity $\alpha^{-1}=(B/K)[\coth(B\theta/2)+\coth(Ba/2)]$ and $\coth v\ge1/v$ imply $\alpha\le1/2$. Use $s\le5$ and $\Phi_s>1/125$. $\square$

No invariance of the occupation box along an exponent-changing flow is asserted. Thus this static infinitesimal statement does not integrate to the global sharp norm/time iff. Time remains Wu's physical $u$.

## 546. Attribution, exact evidence and remaining original quantifiers

The supplied research author owns this repo-derived deduction; the publication editor compacts its ordinary proof. Weighted scalar Hölder and entropy nonnegativity are standard. Wu's one-qubit, crossing-range and tracial theorems are inherited. Global marginal sectors, Theorem 39.1 in §39.2 already covers this box at $s=3$; $s=3/2,2$ are not new. XI §§521–533 stop at $25/8$ and impose warm-classical/coherence hypotheses. The fixture at $s=5$ fails warm classicality independently of the exponent. X §§491, 494–495 restrict fields or spectra; XI §534 requires an extremely polarized equatorial warm marginal, whereas the fixture's smaller warm marginal eigenvalue is greater than $1/10$. The CAR warm-occupation sectors of dimension-free occupation transfer Theorem 41.1 and warm occupation boundaries Theorem 65.1 also already contain this box at the cubic exponent. IX Theorem 472.1 and Corollary 472.2 supply an all-real last-mode-classical family. The fixture fails cold classicality as well: $\|[\rho_*,I\otimes\rho_c]\|_{\rm HS}^2=2830587639979399745/640448435999379260176>0$. For this fixture $C\rho_*C$ is its entrywise conjugate, so these nonzero commutators survive the gauge transfer. XI §§539–540 use a different conditional entropy. Earlier existential cold/local-Gibbs results keep their scope; no radius or exhaustive disjointness/literature claim is inferred.

The full proof, author replay, independent audit and independent replay remain in the persistent `dec12-arbitrary-clocks-and-entropy` research workspace. Exact input digests: `wu/proof.txt` SHA-256 `6b1aa26c5e5664794d57f9125e26e82e5e76b6b7653e5868bdd9d889926ca4e3`; `wu/replay.py` SHA-256 `baf356530f7d08ac5b8757605f42053d6a6beabe3f21b65f648706bac69d92af`; `wu/replay-result.json` SHA-256 `1a7eaebf3f101d9722c1ec1908683e47c5fa8a453b7e7198fde5f7ea5a40ed8d`; `wu/source-evidence.json` SHA-256 `a80f476b04ad653b7562a9871967eb8d7331abb91a96bdb165c2088f5ec6b585`; `wu-audit/audit.txt` SHA-256 `f2f7f9a94f2fd85f38ca00fe9ef780c5c1426defcddb723aff019c12bad2f455`; `wu-audit/independent_replay.py` SHA-256 `a533694f73556dfaa6b1b1da71fdb9645285b2978a44211331b38edacf1e2dc3`; `wu-audit/independent-result.json` SHA-256 `908be4006aa53ddcacf6a0732f4ceb8cd5a553ee2797435ff732e83b8456e5c1`. The replay uses exact fractions, a positive tenth-root bracket of denominator $2^{100}$, and logarithms scaled to $1\le y\le2$ with $q=(y-1)/(y+1)$: $\log y=2\sum_{j=0}^{63}q^{2j+1}/(2j+1)$ with positive tail at most $2q^{129}/[129(1-q^2)]$; inversion handles negative logs. Coefficient signs control interval evaluation. Decimal values are diagnostics. The analytic proof establishes the continuum/all-frame theorem; finite replay is corroboration. Production uses the supplied independent audit and one serial native Theory writer, with no additional agent, Oracle or Lean invocation.

Unsettled original obligations remain densities outside this box, exponents outside $[5/4,5]$ except prior coverage, other finite field pairs, more than two modes with arbitrary signs, equality beyond this strict sector, and the full Conjecture 3.14 sharp norm/time iff. The original sufficient program quantifies over every finite signed-spin system, every sign choice, every $1<s<\infty$ and every positive invertible input at its actual cap. This append settles precisely the explicit two-mode slice above. It changes neither entropy nor energy, introduces no passive memory or induction premise, and asserts no Lean/kernel or frozen coverage.

## 追加锚（本行以下为增补区）

## 547. Original Wu normalization and physical inputs at varying fields

This append continues accepted Theory #1315, §§541–546, using shared Theory read pin `083131d03947731637f8a985caae1ae197795992`. Original problem attribution remains Jinsong Wu, [arXiv:2610.33686v1](https://arxiv.org/html/2610.33686v1), Theorem 3.1, Conjecture 3.14, Remark 3.15 and (3.54)–(3.55). Traces are ordinary and logarithms natural. The following sectors retain the literal original coefficient, physical time, energies and both entropy subtractions.

Let $0\le b\le B<\infty$, $z_w=e^b,z_c=e^B$, $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$, $J_w=e\otimes I$, $J_c=Z\otimes e$ with the genuine CAR sign. The proofs separately hold for the other physical sign $J_c=I\otimes e$. In occupation order $00,01,10,11$, the CAR jumps are $E_{02}+E_{13}$ and $E_{01}-E_{23}$. Define

$$
d_t=\operatorname{diag}(1,e^t)/(1+e^t),\quad D=d_b\otimes d_B,\quad
K_V(X)=\{V^*V,X\}/2-V^*XV,\quad
\mathcal L=\sum_j\frac{2(K_{J_j}+z_jK_{J_j^*})}{1+z_j}.
$$

Conjugating both jumps and input by $\operatorname{diag}(1,1,1,-1)$ transfers this forward convention to the pinned backward signed-Wick convention, commuting with $D$ and preserving physical time. For every real $s>1$ put $\theta=1/s$, $a=1-\theta$, $K=(a\theta)^{-1}$, $C=K/2$, and

$$
A_s(t)=K\frac{\sinh(t\theta/2)\sinh(ta/2)}{t\sinh(t/2)},\quad A_s(0)=1/2,\quad
\alpha=A_s(B),\quad G=D^{\theta/2}.
$$

For nonzero $X\ge0$, let $M=GXG$, $T=\operatorname{Tr}M^s$, $\rho=M^s/T$. The original homogeneous deficit is

$$
\begin{aligned}
\Delta_s(X)&=\frac K4\operatorname{Tr}(M^{s-1}G\mathcal L(X)G)
-\alpha[\operatorname{Tr}(M^s\log M^s)-T\log T-\operatorname{Tr}(M^s\log D)]\\
&=T\Phi_s(\rho),\qquad\Phi_s(\rho)=\sum_jE_j(\rho)-\alpha D_{\rm rel}(\rho\Vert D),\\
E_j(\rho)&=\frac C{1+z_j}\left[z_jq_j+1-q_j-z_j^a\operatorname{Tr}(\rho^aJ_j\rho^\theta J_j^*)
-z_j^\theta\operatorname{Tr}(\rho^\theta J_j\rho^aJ_j^*)\right],\\
q_j&=\operatorname{Tr}(\rho J_jJ_j^*).
\end{aligned}
$$

Thus $q_j$ is the empty occupation. Every faithful complex density is realized by its own positive invertible $X=D^{-\theta/2}\rho^\theta D^{-\theta/2}$, with $T=1$. Singular states use $0\log0=0$ and continuous extension. No spectral, parity or eigenframe restriction is implicit.

## 548. The balanced energy floor, endpoint obstruction and exact entropy repair

**theorem 548.1 (balanced all-real entropy sector and sharp scalar threshold).** At any finite $0\le b\le B$ and every real $s>1$, all complex densities with $q_w=q_c=1/2$ and $S(\rho)\ge S(D)$ satisfy the original Wu inequality, quantitatively $\Phi_s\ge\alpha[S(\rho)-S(D)]$. For $B>0$ the deficit is strictly positive even at $S(\rho)=S(D)$; for $B=0$ the condition allows only $I/4$, with zero deficit. The threshold $S(D)$ is optimal for the uniform-in-$s$ scalar certificate that discards the nonnegative Hölder gaps, rather than a threshold for actual Wu failure.

Proof. Set $S(\rho)=-\operatorname{Tr}\rho\log\rho$ and

$$
\begin{aligned}
f_{z,s}(q)&=\frac{zq+1-q-z^aq^a(1-q)^\theta-z^\theta q^\theta(1-q)^a}{1+z},\\
H(q_w,q_c)&=\sum_{t=b,B}[\log(1+e^t)-t(1-q_t)],\\
F_s(q_w,q_c)&=f_{e^b,s}(q_w)+f_{e^B,s}(q_c)-(\alpha/C)H(q_w,q_c).
\end{aligned}
$$

The physical weighted Hölder bound from §541 gives $g_j=q_j^a(1-q_j)^\theta-\operatorname{Tr}(\rho^aJ_j\rho^\theta J_j^*)\ge0$ and $g'_j=q_j^\theta(1-q_j)^a-\operatorname{Tr}(\rho^\theta J_j\rho^aJ_j^*)\ge0$. Indeed in a $\rho$ eigenframe, $w_{ik}=|(U^*J_jU)_{ik}|^2$ gives mixed trace $\sum w_{ik}p_i^ap_k^\theta$ with Hölder masses $\sum w_{ik}p_i=q_j$ and $\sum w_{ik}p_k=1-q_j$. This uses the actual jump, including its sign. Since $D_{\rm rel}=H-S$, the exact restored identity is

$$
\Phi_s(\rho)=CF_s(q_w,q_c)+\alpha S(\rho)+C\sum_j\frac{z_j^ag_j+z_j^\theta g'_j}{1+z_j}.
\tag{548.1}
$$

Let $h(t)=\log(2\cosh(t/2))$, $d(t)=(t/2)\tanh(t/2)$, $\eta(t)=h(t)-d(t)=S(d_t)$. Direct substitution gives

$$
Cf_{e^t,s}(1/2)=A_s(t)d(t),\qquad
A_s(t)/C=\frac{1+e^t-e^{at}-e^{\theta t}}{(e^t-1)t}\quad(t>0).
$$

At $t=0$ both sides of the first identity vanish. Thus the exact balanced energy floor is $A_s(b)d(b)+A_s(B)d(B)$, attained by $I/4$. Equality forces this state: at $q=1/2$ equality in either Hölder inequality forces $p_i=p_k$ on every nonzero jump entry, including the zero-eigenvalue boundary, and hence $[\rho,J_j]=[\rho,J_j^*]=0$. Both physical jumps and their adjoints generate $M_4(\mathbb C)$: their number projections recover each $Z$, and then both local lowering operators, including for the CAR sign. Their common commutant is scalar.

The entropy-free occupation floor is

$$
L_s=A_s(b)d(b)+A_s(B)d(B)-A_s(B)[h(b)+h(B)].
$$

At either exponent endpoint $s\to\infty$ or $s\downarrow1$, $A_s(t)\to1/2$ for each finite field, so $L_s\to-S(D)/2<0$. Its energy floor is attained by $I/4$ and its separate cross-entropy upper bound by balanced pure densities; they need not have the same optimizer. This is an obstruction to that certificate, not a negative actual deficit.

Retaining intrinsic entropy gives

$$
\Phi_s(\rho)\ge A_s(B)[S(\rho)-T_s(b,B)],\qquad
T_s=S(D)-[A_s(b)/A_s(B)-1]d(b)\le S(D), \tag{548.2}
$$

using the inherited coefficient order $A_s(b)\ge A_s(B)$. This proves the asserted sector. Equality for $B>0$ at $S(\rho)=S(D)$ would force all gaps to vanish, hence $\rho=I/4$, contradicting $S(D)<\log4$. For $B=0$, $S(D)=\log4$.

For any entropy threshold $h_0<S(D)$ choose $v\in[0,S(D))$ with $v\ge h_0$ and conjugate a probability vector of entropy $v$ by a constant-modulus complex Hadamard unitary. The diagonal is $1/4$, giving balanced occupations; if $v>0$, the vector can be chosen faithful by mixing a point mass and the uniform vector. The right side of (548.2) tends to $(v-S(D))/2<0$. Thus a smaller threshold cannot certify all real exponents by that scalar method.

For completeness, with $k(t)=(t/2)\coth(t/2)$, $k(0)=1$, ordinary fixed-field Taylor expansion as $\theta\to0$ yields

$$
\begin{aligned}
A_s(t)&=1/2+\theta[1-k(t)]/2+O(\theta^2),\\
T_s&=S(D)-\theta[k(B)-k(b)]d(b)+O(\theta^2),\\
L_s&=-S(D)/2+\frac\theta2\{[1-k(b)]d(b)+[1-k(B)]d(B)-[1-k(B)][h(b)+h(B)]\}+O(\theta^2).
\end{aligned}
$$

The other endpoint follows by $\theta\leftrightarrow1-\theta$. No unbounded-field uniform Taylor remainder is asserted. $\square$

## 549. A full-matrix all-real sector and the actual four-root fixture

**theorem 549.1 (off-balance sector over a field rectangle).** For $B>0$, $|q_w-1/2|,|q_c-1/2|\le\delta\le1/4$ and every real $s>1$,

$$
\Phi_s(\rho)\ge\alpha[S(\rho)-S(D)-(4B+16/3)\delta]. \tag{549.1}
$$

In particular, for independently varying fields $3\log2\le b\le4\log2$, $12\log2\le B\le16\log2$, all complex densities with $499/1000\le q_w,q_c\le501/1000$ and $S(\rho)\ge1/2$ obey $\Phi_s>\alpha/16>5/608$ for every real $s>1$. This sector has interior in the full 15-dimensional trace-one Hermitian state space. The same faithful complex four-root density of §544 satisfies this conclusion for every such exponent and field pair, with its own observable $X_{s,b,B}$.

Proof. Let $q_t^G=(1+e^t)^{-1}$, $u_t(q)=t+\log(q/(1-q))$ and $R_{t,B}(q)=|q-q_t^G|\min(|u_t(q)|,B)$. Factoring $x=e^tq$, $y=1-q$ in $x+y-x^ay^\theta-x^\theta y^a$ gives exactly

$$
Cf_{e^t,s}(q)=A_s(|u_t(q)|)(q-q_t^G)u_t(q).
$$

The product is nonnegative. Besides decreasing $A_s(v)$, $vA_s(v)$ increases for $v>0$, since

$$
vA_s(v)=K/[\coth(\theta v/2)+\coth(av/2)].
$$

Thus $A_s(v)/A_s(B)\ge\min(1,B/v)$, continuously at zero, and $Cf_{e^t,s}(q)/\alpha\ge R_{t,B}(q)$. On $|q-1/2|\le\delta\le1/4$, the logit derivative is at most $16/3$. The truncated absolute value is 1-Lipschitz and at most $B$, while $|1/2-q_t^G|\le1/2$. Since $R_{t,B}(1/2)=d(t)$ for $0\le t\le B$,

$$
|R_{t,B}(q)-d(t)|\le(B+8/3)\delta,\qquad
|H(q_w,q_c)-h(b)-h(B)|\le2B\delta.
$$

Together with (548.1) these prove (549.1) for the entire real exponent range, without dephasing.

Gibbs entropy decreases with field, and $\eta(t)=\log(1+e^{-t})+t/(1+e^t)$ gives

$$
S(D)\le\eta(3\log2)+\eta(12\log2)
<1/8+7/30+1/4096+42/(5\cdot4097)
=90777103/251719680<3/8.
$$

Here $\log(1+x)<x$ and $\log2<7/10$; the latter follows from $e^{7/10}>1+7/10+(7/10)^2/2+(7/10)^3/6=12013/6000>2$. Since $B<56/5$, the bracket in (549.1) is greater than $1/8-752/15000=1123/15000>1/16$. The inherited coefficient bound $\alpha\ge1/(2+B/2)>5/38$ gives the strict margin. At $I/4$ the entropy and occupation conditions have strict margins, so continuity supplies full state-space interior.

Precisely the §544 fixture is

$$
H_0=\frac12\begin{pmatrix}1&1&1&1\\1&-1&1&-1\\1&1&-1&-1\\1&-1&-1&1\end{pmatrix},\quad
U=\operatorname{diag}(1,1,1,i)H_0,\quad
\rho_*=U\operatorname{diag}(1,32,59049,100000)U^*/159082.
$$

Its diagonal is $1/4$ and eigenvalues are positive and distinct. With $p=100000/159082\in(1/2,2/3)$, merging the other three eigenvalues gives $S(\rho_*)\ge h_2(p)>h_2(2/3)=\log3-(2/3)\log2>8/15>1/2$; $\log3>1$ follows from the strict atanh-series bound. Therefore the same density works across the whole domain for either literal sign. Its observable is $X_{s,b,B}=D^{-1/(2s)}\rho_*^{1/s}D^{-1/(2s)}$, $T=1$, and varies with the parameters. The inherited nonclassicality/four-root properties are not premises of this proof. $\square$

## 550. An entropy-unrestricted wider box on a noncompact cold-field strip

**theorem 550.1 (uniform cold strip).** For every $3\log2\le b\le4\log2$, $48\log2\le B<\infty$, every real $s\in[6/5,6]$, and every complex two-mode density with $49/100\le q_w,q_c\le51/100$, one has $\Phi_s(\rho)>2/125$. There is no entropy, rank, spectrum or eigenframe restriction. Each of the two actual physical signs is allowed separately.

Proof. Now $a,\theta\in[1/6,5/6]$. The balanced warm scalar increases with $b$, by

$$
f_{e^b,s}(1/2)=\frac{(1-e^{-\theta b})(1-e^{-ab})}{2(1+e^{-b})}.
$$

Convexity and symmetry of $e^{\theta b}+e^{ab}$ put its minimum at $b=3\log2$, $\theta=1/6$ or $5/6$, giving $f_{e^b,s}(1/2)\ge1/2-5\sqrt2/18>3/28$. The strict rational comparison uses $\sqrt2<99/70$, whose square follows from $9800<9801$. For $m_0=\min(a,\theta)$, $f_{e^B,s}(1/2)\ge1/2-e^{-m_0B}\ge1/2-1/256$. The exact ratio satisfies $0<(\alpha/C)B<1$, because $e^{aB}+e^{\theta B}>2$. Moreover

$$
H(1/2,1/2)=h(b)+B/2+\log(1+e^{-B}),\qquad
h(b)\le\log(17/4)<(9/4)\log2.
$$

The last inequality is $(17/4)^4<2^9$. Also $\log(1+e^{-B})/B<2^{-48}/(48\log2)<10^{-6}$ using $\log2>1/2$. Hence

$$
F_s(1/2,1/2)>3/28-1/256-3/64-10^{-6}. \tag{550.1}
$$

For $q\in[49/100,51/100]$, $v(q)=q^a(1-q)^\theta\le51/100$ by AM–GM, and

$$
|v'|=v|a/q-\theta/(1-q)|\le(51/100)(5/6)/(49/100)=85/98.
$$

The difference of two nonnegative quantities is at most their maximum in absolute value; this justifies this derivative bound. The exchanged powers have the same bound. Convexity gives $z^a+z^\theta\le z+1$, so $|f'_{z,s}|\le183/98$. Also $(\alpha/C)(b+B)<1+b/B\le13/12$. Moving both occupations by $1/100$ loses at most $(2\cdot183/98+13/12)/100$. Exact subtraction in (550.1) leaves

$$
4810037/588000000>1/125.
$$

Finally (548.1), $S(\rho)\ge0$ and $C\ge2$ give the claimed strict deficit. These bounds hold at every finite cold field in the displayed noncompact strip; no sampling or hidden field compactness is used. $\square$

## 551. The unchanged native norm derivative and the sector boundary

For the inherited native norm $N_p(X)=\|D^{1/(2p)}XD^{1/(2p)}\|_p$, put $g_p(B)=\sinh((1-1/p)B/2)/\sinh(B/(2p))$ and $u(\varepsilon)=\tfrac12\log(g_{s+\varepsilon}(B)/g_s(B))$. At $B=0$ use $g_p(0)=p-1$. The direct static derivative identity of §545 is unchanged:

$$
\left.\frac d{d\varepsilon}\log N_{s+\varepsilon}(e^{-u(\varepsilon)\mathcal L}X)\right|_0
=-\Phi_s(\rho)/(s^2\alpha).
$$

Thus the strict sectors give strict contraction at this physical gate. Sector invariance along an exponent-changing orbit is unproved, so no integrated global sharp norm/time equivalence follows. The conditions apply to each positive invertible input's own weighted density. They introduce neither a passive-memory entropy, a conditional-entropy substitute nor a full-input induction premise.

## 552. Provenance, independent scope and remaining original obligations

The existing Theory authorship and license remain. XI §§501,511,541 supply the normalization and weighted Hölder input; the all-real repeated-middle volume Lemma 3.1 supplies coefficient order; V §§299–302 supply a prior cold compact sector. This append adds the sharp balanced scalar entropy threshold and endpoint correction, the full-matrix all-real entropy sector, its parameter rectangle and same-density four-root consequence, and the wider entropy-unrestricted cold-field strip. It does not claim exhaustive disjointness from all previous sectors or external priority. In particular §549's all-real box has an entropy hypothesis; it does not extend #1315's entire entropy-unrestricted box to all real exponents. Section 550 has a colder threshold than #1315's fixed field pair.

Compact publication of the retained research source `wu/proof.txt` (SHA-256 `4f194d4f9ab8ea95a1473a491860f3866eee7324e18b8af54f8a9a28c80c2c3d`), independently reviewed in `wu-audit/audit.txt` (SHA-256 `4c930a6226279b5cb2d80ae91d152d67d60005c7724da51e11f103d25fca2335`). The caller marker pins these exact files before publication. The long source and audit remain byte-retained; the compact source preserves their physical inputs, entropy subtractions, loss and output quantifiers.

The supplied audit also checked the original Wu source directly and independently verified the inherited #1315 exact arithmetic and physical normalization. Its two editorial corrections are adopted here: $A_s(t)/C$ denotes the coefficient ratio, and §550's displayed domain is a noncompact cold-field strip. Analytic inequalities establish all continuum claims; finite diagnostics are corroboration. Densities outside these and earlier sectors, arbitrary mode counts/sign systems, and the unrestricted original Conjecture 3.14 and sharp norm/time iff remain unsettled. No Lean/kernel or frozen coverage is asserted. Original proof and audit bytes remain in persistent research storage; this publication uses one serial native writer, no Lean, Oracle or additional agent.

## 追加锚（本行以下为增补区）

## 553. Binary spectral curvature at equal attained fields

**theorem 553.1 (binary spectral curvature at equal attained fields).** For every $7/50<\beta<3\log(7/5)$ there is a faithful nonreal four-distinct-eigenvalue state for the actual equal-field two-CAR cubic Wu deficit. Every binary spectral direction has a strictly positive curvature quotient margin, and an explicit commuting multilevel direction has second variation less than $-1/25000000$. The original native deficit at that state exceeds $1/1000$.

Proof. The native model is Wu v1, Remark 3.15 and (3.54). The equal-field positivity source is Theorem 33.1, with inherited historical receipts cited below. The curvature comparison builds on Continuation X §§499–500.

```text
EXACT EQUAL-FIELD SPECTRAL-CUT OBSTRUCTION; SOURCE-SCOPE CORRECTION
12 December 2026

Status and answer to the iteration question
=========================================

No new positivity quantifier of original Wu (3.54) is claimed. The designated
immutable Theory pin already explicitly states the all-state, equal-attained-
field, s=3 theorem. The independently established result in this attempt is
the following obstruction to one proposed proof method, at equal actual
fields throughout the ENTIRE requested interval: positivity of EVERY binary
spectral curvature test, including every rank-two test, does not imply
positivity of the full commuting spectral Hessian. An explicit faithful,
nonreal, four-distinct-mass family proves this for every requested beta
(section 7). Sections 2-5 also give a single rational fixed state on a closed
nonzero-length temperature subinterval. Its original Wu deficit is strictly
positive. Thus neither a Wu counterexample nor a solution of an unsettled
positive-domain quantifier is being asserted.

The source-scope conflict is material. It is not a technical failure, a
reason to abandon the mathematical question, or an assertion that the
general all-sign/all-mode/all-real-exponent conjecture is solved.

1. Exact sources read and precedence
===================================

Shared checkout (read-only throughout):
 /Users/macstudio/omega/trureturing-source-theories
Verified HEAD:
 68de81b4275c9cbc3232c24d5fa666ec93ff3500

All paths in this section are relative to that checkout. SHA-256 values
are checked again by verify_exact.py.

[W] Jinsong Wu, Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods
Ornstein-Uhlenbeck Semigroups, arXiv:2610.33686v1,
 https://arxiv.org/html/2610.33686v1
cached in
 docs/develop/wu-phase-complete-orbit-20261205/occupation-parity/wu-v1.html
SHA256 c768edadc718c7dfeb924329388d0e4998c4abb45e113db4ca398b6ea13b1892.
Relevant original statements were read directly: entropy (2.1), energy
(2.4), Gibbs weights (3.21), signed recursion (3.25), one-mode map (3.26),
composition (3.27), Theorem 3.12, Conjecture 3.14, Remark 3.15 and
(3.54)-(3.55). The original source supplies the model, coefficient,
one-mode theorem and established tracial/crossing cases. Remark 3.15 asks
for every finite signed-spin system, every exchange-sign choice, every
real 1<s<infinity, every positive invertible x, and all actual biases
0<=beta_j<=beta. It does not itself prove that assertion.

[R] docs/develop/theory/ContextualSpacetimeQuantum/
 WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md
SHA256 d2047bbd334c0595677f9f6f2077ecd32a7d8542b64fe18eb852a3dcb6a92511.
Section 2 gives the physical directed cubic cells. Section 33.1,
Theorem 33.1 (theorem starts at line 3360 in this exact file),
explicitly states: every finite beta>=0, r=exp(beta/3), the signed CAR
jumps E01-E23 and E02+E13, the actual Gibbs density d_r tensor d_r,
every complex PSD X, native energy prefactor 9/8, BOTH entropy
subtractions, and alpha(r)=3(r^2-1)/[4(r^2+r+1)log r]. The deficit is
nonnegative, with exactly scalar equality. This is the SAME data as the
requested equal-upper-field problem, up to swapping the jump names.
Section 33.2 gives its upper-cone estimate and exact cover; section 33.3
records dependency and review receipts. In particular its stated hot
sector reaches beta=29/200, and its cold sector starts at r=6/5; the
claimed remaining-band closure is explicitly part of Theorem 33.1.
Corollary 34.7 subsequently uses that theorem without retracting it.

[X] docs/develop/theory/ContextualSpacetimeQuantum/
 WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_X.md
SHA256 bfe09f88ae3de290f9c5556803b703d842221e4b38213876eb606b0ede04aa2f.
Section 496, especially the paragraph starting at line 2905, still
attributes the entire equal-attained-cap result to [R], Theorem 33.1,
and records its four-slab receipt. Sections 498-500 give native
minimizer and Hessian conditions. Equations (500.2)-(500.4) supply the
normalization and commuting Hessian used below. Lemma 500.3 supplies
the uniform-to-distinct-mass comparison. Theorem 500.4 ALREADY supplies
the general phenomenon "all binary cuts pass but multilevel curvature
fails", at the FIXED UNEQUAL fields (3 log 2,12 log 2) and a small
real-exponent interval near 3. Theorem 500.5 supplies a different
spectral-only limitation. None of those is claimed here as a new method.

[XI] docs/develop/theory/ContextualSpacetimeQuantum/
 WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_XI.md
SHA256 b7a950fb8e5d66f419514c0ea57d06e055f4247e4ea4d7cbeb8e0ff5a4feb574.
Read the native normalization in section 501, realification scope in
sections 502, 511-520, and latest scope statements through section 552.
Section 501 is the density formula used below. The realification tax
and its sign do not supply a new unassisted two-mode proof. The latest
balanced-fibre statements at unequal fields do not retract [R] 33.1.

[A] docs/develop/theory/ContextualSpacetimeQuantum/
 WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md
SHA256 a5663347c8d36839c3ab93d2613a83d40563b8687ba7f778a8933f8bf8bbfa43.
Sections 2-4 give native real cells and the existing all-real
repeated-middle theorem; sections 11-16 give strictness, spectral
opening and local Gibbs results. Those already cover repeated-middle
and local hypotheses, and no first-existence claim for four-root
positive states is made here.

Scope of the source audit: these are ordinary mathematical manuscript
claims at the requested pin. This attempt did NOT independently rerun
all historical sectors or the 72,016-leaf certificate of [R] 33, and
does not confer Lean/kernel or official acceptance on them. Nevertheless
the literal source statement means the requested interval cannot be
advertised as an unclaimed equal-field positivity frontier at THIS pin.
If the coordinator withholds reliance on that theorem, its precise
unaccepted dependency must be identified before declaring a new closure.

The new scoped deduction below is a concrete equal-attained-field
continuum obstruction inside the requested interval. It adapts the
inherited Hessian and comparison mechanism of [X] 499-500; its frame,
masses, physical field interval and exact separation are new in this
attempt. A targeted search of the pinned Wu manuscripts found the
binary/multilevel separation in [X] 500.4 only at the unequal fields
specified above. No exhaustive external-priority claim is made.

2. The precise obstruction theorem, with all quantifiers
======================================================

For EVERY real r in the closed interval

 I_r=[12999/10000,13001/10000],

set beta_1=beta_2=beta=3 log r, s=3, and use occupation order
00,01,10,11. Define e=|0><1|, Z=diag(1,-1),

 J_w=e tensor I=E02+E13,
 J_c=Z tensor e=E01-E23,
 N_j=J_j^* J_j, P_j=J_j J_j^*,
 d_r=diag(1,r^3)/(1+r^3), D_r=d_r tensor d_r,
 K_V(X)={V^*V,X}/2-V^*XV,
 L_r=2 sum_j (K_Jj+r^3 K_Jj*)/(1+r^3),
 G_r=D_r^(1/6),
 alpha(r)=3(r^2-1)/[4(r^2+r+1)log r].

For EVERY faithful density rho define the original normalized deficit

 Phi_r(rho)=E_r(rho)-alpha(r) Drel(rho||D_r),                 (1)
 E_r(rho)=9/[4(1+r^3)] sum_j {
   r^3 Tr(rho P_j)+Tr(rho N_j)
   -r^2 Tr(rho^(2/3) J_j rho^(1/3) J_j^*)
   -r Tr(rho^(1/3) J_j rho^(2/3) J_j^*) }.

Here Drel=Tr(rho log rho)-Tr(rho log D_r), with natural logarithms.
This is precisely Wu's (3.54) deficit divided by T: for
X=G_r^(-1) rho^(1/3) G_r^(-1) one has T=Tr[(G_r X G_r)^3]=1 and
E=9/8 Tr[(G_r X G_r)^2 G_r L_r(X) G_r].

There is ONE fixed density rho_*, independent of r, given explicitly
in section 3, with all the following properties for EVERY r in I_r:

(i) rho_* is faithful, nonreal and has four distinct eigenvalues;
    [rho_*,D_r]!=0. Every X_r=G_r^(-1)rho_*^(1/3)G_r^(-1) is a
    complex positive invertible input of the original unassisted model.

(ii) For EVERY orthogonal projection P with 0<rank(P)<4 and
     [P,rho_*]=0, put a_P=Tr(rho_* P),
     H_P=rho_*(P-a_P I). Then

     D^2 Phi_r(rho_*)[H_P,H_P]
           > (1/20000) a_P(1-a_P) > 0.                    (2)

     Thus every binary spectral test passes, including ALL rank-two
     tests, all rank-one tests and their complements.

(iii) A single explicit nonbinary Hermitian trace-zero commuting
      direction H_* nevertheless satisfies

      D^2 Phi_r(rho_*)[H_*,H_*] < -1/20000.                (3)

(iv) The literal original normalized deficit is positive, uniformly:

      3/50 < Phi_r(rho_*) < 2/25.                         (4)

The whole interval lies in beta>7/50 and exp(beta/3)<7/5. For example,
r_min>5/4, log(5/4)=2 atanh(1/9)>2/9, so beta>2/3>7/50;
r_max<7/5 is rational. Approximate beta interval: 0.786862 to 0.787324.

In particular, the implication

  "all commuting binary-cut second variations are nonnegative"
       => "all commuting second variations are nonnegative"

is FALSE even at the actual equal upper fields inside the nominated
interval, with the native coefficient, CAR minus sign, and faithful
four-distinct-root inputs. This theorem does not rule out using cuts
together with the full first-order/full-Hessian conditions, a different
rank-two energy comparison, or a complete proof of Wu's inequality.

3. Exact state and tangent (no floating-point data in the certificate)
===================================================================

Let

       1  [      0   -78985  -157189   185905 ]
 A= ------[  78985        0    16376    55836 ].
    100000[ 157189   -16376        0    38097 ]
          [-185905   -55836   -38097        0 ]

Set O=(I-A)(I+A)^(-1), V=diag(1,i,1,i), and U=VO.
A is real skew-symmetric, so I+A is invertible and O is exactly real
orthogonal. Thus U is exactly unitary. Define

 epsilon=1/10^8,
 x_i=1+i epsilon (i=0,1,2,3), T=sum_i x_i^3,
 p_i=x_i^3/T,
 rho_*=U diag(p_0,p_1,p_2,p_3) U^*,
 f=(-10085,9797,-9912,10200)/10000,
 f_c=f-(sum_i p_i f_i) 1,
 H_*=U diag(p_i (f_c)_i) U^*.

All p_i are positive and strictly increasing. They give four distinct
positive roots of rho_* and also of M=rho_*^(1/3). H_* is nonzero,
Hermitian, traceless and commutes with rho_*. The path rho_*+tH_*
is faithful for sufficiently small positive AND negative t. It realizes
the actual physical input path X_r(t)=G_r^(-1)(rho_*+tH_*)^(1/3)G_r^(-1).

The exact (O diag(p) O^t)_01 entry is nonzero, as checked rationally.
Conjugation by V makes this entry purely imaginary and nonzero. Since
(D_r)_00!=(D_r)_01 for r>1, nonreality and [rho_*,D_r]!=0 follow.

4. Proof of the curvature separation
===================================

For the real frame O, put

 w^j_ik=|(O^t J_j O)_ik|^2,
 W_ik=w^w_ik+w^c_ik, B=W+W^t,
 L_ik=-B_ik for i!=k, L_ii=sum_(k!=i) B_ik.

The phase V leaves J_w unchanged and multiplies J_c by a scalar phase,
so these are also exactly the squared weights of U, with the original
cold minus sign. In particular these are physical common-frame weights,
not arbitrary graph or transport variables.

For a real nonconstant g, let

 R0(g)=g^t L g / [sum_i g_i^2-(sum_i g_i)^2/4].             (5)

Exact rational matrix arithmetic on A above gives

 R0(f) < 105695/100000 = 1.05695,
 R0(1_S) > 105734/100000 = 1.05734                         (6)

for EVERY nonempty proper S subset {0,1,2,3}. Complements give the
same quotient. The seven masks 1,...,7 on the low three bits exhaust
these up to complements. Their approximate values, only for orientation,
are 2.000405, 2.043293, 2.789798, 2.024794, 1.057340,
2.204928, 2.000930. All seven inequalities in (6) are rational;
verify_exact.py reconstructs O, both signed jumps, W and L from scratch
and tests them without floating-point arithmetic. exact-result.json
contains the exact seven fractions and the exact fraction R0(f).

We rederive the native Hessian to fix its coefficient and quantifiers.
On the commuting path p_i(t)=p_i(1+t g_i), sum_i p_i g_i=0,

 (p_i(t)^(2/3)p_k(t)^(1/3))''|_0
       =-(2/9)p_i^(2/3)p_k^(1/3)(g_i-g_k)^2.

The pure energy and Gibbs field terms are affine in t. Differentiating
the remaining entropy term gives sum_i p_i g_i^2. Hence

 D^2 Phi_r[H_g,H_g]=E_(p,r)(g)-alpha(r) Var_p(g),           (7)

 E_(p,r)(g)=sum_(j,i,k)
  [r^2 p_i^(2/3)p_k^(1/3)+r p_i^(1/3)p_k^(2/3)]
  *w^j_ik*(g_i-g_k)^2/[2(1+r^3)],

 Var_p(g)=min_b sum_i p_i(g_i-b)^2,
 H_g=U diag(p_i[g_i-sum_k p_k g_k]) U^*.

This is [X] (500.4), specialized here without an exponent change.
At uniform masses p_i=1/4, its energy/variance quotient is

 R_(unif,r)(g)=h(r) R0(g),
 h(r)=(r+r^2)/[2(1+r^3)].                                 (8)

Put lambda=(1+3 epsilon)^3. Since

 1/(4 lambda)<=p_i<=lambda/4,
 1/(4 lambda)<=p_i^(2/3)p_k^(1/3)<=lambda/4,

positive-cell comparison and the variational formula for Var show,
for EVERY real nonconstant g,

 lambda^(-2) h(r)R0(g)
    <= E_(p,r)(g)/Var_p(g)
    <= lambda^2 h(r)R0(g).                                (9)

Centering g separately for the two masses causes no difficulty: the
energy is translation invariant and the variance is its stated minimum.
This is precisely the inherited comparison mechanism [X] Lemma 500.3,
with the present smaller epsilon and new frame. Exact fractions give

 lambda^2 < 1000001/1000000,
 Var_p(f)>99/100.                                         (10)

The temperature comparison is continuous, not sampled. Define

 tau(r)=alpha(r)/h(r)
  =3(r^2-1)(r^2-r+1)/[2r(r^2+r+1) log r].                 (11)

Let u=(log r)/2>0. Then

 tau(r)=[sinh(u)/u]^2 [3u coth(3u)].

Both factors strictly increase: u cosh(u)-sinh(u)>0 and
sinh(y)cosh(y)-y>0 for positive arguments, by differentiation from zero.
Also

 h'(r)=-(r-1)(r+1)^3/[2(1+r^3)^2]<0.

Endpoint rational logarithm enclosures therefore prove, for EVERY
r in I_r,

 105710/100000 < tau(r) < 105719/100000,
 h(r)>467/1000.                                          (12)

Combining (6), (9), (10), (12) gives the explicit reserves

 (467/1000)*[(105734/100000)/(1000001/1000000)
                         -105719/100000] > 1/15000,
 (467/1000)*[105710/100000
                   -(1000001/1000000)*(105695/100000)] > 1/15000. (13)

Consequently every binary quotient exceeds alpha+1/15000, whereas
the f quotient is below alpha-1/15000. Formula (7), Var_p(f)>99/100,
and (99/100)/15000>1/20000 prove (2)-(3), including their stricter
than claimed reserves. Since p has simple spectrum, every commuting
projection is exactly a sum of its eigenprojections. Thus the seven
checked binary masks and their complements cover ALL the projections
quantified in (ii); no selected rank-two cut is substituted for them.

Negative second variation rules out a local or global minimum. Even
without stationarity, the two-sided Taylor average at +/-t is strictly
below the center for sufficiently small t. This is only an exclusion
certificate; it does not assert that the physical deficit is negative.

5. Direct native positive-deficit check on the whole interval
===========================================================

This part independently verifies (4), without invoking [R] 33.1.
Let n=sum_(i,k) p_k W_ik. Native directed cells give exactly

 E_r=9/[4(1+r^3)T] sum_(i,k)
                 (r x_i-x_k)^2(r x_i+x_k) W_ik,
 Drel=sum_i p_i log p_i+2 log(1+r^3)-3(log r)n.             (14)

All r_min*x_i-x_k are positive, so every numerator in the energy
increases in r. Let C(r) denote the sum in (14). Then

 9 C(r_min)/[4(1+r_max^3)T] <= E_r
      <=9 C(r_max)/[4(1+r_min^3)T].

Enclose the fixed spectral-log sum with exact logarithm bounds.
For Drel use its lower bound with +2 log(1+r_min^3) and
-3(log r_max)n, and its upper bound with +2 log(1+r_max^3) and
-3(log r_min)n. These are valid because n>=0.
For alpha a sufficient lower/upper enclosure is obtained directly
from its positive formula by opposite endpoint choices in numerator
and denominator. All lower factors here are strictly positive.
Substitution into E-alpha Drel gives Phi>3/50 and Phi<2/25
by exact rational arithmetic in verify_exact.py.

For any rational q>0, logarithms are enclosed as follows. Reduce
q=2^k y with 1<=y<=2 and integer k. For z=(y-1)/(y+1),

 S_N(y)=2 sum_(j=0)^(N-1) z^(2j+1)/(2j+1),
 S_N(y)<=log y<=S_N(y)+2z^(2N+1)/[(2N+1)(1-z^2)].         (15)

Use N=64 for y and for 2; reverse endpoints when multiplying by
negative k. Formula (15) is just the positive atanh series and its
geometric tail. Thus every inequality, including the temperature
endpoint comparisons, uses finite rational arithmetic with a proved
tail, not numerical logarithms or sampled temperatures.

A separate exact complex-matrix contraction at r=13/10 checks (14)
against the literal transported native generator. With M=U diag(x)U*,

 B_r(M)=sum_j [{N_j,M}+r^3{P_j,M}
               -2r J_j^* M J_j-2r^2 J_j M J_j^*]/(1+r^3),

the checker proves the exact identity
 (9/8)Tr[M^2 B_r(M)]/T = E_r.
This independently checks the native energy prefactor and the complex
CAR signs; the analytic derivation above establishes the whole interval.

6. Replay, boundaries and retained artifacts
==========================================

In this research directory run, with assertions enabled,

 python3 -B verify_exact.py

The executed result was PASS; exact-result.json records the assertion
count, including the section 7 analytic extension. Core certificate
arithmetic uses Python's fractions.Fraction. SymPy 1.14.0 performs only
the final independent literal complex-matrix identity. exact-result.json
records the exact fractions and source hashes. discover.py and
discovery.txt preserve the numerical search that suggested the frame;
the proof and exact checker do not depend on rerunning that search.

The original positivity question is not weakened or replaced: beta_j=beta
are the actual fields, s=3, the sign is CAR, X_r is positive invertible,
and the coefficient is precisely Wu (3.55). This result proves a
limitation of binary spectral-curvature inference on those actual data.
It neither solves an additional original positivity quantifier nor
invalidates [R] Theorem 33.1, and it does not establish any new norm/time
quantifier of Conjecture 3.14.

Attribution: Wu supplies the original mathematical target and physical
normalization. [X] 499-500 supplies the Hessian/cut architecture, mass
comparison and earlier unequal-field separation. The present single
Codex worker supplies the equal-field rational frame, continuous
temperature separation, faithful complex fixture, direct native-value
enclosure, and exact replay. No further agent, Oracle, external review,
Lean/kernel build, repository mutation, worktree or publication occurred.

All research sources and evidence are retained in this durable research
directory; the runner envelope and its supporting copies are also placed
in the explicitly supplied attempt directory. No worktree, downloaded
package or large temporary build product was created.

7. Stronger analytic obstruction on the ENTIRE requested beta interval
====================================================================

This section extends the preceding fixed-state example by a simpler
parameter-dependent family. It supersedes the smaller field scope for
the method obstruction, without adding a new positivity claim for (3.54).

THEOREM. For EVERY real beta satisfying

        7/50 < beta < 3 log(7/5),                           (16)

take both actual fields equal to beta, r=exp(beta/3), s=3, and EXACTLY
the original D_r, L_r, alpha(r), Phi_r and CAR jumps of section 2.
The explicitly defined state rho_beta below is faithful, nonreal, has
four distinct eigenvalues and does not commute with D_r. For EVERY
nontrivial orthogonal projection P commuting with rho_beta,

 D^2 Phi_r(rho_beta)[rho_beta(P-a_P I),rho_beta(P-a_P I)]
             > a_P(1-a_P)/25000000,
 a_P=Tr(rho_beta P).                                      (17)

Nevertheless its explicit nonbinary commuting H_beta satisfies

 D^2 Phi_r(rho_beta)[H_beta,H_beta] < -1/25000000,           (18)
                  Phi_r(rho_beta)>1/1000.                 (19)

Thus every rank-one, rank-two and rank-three spectral-cut curvature
test passes with a uniform positive quotient margin on the ENTIRE
requested beta interval, while an actual commuting spectral direction
has negative curvature with a uniform negative second-variation bound.
Each such state also has a relatively open neighborhood in the full
complex trace-one Hermitian state space with the same strict signs.
No equality constraint on the neighborhood's eigenvectors is asserted.

Construction. Put h=h(r) and tau=tau(r) as in (8),(11), and define

 u=tau-1,
 k=1-u/2-3u^2/32,
 t=(arccos k)/2,
 R_theta=[[cos theta,-sin theta],[sin theta,cos theta]],
 O_beta=R_(pi/4) direct-sum R_(pi/4+t),
 U_beta=diag(1,i,1,i) O_beta,
 epsilon=u^2/10^6,
 x_i=1+i epsilon (i=0,1,2,3), p_i=x_i^3/(sum_j x_j^3),
 rho_beta=U_beta diag(p_i) U_beta^*,
 f_beta=(1,-1,k,-k),
 f_c=f_beta-(sum_i p_i(f_beta)_i)1,
 H_beta=U_beta diag(p_i(f_c)_i) U_beta^*.                   (20)

The square roots implicit in the angle can, equivalently, be specified
algebraically: cos(pi/4+t)=sqrt((1-sqrt(1-k^2))/2), and
sin(pi/4+t)=sqrt((1+sqrt(1-k^2))/2), with positive square roots.

Parameter bounds. Monotonicity of tau proved in section 4 gives tau>1.
The rational atanh enclosure (15) gives

 tau(7/5)<11/10,
 tau(157/150)>1+17/10000.                                 (21)

Since exp(beta/3)>1+beta/3>157/150 on (16),

 17/10000 < u < 1/10,
 9/10 < k < 1,
 0<epsilon<10^(-8),
 h(r)>h(7/5)=35/78>2/5.                                  (22)

These make every definition in (20) unambiguous. The first block of
rho_beta has real off-diagonal entry (p_0-p_1)/2 before the phase
diag(1,i,1,i), so afterward this entry is nonzero and imaginary.
It connects distinct Gibbs weights. This proves the stated nonreality
and failure to commute with D_r. All masses are distinct and positive;
X_beta=G_r^(-1)rho_beta^(1/3)G_r^(-1) is positive invertible and T=1.

Exact physical graph. Transform BOTH original jumps by the same O_beta.
The warm off-block jump is R_t; the two cold diagonal blocks are
R_(pi/4)^t e R_(pi/4) and -R_(pi/4+t)^t e R_(pi/4+t).
The cold minus sign has been retained in this literal transformation.
The off-diagonal entries of B=W+W^t are therefore exactly

 B01=1/2,             B23=1-k^2/2,
 B02=B13=(1+k)/2,     B03=B12=(1-k)/2.                    (23)

The phase in U_beta preserves these weights as before. This derivation
uses the actual CAR jumps, not a relaxation or a replacement sign.

For the Laplacian L of (23), the warm vector (1,1,-1,-1) has
eigenvalue 2. On vectors (a,-a,b,-b), L is the matrix

                   [ 2       -k    ]
                   [-k     3-k^2  ].

Thus f_beta is an exact eigenvector with eigenvalue

                  ell=2-k^2,

and the other eigenvalue there is 3. The graph eigenvalues are
0,2,2-k^2,3. The binary graph quotients (5) are:

 singleton 0 or 1, or its complement: 2;
 singleton 2 or 3, or its complement: (8-2k^2)/3;
 cut {0,1}|{2,3}: 2;
 cut {0,2}|{1,3}: C=5/2-k-k^2/2;
 cut {0,3}|{1,2}: 5/2+k-k^2/2.

For 9/10<k<1 their minimum is C<2. Substituting (20) gives
the exact polynomial gaps

 tau-ell = u^2/16+3u^3/32+9u^4/1024 > u^2/16,
 C-tau = u^2[1/16-3u/64-9u^2/2048] > u^2/20.             (24)

The last bound follows on 0<u<1/10 by substituting 1/10 into the
two negative terms. These are algebraic identities and inequalities,
not fitted eigenvalues.

Passage to four distinct masses. With lambda=(1+3epsilon)^3,
the positive-cell and variance comparison (9) applies to this exact
frame, for every real nonconstant g. Finite binomial coefficients give

 lambda^2<1+20epsilon=1+u^2/50000,
 lambda<1+10epsilon.                                     (25)

Let xi=u^2/50000. Since C<2, for EVERY binary g one gets

 E_(p,r)(g)/Var_p(g)-alpha
    >=h[C/(1+xi)-tau]
    > h[C-tau-2xi]
    > h u^2/25.                                         (26)

Here 1/(1+xi)>1-xi and 1/20-2/50000>1/25. For f_beta,
ell<2 and the other half of (9) gives

 alpha-E_(p,r)(f_beta)/Var_p(f_beta)
    >=h[tau-(1+xi)ell]
    >h[u^2/16-2xi]
    >h u^2/25.                                          (27)

The variance comparison gives

 Var_p(f_beta)>lambda^(-1)(1+k^2)/2>9/10.                 (28)

Consequently all binary second variations have the surplus in (26),
and the f_beta second variation is below -(9/10)h u^2/25. Finally,

 (9/10)(2/5)(17/10000)^2/25 > 1/25000000                 (29)

by exact integer arithmetic. Equations (7),(22),(26)-(29) prove
(17)-(18). Since p is simple, the list of binary cuts is exhaustive
for ALL commuting orthogonal projections. Every H used here is a
two-sided faithful trace-zero physical path, as in section 4.

Direct native positive sign. We prove (19), rather than inferring it
from [R] 33.1 or from any auxiliary entropy budget. At rho_0=I/4,
native substitution in (1) gives exactly

 E_r(rho_0)=(9/4)(1-2h),
 Drel(rho_0||D_r)=2 log cosh(beta/2).

One has alpha<=1/2: compare coefficients in
3 sinh l <= l(1+2 cosh l) for l=log r>0, which is the
formula for alpha in [R] (33.3). Let v=beta/6. The rational inequality

 ((1+(7/5)^3)^2)/(4(7/5)^3) < 64/49

implies cosh(beta/2)<8/7 throughout (16). Since
cosh(3v)-cosh(v)=2 sinh(2v)sinh(v)>=4v^2,

 1-2h >= 7 beta^2/72.

Also log cosh y<=y^2/2, by tanh y<=y and integration. Hence

 Phi_r(rho_0)>7 beta^2/32-beta^2/8=3 beta^2/32.            (30)

For completeness, the perturbation estimate needed here is elementary
and uniform in the frame. Put delta=(lambda-1)/4<(5/2)epsilon.
Every p_i and every p_i^(2/3)p_j^(1/3) differ from 1/4 by at most
delta. Each jump has squared-entry sum 2. The energy expression (1)
therefore gives, using r+r^2<=1+r^3,

 |E_r(rho_beta)-E_r(rho_0)|<=18delta<45epsilon.            (31)

All p_i lie in [1/5,1/3], where |(x log x)'|<1. Moreover all
eigenvalues of D_r lie in (1/16,1), so ||log D_r||<3,
using log 2<3/4. The spectral trace changes by at most 4delta,
and the Gibbs term changes by at most 12delta. Thus

 |Drel(rho_beta||D_r)-Drel(rho_0||D_r)|<=16delta,
 |Phi_r(rho_beta)-Phi_r(rho_0)|<65epsilon<80epsilon.        (32)

Here the trace norm of rho_beta-rho_0 is at most 4delta. Combining
(22),(30)-(32) gives the fully explicit rational bound

 Phi_r(rho_beta)
    > (3/32)(7/50)^2-80*10^(-8) > 1/1000.                (33)

This proves (19) for EVERY beta in (16), independently of the
published all-state theorem. Negative curvature is therefore genuinely
a method obstruction at positive native-deficit states.

The neighborhood assertion follows from simple spectrum, finite many
binary eigenprojections, and strictness of (17)-(19). Locally choose
the simple eigenvectors continuously up to phases, carry f_beta along
that frame, and use the continuous faithful Hessian. All conditions
persist in a sufficiently small full complex neighborhood for each
fixed beta. No uniform numerical neighborhood radius is claimed.

Exact verification of this analytic extension is included in
verify_exact.py: the generic Laplacian eigenvector identity, all seven
binary quotient identities, both polynomial gap identities, rational
endpoint logarithms, binomial bounds, and uniform reserves are checked
symbolically or by rational arithmetic. These checks supplement the
continuum proof above and require no temperature sampling.

Newly settled condition: for EVERY original beta in the specified
remaining interval, binary spectral Hessian tests fail to characterize
the commuting spectral Hessian, even at faithful nonreal four-root
inputs with strictly positive original deficit. Newly settled original
universal positivity quantifier: NONE. The stronger separation is a
repo-derived extension of [X] 500.3-500.4 to the entire equal-field
interval; the original Wu sign and all-state equal-field theorem retain
the exact attribution and acceptance limitations in section 1.
```

$\square$

## 554. Source and scope of the append

The native model is Wu v1, Remark 3.15 and (3.54). The equal-field positivity source is Theorem 33.1, with inherited historical receipts cited below. The curvature comparison builds on Continuation X §§499–500.

The mathematical proof and its independent audit have SHA-256 digests `b5c959b131acb88570d3fa57aa6f230a89ab4a029f6957f33cb3f6018a15fff0` and `80a3928c4044ec3084d11cce2afadd3e088344ab38490e42113f41c5a45e0db4`. Theorem 33.1 of the cited earlier volume covers the equal-field cubic inequality itself. The original unequal-field, arbitrary-mode, exponent and time quantifiers remain active research questions.

## 追加锚（本行以下为增补区）

## 555. The two-CAR cubic critical cap

**theorem 555.1 (the two-car cubic critical cap).** For two actual finite CAR fields, the original complex-matrix cubic Wu deficit is nonnegative for every positive input exactly for caps at least the critical cap. The critical-cap graph is symmetric and locally Lipschitz on finite field squares. Above the threshold the scalar ray is the unique equality ray. When the threshold exceeds the maximum field a faithful nonscalar equality state attains first contact, with the stationary and Hessian conditions specified in the proof.

Proof. The argument retains the original physical model and the quantified bounds below.

```text
WU v1 (3.54), TWO ACTUAL SIGNED CAR MODES, s=3
A locally Lipschitz critical-cap graph and a faithful first-contact reduction
12 December 2026

RESULT AND SCOPE

For two arbitrary finite actual log fields b=(b_w,b_c)>=0 there is a finite
critical cap c(b)>=max(b_w,b_c). It is symmetric and Lipschitz on every
finite square of actual fields. The original, unmodified cubic Wu inequality
holds for EVERY complex PSD 4-by-4 input at cap beta if and only if beta>=c(b).
At beta>c(b), equality consists exactly of the scalar ray. At beta=c(b),
any additional equality input is faithful, stays uniformly away from the
scalar ray on finite field bands, and satisfies the full stationary and
positive-semidefinite-Hessian conditions. If c(b)>max(b_w,b_c), such an
additional equality input necessarily exists.

We prove a fixed-compact-set formula for c, including the singular input
boundary, and a precise first-contact alternative for movable unequal fields
at their attained cap. Formula (5.5) also gives a uniform sufficient cap on
every finite actual-field band, explicitly in the inherited local radius,
using the new elementary coercive estimate (5.6). This is a faithful
reduction and a cap quantifier,
not a proof that c(b)=max(b_w,b_c) for all separated fields. In particular,
no new attained-cap rectangle is claimed. The substantive new condition is
that any failure of continuation of scalar-only equality must first produce
a faithful, nonscalar, globally nonnegative stationary zero in the explicitly
localized compact witness domain of section 7 below. Uniform local Hessian
information alone does not eliminate that remaining global condition.

1. EXACT SOURCES, ANTECEDENTS, AND ATTRIBUTION

All shared sources were read using git show, without changing a repository:
 repository: /Users/macstudio/omega/trureturing-source-theories
 exact immutable pin: 8a6bc2931828defef1987185b4e2f15b878c2f7f
 command: GIT_NO_LAZY_FETCH=1 GIT_OPTIONAL_LOCKS=0 git -C REPOSITORY
          show 8a6bc2931828defef1987185b4e2f15b878c2f7f:PATH
The byte-exact extracted manuscripts and their SHA-256 hashes are in
sources/ and source-evidence.json. These are read evidence, not new editions.

[W] Jinsong Wu, Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods
Ornstein-Uhlenbeck Semigroups, arXiv:2610.33686v1,
https://arxiv.org/html/2610.33686v1. The pinned cached original is
 docs/develop/wu-phase-complete-orbit-20261205/occupation-parity/wu-v1.html
 SHA256 c768edadc718c7dfeb924329388d0e4998c4abb45e113db4ca398b6ea13b1892.
Directly checked: (3.26), (3.27), Conjecture 3.14, (3.53), Remark 3.15,
(3.54), (3.55). Remark 3.15 permits independently chosen actual log odds
0<=b_j<=beta. Its beta need not be attained. This distinction is essential.
The two-mode cubic result here does not imply that all-sign/all-mode,
all-exponent premise of the remark.

[R] docs/develop/theory/ContextualSpacetimeQuantum/
 WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md
 SHA256 d2047bbd334c0595677f9f6f2077ecd32a7d8542b64fe18eb852a3dcb6a92511.
Theorem 33.1 (starts at line 3360) already proves every complex PSD input
at two equal attained finite fields, including scalar-only equality and
strictness for nonzero singular inputs. It is an antecedent, not new work.
Theorem 32.8 (line 3304) gives a single strict relative Gibbs neighborhood
for arbitrary actual fields and caps in a fixed finite band. For two CAR
modes its first-chaos norm-ratio hypothesis is automatically one; the
argument is spelled out in Theorem 34.6 (line 3870). The transverse Hessian
and optimized first-chaos quartic, not a positive definite full deficit
Hessian, supply that neighborhood. Lemma 32.1 gives the exact quadratic
detuning coefficient. Corollary 34.7 (line 3883) already gives a uniform
near-diagonal unequal-field all-matrix strip on every finite band. Neither
that strip nor its elementary cap-monotonic extension is claimed as new.
Proposition 34.4 and Corollary 34.5 give support opening and a root floor.
Sections 35-38 give repeated-middle, four-root, and moving cold-marginal
extensions, with their restrictions. In particular section 38 is not the
unrestricted all-matrix theorem at the separated pair (r,R)=(2,16).

[A] docs/develop/theory/ContextualSpacetimeQuantum/
 WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md
 SHA256 a5663347c8d36839c3ab93d2613a83d40563b8687ba7f778a8933f8bf8bbfa43.
Definitions 2.1-2.2 and Lemmas 3.1-3.2 give the signed jumps, both entropy
subtractions, strictly decreasing cap coefficient, and directed cells.
The full real-exponent repeated-middle family is already proved there.

[X], [XI] are the same directory's signed-cold spectral-transfer
continuations X and XI. X sections 498-500 already give necessary native
minimizer and Hessian conditions and a binary-cut obstruction. XI through
section 553 includes the latest entropy/occupation sectors and an equal-field
binary-cut obstruction. We do not repeat those results. XI sections 541 and
551 give the density normalization and unchanged native static clock.

The present deductions are sections 3-7: the fixed common compact quotient,
its Lipschitz regularity, the global critical-cap graph, equality criteria,
and their exact field-path first-contact alternative. Their novelty claim
is scoped to the specified sources, not an exhaustive literature-priority
claim. We inherit the stated ordinary mathematical results of [R]; we did
not rerun its historical 72,016-leaf certificate or claim an independent
formal verification of those antecedents. No Lean, Oracle, extra agent,
worktree, repository write, or publication is used in this attempt.

2. THE UNCHANGED PHYSICAL FUNCTIONAL

Use occupation order 00,01,10,11, ordinary trace, natural logarithms, and
 e=|0><1|, Z=diag(1,-1), J_w=e tensor I, J_c=Z tensor e.
These are actual signed CAR jumps. For j=w,c put
 t_j=exp(b_j/3), a_j=1/(1+exp(b_j)), d_j=diag(a_j,1-a_j),
 D_b=d_w tensor d_c, G_b=D_b^(1/6), M=G_b X G_b,
 K_J(X)={J*J,X}/2-J*XJ,
 L_b=sum_j 2a_j K_{J_j}+2(1-a_j)K_{J_j*}.
Let f(u)=u log u, f(0)=0, and set
 T=Tr M^3,
 H_b(X)=Tr f(M^3)-f(T)-Tr(M^3 log D_b),
 E_b(X)=(9/8)Tr(M^2 G_b L_b(X) G_b),
 Delta_{b,beta}(X)=E_b(X)-A(beta)H_b(X),                    (2.1)
 A(v)=9 sinh(v/6)sinh(v/3)/(2v sinh(v/2)), A(0)=1/2.
Thus for t=exp(v/3)>1,
 A(v)=9(t^2-1)/(4v(t^2+t+1)).
Use the continuous value at zero throughout. A is strictly decreasing,
A'(v)<0 for v>0, and tends to zero at infinity: indeed
 1/A(v)=(2v/9)(coth(v/6)+coth(v/3)).                        (2.2)
The positivity of its derivative follows from sinh(x)cosh(x)>x. Its value
at zero is 2 and its asymptotic slope is 4/9. A is smooth at zero, with
 A(v)=1/2-v^2/108+O(v^4).

All three functionals in (2.1) are homogeneous of degree three in X.
For nonzero X, rho=M^3/T gives
 H_b(X)=T D_rel(rho || D_b)>=0,                            (2.3)
with equality exactly when X is scalar. Both entropy subtractions in
(2.1) are essential to (2.3). At X=0 all functionals are zero.

For any complex eigenframe of M with roots x_i>=0,
 E_b(X)=sum_{j,i,k} gamma_j |(U*J_j U)_{ik}|^2
                  (t_j x_i-x_k)^2(t_j x_i+x_k),
 gamma_j=9/[4(1+t_j^3)].                                  (2.4)
In particular E>=0, and E=0 only on the scalar ray. To see the last assertion
without a spectral-gap assumption, every zero summand in (2.4) implies
(t_j x_i-x_k)(U*J_j U)_{ik}=0; if t_j x_i+x_k=0 the same conclusion holds.
Hence t_j M J_j-J_j M=0. The modular relation G_b J_j G_b^(-1)=t_j^(-1/2)J_j
gives
 t_j M J_j-J_j M=t_j^(1/2)G_b[X,J_j]G_b.
Thus X commutes with both jumps and, being Hermitian, their adjoints.
J_w and its adjoint generate M_2 tensor I. Multiplication of J_c by Z tensor I
then gives I tensor e, so the full generated algebra is M_4(C). Its commutant
is scalar. This argument includes every singular and repeated-root input.

Conjugating both X and jumps by diag(1,1,1,-1) gives the backward convention
J_w=e tensor Z, J_c=I tensor e in [R] sections 35-36. D commutes with this
unitary. Removing a minus sign at fixed input is not part of the argument.
Mode interchange uses the fermionic swap
 |n_w,n_c> -> (-1)^(n_w n_c)|n_c,n_w> in that backward convention; it swaps
the jumps, and swaps the factors of D. This proves symmetry in b_w,b_c.

3. ONE FIXED COMPACT SET, WITH A STRICT SCALAR COLLAR

Fix any finite B>0 and write P_B=[0,B]^2, b_*=max(b_w,b_c). Normalize inputs
on the fixed compact slice
 S={X>=0: Tr X=4}.
Theorem 32.8 of [R], at caps beta=b_* in [0,B], yields a common radius rho_B
on the centered chart Tr(D_b X)=1. Here its CAR first-chaos norm ratio is
one: the four Hermitian components of the Wick lowering letters
C_w=e tensor Z, C_c=I tensor e anticommute and square to I, so V^2=mI and
||V||^2=Tr(D_b V^2). Its quartic term handles the saturated flat directions.
For ||X-I||_op<=s<1, c=Tr(D_b X) satisfies |c-1|<=s and
 ||X/c-I||_op <= 2s/(1-s).
Choose once and for all 0<s_B<1 with 2s_B/(1-s_B)<rho_B. Homogeneity gives
 Delta_{b,b_*}(X)>0 for 0<||X-I||_op<=s_B, all b in P_B.     (3.1)
This is not obtained from a strictly positive full Hessian; that Hessian is
flat along the colder first-chaos directions. The inherited nonlinear
quartic control is the necessary ingredient.

Put K_B={X in S: ||X-I||_op>=s_B}. It is nonempty and compact. On K_B define
 R(b,X)=E_b(X)/H_b(X), q_B(b)=min_{X in K_B} R(b,X).          (3.2)
The minimum exists. Moreover q_B(b)>0 and its minimum over P_B is positive:
H>0 on this compact domain by (2.3), and E>0 there by (2.4). No faithfulness
or eigenvector restriction has been imposed on K_B.

Both R and q_B are uniformly Lipschitz in b on this fixed square. Here is
the boundary regularity justification, including singular inputs. G_b and
log D_b are smooth with bounded derivatives on a slightly larger finite
field rectangle. On S, M and its parameter derivatives are bounded. The
function h(x)=3x^3 log x, h(0)=0, has h'(0)=0 and a continuous bounded first
derivative on any bounded nonnegative interval. It admits a C^1 extension
across zero. For a Hermitian matrix path, the trace derivative is
 d Tr h(M)=Tr(h'(M)dM), including ties and zeros, as follows from continuous
divided differences (or polynomial approximation of h'). This derivative
is bounded uniformly on the compact domain. Further T stays bounded away
from zero: if d_min=min_{b in P_B}lambda_min(D_b)>0, then
 Tr M>=4 d_min^(1/3) and Tr M^3>=(Tr M)^3/16>=4d_min.
Thus f(T) also has bounded field derivatives. E is polynomial in M and the
smooth rates. H has a positive uniform lower bound on P_B times K_B, so
R has bounded field derivatives there. Integrating along segments of the
field square proves a common Lipschitz constant L_R. Finally
 |min_X R(b,X)-min_X R(b',X)|<=sup_X |R(b,X)-R(b',X)|.
This proves the assertion for q_B; it does not differentiate eigenframes
or assume differentiability of an optimizer.

4. EXACT FORMULA FOR THE OPTIMAL COEFFICIENT

Define the all-complex-matrix optimal coefficient
 k(b)=inf_{X>=0, X not scalar} E_b(X)/H_b(X).               (4.1)
Positive scaling permits restriction to S. Then
 k(b)=min{A(b_*), q_B(b)} for every b in P_B.               (4.2)
Indeed (3.1) gives R>A(b_*) inside the scalar collar, so the infimum there
is at least A(b_*). It is exactly A(b_*): choose a Hermitian Wick degree-one
coherence V on a mode whose field equals b_*. The path I+tV is positive
for small real t, centered for D_b, and has
 E_b(I+tV)=e_2(b_*)t^2+O(t^3),
 H_b(I+tV)=h_2(b_*)t^2+O(t^3),
 e_2(v)=9 exp(v/3)(1+exp(v/3))/[4(1+exp(v))]>0,
 h_2(v)=e_2(v)/A(v).                                      (4.3)
These are Lemma 32.1 and the saturated quadratic identity of [R], or the
direct one-qubit second variation. For the cold mode in our forward gauge
one can use V=I tensor (e+e*); for the warm mode use V=(e+e*) tensor Z.
The other mode generator annihilates that V. Equations (4.3) hold at v=0
by their continuous limits. The quotient tends to A(b_*), proving (4.2).

Consequences: k is intrinsic (independent of the auxiliary radius), positive,
symmetric, and Lipschitz on every finite actual-field square; k<=A(b_*)<=1/2.
Also inf_{P_B} k>0. Formula (4.2), rather than the generally noncompact
quotient (4.1), is what justifies continuity uniformly near the scalar ray.

5. THE CRITICAL-CAP THEOREM, ALL INPUTS AND ALL FINITE ACTUAL FIELDS

Since A maps [0,infinity) continuously and strictly decreasingly onto
(0,1/2], define
 c(b)=A^(-1)(k(b)).                                       (5.1)
It is finite, symmetric, and c(b)>=b_*. For EVERY finite actual pair b,
EVERY finite cap beta>=0, and EVERY complex PSD input, the exact equivalence is

 [Delta_{b,beta}(X)>=0 for all X>=0]  <=>  beta>=c(b).      (5.2)

The right side itself implies physical admissibility beta>=b_*; the theorem
may instead be restricted from the outset to admissible caps. To prove
(5.2), for nonscalar X use H>0 and divide (2.1) by H. The left side says
A(beta)<=inf_X R=k. Since A is strictly decreasing this is precisely the
right side. Scalars have Delta=0. If beta<c(b), choose R<A(beta) in the
definition of the infimum. Any negative singular witness can be made
faithful by adding epsilon I and continuity; thus the failure also occurs
in Wu's original positive invertible domain.

If beta>c(b), every nonscalar X obeys the global estimate
 Delta_{b,beta}(X)>=[k(b)-A(beta)]H_b(X)>0.                 (5.3)
Equality is exactly X=cI, c>=0. This is a strict all-complex-matrix cap
quantifier for arbitrary unequal fields; it is not an assertion that its
critical cap equals the actual maximum field.

The function c is Lipschitz on every finite square P_B, not only continuous.
Away from b=(0,0), this follows from (4.2), A'(v)<0 for v>0, and c>=b_*.
More explicitly k has a positive minimum on P_B, so c<=C_B<infinity. On
b_*>=epsilon, the inverse derivative is bounded on c in [epsilon,C_B].
At the origin the zero derivative A'(0) would invalidate that inverse
argument. Use exactly the already-published Corollary 34.7 instead: with
root-odds upper bound 2, let its width be eta>0. If both actual fields are
less than epsilon_0=min(3 log 2,3 eta)/2, the sorted root odds satisfy
log(R/r)=|b_w-b_c|/3<eta. The native inequality is strict off scalars there,
so (4.2) gives k=A(b_*) and c=b_*. Thus c is 1-Lipschitz on a neighborhood
of the origin. Together with the inverse estimate outside a smaller
neighborhood, this gives a finite global Lipschitz constant on P_B.
For completeness a finite cover by these relative neighborhoods has a
Lebesgue number; subdivide any segment in the convex square into pieces
shorter than it and add the local Lipschitz bounds. The total piece lengths
equal the segment length. This proves the global claim without using an
inverse derivative at zero.

In particular there is a single finite C_B such that for all b in P_B and
all beta>C_B, the original inequality holds for every complex PSD input
with exactly scalar equality. This does not change L_b or rescale time.

There is also a uniform strict estimate for independent cap perturbations.
For every delta>0 put
 g_(B,delta)=min_{0<=v<=C_B}[A(v)-A(v+delta)]>0.
For all b in P_B, all beta>=c(b)+delta, and all X>=0,
 Delta_{b,beta}(X)>=g_(B,delta) H_b(X).                    (5.4)
If L_B is a Lipschitz constant for c, an anchor cap beta>=c(b)+delta remains
strict for every b' in P_B with ||b'-b||_infinity<delta/[4(1+L_B)] and every
beta'>=beta-delta/2. Indeed beta'-c(b')>delta/4. This moves both unequal
actual fields and the cap independently, preserving scalar equality for
every complex input; no lower eigenvalue or coherence assumption is used.

One can give a sufficient cap directly in terms of the inherited local
radius, without solving the optimization (3.2). Choose
 s_B=rho_B/(4+rho_B), C=1+exp(B),
 mu_B=min{A(B), 9 s_B^3/[1024 C^3 log C]} >0.
Then the following all-matrix quantifier holds:

 0<=b_w,b_c<=B, beta>=9/(4mu_B), X in M_4(C), X>=0
       ==> Delta_{b,beta}(X)>=0, with equality iff X=cI.    (5.5)

This is explicit in rho_B, whose existence is inherited; it is not a
numerical evaluation of rho_B or an attained-cap solution. To prove it,
on S the directed identity gives the coercive estimate
 E_b(X)>=9/[8 C^3] ||X-I||_F^3.                           (5.6)
Indeed t_j x_i+x_k>=|t_j x_i-x_k|. Apply weighted Holder to all directed
weights of both jumps; their total is 4. With
 Q=sum_j ||t_j M J_j-J_j M||_F^2,
 E>=gamma_min Q^(3/2)/2.
The commutator identity in section 2 implies
 Q>=lambda_min(D_b)^(2/3) sum_j ||[X,J_j]||_F^2.
For Hermitian X the last sum equals Tr(X L^0(X)). The traceless gap one
proved in section 7 bounds it below by ||X-I||_F^2. Finally
gamma_min>=9/(4C) and lambda_min(D_b)>=C^(-2), proving (5.6).
Also Tr M<=4, T<=64, and (2.3) gives
 H_b(X)<=T log(1/lambda_min(D_b))<=128 log C.
Thus q_B>=9 s_B^3/(1024 C^3 log C), and (4.2) yields k>=mu_B. Since
A(beta)<9/(4beta) for beta>0, every cap in (5.5) has A(beta)<mu_B<=k.
Equation (5.3) proves strictness. The cap is automatically at least B:
mu_B<=A(B) and 9/[4A(B)]>B. This supplies a finite-band unequal-field/cap
quantifier with all complex spectra and scalar equality, rather than
defining a sufficient cap only by the unknown optimizer.

6. EQUALITY, OPENNESS, AND PRESERVED SCALAR EQUALITY

Let N_B be the actual-field pairs with native nonnegativity for all inputs,
and G_B those with native nonnegativity and scalar-only equality. Then

 N_B={b:q_B(b)>=A(b_*)}={b:c(b)=b_*},
 G_B={b:q_B(b)> A(b_*)}.                                  (6.1)

The first is closed and the second relatively open in the square. Proof:
the local collar is already strict by (3.1); all remaining inputs lie in
K_B, where the ratio attains its minimum. These assertions include the
entire singular boundary, not just faithful inputs. Thus a compact subset
of G_B has a uniform neighborhood in actual-field space contained in G_B.
Moreover cap can vary independently there: any beta>=b_* keeps scalar-only
equality, since
 Delta_{b,beta}=Delta_{b,b_*}+[A(b_*)-A(beta)]H_b.
This general compact-set statement inherits, and does not duplicate as a new
region, the diagonal and cold-edge strips of [R] 34.6-34.7.

At beta=c(b), any nonscalar equality belongs to K_B. If c(b)>b_*, equation
(4.2) forces q_B=k<A(b_*), so such an equality input exists. If c(b)=b_*,
there is an additional equality if and only if q_B=A(b_*). Consequently
the identity c(b)=b_* by itself does NOT prove scalar-only equality.

Every nonzero singular input is strictly positive whenever the inequality
is globally nonnegative at that coefficient. Here is the support-opening
proof at any positive coefficient a<=A(b_*), which also explains why the
older argument applies to all the new caps. Normalize the largest root of
M to one and keep its eigenframe fixed. Open every zero root to epsilon.
In the cubic energy the linear change is -C epsilon with
 C=sum_j gamma_j [sum_{i positive,k zero} t_j^2 x_i^2 w^j_ik
                 +sum_{i zero,k positive} t_j x_k^2 w^j_ik].
C is strictly positive: otherwise every crossing jump weight would vanish,
so the support projection would commute with both jumps and adjoints,
contradicting irreducibility in section 2. Entropy changes by
O(epsilon^3 |log epsilon|), plus O(epsilon^3), since positive roots were
not changed. Thus Delta changes by -C epsilon+O(epsilon^2). A zero singular
input would produce negative faithful inputs, contradicting global
nonnegativity. This proof uses the original mass and Gibbs terms.

7. THE PRECISE FIRST-CONTACT CONDITION ON A FINITE MOVING FIELD BAND

Let b:[0,1]->P_B be any continuous path starting at b(0) in G_B. If some
point fails the scalar-only global conclusion, there is a first t_0>0
with q_B(b(t_0))=A(max b(t_0)). At that field pair:
 (i) the native deficit is globally nonnegative on all complex PSD inputs;
 (ii) a nonscalar X_0 in S attains zero;
 (iii) X_0 is faithful and ||X_0-I||_op>=s_B;
 (iv) D_X Delta(X_0)[Y]=0 for EVERY Hermitian Y, and
      D_X^2 Delta(X_0)[Y,Y]>=0 for EVERY Hermitian Y.         (7.1)
This statement also applies before any first negative parameter if one
exists. It does not assume that every path actually reaches an obstruction.

For (i)-(iii), use continuity and (6.1), attainment in K_B, and support
opening. Faithfulness makes the function smooth near X_0. A zero is a
global minimum on S, so its gradient is lambda I. Degree-three homogeneity
gives D Delta[X_0]=3 Delta=0, hence 4 lambda=0. This proves full stationarity.
The Hessian is PSD on trace-zero directions. Euler's differentiated identity
D^2 Delta[X_0,Y]=2D Delta[Y]=0 extends it to all Hermitian directions by
subtracting a radial multiple of X_0. This proves (7.1). If the field path
is differentiable at t_0 from the left, each such fixed equality witness
also has d/dt Delta_{b(t),max b(t)}(X_0)|_{t_0-}<=0 whenever this derivative
exists. No strict derivative or transversality is assumed.

There is additionally a uniform explicit faithful spectral floor. With
r,R the sorted actual root odds, normalize the largest root of M_0 to one.
Then
 x_min >= [3/(224 R^2)]^7
        >= [3/(224 exp(2B/3))]^7.                          (7.2)
The same floor holds for any nonscalar critical-cap equality in section 6.
To check its scope rather than merely quote [R] 34.5, that proof only uses
0<a<=A(b_*)<=A(b_j) in the coefficient slot; it therefore works at
a=A(c(b)) as well as at the attained cap. In its notation the cubic reward
has nonnegative coefficients and reward per unit mass at most 6, while
a<=1/2. At a normalized global minimizer the positive-root stationarity is
 T partial_i(Delta/T)=3x_i^2[Rwd/T+a(log(T/x_i^3)-S_rho)]
                      -partial_i Rwd=0.
The first term is at most 21 x_i, using T<=4, S_rho>=0, log4<2, and
x log(1/x)<=1-x on (0,1]. Summing the first k roots, k=1,2,3, every crossing
reward derivative is at least B_min x_k^2 times its directed weight, with
B_min=min_j 9 t_j/[4(1+t_j^3)]>=9/(8R^2). For the rank-k spectral cut P,
the sum of crossing weights is Tr(P L^0(P))>=k(4-k)/4, where
L^0=sum_j(K_Jj+K_Jj*) has traceless gap one. Indeed its four Majoranas
anticommute and square to I, and on length-l Majorana words the eigenvalue
is l for even l and 4-l for odd l, giving gap one. Thus
 21 k x_(k-1)>=B_min x_k^2 k(4-k)/4,
 x_(k-1)>=[3/(224 R^2)] x_k^2.
Iterating from x_3=1 gives (7.2). At a critical equality, Delta/T is globally
minimized at zero, so these stationarity equations apply. This reasoning
includes arbitrary complex eigenframes and ties.

Thus the remaining continuation question has a precise compact domain:
the full Hermitian stationary zeros in (7.1), with separation s_B and floor
(7.2). To prove global continuation on a connected band it suffices to
exclude these zeros throughout that band. Local Gibbs Hessian and quartic
control already exclude the scalar collar; they supply no exclusion of
the distant faithful domain. This identifies the missing mathematical
condition without replacing it by binary tests or by an equal-field claim.

8. ORIGINAL CLOCK AND WHAT DOES NOT FOLLOW

Keep exactly Phi_u=exp(-u L_b). There is rate 1 on the Wick degree-one
coherence and rate 2 on centered occupation, as in original (3.26). For
the independent admissible cap beta define
 B_p(beta)=sinh((1-1/p)beta/2)/sinh(beta/(2p)), B_p(0)=p-1,
 u(epsilon)=(1/2)log(B_(3+epsilon)(beta)/B_3(beta)).
Then u'(0)=1/[8 A(beta)]. For faithful positive X, with
 N_p(X)=||D_b^(1/(2p)) X D_b^(1/(2p))||_p,
 d/depsilon log N_(3+epsilon)(exp(-u(epsilon)L_b)X)|_0
       =-Delta_{b,beta}(X)/[9 A(beta) T].                  (8.1)
The two terms are partial_p log N_p=H/(p^2 T) and
partial_u log N_p(exp(-uL)X)|_0=-4E/(pp' T), evaluated at p=3.
This checks the original physical clock and the prefactor 9/8 directly.

Consequently (5.2) is also the exact threshold in cap for nonpositive
native infinitesimal norm derivative at s=3 for EVERY original faithful
positive input. At beta>c(b) it is strictly negative off scalars. A cap
below c(b), if still admissible, has a faithful input with positive
derivative. There is no conclusion here about all real s, nonpositive
inputs, arbitrary signs/mode counts, or an integrated global sharp time
iff. Those require the original additional quantifiers of Remark 3.15.

9. VERIFICATION AND DELIVERY BOUNDARY

The proof is analytic and uses exactly the cited ordinary antecedents.
replay.py checks source hashes, exact signed CAR, the degree-one physical
rates, the cubic energy/commutator identity on complex PSD fixtures of
several ranks, and the exact rational second-variation coefficient at
unequal actual root odds (4,16). It also checks the cap and static-clock
coefficient identities using rational logarithm enclosures. It is a finite
algebraic corroboration, not a sampled proof of the compact theorems.
There is no independent-agent review or formal verification in this attempt.
Only this research directory and the explicitly required runner result and
sentinel are written. No worktree or external temporary build was created.
```

$\square$

## 556. Provenance and scope

The original two-CAR cubic Wu condition is reduced to a critical-cap graph, with faithful localized first contact and control under moving fields.

The attained-cap equality over the full unequal-field domain remains open.

The proof and independent audit SHA-256 digests are `a572b833227ad47b3a39bfa943e43a0a347bcc40f160167b7e90d089303568a2` and `868ab9ab3025c04ea7e44380773822fa1f3d4e455b7f651453430e2c35e00edb`.

## 追加锚（本行以下为增补区）

## 557. Two-step CAR connectivity and a cubic stationary floor

**theorem 557.1 (complex stationary exclusion at the native cubic deficit).** For the actual two anticommuting CAR modes and cubic exponent in Wu v1 (3.54), take any finite nonnegative actual fields and any finite admissible cap. Set $R=\exp(\max(b_w,b_c)/3)$ and $h_R=3R/[28(1+R^3)]$. Every stationary faithful state for the original normalized deficit on complex trace-one Hermitian states satisfies $\lambda_{\min}(\rho^{1/3})/\lambda_{\max}(\rho^{1/3})>h_R^3/33$. Every global minimizer is faithful and satisfies the same floor. The actual two-step Clifford geometry yields this exclusion uniformly in the complex eigenframe.

Proof. The exact arbitrary-frame two-step bound combines with the stationary root inequalities and the original clock.

```text
WU v1 (3.54): A TWO-STEP CAR EXCLUSION OF FAITHFUL STATIONARY ZEROS
12 December 2026

RESULT

Let 0 <= b_w,b_c < infinity be the two ACTUAL log fields, let
beta >= max(b_w,b_c) be finite, and keep Wu's original two anticommuting
CAR modes and cubic exponent s=3. Put

 R = exp(max(b_w,b_c)/3),
 h_R = 3R/[28(1+R^3)],
 d_R = h_R^3/33.                                             (A)

THEOREM. Every faithful stationary point of the original normalized
cubic deficit, on the full space of complex trace-one Hermitian
densities, satisfies

 lambda_min(rho^(1/3))/lambda_max(rho^(1/3)) > d_R.            (B)

No zero-value or Hessian hypothesis is needed for this assertion.
In particular it excludes EVERY faithful nonscalar first-contact zero
of XI.555 from the whole sector with embedded-root ratio <= d_R,
in every complex eigenframe. It also applies to every global minimizer;
all global minimizers are faithful by the support-opening argument below.
It applies in particular at ATTAINED UNEQUAL fields beta=max(b_w,b_c),
and also at the critical cap of XI.555, with the same actual generator.

At the original separated pair

 (b_w,b_c,beta)=(3 log 2,12 log 2,12 log 2),

the new exact floor is

 h_R = 12/28679,
 d_R = 576/259468533399229 > 2/10^12.                         (C)

The inherited floor there is (3/57344)^7. The ratio of the new floor to
that old floor is strictly greater than 2*10^18, by exact integer
comparison. Thus the full faithful spectral sector between the old
floor and (C), including arbitrary independently varying other roots
and arbitrary complex frames, is now excluded from the stationary-zero
problem. This is a quantitative exclusion of a remaining first-contact
sector, not a claim of nonnegative deficit at every state in that sector.

The main new input is the uniform, actual-frame connectivity inequality

 W_ij + 4(W^2)_ij >= 1   (i != j),                           (D)

for the symmetrized transition matrix of the TWO original CAR jumps.
Combining (D) with individual-root stationarity gives the cubic floor
(A), rather than the seventh power obtained by three successive cuts.

1. IMMUTABLE SOURCES AND PRIOR COVERAGE

All shared sources were read without repository mutation at the single pin

 repository: /Users/macstudio/omega/trureturing-source-theories
 pin: 0fd07b0e52c4ea17f89e5ec8194562f7f5a06328.

Manuscript and source reads used git show PIN:PATH. source-evidence.json
records the exact byte counts, Git blob IDs and SHA-256 values.

[W] Jinsong Wu, Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods
Ornstein-Uhlenbeck Semigroups, arXiv:2610.33686v1. Stored original:
 docs/develop/wu-phase-complete-orbit-20261205/occupation-parity/wu-v1.html
 SHA256 c768edadc718c7dfeb924329388d0e4998c4abb45e113db4ca398b6ea13b1892.
The actual stored HTML was directly parsed for (3.26), (3.27),
Conjecture 3.14/(3.53), and Remark 3.15/(3.54)-(3.55). The remark asks
for all signs, finite mode counts, real s>1, and positive invertible
inputs, with 1<=mu_j^4<=exp(beta). No such universal result is asserted.

All manuscript names below have prefix
 docs/develop/theory/ContextualSpacetimeQuantum/.

[XI] WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_XI.md
 SHA256 3ad0a89c0c075900ace70ca3eb1c744ea8da8a230a633ac116082357587c824c.
Sections 555-556 supply the critical-cap and first-contact reduction:
on finite field bands a first-contact equality is faithful, nonscalar,
outside a uniform scalar collar, fully stationary, with PSD full Hessian.
Its inherited root floor is [3/(224 R^2)]^7. Those results are credited
to their original authors. We keep the scalar collar and all stationarity
and Hessian conditions; the new bound strengthens their spectral domain.

[R] WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md
 SHA256 d2047bbd334c0595677f9f6f2077ecd32a7d8542b64fe18eb852a3dcb6a92511.
Sections 32-34 already provide the scalar collar, all equal-field sign,
near-diagonal/edge continuations, support opening, individual-root
stationarity, the reward bound 6, the derivative bound 21 x_i, and the
seventh-power floor. Sections 35-38 already give repeated-middle and
specified four-root/marginal extensions. We do not claim those as new.
The inherited bounds are rederived below to make the new theorem complete.

[X] WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_X.md
 SHA256 bfe09f88ae3de290f9c5556803b703d842221e4b38213876eb606b0ede04aa2f.
Sections 498-500 already give paired eigenlabel floors, the complete
gradient/Hessian conditions, near-warm-commuting SPECTRAL-cut exclusions,
Bell descent, compression improvements, and nonbinary cut obstructions.
We inspected in particular 499.F. Its spectral-projection and mass-ratio
hypotheses are absent here. XI.553 is a limitation of binary curvature
inference, not the present connectivity bound.

[A] WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md,
 SHA256 a5663347c8d36839c3ab93d2613a83d40563b8687ba7f778a8933f8bf8bbfa43,
and XI.521-524 already cover their repeated-middle and warm-classical
families. Those were checked before selecting this target.

All pinned WU manuscripts were also searched for two-step/diameter,
Clifford/spin-factor, and stationary/root-floor coverage. No earlier
two-step bound (D) or cubic replacement of the stationary-root floor was
located. This is a novelty claim relative to that pinned source coverage,
not an exhaustive external literature-priority claim. The proof uses no
independent-agent, Oracle, external-message, Lean or repository mutation.

2. THE LITERAL PHYSICAL FUNCTIONAL

Use ordinary trace and natural logarithms, occupation order 00,01,10,11,
 e=|0><1|, N=e*e, Z=diag(1,-1),
 J_w=e tensor I, J_c=Z tensor e,
 t_j=exp(b_j/3), z_j=t_j^3,
 D=diag(1,z_w)/(1+z_w) tensor diag(1,z_c)/(1+z_c), G=D^(1/6),
 K_J(Y)={J*J,Y}/2-J*YJ,
 L=sum_j 2(K_{J_j}+z_j K_{J_j*})/(1+z_j).

Both jumps, both actual fields and every rate remain fixed throughout
each variation. In particular J_c=E_01-E_23 retains its minus sign.
For an original positive input X, let M=GXG and T=Tr M^3. Then

 E(X)=(9/8)Tr(M^2 G L(X)G),
 H(X)=Tr(M^3 log M^3)-T log T-Tr(M^3 log D),
 Delta(X)=E(X)-alpha H(X),
 alpha=A(beta)=9 sinh(beta/6)sinh(beta/3)/[2 beta sinh(beta/2)],
 A(0)=1/2.                                                  (2.1)

For X!=0 set rho=M^3/T and Phi(rho)=Delta(X)/T. Conversely every
faithful density is the original positive invertible input
X=D^(-1/6)rho^(1/3)D^(-1/6), with T=1. Neither entropy subtraction
is discarded: H/T=D_rel(rho||D). Powers and entropy extend continuously
to singular densities, with 0 log 0=0.

For a=exp(v/3)>1 one has

 A(v)=9(a^2-1)/[4v(a^2+a+1)],
 1/A(v)=(2v/9)[coth(v/6)+coth(v/3)].                        (2.2)

Each v coth(cv) is increasing for v>0, since
sinh(cv)cosh(cv)>cv; hence A is decreasing. Its value at zero is 1/2.
Thus 0<alpha<=A(b_j)<=1/2 for every admissible cap, including the
attained unequal-field cap.

Take ANY complex eigenframe M=U diag(x_i)U*, x_i>=0. Set

 w^j_ik=|(U*J_j U)_ik|^2,
 gamma_t=9/[4(1+t^3)], A_t=gamma_t t^2, B_t=gamma_t t,
 q_t=gamma_t(t^3-1)-3 alpha log t.

Sandwiching L using GJ_jG^(-1)=t_j^(-1/2)J_j, then tracing against
M^2, gives the exact directed-cell identity

 E=sum_{j,i,k} gamma_{t_j}(t_j x_i-x_k)^2(t_j x_i+x_k)w^j_ik.
                                                               (2.3)

Writing p_i=x_i^3, S=-sum_i(p_i/T)log(p_i/T), the same identity gives

 Phi=kappa+alpha S-Rwd/T,
 kappa=sum_j gamma_{t_j}t_j^3-alpha sum_j log(1+t_j^3),
 Rwd=sum_{j,i,k}[A_{t_j}x_i^2 x_k+B_{t_j}x_i x_k^2
                                     +q_{t_j}x_k^3]w^j_ik.    (2.4)

Indeed sum_k w^j_ik=(U*J_jJ_j*U)_ii and
sum_i w^j_ik=(U*J_j*J_jU)_kk, and these two occupation projections
sum to I. This verifies the Gibbs occupation term and all constants.
Equations (2.3)-(2.4) are the native identities of [R] 34.4-34.5.

3. INDIVIDUAL-ROOT STATIONARITY WITH ITS EXACT CONSTANT

For t>1, coefficient order in (2.2) gives

 0 <= 9t(t-1)(t^2+3t+1)/[4(1+t^3)(t^2+t+1)]
      <= q_t <= gamma_t(t^3-1).                              (3.1)

The lower expression is the difference
gamma_t(t^3-1)-3A(3 log t)log t. At t=1 all terms are zero by
continuity. In particular all coefficients of Rwd are nonnegative.

The weighted AM-GM bounds x_i^2x_k<=(2x_i^3+x_k^3)/3 and
x_ix_k^2<=(x_i^3+2x_k^3)/3, and the row/column sums in section 2,
give for each mode, with n=Tr(rho J_j*J_j) in [0,1],

 Rwd_j/T <= [(2A_t+B_t)/3](1-n)+[(A_t+2B_t)/3+q_t]n <=3.

For the first endpoint, A_t+B_t<=9/4 follows from
1+t^3-t^2-t=(t-1)^2(t+1). For the second, insert the upper bound
in (3.1); the difference from 3 is
3(t^3-t^2-2t+7)/[4(1+t^3)]>0. With y=t-1>=0 its numerator
polynomial is y^3+2(y-1/4)^2+39/8>0. Consequently

 0<=Rwd/T<=6.                                               (3.2)

Let rho now be a faithful stationary point of Phi on trace-one
Hermitian densities. Scale its embedded roots so max_i x_i=1.
Holding U fixed, vary any root independently and renormalize
rho=U diag(x_i^3/T)U*. These are legitimate two-sided faithful
trace-one variations, even at repeated eigenvalues. Direct differentiation
of (2.4), with no eigenframe differentiation, yields

 partial_i Rwd
   =3x_i^2[Rwd/T+alpha(log(T/x_i^3)-S)].                      (3.3)

Here T<=4, S>=0, alpha<=1/2, and 0<x_i<=1. Equations (3.2)-(3.3)
give the inherited estimate

 partial_i Rwd <=3x_i^2[6+(1/2)log(4/x_i^3)] <=21 x_i.        (3.4)

For the last step use log 4<2 and x log(1/x)<=1-x:
the preceding expression is at most
21x_i^2+(9/2)x_i(1-x_i)<=21x_i. If the actual logarithmic bracket
in (3.3) is negative, its upper bound still holds; its equality to
the nonnegative reward derivative is what is used below.

Define the SYMMETRIC actual-frame matrix

 W_ik=sum_{j=w,c}(w^j_ik+w^j_ki).                            (3.5)

It is entrywise nonnegative and sum_k W_ik=2 exactly. Put
B_min=min_j B_{t_j}=9R/[4(1+R^3)]; the last equality follows because
t/(1+t^3) strictly decreases for t>=1. Each outgoing reward derivative
contains B_{t_j} x_k^2 w^j_ik; each incoming derivative contains
A_{t_j} x_k^2 w^j_ki >= B_min x_k^2 w^j_ki. All omitted terms
are nonnegative, by (3.1). This remains true for i=k, where the full
derivative includes both contributions and further nonnegative terms.
Together with (3.4) this gives the coordinatewise necessary inequality

 x_i >= h_R sum_k W_ik x_k^2,   h_R=B_min/21.                (3.6)

This reuses the inherited single-root estimate, but does not sum it
over nested spectral cuts.

4. A TWO-STEP IDENTITY FOR THE ACTUAL TWO-CAR FRAME

We prove (D) for EVERY complex unitary U, independently of the fields.
Let X_0=e+e*, Y=i(e*-e), and introduce the four actual Majoranas

 c_1=X_0 tensor I, c_2=Y tensor I,
 c_3=Z tensor X_0, c_4=Z tensor Y.

They are Hermitian, anticommute, and square to I. They are the Hermitian
and imaginary components of J_w and J_c; no exchange sign is removed.
For frame vectors u_i (columns of U), cancellation of the two cross
terms in |J_ik|^2+|J*_ik|^2 gives

 W_ik=(1/2)sum_{a=1}^4 |<u_i,c_a u_k>|^2.                  (4.1)

Fix any two orthogonal unit vectors u,v. Write

 C=sum_a |<u,c_a v>|^2,
 D_2=sum_{a<b} |<u,c_a c_b v>|^2.

We first prove the useful exact identity

 C+D_2=2+2|<u,S_0 conjugate(v)>|^2 >=2,
 S_0=c_1 c_3.                                               (4.2)

All details of the finite-dimensional identity follow. Put
P=c_1 c_2 c_3 c_4 and g_a=iP c_a (a=1,...,4), g_5=P.
These are five Hermitian anticommuting involutions. The sixteen
Clifford monomials in c_1,...,c_4, with harmless unit phases to make
them Hermitian, form an orthogonal basis of M_4(C), each of squared
Hilbert-Schmidt norm 4. To verify this, a nonidentity monomial is negated
by conjugation by an appropriate letter and hence has trace zero;
the product of distinct monomials is a phase times a nonidentity one.
Parseval on the rank-one matrix v u* therefore says that the sum of
|<u,B v>|^2 over all sixteen basis matrices B is 4.

The degree-three and degree-four monomials are, up to phases, precisely
g_1,...,g_5. Their contribution can be computed without an inequality:
for EVERY 4-by-4 matrix A,

 sum_{a=1}^5 g_a A g_a =2 Tr(A) I-A-2S_0 A^T S_0*.          (4.3)

Here transpose is occupation transpose. A direct basis verification of
(4.3) is as follows. S_0 is real orthogonal and skew-symmetric, and
S_0 c_a^T S_0*=-c_a for each a. Thus the map A->S_0 A^T S_0*
acts on a length-l Clifford monomial with sign (-1)^[l(l+1)/2].
Conjugation summed over the five g_a acts on that monomial with
eigenvalue 4-2l+(-1)^l. The table for l=0,1,2,3,4 is respectively

 l:                      0    1    2    3    4
 transpose-map sign:     +1   -1   -1   +1   +1
 summed-conjugation:      5    1    1   -3   -3.

On the identity, the right side of (4.3) is (8-1-2)I=5I; on every
nonidentity monomial its eigenvalue is -1 minus twice the indicated
sign. The table proves (4.3) on the full basis and hence on every A.

Apply (4.3) to A=vv*. Its matrix element at u is

 sum_{a=1}^5 |<u,g_a v>|^2
    =2-|<u,v>|^2-2|<u,S_0 conjugate(v)>|^2.

Subtract this and the degree-zero contribution |<u,v>|^2=0 from
the sixteen-term Parseval identity to obtain (4.2). Thus (4.2) is a
proved identity in these exact CAR matrices, not a relaxed graph claim.

Now set u=u_i, v=u_j with i!=j. Insert the complete actual eigenframe
between c_a and c_b and apply the four-term Cauchy-Schwarz inequality:

 |<u_i,c_a c_b u_j>|^2
   <=4 sum_k |<u_i,c_a u_k>|^2 |<u_k,c_b u_j>|^2.

Summing over a!=b gives 2D_2 on the left; enlarging the right sum to
all a,b and using (4.1) bounds it by 16(W^2)_ij. Hence

 D_2<=8(W^2)_ij,   C=2W_ij.

Together with (4.2) this proves, with all constants shown,

                 W_ij+4(W^2)_ij>=1   (i!=j).                (4.4)

This is uniform over complex eigenframes, ties, and all physical fields.
The intervening frame is the same one on both jumps and both steps.

5. THE CUBIC ROOT FLOOR AND THE EXCLUDED SECTOR

Let d=min_i x_i, choose i attaining it and j attaining max x_j=1.
If i=j then all roots are 1, so (B) holds immediately. Otherwise
use (3.6) first directly and then at each intermediate coordinate:

 d >= h_R W_ij,
 x_k >= h_R W_kj,
 d >= h_R^3 sum_k W_ik W_kj^2
   >= (h_R^3/2)[sum_k W_ik W_kj]^2
    = (h_R^3/2)[(W^2)_ij]^2.                              (5.1)

The last inequality is weighted Cauchy-Schwarz with sum_k W_ik=2.
If d<=h_R^3/33, (5.1) would imply

 W_ij<=h_R^2/33,    (W^2)_ij<=sqrt(2/33).

For R>=1, 0<h_R<=3/56. The following are exact rational comparisons:

 (3/56)^2/33 < 1/100,
 32/33 < (99/100)^2.

The second says 4sqrt(2/33)<99/100. Therefore

 W_ij+4(W^2)_ij
   <=h_R^2/33+4sqrt(2/33)<1/100+99/100=1,

contradicting (4.4). This proves the STRICT floor (B).

All global minimizers of Phi are faithful: on the compact density space
a minimum exists. At a singular density keep an eigenframe of M and
open its whole zero-root subspace to epsilon. The directed formula
(2.3) changes its energy by -C epsilon+O(epsilon^2), where

 C=sum_j gamma_{t_j}[
    sum_{i positive,k zero} t_j^2 x_i^2 w^j_ik
   +sum_{i zero,k positive} t_j x_k^2 w^j_ik].

C is strictly positive. Otherwise the support projection commutes with
both jumps and their adjoints. J_w,J_w* generate M_2 tensor I;
multiplying J_c by the resulting Z tensor I supplies I tensor e,
so their joint algebra is all M_4(C), which has scalar commutant.
A nonzero proper support cannot commute with it. Entropy, Gibbs and
mass-normalization changes are O(epsilon^3 |log epsilon|), so the
normalized deficit strictly decreases. This contradicts minimality.
At a faithful minimum all the root variations above are legitimate,
so (B) applies, independently of the sign of its minimum value.

For a faithful zero X of Delta with full Hermitian stationarity,
the ratio Delta/T is stationary as well, since Delta=0. The smooth
map between positive inputs modulo scale and faithful trace-one
densities in section 2 therefore places its rho under (B). In particular
every stationary, PSD-Hessian first-contact zero in XI.555 is excluded
from the sector x_min/x_max<=d_R. This uses that section's ACTUAL zero
conditions; it neither replaces them by binary cuts nor assumes a
positive definite Gibbs Hessian.

On a field square 0<=b_w,b_c<=B, (B) gives the uniform new floor

 [3 exp(B/3)/(28(1+exp(B)))]^3/33.                           (5.2)

It also implies the simpler bound 9/[1931776 exp(2B)], since
h_R>=3/(56R^2). Thus the bound decays at worst as exp(-2B), in place
of the inherited exp(-14B/3). No assertion about a limiting infinite
field is made. The scalar collar and the remaining first-contact
conditions from XI.555 continue to apply on this smaller compact set.

At R=16, direct rational substitution gives (C). The new floor is
larger than the inherited one by >2*10^18; no numerical logarithm is
needed. For example the faithful four-root family

 x=(d,1/4,1/2,1),  (3/57344)^7 <= d <=576/259468533399229,
 M=U diag(x)U*,  X=D^(-1/6) M D^(-1/6),  U arbitrary in U(4),

and, more generally, all other positive choices of the two intermediate
roots in [d,1], cannot contain any stationary point of Phi or any
stationary zero of Delta. This is a full all-frame spectral-sector
exclusion, not a chosen fixture, a commuting-tangent test, or a claim
that the entire sign of those states was previously unknown.

6. ORIGINAL CLOCK, SCOPE AND EVIDENCE

The semigroup is still exp(-u L) with exactly the rates in section 2:
rate 1 on a Wick degree-one coherence, rate 2 on centered occupation,
as in Wu v1 (3.26). Define

 B_p(beta)=sinh((1-1/p)beta/2)/sinh(beta/(2p)), B_p(0)=p-1,
 u(epsilon)=(1/2)log(B_(3+epsilon)(beta)/B_3(beta)).

For N_p(X)=||D^(1/(2p)) X D^(1/(2p))||_p, the original derivative is

 d/depsilon log N_(3+epsilon)(exp(-u(epsilon)L)X)|_0
       =-Delta(X)/[9 A(beta) T].                            (6.1)

Indeed u'(0)=1/[8 A(beta)], partial_p log N_p=H/(p^2 T), and
partial_u log N_p(exp(-uL)X)|_0=-4E/(p p' T); at p=3 the
latter is -8E/(9T). These give (6.1). We have changed no clock,
generator, field, coefficient, input positivity or entropy hypothesis.

What is settled: the entire spectral sector (B) is excluded from the
faithful nonscalar stationary-zero problem, for all two actual fields,
including all separated attained pairs, all complex inputs, and ties.
All global minimizers have the same stronger floor. The new mechanism
is the exact Clifford two-step identity and its use in (3.6).

What remains open: stationarity/zero/PSD-Hessian possibilities ABOVE
the new floor and outside the inherited scalar collar and proven sign
sectors. We do not prove that the critical cap equals the attained cap
everywhere, do not exhibit a strict original Wu counterexample, and do
not prove the unrestricted two-CAR cubic sign or Conjecture 3.14.
The result does not claim additional mode counts, signs or exponents.

replay.py independently checks the finite algebra and constants using
exact SymPy and Fraction arithmetic: the CAR relations, all sixteen
matrix units of (4.3), the Clifford-basis identities, the literal native
cubic energy against its directed cells on a genuinely complex rational
frame, coefficient polynomial identities, (4.4) on exact complex frame
fixtures, and the benchmark/uniform rational margins. It checks the
pinned source SHA-256 values without writing to the repository.
certificate.json records the actual successful result. These finite
checks corroborate the analytic proof, which supplies the arbitrary-frame
and continuous-parameter quantifiers; they are not sampled substitutes.

This is an ordinary mathematical proof by this single Codex worker,
without independent review, formal/kernel verification or official Wu
acceptance. Wu and the inherited source authors retain the attribution
specified in section 1. The persistent research folder retains proof,
exact checker and evidence. Only that folder and the two runner-owned
result paths were written. No worktree, download, build tree, Markdown
report or external temporary copy was created; there is nothing of that
kind to clean up.

END OF PROOF
```

$\square$

## 558. Provenance and scope

Sections 555–556 supply the prior faithful stationary domain and the original norm derivative. The two-step Clifford identity and the improved lower root bound are the new steps. The bound excludes an entire range of possible stationary first contacts in the unequal-field two-CAR problem. The rest of the stationary domain and the full sharp-time conjecture remain open. [Wu, arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1) · [Requests #1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256)

Author proof SHA-256 `8b7785044cca8b5f3402117a9a22fd2127eab8bba2de2b6215184827804af736`.

Independent audit SHA-256 `0f35f4175bd4aa19e667571d79a369a7c9c840ea1e242fbcf67325c261b6662f`.

## 追加锚（本行以下为增补区）

## 559. Full complex density Hessian exclusion at the attained cubic cap

**theorem 559.1 (negative full Hessian index in the two-CAR problem).** With attained cold cap $B=3\log R$ and $16\leq R\leq2048$, the density-eigenvalue ratio at least $2/3$ forces three strictly negative full Hessian directions on the actual two-CAR cubic deficit, including arbitrary complex frames. The pair $(3\log 2,12\log 2)$ has a two-dimensional exclusion at ratio at least $3/5$.

Proof.

```text
WU v1 (3.54), TWO ACTUAL CAR MODES, s=3
A full-matrix Hessian index obstruction to attained-cap first contact
12 December 2026

RESULT

This is a new full-Hessian exclusion, not another stationary-root floor.
All states below are complex 4-by-4 positive trace-one matrices; there is
no real-frame, parity, marginal, spectral-projection or stationarity
hypothesis in the Hessian statements.

(A) Put B=3 log R, 16<=R<=2048, and take the two ACTUAL fields
0<=b<B, with attained cap beta=B. If

             lambda_min(rho)/lambda_max(rho) >= 2/3,

then the full density Hessian of the original normalized cubic Wu deficit
has at least THREE strictly negative eigenvalues. With the ordinary real
Hilbert-Schmidt metric on trace-zero Hermitian matrices, at least three
Hessian eigenvalues are less than -3/10000. In particular no such rho is
a local minimum, global minimum, or a nonscalar first-contact equality
of XI.555. This holds for every complex eigenframe and all field and
ratio endpoints indicated. The cold field band is equivalently
12 log 2 <= B <= 33 log 2; every strictly smaller nonnegative warm field
is permitted. The argument also works at b=B, without requiring it.

(B) At the actual unequal pair (b,B)=(3 log 2,12 log 2), the weaker
spectral hypothesis lambda_min(rho)/lambda_max(rho)>=3/5 already forces
at least TWO full Hessian eigenvalues less than -1/60.

The negative spaces are the actual physical, generally NONCOMMUTING
trace-one affine-density directions I tensor span_R{X,Y,Z} in (A) and
I tensor span_R{X,Y} in (B). We prove exact inequalities, without a
chosen spectral cut. A concrete faithful, nonreal, non-rephasable
four-root state has an ENTIRE POSITIVE commuting Hessian and lies in
these negative-index sectors. Every one of its warm rank-two spectral
cuts has squared commutator norm >9/10. Thus commuting Hessian positivity
and the old warm-cut tests do not detect this index mechanism.

This does not prove the entire original inequality or exhibit a negative
original deficit. The remaining first-contact domain has small enough
spectral ratio, as specified in section 7. No independent review, Lean
kernel proof or official Wu acceptance is claimed.

1. PIN, ORIGINAL PAPER AND CLOSEST ANTECEDENTS

The shared repository was read ONLY through
 GIT_OPTIONAL_LOCKS=0 GIT_NO_LAZY_FETCH=1 git -C
 /Users/macstudio/omega/trureturing-source-theories show PIN:PATH,
 PIN=76ca6c4407f9c84018dc285f5530da5e08b615aa.

Abbreviations below have prefix
 docs/develop/theory/ContextualSpacetimeQuantum/.
 XI = WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_XI.md
 X  = WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_X.md
 R  = WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md
 A  = WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md.
source-evidence.json records byte counts and exact SHA-256 hashes. In
particular XI at this pin has SHA-256
 aed683ce79138692834dce45bd1ac040230b238f279700708edee4e9e6321837.
The sibling dec12-boundaries/wu/proof.txt, SHA-256
 8b7785044cca8b5f3402117a9a22fd2127eab8bba2de2b6215184827804af736,
was also read; its result is now XI.557-558, not new work here.

The original source is Jinsong Wu, Sharp Logarithmic Sobolev Inequalities
for q-Araki-Woods Ornstein-Uhlenbeck Semigroups, arXiv:2610.33686v1,
 https://arxiv.org/html/2610.33686v1.
The freshly fetched paper-v1.html has 1,000,582 bytes and SHA-256
 c768edadc718c7dfeb924329388d0e4998c4abb45e113db4ca398b6ea13b1892,
identical to the pinned historical original. I directly parsed original
(3.26), (3.27), Remark 3.15 and (3.54)-(3.55). The remark supposes the
inequality for every finite signed-spin system, all commutation signs,
all real 1<s<infinity, and positive invertible inputs, with
1<=mu_j^4<=exp(beta). The freshly fetched current abstract lists only v1,
submitted 24 October 2026 at 14:09:15 UTC. paper-current-abs.html and its
hash retain this dated status observation; no broad literature-priority
claim follows from it.

Wu owns the model, original coefficient and conjecture. XI.501 and
X.499.A give the inherited normalization used below. X.499.B gives the
commuting Hessian formula and the full stationary/Hessian reduction;
X.499.C-F and 500.C give spectral-cut exclusions. X.500.D-E and XI.553
already show limitations of binary and even full commuting Hessian
inference. X.500.E's Bell example is not counted as new. XI.555-556 give
the faithful nonscalar first-contact conditions and the scalar collar.
XI.557-558 and the sibling proof give the two-step Clifford root floor.
R.32-38, including equal-field sign, repeated-middle sign and marginal
neighborhoods, are retained as antecedents, not generalized silently.

R.37.2 already uses the standard positive-perspective second-derivative
square to estimate energy growth from an occupation pinch. The square
identity itself is not claimed as new. The deduction here is the explicit
UPPER energy-curvature bound (3.1), its comparison with entropy in fixed
noncommuting physical directions, and the resulting full negative INDEX
for all complex eigenframes on the entire field/spectrum sectors (A)-(B).
The pinned WU volumes were searched for negative-index, noncommuting
curvature, rank and resolvent-Hessian coverage. I found no antecedent
for these index/sector conclusions. This is a scoped comparison against
the specified pin, not an exhaustive external priority determination.

2. EXACT NATIVE MODEL AND NORMALIZATION

Use occupation order 00,01,10,11, ordinary trace and natural logarithms.
Let e=|0><1|, N=e*e, Z=diag(1,-1), and

 J_w=e tensor I=E_02+E_13,
 J_c=Z tensor e=E_01-E_23,
 z_w=exp(b), z_c=exp(B),
 D=diag(1,z_w)/(1+z_w) tensor diag(1,z_c)/(1+z_c),
 G=D^(1/6), K_J(A)={J*J,A}/2-J*AJ,
 L=sum_j 2(K_{J_j}+z_j K_{J_j*})/(1+z_j).

Both CAR signs, actual fields and rates are fixed throughout each state
variation. In particular the cold minus sign is retained. The real
unitary C=diag(1,1,1,-1), commuting with D, changes to the backward Wick
convention by conjugating BOTH input and jumps, never a jump alone.

For an original positive input X, put M=GXG, T=Tr M^3. The literal terms
in Wu (3.54) are

 E(X)=(9/8)Tr(M^2 G L(X) G),
 H_D(X)=Tr(M^3 log M^3)-T log T-Tr(M^3 log D),
 Delta(X)=E(X)-alpha H_D(X),
 alpha=A(B)=9 sinh(B/6)sinh(B/3)/[2 B sinh(B/2)].          (2.1)

Every faithful density is attained by the original positive invertible
input X=D^(-1/6)rho^(1/3)D^(-1/6), for which T=1. The normalized deficit
is exactly Phi(rho)=Delta(X)/T=E(rho)-alpha D_rel(rho||D). Both entropy
subtractions in (2.1) are included; no conditional entropy replaces it.

Set theta=1/3, a=2/3, K=9/2, and
 F_{u,J}(rho)=Tr(rho^u J rho^(1-u) J*), u in (0,1).
Then

 E_j(rho)=K/[2(1+z_j)] [
 z_j Tr(rho J_j J_j*)+Tr(rho J_j* J_j)
       -z_j^a F_{a,J_j}(rho)-z_j^theta F_{theta,J_j}(rho)]. (2.2)

This is the inherited literal density formula, not an auxiliary energy.
For t=z^(1/3)>=1 the coefficient used by the Hessian is

 h(t)=(t^2+t)/[2(1+t^3)]=t/[2(t^2-t+1)]<=1/2.             (2.3)

If R=exp(B/3)>1, the ORIGINAL cap coefficient is

 alpha=3(R^2-1)/[4 log R (R^2+R+1)].                       (2.4)

3. AN UPPER BOUND FOR THE FULL MATRIX ENERGY HESSIAN

Lemma. Let rho>0 be any finite matrix, m=lambda_min(rho), let H=H* be
arbitrary, and let J be any matrix. For every 0<u<1,

 0 <= -D^2 F_{u,J}(rho)[H,H]
    <= u(1-u)/m [ ||[J,H]||_HS
                    + ||H||_op ||[J,rho]||_HS/m ]^2.      (3.1)

There is NO commutation assumption on rho,H,J. Consequently, in the
actual two-mode cubic model,

 D^2 E_j(rho)[H,H]
 <= h(t_j)/m [ ||[J_j,H]||_HS
                    + ||H||_op ||[J_j,rho]||_HS/m ]^2.    (3.2)

Proof. Work on Hilbert-Schmidt space with inner product Tr(A*B).
Left and right multiplication L_rho,R_rho commute and are positive.
The scalar integral identity, and their joint functional calculus, give

 L_rho^u R_rho^(1-u)
  =c_u integral_0^infinity lambda^(u-1)
                   L_rho R_rho (L_rho+lambda R_rho)^(-1) d lambda,
 c_u=sin(pi u)/pi.

For each lambda>0 write U=R_rho, V=R_rho+L_rho/lambda. Its kernel is
U-U V^(-1)U. Along rho+tH both U,V are affine. Twice differentiating
its quadratic form at J gives EXACTLY

 -D^2 <J,(U-U V^(-1)U)J>[H,H]
       =2 <a_lambda,V^(-1)a_lambda>,
 a_lambda=U'J-V'V^(-1)UJ,
 U'=R_H, V'=R_H+L_H/lambda.                               (3.3)

This follows by differentiating V^(-1), whose derivative is
-V^(-1)V'V^(-1); expanding the right hand square gives the four terms
of the second derivative. It is valid for complex J and arbitrary
Hermitian H; it is not a scalar differentiation of eigenvalues.

The identity
 UJ - [lambda/(1+lambda)] VJ = [J,rho]/(1+lambda)
yields

 a_lambda=([J,H]-V'V^(-1)[J,rho])/(1+lambda).              (3.4)

Since V>=m(1+1/lambda)I and
||V'||<=||H||_op(1+1/lambda),

 ||a_lambda||_HS <=
    [||[J,H]||_HS+||H||_op||[J,rho]||_HS/m]/(1+lambda),
 <a_lambda,V^(-1)a_lambda>
 <=lambda/[m(1+lambda)^3]
    [||[J,H]||_HS+||H||_op||[J,rho]||_HS/m]^2.

Integrate (3.3). The beta integral is

 2c_u integral_0^infinity lambda^u/(1+lambda)^3 d lambda
       =u(1-u).

These bounds also justify differentiation under the integral on a small
interval where rho+tH>=mI/2. Positivity of V proves the left inequality
in (3.1); the integral estimate proves the right inequality. The pure
terms of (2.2) are affine. Multiplying the two bounds at u=1/3,2/3 by
(2.2)'s coefficients, and using K a theta=1, proves (3.2). QED.

For comparison, at rho=pI, a_lambda=[J,H]/(1+lambda) and all the
bounds except the final norm estimates are equalities:
 -F_{u,J}''=u(1-u)||[J,H]||_HS^2/p.
Thus the coefficient in (3.1) has the correct factor; there is no hidden
factor two in the curvature.

Let M0=lambda_max(rho) (not the embedded matrix M), and r=m/M0.
The entropy Hessian satisfies

 D^2 D_rel(rho||D)[H,H]=Tr(H Dlog(rho)[H])
                         >= ||H||_HS^2/M0.               (3.5)

Indeed in an eigenframe the log divided difference is at least 1/M0,
including the diagonal limit. The fixed log D term is affine.
Equations (3.2) and (3.5) imply

 D^2 Phi(rho)[H,H]
 <=sum_j h(t_j)/m [||[J_j,H]||_HS
                +||H||_op||[J_j,rho]||_HS/m]^2
                   -alpha ||H||_HS^2/M0.                (3.6)

4. FIXED COLD BLOCH DIRECTIONS AND FULL NEGATIVE INDEX

Write X=e+e*, Y=i(e*-e). For v=(v_x,v_y,v_z) real, put
 H_v=I tensor (v_x X+v_y Y+v_z Z), ell=|v|.
These are trace-zero Hermitian directions in the original physical
occupation coordinates, with

 ||H_v||_op=ell, ||H_v||_HS^2=4ell^2, [J_w,H_v]=0,
 ||[J_c,H_v]||_HS^2=4(v_x^2+v_y^2+2v_z^2)<=8ell^2.        (4.1)

They generally do NOT commute with rho. Since ||J_j||_HS=sqrt(2),
subtracting (M0+m)I/2 from rho in its commutator gives

 ||[J_j,rho]||_HS <=sqrt(2)(M0-m).                        (4.2)

This is just ||JA-AJ||_HS<=2||A||_op||J||_HS. It is a bound on the
actual signed matrices in one common physical state. For each j it is
attained by a trace-one state with eigenvalues m,m,M0,M0 aligned with
N_j, when 2m+2M0=1. The cold commutator upper bound in (4.1) is attained
by H=I tensor Z. No simultaneous sharpness of all estimates is asserted.

Put eta=(1-r)/r. Applying (3.6) to the three-dimensional real space in
(4.1) gives

 D^2 Phi[H_v,H_v] <= (4ell^2/M0) [ U_3(r)-alpha ],
 U_3(r)=[h(t_w) eta^2+h(R)(2+eta)^2]/(2r).                (4.3)

This is also a general usable index criterion: U_3(r)<alpha implies
negative index at least three at those actual fields. Each displayed
upper bound increases as r decreases. If r>=2/3 and h(t_w)<=1/2, then

 U_3(r) <= U(R):=3/32+(75/16)h(R)
              =3(R^2+24R+1)/[32(R^2-R+1)].              (4.4)

The two-dimensional equatorial space v_z=0 has the stronger bound

 D^2 Phi[H_v,H_v] <= (4ell^2/M0) [ U_2(r)-alpha ],
 U_2(r)=[h(t_w)eta^2/2+h(R)(1+eta/sqrt(2))^2]/r.         (4.5)

These are genuine full-Hessian tests: choosing a frame for rho never
occurs in (4.1)-(4.5). A negative definite k-dimensional subspace gives
at least k negative eigenvalues of the full 15-dimensional real
trace-one density Hessian, by the min-max principle.

5. EXACT CONTINUUM FIELD CERTIFICATE FOR (A)

Set
 f(R)=8(R^2-1)(R^2-R+1)/[(R^2+R+1)(R^2+24R+1)].
By (2.4) and (4.4),

 alpha-U(R)=U(R)[f(R)-log R]/log R.                       (5.1)

Here is an analytic continuum proof of a strict uniform margin on
16<=R<=2048. The derivative of f(R)-log R is

 N(R)/[R(R^2+R+1)^2(R^2+24R+1)^2],
 N(R)=-R^8+158R^7-261R^6-982R^5-2664R^4
                         -982R^3-261R^2+158R-1.

After R=v+16 its numerator is

 -v^8+30v^7+10267v^6+593994v^5+16979896v^4
       +279627306v^3+2708477659v^2+14399856126v+32530605279.

Its descending coefficients have exactly one sign change. Descartes'
rule, its positive constant term and negative leading coefficient show
that it has exactly one positive root, across which its sign changes
from positive to negative. Hence f(R)-log R increases then decreases
on R>=16. Its minimum on the closed interval [16,2048] is at an endpoint.
Using log 2<7/10, the exact endpoint comparisons are

 f(16)-4 log 2 >163880/58331-14/5
                         =2766/291655=:delta0,
 f(2048)-11 log 2
 >140668768894968/17807043512321-77/10
 =35545338500963/178070435123210 >delta0.                 (5.2)

For completeness log 2<7/10 follows from
exp(7/10)>1+7/10+(7/10)^2/2+(7/10)^3/6=12013/6000>2.
Thus throughout the entire interval,

 alpha-U(R) > (3/32) delta0/(77/10)
             =4149/35931896=:kappa0 >1/10000.            (5.3)

Every trace-one state with r>=2/3 has
M0<=1/(1+3r)<=1/3. From (4.3)-(5.3), for every nonzero v,

 D^2 Phi(rho)[H_v,H_v]
       < -12 kappa0 ell^2 < -(3/2500)ell^2.              (5.4)

As ||H_v||_HS^2=4ell^2, its Rayleigh quotient is less than -3/10000.
This proves all of (A), including the asserted negative index, the
attained cap and the entire warm field range. Nothing was sampled in
the continuum argument. Constants are sufficient, not claimed optimal.

6. EXACT SEPARATED-PAIR REFINEMENT FOR (B)

At (b,B)=(3 log 2,12 log 2), one has

 t_w=2, R=16, h(t_w)=1/3, h(R)=136/4097,
 alpha=255/(1456 log 2)>1/4.                              (6.1)

For r>=3/5, eta<=2/3, and 1/sqrt(2)<5/7. On the equatorial space,
(4.5) therefore yields

 U_2(r) <= (5/3)[(1/3)(2/3)^2/2
                     +(136/4097)(1+10/21)^2]
          =233410/956529,
 1/4-233410/956529=22889/3826116.                         (6.2)

Also M0<=1/(1+3r)<=5/14. Hence for each nonzero equatorial v,

 D^2 Phi[H_v,H_v]
  < -(56/5)(22889/3826116)ell^2
   =-(45778/683235)ell^2 < -ell^2/15.                    (6.3)

Its Hilbert-Schmidt Rayleigh quotient is less than -1/60. This proves
(B) for every complex density and every eigenframe, with the ratio
endpoint included. At the same fields r>=2/3 gives index three already
from 1/4-U(16)=5/7712; this is consistent with (A).

7. EXACT IMPLICATION FOR ORIGINAL FIRST CONTACT, AND REMAINING CASE

A local minimum of Phi on faithful trace-one Hermitian densities must
have PSD full Hessian. Equations (5.4) and (6.3) therefore exclude local
and global minima without any hypothesis on their value or gradient.
In particular, every attained-cap first-contact zero of XI.555 in the
field strip (A) necessarily obeys

           lambda_min(rho)/lambda_max(rho) < 2/3,        (7.1)

and at the benchmark pair it necessarily obeys the stronger <3/5.
All the inherited hypotheses remain: global nonnegativity at first
contact, faithful nonscalar equality, scalar-collar separation, full
stationarity and PSD full Hessian. We use these conditions, not a
substitute involving selected commuting directions.

The variations are physically attained. For ell>0,
 |t|<m/ell  ==> rho+tH_v>0, Tr(rho+tH_v)=1,
 X(t)=D^(-1/6)(rho+tH_v)^(1/3)D^(-1/6)>0, T(t)=1.         (7.2)
The fields, cap, CAR jumps and original semigroup rates stay fixed.
Delta(X(t))=Phi(rho+tH_v). At an input stationary zero the acceleration
term from the nonlinear chart vanishes, so this negative second
variation contradicts PSD of the original input Hessian as well.

The old XI.557 stationary floor is retained, not recounted as our result.
Writing embedded roots x_i=lambda_i(rho)^(1/3), it gives

 x_min/x_max > [3R/(28(1+R^3))]^3/33.

The newly excluded sector is the OTHER end of the spectral domain:
first-contact candidates in (A) must also have x_min/x_max<(2/3)^(1/3),
and at the benchmark <(3/5)^(1/3). These are full-matrix index obstructions
at a fixed order-one ratio, not changes to the small-root lower floor.
Repeated spectra are included in both proofs. The scalar Gibbs density
is not excluded: its ratio exp(-(b+B)) is much smaller than these
thresholds in the stated field band.

The remaining faithful nonscalar stationary zeros below these upper
ratios, above the inherited lower floor and outside the inherited scalar
collar/proven sign sectors are NOT decided here. There is no claim that
all other full stationary points have PSD Hessian, that the critical cap
equals the attained cap everywhere, or that a negative native deficit
exists. The result does not address independent larger caps, other signs,
additional modes or an interval of exponents in place of s=3.

8. EXACT ACTUAL FOUR-ROOT ATTAINMENT BEYOND COMMUTING HESSIAN TESTS

All definitions in this section are exact. Put c=3/5, s=4/5 and

 U0=[[c,s,0,0],[0,0,c,s],[0,0,s,-c],[s,-c,0,0]],
 v0=(1,1,1,i)^T/2, zeta=(9999-200i)/10001,
 V=I+(zeta-1)v0 v0*, U=V diag(1,i,1,i) U0,
 n=(100,99,98,97), T=sum n_i^3=3824164,
 p_i=n_i^3/T, rho_*=U diag(p_i) U*.

U0 is orthogonal, ||v0||=1 and |zeta|=1, so U is exactly unitary.
At the actual benchmark fields of (6.1), rho_* is a faithful trace-one
state with four distinct masses, ratio 912673/1000000>2/3, and the
physical positive input D^(-1/6)rho_*^(1/3)D^(-1/6).
The exact replay verifies Im(rho_01 rho_12 rho_20)!=0; consequently no
diagonal rephasing makes it real. It also verifies [rho_*,D]!=0. Its
actual empty-occupation probabilities are

 q_w=413909895/831423134,
 q_c=9561223097/19122732082,
 |q_w-1/2|>1/1000.                                      (8.1)

Thus it is outside the old balanced occupation box. All three rank-two
spectral splits, up to complements, have

          ||[P,J_w]||_HS^2>9/10>1/16.                    (8.2)

The distinct masses make these the exhaustive rank-two spectral cuts.
None meets the strongest X.500.C squared warm-cut threshold.

Here is an exact, finite certificate for ALL commuting Hessian directions,
not just the seven binary ones. Define actual w^j_ik=|(U*J_jU)_ik|^2 and,
for i!=k, set

 C_ik=sum_j [
 (t_j^2 n_i^2 n_k+t_j n_i n_k^2) w^j_ik
 +(t_j^2 n_k^2 n_i+t_j n_k n_i^2) w^j_ki]
                       /[2(1+t_j^3)T], C_ii=0,
 Lc=diag(C 1)-C, Cov=diag(p)-p p^T.

These entries are rational. The alpha bound in (6.1) can be sharpened by
the exact atanh logarithm series to alpha<253/1000. replay.py verifies
that the three leading principal minors of the 3-by-3 principal block
(on labels 0,1,2) of

                   Lc-(253/1000)Cov                     (8.3)

are strictly positive rational numbers. Its full 4-by-4 matrix annihilates
the constant vector. Sylvester's criterion on that principal block,
subtracting the fourth coordinate from any vector, proves that (8.3)
is positive on every nonconstant real vector modulo constants. The
native formula X.(499.4) is therefore strictly positive on EVERY nonzero
commuting Hermitian trace-zero direction at rho_*.

Nevertheless (5.4) gives a three-dimensional NEGATIVE full-Hessian
subspace there, and the exact replay separately computes the energy
Hessian in those three noncommuting physical directions using first
and second divided differences. Subtracting the rational entropy lower
bound 4alpha/M0>1/M0 makes that 3-by-3 form strictly negative definite.
This independent exact finite calculation corroborates the analytic
index theorem at a non-rephasable actual input.

The fixture has POSITIVE original value, with the exact enclosure

                     2/5 < Phi(rho_*) < 1/2.             (8.4)

This is not a negative Wu witness and is not claimed to be stationary.
The fixture illustrates the qualitative gap between commuting curvature
and full matrix index; the new theorem is the all-frame exclusion, not
the existence of such a gap (already known in X.500.E). No assertion of
disjointness from all previous positive-deficit sectors is made.

9. EXACT REPLAY, CLOCK AND DELIVERY BOUNDARY

Run python3 -B replay.py in this directory. Its certificate.json and
replay.stdout.log report actual results. The checks use rational,
Gaussian-rational and exact radical arithmetic, with positive-tail
atanh sums for logarithms. Specifically, for x>=1 and y=(x-1)/(x+1),

 2 sum_{k=0}^{N-1} y^(2k+1)/(2k+1) <= log x
 <=2 sum_{k=0}^{N-1} y^(2k+1)/(2k+1)
                +2 y^(2N+1)/[(2N+1)(1-y^2)].

Binary scaling reduces all log arguments to [1,2]; N=32 suffices.
The replay verifies source hashes, the derivative polynomial and
endpoint comparisons, the CAR and physical norms, exact source energy
versus directed cells, the full versus commuting fixture Hessians, an
actual noncommutative instance of the perspective square, occupation
and phase invariants, and the strict native value. Exact principal-minor
signs are computed, not inferred from floating-point eigenvalues.
These finite checks corroborate the analytic continuum proofs in
sections 3-6; they do not replace their quantifiers by samples.

Nothing changes the original clock: exp(-u L) has rate-one Wick
coherence and rate-two centered occupation, as verified in Wu (3.26).
The inherited static derivative is
 d/depsilon log ||D^(1/[2(3+epsilon)])
                  exp(-u(epsilon)L)X
                  D^(1/[2(3+epsilon)])||_(3+epsilon) at 0
                   =-Phi(rho)/[9 A(B)],
 u(epsilon)=(1/2)log[B_(3+epsilon)(B)/B_3(B)],
 B_p(B)=sinh((1-1/p)B/2)/sinh(B/(2p)).
Curvature is not substituted for the sign of Phi in this identity.
No unrestricted sharp norm/time theorem is deduced.

Only the assigned research folder and the required sshx completion
paths were written. There was no checkout, repository mutation, Lean
build, delegation or external message. Original paper/source/status
receipts and exact proof/replay evidence are intentionally retained in
this persistent research directory. Exploratory material is removed
after its mathematical content is incorporated; no worktree or build
tree needs cleanup. This is an ordinary analytic proposal by one worker,
with inherited attribution as in section 1 and no invented acceptance.
```

$\square$

## 560. Provenance and scope

The full complex density Hessian of the original two-CAR cubic Wu deficit has a three-dimensional strictly negative subspace throughout the stated cold band and spectral collar. The exact separated field pair also admits a wider two-dimensional exclusion and a faithful complex fixture.

The remaining spectral ratios and the full Wu semigroup conjecture stay open.

Proof SHA-256 `afd0df72759e6eda09c6454b69928a20087ebb5dc0cc58e1a9d13c4fdf05bb8f`.

Independent audit SHA-256 `2b86def27df1950c9e085812fa359235883a21538ad2a717693756fd67da123c`.

[Requests #1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256)

## 追加锚（本行以下为增补区）
