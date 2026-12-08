# Wu cubic signed cold spectral transfer, continuation VI

The atomizer is generic-v1. This volume continues the original unequal-temperature
cubic problem from Continuation V. Existing text and numbering remain fixed, and
new sections extend the manuscript at the terminal anchor.
[Continuation V](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_V.md)

## 380. Closing the no-vacuum root band at the original odds

**Theorem 380.1 (The upper no-vacuum spectral range).** Use ordinary matrix
trace, natural logarithms, $p=3$, and occupation order $00,01,10,11$.
Put $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$, and retain
the original signed CAR jumps and parity
$$
 J_w=e\otimes I,\qquad J_c=Z\otimes e,\qquad \Pi=Z\otimes Z.
 \tag{380.1}
$$
The cube-root Gibbs odds are the fixed physical numbers $t_w=2$ and
$t_c=16$. Thus
$$
 \begin{gathered}
 \beta_w=3\log2,\quad \beta_c=12\log2,\quad
 D=\frac{\operatorname{diag}(1,8)}9\otimes
       \frac{\operatorname{diag}(1,4096)}{4097},\\
 \alpha=\alpha_3^*(12\log2)=\frac{255}{1456\log2},\qquad
 \gamma_w=\frac14,\quad \gamma_c=\frac9{16388}.
 \end{gathered}
 \tag{380.2}
$$
For a four-dimensional density $\rho$ define the original deficit
$$
 \begin{aligned}
 E_t(\rho)&=\gamma_t\bigl[\operatorname{Tr}\rho(t^3JJ^*+J^*J)
 -t^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^*)
 -t\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^*)\bigr],\\
 \Delta(\rho)&=E_2(\rho)+E_{16}(\rho)
 -\alpha\bigl[\operatorname{Tr}\rho\log\rho
                 -\operatorname{Tr}\rho\log D\bigr].
 \end{aligned}
 \tag{380.3}
$$
Here $(J,\gamma_t)=(J_w,\gamma_w)$ or $(J_c,\gamma_c)$ as appropriate;
continuous powers and $0\log0=0$ include every rank. Let
$H_{\rm nv}=\operatorname{span}\{u_1=|01\rangle,u_2=|10\rangle,
g=|11\rangle\}$. Every density supported on this subspace, with every
complex eigenframe and normalized ordered spectrum satisfying
$$
 0\le\lambda_0\le\lambda_1\le\lambda_2,\qquad
 \lambda_0+\lambda_1+\lambda_2=1,\qquad
 \lambda_2\ge\frac{117649}{15625}\lambda_1,
 \tag{380.4}
$$
obeys $\Delta(\rho)>1/10000$.

For $\lambda_1>0$ write, throughout this append,
$$
 (\lambda_0,\lambda_1,\lambda_2)=\frac{(s^3,1,h^3)}{T},
 \qquad T=1+s^3+h^3,\qquad 0\le s\le1.
 \tag{380.5}
$$
The new result is the entire closed band
$$
 \frac{51}{25}\le h\le\frac{19}{6},\quad 0\le s\le1,
 \qquad
 \frac{132651}{15625}\lambda_1\le\lambda_2
                       \le\frac{6859}{216}\lambda_1.
 \tag{380.6}
$$
It includes the rank-two edge $s=0$, the repeated-small-root wall $s=1$,
all complex phases, and all eigenframes at degeneracies. Joined to the
previous strip $49/25\le h\le51/25$ and the previous unbounded tail
$h\ge19/6$ of §§367–379, it proves (380.4), including rank one.
The proof and replay below recheck those prior pieces as well.

## 381. Exact attained reduction over every complex frame

**Lemma 381.1 (A two-dimensional compression gives the exact minimum).**
Set $z=(s,1,h)$, $m_i=z_i^3$, $S_1=\sum_i z_i$, $S_2=\sum_i z_i^2$.
For an orthonormal eigenframe $v_i$ define
$$
 x_i=|\langle g,v_i\rangle|^2,\quad
 y_i=|\langle u_1,v_i\rangle|^2,\quad
 a=\sum_i z_ix_i,\quad c=\sum_i z_i^2x_i,\quad q=\sum_i m_ix_i.
$$
The constants needed below are exact rationals:
$$
 \begin{gathered}
 \kappa=\alpha\log2=\frac{255}{1456},\quad
 (A_w,B_w,A_c,B_c)=\left(1,\frac12,\frac{576}{4097},\frac{36}{4097}\right),\\
 H_w=\frac74-3\kappa,\qquad
 H_c=\frac{36855}{16388}-12\kappa,\qquad Z_0=\frac{36873}{32768}.
 \end{gathered}
$$
Put
$$
 \begin{aligned}
 C&=(\gamma_w+\gamma_c)T+
 \alpha[T\log T-s^3\log(s^3)-h^3\log(h^3)-T\log Z_0],\\
 F&=C+H_c(T-q)-A_ca(S_2-c)-B_cc(S_1-a),\\
 d_i&=(H_w-H_c)m_i-(A_w-A_c)az_i^2-(B_w-B_c)cz_i.
 \end{aligned}
 \tag{381.1}
$$
Then the literal physical identity is
$$
 T\Delta(\rho)=F+\sum_i d_i y_i.
 \tag{381.2}
$$
Indeed the compressed signed jumps are $|u_1\rangle\langle g|$ and
$-|u_2\rangle\langle g|$. The cold sign cancels with its adjoint in
each directed mixed trace. The affine terms must still be evaluated
in four dimensions: $J^*J=I-JJ^*$, and the constant for each mode is
$\gamma_tT$, including physical jumps out of $H_{\rm nv}$. Also
$D_{gg}=1/Z_0$, $D_{u_1u_1}=D_{gg}/8$,
$D_{u_2u_2}=D_{gg}/4096$, so the full relative entropy is
$$
 -S(\rho)+\log Z_0+
 \beta_w\langle u_1,\rho u_1\rangle+
 \beta_c\langle u_2,\rho u_2\rangle.
$$
This proves (381.2) with both Gibbs fields and the intrinsic spectral
entropy intact.

Every $x$ in the closed probability simplex occurs. Rephase the columns
so the $g$ row is $\sqrt{x}$; the $u_1$ row ranges over all complex
unit vectors in $\sqrt{x}^{\perp}$, each extendible to a unitary frame.
Let $M_x$ be the Hermitian compression of $\operatorname{diag}(d_i)$
to that two-dimensional orthogonal complement. Its trace and determinant
are
$$
 b=\sum_i(1-x_i)d_i,\qquad
 e=\sum_i x_i d_jd_k,\quad\{i,j,k\}=\{0,1,2\}.
 \tag{381.3}
$$
The trace subtracts the $\sqrt{x}$ Rayleigh quotient; Cauchy–Binet
gives the determinant from complementary minors with squared moduli
$x_i$. Consequently
$$
 \min_{\text{complex frames at fixed }x}T\Delta
                  =F+\lambda_{\min}(M_x).
 \tag{381.4}
$$
The minimum is attained, including simplex faces and repeated roots.
No parity-even restriction or assumption about a boundary minimizer is
used. The actual parity remains (380.1).

## 382. An exact rational envelope for the original entropy

**Lemma 382.1 (Mass interpolation is a rigorous entropy lower envelope).**
For masses $u=h^3$, $v=s^3$, the function
$$
 f(u,v)=(1+u+v)\log(1+u+v)-u\log u-v\log v
$$
is concave. Its Hessian quadratic form is
$(a+b)^2/(1+u+v)-a^2/u-b^2/v\le0$ by Cauchy–Schwarz;
continuity includes $v=0$. Thus $C$ in (381.1) is separately concave
in the masses. On a root rectangle $[h_0,h_1]\times[s_0,s_1]$ put
$$
 w_0=\frac{h_1^3-h^3}{h_1^3-h_0^3},\quad w_1=1-w_0,\qquad
 v_0=\frac{s_1^3-s^3}{s_1^3-s_0^3},\quad v_1=1-v_0.
$$
If $C^-_{ij}\le C(h_i,s_j)$ are rational corner lower bounds, then
$$
 C\ge C_-:=\sum_{i,j=0}^1w_iv_jC^-_{ij}.
 \tag{382.1}
$$
This interpolates in the masses, not the roots.

Here is a reproducible exact specification of every corner. For
$1\le y\le2$ set $z=(y-1)/(y+1)$ and
$$
 L_{50}(y)=2\sum_{j=0}^{49}\frac{z^{2j+1}}{2j+1},\qquad
 L_{50}(y)\le\log y\le
 L_{50}(y)+\frac{2z^{101}}{101(1-z^2)}.
 \tag{382.2}
$$
The positive atanh series proves the bounds by replacing every tail
denominator by $101$. For any positive rational $x$, find the integer
$k$ and rational $y$ with $x=2^ky$, $1\le y<2$. Apply (382.2) to
$y$ and $2$, add $k[\log2]$, and reverse that product's endpoints when
$k<0$. If $[L_2,U_2]$ bounds $\log2$, use
$[\kappa/U_2,\kappa/L_2]$ for $\alpha$.

Form a rational interval for
$T\log T-h^3\log(h^3)-s^3\log(s^3)-T\log Z_0$,
setting the zero-mass term exactly to zero. Multiply by the interval
for $\alpha$ using the minimum and maximum of all four endpoint
products, then add $(\gamma_w+\gamma_c)T$. If $L$ is the resulting
lower endpoint, define
$$
 C^-_{ij}=2^{-72}\lfloor2^{72}L\rfloor.
 \tag{382.3}
$$
All operations, including downward rounding of negative numbers, are
rational. Equations (382.1)–(382.3) specify the entropy envelope with
no floating-point logarithms and no omitted spectral entropy term.

## 383. The exact sixteen closed rectangles

**Proposition 383.1 (The new cover has no missing boundary or seam).** Take
the adjacent intervals from the knot lists
$$
 h:\quad\frac{51}{25},\frac{13}{6},\frac73,\frac83,\frac{19}{6};
 \qquad s:\quad0,\frac18,\frac14,\frac12,1.
 \tag{383.1}
$$
Their Cartesian products are exactly the following sixteen rectangles;
every bracket is closed:

| Leaf | $h$ interval | $s$ interval |
|---|---|---|
| 1 | $[51/25,13/6]$ | $[0,1/8]$ |
| 2 | $[51/25,13/6]$ | $[1/8,1/4]$ |
| 3 | $[51/25,13/6]$ | $[1/4,1/2]$ |
| 4 | $[51/25,13/6]$ | $[1/2,1]$ |
| 5 | $[13/6,7/3]$ | $[0,1/8]$ |
| 6 | $[13/6,7/3]$ | $[1/8,1/4]$ |
| 7 | $[13/6,7/3]$ | $[1/4,1/2]$ |
| 8 | $[13/6,7/3]$ | $[1/2,1]$ |
| 9 | $[7/3,8/3]$ | $[0,1/8]$ |
| 10 | $[7/3,8/3]$ | $[1/8,1/4]$ |
| 11 | $[7/3,8/3]$ | $[1/4,1/2]$ |
| 12 | $[7/3,8/3]$ | $[1/2,1]$ |
| 13 | $[8/3,19/6]$ | $[0,1/8]$ |
| 14 | $[8/3,19/6]$ | $[1/8,1/4]$ |
| 15 | $[8/3,19/6]$ | $[1/4,1/2]$ |
| 16 | $[8/3,19/6]$ | $[1/2,1]$ |

Containment and adjacent knots already prove that their union is
(380.6). The replay also checks each rectangle's containment, every
pair's disjoint interiors, and the exact area sum
$$
 \sum_R(h_1-h_0)(s_1-s_0)=\frac{19}{6}-\frac{51}{25}
                         =\frac{169}{150}.
 \tag{383.2}
$$
These checks are sufficient independently: a finite union of closed
contained rectangles is closed; a missing point of the domain would
have a relative open neighborhood of positive area, contradicting
area equality and disjoint interiors. All four outer edges, all seams,
and the full closed simplex are therefore included.

## 384. Polynomial comparison on the full simplex

**Lemma 384.1 (Positive rational coefficients imply the physical gap).**
Let $\delta=1/10000$ and introduce homogeneous simplex variables
$x_0,x_1,x_2$, $S=x_0+x_1+x_2$. Keep $a,c,q$ as their linear moment
polynomials from §381. On each rectangle use its own $C_-$ and form
$$
 \begin{aligned}
 F_h={}&(C_--\delta T)S^2+H_c(TS-q)S
       -A_ca(S_2S-c)-B_cc(S_1S-a),\\
 D_i={}&(H_w-H_c)m_iS-(A_w-A_c)az_i^2-(B_w-B_c)cz_i,\\
 B_h={}&\sum_i(S-x_i)D_i,\qquad
 E_h=S\sum_i x_iD_jD_k,\quad\{i,j,k\}=\{0,1,2\},\\
 P_{\rm tr}={}&2F_h+B_h,\qquad
 P_{\rm det}=F_h^2+F_hB_h+E_h.
 \end{aligned}
 \tag{384.1}
$$
On $S=1$, these are the trace and determinant of
$(F_{\rm lower}-\delta T)I+M_x$, where $F_{\rm lower}$ replaces
$C$ by $C_-$ in (381.1). The true comparison matrix adds
$(C-C_-)I\ge0$. The simplex degrees of the two polynomials are $2,4$,
and their respective degrees in each root are at most $3,6$.

Write $p_{ijkef}$ for a coefficient of $x_0^ix_1^jx_2^kh^es^f$.
After $h=h_0+(h_1-h_0)t$, $s=s_0+(s_1-s_0)v$, the coefficient of
$x_0^ix_1^jx_2^kt^av^b$ is
$$
 c_{ijkab}=\sum_{e\ge a,f\ge b}p_{ijkef}
 \binom ea h_0^{e-a}(h_1-h_0)^a
 \binom fb s_0^{f-b}(s_1-s_0)^b.
 \tag{384.2}
$$
For $i+j+k=n$ convert to the simplex–Bernstein product basis with
coefficients
$$
 \beta_{ijkAB}=\frac1{\binom n{i,j,k}}
 \sum_{a\le A,b\le B}c_{ijkab}
       \frac{\binom Aa}{\binom ma}\frac{\binom Bb}{\binom mb}.
 \tag{384.3}
$$
The basis functions are
$\binom n{i,j,k}x_0^ix_1^jx_2^kB_A^m(t)B_B^m(v)$, where
$B_A^m(t)=\binom mA t^A(1-t)^{m-A}$.
Use $(n,m)=(2,3)$ for trace and $(4,6)$ for determinant.
Every basis factor is nonnegative on the closed domain, and the sum
of the product basis is one. Hence strict positivity of every
$\beta$ gives $P_{\rm tr}>0$, $P_{\rm det}>0$ everywhere, including
every face. A Hermitian $2\times2$ matrix with positive trace and
determinant has two positive eigenvalues. By (381.4) this gives
$\Delta(\rho)>\delta$.

## 385. Reproducible rational certificate and its exact signs

**Theorem 385.1 (All 13,296 new-band coefficients are positive).** For
each leaf the coefficient counts in (384.3) are
$\binom42(3+1)^2=96$ for trace and
$\binom62(6+1)^2=735$ for determinant. Over the sixteen leaves there
are $1,536$ trace and $11,760$ determinant coefficients. Their exact
global minima are
$$
 \min\beta_{\rm tr}=
 \frac{82495371174291078867672187191471}
      {67162541530946396487680000000000}>1,
 \tag{385.1}
$$
$$
 \min\beta_{\rm det}=
 \frac{147436780529147344005828214979652698779611474346875564558041625861}
      {73905061640537694662102285238479962773778962841600000000000000000000}
 >\frac1{1000}.
 \tag{385.2}
$$
Thus §§381–384 prove the complete new closed band (380.6).

The following is the complete algorithm implemented by the supplied
standard-library Python replay; it uses `fractions.Fraction` throughout.

1. Store a polynomial as a sparse map from the five nonnegative
   exponents $(i,j,k,e,f)$ to a rational. Add by collecting equal
   exponents, multiply by convolution, and remove zero coefficients.
2. Enumerate the sixteen boxes in §383 in $h$-major, then $s$-major
   order. Compute the four corners by (382.2)–(382.3), assemble $C_-$
   by (382.1), and construct both polynomials (384.1).
3. Apply the exact affine substitution (384.2). Assert every monomial
   has the specified simplex degree and no root degree exceeds $m$.
   Enumerate every $i,j,k\ge0$ with $i+j+k=n$, and every
   $0\le A,B\le m$, treating absent monomials as zero. Compute
   (384.3); assert the full count and strict positivity of every entry.
4. Independently reverse-expand every basis factor. The coefficient
   of $t^{A+r}$ in $B_A^m(t)$ is
   $\binom mA\binom{m-A}r(-1)^r$; use the same formula in $v$ and
   restore the simplex multinomial. Collect every resulting monomial,
   remove zeros, and assert exact dictionary equality with the entire
   substituted original polynomial. This is done for every leaf and
   both polynomials.
5. Record each box, all four rational corner lower bounds, coefficient
   counts, exact minima and their indices, and reconstruction success.
   Fingerprint the sorted rows $[i,j,k,A,B,\operatorname{str}(\beta)]$
   using SHA-256 of compact JSON with separators `(',',':')`.
   Check containment, all pairs of interiors, and the exact area as
   in §383. Aggregate the minima and counts in (385.1)–(385.2).

These steps specify finite exact operations, not a sampled numerical
test. All simplex points and complex phases are covered through §381.
The input `../wu/replay.py` is self-contained: it reads no input files,
repositories or external packages, and makes no subprocess or network
calls. From this publication's persistent directory, reproduce with
`python3 -B ../wu/replay.py > replay-output.json`. In the runner artifact
directory, the identical attached script is `replay.py`, so use
`python3 -B replay.py > replay-output.json` there instead.

## 386. Rechecking the prior strip and the unbounded tail

**Proposition 386.1 (The prior pieces join to the new band without a gap).**
The replay embeds the twenty-two closed boxes for
$[49/25,51/25]\times[0,1]$ from the prior certificate. It checks their
containment, pairwise disjoint interiors, and total area $2/25$, as
well as all $18,282$ strictly positive coefficients and full reverse
reconstruction by the algorithm in §385. The same closed-cover
argument proves that whole strip.

For clarity, the unbounded-tail certificate is rederived here. If
$S_\rho=-\sum_i\lambda_i\log\lambda_i$, Jensen's inequality for
$-\log$ gives
$$
 S_\rho\ge-\log\sum_i\lambda_i^2\ge1-\sum_i\lambda_i^2.
$$
The first two atanh terms give $\log2\ge56/81$. With $u=Z_0-1>0$,
integration of $1/(1+t)=1-t+t^2-t^3/(1+t)$ gives
$\log Z_0\le u-u^2/2+u^3/3$. Consequently
$$
 \begin{gathered}
 C\ge\left(\frac{11}{50}+\epsilon_0\right)T
                         +\alpha S_\rho T,\\
 \epsilon_0=\frac{186858749995084240683}
                  {293836119197890484633600}>0.
 \end{gathered}
 \tag{386.1}
$$
The atanh tail also gives
$$
 \log2\le\frac23+\frac2{81}
              +\frac2{5\cdot3^5}\frac98<\frac{25}{36}.
$$
Thus $\alpha\ge a_*=(36/25)\kappa$, and
$$
 C\ge\left(\frac{11}{50}+\epsilon_0\right)T
          +a_*\frac{T^2-\sum_i m_i^2}{T}.
 \tag{386.2}
$$
In (384.1) replace $C_-$ by $(11/50)T$ and $\delta$ by $1/50$;
call the resulting first polynomial $F_0$, retaining $D_i,B_h,E_h$.
After multiplying the improved comparison matrix by $T>0$, form
$$
 \begin{aligned}
 F_+&=TF_0+a_*(T^2-\sum_i m_i^2)S^2,\qquad B_+=TB_h,\\
 P_{+,\rm tr}&=2F_++B_+,\qquad
 P_{+,\rm det}=F_+^2+F_+B_++T^2E_h.
 \end{aligned}
 \tag{386.3}
$$
Substitute $h=19/6+t$, $t\ge0$. Keep the power basis $t^a$, the
degree-$n$ simplex basis, and the degree-$12$ Bernstein basis in $s$.
For substituted monomial coefficients $c_{ijkaf}$ the conversion is
$$
 \beta_{ijkab}=\frac1{\binom n{i,j,k}}
               \sum_{f\le b}c_{ijkaf}\frac{\binom bf}{\binom{12}f}.
 \tag{386.4}
$$
Every coefficient is included, with missing monomials zero. Exact
arithmetic and full reverse reconstruction give

| Polynomial | Simplex degree | $t$ degree | Count | Minimum |
|---|---|---|---|---|
| Trace | 2 | 6 | 546 | $15583083/59652320$ |
| Determinant | 4 | 12 | 2,535 | $15583083/596523200$ |

All coefficients are strictly positive. The $t^0$ terms are positive
on the whole closed simplex and $s\in[0,1]$, while the terms of higher
$t$ power are nonnegative. This certifies every $h\ge19/6$, with no
upper cutoff. Keeping the reserve $\epsilon_0T$ in the unscaled
matrix yields the stronger tail estimate
$\Delta>1/50+\epsilon_0$ for $\lambda_1>0$.

## 387. Completion of the closed-cone argument

**Corollary 387.1 (Rank one and both joining walls are included).** The
three closed domains
$$
 [49/25,51/25]\times[0,1],\quad
 [51/25,19/6]\times[0,1],\quad
 [19/6,\infty)\times[0,1]
$$
cover every $h\ge49/25$, $0\le s\le1$, including both common walls.
Since $(49/25)^3=117649/15625$, this is exactly (380.4) when
$\lambda_1>0$.

If $\lambda_1=0$, the density is rank one. In any chosen eigenframe,
approximate it by normalized spectra
$(\varepsilon,\varepsilon,1-2\varepsilon)$ with
$\varepsilon\downarrow0$. For sufficiently small $\varepsilon$
these belong to the tail. Finite-dimensional continuity of the
powers and entropy gives
$\Delta\ge1/50+\epsilon_0>1/10000$ at rank one.
This completes the proof of Theorem 380.1. The single replay rechecks
$13,296+18,282+3,081=34,659$ positive coefficients, all thirty-eight
finite leaves, and both unbounded-tail polynomials.

## 388. A full-density neighborhood and faithful states

**Corollary 388.1 (The original deficit stays strictly positive nearby).**
Let $\rho$ satisfy Theorem 380.1, and let $\sigma$ be any complex
four-dimensional density, with
$$
 \eta=\|\sigma-\rho\|_1\le10^{-18}.
$$
Then
$$
 \Delta(\sigma)>\frac9{100000}.
 \tag{388.1}
$$
Here $\|\cdot\|_1$ is the full trace norm, without a factor $1/2$.
For positive contractions $A,B$ and $0<a<1$, operator monotonicity
and the scalar bound $(b+d)^a\le b^a+d^a$ give
$$
 \|A^a-B^a\|_{\rm op}\le\|A-B\|_{\rm op}^a\le\eta^a.
$$
Indeed use $A\le B+dI$ and functional calculus for $B+dI$, then
interchange $A,B$. Telescoping each directed mixed trace bounds its
variation by $4(\eta^{1/3}+\eta^{2/3})$. The sum of their coefficients
is $A_w+B_w+A_c+B_c=3/2+612/4097<2$. The affine energy variation is
at most $(9/2)\eta$, since the identity term cancels between states.

The ordered eigenvalue laws have total variation $q\le\eta/2$.
Maximal coupling gives
$|S(\sigma)-S(\rho)|\le h_2(q)+q\log3\le4\sqrt\eta$:
use $-q\log q\le\sqrt q$,
$-(1-q)\log(1-q)\le q$, and $\log3<2$.
As $\|\log D\|_{\rm op}<12$ and $\alpha<1/2$, a uniform bound is
$$
 |\Delta(\sigma)-\Delta(\rho)|
 \le12\eta+8(\eta^{1/3}+\eta^{2/3})+2\sqrt\eta.
 \tag{388.2}
$$
At the stated radius this is at most the exact rational
$$
 \frac{12}{10^{18}}+\frac8{10^6}+\frac8{10^{12}}+
 \frac2{10^9}<\frac1{100000}.
$$
Subtracting from Theorem 380.1 proves (388.1). In particular
$$
 \sigma_\varepsilon=(1-\varepsilon)\rho+\varepsilon D,
 \qquad 0<\varepsilon\le\frac1{2\cdot10^{18}},
 \tag{388.3}
$$
is faithful, satisfies $\sigma_\varepsilon\ge\varepsilon D>0$,
and has $\|\sigma_\varepsilon-\rho\|_1\le2\varepsilon$.
The neighborhood allows arbitrary vacuum occupation, coherences and
complex frames; only its center is required to be in the stated cone.

## 389. The unhalved homogeneous original physical deficit

