# Ordinary Petz marginal noise and boundary testing — continuation X

> **Permanent source contract.** The atomizer is `generic-v1`. This
> manuscript is a reference input containing ordinary mathematical
> proofs and finite computational checks. Formalization and freezing are
> recorded in the main repository. Once published, its existing text
> and numbering remain fixed; additions and corrections follow the
> final append anchor in new numbered sections.

This volume begins at §762. Its physical model, root-projection variance,
entropy-tail criterion and three-label decoder authority are those of
[Continuation IX, §§754–756](https://github.com/the-omega-institute/trureturing-source-theories/blob/87f4ef7fb7dc0c993ba217ffdec70c8dc479c1db/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_IX.md#754-the-sharp-entropy-envelope-for-actual-cell-decoding),
at immutable Theory revision `87f4ef7fb7dc0c993ba217ffdec70c8dc479c1db`.
Continuation IX ends at §761; none of its sections is replaced here.
The main-library pin is `b998d096698276e072f2952749bac47d03849c46`, with
mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679` as recorded in that
main commit's manifest. All logarithms are natural. Entropies and scores
are in nats, likelihood variances in squared nats, and statistical distance
is one half of trace norm. These are ordinary analytic proofs; the pins
are provenance, not a claim of new kernel verification.

## 762. The complete finite entropy, root-variance and likelihood-variance surface

Keep exactly the faithful two-qubit experiment of (754.7)–(754.8):
$$
\begin{aligned}
 P&=\operatorname{diag}(3/4,1/4),&
 Q&=\operatorname{diag}(1/4,3/4),&
 B(p)&=\operatorname{diag}(1-p,p),\\
 \rho(p)&=P\otimes B(p),&
 \sigma(w)&=Q\otimes B(w),&
 C&=\operatorname{Tr}_E,\\
 D_w(X)&=X\otimes B(w),&
 Y(w)&=D_wC\rho=P\otimes B(w).
\end{aligned}                                                    \tag{762.1}
$$
At every finite index, $0<p,w<1$. The environmental encoder merges its two
labels. Direct substitution in the ordinary, zero-rotation Petz formula
for $C$ and $\sigma(w)$ gives literally $D_w$. In particular
$D_wC\sigma=\sigma$, $C\rho=CY=P$, and $C\sigma=Q$. Thus the retained
marginals remain fixed, distinct and faithful. We use both physical pairs
$(\rho,\sigma)$ and $(Y,\sigma)$ with this same reference; the removed
pair is $(\rho,Y)$.

Define the actual removed entropy, affinity, root-projection variance,
one-copy score parameters, and removed log-likelihood variance by
$$
\begin{aligned}
 d&=D(\rho\Vert\sigma)-D(P\Vert Q)
   =D(\rho\Vert Y)=D(B(p)\Vert B(w)),\\
 A&=\sqrt{pw}+\sqrt{(1-p)(1-w)},\qquad V=1-A^2,\\
 c&=\log\frac{1-p}{1-w},\qquad
 \ell=\log\frac{p(1-w)}{w(1-p)},\qquad
 W=p(1-p)\ell^2.
\end{aligned}                                                    \tag{762.2}
$$
Here $V$ is the root-projection variance of §754; it is not $W$. For a row
of $N$ copies and $K\sim\operatorname{Bin}(N,p)$, the removed score is
$$
 S_N=Nc+\ell K,\qquad \mathbb E_\rho S_N=Nd,
 \qquad\operatorname{Var}_\rho S_N=NW.                 \tag{762.3}
$$
The full $\rho:\sigma$ score adds an independent retained score $T_N$.
Its retained mean and variance per copy are exactly
$$
 D_0=D(P\Vert Q)=\frac{\log3}{2},\qquad
 v_0=\operatorname{Var}_P\log(P/Q)=\frac34(\log3)^2.
                                                               \tag{762.4}
$$
For example $T_N=(2J-N)\log3$ with $J\sim\operatorname{Bin}(N,3/4)$.
The full variance is $N(v_0+W)$; bounded $NW$ below always refers to the
removed score, not to this full variance.

**Theorem 762.1 (complete finite triple classification).** Suppose all three
limits
$$
 \lambda=\lim_{N\to\infty}Nd_N,\qquad
 z=\lim_{N\to\infty}NV_N,\qquad
 u=\lim_{N\to\infty}NW_N
                                                               \tag{762.5}
$$
are finite. Set
$$
 F(t)=\frac{t}{1-e^{-t/2}},\quad F(0)=2,\qquad
 G(t)=\frac{t-1+e^{-t}}{(1-e^{-t/2})^2},\quad G(0)=2.
                                                               \tag{762.6}
$$
Both functions are strictly increasing on $\mathbb R$, with endpoint
values $F(-\infty)=0$, $G(-\infty)=1$, and $F(+\infty)=G(+\infty)=+\infty$.
The set of attainable finite triples, in the order $(\lambda,z,u)$, is
exactly
$$
 \{(0,0,u):u\geq0\}
 \ \cup\
 \{(zG(t),z,zF(t)^2):z>0,\ -\infty\leq t<+\infty\}.
                                                               \tag{762.7}
$$
For $z>0$, the values of $z,u$ uniquely determine $\lambda$. The Gaussian
line is $u=4z$, $\lambda=2z$; the endpoint $u=0$, $z>0$ has $\lambda=z$.
In particular bounded limiting removed variance rules out every
$(\lambda,0)$ with $\lambda>0$ from the larger two-coordinate region
of Theorem 756.1.

**Proof.** The exact identity
$$
 V=\bigl(\sqrt{p(1-w)}-\sqrt{w(1-p)}\bigr)^2          \tag{762.8}
$$
implies that $V\to0$ forces $p-w\to0$. Extract a subsequence with a common
limit of $p,w$. At an interior limit, Taylor expansions, uniform on compact
interior intervals, give
$$
 d\sim\frac{(p-w)^2}{2w(1-w)},\qquad
 V\sim\frac{(p-w)^2}{4w(1-w)},\qquad
 W\sim\frac{(p-w)^2}{w(1-w)}.                       \tag{762.9}
$$
When $z>0$ this gives $\lambda=2z,u=4z$. A common limit at one reduces
to a limit at zero by complementing both environmental bits; the three
quantities and the score laws are invariant under this simultaneous
relabeling.

At a common zero limit put $a_N=Np$, $b_N=Nw$ and $t_N=\log(p/w)$.
Conjugating the two square-root differences in (762.8) shows, uniformly
in their ratio,
$$
 NV=(\sqrt{a_N}-\sqrt{b_N})^2(1+o(1)).              \tag{762.10}
$$
Indeed the ratio of the unsquared differences is
$(\sqrt p+\sqrt w)/(\sqrt{p(1-w)}+\sqrt{w(1-p)})\to1$.
Pass to a further subsequence with an extended-real limit for $t_N$.
If $t_N\to t\ne0$ is finite and $z>0$, then
$$
 a_N\to a=\frac{z}{(1-e^{-t/2})^2},\qquad
 b_N\to b=ae^{-t},\qquad
 Nd\to at+b-a=zG(t),\quad NW\to at^2=zF(t)^2.
                                                               \tag{762.11}
$$
The complementary probabilities contribute $b-a$ to the entropy limit.
If $t_N\to0$, expansion in $(p-w)/w\to0$, including the complementary
term, gives $d/V\to2$ and $W/V\to4$ whenever $NV\to z>0$.
If $t_N\to+\infty$, (762.10) forces $a_N\to z$ and $NW\to+\infty$,
which is excluded. If $t_N\to-\infty$, it forces $b_N\to z$,
$a_N=b_Ne^{t_N}\to0$, and $a_Nt_N^2,a_Nt_N\to0$. Hence $u=0$,
$\lambda=z$. For $z=0$, the finite inequality (764.5) below gives
$\lambda=0$ whenever $NW$ stays bounded.

To check uniqueness and the analytic endpoints, write $x=e^{-t/2}$.
Away from zero the numerator determining the sign of $F'(t)$ is
$1-e^{-t/2}(1+t/2)>0$. Also
$$
 \frac{dG}{dx}=\frac{2(x-x^{-1}-2\log x)}{(1-x)^3}<0
 \quad(x\ne1).                                      \tag{762.12}
$$
The numerator inside the parentheses vanishes at one and has derivative
$(x-1)^2/x^2$. The continuous expansions are
$F(t)=2+t/2+O(t^2)$ and $G(t)=2+t/3+O(t^2)$.
As $t\to-\infty$ their limits are $0,1$; as $t\to+\infty$ they are
asymptotic to $t,t-1$. Strict monotonicity of $F$ now fixes $t$ from
$u/z$ and fixes $\lambda$ on every subsequence. This also covers sequences
whose probabilities have no common limit before subsequence extraction.

For attainment with $z>0$ and finite $t\ne0$, use $p=a/N,w=b/N$ from
(762.11). At $t=0$, use $w=1/2,p=1/2+\sqrt{z/N}$. At $t=-\infty$,
use $p=N^{-2},w=z/N$. For $(0,0,u)$ with $u>0$, use
$$
 p=N^{-2},\qquad w=p\exp(-\sqrt{uN});\qquad
 NV\sim N^{-1},\quad Nd\sim\sqrt{u/N},\quad NW\to u.
                                                               \tag{762.13}
$$
For $u=0$, use $p=N^{-3},w=2N^{-3}$. Replace only finitely many early
indices by distinct interior probabilities when necessary. Every
realization has the exact $P,Q,C,D_w,Y$ of (762.1), and the three physical
labels are faithful and eventually distinct. $\square$

## 763. Likelihood laws and the operational three-label limits

For (762.1), let $\tau_N$ be the error of the matched product decoder on
the source and let $\delta_N$ be the optimal common reverse deficiency:
$$
\begin{aligned}
 \tau_N&=\tfrac12\|\rho_N^{\otimes N}-Y_N^{\otimes N}\|_1
       =\operatorname{TV}(\operatorname{Bin}(N,p_N),
                          \operatorname{Bin}(N,w_N)),\\
 \delta_N&=\inf_{\mathcal K\ {\rm CPTP}}
   \max_{X\in\{\rho_N,\sigma_N,Y_N\}}
    \tfrac12\|\mathcal K((CX)^{\otimes N})-X^{\otimes N}\|_1.
\end{aligned}                                                    \tag{763.1}
$$
The infimum permits arbitrary joint reverse channels on the retained row.
Theorem 756.1 gives the exact finite bounds
$$
 \frac{\tau_N}{2}\leq\delta_N\leq\frac{\tau_N}{2}+e^{-N/8}.
                                                               \tag{763.2}
$$
For clarity, the lower bound uses $C\rho=CY=P$. For the upper bound,
measure the retained diagonal string and classify its zero frequency
against $1/2$. On the $P$ branch preserve that string and attach one fair
mixture of the two **entire** environmental product laws; on the $Q$
branch attach $B(w)^{\otimes N}$. Each retained classification error is
at most $e^{-N/8}$. The midpoint has distance $\tau_N/2$ from either
endpoint. This is one common CPTP channel for the three whole-row labels,
not a per-site mixture or a restriction to environment-only reversal.

**Theorem 763.1 (all finite-triple operational limits).** For every sequence
with a finite triple as in Theorem 762.1 the following conclusions hold.

If $z>0$, $0<u<\infty$ and $u\ne4z$, let $t\ne0$ and $a,b$ be as in
(762.11). Under the source and the benchmark respectively,
$$
 S_N\ \Rightarrow\ t\operatorname{Pois}(a)+b-a,
 \qquad
 S_N\ \Rightarrow\ t\operatorname{Pois}(b)+b-a.
                                                               \tag{763.3}
$$
In particular $S_N-Nd_N\Rightarrow t(\operatorname{Pois}(a)-a)$ under
the source, and
$$
 \tau_N\to\operatorname{TV}(\operatorname{Pois}(a),\operatorname{Pois}(b)),
 \qquad
 \delta_N\to\tfrac12\operatorname{TV}(\operatorname{Pois}(a),
                                      \operatorname{Pois}(b)).  \tag{763.4}
$$
If $z>0$ and $u=4z$, then
$$
\begin{aligned}
 S_N&\Rightarrow\mathcal N(2z,4z) &&\text{under the source},\\
 S_N&\Rightarrow\mathcal N(-2z,4z)&&\text{under the benchmark},\\
 \tau_N&\to2\Phi(\sqrt z)-1,&
 \delta_N&\to\Phi(\sqrt z)-\tfrac12.
\end{aligned}                                                    \tag{763.5}
$$
If $z>0$ and $u=0$, then under the source $S_N\to z$ in $L^2$, and
$$
 \tau_N\to1-e^{-z},\qquad\delta_N\to\frac{1-e^{-z}}2. \tag{763.6}
$$
There is no finite real benchmark score limit in this case: benchmark
nonzero rare counts have scores escaping to $-\infty$.
If $z=0$ and $u<\infty$, then $\tau_N,\delta_N\to0$ and
$S_N\to0$ in source probability, even when $u>0$.

**Proof.** In the non-Gaussian case the necessity proof forces the same
finite rare intensities $a,b$ on every subsequence, after a simultaneous
bit complement if needed. The count laws converge in total variation to
their Poisson laws: each fixed mass converges, and the first moments give
uniform tail truncation. Also $\ell\to t$ and $Nc\to b-a$. This proves
(763.3)–(763.4), including the assertion for arbitrary sequences rather
than just the displayed realizations.

On the Gaussian line the maximal centered one-copy removed score tends
to zero in every interior or boundary-local subsequence. The total source
variance tends to $4z$; under the benchmark the total variance does too,
while its mean tends to $-2z$. The bounded-increment triangular CLT gives
the two normal laws. The likelihood is monotone in the count, so the
zero-score threshold has standardized positions $-\sqrt z,+\sqrt z$.
Equivalently use
$\tau_N=\mathbb E_\rho(1-e^{-S_N})_+$ and the bounded continuous function
$(1-e^{-s})_+$ in the source normal limit. Either calculation yields
(763.5), followed by (763.2).

At $u=0,z>0$, the rare intensities tend to $0,z$, respectively. The
source count tends to zero and the benchmark count to $\operatorname{Pois}(z)$;
its zero mass is exactly the limiting overlap $e^{-z}$. The source mean
and variance converge to $z,0$, proving $L^2$ convergence and (763.6).
At $z=0$, the matched criterion of §755 gives $\tau_N\to0$.
Faithfulness gives the exact identity
$$
 \mathbb E_\rho|1-e^{-S_N}|=2\tau_N.                \tag{763.7}
$$
On $|S_N|>\epsilon$ the integrand is bounded below by the positive
constant $\min(1-e^{-\epsilon},e^\epsilon-1)$. Thus $S_N\to0$ in
probability. The construction (762.13) has variance tending to $u$ despite
this probability limit: its squared scores fail uniform integrability
when $u>0$. Bounded total variance alone is not a triangular CLT
hypothesis. $\square$

The Poisson pair distances, Gaussian distance formula and endpoint
(763.6) are inherited mechanisms of §756. Their placement on the complete
three-coordinate surface, and the score-law classification for every
sequence with those coordinates, are the additions here.

## 764. Covariance control and the sharp bounded-variance entropy frontier

This section first returns to the broader actual-cell setting of §§754–755,
including supported, noncommuting sources. Write $\bar\rho=DC\rho$ and
use exactly its pairwise Nussbaum–Szkoła overlap laws
$$
 a_{ij}=r_i|\langle u_i,v_j\rangle|^2,\qquad
 b_{ij}=s_j|\langle u_i,v_j\rangle|^2
                                                               \tag{764.1}
$$
from spectral resolutions of $\rho,\bar\rho$. Source support is contained
in decoded support. On positive source atoms set $L=\log(a/b)$, and set
$$
 d=\mathbb E_aL=D(\rho\Vert\bar\rho),\qquad
 W=\operatorname{Var}_aL
   =\operatorname{Tr}\rho(\log\rho-\log\bar\rho-dI)^2,
 \qquad A=\sum_{ij}\sqrt{a_{ij}b_{ij}}>0.            \tag{764.2}
$$
Logarithms are taken on the relevant supports; zero source atoms do not
enter source expectations. Expanding the square and tracing its spectral
cross terms proves the variance identity without commutation.

**Theorem 764.1 (overlap covariance bound).** Every such finite pair obeys
$$
 d\leq-2\log A+\sqrt{W(A^{-2}-1)}.                 \tag{764.3}
$$
For an actual-cell triangular row, writing $u_N=NW_N$, $z_N=NV_N$, it follows
that
$$
 Nd_N\leq-2N\log(1-V_N)
       +\sqrt{u_Nz_N\frac{2-V_N}{(1-V_N)^2}}.        \tag{764.4}
$$
Consequently bounded $NW_N$ and matched recovery $\tau_N\to0$ imply
$Nd_N\to0$ throughout this actual-cell scope, and hence
$NT_{M,N}\to0$ for every fixed $M>0$ in §755.
On the specific two-qubit family the stronger finite bound is
$$
 Nd_N\leq-N\log(1-V_N)+\sqrt{\frac{u_Nz_N}{1-V_N}}.  \tag{764.5}
$$
If $z_N\to0$ and $\limsup u_N\leq K<\infty$, then
$$
 \limsup_{\substack{N\to\infty\\ z_N>0}}
 \frac{Nd_N}{\sqrt{z_N}}\leq\sqrt K.                \tag{764.6}
$$
Indices with $z_N=0$ have $d_N=0$. For every $K>0$ the leading constant
one in (764.6) is attained within the faithful fixed-marginal family.

**Proof.** Put $f=e^{-L/2}$, $h=-2\log A$ and
$q_{ij}=\sqrt{a_{ij}b_{ij}}/A$. Then
$\mathbb E_af=A$ and $\mathbb E_af^2\leq1$; the inequality allows decoded
mass outside positive source atoms. Jensen gives $d\geq h$, while
$$
 0\leq D(q\Vert a)=-\tfrac12\mathbb E_qL-\log A
 \quad\Longrightarrow\quad\mathbb E_qL\leq h.
$$
Thus $\operatorname{Cov}_a(L,f)=A(\mathbb E_qL-d)\leq A(h-d)$.
Cauchy–Schwarz and $\operatorname{Var}_af\leq1-A^2$ give (764.3).
Apply it at one copy and multiply by $N$:
$$
 Nd_N\leq-2N\log A_N
   +\sqrt{(NW_N)N(A_N^{-2}-1)}.                    \tag{764.7}
$$
Here $A_N$ denotes the one-copy affinity in row $N$, not a tensor-product
affinity. This is at least as strong as applying (764.3) to the entire
product: $A_N^{-2N}-1\geq N(A_N^{-2}-1)$.
The cell inequality $A_N\geq1-V_N$ of (754.5) gives (764.4).
The matched criterion is $\tau_N\to0$ if and only if $z_N\to0$, so both
terms in (764.4) vanish when $u_N$ is bounded. The spectral-tail conclusion
then follows from $T_{M,N}\leq d_N$; this is a sufficient condition for
entropy preservation, not a replacement for the necessary and sufficient
criterion of §755.

For (762.1), $A_N^2=1-V_N$ exactly, proving (764.5).
Divide by $\sqrt{z_N}$ and use
$-N\log(1-V_N)=z_N(1+o(1))$ to obtain (764.6).
Take $p=N^{-2},w=p\exp(-\sqrt{KN})$ in (762.13). It gives
$NW\to K$ and $Nd/\sqrt{NV}\to\sqrt K$, proving sharpness.
No sharpness claim is made for the $\sqrt2$ coefficient implicit in the
broader cell estimate. $\square$

**Theorem 764.2 (exact finite-limit frontier).** Fix $z>0$ and $K\geq0$.
The largest limiting entropy $\lambda$ among the finite triples of
(762.1) with $NV\to z$ and $\lim NW\leq K$ is
$$
 \Lambda(z,K)=zG\!\left(F^{-1}\!\left(\sqrt{K/z}\right)\right).
                                                               \tag{764.8}
$$
At $K=0$ use $F^{-1}(0)=-\infty$, so $\Lambda(z,0)=z$.
The frontier is attained, and $\Lambda(z,4z)=2z$. The same upper bound
holds when only $\limsup NW\leq K$ is specified and $Nd$ has a limit.
For fixed $K>0$, in the iterated limit of triangular limits followed by
$z\downarrow0$, with $s=\sqrt{K/z}$,
$$
 \Lambda(z,K)=\sqrt{Kz}-z+O(zs e^{-s/2}).             \tag{764.9}
$$

**Proof.** Both $F,G$ strictly increase. The surface (762.7) therefore
puts the maximum at $F(t)=\sqrt{K/z}$, including its $K=0$ endpoint,
and its explicit realizations attain it. For a limsup bound extract a
convergent variance subsequence; (764.5) bounds the entropy, and the
same classification applies. As $s\to\infty$,
$F^{-1}(s)=s+O(se^{-s/2})$ and $G(t)=t-1+O(te^{-t/2})$, proving
(764.9). The correction $-z$ concerns this exact limiting frontier; it
is not a uniform second-term assertion for arbitrary finite-$N$ paths.
The uniform leading statement is (764.6). $\square$

The scaling by $N$ is essential. For any $\lambda>0$, the faithful choice
$$
 p=N^{-2},\qquad w=p e^{-\lambda N}
$$
has $Nd\to\lambda$, $NV\to0$, and $W\to\lambda^2$ but $NW\to\infty$.
This is the entropy escape already present at the lower edge in §756.
Bounded one-copy $W$ does not suffice. Bounded $NW$ without matched
convergence does not suffice either, as any $z>0$ finite triple shows.

## 765. A hidden entropy shift and the actual fixed-error Stein optimum

Fix $c_*>0$. Model M0 uses, at every $N\geq2$,
$$
 p_N=N^{-2},\qquad w_N=p_N e^{-c_*N^{3/2}},           \tag{765.1}
$$
with precisely (762.1). The same $\sigma(w_N)$ is the alternative for
both the original $(\rho,\sigma)$ and the recovered $(Y,\sigma)$
experiment. Exact positivity of $w_N$ is part of the definition.
A union bound and direct score calculation give
$$
\begin{aligned}
 \tau_N&\leq N(p_N+w_N)=O(N^{-1}),&\delta_N&\to0,\\
 Nd_N&=c_*\sqrt N+o(1),&NV_N&\sim N^{-1},&
 NW_N&\sim c_*^2N^2.
\end{aligned}                                                    \tag{765.2}
$$
On $K=0$, whose source probability is $1-O(N^{-1})$, the removed score
is $Nc_N=O(N^{-1})$. It vanishes in source probability, while its mean
is asymptotic to $c_*\sqrt N$.

**Theorem 765.1 (entropy-centered spectrum separation).** Write $L_N$ and
$L_N^Y$ for the full original and recovered scores, under their respective
source laws. Then
$$
 \frac{L_N-\mathbb E_\rho L_N}{\sqrt N}
       \Rightarrow\mathcal N(-c_*,v_0),\qquad
 \frac{L_N^Y-\mathbb E_Y L_N^Y}{\sqrt N}
       \Rightarrow\mathcal N(0,v_0).                \tag{765.3}
$$
The limiting Kolmogorov distance between these centered laws is exactly
$$
 2\Phi\!\left(\frac{c_*}{2\sqrt{v_0}}\right)-1>0.   \tag{765.4}
$$

**Proof.** Add the retained CLT to
$S_N/\sqrt N\to0$ in probability and subtract
$\mathbb E S_N/\sqrt N\to c_*$. The limiting CDF difference is
$\Phi((x+c_*)/\sqrt{v_0})-\Phi(x/\sqrt{v_0})$; its maximum occurs at
$x=-c_*/2$ and equals (765.4). Convergence to continuous CDFs is uniform,
so this is also the limit of the finite-$N$ Kolmogorov distances.
There is no conflict with zero finite-$N$ centered means: uniform
integrability fails. $\square$

To pass from this spectrum observation to an actual optimal testing
statement, an effect accepts the null. Define
$$
 \beta_N(\alpha)=\min_{0\leq T\leq I\,:
          \,1-\operatorname{Tr}(T\rho_N^{\otimes N})\leq\alpha}
          \operatorname{Tr}(T\sigma_N^{\otimes N}),\qquad
 H_N(\alpha)=-\log\beta_N(\alpha),                  \tag{765.5}
$$
and use superscript $R$ for the retained $P^{\otimes N}:Q^{\otimes N}$
experiment. Dephasing preserves all costs, so arbitrary collective
quantum effects reduce exactly to classical effects in these models.

**Lemma 765.2 (exact all-zero conditioning squeeze).** For every $p,w$,
put $\pi_p=(1-p)^N$, $\pi_w=(1-w)^N$. For $0<\alpha<\pi_p$,
$$
 \pi_w\,\beta_N^R(\alpha/\pi_p)
       \leq\beta_N(\alpha)\leq\beta_N^R(\alpha).
                                                               \tag{765.6}
$$

**Proof.** On the environmental all-zero word, average the dephased full
effect to obtain a retained effect. Its conditional null rejection is at
most $\alpha/\pi_p$, and the alternative mass of this slice is $\pi_w$.
Discarding the other nonnegative alternative costs gives the lower bound.
Ignoring the environment gives the upper bound. In exponent form,
$$
 H_N^R(\alpha)\leq H_N(\alpha)
    \leq H_N^R(\alpha/\pi_p)-\log\pi_w.             \tag{765.7}
$$
In particular the signs and normalization of both conditioning factors
are fixed. $\square$

Model M1 is genuinely composite: take the two distinct whole-row nulls
$$
 \rho_{1,N}=P\otimes B(N^{-2}),\qquad
 \rho_{2,N}=P\otimes B(2N^{-2}),\qquad
 \sigma_N=Q\otimes B(w_N),                         \tag{765.8}
$$
with $w_N$ from (765.1). Its type I cost is the maximum rejection over
the two null powers; its type II cost uses the single displayed
alternative. Each compressed null is $P$ and the same $D_w$ decodes
both to $Y=P\otimes B(w_N)$. The lower bound in (765.6) holds for each
null separately, and its upper bound holds simultaneously by ignoring
$E$. This is a two-null/one-alternative whole-row experiment; convexifying
these whole-row null powers does not change either cost. Per-copy
adversarial switching is a different experiment.

**Theorem 765.3 (fixed-error optimum and its hidden center shift).** For every
fixed $\epsilon\in(0,1)$, both M0 and M1 have the actual optimum
$$
 H_N(\epsilon)=ND_0+\sqrt{Nv_0}\,\Phi^{-1}(\epsilon)
                         +o(\sqrt N).              \tag{765.9}
$$
Their respective actual entropy centers are
$$
\begin{aligned}
 D(\rho_N^{\otimes N}\Vert\sigma_N^{\otimes N})
     &=ND_0+c_*\sqrt N+o(\sqrt N) &&\text{in M0},\\
 \min_{i=1,2}D(\rho_{i,N}^{\otimes N}\Vert\sigma_N^{\otimes N})
     &=ND_0+c_*\sqrt N+o(\sqrt N) &&\text{in M1}.
\end{aligned}                                                    \tag{765.10}
$$
Thus, at these entropy centers, both optimal second-order coefficients
are $\sqrt{v_0}\Phi^{-1}(\epsilon)-c_*$. The recovered experiment has
center $ND_0$ and coefficient $\sqrt{v_0}\Phi^{-1}(\epsilon)$.
The fixed first-order testing rate remains $D_0$.

**Proof.** The retained CLT gives
$H_N^R(\epsilon)=ND_0+\sqrt{Nv_0}\Phi^{-1}(\epsilon)+o(\sqrt N)$.
For a direct threshold proof, a score $L$ satisfies
$$
 \beta\leq e^{-A}\quad\text{if }\Pr_P(L<A)\leq\epsilon,
 \qquad
 \beta\geq e^{-A}\bigl(\Pr_P(L\leq A)-\epsilon\bigr)
                                                               \tag{765.11}
$$
for the optimum in the second inequality whenever its bracket is positive.
Place $A$ on either side of the limiting normal quantile and shrink the
separation. This proof also covers moving errors tending to $\epsilon$
by monotone bracketing and continuity of $\Phi^{-1}$.
In M0 and for each null in M1, $\pi_p\to1$, $\pi_w\to1$ and
$-\log\pi_w=o(1)$. The squeeze proves (765.9) for the true full optima.
The second null has removed entropy $2c_*\sqrt N+o(\sqrt N)$; the
first has $c_*\sqrt N+o(\sqrt N)$, proving (765.10). $\square$

If $Y$ is included, M1 has four physical labels. Formula (763.2) applies
separately to each specified three-label triple; it is not a four-label
midpoint formula. Nevertheless $D_w^{\otimes N}$ itself has error
$O(N^{-1})$ on all four labels, exactly recovers the reference and $Y$,
and therefore proves vanishing common deficiency on that set.
A small simulation error controls bounded testing risks at common error
levels. It does not control an unbounded logarithm's mean or justify
replacing one actual entropy center by another.

## 766. Optimal exponentially vanishing type I in the matched-recovery regime

Let $r_N\to\infty$ with $r_N=o(N)$, and define
$$
 \alpha_N=e^{-r_N},\qquad b_N=\sqrt{Nr_N},\qquad
 p_N=N^{-2},\qquad w_N=p_N e^{-c_*Nb_N}.             \tag{766.1}
$$
Use either the binary null $P\otimes B(p_N)$, or the two whole-row nulls
$P\otimes B(p_N)$ and $P\otimes B(2p_N)$, against the single common
alternative $Q\otimes B(w_N)$. These are new triangular choices of
parameters in (762.1), not the parameters of M2 in §767.
All states are faithful; the ordinary decoder, fixed $P,Q$, and benchmark
are unchanged. The product decoder error is still $O(N^{-1})$ on each
null, and the common deficiency on the displayed finite label set tends
to zero.

**Theorem 766.1 (attained optimal moderate expansion).** At the exact budget
$\alpha_N$, the binary and the displayed composite optimum both obey
$$
\begin{aligned}
 H_N(\alpha_N)&=ND_0-\sqrt{2v_0}\,b_N+o(b_N),\\
 \min_i D(\rho_{i,N}^{\otimes N}\Vert\sigma_N^{\otimes N})
      &=ND_0+c_*b_N+o(b_N),\\
 \frac{H_N(\alpha_N)-\min_i D(\rho_{i,N}^{\otimes N}\Vert
                                  \sigma_N^{\otimes N})}{b_N}
      &\longrightarrow-\sqrt{2v_0}-c_*.
\end{aligned}                                                    \tag{766.2}
$$
The minimum has one term in the binary case. The recovered optimum has
coefficient $-\sqrt{2v_0}$ at center $ND_0$.

**Proof.** For each fixed $a>0$, the retained score satisfies
$$
 \log\Pr_P\{T_N-ND_0\leq-a\sqrt{Nr_N}\}
       =-\frac{a^2}{2v_0}r_N+o(r_N).                \tag{766.3}
$$
Here is a proof that also covers arbitrarily slowly growing $r_N$.
The threshold corresponds to a retained zero frequency
$q_N=3/4-a\sqrt{r_N/N}/(2\log3)$, up to lattice rounding. Chernoff
bounds give the upper bound with exponent $ND(B(q_N)\Vert B(3/4))$.
For the lower bound tilt to the Bernoulli law of parameter $q_N$ and
sum a window of width a fixed positive multiple of $\sqrt N$ immediately
below its mean. Its tilted probability is bounded below, by the binomial
CLT, while the log change of density across the window is $O(\sqrt{r_N})$.
Taylor expansion gives
$$
 ND(B(q_N)\Vert B(3/4))
  =\frac{a^2}{2v_0}r_N+O(r_N^{3/2}/\sqrt N).
$$
Both this Taylor remainder and the tilted-window error are $o(r_N)$.
Lattice rounding is harmless. This avoids an $O(\log N)$ single-mass
error, which would not suffice for slowly growing $r_N$.

Take the score threshold $ND_0-(1+\eta)\sqrt{2v_0}\,b_N$, for fixed
$\eta>0$. Its null rejection is below $\alpha_N$ for all sufficiently
large $N$, so (765.11) gives the achievable retained exponent bound.
For the converse use $A=ND_0-(1-\eta)\sqrt{2v_0}\,b_N$ in the second
inequality of (765.11). Its lower-tail probability is exponentially
larger than $\alpha_N$, and the logarithm of the bracket has size
$O(r_N)=o(b_N)$. Let $\eta\downarrow0$. Feasible thresholds with
$\eta=\eta_N\downarrow0$ can be chosen by a diagonal argument, so the
coefficient is attained by actual tests, not merely bounded.

For either original null, $\log\pi_p=O(N^{-1})$ and
$-\log\pi_w=o(1)$. Replacing $\alpha_N$ by $\alpha_N/\pi_p$ changes
its negative logarithm to $r_N+\log\pi_p=r_N+o(1)$.
The exact squeeze (765.6) therefore transfers both sides of the retained
optimal expansion, including the composite converse, with no comparison
of the absolute simulation error to $\alpha_N$.
Finally $\log(p_N/w_N)=c_*Nb_N$, so the first null's removed entropy
is $c_*b_N+o(b_N)$ and the second's is $2c_*b_N+o(b_N)$.
This proves (766.2). $\square$

Here $NW_N\sim c_*^2Nb_N^2=c_*^2N^2r_N$ for the first null. Thus neither
this theorem nor §765 contradicts the bounded-$NW$ result of §764.
The exact conditioning argument, rather than a rate-blind trace-distance
estimate, is what controls an exponentially small type I budget.

## 767. A sharp type-I exponent curve when the rare count diverges

Model M2 keeps (762.1) but chooses a different regime. Let
$a_N\to\infty$, $a_N=o(N)$, $\theta>0$, and put
$$
 p_N=\frac{a_N}{N},\qquad
 w_N=p_N\exp\!\left(-\theta\frac{N}{a_N}\right).
                                                               \tag{767.1}
$$
The example $a_N=\sqrt N$ is explicit. Every finite-index state is
faithful after harmless early-index adjustments. In this regime
$$
 d_N\to\theta,\qquad NV_N\sim a_N\to\infty,
 \qquad\tau_N\to1,\qquad\delta_N\to\tfrac12.         \tag{767.2}
$$
Indeed source counts concentrate near $a_N$, whereas the alternative mean
is $a_Ne^{-\theta N/a_N}=o(a_N)$. That mean need not tend to zero; no
Poisson-zero approximation is assumed. Separating the counts at $a_N/2$
proves $\tau_N\to1$, and (763.2) gives the deficiency limit.
This is outside the matched-convergence regime of §§765–766 and outside
the finite-triple surface of §762.

**Theorem 767.1 (attained exact-budget exponent curve).** For a fixed $r>0$
impose the exact type I budget $\alpha_N=e^{-ra_N}$ on the binary
$\rho_N^{\otimes N}:\sigma_N^{\otimes N}$ experiment. Then the optimum
over all collective effects satisfies
$$
 \lim_{N\to\infty}\frac{H_N(\alpha_N)}{N}
       =D_0+\theta t_r,\qquad
 \begin{cases}
  1-t_r+t_r\log t_r=r,\quad 0<t_r<1,&0<r<1,\\
  t_r=0,&r\geq1.
 \end{cases}                                                    \tag{767.3}
$$
For $0<r<1$ the explicit branch is
$$
 t_r=\frac{r-1}{\mathcal W_{-1}((r-1)/e)},            \tag{767.4}
$$
where $\mathcal W_{-1}$ is the negative real Lambert branch, not the
likelihood variance $W$. The curve is continuous, strictly decreasing
for $0<r<1$, and has plateau $D_0$ at $r=1$ and above. Its $r=0$
endpoint is also attained: if $\alpha_N\to0$ and
$-\log\alpha_N=o(a_N)$, then $H_N(\alpha_N)/N\to D_0+\theta$.

**Proof.** Define $I(t)=1-t+t\log t$ on $0<t<1$, with continuous values
$I(0)=1$, $I(1)=0$. Its derivative is $\log t<0$, proving existence,
uniqueness and the endpoints of $t_r$. Substitution proves (767.4).
For a source count $K\sim\operatorname{Bin}(N,a_N/N)$ and fixed $0<t<1$,
Stirling's formula and the binomial Chernoff bound give
$$
\begin{aligned}
 \log\Pr_p(K\leq ta_N)&=-a_NI(t)+o(a_N),\\
 \log\Pr_p(K=\lfloor ta_N\rfloor)&=-a_NI(t)+o(a_N).
\end{aligned}                                                    \tag{767.5}
$$
Errors $O(a_N^2/N+\log a_N)$ are $o(a_N)$; integer rounding contributes
only a lower-order term. Under the alternative, for any integers
$k_N/a_N\to t>0$,
$$
 -\frac1N\log\Pr_w(K=k_N)\to\theta t,\qquad
 -\frac1N\log\Pr_w(K\geq k_N)\to\theta t.          \tag{767.6}
$$
For example the count likelihood identity is
$\Pr_p(K=k)/\Pr_w(K=k)=\exp(Nc_N+\ell_N k)$.
Here $Nc_N=O(a_N)=o(N)$, $\ell_Na_N/N\to\theta$, and the source
single mass has logarithm $O(a_N)=o(N)$. This gives the first limit.
Alternatively, and for the matching tail upper bound, expand
$ND(B(k_N/N)\Vert B(w_N))$: its leading term is $\theta tN$ and
the remainder is $o(N)$. Chernoff plus the first tail mass prove the
second limit. These arguments allow a divergent alternative mean.

For $0<r<1$, choose integer thresholds $k_N/a_N\to t_r$ from below,
slowly enough that $\Pr_p(K<k_N)\leq\alpha_N/2$. This is possible
because $I(t)>r$ for $t<t_r$, and the finite Chernoff errors can be
absorbed by the slowly decreasing margin. Independently use a retained
likelihood test with rejection at most $\alpha_N/2$. Its exponent divided
by $N$ tends to $D_0$, since $ra_N+\log2\to\infty$ and is $o(N)$, as
proved in §766. Accept the full null exactly when both tests accept.
The union bound enforces the exact budget and independence multiplies
the alternative costs. Equation (767.6) gives the attained lower bound
$D_0+\theta t_r$ for the optimal exponent. For $r\geq1$, ignoring $E$
attains $D_0$.

For the converse at $0<r<1$, fix $t\in(t_r,1)$ and
$k_N=\lfloor ta_N\rfloor$. Its source probability is
$m_N=\exp(-a_NI(t)+o(a_N))$, so $\alpha_N/m_N\to0$.
Conditional on $K=k_N$, environmental strings are uniform under both
hypotheses. Averaging an arbitrary dephased effect over them gives a
retained effect with rejection at most $\alpha_N/m_N\to0$.
Such a retained effect has alternative acceptance at least
$\exp[-N(D_0+o(1))]$ at the exponential scale. To see this directly,
on $\{T_N\leq N(D_0+\eta)\}$ its accepted null mass is $1-o(1)$ by
the law of large numbers, so change of measure gives the lower bound
$e^{-N(D_0+\eta)}(1-o(1))$. Multiply by the alternative probability
of the count from (767.6), then let $\eta\downarrow0$. Thus
$\limsup H_N/N\leq D_0+\theta t$; send $t\downarrow t_r$.
For $r\geq1$, every fixed $0<t<1$ has $I(t)<1\leq r$, so the same
argument followed by $t\downarrow0$ gives $\limsup H_N/N\leq D_0$.
This includes the exact boundary $r=1$ without assuming an error-budget
slack at that boundary.

At the $r=0$ endpoint, choose $t_N\uparrow1$ so slowly that
$a_N(1-t_N)^2$ dominates $-\log\alpha_N$ and tends to infinity.
A finite binomial Chernoff bound makes the environmental rejection at
most $\alpha_N/2$; a retained test at budget $\alpha_N/2$ has rate
$D_0$. Equation (767.6), now with $k_N/a_N\to1$, gives attainment
of $D_0+\theta$. Conversely the full source likelihood divided by $N$
converges in probability to $D_0+\theta$, since $K/a_N\to1$,
$\ell_Na_N/N\to\theta$, and $c_N\to0$. Change of measure on its
upper typical event bounds every feasible exponent by $D_0+\theta$.
This proves the endpoint and the theorem. $\square$

The actual entropy rate tends to $D_0+\theta$. Thus every fixed positive
$r$ incurs a strict constraint-dependent loss below that rate, culminating
in the plateau at $r=1$. This is a binary forward-null moving-pair theorem
for the displayed physical Petz family. It is not a fixed-error Poisson
staircase, a clock-calibration law, or a composite M2 theorem. Standard
Bernoulli large-deviation tools underlie the proof; no claim of literature
priority is made for those tools or for the general mechanism of a rare
entropy charge.

## 768. Provenance, independent audit, validation and remaining scope

The source proof is the local note *Triangular likelihood geometry and
operational limits of matched Petz recovery*, dated 7 December 2026,
`proof.txt`, SHA-256
`d74888e67c394e7e36e58bb090fe701350491ae3b68330a10bc1254b692fd84a`.
The present continuation independently audits and renders its substantive
results. In particular it checks the $t=-\infty,0,+\infty$ classification
endpoints, the full-versus-removed variance distinction, the fixed
$3/4:1/4$ retained proportions, the fair whole-row mixture and half-distance
deficiency factor, the negative entropy-center shift, and the exact-budget
$r=1$ plateau. Section 766 explicitly retains both the Taylor remainder
$O(r_N^{3/2}/\sqrt N)$ and the tilted-window error in its moderate-deviation
proof; neither is replaced by an inadequate $O(\log N)$ single-mass bound.

The sibling `../owner/petz-hidden-steins-shift.txt`, SHA-256
`5063befab2eedbdefb3f77a4b198613a7a41ef6af7ae9ee8a2088abf9bcae890`,
independently derives the binary fixed-type-I hidden shift. Its
$w_N=p_N\exp[-\gamma/(\sqrt N p_N)]$ with $p_N=N^{-2}$ is exactly
(765.1) with $\gamma=c_*$. Its retained variance, denoted $W$ there,
is $v_0$ here. Its no-occurrence weights $a_N,b_N$ are our
$\pi_p,\pi_w$, and its squeeze is exactly (765.6), including the
$\alpha/\pi_p$ argument and the $\pi_w$ factor. Its proposed extra
alternative is not used to prove our two-null/one-alternative example;
that example is proved directly above. No general noncommuting composite
Stein front follows from either argument.

The immutable source reads were checked locally, with lazy fetching and
optional Git locks disabled; there was no remote access. All six exact
blob lengths and SHA-256 values matched `source-provenance.json`:

| Pinned source | Bytes | SHA-256 |
| --- | ---: | --- |
| Theory, Ordinary Petz continuation IX | 220521 | `fd46478868057b5727a4af71834022652e5ec70b6f244219b268da0fdd358bd9` |
| Theory, Jacobi KMS Active Label Cutoff | 413905 | `944cd02c9147a44e832ebb00db9048704279df68827d665a9be04edb8d98d077` |
| Theory, Yang State Order Regulator Independence | 103834 | `5163c315cecfa4202ff07734fd249e78232506449de0ba9818cbf6cdbf844934` |
| Main, `PetzBenchmarkDecoder.lean` | 25763 | `a496b9d1e2dc66703eee222a078e39ab586e9c2acae44f23bb41f8be8014f3b9` |
| Main, `PetzFixedMarginalNoise.lean` | 26881 | `c85ba168f5f2a891a2276c9e4f90ea90bd00c10af7f8ff32509885d1f448eebc` |
| Main, `lake-manifest.json` | 3573 | `7195531ee8b74c6bc0de837e98b848be01b6de88b44901b1e0eadaa93737f21c` |

The Theory pin in this table is
`87f4ef7fb7dc0c993ba217ffdec70c8dc479c1db`; the main pin is
`b998d096698276e072f2952749bac47d03849c46`. The latter manifest was
read back to verify the exact mathlib pin
`56a005855ea17e0b0958f73ec801ae140b0a1679`.
[Ordinary decoder and benchmark transport](https://github.com/the-omega-institute/trureturing/blob/b998d096698276e072f2952749bac47d03849c46/D5/S3/Quantum/Recovery/LocalCompression/PetzBenchmarkDecoder.lean)
and
[faithful fixed-marginal noise](https://github.com/the-omega-institute/trureturing/blob/b998d096698276e072f2952749bac47d03849c46/D5/S3/Quantum/Recovery/LocalCompression/PetzFixedMarginalNoise.lean)
supply the main-library context, not formal proofs of these triangular
results.

Prior-result attribution is essential. Theory IX §§754–756 already
establish the actual-cell entropy identity, sharp entropy envelope,
spectral-tail criterion, full two-coordinate region, faithful fixed
marginals, Poisson/Gaussian pair distances, entropy escape at $z=0$, and
the three-label common reverse bounds. Theory IX §§757–761 treats a
separate credited recovered-reference scalar optimization, preparation
ranks and cubic/fourth-order transfer; none of that is claimed anew.
The additions here are the complete three-coordinate surface, the
bounded-variance covariance control and sharp entropy frontier, the
actual entropy-centered fixed-error and moderate testing obstructions,
and the attained exact-budget curve in the divergent-count regime.

At the same immutable Theory pin,
[Jacobi KMS Active Label Cutoff](https://github.com/the-omega-institute/trureturing-source-theories/blob/87f4ef7fb7dc0c993ba217ffdec70c8dc479c1db/docs/develop/theory/JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md),
especially §§2–3, 15, 27–28, 47 and 52–56, already addresses connected
Gibbs/Petz labels, correlated scores, physical entropy drifts and a binary
error-level switch. Its actual fermionic Gaussian recovery and arithmetic
mixture spectrum are different physical objects. The commuting examples
here do not solve its unrestricted critical two-alternative optimum or
its remaining common-block operator problem.
[Yang State Order Regulator Independence](https://github.com/the-omega-institute/trureturing-source-theories/blob/87f4ef7fb7dc0c993ba217ffdec70c8dc479c1db/docs/develop/theory/YANG_STATE_ORDER_REGULATOR_INDEPENDENCE.md),
especially §§8, 10, 12 and 14–16, already records norm recovery without
entropy convergence, boundary Poisson Stein laws and observed-clock
calibration curves and plateaux. Its fixed ambient split-Ising/type-III
states, reverse-null orientation and Poisson clocks differ from our
forward-null moving faithful Bernoulli tensor powers. No regulator
independence, interior Green-surface formula or unresolved Yang
test-operator identity is settled here.

The pre-existing finite replay `replay.py`, SHA-256
`9c8011337e23296f62a331f3a547662b260e1afa9a960383e54f3ed7c7b9c7b0`,
records 423 passing assertions in `replay.log` and `replay.json`.
Their SHA-256 values are respectively
`6e4133f723b6ede24d37db3040a3c30aea28bae37585fb9f4e414804dd85ef20`
and `16086c0cc4acc71db31045afbd797b1fe105c35fab23fd77c99e189d538c3d8d`.
The source manifest's SHA-256 is
`1e3e6075d9e7025a1cd3338b495ad4fd832286d4bd072d197154ff7bd7b9ce58`.
It records the exact local blob access described above. The replay uses
75-digit `mpmath` and logarithmic reference probabilities for rare-event
identities, so exact positive probabilities are not replaced by numerical
zero. Its matrix checks use 20 faithful four-by-four physical pairs and
eight noncommuting auxiliary pairs; the other checks cover the surface,
frontier, covariance bounds, Poisson/Gaussian distances, three-label
decoder, centered CDF gap, finite optimal count-space tests and feasible
rules approaching the exponent curve. The finite composite linear
programs have $N=4,6,8$. The exponent-curve examples have $r=0.2,0.6$
and $N=10^4,10^6,10^8$; these examples do not themselves certify the
analytic endpoints or universal optimality.

For this audit the seven numerical check routines were also re-executed
without invoking the replay's artifact-writing entry point or provenance
writer. Their 419 finite assertions passed; the four original provenance
assertions were instead covered by the independent exact-blob and
manifest checks above. This re-execution is a check of the supplied
replay, not an independent numerical implementation. Numerical matrix
residuals, LP success and sampled convergence are consistency evidence;
the general inequalities, classification and optimal asymptotics rest
on the proofs in §§762–767.

Only the covariance statement uses noncommuting overlap laws. These are
pairwise spectral auxiliary laws; they need not come from a common POVM
and do not furnish simultaneous scores for multiple alternatives. All
joint-score and testing-optimality statements above use the explicitly
commuting physical models, where dephasing is sufficient. No general
quantum multivariate CLT or composite Stein theorem is inferred.
Sharpness of the general-cell $\sqrt2$ coefficient, noncommuting analogues
of the complete surface or composite testing laws, finer moving-budget
transition scales and finite-$N$ prefactors for M2 remain unproved here.

## 追加锚（本行以下为增补区）

## 769. A uniform positive likelihood tail for actual cell recovery

Use the actual reference, environmental encoder $C$, and decoder $D$ of
IX §§744–745 and the root projection $\mathsf P$ of IX §750. The source
$\rho$ is any state supported on that reference. Write
$\bar\rho=DC\rho$, $X=\sqrt\rho$, $Y=\sqrt{\bar\rho}$,
$V=\|X-\mathsf PX\|_2^2$, and $A=\operatorname{Tr}XY$.
For the source spectral overlap law in (754.3), let
$L=\log(a/b)$ on the source support. The dimensions, the conditional cell
weights, and the spectra may vary.

**Theorem 769.1 (Positive likelihood tail).** For every $M>0$,
$$
\mathbb P_a\{L>M\}\le \frac{V}{(1-e^{-M/4})^2}.
\tag{769.1}
$$

**Proof.** In each cell $g$, write $a_j$ for its conditional label
weights and $R_g=\sum_{j\in g}\rho_{jj}$. Define
$T_g=\sum_{j\in g}\sqrt{a_j}X_{jj}$ and $E_g=\sqrt{R_g}-T_g$.
The conditional square inequality $T_g^2\le R_g$ gives
$0\le E_g\le\sqrt{R_g}$. The $j$-block of $B=Y-\mathsf PX$ is
$\sqrt{a_j}E_g$. From IX §754,
$$
\sum_g\operatorname{Tr}\sqrt{R_g}E_g=1-A\le V .
\tag{769.2}
$$

Choose source eigenvectors $u_i$ with eigenvalues $p_i$ and an internal
eigenbasis $e_k$ of each $R_g$, with eigenvalues $r_k$. The associated
decoded eigenvectors are $|j,e_k\rangle$ with eigenvalues $q_{jk}=a_jr_k$.
On the Hilbert–Schmidt space let $\mathcal H_M$ keep exactly the matrix
entries in these left and right bases for which $p_i>e^M q_{jk}>0$.
Support inclusion gives
$$
\|\mathcal H_M X\|_2^2=\mathbb P_a\{L>M\},\qquad
\|\mathcal H_M Y\|_2\le e^{-M/2}\|\mathcal H_M X\|_2.
\tag{769.3}
$$

Fix $g,k$ with $r_k>0$. For a vector $z$ in the common internal space,
the squared projection norm of the columns $\sqrt{a_j}|j,z\rangle$ is
the quadratic form of a positive operator $Q_{gk}$. Each source spectral
projector below is bounded by $I$ and by $\rho/(e^M a_j r_k)$:
$$
\langle z,Q_{gk}z\rangle
=\sum_{j\in g}a_j
 \langle j,z|\mathbf 1_{(e^M a_jr_k,\infty)}(\rho)|j,z\rangle,\qquad
0\le Q_{gk}\le I,\quad Q_{gk}\le e^{-M}R_g/r_k .
$$
Since $Q_{gk}\le \sqrt{Q_{gk}}$, operator monotonicity of the square root
gives $Q_{gk}\le e^{-M/2}\sqrt{R_g}/\sqrt{r_k}$.

On the support of $R_g$ set $U_g=R_g^{-1/4}E_gR_g^{-1/4}$.
Then $0\le U_g\le I$ and $U_g^2\le U_g$. Use the last bound on
$Q_{gk}$ at $z=E_ge_k$ and sum the columns:
$$
\begin{aligned}
\|\mathcal H_MB\|_2^2
 &\le e^{-M/2}\sum_{g,l,k}\frac{\sqrt{r_l}}{\sqrt{r_k}}
                  |(E_g)_{lk}|^2\\
 &=e^{-M/2}\sum_{g,l}r_l(U_g^2)_{ll}\\
 &\le e^{-M/2}\sum_g\operatorname{Tr}(\sqrt{R_g}E_g)
 \le e^{-M/2}V .
\end{aligned}
$$
All indices in this sum are on the corresponding supports. The zero
eigenvalue columns of $E_g$ vanish by $0\le E_g\le\sqrt{R_g}$.
Apply $\mathcal H_M$ to $X-Y=(X-\mathsf PX)-B$ and use (769.3).
This gives $(1-e^{-M/2})\|\mathcal H_M X\|_2
\le(1+e^{-M/4})\sqrt V$. Cancellation and squaring prove (769.1).
$\square$

## 770. The sharp entropy coefficient at vanishing lost root energy

**Theorem 770.1 (Sharp general coefficient).** In the full actual-cell
setting of Theorem 769.1, put $d=D(\rho\Vert\bar\rho)$ and
$W=\operatorname{Tr}\rho(\log\rho-\log\bar\rho-dI)^2$ with spectral
logarithms evaluated on the respective supports. For every sequence
with $NV\to0$ and $\limsup NW\le K<\infty$,
$$
\limsup_{N\to\infty}\frac{Nd}{\sqrt{NV}}\le \sqrt K
\tag{770.1}
$$
on the indices with $V>0$. The remaining indices have $d=0$.
For every $K>0$ the faithful retained two-qubit family of §764 attains
equality with $NW\to K$.

**Proof.** In the auxiliary pairwise overlap law,
$\mathbb E_aL=d$ and $\operatorname{Var}_aL=W$ by §764. For each fixed
$M>0$, the ratio
$$
\frac{t\log t-t+1}{(\sqrt t-1)^2},\qquad 0\le t\le e^M,
$$
extends continuously at $0,1$ with values $1,2$ and has a finite bound
$C_M$. This controls the entropy integrand $a\log(a/b)-a+b$ off
$\{L>M\}$, including atoms with $a=0<b$. On $\{L>M\}$ the integrand
is at most $aL$. Writing $h=\mathbb P_a\{L>M\}$ and applying
Cauchy–Schwarz to the centered indicator gives
$$
d\le 2C_M V+d h+\sqrt{W h(1-h)} .
\tag{770.2}
$$
Here we used $\sum(\sqrt a-\sqrt b)^2=2(1-A)\le 2V$.
At fixed $M$, (769.1) gives $h\to0$. After rearranging (770.2) and
multiplying by $N/\sqrt{NV}$, the term $2C_M\sqrt{NV}$ tends to zero.
The remaining limsup is at most $\sqrt K/(1-e^{-M/4})$.
Send $M$ to infinity. The family of §764 supplies the matching lower
bound and IX §754 handles $V=0$. $\square$

## 771. Source and scope of the tail estimate

The actual decoder, root projection, and affinity inequalities are
from IX §§744, 750, 754. Section 764 proved the coefficient $\sqrt2$
bound in this scope and gave the attaining family for the coefficient
one in its faithful two-qubit subclass. The likelihood-tail calculation
in §769 is the additional operator estimate. Its use of the overlap
law is pairwise and spectral. The sharp coefficient concerns entropy
loss and its variance for the actual decoded state. The results here
are ordinary mathematical proofs. Lean formalization of the positive
tail and its entropy consequence remains outstanding.
[Preceding Theory delivery](https://github.com/the-omega-institute/trureturing-source-theories/pull/645)

## 追加锚（本行以下为增补区）

## 772. The sharp coefficient for globally pure actual-cell sources

Use the cells of §§744 and 750. Let $\rho=|\psi\rangle\langle\psi|$
be a globally pure supported source. In a label $j$ write $\psi_j$
for its component, $t_j=\|\psi_j\|^2$, and $a_j$ for the conditional
decoder weight. Set
$$
R_g=\sum_{j\in g}|\psi_j\rangle\langle\psi_j|,\qquad
T_g=\sum_{j\in g}\sqrt{a_j}\,|\psi_j\rangle\langle\psi_j|,\qquad
V=1-\sum_g\operatorname{Tr}T_g^2.
$$
The actual output of the matched decoder is
$\bar\rho=\bigoplus_j a_jR_{g(j)}$. Write $d=D(\rho\Vert\bar\rho)$
and let $W$ be its relative entropy variance.

**Theorem 772.1 (Pure source coefficient).** Uniformly over finite
dimensions, cells and weights, every such sequence with $NV\to0$
and $\limsup NW\le K$ satisfies
$$
\limsup_{N\to\infty}\frac{Nd}{\sqrt{NV}}\le\sqrt{K/2}
$$
on positive $V$ indices. For every $K>0$ there is equality with
a fixed faithful retained marginal and a pure state entangled across
the decoded label and its internal space.

**Proof.** Let $j_*$ maximize $t_j$, write $t_{j_*}=1-e$, and put
$g_*=g(j_*)$. The triangle inequality and $\sum_{j\in g}a_j=1$ give
$$
1-V\le\sum_g\Big(\sum_{j\in g}\sqrt{a_j}\,t_j\Big)^2
 \le\sum_jt_j^2\le\max_jt_j.
$$
Thus $e\le V$. Also $1-V\le(1-e)^2+e^2$, so
$e\le V/2+O(V^2)$ as $V\downarrow0$, with a uniform remainder. The
triangle inequality also gives
$\sqrt{1-V}\le \sqrt{a_{j_*}}(1-e)+e$. Consequently $a_{j_*}=1-O(V)$.

Let $u=\psi_{j_*}/\sqrt{1-e}$ and let $v$ be a unit top eigenvector
of $R_{g_*}$ with eigenvalue $r$. The decomposition
$R_{g_*}=(1-e)|u\rangle\langle u|+B$ has $B\ge0$ and
$\|B\|_{\rm op}\le e$. Rayleigh's inequality gives $r\ge1-e$. By
projecting the eigenvector equation onto $u^\perp$, we obtain
$\|(I-|u\rangle\langle u|)v\|\le e/(1-e)$.

In the source spectral overlap law the atom $(j,k)$ carries mass
$|\langle v_{gk},\psi_j\rangle|^2$ and log likelihood
$L=-\log(a_jr_{gk})$, where $v_{gk}$ is an eigenvector of $R_g$
with eigenvalue $r_{gk}$. Positive source mass has positive
$a_jr_{gk}$ by support inclusion. The atom $(j_*,v)$ has likelihood
$L=O(V)$, since $a_{j_*}r=1-O(V)$. Its complement has mass at most
$e+e^2/(1-e)\le V/2+O(V^2)$. Fix a positive cutoff $M$. For all
sufficiently small $V$, the positive tail $h=\Pr\{L>M\}$ lies in this
complement. The contribution to the expectation from $L\le M$
is $O_M(V)$. The mean and variance of the law are $d$ and $W$.
Covariance with the tail indicator gives
$$
(1-h)d\le O_M(V)+\sqrt{Wh(1-h)}.
$$
Multiply by $N/\sqrt{NV}$ to obtain the asserted coefficient.

For attainment take a retained qubit $R$, an internal qubit $F$,
and a two-label register $L$. Choose $0<b<1$ and
$\phi_0=\sqrt b\,|00\rangle+\sqrt{1-b}\,|11\rangle$ on $RF$.
Put $\phi_1=(I\otimes X_F)\phi_0$, using the Pauli flip $X_F$.
The vectors are orthogonal with the same faithful retained marginal.
For $t=N^{-2}$, $w=\exp(-\sqrt{KN})$, take
$$
\psi_N=\sqrt{1-t}\,\phi_0\otimes|0\rangle
            +\sqrt t\,\phi_1\otimes|1\rangle,\qquad
\sigma_N=Q_{RF}\otimes\operatorname{diag}(1-w,w),
$$
where $Q_{RF}$ is a fixed faithful state whose $R$ marginal differs
from that of $\phi_0$. The encoder traces $L$, and its ordinary Petz
map relative to $\sigma_N$ reappends $\operatorname{diag}(1-w,w)$.
The two nonzero source overlap atoms have masses $(1-t,t)$ and
decoded eigenvalues $((1-w)(1-t),wt)$. The projected root gives
$$
V=1-(1-w)(1-t)^2-wt^2\sim2t.
$$
The first log likelihood is $O(t)$ and the second is
$\sqrt{KN}+2\log N$. Thus $NW\to K$ and
$Nd/\sqrt{NV}\to\sqrt{K/2}$. $\square$

**Corollary 772.2 (Mixed retained factor with a pure environmental
factor).** Under trace-and-reappend erasure of a label with arbitrary
positive weights, sources $P\otimes|\psi\rangle\langle\psi|$
obey the same sharp coefficient. In this product case the relative
logarithm on the source cancels the common retained factor, and
the projected root includes the factor $\sqrt P$ of squared
Hilbert–Schmidt norm one. Therefore $d,W,V$ are the pure-label
quantities. Two labels with probabilities $(1-t,t)$ in the vector
and decoder weights $(1-w,w)$, using the scales in Theorem 772.1,
attain the coefficient since $V\sim2t$.

## 773. Two actual alternative labels change the second-order optimum

Let $X,Z$ be Pauli matrices on a qubit $R$. Fix faithful states
$$
P_\pm=(I+rZ\pm tX)/2,\qquad Q=(I+qZ)/2,
$$
where $0<q<1$, $rt\ne0$, and $r^2+t^2<1$. The two null states
fail to commute with each other and with $Q$. Conjugation by $Z$
exchanges them and fixes $Q$. Write $D_q=D(P_\pm\Vert Q)$ and
$v_q=V(P_\pm\Vert Q)>0$ for their common relative entropy and
variance. Faithfulness and $P_\pm\ne Q$ imply positive variance,
since a scalar log difference would give $P_\pm=Q$.

On a retained classical bit $F$, let $U=B(1/2)$ and
$B(s)=\operatorname{diag}(1-s,s)$. Fix $0<s<1/2$ and put
$$
D_c=-\log(2\sqrt{s(1-s)}),\qquad
\gamma=\tfrac12\log((1-s)/s),\qquad D_*=D_q+D_c .
$$
The retained nulls are $P_\pm\otimes U$ and the two alternatives
are $Q\otimes B(s)$ and $Q\otimes B(1-s)$.

**Theorem 773.1 (Exact composite second-order law).** At fixed
$0<\epsilon<1$, let $\beta_N(\epsilon)$ be the smallest maximum
type-II error over the two $N$-copy alternatives, among tests with
type-I error at most $\epsilon$ on each $N$-copy null. Then
$$
-\log\beta_N(\epsilon)=ND_*+\sqrt N\,x_\epsilon+o(\sqrt N),
\qquad
\Pr\{G_q-\gamma|G|\le x_\epsilon\}=\epsilon,
\tag{773.1}
$$
where $G_q\sim N(0,v_q)$ and $G\sim N(0,1)$ are independent.
Removing either alternative strictly increases the second-order
coefficient, which becomes $\sqrt{v_q+\gamma^2}\,\Phi^{-1}(\epsilon)$.

**Proof.** At the target type-II budget
$b_N=\exp(-ND_*-\sqrt N x)$, consider the minimum maximum type-I
error. Twirl the test by flipping every flag bit. The two nulls are
fixed and the alternatives are exchanged. Pinch on the flag string.
The resulting optimum equals the optimum with the one alternative
$Q^{\otimes N}\otimes\nu_N$, where $\nu_N$ is the equally weighted
mixture of the two product flag laws. Indeed, a test against the
mixture can be symmetrized to give identical costs for both alternatives.

Write $U_N$ for the uniform flag law and $S_N$ for the number of zero
flags minus the number of one flags. The likelihood ratio is
$$
R_N(y)=\frac{\nu_N(y)}{U_N(y)}=e^{-ND_c}\cosh(\gamma S_N(y)).
$$
A flag-conditioned test at budget $b_N/R_N(y)$ against $Q^{\otimes N}$
has rate $ND_q+\sqrt N\,u_N(y)$ with
$$
u_N(y)=x+\frac{\log\cosh(\gamma S_N(y))}{\sqrt N}.
$$
For either fixed qubit null let $\alpha_N(u)$ be the least type-I
error against $Q^{\otimes N}$ at budget $\exp(-ND_q-\sqrt N\,u)$.
Li's binary second-order theorem gives
$\alpha_N(u)\to\Phi(u/\sqrt{v_q})$ for every real $u$. Monotonicity,
the continuity of the limit and its two tail limits make the
convergence uniform on $\mathbb R$. The two binary error functions
are equal by the $Z$ conjugation.
[Li, Theorem 2](https://arxiv.org/html/1208.1400v3#Thmtheorem2)

For achievability at flag $y$, take one binary effect for each
null at the smaller budget $\delta b_N/(2R_N(y))$. With $A_y$
their sum, use $A_y(A_y+\delta I)^{-1}$. This effect dominates
each constituent effect divided by $1+\delta$, since
$A\mapsto I-\delta(A+\delta I)^{-1}$ is operator monotone, and
it is bounded above by $A_y/\delta$. The flag-conditioned cost
is therefore at most $b_N/R_N(y)$ and each null rejection is at most
$\alpha_N(u_N(y)+\log(2/\delta)/\sqrt N)+\delta$.
Integrating over flags gives the direct bound.

For the converse let $\beta_y$ denote the conditional cost of any
feasible test. The expectation of $R_N(y)\beta_y$ under $U_N$ is
at most $b_N$. For every $\eta>0$, outside a set of $U_N$ mass at most
$e^{-\eta}$, the conditional cost is at most $e^\eta b_N/R_N(y)$.
The rejection on either null is therefore bounded below by
$\mathbb E_{U_N}\alpha_N(u_N(y)-\eta/\sqrt N)-e^{-\eta}$.
Choose $\delta=N^{-1}$ and $\eta=2\log N$. Uniform binary convergence,
$S_N/\sqrt N\Rightarrow G$ and
$|\log\cosh z-|z||\le\log 2$ give both bounds the common limit
$\mathbb E\Phi((x+\gamma|G|)/\sqrt{v_q})$. This is the continuous,
strictly increasing distribution function in (773.1), so inversion
gives the stated exponent.

With one alternative the ratio is $e^{-ND_c\pm\gamma S_N(y)}$.
The same conditional direct and converse bounds replace $|G|$
by a signed $G$. For every real $x$ the two-alternative rejection
limit is strictly larger, since $\gamma|G|\ge\gamma G$ with
strict inequality for $G<0$ and $\Phi$ is strictly increasing.
This proves the strict second-order loss at every fixed $\epsilon$.
$\square$

## 774. Common Petz recovery preserves this law and shifts its center

**Corollary 774.1 (Physical entropy-center separation with two
binding alternatives).** Extend both nulls and both alternatives
by a physical environmental bit $L$ that the encoder erases,
keeping $RF$. Put $p_N=N^{-2}$ and
$w_N=p_N\exp(-cN^{3/2})$ for fixed $c>0$ and $N\ge2$.
The full nulls append $B(p_N)$ and the full alternatives append
$B(w_N)$. Relative to either actual alternative, the ordinary
Petz decoder reappends $B(w_N)$. The optimal full exponent has
the same second-order expansion (773.1). Both physical null rows
have entropy center $ND_*+c\sqrt N+o(\sqrt N)$ against either
alternative. Each recovered null row has center $ND_*$, so the
full entropy-centered coefficient is $x_\epsilon-c$ and the
recovered coefficient is $x_\epsilon$.

**Proof.** The actual Petz formula for tracing a product label
returns the specified label state for either reference. The
decoder returns both alternatives exactly and changes each
$N$-copy null by half trace distance at most $N|p_N-w_N|\le1/N$.
At every type-II budget the full optimal maximum rejection is
bounded above by the compressed optimum by forward simulation.
The adjoint of the common reverse maps a full test to a compressed
test at the same two costs and increases its maximum rejection
by at most $1/N$. Hence the limiting rejection curves and their
inverses agree. Product additivity of the actual relative
entropy gives the common physical center, since
$D(B(p_N)\Vert B(w_N))=c/\sqrt N+O(N^{-2})$.
The recovered model tensors the same bit onto all labels and has
the retained entropy centers exactly. $\square$

## 775. Provenance and range

The actual cells and their projection come from §§744 and 750.
Section 770 gives the sharp coefficient one for general sources.
Section 772 establishes the smaller coefficient for pure sources
and provides an entangled attaining family. Sections 773–774
extend the commuting example of §§765–768. The externally
attested binary input is Ke Li, *Second-order asymptotics for
quantum hypothesis testing*, Annals of Statistics 42 (2014),
Theorem 2. The conditional collective effects use the actual qubit
nulls and the two retained flag laws. The alternative symmetry
here is a flag flip. The Jacobi KMS critical-angle theorems use
different physical hypotheses. These new statements are ordinary
mathematical proofs awaiting Lean formalization.
[Ke Li, arXiv:1208.1400v3](https://arxiv.org/abs/1208.1400v3)

## 追加锚（本行以下为增补区）

## 776. Sharp variance cost of a hidden entropy-center shift

Use actual-cell recovery and the quantities $d,W,V$ of §770. A shift
of $c\sqrt N$ in the $N$-copy entropy center means
$\sqrt N d\to c>0$. The condition $NV\to0$ gives vanishing matched
recovery error.

**Theorem 776.1 (Necessary variance cost).** Under these two
conditions,
$$
\liminf_{N\to\infty} NWV\ge c^2 .
\tag{776.1}
$$
For globally pure actual-cell sources the lower bound is $2c^2$.
The pure-source bound also applies to the product class of
Corollary 772.2.

**Proof.** At fixed $M>0$, let $h=\Pr\{L>M\}$. From §770,
$$
d(1-h)\le 2C_MV+\sqrt{Wh(1-h)},\qquad
h\le V(1-e^{-M/4})^{-2}.
$$
The two assumptions give $V/d\to0$ and $h\to0$. Divide by $d$,
square the resulting lower bound on the square-root term for large
$N$, and use $Nd^2\to c^2$. This gives (776.1) after sending $M$
to infinity. For the pure case §772 gives
$h\le V/2+O(V^2)$ and replaces $2C_MV$ by another $O_M(V)$ term.
This yields $2c^2$. The tensor cancellation of Corollary 772.2
extends this calculation to its product class. $\square$

## 777. Attainment for the same two-alternative testing law

**Theorem 777.1 (Physical attainment at arbitrary rare-label scales).**
Prescribe $c>0$ and any sequence $0<p_N<1$ with $Np_N\to0$.
The actual two-alternative experiment of §774 has a mixed-label
realization with $V\sim p_N$ and $NWV\to c^2$, and a coherent pure-label
realization with $V\sim2p_N$ and $NWV\to2c^2$. In each case common
ordinary Petz recovery returns both alternatives exactly and has
vanishing null error. The original optimal testing exponent still
satisfies (773.1). The full entropy-centered coefficient for each
row and alternative is $x_\epsilon-c$.

**Proof.** Put $\ell_N=c/(p_N\sqrt N)$. For mixed labels, the
null label state is $B(p_N)$ and both references append $B(w_N)$
with $w_N=p_Ne^{-\ell_N}$. The two likelihood values are
$\ell_N$ and $\log((1-p_N)/(1-w_N))=O(p_N)$, with respective
probabilities $p_N$ and $1-p_N$. Thus
$$
d=c/\sqrt N+O(p_N),\qquad W\sim p_N\ell_N^2,\qquad V\sim p_N.
$$
The last relation follows by squaring the root affinity
$\sqrt{(1-p_N)(1-w_N)}+\sqrt{p_Nw_N}$. The null product error
is at most $Np_N$.

For coherent labels use
$|\psi_N\rangle=\sqrt{1-p_N}|0\rangle+\sqrt{p_N}|1\rangle$
for both null labels and append $B(w_N)$ to both alternatives
with $w_N=e^{-\ell_N}$. Now $w_N=o(p_N)$, since
$p_N\sqrt N\log(1/p_N)\to0$. To see the latter, use $p_N\le1/N$
eventually and the increase of $u\log(1/u)$ on $(0,e^{-1})$.
The log likelihoods of the actual decoded pair are
$\ell_N$ and $-\log(1-w_N)$ with the same probabilities as above.
This gives $d=c/\sqrt N+o(N^{-1/2})$ and $W\sim p_N\ell_N^2$.
The projected root calculation gives
$$
V=1-\big((1-p_N)\sqrt{1-w_N}+p_N\sqrt{w_N}\big)^2\sim2p_N.
$$
The null product error is at most $\sqrt{N(p_N+w_N)}$ by the
pure-state fidelity bound. Indeed the one-copy squared fidelity
is $(1-p_N)(1-w_N)+p_Nw_N\ge1-p_N-w_N$.

Both choices have the original retained labels and the actual
trace-and-reappend ordinary Petz decoder. The finite common
reversal comparison of §774 transfers the same curve and its
inverse. Additivity of relative entropy gives the stated shifts
against both references. Finally $p_N\ell_N=c/\sqrt N$ gives
the two attained limits of $NWV$. $\square$

The bound $2c^2$ in the globally pure class is attained by the
entangled family of §772 with $t=p_N$ and $w_N=e^{-\ell_N}$.
In that family the two decoded eigenvalues are
$(1-w_N)(1-p_N)$ and $w_Np_N$. The correction
$\log(1/p_N)$ to the large likelihood is $o(\ell_N)$, so
$\sqrt N d\to c$, $W\sim p_N\ell_N^2$ and $V\sim2p_N$.
Theorems 776.1 and 777.1 are ordinary mathematical consequences of
the actual-cell tail estimates and the matched testing experiment
in §§769–774. Lean formalization remains outstanding.

## 追加锚（本行以下为增补区）

## 778. The spectral mean of two noncommuting alternative rows

Let $X,Z$ denote Pauli matrices. On a qubit take
$$
Q_\pm=\kappa A_\pm,\qquad
 A_\pm=\exp(a(\pm k X+\sqrt{1-k^2}Z)),\qquad
 \kappa=(2\cosh a)^{-1},
$$
with $a>0$ and $0<k<1$. The two faithful alternatives do not
commute and are exchanged by conjugation by $Z$.
Use the exact whole-row mixture
$$
C_N=\tfrac12(A_+^{\otimes N}+A_-^{\otimes N})
$$
and let $\mu_N$ be the uniform spectral law of
$N^{-1/2}\log C_N$, counting multiplicities.

**Theorem 778.1 (Spectral mean).** The laws $\mu_N$ are tight with
uniformly integrable first moments. Every weak subsequential limit
$\mu$ has
$$
\int z\,d\mu(z)=\operatorname{arsinh}(k\sinh a)\sqrt{2/\pi}.
\tag{778.1}
$$
For a centered Gaussian pair $(G_+,G_-)$ with the covariance
matrix of $(\log A_+,\log A_-)$ under normalized trace, the mean
of $\max(G_+,G_-)$ is $ak\sqrt{2/\pi}$, strictly smaller than (778.1).

**Proof.** Set $B=A_+^{-1/2}A_-A_+^{-1/2}$. It is positive with
determinant one. Its half trace is
$\cosh^2 a-(1-2k^2)\sinh^2 a=1+2k^2\sinh^2 a$.
Hence its eigenvalues are $e^\delta,e^{-\delta}$ with
$\delta=2\operatorname{arsinh}(k\sinh a)$. By congruence,
$$
C_N=(A_+^{1/2})^{\otimes N}
        \tfrac12(I+B^{\otimes N})(A_+^{1/2})^{\otimes N}.
$$
The outer factors have determinant one. Taking logarithms of
determinants gives the uniform spectral mean
$$
\int z\,d\mu_N(z)=N^{-1/2}\,
    \mathbb E\log\cosh(\delta S_N/2),
$$
where $S_N$ is the sum of $N$ independent fair signs. The linear
term in $\log((1+e^{\delta S_N})/2)$ has zero expectation.
The binomial central limit theorem, the bounded second moments
of $S_N/\sqrt N$, and
$0\le |x|-\log\cosh x\le\log 2$ give the limit (778.1).

For positive tails, the number of eigenvalues of $C_N$ above $u$
is at most the sum of the counts above $u$ in its two summands
before averaging. Intersect the spectral subspaces in which the
two summands are bounded above by $u$ and apply the min–max
principle. For the negative tail use $C_N\ge A_+^{\otimes N}/2$.
The individual log spectra are $aS_N$ with the fair binomial
multiplicities. The sign-sum Gaussian tail estimate therefore gives
uniform second moments for $N^{-1/2}\log C_N$, also across the
bounded shift $(\log 2)/\sqrt N$ in the negative tail.
This proves tightness and uniform integrability.
The Gaussian difference $G_+-G_-$ has variance $4a^2k^2$.
The expression for its absolute first moment gives the mean of the
maximum. Strict convexity of $\sinh$ on $(0,\infty)$ gives
$\sinh(ka)<k\sinh a$, proving the claimed strict difference.
$\square$

## 779. Two noncommuting nulls and two noncommuting alternatives

Use a second qubit with faithful nulls $P_\pm$ and reference $Q$
as in §773. Thus $P_\pm$ are exchanged by a reflection fixing
$Q$, and their common relative entropy and variance against
$Q$ are $D_q,v_q>0$. On the qubit of §778 use $I/2$ in the
nulls. The two retained nulls are $P_\pm\otimes I/2$, and the
two retained alternatives are $Q\otimes Q_\pm$. Both pairs
are noncommuting. All four row-to-alternative entropies are
$$
D_*=D_q+\log\cosh a.
$$

**Theorem 779.1 (Second-order obstruction for the actual joint test).**
Along any subsequence with $\mu_N\Rightarrow\mu$, the optimal maximum
type-I error at the common type-II budget
$\exp(-ND_*-\sqrt N\,x)$ converges to
$$
F_\mu(x)=\int\Phi((x+z)/\sqrt{v_q})\,d\mu(z).
\tag{779.1}
$$
This is the distribution function of $G_q-Z_\mu$ with
$G_q\sim N(0,v_q)$, $Z_\mu\sim\mu$ independent. Its inverse
gives the same subsequence's second-order exponents at all
$0<\epsilon<1$. The mean of this law is the negative of
(778.1) on every subsequence. In particular the two-score
Gaussian prescription $G_q-\max(G_+,G_-)$ cannot give the
joint optimum at every fixed error level, even though its
two marginal binary variances and the trace covariance have
the stated values.

**Proof.** Twirl by the reflection on the alternative qubit and
then pinch on the eigenbasis of $C_N$. The twirl fixes each
null and exchanges the alternatives. The average alt row is
$Q^{\otimes N}\otimes\kappa^N C_N$. Its spectrum on the second
factor has ratio to the uniform null weights
$\exp(-N\log\cosh a+\sqrt N\,z)$ with $z\sim\mu_N$.
A conditional effect at this eigenvector has permitted cost
$\exp(-ND_q-\sqrt N(x+z))$ against $Q^{\otimes N}$.

The fixed-pair binary rejection functions of §773 converge
uniformly in the second-order parameter to $\Phi(u/\sqrt{v_q})$.
For each eigenvector use two conditional binary effects at
$\delta/2$ times its permitted cost. For their sum $A$, the effect
$A(A+\delta I)^{-1}$ has cost at most the permitted cost and
rejects either null with probability at most
$\alpha_N(x+z+\log(2/\delta)/\sqrt N)+\delta$. The effects can
be twirled by the second-factor reflection, preserving the
conditional average costs and null errors. For the converse,
outside a uniform spectral set of probability $e^{-\eta}$,
the conditional cost of any feasible effect is at most $e^\eta$
times its permitted cost, by Markov's inequality under the
uniform null weights. Thus the average null rejection is
at least $\int \alpha_N(x+z-\eta/\sqrt N)\,d\mu_N(z)-e^{-\eta}$.
As in §773 take $\delta=N^{-1}$ and $\eta=2\log N$ and the two
bounds converge to (779.1). Its CDF is continuous and strictly
increasing because $v_q>0$. Inversion gives the exponent.
The mean follows from Theorem 778.1. $\square$
[Li, Theorem 2](https://arxiv.org/html/1208.1400v3#Thmtheorem2)

**Corollary 779.2 (Both alternatives contribute).** Removing
either alternative gives the single-alternative second-order law
$N(0,v_q+a^2)$ for the two-null test. On every subsequence of
Theorem 779.1 the joint coefficient is everywhere at most the
single-alternative coefficient and strictly smaller on a nonempty
open interval of $0<\epsilon<1$.

**Proof.** Condition on the removed mixture's remaining
eigenbasis. Its spectral law is now the fair sign law
$aS_N/\sqrt N\Rightarrow N(0,a^2)$, so the same conditional
argument gives the claimed Gaussian. A joint constraint
can only decrease the exponent. The inverse CDFs are continuous,
and their integrals give the means, which differ strictly by
(778.1). Hence the coefficients differ strictly on some open
interval. Reflection exchanges the two deletions. $\square$

## 780. Actual common recovery and the entropy center

Append a physical label bit $L$ and erase it, keeping the two
qubits of §779. The ordinary Petz formula gives a common decoder
when both alternatives append $B(w_N)$, where
$B(w)=\operatorname{diag}(1-w,w)$. Take both nulls to append
$B(p_N)$ with $p_N=N^{-2}$ and
$w_N=p_N e^{-cN^{3/2}}$ for fixed $c>0$ and $N\ge2$.

**Corollary 780.1 (Preservation of subsequential laws).** The
full and retained optimal test have the same subsequential
second-order rejection laws of Theorem 779.1. Every full
row-to-alternative entropy center shifts by $c\sqrt N+o(\sqrt N)$
relative to the retained center, so the full entropy-centered
exponents shift by $-c$ along each such subsequence.

**Proof.** The common decoder returns both alternatives exactly.
For either null its $N$-copy trace distance in the half-norm
convention is at most $N|p_N-w_N|\le1/N$. Forward simulation
and the adjoint of the common reverse give the pointwise
rejection sandwich of §774 at the same two costs. The four
relative entropies are products across the erased bit, which
contributes $D(B(p_N)\Vert B(w_N))=c/\sqrt N+O(N^{-2})$.
$\square$

The determinant computation and the spectral obstruction concern
the physical reflected family above. The limiting spectral law
$\mu$ itself remains to be determined. The composite alternatives
use sums of whole-row tensor powers. The fixed-pair binary
asymptotic theorem enters on the first qubit, after conditioning.
These are ordinary mathematical proofs.
[Mosonyi, Szilágyi and Weiner, arXiv:2011.04645v2](https://arxiv.org/abs/2011.04645v2)

## 追加锚（本行以下为增补区）

## 781. Uniform spectral stability from total spin

For positive $2\times2$ matrices of determinant one, write
$$
d_{\rm T}(A,B)=\|\log(A^{-1/2}BA^{-1/2})\|_{\rm op}.
$$
For a list $A_i$ of such matrices with fixed probability weights
$w_i$, let $\mu_N(A)$ denote the uniform spectral law of
$N^{-1/2}\log(\sum_i w_i A_i^{\otimes N})$.

**Theorem 781.1 (Total-spin transport bound).** With the same
weights in two lists $A_i,B_i$ and $\delta=\max_i d_{\rm T}(A_i,B_i)$,
$$
W_2(\mu_N(A),\mu_N(B))\le \sqrt3\,\delta
\tag{781.1}
$$
for every $N\ge1$. In particular the estimate holds for the
two-row mixture in §778 and the single row $A_+^{\otimes N}$
by taking both comparison matrices equal to $A_+$.

**Proof.** Let $J_x,J_y,J_z$ be the sums of the three corresponding
Pauli operators over the $N$ sites and put
$\Lambda=J_x^2+J_y^2+J_z^2$. The Pauli commutator relations show
that $\Lambda$ commutes with all $J_i$. Every positive determinant-one
qubit matrix is an exponential of a real linear combination of
Pauli matrices. Its tensor power therefore preserves each
$\Lambda$ eigenspace.

In the eigenspace with eigenvalue $\lambda$, any unit real
linear combination $J_u$ of the $J_i$ has norm at most
$\sqrt\lambda$. Indeed for every vector $v$ in that eigenspace,
$\|\sum u_iJ_i v\|^2\le\sum_i\|J_i v\|^2=\lambda\|v\|^2$.
Apply this to the logarithm of
$(A_i^{-1/2}B_i A_i^{-1/2})^{\otimes N}$.
By congruence, on the same subspace one obtains
$$
e^{-\delta\sqrt\lambda} A_i^{\otimes N}
 \le B_i^{\otimes N}\le
e^{\delta\sqrt\lambda} A_i^{\otimes N}.
$$
Sum with the same weights. Ordered eigenvalues of the two sums
on each subspace have log differences at most
$\delta\sqrt\lambda$ by the min–max principle.
Match them in that order and use dimensions as mixture weights.
The normalized trace of $\Lambda$ is $3N$ because each one-site
Pauli square is the identity and every cross-site term has zero
trace. Averaging the squared normalized differences proves
(781.1). $\square$

## 782. The exact coalescence criterion at second order

**Corollary 782.1 (Coalescing reflections).** Keep $a>0$ fixed
in §778 and allow the angle parameter $k_N\in[0,1]$ to vary.
Then
$$
\mu_N\Rightarrow N(0,a^2)\quad\Longleftrightarrow\quad k_N\to0.
\tag{782.1}
$$
The same condition is necessary and sufficient for convergence
of the two-alternative test of §779 to the single-alternative
second-order rejection curve at every fixed rate $x$.
It remains necessary and sufficient in the full label-erasure
experiment of §780.

**Proof.** With
$\delta_N=2\operatorname{arsinh}(k_N\sinh a)$,
Theorem 781.1 gives distance at most $\sqrt3\,\delta_N$
to the fair binomial spectral law of the one alternative.
The binomial central limit theorem proves sufficiency.
For necessity, any subsequence with $k_N\to k_*>0$ has a
further weak spectral limit, by the uniform tail proof of
§778. The determinant mean identity there also holds
for varying $k_N$ and gives mean
$\operatorname{arsinh}(k_*\sinh a)\sqrt{2/\pi}>0$.
The uniform second moment bound excludes convergence to the
centered Gaussian along this subsequence. The conditional
formula (779.1) works for the varying eigenbases, so the same
nonzero mean obstructs convergence to the single-alternative
rejection curve. The label erasure comparison of §780 is uniform
over all type-II budgets and leaves this statement valid.
$\square$

**Proposition 782.2 (Mean across the angle scales).** Set
$m_N=\int z\,d\mu_N(z)$ and $b_N=\delta_N\sqrt N$.
If $b_N\to0$ with $\delta_N>0$, then
$m_N\sim \delta_N^2\sqrt N/8$.
If $b_N\to b\in(0,\infty)$, then
$$
m_N/\delta_N\to b^{-1}\mathbb E\log\cosh(bG/2),
\qquad G\sim N(0,1).
$$
If $b_N\to\infty$, then $m_N/\delta_N\to1/\sqrt{2\pi}$.

**Proof.** The exact expression is
$m_N=N^{-1/2}\mathbb E\log\cosh(b_N S_N/(2\sqrt N))$.
At zero, Taylor's estimate with fourth-power remainder applies
also globally after increasing the constant. The fourth moments
of $S_N/\sqrt N$ are at most three, and its second moment is one.
For the middle regime use the binomial central limit together
with the uniform second moment bound and
$\log\cosh(u)\le |u|$. For $b_N\to\infty$, apply
$|\log\cosh(u)-|u||\le\log 2$ and convergence of the first
absolute moment. $\square$

The noncommuting tensor sums in this calculation are the actual
mixtures of §§778–780. The total-spin comparison gives
asymptotic coincidence for every vanishing rotation, including
rotations of order $N^{-1/4}$. The fixed nonzero rotation spectral
law remains open. These results are ordinary mathematical
consequences of the qubit tensor representation and the
physical conditional testing theorem.
[Theory #651](https://github.com/the-omega-institute/trureturing-source-theories/pull/651)

## 追加锚（本行以下为增补区）

## 783. A geometric bound with a polarized ancillary null

Let $q,s>0$ with $q^2+s^2<1$, and put
$$
Q_\pm=(I+qZ\pm sX)/2,\qquad \tau_m=(I-mZ)/2,\qquad 0<m<1.
$$
Write $\ell=\sqrt{q^2+s^2}$, $d=(1-\ell^2)/4$ and
$$
h(q,s)=q\,\frac{\operatorname{atanh}\ell}{\ell}
              -\operatorname{atanh}q.
$$
The nulls and alternatives on two retained qubits are
$P_\pm\otimes\tau_m$ and $Q_0\otimes Q_\pm$, respectively,
where $P_\pm,Q_0$ are the faithful qubit family of §773.
They have two noncommuting nulls and two noncommuting alternatives.

**Theorem 783.1 (Strict deletion gap at fixed spectrum and angle).**
At each fixed $0<\epsilon<1$, deleting either alternative
increases the asymptotic exponent per copy by at least
$m h(q,s)>0$ in the following sense. The liminf of the difference
between the deleted and joint exponents, divided by $N$,
is at least $m h(q,s)$. This holds for the retained experiment
and for the actual ordinary Petz label erasure of §780 with both
nulls appending $B(p_N)$ and both alternatives appending $B(w_N)$.

**Proof.** The positive geometric mean is
$$
G=Q_+\mathbin{\#}Q_-=
\sqrt{\frac{1-q^2-s^2}{1-q^2}}\,(I+qZ)/2 .
$$
This matrix satisfies $GQ_+^{-1}G=Q_-$, which determines the
unique positive solution by conjugating with $Q_+^{-1/2}$.
For positive $A,B$ write $C=A^{-1/2}BA^{-1/2}$.
The inequality $(I+C)/2\ge C^{1/2}$ proves
$(A+B)/2\ge A\mathbin{\#}B$. The square-root formula factors
over tensor powers. Hence for every collective effect the
maximum of its two alternative costs is bounded below by its
cost against $(Q_0\otimes G)^{\otimes N}$.

The two relevant logarithms are
$$
\log G=\tfrac12\log d\,I+\operatorname{atanh}(q)Z,\qquad
\log Q_\pm=\tfrac12\log d\,I+
  \frac{\operatorname{atanh}\ell}{\ell}(qZ\pm sX).
$$
Since $\operatorname{Tr}(\tau_m Z)=-m$ and
$\operatorname{Tr}(\tau_m X)=0$, replacing $Q_\pm$ by $G$
decreases the entropy from either null by $m h(q,s)$.
The increase of $\operatorname{atanh}(x)/x$ on $(0,1)$ gives
strict positivity. The geometric alternative is subnormalized
by one scalar per copy, so its binary fixed-error formula is
the formula for its normalized density with a rate shift.
Using one null constraint gives the resulting joint upper bound
on the exponent. After deleting either alternative, the two
remaining binary comparisons have the same relative entropy
and variance under conjugation by $Z$ on the first qubit.
The finite-null union in §773 supplies the matching common test
at their binary rate. The shared ordinary Petz reverse returns
both alternatives exactly and has $N$-copy null error at most
$1/N$. The finite sandwich of §774 transfers both bounds to
the full experiment. $\square$
[Geometric-mean testing comparison in Mosonyi, Szilágyi and Weiner](https://arxiv.org/abs/2011.04645v2)

## 784. A nonzero deletion loss at a vanishing rotation

Fix $0<\ell_0<1$ and $\kappa>0$. In §783 use
$$
q_N=\ell_0\cos\theta_N,\qquad s_N=\ell_0\sin\theta_N,\qquad
\theta_N=\kappa N^{-1/4},
$$
starting at sufficiently large $N$. The two alternatives keep
the fixed eigenvalues $(1\pm\ell_0)/2$.

**Theorem 784.1 (Polarized rotation obstruction).** At every
fixed $0<\epsilon<1$, the liminf of the difference between
the deleted and joint exponents divided by $\sqrt N$ is at least
$$
m\kappa^2\,\frac{\ell_0/(1-\ell_0^2)-\operatorname{atanh}\ell_0}{2}>0 .
\tag{784.1}
$$
The assertion includes the actual recovered and unrecovered
physical experiments of §783.

**Proof.** The geometric cost comparison in §783 holds at
each $N$. Expanding its exact entropy difference gives
$$
h(q_N,s_N)
=\frac{\ell_0/(1-\ell_0^2)-\operatorname{atanh}\ell_0}{2}
             \,\theta_N^2+O(\theta_N^4).
$$
The scalar on the right is positive by strict increase of the
integrand in $\operatorname{atanh}\ell_0
=\int_0^{\ell_0}(1-x^2)^{-1}dx$. The normalized geometric
alternative and each deleted alternative tend to the same
faithful diagonal ancilla, with the first-qubit reference fixed.
Their binary relative variances tend to the common positive
limit
$$
V_0=v_q+(1-m^2)(\operatorname{atanh}m+
                            \operatorname{atanh}\ell_0)^2.
$$
This follows by taking the variance of the diagonal log difference
in the limiting $\tau_m$ and adding the core variance of §773.

For the two moving binary pairs Li's finite Berry--Esseen
bounds have a uniform constant. The positive eigenvalues of
the fixed source and both normalized alternative families
stay bounded below. Thus the positive-source overlap
log ratios, and their third absolute centered moments, are
uniformly bounded. The product variance is at least $v_q>0$.
Li's Theorem 5 consequently gives a uniform $O(\log N)$
remainder at error levels in a compact subset of $(0,1)$.
[Li, Theorem 5](https://arxiv.org/html/1208.1400v3#Thmtheorem5)

After passing from the geometric binary pair to the joint
upper bound and applying the two-null union to the deletion
lower bound, the terms of order $\sqrt N$ from the variances
agree in the limit. Their entropy difference is
$N m h(q_N,s_N)$. Divide by $\sqrt N$ to obtain (784.1).
The $1/N$ error shift in the physical common-reversal sandwich
is within the same compact error interval, so the physical
comparison gives the identical limit bound. $\square$

The tracial ancillary null of §782 gives coincidence for this
same vanishing angle. The polarized result above is an upper
obstruction on the joint exponent with a matching deleted
binary expansion. The exact joint coefficient remains open.
The independent Codex CLI proof supplied the faithful family,
the finite geometric-mean calculation and symbolic replay.
These statements are ordinary mathematical proofs.
[Theory #652](https://github.com/the-omega-institute/trureturing-source-theories/pull/652)

## 追加锚（本行以下为增补区）
## 785. A collective test for the geometric alternative

Use the two faithful nulls and two faithful alternatives of §783.
Allow $q$ and $s$ to vary with the number of copies. Put
$a=\operatorname{atanh}m$, $b=\operatorname{atanh}q$ and
$c=\operatorname{arsinh}(s/\sqrt{1-q^2-s^2})$. Let
$\beta_{G,N}(\epsilon)$ be the two-null testing optimum at
rejection level $\epsilon$ against the subnormalized reference
$(Q_0\otimes G)^{\otimes N}$. Write $\beta_{\mathrm{joint},N}$
for the optimum against the two original alternatives.

**Theorem 785.1 (Finite collective geometric comparison).**
For every integer $K\ge0$ and every $L>0$, put

$$
\eta=\frac{e^{bK}(K+1)\sqrt N}{L},
\qquad \delta=e^{-2a(K+1)}+4\eta .
$$

If $\delta<\epsilon<1$, then

$$
\beta_{G,N}(\epsilon)
\le \beta_{\mathrm{joint},N}(\epsilon)
\le e^{|c|L}\beta_{G,N}(\epsilon-\delta).
\tag{785.1}
$$

**Proof.** The first inequality is the geometric-mean comparison
of §783. For the reverse bound let $J_x,J_z$ be the sums of the
respective Pauli operators on the ancillary qubits. Write
$H=e^{bJ_z}$. The direct one-qubit identities

$$
G=\sqrt d\,e^{bZ},\qquad
Q_\pm=\sqrt d\,e^{bZ/2}e^{\pm cX}e^{bZ/2},
\qquad d=(1-q^2-s^2)/4
$$

hold because $\sinh c=s/(2\sqrt d)$ and
$\sqrt d\cosh c\,e^{\pm b}=(1\pm q)/2$. Thus the
ancillary reference for the equal mixture of the two whole-row
alternatives is $d^{N/2}H^{1/2}\cosh(cJ_x)H^{1/2}$.

Decompose the ancillary tensor power into its total-spin
representations, writing $n=2j\le N$ in a spin-$j$ summand.
On each summand $J_z$ has eigenvalues $-n+2r$, $0\le r\le n$.
Let $P$ keep $r\le K$ in every summand, with identity on
multiplicities, and let $\Pi=1_{[-L,L]}(J_x)$. The conditional
ancillary null weights on a spin summand are proportional to
$e^{-2ar}$. The excluded weight is zero if $n\le K$ and otherwise is

$$
e^{-2a(K+1)}\,\frac{1-e^{-2a(n-K)}}{1-e^{-2a(n+1)}}
\le e^{-2a(K+1)} .
$$

For a normalized $J_z$ weight vector $v_r$, the two ladder
coefficients of $J_x v_r$ are
$\sqrt{(r+1)(n-r)}$ and $\sqrt{r(n-r+1)}$. In particular
$\|J_x v_r\|^2=n+2r(n-r)\le N(1+2r)$. By the spectral
bound $1-\Pi\le J_x^2/L^2$, the squared norm of
$(1-\Pi)P$ is at most its squared Hilbert–Schmidt norm on an
individual spin summand, bounded by
$\sum_{r=0}^{K}N(1+2r)/L^2=N(K+1)^2/L^2$.
The same bound holds in operator norm on the direct sum.

Define $V=H^{-1/2}\Pi H^{1/2}P$. On the $n$ summand
$\|H^{-1/2}\|\le e^{bn/2}$ and
$\|H^{1/2}P\|\le e^{-bn/2+bK}$. Since $H$ commutes
with $P$, this gives $\|V-P\|\le\eta$. Consequently
$W=V/(1+\eta)$ is a contraction with $\|W-P\|\le2\eta$.
For any test effect $T$ on the core and ancilla define the
collective effect $\widetilde T=(I\otimes W)T(I\otimes W^\ast)$.
Its difference from $(I\otimes P)T(I\otimes P)$ has norm
at most $4\eta$. Each null commutes with $I\otimes P$, so
its acceptance loss in passing from $T$ to $\widetilde T$
is at most $\delta$.

Finally, the identity $H^{1/2}V=\Pi H^{1/2}P$ and the
spectral bound $\Pi\cosh(cJ_x)\Pi\le e^{|c|L}\Pi$ give

$$
W^\ast H^{1/2}\cosh(cJ_x)H^{1/2}W\le e^{|c|L}H.
$$

Tensoring the positive core reference and including $d^{N/2}$
shows that the mixture cost of $\widetilde T$ is at most
$e^{|c|L}$ times the geometric cost of $T$. Average $\widetilde T$
with its conjugate by the product of all ancillary $Z$ operators.
This preserves both null costs and assigns the mixture cost to
each alternative. Take $T$ attaining
$\beta_{G,N}(\epsilon-\delta)$. $\square$

## 786. The exact polarized deletion coefficient

Take the fixed positive polarization $m$ and fixed alternative
spectrum $(1\pm\ell_0)/2$ of §784. Define $J(\ell_0)$ to be
$[\ell_0/(1-\ell_0^2)-\operatorname{atanh}\ell_0]/2$.
Write $E_{\mathrm{del},N}$ and $E_{\mathrm{joint},N}$ for the
negative logs of the deletion and joint optima at fixed
$\epsilon\in(0,1)$.

**Theorem 786.1 (Attainment at coalescing angles).** At every
sequence of angles $\theta_N\to0$ in §784,

$$
E_{\mathrm{del},N}-E_{\mathrm{joint},N}
=N m h(q_N,s_N)+o(\sqrt N).
\tag{786.1}
$$

In particular the limit of the deletion gap divided by
$\sqrt N$ at $\theta_N=\kappa N^{-1/4}$ is
$mJ(\ell_0)\kappa^2$ at every fixed error level. Among coalescing
angles, the deletion gap is $o(\sqrt N)$ if and only if
$\theta_N=o(N^{-1/4})$.

**Proof.** Use (785.1) with $L=\sqrt N\,u_N$,
$u_N=\min(N^{1/8},|c_N|^{-1/2})$, taking the second term to
be $+\infty$ if $c_N=0$. Take
$K=\lfloor\sqrt{\log u_N}\rfloor$ for large $N$.
Then $u_N\to\infty$, $|c_N|u_N\to0$, and
$e^{b_NK}(K+1)/u_N\to0$ because $b_N$ is bounded.
The two geometric optima in (785.1) have identical expansions
through order $\sqrt N$. Indeed the normalized geometric
reference is faithful uniformly near $\theta_N=0$, its two
binary pairs have the same variance with positive limit $V_0$
from §784, and the two-null union of §773 costs only
$O(\log N)$ in exponent with an additional $O(N^{-1})$
rejection adjustment. The scalar for the subnormalized
alternative gives the exact rate shift. The vanishing shift
$\delta$ changes the normal quantile by $o(1)$.
The uniform binary expansion of §784 also applies after
deletion. Its variance has the same limit and its entropy
exceeds the geometric entropy by $m h(q_N,s_N)$ exactly.
Subtract the expansions and use $h(q_N,s_N)
=J(\ell_0)\theta_N^2+O(\theta_N^4)$ with $J(\ell_0)>0$.
$\square$
[Li, Theorem 5](https://arxiv.org/html/1208.1400v3#Thmtheorem5)

**Corollary 786.2 (Fixed-angle rate and physical recovery).**
At fixed faithful $q,s>0$, the normalized deletion gap
$(E_{\mathrm{del},N}-E_{\mathrm{joint},N})/N$ converges to
$m h(q,s)$. Both this limit and (786.1) apply to the full and
recovered ordinary Petz experiments with the erased label of
§780.

**Proof.** At a fixed angle take $L=N^{5/8}$ and
$K=\lfloor\sqrt{\log N}\rfloor$. Then $\delta\to0$
and $|c|L=o(N)$, so (785.1) fixes the joint per-copy rate
at the geometric relative entropy by the finite-null binary
comparison. The deleted entropy differs by $m h(q,s)$.
For the physical experiment use the common ordinary Petz reverse
of §780. It returns both alternatives exactly and changes
each $N$-copy null acceptance by at most $1/N$. The
pointwise error sandwich transfers both expansions because
their binary estimates hold on compact error intervals.
$\square$

These statements concern the fixed-spectrum polarized model.
The finite estimate gives a collective test by contracting a
test for the geometric reference. Its proof uses total spin
and exact matrix inequalities.

## 787. Exact cost of measuring the computational basis first

**Corollary 787.1 (Separation from a computational-basis readout).**
At coalescing angles in Theorem 786.1, let $E_{\mathrm{diag},N}$
be the optimum exponent when the ancillary computational-basis
string is measured first. Subsequent tests can use the entire
string and can act collectively on the core. Then

$$
E_{\mathrm{joint},N}-E_{\mathrm{diag},N}
=\frac N2\log\frac{1-q_N^2}{1-\ell_0^2}+o(\sqrt N).
$$

At $\theta_N=\kappa N^{-1/4}$ the difference divided by
$\sqrt N$ converges to $\ell_0^2\kappa^2/[2(1-\ell_0^2)]$.
This remains true after the physical erasure and common reverse
of Corollary 786.2.

**Proof.** Such a test is exactly an effect diagonal in the
ancillary computational basis, with arbitrary effect blocks on
the core. Both alternatives have the same diagonal ancillary
density $D_N^{\otimes N}$, where $D_N=(I+q_NZ)/2$.
All nulls and the resulting single alternative commute with
computational-basis dephasing on that register, so the unrestricted
binary-reference optimum for $D_N$ already admits a diagonal
effect. Since $G_N$ is $D_N$ multiplied by
$\sqrt{(1-\ell_0^2)/(1-q_N^2)}$, the log-cost shift of the
geometric optimum is exact at each $N$. Theorem 786.1 and its
proof identify the joint exponent with that geometric optimum
to $o(\sqrt N)$. The common reverse acts on the label bit and
commutes with the ancillary readout, so the same finite
acceptance sandwich applies. $\square$

## 追加锚（本行以下为增补区）
## 788. Finite-error bounds for the moving testing pairs

The comparison in §785 uses $q>0$ as in §783. Here are the
explicit finite-error estimates that carry it into §§786–787.
For a positive reference of trace at most one, write the binary
and two-null testing exponents as $E_{\mathrm{bin},N}$ and
$E_{\mathrm{two},N}$ when the two binary problems are unitarily
equivalent. For entropy and variance with this subnormalized
reference, use its logarithm without an extra normalization.

**Lemma 788.1 (Uniform finite comparison).**
Suppose row $N$ has two faithful null densities unitarily
exchanged by a symmetry fixing its common reference. Assume
the single-copy normalized reference and null eigenvalues
are bounded uniformly away from zero and the relative
variance is bounded below by a positive constant. For each
compact interval of rejection levels in $(0,1)$,

$$
E_{\mathrm{two},N}(e)=ND_N+\sqrt{NV_N}\,\Phi^{-1}(e)+O(\log N)
$$

uniformly in the row and in $e$ in that interval.

**Proof.** First normalize the reference. Let $T_N^3$ be the
third absolute centered moment of the overlap log-likelihood
in Li's Theorem 5. If all normalized eigenvalues are bounded
below by $\lambda>0$, the uncentered log-likelihood has absolute
value at most $|\log\lambda|$. Thus $T_N^3\le(2|\log\lambda|)^3$
and the variance is also bounded above. Li's explicit finite
bounds shift the lower quantile argument by
$-CT_N^3/(\sqrt N V_N^{3/2})$ and the upper argument by
$(CT_N^3/V_N^{3/2}+2)/\sqrt N$. The additive upper remainder
is $\log(2^9N^2)$. These shifts are uniformly $O(N^{-1/2})$
and the inverse normal distribution function is Lipschitz on
a slightly enlarged compact interval. This proves the uniform
binary estimate row by row. Restoring the reference trace
shifts $ND_N$ exactly and leaves $V_N$ unchanged.

For $0<d<e$ take the two optimal binary effects $T_1,T_2$
at $e-d$. Write $A=T_1+T_2$ and set $T=A(A+dI)^{-1}$.
Operator monotonicity gives $T\ge T_i/(1+d)$ since
$0\le T_i\le I$. Its acceptance for null $i$ is consequently
at least $(1-e+d)/(1+d)\ge1-e$. Since $T\le A/d$,
its type-II cost is at most $2/d$ times the binary optimum
at $e-d$. A converse uses either null alone, giving the
finite sandwich

$$
E_{\mathrm{bin},N}(e-d)-\log(2/d)
\le E_{\mathrm{two},N}(e)\le E_{\mathrm{bin},N}(e).
$$

Taking $d=N^{-1}$ proves the assertion. $\square$
[Li, Theorem 5 and equation (45)](https://arxiv.org/html/1208.1400v3#Thmtheorem5)

**Corollary 788.2 (An error bound at finite cutoff).**
In the polarized experiment, on any compact parameter set with
$q_N$ in $(0,1)$ and the normalized references uniformly faithful,
and on a compact interval of error levels, there is a constant $C$
such that whenever both $\epsilon$ and $\epsilon-\delta$ lie
in that interval,

$$
0\le E_{G,N}(\epsilon)-E_{\mathrm{joint},N}(\epsilon)
\le |c|L+C\sqrt N\,\delta+C\log(2N).
$$

**Proof.** Apply Lemma 788.1 to the two-null geometric reference
using the first-qubit symmetry and the positive first-qubit
variance $v_q$ of §773. In the upper bound from (785.1), the
change from $\epsilon$ to $\epsilon-\delta$ costs at most
$C\sqrt N\,\delta+C\log(2N)$ by the quantile Lipschitz bound.
For the deletion experiment the same symmetry and variance
bound apply. The normalized geometric ancillary density and the
deleted ancillary density both converge in operator norm to
$(I+\ell_0Z)/2$ as $\theta_N\to0$. Continuity of the matrix
logarithm on a uniformly faithful compact set gives the same
limit for their variances. More explicitly, the limiting
ancillary log difference is a scalar minus
$(\operatorname{atanh}m+\operatorname{atanh}\ell_0)Z$.
Its variance under $\tau_m$ is
$(1-m^2)(\operatorname{atanh}m+\operatorname{atanh}\ell_0)^2$.
The core variance adds because the two registers are in a
product state. Theorem 786.1 then follows with the exact
relative entropy separation of §783. At a fixed angle one
can hold $K$ and $L/\sqrt N$ at sufficiently large constants
so that $\delta<\epsilon/2$, giving a joint exponent
$ND_G+O(\sqrt N)$. $\square$

For §787 the dephasing acts on the entire ancillary string.
It fixes both full product nulls and sends both alternatives
to the same full joint density $Q_0^{\otimes N}\otimes D_N^{\otimes N}$
in the retained experiment. In the full experiment it also
keeps the shared appended reference label state. The common
ordinary reverse changes the acceptance of each null separately
by at most $N|p_N-w_N|\le1/N$ and preserves both alternatives
exactly. These are the invariance and uniformity conditions
needed for the scalar shift in Corollary 787.1.

## 追加锚（本行以下为增补区）
## 789. A collective cutoff uniform in the null polarization

Use the ancillary reference pair $Q_\pm$ of §783 with fixed Bloch
length $\ell\in(0,1)$ and $q=\ell\cos\theta\ge0$,
$s=\ell\sin\theta$. Put $b_*=\operatorname{atanh}\ell$,
$b=\operatorname{atanh}q$, $c=\operatorname{arsinh}(s/\sqrt{1-\ell^2})$
and $d=(1-\ell^2)/4$. Every ancillary null is
$\tau_m^{\otimes N}$, where $\tau_m=(I-mZ)/2$ and
$m$ can range over $[0,1]$. The core is any finite system.
The two alternatives share the same core density $S_N$ and
use ancillary densities $Q_+^{\otimes N}$ and $Q_-^{\otimes N}$.
Nulls may have different core densities and polarizations. Let
$\beta_{G,N}$ and $\beta_{\mathrm{joint},N}$ be the two optima
with the same simultaneous null constraints, using $S_N\otimes G^{\otimes N}$
for the geometric reference.

**Theorem 789.1 (A single cutoff for all polarizations).**
For $u\ge2$ put $L=8e^{b_*+1}u\sqrt N$ and
$\delta_u=9e^{-u^2/2}$. If $\delta_u<\epsilon<1$, then

$$
\beta_{G,N}(\epsilon)\le\beta_{\mathrm{joint},N}(\epsilon)
\le e^{|c|L}\beta_{G,N}(\epsilon-\delta_u).
\tag{789.1}
$$

The collective transformation of the test is independent of
every null label and its polarization.

**Proof.** In a spin-$j$ summand put $n=2j$. The $J_z$ weights
are $-n,-n+2,\ldots,n$. At least half have absolute value at
least $n/2$, since an open interval of length $n$ contains at
most $\lceil n/2\rceil$ points of this spacing. For $m<1$
the conditional law of the absolute weight is the uniform law
on this grid tilted by $\cosh(\operatorname{atanh}(m)|J_z|)$.
This nondecreasing tilt can only increase the probability
of the upper set $|J_z|\ge n/2$. At $m=1$ the law is concentrated
at the lowest weight on each summand of positive null mass.
Therefore the null probability of a spin with
$n>2(mN+u\sqrt N)$ is at most twice the probability of
$|J_z|>mN+u\sqrt N$. Measuring $J_z$ under the product null
has the distribution of a sum of independent signs of mean
$-m$. Hoeffding's bound gives

$$
\Pr_m\{n>2(mN+u\sqrt N)\}\le4e^{-u^2/2}.
\tag{789.2}
$$

Define $P$ to keep the entire summand when $n\le4u\sqrt N$.
Otherwise keep the first $K_n+1$ lowest $J_z$ weights, where
$K_n=\lceil4u^2N/n\rceil$. On a summand satisfying
$n\le2(mN+u\sqrt N)$ and $n>4u\sqrt N$, one has $mN>n/4$.
Thus $mK_n\ge u^2$ and the conditional mass outside $P$ is at
most $\exp(-2u^2)$ by the geometric null tail in §785 and
$\operatorname{atanh}m\ge m$. The same conclusion holds at the
pure endpoint because $P$ includes the lowest weight. In
particular every null gives the complement of $P$ mass at
most $4e^{-u^2/2}+e^{-2u^2}$.

Write $\Pi=1_{[-L,L]}(J_x)$ and $H=e^{bJ_z}$. On the smaller
spins $\Pi=P=I$. On a larger spin let $P_k$ be the projection
onto weights with excitation $r\le k$. The two weighted shifts
in the ladder formula of §785 each have norm on $P_k$ at most
$\sqrt{n(k+1)}$. Each application of $J_x$ enlarges this
support by at most one. For an integer $p\ge1$ these facts give

$$
\|(I-\Pi)P_k\|\le L^{-p}\|J_x^pP_k\|
\le \left(\frac{2\sqrt{n(k+p)}}L\right)^p.
$$

Take $k=K_n$ and $p=K_n+1$. Then
$n(K_n+p)\le8u^2N+3n\le11u^2N$. The ratio in parentheses
is at most $e^{-(b_*+1)}$. In the contraction
$V=H^{-1/2}\Pi H^{1/2}P$, the norm of $V-P$ on this
summand is therefore at most
$e^{bK_n-(b_*+1)(K_n+1)}\le e^{-u^2}$, since $K_n\ge4u^2$.
With the same normalization and twirl as in §785, the
acceptance loss is at most $4e^{-u^2/2}+e^{-2u^2}+4e^{-u^2}$
and the alternative cost grows by at most $e^{|c|L}$. This
gives (789.1) by the geometric converse. Finite dimensional
compactness supplies an optimal test even for a continuum
of simultaneous null constraints. $\square$

## 790. The testing transition with moving polarization

Return to the fixed faithful core $P_\pm,Q_0$ of §773
with core variance $v_q>0$. In each row take both nulls
with the same $m\in[0,1]$.

**Theorem 790.1 (Uniform deletion law through the pure endpoint).**
For $0<\theta\to0$ the deletion and joint exponents obey

$$
E_{\mathrm{del},N}(\epsilon)-E_{\mathrm{joint},N}(\epsilon)
=Nm h(q,s)
+O\!\left(\sqrt N\,\theta\sqrt{\log(e/\theta)}+\log(2N)\right).
\tag{790.1}
$$

The constant is uniform in $m\in[0,1]$ and $\epsilon$ in
any compact subinterval of $(0,1)$. At $\theta=0$ the gap
vanishes exactly. For arbitrary sequences $\theta_N\to0$,
$m_N\in[0,1]$, the gap is $o(\sqrt N)$ if and only if
$m_N\sqrt N\,\theta_N^2\to0$. If this product tends to a finite
$\xi$, the gap divided by $\sqrt N$ tends to $J(\ell)\xi$
with $J$ from §786.

**Proof.** The overlap log-likelihood moment bound in §788
extends to semidefinite nulls. Extract its classical law on
pairs of eigenvectors with weight $\lambda_i|\langle v_i,w_j\rangle|^2$.
The reference eigenvalues have a fixed positive lower bound.
In fixed dimension the third absolute null-log moment is uniformly
bounded by summing $\lambda_i|\log\lambda_i|^3$, with zero
contribution from $\lambda_i=0$. Centering preserves uniform
boundedness, and the core contributes variance at least $v_q$.
Li's finite bounds and the same two-effect construction in §788
thus give the uniform binary and two-null expansions for the
normalized geometric and deleted reference. The geometric scalar
shifts only the exponent center.

Let $A=\operatorname{atanh}m$ and $B=\operatorname{atanh}\ell$.
For $m<1$ the deleted ancillary log difference has nonconstant
part $-(A+B\cos\theta)Z-B\sin\theta X$. The geometric one
has nonconstant part $-(A+b)Z$. The variances are respectively

$$
(1-m^2)(A+B\cos\theta)^2+B^2\sin^2\theta,\qquad
(1-m^2)(A+b)^2 .
$$

These extend continuously to $m=1$ because in the overlap
law the vanishing eigenvalue contributes zero in the limit.
Their difference is $O(\theta^2)$ uniformly in $m$:
$B\cos\theta-b=O(\theta^2)$ and
$(1-m^2)\operatorname{atanh}m$ is bounded. Their entropy
centers differ by $m h(q,s)$ as in §783, including at $m=1$.

Set $u=\sqrt{2\log(1/|c|)}$ for sufficiently small nonzero
$|c|$. The quantile Lipschitz bound on a compact error interval
and (789.1) bound $E_{G,N}-E_{\mathrm{joint},N}$ by
$|c|L+O(\sqrt N\,\delta_u+\log(2N))$. Now $|c|=O(\theta)$
and $\delta_u=9|c|$. Subtract the two binary comparisons to
obtain (790.1). Since $h(q,s)=J(\ell)\theta^2+O(\theta^4)$
with $J(\ell)>0$, dividing by $\sqrt N$ gives both limits.
The common ordinary Petz reverse of §780 transfers the
expansion to the full model, using the same per-null acceptance
shift of at most $1/N$ uniformly in $m$. $\square$
[Li, Theorem 5](https://arxiv.org/html/1208.1400v3#Thmtheorem5)

## 791. A polarization interval as a nuisance parameter

**Corollary 791.1 (Common test with unknown polarization).**
Impose both core null constraints of §773 for every
$m\in[m_-,m_+]\subseteq[0,1]$. At a coalescing angle the
joint exponent for these simultaneous constraints satisfies

$$
E_{\mathrm{joint},N}^{[m_-,m_+]}(\epsilon)
=E_{G,N}^{\{m_-\}}(\epsilon)
+O\!\left(\sqrt N\,\theta\sqrt{\log(e/\theta)}+\log(2N)\right).
\tag{791.1}
$$

The geometric comparison at the right is exact for the interval
at every $N$. The computational-basis-first exponent is also
exactly its value at $m_-$ and obeys the scalar separation of
§787 with the same uniform remainder as (791.1).

**Proof.** First consider the normalized diagonal geometric
reference. Dephase on the ancillary string and twirl on the
core symmetry exchanging the nulls. The constraints at each
$m$ equal the single acceptance requirement against the core
mixture $(P_+^{\otimes N}+P_-^{\otimes N})/2$ and $\tau_m^{\otimes N}$.
At the single parameter $m_-$ an optimal test is a binary
Neyman–Pearson test with a common multiplier. Conditional on
the ancillary string, it tests the same two core states with
threshold proportional to the ratio of the reference string
probability to the null string probability at $m_-$. If $m_-<1$,
this ratio decreases in the number of ones. Core acceptance is
nonincreasing in the threshold. In fact, applying the two
variational inequalities for the optimizing effects at distinct
thresholds first orders their reference costs, and then their
null acceptances. At a shared threshold choose the same core
effect, including the same randomization on the zero eigenspace.
The resulting conditional null acceptance is nondecreasing in
the number of ones. This binomial count increases stochastically
with $m$, so the same test meets every null constraint in the
interval. At $m_-=1$ the interval is a singleton. This proves the
exact equality of the geometric optima. Scalar rescaling gives
the corresponding equality for the computational-basis-first
experiment. Applying (789.1) with its polarization-independent
cutoff proves (791.1), and the scalar identity of §787 gives the
readout gap. $\square$

## 追加锚（本行以下为增补区）
## 792. An exact reference for a continuum of ancillary phases

Keep the faithful core of §773 and let the common ancillary null
be $\tau_m=(I-mZ)/2$ with $0<m\le1$. For fixed Bloch length
$\ell\in(0,1)$, set $q=\ell\cos\theta\ge0$ and
$s=\ell\sin\theta\ge0$. The alternative for azimuth
$\phi\in[0,2\pi)$ has the same core $Q_0$ and ancillary density

$$
Q_\phi=(I+qZ+s(\cos\phi X+\sin\phi Y))/2.
$$

Each alternative repeats the same $\phi$ at every site.
Use the parameters $d,b,c$ of §789 and put
$\gamma=\log\cosh c$ and $G_{\mathrm{circ}}=\sqrt d\,e^{(b-\gamma)Z}$.
In the reference experiment $G_{\mathrm{circ}}$ is
subnormalized and is tensored with the same core.

**Theorem 792.1 (Finite full-circle comparison).**
Let $\beta_{\mathrm{circ},N}$ be the optimum maximum type-II
cost over every $\phi$ and let $\beta_{*,N}$ be the optimum
against the single reference $G_{\mathrm{circ}}^{\otimes N}$.
Both use the same two core null constraints. For an integer
$K\ge0$ put $\delta=e^{-2(K+1)\operatorname{atanh}m}$, with
$\delta=0$ at $m=1$. If $\delta<\epsilon$, then

$$
\beta_{*,N}(\epsilon)\le\beta_{\mathrm{circ},N}(\epsilon)
\le e^{2K\gamma}(1+N\tanh^2 c)^K\,
                  \beta_{*,N}(\epsilon-\delta).
\tag{792.1}
$$

**Proof.** Average an arbitrary test over conjugation by the
common azimuth rotation on all ancillary sites. Both null
costs are invariant, and the averaged test has a constant
cost in $\phi$ equal to the original cost averaged over
the circle. Thus the optimum equals the one against the
uniform average of the alternative tensor powers. The
ancillary part of this average is

$$
d^{N/2}H^{1/2}\mathcal P_Z(e^{cJ_x})H^{1/2},\qquad H=e^{bJ_z},
$$

where $\mathcal P_Z$ is dephasing by the total-$J_z$ spectral
projections. The factorization is the one-qubit exponential
identity of §785 followed by tensor products.

In each spin summand with $n=2j$, use the weight vector of
excitation $r$, of $J_z$ weight $-n+2r$. The representation on
this summand is the symmetric subspace of $n$ qubits, and its
weight vector is the normalized uniform sum of strings with
$r$ excitations. Expanding the tensor power of the two-by-two
matrix with diagonal $\cosh c$ and off-diagonal $\sinh c$ gives
the diagonal value

$$
\langle r|e^{cJ_x}|r\rangle
=(\cosh c)^n
\sum_{l=0}^{\min(r,n-r)}
    \binom rl\binom{n-r}l(\tanh c)^{2l}.
$$

For each string the $l$ swapped excitations and $l$ swapped
unoccupied sites can be chosen independently. Division by
the number of strings yields this same count in the matrix
element. The azimuth dephasing makes the average diagonal in
these weights within each summand, with identity on the
multiplicity space. Thus its ratio to
$G_{\mathrm{circ}}^{\otimes N}$ there lies between one and
$e^{2r\gamma}(1+N\tanh^2 c)^r$, using
$n=-J_z+2r$ on this weight and bounding
$\binom{n-r}{l}$ by $N^l$.

The lower endpoint holds on all weights, giving the converse
by positive operator order. The projection onto $r\le K$
commutes with the reference and both nulls. Its discarded
mass under either null is at most $\delta$ by the geometric
spin weights of §785, with zero mass discarded when $m=1$.
Compress an optimizing reference test at rejection level
$\epsilon-\delta$ to this projection. It retains rejection
at most $\epsilon$ and its new cost bound against the averaged
reference is the upper endpoint for $r\le K$. Azimuth
symmetrization converts the average bound into the same
bound for every alternative. $\square$

## 793. The separation between two phases and a full circle

Write $E_{\mathrm{circ},N}=-\log\beta_{\mathrm{circ},N}$.
For one null core label write $D_*$ and $V_*$ for its
single-copy relative entropy and variance against
$Q_0\otimes G_{\mathrm{circ}}$, with the scalar included in
the entropy. These are independent of the choice of core
null label by the core symmetry.

**Theorem 793.1 (Uniform fixed-error expansion and critical loss).**
For $m\in[m_0,1]$ with any fixed $m_0>0$, angle
$\theta\in[0,\pi/2]$ and error levels in a compact subset of
$(0,1)$, the full-circle exponent satisfies

$$
E_{\mathrm{circ},N}
=ND_*+\sqrt{NV_*}\,\Phi^{-1}(\epsilon)+O(\log^2(2N)).
$$

If $\theta_N\to0$ and $m$ is fixed, the difference between
the two-reflection and full-circle exponents is

$$
E_{\mathrm{pair},N}-E_{\mathrm{circ},N}
=mN\log\cosh(c_N)+o(\sqrt N).
$$

At $\theta_N=\kappa N^{-1/4}$, division by $\sqrt N$
therefore gives $m\ell^2\kappa^2/[2(1-\ell^2)]$.
The same full-circle expansion to $o(\sqrt N)$ holds for
the $k_N$ equally spaced phases whenever
$k_N^2/(\sqrt N\,\theta_N)\to\infty$ for positive angles.
In particular $k_N/N^{1/8}\to\infty$ suffices at the critical angle.

**Proof.** Take $K$ to be a sufficiently large constant
times $\log(2N)$ in (792.1). The exponent cost is
$O(\log^2(2N))$ and the null adjustment is $O(N^{-1})$,
uniformly in the stated parameters. Normalized reference
eigenvalues have a uniform positive lower bound. The
overlap third moment is uniformly bounded and the core
variance bounded below as in §790, including $m=1$.
The two-null union estimate of §788 therefore gives the
first formula. For the reference of §789 the scalar
log shift in the ancillary log density here is
$-\gamma Z$. Its expectation under $\tau_m$ is $m\gamma$,
so this reference has entropy smaller by $m\gamma$.
As $\theta_N\to0$, $\gamma_N\to0$ and the two variances
converge to the same value. Apply the uniform pair law
of §§786 and 790 to subtract the two expansions. Finally
$\gamma_N=\ell^2\theta_N^2/[2(1-\ell^2)]+O(\theta_N^4)$.

For the phase grid place $\phi$ between consecutive tested
angles $\psi_0,\psi_1$, at relative position $u\in[0,1]$.
Write $A=Q_{\psi_0}$, $B=Q_{\psi_1}$ and
$\Delta=\psi_1-\psi_0$ in the circular lift. The chord
$(1-u)A+uB$ differs from $Q_\phi$ by $O(s\Delta^2)$ in
operator norm by the uniform second derivative in $\phi$.
For $X=A^{-1/2}BA^{-1/2}$, the weighted geometric mean is
$A\#_u B=A^{1/2}X^u A^{1/2}$. The eigenvalues of $X$ lie
in a compact interval of $(0,\infty)$ depending only on
$\ell$. Taylor's theorem for $x^u$ there gives
$\|X^u-I-u(X-I)\|\le C_\ell\|X-I\|^2$ uniformly in $u$.
Because $\|X-I\|\le C_\ell s\Delta$, the geometric mean
differs from the chord by $O_\ell(s^2\Delta^2)$.
Its smallest eigenvalue is bounded below uniformly
from the compact spectral bounds on $A,X$. Consequently
$Q_\phi\preceq e^{C_\ell s\Delta^2}(A\#_u B)$.
The geometric mean factors over tensor powers, and the
scalar inequality $x^u\le(1-u)+ux$ gives the positive
operator inequality

$$
(A\#_u B)^{\otimes N}
\preceq (1-u)A^{\otimes N}+uB^{\otimes N}.
$$

This uses two whole-row alternatives from the grid.
Thus the full-circle worst cost is at most
$e^{C_\ell Ns/k_N^2}$ times the grid worst cost.
Containment gives the other cost inequality, and the
exponents differ by at most $C_\ell Ns/k_N^2=o(\sqrt N)$
under the stated phase count.

The physical full and recovered experiments of §780 obey
the same comparisons to $o(\sqrt N)$. All alternatives
share the actual appended reference label and the common
reverse preserves each of them. The per-null acceptance
error remains at most $1/N$. $\square$

## 追加锚（本行以下为增补区）

## 794. The sharp number of sampled azimuths at the critical angle

Use the physical experiment and its common recovered experiment in
§§780 and 792–793. Fix $0<m\le 1$, $0<\ell <1$, $\kappa >0$ and a
rejection level $0<\epsilon <1$. Take $\theta_N=\kappa N^{-1/4}$
and write $E_{k,N}$ for the exponent of the $k$ equally spaced
whole-row phases. A common rotation of the grid is immaterial.
The fixed-grid excess has order $\sqrt N$ for every fixed $k$.

**Theorem 794.1 (Sharp phase sampling criterion).**
For any sequence of positive integers $k_N$ one has
$E_{k_N,N}-E_{\mathrm{circ},N}=o(\sqrt N)$ if and only if
$k_N\to\infty$. More precisely, for $k\ge 3$ the upper bound is
$C_\ell Ns^2\sin^2(\pi /k)+O(\log^2(2N))$, uniformly in $k$.
For each fixed $k\ge 1$ there is $a_k>0$ such that

$$
\liminf_{N\to\infty}
\frac{E_{k,N}-E_{\mathrm{circ},N}}{\sqrt N}
 \ge a_k\frac{m\ell^2\kappa ^2}{1-\ell^2}.
$$

**Proof.** For $k\ge3$, fix $q$ and let $s'=s\cos(\pi /k)$. The circle
of transverse radius $s'$ lies in the regular phase polygon.
At each of its phases the corresponding density $A$ is a
convex combination $\sum_i w_i Q_i$ of the grid densities.
Set $X_i=A^{-1/2}Q_i A^{-1/2}$. The eigenvalues of the
$X_i$ lie in a compact interval of $(0,\infty )$ determined
by $\ell $. On that interval $\log x\ge x-1-C(x-1)^2$ for
some $C=C_\ell $. Since $\sum_i w_i X_i=I$, functional calculus
gives

$$
\sum_i w_i\log X_i
  \succeq -C_\ell (s^2-s'^2) I.
$$

Indeed, writing $s_i$ for the two transverse Bloch coordinates
of $Q_i$ and $s_A$ for those of $A$, the norm of $X_i-I$ is
at most $C_\ell |s_i-s_A|$. The weighted sum of the squared
distances is $s^2-s'^2$.

For a unit vector $v$ on the $N$-site ancillary space, set
$B_i=\sum_{j=1}^N(\log X_i)^{(j)}$. The scalar spectral
measure of $B_i$ at $v$ and scalar convexity give

$$
\sum_i w_i\langle v,X_i^{\otimes N}v\rangle
 \ge \exp\!\left(\sum_i w_i\langle v,B_i v\rangle\right)
 \ge \exp\bigl(-C_\ell N(s^2-s'^2)\bigr).
$$

Conjugating by $(A^{1/2})^{\otimes N}$ gives an order
comparison of $A^{\otimes N}$ with the mixture of original
whole-row tensors. Tensoring the common core and evaluating
any test yields $\beta_{k,N}\ge
e^{-C_ell N(s^2-s'^2)}\beta_{mathrm{circ},N}(q,s')$ at
the same rejection level. The subnormalized circle reference is
$G_{\rm circ}=\sqrt d\,e^{(b-\gamma)Z}$ from §792.
Using $\sqrt d\cosh c=\sqrt{1-q^2}/2$ in this expression
gives the diagonal entries $((1+q)/2)(1-s^2/(1-q^2))$ and
$(1-q)/2$ in decreasing $Z$ order. It increases in positive
operator order when $s$ decreases. Theorem 792.1 therefore
bounds $\beta_{\mathrm{circ},N}(q,s')$ below by the original
product-reference optimum. Theorem 793.1 and its product-reference
expansion imply the stated upper bound on the exponent difference.
For $k=1,2$ the corresponding $O(\sqrt N)$ estimate follows
by keeping just one null and one grid alternative as constraints.
The logarithm of that alternative has scalar part
$\tfrac12\log d$ and axial coefficient
$\operatorname{atanh}(\ell)\cos\theta$. Its logarithmic
expectation under the null differs from the circle reference
by $O(\theta^2)$. The single-pair second-order estimate bounds
the difference in finite-copy exponents by $O(\sqrt N)$.

We now construct an actual test giving the fixed-grid lower bound.
Let $h\ge 3$ be a fixed multiple of $k$. On the spin summand of
size $n+1$ write $e_r$ for its $J_z$ weight $-n+2r$ and set
$u=\tanh c$. Associate $e_r$ with the homogeneous polynomial
$\sqrt{\binom n r}\,z_0^{n-r}z_1^r$ on $\mathbb C^2$. The
norm squared in these coordinates is $(n+1)$ times the integral
of the polynomial's absolute square over the unit sphere with
its rotation-invariant probability measure. Indeed the coordinate
phases remove cross terms, and integrating $t^r(1-t)^{n-r}$
over the uniform $t=|z_1|^2$ gives $1/((n+1)\binom n r)$.
In these coordinates $e^{cJ_x/2}$ acts by substitution
$z\mapsto gz$, where $g=e^{cX/2}$ is symmetric.

Take $L=\lfloor \alpha n u^2\rfloor$ for a sufficiently small
positive $\alpha $ depending only on $h$. On each low weight
define $B e_r$ by multiplying its polynomial by
$(1-(z_1/(u z_0))^h)^L$. We use $r\le n/4$ and
$\alpha h\le 1/4$, so all resulting polynomials are homogeneous
of degree $n$. Only weights $r+hj$ occur. This operator on
the low weights commutes with the grid rotations.

For every fixed $r$, the distance from $Be_r$ to $e_r$ tends
to zero as $n u^2\to\infty$, uniformly over spin summands
with $n\ge mN/2$. In fact its squared norm is the sum over
$1\le j\le L$ of

$$
\binom Lj^2 u^{-2hj}\frac{\binom n r}{\binom n {r+hj}}.
\tag{794.1}
$$

Put $d'=hj$. The ratio of binomials equals
$\binom{r+d'}r \binom n r/(\binom n{d'}\binom{n-d'}r)$.
The factor $\binom n r/\binom{n-d'}r$ is at most $2^r$
for $d',r\le n/4$. Using $\binom Lj\le (e L/j)^j$ and
$\binom n {d'}\ge (n/d')^{d'}$ bounds (794.1) by

$$
2^r\binom{r+hj}r
 \left [e^2 h^h \alpha ^2
           \left (\frac{j}{n u^2}\right)^{h-2}\right]^j.
$$

We choose $\alpha $ with $e^2h^h\alpha ^h\le 1/2$.
For fixed $r$ the majorant $2^r\binom{r+hj}r2^{-j}$
is summable, and each fixed $j$ term tends to zero uniformly
because $h\ge 3$.

To bound the cost, rotate the unit coordinates to
$(\zeta_0,\zeta_1)$ with first direction the normalized first
row of $g$. With $\lambda =1/\cosh c$,

$$
(gz)_0=\sqrt{\cosh c}\,\zeta_0,qquad
(gz)_1=\sqrt{\cosh c}\,(u\zeta_0+\lambda\zeta_1).
$$

Use $|(gz)_1|\le e^{c/2}$. Apart from the factor
$\sqrt{\binom n r}\, e^{rc/2}(\cosh c)^{(n-r)/2}$, the
absolute value of the transformed polynomial is at most

$$
|\zeta_0|^{n-r-hL}
\big|\zeta_0^h-(\zeta_0+\lambda\zeta_1/u)^h\big|^L .
\tag{794.2}
$$

Choose $0<\eta<1/4$ so $(1+2\eta)^h-1\le 1/2$.
For $t=|\zeta_1|/u\le \eta$ one has $|\zeta_0|\ge 1/2$.
Factoring $\zeta_0^h$ out of the difference in (794.2)
bounds (794.2) by $2^{-L}$.
For $t>\eta$ the difference is at most $1+(1+t)^h$.
Its log is at most $\log 2+ht\le M t^2$, where
$M=(\log 2)/\eta^2+h/\eta$. The squared first factor of
(794.2) is at most $\exp(-(n-r-hL)u^2t^2)$.
Take $\alpha \le 1/(8M)$. Since $n-r-hL\ge n/2$, the squared
expression is at most $\exp(-n u^2\eta^2/4)$. In the first
region $L\ge \alpha n u^2/2$ for large $n u^2$. Thus a single
constant $A_h=\min(\alpha \log 2,\eta^2/4)>0$ gives

$$
\|e^{cJ_x/2}B e_r\|^2
\le (n+1)\binom n r e^{rc}(\cosh c)^n
                     \exp(-A_h n u^2).
\tag{794.3}
$$

The same bound holds for each grid azimuth, since $B$ preserves
weights modulo $h$ and hence intertwines those rotations on
its domain. On the multiplicity space of each spin representation,
all maps in this construction act as the identity factor.

Let $P$ keep $n\ge mN/2$ and $r\le K_N$ with $K_N\to\infty$
sufficiently slowly and $K_N\le\log\log(3N)$. Hoeffding's
inequality for the total $J_z$, together with $|J_z|\le n$,
bounds the discarded small-spin null mass by $e^{-m^2 N/8}$.
On the retained spins the geometric null tail of §785 bounds
the discarded excitation mass by
$e^{-2(K_N+1)\operatorname{atanh}m}$, interpreted as zero
at $m=1$. Choose the slow cutoff so that
$\sum_{r\le K_N}\|(B-I)e_r\|^2=o(1)$ uniformly on the
retained spins. Such a sequence exists by (794.1) for every
fixed cutoff and uniform $n u^2\to\infty$ there.

Put $H=e^{bJ_z}$ and $V=H^{-1/2}BH^{1/2}P$, extended by
zero off the retained domain. Since $B-I$ only raises weights,
each matrix entry of $V-P$ is at most the corresponding
absolute entry of $B-I$. The Hilbert–Schmidt bound on each
spin summand proves $\|V-P\|=o(1)$ on the whole space.
Thus $W=V/(1+\|V-P\|)$ is a contraction with $\|W-P\|=o(1)$.
For a reference test $T$, the effect
$(I\otimes W)T(I\otimes W^\ast)$ has rejection under each null
at most that of $T$ plus a uniform $\delta_N=o(1)$.
Both nulls commute with $I\otimes P$. Compression changes
the acceptance by at most the discarded null mass. The
operator norm distance between the transformed and compressed
effects is at most $2\|W-P\|$, since both maps are
contractions and $\|T\|\le1$.

For every grid azimuth let $S_\phi=e^{cJ_\phi/2}BP$ on
one spin summand. By (794.3), the sum of its squared column
norms is at most
$\exp(L_N)(\cosh c)^n\exp(-A_h n u^2)$ for a common
$L_N=o(\sqrt N)$. Indeed $r\le K_N$ gives
$\binom n r\le N^{K_N}$ and there are at most $K_N+1$
columns. Since $S_\phi$ vanishes outside $P$, its
positive square obeys

$$
S_\phi^\ast S_\phi\preceq
e^{L_N-A_h n u^2}(\cosh c)^n P .
$$

In the ancillary alternative the exact conjugation is

$$
\begin{aligned}
W^\ast H^{1/2}e^{cJ_\phi} H^{1/2} W
 &=\frac{H^{1/2}S_\phi^\ast S_\phi H^{1/2}}
          {(1+\|V-P\|)^2}\\
 &\preceq e^{L_N-A_h n u^2}(\cosh c)^n H P .
\end{aligned}
$$

The last diagonal factor equals $H e^{-\gamma J_z}e^{2r\gamma}$
on each retained weight $r$. Thus on the entire ancillary
space, including the discarded summands and all
multiplicities,

$$
W^\ast Q_\phi^{\otimes N} W
 \preceq e^{-A_h mN u^2/2+L_N+2K_N\gamma}
               G_{\rm circ}^{\otimes N}.
$$

Here both sides use $d^{N/2}$ from the exact single-copy
factorization. The $2K_N\gamma$ term is $o(\sqrt N)$.
The original alternatives and the reference share the
positive tensor core $Q_0^{\otimes N}$. Tensoring it with
this order comparison and tracing against $T$ bounds the
cost of the transformed effect for every grid phase.
Taking a reference optimizer at rejection
$\epsilon-\delta_N$ gives

$$
\beta_{k,N}(\epsilon)
 \le e^{-A_h mN u^2/2+o(\sqrt N)}
                 \beta_{*,N}(\epsilon-\delta_N).
$$

The fixed-error expansion of the product reference
implies that shifting $\epsilon $ by $\delta_N$ costs
$o(\sqrt N)$. Theorem 792.1 supplies the opposite comparison
$\beta_{\mathrm{circ},N}(\epsilon )\ge \beta_{*,N}(\epsilon )$.
Now $N u^2/\sqrt N\to \ell^2\kappa ^2/(1-\ell^2)$, so the
fixed-grid lower bound holds with $a_k=A_h/2$.
Any integer sequence that fails to diverge has a constant
subsequence. On that subsequence the lower bound excludes
$o(\sqrt N)$ agreement. The upper bound proves agreement
for each diverging sequence. The actual full and recovered
versions differ only by the common reverse acceptance error
from §780 and hence have the same second-order criterion.
$\square $

## 追加锚（本行以下为增补区）

## 795. The size of the error for growing phase grids

Keep the parameters, the two null constraints and the critical
angle of §794. Write $k_N$ for the number of equally spaced
azimuths on row $N$.

**Theorem 795.1 (Matching rate over a growing range of grids).**
If $3\le k_N=o(N^{1/4}/\log N)$, there are positive constants
$c_1,c_2$ depending on the fixed experiment such that for all
sufficiently large $N$,

$$
c_1\frac{\sqrt N}{k_N^2}
\ \le\ E_{k_N,N}-E_{\mathrm{circ},N}\
\le\ c_2\frac{\sqrt N}{k_N^2}.
$$

The same result holds for the physical and common recovered
experiments of §780.

**Proof.** The upper bound follows from Theorem 794.1 since
$k_N^2\log^2 N=o(\sqrt N)$. For the lower bound use the same
polynomial on the same spin summands, now with $h=k_N$,
$\eta=1/(8h)$, $\alpha=a/h^2$, and $a=1/1024$.
These parameters satisfy the cost estimates of §794 uniformly:
$(1+2\eta)^h\le e^{1/4}<3/2$ and
$(\log 2)/\eta^2+h/\eta<72h^2$, so $\alpha$ is below one
eighth the reciprocal of the latter constant. Thus (794.3)
holds with $A_h=a\log 2/h^2$.

Set $M=n u^2$ on each retained spin $n\ge mN/2$, and
let $L=\lfloor aM/h^2\rfloor$. Uniformly over these spins
$M$ is of order $\sqrt N$, $L$ tends to infinity and
$L\ge aM/(2h^2)$ for all sufficiently large $N$. Use
$K=\lceil C_m\log N\rceil$ with a fixed $C_m$ large enough
for the geometric null tail to be at most $N^{-1}$
when $m<1$. At $m=1$ there is no excitation tail.
We next show that the resulting filtered test has an
additional null error $o(1/h^2)$.

For $r\le K$ and $j\le L$, we have $r+hj\le n/2$ for
large $N$. The exact squared coefficient in (794.1) is
bounded by

$$
\left[
  (e L/j)^2\left(\frac{2(r+hj)}{M}\right)^h
\right]^j .
\tag{795.1}
$$

Indeed, the ratio $\binom n r/\binom n{r+hj}$ is the
product of $hj$ factors $(r+i)/(n-r-i+1)$, each
at most $2(r+hj)/n$. The other factor in (794.1) supplies
$u^{-2hj}$ and the binomial estimate for $\binom Lj$.

If $hj\le r$, the base in (795.1) is at most
$e^2a^2 M^2 h^{-4}(4r/M)^h\le C r^3/(h^4 M)$.
We used $4r/M\le1$ and $h\ge3$. The base tends uniformly
to zero, and summing its powers costs at most twice
this bound.

If $hj>r$, the base in (795.1) is at most
$e^2(4h)^h a^2 h^{-4}(j/M)^{h-2}$.
For $j\le\sqrt L$, insert $j/M\le\sqrt a/(h\sqrt M)$.
The base is then at most

$$
e^2 a h^{-2}(4\sqrt a)^h M^{-(h-2)/2}
 \ \le\ \frac{C}{h^4\sqrt M}.
$$

Here $4\sqrt a=1/8$ and $h^2 8^{-h}$ is bounded.
Again the sum of the powers is at most twice the
bound. For $j>\sqrt L$, the base is at most
$e^2(4a/h)^h\le e^{-h}$. Its tail sums to at most
$2e^{-c\sqrt M}$, since $h\sqrt L\ge\sqrt{aM/2}$.
It follows that uniformly on each retained spin

$$
h^4\sum_{r\le K}\|(B-I)e_r\|^2
 \ \le\ C\left(\frac{(K+1)^4}{M}
             +\frac{K+1}{\sqrt M}
             +h^4(K+1)e^{-c\sqrt M}\right)\longrightarrow0.
$$

The last limit uses $h^2=o(M/\log^2 N)$.
The same bound controls the squares of the entries of
$V-P$ because the upward transitions are attenuated
by $H^{-1/2}BH^{1/2}$. Hence $\|W-P\|=o(1/h^2)$
by the construction in §794. Both discarded null tails
are $o(1/h^2)$, and the common acceptance adjustment
$\delta_N$ has this same order.

Apply the exact conjugation of §794. The logarithmic
prefactor from summing the squared column norms is now
$O(\log^2 N)$ because $K=O(\log N)$. The other factor
$2K\gamma$ is also $O(\log^2 N)$. This bounds the grid
cost by the reference testing cost at
$\epsilon-\delta_N$ times

$$
\exp\left(-\frac{a\log 2}{h^2}\frac{mNu^2}{2}
               +O(\log^2 N)\right).
$$

The reference exponent changes by at most
$O(\sqrt N\,\delta_N+\log^2 N)$ by its uniform
fixed-error expansion. Both losses are $o(\sqrt N/h^2)$.
As $Nu^2/\sqrt N$ has the positive limit given in §794,
the lower coefficient can be chosen strictly positive.
The $1/N$ shift in null acceptance for the common reverse
of §780 contributes another $o(\sqrt N/h^2)$ by the same
comparison at shifted rejection levels. $\square$

## 追加锚（本行以下为增补区）

## 796. Angular coverage of arbitrary phase sets

Use the two physical nulls and whole-row alternatives of
§§783, 789 and 792 at $\theta_N=\kappa N^{-1/4}$. Fix the
parameters $0<m\le1$, $0<\ell<1$, $\kappa>0$ and
$0<\epsilon<1$. Let $S_N$ be any nonempty compact set
of sampled azimuths, with largest empty open arc of
length $g_N$ and restricted testing exponent
$E_{S_N,N}(\epsilon)$.

**Theorem 796.1 (Sharp angular coverage at the critical angle).**
The full-circle second order holds for the restricted
experiment exactly when $g_N\to0$:

$$
E_{S_N,N}(\epsilon)-E_{\mathrm{circ},N}(\epsilon)
        =o(\sqrt N)\quad\Longleftrightarrow\quad g_N\to0.
$$

If $g_N\ge g>0$ along a subsequence, the normalized excess
along that subsequence has strictly positive lower limit
bounded below by a constant depending on $g$ and the fixed
experiment. The statement also holds for the common recovered
experiment of §780.

**Proof.** If $g_N<\pi$, every directional support function
of the convex hull of the sampled unit directions is at
least $\cos(g_N/2)$. Thus the hull contains the disk of that
radius. Use the proof of Theorem 794.1 with
$s'=s\cos(g_N/2)$, applying a finite convex combination
to each target point on the smaller circle. The same
centered weights give the uniform operator bound with
exponential cost $C_\ell N(s^2-s'^2)$.
The rest of the circle comparison gives an exponent excess
at most $C_\ell Ns^2\sin^2(g_N/2)+O(\log^2(2N))$.
As $Ns^2=O(\sqrt N)$, this proves sufficiency.

For necessity rotate a fixed missing arc on the subsequence
to the direction of $1$ in the complex plane. Azimuth rotations
preserve both nulls and the circle reference. After reducing
the length of the missing arc if needed, every observed
direction lies on the closed unit arc with azimuth in
$[g/4,2\pi-g/4]$. Choose a compact circular sector $K$
with radial interval $[1/2,3/2]$ and angular interval
$[g/8,2\pi-g/8]$. The observed unit arc has a fixed
positive distance from the boundary of $K$. The complement
of $K$ is connected and $0$ lies outside $K$.
Polynomial Runge approximation applied to $z^{-3}$ on $K$
gives a polynomial $P(z)=1-z^3Q(z)$ satisfying
$|P|\le1/2$ throughout $K$. In particular
$P(0)=1$ and its first two nonconstant Taylor coefficients
vanish. The same polynomial works for every phase set
after the chosen rotation.

In the ancillary order $Z=-1,+1$, put
$A=(1-q)/2$, $t=s/(1-q)$, $d=(1-\ell^2)/4$ and
$\Delta=d/A^2$. The ancillary alternative at zero phase
has the triangular factorization

$$
Q_{0,\mathrm{anc}}=A S^*S,\qquad
S=\begin{pmatrix}1&t\\0&\sqrt\Delta\end{pmatrix},
\qquad G_{\rm circ}=A\operatorname{diag}(1,\Delta).
$$

Let $e_r$ be the normalized excitation vector on a spin
summand of degree $n$. Encode $w=\sum_r w_r e_r$ by
$F_w(z)=\sum_r w_r\sqrt{\binom n r}\,z^r=U_w(\sqrt n z)$.
The action of $S^{\otimes n}$ on the symmetric power
replaces the polynomial argument by $t+\sqrt\Delta z$.
Thus, writing $T=\sqrt n\,t$, the norm and the expectation
of the phase alternative obey

$$
\begin{aligned}
\|w\|^2&=\sum_j R_n(j)j!|[z^j]U_w|^2,\\
\frac{\langle w,Q_\phi^{\otimes n}w\rangle}{A^n}
 &=\sum_j R_n(j)j!
      |[z^j]U_w(T e^{i\phi}+\sqrt\Delta z)|^2,\qquad
R_n(j)=\prod_{i=0}^{j-1}(1-i/n)^{-1}.
\end{aligned}
$$

One may choose the sign of $\phi$ by the coherent
coordinate convention. Reflection of the circular sector
covers the opposite convention. The identity follows
also by expanding $S^{\otimes n}e_r$ in the normalized
excitation basis. For degree $J<n/2$, the factors
$R_n(j)$ lie between one and $e^{C J^2/n}$ for $j\le J$
by the logarithm of the product. The sum with factors
$R_n(j)$ removed is exactly the squared Gaussian norm
$\int_{\mathbb C}|U(z)|^2 e^{-|z|^2}d^2z/\pi$.

Choose a fixed sufficiently small $\eta>0$ and set
$L=\lfloor\eta T^2\rfloor$, $p_T(z)=P(z/T)^L$.
There is a constant $B$ with
$\log^+|P(w)|\le B|w|^2$ for all $w$, from the cubic
contact at zero and polynomial growth at infinity.
Hence $z^r(p_T(z)-1)$ tends to zero in Gaussian norm
for every fixed $r$. Indeed it tends to zero pointwise
and its square times the Gaussian is bounded by a
fixed polynomial times $e^{-|z|^2/2}$ as soon as
$2\eta B\le1/2$.

Choose $\rho>0$ so that
$e^{i\phi}+\sqrt\Delta z/T\in K$ for every observed
phase and $|z|\le\rho T$. This choice is uniform
because $\Delta$ is bounded above by
$D=(1+\ell)/(1-\ell)$ and the observed arc lies in
the interior of $K$. Inside that disk the squared
modulus of the polynomial factor is at most $2^{-2L}$.
Outside the disk,

$$
\log^+|P(e^{i\phi}+\sqrt\Delta z/T)|
 \le B(\rho^{-1}+\sqrt D)^2|z/T|^2 .
$$

Decreasing $\eta$ again leaves at least half the
Gaussian exponent in the outer region. Reserve a
quarter of it for integrating the fixed factor
$|T e^{i\phi}+\sqrt\Delta z|^{2r}$. The resulting
Gaussian squared norm of
$(T e^{i\phi}+\sqrt\Delta z)^r p_T(T e^{i\phi}+\sqrt\Delta z)$
is bounded by a fixed polynomial in $T$ times
$e^{-cT^2}$, with $c=\min(2\eta\log 2,\rho^2/4)>0$.
All choices are uniform over the observed arc.

Keep spins $n\ge\alpha N$, with $0<\alpha<m$, and
excitations $0\le r\le K_0$ for a fixed integer $K_0$.
Let $\Pi$ be this projection. On each retained spin send
$e_r$ to the vector with coherent polynomial
$\sqrt{\binom n r}z^r p_{\sqrt n t}(\sqrt n z)$.
Use zero on the complement and identity on multiplicities.
The degree is $O(n t^2)$ and the finite-spin comparison
therefore costs $e^{O(N t^4)}=e^{O(1)}$.
Let $W_0$ be this map before normalization. The coherent
polynomial of the difference $W_0 e_r-e_r$, in the
scaled variable, is exactly
$\sqrt{\binom n r}\,n^{-r/2}z^r(p_T(z)-1)$.
Apply the coefficient bound to this difference itself.
Its squared norm is at most
$e^{C J^2/n}\binom n r n^{-r}\|z^r(p_T-1)\|_{\rm G}^2$,
where $\|\cdot\|_{\rm G}$ is the Gaussian norm.
The first factor stays bounded and the last factor
tends to zero uniformly because the smallest retained
$T$ tends to infinity. With $K_0+1$ columns on each
spin, this gives $\|W_0-\Pi\|=o(1)$. Dividing by
$1+\|W_0-\Pi\|$ gives the contraction $W$ with
$\|W-\Pi\|=o(1)$.

The actual spin blocks of the alternative and the circle
reference have the same determinant factor $d^{(N-n)/2}$.
This is the determinant factor in the tensor power
decomposition into symmetric powers. The squared
Gaussian norm bound bounds every retained diagonal
of $W^*Q_\phi^{\otimes N}W$ by the reference diagonal
times $\exp(-c\alpha Nt^2+O_{K_0}(\log N))$.
Here $\Delta$ stays uniformly positive, so the
fixed factors $\Delta^r$ only change the constant.
Cauchy–Schwarz bounds a positive matrix by its diagonal
times dimension $K_0+1$. This gives the same operator
estimate on the retained subspace, with that factor
included in the error term.

The null mass outside $\Pi$ is at most
$\delta_{K_0}+e^{-(m-\alpha)^2N/2}$, where
$\delta_{K_0}=\exp[-2(K_0+1)\operatorname{atanh}m]$
for $m<1$ and is zero for $m=1$. The conditional
excitation law is geometric and the small-spin
bound follows by measuring the sum of the $Z$ signs,
as in §§785 and 794. Conjugate the reference test
by $W$ and its adjoint, tensoring with the unchanged
core operations. The two null constraints remain
satisfied if the reference rejection level is decreased
by $\delta_{K_0}+o(1)$. In fact $\Pi$ commutes with
both nulls and replacing $\Pi$ by $W$ changes each
acceptance by at most $2\|W-\Pi\|$.
The bound on the alternative costs and the uniform
reference law of §§792–794 now give

$$
\liminf\frac{E_{S_N,N}(\epsilon)-E_{\mathrm{circ},N}(\epsilon)}
                  {\sqrt N}
 \ \ge\ \frac{c\alpha\ell^2\kappa^2}{(1-\ell)^2}
    +\sqrt {V_0}\,[\Phi^{-1}(\epsilon-\delta_{K_0})
                         -\Phi^{-1}(\epsilon)]
$$

along the chosen subsequence. Here $V_0$ is the limiting
reference variance. First increase the fixed $K_0$,
then let $\alpha$ increase to $m$. This gives a uniform
strictly positive lower bound. The common recovery of
§780 preserves the actual phase alternatives and adds
an acceptance shift of at most $1/N$, which vanishes
in the same reference comparison. $\square$

**Corollary 796.2 (An explicit fixed-grid coefficient).**
For a fixed equally spaced grid of $k\ge3$ phases, the
normalized liminf in Theorem 796.1 is at least
$m\ell^2\kappa^2\log 2/[64 k^2(1-\ell^2)]$.

**Proof.** In the same construction use $P(z)=1-z^k$,
$\rho=1/(4k\sqrt D)$ and $\eta=1/(128 k^2D)$.
On each translated disk,
$|1-(1+\sqrt\Delta z/T)^k|\le e^{1/4}/4<1/2$.
For $|z/T|\ge\rho$, writing $v=|z/T|$ gives
$\log^+|1-(1+\sqrt\Delta z/T)^k|
\le\log 2+k\log(1+\sqrt D v)\le20 k^2D v^2$.
Also $\log(1+|z|^k)\le k|z|^2$ for all $z$.
These constants give the preceding two Gaussian estimates
with $c=2\eta\log 2<\rho^2/4$. Substitute this $c$ and
$D=(1+\ell)/(1-\ell)$ in the lower bound. $\square$

The finite tensor factorization and explicit grid filter
were developed in an independent Codex CLI proof. The
missing-arc criterion uses polynomial approximation on
a sector together with the same physical collective test.
[Runge's theorem](https://mathworld.wolfram.com/RungesTheorem.html)

## 追加锚（本行以下为增补区）

## 797. An angular restriction on the simultaneous-collapse coefficient

Work in the physical coordinates of Continuation IX §§727–735 at Theory revision `051ff8ce4579af5313adf0fc16964137af96b980`, using the supported entropy integral of Continuation I §90 at the same revision. Let $\Phi$ be finite-dimensional CPTP with densities satisfying $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. Write $P=\Phi(\rho)$, $Q=\Phi(\sigma)$, and assume both have rank two. Let $p_0=1-p$, $p$ and $q_0=1-q$, $q$ be their respective ordered spectra. In this section $e=\|\rho-\mathcal R_{\sigma,\Phi}(P)\|_1$ is the full trace norm of the actual ordinary Petz error, and $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)>0$ is the true Umegaki loss; logarithms are natural. In the mixed bases of Continuation IX §§727–735 use an overlap matrix $U$ rephased to entries $c,-s,s,c$, where $c,s\ge0$ and $c^2+s^2=1$.

**Theorem 797.1 (Angular bound at simultaneous collapse).** For every fixed $\epsilon>0$, as $p,q\to0$ in the sector $s\ge\epsilon$, uniformly in joint dimension, source rank and supported roots,
$$

\frac{e^2}{\Delta}\le 7+\sqrt{1+8s^2}+o_\epsilon(1).

$$
In particular if $\epsilon\le s\le1-\epsilon$, the simultaneous-collapse coefficient is strictly below ten. The bound includes complex environment blocks with no fixed spectrum or rank assumptions.

*Proof.* Use the supported logistic Fourier estimate and opposite blocks of Continuation IX §728. Remove the common phase of each cell. For a cell write $M=C+xA+yB$ for its Fourier mean, where $x=k(\log(p_0/p)),y=k(\log(q_0/q))$. Its centered endpoint is $(1-x)A+(1-y)B$. The energy splits exactly into the squared norm of all means, denoted $\|M_{\rm all}\|_2^2$, plus the centered energies $E_+,E_-$ of the opposite pairs $(00,11)$, $(10,01)$. Their sum is at most $\Delta$. In these pairs select the $p_0$ column. Set $Z=X_{01}$, $W=Y_{01}$, $a=\|Z\|_2$, and $b=s\sqrt{p_0/q}\,\|W\|_2$.

The plus pair has $A$-norm $sa$ at each cell. Its $B$-norms are $b,r b$ with $r=\sqrt{pq/(p_0q_0)}\to0$. For this pair the mutual kernel is $z_+=k(\log(p_0/p)+\log(q_0/q))\to0$. Its centered energy satisfies
$$

E_+\ge (1-x^2-y^2-|z_+-xy|)\bigl(2s^2a^2+(1+r^2)b^2\bigr).

$$
Indeed each square term is multiplied by $1-x^2$ or $1-y^2$, and the mixed term is bounded in absolute value by $|z_+-xy|$ times the sum of these unweighted square terms by $2uv\le u^2+v^2$. Since $s\ge\epsilon$, this proves $a,b=O_\epsilon(\sqrt{\Delta})$, uniformly over all roots. Using the same estimate on the mixed term in both directions, and $r,x,y,z_+\to0$, gives
$$

E_+=2s^2 a^2+b^2+o_\epsilon(\Delta).

$$

For the minus pair the $A$-norm at each cell is $ca$. Its two $B$-norms are $c\sqrt{p_0/q_0}\|W\|_2$ and $c\sqrt{p/q}\|W\|_2$. After substitution for $b$, both are $O_\epsilon((\sqrt p+\sqrt q)\sqrt{\Delta})$. The mutual kernel $k(\log(p_0/p)-\log(q_0/q))$ is bounded by one, including at coalescence. Thus both its quadratic and mixed $B$ terms are $o_\epsilon(\Delta)$. The centered energy is $E_-=2c^2a^2+o_\epsilon(\Delta)$, so
$$

E_++E_-=2a^2+b^2+o_\epsilon(\Delta).

$$

Let $N$ be the pair of centered endpoint blocks in the selected column. The two central $A$-norms are at most $sa,ca$. In the plus selected block the $B$-norm is at most $b$, and the minus $B$-norm is $o_\epsilon(\sqrt\Delta)$. The triangle inequality within each gives
$$

\|N\|_2^2\le (sa+b)^2+c^2a^2+o_\epsilon(\Delta)
             \le \lambda_s(2a^2+b^2)+o_\epsilon(\Delta),
\qquad \lambda_s=\frac{3+\sqrt{1+8s^2}}4.

$$
This is the larger eigenvalue of the real symmetric matrix with diagonal $1/2,1$ and off-diagonal $s/\sqrt2$ acting on $(\sqrt2a,b)$. No relative phase or alignment hypothesis is required in the norm bound.

At $t=0$, the selected column discrepancy is the sum of $N$ and the selected means. Its squared norm is bounded by $(1+\lambda_s)\bigl(\|M_{\rm all}\|_2^2+2a^2+b^2\bigr)+o_\epsilon(\Delta)$, by Cauchy–Schwarz and the fact that the selected means have squared norm at most $\|M_{\rm all}\|_2^2$. The total energy bound therefore gives $\|D_0\|_2^2\le(1+\lambda_s)\Delta+o_\epsilon(\Delta)$. For $D_1$ use the full endpoint estimate $\|D_1\|_2^2\le (2+1/\sqrt2)\Delta$. The weighted trace estimate in Continuation IX §735 yields $e^2/\Delta\le4(1+\lambda_s)+o_\epsilon(1)$. For an explicit check of the uniform remainder, put

$$
\alpha=x^2+y^2+|z_+-xy|,\qquad d=1-\alpha,\qquad
h=p/p_0+q/q_0.
$$

For sufficiently small $p,q$ one has $d\ge1/2$ and the plus-pair lower bound gives $2s^2a^2+(1+r^2)b^2\le\Delta/d$. Hence the estimates above can be taken as

$$
\begin{aligned}
|E_++E_--(2a^2+b^2)|&\le\mu\Delta,\\
\|N\|_2^2&\le\lambda_s(2a^2+b^2)+\nu\Delta,\\
\mu&=\frac{\alpha+r^2}{d}
       +\frac{x^2+h+2\sqrt h}{\epsilon^2d},&
\nu&=\frac{\sqrt{2h}+h}{\epsilon^2d}.
\end{aligned}
$$

Here $|z_--xy|\le1$ is enough for the minus pair, including $z_-=1$. The two small minus-pair weights after substitution are exactly $(c/s)\sqrt{q/q_0}\,b$ and $(c/s)\sqrt{p/p_0}\,b$. Thus neither $\mu$ nor $\nu$ requires a bound on $p/q$, and both tend to zero uniformly on $s\ge\epsilon$. More explicitly, the preceding Cauchy–Schwarz and column-weight steps give

$$
\frac{\|D_0\|_2^2}{\Delta}
 \le(1+\lambda_s)(1+\mu+\nu/\lambda_s),\qquad
\frac{e^2}{\Delta}
 \le4\left[\sqrt{(1+\lambda_s)(1+\mu+\nu/\lambda_s)}
                  +\sqrt{pK_0}\right]^2,
\quad K_0=2+1/\sqrt2.
$$

Since $1\le\lambda_s\le3/2$, these are uniform bounds after division by the true $\Delta$, irrespective of its rate of decay, every matrix and all dimensions. $\square$

The result uses the true supported entropy integral from Continuation I §90 and the physical selected columns of Continuation IX §735. The angular argument is a repo-derived continuation of those coordinates; an independent Codex audit checked the signed rows, arbitrary relative collapse rates, the entropy-normalized remainders and the two-by-two eigenvalue identity. It restricts the simultaneous-collapse branch of Open Problem 8.1. [Yang, arXiv:2609.33815v2](https://arxiv.org/abs/2609.33815v2)

## 追加锚（本行以下为增补区）

## 798. The loss-scale approach to orthogonal retained lines

Keep the physical setting of Theorem 797.1: a finite CPTP map, supported densities with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$, rank-two retained marginals with ordered spectra $(p_0,p)=(1-p,p)$ and $(q_0,q)=(1-q,q)$, the true Umegaki loss $\Delta>0$, and the full trace error $e$ of the actual ordinary Petz return. Use natural logarithms and support inverses. In the mixed retained bases write $U=\left(\begin{smallmatrix}c&-s\\s&c\end{smallmatrix}\right)$ with $c,s\ge0$ and $c^2+s^2=1$. Thus $c$ is the overlap of the dominant retained lines, whereas the angle variable $\delta$ of Continuation I §98 is $s$. All limits below allow varying finite dimensions, source ranks and singular supported joint roots.

**Theorem 798.1 (Coefficient at near orthogonality).** Suppose $p,q\to0$ and $s\to1$. Put

$$
\gamma=\limsup\frac{c}{\sqrt\Delta},\qquad
d=\min\left(\sqrt2\,\gamma,\sqrt{\frac25}\right),
$$

using the second entry in the minimum when $\gamma=\infty$. Then

$$
\limsup\frac{e^2}{\Delta}
\le4\left(d+\sqrt{\frac32(1-d^2)}\right)^2.
$$

In particular $c=o(\sqrt\Delta)$ gives coefficient at most six. Any such sequence whose score tends to ten must satisfy $\liminf c/\sqrt\Delta\ge1/\sqrt5$.

*Proof.* Write $M_{\rm all}$ for the Fourier means and $E_+,E_-$ for the centered energies of the opposite pairs $(00,11)$ and $(10,01)$, as in §797 and Continuation IX §728. Set $v=(E_++E_-)/\Delta\in[0,1]$. The physical integral gives

$$
\|M_{\rm all}\|_2^2\le(1-v)\Delta.
$$

Select cells $(00)$ and $(10)$ in the $p_0$ column, with means $M_+,M_-$ and centered endpoints $N_+,N_-$. The estimates in §797 are applicable with, for example, $s\ge1/2$ eventually. With $a=\|X_{01}\|_2$ and $b=s\sqrt{p_0/q}\,\|Y_{01}\|_2$, they give $a,b=O(\sqrt\Delta)$, $E_++E_-=2a^2+b^2+o(\Delta)$, and

$$
\|N_-\|_2=o(\sqrt\Delta),\qquad
\|N_+\|_2^2\le\frac32v\Delta+o(\Delta).
$$

The first follows from $ca=o(\sqrt\Delta)$ and the negligible minus-pair reference blocks. For the plus cell, $M_+=C_++xA_++yB_+$, where $x=k(\log(p_0/p))\to0$ and $y=k(\log(q_0/q))\to0$. Hence $M_+=C_++o(\sqrt\Delta)$. Its constant block is

$$
C_+=c\left(X_{00}-\sqrt{p_0/q_0}\,Y_{00}\right).
$$

Both diagonal blocks are positive operators on the same environment space, so $\operatorname{Re}\operatorname{Tr}(X_{00}Y_{00})\ge0$. Their actual marginal masses imply

$$
\|C_+\|_2^2
\le c^2\left(\|X_{00}\|_2^2+\frac{p_0}{q_0}\|Y_{00}\|_2^2\right)
\le2p_0c^2.
$$

The two selected rows are orthogonal Hilbert–Schmidt coordinates. Using their total mean budget for the square terms, and both bounds on $M_+$ for the cross term, gives

$$
\frac{\|D_0\|_2^2}{\Delta}
\le1+\frac v2+
2\min\left(\sqrt{1-v},\frac{\sqrt2c}{\sqrt\Delta}\right)
\sqrt{\frac{3v}{2}}+o(1).
$$

For infinite $\gamma$ retain just $\sqrt{1-v}$. Continuation IX §§727 and 735 give $\|D_1\|_2^2\le K_0\Delta$, $K_0=2+1/\sqrt2$, and

$$
\frac{e}{2\sqrt\Delta}
\le\sqrt{p_0}\frac{\|D_0\|_2}{\sqrt\Delta}+\sqrt{pK_0}.
$$

For $m\ge0$, maximize $1+v/2+2\min(\sqrt{1-v},m)\sqrt{3v/2}$ on $[0,1]$. Without the cap its maximum is $5/2$, at $v=3/5$. If $m<\sqrt{2/5}$, the capped branch increases up to $v=1-m^2$ and the uncapped branch decreases thereafter. The maximum is therefore $(m+\sqrt{3(1-m^2)/2})^2$. This proves the stated formula. It is strictly below ten when $\gamma<1/\sqrt5$; applying that strict gap to any contrary subsequence proves the necessary lower limit. All error estimates above are relative to $\Delta$ and independent of dimension. $\square$

## 799. The rare-population constraint at aligned collapse

Use the physical convention of §798 and suppose $p,q\to0$, $s\to0$, with $\Delta>0$. Put $r=\sqrt{pq_0/(p_0q)}$. For $t\in(0,\infty)\setminus\{1\}$ define

$$
z_t=k(2\log t),\qquad
L(t)=\frac12+
\frac{\left(1-z_t(1+t)/2\right)^2}
{1+t^2-z_t^2(1+t)^2/2},
\qquad L(1)=\frac57,\quad L(\infty)=\frac12.
$$

**Theorem 799.1 (Aligned escape requires the smaller source population).** If $r\to t\in(0,\infty]$, then

$$
\limsup\frac{e^2}{\Delta}
\le4\bigl(1+\max(1,L(t))\bigr)<10.
$$

For every $b_*>0$ there is a uniform strict asymptotic gap below ten on the sector $p/q\ge b_*$. Consequently any aligned simultaneous-collapse sequence with score tending to ten has $p/q\to0$.

*Proof.* Retain the two means and centered energies of §797, but do not assume a lower bound on $s$. Coercivity of the plus-pair centered Fourier energy still gives $b_+:=s\sqrt{p_0/q}\,\|Y_{01}\|_2=O(\sqrt\Delta)$. Put $Z=X_{01}$ and $W=Y_{01}$. The reverse triangle inequality in the Fourier Hilbert space of the minus pair gives

$$
\sqrt{2(1-x^2)}\,c\|Z\|_2
\le\sqrt{E_-}+c\sqrt{(1-y^2)(p_0/q_0+p/q)}\,\|W\|_2.
$$

After multiplication by $s$, the second term on the right is at most $c\sqrt{q/q_0+p/p_0}\,b_+$. Since $s\to0$ and $c\to1$, it follows that $s\|Z\|_2=o(\sqrt\Delta)$. This argument also covers $s=0$ directly. The other plus-pair reference block has norm $b_+\sqrt{pq/(p_0q_0)}=o(\sqrt\Delta)$. Therefore

$$
E_+=b_+^2+o(\Delta),\qquad \|N_+\|_2^2\le E_++o(\Delta).
$$

In the selected minus cell denote its nonconstant blocks by $A,B$. The equal source norms and common real cross term in Continuation IX §735 give

$$
\begin{aligned}
E_-&=a_1\|A\|_2^2+b_1\|B\|_2^2+2d_1\operatorname{Re}\langle A,B\rangle,\\
a_1&=2(1-x^2),\quad b_1=(1-y^2)(1+r^2),\quad d_1=(z-xy)(1+r),\\
N_-&=(1-x)A+(1-y)B,\qquad z=k(2\log r).
\end{aligned}
$$

For $r\ne1$ the Schur complement is strictly positive, since the centered Fourier covariance is positive semidefinite and

$$
b_1-\frac{d_1^2}{a_1}
=\frac{(1-y^2)(1-r)^2}{2}
+\frac{(1+r)^2}{2}\,
\frac{(1-x^2)(1-y^2)-(z-xy)^2}{1-x^2}.
$$

Completing the square and applying weighted Cauchy–Schwarz gives $\|N_-\|_2^2\le K_-E_-$, where

$$
K_-=\frac{(1-x)^2}{a_1}
+\frac{\left(1-y-(1-x)d_1/a_1\right)^2}{b_1-d_1^2/a_1}.
$$

For a finite limit $t\ne1$ this tends to $L(t)$. At exact $r=1$, one has $x=y,z=1$, and $E_-=2(1-x^2)\|A+B\|_2^2$, so the applicable coefficient is $(1-x)/(2(1+x))\to1/2$.

To handle approach to coincidence through $r\ne1$, set $h=r-1$. The logistic expansion and slope estimate give

$$
z=1-h^2/6+o(h^2),\qquad
|x-y|\le\max(x,y)|\log r|=o(|h|).
$$

The exact identities

$$
\begin{aligned}
1-y-(1-x)d_1/a_1
&=\frac{(1-r)/2+(x-y)+(1-z)(1+r)/2+xy(r-1)/2}{1+x},\\
(1-x^2)(1-y^2)-(z-xy)^2
&=1-z^2-(x-y)^2-2xy(1-z)
\end{aligned}
$$

give numerator $-h/2+o(|h|)$, covariance determinant $h^2/3+o(h^2)$, and Schur complement $7h^2/6+o(h^2)$. Hence $K_-\to1/2+3/14=5/7$ on unequal-odds approaches. Together with exact coincidences this proves $\limsup K_-\le5/7$ when $r\to1$. At $r\to\infty$, the Schur complement divided by $r^2$ tends to one and the numerator divided by $r$ tends to zero; thus $K_-\to1/2$.

For finite $t>0$, $t\ne1$, one has $L(t)<3/2$. Indeed, at $x=y=0,r=t$, the difference $(3/2)E_--\|A+B\|_2^2$ has diagonal coefficients $2,(1+3t^2)/2$ and cross coefficient $3z_t(1+t)-2$. At $z=0$ the squared determinant margin is $12t^2>0$; at $z=1$ it is $3(t-1)^2\ge0$. Since $0<z_t<1$, convexity of the absolute cross coefficient proves strict positive definiteness. The function $L$ with the stated extensions is continuous on every compactified interval $[t_0,\infty]$, $t_0>0$, and has maximum strictly below $3/2$ there.

Add the two selected centered estimates and use their complete means with Cauchy–Schwarz. This bounds $\|D_0\|_2^2$ by $(1+\max(1,L(t)))\Delta+o(\Delta)$, with an upper-limit interpretation at $t=1$. The $p$ column contributes $o(\sqrt\Delta)$ to the weighted trace bound of Continuation IX §735. This proves the displayed result. If $p/q\ge b_*$ then $r$ is eventually bounded below; compactification and the preceding strict maximum give a uniform gap. A subsequence proves the final necessity statement. $\square$

Continuation I §98 applies to the different rate condition $s=O(\sqrt\Delta)$ with $\Delta\to0$, and gives $(\sqrt2+4\limsup s/\sqrt\Delta)^2$, including coefficient two for $s=o(\sqrt\Delta)$. Theorem 799.1 requires only $s\to0$ and imposes no loss-decay hypothesis. These conclusions complement the angular restriction of §797; they do not establish the unrestricted coefficient-six conjecture or the attainability of ten.

The proofs are repo-derived continuations of Continuation IX §§727–741 and Continuation I §§90, 98 at Theory revision `051ff8ce4579af5313adf0fc16964137af96b980`. The owner supplied the endpoint and preceding angular derivations; a separate Codex review checked the positive diagonal-block step, the scalar maximization, the signed complex pairing, and the coincident-odds limit by exact local algebra. Section 797 is a prerequisite append, absent from that pinned volume. The Lean baseline `401a22d3f86164522ccece0f05f96416b1618c28` was read only; no new Lean or official acceptance is claimed.

## 追加锚（本行以下为增补区）

## 800. A coherence sector with finite coefficient nine and asymptotic coefficient eight

Use the supported finite-channel setting and actual Stinespring coordinates of Continuation IX §§727, 731 and 735. Thus $P=\Phi(\rho)$ and $Q=\Phi(\sigma)$ both have rank two, their ordered spectra are $(p_0,p)=(1-p,p)$ and $(q_0,q)=(1-q,q)$, with $0<p,q\le1/2$, and $X,Y$ are the positive joint roots in their respective retained eigenbases. Define

$$
\begin{aligned}
s_A&=\|X_{01}\|_2^2,\qquad s_B=\|Y_{01}\|_2^2,\\
x&=k(\log(p_0/p)),\quad y=k(\log(q_0/q)),\quad \omega=\max(x,y),\\
\widehat\rho&=\sigma^{1/2}\Phi^*(Q^{-1/2}PQ^{-1/2})\sigma^{1/2},\\
e&=\|\rho-\widehat\rho\|_1,\qquad
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q).
\end{aligned}
$$

Here $k(u)=(u/2)/\sinh(u/2)$, $k(0)=1$, the inverse is on the support, the trace norm is full, and logarithms are natural. No retained-angle condition or positive joint spectral floor is imposed.

**Theorem 800.1 (Physical coherence sector).** If

$$
q\le p,\qquad \omega\le\frac1{100},\qquad s_B\ge10000pq,
$$

then $e^2\le9\Delta$, strictly when $\Delta>0$. Along any sequence with $p,q\to0$, $\Delta>0$, $q\le p$ and $pq/s_B\to0$,

$$
\limsup\frac{e^2}{\Delta}\le8.
$$

More generally, retain simultaneous collapse and $pq/s_B\to0$, and suppose

$$
\limsup\frac{q/q_0}{p/p_0}\le M<\infty,
\qquad M\ge0.
$$

Then the last coefficient can be replaced by

$$
C(M)=\max\left(8,10-\frac4{M+1}\right)<10.
$$

These bounds are uniform over finite dimensions, source ranks, complex root blocks and retained angles; they do not require $\Delta\to0$.

*Proof.* Rephase $U$ to $\left(\begin{smallmatrix}c&-s\\s&c\end{smallmatrix}\right)$, and use rows in the $Q$ basis and columns in the $P$ basis. With retained matrices lifted by the environment identity,

$$
S=UX,\qquad T=Yq^{-1/2}Up^{1/2},\qquad D=S-T.
$$

The products $SS^*$ and $TT^*$ are the actual dilated source and ordinary return. After removal of each cell's global phase, the Fourier amplitude is $C_{ij}+e^{it\alpha}A_{ij}+e^{it\beta}B_{ij}$, with coefficients exactly as in Continuation IX §728. Its physical energy $I$ is at most the true loss $\Delta$, by Continuation I §90.

In either opposite pair list its $p_0$ cell first. Section 735 gives

$$
\begin{gathered}
\|A_0\|_2=\|A_1\|_2=a,\quad
\|B_0\|_2=hb,\quad\|B_1\|_2=h'b,\\
\operatorname{Re}\langle A_0,B_0\rangle=hR,\quad
\operatorname{Re}\langle A_1,B_1\rangle=h'R,\quad |R|\le ab.
\end{gathered}
$$

For $Z=X_{01}$ and $W=Y_{01}$ the plus pair $(00,11)$ has $a=s\sqrt{s_A}$, $b=s\sqrt{s_B}$, $R=s^2\operatorname{Re}\operatorname{Tr}(ZW)$ and $(h,h')=(\sqrt{p_0/q},\sqrt{p/q_0})$. The minus pair $(10,01)$ has $a=c\sqrt{s_A}$, $b=c\sqrt{s_B}$, $R=-c^2\operatorname{Re}\operatorname{Tr}(ZW^*)$ and $(h,h')=(\sqrt{p_0/q_0},\sqrt{p/q})$. The two generally different complex cross terms are retained.

Put $\tau=h'/h$, $z=k(2\log\tau)\in[0,1]$ and

$$
E_0=2a^2+(h^2+h'^2)b^2+2z(h+h')R,\qquad
V(\tau)=\max\left(1,\frac12+\frac1{1+\tau^2}\right).
$$

The selected uncentered norm obeys

$$
\|A_0+B_0\|_2^2\le V(\tau)E_0.
$$

At $z=0$, bound the norm by $(a+hb)^2$ and use weighted Cauchy–Schwarz with weights $2,1+\tau^2$. At $z=1$, $E_0=\|A_0+B_0\|_2^2+\|A_1+B_1\|_2^2$. Affinity in $z$ proves the inequality throughout the interval without division by energy. In particular $\tau\ge1$ gives coefficient one.

For the plus pair there is a second improvement. Put

$$
\varepsilon=\sqrt{pq/s_B}<\frac14,\qquad
H(\varepsilon)=\frac{(1+\varepsilon)^2}{1-4\varepsilon}.
$$

The positive-root budget $s_A\le p_0p$ of Continuation IX Lemma 731.1 gives $a/(hb)\le\varepsilon$, whenever $s\ne0$. Also $\tau\le1$. Writing $v=hb$, one gets

$$
\|A_0+B_0\|_2^2\le(1+\varepsilon)^2v^2,\qquad
E_0\ge v^2-2(1+\tau)av\ge(1-4\varepsilon)v^2.
$$

Thus the plus-pair coefficient is at most $H(\varepsilon)$. At $s=0$ all its nonconstant blocks vanish, so the same undivided conclusion holds.

For centering, concatenate the two $A$ blocks and the two $B$ blocks and set $L=xA+yB$, $M=C+L$. The centered energy is $E_c=E_0-\|L\|_2^2$ and the selected centered endpoint is $N=A_0+B_0-L_0$. The estimate already proved in Continuation IX §736 is

$$
\|L\|_2^2\le\eta E_0,\qquad \eta=\frac{11}{2}\omega^2.
$$

Indeed its coefficient is $(x+y)^2/[2(1+z)]+(x-y)^2/[2(1-z)]$ when $z<1$. The slope bound $|k'|\le k/2$ between frequency moduli and $1-k(u)\ge u^2/(24+u^2)$ give $(x-y)^2/(1-z)\le7\omega^2$, by separating $|u|\le2$ and $|u|\ge2$; the first summand is at most $2\omega^2$. At $z=1$ one has $x=y$, $L=x(A+B)$, so coincidence is included.

Consequently, if $\|A_0+B_0\|_2^2\le\Lambda E_0$ and $\eta<1$, then

$$
\|N\|_2^2\le\lambda E_c,\qquad
\lambda=\frac{(\sqrt\Lambda+\sqrt\eta)^2}{1-\eta}.
$$

This follows by the triangle inequality and $E_c\ge(1-\eta)E_0$. If $E_c=0$, then $E_0=N=0$, so the conclusion is still valid. Use this for both pairs with

$$
\tau_-^2=\frac{pq_0}{p_0q},\qquad
\Lambda=\max\bigl(H(\varepsilon),V(\tau_-)\bigr).
$$

Cauchy–Schwarz restores each selected mean with factor $1+\lambda$. Both full paired energies sum to $I\le\Delta$. The old full endpoint bound and the physical column masses of Continuation IX §§727, 735 therefore give

$$
\begin{gathered}
\|D_0\|_2^2\le(1+\lambda)\Delta,\quad
\|D_1\|_2^2\le K_0\Delta,\quad K_0=2+1/\sqrt2,\\
\|S_j\|_2^2=\|T_j\|_2^2=p_j,\qquad
e\le2\sum_j\sqrt{p_j}\,\|D_j\|_2,\\
e^2\le4\left[\sqrt{p_0(1+\lambda)}+\sqrt{pK_0}\right]^2\Delta.
\end{gathered}
$$

Every comparison is undivided in $\Delta$, including zero loss.

Under the finite hypotheses, $\tau_-\ge1$, $\varepsilon\le1/100$, and $\eta\le11/20000$. Hence

$$
\Lambda\le\frac{10201}{9600}<\left(\frac{26}{25}\right)^2,
\quad\sqrt\eta<\frac3{125},\quad
\lambda<\frac{(133/125)^2}{1-11/20000}
=\frac{566048}{499725}<\frac65.
$$

Also $s_B\le q_0q$ implies $p\le q_0/10000\le1/10000$. Since $\sqrt{11/5}<89/60$ and $\sqrt{K_0}<5/3$, the bracket in the trace estimate is strictly smaller than $89/60+1/60=3/2$. This proves coefficient nine.

At simultaneous collapse $\omega,\eta,\varepsilon\to0$. Under $q\le p$ one has $\tau_-\ge1$, so $\Lambda,\lambda\to1$ and the coefficient tends to eight. More generally, writing $w=(q/q_0)/(p/p_0)=1/\tau_-^2$, the limit superior of both $\Lambda$ and $\lambda$ is at most $\max(1,1/2+M/(1+M))$. The finite parameter estimate gives exactly $C(M)$. $\square$

In each opposite pair the asymptotic selected centered coefficient is therefore at most one under the coefficient-eight hypotheses; under the finite hypotheses it is at most $6/5$. The general bounded-odds sector has an asymptotic margin at least $\min(1/2,1/(M+1))$ below the factor $3/2$ of Continuation IX Lemma 740.1. This excludes that selected-pair equality mechanism in the stated sector. It does not classify equality for the true entropy/trace ratio. The physical family of IX §737 has $q/p\to\infty$ and escapes the bounded-odds hypothesis.

An exact rational fixture shows the finite sector is nonempty with noncommuting retained marginals and genuinely complex cross terms. Take a retained qubit and environment qubit, $t=2^{-16}$, and

$$
\begin{gathered}
Z=\begin{pmatrix}0&(1+i)/5\\(2+i)/5&0\end{pmatrix},\qquad
W=\begin{pmatrix}0&(2-i)/7\\(1+3i)/7&0\end{pmatrix},\\
X_{\rm raw}=\begin{pmatrix}I&2tZ\\2tZ^*&3tI\end{pmatrix},\quad
Y_{\rm raw}=\begin{pmatrix}I&tW\\tW^*&2tI\end{pmatrix},\quad
U=\begin{pmatrix}3/5&-4/5\\4/5&3/5\end{pmatrix},\\
N_X=2+506t^2/25,\quad N_Y=2+422t^2/49,\qquad
X=X_{\rm raw}/\sqrt{N_X},\quad Y=Y_{\rm raw}/\sqrt{N_Y},\\
A=(U\otimes I)X^2(U^*\otimes I),\qquad B=Y^2.
\end{gathered}
$$

The roots are strictly positive: their Schur complements are $3tI-4t^2Z^*Z>0$ and $2tI-t^2W^*W>0$. Their squared partial traces are diagonal because the cross blocks have zero trace. Direct exact calculation gives

$$
p=\frac{239}{107374182653},\quad
q=\frac{37}{38264254130},\quad
s_A=\frac{14}{107374182653},\quad
s_B=\frac3{84181359086},\quad
\frac{s_B}{10000pq}=\frac{322122547959}{194546000}>1.
$$

Here $q<p<1/10000$, and $2^{24}\le p_0/p,q_0/q\le2^{34}$. For either retained ratio $R$ in that interval,

$$
k(\log R)=\frac{\log R}{\sqrt R(1-1/R)}
\le\frac{34}{4096(1-2^{-24})}
=\frac{8192}{986895}<\frac1{100}.
$$

This uses only $\log2<1$ and rational comparisons, without numerical logarithms. The retained marginals are $U\operatorname{diag}(p_0,p)U^*$ and $\operatorname{diag}(q_0,q)$ and do not commute. Moreover $\operatorname{Re}\operatorname{Tr}(ZW)=3/35$ and $\operatorname{Re}\operatorname{Tr}(ZW^*)=6/35$. The actual pair parameters satisfy $R_+\sqrt{N_XN_Y}/t^2=96/875$ and $R_-\sqrt{N_XN_Y}/t^2=-108/875$. Their opposite signs and distinct magnitudes rule out an accidental real or common-cross-term specialization.

The supplied exact replay was rerun byte-for-byte locally under Python 3.12.13 and SymPy 1.14.0, exited zero, and reproduced its supplied JSON exactly. It checks root positivity, retained marginals, the actual ordinary Petz amplitude $TT^*=Y(Q^{-1/2}PQ^{-1/2}\otimes I)Y$, both column masses, both complex pairings, centering identities and finite rational constants. A separate exact check also verified the fixture by positive leading principal minors and recovered the fractions above. These are algebra and physical-realization checks; they do not compute the logarithmic entropy loss or provide Lean acceptance.

This section is a repo-derived continuation of Continuation IX §§727–741 and Continuation I §90 at Theory revision `051ff8ce4579af5313adf0fc16964137af96b980`. The column/coherence derivation and fixture were supplied separately from §§798–799 and independently audited here. The positive-root budget, complex pairing, uniform centering estimate and full endpoint bound are reused antecedents. Continuation I §98 instead requires angle control at the loss scale and loss tending to zero. No optimality of eight or nine, global literature priority, new universal coefficient below ten, or new Lean theorem is asserted. The Lean baseline `401a22d3f86164522ccece0f05f96416b1618c28` was read only.

## 追加锚（本行以下为增补区）

## 801. Upper-likelihood joint-root compression with varying conditional references

This section extends the fixed-conditional-reference root criterion of Continuation IX §§750–751 to varying conditional references. The comparison is at Theory revision `051ff8ce4579af5313adf0fc16964137af96b980`; the accompanying native reference pin is `401a22d3f86164522ccece0f05f96416b1618c28`. The statements below are ordinary finite-dimensional mathematics. They do not assert a new global ordinary-Petz score constant, existence of a score above six, literature priority, or formal acceptance. The distinction between the binary obstruction in Continuation II §188.1 and the conditional three-state obstruction in §188.2 remains in force.

Use natural logarithms, full trace norm, half-trace distance $d(u,v)=\|u-v\|_1/2$, and root fidelity $F(u,v)=\|\sqrt u\sqrt v\|_1$. An encoder acts separately and identically on each copy. Reverse deficiency takes the infimum over one common CPTP channel for every hypothesis and permits collective channels acting on the retained and compressed systems. A product reverse therefore gives an upper bound on that deficiency. No assertion of environmental-only reverse authority is made.

Let $R,K$ have dimensions at most two and $k$, respectively, set $H=R\otimes K$, and let $A$ be a finite orthogonal label space. Suppose the actual lifted physical states satisfy

$$
\sigma=\bigoplus_j w_js_j,\qquad w_j>0,\quad \sum_jw_j=1,
\qquad \operatorname{Tr}s_j=1,\qquad
0\le\rho\le M\sigma,\quad \operatorname{Tr}\rho=1,
\quad 1\le M<\infty.
\tag{801.1}
$$

The matrices $s_j$ act on $H$. They may be noncommuting, have different supports, and have arbitrarily small positive eigenvalues. The source may be singular and have coherent off-diagonal label blocks. This is a hypothesis on the actual Stinespring lift, as in §742, rather than permission to substitute a reference. Write

$$
P=\operatorname{Tr}_{KA}\rho,\quad Q=\operatorname{Tr}_{KA}\sigma,
\quad B=Q^{-1/2}PQ^{-1/2},\quad
Y=\sqrt\sigma(B\otimes I_{KA})\sqrt\sigma,
\quad \Delta=D(\rho\Vert\sigma)-D(P\Vert Q).
\tag{801.2}
$$

All inverse powers are support inverses. On the retained support $0\le B\le MI$. For a partition into nonempty cells $g$, the environmental Kraus operators $I_K\otimes|g(j)\rangle\langle j|$ give a CPTP encoder $C=\operatorname{id}_R\otimes T$ on every input matrix. Put

$$
X_j=\rho_{jj},\quad R_g=\sum_{j\in g}X_j,\quad
W_g=\sum_{j\in g}w_j,\quad S_g=\sum_{j\in g}\frac{w_j}{W_g}s_j.
$$

Its actual outputs and recomputed ordinary return are

$$
\rho_C=\bigoplus_gR_g,\quad \sigma_C=\bigoplus_gW_gS_g,
\quad (Y_C)_g=W_g\sqrt{S_g}(B\otimes I_K)\sqrt{S_g}.
\tag{801.3}
$$

Both retained marginals stay exactly $P,Q$. On block-diagonal supported outputs the completed ordinary reference Petz reverse has branches

$$
(\mathcal R_C Z)_j=\frac{w_j}{W_g}\sqrt{s_j}S_g^{-1/2}
 Z_gS_g^{-1/2}\sqrt{s_j},\qquad j\in g.
\tag{801.4}
$$

On all outputs use the CP map in §742.4, with complementary reset $\operatorname{Tr}[(I-\operatorname{supp}\sigma_C)Z]\sigma$. The supported Kraus adjoint products sum to $\operatorname{supp}\sigma_C$, proving CPTP normalization. Since $\operatorname{supp}s_j\subseteq\operatorname{supp}S_g$, support cancellation gives

$$
\mathcal R_C\sigma_C=\sigma,\qquad
\mathcal R_CY_C=Y,\qquad 0\le\Delta_C\le\Delta.
\tag{801.5}
$$

Here $\Delta_C=D(\rho_C\Vert\sigma_C)-D(P\Vert Q)$. These exact reverse identities are instances of §742.5. In general $C(Y)\ne Y_C$.

**Theorem 801.1 (Upper-likelihood transfer of two root distortions).** Let $L=\sqrt\rho$, $A_j=L_{jj}/\sqrt{w_j}$, $T_j=\sqrt{s_j}$, and let $A_g,T_g$ be their weighted means with weights $w_j/W_g$. Define the ordered-pair root coherence and variances by

$$
\begin{aligned}
G_\rho&=\sum_{i\ne j}\|L_{ij}\|_2^2,\\
V_\rho&=G_\rho+\sum_g\sum_{j\in g}w_j\|A_j-A_g\|_2^2,\\
V_\sigma&=\sum_g\sum_{j\in g}w_j\|T_j-T_g\|_2^2,\\
W&=V_\rho+MV_\sigma,\qquad
 a=(\sqrt{V_\rho}+\sqrt{MV_\sigma})^2\le2W.
\end{aligned}
\tag{801.6}
$$

For every positive integer $N$ the same product reverse satisfies

$$
\begin{aligned}
F(\rho,\mathcal R_C\rho_C)&\ge(1-a)_+,\\
d\bigl(\rho^{\otimes N},(\mathcal R_C\rho_C)^{\otimes N}\bigr)
&\le\sqrt{1-(1-a)_+^{2N}}
\le\min\{1,2\sqrt{NW}\},\\
d\bigl((CY)^{\otimes N},Y_C^{\otimes N}\bigr)
&\le\min\{1,\sqrt{2MNV_\sigma}\}.
\end{aligned}
\tag{801.7}
$$

The reference and recomputed benchmark are reversed exactly at every $N$. Thus binary forward deficiency is zero, binary reverse deficiency is bounded by the source bound in (801.7), and the actual three-state forward and reverse deficiencies are bounded by the last and second bounds, respectively.

Proof. As a comparison map only, split each output block $Z_g$ into blocks $(w_j/W_g)Z_g$, and call this CPTP map $D_0$. Put $\bar\rho=D_0\rho_C$ and $K=\sqrt{\bar\rho}$. Let $\Pi$ be the Hilbert–Schmidt projection onto block-diagonal matrices with $j$-block $\sqrt{w_j/W_g}Z_g$. As in §750,

$$
V_\rho=\|(I-\Pi)L\|_2^2=1-\sum_g\|H_g\|_2^2,
\qquad H_g=\sum_{j\in g}\sqrt{w_j/W_g}L_{jj}.
$$

Operator Cauchy–Schwarz and $L^2=\rho$ give

$$
0\le H_g^2\le\sum_{j\in g}L_{jj}^2\le R_g.
$$

Since $H_g\ge0$, square-root monotonicity gives $H_g\le\sqrt{R_g}$. Consequently

$$
\operatorname{Tr}LK=\sum_g\operatorname{Tr}H_g\sqrt{R_g}
\ge1-V_\rho,\qquad \|L-K\|_2^2\le2V_\rho.
\tag{801.8}
$$

The identical argument applied to $\sigma$ and $D_0\sigma_C$ gives

$$
\sum_jw_j\|\sqrt{s_j}-\sqrt{S_g}\|_2^2\le2V_\sigma.
\tag{801.9}
$$

An amplitude $U$ of the actual reversed source is block-diagonal, with

$$
U_j=\sqrt{w_j/W_g}\sqrt{s_j}S_g^{-1/2}\sqrt{R_g},
\qquad UU^*=\mathcal R_C\rho_C,\quad \|U\|_2=1.
$$

Indeed $R_g\le MW_gS_g$, so it is supported on $S_g$ and the completion reset vanishes. For $D_j=\sqrt{s_j}-\sqrt{S_g}$, both $D_j$ and $\sqrt{R_g}$ are supported on $S_g$. Hence

$$
\begin{aligned}
\|U-K\|_2^2
&=\sum_j\frac{w_j}{W_g}
\operatorname{Tr}\bigl[D_j^2S_g^{-1/2}R_gS_g^{-1/2}\bigr]\\
&\le M\sum_jw_j\|D_j\|_2^2\le2MV_\sigma.
\end{aligned}
\tag{801.10}
$$

This is the upper-likelihood step: it uses $S_g^{-1/2}R_gS_g^{-1/2}\le MW_g\operatorname{supp}S_g$, with no inverse norm estimate or eigenvalue floor. The two positive matrices inside the trace need not commute. The triangle inequality, (801.8), and (801.10) give $\|L-U\|_2\le\sqrt{2V_\rho}+\sqrt{2MV_\sigma}$. For normalized amplitudes, $F\ge\operatorname{Re}\operatorname{Tr}L^*U=1-\|L-U\|_2^2/2$. Tensor multiplicativity and $d\le\sqrt{1-F^2}$ prove the source bound, using $a\le2W$ and Bernoulli's inequality when it is nontrivial.

For the forward benchmark let $\bar Y=D_0Y_C$. Amplitudes of $Y,\bar Y$ have respective $j$-blocks

$$
\sqrt{w_j}\sqrt{s_j}\sqrt{B\otimes I_K},\qquad
\sqrt{w_j}\sqrt{S_g}\sqrt{B\otimes I_K}.
$$

Both amplitudes have squared norm one because $\sigma$ and $D_0\sigma_C$ have retained marginal $Q$. Their squared distance is at most $2MV_\sigma$ by (801.9) and $B\le MI$. Thus $F(Y,\bar Y)\ge(1-MV_\sigma)_+$. Tensorize and apply $C^{\otimes N}$, using $C\bar Y=Y_C$, to obtain the last bound in (801.7). This proves the theorem, including singular supports and coherent sources. $\square$

**Theorem 801.2 (Label-count independent paired-root quantization).** Assume $\Delta>0$. Choose Hermitian baselines $A^0,T^0$ and at most $J\ge1$ centers $c_\ell$ in the real direct sum of two Hermitian matrix spaces on $H$. All may depend on the datum. Put

$$
Z_j=\frac{(A_j-A^0,\sqrt M(T_j-T^0))}{\sqrt\Delta},\quad
 d_j=\min_\ell\|Z_j-c_\ell\|_2,\quad
 U(L)=\sum_jw_jd_j^2\mathbf1_{\{d_j>L\}}.
\tag{801.11}
$$

For every $L,\varepsilon>0$ there is an actual label encoder above satisfying

$$
\frac W\Delta\le h:=\frac{G_\rho}\Delta+\varepsilon^2+U(L),
\qquad
\dim E'\le kJ\left[
\left\lceil\left(1+\frac{2L}{\varepsilon}\right)^{8k^2}\right\rceil+1
\right].
\tag{801.12}
$$

Proof. Assign each label to a nearest center with a fixed tie rule. The paired-root real space has dimension $2(\dim H)^2\le8k^2$. Cover its radius-$L$ displacement ball by an $\varepsilon$-net of at most $(1+2L/\varepsilon)^{8k^2}$ points. Use the net cells and one tail cell per center. Representatives are center plus net point in central cells and the center in the tail. Weighted means minimize squared distance, giving total within-cell variance at most $\varepsilon^2+U(L)$. Multiplication by $\Delta$ and addition of $G_\rho$ give (801.12). Count occupied cells and multiply by $k$ for the output dimension. Only classical labels are grouped: no noncommuting root coordinate is measured. $\square$

For a family with fixed $k,J,M$, sufficient hypotheses are $G_{\rho,n}/\Delta_n\to0$ and $\lim_{L\to\infty}\sup_nU_n(L)=0$. For any prescribed $\zeta>0$ and finite $U_*>0$, choosing $h\le\zeta^2/(4U_*)$ supplies one finite output dimension eventually for every $N\Delta_n\le U_*$. The binary reverse error is then at most $\zeta$ and the three-state forward error at most $\sqrt{2U_*h}$. The dimension depends on the requested error. There is no assertion that a single fixed dimension has vanishing error in every family.

A genuinely supplied strict score is also preserved. Let $e=\|\rho-Y\|_1$ and suppose $e^2>(6+\eta)\Delta>0$. With $\gamma_\eta=\sqrt{6+\eta}-\sqrt{6+\eta/2}$ and $h\le\gamma_\eta^2/16$, (801.5) and the one-copy source bound yield

$$
e_C\ge e-\|\rho-\mathcal R_C\rho_C\|_1
\ge e-4\sqrt W>\sqrt{6+\eta/2}\sqrt\Delta.
$$

If $\Delta_C=0$, supported ordinary Petz equality for the compressed partial trace would give $\rho_C=Y_C$, a contradiction. Therefore $\Delta_C>0$ and $e_C^2/\Delta_C>6+\eta/2$. This conditional implication supplies no strict-score seed.

**Theorem 801.3 (Additive true entropy removal for varying references).** Let $\rho^d=\bigoplus_jX_j$ and $c=D(\rho\Vert\rho^d)$. Then

$$
\begin{aligned}
\Delta-\Delta_C
=c+\sum_g\left\{
\sum_{j\in g}\operatorname{Tr}X_j\bigl(\log X_j-\log(w_js_j)\bigr)
-\operatorname{Tr}R_g\bigl(\log R_g-\log(W_gS_g)\bigr)
\right\}.
\end{aligned}
\tag{801.13}
$$

Every bracket is nonnegative. There is also the exact identity

$$
\Delta-\Delta_C=D(\rho\Vert D_0\rho_C)
+\sum_j\operatorname{Tr}X_j\bigl(\log S_g-\log s_j\bigr).
\tag{801.14}
$$

The second term can have either sign. Neither root distortion in (801.6) is being identified with an entropy loss.

Proof. Finite pinching implies $\operatorname{supp}\rho\subseteq\operatorname{supp}\rho^d$; moreover $X_j\le R_g$ implies $\operatorname{supp}\rho\subseteq\operatorname{supp}D_0\rho_C$. All logarithms in the displayed expectations are therefore finite on the relevant supports. A zero source block contributes zero; an entire zero-source cell contributes zero. Block diagonality of $\log\sigma$ and the unchanged retained subtraction give (801.13) directly. For $t_g=\operatorname{Tr}R_g>0$, normalize the source cell by $t_g$ and its reference by $W_g$. The bracket is $t_g$ times relative-entropy data-processing loss under discarding its label, since the scalar term $t_g\log(t_g/W_g)$ cancels. This proves nonnegativity without commutation assumptions.

Finally the $j$-block logarithm of $D_0\rho_C$ is $\log R_g+\log(w_j/W_g)$ on its support. Subtracting its expectation from (801.13) gives (801.14). On a singular $s_j$, $\log s_j$ here means its supported logarithm evaluated against the supported $X_j$, not a finite full-space matrix logarithm. Thus §751.1 extends unchanged only when the conditional references are constant within cells; its reference-log cancellation fails in general. $\square$

**Proposition 801.4 (A faithful, noncommuting class with simultaneous spectral collapse).** Let $(w_j,z_j)$ be any finite symmetric probability law on $[-1,1]$ with $v=\mathbb Ez^2\ge c_0>0$. For $0<t\le1/4$ put

$$
\psi_z=\frac{(tz,1)^{\mathsf t}}{\sqrt{1+t^2z^2}},\quad
s_z=(1-t^4)|\psi_z\rangle\langle\psi_z|+\frac{t^4}{2}I_2,
\quad
\sigma_t=\bigoplus_jw_js_{z_j},\quad
\rho_t=\bigoplus_jw_j(1+tz_j)s_{z_j}.
\tag{801.15}
$$

These states are faithful, $\rho_t\le2\sigma_t$, and their source label weights differ from the reference weights. The normalized source conditional at a given label equals that label's reference conditional, but varies across labels. Thus the common source conditional hypothesis of Continuation III §198 is absent. Distinct conditional references are noncommuting, and their smaller eigenvalue is $t^4/2$.

Set $c_t=(1-t^4)\mathbb E[z^2/(1+t^2z^2)]$, $d_t=t^2c_t$, and $q_t=t^4/2+d_t$. Symmetry gives the actual retained states and exact true loss

$$
Q_t=\begin{pmatrix}q_t&0\\0&1-q_t\end{pmatrix},\quad
P_t=\begin{pmatrix}q_t&d_t\\d_t&1-q_t\end{pmatrix},\quad
\Delta_t=\delta_t-D(P_t\Vert Q_t),\quad
\delta_t=\mathbb E[(1+tz)\log(1+tz)].
\tag{801.16}
$$

Uniformly over these laws as $t\downarrow0$,

$$
\delta_t=\frac v2t^2+O(vt^4),\quad
D(P_t\Vert Q_t)=O_{c_0}(t^4\log(1/t)),\quad
\Delta_t=\frac v2t^2+o_{c_0}(t^2)\ge\frac{c_0t^2}{4}
\quad\text{eventually}.
\tag{801.17}
$$

Proof. The formulas in (801.16) follow by taking the actual label averages. The joint entropy is exactly the label divergence because source and reference conditionals agree within each label. Symmetric scalar Taylor expansion gives the formula for $\delta_t$. For small $t$, $c_t\ge c_0/2$, $c_0t^2/2\le q_t\le2t^2$, and $d_t\le t^2$. With $H_t=P_t-Q_t$, one has $-\epsilon_tQ_t\le H_t\le\epsilon_tQ_t$, where $\epsilon_t=d_t/\sqrt{q_t(1-q_t)}\le2t$. The BKM form is

$$
J_{\rm BKM}(Q_t,H_t)
=\frac{2d_t^2\log((1-q_t)/q_t)}{1-2q_t}.
$$

For completeness, the entropy Hessian along $Q_t+uH_t$ is the integral of $\operatorname{Tr}H_t(A+sI)^{-1}H_t(A+sI)^{-1}$ over $s>0$. If $0\le X\le Y$, then

$$
\operatorname{Tr}(HYHY)-\operatorname{Tr}(HXHX)
=\operatorname{Tr}[H(Y-X)HY]+\operatorname{Tr}[HXH(Y-X)]\ge0,
$$

since $H(Y-X)H$ and $HXH$ are positive. Inversion of the relative bounds after adding $sI$, followed by rescaling $s$, bounds that Hessian between $J_{\rm BKM}(Q_t,H_t)/(1+\epsilon_t)$ and $J_{\rm BKM}(Q_t,H_t)/(1-\epsilon_t)$. Integrating with weight $1-u$ gives

$$
0\le D(P_t\Vert Q_t)
\le\frac{J_{\rm BKM}(Q_t,H_t)}{2(1-\epsilon_t)}
=O_{c_0}(t^4\log(1/t)).
$$

This proves (801.17), with the actual retained entropy subtracted. Both retained spectra collapse at order $t^2$, and the conditional reference spectrum collapses at order $t^4$.

Let $\Pi_1=|1\rangle\langle1|$. The two eigenvalues of $s_z$ and the projector formula give $\|\sqrt{s_z}-\Pi_1\|_2\le2t$. Since the source is label diagonal, $G_\rho=0$ and $A_j=\sqrt{1+tz_j}\sqrt{s_{z_j}}$, so $\|A_j-\Pi_1\|_2\le4t$. Taking $M=2$, $A^0=T^0=\Pi_1$, $J=1$, and center zero gives

$$
\|Z_j\|_2^2\le\frac{24t^2}{\Delta_t}\le\frac{96}{c_0}
\quad\text{eventually}.
\tag{801.18}
$$

Thus the root tail vanishes for $L\ge\sqrt{96/c_0}$. Formula (801.12) gives a finite dimension for any prescribed error, uniformly in the original label count and these collapsing spectra. If labels $z=+1,-1$ occur, a unit vector orthogonal to $\psi_{+1}$ has expectation $t^4/2$ in $s_{+1}$ and expectation $(1-t^4)4t^2/(1+t^2)^2+t^4/2$ in $s_{-1}$. Their ratio diverges, ruling out a common two-sided relative-order anchor with a constant independent of $t$. This verifies a scope extension beyond such anchored reference classes. $\square$

**Corollary 801.5 (Nontrivial binary risk in the original critical window).** For (801.15), suppose $t\downarrow0$ and $N_t\Delta_t\to\ell\in(0,\infty)$. The native optimal equal-prior Bayes error tends to

$$
\Phi(-\sqrt{\ell/2})<\frac12.
\tag{801.19}
$$

For every prescribed $\zeta>0$, (801.12) supplies a finite per-copy output dimension, eventually uniform over the label laws with the same $c_0$, whose compressed optimal risk has lower limit at least (801.19) and upper limit at most (801.19) plus $\zeta$.

Proof. Measuring the orthogonal labels and, conversely, preparing the known $s_z$ at each label give exact binary equivalence to the classical laws $w_z$ and $w_z(1+tz)$. Equation (801.17) gives $N_t\delta_t\to\ell$ and $N_tv t^2\to2\ell$. Their one-copy log likelihood has reference/source means $\mp vt^2/2+O(vt^3)$ and variances $vt^2(1+O(t))$, with absolute centered increments $O(t)$. The triangular-array Lindeberg theorem gives sum limits $\mathcal N(-\ell,2\ell)$ and $\mathcal N(\ell,2\ell)$. The exact threshold-zero likelihood test yields (801.19), including moving finite label laws. Forward data processing cannot improve the native risk, while the common reverse with half-trace error at most $\zeta$ increases the risk of that test by at most $\zeta$. This proves the risk bounds. In this class $N_tD(P_t\Vert Q_t)\to0$, so the retained-only binary risk tends to $1/2$; the preserved native experiment is not already trivial on the retained system. $\square$

**Proposition 801.6 (Why the conditional three-state obstruction is not a binary proof).** For any supported native pair, actual retained states $P,Q$, and integer $N$, discarding the entire environment has unrestricted binary reverse deficiency at most $F(P,Q)^N$. Indeed, measure an equal-prior Helstrom test on $P^{\otimes N},Q^{\otimes N}$ and prepare the corresponding full native product state. If its conditional test errors are $a,b$, the two half-trace simulation errors are at most $a,b$. Their maximum is at most $a+b=2R^*\le F(P,Q)^N$. Appended label factors do not change this argument. Hence that deficiency vanishes whenever $N(1-F(P,Q))\to\infty$.

Continuation II (188.15) does not assert retained contiguity. The Gram estimate in its three-state construction compares $H_0,H_1$, whose quantum core is common, and does not directly compare $\Sigma,H_1$, whose quantum cores differ. Removing $H_0$ therefore removes the proved comparison. This observation is a limitation of that proof route, not a strict-seed counterexample: no strict-score sequence with the escape property is constructed. The unconditional below-six binary multiscale obstruction of §188.1 and the sharp Fisher fractions of §189 are unchanged. No existence or exclusion of above-six seeds, solution of $C(2)=6$, or unrestricted conditional binary obstruction is claimed. $\square$

The new quantitative step is (801.10), combined with paired-root quantization and the actual varying-reference entropy identity (801.13). The root projection argument itself is credited to §§750–751, the exact ordinary reverse transport to §742, and the experiment/deficiency conventions and multiscale distinction to Continuation II §§187–189. Relative to the fixed-reference bound, the broader sufficient criterion has an additional $MV_\sigma$ term and a paired-coordinate covering exponent; it is not an improvement of its sharp constants or a necessity theorem. Standard inputs are CPTP/Stinespring calculus, supported Umegaki data processing and Petz equality, square-root monotonicity, Schatten inequalities, fidelity tensorization and fidelity–trace inequalities, finite-dimensional volume covering, and Lindeberg's theorem.

The source proof `compression/proof.txt` has SHA-256 `0968eba385b9b577a68a8effe077c185847159511652492a1fcc6f1d48301886`; its archived `replay.py` has SHA-256 `26171e28bd983c44cf5fffa0fe4db720afc721fcfe33a3dac7a5d509acfeb6a5`. An independent review reran it without modification in a private directory: all 79 checks passed, reproducing `exact-replay.json` byte for byte with SHA-256 `81dd76adc0c5cab832fe30d89a9b099869da894e12c212f16eb3099e90f0b001`. The exact faithful fixture has $V_\rho=29401/510050$, $V_\sigma=1/50$, and actual ordinary-Petz source half-trace error $228096/1275125$. A separately written standard-library rational replay adds 46 checks on coherent singular sources, noncommuting source/reference blocks, and different singular conditional supports, including (801.8), (801.10), exact reference/benchmark transport, and additive entropy removal. These finite checks supplement the proofs above; they do not certify universal theorems, a critical limit by themselves, Lean verification, or official acceptance. The draft and evidence are private artifacts, with no shared repository changes or external mutation.

## 追加锚（本行以下为增补区）

## 802. Necessary simultaneous collapse at coefficient ten

Use the supported finite-channel convention of Continuation IX §§727–741.
Thus $\Phi$ is finite-dimensional CPTP,
$\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$,
$P=\Phi(\rho)$, and $Q=\Phi(\sigma)$ has rank at most two. Put


$$
\widehat\rho=\sigma^{1/2}\Phi^*(Q^{-1/2}PQ^{-1/2})\sigma^{1/2},\qquad
e=\|\rho-\widehat\rho\|_1,\qquad
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q).
\tag{802.1}
$$


The inverse is the support inverse, the trace norm is full, and logarithms
are natural. When both retained ranks are two, write their ordered spectra
as $(p_0,p)=(1-p,p)$, $(q_0,q)=(1-q,q)$, and set


$$
u=\log(p_0/p),\quad v=\log(q_0/q),\quad
x=k(u),\quad y=k(v),\quad \omega=\max(x,y),\quad
k(t)=\frac{t/2}{\sinh(t/2)},\quad k(0)=1.
$$


**Theorem 802.1 (Necessary collapse and a finite-loss gap).** Every such
datum with $\Delta>0$ satisfies


$$
\frac{e^2}{\Delta}\le 10-\frac32\min(\Delta,1).
\tag{802.2}
$$


Consequently, for every sequence of such data with positive losses and
$e_n^2/\Delta_n\to10$, both retained ranks are eventually two and


$$
p_n\longrightarrow0,\qquad q_n\longrightarrow0,\qquad
\Delta_n\longrightarrow0.
\tag{802.3}
$$


Dimensions, source ranks and joint spectral floors may vary. This is a
necessity statement and does not assert that a sequence approaching ten
exists. No corresponding statement for unrestricted retained rank is made.

*Proof.* Work first with both retained ranks two. In the mixed bases of
IX §735, use the actual amplitudes


$$
S=UX,\qquad T=Yq^{-1/2}Up^{1/2},\qquad D=S-T,
$$


where the diagonal matrices in this display have entries $p_0,p$ and
$q_0,q$, respectively; $X,Y$ are the positive dilated roots.
The products $`SS^*,TT^*`$ are the actual dilated source and ordinary
return. Write $S_j,T_j,D_j$ for their physical source columns and
$a_j=\|D_j\|_2$. The column masses and full endpoint budget are


$$
\|S_j\|_2^2=\|T_j\|_2^2=p_j,\qquad
a_0^2+a_1^2\le K\Delta,\qquad
K\le K_0:=2+1/\sqrt2,\quad
K\le\frac{3+\omega}{1+\omega}.
\tag{802.4}
$$


These are IX §§727–728, 735 and 741, using the actual supported Fourier
integral, whose energy is at most the true loss in (802.1).

The selected-column comparison in IX Lemma 740.1 extends from its stated
square to $0\le x,y\le\xi:=17/50$. Indeed, keep its notation
$\lambda=(3-x)/2$, $A,B,C,l,r,F$, and $Z=1-(x-y)^2$.
The exact identities there remain


$$
\begin{aligned}
F''(z)&=-8\lambda^2(B+C),\\
F(0)&=(3-x)^2(1-y)\mathcal P,\qquad
F(Z)=(x-y)^2F(0),\\
\mathcal P&=x\bigl((1-x)^2-y^2\bigr)
 +(4-x)y(1-x^2-y^2).
\end{aligned}
\tag{802.5}
$$


Here $A=(1-x)(2+3x-x^2)>0$,
$B=(1-y)[(1-x)+(5-x)y]/2>0$, and
$C=(3-x)(1-y^2)/2>0$. Moreover


$$
(1-x)^2-y^2\ge1-2\xi=\frac8{25},\qquad
1-x^2-y^2\ge1-2\xi^2=\frac{961}{1250}.
$$


Thus $\mathcal P\ge0$; it can vanish at $x=y=0$, which causes no
problem. The physical projection Gram inequality gives $0\le z\le Z$.
Concavity of $F$, followed by exactly the weighted Cauchy–Schwarz and
square completion of IX §740, proves the centered coefficient
$(3-x)/2$ on this larger square. Restoring each selected mean and
summing the two opposite pairs gives


$$
a_0^2\le A_*\Delta,\qquad A_*:=\frac{5-x}{2}.
\tag{802.6}
$$


On $\omega<\xi$, take $L=2/5$. Then
$`A_*+L\ge273/100>K_0`$. If $d=a_0^2/\Delta$, (802.4),
(802.6) and IX Lemma 735.1 imply


$$
\frac e{2\sqrt\Delta}
 \le\sqrt{p_0d}+\sqrt{p(A_*+L-d)}
 \le\sqrt{A_*}+\sqrt{pL}.
\tag{802.7}
$$


For the last step, use
$`\sqrt{A_*+L-d}\le\sqrt{A_*-d}+\sqrt L`$ and apply
Cauchy–Schwarz to the two terms containing $`d,A_*-d`$.
Since $k(4)>4/9>\xi$, this sector has $u>4$. The exact formula
$x=u e^{-u/2}/(1-e^{-u})$ gives


$$
p=\frac1{1+e^u}\le e^{-u}\le\frac{x^2}{u^2}<\frac{x^2}{16}.
\tag{802.8}
$$


Consequently (802.7) is at most
$f(x)=\sqrt{(5-x)/2}+x/\sqrt{40}$. The elementary concavity
inequality $\sqrt{1-x/5}\le1-x/10$ gives the useful explicit gap


$$
\begin{aligned}
f(x)^2
 &=\frac52-\frac x2+\frac{x^2}{40}
       +\frac x2\sqrt{1-x/5}
 \le\frac52-\frac{x^2}{40},\\
\frac{e^2}{\Delta}&\le10-\frac{x^2}{10}.
\end{aligned}
\tag{802.9}
$$


If $\omega\ge\xi$, (802.4) gives instead
$e^2/\Delta\le4(3+\xi)/(1+\xi)=668/67<10$.
Rank-one retained sources have coefficient at most eight; support inclusion
also forces this case when the retained reference has rank one. Hence any
sequence approaching ten is eventually in the rank-two sector
$\omega<\xi$. Equation (802.9) forces $x\to0$, so (802.8)
forces $p\to0$ and therefore $u\to\infty$.

To prove reference collapse, suppose along a subsequence that
$y\ge\eta>0$. Since $y<\xi$, $v$ stays in a bounded interval.
Both $z_+=k(u+v)$ and $z_-=k(u-v)$ tend to zero. In either opposite
pair concatenate the two nonconstant source blocks and reference blocks.
Put


$$
U=2\|A_0\|_2^2,\qquad W=\|B_0\|_2^2+\|B_1\|_2^2,\qquad
H=(1-x^2)U+(1-y^2)W.
$$


The two source norms are equal. The centered energy is
$E_c=H+2(z-xy)r$, with $|r|\le\sqrt{UW}$. Define


$$
\varepsilon=
\max_{\nu\in\{+,-\}}
\frac{|z_\nu-xy|}{\sqrt{(1-x^2)(1-y^2)}}\longrightarrow0.
$$


The denominator is at least $1-\xi^2=2211/2500$. Thus
$E_c\ge(1-\varepsilon)H$. For the selected centered cell,
the triangle inequality and weighted Cauchy–Schwarz give


$$
\begin{aligned}
\|N\|_2^2
&\le\left(\frac{1-x}{2(1+x)}+\frac{1-y}{1+y}\right)H
 =:\ell H,\\
\ell&\le\frac32-\frac{2\eta}{1+\eta}.
\end{aligned}
\tag{802.10}
$$


This uses $\|A_0\|_2=\sqrt{U/2}$ and
$\|B_0\|_2\le\sqrt W$, so it requires neither a nonzero block nor
any bound on the physical weights $h,h'$. Restoring the selected means,
then summing both pairs, gives for $\varepsilon<1$


$$
\frac{a_0^2}{\Delta}\le1+\frac\ell{1-\varepsilon},\qquad
\frac{e^2}{\Delta}
\le4\left[\sqrt{p_0\left(1+\frac\ell{1-\varepsilon}\right)}
             +\sqrt{pK_0}\right]^2.
\tag{802.11}
$$


As $p\to0$, its limit superior is at most
$10-8\eta/(1+\eta)<10$, a contradiction. This proves $y\to0$,
equivalently $q\to0$.

It remains to justify the loss conclusion and the finite assertion (802.2).
The symmetric product identity must be applied within each *physical
column*. For the rectangular maps in (802.4), it is exactly


$$
S_jS_j^*-T_jT_j^*
=\tfrac12\bigl[D_j(S_j+T_j)^*+(S_j+T_j)D_j^*\bigr].
$$


Schatten Hölder and the parallelogram identity therefore give


$$
0\le a_j^2\le4p_j,\qquad
e\le\sum_{j=0}^1 a_j\sqrt{4p_j-a_j^2}.
\tag{802.12}
$$


Only the inequality for the sum is asserted: different column errors can
cancel. No column orthogonality or positivity of their cross products is
assumed. Applying the same identity to the full normalized amplitudes
also gives $e^2\le a(4-a)$, where $a=a_0^2+a_1^2$, and always
$e\le2$.

Here is a uniform finite consequence. It suffices to treat $0<\Delta\le1$,
since for $\Delta\ge1$, $e^2/\Delta\le4/\Delta\le4<17/2$.
The rank-one case has score at most eight, so already satisfies (802.2).
If $\omega\ge\xi$, (802.4) gives $a\le(5/2)\Delta$.
For $\Delta\le4/5$, monotonicity of $a(4-a)$ up to $a=2$ gives


$$
\frac{e^2}{\Delta}\le10-\frac{25}{4}\Delta.
$$


For $4/5<\Delta\le1$, use $e^2/\Delta\le4/\Delta<5$.
Both bounds imply (802.2).

Finally suppose $\omega<\xi$, and set $d_j=a_j^2/\Delta$.
If $d_0<1$, (802.8), $K_0<4$, and the ordinary weighted trace
bound give


$$
\frac{e^2}{\Delta}
 \le4\bigl(\sqrt{p_0d_0}+\sqrt{pK_0}\bigr)^2
 <4(1+17/100)^2<6,
$$


which is sufficient. If $d_0\ge1$, use
$\sqrt{1-t}\le1-t/2$ on $t=d_0\Delta/(4p_0)\in[0,1]$
in the dominant term of (802.12), and bound the other term as in §735.
Equations (802.7)–(802.9) give


$$
\begin{aligned}
\frac e{2\sqrt\Delta}
&\le\sqrt{p_0d_0}+\sqrt{pd_1}
       -\frac{d_0^{3/2}\Delta}{8\sqrt{p_0}}
 \le\sqrt{5/2}-\frac\Delta8,\\
\frac{e^2}{\Delta}
&\le10-\sqrt{5/2}\,\Delta+\frac{\Delta^2}{16}
 \le10-\frac32\Delta.
\end{aligned}
$$


The last comparison uses $\Delta\le1$ and
$\sqrt{5/2}>25/16$, since $640>625$. This completes the proof of
(802.2), and hence also forces $\Delta_n\to0$ in (802.3). In particular,
whenever $e^2/\Delta>668/67$, the explicit consequences are


$$
p\le\frac58\left(10-\frac{e^2}{\Delta}\right),\qquad
\Delta\le\frac23\left(10-\frac{e^2}{\Delta}\right).
\tag{802.13}
$$


The reference estimate (802.11) supplies the separate quantitative
subsequence obstruction needed for $q\to0$. $\square$

Thus the simultaneous-collapse hypotheses in §§797–800 are necessary for
any hypothetical sequence approaching ten in the retained-rank-two problem.
The angular and endpoint restrictions there may then be applied with their
own additional hypotheses. The surviving angles and relative rates are subject to the additional
restrictions in §§797–800. The coefficient-six problem remains open.

The antecedents are in
Theory pin `e88a8d66573ad2180ac270ae8bcd5a9da27e9384`, Continuation I §90,
Continuation IX §§727–741, and Continuation X §§797–801. The owner's
`crossdomain-dec07-round46/necessary-collapse.txt` supplied the three-step
collapse argument. This independent audit supplies the explicit source
gap (802.9), quantitative reference obstruction (802.11), and finite-loss
gap (802.2), while retaining its actual-Petz and true-loss scope. The Lean
baseline `d7a2f59f8473949f7d68720cc0bed3f7d89af7e7` was read only, including
PetzSupportedLinearRank, PetzRetainedQubitPairing and the supported strip
definitions. Exact symbolic replay checks (802.5), rational constants and
the columnwise symmetric identities on a faithful complex fixture.
These supplement the paper proof; they are not a Lean proof or official
acceptance. No shared repository was changed.

## 追加锚（本行以下为增补区）

## 803. Two environmental outcomes at the limiting coefficient ten

Use the finite supported ordinary Petz setting of §§797–802. All limit statements refer to a sequence with $\Delta>0$ and $e^2/\Delta\to10$. The source and reference ranks and all environment dimensions may vary. The smaller retained populations are $p,q$. The source and reference positive roots in their own retained bases are $X,Y$. Write $D=X_{00}$, $Z=X_{01}$, and $W=Y_{01}$. The mixed overlap matrix is $U=\left(\begin{smallmatrix}c&-s\\s&c\end{smallmatrix}\right)$.

**Theorem 803.1 (Asymptotic reduction to two classical environmental flags).** There are physical environment encoders to two classical flags, preserving both retained marginals, for which the ordinary Petz error $e_T$ and true Umegaki loss $\Delta_T$ of the compressed datum obey
$$
\frac{e_T}{\sqrt{\Delta}}\longrightarrow\sqrt{10},
\qquad
\frac{\Delta_T}{\Delta}\longrightarrow1.

$$
The result is an implication from the existence of a near-ten sequence. Here the compressed datum consists of the two actual encoded joint states and the partial trace over the new classical flag. Its ordinary Petz return is recomputed from the encoded reference. A Stinespring isometry transfers the original supported CPTP datum to this joint partial-trace setting without changing its error or loss.

*Proof.* By §802, $p,q,\Delta\to0$. By §797, after passing to a subsequence, $s\to1$ or $s\to0$. In the latter case §799 gives $p/q\to0$. We prove the result on each such subsequence. The encoder can choose the nearer endpoint for each datum. Every subsequence then has a further subsequence of one of the two types, which suffices for the full limits.

Let $i=0$ in the orthogonal case and $i=1$ in the aligned case. The selected cell $(i,0)$ is the active cell. Put $u=U_{i0}\to0$, $\ell=U_{1-i,0}\to1$, and use its signed physical coefficient blocks $C,A,B$ in Continuation IX §728. Thus $C=u(D-F)$ with $F=\sqrt{p_0/q_i}Y_{ii}$. In the orthogonal case $`A=-\ell Z^*`$, $B=-\ell\sqrt{p_0/q}W$. In the aligned case $`A=\ell Z^*`$, $`B=-\ell\sqrt{p_0/q_0}W^*`$. Write $M$ for the Fourier mean of the active cell, $`E_*`$ for its pair's centered energy, $E_o$ for the other pair's centered energy, and $M_o$ for the concatenation of all other means. Write $M_o^{\rm sel}$ for the other selected-column mean.

The active pair has $x,y,z\to0$ and the ratio of its opposite to selected reference norms tends to zero. For $s\to1$ these facts follow from §797 and for $s\to0$ from §799 and $p/q\to0$. The centered pair is coercive, so $\|A\|_2,\|B\|_2=O(\sqrt{\Delta})$, and
$$
E_*=2\|A\|_2^2+\|B\|_2^2+o(\Delta),\quad
N_*=A+B+o(\sqrt{\Delta}),\quad
M=C+o(\sqrt{\Delta}).

$$
The other selected centered cell obeys $\|N_o\|_2^2\le E_o+o(\Delta)$. In the orthogonal case this follows from the vanishing other centered endpoint in §798. In the aligned case it is the plus-pair estimate in §799. Pairing its mean with it gives $\|M_o^{\rm sel}+N_o\|_2^2\le2(\|M_o\|_2^2+E_o)+o(\Delta)$. Write $L\le\Delta$ for the total logistic energy. The weighted trace estimate and $p\to0$ force $\|S_0-T_0\|_2^2/\Delta\to5/2$, using §802's upper column estimate. In the active cell the weighted Hilbert-space Cauchy–Schwarz bound on $M+A+B$ has coefficient $5/2$ relative to $\|M\|_2^2+2\|A\|_2^2+\|B\|_2^2$. The two selected cell discrepancies are different rows of one column, so their Hilbert–Schmidt squares add without a mixed term. The full Fourier energy also adds the two opposite-pair energies and all constant means. The weighted Cauchy–Schwarz deficit is exactly the squared norm orthogonal to the coefficient vector $(1,1/\sqrt2,1)$, multiplied by $5/2$, on the vector $(M,\sqrt2 A,B)$. The other cell has coefficient at most two. It follows from saturation of the $5/2$ bound and $L\le\Delta$ that $L/\Delta\to1$, $\|M_o\|_2^2+E_o=o(\Delta)$, and, with $h=\|A\|_2$,
$$
h^2/\Delta\to1/10,\qquad
B=2A+o(h),\qquad C=2A+o(h).

$$
All small-operator errors here and below are in Hilbert–Schmidt norm unless stated otherwise.

In the orthogonal case $\|W\|_2=O(\sqrt q\,h)$. In the aligned case $\|W\|_2\sim 2h$, and the inactive pair energy controls $s\sqrt{p_0/q}\|W\|_2=o(h)$ by its coercivity. Thus $s/\sqrt q\to0$. Since $u\|D-F\|_2\sim2h$ and $\|D-F\|_2\le2$, this implies $h/\sqrt q\to0$ in the aligned case. In either case $\|D\|_2,\|F\|_2\to1$, by the exact retained weights $\|D\|_2^2=p_0-\|Z\|_2^2$ and $\|F\|_2^2=p_0-(p_0/q_i)\|W\|_2^2$.

The source marginal in its eigenbasis has zero off-diagonal block trace, so $\operatorname{Tr}((D+X_{11})Z)=0$. As $\|X_{11}\|_2\le\sqrt p$, this yields $\operatorname{Re}\langle D,A\rangle=o(h)$. If $u/h$ stayed bounded along a subsequence, the relation $u(D-F)=2A+o(h)$ would give $u/h$ bounded below, hence $\operatorname{Re}\langle D,D-F\rangle\to0$. The two unit norm limits give $\|D-F\|_2\to0$, contradicting $u\|D-F\|_2/h\to2$. Thus $h/u\to0$ and $F-D=o(1)$. Also $\sqrt{p_0/q_{1-i}}Y_{1-i,1-i}-D=o(1)$ from the inactive selected mean and its nonconstant terms. In the orthogonal case both inactive terms are $o(h)$ by §797. In the aligned case both are $o(h)$ by the plus-pair estimate of §799 and $E_o=o(\Delta)$. In particular $Y_{00}-D=o(1)$ in both cases.

Set $`H=(A+A^*)/2`$. Because $C$ is Hermitian, $\|H-A\|_2=o(h)$. In the selected source column, $S_0=UX_{\cdot0}$, the dominant row is $1-i$ and its block is $D+o(1)$. The other row is $o(1)$. The column discrepancy $S_0-T_0$ is $5H+o(h)$ in row $i$ and $o(h)$ in row $1-i$, from the preceding mean and endpoint estimates. The exact Gram difference identity and Schatten Hölder then give
$$
e=10\|HD\|_1+o(h).

$$
Indeed, in each column the signed Gram difference is $`(S_j-T_j)S_j^*+T_j(S_j-T_j)^*`$. The first-column factors have the same leading row $D$, since their discrepancy is $O(h)$. Any product of an $o(h)$ discrepancy with a bounded factor, or an $O(h)$ discrepancy with an $o(1)$ factor, is $o(h)$ in trace norm by the Hilbert–Schmidt product inequality. The leading self-adjoint matrix has only two off-diagonal blocks $5HD$ and $5DH$, and the small source column has trace contribution at most $2\sqrt{pK_0\Delta}=o(h)$. Since $e/h\to10$, $\|HD\|_1/h\to1$.

Let $K=\operatorname{sgn}(H)$, assigning sign $+1$ on the zero space. Let $E_\pm=(I\pm K)/2$. For positive $B,D$, an optimal polar unitary $V$ and two applications of Hilbert–Schmidt Cauchy–Schwarz give
$$
\|BD\|_1^2=|\operatorname{Tr}VBD|^2
\le\operatorname{Tr}(DV B V^*)\operatorname{Tr}(DB)
\le\|D\|_2\|B\|_2\operatorname{Tr}(DB).
$$
Take $B=|H|/h$, use $\||H|D\|_1=\|HD\|_1$, and obtain $\||H|/h-D\|_2\to0$. Consequently $H/h-KD=o(1)$ and $H/h-DK=o(1)$. Put $d_j=\sqrt{\operatorname{Tr} E_jD^2}$ for $j=+,-$, and interpret $j$ as its numerical sign. Then $\operatorname{Re}\operatorname{Tr} E_j D H/h=j d_j^2+o(1)$. The source marginal identity above gives $\operatorname{Re}\langle D,H\rangle/h\to0$, hence $d_j^2\to1/2$. The corresponding complex trace relation also holds since $H/h=KD+o(1)=DK+o(1)$.

Define the environment channel
$$
\mathcal M(T)=\sum_{j=\pm}\operatorname{Tr}(E_jT)|j\rangle\langle j|.
$$
For any orthonormal basis $e_{j,a}$ of $\operatorname{ran}E_j$, its Kraus maps are $|j\rangle\langle e_{j,a}|$; their adjoint products sum to $I$. Thus $\mathcal M$ is finite CPTP. Apply $\operatorname{id}_{\rm ret}\otimes\mathcal M$ to both actual joint states. Tracing the flag is exactly the original environment trace on every retained matrix block, so both retained marginals are preserved exactly. Positivity and support inclusion are preserved. By data processing for the joint relative entropy, $0\le\Delta_T\le\Delta$.

Measure $E_\pm$ and encode the outcome as a classical flag. In source and reference eigenbases, let $X'_j,Y'_j$ be the actual positive roots of the resulting two-by-two flag matrices. Their input matrices are the partial environment traces of $X^2,Y^2$ tested with $E_j$. The identity $\sqrt{G}_{01}=G_{01}/\sqrt{\operatorname{Tr}G+2\sqrt{\det G}}$ for positive two-by-two $G$ follows from Cayley–Hamilton. The denominators for both physical flag matrices are $d_j+o(1)$. For the source this uses $p\to0$. For the reference it uses $q\to0$ and $Y_{00}=D+o(1)$. The actual subnormalized flag matrices have the common asymptotic root denominator $d_j$, which stays bounded away from zero. For the source off-diagonal numerator, the first contribution is $\operatorname{Tr}E_j D Z$ and the other is $o(h)$ since $\|X_{11}\|_2\to0$. For the reference numerator the first contribution is $\operatorname{Tr}E_j Y_{00}W$ and the other is $o(\|W\|_2)$ since $\|Y_{11}\|_2\to0$. Substituting $A=H+o(h)$, $B=2H+o(h)$ with their physical signs and adjoints, the compressed selected coefficient blocks are
$$
A'_j=j h d_j+o(h),\qquad B'_j=2j h d_j+o(h).

$$
For the reference numerator, replacing $Y_{00}$ by $D$ changes it by at most $\|Y_{00}-D\|_2\|W\|_2=o(\|W\|_2)$. The entire $WY_{11}$ term obeys the same bound. In the orthogonal arm $\|W\|_2=O(\sqrt q\, h)$ and multiplication by $\ell\sqrt{p_0/q}$ leaves $o(h)$. In the aligned arm $\|W\|_2=O(h)$ and $\ell\sqrt{p_0/q_0}=O(1)$, so its error is also $o(h)$.

For the constant coefficient set $f_j=\sqrt{\operatorname{Tr} E_jF^2}$, which has the same positive limit as $d_j$. From the squared positive-root relations for the source and reference flag matrices,
$$
(X'_j)_{00}=d_j+O(h^2),\qquad
\sqrt{p_0/q_i}(Y'_j)_{ii}=f_j+O\bigl((p_0/q_i)\|W\|_2^2\bigr).

$$
For example, the source squared difference is $`\operatorname{Tr}E_j ZZ^*-|(X'_j)_{01}|^2`$. The denominators in the difference of squares are bounded below. The reference error times $u$ is $o(h)$: this is immediate for $i=0$, and for $i=1$ its bound is $O(uh^2/q)=o(h)$, using $u/\sqrt q\to0$ and $h/\sqrt q\to0$. Since $u(D-F)=2H+o(h)$ and $F-D=o(1)$, taking real traces removes the commutator in $(D-F)(D+F)$, and
$$
u(d_j^2-f_j^2)=\operatorname{Re}\operatorname{Tr}E_j u(D-F)(D+F)
              =4 j h d_j^2+o(h).

$$
Therefore $C'_j=u(d_j-f_j)+o(h)=2j h d_j+o(h)$. The actual compressed first-column discrepancy in the active row is the sum of these three blocks, or $5j h d_j+o(h)$.

The actual compressed source dominant column in row $1-i$ is $d_j+o(1)$, and its active row is $o(1)$. The full compressed endpoint estimate gives discrepancy $O(\sqrt{\Delta_T})=O(h)$ using $0\le\Delta_T\le\Delta$ by data processing with both retained marginals fixed. Hence the off-diagonal Gram error in flag $j$ has modulus $5h d_j^2+o(h)$ from the dominant column. The small column contributes $o(h)$ by the weighted trace estimate. An off-diagonal sign test in each flag yields $e_T\ge10h+o(h)$. The universal bound $e_T^2\le10\Delta_T\le10\Delta$ supplies the two matching limits. $\square$

The proof also shows that each of the two physical flag probabilities tends to one half in both states. The normalized active coherence and the diagonal mean transfer retain their signs at the true entropy scale. This implication reduces the question of attainability of the current coefficient ten to a physical two-flag problem.

## 804. A strict uniform gap below the coefficient ten

Use natural logarithms and the full trace norm. The loss is the actual Umegaki loss, and all recovery maps below are the actual ordinary Petz maps with the inverse restricted to the retained reference support.

**Theorem 804.1 (The coefficient ten cannot be approached).** There is a universal $\epsilon>0$ such that every finite-dimensional CPTP map $\Phi$ and supported pair of densities $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$ with $\operatorname{rank}\Phi(\sigma)\le2$ obey
$$
\bigl\|\rho-\sigma^{1/2}\Phi^*(Q^{-1/2}P Q^{-1/2})\sigma^{1/2}\bigr\|_1^2
\le(10-\epsilon)\bigl(D(\rho\Vert\sigma)-D(P\Vert Q)\bigr),
\qquad P=\Phi(\rho),\quad Q=\Phi(\sigma).
$$
No numerical value of $\epsilon$ is asserted.

*Proof.* Suppose that positive-loss scores tend to ten. By §803 there is an actual two-classical-flag sequence, preserving both retained marginals, with compressed loss $\Delta_T\sim\Delta$, compressed score tending to ten, and $h^2/\Delta\to1/10$. Thus $\Delta_T/h^2\to10$. Pass to one of the two angle endpoints and keep flag $+$, whose probability tends to $1/2$ in both states. In the source and reference retained eigenbases let $X_f,Y_f$ be the actual positive roots of the flag blocks. The physical estimates established in §803 give
$$
\begin{gathered}
(X_f)_{00},(Y_f)_{00}\longrightarrow1/\sqrt2,
\qquad (X_f)_{11},(Y_f)_{11}\longrightarrow0,\\
|(X_f)_{01}|/h\longrightarrow1/\sqrt2,\qquad
|(Y_f)_{01}|=
\begin{cases}O(\sqrt q\,h),&s\to1,\\O(h),&s\to0.\end{cases}
\end{gathered}
$$
Set $i=0$ on the orthogonal arm and $i=1$ on the aligned arm. Then $u=U_{i0}\to0$, $h/u\to0$, and on the aligned arm $p/q\to0$.

We may make both four-dimensional joint states faithful while preserving $P,Q$ exactly. Apply the same flag channel
$$
\mathcal D_\eta(T)=(1-\eta)T+\eta\operatorname{Tr}(T)I_2/2
$$
to each state. On the joint pair this gives
$$
A_\eta=(1-\eta)A+\eta P\otimes I_2/2,
\qquad B_\eta=(1-\eta)B+\eta Q\otimes I_2/2.
$$
Both are faithful since $P,Q$ have rank two. The flag blocks remain classical. Joint convexity and lower semicontinuity imply $D(A_\eta\Vert B_\eta)\to D(A\Vert B)$ at each fixed datum, so the loss converges. The ordinary Petz return converges because $Q^{-1/2}$ is fixed and square roots are continuous. Choose $\eta$ separately at each member so that changes in loss and error are $o(h^2)$ and $o(h)$, and the root-entry changes are $o(h)$ and, on the orthogonal arm, $o(\sqrt q\,h)$ for the reference off-diagonal. All displayed profiles are preserved. The weights are chosen separately for each datum. Suppress $\eta$ thereafter.

Write $A_f=X_f^2$, $B_f=Y_f^2$ for the chosen flag, and use $A,B$ for the full faithful joint pair in common retained coordinates. The positive lower boundary of Continuation I (90.4) gives, for every fixed interval $I=[a,2a]$ with $a>0$,
$$
\Delta_T\ge\int_I w_-(t)
\bigl\|A^{1/2+it}B^{-it}-\sqrt A\,P^{it}Q^{-it}\bigr\|_2^2\,dt,
\qquad w_-(t)=\frac{\pi}{\cosh(2\pi t)-1}.
\tag{804.1}
$$
Here retained operators are lifted by the flag identity. The sign and order follow directly from $f(z)=\sqrt A-A^{1/2-z}P^zQ^{-z}B^z$: multiplying $f(it)$ on the left by $A^{it}$ and on the right by $B^{-it}$ yields the difference in (804.1). These multipliers are unitary.

Let $v$ be the top eigenvector of $A_f$ in its $P$ basis, with $v_0>0$, and let $w$ be the eigenvector of $B_f$ in its $Q$ basis belonging to eigenvalue $\mu_i$, with $w_i>0$. Label the reference eigenvalues from the larger one. Since the root spectral gaps tend to $1/\sqrt2$,
$$
v_0\to1,\quad |v_1|/h\to1,\quad w_i\to1,
\qquad
|w_{1-i}|=
\begin{cases}O(\sqrt q\,h),&s\to1,\\O(h),&s\to0.\end{cases}
$$
The top eigenvalue $\lambda$ of $A_f$ tends to $1/2$. These estimates also hold for $i=1$, the small reference eigenvalue: the gap from the other reference eigenvalue stays bounded below.

Take the $(v,w)$ matrix entry in (804.1), divide by $\sqrt\lambda$, and cancel $\exp(it\log(p_0/q_i))$. The resulting scalar function is exactly
$$
g(t)=b_1e^{it\kappa}-\sum_{k,j=0}^1 b_{kj}e^{it f_{kj}},
\quad b_{kj}=\overline{v_k}\,U_{jk}\,w_j,
\quad f_{kj}=\log(p_k/q_j)-\log(p_0/q_i).
\tag{804.2}
$$
The eigenbases have been rephased so that $U$ is real; with general phases the appropriate conjugate of $U$ appears. Also
$$
\kappa=\log(\lambda/\mu_i)-\log(p_0/q_i),\qquad
b_1=\langle v,U^*w\rangle=\sum_{k,j}b_{kj}.
$$
The last equality is exact, since the two boundary operators agree at $t=0$. Put $a_p=\log(p_0/p)$ and $a_q=\log(q_0/q)$; both tend to infinity.

On the orthogonal arm ($i=0$), the central coefficient $b_0=b_{00}\sim u$ has $h/b_0\to0$. The coefficient $d=b_{10}$ at frequency $-a_p$ has $|d|/h\to1$. The other two terms have coefficients $o(h)$, irrespective of their frequencies.

On the aligned arm ($i=1$), the central coefficient is $b_0=b_{01}\sim u$. There are two possible leading satellites: $d_1=b_{11}$ at frequency $-a_p$, with $|d_1|/h\to1$, and $d_2=b_{00}=O(h)$ at frequency $-a_q$. The fourth coefficient is $o(h)$. The two displayed frequencies escape and separate because
$$
a_p-a_q=\log\frac{p_0q}{p q_0}\longrightarrow+\infty.
$$
It is harmless if $d_2=o(h)$. Thus, on either arm, for one or two separated escaping frequencies $f_\nu$,
$$
g(t)=b_1e^{it\kappa}-b_0-\sum_\nu d_\nu e^{itf_\nu}+r(t),
\quad \sup_{t\in I}|r(t)|=o(h),\quad
b_1-b_0=O(h),\quad |b_0|/h\to\infty,
\tag{804.3}
$$
where each $d_\nu=O(h)$ and at least one has modulus asymptotic to $h$.

The entropy bound and $\Delta_T=O(h^2)$ imply $\|g\|_{L^2(I)}=O_I(h)$, since $\lambda\to1/2$ and $w_-$ has a positive minimum on $I$. Equation (804.3) gives
$$
\|e^{it\kappa}-1\|_{L^2(I)}=O_I(h/|b_0|)\longrightarrow0.
$$
This forces $\kappa\to0$: on a compact set of nonzero real frequencies the norm has a positive minimum, and as $|\kappa|\to\infty$ its squared norm tends to $2|I|$. Near zero it is bounded below by a positive multiple of $|\kappa|$. Hence $\kappa=O_I(h/|b_0|)$, and Taylor expansion gives
$$
\frac{b_1e^{it\kappa}-b_0}{h}
=\frac{b_1-b_0}{h}+it\frac{b_1\kappa}{h}+o(1)
\quad\hbox{in }L^2(I),
\tag{804.4}
$$
with bounded affine coefficients. The remainder is bounded by a constant times $|b_1|\kappa^2/h=O_I(h/|b_0|)\to0$.

Direct integration shows that each escaping exponential has inner products tending to zero against $1,t$, and distinct satellites have mutual inner product tending to zero. Expanding the squared norm in (804.3)–(804.4) consequently yields
$$
\liminf\frac1{h^2}\int_I|g(t)|^2\,dt\ge|I|.
\tag{804.5}
$$
Indeed the satellite energy is $|I|\sum_\nu|d_\nu/h|^2+o(1)$, at least $|I|+o(1)$, while the affine contribution has nonnegative squared norm. Bounded coefficients suffice; their convergence is unnecessary.

The spectral matrix-entry factor in (804.1) is $\lambda\to1/2$, so (804.5) implies
$$
\liminf\frac{\Delta_T}{h^2}
\ge\frac{|I|}{2}\min_{t\in I}w_-(t)
=\frac{a\pi}{2(\cosh(4\pi a)-1)}.
\tag{804.6}
$$
Take $a=1/4096$. The elementary bound $\cosh x-1\le x^2$ for $0\le x\le1$ makes the last expression at least $128/\pi>10$, contradicting $\Delta_T/h^2\to10$. Thus no supported finite sequence has score tending to ten. The universal bound ten is Continuation IX Theorem 741.1, so its supremum over positive-loss data is strictly below ten. At zero loss the supported endpoint bound gives zero error. This proves the theorem. $\square$

The positive boundary formula (804.1) is the lower term of Yang’s exact identity in Theorem II.1, equation (II.5). The partial-trace adjoint is a unital star homomorphism, so its two Schwarz defects vanish by Appendix A. With $f(z)=\sqrt A-\Gamma(\bar z)^*$, the formula agrees with Continuation I (90.4). The proof uses the original boundary identity and the physical two-outcome reduction in §803. [Yang, arXiv:2609.33815v2](https://arxiv.org/html/2609.33815v2#S2.Thmtheorem1)

An independent Codex review checked the signed cell expansion, preservation of both marginals, the flag root estimates, datum-dependent faithful regularization and the two frequency cases. Its analytic and numerical replays checked the interval constant and the entropy identity. The antecedents are Continuation I §90, IX §§727–741 and X §§797–802.

## 追加锚（本行以下为增补区）

## 805. Lower entropy boundary and separated retained modular frequencies

Let $A,B$ be density matrices on a finite retained system and environment with $\operatorname{supp}A\subseteq\operatorname{supp}B$. Write $P,Q$ for their retained partial traces, and let $\Delta=D(A\Vert B)-D(P\Vert Q)$. All logarithms are natural. Restrict the retained space to the support of $Q$. Use the positive eigenvalues and their spectral projections $(p_k,P_k)$ and $(q_j,Q_j)$, with the projectors lifted by the environment identity. Group the distinct retained log ratios $\log(p_k/q_j)$ as $f_1,\ldots,f_m$ and define $M_l=\sum_{k,j:\log(p_k/q_j)=f_l} P_kQ_j$. Assume $m\ge2$ and put $d=\min_{l\ne r}|f_l-f_r|>0$, $L=16/d$, and
$$
K=\frac{16(\cosh(8\pi L)-1)}{\pi L}.
$$

Use orthonormal eigenbases $(u_a,\lambda_a)$ of $A$ and $(v_b,\mu_b)$ of $B$. In every sum take $\lambda_a>0$ and all $b$ unless a further restriction is stated. Put $z_l=\langle u_a,M_l v_b\rangle$ and $z=\langle u_a,v_b\rangle=\sum_l z_l$. The lifted support contains $u_a$ because $\operatorname{Tr}(A(I-\Pi_P))=0$ and $A\ge0$. This proves the last equality. For $\mu_b>0$ put $\beta_{ab}=\log\lambda_a-\log\mu_b$ and let $j(a,b)$ minimize $|\beta_{ab}-f_l|$, with ties broken by the smallest index. Set $J(a,b)=\{j(a,b)\}$ for $\mu_b>0$ and $J(a,b)=\varnothing$ for $\mu_b=0$.

**Theorem 805.1 (Separation on the physical joint spectral pairs).** The actual Umegaki loss controls both
$$
\sum_{a,b}\lambda_a\sum_{l\notin J(a,b)}|z_l|^2\le K\Delta,
$$
and
$$
\sum_{a,b:\mu_b>0}\lambda_a |z|^2
\min\{L^2|\beta_{ab}-f_{j(a,b)}|^2,1\}
\le 32mK\Delta.
$$
When $d\ge128\pi$, the bound $\cosh x-1\le x^2$ on $[0,1]$ gives $K\le 16384\pi/d$. The first bound is independent of both Hilbert-space dimensions, the number of retained frequencies and the eigenvalue floor.

*Proof.* For faithful data, Yang's Eq. (II.5), the left boundary of Continuation I (90.4), gives
$$
\Delta\ge \int_{L}^{4L} w_-(t)
\| A^{1/2+it} B^{-it}-\sqrt A P^{it}Q^{-it}\|_2^2\,dt,
\qquad w_-(t)=\frac{\pi}{\cosh(2\pi t)-1}.
$$
The adjoint of partial trace is a star homomorphism. For faithful data the entry in $(u_a,v_b)$ is $\sqrt{\lambda_a}g(t)$, where $g(t)=z e^{it\beta_{ab}}-\sum_l z_l e^{it f_l}$. For supported data, use the same boundary inequality on the two faithful mixtures with the normalized joint identity. Their joint and retained eigenbases can be kept fixed. The two relative entropies converge by joint convexity and lower semicontinuity. In each entry with $\lambda_a>0$, terms from the zero eigenspace of $P$ have identically zero coefficient. When $\mu_b=0$, support inclusion gives $z=0$, so the native term is identically zero during this approximation. When $\mu_b>0$, the finite phases converge. Take the limit on the fixed interval determined by the original frequencies before using frequency separation. On that interval the restricted integral inequality holds in the limit with $g(t)=-\sum_l z_l e^{it f_l}$ for $\mu_b=0$. Write $E=\int_L^{4L}|g(t)|^2\,dt$ and $R=\sum_{l\notin J(a,b)}|z_l|^2$ for each pair.

For the frequency estimate, use the tent function $w(t)=\max(1-2|t-3L/2|/L,0)$ on $[L,2L]$. Its Fourier integral is
$$
\int w(t)e^{i\omega t}\,dt
=\frac L2 e^{3i\omega L/2}
\left(\frac{\sin(\omega L/4)}{\omega L/4}\right)^2.
$$
This follows by convolving two intervals of length $L/2$. Order the frequencies increasingly. The diagonal Gram entry is $L/2$. The sum of the absolute off-diagonal entries in each row is bounded by $32/(Ld^2)$, using $|f_l-f_r|\ge d|l-r|$ and $\sum_{n\ge1}1/n^2\le2$. The inequality $2|c_lc_r|\le |c_l|^2+|c_r|^2$ therefore gives
$$
\int_L^{2L}\left|\sum_l c_l e^{itf_l}\right|^2dt
\ge\int_L^{2L}w(t)\left|\sum_l c_l e^{itf_l}\right|^2dt
\ge\left(\frac L2-\frac{32}{Ld^2}\right)\sum_l|c_l|^2
\ge\frac L4\sum_l|c_l|^2.
$$

For $\mu_b>0$, the difference $g(t+s)-e^{is\beta_{ab}}g(t)$ cancels the native term. If $l\ne j(a,b)$, then $|\beta_{ab}-f_l|\ge d/2$ by the closest-frequency rule. Hence $\int_L^{2L}|e^{is f_l}-e^{is\beta_{ab}}|^2ds\ge 2L-8/d\ge L$. Apply the previous estimate with $c_l=z_l(e^{isf_l}-e^{is\beta_{ab}})$ and integrate $s$ over the same interval. The result is at least $L^2 R/4$. On the other hand, the shifted differences have integrated square at most $4LE$, since both the untranslated and translated intervals lie in $[L,4L]$. Thus $R\le16E/L$. For $\mu_b=0$, apply the separated-frequency estimate directly to $g$ to obtain $R\le 4E/L$. Summing over the joint eigenpair with weights $\lambda_a$, and bounding $w_-$ from below at $4L$, proves the first bound.

For $\mu_b>0$ and $j=j(a,b)$, the exact sum for $z$ gives
$$
z(e^{it\beta_{ab}}-e^{it f_j})
=g(t)+\sum_{l\ne j} z_l(e^{it f_l}-e^{it f_j}).
$$
Its squared integral over $[L,2L]$ is at most $2E+8L(m-1)R$. For real $x$,
$$
\int_1^2|e^{ixt}-1|^2dt\ge \frac14\min\{x^2,1\}.
$$
For $|x|\le1$, use $|e^{iy}-1|\ge 2|y|/\pi$ on $|y|\le2$ and $\int_1^2 t^2dt=7/3$. For $1\le|x|\le2$, the cosine on $[1,4]$ is at most $\cos1$ and the left side is at least $2(1-\cos1)>1/4$. For $|x|\ge2$, the absolute sinc at $|x|/2$ is at most $\sin1<7/8$, using monotonicity on $[1,\pi]$ and the bound $1/\pi$ beyond it. Direct integration then gives the same lower bound $1/4$. After scaling to $[L,2L]$ and using $R\le16E/L$, the second assertion follows from $4(2+128(m-1))/16\le32m$. $\square$

**Corollary 805.2 (Source spectral law and its tensor products).** On the joint labels $(a,b,l)$ define probability laws $W_{abl}=\lambda_a|z_l|^2$ and $V_{abl}=\lambda_a|z|^2\mathbf 1_{l\in J(a,b)}$. Their squared Hellinger distance, in the convention $H^2=1-\sum\sqrt{WV}$, obeys $H^2(W,V)\le(m/2)K\Delta$. The $l$-marginal of $W$ is the retained source Nussbaum–Szkoła log ratio law. The $(a,b)$-marginal of $V$ is the native source Nussbaum–Szkoła law. Consequently the TV distance between the $N$-copy retained label law and the $N$-copy nearest-quantized native label law is at most $\min\{1,\sqrt{NmK\Delta}\}$. Both arrays are distributions of finite experiments on the source state.

*Proof.* The matrices $P_kQ_j$ are orthogonal for the $A$-weighted Hilbert–Schmidt inner product $\operatorname{Tr}(A CD^*)$. Orthogonality of the reference eigenprojectors eliminates terms with different $j$, and for fixed $j$ the remaining trace is $\operatorname{Tr}(P P_kQ_jP_{k'})$, which vanishes for distinct $k,k'$. Their squared norms are $p_k\operatorname{Tr}_{\rm ret}(P_kQ_j)$. This proves normalization and identifies the $l$-marginal of $W$. For a physical realization of $W$, first measure the eigenbasis of $A$, then apply the instrument with one Kraus operator $M_l^*$ per retained frequency. Indeed, in $M_lM_l^*$, two summands with distinct $j$ multiply to zero. At equal $j$, equality of the log ratios forces equal $k$. Thus
$$
\sum_l M_lM_l^*=\sum_{k,j}P_kQ_jP_k=\Pi_P,
$$
the lifted support projection of $P$. The complementary projection is an additional Kraus operator whose outcome has source probability zero. Finish by measuring the eigenbasis of $B$. This gives the claimed $W_{abl}$. For $V$, measure the eigenbases in succession and assign the nearest frequency from their recorded eigenvalues. The native law is normalized since $\sum_b|\langle u_a,v_b\rangle|^2=1$. For the two arrays of square roots, the discarded entries contribute $\sum_{a,b}\lambda_a R$. At the selected entry, $(|z|-|z_j|)^2\le |z-z_j|^2\le(m-1)R$. Their squared Euclidean distance is therefore at most $mK\Delta$. Since affinity is multiplicative under tensor products, $H^2(W^{\otimes N},V^{\otimes N})\le N H^2(W,V)$. Total variation is at most $\sqrt{2H^2}$, and taking the $l$-marginal is contractive. $\square$

**Proposition 805.3 (Sharp separation order with a physical retained qubit).** The factor of order $1/d$ in the discarded source mass, squared Hellinger bound and truncated phase bound cannot be replaced by $o(1/d)$ uniformly. Each has a faithful commuting example on one retained qubit and two flags.

*Proof.* Let $d>0$, $p=(1+e^d)^{-1}$, $P=\operatorname{diag}(1-p,p)$ and $Q=I_2/2$. The retained frequencies are $f_0=\log(2(1-p))$ and $f_1=\log(2p)$, separated by $d$. Make the joint states diagonal in retained and flag labels. In retained row zero let the two states have the same uniform conditional flag law. In retained row one use source conditional law $(1/2,1/2)$ and reference conditional law $(e^{-\alpha d}/2,1-e^{-\alpha d}/2)$. Both states are faithful for every $d>0$ and $\alpha>0$. The retained marginals are exactly $P,Q$, and the true loss is
$$
\Delta=\frac p2\left(\alpha d-\log(2-e^{-\alpha d})\right).
$$
On the first flag in row one, of source mass $p/2$, the native log ratio is $f_1+\alpha d$, while its only nonzero retained component lies at $f_1$. Take $\alpha=1$. The nearest retained frequency on that event is $f_0$. The second flag of that row has native log ratio $f_1-\log(2-e^{-d})$ and is assigned to $f_1$. Row zero is assigned to $f_0$. In the common diagonal eigenbasis the discarded source mass and $H^2(W,V)$ both equal $p/2$. Their ratio to $\Delta/d$ tends to one. Take $\alpha=1/3$ for the phase bound. On the first flag the nearest retained frequency is $f_1$, and $L|\beta-f_1|=(16/d)(d/3)=16/3$. The truncated phase cost is at least $p/2$, so its ratio to $\Delta/d$ has lower limit at least three. $\square$

[Yang v2, Eq. (II.5)](https://arxiv.org/html/2609.33815v2#S2.Thmtheorem1) · [Nussbaum and Szkoła, arXiv:quant-ph/0607216](https://arxiv.org/abs/quant-ph/0607216)

## 806. Reference spectral law with a vanishing source entropy loss

**Proposition 806.1 (Reference-frequency separation).** There are faithful commuting density pairs on a retained qutrit and two flags for which the three retained log ratios have spacing $d\to\infty$, the source Umegaki loss tends to zero, and the reference probability that changes retained frequency under nearest quantization of the native log ratio is exactly $1/6$. The resulting reference label laws have TV distance $1/6$.

*Proof.* Put $Q=I_3/3$ and $p_k=e^{-kd}/(1+e^{-d}+e^{-2d})$ for $k=0,1,2$. The retained log ratios $f_k=\log(3p_k)$ satisfy $f_k-f_{k+1}=d$. Use uniform reference flags in each row and uniform source flags in rows zero and two. In row one use source flag probabilities $(e^{-d}/2,1-e^{-d}/2)$. The true source entropy loss is exactly $p_1 D((e^{-d}/2,1-e^{-d}/2)\Vert(1/2,1/2))\sim p_1\log2$.

In the common diagonal eigenbasis, the first flag in row one has native log ratio $f_1-d=f_2$ and reference probability $1/6$. The second flag has native log ratio $f_1+\log(2-e^{-d})$ and is nearest to $f_1$ for $d>2\log2$. All flags in rows zero and two retain their original labels. The native reference law quantized to the nearest retained label is consequently $(1/3,1/6,1/2)$. The retained reference law is $(1/3,1/3,1/3)$ and the TV distance is $1/6$. $\square$

For a retained qubit, reference phase proximity already fails. Use the qubit marginals in Proposition 805.3 and uniform reference flags in both rows. Use uniform source flags in row zero and source flags $(e^{-d}/2,1-e^{-d}/2)$ in row one. Then $Delta\sim p\log2$. The first flag of the rare source row has native log ratio $f_1-d$, with reference mass $1/4$. Its nearest retained frequency is $f_1$, and $L|\beta-f_1|=16$, so its contribution to the reference-weighted truncated phase cost is $1/4$. This also occurs with strictly positive joint states at every finite $d$.

## 807. Reference amplification required for large ordinary Petz scores

Use the physical setting of §805 and the ordinary Petz return for the retained partial trace. Its full trace error is $e=\|A-\sqrt B Q^{-1/2}P Q^{-1/2}\sqrt B\|_1$. Extend the definitions of $z_l$ to all joint eigenpairs, and set $J(a,b)=\varnothing$ when either joint eigenvalue is zero. Put $k(d)=(d/2)/\sinh(d/2)$ and assume $\gamma=1-(m-1)k(d)>0$. Define a reference-weighted mass on discarded components by
$$
B_{\rm far}^2
=\sum_{a,b}\sum_{l\notin J(a,b)}\mu_b e^{f_l}|z_l|^2 .
$$

**Theorem 807.1 (A necessary amplification condition for large scores).** For every supported finite datum in this setting,
$$
\frac e2\le\sqrt{\Delta/\gamma}+\sqrt m\bigl(\sqrt{K\Delta}+B_{\rm far}\bigr).
$$
For $R>0$, let $T(R)$ be the submass of $B_{\rm far}^2$ with $\mu_b e^{f_l}>R\lambda_a$. Then $B_{\rm far}^2\le RK\Delta+T(R)$. In particular, consider any sequence of positive-loss data with $m\le M$, $d\to\infty$ and $\liminf e^2/\Delta\ge c>4$. For every choice of $R=o(d)$,
$$
\liminf\frac{T(R)}{\Delta}\ge\frac{(\sqrt c/2-1)^2}{M}.
$$
For retained reference rank at most two one can take $M=4$, giving a necessary condition at score six.

*Proof.* Write $X=\sqrt A$, $Y=\sqrt B$, and $S=P^{1/2}Q^{-1/2}Y$. Then $X^*X=A$, $S^*S$ is the actual ordinary return, and both amplitudes have Hilbert–Schmidt norm one. The Gram difference and Schatten Hölder yield $e\le2\|X-S\|_2$. Use the logistic comparison energy
$$
\mathcal L=\int_{\mathbb R}\frac{\pi}{\cosh(2\pi t)+1}
\bigl\|X P^{it}Q^{-it}-P^{1/2+it}Q^{-1/2-it}Y\bigr\|_2^2\,dt
\le\Delta .
$$
For faithful states the comparison in Continuation I (90.5) and the nonnegative remainder (93.5) apply in every dimension. The contour proof is a sum over Hilbert–Schmidt coordinates of the bounded analytic function $f(z)=X-A^{1/2-z}P^zQ^{-z}B^z$ and uses only $f(0)=0$ and the true boundary identity. For supported states use the faithful identity mixtures from §805. On the retained support of $Q$, the inverse of $Q$ stays bounded for each fixed datum. The zero-$P$ cells have vanishing amplitudes from both roots. The two comparison amplitudes of the approximants each have Hilbert–Schmidt norm one, so the integrable logistic weight allows passage to the limit. Use support powers in the resulting expression.

The entry in the joint eigenpair $(u_a,v_b)$ has coefficients $D_l=(\sqrt{\lambda_a}-e^{f_l/2}\sqrt{\mu_b})z_l$ and phases $e^{it f_l}$. The terms involving the zero spectral projection of $P$ vanish since $X$ is supported on the lifted support of $P$. The Fourier correlation is $k(f_l-f_r)$. Its diagonal entries equal one, and the absolute value of an off-diagonal entry is at most $k(d)$ because $k$ is even and decreases on $[0,\infty)$. Expanding the quadratic form and applying $2|D_lD_r|\le |D_l|^2+|D_r|^2$ gives
$$
\sum_{a,b,l}|D_l|^2\le\Delta/\gamma .
$$
On each joint pair there is at most one selected mode, so the matrix whose entries are the selected coefficients has norm at most $\sqrt{\Delta/\gamma}$. For the remaining matrix, apply Cauchy–Schwarz in $l$ and the triangle inequality to the two root terms of $D_l$. The source amplitude contributes at most $\sqrt{mK\Delta}$ by Theorem 805.1. The reference amplitude contributes at most $\sqrt m B_{\rm far}$. Their sum with the selected matrix is $X-S$, proving the first bound.

On the terms omitted from $T(R)$, the reference weight is at most $R\lambda_a$. Their total mass is at most $RK\Delta$ by the same theorem. Since $\gamma\to1$ and $K=O(1/d)$ for bounded $m$, the first estimate forces
$\liminf B_{\rm far}/\sqrt\Delta\ge(\sqrt c/2-1)/\sqrt M$. The truncation bound and $RK\to0$ give the claimed tail estimate. $\square$

## 追加锚（本行以下为增补区）

## 808. Reference amplification in the trace residual

Use the supported finite partial-trace setting of §§805 and 807. Put $X=\sqrt A$, $Y=\sqrt B$, $S=P^{1/2}Q^{-1/2}Y$, $D=X-S$ and $e=\|A-S^*S\|_1$. All retained operators are lifted by the environment identity. Use the joint eigenbases, distinct retained frequencies $f_l$, entries $z_l$ and sets $J(a,b)$ from those sections. For each entry write
$$
a_l=\sqrt{\lambda_a}\,z_l,\qquad
b_l=e^{f_l/2}\sqrt{\mu_b}\,z_l,\qquad
d_l=a_l-b_l .
$$
In particular, the matrix $D$ has entries $\sum_l d_l$ in the mixed joint eigenbases. Let $D_J$ have entries $\sum_{l\in J(a,b)} d_l$. For $R>0$, let $H_R$ have entries
$$
(H_R)_{ab}=\sum_{l\notin J(a,b)} b_l\,
  \mathbf 1_{\mu_b e^{f_l}>R\lambda_a}.
$$
The sum keeps the complex phases of the reference terms. As in §807, assume $\gamma=1-(m-1)k(d)>0$ and use the constant $K$ of §805.

**Theorem 808.1 (Trace residual from the amplified reference terms).** One has the finite bounds
$$
\begin{aligned}
\|D_J\|_2 &\le\sqrt{\Delta/\gamma},\
\|H_R\|_2&\le\sqrt m\bigl(\sqrt{\Delta/\gamma}+\sqrt{K\Delta}\bigr),\
\bigl\|A-S^*S-(XD_J+D_J^*X-XH_R-H_R^*X)\bigr\|_1
&\le 2\sqrt m(1+\sqrt R)\sqrt{K\Delta}+m\Delta/\gamma .
\end{aligned}
$$
Along sequences with $0<\Delta\to0$, bounded $m$ and $d\to\infty$, suppose $\liminf e^2/\Delta\ge c>4$. Then for every $R>0$ with $R=o(d)$,
$$
\liminf \frac{\|XH_R+H_R^*X\|_1}{2\sqrt\Delta}
\ge\frac{\sqrt c}{2}-1 .
$$

*Proof.* Theorem 805.1 gives $\sum_{a,b,l\notin J(a,b)}|a_l|^2\le K\Delta$. The separated logistic Gram estimate in Theorem 807.1 gives $\sum_{a,b,l}|d_l|^2\le\Delta/\gamma$. Each $J(a,b)$ has at most one element. Cauchy–Schwarz within each entry gives $\|D\|_2^2\le m\Delta/\gamma$. The array of all retained $b_l$ terms in the definition of $H_R$ has Euclidean norm at most $\sqrt{\Delta/\gamma}+\sqrt{K\Delta}$, using $b_l=a_l-d_l$. Summing within an entry costs at most $\sqrt m$. The entries of $D-D_J+H_R$ consist of the discarded source terms minus the discarded reference terms with $\mu_b e^{f_l}\le R\lambda_a$. The latter squared Euclidean mass is at most $RK\Delta$. Thus $\|D-D_J+H_R\|_2\le\sqrt m(1+\sqrt R)\sqrt{K\Delta}$. Substitute this into
$$
A-S^*S=XD+D^*X-D^*D,
$$
and use $\|X\|_2=1$. For the limit, $\gamma\to1$, $K=O(1/d)$, and the displayed trace remainder is $o(\sqrt\Delta)$. The contribution of $XD_J+D_J^*X$ is at most $2\sqrt{\Delta/\gamma}$. $\square$

**Corollary 808.2 (Localization to the dominant retained row).** Assume the sequence in Theorem 808.1 has retained rank two with smaller source population $p\to0$. Let $P_0$ denote the dominant source retained projection. For $\tau\ge0$ let $L_\tau=\mathbf 1_{(\tau,\infty)}(A)$ and write $w_\tau=\operatorname{Tr}A(I-L_\tau)$. If $w_\tau\to0$ for the chosen sequence of thresholds, then
$$
\liminf\frac{\|P_0L_\tau H_R\|_2}{\sqrt\Delta}
\ge\frac{\sqrt c}{2}-1.
$$

*Proof.* Schatten Hölder gives $\|X(I-L_\tau)H_R\|_1\le\sqrt{w_\tau}\|H_R\|_2$. Insert $P_0+(I-P_0)$ between $X$ and $L_\tau$ in the other product. Since $\|XP_0\|_2=\sqrt{1-p}$ and $\|X(I-P_0)\|_2=\sqrt p$, this gives
$$
\frac12\|XH_R+H_R^*X\|_1
\le \sqrt{1-p}\|P_0L_\tau H_R\|_2
   +(\sqrt p+\sqrt{w_\tau})\|H_R\|_2 .
$$
Theorem 808.1 bounds the last norm by $O(\sqrt\Delta)$. $\square$

## 809. A bound from reference coherence

**Theorem 809.1 (Conditional reference coherence and an asymptotic coefficient four).** Suppose the retained reference has rank two and distinct eigenvalues $q_0,q_1$. Write $Q_j$ for its two retained spectral projections, $t_j=\operatorname{Tr}_{\rm ret}(P Q_j)$ and $s_B=\|Q_0YQ_1\|_2^2$. Put
$$
h=\max_j \|Q_j B Q_j\|_\infty/q_j\in(0,1].
$$
For $\ell>1$ and $R\tau\ge\ell h$ one has
$$
\|L_\tau H_R\|_2^2
\le \frac{4s_B}{(1-\ell^{-1/2})^2}
     \left(\frac{t_0}{q_0}+\frac{t_1}{q_1}\right).
$$
Suppose $d\to\infty$, $0<\Delta\to0$ and the thresholds obey $R=o(d)$, $R\tau\ge2h$ and $w_\tau\to0$. If
$$
s_B\left(\frac{t_0}{q_0}+\frac{t_1}{q_1}\right)=o(\Delta),
$$
then $\limsup e^2/\Delta\le4$. Block-diagonal references in the retained reference basis satisfy the coherence condition exactly, including noncommuting source and reference joint matrices.

*Proof.* Within the retained cell $(k,j)$ contributing to $f_l$, the reference amplitude is the matrix
$$
C_{kj}=\sqrt{p_k/q_j}\,P_kQ_jY.
$$
A nonzero entry of the masked cell contributing to $L_\tau H_R$ has $\lambda_a>\tau$ and $\mu_b e^{f_l}>R\lambda_a$. Since $e^{f_l}=p_k/q_j$ and $p_k\le1$, it has $\mu_b>\ell h q_j$. Deleting entries decreases the Hilbert–Schmidt norm. There are at most four retained cells even if some frequencies coincide. Cauchy–Schwarz over cells then gives
$$
\|L_\tau H_R\|_2^2
\le4\sum_{k,j}\|C_{kj}\mathbf 1_{(\ell h q_j,\infty)}(B)\|_2^2
=4\sum_j\frac{t_j}{q_j}
   \operatorname{Tr}\bigl(Q_j B\mathbf 1_{(\ell h q_j,\infty)}(B)\bigr).
$$
The equality uses $Q_jP_kQ_j=\operatorname{Tr}_{\rm ret}(P_kQ_j)Q_j$ for the one-dimensional retained projection $Q_j$. It also holds when $P$ has a single nonzero eigenvalue or a repeated eigenvalue, using its spectral projections.

In the lifted range of $Q_j$, $\|Q_jYQ_j\|_\infty\le\sqrt{h q_j}$. Indeed $(Q_jYQ_j)^2\le Q_j B Q_j$ and the latter has operator norm at most $h q_j$. For an eigenvector $v_b$ of $B$ with $\mu_b>\ell h q_j$, the equation
$$
(\sqrt{\mu_b}I-Q_jYQ_j)Q_jv_b=Q_jY(I-Q_j)v_b
$$
therefore gives
$$
\mu_b\|Q_jv_b\|^2\le
 (1-\ell^{-1/2})^{-2}\|Q_jY(I-Q_j)v_b\|^2.
$$
Sum over the indicated eigenvectors for each $j$. Both off-diagonal blocks of the Hermitian root have squared Hilbert–Schmidt norm $s_B$, proving the finite bound. In the stated limit, split $XH_R=XL_\tau H_R+X(I-L_\tau)H_R$. The bounds above and in Theorem 808.1 give $\|XH_R\|_1=o(\sqrt\Delta)$. Apply the trace residual estimate with $R=o(d)$. $\square$

If $Q=I_2/2$ on its retained support, put $h=2\|B\|_\infty$. The bound $\mu_b e^{f_l}\le h$ makes $L_\tau H_R=0$ whenever $R\tau\ge h$. The same asymptotic conclusion holds with these thresholds and $w_\tau\to0$.

**Corollary 809.2 (Growing source rank and flat reference conditionals).** In Theorem 809.1, if $r=\operatorname{rank}A$ and $r h=o(d)$, the source spectral mass hypothesis is automatic for a suitable threshold. In particular, block-diagonal qubit references with this rank and conditional norm scaling give asymptotic coefficient at most four.

*Proof.* Choose $R=\sqrt{d\max(1,rh)}$ and $\tau=2h/R$. Then $R=o(d)$ and $w_\tau\le r\tau\to0$. This also applies to the scalar case with its specified $h$. $\square$

## 810. A large amplified mass with a vanishing Petz score

**Proposition 810.1 (A faithful commuting family).** There are faithful retained qubit examples with $d\to\infty$, $\Delta\to0$ and $\|P_0 H_R\|_2^2/\Delta\to1$ for every $0<R=o(d)$, while the actual ordinary Petz score tends to zero.

*Proof.* Write $\epsilon=e^{-d}$, $w=e^{-d/2}$, $p_0=(1+\epsilon)^{-1}$ and $p_1=\epsilon p_0$. Use $P=\operatorname{diag}(p_0,p_1)$ and $Q=I_2/2$. Both joint states are diagonal in two retained and two flag coordinates. In retained row zero, use reference flag law $(w,1-w)$ and source flag law $(\epsilon w,1-\epsilon w)$. In retained row one, use uniform flags in both states. Their two retained frequencies are $f_0=\log(2p_0)$ and $f_1=f_0-d$. The first flag in row zero has native frequency $f_1$, physical retained component $f_0$ and reference amplification $e^d$. All other flags are assigned to the frequency of their own row. Consequently $H_R$ has one nonzero diagonal entry $\sqrt{p_0w}$ for $R<e^d$. On this entry $X$ has value $\sqrt{p_0\epsilon w}$. The Petz return has the source retained marginals with the original reference flag conditionals. Thus
$$
\begin{aligned}
\Delta&=p_0\left[-d\epsilon w+(1-\epsilon w)
         \log\frac{1-\epsilon w}{1-w}\right]\sim p_0w,\
e&=2p_0 w(1-\epsilon).
\end{aligned}
$$
In particular $e^2/\Delta\to0$ and $\|XH_R\|_1/\sqrt\Delta\to0$. $\square$

## 追加锚（本行以下为增补区）

## 811. Cluster perturbation in the physical lower boundary

Use the supported finite partial-trace setting of §805. For each positive retained cell $(k,j)$ put
$$
f_{kj}=\log(p_k/q_j),\qquad
w_{kj}=p_k\operatorname{Tr}_{\rm ret}(P_kQ_j),\qquad
M_{kj}=P_kQ_j .
$$
Partition the cells into clusters $C$, choose distinct representatives $g_C$, and put $z_C(a,b)=\langle u_a,(\sum_{(k,j)\in C}M_{kj})v_b\rangle$. For $\mu_b>0$ choose the nearest representative to $\beta_{ab}$ with a deterministic tie rule. Choose the empty set when $\mu_b=0$. In all source sums take $\lambda_a>0$. Let $d$ be the minimum spacing of the representatives, $L=16/d$, and define
$$
V=\sum_{k,j}w_{kj}(f_{kj}-g_{C(k,j)})^2,
\qquad K=\frac{16(\cosh(8\pi L)-1)}{\pi L},
\qquad \mathcal B=\left(\sqrt\Delta+\sqrt{3LV/(2\pi)}\right)^2.
$$

**Theorem 811.1 (Variance bound for clustered retained frequencies).** With at least two clusters, the total discarded source mass
$$
\sum_{a,b}\lambda_a\sum_{C\ {
m unselected}}|z_C(a,b)|^2
$$
is at most $K\mathcal B$. In particular it is $O(\Delta/d+V/d^2)$ as $d\to\infty$, with a universal constant. If each cluster contains at most one $k$ for each given $j$, the two physical source experiments of Corollary 805.2 with the grouped labels have squared Hellinger distance at most $mK\mathcal B/2$, where $m$ is the number of clusters.

*Proof.* Let $X=\sqrt A$. The operators $X M_{kj}$ are mutually Hilbert–Schmidt orthogonal and have squared norms $w_{kj}$, by the retained partial trace and the orthogonality of the spectral projections. Replacing the phase $e^{itf_{kj}}$ by $e^{itg_C}$ in the lower-boundary mismatch therefore costs squared Hilbert–Schmidt norm at most $t^2V$. On $[L,4L]$ the bound $w_-(t)t^2\le1/(2\pi)$ follows from $\cosh x-1\ge x^2/2$. The positive lower-boundary estimate of §805 and the weighted triangle inequality bound the resulting energy by $\mathcal B$. The shift cancellation argument on this interval from Theorem 805.1 applies to the cluster representatives, including the zero-$\mu_b$ entries, and gives the claimed mass bound.

For the instrument, let $M_C=\sum_{(k,j)\in C}M_{kj}$. In $M_CM_C^*$ the cross terms with different $j$ vanish. The cell condition ensures equality of the source indices at any remaining terms. Thus $\sum_C M_CM_C^*=\Pi_P$. The Kraus operators $M_C^*$, completed by $I-\Pi_P$, give the first instrument between the joint eigenbasis measurements. The second experiment uses the nearest group of the actual native frequency. The difference of the two arrays of square roots is bounded as in Corollary 805.2 by $m$ times the discarded mass. $\square$

**Proposition 811.2 (Transfer to the ordinary Petz trace residual).** Suppose the number of clusters is bounded, $d\to\infty$, $0<\Delta\to0$, $V=o(\Delta)$ and $\max_{k,j}|f_{kj}-g_{C(k,j)}|$ stays bounded. For every positive threshold $R=o(d)$, the asymptotic $o(\sqrt\Delta)$ trace residual expansion and the asymptotic necessary amplification condition of Theorem 808.1 hold for the cluster representatives, with its two amplitude arrays formed from $z_C$. The residual is that of the actual ordinary return.

*Proof.* With $Y=\sqrt B$, write the two original cell amplitudes as $X M_{kj}$ and $e^{f_{kj}/2}M_{kj}Y$. Each family is separately orthogonal in Hilbert–Schmidt norm and both families have the same squared cell masses $w_{kj}$. For the reference family this follows by taking the retained trace against $Q$ and using the orthogonality of the $P_k$ and of the $Q_j$. Replacing the time phase of each cell by its cluster phase therefore costs at most $2|t|\sqrt V$ in Hilbert–Schmidt norm. The logistic weight has second moment $1/12$, obtained from the second derivative of its Fourier transform $k$ at zero. The grouped comparison has square-root energy at most $\sqrt\Delta+\sqrt{V/3}$. Separation of the representatives bounds the squared array norm of the grouped discrepancies by this energy divided by $1-(m-1)k(d)$ for sufficiently large $d$.

Next replace the reference multiplier inside each cluster by $e^{g_C/2}$. Put $\omega=\max |f_{kj}-g_C|$. The squared change in the grouped array, and separately in the total endpoint, is at most $e^\omega V/4$. This follows from the reference cell orthogonality and $|e^{(g_C-f_{kj})/2}-1|\le e^{\omega/2}|g_C-f_{kj}|/2$. The new amplitudes thus have a common exponential multiplier within each cluster. Their full separated discrepancy array has norm at most $(1+o(1))\sqrt\Delta$. The discarded grouped source mass is $O(\Delta/d)$ by Theorem 811.1. The mask decomposition in Theorem 808.1 now applies to these amplitudes with $R=o(d)$. Write $S$ and $\widetilde S$ for the actual and modified reference endpoints. We have $\|S\|_2=1$ and $\|\widetilde S-S\|_2=o(\sqrt\Delta)$, so $\|\widetilde S\|_2\le1+o(1)$. Schatten Hölder bounds the trace-norm change in the ordinary Gram by $(\|S\|_2+\|\widetilde S\|_2)\|\widetilde S-S\|_2=o(\sqrt\Delta)$. The actual ordinary return therefore obeys the claimed expansion. $\square$

## 812. The central doublet as its two frequencies merge

In the retained-qubit case with simple positive marginal spectra let the central cells be $00$ and $11$. Write their frequencies as $g_0$ and $g_0+\delta$, and the other two as $g_-$ and $g_+$. Use the three cluster representatives $g_-,g_0,g_+$ and let $d$ be their minimum spacing. Coefficients at cells of zero overlap are taken as zero. In the notation of §805 write $z_0,z_1,z_-,z_+$ for the four joint entries. The central coefficient is $z_0+z_1$.

**Theorem 812.1 (Discarded source mass for a merging doublet).** Put $L=1024/d$ and assume $|\delta|L\le1/100$. With nearest representative selection as in §811, the sum
$$
sum_{a:lambda_a>0,,b}lambda_a
left(sum_{C {
m unselected}} |z_C(a,b)|^2
+mathbf 1_{{0 {
m unselected}}}|delta L z_1(a,b)|^2
ight)
$$
is at most
$$
\frac{3072}{Lw_-(4L)}\Delta .
$$
In particular the discarded clustered source mass is $O(\Delta/d)$ as $d\to\infty$, uniformly in the environment dimension and independently of the ratio $V/\Delta$. The result includes $\delta=0$.

*Proof.* Work in scaled time $x=t/L$ and demodulate by $g_0$. Set $\epsilon=\delta L$ and $\phi_\epsilon(x)=(e^{i\epsilon x}-1)/\epsilon$, with $\phi_0(x)=ix$. A coefficient pair $c_0,c_1$ contributes the function $(c_0+c_1)+\epsilon c_1\phi_\epsilon(x)$. On $[1,2]$, the Gram matrix of $1,ix$ has determinant $1/12$ and trace $10/3$. Its smallest eigenvalue is at least $1/40$. The uniform bound $|\phi_\epsilon(x)-ix|\le2|\epsilon|$ makes the smallest Gram eigenvalue of $1,\phi_\epsilon$ at least $(1/\sqrt{40}-1/50)^2\ge1/64$.

The frequencies of the other two modes in scaled time have distance at least $1024$ from zero and from each other. Integrating by parts on $[1,2]$, the off-block pairings involving $1$ are at most $2/1024$ and those involving $\phi_\epsilon$ at most $4/1024$. Here $|\phi_\epsilon(x)|\le x$ and $|\phi_\epsilon'(x)|=1$. The off-diagonal pairing of the other two modes is at most $2/1024$. The maximum off-block absolute row sum is at most $8/1024$. The complete Gram matrix therefore dominates $I/128$ in these coordinates. At $\delta=0$ its extra coordinate is zero.

Let $F(x)$ be the scaled lower-boundary mismatch in a joint entry, before the factor $\sqrt{\lambda_a}$. For $\mu_b>0$ the shift difference on $x,s\in[1,2]$ cancels the native term. Its retained coefficients up to a common sign are
$$
c_i(s)=z_i\bigl(e^{iL(f_i-g_0)s}-e^{iL(\beta_{ab}-g_0)s}\bigr)=z_i m_i(s).
$$
Writing $E=\int_1^4|F(x)|^2dx$, the shift difference has squared integral at most $4E$. The Gram bound controls the integral in $s$ of
$$
|c_0+c_1|^2+|\epsilon c_1|^2+|c_-|^2+|c_+|^2
$$
by $512E$. Each unselected representative has scaled distance at least $512$ from the native frequency. Both central frequencies have scaled distance at least $512-1/100$ when the central cluster is unselected. For these frequencies $\int_1^2|m_i(s)|^2ds\ge1$. In the central unselected case use
$$
(z_0+z_1)m_0=c_0+c_1-z_1(m_1-m_0),\qquad
|m_1-m_0|\le |\epsilon|s.
$$
After integration over $s\in[1,2]$, $|z_0+z_1|^2+|\epsilon z_1|^2$ is at most
$2\int |c_0+c_1|^2+(17/3)\int |\epsilon c_1|^2$.
Each unselected singleton is controlled by its squared coefficient integral. Their total cost is at most $3072 E$. For $\mu_b=0$ the same bound follows directly from the Gram estimate on $[1,2]$, since the native amplitude vanishes. Summing with weights $\lambda_a$ and using $Lw_-(4L)\sum\lambda_a E\le\Delta$ from §805 proves the claim. $\square$

**Proposition 812.2 (Logistic control of the summed discrepancy and its slope).** Write $D_0,D_1,D_-,D_+$ for the original four physical discrepancy amplitudes from §807. Along any sequence with $d\to\infty$ and $\delta\to0$,
$$
(1-o(1))\bigl(\|D_0+D_1\|_2^2+\|D_-\|_2^2+\|D_+\|_2^2\bigr)
+\tfrac1{24}\|\delta D_1\|_2^2\le\Delta .
$$
The bounds hold for arbitrary $V/\Delta$.

*Proof.* Demodulate the original logistic comparison by $g_0$. Use the central functions $1,(e^{it\delta}-1)/\delta$ and the two single exponentials. The coefficients are $D_0+D_1,\delta D_1,D_-,D_+$. At $\delta=0$ take the central derivative to be $it$ with coefficient zero. The central Gram converges to $\operatorname{diag}(1,1/12)$ by dominated convergence, using the second moment and the even logistic weight. Pairings of the single exponentials with $1$ and with each other tend to zero by the decay of $k$. For pairings with the central divided difference, use the difference quotient of $k$ and the decay of $k'$ at infinity. This also covers arbitrary separation rates and signed $\delta$. The four-coordinate scalar Gram converges in operator norm, and the same bound applies with Hilbert–Schmidt coefficients by summing over their coordinates. The error depends only on the frequency parameters. The squared logistic norm is at most the true loss by §807. $\square$

**Example 812.3 (Cluster variance larger than the true loss).** Let $a=n$, $b=n+1/n$ be the source and reference retained log odds, and take their eigenbases at a fixed angle with nonzero sine and cosine. Use $A=P\otimes\tau'$ and $B=Q\otimes\tau$, with $\tau=I_2/2$ and $\tau'=\operatorname{diag}(1/2+p^2,1/2-p^2)$, where $p=(1+e^n)^{-1}$. The actual loss is $D(\tau'\Vert\tau)\sim2p^4$. At representative $g_0=f_{00}$ the cluster variance is $p\operatorname{Tr}_{\rm ret}(P_1Q_1)/n^2$. Thus $V/\Delta\to\infty$ while the hypotheses of both merging-doublet bounds hold. The three grouped labels still admit the physical instrument of Theorem 811.1 because the two central cells use distinct reference projections.

## 追加锚（本行以下为增补区）

## 813. Ordinary Petz trace residual through the merging doublet

Use the three clusters of §812. In the joint spectral bases put
$$
A_C(a,b)=\sqrt{\lambda_a}\sum_{i\in C}z_i,qquad
B_C(a,b)=\sqrt{\mu_b}\sum_{i\in C}e^{f_i/2}z_i .
$$
Thus $B_C$ uses the original cell multipliers. Let $D_J$ be the matrix formed from $A_C-B_C$ at each selected cluster. Choose no cluster when either joint eigenvalue is zero. Put $H_R(a,b)$ equal to the sum of $B_C(a,b)$ over unselected clusters satisfying $\mu_b e^{g_C}>R\lambda_a$. Write $X=\sqrt A$ and $S=P^{1/2}Q^{-1/2}\sqrt B$.

**Theorem 813.1 (Trace localization at exponential amplification).** Suppose $0<\Delta\to0$, $d\to\infty$ and $\delta\to0$. For any thresholds $0<R<e^{d/2}$ along the sequence,
$$
\begin{aligned}
\|D_J\|_2&\le(1+o(1))\sqrt\Delta,\
\|H_R\|_2&\le(\sqrt3+o(1))\sqrt\Delta,\
\bigl\|A-S^*S-(XD_J+D_J^*X-XH_R-H_R^*X)\bigr\|_1
&=o(\sqrt\Delta).
\end{aligned}
$$
The bounds are uniform in $R$ on the indicated interval, with arbitrary $V/\Delta$. In particular, if $\liminf e^2/\Delta\ge c>4$, then
$$
\liminf\frac{\|XH_R+H_R^*X\|_1}{2\sqrt\Delta}\ge \frac{\sqrt c}{2}-1 .
$$

*Proof.* The grouped discrepancy array has squared norm at most $(1+o(1))\Delta$ by Proposition 812.2. Its entries sum to the actual $D=X-S$ and $\|D\|_2^2\le(3+o(1))\Delta$. The first bound follows since at most one group is selected. The discarded source array has squared norm $O(\Delta/d)$ by Theorem 812.1. The high reference array is its masked source array minus its masked discrepancy array, which yields the second bound after summing within each joint entry.

It remains to control the unselected reference terms with $\mu_b e^{g_C}\le R\lambda_a$. They vanish when either joint eigenvalue is zero. In the positive case, unselectedness gives $|\beta_{ab}-g_C|\ge d/2$. The threshold $R<e^{d/2}$ forces $\beta_{ab}-g_C\ge d/2$, so the ratio $e^{(g_C-\beta_{ab})/2}$ is at most $e^{-d/4}$. For singletons the reference term is this ratio times the source term. In the central doublet one has exactly
$$
B_C=e^{(g_0-\beta_{ab})/2}\sqrt{\lambda_a}
  \bigl[z_0+z_1+(e^{\delta/2}-1)z_1\bigr].
$$
The last summand inside the brackets is controlled by $e^{|\delta|/2}/(2L)$ times $|\delta L z_1|$. The extra squared term in Theorem 812.1 controls this slope on unselected central clusters. Hence the low reference array has norm at most $O(e^{-d/4}(1+L^{-1})\sqrt{\Delta/d})=o(\sqrt\Delta)$, using $L=1024/d$. After summing within each entry the bounds give $\|D-D_J+H_R\|_2=o(\sqrt\Delta)$. The right Gram expansion from §808 and $\|D\|_2^2=O(\Delta)$ give the trace decomposition. The selected linear term has trace norm at most $(2+o(1))\sqrt\Delta$ by Schatten Hölder. $\square$

**Corollary 813.2 (Conditional coherence bound through the doublet).** Use the simple reference spectrum and the quantities $h,s_B,t_j$ of Theorem 809.1. In the setting of Theorem 813.1, suppose
$$
s_B\left(\frac{t_0}{q_0}+\frac{t_1}{q_1}\right)=o(\Delta),\qquad
\operatorname{rank}(A)h=o(e^{d/2}).
$$
Then $\limsup e^2/\Delta\le4$. In particular the coherence hypothesis holds for references block diagonal in the retained reference basis.

*Proof.* Take $R=e^{d/2}/2$ and $\tau=2h e^{|\delta|}/R$. Then $w_\tau\le \operatorname{rank}(A)\tau=o(1)$. For a high reference term in a row with $\lambda_a>\tau$, every cell $i=(k,j)$ of the group satisfies $\mu_b e^{f_i}>e^{-|\delta|}R\tau=2h$. Since $p_k\le1$, one has $\mu_b>2h q_j$. The four-cell estimate and conditional square-root leakage calculation of Theorem 809.1 therefore give
$$
\|L_\tau H_R\|_2^2
\le \frac{4s_B}{(1-2^{-1/2})^2}\left(\frac{t_0}{q_0}+\frac{t_1}{q_1}\right)
=o(\Delta).
$$
The remaining source rows contribute at most $\sqrt{w_\tau}\|H_R\|_2=o(\sqrt\Delta)$ after multiplication by $X$. Thus $\|XH_R\|_1=o(\sqrt\Delta)$, and the trace decomposition gives the result. $\square$

## 追加锚（本行以下为增补区）

## 814. Trace-class estimates at one-sided modular separation

Use the joint spectral coordinates of §§805 and 813, with $X=\sqrt A$ and $Y=\sqrt B$. The positive joint eigenvalues are $\lambda_a,\mu_b$, and $\beta_{ab}=\log\lambda_a-\log\mu_b$ when both are positive. For a finite matrix $H$ with rows in the joint source eigenbasis and columns in the joint reference eigenbasis, assume the columns of $H$ lie on the reference support. Assume, on its positive-source entries, that $H_{ab}\ne0$ implies $\beta_{ab}\le u$.

**Lemma 814.1 (One-sided frequency bound in trace norm).** For every projection $E$ commuting with $B$,
$$
\|XH E\|_1\le e^{u/2}\|H E\|_2
                 \bigl(\operatorname{Tr}BE\bigr)^{1/2}.
$$

*Proof.* Use the Cauchy characteristic function
$$
e^{-|s|/2}
=\frac1{2\pi}\int_{\mathbb R}\frac{e^{its}}{t^2+1/4}\,dt .
$$
The integral weight has mass one. On the two positive joint supports, multiplication of an entry by $e^{-|\beta_{ab}-u|/2}$ is therefore a probability average of the maps $M\mapsto e^{-itu}A^{it}M B^{-it}$. These maps are contractions for the trace norm, with powers taken on the corresponding supports.

Apply the average to $\Pi_A H E Y$, where $\Pi_A$ is the support projection of $A$. The support condition depends only on the pair of eigenvalues. Multiplication by $E$ preserves it because $E$ acts within reference eigenspaces. For every nonzero entry, $\beta_{ab}-u\le0$, so
$$
e^{u/2}\sqrt{\mu_b}\,e^{-|\beta_{ab}-u|/2}=\sqrt{\lambda_a}.
$$
The resulting matrix after the factor $e^{u/2}$ is $XHE$. Schatten Hölder bounds $\|\Pi_A H E Y\|_1$ by $\|HE\|_2(\operatorname{Tr}BE)^{1/2}$. $\square$

## 815. Ordinary Petz coefficient eight in two qubit collapse regimes

Consider a sequence of actual supported finite CPTP data in Stinespring partial-trace coordinates, with simple positive retained qubit marginals $P,Q$. Write their log odds as $a=\log(p_0/p)$ and $b=\log(q_0/q)$, with $p_0=1-p$, $q_0=1-q$. Put $g_0=\log(p_0/q_0)$. The frequencies of cells $00,11,10,01$ are respectively $g_0,g_0+b-a,g_0-a,g_0+b$. Assume $0<\Delta\to0$, and one of the following conditions.

- $a,b\to\infty$ and $b-a\to0$. Group $00,11$ at representative $g_0$ and use the other two cells as singletons.
- $a,b,a-b\to\infty$. Treat the four cells as singletons.

In both cases the minimum representative spacing $d$ tends to infinity. Let $D_J$ be the matrix of selected grouped discrepancies, defined as in §813 with nearest representative selection and an empty selection at a zero joint eigenvalue. For each cluster $C$ put $H_C$ equal to its actual reference amplitude at entries unselected for $C$ where $\mu_b e^{g_C}>\lambda_a$, and zero elsewhere. Let $H_+$ be the term for singleton $01$. Put $S=P^{1/2}Q^{-1/2}Y$ and $e=\|A-S^*S\|_1$.

**Theorem 815.1 (Single surviving reference contribution).** Under either condition,
$$
\begin{aligned}
\|D_J\|_2^2+\|H_+\|_2^2&\le(1+o(1))\Delta,\\
\bigl\|A-S^*S-(XD_J+D_J^*X-XH_+-H_+^*X)\bigr\|_1
&=o(\sqrt\Delta),\\
\limsup\frac{e^2}{\Delta}&\le8 .
\end{aligned}
$$
These limits are uniform in the environment dimension and require neither source-rank control nor reference block diagonality.

*Proof.* In the merging case use §813 with $R=1$. The squared norm of the grouped discrepancy array is at most $(1+o(1))\Delta$ by Proposition 812.2, and the discarded source array has norm $o(\sqrt\Delta)$ by Theorem 812.1. In the separated case the same two array bounds follow from §§805 and 807, and the expansion in §808 applies at $R=1$. In both cases the array entries selected for $D_J$ and those masked for $H_+$ are disjoint. The latter equal the masked source entries minus the masked discrepancy entries. Since $H_+$ is a singleton, its Hilbert–Schmidt norm is the norm of this array. Taking the Euclidean norm of the direct sum and using the discarded source bound proves the first estimate.

Every $H_C$ has Hilbert–Schmidt norm $O(\sqrt\Delta)$ by the same array bounds and the bounded number of cells. At a nonzero positive-source entry of $H_C$, $\beta_{ab}<g_C$, and unselectedness gives $\beta_{ab}\le g_C-d/2$. Lemma 814.1 gives
$$
\|XH_C\|_1\le e^{g_C/2-d/4}\|H_C\|_2 .
$$
In the merging case $g_C\le g_0$ for the central and lower clusters. In the second case $b-a<0$ eventually and all representatives other than $g_0+b$ are at most $g_0$. In both cases $g_0\to0$. Thus all terms other than $H_+$ contribute $o(\sqrt\Delta)$ to the Hermitian reference sum in the respective trace expansion. This proves the second estimate. Finally
$$
e/2\le \|D_J\|_2+\|H_+\|_2+o(\sqrt\Delta)
\le(\sqrt2+o(1))\sqrt\Delta
$$
by Schatten Hölder and the first estimate. $\square$

**Corollary 815.2 (Necessary upper-cell mass at score six).** If $\liminf e^2/\Delta\ge6$ under the conditions of Theorem 815.1, then
$$
\liminf\frac{\|H_+\|_2^2}{\Delta}\ge\frac{2-\sqrt3}{4}.
$$
If $e^2/\Delta\to8$, the normalized squared norms of $D_J$ and $H_+$ each converge to $1/2$.

*Proof.* Pass to a subsequence on which $\|H_+\|_2/\sqrt\Delta$ converges to $v\in[0,1]$. Theorem 815.1 gives the upper score bound $4(\sqrt{1-v^2}+v)^2$ along this subsequence. For it to be at least six, one must have $v^2(1-v^2)\ge1/16$, giving the stated lower endpoint. At score eight, equality in the two-term Cauchy–Schwarz estimate forces both normalized squared norms to converge to $1/2$. $\square$

## 816. Reference spectral concentration at the upper cell

**Theorem 816.1 (A source-rank-free coefficient-four sector).** Use the conditions of Theorem 815.1, and let $Q_1$ be the rare retained reference projection. Suppose there are projections $E$ commuting with $B$ such that
$$
\frac{\operatorname{Tr}BE}{q}e^{-b/2}\longrightarrow0,
\qquad
\frac{\operatorname{Tr}[Q_1 B(I-E)]}{q}=o(\Delta).
$$
Then $\limsup e^2/\Delta\le4$. In particular this holds for every reference that commutes with the lifted $Q_1$, by taking $E=Q_1$. In that case $\operatorname{Tr}(BQ_1)=q$ by partial trace and the complementary rare-reference mass is zero. The source rank and environment dimension may grow arbitrarily.

*Proof.* Choose the joint reference eigenbasis to diagonalize $E$ as well. In both cases of Theorem 815.1 the immediate predecessor of $g_0+b$ is $g_0$. On the positive-source entries of $H_+$, the native frequency lies below the upper representative and the upper representative was unselected. It therefore lies at or below the midpoint $g_0+b/2$. Lemma 814.1 with this bound gives
$$
\|XH_+E\|_1
\le \left(p_0e^{-b/2}\frac{\operatorname{Tr}BE}{q}\right)^{1/2}
       \|H_+E\|_2
=o(\sqrt\Delta),
$$
since $e^{g_0+b}=p_0/q$. The unmasked reference amplitude of the upper cell is $\sqrt{p_0/q}\,P_0Q_1Y$. The entrywise mask only deletes terms in its Hilbert–Schmidt norm, so
$$
\|H_+(I-E)\|_2^2
\le\frac{p_0}{q}\|P_0Q_1Y(I-E)\|_2^2
\le\frac{p_0}{q}\operatorname{Tr}[Q_1 B(I-E)]
=o(\Delta).
$$
It follows that $\|XH_+\|_1=o(\sqrt\Delta)$, and Theorem 815.1 bounds the selected contribution by $(2+o(1))\sqrt\Delta$ in trace norm. $\square$

## 追加锚（本行以下为增补区）

## 817. The Hardy remainder on the selected central group

Use the two qubit collapse regimes of Theorem 815.1. Let $\mathcal L$ be the original logistic comparison energy, put $\mathcal R=\Delta-\mathcal L$, and set
$$
\kappa_-(t)=2\pi\operatorname{csch}^2(2\pi t),\qquad
\kappa_0(t)=2\pi\operatorname{sech}^2(2\pi t).
$$
Use the selected and high-amplification arrays of §815. Let $D_{J,0}$ be the part of the selected discrepancy corresponding to representative $g_0$. In the separated case this is the cell $00$. In the merging case it is the sum of cells $00,11$.

**Lemma 817.1 (Selected central boundary functions).** On a positive joint eigenpair selecting $g_0$, put $x=\beta_{ab}-g_0$, $A_i=\sqrt{\lambda_a}z_i(a,b)$, and $A_C=\sum_{i\in C}A_i$. Use
$$
F_-(t)=A_C e^{itx}-\sum_{i\in C} A_i e^{it(f_i-g_0)},\qquad
F_0(t)=A_C e^{itx}-\sum_{i\in C} A_i e^{(f_i-g_0-x)/4}e^{it(f_i-g_0)}.
$$
For every fixed $\epsilon>0$,
$$
\sum_{a,b:\,J=\{g_0\}}
\left[\int_{|t|\ge\epsilon}\kappa_-(t)|F_-(t)|^2dt+
\int_{\mathbb R}\kappa_0(t)|F_0(t)|^2dt\right]
\le\mathcal R+o(\Delta).
$$
The error may depend on $\epsilon$. The lower integral alone satisfies the same bound on any fixed finite collection of compact intervals away from zero.

*Proof.* In the exact Hardy identity (93.5) the two nonnegative contributions with weights $\kappa_-,\kappa_0$ are applied to $f(it)$ and $f(1/4+it)$, where $f(z)=X-A^{1/2-z}P^zQ^{-z}B^z$. For a faithful datum, multiplication on the left by $A^{it}$ and on the right by $B^{-it}$ turns the $(a,b)$ entries into
$$
\sqrt{\lambda_a}\langle u_a,v_b\rangle e^{it\beta_{ab}}
-\sum_i A_i e^{\theta(f_i-\beta_{ab})}e^{itf_i},
\qquad \theta\in\{0,1/4\}.
$$
The retained $P,Q$ operators are lifted throughout. For supported data with singular joint states, mix both states with the normalized joint identity and keep their eigenbases. The entropies converge and the logistic comparison converges by the norm-one amplitude bound from §807. Restrict the nonnegative Hardy integrals to the original positive joint eigenpairs. Their entries converge pointwise and Fatou gives the required inequality for those entries before discarding any cell. In particular neither a log of zero nor a bound on the approximants' frequency gaps is needed.

On rows selecting the central cluster all outside cells are singletons. Their source array has norm $o(\sqrt\Delta)$ by Theorem 805.1 in the separated case and Theorem 812.1 in the merging case. Each corresponding reference array has norm $O(\sqrt\Delta)$, since the singleton discrepancies obey the grouped logistic bounds in §815 and a reference coefficient equals its source coefficient minus its discrepancy. For the quarter-boundary terms, the squared norm of the tilted outside array is at most the product of the source and reference array norms. This follows from $|A_i e^{(f_i-\beta_{ab})/4}|^2=|A_i||B_i|$. The tilted outside norm is therefore $o(\sqrt\Delta)$. The difference between the full native coefficient and $A_C$ is the sum of the outside source coefficients. Dropping the outside terms thus changes the joint weighted $L^2$ norm by $o(\sqrt\Delta)$, using integrability of $\kappa_-$ away from zero and of $\kappa_0$ on the full line. Demodulate by $g_0$ to obtain the stated functions. Since $0\le\mathcal R\le\Delta$, squaring the norm bound gives the result. $\square$

## 818. Coefficient six for one-sided separated log odds

**Theorem 818.1 (Separated asymptotic coefficient six).** For every sequence of supported qubit-retained data as in the separated case of Theorem 815.1, namely $a,b,a-b\to\infty$ and $0<\Delta\to0$,
$$
\limsup\frac{e^2}{\Delta}\le6.
$$
The bound is uniform over varying finite environment dimensions, source ranks, complex coherences and joint spectral floors.

*Proof.* The selected central coefficient is $D_{J,0}=A_0(1-r)$ with $r=e^{-x/2}$. Its two scalar Hardy energies at unit amplitude add up to
$$
\Phi(x)=\int \kappa_-(t)|e^{itx}-1|^2dt+
             \int \kappa_0(t)|e^{itx}-e^{-x/4}|^2dt
       =x-2+2e^{-x/2}.
$$
Indeed the first integral is $x\coth(x/4)-4$, by expanding $\operatorname{csch}^2$ on the positive half-line and using the partial fraction expansion of $\coth$. The Fourier transform of the second weight is $(x/2)/\sinh(x/4)$, from the substitution $y=\exp(4\pi t)$ and the beta integral, and the weight has mass two. The sum simplifies by $\cosh(x/4)-e^{-x/4}=\sinh(x/4)$. At zero use continuity.

For $r>0$,
$$
\Phi(x)=2(r-1-\log r)
=2(r-1)^2\int_0^1\frac{s}{1+s(r-1)}ds
\ge\frac{3(r-1)^2}{1+2r}
\ge\frac{3(r-1)^2}{2+r^2}.
$$
The first inequality uses Jensen with density $2s$, whose mean is $2/3$. The second uses $2+r^2-(1+2r)=(r-1)^2$.

The same lower bound with an extra factor $1-\eta$ holds for the sum with the lower integral truncated to $|t|\ge\epsilon$, for any $0<\eta<1$ and sufficiently small fixed $\epsilon>0$. To verify this uniformly, choose $h>0$ so small that $h\kappa_-(2h)>3$. On $[h,2h]$, for $|x|\ge4/h$, direct integration gives $\int_h^{2h}|e^{itx}-1|^2dt\ge h$. This window alone bounds the right-hand side since $3(r-1)^2/(2+r^2)\le3$. On the remaining compact interval the deleted contribution is at most $C\epsilon x^2$, using $|e^{itx}-1|\le |tx|$. The ratio of $3(r-1)^2/(2+r^2)$ to $x^2$ extends continuously with a positive value at zero and has a positive minimum on the compact interval. Choose $\epsilon\le h$ to obtain the desired relative inequality.

Lemma 817.1 and then $\eta\downarrow0$ give the asymptotic estimate
$$
\sum_{J=\{g_0\}}\frac{3|D_{J,0}(a,b)|^2}{2+r^2}
\le\mathcal R+o(\Delta).
$$
Here the assertion means that the limsup of the difference divided by $\Delta$ is at most zero. By trace duality and weighted Cauchy–Schwarz, for any matrix contraction $W$ the pairing with $XD_{J,0}$ is bounded by the square root of this sum times
$$
\left(\sum_{a,b}|W_{ab}|^2\frac{2\lambda_a+e^{g_0}\mu_b}{3}\right)^{1/2}
\le\left(\frac{2+e^{g_0}}{3}\right)^{1/2}.
$$
The row and column square sums of a contraction are at most one. As $g_0\to0$ this gives $\|XD_{J,0}\|_1^2\le\mathcal R+o(\Delta)$.

The selected cells below $g_0$ each have a successor with midpoint tending to $-\infty$. Nearest-representative selection bounds $\beta_{ab}$ above by that midpoint, so Lemma 814.1 makes their source-weighted trace contributions $o(\sqrt\Delta)$. Let $G=D_{J,+}-H_+$ where $D_{J,+}$ is the selected upper-cell discrepancy. Their spectral masks are disjoint. The array energy argument of §815, keeping the logistic energy, gives
$$
\|G\|_2^2+\|D_{J,0}\|_2^2\le\mathcal L+o(\Delta).
$$
Indeed the logistic Gram differs from the identity by $o(1)$, and replacing the masked upper discrepancy by the masked upper reference amplitude changes the array by the discarded source amplitude of norm $o(\sqrt\Delta)$. With $v=\|XD_{J,0}\|_1$ and $w=\|G\|_2$, Hölder gives $w^2+2v^2\le\Delta+o(\Delta)$. The actual trace expansion of Theorem 815.1 gives $e/2\le w+v+o(\sqrt\Delta)$. The two-term inequality $(w+v)^2\le(3/2)(w^2+2v^2)$ proves the theorem. $\square$

## 819. An explicit strict gap for the merging regime

**Lemma 819.1 (Uniform central evaluation).** Put $M=1024$, $h=1/(10000M)$ and
$$
K=\max\left(\sqrt{864000\cdot32\pi e}\,h^{-3/2},
              2\sqrt{128}\,\kappa_-(2)^{-1/2}\right),
\qquad I=[h,2h]\cup[1,2].
$$
For $|\delta|\le1/100$, every real $x$, and complex $U,V$, let $F(t)=U(e^{itx}-1)-V(e^{it\delta}-1)$. Then
$$
\frac{|F(-i/2)|}{1+e^{x/2}}\le K
\left(\int_I\kappa_-(t)|F(t)|^2dt\right)^{1/2}.
$$

*Proof.* For $|x|\le M$, rescale $t=hs$ and use the three Newton divided differences of $e^{i\theta s}$ at the node list $(0,h\delta,hx)$, indexed by order $j=0,1,2$. The original exponentials lie in their span, also when some nodes coincide, by the Newton formula. On $[1,2]$ the corresponding zero-node functions are $1,is,-s^2/2$. Their Gram has determinant $1/8640$ and trace less than $5$, so its smallest eigenvalue is at least $1/216000$. The simplex formula for each divided difference bounds its difference from the zero-node value by $2^{j+1}Mh/j!$ pointwise for $j=1,2$, and the order-zero difference vanishes. The norm of the perturbation of the synthesis map is at most $8Mh$. Thus its squared smallest singular value is at least $1/864000$.

At $s=-i/(2h)$ the same simplex formula bounds the order-$j$ evaluation divided by $1+e^{x/2}$ by $e^{1/2}(2h)^{-j}/j!$. The Euclidean norm of these three evaluations is at most $e^{1/2}h^{-2}$. Also $\kappa_-(2h)\ge1/(32\pi h^2)$ by $\sinh(4\pi h)\le 8\pi h$. Combining these facts with the Gram bound and the time rescaling proves the first constant in $K$.

For $|x|\ge M$, use $1,(e^{it\delta}-1)/\delta,e^{itx}$ on $[1,2]$, taking the divided difference at zero by continuity. The two central functions have Gram at least $I/64$ by the calculation in §812.1 and the two mixed terms have magnitudes at most $2/M$ and $4/M$ by integration by parts. Their full Gram is at least $I/128$. In these coordinates the coefficients of $F$ are $(-U,-\delta V,U)$. The normalized evaluation is at most $|U|+|\delta V|$, using $|e^{\delta/2}-1|\le|\delta|$ and $|e^{x/2}-1|\le1+e^{x/2}$. This proves the second constant. $\square$

**Theorem 819.2 (Merging asymptotic gap).** In the merging case of Theorem 815.1,
$$
\limsup\frac{e^2}{\Delta}
\le 8-\frac{4}{1+4K^2},
$$
with the explicit $K$ of Lemma 819.1.

*Proof.* The selected central group satisfies $D_{J,0}=e^{-x/2}F_-(-i/2)$ by direct substitution, using $U=A_C$ and $V=A_1$ in the lemma. Define $C$ entrywise on the selected central mask by $C=D_{J,0}/(1+e^{-x/2})$, and zero elsewhere. Lemmas 817.1 and 819.1 give $\|C\|_2^2\le K^2(\mathcal R+o(\Delta))$. The entrywise relation $X D_{J,0}=X C+e^{g_0/2}C Y$ therefore gives
$$
\|X D_{J,0}\|_1^2\le (4K^2+o(1))\mathcal R+o(\Delta)
$$
by Schatten Hölder and $g_0\to0$. The selected lowest cluster contributes $o(\sqrt\Delta)$ in trace norm by the midpoint bound and Lemma 814.1. Proposition 812.2 bounds the squared grouped discrepancy array by $(1+o(1))\mathcal L$, so the same disjoint-array argument as in Theorem 818.1 gives $\|G\|_2^2+\|D_{J,0}\|_2^2\le\mathcal L+o(\Delta)$ for $G=D_{J,+}-H_+$. Put $v=\|X D_{J,0}\|_1$ and $w=\|G\|_2$. Then $w^2+(1+1/(4K^2))v^2\le\Delta+o(\Delta)$. The trace expansion and weighted Cauchy–Schwarz yield the asserted coefficient. $\square$

## 追加锚（本行以下为增补区）

## 820. Resolvent representation of the selected Hardy energy

Use the two scalar functions $F_-,F_0$ of Lemma 817.1 on the selected central pair. Put $x_i=\beta_{ab}-f_i$, $r_i=e^{-x_i/2}$ and $D_i=A_i(1-r_i)$ for the two central cells $i=0,1$. Let $\mathcal E$ denote the sum of the full lower and quarter Hardy integrals for this pair.

**Lemma 820.1 (Resolvent Gram identity).** One has
$$
\mathcal E=\int_0^\infty \frac{2t}{1+t}
              \left|\sum_{i=0}^1\frac{D_i}{r_i+t}\right|^2dt .
$$

*Proof.* The real lower Gram entry for source coefficients $A_i,A_j$ is $[I_-(x_i)+I_-(x_j)-I_-(x_i-x_j)]/2$, where $I_-(x)=x\coth(x/4)-4$ as in §818. It follows by expanding the real pairing of two differences of exponentials. The quarter Gram entry is
$$
2-e^{-x_i/4}k_0(x_i)-e^{-x_j/4}k_0(x_j)
  +e^{-(x_i+x_j)/4}k_0(x_i-x_j),
\qquad k_0(x)=\frac{x/2}{\sinh(x/4)} .
$$
Both Gram matrices are real by the even weights. Adding the entries and using $\cosh y-e^{-y}=\sinh y$ gives
$$
-\log(r_i r_j)-(r_i+r_j-2r_i r_j)\frac{\log r_j-\log r_i}{r_j-r_i}.
$$
Use the reciprocal integrals for the logarithms. The combined integrand is
$$
\frac{2(t+r_i r_j)}{(r_i+t)(r_j+t)}-\frac2{1+t}
=\frac{2t(1-r_i)(1-r_j)}{(1+t)(r_i+t)(r_j+t)}.
$$
Continuity covers coincident positive $r_i,r_j$, including one or both equal to one. Summing against the two actual source coefficients proves the identity. $\square$

## 821. The merging coefficient with the logistic slope retained

Put $r=r_0$, $u=r_1/r=e^{\delta/2}$, $D_C=D_0+D_1$ and $c=(1-u)D_1$ on each central selected pair. Substituting $t=rs$ in Lemma 820.1 gives
$$
\mathcal E=\int w_r(s)\left|D_C+\frac{c}{u+s}\right|^2d\nu(s),
\qquad
d\nu(s)=\frac{2s}{(1+s)^3}ds,\quad w_r(s)=\frac{1+s}{1+rs}.
$$

**Lemma 821.1 (A two-term central bound).** As $u\to1$, uniformly for $r$ on any compact subinterval of $(0,\infty)$,
$$
\frac{|D_C|^2}{(73+32r^2)/105}
\le\left(\frac97+o(1)\right)\left(\mathcal E+\frac{|c|^2}{3}\right).
$$
The bound includes $u=1$ with $c=0$.

*Proof.* Write $v=(1+s)^{-1}$, which has density $2(1-v)$ on $[0,1]$ under $\nu$. Set $\phi_u(s)=1-\frac{2}{3}(u+s)^{-1}$ and $\ell_u=-3\int \phi_u(s)/(u+s)\,d\nu(s)$. Then the linear functional given by integration against $\phi_u$ and the scalar coefficient $\ell_u/3$ cancels the coefficient $c$:
$$
\int \phi_u\left(D_C+\frac{c}{u+s}\right)d\nu+\frac{\ell_u c}3
=D_C\int\phi_u d\nu .
$$
Cauchy–Schwarz controls its squared modulus by $(\mathcal E+|c|^2/3)(\int\phi_u^2/w_r\,d\nu+\ell_u^2/3)$. At $u=1$, $\int\phi_1\,d\nu=7/9$ and $\ell_1=-2/3$. The moments of $v$ give
$$
\int \phi_1^2\,d\nu=17/27,\qquad
\int(1-v)\phi_1^2\,d\nu=64/135,qquad
\int\phi_1^2/w_r\,d\nu+\ell_1^2/3=(41+64r)/135.
$$
Since $73+32r^2-(41+64r)=32(r-1)^2$, division gives the claimed factor. The bounded functions of $s$ in these integrals converge uniformly for $u$ near one, and $1/w_r=1+(r-1)(1-v)$ is uniformly bounded on the specified compact ranges. Thus the bound holds uniformly with the stated error. $\square$

**Theorem 821.2 (Merging asymptotic coefficient twenty-five quarters).** In the merging case of Theorem 815.1 one has
$$
\limsup\frac{e^2}{\Delta}\le\frac{25}{4}.
$$
The environment dimension and source rank may vary arbitrarily.

*Proof.* Retain the slope in the four-coordinate scalar Gram limit from Proposition 812.2. In the order of the central sum, central divided difference and two singletons the Gram tends in operator norm to $\operatorname{diag}(1,1/12,1,1)$. Thus the coefficient on $\delta D_1$ in the energy bound is $1/12-o(1)$. Put $G=D_{J,+}-H_+$ as in §819. The same disjoint-array comparison as there, with $D_{1,J,0}$ denoting $D_1$ restricted to selected central pairs, gives
$$
\|G\|_2^2+\|D_{J,0}\|_2^2+\tfrac1{12}\|\delta D_{1,J,0}\|_2^2
\le\mathcal L+o(\Delta).
$$
The full slope array and the grouped array have squared norms $O(\Delta)$. The replacement in the upper cell affects only its discarded source array, of norm $o(\sqrt\Delta)$. In particular the retained slope cost stays disjoint from that replacement. Since $(1-u)/\delta\to-1/2$, on central selected pairs $\sum |c|^2/3=\|\delta D_{1,J,0}\|_2^2/12+o(\Delta)$, with both sides zero for exact coalescence.

First restrict the central selected pairs to $|x|=|\beta-g_0|\le T$ for fixed $T$. For this compact interval the full lower energy of each $F_-$ is at most $(1+o_{\epsilon\downarrow0}(1))$ times its integral on $|t|\ge\epsilon$, uniformly in $x,\delta$ and the two coefficients. In fact on a fixed short positive window the three Newton divided differences used in Lemma 819.1 give a uniform bound on the coefficient vector by the window norm. Use a window as in that lemma with $M$ replaced by $\max(1024,T)$. Its bounded basis derivatives on a neighborhood of zero and $F_-(0)=0$ give $|F_-(t)|\le C_T|t|$ times the coefficient norm there. Since $\kappa_-(t)t^2$ is bounded, the deleted lower energy is at most $C'_T\epsilon$ times the window energy. This argument includes repeated nodes. Lemma 817.1 therefore bounds the sum of the full Hardy energies over the compact pairs by $(1+o_{\epsilon\downarrow0}(1))(\mathcal R+o(\Delta))$, with $\epsilon$ fixed for the sequence limit.

Apply Lemma 821.1 on this compact set. In the trace dual pairing with $XD_{J,0}$ the complementary weight is $(73\lambda_a+32e^{g_0}\mu_b)/105$. The squared row and column sums of a contraction are at most one, so the sum with that weight is at most $(73+32e^{g_0})/105=1+o(1)$. On the compact pairs this gives the trace bound squared by $(9/7+o(1))$ times the sum of the full Hardy energies and $|c|^2/3$.

It remains to remove the compact restriction. On $x<-T$, Lemma 814.1 with $\beta\le g_0-T$ bounds the trace contribution by $O(e^{-T/2})\sqrt\Delta$, using the grouped norm bound. On $x>T$ choose an arbitrarily short fixed $h>0$ and $T=1024/h$. On $[h,2h]$ the Gram of $1,(e^{it\delta}-1)/(h\delta),e^{itx}$ after rescaling has lower bound $I/128$ by the integration-by-parts estimate of Lemma 819.1. In these coordinates the entries of $F_-$ have coefficients $(-A_C,-h\delta A_1,A_C)$. The minimum of $\kappa_-$ on the window is bounded below by a positive universal constant times $h^{-2}$ for small $h$. Consequently
$$
\sum_{x>T}\bigl(|A_C|^2+h^2|\delta A_1|^2\bigr)
=O(h)(\mathcal R+o(\Delta))
$$
by Lemma 817.1, with $h$ fixed. The actual central discrepancy satisfies $|D_C|\le|A_C|+e^{-x/2}|\delta A_1|$ for $x>0$ and $\delta$ sufficiently small. Its trace contribution is thus bounded by $O(\sqrt h+e^{-T/2}/\sqrt h)\sqrt\Delta$ by Hölder. Take the sequence limit first, then $\epsilon\downarrow0$ for the fixed compact set, and finally $h\downarrow0$. Writing $v=\|XD_{J,0}\|_1$ gives
$$
\tfrac79v^2\le\mathcal R+\tfrac1{12}\|\delta D_{1,J,0}\|_2^2+o(\Delta).
$$
The order of limits is valid because the trace norms and energies involved are $O(\sqrt\Delta)$ and $O(\Delta)$ uniformly. Since $v\le\|D_{J,0}\|_2$, the shared array budget gives $\|G\|_2^2+(16/9)v^2\le\Delta+o(\Delta)$. The selected lowest cluster is negligible in trace norm by the midpoint bound and Lemma 814.1. The trace expansion of §815 and weighted Cauchy–Schwarz give $4(1+9/16)=25/4$. $\square$

**Corollary 821.3 (Coefficient six at vanishing central slope).** In Theorem 821.2, if $\|\delta D_{1,J,0}\|_2=o(\sqrt\Delta)$, then $\limsup e^2/\Delta\le6$. This includes exact coalescence and the sufficient condition $\delta^2 p=o(\Delta)$.

*Proof.* On a fixed compact $x$ range the resolvent formula and the triangle inequality show that removing $c/(u+s)$ changes the energy norm by $o(\sqrt\Delta)$ in the sum over these pairs. Indeed $u$ stays close to one, the integral of $w_r/(u+s)^2$ is uniformly bounded there, and $\sum |c|^2=o(\Delta)$. The singleton resolvent energy for coefficient $D_C$ at $r$ is $|D_C|^2\,2(r-1-\log r)/(r-1)^2$ with its continuous value at one. The Jensen estimate of Theorem 818.1 and trace duality with weight $(2\lambda_a+e^{g_0}\mu_b)/3$ now give $v^2\le\mathcal R+o(\Delta)$, applying the same truncation and trace-tail arguments as in Theorem 821.2. Combining with the array budget gives coefficient six. Finally $\|D_1\|_2\le2\sqrt p$ by the two physical cell masses of §811.2, so the stated population condition suffices. $\square$

## 追加锚（本行以下为增补区）

## 822. The opposite separated collapse

Let $A,B$ be supported finite joint states as in §805 with simple positive qubit marginals $P,Q$. Use the notation of §815 and assume $a,b,b-a\to+\infty$ and $0<\Delta\to0$. The frequencies $f_{10},f_{00},f_{11},f_{01}$ are strictly ordered for all sufficiently late data, with minimum spacing $d=\min(a,b-a)\to\infty$. Use nearest-frequency selection, empty on zero joint eigenvalues. Let $D_i$ be the full discrepancy of cell $i$, $D_{J,i}$ its selected matrix, and $H_i$ its unselected reference amplitude on entries with $\mu_b e^{f_i}>\lambda_a$, as in §808 with $R=1$. Set $X=\sqrt A$ and $Y=\sqrt B$.

**Lemma 822.1 (Trace estimate with a retained projection on the right).** Let $H$ be a mixed joint-spectral matrix supported on the positive reference columns. Suppose every nonzero entry on a positive source row satisfies $\beta_{ab}\le u$. For any orthogonal projection $T$ on the joint space,
$$
\|XHT\|_1\le e^{u/2}\|H\|_2\sqrt{\operatorname{Tr}(BT)}.
$$

*Proof.* For a contraction $W$, write the trace pairing as $\langle WT,XH\rangle_2$. By Cauchy–Schwarz its modulus is at most $\|H\|_2$ times the square root of the sum of $\lambda_a|\langle u_a,WTv_b\rangle|^2$ over the nonzero entries of $XH$. Use $\lambda_a\le e^u\mu_b$ on these entries. Summing over all source rows bounds the latter sum by $e^u\sum_b\mu_b\|WTv_b\|^2\le e^u\operatorname{Tr}(BT)$. Take the supremum over $W$. $\square$

**Theorem 822.2 (Coefficient six in the opposite separated collapse).** Under the conditions of this section the trace error $e=\|A-YQ^{-1/2}PQ^{-1/2}Y\|_1$ of the ordinary Petz return satisfies $\limsup e^2/\Delta\le6$. The source rank, joint spectral floors, coherence and environment dimension may vary arbitrarily.

*Proof.* §§805 and 807 give a discarded source norm $o(\sqrt\Delta)$ and a full discrepancy array budget $\sum_i\|D_i\|_2^2\le\mathcal L+o(\Delta)$. In Hilbert–Schmidt norm, $D_i=D_{J,i}-H_i+o(\sqrt\Delta)$ for each cell. The difference consists of the unselected source amplitude minus the unselected reference amplitude where the latter has squared entry at most the former's squared entry. In particular $\|H_i\|_2=O(\sqrt\Delta)$. Set $G=D_{J,01}-H_{01}$. By §808 the Hermitian linear residual consists of the four terms $X(D_{J,i}-H_i)$ and their adjoints, up to $o(\sqrt\Delta)$ in trace norm.

The $10$ cell has negligible trace contribution. On positive source rows the $H_{10}$ mask can only occur at $\beta_{ab}\le f_{10}-d/2$. Selection of $10$ gives $\beta_{ab}\le g_0-a/2$. Both bounds tend to $-\infty$, so Lemma 822.1 with $T=I$ applies to both terms. The same estimate applies to $H_{00}$, whose frequency bound is $g_0-d/2$.

Next, $\|XD_{J,00}Q_1\|_1=o(\sqrt\Delta)$. Fix small $h>0$ and split the selected entries at $\beta_{ab}=g_0+4/h$. On the lower part Lemma 822.1 gives $O_h(\sqrt{q\Delta})$. On the upper part, $x=\beta_{ab}-g_0>4/h$ implies $\int_h^{2h}|e^{itx}-1|^2dt\ge h$ by direct integration. The proof of Lemma 817.1 applies to this singleton in the present four-frequency geometry. With $\kappa_-(2h)\ge c/h^2$ for a universal $c>0$ and sufficiently small $h$, it gives
$$
\sum_{\substack{J=\{00\}\\x>4/h}} |A_{00}(a,b)|^2\le C h(\mathcal R+o(\Delta)).
$$
Here $A_i(a,b)=\sqrt{\lambda_a}z_i(a,b)$ and the error is for fixed $h$. Since $|D_{00}|\le |A_{00}|$ on this upper part, Schatten Hölder gives a trace bound $O(\sqrt h)\sqrt\Delta+o(\sqrt\Delta)$. Take the sequence limit and then $h\downarrow0$. Thus the surviving $00$ term can be replaced by $XD_{J,00}Q_0$.

For $11$, reunite the selected and amplified parts into $D_{11}$ using the Hilbert–Schmidt approximation. The physical identity $D_{11}=XP_1Q_1-\sqrt{p/q}\,P_1Q_1Y$ implies that $D_{11}Q_0$ is in the lifted $P_1$ range. Therefore $\|XD_{11}Q_0\|_1\le\|XP_1\|_2\|D_{11}Q_0\|_2=O(\sqrt{p\Delta})$. For the remaining right projection, Lemma 822.1 with $T=Q_1$ and $u=f_{11}-d/2$ gives
$$
\|XH_{11}Q_1\|_1\le e^{-d/4}\sqrt p\,\|H_{11}\|_2=o(\sqrt\Delta),
$$
using $e^{f_{11}}\operatorname{Tr}(BQ_1)=p$. Consequently the surviving $11$ term can be replaced by $XD_{J,11}Q_1$.

Write $C=D_{J,00}Q_0+D_{J,11}Q_1$ and $v=\|XC\|_1$. On selected positive joint pairs let $r_i=e^{(f_i-\beta_{ab})/2}$. The uniform truncated singleton estimate of Theorem 818.1 gives
$$
\sum_{i\in\{00,11\}}\sum_{J=\{i\}}\frac{3|D_{J,i}(a,b)|^2}{2+r_i^2}\le \mathcal R+o(\Delta).
$$
To obtain this simultaneous bound, restrict the nonnegative Hardy integrals to the union of the two disjoint selected sets and truncate the lower boundary at $|t|\ge\epsilon$. On each set the other singleton source arrays together have norm $o(\sqrt\Delta)$ by §805, and their reference arrays have norm $O(\sqrt\Delta)$ by the logistic bound. For each other cell the squared norm of the tilted quarter array is bounded by the product of its source and reference norms by entrywise Cauchy–Schwarz. The unselected terms and their contribution to the native coefficient thus introduce $o(\sqrt\Delta)$ of error in weighted norm for fixed $\epsilon$, as in Lemma 817.1. The demodulated singleton functions are $A_i(e^{itx}-1)$ and $A_i(e^{itx}-e^{-x/4})$ where $x=\beta_{ab}-f_i$. Apply the scalar lower bound and its uniform truncation in Theorem 818.1 to each $x$. Take the sequence limit and then let the relative truncation error tend to zero.

For any contraction $W$, pair $XD_{J,00}$ with $WQ_0$ and $XD_{J,11}$ with $WQ_1$. Weighted Cauchy–Schwarz bounds the squared trace pairing by the preceding Hardy sum times
$$
\sum_{j=0}^1\sum_{J=\{jj\}}
|\langle u_a,WQ_jv_b\rangle|^2\,
\frac{2\lambda_a+e^{f_{jj}}\mu_b}{3}.
$$
For the source weight, summing on all reference columns gives $\|Q_jW^*u_a\|^2$ and the sum over $j$ is at most one. For the reference weight, summing on all source rows gives $\|WQ_jv_b\|^2\le\|Q_jv_b\|^2$. The factor is therefore at most $(2\operatorname{Tr}A+e^{f_{00}}q_0+e^{f_{11}}q)/3=1$. It follows that $v^2\le\mathcal R+o(\Delta)$.

The selected and amplified $01$ arrays have disjoint support. Replacing the amplified reference array by the negative of its masked discrepancy changes it by the discarded source amplitude, of norm $o(\sqrt\Delta)$. The full Euclidean array budget therefore gives
$$
\|G\|_2^2+\|D_{J,00}\|_2^2+\|D_{J,11}\|_2^2\le\mathcal L+o(\Delta).
$$
The two summands of $C$ have orthogonal right projections, so $v^2\le\|C\|_2^2\le\|D_{J,00}\|_2^2+\|D_{J,11}\|_2^2$. For $w=\|G\|_2$ we obtain $w^2+2v^2\le\Delta+o(\Delta)$. The trace residual gives $e/2\le w+v+o(\sqrt\Delta)$, and $(w+v)^2\le(3/2)(w^2+2v^2)$ proves the claim. $\square$

Together with Theorem 818.1 this covers both signs of an unbounded log-odds difference when both log odds diverge and the true loss tends to zero. Lemma 822.1 lets the Hardy trace dual use the physical qubit marginals for coherent joint reference states.

## 追加锚（本行以下为增补区）
