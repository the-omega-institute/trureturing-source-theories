# Exceptional Cayley gap histograms and total variation on the reduced ternary orbit

> This volume is a reference input under the generic-v1 atomizer, not a replacement for Lean truth or the frozen ledger. Once published it is append-only: later corrections and extensions are new numbered sections after the final append anchor. Existing atom bytes are not rewritten.

## 1. Scope, provenance and status

This is a mathematical continuation of Wenlin Zhang's exceptional three-adic Cayley construction, as recorded in [ExceptionalCayley](https://github.com/the-omega-institute/trureturing/blob/306dd86e0b881625c52b583fc6afe581bdde4c8d/Blueprint/D5/S3/Arith/CyclotomicFields/ExceptionalCayley.md). In that source the primitive-fibre result was restricted to valuation one (or precision two), while the global deep histogram and the deep equality needed for the $2/3$ total-variation comparison were explicitly left open. Here we solve these questions for the literal reduced scalar orbit. We do not identify a physical marked-anchor or grouping with this algebraic model.

The starting raw cube threshold and primitive centre isometry belong to the earlier source. The extension below was derived by AI-assisted arithmetic research under the Omega Institute project, with an implementation seat providing the written proof, finite integer replay, and a projected deep-gap Lean candidate; the project orchestration seat arranges separate mathematical and source review. The four candidate declaration names are listed in §7 for transparent coverage mapping. This volume is a conventional mathematical proof, not a kernel-verified artifact. Its publication does not establish any Lean freeze, independent review result, or worldwide priority.

## 2. The literal algebra and the measured gap

**Definition 2.1 (Reduced scalar orbit).** Let $s\ge2$, $3\mid a$ for an integer $a$, $m=3^s$, and $q=3^{s-1}$. Put $v_3(0)=+\infty$ and

$$
\begin{aligned}
J&=\min(v_3(a+3),s-1),& h&=s-1-J,\\
d&=\min(v_3(a),s),& K&=\min(s,d+J),\\
n&=\max(0,s-d-2J),& L&=3^{h+1}.
\end{aligned}
$$

These are nonnegative integers; $1\le J\le s-1$, $1\le d\le s$, $0\le n\le h$, and $s-K\le h$. In the quadratic algebra with $\omega^2=a$ write the literal powers

$$
(1+\omega)^r=U_r+V_r\omega .
$$

Reduce modulo $q$ and put $x_r=V_r/U_r$. The denominator is a unit, since multiplication by $1+\omega$ gives $U_r\equiv1$ and $V_r\equiv r\pmod3$ for every $r\ge0$. Formulae below use the reduced orbit, whose period is proved to equal $L$ in §3. The exponent residue modulo three is part of the indexing: the two primitive branches have $r\equiv1,2$ and the deep branch has $r\equiv0$.

**Definition 2.2 (Doubled trace-square gap).** For any lift $x$ of a reduced slope to $\mathbb Z/m$, put

$$
T=ax^2,\qquad C(t)=\frac{16t}{(1-t)^2},\qquad G=C(T)
\quad\text{in }\mathbb Z/m.
$$

The value $T$ does not depend on the lift because $3\mid a$ and the lifts differ by a multiple of $q$. Both $1\pm x\omega$ are units: their product is $1-ax^2$, itself a unit. For the norm-one quotient $Q=(1+x\omega)/(1-x\omega)$ one has

$$
Q+Q^{-1}=\frac{2(1+ax^2)}{1-ax^2},
\qquad (Q+Q^{-1})^2-4=G.
$$

Thus this readout is an exact scalar gap on the literal algebraic orbit, not a presumed indexing of a different carrier.

## 3. The three branch cosets and exact readout relabelling

**Theorem 3.1 (Literal reduced period and branch indexing).** The reduced slope has least positive identity exponent $L=3^{h+1}$. The slopes with $0\le r<L$ are distinct. In $\mathbb Z/q$, the three exponent classes $r\equiv0,1,2\pmod3$ run bijectively over the respective additive cosets

$$
3^J(\mathbb Z/q),\qquad 1+3^J(\mathbb Z/q),\qquad -1+3^J(\mathbb Z/q).
$$

Every coset has size $3^h$, including when $a=-3$ and the period is three.