**Proposition 389.1 (Exact return to Wu's original observable).** For $X\ge0$
put $G=D^{1/6}$, $Y=GXG$, and $T_X=\operatorname{Tr}Y^3$. Define
$$
 K_V(X)=\tfrac12\{V^*V,X\}-V^*XV,\qquad
 \mathcal L=\sum_{t=2,16}\left[
 \frac2{1+t^3}K_J+\frac{2t^3}{1+t^3}K_{J^*}\right],
 \tag{389.1}
$$
with the original $J_w,J_c$. For $X\ne0$, the full homogeneous cubic
deficit is exactly
$$
 \begin{aligned}
 \mathcal D(X)={}&\frac98\operatorname{Tr}(Y^2G\mathcal L(X)G)\\
 &-\alpha\left[\operatorname{Tr}(Y^3\log Y^3)-T_X\log T_X
                         -\operatorname{Tr}(Y^3\log D)\right]\\
 ={}&T_X\Delta(Y^3/T_X).
 \end{aligned}
 \tag{389.2}
$$
To check the coefficients, $GJG^{-1}=t^{-1/2}J$ gives
$$
 G\mathcal L_t(X)G=\frac2{1+t^3}\left[
 \tfrac12\{J^*J,Y\}+\tfrac{t^3}2\{JJ^*,Y\}
                 -tJ^*YJ-t^2JYJ^*\right].
$$
Multiply by $Y^2$, take the trace and use cyclicity. The factor $9/8$
then gives $T_XE_t$, since $\gamma_t=9/[4(1+t^3)]$.
Scaling the logarithm gives precisely the entropy in (389.2).
Hence the cone implies $\mathcal D(X)>T_X/10000$, and its full-density
neighborhood implies $\mathcal D(X)>9T_X/100000$.
For every faithful $\sigma$ in §388,
$$
 X=D^{-1/6}\sigma^{1/3}D^{-1/6}>0
$$
is a positive invertible original observable with $T_X=1$ and the
stated strict deficit. All positive scalar multiples retain the sign,
as $\mathcal D(cX)=c^3\mathcal D(X)$. The zero observable has deficit
zero. No normalization factor or halving of the physical deficit is
suppressed.

## 390. A new interior complex example, reproducibility and attribution

**Proposition 390.1 (The new band contains spectra outside both adjacent pieces).**
Take $s=1/2$, $h=5/2$, so the normalized spectrum is
$(1,8,125)/134$. Let $U_{jk}=\omega^{jk}/\sqrt3$ for $j,k=0,1,2$,
$\omega=e^{2\pi i/3}$, with rows $(u_1,u_2,g)$.
This complex Fourier frame has $x=(1/3,1/3,1/3)$. Its distinct spectrum
lies strictly inside the newly filled band, outside the prior
$[49/25,51/25]$ strip and $h\ge19/6$ tail. Its mixtures (388.3)
give faithful original observables by §389. Disjointness from every
other prior sufficient sector is not asserted.

The replay additionally checks the signed four-dimensional CAR and
parity identities and the physical reduction, compression trace and
compression determinant on fifteen rational or Gaussian-rational
fixtures, including five complex frames. Those fixture checks verify
the formulas; the complete rational polynomial certificates prove
continuum positivity. Its JSON output records `PASS`, all corner
envelopes, leaf minima and indices, fingerprints, full reconstruction,
both covering checks, the tail reserve and the full-density modulus.

Jinsong Wu retains attribution for Conjecture 3.14, Remark 3.15 and the
original coefficient, generator and entropy in arXiv:2610.33686v1,
especially (2.1), (2.4), (3.20)–(3.22) and (3.54)–(3.55).
The attained compression, rational logarithm intervals, polynomial
methods and prior strip/tail are reused from Wu V §§367–379 and the
round-21 certificate. The new contribution is the exact sixteen-leaf
full-band bridge, its signs and full reconstruction, and the resulting
continuous connection of the old strip to the old tail.

## 391. The entire no-vacuum spectrum at the original unequal temperatures

**Theorem 391.1 (All complex no-vacuum densities).** Fix the original signed
two-mode cubic functional of §380 at Gibbs root odds $2,16$.
For every positive semidefinite density supported on
$\operatorname{span}\{|01\rangle,|10\rangle,|11\rangle\}$, the true deficit
satisfies $\Delta>1/10000$. The conclusion holds for every complex eigenframe.
All densities within trace norm $10^{-18}$ of this set have
$\Delta>9/100000$ in the original physical model.

Proof. For $\lambda_1>0$, the ordered spectral roots satisfy $h\ge1$ and
$0\le s\le1$ in the notation of §380. §§383–387 already give the bound for
$h\ge49/25$. For $1\le h\le49/25$, use the mass interpolation,
rational corner enclosures, and polynomials of §§382–385, with the same
margin $\delta=1/10000$. Use the Cartesian product of consecutive
intervals from the knot lists
$$
\begin{aligned}
 h&\in\{1,5/4,3/2,7/4,19/10,48/25,97/50,39/20,49/25\},\\
 s&\in\{0,1/16,3/32,7/64,1/8,5/32,3/16,1/4,1/2,1\}.
\end{aligned}
$$
The 72 closed rectangles have pairwise disjoint interiors and total
area $24/25$. On every rectangle expand the trace polynomial in the
degree-2 simplex basis and degree-3 Bernstein bases in the two rescaled
roots. Expand the determinant in the degree-4 simplex basis and
degree-6 Bernstein bases in the roots. Use the same coefficient
conversion and exact backward reconstruction as in §385.

The 6,912 trace coefficients have exact minimum
$$
 \frac{641363565963880981723151814971467}
      {628873502473189221870946222080000}.
$$
The 52,920 determinant coefficients have exact minimum
$$
 \frac{34010242186580012048888571816380248652326809252706720746511325510109}
      {12489955417250870397895286205303113708768644720230400000000000000000}.
$$
Both minima are strictly positive. These numbers use the lower endpoint
rounded down on the denominator $2^{72}$ at each corner as in §382.
Backward expansion reconstructs every ordinary coefficient on each
rectangle. Positivity implies the shifted lower comparison matrix is
positive definite, giving $\Delta>1/10000$ on the entire added closed band.
The result includes $h=1$, $s=0$, and $s=1$. Rank one follows from the
tail argument of §387. The neighborhood follows from the same uniform
modulus in §388. The normalized and homogeneous forms are related by the
exact identity of §389.

The two finite bands, inherited strip and unbounded tail give 94,491
positive rational coefficients in total. The stated temperature pair,
cubic exponent, and no-vacuum subspace specify this result.
[Wu, arXiv:2610.33686v1, (3.54)–(3.55)](https://arxiv.org/abs/2610.33686v1)

## 追加锚（本行以下为增补区）

## 392. Opening the vacuum on an entire complex orbit

Fix the original signed cubic functional at Gibbs root odds $(2,16)$,
with the normalization in (389.2). Order the physical occupations
$00,01,10,11$. Thus $J_w=E_{02}+E_{13}$ and $J_c=E_{01}-E_{23}$,
and the Gibbs density is
$D=\operatorname{diag}(1,4096,8,32768)/36873$.
For $0\le a\le2$ and $U\in U(3)$ set
$$
A=U\operatorname{diag}(a,16,2)U^*,\qquad
Y=A\oplus[32],\qquad T=a^3+36872,\qquad \rho=Y^3/T .
$$
Use $\rho_0=\operatorname{diag}(a^3,4096,8,32768)/T$ for the
diagonal member and $d(U)=3-\sum_{i=0}^2|U_{ii}|^2$.

**Theorem 392.1 (A quantitative full-rank orientation bound).**
For every such parameter and complex frame, the actual deficit satisfies
$$
 T[\Delta(\rho)-\Delta(\rho_0)]
 \ge\frac{15130223}{8947848}(2-a)d(U)\ge0,
 \qquad
 \Delta(\rho)\ge0 .
\tag{392.1}
$$
Equality in $\Delta(\rho)\ge0$ holds exactly at $\rho=D$. At $a=1$,
$$
 \Delta(\rho)\ge\frac{14119551}{5113056\cdot36873}\,d(U).
\tag{392.2}
$$
Every member with $a>0$ has full rank. The orbit allows all three
complex coherences in the $00,01,10$ block.

## 393. Isospectral cancellation and the orientation polynomial

**Lemma 393.1 (Exact CAR moment reduction).** Let
$b_i=A_{ii}$, $c_i=(A^2)_{ii}$ and $m_i=(A^3)_{ii}$ for $i=0,1,2$,
and put $W=m_0+m_1$, $Q=m_0+m_2$. The unnormalized mode energies are
$$
\begin{aligned}
 T E_w(\rho)
 &=\frac14\bigl[T+7W-4(c_0 b_2+32c_1)-2(b_0c_2+1024 b_1)\bigr],\\
 T E_c(\rho)
 &=\frac9{16388}\bigl[T+4095Q-256(c_0b_1+32 c_2)
                          -16(b_0c_1+1024 b_2)\bigr].
\end{aligned}
\tag{393.1}
$$
Write $F(U,a)=T[E_w(\rho)+E_c(\rho)]
-(765/1456)W-(765/364)Q$. Then
$$
 T[\Delta(\rho)-\Delta(\rho_0)]=F(U,a)-F(I,a).
\tag{393.2}
$$

Proof. In the literal signed formula the two directed mixed terms
of mode $t$ are
$\operatorname{Tr}(Y^2 JYJ^*)$ and
$\operatorname{Tr}(YJY^2J^*)$, with coefficients
$-t^2$ and $-t$. Every cross term between the two matrix units of
either jump contains an entry joining the scalar $11$ block to
the other block, so it vanishes. The two occupation moments and
the diagonal mixed terms give (393.1). For example, the cold
mixed terms are $c_0b_1+32c_2$ and $b_0c_1+1024b_2$.
The states are isospectral and
$$
 \operatorname{Tr}(Y^3\log D)
   =(15T-3W-12Q)\log2-T\log36873 .
$$
In the difference of full relative entropies only these field
pairings remain. At $\alpha=255/(1456\log2)$ they give (393.2).

**Lemma 393.2 (Exact quadratic on the permutation simplex).** Let
$P_{ij}=|U_{ij}|^2$ and let $r=(a,16,2)$. Then
$b_i=\sum_jP_{ij}r_j$, $c_i=\sum_jP_{ij}r_j^2$ and
$m_i=\sum_jP_{ij}r_j^3$. Write
$P=\sum_{j=0}^5 z_j\Pi_j$ by the finite Birkhoff theorem, in
lexicographic order of the permutations assigning root indices
to rows. Over the whole simplex, (393.2) equals
$$
 \sum_i C_{ii}(a)z_i^2+2\sum_{i<j} C_{ij}(a)z_i z_j,
\tag{393.3}
$$
where each $C_{ij}$ has degree at most three in $a$.

Proof. The moments follow from functional calculus, including at
repeated roots. For the Birkhoff decomposition, Hall's inequality
for positive entries follows from the unit row and column sums.
Subtract the smallest entry of a positive perfect matching and
renormalize. This removes a positive entry at each step before
termination. Insert the moment formulas into (393.1). The only
products are first by second moments and all other terms are
affine in $z$. Homogenize using $\sum_j z_j=1$. For an explicit
coefficient formula, write $\mathcal Q(P)=F(P,a)-F(I,a)$ with
$F$ evaluated by moments as in Lemma 393.1. Then
$$
 C_{ii}=\mathcal Q(\Pi_i),\qquad
 C_{ij}=2\mathcal Q((\Pi_i+\Pi_j)/2)
         -[\mathcal Q(\Pi_i)+\mathcal Q(\Pi_j)]/2 \quad(i<j).
\tag{393.4}
$$

## 394. Exact certificate and equality

**Proposition 394.1 (Bernstein bounds on the twenty orientation terms).**
The exceptional entries of (393.4) are
$$
\begin{aligned}
 C_{00}&=0,\\
 C_{05}&=(2-a)(16252799a^2+22063166a+60520892)/11930464,\\
 C_{55}&=(2-a)(7304951a^2+22063166a+96312284)/5965232 .
\end{aligned}
$$
For the other eighteen, the minimum of the four degree-three
Bernstein coefficients in $a/2$ is given below. Each listed pair
uses the same value.
$$
\begin{array}{c|l}
\text{minimum}&(i,j)\\ \hline
987721545/213044 &(0,1),(0,4),(1,5),(4,5)\\
391892286/53261 &(0,2),(0,3),(2,5),(3,5)\\
987721545/106522 &(1,1),(1,4),(4,4)\\
120453753/12532 &(1,2),(1,3),(2,4),(3,4)\\
811853340/53261 &(2,2),(2,3),(3,3)
\end{array}
\tag{394.1}
$$
At $a=1$ the minimum of the twenty entries other than $C_{00}$
equals $14119551/1704352$.

Proof. These are rational substitutions of the six triples
$(a,16,2),(a,2,16),(16,a,2),(16,2,a),(2,a,16),(2,16,a)$ in
(393.1) and (393.4). For a power vector $(p_0,p_1,p_2,p_3)$ in
$a$ the four coefficients, in increasing order, are
$$
 p_0,\quad p_0+\tfrac23 p_1,\quad
 p_0+\tfrac43p_1+\tfrac43p_2,\quad
 p_0+2p_1+4p_2+8p_3 .
$$
Expansion in the Bernstein basis reconstructs each polynomial.
Evaluation of the same power vectors at one gives the stated
minimum, attained by $C_{05}$. The exact replay verifies the
polarization identities, all 84 coefficients and the backward
reconstruction.

Proof of Theorem 392.1. Put $k=15130223/2982616$. The exceptional
factorizations and (394.1) give $C_{ij}\ge k(2-a)$ for
$(i,j)\ne(0,0)$. The nonnegative Bernstein basis sums to
one on $[0,1]$. Equation (393.3) is thus at least
$k(2-a)(1-z_0^2)$, and $d(U)\le3(1-z_0)\le3(1-z_0^2)$.
At $a=1$ use the stated minimum in place of $k(2-a)$ to
obtain (392.2). Continuation III, Lemma 143.1, supplies the
strict tensorized diagonal inequality for $\rho_0$, including
boundary laws. Its coefficient exceeds $\alpha$, so the
diagonal deficit is positive when $a\ne1$. At $a=1$,
$d(U)=0$ implies $P=I$ and $\rho=D$. This proves equality and
includes the endpoint $a=2$.

## 395. A physical interior witness

**Proposition 395.1 (A coherent opening in the residual spectral box).**
For a real $x$ and a unit phase $h$, let $R_{ij}(x,h)$ act as the
identity off coordinates $i,j$ and there use the matrix
$$
\begin{pmatrix}
 (1-x^2)/(1+x^2)&-2x\overline h/(1+x^2)\\
 2xh/(1+x^2)&(1-x^2)/(1+x^2)
\end{pmatrix}.
$$
The path $U(a)=R_{01}(a/200,1)R_{02}(a/4,1)R_{12}(a/200,i)$
opens the vacuum from the no-vacuum state at $a=0$ and satisfies
(392.1) on the entire interval. At $a=1$ the state is faithful
with normalized ordered root ratios $(2,1,1/8,1/16)$. Its
distance in full trace norm from every no-vacuum state exceeds
$1654/10^7$, and a nonzero imaginary product of its three
coherences prevents a real form by diagonal rephasing.

Proof. At zero the rotations are identities. At $a=1$ the first
and third rotations have cosine and sine
$(39999/40001,400/40001)$ and the second has $(15/17,8/17)$.
Direct Gaussian-rational multiplication gives
$$
 \rho_{00}=\frac{2256717812247260160737}{27282848434334156218176297},
 \qquad
 \Im(\rho_{01}\rho_{12}\rho_{20})
 =-\frac{5697478670938880000000}{66540291317437980610800858523573}.
$$
The two-outcome vacuum measurement gives distance at least
$2\rho_{00}>1654/10^7$. These ordered roots lie in the residual
box of Continuation III, §136, with small-root ratio $1/2$.
They lie below the lower slab endpoint of Continuation V, §365.
Since $a=1$ is isospectral with $D$, the Gibbs field difference
in (393.2) gives the exact entropy penalty of this witness.

For every $a>0$, $X=D^{-1/6}\rho^{1/3}D^{-1/6}$ is a positive
invertible observable. Proposition 389.1 gives
$\mathcal D(X)=\Delta(\rho)$ for this normalization, with the
unhalved original energy. Positive rescaling multiplies that
deficit by the cube of the scale.

## 396. Provenance of the full-rank vacuum extension

The theorem uses the original family in arXiv:2610.33686v1 and the
physical normalization of §§380 and 389. It joins the
no-vacuum result of §391 along paths with $U(0)=I$ and proves
an independent orbit comparison for the full-rank part.
Its hypotheses retain the occupation eigenline $11$ and the
specified root values. Unrestricted coherent full-rank
positivity remains open.

The Codex CLI derivation used Theory
a4c448de386881d528d820b7f3c774fec2ceb82b, main
09fc31286a7ac791a9777f02bca7f1c99af95abd and Mathlib
56a005855ea17e0b0958f73ec801ae140b0a1679. The rational replay
covers the coefficient table and the four Gaussian-rational
matrix fixtures at $a=0,1/3,1,2$. The generated rational table
has SHA-256 `cefcd87de541639dff919a3ebbd7e54ea14c7662c3ba5a8e4f6f81ac9742339e`.
Run the replay with Python 3.12 to regenerate it using only the
standard library. [Replay](../../wu-vacuum-orientation-20261207/replay.py) · [Certificate](../../wu-vacuum-orientation-20261207/certificate.json)

## 追加锚（本行以下为增补区）

## 397. Opening the full-rank vacuum family in three spectral directions

**Theorem 397.1 (Closed spectral box with arbitrary complex orientation).**
Use the original signed $(2,16)$ cubic deficit $\Delta$ from §§389 and 392.
Let
$$
 b\in[159/10,161/10],\qquad c\in[19/10,21/10],\qquad
 d\in[319/10,321/10],\qquad 0\le a\le c .
$$
For arbitrary $U\in U(3)$ let
$A=U\operatorname{diag}(a,b,c)U^*$, $Y=A\oplus[d]$,
$T=a^3+b^3+c^3+d^3$, $\rho=Y^3/T$, and
$\rho_0=\operatorname{diag}(a^3,b^3,c^3,d^3)/T$.
With $d_U=3-\sum_{i=0}^2|U_{ii}|^2$,
$$
 T[\Delta(\rho)-\Delta(\rho_0)]
    \ge \frac43(c-a)d_U,\qquad \Delta(\rho)\ge0 .
\tag{397.1}
$$
Equality in the last bound holds exactly at the Gibbs state.
In the stated parameterization this means diagonal $U$ and
$(a,b,c,d)=s(1,16,2,32)$ with $319/320\le s\le321/320$.
The endpoints $a=0$ and $a=c$ are included.

Proof. With the first three diagonal moments
$r_i=A_{ii}$, $s_i=(A^2)_{ii}$ and $m_i=(A^3)_{ii}$, let
$W=m_0+m_1$, $Q=m_0+m_2$. Write
$g_w=1/4$, $g_c=9/16388$, $f_w=765/1456$ and $f_c=765/364$.
The directed mixed-power traces of the warm jump are
$s_0r_2+ds_1$ and $r_0s_2+d^2r_1$, and those of the
literal signed cold jump are $s_0r_1+ds_2$ and $r_0s_1+d^2r_2$.
For each jump the cross terms contain a zero entry connecting
the first three occupations with the scalar last block.
Consequently the two energy numerators are
$$
 \begin{aligned}
 T E_2 &= g_w[T+7W-4(s_0r_2+ds_1)-2(r_0s_2+d^2r_1)],\\
 T E_{16} &= g_c[T+4095Q-256(s_0r_1+ds_2)-16(r_0s_1+d^2r_2)] .
 \end{aligned}
\tag{397.2}
$$
The exact isospectral comparison in (393.2) then applies
with these moments, since $\log D$ has the same Gibbs fields
and $\rho,\rho_0$ have the same full intrinsic entropy.
Let $H(U)=T[\Delta(\rho)-\Delta(\rho_0)]$.
As in Lemma 393.2 the bistochastic matrix $|U_{ij}|^2$
decomposes over the same six permutations and $H$ is the
homogenized quadratic with coefficients $C_{ij}$ determined
by (393.4) and (397.2).

By Proposition 398.1, all $C_{ij}\ge4(c-a)$ except $C_{00}=0$.
If $z_0$ is the probability of the identity permutation,
$H(U)\ge4(c-a)(1-z_0^2)$ and $d_U\le3(1-z_0^2)$.
Continuation III, Lemma 143.1, gives the strict signed
diagonal inequality at the original odds, including zero
masses. Its equality is Gibbs. Thus the isotropic comparison
is nonnegative and equality requires $\rho_0=D$. There
the roots are proportional to the strictly ordered Gibbs
roots and $c-a>0$. Then $d_U=0$, so $U$ is diagonal.
The box bounds yield exactly the stated interval for $s$.
At $a=c$ the strictly positive diagonal deficit gives
strict positivity of $\Delta(\rho)$.

## 398. Exact Bernstein certificate through the repeated-root wall

**Proposition 398.1 (Positive coefficients after wall division).**
The coefficients from (397.2) satisfy $C_{00}=0$.
For $(i,j)=(0,5),(5,5)$ one has $C_{ij}=(c-a)q_{ij}$,
where
$$
 \begin{aligned}
 q_{05}&=(3967a^2+1055ac-401c^2)/2912
          +(d-b)[18(d+b)+288(a+c)]/4097,\\
 q_{55}&=[1783(a^2+c^2)+1055ac]/1456
          +(d-b)[36(d+b)+576(a+c)]/4097 .
 \end{aligned}
$$
On the closed unit cube with coordinates $(x,u,v,w)$ given
by $a=cx$, $b=(159+2u)/10$, $c=(19+2v)/10$, $d=(319+2w)/10$,
the two quotients and the other eighteen coefficients
have 3,522 strictly positive tensor Bernstein coefficients.
The minima for the quotients and the other coefficients are
$1179957787/238609280>4$ and
$27078988003017/5965232000>42/5$, respectively.

Proof. At $a=c$ the identity and the transposition of rows
0 and 2 assign the same roots. This gives the exact polynomial
factors shown, by direct substitution in (397.2) and the
polarization (393.4). The formulas evaluate the quotients
on the wall without division by zero. For a transformed
power polynomial $\sum_e p_e t^e$ of coordinate degrees $n_j$,
the coefficient at $I$ in the tensor Bernstein basis is
$$
 \sum_{e\le I}p_e\prod_{j=0}^3
    \frac{\binom{I_j}{e_j}}{\binom{n_j}{e_j}} .
$$
The two quotients have degree vector $(2,2,2,2)$.
For $C_{01},C_{11}$ it is $(2,3,3,2)$ and for the other
sixteen polynomials it is $(3,3,3,2)$. Exact arithmetic
gives the claimed counts and minima. The accompanying
replay independently expands every Bernstein polynomial
back into powers and checks the polarized identity.
The basis is nonnegative and sums to one on the closed
cube. The other coefficients exceed $4(c-a)$ because
$c-a\le21/10$. The two factored ones are bounded below
by $4(c-a)$ on the entire box.

## 399. Opening the double-occupation eigenline

**Theorem 399.1 (A physical neighborhood with all four occupations coupled).**
In Theorem 397.1 restrict $a\in[1/2,3/2]$ and $d_U\ge1/4$.
For every $V\in U(4)$ with $\|V-I\|_{\infty}\le2/10^8$,
the state $V\rho V^*$ satisfies $\Delta(V\rho V^*)>10^{-6}$.

Proof. Write $\varepsilon=\|V-I\|_\infty$ and $M=321/10$.
For $k=1,2,3$ telescoping the two factors of the conjugation
gives $\|VY^kV^*-Y^k\|_\infty\le2\varepsilon M^k$.
In a rank-two occupation, the cubic trace varies by at most
$4\varepsilon M^3$. For each literal jump $J$ its squared
Hilbert–Schmidt norm is two. Thus
$|\operatorname{Tr}(BJCJ^*)|\le2\|B\|_\infty\|C\|_\infty$,
and each directed mixed trace varies by at most
$8\varepsilon M^3$. The intrinsic entropy and $T$ are
constant on the orbit. The remaining Gibbs fields contribute
at most $4(f_w+f_c)\varepsilon M^3$. Combining the bounds gives
a deficit change at most $L\varepsilon$, with
$$
 L=\frac{[4(7g_w+4095g_c)+8(6g_w+272g_c)+4(f_w+f_c)]M^3}
    {(319/10)^3+(159/10)^3+(19/10)^3}<40 .
$$
Here $c-a\ge2/5$ and $T\le18631039/500$. The bound (397.1)
therefore gives $\Delta(\rho)\ge200/55893117$. Subtracting
$80/10^8$ leaves a strict lower bound greater than $10^{-6}$.

For a witness take the roots $(1,16,2,32)$ and the
Gaussian-rational $U$ of Proposition 395.1 followed by
$V=R_{03}(10^{-8},i)$ with its stated two-coordinate rotation
formula. Exact replay verifies all six off-diagonal
entries, a nonreal triangle product, and a nonzero cold
energy change under replacing the negative CAR edge by
a positive one. Its least eigenvalue is $1/36873$.
As it is isospectral with Gibbs, the entire relative
entropy penalty times $\alpha$ is the exact rational
Gibbs-field difference.

## 400. Transfer to Gibbs spectator modes

**Corollary 400.1 (Literal signed spectator energy).** Append finitely
many Gibbs modes of root odds $t_j\in[1,16]$ to the two active modes
of Theorem 397.1 or 399.1. On the physical product of the active
density with these spectator Gibbs states, the original signed
deficit is at least the active deficit.

Proof. Order the spectator modes after the two active ones.
The active energy and the relative entropy factor exactly
and the common coefficient stays the same. Each spectator
jump has active prefix parity
$\Pi=\operatorname{diag}(1,-1,-1,1)$. The two active mixed
traces are equal by cyclicity, and their value
$k=\operatorname{Tr}(\rho^{2/3}\Pi\rho^{1/3}\Pi)$ lies in
$[0,1]$ by positivity and Schatten Hölder. Any additional
Gibbs prefix commutes with its parity and contributes one.
For root odds $t$ the spectator occupations have weights
$(1,t^3)/(1+t^3)$. Its two weighted mixed terms would sum
to $2t^3/(1+t^3)$ without the prefix. With the prefix both
terms acquire the factor $k$. Their original energy is
$2g_t t^3(1-k)/(1+t^3)$ for $g_t=9/[4(1+t^3)]$, which is
nonnegative. The added entropy relative to Gibbs is zero.
The comparison returns to the original observables through
the homogeneous identity (389.2).

## 401. Provenance and replay

The signed functional is from Wu, arXiv:2610.33686v1.
Sections 397–398 extend §§392–396 to varying roots across
the closed repeated-root wall. Section 399 removes the
fixed double-occupation eigenline on the specified compact
subregion. Section 400 preserves the literal signs when
the spectators are Gibbs factors. General correlated
inputs and unrestricted complex orientation over the
remaining spectra remain open.

The standard-library replay uses the exact rational
polynomial formulas, tests the original CAR energies on
independent Gaussian-rational matrices, and generates the
rational certificate and witness. [Replay](../../wu-vacuum-box-20261207/replay.py) · [Certificate](../../wu-vacuum-box-20261207/certificate.json)

## 追加锚（本行以下为增补区）

## 402. Full complex Hessian at the unequal Gibbs roots

Write $R=\operatorname{diag}(1,16,2,32)$, $D=R^3/36873$,
$T=\operatorname{Tr}Y^3$, and $F(Y)=T\Delta(Y^3/T)$ for the
original $(2,16)$ cubic deficit. The coefficient is
$\alpha=255/(1456\log 2)$. In occupation order $00,01,10,11$ the
literal jumps are $J_w=E_{02}+E_{13}$ and $J_c=E_{01}-E_{23}$.

**Theorem 402.1 (Exact angular Hessian and kernel).** For a zero-diagonal
Hermitian $W$, the coefficient of $s^2$ in $F(R+sW)$ is
$$
\begin{aligned}
 Q(W)={}&17|2W_{01}-W_{23}|^2
  +\frac{639}{208}(|W_{02}|^2+16|W_{13}|^2)
  +\frac{216}{4097}|16W_{02}+W_{13}|^2\\
 &+\frac{379953}{6448}|W_{03}|^2+\frac{245241}{5096}|W_{12}|^2 .
\end{aligned}
$$
The angular Hessian has rank ten over the reals. Its kernel $K$
consists of $W_{01}=z$, $W_{23}=2z$, with all other upper
entries zero. On $K^\perp$ inside the zero-diagonal space one has
$D^2F(R)[W,W]\ge16\|W\|_2^2$, where $\|\cdot\|_2$ is the
Hilbert–Schmidt norm.

Proof. For a literal jump $J$ at odds $t$ put
$M_t=tYJ-JY$ and $\gamma_t=9/[4(1+t^3)]$. Expanding the
directed trace terms in the energy gives
$$
 E_t(Y)=\gamma_t[t\operatorname{Tr}(Y M_t M_t^*)+
                             \operatorname{Tr}(Y M_t^* M_t)] .
$$
Since $tRJ=JR$, the energy and first derivative vanish at
$R$. Its quadratic coefficient is
$\gamma_t\sum_{ij}(tR_{ii}+R_{jj})|(tWJ-JW)_{ij}|^2$.
For the entropy, apply the matrix logarithm derivative to
$A=Y^3$ in $\operatorname{Tr}A(\log A-\log D)-T\log T$.
Its gradient at $A=36873D$ is zero. For zero-diagonal
$W$, putting $x_i=R_{ii}$, the first cube variation is
$(x_i^2+x_ix_j+x_j^2)W_{ij}$ and has trace zero.
The coefficient of $|W_{ij}|^2$ in the entropy for $i<j$ is
$$
 3(x_i^2+x_ix_j+x_j^2)\frac{\log(x_i/x_j)}{x_i-x_j}.
$$
Multiplying by $\alpha$ cancels $\log 2$. Combining these
rational coefficients gives the stated form, including
the cross term between $02$ and $13$ from the signed cold
jump. The certificate checks all twelve real basis
directions and sixty-six pair polarizations. The nonzero
eigenvalue of the cold pair block is 85. For the warm pair
block after subtracting $16I$, the diagonal entries are
$484735/852176$ and $1768615/53261$, and the determinant
is $201370073/11078288$. Both remaining scalars exceed 16.
This proves the bound. Every zero-diagonal Hermitian
direction is an orbit tangent because the roots are distinct,
and $DF(R)=0$ identifies the linear and orbit Hessians.

## 403. Explicit full matrix neighborhood with exact equality

**Theorem 403.1 (Positive deficit on a full complex neighborhood).**
Let $Z_w=\operatorname{diag}(1,1,-1,-1)$ and
$\mathcal P(Y)=(Y+Z_wYZ_w)/2$. For any $c>0$ and
$\|Y-cR\|_\infty\le c/10^6$ with $Y=Y^*$,
$$
 F(Y)\ge F(\mathcal P(Y))+6c\|Y-\mathcal P(Y)\|_2^2\ge0 .
\tag{403.1}
$$
Equality holds precisely on the positive Gibbs ray in this ball.
In particular any labelled roots within $1/(2\cdot10^6)$ of
$(1,16,2,32)$ and any $U\in U(4)$ with
$\|U-I\|_\infty\le1/132000000$ give nonnegative deficit.

Proof. First set $c=1$. On the larger operator-norm ball of
radius $1/2$, the roots are between $m=1/2$ and $M=33$, and
$30000<T<2^{18}$. Bounds for the mixed third derivative
$|D^3F(Y)[A,W,W]|$ are expressed in units
$\|A\|_\infty\|W\|_2^2$. The energy contributes at most
$6\sum_{t=2,16}\gamma_t(t^3+t^2+t)<36$ by trace Hölder
on the six ordered products. The Gibbs-field term contributes
less than 36 since $\alpha<1/2$ and $\|\log D\|_\infty<12$.
For $k=1,2,3$ the differentiated logarithm resolvent has
operator norm at most $(k-1)!m^{-k}$ times the product
of direction norms. With the cube product rule this bounds
the contribution from $\operatorname{Tr}(3Y^3\log Y)$
before multiplication by $\alpha$ by
$$
 12[24+18M/m+9M^2/m^2+2M^3/m^3]=7384896.
$$
The derivatives of $T$ have bounds $12M^2,24M,24$ and
$|1+\log T|<14$. The chain rule for $T\log T$ therefore
gives the bound
$24\cdot14+3(12M^2)(24M)/30000+(12M^2)^3/30000^2<4000$.
The sum, with the two entropy bounds multiplied by
$\alpha<1/2$, is below $4\cdot10^6$. Integrating from
$R$ to $Y$ shows that on the smaller ball the Hessian
is at least $12\|W\|_2^2$ for every $W\in K^\perp$.

Set $W=Y-\mathcal P(Y)$. Its entries are all across the
warm split and hence in $K^\perp$. Along the segment
$\mathcal P(Y)+sW$ the norm bound is preserved. The
deficit is even in $s$, since conjugation by $Z_w$ fixes
$D$, fixes the cold jump and changes the warm jump's sign.
The first derivative at zero vanishes. Integrating the
Hessian twice gives the first inequality of (403.1).

For the pinched state write the cold root blocks as
$A_0,A_1$, with cubic masses $a^3,b^3$. The cold energies
are the sum of the two one-qubit energies. The warm
energy is
$$
 \tfrac14[8a^3+b^3-4\operatorname{Tr}A_0^2A_1
                       -2\operatorname{Tr}A_0A_1^2].
$$
Hölder bounds the mixed terms by $a^2b,ab^2$, giving the
one-qubit warm energy at root $\operatorname{diag}(a,b)$.
The complete entropy splits into the two cold relative
entropies with their cubic masses and the binary warm
relative entropy of the masses. This follows by expanding
the log of $D=d_2\otimes d_{16}$ and the conditional mass
logs. The single-mode strict inequality of Lemma 35.3
bounds each cold term with equality precisely on its
Gibbs ray. The warm coefficient $9/(28\log2)$ strictly
exceeds $\alpha$, giving equality only when $b=2a$.
Thus $F(\mathcal P(Y))\ge0$, and equality in (403.1)
forces $Y$ to be a positive multiple of $R$.
Homogeneity of $F$ gives the factor $c$ in the general
ball. For the stated roots and $U$, the change from $R$
is bounded by the root deviation plus $2(33)\|U-I\|_\infty$.

## 404. The parity-odd cold orbit has an exact quartic deficit

**Proposition 404.1 (Exact flat-orbit law).** For every $V\in U(2)$
put $\rho=d_2\otimes(Vd_{16}V^*)$, with
$d_t=\operatorname{diag}(1,t^3)/(1+t^3)$. Its actual deficit is
$$
 \Delta(\rho)=\frac{8100}{58081}|V_{01}|^4 .
$$
Proof. The warm energy vanishes by the Gibbs factor. In the cold
qubit write $u=|V_{01}|^2$. Its first two diagonal root moments
are $(1+15u,16-15u)$ and $(1+255u,256-255u)$.
Substitute them in the two directed cold traces at odds 16.
The full entropy differs from its Gibbs value only by its
linear Gibbs field, since the spectrum is fixed. The constant
and linear terms cancel in the deficit, and the quadratic
term before normalization by $4097$ is
$[9/(4\cdot4097)]\cdot272\cdot255\cdot15\,u^2$.
Division gives the stated value. The cold tangent is the
kernel in Theorem 402.1.

## 405. Source and exact replay

The signed functional is Wu's original cubic expression
in arXiv:2610.33686v1. The Hessian calculation keeps the two
literal jumps and the full mass-normalized entropy. The
standard-library certificate checks the rational Gram form,
derivative constants and a full complex four-occupation fixture.
The unrestricted all-orientation spectral box remains open.
[Replay](../../wu-complex-gibbs-hessian-20261207/replay.py) · [Certificate](../../wu-complex-gibbs-hessian-20261207/certificate.json)

## 追加锚（本行以下为增补区）

## 406. A uniform neighborhood of the cold rotation orbit

Keep Wu's original signed cubic functional $F$ of §402, with actual odds $(2,16)$, occupation order $(00,01,10,11)$, literal warm jump $e\otimes I$, cold jump $Z\otimes e$, and reference $D=R^3/N$ where $R=\operatorname{diag}(1,16,2,32)$ and $N=36873$. The norm $\|\cdot\|_2$ below is the unhalved Hilbert–Schmidt norm. Write $P(Y)=(Y+Z_wYZ_w)/2$ with $Z_w=Z\otimes I$, and let $Y_V=(I\otimes V)R(I\otimes V^*)$ for $V\in U(2)$.

**Theorem 406.1 (Uniform transverse inequality along the cold orbit).** For every $c>0$, $V\in U(2)$ and Hermitian $Y$ with $\|Y-cY_V\|_{\mathrm{op}}\le 10^{-6}c$, the matrix $Y$ is positive definite and
$$
F(Y)\ge F(P(Y))+6c\|Y-P(Y)\|_2^2\ge 0.
$$
The zero set within this neighborhood consists of the Gibbs ray. When $P(Y)=cY_V$, the first term is exactly $c^3 N(8100/58081)|V_{01}|^4$ by §404.

To compute the Hessian, conjugation by a diagonal cold phase preserves $F$. It fixes the Gibbs field and warm jump and multiplies the cold jump by a scalar phase. A cold root with eigenvalues $1,16$ has diagonal entries $1+15\sin^2\theta,16-15\sin^2\theta$ and off-diagonal modulus $15\cos\theta\sin\theta$ for some $\theta\in[0,\pi/2]$. Thus after a diagonal phase it is the conjugate by the real rotation with first column $(\cos\theta,\sin\theta)^\top$. Rotate the base back to $R$ by this rotation. Write $m=\tan\theta$, $d=1+m^2$. The transformed cold jump is $Z\otimes L$, and the transformed field is $3(\log 2)C-(\log N)I$, where
$$
L=d^{-1}\begin{pmatrix}m&1\\-m^2&-m\end{pmatrix},\qquad
C=\operatorname{diag}(0,1)\otimes I+d^{-1}I\otimes\begin{pmatrix}4m^2&4m\\4m&4\end{pmatrix}.
$$
The warm jump stays $e\otimes I$.

A Hermitian direction in the kernel of $P$ has the form $W=\begin{pmatrix}0&B\\ B^*&0\end{pmatrix}$ with arbitrary complex $B\in M_2$. Let $z$ list its four entries. Use $(x_i)=(1,16,2,32)$, $(k_i)=(0,4,1,5)$, and $A_2=RW^2+WRW+W^2R$. The quadratic coefficient of the entropy times $\alpha$ is
$$
\frac{255}{1456}\left[
9\sum_{i<j,\ \mathrm{warm\ cross}}\frac{x_i^2k_i-x_j^2k_j}{x_i-x_j}|W_{ij}|^2
-3\operatorname{Tr}(A_2C)
\right].
$$
Indeed the trace spectral Hessian of $3x^3\log x$ supplies the displayed divided difference plus $3(x_i+x_j)$. The linear trace variation of $Y^3$ vanishes for transverse $W$. The mass term and the scalar part of the field give a quadratic coefficient $-\operatorname{Tr}(A_2)=-3\sum(x_i+x_j)|W_{ij}|^2$, cancelling those extra terms. Each directed energy term is cubic. Its quadratic coefficient is obtained from the average of its values at $R+W$ and $R-W$, less its value at $R$, using the signed jumps after rotation.

The resulting quadratic coefficient of $F$ is $z^*P_4(m)z/(1+m^2)^2$, where $P_4$ is the real symmetric quartic matrix polynomial in the accompanying exact replay. To identify it, multiply the full real quadratic form in the eight coordinates of $B$ by $(1+m^2)^2$. The energy is quadratic in the entries of $L$ and the entropy field is linear in $C$, so this multiplication gives degree at most four. Compute the form at $m=0,\pm1,\pm2$ on every real coordinate and pair of coordinates. Exact interpolation identifies every coefficient, including the two identical diagonal blocks for real and imaginary parts and their zero cross block.

Subtract $16(1+m^2)^2 I_4$ from $P_4(m)$ and call the result $S(m)$. The replay constructs the five degree-four Bernstein matrices of $S$ on $[0,1]$ and the five of $n^4S(1/n)$ on $[0,1]$. For a matrix polynomial $\sum_i A_i x^i$, the $j$th such matrix is $\sum_{i\le j}\binom ji A_i/\binom4i$. Each of the ten matrices is positive definite by rational LDL elimination. The least among the forty pivots is $484735/852176>0$. Since the Bernstein weights are nonnegative and sum to one, the quadratic coefficient is at least $16\|z\|^2=8\|W\|_2^2$. The reciprocal chart includes $\theta=\pi/2$. In particular,
$$
D^2F(Y_V)[W,W]\ge16\|W\|_2^2
$$
for the full complex transverse space at every cold rotation.

For comparison away from the base use the third derivative estimate of §403. The same bound $|D^3F(A)[E,W,W]|\le 4\cdot10^6\|E\|_{\mathrm{op}}\|W\|_2^2$ holds on $\|A-Y_V\|_{\mathrm{op}}\le1/2$ uniformly in $V$. The spectral estimates of §403 apply because the eigenvalues of every $Y_V$ equal those of $R$. In particular $A\ge I/2$, $\|A\|_{\mathrm{op}}<33$, and summing $(x_i\pm 1/2)^3$ gives $30000<\operatorname{Tr}(A^3)<2^{18}$. The resolvent bounds for derivatives of $\log A$, the cubic terms and the scalar mass term only use these spectral bounds and the norms of the fixed physical jumps and field. Consequently the transverse Hessian is bounded below by $12\|W\|_2^2$ throughout the radius-$10^{-6}$ neighborhood of any $Y_V$.

For $c=1$, set $W=Y-P(Y)$. Contractivity of $P$ puts the entire segment $P(Y)+uW$ for $0\le u\le1$ in the same neighborhood. It consists of positive matrices by the spectral bound. Invariance under conjugation by $Z_w$ makes $F(P(Y)+uW)$ even in $u$. Integrating the Hessian bound twice gives $F(Y)\ge F(P(Y))+6\|W\|_2^2$. For the sign and equality of the pinched deficit, use the exact mass-entropy chain and two directed Schatten Hölder bounds of §403. The two cold blocks pay their actual cold Gibbs entropies by Lemma 35.3 of the rank-two and unequal-temperature volume. The warm block-weight root pays its warm Gibbs entropy since $\alpha(2)>\alpha(16)$. Equality forces cold Gibbs roots in both blocks and the warm Gibbs weight, giving $P(Y)$ on the Gibbs ray. Equality for $Y$ also forces $W=0$. Cubic homogeneity of $F$ gives the stated result at general $c$. $\square$

## 407. A nonclassical state in the certified neighborhood

**Corollary 407.1 (Explicit full-rank example).** Put $A=\begin{pmatrix}17/2&-15/2\\-15/2&17/2\end{pmatrix}$, $B=10^{-7}\begin{pmatrix}i&1\\2&-i\end{pmatrix}$ and $Y=\begin{pmatrix}A&B\\ B^*&2A\end{pmatrix}$. Then $\rho=Y^3/\operatorname{Tr}(Y^3)$ is faithful, its ordinary signed physical deficit is positive by Theorem 406.1, and it has no nonscalar local Hermitian commutant on either factor.

Here $P(Y)$ is the cold orbit root at $|V_{01}|^2=1/2$. The square Hilbert–Schmidt norm of the perturbation is $14\cdot10^{-14}$. If $Y$ commutes with a warm local Hermitian having diagonal entries $a,b$ and upper off-diagonal $z$, the off-diagonal block equation is $(a-b)B+z A=0$. Linear independence forces $a=b$ and $z=0$. A cold local Hermitian commuting with $Y$ must commute with $A$, so it belongs to the span of $I,A$ by simple spectrum. Since $[A,B]\ne0$, it is scalar. Functional calculus gives the same local commutants for $Y$ and $\rho$. The replay evaluates $\operatorname{Tr}(Y^3)$ and the quadratic gain exactly, giving $\Delta(\rho)\ge20655000000000013496/592426200000000086037$. $\square$

The original signed cubic question and exponent are Wu's, arXiv:2610.33686v1, Remark 3.15 and (3.54)–(3.55). A Codex CLI worker derived the two-chart rational certificate on Theory revision `f2b1799bcdc3b72212d4f4946c0d9d967a8bd997`. The native exact replay was repeated independently. The proof is local to the stated physical root orbit at odds $(2,16)$. The all-state cubic problem and formal coverage remain open. [Exact replay](../../wu-cold-orbit-transverse-20261207/replay.py)

## 追加锚（本行以下为增补区）

## 408. The exact cold-rotation law at variable odds

Keep the occupation order (00,01,10,11), the cap
(\beta=3\log R), exponent (s=3), and Wu's exact coefficient

$$
A_R={3(R^2-1)\over4(R^2+R+1)\log R}.
$$

Thus the deficit is exactly the one in Wu (3.54), with ordinary trace,
complete Gibbs relative entropy, and the exact warm/cold temperatures (odds 2 and R),
using the two literal signed CAR jumps

$$
J_w=e\otimes I,qquad J_c=Z\otimes e,qquad
e=|0\rangle\langle1|,quad Z=\operatorname {diag}(1,-1),
$$

with the normalization of §402. Put

$$
d_t={\operatorname {diag}(1,t^3)\over1+t^3},quad
D_R=d_2\otimes d_R,quad N_R=9(1+R^3),quad
Q_R=\operatorname {diag}(1,R,2,2R).
$$

For a positive root observable (Y), set (T=\operatorname {Tr}(Y^3)),
(\rho=Y^3/T), and let (F_R(Y)=T\Delta_R(\rho)).  This is homogeneous
of degree three and is the exact Wu functional.  Write

$$
Q_{R,V}=(I\otimes V)Q_R(I\otimes V^*),qquad
\rho_{R,V}=d_2\otimes Vd_RV^*,qquad V\in U(2).
$$

**Theorem 408.1 (Exact cold-orbit law).**

For every finite (R\ge16), with (u=|V_{01}|^2),

$$
\Delta_R(\rho_{R,V})=c_Ru^2,qquad
c_R={9R(R-1)^2\over4(R^2-R+1)^2},                         \tag{408.1}
$$

and consequently, for every (c\ge0),

$$
F_R(cQ_{R,V})=c^3N_Rc_R|V_{01}|^4.                       \tag{408.2}
$$

On (16\le R\le17), (c_R) is decreasing since

$$
{d\over dR}\log c_R
={-(R+1)(R^2-3R+1)\over R(R-1)(R^2-R+1)}<0,
$$

so (c_R\ge c_{17}=1088/8281>13/100), while
(c_{16}=8100/58081).  The exact rational replay checks (408.1), the
linear cancellation, both endpoint values, the derivative sign, and the
last strict bound at (R=16,17).

**Proof.**  Cold diagonal phases commute with (d_R), preserve the Gibbs
field and energies, and only multiply (J_c) by a phase.  It is therefore
enough to use a real rotation with (\sin^2\theta=u).  In cold root scale,

$$
Y_c=V\operatorname {diag}(1,R)V^T,qquad T_c=1+R^3,qquad
\rho_c=Y_c^3/T_c.
$$

Direct multiplication of the two directed, signed terms in Wu (3.54) gives

$$
E_R(\rho_c;e)=
{9u(R-1)^2(R^2+Ru-R+1)\over4(R^2-R+1)^2}.                 \tag{408.3}
$$

The spectrum is fixed and

$$
(\rho_c)_{11}-(d_R)_{11}=-{u(R^3-1)\over R^3+1},qquad
D(\rho_c\|d_R)-D(d_R\|d_R)
={3u(R^3-1)\log R\over R^3+1}.                           \tag{408.4}
$$

The warm factor is exactly Gibbs, so its energy and entropy contributions
vanish.  Subtracting (A_R) times (408.4) from (408.3) cancels the term
linear in (u), leaving (408.1).  The warm factor is diagonal, so conjugation by $Z$ fixes it in both directed terms.

## 409. Complex transverse stability on an interval of odds

**Theorem 409.1 (Uniform complex transverse tube).**

Let (Z_w=Z\otimes I), (P(Y)=(Y+Z_wYZ_w)/2), and

$$
\mathcal K=\{W=W^*:P(W)=0\},qquad
H_R(A)[W,W]=D^2F_R(A)[W,W].
$$

Define the compact derivative constant

$$
K_*=1+\sup\left|\partial_RH_R(Q_{R,V}+E)[W,W]\right|,           \tag{409.1}
$$

where (16\le R\le17), (V\in U(2)), (\|E\|_{\rm op}\le10^{-6}),
(W\in\mathcal K), and (\|W\|_2=1).  The roots stay positive on this
compact set, hence (K_*<\infty).  Set

$$
\delta_* =\min(1,K_*^{-1}),qquad I_*=[16,16+\delta_*].
$$

The endpoint is defined by this compact derivative supremum; no numerical
estimate for (K_*) is being substituted.  For every (R\in I_*), every
(c>0), every (V\in U(2)), and every Hermitian (Y) with

$$
\|Y-cQ_{R,V}\|_{\rm op}\le10^{-6}c,
$$

one has (Y>0) and

$$
F_R(Y)\ge F_R(P(Y))+5c\|Y-P(Y)\|_2^2\ge0.                \tag{409.2}
$$

This covers arbitrary complex cold (U(2)) orbits and all complex Hermitian
tube directions in (mathcal K), with no cold-marginal restriction.  The
relative tube is faithful up to homogeneity: (Y\ge(1-10^{-6})cI), so (c)
may be arbitrarily small even though the normalized state retains the lower
bound

$$
\lambda_{\min}(\rho)\ge
{(1-10^{-6})^3\over4(2(16+\delta_*)+10^{-6})^3}.
$$

For (c=0), the only admissible observable is (Y=0), with equality.

**Proof.**  Continuation VI §406 gives the exact signed complex estimate

$$
H_{16}(A)[W,W]\ge12\|W\|_2^2
$$

for (\|A-Q_{16,V}\|_{\rm op}\le10^{-6}), all (V\in U(2)), and every
(W\in\mathcal K), including the signed cross term and all four complex
entries.  By (409.1) and the mean-value estimate, for (R\in I_*), the
corresponding unit direction has Hessian at least
(12-K_*(R-16)\ge11).  Homogeneity gives (11c\|W\|_2^2) around
(cQ_{R,V}).

Take (W=Y-P(Y)).  Since (P(Q_{R,V})=Q_{R,V}) and (P) is operator-norm
contractive, the segment (P(Y)+sW) remains in the relative tube.  The map
(s\mapsto F_R(P(Y)+sW)) is even under (Z_w)-conjugation, because (D_R)
and (J_c) are fixed while (J_w) changes sign.  Integrating its Hessian
therefore gives the first comparison in (409.2), in fact with (11/2) in
place of (5).

The equality issue here is separate: equality in this first comparison holds
exactly when W=0; W=0 suffices for equality there.  To identify equality of
the full deficit, write (P(Y)=A_0\oplus A_1) and (a_i^3=\operatorname{Tr}(A_i^3)).  The exact entropy chain splits into the two conditional cold
one-mode deficits and a warm binary term.  Wu's one-mode Theorem 3.1, in the
strict cubic form of Lemma 35.3, makes each cold bracket nonnegative.  Schatten
Holder bounds the warm traces by the root qubit expression, and (A_2>A_R)
for (R\ge16) gives

$$
\bigl[E_2-A_2D\bigr]+(A_2-A_R)D\ge0.
$$

Equality forces both conditional cold roots to be (d_R) and (a_1=2a_0),
hence (P(Y)=cQ_{R,I}); together with the first comparison this says that
the full deficit vanishes exactly on the Gibbs ray

$$
Y=cQ_{R,I},qquad c\ge0.
$$

The result is a local off-slice extension of the §37 cold-marginal certificate
and the §406 (R=16) tube.  It does not assert the unrestricted four-root
inequality or Wu's Conjecture 3.14 outside this tube.

## 追加锚（本行以下为增补区）

## 410. The Gibbs scale in the transverse tube

The scale $c$ in Theorem 409.1 centers the relative tube. In its equality proof, the conclusion $P(Y)=cQ_{R,I}$ uses that letter for a second scale. The precise consequence of equality in the pinched deficit is

$$
P(Y)=sQ_{R,I}
\quad\text{for some }s\ge0.
$$

Indeed, conditioned on warm occupation, the two normalized cold densities equal $d_R$. Their positive cold roots are proportional to $\operatorname{diag}(1,R)$, and the warm root weights satisfy $a_1=2a_0$. Thus $s=a_0/(1+R^3)^{1/3}$. Equality in the transverse comparison forces $Y=P(Y)$. Conversely, each $sQ_{R,I}$ in the stated tube has zero full deficit by homogeneity and the Gibbs identity. For example $V=I$ and $0<|s-c|\le10^{-6}c/(2R)$ keep the state in the tube. At the center scale $c=0$ the tube consists only of $Y=0$.

## 追加锚（本行以下为增补区）

## 411. Exact phase dependence at a double occupation interface

Use Wu's original unhalved energy (3.54)–(3.55) in the occupation
normalization of continuation III (142.1). Take three CAR modes, with
occupation indices $0,\ldots,7$ in binary order. With
$e=|0\rangle\langle1|$ and $Z=\operatorname{diag}(1,-1)$, use
$$
J_1=e\otimes I\otimes I,\quad
J_2=Z\otimes e\otimes I,\quad
J_3=Z\otimes Z\otimes e .
$$
For real $p>1$ put $\theta=1/p$, $p'=p/(p-1)$, and fix finite
$b_j\ge0$ with cap $\beta=\max_j b_j$. Write $t_j=e^{b_j/p}$,
$\gamma_j=pp'/(2(1+e^{b_j}))$, and
$D=\bigotimes_j \operatorname{diag}(1,e^{b_j})/(1+e^{b_j})$.
Define the directed mixed trace
$M_{a,b}(\rho;J)=\operatorname{Tr}(\rho^aJ\rho^bJ^*)$ and the
actual trace-one deficit $\Delta=\sum_j E_j-\alpha_p(\beta)D_{\rm rel}(\rho\Vert D)$, where
$$
E_j=\gamma_j\Big[
\operatorname{Tr}\rho(e^{b_j}J_jJ_j^*+J_j^*J_j)
-t_j^{p-1}M_{1-\theta,\theta}(\rho;J_j)
-t_jM_{\theta,1-\theta}(\rho;J_j)\Big].
$$
Here $\alpha_p$ is Wu's coefficient in (3.55).
For $G=D^{1/(2p)}$ and $\rho=(GXG)^p/\operatorname{Tr}(GXG)^p$,
the original positive-observable deficit is
$\operatorname{Tr}(GXG)^p\,\Delta(\rho)$.
[Wu v1, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54)

Let $A$ be a positive semidefinite block on $(0,5,3)$ and
$B_\phi=l I+(h-l)vv^*$ on $(2,7)$, where $h\ge l\ge0$ and
$v=(c,e^{i\phi}s)$ with $c,s\ge0$, $c^2+s^2=1$.
The other blocks are the singletons $1,4,6$. Normalize the
combined density $\rho_\phi$ to trace one by requiring the sum
of the specified block traces to be one. Let $Q_+,Q_-$ replace
$B_\phi$ by $\operatorname{diag}(h,l)$ and
$\operatorname{diag}(l,h)$ respectively. Put
$d_\pm=\Delta(Q_\pm)$ and
$$
z=t_2^{p-1}(h^\theta-l^\theta)(A^{1-\theta})_{5,0}
  +t_2(h^{1-\theta}-l^{1-\theta})(A^\theta)_{5,0}.
$$

**Theorem 411.1 (Physical two-block reduction).** For every such
complex state, including degenerate or singular blocks, the exact deficit is
$$
\Delta(\rho_\phi)=c^2d_++s^2d_-+
                  2\gamma_2cs\operatorname{Re}(e^{-i\phi}z).
\tag{411.1}
$$
The minimum over $c,s,\phi$ is the minimum eigenvalue of
$$
H=\begin{pmatrix}d_+&\gamma_2\bar z\\ \gamma_2 z&d_-\end{pmatrix}.
$$
All these mixtures have nonnegative deficit exactly when
$d_+d_-\ge\gamma_2^2|z|^2$.
If $d_+>0$ and $z\ne0$, then
$s\le\min(1/2,d_+/(4\gamma_2|z|))$ yields
$\Delta(\rho_\phi)\ge d_+/4$ for every phase. For $z=0$ all
mixtures have nonnegative deficit.

**Proof.** Each block is an independent set of occupations. The
only ordered interface with two edges of the same mode is
$2\to0$ and $7\to5$ under $J_2$, with respective signs $+1,-1$.
The power diagonals of $B_\phi$ agree with those of the endpoint
permutations in expectation with weights $c^2,s^2$ for every
positive power. Every rank-one interface is reproduced by this
average. At the double interface the additional term in
$M_{a,b}$ is
$-2\operatorname{Re}((A^a)_{5,0}(B_\phi^b)_{2,7})$.
Since $(B_\phi^b)_{2,7}=(h^b-l^b)cs e^{-i\phi}$, the two mixed
traces contribute the last term of (411.1).
The affine energy terms and the Gibbs field depend linearly on
the diagonal. Spectral entropy is the same for all three states.
This proves (411.1) with the original signed energy.

Each endpoint has just the one coherent block $A$ and is covered
by continuation IV Theorem 249.1, so $d_\pm\ge0$. The vectors
$(c,e^{i\phi}s)$ exhaust the unit vectors up to a common phase.
The Rayleigh quotient gives the minimum and the principal-minor
criterion. In the stated weak-coupling range
$c^2d_+\ge3d_+/4$ and $2\gamma_2cs|z|\le d_+/2$.
All positive powers extend continuously to the singular endpoints.
$\square$

## 412. An unequal-temperature family with a uniform positive margin

**Theorem 412.1 (Full phase family).** At $p=3$ and root odds
$(2,2,16)$, let $P_A$ project onto
$(1,e^{i\eta},e^{i\chi})/\sqrt3$ on $(0,5,3)$, and
$P_B$ project onto $(c,e^{i\phi}s)$ on $(2,7)$.
Then the faithful three-mode density
$$
\rho=(I_8+7(P_A+P_B))/22
$$
satisfies $\Delta(\rho)>59/100$ for all phases and
$c,s\ge0$, $c^2+s^2=1$.

**Proof.** The projections are orthogonal and the spectrum is
$8/22$ twice and $1/22$ six times. The unnormalized cubic root is
$F=I+P_A+P_B$ with $F^2=I+3(P_A+P_B)$. The rates are
$\gamma_1=\gamma_2=1/4$, $\gamma_3=9/(4\cdot4097)$ and
$\alpha=255/(1456\log2)$. In (411.1),
$\gamma_2z=(3/44)e^{i\eta}$. Multiplying the endpoint powers
against the three signed jumps gives the following endpoint energies
and empty occupations.

| Endpoint | $(E_1,E_2,E_3)$ | $(q_1,q_2,q_3)$ |
| --- | --- | --- |
| $Q_+$ | $(81/88,15/44,234063/180268)$ | $(47/66,13/33,20/33)$ |
| $Q_-$ | $(15/44,15/44,19719/32776)$ | $(13/33,13/33,19/66)$ |

The power diagonals of $A$ are independent of its phases, so these
endpoint values cover all $\eta,\chi$. The resulting $d_\pm=a_\pm+C$
are given by
$$
a_+=\frac{92509797}{131235104},\qquad
a_-=\frac{8676819}{32808776},\qquad
C=\frac{255}{1456}
\left(\frac{\log22-2\log9-\log4097}{\log2}+\frac{174}{11}\right).
$$
For $1\le x\le2$ and $u=(x-1)/(x+1)$, the partial sum
$S=2\sum_{k=0}^{79}u^{2k+1}/(2k+1)$ satisfies
$S\le\log x\le S+2u^{161}/(161(1-u^2))$.
Reducing by powers of two gives
$3393/10000<C<3394/10000$ by rational arithmetic.
The lower diagonal entries of $H-(59/100)I$ obtained with this
bound are
$$
a=\frac{37255722767}{82021940000},\qquad
b=\frac{564573571}{41010970000}.
$$
Both are positive and
$ab-(3/44)^2=5396099600738690957/3363799320681800000000>0$.
Thus the phase minimum is strictly greater than $59/100$.
$\square$

## 413. A linear phase contribution with quadratic displacement

**Corollary 413.1 (Failure of a quadratic deficit price).**
In Theorem 412.1, fix $\eta=\pi/2$, $e^{i\chi}=(3+4i)/5$ and
$\phi=-\pi/2$. For $0<r\le1/4$ take
$c_r=(1-r^2)/(1+r^2)$ and $s_r=2r/(1+r^2)$.
With $\rho_0=Q_+$, the exact change is
$$
\Delta(\rho_r)-\Delta(\rho_0)
=-\frac{8257503}{18747872}s_r^2-\frac3{22}c_rs_r<-r/5,
$$
whereas
$$
\|\rho_r-\rho_0\|_2^2=\frac{49}{242}s_r^2<r^2,\qquad
D_{\rm rel}(\rho_r\Vert\rho_0)=\frac{21\log2}{22}s_r^2<3r^2 .
$$
No finite multiple of either squared distance controls the deficit
drop in a neighborhood of this base.

**Proof.** The deficit identity is (411.1) with the endpoint
values of §412. Since $c_rs_r/r\ge480/289$, its linear term exceeds
$r/5$ in magnitude. The squared difference of the rank-one
projections on the rotating block is $2s_r^2$. The rotation moves
mass $(7/22)s_r^2$ between reference eigenvalues of ratio eight
and leaves the spectral entropy fixed. This gives the entropy
distance and the claimed inequalities. The phases $\phi=\pm\pi/2$
have identical spectra, diagonals and one-mode marginals, and their
deficits differ by $(3/11)c_rs_r$. $\square$

The exact phase formula extends the double-edge obstruction of
continuation IV §250. Section 413 concerns the deficit at an actual
coherent-block base. The marginal-eigenpinch problem in IV §254 uses
a different base. The independent Codex CLI proof and exact replay
checked the signed matrices, the logarithm enclosure, and the
rational circle identities. A separate matrix replay checked
the real-power formula. These are ordinary proofs. The determinant
inequality for arbitrary blocks and Wu's unrestricted conjecture
remain open.
[Wu v1, Remark 3.15](https://arxiv.org/html/2610.33686v1#S3.E54)

## 追加锚（本行以下为增补区）

## 414. A trine obstruction at the double occupation interface

In the physical setting of §411 let $P$ compress the block on
$(0,5,3)$ to its two interface coordinates $(0,5)$. For three
distinct positive eigenvalues $\lambda_i$, use the Fourier eigenvectors
$u_i=(1,\omega^i,\omega^{2i})/\sqrt3$ in this block, where
$\omega=e^{2\pi i/3}$ and $i\in\{0,1,2\}$.
Let $A=\sum_i\lambda_i|u_i\rangle\langle u_i|$.

**Theorem 414.1 (Obstruction to isospectral pair interpolation).**
For every real $p>1$ with $p\ne2$, no distribution of isospectral
blocks each supported on at most one off-diagonal occupation pair
reproduces both $PA^{1/p}P^*$ and $PA^{1-1/p}P^*$ in expectation.
On the three compressed eigenprojections the linear functional
in the proof has an exact gap $1-\sqrt3/2$ from this interpolation
class. At $p=3$ the example is physically normalized by taking
$\lambda_i=(i+1)^3/72$ and assigning the remaining trace $1/2$
to positive endpoint eigenvalues and singleton masses of §411.

**Proof.** The compressed eigenprojections of the Fourier block
are $M_i=(2/3)E_i$, where $E_i$ projects onto
$(1,\omega^i)/\sqrt2$. Distinct directions have absolute overlap
$1/2$. The linear functional
$$
\mathcal F(M_0,M_1,M_2)=\sum_i\operatorname{Tr}(E_iM_i)
$$
therefore takes the value $2$.

For an isospectral comparison block let $N_i$ be its compressed
eigenprojections. If its coherent pair is $(0,5)$, the two nonzero
$N_i,N_j$ are orthogonal rank-one projections with $N_i+N_j=I$.
Thus $\mathcal F(N)=1+\operatorname{Tr}((E_i-E_j)N_i)$, which
is at most $1+\sqrt3/2$. The two eigenvalues of $E_i-E_j$ are
$\pm\sqrt{1-|\langle e_i,e_j\rangle|^2}=\pm\sqrt3/2$, where
$e_\ell=(1,\omega^\ell)/\sqrt2$. Equality in the comparison
class is attained by choosing $N_i$ as its positive spectral
projection and assigning the third eigenvalue to the spectator.
For any other coherent pair all $N_i$ are diagonal in $(0,5)$,
so $\mathcal F(N)=\tfrac12\sum_i\operatorname{Tr}N_i=1$.
The upper bound persists under arbitrary mixing.

For $a=1/p$, $b=1-1/p$, the three functions $1,x^a,x^b$
are linearly independent on any three distinct positive points.
Indeed the derivative of a nonconstant linear combination
has at most one positive zero, since after removing its positive
monomial factor it is affine in $x^{|a-b|}$. Rolle's theorem
then gives the claim, and constant combinations are immediate.
The compressed spectral projections are therefore recovered
linearly from $I$, $PA^aP^*$ and $PA^bP^*$. Preserving both
powers in expectation at fixed spectrum would preserve every
$M_i$, contradicting the strict functional gap. $\square$

The two powers in Theorem 414.1 contain the actual interface
diagonals and the two coherences in $z$ of §411. The theorem
excludes their simultaneous isospectral interpolation by one
occupation pair. Determining the determinant sign using only
the combined scalar deficit remains open.
The compressed Fourier block is the standard qubit trine
positive operator-valued measure. Its relation to projective
simulability is literature-attested. The power-moment obstruction
above uses this geometry in the actual CAR interface.
[Oszmaniec et al., arXiv:1609.06139v2](https://arxiv.org/abs/1609.06139v2)

## 追加锚（本行以下为增补区）

## 415. Commuting spectral compression resolves the two-level class

Use the physical three-mode interface and actual deficits of §411.
Let $P$ compress the block $A$ to $L=\operatorname{span}\{|0\rangle,|5\rangle\}$.
For each distinct eigenvalue $\lambda$ of $A$, let $F_\lambda$
be its spectral projection compressed to $L$. Write
$g=c_*(p)-\alpha_p(\beta)>0$ for the strict gap of continuation III
Lemma 143.1 at the actual thermal tuple.

**Theorem 415.1 (Commuting compression).** If all $F_\lambda$
commute, then for every real $p>1$, every finite physical thermal
tuple and every actual block $B_\phi$ of §411,
$$
\Delta(\rho_\phi)\ge gD_{\rm rel}(\rho_\phi\Vert D).
\tag{415.1}
$$
This covers every $A$ with at most two spectral values, including
singular blocks and arbitrary complex eigenvectors. With
$R_\pm=D_{\rm rel}(Q_\pm\Vert D)$ and the entries of $H$ from §411,
the stronger determinant inequality is
$$
H\ge g\,\operatorname{diag}(R_+,R_-),\qquad
(d_+-gR_+)(d_--gR_-)\ge\gamma_2^2|z|^2 .
\tag{415.2}
$$
Equality of the original deficit is possible only at the actual
Gibbs density.

**Proof.** Choose a common orthonormal eigenbasis $f_1,f_2$ of the
compressed effects and append $f_3=|3\rangle$. For a completed
eigenbasis $u_k$ of $A$, with repeated eigenvalues listed with
multiplicity, the probabilities $|\langle f_i,u_k\rangle|^2$
form a bistochastic matrix. Decompose it into permutations and
assign the eigenvalues to $f_1,f_2,f_3$ accordingly. The random
isospectral block $A_\omega$ is block diagonal on
$L\oplus\operatorname{span}\{|3\rangle\}$.
For any $x>0$ the two expected compressed powers and spectator
entries satisfy
$$
\mathbb E\,P A_\omega^x P^*=PA^xP^*,\qquad
\mathbb E(A_\omega^x)_{3,3}=(A^x)_{3,3}.
\tag{415.3}
$$
The compressed power on the right is diagonal in $f_1,f_2$
because it is $\sum_\lambda\lambda^x F_\lambda$. The diagonal
identities are the permutation marginals in the chosen basis.

Keep $B_\phi$ and every other block identical in this replacement.
The affine energy and Gibbs fields agree in expectation by their
occupation diagonals. Every mixed trace either uses separate
power diagonals or uses the double-interface entry of the
compressed power against the fixed power of $B_\phi$. This is
the signed expansion of §411. Hence the energy agrees in
expectation for each mode, and relative entropy agrees because
the spectrum is preserved. Each replacement has at most the
off-diagonal pairs $(0,5)$ and $(2,7)$, both with difference $101$.
The fixed-difference inequality of continuation III Theorem
145.1 applied to each replacement gives (415.1).

With two distinct eigenvalues the compressed effects are
$F$ and $I_L-F$, so they commute. Finally the full phase
Rayleigh quotient from §411 and the relative-entropy averaging
identity there give (415.2). Strict positivity of $g$ and the
zero set of relative entropy give the equality assertion.
$\square$

## 416. Exact criterion for the all-power interpolation

**Theorem 416.1 (Converse).** In three dimensions the isospectral
ensemble on $L\oplus\operatorname{span}\{|3\rangle\}$ satisfying
(415.3) for all $x>0$ exists exactly when the $F_\lambda$
commute. For simple spectrum this is equivalent to $A$ having
an eigenvector entirely in $L$.

**Proof.** Sufficiency is the construction of Theorem 415.1.
For necessity, the case of at most two distinct eigenvalues
already has commuting effects. With simple spectrum the powers
zero, one and two recover the three spectral projections
by interpolation. Thus the expected compressed sampled
projections are exactly the $F_\lambda$. If one effect vanishes,
its original eigenvector is the spectator and the other two
effects are complementary projections on $L$. Otherwise all
three are nonzero rank one. For each eigenvalue, test the
expected compressed projection on a vector perpendicular to
its rank-one effect. Positivity forces each sampled compressed
projection for that eigenvalue to have the same supporting
line whenever it is nonzero, almost surely. Each sampled block
has two nonzero orthogonal compressed projections. Thus two
of the three lines are orthogonal and their effects are diagonal
in that basis. The third is their complement in $I_L$ and
commutes as well.

An eigenvector in $L$ yields one full rank-one projection
and the other compressed vectors lie in its orthogonal
line. Conversely, if all three eigenvectors have nonzero
spectator components, then the inner product of each pair of
compressed vectors is minus the product of those components,
with the first conjugated. None vanishes and no pair is
orthogonal. Three nonzero commuting rank-one effects summing
to $I_L$ must contain two orthogonal lines, a contradiction.
$\square$

The Fourier block of §414 violates the criterion. Theorem
415.1 proves the original inequality on the commuting-compression
class. The determinant for general three-level $A$ remains open.
The independent Codex CLI proof supplies the exact reduction and
replay. These are ordinary mathematical proofs.
[Wu v1, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54)

## 追加锚（本行以下为增补区）

## 417. The weighted interface moment on the full Fourier family

For fixed $B$ spectrum $h,l$ and physical parameters as in §411,
define the increasing function
$$
f(x)=t_2^{p-1}(h^{1/p}-l^{1/p})x^{1-1/p}
 +t_2(h^{1-1/p}-l^{1-1/p})x^{1/p}.
$$
Thus the actual phase coupling is $z=(f(A))_{5,0}$.

**Theorem 417.1 (Fourier positivity).** Let $U$ be the
three-dimensional Fourier unitary of §414 and let $W$ be any
diagonal unitary. For every $A=WU\operatorname{diag}(\lambda_i)U^*W^*$
with $\lambda_i\ge0$, the inequality (415.1) and the strengthened
determinant (415.2) hold for every physical real $p>1$, finite
thermal tuple, and actual $B_\phi$ and singleton masses of §411.

**Proof.** Rearrange the three values $f_i=f(\lambda_i)$ increasingly,
and put $M=f_3-f_1$. Fourier orthogonality gives
$$
|z|^2=\frac{f_1^2+f_2^2+f_3^2-f_1f_2-f_1f_3-f_2f_3}{9}
=\frac{M^2-(f_2-f_1)(f_3-f_2)}9\le M^2/9.
$$
The diagonal unitary only changes the phase of $z$.
Every positive power of $A$ has uniform occupation diagonals.

Choose the singleton eigenvalue with probability $1/3$ for
each of the three eigenvalues. Assign the two remaining
eigenvalues to the plane vectors
$(|0\rangle\pm\eta|5\rangle)/\sqrt2$ in descending order,
where $|\eta|=1$. This is an isospectral ensemble with the correct
power diagonals and mean weighted off-diagonal entry
$$
\frac{\eta}{6}\big[(f_2-f_1)+(f_3-f_1)+(f_3-f_2)\big]
=\eta M/3.
$$
Mix opposite values of $\eta$ in the direction of $z$ to attain
$z$, using the preceding bound. The case $z=0$ uses equal opposite
phases, which also works if $M=0$. The power diagonals preserve
all one-edge mixed traces and the Gibbs field. The double
interface uses the single weighted moment $z$, which is also
preserved. The spectrum preserves entropy. Keeping the actual
$B_\phi$ and the singleton masses, each comparison state has the
single fixed difference $101$. Apply continuation III Theorem
145.1 and average. This proves (415.1) for all phases and strengths.
The Rayleigh quotient of §411 then gives (415.2). $\square$

## 418. A sharp limitation of weighted interpolation

**Theorem 418.1 (Weighted moment obstruction).** In the same
coordinates take the three eigenvectors
$$
u_1=(1/\sqrt2,-1/\sqrt6,1/\sqrt3),\quad
u_2=(0,\sqrt{2/3},1/\sqrt3),\quad
u_3=(1/\sqrt2,1/\sqrt6,-1/\sqrt3)
$$
with distinct eigenvalues $\lambda_1<\lambda_2<\lambda_3$.
Among isospectral ensembles supported on the interface plane
and its singleton, preserving all power diagonals in expectation
forces
$$
|\mathbb E(f(A_\omega))_{5,0}|\le(f_3-f_1)/6 .
$$
The bound is attained in the comparison class, while the actual
moment is $\sqrt3(f_3-f_1)/6$.

**Proof.** Three-point interpolation from powers zero, one and
two recovers the spectral diagonals. The eigenvalue $\lambda_2$
is assigned to the singleton with probability $1/3$. Its
projector has zero diagonal at coordinate $0$ in the actual
block. Thus whenever $\lambda_2$ lies in the comparison plane,
its rank-one projector must be supported on coordinate $5$,
so both plane eigendirections are coordinate lines and their
weighted moment is zero. Otherwise the plane eigenvalues are
$\lambda_1,\lambda_3$, and their greatest off-diagonal modulus
is $(f_3-f_1)/2$. Multiplying by $1/3$ proves the bound.
It is attained by choosing each singleton with probability
$1/3$, using a balanced plane when $\lambda_2$ is the singleton
and placing $\lambda_2$ at coordinate $5$ otherwise. This gives
the stated eigenvectors' spectral diagonals, while direct
multiplication gives their actual weighted moment. $\square$

For a faithful original witness take $p=3$, root odds $(2,2,16)$,
$A$ spectrum $(1,8,27)/48$, $h=8/48$, $l=1/48$, and singleton
masses $1/48$. Then $f_3-f_1=11/12$.
At $c=s=1/\sqrt2$ and $\phi=\pi$, the actual deficit is below
the mean of these diagonal-preserving comparisons by at least
$11(\sqrt3-1)/288$. Their endpoint deficits and entropy agree
in expectation, and (411.1) identifies the difference.
The unrestricted determinant sign remains open. Theorems
417.1 and 418.1 use ordinary mathematical proof and exact
replay of the physical interface.
[Wu v1, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54)

## 追加锚（本行以下为增补区）
## 419. The full weighted-moment disk at fixed power diagonals

Use the three-level block $A$ on $(0,5,3)$ of §411, with distinct
eigenvalues $\lambda_1<\lambda_2<\lambda_3$. Let $a_i,b_i,q_i$
be the diagonal entries of the $\lambda_i$ spectral projector at
$0,5,3$, respectively. The three rows sum to one and
$a_i+b_i+q_i=1$. For a real function $f$ on the spectrum put
$D_{ij}=|f(\lambda_i)-f(\lambda_j)|$. Set

$$
\begin{aligned}
I={}&[\max(0,a_1-q_2,q_3-a_2),\ \min(q_3,a_1,q_1+q_3-a_2)],\\
F(x)={}&D_{12}\sqrt{x(q_3-x)}
+D_{13}\sqrt{(a_1-x)(q_2-a_1+x)}\\
&+D_{23}\sqrt{(a_2-q_3+x)(q_1-a_2+q_3-x)}.
\end{aligned}
$$

**Theorem 419.1 (Attained isospectral comparison disk).**
Consider random blocks $A_\omega$ isospectral to $A$ and block
diagonal on $\operatorname{span}(0,5)\oplus\operatorname{span}(3)$.
Require their expected diagonals of all positive powers to agree
with those of $A$. Then $I$ is nonempty and the attainable values
of $\mathbb E(f(A_\omega))_{5,0}$ are exactly the closed disk of
radius $M=\max_{x\in I}F(x)$. The boundary needs at most three
blocks and the full disk at most six. The same disk applies if
only the diagonals of powers $1$ and $\theta$ are fixed for some
$0<\theta<1$.

**Proof.** Power diagonals determine the three expected spectral
diagonals by interpolation on the spectrum. For the last assertion
the three functions $1,\lambda,\lambda^\theta$ are independent
on three distinct nonnegative points by strict concavity. The
eigenvalue on coordinate $3$ is $\lambda_k$ with probability $q_k$.
Let $x$ be the unconditional spectral mass of $\lambda_1$ on
coordinate $0$ when the two plane eigenvalues are $\lambda_1,\lambda_2$.
The two unconditional masses at coordinate $0$ for each plane pair
are

$$
(x,q_3-x),\qquad (a_1-x,q_2-a_1+x),\qquad
(a_2-q_3+x,q_1-a_2+q_3-x).
$$

Their nonnegativity gives $I$. The masses at coordinate $5$ are
obtained by swapping each pair and sum to $b_i$ as required.
A Birkhoff decomposition of the bistochastic diagonal matrix gives
an admissible ensemble of diagonal blocks, so $I$ is nonempty.

In a plane with eigenvalues $\lambda_i,\lambda_j$, a spectral
projector with coordinate-$0$ mass $r$ has off-diagonal modulus
$\sqrt{r(1-r)}$ and arbitrary phase. On an event of probability
$q_k$ with unconditional mass $u$, Cauchy–Schwarz bounds its
weighted expected off-diagonal by $D_{ij}\sqrt{u(q_k-u)}$.
Equality is achieved by taking one projector with mass $u/q_k$
and a constant chosen phase, omitting events of probability zero.
Align all three weighted phases to any chosen direction and take
a maximizer of the continuous $F$. The triangle inequality gives
the radius bound and the aligned construction attains the circle.
Mix two opposite boundary ensembles to attain every interior
point. $\square$

## 420. A non-Fourier class of actual CAR determinants

Let $f$ be the increasing physical weight of §411 with $B$ eigenvalues
$h\ge l\ge0$, and let $z=(f(A))_{5,0}$. Denote by $c_*$ the sharp
actual-temperature diagonal coefficient of III §143, by $\alpha$
the coefficient in Wu's (3.54), and put $g=c_*-\alpha>0$.

**Theorem 420.1 (Weighted criterion and balanced spectral diagonals).**
The comparison with fixed power diagonals preserves the actual
double-interface term exactly if and only if $|z|\le M$. When this
holds, the signed CAR deficit obeys $\Delta\ge gR$ for every
mixing strength and phase of $B$. Equivalently the phase matrix
$H$ of §411 satisfies

$$
H\ge g\operatorname{diag}(R_+,R_-),\qquad
(d_+-gR_+)(d_--gR_-)\ge\gamma_2^2 |z|^2.
$$

In particular these conclusions hold whenever
$(A^x)_{00}=(A^x)_{55}$ for every $x>0$, for all real $p>1$
and all finite physical thermal tuples. This class includes
noncommuting compressed spectral effects and non-Fourier frames.

**Proof.** By §411 the only extra signed mixed term is the
$J_2$ term proportional to
$\operatorname{Re}(e^{-i\phi}z)$. Matching its complex moment
matches it for every phase. The ensemble from Theorem 419.1
preserves all other mixed and affine terms in expectation
through the power diagonals, and preserves spectral entropy
through isospectrality. Each comparison has its only possible
coherences on $0\!-\!5$ and $2\!-\!7$. Both have XOR $101$,
so the actual signed fixed-XOR bound of III §145 gives
$\Delta\ge gR$ under averaging. The phase Rayleigh quotient
then gives the matrix inequality and its determinant.

For simple spectrum the balanced power diagonals mean $a_i=b_i$,
hence $a_i=(1-q_i)/2$. Taking $x=q_3/2$ maximizes each
square root separately, giving

$$
M=(q_3D_{12}+q_2D_{13}+q_1D_{23})/2
=a_1D_{12}+a_3D_{23}.
$$

With $r_i=(u_i)_5\overline{(u_i)_0}$ for the three normalized
spectral vectors, row orthogonality gives $\sum_i r_i=0$ and
$|r_i|=a_i$. Thus $z=-D_{12}r_1+D_{23}r_3$, which lies in the
disk by the triangle inequality. Repeated spectra are covered
by §415. A singleton $B$ spectrum gives $f=0$.

For a concrete frame, take its first two rows to be
$(\sqrt3,2,\sqrt5)/\sqrt{12}$ and
$(\sqrt3,2i,-(3+4i)/\sqrt5)/\sqrt{12}$. They have unit norm
and inner product zero, so they extend to a unitary. Their
squared moduli are $a=b=(1/4,1/3,5/12)$ and the third row
has squared moduli $q=(1/2,1/3,1/6)$. The simple-spectrum
compression fails the commutativity criterion of §416 since
every spectral vector has nonzero third coordinate. The
nonuniform moduli exclude a Fourier frame. For strictly
increasing $f$ the triangle inequality is strict because
the three lengths $a_i<1/2$ form a nondegenerate triangle.
The endpoints of $I$ and the maximum of $F$ are continuous
in the frame parameters, as is seen by parametrizing $I$
by a fixed unit interval. Hence the disk inclusion persists
on an open neighborhood at each fixed strictly increasing
physical weight. $\square$
[Wu, arXiv:2610.33686v1, Remark 3.15 and (3.54)](https://arxiv.org/abs/2610.33686v1)

## 421. A uniform failure of the same comparison with every coordinate present

**Theorem 421.1 (Open set of strict comparison failures).**
Take the real orthogonal frame with rows

$$
(1/\sqrt2,0,1/\sqrt2),\quad
(-1/\sqrt6,\sqrt{2/3},1/\sqrt6),\quad
(1/\sqrt3,1/\sqrt3,-1/\sqrt3),
$$

and multiply its first two rows by the rotation with first row
$(C,S)$ and second row $(-S,C)$, where $C=399/401$ and $S=40/401$.
The rotated frame has every entry nonzero. For any distinct
nonnegative eigenvalues and any strictly increasing real $f$,
this frame gives $z-M>(f(\lambda_3)-f(\lambda_1))/40$.
For the physical weight and worst phase with equal mixing in
$B$, every comparison of Theorem 419.1 has deficit exceeding
the original deficit by more than
$\gamma_2(f(\lambda_3)-f(\lambda_1))/40$.
The failure persists in a neighborhood in the complex frames.

**Proof.** Write $d=f(\lambda_2)-f(\lambda_1)$, $e=f(\lambda_3)-
f(\lambda_2)$ and $B_f=d+e$. Since $C>\sqrt3S>0$ all entries
of the rotated frame are nonzero. Its third row remains uniform
and $a_2=2S^2/3$. The plane moment for pair $13$ is at most
$B_f/6$. In the other two pairs the coordinate-$0$ mass of
eigenvalue $2$ is at most $a_2$, so their combined moment
is at most $B_f\sqrt2 S/3$. The unrotated moment is
$\sqrt3 B_f/6$, with row-$5$ minus row-$0$ difference
$(d-e)/3$ for the diagonal of $f(A)$. Direct rotation gives
$z=(C^2-S^2)\sqrt3 B_f/6+CS(d-e)/3$. Hence

$$
\frac{z-M}{B_f}
\ge \frac{(C^2-S^2)\sqrt3-2CS-1-2\sqrt2S}{6}
> \frac{90269}{3216020}>\frac1{40}.
$$

The strict rational bound uses $\sqrt3>17/10$ and
$\sqrt2<3/2$. With $h>l$ the physical weight is strictly
increasing for every finite tuple and real $p>1$. The least
possible comparison cross term at equal mixing is
$-\gamma_2 M$ and the true one is $-\gamma_2 z$ at phase $\pi$.
Their endpoint terms agree in expectation. Continuity gives
the neighborhood assertion. For example, use $p=3$,
root odds $(2,2,16)$, $A$ eigenvalues $(1,8,27)/48$,
$B$ eigenvalues $(1,8)/48$ and three singleton masses $1/48$.
This is a faithful physical witness. Its deficit is positive
in the exact replay of the cubic phase family. The strict
obstruction concerns the isospectral comparison, with the
generic sign of the Wu determinant still open. $\square$

The weighted-moment disk and its physical consequences were
developed in an independent Codex CLI research pass. Exact rational
and complex-radical calculations replay the displayed examples and
the signed CAR identity in the cubic instance.

## 追加锚（本行以下为增补区）
## 422. Spectrum-varying compression across the physical interface

Use the signed three-CAR experiment of §411, with $A$ on
$(0,5,3)$, $B$ on $(2,7)$ and singleton coordinates $1,4,6$.
Write $R$ for relative entropy from the product thermal density,
$E=\sum_j E_j$ for the signed energy and $\Delta=E-\alpha R$.
Let $V=Z\otimes I\otimes Z$ and let
$\widehat\rho=(\rho+V\rho V)/2$. This replaces $A$ by its
pinching $\widehat A$ on the plane $(0,5)$ and singleton $3$.
It fixes $B$ and the other singleton masses. Put
$C(A)=\operatorname{Tr}(A\log A)-\operatorname{Tr}(\widehat A\log\widehat A)$.
Let $c_*$ be the exact fixed-XOR coefficient of III §§143–145
and $g=c_*-\alpha>0$.

**Theorem 422.1 (Entropy cost of the physical reflection).**
For every real $p>1$ and every finite nonnegative thermal tuple,
including singular blocks,

$$
E(\rho)\ge E(\widehat\rho),\qquad
R(\rho)=R(\widehat\rho)+C(A),\qquad
\Delta(\rho)\ge g R(\widehat\rho)-\alpha C(A).
$$

For fixed $B$ eigenvalues and its two diagonal endpoints $Q_\pm$,
the actual phase matrix $H$ satisfies

$$
H\ge g\operatorname{diag}(R(\widehat Q_+),R(\widehat Q_-))
      -\alpha C(A)I.
\tag{422.1}
$$

**Proof.** Each mixed energy term is a negative coefficient
times the jointly concave Lieb trace
$\operatorname{Tr}(X^a JY^{1-a}J^\ast)$ with $X=Y=\rho$
and $0<a<1$. Affine terms preserve convexity of $E_j$.
The reflection conjugates $J_1,J_2,J_3$ to $-J_1,J_2,-J_3$,
so the jump signs cancel while the actual affine and mixed
terms remain invariant. Convexity gives $E_j(\widehat\rho)\le
E_j(\rho)$ term by term. The reflection commutes with the
thermal density, so the thermal logarithmic field is preserved.
The entropy cost is $C(A)\ge0$ by entropy concavity. These
identities extend to singular blocks by continuity.

The only remaining coherences of $\widehat\rho$ are $0$ with
$5$ and $2$ with $7$, both of XOR $101$. The fixed-XOR
inequality gives $E(\widehat\rho)\ge c_* R(\widehat\rho)$
and hence the lower bound. The entropy cost is constant as
$B$ ranges over its unitary orbit. Its Gibbs field and its
pinched Gibbs field have the same endpoint affine weights.
Apply the signed phase Rayleigh quotient of §411 to all
mixing strengths and phases to obtain (422.1). $\square$

## 423. A positive physical family outside the comparison disk

Use $m=97/500$, $r=1/100$, $A$ eigenvalues
$m(1-u),m,m(1+u)$, $B$ eigenvalues $m/2,3m/2$,
and three singleton masses $r$. Use the fully nonzero frame
of §421, or allow any complex frame when stated below.

**Theorem 423.1 (Strict positivity transverse to the disk).**
For the fully nonzero frame, for every fixed real $p>1$ and
every finite thermal tuple there is an explicit strictly
positive radius in $u$ on which $\Delta\ge(g/2)R$.
Uniformly for all real $p>1$, thermal odds in $[1,2]$,
and $0\le u\le1/4$, one has

$$
H\ge\tfrac1{12}\operatorname{diag}(R(Q_+),R(Q_-))
           +\tfrac{4327}{2295000}I .
$$

The strictly positive $u$ examples lie outside the disk of
§419 by Theorem 421.1. For every complex frame the range
$0\le u\le1/5$ has the analogous bound with scalar
$179093/297360000$.

**Proof.** A lower bound on $c_*$ valid at every tuple is
$2/(1+e^\beta)$ with $\beta=\max_j b_j$. Indeed, for binary
Gibbs law $(a,1-a)$ with $a\le1/2$ and binary mass $q$, put
$x=(1-a)q/a$, $y=1-q$ and $\xi=1/p$. Cauchy–Schwarz applied
to the integrals of the two power derivatives gives

$$
(x^\xi-y^\xi)(x^{1-\xi}-y^{1-\xi})
\ge 4\xi(1-\xi)(\sqrt x-\sqrt y)^2 .
$$

In the energy normalization of III §143 this yields energy
at least $2a(1-a)(F_0-F_1)^2$, where
$F_0=\sqrt{q/a}$ and $F_1=\sqrt{(1-q)/(1-a)}$.
The entropy variational formula as the infimum of
$\sum_i\mu_i[F_i^2\log(F_i^2/s)-F_i^2+s]$ and
$\mu\le2(1-a)(1/2,1/2)$ bound the Gibbs entropy by
$2(1-a)$ times the uniform entropy. The latter is at most
$(F_0-F_1)^2/2$ by III §143. This gives the coefficient
$2a$ in each coordinate and the stated minimum. Also
$\alpha^{-1}=\beta[\coth(\beta/(2p))+\coth(\beta/(2p'))]/(pp')
\ge2$, where $p'=p/(p-1)$ and the zero-temperature-parameter
value follows by continuity. Thus $c_*\ge2/3$ and
$\alpha\le1/2$ over the uniform thermal cap.

A density with occupation masses $q>r$ at $0,6$ has entropy
at least $(q-r)^2/[2(q+r)]$. Dephase and group those two
occupations by the relative entropy chain rule. Conditional
on the group the Gibbs probability of occupation $0$ is at
most $1/2$, since $D_6/D_0=e^{b_1+b_2}\ge1$. Move that
reference probability up to $1/2$ and use the binary bound
$D_{\mathrm{bin}}(v\Vert1/2)\ge2(v-1/2)^2$ from its second
derivative. This proves the floor, which increases with $q$.

In the §421 frame, the plane compression of
$U\operatorname{diag}(-1,0,1)U^\ast$ has characteristic
polynomial $z^2-1/3$ because the singleton row has uniform
squared moduli. Its singleton diagonal is zero. Therefore
$\widehat A$ has eigenvalues $m(1\pm u/\sqrt3),m$. With
$L(v)=(1+v)\log(1+v)+(1-v)\log(1-v)$,

$$
C(A)=m[L(u)-L(u/\sqrt3)]\le (2m/3)u^2/(1-u^2).
$$

The inequality follows by integrating $L'(v)=2\operatorname{atanh}v$.
The mass at zero is at least $m$ since the positive row
rotation in §421 makes the zero diagonal of the centered
block nonnegative. The preceding entropy floor is thus
$L_0=529/6375$ after pinching. Equation (422.1) gives
$\Delta\ge(g/2)R$ whenever
$u^2\le3gL_0/[2m(c_*+\alpha)+3gL_0]$.
Under the uniform cap, subtracting $R/12$ from $\Delta$
leaves at least $(R(\widehat\rho)-7C(A))/12$.
For $u\le1/4$, insert $C(A)\le97/11250$ and $L_0$ to
obtain the first strict constant.

For an arbitrary frame and $u\le1/5$, occupation zero has
mass at least $4m/5$. This gives the floor $131769/2065000$.
Convexity of $x\log x$ at trace $3m$ gives
$C(A)\le m L(u)\le m u^2/(1-u^2)\le97/12000$.
Substituting in the same difference proves the second constant.
The phase Rayleigh quotient gives both matrix conclusions.
$\square$

The fixed-XOR inequality and the disk separation are reused
from the earlier volumes. The spectrum-varying entropy estimate
and the explicit physical families were proved and replayed in
a Codex CLI research pass. General three-level spectra outside
the disk remain an open case.
[Wu v1, Remark 3.15](https://arxiv.org/abs/2610.33686v1)

## 追加锚（本行以下为增补区）
## 424. Spectral moments of the signed physical energy

Use the signed physical normalization of §411. Let $A_j=e^{b_j}$,
$\beta=\max_j b_j>0$ and $\theta=1/p$, where $p>1$. For a faithful
density with eigenpairs $(\lambda_i,u_i)$ set
$d_{jik}=\log(A_j\lambda_i/\lambda_k)$ and
$P_{jik}=|\langle u_i,J_j u_k\rangle|^2$. Define

$$
T_n=\sum_{j,i,k}\frac{\sqrt{A_j\lambda_i\lambda_k}}{1+A_j}
          (d_{jik}/\beta)^{2n}P_{jik},
\qquad
C_n=T_n-\frac{R}{2\beta\sinh(\beta/2)} .
$$

**Theorem 424.1 (A sufficient comparison for all real exponents).**
With $q=(1-2\theta)^2$ and $S_n(q)=\sum_{l=0}^{n-1}q^l$, the
actual deficit is

$$
\Delta_p=4\sum_{n\ge1}\frac{(\beta/2)^{2n}}{(2n)!}S_n(q)C_n.
\tag{424.1}
$$

If $C_1\ge\delta\ge0$ and every other $C_n$ is nonnegative, then
$\Delta_p\ge\beta^2\delta/2$ simultaneously for every real $p>1$.

**Proof.** Expanding the two directed mixed traces in the spectral
basis gives the energy per ordered pair with $x=A_j\lambda_i$ and
$y=\lambda_k$ as

$$
\frac{P_{jik}[x+y-x^\theta y^{1-\theta}-x^{1-\theta}y^\theta]}
     {2\theta(1-\theta)(1+A_j)}.
$$

The squared modulus retains the physical signs through the matrix
element of $J_j$. The bracket is
$2\sqrt{xy}[\cosh(d_{jik}/2)-\cosh((1-2\theta)d_{jik}/2)]$.
The reference coefficient is
$[\cosh(\beta/2)-\cosh((1-2\theta)\beta/2)]/
  [2\theta(1-\theta)\beta\sinh(\beta/2)]$.
Expanding the hyperbolic cosines and using
$(1-q^n)/(1-q)=S_n(q)$ gives (424.1). The spectral sum is finite
and each series is absolutely convergent. All scalar coefficients
in (424.1) are positive and $S_1=1$. $\square$

## 425. A nonflat three-CAR family at fixed temperature

Set the Gibbs odds to $(8,8,4096)$ and let
$x=(a,8,28-a)$ for $a\in[99/100,101/100]$.
For $t\in[0,1/20]$ set $C=(1-t^2)/(1+t^2)$,
$S=2t/(1+t^2)$. Let $U(t)$ be the frame of §421 with this
row rotation. On $(0,5,3)$ take the spectrum $x/48$ in that
frame, with arbitrary additional diagonal occupation phases.
On $(2,7)$ take $B=(I+7vv^\ast)/48$ with
$v=(c,e^{i\phi}s)$, $c^2+s^2=1$, and take the three singleton
masses to be $1/48$.

**Theorem 425.1 (Uniform signed determinant on the nonflat strip).**
For every such density and every real $p>1$, the actual phase
matrix in §411 satisfies

$$
H_p\ge \frac{42849}{62500}I,\qquad
H_p\ge \frac1{10}\operatorname{diag}(R(Q_+),R(Q_-))
                +\frac{1181}{15625} I .
$$

This includes the former $(1,8,27)/48$ frame at the fully nonzero
rotation $t=1/20$, which lies strictly outside the comparison disk.

**Proof.** For the real frame let $a_i,b_i,q_i$ be its squared
entries in the respective rows $0,5,3$ and $r_i$ the product of its
entries in rows $0,5$. In particular $q_i=1/3$. Write
$k_j(x,y)=\sqrt{A_jxy}[\log(A_jx/y)/\beta]^{2n}/(1+A_j)$
in mass units before dividing by $48$, and put

$$
F_i=a_i k_1(x_i,1)+b_i k_1(1,x_i)+q_i k_2(1,x_i)
             +a_i k_3(x_i,1)+b_i k_3(1,x_i).
$$

The endpoint and mixed entries of $T_n$ are

$$
\begin{aligned}
48 T_n^+={}&\sum_i[F_i+q_i k_1(x_i,1)+a_i k_2(x_i,8)
                    +b_i k_2(x_i,1)+q_i k_3(8,x_i)]
                    +k_1(8,1)+k_2(1,1)+k_3(1,1),\\
48 T_n^-={}&\sum_i[F_i+q_i k_1(x_i,8)+a_i k_2(x_i,1)
                    +b_i k_2(x_i,8)+q_i k_3(1,x_i)]
                    +k_1(1,1)+k_2(1,1)+k_3(1,8),\\
48 o_n={}&\sum_i r_i[k_2(x_i,1)-k_2(x_i,8)].
\end{aligned}
$$

These formulas follow by expanding the occupation edges of §411.
In particular the double interface is $|0\rangle\langle2|
-|5\rangle\langle7|$, so its high-$B$ spectral weight has
mixed term $-2r_i cs\cos\phi$. The other edge contributions
give the displayed one-variable terms. Diagonal occupation
phases only multiply the off-diagonal matrix entry by a unit
scalar and hence preserve every matrix bound.

For the endpoint with mass $h\in\{8,1\}$ on occupation $2$,
let $d_0=\sum_i a_i x_i$, $d_5=\sum_i b_i x_i$ and
$(q_1,q_2,q_3)=(d_0+13+h,d_0+2+d_5,d_0+h+2)/48$.
The exact entropy is

$$
R_h=\frac{\sum_i x_i\log x_i+8\log8}{48}-\log48+
2\log9+\log4097
-3\log2(1-q_1)-3\log2(1-q_2)-12\log2(1-q_3),
$$

where $\log2$ in the last terms is the constant $\log(2)$.
Thus $C_n$ is the phase Rayleigh quotient of the matrix $M_n$
with diagonal $T_n^\pm-R_{8,1}/[2\beta\sinh(\beta/2)]$ and
off-diagonal $o_n$.

A finite rational interval calculation gives the following
uniform enclosing bounds.

| $n$ | Lower bound on both diagonal entries | Upper bound on $|o_n|$ |
| --- | --- | --- |
| 1 | $11/500$ | $1/2500$ |
| 2 | $37/10000$ | $103/100000$ |
| 3 | $17/10000$ | $61/100000$ |

Here is the reconstruction of the certificate. Cover the rectangle
by the closed products of $20$ intervals of width $1/1000$ in $a$
and $20$ intervals of width $1/400$ in $t$. Set $z=C^2-S^2$,
$w=2CS$. Use the endpoint values in decreasing and increasing
order respectively, since $z=\cos(4\arctan t)$ and
$w=\sin(4\arctan t)$ there. Compute the row weights as

$$
\begin{aligned}
a_i&=(1/3+z/6-w/(2\sqrt3),\ (1-z)/3,\ 1/3+z/6+w/(2\sqrt3))_i,\\
b_i&=(1/3-z/6+w/(2\sqrt3),\ (1+z)/3,\ 1/3-z/6-w/(2\sqrt3))_i,\\
r_i&=(-w/6-z/(2\sqrt3),\ w/3,\ -w/6+z/(2\sqrt3))_i.
\end{aligned}
$$

Substitute in the displayed entry formulas using outward interval
rounding to the grid of denominator $10^{30}$. For square roots
use integer square roots and add one grid unit to the upper end.
For logarithms of rational endpoints reduce $v=2^j u$ with
$1\le u\le2$, then enclose $\log u$ by the first $45$ terms of
$2\sum_{l\ge0} z_0^{2l+1}/(2l+1)$, $z_0=(u-1)/(u+1)$,
with upper remainder $2z_0^{91}/[91(1-z_0^2)]$.
Monotonicity handles the interval log endpoints. The rational
comparisons on the $400$ boxes give the table and
$\max(R_8,R_1)<1207/200<61/10$. Subtracting the off-diagonal
bounds gives $M_1\ge I/50$, $M_2\ge I/400$ and $M_3\ge I/1000$.

For $n\ge4$, retain the actual $J_3$ edge from singleton $1$
to occupation $0$ in the top $A$ eigenvector. This squared
target overlap is $1/2+CS/\sqrt3-S^2/3\ge1/2$. The same log
enclosures give $69/100<\log2<347/500$ and
$\log x_3\ge\log(2699/100)>329/100$. Hence
$\log x_3/\beta>79/200$. Its contribution alone gives

$$
T_n>\frac{64\cdot5}{4097\cdot96}(279/200)^8,\qquad
\frac{R}{2\beta\sinh(\beta/2)}<\frac{1952}{169533}.
$$

Here $\sinh(\beta/2)=4095/128$. The first rational bound
exceeds the second by more than $1/10000$. This proves
positivity of every remaining $M_n$, including the infinite
tail. Applying (424.1) and retaining the first moment gives
$H_p\ge\beta^2I/100\ge (42849/62500)I$. Subtract the entropy
diagonal divided by ten and use the preceding bound $61/10$
to obtain the remaining scalar $1181/15625$. The signed
determinant follows through the two-by-two principal minors.
$\square$

The moment criterion and the exact $400$-box replay were
developed in a Codex CLI research pass. The spectral kernel
identity is already present in the main repository. The
general determinant over arbitrary spectra and temperatures
remains open.
[Wu v1, Remark 3.15](https://arxiv.org/abs/2610.33686v1)

## 追加锚（本行以下为增补区）
## 426. Strict all-exponent positivity with a negative moment

Use the faithful nonflat strip of §425, with its entire range
of spectra, frames, phases and $B$ mixing strengths. Now put
the actual Gibbs odds at $(8^m,8^m,4096^m)$ with arbitrary
real $m\ge6$, so $\beta=12m\log 2$. Keep the physical signed
energy and the coefficients $C_n$ of §424.

**Theorem 426.1 (Cold half-line and moment compensation).**
For every density in this strip, every real $m\ge6$ and
every real $p>1$,

$$
\Delta_p>\frac{33}{140}\alpha_p(\beta),\qquad
e^{\beta/2}C_{\lfloor2m\rfloor}<-\frac1{20}.
$$

The first bound is a strict lower bound on the entire
phase matrix, and the second is a strict negative upper
bound on the corresponding moment matrix. In particular
the actual signed determinant is positive on this entire
cold half-line.

**Proof.** Write $q_j$ for the occupation probability
$\operatorname{Tr}(\rho J_jJ_j^\ast)$ and put
$Q=(q_1+q_2)/4+q_3$, $S_\rho=-\operatorname{Tr}\rho\log\rho$.
The exact entropy is
$R=\beta Q-S_\rho+\zeta$, where
$\zeta=2\log(1+e^{-\beta/4})+\log(1+e^{-\beta})$.
By the occupation counts of §425,
$q_1=q_3+11/48$, $q_2=13/24$ and $Q=5q_3/4+37/192$.
The squared top eigenvector entry in occupation zero is
at least $1/2$, so its diagonal mass in units of $1/48$
is greater than $13$. It follows that $q_3>1/3$ and
$q_1,q_2>1/2$. The eigenvalue ratio is below $32$.
Also $\operatorname{Tr}\rho^2\le4312601/11520000<3/8$
by the explicit eigenvalues in §425. Jensen and the entropy
maximum in dimension eight give
$\log(8/3)<S_\rho\le3\log 2$.

Put $N=\lfloor2m\rfloor$. In the rescaled moments
$e^{\beta/2}T_N$, the absolute normalized gap for modes $1,2$
is at most $1/3$ because
$|\log(\lambda_i/\lambda_k)|<5\log2$. Their aggregate
contribution is at most $2^{9m/2}3^{-2N}<9\cdot3^{-m}$.
Here Cauchy–Schwarz bounds
$\sum\sqrt{\lambda_i\lambda_k}P_{jik}$ by
$\sqrt{q_j(1-q_j)}\le1/2$ for each mode. For mode $3$
put $r=1/2+2N/\beta$, which lies in $(1/2,1)$.
Using $\log(1+u)\le u$ on the gap factor, its contribution
is at most $\sum\lambda_i^r\lambda_k^{1-r}P_{3ik}$.
Weighted arithmetic-geometric mean bounds this by
$r q_3+(1-r)(1-q_3)\le\max(q_3,1/2)$.
Meanwhile the rescaled entropy term is
$R/[\beta(1-e^{-\beta})]\ge Q-1/(4m)$.
Since $Q-\max(q_3,1/2)\ge7/64$, we obtain

$$
e^{\beta/2}C_N<-7/64+1/24+1/81=-287/5184<-1/20.
$$

For positivity recombine the original two negative mixed
terms in each mode. Let $\theta=1/p$, $p'=p/(p-1)$,
$F_j=2E_j/(pp')$ and
$H_\theta(x)=(1-e^{-\theta x})(1-e^{-(1-\theta)x})$.
Hölder with the finite measure of weights $P_{jik}$ gives
$\sum\lambda_i^{1-\theta}\lambda_k^\theta P_{jik}
\le q_j^{1-\theta}(1-q_j)^\theta$, and likewise with
the exponents exchanged. Thus the physical energy satisfies

$$
F_j\ge \frac{q_j}{1+e^{-b_j}}
       H_\theta\bigl(b_j+\log(q_j/(1-q_j))\bigr).
$$

By symmetry take $\theta\le1/2$, and write
$H=H_\theta(\beta)$, $\epsilon=e^{-\beta/8}$ and
$u=e^{-\beta}$. For $j=1,2$ the positive log-odds shift
can be omitted in the lower bound by monotonicity. On
the $\theta$ factor compare $\beta/4$ with $\beta$ by
concavity, gaining a factor $1/4$. The other factor
contributes at least $1-\epsilon$, and the Gibbs factor
at least $1-\epsilon^2$. Thus
$(F_1+F_2)/H\ge(q_1+q_2)(1-\epsilon-\epsilon^2)/4$.
For mode $3$ a negative log-odds shift has magnitude at
most $\log2$. Concavity on both factors gives
$H_\theta(\beta-\ell)/H\ge(1-\ell/\beta)^2$
for such a shift of magnitude $\ell$. Since $2q_3\ell
\le\log2$ when $q_3<1/2$, this gives in both cases
$F_3/H\ge q_3-q_3u-\log2/\beta$.

Put $G_0=\sum_j F_j/H$. Expanding the last two bounds
and the exact entropy gives

$$
\beta[(1-u)G_0-R/\beta]>
\log(4/3)-\{\zeta+\beta[(\epsilon+\epsilon^2)/2+3u]\}.
$$

The braces are less than $1/20$. Indeed
$\zeta\le2\epsilon^2+u$, and each $\beta e^{-c\beta}$
in the braces decreases from $\beta_0=72\log2>48$.
At $\beta_0$, use $\epsilon=2^{-9}$, $u=2^{-72}$ and
$\beta_0<252/5$ for the rational bound
$(252/5)[(2^{-9}+2^{-18})/2+3\cdot2^{-72}]
+2\cdot2^{-18}+2^{-72}<1/20$.
Since $\log(4/3)>2/7$, the centered bracket exceeds $33/140$.
Finally $\alpha_p=(pp'/2)H/[\beta(1-u)]$ makes the
actual deficit exactly $\alpha_p\beta[(1-u)G_0-R/\beta]$.
Both bounds hold for every $B$ mixing and phase, so their
Rayleigh quotients give the claimed strict matrix inequalities.
The positive coefficients in (424.1) show that the aggregate
of the other moments pays the negative term and retains
the stated deficit surplus. $\square$

The effective cold bounds are analytic on the full half-line.
The Codex CLI replay verifies the rational constants, the
signed spectral table and a separate physical phase fixture.
[Wu v1, Remark 3.15](https://arxiv.org/abs/2610.33686v1)

## 追加锚（本行以下为增补区）

## 427. A bound from the two endpoint exponents

Use the physical signed spin jumps, product Gibbs reference and
normalization of §§411 and 424. Write $b_j$ for the logarithm of
the Gibbs odds at mode $j$, $q_j=\operatorname{Tr}\rho J_jJ_j^*$,
and $x_j=b_j+\log(q_j/(1-q_j))$. Let $\rho$ be faithful and
suppose $x_j>0$ for every mode. Write $R$ for the actual Gibbs
relative entropy and $\alpha_p$ for the coefficient in (3.54).

**Theorem 427.1 (Exponent-uniform occupation bound).** Define

$$
D_j=
\begin{cases}
(q_j-1/(1+e^{b_j})) x_j,&x_j\le\beta,\\
\displaystyle
\frac{\beta(1-e^{-\beta})q_j}{1+e^{-b_j}}
\left(\frac{1-e^{-x_j/2}}{1-e^{-\beta/2}}\right)^2,
 & x_j\ge\beta .
\end{cases}
$$

For every real $p>1$ the unhalved signed deficit obeys
$\Delta_p/\alpha_p\ge \sum_j D_j-R$.

**Proof.** Set $\vartheta=1/p$ and
$h_\vartheta(x)=(1-e^{-\vartheta x})(1-e^{-(1-\vartheta)x})$.
Apply weighted Hölder to the physical spectral table
$|\langle u_i,J_j u_l\rangle|^2$ in §424. For its sums
weighted by $\lambda_i$ and $\lambda_l$ the values are
respectively $q_j$ and $1-q_j$. Thus the two negative
mixed-power terms in the signed energy are bounded above
by $q_j^{1-\vartheta}(1-q_j)^\vartheta$ and
$q_j^\vartheta(1-q_j)^{1-\vartheta}$, before multiplication
by their respective Gibbs factors. Factoring the
resulting energy bound, then using
$\alpha_p=(pp'/2)h_\vartheta(\beta)/[\beta(1-e^{-\beta})]$,
gives the per-mode lower bound on energy divided by
$\alpha_p$ of
$\beta(1-e^{-\beta})q_j h_\vartheta(x_j)/
[(1+e^{-b_j})h_\vartheta(\beta)]$.

For $x>0$ and $t>0$ let
$g(t)=\log(1-e^{-tx})-\log(1-e^{-t\beta})$.
Its second derivative is

$$
g''(t)=
\frac{\beta^2}{4\sinh^2(t\beta/2)}
-\frac{x^2}{4\sinh^2(tx/2)}.
$$

The function $y/\sinh(ty/2)$ strictly decreases in $y>0$,
since $z\cosh z-\sinh z$ is positive for $z>0$ by its
derivative $z\sinh z$. Therefore $g(t)+g(1-t)$ is concave
when $x\le\beta$ and convex when $x\ge\beta$. Its continuous
extension to $[0,1]$ is symmetric. Its minimum is at the
endpoints in the concave case and at $1/2$ in the convex
case. Exponentiating gives the respective factors

$$
\frac{x(1-e^{-x})}{\beta(1-e^{-\beta})},
qquad
\left(\frac{1-e^{-x/2}}{1-e^{-\beta/2}}\right)^2.
$$

In the first case,
$q_j(1-e^{-x_j})/(1+e^{-b_j})=q_j-1/(1+e^{b_j})$.
Subtracting the actual relative entropy proves the bound.
$\square$

## 428. The full intermediate temperature range on the three-mode strip

Use precisely the faithful family of §425 and its rescaled
Gibbs odds $(8^m,8^m,4096^m)$ from §426.

**Theorem 428.1 (Strict all-exponent positivity for every real scale at least one).**
For every real $m\ge1$, every real $p>1$ and every state
in the full physical strip, $\Delta_p>\alpha_p/50$.
In particular the complex phase matrix satisfies
$H_p\succ(\alpha_p/50) I$ over all these scales.

**Proof.** Let $B_0=3\log 2$, $b=mB_0$, and $\beta=4b$,
so $b_1=b_2=b$ and $b_3=\beta$.
Use the occupation counts of §§425–426. The diagonal
mass $48\rho_{00}$ is greater than $13$ and at most $24$.
This follows from the top eigenvector overlap of at least
$1/2$ and from the sum of the first two rotated diagonal
entries in that block being $24$. The mass $48\rho_{22}$
lies in $[1,8]$. Hence $1/3<q_3<1$, $1/2<q_1\le15/16$
and $q_2=13/24$. In particular $0<x_1,x_2<\beta$
because $\log 15<3B_0$.

Put $\pi=1/(1+e^b)$ and $v=e^{-\beta}$. For the first two
modes, Theorem 427.1 yields $D_j\ge bq_j-b\pi$, because
$q_j>\pi$ and their log-odds shifts are positive.
The function $b/(1+e^b)$ decreases for $b\ge B_0$
as $b>1+e^{-b}$ there. The warm-mode loss is
accordingly at most $2 B_0/9$.

If $q_3\le1/2$, put $L=\log((1-q_3)/q_3)$.
Here $0<x_3=\beta-L\le\beta$ and Theorem 427.1 gives
$D_3\ge\beta q_3-\beta v-q_3L$.
The function $q\log((1-q)/q)$ decreases on $[1/3,1/2]$,
as its derivative is $\log((1-q)/q)-1/(1-q)<0$.
Thus $q_3L\le(\log 2)/3$. If $q_3\ge1/2$, then
$h_\vartheta(x_3)\ge h_\vartheta(\beta)$ directly, so
$D_3\ge\beta q_3(1-v)/(1+v)\ge\beta q_3-2\beta v$.
Both cases allow a loss of $(\log 2)/3+2\beta v$.

Write $S=-\operatorname{Tr}\rho\log\rho$. The exact
entropy is $R=b(q_1+q_2)+\beta q_3-S+\zeta$, where
$\zeta=2\log(1+e^{-b})+\log(1+v)$.
The spectrum of the strip gives
$\operatorname{Tr}\rho^2<3/8$ and Jensen yields
$S>\log(8/3)$. Since $\beta e^{-\beta}$ decreases
for $\beta\ge4 B_0$, the total loss satisfies

$$
\begin{aligned}
\zeta+2 B_0/9+(\log 2)/3+2\beta v
&\le \tfrac14+\tfrac1{4096}+\tfrac7{15}
       +\tfrac7{30}+\tfrac{84}{5\cdot4096}\\
&=\tfrac{3909}{4096}.
\end{aligned}
$$

Here $\log 2<7/10$. The first three terms of the
positive atanh series for $\log(8/3)$ give the
lower bound $473230/483153$. The difference exceeds
$1/50$. Theorem 427.1 proves the claim for each
physical state. The stated matrix bound follows because
the $B$ eigenvector and its phase exhaust the unit vectors
of the phase Rayleigh quotient. $\square$

**Theorem 428.2 (A negative moment already at scale four).**
On the same entire strip at every real $m\ge4$, the actual
moment at $n=\lfloor2m\rfloor$ satisfies
$M_n\prec -(1/200)e^{-\beta/2}I$.

**Proof.** Rescale the moments by $e^{\beta/2}$ as in
§426. For all spectral pairs,
$|\log(\lambda_i/\lambda_l)|<(24/5)\log 2$.
This follows from $(2701/99)^5<2^{24}$.
The first two modes together contribute at most

$$
2^{9m/2}\left(\tfrac14+\tfrac2{5m}\right)^{2n}.
$$

Indeed the warm Gibbs prefactor is at most $2^{9m/2}$
and each mode's sum of the square-root weights is at most
$1/2$ by Cauchy–Schwarz and its two occupation marginals.
On each interval $n/2\le m<(n+1)/2$, with $n\ge8$, the
displayed bound increases with $m$. Its logarithmic
derivative is at least
$(9/2)\log 2-(8/5)/(m/4+2/5)>0$, since $n\le2m$.
At the right endpoint the ratio in parentheses is
at most $61/180$. The resulting upper bound
$2^{9(n+1)/4}(61/180)^{2n}$ decreases for $n\ge8$
because $2^{9/4}(61/180)^2<1$. At $n=8$, using
$2^{1/4}<6/5$, it is less than $1/25$.

For the third mode retain the argument of §426 unchanged.
The normalized gap is positive and
$1/2+2n/\beta<1$, since $\log 2>2/3$. The rescaled
third moment is at most $max(q_3,1/2)$.
The rescaled entropy term is at least
$Q-1/(4m)$, where $Q=(q_1+q_2)/4+q_3$,
by the upper entropy bound $S\le3\log 2$.
The exact counts in §425 give $q_1=q_3+11/48$ and
$q_2=13/24$, so $Q=5q_3/4+37/192$. When $q_3\le1/2$
one has $Q-1/2\ge 7/64$ by $q_3>1/3$. When $q_3\ge1/2$
one has $Q-q_3\ge 61/192$. The rescaled coefficient
is therefore strictly below $1/25+1/16-7/64=-11/1600<-1/200$.
The phase Rayleigh representation gives the matrix
claim. Thus the actual all-exponent positivity of
Theorem 428.1 coexists on this range with failure of
the coefficientwise positivity criterion. $\square$

The original signed-spin statement is Wu v1, Remark 3.15.
The strip and normalization are those of §§424–426.
The original arbitrary signed physical inequality and the
sharp sign transition of the moments on this strip remain open.
[Wu v1](https://arxiv.org/abs/2610.33686v1)

## 追加锚（本行以下为增补区）

## 429. Strict compensation of a negative physical spectral moment

Keep the faithful spectrum, rotation range, complex phases and CAR
jumps of §425. Let the actual Gibbs odds be $(8^m,8^m,4096^m)$,
with $\beta=12m\log 2$, as in §§426–428. Let $H_p$ be the signed
deficit matrix and $M_n$ the actual moment phase matrix in §424.

**Theorem 429.1 (Uniform margin including the exponent endpoints).**
For every real $m\ge1$ and $1<p<\infty$,

$$
H_p\succ \frac{19}{50}\alpha_p(\beta) I.
$$

Both $p\downarrow1$ and $p\to\infty$ give the same finite endpoint
matrix, with $H_1=H_\infty\succ(19/100) I$.

**Proof.** The entropy of the actual spectrum is
$S(a)=\log48-[a\log a+(28-a)\log(28-a)+16\log8]/48$.
It increases on $99/100\le a\le101/100$ by differentiation.
The logarithm intervals from §425 give $33/25<S(a)<4/3$
throughout this range.

Put $b=\beta/4$, $u=e^{-\beta}$ and
$\zeta=2\log(1+e^{-b})+\log(1+u)$. The exact entropy identity
of §426 is $R=b(q_1+q_2)+\beta q_3-S+\zeta$.
The endpoint ratio bound in Theorem 427.1 gives a per-mode
energy divided by $\alpha_p$ of at least
$bq_j-b/(1+e^b)$ for $j=1,2$. These modes have $q_j>1/2$
and their shifted gaps are below $\beta$ as in §428.
If $q_3\le1/2$, the third bound in the concave regime is at least
$\beta q_3-\beta/(1+e^\beta)-(\log 2)/3$. This uses
$q_3\log((1-q_3)/q_3)\le(\log2)/3$ since $q_3>1/3$.
If $q_3\ge1/2$, the heat-factor ratio is at least one and
the third bound is at least $\beta q_3-2\beta/(1+e^\beta)$.
Consequently the deficit divided by $\alpha_p$ is at least

$$
S-\zeta-\frac{2b}{1+e^b}-\frac{\log 2}{3}
        -\frac{2\beta}{1+e^\beta}.
$$

The function $x/(1+e^x)$ decreases for $x\ge2$, and $\zeta$
decreases in $m$. The total subtracted loss is maximized at
$m=1$, where it is
$2\log(9/8)+\log(4097/4096)+2(3\log2)/9+
(\log2)/3+2(12\log2)/4097<47/50$ by the same rational
logarithm enclosures. The resulting lower bound $S_{\min}-47/50$
strictly exceeds $19/50$ and is uniform in $p$.
The allowed phase vector exhausts the unit vectors in the
phase matrix, giving the strict matrix bound.

For $\vartheta=1/p$, each actual spectral bracket divided
by $\vartheta(1-\vartheta)$ has a continuous endpoint value.
For the two strictly positive weights $x,y$, the bracket
$x+y-x^{1-\vartheta}y^\vartheta-x^\vartheta y^{1-\vartheta}$
gives the limit $(x-y)\log(x/y)$ by differentiation.
Taking the finite spectral sums gives the same two energy
limits, and $\alpha_p\to1/2$ at either end. The fixed
uniform surplus survives the limits. $\square$

**Theorem 429.2 (A negative moment throughout the extended cold range).**
For each real $m\ge7/5$, define

$$
n(m)=
\begin{cases}
4 & 7/5\le m<3/2,\\
\lfloor2m\rfloor+1 & 3/2\le m<6,\\
\lfloor2m\rfloor & m\ge6.
\end{cases}
$$

On the entire physical strip at that scale,
$M_{n(m)}\prec -e^{-\beta/2}I/1000$. The margin can be
increased to $e^{-\beta/2}/100$ for $m\ge3/2$.
In particular, if $w_n=4(\beta/2)^{2n}S_n((1-2/p)^2)/(2n)!$,
the phase matrix of the remaining moment series exceeds
$[(19/50)\alpha_p+w_{n(m)}e^{-\beta/2}/1000] I$.

**Proof.** Apply the actual moment table of §425 with the
rescaled mass-unit kernel

$$
k_j(x,y)=\frac{e^{(\beta-b_j)/2}\sqrt{xy}}{1+e^{-b_j}}
       \left(\frac{b_j+\log(x/y)}{\beta}\right)^{2n},
\qquad (b_1,b_2,b_3)=(\beta/4,\beta/4,\beta).
$$

The two endpoint energy entries $T_+,T_-$ and the signed
off-diagonal entry $o$ are those given by the table with
this kernel. On the endpoint with mass $h=8$ or $h=1$
on occupation 2, the entropy subtraction is
$(Q_h-S(a)/\beta+\zeta/\beta)/(1-u)$, with
$Q_h=5(d_0+h+2)/(4\cdot48)+37/192$ and
$d_0=\sum_i a_i x_i$ in the notation of §425.
The entropy subtraction is diagonal in the phase matrix,
and the table's signed double interface gives its off-diagonal
entry $o$, up to the unit scalar from the occupation phases.

Enclose this table by outward rational intervals on a grid of
denominator $10^{30}$. Use the radical frame of §425, bounded
with the integer square root, and the 45-term logarithm series
and geometric tail there. For $\exp x$ with $x\ge0$, halve
the argument to $y\le1$, use the degree 40 Taylor polynomial
with upper error $(y^{41}/41!)/(1-y/42)$, then square back.
For $x<0$ use the reciprocal. When an even power interval
crosses zero its lower endpoint is zero.

For each closed slab $[k/2,(k+1)/2]$, $k=3,\ldots,11$, use index
$n=k+1$. Keep the full closed interval for $a$. Cover $t$ by
eight equal closed cells of $[0,1/20]$. Bisect the scale slab
until each product box has strictly positive lower bound on
$Q_h-S_{\max}/\beta$ for both endpoints, and

$$
\max_h (T_h-Q_h+S_{\max}/\beta)^{\rm upper}
                       + |o|^{\rm upper}<-1/100 .
$$

Dropping the positive $\zeta$ and the denominator in the
entropy cost only increases the moment upper bound. The
box counts in increasing $k$ are
$336,152,128,128,128,128,128,128,128$.

For the leading closed slab $[7/5,3/2]$ use $n=4$ and
sixteen equal $t$ cells. Bound $\zeta$ below by
$2v/(1+v)+u/(1+u)$, $v=e^{-\beta/4}$, by differentiating
$\log(1+x)-x/(1+x)$. Again the lower entropy cost before
division by $1-u$ is strictly positive. For upper diagonal
bounds $x,y$ after that subtraction, and upper off-diagonal
modulus $w$, accept each box when

$$
(x+y)/2+\sqrt{((x-y)/2)^2+w^2}<-1/1000.
$$

This is the largest eigenvalue formula and is increasing
in each diagonal and in the off-diagonal modulus. There
are 656 accepted boxes in the leading slab, with a maximum
scale bisection depth of eight. The outward bounds are
computed for each closed box, so the endpoint choices of
$n(m)$ are covered. The compact calculation checks the
actual table for each interval and covers all phase vectors.
For $m\ge6$, the analytic bound of §426 gives the stronger
margin $e^{-\beta/2}/20$ at $\lfloor2m\rfloor$.

Finally the moment identity (424.1) converges absolutely
for each finite $\beta$, including the endpoint weights
$S_n(1)=n$. Subtracting the negative term from $H_p$ and
applying Theorem 429.1 gives the remaining-series bound.
$\square$

## 430. A finite index reduction near the hot end

**Theorem 430.1 (Strict positivity of all moments from index six).**
On the same full strip, if $1\le m\le7/5$, then every integer
$n\ge6$ satisfies $M_n\succ e^{-\beta/2}I/20$.

**Proof.** Retain the edge of $J_3$ from singleton occupation 1
into the top eigenstate on occupations $(0,5,3)$. Its squared
overlap is at least $1/2$ as in §425. The rescaled
contribution to $T_n$ is greater than

$$
\frac{519/100}{96(1+2^{-12})}
                  \left(\frac{215}{168}\right)^{2n}.
$$

Here $\sqrt{28-a}>519/100$, $\log(28-a)>329/100$ and
$\beta<294/25$, so $1+\log(28-a)/\beta>215/168$.
Since $q_3\le17/24$, one has $Q\le69/64$. With
$S>33/25$, $\zeta\le1/4+2^{-12}$ and $u\le2^{-12}$,
the rescaled entropy subtraction is at most

$$
\frac{69/64-(33/25-1/4-2^{-12})/(294/25)}{1-2^{-12}} .
$$

The numerator is positive. If the actual numerator were
negative the same upper bound would hold directly.
Subtracting this rational bound from the retained
edge already exceeds $1/20$ at $n=6$ and grows with
$n$. All other moment contributions are nonnegative before
subtracting the entropy. Applying the resulting scalar
bound to every phase vector proves the matrix bound.
$\square$

The endpoint margin and extended negative moment certificate
come from an independent Codex CLI proof and an exact owner
replay of the interval cover. The tail estimate is analytic
and uses the same physical spectral table. This reduces any
earlier sign change on this strip to indices one through five.
[Wu v1, Remark 3.15](https://arxiv.org/abs/2610.33686v1)

## 431. The first obstruction can require coherence

**Theorem 431.1 (A single negative index with positive diagonal tests).**
At $m=6/5$ and for every allowed $a,t$, the two diagonal
entries of $e^{\beta/2}M_3$ exceed $1/100$. The equal-weight
phase vector with opposite signs in the real occupation frame
has expectation below $-1/250$. For every other integer
$n\ge1$, $M_n\succ e^{-\beta/2}I/20$.
The same statements hold after arbitrary permitted occupation
phases, with the corresponding phase rotation of the witness.

**Proof.** Use the exact rescaled table and entropy subtraction
of §429. For $n=1,\ldots,5$, use the closed $24$-cell uniform
partition of $[99/100,101/100]$ and the closed $80$-cell uniform
partition of $[0,1/20]$. Compute both diagonal intervals
$c_+,c_-$ with the exact entropy subtraction, enclosing
$S(a)$ by its endpoint values on each cell. In the real frame
the equal-weight opposite-sign expectation is $(c_++c_-)/2-o$.
Use the same logarithm, exponential, radical and arithmetic
interval rules as in §429. For $n=3$ the rational lower bound
on $\min(c_+^{\rm lower},c_-^{\rm lower},[o-(c_++c_-)/2]^{\rm lower})$
over the $1920$ boxes exceeds $7/1000$. The separate lower bound
on the smaller diagonal exceeds $1/100$. For indices
$1,2,4,5$, respectively, the lower bound on the smaller
diagonal minus the upper off-diagonal modulus exceeds
$2,1/4,9/100,9/20$. For $n\ge6$ apply Theorem 430.1.
The unit phase from a change of occupation frame conjugates
the matrix by a diagonal unitary and rotates the witness.
$\square$

In particular the two unmixed endpoint states each have all
moments positive, while their equal-weight coherent phase
vector has exactly one negative moment. The same physical
deficit has the all-exponent lower bound of Theorem 429.1.
The proof identifies the signed $J_2$ double interface as
the term that separates the diagonal tests from the actual
matrix condition.

## 追加锚（本行以下为增补区）

## 432. Phase measurement and discrimination of the moment sign

Keep $m=6/5$, any fixed admissible $a,t$, and the real
occupation frame of §431. Let $\rho_+$ and $\rho_-$ have
the same block $A$ and the same singleton masses. In block
$(2,7)$ use the respective vectors
$v_\pm=(|2\rangle\pm|7\rangle)/\sqrt2$ in the formula
$B=(I+7vv^*)/48$. A change of occupation frame rotates the
basis vectors for the following measurement accordingly.

**Theorem 432.1 (An exact phase experiment for the signed moment).**
The states have identical occupation diagonals, spectra and
relative entropy against the physical product Gibbs reference.
The third signed moment is positive at $\rho_+$ and negative
at $\rho_-$. The respective outcome laws of the measurement
$\{|v_+\rangle\langle v_+|,|v_-\rangle\langle v_-|,
I-|v_+\rangle\langle v_+|-|v_-\rangle\langle v_-|\}$ are

$$
 P=(1/6,1/48,13/16),\qquad Q=(1/48,1/6,13/16).
$$

A common preparation channel recovers the density matrices
exactly from these laws. This measurement has the minimum
number of outcomes among measurements permitting a common
exact preparation of the pair.

For $N$ copies the minimum equal-prior error is

$$
\Pr\{2K<M\}+\tfrac12\Pr\{2K=M\},\qquad
M\sim{\rm Bin}(N,3/16),\qquad K\mid M\sim {\rm Bin}(M,8/9).
$$

In particular its exponent is $-\log(13/16+\sqrt2/12)$.
Any measurement diagonal in the product occupation basis
has error $1/2$ at every $N$.

**Proof.** The diagonal entries of each $B$ are $9/96$.
Its eigenvalues are $8/48$ and $1/48$. The logarithm of
the Gibbs reference is occupation diagonal, so the
entropy and its reference pairing agree. In (25) the
equal-weight expectations of the rescaled third moment
are $(c_++c_-)/2\pm o$. Theorem 431.1 gives strictly
positive diagonals and $o>(c_++c_-)/2+1/250$.
This determines the two signs.

The two projectors onto $v_\pm$ diagonalize both states on
their common two-dimensional block. Outside it the common
positive block has trace $13/16$. Use the corresponding
pure states and the normalized outside block as the
preparations for the three outcomes. They give the exact
pair with a single choice of preparations.

For minimality, take a common eigenbasis of the two states
refining these three subspaces. The two faithful laws on it
have likelihood ratios $8,1/8,1$ and every one of these
values occurs at positive weight. Every POVM on the pair
implements a stochastic map from this basis law through
its diagonal effects. If it permitted common exact
preparation then measuring the prepared outputs in the
same basis would reverse that map on both laws.
By the log-sum inequality, relative entropy contracts in
each direction. Exact reversal forces equality, which
requires the input likelihood ratio to be constant on
the positive incoming weights of each measurement outcome.
Each of the three ratio classes therefore needs an outcome.

Measuring the three-outcome experiment on every site and
preparing its tensor products are reverse exact channels
on the pair. Thus the classical optimum on the outcome
rows is also the quantum optimum. Under $P$, $M$ counts
the first two outcomes and $K$ counts the first one. The
likelihood ratio is $8^{\,2K-M}$ and the two laws exchange
their first two labels. The likelihood-ratio test with
equal splitting of ties gives the displayed error.

The upper bound on the error is half the $N$th power of the
Bhattacharyya coefficient $\sum_x\sqrt{P_xQ_x}
=13/16+\sqrt2/12$. For the matching exponential lower bound,
normalize these three weights to a probability law. Under
its tensor power the count difference has conditional law
$2{\rm Bin}(M,1/2)-M$, where the count $M$ still has a
binomial law with a fixed success probability in $(0,1)$.
Its probability of being even is bounded below on large
$N$. Given even $M$, the central binomial probability
is at least $1/(M+1)\ge1/(N+1)$, since the central mass
is the largest. On ties the original likelihood-ratio cost
is exactly the tilted probability multiplied by the
$N$th power of the coefficient. This gives the same
exponential lower bound. Occupation-diagonal measurements
give equal probabilities on the two tensor states since
their occupation diagonals agree. $\square$

Thus this phase measurement transfers the signed-moment
separation into an exact finite-copy statistical comparison.
The three likelihood-ratio classes are also a sharp
lower bound for a lossless measurement on this pair.

## 追加锚（本行以下为增补区）

## 433. The cost of binary outcomes under classical feedback

Keep the physical states $\rho_+,\rho_-$ from Theorem 432.1.
At each site allow an arbitrary single-copy binary POVM
depending on all preceding classical outcomes and a private
random seed. The class has a fixed number of copies and
retains classical memory between sites. Put

$$
b_*=\min_{0\le s\le1}\left[
 (1/6)^s(1/48)^{1-s}+(5/6)^s(47/48)^{1-s}
\right],\qquad c_*=\frac{13}{16}+\frac{\sqrt2}{12}.
$$

**Theorem 433.1 (Exact error exponent of binary feedback).**
The optimal equal-prior error exponent in this class is
$-\log b_*<-\log c_*$. Repeating the effect projecting
onto $v_+$ attains $-\log b_*$. For every such protocol
and every $N$, its error is at least
$b_*^N e^{-2(\log 8)\sqrt N}/4$.

**Proof.** The common eigenbasis of the pair makes any
single-copy binary POVM a stochastic map of the sufficient
three-outcome experiment. The diagonal effect probabilities
on the first two eigenspaces give its first two entries.
For the third entry, average the effect against the
normalized common outside block. This works separately
at every history and for every value of the seed.

For each fixed $s$, the Chernoff coefficient
$\sum_y p_y^s q_y^{1-s}$ is concave in the stochastic map
by concavity of the weighted geometric mean. A binary
stochastic map of three points is a convex combination
of the deterministic maps. Besides constant or
uninformative maps, they split the first or the second
outcome from the other two, with possible output relabeling.
The minima over $s$ of those two nontrivial coefficients
coincide by exchanging the hypotheses. Both are $b_*$.
Thus every binary map has coefficient at least $b_*$
at every $s$.

The minimum defining $b_*$ is attained at an interior
$s$, since the two Bernoulli laws are distinct and
Hölder gives a coefficient strictly below one in the
interior. At that minimizer, merging the two inputs
with distinct likelihood ratios strictly increases their
coefficient by strict Hölder. The full ternary coefficient
at that $s$ is at least its minimum $c_*$. This minimum
occurs at $1/2$ by symmetry and convexity of the coefficient
as a function of $s$. Hence $b_*>c_*$.

Fix the seed. At each history $h$ write $p_h,q_h$ for
the two local laws, and choose $s_h$ minimizing their
coefficient $c_h$. Their supports coincide. When they
are distinct, the minimizer is interior by the same
strict Hölder argument and the first derivative vanishes.
When they agree choose $s_h=1/2$. Define a law on the
whole observation tree using the conditional probabilities

$$
r_h(y)=p_h(y)^{s_h}q_h(y)^{1-s_h}/c_h
$$

on this common support. Under this law the conditional
mean of $\ell_h(y)=\log(p_h(y)/q_h(y))$ is zero, by the
first derivative condition or equality of the laws.
Each $\ell_h$ has absolute value at most $\log 8$ since
each output ratio is a weighted average of the three
input likelihood ratios.

Along the tilted random path the sums
$\sum_h (1-s_h)\ell_h$ and $\sum_h s_h\ell_h$ are both
martingales with variance at most $N(\log 8)^2$.
On a set of tilted probability at least $1/2$, both
are bounded in absolute value by $2(\log 8)\sqrt N$,
by Chebyshev and the union bound. On that set the
ratios of the two original path laws to the tilted
path law are respectively

$$
\left(\prod_h c_h\right)\exp\left(\sum_h (1-s_h)\ell_h\right),
\qquad
\left(\prod_h c_h\right)\exp\left(-\sum_h s_h\ell_h\right).
$$

Their minimum is at least $b_*^N e^{-2(\log 8)\sqrt N}$.
Half the integral of the minimum is the optimal
conditional equal-prior error, giving the claimed
lower bound. Averaging over the independent seed
preserves the bound. For the repeated $v_+$ effect,
the product Chernoff upper bound is $b_*^N/2$ and
the lower bound just proved applies. $\square$

The fixed-horizon binary feedback implication agrees
with the controlled-sensing result of Nitinawarat, Atia
and Veeravalli. The reduction here uses the actual
signed-moment pair and covers the entire family of
binary POVMs with the explicit finite-copy lower bound.
[Controlled Sensing for Multihypothesis Testing, v6](https://arxiv.org/abs/1205.0858v6)

## 追加锚（本行以下为增补区）

## 434. The first signed moment threshold of the three-CAR strip

Keep the complete physical strip of §425 and the scale
$m$ used in §429. Let $K_n=e^{\beta/2}M_n$.

**Theorem 434.1 (The first loss occurs at the third moment).**
For $1\le m\le6/5$, every $K_n$ with $n\ne3$ is positive
definite on the full strip. For each allowed spectrum and
rotation $(a,t)$ there is a unique threshold $\tau(a,t)$
in this band. The matrix $K_3$ is positive definite for
$m<\tau(a,t)$, singular positive semidefinite at the
threshold, and indefinite for $m>\tau(a,t)$. The threshold
decreases strictly with $a$ and increases strictly with $t$.
Its extreme values satisfy

$$
1.15191387<\tau(101/100,0)<1.15191388,\qquad
1.17808242<\tau(99/100,1/20)<1.17808243.
$$

In particular all moment tests hold strictly on the whole
strip for $1\le m\le1.15191387$. At $m=1.15191388$ take
$a=101/100,t=0$ and the real occupation frame. With
$q=471319/10^6$, the vector
$v=((1-q^2)/(1+q^2),-2q/(1+q^2))$ has rescaled
third moment below $-10^{-9}$.

**Proof.** Use the rescaled table in §429 with its literal
signed off-diagonal $o$. Write its two diagonal entries
after the exact entropy subtraction as $x,y$ and put
$F(m,a,t)=xy-o^2$ for index three. This is a smooth function
of the three parameters on a neighborhood of the closed
domain in the theorem. The frame uses the quantities
$z=\cos(4\arctan t)$ and $w=\sin(4\arctan t)$,
with $z'=-4w/(1+t^2)$ and $w'=4z/(1+t^2)$.
The exact entropy derivative is $S'(a)=\log((28-a)/a)/48$.
The first diagonal block mass is
$d_0=12+2z+w(14-a)/\sqrt3$. These identities allow
direct interval evaluation of $F$ and its derivatives.

The whole tail $n\ge5$ has an analytic bound. The physical
$J_3$ edge retained in §430 has overlap at least $1/2$.
Since $\log2<25/36$ and $\log(28-a)>329/100$, here
$\beta<10$ and the gap ratio exceeds $1329/1000$.
Its rescaled contribution is greater than
$(4096/4097)(5/96)(1329/1000)^{10}$, with the same lower
bound for every later index. Also
$d_0=14C^2+10S^2+2CS(14-a)/\sqrt3<16$ from
$S\le40/401<1/10$ and $\sqrt3>5/3$. In each phase
the entropy cost is less than
$(167/192)(4096/4095)$, by $q_3\le(d_0+10)/48$ and
$S(a)>\zeta$. The edge lower bound exceeds that cost
by more than $1/50$ by rational comparison.

Use outward interval arithmetic as in §429 for the
remaining checks. At each accepted box for $n=1,2,4$,
bound the two diagonal entries and determinant strictly
above zero. The closed bisection cover of
$[1,6/5]\times[99/100,101/100]\times[0,1/20]$
uses 40 boxes. For index three, separately check
$F(1,a,t)>0$ and $F(6/5,a,t)<0$ using eight closed boxes
on the two faces.

In the full-domain derivative check evaluate the table
with value intervals and three partial-derivative
intervals, using the product, quotient and chain rules.
The leaves require the two diagonals, $-F_m$ and $F_t$
strictly positive. They also require $-F_a$ strictly
positive whenever the value interval for $F$ contains
zero. Start with the full box and bisect a failing box
along a longest normalized side, normalizing the
three widths by $1/5$, $2$ and $1/20$, respectively.
The complete cover has 10,556 accepted boxes and maximum
depth 18. Each condition has a strictly positive
rational lower margin. Evaluating the same table
at the four rational endpoints displayed in the
theorem gives the signs $+,-,+,-$, respectively.
The final stated witness follows by evaluating
$c^2x+s^2y-2cso$, where $c=(1-q^2)/(1+q^2)$ and
$s=2q/(1+q^2)$, at the earliest upper endpoint.

Since $F_m<0$ and the endpoint signs are strict,
each fixed $(a,t)$ has a unique root. The positive
diagonals imply the stated matrix signs. The implicit
function theorem gives $\tau_a=-F_a/F_m<0$ and
$\tau_t=-F_t/F_m>0$, using the certified derivatives
at the roots. This places both extrema at the specified
corners and proves the whole-strip claims. $\square$

The moment indices in this theorem are those of the actual
signed deficit. The all-exponent positivity of the deficit
on the same states follows from §429. The finite certificates
use rational intervals and include all complex phases through
the exact two-dimensional Rayleigh representation.
[Wu v1, Remark 3.15](https://arxiv.org/abs/2610.33686v1)

## 追加锚（本行以下为增补区）

## 435. The exact Chernoff law for the physical conjugate pair

Keep the block $A$, the singleton masses and the occupation frame of
§425. Their common sum $T$ acts outside occupations $(2,7)$ and has
trace $13/16$. For $-1\le z\le1$ put

$$
c_z=\sqrt{(1+z)/2},\qquad d_z=\sqrt{(1-z)/2},\qquad
v_{\pm,z}=c_z|2\rangle\pm d_z|7\rangle,\qquad
\rho_{\pm,z}=T\oplus\frac{I_2+7v_{\pm,z}v_{\pm,z}^{\ast}}{48}.
$$

Thus $z$ is the imbalance of the $(2,7)$ block. All statements include
the entire $a,t$ strip of §431. A common permitted occupation phase
conjugates both states and the moment witnesses together. Set

$$
c_0=\frac{13}{16}+\frac{\sqrt2}{12},\qquad
\kappa=1-c_0=\frac{9-4\sqrt2}{48},\qquad C(z)=c_0+\kappa z^2.
$$

**Theorem 435.1 (The collective exponent on the full mixing interval).**
The two states have equal occupation diagonals, spectra and relative
entropy against the product Gibbs reference. Their optimal equal-prior
error $e_N^{\rm coll}(z)$ under arbitrary joint measurements satisfies

$$
-\lim_{N\to\infty}\frac{\log e_N^{\rm coll}(z)}{N}=-\log C(z),
\qquad e_N^{\rm coll}(z)\le\frac12 C(z)^N.
$$

**Proof.** Each active block has eigenvalues $8/48,1/48$ and the two
high-eigenvalue projectors have squared overlap $z^2$. Consequently

$$
q_z(u)=\operatorname{Tr}\rho_{+,z}^{u}\rho_{-,z}^{1-u}
=\frac{39+9z^2+(8^u+8^{1-u})(1-z^2)}{48}.
$$

The common block contributes its trace without changing its eigenframe.
For $|z|<1$ convexity and reflection about $u=1/2$ give the unique minimum
$C(z)$. The quantum Chernoff theorem, including its matching converse,
gives the exponent and the finite-copy upper bound. At $z=\pm1$ the
states coincide and the conclusion follows directly. Equality of the
diagonals and spectra gives equality of entropy and of the pairing with
the occupation-diagonal Gibbs logarithm, hence of relative entropy.
$\square$
[Audenaert et al., The Quantum Chernoff Bound](https://doi.org/10.1103/PhysRevLett.98.160501)
[Nussbaum and Szkoła, The Chernoff lower bound](https://arxiv.org/abs/quant-ph/0607216)

## 436. A signed band with a uniform binary feedback gap

Fix $m=6/5$, $\beta=(72/5)\log2$ and $K_3=e^{\beta/2}M_3$.
The moment matrix is the actual phase matrix of §§425 and 429.
Write $\mathcal Z=\{z\in\mathbb R\mid |z|\le1/5000\}$ and
$B=18981/20000$. A sequential protocol below measures one fresh copy
at each of its $N$ rounds, retains classical memory, and may choose
its POVM using the preceding outcomes and an independent private seed.

**Theorem 436.1 (Stable signs and a binary converse).**
Uniformly on $\mathcal Z$ and the full $a,t$ strip,

$$
\langle v_{+,z},K_3v_{+,z}\rangle>\frac{11}{500},\qquad
\langle v_{-,z},K_3v_{-,z}\rangle<-\frac1{500}.
$$

Every sequential protocol with a binary POVM at each round, with
arbitrary terminal decoding, has error

$$
e_N^{\rm bin}(z)\ge\frac14 B^N e^{-2(\log8)\sqrt N}.
$$

Its limsup error exponent is at most $-\log B$, less than the collective
exponent by more than $19/1000$. Moreover

$$
\frac{e_N^{\rm bin}(z)}{e_N^{\rm coll}(z)}
\ge\frac12\left(\frac{18981}{18620}\right)^N
 e^{-2(\log8)\sqrt N}
>\frac12 e^{(19/1000)N-(25/6)\sqrt N}.
$$

In particular the errors are strictly separated for every $N\ge50000$.
Every pair with $0<|z|\le1/5000$ is noncommuting.

**Proof.** First $\|K_3\|<7$ uniformly. All density eigenvalue ratios
are at most $2701/99$, whose logarithm is less than $10/3$, and
$99/10<\beta<10$. Thus the absolute normalized gaps of the rescaled
kernel in §429 are below $3/5$ for the two warm modes and $7/5$ for
the cold mode. The warm prefactor is $2^{27/5}<48$ and the cold
prefactor is one. For each CAR jump, Cauchy–Schwarz gives

$$
\sum_{i,k}\sqrt{\lambda_i\lambda_k}
 |\langle u_i,J_ju_k\rangle|^2
\le\sqrt{q_j(1-q_j)}\le\frac12.
$$

The positive energy phase matrix $E$ therefore has norm less than
$48(3/5)^6+(7/5)^6/2=187633/31250<7$. The entropy phase matrix
$D$ is diagonal and nonnegative. The identity
$R=\beta Q-S+\zeta$ from §429, with $Q\le3/2$, $S\ge0$ and
$\zeta<1/3$, gives $R<46/3$. Since $e^{-\beta}<1/4096$,
its rescaled norm is less than
$(46/3)/[(99/10)(4095/4096)]<2$.
The inequalities $-\|D\|I\le E-D\le\|E\|I$ prove the norm bound.

Write $c_z=\cos\theta$, $d_z=\sin\theta$ and
$\delta=\theta-\pi/4$. Then
$|\sin\delta|\le|z|/\sqrt2$ and
$\|v_{\pm,z}v_{\pm,z}^{\ast}-v_{\pm,0}v_{\pm,0}^{\ast}\|_1
=2|\sin\delta|$. Each moment changes by less than
$14|z|/\sqrt2<1/500$. Theorem 431.1 bounds the balanced minus
expectation below $-1/250$. Its positive diagonal bounds and
$o>(c_++c_-)/2+1/250$ bound the balanced plus expectation above
$3/125$. This proves both stated signs. The active matrices have
opposite nonzero off-diagonal entries and diagonal difference
$7z/48$, so their commutator is nonzero when $0<|z|<1$.

For the statistical bound put $d=7|\sin\delta|\le1/1000$.
The active balanced blocks are at least $I_2/48$, and their
perturbations have norm $(7/48)|\sin\delta|$. Hence

$$
(1-d)\rho_{\pm,0}\le\rho_{\pm,z}\le(1+d)\rho_{\pm,0}.
$$

Every binary outcome coefficient is consequently at least
$(1-d)b_*$, where $b_*$ is from Theorem 433.1. For an elementary
strict estimate set $f(u)=[8^u+47(40/47)^u]/48$. Convexity and
$f'(1/2)<0$ give
$f(u)\ge f(1/2)+f'(1/2)/2>19/20$ on $[0,1]$.
The last comparison follows from rational enclosures of the two
radicals and logarithms. Thus every such coefficient exceeds $B$.

Here is the sequential converse in a form also used in §437.
At a history $h$, write $p_h,q_h$ for the local laws and choose
$u_h$ minimizing $c_h(u)=\sum_y p_h(y)^u q_h(y)^{1-u}$.
Both state orders $\rho_{+,z}\le8\rho_{-,z}$ and
$\rho_{-,z}\le8\rho_{+,z}$ hold. Discarding zero effects, all
outcome likelihood ratios are therefore in $[1/8,8]$. If the laws
differ, the endpoint derivatives of $c_h$ are strictly negative
at zero and strictly positive at one, so its minimizer is interior.
For equal laws choose $u_h=1/2$. Under the normalized conditional tilt

$$
r_h(y)=\frac{p_h(y)^{u_h}q_h(y)^{1-u_h}}{c_h(u_h)},\qquad
\ell_h=\log(p_h/q_h),
$$

the conditional mean of $\ell_h$ is zero. The two sums
$\sum_h(1-u_h)\ell_h$ and $\sum_hu_h\ell_h$ are centered
martingales with variance at most $N(\log8)^2$ each.
Chebyshev and the union bound place both absolute values below
$2(\log8)\sqrt N$ on a set of tilted probability at least $1/2$.
The two original path densities relative to the tilt are

$$
\left(\prod_hc_h(u_h)\right)e^{\sum_h(1-u_h)\ell_h},\qquad
\left(\prod_hc_h(u_h)\right)e^{-\sum_hu_h\ell_h}.
$$

If every local coefficient is at least $b$, half the integral of
the smaller density is at least $b^Ne^{-2(\log8)\sqrt N}/4$.
Conditioning on the seed and then averaging preserves this bound.
Take $b=B$ to obtain the binary converse.

Finally $C(z)<931/1000$ on $\mathcal Z$, using
$\sqrt2<99/70$. Thus
$\log[B/C(z)]>\log(18981/18620)>361/18981>19/1000$.
Use $\log8<25/12$ for the error ratio. At $N=50000$ its displayed
exponent exceeds $16$ since $\sqrt{50000}<224$, and it increases
thereafter. $\square$

## 437. A fidelity gap for every finite outcome budget

Use exactly the pair $\rho_{\pm,z}$ above and the closed band
$\mathcal Z_{\ast}=\{z\in\mathbb R\mid1/10000\le|z|\le1/5000\}$.
Put $s=z^2$, $s_0=1/10^8$, $s_1=1/(25\cdot10^6)$ and $L=\log8$.
Define the positive constants

$$
d_{\ast}=\frac{(9-4\sqrt2)^2s_0(1-s_1)}{864},\qquad
\varepsilon=\frac{d_{\ast}}{2L},\qquad
g=\min\left\{\frac{d_{\ast}}2,
 \frac{\sqrt2(1-s_1)d_{\ast}^2}{96}\right\}.
$$

**Theorem 437.1 (A collective advantage over all classical feedback).**
Allow an arbitrary finite-outcome POVM at each round of the sequential
protocol in §436. The number of outcomes may vary with the history
and with $N$. Uniformly on $\mathcal Z_{\ast}$ and the $a,t$ strip,

$$
e_N^{\rm fin}(z)\ge\frac14\bigl(C(z)+g\bigr)^N
 e^{-2L\sqrt N}.
$$

Every such sequence of protocols has limsup error exponent at most
$-\log(C(z)+g)<-\log C(z)$. The exponent gap is uniformly at least
$\log(1+g)>0$.

**Proof.** For any single-copy POVM let $p,q$ be its outcome laws and
$c(u)=\sum_jp_j^u q_j^{1-u}$. Measurement data processing for the
Petz power trace gives $c(u)\ge q_z(u)$ for $0<u<1$, with the
endpoints following by continuity. Also $c(u)\le1$ and
$|c'(u)|\le L$ by the likelihood-ratio bound in §436.

The measurement affinity is at least the root fidelity,
$c(1/2)\ge\|\sqrt{\rho_{+,z}}\sqrt{\rho_{-,z}}\|_1$.
Indeed choose a unitary $U$ attaining the trace norm of
$\sqrt{\rho_{+,z}}\sqrt{\rho_{-,z}}$, insert the POVM resolution
between its two square roots, and apply Hilbert–Schmidt
Cauchy–Schwarz to each term
$\operatorname{Tr}U\sqrt{\rho_{+,z}}E_j\sqrt{\rho_{-,z}}$.
For the two active blocks, the trace-plus-determinant formula gives

$$
F_s=\frac{39+\sqrt{32+49s}}{48},\qquad
Q_s=C(z)=\frac{39+4\sqrt2+(9-4\sqrt2)s}{48}.
$$

The common block adds its trace to the root fidelity. Directly

$$
32+49s-\bigl(4\sqrt2+(9-4\sqrt2)s\bigr)^2
=(9-4\sqrt2)^2s(1-s).
$$

Rationalizing the difference, the sum of the two radical expressions
in the denominator is at most $18$. Hence
$F_s-Q_s\ge d_{\ast}$ on $[s_0,s_1]$.
For $|u-1/2|\le\varepsilon$ the derivative bound implies
$c(u)\ge Q_s+d_{\ast}/2$. Outside this interval,

$$
\begin{aligned}
q_z(u)-Q_s
&=\frac{\sqrt2}{12}(1-s)
 \bigl[\cosh(L(u-1/2))-1\bigr]\\
&\ge\frac{\sqrt2}{24}(1-s_1)L^2\varepsilon^2
=\frac{\sqrt2(1-s_1)d_{\ast}^2}{96}.
\end{aligned}
$$

Thus $c(u)\ge Q_s+g$ for every POVM and every $u\in[0,1]$,
independently of its outcome count. Apply the sequential converse
proved in §436 with $b=C(z)+g$. Since $C(z)\le1$, the exponent
gap is at least $\log(1+g)$. $\square$

The power-trace data processing and the fidelity comparison are
standard inputs. The explicit block calculation makes their gap
uniform on this physical band. At $z=0$ the root fidelity equals
$C(0)$, so this argument gives no all-outcome gap there. The stronger
binary conclusion of §436 still holds on the whole $\mathcal Z$.
[Petz, Quasi-entropies for finite quantum systems](https://doi.org/10.1016/0034-4877(86)90067-4)
[Fuchs and Caves, Mathematical techniques for quantum communication theory](https://arxiv.org/abs/quant-ph/9604001)

## 438. A globally binary signed-counter measurement

Return to $z=0$ and put $\Pi_{\pm}=v_{\pm,0}v_{\pm,0}^{\ast}$,
$\Pi_0=I-\Pi_+-\Pi_-$ and $D_N=\sum_{i=1}^N(\Pi_+-\Pi_-)^{(i)}$.

**Theorem 438.1 (A parity-preserving binary Helstrom measurement).**
The two projectors

$$
E_+=\mathbf1_{[0,\infty)}(D_N),\qquad
E_-=\mathbf1_{(-\infty,0)}(D_N)
$$

attain the collective optimal error for every $N$. They admit a
coherent signed-counter realization with a single final binary readout.

**Proof.** In a common eigenbasis the product likelihood ratio is
$8^d$, where $d$ is the eigenvalue of $D_N$. Thus the sign test is
the Helstrom test, with either assignment on ties. On a counter with
labels $-N,\ldots,N$ let $S_+,S_-$ be inverse cyclic shifts and use

$$
V_i=\Pi_+^{(i)}\otimes S_+
   +\Pi_-^{(i)}\otimes S_-
   +\Pi_0^{(i)}\otimes I.
$$

These are unitaries. Starting at zero, every reachable partial count
lies between $-i$ and $i$, so no cyclic wrap occurs during the $N$
updates. The final sign measurement induces precisely $E_+,E_-$.
Occupations $2=010$ and $7=111$ both have odd fermion parity.
The projectors, controlled shifts with an even ancilla, and induced
measurement therefore preserve parity. $\square$

The source states and this implementation require coherence between
particle numbers one and three. The counter retains quantum memory
until its final readout. Measuring the three local phase outcomes and
decoding their count gives the same risk, as in §432. The global binary
readout therefore coexists with the binary classical-feedback gap.

## 439. The balanced lattice prefactor and its first correction

Set $q=1/\sqrt8$ and $v=\sqrt2/(12c_0)$. Define

$$
\mathcal C=\frac{1+q}{2(1-q)\sqrt{2\pi v}},\qquad
\mathcal D=\frac{1-3v}{8v}-\frac{q}{v(1-q)^2}.
$$

**Theorem 439.1 (Sharp balanced error asymptotics).**
At $z=0$, uniformly in $a,t$ and the permitted common occupation phases,

$$
e_N^{\rm coll}(0)=\mathcal C c_0^N N^{-1/2}
 \left(1+\frac{\mathcal D}{N}+O(N^{-2})\right),
\qquad
\mathcal C=1.173489932777\ldots,\qquad
\mathcal D=-6.067080997935\ldots.
$$

There is a single coefficient for all integers $N$.

**Proof.** The sufficient laws from §432 are $(8,1,39)/48$ and
$(1,8,39)/48$. Under their normalized square-root tilt, a signed
increment $Y$ has probabilities $v/2,v/2,1-v$ at $1,-1,0$.
For $S_N=\sum_iY_i$ the exact error identity is

$$
e_N^{\rm coll}(0)=\frac{c_0^N}{2}\mathbb E q^{|S_N|}.
$$

With $\varphi(\theta)=1-v+v\cos\theta$, Fourier inversion gives

$$
\mathbb E q^{|S_N|}=\frac1{2\pi}\int_{-\pi}^{\pi}
 \varphi(\theta)^N W(\theta)\,d\theta,\qquad
W(\theta)=\frac{1-q^2}{1-2q\cos\theta+q^2}.
$$

Here $0<v<1/2$, so $\varphi$ is positive and its unique maximum
on this interval is one at zero. In a fixed neighborhood of zero,

$$
\begin{aligned}
\log\varphi(\theta)
 &=-\frac{v\theta^2}{2}+\frac{(v-3v^2)\theta^4}{24}+O(\theta^6),\\
W(\theta)
 &=\frac{1+q}{1-q}\left(1-\frac{q\theta^2}{(1-q)^2}
   +O(\theta^4)\right).
\end{aligned}
$$

Outside that neighborhood the integral is exponentially small.
Inside, set $x=\sqrt{Nv}\,\theta$ and first integrate over
$|x|\le N^{1/10}$. Taylor's theorem bounds the remainder after
the relative $1/N$ term by $O(N^{-2})$ times
$(x^4+x^6+x^8)e^{-x^2/4}$. The rest of the neighborhood has a
Gaussian tail of order $e^{-cN^{1/5}}$. Integration using the
standard Gaussian second and fourth moments, one and three, gives

$$
\mathbb E q^{|S_N|}
=\frac{1+q}{(1-q)\sqrt{2\pi Nv}}
 \left[1+\frac1N\left(\frac{1-3v}{8v}
 -\frac{q}{v(1-q)^2}\right)+O(N^{-2})\right].
$$

This proves the formula. The positive zero-increment probability
makes the lattice span one and aperiodic. The error is literally the
same scalar function of $N$ for all the nuisance parameters, which
proves uniformity. $\square$

## 440. Sources, replay and scope of the extension

Sections 435–439 were drafted by a separate Codex theory checking seat
from the Wu worker's proof and exact replay and the independent
noncommuting fidelity-gap draft on 7 December 2026. The source baseline
is theory commit `3091c9c8f26520eb889c1ee1ee3e9d4d77ace38b`.
The balanced exponent, exact risk and binary feedback theorem are reused
from §§432–433. The moment margins are reused from §431, while §434
retains its separate threshold statement. The finite-outcome argument
uses the Wu worker's amplitude pair with squared overlap $s=z^2$.
[Pinned theory volume](https://github.com/the-omega-institute/trureturing-source-theories/blob/3091c9c8f26520eb889c1ee1ee3e9d4d77ace38b/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_VI.md)

The worker replay passed rational logarithm and radical enclosures,
the norm and binary-gap constants, a rational noncommuting physical
block, exact balanced risks through $N=256$, and a separate
$\mathbb Q(\sqrt2)$ tilted identity through $N=24$. The checking seat
also replayed the overlap and fidelity identities and the explicit
uniform constants of §437. The proofs above supply the asymptotic and
sequential arguments. The interval cover behind §431 is a pinned
input and was not independently rerun in this extension.

At main commit `04811c0157ebaf6a743945d1ac29cfb8fadf49a8`, the
existing Bhattacharyya module supplies general classical iid affinity
bounds, and the Chernoff module supplies a zero criterion. Neither is
an acceptance certificate for these quantum or sharp lattice claims.
No Lean formalization or compilation is asserted.
[Bhattacharyya module](https://github.com/the-omega-institute/trureturing/blob/04811c0157ebaf6a743945d1ac29cfb8fadf49a8/D5/S3/Estimation/BhattacharyyaExponent.lean)
[Chernoff zero criterion](https://github.com/the-omega-institute/trureturing/blob/04811c0157ebaf6a743945d1ac29cfb8fadf49a8/D5/S3/Estimation/ErrorExponents/ChernoffInformationZeroCriterion.lean)

The quantum Chernoff theorem, measurement data processing, fidelity
comparison and classical sharp-asymptotic methods are established
results. The new statements here are the explicit physical-family
deductions and coefficients. The classical-feedback converse is also
consistent with the established controlled-sensing theory.
[Nitinawarat, Atia and Veeravalli, Controlled Sensing for Multihypothesis Testing](https://arxiv.org/abs/1205.0858v6)

The all-exponent positivity on these states remains the result of §429.
These discrimination statements do not prove the unrestricted signed
Wu determinant conjecture. That broader problem remains open in this
manuscript.
[Wu v1, Remark 3.15](https://arxiv.org/abs/2610.33686v1)

## 追加锚（本行以下为增补区）

## 441. Sharp signed prefix projection and true reset at the fast and cap scales

This append follows Continuation VI §440 at Theory pin
`01d6d8dc17f71160079e846aca001581b36615e3`, without altering it.
The original problem, ordinary-trace physical energy and sharp coefficient are
[Wu, arXiv:2610.33686v1, Remark 3.15, (3.54)–(3.55)](https://arxiv.org/abs/2610.33686v1).
We retain Continuation V (338.1)–(338.2), (339.1), (343.4) and §380.
All limits below are sequential, uniform for $p$ in a fixed compact
$K\Subset(1,\infty)$, fixed dimensions, every exchange sign and every rank.

Let $S=\{1,\ldots,k\}$ be an initial physical prefix, and let its nonempty
complement $F$ consist of finitely many fast modes. Set $q_i=e^{-t_i}$,
$d_t=\operatorname{diag}(e^{-t},1)/(1+e^{-t})$, $D_S=\bigotimes_Sd_{t_i}$,
$G=\sqrt{D_S}$, $D_F=\bigotimes_Fd_{t_j}$, and assume
$0\le t_i\le T=o(\beta)$ on $S$, $c\beta\le t_j\le\beta$ on $F$,
where $c>0$, $\beta\to\infty$ and $\max_Ft_j=\beta$. In particular $S$
may contain warm sites, zero-temperature-parameter sites and diverging sites.
Write $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$,
$J_i=(\prod_{l<i:\varepsilon_{li}=-1}Z_l)e_i$ and $Q_i=J_iJ_i^*$.
For a density $\rho$, let $E_i$ be exactly (338.2), $E_S=\sum_SE_i$ and
$\Delta=\sum_iE_i-\alpha D(\rho\Vert D_S\otimes D_F)$, with

$$
\theta=1/p,\quad \mu=\min(\theta,1-\theta),\quad
c_p=[2\theta(1-\theta)]^{-1},\quad
 g=\frac{(1-e^{-\theta\beta})(1-e^{-(1-\theta)\beta})}{1-e^{-\beta}},
\quad\alpha=c_pg/\beta,\quad
 a=e^{-\theta\beta}+e^{-(1-\theta)\beta},\quad
 B=e^{-\theta t_*}+e^{-(1-\theta)t_*},\quad t_*=\min_Ft_j.
\tag{441.1}
$$

**Theorem 441.1 (fast-scale and high-band true prefix removal).**
Along every such family with $\Delta(\rho)\le0$, put $\sigma=\rho_F$,
$D_s=D(\rho_S\Vert D_S)$ and $I=S(\rho_S)+S(\sigma)-S(\rho)$.
Then $E_S=o(B)$, $I=o(\beta B)$ and $S(\sigma)=o(\beta B)$.
The reduced fast deficit $\Delta_F(\sigma)$, with its literal reduced sign
strings and the same $\alpha$, is $o(B)$. The genuine prefix-reset
remainder $\mathfrak R_S=\Delta-\Delta_F$ is also $o(B)$, in absolute value.
If, in addition,

$$
 t_*-\mu\beta\longrightarrow+\infty,                         \tag{441.2}
$$

all these assertions hold with $a$ replacing $B$. This includes bounded
fast offsets and the exact cap, for all compact interior exponents including
$p=2$. At either asserted scale $r\in\{B,a\}$ the actual fast marginal has
an eventually simple top eigenline $P_\beta=|\xi_\beta\rangle\langle\xi_\beta|$,
with residual weight $z=1-\lambda_{\max}(\sigma)=o(r)$, and

$$
 \|\sigma-P_\beta\|_1=2z=o(r),\qquad
 \|\sqrt\rho-G\otimes P_\beta\|_2=o(\sqrt r),\qquad
 \|\rho-D_S\otimes P_\beta\|_1=o(\sqrt r).       \tag{441.3}
$$

Under (441.2), $P_\beta\to|1\cdots1\rangle\langle1\cdots1|$:
every fast mode is occupied in the actual limiting state. At general
$B$ scale this occupation conclusion holds for every fast mode whose
offset $\beta-t_j$ stays bounded below by a positive constant.

**Proof: the sharp auxiliary-uniform projection.** On the real Hilbert
space of Hermitian matrices, let $P_i$ project onto
$\ker(X\mapsto XJ_i-\sqrt{q_i}J_iX)$. Writing the bit-$i$ blocks as
$X=\left(\begin{smallmatrix}U_0&W\\W^*&V\end{smallmatrix}\right)$ and
$J_i=\left(\begin{smallmatrix}0&U\\0&0\end{smallmatrix}\right)$, where
$U=U^*=U^{-1}$ is its preceding sign string, direct multiplication gives

$$
 \|(1-P_i)X\|_2^2=\frac{\|U_0-\sqrt{q_i}UVU\|_2^2}{1+q_i}+2\|W\|_2^2,
\quad
 \frac{2\|XJ_i-\sqrt{q_i}J_iX\|_2^2}{1+q_i}
 =\frac{2\|U_0-\sqrt{q_i}UVU\|_2^2}{1+q_i}+2\|W\|_2^2.
\tag{441.4}
$$

These projections commute, including with any auxiliary matrix factor.
Indeed complexify the displayed real subspaces, and group matrix units
$|x\rangle\langle y|$ by $\delta=x\oplus y$. If $\delta_i=1$, $P_i=0$.
If $\delta_i=0$, it projects the common bit onto the normalized vector
$(\sqrt{q_i}\chi_i(\delta),1)$, where
$\chi_i(\delta)=(-1)^{\sum_{l<i:\varepsilon_{li}=-1}\delta_l}$.
The XOR is preserved; different surviving projections act on distinct common
bits. Each complex projection preserves adjoints, so its restriction really
is the Hermitian orthogonal projection, not the full non-Hermitian kernel.
For a prefix their joint range is $G\otimes\operatorname{Herm}(F)$:
all prefix XOR bits vanish, making every surviving $\chi_i=1$.
Thus $P=\prod_SP_i$, $PX=G\otimes V$ with
$V=\operatorname{Tr}_S[(G\otimes1)X]$, and $1-P\le\sum_S(1-P_i)$.
For $X\ge0$, $V\ge0$ by weighted partial trace.

Integral Cauchy–Schwarz on $[y,x]$ gives
$(x^\theta-y^\theta)(x^{1-\theta}-y^{1-\theta})
\ge4\theta(1-\theta)(\sqrt x-\sqrt y)^2$ for $x,y\ge0$.
The eigenbasis formula for $E_i$ uses $x=\lambda_u$, $y=q_i\lambda_v$
and weight $|(J_i)_{uv}|^2$; it therefore gives $E_i\ge E_{2,i}$,
where $E_{2,i}=2\|XJ_i-\sqrt{q_i}J_iX\|_2^2/(1+q_i)$.
With $X=\sqrt\rho$, (441.4) proves the sharp constant-one estimate

$$
 h:=\|X-G\otimes V\|_2^2\le E_S,\qquad \operatorname{Tr}V^2=1-h.
\tag{441.5}
$$

Sharpness already holds for a one-bit Hermitian off-diagonal matrix at $p=2$.
All these computations allow an arbitrary finite auxiliary dimension.

**Actual mutual information, without replacing the density.** Vectorize
$X$ as its normalized canonical purification on $SS'FF'$.
Projection of $SS'$ onto $\operatorname{vec}G$ has probability $1-h$.
Pinching by this rank-one projection increases entropy; maximizing entropy
on its orthogonal support gives
$S(SS')\le h_2(h)+h\log(d_S^2-1)$, with the evident zero-dimensional
interpretation if $d_S=1$. The unprimed and primed marginals of the canonical
purification have the same spectra. Purity consequently gives
$I(S:FF')=S(S)+S(FF')-S(SFF')=S(SS')$.
Data processing now proves, for the actual physical $I=I(S:F)$,

$$
 I\le h_2(h)+h\log(d_S^2-1)\le E_S[\log(1/E_S)+C]
 \quad(E_S\hbox{ sufficiently small}).                 \tag{441.6}
$$

The last step uses monotonicity near zero and (441.5), not a continuity
bound for an independently chosen product state. The weak marginal entropy
estimate of §380, (380.5)–(380.6), together with (441.5) on $\rho_S$, gives
$D_s\le L_SE_S$, $L_S=O_k(1+T)$. For completeness its scalar input is
$f(x)=x\log x-x+1\le4(1+\log M)(\sqrt x-1)^2$ on $[0,M]$;
summing over the eigenbasis overlap laws for $\rho_S,D_S$ and using
$\|\sqrt{\rho_S}-G\|_2^2\le2E_S(\rho_S)$ proves this bound.
Here $\log M\le\sum_S(t_i+\log2)$, so $\alpha L_S=o(1)$.

**Exact fast coefficients and the entropy half.** Literal Pauli twirling
on $S$, followed by Lieb concavity of each mixed trace, proves
$E_F(\rho)\ge E_F^{\rm red}(\sigma)$; twirling $F$ proves
$E_S(\rho)\ge E_S^{\rm red}(\rho_S)$. A prefix sign factor changes only
by a scalar sign under the first twirl, and its mixed-trace factor on
$D_S$ is one. No ancillary sharp LSI is used. Set $b_j=\beta-t_j$,
$d_j=b_j/\beta$, $w_j=\operatorname{Tr}\sigma Q_j$ and
$M_j=\operatorname{Tr}(\sigma^{1-\theta}J_j^F\sigma^\theta(J_j^F)^*)$,
with $M'_j$ interchanging the powers. The exact reduced identity is

$$
\begin{aligned}
 \Delta_F&=\alpha S(\sigma)+\sum_FR_j,\\
 R_j/c_p&=[gd_j+(1-g)-2q_j/(1+q_j)]w_j
 +q_j/(1+q_j)-(g/\beta)\log(1+q_j)
 -\frac{q_j^\theta M_j+q_j^{1-\theta}M'_j}{1+q_j},\\
 1-g&=\frac{a-2e^{-\beta}}{1-e^{-\beta}},\qquad
 0\le M_j\le w_j^{1-\theta}(1-w_j)^\theta,\quad
 0\le M'_j\le w_j^\theta(1-w_j)^{1-\theta}.
\end{aligned}                                                     \tag{441.7}
$$

The mixed bounds follow by compression concavity and Schatten Hölder,
as in (339.2). They imply $\sum R_j\ge c_1\sum d_jw_j-CB$ by
retaining, say, half of $gd_jw_j$ and bounding the mixed terms by $CB$;
all $q_j$ normalization and logarithmic errors are $O(\sum q_j)=o(B)$.
The exact entropy chain and Araki–Lieb, $I\le2S(\sigma)$, give

$$
 \Delta\ge(1-\alpha L_S)E_S+\alpha S(\sigma)-\alpha I+\sum R_j
 \ge(1-\alpha L_S)E_S-\tfrac\alpha2 I+\sum R_j.       \tag{441.8}
$$

Initially $I$ is dimension-bounded, so $E_S=O(\beta^{-1}+B)=o(1)$.
If $E_S\ge B$, (441.6) and
$\log(1/B)=\mu t_*+O(1)$ imply
$(\alpha/2)I/E_S\le c_pg\mu t_*/(2\beta)+o(1)\le1/2+o(1)$,
because $c_p\mu/2=1/[4\max(\theta,1-\theta)]\le1/2$.
Thus (441.8) yields $E_S=O(B)$; $E_S<B$ is automatic.
Consequently $I=O(\beta B)$. The first inequality in (441.8), retaining
the fields in (441.7), gives $S(\sigma)=O(\beta B)$ and
$\sum b_jw_j=O(\beta B)$. Entropy inversion gives $z=O(B)$:
first $S\ge-\log\lambda_{\max}$ implies $z\to0$, and then
$S\ge z\log(1/z)$ and $\log(1/B)\asymp\beta$ give the asserted bound.
In particular $\sigma$ approaches a pure line along every subsequence.

Pass to a further subsequence so every $b_j\to0$ or $b_j\ge b_0>0$.
In the latter case $w_j\to0$ by the field budget, so $M_j,M'_j=o(1)$
and $R_j\ge-o(B)$. In the former case $q_j^\theta+q_j^{1-\theta}
=a(1+o(1))$, and continuity of positive powers, uniformly for compact
exponents even at zero eigenvalues, gives
$M_j,M'_j=|\langle\xi_\beta,J_j^F\xi_\beta\rangle|^2+o(1)$.
With $w_j^\xi=\langle\xi_\beta,Q_j\xi_\beta\rangle$,
$|\langle\xi,J_j^F\xi\rangle|^2\le w_j^\xi(1-w_j^\xi)$, since the
jump is an isometry between its occupied and empty sectors. Hence

$$
 R_j\ge c_pgd_jw_j+c_pa(w_j^\xi)^2-o(a)\quad(b_j\to0).
\tag{441.9}
$$

This uses the exact $1-g$ in (441.7); $e^{-\beta}=o(a)$ and $q_j=o(a)$.
Thus $\sum R_j\ge-o(B)$. Testing (441.8) on $E_S\ge\epsilon B$
uses the same half-margin to force $E_S=o(B)$. Equation (441.6) gives
$I=o(\beta B)$ (the increasing function $x\log(1/x)$ also handles
$E_S/B\to0$). The first inequality gives $S(\sigma)=o(\beta B)$.
This completes the $B$-scale concentration, without assuming $\Delta_F\ge0$.

**High band: the true cap scale.** For $b_j\ge b_0$, scalar Young
absorbs each mixed term in (441.7) into half the positive field, with
costs $Cq_jd_j^{-(1-\theta)/\theta}$ and
$Cq_jd_j^{-\theta/(1-\theta)}$. Uniformly on $K$, for a finite $N$,

$$
 R_j\ge c_2d_jw_j-Cq_j(1+d_j^{-N}).                  \tag{441.10}
$$

If $d_j\ge1/4$, this error is $O(q_j)=o(a)$ by (441.2), since
$q_j/a\le e^{-(t_*-\mu\beta)}$. If $d_j<1/4$, then $t_j>3\beta/4$
and $d_j^{-N}\le(\beta/b_0)^N$, so the error is $o(a)$ because
$a\ge e^{-\mu\beta}$ and $\mu\le1/2$. For $b_j\to0$, retain (441.9),
already justified by $B$-scale purity. Hence $\sum R_j\ge-o(a)$,
retaining all the nonnegative terms $c_pa(w_j^\xi)^2$ in (441.9).
Testing (441.8) on $E_S\ge\epsilon a$ now uses
$\log(1/a)=\mu\beta+O(1)$ and the identical half-margin, proving
$E_S=o(a)$ and then $I,S(\sigma)=o(\beta a)$. Retaining (441.9) in
(441.8) forces $w_j^\xi\to0$ at every zero-offset mode. Other modes
already have $w_j\to0$. A finite sum of empty-bit projections bounds
the complement of $|1\cdots1\rangle$, proving full fast occupation.
These ratio estimates remain valid for varying $p\in K$; no fixed-$p$
limit or strict separation from $2$ has been inserted.

**True reset and actual spectral statements.** At either proved scale $r$,
(343.4) is the literal identity
$\mathfrak R_S=E_S-\alpha(D_s+I)+H_F$, $H_F\ge0$.
Thus $\mathfrak R_S\ge-o(r)$ and $\Delta_F\le\alpha I=o(r)$.
Also (441.7) gives $\Delta_F\ge-o(r)$, so $\Delta_F=o(r)$ and
$\mathfrak R_S\le-\Delta_F=o(r)$: the full remainder is $o(r)$,
not merely a bound on a replacement model. In fact $H_F=o(r)$ and
$E_S-\alpha(D_s+I)=o(r)$. Initial-prefix removal requires no sign
conjugation. This is conditional on $\Delta\le0$, not a universal
nonnegative conditional LSI, which §344 correctly rules out.

Entropy inversion now improves $z$ to $o(r)$: otherwise $z\ge\epsilon r$
would contradict $z\log(1/z)=o(\beta r)$ and $\log(1/r)\asymp\beta$.
To verify (441.3) for the actual top line, projection $P$ in (441.5)
commutes with right multiplication by $1\otimes(1-P_\beta)$, so
$\|V(1-P_\beta)\|_2^2\le\|X(1\otimes(1-P_\beta))\|_2^2=z$.
Hermiticity gives $\|V-vP_\beta\|_2^2\le2z$, $v=\langle\xi,V\xi\rangle\ge0$.
Since $\operatorname{Tr}V^2=1-h$, $(1-v)^2=O((h+z)^2)$.
Orthogonality gives $\|X-G\otimes P_\beta\|_2^2\le h+2z+O((h+z)^2)$;
$\|A^2-C^2\|_1\le(\|A\|_2+\|C\|_2)\|A-C\|_2$ finishes the proof.

If $S=W\cup L$ consists of a fixed warm head $W$ followed by diverging
slow sites $L$, put $A_L=e^{-\min_Lt_i}$. The actual low spectral part
after the top $d_W$ eigenvalues equals
$D_W\otimes(D_L-\lambda_{\max}(D_L)|1_L\rangle\langle1_L|)
\otimes P_\beta+o_1(A_L)$. Indeed (441.3) has error $o(\sqrt r)=o(A_L)$;
the model top-$d_W$ cluster has a fixed positive spectral gap, so its
spectral cut is trace-norm Lipschitz locally. Expanding $D_L$ yields the
single-empty-bit tail $D_W\otimes\sum_{i\in L}q_i|b_i\rangle\langle b_i|
\otimes P_\beta+o_1(A_L)$. With no such $L$ this tail assertion is omitted.

**Sources and remaining scope.** The supplied strengthened brief is the
source of the proposed repair and high-band argument; the computations
above independently check them. The optional exponential-prefix proof was
not used. The canonical-purification entropy bound, Araki–Lieb and Lieb
concavity are established inputs. The narrow main comparison at
`b57250fab8bd99522dce0288ab9278322e916ae5` inspected
`WuConjugateExponentEnergy.lean`, `WuTracialSpectatorSqrtEnergy.lean`,
`PartialTraceMutualInformation.lean` and `Library/SpinModels/wu2026sharp.md`.
They supply related energy, spectator and marginal infrastructure, not this
all-sign warm-prefix cap-scale theorem. No Lean or external verification
was run. No gap remains in the stated sequential result; unrestricted
signed Wu positivity, endpoint exponents, growing dimensions and cap-scale
reset outside (441.2) remain unproved here. $o(B)$ alone is not $o(a)$
when $B/a$ diverges. This draft is an ordinary proof, not official acceptance.

## 追加锚（本行以下为增补区）

## 442. Critical-separation cap-scale true slow-prefix reset

This append is based on Theory pin `2bbcd39261082ca86fc1d13e2209f2e6c96fdf47`.
It extends Continuation VI §441 from its strictly separated high band to critical separation.
The antecedents are Continuation V §303, Projection entropy control, including singular cold factors,
§§320–322, Occupation and spectral budgets down to critical separation and its completion,
§327, First-order rigidity of the actual low spectral tail, and §343,
Exact physical thermal replacement and the signed energy deficit remainder.
The physical normalization is that of Wu’s Remark 3.15 and equations
(3.54)–(3.55). [arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1)

Let $S=\{1,\ldots,k\}$ be an initial physical prefix and $F$ its nonempty fast suffix.
Their dimensions are fixed. The empty prefix is allowed with $D=1$.
Keep every exchange sign in the literal forward strings
$$
e=|0\rangle\langle1|,\qquad Z=\operatorname{diag}(1,-1),\qquad
J_i=\left(\prod_{l<i,\,\varepsilon_{li}=-1}Z_l\right)e_i,\qquad Q_i=J_iJ_i^*.
$$
Fix $K\Subset(1,\infty)$ and $C_0<\infty$. Assume
$$
\begin{gathered}
p\in K,\qquad \theta=1/p,\qquad \mu=\min(\theta,1-\theta),\qquad
0\le t_i\le T=o(\beta)\quad(i\in S),\\
\mu\beta-C_0\le t_j\le\beta\quad(j\in F),\qquad \max_Ft_j=\beta\longrightarrow\infty,\\
q_i=e^{-t_i},\qquad d_t=\operatorname{diag}(e^{-t},1)/(1+e^{-t}),\qquad
D=\bigotimes_Sd_{t_i},\qquad D_F=\bigotimes_Fd_{t_j},\\
c_p=[2\theta(1-\theta)]^{-1},\qquad
a=e^{-\theta\beta}+e^{-(1-\theta)\beta},\qquad
g=\frac{(1-e^{-\theta\beta})(1-e^{-(1-\theta)\beta})}{1-e^{-\beta}},\qquad
\alpha=c_pg/\beta.
\end{gathered}                                                    \tag{442.1}
$$
For an ordinary-trace density $\rho$ of any rank, the actual physical energy is
$$
\begin{gathered}
w_i=\operatorname{Tr}\rho Q_i,\qquad
M_i=\operatorname{Tr}(\rho^{1-\theta}J_i\rho^\theta J_i^*),\qquad
M'_i=\operatorname{Tr}(\rho^\theta J_i\rho^{1-\theta}J_i^*),\\
E_i=\frac{c_p}{1+q_i}
 \big[w_i+q_i(1-w_i)-q_i^\theta M_i-q_i^{1-\theta}M'_i\big],\qquad
E_S=\sum_SE_i,\qquad
\Delta=\sum_iE_i-\alpha D(\rho\Vert D\otimes D_F).
\end{gathered}                                                    \tag{442.2}
$$
All powers include zero eigenvalues by continuity. Put $\sigma=\rho_F$ and
$T_S\rho=D\otimes\sigma$. The reduced jumps $J_j^F$ retain every sign on $F$.
Their deficit $\Delta_F(\sigma)$ uses exactly $D_F$, $\alpha$ and the retained actual cap $\beta$.
Define the actual fast energy gap and true reset remainder by
$$
H_F=\sum_F\big[E_j(\rho)-E_j(T_S\rho)\big],\qquad
\mathfrak R_S=\Delta-\Delta_F(\sigma).
$$

**Theorem 442.1 (critical-separation true prefix reset).**
Along every family satisfying (442.1) and $\Delta\le0$,
$$
E_S=o(a),\qquad H_F=o(a),\qquad \mathfrak R_S=o(a),\qquad
\Delta_F(\sigma)=o(a).                                           \tag{442.3}
$$
In addition, $\sigma\to|1\cdots1\rangle\langle1\cdots1|$.
The statements are sequential for every moving weak reference $D$ as above,
all exchange signs and ranks, and compact interior exponents including $p=2$.

**Proof.** Write $G=\sqrt D$, $X=\sqrt\rho$ and
$$
V=\operatorname{Tr}_S[(G\otimes I)X]\ge0,\qquad
h=\|X-G\otimes V\|_2^2,\qquad b=\operatorname{Tr}V^2=1-h,\qquad
\tau=V^2/b.
$$
The signed prefix projection estimate in Theorem 441.1, fast-scale and high-band true prefix removal,
gives $h\le E_S$.
Lemma 303.1, the projection entropy bound, applies at each finite $\beta$ and gives
$$
H(\rho):=\operatorname{Tr}\rho\big(\log\rho-\log(D\otimes I)\big)
 \le b\log b-bS(\tau)+(3+L)h,\qquad
L=\|\log D\|\le k(T+\log2)=o(\beta).                              \tag{442.4}
$$
For clarity, its trace Taylor inequality uses $f(x)=x^2\log x^2$ and $f''\le6$.
After subtracting the reference field, the gradient at $G\otimes V$ is
$2G\otimes V(\log V^2+1)$, continuously extended at zero.
It is orthogonal to $X-G\otimes V$. Thus the only reference-dependent error is $(3+L)h$.

Set $b_j=\beta-t_j$ and $d_j=b_j/\beta$ on $F$.
Expansion of the actual reference entropy gives exactly
$$
\begin{aligned}
\Delta&=E_S-\alpha H(\rho)+\sum_FR_j,\\
R_j/c_p&=\left[gd_j+1-g-\frac{2q_j}{1+q_j}\right]w_j
 +\frac{q_j}{1+q_j}-\frac g\beta\log(1+q_j)
 -\frac{q_j^\theta M_j+q_j^{1-\theta}M'_j}{1+q_j},\\
1-g&=\frac{a-2e^{-\beta}}{1-e^{-\beta}}.
\end{aligned}                                                    \tag{442.5}
$$
Compression concavity and Schatten Hölder give
$M_j\le w_j^{1-\theta}(1-w_j)^\theta$ and
$M'_j\le w_j^\theta(1-w_j)^{1-\theta}$.
For $d_j>0$, retaining half the field and applying scalar Young gives
$$
R_j\ge c d_jw_j-Cq_j(1+d_j^{-N}),                                 \tag{442.6}
$$
where $N$ dominates $(1-\theta)/\theta$ and $\theta/(1-\theta)$ on $K$.
The two absorption costs are respectively
$Cq_jd_j^{-(1-\theta)/\theta}$ and $Cq_jd_j^{-\theta/(1-\theta)}$.
For $b_j\le1$, (442.5) gives $R_j=c_pgd_jw_j+O(a)$.
The total Young error is $O(a)$.
Indeed $q_j\le e^{C_0}a$ when $d_j\ge1/4$, while
$1\le b_j\le\beta/4$ gives an error bounded by
$Ce^{-3\beta/4}(1+\beta^N)=o(a)$.
Since $\alpha(3+L)=o(1)$, (442.4)–(442.6) and $\Delta\le0$ imply
$$
E_S=O(a),\qquad h=O(a),\qquad S(\tau)=O(\beta a),\qquad
\sum_Fd_jw_j=O(a).                                                \tag{442.7}
$$
Entropy inversion gives $1-\lambda_{\max}(\tau)=O(a)$.
Writing $z_\tau=1-\lambda_{\max}(\tau)$,
$S(\tau)\ge-\log\lambda_{\max}(\tau)$ first makes $z_\tau$ small,
and $S(\tau)\ge z_\tau\log(1/z_\tau)$ then applies with
$\log(1/a)=\mu\beta+O(1)\asymp\beta$.
For the top eigenline $P_\beta$ of $\tau$ this yields
$$
\|\sqrt\rho-G\otimes P_\beta\|_2=O(\sqrt a).                       \tag{442.8}
$$

Split the actual joint spectrum after its largest $d_S=\dim\mathcal H_S=2^k$ eigenvalues,
writing $\rho=\rho_H+\rho_L$ and $\ell=\operatorname{Tr}\rho_L$.
Best rank-$d_S$ approximation in (442.8) gives $\ell=O(a)$.
Weyl's inequality applied to the roots gives the explicit moving high floor
$$
\lambda_{\min}(\rho_H|_{\operatorname{supp}\rho_H})\ge\tfrac14e^{-L},
\qquad \|\rho_L\|\le Ca,\qquad ae^L\longrightarrow0.               \tag{442.9}
$$
Indeed the $d_S$ positive model root eigenvalues are at least $e^{-L/2}$,
and $O(\sqrt a)=o(e^{-L/2})$.
Thus this spectral cut is unambiguous even when $D$ collapses subexponentially.
Removing $\sqrt{\rho_L}$ and normalizing the high part preserves root proximity
$O(\sqrt a)$ to $G\otimes P_\beta$.
Extend $H$ to subnormalized matrices by the same trace formula.
Apply (442.4) to $\rho_H/(1-\ell)$, dropping its nonpositive projection term.
Spectral orthogonality gives $H(\rho)=H(\rho_H)+H(\rho_L)$ exactly, so
$$
H(\rho_H)\le C(1+L)a,\qquad
H(\rho_L)\le\ell\log a+C(1+L)a,\qquad
-\alpha H(\rho)\ge c_p\mu\ell-o(a).                               \tag{442.10}
$$
The low bound uses each low eigenvalue at most $Ca$ and the reference field at most $L\ell$.
Its error after multiplication by $\alpha$ is $O((1+L)a/\beta)=o(a)$.
The compensation uses the entropy of the actual joint low spectrum.

Take an arbitrary subsequence and refine so signs are fixed,
$p\to p_*$, $P_\beta\to|\xi\rangle\langle\xi|$, $D\to D_\infty$,
all $t_j/\beta$ converge, and each $b_j\to0$ or $b_j\ge b_0>0$.
Every latter site has $w_j\le C\beta a/b_0\to0$ by (442.7).
Let $\mathcal C$ consist of the sites with $t_j/\beta\to\mu_{p_*}$.
They have $w_j=O(a)$ and their bits in $\xi$ are occupied.
For $j\in\mathcal C$, put
$$
\zeta_j=J_j^F\xi,\qquad S_j=I_S\otimes|\zeta_j\rangle\langle\zeta_j|,
\qquad \ell_j=\operatorname{Tr}\rho_LS_j.
$$
These are unit flipped vectors. Distinct such vectors are orthogonal because
one is empty at $j$ while the other remains occupied there, and every sign string is diagonal.
Consequently $\sum_{\mathcal C}\ell_j\le\ell$ and $0\le\ell_j\le w_j$.

We check the mixed traces with the moving floor explicitly.
Choose $\epsilon>0$ so $\theta,1-\theta,\mu\ge\epsilon$ on $K$.
For $r+s=1$ with $r,s\in\{\theta,1-\theta\}$,
the terms with the high spectrum on the empty side obey
$$
\operatorname{Tr}(\rho_H^rJ_j\rho^sJ_j^*)
 \le4^{1-r}e^{(1-r)L}w_j,
\qquad
\frac{e^{(1-r)L}a}{a^r}
 \le C\exp[-\epsilon(\epsilon\beta-L-\log2)]\longrightarrow0.       \tag{442.11}
$$
The first bound follows from $\rho_H^r\le4^{1-r}e^{(1-r)L}\rho_H$.
The low-low term is at most $\ell=O(a)=o(a^r)$ by Hölder.
For the remaining low-high term, (442.8) implies
$\|\rho_H-D\otimes P_\beta\|=O(\sqrt a)$.
The positive-power estimate $\|A^s-B^s\|\le\|A-B\|^s$ gives
$$
\left\|J_j\rho_H^sJ_j^*-D^s\otimes|\zeta_j\rangle\langle\zeta_j|\right\|
 \le C a^{\epsilon/2}+2\|P_\beta-|\xi\rangle\langle\xi|\|=o(1).      \tag{442.12}
$$
Here the literal prefix sign unitary commutes with $D$.
Since $\operatorname{Tr}\rho_L^r\le C a^r$, the replacement costs $o(a^r)$.
Compression concavity and Hölder on $S_j$ then give
$$
\operatorname{Tr}(S_j\rho_L^rS_jD^s)\le
 \operatorname{Tr}((S_j\rho_LS_j)^rD^s)\le\ell_j^r,
\qquad
M_j\le\ell_j^{1-\theta}+o(a^{1-\theta}),\qquad
M'_j\le\ell_j^\theta+o(a^\theta).                                 \tag{442.13}
$$
The notation identifies the range of $S_j$ with the prefix space.
No inverse power of $D$ appears in this compression bound.
Multiplication by $q_j^s=O(a^s)$ makes all the displayed mixed-trace errors $o(a)$.
Thus for critical sites
$$
R_j/c_p\ge(1-\mu)w_j+q_j
 -q_j^\theta\ell_j^{1-\theta}-q_j^{1-\theta}\ell_j^\theta-o(a).
$$
Distribute the payment $c_p\mu\ell_j$ from (442.10) once to each site.
The retained scalar expression is exactly
$$
(1-\mu)(w_j-\ell_j)
 +(\ell_j^\theta-q_j^\theta)(\ell_j^{1-\theta}-q_j^{1-\theta})\ge0.  \tag{442.14}
$$
The unused payment is $c_p\mu(\ell-\sum_{\mathcal C}\ell_j)\ge0$.

For noncritical sites with $b_j\ge b_0$, (442.6) has negative error $o(a)$.
If their limiting ratio is below one, it exceeds $\mu_{p_*}$ and $q_j/a$ decays exponentially.
If the ratio is one, $q_j(1+d_j^{-N})\le Ce^{-3\beta/4}(1+(\beta/b_0)^N)=o(a)$.
For $b_j\to0$, separate the nonnegative field $c_pgd_jw_j$ in (442.5).
The remaining term divided by $c_pa$ converges to
$$
w_j^\infty-|\langle\xi,J_j^F\xi\rangle|^2\ge(w_j^\infty)^2,
\qquad w_j^\infty=\langle\xi,Q_j^F\xi\rangle.                       \tag{442.15}
$$
Indeed $(1-g)/a\to1$, $q_j/a\to0$ and
$(q_j^\theta+q_j^{1-\theta})/a\to1$.
The actual limiting mixed traces both equal the displayed squared overlap.
Even for singular $D_\infty$ their prefix factor is
$\operatorname{Tr}(D_\infty^{1-\theta_*}P_j^SD_\infty^{\theta_*}(P_j^S)^*)=1$.
The inequality is Cauchy–Schwarz between the empty and occupied sectors.

Equations (442.10) and (442.14)–(442.15) in (442.5) prove
$\Delta\ge E_S-o(a)$, retaining every nonnegative scalar gap in (442.14)
and the unused payment, as well as
$c_pa\sum_{b_j\to0}(w_j^\infty)^2$.
Nonpositivity forces $E_S=o(a)$ and every zero-offset limiting bit to be occupied.
All other bits were already occupied. This proves the claimed fast limit.
The subsequence was arbitrary.

The true reset follows from the exact identity for the physical marginal.
The exact physical thermal replacement identity of §343 and the entropy bounds of §441 give
$$
\begin{gathered}
\mathfrak R_S=E_S-\alpha(D_s+I)+H_F,\qquad H_F\ge0,\\
D_s=D(\rho_S\Vert D)\le C(1+T)E_S,\qquad
I=I(S:F)_\rho\le E_S[\log(1/E_S)+C],\qquad
\alpha(D_s+I)=o(a).                                               \tag{442.16}
\end{gathered}
$$
For $E_S=a u$ with $u\to0$, the normalized information bound is controlled
by $u\log(1/a)/\beta+u\log(1/u)/\beta=o(1)$, including $u=0$ by continuity.
The energy inequality follows from literal Pauli twirling and Lieb concavity,
with $J_j=P_j^S\otimes J_j^F$ and $P_j^S$ commuting with $D$.
Initial-prefix replacement is the genuine equilibrium reset.
Apply the already proved lower bound with empty prefix to any subsequence
on which a reduced deficit is negative. It gives $\Delta_F\ge-o(a)$ for every reduced family.
On the other hand (442.16) and $\Delta\le0$ give
$\Delta_F\le\alpha(D_s+I)=o(a)$.
Therefore $\Delta_F=o(a)$, and
$-o(a)\le\mathfrak R_S\le-\Delta_F=o(a)$.
Finally (442.16) gives $H_F=o(a)$. $\square$

**Corollary 442.2 (first-order low weight and entropy of the actual fast marginal).**
Under Theorem 442.1, the actual $\sigma=\rho_F$ has an eventually simple top eigenvalue and
$$
z=1-\lambda_{\max}(\sigma)=\sum_{j\in F}q_j+o(a),\qquad
S(\sigma)=\sum_{j\in F}t_jq_j+o(\beta a).                           \tag{442.17}
$$

**Proof.** Rerun (442.4)–(442.15) on the reduced density with empty prefix
and upper bound $\Delta_F=o(a)$ in place of nonpositivity.
The initial budgets still give $z=O(a)$ and the fully occupied limiting line.
The actual low spectral matrix now has trace $z$.
Retaining the unused entropy payment and (442.14) yields
$$
z-\sum_{\mathcal C}\ell_j=o(a),\qquad
(\ell_j^\theta-q_j^\theta)(\ell_j^{1-\theta}-q_j^{1-\theta})=o(a).
$$
Both $\ell_j/a$ and $q_j/a$ are bounded.
Compactness and strict positivity of the scalar product whenever its two arguments differ
give $\ell_j=q_j+o(a)$, also when $q_j/a\to0$.
Noncritical $q_j=o(a)$, so $z=\sum_Fq_j+o(a)$.
In fixed dimension all low eigenvalues are $O(a)$, whence
$S(\sigma)=z\log(1/a)+O(a)=\mu\beta z+O(a)$.
Moreover
$\sum_F(t_j-\mu\beta)q_j=O(a)$ because
$u e^{-u}$ is bounded in absolute value on $[-C_0,\infty)$.
This proves (442.17) for the actual fast marginal. $\square$

**Exact Gibbs calibration.** Take the actual density $\rho=D\otimes D_F$.
For each literal signed jump,
$w_i=q_i/(1+q_i)$, $M_i=q_i^{1-\theta}/(1+q_i)$ and
$M'_i=q_i^\theta/(1+q_i)$, since all other Gibbs factors commute with its sign string.
Thus every $E_i=0$, the reference relative entropy is zero, and $\Delta=0$ exactly.
The actual fast marginal has
$$
\begin{aligned}
S(D_F)&=\sum_F\left[\log(1+q_j)+\frac{t_jq_j}{1+q_j}\right]
       =\sum_Ft_jq_j+O(a+\beta a^2),\\
1-\lambda_{\max}(D_F)&=1-\prod_F(1+q_j)^{-1}=\sum_Fq_j+O(a^2).
\end{aligned}
$$
With two fast sites at $t_1=\mu\beta$ and $t_2=\beta$,
$S(D_F)=\mu\beta e^{-\mu\beta}(1+o(1))=\Theta(\beta a)$.
At $p=2$ this is $S(D_F)\sim\beta a/4$.
Thus the cap-scale reset does allow actual fast entropy of order $\beta a$.

Continuation V §§320–322 and §327 treat the fixed warm prefix at critical
separation. Theorem 442.1 uses the projection estimate of Continuation VI
§441 and extends the cap-scale reset to a moving prefix with sublinear
temperature parameters. Wu’s full finite-temperature sign and the associated
time condition remain open.

## 追加锚（本行以下为增补区）

## 443. Local entropy compensation below critical separation and the true signed prefix reset

This section extends §442 from Theory revision
`05941498dcb87d2e34c23b376b1ccf51dbe70467`. It uses the ordinary-trace
normalization in Wu’s Remark 3.15, equations (3.54)–(3.55).
[arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1)

**Theorem 443.1 (subcritical-margin true reset with independent slow temperatures).**
Work in fixed finite qubit dimensions, with ordinary trace and natural
logarithms. Let $S=\{1,\ldots,k\}$ be an initial physical prefix and $F$
its nonempty suffix. The empty prefix is allowed, with $D=1$. For arbitrary
exchange signs retain the literal operators

$$
e=|0\rangle\langle1|,\qquad Z=\operatorname{diag}(1,-1),\qquad
J_i=\left(\prod_{l<i:\,\varepsilon_{li}=-1}Z_l\right)e_i,
\qquad Q_i=J_iJ_i^*.
\tag{443.1}
$$

Fix $K\Subset(1,\infty)$, take $p\in K$, and assume

$$
\begin{gathered}
\theta=1/p,\qquad \mu=\min(\theta,1-\theta),\qquad
c_p=[2\theta(1-\theta)]^{-1},\\
0\le t_i\le T=o(\beta)\quad(i\in S),\qquad
0\le t_j\le\beta\quad(j\in F),\qquad
\beta=\max_Ft_j\longrightarrow\infty,\\
q_i=e^{-t_i},\qquad d_t=\operatorname{diag}(e^{-t},1)/(1+e^{-t}),\qquad
D=\bigotimes_Sd_{t_i},\qquad D_F=\bigotimes_Fd_{t_j},\\
a=e^{-\theta\beta}+e^{-(1-\theta)\beta},\qquad
b=\max\{a,\max_Fq_j\},\qquad R=b/a,\qquad
b=o(\beta a),\\
g=\frac{(1-e^{-\theta\beta})(1-e^{-(1-\theta)\beta})}{1-e^{-\beta}},
\qquad \alpha=\frac{c_pg}{\beta}.
\end{gathered}
\tag{443.2}
$$

The assumptions $T=o(\beta)$ and $b=o(\beta a)$ are independent.
For every density $\rho$, of any rank, use exactly

$$
\begin{aligned}
w_i&=\operatorname{Tr}\rho Q_i,\\
M_i&=\operatorname{Tr}(\rho^{1-\theta}J_i\rho^\theta J_i^*),\qquad
M'_i=\operatorname{Tr}(\rho^\theta J_i\rho^{1-\theta}J_i^*),\\
E_i(\rho)&=\frac{c_p}{1+q_i}
 [w_i+q_i(1-w_i)-q_i^\theta M_i-q_i^{1-\theta}M'_i],\\
\Delta&=\sum_iE_i(\rho)-\alpha D(\rho\Vert D\otimes D_F),
\qquad E_S=\sum_SE_i(\rho).
\end{aligned}
\tag{443.3}
$$

Powers are continuous at zero and $0\log0=0$. If $\Delta\le0$, then,
for the actual marginal $\sigma=\rho_F$ and thermal reset
$T_S\rho=D\otimes\sigma$,

$$
\begin{gathered}
E_S=o(a),\qquad D(\rho_S\Vert D)=o(\beta a),\qquad
I(S:F)_\rho=o(\beta a),\\
H_F:=\sum_F[E_j(\rho)-E_j(T_S\rho)]=o(a),\\
\Delta_F(\sigma)=o(a),\qquad
\mathfrak R_S:=\Delta-\Delta_F(\sigma)=o(a),\\
\sigma\longrightarrow |1\cdots1\rangle\langle1\cdots1|
\quad\text{in trace norm}.
\end{gathered}
\tag{443.4}
$$

The reduced deficit uses the literal reduced strings $J_j^F$, exactly
$D_F$, and the same $\beta,g,\alpha$. These conclusions also hold under
$\Delta\le\eta_\beta a$ for any $\eta_\beta\to0$. All assertions are
sequential and uniform for fixed dimensions, compact interior exponents
including $p=2$, every exchange sign and every rank.

**Proof.** Constants depend only on the fixed dimensions and $K$.
Choose $\epsilon>0$ with $\theta,1-\theta,\mu\ge\epsilon$ on $K$.
Write $\kappa=ae^{\mu\beta}\in[1,2]$ and
$L=\|\log D\|\le k(T+\log2)=o(\beta)$. The hypotheses give

$$
1\le R=o(\beta),\qquad
b\le2\beta e^{-\epsilon\beta},\qquad
\log(1/b)=\mu\beta-\log\kappa-\log R\asymp\beta,
\qquad be^L\longrightarrow0.
\tag{443.5}
$$

We prove the asserted version with upper bound $\eta_\beta a$.
The signed projection and entropy estimates of §§441–442 apply with
an arbitrary auxiliary factor. With

$$
X=\sqrt\rho,\quad G=\sqrt D,\quad
Y=G\otimes V,\quad V=\operatorname{Tr}_S[(G\otimes I)X]\ge0,\quad
h=\|X-Y\|_2^2,\quad b_0=\operatorname{Tr}V^2=1-h,\quad
\tau=V^2/b_0,
$$

they read

$$
\begin{aligned}
h&\le E_S,\\
H(\rho)&:=\operatorname{Tr}\rho[\log\rho-\log(D\otimes I)]
 \le b_0\log b_0-b_0S(\tau)+(3+L)h,\\
D_s&:=D(\rho_S\Vert D)\le C(1+T)E_S,\\
I&:=I(S:F)_\rho\le h_2(h)+h\log(d_S^2-1)
 \le E_S[\log(1/E_S)+C]\quad(E_S\to0),
\qquad d_S=2^k.
\end{aligned}
\tag{443.6}
$$

The products involving $\tau$ are zero when $b_0=0$; for the empty prefix
$h=D_s=I=0$. The projection is the Hermitian orthogonal projection onto
$G\otimes\operatorname{Herm}(F)$. Its constant-one estimate follows from
(441.4)–(441.5), whose commuting XOR-block projections retain all literal
signs. The entropy estimate is the trace Taylor bound for
$x^2\log x^2$, after subtracting the $\log D$ field. The mutual-information
estimate is for the canonical purification of the actual $X$, as in
(441.6); it does not replace the state by a product.

Put $v_j=\beta-t_j$ and $d_j=v_j/\beta$. Exact expansion of the physical
reference entropy gives

$$
\begin{aligned}
\Delta&=E_S-\alpha H(\rho)+\sum_FR_j,\\
R_j/c_p&=\left[gd_j+1-g-\frac{2q_j}{1+q_j}\right]w_j
 +\frac{q_j}{1+q_j}-\frac g\beta\log(1+q_j)
 -\frac{q_j^\theta M_j+q_j^{1-\theta}M'_j}{1+q_j},\\
1-g&=\frac{a-2e^{-\beta}}{1-e^{-\beta}}.
\end{aligned}
\tag{443.7}
$$

Compression concavity and Hölder give
$M_j\le w_j^{1-\theta}(1-w_j)^\theta$ and
$M'_j\le w_j^\theta(1-w_j)^{1-\theta}$. Retaining half the positive
field and applying scalar Young gives, for $d_j>0$,

$$
R_j\ge c d_jw_j-Cq_j(1+d_j^{-N}),
\tag{443.8}
$$

where $N$ is fixed on $K$; the two absorption powers are
$(1-\theta)/\theta$ and $\theta/(1-\theta)$. If $d_j\ge1/4$ the
error is $O(b)$. If $v_j\ge1$ and $d_j<1/4$, it is at most
$Ce^{-3\beta/4}(1+\beta^N)=o(a)$. For $v_j\le1$, use instead the
bounded physical cap-offset estimate $R_j=c_pgd_jw_j+O(a)$ from
(443.7). This last estimate is used only here. Thus
$\sum_FR_j\ge c\sum_Fd_jw_j-Cb$.
Since $\alpha(3+L)=o(1)$, (443.6)–(443.7) yield

$$
E_S=O(b),\qquad h=O(b),\qquad S(\tau)=O(\beta b),\qquad
\sum_Fd_jw_j=O(b).
\tag{443.9}
$$

Entropy inversion using (443.5) gives
$1-\lambda_{\max}(\tau)=O(b)$: first use
$S(\tau)\ge-\log\lambda_{\max}(\tau)$, then
$S(\tau)\ge z_\tau\log(1/z_\tau)$ and monotonicity near zero.
Let $P=|\xi_\beta\rangle\langle\xi_\beta|$ be this simple top line,
and let $v$ be the top eigenvalue of $V$. Then

$$
v\to1,\qquad \|V-vP\|_2^2=O(b),\qquad
\|X-G\otimes P\|_2\le C\sqrt b.
\tag{443.10}
$$

Split the actual joint spectrum after its largest $d_S$ eigenvalues:
$\rho=\rho_H+\rho_L$, $X_H=\sqrt{\rho_H}$,
$\ell=\operatorname{Tr}\rho_L$. Best rank-$d_S$ approximation and Weyl
applied to (443.10) give

$$
\ell\le Cb,\qquad \|\rho_L\|\le Cb,\qquad
\lambda_{d_S}(\rho)\ge\tfrac19e^{-L}.
\tag{443.11}
$$

In particular this is an actual spectral gap, including when $D$ collapses
subexponentially. Zero eigenvalues belong to the low part.

A sharper high-entropy bound is essential. The $d_S$ eigenvalues of
$Y_H:=G\otimes vP$ are at least $e^{-L/2}/2$ eventually, while every
other eigenvalue of $Y$ is $O(\sqrt b)$. Since
$\|X-Y\|\le\sqrt h=O(\sqrt b)$, the high eigenvalues of $X$ are at least
$e^{-L/2}/3$ and its remaining eigenvalues are $O(\sqrt b)$.
Thus the common threshold $u=e^{-L/2}/6$ separates both spectra. Every
low value in their union is less than half every high value, by (443.5).
For $f_u(x)=x\mathbf1_{x\ge u}$ the divided differences on this union
are at most $2$. Expanding in the two separate eigenbases,
$X=\sum_mx_m|u_m\rangle\langle u_m|$ and
$Y=\sum_ny_n|v_n\rangle\langle v_n|$, proves exactly

$$
\begin{aligned}
\|X_H-Y_H\|_2^2
 &=\sum_{m,n}|f_u(x_m)-f_u(y_n)|^2|\langle u_m,v_n\rangle|^2\\
 &\le4\sum_{m,n}|x_m-y_n|^2|\langle u_m,v_n\rangle|^2
 =4h.
\end{aligned}
\tag{443.12}
$$

The squared distance of $X_H/\sqrt{1-\ell}$ to the projection subspace
is therefore at most $4h/(1-\ell)$, using
$Y_H/\sqrt{1-\ell}$ as a competitor. Extend $H$ to subnormalized
matrices by the same trace formula. Applying (443.6) to the normalized
high density and then using homogeneity gives

$$
H(\rho_H)\le4(3+L)h+(1-\ell)\log(1-\ell)
\le4(3+L)h.
\tag{443.13}
$$

This error is absorbed into $E_S$ because $\alpha(1+L)=o(1)$; it is
not estimated by $(1+L)b$.

Choose the moving critical set

$$
\mathcal C=\{j\in F:t_j\le\mu\beta+\log\beta\}.
\quad
j\in\mathcal C\Longrightarrow
 d_j\ge1/3,\quad w_j\le Cb,\quad
 \frac a{2\beta}\le q_j\le b.
\tag{443.14}
$$

For $j\notin\mathcal C$, $q_j\le a/\beta=o(a)$.
By (443.10), $\langle\xi_\beta,Q_j^F\xi_\beta\rangle\le Cb$ on
$\mathcal C$. Project $\xi_\beta$ onto the simultaneous occupied
critical bits and normalize:

$$
\widetilde\xi=
 \frac{\prod_{j\in\mathcal C}(I-Q_j^F)\xi_\beta}
 {\|\prod_{j\in\mathcal C}(I-Q_j^F)\xi_\beta\|},\qquad
\|\widetilde\xi-\xi_\beta\|\le C\sqrt b.
$$

The empty-set convention is $\widetilde\xi=\xi_\beta$. Define

$$
\zeta_j=J_j^F\widetilde\xi,\qquad
\Pi_j=I_S\otimes|\zeta_j\rangle\langle\zeta_j|,\qquad
\ell_j=\operatorname{Tr}\rho_L\Pi_j,\qquad
\Pi_0=I-\sum_{j\in\mathcal C}\Pi_j,\qquad
\ell_0=\ell-\sum_{j\in\mathcal C}\ell_j.
\tag{443.15}
$$

The $\zeta_j$ are unit and exactly orthogonal: $\zeta_j$ has its own
critical bit empty and all other critical bits occupied, and each sign
string is diagonal. Hence $0\le\ell_j\le w_j$, $\ell_0\ge0$.
This partitions the actual subnormalized low spectrum, not a surrogate
occupation measure. Set
$A_j=(\Pi_j\rho_L\Pi_j)/\ell_j$ on the prefix space if $\ell_j>0$,
and take $A_j=D$ if $\ell_j=0$. Put

$$
K_j=D(A_j\Vert D),\qquad
\mathcal A_{j,r}=\operatorname{Tr}A_j^rD^{1-r},\qquad
B_j=q_j^\theta\ell_j^{1-\theta}(1-\mathcal A_{j,1-\theta})
   +q_j^{1-\theta}\ell_j^\theta(1-\mathcal A_{j,\theta})\ge0.
\tag{443.16}
$$

Pinch only $\rho_L$ by the $m=|\mathcal C|+1$ projections in (443.15).
This pinching $\mathcal P$ commutes with $\log(D\otimes I)$ and satisfies
$\rho_L\le m\mathcal P\rho_L$. The exact entropy identity and pinching
order give

$$
H(\rho_L)=H(\mathcal P\rho_L)+D(\rho_L\Vert\mathcal P\rho_L),
\qquad 0\le D(\rho_L\Vert\mathcal P\rho_L)\le\ell\log m.
$$

Here the relative entropy uses equal-trace subnormalized matrices; the
support inclusion follows from pinching. Each active block contributes
exactly $\ell_j\log\ell_j+\ell_jK_j$. The remainder contributes at most
$\ell_0\log\ell_0+L\ell_0$, since its normalized conditional entropy
is nonnegative. Consequently

$$
-\frac g\beta H(\rho_L)\ge
 \frac g\beta\sum_{j\in\mathcal C}
 [\ell_j\log(1/\ell_j)-\ell_jK_j]
 +\frac g\beta\ell_0[\log(1/\ell_0)-L]
 -\frac g\beta\ell\log m.
\tag{443.17}
$$

The final error is $O(b/\beta)=o(a)$. The remainder payment is at least
$c\ell_0$, by $\ell_0\le Cb$, (443.5), and $L=o(\beta)$.

We retain the affinity losses in the critical mixed traces. If $r+s=1$
and $r,s\in\{\theta,1-\theta\}$, the contribution with high spectrum
on the empty side is at most $Ce^{sL}w_j$, by
$\rho_H^r\le9^se^{sL}\rho_H$ and $\rho^s\le I$. The low-low term is
at most $\ell=O(b)$. For the remaining term, (443.10)–(443.11) imply
$\|\rho_H-D\otimes|\widetilde\xi\rangle\langle\widetilde\xi|\|
\le C\sqrt b$. The operator Hölder bound for powers gives

$$
\|J_j\rho_H^sJ_j^*-D^s\otimes|\zeta_j\rangle\langle\zeta_j|\|
 \le Cb^{s/2}.
$$

The prefix sign factor commutes with $D$, so the reference on the right
is exactly $D^s$. Since $\operatorname{Tr}\rho_L^r\le Cb^r$, and
compression concavity preserves the positive trace against $D^s$,

$$
\begin{aligned}
q_j^s\operatorname{Tr}(\rho^rJ_j\rho^sJ_j^*)
 &\le q_j^s\ell_j^r\mathcal A_{j,r}
       +C[e^{sL}b^{1+s}+b^{1+s/2}],\\
\mathcal E_{\rm mix}
 &:=C[e^{(1-\epsilon)L}b^{1+\epsilon}+b^{1+\epsilon/2}]=o(a).
\end{aligned}
\tag{443.18}
$$

Indeed the compressed main term is at most
$\operatorname{Tr}(\Pi_j\rho_L\Pi_j)^rD^s
=\ell_j^r\mathcal A_{j,r}$. No inverse power of $D$ is used.
Moreover $\mathcal E_{\rm mix}/a\le
C\beta[e^{(1-\epsilon)L}b^\epsilon+b^{\epsilon/2}]\to0$.
Removing the denominators in the negative mixed terms in (443.7),
dropping $(1-g)w_j\ge0$, and keeping $gd_j$ exactly gives

$$
R_j/c_p\ge gd_jw_j+q_j
 -q_j^\theta\ell_j^{1-\theta}\mathcal A_{j,1-\theta}
 -q_j^{1-\theta}\ell_j^\theta\mathcal A_{j,\theta}
 -\varepsilon_j,\qquad
\sum_{\mathcal C}\varepsilon_j
 \le C(b^2+b/\beta)+\mathcal E_{\rm mix}=o(a).
\tag{443.19}
$$

Here $b^2/a\le\beta^2a\to0$. Formula (443.19) is uniform over the
moving critical window; it does not apply the bounded-cap-offset estimate
there and does not replace $d_j$ by $1-\mu$.

The cancellation of the field with its own low-block entropy is exact:

$$
\begin{aligned}
&gd_jw_j+q_j
 -q_j^\theta\ell_j^{1-\theta}\mathcal A_{j,1-\theta}
 -q_j^{1-\theta}\ell_j^\theta\mathcal A_{j,\theta}
 +\frac g\beta[\ell_j\log(1/\ell_j)-\ell_jK_j]\\
&\quad=gd_j(w_j-\ell_j)+\Phi_\theta(\ell_j,q_j)+B_j
 +(g-1)\ell_j+\frac g\beta\ell_j\log(q_j/\ell_j)
 -\frac g\beta\ell_jK_j,\\
&\Phi_\theta(x,y)=(x^\theta-y^\theta)
 (x^{1-\theta}-y^{1-\theta})\ge0.
\end{aligned}
\tag{443.20}
$$

Products containing $\ell_j\log\ell_j$ have their continuous values at
zero. The term $(g-1)\ell_j$ is $O(ab)=o(a)$.

We check the remaining two possible losses. For densities $A,D$ with
$D\ge e^{-L}I$, the scalar inequalities, for $0\le x\le e^L$ and
$r\in[\epsilon,1-\epsilon]$,

$$
x\log x-x+1\le4(1+L)(\sqrt x-1)^2,
\qquad rx+1-r-x^r\ge r(1-r)(\sqrt x-1)^2
$$

imply

$$
D(A\Vert D)\le C_K(1+L)
 [1-\operatorname{Tr}A^rD^{1-r}],\qquad D(A\Vert D)\le L.
\tag{443.21}
$$

To see the noncommutative assertion directly, diagonalize $A$ and $D$
and sum the scalar inequalities at $x=a_u/d_v$ with weights
$d_v|\langle u,v\rangle|^2$. The sums of the weights and of their
$x$ multiples are both one. The second scalar inequality follows by
differentiating in $\sqrt x$ for $x\ge1$ and using
$g_r(x)=xg_{1-r}(1/x)$ for $x\le1$, where $g_r(x)=rx+1-r-x^r$.
Thus (443.21) includes singular $A$ without a commutativity assumption.

Let $y=\ell_j/q_j$. If $1/2\le y\le2$, either coefficient
$q_j^{1-r}\ell_j^r$ is at least $\ell_j/2$. Hence (443.21) absorbs
$(g/\beta)\ell_jK_j$ into $o(1)B_j$, since $(1+L)/\beta\to0$.
Outside this interval,
$\Phi_\theta(\ell_j,q_j)\ge c\ell_j$ uniformly on $K$, for example
by $\Phi_\theta(x,y)\ge4\theta(1-\theta)(\sqrt x-\sqrt y)^2$.
The bound $K_j\le L$ then absorbs that cost into $o(1)\Phi_\theta$.
The logarithmic correction in (443.20) is nonnegative for $y\le1$.
For $1\le y\le2$ its magnitude is $O(b/\beta)=o(a)$. For $y\ge2$,
(443.14) and $\ell_j\le Cb$ give
$\log y\le\log(2C\beta R)=O(\log\beta)$, so its negative part is
$o(1)\Phi_\theta$. Thus, eventually, (443.20) is bounded below by

$$
gd_j(w_j-\ell_j)+\tfrac12\Phi_\theta(\ell_j,q_j)
 +\tfrac12B_j-O(b/\beta+ab).
\tag{443.22}
$$

It remains to bound all noncritical sites at scale $a$. Pass along an
arbitrary subsequence to one on which the finite critical set is fixed
and every noncritical true offset $v_j$ either tends to zero or stays
at least a common $\delta>0$. Denote these sets by $N_0,N_+$. For
$j\in N_+$ with $d_j\ge1/4$, (443.8) has error $O(a/\beta)=o(a)$.
For $d_j<1/4$, its error is at most
$Ce^{-3\beta/4}[1+(\beta/\delta)^N]=o(a)$. Thus
$R_j\ge cd_jw_j-o(a)$ on $N_+$.

For $j\in N_0$, separate the exact positive field $c_pgd_jw_j$ in
(443.7). By (443.10), continuity of positive powers uniformly for the
compact exponent range gives
$M_j,M'_j=|\langle\xi_\beta,J_j^F\xi_\beta\rangle|^2+o(1)$.
The literal prefix factor is exactly
$\operatorname{Tr}D^{1-\theta}P_j^SD^\theta(P_j^S)^*=1$ at each
finite parameter value, since $P_j^S$ commutes with $D$.
Furthermore

$$
\frac{1-g}{a}\to1,\qquad \frac{q_j}{a}\to0,\qquad
\frac{q_j^\theta+q_j^{1-\theta}}a\to1.
$$

Consequently, with $w_j^\xi=\langle\xi_\beta,Q_j^F\xi_\beta\rangle$,
Cauchy–Schwarz between occupied and empty sectors gives

$$
R_j\ge c_pgd_jw_j+c_pa(w_j^\xi)^2-o(a),\qquad
|\langle\xi_\beta,J_j^F\xi_\beta\rangle|^2
 \le w_j^\xi(1-w_j^\xi).
\tag{443.23}
$$

The split uses $v_j=\beta-t_j$ itself, not merely $d_j\to0$.
All mixed weights divided by $a$ are bounded in this branch; plain
convergence is therefore sufficient here.

Spectral orthogonality gives $H(\rho)=H(\rho_H)+H(\rho_L)$ exactly.
Combining (443.7), (443.13), (443.17), (443.19), (443.22) and (443.23)
yields, along the refined subsequence,

$$
\begin{aligned}
\Delta\ge{}&[1-4\alpha(3+L)]E_S+c\ell_0\\
 &+c_p\sum_{j\in\mathcal C}
 [gd_j(w_j-\ell_j)+\tfrac12\Phi_\theta(\ell_j,q_j)+\tfrac12B_j]\\
 &+c\sum_{j\in N_+}d_jw_j
 +c_p\sum_{j\in N_0}[gd_jw_j+a(w_j^\xi)^2]-o(a).
\end{aligned}
\tag{443.24}
$$

All displayed terms after the first are nonnegative. The critical and
entropy errors are bounded by
$C(b/\beta+b^2+ab)+\mathcal E_{\rm mix}=o(a)$; all remaining errors
were verified in the true-offset split. The upper bound on $\Delta$
therefore forces $E_S=o(a)$, $\ell_0=o(a)$, and every retained scalar
gap to be $o(a)$. It also forces $w_j^\xi\to0$ on $N_0$.
On every other site the bootstrap field budget gives
$w_j\le C\beta b/\delta\to0$ (or $w_j=O(b)$ on $\mathcal C$), and
$w_j^\xi-w_j=o(1)$. A finite sum of empty-bit projections then gives
$P\to|1\cdots1\rangle\langle1\cdots1|$. Equations (443.10) and
partial trace prove the asserted limit of $\sigma$. Every initial
subsequence has such a refinement, so the conclusions are global.

Finally use the actual reset. Prefix Pauli twirling and concavity of each
mixed trace give $E_F(\rho)\ge E_F^{\rm red}(\sigma)$: each prefix Pauli
conjugates the literal $P_j^S$ only by a scalar sign. Its mixed factor
on both $I/d_S$ and $D$ is one. Thus $H_F\ge0$, and the exact entropy
chain rule gives

$$
\mathfrak R_S=E_S-\alpha(D_s+I)+H_F.
\tag{443.25}
$$

By (443.6), $E_S=o(a)$ and $T=o(\beta)$ imply
$D_s,I=o(\beta a)$ and $\alpha(D_s+I)=o(a)$. For the information bound,
write $E_S=au$, $u\to0$; division by $\beta a$ gives
$u\log(1/a)/\beta+u\log(1/u)/\beta+O(u/\beta)\to0$.
Hence $\Delta_F\le\Delta+\alpha(D_s+I)=o(a)$.
Apply the lower-bound argument just established to this actual reduced
family with empty prefix and its valid upper bound $o(a)$; it gives
$\Delta_F\ge-o(a)$. Consequently $\Delta_F=o(a)$, and (443.25) gives
$-o(a)\le\mathfrak R_S\le\Delta-\Delta_F=o(a)$ and $H_F=o(a)$.
This proves (443.4). $\square$

**Corollary 443.2 (spectral low weight and entropy of the actual fast marginal).**
Under Theorem 443.1 the actual $\sigma=\rho_F$ has an eventually simple
top eigenvalue. With $z=1-\lambda_{\max}(\sigma)$ and $Q=\sum_Fq_j$,

$$
z=Q+o(\sqrt{ab}),\qquad
S(\sigma)=\sum_Ft_jq_j+o(\beta\sqrt{ab}).
\tag{443.26}
$$

A more informative entropy identity, valid under the same hypotheses, is

$$
\begin{aligned}
S(\sigma)&=z\log(1/b)+O(b),\\
S(\sigma)-\sum_Ft_jq_j
 &=\log(1/b)(z-Q)+O(b).
\end{aligned}
\tag{443.27}
$$

**Proof.** Use the empty-prefix rerun on the actual $\sigma$, with the
same actual cap and upper bound $\Delta_F=o(a)$. It yields $z=O(b)$.
Now $\rho_H=(1-z)P$, $\ell=z$, $D=1$, $h=L=0$; each active block in
(443.15) is one dimensional, so $K_j=B_j=0$. To make the exact reduced
lower bound explicit, the physical identities are

$$
\begin{aligned}
D(\sigma\Vert D_F)
 &=-S(\sigma)+\sum_F[t_j\operatorname{Tr}\sigma Q_j^F+\log(1+q_j)],\\
\Delta_F(\sigma)&=\alpha S(\sigma)+\sum_FR_j^{\rm red}(\sigma),
\end{aligned}
\tag{443.28}
$$

where $R_j^{\rm red}$ is exactly (443.7) for $\sigma,J_j^F$.
For the actual spectral low matrix and its pinching, (443.17) gives the
following finite-parameter lower bound, before any asymptotic error or
local cancellation:

$$
\frac{\Delta_F}{c_p}\ge
 -\frac g\beta(1-z)\log(1-z)
 +\frac g\beta\left[
 \sum_{j\in\mathcal C}\ell_j\log(1/\ell_j)
 +\ell_0\log(1/\ell_0)-z\log m\right]
 +\sum_F\frac{R_j^{\rm red}}{c_p}.
\tag{443.29}
$$

This retains the full physical entropy. The high term is exact; the only
pinching allowance is $z\log m$, and the remainder conditional entropy
was dropped with its correct nonnegative sign. Thus (443.24) in this
rerun retains the unused low-spectral entropy payment $c\ell_0$ and
all critical gaps. Noncritical remainders are bounded below by $-o(a)$
using precisely (443.23) and the $N_+$ estimate, regardless of their
occupation rate. It follows that

$$
\ell_0=z-\sum_{\mathcal C}\ell_j=o(a),\qquad
\sum_{\mathcal C}\Phi_\theta(\ell_j,q_j)=o(a).
\tag{443.30}
$$

These statements hold globally by the same subsequence argument.
For $x,y\ge0$ one has the quantitative gap

$$
\Phi_\theta(x,y)\ge
 \theta(1-\theta)\frac{(x-y)^2}{\max(x,y)},
\tag{443.31}
$$

with zero contribution at $x=y=0$. For $x>y>0$, integrate each
power derivative on $[y,x]$ and bound it below by its value at $x$;
symmetry and continuity give the other cases. Cauchy–Schwarz therefore
implies

$$
\left|\sum_{\mathcal C}(\ell_j-q_j)\right|^2
 \le\frac{z+Q}{\theta(1-\theta)}
       \sum_{\mathcal C}\Phi_\theta(\ell_j,q_j)
 \le Cb\sum_{\mathcal C}\Phi_\theta(\ell_j,q_j)=o(ab).
\tag{443.32}
$$

Empty critical sets and zero terms need no division. Since
$\sum_{F\setminus\mathcal C}q_j=O(a/\beta)=o(a)$ and
$a\le\sqrt{ab}$, (443.30)–(443.32) prove $z-Q=o(\sqrt{ab})$.
This is an estimate of spectral $z$ from the unused entropy and critical
gaps, not an inference from near-cap occupation.

Every low eigenvalue is at most $Cb$ in fixed dimension. Writing each as
$b$ times a bounded number, with $0\log0=0$, gives
$S(\sigma)=z\log(1/b)+O(b)$; the top-eigenvalue contribution is $O(z)$.
Moreover $q_j\le b$ and

$$
\sum_F[t_j-\log(1/b)]q_j
 =\sum_Fq_j\log(b/q_j)=O(b),
$$

because $x\log(1/x)$ is bounded on $[0,1]$. This proves (443.27).
Finally $\log(1/b)=O(\beta)$ and
$b/(\beta\sqrt{ab})=\sqrt R/\beta\to0$, so (443.26) follows. $\square$

For calibration, the exact Gibbs density $D\otimes D_F$ has every literal
signed energy and its deficit equal to zero, while
$1-\lambda_{\max}(D_F)=Q+O(b^2)$ and
$S(D_F)=\sum_Ft_jq_j+O(b+\beta b^2)$. Thus the actual fast entropy
may be of order $\beta b$. When $R$ is bounded, (443.26) recovers the
$o(a)$ and $o(\beta a)$ errors of §442. For unbounded $R$, the claimed
errors are exactly those in (443.26)–(443.27). The full finite-temperature signed Wu positivity question remains open.

## 追加锚（本行以下为增补区）
