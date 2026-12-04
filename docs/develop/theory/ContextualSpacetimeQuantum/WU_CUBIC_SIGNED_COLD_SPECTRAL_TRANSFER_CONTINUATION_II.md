# Signed cold spectral transfer for Wu's cubic inequality, second continuation

This volume continues [§§70–71 of the first continuation](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION.md#71-residual-and-orthogonal-crossing-warm-gains-on-the-lower-signed-car-slab). That volume has 4,819 lines at the source pin `a8c53038192a22997cc00fc18f41615553358ccb`; the complete proof, runnable arithmetic and receipts for §72 require a linked volume to respect the 5,000-line limit. The earlier volumes retain their bytes, numbering, authorship and source licenses.

This is an append-only theory manuscript, using the repository's `generic-v1` ingestion. It gives an analytic matrix proof and a finite exact rational continuum certificate relative to the explicit inherited physical inputs. It does not assert Lean/kernel verification or official acceptance. Corrections and later results belong after the append anchor.

## 72. Combined thermal-residual coercivity on the physical signed-CAR slab

**Continuation navigation.** The new closed cold-occupation interval is $[29/500,3/50]$. Together with the earlier certificates, the interval is $[29/500,271/4000]$, at the same strict full-fiber margin. Sections 72.1–72.4 present the physical statement and the new residual argument; subsequent sections preserve the author-sealed proof, executable arithmetic, exact receipts and terminal independent audit. Historical statements about pending review inside the author artifacts describe their author stage; the later audit record states the actual review boundary.

### 72.1. Physical normalization and all-state statement

Use ordinary trace, the warm-first basis $00,01,10,11$, and

$$
e=|0\rangle\langle1|,\qquad Z=\operatorname{diag}(1,-1),\qquad
J_w=e\otimes I,\qquad J_c=Z\otimes e.
$$

In particular the literal signed cold entries are $J_c[0,1]=1$ and $J_c[2,3]=-1$. Put

$$
d_t=\frac{\operatorname{diag}(1,t^3)}{1+t^3},\qquad
D=d_2\otimes d_{16},\qquad \gamma_t=\frac9{4(1+t^3)},\qquad
\alpha=\frac{255}{1456\log2},\qquad \theta=\frac{71}{156}.
$$

For a complex trace-one PSD matrix $\rho\in M_4(\mathbb C)$, define

$$
\begin{aligned}
E_t(\rho;J)&=\gamma_t\bigl[\operatorname{Tr}\rho(t^3JJ^*+J^*J)
-t^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^*)
-t\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^*)\bigr],\\
E&=E_2(\rho;J_w),\\
\Delta(\rho)&=E+E_{16}(\rho;J_c)-\alpha D_{\rm rel}(\rho\Vert D).
\end{aligned}
$$

Let $\sigma=\operatorname{Tr}_w\rho$ be the ordinary tensor partial trace and $q=\sigma_{00}$. This $q$ is the physical cold-empty occupation; it is distinct from the deformation parameter in Wu's paper.

**Theorem 72.1 (Strict physical signed cubic deficit on the new closed slab).** Relative to the physical residual, recovery, signed cold and large-marginal inputs explicitly recorded in §§45–46, 59–65 and 69–71, every complex trace-one PSD $\rho\in M_4(\mathbb C)$ satisfies

$$
\frac{29}{500}\le q\le\frac3{50}
\quad\Longrightarrow\quad
\Delta(\rho)>\frac1{10000000}.
$$

The quantifiers include every warm occupation and energy, all complex phases and eigenframes, all spectral multiplicities and ranks $1,2,3,4$. Combining this theorem with the antecedent gives the same strict inequality for every $q\in[29/500,271/4000]$.

For the original homogeneous cubic problem, every nonzero PSD $X$ has $Y=D^{1/6}XD^{1/6}$, $T=\operatorname{Tr}Y^3>0$ and $\rho=Y^3/T$; the inherited normalization identifies its homogeneous deficit with $T\Delta(\rho)$. Thus the new occupation slab has strict margin $T/10000000$. The Gibbs equality occupation $1/4097$ is outside this slab.

Proof. The matrix estimates below strengthen the warm input to the same physical signed cold/recovery decomposition as §71. The closed rational cover and the separate endpoint, high-energy and large-marginal branches complete the argument. The full analytic proof and exact executable are preserved below; their inherited dependencies are stated rather than presented as newly re-executed results.

### 72.2. Coercivity of the combined diagonal thermal residual

In a cold marginal eigenbasis with the rare coordinate first, write

$$
S=\sqrt\rho=\begin{pmatrix}A&C\\C^*&B\end{pmatrix},\qquad
s=\lambda_{\min}(\sigma),\qquad u=\|C\|_{\rm HS}^2,\qquad
\eta=s-u,\qquad B_0=1-s-u.
$$

For $s>0$ put $v=u/[s(1-s)]\in[0,1]$. All norms below are Hilbert–Schmidt unless marked otherwise. Let $p$ be the squared distance of $S$ from the Hermitian thermal warm product subspace and put

$$
\begin{aligned}
L&=\sqrt{d_2}=\operatorname{diag}(1,\sqrt8)/3,&
a&=\operatorname{Tr}(LA),&t&=\operatorname{Tr}(LB),&c&=\operatorname{Tr}(LC),\\
X&=A-aL,&F&=B-tL,&r&=\|X\|^2+\|F\|^2,&C_0&=C-cL.
\end{aligned}
$$

**Lemma 72.2 (Same-state combined residual).** On $0\le s\le23/1000$, $0\le u\le s(1-s)$, the following hold for the same physical state:

$$
\begin{aligned}
p&=r+2u-2|c|^2,\\
(a+t)c&=-\operatorname{Tr}((X+F)C_0),\\
|c|^2&\le\frac{2ru}{B_0+r},\\
E&\ge p\ge2u+d r,\qquad d=1-\frac{4u}{B_0}>0.
\end{aligned}
$$

For a rational $k\ge2$, in the branch $E\le ku$, put $R_k=(k-2)u/d$. Then

$$
r\le R_k,\qquad \|F\|^2\le R_k,\qquad
\frac{|c|^2}{u}\le\frac{2R_k}{B_0+R_k}\quad(u>0).
$$

Proof. Marginal diagonality gives $\operatorname{Tr}((A+B)C)=0$. Orthogonality gives $\operatorname{Tr}(LC_0)=\operatorname{Tr}((X+F)L)=0$. Expanding proves the exact trace identity even for complex $C$. Since $A,B,L$ are PSD, $a,t\ge0$, and Cauchy–Schwarz gives

$$
(a+t)^2|c|^2\le2r(u-|c|^2).
$$

Also $t^2=B_0-\|F\|^2$, so $(a+t)^2+2r\ge B_0+r>0$. This proves the trace bound, including $r=0$. Substitute it into the projection identity to obtain

$$
p\ge2u+r\left(1-\frac{4u}{B_0+r}\right)\ge2u+d r.
$$

The denominator is positive because $B_0-4u=1-s-5u\ge1-6s\ge431/500$. The inherited inequality $E\ge p$ then gives the cap bounds, using monotonicity of $2r/(B_0+r)$. This argument inverts no eigenvalue of $\rho$ and applies to singular states.

### 72.3. Direct residual gain at every warm energy

Retain the antecedent's three finite thermal updates, with $w_0=ku$, $T_0=\sqrt{B_0-w_0}$ and $\delta_0=\sqrt\eta+\sqrt{w_0}+1-T_0$:

$$
\begin{aligned}
w_{j+1}&=\min\{w_j,(k-2+2\delta_j^2)u\},\\
T_{j+1}&=\sqrt{B_0-w_{j+1}},\\
\delta_{j+1}&=\min\{\delta_j,(\sqrt\eta+\sqrt{w_{j+1}})/T_{j+1}\},\qquad j=0,1,2.
\end{aligned}
$$

Use $w=\min(w_3,R_k)$, $T=\sqrt{B_0-w}$, $\delta_2^{\rm tr}=\min\{\delta_3^2,2R_k/(B_0+R_k)\}$, $\beta=T/3-\sqrt w$, and

$$
\epsilon=\min\left\{\frac{\sqrt u}{\beta-\sqrt\eta},\frac{\sqrt s}{\beta}\right\}.
$$

Here $\delta_2^{\rm tr}$ denotes a squared trace bound, not the second finite-update iterate. Every use checks $ku\le1/3$, $\beta>\sqrt\eta$, $\epsilon<1/2$ and the positive denominators on the whole tile. Let $Q$ project on the dominant cold coordinate and $P$ on the high spectral pair of $S$. The inherited Sylvester/min–max argument gives $\|P-Q\|_{\rm op}\le\epsilon$, allowing repeated high and zero low eigenvalues. For $\mathcal O_WH=WH(I-W)+(I-W)HW$, the inherited orthogonal-crossing estimate is

$$
\|\mathcal O_PH\|\ge\sqrt{1-4\epsilon^2}\,\|\mathcal O_QH\|-2\epsilon\,\|(I-\mathcal O_Q)H\|.
$$

**Lemma 72.3 (Direct combined-residual all-energy gain).** Put $D_w=\sqrt8\,S J_w-J_wS$ and

$$
\begin{aligned}
A_{\rm cross}&=\sqrt{1-4\epsilon^2}\sqrt{9(1-\delta_2^{\rm tr})},\\
z&=\sqrt2\,(\sqrt\eta/\beta)^{1/3}<1,\\
f(z)&=\frac{(1-z)^2(1+4z+z^2)}{9(1+z+z^2)^2},\qquad \kappa=f(z)/4.
\end{aligned}
$$

Then any certified nonnegative $g_k\le k-2$ satisfying

$$
g_k\le\kappa\left(A_{\rm cross}-6\epsilon\sqrt{R_k/u}\right)_+^2
$$

gives $E\ge(2+g_k)u$ at every warm energy, provided the preceding domain conditions hold in the branch $E\le ku$, $u>0$.

Proof. For Hermitian $H=\left(\begin{smallmatrix}h&z_0\\\overline z_0&j\end{smallmatrix}\right)$, the map $D(H)=\sqrt8 He-eH$ satisfies

$$
\|D(H)\|^2=9|z_0|^2+(\sqrt8h-j)^2\le9\|H\|^2,\qquad D(L)=0.
$$

Thus $\|(I-\mathcal O_Q)D_w\|^2\le9r\le9R_k$. The exact complex off-block identity is

$$
\|\mathcal O_QD_w\|^2=9u+9(|C_{00}|^2+|C_{11}|^2)-18|c|^2\ge9(u-|c|^2).
$$

The crossing estimate gives $\|\mathcal O_PD_w\|/\sqrt u\ge(A_{\rm cross}-6\epsilon\sqrt{r/u})_+$. The inherited directed cubic scalar ratio proves

$$
E\ge\frac29\|D_w\|^2+\kappa\|\mathcal O_PD_w\|^2\ge p+\kappa\|\mathcal O_PD_w\|^2.
$$

Its algebra is $9(a+b)^2(a^2+b^2)-8(a^2+ab+b^2)^2=(a-b)^2(a^2+4ab+b^2)$ and $f'(z)=2z(z-1)(z+1)/(z^2+z+1)^3\le0$. Both directed high/low crossings are bounded; zero spectral cells use the continuous value. Combining $p\ge2u$ with $r\le R_k$ proves the gain for $E\le ku$. For $E>ku$ the cap $g_k\le k-2$ proves the same result. At $u=0$ no energy-ratio division is needed.

The full slab executable uses this direct gain, taking the maximum over $k=41/20,21/10,11/5$ and the inherited variable gain, including the applicable $49/2304$. It does not use the separate completed-square supplement. Gains are maximized, never added. Each newly computed combined-residual gain is rounded down to a multiple of $10^{-6}$; inherited exact rational coefficients may be retained. A failed domain contributes no new gain.

### 72.4. Signed cold/recovery floors and exact coverage

Retain the physical decomposition

$$
\Delta=\delta_{16}(\sigma)+G+\theta E+(1-\theta)(J_\sigma+R_\sigma)-\alpha K,
$$

with $\delta_{16},G,J_\sigma,R_\sigma\ge0$, $K\le h(s)$ and $K\le H_s(u)-R_{\rm rec}(s,v)$. Here $H_s(u)=s h(u/s)+(1-s)h(u/(1-s))$ with supported endpoint values, and $R_{\rm rec}$ is the inherited maximum of the original, full squared-Hellinger and Bernoulli-KL recovery terms for the same physical state. The squared-Hellinger convention has no factor $1/2$.

The signed cold bound retains $J_c=Z\otimes e$ and weights $256,16$. Its residual in each $E/u$ bin $[k_a,k_b]$ uses the inherited three-update bound for $k_b$; its positive warm term remains the total $\theta k_a u$. The new combined residual changes the admissible all-energy endpoint $2+g$, without spending this warm energy twice. The complete cold formula and all capped norm derivatives are retained in the executable.

The exact cover first tries the entropy-dual floor, then covers every closed $v$ tile, all closed energy bins from $2+g$ to $4$, and the tail $E\ge4u$. It checks whole-slab $q$ derivatives of the actual sufficient floors before evaluating at $q=29/500$. Energy, $v$ and $s$ adjacency, binary-tree identities and widths are checked explicitly; area equality is an additional invariant. Only the inherited all-energy sectors with $s\in[1/1250,3/2500]$, $v\in[19/20,1]$, and with $s\in[3/2500,1/500]$, $v\in[49/50,1]$, on $q\in[1/25,17/250]$, are reused. The sector requiring $q\ge8/125$ is excluded.

For $s\le23/1000$, $E>1/3$, the bound $\Delta>\theta/3-\alpha h(s)$ exceeds $11/100000000$. For $s\ge23/1000$, the inherited 4,071-cell Theorem 45.2 gives $\Delta>72/512125$. The first raw strip includes $s=0$, where positivity forces $u=K=0$; the $u=0$ branch uses the universal floor directly. These cases retain all singular ranks and every warm energy. Choosing a cold eigenbasis never replaces the physical signed jump.

The successful full replay accepts 2,382 of 4,757 tested $s$ cells and 33,018 of 44,598 tested $v$ tiles; it checks 54,982 finite energy bins, including 25,209 signed cold/recovery bins. The exact $sv$ area is $23/1000$ and the $sqv$ volume is $23/500000$. Its least accepted sufficient floor is

$$
\frac{27637305910945091}{250000000000000000000000}
>\frac{11}{100000000}>\frac1{10000000}.
$$

The partition digest is `36ea991c893a51c313f68563f3e46d34d0be609e1c46b599c719fd1909762931`. The least floor is not asserted to be the physical infimum. Every mathematical decision uses integer/rational outward intervals, checked roots and logarithm series; CPU, recursion, cell and cache bounds abort on exhaustion.

### 72.5. Attribution, provenance and verification limits

The source problem remains Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54), cubic exponent $3$, cap $12\log2$, Gibbs odds $8,4096$. Recovery inputs retain their attribution to entropy data processing; Junge–Renner–Sutter–Wilde–Winter, arXiv:1509.07127v3, Theorem 2.1 and Remark 2.2; Sutter–Berta–Tomamichel, arXiv:1604.03023v3, Corollary 4.2. The new combined-residual proof is repository-derived; no literature novelty claim is made.

The author artifacts were supplied from the SSHX research flight `6b1260f45e0ca3adee367531`; the assigned independent Codex CLI audit is flight `6b126625ce2ee747eaf2135b`. The publication editor uses the repository's theory-volume-template instructions and preserves those distinct roles. This is a serial author/reviewer/publication handoff, not a claim of independent model-family consensus. Only actual terminal audit results and actual executions are reported below.

The inherited sector certificates and the 4,071-cell large-$s$ result are dependencies, not newly replayed or independently re-proved here. The manuscript proves this physical two-mode signed-CAR occupation slab, not arbitrary finite signed spins or the full hypercontractivity conjecture.

The separate exploratory target $[.0550,.0600]$ exhausted its 480-second CPU budget with exit 152, produced no JSON receipt and no whole-slab PASS. It is a saved calculation checkpoint, not a theorem, counterexample or mathematical failure. No completed full-occupation assertion below $29/500$ is made.

### 72.6. Preservation and reproduction instructions

The following artifacts preserve the supplied bytes, including author-stage review statements and historical local paths. Those paths are provenance strings; the full-slab replay reads only itself. Save the Python block as `replay.py` and run `python3.12 -B replay.py > fresh-receipt.json`. Compare all non-observational receipt fields recursively; elapsed time, peak RSS, Python version and platform are observations. Do not replace the sealed receipt with a new run.

### 72.7. Verbatim author-sealed proof

`proof.txt`: 21,934 bytes; SHA-256 `6426b101ae4b78f3e07444b9b921c9a7ea43e5a782e24183507f3392cd1e24f7`.

```text
Combined thermal-residual coercivity for the full complex signed cubic fiber
4 December 2026

RESULT: for every complex trace-one PSD signed two-mode density,
 29/500 <= q <= 3/50  =>  Delta(rho)>1/10000000.
This extends the lower endpoint from .0600 to .0580, with every rank,
phase and warm energy retained, relative to the inherited inputs below.
Combined with the antecedent, the certified interval is
 [29/500,271/4000]. There is also a stronger new warm-coupling theorem
with a separately replayed uniform improvement witness.

This is a continuation of ../next-wu-full-slab-below-629-20261204, at theory
source dev a8c53038192a22997cc00fc18f41615553358ccb. Final exact execution
counts and hashes are recorded below.

1. Physical problem and inherited inputs.

Use ordinary trace, warm-first basis 00,01,10,11, e=|0><1|,
Z=diag(1,-1), J_w=e tensor I and J_c=Z tensor e. Put
 d_t=diag(1,t^3)/(1+t^3), D=d_2 tensor d_16,
 gamma_t=9/[4(1+t^3)], gamma=gamma_16,
 alpha=255/(1456 log 2), theta=71/156,
 E_t(rho;J)=gamma_t[Tr rho(t^3 JJ*+J*J)
  -t^2 Tr(rho^(2/3)J rho^(1/3)J*)
  -t Tr(rho^(1/3)J rho^(2/3)J*)],
 E=E_2(rho;J_w), Delta=E+E_16(rho;J_c)-alpha D_rel(rho||D).
Here q=(Tr_w rho)00 is an occupation, not Wu's deformation parameter.
The signed jump retains its literal entries J_c[0,1]=1,J_c[2,3]=-1.
Every statement concerns complex trace-one PSD 4x4 rho, all phases,
all warm occupations and energies, multiplicities and ranks 1--4.

Let sigma=Tr_w rho, s=lambda_min(sigma), and S=sqrt(rho). In a cold
marginal eigenbasis with rare coordinate first write
 S=[[A,C],[C*,B]], u=||C||_HS^2, eta=s-u=Tr A^2,
 Tr B^2=1-s-u, v=u/[s(1-s)] when s>0.
Positivity and Hilbert--Schmidt Cauchy--Schwarz give eta>=s^2 and
0<=v<=1. Let p be the squared HS distance from S to the Hermitian
thermal warm product subspace, and D_w=sqrt8 S J_w-J_w S.

The physical inputs retained from pinned theory Sections 45--46,
59--65 and 69--71 are
 Delta=delta_16(sigma)+G+theta E
       +(1-theta)(J_sigma+R_sigma)-alpha K,
 delta_16,G,J_sigma,R_sigma>=0, p<=E, K<=h(s),
 K<=H_s(u)-R_rec(s,v), H_s(u)=s h(u/s)+(1-s)h(u/(1-s)),
 E<=1/3 => (2/9)||D_w||^2>=p>=2u.
Here h is binary entropy with natural logarithms and
 p0=1-(1-s)v, r0=1-(1-s)v(2-v), p1=sv, r1=sv(2-v),
 R_old=s(1-s)v^2(1-v)^2,
 R_H=s H2(p0,r0)+(1-s)H2(p1,r1),
 R_KL=s d(p0||r0)+(1-s)d(p1||r1),
 R_rec=max(R_old,R_H,R_KL),
 H2(p,r)=(sqrt(p)-sqrt(r))^2+(sqrt(1-p)-sqrt(1-r))^2.
There is no factor 1/2 in H2. Recovery refers throughout to the SAME
physical state. Attribution is entropy data processing; Junge--Renner--
Sutter--Wilde--Winter, arXiv:1509.07127v3, Theorem 2.1 and Remark 2.2;
Sutter--Berta--Tomamichel, arXiv:1604.03023v3, Corollary 4.2.

The nonnegative physical G retains the signed cold jump: warm pinching
contracts cold energy by convexity and covariance; the pinched jumps
e and -e have equal one-mode energies; convexity and homogeneity then
give the marginal bound. Pinching need not preserve the whole energy.
These inherited theorems and older certificates are stated dependencies,
not newly proved or newly independently reviewed in this continuation.

2. New coercivity of the COMBINED diagonal thermal residual.

Put L=sqrt(d_2)=diag(1,sqrt8)/3, a=Tr(LA), t=Tr(LB), c=Tr(LC),
 X=A-aL, F=B-tL, r=||X||^2+||F||^2, B0=1-s-u.
All norms here are HS unless indicated otherwise. A,B,L are PSD, so
a,t>=0. The thermal projection identity is exactly
 p=r+2u-2|c|^2,  t^2=B0-||F||^2.
Let C0=C-cL. Then Tr(LC0)=0 and ||C0||^2=u-|c|^2. Marginal diagonality
and orthogonality give the stronger exact identity
 (a+t)c=-Tr((X+F)C0).
This holds for complex C without changing a conjugation convention.
Indeed Tr((A+B)C)=0; the terms Tr(L C0) and Tr((X+F)L) vanish.
Cauchy--Schwarz and ||X+F||^2<=2r yield
 (a+t)^2 |c|^2 <= 2r(u-|c|^2).
Since (a+t)^2>=t^2=B0-||F||^2 and ||F||^2<=r, we have
 [(a+t)^2+2r]>=B0+r>0, hence
 |c|^2 <= 2ru/(B0+r).                                    (1)
The only denominator is a positive scalar B0+r. No inverse of rho or
a low eigenvalue is used. If r=0 the inequality gives c=0 directly.

Consequently, whenever B0>4u,
 E>=p>=2u+r[1-4u/(B0+r)]>=2u+d r,
 d=1-4u/B0>0.                                            (2)
On 0<=s<=23/1000, 0<=u<=s(1-s), the condition is automatic:
B0-4u=1-s-5u>=1-6s>=431/500>0. Formula (2) actually gives E>=2u
on this small-s region at arbitrary energy, although the replay still
uses the inherited large-energy branch separately.

For a rational cap k>=2 in the branch E<=k u put
 R_k=(k-2)u/d.                                           (3)
Equations (1)--(2), and monotonicity of 2r/(B0+r), prove
 r<=R_k, ||F||^2<=R_k, |c|^2/u<=2R_k/(B0+R_k), for u>0.  (4)
These statements concern the same physical r, c and E. They are not
separate scalar optimizations or an assumption of equality attainment.

3. Crossing estimates using the same residual.

The predecessor's finite thermal recurrence remains available. For
E<=k u<=1/3 start w0=k u, T0=sqrt(B0-w0),
delta0=sqrt(eta)+sqrt(w0)+1-T0, and make exactly three updates
 w_{j+1}=min(w_j,(k-2+2 delta_j^2)u),
 T_{j+1}=sqrt(B0-w_{j+1}),
 delta_{j+1}=min(delta_j,(sqrt(eta)+sqrt(w_{j+1}))/T_{j+1}).
On checked domains this gives ||F||^2<=w3, |c|<=delta3 sqrt(u).
It is finite induction, not an unproved limiting or fixed-point claim.
Use
 w=min(w3,R_k), T=sqrt(B0-w),
 delta2=min(delta3^2,2R_k/(B0+R_k)),
 beta=T/3-sqrt(w), A0=sqrt(eta),
 epsilon=min(sqrt(u)/(beta-A0),sqrt(s)/beta).
Then B>=beta I. For beta>A0, min--max separates the two largest S
eigenvalues from the other two. With Q projecting on the dominant cold
coordinate and P on that high pair, the inherited Sylvester/min--max
argument gives ||P-Q||_op<=epsilon. Repeated high eigenvalues and zero
low eigenvalues are allowed.

For any projection W put O_W H=WH(I-W)+(I-W)HW. These are orthogonal
projections on complex HS space. Their reflection formula gives
||O_P-O_Q||<=2 epsilon; orthogonality and reverse triangle inequality give
 ||O_P H|| >= sqrt(1-4 epsilon^2)||O_Q H||
                   -2 epsilon||(I-O_Q)H||,              (5)
provided epsilon<1/2. This is the predecessor's orthogonal-crossing
lemma, applied without changing its complex-matrix scope.

For Hermitian H=[[h,z],[conj(z),j]], define D(H)=sqrt8 H e-eH. Directly,
 ||D(H)||^2=9|z|^2+(sqrt8 h-j)^2<=9||H||^2.
The difference is (h+sqrt8 j)^2+9|z|^2>=0. Since D(L)=0, the new
combined residual gives the sharper bound
 ||(I-O_Q)D_w||^2=||D(X)||^2+||D(F)||^2<=9r<=9R_k.        (6)
This replaces the predecessor's bound 8eta+9w3. Also the exact identity
 ||O_Q D_w||^2=9u+9(|C00|^2+|C11|^2)-18|c|^2
and |c|^2<=|C00|^2+|C11|^2 imply
 ||O_Q D_w||^2>=9(u-|c|^2)>=9(1-delta2)u.                (7)
No restriction on phases is used.

For completeness, the warm coercivity used in (9) also follows directly
from these same 2x2 identities. If Tr(LH)=0, then h=-sqrt8 j and
 ||D(H)||^2-(9/2)||H||^2=(81/2)j^2>=0.
Apply this to X,F and combine with the first inequality in (7):
 (2/9)||D_w||^2>=r+2(u-|c|^2)=p.
Thus this part of (9) holds without an extra small-energy assumption.
The universal directed ratio 8/9 below also gives E>=(2/9)||D_w||^2,
so p<=E has a direct proof here as well. In the actual replay each
spectral cap is nevertheless checked to satisfy k*u<=1/3.

Put A_cross=sqrt(1-4epsilon^2)*sqrt(9(1-delta2)). Equations (5)--(7)
then give, retaining the ACTUAL residual r,
 ||O_P D_w||/sqrt(u) >= (A_cross-6epsilon sqrt(r/u))_+.    (8)
The direct bound obtained by substituting r<=R_k is valid as well.

4. Completion of squares and an all-energy gain.

The directed cubic spectral calculation of inherited Lemma 69.2 gives
 z=sqrt2 (sqrt(eta)/beta)^(1/3)<1,
 f(z)=(1-z)^2(1+4z+z^2)/[9(1+z+z^2)^2], kappa=f(z)/4,
 E>=(2/9)||D_w||^2+kappa||O_P D_w||^2
   >=p+kappa||O_P D_w||^2.                              (9)
Its scalar algebra is
 9(a+b)^2(a^2+b^2)-8(a^2+ab+b^2)^2
  =(a-b)^2(a^2+4ab+b^2),
 f'(z)=2z(z-1)(z+1)/(z^2+z+1)^3<=0.
The positive high/low spectral gap and z<1 bound BOTH crossing
directions. Zero spectral cells have their continuous value. This is
the same directed spectral proof as the predecessor, with the improved
thermal quantities; it does not require rho to be faithful.

Combining (2), (8), (9), with x=sqrt(r/u), b=6epsilon, gives
 (E-2u)/u >= d x^2+kappa(A_cross-bx)_+^2
             >= kappa A_cross^2 d/(d+kappa b^2).         (10)
For the last inequality, A_cross<=(A_cross-bx)_++bx and weighted
Cauchy--Schwarz give
 A_cross^2<=[d x^2+kappa(A_cross-bx)_+^2]*(b^2/d+1/kappa).
Here d,kappa>0. This proves (10) for all x>=0, including the region
where the positive part is zero. It keeps the two contributions to
THE SAME energy; no separately valid bounds are added together.

Let g_k be a certified nonnegative lower bound for the right side of
(10), capped by k-2. If E>k u, E>=(2+g_k)u follows from that cap. If
E<=k u<=1/3, the checked preceding proof applies. Therefore the bound
 E>=(2+g_k)u                                             (11)
holds at EVERY warm energy. A certified direct gain from (8), with
r<=R_k, is also valid. The maximum of these gains, the inherited
variable gain, and applicable 49/2304 is valid. Gains are not summed.
Whole-tile domain failures contribute no new gain. All returned gains
are rounded down to a multiple of 10^-6.

The successful FULL slab replay uses the direct gain from (8), substituting
r<=R_k and then squaring its checked positive right side. Its
joint_warm_gain takes the maximum over k=41/20,21/10,11/5 and the
inherited variable gain (including applicable 49/2304). This is exactly
the implementation in replay.py, with no completion term. The stronger
completion theorem (10) is additionally verified in coupling-replay.py.
It has its own exact witness receipt, coupling-receipt.json. It is not
used to claim a completed slab below .0580.

5. Combination with signed cold energy, entropy and recovery.

Retain the exact marginal cold identity of inherited Sections 59,69:
 x=s^(1/3), y=(1-s)^(1/3), xi=(q-s)/(1-2s),
 M1=(x^2+(y^2-x^2)xi)(y-(y-x)xi),
 M2=(x+(y-x)xi)(y^2-(y^2-x^2)xi),
 c0=1-(alpha/gamma)log(4097/4096), lambda=1056/273,
 C=gamma[c0-lambda q+256(q-M1)+16(q-M2)],
 delta_16(sigma)=C+alpha h(s).
The retained universal floor is
 Delta>=C+theta E+alpha[h(s)-H_s(u)+R_rec(s,v)].           (12)

The predecessor's signed cold graph formula is retained verbatim.
For each E/u bin [ka,kb], its cold residual uses the inherited w3 for
k=kb, not the new combined residual; its positive warm term uses the
TOTAL energy lower bound theta*ka*u. It gives
 Delta>=gamma[Bbase-O(w3)-Tc(w3)]
       +theta*ka*u+alpha[h(s)-H_s(u)+R_rec(s,v)],          (13)
 Bbase=c0-lambda q+272[s(1-2q)/(1-2s)+xi^2].
The full formulas O,Tc, their capped directed norms, literal signed Z,
weights 256,16, and exact a.e. q derivatives are in the unchanged
cold_formula in replay.py and inherited Theorem 65.1/Sections 69--70.
Its proof inverts only a checked positive high block and bounds total
low mass by eta. The new work changes the allowed all-energy endpoint
2+g, preserving these signed estimates and their provenance.

For 0<=s<=23/1000 first try the inherited entropy-dual floor, uniform
in v. Otherwise cover all v in [0,1] by closed rectangles. Remove the
old fixed 1/50 gain from the inherited entropy primitive before using
the full new energy endpoint. Cover closed E/u bins from 2+g to 4,
using (12) or (13), and use (12) on the whole tail E>=4u. A v tile
passes only when every energy bin and the tail pass. An s strip passes
only when its entire v cover passes. Warm energy appears once in the
final deficit floor. Full recovery is retained as the original maximum.

On (12) cold_cell checks the derivative on the whole q slab. For (13)
the replay checks the derivative of that same explicit sufficient floor,
including capped norm crossings, on the whole q slab before evaluating
at its lower endpoint. The residual and gain do not depend on q. Positive
certified derivative proves monotonicity of this locally Lipschitz floor;
the derivative interval includes zero at a cap crossing as required.
Failures trigger subdivision or another valid floor, never admission.

The only inherited all-energy sectors consumed are
 s in [1/1250,3/2500], v in [19/20,1], q in [1/25,17/250],
 Delta>1/50000;
 s in [3/2500,1/500], v in [49/50,1], q in [1/25,17/250],
 Delta>1/100000.
They contain the entire new q slab. Sector B, requiring q>=8/125, is
excluded. These sector proofs are inherited, not newly executed.

Coverage checks exact adjacency of energy endpoints 2+g through 4,
v endpoints 0 through 1, and s endpoints 0 through 23/1000, together
with binary-tree counts, widths and method areas. Area equality alone
is not a coverage argument. Every accepted floor is strictly greater
than 11/100000000, which exceeds the claimed margin 1/10000000.

For E>1/3 and s<=23/1000, the nonnegative physical remainders and
K<=h(s) give Delta>theta/3-alpha h(s); the exact logarithm brackets
check a floor >11/100000000. For s>=23/1000, inherited Theorem 45.2
(4,071-cell certificate, not newly replayed) applies at odds 2,16 and
q<=1/5, giving Delta>gamma*256/1000=72/512125. At s=0 positivity
forces u=K=0 and the first raw strip includes the endpoint without
s division. At s>0,u=0 use (12) directly; no E/u division is needed.
All new branches require positive u and checked domains. These cases
exhaust ranks 1--4 and every warm energy, including singular rho and
repeated spectral values. A cold eigenbasis is a coordinate choice,
not a replacement of the physical signed jump.

6. Arithmetic and verification boundary.

All mathematical decisions use integer/rational outward intervals.
Cold and new gain calculations round outward at denominator 10^24;
square/cube roots use integer comparisons; logarithms use positive
range-reduced arctanh series with explicit remainder bounds. Inherited
warm/recovery routines use Fractions, sixteen logarithm terms and
10^-12 checked roots. The new replay is standard-library Python 3.12,
single-process, bounded in CPU time, cell counts, recursion and caches.
Exhausting any budget aborts and cannot produce PASS. No Lean, network,
external mutation, model service or multiprocessing is used. Runtime
and memory measurements are observations, not admission criteria.

Source bytes were read at the exact supplied theory SHA from the
existing read-only source repository. The three volume hashes and the
actual immediate antecedent hashes are embedded in the final receipt.
The freshly executed antecedent replay agrees with every supplied
non-observational receipt field. Its independent audit is inherited;
there is no independent review of the new theorem in this continuation.
AST audits identify exactly which inherited arithmetic and physical
formula implementations remain unchanged. The new analytic matrix
lemma and rational replay are conditional on the stated inherited
physical inputs. This is not Lean/kernel or official acceptance.

Attribution remains Jinsong Wu, Sharp Logarithmic Sobolev Inequalities
for q-Araki-Woods Ornstein-Uhlenbeck Semigroups, arXiv:2610.33686v1,
(3.54)--(3.55), cubic exponent 3, cap beta=12 log 2, Gibbs odds 8,4096.
For any nonzero PSD X put Y=D^(1/6) X D^(1/6), T=Tr Y^3>0,
rho=Y^3/T. The inherited normalization equates the original homogeneous
deficit to T Delta(rho). Thus the certified occupation slab supplies
the margin T/10000000 for that homogeneous problem. This is not a
proof for arbitrary finite signed spins or the full hypercontractivity
conjecture. The Gibbs equality occupation 1/4097 lies outside this slab.

7. Final exact full-fiber execution.

VERDICT: PROVED relative to the explicitly inherited physical inputs.
For EVERY complex trace-one PSD physical signed two-mode CAR density,

  29/500 <= q <= 3/50  =>  Delta(rho)>1/10000000.

The new lower endpoint is .0580, a decrease of 1/500=.0020. The supplied
antecedent and its preceding certificates give the combined closed
interval [29/500,271/4000], with the same strict full-fiber margin.

Actual successful command, one process:
 python3.12 -B -u replay.py --progress > receipt.json.tmp 2> replay-progress.txt
The process exited 0. After checking all fields and the source hash,
receipt.json.tmp was renamed to receipt.json. Its source was preserved
during the subsequent lower search and is restored byte-for-byte as
replay.py. The receipt source hash equals the final executable hash.
The optional --progress changes stderr only. Reproduce with
 python3.12 -B replay.py > receipt.json

Accepted/tested s cells: 2382/4757.
Accepted/tested v tiles: 33018/44598.
Finite energy bins: 54982; signed cold/recovery bins: 25209.
Maximum s/v/energy depths: 14/6/11.
No tentative partial v covers were discarded.
Accepted tile counts by method: {"cold_original_1": 1024, "cold_original_2": 896, "joint_energy": 17742, "tilted_dual": 468, "variable_warm": 12888}.
Exact sv method areas: {"cold_original_1": "1/50000", "cold_original_2": "1/62500", "joint_energy": "3802813/8192000000", "tilted_dual": "1059/51200", "variable_warm": "595131/327680000"}.
Their sum is 23/1000; the exact sqv volume is 23/500000.

Least accepted tile floor (a sufficient bound, NOT the physical infimum):
 27637305910945091/250000000000000000000000
 >11/100000000>1/10000000, on [s_lo,s_hi,v_lo,v_hi]=
 ['3309/2560000', '207/160000', '3/4', '4/5'].
This tile uses joint_energy, gain 47299/1000000,
12 energy bins, 8 cold bins.
Minimum used whole-slab cold q-derivative enclosure:
 3975077121519907381853/1000000000000000000000000>0.
Recorded gain range: ['0', '131939/1000000'].
Partition SHA-256: 36ea991c893a51c313f68563f3e46d34d0be609e1c46b599c719fd1909762931.
Full replay SHA-256: 30e74798cd39f942a8fea566a4b5a21e8a47acbaa0ece018ded774b4215b35f3.
Observed wall time: 220.4330317080021 seconds; peak RSS
50184192 bytes on Darwin; Python 3.12.13.
Hard CPU limit: 360 seconds. Structural limits: 12000 tested s cells,
250000 tested v tiles, maximum s/v/energy depths 26/11/11.

8. Uniform new physical-coupling witness and its exact replay.

On the ENTIRE closed rectangle
 s in [14999/10000000,15001/10000000],
 v in [8999/10000,9001/10000],
at comparison cap k=21/10, the new exact supplement proves
 original inherited rounded all-energy gain = 55047/1000000,
 direct combined-residual gain = 59177/1000000,
 completed-square rounded all-energy gain = 69269/1000000.
Therefore every physical state on this rectangle, at EVERY warm energy,
 satisfies E >= (2069269/1000000)u >= (2069/1000)u.
The gain improvement over the inherited coefficient is
 7111/500000 > 13/1000.
The old diagonal-norm upper-bound expression divided by u is >17/10;
the new valid upper-bound expression is <1 throughout the rectangle.
The new |c|^2/u upper bound is <1/3000. These are comparisons of
sufficient estimates, with no physical attainment assertion.

Actual command, one process:
 python3.12 -B coupling-replay.py > coupling-receipt.json.tmp
It exited 0; validated output was atomically renamed to
coupling-receipt.json. The witness checks whole-rectangle integer/rational
intervals, the exact square-completion polynomial identity and the
global positive denominator 1-s-5u>=431/500 on the small-s region.
It also pins 33 unchanged immediate-antecedent function ASTs,
the embedded cold arithmetic and the full executable source SHA.
Coupling replay SHA-256: 8bb05fdb4de9782d0636d97fb7e0420fff9688bfd2866df6ce836b8d6ad52d89.
Observed time 0.030561915948055685 seconds, peak RSS
37486592 bytes. Hard CPU limit: 30 seconds.

9. Inheritance, bounded lower exploration and cleanup.

The fresh antecedent replay in inherited-replay.json exited 0 and
equals every non-observational field of the supplied receipt. Observed
time was 153.16487654205412 seconds, RSS 51986432 bytes.
The antecedent audit hashes agree with theory Section 71.9. This
continuation has no separate independent reviewer or official acceptance.

At the exact supplied theory SHA, the read-only volume bytes matched
the pinned objects. Their SHA-256 hashes are:
 WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md:
 63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6 (304582 bytes).
 WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md:
 8aedff959bbee8831d5d6244d22fcca65750cbd3b90408926965524f8081e6f5 (196420 bytes).
 WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION.md:
 452aa57493332fc16156d0a9977de0062a650798f1605b1f26a633f414db998d (216616 bytes).

The retained original Wu TeX was reread at labels qubit:energy,
same:spin-lsi, same:alpha, spin:relations and spin:Sblocks. Its hash is
 c7b5362c6e6fa7ade9cb1364acbfca9a14ddcb8e0eaddafbe18c77647406d80c.

An additional exploratory full-cover run targeted [.0550,.0600], using
the completed-square gain. It was single-process with hard CPU limit
480 seconds and exited 152 (=128+SIGXCPU 24). It produced NO JSON receipt
and NO whole-slab PASS. The last emitted progress was 1200 accepted
s strips, endpoint 26703/20480000, and 28314 v tiles. This is a
calculation budget boundary, not evidence of a negative physical state
or failure of Wu. No completed occupation claim below .0580 is made.
The exact attempt source and progress are preserved as
below-0550-replay.py and below-0550-progress.txt for same-problem recovery.
Its new matrix identities and uniform witness have been preserved and
verified in the separate coupling supplement regardless of that limit.

All mathematical work and durable evidence are in this directory.
Duplicate temporary source copies, the diagnostic probe and redundant
provenance/progress files have been removed. The successful full replay,
coupling replay, their receipts, fresh antecedent receipt and the bounded
lower-search recovery source/log are retained. No worktree was created,
and no Lean or external source writes were performed. Only the requested
runner result envelope and completion sentinel are published outside
this directory, at the explicitly specified attempt path.
```

### 72.8. Complete runnable full-slab arithmetic

`replay.py`: 58,786 bytes; SHA-256 `30e74798cd39f942a8fea566a4b5a21e8a47acbaa0ece018ded774b4215b35f3`.

```python
"""Exact residual-coupled full fibers for physical signed CAR, q in [.0580,.0600], with combined diagonal thermal-residual warm gains.

Pinned variable warm gain, recovery primitives and cold interval arithmetic.
New residual-assisted and orthogonal-crossing warm gains; inherited cold bins.
All mathematical decisions use integer/rational arithmetic. Standard library,
one process, no network or subprocesses, no file writes; reads only itself.
Run: python3.12 -B replay.py > receipt.json
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt
import json
import sys
import hashlib
from pathlib import Path
import time
import resource

assert sys.version_info >= (3, 12)
import argparse
parser=argparse.ArgumentParser()
parser.add_argument('--progress',action='store_true')
ARGS=parser.parse_args()
Q0,Q1=Q(29,500),Q(3,50)
SC = Q(23, 1000)
S_GAIN, V_GAIN = Q(1,500), Q(19,20)
S_WIDTH = SC / 2**14
S_CUTS = [Q(0), Q(1,2000), Q(1,1250), Q(3,2500), Q(3,2000), Q(1,625), S_GAIN, SC]
TARGET = Q(1, 10_000_000)
FLOOR = Q(11, 100_000_000)
THETA, GAMMA = Q(71, 156), Q(9, 4*4097)
WARM_GAIN = Q(49,2304)  # Proved in warm sibling, proof.txt (9), before rounding.
EXTRA_GAIN = WARM_GAIN-Q(1,50)
LAMBDA = Q(1056, 273)
CEXP = Q(27254048792, 10**12)
TILT = Q(26, 25)
SCALE = 10**12
V_CUTS=[Q(0),Q(4,5),Q(17,20),Q(22,25),Q(9,10),Q(23,25),Q(47,50),Q(19,20),Q(49,50),Q(1)]


def sqrt_up(v):
    """Least multiple of 10^-12 whose square is >= v."""
    assert v >= 0
    n = isqrt(v.numerator*SCALE*SCALE//v.denominator)
    if n*n*v.denominator < v.numerator*SCALE*SCALE:
        n += 1
    ans = Q(n,SCALE)
    assert ans*ans >= v
    assert n == 0 or Q(n-1,SCALE)**2 < v
    return ans


def hellinger_tile(a,b,l,r):
    """Lower bound for weighted measured-recovery Hellinger on a closed tile.

    Uses (p-q)^2/(p+q+2 sqrt(pq)), with factored homogeneous
    complementary terms. All denominators are bounded ABOVE.
    """
    g = min(l*l*(1-l)**2, r*r*(1-r)**2)
    # Row 0, outcome 0: both probabilities increase in s, decrease in v.
    p, q = 1-(1-b)*l, 1-(1-b)*l*(2-l)
    d0 = p+q+2*sqrt_up(p*q)
    # Row 1, outcome 1: both probabilities decrease in s and v.
    p, q = 1-a*l, 1-a*l*(2-l)
    d1 = p+q+2*sqrt_up(p*q)
    # The two other terms combine exactly as
    # 2 s(1-s) v(1-v)^2 / (1+sqrt(2-v))^2.
    h = min(l*(1-l)**2, r*(1-r)**2)
    d2 = (1+sqrt_up(2-l))**2
    return (a*(1-a)**2*g/d0 + a*a*(1-a)*g/d1
            +2*a*(1-a)*h/d2)


def log_series(v):
    assert 1 <= v <= 2
    z = (v-1)/(v+1)
    z2, power, lo = z*z, z, Q(0)
    for j in range(16):
        lo += 2*power/(2*j+1)
        power *= z2
    return lo, lo+2*power/(33*(1-z2))


L2, U2 = log_series(Q(2))


@lru_cache(maxsize=512)
def logs(v):
    assert v > 0
    k = 0
    while v >= 2:
        v /= 2
        k += 1
    while v < 1:
        v *= 2
        k -= 1
    lo, hi = log_series(v)
    if k >= 0:
        return lo+k*L2, hi+k*U2
    return lo+k*U2, hi+k*L2


AL, AU = Q(255,1456)/U2, Q(255,1456)/L2
CL = 1-AU/GAMMA*logs(Q(4097,4096))[1]


@lru_cache(maxsize=512)
def cube_up(v):
    assert 0 <= v <= 1
    lo, hi = 0, SCALE
    while lo < hi:
        m = (lo+hi)//2
        if m**3*v.denominator >= v.numerator*SCALE**3:
            hi = m
        else:
            lo = m+1
    ans = Q(lo,SCALE)
    assert ans**3 >= v
    assert lo == 0 or Q(lo-1,SCALE)**3 < v
    return ans


@lru_cache(maxsize=512)
def entropy_lower(s):
    if s == 0 or s == 1:
        return Q(0)
    return -s*logs(s)[1]-(1-s)*logs(1-s)[1]


def entropy_upper(s):
    if s == 0 or s == 1:
        return Q(0)
    return -s*logs(s)[0]-(1-s)*logs(1-s)[0]


def alpha_lower_times(value):
    return (AL if value >= 0 else AU)*value


def alpha_upper_times(value):
    return (AU if value >= 0 else AL)*value


def cold_cell(a,b):
    """Signed cold nonentropy part, uniformly on [a,b] x [Q0,Q1]."""
    x,y = cube_up(b),cube_up(1-a)
    assert 0 <= x < y <= 1
    A,B = y*y-x*x,y-x
    def f1(v): return (x*x+A*v)*(y-B*v)
    def f2(v): return (x+B*v)*(y*y-A*v)
    def d1(v): return A*y-B*x*x-2*A*B*v
    def d2(v): return B*y*y-A*x-2*A*B*v
    v0,v1 = (Q0-a)/(1-2*a),(Q1-a)/(1-2*a)
    assert 0 <= v0 <= v1 < 1
    assert d1(v1)>0 and d2(v1)>0
    derivative = -LAMBDA+272-(256*d1(v0)+16*d2(v0))/(1-2*a)
    assert derivative > 0
    bound = GAMMA*(CL-LAMBDA*Q0+256*(Q0-f1(v0))+16*(Q0-f2(v0)))
    return bound,derivative


def dual_correction_lower(a):
    """Increasing, analytically cancelled tilted entropy-dual correction."""
    d = CEXP*TILT+(1-CEXP*TILT)*a
    e = 1-(1-1/TILT)*a
    f = -a*logs(d)[1]-(1-a)*logs(e)[1]
    assert f >= 0
    return AL*f


def kl_tile(a,b,l,r):
    # Joint monotonicity of d(p||q) along each ordered coordinate.
    p0, q0 = 1-(1-a)*r, 1-(1-b)*l*(2-l)
    p1, q1 = b*r, a*l*(2-l)
    def lower(p,q):
        return p*logs(p/q)[0]+(1-p)*logs((1-p)/(1-q))[0]
    row0 = lower(p0,q0) if 0<q0<p0<1 else Q(0)
    row1 = lower(p1,q1) if 0<p1<q1<1 else Q(0)
    return a*max(Q(0),row0)+(1-b)*max(Q(0),row1)


def recovery_correction_lower(a,b,l,r):
    """Uniform lower bound for the full entropy/warm cost on a v-cell.

    Two entropy tangents give a function affine in v and concave in s.
    Its four corners suffice. The extra recovery term is bounded below
    on the whole cell, not merely evaluated at its corners.
    """
    assert 0 < a < b <= SC and 0 <= l < r <= 1
    m = (a+b)/2
    anchor = min(r,max(l,Q(994,1000)))
    assert 0 < anchor < 1
    p1,p2 = (1-m)*anchor,m*anchor
    z,w = p1/(1-p1),p2/(1-p2)
    lz = logs(z*w)[0]
    L1,L2v = logs(1+z)[1],logs(1+w)[1]
    # A = 2 theta + alpha log(z*w) >= -4. Then the tangent
    # function has second s-derivative <= -alpha/[s(1-s)]+8 < 0.
    assert 2*THETA+alpha_lower_times(lz) >= -4
    assert AL > Q(1,4) and SC*(1-SC) < Q(1,32)
    corners=[]
    for s in (a,b):
        for v in (l,r):
            u=s*(1-s)*v
            expr=entropy_lower(s)-s*L1-(1-s)*L2v+u*lz
            corners.append(2*THETA*u+alpha_lower_times(expr))
    g=min(l*l*(1-l)*(1-l),r*r*(1-r)*(1-r))
    recovery=AL*max(a*(1-a)*g,hellinger_tile(a,b,l,r),kl_tile(a,b,l,r))
    # Uniform minimum of theta*u/50 on a tile wholly in the gain regime.
    gain = THETA*a*(1-a)*l/50 if b<=S_GAIN and l>=V_GAIN else Q(0)
    return min(corners)+recovery+gain,recovery



def floor24(value):
    return Q(value.numerator*10**24//value.denominator,10**24)

def ceil24(value):
    return -floor24(-value)

def algebra_audit():
    """Exact arithmetic for every finite warm-gain constant and physical CAR."""
    emax=Q(21,10)*S_GAIN
    assert emax==Q(21,5000) < Q(1,3)
    assert emax < Q(13,200)**2
    b2min=1-2*S_GAIN
    t2min=b2min-emax
    assert b2min==Q(249,250) and t2min==Q(4959,5000)
    assert t2min>Q(199,200)**2
    assert Q(199,200)/3-Q(13,200)==Q(4,15)
    amin2=S_GAIN*(1-V_GAIN+S_GAIN*V_GAIN)
    assert amin2==Q(519,5000000) < Q(13,125000) < Q(103,10000)**2
    assert Q(103,10000)+Q(13,200)+Q(1,200) < Q(81,1000)
    gap=Q(4,15)-Q(103,10000)
    assert gap>Q(1,4)
    assert 16*S_GAIN < Q(9,50)**2
    assert 9-18*Q(81,1000)**2 > Q(29,10)**2
    assert Q(189,20)<Q(31,10)**2
    off_floor=Q(29,10)-2*Q(9,50)*Q(31,10)
    assert off_floor==Q(223,125)>Q(7,4)
    assert Q(103,10000)/Q(4,15)<Q(1,25)
    # Cubing 2*(1/25)^(2/3)<1/4 eliminates every irrational.
    assert Q(8,625)<Q(1,64)
    # For 0<=z<=1/2, 2-2z-2z^2-z^3 >=3/8.
    assert 2-2*Q(1,2)-2*Q(1,2)**2-Q(1,2)**3==Q(3,8)>0
    assert Q(1,4)/9==Q(1,36)
    assert Q(1,4)*Q(1,36)==Q(1,144)
    assert Q(1,144)*Q(7,4)**2==Q(49,2304)>Q(1,50)
    assert Q(2)+Q(49,2304)>Q(101,50)

    def poly_mul(a,b):
        out=[Q(0)]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                out[i+j]+=x*y
        return out
    # 9(1+z)^2(1+z^2)-8(1+z+z^2)^2
    #       = (1-z)^2(1+4z+z^2).
    lhs=[9*x-8*y for x,y in zip(poly_mul([1,2,1],[1,0,1]),
                                       poly_mul([1,1,1],[1,1,1]))]
    assert lhs==poly_mul([1,-2,1],[1,4,1])
    # Difference of numerator and denominator in the second ratio.
    assert [x-y for x,y in zip([1,4,1,0,0],
                               poly_mul([1,1,1],[1,1,1]))]==[0,2,-2,-2,-1]
    # ||Off_Q D||^2 identity: diag coefficients and Re(c00 conj(c11)).
    # m=(c00+sqrt(8)c11)/3; cross coefficients here divide out sqrt(8).
    assert [18-2,18-16,-4]==[16,2,-4]

    jw=[[0,0,1,0],[0,0,0,1],[0,0,0,0],[0,0,0,0]]
    jc=[[0,1,0,0],[0,0,0,0],[0,0,0,-1],[0,0,0,0]]
    ident=[[int(i==j) for j in range(4)] for i in range(4)]
    zero=[[0]*4 for _ in range(4)]
    def mm(a,b):
        return [[sum(a[i][k]*b[k][j] for k in range(4))
                 for j in range(4)] for i in range(4)]
    def adj(a): return [list(row) for row in zip(*a)]
    def add(a,b): return [[a[i][j]+b[i][j] for j in range(4)]
                          for i in range(4)]
    for j in (jw,jc):
        assert mm(j,j)==zero
        assert add(mm(j,adj(j)),mm(adj(j),j))==ident
    assert add(mm(jw,jc),mm(jc,jw))==zero
    assert add(mm(jw,adj(jc)),mm(adj(jc),jw))==zero
    d=[Q(1,9*4097),Q(4096,9*4097),Q(8,9*4097),Q(8*4096,9*4097)]
    for jump,t in ((jw,2),(jc,16)):
        for i in range(4):
            for j in range(4):
                if jump[i][j]:
                    assert d[j]==t**3*d[i]
    assert 1-Q(255,1456)/Q(9,28)==THETA
    assert GAMMA==Q(9,4*(1+16**3))
    assert Q(9,4*(1+2**3))==Q(1,4)
    assert Q(8,9)*Q(1,4)==Q(2,9)
    return {'warm_small_energy_cap':str(emax),
            'rare_block_norm_square_upper':str(amin2),
            'spectral_gap_lower':str(gap),
            'crossing_off_norm_coefficient_lower':str(off_floor),
            'proved_energy_gain_coefficient':str(Q(49,2304)),
            'used_energy_gain_coefficient':'1/50',
            'signed_CAR_and_Gibbs_ratios':'PASS',
            'directed_scalar_ratio_identity':'PASS'}

def warm_point_enclosures(s,v,q):
    """Two-sided enclosure of the inherited sufficient scalar bound."""
    assert 0<s<SC and 0<v<1 and s<q<1-s
    u=s*(1-s)*v
    xi=(q-s)/(1-2*s)
    xu,yu=cube_up(s),cube_up(1-s)
    xl,yl=max(Q(0),xu-Q(1,SCALE)),max(Q(0),yu-Q(1,SCALE))
    assert xl**3<=s<=xu**3 and yl**3<=1-s<=yu**3
    def mix(x,y):
        return ((x*x+(y*y-x*x)*xi)*(y-(y-x)*xi),
                (x+(y-x)*xi)*(y*y-(y*y-x*x)*xi))
    m1l,m2l=mix(xl,yl)
    m1u,m2u=mix(xu,yu)
    cu=1-AL/GAMMA*logs(Q(4097,4096))[0]
    cold_lo=GAMMA*(CL-LAMBDA*q+256*(q-m1u)+16*(q-m2u))
    cold_hi=GAMMA*(cu-LAMBDA*q+256*(q-m1l)+16*(q-m2l))
    ilo=entropy_lower(s)-s*entropy_upper(u/s)-(1-s)*entropy_upper(u/(1-s))
    ihi=entropy_upper(s)-s*entropy_lower(u/s)-(1-s)*entropy_lower(u/(1-s))
    bare_lo=cold_lo+2*THETA*u+alpha_lower_times(ilo)
    bare_hi=cold_hi+2*THETA*u+alpha_upper_times(ihi)
    old=s*(1-s)*v*v*(1-v)**2
    def h_upper(p,q):
        def term(x,y):
            root_floor=max(Q(0),sqrt_up(x*y)-Q(1,SCALE))
            assert root_floor**2<=x*y
            return (x-y)**2/(x+y+2*root_floor)
        return term(p,q)+term(1-p,1-q)
    def kl_upper(p,q):
        assert 0<p<1 and 0<q<1
        return p*logs(p/q)[1]+(1-p)*logs((1-p)/(1-q))[1]
    p0,q0=1-(1-s)*v,1-(1-s)*v*(2-v)
    p1,q1=s*v,s*v*(2-v)
    hhi=s*h_upper(p0,q0)+(1-s)*h_upper(p1,q1)
    khi=s*kl_upper(p0,q0)+(1-s)*kl_upper(p1,q1)
    rlo=max(old,hellinger_tile(s,s,v,v),kl_tile(s,s,v,v))
    rhi=max(old,hhi,khi)
    assert 0<=rlo<=rhi
    prior_lo,prior_hi=bare_lo+AL*rlo,bare_hi+AU*rhi
    gain=THETA*u/50 if s<=S_GAIN and v>=V_GAIN else Q(0)
    new_lo,new_hi=prior_lo+gain,prior_hi+gain
    assert prior_lo <= prior_hi and new_lo <= new_hi
    extra=THETA*u*EXTRA_GAIN if s<=S_GAIN and v>=V_GAIN else Q(0)
    full_lo,full_hi=new_lo+extra,new_hi+extra
    assert full_lo<=full_hi
    return full_lo,full_hi

COLD_SOURCE = r'''
"""Outward fixed-rational continuum certificate for cold_bound.py.

Only Python's integer arithmetic is used for certificate inequalities.
Run: python3 exact_replay.py
"""
from fractions import Fraction as Q
from math import isqrt
import hashlib
import json
import sys
from pathlib import Path
from functools import lru_cache

sys.dont_write_bytecode=True

SCALE=10**24


def floor_ratio(n,d):
    return n//d


def ceil_ratio(n,d):
    return -((-n)//d)


def icbrt(n):
    assert n>=0
    a,b=0,1 << ((n.bit_length()+2)//3)
    while a+1<b:
        m=(a+b)//2
        if m**3<=n:
            a=m
        else:
            b=m
    return b if b**3<=n else a


class I:
    __slots__=('lo','hi')
    def __init__(self,a,b=None,raw=False):
        if raw:
            self.lo,self.hi=a,b
        else:
            a=Q(a)
            b=a if b is None else Q(b)
            self.lo=floor_ratio(a.numerator*SCALE,a.denominator)
            self.hi=ceil_ratio(b.numerator*SCALE,b.denominator)
        assert self.lo<=self.hi
    @staticmethod
    def lift(x):
        return x if isinstance(x,I) else I(x)
    def __add__(self,y):
        y=I.lift(y)
        return I(self.lo+y.lo,self.hi+y.hi,raw=True)
    __radd__=__add__
    def __neg__(self):
        return I(-self.hi,-self.lo,raw=True)
    def __sub__(self,y):
        return self+-I.lift(y)
    def __rsub__(self,y):
        return I.lift(y)+-self
    def __mul__(self,y):
        y=I.lift(y)
        z=[self.lo*y.lo,self.lo*y.hi,self.hi*y.lo,self.hi*y.hi]
        return I(floor_ratio(min(z),SCALE),ceil_ratio(max(z),SCALE),raw=True)
    __rmul__=__mul__
    def inv(self):
        assert self.lo>0 or self.hi<0
        return I(floor_ratio(SCALE*SCALE,self.hi),ceil_ratio(SCALE*SCALE,self.lo),raw=True)
    def __truediv__(self,y):
        return self*I.lift(y).inv()
    def __rtruediv__(self,y):
        return I.lift(y)*self.inv()
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        if n==0:
            return I(1)
        if n==2:
            a,b=self.lo,self.hi
            low=0 if a<=0<=b else min(a*a,b*b)
            return I(floor_ratio(low,SCALE),ceil_ratio(max(a*a,b*b),SCALE),raw=True)
        z=I(1)
        for _ in range(n):
            z=z*self
        return z
    def sqrt(self):
        assert self.lo>=0
        a=isqrt(self.lo*SCALE)
        b=isqrt(self.hi*SCALE)
        return I(a,b+(b*b<self.hi*SCALE),raw=True)
    def cbrt(self):
        assert self.lo>=0
        a=icbrt(self.lo*SCALE*SCALE)
        b=icbrt(self.hi*SCALE*SCALE)
        return I(a,b+(b**3<self.hi*SCALE*SCALE),raw=True)
    def log(self):
        assert self.lo>0
        a=log_point(Q(self.lo,SCALE))
        b=log_point(Q(self.hi,SCALE))
        return I(a[0],b[1])
    def cap(self,upper):
        upper=I.lift(upper)
        return I(min(self.lo,upper.lo),min(self.hi,upper.hi),raw=True)
    def show(self):
        return [str(Q(self.lo,SCALE)),str(Q(self.hi,SCALE))]


def log_series(x):
    z=(x-1)/(x+1)
    z2=z*z
    p=z
    sm=Q(0)
    for j in range(24):
        sm+=2*p/(2*j+1)
        p*=z2
    return sm,sm+2*p/(49*(1-z2))


LOG2=log_series(Q(2))


@lru_cache(maxsize=2048)
def log_point(x):
    j=0
    while x>=2:
        x/=2
        j+=1
    while x<1:
        x*=2
        j-=1
    a,b=log_series(x)
    c,d=LOG2 if j>=0 else LOG2[::-1]
    return a+j*c,b+j*d


LN2=I(*LOG2)
ALPHA=I(Q(255,1456))/LN2
GAMMA=I(Q(9,4*4097))
THETA=I(Q(71,156))
LAM=I(Q(1056,273))
CC=1-ALPHA/GAMMA*I(Q(4097,4096)).log()


@lru_cache(maxsize=2048)
def hpoint(x):
    if x==0 or x==1:
        return I(0)
    x=I(x)
    return -x*x.log()-(1-x)*(1-x).log()


def entropy(x):
    """Range from endpoint concavity/monotonicity, including zero."""
    assert 0<=x.lo<=x.hi<=SCALE
    a,b=Q(x.lo,SCALE),Q(x.hi,SCALE)
    ha,hb=hpoint(a),hpoint(b)
    low=min(ha.lo,hb.lo)
    high=LN2.hi if 2*x.lo<=SCALE<=2*x.hi else max(ha.hi,hb.hi)
    return I(low,high,raw=True)


def cell_bounds(sa,sb,va,vb,qa,qb,ka,kb):
    s,v,q=I(sa,sb),I(va,vb),I(qa,qb)
    u=s*(1-s)*v
    Ehi=I(kb)*u
    # Lower and upper energy ratios are independent of the physical variables.
    Elo=I(ka)*u
    ell=s-u
    # s-u = s[1-(1-s)v] has dependency; this form keeps ell nonnegative.
    ell=s*(1-(1-s)*v)
    assert ell.lo>=0
    beta=(1-s-u-Ehi).sqrt()/3-Ehi.sqrt()
    rare=ell.sqrt()
    assert beta.lo>rare.hi
    angle=(u.sqrt()/(beta-rare)).cap(s.sqrt()/beta)
    assert angle.hi<SCALE
    graph=angle/(1-angle**2).sqrt()
    m=beta**2-ell
    assert m.lo>0
    kappa=(1-s-m)/m
    assert kappa.lo>=SCALE
    rootk=kappa.sqrt()
    traceL=(1+I(8).sqrt())/3
    tau=traceL+(2-traceL**2).sqrt()*Ehi.sqrt()
    z=tau*(Ehi/2).sqrt()+s/2
    d=2*z*(1/m+1/(1-s-ell-m)).sqrt()
    xi=(q-s)/(1-2*s)
    assert 0<xi.lo<xi.hi<SCALE//2
    a=(xi*(1-xi)).sqrt()
    b,c=1-xi,xi
    coef=(176*(b+c*rootk+a*graph)**2
          +96*(b*rootk+c+a*graph)**2
          +544*a*a*rootk-272*a*a)
    assert coef.lo>0
    over=(272*a*ell+2*a*(176*c+96*b)*d*s.sqrt()+s*coef)
    lhigh=(b+2*a*angle+c*angle**2).cap(1)
    hlow=(c+2*a*angle+b*angle**2).cap(1)
    ll=(a*(1+angle**2)+angle).cap(1)
    eroot=ell.cbrt()
    cross=((256*eroot**2+16*eroot)*lhigh**2
           +(256*eroot+16*eroot**2)*hlow**2+272*ell*ll**2)
    x,y=s.cbrt(),(1-s).cbrt()
    surplus=((256*x*x*y+16*x*y*y)*(1-xi)**2
             +(256*x*y*y+16*x*x*y)*xi**2)
    cold=GAMMA*(surplus-over-cross)
    base=CC-LAM*q+272*(s*(1-2*q)/(1-2*s)+xi**2)
    H=s*entropy((1-s)*v)+(1-s)*entropy(s*v)
    deficit=GAMMA*(base-over-cross)+THETA*Elo+ALPHA*(entropy(s)-H)
    return cold,deficit


def warm_only(sa,sb,va,vb,qa,qb,k):
    s,v,q=I(sa,sb),I(va,vb),I(qa,qb)
    xi=(q-s)/(1-2*s)
    x,y=s.cbrt(),(1-s).cbrt()
    surplus=((256*x*x*y+16*x*y*y)*(1-xi)**2
             +(256*x*y*y+16*x*x*y)*xi**2)
    base=CC-LAM*q+272*(s*(1-2*q)/(1-2*s)+xi**2)
    H=s*entropy((1-s)*v)+(1-s)*entropy(s*v)
    return GAMMA*(base-surplus)+THETA*k*s*(1-s)*v+ALPHA*(entropy(s)-H)


def uniform_grid(a,b,n):
    return [a+(b-a)*i/n for i in range(n+1)]


def certify(domain,energy_intervals,cold_target=None,delta_target=None):
    """A partition proves entire closed cells; unsuccessful cells bisect."""
    # The widths normalize bisection, not any analytic estimate.
    widths=[b-a for a,b in domain]
    stack=[tuple(domain)]
    count=0
    mincold=None
    mindelta=None
    mincoldcell=None
    mindeltacell=None
    maxdepth=0
    total_volume=Q(0)
    depths=[0]
    while stack:
        box=stack.pop()
        depth=depths.pop()
        (sa,sb),(va,vb),(qa,qb)=box
        cs=[]
        ds=[]
        for ka,kb in energy_intervals:
            c,d=cell_bounds(sa,sb,va,vb,qa,qb,ka,kb)
            cs.append(c.lo)
            ds.append(d.lo)
        if delta_target is not None:
            ds.append(warm_only(sa,sb,va,vb,qa,qb,energy_intervals[-1][1]).lo)
        cmin,dmin=min(cs),min(ds)
        ok=(cold_target is None or Q(cmin,SCALE)>cold_target)
        ok=ok and (delta_target is None or Q(dmin,SCALE)>delta_target)
        if ok:
            count+=1
            volume=Q(1)
            for aa,bb in box:
                volume*=bb-aa
            total_volume+=volume
            if mincold is None or cmin<mincold:
                mincold,mincoldcell=cmin,box
            if mindelta is None or dmin<mindelta:
                mindelta,mindeltacell=dmin,box
            maxdepth=max(maxdepth,depth)
            continue
        if depth>=24:
            raise AssertionError(('uncertified',box,Q(cmin,SCALE),Q(dmin,SCALE)))
        dim=max(range(3),key=lambda i:(box[i][1]-box[i][0])/widths[i])
        left,right=list(box),list(box)
        a,b=box[dim]
        m=(a+b)/2
        left[dim]=(a,m)
        right[dim]=(m,b)
        stack.extend([tuple(left),tuple(right)])
        depths.extend([depth+1,depth+1])
    domain_volume=Q(1)
    for aa,bb in domain:
        domain_volume*=bb-aa
    assert total_volume==domain_volume
    result=dict(accepted_closed_cells=count,max_bisection_depth=maxdepth,
                exact_partition_volume=str(total_volume))
    if cold_target is not None:
        result.update(min_cold_lower_exact=str(Q(mincold,SCALE)),
                      cold_minimum_cell=[[str(a),str(b)] for a,b in mincoldcell])
    if delta_target is not None:
        result.update(min_deficit_lower_exact=str(Q(mindelta,SCALE)),
                      deficit_minimum_cell=[[str(a),str(b)] for a,b in mindeltacell])
    return result

'''

INHERITED_FUNCTION_AST_SHA256 = {'sqrt_up': 'ad37d5e3a10a30bd97416a19de43b42a66e89b77e9feb0bea52c01ef9f1cdc5d', 'hellinger_tile': '211f04efb0ff21382cd2938df4ce330b660f0ad8cf23539e08a08bae94334313', 'log_series': '4476bbda94c1703000c4497ee8a77ddb773a28ef4e2a30f1b6c807b58a3dc959', 'logs': '4d789439896522f0fd56059151ff958960e980bdc14878003ce544b7b2afdb96', 'cube_up': '9435db487e09005677ce263ee74abb5c667c1ea94b2183bd5a0cc9d045f51682', 'entropy_lower': 'aac1fc3b615ebe204210a0515fb3d0cfa4620d99788c8d35b800292f372a48d2', 'entropy_upper': 'ebf89f91e87dd0e9401b45ab445c3671284824db98ff0448f8b834158a29dd04', 'alpha_lower_times': '3b3ae2cfd02f1c09a6a5e7e709a1f123e41bdd6f5da3e6991ef89dd41b0564b4', 'alpha_upper_times': 'e86b03dc94b40c9bcc2ffe18eccf9bd10e65db9fa814dbc62ab36bf5525f54ab', 'cold_cell': '94185a4173b14e8da501abb263032442db80303bdfa2901186e09e98ebd3b148', 'dual_correction_lower': '69846d631169ae972cfefa0d57f4bbe114d781d80302f45d5e8d24d7482426ec', 'kl_tile': 'f5980c65109415c6f04ab3009cd8815c6379cd0c613132c7652571aca54ea996', 'recovery_correction_lower': '634c3f5774bd5abff65b89b453c74f176ecfe065a82ed4c1b02468e8dd2aa3e4', 'algebra_audit': '9689129a46378f9112c304cc1e866d5eb44841f18556b60bdce780258a47dd52'}

COLD_PREFIX_AST_SHA256 = '20ca9c3beb3322c15e5c169c418e28f1a45359c4e4cc009472869f172750de2d'

_cold_namespace={'__name__':'embedded_cold_replay'}
exec(compile(COLD_SOURCE,'<pinned cold exact replay>','exec'),_cold_namespace)
from types import SimpleNamespace
COLD=SimpleNamespace(**_cold_namespace)
I=COLD.I


def variable_warm_gain(a,b,l,r):
    """Proved finite coefficient g with E >= (2+g)u on a whole tile.

    The small-energy branch is E<=21u/10; its complementary branch
    gives g=1/10. The directed cubic spectral-ratio gap decreases in z.
    No sample or floating value enters the coefficient.
    """
    assert 0<a<=b<=SC and 0<=l<=r<=1
    fixed=WARM_GAIN if b<=S_GAIN and l>=V_GAIN else Q(0)
    if b>Q(1,500) or l<Q(4,5):
        return fixed
    s,v=I(a,b),I(l,r)
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    cap=I(Q(21,10))*u
    assert 3*cap.hi<COLD.SCALE
    amin=eta.sqrt()
    tmin=(1-s-u-cap).sqrt()
    beta=tmin/3-cap.sqrt()
    if beta.lo<=amin.hi:
        return fixed
    eps=(u.sqrt()/(beta-amin)).cap(s.sqrt()/beta)
    if eps.hi>=COLD.SCALE:
        return fixed
    delta=amin+cap.sqrt()+1-tmin
    offsq=9-18*delta**2
    if offsq.lo<=0:
        return fixed
    off=offsq.sqrt()-2*eps*I(Q(189,20)).sqrt()
    z=I(2).sqrt()*(amin/beta).cbrt()
    if off.lo<=0 or z.hi>=COLD.SCALE:
        return fixed
    # f'(z)=2z(z-1)(z+1)/(z^2+z+1)^3 <= 0 on [0,1].
    zu=I(Q(z.hi,COLD.SCALE))
    gap=(1-zu)**2*(1+4*zu+zu**2)/(9*(1+zu+zu**2)**2)
    gain=gap*I(Q(off.lo,COLD.SCALE))**2/4
    # Round down to keep all subsequent energy endpoints small rationals.
    rounded=Q(gain.lo*10**6//COLD.SCALE,10**6)
    return max(fixed,min(Q(1,10),rounded))



def coupled_thermal_residual(s,v,k,rounds=3):
    """Upper bound for the dominant-block thermal residual, at E<=k*u.

    The exact projection identity gives F^2 <= (k-2+2*delta^2)*u.
    Each finite update uses only a previously proved trace bound delta.
    The returned intervals enclose the pointwise bound functions.
    """
    assert k>=2 and rounds>=0
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    fbar=I(k)*u
    assert 3*fbar.hi<=COLD.SCALE
    tmin=(1-s-u-fbar).sqrt()
    assert tmin.lo>0
    delta=eta.sqrt()+fbar.sqrt()+1-tmin
    for _ in range(rounds):
        fbar=fbar.cap((I(k-2)+2*delta**2)*u)
        tmin=(1-s-u-fbar).sqrt()
        assert tmin.lo>0
        delta=delta.cap((eta.sqrt()+fbar.sqrt())/tmin)
    return fbar,tmin,delta

def residual_warm_gain(a,b,l,r,details=False):
    """All-energy gain from a finite residual upper bound in a low-energy branch.

    Every candidate cap K is considered independently: E>K*u implies
    gain K-2; E<=K*u supplies coupled_thermal_residual, a sharper high
    eigenvalue floor, and a smaller trace obstruction. Orthogonal HS splitting further reduces
    the crossing loss, using only the diagonal residual. The proof of the
    directed relative gain is otherwise exactly Lemma 69.2.
    """
    inherited=variable_warm_gain(a,b,l,r)
    best=inherited
    records=[]
    if a<=0 or l<=0:
        return (best,records) if details else best
    s,v=I(a,b),I(l,r)
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    amin=eta.sqrt()
    for cap in (Q(41,20),Q(21,10),Q(11,5)):
        try:
            w,t,delta=coupled_thermal_residual(s,v,cap)
            beta=t/3-w.sqrt()
            assert beta.lo>amin.hi
            eps=(u.sqrt()/(beta-amin)).cap(s.sqrt()/beta)
            assert eps.hi<COLD.SCALE
            offsq=9-18*delta**2
            assert offsq.lo>0
            total_off=offsq.sqrt()-2*eps*(I(Q(9,2)*cap)).sqrt()
            orth_off=None
            if 2*eps.hi<COLD.SCALE:
                orth_off=(1-4*eps**2).sqrt()*offsq.sqrt()-2*eps*((8*eta+9*w)/u).sqrt()
            offlower=total_off.lo if orth_off is None else max(total_off.lo,orth_off.lo)
            off=I(Q(offlower,COLD.SCALE))
            z=I(2).sqrt()*(amin/beta).cbrt()
            assert off.lo>0 and z.hi<COLD.SCALE
            zu=I(Q(z.hi,COLD.SCALE))
            gap=(1-zu)**2*(1+4*zu+zu**2)/(9*(1+zu+zu**2)**2)
            gain=gap*I(Q(off.lo,COLD.SCALE))**2/4
            rounded=Q(gain.lo*10**6//COLD.SCALE,10**6)
            accepted=max(Q(0),min(cap-2,rounded))
            best=max(best,accepted)
            records.append(dict(cap=str(cap),gain=str(accepted),
                residual_ratio=(w/u).show(),trace_ratio=delta.show(),
                beta=beta.show(),epsilon=eps.show(),z=z.show(),
                crossing_norm_lower=off.show(),total_crossing_enclosure=total_off.show(),
                orthogonal_crossing_enclosure=None if orth_off is None else orth_off.show(),
                gap=gap.show()))
        except (AssertionError,ZeroDivisionError):
            records.append(dict(cap=str(cap),gain='0',domain_certified=False))
    return (best,records) if details else best


def cap_derivative(value,derivative):
    """Interval for the a.e. derivative of min(1,value)."""
    if value.hi<=COLD.SCALE:
        return derivative
    if value.lo>=COLD.SCALE:
        return I(0)
    return I(min(0,derivative.lo),max(0,derivative.hi),raw=True)


def joint_thermal_bounds(s,v,cap):
    """Bound BOTH diagonal thermal residuals by the excess E-2u.

    X=A-Tr(LA)L, F=B-Tr(LB)L, r=||X||^2+||F||^2.
    Marginal diagonality gives (a+t)c=-Tr((X+F)(C-cL)), hence
    |c|^2 <= 2*r*u/(1-s-u+r).  The exact projection identity gives
    E >= p >= 2*u + (1-4*u/(1-s-u))*r.
    The returned R bounds r in the branch E<=cap*u.
    """
    assert cap>=2
    u=s*(1-s)*v
    b0=1-s-u
    d=1-4*u/b0
    assert b0.lo>0 and d.lo>0
    R=I(cap-2)*u/d
    trace2=2*R/(b0+R)
    oldw,oldt,olddelta=coupled_thermal_residual(s,v,cap)
    w=oldw.cap(R)
    t=(b0-w).sqrt()
    assert t.lo>0
    trace2=trace2.cap(olddelta**2)
    return R,w,t,trace2


def joint_warm_gain(a,b,l,r,details=False):
    """All-energy directed warm gain using the combined residual.

    Diag_Q D_w=D(X) direct-sum D(F), so its squared norm is <=9*R.
    The exact off-block identity and |Tr(LC)|^2<=||diag C||^2 give
    ||Off_Q D_w||^2 >= 9*(1-trace2)*u.
    Other spectral steps are the inherited orthogonal-crossing proof.
    """
    best=variable_warm_gain(a,b,l,r)
    records=[]
    if a<=0 or l<=0:
        return (best,records) if details else best
    s,v=I(a,b),I(l,r)
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    for cap in (Q(41,20),Q(21,10),Q(11,5)):
        try:
            assert (I(cap)*u).hi*3<=COLD.SCALE
            R,w,t,trace2=joint_thermal_bounds(s,v,cap)
            beta=t/3-w.sqrt()
            assert beta.lo>eta.sqrt().hi
            eps=(u.sqrt()/(beta-eta.sqrt())).cap(s.sqrt()/beta)
            assert 2*eps.hi<COLD.SCALE
            offsq=9*(1-trace2)
            assert offsq.lo>0
            off=(1-4*eps**2).sqrt()*offsq.sqrt()-2*eps*(9*R/u).sqrt()
            z=I(2).sqrt()*(eta.sqrt()/beta).cbrt()
            assert off.lo>0 and z.hi<COLD.SCALE
            zu=I(Q(z.hi,COLD.SCALE))
            gap=(1-zu)**2*(1+4*zu+zu**2)/(9*(1+zu+zu**2)**2)
            gain=gap*I(Q(off.lo,COLD.SCALE))**2/4
            accepted=max(Q(0),min(cap-2,Q(gain.lo*10**6//COLD.SCALE,10**6)))
            best=max(best,accepted)
            records.append(dict(cap=str(cap),gain=str(accepted),
                joint_residual_ratio=(R/u).show(),cold_residual_ratio=(w/u).show(),
                trace_ratio_square=trace2.show(),beta=beta.show(),epsilon=eps.show(),
                z=z.show(),crossing_norm=off.show(),gap=gap.show()))
        except (AssertionError,ZeroDivisionError):
            records.append(dict(cap=str(cap),gain='0',domain_certified=False))
    return (best,records) if details else best


def cold_formula(sa,sb,va,vb,qa,qb,ka,kb,derivative=False):
    """Residual-refined physical signed deficit floor, plus q derivative.

    The q derivative is that of the same explicit sufficient expression,
    with the coupled thermal residual from E<=kb*u; theta*ka*u stays total energy. It proves continuum
    monotonicity when used over [Q0,Q1]; no derivative of rho is taken.
    """
    s,v,q=I(sa,sb),I(va,vb),I(qa,qb)
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    ebar,tmin,_=coupled_thermal_residual(s,v,kb)
    beta=tmin/3-ebar.sqrt()
    assert beta.lo>eta.sqrt().hi
    eps=(u.sqrt()/(beta-eta.sqrt())).cap(s.sqrt()/beta)
    assert eps.hi<COLD.SCALE
    g=eps/(1-eps**2).sqrt()
    m=beta**2-eta
    assert m.lo>0
    kap=(1-s-m)/m
    assert kap.lo>=COLD.SCALE
    assert (1-s-eta-2*m).lo>0
    rootk=kap.sqrt()
    tau0=(1+I(8).sqrt())/3
    tau=tau0+(2-tau0**2).sqrt()*ebar.sqrt()
    zz=tau*(ebar/2).sqrt()+s/2
    d=2*zz*(1/m+1/(1-s-eta-m)).sqrt()
    xi=(q-s)/(1-2*s)
    assert 0<xi.lo<=xi.hi<COLD.SCALE//2
    aa=(xi*(1-xi)).sqrt()
    bb,cc=1-xi,xi
    f1=bb+cc*rootk+aa*g
    f2=bb*rootk+cc+aa*g
    over=272*aa*eta+2*aa*(176*cc+96*bb)*d*s.sqrt()+s*(176*f1**2+96*f2**2+544*aa**2*rootk-272*aa**2)
    bd=bb+2*aa*eps+cc*eps**2
    cd=cc+2*aa*eps+bb*eps**2
    ld=aa*(1+eps**2)+eps
    B,C,L=bd.cap(1),cd.cap(1),ld.cap(1)
    er=eta.cbrt()
    cb,ccross=256*er**2+16*er,256*er+16*er**2
    cross=cb*B**2+ccross*C**2+272*eta*L**2
    base=COLD.CC-COLD.LAM*q+272*(s*(1-2*q)/(1-2*s)+xi**2)
    if not derivative:
        H=s*COLD.entropy((1-s)*v)+(1-s)*COLD.entropy(s*v)
        return COLD.GAMMA*(base-over-cross)+COLD.THETA*I(ka)*u+COLD.ALPHA*(COLD.entropy(s)-H)
    dx=1/(1-2*s)
    da=dx*(1-2*xi)/(2*aa)
    df1=-dx+dx*rootk+da*g
    df2=-dx*rootk+dx+da*g
    dover=272*da*eta+2*d*s.sqrt()*(da*(176*cc+96*bb)+80*aa*dx)+s*(352*f1*df1+192*f2*df2+(1088*rootk-544)*aa*da)
    dB=cap_derivative(bd,-dx+2*da*eps+dx*eps**2)
    dC=cap_derivative(cd,dx+2*da*eps-dx*eps**2)
    dL=cap_derivative(ld,da*(1+eps**2))
    dcross=2*cb*B*dB+2*ccross*C*dC+544*eta*L*dL
    dbase=-COLD.LAM+544*(xi-s)/(1-2*s)
    return COLD.GAMMA*(dbase-dover-dcross)


def predecessor_cold_formula(sa,sb,va,vb,qa,qb,ka,kb,derivative=False):
    """Theorem 65.1's actual signed deficit floor, plus q derivative.

    The q derivative is that of the same explicit sufficient expression,
    with Ebar=kb*u and the energy cost theta*ka*u. It proves continuum
    monotonicity when used over [Q0,Q1]; no derivative of rho is taken.
    """
    s,v,q=I(sa,sb),I(va,vb),I(qa,qb)
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    ebar=I(kb)*u
    beta=(1-s-u-ebar).sqrt()/3-ebar.sqrt()
    assert beta.lo>eta.sqrt().hi
    eps=(u.sqrt()/(beta-eta.sqrt())).cap(s.sqrt()/beta)
    assert eps.hi<COLD.SCALE
    g=eps/(1-eps**2).sqrt()
    m=beta**2-eta
    assert m.lo>0
    kap=(1-s-m)/m
    assert kap.lo>=COLD.SCALE
    assert (1-s-eta-2*m).lo>0
    rootk=kap.sqrt()
    tau0=(1+I(8).sqrt())/3
    tau=tau0+(2-tau0**2).sqrt()*ebar.sqrt()
    zz=tau*(ebar/2).sqrt()+s/2
    d=2*zz*(1/m+1/(1-s-eta-m)).sqrt()
    xi=(q-s)/(1-2*s)
    assert 0<xi.lo<=xi.hi<COLD.SCALE//2
    aa=(xi*(1-xi)).sqrt()
    bb,cc=1-xi,xi
    f1=bb+cc*rootk+aa*g
    f2=bb*rootk+cc+aa*g
    over=272*aa*eta+2*aa*(176*cc+96*bb)*d*s.sqrt()+s*(176*f1**2+96*f2**2+544*aa**2*rootk-272*aa**2)
    bd=bb+2*aa*eps+cc*eps**2
    cd=cc+2*aa*eps+bb*eps**2
    ld=aa*(1+eps**2)+eps
    B,C,L=bd.cap(1),cd.cap(1),ld.cap(1)
    er=eta.cbrt()
    cb,ccross=256*er**2+16*er,256*er+16*er**2
    cross=cb*B**2+ccross*C**2+272*eta*L**2
    base=COLD.CC-COLD.LAM*q+272*(s*(1-2*q)/(1-2*s)+xi**2)
    if not derivative:
        H=s*COLD.entropy((1-s)*v)+(1-s)*COLD.entropy(s*v)
        return COLD.GAMMA*(base-over-cross)+COLD.THETA*I(ka)*u+COLD.ALPHA*(COLD.entropy(s)-H)
    dx=1/(1-2*s)
    da=dx*(1-2*xi)/(2*aa)
    df1=-dx+dx*rootk+da*g
    df2=-dx*rootk+dx+da*g
    dover=272*da*eta+2*d*s.sqrt()*(da*(176*cc+96*bb)+80*aa*dx)+s*(352*f1*df1+192*f2*df2+(1088*rootk-544)*aa*da)
    dB=cap_derivative(bd,-dx+2*da*eps+dx*eps**2)
    dC=cap_derivative(cd,dx+2*da*eps-dx*eps**2)
    dL=cap_derivative(ld,da*(1+eps**2))
    dcross=2*cb*B*dB+2*ccross*C*dC+544*eta*L*dL
    dbase=-COLD.LAM+544*(xi-s)/(1-2*s)
    return COLD.GAMMA*(dbase-dover-dcross)


SECTORS=[
 ('cold_original_1',Q(1,1250),Q(3,2500),Q(19,20),Q(1),Q(1,25),Q(17,250),Q(1,50000)),
 ('cold_original_2',Q(3,2500),Q(1,500),Q(49,50),Q(1),Q(1,25),Q(17,250),Q(1,100000)),
 ('cold_extra_B',Q(1,1250),Q(3,2000),Q(47,50),Q(1),Q(8,125),Q(17,250),Q(1,100000)),
]


def sector(a,b,l,r):
    for name,sa,sb,vl,vr,ql,qr,margin in SECTORS:
        if sa<=a<b<=sb and vl<=l<r<=vr and ql<=Q0<=Q1<=qr:
            return name,margin
    return None


def entropy_warm_lower(a,b,l,r):
    value,recovery=recovery_correction_lower(a,b,l,r)
    # Remove the inherited primitive's fixed gain; all energy is accounted
    # by ka in the calling code, using the newly proved variable floor.
    if b<=S_GAIN and l>=V_GAIN:
        value-=THETA*a*(1-a)*l/50
    return value,recovery


def energy_cover(a,b,l,r,cold,correction,recovery,gain):
    """Exact closed energy-ratio cover with an unbounded warm tail."""
    ulow=a*(1-a)*l
    start=2+gain
    baseline=cold+correction
    def warm(k):
        return baseline+THETA*(k-2)*ulow
    if warm(start)>FLOOR:
        return floor24(warm(start)),dict(method='variable_warm',gain=str(gain))
    if warm(Q(4))<=FLOOR:
        return None
    todo=[(start,Q(4),0)]
    accepted=[]
    minimum=None
    md=None
    while todo:
        ka,kb,depth=todo.pop()
        value=warm(ka)
        method='warm_energy'
        deriv=None
        if value<=FLOOR:
            try:
                # All q dependence of the cold expression is monotone,
                # proved with the exact derivative on this whole q slab.
                deriv=cold_formula(a,b,l,r,Q0,Q1,ka,kb,True)
                if deriv.lo>0:
                    bound=cold_formula(a,b,l,r,Q0,Q0,ka,kb)
                    cv=Q(bound.lo,COLD.SCALE)+recovery
                    if cv>value:
                        value=cv
                        method='joint_cold_recovery'
            except (AssertionError,ZeroDivisionError):
                pass
        if value>FLOOR:
            value=floor24(value)
            if value<=FLOOR:
                return None
            accepted.append((ka,kb,value,method,depth))
            minimum=value if minimum is None else min(minimum,value)
            if method=='joint_cold_recovery':
                dl=Q(deriv.lo,COLD.SCALE)
                md=dl if md is None else min(md,dl)
        elif depth<11:
            m=(ka+kb)/2
            todo.extend([(m,kb,depth+1),(ka,m,depth+1)])
        else:
            return None
    accepted.sort()
    end=start
    for ka,kb,value,method,depth in accepted:
        assert ka==end and value>FLOOR
        end=kb
    assert end==4
    minimum=min(minimum,floor24(warm(Q(4))))
    return minimum,dict(method='joint_energy',gain=str(gain),energy_cells=len(accepted),
                        max_energy_depth=max(t[4] for t in accepted),
                        cold_energy_cells=sum(t[3]=='joint_cold_recovery' for t in accepted),
                        q_derivative_lower=str(md),
                        energy_partition_sha256=hashlib.sha256(repr(accepted).encode()).hexdigest())


def tile_cover(a,b,cold,raw):
    todo=[(l,r,0) for l,r in zip(V_CUTS,V_CUTS[1:])]
    todo.sort(key=lambda x:-abs((x[0]+x[1])/2-Q(179,200)))
    accepted=[]
    tested=0
    while todo:
        l,r,depth=todo.pop()
        tested+=1
        sec=sector(a,b,l,r)
        if sec:
            name,value=sec
            details=dict(method=name)
        elif raw>FLOOR:
            value,details=raw,dict(method='tilted_dual')
        else:
            correction,recovery=entropy_warm_lower(a,b,l,r)
            gain=joint_warm_gain(a,b,l,r)
            result=energy_cover(a,b,l,r,cold,correction,recovery,gain)
            value,details=(Q(-1),{}) if result is None else result
        value=floor24(value)
        if value>FLOOR:
            accepted.append((l,r,value,depth,details))
        elif depth<11:
            mid=(l+r)/2
            todo.extend([(mid,r,depth+1),(l,mid,depth+1)])
        else:
            return None,tested
    accepted.sort()
    end=Q(0)
    for l,r,_,_,_ in accepted:
        assert l==end
        end=r
    assert end==1
    assert sum(r-l for l,r,_,_,_ in accepted)==1
    return accepted,tested


def full_cover():
    roots=list(zip(S_CUTS,S_CUTS[1:]))
    stack=[(a,b,0) for a,b in reversed(roots)]
    endpoint=Q(0)
    tested=leaves=vtested=maxsd=maxvd=failed=0
    counts={};areas={};minima={};gain_range=[]
    energy_cells=cold_energy_cells=max_energy_depth=0
    mind=None
    minimum=None
    digest=hashlib.sha256()
    while stack:
        a,b,depth=stack.pop()
        tested+=1
        assert tested<=12000, 'bounded s-cell budget exhausted'
        cold,derivative=cold_cell(a,b)
        raw=cold+dual_correction_lower(a)
        cover=None
        if raw>FLOOR or (a>0 and b-a<=S_WIDTH):
            cover,nt=tile_cover(a,b,cold,raw)
            vtested+=nt
            assert vtested<=250000, 'bounded v-cell budget exhausted'
            failed+=cover is None
        if cover is None:
            assert depth<26,('uncovered s strip',str(a),str(b))
            mid=(a+b)/2
            stack.extend([(mid,b,depth+1),(a,mid,depth+1)])
            continue
        assert a==endpoint
        endpoint=b
        leaves+=1
        maxsd=max(maxsd,depth)
        for l,r,value,vd,detail in cover:
            method=detail['method']
            counts[method]=counts.get(method,0)+1
            areas[method]=areas.get(method,Q(0))+(b-a)*(r-l)
            if method not in minima or value<minima[method][0]:
                minima[method]=(value,[str(x) for x in (a,b,l,r)])
            maxvd=max(maxvd,vd)
            if minimum is None or value<minimum[0]:
                minimum=(value,[str(x) for x in (a,b,l,r)],detail)
            if 'gain' in detail:
                gain_range.append(Q(detail['gain']))
            if method=='joint_energy':
                energy_cells+=detail['energy_cells']
                cold_energy_cells+=detail['cold_energy_cells']
                max_energy_depth=max(max_energy_depth,detail['max_energy_depth'])
                if detail['q_derivative_lower']!='None':
                    dl=Q(detail['q_derivative_lower'])
                    mind=dl if mind is None else min(mind,dl)
            digest.update(json.dumps([*[str(x) for x in (a,b,l,r,value)],detail],sort_keys=True).encode()+b'\n')
        if ARGS.progress and leaves%100==0:
            print('accepted s',leaves,'endpoint',str(endpoint),'v tiles',sum(counts.values()),file=sys.stderr,flush=True)
    assert endpoint==SC
    assert tested==2*leaves-len(roots)
    assert sum(areas.values(),Q(0))==SC
    assert areas['cold_original_1']==Q(1,50000)
    assert areas['cold_original_2']==Q(1,62500)
    assert areas.get('cold_extra_B',Q(0))==0
    value,cell,detail=minimum
    assert value>FLOOR>TARGET
    return dict(status='PASS',closed_q_interval=[str(Q0),str(Q1)],
                accepted_s_cells=leaves,tested_s_cells=tested,
                accepted_v_tiles=sum(counts.values()),tested_v_tiles=vtested,
                discarded_partial_v_covers=failed,
                max_s_depth=maxsd,max_v_depth=maxvd,
                accepted_tiles_by_method=counts,
                exact_sv_area_by_method={k:str(v) for k,v in areas.items()},
                exact_total_sv_area=str(SC),exact_total_sqv_volume=str(SC*(Q1-Q0)),
                minimum_lower_exact=str(value),minimum_s_v_cell=cell,minimum_detail=detail,
                minimum_by_method={k:dict(lower_exact=str(v[0]),s_v_cell=v[1]) for k,v in minima.items()},
                gain_range=[str(min(gain_range)),str(max(gain_range))],
                energy_cells=energy_cells,cold_energy_cells=cold_energy_cells,
                max_energy_depth=max_energy_depth,minimum_cold_q_derivative_exact=str(mind),
                partition_sha256=digest.hexdigest())


SOURCE_AUDIT = {'versioned_read_checks': [{'repository': '/Users/macstudio/omega/trureturing-source-theories', 'pin': 'a8c53038192a22997cc00fc18f41615553358ccb', 'path': 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md', 'bytes': 304582, 'sha256': '63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6', 'working_file_equal_to_pin': True}, {'repository': '/Users/macstudio/omega/trureturing-source-theories', 'pin': 'a8c53038192a22997cc00fc18f41615553358ccb', 'path': 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md', 'bytes': 196420, 'sha256': '8aedff959bbee8831d5d6244d22fcca65750cbd3b90408926965524f8081e6f5', 'working_file_equal_to_pin': True}, {'repository': '/Users/macstudio/omega/trureturing-source-theories', 'pin': 'a8c53038192a22997cc00fc18f41615553358ccb', 'path': 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION.md', 'bytes': 216616, 'sha256': '452aa57493332fc16156d0a9977de0062a650798f1605b1f26a633f414db998d', 'working_file_equal_to_pin': True}], 'inherited_source_read_audit': {'versioned_read_checks': [{'repository': '/Users/macstudio/omega/trureturing-source-theories', 'pin': '6c765e0b69787d4144d0c37b71a4c2d802f8f917', 'path': 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md', 'bytes': 304582, 'sha256': '63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6', 'working_file_equal_to_pin': True}, {'repository': '/Users/macstudio/omega/trureturing-source-theories', 'pin': '6c765e0b69787d4144d0c37b71a4c2d802f8f917', 'path': 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md', 'bytes': 196420, 'sha256': '8aedff959bbee8831d5d6244d22fcca65750cbd3b90408926965524f8081e6f5', 'working_file_equal_to_pin': True}], 'predecessor_artifacts': {'../next-wu-explicit-cold-warm-deficit-20261204/proof.txt': 'a72a7b448fbb98f1561790345a467e2ba3e9573279014604266cbf11c3a2d341', '../next-wu-explicit-cold-warm-deficit-20261204/replay.py': 'c3a577dd35fb5b4d825036b86a927ca5761cd7af284fb38c8bc32aad9600322e', '../next-wu-explicit-cold-warm-deficit-20261204/receipt.json': 'd8381d931e4784328e83b31800fab71881c7ceac7298d48a66d08bba3f5f32db'}, 'inherited_source_read_audit': {'versioned_read_checks': [{'repository': '/Users/macstudio/omega/trureturing-source-theories', 'pin': '48ffab4addfefa3f160ee6b6b9448a857b72efcd', 'path': 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md', 'bytes': 304582, 'sha256': '63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6', 'working_file_equal_to_pin': True}, {'repository': '/Users/macstudio/omega/trureturing-source-theories', 'pin': '48ffab4addfefa3f160ee6b6b9448a857b72efcd', 'path': 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md', 'bytes': 130406, 'sha256': 'cecc4f68ee933eca57a6402a8b881800ca19395c278f99fe287170beb05beccb', 'working_file_equal_to_pin': True}, {'repository': '/Users/macstudio/omega/trureturing', 'pin': '215ec50cd34bbfafe3a88b03651ff473afb5e2ad', 'path': 'D5/S3/Quantum/Semigroups/TwistedTwoModeOUComparison.lean', 'bytes': 6232, 'sha256': 'c4666606e3304a2a1009214ef36ee7ae5efddeae417b92a5e75f954ab7a9422b', 'working_file_equal_to_pin': True}], 'artifact_sha256': {'../next-wu-cold-warm-lower-fibers-20261204/proof.txt': '64bff000199398577ba05d0c587b367fd2f6f673417923d100e5a365502de12f', '../next-wu-cold-warm-lower-fibers-20261204/replay.py': '7c0302f7993127fdbbbc1a40b480a71516bc52129fef705a3ee145a900499e9c', '../next-wu-cold-warm-lower-fibers-20261204/receipt.json': '569e0571ab83de2d5fdf6e4a442993b340cc953ce3e0841e00e00ad66a7b6da4', '../next-wu-cold-warm-combined-fibers-20261204/proof.txt': '6ae7d67f2dbf4526df6824e8683c5bd467af4f82dc01a0ba9cbfa9c42f5ce9d8', '../next-wu-cold-warm-combined-fibers-20261204/replay.py': '36acc97ce4b86c97627f23894b96411e5ff7720d8f87da5c8c8c72a57bf44356', '../next-wu-cold-warm-combined-fibers-20261204/receipt.json': '2c685c19c6823771d91375069711b923d9bddeb44e1f917267802d5156aade93', '../next-wu-conditional-power-ancilla-obstruction-20261203/audit/wu-v1-Arakiv2_copy.tex': 'c7b5362c6e6fa7ade9cb1364acbfca9a14ddcb8e0eaddafbe18c77647406d80c'}, 'paper': {'author': 'Jinsong Wu', 'title': 'Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups', 'version': 'arXiv:2610.33686v1', 'url': 'https://arxiv.org/html/2610.33686v1#S3.E54', 'checked_tex_labels': ['qubit:entropy', 'qubit:energy', 'qubit:main-theorem', 'spin:relations', 'spin:state', 'spin:Sblocks', 'spin:factor', 'con:hyper', 'same:spin-lsi', 'same:alpha'], 'scope': 'Cubic exponent s=3, cap beta=12 log 2, two CAR signs -1, root odds 2 and 16; not the deformation q in the paper title. The finite signed-spin LSI is a sufficient condition for Conjecture 3.14, not the full conjecture.'}}}}


ADDITIONAL_UNCHANGED_AST_SHA256 = {'variable_warm_gain': '22a964a96013dd5eb707a25cb322982a3ed78904fab191dd5b4a99ed05cb620e', 'cap_derivative': '9f5357c2e322587d64ebd6f6e202e00c1786ecd620d98b9818c4b634233698fe', 'entropy_warm_lower': 'f5a71d4841312484e776a103eb28205f02f930d06ca44b02c478818bbb6a78da', 'energy_cover': '6b11e6821e5d9b638d346c77748e64f4fbf9c57b59338dfd8fdec92292e3d557', 'predecessor_cold_formula': '346057467c59b6f3119e4bf1ecfc485a9ce377473131c2ab65431962ad47eab6'}

def provenance_audit():
    import ast
    def digest(node):
        return hashlib.sha256(ast.dump(node,include_attributes=False).encode()).hexdigest()
    own=ast.parse(Path(__file__).read_text())
    actual={node.name:digest(node) for node in own.body
            if isinstance(node,ast.FunctionDef) and node.name in INHERITED_FUNCTION_AST_SHA256}
    assert actual==INHERITED_FUNCTION_AST_SHA256 and len(actual)==14
    assert digest(ast.parse(COLD_SOURCE))==COLD_PREFIX_AST_SHA256
    extra={node.name:digest(node) for node in own.body
        if isinstance(node,ast.FunctionDef) and node.name in ADDITIONAL_UNCHANGED_AST_SHA256}
    assert extra==ADDITIONAL_UNCHANGED_AST_SHA256
    return dict(status='PASS',unchanged_inherited_functions=actual,
                verbatim_cold_prefix_ast_sha256=COLD_PREFIX_AST_SHA256,additional_unchanged_functions=extra)


def analytic_audit():
    # The original entropy-dual hypotheses, unchanged from the predecessor.
    assert CEXP.numerator**765*2**3976>CEXP.denominator**765
    assert 2*THETA/Q(255,1456)==Q(3976,765)
    assert 4095-12*Q(255,1456)/GAMMA==272-LAMBDA
    assert 0<CEXP*TILT<1 and TILT>1
    assert CEXP*TILT+(1-CEXP*TILT)*SC<Q(1,16)
    assert L2>Q(1,2) and FLOOR>TARGET
    assert Q0<Q1<=Q(629,10000)
    def mul(a,b):
        z=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                z[i+j]+=x*y
        return z
    def diff(a):
        return [i*a[i] for i in range(1,len(a))]
    p=mul([1,-2,1],[1,4,1])
    den=[1,1,1]
    lhs=mul(diff(p),den)
    rhs=mul(p,diff(den))
    assert [x-2*y for x,y in zip(lhs,rhs)]==[0,-18,0,18,0,0]
    # This identity proves f'(z)=2z(z-1)(z+1)/(z^2+z+1)^3.
    box=[Q(7,5000),Q(3,2000),Q(22,25),Q(47,50)]
    box_gain=variable_warm_gain(*box)
    assert box_gain==Q(15463,500000)>Q(3,100)
    s,v,q=Q(143,100000),Q(91,100),Q(657,10000)
    oldlo,oldhi=warm_point_enclosures(s,v,q)
    coldold=COLD.cell_bounds(s,s,v,v,q,q,Q(2),Q(17,8))[1]
    gain=variable_warm_gain(s,s,v,v)
    assert gain==Q(36651,1000000)
    newlo,newhi=oldlo+THETA*gain*s*(1-s)*v,oldhi+THETA*gain*s*(1-s)*v
    assert oldhi<-Q(3,10_000_000) and coldold.hi<0
    assert newlo>Q(1,50000)
    return dict(status='PASS',directed_spectral_gap_derivative_identity='PASS',
                entropy_dual_hypotheses='PASS',
                uniform_warm_gain=dict(s=[str(x) for x in box[:2]],v=[str(x) for x in box[2:]],
                    exact_gain=str(box_gain),simple_proved_energy_coefficient='203/100',
                    all_warm_energies=True),
                same_point_improvement=dict(q=str(q),s=str(s),v=str(v),
                    old_warm_enclosure=[str(floor24(oldlo)),str(ceil24(oldhi))],
                    old_16_bin_cold_floor_enclosure=coldold.show(),
                    new_gain=str(gain),
                    new_warm_enclosure=[str(floor24(newlo)),str(ceil24(newhi))],
                    new_strict_floor='1/50000',
                    interpretation='sufficient estimates at the same coordinates, not physical attainment or a negative state'))



def direct_recovery_interval(s,v):
    """Two-sided enclosure of the unchanged complete recovery maximum.

    Used only for the uniform analytic improvement witness, interior to
    the probability domain. The full cover retains the inherited tile
    lower bounds, which also handle all its boundary cases.
    """
    p0,r0=1-(1-s)*v,1-(1-s)*v*(2-v)
    p1,r1=s*v,s*v*(2-v)
    def H(p,r):
        return (p.sqrt()-r.sqrt())**2+((1-p).sqrt()-(1-r).sqrt())**2
    def KL(p,r):
        return p*(p/r).log()+(1-p)*((1-p)/(1-r)).log()
    old=s*(1-s)*v**2*(1-v)**2
    hel=s*H(p0,r0)+(1-s)*H(p1,r1)
    kl=s*KL(p0,r0)+(1-s)*KL(p1,r1)
    return I(max(old.lo,hel.lo,kl.lo),max(old.hi,hel.hi,kl.hi),raw=True)


def coupling_audit():
    Q0,Q1=Q(629,10000),Q(643,10000)
    sa,sb,vl,vr=Q(14999,10**7),Q(15001,10**7),Q(8999,10**4),Q(9001,10**4)
    ka,kb=Q(51,25),Q(41,20)
    s,v=I(sa,sb),I(vl,vr)
    u=s*(1-s)*v
    recovery=COLD.ALPHA*direct_recovery_interval(s,v)
    old=predecessor_cold_formula(sa,sb,vl,vr,Q0,Q0,ka,kb)+recovery
    new=cold_formula(sa,sb,vl,vr,Q0,Q0,ka,kb)+recovery
    residual,tmin,trace=coupled_thermal_residual(s,v,kb)
    residual_ratio=residual/u
    derivative=cold_formula(sa,sb,vl,vr,Q0,Q1,ka,kb,True)
    assert Q(old.hi,COLD.SCALE)<-Q(1,100000)
    assert Q(new.lo,COLD.SCALE)>Q(3,5000)
    assert Q(residual_ratio.hi,COLD.SCALE)<Q(51,1000)
    assert Q(derivative.lo,COLD.SCALE)>Q(1,80)
    # The witness is separated from boundary/domain ambiguity on its
    # entire closed rectangle, not merely evaluated at a midpoint.
    assert sa<sb and vl<vr and ka<kb and Q0<Q1
    return dict(status='PASS',finite_residual_updates=3,
        projection_identity='p=||A_perp||^2+||F||^2+2u-2|Tr(LC)|^2',
        trace_identity='t Tr(LC)=-Tr((A+F)C)',
        witness=dict(s=[str(sa),str(sb)],v=[str(vl),str(vr)],
            q=str(Q0),energy_ratio=[str(ka),str(kb)],
            old_joint_enclosure=old.show(),new_joint_enclosure=new.show(),
            identical_complete_recovery_enclosure=recovery.show(),
            refined_residual_ratio_enclosure=residual_ratio.show(),
            refined_cold_q_derivative_enclosure=derivative.show(),
            old_upper_less_than='-1/100000',new_lower_greater_than='3/5000',
            residual_ratio_upper_less_than='51/1000',
            q_derivative_lower_greater_than='1/80',
            interpretation='uniform sufficient bin-floor comparisons; no physical attainment or negative state asserted'),
        residual_usage='only cold beta,tau,d; positive theta*ka*u remains total energy',
        variable_warm_gain='unchanged predecessor',recovery='unchanged max of old,Hellinger,KL')


ANTECEDENT_ARTIFACT_AUDIT = {'directory': '/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/next-wu-full-slab-below-629-20261204', 'proof.txt': '07d804e2f6c75e189e4f479d406e0917b6638ebfd82960854c446cc19fc80261', 'replay.py': 'e7a2f43e4db2174578aaaf00f9e4577a330d1e45bee910fb6cce3e7bc83f2685', 'receipt.json': '71081b9e83ddb8c5349e4b25ebe1decab264694045e4b71dbb5e7518f10daf3f', 'independent/audit.txt': '316c7416c624ad95363ab6aecfb71ce902a458ca163f84a641cee12fd4082472', 'independent/replay-receipt.json': 'fad7ffb623edee8e945e630840e1d870a154c7b5305d83595493e8a2fc84dc4a', 'actual_pre_run_hash_checks': 'PASS', 'fresh_inherited_replay': 'inherited-replay.json', 'fresh_replay_nonobservational_fields_equal': True, 'scope': 'immediate antecedent audited PASS as recorded in theory Section 71.9; no independent audit claimed for current extension'}


def relative_gain_expression(s,v,cap,kind):
    """Two-sided interval for the explicit scalar sufficient gain function.

    Used for a uniform witness only. The cover uses certified rounded
    constant gains and independently checked whole-tile domains.
    """
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    if kind=='original':
        w=I(cap)*u
        t=(1-s-u-w).sqrt()
        delta=eta.sqrt()+w.sqrt()+1-t
    else:
        w,t,delta=coupled_thermal_residual(s,v,cap)
    beta=t/3-w.sqrt()
    assert beta.lo>eta.sqrt().hi
    eps=(u.sqrt()/(beta-eta.sqrt())).cap(s.sqrt()/beta)
    assert 2*eps.hi<COLD.SCALE
    offsq=9-18*delta**2
    assert offsq.lo>0
    off=offsq.sqrt()-2*eps*I(Q(9,2)*cap).sqrt()
    if kind=='orthogonal':
        orth=(1-4*eps**2).sqrt()*offsq.sqrt()-2*eps*((8*eta+9*w)/u).sqrt()
        off=I(max(off.lo,orth.lo),max(off.hi,orth.hi),raw=True)
    assert off.lo>0
    z=I(2).sqrt()*(eta.sqrt()/beta).cbrt()
    assert z.hi<COLD.SCALE
    f=(1-z)**2*(1+4*z+z**2)/(9*(1+z+z**2)**2)
    return (f*off**2/4).cap(cap-2)


def new_gain_audit():
    sa,sb=Q(14999,10**7),Q(15001,10**7)
    va,vb=Q(8999,10**4),Q(9001,10**4)
    s,v=I(sa,sb),I(va,vb)
    cap=Q(21,10)
    old=relative_gain_expression(s,v,cap,'original')
    residual=relative_gain_expression(s,v,cap,'residual')
    orth=relative_gain_expression(s,v,cap,'orthogonal')
    assert Q(old.hi,COLD.SCALE)<Q(17,500)
    assert Q(residual.lo,COLD.SCALE)>Q(21,500)
    assert Q(orth.lo,COLD.SCALE)>Q(11,200)
    assert Q(orth.lo-old.hi,COLD.SCALE)>Q(21,1000)
    gain,records=residual_warm_gain(sa,sb,va,vb,details=True)
    assert gain>Q(11,200)
    return dict(status='PASS',s=[str(sa),str(sb)],v=[str(va),str(vb)],
        comparison_cap=str(cap),original_gain_expression=old.show(),
        residual_gain_expression=residual.show(),orthogonal_gain_expression=orth.show(),
        original_gain_upper_less_than='17/500',residual_gain_lower_greater_than='21/500',
        orthogonal_gain_lower_greater_than='11/200',
        orthogonal_minus_original_lower_greater_than='21/1000',
        rounded_all_energy_gain=str(gain),proved_simple_energy_floor='E >= (411/200) u',
        finite_cap_records=records,
        new_inequality='||Off_P D|| >= sqrt(1-4 eps^2)||Off_Q D|| - 2 eps||Diag_Q D||',
        diagonal_residual_bound='||Diag_Q D_w||^2 <= 8 eta + 9 w3',
        interpretation='uniform sufficient gain expressions; no state attainability or negative physical state asserted')


def main():
    resource.setrlimit(resource.RLIMIT_CPU,(360,360))
    started=time.monotonic()
    provenance=provenance_audit()
    analytic=analytic_audit()
    audit=algebra_audit()
    audit['used_energy_gain_coefficient']='maximum of inherited and new residual/orthogonal-crossing certified gains'
    coupling=coupling_audit()
    new_gain=new_gain_audit()
    result=full_cover()
    large_e=THETA/3-AU*SC*(1+logs(1/SC)[1])
    large_s=GAMMA*Q(256,1000)
    assert min(large_e,large_s)>FLOOR
    result.update(strict_full_fiber_margin=str(TARGET),
                  verification='analytic physical signed proof plus exact rational interval replay; no Lean or official acceptance claim',
                  root_odds=[2,16],physical_jumps=['|0><1| tensor I','diag(1,-1) tensor |0><1|'],
                  scope='all complex trace-one PSD two-mode densities; all warm occupations and energies, joint multiplicities, phases and ranks 1-4',
                  predecessor_closed_q_interval=['3/50','271/4000'],
                  predecessor_strict_margin=str(TARGET),
                  combined_closed_q_interval=[str(Q0),'271/4000'],
                  lower_endpoint_extension=str(Q(3,50)-Q0),
                  provenance_audit=provenance,source_read_audit=SOURCE_AUDIT,
                  inherited_all_energy_sectors=[dict(name=n,s=[str(a),str(b)],v=[str(l),str(r)],q=[str(ql),str(qr)],strict_margin=str(m)) for n,a,b,l,r,ql,qr,m in SECTORS if ql<=Q0<=Q1<=qr],
                  inherited_sector_certificates_newly_replayed=False,
                  excluded_sector='cold_extra_B: q>=8/125 does not contain the new whole q slab',
                  inherited_variable_gain_audit=analytic,inherited_residual_coupling_audit=coupling,
                  inherited_relative_gain_audit=new_gain,antecedent_artifact_audit=ANTECEDENT_ARTIFACT_AUDIT,
                  new_gain_caps=['41/20','21/10','11/5'],
                  computational_budget=dict(cpu_seconds_hard_limit=360,max_tested_s_cells=12000,max_tested_v_tiles=250000,
                    max_s_depth=26,max_v_depth=11,max_energy_depth=11),
                  all_tile_floors_exceed=str(FLOOR),
                  large_energy_lower_exact=str(large_e),
                  inherited_large_s_lower_exact=str(large_s),
                  literal_CAR_audit=audit,
                  elapsed_seconds_display_only=time.monotonic()-started,
                  python_version=sys.version.split()[0],
                  maximum_resident_set_size_platform_units=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                  resource_platform=sys.platform,
                  arithmetic='integer and rational outward intervals, roots and logarithm series; no floating mathematical decisions',
                  implementation='standalone standard library; one process; bounded caches; reads only itself; no network, subprocesses or file writes',
                  replay_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
```

### 72.9. Complete original full-slab receipt

`receipt.json`: 23,157 bytes; SHA-256 `7377cf83e0803ca7fe4e95baa2b8880558b687c70a72ba323386037188334bd9`.

```json
{
  "status": "PASS",
  "closed_q_interval": [
    "29/500",
    "3/50"
  ],
  "accepted_s_cells": 2382,
  "tested_s_cells": 4757,
  "accepted_v_tiles": 33018,
  "tested_v_tiles": 44598,
  "discarded_partial_v_covers": 0,
  "max_s_depth": 14,
  "max_v_depth": 6,
  "accepted_tiles_by_method": {
    "tilted_dual": 468,
    "variable_warm": 12888,
    "joint_energy": 17742,
    "cold_original_1": 1024,
    "cold_original_2": 896
  },
  "exact_sv_area_by_method": {
    "tilted_dual": "1059/51200",
    "variable_warm": "595131/327680000",
    "joint_energy": "3802813/8192000000",
    "cold_original_1": "1/50000",
    "cold_original_2": "1/62500"
  },
  "exact_total_sv_area": "23/1000",
  "exact_total_sqv_volume": "23/500000",
  "minimum_lower_exact": "27637305910945091/250000000000000000000000",
  "minimum_s_v_cell": [
    "3309/2560000",
    "207/160000",
    "3/4",
    "4/5"
  ],
  "minimum_detail": {
    "method": "joint_energy",
    "gain": "47299/1000000",
    "energy_cells": 12,
    "max_energy_depth": 7,
    "cold_energy_cells": 8,
    "q_derivative_lower": "5342218483242670194441/500000000000000000000000",
    "energy_partition_sha256": "7231b356a5eccda7224d46a9b26c19a3a03d7b886642dbd5c874e81eec7bd1a0"
  },
  "minimum_by_method": {
    "tilted_dual": {
      "lower_exact": "252312957310966557/1000000000000000000000000",
      "s_v_cell": [
        "1381/512000",
        "44213/16384000",
        "0",
        "4/5"
      ]
    },
    "variable_warm": {
      "lower_exact": "124801714888914207/1000000000000000000000000",
      "s_v_cell": [
        "2047/1280000",
        "1/625",
        "59/80",
        "3/4"
      ]
    },
    "joint_energy": {
      "lower_exact": "27637305910945091/250000000000000000000000",
      "s_v_cell": [
        "3309/2560000",
        "207/160000",
        "3/4",
        "4/5"
      ]
    },
    "cold_original_1": {
      "lower_exact": "1/50000",
      "s_v_cell": [
        "1/1250",
        "41/51200",
        "19/20",
        "49/50"
      ]
    },
    "cold_original_2": {
      "lower_exact": "1/100000",
      "s_v_cell": [
        "3/2500",
        "123/102400",
        "49/50",
        "1"
      ]
    }
  },
  "gain_range": [
    "0",
    "131939/1000000"
  ],
  "energy_cells": 54982,
  "cold_energy_cells": 25209,
  "max_energy_depth": 11,
  "minimum_cold_q_derivative_exact": "3975077121519907381853/1000000000000000000000000",
  "partition_sha256": "36ea991c893a51c313f68563f3e46d34d0be609e1c46b599c719fd1909762931",
  "strict_full_fiber_margin": "1/10000000",
  "verification": "analytic physical signed proof plus exact rational interval replay; no Lean or official acceptance claim",
  "root_odds": [
    2,
    16
  ],
  "physical_jumps": [
    "|0><1| tensor I",
    "diag(1,-1) tensor |0><1|"
  ],
  "scope": "all complex trace-one PSD two-mode densities; all warm occupations and energies, joint multiplicities, phases and ranks 1-4",
  "predecessor_closed_q_interval": [
    "3/50",
    "271/4000"
  ],
  "predecessor_strict_margin": "1/10000000",
  "combined_closed_q_interval": [
    "29/500",
    "271/4000"
  ],
  "lower_endpoint_extension": "1/500",
  "provenance_audit": {
    "status": "PASS",
    "unchanged_inherited_functions": {
      "sqrt_up": "ad37d5e3a10a30bd97416a19de43b42a66e89b77e9feb0bea52c01ef9f1cdc5d",
      "hellinger_tile": "211f04efb0ff21382cd2938df4ce330b660f0ad8cf23539e08a08bae94334313",
      "log_series": "4476bbda94c1703000c4497ee8a77ddb773a28ef4e2a30f1b6c807b58a3dc959",
      "logs": "4d789439896522f0fd56059151ff958960e980bdc14878003ce544b7b2afdb96",
      "cube_up": "9435db487e09005677ce263ee74abb5c667c1ea94b2183bd5a0cc9d045f51682",
      "entropy_lower": "aac1fc3b615ebe204210a0515fb3d0cfa4620d99788c8d35b800292f372a48d2",
      "entropy_upper": "ebf89f91e87dd0e9401b45ab445c3671284824db98ff0448f8b834158a29dd04",
      "alpha_lower_times": "3b3ae2cfd02f1c09a6a5e7e709a1f123e41bdd6f5da3e6991ef89dd41b0564b4",
      "alpha_upper_times": "e86b03dc94b40c9bcc2ffe18eccf9bd10e65db9fa814dbc62ab36bf5525f54ab",
      "cold_cell": "94185a4173b14e8da501abb263032442db80303bdfa2901186e09e98ebd3b148",
      "dual_correction_lower": "69846d631169ae972cfefa0d57f4bbe114d781d80302f45d5e8d24d7482426ec",
      "kl_tile": "f5980c65109415c6f04ab3009cd8815c6379cd0c613132c7652571aca54ea996",
      "recovery_correction_lower": "634c3f5774bd5abff65b89b453c74f176ecfe065a82ed4c1b02468e8dd2aa3e4",
      "algebra_audit": "9689129a46378f9112c304cc1e866d5eb44841f18556b60bdce780258a47dd52"
    },
    "verbatim_cold_prefix_ast_sha256": "20ca9c3beb3322c15e5c169c418e28f1a45359c4e4cc009472869f172750de2d",
    "additional_unchanged_functions": {
      "variable_warm_gain": "22a964a96013dd5eb707a25cb322982a3ed78904fab191dd5b4a99ed05cb620e",
      "cap_derivative": "9f5357c2e322587d64ebd6f6e202e00c1786ecd620d98b9818c4b634233698fe",
      "predecessor_cold_formula": "346057467c59b6f3119e4bf1ecfc485a9ce377473131c2ab65431962ad47eab6",
      "entropy_warm_lower": "f5a71d4841312484e776a103eb28205f02f930d06ca44b02c478818bbb6a78da",
      "energy_cover": "6b11e6821e5d9b638d346c77748e64f4fbf9c57b59338dfd8fdec92292e3d557"
    }
  },
  "source_read_audit": {
    "versioned_read_checks": [
      {
        "repository": "/Users/macstudio/omega/trureturing-source-theories",
        "pin": "a8c53038192a22997cc00fc18f41615553358ccb",
        "path": "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md",
        "bytes": 304582,
        "sha256": "63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6",
        "working_file_equal_to_pin": true
      },
      {
        "repository": "/Users/macstudio/omega/trureturing-source-theories",
        "pin": "a8c53038192a22997cc00fc18f41615553358ccb",
        "path": "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md",
        "bytes": 196420,
        "sha256": "8aedff959bbee8831d5d6244d22fcca65750cbd3b90408926965524f8081e6f5",
        "working_file_equal_to_pin": true
      },
      {
        "repository": "/Users/macstudio/omega/trureturing-source-theories",
        "pin": "a8c53038192a22997cc00fc18f41615553358ccb",
        "path": "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION.md",
        "bytes": 216616,
        "sha256": "452aa57493332fc16156d0a9977de0062a650798f1605b1f26a633f414db998d",
        "working_file_equal_to_pin": true
      }
    ],
    "inherited_source_read_audit": {
      "versioned_read_checks": [
        {
          "repository": "/Users/macstudio/omega/trureturing-source-theories",
          "pin": "6c765e0b69787d4144d0c37b71a4c2d802f8f917",
          "path": "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md",
          "bytes": 304582,
          "sha256": "63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6",
          "working_file_equal_to_pin": true
        },
        {
          "repository": "/Users/macstudio/omega/trureturing-source-theories",
          "pin": "6c765e0b69787d4144d0c37b71a4c2d802f8f917",
          "path": "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md",
          "bytes": 196420,
          "sha256": "8aedff959bbee8831d5d6244d22fcca65750cbd3b90408926965524f8081e6f5",
          "working_file_equal_to_pin": true
        }
      ],
      "predecessor_artifacts": {
        "../next-wu-explicit-cold-warm-deficit-20261204/proof.txt": "a72a7b448fbb98f1561790345a467e2ba3e9573279014604266cbf11c3a2d341",
        "../next-wu-explicit-cold-warm-deficit-20261204/replay.py": "c3a577dd35fb5b4d825036b86a927ca5761cd7af284fb38c8bc32aad9600322e",
        "../next-wu-explicit-cold-warm-deficit-20261204/receipt.json": "d8381d931e4784328e83b31800fab71881c7ceac7298d48a66d08bba3f5f32db"
      },
      "inherited_source_read_audit": {
        "versioned_read_checks": [
          {
            "repository": "/Users/macstudio/omega/trureturing-source-theories",
            "pin": "48ffab4addfefa3f160ee6b6b9448a857b72efcd",
            "path": "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md",
            "bytes": 304582,
            "sha256": "63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6",
            "working_file_equal_to_pin": true
          },
          {
            "repository": "/Users/macstudio/omega/trureturing-source-theories",
            "pin": "48ffab4addfefa3f160ee6b6b9448a857b72efcd",
            "path": "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md",
            "bytes": 130406,
            "sha256": "cecc4f68ee933eca57a6402a8b881800ca19395c278f99fe287170beb05beccb",
            "working_file_equal_to_pin": true
          },
          {
            "repository": "/Users/macstudio/omega/trureturing",
            "pin": "215ec50cd34bbfafe3a88b03651ff473afb5e2ad",
            "path": "D5/S3/Quantum/Semigroups/TwistedTwoModeOUComparison.lean",
            "bytes": 6232,
            "sha256": "c4666606e3304a2a1009214ef36ee7ae5efddeae417b92a5e75f954ab7a9422b",
            "working_file_equal_to_pin": true
          }
        ],
        "artifact_sha256": {
          "../next-wu-cold-warm-lower-fibers-20261204/proof.txt": "64bff000199398577ba05d0c587b367fd2f6f673417923d100e5a365502de12f",
          "../next-wu-cold-warm-lower-fibers-20261204/replay.py": "7c0302f7993127fdbbbc1a40b480a71516bc52129fef705a3ee145a900499e9c",
          "../next-wu-cold-warm-lower-fibers-20261204/receipt.json": "569e0571ab83de2d5fdf6e4a442993b340cc953ce3e0841e00e00ad66a7b6da4",
          "../next-wu-cold-warm-combined-fibers-20261204/proof.txt": "6ae7d67f2dbf4526df6824e8683c5bd467af4f82dc01a0ba9cbfa9c42f5ce9d8",
          "../next-wu-cold-warm-combined-fibers-20261204/replay.py": "36acc97ce4b86c97627f23894b96411e5ff7720d8f87da5c8c8c72a57bf44356",
          "../next-wu-cold-warm-combined-fibers-20261204/receipt.json": "2c685c19c6823771d91375069711b923d9bddeb44e1f917267802d5156aade93",
          "../next-wu-conditional-power-ancilla-obstruction-20261203/audit/wu-v1-Arakiv2_copy.tex": "c7b5362c6e6fa7ade9cb1364acbfca9a14ddcb8e0eaddafbe18c77647406d80c"
        },
        "paper": {
          "author": "Jinsong Wu",
          "title": "Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups",
          "version": "arXiv:2610.33686v1",
          "url": "https://arxiv.org/html/2610.33686v1#S3.E54",
          "checked_tex_labels": [
            "qubit:entropy",
            "qubit:energy",
            "qubit:main-theorem",
            "spin:relations",
            "spin:state",
            "spin:Sblocks",
            "spin:factor",
            "con:hyper",
            "same:spin-lsi",
            "same:alpha"
          ],
          "scope": "Cubic exponent s=3, cap beta=12 log 2, two CAR signs -1, root odds 2 and 16; not the deformation q in the paper title. The finite signed-spin LSI is a sufficient condition for Conjecture 3.14, not the full conjecture."
        }
      }
    }
  },
  "inherited_all_energy_sectors": [
    {
      "name": "cold_original_1",
      "s": [
        "1/1250",
        "3/2500"
      ],
      "v": [
        "19/20",
        "1"
      ],
      "q": [
        "1/25",
        "17/250"
      ],
      "strict_margin": "1/50000"
    },
    {
      "name": "cold_original_2",
      "s": [
        "3/2500",
        "1/500"
      ],
      "v": [
        "49/50",
        "1"
      ],
      "q": [
        "1/25",
        "17/250"
      ],
      "strict_margin": "1/100000"
    }
  ],
  "inherited_sector_certificates_newly_replayed": false,
  "excluded_sector": "cold_extra_B: q>=8/125 does not contain the new whole q slab",
  "inherited_variable_gain_audit": {
    "status": "PASS",
    "directed_spectral_gap_derivative_identity": "PASS",
    "entropy_dual_hypotheses": "PASS",
    "uniform_warm_gain": {
      "s": [
        "7/5000",
        "3/2000"
      ],
      "v": [
        "22/25",
        "47/50"
      ],
      "exact_gain": "15463/500000",
      "simple_proved_energy_coefficient": "203/100",
      "all_warm_energies": true
    },
    "same_point_improvement": {
      "q": "657/10000",
      "s": "143/100000",
      "v": "91/100",
      "old_warm_enclosure": [
        "-170302271022411889/500000000000000000000000",
        "-340604475278751953/1000000000000000000000000"
      ],
      "old_16_bin_cold_floor_enclosure": [
        "-77929415606711911/200000000000000000000000",
        "-389647078033559547/1000000000000000000000000"
      ],
      "new_gain": "36651/1000000",
      "new_warm_enclosure": [
        "10667607411452463111/500000000000000000000000",
        "21335214889670998047/1000000000000000000000000"
      ],
      "new_strict_floor": "1/50000",
      "interpretation": "sufficient estimates at the same coordinates, not physical attainment or a negative state"
    }
  },
  "inherited_residual_coupling_audit": {
    "status": "PASS",
    "finite_residual_updates": 3,
    "projection_identity": "p=||A_perp||^2+||F||^2+2u-2|Tr(LC)|^2",
    "trace_identity": "t Tr(LC)=-Tr((A+F)C)",
    "witness": {
      "s": [
        "14999/10000000",
        "15001/10000000"
      ],
      "v": [
        "8999/10000",
        "9001/10000"
      ],
      "q": "629/10000",
      "energy_ratio": [
        "51/25",
        "41/20"
      ],
      "old_joint_enclosure": [
        "-18522066477783976633/1000000000000000000000000",
        "-12867557232336621027/1000000000000000000000000"
      ],
      "new_joint_enclosure": [
        "606899721489589604817/1000000000000000000000000",
        "612331786142775091531/1000000000000000000000000"
      ],
      "identical_complete_recovery_enclosure": [
        "25783311546471016753/500000000000000000000000",
        "27004790924246810913/500000000000000000000000"
      ],
      "refined_residual_ratio_enclosure": [
        "6354204807240266791693/125000000000000000000000",
        "50871024992296505016503/1000000000000000000000000"
      ],
      "refined_cold_q_derivative_enclosure": [
        "3135332061830651166567/250000000000000000000000",
        "13081178293224741309031/1000000000000000000000000"
      ],
      "old_upper_less_than": "-1/100000",
      "new_lower_greater_than": "3/5000",
      "residual_ratio_upper_less_than": "51/1000",
      "q_derivative_lower_greater_than": "1/80",
      "interpretation": "uniform sufficient bin-floor comparisons; no physical attainment or negative state asserted"
    },
    "residual_usage": "only cold beta,tau,d; positive theta*ka*u remains total energy",
    "variable_warm_gain": "unchanged predecessor",
    "recovery": "unchanged max of old,Hellinger,KL"
  },
  "inherited_relative_gain_audit": {
    "status": "PASS",
    "s": [
      "14999/10000000",
      "15001/10000000"
    ],
    "v": [
      "8999/10000",
      "9001/10000"
    ],
    "comparison_cap": "21/10",
    "original_gain_expression": [
      "33741645666708366627293/1000000000000000000000000",
      "33796852421023306941687/1000000000000000000000000"
    ],
    "residual_gain_expression": [
      "21053781215514991509489/500000000000000000000000",
      "21084243367192582232599/500000000000000000000000"
    ],
    "orthogonal_gain_expression": [
      "13758129824569119043793/250000000000000000000000",
      "2755982625090657473659/50000000000000000000000"
    ],
    "original_gain_upper_less_than": "17/500",
    "residual_gain_lower_greater_than": "21/500",
    "orthogonal_gain_lower_greater_than": "11/200",
    "orthogonal_minus_original_lower_greater_than": "21/1000",
    "rounded_all_energy_gain": "55047/1000000",
    "proved_simple_energy_floor": "E >= (411/200) u",
    "finite_cap_records": [
      {
        "cap": "41/20",
        "gain": "1/20",
        "residual_ratio": [
          "6354204807240266791693/125000000000000000000000",
          "50871024992296505016503/1000000000000000000000000"
        ],
        "trace_ratio": [
          "10316011039782444061201/500000000000000000000000",
          "20646601713196470467883/1000000000000000000000000"
        ],
        "beta": [
          "81141673788079789343673/250000000000000000000000",
          "324568383685274726849353/1000000000000000000000000"
        ],
        "epsilon": [
          "58786385279756722804881/500000000000000000000000",
          "29399802666333951939541/250000000000000000000000"
        ],
        "z": [
          "475323397422083893382889/1000000000000000000000000",
          "475491050920444646829579/1000000000000000000000000"
        ],
        "crossing_norm_lower": [
          "330024071946915474643973/125000000000000000000000",
          "330024071946915474643973/125000000000000000000000"
        ],
        "total_crossing_enclosure": [
          "571090030545975124440623/250000000000000000000000",
          "2284522539836743405212127/1000000000000000000000000"
        ],
        "orthogonal_crossing_enclosure": [
          "330024071946915474643973/125000000000000000000000",
          "2640552207699835936447321/1000000000000000000000000"
        ],
        "gap": [
          "16512074608376729657901/500000000000000000000000",
          "8256037304188364828951/250000000000000000000000"
        ]
      },
      {
        "cap": "21/10",
        "gain": "55047/1000000",
        "residual_ratio": [
          "101119662593514241228259/1000000000000000000000000",
          "101193096308545647310557/1000000000000000000000000"
        ],
        "trace_ratio": [
          "4807065038995169573567/200000000000000000000000",
          "12025249152748577008117/500000000000000000000000"
        ],
        "beta": [
          "160578631569722635847523/500000000000000000000000",
          "64231909271736593749103/200000000000000000000000"
        ],
        "epsilon": [
          "59435251012001262420871/500000000000000000000000",
          "59448762289671223931937/500000000000000000000000"
        ],
        "z": [
          "476999201051797516714133/1000000000000000000000000",
          "47716774893667475957937/100000000000000000000000"
        ],
        "crossing_norm_lower": [
          "1295989116593352156894929/500000000000000000000000",
          "1295989116593352156894929/500000000000000000000000"
        ],
        "total_crossing_enclosure": [
          "1133630985051051876617143/500000000000000000000000",
          "113371514973975493579219/50000000000000000000000"
        ],
        "orthogonal_crossing_enclosure": [
          "1295989116593352156894929/500000000000000000000000",
          "648086808749598596731939/250000000000000000000000"
        ],
        "gap": [
          "3277421710083475899733/100000000000000000000000",
          "8193554275208689749333/250000000000000000000000"
        ]
      },
      {
        "cap": "11/5",
        "gain": "5107/100000",
        "residual_ratio": [
          "100796805280562612832991/500000000000000000000000",
          "201738948924422050666821/1000000000000000000000000"
        ],
        "trace_ratio": [
          "28854490072719024661897/1000000000000000000000000",
          "28870515067659332884729/1000000000000000000000000"
        ],
        "beta": [
          "79080946146155085180563/250000000000000000000000",
          "158163461502050838861493/500000000000000000000000"
        ],
        "epsilon": [
          "120760138909922504896791/1000000000000000000000000",
          "15098503217857537268731/125000000000000000000000"
        ],
        "z": [
          "119854005668656968239439/250000000000000000000000",
          "239792937051481977905577/500000000000000000000000"
        ],
        "crossing_norm_lower": [
          "627593441128582339845347/250000000000000000000000",
          "627593441128582339845347/250000000000000000000000"
        ],
        "total_crossing_enclosure": [
          "447479427239401255129291/200000000000000000000000",
          "89503016055329809601499/40000000000000000000000"
        ],
        "orthogonal_crossing_enclosure": [
          "627593441128582339845347/250000000000000000000000",
          "251076855025421114401277/100000000000000000000000"
        ],
        "gap": [
          "32415665715911650998369/1000000000000000000000000",
          "32415665715911650998371/1000000000000000000000000"
        ]
      }
    ],
    "new_inequality": "||Off_P D|| >= sqrt(1-4 eps^2)||Off_Q D|| - 2 eps||Diag_Q D||",
    "diagonal_residual_bound": "||Diag_Q D_w||^2 <= 8 eta + 9 w3",
    "interpretation": "uniform sufficient gain expressions; no state attainability or negative physical state asserted"
  },
  "antecedent_artifact_audit": {
    "directory": "/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/next-wu-full-slab-below-629-20261204",
    "proof.txt": "07d804e2f6c75e189e4f479d406e0917b6638ebfd82960854c446cc19fc80261",
    "replay.py": "e7a2f43e4db2174578aaaf00f9e4577a330d1e45bee910fb6cce3e7bc83f2685",
    "receipt.json": "71081b9e83ddb8c5349e4b25ebe1decab264694045e4b71dbb5e7518f10daf3f",
    "independent/audit.txt": "316c7416c624ad95363ab6aecfb71ce902a458ca163f84a641cee12fd4082472",
    "independent/replay-receipt.json": "fad7ffb623edee8e945e630840e1d870a154c7b5305d83595493e8a2fc84dc4a",
    "actual_pre_run_hash_checks": "PASS",
    "fresh_inherited_replay": "inherited-replay.json",
    "fresh_replay_nonobservational_fields_equal": true,
    "scope": "immediate antecedent audited PASS as recorded in theory Section 71.9; no independent audit claimed for current extension"
  },
  "new_gain_caps": [
    "41/20",
    "21/10",
    "11/5"
  ],
  "computational_budget": {
    "cpu_seconds_hard_limit": 360,
    "max_tested_s_cells": 12000,
    "max_tested_v_tiles": 250000,
    "max_s_depth": 26,
    "max_v_depth": 11,
    "max_energy_depth": 11
  },
  "all_tile_floors_exceed": "11/100000000",
  "large_energy_lower_exact": "9670111263242165365441011055109339941385927337040893055007828612973622818898931153223349385340156636833/77999954655794602930843151235620560102873068398502700782871662594826209224997848746773513139605553152000",
  "inherited_large_s_lower_exact": "72/512125",
  "literal_CAR_audit": {
    "warm_small_energy_cap": "21/5000",
    "rare_block_norm_square_upper": "519/5000000",
    "spectral_gap_lower": "7691/30000",
    "crossing_off_norm_coefficient_lower": "223/125",
    "proved_energy_gain_coefficient": "49/2304",
    "used_energy_gain_coefficient": "maximum of inherited and new residual/orthogonal-crossing certified gains",
    "signed_CAR_and_Gibbs_ratios": "PASS",
    "directed_scalar_ratio_identity": "PASS"
  },
  "elapsed_seconds_display_only": 220.4330317080021,
  "python_version": "3.12.13",
  "maximum_resident_set_size_platform_units": 50184192,
  "resource_platform": "darwin",
  "arithmetic": "integer and rational outward intervals, roots and logarithm series; no floating mathematical decisions",
  "implementation": "standalone standard library; one process; bounded caches; reads only itself; no network, subprocesses or file writes",
  "replay_sha256": "30e74798cd39f942a8fea566a4b5a21e8a47acbaa0ece018ded774b4215b35f3"
}
```

### 72.10. Terminal independent audit and essential full-slab receipt

The assigned audit is terminal: APPROVE, mathematical PASS conditional on the inherited physical inputs, exact replay and arithmetic PASS. It executed the sealed full-cover replay once, exited 0 with no stderr and matched all 50 non-observational fields (356 scalar leaves). The full canonical non-observational receipt digest is `f25b2a328daf8dc2405b8de8020016ab31a063e65f4ef9a93315bfa8edd93eb5`. The complete original receipt above and the minimal independent receipt below preserve the essential certificate.

The following audit is verbatim; its specific boundaries, including inherited inputs and the separate supplement, remain part of the review record.

#### Assigned independent analytic audit

`audit.txt`: 19,648 bytes; SHA-256 `6a38c4f512ee6a3ecd071247a65afaf67816bd8547ff493176978a2062f02366`.

```text
Independent review of the sealed exact .0580--.0600 Wu continuation
4 December 2026

VERDICT: APPROVE. Mathematical PASS conditional on the explicitly inherited
physical theorems and certificates; exact replay and arithmetic PASS.
No mathematical or arithmetic discrepancy was found in the claimed slab.

The statement checked is exactly: every complex trace-one PSD physical
signed two-mode CAR density rho, with root odds (2,16) and
29/500 <= q <= 3/50, has Delta(rho)>1/10000000. Every warm occupation,
warm energy, complex phase, joint eigenframe, multiplicity and rank 1--4
is retained. With the supplied antecedent the closed certified interval
is [29/500,271/4000]. This is an analytic matrix proof and exact rational
certificate, conditional on its stated inherited inputs. It is neither
Lean/kernel verification nor official acceptance of the full Wu problem.

Sealed inputs and actual source-pin verification

Directly read ../proof.txt, ../replay.py and ../receipt.json. Their
SHA-256 digests at review were:
  proof.txt: 6426b101ae4b78f3e07444b9b921c9a7ea43e5a782e24183507f3392cd1e24f7
  replay.py: 30e74798cd39f942a8fea566a4b5a21e8a47acbaa0ece018ded774b4215b35f3
  receipt.json: 7377cf83e0803ca7fe4e95baa2b8880558b687c70a72ba323386037188334bd9
The executable agrees with the user-specified seal and the receipt.

Independently resolved theory commit
a8c53038192a22997cc00fc18f41615553358ccb in the existing read-only
/Users/macstudio/omega/trureturing-source-theories repository. No Git
command was invoked: a standard-library reader decompressed its existing
loose commit, tree and blob objects, verified each object's SHA-1 and
declared length, and followed exact tree entries to the three volumes.
All working-file bytes equal their pinned blobs, whose SHA-256 values are:
  WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md, 304582 bytes,
    blob dcc54489251f0da806d6521f14e8e4256d11d7f1,
    63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6
  WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md, 196420 bytes,
    blob 40024815582015c85ed91f7e174f3c42c014964f,
    8aedff959bbee8831d5d6244d22fcca65750cbd3b90408926965524f8081e6f5
  WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION.md, 216616 bytes,
    blob 71ecd399a936161ee186bb15362658081148de03,
    452aa57493332fc16156d0a9977de0062a650798f1605b1f26a633f414db998d
Read the pertinent physical arguments in Sections 41,45--46,59--60,65,
69--71, including the corrected cold-pinching argument, signed graph
estimate, spectral ratio and actual antecedent independent-review record.
The standalone replay's embedded SOURCE_AUDIT is historical metadata,
not a runtime verification of these files; the verification above is new.

Also reread the retained original Wu TeX at qubit:energy, spin:relations,
spin:state, spin:Sblocks, spin:factor, same:spin-lsi and same:alpha.
Its 119020 bytes have SHA-256
c7b5362c6e6fa7ade9cb1364acbfca9a14ddcb8e0eaddafbe18c77647406d80c.
No network retrieval or new verification of the external recovery papers
was performed; their stated theorem inputs and attribution are retained.

True physical normalization and signs

The warm-first jumps are literally Jw[0,2]=Jw[1,3]=1 and
Jc[0,1]=1, Jc[2,3]=-1. They obey the CAR relations. Their nonzero
entries have Gibbs source/target ratios 8 and 4096, respectively, for
D=d_2 tensor d_16, d_t=diag(1,t^3)/(1+t^3). The relative cold minus sign
cannot be discarded, and is retained in the signed compression argument.
An arbitrary cold eigenbasis changes e into e' while preserving the warm
factor Z in the physical cold jump; it is only a coordinate change.

For G=D^(1/6), Y=GXG, the conjugation GJG^(-1)=t^(-1/2)J transforms the
physical positive generator
  2 K_J/(1+t^3)+2t^3 K_(J*)/(1+t^3),
  K_J(X)={J*J,X}/2-J*XJ.
The cubic Dirichlet prefactor is pp'/4=9/8. Anticommutators therefore
give Tr(Y^3(t^3 JJ*+J*J)) with coefficient gamma_t=9/[4(1+t^3)].
The two gain traces have exactly coefficients t^2 and t, in the order
used in proof.txt. Thus at T=Tr Y^3>0 the homogeneous deficit is exactly
T times the displayed Delta(rho), rho=Y^3/T; the entropy is T D_rel.
Every density is realized by X=D^(-1/6)rho^(1/3)D^(-1/6).
This argument extends to PSD observables by continuous positive powers.
The zero observable has zero homogeneous deficit, and is not assigned
the strict nonzero-observable margin.

At beta=12 log 2, Wu's coefficient is alpha=255/(1456 log 2).
Independently checked its exact sinh reduction using 15/8,255/32,4095/128,
and theta=1-alpha/alpha(2)=71/156. Ordinary trace, natural logarithms,
gamma_2=1/4, gamma_16=9/(4*4097), and the directed weights 256,16 agree.
Cold occupation q is not the deformation parameter in Wu's paper.
This does not prove arbitrary signed-spin LSI or the full conjecture.
The Gibbs equality occupation 1/4097 is outside the claimed interval.

New combined diagonal thermal residual: direct analytic check

Let S=[[A,C],[C*,B]] in the rare-first cold eigenbasis, L=diag(1,sqrt8)/3,
a=Tr(LA), t=Tr(LB), c=Tr(LC), X=A-aL, F=B-tL, C0=C-cL,
r=||X||^2+||F||^2, B0=1-s-u. Thermal projection is an orthogonal
projection on the full complex Hilbert--Schmidt space. Its coefficient
matrix [[a,c],[conj(c),t]] is Hermitian, giving
  p=r+2u-2|c|^2, ||C0||^2=u-|c|^2, t^2=B0-||F||^2.

The off-diagonal entry of Tr_w(S^2) is Tr(AC+CB)=0. Cyclicity and
Tr(LC0)=Tr(LX)=Tr(LF)=0 then give
  (a+t)c=-Tr((X+F)C0).
This is an ordinary bilinear trace identity; it does not require real C.
The Hilbert--Schmidt bound |Tr(MN)|<=||M|| ||N|| applies to this trace
by taking M* in the inner product. Consequently
  [(a+t)^2+2r]|c|^2 <= 2ru.
A,B,L are PSD, so a,t>=0; the denominator is at least
t^2+2r >= B0+r. Hence |c|^2<=2ru/(B0+r), including r=0.
There is no inverse of rho and no division by a small eigenvalue.

Substitution into p gives p>=2u+d*r, d=1-4u/B0, when B0>4u.
On the entire small-s region u<=s(1-s),
B0-4u=1-s-5u>=1-6s>=431/500>0. Thus this is a global all-energy
inequality on that region, without the inherited E<=1/3 restriction.
In E<=k*u, r<=R_k=(k-2)u/d. Since 2r/(B0+r) increases in r,
  ||F||^2<=R_k and |c|^2/u<=2R_k/(B0+R_k), for u>0.
These bounds concern the same actual state and residual. No assumption
of simultaneous equality attainment or independent scalar minimizers
enters their use. The old three-step finite recurrence supplies a second
upper bound for ||F||^2 and c, and taking their minima is valid.

For arbitrary Hermitian H=[[h,z],[conj(z),j]], direct multiplication gives
  ||sqrt8 H e-eH||^2=9|z|^2+(sqrt8 h-j)^2<=9||H||^2.
The difference is (h+sqrt8 j)^2+9|z|^2. D(L)=0, so the two diagonal
blocks of D_w have squared norm <=9r. If Tr(LH)=0, h=-sqrt8*j and
  ||D(H)||^2-(9/2)||H||^2=(81/2)j^2>=0.
For arbitrary complex C the two off-block squared norms sum exactly to
  9u+9(|C00|^2+|C11|^2)-18|c|^2.
Since |c|^2<=|C00|^2+|C11|^2, this is >=9(u-|c|^2).
These formulas prove (2/9)||D_w||^2>=p directly and establish both new
crossing estimates without a phase restriction.

All ratio and spectral conditions

The new gain implementation requires positive s and v before dividing
by u=s(1-s)v. For each independent cap k in {41/20,21/10,11/5} it checks
k*u<=1/3 on the entire tile. joint_thermal_bounds checks B0>0,d>0 and
positive t=sqrt(B0-w), with w=min(w3,R_k). It encloses the pointwise
trace-ratio bound min(delta3^2,2R_k/(B0+R_k)). Interval dependency only
enlarges bounds; it never asserts common extremizers.

The subsequent checks are beta=t/3-sqrt(w)>sqrt(eta),
epsilon=min(sqrt(u)/(beta-sqrt(eta)),sqrt(s)/beta)<1/2,
9(1-trace2)>0, a strictly positive final crossing lower bound, and
z=sqrt2*(sqrt(eta)/beta)^(1/3)<1. The reciprocal and root domains are
checked throughout the tile. A failed domain supplies no new gain.

The inherited min--max/Sylvester proof gives the two high S eigenvalues
>=beta and the low two <=sqrt(eta), and ||P-Q||<=epsilon. It inverts
only the positive separating gap. O_P and O_Q are orthogonal projections
on complex matrix Hilbert space even though D_w is not Hermitian.
The reflection formula gives ||O_P-O_Q||<=2epsilon. Orthogonality and
reverse triangle yield the stated sqrt(1-4epsilon^2) crossing inequality.
Using the new diagonal norm and trace bounds gives exactly the direct
off expression in joint_warm_gain; its strictly positive lower endpoint
is checked before squaring it.

For a directed warm cell set Xc=2lambda_i^(1/3), Yc=lambda_j^(1/3).
Its energy is |Jij|^2(Xc-Yc)^2(Xc+Yc)/4, and its D_w norm weight is
|Jij|^2(Xc^(3/2)-Yc^(3/2))^2. The ratio before the factor 1/4 is
8/9+f(min(sqrt(Xc),sqrt(Yc))/max(sqrt(Xc),sqrt(Yc))). Independently
verified the displayed polynomial identity and derivative identity.
For a high-to-low cell the smaller/larger root ratio is
(low/high)^(1/3)/sqrt2; for the reverse direction it is
sqrt2*(low/high)^(1/3), with the ordering guaranteed by z<1.
Thus BOTH directions are <=z. f decreases on [0,1], giving precisely
  E>=(2/9)||D_w||^2+(f(z)/4)||O_P D_w||^2.
No odds factor or factor 1/4 is lost. Equal spectral cells use their
continuous ratio; zero/zero cells contribute zero. Repeated eigenvalues
within either separated group and zero low eigenvalues are allowed.

The gain is capped by k-2, so the complementary branch E>k*u proves
the same all-energy coefficient. Maxima over independent caps, the
inherited variable gain and the applicable exact 49/2304 are legitimate;
the gains are not summed. Newly computed gains round downward to 10^-6.
The inherited fixed rational coefficient may be retained exactly.

The completion-of-squares theorem is also analytically valid: with
x=sqrt(r/u), b=6epsilon, kappa=f(z)/4, the SAME spectral energy bound
and p>=2u+d*r give d*x^2+kappa*(A_cross-b*x)_+^2. Weighted
Cauchy--Schwarz using A_cross<=(A_cross-b*x)_++b*x proves its displayed
lower bound with positive denominator d+kappa*b^2. One has not added
two unrelated lower bounds for E. The sealed full-slab executable uses
the direct gain, without this completion term. The separate coupling
supplement's numerical witness was not independently rerun here, and
is not needed for this slab verdict. The below-.055 probe was neither
run nor used as evidence for any occupation claim.

Inherited bounds, signed cold terms and accounting

Checked the actual immediate antecedent in
../../next-wu-full-slab-below-629-20261204 against all five supplied hashes:
  proof.txt: 07d804e2f6c75e189e4f479d406e0917b6638ebfd82960854c446cc19fc80261
  replay.py: e7a2f43e4db2174578aaaf00f9e4577a330d1e45bee910fb6cce3e7bc83f2685
  receipt.json: 71081b9e83ddb8c5349e4b25ebe1decab264694045e4b71dbb5e7518f10daf3f
  independent/audit.txt:
    316c7416c624ad95363ab6aecfb71ce902a458ca163f84a641cee12fd4082472
  independent/replay-receipt.json:
    fad7ffb623edee8e945e630840e1d870a154c7b5305d83595493e8a2fc84dc4a
Its supplied original, independent and ../inherited-replay.json receipts
agree on all non-observational fields. No ancestor replay was executed.

Direct AST comparison with that antecedent finds 33 unchanged functions,
including cold_formula, coupled_thermal_residual, energy_cover,
entropy_warm_lower, full_cover and the arithmetic/recovery primitives.
The embedded COLD_SOURCE is byte-identical. Only main and tile_cover
change among existing functions, and joint_thermal_bounds and
joint_warm_gain are new. Their implementations were reviewed directly.
The literal new Q0=29/500 and inherited constants are checked separately
from function AST equality.

The inherited physical decomposition supplies nonnegative delta_16,G,
J_sigma,R_sigma. Warm pinching contracts the actual signed cold energy
by convexity/covariance; it does not preserve that entire energy. Its
two pinched jumps e and -e have equal energies. Convexity and homogeneity
give G>=0 for the actual marginal. Recovery is for the SAME physical
state, and is max(old,Hellinger,KL), never their sum. Hellinger has no
factor 1/2. The tangent entropy bound is affine in v and concave in s;
the four corners bound the whole rectangle. Its recovery lower bounds
hold throughout rectangles, with sign-correct alpha brackets.

The refined signed cold estimate still uses the inherited w3 at kb,
not the new R_k. Its legitimate substitution is only for ||F||^2 in
beta,tau,d. In particular |B01|=|F01|<=sqrt(w3/2), and the high dominant
block has |H01|<=tau*sqrt(w3/2)+s/2. The graph proof keeps literal Z,
the different directed weights 256,16, and low mass <=eta. The only
matrix inverse is on its certified positive high block. Cold domains
check epsilon<1, m=beta^2-eta>0, (1-s-m)/m>=1, and
1-s-eta>2m, in addition to the radical and gap conditions.

The positive energy term is always theta*ka*u, the TOTAL warm energy.
The inherited primitive's fixed theta*u/50 floor is explicitly removed
before using the full new endpoint. Baseline 2u, the new gain and full
recovery are each counted once. No assertion E<=w3 or E<=R_k is made.

Every used cold bin checks the derivative of its SAME sufficient floor
throughout q in [29/500,3/50] before evaluating at q=29/500. w3 and gain
depend on s,v,kb, not q. Differentiation gives the stated coefficient 80
from 176c+96b and the exact base derivative
-lambda+544*(xi-s)/(1-2s). Capped directed norms use the uncapped
derivative below the cap, zero above, and their hull across it.
Local Lipschitz regularity on positive domains justifies the a.e.
monotonicity argument. No derivative of a physical state is assumed.
The independent cold_cell surrogate also checks its directed-root and
q derivative signs on the whole slab. Failure causes another valid
floor or subdivision, and cannot admit a cell.

The only reused all-energy sectors are precisely Theorem 65.2's
s=[1/1250,3/2500],v=[19/20,1],margin>1/50000 and
s=[3/2500,1/500],v=[49/50,1],margin>1/100000. Their q range
[1/25,17/250] contains the entire new slab. Sector B requires q>=8/125
and is correctly excluded. These sector certificates, the 4071-cell
large-s bound, sharp one-qubit input and external recovery theorems
remain stated inherited inputs, not freshly established results.

Coverage, all energies, all complex matrices and all ranks

For each accepted nontrivial v tile, closed energy bins are exactly
adjacent from 2+gain through 4, use ka for positive energy and kb for
residual upper bounds, and check the entire tail E>=4u. A v tile is
accepted only after all bins and tail pass. Each accepted v cover has
exact adjacency 0 through 1; each accepted s strip has exact adjacency
0 through 23/1000. Binary forest counts, widths and method areas provide
additional checks, rather than replacing coverage by an area equality.
Failed tentative covers contribute nothing to the accepted partition.

Hilbert--Schmidt Cauchy--Schwarz gives eta>=s^2, equivalently
0<=u<=s(1-s). Thus v in [0,1] covers every physical state when s>0.
At s=0 PSD forces support in the one-dimensional cold support, so
u=K=0. The first raw strip includes this endpoint without division.
At s>0,u=0, use the energy-monotone warm floor directly. In the code,
l=0 implies ulow=0, so the starting and tail warm tests coincide;
an accepted boundary tile cannot rely on a division by zero E/u.
At positive u every newly divided quantity has a positive checked
denominator. There is no faithful-state or real-matrix assumption.

E=1/3 lies in the closed small-energy case. For E>1/3 and s<=23/1000,
the explicit theta/3-alpha*h(s) bracket exceeds 11/100000000.
For s>=23/1000 the inherited Theorem 45.2 applies at these actual odds
and q<=1/5, yielding 72/512125. The alternatives overlap at the s
endpoint, so no rank or energy regime is omitted. All new bounds are
unitary/complex Hilbert-space arguments, valid at singular rho and
repeated spectral values. Continuous positive powers suffice; rho is
never inverted. Closed antecedent/new intervals meet exactly at 3/50.

Actual independent execution, equality and exact checks

Executed the exact sealed file ONCE, in one process with assertions
enabled, from this directory:
  python3.12 -B -u ../replay.py > replay-output.json.tmp 2> replay-stderr.txt
The process exited 0, stderr was empty, and its source hash was unchanged.
No supplement, ancestor or lower probe was executed. No subagent or
second full-cover process was used. The standard-library executable has
no subprocess, network, multiprocessing or external write path. Its
embedded exec only defines the reviewed fixed arithmetic namespace.

Complete recursive JSON comparison finds identical top-level key sets,
54 fields in each receipt. Excluding only elapsed_seconds_display_only,
maximum_resident_set_size_platform_units, python_version and
resource_platform leaves 50 fields and 356 scalar leaves, all identical.
Python/platform themselves agree, 3.12.13/darwin. Parent time and RSS:
220.4330317080021 seconds, 50184192 bytes. Fresh time and RSS:
235.28282374993432 seconds, 52789248 bytes. These observations do not
enter mathematical decisions. The hard CPU cap remains 360 seconds.

Matching essential results:
  accepted/tested s cells: 2382/4757; maximum depth 14
  accepted/tested v tiles: 33018/44598; maximum depth 6
  discarded partial covers: 0
  finite energy bins: 54982; signed cold/recovery bins: 25209
  maximum energy depth: 11
  exact total sv area: 23/1000; sqv volume: 23/500000
  partition SHA-256:
    36ea991c893a51c313f68563f3e46d34d0be609e1c46b599c719fd1909762931
  minimum sufficient tile floor:
    27637305910945091/250000000000000000000000
  minimum used cold q derivative lower enclosure:
    3975077121519907381853/1000000000000000000000000 > 0
The sufficient tile floor is strictly above 11/100000000, which is
strictly above the claimed margin 1/10000000. It is not a physical
infimum or an attainment assertion.

Independent Fraction computations checked the count sum, binary forest
4757=2*2382-7, method-area sum, volume, strict margin ordering,
positive derivative, complementary-regime floors, sector inclusion and
exclusion, global 431/500 denominator floor, exact alpha/theta, and
the directed-ratio polynomial and derivative. These computations did
not call a replay function or rerun any certificate. Static AST checks
find no floating literal or literal numeric true-division expression in
the executable or embedded arithmetic. Signed interval products use all
four endpoints, square handles zero crossings, reciprocal excludes zero,
root bounds use integer comparisons, and the 16/24-term range-reduced
arctanh logarithm tails and negative binary-exponent brackets are correct.
Structural or CPU budget exhaustion fails instead of emitting PASS.

Minimal retained receipt and cleanup

replay-receipt.json records the exit, exact source seal, complete
non-observational comparison, observations and essential certificate.
The canonical full non-observational JSON SHA-256 (sorted keys, compact
separators, ensure_ascii=True) is
f25b2a328daf8dc2405b8de8020016ab31a063e65f4ef9a93315bfa8edd93eb5.
The complete fresh stdout SHA-256 before reducing to the minimal receipt
was 78bb4a6410407952ee69940858884fb88ef46fbdf7c1381d7107085fba74f4fd.
The redundant full stdout, empty stderr and temporary source-pin JSON
were removed after their checks were incorporated here. Existing
brief.txt and flight.json were untouched. No worktree, cache, bytecode,
download or persistent background process was created. The parent,
antecedent, original paper and theory-source artifacts were not edited.
No Lean process, Git command, network call or external publication was
performed. Outside this directory only the explicitly requested
runner-owned attempt's worker result envelope and sentinel are written,
through .tmp files and atomic renames.
```

#### Assigned independent replay receipt

`replay-receipt.json`: 2,201 bytes; SHA-256 `02a95fb91aee8d6f9892bd977e91a6b420fd3bcfa7cd6252bbb606b5d325044a`.

```json
{
  "status": "PASS",
  "exact_replay_runs": 1,
  "single_process": true,
  "command": "python3.12 -B -u ../replay.py",
  "exit_code": 0,
  "stderr_bytes": 0,
  "replay_sha256": "30e74798cd39f942a8fea566a4b5a21e8a47acbaa0ece018ded774b4215b35f3",
  "supplied_receipt_sha256": "7377cf83e0803ca7fe4e95baa2b8880558b687c70a72ba323386037188334bd9",
  "fresh_full_stdout_sha256": "78bb4a6410407952ee69940858884fb88ef46fbdf7c1381d7107085fba74f4fd",
  "same_top_level_keys": true,
  "total_top_level_fields": 54,
  "excluded_observational_fields": [
    "elapsed_seconds_display_only",
    "maximum_resident_set_size_platform_units",
    "python_version",
    "resource_platform"
  ],
  "compared_nonobservational_fields": 50,
  "compared_nonobservational_scalar_leaves": 356,
  "all_nonobservational_fields_equal": true,
  "canonical_nonobservational_sha256": "f25b2a328daf8dc2405b8de8020016ab31a063e65f4ef9a93315bfa8edd93eb5",
  "observations": {
    "supplied": {
      "elapsed_seconds_display_only": 220.4330317080021,
      "maximum_resident_set_size_platform_units": 50184192,
      "python_version": "3.12.13",
      "resource_platform": "darwin"
    },
    "fresh": {
      "elapsed_seconds_display_only": 235.28282374993432,
      "maximum_resident_set_size_platform_units": 52789248,
      "python_version": "3.12.13",
      "resource_platform": "darwin"
    }
  },
  "certificate": {
    "closed_q_interval": [
      "29/500",
      "3/50"
    ],
    "combined_closed_q_interval": [
      "29/500",
      "271/4000"
    ],
    "strict_full_fiber_margin": "1/10000000",
    "accepted_s_cells": 2382,
    "tested_s_cells": 4757,
    "accepted_v_tiles": 33018,
    "tested_v_tiles": 44598,
    "energy_cells": 54982,
    "cold_energy_cells": 25209,
    "max_s_depth": 14,
    "max_v_depth": 6,
    "max_energy_depth": 11,
    "discarded_partial_v_covers": 0,
    "partition_sha256": "36ea991c893a51c313f68563f3e46d34d0be609e1c46b599c719fd1909762931",
    "minimum_lower_exact": "27637305910945091/250000000000000000000000",
    "minimum_cold_q_derivative_exact": "3975077121519907381853/1000000000000000000000000",
    "exact_total_sv_area": "23/1000",
    "exact_total_sqv_volume": "23/500000"
  }
}
```

### 72.11. Independently checked completed-square supplement

The assigned independent audit above analytically checked the completed-square proof. Its explicit exclusion of a numerical supplement replay is preserved verbatim. Subsequently, the publication editor, independently of the author, read the supplement implementation and ran the sealed `coupling-replay.py` once, in one process with assertions enabled. It exited 0 and matched every one of the 13 non-observational top-level fields and 238 scalar leaves of the supplied supplement receipt. This is a separate verification step, recorded in §72.14; it is not attributed to the assigned auditor and does not rerun or extend the occupation cover.

**Proposition 72.4 (Completed-square same-energy gain and a uniform witness).** Under the checked branch conditions of Lemma 72.3, with the same actual residual $r$, let $x=\sqrt{r/u}$ and $b=6\epsilon$. Then

$$
\frac{E-2u}{u}\ge d x^2+\kappa(A_{\rm cross}-b x)_+^2
\ge\frac{\kappa A_{\rm cross}^2d}{d+\kappa b^2}.
$$

Any nonnegative certified lower bound for this last expression, capped by $k-2$, gives an all-energy coefficient $E\ge(2+g_k)u$ by the same complementary-energy argument as Lemma 72.3. On the entire closed rectangle

$$
s\in\left[\frac{14999}{10000000},\frac{15001}{10000000}\right],\qquad
v\in\left[\frac{8999}{10000},\frac{9001}{10000}\right],
$$

the supplement verifies at comparison cap $k=21/10$ the inherited rounded gain $55047/1000000$, direct combined-residual gain $59177/1000000$, and completed-square rounded gain $69269/1000000$. Every physical state in this rectangle, with all complex phases, ranks and warm energies allowed, therefore satisfies

$$
E\ge\frac{2069269}{1000000}u\ge\frac{2069}{1000}u.
$$

The gain improvement over the inherited coefficient is $7111/500000>13/1000$. Throughout the rectangle, the inherited diagonal-norm bound divided by $u$ exceeds $17/10$, the new valid bound is less than $1$, and the new $|c|^2/u$ bound is less than $1/3000$. These compare sufficient estimates and make no assertion of physical attainment.

Proof. Retain the actual $r$ in both $p\ge2u+d r$ and the crossing estimate. They enter the single spectral energy inequality $E\ge p+\kappa\|\mathcal O_PD_w\|^2$, giving the first bound. Since $A_{\rm cross}\le(A_{\rm cross}-b x)_++b x$, weighted Cauchy–Schwarz gives

$$
A_{\rm cross}^2\le\bigl[d x^2+\kappa(A_{\rm cross}-b x)_+^2\bigr]
\left(\frac{b^2}{d}+\frac1\kappa\right).
$$

The denominator is positive. This proves the bound on every $x\ge0$, including the zero-positive-part region, without adding two unrelated energy bounds. The supplement checks the corresponding polynomial identity with integer coefficients, all branch domains, the global denominator floor $431/500$, the whole-rectangle outward intervals, 33 unchanged antecedent function ASTs and the exact full-replay source hash. The numerical claims follow from its exact receipt and its independent matching replay. The full-slab theorem uses the direct gain alone; this proposition supplies no completed occupation certificate below $29/500$.

To reproduce the supplement, save §72.8 as `replay.py` and §72.12 as `coupling-replay.py` in the same directory, then run `python3.12 -B coupling-replay.py > fresh-coupling-receipt.json`. Importing the full replay defines its arithmetic without running its full cover. The supplement verifies that file's exact SHA-256 and has its own 30-second hard CPU cap. Preserve the sealed original receipt separately.

### 72.12. Complete runnable supplement

`coupling-replay.py`: 11,039 bytes; SHA-256 `8bb05fdb4de9782d0636d97fb7e0420fff9688bfd2866df6ce836b8d6ad52d89`.

```python
"""Exact warm-coupling supplement to the certified [.0580,.0600] replay.

Checks the new same-residual coercivity and square-completion witness.
Does not certify a full occupation slab below .0580. Standard library,
one process, hard CPU bound 30 seconds; no file writes or subprocesses.
Run: python3.12 -B coupling-replay.py > coupling-receipt.json
"""
from replay import *
import ast

EXPECTED_FULL_REPLAY_SHA256 = '30e74798cd39f942a8fea566a4b5a21e8a47acbaa0ece018ded774b4215b35f3'
EXPECTED_UNCHANGED_ANTECEDENT_FUNCTIONS = {'sqrt_up': 'ad37d5e3a10a30bd97416a19de43b42a66e89b77e9feb0bea52c01ef9f1cdc5d', 'hellinger_tile': '211f04efb0ff21382cd2938df4ce330b660f0ad8cf23539e08a08bae94334313', 'log_series': '4476bbda94c1703000c4497ee8a77ddb773a28ef4e2a30f1b6c807b58a3dc959', 'logs': '4d789439896522f0fd56059151ff958960e980bdc14878003ce544b7b2afdb96', 'cube_up': '9435db487e09005677ce263ee74abb5c667c1ea94b2183bd5a0cc9d045f51682', 'entropy_lower': 'aac1fc3b615ebe204210a0515fb3d0cfa4620d99788c8d35b800292f372a48d2', 'entropy_upper': 'ebf89f91e87dd0e9401b45ab445c3671284824db98ff0448f8b834158a29dd04', 'alpha_lower_times': '3b3ae2cfd02f1c09a6a5e7e709a1f123e41bdd6f5da3e6991ef89dd41b0564b4', 'alpha_upper_times': 'e86b03dc94b40c9bcc2ffe18eccf9bd10e65db9fa814dbc62ab36bf5525f54ab', 'cold_cell': '94185a4173b14e8da501abb263032442db80303bdfa2901186e09e98ebd3b148', 'dual_correction_lower': '69846d631169ae972cfefa0d57f4bbe114d781d80302f45d5e8d24d7482426ec', 'kl_tile': 'f5980c65109415c6f04ab3009cd8815c6379cd0c613132c7652571aca54ea996', 'recovery_correction_lower': '634c3f5774bd5abff65b89b453c74f176ecfe065a82ed4c1b02468e8dd2aa3e4', 'floor24': 'db652a45483e49929177218ecf5937416c5738ed765fd6ade2e55304ee3bc583', 'ceil24': 'd121eacf58b026479b6c8463e5252d7bb1a4fe9481aac3637b17c55e2ab22ea1', 'algebra_audit': '9689129a46378f9112c304cc1e866d5eb44841f18556b60bdce780258a47dd52', 'warm_point_enclosures': '72d37a4dd2c5950233c82b387dd2588b0ed64005ed13538a56b37056cfee98c6', 'variable_warm_gain': '22a964a96013dd5eb707a25cb322982a3ed78904fab191dd5b4a99ed05cb620e', 'coupled_thermal_residual': 'b143545137f326f5388eca80795c6a7aad424caec19d08a92b5cca3070cff638', 'residual_warm_gain': '390b002805272d6f3371c85dc2bf813ba5c1efbe1a8333923339d035558f80bd', 'cap_derivative': '9f5357c2e322587d64ebd6f6e202e00c1786ecd620d98b9818c4b634233698fe', 'cold_formula': 'a9c7cd564626e82f2a8bc960f549580e74658d51947cc694ca725d97d23476f5', 'predecessor_cold_formula': '346057467c59b6f3119e4bf1ecfc485a9ce377473131c2ab65431962ad47eab6', 'sector': '4da353b6c9bcecc02541bbd702f309e6cd7c312be9cced5b44100f0db15ee5db', 'entropy_warm_lower': 'f5a71d4841312484e776a103eb28205f02f930d06ca44b02c478818bbb6a78da', 'energy_cover': '6b11e6821e5d9b638d346c77748e64f4fbf9c57b59338dfd8fdec92292e3d557', 'full_cover': 'f707f45a4d9b4b6d6d0c4aebf5ec0d4db84402a0f574f4609a93ffd7a6a7719f', 'provenance_audit': '882a1f37bf297cecc3f317312a7db0c18b0e148ca12128c9dc5e478047296207', 'analytic_audit': '8d1dae85afbb5bfd20d2035d18b9935b08dadc0020da43be60f1ac70d795e540', 'direct_recovery_interval': 'bbcb093349522004a92562c145a428a773273a9f6a142b62f9f512c7a7d211c1', 'coupling_audit': '8e02af1dd2cd0f83e7d168ca94a7314701e55ce0be18c7146cb0788aa8c8339f', 'relative_gain_expression': 'b49a4e9413c0768a7ebef10e1e02593cf9fad8edc8db0adbdc77f8ed3314f71c', 'new_gain_audit': '6be3154afe37faadfc8590404e12c3ddab730dbd002b7642c290d5ed53c26529'}

def joint_thermal_bounds(s,v,cap):
    """Bound BOTH diagonal thermal residuals by the excess E-2u.

    X=A-Tr(LA)L, F=B-Tr(LB)L, r=||X||^2+||F||^2.
    Marginal diagonality gives (a+t)c=-Tr((X+F)(C-cL)), hence
    |c|^2 <= 2*r*u/(1-s-u+r).  The exact projection identity gives
    E >= p >= 2*u + (1-4*u/(1-s-u))*r.
    The returned R bounds r in the branch E<=cap*u.
    """
    assert cap>=2
    u=s*(1-s)*v
    b0=1-s-u
    d=1-4*u/b0
    assert b0.lo>0 and d.lo>0
    R=I(cap-2)*u/d
    trace2=2*R/(b0+R)
    oldw,oldt,olddelta=coupled_thermal_residual(s,v,cap)
    w=oldw.cap(R)
    t=(b0-w).sqrt()
    assert t.lo>0
    trace2=trace2.cap(olddelta**2)
    return R,w,t,trace2

def joint_warm_gain(a,b,l,r,details=False):
    """All-energy directed warm gain using the combined residual.

    Diag_Q D_w=D(X) direct-sum D(F), so its squared norm is <=9*R.
    The exact off-block identity and |Tr(LC)|^2<=||diag C||^2 give
    ||Off_Q D_w||^2 >= 9*(1-trace2)*u.
    Other spectral steps are the inherited orthogonal-crossing proof.
    """
    best=variable_warm_gain(a,b,l,r)
    records=[]
    if a<=0 or l<=0:
        return (best,records) if details else best
    s,v=I(a,b),I(l,r)
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    for cap in (Q(41,20),Q(21,10),Q(11,5)):
        try:
            assert (I(cap)*u).hi*3<=COLD.SCALE
            R,w,t,trace2=joint_thermal_bounds(s,v,cap)
            beta=t/3-w.sqrt()
            assert beta.lo>eta.sqrt().hi
            eps=(u.sqrt()/(beta-eta.sqrt())).cap(s.sqrt()/beta)
            assert 2*eps.hi<COLD.SCALE
            offsq=9*(1-trace2)
            assert offsq.lo>0
            off=(1-4*eps**2).sqrt()*offsq.sqrt()-2*eps*(9*R/u).sqrt()
            z=I(2).sqrt()*(eta.sqrt()/beta).cbrt()
            assert off.lo>0 and z.hi<COLD.SCALE
            zu=I(Q(z.hi,COLD.SCALE))
            gap=(1-zu)**2*(1+4*zu+zu**2)/(9*(1+zu+zu**2)**2)
            direct_gain=gap*I(Q(off.lo,COLD.SCALE))**2/4
            # Retain the SAME actual residual r in both p>=2u+d*r and
            # ||Off_P D||/sqrt(u)>=(a-6*eps*sqrt(r/u))_+.
            # The minimum over x>=0 of d*x^2+(f/4)*(a-6*eps*x)_+^2
            # is (f/4)*a^2*d/(d+9*f*eps^2).  These are terms in one
            # directed spectral energy inequality, not added energy bounds.
            d=1-4*u/(1-s-u)
            completion_gain=gap*(1-4*eps**2)*offsq*d/(4*d+36*gap*eps**2)
            gainlo=max(direct_gain.lo,completion_gain.lo)
            accepted=max(Q(0),min(cap-2,Q(gainlo*10**6//COLD.SCALE,10**6)))
            best=max(best,accepted)
            records.append(dict(cap=str(cap),gain=str(accepted),
                joint_residual_ratio=(R/u).show(),cold_residual_ratio=(w/u).show(),
                trace_ratio_square=trace2.show(),beta=beta.show(),epsilon=eps.show(),
                z=z.show(),crossing_norm=off.show(),gap=gap.show(),
                direct_gain=direct_gain.show(),completion_gain=completion_gain.show(),
                residual_coercivity=d.show()))
        except (AssertionError,ZeroDivisionError):
            records.append(dict(cap=str(cap),gain='0',domain_certified=False))
    return (best,records) if details else best

def joint_coupling_audit():
    # A formal polynomial identity for the unconstrained square completion.
    # Variables are d,kappa,a,b,x; exact integer coefficient dictionaries.
    def add(p,q,scale=1):
        z=p.copy()
        for key,c in q.items():
            z[key]=z.get(key,0)+scale*c
            if z[key]==0:del z[key]
        return z
    def mul(p,q):
        z={}
        for x,c in p.items():
            for y,e in q.items():
                key=tuple(a+b for a,b in zip(x,y))
                z[key]=z.get(key,0)+c*e
        return {key:c for key,c in z.items() if c}
    var=[{tuple(int(i==j) for j in range(5)):1} for i in range(5)]
    d,k,a,b,x=var
    den=add(d,mul(k,mul(b,b)))
    ax=add(a,mul(b,x),-1)
    total=add(mul(d,mul(x,x)),mul(k,mul(ax,ax)))
    square=add(mul(den,x),mul(k,mul(a,b)),-1)
    identity=add(add(mul(den,total),mul(square,square),-1),mul(k,mul(mul(a,a),d)),-1)
    assert identity=={}
    assert 1-6*SC==Q(431,500)>0
    sa,sb=Q(14999,10**7),Q(15001,10**7)
    va,vb=Q(8999,10**4),Q(9001,10**4)
    s,v=I(sa,sb),I(va,vb)
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    cap=Q(21,10)
    old_gain=residual_warm_gain(sa,sb,va,vb)
    new_gain,records=joint_warm_gain(sa,sb,va,vb,True)
    R,w,t,trace2=joint_thermal_bounds(s,v,cap)
    oldw,_,_=coupled_thermal_residual(s,v,cap)
    old_diag=(8*eta+9*oldw)/u
    new_diag=9*R/u
    assert old_gain==Q(55047,10**6)
    assert new_gain>Q(69,1000)
    assert new_gain-old_gain>Q(13,1000)
    assert Q(old_diag.lo,COLD.SCALE)>Q(17,10)
    assert Q(new_diag.hi,COLD.SCALE)<1
    assert Q(trace2.hi,COLD.SCALE)<Q(1,3000)
    return dict(status='PASS',
        new_identity='(a+t)c=-Tr((A-aL+B-tL)(C-cL))',
        trace_bound='|c|^2 <= 2*r*u/(1-s-u+r)',
        residual_coercivity='E >= p >= 2u+[1-4u/(1-s-u)]r',
        diagonal_norm_bound='||Diag_Q D_w||^2 <= 9r',
        offdiagonal_norm_bound='||Off_Q D_w||^2 >= 9(u-|c|^2)',
        square_completion_polynomial_identity='PASS',
        positive_part_proof='weighted Cauchy-Schwarz, a <= (a-bx)_+ + bx',
        global_small_s_denominator_lower='431/500',
        s=[str(sa),str(sb)],v=[str(va),str(vb)],comparison_cap=str(cap),
        old_rounded_all_energy_gain=str(old_gain),new_rounded_all_energy_gain=str(new_gain),
        simple_proved_energy_coefficient='2069/1000',
        new_minus_old_gain_lower_greater_than='13/1000',
        old_diagonal_norm_square_over_u=old_diag.show(),
        new_diagonal_norm_square_over_u=new_diag.show(),
        joint_residual_ratio=(R/u).show(),trace_ratio_square=trace2.show(),
        finite_cap_records=records,all_complex_psd_ranks=True,all_warm_energies=True,
        interpretation='whole-rectangle sufficient bounds for the same physical energy and residual; no state attainment asserted')

def main():
    resource.setrlimit(resource.RLIMIT_CPU,(30,30))
    started=time.monotonic()
    parent=Path(__file__).with_name('replay.py').read_bytes()
    assert hashlib.sha256(parent).hexdigest()==EXPECTED_FULL_REPLAY_SHA256
    def digest(n):
        return hashlib.sha256(ast.dump(n,include_attributes=False).encode()).hexdigest()
    parsed=ast.parse(parent.decode())
    actual={n.name:digest(n) for n in parsed.body
        if isinstance(n,ast.FunctionDef) and n.name in EXPECTED_UNCHANGED_ANTECEDENT_FUNCTIONS}
    assert actual==EXPECTED_UNCHANGED_ANTECEDENT_FUNCTIONS
    provenance=provenance_audit()
    result=dict(status='PASS',scope='new analytic warm coupling and exact uniform witness; full occupation certificate is the separate replay.py/receipt.json',
        full_fiber_closed_q_interval=['29/500','3/50'],full_replay_sha256=EXPECTED_FULL_REPLAY_SHA256,
        unchanged_antecedent_function_count=len(actual),unchanged_antecedent_functions=actual,
        inherited_provenance=provenance,new_combined_residual_audit=joint_coupling_audit(),
        source_read_audit=SOURCE_AUDIT,cpu_seconds_hard_limit=30,
        elapsed_seconds_display_only=time.monotonic()-started,
        maximum_resident_set_size_platform_units=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        resource_platform=sys.platform,python_version=sys.version.split()[0],
        arithmetic='integer/rational outward intervals and exact polynomial identity; no floating mathematical decisions',
        lower_occupation_claim_below_29_over_500=False,
        replay_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    print(json.dumps(result,indent=2))

if __name__=='__main__':
    main()
```

### 72.13. Complete original supplement receipt

`coupling-receipt.json`: 19,090 bytes; SHA-256 `488023218d804e4e126ba56447a0868da187f55e9caacbdba8c8a97619a30cf6`.

```json
{
  "status": "PASS",
  "scope": "new analytic warm coupling and exact uniform witness; full occupation certificate is the separate replay.py/receipt.json",
  "full_fiber_closed_q_interval": [
    "29/500",
    "3/50"
  ],
  "full_replay_sha256": "30e74798cd39f942a8fea566a4b5a21e8a47acbaa0ece018ded774b4215b35f3",
  "unchanged_antecedent_function_count": 33,
  "unchanged_antecedent_functions": {
    "sqrt_up": "ad37d5e3a10a30bd97416a19de43b42a66e89b77e9feb0bea52c01ef9f1cdc5d",
    "hellinger_tile": "211f04efb0ff21382cd2938df4ce330b660f0ad8cf23539e08a08bae94334313",
    "log_series": "4476bbda94c1703000c4497ee8a77ddb773a28ef4e2a30f1b6c807b58a3dc959",
    "logs": "4d789439896522f0fd56059151ff958960e980bdc14878003ce544b7b2afdb96",
    "cube_up": "9435db487e09005677ce263ee74abb5c667c1ea94b2183bd5a0cc9d045f51682",
    "entropy_lower": "aac1fc3b615ebe204210a0515fb3d0cfa4620d99788c8d35b800292f372a48d2",
    "entropy_upper": "ebf89f91e87dd0e9401b45ab445c3671284824db98ff0448f8b834158a29dd04",
    "alpha_lower_times": "3b3ae2cfd02f1c09a6a5e7e709a1f123e41bdd6f5da3e6991ef89dd41b0564b4",
    "alpha_upper_times": "e86b03dc94b40c9bcc2ffe18eccf9bd10e65db9fa814dbc62ab36bf5525f54ab",
    "cold_cell": "94185a4173b14e8da501abb263032442db80303bdfa2901186e09e98ebd3b148",
    "dual_correction_lower": "69846d631169ae972cfefa0d57f4bbe114d781d80302f45d5e8d24d7482426ec",
    "kl_tile": "f5980c65109415c6f04ab3009cd8815c6379cd0c613132c7652571aca54ea996",
    "recovery_correction_lower": "634c3f5774bd5abff65b89b453c74f176ecfe065a82ed4c1b02468e8dd2aa3e4",
    "floor24": "db652a45483e49929177218ecf5937416c5738ed765fd6ade2e55304ee3bc583",
    "ceil24": "d121eacf58b026479b6c8463e5252d7bb1a4fe9481aac3637b17c55e2ab22ea1",
    "algebra_audit": "9689129a46378f9112c304cc1e866d5eb44841f18556b60bdce780258a47dd52",
    "warm_point_enclosures": "72d37a4dd2c5950233c82b387dd2588b0ed64005ed13538a56b37056cfee98c6",
    "variable_warm_gain": "22a964a96013dd5eb707a25cb322982a3ed78904fab191dd5b4a99ed05cb620e",
    "coupled_thermal_residual": "b143545137f326f5388eca80795c6a7aad424caec19d08a92b5cca3070cff638",
    "residual_warm_gain": "390b002805272d6f3371c85dc2bf813ba5c1efbe1a8333923339d035558f80bd",
    "cap_derivative": "9f5357c2e322587d64ebd6f6e202e00c1786ecd620d98b9818c4b634233698fe",
    "cold_formula": "a9c7cd564626e82f2a8bc960f549580e74658d51947cc694ca725d97d23476f5",
    "predecessor_cold_formula": "346057467c59b6f3119e4bf1ecfc485a9ce377473131c2ab65431962ad47eab6",
    "sector": "4da353b6c9bcecc02541bbd702f309e6cd7c312be9cced5b44100f0db15ee5db",
    "entropy_warm_lower": "f5a71d4841312484e776a103eb28205f02f930d06ca44b02c478818bbb6a78da",
    "energy_cover": "6b11e6821e5d9b638d346c77748e64f4fbf9c57b59338dfd8fdec92292e3d557",
    "full_cover": "f707f45a4d9b4b6d6d0c4aebf5ec0d4db84402a0f574f4609a93ffd7a6a7719f",
    "provenance_audit": "882a1f37bf297cecc3f317312a7db0c18b0e148ca12128c9dc5e478047296207",
    "analytic_audit": "8d1dae85afbb5bfd20d2035d18b9935b08dadc0020da43be60f1ac70d795e540",
    "direct_recovery_interval": "bbcb093349522004a92562c145a428a773273a9f6a142b62f9f512c7a7d211c1",
    "coupling_audit": "8e02af1dd2cd0f83e7d168ca94a7314701e55ce0be18c7146cb0788aa8c8339f",
    "relative_gain_expression": "b49a4e9413c0768a7ebef10e1e02593cf9fad8edc8db0adbdc77f8ed3314f71c",
    "new_gain_audit": "6be3154afe37faadfc8590404e12c3ddab730dbd002b7642c290d5ed53c26529"
  },
  "inherited_provenance": {
    "status": "PASS",
    "unchanged_inherited_functions": {
      "sqrt_up": "ad37d5e3a10a30bd97416a19de43b42a66e89b77e9feb0bea52c01ef9f1cdc5d",
      "hellinger_tile": "211f04efb0ff21382cd2938df4ce330b660f0ad8cf23539e08a08bae94334313",
      "log_series": "4476bbda94c1703000c4497ee8a77ddb773a28ef4e2a30f1b6c807b58a3dc959",
      "logs": "4d789439896522f0fd56059151ff958960e980bdc14878003ce544b7b2afdb96",
      "cube_up": "9435db487e09005677ce263ee74abb5c667c1ea94b2183bd5a0cc9d045f51682",
      "entropy_lower": "aac1fc3b615ebe204210a0515fb3d0cfa4620d99788c8d35b800292f372a48d2",
      "entropy_upper": "ebf89f91e87dd0e9401b45ab445c3671284824db98ff0448f8b834158a29dd04",
      "alpha_lower_times": "3b3ae2cfd02f1c09a6a5e7e709a1f123e41bdd6f5da3e6991ef89dd41b0564b4",
      "alpha_upper_times": "e86b03dc94b40c9bcc2ffe18eccf9bd10e65db9fa814dbc62ab36bf5525f54ab",
      "cold_cell": "94185a4173b14e8da501abb263032442db80303bdfa2901186e09e98ebd3b148",
      "dual_correction_lower": "69846d631169ae972cfefa0d57f4bbe114d781d80302f45d5e8d24d7482426ec",
      "kl_tile": "f5980c65109415c6f04ab3009cd8815c6379cd0c613132c7652571aca54ea996",
      "recovery_correction_lower": "634c3f5774bd5abff65b89b453c74f176ecfe065a82ed4c1b02468e8dd2aa3e4",
      "algebra_audit": "9689129a46378f9112c304cc1e866d5eb44841f18556b60bdce780258a47dd52"
    },
    "verbatim_cold_prefix_ast_sha256": "20ca9c3beb3322c15e5c169c418e28f1a45359c4e4cc009472869f172750de2d",
    "additional_unchanged_functions": {
      "variable_warm_gain": "22a964a96013dd5eb707a25cb322982a3ed78904fab191dd5b4a99ed05cb620e",
      "cap_derivative": "9f5357c2e322587d64ebd6f6e202e00c1786ecd620d98b9818c4b634233698fe",
      "predecessor_cold_formula": "346057467c59b6f3119e4bf1ecfc485a9ce377473131c2ab65431962ad47eab6",
      "entropy_warm_lower": "f5a71d4841312484e776a103eb28205f02f930d06ca44b02c478818bbb6a78da",
      "energy_cover": "6b11e6821e5d9b638d346c77748e64f4fbf9c57b59338dfd8fdec92292e3d557"
    }
  },
  "new_combined_residual_audit": {
    "status": "PASS",
    "new_identity": "(a+t)c=-Tr((A-aL+B-tL)(C-cL))",
    "trace_bound": "|c|^2 <= 2*r*u/(1-s-u+r)",
    "residual_coercivity": "E >= p >= 2u+[1-4u/(1-s-u)]r",
    "diagonal_norm_bound": "||Diag_Q D_w||^2 <= 9r",
    "offdiagonal_norm_bound": "||Off_Q D_w||^2 >= 9(u-|c|^2)",
    "square_completion_polynomial_identity": "PASS",
    "positive_part_proof": "weighted Cauchy-Schwarz, a <= (a-bx)_+ + bx",
    "global_small_s_denominator_lower": "431/500",
    "s": [
      "14999/10000000",
      "15001/10000000"
    ],
    "v": [
      "8999/10000",
      "9001/10000"
    ],
    "comparison_cap": "21/10",
    "old_rounded_all_energy_gain": "55047/1000000",
    "new_rounded_all_energy_gain": "69269/1000000",
    "simple_proved_energy_coefficient": "2069/1000",
    "new_minus_old_gain_lower_greater_than": "13/1000",
    "old_diagonal_norm_square_over_u": [
      "226401142130423140951209/125000000000000000000000",
      "1814090697664249560301597/1000000000000000000000000"
    ],
    "new_diagonal_norm_square_over_u": [
      "180914057555869704733389/200000000000000000000000",
      "113151985415298622613549/125000000000000000000000"
    ],
    "joint_residual_ratio": [
      "20101561950652189414821/200000000000000000000000",
      "50289771295688276717133/500000000000000000000000"
    ],
    "trace_ratio_square": [
      "271749236078958915039/1000000000000000000000000",
      "54369330981056172127/200000000000000000000000"
    ],
    "finite_cap_records": [
      {
        "cap": "41/20",
        "gain": "1/20",
        "joint_residual_ratio": [
          "12563476219157618384263/250000000000000000000000",
          "50289771295688276717133/1000000000000000000000000"
        ],
        "cold_residual_ratio": [
          "12563476219157618384263/250000000000000000000000",
          "50289771295688276717133/1000000000000000000000000"
        ],
        "trace_ratio_square": [
          "135883852925456266773/1000000000000000000000000",
          "27186512470375265379/200000000000000000000000"
        ],
        "beta": [
          "324614266344246787564437/1000000000000000000000000",
          "81153964018513195166659/250000000000000000000000"
        ],
        "epsilon": [
          "117554898019595803295741/1000000000000000000000000",
          "58790648032163402413431/500000000000000000000000"
        ],
        "z": [
          "475300225585019976354081/1000000000000000000000000",
          "1485836945469424938297/3125000000000000000000"
        ],
        "crossing_norm": [
          "551492325730221971167189/200000000000000000000000",
          "551518389493860747416613/200000000000000000000000"
        ],
        "gap": [
          "33027619254916295995143/1000000000000000000000000",
          "6605523850983259199029/200000000000000000000000"
        ],
        "direct_gain": [
          "62782157130852246377459/1000000000000000000000000",
          "7847769641356530797183/125000000000000000000000"
        ],
        "completion_gain": [
          "69904058503221164940699/1000000000000000000000000",
          "6990629865090189741957/100000000000000000000000"
        ],
        "residual_coercivity": [
          "994591736422855991051457/1000000000000000000000000",
          "994593663786470050981829/1000000000000000000000000"
        ]
      },
      {
        "cap": "21/10",
        "gain": "69269/1000000",
        "joint_residual_ratio": [
          "20101561950652189414821/200000000000000000000000",
          "50289771295688276717133/500000000000000000000000"
        ],
        "cold_residual_ratio": [
          "20101561950652189414821/200000000000000000000000",
          "50289771295688276717133/500000000000000000000000"
        ],
        "trace_ratio_square": [
          "271749236078958915039/1000000000000000000000000",
          "54369330981056172127/200000000000000000000000"
        ],
        "beta": [
          "64238571751299133113859/200000000000000000000000",
          "80298765591587709557383/250000000000000000000000"
        ],
        "epsilon": [
          "118856833547746041906459/1000000000000000000000000",
          "118883821677287217138461/1000000000000000000000000"
        ],
        "z": [
          "238490809537843996599593/500000000000000000000000",
          "477150121201517682121133/1000000000000000000000000"
        ],
        "crossing_norm": [
          "671837802170645755019463/250000000000000000000000",
          "1343761499180985158013793/500000000000000000000000"
        ],
        "gap": [
          "32776839120398030845489/1000000000000000000000000",
          "32776839120398030845491/1000000000000000000000000"
        ],
        "direct_gain": [
          "59177407316889766409597/1000000000000000000000000",
          "59177407316889766409601/1000000000000000000000000"
        ],
        "completion_gain": [
          "69269247045001738704303/1000000000000000000000000",
          "34635768641555128757737/500000000000000000000000"
        ],
        "residual_coercivity": [
          "994591736422855991051457/1000000000000000000000000",
          "994593663786470050981829/1000000000000000000000000"
        ]
      },
      {
        "cap": "11/5",
        "gain": "68353/1000000",
        "joint_residual_ratio": [
          "201015619506521894148951/1000000000000000000000000",
          "50289771295688276717133/250000000000000000000000"
        ],
        "cold_residual_ratio": [
          "201015619506521894148951/1000000000000000000000000",
          "50289771295688276717133/250000000000000000000000"
        ],
        "trace_ratio_square": [
          "543424608130882417709/1000000000000000000000000",
          "543619445672100764679/1000000000000000000000000"
        ],
        "beta": [
          "158173814818870315031607/500000000000000000000000",
          "158175351889143370461931/500000000000000000000000"
        ],
        "epsilon": [
          "120750693149328847504719/1000000000000000000000000",
          "30194637940777439429101/250000000000000000000000"
        ],
        "z": [
          "479404009456672658221207/1000000000000000000000000",
          "479573824027970703656849/1000000000000000000000000"
        ],
        "crossing_norm": [
          "2585347825087336680583463/1000000000000000000000000",
          "2585580565510665869324797/1000000000000000000000000"
        ],
        "gap": [
          "32417446894347041629211/1000000000000000000000000",
          "32417446894347041629213/1000000000000000000000000"
        ],
        "direct_gain": [
          "2708487160677774906309/50000000000000000000000",
          "6771217901694437265773/125000000000000000000000"
        ],
        "completion_gain": [
          "34176649476633168159219/500000000000000000000000",
          "34177832345038920364783/500000000000000000000000"
        ],
        "residual_coercivity": [
          "994591736422855991051457/1000000000000000000000000",
          "994593663786470050981829/1000000000000000000000000"
        ]
      }
    ],
    "all_complex_psd_ranks": true,
    "all_warm_energies": true,
    "interpretation": "whole-rectangle sufficient bounds for the same physical energy and residual; no state attainment asserted"
  },
  "source_read_audit": {
    "versioned_read_checks": [
      {
        "repository": "/Users/macstudio/omega/trureturing-source-theories",
        "pin": "a8c53038192a22997cc00fc18f41615553358ccb",
        "path": "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md",
        "bytes": 304582,
        "sha256": "63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6",
        "working_file_equal_to_pin": true
      },
      {
        "repository": "/Users/macstudio/omega/trureturing-source-theories",
        "pin": "a8c53038192a22997cc00fc18f41615553358ccb",
        "path": "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md",
        "bytes": 196420,
        "sha256": "8aedff959bbee8831d5d6244d22fcca65750cbd3b90408926965524f8081e6f5",
        "working_file_equal_to_pin": true
      },
      {
        "repository": "/Users/macstudio/omega/trureturing-source-theories",
        "pin": "a8c53038192a22997cc00fc18f41615553358ccb",
        "path": "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION.md",
        "bytes": 216616,
        "sha256": "452aa57493332fc16156d0a9977de0062a650798f1605b1f26a633f414db998d",
        "working_file_equal_to_pin": true
      }
    ],
    "inherited_source_read_audit": {
      "versioned_read_checks": [
        {
          "repository": "/Users/macstudio/omega/trureturing-source-theories",
          "pin": "6c765e0b69787d4144d0c37b71a4c2d802f8f917",
          "path": "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md",
          "bytes": 304582,
          "sha256": "63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6",
          "working_file_equal_to_pin": true
        },
        {
          "repository": "/Users/macstudio/omega/trureturing-source-theories",
          "pin": "6c765e0b69787d4144d0c37b71a4c2d802f8f917",
          "path": "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md",
          "bytes": 196420,
          "sha256": "8aedff959bbee8831d5d6244d22fcca65750cbd3b90408926965524f8081e6f5",
          "working_file_equal_to_pin": true
        }
      ],
      "predecessor_artifacts": {
        "../next-wu-explicit-cold-warm-deficit-20261204/proof.txt": "a72a7b448fbb98f1561790345a467e2ba3e9573279014604266cbf11c3a2d341",
        "../next-wu-explicit-cold-warm-deficit-20261204/replay.py": "c3a577dd35fb5b4d825036b86a927ca5761cd7af284fb38c8bc32aad9600322e",
        "../next-wu-explicit-cold-warm-deficit-20261204/receipt.json": "d8381d931e4784328e83b31800fab71881c7ceac7298d48a66d08bba3f5f32db"
      },
      "inherited_source_read_audit": {
        "versioned_read_checks": [
          {
            "repository": "/Users/macstudio/omega/trureturing-source-theories",
            "pin": "48ffab4addfefa3f160ee6b6b9448a857b72efcd",
            "path": "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md",
            "bytes": 304582,
            "sha256": "63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6",
            "working_file_equal_to_pin": true
          },
          {
            "repository": "/Users/macstudio/omega/trureturing-source-theories",
            "pin": "48ffab4addfefa3f160ee6b6b9448a857b72efcd",
            "path": "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md",
            "bytes": 130406,
            "sha256": "cecc4f68ee933eca57a6402a8b881800ca19395c278f99fe287170beb05beccb",
            "working_file_equal_to_pin": true
          },
          {
            "repository": "/Users/macstudio/omega/trureturing",
            "pin": "215ec50cd34bbfafe3a88b03651ff473afb5e2ad",
            "path": "D5/S3/Quantum/Semigroups/TwistedTwoModeOUComparison.lean",
            "bytes": 6232,
            "sha256": "c4666606e3304a2a1009214ef36ee7ae5efddeae417b92a5e75f954ab7a9422b",
            "working_file_equal_to_pin": true
          }
        ],
        "artifact_sha256": {
          "../next-wu-cold-warm-lower-fibers-20261204/proof.txt": "64bff000199398577ba05d0c587b367fd2f6f673417923d100e5a365502de12f",
          "../next-wu-cold-warm-lower-fibers-20261204/replay.py": "7c0302f7993127fdbbbc1a40b480a71516bc52129fef705a3ee145a900499e9c",
          "../next-wu-cold-warm-lower-fibers-20261204/receipt.json": "569e0571ab83de2d5fdf6e4a442993b340cc953ce3e0841e00e00ad66a7b6da4",
          "../next-wu-cold-warm-combined-fibers-20261204/proof.txt": "6ae7d67f2dbf4526df6824e8683c5bd467af4f82dc01a0ba9cbfa9c42f5ce9d8",
          "../next-wu-cold-warm-combined-fibers-20261204/replay.py": "36acc97ce4b86c97627f23894b96411e5ff7720d8f87da5c8c8c72a57bf44356",
          "../next-wu-cold-warm-combined-fibers-20261204/receipt.json": "2c685c19c6823771d91375069711b923d9bddeb44e1f917267802d5156aade93",
          "../next-wu-conditional-power-ancilla-obstruction-20261203/audit/wu-v1-Arakiv2_copy.tex": "c7b5362c6e6fa7ade9cb1364acbfca9a14ddcb8e0eaddafbe18c77647406d80c"
        },
        "paper": {
          "author": "Jinsong Wu",
          "title": "Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups",
          "version": "arXiv:2610.33686v1",
          "url": "https://arxiv.org/html/2610.33686v1#S3.E54",
          "checked_tex_labels": [
            "qubit:entropy",
            "qubit:energy",
            "qubit:main-theorem",
            "spin:relations",
            "spin:state",
            "spin:Sblocks",
            "spin:factor",
            "con:hyper",
            "same:spin-lsi",
            "same:alpha"
          ],
          "scope": "Cubic exponent s=3, cap beta=12 log 2, two CAR signs -1, root odds 2 and 16; not the deformation q in the paper title. The finite signed-spin LSI is a sufficient condition for Conjecture 3.14, not the full conjecture."
        }
      }
    }
  },
  "cpu_seconds_hard_limit": 30,
  "elapsed_seconds_display_only": 0.030561915948055685,
  "maximum_resident_set_size_platform_units": 37486592,
  "resource_platform": "darwin",
  "python_version": "3.12.13",
  "arithmetic": "integer/rational outward intervals and exact polynomial identity; no floating mathematical decisions",
  "lower_occupation_claim_below_29_over_500": false,
  "replay_sha256": "8bb05fdb4de9782d0636d97fb7e0420fff9688bfd2866df6ce836b8d6ad52d89"
}
```

### 72.14. Independent supplement replay and matching receipt

`coupling-independent-receipt.json`: 1,809 bytes; SHA-256 `f41a479682a3b656d33f4dd325004476b0defe5dfd650dec7a50e3f05ce794dd`.

```json
{
  "status": "PASS",
  "review_role": "publication editor, independent of author; assigned independent audit checked square-completion proof but did not rerun this supplement",
  "analytic_review": "../independent/audit.txt",
  "analytic_review_sha256": "6a38c4f512ee6a3ecd071247a65afaf67816bd8547ff493176978a2062f02366",
  "command": "python3.12 -B ../coupling-replay.py",
  "exact_supplement_runs": 1,
  "single_process": true,
  "exit_code": 0,
  "source_sha256": "8bb05fdb4de9782d0636d97fb7e0420fff9688bfd2866df6ce836b8d6ad52d89",
  "full_replay_sha256": "30e74798cd39f942a8fea566a4b5a21e8a47acbaa0ece018ded774b4215b35f3",
  "supplied_receipt_sha256": "488023218d804e4e126ba56447a0868da187f55e9caacbdba8c8a97619a30cf6",
  "fresh_full_stdout_sha256": "b9087a31d23b26caad26097fa0895e48549ca73804cd8d535bced920652a2b30",
  "total_top_level_fields": 17,
  "excluded_observational_fields": [
    "elapsed_seconds_display_only",
    "maximum_resident_set_size_platform_units",
    "python_version",
    "resource_platform"
  ],
  "compared_nonobservational_fields": 13,
  "compared_nonobservational_scalar_leaves": 238,
  "all_nonobservational_fields_equal": true,
  "canonical_nonobservational_sha256": "d054f306ef0c5997d42ad0d2a7df2c02ad5570a9f5b5efbd6d29a3e05505d89d",
  "observations": {
    "supplied": {
      "elapsed_seconds_display_only": 0.030561915948055685,
      "maximum_resident_set_size_platform_units": 37486592,
      "python_version": "3.12.13",
      "resource_platform": "darwin"
    },
    "fresh": {
      "elapsed_seconds_display_only": 0.0303144589997828,
      "maximum_resident_set_size_platform_units": 36372480,
      "python_version": "3.12.13",
      "resource_platform": "darwin"
    }
  },
  "whole_rectangle_gain": "69269/1000000",
  "no_lower_occupation_certificate": true
}
```

### 72.15. Source integrity and retained evidence

The author seal and all embedded artifact bytes were checked against the supplied files. The publication editor independently checked the exact count sums, binary-forest identity, method areas, volume, strict-margin ordering, derivative positivity, main source hash and the assigned audit's canonical receipt digest. The independently checked supplement remains a separate all-energy witness rather than a new occupation cover. The earlier three manuscript volumes retain their pinned bytes, including all 216,616 bytes of §§70–71. Historical local paths in the preserved artifacts are source provenance, not required replay inputs.

| Essential artifact | SHA-256 |
| --- | --- |
| author proof | `6426b101ae4b78f3e07444b9b921c9a7ea43e5a782e24183507f3392cd1e24f7` |
| full replay | `30e74798cd39f942a8fea566a4b5a21e8a47acbaa0ece018ded774b4215b35f3` |
| original full receipt | `7377cf83e0803ca7fe4e95baa2b8880558b687c70a72ba323386037188334bd9` |
| Assigned independent analytic audit | `6a38c4f512ee6a3ecd071247a65afaf67816bd8547ff493176978a2062f02366` |
| Assigned independent replay receipt | `02a95fb91aee8d6f9892bd977e91a6b420fd3bcfa7cd6252bbb606b5d325044a` |
| 72.12. Complete runnable supplement | `8bb05fdb4de9782d0636d97fb7e0420fff9688bfd2866df6ce836b8d6ad52d89` |
| 72.13. Complete original supplement receipt | `488023218d804e4e126ba56447a0868da187f55e9caacbdba8c8a97619a30cf6` |
| 72.14. Independent supplement replay and matching receipt | `f41a479682a3b656d33f4dd325004476b0defe5dfd650dec7a50e3f05ce794dd` |

The completed below-.055 exploration source and progress are retained in the persistent research workspace for continuation of the same problem. They are excluded from the theorem and arithmetic admission record. No main-repository or Lean writes are part of this source publication.

## 追加锚（本行以下为增补区）
## 73. Completed-square transfer below .0580 for the physical signed cubic problem

This appendix extends the closed occupation interval of §72 from $[29/500,271/4000]$ to $[57/1000,271/4000]$, at the same strict deficit margin. The new slab is $[57/1000,29/500]$. It uses the completed-square estimate independently checked in §§72.11–72.14 in a completed occupation certificate. The stronger actual-diagonal-norm estimate in §73.5 is a separate physical supplement. Existing sections and their historical verification statements retain their original meaning.

### 73.1. Complex all-rank physical statement

Use ordinary trace and the warm-first basis $00,01,10,11$. As in §72.1, set

$$
e=|0\rangle\langle1|,\qquad Z=\operatorname{diag}(1,-1),\qquad
J_w=e\otimes I,\qquad J_c=Z\otimes e,
$$

$$
d_t=\frac{\operatorname{diag}(1,t^3)}{1+t^3},\qquad
D=d_2\otimes d_{16},\qquad \gamma_t=\frac9{4(1+t^3)},\qquad
\alpha=\frac{255}{1456\log2},\qquad\theta=\frac{71}{156}.
$$

For a complex trace-one PSD $\rho\in M_4(\mathbb C)$, put

$$
\begin{aligned}
E_t(\rho;J)&=\gamma_t\bigl[\operatorname{Tr}\rho(t^3JJ^*+J^*J)
-t^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^*)
-t\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^*)\bigr],\\
E&=E_2(\rho;J_w),\\
\Delta(\rho)&=E+E_{16}(\rho;J_c)-\alpha D_{\rm rel}(\rho\Vert D),\\
\sigma&=\operatorname{Tr}_w\rho,\qquad q=\sigma_{00}.
\end{aligned}
$$

The parameter $q$ here is physical cold-empty occupation, distinct from Wu's deformation parameter. The physical cold jump retains the literal entries $J_c[0,1]=1$, $J_c[2,3]=-1$.

**Theorem 73.1 (New and combined closed occupation intervals).** Relative to the inherited physical decomposition, sharp qubit, recovery, signed cold and large-marginal inputs specified in §72 and the preceding volumes, every complex trace-one PSD $\rho$ satisfies

$$
\frac{57}{1000}\le q\le\frac{29}{500}
\quad\Longrightarrow\quad
\Delta(\rho)>\frac1{10000000}.
$$

Both endpoints are included. The quantifiers include every warm occupation and warm energy, complex phase and eigenframe, spectral multiplicity and PSD rank $1,2,3,4$. Together with Theorem 72.1 and its antecedents, the same strict inequality holds on the closed union

$$
q\in\left[\frac{57}{1000},\frac{271}{4000}\right].
$$

For nonzero PSD $X$, the inherited substitution $Y=D^{1/6}XD^{1/6}$, $T=\operatorname{Tr}Y^3>0$, $\rho=Y^3/T$ identifies the homogeneous cubic deficit with $T\Delta(\rho)$, giving strict margin $T/10000000$ on this union. The Gibbs equality occupation $1/4097$ lies outside it.

Proof. The common-state warm estimate in §73.2 feeds the inherited signed cold/recovery floor. The closed rational cover, endpoint branches and complementary energy and marginal bounds in §§73.3–73.4 cover every state in the stated scope. The complete author proof is preserved as [proof.txt](../../wu-0580-continuation-20261204/proof.txt); the runnable arithmetic and the independent acceptance evidence are linked in §73.6.

### 73.2. Common-state completion used by the occupation replay

In a rare-first cold marginal eigenbasis write

$$
S=\sqrt\rho=\begin{pmatrix}A&C\\C^*&B\end{pmatrix},\quad
s=\lambda_{\min}(\sigma),\quad u=\|C\|_{\rm HS}^2,\quad
\eta=s-u,\quad B_0=1-s-u.
$$

Positivity gives $u\le s(1-s)$; for $s>0$ put $v=u/[s(1-s)]\in[0,1]$. All unmarked norms below are Hilbert–Schmidt norms. With $L=\operatorname{diag}(1,\sqrt8)/3$, define

$$
\begin{aligned}
a&=\operatorname{Tr}(LA),&t&=\operatorname{Tr}(LB),&c&=\operatorname{Tr}(LC),\\
X&=A-aL,&F&=B-tL,&C_0&=C-cL,&r&=\|X\|^2+\|F\|^2.
\end{aligned}
$$

Lemma 72.2 gives, for this same state,

$$
p=r+2u-2|c|^2,\qquad (a+t)c=-\operatorname{Tr}((X+F)C_0),\qquad
|c|^2\le\frac{2ru}{B_0+r},\qquad E\ge p\ge2u+d r,
\quad d=1-\frac{4u}{B_0}.
$$

Indeed complex bilinear trace Cauchy–Schwarz gives $[(a+t)^2+2r]|c|^2\le2ru$, and its denominator is at least $B_0+r$. On $s\le23/1000$, $B_0-4u\ge1-6s\ge431/500>0$. No eigenvalue of $\rho$ is inverted.

In the branch $E\le ku$, put $R_k=(k-2)u/d$. Retain the three finite updates of §72.3:

$$
\begin{aligned}
w_0&=ku,&T_0&=\sqrt{B_0-w_0},&\delta_0&=\sqrt\eta+\sqrt{w_0}+1-T_0,\\
w_{j+1}&=\min\{w_j,(k-2+2\delta_j^2)u\},\\
T_{j+1}&=\sqrt{B_0-w_{j+1}},\\
\delta_{j+1}&=\min\{\delta_j,(\sqrt\eta+\sqrt{w_{j+1}})/T_{j+1}\},\quad j=0,1,2.
\end{aligned}
$$

Set $w=\min(w_3,R_k)$, $\beta=\sqrt{B_0-w}/3-\sqrt w$,

$$
\chi=\min\left\{\delta_3^2,\frac{2R_k}{B_0+R_k}\right\},\qquad
\epsilon=\min\left\{\frac{\sqrt u}{\beta-\sqrt\eta},\frac{\sqrt s}{\beta}\right\}.
$$

Every admitted use checks $ku\le1/3$, $\beta>\sqrt\eta$, $\epsilon<1/2$ and all root and reciprocal domains on the whole rectangle. These are finite inductive estimates, with no assumed limiting fixed point. The inherited min–max/Sylvester argument gives $\|P-Q\|_{\rm op}\le\epsilon$, where $Q$ projects on the dominant cold coordinate and $P$ on the high spectral pair of $S$. Repeated high eigenvalues and zero low eigenvalues are permitted.

Put $D_w=\sqrt8 S J_w-J_wS$ and $\mathcal O_WH=WH(I-W)+(I-W)HW$. Define

$$
\begin{aligned}
A_{\rm cross}&=\sqrt{1-4\epsilon^2}\sqrt{9(1-\chi)},\\
z&=\sqrt2(\sqrt\eta/\beta)^{1/3}<1,\\
f(z)&=\frac{(1-z)^2(1+4z+z^2)}{9(1+z+z^2)^2},\qquad\kappa=f(z)/4.
\end{aligned}
$$

**Lemma 73.2 (Completed-square warm estimate).** Under these checked domains and $u>0$, the same directed physical energy satisfies

$$
\frac{E-2u}{u}\ge d x^2+\kappa(A_{\rm cross}-6\epsilon x)_+^2
\ge\frac{\kappa A_{\rm cross}^2d}{d+36\kappa\epsilon^2},
\qquad x=\sqrt{r/u}.
$$

Thus any nonnegative certified $g_k\le\min\{k-2,\kappa A_{\rm cross}^2d/(d+36\kappa\epsilon^2)\}$ proves $E\ge(2+g_k)u$ at every warm energy.

Proof. The Hermitian warm map $\mathcal D(H)=\sqrt8 He-eH$ obeys $\mathcal D(L)=0$ and $\|\mathcal D(H)\|^2\le9\|H\|^2$. The exact complex off-block identity is

$$
\|\mathcal O_QD_w\|^2
=9u+9(|C_{00}|^2+|C_{11}|^2)-18|c|^2
\ge9(u-|c|^2).
$$

Consequently $\|(I-\mathcal O_Q)D_w\|^2\le9r$, and the orthogonal-crossing lemma gives $\|\mathcal O_PD_w\|/\sqrt u\ge(A_{\rm cross}-6\epsilon\sqrt{r/u})_+$. The inherited directed cubic ratio, in both crossing directions, gives the single inequality

$$
E\ge\frac29\|D_w\|^2+\kappa\|\mathcal O_PD_w\|^2
\ge p+\kappa\|\mathcal O_PD_w\|^2.
$$

Combining its terms with $p\ge2u+d r$ proves the first assertion. For $A,b,x\ge0$, $A\le(A-bx)_++bx$; weighted Cauchy–Schwarz gives $d x^2+\kappa(A-bx)_+^2\ge\kappa A^2d/(d+\kappa b^2)$, including the region where the positive part vanishes. Take $b=6\epsilon$. These are terms of one physical energy inequality. For $E>ku$, the cap $g_k\le k-2$ supplies the all-energy conclusion.

The occupation executable retains exactly the three completed-square functions of §72.12. It maximizes the gains over $k=41/20,21/10,11/5$, the direct gain and the inherited variable gain; it never adds gains. New gains are rounded down to multiples of $10^{-6}$. Its implementation additionally requires a positive direct crossing enclosure before admitting a cap; failure contributes no new gain. On the whole closed witness rectangle of §73.5, the recovered rounded gain improves from $55047/10^6$ to $69269/10^6$. The mathematical change from the §72 occupation run is the use of this recovered completion in a finished certificate.

### 73.3. Signed cold floor and complete physical coverage

Retain §72.4's physical decomposition and its universal sufficient floor

$$
\Delta\ge C(s,q)+\theta E+\alpha\{h(s)-H_s(u)+R_{\rm rec}(s,v)\},\qquad
H_s(u)=s h(u/s)+(1-s)h(u/(1-s)),
$$

with supported entropy endpoints. Recovery uses the maximum of the original, full squared-Hellinger and Bernoulli-KL bounds for this same state; the Hellinger convention has no factor $1/2$. The exact signed cold formula retains the directed weights $256,16$ and the physical $Z$ sign. In an energy-ratio bin $[k_a,k_b]$, its three-update residual for $k_b$ enters only the spectral/residual bounds; the positive warm term is still the total $\theta k_a u$, counted once.

Before evaluating at $q=57/1000$, the executable checks the derivative of the same sufficient expression on the entire closed $q$ slab. At capped-norm crossings it includes the convex hull with zero. Local Lipschitz continuity then proves the required monotonicity; no physical state is differentiated. Domain or derivative failures trigger another valid bound or subdivision.

Every positive-$u$ tile covers adjacent closed energy bins from $2+g$ to $4$, and the unbounded $E\ge4u$ tail. Each strip checks adjacent $v$ intervals from $0$ to $1$, and the strips check adjacent $s$ intervals from $0$ to $23/1000$. Area, volume and binary-forest identities supplement these explicit adjacency checks.

Only the inherited Theorem 65.2 sectors $s\in[1/1250,3/2500]$, $v\in[19/20,1]$ and $s\in[3/2500,1/500]$, $v\in[49/50,1]$ are consumed, with strict margins $1/50000$ and $1/100000$, respectively. Their common $q$ interval $[1/25,17/250]$ contains the new slab. The extra sector requiring $q\ge8/125$ is excluded.

For $s\le23/1000$, $E>1/3$, the bound $\Delta>\theta/3-\alpha h(s)$ exceeds the admitted floor. For $s\ge23/1000$, the inherited 4,071-cell Theorem 45.2 gives $\Delta>72/512125$. These sectors and the large-$s$ computation were inherited, without a new execution here. At $s=0$, positivity forces $u=K=0$ and the first raw strip includes the endpoint. At $u=0$, the universal floor applies without division by $u$. A cold eigenbasis is a coordinate choice and preserves the signed physical jump. These branches cover all ranks and warm energies claimed in Theorem 73.1.

### 73.4. Sealed computation and actual independent acceptance

The author-sealed fresh run exited $0$ with `PASS`, accepting 2,465 of 4,923 tested $s$ cells and 36,273 of 50,361 tested $v$ tiles. It checked 72,197 finite energy bins, including 32,310 signed cold bins, with no discarded partial $v$ covers. Method counts are: tilted dual 441; variable warm 13,700; joint energy 20,212; inherited cold sector 1: 1,024; inherited cold sector 2: 896. The exact $sv$ area is $23/1000$ and $sqv$ volume is $23/1000000$.

The stored rigorous minimum is

$$
\frac{110039113650011679}{1000000000000000000000000}
>\frac{11}{100000000}>\frac1{10000000}.
$$

The least stored used signed cold $q$-derivative lower enclosure is $893988886053552927137/250000000000000000000000>0$. These are sufficient floors, without a claim of physical attainment or identification of an optimizer.

The independent reviewer actually ran `python3.12 -B validate-partition.py` on the accepted partition, exited $0$ and obtained `PASS`. This freshly reevaluated every admitted rectangle and its energy cover using the original outer 16-term and embedded 24-term Fraction logarithms. It did not trust saved floors or resume a prior acceptance. Its fresh minimum is

$$
\frac{110039113650010823}{1000000000000000000000000}
>\frac{11}{100000000}>\frac1{10000000}.
$$

The slightly different minima come from distinct rigorous logarithm enclosures. Every non-observational validator field agrees with the author validation. The independent [audit](../../wu-0580-continuation-20261204/independent/audit.txt), [replay receipt](../../wu-0580-continuation-20261204/independent/replay-receipt.json) and [checks receipt](../../wu-0580-continuation-20261204/independent/checks-receipt.json) record mathematical approval, source comparisons, closed-cover checks and the separate diagonal witness.

| Sealed object | SHA-256 |
| --- | --- |
| Exact accepted journal bytes, 9,444,831 bytes | `502440d40ff5970654ca2bdd0b9989b1bdb105d42f23c0aaa08fade60509089d` |
| Stored new-arithmetic partition digest | `c8b14b8066f93f704c3631da3562af9f0b31b38ddbb588e0862daed4790a02f1` |
| Fresh original-arithmetic partition digest | `81e8d6d3059d79b117fc603371cc50abb4c6da4e18329c55f5389af6d44c8669` |
| Terminal journal chain | `616b628de3558a2b6b82c0c2494b1dc90acda615df71cea36b7d95c45fcc8fed` |

The byte digest, row/partition digests and chain are different objects. The [author seal](../../wu-0580-continuation-20261204/seal.json) records all twelve original artifact byte counts and hashes, exact endpoints, strict margin and execution boundaries. Its SHA-256 is `67858f9c39d1193b8876ee7fa05df3f14eeb3f98ca13085f592322fa38f5f391`. Author-stage statements of no independent review remain unchanged in preserved artifacts; the subsequent independent audit supplies that review.

### 73.5. Separate actual-diagonal-norm supplement

**Proposition 73.3 (Completion retaining the actual diagonal norm).** Under the checked domains of §73.2, let $V=\|(I-\mathcal O_Q)D_w\|^2$. Then

$$
V\ge\frac92 r,\qquad
\frac{E-2u}{u}\ge\frac{\kappa A_{\rm cross}^2d}{d+18\kappa\epsilon^2}\quad(u>0).
$$

Capping a certified gain by $k-2$ again gives an all-energy inequality. It needs no separate positive direct-crossing assumption.

Proof. For Hermitian $H=\left(\begin{smallmatrix}h&z_0\\\overline z_0&j\end{smallmatrix}\right)$ orthogonal to $L$, $h=-\sqrt8 j$ and

$$
\|\mathcal D(H)\|^2-\frac92\|H\|^2=\frac{81}{2}j^2\ge0.
$$

Apply this to $X,F$. The same-state trace bound gives $|c|^2\le2ru/B_0\le4Vu/(9B_0)$. Retaining $V$ in the single directed energy inequality yields

$$
\begin{aligned}
E&\ge\frac29(V+\|\mathcal O_QD_w\|^2)+\kappa\|\mathcal O_PD_w\|^2
\ge2u+\frac{2d}{9}V+\kappa\|\mathcal O_PD_w\|^2,\\
\frac{\|\mathcal O_PD_w\|}{\sqrt u}&\ge(A_{\rm cross}-2\epsilon\sqrt{V/u})_+.
\end{aligned}
$$

Use weighted Cauchy–Schwarz with $y=\sqrt{V/u}$ and coefficient $2d/9$. This proves the denominator $d+18\kappa\epsilon^2$ in place of $d+36\kappa\epsilon^2$, including a vanishing positive part. For positive $\kappa,A_{\rm cross},d,\epsilon$, the improvement is

$$
\frac{18\kappa^2A_{\rm cross}^2d\epsilon^2}
{(d+18\kappa\epsilon^2)(d+36\kappa\epsilon^2)}>0.
$$

The independent reviewer separately executed the exact [diagonal supplement](../../wu-0580-continuation-20261204/diagonal-supplement.py), after the partition worker exited, matching the [author witness receipt](../../wu-0580-continuation-20261204/diagonal-receipt.json). On the entire closed rectangle

$$
s\in\left[\frac{14999}{10000000},\frac{15001}{10000000}\right],\qquad
v\in\left[\frac{8999}{10000},\frac{9001}{10000}\right],
$$

at comparison cap $k=21/10$, the old rounded gain is $69269/1000000$ and the improved gain is $34707/500000$. Hence every state in that rectangle satisfies

$$
E\ge\frac{1034707}{500000}u
$$

at every warm energy, with the same complex all-rank scope. The unrounded pointwise improvement has the positive lower enclosure $72407470284632982261/500000000000000000000000$. This witness is separate from occupation-cover admission and asserts no further occupation interval.

### 73.6. Reproduction without a stored duplicate partition

The named reproducibility companion is `docs/develop/wu-0580-continuation-20261204/` relative to the publisher's repository root. It retains the exact original proof, seal, sources and receipts. Executables are [replay.py](../../wu-0580-continuation-20261204/replay.py), [fast_log.py](../../wu-0580-continuation-20261204/fast_log.py), [validate-partition.py](../../wu-0580-continuation-20261204/validate-partition.py) and [diagonal-supplement.py](../../wu-0580-continuation-20261204/diagonal-supplement.py). Original Fraction-log restoration reads [recovered-below-0550-replay.py](../../wu-0580-continuation-20261204/recovered-below-0550-replay.py); [recovery.json](../../wu-0580-continuation-20261204/recovery.json) supplies recorded provenance. The frozen [author replay receipt](../../wu-0580-continuation-20261204/receipt.json) and [author validation](../../wu-0580-continuation-20261204/validation.json) remain comparison inputs.

Run from the future publisher's repository root, using CPython 3.12 on a Unix platform supporting `resource.RLIMIT_CPU`:

```sh
python3.12 -B docs/develop/wu-0580-continuation-20261204/reproduce.py /path/to/new-wu-73-replay
```

The output directory must not exist. This packaging runner checks the frozen inputs, stages only the required runtime files there and executes, serially:

```sh
python3.12 -B replay.py --progress
python3.12 -B validate-partition.py
python3.12 -B diagonal-supplement.py
```

It captures stdout as fresh receipts, requires actual exit $0$ and `PASS`, compares all mathematical and source fields with the frozen receipts, and requires the regenerated journal's exact byte count, SHA-256 and chain to match §73.4. The original-Fraction validator then freshly reevaluates every accepted rectangle. The runner compares the supplemental witness with the independent checks receipt as well. This runner is publication packaging, without a claim of a new independent audit. It was prepared without a new research execution.

The independently validated partition is provided by exact regeneration from the preserved sources: only a journal matching the independently recorded byte digest is identified with that partition. The original independently checked journal remains in the persistent research workspace. A generated duplicate is omitted from the publication companion. A resume run alone is insufficient for fresh validation; the fresh route above uses no `--resume`. The sealed author run also exercised resume, recovering all 2,465 strips with unchanged journal bytes.

The faster log arithmetic is fully supplied. For $1\le x\le2$, $z=(x-1)/(x+1)\le1/3$,

$$
\log x=2\sum_{j=0}^{31}\frac{z^{2j+1}}{2j+1}+R,\qquad
0\le R\le\frac{2z^{65}}{65(1-z^2)}\le\frac9{260\,3^{65}}.
$$

At scale $10^{30}$, directed integer products bound each nonnegative odd power and term. Binary range reduction adds $k\log2$, reversing endpoints when $k<0$; $x=1$ is exact. This uniform proof establishes containment for every rational caller. The 46 reference diagnostics supplement it. Original baseline constants and root intervals remain unchanged, and the fresh acceptance validator restores the original 16/24-term Fraction logarithms rather than relying on the replacement.

CPython version and platform, elapsed time and peak RSS are observational replay fields; AST seals require the supported Python minor version. Working-directory-relative filenames are executable inputs. Absolute historical paths inside `SOURCE_AUDIT`, antecedent records and `recovery.json` are provenance strings for the numeric replay. The preserved [independent audit checker](../../wu-0580-continuation-20261204/independent/audit-check.py) additionally reads the original theory checkout and its exact pre-append bytes; it is an archival audit source, not the portable numeric entry point. Appending §73 changes that volume's hash, so a later provenance audit must supply the fixed pre-append snapshot rather than edit old receipts or equate an appended file with its predecessor.

### 73.7. Attribution, inherited scope and receipt provenance

The source problem is Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54), cubic exponent $3$, cap $12\log2$, Gibbs odds $8,4096$. Recovery retains the attribution in §72.5: Junge–Renner–Sutter–Wilde–Winter, arXiv:1509.07127v3, Theorem 2.1 and Remark 2.2; Sutter–Berta–Tomamichel, arXiv:1604.03023v3, Corollary 4.2. The new arguments are repository-derived; no literature novelty claim is made.

The inherited manuscript snapshot is `d57fc4b30997e6c7bf2462ad564a251114cc4817` in `the-omega-institute/trureturing-source-theories`, especially [§72](#72-combined-thermal-residual-coercivity-on-the-physical-signed-car-slab), [§§70–71](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION.md), the [signed-transfer volume](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md), and [Theorem 45.2 and the occupation-transfer inputs](WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md). The original §72 volume has 179,247 bytes and SHA-256 `c547aa71678ec5aac48ffffa369ac1d73ed1fcaf32120f02cb6c76fef352cf6b`. The publication preparation read the four exact Git objects at that SHA and matched all four byte counts and hashes in `recovery.json`. The independent reviewer had checked the supplied theory bytes against those recorded hashes and explicitly had not reauthenticated the commit mapping using Git; these are distinct verification boundaries.

The author SSHX flight was `6b12740453122cfc95228b13`; the assigned independent review flight was `6b12777b18831937fe40f86b`, verdict `APPROVE`. Its replay receipt SHA-256 is `8f927452570f1c6bd1ab14103ae84c8774c5b9e4cb0ab7d3e9ca6ee5a60a6563`; its checks receipt SHA-256 is `70d9469ab3739474b3f19008c7889d0ccf97f23564b7c2207578e6d6fdbc654a`. The validator's literal `review_role` string describes its author-session origin; the audit and separate checks receipt document the actual independent execution. This is an author/reviewer/editor handoff, without a claim of independent model-family consensus.

The old $[11/200,3/50]$ attempt exhausted 480 CPU seconds with no JSON `PASS`. Its exact source and [progress](../../wu-0580-continuation-20261204/recovered-below-0550-progress.txt) are preserved for provenance; none of its unrecorded strips is admitted as new coverage. All admitted strips were freshly computed and independently reevaluated. Neither the timeout nor its partial progress settles any additional occupation interval.

This is an analytic and exact-arithmetic physical two-mode result relative to the stated inherited inputs. It asserts neither arbitrary finite signed-spin coverage nor Wu's full hypercontractivity conjecture, and makes no Lean/kernel or official acceptance claim. The completed-square occupation cover and the separate diagonal-norm supplement establish exactly the intervals and inequalities stated above.

## 追加锚（本行以下为增补区）

## 74. Orthogonality and graph-angle transfer down to .0550 in the physical signed cubic problem

This appendix follows published §73 (source-theories PR #390), whose closed occupation union starts at $57/1000$. It proves the new closed slab $[11/200,57/1000]$ and hence extends that union to $[11/200,271/4000]$, preserving the strict deficit margin. The new ingredients are simultaneous bounds on the same complex dominant block and its high spectral subspace. They enter the signed cold estimate at exactly its proved parameter boundary. The completed-square warm gain remains the one used in §73; its separate actual-diagonal-norm supplement is not used here. Earlier sections and their historical verification statements retain their original meaning.

### 74.1. Physical statement, endpoints and homogeneous form

Use ordinary trace, the warm-first basis $00,01,10,11$, and

$$
e=|0\rangle\langle1|,\quad Z=\operatorname{diag}(1,-1),\quad
J_w=e\otimes I,\quad J_c=Z\otimes e,\quad
d_t=\frac{\operatorname{diag}(1,t^3)}{1+t^3},\quad D=d_2\otimes d_{16}.
$$

Put $\gamma_t=9/[4(1+t^3)]$, $\alpha=255/(1456\log2)$, $\theta=71/156$, and, for complex trace-one PSD $\rho\in M_4(\mathbb C)$, define

$$
\begin{aligned}
E_t(\rho;J)&=\gamma_t\bigl[\operatorname{Tr}\rho(t^3JJ^*+J^*J)
-t^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^*)
-t\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^*)\bigr],\\
E&=E_2(\rho;J_w),\qquad \sigma=\operatorname{Tr}_w\rho,\qquad q=\sigma_{00},\\
\Delta(\rho)&=E+E_{16}(\rho;J_c)-\alpha D_{\rm rel}(\rho\Vert D).
\end{aligned}
$$

Relative entropy uses natural logarithms and the supported value $0\log0=0$. The parameter $q$ is cold-empty occupation, distinct from Wu's deformation parameter. The physical jump has $J_c[0,1]=1$, $J_c[2,3]=-1$.

**Theorem 74.1 (Independently approved closed occupation extension).** Relative to the inherited physical decomposition, sharp qubit, recovery, signed cold, two all-energy-sector and large-marginal inputs specified below, every such $\rho$ satisfies

$$
\frac{11}{200}\le q\le\frac{57}{1000}
\quad\Longrightarrow\quad \Delta(\rho)>\frac1{10000000}.
$$

Both endpoints are included. Warm occupations and energies, complex phases and eigenframes, spectral multiplicities and PSD ranks $1,2,3,4$ are unrestricted. Combining this slab with Theorem 73.1 gives the same strict inequality on

$$
q\in\left[\frac{11}{200},\frac{271}{4000}\right].
$$

For nonzero PSD $X$, set $Y=D^{1/6}XD^{1/6}$, $T=\operatorname{Tr}Y^3>0$ and $\rho=Y^3/T$. The inherited homogeneous identification gives deficit $T\Delta(\rho)>T/10000000$ whenever this normalized state's occupation belongs to the union. The Gibbs equality occupation $1/4097$ is outside the union.

Proof. The common-state residual and warm estimate in §74.2, the matrix bounds in §§74.3–74.4 and their signed substitution in §74.5 give the floors used by the complete cover in §74.6. Section 74.7 records the exact whole-cover acceptance and its independent original-arithmetic validation. These exhaust every state quantified above. The [author proof](../../wu-0550-sharp-20261204/proof.txt), [analytic sharpening](../../wu-0550-sharp-20261204/sharpening.txt) and [independent audit](../../wu-0550-sharp-20261204/independent/audit.txt) are retained with their original bytes.

### 74.2. The common-state residual and the inherited warm gain

In a rare-first cold marginal eigenbasis write

$$
S=\sqrt\rho=\begin{pmatrix}A&C\\C^*&B\end{pmatrix},\quad
s=\lambda_{\min}(\sigma),\quad u=\|C\|_{\rm HS}^2,\quad
\eta=s-u,\quad B_0=1-s-u.
$$

The principal blocks $A,B$ are PSD, $\operatorname{Tr}A^2=\eta$, $\operatorname{Tr}B^2=B_0$, and positivity gives $0\le u\le s(1-s)$. For $s>0$ put $v=u/[s(1-s)]\in[0,1]$. All unmarked norms in this subsection are Hilbert–Schmidt norms. With $L=\operatorname{diag}(1,\sqrt8)/3$, put

$$
a=\operatorname{Tr}(LA),\quad t=\operatorname{Tr}(LB),\quad c=\operatorname{Tr}(LC),\quad
X=A-aL,\quad F=B-tL,\quad C_0=C-cL,\quad r=\|X\|^2+\|F\|^2.
$$

The exact projection and marginal identities of Lemma 72.2 are

$$
p=r+2u-2|c|^2,\qquad t^2=B_0-\|F\|^2,\qquad
(a+t)c=-\operatorname{Tr}((X+F)C_0),\qquad \|C_0\|^2=u-|c|^2.
$$

The trace is bilinear in the last identity; complex Hilbert–Schmidt Cauchy–Schwarz still gives

$$
[(a+t)^2+2r]|c|^2\le2ru,\qquad (a+t)^2+2r\ge B_0+r,
$$

because $a,t\ge0$ and $t^2=B_0-\|F\|^2$. Consequently

$$
|c|^2\le\frac{2ru}{B_0+r},\qquad
E\ge p\ge2u+d_0r,\qquad d_0=1-\frac{4u}{B_0}.
$$

On $s\le23/1000$, $B_0-4u=1-s-5u\ge1-6s\ge431/500>0$. In a cap branch $E\le ku$, $k\ge2$, therefore $r\le R_k=(k-2)u/d_0$. Independently retain the three finite thermal updates of §73.2:

$$
\begin{aligned}
w_0&=ku,\quad T_0=\sqrt{B_0-w_0},\quad
\delta_0=\sqrt\eta+\sqrt{w_0}+1-T_0,\\
w_{j+1}&=\min\{w_j,(k-2+2\delta_j^2)u\},\quad T_{j+1}=\sqrt{B_0-w_{j+1}},\\
\delta_{j+1}&=\min\{\delta_j,(\sqrt\eta+\sqrt{w_{j+1}})/T_{j+1}\},\qquad j=0,1,2.
\end{aligned}
$$

Their checked induction gives $\|F\|^2\le w_3$. Thus $w=\min\{w_3,R_k\}$ bounds this same actual residual. No assertion $E\le w$ is made.

The warm executable retains the conservative parameters $\beta_w=\sqrt{B_0-w}/3-\sqrt w$, $\epsilon_w=\min\{\sqrt u/(\beta_w-\sqrt\eta),\sqrt s/\beta_w\}$ and $\chi=\min\{\delta_3^2,2R_k/(B_0+R_k)\}$ from §73.2. Put

$$
A_{\rm cross}^2=9(1-4\epsilon_w^2)(1-\chi),\quad
z=\sqrt2(\sqrt\eta/\beta_w)^{1/3},\quad
\kappa_w=\frac{(1-z)^2(1+4z+z^2)}{36(1+z+z^2)^2}.
$$

Every use checks the whole-domain conditions $ku\le1/3$, $\beta_w>\sqrt\eta$, $\epsilon_w<1/2$, $z<1$ and all radicals and reciprocals. For $D_w=\sqrt8SJ_w-J_wS$ and $\mathcal O_WH=WH(I-W)+(I-W)HW$, orthogonal complex Hilbert–Schmidt projections give

$$
\|(I-\mathcal O_Q)D_w\|^2\le9r,\quad
\|\mathcal O_QD_w\|^2\ge9(u-|c|^2),\quad
\frac{\|\mathcal O_PD_w\|}{\sqrt u}\ge(A_{\rm cross}-6\epsilon_w\sqrt{r/u})_+.
$$

The directed cubic ratio supplies one energy inequality $E\ge p+\kappa_w\|\mathcal O_PD_w\|^2$. Its terms imply, with $x=\sqrt{r/u}$,

$$
\frac{E-2u}{u}\ge d_0x^2+\kappa_w(A_{\rm cross}-6\epsilon_wx)_+^2
\ge\frac{\kappa_w A_{\rm cross}^2d_0}{d_0+36\kappa_w\epsilon_w^2}.
$$

The last step follows from $A\le(A-bx)_++bx$ and weighted Cauchy–Schwarz, including a zero positive part. Capping a certified gain by $k-2$ handles the complementary branch $E>ku$. The executable takes maxima over the certified gains for $k=41/20,21/10,11/5$ and the applicable inherited gains, rounding new gains down to $10^{-6}$. It obtains an all-energy lower bound $E\ge(2+g_*)u$. These bounds come from a single physical energy; separate lower bounds are never added. The warm functions are unchanged. The sharper matrix parameters below are used in the cold runtime formula.

### 74.3. Orthogonality improves the dominant-block floor and trace bound

**Lemma 74.2 (Simultaneous complex dominant-block bounds).** Suppose $B=tL+F\succeq0$, $t\ge0$, $F=F^*$, $\operatorname{Tr}(LF)=0$, $\operatorname{Tr}B^2=B_0$ and $\|F\|_{\rm HS}^2\le w\le B_0$. Define $\tau_0=\operatorname{Tr}L=(1+\sqrt8)/3$. Then

$$
B\succeq\beta I,\qquad \beta=\frac{\sqrt{B_0-w}-\sqrt8\sqrt w}{3},\qquad
\operatorname{Tr}B\le\tau=\tau_0\sqrt{B_0}+\sqrt{2-\tau_0^2}\sqrt w.
$$

Proof. For a unit complex vector $x$, let $\ell=\langle x,Lx\rangle\in[1/3,\sqrt8/3]$. Orthogonality to $L$, whose Hilbert–Schmidt norm is one, gives

$$
|\langle x,Fx\rangle|
=|\langle xx^*-\ell L,F\rangle_{\rm HS}|
\le\sqrt{1-\ell^2}\,\|F\|_{\rm HS}
\le\frac{\sqrt8}{3}\sqrt w.
$$

Also $t^2=B_0-\|F\|^2\ge B_0-w$ and $\langle x,tLx\rangle\ge t/3$. Taking every $x$ proves the matrix lower bound. For the trace, projection of the identity away from $L$ gives

$$
\operatorname{Tr}F=\langle I-\tau_0L,F\rangle_{\rm HS},\qquad
\|I-\tau_0L\|_{\rm HS}^2=2-\tau_0^2.
$$

Since $t\le\sqrt{B_0}$, Cauchy–Schwarz proves the trace bound. Both estimates hold simultaneously for the actual $B$, with arbitrary complex off-diagonal entries. They strengthen respectively $\sqrt{B_0-w}/3-\sqrt w$ and $\tau_0+\sqrt{2-\tau_0^2}\sqrt w$ on this physical domain $B_0\le1$; they do not assert that different scalar extrema can be jointly attained.

### 74.4. A graph-angle bound with complex phases and spectral multiplicities

**Lemma 74.3 (Separated spectral pair).** Let $S=\left(\begin{smallmatrix}A&C\\C^*&B\end{smallmatrix}\right)$ be Hermitian with $A\preceq a_0I$, $B\succeq\beta I$, $g=\beta-a_0>0$ and $\|C\|_{\rm op}\le\sqrt u$. Let $P$ project onto its high spectral pair and $Q$ onto the dominant coordinate block. Then

$$
\|P-Q\|_{\rm op}\le\sqrt{\frac{2u}{D_g(D_g+g)}},\qquad D_g=\sqrt{g^2+4u}.
$$

Proof. Replace $C$ by $zC$, $0\le z\le1$. Interlacing with the two principal blocks gives two eigenvalues at most $a_0$ and two at least $\beta$ throughout the homotopy. Thus the high projection is continuous across a fixed gap. Its projection onto the dominant coordinate is injective: a nonzero high vector $[x;0]$ would have Rayleigh quotient both at least $\beta$ and at most $a_0$. Equal dimensions make this projection invertible. Hence the high space is the continuous graph $[T_z;I]$, starting at $T_0=0$.

Invariance gives $AT-TB-T(zC)^*T+zC=0$. For a maximal singular pair $Ty=t x$, $T^*x=t y$, $\|x\|=\|y\|=1$, take real parts of its $x,y$ entry:

$$
t(\langle y,By\rangle-\langle x,Ax\rangle)
=(1-t^2)\operatorname{Re}\langle x,zCy\rangle.
$$

Continuity prevents $t=\|T_z\|$ from reaching one: at its first such point the left side is at least $g>0$ and the right side is zero. Therefore $0\le t<1$, and at $z=1$,

$$
gt\le\sqrt u(1-t^2),\qquad
\|P-Q\|_{\rm op}=\frac{t}{\sqrt{1+t^2}}
\le\sqrt{\frac{1-g/D_g}{2}}
=\sqrt{\frac{2u}{D_g(D_g+g)}}.
$$

For $u=0$ the subspaces coincide and the final expression is zero. For $u>0$ the bound is smaller than $\sqrt u/g$. Only the positive gap is inverted. Repeated eigenvalues inside either pair and singular low blocks are allowed; no eigenvector phase or real-entry assumption has entered the proof.

Apply this lemma with $a_0=\sqrt\eta$, because $A\succeq0$ and $\operatorname{Tr}A^2=\eta$. The independent rare-mass estimate remains available: $\rho\succeq\beta^2P$ implies $\beta^2\operatorname{Tr}((I-Q)P)\le s$, hence $\|P-Q\|_{\rm op}\le\sqrt s/\beta$. The actual cold parameter is therefore

$$
\epsilon=\min\left\{\sqrt{\frac{2u}{D_g(D_g+g)}},\frac{\sqrt s}{\beta}\right\},\qquad g=\beta-\sqrt\eta>0.
$$

### 74.5. Exact substitution into the physical signed cold estimate

For an energy-ratio bin $E/u\in[k_a,k_b]$, use $k=k_b$ in §74.2 and $w=\min\{w_3,R_{k_b}\}$. Use precisely the $\beta,\tau,\epsilon$ just proved. Define, with $\gamma=9/(4\cdot4097)$,

$$
\begin{aligned}
g_{\rm ph}&=\epsilon/\sqrt{1-\epsilon^2},&m&=\beta^2-\eta,&\kappa_c&=(1-s-m)/m,\\
d_c&=2[\tau\sqrt{w/2}+s/2]\sqrt{1/m+1/(1-s-\eta-m)},\\
\xi&=(q-s)/(1-2s),&a_q&=\sqrt{\xi(1-\xi)},&b_q&=1-\xi,&c_q&=\xi.
\end{aligned}
$$

Each admitted rectangle and energy bin checks every root and reciprocal domain, $\beta>\sqrt\eta$, $\epsilon<1$, $m>0$, $\kappa_c\ge1$, $1-s-\eta>2m$ and $0<\xi<1/2$. These parameters depend only on $s,v,k_b$ until $\xi$ is introduced. Set

$$
\begin{aligned}
f_1&=b_q+c_q\sqrt{\kappa_c}+a_qg_{\rm ph},&
f_2&=b_q\sqrt{\kappa_c}+c_q+a_qg_{\rm ph},\\
O&=272a_q\eta+2a_q(176c_q+96b_q)d_c\sqrt s\\
&\quad+s[176f_1^2+96f_2^2+544a_q^2\sqrt{\kappa_c}-272a_q^2],\\
B_d&=\min\{1,b_q+2a_q\epsilon+c_q\epsilon^2\},\\
C_d&=\min\{1,c_q+2a_q\epsilon+b_q\epsilon^2\},\\
L_d&=\min\{1,a_q(1+\epsilon^2)+\epsilon\},\\
T_c&=(256\eta^{2/3}+16\eta^{1/3})B_d^2
 +(256\eta^{1/3}+16\eta^{2/3})C_d^2+272\eta L_d^2,\\
B_{\rm base}&=c_0-\lambda q+272[s(1-2q)/(1-2s)+\xi^2],\\
c_0&=1-(\alpha/\gamma)\log(4097/4096),\qquad \lambda=1056/273.
\end{aligned}
$$

**Proposition 74.4 (Signed floor with simultaneous sharpened parameters).** Under these checked hypotheses, the same physical state obeys

$$
\Delta\ge\gamma[B_{\rm base}-O-T_c]+\theta k_a u
+\alpha\{h(s)-H_s(u)+R_{\rm rec}(s,v)\},\qquad
H_s(u)=s h(u/s)+(1-s)h(u/(1-s)).
$$

Proof. Theorems 65.1 and §70.4 use $w$ solely as an upper bound for $\|F\|^2$, a lower bound $B\succeq\beta I$, an upper bound $\operatorname{Tr}B\le\tau$ and an angle bound $\|P-Q\|\le\epsilon$. The preceding lemmas provide all four for the same actual state. In particular $|B_{01}|=|F_{01}|\le\sqrt{w/2}$ follows from Hermiticity and diagonal $L$.

To check the substitution boundary, write the high space as $[T;I]$, with isometry $V=[T;I]N$, $N=(I+T^*T)^{-1/2}$. If $\ell=\operatorname{Tr}((I-P)\rho)\le\eta$, its high density has dominant block $H=NV^*\rho VN$, rare block $THT^*$ and rare trace $p_H\le s$. Then

$$
H=B^2+C^*C-(\rho_{\rm low})_{11}\succeq mI,\quad
1-s-\eta\le\operatorname{Tr}H\le1-s,\quad
|H_{01}|\le(\operatorname{Tr}B)|B_{01}|+u/2+\ell/2
\le\tau\sqrt{w/2}+s/2.
$$

Thus its condition number is at most $\kappa_c$, and, with $D_Z=ZHZ-H$,
$\operatorname{Tr}(H^{-1}D_Z^2)\le d_c^2$. This inverse concerns only the strictly positive high block. The vanished cold-marginal off-diagonal entry gives $|\operatorname{Tr}(HT)|\le\ell/2$, while Hilbert–Schmidt Cauchy–Schwarz bounds $|\operatorname{Tr}(D_ZT)|$ and its adjoint version by $d_c\sqrt{p_H}$.

The signed cold jump in this basis has blocks $e'_{ij}Z$, with $e'_{11}=-e'_{00}$. Its high compression retains

$$
M=-e'_{00}Z+e'_{01}T^*Z+e'_{10}ZT+e'_{00}T^*ZT.
$$

The inherited proof uses $\operatorname{Tr}(HT)$ before absolute values, then the $D_Z$ bound. Its two weighted high-high norms carry coefficients $176,96$, giving $272a_q^2+O$. Separate directed high/low and low/low terms carry $256,16$ and give $T_c$. The marginal mixed traces give $272a_q^2+M_c$, where, for $x=s^{1/3}$ and $y=(1-s)^{1/3}$,

$$
M_c=(256x^2y+16xy^2)b_q^2+(256xy^2+16x^2y)c_q^2.
$$

The linear field is the same on state and marginal since $Z^2=I$. Hence $G=E_{16}(\rho;J_c)-E_{16}(\sigma;e)\ge\gamma(M_c-O-T_c)$, exactly as in the fixed signed theorem. The physical decomposition and the recovery bound for that same state now give the displayed deficit floor. Here $k_b$ is used only in bounding parameters, while $\theta k_a u$ is the total positive warm-energy contribution. Recovery is counted once. No physical optimizer, independent attainment assumption, removal of $Z$, or replacement of total energy by residual energy is involved.

For completeness, the monotonicity test differentiates this sufficient scalar expression in $q$ with $s,v,k_b$ fixed. Write $\xi'=1/(1-2s)$ and $a_q'=\xi'(1-2\xi)/(2a_q)$. Then

$$
\begin{aligned}
f_1'&=-\xi'+\xi'\sqrt{\kappa_c}+a_q'g_{\rm ph},\quad
f_2'=-\xi'\sqrt{\kappa_c}+\xi'+a_q'g_{\rm ph},\\
O'&=272a_q'\eta+2d_c\sqrt s[a_q'(176c_q+96b_q)+80a_q\xi']\\
&\quad+s[352f_1f_1'+192f_2f_2'+(1088\sqrt{\kappa_c}-544)a_qa_q'],\\
T_c'&=2(256\eta^{2/3}+16\eta^{1/3})B_dB_d'
 +2(256\eta^{1/3}+16\eta^{2/3})C_dC_d'+544\eta L_dL_d',\\
B_{\rm base}'&=-\lambda+544(\xi-s)/(1-2s).
\end{aligned}
$$

The uncapped derivatives in $B_d',C_d',L_d'$ are respectively $-\xi'+2a_q'\epsilon+\xi'\epsilon^2$, $\xi'+2a_q'\epsilon-\xi'\epsilon^2$ and $a_q'(1+\epsilon^2)$. Above a cap the derivative is zero; across it the interval takes the convex hull with zero. Local Lipschitz continuity and a strictly positive enclosure of $\gamma(B_{\rm base}'-O'-T_c')$ on the entire closed $q$ slab justify evaluation at $q=11/200$. A failed derivative or domain test never licenses this endpoint reduction. The universal cold floor has its own checked directed-root derivative. No physical state is differentiated.

### 74.6. Complete closed coverage, recovery and exceptional boundaries

Retain the exact physical decomposition of §72.4,

$$
\Delta=\delta_{16}(\sigma)+G+\theta E+(1-\theta)(J_\sigma+R_\sigma)-\alpha K,
$$

where $\delta_{16},G,J_\sigma,R_\sigma\ge0$, $K\le h(s)$ and $K\le H_s(u)-R_{\rm rec}(s,v)$. Warm pinching contracts cold energy by convexity and covariance; it need not preserve the entire energy. The inherited decomposition keeps the nonnegative signed remainder. The same-state recovery maximum is explicitly

$$
\begin{aligned}
p_0&=1-(1-s)v,&r_0&=1-(1-s)v(2-v),&p_1&=sv,&r_1&=sv(2-v),\\
R_{\rm old}&=s(1-s)v^2(1-v)^2,\\
R_H&=sH_2(p_0,r_0)+(1-s)H_2(p_1,r_1),\\
R_{\rm KL}&=s\,d(p_0\Vert r_0)+(1-s)d(p_1\Vert r_1),\\
R_{\rm rec}&=\max\{R_{\rm old},R_H,R_{\rm KL}\}.
\end{aligned}
$$

Here $h$ is binary entropy, $d$ is Bernoulli relative entropy with supported endpoints, and $H_2(p,r)=(\sqrt p-\sqrt r)^2+(\sqrt{1-p}-\sqrt{1-r})^2$. This full squared-Hellinger convention has no factor $1/2$.

In addition to Proposition 74.4, use the universal sufficient floor

$$
\Delta\ge C(s,q)+\theta E+\alpha\{h(s)-H_s(u)+R_{\rm rec}(s,v)\},\qquad
C(s,q)=\delta_{16}(\sigma)-\alpha h(s).
$$

The source function `cold_cell` gives the exact directed uniform lower enclosure for $C$. The cover first tries the tilted entropy-dual floor, then the universal warm/recovery floor with $E\ge(2+g_*)u$. If needed it covers every closed energy-ratio bin from $2+g_*$ to $4$ using the universal floor or Proposition 74.4. The unbounded $E\ge4u$ tail uses the universal floor. The old fixed gain is removed from the entropy primitive before inserting a total energy endpoint. Entropy tangents are affine in $v$ and concave in $s$, so their four corners suffice; recovery corrections have whole-rectangle lower bounds. Every $v$ tile must pass its entire energy cover and tail.

The accepted strips have exact $s$ adjacency from $0$ to $23/1000$, and every strip has exact $v$ adjacency from $0$ to $1$. Within an energy cover the endpoints are checked consecutively from $2+g_*$ to $4$. Binary-tree depths, method areas and $sqv$ volume are additional checks; volume alone is not used as a proof of coverage. All admitted floors exceed $11/100000000>1/10000000$.

Only the following inherited Theorem 65.2 all-energy sectors are used, both on $q\in[1/25,17/250]$, which contains the entire new slab:

| Closed $s$ sector | Closed $v$ sector | Inherited strict deficit margin |
| --- | --- | --- |
| $[1/1250,3/2500]$ | $[19/20,1]$ | $1/50000$ |
| $[3/2500,1/500]$ | $[49/50,1]$ | $1/100000$ |

The sector requiring $q\ge8/125$ is excluded. These sector certificates were inherited, without a new execution in the author or independent sharp validation. For $s\ge23/1000$, the inherited 4,071-cell Theorem 45.2 gives $\Delta>72/512125$. For $s\le23/1000$, $E>1/3$, the physical decomposition gives $\Delta>\theta/3-\alpha h(s)$, and the validator checks a lower bound exceeding the admitted floor.

At $s=0$, positivity forces $u=K=0$ and the first raw strip includes zero without division. At $u=0$, the universal floor is applied without forming $E/u$. The other branches have $u>0$ and their stated positive spectral gaps. All uses involve positive matrix powers, interlacing or a strictly positive high-block inverse. Zero low eigenvalues and repeated high eigenvalues remain allowed. A cold eigenbasis changes coordinates of the physical signed jump as well as the state; it never turns $Z\otimes e$ into an unsigned jump. Thus the boundary and complementary branches complete the all-rank, all-energy assertion of Theorem 74.1.

### 74.7. Sealed full partition and independent original-arithmetic acceptance

The fresh author sharp run exited $0$ with `PASS` on the entire closed $[11/200,57/1000]$. It accepted 2,751 $s$ strips, 58,907 $v$ rectangles and 222,341 finite energy bins, including 91,976 signed cold/recovery bins. Maximum accepted $s,v,$ and energy depths were $14,11,11$. The exact $sv$ area is $23/1000$; multiplying by the $q$ width $1/500$ gives $sqv$ volume $23/500000$.

| Accepted method | Rectangle count | Exact $sv$ area |
| --- | --- | --- |
| `tilted_dual` | 432 | $13363/655360$ |
| `variable_warm` | 19,825 | $25671951/13107200000$ |
| `joint_energy` | 36,602 | $40308949/65536000000$ |
| `cold_original_1` | 1,024 | $1/50000$ |
| `cold_original_2` | 1,024 | $1/62500$ |

The least primary stored floor and least used signed whole-slab $q$-derivative enclosure are respectively

$$
\frac{11006560296473999}{100000000000000000000000}
>\frac{11}{100000000}>\frac1{10000000},\qquad
\frac{587503595474872734993}{250000000000000000000000}>0.
$$

The independent reviewer then actually executed, once in one validator process with assertions enabled,

```sh
python3.12 -B validate-sharp.py > validator.stdout.json 2> validator.stderr.txt
```

It exited $0$ with `PASS`, freshly reevaluating all 2,751 strips, 58,907 rectangles and 222,341 finite energy bins using the original outer 16-term and embedded 24-term Fraction logarithms and original integer root intervals. Fast logs were disabled for acceptance. The actual runtime `sharp_cold_formula`, including its full-slab derivative tests, was exercised. Fresh minimum:

$$
\frac{6879100185100217}{62500000000000000000000}
>\frac{11}{100000000}>\frac1{10000000}.
$$

All 23 deterministic top-level validator fields match the author's original-arithmetic validation. Only elapsed time and RSS differ. The [independent validation receipt](../../wu-0550-sharp-20261204/independent/validator.stdout.json) retains its literal historical `review_role` string, which describes the program's author-session origin. The [audit](../../wu-0550-sharp-20261204/independent/audit.txt) and [audit receipt](../../wu-0550-sharp-20261204/independent/audit-receipt.json) document the actual independent execution. The separate [structural/source checks](../../wu-0550-sharp-20261204/independent/independent-checks.json) verify every journal row, chain, adjacency, binary-root depth, count, area and primary digest. Neither this independent review nor the publication packaging claims a second model-family consensus.

| Sealed object | SHA-256 |
| --- | --- |
| Exact journal, 16,150,425 bytes | `80482df2005bd0371b682dc7a5f0c0958bf5a90a44a16eb2d07064c2e9bfaa55` |
| Primary partition digest | `5a903248717065c47c5640666e3738065b2a025d82829c72973fa03183f6327c` |
| Fresh original-arithmetic partition digest | `a5022d4e818b87d74b350103a25835775630452b669d69f74ccdc4fcd1c45a1b` |
| Terminal journal chain | `bb5537551982f66a6f9dae510efd2285492e022b2578b43cb9fc27c0708836b9` |
| Primary executable `sharp_replay.py` | `8c901bf68bdfeb27bdb4a5c8dd3a22aa1c4ad56873c9d2d88d9a475d7656cb45` |
| Original-arithmetic validator | `860c314a1fa77fdf3276b16c946f55506130446f1ecd6689f4a4045a2de13571` |
| Independent validator stdout | `780b57fee3c92bc95bcf536ce754c4fb37b25cbbf3bda38b08433d022f41c61a` |

The byte digest, primary partition digest, original-arithmetic digest and chain identify different objects. None is a physical minimum or an optimizer claim. The earlier independently approved $[113/2000,57/1000]$ baseline is contained in this stronger slab and needs no separate occupation publication. Incomplete unsharpened runs supply no coverage to this theorem.

### 74.8. Exact pinned source and one reproducibly generated journal

The publication base is `051181fdbb078dca052e43e30b52ef0756f086ae`, containing published §73. The proof-input pin remains `d57fc4b30997e6c7bf2462ad564a251114cc4817` in `the-omega-institute/trureturing-source-theories`. The four source volumes at that proof pin have these exact identities:

| Pinned volume in `docs/develop/theory/ContextualSpacetimeQuantum/` | Bytes | SHA-256 |
| --- | --- | --- |
| `WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md` | 304,582 | `63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6` |
| `WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md` | 196,420 | `8aedff959bbee8831d5d6244d22fcca65750cbd3b90408926965524f8081e6f5` |
| `WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION.md` | 216,616 | `452aa57493332fc16156d0a9977de0062a650798f1605b1f26a633f414db998d` |
| `WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_II.md` | 179,247 | `c547aa71678ec5aac48ffffa369ac1d73ed1fcaf32120f02cb6c76fef352cf6b` |

At the publication base the last file instead has 201,056 bytes and SHA-256 `6590a7b5486b1e0b806cac284b4e9ec8483052ae3affdd476c9326fa964dc7cb`: its 21,809-byte §73 append does not belong to the proof-input snapshot. The independent reviewer localized the unmodified `source-check-sharp.py` failure to this append, recovered the exact pinned prefix and checked all four pinned byte sequences. That reviewer did not perform a Git commit lookup. Publication preparation separately read the exact local Git objects at both specified commits and matched the preserved snapshots; [source-readback.json](../../wu-0550-sharp-20261204/source-readback.json) records this distinct boundary. Neither pin is silently replaced by the other.

The companion `docs/develop/wu-0550-sharp-20261204/` retains the unmodified mathematical sources, author proof/seal, sharp receipts, independent audit/receipts and four exact `pinned-inputs/*.txt` snapshots. Its [manifest](../../wu-0550-sharp-20261204/manifest.json) gives the selected file identities and explicitly identifies omitted regenerable journals and historical checkpoints. The preserved original source/audit scripts retain their original path assumptions. The portable [verify-source.py](../../wu-0550-sharp-20261204/verify-source.py) uses the bundled pinned snapshots: it compares 21 §72.8 function ASTs, three §72.12 completion ASTs and the entire literal `COLD_SOURCE`, then verifies exactly the declared residual, beta, angle, trace and explanatory-text substitutions in `sharp_cold_formula`, including the unchanged full derivative body. It reads no live appended theory file.

Run from the future publisher's repository root, with CPython 3.12, assertions enabled and Unix `resource.RLIMIT_CPU` support:

```sh
python3.12 -B docs/develop/wu-0550-sharp-20261204/verify-source.py
python3.12 -B docs/develop/wu-0550-sharp-20261204/reproduce.py /path/to/new-wu-74-replay
```

The output directory must not exist. The packaging runner verifies the manifest and sealed inputs, stages the required runtime files there and executes these numeric commands serially in that directory:

```sh
python3.12 -B sharp_replay.py --progress --cpu-limit 900
python3.12 -B validate-sharp.py
python3.12 -B sharp-witness.py
```

It captures actual exits and fresh JSON receipts; all commands must exit $0$ with `PASS`. The first command must use no resume, reproduce every non-observational replay field and generate exactly one journal of the byte count, SHA-256, primary digest and chain in §74.7. The validator must freshly reevaluate the entire regenerated partition and match all 23 deterministic fields of the retained independent receipt. The tiny expression witness must match its frozen receipt exactly. Python patch version, platform, elapsed time and RSS are observational; arithmetic, source, endpoints, counts, minima and digests are not excluded from comparison. Assertions and CPU-budget exhaustion cannot produce a successful wrapper receipt.

This complete packaging runner was actually executed in research staging and exited $0$ with `PASS`. Its fresh no-resume generator reproduced the exact journal and every non-observational replay field. Its original-Fraction validator matched all 23 deterministic independent-validation fields, including the minimum and original-arithmetic digest; the optional witness matched exactly. The [packaging repeat receipt](../../wu-0550-sharp-20261204/publication-repeat/receipt.json), fresh numeric receipts and the exact input manifest used by that run are retained under `publication-repeat/`. This is a reproducibility check, without a new independent-review claim. The generated runtime copies and journal were removed after these small receipts were preserved.

Following §73.6, no generated 16 MB journal is included in the publication companion. Only an exact regeneration matching the independently validated byte identity is identified with that partition. The original author and independent journals remain in persistent research storage. Reproduction creates one matching journal for its numeric validation; its output directory is a disposable generated artifact. Resume remains an optional recovery mechanism, not a fresh validation: the author's actual `--resume --cpu-limit 900` test restored all 2,751 strips without changing any journal byte, as recorded in [resume-check.json](../../wu-0550-sharp-20261204/resume-check.json).

Integer/rational outward arithmetic makes every mathematical decision. Square and cube roots are enclosed by integer-power comparisons. The supplied fast log implementation uses the directed 32-term arctanh series at scale $10^{30}$: for $1\le x\le2$ and $z=(x-1)/(x+1)\le1/3$,

$$
\log x=2\sum_{j=0}^{31}\frac{z^{2j+1}}{2j+1}+R,\qquad
0\le R\le\frac{2z^{65}}{65(1-z^2)}\le\frac9{260\,3^{65}}.
$$

Directed nonnegative integer products enclose every term. Binary range reduction adds $k\log2$, reversing error endpoints when $k<0$; $x=1$ is exact. The 46 reference comparisons supplement this uniform containment argument. Fresh acceptance restores the original outer 16-term and embedded 24-term Fraction logs, with their explicit tails and original integer roots. Working-directory-relative files are runtime inputs; absolute paths inside historical provenance records are preserved history, not numeric replay dependencies.

### 74.9. Optional witness distinguishes expression improvement from coverage

The small [witness](../../wu-0550-sharp-20261204/sharp-witness.py) compares the old and new sufficient expressions on the entire closed rectangle

$$
s\in[130659/10^8,130661/10^8],\qquad
v\in[65549/10^5,65551/10^5],\qquad E/u\in[20449/10000,409/200],
$$

at comparison occupation $q=11/200$. It certifies a larger beta lower-bound function, smaller angle upper-bound function and smaller trace upper-bound function, with new sufficient cold floor exceeding the old expression's whole-box upper enclosure by at least

$$
\frac{1605205244026744613}{250000000000000000000000}>0.
$$

It also certifies a positive derivative of the new expression on the entire $q$ slab. Both compared raw floors are negative on this box; expression improvement alone is not a deficit-margin certificate. The full recovery and energy cover in §§74.6–74.7 supplies the occupation theorem. The independent reviewer inspected this witness without a separate execution; its frozen author receipt is preserved, and the packaging runner executes it as a small exact comparison. It asserts neither physical attainment nor an additional occupation interval.

### 74.10. Attribution, inherited inputs and review boundaries

The source problem remains Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, arXiv:2610.33686v1, equations (3.54)–(3.55): cubic exponent $3$, original cap $12\log2$, two CAR signs $-1$, root odds $2,16$ and Gibbs odds $8,4096$. The finite signed-spin logarithmic Sobolev estimate is a sufficient input toward Conjecture 3.14, not the full conjecture. The present $q$ interval concerns occupation in this fixed physical problem.

The inherited sources are the four pinned volumes above, especially Theorem 45.2, §§46, 59.2, 65, 69.1–69.5, 70.3–70.4, 72.2–72.4, 72.11–72.12 and the published §73 occupation union. Recovery retains attribution to entropy data processing; Junge–Renner–Sutter–Wilde–Winter, arXiv:1509.07127v3, Theorem 2.1 and Remark 2.2; and Sutter–Berta–Tomamichel, arXiv:1604.03023v3, Corollary 4.2. The new matrix arguments and their use here are repository-derived, without a literature novelty claim or external research.

The author runner flight was `6b1279c9115d8866b57bfa59`; the assigned independent sharp-review flight was `6b128279f5c9b50b3d1db4f5`, verdict `APPROVE`. The latter read the physical substitution boundary and actually revalidated the full new partition. The preserved author proof and seal predate that review, so their original no-independent-review statements remain unchanged. The publication packaging is an editorial reproducibility check, without a new independent-review claim.

This is an analytic and exact-interval two-mode theorem conditional on the explicit inherited inputs. It makes no Lean/kernel or official acceptance claim, no arbitrary signed-spin or full Wu-conjecture claim, and no physical minimizer or maximality claim. No search below $11/200$ is included. The strict conclusion of Theorem 74.1 and its homogeneous form are exactly the new closed slab and stated inherited union.

## 追加锚（本行以下为增补区）

## 75. Analytic occupation transport and a same-state signed continuation to 0.05495

This append continues the independently approved [Theory #393](https://github.com/the-omega-institute/trureturing-source-theories/pull/393), §§74.1–74.10. It gives the analytic transport rule, two simultaneous trace/off-diagonal bounds for the actual dominant block, the completed replacement certificate, and a separately scoped narrow conditional box. The problem is Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1), Q3.14 and equations (3.54)–(3.55). The statements below use the signed two-mode cubic family with fixed root odds $(2,16)$, Gibbs odds $(8,4096)$ and original cap $12\log2$. The variable $q$ below is a cold occupation.

### 75.1. Physical definitions, inherited inputs and closed endpoints

Use ordinary trace and warm-first basis $00,01,10,11$. Write

$$
\begin{aligned}
e&=|0\rangle\langle1|,& Z&=\operatorname{diag}(1,-1),&
J_w&=e\otimes I,&J_c&=Z\otimes e,\\
d_t&=\frac{\operatorname{diag}(1,t^3)}{1+t^3},&D&=d_2\otimes d_{16},&
\gamma_t&=\frac9{4(1+t^3)},&\alpha&=\frac{255}{1456\log2},\quad\theta=\frac{71}{156},\\
\mathcal E_t(\rho;J)&=\gamma_t\bigl[\operatorname{Tr}\rho(t^3JJ^*+J^*J)
-t^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^*)
-t\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^*)\bigr],\\
E&=\mathcal E_2(\rho;J_w),&
\Delta(\rho)&=E+\mathcal E_{16}(\rho;J_c)-\alpha D_{\rm rel}(\rho\Vert D).
\end{aligned}
$$

Here $D_{\rm rel}(\rho\Vert D)=\operatorname{Tr}\rho(\log\rho-\log D)$, with the usual continuous convention at zero eigenvalues. For every complex trace-one PSD joint state put $\sigma=\operatorname{Tr}_w\rho$, $q=\sigma_{00}$ and $s=\lambda_{\min}(\sigma)$. In the rare-first cold eigenbasis write

$$
S=\sqrt\rho=\begin{pmatrix}A&C\\C^*&B\end{pmatrix},\quad
u=\|C\|_{\rm HS}^2=s(1-s)v,\quad 0\le v\le1,\quad
\eta=s-u,\quad B_0=1-s-u.
$$

The inherited hypotheses are exactly the physical decomposition, sharp qubit bound, recovery bounds, signed cold floor, two applicable all-energy sectors and large-$s$ bound identified in §§74.2, 74.5–74.6 and 74.10, especially Theorem 45.2 and §§46, 59.2, 65, 69–74. The accepted primary floors and full old energy covers are numerical inputs from #393, whose independent original-arithmetic validation is inherited. The new results retain arbitrary complex phases and eigenframes, spectral multiplicities and every joint rank $1,2,3,4$.

**Theorem 75.1 (Completed all-state occupation continuation).** Relative to those explicit inherited inputs, every such physical state satisfies the following implications, including both endpoints of every interval:

$$
\begin{aligned}
q\in\left[\frac{1099}{20000},\frac{271}{4000}\right]
&\Longrightarrow\Delta(\rho)>\frac1{10^8},\\
q\in\left[\frac{137499}{2500000},\frac{271}{4000}\right]
&\Longrightarrow\Delta(\rho)>\frac1{10^7}.
\end{aligned}
$$

The newly certified slabs end at $q_0=11/200$: $[1099/20000,11/200]$ for the first assertion and $[137499/2500000,11/200]$ for the second. The accepted adjacent intervals in §§73–74 extend their upper endpoint to $271/4000$. The endpoints $1099/20000=0.05495$, $137499/2500000=0.0549996$, $11/200=0.055$ and $271/4000=0.06775$ are exact. The first slab is completed by §§75.5–75.6; the stronger margin follows from §75.3. These are sufficient deficit bounds, without a physical-minimizer or maximality assertion.

For nonzero PSD $X$, put $Y=D^{1/6}XD^{1/6}$ and $\rho=Y^3/\operatorname{Tr}Y^3$. The inherited homogeneous substitution multiplies each displayed margin by $\operatorname{Tr}Y^3$, with the corresponding occupation defined by that normalized $\rho$.

### 75.2. An upper derivative bound transports a lower floor downward

**Lemma 75.2 (One-sided analytic transport).** Fix a closed parameter cell $j$. Suppose $F_j(x,q_0)\ge m_j$ throughout it, and $F_j(x,\cdot)$ is locally Lipschitz on $[q_0-\delta,q_0]$ with almost-everywhere derivative at most $M_j\ge0$, uniformly in the cell. Then

$$
F_j(x,q)\ge m_j-M_j(q_0-q)\ge m_j-M_j\delta
\qquad(q_0-\delta\le q\le q_0).
$$

Proof. Absolute continuity on the compact interval gives
$F_j(x,q_0)-F_j(x,q)=\int_q^{q_0}\partial_qF_j(x,t)\,dt\le M_j(q_0-q)$.
This differentiates the sufficient scalar expression with its other parameters fixed. It requires an upper derivative bound and does not differentiate a physical state. For a minimum over several energy-bin floors, use an upper derivative bound valid for every corresponding expression. All old bin endpoints and unbounded warm tails are $q$ independent and remain in force.

For an inherited strip $s\in[a,b]$, let $x=\operatorname{cube\_up}(b)$ and $y=\operatorname{cube\_up}(1-a)$ be the same directed rational cube-root bounds used by `cold_cell`. Set $A_0=y^2-x^2$, $B_1=y-x$, $z=(q-a)/(1-2a)$ and

$$
\begin{aligned}
f_1(z)&=(x^2+A_0z)(y-B_1z),&
f_2(z)&=(x+B_1z)(y^2-A_0z),\\
F_{ab}(q)&=\gamma[c_0-\lambda q+256(q-f_1(z))+16(q-f_2(z))],&
\gamma&=\frac9{4\cdot4097},\quad\lambda=\frac{1056}{273}.
\end{aligned}
$$

Here $c_0$ is the unchanged directed constant in `cold_cell`. Direct differentiation gives

$$
\begin{aligned}
D_{ab}(q)&=\gamma\left[-\lambda+272-
\frac{256f_1'(z)+16f_2'(z)}{1-2a}\right],\\
D_{ab}'(q)&=\frac{544\gamma A_0B_1}{(1-2a)^2}>0.
\end{aligned}
$$

Every one of the 2,751 old strips passes $x<y$ and $f_1'(z(q_0)),f_2'(z(q_0))>0$. The latter derivatives increase as $q$ decreases. The coordinate/root premises remain valid because $q\ge1099/20000>23/1000\ge a$. Thus $D_{ab}(q_0)$ is an exact upper derivative bound; its largest strip value is approximately $0.0278244$, used only as a display value.

The old signed formula has the whole-domain derivative enclosure

$$
\partial_qF_{\rm signed}\in
\left[-\frac{17338097459451630086949}{10^{24}},
\frac{2406679710816457146283}{10^{23}}\right]
\subset(-\infty,1/40)
$$

on $s\in[0,3/1000]$, $v\in[0,1]$, $q\in[27/500,57/1000]$ and upper energy cap $k_b\in[2,4]$. The entire cap interval is propagated through the three finite thermal updates; evaluating only at cap $4$ is not the argument. Every old signed tile has $s\le10607/4096000<3/1000$. All root, gap, reciprocal and coordinate domains are checked on the entire box. At a cap crossing the derivative enclosure takes the convex hull with zero, so local Lipschitz continuity suffices.

Use $M_j=\max\{0,D_{ab}(q_0)\}$ on the variable universal branches and $M_j=\max\{0,D_{ab}(q_0),1/40\}$ on `joint_energy` tiles. The two applicable inherited all-energy sectors have $M_j=0$ and retain their original domain $q\in[1/25,17/250]$. The third sector requiring $q\ge8/125$ is not used.

### 75.3. Exact transport of the accepted primary floors

The old journal has 2,751 strips, 58,907 rectangles, 222,341 finite energy bins and 91,976 signed cold bins. Its exact primary stored minimum is $11006560296473999/10^{23}$. Applying Lemma 75.2 to every rectangle gives

$$
\begin{aligned}
\delta=1/250000:quad
\min_j(m_j-M_j\delta)&=\frac{1006560296473999}{10^{23}}>10^{-8},\\
\delta=1/2500000:quad
\min_j(m_j-M_j\delta)&=\frac{10006560296473999}{10^{23}}>10^{-7}.
\end{aligned}
$$

Both minima occur on $s\in[3441/2560000,1377/1024000]$, $v\in[211/320,169/256]$, with $M_j=1/40$. The smaller-margin transport alone covers $[13749/250000,11/200]$. The exact transport digest is `b61fb99bfc6f335e9fd9297cbd2e7952ab60e7da3bb1a241ffb5e862a635ea8d`; [continuation.json](../../wu-05495-transport-20261204/continuation.json) records both complete method censuses and exact minima. This reuses the accepted primary floors and their independently validated old covers, rather than claiming a fresh computation of the old floors.

### 75.4. Trace and off-diagonal entry of the actual same block

Write $L=\operatorname{diag}(1,\sqrt8)/3$, $B=tL+F\succeq0$, $t\ge0$, $\operatorname{Tr}(LF)=0$ and $d=\|F\|_{\rm HS}^2$. The inherited thermal induction gives $d\le w=\min\{w_3,R_{k_b}\}$, with exactly three finite updates and
$R_k=(k-2)u/[1-4u/B_0]$ on its checked domain. Since $\|L\|_{\rm HS}=1$, one has $t^2=B_0-d$. Put

$$
\tau_0=\frac{1+\sqrt8}{3},\qquad
\delta_0=\frac{\sqrt8-1}{3},\qquad
T=\tau_0^2,\qquad c=T-\delta_0^2=2T-2>0.
$$

**Lemma 75.3 (Same-state trace/off-diagonal bounds).** For this actual block and any certified $w\ge d$,

$$
|(\operatorname{Tr}B)B_{01}|\le
Q_B:=\sqrt{\frac w2(TB_0+\delta_0^2w)}.
$$

If additionally $0\le w\le B_0$ and $2cw\le TB_0$, then the stronger bound is

$$
|(\operatorname{Tr}B)B_{01}|\le
\widehat Q_B:=\sqrt{\frac w2(TB_0-cw)}.
$$

Proof. Orthogonality to the diagonal $L$ writes the diagonal part of $F$ as $f\operatorname{diag}(\sqrt8,-1)/3$ with $f\in\mathbb R$, while $z=F_{01}=B_{01}\in\mathbb C$ is arbitrary. Thus $d=f^2+2|z|^2$ and $\operatorname{Tr}B=\tau_0\sqrt{B_0-d}+\delta_0f$. If $w>0$, set $y=|f|/\sqrt w\in[0,1]$ and bound this product by
$\sqrt{w/2}(\tau_0\sqrt{B_0}+\delta_0\sqrt w\,y)\sqrt{1-y^2}$.
For nonnegative $a,b$ and $0\le y\le1$, Cauchy–Schwarz gives

$$
(a+by)^2(1-y^2)\le(a^2+b^2)(1+y^2)(1-y^2)\le a^2+b^2.
$$

This proves the first bound; $w=0$ has zero off-diagonal entry. For the stronger bound use $y=|f|/\sqrt d$, $a=\tau_0\sqrt{B_0-d}$ and $b=\delta_0\sqrt d$ when $d>0$. The same inequality yields

$$
|(\operatorname{Tr}B)B_{01}|^2\le P(d):=\frac d2(TB_0-cd).
$$

It also holds at $d=0$. On the stated increasing branch,
$P(w)-P(d)=(w-d)[TB_0-c(w+d)]/2\ge0$.
This proves the second bound. Without the increasing-branch condition the general bound uses $P(d_*)$, where $d_*=\min\{w,B_0,TB_0/(2c)\}$. The completed replay uses only boxes with the increasing-branch conditions verified throughout.

The first squared bound improves the previous separate product
$[\tau_0\sqrt{B_0}+\delta_0\sqrt w]\sqrt{w/2}$ by $\tau_0\delta_0\sqrt{B_0}w^{3/2}$. The second improves $Q_B^2$ by exactly $Tw^2/2$. These are comparisons of upper functions for the same block; no independent optimizing states or simultaneous attainability assumptions are used.

**Proposition 75.4 (Insertion into the actual signed floor).** In Proposition 74.4, replace only the product $\tau\sqrt{w/2}$ in $d_c$ by $Q_B$, or by $\widehat Q_B$ on its checked domain. The resulting expression is a lower bound for the same physical $\Delta$ with the same recovery maximum, signs, weights and total warm energy.

Proof. The actual high-density block in §74.5 satisfies

$$
\begin{aligned}
H&=B^2+C^*C-(\rho_{\rm low})_{11}\succeq mI,\\
1-s-\eta&\le\operatorname{Tr}H\le1-s,\qquad
|H_{01}|\le(\operatorname{Tr}B)|B_{01}|+u/2+\ell/2
\le Q+s/2,
\end{aligned}
$$

where $\ell\le\eta$ and $Q$ is either certified bound. For $D_Z=ZHZ-H$, the identity $D_Z^2=4|H_{01}|^2I$ and the unchanged high-block estimates give

$$
\operatorname{Tr}(H^{-1}D_Z^2)\le
4(Q+s/2)^2\left[\frac1m+\frac1{1-s-\eta-m}\right].
$$

Thus take $d_c=2(Q+s/2)\sqrt{1/m+1/(1-s-\eta-m)}$ in the literal signed obstruction of Proposition 74.4. Only the strictly positive high block is inverted. The physical parity $Z$, cancellation before absolute values, weights $256,16$ and $176,96$, entropy and recovery are unchanged. The new product is $q$ independent, so the literal derivative formula in §74.5 still differentiates the modified floor. The residual uses $k_b$; the positive term remains the TOTAL warm contribution $\theta k_a u$.

For clarity, the common-state recovery is counted exactly once:

$$
\begin{aligned}
R_{\rm rec}(s,v)=\max\{&s(1-s)v^2(1-v)^2,\\
&sH_2(p_0,r_0)+(1-s)H_2(p_1,r_1),\\
&s\,d(p_0\Vert r_0)+(1-s)d(p_1\Vert r_1)\},\\
p_0&=1-(1-s)v,&r_0&=1-(1-s)v(2-v),\\
p_1&=sv,&r_1&=sv(2-v).
\end{aligned}
$$

Here $H_2(p,r)=(\sqrt p-\sqrt r)^2+(\sqrt{1-p}-\sqrt{1-r})^2$, with no factor $1/2$, and $d$ is Bernoulli relative entropy. With $h$ the binary entropy and $H_s(u)=s h(u/s)+(1-s)h(u/(1-s))$, the universal floor is $C_{\rm cold}(s,q)+\theta E+\alpha[h(s)-H_s(u)+R_{\rm rec}(s,v)]$; the signed floor replaces its cold part by Proposition 74.4 with the above $d_c$. Boundary values use continuous extensions and the raw/universal branches.

### 75.5. The completed targeted replacement, with every actual energy endpoint

At $q_*=1099/20000$, exact transport preserves 46,611 old rectangles with strict floors above $10^{-8}$. Its minimum on this preserved subset is $10228676727475293/10^{24}$, with digest `1a376529b7ea699c689592bf7dfc8a1f536accd0ab168b7a4f8692962e4649a8`. The remaining 12,296 old parents comprise 45 `tilted_dual`, 1,746 `variable_warm` and 10,505 `joint_energy` rectangles. Their inherited finite-bin count is 119,066; it is a count inside failing rectangles, not a list of individually failed energy bins.

The completed replacement uses the stronger same-state bound $\widehat Q_B$, original 16/24-term Fraction logarithms with explicit tails, outward $10^{-24}$ rational intervals and integer-directed roots. All 12,296 parents are replaced, using 14,191 accepted spatial descendants, 1,895 binary splits, maximum extra spatial depth $3$ and 16,086 tested cells. Every descendant stays within its own parent. The independent replay verifies exact vertical adjacency over every horizontal interval determined by the descendant boundaries for EVERY parent, excluding gaps and interior overlaps; exact areas are checked as well.

Of the descendants, 2,164 close for every warm energy. Each of the other 12,027 has a finite closed energy cover $[2+g,4]$, followed by the inclusive unbounded tail $E\ge4u$. Here $g$ is the unchanged parent's proved $q$-independent gain, valid on each child; an absent gain is conservatively zero. The actual finite starts range from $2$ to $537509/250000$. There are 140,918 finite bins: 55,596 `bridge_signed` and 85,322 `warm_bin`. The independent checker inspects every emitted endpoint, positive width, predecessor adjacency and dyadic depth; every finite cover ends exactly at $4$. The energy threshold is $E/u\ge2+g$ for $u>0$, without an attainment claim.

The signed derivative is enclosed on the full closed $q$ slab and full cap interval $[2,4]$. For 12,011 finite cells a nonnegative enclosure licenses evaluation at $q_*$. The other 16 use direct interval evaluation on the ENTIRE closed $q$ slab. The 13,917 derivative evaluations and 215,566 signed interval evaluations have zero formula-domain failures. Increasing-branch hypotheses for $\widehat Q_B$ pass on every actual call, including whole-cap derivative calls. All warm tails are explicitly checked. The smallest tail floor is $199216967814113662203/10^{24}$ at $s\in[417/1024000,209/512000]$, $v\in[3/5,4/5]$, and exceeds $10^{-8}$.

The complete [slab receipt](../../wu-05495-transport-20261204/followup/slab-1099_20000.json) has status `PASS`, replacement digest `2be46622c31192a2b8b13f210fc7d8fa1f5a662d4feac37bb3d14ef0c2c95bb6`, and exact combined minimum

$$
\frac{2503006372887313}{250000000000000000000000}>10^{-8},
\qquad\text{strict surplus }\frac{3006372887313}{250000000000000000000000}>0.
$$

The minimizing stored floor is in the closed cell $s\in[7497/5120000,3/2048]$, $v\in[871/1280,109/160]$, in the signed energy bin

$$
E/u\in\left[\frac{105023651}{51200000},\frac{2102429419}{1024000000}\right].
$$

That cell's actual complete energy-boundary list, all inclusive, is

$$
\begin{gathered}
\frac{2043601}{1000000},\ \frac{1048280111}{512000000},\
\frac{2098516621}{1024000000},\ \frac{105023651}{51200000},\
\frac{2102429419}{1024000000},\ \frac{1052192909}{512000000},\
\frac{263537327}{128000000},\ \frac{132746863}{64000000},\
\frac{67351631}{32000000},\ \frac{6930803}{3200000},\
\frac{18305207}{8000000},\ \frac{10130803}{4000000},\
\frac{6043601}{2000000},\ 4.
\end{gathered}
$$

The first four bins use the signed floor, the remaining nine the warm floor, and the separately verified tail starts at $4$. The [independent audit receipt](../../wu-05495-transport-20261204/followup/independent-05495/audit-receipt.json) preserves these endpoints, every bin floor, its method and depth. These are minima of sufficient stored floors, rather than minima over physical states.

### 75.6. Completion over all physical states and independent review

The original $s=0$ strip passes transport. At $u=0$ use the raw/universal branches, so $E/u$ is never formed. No finite-only tile with lower $v=0$ can be accepted after its all-energy test fails: its zero lower $u$ makes the warm-tail test identical. The independent replay checks positive lower $s,v$ for every admitted finite tile. For $s\le23/1000$ and $E>1/3$, the inherited $q$-independent floor $\theta/3-\alpha h(23/1000)>10^{-7}$ applies. For $s\ge23/1000$, Theorem 45.2 applies on $q\le1/5$ and supplies $72/512125>10^{-7}$. The two applicable all-energy sectors retain their exact original domains. Together with the old preserved covers and every new finite cover and tail, these branches exhaust all physical states on the claimed slabs, including singular states and boundary occupations. This proves Theorem 75.1.

The [transport audit](../../wu-05495-transport-20261204/independent/audit.txt), SSHX flight `6b12a2c3a7b86cff5e6eded7`, verdict `APPROVE`, independently reproduces the complete transport and narrow-box calculation, source/AST binding, journal chain, adjacency, counts and areas. It does not regenerate the old accepted numerical floors. The separately [approved targeted replay](../../wu-05495-transport-20261204/followup/independent-05495/audit.txt), flight `6b12a586cf93df8307b79b58`, performs one complete failing-parent replay for $q_*$, matching every field of the slab receipt. It uses the audited author's deterministic tile arithmetic with independent coverage/endpoints instrumentation. A separate 40-decimal rational implementation, 64-term rigorous logs and automatic derivatives checks 72 signed-bin spots and six further derivative spots. This is the review's actual independence boundary, rather than a separately implemented full numerical validator.

### 75.7. A distinct conditional narrow box at 0.05415

**Proposition 75.5 (Conditional physical narrow-box improvement).** For a physical state in the following same-state conditional box,

$$
\begin{aligned}
s&\in[1306599999/10^{12},1306600001/10^{12}],\\
v&\in[6554999999/10^{10},6555000001/10^{10}],\\
E/u&\in[2044949999/10^9,2044950001/10^9],\\
q&\in[1083/20000,11/200],
\end{aligned}
$$

the first bound $Q_B$ of Lemma 75.3, inserted by Proposition 75.4, gives $\Delta(\rho)>1/250000000=4\cdot10^{-9}$ throughout the entire closed box. All complex phases, multiplicities and joint ranks remain allowed, conditional on the displayed state parameters.

Proof. The exact [local receipt](../../wu-05495-transport-20261204/local-coupled.json), independently reproduced by the transport audit, includes the complete recovery maximum once. At $q=1083/20000$, the old signed sufficient expression is at most $-11393274668824413/(125000000000000000000000)<0$, while the new physical lower floor is at least $2392467075346349/(500000000000000000000000)>4\cdot10^{-9}$. Their strict improvement is at least $47965565750644001/(500000000000000000000000)$. The directed universal sufficient expression is negative there as well.

The new signed expression's whole-$q$-interval derivative enclosure is

$$
\left[\frac{5358080199434596879503}{5\cdot10^{23}},
\frac{11056926842173642133519}{10^{24}}\right]\subset(0,\infty).
$$

It therefore preserves the displayed strict floor over the stated closed $q$ interval. The inherited gain lower bound $22453/500000$ puts this energy bin above its proved threshold $2+g$. This is a conditional implication about actual states. It does not assert that a state attains these scalar combinations, that the old sufficient formula is a physical counterexample, or that the whole occupation slice at $1083/20000$ is covered.

### 75.8. Exact source identities and inheritance without another journal

The mathematical source pin is `34b900aec76f4bb7ce3b52ea43657c10575ca253`. The [companion manifest](../../wu-05495-transport-20261204/manifest.json) binds the unmodified approved author sources, exact numerical receipts and both independent reviews. Its principal identities are:

| Exact companion file | SHA-256 |
| --- | --- |
| `proof.txt` | `4332527f8aed1a46a452cdbfbaa3ca5be95392f0ec735916c54c19f24dd90557` |
| `certificate.py` | `188c946ac7292155295fa318e1e41c735bf948932d3af1eefd01918218a1da21` |
| `continuation.json` | `07a7264f00af5c62b55fa1d2b8dd65767d511f09912ea3d9b42ba53abb0aee62` |
| `independent/audit.txt` | `f7414ef050cf77783b3ae6d10b0459207614812f7d367900a7bf4d1d7fccb1c0` |
| `followup/proof.txt` (reviewed snapshot) | `a417642cfd29235a3412670bced9c817388609c2c939b267ccd1936ae9ea383f` |
| `followup/certificate.py` | `90a0ffbc0c43311bfe61fef17cb7a3244e0ffba96cbcc9b03373343b1a4e2d05` |
| `followup/slab-1099_20000.json` | `920b2a98b174a1f4e4fbd5504a94bfa4fc856c9a8d8ac28c6662a4ba1a29bce2` |

The author's live follow-up proof was extended after its review. The published reviewed snapshot above was recovered byte for byte from the retained execution transcript, then checked against the independent receipt's exact 10,957-byte identity. Historical execution and exploration paragraphs in that unchanged source are archival scope records; this append asserts only the completed results stated here. Newer proof/verification revisions, deeper exploration programs, partial checkpoints and unfinished claims are excluded from this publication. Original historical no-review statements in sealed author files predate the reviews and remain unchanged.

The inherited journal is read in place at the exact persistent path

```text
/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/next-wu-below-0570-20261204/sharp-partition-0550.jsonl
```

It has 16,150,425 bytes, SHA-256 `80482df2005bd0371b682dc7a5f0c0958bf5a90a44a16eb2d07064c2e9bfaa55`, final chain `bb5537551982f66a6f9dae510efd2285492e022b2578b43cb9fc27c0708836b9` and primary partition digest `5a903248717065c47c5640666e3738065b2a025d82829c72973fa03183f6327c`. Its accepted provenance and exact regeneration route are §74.8 and [the #393 manifest](../../wu-0550-sharp-20261204/manifest.json). The new companion contains no copy of this journal, an old interval partition, disposable runner logs or a toolchain.

The exact original scripts retain their historical path assumptions. In the original persistent layout, CPython 3.12 with assertions enabled runs the transport/local checker as `python3.12 -B certificate.py`, and the targeted numeric certificate from its `followup/` directory as `python3.12 -B certificate.py 1099/20000`. The independent audit harnesses and receipts are retained separately. Historical `source_check()` uses the fixed theory pin, so running that original entry point against an appended live checkout is not a new-pin provenance check. Public regeneration first follows §74.8 to obtain the one exact matching journal; a journal with any different identity is not the inherited accepted input.

Attribution of the physical problem and recovery remains §74.10, including Junge–Renner–Sutter–Wilde–Winter, arXiv:1509.07127v3, and Sutter–Berta–Tomamichel, arXiv:1604.03023v3. The transport, same-block inequalities and exact replacement are repository-derived mathematics developed by the author Codex research process and reviewed by the two identified independent processes. Publication preparation binds their exact bytes and reviews; it adds no new independent-review claim. These are analytic and exact-interval results conditional on the explicit inherited inputs, without a Lean/kernel, official Wu-conjecture acceptance or full Q3.14 solution claim. Formalization tracking remains [requests #1256, existing comment](https://github.com/the-omega-institute/trureturing-requests/issues/1256#issuecomment-7410224204).

## 追加锚（本行以下为增补区）


## 76. Closed occupation 109/2000 by same-state physical residual confinement

### 76.1. Original signed problem and the strictly positive slice

This section continues §75, published in [Theory PR #401](https://github.com/the-omega-institute/trureturing-source-theories/pull/401). The new result includes both endpoints of $[109/2000,11/200]$. Its overlap with the preceding closed slice is exactly $[1099/20000,11/200]$; the newly reached occupations are $[109/2000,1099/20000)$. The following theorem retains the original physical state space and uses the explicitly inherited physical lemmas and accepted historical numerical prefix. The new confinement argument and completed new-cell audit are distinguished below.

Use ordinary trace, the warm-first basis $00,01,10,11$, and

$$
e=|0\rangle\langle1|,\qquad Z=\operatorname{diag}(1,-1),\qquad
J_w=e\otimes I,\qquad J_c=Z\otimes e.
$$

Thus $J_c[0,1]=1$, $J_c[2,3]=-1$. For root odds $t$, put

$$
\begin{aligned}
d_t&=\frac{\operatorname{diag}(1,t^3)}{1+t^3},&
D&=d_2\otimes d_{16},&\gamma_t&=\frac9{4(1+t^3)},\\
\alpha&=\frac{255}{1456\log2},&\theta&=\frac{71}{156},\\
E_t(\rho;J)&=\gamma_t\bigl[\operatorname{Tr}\rho(t^3JJ^*+J^*J)
-t^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^*)
-t\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^*)\bigr],\\
E&=E_2(\rho;J_w),&
\Delta(\rho)&=E+E_{16}(\rho;J_c)-\alpha D_{\rm rel}(\rho\Vert D).
\end{aligned}
$$

Here $D_{\rm rel}(\rho\Vert D)=\operatorname{Tr}\rho(\log\rho-\log D)$ with continuous extension at zero eigenvalues. Let $\sigma=\operatorname{Tr}_w\rho$ and $q=\sigma_{00}$. This $q$ is the physical cold-empty occupation, not the deformation parameter in Wu's paper. The exponent is $r=3$ and the root odds are exactly $(2,16)$.

**Theorem 76.1 (Closed signed cubic occupation slice).** Relative to the physical residual, orthogonal-crossing, recovery, signed cold and large-marginal inputs of §§45–46, 59–65, 69–74, the same-block refinement of §75.4, and the accepted historical prefix identified in §76.6, every complex trace-one PSD matrix $\rho\in M_4(\mathbb C)$ obeys

$$
q\in\left[\frac{109}{2000},\frac{11}{200}\right]
\quad\Longrightarrow\quad
\Delta(\rho)>\frac1{10^8}.
$$

The quantifiers include every warm occupation, every physical warm energy, arbitrary complex phases and eigenframes, repeated spectra, singular states and joint ranks $1,2,3,4$. No real-matrix, product-state, fixed-rank or eigenvalue-separation restriction is imposed on the theorem. Local gap conditions below select sufficient proof branches; a state outside one such branch is covered by another branch of the complete partition.

For the original nonzero PSD cubic variable $X$, set $Y=D^{1/6}XD^{1/6}$, $T=\operatorname{Tr}Y^3>0$ and $\rho=Y^3/T$. The inherited homogeneous normalization identifies its deficit with $T\Delta(\rho)$. Consequently the strict homogeneous margin is $T/10^8$ whenever this normalized state's $q$ lies in the displayed slice. There is no trace-independent positive margin for unnormalized $X$. The Gibbs equality occupation $1/4097$ lies outside the slice.

The exact global minimum of the stored sufficient floors is

$$
m_{\rm stored}=\frac{10000059728699063}{10^{24}},\qquad
m_{\rm stored}-10^{-8}=\frac{59728699063}{10^{24}}>0.
$$

These are bounds from sufficient certificates, not an optimization or attainment statement about $\Delta$ over physical states. Every admitted nonempty branch has lower floor at least $m_{\rm stored}$; physically excluded bins have no assigned floor. This is the exact meaning of the strict margin. The old and new results can also be joined across their shared closed endpoints, but this delivery asserts no additional parameter generalization and no solution of the full Q3.14 problem.

### 76.2. The one-state residual and the warm crossing constraint

Choose a cold marginal eigenbasis with the rare coordinate first and write

$$
\begin{aligned}
S=\sqrt\rho&=\begin{pmatrix}A&C\\C^*&B\end{pmatrix},&
s&=\lambda_{\min}(\sigma),&u&=\|C\|_{\rm HS}^2=s(1-s)v,\\
\eta&=s-u,&B_0&=1-s-u,&L&=\operatorname{diag}(1,\sqrt8)/3,\\
X&=A-\operatorname{Tr}(LA)L,&F&=B-\operatorname{Tr}(LB)L,&
r&=\|X\|_{\rm HS}^2+\|F\|_{\rm HS}^2.
\end{aligned}
$$

The block decomposition is notation in the cold eigenbasis; the physical jumps remain the original operators under the corresponding change of coordinates. In particular the parity in $J_c$ is never dropped. For $u>0$ set $x=\sqrt{r/u}$. Lemma 72.2 gives $E\ge2u+dr$, where $d=1-4u/B_0>0$ on the small-$s$ domain. In the branch $E\le cu$, retain the same state's spectral bounds $\beta$, angle bound $\epsilon$, trace-square bound $\chi$, and crossing coefficient $\kappa$. Their checked domains include $cu\le1/3$, $\beta>\sqrt\eta$, $0\le\epsilon<1/2$, $0\le\chi<1$ and $\kappa>0$.

The inherited orthogonal-crossing proof of §§72–73 is one inequality

$$
E\ge p+\kappa\|\mathcal O_P D_w\|_{\rm HS}^2,
\qquad D_w=\sqrt8\,SJ_w-J_wS,
$$

for the same $S$, $p$ and high-pair projection $P$. Combining it with its residual and crossing bounds gives

$$
\frac Eu-2\ge G(x):=dx^2+\kappa(a-bx)_+^2,\qquad
a=3\sqrt{(1-4\epsilon^2)(1-\chi)},\quad b=6\epsilon.
$$

This does not add independently optimized lower energy bounds. The projection argument allows multiplicities and zero low eigenvalues; only positive high-block inverses are used later. This physical inequality, with the same-state quantifiers above, is the inherited input to the following exact scalar lemma.

**Lemma 76.2 (Closed upper-root confinement).** Suppose $d\ge d_0>0$, $\kappa\ge K>0$, $a\ge A>0$, $0\le b\le B$ hold simultaneously on a closed cell under its actual cap $E\le cu$. Put $e=c-2\ge0$, $H=d_0+KB^2$ and $m=KA^2d_0/H$. If $e<m$, this capped physical domain is empty. Otherwise every actual candidate has

$$
x\le\begin{cases}
\sqrt{(e-KA^2)/d_0},&B=0,\\
[KAB+\sqrt{He-Kd_0A^2}]/H,&B>0,\ m\le e<d_0A^2/B^2,\\
\sqrt{e/d_0},&B>0,\ e\ge d_0A^2/B^2.
\end{cases}
$$

Proof. Since $x\ge0$, $a-bx\ge A-Bx$, and hence
$G(x)\ge L(x):=d_0x^2+K(A-Bx)_+^2$. Its minimum over $x\ge0$ is $m$, attained at $KAB/H$ (at zero when $B=0$). If $B>0$, on $x\le A/B$ complete the square in $Hx^2-2KABx+KA^2\le e$; on $x\ge A/B$ use $d_0x^2\le e$. The transition value is $j=d_0A^2/B^2$, and both upper-root expressions equal $A/B$ at $e=j$. Equality $e=m$ retains the minimizer. If $B=0$, subtract $KA^2$ before dividing by $d_0$. Thus only a strict comparison $e<m$ excludes a cell. The positive-part zero region, minimizer and junction are all included. An upper bound on $b$ is essential to this lower envelope.

The implementation evaluates radicals outward by integer arithmetic, then rounds the upper root upward to a multiple of $10^{-12}$. Its square $\bar\rho$ is therefore a necessary bound $r/u\le\bar\rho$ on the whole closed cell. The symbol $\bar\rho$ is a scalar residual ratio, not a density matrix or an attainment assertion.

### 76.3. Finite refinement without a fixed-point assumption

**Lemma 76.3 (Same-state finite reuse).** If the preceding cap argument proves $r\le\bar r=\bar\rho u$, then the following are simultaneous admissible replacements in the same crossing inequality whenever all displayed domains hold:

$$
\begin{aligned}
w&=\bar r,&\chi&=\frac{2\bar r}{B_0+\bar r},&
\beta&=\frac{\sqrt{B_0-\bar r}-\sqrt8\sqrt{\bar r}}3,\\
g&=\beta-\sqrt\eta>0,&D_g&=\sqrt{g^2+4u},\\
\epsilon&=\min\left\{\sqrt{\frac{2u}{D_g(D_g+g)}},\frac{\sqrt s}{\beta}\right\}<\frac12,\\
z&=\sqrt2\,(\sqrt\eta/\beta)^{1/3}<1,&
\kappa&=\frac{(1-z)^2(1+4z+z^2)}{36(1+z+z^2)^2}.
\end{aligned}
$$

Proof. The same actual block satisfies $\|F\|^2\le r\le\bar r$. Apply the inherited sharp thermal spectral and graph-angle estimates to that upper bound. The trace-square estimate from Lemma 72.2 increases with $r$, so $|\operatorname{Tr}(LC)|^2/u\le2\bar r/(B_0+\bar r)$. These facts concern the same $S$; applying the inherited crossing coefficient with these parameters proves the claim. Every denominator, radical, positive gap and strict domain is verified on the entire cell. If a domain fails, this lemma certifies nothing on that cell.

For these parameters, minimization in $x\ge0$ gives the completed warm gain

$$
G_{\min}=\frac{\kappa a^2d}{d+\kappa b^2}.
$$

This is the minimum of the whole positive-part expression, including its zero region, by the same calculation as Lemma 76.2. If a directed lower bound on this gain exceeds $c-2$, the capped domain is empty. Otherwise apply Lemma 76.2 again and retain the smaller of every previously proved residual upper bound. The actual program makes at most three such updates. Induction on these finitely many proved bounds establishes validity; no limiting fixed point or assumed improved floor is involved.

For an unconditional energy gain, split into $E\le cu$ and $E>cu$. A checked conditional lower gain $g_c$ gives $E/u\ge2+\min(c-2,g_c)$ at every energy. A proved-empty capped range gives $E>cu$ and the conservative gain $c-2$. `warm0545.py` retains the earlier finite caps and sharp spectral input; `physical0545.py` then tries precisely three further caps with increments $1/1000$, $1/10000$, $1/100000$ above the successively proved floor. Accepted gains round downward to multiples of $10^{-9}$. All these caps and gains are $q$ independent. Inapplicable attempted bounds are discarded and another valid branch or subdivision is required.

### 76.4. Insertion into the signed cold bound and the full energy cover

In a possible closed energy bin $E/u\in[k_a,k_b]$, apply confinement with its actual upper cap $k_b$. Intersect the inherited combined residual upper bound $R_{k_b}$ with $\bar\rho u$. Intersect the dominant thermal residual $w$ with that new upper bound; use $t_{\min}=\sqrt{B_0-w}$ and intersect the trace-square estimate with $2R/(B_0+R)$. Every intersection bounds the same actual state and is $q$ independent on that cell.

Use the unchanged signed cold formula of Proposition 74.4 with the same-block product $\widehat Q_B$ in Proposition 75.4. Its literal signs, cold weights $256,16$ and $176,96$, finite thermal induction and positive high-block inverse remain unchanged. Only its thermal-bound provider is strengthened. The positive energy term stays the TOTAL contribution $\theta k_a u$. The common-state recovery term from §75.4 is included exactly once:

$$
\begin{aligned}
R_{\rm rec}(s,v)=\max\{&s(1-s)v^2(1-v)^2,\\
&sH_2(p_0,r_0)+(1-s)H_2(p_1,r_1),\\
&s\,d(p_0\Vert r_0)+(1-s)d(p_1\Vert r_1)\},\\
p_0&=1-(1-s)v,&r_0&=1-(1-s)v(2-v),\\
p_1&=sv,&r_1&=sv(2-v).
\end{aligned}
$$

Here $H_2$ is the unhalved squared Hellinger distance used in §75.4, $d$ is Bernoulli relative entropy, and endpoints use the inherited continuous extensions. For example the universal floor is
$C_{\rm cold}(s,q)+\theta E+\alpha[h(s)-H_s(u)+R_{\rm rec}(s,v)]$, with $H_s(u)=s h(u/s)+(1-s)h(u/(1-s))$. The signed alternative replaces only that cold estimate by the stated signed high-block argument.

The literal derivative of each applicable signed sufficient expression is enclosed over the ENTIRE closed $q$ interval $[109/2000,11/200]$. A nonnegative lower derivative permits lower-endpoint evaluation; otherwise direct interval evaluation uses the full interval. The residual ratio used in that derivative is the already certified constant for the entire cell and energy cap. Derivatives concern explicit sufficient expressions, not physical states or rounded program output. Earlier centered $s,v$ evaluation is retained for applicable unconfined signed bins, with derivative hulls at min/max crossings.

Each finite energy cover begins exactly at its proved $2+g$, has exact adjacent closed bins, and reaches a rational cut at most $4$ where the universal warm floor already exceeds $10^{-8}$. The inclusive unbounded tail starts there and includes all $E\ge4u$. A strictly excluded bin is recorded as `physical_exclusion`, with `floor=null`; it does not supply a fictitious deficit margin and is omitted from the minimum. All other accepted bins have a directed floor strictly above $10^{-8}$. An attempted branch with a failed domain accepts neither a floor nor an exclusion.

For $u=0$, use the raw/universal branches without forming $E/u$; $s=0$ and all zero-$v$ boundaries retain their full covers. On $s\le23/1000$, $E>1/3$, the inherited $q$-independent floor $\theta/3-\alpha h(23/1000)>10^{-7}$ applies. On $s\ge23/1000$, Theorem 45.2 gives $72/512125>10^{-7}$ on this $q$ range. The two applicable inherited all-energy sectors retain their original domains; the sector requiring $q\ge8/125$ is not used. These branches exhaust all states outside the finite small-$s$ partition.

### 76.5. Preserved failed-box evidence and its physical resolution

The original [failed-relaxation proof](../../wu-0545-physical-20261204/followup/proof-0545.txt), [exact obstacle](../../wu-0545-physical-20261204/followup/obstacle-0545.json) and source are preserved byte for byte. The earlier theorem in §75 and its accepted evidence are also unchanged. The historical statement that the target was unfinished describes that stage; the new result follows from an additional physical constraint and completed coverage.

For specificity, the failed closed scalar box has

$$
\begin{aligned}
s_0&=6267/5120000,&s&\in[s_0-10^{-12},s_0+10^{-12}],\\
v_0&=635640679779/10^{12},&v&\in[v_0-10^{-10},v_0+10^{-10}],\\
k_0&=2045483626773/10^{12},&E/u&\in[k_0-10^{-10},k_0+10^{-10}],\\
&&q&\in[109/2000,109/2000+10^{-10}].
\end{aligned}
$$

It lies in failure parent 6253, old strip 991 tile 6. The old sufficient lower functions have certified upper enclosures

$$
U\le-\frac{184691588294939}{7812500000000000000000},\quad
S\le-\frac{11857841923901201}{500000000000000000000000},\quad
T_{\rm tilted}\le-\frac{65814391497056434801}{250000000000000000000000},
$$

all below $-2\cdot10^{-8}$ throughout that box. These are upper bounds on sufficient LOWER expressions, not upper bounds on the physical deficit. They prove failure of those scalar sufficient expressions and of refinement alone for them. They never established a physical counterexample or matrix attainment. The approved same-state physical proof excludes density-matrix realizability of that box; finite reuse of its residual constraint also resolves the formerly unfinished neighboring cover. The old negative scalar evidence and the new positive physical theorem are therefore compatible. The approved local exclusion's original proof, checker and independent exact audit are included separately in the companion, without rerunning its search or accepted partition.

### 76.6. Exact coverage, accepted-prefix boundary and independent replay

The inherited primary partition has 58,907 old rectangles. Exact analytic transport of their stored accepted floors to $q=109/2000$ preserves 31,552 rectangles, with exact minimum

$$
\frac{2052774448108246725432228616664443745829}
{148089640059020105468750000000000000000000000000}>10^{-8}.
$$

The other 27,355 old parents have now all been replaced. At the saved physical-upgrade boundary, parents 0–6232 were already complete, and active parent 6233 already contained 1,527 accepted leaves with exactly 12 pending nodes. Those earlier numeric claims remain inherited and were not replayed. The old parent-journal bytes are an exact prefix of the final journal. The physical continuation completed 21,122 full parents from that boundary and accepted 23,541 NEW spatial leaves, with maximum new depth 24. The exact new area and occupation volume are

$$
A_{\rm new}=\frac{2907719670059}{6871947673600000},\qquad
V_{\rm new}=\frac{2907719670059}{13743895347200000000}.
$$

Together with preserved rectangles and previous replacements, the final small-$s$ area is exactly $23/1000$. The 23,541 new leaves consist of 19,779 finite-energy-plus-tail leaves, 3,431 all-energy warm leaves, and 331 refreshed all-energy warm leaves. Their 33,591 finite bins comprise 21,793 unconfined signed bins, 11,796 confined signed bins and two physically excluded bins. The exact new-leaf stored minimum is $10042708217646283/10^{24}$; the smaller global floor in §76.1 is inherited. The primary record reports 9,814 inapplicable attempted energy branches; these certified nothing and the completed partition supplies other valid proofs.

The independent audit at flight `75dc9011975d065548e7cb0b`, attempt 1, gives verdict `approve`, status `PASS_INDEPENDENT_SLAB_AUDIT_AND_NEW_ACCEPTED_REPLAY`. It streamed the original and continued journals, verified their exact hashes and chains, and reconstructed the dyadic pending-tree complement and every new accepted leaf, with exact area and closed energy adjacency. It checked same-state hypotheses, signed CAR/Gibbs algebra, boundary/large-energy/large-$s$ routing and all finite residual updates.

Crucially, it directly re-evaluated ALL 23,541 new accepted leaves with the reviewed exact author evaluator, without invoking the main worker, a search or any accepted-prefix evaluator. This replay checked 33,589 positive bins, 11,796 confined bins, both exclusions, 12,444 centered-bin fallbacks and 20,110 physical-gain records; its new-leaf binding digest is `1ab8052c1d5221d0c27828262cf3280b691a77b0308993be6535a4723968c7be`. The direct full new-leaf replay is independent audit execution of the reviewed evaluator; it is not a separately implemented full-slab arithmetic backend.

The separately implemented backend imports no author modules. It uses Fraction endpoint arithmetic rounded outward at $10^{-40}$, 60-term rational atanh logarithms with a remainder, and integer-power-verified square/cube roots. Its scope is representative WHOLE-CELL proofs: both physical exclusions, the first and last confined candidates and the confined candidate with smallest stored floor, an improved unconditional gain, both closed $q$ endpoints, and minimizer/junction/zero-positive-part root cases. It verifies 1,730 radical endpoints. It is not a full second-backend slab replay. The exact [audit result](../../wu-0545-physical-20261204/independent/result.json) and companion replay reports retain this distinction.

The stale string `IN_PROGRESS` in the preserved terminal checkpoint is not rewritten: `active=null`, `next_failure_index=27355`, matching terminal chains, slab `PASS` and `PASS_ALL_STATE_SLAB` establish completion. Likewise the primary proof/receipt's historical no-new-independent-replay statements predate the final review and remain untouched. This section attributes the later review to its actual artifacts.

Proof of Theorem 76.1. Transport bounds the preserved old rectangles. The inherited completed prefix and active-parent prefix bound their exact accepted regions. Lemmas 76.2–76.3 validate the finite new physical confinement and gains, and §76.4 inserts them into the same signed lower bound or excludes the actual energy domain. The exact tree and energy covers exhaust the remaining region, with no open endpoint. Every nonempty branch has a sufficient floor at least the global stored minimum strictly exceeding $10^{-8}$. The remaining boundary, high-energy and large-$s$ branches in §76.4 cover every other physical state. Homogeneous normalization gives the stated original-variable conclusion.

### 76.7. Reproducible source, local journals and exact identities

The [companion manifest](../../wu-0545-physical-20261204/manifest.json) binds the exact unmodified author sources, failed-box evidence, primary completion, approved local physical ingredient and terminal independent review. The compact publication checker uses these snapshots and existing #393/#401 source companions. Its default source/representative checks require no journal, network or live-checkout pin substitution. The optional full journal mode reads both exact journals IN PLACE, verifies structural coverage and directly replays only the new 23,541 leaves. It does not recompute the accepted historical prefix, run the author's search, or regenerate a large journal.

The complete continued primary journal remains local, immutable scientific evidence:

```text
/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/next-wu-below-0550-analytic-20261204/followup/resume-0545-parents.jsonl
bytes: 127725100
sha256: 86cba4c442700bb536dcb19f8a4f761c2a83f43f37b69af4a14d4c47f8cb6d91
parent chain: bb892c527e908713bedca3b97134aebfb07cac02f2dbe59abdff41d487b26d79
leaf chain: 6292de975886aa067a6bc81d1a1e06749830c768d0593a046a271729a68d9c50
```

The inherited 16,150,425-byte journal stays at the path and regeneration route in §75.8, SHA-256 `80482df2005bd0371b682dc7a5f0c0958bf5a90a44a16eb2d07064c2e9bfaa55`. Neither journal is copied into Git. An external full replay requires access to these exact accepted inputs; a hash alone cannot reconstruct or replace their data. The portable source and representative arithmetic checks are executable from the published small inputs alone. Checkpoint and immutable source hashes preserve the exact continuation boundary if the original persistent research layout is used.

| Preserved input | SHA-256 |
| --- | --- |
| `followup/proof-physical-integration.txt` | `06eae9bc0f764584b31252d625fbab63ed8cfc98a38dba66a1a3586f6de3678c` |
| `followup/slab-109_2000.json` | `76a802c3be58045f1ddc4e593cc9bbca53a63cde1649a75c1d274ef1bbc61228` |
| `followup/physical0545.py` | `e457c3f075d2ca5620386339cf0947ab9b5d5c86aff8ad6802250e92644e0bce` |
| `followup/proof-0545.txt` | `4504ce4fdaf6d0a27b5aaabe55c2cd6aa8d7663eef1d3fa6d960b529a4b3bb03` |

Use CPython 3.12 with assertions enabled, from the companion directory:

```sh
python3.12 -B check.py
python3.12 -B check.py --journal /absolute/path/resume-0545-parents.jsonl --old-journal /absolute/path/sharp-partition-0550.jsonl
```

The first command checks source identities, inherited portable AST binding and representative second-backend proofs against their preserved results. The second additionally checks journal identities and complete geometry, then runs the reviewed direct new-leaf evaluator; it does not run the old numerical cover. The publication adapter only supplies paths, pure function/module bindings and report destinations; immutable original checkers remain available alongside it. No generated build products or duplicate journal are part of the companion.

### 76.8. Attribution, formalization target and limits

The original problem is Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, arXiv:2610.33686v1, Conjecture 3.14 and its finite signed-spin sufficient formulation. The $q$ in this section is the occupation coordinate defined in §76.1. Recovery attribution remains §§74.10 and 75.8, including Junge–Renner–Sutter–Wilde–Winter, arXiv:1509.07127v3, and Sutter–Berta–Tomamichel, arXiv:1604.03023v3.

The residual confinement, same-state cold insertion and exact continuation are repository-derived research by the author Codex process. The approved local physical proof and final independent audit are separately identified in the manifest; publication packaging creates no additional independent perspective or formal proof. The exact prior source pin is `34b900aec76f4bb7ce3b52ea43657c10575ca253`, and #401 supplies the immediately preceding slice and same-block refinement. All previous manuscript bytes, theorem statements, failed-box evidence and atom IDs are preserved.

The formalization target for [Requests #1256, current comment](https://github.com/the-omega-institute/trureturing-requests/issues/1256#issuecomment-7412968684) is the closed upper-root lemma, its finite same-state reuse, literal signed-bound insertion and complete rational coverage implication with the explicit inherited hypotheses. Analytic/exact-interval acceptance here is not Lean/kernel verification, frozen ledger membership, an official Wu submission or an assertion about occupations outside the displayed slice. Unformalized claims remain in Theory's outstanding ledger.

## 追加锚（本行以下为增补区）