Proof. The normalized scalar classes multiply by $x\oplus y=(x+y)/(1+axy)$, and have inverse $-x$; this follows from the raw multiplication rule and cancellation of a unit real coordinate. Identity is the zero slope. We use the shifted raw cube threshold already proved as [ExceptionalCayley.rawTower_threshold](https://github.com/the-omega-institute/trureturing/blob/306dd86e0b881625c52b583fc6afe581bdde4c8d/D5/S3/Arith/CyclotomicFields/ExceptionalCayley.lean). In notation adapted to this volume, for a power at exponent $3^{k+1}$, divisibility of its odd coordinate by $3^{n_0+k}$ is equivalent to divisibility of $a+3$ by $3^{n_0}$ for all $k,n_0\ge0$. It includes the exact zero at $a=-3$. The raw cube calculation is $V\mapsto V(3U^2+aV^2)$: after the first cube, $3\mid V$, $U\equiv1\pmod3$, and the factor in parentheses equals three times a unit.

For any $r=3b>0$, write $b=3^k u$ with $3\nmid u$. If the raw pair at exponent $3^{k+1}$ is $(U,V)$, the odd coordinate of its $u$-th power is

$$
V\sum_{\substack{1\le l\le u\\l\text{ odd}}}
\binom ul U^{u-l}a^{(l-1)/2}V^{l-1}.
$$

The sum is congruent to $u\pmod3$, so is a unit. The shifted threshold, including the exact-zero cases, therefore gives

$$
q\mid V_{3b}\quad\Longleftrightarrow\quad q\mid(a+3)b .
$$

This also holds at $b=0$. If $3\nmid r$, then $V_r\not\equiv0\pmod3$ and the slope is nonzero. Hence the least identity exponent is $3\cdot3^{s-1-J}=L$. Equality between two slopes forces their exponent difference to be an identity by group cancellation; this may be applied with the larger exponent first. The $L$ reduced slopes are therefore distinct.

The same divisibility calculation shows that the $3^h$ exponents divisible by three have slopes in the ideal $3^J(\mathbb Z/q)$ of size $3^h$. This gives surjectivity as well as injectivity. Translation by $\varepsilon=\pm1$ sends this subgroup into $\varepsilon+3^J(\mathbb Z/q)$, because

$$
\varepsilon\oplus y-\varepsilon
=\frac{(1-a)y}{1+\varepsilon a y}.
$$

Translation is a bijection and the two cosets have the required cardinality. The generator has slope $1$, its inverse has slope $-1$, and these give the two primitive exponent classes. Since $J\ge1$, all three cosets are disjoint. QED.

**Lemma 3.2 (Common isometric relabelling).** On the multiples of three in $\mathbb Z/m$, the map $C$ is a bijection and preserves every congruence modulo $3^k$, for $0\le k\le s$. It preserves truncated valuations and sends a coset $t\equiv a\pmod{3^K}$, $K\ge1$, onto $g\equiv C(a)\pmod{3^K}$.

Proof. Subtracting the two rational expressions gives

$$
C(t)-C(u)=\frac{16(t-u)(1-tu)}{(1-t)^2(1-u)^2}.
$$

All factors other than $t-u$ are units when $3\mid t,u$. Thus every indicated congruence holds on one side exactly when it holds on the other. The map takes multiples of three into multiples of three and is injective at precision $s$, hence bijective on this finite ideal. It fixes zero, so preserves truncated valuation. Restriction to a coset has image in the stated coset of equal cardinality, giving surjectivity. QED.

## 4. Exact multiplicity by branch

In this section counts are unnormalized numbers of exponent indices in $[0,L)$. The primitive branch has $2\cdot3^h$ indices and the deep branch has $3^h$. Because $C$ is the common bijection of Lemma 3.2, it suffices to count $T$ and then relabel by $C$.

**Theorem 4.1 (Primitive multiplicity at every coefficient depth).** On the primitive branch, the exact support of $T$ consists of the residues

$$
t\equiv a\pmod{3^K},\qquad K=\min(s,d+J).
$$

Each occurs exactly $2\cdot3^{h-(s-K)}$ times. The corresponding gap support is the additive coset of $C(a)$ at the same precision, with the same count. This statement includes $d=s$, when the support is the singleton zero.

Proof. If $d=s$ then every $T$ is zero. Otherwise write $a=3^d\eta_0$ with $\eta_0$ an integer unit modulo three, and reduce a primitive sign coset from precision $s-1$ to precision $e_0=s-d$. There are $3^{h-\max(0,e_0-J)}$ lifts of each reduced slope in either sign branch. If $e_0\le J$ its square is identically one. If $e_0>J$, squaring is bijective on the coset $1+3^J\mathbb Z/3^{e_0}$: it maps into that same coset and

$$
x^2-y^2=(x-y)(x+y),\qquad x+y\equiv2\pmod3 .
$$

Injectivity follows by cancellation of the unit factor; the domain and target are finite and equally large. The negative coset has the same square image by negation. Multiplication by $a$ maps the resulting reduced unit square coset bijectively onto the claimed $T$ coset, of precision $d+\min(J,e_0)=K$. Adding the equal sign-branch counts gives the multiplicity. Lemma 3.2 gives the gap support. QED.

**Theorem 4.2 (Deep histogram, including zero and saturation).** On the deep branch $T=0$ occurs exactly

$$
3^{h-\lceil n/2\rceil},\qquad n=\max(0,s-d-2J)
$$

times. If $n=0$ this is the only value. If $n>0$, write $\eta\in\{1,2\}$ for the residue of $a/3^d$ modulo three. The remaining support consists exactly of residues

$$
t=3^{d+2J+2b}u\pmod m,\quad
0\le2b<n,\quad
u\in(\mathbb Z/3^{n-2b})^\times,\quad u\equiv\eta\pmod3.
$$

Each such value occurs $2\cdot3^{h-n+b}$ times. Other values occur zero times. The deep gap histogram is this histogram relabelled by $C$.

Proof. The literal subgroup of Theorem 3.1 consists of all $x=3^Jz$ with $z$ unique modulo $3^h$. If $d=s$, or if $d+2J\ge s$, all resulting $T$ are zero. Otherwise with $\eta_0=a/3^d$ the sample is

$$
T=3^{d+2J}\eta_0z^2\pmod{3^s}.
$$

Only $z$ modulo $3^n$ matters. Each such residue has $3^{h-n}$ lifts. Square zero modulo $3^n$ is equivalent to $3^{\lceil n/2\rceil}\mid z$, which yields the zero count after lifting. If the square is nonzero, put $b=v_3(z)$; then $2b<n$. Write $z=3^b y$ with $y$ a unit modulo $3^{n-b}$. Its square is read modulo $3^{n-2b}$. At every positive ternary precision a unit is a square exactly when it is congruent to one modulo three, with exactly two roots. Indeed squaring is injective within the residue class one by the unit factor $x+y$ and has the same finite class as its image; the second root is the negative of the first and has residue two. Each of these roots has $3^b$ lifts to the allowed precision of $y$. Multiplication by the unit coefficient $\eta_0$ turns the unit square class into the residue class $\eta$. Multiplication of the root count, high root lift count and $z$-lift count yields $2\cdot3^b3^{h-n}$. No other valuation or class can occur. Relabel by Lemma 3.2. QED.

**Corollary 4.3 (Full histogram and recovery).** The full gap histogram is the sum of the primitive histogram of Theorem 4.1 and the deep histogram of Theorem 4.2. If $d<s$, their supports are disjoint: the primitive values have valuation $d$, whereas nonzero deep values have valuation at least $d+2J>d$. The respective probability masses are $2/3$ and $1/3$. If $d=s$, the full law is the point mass at zero.

For fixed $s$, two full gap probability laws are equal if and only if either both have $d=s$, or both have the same $d<s$, the same $J$, and their coefficients are congruent modulo $3^K$.

Proof. The first claims follow directly from the respective multiplicities and the valuation-preserving bijection. In the nonzero case the least nonzero valuation of the full law is exactly $d$. If $d=1$, the size of the valuation-one support, $3^{s-1-J}$, determines $J$; if $2\le d<s$, the congruence $a+3\equiv3\pmod9$ forces $J=1$. With $d,J$ fixed, the primitive supports coincide precisely for the asserted coefficient congruence. This congruence also implies equality of the unit residue classes and hence of the deep histograms. Conversely equality of laws forces equality of the primitive supports. The point mass case is disjoint from every $d<s$ case. QED.

## 5. Sharp total variation for equal coefficient valuation

**Theorem 5.1 (Equal-valuation total-variation classification).** Fix $s$ and let $a,A$ be coefficients divisible by three. Denote their full gap probability laws by $\mu_a,\mu_A$. The classification below assumes their truncated valuations $d$ agree. If $d=s$, total variation is zero. Otherwise use $J_a,J_A$ and $n_a,n_A$ from Definition 2.1, and $\eta_a,\eta_A$ from Theorem 4.2.

If $J_a=J_A=J$ and $K=\min(s,d+J)$, then:

- If $a\equiv A\pmod{3^K}$, total variation is zero.
- If the congruence fails and $\eta_a=\eta_A$, total variation is $2/3$.
- If the congruence fails and $\eta_a\ne\eta_A$, total variation is $1-3^{-1-\lceil n_a/2\rceil}$.

If $J_a<J_A$, put $\Delta=J_A-J_a>0$. Then $d=1$ and

$$
\operatorname{TV}(\mu_a,\mu_A)
=
\begin{cases}
1-3^{-1-\min(\Delta,\lceil n_a/2\rceil)},&\eta_a=\eta_A,\\
1-3^{-1-\lceil n_a/2\rceil},&\eta_a\ne\eta_A .
\end{cases}
$$

For $J_A<J_a$, exchange the roles of the two coefficients. Different coefficient valuations are not covered by this closed expression, but their exact total variation is determined by the full histograms of §4.

Proof. Use total variation $\frac12\sum_g|\mu_a(g)-\mu_A(g)|$, or equivalently one minus the summed common point masses. At a common $d<s$ the primitive valuation region and all deep valuations are disjoint for both laws. The primitive and deep conditional total variations therefore contribute with weights $2/3$ and $1/3$, respectively.

When $J_a=J_A$, the uniform primitive cosets are either identical or disjoint according to the coefficient congruence. Equal class $\eta$ gives identical deep conditional laws by Theorem 4.2. Different class $\eta$ gives disjoint nonzero deep supports, sharing only zero with common conditional probability $3^{-\lceil n_a/2\rceil}$. The three cases follow, including the all-zero deep case.

If $J_a<J_A$, then $d=1$ as valuation at least two forces $J=1$. The smaller jump is not truncated; $v_3(a+3)=J_a$ and $v_3(A+3)>J_a$ imply $v_3(a-A)=J_a$. The primitive cosets are therefore disjoint, since $K_a=1+J_a$.

For the deep conditional laws, work in the $T$ coordinate by the common bijection $C$. If the unit classes agree, the more deeply shifted law is precisely the first deep conditional law conditioned on $T$ being a multiple of $3^{\min(s,d+2J_A)}$. In the first square model this means the uniform residue $z$ is divisible by $3^{\min(\Delta,\lceil n_a/2\rceil)}$. If $\Delta<\lceil n_a/2\rceil$, removing that power leaves a uniform residue at the required remaining precision, and the two unit coefficients differ by a square ratio by the unit-square argument of Theorem 4.2. Otherwise the conditional law and the deeper law are both point masses at zero. The conditioning event therefore has probability $3^{-\min(\Delta,\lceil n_a/2\rceil)}$, equal to the overlap of the deep conditional laws. If the unit classes differ, no nonzero value is shared, and the common zero mass is the smaller zero probability, $3^{-\lceil n_a/2\rceil}$ because $n_a\ge n_A$. Adding the primitive disjointness proves the claim. QED.

**Corollary 5.2 (The coefficients six and fifteen).** At $s=2$ the full probability laws of $a=6$ and $A=15$ agree. For every $s\ge3$ the deep laws agree and the full total variation equals exactly $2/3$.

Proof. Both coefficients have $d=1$, initial jump $v_3(a+3)=2$, and unit class two. At $s=2$ the truncated jump is one and the coefficients agree modulo nine; Corollary 4.3 gives equality. At every $s\ge3$ the jump is two and $K=3$, while the coefficients differ modulo twenty-seven. Theorem 5.1 gives the conclusion. At precision $s=6$, Theorem 4.2 gives deep gap counts $0\mapsto9$ and $486\mapsto18$ for each coefficient, as in the finite examples of the earlier source. QED.

## 6. Limits of inference

There is no inference here about existence of a Wall–Sun–Sun prime, or about identification of this ternary algebraic chart with a physical marked even generator. In particular, when $a$ is divisible by $3^s$ the readout law is the point mass at zero although the literal reduced orbit need not be trivial. Thus observation equality alone does not identify the orbit-support geometry or recover the original scalar generator. The physical carrier correspondence, paired-ideal arithmetic and Chebotarev bridge remain outstanding. Nor is a finite-horizon spectral or RH assertion needed to establish these finite identities.

The paper proof treats all coefficient valuations and all precisions simultaneously. Finite integer controls of literal raw powers and independently calculated closed histograms, including torsion ($a=-3$), vanishing coefficients and saturated precision, were used to test the expressions. These controls do not prove the universal statements; §§3–5 supply the universal proofs.

## 7. Source references and formalization boundary

| Source | Precise scope |
| --- | --- |
| [ExceptionalCayley, protected source at 306dd86e](https://github.com/the-omega-institute/trureturing/blob/306dd86e0b881625c52b583fc6afe581bdde4c8d/D5/S3/Arith/CyclotomicFields/ExceptionalCayley.lean), with [its Blueprint](https://github.com/the-omega-institute/trureturing/blob/306dd86e0b881625c52b583fc6afe581bdde4c8d/Blueprint/D5/S3/Arith/CyclotomicFields/ExceptionalCayley.md) | Repository-derived source: prior shifted raw cube threshold, primitive centre congruence, and primitive-fibre theorem in its original restricted scope. |
| Carlo Sanna, *The p-Adic Valuation of Lucas Sequences*, [DOI 10.1080/00150517.2016.12427821](https://doi.org/10.1080/00150517.2016.12427821); Nadir Murru and Carlo Sanna, *On the k-regularity of the k-adic valuation of Lucas sequences*, [DOI 10.5802/jtnb.1025](https://doi.org/10.5802/jtnb.1025) | Literature-attested background for Lucas valuation arguments in their stated nondegenerate scopes. The signed and torsion-inclusive cube threshold is taken from the prior repository source, not inferred from unstated literature hypotheses. |
| §§3–5 of this volume | Repository-derived extension of the explicit algebraic-model gap, not a claim of first occurrence in all literature. |

The corresponding projected-chart Lean candidate, under the main-repository module name D5/S3/Arith/CyclotomicFields/ExceptionalDeepHistogram, has four distinct public targets:

- Construct a square ratio of two unit coefficients congruent modulo three, at every positive ternary precision (the declaration exists_unit_square_ratio).
- Construct an exact bijection of scaled-square fibres for any common readout (square_class_observation_fibres).
- Prove equality of every projected deep-gap fibre for equal unit classes, with explicit precision condition $s\le e+h$ (deep_gap_same_unit_class); the coefficient exponent $e=0$ is merely the totalized finite-ring inverse case, whereas actual deep exponents in this volume satisfy $e=d+2J\ge3$.
- Count the projected deep zero fibre exactly as $3^{h-\lceil\max(0,s-e)/2\rceil}$ when the coefficient is a unit, $e>0$ and $s\le e+h$ (deep_zero_fibre_card).

These targets address the equality and zero count for a projected chart. The full literal orbit indexing, primitive and all nonzero deep multiplicities, same-valuation total variation, and equal-law classification are written proofs here; they are not asserted as native consequences of that four-target module. No ledger coverage is presumed. Frozen declaration identities, their exact hypotheses and their proof terms, rather than the presence of this manuscript or a candidate name, determine coverage.

## 追加锚（本行以下为增补区）

## 8. The actual fixed-golden orbit at odd unramified primes

### 8.1. Scope and definitions

The previous sections treat a family of ramified quadratic coefficients at the exceptional prime three. Here the quadratic coefficient is fixed at five and the norm-one doubled-trace readout is taken on the actual golden-unit orbit at each odd unramified prime. This is a distinct arithmetic extension, not an identification of the physical marked carrier with either model. The earlier [CayleyGapSpectrum Blueprint](https://github.com/the-omega-institute/trureturing/blob/a19dc22631d953728ef2cd947812183a2bf960cc/Blueprint/D5/S3/Arith/CyclotomicFields/CayleyGapSpectrum.md) leaves actual orbit indexing, surjectivity and multiplicity assembly as obligations rather than deriving them from its conditional square chart. We now supply these arguments for the fixed-golden orbit. This section was derived by AI-assisted research under the Omega Institute project; the universal proofs below are written proofs, not a worldwide-priority claim or a claim that the Wall–Sun–Sun existence question is settled.

**Definition 8.1 (Fixed-golden norm-one orbit).** Let $p$ be any odd prime except five and $s\ge1$. In the quadratic algebra

$$
A_s=(\mathbb Z/p^s)[w]/(w^2-5),\qquad
\overline w=-w,\qquad \phi=\frac{1+w}{2},
$$

let $g=\phi^4$ and $H_s=\langle g\bmod p^s\rangle\subset A_s^\times$. Write $\operatorname{Tr}(u)=u+\bar u$ and $T(u)=\operatorname{Tr}(u)-2$ for its scalar trace gap. Let $r$ be the order of $g\bmod p$ and let $d=v_p(g^r-1)$, the coefficientwise valuation in the quadratic algebra over $\mathbb Z_p$. Thus $d\ge1$ and $d$ is finite: the coefficients of $g^r-1$ belong to $\mathbb Z[1/2]$, and are not both zero by evaluation at the positive real root $w=\sqrt5$. Put

$$
D=\min(d,s),\qquad h=s-D,\qquad M=p^h,\qquad n=\max(0,s-2D).
$$

Write the (unnormalized) fibre count of a scalar $t\in\mathbb Z/p^s$ as

$$
N_s(t)=\#\{u\in H_s:T(u)=t\}.
$$

Equivalently this counts exponents in one least positive period of the actual power sequence, not a presumed surrogate index chart. For a nonzero residue $x\in\mathbb Z/p^s$ the valuation is the unique integer $b<s$ such that $x=p^b x_0$ with $x_0$ a unit at precision $p^{s-b}$. Its leading unit means $x_0\bmod p$.

### 8.2. Exact order and complete residue-class decomposition

**Proposition 8.2 (Actual golden kernel and its residue cosets).** The order $r$ divides $p-\left(\frac5p\right)$, where the symbol is the Legendre symbol. The order of $g$ in $A_s^\times$ is exactly $rM$. In particular, the branch above the identity residue is exactly the norm-one kernel

$$
K_D=\{u\in A_s^\times:u\bar u=1,\ u\equiv1\pmod {p^D}\}.
$$

For every $z\in H_1$, there is a unique norm-one lift $\zeta_z\in A_s^\times$ of order dividing $r$, and the entire branch above $z$ is $\zeta_zK_D$, with exactly $M$ elements.

Proof. Since $\phi\bar\phi=-1$, the element $g$ has norm one. The residue algebra is $\mathbb F_p\times\mathbb F_p$ when five is a square, with norm-one elements $(x,x^{-1})$, and $\mathbb F_{p^2}$ when five is a nonsquare, with norm-one elements satisfying $x^{p+1}=1$. Thus $r$ divides the stated prime-to-$p$ number.

Write $g^r=1+p^d B$ with $B$ nonzero modulo $p$. In the integral quadratic algebra, for $e\ge1$ and $p$ odd, the binomial expansion gives

$$
(1+p^e C)^p\equiv 1+p^{e+1}C\pmod {p^{e+2}}.
$$

Indeed, each term with index strictly between one and $p$ contains an additional factor $p$, and the final term has exponent $pe\ge e+2$. For a positive exponent $m$ prime to $p$, $(1+p^e C)^m\equiv1+mp^e C\pmod{p^{e+1}}$. Consequently $v_p(g^{rj}-1)=d+v_p(j)$ for every positive integer $j$. An exponent producing an identity at precision $p^s$ must already be a multiple of $r$ at precision $p$, so the precise order is $rp^{\max(0,s-d)}=rM$.

The group $K_D$ has precisely $M$ elements. In coordinates $u=U+Vw$, its norm equation is $U^2-5V^2=1$. The coordinate $V$ ranges over $p^D(\mathbb Z/p^s)$. For every such $V$ there is a unique $U$ with $U\equiv1\pmod p$ and $U^2=1+5V^2$: one lifts the root modulo $p$ one digit at a time, since its derivative $2U$ is a unit. The resulting norm relation modulo $p^D$ also forces $U\equiv1\pmod{p^D}$, since $U+1$ is a unit. Therefore this is a bijection with the $M$ possible values of $V$. The actual subgroup generated by $g^r$ has order $M$ and is contained in $K_D$, so the two coincide.

Choose an integer $j$ divisible by $M$ and satisfying $j\equiv1\pmod r$, which is possible by coprimality. For $z=g^k\bmod p$ set $\zeta_z=g^{jk}\bmod p^s$. It reduces to $z$, has norm one and satisfies $\zeta_z^r=1$, and is independent of the choice of $k\bmod r$. Any two such lifts differ by an element in the principal norm-one kernel modulo $p$, which is a $p$-group (the same coordinate count with $D=1$). As their ratio also has order dividing $r$, it must be the identity. Multiplication by $\zeta_z$ now identifies the branch above $z$ in $H_s$ with $K_D$. $\square$

### 8.3. The complete trace histogram

The inversion classes in $H_1$ consist of $c=1+[2\mid r]$ singleton critical classes represented by $1$ and, when present, $-1$, together with $(r-c)/2$ unordered pairs $\{z,z^{-1}\}$ with $z\ne z^{-1}$. These are all the critical residue classes: a norm-one element squaring to the identity in the inert residue field is $\pm1$, and in the split algebra its two coordinates are reciprocal, so again only $\pm1$ occur.

**Proposition 8.3 (Regular branches).** For each unordered pair $\{z,z^{-1}\}$ with $z\ne\pm1$, its two branches together contribute exactly two preimages to every scalar satisfying

$$
t\equiv T(\zeta_z)\pmod{p^D},
$$

and none to other scalars. The support of this branch pair consists of exactly $M$ scalars. Distinct inversion classes have disjoint trace supports even after reduction modulo $p$.

Proof. On the norm-one group, $T(u)=u+u^{-1}-2$. If $u,v$ belong to the branch above $z$, then

$$
T(u)-T(v)=(u-v)(1-(uv)^{-1}).
$$

When $z\ne\pm1$, the second factor is a unit: in the inert residue field its residue is nonzero; in the split residue algebra both coordinates are nonzero, since the two coordinates of a norm-one residue are reciprocal. Unit cancellation proves trace injectivity on the $M$-element branch. Every image lies in the indicated centred scalar coset because the elements of the branch are congruent to $\zeta_z\pmod{p^D}$. This coset has exactly $M$ elements, so injection is also surjection. Inversion is a bijection to the other branch and preserves $T$, giving the second preimage. Over the residue field, equality of traces implies $(u-v)(uv-1)=0$ by multiplying the displayed identity by the unit $uv$, and hence the two elements are equal or reciprocal. In the split norm-one algebra the same argument is applied to the first scalar coordinate, which determines the second. Thus distinct inversion classes cannot have coincident trace residues, proving disjointness also from the critical classes. $\square$

**Proposition 8.4 (Critical branches).** For each critical residue $\varepsilon\in\{1,-1\}\cap H_1$, consider its scalar sign neighbourhood $t\equiv2\varepsilon-2\pmod p$ and put

$$
W(t)=\frac{(t+2)^2-4}{20}\quad\text{in }\mathbb Z/p^s.
$$

Its central value $t=2\varepsilon-2$ has multiplicity $p^{h-\lceil n/2\rceil}$. A noncentral value in the sign neighbourhood has a nonzero multiplicity exactly when

$$
v_p(W(t))=2D+2b<s,\qquad 0\le2b<n,
$$

and the leading unit of $W(t)$ is a nonzero quadratic residue modulo $p$. In this case the multiplicity is $2p^{h-n+b}$. All other scalars have zero contribution from this critical branch. In particular the contribution collapses to its center for $s\le2d$.

Proof. The lift $\zeta_\varepsilon$ of Proposition 8.2 equals $\varepsilon$ by uniqueness. The branch consists exactly of elements $U+Vw$ with $V$ ranging over $p^D(\mathbb Z/p^s)$ and $U$ chosen as the root of $U^2=1+5V^2$ satisfying $U\equiv\varepsilon\pmod p$. Its trace gap is $t=2U-2$. Thus the norm relation gives $W(t)=V^2$. The map $W$ is a bijection from the indicated scalar sign neighbourhood to $p(\mathbb Z/p^s)$: it takes values there, and for any two inputs in the neighbourhood

$$
W(t)-W(t')=(t-t')\frac{t+t'+4}{20}.
$$

The quotient factor is a unit since its numerator reduces to $4\varepsilon$ and $p\ne2,5$. This gives injectivity, and both finite sets have size $p^{s-1}$.

Writing $V=p^D x$ identifies the branch with $x\bmod p^h$. If $2D\ge s$, then all $M$ values give $W=0$, hence the center, and $n=0$ as required. Otherwise $V^2=0\bmod p^s$ is precisely the condition $p^{\lceil n/2\rceil}\mid x$. There are $p^{h-\lceil n/2\rceil}$ such inputs. For a nonzero $W(t)$, the necessary valuation is $2D+2b<s$ with $x=p^b y$ and $y$ a unit modulo $p^{h-b}$. Cancellation gives a prescribed unit square equation modulo $p^{n-2b}$, where $n-2b\ge1$. This has two roots if the leading unit is a nonzero square in $\mathbb F_p$, and no roots otherwise: both residue roots lift uniquely digit by digit since $2y$ is a unit. Each root has $p^{(h-b)-(n-2b)}$ free lifts to the input precision, giving the claimed count. The bijectivity of $W$ on the sign neighbourhood completes the proof. $\square$

**Theorem 8.5 (Complete actual golden histogram).** The contributions in Propositions 8.3 and 8.4 have pairwise disjoint supports. They give precisely $N_s(t)$ for every scalar $t\in\mathbb Z/p^s$, with zero at any scalar not in their union. The total count is $rM$.

Proof. Proposition 8.2 exhausts the actual $H_s$ by residue branches. Each noncritical inversion class accounts for $2M$ elements and each critical class for $M$ elements, and disjointness is proved in Proposition 8.3. Summation gives $(r-c)M+cM=rM$, including the critical-only cases $r=1,2$ and all saturated precisions $s\le d$. $\square$

### 8.4. Fibonacci identification, observability and critical delay

**Proposition 8.6 (Actual Fibonacci gap and rank depth).** Let $F_j$ be the ordinary Fibonacci sequence, and let $\alpha$ be its least positive index with $p\mid F_\alpha$. Then

$$
T(g^k)=5F_{2k}^2,\qquad
r=\frac{\alpha}{\gcd(\alpha,2)},\qquad d=v_p(F_\alpha).
$$

Proof. Both $\phi$ and $\bar\phi$ satisfy $x^2=x+1$, so the initial values and recurrence imply $\phi^j-\bar\phi^j=wF_j$. Since $\bar\phi^{2k}=\phi^{-2k}$, one obtains

$$
T(g^k)=\phi^{4k}+\phi^{-4k}-2
=(\phi^{2k}-\phi^{-2k})^2=5F_{2k}^2.
$$

Also $g^k-1=\phi^{2k}wF_{2k}$. Both factors preceding $F_{2k}$ are units at $p$, so $r$ is the least positive $k$ for which $p\mid F_{2k}$. More generally $p\mid F_j$ is equivalent to $(\phi/\bar\phi)^j=1$ in the residue algebra, so it is precisely the condition $\alpha\mid j$, and $r=\alpha/\gcd(\alpha,2)$. Now $\phi/\bar\phi$ is a unit, $(\phi/\bar\phi)^\alpha-1=wF_\alpha/\bar\phi^\alpha$, and $2r/\alpha$ is either one or two, prime to $p$. The prime-to-$p$ binomial step in Proposition 8.2 then gives the same coefficientwise valuation at exponent $2r$ as at exponent $\alpha$. This equals $v_p(F_{2r})=d$, establishing the last identity. $\square$

**Corollary 8.7 (Exact recovery of tame order and the critical-delay distinction).** Let $m$ be the number of distinct support scalars in the reduced histogram modulo $p$. Then $r=2m-c$, with $c$ determined by whether the residue $-4$ occurs: occurrence means $c=2$, absence means $c=1$. Whenever $r\ge3$, the first precision at which the support above any regular residue expands from its single centre is $s=d+1$, and the support size at every precision is $p^{s-\min(d,s)}$. For each critical residue, the corresponding first expansion is instead at $s=2d+1$.

Proof. Theorem 8.5 gives $m=c+(r-c)/2$ at precision one. The scalar $-4$ is the trace gap of the critical residue $-1$ and is distinct from all other inversion classes. The regular support count is Proposition 8.3. For the critical branches Proposition 8.4 gives a single centre through $s=2d$; at precision $2d+1$, the choice $V=p^d$ yields a nonzero square, and the trace gap is distinct from the centre by the injectivity of $W$. Thus the expansion thresholds are exact. $\square$

For the actual golden generator and $p\ge7$, a regular residue always exists: $r=1$ would imply $p\mid F_2=1$, and $r=2$ would imply $p\mid F_4=3$. At $p=3$ the order is two and $d=v_3(F_4)=1$, so both branches are critical. Thus for every $p\ge7$ the full trace-gap law at precision $p^2$ detects whether $d=1$ or $d\ge2$ by inspecting its support above a regular residue. A readout restricted to the critical residues cannot detect this first change at precision $p^2$. This is an exact arithmetic projection distinction for the actual fixed golden orbit; it does not produce any prime with an exceptional lift, nor prove that such a prime cannot occur. The ramified prime five, physical marked-carrier identification, and the paired-ideal Chebotarev bridge are outside this section.

### 8.5. Prior anchors, exact replay and formalization boundary

| Source | Exact supplier and scope |
| --- | --- |
| [GoldenApparition.lean](https://github.com/the-omega-institute/trureturing/blob/a19dc22631d953728ef2cd947812183a2bf960cc/D5/S3/Arith/GoldenApparition.lean) | Blob `db1b13b8fd7aaea2d9a40ff79c15d2996c6d3e01`; `GoldenMod.phi`, `GoldenMod.scalar`, `GoldenMod.reduce`, `fibonacci_apparition_entry_point`. Existing modular golden objects and entry-point theory. |
| [FibonacciRank.lean](https://github.com/the-omega-institute/trureturing/blob/a19dc22631d953728ef2cd947812183a2bf960cc/D5/S3/Arith/FibonacciRank.lean) | Blob `37f1591d8d919dd2575894382381623524e25956`; `fibonacci_entry_point`, `fibonacci_rank_dvd_prime_bound`. Existing rank/divisibility and residue-prime bounds. |
| [GoldenPrimeSplitting.lean](https://github.com/the-omega-institute/trureturing/blob/a19dc22631d953728ef2cd947812183a2bf960cc/D5/S3/Arith/GoldenPrimeSplitting.lean) | Blob `ac4b48de23ef60c618ffc8a1fca3934c05f3b9c9`; `golden_prime_of_mod_five_eq_two_or_three`, `golden_five_eq_ramified_square`, and other prime-norm arithmetic. |
| [CayleyGapSpectrum.lean](https://github.com/the-omega-institute/trureturing/blob/a19dc22631d953728ef2cd947812183a2bf960cc/D5/S3/Arith/CyclotomicFields/CayleyGapSpectrum.lean) | Blob `c3c821b5d0442b9d1ba2304616a10ad4ff24c7d8`; `uniform_normalized_threshold`. The ramified-coordinate threshold, not the actual fixed-golden histogram. |
| This volume, §§2–5 | Prior full exceptional ternary histogram, for a distinct family of coefficients and reduced orbit. |
| Carlo Sanna, [The $p$-Adic Valuation of Lucas Sequences](https://doi.org/10.1080/00150517.2016.12427821) (2016); Nadir Murru and Carlo Sanna, [On the $k$-regularity of the $k$-adic valuation of Lucas sequences](https://doi.org/10.5802/jtnb.1025) (2018) | Prior Lucas valuation theory, cited in the original CayleyGapSpectrum discussion. It is not cited as proving the complete regular/critical histogram here. Propositions 8.2–8.6 include their own elementary derivations. |

The fixed-golden exact controls used literal modular power multiplication and an independently advanced Fibonacci recurrence, then compared the resulting trace histogram with the closed residue-coset and square-fibre formulas. Over 65 panels of odd primes below 70 and precisions at most six, 1,328,105 literal powers and 2,656,907 exact assertions passed (93 critical classes and 344 regular pairs). Further controls of the actual golden subsampled generator $g^{p^a}$, for $a=1,2$, preserve $r$ but increase the lift depth to $d+a$ by the binomial step. These 66 panels passed 237,352 literal powers and 475,204 exact assertions (90 critical classes and 146 regular pairs). The latter controls deliberately construct higher-depth power subgroups; they are not examples of exceptional golden primes. These exact finite checks test the formulas; their universal proofs are Propositions 8.2–8.6 and Corollary 8.7.

The proposed companion Lean module `D5/S3/Arith/CyclotomicFields/GoldenTraceHistogram` initially has five static target names: `trace_collision_factor`, `regular_trace_injective`, `critical_trace_square`, `pow_prime_dvd_scaled_square`, and `critical_zero_card`. They address regular-branch injectivity, the critical square identity, all-prime scaled-square divisibility and the critical zero count. They are not asserted here as compiled, admitted, frozen, or covering the full actual-orbit proof. In particular the group lifting, complete residue-coset decomposition, nonzero critical multiplicity and combined histogram theorem remain written-level results unless separately matched to exact frozen declarations. No ledger coverage is presumed.

## 追加锚（本行以下为增补区）
