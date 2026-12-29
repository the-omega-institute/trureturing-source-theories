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

## 9. Completion of the fixed-golden histogram: dyadic and ramified prime five

### 9.1. Scope and protected-library anchor

The protected fixed-golden native module [GoldenTraceHistogram](https://github.com/the-omega-institute/trureturing/blob/afee1321c4c5415fa44a665f3a1976a7adf68b25/D5/S3/Arith/CyclotomicFields/GoldenTraceHistogram.lean) ([PR #47618](https://github.com/the-omega-institute/trureturing/pull/47618), exact blob c4288b4b9cd7d3c800dbfaffe978ce3fb2ec602b) proves the generic regular-trace collision, critical trace-square identity, and all-prime scaled-square zero-fibre ingredients; this volume §8 ([PR #1374](https://github.com/the-omega-institute/trureturing-source-theories/pull/1374), exact previous manuscript blob 65a0985996e1c5a586b2f3142ecf8b2efedaac8d) supplies the actual orbit law for odd p not equal to five. The present theorem settles the two excluded primes, including every precision and actual subsampling by powers of the residue prime. At p=2 the sqrt(5) basis is not a valid residue-algebra basis, so we use the integral golden basis. At p=5 the residue algebra is ramified and the generator has nontrivial nilpotent part, not an étale tame order. These are the missing arithmetic cases, not a reapplication of the old odd-unramified proof. No physical marked carrier, global WSS prime existence or RH statement follows.

**Definition 9.1 (Actual golden prime-power subgroup).** Let O=Z[phi] with phi^2=phi+1, conjugate phibar=1−phi; set g=phi^4=2+3phi, of norm one, and g_(p,a)=g^(p^a), a≥0. In A_s=O/p^s O, s≥1, consider H_s=<g_(p,a) mod p^s> and actual trace gap T(u)=Tr(u)−2. The law counts each point once in one least period, and T(g_(p,a)^k)=5 F_(2 p^a k)^2 by the Binet identity in O (the equality follows integrally, no division by five). Precise all-prime completion follows.

### 9.2. Dyadic actual orbit and complete histogram

**Theorem 9.2 (Dyadic golden subgroup histogram).**

Let p=2, d=3+a, D=min(d,s), h=s−D, M=2^h. The actual order is 3M. There is one regular inversion pair of residue branches (the two elements of order three in F_4), whose combined trace-gap histogram gives exactly two preimages per scalar t congruent to −3 modulo 2^D, zero elsewhere.

The remaining branch lies over identity residue and has M elements. For s=1 or 2 all of its elements give t=0. For s≥3 define a common relabelling on t divisible by 8 at precision 2^s: let tau=t/4 modulo 2^(s−2), and

  Y(t)=4 tau/(5(1+tau)) modulo 2^s,

where the bracketed quotient is evaluated modulo 2^(s−2) before multiplying by four. This is a bijection of the multiples of eight onto themselves. Set n=max(0,s−2D). The central value t=0 has multiplicity 2^(h−ceil(n/2)). A noncentral value t divisible by eight has positive multiplicity exactly when v_2(Y(t))=2D+2b<s for some b≥0 and the leading unit is a square at precision q=n−2b≥1. More explicitly:
- q=1: every odd unit is allowed, and C(q)=1;
- q=2: units congruent to one modulo four are allowed, and C(q)=2;
- q≥3: units congruent to one modulo eight are allowed, and C(q)=4.

Its multiplicity is C(q)·2^(h−b−q). No other values have critical-branch preimages. In particular the critical branch is constant through s=2d, and first spreads at s=2d+1, while the regular pair first spreads at s=d+1.

Proof.

The reduction A_1=F_4, because X²−X−1 reduces to X²+X+1. The residue of g is phi, of order three, so g_(2,a) also has residue order three. Direct multiplication from phi²=phi+1 gives g³=phi^12=89+144phi; hence g³−1=88+144phi=8(11+18phi), with the factor in parentheses nonzero modulo two. Its coefficientwise 2-adic depth is exactly three. For any e≥2 and C nonzero modulo two,

  (1+2^e C)^2 ≡ 1+2^(e+1) C mod 2^(e+2).

For any positive odd m, binomial expansion similarly gives (1+2^e C)^m≡1+m2^e C mod 2^(e+1). Inducting on powers and odd parts proves that (g_(2,a)^3)^j−1 has depth d+v_2(j) for every positive j. An identity exponent must be divisible by three already at residue precision, so the order at precision s is three times 2^max(0,s−d)=3M.

Let K_D be the norm-one elements of A_s congruent to 1 mod 2^D. Write u=A+Bphi; its norm equation is A²+AB−B²=1. For every A≡1 mod 2^D, fix A and solve that polynomial for B, beginning with B≡0 mod 2. Its derivative A−2B is odd, so each next binary digit is uniquely determined and the root exists at every precision. At precision 2^D the root B=0 works, so the unique lifted B is congruent to zero mod 2^D. There are exactly M choices of A, hence |K_D|=M. The actual subgroup generated by g_(2,a)^3 is contained in K_D and also of order M, so equality holds.

The two nonidentity residue classes are inverse to each other and are cosets of K_D in the actual H_s. Choose an exponent j divisible by M and congruent to one modulo three. Its power of g_(2,a) is a lift of one residue element, with cube one. If a given residue element is the other, use its square. These lifts zeta have zeta²+zeta+1=0: factor zeta³−1 and cancel the unit zeta−1. Thus zeta+zeta^-1=−1, i.e., T(zeta)=−3 at every precision. On each regular branch,
 T(u)−T(v)=(u−v)(1−(uv)^−1)
has a unit second factor since the residue element z is not its own inverse. Hence trace is injective on that M-element branch, and lands in the scalar coset centered at −3 modulo 2^D, also of size M. It is surjective. Inversion gives the second preimage. The critical branch has even trace gap, regular branches odd, so their supports are disjoint.

For the critical branch we now establish actual finite chart surjectivity. For s=1 the branch is a singleton. For s≥2 put w=2phi−1, so w²=5 and w is a unit. For x divisible by 2^(D−1) in the finite parameter ring Z/2^(s−1), choose any lift to A_s and map

  u(x)=(1+xw)/(1−xw).

Here D≥2, so x is even and the denominator is a unit; u has norm one and u−1=2xw/(1−xw) is divisible by 2^D. The map is well-defined on x modulo 2^(s−1), because exact subtraction gives

  u(x)−u(y) = 2w(x−y)/[(1−xw)(1−yw)].

As all displayed factors except two and x−y are units, equality mod 2^s is exactly x=y mod 2^(s−1). Thus the chart gives M distinct elements in K_D, the exact size already proved; it equals the actual critical branch. This uses w only as a unit inside the integral golden algebra, not as a ring basis at p=2.

The trace gap on the literal chart is T=20x²/(1−5x²). In particular t is divisible by 8 (indeed 16) whenever s≥3. With tau=t/4 mod 2^(s−2), the equality tau=5x²/(1−5x²) in that ring gives tau/[5(1+tau)]=x² mod 2^(s−2), hence Y(t)=4x². For arbitrary t divisible by eight, tau is even, so all denominators are units. The inverse relabelling is tau=5X/(1−5X) for X even, proving Y bijective on that sign neighborhood. Writing x=2^(D−1) z, z mod 2^h, yields exactly Y(t)=2^(2D) z². For s=2 the chart is one point and the count is one, so no division by four at trivial precision is needed.

If n=0 all points give zero; otherwise Y=0 iff 2^ceil(n/2) divides z, giving 2^(h−ceil(n/2)). Nonzero Y requires valuation 2D+2b<s, and after z=2^b v and cancellation the required unit v solves the prescribed square equation modulo 2^q, q=n−2b. At q=1 there is one unit root, at q=2 two roots exactly for residues 1 mod4. At q=3 all four odd residues square to one mod8. Induct from q≥3: adding 2^(q−1) pairs the four roots modulo 2^q, and changes the square by 2^q modulo 2^(q+1), since the root is odd and 2^(2q−2) is divisible by 2^(q+1). Exactly two of the four satisfy the next desired bit, each lifting in two ways by addition of 2^q. Thus every 1 mod8 target has exactly four roots at all q≥3, and there are no other unit squares. Each unit root has 2^(h−b−q) free lifts to the actual input precision; this exponent is nonnegative because h≥n. This proves every asserted multiplicity. Finally, for s=2d+1 the parameter z=1 produces nonzero Y, unlike all smaller precisions; regular support grows precisely at d+1 by its already proved cardinality. QED.

### 9.3. Ramified prime-five actual orbit and complete histogram

**Theorem 9.3 (Ramified golden subgroup histogram).**

Let p=5, D=min(a,s), h=s−D, M=5^h, e=1+2D and n=max(0,s−e). The actual order at precision s is M. Every actual orbit element lies in the norm-one branch with real coordinate congruent to one modulo five, and its trace gap t is divisible by five. On that scalar neighborhood use the common bijection

  Y(t)=t(t+4)/4 mod 5^s.

Then t=0 has multiplicity 5^(h−ceil(n/2)). Each noncentral t in that neighborhood has positive multiplicity exactly when v_5(Y(t))=e+2b<s, 0≤2b<n, with nonzero quadratic residue leading unit modulo five. In this case the multiplicity is 2·5^(h−n+b). All other scalar values are absent. The critical branch is constant through s=2a+1 and first varies at s=2a+2.

Proof.

Since two is a unit at five the equivalent basis w=2phi−1 is valid and w²=5. Here g=(7+3w)/2 and its real coordinate is one modulo five, with unit imaginary-coordinate coefficient. Products of such real-normalized norm-one elements preserve the condition U≡1 mod5, since w²=5. For an integral/local element U+Vw with U≡1 mod5, the odd coefficient of its fifth power is

  5V(U^4+10 U²V²+5V^4).

The second factor in parentheses is one modulo five, so this step increases the valuation of V by one, starting from v_5(3/2)=0. A positive exponent m prime to five has odd coefficient congruent to m U^(m−1)V modulo 5^(v_5(V)+1), by expanding and noting that every higher odd power contains another factor of five. Therefore the coefficient V in g_(5,a)^k has valuation precisely a+v_5(k) for positive k. In the sign branch U≡1 mod5, V=0 modulo 5^s forces U²=1 and hence U=1 since U+1 is a unit. Thus an actual power is identity precisely at exponent divisible by 5^max(0,s−a), the asserted order.

All actual elements are contained in the set of norm-one elements U+Vw with U≡1 mod5 and V in 5^D(Z/5^s). Each V determines a unique U: lift the positive sign root of U²=1+5V² by one five-adic digit at a time, using the unit derivative 2U. Consequently that set has exactly M elements. Actual subgroup cardinality M proves it equals the entire stated sign branch.

The trace gap is t=2U−2, so t(t+4)/4=U²−1=5V², and this scalar relabelling maps the multiples of five into themselves. Its difference between t,t' equals (t−t')(t+t'+4)/4 with a unit second factor, hence is injective and therefore bijective on that finite neighborhood. Write V=5^D z, z mod 5^h: the literal readout becomes Y=5^e z². Thus Y=0 precisely when 5^ceil(n/2)|z, giving the stated zero multiplicity. For nonzero Y we must have valuation e+2b<s, and writing z=5^b v reduces the equation to a unit square at precision 5^(n−2b). The two roots modulo five lift uniquely at every precision, by the unit derivative 2v, and each has 5^(h−b−(n−2b)) free lifts in the input. This is exactly the claimed multiplicity; no other values occur. When s≤2a+1 every value is zero, and at s=2a+2 we have a valid z=1 with Y≠0. QED.

### 9.4. All-prime consequence and scope

**Corollary 9.4 (All-prime fixed-golden histogram).**

For a=0, Theorems 9.2 and 9.3 complement this volume §8: every rational prime and every positive precision now has an actual full fixed-golden doubled-trace histogram, not a presumed square chart. At two its residue order is three and depth is three, producing regular first expansion at s=4 and critical first expansion at s=7; at five the orbit order is 5^s and first trace expansion at s=2. The complete tame/noncritical/critical law across split, inert, dyadic and ramified places is exact. For a>0 the theorem is an actual powered-subgroup law at these omitted primes; it constructs controlled additional depth but is not proof of WSS exception at other primes. No theorem here settles any unproved prime-existence claim or the physical marked-carrier or Chebotarev attachment.

### 9.5. Source anchors, exact controls and formalization boundary

| Source | Exact supplier and scope |
| --- | --- |
| [GoldenTraceHistogram.lean](https://github.com/the-omega-institute/trureturing/blob/afee1321c4c5415fa44a665f3a1976a7adf68b25/D5/S3/Arith/CyclotomicFields/GoldenTraceHistogram.lean) | Blob c4288b4b9cd7d3c800dbfaffe978ce3fb2ec602b; trace_collision_factor, regular_trace_injective, critical_trace_square, pow_prime_dvd_scaled_square, critical_zero_card. Theorems for the exact local ingredients, not the dyadic or ramified actual-group identification. |
| [GoldenPrimeSplitting.lean](https://github.com/the-omega-institute/trureturing/blob/afee1321c4c5415fa44a665f3a1976a7adf68b25/D5/S3/Arith/GoldenPrimeSplitting.lean) | Blob ac4b48de23ef60c618ffc8a1fca3934c05f3b9c9; golden_five_eq_ramified_square and golden_prime_two, among other prime norm and splitting identities. Existing arithmetic of the golden ring. |
| [CayleyGapSpectrum.lean](https://github.com/the-omega-institute/trureturing/blob/afee1321c4c5415fa44a665f3a1976a7adf68b25/D5/S3/Arith/CyclotomicFields/CayleyGapSpectrum.lean) | Blob c3c821b5d0442b9d1ba2304616a10ad4ff24c7d8; uniform_normalized_threshold. Prior odd-prime, ramified-coefficient chart, not the fixed-golden integral-basis dyadic law. |
| This volume §8 | The actual fixed-golden odd-unramified order, complete regular and critical histograms, Fibonacci identification and first-expansion dichotomy. |
| Carlo Sanna, [The p-Adic Valuation of Lucas Sequences](https://doi.org/10.1080/00150517.2016.12427821) (2016); Nadir Murru and Carlo Sanna, [On the k-regularity of the k-adic valuation of Lucas sequences](https://doi.org/10.5802/jtnb.1025) (2018) | Existing valuation literature identified in prior Cayley discussion. The special dyadic integral-basis chart, literal subgroup exhaustion and ramified histogram are derived directly here. This is not a worldwide-priority claim. |

Exact controls used literal multiplication in the integral golden basis together with an independently advanced Fibonacci recurrence. In the dyadic case each computed critical subgroup was also compared as a set with the chart obtained from the explicit Cayley rational formula, not just with a histogram. In the prime-five case its imaginary-coordinate set was compared with the exact full interval of multiples of 5^D, with each norm relation verified. The 126 dyadic panels use a=0 through 6 and s=1 through 18, and 40 prime-five panels use a=0 through 4 and s=1 through 8. Together, 166 panels, 1,000,388 actual powers (390,228 dyadic and 610,160 ramified), 740,236 exact chart points and 4,360,963 assertions pass. The formulas are obtained by the universal proofs above, not by extrapolating these finite tests.

Theorem 9.2, Theorem 9.3 and Corollary 9.4 are written arithmetic results. The existing native GoldenTraceHistogram module covers exact scalar collision and zero-fibre ingredients only. No native dyadic or ramified orbit identification, nonzero fibre count or all-prime assembly is presumed by this append; future ledger coverage must use exact matching frozen declarations. The author contribution is AI-assisted arithmetic research under the Omega Institute project on the preceding golden Cayley work.

## 10. The all-prime fixed-golden trace-fibre tower and exact two-point depth law

### 10.1. Scope and actual library

This volume, previous dev blob 6c44aea9104e423ce60b1b69ccef9be2c09df033, §§8–9, proves the complete single-precision histogram for the fixed golden unit at every prime, including actual prime-powered subgroups at 2 and 5. We now solve the cross-precision refinement and two-point collision-depth problem on those actual subgroups and on all odd unramified prime-powered subgroups. This is neither a claim of novelty worldwide nor a claim that the global Wall–Sun–Sun conjecture is settled.

Protected dev supplier [GoldenTraceHistogram.lean](https://github.com/the-omega-institute/trureturing/blob/5919e07a5f97d5ad25eddd8d325a1570d1e117a2/D5/S3/Arith/CyclotomicFields/GoldenTraceHistogram.lean) (blob c4288b4b9cd7d3c800dbfaffe978ce3fb2ec602b) supplies trace_collision_factor, regular_trace_injective, critical_trace_square, pow_prime_dvd_scaled_square and critical_zero_card. [GoldenSmallPrimeTrace.lean](https://github.com/the-omega-institute/trureturing/blob/5919e07a5f97d5ad25eddd8d325a1570d1e117a2/D5/S3/Arith/CyclotomicFields/GoldenSmallPrimeTrace.lean) (blob 962b06e53c584695537e8cd7b55338b80df5ee9d) supplies dyadic_odd_square_collision, dyadic_next_bit_toggle/preserve, ramified_fifth_odd_threshold and dyadic_trace_cross_congruence. [GoldenCubicBlockLagValuation.lean](https://github.com/the-omega-institute/trureturing/blob/5919e07a5f97d5ad25eddd8d325a1570d1e117a2/D5/S3/Arith/Primes/GoldenCubicBlockLagValuation.lean) (blob 72377e7f7987c6fbc0163658d3ac54044079b38f) already proves the generic trace_even_sub factorization; we use that identity here instead of treating it as a new result. The present new claims are its all-prime fixed-golden valuation consequence, exact two-point law, and compatible actual fibre-refinement tree.

**Definition 10.1 (Actual trace-fibre tower).** Let O=Z[phi], phi²=phi+1, bar(phi)=1−phi, w=2phi−1 with w²=5. Put g=phi^4, p any rational prime, a≥0 and g_a=g^(p^a). At precision p^s, s≥1, let H_s=<g_a mod p^s O> and T_s(u)=Tr(u)−2. Use the uniform law on its actual least period, i.e. on all points of H_s. For integer j let v_p(j) be the usual integer valuation with v_p(0)=infinity. Fibonacci indices may be negative via F_(-j)=(-1)^(j+1)F_j. All expressions with infinity below are interpreted as truncated divisibility criteria at finite precision, not as finite integer sums.

### 10.2. Exact pair depth for every prime and every actual powered subgroup

**Theorem 10.2 (Exact pair depth).** Define L_p,a(j)=v_p(F_(2p^a j)) for integers j. The following descriptions hold.

- For odd p≠5, let α be the rank of apparition modulo p, r=α/gcd(α,2), d=v_p(F_α)+a. Then L_p,a(j)=0 if r does not divide j, and d+v_p(j/r) otherwise.
- For p=2 the same formula holds with r=3 and d=3+a.
- For p=5, L_5,a(j)=a+v_5(j) for every j≠0, and L_5,a(0)=infinity.

For all integer exponents k,l, the actual integer trace gaps satisfy

  Tr(g_a^k)−Tr(g_a^l)=5 F_(2p^a(k−l)) F_(2p^a(k+l)).

Consequently their finite trace gaps agree at precision p^s if and only if

  L_p,a(k−l)+L_p,a(k+l)+[p=5] ≥ s.

In particular the trace-fibre relation is explicit at every level and compatible under reduction, rather than only a count of values in a presumed chart.

Proof. The prior source trace_even_sub gives, by direct multiplication of invertible powers, the factorization

  Tr(g_a^k)−Tr(g_a^l)=(g_a^(k−l)−1)(g_a^(k+l)−1)g_a^(-k).

This holds for signed exponents because g is a unit and norm one. Binet in O gives phi^m−bar(phi)^m=w F_m for every integer m, by recurrence and the unit inverse. Since m=2p^a j is even, bar(phi)^m=phi^(-m). Thus g_a^j−1=phi^(2p^a j) w F_(2p^a j). Substitution in the trace factorization cancels the golden powers exactly and leaves w²=5. This is an equality of rational integers even when p=2 or 5; no division by w or five is used in the trace identity.

For odd p≠5, w is a unit in O/p^s and phi is a unit at every precision. Therefore the coordinatewise valuation of g^j−1 equals v_p(F_(2j)). The residue order and first lift depth in §8 are r=α/gcd(α,2) and v_p(F_α); powers by p^a leave r unchanged and add a to depth by the existing unit binomial lifting step. If r divides j, applying the same step to the p-power part of j/r and then its prime-to-p factor gives d+v_p(j/r); if not, the residue is not identity. Negative exponents cause no change of valuation because u^(-j)−1=−u^(-j)(u^j−1). At p=2, §9 proves the identical raw integral-basis depth with r=3,d=3+a. Here w²=5 is an odd unit, so again coordinatewise valuation equals the scalar Fibonacci valuation.

For p=5, §9 proves that the coefficient V of w in g_a^j has valuation a+v_5(j) when j>0; negative exponents merely negate V because g has norm one. Since g_a^j=phi^(4p^a j) and its conjugate is phi^(-4p^a j), Binet gives 2V=F_(4p^a j). The even-index doubling identity F_(2m)=F_m Lucas_m and Lucas_m²−5F_m²=4 for even m follow by multiplying the two conjugate-power expressions (or the Fibonacci recurrence). The latter identity shows Lucas_m is a unit at five. Apply this to m=2p^a j to get v_5(F_(2p^a j))=a+v_5(j). Finally integer product valuations add, with the extra v_p(5)=[p=5]. This proves the theorem.

### 10.3. Compatible all-prime one-point law and exact refinement tree

For odd p≠5 and any a≥0, the actual order at precision s is r p^h, h=max(0,s−d), with d=v_p(F_α)+a. The proof of §8 applies verbatim to g_a after replacing its first lift depth by d: the residue order is unchanged, the subgroup generated by g_a^r has exactly p^h elements, and the norm-one kernel modulo p^D, D=min(s,d), has that same cardinality by the unit-derivative real-coordinate equation. Thus the actual residual branch is precisely the appropriate tame lift times this kernel; no new group-generation assumption is made. The unique tame lift of each residue is independent of a, by the prime-to-p torsion argument of §8. In particular its center is fixed through the tower. Repeating the regular-branch injection and critical scaled-square calculation gives the whole §8 one-point law for every a, with powered depth d=v_p(F_α)+a and with the same tame residue branches. We state the joint refinement rather than rewriting every one-point count.

The reduction H_(s+1)→H_s is the actual surjective group homomorphism (powers of the same generator). Every fibre then has equal cardinality, and the uniform law reduces to the uniform law. For each output t at precision p^s, a child is a supported output t' at precision p^(s+1) with t' mod p^s=t; its conditional child mass is the proportion of the higher-level orbit points above that parent which give t'. Thus the following rules describe exact normalized transitions, not a heuristic independence of successive digits.

**Theorem 10.3 (Complete fibre tree).** For odd p≠5 the singleton critical residues are 1 and, when r even, −1. All remaining inversion pairs are regular. At p=2 there is one critical residue 1 and one regular inversion pair. At p=5 the sole branch is critical. Distinct residue inversion classes have disjoint trace residues and cannot mix in the lift tree (at 2 the critical residue is even and the regular one odd; at 5 all are in the sign-one branch). Define the critical depth e by:

  odd p≠5: e=2d; p=2: e=2(3+a); p=5: e=1+2a.

Regular branches have constant support until precision d. For each regular parent at precision s<d there is a single child of conditional mass one; at s≥d there are p children of equal mass 1/p. Here d=3+a at p=2. There are no regular branches at five.

Let t0 be the exact central scalar of a critical residue (0 for +1, −4 for −1). The central node t=t0 mod p^s obeys:

- If s<e, it has one child at the center, of conditional mass one.
- If s≥e and s−e is odd, it again has only the central child of mass one.
- If s≥e and s−e is even, it has the central child of mass 1/p, and for odd p it has (p−1)/2 noncentral children each of mass 2/p; at p=2 it has one noncentral child of mass 1/2.

A noncentral critical node has a stable valuation v=v_p(t−t0)<s. It has v=e+2b, b≥0; put q=s−v≥1. For odd p each such parent has p children of equal conditional mass 1/p. For p=2 it has one deterministic child at q=1 or q=2, then two equally likely children at every q≥3. In particular the actual dyadic nonzero square branch carries a two-extra-digit delay after its first nonzero digit.

Proof. The regular proof from §8 (and §9 at two) gives a scalar coset centered at a fixed tame value, with exactly two points at each supported value. At s<d the order and coset support are unchanged so each residue lift has only one child; at s≥d the coset grows by p, all children carry equal multiplicity. The regular order-dividing-r lift is fixed across s, including center −3 at 2.

For critical residue branches, the previous explicit bijections relabel their scalar support as the scaled square of an actual uniform finite chart variable z. For odd p≠5, W(t)=((t+2)²−4)/20 is a compatible bijection from each sign neighborhood onto p Z/p^s; W=V², V∈p^D. For p=5, use Y(t)=t(t+4)/4, equal to 5V² where V∈5^D and D=min(a,s). For p=2 at s≥3, use Y(t)=4[(t/4)/(5(1+t/4))] on multiples of eight, giving 2^(2D) z² with D=min(3+a,s). In the latter expression all division after t/4 is by units in Z/2^(s−2), so reduction to any smaller precision at least three commutes with it; the earlier s=1,2 nodes are simply deterministic. The odd-prime maps commute with all reductions because their denominators are units. Moreover each relabelling preserves the valuation relative to its center: in the odd cases its difference from the central value is (t−t0) times a unit (because t+ t0+4 reduces to 4ε), and in the dyadic case taking t/4 and then multiplying back by four preserves valuation since every intervening factor is odd. Hence the supported noncentral valuation is exactly e+2b, not just a lower bound.

At all precisions before e+1 the critical value is central. For s≥e, the chart variable z is uniform mod p^h, with h=s−d in the unramified cases or h=s−a at five. Its compatible lift is uniform at the next precision. The observation is just the residue of p^e z² followed by the inverse compatible relabelling. (At s<d, or s<a at five, the actual chart is saturated, already deterministic. For s≥e its scale is fixed, not varying with s.)

Write n=s−e≥0. The central condition is p^ceil(n/2)|z. When n odd, ceil((n+1)/2)=ceil(n/2), so its event is unchanged at s+1. When n even, write z=p^(n/2)u. Conditional on the central event, u mod p is uniform, because the full chart is a finite interval of residues with at least one unused digit at the next precision. Its square mod p is zero with mass 1/p, and each nonzero quadratic residue has mass 2/p for odd p; at two the two residues of the square are equally likely. This proves every central transition.

For a noncentral node of valuation e+2b, write z=p^b u with u unit. The node fixes the unit-square residue mod p^q. At the next precision the unit-square residue is taken mod p^(q+1). The power chart has enough digits: at the upper precision h+1−b≥q+1 since h−b−q=e−(s−h)+b≥0. Each possible root residue has the same number of free lifts in this uniform chart. For odd p both residue roots of every unit square lift uniquely to a root for each of the p next scalar digits, by derivative 2u unit. Therefore there are p equally weighted children. At p=2 every odd square is 1 mod8; for q=1,2 only one next digit is possible. At q≥3 each admissible unit-square residue has exactly four roots by §9; both next bits are possible with equal counts by the exact toggling argument there. This gives the two equal children. All claims about the actual scalar outputs follow from the compatible bijective relabellings. QED.

### 10.4. Exact two-point trace agreement and its full precision spectrum

Define the normalized two-point agreement number C_p,a(s)=Pr[T_s(U)=T_s(V)], where U,V are independent uniform points of H_s. This is also exactly the normalized sum of squared fibre sizes, and multiplication by |H_s|² gives its integer pair count. Define, for n≥0,

  P_p(n)=p^(-n)(1+n(1−1/p)) for odd p;
  P_2(0)=1, P_2(n)=n·2^(-n) for n≥1.

**Theorem 10.4 (All-prime exact pair law).** For odd p≠5 use r,d as above, h=max(0,s−d), n=max(0,s−2d), and c=1+[r even]. Then

  C_p,a(s) = [2(r−c)p^(-h)+c P_p(n)]/r².

For p=2 put d=3+a, h=max(0,s−d), n=max(0,s−2d). Then

  C_2,a(s) = [4·2^(-h)+P_2(n)]/9.

For p=5 put n=max(0,s−1−2a). Then

  C_5,a(s) = P_5(n).

Proof. At unramified primes exponents in a complete period are uniform modulo r p^h, with r prime to p. The tame residue classes modulo r are uniform; conditionally on each, its residual exponent variable is uniform mod p^h. Theorem 10.2 shows that equality at any positive precision forces k≡l or k≡−l modulo r. For a regular class z, these are two distinct partner classes. In either, exactly one of k−l,k+l is divisible by r, so the valuation condition reduces to one linear congruence at precision p^h. Its conditional probability is p^(-h). Thus the regular contribution is 2(r−c)p^(-h)/r² at odd p, or 4·2^(-h)/9 at two.

For a critical class, both tame divisibilities hold. Write k=j+r X,l=j+r Y with independent uniform X,Y mod p^h and j=0 or r/2. Then (k−l)/r=X−Y and (k+l)/r=X+Y+2j/r. At odd p the linear change has invertible determinant two, so these variables are independent uniform residues mod p^h, including the translated case j=r/2. The required sum of their truncated valuations is at least n, and n≤h. For independent uniform A,B mod p^h and 0≤n≤h, split according to j=v_p(A) for j<n, or v_p(A)≥n. The former event has probability (1−1/p)p^(-j), and conditionally B must have valuation at least n−j with probability p^(-(n−j)). The latter event has probability p^(-n), with no further restriction. Thus the exact probability is p^(-n)+n(1−1/p)p^(-n)=P_p(n). The critical contribution is c P_p(n)/r².

For p=2, r=3 and the only critical tame residue is j=0. If n=0 the sum condition is automatic. For n≥1 we have h≥1 and n≤h. The map (X,Y)↦(X−Y,X+Y) on (Z/2^h)² has image exactly the pairs (A,B) of the same parity; indeed A+B divisible by two is exactly the condition for solving 2X=A+B and Y=X−A. Every such pair has two preimages, so the image is uniform. Half its pairs are both odd and half both even. Odd pairs have valuation sum zero; even pairs have valuation sum at least two, and after dividing each by two the resulting pair is independent uniform mod 2^(h−1). Hence the equality probability is 1/2 for n=1,2, and for n≥3 is

  (1/2)·2^(-(n−2))·(1+(n−2)/2)=n·2^(-n).

The last formula also agrees for n=1,2. This is the precise deviation from the independent odd-prime sum-of-valuations law due to same-parity coupling. There is one critical residue among the nine ordered tame pairs, giving the stated dyadic formula.

At five the order is 5^max(0,s−a), and all exponent pairs are in the sole ramified branch. The extra factor five in Theorem 10.2 gives the required sum of v_5(k−l)+v_5(k+l) at least n. The same determinant-two change is invertible over the finite five-power exponent ring; n≤max(0,s−a), so the independent geometric computation applies. This proves all formulas.

Finally these are the exact finite precision tail laws of the two-point valuation. Set C_p,a(0)=1 for the trivial scalar modulus. For any S≥s+1, draw two independent uniform points of H_S; their reductions to H_s and H_(s+1) are uniform and independent by the surjective power-map reduction. Hence the proportion whose trace difference has exact valuation s (i.e. vanishes mod p^s but not mod p^(s+1)) is C_p,a(s)−C_p,a(s+1). Conditional on agreement at precision s, the probability it survives one more digit is C_p,a(s+1)/C_p,a(s), whose denominator is positive because diagonal pairs always agree. These are statements about compatible finite quotient measures and do not require introducing infinite probability measures.

### 10.5. Scope, exact controls and formalization boundary

Theorem 10.2 gives the exact actual trace-equivalence relation through all lifts; Theorem 10.3 resolves the full normalized refinement tree of the actual output fibres; Theorem 10.4 yields all two-point depth probabilities, including the qualitatively different dyadic correlation. At a=0 these extend every prime in §§8–9, and for arbitrary a they cover the powered subgroups at all primes. The result does not identify the separate physical marked carrier, nor establish any paired-ideal Chebotarev bridge, existence of exceptional primes, RH, or claims about unrelated computations.

The valuation and rank facts used in the unramified proof are the self-contained binomial and actual golden group derivations in §8 and the small-prime calculations in §9. Their literature background remains Carlo Sanna's [The p-Adic Valuation of Lucas Sequences](https://doi.org/10.1080/00150517.2016.12427821) (2016) and Nadir Murru and Carlo Sanna's [On the k-regularity of the k-adic valuation of Lucas sequences](https://doi.org/10.5802/jtnb.1025) (2018), as identified in the earlier sections. We do not assert that the complete refinement or collision law appears as such in those works, nor that it is new to all literature.

The exact controls used the actual integral-golden pair multiplication, independently checked every trace against a Fibonacci recurrence stepped by 2p^a, and formed all literal high-precision output fibres. All 261 precision panels over p in {2,3,5,7,11,13,17,19,23,29,31}, a=0,1,2,3, with upper orbit lengths bounded by 120,000, passed: 1,913,152 literal powers; 783 exact normalized two-point law checks; 54,381 actual parent-fibre conditional transitions, including 328 central transitions and 24 dyadic noncentral deterministic delay cases. Across the 197 moderate-size panels, all 1,242,568 ordered exponent pairs passed comparison of their literal trace-difference valuation truncated at the modulus precision with the exact formula in Theorem 10.2. These computations check the universal proofs; they do not replace them.

Theorems 10.2–10.4 are written arithmetic results. The prior native modules supply the explicit trace factorization and arithmetic threshold ingredients, not the full actual powered-group assembly, whole refinement tower or exact pair law. Any future formalization coverage requires matching exact frozen statements; no existing ledger coverage is presumed. This is AI-assisted arithmetic research within the Omega Institute project, extending the preceding fixed-golden development.

Independent review reproduced the full author replay and checked a separate exact matrix representation of the golden unit, with 504 panels across 17 primes and powers through a=100, 863,315 actual orbit points, 19,036 parent-mass checks and 25,200 signed-exponent Fibonacci identity controls. All passed; the independent analytical proof confirms the collision-depth and conditional refinement laws. The scope remains benign arithmetic of fixed norm-one units and no global WSS existence claim is made.

## 追加锚（本行以下为增补区）


## 11. Synchronized multi-prime trace agreement and the exact essential-prime obstruction to independence

### 11.1. Scope and actual library
The preceding §10 (source PR #1392, merged source blob d7c3cda936f37be7b1af70e1724fc048af802630) treats one prime at a time. The book's open Wall–Sun–Sun problem is explicitly recorded in books/example-primer/en/ch02-lucas.md at trureturing-books commit f6088dc1c23fa4e534b8df6caf9f4b7d30e214c2. The existing native main PR #47667 (merge fbc7d3c6a9b93e0da5840cd91f2cba82465e0957) proves the odd linear equivalence and actual dyadic two-point finite fibres in TraceFibreRefinement.lean. We address the distinct synchronized finite arithmetic observation question: if different primes observe the same exponent, when does the product of the single-prime agreement laws hold? No WSS existence, worldwide priority, or nonarithmetic application is claimed.

Let p_i be distinct primes, s_i≥1 and a_i≥0. Let g=phi^4 in O=Z[phi], phi²=phi+1. Channel i reads Tr(g^(p_i^a_i k))−2 mod p_i^s_i. Write M_i for its actual powered-unit period from §10: at p_i≠5, M_i=r_i p_i^h_i where h_i=max(0,s_i−d_i), and the r_i,d_i are as in Theorem 10.2 (including p=2). At five M_i=5^max(0,s_i−a_i), put r_i=1,d_i=a_i for notation. Synchronize using M=lcm_i M_i and let k,l be independent uniform residues mod M. The joint agreement event E_i for channel i is characterized by A=k−l, B=k+l and
 L_i(A)+L_i(B)≥n_i, where n_i=s_i−[p_i=5]
and L_i(j)=v_{p_i}(F_(2p_i^a_i j)). Thus one uniform synchronized exponent projects to a uniform actual local orbit, but its projections need not be independent.

**Theorem 11.1 (Exact synchronized joint law).**
Define positive divisors D_i(0)=1, D_i(t)=r_i p_i^max(0,t−d_i) for 1≤t≤n_i (the formula also covers p_i=5 by the above conventions). By Theorem 10.2, L_i(x)≥t iff D_i(t)|x. Every D_i(t) divides M_i. For each i let j_i run over 0,…,n_i, and e_i run over {0,1} when j_i<n_i and {0} when j_i=n_i. For a choice of these vectors, set
 D=lcm_i D_i(j_i+e_i), E=lcm_i D_i(n_i−j_i), epsilon=(-1)^(sum_i e_i).
Then the exact normalized joint agreement is
 C_joint=Σ_{j,e} epsilon gcd(2,D,E)/(DE).
In particular the exact number of ordered pairs agreeing everywhere is M² C_joint.

Proof. The event indicator for i is the disjoint sum over j=0,…,n_i of
 (1_{D_i(j)|A}−1_{D_i(j+1)|A}) 1_{D_i(n_i−j)|B},
where at j=n_i omit the subtraction. Indeed the first factor denotes the clipped L_i(A) shell and the second its required complement. Multiply across i and expand; simultaneous divisor constraints become their least common multiples. For any D,E dividing M, the probability D|A and E|B equals gcd(2,D,E)/(DE). Prove prime-powerwise by CRT on the pair (k,l). At odd primes the sum-difference transform is invertible. At two it has image the equal-parity pairs, each with exactly two preimages (directly §10 and the native finite kernel theorem); if D,E both even the constrained pairs are entirely in this image, doubling the unconditional uniform pair probability. If at most one of D,E is even the image restriction retains exactly half the otherwise permitted pairs, giving the unconditional value. If M is odd no dyadic factor exists. This proves the formula including n_i=0 and saturated periods. ∎

**Theorem 11.2 (Sharp positive association).**
Define the essential-prime set S_i by including the prime divisors of r_i and, in addition, including p_i exactly in the following cases:
- r_i>2 and s_i>d_i;
- p_i≠5, r_i≤2 and s_i>2d_i;
- p_i=5 and s_i>1+2a_i.
For any nonempty finite list as above,
 C_joint ≥ product_i C_{p_i,a_i}(s_i),
with equality if and only if the sets S_i are pairwise disjoint.

Proof. Under CRT, the pairs of valuation coordinates (v_q(A),v_q(B)), clipped at v_q(M), are independent between primes q. For odd q the two coordinates also are independent. At q=2 with H=v_2(M)>0, the two residues have equal parity. Their law can be represented by independent random variables U∈{0,1} uniform and V_A,V_B independently the valuation of a uniform residue mod 2^(H−1), clipped at H−1. Then the clipped valuations are U(1+V_A) and U(1+V_B). This includes H=1, with V_A=V_B=0. If H=0 omit them. All represented variables are independent finite chain variables, and each E_i is increasing in all of them, by the positive divisibility thresholds from §11.2.

For completeness the finite product association claim requires no probability limit. For an increasing pair of functions f,g of a finite chain, covariance is half E[(f(X)−f(X'))(g(X)−g(X'))], nonnegative. Induct over independent coordinates by the conditional covariance identity; conditional means are increasing and the conditional covariances are nonnegative by induction. Thus products of any finite set of increasing indicators retain nonnegative association, proving the displayed inequality. If two indicators depend nontrivially on a common independent chain coordinate, condition on that coordinate. Their conditional means are increasing and nonconstant (every point in each support has positive mass, so a strict increase for one assignment yields a strict mean increase). Their covariance is then strictly positive by taking the two endpoints of that chain; the conditional covariance term is also nonnegative. The intersection of these two events is increasing, so association with the remaining positive-probability events preserves strictness relative to the full product. Conversely disjoint sets of independent variables give genuine independence.

It remains to prove that exactly the listed primes are essential, and that shared essential primes imply a shared independent coordinate. If q divides r_i, set both A and B to have sufficiently high valuations at all other prime divisors, but q valuation too low for r_i. Both L_i are then zero and the event fails (s_i≥1 and p_i≠5). Raise both q valuations to the maximum to make the event true. These choices are in the actual support: at two choose the common parity and compatible higher valuations, and at odd primes all valuations are independent. Thus every q|r_i is essential.

The tame order r_i is prime to p_i by §10. For r_i>2, the pair A,B can be chosen with A satisfying all tame divisibilities and B missing at least one: if an odd prime divides r_i choose B not divisible by that prime; otherwise 4 divides r_i and choose v_2(B)=1 with A sufficiently even. Therefore the relevant local threshold becomes d_i+v_{p_i}(A)≥s_i. It depends nontrivially on p_i exactly when h_i>0. When h_i=0, all thresholds D_i(t) contain no p_i. When r_i≤2 with p_i≠5, simultaneous tame divisibility is automatic for r_i=1, or follows from equal parity for r_i=2. In the tame class satisfying it, the pair threshold reduces to v_{p_i}(A)+v_{p_i}(B)≥s_i−2d_i. Hence p_i is essential exactly when s_i>2d_i; when that fails the event depends only on the tame residues. At p_i=5 the same formula is v_5(A)+v_5(B)≥s_i−1−2a_i with no tame restriction. This proves the essential set identification.

At odd q the event is invariant under swapping A and B in the clipped valuation variables. Nontrivial dependence on an essential q therefore entails dependence on both independent chain coordinates at q. At two, any nontrivial dependence on the pair valuations entails dependence on U: fix all other variables where a change in the pair valuations changes the indicator. Since the indicator is increasing, its value at the pair (0,0) is then zero while a feasible pair of positive valuations gives one. Holding V_A,V_B at the latter pair's higher coordinates, changing U from 0 to 1 changes the indicator. It follows that two events sharing an essential prime share an independent essential coordinate; the strict association argument applies. Events with disjoint S_i depend on disjoint prime-coordinate blocks, hence are independent. This completes the equivalence. ∎

For an explicit counterexample to unrestricted multiplicativity, choose channels p=3 and p=7, each s=1,a=0. Actual periods r_3=2,r_7=4; the joint agreement is 3/8, while the individual product is 3/16. Both channels share the essential prime 2 (though their observation moduli are coprime). Conversely shared actual period factors need not yield strictness if a critical trace branch is saturated: the exact S_i criterion governs, not merely coprimality of actual periods.

Exact recurrence controls: 3,154 distinct pair/triple mixed-precision panels over primes {2,3,5,7,11,13,17}, s=1..4, a=0..2, global period at most 40,000, 7,100,775 actual synchronized orbit points. Literal fibre-square counts equal the exact divisor expansion at every panel; strict inequality exactly in 676 panels with intersecting essential-prime sets, equality in all 2,478 others. Multiplication was in the integral golden basis, g=(2,3); independently the coordinate valuation of g^r−1 modulo p^5 determines d before adding a. Independent analytical review passed; separate exhaustive exact synthetic residue replay over 37,503 parameter pairs (19,518 strict, 17,985 equal), including dyadic and ramified cases, agreed with the essential-prime criterion. These finite checks are corroboration, not substitutes for the universal proofs. The native arithmetic supplier covers local pair transforms but not this multi-prime assembly, exact joint law or positive association, so these remain written-proof results.

## 追加锚（本行以下为增补区）

## 12. Arbitrary observation graphs: exact synchronized golden trace agreement via signed prime-power forests

**Question (recorded before replay).** Section 11's two synchronized exponents allow multiple prime channels on a single pair. Can the actual golden trace agree simultaneously on an arbitrary (possibly disconnected, cyclic or nonuniformly labelled) finite observation graph of many exponents, and exactly when does independent-edge multiplication fail? Candidate first recorded internally before exact finite replay. This is finite Lucas arithmetic, not WSS existence, a worldwide-priority claim, or an application to security. Actual D5 supplier is SynchronizedTraceRectangles.lean, PR #47708 merge 787d28addf0e77188f0fce35df323c589e000428, theorem rectangle_card_exact (two signed edges on two vertices); Section 11 written PR #1398 merge 1fa443aaaf32341bf80b4ae8ae1ed83285c031e1; book example-primer/en/ch02-lucas.md at f6088dc1c23fa4e534b8df6caf9f4b7d30e214c2 supplies WSS source. Organization-wide README inspection: OmegaMath dev README blob8e3284052ff5bcbb2f1b7b8bb06d22e63eee839b, RH main README blob f752bd2ee55cd6e4a992dc2ab3d85a4584656cef, source dev README blob c5590fee8760e8b66acb32bfc66f882c1a4ef0c9, book main README blob274858d80119f4309322be2650d6d13354520e80. RH is an archival theorem supplier, but this finite exact result needs no analytic RH assumption. Search of organization issues on "trace" "unbalanced" "valuation" and main PRs "synchronized" "trace" located no corresponding graph law in returned results; bounded check only. Existing WSS PRs include trace-fibre source registrations, not this assembly.

**Theorem 12.1 (exact mixed-level signed-congruence law).** Let V be a finite labelled vertex set of cardinal n, M≥1, and take any finite signed multigraph with edges (u,v,σ,d), σ∈{+1,−1}, 1≤d|M. A loop and parallel edges are permitted. Consider the literal homogeneous systems x_u=σ x_v (mod d), x∈(Z/M)^V. For each prime q|M put H=v_q(M), and let G_{q,t} (1≤t≤H+1) contain all vertices and edges whose d is divisible by q^t. A component is balanced if all closed walks have positive sign (isolates are balanced). Let
- b_{q,t} be the number of balanced components of G_{q,t};
- c_{2,t} be the number of components of G_{2,t} which contain no unbalanced component of G_{2,t+1} (thus c_{2,H} is the total component count at final level).

Then the number of solutions is
  N = ∏_{q odd, q|M} q^{Σ_{t=1}^H b_{q,t}} · 2^{Σ_{t=1}^{v_2(M)} c_{2,t}}.
The empty product gives N=1 for M=1.

Proof. CRT handles each prime independently. In any signed connected graph modulo q^t, choose one root r and signed paths to every vertex. Every solution has each coordinate equal to ±x_r. Consistency on all edges is equivalent to no additional root restriction if balanced and 2x_r=0 otherwise: positive closed walks impose nothing; a negative one forces x_r=−x_r; this also suffices because any edge inconsistent with the chosen path signs is such a walk. For odd q, 2 is a unit. Starting with the unique residue modulo q^0, lift any solution from level t−1 to t, keeping the weaker constraints at their levels and imposing G_{q,t} at current precision. Each G_{q,t} component is contained in a component of G_{q,t−1}; the existing residues already satisfy all its relations mod q^{t−1}. A balanced component therefore has q root-bit choices, each giving unique signed values throughout the component. An unbalanced component forces root and all coordinates zero mod q^t; its earlier residues are already zero because its containing lower-level component is unbalanced too (for t=1 this is automatic). Each such component has exactly one choice. This proves the odd factor; constraints of earlier levels depend only on earlier prefixes.

For q=2 the same lifting without anticipation is false. Define a level-t prefix as admissible if it satisfies all original constraints truncated at length t and additionally all its coordinates vanish modulo 2^t on every G_{2,t} component containing an unbalanced G_{2,t+1} component. This extra condition is necessary for a full solution: a negative closed walk at length t+1 gives 2x_r=0 mod2^{t+1}, hence zero mod2^t throughout that subcomponent, and G_{2,t} propagates the zero to its containing component. At t=0 the sole prefix is admissible. At step t, each G_{2,t} component has the relevant mod2^{t−1} relations from the preceding prefix. If the component is unbalanced, every one of its earlier residues is zero by the preceding lookahead condition on its containing G_{2,t−1} component, and both lifts 0 or 2^{t−1} satisfy sign consistency. If balanced, a single root residue lifts in two ways and determines all others by the signed paths. If the level-t component is anchored by an unbalanced G_{2,t+1} component, it is itself unbalanced (because the same negative walk exists at t); its previous residues are zero and only the all-zero lift is allowed by the new extra condition. Thus each unanchored component gives two lifts and each anchored one exactly one; every choice is independent between components and preserves weaker constraints. This proves the dyadic factor by induction, and at t=H all lookahead conditions vanish, so exactly literal solutions are counted. ∎

In the two-vertex/two-edge rectangle of §11, at q odd the number of free components summed over t is 2H−v_q(D)−v_q(E); at two with both divisors even there is one additional bit because the last common level permits the order-two root. Otherwise there is no additional bit. Hence Theorem 12.1 specializes exactly to the frozen rectangle cardinal supplier. In particular simply using balanced-component count also at two is wrong: two vertices supporting parallel plus/minus edges of common divisor 2^H produce 2 solutions modulo 2^H, not 1.

**Theorem 12.2 (full observation graph law).** Now use any finite collection of Section 11 arithmetic channels as edge labels. Repeated channels, different precisions for the same prime, and disconnected graphs are permitted. Let vertex exponent variables k_v be iid uniform modulo the lcm M of all actual channel periods. For edge e with channel i(e), denote A_e=k_u−k_v and B_e=k_u+k_v, n_e and D_e(t) as in §11.1. An agreement on e is the disjoint shell sum over j_e=0,…,n_e:
 (1_{D_e(j_e)|A_e}−1_{D_e(j_e+1)|A_e}) · 1_{D_e(n_e−j_e)|B_e},
 omitting the subtraction at the last j_e.
For every e, select 0≤j_e≤n_e and ε_e∈{0,1} (ε=0 when j=n). Construct a signed multigraph by replacing edge e by a positive edge with divisor D_e(j_e+ε_e) and a negative edge with divisor D_e(n_e−j_e). Write N(j,ε) for Theorem 12.1's exact literal congruence count. The joint agreement probability on the whole observed graph is exactly
 (1/M^n) Σ_(j,ε) (−1)^{Σ_e ε_e} N(j,ε).
Proof: multiply the literal shell indicators; each term contributes homogeneous signed-divisibility constraints precisely in the form of Theorem 12.1. No assumption of pairwise/cross-prime independence or a new orbit period is needed. This covers multiple samples agreeing under multiple channels by labelling their root-star or complete graph edges. It computes joint probabilities using polynomial signed-component traversals per expansion term, not enumeration of the M^n exponent array; the number of shell terms itself may grow exponentially in the number of observation edges. ∎

**Corollary 12.3 (sharp single-channel edge-factorization criterion).** For a connected simple graph with n≥2 and m edges, all edges labelled by a single fixed channel, write P_j>0 for the probabilities of its actual trace fibres. Let C=Σ_j P_j², with support size ≥1. Entire graph agreement has exact probability Σ_j P_j^n, independent of graph shape, by transitivity. For n≥3, Jensen applied to the random variable P_J under Pr(J=j)=P_j and strictly convex function x^(n−1) gives Σ P_j^n≥C^(n−1), with equality iff all positive fibre masses are equal. Since a connected graph has m≥n−1, Σ P_j^n≥C^m; for C<1 every cyclic graph is strictly greater than C^m; for a tree with n≥3 equality holds exactly for uniform fibre masses. For n=2 simple connected m=1 equality always. For a deterministic channel C=1 equality always. This is a sharp obstruction beyond §11 prime dependence: even a single prime with an acyclic observation graph may produce non-product edge agreement. For the actual p=7,s=1,a=0 channel, g=(2,3), traces 2,0,5,0 modulo7 (period4), hence masses (1/4,1/2,1/4), C=3/8, two-edge path agreement 5/32 versus independent product 9/64. For actual p=3,s=1,a=0 channel period2 with traces 2,1, masses (1/2,1/2), triangle agreement 1/4 versus 1/8. The independence obstruction is an exact arithmetic incidence-graph effect, not a statement on WSS prime existence.

**Exact replay:** 1,568 signed multigraph panels (1,008 dyadic, 560 odd, of which 560 composite even), 12,665,296 literal residue assignments, arbitrary repeated edges and loops, mixed prime divisors, plus 190 actual golden trace observation graph panels (181 with distinct-prime labels), 1,814,037 literal exponent assignments, 24 distinct actual prime/power/precision channels. All matched exact graph-component and shell laws. Source replay JS independently evaluates golden recurrence multiplication and Fibonacci modular thresholds. Stored companion portable /agent_notes/dec28c-wss-graph-trace-replay.js. This is written proof and exact arithmetic control only pending independent review/native formalization.


## 追加锚（本行以下为增补区）

## 13. Primary golden Kummer tower: exact wild ramification filtration and discriminant

**Library-first scope (recorded before controls).** This is the local, *primary* golden-unit radical, not the secondary compact-support class of [#39202](https://github.com/the-omega-institute/trureturing/issues/39202), which remains open. The protected dev at inspection was f3cb248c5cc4aefa41fdbecd1a3e9f123e7e8b6b; actual [GoldenCyclotomicDescent](https://github.com/the-omega-institute/trureturing/blob/f3cb248c5cc4aefa41fdbecd1a3e9f123e7e8b6b/D5/S3/Arith/CyclotomicFields/GoldenCyclotomicDescent.lean) blob c585af025d4a2ab76cf7f18bbe0600130226533d, notably tame_fixed_torsion and commuting-tame radical cancellation of #46914, supplies the prior cyclotomic descent and splitting law. Its paper theorem identifies the full prescribed-twist unramified quotient, not the complete ramification groups of a nonsplit primary radical. This volume's §8.2, §8.4 prove coefficientwise lift depth for actual g=phi^4; §12 and #47731 concern trace readout and do not compute local radical-field ramification. Book example-primer/en/ch02-lucas.md at current main blob e4f61e257a32e430fdd2d5f33c9e4005daf77ea5 supplies literal golden arithmetic. Search of org PRs for "WSS Kummer", "golden ramification Kummer" and "radical upper ramification", and issues "golden ramification break" found #46914, #39202 (secondary), and other norm/cyclotomic projects, but no returned exact all-depth primary filtration. The classical rational local case is prior art: F. Viviani, [Ramification groups and Artin conductors of radical extensions of Q](https://doi.org/10.5802/jtnb.470), JTNB 16 (2004), §5. The present application and a short discriminant-inversion proof work directly for the actual unramified split or inert golden local field; do not assert worldwide novelty of ramification theory, WSS existence, or any consequence of RH.

### 13.1. Setup and exact reduction

Fix an odd prime p≠5. At any place v above p in K=Q(sqrt(5)), let F=K_v, a finite unramified extension of Q_p of degree one (split) or two (inert). Write phi=(1+sqrt(5))/2 and d=v_p(F_{p−(5/p)}), where v_F(p)=1. From the Binet identity / #46914 depth calculation, the principal-unit part u of phi has v_F(u−1)=d. More explicitly, writing phi=omega u with omega Teichmüller, the tame residue exponent q=p−(5/p) gives phi^q≡(5/p) modulo p, and
  phi^q−phi^(−q)=sqrt(5) F_q
shows v_F(phi^q−(5/p))=v_p(F_q), since phi^q+(5/p) and sqrt(5) are units. The Teichmüller value omega^q equals (5/p), so odd prime-to-p q preserves v_F(u−1). At split local places the same depth holds by conjugation and norm(phi)=−1. The depth is finite, since phi is not a root of unity.

Put B_n=F(mu_{p^n}) for n≥1, and L_n=B_n(phi^(1/p^n)); the choice of radical root does not affect L_n. The finite unramified local field identity log:1+pO_F≃pO_F (p odd) gives v_F(log u)=d. Thus there is v_0∈1+pO_F with log(v_0)=p^(1−d)log u and v_F(v_0−1)=1, and u=v_0^(p^(d−1)). The prime-to-p Teichmüller group allows all p^n-th roots of the torsion part in F. If n≤d−1, L_n=B_n, since the principal part has a p^n-th root in F. If n≥d, write m=n−d+1. Then L_n=B_n(theta_m) with theta_m^(p^m)=v_0. Indeed theta_m is one appropriate radical after accounting for the known torsion root, and any choices differ by roots of unity already in B_n. Put m=max(0,n−d+1) generally; m≤n.

The polynomial (1+X)^(p^j)−v_0 is Eisenstein at p for every j≥1: its constant has valuation exactly one, all intermediate binomial coefficients are divisible by p, and it is monic. Consequently T_j=F(theta_j), theta_j^(p^j)=v_0, is totally ramified of degree p^j; theta_j−1 is a uniformizer and O_{T_j}=O_F[theta_j−1]. The derivative is p^j theta_j^(p^j−1), giving different exponent (normalized in T_j) and discriminant exponent (in F) exactly j p^j.

One can choose compatible theta_j=theta_m^(p^(m−j)). Since v_0 is not a p-th power in F, it is not a p-th power in any abelian extension B_n/F: otherwise there is a root theta_1∈B_n, so the degree-p field F(theta_1)/F is Galois by abelianness. The irreducible polynomial X^p−v_0 then splits there and forces mu_p⊂F(theta_1), incompatible with [F(mu_p):F]=p−1 not dividing p. Kummer theory over B_n (which contains mu_{p^m}) therefore gives [L_n:B_n]=p^m: a smaller cyclic radical degree would force theta_m^(p^r)∈B_n for some r<m, giving a p-th root of v_0 there. Thus T_m and B_n are linearly disjoint over F, and for m>0 their splitting field L_n/F has the exact affine Galois group
  G=(Z/p^m,+) ⋊ (Z/p^n)^×,
with action by multiplying modulo p^m. Writing (b,c) sends theta_m to zeta_{p^m}^b theta_m and zeta_{p^n} to zeta_{p^n}^c. Composition is (b,c)(b',c')=(b+cb',cc'). The splitting uses cyclotomic automorphisms fixing theta_m, legitimate by the just-proved degree equality. The commutator of (0,2) with any translation (b,1), using odd p, is (b,1); hence the full translation group H lies in [G,G]. Every residue-field quotient of G is abelian, so inertia contains H. Its quotient extension factors through B_n/F, which is totally ramified; the entire L_n/F is therefore totally ramified. This proves total ramification without assuming a compositum of totally ramified fields is generally totally ramified.

### 13.2. Discriminant inversion determines all upper radical breaks

Let m>0. For any real upper-numbering parameter u>0, write N=G^u, a normal subgroup. Let its translation intersection be p^{h(u)} Z/p^m, with integer 0≤h(u)≤m. The normal subgroup necessarily splits by these actual affine coordinates. Indeed the commutator [(0,2),(b,c)] is (b,1), so (b,c)∈N implies (b,1)∈N and then (0,c)∈N. Thus
  G^u = p^{h(u)} (Z/p^m) ⋊ C^u,
where C=Gal(B_n/F), using upper-numbering quotient compatibility. Normality under translation (1,1) also gives [(1,1),(0,c)]=(1−c,1), so every c∈C^u is 1 modulo p^{h(u)}. These are literal normal subgroup facts, not a presumed ramification chart.

The permutation representation on the p^j roots of X^(p^j)−v_0 (j≤m) identifies its root set with Z/p^j, via theta_j and zeta_{p^j}. The N-orbits are exactly the residues modulo p^{min(h(u),j)}: the translation subgroup traverses each class, and C^u acts trivially on those residues. Hence the fixed dimension is p^{min(h(u),j)}. At u=0 inertia is G (total ramification), acting transitively.

Define b_l for 1≤l≤m as the supremum of upper u≥0 for which h(u)<l; since G^u eventually vanishes these are finite nonnegative and nondecreasing. Values at isolated break endpoints do not affect integrals. In particular h(u) is the number of b_l strictly below u, away from endpoints. By the standard conductor-discriminant formula for a permutation representation and the upper-numbering integral of its Artin conductor,
  j p^j = (p^j−1)+ integral_0^infty (p^j−p^{min(h(u),j)}) du.
The left side is the *already computed* literal Eisenstein subfield discriminant, not a conjectured Galois discriminant. Since
  p^j−p^min(h,j) = sum_{l=1}^j (p−1)p^{l−1} 1_{h<l},
we obtain the triangular exact equations
  j p^j − (p^j−1) = sum_{l=1}^j (p−1)p^{l−1} b_l.
Subtract consecutive rows, using the empty row at j=0, and cancel p^{j−1}(p−1). This forces
  b_j=j−1+1/(p−1), 1≤j≤m.
In particular all breaks are distinct; no extra drops are possible. The complete upper-numbering Galois filtration over F is this translation profile together with the established cyclotomic one: on i−1<u≤i (1≤i≤n−1), C^u=1+p^i (mod p^n), and C^u=1 for u>n−1; at zero use C itself. This specifies all groups, including m=0 the ordinary cyclotomic extension. The proof reconstructs the entire radical filtration from the sequence of nonnormal subfield discriminants; it does not need explicit full splitting-field uniformizers.

### 13.3. Intrinsic relative upper breaks and exact discriminants

For H=Gal(L_n/B_n) the subgroup-relative Herbrand reparametrization is v=psi_{B_n/F}(u). This can be checked from the composition identity phi_{L_n/F}=phi_{B_n/F}∘phi_{L_n/B_n} and intersection compatibility in lower numbering. On 0<u≤1 slope of psi is p−1, and on i−1<u≤i its slope is (p−1)p^{i−1}, also using i=n beyond the final cyclotomic jump; since j≤m≤n, at b_j only this explicit interval is used. Hence
  psi_{B_n/F}(j−1)=p^{j−1}−1,
  psi_{B_n/F}(b_j)=p^{j−1}−1+(p−1)p^{j−1}/(p−1)=2p^{j−1}−1.
Thus the relative cyclic group of order p^m has *all* upper jumps precisely
  1, 2p−1, 2p²−1, …, 2p^{m−1}−1.
They are independent of the amount of added cyclotomic depth n except for the number m of active radical layers. Every character of exact order p^j has conductor exponent 2p^{j−1}. This is the exact full conductor hierarchy, not just an indicator of nonsplitting. The lower jumps are 1+2p(p^{2j−2}−1)/(p+1), j=1..m, by summing the upper-to-lower changes with index p^{i−1}. The relative discriminant exponent (in B_n) equals the sum of all nontrivial character conductors:
  D(L_n/B_n) = sum_{j=1}^m (p^j−p^{j−1})*2p^{j−1}
               = 2(p^{2m}−1)/(p+1).
For m=0 this is zero. Since all residue extensions are trivial, discriminant transitivity and the cyclotomic different give
  D(L_n/F) = p^m p^{n−1}(n(p−1)−1) + 2(p^{2m}−1)/(p+1).
Every expression is an integer. The exact d dependence is m=max(0,n−d+1): the first nonsplit cyclotomic radical level is n=d, where the relative cyclic degree is p and conductor is two. The first and only change at n=1 corresponds to d=1 versus d≥2, the ordinary versus exceptional WSS lift. This complements #46914's full unramified quotient by identifying the entire *ramified* primary tower that its splitting law leaves outside. It is not a proof that any WSS prime exists or that no such prime exists. The analogous unit reduction and ramification proof work for any finite unramified F/Q_p and any unit of finite principal depth d; at p=2 or ramified F the Eisenstein/log argument here does not assert the same formulas.

**References and evidence.** Use classical local-field Kummer duality, upper numbering quotient/subgroup Herbrand functions, and the conductor-discriminant identity for permutation representations (Serre, Local Fields, Ch. IV and VI). Compare Viviani 2004 §5 for rational radical extensions, which is prior literature; the proof above isolates the elementary affine-normal-subgroup and triangular discrimination reconstruction specifically for the golden-primary unramified setting. Native candidate below concerns only the exact affine-coordinate and triangular arithmetic endpoints, not the full local field theory. The source result is written. Exact finite verification appended after replay is only corroboration of the algebra, not independent ramification field computation.

Exact arithmetic replay (portable JS companion the separate exact replay.js): 24 independent Bareiss discriminant/resultants of literal degree-p^j Eisenstein translates, 98 (p,n,m) profiles including m=0, 28,821 literal affine subgroup members, 115,284 conjugation/normality tests, 105,053 affine actions on actual finite root sets, 665 interval-permutation conductor rows, 140 triangular inversions and relative Herbrand/lower-jump checks, 98 relative-character/different/absolute-transitivity identities all pass. These are exact integer group/arithmetical controls, not a computed valued-field certificate. Native arithmetic candidate: actual Lean 4.35 via stdin with existing compiled Mathlib; nine theorem endpoints scale_two_commutator, translated_multiplier_commutator, affine_coordinate_split, multiplier_forces_translation, discriminant_row_inverts, cyclotomic_herbrand_prefix, relative_radical_jump, relative_discriminant_closed, character_discriminant_summand, compiled EXIT0 (no warnings) and all axioms subsets of standard3. The entire valued-field theorem remains written (not Lean), not a WSS existence solution. Canonical freeze and formal admission are separate steps.
Literature check: the explicit upper jump locations of Viviani's Theorem 5.8 (JTNB 16 (2004), p.803) for the rational depth-one-unit case are exactly j−1+1/(p−1), alternating with integer cyclotomic jumps; directly inspected the PDF theorem. Thus the primary golden result is a specialization/generalization to the unramified degree-two completion with exact WSS depth and a shorter discriminant-row derivation, not a novel assertion of the rational filtration.

Independent mathematical review verified depth descent, Kummer group and Herbrand normalizations; separate exact 301 primes and 540 profiles with 6,060 interval integrations PASS. Native scope is affine and conductor arithmetic only; it does not formalize the local fields or mixed-modulus Galois group.

## 追加锚（本行以下为增补区）

## 14. Inert golden versus uniformizer false-Tate tower: exact mixed ramification and no conductor cancellation

**New follow-up question.** Section 13 determines the entire primary golden radical filtration over the cyclotomic base. The actual WSS project secondary can live over a false-Tate uniformizer radical (#39202; separate compact-support scalar not evaluated here). Does passing from that cyclotomic base to the actual uniformizer tower erase some primary golden conductors, especially at coincident upper jumps? We compute the exact mixed filtration at every inert prime. No secondary-value or WSS existence claim. This is a genuine continuation of §13 and #46914's tame-injectivity criterion, with Viviani's 2004 rational pure unit and pure uniformizer filtrations as prior literature (DOI 10.5802/jtnb.470; §§5–6). The contribution is the actual golden/false-Tate composition, including the noncancellation despite equal conductors, with exact depth d. Current org search "golden false-Tate primary upper conductor" returned no matching result; #39202 addresses a different secondary grade, not this primary tower.

Fix p odd, p≠5, such that F=Q_p(sqrt(5)) is unramified quadratic (the inert case (5/p)=−1). Continue B_n, d, m=max(0,n−d+1), primary L_n/B_n from §13 and put P_n=B_n(p^(1/p^n)), E_n=P_n L_n. The finite extension E_n/B_n has the exact Galois group C_{p^n}×C_{p^m}: the first coordinate restricts to P_n, the second to L_n. These are actual local radicals of p and phi, not independent placeholders. Here is the proof.

Restriction F×/F×^{p^n}→B_n×/B_n^{p^n} is injective. Indeed if x=z^{p^n} in F for z∈B_n, choose a generator s of Gal(B_n/F), acting as exponent a on the roots of unity, with a−1 invertible modulo p^n (odd p). Then sz/z=ζ∈mu_{p^n}; multiply z by an appropriate root of unity η so that sη/η=ζ^(-1), leaving zη fixed in F and (zη)^{p^n}=x. This is the literal field application of #46914 (GoldenCyclotomicDescent.tame_torsion_correction). In F×/F×^{p^n} the class of p generates the full valuation factor of order p^n, whereas phi generates a unit class of exact order p^m by §13; thus their generated subgroup is the direct product with no relation. Kummer duality over B_n gives the stated product Galois group H. When m=0 no golden radical is active.

### 14.1. Pure uniformizer calibration

First compute P_n/F. The degree of p^(1/p^j) over F is p^j by its Eisenstein polynomial, and it has different/discriminant exponent (j+1)p^j−1, since the derivative is p^j theta_j^(p^j−1) and theta_j is a uniformizer. Its p-th root field cannot be abelian over F by the same p−1 obstruction as §13. Thus its normal closure P_n/F has exact affine group C_{p^n}⋊(Z/p^n)^× and is totally ramified, using the same tame commutator and residue-quotient argument of §13. The affine permutation discriminant equations now read
  (j+1)p^j−1−(p^j−1)=j p^j=sum_{l=1}^j(p−1)p^{l−1} b_l^(p).
Consecutive subtraction yields b_j^(p)=j+1/(p−1) for j=1,…,n. This agrees with the depth-one uniformizer case of Viviani §6. All groups over F are this translation profile with the same cyclotomic integer breaks. For P_n/B_n, with quotient-relative upper change psi_{B_n/F}, the cyclic jumps are
  U_i=2p^i−1 for 1≤i<n,
  U_n=(p+1)p^{n−1}−1.
For i<n, b_i lies one fractional step above integer i and below the next integer; the slope of psi on that interval is (p−1)p^i. For i=n, it is beyond the final cyclotomic break so the slope is constant (p−1)p^{n−1}; evaluating at n+1/(p−1) produces the exceptional last formula. Both formulas give U_n=p at n=1. The elementary valuation of the uniformizer is essential; copying the unit profile from §13 would give incorrect jumps.

### 14.2. Exact product filtration, including coincident jumps

Let τ be the nontrivial automorphism of F/Q_p, extended to B_n fixing all cyclotomic roots of unity (possible because F/Q_p is unramified and Q_p(mu_{p^n})/Q_p totally ramified). Since τ(p)=p and τ(phi)=−phi^{-1}, with −1 an odd p^n-th power, the compositum E_n is stable and τ extends to it. Conjugation by any such lift acts on H=C_{p^n}×C_{p^m} as
  τ*(x,y)=(x,−y).
Indeed comparing the Kummer action on chosen roots gives the plus sign for the uniformizer and minus sign for the golden unit; cyclotomic roots are fixed by τ. This formula is independent of lift since H is abelian.

Every intrinsic upper ramification group H^u is invariant under τ, by the automorphism invariance of valuation and ramification filtration. For any (x,y)∈H^u its τ mate (x,−y) also belongs. Their sums and differences give (2x,0) and (0,2y), so each projected coordinate separately belongs by multiplication by an integer inverse of two on the finite p-primary group. Hence *each* upper group is exactly the product of its projections. Upper-numbering quotient compatibility identifies these projections with the actual ramification groups of P_n/B_n and L_n/B_n. Therefore
  Gal(E_n/B_n)^u = Gal(P_n/B_n)^u × Gal(L_n/B_n)^u
for all real u, including u=0 (both pure inertia groups are full, so E_n/B_n is totally ramified). This is not a generic independent-ramification statement; it uses the actual opposing reflection signs. In particular even when the uniformizer character of exact order p^i and golden character of exact order p^(i+1) have equal conductor, there is no cancellation.

An additive character of the product H is a pair of cyclic characters, and its conductor exponent is the maximum of the pure coordinate conductors; the trivial character has conductor zero. For the uniformizer character of order p^i (i≥1), the conductor is A_i=2p^i (i<n) or A_n=(p+1)p^{n−1}; for the golden character of order p^j (j≥1), it is B_j=2p^{j−1}, from §13. Thus the full conductor-discriminant expression is finite and exact:
  D(E_n/B_n)=sum_{i=0}^n sum_{j=0}^m N_i M_j max(A_i,B_j),
where A_0=B_0=0, N_0=M_0=1, N_i=p^i−p^(i−1), M_j=p^j−p^(j−1). This already computes every inertia/upper group and every character conductor without evaluating any golden WSS prime.

### 14.3. Exact primary-golden jump shift over the uniformizer tower

The base P_n has relative inverse Herbrand function psi_{P_n/B_n}. By the product filtration, the golden coordinate H_g=Gal(E_n/P_n) intersects H^u in precisely the prior golden upper filtration over B_n, but its intrinsic upper parameter over P_n is psi_{P_n/B_n}(u) (tower composition and lower intersection). The j-th golden break over B_n is W_j=2p^{j−1}−1 for 1≤j≤m≤n. For j=1 this is 1, before the first uniformizer upper break (which is ≥p). For j≥2 it coincides exactly with U_{j−1}=2p^{j−1}−1; note j−1<n, so it never meets the exceptional last uniformizer break U_n. Integrate the corresponding uniformizer upper indices:
  psi_{P_n/B_n}(W_j)=1+2(p−1) sum_{i=0}^{j−2} p^{2i}
                   =1+2(p^{2j−2}−1)/(p+1).
The empty sum gives one for j=1. For j≥2 this follows by starting at U_1=2p−1 and adding (U_i−U_{i−1})p^{i−1}=2(p−1)p^{2i−2} through i=j−1. Thus the entire cyclic primary golden relative filtration over P_n is computed: its j-th upper jump is the expression above, and a character of exact order p^j has conductor
  C_j=2(p^{2j−2}+p)/(p+1).
In particular the first primary golden upper break remains one under uniformizer base change, but higher jumps are no longer the cyclotomic pattern 2p^{j−1}−1. The induced relative discriminant (normalized in P_n) is
  D(E_n/P_n)=sum_{j=1}^m(p^j−p^{j−1}) C_j
            = (2/(p+1))*[(p^{3m}−1)/(p²+p+1)+p(p^m−1)].
Every quotient is exact as a rational identity with integer total; the numerator p^{3m}−1 divisible by p²+p+1 and the original sum exhibits integrality. For m=0 both sides vanish. Since every residue extension is trivial, discriminant transitivity gives D(E_n/B_n)=p^m D(P_n/B_n)+D(E_n/P_n), agreeing with the direct mixed character sum. The ordinary uniformizer discriminant from its conductor list is
  D(P_n/B_n)=sum_{i=1}^{n−1}(p^i−p^{i−1})2p^i+(p^n−p^{n−1})(p+1)p^{n−1}
           =2p(p^{2n−2}−1)/(p+1)+(p²−1)p^{2n−2}.
This secondary expression is not needed to prove the filtration; it gives a closed mixed discriminant.

### 14.4. Split primes: precise limitation and a two-place theorem

At a split prime, there is generally no local quadratic involution fixing the base cyclotomic field in a single completion, so the exact product theorem above is NOT asserted at either individual split place. There is still a precise two-place noncancellation: identify the two completions with Q_p via quadratic conjugation, then the corresponding Kummer characters of a given mixed radical are χ_p+χ_g and χ_p−χ_g on the common absolute group over Q_p(mu_{p^n}). The conductor filtration is the same intrinsic local conductor filtration under the isomorphism. Because 2 is invertible in the finite p-primary coefficient group, the maximum of the two conductor exponents equals exactly max(cond χ_p,cond χ_g). Proof: each sum has conductor at most this maximum; if both were strictly lower, their sum and difference would force both doubled coordinate characters to have strictly lower conductor, impossible. If the coordinate conductors differ, both sum conductors equal the larger one by the same argument at the maximal grade. At a tie, at most one split place may have strict cancellation; this statement deliberately does not compute that individual cancellation. No assertion that the inert exact product of local ramification groups holds at split places follows.

**Meaning and boundary.** This resolves the primary golden radical's ramified hierarchy over the actual false-Tate uniformizer tower at inert primes, and the exact maximal conductor across both split places. It shows structurally how two distinct wild directions can share a jump without canceling, and gives the new base-change jump shift from the full actual d. It does not evaluate the actual secondary compact-support class at a WSS prime, prove unrestricted WSS existence, or claim the classical rank-one radical formulas as new. Written proof; any native affine/reflection and arithmetic controls must be reported separately from local-field formalization.

Exact controls: the separate evidence artifact tests 585 (p,n,m) integral profiles across p=3,5,7,11,13,17,19,23,29, n≤10, 5,940 independent pure and mixed Herbrand/triangular rows, 21,870 character conductor combinations, exact lower-different and transitivity 585/585; enumerates 57 literal subgroups of small odd additive products (27 reflection-stable exact products, 30 unstable nonproducts), matching criterion stable iff product. All PASS; not a valued-field computation. Viviani Theorem 6.5 (p.812 original PDF) directly checked: pure uniformizer upper jumps i+1/(p−1) exactly agree, hence prior classical formula is credited. Native candidate the separate evidence artifact (separate from sealed §13) actual Lean4.35 stdin compiled EXIT0 no warnings, six endpoints std3 (odd_double_recover, reflection_product, paired_sign_noncancellation, uniformizer_row_inverts, mixed_herbrand_closed, mixed_discriminant_closed). Full local-field mixed reflection and ramification theorem remains written-level; independent field-level proof review passed. No changes to §13 sealed source.
Independent review checked actual Kummer independence, involutive reflection and both relative Herbrand formulas, including 900 exact profiles, 7,280 pure and 8,060 mixed intervals, 3,640 transformed jumps, 2,860 coincident breaks and 45,490 character sums. All PASS; classical pure uniformizer formula explicitly credited, no actual valued-field Lean claim.

## 追加锚（本行以下为增补区）

## 15. Exact full-twist golden ray-character filtration at inert and split primes

**Scope and library-first record.** Section 14 treated the *local* mixed uniformizer and primary golden radical, and deliberately left the individual split-place cancellation uncomputed. Here the target is the full *global* prescribed-character ray quotient over the actual golden field, including its split anti-S-unit direction. The inspected protected dev is ae6a2bbe37909bac75d1c82ccdffcad52fb8d66d. [PrimaryGoldenRamification](https://github.com/the-omega-institute/trureturing/blob/ae6a2bbe37909bac75d1c82ccdffcad52fb8d66d/D5/S3/Arith/CyclotomicFields/PrimaryGoldenRamification.lean) blob 74cbed4ffa6c7c86cda54fa4462623d05dd9dcc8 (#47752) and [GoldenFalseTateProduct](https://github.com/the-omega-institute/trureturing/blob/ae6a2bbe37909bac75d1c82ccdffcad52fb8d66d/D5/S3/Arith/CyclotomicFields/GoldenFalseTateProduct.lean) blob a8503b40e09df71eb2c0715a816bbd94df3a6ba0 (#47756) furnish the native arithmetic and the preceding written primary/mixed filtration. [GoldenCyclotomicDescent](https://github.com/the-omega-institute/trureturing/blob/ae6a2bbe37909bac75d1c82ccdffcad52fb8d66d/D5/S3/Arith/CyclotomicFields/GoldenCyclotomicDescent.lean) blob c585af025d4a2ab76cf7f18bbe0600130226533d (#46914) furnishes tame torsion correction/invariant-class descent and the paper-level full-twist unramified quotient. The present theorem determines that character group at every symmetric ray conductor, not the full (untwisted) ray class group. Exact source volume WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md inspected blob c93a112aa3d380d413369af0f37a9ce4aec3f0c1. Book example-primer/en/ch02-lucas.md inspected main blob e4f61e257a32e430fdd2d5f33c9e4005daf77ea5 supplies literal golden arithmetic; RH archive README main blob f752bd2ee55cd6e4a992dc2ab3d85a4584656cef is relevant to analytic class-field context but no RH implication is needed for this exact calculation. Org PR/issue searches for split golden conductor, ray Kummer conductor, golden ray filtration found earlier secondary norm and descent work (not the full symmetric conductor ladder). Classical split-local conductor law is due to Coleman, not this project; see [R. T. Sharifi, Ramification Groups of Nonabelian Kummer Extensions](https://www.math.ucla.edu/~sharifi/publ/ramgps.pdf), §3 Theorem 5 (directly inspected p.5). We explicitly use this result (Coleman–McCallum reciprocity) for the Q_p completion. The new application is the actual golden global S-unit lattice and its exact ray filtration, not a priority claim for the local formula or a WSS solution.

### 15.1. Global descent and the literal anti-S-unit parameters

Let K=Q(sqrt(5)), phi=(1+sqrt(5))/2, p odd p≠5, E_n=K(mu_{p^n}), 1≤k≤n, M=p^k, d=v_p(F_{p−(5/p)}), D=d−1. Use arithmetic Artin Frobenius and the left Galois conjugation action as in #46914. Write t(g)=±1 for the action of g∈Gal(E_n/Q) on K, and c_k(g) for the action exponent on mu_M. For integer C≥0 put m_C=∏_{wp|p} wp^C in E_n (all primes above p, same exponent, normalized in each local E_n completion). Define
  H_{n,k}(C)={f:Cl_{m_C}(E_n)→Z/M additive | f(gA)=t(g)c_k(g)f(A)}.
For C=0 the ray modulus is the trivial modulus. There are no real places in E_n. A global Kummer class x∈E_n×/(E_n×)^M gives a character to Z/M after choosing a primitive M-th root: adjoining alpha=x^(1/M) makes f_x(Artin A) the exponent of Artin(A)(alpha)/alpha. The character belongs to the above Hom group precisely if the Kummer extension is unramified away from p and its local Artin conductor exponent at every wp|p is at most C. This is the usual Kummer/class-field duality for the specified ray modulus. The conductor of the cyclic extension equals its faithful Kummer-character conductor, with conductor zero for the trivial/unramified case.

As in #46914, naturality gives f_{g[x]}(gA)=c_k(g)f_x(A); hence the full twist is equivalent to g[x]=[x]^{t(g)}. Since K is disjoint from the p-power cyclotomic extension (quadratic conductor 5, p≠5), this means invariant under Gal(E_n/K) and odd under quadratic reflection. The tame torsion correction and cyclic Hilbert 90 of #46914 descend the invariant class uniquely to K×/(K×)^M. Explicitly a generator of Gal(E_n/K) has exponent a with a−1 invertible mod M; if sigma x/x=y^M, telescoping gives N(y)^M=1 with N(y) a fixed M-torsion element, hence N(y)=1; Hilbert 90 supplies the descent. If a K element becomes an M-th power in E_n, its root is corrected by tame torsion and descends to K, proving injectivity. No division by wild degree occurs.

At every prime of K away from p the cyclotomic extension is unramified, so the descended Kummer class is unramified there exactly when valuations are multiples of M: necessity follows from taking a root in an unramified extension without increasing ramification index, and sufficiency follows by removing an M-th power of a local uniformizer and using Hensel on a unit (residue characteristic prime to p). K has class number one (Minkowski bound sqrt(5)/2<2); its unit group is generated by sign and phi, as in #46914. Thus every such descended class is represented by a p-S-unit, with independent exponent coordinates modulo M, sign trivial since M odd.

At inert p there is one fixed prime, generated by p. Oddness of the class under reflection forces its p valuation to satisfy a=−a mod M, hence a=0 because p odd. Thus every possible character is uniquely represented by phi^e, e∈Z/M.

At split p choose one prime P above p, its integral principal generator pi, and the conjugate generator pibar at the other prime. Then sigma=pi/pibar has valuation +1 at P and −1 at Pbar. Oddness forces the pair of valuations to be (a,−a) mod M. The full anti-S-unit class is therefore uniquely
  x=sigma^a phi^e,  (a,e)∈(Z/M)^2.
Indeed multiplying by sigma^(−a) removes residual valuations and leaves a global unit. Conversely these classes are odd because sigma conjugates to sigma^(-1), phi to −phi^(-1), and the sign is an M-th power. Uniqueness follows first from valuations then from unit exponents. The choice of generator pi can shear the exponent labels (multiplying by a golden unit), but does not alter the ray character group or its sizes. The anti-valuation direction is essential at split primes; retaining only the global unit would lose characters.

### 15.2. Inert conductor ladder

At the inert completion B_n=K_v(mu_{p^n}), §13 (also valid with radical exponent p^k≤p^n) gives the exact conductor of phi^e. Let v_p(0)=∞ for the exponent residue, and set r=max(0,k−D−v_p(e)). The local cyclic degree is p^r. If r=0 the extension is split and conductor zero; if r>0 its faithful character has conductor 2p^{r−1}. Thus H_{n,k}(C) is the cyclic exponent subgroup
  e∈p^max(0,k−D−q(C)) (Z/M),
where q(C)=0 for C<2 and otherwise q(C)=max{j≥1 : 2p^{j−1}≤C}. Its order is p^min(k,D+q(C)). This includes the unramified result of #46914 exactly at C=0,1. Growth can occur only at the exact conductor thresholds 2,2p,2p²,…, and saturation means the full golden unit exponent module. The conductor criterion is independent of n≥k.

### 15.3. Split conductor law and individual cancellation

Identify K_P≅Q_p via the selected split place P. The local multiplicative decomposition Q_p×=p^Z × mu_(p−1) × (1+pZ_p), with logarithm, gives unique coordinates
  sigma = xi_sigma p (1−p)^c_sigma,
  phi = xi_phi (1−p)^c_phi,
where c_sigma,c_phi∈Z_p and v_p(c_phi)=D, using the Binet principal depth and v_p(log(1−p))=1. Let lambda=1−p c_sigma, a p-adic unit, and
  R=p c_phi / lambda,  v_p(R)=D+1.
For x=sigma^a phi^e, its non-torsion local coordinates are b=a and c=c_sigma a+c_phi e. The other split place, identified by conjugation with the same Q_p, negates both coordinates (the sign of phi is prime-to-p torsion), so the conductor at the two places is EXACTLY the same for this anti-S-unit class. This differs from §14.4's mixed rational p plus golden unit, where only the second sign reverses.

We use the classical explicit Coleman conductor formula for the cyclic extension Q_p(mu_{p^n},y^(1/p^n))/Q_p(mu_{p^n}), with y=xi p^B(1−p)^A, B∈Z,A∈Z_p. Put u=min(v_p(B),v_p(A)+1), delta=B−pA. Its conductor exponent is:
- (p+1)p^(n−u−1) if u=0, or u<n and v_p(delta)>u;
- otherwise 2p^(n−u) if 1≤u<n, or u=n=v_p(A)+1;
- zero otherwise.
This is [Sharifi §3 Theorem 5](https://www.math.ucla.edu/~sharifi/publ/ramgps.pdf#page=5), attributed to Coleman, including the strict cancellation condition. For radical exponent M=p^k over B_n=Q_p(mu_{p^n}), apply it to y=x^(p^(n−k)); the extension fields coincide since all p^n-th roots of unity lie in B_n. Thus use B=p^(n−k)a, A=p^(n−k)(c_sigma a+c_phi e). The torsion coordinates play no role.

Define ordered integer thresholds A_i=2p^(i−1), B_i=(p+1)p^(i−1), 1≤i≤n. They strictly interleave A_i<B_i<A_(i+1). Even when not every threshold is attained by the restricted global module, this full list brackets every possible local conductor. From Coleman:
- C<2: conductor zero iff B,A are divisible by p^n.
- C∈[A_i,B_i): conductors at most C are exactly v_p(B)≥n−i+1 and v_p(A)≥n−i.
- C∈[B_i,A_(i+1)), i<n: exactly v_p(B)≥n−i and v_p(B−pA)≥n−i+1.
- C≥B_n: every local class is allowed.
To justify the middle two equivalences explicitly, put s=n−i. At A_i a value with u≤s cannot pass: if u=s its cancellation conductor is B_i>A_i (when s>0) and its generic conductor still exceeds A_i; s=0 is the exceptional top nonunit formula, also B_n. Every u≥s+1 passes. At B_i with i<n, s≥1; one may also allow u=s with v_p(delta)>s. This union is exactly the stated pair of divisibilities: v(B)≥s,v(delta)≥s+1 imply v(A)≥s−1 and u≥s; if u=s it is the cancellation alternative, while u≥s+1 automatically has both divisibilities. No approximation to the p-adic digits is used.

Dividing the common factor p^(n−k) yields the actual global exponent subgroup in split case:

**(0) C<2.** a=0 in Z/M and e∈p^max(0,k−D) (Z/M). Order p^min(k,D).

**(A) A_i≤C<B_i.** Let s=k−i (may be negative). The exact subgroup is
  a∈p^max(0,s+1)(Z/M),   e∈p^max(0,s−D)(Z/M).
Indeed c_sigma a is automatically divisible by p^s once a is divisible by p^(s+1) when s≥0; c_phi has exact valuation D. If s<0 no c constraint is present and the asserted exponents truncate to zero. Its cyclic factors have exponents min(k,i−1), min(k,D+i); in particular the order is p^[min(k,i−1)+min(k,D+i)].

**(B) B_i≤C<A_(i+1), i<n.** If s=k−i≥0, the exact constraints are
  a∈p^s(Z/M),  lambda a−p c_phi e∈p^(s+1)(Z/M).
Equivalently, applying the shear (a,e)↦(a−R e,e), the subgroup is rectilinear:
  a−R e ∈p^(s+1)(Z/M),   e∈p^max(0,s−D−1)(Z/M).
Proof: lambda is a unit. Once a−R e is in p^(s+1), the condition a∈p^s is equivalent to R e∈p^s, precisely the e condition by v_p(R)=D+1. Conversely these conditions imply both required divisibilities. When s<0 the constraints are vacuous. Thus uniformly the cyclic factors have exponents min(k,i−1), min(k,D+i+1), and order p^[min(k,i−1)+min(k,D+i+1)]. Although the order and abstract group do not depend on the other p-adic coefficients, the embedded subgroup's mixed cancellation direction uses the exact R. This is the missing individual split cancellation arithmetic: the two local directions may cancel at Coleman levels if and only if the mixed congruence holds, not by a false product of their pure conductors.

**(top) C≥B_n.** Full (Z/M)^2. In particular, if n>k both pure directions have saturated already by A_(k+1)=2p^k; if n=k the last anti-valuation digit requires B_n=(p+1)p^(n−1). These cases use the true top uniformizer conductor, not an extrapolation of the generic formula.

The above gives not merely order but actual canonical exponent subgroups (up to the declared choice of split generator). Every member is the radical of the explicit anti-S-unit and every prescribed-character ray class element is recovered by global descent. Every transition for increasing C is literal inclusion of these exponent subgroups, with fixed root choices. We make no assertion of naive norm maps of whole ray groups at fixed C across n, since those need a modulus-contraction check.

### 15.4. Consequences and limitations

(a) At C=0 and 1 either splitting type gives *exactly* the previously proved unramified prescribed twist Z/p^min(k,D), so WSS is detected by presence of this unramified layer, not by existence of ramified characters. (b) At the rational ideal modulus p O_{E_n}, C=(p−1)p^(n−1). At inert primes this already saturates the unit exponent module (p odd implies p−1≥2). At split primes, if n>k this C≥A_(k+1) also saturates both directions. If n=k, then A_n≤C<B_n and precisely the final valuation digit is missing: abstract group Z/p^(k−1) × Z/p^k. The rational modulus p² saturates both split directions for every n≥k (2(p−1)≥p+1). Thus the ordinary rational modulus p largely erases the WSS distinction in this prescribed twist; the actual local conductor ladder identifies where it lies.

(c) At A_i→B_i for i<n the split character group can grow by at most one p-factor, precisely when D+i<k (the unit exponent in the shear chart gains one digit). At B_i→A_(i+1), it can grow by at most one p-factor, precisely when i≤k (the valuation exponent gains one digit); at the exceptional top B_n for n=k, the final valuation digit grows. Inert groups never gain at B_i. These counts follow directly from the displayed cyclic factors; no multiplicity of local conductor grades is inferred from pure cyclic towers alone.

(d) The exact nonzero ray quotients are ordinary class-field consequences of local ramification and global S-unit descent, not a WSS prime existence theorem. This is the prescribed quadratic×cyclotomic character component, not a classification of the complete ray class group or the secondary compact-support WSS class of #39202. The Coleman formula is explicitly prior classical local theory; native Lean below covers only the actual finite exponent shears/cardinality and arithmetic, not the global/local field or class-field theorems.

**Exact controls.** Portable companion dec28-16-wss-ray-character-replay.js: 636 profiles, 3,312,636 exact exponent pairs, 29,525,134 Coleman-vs-lattice membership checks, 5,326 subgroup-cardinality checks, including 578,922 actual split golden exponent pairs and 84 literal p-adic principal-coordinate lifts at 20 split primes (actual pi with norm ±p, both conjugate local coordinates checked, golden Binet depth checked). Synthetic higher D panels do not assert actual WSS primes. These replay local conductor arithmetic and exact lattice intersections; they are not class-field or ray-class numerical computations. Native candidate dec28-16-wss-GoldenRayFiltration.lean compiled actual Lean 4.35 via stdin in the existing pinned Mathlib project, EXIT0 no warnings, nine checked declarations with standard3-subset axioms: cancellation_congruence_shear, mixed_grade_shear, shearEquiv, sheared_rectangle_card, divisibleFinEquiv, divisible_fin_card, power_digit_card, ray_rectangle_count, scaled_unit_dvd. This gives literal finite integer congruence shear and finite cardinalities. The global class-field and local Coleman-theory attachment remains written, independently reviewed; no native-valued-field claim.

Independent primary-source and mathematical review PASS, including original Sharifi §3 Theorem 5 (page 5), all global descent and split anti-S-unit coordinates. Independent exact 456 profiles, 3,144 threshold counts, 14,831,208 exponent/threshold comparisons, all PASS. No WSS prime existence claim.

## 追加锚（本行以下为增补区）

## 16. Split-place primary golden filtration over the actual false-Tate tower

**Separate continuation of §§13–15 (not a replacement of the sealed global character result).** Section 14 gave the exact inert result but only two-place noncancellation at split primes: the intrinsic split relative ramification was not computed. Section 15 derives the precise Coleman local-conductor ladder for the actual split completion and its global application. Using the same classical Coleman formula (Sharifi §3 Theorem 5, p.5), we now determine all the missing split-relative primary jumps over the actual uniformizer tower. This is an application of known local conductor theory and a new precise connection between the golden depth d and false-Tate base change; it is not a result on WSS existence or the secondary class.

Let p odd, p≠5 split in K=Q(sqrt(5)), F=K_v=Q_p at one split place, B_n=F(mu_{p^n}), P_n=B_n(p^(1/p^n)), L_n=B_n(phi^(1/p^n)), E_n=P_n L_n. Set D=v_p(F_{p−1})−1 and m=max(0,n−D). The local golden principal exponent c_phi in the basis (1−p) has v_p(c_phi)=D. As proved in §14, cyclotomic restriction of F×/F×^(p^n) is injective (explicit tame root correction), and the p-valuation and golden unit classes have orders p^n and p^m with no relation. Kummer duality gives H=Gal(E_n/B_n)=H_p×H_g with H_p cyclic p^n and H_g cyclic p^m, and H_g=Gal(E_n/P_n). This decomposition is of groups, NOT of ramification groups at a split place. The dual characters are parametrized by (a,e)∈Z/p^n×Z/p^m, with Kummer radical p^a phi^e. Its local coordinates in the Coleman formula are b=a,c=c_phi e. These are the actual local coordinates, not a surrogate pair of unrelated cyclic representations.

### 16.1. Exact intersection filtration from projected character annihilators

For integer C≥0 let F_C be the subgroup of dual characters with conductor exponent at most C. Every nontrivial local character here has positive conductor by Coleman (zero would force b,c divisible by p^n, trivial in these exponent coordinates); hence E_n/B_n is totally ramified. By local reciprocity and upper numbering (or the conductor identity for abelian characters), for integer C≥1, F_C is the annihilator of H^C: a character is trivial on H^C iff its last upper break is at most C−1. For the cyclic subgroup H_g we have the exact finite abelian dual identity
  Ann_{H_g}(H^C∩H_g)=res_{H_g} F_C.
Proof. Restrictions of F_C vanish on the intersection. Conversely a character on H_g trivial there factors through the image of H_g in H/H^C, and any character on that image extends to H/H^C because Q/Z is divisible (for finite groups this follows directly by adjoining one cyclic coset generator at a time and choosing a root of its value). Thus it is a restriction of a character trivial on H^C. We use Q/Z-valued characters; all have exponent dividing p^n, so this is precisely the available Kummer dual after choosing a compatible root system.

By the explicit Coleman threshold divisibilities in §15, put A_i=2p^{i−1}, B_i=(p+1)p^{i−1}. In the coordinates b=a,c=c_phi e:
- At A_i≤C<B_i, the constraints are p^{n−i+1}|a and p^{n−i}|c_phi e, so the projection to e is exactly p^max(0,m−i)·Z/p^m. If m=0 this is trivial; when D≥n it is trivial as well.
- At B_i≤C<A_(i+1), i<n, the constraints are p^{n−i}|a and p^{n−i+1}|a−p c_phi e. Such an a exists precisely when p^{n−i}|p c_phi e, i.e. p^max(0,m−i−1)|e; one can choose a≡p c_phi e in Z/p^n. Thus the projection equals p^max(0,m−i−1)·Z/p^m.
- For C<2 the projection is trivial, and at C≥B_n it is full.
These facts, together with exact annihilator restriction, imply that the intersection H^u∩H_g drops one cyclic level at B_n-upper break values
  T_1=1,
  T_j=B_(j−1)−1=(p+1)p^{j−2}−1 for 2≤j≤m.
Indeed the first projected character of golden order p appears at conductor A_1=2. The order p^j projection for j≥2 first appears at B_(j−1); previous A_(j−1) has only order p^(j−1). Because m≤n, index j−1 is always <n. These give every drop, with no hidden assumption of product ramification. In particular the first higher split-relative intersection break differs from the pure golden B_n break because of actual mixed-conductor cancellation.

### 16.2. Relative upper jumps over P_n

For the uniformizer tower P_n/B_n, §14 computed its upper breaks U_i=2p^i−1 for 1≤i<n and U_n=(p+1)p^{n−1}−1. Let ψ=ψ_{P_n/B_n} be its inverse Herbrand function. Lower intersection and tower composition give the intrinsic upper groups of H_g over P_n by reparametrizing H^u∩H_g at ψ(u). Therefore its j-th relative upper break is V_j=ψ(T_j).

Since T_1=1<U_1, V_1=1. For j≥2, T_j lies strictly between U_(j−2) and U_(j−1), with U_0=1 used as a harmless reference point before the first actual break. All involved indices are <n. At U_(j−2), §14's ordinary upper-index sum gives
  ψ(U_(j−2))=1+2(p^{2j−4}−1)/(p+1)
(including j=2 with ψ(1)=1). Between U_(j−2) and U_(j−1), ψ has slope p^{j−2} (for j=2 it has slope one). The distance T_j−U_(j−2) is (p−1)p^{j−2}. Hence the complete split relative upper sequence is
  V_1=1,
  V_j=1+2(p^{2j−4}−1)/(p+1)+(p−1)p^{2j−4}, 2≤j≤m.
The faithful character of exact golden order p^j over P_n has conductor V_j+1. The first higher break, if m≥2, is p, strictly smaller than the inert first higher break 2p−1 of §14. In general the exact inert-minus-split gap for j≥2 is
  [1+2(p^{2j−2}−1)/(p+1)]−V_j=(p−1)p^{2j−4}>0.
This quantitative separation is structural and universal for each active layer; it is not a numerical observation or a statement that the original WSS depth differs between split and inert (d controls the number of layers).

For m≥1 the relative discriminant exponent is
  D(E_n/P_n) = 2(p−1)+sum_{j=2}^m (p^j−p^{j−1}) (V_j+1).
Since V_j+1=[(p²+1)p^{2j−4}+2p]/(p+1) for j≥2, summing gives
  D_split(E_n/P_n) = 2(p−1)
       + [p(p²+1)(p^{3m−3}−1)/(p²+p+1)+2p²(p^{m−1}−1)]/(p+1).
For m=0 the extension is trivial and the discriminant exponent is zero. The sum form exhibits integrality; the closed form follows from geometric series. Discriminant transitivity yields D(E_n/B_n)=p^m D(P_n/B_n)+D(E_n/P_n), with the ordinary P_n formula of §14. Thus the entire primary relative filtration previously known only in the inert reflection-separated setting is now also exact at split primes, with a distinct and explicit staircase. No reflection argument at a single split place or assertion of worldwide novelty is used.

**Boundary.** All field attachment here is written. The classical Coleman exact rank-two local formula is the cited input, not proved anew. The theorem closes the relative primary golden false-Tate split-profile gap left in §14.4; its arithmetic depends only on p,n,d because c_phi divided by p^D is a local unit, and arbitrary such a unit changes labels but not projection sizes. It does not evaluate a secondary Kummer cocycle or prove WSS existence; no new actual exceptional prime is claimed.

Exact arithmetic replay dec28-16-wss-split-false-tate-replay.js: 378 (p,n,m) profiles, 6,700,310 literal Coleman dual-character actions, 718 exact projected subgroup tests, 1,155 relative Herbrand rows, 840 strict inert-minus-split gaps, 378 direct conductor sums/discriminant transitivity checks, all PASS. They check character arithmetic, not actual local field computation. Separate native dec28-16-wss-GoldenSplitFalseTate.lean: genuine prior import GoldenFalseTateProduct.mixed_herbrand_closed, exact projected-lattice existence, split-break closed form, inert-split gap, first higher split jump, discriminant sum. Actual Lean4.35 stdin EXIT0 no warnings, five theorem endpoints standard3 subsets. Complete field/Kummer/Artin attachment remains written level independently reviewed, not native. Prior sealed §15 files unchanged; this is a distinct follow-up.

Independent mathematical review PASS: projected dual annihilator, strict Coleman steps, actual uniformizer tower Herbrand function and discriminant transitivity. Independent 132 profiles, 286,788 Coleman computations, 2,628 minimum-lift projections, 128 piecewise Herbrand rows, 132 mixed conductor sums; all PASS. The intrinsic local primary split-relative profile gap is closed, not the WSS prime existence problem.

## 追加锚（本行以下为增补区）


## 17. A single signed reciprocal measure controls every golden WSS depth and its p-adic L-series

**Repository-first attachment and scope.** This is a distinct continuation of the sealed §§13–16, on actual protected trureturing dev c27107f33f45fef3d47a3b3b76b623fb7a3422d4, source-theories dev WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md blob 1c3537732b6f35d51fe0317aaa05390f2a438d66. Native #47773 GoldenRayFiltration and #47775 GoldenSplitFalseTate and written #1417 §16 checked; #46914 GoldenCyclotomicDescent gives exact unramified full-twist subgroup, its transition maps and anti-ray torsion. The actual golden fixed-unit histogram in the source volume opened by #1368 and prior §§13–16 use d=v_p(F_{p−(5/p)}). Searches for WSS + Bernoulli, p-adic L, L-function and Kummer congruence found no corresponding open native/source PR; #46914 includes regulators and class theory but no analytic moment or zero relation below. This new bridge attaches all depth-dependent class/ramification structures to one exact signed measure, not to digit fitting, numerical prime search, or an asserted consequence of RH.

Let p be any odd prime other than 5, χ_5(a)=(a/5) the primitive even quadratic Dirichlet character, χ=χ_5(p), q=p−χ, d=v_p(F_q)≥1, D=d−1. Let L_p(s,χ_5) denote the Kubota–Leopoldt normalization with L_p(1−n,χ_5)=(1−χ_5(p)p^{n−1}) L(1−n,χ_5) for positive multiples n of p−1. This is a p-adic analytic function, not the complex Dirichlet L-function.

### 17.1 Exact normalized analytic identity, with sharp first correction

Choose a primitive fifth root ζ and choose the embedding √5=ζ+ζ^(-1)−ζ²−ζ^(-2), i.e. its quadratic Gauss sum. The classical p-adic L-value formula (Claus Fieker and Yinan Zhang, *An application of the p-adic analytic class number formula*, LMS J. Comput. Math. 19 (2016), Theorem 2.2, DOI: 10.1112/S1461157016000097, [publisher PDF p.2](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/5AF6C8AA639096F737C10056CA814DB9/S1461157016000097a.pdf#page=2)) gives
  L_p(1,χ_5)=−(1−χ/p)(√5/5) Σ_{i=1}^4 χ_5(i) log_p(1−ζ^(−i)).
Here the product of the four signed factors is exactly
  ((1−ζ)(1−ζ^(-1)))/((1−ζ²)(1−ζ^(-2)))=(5−√5)/(5+√5)=φ^(-2).
Consequently
  L_p(1,χ_5) = (1−χ/p)·2 log_p(φ)/√5.
Both embeddings change signs of log and √5 together. The residue/principal splitting in #46914 gives φ^q≡χ mod p, q prime to p, and v_p(log_p φ)=d. Since q is even, Binet gives φ^q−φ^(−q)=√5 F_q. Put y=χφ^q∈1+pO_{K_v}. Then (y−y^-1)/2=χ√5 F_q/2, and local log and exp give
  log y = asinh(χ√5 F_q/2).
The inverse hyperbolic sine on pO_{K_v} is the convergent power series Σ_{j≥0} (-1)^j binom(2j,j) x^(2j+1)/(4^j(2j+1)); it is the inverse of sinh there because exp/log converge and the formal compositional identities specialize. As log y=q log φ, and (1−χ/p)/q=1/p, we obtain the exact rational-coefficient arithmetic identity
  **L_p(1,χ_5) = 2/(p√5) asinh(χ√5 F_q/2)
      = (χ F_q/p) Σ_{j≥0} (-1)^j binom(2j,j) 5^j F_q^(2j)/(16^j(2j+1)).**
In particular its valuation is D, and the first correction is sharp:
  v_p(L_p(1,χ_5)−χF_q/p)=3d−1−v_p(3)
  (3d−1 if p≥7, 3d−2 if p=3).
Indeed the j=1 term is exactly −5χ F_q³/(24p), whose valuation is the stated value. For j≥2, the valuation of the j-th term is at least (2j+1)d−1−v_p(2j+1); this is strictly above the j=1 valuation. Explicitly j=2 has 2j+1=5, excluded; for j≥3 use 3^j≥2j+1 and v_p(2j+1)≤j<2j−2. The same bound proves any j≥k has valuation ≥k, since d≥1. So finite truncation j=0,...,k−1 gives the *exact residue* modulo p^k for all allowed primes including p=3. This is not a rounded numerical expansion.

### 17.2 Exact signed four-residue measure; finite expression at every depth

Use the integral regularized Bernoulli distribution in [Sharifi, Iwasawa Theory Chapter 5, Definition 5.3.4, Proposition 5.3.5, Definition 5.3.13 and Eq. (5.3.1)](https://www.math.ucla.edu/~sharifi/notes/iwasawa-ch05.html). We use its tame parameter c=(2 mod 5, 1 in Z_p), an element of Z_{p,5}^×; χ_5(c)=−1 and c_p=1 EXACTLY, not only approximately. At N=5M, M=p^R, the regularized first Bernoulli measure on the residue a∈[0,N) is
  E_{N,c}^{(1)}(a)=(a−[c^-1 a]_N)/N.
This is in Z_p and compatible under refinement. The standard integral formula becomes
  L_p(s,χ_5)=−(1/2) ∫_{Z_{p,5}^×} χ_5(x) x_p^(-1) ⟨x_p⟩^(1−s) dE_c^(1)(x)
because the regularization factor is the constant 2. All sums are restricted to p-adic units; residue multiples of 5 have χ=0 so may be included without effect.

For 1≤b<M, p∤b, the five CRT lifts a=b+Mj, 0≤j≤4, have paired residues a'=b+Mj', where j'∈{0,...,4} uniquely solves b+Mj'≡3(b+Mj) mod 5. Indeed c^-1 mod 5 is 3 and its p-adic coordinate is 1. Since χ_5(3a)=−χ_5(a), reindexing j↦j' gives
  Σ_j χ_5(b+Mj) (j−j')=2 Σ_j χ_5(b+Mj) j.
Thus after projection to Z_p^×, pushforward of −(1/2)χ_5 E_c^(1) is exactly the integer-valued signed measure ν satisfying
  ν(b+p^R Z_p)=w_{p^R mod 5}(b mod 5),
  w_m(b)=−(1/5) Σ_{j=0}^4 j χ_5(b+mj).
Here m=1,2,3,4 and b=0,...,4. The five columns of its four rows are:
  m=1: (0,0,−1,0,+1)
  m=2: (0,0,0,−1,+1)
  m=3: (0,+1,−1,0,0)
  m=4: (0,+1,0,−1,0).
Each row sums to zero. For r,m nonzero mod5 the identity Σ_{t=0}^{r−1} w_{rm}(b+mt)=w_m(b), with r represented in {1,..,4}, is the literal finite table, while any full five-period sums to zero. Hence for arbitrary positive integer r prime to5 the same identity with r terms holds, proving directly the compatibility of this projected signed measure under p-fold refinement. This does not hide a division by 5 or by p in the final weights.

In particular for every k≥1, M=p^k, the exact finite harmonic moment
  H_{p,k}=Σ_{1≤b<M, p∤b} w_{M mod 5}(b mod5)·b^(-1) ∈ Z/M
satisfies **H_{p,k}=L_p(1,χ_5) mod p^k**, where b^(-1) is the residue inverse. Because b→M−b negates w and residue inversion negates as well, the half-interval expression is exactly double the half sum. Distinct levels reduce compatibly. This is a finite signed reciprocal residue sum, not a search over primes; all identities follow from the actual measure and CRT decomposition.

Combining §§17.1–2:
  H_{p,k} ≡ (χ F_q/p) Σ_{j=0}^{k−1}(-1)^j binom(2j,j)5^j F_q^(2j)/(16^j(2j+1)) (mod p^k),
where terms are reduced as p-integral rational numbers.
Thus d≥k+1 iff H_{p,k}=0. More precisely the additive annihilator of H_{p,k} inside Z/p^k is p^max(0,k−D) Z/p^k, so by #46914 it is *identical* to the actual golden exponent subgroup for unramified full-twist characters (at every n≥k), not merely equal in size. The principal annihilator map to the unramified twist sends e↦f_{φ^e}; with compatible roots this is the #46914 natural class-field parameterization. Its order is p^min(k,D). Let k be chosen at or beyond the first nonzero residue to recover D exactly, since L_p(1)≠0; substitution into §§13–16 gives all depth-dependent pure/mixed discriminants, relative ramification staircases and abstract ray subgroup factors/cardinalities. The embedded split B-grade shear additionally needs the chosen prime generator coordinate c_sigma (and c_phi, recoverable from the exact L_p value); it cannot be inferred from D alone. No p-adic L-function or class-group computation is inferred from finite random testing.

### 17.3 The entire normalized p-adic analytic series, not just its constant term

Fix the usual unit u=1+p and coordinate T=u^(1−s)−1. Define ℓ_p(b)=log_p⟨b⟩/log_p(u) ∈ Z_p for b∈Z_p^×. The same integral now gives the actual integral Iwasawa series
  A_p(T)=∫_{Z_p^×} b^(-1) (1+T)^(ℓ_p(b)) dν(b)
        =Σ_{j≥0} a_j T^j ∈ Z_p[[T]],   a_j=∫ b^(-1) binom(ℓ_p(b),j) dν(b).
It specializes to L_p(s,χ_5) for T=u^(1−s)−1, s∈Z_p, and a_0=L_p(1,χ_5). For j≥1 and precision k≥1 put R=k+floor(log_p j)+1. For j=0 take R=k. Then every coefficient is determined by the single exact finite formula
  a_j ≡ Σ_{1≤b<p^R,p∤b} w_{p^R mod5}(b mod5) b^(-1) binom(ℓ̄_p(b),j) mod p^k,
where ℓ̄ is any nonnegative integer representative of ℓ_p(b) modulo p^(R−1). For j=0 the binomial is 1, requiring no ℓ̄ precision. To prove the precision bound, if b,b' agree mod p^R, then log_p⟨b⟩−log_p⟨b'⟩∈p^R Z_p (because their ratio is in 1+p^R Z_p); hence ℓ_p differences are in p^(R−1). For h∈p^(R−1) Z_p, Vandermonde and binom(h,i)=(h/i) binom(h−1,i−1) give binom(x+h,j)−binom(x,j)∈p^(R−1−floor(log_p j)) Z_p; each binomial factor is p-integral by interpolation from integers. Inversion b↦b^-1 preserves the residue to p^k. Therefore the integrand is constant mod p^k on each R-cell and ν is bounded, proving the exact formula. The exponent ℓ̄ can be defined without logarithmic evaluation by the unique congruence (1+p)^((p−1)ℓ̄) ≡ b^(p−1) mod p^R, using the cyclic principal unit group. This is only a finite principal-unit coordinate in the analytic coefficient formula.

A second finite algebraic criterion follows from the same measure: take n=(p−1)p^(k−1), so ⟨b⟩^n≡1 mod p^k. Classical interpolation [Sharifi Proposition 5.3.15] then gives
  H_{p,k}≡−(1−χ p^(n−1)) B_{n,χ_5}/n  mod p^k.
Here B_{n,χ_5}=5^(n−1) Σ_{a=1}^5 χ_5(a) B_n(a/5) is the ordinary generalized Bernoulli number, not a p-adic number defined to force the equality. Since n−1≥k for odd p and k≥1, the Euler factor is a unit congruent to 1 mod p^k, so also H_{p,k}≡−B_{n,χ_5}/n. Integrality follows from the measure and the unit factor. Therefore d≥k+1 iff v_p(B_{n,χ_5})≥v_p(n)+k = 2k−1. If k>D, the valuation is exactly v_p(B_{n,χ_5})=k−1+D by the nonzero residue. For k=1 (ordinary WSS), this is the exact classical generalized Bernoulli criterion p|numerator(B_{p−1,χ_5}). It is an analytic arithmetic special-value bridge, not an estimate on complex zeros of ζ or Dirichlet L.

### 17.4 The exact analytic zero budget and the WSS filtration

Use Ferrero–Washington's classical theorem [*The Iwasawa invariant μ_p vanishes for abelian number fields*, Ann. Math. 109 (1979), 377–395](https://annals.math.princeton.edu/1979/190-2/p05) in its p-adic Dirichlet series form: A_p(T) has μ-invariant zero. This ordinary nontrivial even tame character is in its scope; translating standard T=u^s−1 to u^(1−s)−1 is the invertible substitution T_old=u/(1+T)−1, preserving μ and distinguished degree. By Weierstrass preparation write A_p=U(T)P(T), U a unit of Z_p[[T]], P a monic distinguished polynomial, deg P=λ_p^an for this character. Every root α_i of P has positive valuation (reduction P mod p=T^λ), lies in an algebraic extension of Q_p, and is not zero because A_p(0)≠0. From the exact constant term identity:
  **Σ_{i=1}^{λ_p^an} v_p(α_i)=v_p(P(0))=D=d−1.**
Hence ordinary WSS is equivalent to λ_p^an>0, equivalently a zero of the analytic T-series inside the open p-adic unit disk; at general depth, the sum of zero valuations exactly equals D. These are p-adic zeros of an integral power series (no claim that they all correspond to s∈Z_p or to zeros of a complex L-function). If λ_p^an=1, the unique zero is rational p-adic α∈pZ_p, and then s=1−log_p(1+α)/log_p u lies in Z_p and v_p(s−1)=D−1. The exact coefficient formula above computes all finite coefficient residues; in particular modulo p, λ_p^an is the first nonzero finite binomial moment. The unit and zero budget are meaningful nontrivial constraints beyond the valuation histogram: a non-WSS prime gives a unit analytic branch, and any exceptional prime must create a distinguished positive-degree factor with this exact total depth. Ferrero–Washington guarantees μ=0, not λ=0; it cannot settle WSS by itself. No main conjecture identification with a full class-group Iwasawa module is assumed.

### 17.5 Verification and strict boundaries

Exact independent-path controls in dec28-20-wss-analytic-moment-replay.js: 20 finite CRT blocks, 1,040 distribution identities, 45 precision panels comprising 303,746 signed reciprocal residue rows and 303,746 literal paired CRT measure rows; 45 half-sum checks and 33 precision reductions; 2,860 exact rational asinh terms and 225 synthetic higher-depth correction checks; 17 generalized Bernoulli exact rational interpolation comparisons; 64 coefficient-precision coherence controls covering 410,688 finite binomial moment rows. All PASS. Selected small primes verify arithmetic controls only, not a WSS prime search; synthetic principal depths do not assert actual higher golden depths. The complete valued-field, Bernoulli measure and analytic Weierstrass results are written, with classical inputs explicitly attributed. Native GoldenAnalyticMoment candidate compiled in actual pinned Lean4.35 with prior protected GoldenRayFiltration import: EXIT0 no warnings, fifteen theorem endpoints standard-three subset. It formalizes literal character flip, exact five-lift CRT pairing, both signed block sums, row reflection, period zero, arbitrary refinement law, finite arithmetic tail bound/correction, and actual moment annihilator/cardinality using the imported GoldenRayFiltration.scaled_unit_dvd and power_digit_card suppliers. Not a native p-adic L-function or class field formalization. No new exceptional prime, unrestricted WSS existence/nonexistence, or RH implication claimed.


**Independent field-level review.** Final Fieker–Zhang theorem 2.2, Sharifi signed measure and interpolation normalizations, Ferrero–Washington unit coefficient and Weierstrass coordinate change checked. Direct quadratic-ring log series against literal CRT harmonic moment: 20 panels, 7,302 CRT rows. Independently 12 exact rational Bernoulli checks, 22 coefficient precision panels over 104,496 rows and 9,680 binomial perturbations PASS. No new exceptional-prime claim, no main-conjecture identification, and no literal split shear inference solely from D.


## 18. Exact ordinary odd tame class tower and its circulant determinant from golden WSS depth

**Repository-first:** protected trureturing/dev 2267af177a939fb774776d9d1fcd1ada95055320, actual GoldenAnalyticMoment.lean blob 40ca02dbfbbbb94d4f31b105acfa91a4f6ae9eb8 (#47801), existing exact GoldenCyclotomicDescent #46914, source-theories dev WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md blob 0e25a90a18301354fc5ddb716fb24387996ace6f, merged §17/#1421 signed measure. Books example-primer/en/ch02-lucas.md blob e4f61e257a32e430fdd2d5f33c9e4005daf77ea5, exact symbolic golden arithmetic. Live open WSS search empty, searches for WSS+Mazur-Wiles and WSS+capitulation found no duplicate tower theorem. The input Iwasawa main theorem is classical Mazur–Wiles, *Class fields of abelian extensions of Q*, Invent. Math. 76 (1984), 179–330 ([original paper](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0076/LOG_0020.pdf)); normalization Sharifi [Iwasawa Theory Ch.6, 6.3.1–2](https://www.math.ucla.edu/~sharifi/notes/iwasawa-ch06.html). Ferrero–Washington μ=0 is likewise prior classical. The new project connection is the exact whole *ordinary tame eigenspace* at every level, including finite class growth and explicit residue determinant. The full cyclotomic-twist quotient in #46914 is different; no new WSS existence theorem is asserted.

Let p be odd, p≠5, K=Q(√5), E_n=K(μ_{p^n}), E∞=∪E_n. Put χ=χ5, d=v_p(F_{p−χ(p)}), D=d−1; Δ=Gal(E_1/Q)=Gal(K/Q)×(Z/p)^×; ω is the Teichmüller character of the second factor, and ψ=χω (an odd character). Fix Γ=Gal(E∞/E_1) and γ whose cyclotomic value is u=1+p. Let A_n=Cl(E_n)(p)^ψ and X=lim_norm A_n. Here ψ uses only the tame part, not the full wild cyclotomic character. Let A(T) be §17's analytic series, A(0)=L_p(1,χ), and f(T)=A(u/(1+T)−1), so f(u^s−1)=L_p(s,χ). This coordinate normalization matches the cited main theorem. Write λ for the distinguished degree of A (or f; mod p the variable changes by an invertible power series).

### 18.1 Exact control, no capitulation, no finite error term

For all n, the natural projection induces the exact isomorphism
   **A_n ≅ X/(γ^(p^(n−1))−1)X.**
Proof via class field theory, included to avoid a false general control theorem. Let L∞/E∞ be maximal unramified abelian pro-p, and Y=Gal(L∞/E∞) the full inverse-limit class module. The extension L∞/E_n has group G with normal Y and quotient Γ_n=Gal(E∞/E_n). At any prime over p, inertia maps isomorphically onto Γ_n: the cyclotomic tower is totally ramified locally and L∞/E∞ is unramified. Hence G splits over Γ_n by this inertia and G^ab is Y/(γ^(p^(n−1))−1)Y × Γ_n. Every abelian unramified p-extension of E_n lies in L∞ after base change to E∞, so the class quotient is obtained from G^ab by killing the images of all inertia subgroups. At primes not over p no inertia occurs. In G^ab the inertia images at p are a Δ-equivariant quotient of the permutation module on primes over p, with each summand Γ_n: choose the unique inertia lift of the fixed generator γ^(p^(n−1)) and note that tame action commutes on the cyclotomic quotient. Since the stabilizer of every such prime contains the full tame cyclotomic factor (Z/p)^× acting trivially on its residue extension and ψ is nontrivial on this factor, that permutation module has zero ψ-eigenspace. Γ_n itself has trivial Δ-action. Taking the exact idempotent ψ-projection (|Δ| prime to p) gives the displayed isomorphism. Norm maps are the natural quotient maps, in particular surjective. This argument does not use the stronger false statement that all ordinary class eigenspaces have exact control.

There is also no capitulation in A_n under extension to any E_m, m≥n. For an ideal class of E_n becoming principal in E_m, write its extended fractional ideal as (x). The ratios σ(x)/x are units and define a class in H^1(Gal(E_m/E_n),O_{E_m}^×). Its cohomological triviality permits correcting x by a unit to descend x to E_n; extension of fractional ideals is injective, so the original class was principal. This proves the usual equivariant injection of the capitulation kernel into H^1 of units. The ψ-component of that H^1 is zero: in a CM field a unit divided by its complex conjugate is a root of unity by Kronecker's theorem; thus the odd part of units modulo prime-to-p factors consists only of p-power roots of unity after p-adic completion. Quadratic reflection acts trivially on those roots whereas ψ acts as −1 on it. More explicitly the finite group H^1 is killed by the p-power extension degree, so its computation can be made with p-adically completed finitely generated unit modules; the tame idempotent commutes with cochains because Δ and Gal(E_m/E_n) commute. The CM minus projection thus has no ψ-part. Hence extension/transfer A_n→A_m injective.

Consequently X has no nonzero finite Λ=Z_p[[Γ]]-submodule. If x is in a finite Γ-stable subgroup, then some Γ_N fixes x and x has bounded p-power order. For n≥N and m≫n, trace over E_m/E_n on x_m is p^(m−n)x_m=0. Trace is extension of the ideal norm, so the transfer of x_n vanishes. Injectivity gives x_n=0, for every n≥N, hence x=0. This excludes the finite pseudo-isomorphism error that would otherwise spoil exact class cardinalities.

Mazur–Wiles identifies char_Λ X=(f(T)), and Ferrero–Washington gives μ=0. By the structure theorem X is finitely generated Z_p of rank λ; no finite submodule means Z_p-torsion is zero, hence X≅Z_p^λ. The characteristic ideal is then the determinant polynomial of γ−1 up to a Λ-unit. Indeed γ−1 acts topologically nilpotently modulo p (continuous pro-p action on a finite-dimensional F_p-space); a Z_p-basis gives the ordinary presentation over Λ with matrix (1+T)I−γ, by power-series division, and determinant is distinguished. Explicitly H=γ−1 is topologically nilpotent; for any vector power series Σ a_i T^i subtract its convergent value Σ H^i a_i and use T^i I−H^i=(TI−H)Σ_{j=0}^{i−1} T^{i−1−j}H^j. The coefficientwise quotient converges p-adically, proving the presentation rather than only its rational characteristic polynomial. Let α_i be the roots of A's actual monic distinguished factor (multiplicities), and put β_i=u/(1+α_i)−1. They are the roots of f's distinguished polynomial: substitution is an invertible p-adic open-disc coordinate. Therefore γ has eigenvalues 1+β_i, and for every n,
  **b_n:=v_p(|A_n|)= Σ_i v_p((1+β_i)^(p^(n−1))−1).**
No eigenvalue factor vanishes because A_n is finite by the exact control. Also Σ_i v_p(α_i)=D by §17.4. In particular WSS iff λ>0 iff X nonzero iff already A_1 nonzero (nonzero finite free module with continuous pro-p action cannot have unit γ−1 determinant). If D=0 every A_n is zero. This is the *entire* ordinary tame eigenspace, unlike #46914's full-wild-character quotient.

### 18.2 Explicit finite circulant determinant from the signed measure

Let n≥1, N=p^(n−1), M=p^n. Section 17 gave the integer-valued weight measure ν on Z_p^× with cell mass w_(M mod5)(b mod5), and A(T)=∫b^-1(1+T)^ℓ_p(b)dν where ℓ_p(b)=log_p⟨b⟩/log_p u. In the finite group ring Z_p[Y]/(Y^N−1), send T→Y−1 (continuous for (p,T)-adic topology, since Y−1 nilpotent modulo p). The actual image of f(T) is
  f(Y−1)=∫b^-1 u^ℓ_p(b)Y^-ℓ_p(b)dν
          =∫ω(b)^(-1)Y^-ℓ_p(b)dν.
Both factors are constant on each residue mod p^n: ℓ mod p^(n−1) and ω exactly depend on that residue. Hence if f→Σ_{j=0}^{N−1} c_jY^j, the coefficients are the exact finite sum
  **c_j= Σ_{1≤b<M, p∤b, ℓ_p(b)≡−j mod N} w_(M mod5)(b mod5) ω(b)^(-1).**
For each nonzero residue a mod p there is exactly one b in the displayed ℓ-class reducing to a, namely the representative of ω(a)u^(−j) mod M. This gives p−1 summands per c_j, involving only the canonical principal and Teichmüller coordinates. All terms are algebraic roots of unity of order dividing p−1, not numerical approximations. The same §17 signed distribution automatically yields compatible group-ring coefficients under reduction from n+1 to n, because ℓ and residue characters project.

Let C_n be the N×N circulant matrix with entry (i,j)=c_(i−j mod N). It is multiplication by the group-ring image of f in the cyclic basis. Its determinant over Q_p is ∏_{ζ^N=1} f(ζ−1), by the exact character basis over a splitting field. The unit factor in f has valuation zero at each ζ−1, including ζ=1. For each β_i, ∏_{ζ^N=1}(ζ−1−β_i)= ±((1+β_i)^N−1). Combining §18.1 gives
  **|A_n| = p^{v_p(det C_n)}.**
All C_n are nonsingular. This is an exact finite determinant of a single explicit signed residue family for the whole tame class component, and not the order of the full class group. No assertion that the Smith form of C_n necessarily equals the actual class group's invariant factors is made; a characteristic ideal and order alone do not justify it. At n=1, the determinant is L_p(0,χ)=−B_{1,χω^-1}, consistent with the classical Mazur–Wiles first-layer class number identity. This formula gives independent finite arithmetic coordinates: the same measure's inverse-weighted constant term detects D, while its Teich-weighted cyclic determinant gives ordinary class tower growth.

### 18.3 Exact growth onset and rank-one depth dichotomy

For any λ>0 define R to be the least nonnegative integer with (p−1)p^R>λ. Since each nonzero β_i is a root of a degree-λ monic distinguished polynomial over Z_p, its valuation is positive with denominator at most its local degree ≤λ, hence v_p(β_i)≥1/λ. Put x_{i,r}=v_p((1+β_i)^(p^r)−1), all finite by exact control. For a positive finite x, binomial expansion gives
   x_next≥min(px,x+1),
with equality unless x=1/(p−1) (when the linear and p-th terms have identical valuations); the intermediate coefficients have valuation one and strictly larger terms. For x>1/(p−1), x_next=x+1 exactly. If x_R≤threshold, all previous x≤threshold because each step strictly increases, hence x_R≥p^R/λ>threshold, contradiction. Therefore every x_{i,R}>threshold. It follows that for every n≥R+1,
   **b_n=b_(R+1)+λ(n−R−1).**
This is an explicit stabilization bound in terms of λ, with no undetermined finite pseudo-isomorphism correction. It is a quantitative refinement of asymptotic Iwasawa growth for this specific tower; it doesn't bound λ uniformly across primes.

If λ=1, the unique root α∈pZ_p has v_p α=D, and X is free of rank one, so each A_n is cyclic. If D≥2, then v_p β=v_p(p−α)=1, and at every n the class group component is exactly Z/p^n. Thus high WSS depth in the rank-one analytic branch is *not* visible as larger first-layer ordinary class number: its full-wild quotient in #46914 has order p^D, whereas the ordinary first tame class component has order p. If D=1 and λ=1, b_1=v_p(p−α)≥1 (finite), and A_n≅Z/p^(b_1+n−1). Conversely if D=1 and λ≥2, each v_p α_i is <1 (positive valuations sum to one), hence v_p β_i=v_p α_i and b_1=1, so A_1≅Z/p, though λ may exceed one. These are exact depth/rank constraints, not an assertion that any such golden exceptional prime exists.

**Scope.** Mazur–Wiles and Ferrero–Washington are classical imported number theory; exact control, no finite correction, circulant signed moment and explicit growth onset are proved here for the actual ψ-component. No claim that ψ is the whole class group, no class-group Smith identification from characteristic ideals, no implication from complex RH, and no WSS prime existence claim.

**Exact controls and native scope.** Independent-path Python Fraction/integer replay dec29-0005-wss-tame-tower-replay.py EXIT0: 4,074 literal CRT cells, 483 exact coefficient regroupings, 27 cyclic refinements, 45 independent circulant/Bareiss-vs-Sylvester determinant comparisons, 18 actual generalized Bernoulli first-layer residue controls; 288 rational-root exact growth checks, 64 ramified synthetic companion-polynomial determinant growth checks, 245 abstract threshold controls. These are arithmetic comparisons, not computed class-group certificates or actual WSS prime search. Native GoldenTameTower compiled with actual protected GoldenAnalyticMoment import, Lean4.35 EXIT0 no warnings, eight declarations standard-three axiom subset: weighted_refinement, recurrence_strict, recurrence_low, recurrence_positive, below_threshold_product, rank_crossing, linear_after_threshold, total_linear_growth. Typed Scribe eight truthful arithmetic anchors. The class-field, Mazur–Wiles, analytic and determinant attachments remain written proof, not native Lean.


## 19. Monogenic ordinary tame Iwasawa module, actual Smith presentation and all-generator growth

**Distinct continuation of §18, using the actual #46914 full-wild character result rather than re-proving or silently assuming it.** This strengthens §18's conservative order-only conclusion: we now prove the missing cyclicity, so the signed circulant gives actual group invariant factors. Work at the same protected dev 2267af177a939fb774776d9d1fcd1ada95055320, GoldenAnalyticMoment blob 40ca02dbfbbbb94d4f31b105acfa91a4f6ae9eb8; existing GoldenCyclotomicDescent #46914 exact written statement, including its finite Iwasawa specialization. The main theorem input, and explicit exact control/no-capitulation written proof, remain as §18. No new WSS prime is claimed.

### 19.1 The full-wild quotient forces monogenicity

Use all notation from §18, λ the analytic distinguished degree, D=d−1. In #46914 the actual full inverse norm class tower X_all has quotient by the closed relations gx−t(g)c_∞(g)x, where t is quadratic sign and c_∞ full cyclotomic character. That quotient was proved finite cyclic of exact order p^D. Taking tame characters decomposes X_all as the direct sum of its Δ-eigenspaces over Z_p (the tame group of order 2(p−1) has all character values in Z_p). The tame relations select exactly ψ=χ5ω; the remaining wild relation is γ−u, since Γ is procyclic and continuous, u=1+p. Thus this actual earlier result says
    **X/(γ−u)X ≅ Z/p^D.**
This is not the ordinary first-layer coinvariant X/(γ−1)X.

Equivalently, one can obtain the same cyclicity directly from the prior finite #46914 result at n=k=1: Hom(A_1,Z/p) is zero for D=0 and one-dimensional over F_p for D>0, since the full twist at this tame level is exactly ψ. Exact control A_1=X/TX then gives the following Nakayama argument without use of the earlier infinite specialization.

Now Λ=Z_p[[T]], T=γ−1, maximal ideal m=(p,T), and γ−u=T−p. Since m=(p,T−p), reducing the displayed quotient modulo p yields
  X/mX ≅ 0 if D=0,   X/mX ≅ F_p if D>0.
Nakayama gives X=0 in the first case, and in the second X is cyclic over Λ. The assumption X is finitely generated Λ holds by ordinary Iwasawa structure (§18). Let P_f(T) be the monic distinguished degree-λ polynomial for f(T). By §18, X is free Z_p of rank λ and P_f is the exact characteristic polynomial of γ−1; Cayley–Hamilton gives P_f(T)X=0. Choose a cyclic generator of X (not canonical), giving Λ/(P_f)↠X. Both are free finite rank λ over Z_p by Weierstrass division and §18; a surjection between these two free modules of equal rank has zero kernel (its kernel has rank zero and is torsion-free). Hence
  **X ≅ Λ/(f(T)).**
This is an exact module isomorphism, not merely a pseudo-isomorphism or equality of characteristic ideals. The use of actual full-wild cyclic quotient is essential; the characteristic ideal alone would not give cyclicity.

### 19.2 The signed circulant now gives actual finite invariant factors

By §18 exact control, for each n≥1, N=p^(n−1),
  **A_n ≅ Λ/( f(T), (1+T)^N−1 ).**
Weierstrass division by the monic distinguished polynomial (1+T)^N−1 (for N=1 simply T) identifies Λ/( (1+T)^N−1 ) with the finite free cyclic group ring Z_p[Y]/(Y^N−1), Y=1+T. This identification is exact, not only modulo p, because the divisor is distinguished and has degree N. Under it f becomes the actual finite signed sum of §18.2. Therefore A_n is isomorphic to the cokernel of the explicit N×N circulant C_n of §18.2, as a Z_p-module (and as a module for the cyclic group Γ/Γ_n with its natural action). Its p-adic Smith exponents, after deleting zeros, are exactly the finite actual class component's invariant factors. The isomorphism need not identify a canonical ideal-class generator: the cyclic generator of X was a choice. No whole class-group Smith claim is made.

In particular reducing the presentation mod p gives F_p[T]/(T^λ,T^N). Thus the p-rank, i.e. the minimal number of generators of the finite abelian p-group A_n, is exactly
   **rank_p A_n = min(λ,p^(n−1)).**
So the ordinary first tame layer is ALWAYS cyclic even when λ>1, and the tower's generator count grows from 1 through the p-adic scale until reaching λ. The λ=0 case gives all zero. At every finite stage the further full-wild twist quotient is recovered directly:
  A_n/(γ−u)A_n ≅ Z_p/(f(p),u^N−1) ≅ Z/p^min(D,n),
because f(p)=A(0) has valuation D, and v_p(u^N−1)=n for odd p. For any coefficient exponent k≥1, the Hom of this cyclic quotient into Z/p^k is cyclic of exact order p^{min(D,n,k)}; in the original range k≤n this recovers precisely the #46914 full-wild character group p^{min(D,k)}, with the ordinary full action already isolated by ψ. This is consistent with the actual prior Kummer exponents and requires no additional class number assumption. The two invariants remain distinct: rank_p A_n reflects λ, while the twisted quotient reflects D.

### 19.3 Exact all-invariant-factor stabilization

Let n0 be the smallest n≥1 with p^(n−1)≥λ (for λ=0 all groups zero). Write λ positive. Choose a Z_p-basis of the free X, let G be the action matrix of γ, and H=G−I. Mod p the companion module is F_p[T]/T^λ by monogenicity, so H^λ=0 modulo p. In characteristic p, G^(p^(n0−1))−I=H^(p^(n0−1)), hence this matrix is entrywise divisible by p. It continues to be so at all n≥n0. Put H_n=G^(p^(n−1))−I. By exact control, A_n≅coker H_n, with H_n nonsingular over Q_p. For n≥n0 use the literal matrix binomial identity
   H_(n+1) = (I+H_n)^p−I
      = p H_n U_n,
   U_n=I+Σ_{j=2}^{p−1} (binom(p,j)/p) H_n^(j−1) + H_n^(p−1)/p.
Because H_n divisible by p, coefficients define an integral p-adic matrix; the last term is also divisible by p since p≥3. Thus U_n≡I mod p, hence invertible over Z_p. Multiplication by U_n on the right leaves Smith invariant factors unchanged, multiplication by p increments all λ exponent valuations by one. Consequently if the invariant factors at n0 are p^{s_1},...,p^{s_λ} (all s_i≥1),
   **A_n ≅ ⊕_{i=1}^λ Z/p^{s_i+n−n0}  for every n≥n0.**
This is exact stabilization of *each* invariant factor, stronger than the cardinality-only eventual growth law in §18.3. It is an explicit onset depending only on λ; the scalar-order onset in §18 may be earlier and is not replaced. No claim that the initial Smith exponents s_i depend on D alone: the whole signed cyclic moment series provides their exact finite presentation.

### 19.4 Scope

The full-wild quotient cyclicity is the actual prior #46914 written theorem. Mazur–Wiles, Ferrero–Washington, Cayley–Hamilton, Nakayama and Weierstrass are prior general theory. The new result is their combination at the actual golden χ5ω tower to remove the hidden characteristic-ideal ambiguity, give a fully explicit finite signed circulant *actual* presentation, and exact generator and invariant-factor stabilization; not an assertion of first worldwide discovery or a WSS prime existence proof. Native arithmetic endpoints and exact replay are separate below.

**Exact controls and native scope.** Independent-path exact Python replay dec29-0005-wss-monogenic-tower-replay.py EXIT0: 32 synthetic distinguished polynomials, 104 p-rank checks, 88 full Smith-exponent comparisons between companion and cyclic-circulant presentations (zero exponents omitted), 104 finite specialization valuation checks, 64 literal matrix binomial identities with U≡I mod p, 32 whole Smith-vector shifts. These are synthetic presentation controls only, not actual golden WSS prime or class-group computation. Native GoldenMonogenicTower compiled Lean4.35 EXIT0/no warnings, eight standard-three-subset declarations: two_monomial_ideal, two_monomial_finrank, lift_power_term, lift_last_term, lift_middle_term, two_monomial_rank_saturation, cyclotomic_power_char, cyclotomic_rank. The last theorem formalizes the actual polynomial quotient dimension min(λ,p^r) in prime characteristic. All cyclic class-field, Nakayama/characteristic ideal attachment and p-adic matrix Smith inversion beyond the displayed finite arithmetic remain written scope. Typed Scribe eight truthful anchors.


Independent nonauthor review checked tame inertia control, CM-unit capitulation obstruction, characteristic-series coordinate normalization, finite group-ring determinant, cyclicity from the prior finite full-twist result, exact Smith presentation and all-generator growth. These field-level steps are written proofs; native modules establish the specific arithmetic/polynomial statements listed above.


## 20. Exact depth-one Eisenstein branch: all finite Smith factors and the cyclotomic tie coefficient

**Repository-first and scope.** Actual protected dev observed 2267af177a939fb774776d9d1fcd1ada95055320; protected GoldenAnalyticMoment.lean #47801 blob 40ca02dbfbbbb94d4f31b105acfa91a4f6ae9eb8; source-theories merged #1431, WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md blob e9692e0d933e4c3cab1e88cda7c8b0e37866acc8, Sections 18–19 actual ordinary tame control, monogenic module and finite signed circulant presentation. Previous #46914 full-wild twist remains the input to monogenicity. Searches for WSS+Eisenstein / monogenic found no duplicate ordinary class-tower tie refinement. The inherited inputs are classical Mazur–Wiles, Ferrero–Washington, and ordinary local Eisenstein theory (e.g. Andrew Sutherland, MIT Number Theory I 2016, [Lecture 11, Lemma 11.2 and Theorem 11.5](https://math.mit.edu/classes/18.785/2016fa/LectureNotes11.pdf), and Sharifi [Iwasawa Theory Ch.2](https://www.math.ucla.edu/~sharifi/notes/iwasawa-ch02.html) for module structure); the new project result is the explicit entire low-depth Smith vector and a unique possible exceptional cyclotomic lift determined by the actual signed moment and normalized Fibonacci quotient. This is a theorem conditional on the exact golden WSS depth D=1 (d=2); it does not exhibit such a prime.

Use p odd ≠5, q=p−χ_5(p), d=v_p(F_q), D=d−1, ordinary tame ψ=χ5ω class components A_n and norm limit X as §§18–19. Write A(T) for the analytic signed moment power series from §17, f(T)=A((1+p)/(1+T)−1) for the actual characteristic series, λ its distinguished degree and P(T)=Σ_{i=0}^λ a_i T^i its exact monic distinguished factor (f=U·P with U a unit). Let b_n=v_p |A_n|. The entire theorem below assumes D=1 and λ≥2. The λ=1 branch was already exact in §18.3 (cyclic of order p^(b_1+n−1), with b_1≥1).

### 20.1 Eisenstein branch and exact finite Smith shape

By §17 v_p(f(p))=D=1. Since λ≥2, P(p)−P(0)∈p² Z_p: every lower coefficient a_1,...,a_(λ−1) is divisible by p, and p^λ divisible by p². Therefore P(0) has valuation exactly one (as U(p) is a unit). Consequently P is Eisenstein. In particular it is irreducible over Q_p, and a root β is a uniformizer in a totally ramified degree-λ extension L=Q_p(β). Its ring of integers O_L is Z_p[β]: the powers β^0,...,β^(λ−1) form a Q_p-basis with valuations i/λ, whose fractional parts are distinct. For any sum Σ c_i β^i, c_i∈Q_p, its valuation is the minimum of v_p(c_i)+i/λ; integrality is thus equivalent to each c_i integral. This also proves the needed integral-basis claim directly, not just the Eisenstein irreducibility.

By actual monogenicity §19, X≅Λ/(f)≅Z_p[β] as Λ-module, with T acting by β; hence
  **A_n ≅ O_L / ((1+β)^(p^(n−1))−1)O_L ≅ O_L/(β^b_n).**
Here b_n equals the normalized uniformizer valuation v_β((1+β)^(p^(n−1))−1) with v_β=λ v_p: the field has residue order p, so the quotient by β^b has order p^b. The element is nonzero by exact class control.

Write b_n=λ a+r with 0≤r<λ. Then the actual finite abelian p-group is
  **A_n ≅ (Z/p^(a+1))^r ⊕ (Z/p^a)^(λ−r),**
omitting exponent-zero summands. Proof: pO_L=β^λ O_L. Thus the dimension over F_p of p^j A_n / p^(j+1) A_n is min(λ,max(b_n−jλ,0)), from the chain of uniformizer powers and residue field F_p. Those successive dimensions determine the finite p-group exponents uniquely. This is an exact full invariant-factor formula, not merely the size or p-rank from §§18–19. In particular the λ≥2, D=1 branch forces an Eisenstein local algebra, so no arbitrary uneven initial Smith vector is possible.

### 20.2 Nonresonant λ: full closed class growth

Put y_r=(1+β)^(p^r)−1; x_r=v_p(y_r)>0. x_0=1/λ. As in §18, binomial expansion gives x_(r+1)=min(px_r,x_r+1) with equality except when x_r=1/(p−1), where it is at least p/(p−1). This follows because v_p binom(p,j)=1 for 1≤j<p; the terms j=2,...,p−1 are strictly above the linear term, and only the linear and final term can share the minimum. Above threshold x increments by one thereafter.

Let R be the least integer with (p−1)p^R>λ. If λ is NOT equal to (p−1)p^s for any integer s≥0, the recursion never hits the threshold: before the first crossing at R, x_r=p^r/λ. At R the formula still holds, and afterwards x_r=p^R/λ+(r−R). Thus
  **b_n=p^(n−1) for n−1≤R; b_n=p^R+λ(n−1−R) for n−1≥R.**
In combination with §20.1, every invariant factor at every finite stage is now determined by p,n,λ alone, not auxiliary p-adic coefficients. This is strictly stronger than the general eventual order and individual-factor growth onsets in §§18–19. For example if 2≤λ<p−1, R=0, hence b_n=1+λ(n−1), and A_n≅Z/p^n ⊕ (Z/p^(n−1))^(λ−1) at all levels. No actual exceptional prime assumption beyond the stated conditional depth.

### 20.3 A single resonant lift, with exact tie excess from coefficients

Suppose λ=(p−1)p^s. At r=s one has x_s=1/(p−1), hence b_(s+1)=p^s. This is the only possible threshold equality, since the next valuation is at least p/(p−1)>1/(p−1). Define Q(T)=Φ_{p^(s+1)}(1+T)=Σ_{i=0}^λ q_i T^i. This polynomial is monic Eisenstein of degree λ: its constant is p and modulo p, Q(T)=T^λ (use [(1+T)^(p^(s+1))−1]/[(1+T)^(p^s)−1] over F_p, or the finite p-term sum), so every lower coefficient is p-divisible. Factorization gives
  y_(s+1)= y_s Q(β).
P and Q are distinct, because otherwise (1+β) is a p-power root of unity and the corresponding finite quotient is infinite, contradicting actual class control. Since P(β)=0, the exact v_β valuation of Q(β)=Σ_{i<λ}(q_i−a_i) β^i is the minimum
  **m = min_{0≤i<λ} [λ v_p(q_i−a_i)+i],**
with v_p(0)=∞. Distinct residue classes modulo λ ensure that no two finite valuations coincide, so no cancellation is possible; m is finite and at least λ. Hence at every n
  b_n=p^(n−1)  for n≤s+1;
  **b_n=p^s+m+λ(n−s−2) for n≥s+2.**
The unique extra lift above the minimal threshold crossing is m−λ≥0. Its absence is equivalent to v_p(q_0−a_0)=1, since all other terms have value ≥λ+1, and q_0=p. Thus the tie is genuinely exceptional (m>λ) iff a_0/p≡1 mod p.

This gives a direct nontrivial link to the actual signed analytic measure and golden depth. Since f=U P, mod p the coefficient f_λ=U(0) is a unit. Also f(p)≡U(0) a_0 mod p² (as P(p)≡a_0 and U(p)≡U(0) mod p). By §17's exact normalized asinh identity at d=2, f(p)/p≡χ_5(p) F_q/p² mod p, because the correction after division by p has valuation at least 3. Therefore
  **m>λ iff f_λ≡χ_5(p) F_q/p² mod p.**
Here f_λ denotes the coefficient of T^λ in f. Under the signed-measure coordinate A, f_λ≡(−1)^λ [T^λ]A mod p by the invertible change T↦(1+p)/(1+T)−1. The resonant λ is even since p is odd, so the sign is +. Therefore the condition is exactly a leading coefficient binomial moment of §17 compared with the normalized Fibonacci quotient's first nonzero depth digit; it is not an opaque WSS subgroup-size parameter. If equality holds, further coefficient data of the exact distinguished P determine the complete tie excess by the preceding explicit min formula, and no other lift can be exceptional.

### 20.4 Sharpness of needing the leading moment in the resonant case

The tie excess cannot be bounded using D=1 and λ alone. For every integer δ≥0, write δ=λ k+i, 0≤i<λ. Consider the synthetic polynomial P=Q−c p^(k+1)T^i with c a p-adic unit chosen so that the constant term remains valuation one. This is automatic for i>0 or k>0; when i=k=0 take c=2 (p odd). P is monic Eisenstein, differs from Q, and P(p) valuation one because λ≥2. Hence the abstract monogenic module Λ/(P) satisfies exact depth-one specialization and all ordinary cyclotomic quotients finite: P is irreducible and the only possible p-power cyclotomic shift of matching degree is Q, which it differs from. The sole coefficient difference gives m=λ(k+1)+i=λ+δ. Thus every nonnegative tie excess occurs within the abstract class of depth-one Eisenstein presentations. These are synthetic algebraic controls, not actual golden WSS examples or a claim that every δ arises for actual χ5ω. They prove precisely why the extra signed-moment data are indispensable in this resonant branch.

**Second-layer corollary.** In this depth-one branch with λ≥2, A_1=Z/p always. If 2≤λ<p−1, A_2=(Z/p²)⊕(Z/p)^(λ−1). If λ>p−1, then λ≥p and b_2=p, so A_2=(Z/p)^p: even when very large λ, the second-layer p-rank stops at exactly p. If λ=p−1, the second layer is the single resonant jump: b_2=1+m, with the minimal m=λ case again (Z/p²)⊕(Z/p)^(λ−1), and every possible additional depth exactly classified by the coefficient criterion and balanced Smith formula above. This provides a sharp and visibly different first-to-second-layer structure as λ crosses p−1.

**Scope.** The conditional D=1 reduction uses the actual §19 monogenic module and characteristic series; finite integer and valuation arithmetic is exact. The field identification and class-group attachment remain written; the prior main conjecture is not reproved or assumed to yield a new exceptional prime. No result on D>1 beyond previous §§18–19, no unrestricted WSS existence, no cryptographic application.

**Exact controls and native scope.** Independent-path exact Python replay dec29b-wss-depth-one-eisenstein-replay.py EXIT0: 63 nonresonant and 76 resonant synthetic Eisenstein profiles, 463 exact reduced-polynomial uniformizer grades, 463 full p-adic Smith vectors of literal multiplication matrices, 60 prescribed resonant excesses, 76 coefficient-threshold checks and 1,954 filtration layers. Native GoldenEisensteinTower compiled actual pinned Lean4.35 EXIT0 no warnings, eight theorem endpoints using standard-three subsets: grade_mod, grade_separation, grade_floor, grade_floor_eq, balanced_layer, balanced_exponent_sum, below_lift_prefix, above_lift_tail. Typed Scribe eight truthful finite arithmetic anchors. The complete Eisenstein valued-field and actual class-group correspondence remain written proof.


Independent nonauthor mathematical review PASS: exact Eisenstein reduction and integral uniformizer basis, balanced Smith factors, nonresonant crossing, a single cyclotomic resonant coefficient minimum, normalized leading moment congruence and synthetic sharpness. Exact synthetic 463 multiplication-matrix Smith vectors and 60 prescribed resonant excesses checked; these are not actual golden WSS prime examples.
## 21. All Tate weights and finite nilpotent twist probes of the actual golden tame class tower

**Repository-first and scope.** Protected dev e1a8006df8673baae214e7c1bdf840a7630c8495 at inspection; merged source-theories WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md blob bcde9f7cad9f9fe5722bb3782dd5491d652d2ffc, §§18–19 #1431 (actual tame class control and monogenic module), §20 #1434 (exact conditional depth-one Eisenstein classification), prior #47801 GoldenAnalyticMoment and #46914 full-cyclotomic twist. Active searches WSS+Jordan and WSS+Tate twist found no duplicate. The specific gap addressed is the restriction of the existing #46914 quotient to a single rank-one full-cyclotomic coefficient: what do *all* cyclotomic weights and finite nilpotent deformations recover of the actual ordinary χ5ω tower? Classical input is the already proved source-level attachment to Mazur–Wiles and Ferrero–Washington; no assertion of world priority, new actual exceptional prime, or WSS existence.

Notation as §§18–20: p odd ≠5, E_n=Q(√5,μ_(p^n)), ψ=χ5ω fixed tame character, A_n=Cl(E_n)(p)^ψ, X≅Λ/(f) with Λ=Z_p[[T]], γ acts by 1+T, cyclotomic generator u=1+p; f(T)=A(u/(1+T)−1), f(u^w−1)=L_p(w,χ5) for every w∈Z_p. Put ω_n(T)=(1+T)^(p^(n−1))−1, so exact control gives A_n≅Λ/(f,ω_n). Let D=v_p(F_(p−χ5(p)))−1 and λ the analytic distinguished degree. As usual v_p(0)=∞; powers p^0 indicate the trivial group.

### 21.1 Exact finite higher probes and their dual interpretation, all depths

For coefficient precision k≥1, nilpotent length r≥1, and arbitrary p-adic wild weight w∈Z_p, write a=u^w−1∈p Z_p and let
  R=R_(k,r,w)=(Z/p^k)[S]/(S^r),  with T acting by a+S and γ by u^w+S.
Since (a+S)^(k+r−1)=0 (each term has either ≥k factors a or ≥r factors S), this defines a continuous finite Λ-module. Equivalently γ acts by a single triangular Jordan block with eigenvalue u^w, with the tame action separately fixed to ψ; no ambiguous p-adic exponent is taken on the tame factor. The probe R need not itself factor through Γ/Γ_n; every Λ-hom from the actual finite A_n has image killed by ω_n, so automatically satisfies the finite cyclotomic relation. Define
  H_(n,k,r,w)=Hom_Λ(A_n,R).
This is a finite abelian p-group (the equivariant map is additive and Z_p-linear). It is an actual class-component character probe, not an assumption about a local-field Galois extension with a nilpotent Jordan Galois action on all of R.

By the actual cyclic presentation, a map is uniquely determined by the image z of 1, and the exact allowable images are
  J=Ann_R( f(a+S), ω_n(a+S) )
    ={z∈R: f(a+S)z=ω_n(a+S)z=0}.
(Changing the cyclic generator changes the parametrization but not the group.) There is an explicit perfect coefficient pairing
  ⟨z,y⟩ = [S^(r−1)] z y ∈Z/p^k.
Its basis matrix is anti-diagonal identity: on S^i,S^j it is 1 exactly when i+j=r−1, zero otherwise. Thus R≅Hom_(Z/p^k)(R,Z/p^k), and multiplication is self-adjoint for this pairing, since ⟨hz,y⟩=⟨z,hy⟩. In particular this is the transpose with respect to the antidiagonal pairing, not an assertion that ordinary Jordan matrices equal their Euclidean transpose. For any ideal I⊂R, Ann_R I equals I^⊥: if z annihilates I, every coefficient pairing with I is zero; conversely if ⟨z,i⟩=0 for all i∈I, then for every y also ⟨iz,y⟩=⟨z,iy⟩=0 because iy∈I, hence iz=0 by perfection. Therefore
  **H_(n,k,r,w)≅Hom_(Z/p^k)(R/I,Z/p^k), I=(f(a+S),ω_n(a+S)).**
This is the finite Pontryagin dual after identifying Z/p^k with its usual subgroup of Q/Z; an additive finite p-group of exponent≤p^k and its dual have identical invariant factors.

The substitution T↔a+S induces the exact ring isomorphism
  Λ/(p^k,(T−a)^r) ≅ R.
Indeed shifting by a∈pZ_p is a continuous invertible power-series coordinate change, and reduction modulo (p^k,S^r) truncates uniquely. Hence the actual probe invariant factors are precisely those of the finite quotient
  **R/I≅Λ/(f,ω_n,p^k,(T−a)^r)≅X/(ω_n X+p^kX+(T−a)^r X).**
This removes any ambiguity about higher Tate-weight observations or the extra finite-level condition. It is valid for every D and every p-adic weight including w=0, a=0.

At r=1 the ring is Z/p^k, and the formula simplifies completely:
  **H_(n,k,1,w)≅Z/p^min(k, v_p(L_p(w,χ5)), n+v_p(w)).**
For w=0, interpret n+v_p(w)=∞, since ω_n(a)=0. For w≠0, log and exp on 1+p Z_p give v_p(u^(w p^(n−1))−1)=n+v_p(w). The other scalar is exactly f(a)=L_p(w,χ5). Formula uses the minimum of three ideal valuations, not division by a potentially zero scalar. Setting w=1 and k≤n recovers the exact #46914 full-twist character order p^min(k,D), while w=0 measures the ordinary first coinvariant (with valuation v_p f(0)). For n≥k the finite-level truncation is automatically inactive at all weights, and the scalar probe is governed by that p-adic L-value to precision k.

### 21.2 Explicit arithmetic from the same signed measure at every nilpotent order

The actual coefficients of f(a+S) needed in §21.1 are also finite signed moment sums, with no new analytic unknown. From §17, f(T)=∫ ω(b)^(-1)(1+T)^(-ℓ_p(b)) dν(b), where the finite residue mass is the integer w_(p^R mod5)(b mod5) (use W for this weight row below, to distinguish from the exponent w), and ℓ_p(b)=log_p⟨b⟩/log_p u. Since 1+a=u^w, expanding in the nilpotent variable gives
  [S^j]f(a+S)=u^(−wj)∫ ω(b)^(-1)⟨b⟩^(−w) binom(−ℓ_p(b),j) dν(b),   0≤j<r.
This follows from (u^w+S)^(-ℓ)=u^(−wℓ)(1+u^(-w)S)^(-ℓ); all binomial coefficients are p-integral by interpolation. For j=0 take R=k. For j≥1 take R=k+floor(log_p j)+1. Then modulo p^k the displayed coefficient equals the literal finite sum
  u^(−wj) Σ_{1≤b<p^R,p∤b} W_(p^R mod5)(b mod5) ω(b)^(-1)⟨b⟩^(−w) binom(−ℓ̄_p(b),j).
Here ℓ̄ is a representative of ℓ_p(b) modulo p^(R−1). Its binomial value is independent to the required precision by §17's Vandermonde bound, which works for negative p-adic arguments as well. If b,b' agree modulo p^R, their Teichmüller factors agree exactly, their principal-unit ratio is in 1+p^R and raising to −w preserves this congruence by log/exp. Their ℓ difference is divisible by p^(R−1), as before. This proves exact integrand constancy on cells. The finite-level polynomial ω_n(a+S) is equally literal: constant u^(wN)−1, higher coefficient binom(N,j)u^(w(N−j)) for j≤N, zero above, N=p^(n−1). Therefore all probe invariant factors can be recovered by finite linear algebra over Z/p^k: take the quotient of the free rank-r residue basis by the column spans of multiplication by these two truncated polynomials, and dualize. This is the actual signed measure of the project, not an arbitrary family of surrogate moments.

### 21.3 Complete conditional depth-one probe classification

Assume D=1. If λ≥2, §20 gives X≅O_L with T acting by a totally ramified degree-λ uniformizer β. For every w, a∈pZ_p has v_β(a)≥λ (or ∞), so v_β(β−a)=1 (unequal valuations). Thus the three constraints in §21.1 generate precisely the ideal β^m O_L, with
  **m=min(kλ,r,b_n),**
where b_n is the exact finite class-order exponent from §20, including its one possible cyclotomic resonance. By §20's balanced Smith shape, writing m=λ q+s, 0≤s<λ, the actual probe group (dual has same factors) is
  **H_(n,k,r,w) ≅ (Z/p^(q+1))^s ⊕ (Z/p^q)^(λ−s).**
Omit trivial summands. This is completely independent of w, including p-adic irrational weights, and no formal scalar estimate is substituted for the actual finite module.

In particular r=1 gives exactly Z/p for every n,k,w. Thus the ENTIRE family of rank-one cyclotomic-weight tests, not just the w=1 original full-twist test, cannot distinguish λ=2 from arbitrarily higher λ within this conditional Eisenstein branch; the actual ordinary class groups do distinguish them by their ranks and Smith factors. This is a precise loss-of-information theorem for the actual class component, not a claim that each λ arises at a golden prime. On the other hand for n large enough that b_n≥λ, the rank-r nilpotent probe at k=1 has order p^min(r,λ), so its saturation index recovers λ exactly. At larger k it recovers min(kλ,b_n), and at any n, taking r≥b_n and kλ≥b_n recovers the entire class group invariant factors. The scalar obstruction and its higher-dimensional resolution are therefore exact.

If λ=1, X≅Z_p and T acts by β∈pZ_p (the unique root of f). As f(β)=0 and f(0)≠0,f(p)≠0 by previous actual finite class control and finite WSS depth, β is neither 0 nor p. There is a unique p-adic weight w0=log_p(1+β)/log_p u, with w0 neither 0 nor 1; log convergence and the principal-unit isomorphism make this exact. For every w set ν=1+v_p(w−w0), or ∞ if w=w0. Then v_p(β−a)=ν by the principal-unit logarithm and unit ratio. Consequently
  **H_(n,k,r,w)≅Z/p^min(k,rν,b_n)**,
with r∞=∞. This is a cyclic probe for every r; even higher ranks cannot produce a noncyclic group when λ=1. Since D=1, 1+v_p(w0−1)=v_p(β−p)=1, so w0≠1 mod p. Also b_1=v_p(β)=1+v_p(w0). The ordinary class tower is as in §18, b_n=b_1+n−1.

The exact finite histogram over all p-adic weights follows: choose N≥k−1 and count w mod p^N (each exponent is constant on these cells). For each integer 1≤h≤min(k,b_n), H_(n,k,r,w) has exponent at least p^h iff w≡w0 mod p^(ceil(h/r)−1), hence exactly p^(N−ceil(h/r)+1) such weight classes. For h>min(k,b_n) there are none. Subtract successive counts to get each exact exponent histogram. In particular, in the conditional D=1 branch and n≥2,k=2, scalar order p² occurs for some weight iff λ=1 (if b_n≥2, true at n≥2); precisely one residue class mod p, namely w0 mod p≠1, supports it. If λ≥2 no scalar weight gives order p². Thus a finite extra-weight family distinguishes λ=1 from λ≥2, while further identification of λ above one requires higher-order probes.

**Scope.** The full tame monogenic module and conditional Eisenstein attachment are the actual prior source theorems, not assumptions about sampled primes. The probe pairing, finite moment substitution and explicit quotients are exact algebra. Synthetic examples below test the formulas, with no actual WSS prime asserted. No claim arbitrary λ or D occurs in golden primes, no conflation of a Jordan probe with an existing unramified extension of E_n, and no cryptographic application.

**Exact controls and native scope.** Independent-path Python exact replay dec29c-wss-nilpotent-twist-replay.py EXIT0: 144 direct shifted signed-measure coefficient panels against independent truncated substitution into A(T), 1,396,784 finite signed moment rows. For synthetic degree-one and higher Eisenstein cyclic presentations, 750 literal finite probes, 114,210 annihilator rows and the same number of orthogonal-pairing rows, 750 ideal-size duality checks, 1,905 invariant-factor counts, 270 scalar-min controls and 180 exact weight-histogram controls. Actual moment comparisons use selected small primes; the probe matrices are synthetic and do not assert a golden WSS example. Native GoldenNilpotentTwist compiled pinned Lean4.35 EXIT0 no warnings, seven standard-three-subset endpoints: pairing_coordinate, pairing_separates, annihilator_orthogonal, nilpotent_shift, clipped_scalar, jordan_saturation, clipped_balanced_layer. The last endpoint uses the actual staged previous GoldenEisensteinTower.balanced_layer supplier (the protected merge of that native module is a separate prior pipeline prerequisite). The complete true class-tower, Frobenius ring attachment and analytic moment integration remain written. Typed Scribe seven truthful finite algebra anchors.

Independent nonauthor mathematical review PASS against actual merged source §§17–20: the cyclic presentation, anti-diagonal finite ring pairing and annihilator/orthogonal equivalence, signed measure coefficient precision, scalar and nilpotent Tate weight formulas and both conditional depth-one cases. Separate exact direct ideal and quotient-coset enumeration checked 504 synthetic p=3 twist panels, 3,540 quotient cosets and 3,540 annihilator elements, and 1,260 torsion-layer comparisons, all PASS. No actual exceptional prime; native scope remains finite arithmetic. The portable exact replay is available in [experiments PR #4044](https://github.com/the-omega-institute/trureturing-experiments/pull/4044).

## 22. Minimal coefficient eigenfields, exact ramified weight criterion, and the class-length trace/norm ladder

**Repository-first.** Current protected dev c8d61469c3d871819868b2c9b458948b436be48f; source-theories WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md blob bcde9f7cad9f9fe5722bb3782dd5491d652d2ffc, merged §§18–19 (#1431) and §20 (#1434), actual #46914 and #47801 full-twist/analytic suppliers. §21's finite nilpotent twist extension subsequently merged in #1442; the present proof only needs the already merged monogenic and depth-one Eisenstein statements, and directly rederives scalar extended-coefficient Hom. Searches for WSS eigenfield and nilpotent twist found no duplicate. Local inputs are classical Eisenstein theory, tame Hensel and Krasner (Andrew Sutherland, MIT 18.785 [Lecture 11, Theorems 11.5, 11.9 and Lemma 11.12](https://math.mit.edu/classes/18.785/2016fa/LectureNotes11.pdf)) and the monogenic different (same [Lecture 12, Proposition 12.23 and Theorem 12.26](https://math.mit.edu/classes/18.785/2016fa/LectureNotes12.pdf)); main-theorem attachment remains the prior Mazur–Wiles/Ferrero–Washington source proofs. The new project result is the minimal ramified coefficient field needed for unbounded actual scalar twists, a finite residue criterion with exact tame depth histogram and a wild counterexample, and the trace/deep norm ladder recovered from actual class-tower length. This eigenfield is the local algebra generated by the Iwasawa eigenvalue γ−1, NOT the original golden-unit radical field of §§13–16. All statements about the actual golden branch remain conditional D=1, λ≥2; no actual WSS prime, no world priority or complex RH implication.

Notation: p odd ≠5, q=p−χ5(p), d=v_p F_q, D=d−1. Assume D=1 and λ≥2. By merged §20 the distinguished factor P(T)=Σ_{i=0}^λ a_i T^i of the actual characteristic series f(T)=U(T)P(T) is monic Eisenstein, and the actual ordinary tame χ5ω module X≅Λ/(f)≅O_L with L=Q_p(β), β a root of P and normalized v_β(β)=1. L is totally ramified degree λ with residue F_p, O_L=Z_p[β]. The actual finite class component A_n≅O_L/β^{b_n}O_L, with b_n as in §20. The normalized leading coefficient of f mod p is f_λ≡U(0) (unit). Section 17's analytic identity and §20 give the exact mod-p unit
    **c = a_0/p mod p = (χ5(p)F_q/p² mod p)/(f_λ mod p).**
Here f_λ is an actual signed-measure leading binomial moment after the coordinate change f(T)=A((1+p)/(1+T)−1). It is not an unknown choice of normalization.

### 22.1 Scalar twists over arbitrary finite coefficient fields

Let F/Q_p be any finite extension, O_F its integers, π uniformizer, e=v_F(p) normalized to v_F(π)=1, residue field size Q=p^f_res. For a∈π O_F, define the rank-one coefficient probe C_(F,k,a)=O_F/π^k with T acting by a (γ by 1+a) and tame ψ fixed. This is a continuous Λ-module: a is nilpotent modulo π^k. As with §21, no assumption C itself factors through the finite Γ/Γ_n; a map from A_n automatically has image satisfying that relation. Direct evaluation of the cyclic presentation A_n=Λ/(f,ω_n) shows every map determined by z with f(a)z=ω_n(a)z=0 in C, and hence
    **Hom_Λ(A_n,C_(F,k,a)) ≅ O_F/π^h, h=min(k, v_F(P(a)), v_F((1+a)^(p^(n−1))−1)).**
The isomorphism is as O_F-module, not canonical generator. Since U(a) unit for a∈m_F, its valuation is zero; a zero value has valuation ∞ throughout. The ideal annihilator in the chain ring O_F/π^k is exactly π^(k−h)C, which has the displayed cyclic quotient structure. For a=0 the finite-level power term vanishes. For a≠0, binomial expansion of y↦(1+y)^p−1 increases a positive valuation by at least one (and a zero result stays zero), so v_F of the finite-level term is at least n when n≥1. In particular n≥k always removes that truncation, for every choice of a. No root-of-unity case neglected.

At n,k increasing, unbounded probe length at a fixed a occurs iff P(a)=0; the finite-level term tends to valuation ∞ by the same recurrence. Even if a is allowed to vary within m_F, unbounded length forces a root in F by compactness of m_F and continuity of P. Therefore the minimum coefficient field supporting unbounded twists has degree λ and is an embedding of L; in every such finite F its ramification index is divisible by λ (since L totally ramified degree λ). Conversely F containing any root supports unbounded lengths. This is a precise representation-theoretic detection of the actual class eigenfield, not a claim that each probe is a new global field extension.

### 22.2 Exact first threshold and full tame histogram

For 0≠a∈m_F put m=v_F(a). Eisenstein structure gives v_F(a_0)=e, v_F(a_i)≥e for i<λ, so unless λm=e, the constant and monic terms have different valuations, all others strictly above e. Therefore
    **v_F(P(a))=min(e,λm) when λm≠e; v_F(P(0))=e.**
Thus exceeding the baseline e is possible only when λ divides e and m=e/λ. If these hold, write a=π^m z, z unit, p=π^e v, v unit. The scaled polynomial G(Z)=P(π^m Z)/π^e lies in O_F[Z] and reduces to Z^λ+ c·v̄, because all nonconstant lower terms have valuation >e. Consequently
    **v_F(P(a))>e iff λm=e and z̄^λ=−c·v̄ in the residue field.**
This is an exact first-step arithmetic criterion linking actual normalized Fibonacci digit c, analytic f_λ moment, and coefficient ramification. In particular if λ∤e then all scalar probes over that F have valuation ≤e, achieved at a=0 regardless of λ. When λ|e, the number of residue classes of a modulo π^(m+1) with valuation >e is either zero or gcd(λ,Q−1), depending on whether −c·v̄ belongs to the λ-power image in the finite cyclic residue group. At precision π^K, K≥m+1, each such class has Q^(K−m−1) representatives. No unproved equidistribution is used.

If p∤λ (tame eigenfield), the residual roots are simple. Hensel gives exactly one root Z* of G in each passing residue class. Conversely any root must be of this normalized valuation. Therefore the above first residual test is already *equivalent* to F containing an eigenroot. Moreover for a=π^m z in one passing class, Taylor or factorization G(Z)=(Z−Z*)H(Z), H(Z*) unit and H(z) unit in the residue class, gives
    **v_F(P(a))=e+v_F(z−Z*) = e−m+v_F(a−a*)**
with value ∞ exactly at a*. For every H≥1, at sufficiently fine residue precision K≥m+H, the number of weight parameters a mod π^K with depth ≥e+H is exactly d_root Q^(K−m−H), where d_root=0 or gcd(λ,Q−1) as above. Successive differences give the full above-baseline scalar-probe histogram. This applies to the actual eigenfield under the conditional golden branch, and is not a search over p.

The field itself is also explicit when p∤λ. Since β^λ=−a_0(1+Σ_(i=1)^(λ−1) (a_i/a_0) β^i), the parenthetic factor lies in 1+m_L and has a λth root v by Hensel, so β'=β/v satisfies β'^λ=−a_0 and is still uniformizer. Hence L=Q_p(λth-root(−a_0)). Since a_0/p is a unit and the ratio to any integer lift ĉ of c lies in 1+p Z_p, which is λ-divisible by Hensel, we get the canonical isomorphism class
    **L≅Q_p(λth-root(−p ĉ))** (choice of root up to Q_p-conjugacy).
Thus in the tame depth-one branch the actual minimal coefficient field is determined by λ and one normalized golden analytic-moment ratio, even though in the wild case more coefficient data can matter.

### 22.3 Exact different/discriminant and a finite wild certificate

Since O_L=Z_p[β], its different is (P'(β)). For each term i a_i β^(i−1), the normalized valuation is λ v_p(i a_i)+i−1. Finite valuations have distinct residues modulo λ because i=1,...,λ, so no cancellation between minimal terms. The residue degree is one, and hence the different exponent and rational p-adic discriminant exponent coincide:
    **δ = v_β(P'(β)) = v_p Disc(L/Q_p)
       = min_{1≤i≤λ} (λ v_p(i a_i)+i−1).**
It is also v_β(f'(β)), because f'=U'P+UP' and U(β) unit. This is a derivative of the same signed-moment series at the actual eigenroot, not an independent local-field parameter. For p∤λ the monic term yields δ=λ−1; when p|λ, all terms are ≥λ and the monic term gives δ≤λ−1+λ v_p λ. In all cases
    λ−1≤δ≤λ−1+λ v_p λ.
This recovers the familiar tame/wild different range, with the exact value supplied by actual coefficient data.

For a∈m_F, a finite high enough probe now certifies an embedding of L even in the wild case. If P(a)≠0, choose one root β_i in an algebraic closure maximizing t=v_p(a−β_i), v_p normalized rationally on the closure. For every j≠i, v_p(a−β_j)≤v_p(β_i−β_j) because it is ≤t and the nonarchimedean inequality applies (strict inequality to t gives equality). All derivatives P'(β_i) have the same valuation δ/λ by conjugacy. Thus
  v_p(P(a))=t+Σ_(j≠i) v_p(a−β_j)≤t+δ/λ.
If v_p(P(a))>2δ/λ, then t>δ/λ≥max_(j≠i) v_p(β_i−β_j), so by Krasner Q_p(β_i)⊂Q_p(a)⊂F. The case P(a)=0 immediate. Therefore
    **v_F(P(a))>2e δ/λ implies F contains an eigenfield.**
Using the explicit δ bound, choose K=floor(2e(λ−1+λ v_p λ)/λ)+1. With any n≥K, the existence of a mod π^K for which the scalar class probe length reaches K is equivalent to an embedding of L: this length criterion is P(a)≡0 mod π^K; any lift is integral and still satisfies it, so the bound implies containment; conversely an exact root gives such a residue. Thus even the wild eigenfield existence question over a specified finite F is a finite exact test (not a universal efficient algorithm or actual WSS existence proof). Its coefficients are supplied by actual f and finite residue moments (as §21).

The first residual equation alone is NOT sufficient in the general wild-Eisenstein setting. For any odd p take the synthetic distinguished polynomial P(T)=T^p−p, degree λ=p and P(p) valuation one (depth-one synthetic specialization). Set F=Q_p(α), α^p=p(1+p); its defining polynomial is Eisenstein with degree and ramification index p. At a=α, P(a)=p² has v_F=2p>e=p, so the first residual criterion passes. However F contains no root β of T^p−p. If it did, then η=α/β∈F satisfies η^p=1+p. Writing Y=η−1, (1+Y)^p−(1+p) is Eisenstein degree p, so Q_p(η) is a degree-p subfield of F and equals F. Its different exponent is p, since derivative p(1+Y)^(p−1) has normalized valuation p. But F=Q_p(α) has different exponent 2p−1, from derivative pα^(p−1), a contradiction. Both monogenic integral bases follow by Eisenstein. Hence residue matching and identical degree/baseline depth are insufficient without higher coefficient checks in wild cases. This is a synthetic counterexample to a tempting abstract sufficient test, not a golden prime example.

### 22.4 Exact trace and deep unit norm ladders of the class multiplier eigenfield

The monogenic multiplier ring Λ/(f) is naturally O_L; the actual class module X is isomorphic to it after choice of a cyclic generator, not canonically a ring on ideal classes. The following exact trace/norm connections refer to that local coefficient algebra and its uniformizer layers.

For every integer j≥0, trace of the ideal β^j O_L is exactly
    **Tr_(L/Qp)(β^j O_L)=p^floor((j+δ)/λ) Z_p.**
Indeed the inverse different is β^(−δ)O_L, the integral trace-dual of O_L. Trace values on β^j O_L all divisible by p^s iff p^(−s)β^j O_L lies in the inverse different: forward, multiplication by any element of O_L remains inside β^j O_L, so all products have integral trace after scaling; reverse is immediate. Since p O_L=β^λ O_L, inclusion holds iff j−λs≥−δ. This gives the exact greatest integer s, hence equality of trace ideals. In particular at j=b_n, the actual global class length identifies exactly the corresponding trace ideal. More precisely the trace on the algebra quotient O_L/β^b_n O_L is a well-defined additive map to Z_p/p^floor((b_n+δ)/λ), whose image has order p^[floor((b_n+δ)/λ)−floor(δ/λ)]. For a sublayer β^j O_L/β^b_n O_L, j≤b_n, replace floor(δ/λ) by floor((j+δ)/λ). This follows simply from the trace ideal inclusions. It does not canonically assign an actual class an absolute trace independent of the generator choice.

For j>λ/(p−1) the p-adic log and exp bijectively identify 1+β^j O_L with β^j O_L, preserving the normalized valuation; the standard power series estimates give convergence and isometry above that threshold. For such units log N=Tr log, by summing over field embeddings, and the norm lies in 1+p Z_p (its residue equals 1). Thus the exact trace ideal immediately gives the full deep norm subgroup:
    **N_(L/Qp)(1+β^j O_L)=1+p^floor((j+δ)/λ) Z_p,   j>λ/(p−1).**
That exponent is at least one since δ≥λ−1 and j≥1; p odd assures log/exp on pZ_p are inverse. This is exact surjectivity onto the displayed norm subgroup, not just a lower bound on norm valuation. At j=b_n beyond the threshold, the global class order and the derivative discriminant give the exact local deep norm filtration. The norm of β itself is (−1)^λ a_0 and its leading normalized digit was identified above. As a further congruence, for 0≠a∈pZ_p with j=λ v_p(a)−1>λ/(p−1), the ratio P(a)/P(0)=N(1−a/β) lies in the displayed norm subgroup, giving
    v_p(P(a)/P(0)−1)≥v_p(a)+floor((δ−1)/λ).
This is an additional exact relation between ordinary and shifted characteristic polynomial specializations. No claim these eigenfield norm groups coincide with the original golden Kummer norm groups.

**Scope.** Actual assertions are conditional on merged depth-one golden Eisenstein branch D=1, λ≥2. The wild counterexample is synthetic and proves only the insufficiency of residual matching in the abstract setting. The complete local-field and class-control attachment is written; arithmetic native coverage and exact controls separate. No unrestricted WSS existence or cryptographic claim.

**Exact controls.** Exact Python replay in [experiments PR #4050](https://github.com/the-omega-institute/trureturing-experiments/pull/4050) EXIT0: 3,600 first-threshold comparisons, 48 exact tame residue histograms across 24 synthetic coefficient-field profiles, three wild residual counterexamples (p=3,7,11), 54 derivative-different/determinant comparisons, 696 exact trace-ideal controls via multiplication-matrix traces, 1,776 deep unit norm lower-bound evaluations, 140 specialization norm-ratio checks and 432 finite cutoff comparisons. These synthetic controls test the algebraic formulas; no actual WSS prime is asserted. Native GoldenEigenfieldNorm compiled actual pinned Lean4.35 EXIT0/no warnings, ten theorem endpoints standard-three subsets: interior_grade_gt, nonresonant_grade, derivative_lower_grade, derivative_tame_min, trace_ideal_exponent, norm_ratio_shift, finite_cutoff, finite_cutoff_upper, closest_root_margin, wild_different_gap. Typed Scribe ten truthful arithmetic anchors. The extended class-field and local norm/trace attachment remains written, not native.

Independent nonauthor mathematical review PASS: actual conditional depth-one monogenic field, scalar/min criterion and tame histogram, synthetic wild different counterexample, nearest-root Krasner cutoff, trace-dual ideal and deep logarithmic norm all independently checked. Separate exact replay 108 synthetic Eisenstein profiles, 108 Bareiss derivative determinants, 2,052 Newton-sum trace ideal equalities and 1,820 literal deep norm valuations including 1,353 equality witnesses PASS. No new actual WSS prime.

## 23. Resonant class jump as exact cyclotomic contact, sharp noncyclotomic cutoff, and trace congruences

**Repository-first and scope.** The source-theories actual protected dev inspected at 9cebd6815451332a78b557f1c4320d2b5f04a893, WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md blob f6acecc5c37528088d84010cc3a5e5a87890be9a (§§18–21, including the exact §20 balanced Smith and resonance formula). The already peer-reviewed §22 coefficient-eigenfield trace and norm ladder is in source PR #1449, subsequently verified merged in actual dev. The ordinary tame class tower and actual characteristic factor come from §§18–20. Classical Krasner and monogenic Eisenstein inputs: Andrew Sutherland, MIT 18.785 [Lecture 11, 2021](https://math.mit.edu/classes/18.785/2021fa/LectureNotes11.pdf); local different and inverse-different trace duality as in §22. The result below is a new exact project constraint on the conditional golden WSS resonant class tower. No actual exceptional WSS prime or global existence claim.

### 23.1 The class jump determines the nearest cyclotomic root distance

Assume the actual §20 depth-one branch D=1 and resonant distinguished degree λ=(p−1)p^s, p odd ≠5, s≥0. Put h=p^s, k=s+1 and C=Q_p(ζ) for a primitive p^k-th root ζ. Let P be the actual monic Eisenstein distinguished factor, β its root, L=Q_p(β), and γ=1+β. Work in a common algebraic closure with normalized valuation w=λ v_p. For roots α_a=ζ^a−1 of Q(T)=Φ_{p^k}(1+T), 1≤a<p^k with p∤a, w(α_a)=1. The actual class jump is b_(s+2)=h+m, where m=w(Q(β)) is finite by §20 and m≥λ. Equivalently m is the exact coefficient minimum of §20. No actual root α_a equals β, since P≠Q.

Let t=max_a w(β−α_a), so t≥1 finite. Choose a nearest α_a. For b≠a, the root-root distances are w(α_a−α_b)=p^j when j=v_p(a−b), 0≤j≤s. Indeed ζ^(a−b) has order p^(k−j), and its shift by 1 has valuation 1/φ(p^(k−j)); this follows from the monic Eisenstein Φ_{p^(k−j)}(1+T). Relative to a fixed primitive a, there are c_0=(p−2)h roots b with j=0 and c_j=(p−1)p^(s−j) for 1≤j≤s. These counts are by the allowed nonzero residues mod p in the first case and the prescribed exact divisibility by p^j in the others. For any b≠a,
   w(β−α_b)=min(t,w(α_a−α_b)).
If the two arguments differ it is the strict ultrametric equality; if equal, ultrametric gives ≥t and maximality of t gives ≤t. Factoring Q therefore gives the exact function
   **m=F(t)=t+Σ_{j=0}^s c_j min(t,p^j).**
It is strictly increasing and F(p^j)=(j+1)λ. On [p^j,p^(j+1)] for 0≤j<s its slope is 1+Σ_{i>j} c_i=p^(s−j). Above h it has slope one and intercept δ_C=(s+1)λ−h. Consequently the actual class jump recovers the exact algebraic root distance by
   t=p^j+[m−(j+1)λ]/p^(s−j)   when (j+1)λ≤m≤(j+2)λ, 0≤j<s;
   t=m−[(s+1)λ−h]             when m≥(s+1)λ.
The boundary formulas agree. When s=0 only the second range is needed. This uses no rounded distances; fractional t is a rational exact invariant. Also δ_C is the different exponent: Q'(α_a) is the product of the other-root differences, yielding Σ c_j p^j=(s+1)λ−h.

### 23.2 Sharp high-jump cyclotomic containment, and forbidden integral contact levels

Every distinct root of Q is at distance w≤h from a given root. If m>(s+1)λ, then t>h, so Krasner's lemma applied to a closest α_a gives C⊂L. Both extensions have degree λ; hence **L=C**. In class length form:
   **b_(s+2)>h+(s+1)λ implies L=Q_p(ζ_(p^(s+1))).**
In particular noncyclotomic L forces the sharp upper bound b_(s+2)≤h+(s+1)λ.

The endpoint is genuinely noncyclotomic, and there are additional obstructions strictly below it. Suppose L=C. Necessarily t is an integer because w=v_C has value group Z. In fact **t cannot equal any p^j for 0≤j≤s**. For j=0, a uniformizer β and all primitive α_a have nonzero leading residues in the one-dimensional residue quotient of the maximal ideal modulo its square. The primitive α_a exhaust the nonzero leading residues: α_a/α_1≡a mod α_1. Therefore some α_a is closer than grade one. For 1≤j≤s, let α_a be a closest root and suppose t=p^j. The p primitive roots α_(a+u p^j), 0≤u<p (indices modulo p^k), are all allowed, and their differences from α_a have residues running through the entire F_p at grade p^j. Explicitly,
 α_(a+u p^j)−α_a = ζ^a[(ζ^(p^j))^u−1]
  ≡u ζ^a (ζ^(p^j)−1) mod the next uniformizer-ideal grade,
because ζ^(p^j)−1 has grade p^j. The leading coefficient of β−α_a can be cancelled by a choice of u. This gives distance >p^j, contradicting maximality. All of these leading-residue operations are within C, whose residue field is F_p.

Thus **m=(j+1)λ, 0≤j≤s, implies L≠C**; so does any m whose inverse t above is noninteger. This shows in particular that the upper bound for noncyclotomic L cannot be improved merely by one at the top endpoint. Indeed the abstract §20 synthetic model P=Q−p^(s+1) for s≥1 (and P=Q−2p when s=0) is monic Eisenstein with m=(s+1)λ, all ordinary cyclotomic quotients finite, and hence necessarily defines a noncyclotomic L. These examples do not assert any actual golden WSS prime.

The obstruction is exact as a compatibility classification of finite jump values attainable by an abstract cyclotomic Eisenstein presentation. For each integer t≥2 not equal to any p^j, 0≤j≤s, set α=ζ−1 and β=α+α^t in C. It is a uniformizer. Its degree must be λ: v_p(β)=1/λ, so the ramification index of Q_p(β) is a multiple of λ and is at most λ. Therefore its monic minimal polynomial P is Eisenstein. As the distances from α to other roots α_a have grades precisely p^j, none equals t. The strict ultrametric equality implies the nearest-root distance for β is precisely t, attained at α. In particular β is not any primitive p^k shifted root. Nor can 1+β be any other p-power root of unity: 1+β has shift valuation 1/λ, determining the order to be p^k. Thus every ordinary cyclotomic quotient for this abstract P is finite, and m=F(t).

Combining necessity and synthetic sufficiency, the exact possible m within cyclotomic model presentations are those whose inverse t is an integer ≥2 distinct from p^0,...,p^s. This is compatible with the earlier §20 construction showing every integer m≥λ can appear in abstract Eisenstein presentations without requiring the eigenfield to be cyclotomic. Below the high-jump cutoff, meeting the compatibility test alone does not prove that a particular actual P is cyclotomic; it states exact absence of the jump-only obstruction.

### 23.2a Exact intermediate cyclotomic intersection at each jump boundary

The same contact function also detects intermediate cyclotomic fields, not only the full degree-λ one. Set C_r=Q_p(ζ_(p^r)), 1≤r≤k=s+1, as nested subfields of C=C_k. Then
  **m>rλ implies C_r⊂L; m=rλ implies C_r⊄L.**
For the first statement, t>p^(r−1). Let j=k−r=s+1−r and let ζ_a be a closest primitive p^k-th root. Write η=γ/ζ_a, so w(η−1)=t. Under p-th powering of η the grade x evolves by min(px,x+λ), with equality unless x=h; at x=h the next grade is at least ph>h. This follows from binomial valuations just as in §20, and applies in the algebraic closure with the same normalized w. Thus w(η^(p^j)−1)>h exactly when p^j t>h: before crossing h it multiplies by p, at or after crossing the grade stays above h for all subsequent steps. In the present strict case γ^(p^j) is closer than grade h to ζ_a^(p^j), a primitive p^r root. All distinct conjugates of the latter over Q_p have difference grade at most h, irrespective of r (the largest difference grade comes from a primitive p root shift). Krasner gives C_r⊂Q_p(γ^(p^j))⊂L.

Now m=rλ, so t=p^(r−1) and w(γ^(p^j)−ζ_a^(p^j))=h precisely; before the final grade h each of the j powering steps is strictly below h and multiplies the grade by p. Suppose C_r⊂L. For r≥2, the p roots ζ_a^(p^j) times all p-th roots of unity have differences from ζ_a^(p^j) whose leading coefficients exhaust F_p at grade h. They are all primitive p^r roots, and the argument holds in L because L is totally ramified with residue field F_p and w normalized to integers. Thus one of them, say ζ_r', is strictly closer than h to γ^(p^j). For r=1, use instead all p−1 primitive p roots: γ^(p^j)−1 has grade h (by the same sub-threshold binomial recursion starting at w(γ−1)=1); the shifts of primitive p roots have nonzero leading coefficients exhausting all nonzero residues at grade h. Hence again some primitive ζ_r' is closer than h.

Every root χ of X^(p^j)−ζ_r' is a primitive p^k-th root; for j=0 the factor is linear. Distinct such roots (if j≥1) have pairwise difference grade ≥p^r, since their ratio has order dividing p^j and the smallest normalized shift grade is p^(s−j+1)=p^r. By the definition of t, every w(γ−χ)≤t=p^(r−1)<p^r. Factoring the polynomial therefore gives
 w(γ^(p^j)−ζ_r')=Σ_χ w(γ−χ)≤p^j p^(r−1)=h,
contradicting the closer lower root just constructed. This rules out C_r⊂L at the exact boundary.

In particular for **2≤r≤k and m=rλ, L∩C=C_(r−1)** exactly: the strict first result for r−1 supplies C_(r−1)⊂L, the second excludes C_r, and the cyclic group Gal(C/Q_p) has only one subextension of each degree. Any extension inside C strictly containing C_(r−1), whose degree is (p−1)p^(r−2), necessarily contains C_r, since the remaining degree is a power of p. At r=1 the full C_1 is excluded but proper tame subfields may lie in the intersection. This exact intersection identifies the number of complete p-power cyclotomic layers at every integer threshold class jump. In particular the synthetic top endpoint of §23.2 has precisely C_(k−1) as intersection when k≥2, not merely a noncyclotomic eigenfield. No statement about the actual WSS prime existence follows.

### 23.3 Arithmetic constraints on characteristic coefficients and power traces

A strong actual jump has further independently checkable consequences for the actual distinguished P=Σ a_i T^i. If L=C, the different grade is δ_C. For an Eisenstein uniformizer β, the unique minimal derivative grade of §22 is
  δ_L=min_(1≤i≤λ) [λ v_p(i a_i)+i−1].
Indeed nonzero summands in P'(β) have distinct grades modulo λ. Since δ_C=(s+1)λ−h, its residue mod λ determines the unique minimizing index i*=λ−h+1. Thus if L=C:
  v_p(i* a_(i*))=s;
  v_p(i a_i)≥s+1 for 1≤i<i*;
  v_p(i a_i)≥s for i*<i≤λ.
At s≥1, i*=(p−2)p^s+1 is prime to p, so v_p(a_(i*))=s exactly. At s=0, i*=λ is the leading coefficient derivative index and the condition is automatic for tame Eisenstein. All inequalities use v_p(0)=∞. By contraposition any violation of this finite coefficient pattern forces a noncyclotomic L and b_(s+2)≤h+(s+1)λ. These constraints concern the exact distinguished factor, not the raw signed measure without Weierstrass factorization.

For m>(s+1)λ, let ζ' be a closest primitive root of unity with α'=ζ'−1, and write γ=ζ'(1+ε), w(ε)=t>h. For every positive integer j,
  w(γ^j−ζ'^j)=t+λ v_p(j).
For j prime to p, the first binomial term is the unique minimum since the linear coefficient is a unit; for each p-power step w>h=λ/(p−1), the linear term is uniquely minimal and increases grade by λ. Multiplying by ζ'^j does not change valuation. By §22 inverse-different trace ideal, Tr_C/Qp of an element of grade ≥g lies in p^floor((g+δ_C)/λ) Z_p. Substituting g=t+λv_p(j), δ_C+t=m, proves
  **Tr_L/Qp(γ^j) ≡ c_(p^k)(j) mod p^(floor(m/λ)+v_p(j))**
where the cyclotomic Ramanujan trace c_(p^k)(j) equals λ if p^k|j, equals −h if p^(k−1)|j but p^k∤j, and zero otherwise. This elementary trace formula follows by subtracting the sum over p-divisible indices from the sum over all p^k-th roots, or by finite geometric sums. The left side can be computed from the companion matrix of P plus identity by Newton sums; thus this is a finite coefficient congruence family, not merely an abstract local field identification.

Also N_C/Qp(ζ')=1 (the constant of Φ_(p^k) is 1 and λ is even), and §22 logarithmic deep-unit norm ladder applies since t>λ/(p−1). It gives
  **P(−1)=N_L/Qp(γ) ≡1 mod p^floor(m/λ).**
The equality uses λ even and the definition of P as minimal polynomial of β. Failure of either required congruence rules out the proposed strong jump. These are honest conditional class/Fibonacci-depth constraints; no claim that the coefficient eigenfield is the original golden Kummer field or that any actual WSS prime exists.

**Exact controls.** Portable Node BigInt arithmetic replay (synthetic p=3,7,11, s up to 3, exact coefficient reduction modulo p^24; all decisive grades below the truncation threshold) passed 5,042 literal cyclotomic root-pair distances, 529 prescribed abstract perturbation values and inverse contact comparisons, 70 explicitly constructed cyclotomic uniformizers and exact product grades, 191 additional no-tie-contact samples, 175 trace congruences and 25 independently computed multiplication-determinant norm congruences, 192 literal lower-root power contact threshold comparisons, and 7 exact top-endpoint noncyclotomic classifications. The field identification, impossibility and compatibility proofs above stand independently of finite controls. No native claim in this tranche until a separately checked candidate exists.

Independent nonauthor mathematical audit PASS for original §23 and added §23.2a: exact root-contact function and inversion, sharp forbidden contact/compatibility classification, derivative pattern, strong trace/norm congruences, strict lower-root Krasner threshold and exact cyclotomic intersection at the boundary. Independent polynomial-basis replay: 2,180 ordered root distances, 42 product and nearest grades, 204 exact inversion checks, 230 strong trace congruences, all PASS. Both portable exact replays are available in [experiments PR #4052](https://github.com/the-omega-institute/trureturing-experiments/pull/4052).

## 24. Exact finite cyclotomic signed measure, field-intersection tests without Weierstrass factorization, and a global class-jump cap

**Repository-first and scope.** Actual protected source-theories dev a6caee63745560da9fc79ea00d96d6f8163c5657, WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md blob 21a6c8714dc8c61c4e3b05e3897f1eeda220d39c, contains merged §§17–23: actual regularized signed measure, analytic moment, monogenic class tower, exact depth-one Eisenstein resonance, coefficient eigenfield, and cyclotomic intersection thresholds. This section connects the finite measure directly to the exceptional class jump, *without* first computing the Weierstrass factor P or the finite class group. It also rules out arbitrarily large actual resonant class jumps for a fixed p and resonant degree, contrasting the unbounded synthetic models of §20. The proof uses the actual §17 measure and f(T)=A_p((1+p)/(1+T)−1) orientation of §§18–20, elementary resultant/norm identities, cyclotomic Eisenstein and finite Fourier orthogonality. No new actual WSS prime, no global existence claim.

### 24.1 The actual resonant jump is a finite cyclotomic integer valuation

Put u=1+p, h=p^s, k=s+1, n=p^k=ph, λ=(p−1)h. As in §20 assume actual golden depth D=d−1=1 and distinguished degree λ resonant, s≥0, p odd ≠5. Write P for the actual monic Eisenstein distinguished polynomial, f=UP for the characteristic series, β for a root and L=Q_p(β). The exceptional class jump b_(s+2)=h+m uses m=v_β(Q(β)), Q(T)=Φ_{p^k}(1+T). By §20, P and Q are distinct and m finite. Let ζ be a primitive p^k-th root and C=Q_p(ζ), α=ζ−1. Since L and C are both totally ramified of degree λ, with residue degree one,
 v_β(Q(β))=v_p(N_(L/Qp)(Q(β)))=v_p(Res(P,Q))
 =v_p(Res(Q,P))=v_α(P(α)).
The resultant sign does not affect valuation; either norm equality follows immediately from the product over all embeddings. The unit U(α) is a unit by topological nilpotence of α and U(0)∈Z_p^×. Thus
   **m=v_α(f(ζ−1))=λ v_p(f(ζ−1)).**
Here the normalized v_α is λ times the extension of v_p. This is an exact symmetry of the actual class jump, not an approximation by polynomial truncation.

Use the actual §17.3 integral with ℓ(b)=log_p⟨b⟩/log_p(u) and Teichmüller unit ω(b). The coordinate substitution for f gives, at any topologically nilpotent argument T,
  f(T)=∫ b^(-1) [u/(1+T)]^ℓ(b) dν(b)
      =∫ ω(b)^(-1) (1+T)^(-ℓ(b)) dν(b).
The p-adic binomial identities and u^ℓ(b)=⟨b⟩ give the equality; in particular when 1+T=ζ, the continuous exponent depends only on ℓ(b) mod p^k. Indeed equality with the finite group power follows by continuity from integer exponents. Define the cylinder masses for a=0,...,n−1,
  **B_a=∫_(ℓ(b)≡a mod p^k) ω(b)^(-1) dν(b).**
Both the cylinder indicator and the Teichmüller integrand are exactly constant on unit residue classes mod M=p^(k+1), not merely congruent to limited precision: the ω-coordinate depends only on reduction mod p, and the principal-unit exponent mod p^k is equivalent to the residue of the principal unit mod p^(k+1). There is a unique residue b=[τu^a]_M in 1,...,M−1 for each τ∈μ_(p−1)(Q_p) and each a. The actual measure ν assigns the exact integer weight w_(M mod5)(b mod5) from its four-row table in §17.2. Therefore
  **B_a=Σ_(τ∈μ_(p−1)(Q_p)) w_(M mod5)([τu^a]_M mod5) τ^(-1)**
as an exact finite algebraic expression. In particular the B_a belong to the image of the ring of integers of K_0=Q(μ_(p−1)) under the chosen p-adic embedding; they are not merely finite approximations. Writing E=f(ζ−1), we have
  **E=Σ_(a=0)^(n−1) B_a ζ^(−a), m=λ v_p(E).**
Thus E is an algebraic integer in K=Q(μ_(p−1),μ_(p^k)). It is nonzero by P≠Q and U a unit. Since ζ^(-1) is also primitive, the same formula may be read using X=ζ^(-1) as the root. Relative field norm identity:
  **m=v_p(N_(K/K0)(E))**
at the chosen embedding K_0→Q_p. Indeed all λ embeddings over K_0 restrict on the p-adic cyclotomic local field to its λ conjugates; the selected p-adic norm has residue degree 1. This alternative computes the exact jump via a finite cyclotomic character sum and determinant; it does not require P or a local root of P.

### 24.2 Exact signed sibling criteria and intermediate intersection

For 0≤a<h, 0≤j<p−1, define
 D_(a+jh)=B_(a+jh)−B_(a+(p−1)h).
Cyclotomic relation Σ_(j=0)^(p−1) X^(jh)=0 at X=ζ^(-1) yields
 E=Σ_(i=0)^(λ−1) D_i X^i
  =Σ_(i=0)^(λ−1) C_i (X−1)^i,
 where C_i=Σ_(b=i)^(λ−1) binom(b,i)D_b.
This binomial transform is integer triangular with diagonal ones and integer inverse (substitute X=1+Y, then Y=X−1). The coefficients lie in K_0⊂Q_p under the chosen embedding. Since X−1 is a uniformizer, summands in the last expansion have distinct grades modulo λ:
  **m=min_(0≤i<λ) [λ v_p(C_i)+i].**
For any integer r≥1 this gives the exact tests
  m≥rλ iff all D_i∈p^r Z_p;
  m>rλ iff all D_i∈p^r Z_p and C_0=Σ_i D_i∈p^(r+1) Z_p.
Equivalently, m=rλ iff all sibling differences vanish mod p^r but their total C_0 does not vanish mod p^(r+1). More generally if m≥rλ and 0≤j<λ, m≥rλ+j iff C_0,...,C_(j−1)∈p^(r+1) Z_p; for j=0 this is vacuous. This is an exact finite coefficient hierarchy, not an inference solely from a residue root criterion.

These are literal finite signed-moment tests: for precision p^R evaluate τ by τ_t≡t^(p^(R−1)) mod p^R for representatives t=1,...,p−1, since t=ω(t)⟨t⟩ and ⟨t⟩^(p^(R−1))≡1 mod p^R, while the Teichmüller part is fixed by raising to p^(R−1). To obtain the residue b in the finite formula use τ mod p^(k+1), independent of R. The exact algebraic weight formula works at arbitrary R; no cell refinement beyond M is needed. In particular for all intermediate levels 1≤r≤k, computing modulo p^(r+1) uses only Teichmüller arithmetic mod M=p^(k+1) and the same finite weight table.

Combining with §23.2a, for 1≤r≤k, the vanishing of all sibling differences modulo p^r plus C_0 modulo p^(r+1) **certifies C_r(field)=Q_p(ζ_(p^r))⊂L**. If all sibling differences vanish mod p^r and C_0 has exact valuation r, the field C_r is excluded. If r≥2 the exact intersection L∩Q_p(ζ_(p^k))=Q_p(ζ_(p^(r−1))) follows in this boundary case. C_0 here denotes the scalar total difference, distinct from the field notation. These are direct signed-measure criteria for §23's exact class-field alternatives. They are conditional on the actual resonant D=1 branch, not a claim for arbitrary primes and arbitrary λ.

### 24.3 Direct normalized Fibonacci quotient congruence at a resonant jump

Let x∈pZ_p and v=1+x. On a cylinder ℓ(b)≡a mod p^k the power v^(-ℓ(b)) is congruent to v^(-a) modulo p^(k+1). This follows from v∈1+pZ_p and exponent difference divisible p^k, by elementary p-adic binomial valuation. Hence
 f(x)≡Σ_a B_a v^(-a) mod p^(k+1).
Suppose m≥rλ for 1≤r≤k. All D_i are divisible p^r; v^(-i)≡1 mod p, so the weighted difference sum Σ_i D_i v^(-i)≡C_0 mod p^(r+1). For each fixed a<h, decompose B_(a+jh)=B_(a+(p−1)h)+D_(a+jh) for j<p−1. Also
 Σ_(j=0)^(p−1) v^(-jh)≡p mod p^(k+1).
Indeed v^(-h)=1+z, v_p(z)≥k; the linear sum coefficient Σ j=p(p−1)/2 is divisible p since p is odd, and every term of order at least two is divisible p^(2k)⊂p^(k+1). Combining proves
  **f(x)/p ≡ Σ_(a=0)^(h−1) B_(a+(p−1)h) v^(-a) + C_0/p mod p^r.**
Division is legitimate because this congruence before division is modulo p^(r+1), each term on the right before division is p-integral and divisible by p, and f(x) has valuation one in the actual Eisenstein branch (x∈pZ_p and λ≥2). At strict m>rλ the correction C_0/p vanishes mod p^r; at the exact boundary m=rλ it has exact valuation r−1 and cannot be omitted.

At x=p, f(p)=A_p(0)=L_p(1,χ_5) is the exact golden asinh identity of §17.1. With q=p−χ_5(p), d=2 and F_q the actual Fibonacci integer, this yields the exact congruence
 [χ_5(p) F_q/p²] · Σ_(j≥0)(−1)^j binom(2j,j)5^j F_q^(2j)/(16^j(2j+1))
  ≡ Σ_(a<h) B_(a+(p−1)h) u^(-a) + C_0/p  mod p^r.
The infinite series is the actual p-adic convergent correction; to any r use finite truncation justified by §17.1 (truncation j≥r+1 certainly sufficient after dividing by p once more). At r≤3 for p≥7, and r≤3 for p=3, the correction beyond the first term is zero modulo p^r since d=2 and its first valuation after division by p is 3d−2−v_p(3)≥3; for larger r keep the exact correction. At x=0 the same formula gives f(0)/p, and subtracting cancels the boundary term:
  [f(p)−f(0)]/p ≡ Σ_(a<h) B_(a+(p−1)h)(u^(-a)−1) mod p^r.
Thus the exact class-jump alternatives impose explicit normalized Fibonacci and characteristic-series congruences with the *actual finite signed reciprocal measure*. No approximated golden constant is used.

### 24.4 A finite global ceiling for the actual resonant class jump

The exact algebraic integer E in §24.1 imposes a bound that does not exist for abstract monogenic Eisenstein models. Write d_0=φ(p−1); since the conductors p−1 and p^k are coprime, [K:Q]=d_0 λ. At p the tame cyclotomic polynomial splits completely into distinct roots in Q_p: its roots in F_p are primitive (p−1)-th roots, and Hensel lifts them uniquely. Over each of these d_0 embeddings, the p-power cyclotomic factor is totally ramified of degree λ by its shifted Eisenstein polynomial. Thus each completion at p has residue degree one and e=λ. Because E is an algebraic integer, all its local valuations at primes above p are nonnegative. At the chosen prime its normalized valuation is m. Therefore the nonzero rational integer N=N_(K/Q)(E) satisfies
  **p^m divides N, hence p^m≤|N|.**
This can also be seen by taking the product of the d_0 relative norm conjugates; their p-adic valuations sum and the selected one equals m.

For each a define n_a to be the number of nonzero signed weights in the exact expression for B_a, so n_a≤p−1. Under every complex embedding of K_0, |B_a|≤n_a because each Teichmüller root maps to a root of unity and each weight is −1,0,+1. For a complex embedding σ of K_0, let E_b^σ=Σ_a σ(B_a) exp(−2πiab/n), 0≤b<n. Orthogonality of the n roots of unity gives the exact finite Parseval identity
 Σ_(b=0)^(n−1)|E_b^σ|²=n Σ_a |σ(B_a)|²≤n Σ_a n_a².
Only the b prime to p occur among the λ embeddings of K over that σ. Since N is nonzero, all such primitive values are nonzero. By arithmetic-geometric mean for their λ squared absolute values,
 Π_(p∤b)|E_b^σ| ≤ [(n/λ)Σ_a n_a²]^(λ/2).
Multiplying over all d_0 tame embeddings proves the sharper bound
  **p^(2m) λ^(λ d_0) ≤ |N|² λ^(λ d_0) ≤ [n Σ_a n_a²]^(λ d_0).**
In particular Σ n_a² ≤ n(p−1)² and n²(p−1)²/λ=p^(k+1)(p−1)<p^(k+2). Thus a simple integer ceiling is
  **2m < λ φ(p−1)(k+2).**
Equivalently for the actual class length, 2[b_(s+2)−p^s] < λ φ(p−1)(s+3). The sharper certificate is an integer comparison using the actual literal signed-cell nonzero counts n_a; one may also compute N directly as an exact integer determinant. These formulas give a finite global constraint on the actual high resonant class jump for every fixed p and resonant degree. They do not require an upper bound on λ itself and are not a bound on the existence of WSS primes. They are distinct from §20's abstract construction: those synthetic Eisenstein polynomials can realize arbitrarily large m at fixed p,λ because they need not come from this particular bounded finite cyclotomic integer E.

**A strictly data-dependent integer energy certificate.** The primitive-root restriction can be incorporated exactly, rather than bounding by total Fourier energy. Choose a primitive tame root τ and express B_a=Σ_(t=0)^(p−2) w_(a,t) τ^(−t), with the literal integer w_(a,t)=w_(M mod5)([τ^t u^a]_M mod5). Let W_(a,j,l,t)=w_(a+jh,t)−w_(a+lh,t), for 0≤a<h and 0≤j<l<p. Put R_d(z)=Σ_(ξ primitive d-th root) ξ^z, the integer Ramanujan sum, here d=p−1; its elementary divisor formula is R_d(z)=Σ_(c|gcd(d,z)) c μ(d/c).

For a fixed tame embedding σ, the Fourier modes with b divisible p span exactly the vectors constant on each sibling set {a+jh:0≤j<p}: all such modes are constant on those sets, orthogonal, and number h. Thus removing the within-sibling mean projects onto the primitive modes. Parseval and the elementary squared-difference formula give
 Σ_(p∤b)|E_b^σ|² = n Σ_(a,j)|σ(B_(a+jh))−mean_a^σ|²
   = h Σ_(a<h)Σ_(j<l)|σ(B_(a+jh)−B_(a+lh))|².
Sum over the d_0 tame embeddings, expanding each absolute square and using the integer Ramanujan traces. Hence the exact total squared complex energy of all λd_0 conjugates of E is the nonnegative integer
  **S=h Σ_(a<h) Σ_(0≤j<l<p) Σ_(t,z=0)^(p−2) W_(a,j,l,t)W_(a,j,l,z) R_(p−1)(t−z).**
It is positive because E≠0. Applying AMGM to *all* λd_0 squared conjugates gives the sharper purely integer certificate
  **p^(2m)(λd_0)^(λd_0) ≤ |N|²(λd_0)^(λd_0) ≤ S^(λd_0).**
No complex roots need to be numerically approximated to compute S. Since S≤d_0 n Σ n_a², this bound is no weaker than the previous per-tame energy cap. It exploits the actual signed sibling differences and primitive Fourier observations, making the class-size restriction a literal finite combinatorial integer certificate linked to the §23 intersection alternatives.

**Exact controls.** Portable Node BigInt replay uses fixed p=3,7,11, k≤3, never a prime search. It enumerates 524 actual signed Teichmüller cells (all distinct and exhaustive in six panels), checks 24 exact substitution/grouping and harmonic identities, independently constructs six full tensor multiplication determinants for global cyclotomic norms and checks all eleven selected tame local valuations against their total p-adic norm valuation, six sharp integer norm bounds, and six exact primitive-energy integer bounds. Also 80 deliberately synthetic cylinder threshold/boundary cases and 240 exact substitution/Fibonacci-side formal congruence controls PASS. Actual selected small primes test arithmetic construction only; the conditional D=1 resonant theorem is proved independently and no actual exceptional prime or native formalization is asserted here.

Independent nonauthor mathematical audit PASS, including exact finite cylinder constancy (not merely residue approximation), resultant/local norm equality, nonzero cyclotomic integer, all tame embeddings, global norm bound, exact normalized Fibonacci correction, and final primitive Fourier orthogonality/Ramanujan energy refinement. Independent Python replay: 1,714 signed Teichmüller cells on six fixed panels, 11 exact local determinants, 24 grouped/refined substitutions with 15,184 refinement rows, six normalized Fibonacci congruences, all EXIT0. Both portable replays are available in [experiments PR #4058](https://github.com/the-omega-institute/trureturing-experiments/pull/4058). The author's exact determinant replay additionally checks six sharpened primitive energy integer inequalities; the independent script does not separately replay that refinement.

## 25. Actual signed-measure symmetry, two-level orbit energy, and a uniformly sharper arithmetic ceiling

**Repository-first scope.** The actual protected source-theories dev inspected at a285eee50296f125cfb092156c1a27e28beb6014, WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md blob 5f88a43d5b0caf16f05a87fcc1321af611226071 contains merged §24, including the exact signed cylinder masses and cyclotomic integer E, plus the primitive Fourier energy certificate. The result here derives exact adjacent-level orbit energy and sharper universal bounds using the literal signed measure of §17. It does not assume an abstract arbitrary Eisenstein polynomial, does not search for an actual WSS prime, and does not claim such a prime exists.

Let p odd ≠5, k=s+1≥1, h=p^(k−1), n=p^k, M=p^(k+1), q=p−1, λ=qh, d_0=φ(q), and D_tot=λd_0. As in §24, in the actual depth-one resonant branch D=1 the exact class jump b_(s+2)=h+m is determined by m=λ v_p(E), where E=f(ζ−1)∈K=Q(μ_q,μ_n) is the nonzero cyclotomic integer. Write E using the exact cells b_(a,t)=[τ^t u^a]_M, 0≤a<n, 0≤t<q and a primitive Teichmüller root τ of order q, u=1+p. Let w_M(b)=w_(M mod5)(b mod5), the actual signed table in §17, and w_(a,t)=w_M(b_(a,t)). Thus
 E=Σ_(a,t) w_(a,t) τ^(-t) ζ^(-a).
The matrix w refers only to literal finite residue cells, with entries −1,0,+1.

### 25.1 Exact factor of two and simultaneous norm valuation

The signed table satisfies w_M(M−b)=−w_M(b) (check its four rows or use the definition by the quadratic χ_5 and reindexing). Since q is even and τ^(q/2)=−1, the cell (a,t+q/2) is M−b_(a,t) and has opposite weight. But its Teichmüller factor is also opposite. Thus the paired terms in E coincide, so
   **E/2=Σ_(0≤a<n,0≤t<q/2) w_(a,t) τ^(-t) ζ^(-a)**
is an algebraic integer in K. This is an exact algebraic factor, not a rounded or p-adic estimate. The same pairing holds for every primitive tame conjugate (their exponents are odd). In §24, p splits entirely in the tame cyclotomic extension K_0=Q(μ_q) and each of its d_0 completions extends to the same totally ramified degree λ cyclotomic factor. Write m_j for the normalized local grades of E at all primes above p, indexed by primitive tame embeddings j∈(Z/q)^×. Then
 M_tot=Σ_j m_j=v_p(N_(K/Q)(E)), m≤M_tot.
All grades are nonnegative integers since E is integral. As E=2(E/2), D_tot=[K:Q], and p is odd,
   **2^(D_tot) p^(M_tot) divides |N_(K/Q)(E)|.**
This strengthens the §24 lower bound for the global norm and applies simultaneously to all primitive tame local grades. The actual golden m is one summand; no assumption that other tame branches have depth one is needed.

### 25.2 Exact primitive energy via two-level tame subgroup orbit sums

For each divisor d of q, let H_d⊂μ_q(Q_p) be the unique subgroup of order d acting on unit residue cells modulo M by multiplication. Define
  V_d(M)=Σ_(H_d-orbits O of units mod M) (Σ_(b∈O) w_M(b))².
At the coarse modulus M/p=p^k use the same definition with the exact coarse signed weights w_(M/p)(b). There are n(q/d) fine orbits, indexed by a and by t modulo q/d. Thus if
  G_(a,t)=Σ_(j=0)^(d−1) w_(a,t+j q/d), 0≤t<q/d,
then V_d(M)=Σ_(a,t) G_(a,t)².

Consider all tame Fourier exponents j divisible by d (including j=0) and all wild frequencies b mod n. Restricting tame exponents to multiples of d makes the corresponding Fourier values the finite two-dimensional Fourier transform of G on Z/n×Z/(q/d), up to the harmless minus sign in exponents. Orthogonality therefore gives total squared absolute energy n(q/d)V_d(M). The imprimitive wild frequencies are precisely b divisible p; the corresponding Fourier projection groups the p siblings a=a0+ih, 0≤a0<h. The signed measure refinement law §17 gives the exact coarse identity
  Σ_(i=0)^(p−1) w_(a0+ih,t)=w_(M/p)([τ^t u^a0]_(M/p)).
Indeed these are all p lifts of that coarse residue because u has order p^k modulo M and u^h has order p there; the tame coordinate stays fixed. Thus the orbit sums of p siblings equal the corresponding coarse orbit sums. The imprimitive Fourier values are precisely the full Fourier transform of the coarse array with dimensions h and q/d. Their total squared energy is h(q/d)V_d(M/p).

Subtracting gives the exact squared energy of all wild primitive and tame d-divisible frequencies:
  **S_d=(q/d)h [p V_d(M)−V_d(M/p)].**
In particular S_d≥0 and integer. Let S_prim be the energy of exactly the primitive tame exponents and the primitive wild ones, the global conjugates of E from §24. The multiplicative indicator identity 1_(gcd(j,q)=1)=Σ_(d|gcd(j,q)) μ(d) gives
  **S_prim=Σ_(d|q) μ(d) S_d.**
All even d give V_d(M)=V_d(M/p)=0, because each H_d-orbit contains paired b and −b whose weights cancel. Thus only odd divisors of q appear. This is an exact two-level, integer orbit representation of the §24 Ramanujan energy, distinct from evaluating all pairs of siblings and all tame trace differences. In particular
  **0<S_prim≤S_1**, with equality when q is a power of two, since the only odd divisor in that case is 1. Positivity uses E≠0 on the conditional actual branch. The inequality simply restricts a sum of nonnegative squared complex Fourier values; Möbius signs do not alter it.

Global AMGM applied to D_tot nonzero conjugates gives |N(E)|²≤(S_prim/D_tot)^(D_tot). Since E/2 is integral, combining with the norm divisibility proves the exact integer certificate
  **p^(2M_tot) (4D_tot)^(D_tot) ≤ S_prim^(D_tot) ≤ S_1^(D_tot).**
The same inequalities hold with M_tot replaced by the actual m. This is a strictly stronger form of the prior §24 energy certificate, with the extra global factor four and no need to approximate roots of unity. The orbit formula can also certify the exact energy by arbitrary integer arithmetic using two adjacent signed tables only.

### 25.3 Closed actual cell support formula and uniform improved ceiling

For an integer R≥1 coprime to five, let T(R)=Σ_(0≤b<R) w_R(b)² count nonzero signed cells, including nonunits. The support positions of the four rows of §17 are respectively {2,4}, {3,4}, {1,2}, {1,3} for R≡1,2,3,4 mod5. Counting full five-blocks and the terminal partial block gives the exact formula
  **T(R)=(2R+c_(R mod5))/5**, c_1=−2,c_2=−4,c_3=4,c_4=2.
The definition w_r(b)=−(1/5)Σ_(j=0)^4 j χ_5(b+rj) yields the exact scaling
  w_(pR)(pb)=χ_5(p)w_R(b)
for every integer b, because χ_5 is multiplicative on all residues (including zeros). Consequently the number W(R) of nonzero signed *unit* cells at R=p^a, a≥1, is exactly T(R)−T(R/p): remove the multiples of p, whose squared weights are precisely the coarse squared weights. In particular V_1(R)=W(R).

Substituting into the S_1 formula and canceling λ=qh gives the closed norm ceiling
  **p^(2M_tot) (4d_0)^(D_tot) ≤ [p W(p^(k+1))−W(p^k)]^(D_tot).**
This is an exact integer constraint using four residues mod 5 and two evaluations of T, not any Teichmüller lifts or floating-point logs. It also applies to m. For q a power of two, the right-side energy is exactly S_prim divided by λ, not just an upper estimate; the remaining AMGM may be strict.

For every fixed p≥7 and k≥1 we get a stronger uniform upper bound. Writing M=p^(k+1),
 p W(M)−W(M/p)=pT(M)−(p+1)T(M/p)+T(M/p²)
  = (2/5)p^(k−1)(p−1)²(p+1)
    +[p c_(M mod5)−(p+1)c_((M/p) mod5)+c_((M/p²) mod5)]/5.
The correction is at most 8(p+1)/5. Since p≥7, k≥1,
  2p^(k−1)[p^3−(p−1)^2(p+1)]=2p^(k−1)(p²+p−1)>8(p+1).
Therefore pW(M)−W(M/p)<(2/5)p^(k+2), strictly. Apply the closed norm ceiling, multiply by 5/2 and then powers, to get
  **p^(2M_tot) (10 d_0)^(D_tot) < p^(D_tot(k+2)).**
The elementary lower bound φ(q)^2≥q/2 follows multiplicatively over prime powers: for prime ℓ, exponent a≥1, φ(ℓ^a)^2/ℓ^a=ℓ^(a−2)(ℓ−1)^2≥1 except exactly ℓ=2,a=1 where it is 1/2. Thus (10 d_0)^2≥50(p−1)>p for p≥7. Squaring the previous strict inequality and using this yields the clean exponent-only improvement
  **4 M_tot < D_tot(2k+3), and hence 4m<λ φ(p−1)(2s+5).**
This improves §24's earlier uniform 2m<D_tot(k+2) by a positive half-step of the exponent bound. Moreover if 10φ(p−1)≥p, a directly checkable arithmetic condition, the sharper strict bound holds:
  **2M_tot<D_tot(k+1), hence 2m<λφ(p−1)(s+2).**
No assertion that this last condition holds for all primes. At p=3 use the closed integer ceiling without the p≥7 simplification. These are class-jump growth restrictions conditional on the actual resonant WSS branch, not a bound on all WSS-prime existence or an unconditional Iwasawa degree bound.

For any target r≥1, if the closed or exact orbit-energy inequality already fails with m=rλ, it rules out every actual class jump m≥rλ (and therefore all §23 intersection alternatives requiring at least that jump). If it fails with m=rλ+1, it excludes the strict >rλ branch, not every possible cyclotomic-compatible field below it. This is an exact arithmetic exclusion test, with no rounding of a logarithmic threshold.

**Exact replay.** Portable Node BigInt arithmetic on ten fixed small-p panels p=3,7,11,13,17, k≤3: 4,568 actual unit cells/reflection identities, 378 literal coarse refinements, 474 scaling identities, 39 exact tame subgroup orbit energies with 23 even-subgroup zeros, four power-of-two equality cases, ten Möbius energy identities independently recomputed using the §24 full Ramanujan pair matrix, 31 actual tame primitive local grades, ten strengthened norm and ten closed support bound checks, seven p≥7 uniform bound checks. All PASS. These are fixed small-prime arithmetic controls and do not assert actual exceptional primes. The prior §24 author's gcd helper is made robust for arbitrary signed second arguments by adding b=Math.abs(b). In the actual published Ramanujan call gcd(a,m), however, m=p−1 is positive and abs(a) already handles the signed difference, so no prior published energy value, theorem, or receipt is changed. Both original and robustified scripts independently reran the same six panels with identical exact outputs. The separate one-line companion patch documents this robustness improvement.

Independent nonauthor mathematical audit PASS for the E/2 norm factor, tame/wild orbit orthogonality and literal refinement, Möbius decomposition and cancellation, closed support and uniform exponent estimates. Independent exact Python replay EXIT0: eight fixed panels, 952 signed cells, 112 coarse refinements, 29 orbit energies, 17 even-subgroup zeros, eight direct Ramanujan/closed identities and five uniform bound checks. Independent reruns of both the original and robustified §24 JavaScript produce identical six-panel exact outputs; the original published use already passed the positive second argument. No retrospective correction to the mathematical result or numeric receipts is needed.

The reviewed portable replays and separately identified gcd robustness improvement are available in [experiments PR #4068](https://github.com/the-omega-institute/trureturing-experiments/pull/4068).

## 26. General golden depth: integer resonance budget, class-growth descents, and residue-degree obstruction

**Repository-first and scope.** Actual protected source-theories dev inspected at 5dbc2df230649d7d409913e6f74a272fe94e8309, WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md blob f3e9491ee4f53910597ec123a47af71c41733063 contains §§17–25. We use the exact actual ψ=χ5ω class tower and no-finite-error control of §§18–19, the actual analytic depth D=d−1 of §17, and the cyclotomic root contact profile of §23. Unlike the depth-one refinements §§20–25, the new result applies to every actual golden depth D, with no assumption that the distinguished polynomial is irreducible or Eisenstein. The finite synthetic examples test the formulas, not actual exceptional primes. No global WSS existence claim.

### 26.1 Exact factorwise baseline and a finite depth budget

Take the actual characteristic series f(T)=U(T)P(T), where U is a unit, P monic distinguished of degree λ. If λ=0 all class components vanish by §18, and the statements below are trivial. For λ>0 factor P over Q_p into monic irreducible factors P_i, listing repeated factors with multiplicity. Write d_i=deg P_i, β_i a root, and x_i=v_p(β_i)>0. All conjugates of β_i have the same positive valuation because the p-adic valuation extends uniquely from Q_p to its algebraic closure. The roots of the actual analytic A(T) in §17 corresponding to these roots are α_i=(p−β_i)/(1+β_i). The exact depth identity becomes
  D=Σ_i d_i v_p(α_i)=Σ_i d_i v_p(p−β_i).
Here we regard each irreducible factor once per occurrence, and its d_i conjugates are represented by the common valuation. Both β_i and α_i are nonzero by actual class control and L_p(1)≠0. Since v_p(p−β_i)≥min(1,x_i), with equality if x_i≠1,
  **D≥Σ_i d_i min(1,x_i).**
For each i, d_i x_i=v_p(P_i(0)) is a positive integer, from the product of conjugate roots.

Put b_n=v_p(|A_n|), H_j=(p−1)p^(j−1), Q_j(T)=Φ_(p^j)(1+T), for j≥1. By §18's exact order formula and factorization of (1+T)^(p^j)−1,
  a_j:=b_(j+1)−b_j=Σ_i d_i v_p(Q_j(β_i)).
The Q_j are monic Eisenstein of degree H_j: constant p, reduction mod p equal to T^H_j. If x_i≠1/H_j, the unique lowest grade in Q_j(β_i) is either its constant term p or its leading term β_i^H_j, since all intermediate coefficients are p-divisible. If x_i=1/H_j the two extreme terms tie and cancellation can only increase the valuation. No Q_j(β_i) is zero, by actual finite class control. Therefore define
  C_j=Σ_i d_i min(1,H_j x_i),
  e_j=Σ_(i:x_i=1/H_j) d_i [v_p(Q_j(β_i))−1].
Then
  **a_j=C_j+e_j, C_j∈Z≥0, e_j∈Z≥0.**
Indeed each term of C_j is min(d_i,H_j d_i x_i), an integer. Each d_i v_p(Q_j(β_i)) is also an integer, equal to the valuation of the nonzero resultant Res(P_i,Q_j), so e_j is integral term by term. C_j is nondecreasing and eventually equal to λ; if C_j<λ it increases strictly at the next j because at least one positive slope is strictly below the present threshold, so its term increases. The baseline is constrained by
  **C_j≤min(λ,H_j D)**,
since min(1,H_j x_i)≤H_j min(1,x_i) and the depth inequality above.

For each j put
   ρ_j=Σ_(i:x_i=1/H_j) d_i/H_j.
Each d_i/H_j is a positive integer since d_i x_i is an integer. Moreover H_j≥2, so these slopes satisfy x_i<1 and v_p(p−β_i)=x_i. Each resonant block consumes exactly ρ_j units of the actual golden depth. The blocks are disjoint across j because H_j strictly increases. Hence
  **ρ_j∈Z≥0, Σ_(j≥1)ρ_j≤D.**
The exact e_j may be zero even if ρ_j>0; e_j>0 implies ρ_j≥1. It follows that the support of the nonnegative exceptional class-jump excess e_j has cardinality at most D, and its weighted layer indices obey Σ_(j:e_j>0) H_j≤λ. More generally Σ_j H_jρ_j≤λ. These are actual finite integer constraints on the whole tower, not only eventual stabilization. The depth budget follows directly from actual golden analytic normalization, not from an assumed artificial model.

### 26.2 Observable depth/degree lower bounds from finite class growth

Because the baseline C_j is nondecreasing, each strict descent a_(j+1)<a_j implies e_j>0; likewise a_j>min(λ,H_jD) implies e_j>0. Let S be any set of distinct indices detected by either test. Then the same budget yields
  **|S|≤D and Σ_(j∈S)(p−1)p^(j−1)≤λ.**
In particular the number of descents of successive class-growth increments is at most the true Fibonacci excess depth D, and the number of increments above the eventual rate λ is at most D. This provides lower bounds on the actual WSS depth and analytic degree from ordinary class orders alone. It is strictly stronger than the eventual growth-onset result of §18, which does not bound the number of exceptional layers by golden depth.

One can also falsify a proposed upper bound D_0 from a finite prefix of ordinary class numbers without assuming actual D equals D_0: if D≤D_0, then C_j≤min(λ,H_jD_0). Thus for S_0 the indices in the observed prefix for which a_j>min(λ,H_jD_0) or a_(j+1)<a_j,
  **|S_0|≤D_0 and Σ_(j∈S_0)H_j≤λ.**
Failure excludes the proposed upper bound (or the proposed λ if that is the tested input). If λ is not known, the weaker detection rule a_j>H_jD_0 or a_(j+1)<a_j gives the same necessary bounds when D≤D_0. The use of a_(j+1) requires that increment to be observed; no claim about missing future values. These tests are necessary, not sufficient for arbitrary sequences or for actual WSS existence.

### 26.3 Exact general resonant factor contact and residue-degree cost at a boundary

Fix a single actual irreducible factor P_i with slope x_i=1/H_j for some j. Let L_i=Q_p(β_i); unlike §20, its ramification index e_i may exceed H_j and its residue degree f_i may exceed one. Since v_p(β_i)=1/H_j, e_i is divisible by H_j and d_i=e_i f_i. Work in an algebraic closure with normalized valuation w=H_j v_p. Put h=p^(j−1), let ζ be primitive p^j-th root, and let Q_j roots be ξ_a=ζ^a−1, p∤a. Define t_i=max_a w(β_i−ξ_a), finite and at least one. The root-root distance/count argument of §23.1 uses only cyclotomic roots and ultrametric maximality, not the field degree or residue degree of β_i. It therefore gives the identical contact function
  F_j(t)=t+Σ_(u=0)^(j−1)c_u min(t,p^u),
  c_0=(p−2)h, c_u=(p−1)p^(j−1−u) for u≥1,
  F_j(p^(r−1))=rH_j for 1≤r≤j.
In particular
  **d_i v_p(Q_j(β_i))=(d_i/H_j)F_j(t_i)**.
The factor's exact excess is (d_i/H_j)(F_j(t_i)−H_j), an integer because the factor resultant is integral. The normalized factor contribution v_p(Q_j(β_i)) determines t_i by the piecewise inverse of §23, even if not integral.

For 1≤r≤j, if t_i>p^(r−1), raising γ_i=1+β_i and its closest upper root ζ^a to p^(j−r) gives lower-root difference grade >h. Indeed from a positive grade x the p-th power difference has grade min(px,x+H_j), equal except at x=h where both terms tie and the next grade is ≥ph>h. The same recurrence as §23.2a proves the strict threshold. Distinct conjugates of the primitive lower root of order p^r have distance grade at most h; Krasner implies Q_p(ζ_(p^r))⊂L_i. Equivalently,
  **v_p(Q_j(β_i))>r implies Q_p(ζ_(p^r))⊂L_i.**
This holds without any restriction on f_i.

At equality t_i=p^(r−1), the powered difference grade to the nearest primitive p^r root is exactly h. Suppose L_i contains that lower cyclotomic field. When r≥2, multiply this nearest lower root by the p roots of unity: their differences have leading residues running through the F_p line at grade h. If f_i=1, divide the difference γ_i^(p^(j−r))−ζ_r by a nonzero reference root difference of grade h. Its residue lies in F_p (although the integral-normalized value group of L_i may be finer than w). Choose the lower root whose leading residue matches, giving a difference of grade >h. When r=1, use atomic shift by 1 instead: γ_i^(p^(j−1))−1 has grade h by starting at w(β_i)=1 and multiplying by p until h. Primitive p roots' shifts exhaust the nonzero F_p leading residues at this grade; if f_i=1 a closer primitive root follows. The same argument also shows for arbitrary f_i that a closer root would follow if the relevant leading residue lies in F_p (in the r=1 case use the relative leading residue of γ_i^(p^(j−1))−1).

In either case a closer lower root ζ_r' of grade >h is impossible at the specified boundary: all p^(j−r) roots of X^(p^(j−r))−ζ_r' are primitive upper p^j roots and by definition each has distance at most t_i from γ_i. The product gives powered difference grade at most p^(j−r)t_i=h, contradiction. Thus
  **v_p(Q_j(β_i))=r and Q_p(ζ_(p^r))⊂L_i imply f_i≥2.**
More precisely the relevant leading residue must be outside F_p. Such a factor consumes d_i/H_j=(e_i/H_j)f_i≥2 units of the actual golden depth budget. In particular in total depth one the prior equality exclusion of §23 necessarily holds, and it still holds for any totally ramified resonant factor at arbitrary D. For general D it is not valid to conclude equality always excludes the lower cyclotomic field; a residue extension is a genuine alternative.

**Sharp synthetic illustration.** Fix C=Q_p(ζ_(p^j)), α=ζ−1, and an unramified quadratic extension E=Q_p(c), c² a nonsquare unit modulo p, so c is a unit with residue outside F_p and its other conjugate is −c. Let L=CE, e(L/Q_p)=H_j, f(L/Q_p)=2. For any t=p^(r−1), 1≤r≤j, set β=α+c α^t. It has w(β)=1, including t=1 because 1+c is a unit. The nearest upper-root distance is exactly t: the distance to α is t; if a different root α' differs from α at a grade unequal to t, strict ultrametric inequality gives at most t; if equal and t>1 the quotient (α'−α)/α^t has residue in F_p whereas c does not, so cancellation is impossible. At t=1 use α'/α with nonzero residue in F_p and 1+c outside F_p.

Furthermore β generates L. The Galois group of L is the product of the cyclotomic group and the unramified quadratic group. For t>1 the map α'↦α'+cα'^t is injective because the difference factors as (α'−α) times a unit (the remaining sum of monomials has positive grade). If c is conjugated to −c, an equality would require a difference of two α-roots to cancel c(α^t+α'^t). If the root difference grade is <t, no cancellation; if >t, the latter term has grade t and nonzero leading residue 2c; if =t, its leading coefficient lies outside F_p whereas the root difference's coefficient lies in F_p. In these latter cases α'/α≡1 because t>1, and p odd ensures 2c is nonzero outside F_p. Thus equality is impossible. For t=1 the fixed-c map is an injective scalar; changing c would require α'/α=(1+c)/(1−c), whose residue is not in F_p (otherwise (u+1)c=u−1 with u∈F_p, impossible since c outside F_p and p odd). Hence β has degree 2H_j. Its monic minimal polynomial is distinguished because all conjugates have positive valuation, and v_p(P(0))=2. The corresponding α-analytic depth is also 2 since v_pβ=1/H_j<1. No 1+β is a p-power root of unity: its shift valuation forces order p^j, but all primitive upper-root distances are finite. Thus the exact finite ordinary class quotient conditions hold for this synthetic model, F_j(t)=rH_j, and L contains the full C_j even at the boundary. This demonstrates why the residue-degree alternative cannot be removed from the depth-generalized theorem. It is not an actual WSS prime example.

**Exact controls.** Portable Node BigInt replay: 105 synthetic irreducible factors (coprime Newton slopes T^d+p^a, rational slopes and Eisenstein cyclotomic perturbations), 358 literal multiplication-determinant root-grade checks, 33 resonant contacts, 1,938 mixed towers with 6,760 increment/baseline checks and 1,938 depth and degree certificates each. Seven synthetic unramified-quadratic boundary models in exact tensor rings, 74 literal cyclotomic root distances and seven full power-basis determinant checks. All PASS. Every factor in the control family is either linear, Eisenstein, or a single Newton slope with coprime numerator and denominator forcing irreducibility by denominator and degree. These controls demonstrate the algebraic statements, not actual higher WSS depth. No new native claim here.

Independent nonauthor mathematical audit PASS: exact integral factorwise resultant baselines, Newton slope multiplicity and golden depth/degree budgets, observed descent certificate, strict lower-root Krasner threshold, exact residue-leading coefficient obstruction at equality, and the unramified quadratic generation/sharpness example. Independent full exact rerun of the author replay EXIT0 with the identical 105/358/33/1938/6760/1938/1938/7/74/7 counts reported above. Portable replay is available in [experiments PR #4078](https://github.com/the-omega-institute/trureturing-experiments/pull/4078). No actual exceptional WSS prime asserted.

## 27. First-layer budget and the exact higher-depth two-unit Smith classification

**Repository-first and scope.** Actual protected source-theories dev at 3274635ffb266eade0acd243933be182a1d0810d contains merged §25 (WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md blob f3e9491ee4f53910597ec123a47af71c41733063). The reviewed §26 general golden depth result has subsequently merged from source #1478, with exact replay #4078. We use its factorwise baseline and budget (also rederived directly below), the actual monogenic class module and exact finite control of §§18–19, balanced Eisenstein low factor arithmetic of §20. The result is a new exact class-group invariant-factor classification at higher golden depth, not merely a formula for class cardinality. No actual exceptional WSS prime, unconstrained depth branch, or new global existence claim.

### 27.1 A sharper ordinary first-layer bound on resonant depth

Use the actual monic distinguished P, irreducible factors P_i (with repetitions), degree d_i, positive root valuation x_i and α_i=(p−β_i)/(1+β_i), as in §26. Write b_1=v_p|A_1|=Σ d_i x_i and D=Σ d_i v_p(p−β_i), the actual golden excess depth. Let
 L_0=Σ_(x_i<1) d_i x_i, N=Σ_(x_i≥1)d_i.
These are nonnegative integers because each complete irreducible block contributes d_i x_i=v_p(P_i(0))∈Z. The low contribution to D and b_1 is the same, exactly L_0. Every high root contributes at least one to each of these totals. Hence
  **L_0+N≤min(D,b_1).**
All §26 resonant slopes x_i=1/H_j, H_j=(p−1)p^(j−1)≥2, are low; their weighted depth budget Σ ρ_j is at most L_0. If D≠b_1 then N≥1, because otherwise every root is low and D=b_1. Consequently
  **Σ ρ_j≤min(D,b_1)**, and **Σ ρ_j≤min(D,b_1)−1 if D≠b_1.**
In particular all §26 detected exceptional class-growth increments or descents satisfy the sharper number bound, not only D, together with the same weighted degree bound. This is a direct actual first-layer arithmetic restriction; it does not require an upper bound on the unknown Iwasawa degree.

### 27.2 Actual classification when b_1=2, D≥3 and λ≥3

Assume now the actual golden branch b_1=2, D>b_1 and distinguished degree λ≥3. Then N≥1 by the preceding argument. Some low factor must exist: otherwise N=λ≥3 would contradict b_1=2. Thus L_0≥1, so L_0=N=1 exactly and the high-root contribution to b_1 is one. There is a unique high root b of P, rational over Q_p since its factor has degree one, with v_p(b)=1 and v_p(p−b)=D−1≥2. There is exactly one low irreducible factor P_l: every low irreducible factor consumes a positive integer in L_0, which is one. It has degree d=λ−1≥2 and root β with v_p(β)=1/d. Its coefficients are integral and distinguished, and v_p(P_l(0))=1, so it is Eisenstein. We have proved the actual factorization
  **P(T)=(T−b)P_l(T),  b/p≡1 mod p, P_l Eisenstein of degree d=λ−1.**
The full golden higher depth D−1 is concentrated in the one rational high root via p−b. The low class tower is precisely the abstract low Eisenstein branch analyzed in §20 (no need to impose its separate depth-one actual model).

Let O=Z_p[β], the ring of integers of the totally ramified field Q_p(β), with uniformizer β and residue field F_p. The ordinary monogenic lattice R=Z_p[T]/P embeds into S=Z_p×O by evaluation at b and β. The kernel consists precisely of polynomials divisible by P: vanish at each root implies divisibility by the corresponding coprime irreducibles in Q_p[T], and division by their monic product preserves Z_p[T]. The image is
  **R={(a,c)∈Z_p×O: a mod p=c mod β}.**
Indeed every polynomial evaluation pair has equal residue (its constant term). Conversely, represent c by its integral polynomial in β of degree <d. Calling that polynomial F, the quantity a−F(b) is p-divisible. Since b∈pZ_p and P_l is Eisenstein of degree d≥2, P_l(b) has p-adic valuation exactly one: constant term valuation one and all remaining terms valuation at least two. Hence a−F(b)=q P_l(b) for some q∈Z_p; the polynomial F+qP_l has evaluations a,c. This proves the full integral fiber product, not merely a rational factorization or an invalid Chinese remainder splitting. It has index p in S.

### 27.3 Exact cumulative Smith sizes

At ordinary level n≥1 write ω_n(T)=(1+T)^(p^(n−1))−1 and w=(w_H,w_L)=(ω_n(b),ω_n(β))∈R⊂S. The exact actual class control and monogenicity give A_n=R/wR as a finite additive Z_p-module. Since v_p(b)=1>1/(p−1), the linear binomial term is uniquely minimal in each p-th power step; therefore
   v_p(w_H)=n, w_H/p^n≡b/p≡1 mod p.
The congruence follows by the same unit binomial quotient at each step. Put B_n=v_β(w_L)=d v_p(w_L), a positive finite integer. Its exact formulas are those of §20 with degree d: low nonresonant and single-resonance class lengths. Both w_H and w_L are nonzero by exact control.

For k≥1 let H=wS+p^k S. Both summands lie in R because w_H,p^k are divisible by p and w_L,p^k by β. Since H is componentwise the sum of two principal ideals, [S:H]=p^(min(n,k)+min(B_n,dk)); [S:R]=p. Thus
  [R:H]=p^(min(n,k)+min(B_n,dk)−1).
The remaining quotient H/(wR+p^kR) is determined by a two-dimensional residue calculation. Let φ:S⊕S→H send (u,v)↦w u+p^k v, surjective by definition. Write ℓ:S→F_p for the difference of high and low residues, so R=ker ℓ. Since φ(R⊕R)=wR+p^kR, we have an exact isomorphism
  H/(wR+p^kR) ≅ F_p² / (ℓ⊕ℓ)(ker φ).
The high and low kernel equations are independent in S. In each component the residue image of solutions w_i u_i+p^k v_i=0 is a line in F_p²:
- if v(w_i)<v(p^k), the first coordinate is zero and second arbitrary;
- if v(w_i)>v(p^k), the first coordinate arbitrary and second zero;
- if valuations equal, the line is (a,−u_i a), with u_i the residue of the unit w_i/p^k.
These descriptions follow by solving the equation after division by the lower of the two principal ideal powers; every stated residue is attained. For the high component use normalized p-valuation and compare n with k; for low use normalized β-valuation and compare B_n with dk. The sign in ℓ does not change either line as a subspace. The image is the span of the two lines. Its dimension is one precisely when they coincide and otherwise two. Let ε_(n,k)=1 if the lines coincide, otherwise 0. Thus
  **log_p |A_n/p^k A_n| = min(n,k)+min(B_n,dk)−1+ε_(n,k).**
Here ε=1 if both comparisons are strictly <, both strictly >, or both equal and w_H/p^k≡w_L/p^k in the common residue field; all other cases ε=0. This determines each Smith exponent exactly by successive differences of the min-sums. No hidden extension between components is ignored.

### 27.4 Explicit invariant-factor vectors and the sole coefficient tie

Write B_n=da+r, 0≤r<d. The balanced low vector consists of d−r exponents a and r exponents a+1, with exponent-zero summands omitted when interpreting finite groups. Adjoin the high exponent n to this vector. The actual A_n is obtained from that direct-product vector as follows:
- **B_n<dn:** replace one largest low exponent ceil(B_n/d) by that exponent minus one, and replace high n by n+1.
- **B_n>dn:** replace high n by n−1, and replace one smallest low exponent floor(B_n/d) by that exponent plus one.
- **B_n=dn:** if the two normalized residues w_H/p^n and w_L/p^n coincide, all λ=d+1 exponents are n. Otherwise replace two exponents n by n−1 and n+1, the remaining λ−2 exponents stay n.
Sort the list if desired and omit zeros. To verify the first case directly from the cumulative size formula, the deficit from a direct product is exactly one for integer k ranging from ceil(B_n/d) through n, and zero outside. Shortening a largest low exponent by one decreases its min contribution at all k≥ceil(B_n/d); increasing high n by one restores it for k≥n+1, precisely matching. In the second case the deficit is one for k from n through floor(B_n/d), inclusive, and the symmetric transfer matches. At equality the only possible deficit is at k=n, matched by the displayed ±1 transfer. This proves exact Smith classification, not only the group size. In particular at n=1 the low length B_1=1 and the high length is one, giving A_1≅Z/p² as required.

The equality case admits an exact finite coefficient criterion and can only arise in the low resonance. If d is nonresonant, the normalized low valuation B_n/d starts at 1/d<1. With no binomial tie, each successive increment is at most one, strictly less before reaching the threshold, so B_n/d<n for all n. If d=(p−1)p^s, h=p^s, the unique possible tie is at r=s in §20. Before crossing, B_n=p^(n−1) for n≤s+1, so B_n<dn. At n≥s+2 the exact formula is
  B_n=h+m+d(n−s−2),
where Q(T)=Φ_(p^(s+1))(1+T)=Σ q_i T^i, P_l=Σ a_i T^i and m=min_i[d v_p(q_i−a_i)+i]. Therefore B_n−dn is constant after crossing, and equality occurs there exactly when
  **m=d(s+2)−h.**
At this m the unique minimizing index is i=d−h, because m≡−h mod d, and v_p(q_i−a_i)=s+1. Put c=(q_i−a_i)/p^(s+1) modulo p, a unit. Since m>d and q_0=p, a_0/p≡1 modulo p. Let y_s=(1+β)^(p^s)−1. At all steps before the tie the highest p-th power term is uniquely minimal; induction gives y_s/β^h≡1 mod β (s=0 immediate). Then at the actual tie
 w_L= y_s Q(β),
and its grade is h+m=d(s+2). The unique minimizing term of Q(β)=Σ(q_i−a_i)β^i is p^(s+1)c β^(d−h) to leading grade. Dividing the leading product by p^(s+2) gives
  w_L/p^(s+2)≡c β^d/p≡−c(a_0/p)≡−c mod β.
The identity β^d/p≡−a_0/p follows from the Eisenstein equation and all higher lower coefficients divisible by p. At each later step the normalized ratio w_L/p^n keeps the same residue: v_p(w_L)=n>1/(p−1), so (1+w_L)^p−1=p w_L times a unit with residue one. High ratio has residue one as shown above. Thus, at the equality case, the actual invariant-factor vector is determined by one exact coefficient digit:
  **all λ exponents n iff c≡−1 mod p; otherwise the ±1 transfer occurs.**
The same choice applies at every n≥s+2 of that equality branch. This is a finite algebraic criterion on the exact low distinguished factor, not a claim about raw analytic coefficients without factorization.

**Synthetic sharp controls.** All three comparisons and both equality residue outcomes are realizable by abstract monogenic presentations with the stated depth and first-layer order, without asserting actual golden exceptions. Take high b=p+p^(D−1), D≥3. For any low Eisenstein P_l the product P=(T−b)P_l has b_1=2 and v_p P(p)=D, since v_p(p−b)=D−1 and v_p P_l(p)=1. Nonresonant P_l=T^d+p gives the first branch. In resonant d=(p−1)p^s, take P_l=Q−c p^(s+1)T^(d−h) with c∈Z_p^×. Its unique minimum is m=d(s+2)−h; c=−1 and c=1 realize the two equality outcomes (p odd). Increasing the perturbation coefficient valuation by one yields an above branch. The low polynomials are irreducible Eisenstein and differ from Q when degrees match; their ordinary cyclotomic quotients are finite since no other shifted p-power cyclotomic polynomial has their degree, and the rational high b is not a shifted root of unity. Every model here is synthetic only.

**Exact controls.** Portable Node BigInt replay independently builds the full companion multiplication matrix of P=(T−b)P_l and computes all p-adic Smith exponents by integral modular pivot elimination. It verifies 92 synthetic profiles at p=3,7,11 and high D=3 or 4, 460 full Smith vectors and 2,760 cumulative quotient identities, including 350 below, 34 above, 34 equal-residue tie, 42 unequal-residue tie vectors, 76 finite tie coefficient comparisons and 92 exact first-layer/depth checks. All PASS. The controls include multiple low nonresonant and resonant polynomials and literal exact high/low norm grades, not actual exceptional primes. Complete theorem written; no new native claim.

Independent nonauthor mathematical audit PASS: exact high/low factor classification, integral evaluation fiber product via v_p(P_l(b))=1, exact residue-line quotient and cumulative Smith formula, explicit transfer vectors, normalized finite coefficient tie criterion and synthetic sharp examples. Independent full replay EXIT0 identical 92 profiles, 460 Smith vectors, 2,760 cumulative comparisons, 350 below/34 above/34 equal/42 unequal, 76 finite tie checks and 92 depth checks. Portable replay is available in [experiments PR #4084](https://github.com/the-omega-institute/trureturing-experiments/pull/4084). No actual exceptional WSS prime asserted.

## 28. Exact cyclic augmentation divisibility and the homogeneous Smith horizon

**Repository-first and attribution.** Actual protected source-theories dev inspected c7d946b3ff0b5de90468947ac27b990063db0a06, WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md blob cb80a418083b23ba1e29ed8573e1c3e1c496a2c3 contains §§17–26; §27 higher-depth fiber-product Smith proof is reviewed and subsequently merged from #1484. This result uses only the actual §18 signed cyclic group-ring determinant and exact §19 monogenic Smith presentation, plus elementary binomial identities. The classical augmentation divisibility bound is the Fleck–Weisman congruence (Carl S. Weisman, *Some congruences for binomial coefficients*, Michigan Math. J. 24 (1977), 141–151, DOI [10.1307/mmj/1029001876](https://doi.org/10.1307/mmj/1029001876); see also Sun–Davis, *Combinatorial congruences modulo prime powers*, [arXiv:math/0508087](https://arxiv.org/abs/math/0508087)). We do not claim new priority for that classical congruence or its sharpness. A self-contained weighted proof supplies exact divisibility and leading term here. The new project result is its exact attachment to the actual finite class invariant-factor content, homogeneous early levels, and sharp coefficient thresholds across arbitrary golden depth. No actual exceptional prime or global existence claim.

### 28.1 Exact p-divisibility of cyclic augmentation powers

Let p odd, r≥1, N=p^r, h=N/p, H=N−h=φ(N), and S=Z_p[T]/((1+T)^N−1). Define content v_S(x)=max{a≥0:x∈p^a S} for x≠0, with v_S(0)=∞. The quotient is free over Z_p on 1,T,...,T^(N−1), so v_S is the minimum p-adic valuation of the basis coefficients. It is unchanged by the integral change of basis Y=1+T; thus in the Y basis the coefficients of T^m=(Y−1)^m are exactly alternating binomial residue sums (classical Fleck–Weisman setting).

We show the precise formula
  **v_S(T^m)=g(m):=max(0,floor((m−h)/H)), m≥0.**
More precisely, in the reduced T basis, weight p as H and T as 1. For 1≤j<N,
 v_p binom(N,j)=r−v_p(j):
 use binom(N,j)=N/j·binom(N−1,j−1) and binom(N−1,j−1) is a unit because (1+X)^(N−1) mod p has coefficients (−1)^j for 0≤j<N (multiply by 1+X to obtain 1+X^N in characteristic p). Consequently
 H v_p binom(N,j)+j ≥ N,
with equality exactly for j=h. For valuation one, j is a positive multiple of h so the least is h; for valuation at least two, 2H+j>N since p≥3. In the monic reduction relation
 T^N=−Σ_(j=1)^(N−1) binom(N,j)T^j
every term preserves or increases weight, and there is exactly one equal-weight term p u T^h with u=−binom(N,h)/p a unit. Reduction lowers exponent and therefore terminates; a strictly higher-weight term can never return to the minimal weight under any subsequent reduction. Starting from T^m, the sole minimal-weight reduction path repeatedly replaces T^N by p u T^h, decreasing the exponent by H and increasing valuation by one. For m≥h the path ends at j=m−g(m)H in [h,N−1]; for m<h it ends at j=m with g=0. Its coefficient at minimal weight is p^g u^g to leading order, and every other term has strictly higher weight. Terms of higher weight at that same exponent have strictly higher p-valuation, so no cancellation of the surviving coefficient is possible. Also every basis coefficient at exponent i≤N−1 has weight ≥m, and hence valuation ≥max(0,ceil((m−(N−1))/H))=g(m). This proves exact content and the unique leading-weight coefficient. In particular in S/p^a S, a≥1, the augmentation generator T first vanishes at exponent
  **m=h+aH.**
The same formula includes every m below threshold, not merely an upper nilpotence bound.

### 28.2 Exact minimum actual Smith exponent and homogeneous horizon

Return to the actual golden ordinary tame class tower of §§18–19, with nonzero degree λ and b_1=a=v_p|A_1|=v_p P(0)=v_p f(0)>0. For n≥2 take N=p^(n−1), h=N/p, H=N−h and S_n=S above. Exact monogenicity gives A_n≅S_n/(f)≅S_n/(P); both statements are exact integral, because the unit factor of f remains a unit in S_n. At n=1, A_1≅Z/p^a already.

In the cyclic group-ring basis Y=1+T, let c_j be the actual signed finite coefficient of f from §18.2:
 c_j=Σ_(b mod p^n, p∤b, ℓ_p(b)≡−j mod N) w_(p^n mod5)(b mod5) ω(b)^(-1).
The (p-adic) Smith exponents of multiplication by f in S_n, including zero exponents, are the actual invariant factors padded to N. Their minimum is exactly
  **s_min(n)=v_(S_n)(f)=v_(S_n)(P)=min_j v_p(c_j).**
Indeed the matrix is cyclic multiplication, so its entries are precisely the c_j in some cyclic order. The minimal valuation among entries is the first Smith valuation (equivalently the determinantal ideal of 1×1 minors). Multiplication by the unit factor preserves Smith and ring content. Augmentation Σ c_j=f(0) has exact valuation a, so always 0≤s_min(n)≤a.

The following conditions are equivalent:
  (i) **A_n≅(Z/p^a)^N**;
  (ii) s_min(n)=a;
  (iii) all the actual signed cyclic coefficients c_j are divisible by p^a;
  (iv) the image of P in S_n is divisible by p^a.
For sufficiency, if P=p^a V in S_n then the augmentation V(0)=P(0)/p^a is a unit. The ring S_n is local with maximal ideal (p,T): modulo p it is F_p[T]/T^N, whose units have nonzero constant term. Equivalently multiplication by V is invertible mod p and its finite free determinant is a unit. Hence (P)=p^a S_n and the quotient is the displayed homogeneous group. Conversely if A_n≅(Z/p^a)^N, then p^aS_n⊂(P) by annihilation, and their indices in S_n coincide, so equality. Condition (ii) is equivalent via content, and the remaining equivalence is immediate.

The quotient projection S_(n+1)→S_n sends f to f and maps p^k S_(n+1) into p^k S_n. Consequently s_min(n) is nonincreasing (starting at s_min(1)=a). Thus the homogeneous levels in (i) form an initial consecutive prefix, called the homogeneous Smith horizon here. Once an ordinary class vector fails the homogeneous exponent-a property, it never returns to it. For N>λ, the first Smith exponent is zero, since f mod p is a unit times T^λ in F_p[T]/T^N and is nonzero. Hence the horizon is finite and ends no later than the first level with N>λ. This is an exact actual invariant of the analytic signed measure (separate from D and λ alone), certified at every level by the finite coefficient test rather than a class-number estimate.

### 28.3 Newton slope and coefficient thresholds for the early class Smith vector

Write P(T)=Σ_(i=0)^λ a_i T^i, a_λ=1, a=v_p(a_0)=b_1. The augmentation-power theorem yields the explicit general lower bound
  **s_min(n)≥min_(0≤i≤λ)[v_p(a_i)+g(i)].**
This follows from termwise p-divisibility in S_n; possible cancellations can only increase the resulting content. Thus a sufficient sharp coefficient threshold for homogeneous class at level n is
  **v_p(a_i)+g(i)≥a for every i.**
For coefficients with v_p(a_i)<a, this is the equivalent exponent threshold i≥h+(a−v_p(a_i))H. This criterion can be stronger than using T^N∈pS_n alone. It is sufficient, not necessary for a general multi-term P where reductions may cancel. The exact necessary/sufficient test is the reduced finite signed content of §28.2.

A convenient Newton-polygon implication is obtained directly from the largest root valuation x_max. The coefficient a_i, as an elementary symmetric sum of λ−i roots, satisfies
  v_p(a_i)≥a−floor(i x_max),
because removing i roots from the full product loses at most i x_max and coefficient valuations are integral. If N x_max≤1 then floor(i x_max)≤floor(i/N)≤g(i) for every i≥0 (when i≥N, g(i)=floor((i−h)/H) and each multiple kN is at least h+kH; for smaller i the floor is zero). Hence **N x_max≤1 implies A_n≅(Z/p^a)^N**. This applies to any actual root pattern, not only uniform slopes. Also if H x_max≤1, then floor(i x_max)≤floor(i/H) and g(i)≥floor(i/H)−1, yielding the general near-homogeneous lower bound
  **H x_max≤1 implies every padded Smith exponent is at least a−1.**
These are finite arithmetic conditions on the actual characteristic polynomial. They complement the eventual per-generator stabilization of §19, which concerns the later fully saturated rank and does not determine these early homogeneous vectors.

### 28.4 Sharp synthetic binomial transition (not actual WSS-prime examples)

For abstract monogenic distinguished P(T)=T^λ+c p^a with c a p-adic unit, finite ordinary quotients and a≥1, the homogeneous criterion is exact solely in terms of the augmentation exponent. Indeed P is p^a-divisible in S_n if and only if T^λ is, since its other term is already p^a-divisible. By §28.1,
  **A_n≅(Z/p^a)^N iff λ≥h+aH, for n≥2.**
Thus the augmentation threshold cannot in general be improved to the weaker sufficient slope condition N x_max≤1, where x_max=a/λ for this binomial. For example p=3, N=3, h=1,H=2, λ=5,a=2 yields a homogeneous vector (2,2,2) although N x_max=6/5>1. A synthetic binomial with constant c=2 (p odd) has finite ordinary quotients at every level: if a root β were ζ_(p^j)−1, the equality β^λ=−2p^a in its cyclotomic number field would contradict the absolute global norm, because N_(Q(ζ)/Q)(ζ−1)=p whereas the rational right-hand value has a factor 2 in its norm. The zero root is excluded by the nonzero constant. Products of these binomials give further finite mixed-slope synthetic models. No assertion that any such binomial is the actual golden characteristic polynomial.

**Exact controls.** Portable Node BigInt replay with six fixed cyclic ring panels p=3,7,11, r≤3: 466 exact power-divisibility checks, 466 surviving weighted leading terms, 466 independent T/Y basis expansions, 24 first-vanishing boundaries mod p^a. 120 finite binomial profiles and exact flat iff checks, 100 full companion/circulant Smith vectors by modular elimination, 108 near-flat slope bounds, 27 simple slope-flat bounds, and 45 actual synthetic flat profiles beyond the simple slope sufficient test. 360 mixed binomial-product profiles, 15 mixed slope checks and 720 homogeneous-horizon monotonicity checks. All PASS. Fixed small-prime arithmetic controls only; no new native claim and no actual WSS prime.

Independent nonauthor mathematical audit PASS: exact weighted leading reduction and classical congruence attribution, cyclic group ring content/minimum Smith, local augmentation unit criterion, monotone homogeneous horizon, Newton slope and sharp binomial threshold. Independent full author replay EXIT0 with identical counts above. Portable replay is available in [experiments PR #4087](https://github.com/the-omega-institute/trureturing-experiments/pull/4087). No actual WSS prime asserted.

## 29. Integral and graded cyclotomic fiber products: exact first departure from homogeneous class Smith vectors

**Repository-first scope.** Actual protected source-theories dev inspected 9eea1e4f95dd805010c6fcc4fbddb80a8c9cc0b6, WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md blob ead4d71d99d83d6aff479e7f274926ee50313238 contains merged §§17–28. Use the actual finite signed cyclic class module of §§18–19, the precise residue-line integral fiber-product method of §27, and the actual homogeneous Smith horizon plus classical weighted augmentation filtration of §28. The new mathematical result gives a full explicit invariant-factor formula for the *first departure from homogeneous class growth*, at any actual golden depth and any degree for which the preceding level is homogeneous. It also identifies a graded algebra degeneration mirroring the integral gluing, and an exact associated-graded near-homogeneous Smith split. No actual WSS-prime existence assertion or new native claim.

### 29.1 The exact integral cyclotomic gluing and its graded degeneration

Fix p odd, a level n≥2, N=p^(n−1), h=N/p and H=N−h. Put ω(T)=(1+T)^h−1 and Q(T)=Φ_N(1+T), so (1+T)^N−1=ω(T)Q(T). Let
 S_n=Z_p[T]/(ω Q), S_(n−1)=Z_p[T]/ω, O=Z_p[α] where α=ζ_N−1, and C=F_p[t]/t^h.
The polynomial Q is monic Eisenstein of degree H, so O≅Z_p[T]/Q, the totally ramified ring of integers with uniformizer α. In S_(n−1), (1+T)^h=1, so Q(T)=Σ_(j=0)^(p−1)(1+T)^(jh) maps exactly to p. Consequently Z_p[T]/(ω,Q)=S_(n−1)/p≅C. In O, ω(α)=ζ_N^h−1 has uniformizer grade h (the shift of a primitive p-th root). Hence O/(ω(α))=O/(α^h)≅C, as p∈α^H O and H≥h, with the common map T↦t.

Since ω and Q are monic and coprime over Q_p, the natural evaluation map from S_n to S_(n−1)×O is injective: the product of the two monic polynomials divides any integral polynomial divisible by both over Q_p. Its image is exactly the fiber product
  **S_n ≅ {(x,y)∈S_(n−1)×O : x mod p=y mod α^h in C}.**
For surjectivity onto this image, a compatible pair of polynomial representatives F,G differs by an element of the ideal (ω,Q); writing F−G=ω A+Q B, the polynomial F−ω A represents both residues. Thus the integral gluing is exact, and the index of S_n in S_(n−1)×O is |C|=p^h. This is not a rational Chinese remainder splitting.

Weight p as H and T as one: on each quotient with its monic reduced basis define the descending filtration by the minimum H v_p(coefficient)+exponent. By §28's reduction argument the initial relation for S_n is t^N+π t^h, where π is the p-symbol of degree H. Indeed v_p binom(N,h)=1 and binom(N,h)/p≡binom(N−1,h−1)≡(−1)^(h−1)=1 modulo p; h is odd. All other terms of the relation have strictly larger weight. The lower relation ω has initial t^h: every other positive-degree coefficient is p-divisible, and H>h for p odd. The upper relation Q has initial t^H+π, by Eisenstein. In each case the associated graded vector space is free over F_p[π] with the respective reduced monomial basis. The initial monic relation gives a graded surjection from the corresponding polynomial quotient, and the free bases show it is an isomorphism. Thus
  **gr S_n=F_p[π,t]/(t^h(t^H+π)),**
  gr S_(n−1)=F_p[π,t]/t^h,
  gr O=F_p[t] with π=−t^H.
The ring gr S_n is itself the fiber product of the latter two graded rings over F_p[t]/t^h, because the principal ideals (t^h) and (t^H+π) in F_p[π,t] have intersection equal to their product (their generators are relatively prime in this UFD), and common quotient F_p[t]/t^h with π=0. The natural integral maps are filtered and induce exactly these graded quotient maps. This identifies the same lift-and-overlap structure integrally and in its weighted associated graded algebra, not an unrelated abstract graded analogy.

### 29.2 Exact Smith recursion when the previous class level is homogeneous

Use the actual §19 monogenic presentation at level n and prior homogeneous criterion §28. Let a=b_1>0 be the actual first ordinary class length. Assume the preceding level is homogeneous:
  A_(n−1)≅(Z/p^a)^h.
Then by §28 the actual multiplier P evaluated in S_(n−1) is p^a U for a unit U of S_(n−1). Denote w_L=p^a U, w_U=P(α)∈O. The latter is nonzero by actual finite class control; let M=v_α(w_U)=H v_p(w_U)≥h, because the common residue of w_L in C is zero. By factorization of ωQ and the exact resultants in §18, M is also the actual class increment b_n−b_(n−1). The notation M is an integer normalized upper valuation, not the modulus from prior sections.

Let S'=S_(n−1)×O and R=S_n embedded as the fiber product above. Let w=(w_L,w_U)∈R. Exact monogenicity gives A_n=R/wR. For every integer k≥1 put J=wS'+p^k S'⊂R; both multipliers have zero common residue, so the inclusion holds. The componentwise ideals give
 [S':J]=p^[h min(a,k)+min(M,kH)]
because lower w_L is p^a times a unit and upper O is a DVR. As [S':R]=p^h,
 [R:J]=p^[h min(a,k)+min(M,kH)−h].
The remaining index is computed by the common residue map ℓ:S'→C given by the difference of the two components. The map φ:S'⊕S'→J, (u,v)↦w u+p^k v, is surjective, and R⊕R is the kernel of ℓ⊕ℓ. Thus
 J/(wR+p^k R) ≅ C²/(ℓ⊕ℓ)(ker φ).
The componentwise kernel equations are independent. Their residue images are each rank-one free C graphs inside C², with the following descriptions.

For lower component S_(n−1), w_L=p^a U, p-torsion freeness permits division by the smaller p-power. If k<a, the graph is all (x,0); if k>a, all (0,y); if k=a, all (x,−U_bar x), where U_bar∈C^×. All indicated residues are attained because S_(n−1)→C is onto. For upper O, compare M with kH. If M≥kH, the graph is all (x,−r_k x), with r_k=(w_U/p^k) mod α^h; this is integral and has truncated T-order min(h,M−kH). If M<kH, the graph is all (−s_k y,y), s_k=(p^k/w_U) mod α^h with truncated order min(h,kH−M). Both graphs have F_p dimension h because the displayed free coordinate ranges over C. The sign from ℓ does not affect the graph subspace. Thus their span has dimension 2h−d_k where d_k is the dimension of their intersection; the quotient C² by this span has dimension d_k. Consequently
   **log_p|A_n/p^k A_n|=h min(a,k)+min(M,kH)−h+d_k.**
These are exact cumulative Smith sizes, not an order-only product.

Compute d_k as follows. In C=F_p[t]/t^h, kernel dimension of multiplication by an element of truncated order v is exactly v (including zero element assigned order h).
- If k<a, lower graph is the first axis. For M≥kH, intersection with upper graph (x,−r_k x) has dimension min(h,M−kH); for M<kH the intersection with the other graph is only zero.
- If k>a, lower graph is the second axis. For M≤kH the dimension is min(h,kH−M) (at equality the unit graph has zero intersection); for M>kH the dimension is zero.
- If k=a and M≠aH, the intersection is zero: either the upper graph differs from the unit lower slope by a nilpotent element (M>aH), or the equation between the lower unit graph and upper reverse nilpotent graph forces its free coordinate zero because one minus a nilpotent is a unit (M<aH).
- If k=a and M=aH, both graphs are of the first form with slopes units; then d_a=ord_t(U_bar−V_bar), truncated at h, V_bar=(w_U/p^a) mod α^h.
This determines every d_k from the single grade M and, only at equality, one finite residue difference in C.

### 29.3 Full explicit early Smith transfer theorem, including singular upper growth

Write M=H q+r, 0≤r<H. Start with the direct-product exponent vector consisting of h copies of a (the lower homogeneous group), and the balanced upper vector of H−r copies of q and r copies of q+1. The actual finite class A_n is obtained as follows, with zero exponents omitted and the list sorted if desired:
- **M<aH:** shorten the h largest upper exponents by one, and lengthen every lower exponent a to a+1.
- **M>aH:** shorten every lower exponent a to a−1, and lengthen the h smallest upper exponents by one.
- **M=aH:** let R_0=h−ord_t(U_bar−V_bar). The actual exponents are R_0 copies of a−1, N−2R_0 copies of a, and R_0 copies of a+1.

Proof from the cumulative min formula: the deficit relative to the direct product is exactly h−d_k. For M<aH, q≤a−1. This deficit is zero for k<q, equals max(0,h−r) at k=q if q≥1, equals h for q+1≤k≤a, and zero for k>a. Shortening the h largest upper exponents gives precisely these accumulated deficits until lengthening the h lower exponents restores h for k≥a+1. When q=0, M≥h implies r≥h, so all shortened upper exponents are one, never negative. For M>aH, q≥a. The deficit is zero for k<a, h for a≤k≤q, equals max(0,r+h−H) at k=q+1, and zero thereafter. This is exactly shortening the h lower a's and lengthening the h smallest upper exponents: first H−r copies of q if needed, followed by q+1 copies for the remaining transfers. At equality all direct-product exponents are a and the only nonzero possible deficit is R_0 at k=a. Replacing R_0 exponents each by a−1 and a+1 produces precisely that deficit. In all cases the cumulative sums determine Smith invariant factors uniquely.

In particular the next level remains homogeneous iff M=aH and the two normalized residues agree in C. The theorem computes the complete finite class group at the first nonhomogeneous level whenever it follows a homogeneous level (the initial level is always homogeneous). It does so at every golden depth D, regardless of the magnitude of singular upper class growth. This is stronger than merely knowing the first failure index, rate or minimum exponent in §28. It is conditional on the stated actual prior homogeneity, not a claim of universal cyclic factor splitting at later arbitrary levels.

### 29.4 Associated-graded regular/singular test and exact near-homogeneous Smith split

A direct sufficient condition for prior homogeneous level, and precise graded cross-link, is that the reduced representative of P in S_n has all weights ≥aH. Equivalently its coefficients of degree i<H have valuation ≥a, and those of degree H≤i<N have valuation ≥a−1 (because N=H+h<2H). Write its exact reduced polynomial
   P_bar=p^(a−1)[p A(T)+T^H B(T)], deg A<H, deg B<h,
with A(0) a unit, since augmentation P(0) has exact valuation a. In the lower ring S_(n−1), T^h is divisible by p, so T^H=(T^h)^(p−1) is divisible by p^(p−1). Therefore the lower multiplier is p^a times a unit with reduction U_bar=A mod(p,T^h) (the remaining term contains p^(p−2)). This proves previous level homogeneous. In upper O,
 w_U/p^a=A(α)+(α^H/p) B(α) is integral, with α^H/p≡−1 mod α from the Eisenstein Q constant and coefficients. Consequently
  **M=aH iff A(0)−B(0)≠0 mod p; otherwise M>aH.**
If M=aH, comparison with the lower normalized residue in C gives U_bar−V_bar=−(α^H/p)B mod α^h. Since the factor is a unit, its truncated t-order is exactly ord_t(B mod p). Hence in the regular case the actual Smith vector is
   R_0=h−ord_t(B mod p), with R_0 copies a−1, N−2R_0 copies a, R_0 copies a+1.
In the singular case M>aH, the explicit transfer formula of §29.3 applies, with M computed by the exact signed cyclotomic evaluation from §18/§24 (degree-general resultant at each level). The excess cannot be inferred from just the initial symbol.

The same regular criterion is intrinsic to the graded degeneration. The initial symbol of P_bar at weight aH is
   σ=π^(a−1)(A(0)π+B(0)t^H) in gr S_n (residue coefficients).
Its lower component is A(0)π^a, nonzero divisor in the free F_p[π]-module F_p[π,t]/t^h, and its upper component is (A(0)−B(0))π^a in the domain gr O. Thus σ is a nonzero divisor in gr S_n iff A(0)−B(0)≠0; when this difference is zero, its upper component vanishes and it kills the nonzero element represented by t^h, whose lower component is zero. In the regular case multiplication by P is strictly weight-increasing by exactly aH on every nonzero element: the product of initial symbols is nonzero, so the weight of the product is the sum. The initial ideal of (P) is exactly the principal graded ideal (σ), yielding
   gr A_n ≅ (gr S_n)/(σ).
Since gr S_n is free over F_p[π] on t^0,...,t^(N−1), the Hilbert series of the graded class quotient in this case is exactly
   **(Σ_(i=0)^(N−1) z^i)(Σ_(j=0)^(a−1) z^(jH)).**
Its dimension is aN, as independently follows from the full Smith vector. In the singular case the initial-symbol quotient has surviving upper-component classes and does not give the actual finite quotient without higher-weight information; the integral fiber-product formula nevertheless still determines the Smith vector once M is known. This explicitly distinguishes graded initial data from the actual integral arithmetic.

**Exact controls.** Portable Node BigInt replay on six fixed cyclic rings (p=3,7,11, n up to four), 18 literal graded relation checks, 66 integral CRT residue compatibility profiles, 293 exact full companion multiplication Smith vectors and 1,487 cumulative quotient checks, including 59 below, 96 above and 138 equal-grade vectors (36 homogeneous). 138 finite equal-residue ranks, 54 weighted regular and 18 weighted singular profiles with 72 graded shape checks PASS. Synthetic multipliers were constructed to realize arbitrary tested upper grade M≥h while the lower multiplier is p^a times a unit, and every truncated equal-residue order, including both weighted regular and singular cases. They are finite-level nonsingular arithmetic examples, not assertions of actual golden exceptions or unrestricted global tower realizability. Complete proof written; no native or new WSS-prime existence claim.

Independent nonauthor mathematical audit PASS: integral CRT and exact graded fiber product, prior homogeneous lower multiplier, C-residue graph intersections, exact below/above/equal grade elementary transfers and boundary q=0, weighted initial regularity and singularity, and graded Hilbert series. Independent full author replay EXIT0 with identical 6/18/66/293/1487/59/96/138/138/36/54/18/72 exact counts. Portable replay available in [experiments PR #4089](https://github.com/the-omega-institute/trureturing-experiments/pull/4089). No actual exceptional WSS prime asserted.

## 30. General recursive class Smith gluing: one possible residue rank and universal unit-transfer bounds

**Repository-first and scope.** Actual protected source-theories dev inspected at 463425df4b68975b68bede6b46d8898c861f3145, WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md blob a70840fd4fb91d4a45e7e74e313059734f75874d contains merged §§17–29. Use actual monogenicity and finite class control §§18–19 and the exact integral cyclotomic fiber product §29. Here prior homogeneity is *not* assumed: the theorem gives a general recursive Smith invariant for every ordinary golden depth and every finite level, including when the common multiplier residue is nonzero. The new exact gluing loss has only one possible residue rank per step and universally transfers at most one exponent unit per entry. No actual WSS-prime existence claim.

### 30.1 Exact cumulative formula without any prior homogeneous assumption

Fix p odd, n≥2, N=p^(n−1), h=N/p, H=N−h. Let R=S_n, L=S_(n−1), O=Z_p[α], α=ζ_N−1, and C=F_p[t]/t^h, with B=L×O. The exact integral fiber product of §29 gives
 R=ker ℓ ⊂ B, ℓ(x,y)=x mod p−y mod α^h ∈C.
The lattice index is [B:R]=p^h. Write w=(w_L,w_U) for the actual evaluation of the monic distinguished P in B, and M=v_α(w_U)=H v_p(w_U), the exact actual class increment b_n−b_(n−1) by §18 factorization. Both component multipliers are nonsingular over Q_p by actual finite class control. Let λ=deg P, and W∈C their common residue. Since P mod p=T^λ, W=t^λ in C, so dim_Fp(W C)=h−min(λ,h). Nothing requires W=0 here.

For k≥1 let c_m(k)=log_p|A_m/p^kA_m|. This is exactly the sum of min(k,s) over the padded Smith exponents at level m. Put J=wB+p^k B, and K=wR+p^k R⊂R∩J. Then [B:J]=p^[c_(n−1)(k)+min(M,kH)] by the component ideals. Crucially J need not be contained in R. Its residue image is precisely W C because ℓ(wb)= Wℓ(b), ℓ is onto and ℓ(p^k b)=0. Hence
  [R:R∩J]=[B:J]/|C/W C|
          =p^[c_(n−1)(k)+min(M,kH)−min(λ,h)].
As in §29 the surjection φ:B²→J, (u,v)↦w u+p^k v, gives
 J/K ≅ C²/(ℓ⊕ℓ)(ker φ).
Let Γ_L(k)⊂C² be the residue image of the lower kernel equation w_L u+p^k v=0 in L². Let Γ_U(k)⊂C² be the residue image of w_U u+p^k v=0 in O². Both have F_p dimension h. Indeed the lower map L²→L contains p^k L in its image, so its kernel is rank h and is saturated (quotient is the image, a free Z_p-module); reduction modulo p is injective on kernel/p kernel, yielding dimension h. The upper kernel residue is an explicit graph with one free C coordinate, as below. The image of ℓ⊕ℓ on ker φ is the sum of those two submodules, since the signs of the components do not affect subspaces. Put
 d_k=dim_Fp(Γ_L(k)∩Γ_U(k)).
The sum has dimension 2h−d_k; hence J/K has dimension d_k over F_p. The induced map ℓ:J/K→W C is onto, with kernel (J∩R)/K. Thus log_p|(J∩R)/K|=d_k−[h−min(λ,h)]. Adding the two exact indices proves the universal formula
  **c_n(k)=c_(n−1)(k)+min(M,kH)−h+d_k.**
Equivalently define the gluing loss δ_k=h−d_k:
  **c_n(k)=c_(n−1)(k)+min(M,kH)−δ_k, 0≤δ_k≤min(λ,h).**
The upper bound on δ_k follows from J/K surjecting onto W C, and the lower bound from d_k≤h. This formula handles W nonzero, previous nonhomogeneous groups, all positive/zero lower exponents and all actual λ. It specializes to the earlier §27 and §29 residue calculations in their stated scopes.

### 30.2 One finite rank from lower Smith bases and upper unit residue

Let F be the h×h multiplication matrix of w_L on L in its integral T basis; choose Smith bases U F V=diag(p^s_i), U,V∈GL_h(Z_p), with nonnegative padded prior exponents s_i. Identify L/p with C using the T basis. Solving the lower kernel in these coordinates (u=V u', v=U^(-1)v') shows that Γ_L(k) has the following h-column F_p basis in C²:
   (V_bar e_i,0),                 if s_i>k;
   (0,−U_bar^(-1)e_i),            if s_i<k;
   (V_bar e_i,−U_bar^(-1)e_i),     if s_i=k.
To justify, for a scalar equation p^s u'+p^k v'=0 one coordinate is a free integral parameter and the other is its appropriate p-power times sign; compare s,k. Reduction gives precisely the listed columns, independent as Γ_L has dimension h (or directly by the independence of the relevant V and U^(-1) columns). Here e_i are the standard coordinate vectors, so each listed residue is an element of C of degree <h.

The upper graph uses its DVR valuation:
- if M≥kH, Γ_U(k)={(x,−r_k x): x∈C}, r_k=(w_U/p^k) mod α^h, truncated t-order min(h,M−kH);
- if M<kH, Γ_U(k)={(−s_k y,y): y∈C}, s_k=(p^k/w_U) mod α^h, truncated order min(h,kH−M).
These coefficients are integral in their respective cases and all residues of the free component are attained. Thus taking the quotient C² by Γ_U(k) amounts to the map (u,v)↦v+r_k u in the first case or (u,v)↦u+s_k v in the second. Applying it to the h lower Smith columns yields a single h×h matrix over F_p; its rank is
  **δ_k=rank_Fp [upper quotient map applied to the lower residue basis].**
The result is independent of the chosen Smith bases because it is the dimension of the image of the intrinsic Γ_L(k). This gives an explicit finite recursive invariant without computing the full N×N Smith matrix at every k.

### 30.3 Numerical recursion except at one possible residue rank

If M≥kH+h, then r_k=0 in C and the upper graph is the first axis. The intersection with Γ_L consists precisely of columns from s_i>k: any combination of the other columns has nonzero second component unless all corresponding coefficients vanish by independence of U_bar^(-1). Therefore
  **δ_k=#{i:s_i≤k} if M≥kH+h.**
Similarly if M≤kH−h, s_k=0 and the upper graph is the second axis, so
  **δ_k=#{i:s_i≥k} if M≤kH−h.**
The remaining window |M−kH|<h contains at most one integer k≥1, because H=(p−1)h≥2h and the interval is open at both boundaries. Therefore **the entire recursive Smith vector is determined from prior exponents and M except for at most one finite residue rank**. If that exceptional k equals one, even its value is already fixed by the actual p-rank formula §19:
 δ_1=#{i:s_i>0}+min(M,H)−min(λ,N).
Hence a genuine extra residue calculation is needed at most at a single k≥2. Once this rank is given, all current exponents are exact from the cumulative min sums.

For a fixed prior padded vector and M, if two possible residue ranks differ in this unique window k_*, only c_n(k_*) differs. The multiplicity of an exponent s≥1 is 2c_n(s)−c_n(s−1)−c_n(s+1), taking c_n(0)=0. Thus a change δ in the rank at k_*≥2 changes the three multiplicities at k_*−1,k_*,k_*+1 by +δ,−2δ,+δ respectively, and leaves all others unchanged. The ambiguity is local to three adjacent exponents, not an arbitrary late-tower shape. This follows from the exact recursive formula, not an assumed spectral approximation.

### 30.4 Universal integral unit-transfer theorem and an earlier saturated-rank interval

Let x=(x_1≤...≤x_N) be the sorted direct-product padded Smith exponents formed by merging the prior h-vector and the upper balanced H-vector (H−r copies of q, r of q+1 where M=H q+r). Let y=(y_1≤...≤y_N) be the actual current padded Smith exponents. The cumulative formula above gives
   Σ_i min(y_i,k)≤Σ_i min(x_i,k) for every k≥1,
   0≤Σ_i[min(x_i,k)−min(y_i,k)]≤min(λ,h).
The total sums agree because the two lattices R and B have the same rational multiplier determinant (equivalently the exact order increment formula). Hence the actual vector is at least as spread as the direct merge in this exact cumulative-min/majorization sense.

There is also a universal entrywise bound:
  **|y_i−x_i|≤1 for every i; at most h entries increase, and at most h entries decrease.**
Proof: since B/R≅C is killed by p and has dimension h over F_p, choose integral bases of B and R so the inclusion is D=diag(p,...,p,1,...,1) with exactly h factors p. Let W_B,W_R be multiplication by w in these bases. The identity W_B D=D W_R holds, and all matrices are nonsingular over Q_p. Smith exponents weakly increase entrywise under multiplication on either side by a nonsingular integral matrix: for right multiplication the resulting image lattice is smaller, yielding a surjection of cokernels and therefore nonincreasing ordered invariant exponents under taking the quotient (compare the successive p-torsion-layer ranks); left multiplication follows by transposition. Let z be the padded Smith vector of W_B D=D W_R. Since D and pD^(-1) are integral, compare W_B D with W_B and pW_B=(W_BD)(pD^(-1)): x_i≤z_i≤x_i+1. Likewise y_i≤z_i≤y_i+1. Determinants give Σ(z_i−x_i)=Σ(z_i−y_i)=h; hence both differences have exactly h unit entries. It follows immediately that the sorted x_i and y_i differ by at most one, with at most h positive and h negative changes and their counts equal. This holds without prior homogeneity and also if λ<h. It quantifies the exact extent of integral gluing beyond rational factorization.

A useful actual interval yields an entirely closed recursion without any rank:
  **if λ<H, then M=λ and the actual next padded vector is obtained by increasing every positive prior exponent by one and adding λ−min(λ,h) exponents equal to one (remaining zeros).**
Indeed at α the monic leading term of P has grade λ<H, while all lower coefficients are p-divisible and hence their terms have grade≥H. Thus M=λ. For all k≥2 we have kH−M>H≥h, so the second-axis formula applies and c_n(k)=c_(n−1)(k−1)+λ. At k=1 the same equality with c_(n−1)(0)=0 follows from exact p-rank min(λ,N)=λ. The displayed vector has precisely those cumulative sizes: each nonzero prior exponent contributes min(s,k−1)+1 and the new ones contribute one for all k≥1. This recovers §19's eventual saturated-rank shifts when λ≤h, but additionally settles the first full-rank level when h<λ<H. It is an actual degree condition, not a synthetic example.

**Exact controls.** Portable Node BigInt replay uses six fixed p-power levels, p=3,7,11, n≤4. It independently constructs full lower, upper and product multiplication matrices and p-adic Smith bases with their mod-p row/column transformations, then computes finite graph intersection ranks. 456 finite synthetic profiles/Smith vectors, 2,621 exact recursive cumulative identities and majorization checks, 5,242 graph dimension checks, 456 one-window certificates and bounded unit-transfer vectors, 2,367 numerical axis counts, 254 near-window ranks including 109 first-rank fixed cases, 189 λ<H closed recursions. Among 222 nonhomogeneous lower profiles there were four same-prior-vector/same-upper-M instances with genuinely differing near-window ranks and current vectors, demonstrating why this one residue rank cannot generally be discarded. All PASS. Modular Smith pivot valuations are below the p^30 precision; integral pivot operations and the residual unit correction to an exact diagonalization preserve their mod-p bases. The chosen synthetic multipliers are nonsingular at the levels tested and are not an assertion of actual exceptional primes or unrestricted global tower realizability. Complete proof written, no new native claim.

Independent nonauthor mathematical audit PASS: general fiber-product index cancellation even for nonzero common residue, lower Smith graph orientation, one near-window rank and local multiplicity uncertainty, integral Smith unit-transfer bounds, and exact λ<H earlier full-rank recursion. Independent full exact rerun EXIT0 with identical 6/456/456/2621/5242/456/2367/254/109/2621/456/189/222/4 counts. Portable replay available in [experiments PR #4091](https://github.com/the-omega-institute/trureturing-experiments/pull/4091). No actual exceptional WSS prime asserted.

## 31. Norm–transfer duality, exact balanced norm kernels, and the self-dual gluing defect

**Repository-first and scope.** Actual protected source-theories dev inspected at 1a991affc465451bcfee9200c0049ec69ef84ae1, WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md blob 0856a58752b801603ba7bf72cd0abaadf0c8929b contains merged §§17–30. We use actual ψ=χ5ω ordinary class tower/control and global monogenic X≅Λ/(P) from §§18–19; the cyclotomic different from §23, exact integral gluing §§29–30; and elementary group-ring trace pairing/finite module duality. The new result identifies the actual norm kernel and transfer cokernel as the same balanced local-ring group, gives their exact Jordan correction and a compatible perfect linking-form interpretation of integral gluing at every level of the fixed ordinary tame component. No new WSS-prime existence assertion and no new native claim. The pairing is on the actual class groups transported by a fixed chosen monogenic presentation; it is not claimed to be a pre-existing presentation-independent ideal-class intersection pairing.

### 31.1 Exact ordinary norm and transfer kernels

Fix a global cyclic generator of the actual X≅Λ/(P), Λ=Z_p[[T]], where P is the actual monic distinguished characteristic factor. For n≥2 use h=p^(n−2), N=ph=p^(n−1), H=N−h, ω=(1+T)^h−1, Q=Φ_N(1+T), and ω_n=ω Q. Let S_n=Z_p[T]/ω_n and S_(n−1)=Z_p[T]/ω. Monogenicity gives A_n=X/ωQX≅S_n/(P), and A_(n−1)=X/ωX. Norm is the quotient projection. Extension of ideals (transfer) τ:A_(n−1)→A_n is given by multiplication by Q on a lift: the norm quotient is surjective by actual control, and extension of the norm of a lifted class is the sum of its p deck conjugates, precisely Q=Σ_(j=0)^(p−1)(1+T)^(jh). This agrees with the actual no-capitulation injection in §18.

The norm kernel K is ω X/ωQX. Multiplication by ω is injective on X: X is finite free over Z_p and its quotient by ω is finite actual A_(n−1), so the endomorphism is nonsingular over Q_p and thus injective. Therefore multiplication by ω gives an exact isomorphism
   **K≅X/QX ≅ O/(P(α)), O=Z_p[α], α=ζ_N−1.**
Likewise the transfer cokernel A_n/τ(A_(n−1))=X/QX is exactly the same module. The upper ring O is the totally ramified cyclotomic DVR of uniformizer α, and M=v_α(P(α))=b_n−b_(n−1) is finite (actual control). As additive groups, each of norm kernel and transfer cokernel has balanced Smith vector of H−r copies q and r copies q+1, M=Hq+r, 0≤r<H, omit exponent-zero summands. This is the complete actual kernel and cokernel at every level, including arbitrarily nonhomogeneous prior classes, not simply their orders.

Write T_im=τ(A_(n−1))⊂A_n. Norm after transfer is multiplication by p: reduction of Q modulo ω equals p. Thus
   **I=K∩T_im=τ(A_(n−1)[p])**, and
   **A_n/(K+T_im) ≅ A_(n−1)/p A_(n−1)**.
The latter follows from surjectivity of norm and image of K+T_im equal to p A_(n−1). Both have order p^r0, r0=min(λ,h), by the exact prior p-rank formula, where λ=deg P.

The upper evaluation ρ:A_n→O/(P(α)) is surjective (the group ring evaluation is onto). On K identified with O/(P) by multiplication by ω, the evaluation ρ is multiplication by ω(α), whose uniformizer grade is h. On T_im it is zero because Q(α)=0. Hence the kernel of ρ on K is exactly I: indeed ker ρ is the image of Q times S_n, which is T_im, by the ordinary quotient O=S_n/(Q). Under the upper identification,
 I≅Ann_(O/α^M)(ω(α))=α^(max(M−h,0)) O/α^M O.
This implies
   **min(M,h)=r0=min(λ,h)**,
as an equality of the finite correction length. Via multiplication by α^(M−r0), I is isomorphic as F_p[t]-module to F_p[t]/t^r0, because r0≤h≤H, the ideal quotient O/α^r0 is killed by p and t acts by α. Likewise A_(n−1)/p≅F_p[t]/t^r0 from §19. Thus the intersection and outer quotient are each a single truncated Jordan block for the action of T; in particular A_(n−1)[p] itself is one such block, not just of the same dimension. This last fact can also be seen directly at every m: if S_m is p-torsion free and P multiplication nonsingular, then
  A_m[p^k]≅ker(P:S_m/p^k S_m→S_m/p^k S_m)
by sending a residue u with Pu divisible by p^k to Pu/p^k modulo P. Changing u by p^k z changes the image by Pz, the kernel consists exactly of p^k multiples by injectivity of P, and every p^k-torsion class has this form by its definition. At k=1, S_m/p=F_p[t]/t^(p^(m−1)) and P reduces t^λ, whose kernel is the indicated cyclic truncated block.

### 31.2 Perfect balanced linking forms and actual norm–transfer adjunction

In a cyclic group ring S_m use Y=1+T and the functional ℓ_m:S_m→Z_p selecting the coefficient of Y^0 in the cyclic basis. The bilinear pairing (x,y)↦ℓ_m(xy) is unimodular, symmetric and balanced over the commutative group ring: on basis elements Y^i,Y^j it is one exactly if i+j≡0 mod p^(m−1), and zero otherwise. Multiplication by P is self-adjoint for it. Since P is nonsingular over Q_p on S_m, define on the finite actual monogenic class presentation
   **B_m(x_bar,y_bar)=ℓ_m(P^(-1)xy) mod Z_p ∈ Q_p/Z_p.**
This is well defined on S_m/(P): replacing x by x+Pz changes the value by the integral ℓ_m(zy), and similarly for y. It is symmetric and balanced: B_m(c x,y)=B_m(x,c y) for all c∈S_m because the ring is commutative. It is perfect: if the pairing with every y∈S_m is integral, unimodularity of the original lattice pairing implies P^(-1)x∈S_m, so x represents zero. A finite p-group and its Q_p/Z_p dual have equal order, hence nondegeneracy gives a perfect pairing. This transport of the pairing to A_m uses the fixed global monogenic presentation.

Let π:S_n→S_(n−1) be projection, and τ the map multiplying Q on a lift. Exact coefficient counting in the group bases gives
   ℓ_n(x τ(y))=ℓ_(n−1)(π(x)y).
Indeed Q=Σ Y^(jh), so the coefficient of the identity after multiplying is the sum of the coefficients in the appropriate residue modulo h; that is exactly lower projection. Extending to Q_p coefficients, π(P^(-1)x)=P^(-1)π(x) because the same global P is used and both multipliers are invertible on the rational rings. Thus
   **B_n(x,τ(y))=B_(n−1)(Norm(x),y).**
In particular the actual norm and transfer are adjoints under these perfect balanced forms. By perfection,
   **K=T_im^⊥ and T_im=K^⊥.**
This is an exact orthogonality statement on the fixed ordinary tame eigenspace, not an assertion about all ideal-class pairings on the full class group.

### 31.3 Upper cyclotomic perfect form and orthogonal reduction

On O/(P(α)) define the upper pairing
   **B_U(u,v)=Tr_(Qp(α)/Qp)([ω(α)/(N P(α))]uv) mod Z_p.**
This is well defined and perfect: the different exponent of O is δ_C=(n−1)H−h by the cyclotomic calculation §23, and v_α(ω(α)/N)=h−(n−1)H=−δ_C. Hence ω(α)/N generates the inverse different fractional O-ideal, and the corresponding integral trace lattice pairing on O is unimodular. Dividing that perfect lattice pairing by P(α) gives the finite perfect balanced linking pairing exactly as for B_m. All different/trace facts used here are classical local algebra and were attached explicitly in §22–23.

Let ι:O/(P)→K⊂A_n be the isomorphism by multiplication by ω from §31.1. In the rational cyclic group ring the coefficient functional is the mean over N roots of unity:
  ℓ_n(g)=N^(-1) Σ_(ξ^N=1)g(ξ−1).
This is exact on its degree-bounded cyclic polynomial basis by the finite geometric sum, then on the rational quotient. The lower roots contribute zero to any ω-multiple. The primitive upper roots account for the trace from Q_p(α). Therefore
  **B_n(x,ι(y))=B_U(ρ(x),y).**
The equality is independent of the chosen polynomial lift of y. In particular the restriction to K in upper coordinates is B_U(ω(α)u,v), so its radical is Ann(ω(α))=I. Similarly on transfer image the restricted pairing satisfies
  **B_n(τ(x),τ(y))=p B_(n−1)(x,y)**,
by norm–transfer composition; its radical is A_(n−1)[p] transported by τ, again I. These identify the integral length defect with the precise radical of two naturally adjacent finite forms.

Because K and T_im are mutual orthogonal complements and I lies in both, I is isotropic and I^⊥=K+T_im. One can see the latter by taking orthogonal complements of the sum and using perfection. Hence the exact orthogonal reduction satisfies
  **I^⊥/I ≅ (K/I) ⊥ (T_im/I)**,
with the indicated induced nondegenerate forms: the summands are orthogonal, intersection modulo I is zero and their sum is the whole quotient; each radical is exactly I. Their underlying groups are respectively O/α^(M−r0) and A_(n−1)/A_(n−1)[p]. Perfection on A_n also identifies the outer quotient A_n/I^⊥ with the dual I^∨ via pairing. The order of the orthogonal reduced group is p^(b_n−2r0), so the correction is completely finite and symmetric.

Finally the integral CRT fiber product §29 gives a compatible exact snake sequence. The defining row 0→S_n→S_(n−1)×O→C→0, multiplied by P, has zero kernels on the first two rings, and multiplier W=t^λ on C. Thus
  **0→ker(W:C→C)→A_n→A_(n−1)⊕O/(P(α))→C/W C→0.**
The middle map is (Norm,ρ), and its kernel equals K∩kerρ=I. Both correction modules are single truncated F_p[t] blocks of length r0. Under the perfect forms the middle map (Norm,ρ) is adjoint to (x,y)↦τ(x)+ι(y). This provides the actual class-theoretic norm/transfer and linking-form meaning of §30's fiber-product Smith gluing, beyond a numerical invariant-factor recursion. It does not determine an arbitrary late Smith vector without the residue information of §30.

**Exact controls.** Portable Node BigInt replay: six fixed small cyclic rings p=3,7,11; six exact coefficient transfer adjoints, six exact upper trace adjoints and six unimodular upper trace forms (independently using integer trace determinants), 24 literal norm/transfer/evaluation/insertion relations; 183 synthetic binomial/mixed multipliers, 549 exact self-adjoint multiplication matrices, 732 compatibility diagrams, 183 exact determinant kernel order and 183 intersection-rank checks, 785 truncated Jordan rank checks. All PASS, no floating point and no actual exceptional WSS prime. The full class-theoretic and linking-form attachment is written proof, not a native claim.

Independent nonauthor mathematical audit PASS: balanced actual norm kernels and transfer cokernels, exact cyclic truncated intersection, fixed-presentation perfect balanced linking form, norm and upper evaluation adjoints, inverse different upper perfect form, isotropic gluing and CRT snake sequence. Independent full author replay EXIT0 with identical 6/6/6/24/6/183/549/732/183/183/785 counts. Portable replay available in [experiments PR #4093](https://github.com/the-omega-institute/trureturing-experiments/pull/4093). No presentation-independent ideal-class pairing or actual exceptional WSS prime asserted.

## 32. Exact class-linking Gauss phase and the Jordan defect p-height energy

**Repository-first scope and attribution.** Actual protected source-theories dev inspected e004562877b3db16faf18d18a7b40533c9f3f790, WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md blob 094d27366456ac0c0e389a1e7d7e62349ab0cf32 contains merged §§17–31. Use the fixed actual monogenic class presentation, compatible balanced perfect linking forms and orthogonal norm–transfer gluing of §31, and the exact cumulative Smith loss of §30. The classical quadratic Gauss sum evaluation is due to Gauss, *Summatio quarundarum serierum singularium* (1811); see J. H. Loxton, [On the determination of Gauss sums](https://www.numdam.org/item/SDPP_1976-1977__18_2_A8_0/) (1976–77) for the classical sign and its historical attribution. The evaluation itself is not claimed new. The new project result is the exact upper linking-phase coefficient and parity, the phase recursion under actual class gluing, and a canonical defect-module p-height interpretation of Smith spread. No presentation-independent ideal-class pairing, physical application, or actual WSS-prime existence claim.

### 32.1 Exact quadratic phase reduction of the actual norm–transfer gluing

For an odd-p finite group A with a perfect symmetric bilinear linking form B:A×A→Q_p/Z_p, define q(x)=B(x,x)/2 (division by two is the unique p-primary one), and normalized quadratic Gauss phase
   Γ(A,B)=|A|^(-1/2) Σ_(x∈A) e(q(x)).
Here e:Q_p/Z_p→complex p-power roots of unity sends the coset of c/p^k to exp(2π i c/p^k); every p-adic coset has such a rational representative, and this is well defined. The phase is an exact algebraic root-of-unity expression, not a rounded decimal estimate. The bicharacter identity q(x+y)=q(x)+q(y)+B(x,y) and character orthogonality give |Σ e(q(x))|²=|A|: set x=y+z and sum over y, whose character sum vanishes except z=0. Hence Γ has modulus one.

For an isotropic subgroup I (B identically zero on I), p odd ensures q vanishes on I. Summing e(q(x)) over additive cosets of I, only x∈I^⊥ survive by the character sum against I, and each surviving coset contributes |I| times the phase of its quotient representative. Since |A|=|I|²|I^⊥/I|, this proves exactly
   Γ(A,B)=Γ(I^⊥/I,B_red).
The induced quotient form is perfect because B is perfect. For an orthogonal direct sum the normalized sums multiply by separating variables.

Use now the actual §31 class linking forms B_n with fixed monogenic presentation. Let p odd, n≥2, h=p^(n−2), N=ph, H=N−h, α=ζ_N−1, O=Z_p[α], ω(T)=(1+T)^h−1, Q(T)=Φ_N(1+T), and actual monic P. The upper class module K≅O/(P(α)) has M=v_α(P(α)), r=min(M,h)=min(λ,h). Here the intersection I between the actual norm kernel and transfer image is isotropic, and §31 proves the exact orthogonal reduction
 I^⊥/I ≅ (K/I) ⊥ (A_(n−1)/A_(n−1)[p]),
with respective induced forms B_{K,red} and pB_(n−1) on its quotient. Consequently
  **Γ(A_n,B_n)=Γ(A_(n−1)/A_(n−1)[p],pB_(n−1)) · Γ(K/I,B_{K,red}).**
No physical interpretation or independence from the chosen monogenic presentation is assumed. The second factor admits a fully explicit phase coefficient in terms of the actual cyclotomic leading unit, as follows.

### 32.2 Exact cyclotomic upper phase from parity and one leading coefficient

Put m=M−r≥0. If m=0, the reduced upper group is zero and its factor is 1. If m>0, necessarily M>h and r=h, and the upper quotient K/I is O/α^m O. By §31 its reduced pairing is
  B_{K,red}(u,v)=Tr(c uv) mod Z_p, c=ω(α)^2/(N P(α)).
The different exponent of O is δ=(n−1)H−h, with v_α(ω(α))=h and v_α(N)=(n−1)H. Hence v_α(c)=−δ−m exactly. The trace dual lattice of O is α^(−δ)O. Consequently for 0≤s≤m, the orthogonal complement of α^s O/α^m O under this form is α^(m−s)O/α^m O: trace integrality against α^sO holds precisely when v_α(cu)+s≥−δ. Therefore α^ceil(m/2)O/α^m is isotropic. If m even, it is its own orthogonal complement, and by isotropic reduction the upper phase is 1.

If m=2s+1 is odd, the reduced quotient of this isotropic subgroup is α^s O/α^(s+1)O≅F_p, with one-dimensional pairing
 B_red(x,y)=κ xy/p mod Z_p, κ≡p Tr(c α^(m−1)) mod p.
The value p Tr(c α^(m−1)) is p-integral by the trace ideal and represents a unit modulo p by perfection of the reduced form (the explicit evaluation below also proves it). We use the classical Gauss evaluation for the chosen standard e: putting ε_p=1 when p≡1 mod4 and ε_p=i when p≡3 mod4,
   **Γ(K/I,B_{K,red})=ε_p ( (κ/2)/p )** in this odd case,
where the last notation is the Legendre symbol of the F_p unit κ/2. No sign ambiguity is left when using Gauss's normalized root exp(2πi/p).

The new local coefficient identity is
   **κ≡−α^M/P(α) mod α.**
Here α^M/P(α) is an actual unit of O; take its residue in F_p. To prove, differentiate ω(T)Q(T)=(1+T)^N−1 at α:
  ω(α)Q'(α)=N ζ_N^(-1).
Since m=M−h, this gives
  c α^(m−1)=ω(α) ζ_N^(-1) α^(m−1)/(P(α)Q'(α))
           =u/(α Q'(α)),
  where u=ω(α) ζ_N^(-1) α^m/P(α)∈O^×.
The derivative Q'(α) generates the different, so Tr(v/Q'(α)) is integral for every v∈O. Write u=u_0+α v for u_0∈Z_p lifting its residue. The partial fraction identity for the monic separable Q yields
  Tr(1/(α Q'(α)))=−1/Q(0)=−1/p:
indeed evaluate 1/Q(T)=Σ_(roots β) 1/[Q'(β)(T−β)] at T=0. Therefore p Tr(c α^(m−1))≡−u_0 mod p. Finally ω(α)/α^h≡1 mod α: at each of the n−2 steps from α to (1+α)^h−1 the highest p-th power term is uniquely lowest grade, since all current grades are strictly below h, giving surviving leading coefficient one. Also ζ_N≡1 mod α. Thus the residue of u is exactly α^M/P(α), proving the stated coefficient and its nonzero residue. This is an exact leading arithmetic unit, not a complex analytic L-value evaluation.

Combining, the upper normalized quadratic phase is exactly
  **1 for M−r even; ε_p·Legendre[−α^M/(2P(α)) mod α] for M−r odd.**
The formula includes m=0 and the odd case automatically has M>h. It links the parity of the surviving actual norm-kernel length and its local cyclotomic leading coefficient to a finite Gauss phase.

For completeness the lower phase factor is also explicitly computable from the finite linking form. Over an odd-p finite group, a perfect symmetric form can be orthogonally diagonalized into cyclic forms with exponents s_i≥1 and pairing units u_i/p^(s_i). An elementary proof picks an element x of maximal order and a y whose pairing with x has full denominator by perfection. If both self-pairings have smaller denominator, x+y has full self-pairing denominator because 2 is a unit. Thus one obtains a cyclic perfect summand, splits its orthogonal complement, and iterates. This does not depend on a fixed diagonalization for the resulting phase. On A/A[p] with pB, each exponent s_i reduces to s_i−1 with the same unit; omit zero. By the same isotropic parity reduction, its phase is the product of ε_p Legendre(u_i/2) over even s_i≥2. Therefore the class phase recursion requires only the previous finite form's even-exponent discriminant phases and the one explicit upper unit above. We do not claim that Smith exponents alone determine the previous linking units or the full class phase.

### 32.3 Canonical Jordan-defect filtration and exact Smith energy increment

Let A=A_n and D=A_(n−1)⊕U, U=O/(P(α)), with the fixed perfect forms of §31 (use B_U on U). Let F:A→D be the map (Norm,ρ), and G:D→A the map (transfer ι_T, upper-kernel insertion ι_U). They are adjoints by §31. Write I_A=ker F, I_D=ker G, both single F_p[t] truncated Jordan blocks of length r=min(λ,h), with G kernel the anti-diagonal of the intersection I_A: (x,y) in I_D iff ι_T(x)=−ι_U(y). Thus θ:I_D→I_A, (x,y)↦ι_T(x), is an isomorphism of these cyclic F_p[t]-modules. Put C_0=im F⊂D; by perfection and adjointness C_0^⊥=I_D, so D/C_0≅I_D^∨ and is killed by p.

For k≥1 define
   u_k=dim_Fp(I_A∩p^k A),     v_k=dim_Fp(I_D∩p^k D).
Then the cumulative min-size gluing loss δ_k of §30 has the exact intrinsic interpretation
   **δ_k=u_k−v_k.**
Proof: the exact quotient A→C_0 gives log_p|A/p^k A|=log_p|C_0/p^k C_0|+r−u_k. On the other hand D/C_0 is elementary of rank r, so p^k D⊂C_0 and
 log_p|D/p^k D|=log_p|C_0/p^k C_0|+r−dim_Fp(p^kD/p^kC_0).
Multiplication by p^k gives a surjection D/C_0→p^kD/p^kC_0 whose kernel is the image of D[p^k] in D/C_0: if p^k x=p^k c with c∈C_0 then x−c is killed by p^k, and conversely. Under the perfect form D/C_0≅I_D^∨, the annihilator in I_D of the image of D[p^k] is I_D∩(D[p^k])^⊥=I_D∩p^k D. The last equality follows from perfection (p^kD annihilates D[p^k] and the two have the complementary order). Thus the kernel image has dimension r−v_k and p^kD/p^kC_0 dimension v_k. Subtracting the cumulative sizes gives the displayed δ_k. This independently explains the nonnegative integral gluing loss: θ sends I_D∩p^kD into I_A∩p^k A because transfer is linear and sends a p^k-divisible lower coordinate to a p^k-divisible actual element. No claim of the reverse inclusion or of a one-unit pointwise height bound is made.

Moreover v_k is explicitly numerical. Under the anti-diagonal identification, I_D is composed of the p-torsion in A_(n−1) and the annihilator of ω in U. These are each a single cyclic F_p[t] module of length r by §31. In the lower group, the p-torsion lying in p^kA_(n−1) has dimension #{i:s_i>k}, where s_i are its padded Smith exponents. In the upper group I_U=α^(M−r)O/α^M, whose intersection with p^k U has dimension min(r,max(0,M−kH)). Both intersections are submodules over F_p[t]; after identifying the two copies with I_D≅F_p[t]/t^r they are ideals of one truncated polynomial ring, hence linearly nested. Thus
   **v_k=min(#{i:s_i>k}, max(0,min(r,M−kH))).**
The other dimension u_k is the intrinsic class-side p-height filtration of the same truncated defect, and the exact residue rank of §30 computes it through δ_k. More explicitly in the notation of §30, the image of Γ_L(k)+Γ_U(k) on the first axis is exactly the kernel residue representing I_A∩p^k A: a snake representative P b of c=ℓ(b) lies in p^k A iff some b' of the same residue has P b'∈p^k R. Splitting the kernel equation P b'+p^k v=0 with v∈R says that the second-coordinate residues match across components, i.e. the difference of component graphs has form (c,0). This gives u_k=dim((Γ_L+Γ_U)∩(C×0)) and agrees with the canonical filtration formula.

Let g be a chosen generator of I_A≅F_p[t]/t^r, and let g_D=θ^(-1)(g). For 0≤j<r define e_A(j)=max{k:t^j g∈p^k A}, e_D(j)=max{k:t^j g_D∈p^kD}. These finite heights exist for nonzero cyclic block elements. The filtrations are F_p[t]-submodules, hence terminal powers of t, so
 #{j:e_A(j)≥k}=u_k, #{j:e_D(j)≥k}=v_k.
Each e_A(j)≥e_D(j) by the transfer inclusion above. If y_i are actual padded Smith exponents and x_i the direct-product padded exponents as in §30, their sums agree. The elementary identity for sufficiently large K,
 Σ_(k=1)^K min(s,k) = K s−s(s−1)/2,
then proves the exact squared-exponent energy identity
   **(Σ_i y_i²−Σ_i x_i²)/2 = Σ_(k≥1) δ_k = Σ_(j=0)^(r−1) [e_A(j)−e_D(j)].**
Thus the precise additional Smith spread is the total additional p-height of a single truncated Jordan defect module under actual norm–transfer gluing. It is an exact nonnegative integer, not a numerical spectral statistic or a claim about prime existence. This strengthens the interpretation of the unit-transfer and one-residue-rank results of §30 without assuming prior homogeneity.

**Exact controls.** Upper quadratic phase replay uses five fixed cyclotomic rings p=3,7,11; 72 synthetic unit/length profiles, 26,262 explicit α-adic quadratic evaluations and exact integer cyclotomic coefficient reductions (33 even, 39 odd), 72 leading-residue and trace-grade comparisons. It verifies the unnormalized exact phase identities without numerical complex exponentials. Separate finite Smith-height replay uses six rings and 456 synthetic nonsingular multiplier profiles with full modular Smith bases, 2,621 actual defect element membership checks in p^k classes and 2,621 direct-side checks, 2,621 gap identities, 456 squared-energy identities, 413 strict height profiles, 1,944 explicit Jordan defect generators/powers, all PASS. This second replay includes the prior §30 controls as a baseline and adds the actual/direct p-height membership and energy checks; prior counts are not a separate new theorem. These are fixed arithmetic models, not actual WSS primes, and no presentation-independent ideal-class linking form or new native theorem is asserted.

Independent nonauthor mathematical audit PASS: isotropic quadratic phase reduction, exact upper inverse-different and partial-fraction leading coefficient/sign, lower even-exponent cyclic phase, adjoint anti-diagonal defect, exact actual/direct height gap and squared Smith energy. Both full exact author replays independently rerun EXIT0 with the stated identical counts. Portable replays available in [experiments PR #4096](https://github.com/the-omega-institute/trureturing-experiments/pull/4096). Classical Gauss attribution retained. No presentation-independent ideal-class pairing or actual exceptional WSS prime asserted.

## 33. All scaled class-linking Gauss phases: one truncated defect form and a single residue window

**Repository-first scope and attribution.** Actual protected source-theories dev inspected 777aae423aa6ebfbd3bf0494997504a4d0d9c4fb, WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md blob 2611bd6251188fea3ccef0db3ef5016be47fe2be contains merged §§17–32. Use the actual fixed monogenic norm-transfer linking presentation of §31, exact Smith recursion §30 and isotropic Gauss phase/p-height interpretation §32. The standard quadratic Gauss evaluation is Gauss's classical 1811 result (historical sign discussed by J. H. Loxton, [On the determination of Gauss sums](https://www.numdam.org/item/SDPP_1976-1977__18_2_A8_0/)); the Fourier orthogonality and scalar Gauss identities used below are elementary classical inputs, not claimed new. The new project theorem computes all p-scaled linking phases recursively, and hence every exponent-level residue discriminant, with only the same single finite residue window that appeared in the actual Smith recursion. This is pure finite/global class arithmetic on the fixed presentation, no external application, presentation-independent pairing or actual WSS-prime existence claim.

### 33.1 General finite isotropic scaled-surgery identity

Let A be a finite abelian p-group, p odd, with perfect symmetric bilinear form B:A×A→Q_p/Z_p, q(x)=B(x,x)/2 and the standard additive root-of-unity character e of §32. For k≥0 define the scaled normalized phase
  Γ_k(A,B)=Γ(A/A[p^k], p^k B)
where A[p^0]=0. The induced form is perfect: the radical of p^kB on A is A[p^k] by perfection. Put the unnormalized sum S_k(A)=Σ_(x∈A)e(p^k q(x)). Since q scaled vanishes on the radical, S_k is the quotient sum times |A[p^k]|; by §32 character orthogonality,
   **S_k(A)=sqrt(|A||A[p^k]|) Γ_k(A,B).**
All square roots here denote positive real normalizations of exact finite sums.

Let I⊂A[p] be isotropic and D=I^⊥/I with its perfect reduced form. Write r=dim_Fp I. For every k≥0 set I_k=I∩p^k A, u_k=dim I_k. For i∈I_k choose y_i∈A with p^k y_i=i and define the defect quadratic form and polarization
   q_k(i)=p^k q(y_i)=B(i,y_i)/2,
   b_k(i,j)=p^k B(y_i,y_j)=B(i,y_j).
These are well defined independent of lifts: changing a lift by an element killed by p^k does not change the scaled quadratic or bilinear form. They are F_p-valued after identifying p-torsion in Q_p/Z_p with F_p via c/p↦c, because i,j are killed by p. The form b_k is symmetric because B(i,y_j)=B(y_i,j); q_k is its quadratic divided by two. At k=0 it is the zero form on I since I is isotropic.

For the quotient D, sum over representatives from I^⊥ and average over I. Using 1_(I^⊥)(x)=|I|^-1 Σ_(i∈I)e(B(i,x)), one obtains
  S_k(D)= |I|^-2 Σ_(i∈I) Σ_(x∈A) e(p^k q(x)+B(i,x)).
If i∉p^k A, there is a z∈A[p^k] with B(i,z)≠0, by perfection and (A[p^k])^⊥=p^k A. Translation by z leaves p^k q(x) unchanged but multiplies the sum by a nontrivial character value, so this inner sum is zero. If i∈I_k, completing the square with y_i gives p^k q(x)+B(i,x)=p^k q(x+y_i)−q_k(i). Therefore the exact surgery identity is
   **S_k(D)=|I|^-2 S_k(A) Σ_(i∈I_k)e(−q_k(i)).**
No claim that I_k is isotropic for the defect form: even though I is isotropic for B, its lifts may yield a nondegenerate defect.

Let e_k=dim rad(b_k), d_k=u_k−e_k the nondegenerate quotient rank. Since p odd, q_k vanishes on the radical, and its unnormalized Gauss sum has magnitude p^(e_k+d_k/2)=p^((u_k+e_k)/2). With c_A(k)=log_p|A[p^k]|=log_p|A/p^k A|, similarly c_D(k), use |D|=|A|/|I|² and the magnitude identity above to obtain
   c_D(k)=c_A(k)−2r+u_k+e_k,
   **d_k=c_A(k)−c_D(k)−2r+2u_k.**
Taking phases in the surgery identity, complex conjugation changes sign of q, so
   **Γ_k(A,B)=Γ_k(D,B_red) · Γ(I_k/rad b_k,b_k).**
The final factor is the normalized phase of the positive defect form, not the negative one. At k=0 the defect is zero and the formula reduces to ordinary isotropic surgery of §32.

### 33.2 Actual cyclic Jordan defect is one residue scalar

Apply this to actual A=A_n, I the norm–transfer intersection of §31 with r=min(λ,h), previous level A_L=A_(n−1), upper length M=v_α(P(α)), h=p^(n−2), N=ph, H=N−h. Let m=M−r. The actual I is a single cyclic truncated module F_p[t]/t^r with t induced by T. Each I_k is a submodule, hence itself a cyclic truncated block of dimension u_k. The linking form is balanced, so b_k(ti,j)=b_k(i,tj): choose t y_j as a lift of tj. The radical is a submodule; the nondegenerate quotient is consequently a single cyclic truncated module of dimension d_k.

Fix a generator g of I_k if nonzero, and assume d_k>0. On the quotient use the basis g,tg,...,t^(d_k−1)g. Balance implies b_k(t^i g,t^j g)=ℓ(t^(i+j)) for a linear functional ℓ, vanishing if i+j≥d_k. The top scalar
   κ_def=bar b_k(g,t^(d_k−1)g)∈F_p,
where bar b_k denotes the F_p coordinate of the p-torsion class b_k (multiply a representative by p and reduce mod p), is nonzero: otherwise the last nonzero basis vector is orthogonal to all, contradicting nondegeneracy. The Gram matrix has constant anti-diagonal κ_def and zeros strictly beyond it, so its determinant is (−1)^[d_k(d_k−1)/2] κ_def^d_k. For a nondegenerate symmetric F_p form of dimension d with Gram determinant Δ, diagonalization and the classical one-dimensional Gauss sum give normalized quadratic phase ε_p^d Legendre(Δ/2^d), with ε_p=1 or i according as p≡1 or 3 mod4. Since ε_p²=Legendre(−1), parity cancels exactly for this Hankel block. Thus
   **Γ(I_k/rad b_k,b_k)=1 if d_k even (including zero);**
   **Γ(I_k/rad b_k,b_k)=ε_p Legendre(κ_def/2) if d_k odd.**
This is an exact determinant-square-class result for a cyclic balanced defect, not a generic arbitrary symmetric form approximation. Changing its module generator multiplies the top scalar by a nonzero square, so the phase is independent of that choice within the fixed linking presentation.

The scalar may be obtained by finite residue lifts, without inverting class characters or estimating complex phases. In the integral fiber product R⊂S'=S_(n−1)×O, a snake representative of i∈I_A=ker(Norm,ρ) is P z_i mod P R, z_i∈S' lifting the common-residue kernel. If i∈p^k A choose z_i in its residue class so P z_i∈p^k R (subtract a representative from R), i.e. y_i=P z_i/p^k∈R represents a lift. Then
   b_k(i,j)=ℓ_n(P z_i z_j/p^k) mod Z_p.
This follows by evaluating B_n(P z_i,y_j); its expression uses only the finite rational group-ring product and coefficient functional of §31. For any such choices it is well defined by §33.1. Reducing p times that expression modulo p computes κ_def. The exact finite graph construction of §§30,32 supplies the relevant residue kernel and lifts.

### 33.3 Exact scaled upper factor and recursion for every lower exponent

In actual A=A_n, D=I^⊥/I is by §31 the orthogonal direct sum
   (A_L/A_L[p], pB_L) ⊥ (O/α^m, upper reduced form).
Consequently its scaled k-phase is the product of Γ_(k+1)(A_L,B_L) and the upper reduced k-phase. If m=0 the latter is trivial. For m>0, r=h and the upper reduced form is Tr(c uv), c=ω(α)^2/(N P(α)), v_α(c)=−δ−m where δ is the cyclotomic different exponent. After scaling by p^k and quotienting by the radical, its length becomes
   m_k=max(m−kH,0),
with the same coefficient multiplied by p^k. If m_k=0 or even, its phase Φ_k is 1 by §32 isotropic half-filtration. If m_k is odd, the leading one-dimensional scalar is κ_k≡p Tr(p^k c α^(m_k−1)) mod p. Compared with §32's κ=−α^M/P(α) mod α, the multiplier is (p/α^H)^k, whose residue is (−1)^k by Eisenstein Q. The partial-fraction/inverse-different evaluation of §32 applies to the resulting unit leading term, hence
   **Φ_k=ε_p Legendre[ (−1)^k κ/2 ] if m_k is odd.**
Because H is even, any positive m_k has the same parity as m. This is an exact upper phase at every p-scale, not only k=0. No root of unity is numerically approximated.

Combining all three factors gives the full actual recursion
   **Γ_k(A_n,B_n)=Γ_(k+1)(A_L,B_L) · Φ_k · Γ(I_k/rad b_k,b_k), k≥0.**
At k=0 the defect factor is one and we recover §32. For an odd-p perfect linking form, orthogonal cyclic decomposition gives each exponent-s Jordan form over F_p with determinant square class and dimension m_s. Its phase contribution is present precisely when s>k and s−k odd. Thus if J_s denotes the normalized phase of the F_p form at exact exponent s then
   **J_s=Γ_(s−1)/Γ_(s+1), s≥1.**
Given m_s from §30, J_s=ε_p^m_s Legendre(det_s/2^m_s) recovers the determinant square class of that Jordan form. This is the standard finite odd-p diagonalization relation: eliminate a maximal denominator self-pairing (or sum of two vectors with such mutual pairing, since 2 is a unit), split the resulting cyclic nondegenerate summand, and iterate. In particular the recursion provides residue discriminants at *every* exponent layer, not just the total unscaled Gauss phase. It concerns the fixed actual monogenic linking form; no presentation-independent isometry claim for ideal classes is made.

### 33.4 Only the same single near-window can need a new defect residue

The exact rank d_k has a simple expression from §30 and §32. Let s_i be the prior padded Smith exponents, put L_k=#{i:s_i>k}, U_k=min(r,max(0,M−kH)). The direct-defect p-height dimension of §32 is v_k=min(L_k,U_k), actual u_k=δ_k+v_k. Also from the orthogonal reduction D,
 c_D(k)=c_L(k+1)−c_L(1)+min(M−r,kH),
where c_L(1)=r and c_L(k+1)−c_L(k)=L_k. From §30, c_A(k)=c_L(k)+min(M,kH)−δ_k. Substituting in the rank identity §33.1, and noting min(M,kH)−min(M−r,kH)=r−U_k, yields
   **d_k=δ_k−|L_k−U_k|≥0.**
This is an additional exact rank interpretation of the actual gluing loss, not a separate assumed inequality. At k=0 the form is zero; for k≥1 the two numerical axis regimes have the following stronger phase recursions.

**Deep upper grade M≥kH+h.** Since k≥1, M>H, so λ≥H (if λ<H the monic leading grade gives M=λ by §30); hence r=h. Here U_k=r=h and δ_k=h−L_k by the first axis formula of §30. Thus d_k=0 and the defect phase is one:
   **Γ_k(A_n)=Γ_(k+1)(A_L) · Φ_k.**

**Shallow upper grade M≤kH−h.** Here U_k=0 and δ_k=#{i:s_i≥k}, by the second axis formula. The rank is d_k=#{i:s_i=k}. In fact the defect form agrees with the prior exponent-k Jordan form, not only its rank. To prove this let i=τ(x)∈I_k, x∈A_L[p], and choose y∈A_n with p^k y=τ(x). Lift to the integral fiber product, so
   p^k y−Q x=P z
for some z∈S_n. In the upper component Q=0, so z_U=p^k y_U/P(α) has grade≥kH−M≥h. The fiber-product condition implies z_L mod p=0. In the lower component Q=p, divide the equation by p:
   p^(k−1) y_L−x=P_L(z_L/p).
Thus **p^(k−1) Norm(y)=x in A_L**, and Norm(y)∈A_L[p^k] by norm after transfer. This proves inclusion I_k⊂τ(p^(k−1)A_L[p^k]); both have dimension #{s_i≥k}, since u_k=δ_k+v_k=δ_k and the direct side upper height v_k=0. Hence equality. For two such elements, adjunction yields
 b_k(τ x,τ x')=B_L(x,Norm(y'))=p^(k−1)B_L(Norm(y),Norm(y')).
This is exactly the F_p exponent-k Jordan layer form (higher-exponent and lower-torsion components are its radical). Changing a lower lift by an element killed by p^(k−1) does not change it. Thus defect phase equals J_k=Γ_(k−1)(A_L)/Γ_(k+1)(A_L). Here m_k=0, so Φ_k=1. Combining in the full recursion gives the simple exact identity
   **Γ_k(A_n)=Γ_(k−1)(A_L)** in the shallow upper regime.

Therefore for all k≥1 outside the open interval |M−kH|<h, the complete scaled phase needs only known lower phases and explicit upper leading-unit factors, with exact closed deep and shallow formulas. Since H≥2h, this open interval contains at most one integer k, the same possible residue window as the general Smith recursion §30. At that single k the nondegenerate defect rank is numerical from the exact Smith gluing rank and the displayed d_k formula, and only if it is odd is the one scalar κ_def needed. Even if the window k=1 has Smith rank fixed by the p-rank, a phase scalar may still be required when the defect rank is odd. No claim that ranks alone determine signs. This gives a structure-sensitive finite recursive determination of all scaled phases and Jordan discriminants, with one possible new sign-type residual calculation per class-tower step.

**Exact controls.** Defect replay uses three fixed small cyclotomic levels with 26 synthetic nonsingular monogenic multipliers, enumerates 73,424 finite class elements, and checks 116 exact scaled surgery identities and radical-size formulas by integer cyclotomic coefficient reduction, 116 numerical defect rank formulas, one nonzero even and 22 odd defect blocks (93 zero), 56 literal cyclic Hankel entries, 116 exact defect cyclotomic sums, six deep zero-rank and 73 shallow prior-layer exact phase identities, 26 one-near-window certificates. Separate scaled upper replay uses five fixed cyclotomic rings and 78 synthetic local unit/length profiles, 195 scales (78 trivial), 56,187 explicit quadratic elements, 117 exact nontrivial cyclotomic sum and leading-sign checks, 54 even/63 odd phases. All PASS; no numerical complex exponential evaluation. Synthetic examples test finite arithmetic only, not actual exceptional primes, presentation-independent pairings or new native theorem.

Independent nonauthor mathematical audit PASS: scaled isotropic surgery and phase sign, cyclic balanced Hankel determinant, scaled upper leading unit, exact defect rank formula, shallow prior Jordan-layer identification via lower divisibility, deep zero defect and unique near-window. Both independent full author replays EXIT0 with identical exact counts stated above. Portable replays available in [experiments PR #4098](https://github.com/the-omega-institute/trureturing-experiments/pull/4098). Fixed monogenic presentation and classical Gauss attribution retained; no actual exceptional WSS prime asserted.

## 34. Coherent equivariant linking isometry, exact Gauss–Smith blind spot, and golden residue sign

**Repository-first and prior art.** Actual protected trureturing dev 7775217122310a39134b7dc59f3accb78686e0f9: GoldenMonogenicTower.lean blob 72a4392971c90b7405ecc3e2765083b12eabf2f1 includes the finite cyclotomic rank/two-monomial suppliers; GoldenAnalyticMoment.lean blob 40ca02dbfbbbb94d4f31b105acfa91a4f6ae9eb8 includes signed weight distribution and reciprocal moment arithmetic. Actual source-theories dev 351b77f58d46b26e0b7cff521f40d249b0ce2982, WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md blob 12a0015f7b4f3faa10704f4d4518cb342a7b23b4 contains §§17–33. Organization code searches for FrobeniusAlgebra/linking pairing equivariant/balanced perfect form/GoldenMonogenicTower/Gauss phase defect found the actual WSS tower and scaled phase sources but no directly matching coherent equivariant classification. The algebra of changing a perfect associative form by a unit is classical Frobenius duality (related field-algebra form/homothety results in Will Murray, *Bilinear Forms on Frobenius Algebras*, J. Algebra 293 (2005), 89–101, [arXiv:1401.6486](https://arxiv.org/abs/1401.6486)); all ordinary odd-primary finite linking form classification by elementary factors and unit square classes is classical C. T. C. Wall, *Quadratic forms on finite groups, and related topics*, Topology 2 (1963), 281–298, [original paper](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wallform.pdf), and A. Kawauchi–S. Kojima, *Algebraic classification of linking pairings on 3-manifolds*, Math. Ann. 253 (1980), 29–42, [original paper](https://www.maths.ed.ac.uk/~v1ranick/papers/kawauchikojima.pdf), introductory odd-primary relation. We give elementary proofs of the needed special cases; no priority claim for these classical algebraic devices. The new project result is their exact comparison at the *actual fixed monogenic class tower*, the minimal cyclotomic presentation counterexample, coherent tower classification and exact residue sign obtained from the signed analytic/Fibonacci quantity. No actual WSS-prime existence or presentation-independent ideal-class form is claimed.

### 34.1 Complete Λ-equivariant classification on a fixed finite cyclic module

Let p odd, Λ=Z_p[[T]], and let A=Λ/J be a nonzero finite local cyclic Λ-module equipped with a fixed perfect symmetric Λ-balanced pairing B_0:A×A→Q_p/Z_p. Balanced means B_0(cx,y)=B_0(x,cy) for all c in Λ, i.e. multiplication by T is self-adjoint; it is not a skew/involution pairing. Write 𝑚 for the maximal ideal of the finite ring A. Its residue field is F_p (a proper ideal J⊂(p,T)). The actual ordinary golden presentation A_n=Λ/(P,ω_n) and B_P of §31 have precisely these hypotheses whenever the component is nonzero.

Every other perfect symmetric balanced pairing B is of the unique form
   **B_u(x,y)=B_0(ux,y), u∈A^×.**
Indeed perfection yields a unique additive automorphism L of A with B(x,y)=B_0(Lx,y). By balance of both forms, B_0(Lcx,y)=B(cx,y)=B(x,cy)=B_0(cLx,y), whence L commutes with Λ. Since A is cyclic as Λ-module, every Λ-linear endomorphism is multiplication by u=L(1), and it is invertible exactly for a unit. Conversely any such unit twist is perfect, symmetric and balanced by commutativity of A. Thus the perfect balanced forms are a torsor for A^×.

Every equivariant automorphism of the fixed module is multiplication by a unit v, and
   B_u(vx,vy)=B_(u v²)(x,y).
Hence B_u and B_w are Λ-equivariantly isometric iff u/w is a square in A^×. The principal units 1+𝑚 form a finite abelian p-group, so squaring is a bijection because p is odd (the order is a power of p from the bijection with the additive ideal). Reduction to F_p^× is onto, and its kernel is precisely 1+𝑚. Therefore there are exactly two classes:
   **equivariant isometry iff Legendre(u_bar/w_bar)=+1,**
where bars denote residue mod 𝑚. In particular every B_u is equivariantly isometric to c B_0 for a scalar c∈Z_p^× with the same residue as u; since u/c lies in principal units, a suitable square root realizes the isometry. If comparing two cyclic Λ-modules rather than forms on a fixed one, equality of their annihilator ideals is necessary and sufficient for module isomorphism (both identify with Λ/J), after which the same two-class comparison applies. This classification is of balanced pairings on that fixed cyclic module, not of arbitrary T actions with the same additive group.

### 34.2 Complete ordinary Gauss profile and precise equivariant blind spot

For a finite odd-p symmetric perfect form on an additive p-group, orthogonal cyclic decomposition is elementary: choose x of maximal exponent and y with full-denominator mutual pairing by perfection; if neither self-pairing has that denominator then x+y does because 2 is a unit. The resulting perfect cyclic summand splits orthogonally and one iterates. Each exact exponent-s homogeneous block has unit Gram form over Z/p^s. Its dimension m_s and determinant square class modulo p classify that block. Briefly, over F_p any nondegenerate two-dimensional diagonal form represents 1 (two sets of scaled squares with (p+1)/2 elements necessarily intersect after translation); split off this vector to reduce dimension, leaving the final determinant class. A congruence modulo p lifts inductively over Z/p^s: at stage p^k, the symmetric error matrix E can be canceled by a basis correction I+p^k X solving X^t G+G X=E over F_p, with X=G^(-1)E/2 for invertible symmetric G. Thus fixed rank and determinant residue classify the unit block. The intrinsic Jordan form at exponent s is the residual form on A[p^s]/(A[p^(s−1)]+p A[p^(s+1)]), from multiplication of the linking by p^(s−1), so these layer invariants are independent of the chosen orthogonal splitting. Wall's classical classification follows in this odd-primary setting.

The full scaled Gauss phases Γ_k of §33 recover every such determinant sign: the phase of the exact exponent-s Jordan layer is Γ_(s−1)/Γ_(s+1); its class is ε_p^(m_s)·Legendre(det_s/2^(m_s)). Thus padded Smith multiplicities and all scaled phases classify the *ordinary additive* linking pairing up to isometry. However equivariance imposes the extra unit square class of §34.1. For the scalar twist cB_0 its exponent-s residual determinant is multiplied by c_bar^(m_s). Therefore a nonsquare twist preserves every exponent determinant (equivalently the all-scaled Gauss profile) if and only if every positive exponent multiplicity m_s is even. We conclude
   **on a fixed nonzero cyclic Λ-module, Smith and full scaled Gauss profile distinguish the two balanced Λ-equivariant isometry classes iff some m_s is odd.**
If all m_s are even, both classes are ordinarily isometric with identical scaled phases but not Λ-equivariantly isometric. This is a precise blind spot, not the assertion that the Gauss profile ever recovers an arbitrary Λ-action or ideal from additive invariants.

**Minimal abstract counterexample.** Take A=F_p[t]/t², T acting by multiplication by t. Let B_0(x,y) be the coefficient of t in xy divided by p (read in Q_p/Z_p). Its Gram matrix on 1,t is p^(-1)[[0,1],[1,0]], perfect and balanced. For any nonsquare c mod p, cB_0 is ordinarily isometric (basis correction diag(c^(-1),1)) but not T-equivariantly, by the unit residue criterion. This module is a single nontrivial Jordan block. Its order is p², minimal for this phenomenon: the only nonzero additive p-group of order p has one positive Smith exponent with multiplicity one.

**Minimal synthetic monogenic ordinary cyclotomic presentation counterexample.** For p=3 let P=T²+3, and n=2, S_2=Z_3[T]/((1+T)^3−1). The polynomial is Eisenstein and its shifted roots are not p-power roots of unity: the sole primitive p-power candidate degree two is Q=T²+3T+3, not P. In X=Z_3[T]/P we have T²=−3, T³=−3T, hence (1+T)^3−1=−9. Thus
   A_2=Λ/(P,ω_2)≅(Z/9)^2 as additive group, T matrix [[0,−3],[1,0]].
The actual presentation-style B_P here is defined by the same coefficient-functional formula of §31, but the polynomial is synthetic, not the actual golden characteristic series. In cyclic Y basis, P(Y−1)=Y²−2Y+4 has inverse (2+Y)/9 modulo Y³−1. Hence the form on basis 1,T has Gram matrix
   (1/9)[[2,−2],[−2,3]].
The nonsquare c=2 gives an ordinarily isometric balanced form: modulo 9, V=[[1,3],[1,8]] has unit determinant and V^t (2 GramNumerator) V=GramNumerator. It does not commute with T; no equivariant isometry exists by the unit class theorem. Both forms have identical full scaled Gauss phases, since exponent 2 has multiplicity two. This example has order 3^4 and is minimal among such finite monogenic cyclotomic presentations (with distinguished P and finite ordinary quotients): a nonzero blind profile has even total exponent sum b_n; if b_n=2 it would have rank two, requiring n≥2 and λ=2 by min(λ,p^(n−1)) (p-power level is odd). Every root slope then is at least 1/2, since denominator divides its local degree≤2. At the first cyclotomic step H=p−1≥2, all root contributions to the class increment are at least one by §26's monic Eisenstein Q formula, so b_2≥b_1+2≥3 and later orders cannot decrease. Thus b_n must be at least four. This is a synthetic p=3 model only; the actual golden p=3 has F_(3−χ_5(3))=F_4=3 and D=0, so is not an exceptional WSS prime.

### 34.3 Exact blind-level classification in actual golden depth one

For the actual nonzero ordinary golden component, p-rank at level n is min(λ,N), N=p^(n−1) odd, by §19. Before saturation the rank is odd, so at least one positive exponent multiplicity is odd. If λ odd the same holds at all levels. After reaching saturation, the next and all subsequent levels shift every positive exponent by one (§19, also §30); multiplicities stay identical. Consequently whether a level is blind to the balanced equivariant sign can change only at first rank saturation, and is then constant. If λ<p−1, §30's λ<H closed recursion at every n≥2 gives the explicit vector one exponent b_1+n−1 and λ−1 exponents n−1, starting with prior cyclic rank one. These are distinct since b_1>0, so every level has an odd multiplicity and no blind level at all.

Specialize now to the actual D=1 branch. For λ=1 all groups are cyclic; for λ≥2 the actual P is Eisenstein, balanced vectors from §20. If λ even and nonresonant, after the unique crossing the class length B_n is p^R+λ(n−1−R), with p^R odd; the Smith vector of the λ saturated rank has multiplicities λ−r,r where r=B_n mod λ. Thus r is odd and the signs are always distinguishable. If λ=(p−1)p^s is resonant (necessarily even), write h=p^s and the exact §20 jump as b_(s+2)=h+m, m≥λ. Rank first saturates at n=s+2; all later b_n=h+m+λ(n−s−2). The balanced multiplicities λ−r,r now both even exactly when r is even, equivalently m odd because h is odd. Therefore
   **in the actual depth-one branch, a level is phase-blind for balanced Λ-equivariant sign exactly in the resonant case λ=(p−1)p^s, m odd, n≥s+2.**
Before saturation there is no blind level. This is conditional on an actual exceptional prime existing and having the stated branch, not a claim it does.

### 34.4 Coherent tower classification and actual analytic-versus-monic residue sign

Return to actual nonzero monogenic X=Λ/(P), with a fixed cyclic generator and usual maps N_n:A_n→A_(n−1), τ_n transfer. Reference pairings B_(P,n) from §31 have N_n and τ_n adjoint. Let B'_n be any family of perfect symmetric balanced pairings on the same modules, and require the same adjunction at every step. By §34.1 write B'_n=B_(u_n) relative to B_(P,n) for unique u_n∈A_n^×. Adjunction for B'_n is equivalent to N_n(u_n)=u_(n−1) under the ring projection. Indeed for any x,y,
 B'_n(x,τ_n y)=B_(P,n)(u_n x,τ_n y)
             =B_(P,n−1)(N_n(u_n) N_n(x),y);
whereas B'_(n−1)(N_n(x),y)=B_(P,n−1)(u_(n−1)N_n(x),y). Norm is onto and the lower form is perfect, so equality for all x,y is precisely the residue-unit compatibility. Conversely that compatibility proves adjunction. The inverse limit of these unit families is exactly X^×: actual X=lim A_n as rings for the fixed chosen generator, and the common residue is nonzero so the inverse-limit element of the complete local ring X is a unit. Any compatible equivariant isometry family is similarly multiplication by a compatible family v_n, i.e. v∈X^×; it identifies two twists iff their ratio is v² in X.

The complete local ring X has residue F_p and its maximal ideal (p,T) is topologically nilpotent (T acts nilpotently mod p, and X is finite free over Z_p). Every principal unit has a square root in 1+(p,T) by Hensel since 2 is invertible, or the convergent binomial series with p-integral binom(1/2,j). Thus
   **exactly two coherent balanced adjoint tower isometry classes**, determined by the single common residue Legendre sign of the twisting unit. If the whole tower's ordinary scaled Gauss profiles are compared, these always distinguish the two coherent classes because A_1 is nonzero cyclic by exact §18–19 when X≠0; it has a single positive exponent multiplicity one. Even if a saturated late level is phase-blind as above, the first-level full scaled profile detects the coherent sign. No claim of a preferred presentation-independent pairing on ideal classes is made.

There are two natural reference forms on the fixed actual presentation: the declared monic P form and the analytic f-form, where actual characteristic series f=U(T)P(T) with U∈Λ^×. Define B_(f,n) by the same coefficient formula ℓ_n(f^(-1)xy) mod Z_p instead of P. Evaluation of U in each S_n is a unit and compatible under the ring projections; thus B_(f,n)=B_(P,n)(U^(-1)x,y) and this family is balanced perfect with the same adjunction. The ratio to the monic form has residue U(0)^(-1) mod p. Since f mod p = T^λ U mod p, its leading nonzero coefficient f_λ mod p equals U(0) mod p. Inverting does not change a Legendre sign. Hence the exact actual comparison is
   **B_f and B_P are coherently Λ-equivariantly isometric iff Legendre(f_λ)=+1.**
If so an isometry from B_f to B_P is multiplication by v with v²=U in X, indeed B_f(vx,vy)=B_P(U^(−1)v²x,y)=B_P(x,y). This global unit root restricts to compatible maps on all finite classes. If the sign is negative, they are not equivariantly isometric at any nonzero level, though an individual phase-blind level may make them ordinarily isometric. The explicit residue f_λ is the leading signed binomial moment of §17 in the f coordinate, computable exactly (no decimal approximations). In the actual depth-one resonant branch, §20 proves that m>λ implies f_λ≡χ_5(p) F_q/p² mod p, with q=p−χ_5(p) and F_q the exact Fibonacci integer. In particular a phase-blind late level has m odd and λ even, so automatically m>λ. At such a level the equivariant sign invisible to all scaled Gauss phases is exactly
   **Legendre_p(χ_5(p) F_q/p²).**
More generally the same normalized golden quotient sign applies in every actual depth-one resonant m>λ branch, whether blind or not. We have linked the precise remaining coherent equivariant square class to the actual signed analytic/Fibonacci arithmetic, not merely to an arbitrary scalar twist. These are conditional statements: no exceptional golden prime is exhibited, no sign pattern for all primes is asserted.

**Exact controls.** Node BigInt replay: eight finite truncated local rings, 662 exact Hankel Gram checks, 536 perfect balanced functionals/units with 268 square residues and 126 principal-unit square checks; 28 synthetic finite monogenic cyclic tower profiles, 15,698 explicit class elements, 96 scaled phase twist comparisons (one blind and 27 visible profiles), three minimal abstract counterexample instances and one explicit degree-two tower example including four exact Gram entries and ordinary conjugacy. 180 synthetic resonant parity profiles and 522 leading unit residue congruences; six explicit compatible square roots mod p^6 on cyclic group rings and three exact lower projection checks. All PASS. Synthetic finite arithmetic controls only; the actual Fibonacci sign formula is conditional and follows from the proven §20 normalized identity, not from a WSS-prime search. No presentation-independent linking or new native claim.

Independent nonauthor mathematical audit PASS: fixed cyclic balanced-unit square classes, ordinary all-scale layer determinant profile and exact parity blind criterion, explicit synthetic minimal order-81 example with exact Gram and ordinary conjugacy, actual depth-one resonance parity and signed Fibonacci leading-unit condition, compatible tower adjunction and global square-root classification. Reviewer independently fetched protected actual native suppliers and exact source blob, checked primary Murray/Wall/Kawauchi attribution and reran full exact script EXIT0 with identical counts stated above. Portable replay available in [experiments PR #4104](https://github.com/the-omega-institute/trureturing-experiments/pull/4104). Actual p=3 is not exceptional; no presentation-independent ideal-class pairing or actual WSS-prime existence claim.

## 35. Involution norm obstruction and the actual affine coordinate linking equivalence

**Repository-first and prior art.** Actual protected trureturing/dev inspected 8de756b28e264e39296645a1ca63fe83113acdfb: GoldenMonogenicTower.lean blob 72a4392971c90b7405ecc3e2765083b12eabf2f1, GoldenAnalyticMoment.lean blob 40ca02dbfbbbb94d4f31b105acfa91a4f6ae9eb8, WSS owner Problems/wall-sun-sun-golden-unit-lift.md blob 42988bfe969dacdca1dc15320efcb065ceb22c1f. The relevant finite-field golden tower reference Library/Tower/first2017separablegenerators.md blob 1a04612bdd8d4a8af9192e0c51318b9a5e6a1c08 concerns separable generator counts and is not a supplier of this linking equivalence. Actual source-theories dev 84d0167fe5c5af151fec333f413b3f5a2b11a4, WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md blob a28a5304ba990293134cec92407a3bdd6b0c1823 contains merged §§17–34, including exact affine coordinate f=A∘ι_u, fixed monogenic class linking forms and two coherent residue-sign classes. Organization searches for semilinear involution linking, reciprocal GoldenMonogenic and affine involution found the prior WSS and other unrelated golden entries, not this exact comparison. Related classical background: Murray, *Bilinear Forms on Frobenius Algebras*, J. Algebra 293 (2005), [arXiv:1401.6486](https://arxiv.org/abs/1401.6486), unit and norm considerations for associative forms; Cruickshank–Quinlan–Szechtman, *Hermitian and skew hermitian forms over local rings*, LAA 551 (2018), [arXiv:1705.01562](https://arxiv.org/abs/1705.01562), involutive local rings and classical local form classification. The present symmetric balanced form with an **external** semilinear involution is not asserted to be their sesquilinear Hermitian setting. The elementary local norm and lifting facts are proved below; no claim of general priority for classical square lifting. The new project contribution is the exact actual affine shifted-fibre equivalence, unit normalization sign and coherent transfer comparison, with an explicit obstruction and a precise limit on what involution can force. Pure number theory, no actual WSS-prime existence claim or presentation-independent class pairing.

### 35.1 Complete semilinear involution lifting and unit norm criterion

Let R be a nonzero finite commutative local p-ring with residue F_p, p odd, or a complete commutative local ring with residue F_p and topologically nilpotent maximal ideal for the unit statements below. Let σ be a ring automorphism with σ²=id (possibly the identity) inducing the identity on F_p. For a fixed finite cyclic module R carrying a perfect symmetric balanced form B as in §34, define the pullback B^σ(x,y)=B(σx,σy). This is again balanced and perfect, so by the unit theorem of §34 there is a unique c∈R^× such that
  **B^σ(x,y)=B(c x,y).**
This specifies the ratio direction. More generally (B_w)^σ=B_(c σ(w)). Applying twice to B gives exactly
  **c σ(c)=1.**
In particular the residue c_bar is ±1.

Any σ-semilinear bijection of the rank-one module is L_v(x)=v σ(x) with v a unit (because L_v(1)=v). Its pullback on the form is
  B(L_v x,L_v y)=B_(c σ(v)²)(x,y).
Hence L_v preserves B iff c σ(v)²=1, equivalently v²=c by the cocycle identity. The elementary square class theorem for odd-p local rings (§34) therefore gives existence iff c_bar is a square in F_p^×. The order of any such lift is also determined exactly:
  L_v²=m_(v σ(v)), (v σ(v))²=c σ(c)=1.
In a local odd-p ring the only square roots of 1 are ±1: in (x−1)(x+1)=0 one of the two factors is a unit since 2 is a unit. The residue of vσ(v) is v_bar²=c_bar, so L_v² is multiplication by the scalar c_bar∈{±1} lifted as ±1. Thus
- c_bar=+1: a semilinear involutive isometry exists, and every preserving lift squares to the identity;
- c_bar=−1: if p≡1 mod4 such preserving lifts exist but all square to −id and have order four; if p≡3 mod4 no preserving lift exists.
These exhaust possibilities; in the first case the lift may be identity when σ is identity. If one replaces B by a unit-twist B_w, the ratio becomes c_w=c σ(w)/w. Since σ acts trivially on the residue, c_w_bar=c_bar. Thus **existence of an involutive preserving lift cannot distinguish the two balanced unit-square isometry classes** of §34.

The exact unit norm image of σ is
  **{vσ(v):v∈R^×} = {w∈(R^×)^σ : w_bar is a square in F_p^×}.**
The forward inclusion follows by taking residue. Conversely, for a fixed w with square residue choose one of its two residue square roots and lift the root uniquely by odd-p Hensel (in finite ring by nilpotent-ideal induction, or in complete ring by the usual Newton iteration). σ of this root is another root with the same residue, hence equals it. Then w=v²=vσ(v). Uniqueness with chosen residue also follows directly: two roots lifting the same residue differ by a factor whose square is one and residue is one. This covers involutions on a local ring without any field-normality hypothesis. In particular if a proposed fixed twisting unit is an involution norm, its residue sign must be positive, and conversely. An arbitrary invariant module or preserving involution alone does not imply the twisting unit is a norm.

A minimal pure algebra obstruction is the finite cyclic module F_p[t]/t² with B(x,y)=[t](xy)/p and σ(t)=−t, where [t] is its coefficient. Here c=−1 exactly. Thus no preserving σ-semilinear map for p≡3 mod4; when p≡1 mod4 the preserving lifts have order four, not two. Multiplying B by any residue sign preserves this obstruction. The order p² example is minimal among finite p-groups of this type: on the only order-p local ring F_p a residue-trivial involution is identity. These are abstract finite arithmetic examples, not actual golden exceptions.

### 35.2 Actual affine coordinate involution exchanges ordinary and shifted fibres

Use the actual §17–20 coordinate u=1+p, A(T) the analytic series and f(T)=A(u/(1+T)−1) the actual characteristic series of the ordinary golden tame component. Let
   ι_u(T)=u/(1+T)−1,
an involution of Λ=Z_p[[T]] because its constant lies in pΛ, so substitution is continuous for the (p,T)-adic topology and applying it twice gives T. It exactly exchanges A and f by their established definition. **This is a coordinate identity, not an assumption or proof of an analytic functional equation A=f.**

For n≥1 set N=p^(n−1), write Y=1+T on the ordinary cyclotomic ring
   S_n=Z_p[Y]/(Y^N−1),
and Z=1+T on the shifted ring
   S_n^u=Z_p[Z]/(Z^N−u^N).
Both are finite free Z_p of degree N and local, since reduction modulo p is F_p[T]/T^N; the shifted divisor is monic distinguished in T because u^N≡1 mod p. Their exact ring isomorphism is
   **ρ_n:S_n→S_n^u, Y↦u/Z, with inverse Z↦u/Y.**
Indeed these unit substitutions respect the respective defining powers. For N=1 both rings are Z_p and the map sends the corresponding Y=1 to u/Z=1. In the cyclic bases 1,Y,...,Y^(N−1) and 1,Z,...,Z^(N−1), let ℓ and ℓ^u denote coefficient at the identity basis vector 1. Then ℓ^u∘ρ_n=ℓ, because Y^0 maps to one and each Y^i, 0<i<N, maps to u^(i−N)Z^(N−i), with zero constant coefficient. The shifted product pairing ℓ^u(xy) is unimodular (the anti-diagonal pairs with exponents summing N have unit u^N; exponent zero pairs with itself). Thus it defines the same type of finite linking form after division by any nonsingular multiplier.

The ordinary actual class presentation is A_n^ord=S_n/(f)≅S_n/(P_f) by §19. Applying ρ_n sends f to A exactly: the equality f=ι_u(A) holds in Λ and descends continuously, and ι_u²=id. Hence
  **A_n^ord ≅ S_n^u/(A) ≅ S_n^u/(P_A)** semilinearly with respect to ι_u.
This is an isomorphism to the **shifted** analytic fibre; it is not a same ordinary-level T-linear map or an involution of the original A_n in general, since ι_u sends (1+T)^N−1 to a unit times (1+T)^N−u^N, and u^N≠1. The shifted multiplier is nonsingular because its ordinary counterpart is. If λ>0 the nonzero actual A_n ensures each such comparison is between nonzero modules; if λ=0 they vanish and any pairing comparison is trivial.

Let B_(f,n) and B_(A,n)^u be the coefficient linking forms with the full analytic series f and A in their respective rings. Because ρ_n preserves coefficient functional and extends to the rational rings, it transports the inverse multiplier:
  **B_(f,n)(x,y)=B_(A,n)^u(ρ_n x,ρ_n y).**
This is exact semilinear equality on the paired fibres with no unit correction, and the inverse limit gives the coordinate-related rings X_f=Λ/(P_f) and X_A=Λ/(P_A).

The tower projection maps commute across these two families; on the shifted tower the fibres are defined by Z^h=u^h at the previous level, h=N/p. For n≥2 the ordinary transfer multiplier Q=Σ_(j=0)^(p−1)Y^(jh) is carried to
  **ρ_n(Q)=Z^(-(p−1)h) Q^u(Z), Q^u(Z)=(Z^N−u^N)/(Z^h−u^h).**
This is the finite difference-of-powers identity: write Σ u^(jh) Z^(-jh) in a common monomial denominator. Consequently the shifted transfer is multiplication by this exact multiplier on a lift (well defined because Q^u annihilates the lower divisor), not by Q^u alone. After projection to Z^h=u^h the multiplier is p. Ordinary coefficient adjunction transports to shifted projection and this shifted transfer, and the full-series semilinear pairings are compatible at every level. We make no claim that the shifted transfer is another ideal-class operation in a different number field; it is the transported finite algebra of the actual tower.

### 35.3 Exact monic normalization sign and golden branch consequence

Let A=V P_A and f=U P_f be their actual Weierstrass factorizations with monic distinguished polynomial factors of common degree λ, and units V,U. The Möbius coordinate involution sends roots by β=u/(1+α)−1, with multiplicities preserved. Thus
  **P_f(T)=[(1+T)^λ/P_A(−1)] P_A(ι_u(T)).**
The numerator is a polynomial of degree λ, whose leading coefficient is P_A(−1): as Y=1+T tends formally to infinity, u/Y−1 tends to −1, or expand the polynomial after multiplying by Y^λ. This coefficient is a p-adic unit congruent to (−1)^λ because P_A is distinguished. After division the polynomial is monic distinguished (mod p the transformation gives (−T)^λ divided by (−1)^λ), and has exactly the correct roots; uniqueness gives the identity. Evaluating the polynomial identity at T=−1 (the polynomial numerator has removable denominator there) gives
  **P_f(−1) P_A(−1)=u^λ.**
Equivalently, each paired root has (1+α)(1+β)=u, and the product over all roots gives the same exact norm identity. This is an identity of p-adic units, not a decimal estimate.

Under ρ_n, the monic multiplier satisfies
  ρ_n(P_f)=P_A(−1)^(-1) u^λ Z^(−λ) P_A.
Hence transporting the monic ordinary linking form gives the shifted monic form twisted by
  **R_u=P_A(−1) u^(−λ) Z^λ**
because the inverse multiplier reverses the unit factor. Its residue is (−1)^λ, since u,Z≡1 mod the maximal ideal and P_A(−1)≡(−1)^λ. By §34 the possible semilinear isometries with this specified coordinate map differ by a unit multiplication on the shifted cyclic module, so the two monic ordinary/shifted forms are coherently semilinearly isometric iff
  **Legendre_p((-1)^λ)=+1.**
Sufficiency: the compatible unit R_u has a square root v in the complete local analytic X_A by the odd-p square theorem, whose restrictions give the semilinear corrections m_v ρ_n preserving the shifted monic form (v²=R_u), and commute with projection and transported transfer. Necessity follows already at any nonzero level by the square-class obstruction. If p≡3 mod4 and λ odd, no such semilinear monic isometry exists, although full-series forms remain exactly transported by ρ_n. In particular λ even (including the depth-one resonant degrees) gives no monic semilinear obstruction.

The units themselves obey the exact identity
  **U(T)=V(ι_u(T)) P_A(−1)(1+T)^(−λ)**,
by f=A∘ι_u and the polynomial factor formula. At residue level this is
   U(0)≡(−1)^λ V(0) mod p.
Equivalently for the leading analytic and characteristic coefficients (§34), f_λ≡(−1)^λ A_λ mod p. Consequently if p≡3 mod4 and λ odd, exactly one of the two full-vs-monic coherent sign comparisons (ordinary f vs P_f, shifted A vs P_A) has negative Legendre sign. They cannot both be normalized by the respective equivariant unit roots. If λ even, their residue signs agree, with no constraint that the common sign be positive. In the actual depth-one resonant m>λ branch §20/§34 the ordinary sign is Legendre_p(χ_5(p)F_q/p²), and the affine identity simply transports that same sign (λ even). Thus this actual involutive coordinate relation does **not** force the golden normalized Fibonacci sign to be a square; no unproved norm property of that specific analytic unit is inferred. The theorem supplies an exact source of monic normalization obstruction in the odd-degree case and its absence in resonant even degree, not an actual exceptional prime.

### 35.4 Conditional same-ring reciprocal involution, and sharp synthetic controls for non-forcing

One may separately consider the *untwisted* inversion σ_1:Y↦Y^-1 on ordinary S_n, which preserves every ordinary fibre. Suppose the actual distinguished ideal (P) is invariant under this inversion (an additional hypothesis, not known or inferred from the affine identity). Its monic reciprocal polynomial is Y^λ P(Y^-1−1)/P(−1), by the preceding root/leading argument with u=1; invariance and Weierstrass uniqueness force equality to P. The roots occur in inversion pairs; fixed root shifts would be β=0 or β=−2, neither possible (P(0)≠0 by finite class control, and −2 a unit for odd p). Hence λ is even and P(−1)^2=1 by the norm identity, so P(−1)=1 exactly (residue +1). Thus σ_1(P)=Y^(−λ)P.

The ordinary coefficient functional is invariant under inversion. Hence for B_P in §31 its pullback by σ_1 is B_c with c=Y^λ, as in §35.1, and the explicit map m_(Y^(λ/2)) σ_1 is an involutive isometry: the square-root condition v²=c holds and vσ_1(v)=1. It commutes with ordinary projections; ordinary transfer Q is itself invariant by inversion since Y^(-h) permutes the p powers in the finite ring, so it also commutes with transfer after projection of v. Both constant scalar twist classes admit the same involutive isometry; by §34 every balanced class is equivariantly isometric to one of them. More generally the local norm theorem of §35.1 says that even under such σ, a fixed twisting unit belongs to the involution norm image iff its residue is square. Mere existence of a preserving involution does not select that sign.

For explicit synthetic controls take P(T)=T²+2pT+2p (p odd), which in Y is Y²+(2p−2)Y+1 and is monic reciprocal. It is Eisenstein and all ordinary cyclotomic quotients are finite: its degree two can match a shifted p-power cyclotomic polynomial only at p=3, first layer, where P differs from T²+3T+3. Its depth at p is one, and both scalar twist classes have the explicit involutive isometry just proved. For the affine coordinate take P(T)=T²+p; it is Eisenstein with finite ordinary quotients by the same degree check, and in this ring ι_u(T)=−T exactly, because p=−T² and (p−T)/(1+T)=−T. Thus the affine ideal is invariant, P(−1)=u and the exact norm identity holds. This provides a synthetic depth-one model of full affine reciprocal coordinate symmetry with either scalar unit sign; multiplying the synthetic analytic series by a scalar nonsquare flips its leading sign without changing the invariant ideal or norm identity. It is not an actual golden analytic measure model, and demonstrates only that the coordinate/involution identities by themselves do not enforce the desired golden residue sign.

**Exact controls.** Portable Node BigInt arithmetic replay: seven finite truncated local rings with 21 residue-trivial involutions, 1,602 unit twists/cocycles and exact norm image comparisons, 2,796 preserving lift roots (2,716 involutive,80 order-four), 204 obstructed twists. Six ordinary/shifted cyclic ring pairs, 2,566 exact coordinate multiplication checks,74 coefficient checks,73 projections,18 exact transported multipliers,385 coefficient adjunctions;144 monic double transforms and norm identities,432 leading unit sign checks and144 monic multiplier transport identities; three reciprocal and three affine synthetic quadratic models. All PASS. These are pure finite algebra controls, not actual WSS prime examples, external applications or a presentation-independent class pairing. Written theorem only; no new native claim.

**Independent audit.** Mathematical proof and full exact replay PASS; see [experiment certificate #4111](https://github.com/the-omega-institute/trureturing-experiments/pull/4111). The replay tests finite local ring involutions and ordinary/shifted coordinate identities; it does not establish an exceptional prime or provide a kernel-checked Lean theorem.

## 36. The action-weighted rank-one Gauss invariant removes every fixed-level phase blindness

**Repository-first and scope.** Actual protected trureturing/dev 0a212d453763a5fb10767403967367fe35e8e9ec, Problems/wall-sun-sun-golden-unit-lift.md blob 42988bfe969dacdca1dc15320efcb065ceb22c1f; source-theories dev 6a21e67717cd79b74959f89e195ba21118a6d341, this volume blob 3375198961dbada59aa66304ad3c0bdf5fa2b626 includes merged §§17–35, especially exact signed circulant §18–19, depth-one Eisenstein §20, fixed presentation linking §31, scaled Gauss surgery §33, balanced classes and ordinary phase blindness §34, shifted coordinate equivalence §35. Organization searches for GoldenMonogenicTower action weighted Gauss, WSS rank-one phase and GoldenAnalyticMoment signed circulant found prior related tower experiments and unrelated entries but no duplicate weighted phase result. Prior art: C. T. C. Wall, *Quadratic forms on finite groups, and related topics*, Topology 2 (1963), 281–298, [original paper](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wallform.pdf), classical finite bilinear/quadratic forms; Murray, *Bilinear Forms on Frobenius Algebras*, J. Algebra 293 (2005), [arXiv:1401.6486](https://arxiv.org/abs/1401.6486), classical balanced form unit classification. Classical one-variable Gauss sum evaluation and Euler trace-dual formula (proved below for the required top coefficient) are not claimed new. The new project result is a canonical single **action-weighted phase** on each nonzero tower layer, with exact signed analytic circulant and depth-one eigenfield residue formulas, which removes the preceding ordinary scaled-Gauss blindness. Pure mathematics. The actual statements concern the existing fixed cyclic presentation and designated cyclotomic coordinate, not a presentation-independent ideal-class pairing or a WSS prime existence theorem.

### 36.1 A rank-one quadratic readout on every nonzero finite cyclic local module

Let A be a nonzero finite cyclic Λ-module over Λ=Z_p[[T]], p odd. Choose a cyclic generator g, identifying A with its finite local quotient ring R=Λ/Ann(g), with residue field F_p (a nonzero proper ideal of Λ is contained in (p,T)). Let B be a perfect symmetric balanced form R×R→Q_p/Z_p in the sense of §34. Put e≥1 for the largest positive Smith exponent, so p^e R=0 and p^(e−1)R≠0. Set
  r=dim_Fp(p^(e−1)R)>0.
This is the number of cyclic summands of exponent e. The map F_p[[T]]→p^(e−1)R sending f to p^(e−1)f·1 is well defined (p^e acts zero) and onto; T is nilpotent on this finite local module. Since F_p[[T]] is a DVR and its nonzero ideals are exactly (T^j), the module is a single truncated Jordan block F_p[T]/(T^r). Thus
  **s=p^(e−1)T^(r−1), sR≅F_p, s≠0, Ann(s)=(p,T)R.**
Indeed sR is the last nonzero line in that Jordan block, killed by p,T; a unit cannot kill s, and every nonunit belongs to (p,T)R and annihilates it. Equivalently on A, sA is a one-dimensional F_p vector space, kernel(s:A→A)=(p,T)A, independent of cyclic generator.

Use balancedness to define B_s(x,y)=B(sx,y)=B(x,sy). It is symmetric. Its radical on either side is exactly Ann(s), by perfection of B. Since p s=0, its values are inside (p^(-1)Z_p)/Z_p. It descends to a nondegenerate symmetric form on R/(p,T)=F_p. Under the chosen generator g, the scalar coefficient is
  **c(B;T,g)= p B(sg,g) mod p ∈F_p^×,**
where pB means take a rational representative in p^(-1)Z_p and reduce its product by p modulo p. Nonzero follows from the nondegenerate one-dimensional quotient. If g is replaced by vg for a unit v in R, c is multiplied by v_bar² by balancedness and Ann(s), so its Legendre class is independent of the cyclic generator. For a unit twist B_w in §34, c(B_w)=w_bar c(B).

Define the action-weighted normalized phase using the finite sum
  **G_T(B)=sqrt(p)/|A| Σ_(x∈A) exp(2πi B(sx,x)/2).**
Here the exponent uses the canonical identification of p-primary Q_p/Z_p with rationals of p-power denominator modulo Z (and 1/2 means multiplication by the inverse of 2 on this p-group). The quadratic form is constant on each coset of the radical: B_s(z,z)=B_s(x,z)=0 for z in it, so the sum is |A|/p times the nondegenerate F_p quadratic sum. The classical single-variable Gauss identity gives
  **G_T(B)=ε_p Legendre_p(c(B)/2),**
where ε_p=1 for p=1 mod4 and i for p=3 mod4 with the displayed positive exponential convention, and c/2 is division in F_p. In particular its magnitude is one, not merely nonzero. Alternatively the two phases differ by a sign directly through the square/non-square residue substitution on the exact F_p sum. Hence
  **G_T(B_w)/G_T(B)=Legendre_p(w_bar).**
By the complete balanced unit-square classification §34, equality of this single phase is necessary and sufficient for a Λ-equivariant isometry of two balanced perfect forms on the fixed cyclic module. Necessity can also be checked immediately because Λ-equivariant isometries commute with s and permute the finite sum. This gives a one-phase complete invariant for both equivariant square classes even when all ordinary phases Γ_k of §34 coincide. Unlike an arbitrary auxiliary quadratic form, s is determined by the actual Smith top exponent and Γ action alone. No comparison of different underlying modules is asserted.

The same argument describes the entire action filtration at top scale. For 0≤j<r, the image p^(e−1)T^j R has order p^(r−j) and the radical quotient is F_p[T]/T^(r−j) on which the induced form is balanced perfect. Its Gram matrix in the monomial basis has zero entries when the row and column indices i,l satisfy i+l≥r−j, and constant nonzero anti-diagonal c(B) at i+l=r−j−1. Consequently its determinant is (-1)^(d(d−1)/2)c(B)^d, d=r−j; using the finite field quadratic Gauss formula, twisting by w changes its phase by Legendre(w_bar)^d. It detects the sign exactly when d is odd. In particular the last scale j=r−1 is the unique rank-one readout in this filtration and is always detecting. This proves the entire parity pattern of weighted top-scale Gauss phases, not just existence of an ad hoc distinguishing form.

**Coordinate naturality.** Let the designated generator γ=1+T of Γ be changed to γ^a with a∈Z_p^×, so T'= (1+T)^a−1 = aT+O(T²). The same top block has length r, hence s'=p^(e−1)(T')^(r−1)=a^(r−1)s exactly on A (every higher T power kills the top block), and
  G_(T')(B)/G_T(B)=Legendre_p(a)^(r−1).
The weighted phase is therefore relative to the designated cyclotomic generator when r is even; when r odd it is independent of such reparametrizations. The ratio of two forms' phases is always independent of that change. In §35 the shift map ρ sends T to u/Z−1=(p−(Z−1))/Z. On the top block p^(e−1)A killed by p, this acts as -T'+O((T')²) in shifted T'=Z−1; the analogous exact scalar is (-1)^(r−1). Full-series pairing transport remains exact and the ratio invariant on comparisons transported together. This is the shifted fibre correspondence, not an ordinary tower automorphism. For general weighted j, the same argument gives scaling a^j times a principal unit on the form and hence phase change Legendre(a)^(j(r−j)); for the rank-one case it reduces to the formula above.

### 36.2 Actual finite signed circulant formula, with finite precision sufficiency

In the actual nonzero ordinary tame component A_n=S_n/(f), S_n=Z_p[Y]/(Y^N−1), N=p^(n−1), identify the cyclic generator with 1. Let F be the N×N multiplication matrix of the exact characteristic power series image f in this cyclic basis. By §18–19 its entries are signed Teichmüller cylinder sums (actual signed table and exact Teich coordinate); it is nonsingular over Q_p and its Smith quotient is exactly A_n, not only a class size. Let L select the 1=Y^0 coefficient, and v be the coefficient vector of (Y−1)^(r−1), where e,r are the actual Smith top exponent and multiplicity of F. Then
  **c_f = p^e L F^(-1) v mod p.**
Indeed c_f=p B_f(s·1,1) mod p with B_f from §34, yielding exactly this expression. The matrix p^e F^(-1) is integral: p^e annihilating its cokernel means each vector p^e basis column lies in FZ_p^N, equivalently p^e F^(-1) is integral. In particular the formula is valid even if the original unscaled pairing coefficients had large denominators. Its value is nonzero by §36.1.

There is a finite-precision arithmetic determination without factoring the p-adic analytic series. It is enough to compute each entry of F modulo p^(e+1). For if F'=F+p^(e+1)D with D integral, then F'=F(I+p^(e+1)F^(-1)D) and the factor in parentheses is I mod p and invertible over Z_p. Thus F' has the same cokernel and Smith exponents, and p^e(F')^(-1)≡p^e F^(-1) mod p since p^e F^(-1) integral. This proves the formula's value stable at that precision. One can determine e itself by increasing finite precision until the largest Smith exponent has been reached: invariant factors of the quotient by p^k are min(k,e_i), so once no exponent equals k, all e_i are determined, equivalently k>e. Teichmüller roots are computed modulo p^(e+1) by unique lifting of the (p−1)-st root of unity with fixed nonzero residue; the wild cylinder positions still use exact modulus p^n from §18.2. The finite signed sums thus provide an exact terminating arithmetic procedure. This is a computation of one fixed project's mathematical invariant, not a search over primes.

For the monic distinguished factor P and f=UP, comparison of the two forms as in §34 gives
  **c_f / c_P = U(0)^(-1) mod p, G_T(B_f)/G_T(B_P)=Legendre_p(f_λ).**
The actual resonant depth-one m>λ branch gives the normalized Fibonacci quotient sign Legendre_p(χ_5(p)F_q/p²) by §20.3 and §34. This quotient is therefore visible at *each* nonzero actual finite level using one action-weighted phase, even every late level whose ordinary all-scale phases are sign-blind. This is a complete separation result for the two coherent isometry classes under the actual designated Γ action; it is not a claim that either sign necessarily occurs at an actual WSS prime.

### 36.3 Exact eigenfield formula in the actual Eisenstein branch

Assume the actual depth-one branch D=1, λ≥2 with P the monic Eisenstein factor (as in §20). Write β for its root, L=Q_p(β), O=Z_p[β], w=v_β=λ v_p, γ=1+β, N=p^(n−1), ω_n(T)=(1+T)^N−1, b=w(ω_n(β))>0. Section 20 identifies A_n with O/β^b and its balanced Smith vector. Write b=λ(e−1)+r, 1≤r≤λ; then e and r are precisely the top exponent and multiplicity of §36.1 even when b is divisible by λ (r=λ). Define the two units' leading residues
  ρ=overline(p/β^λ)=−(P(0)/p)^(-1) in F_p^×,
  η_n=overline(ω_n(β)/β^b) in F_p^×.
The first identity follows from P(β)=0 and lower nonconstant coefficients divisible by p, dividing by p and reducing mod β. The second is well defined by the finite class control. The exact coefficient formula is
  **c_P=−ρ^e η_n^(-1), c_f=−ρ^e η_n^(-1) U(0)^(-1) in F_p^×.**

Proof. The group-ring coefficient ℓ_n(P^(-1)T^(r−1)) is the mean over roots of ω_n, since ℓ_n(Y^i)=1 iff i=0 mod N. Consider the rational function over Q_p
  R(T)=T^(r−1)(1+T)^(N−1)/(ω_n(T)P(T)).
Its denominator has distinct roots: both monic factors are separable in characteristic zero, and share no root by actual finite class control. Its numerator has degree N+r−2≤N+λ−2, two below the denominator. Partial fractions consequently have sum of simple-pole coefficients zero (coefficient of T^-1 at infinity). At a root t of ω_n, put Y=1+t, where Y^N=1. Since ω_n'(t)=N Y^(N−1), the simple-pole coefficient is t^(r−1)/(N P(t)); summing gives the group coefficient. At P's roots, the sum of residues is the field trace of β^(r−1)γ^(N−1)/(ω_n(β)P'(β)). Therefore exactly
  ℓ_n(P^(-1)T^(r−1))
    =−Tr_(L/Qp)(β^(r−1)γ^(N−1)/(ω_n(β)P'(β))).
Multiply by p^e and put H=p^e β^(r−1)γ^(N−1)/ω_n(β). Its valuation is λe+r−1−b=λ−1, so H is integral. The trace identity Tr(H/P'(β)) is the top coefficient in the integral power basis H=Σ_(i<λ) h_i β^i. Indeed Lagrange interpolation of each monomial T^i (i<λ) at all λ roots of P has top degree coefficient Σ β_j^i/P'(β_j), equal to 0 for i<λ−1 and 1 for i=λ−1. The distinct fractional valuations of the integral basis from §20 show h_i divisible by p for i<λ−1 and h_(λ−1) a unit when w(H)=λ−1. Thus its top coefficient mod p is overline(H/β^(λ−1))=ρ^e η_n^(-1), because γ has residue 1. Combining with the minus sign of the partial fraction identity proves c_P exactly. Multiplying by the inverse leading unit gives c_f.

In the actual resonant branch λ=(p−1)p^s, before the tie the leading η_n is 1 (below-threshold p-th powering leading monomial), and ρ=−1 if m>λ, by §20.3. At the critical step, write m=w(Q(β)), Q=Φ_(p^(s+1))(1+T), j=m mod λ, k=(m−j)/λ. The exact coefficient minimum §20.3 gives unique winning j with v_p(q_j−a_j)=k. Then
  η_(s+2)= ρ^k · overline((q_j−a_j)/p^k),
since ω_(s+2)=ω_(s+1)Q and η_(s+1)=1. At every later step b increases by λ and η multiplies by ρ, by the strictly above-threshold linear binomial term. Correspondingly e increases by one and r is unchanged, so c_P and c_f from the boxed formula stabilize after the resonant step (more generally after any strict crossing, without resonance). At depth-one resonant blind levels §34 forces m odd, λ even, h=p^s odd, hence b=h+m+λ·integer even and r even. Therefore the absolute rank-one phase in a blind level is coordinate-dependent under a nonsquare change of Γ generator, but the comparison c_f/c_P and its Legendre sign are intrinsic to the simultaneous pair with its Γ module structure. The actual golden normalized quotient is precisely this sign in the m>λ branch; the theorem proves visibility, not a forced value of the sign or an actual exceptional prime.

The formulas apply to arbitrary finite class tower levels under the stated fixed presentation, with eigenfield computation only under D=1 and λ≥2. All precision statements are exact algebraic residues. No claim of a full native Lean formalization or general WSS existence is made.

### 36.4 Direct finite cyclotomic readout at resonance; no Weierstrass factorization needed for the late phase

Assume the same actual D=1 resonant branch, λ=(p−1)h with h=p^s, and take the resonant step n=s+2, N=ph. Keep β and its eigenfield as above, and let α=ζ_N−1 in the degree-λ cyclotomic field C=Q_p(ζ_N), Q(T)=Φ_N(1+T)=Σ q_iT^i. The actual finite signed cyclotomic integer E=f(α) of §24 has grade m=w_C(E) equal to w_L(Q(β)); both grades use λv_p. As in §20, write uniquely m=λk+j with 0≤j<λ, k≥1; the unique winning coefficient difference q_j−a_j has valuation k (distinct fractional power-basis grades). Let
   E_* = overline(E/α^m)∈F_p^×,  ρ_C=overline(p/α^λ)=−1,
and ρ_L=ρ as in §36.3. The formula for ρ_C follows from Q(0)=p. The unit U(α) has residue U(0), so evaluating P(α)=P(α)−Q(α) and taking its leading grade gives
   E_* = −U(0) ρ_C^k overline((q_j−a_j)/p^k).
This is valid also for the minimal tie m=λ (j=0,k=1). In the eigenfield, η_(s+2)=ρ_L^k overline((q_j−a_j)/p^k) by the previous section. Combining the exact formulas yields
   **c_f at n=s+2 = ρ_L^(e−k) ρ_C^k / E_* in F_p^×.**
Here e is the top Smith exponent at the **resonant step** (not the increasing exponent at later levels); since b=h+m, one has e−k=1 if h+j≤λ and 2 otherwise. This follows directly by writing e=ceil((h+λk+j)/λ), with 1≤h+j<2λ. All later c_f values equal this resonant-step coefficient, by the proven strict-crossing stabilization.

If m>λ the §20 tie criterion gives a_0/p≡1 and hence ρ_L=ρ_C=−1. Thus
   **c_f at every n≥s+2 = (-1)^e / E_* with e taken at n=s+2.**
This is an exact arithmetic value, not merely its Legendre class. More explicitly expand the actual finite algebraic E in its integral α-power basis E=Σ_(i<λ) E_i α^i, E_i∈Z_p. The coefficients are obtainable by a finite signed Teich cylinder sum and reduction in Z_p[T]/Q of the polynomial representing ζ^a=(1+T)^a with exponents taken modulo N. By the disjoint valuation classes of the cyclotomic power basis, the unique winning index is j above, v_p(E_j)=k, and all others have grade >m. Consequently E_*=(-1)^k overline(E_j/p^k), and
   **c_f at every n≥s+2 = (-1)^(e−k) (overline(E_j/p^k))^(-1) when m>λ.**
The finite signed moment therefore determines the late Γ-action-weighted phase λ-resonance coefficient from one leading coefficient, without computing the eigenfield P, or any inverse circulant or Smith matrix. To determine the winner and k, increase Teich coefficient precision until a nonzero leading residue is certified (E≠0); m and j then follow exactly from the distinct grade minimum. The resonant λ,h and actual depth D=1 are hypotheses, not inferred from this certificate alone. The orientation is still the designated ordinary T and cyclic generator 1, as in §§36.1–3. Changing T affects the individual phase as described there, not its ratio between forms. At m=λ the general formula includes ρ_L, and we do not drop this possibly different residue.

This refines the earlier §24 finite signed moment determining jump length: its leading residue, not just its valuation, controls a complete action-sensitive finite pairing invariant. At actual ordinary phase-blind saturated levels the ratio remains exactly the golden quotient sign from §36.2. There is no claim that a WSS prime exists or that either sign is forced.

**Exact controls.** Portable Node BigInt replay uses fraction-free Bareiss determinants and Cramer numerators for exact inverse coefficient residue, never a floating-point phase calculation. 140 synthetic nonzero class profiles, 124 exact independent Eisenstein trace-residue checks, 140 exact nonsquare unit twist comparisons and phase histograms, 192 weighted anti-diagonal Gram determinant checks, 744 designated-generator orientation and 140 affine shifted top-block orientation checks, 140 exact inverse-precision perturbations, four ordinary phase-blind profiles, 53 strict late stability comparisons. A further 42 synthetic resonant models (degree 2 and 6, p=3 or 7) check the direct leading cyclotomic moment coefficient against the signed analytic twist's exact inverse-circulant readout and 42 independent late-step eigenfield residue comparisons, including exact m=λ and strict m>λ. Separately eight actual fixed signed measure D=0 panels (p=3,7,11,13, layers 1–2), 718 exact Teich-cylinder cells and four exact tower projections; these are nonexceptional controls only, not a prime search. All PASS. No actual WSS prime, no external application and no new native Lean claim.

**Independent audit.** Full mathematical proof including §36.4 and exact updated replay PASS. See [experiments #4117](https://github.com/the-omega-institute/trureturing-experiments/pull/4117). The fixed actual signed panels are D=0 controls, while resonant profiles are synthetic. No actual exceptional prime, external application or kernel Lean claim.

## 37. Full companion–circulant reciprocity, sharp top precision and the actual golden depth equation at arbitrary depth

**Repository-first and scope.** Actual protected source-theories/dev 2c4dcb0ef9cd3c9834afddc203827429de2b9f99, this volume blob a599c27b99d490285867040b86ddcf058068d252 contains merged §§17–36, including the literal signed characteristic series f, exact actual monogenicity and dual presentations (§19), fixed balanced linking forms and adjunction (§31), unit-square classification (§34), action-weighted phase and depth-one trace formula (§36). Actual trureturing/dev 5579f8460ee001c9a5a691fa1d9894421159502e, Problems/wall-sun-sun-golden-unit-lift.md blob 42988bfe969dacdca1dc15320efcb065ceb22c1f verified. Organization searches for GoldenMonogenicTower Bezout Gauss, WSS top Smith precision, GoldenAnalyticMoment Bezout found no duplicate (one unrelated Katz entry). Classical background: Bézout/CRT and finite Frobenius algebra coefficient duality, e.g. Murray, *Bilinear Forms on Frobenius Algebras*, J. Algebra 293 (2005), [arXiv:1401.6486](https://arxiv.org/abs/1401.6486); Cattani–Dickenstein–Sturmfels, *Computing Multidimensional Residues*, [arXiv:alg-geom/9404011](https://arxiv.org/abs/alg-geom/9404011), global residue/top normal-form coefficients in a much more general algebraic setting. The elementary univariate reciprocal coefficient identity is proved here without root separability, not claimed novel in isolation. The new project contribution is exact full-form and coherent adjunction reciprocity for the **actual arbitrary-depth golden monogenic tower**, a sharp top-rank finite precision improvement, and a scalar depth equation imposing conditional constraints on the actual signed series and normalized Fibonacci quotient. No new native Lean or WSS-prime existence claim. The actual X remains cyclic by §19 even at higher depth; the present proof allows non-DVR, reducible and repeated-root P, not an assumption of a noncyclic Λ-module.

Use p odd ≠5, actual D=v_p(f(p))=v_p(F_(p−χ_5(p)))−1≥1, λ=deg P≥1, f=UP with U a unit and P monic distinguished. Fix chosen global cyclic generator of X=Λ/(P), Λ=Z_p[[T]], and the designated Γ generator Y=1+T. At level n let N=p^(n−1), ω=Y^N−1, S=Λ/(ω), A=X/(ω)=S/(P)=S/(f). All finite quotients are nonzero and finite by §§18–19. Write e≥1 for the largest Smith exponent of A and r≥1 for its multiplicity; p-rank min(N,λ), and r≤min(N,λ).

### 37.1 Entire fixed-presentation linking reciprocity without field separability

For a monic polynomial H of degree d over Z_p, let L_H select the coefficient of T^(d−1) in the unique representative of a class in Z_p[T]/H of degree <d. Its multiplication pairing (x,y)↦L_H(xy) is unimodular: on the power basis its entry is zero when i+j<d−1 and one when i+j=d−1, so determinant is the anti-diagonal sign, regardless of higher entries. This requires no root hypotheses. In our two monic lattices S and X (both finite free), multiplication by P and ω, respectively, is nonsingular over Q_p, since A is finite; equivalently P,ω are coprime over Q_p even if P has repeated roots.

For any integral polynomial g, let R be its integral remainder mod Pω. In Q_p[T] use the unique decomposition R=P a+ω b with deg a<N, deg b<λ. Existence/uniqueness follows from rational polynomial CRT or Euclidean identity: a is inverse-multiplier P^(-1)R mod ω and b is ω^(-1)R mod P, then their sum has degree<N+λ and agrees mod both factors. As P,ω monic, the coefficient of T^(N+λ−1) of R equals the top coefficients of a and b added, so is integral. Thus
  **L_ω(P^(-1)g)+L_P(ω^(-1)g) ∈ Z_p.**
If deg g≤N+λ−2 the sum is exactly zero in Q_p. This is the general algebraic reciprocal residue identity; it remains true for repeated P without division by P' or field traces.

The actual cyclic coefficient functional ℓ_S in §31 selects the coefficient of Y^0 in the cyclic basis 1,Y,...,Y^(N−1). For any rational S element z,
  ℓ_S(z)=L_ω(Y^(N−1) z).
Indeed top T coefficient equals top Y coefficient (monic linear change); multiplication by Y^(N−1)=Y^(-1) in S sends the Y^0 coefficient to Y^(N−1), and all other cyclic basis terms to lower powers. This includes N=1. Define the companion form on A via X
  **C_n(x,y)=L_P(ω^(-1)xy) mod Z_p.**
It is well defined symmetric balanced perfect, by unimodularity of the top coefficient pairing and nonsingular multiplier ω, exactly as in §31. Both classes x,y can be represented by integral polynomials (because S and X finite monic quotients); applying reciprocal identity to Y^(N−1)xy gives the full pairing equality
  **B_(P,n)(x,y)=−C_n(Y^(-1)x,y).**
Here Y^(N−1)=Y^(-1) on the finite class A, not necessarily on X itself; the form C_n descends through ω. The analytic full-series form similarly satisfies
  **B_(f,n)(x,y)=−C_n(U^(-1)Y^(-1)x,y).**
The inverse U is a unit of X; polynomial representatives in the finite quotient justify the identity without integrating a formal series over roots.

Moreover the C_n family is compatible with the actual norm–transfer adjunction: for Q=ω_n/ω_(n−1), a polynomial integral lift y of a prior class, C_n(x,Q y)=L_P(ω_n^(-1)Qxy)=L_P(ω_(n−1)^(-1)xy)=C_(n−1)(Norm x,y). This is exact equality mod Z_p on the same fixed X; independence of lifts follows from the descended forms. Thus this is a genuine coherent companion linking family, not a separate pairing chosen at each layer. By §34 the monic circulant family differs from it by the coherent unit twist −Y^(-1), residue −1. They are coherently Λ-equivariantly isometric iff Legendre_p(−1)=+1, and for p=3 mod4 the two balanced coherent classes differ at every nonzero layer (even if ordinary phases are blind). The full analytic f family differs from it by residue −U(0)^(-1), with relative sign Legendre_p(−U(0)). The absolute choice of normalized linking lattice and cyclic generator is fixed as in §31; no claim of canonical ideal-class pairing independent of presentation is made.

### 37.2 Minimal Bézout exponent, exact two-sided initial coefficients and weighted phase

Since e is exactly the least integer with p^e A=0, and A cyclic quotient of Λ, it is the smallest nonnegative e for which
  **p^e=a f+b ω, a,b∈Λ.**
Existence follows because the ideal (f,ω) is exactly the annihilator of the element 1 of the cyclic quotient. In S the class a is exactly p^e f^(-1); in X the class b is exactly p^e ω^(-1), both integral by the equation and the nonsingularity of the respective operators. These two residue elements do not depend on a chosen solution since multiplication is injective in the integral lattices. For degree statements choose a's unique remainder mod ω and b's unique remainder mod P; reduction mod p identifies S/p with F_p[T]/T^N and X/p with F_p[T]/T^λ. The ranks of the multiplication maps of these two reductions are both r: for a matrix F presenting A as S/f and W presenting it as X/ω, write Smith diagonals p^d_i; p^e F^(-1) and p^e W^(-1) have reductions of rank exactly the number of d_i=e, with zero extra factors contributing nothing. In a ring F_p[T]/T^m multiplication by a nonzero polynomial of T-order t has rank m−t, because that polynomial is T^t times a unit. Hence
  **ord_T(a mod p)=N−r in S/p, ord_T(b mod p)=λ−r in X/p.**
These leading coefficients do not depend on choice of representatives, since indices are strictly below N,λ. Reducing the full Bézout equation in F_p[[T]] gives a T^λ U + b T^N=0. At degree N+λ−r this implies
  **b_(λ−r)=−U(0) a_(N−r) mod p.**
All displayed leading coefficients are nonzero; no cancellation with higher terms, because full series a,b start at the indicated degrees.

The §36 action-weighted coefficient c_f is p^e ℓ_S(T^(r−1) f^(-1)) mod p = ℓ_S(T^(r−1)a) mod p. Since a mod p starts at N−r and T^N=0, only its leading coefficient contributes. The coefficient of Y^0 in T^(N−1)=(Y−1)^(N−1) is (-1)^(N−1)=1, because N odd. Therefore
  **c_f=a_(N−r), c_P=U(0)c_f=−b_(λ−r), c_C=b_(λ−r) in F_p^×.**
This is the full generalization of §36.3 beyond Eisenstein valuation or separability. Equivalently c_P=−[T^(λ−1)](T^(r−1) p^e/ω mod P,p), and c_f is obtained by multiplying by U(0)^(-1). The extra Y^(-1) in the full reciprocity formula acts by residue 1 on the last top Jordan line, hence leaves only the displayed minus. It gives an exact leading coefficient formula on the fixed λ-dimensional algebra rather than the potentially much larger N-dimensional cyclic group ring. The rank-one phase itself is ε_p Legendre(c_f/2). The complete detectable classification of the two equivariant classes from §36 holds on each actual nonzero finite layer regardless of valuation branch.

**All-depth late stability.** At n0=min{n:N≥λ}, ω_n∈pX since its reduction is T^N. For every n≥n0, the integral binomial identity ω_(n+1)=p ω_n V_n, V_n≡1 mod p in X (p odd), was already used for Smith shifts in §19. This implies e_(n+1)=e_n+1, r unchanged, and b_(n+1)=p^(e_n+1)/ω_(n+1)=b_n V_n^(-1) as elements of X. Hence b mod p, its leading coefficient, and all three weighted coefficients c_f,c_P,c_C are constant at every n≥n0. This extends §36.3's depth-one stability to every possible actual depth and non-DVR case, without diagonalizing the Γ action. One need only compute the coefficient at the finite stabilization onset; no larger late signed circulant is necessary.

### 37.3 One less digit of signed-circulant precision, and exact worst-case boundary

Use S with N and F=m_f its multiplication matrix. Define K=p^e F^(-1), an integral multiplication matrix whose mod-p element a starts at N−r. If r<N, this reduction is nilpotent in S/p (positive T-order). Every integral signed-coefficient perturbation f'=f+p^e d in S therefore satisfies
   F'=F(I+K m_d).
The right factor is a unit multiplication on S because its reduction is 1+nilpotent, hence it is an invertible integral matrix. Thus all Smith factors are unchanged (indeed the ideal f'S=fS), and the new top inverse residue is
   K'=p^e(F')^(-1)=(I+K m_d)^(-1)K.
Its initial T-order and leading coefficient mod p are unchanged: the factor has constant residue 1 since K has positive T-order. In particular c_f unchanged, even if higher inverse coefficients change. We obtain
  **if r<N, exact f in S modulo p^e determines all Smith exponents and c_f, with no extra digit.**
This is one digit less than §36.2's unconditional p^(e+1) bound. It applies to every level with N>λ, since r≤λ, and independently any r<N level. No statement that the entire top inverse matrix mod p is unchanged, only its rank/order and leading coefficient. By the same reasoning in X with W=m_ω and top residue b, if r<λ then ω mod p^e in the fixed X determines all Smith exponents and c_P (and c_f given U(0)). This is a finite coefficient stability statement in the fixed two lattices, not a claim that varying P arbitrarily preserves the arithmetic tower.

If r=N, then all N Smith exponents equal e, equivalently f=p^e v in S with v an integral unit. Indeed F=p^e times a GL_N(Z_p) matrix, and its quotient by p^e is multiplication by f/p^e, whose inverse is integral and has residue a unit. In this case f mod p^e is zero for every such f. Replacing v by a constant nonsquare multiple keeps the same Smith group but flips its weighted phase, while preserving f mod p^e. Thus even knowing e and r, this precision cannot determine c_f; p^(e+1) is necessary in the worst case and sufficient by §36.2. For r<N, the p^e general guarantee is also best possible as a worst-case one-digit threshold, not necessarily each instance's minimal precision. For example fix p odd and any k≥1, N=p, f=T+p^k, f'=T+p^(k+1). They are congruent modulo p^k in S. In the monogenic rank-one companion quotient the finite ordinary group is cyclic with exponent e=k+1, respectively e'=k+2, since at T=−p^k the binomial power (1−p^k)^p−1 has valuation k+1 (odd p linear term). Thus r=1<N and precision p^(e−1) fails even to determine e in this example. These are synthetic sharpness examples for the arithmetic presentations, not actual golden exceptions. For e=1, precision p^0 is no restriction, and f=T+p^0 or f=T etc may be replaced by finite choices with different cokernel; the sharpness assertion for e≥2 suffices for arbitrary high precision. Some individual f can require less than p^e; no universal lower bound for each individual presentation is asserted.

An exact adaptive procedure using the §18.2 actual finite signed Teich cylinder coefficients follows. Compute a lift f_k of the signed coefficients modulo p^k (k increasing) and analyze its integral multiplication matrix. If it is singular, increase k. If its top exponent e_k<k, invoke §36.2. If e_k=k and r_k<N, invoke the improved criterion: every compatible actual lift has the same Smith factors and weighted phase, so stop. In all other cases increase k. This terminates because the actual matrix is nonsingular and unconditional precision e+1 eventually determines it. Zero actual component is separately recognized by invertibility mod p; weighted phase then not defined. The leading λ and U(0)=f_λ are read from the exact actual signed binomial moment §17.3 (known λ by hypothesis or increasing coefficient index until first nonzero mod p, guaranteed μ=0). This avoids approximation and repeated computations at later levels once n≥n0. The homogeneous obstruction is a true worst-case necessity, but the actual golden series fixes a specific unit rather than allowing arbitrary twists.

### 37.4 An exact arbitrary-depth golden specialization equation

The preceding two-coordinate Bézout relation has an additional actual arithmetic constraint. Define G as the nonzero residue of the normalized golden value:
  G=overline(f(p)/p^D)=overline(χ_5(p) F_q/p^(D+1)), q=p−χ_5(p), by §17.1.
The equality follows from exact normalized asinh series, whose relative first correction has valuation 2(D+1)−v_p(3)>0. (The exceptional-prime regime D≥1 is assumed.) Write U0=overline(U(0))=f_λ mod p, C=c_f. Since ω(p)=(1+p)^N−1 has valuation exactly n and normalized residue ω(p)/p^n≡1 mod p by the elementary binomial recursion starting at p, the quotient at T=p is Z/p^min(D,n), as in §19.2. In particular e≥m=min(D,n). Evaluate p^e=a f+bω at T=p, divide by p^m, reduce mod p. The preceding order equations imply
  a(p)≡a(0)≡1_(r=N) C,
  b(p)≡b(0)≡−1_(r=λ) U0 C.
Consequently the exact equation in F_p is
  **1_(e=m) = C · [1_(D≤n and r=N) G − 1_(n≤D and r=λ) U0].**
This equation includes all boundary cases and directly links the actual signed leading moment U0, exact normalized Fibonacci digit G, top Smith multiplicity and action-weighted quadratic invariant. In particular:

- If D<n, the lower bound e≥D is attained iff r=N; at attainment C=G^(-1), and c_P=U0/G. This includes the case r=N=λ.
- If n<D, the lower bound e≥n is attained iff r=λ; at attainment C=−U0^(-1), c_P=−1, c_C=1.
- If D=n and N<λ, the second indicator r=λ is impossible, so e=n iff r=N and C=G^(-1). If D=n and λ<N, the first indicator impossible, so e=n iff r=λ and C=−U0^(-1).
- If D=n and N=λ, r<N forces e>n. For r=N=λ, e=n iff G≠U0; when that holds, C=(G−U0)^(-1). When G=U0 and r=N=λ, e>n and this single specialization does not determine C. It is essential not to infer r=N from G≠U0 alone, or to drop the equality/cancellation branch.

At T=0, the same exact identity specializes to p^e=a(0)f(0), since ω(0)=0. Put b1=v_p(f(0)) (the ordinary tame first layer length). Thus r=N iff e=b1, and in that case C=overline(f(0)/p^e)^(-1), refining the homogeneous top-block criterion already visible in §28 with its actual linking coefficient. Combining with D<n and e=D gives b1=D and the actual normalized congruence f(0)/p^D≡G mod p. No converse from that single congruence is asserted. In contrast, for n<D and r=λ, the relative pairing coefficient c_P/c_C is exactly −1, consistent with full reciprocity and the direct cyclotomic specialization.

These are conditional arithmetic classification constraints on the actual golden family for arbitrary depth; none requires the depth-one Eisenstein factor, a squarefree polynomial, a chosen eigenfield or a synthetic example. They do not select a WSS prime, or force the normalized golden sign for all hypothetical primes. Classical identities and finite algebra were used to obtain the project-specific exact links; all field-level statements are written only.

**Exact controls.** Portable Node BigInt replay: 120 synthetic monogenic profiles (82 with specialization depth D≥2, 21 explicitly repeated-factor P, including non-DVR), complete Smith comparisons on both integral lattices and analytic twist, 120 exact rational polynomial Bézout identities, 970 full monic and 970 full analytic reciprocal pairing coefficient comparisons including higher polynomial degrees, 120 all-depth and ordinary specialization equations (17 D<n,40 n<D,5 equal-depth N<λ,17 equal-depth λ<N,41 equal-depth N=λ, including 27 cancellation controls), 46 nonhomogeneous one-digit precision perturbations,74 homogeneous sign obstructions,68 companion precision controls and69 late all-factor/whole-residue stability controls. Three primes and three high precision exponents test the lower-digit sharpness example. Separately eight actual fixed signed measure nonexceptional D=0 panels (p=3,7,11,13, levels1–2),344 literal Teich cylinder cells, exact normalized Fibonacci residue and unit ordinary presentation checks. All PASS. The actual D0 panels do not exhibit an exceptional prime; all nonzero higher-depth test profiles are synthetic and separate from the conditional actual theorem.

**Independent audit.** Full arbitrary-depth mathematical proof and exact replay PASS. See [experiments #4123](https://github.com/the-omega-institute/trureturing-experiments/pull/4123). Actual fixed signed panels are nonexceptional D=0; all nonzero higher-depth controls are synthetic. No actual WSS prime, external application or kernel Lean claim.

## 38. Descending distinguished-polynomial staircase for the actual Smith tower and its weighted golden phase

**Repository-first and prior art.** Actual source-theories/dev c8e5369804ec9ef392a725dbb77bcd7df987da42, this volume blob 0568ec089b4f0836492c155a774f25d66634ad69 holds merged §37 arbitrary-depth companion reciprocity, all-depth top coefficient/depth equation and finite precision, following §§17–19 exact literal signed series/circulant and monogenic control. Actual protected trureturing/dev 50502f00186b1ec13de56e26f2aa45e87f70319b: Problems/wall-sun-sun-golden-unit-lift.md blob 42988bfe969dacdca1dc15320efcb065ceb22c1f; actual supplier D5/S3/Arith/CyclotomicFields/GoldenMonogenicTower.lean blob 72a4392971c90b7405ecc3e2765083b12eabf2f1 (two_monomial_finrank, cyclotomic_rank), GoldenAnalyticMoment.lean blob 40ca02dbfbbbb94d4f31b105acfa91a4f6ae9eb8 (signed_weight_block, weight_full_distribution, harmonic_annihilator), GoldenRayFiltration.lean blob c9cb00421ce09b09229ef592687a50d33a84fa1d (scaled_unit_dvd), ExceptionalDeepHistogram.lean blob 75c8a20856ea612ea1faa9e4bad1754dbe797356 (deep_gap_same_unit_class, deep_zero_fibre_card). The latter two are the original golden/Cayley depth arithmetic, not suppliers of Smith staircase or weighted pairing. Organization code searches for WSS preparation staircase, GoldenMonogenicTower Smith Euclidean, and GoldenAnalyticMoment distinguished polynomial phase found no matching prior project theorem. Classical background: Laurent Berger, *The Weierstrass preparation theorem and resultants of p-adic power series*, Münster J. Math. 14 (2021), 155–163, [arXiv:1910.05319](https://arxiv.org/abs/1910.05319), universal preparation and resultants; Sharifi [Iwasawa Theory Chapter 2](https://www.math.ucla.edu/~sharifi/notes/iwasawa-ch02.html), classical distinguished polynomial division/preparation; Jon Wilkening and Jia Yu, *A local construction of the Smith normal form of a matrix polynomial*, J. Symbolic Computation 46 (2011), [DOI 10.1016/j.jsc.2010.06.025](https://doi.org/10.1016/j.jsc.2010.06.025), a different matrix-polynomial Smith method over a field. General Euclidean and Hensel algorithms are classical; no general priority is claimed for peeling content or polynomial division. The new project contribution is a scalar, strictly descending preparation staircase simultaneously determining the actual golden class Smith factors, its action-weighted linking phase by an exact product of residue units, and its actual normalized depth deficit. No native Lean or WSS-prime existence claim. Pure arithmetic, fixed monogenic presentation, arbitrary depth (including possible non-DVR or repeated characteristic factor).

### 38.1 Scalar descending preparation, complete Smith classification and termination

First prove the finite algebra theorem in Λ=Z_p[[T]], p odd. Let H=H_0 be monic distinguished of degree d_0=N≥1, g=g_0∈Λ, such that A=Λ/(H,g) is finite. In the actual tower H_0=ω_n=(1+T)^N−1, N=p^(n−1), g_0=f the signed characteristic series of §18, λ its distinguished degree. Let S_H=Λ/(H), a finite free Z_p-lattice of rank d. The image of g is nonsingular as a multiplication operator over Q_p because its cokernel A is finite. For a pair (H_j,g_j), H_j monic distinguished degree d_j>0, form the unique integral polynomial remainder R_j of g_j mod H_j, deg R_j<d_j. It is nonzero by finite cokernel. Put
   a_j=min_i v_p([T^i]R_j)≥0,
   d_(j+1)=ord_T(overline(R_j/p^a_j))<d_j,
where the second definition refers to the first nonzero mod-p coefficient, not polynomial degree. Factor by ordinary Weierstrass preparation
   R_j=p^a_j U_j H_(j+1),    H_(j+1) monic distinguished degree d_(j+1), U_j unit.
When d_(j+1)=0 set H_(j+1)=1 and stop (terminal index L=j). Otherwise set g_(j+1)=H_j, i.e. exchange the two monic factors and continue. The preparation quotient U_j is actually an integral polynomial: divide R_j/p^a_j by monic H_(j+1) in Z_p[T], and the unique remainder degree<d_(j+1) is zero also in Λ by Weierstrass division. This is important for the finite arithmetic procedure.

Every smaller pair has finite quotient: after dropping the p-content and unit, multiplication by H_(j+1) on S_(H_j) remains nonsingular, hence the quotient Λ/(H_j,H_(j+1)) is finite, equivalently H_j multiplication on S_(H_(j+1)) is nonsingular. This remains true for repeated or reducible polynomials; no fields or simple roots are needed. Degrees strictly descend until d_(L+1)=0, with d_j>0 for j≤L. Moreover for each j≥1, g_j=H_(j−1) is monic distinguished of strictly greater degree than H_j and its reduction mod p is T^d_(j−1), which vanishes in F_p[T]/T^d_j. Thus a_j≥1 for j≥1 (only a_0 can be zero).

Let the Smith exponents of g_j on S_(H_j) include zero entries, with multiplicity d_j. Since unit multiplication is unimodular and scaling by p^a_j adds a_j to *every* exponent, the exponents are d_j−d_(j+1) copies of a_j, followed by a_j plus all d_(j+1) positive exponents of g_(j+1)=H_j on S_(H_(j+1)). Indeed the quotient after stripping the p-content is Λ/(H_j,H_(j+1)), whose mod-p rank is d_(j+1) since d_(j+1)<d_j. The smaller square presentation has exactly d_(j+1) entries, all positive, while the original stripped presentation has d_j−d_(j+1) zeros. At the terminal step all d_L entries equal a_L. Induction gives the exact theorem:
   **Smith multiset of A = for j=0,...,L, (d_j−d_(j+1)) copies of s_j=a_0+...+a_j.**
As always omit the zero exponents when describing A itself. This computes every exponent, not only their sum. Because a_j≥1 for j≥1, the cumulative positive exponents are strictly increasing. Thus the largest exponent e=s_L, top multiplicity r=d_L (when A nonzero), and total length Σ_j a_j d_j. The last identity follows by telescoping multiplicities. The number of scalar stages is at most N; once the first degree drops the remaining number is at most d_1. For the actual series f with λ<N, a_0=0 and d_1=λ since f mod p=T^λ U mod T^N. If λ≥N then a_0≥1. Thus for actual nonzero layers the stage count is at most min(N,λ+1). The zero actual D=0 layer has a_0=0,d_1=0 and no linking phase. This is an exact finite scalar presentation classification for the fixed monogenic class tower, not a classification of the entire ideal class group or a new cyclicity theorem.

### 38.2 Exact weighted top residue product along the very same descent

For any monic distinguished H of degree d, retain L_H top coefficient in the integral power basis and the symmetric balanced perfect linking form B_(H,g)(x,y)=L_H(g^(-1)xy) mod Z_p on nonzero S_H/g. This is the companion-type convention of §37; for the actual initial cyclic group ring S_(ω_n), its action-weighted coefficient is the same as the original cyclic convention because both select the coefficient of T^(N−1) modulo p after multiplication by the last top Jordan monomial (the extra cyclic factor Y^(N−1) has constant residue 1). More explicitly let e,r be the top exponent and its multiplicity, K=p^e/g integral in S_H; its mod-p T-order is d−r by §37 or direct Smith inverse rank. The rank-one weighted coefficient equals the leading coefficient κ of K at index d−r, since p^e L_H(g^(-1)T^(r−1)) selects it. No separability or eigenfield is assumed.

At a nonterminal step with g_j remainder p^a_j U_j H_(j+1), write e'=e_j−a_j for the top exponent of the smaller pair; it is positive by the rank argument. Top multiplicity remains r. The inverse multiplier K_j=p^e_j/g_j equals U_j^(-1) p^e'/H_(j+1) in S_(H_j). Reciprocal leading coefficient identity for the two monic factors (§37.2, or minimal Bézout p^e'=A H_(j+1)+B H_j and reduction at degree d_j+d_(j+1)−r) says that the leading coefficient of p^e'/H_(j+1) in S_(H_j)/p is the negative of the leading coefficient of p^e'/H_j in S_(H_(j+1))/p. Hence
   κ_j = −u_j^(-1) κ_(j+1),   u_j=overline(U_j(0))∈F_p^×.
At terminal step g_L=p^a_L U_L in S_(H_L), e_L=a_L, r=d_L, so κ_L=u_L^(-1). Here a_L>0 unless the original quotient was zero. It follows exactly that
   **κ_0 = (−1)^L ∏_(j=0)^L u_j^(-1) in F_p^×.**
The actual initial f/ω weighted coefficient c_f in §36 is precisely κ_0. In particular its normalized action-weighted phase is
   **G_T(B_f)=ε_p Legendre_p((−1)^L/(2∏ u_j)).**
This is a single product of the leading residue units obtained in the same scalar Smith descent. No rational inverse circulant, eigenfield trace, discriminant computation or matrix Smith operation is needed to determine it. Each u_j is simply the first nonzero coefficient of R_j/p^a_j mod p, because H_(j+1) mod p=T^d_(j+1). The formula extends all the way to non-DVR and repeated characteristic factors, and correctly retains the sign twist with fixed designated Γ generator as in §§36–37. If the input is changed by a balanced unit twist, the resulting phase still distinguishes the exact two equivariant square classes from §36. This is a complete simultaneous scalar Smith and weighted phase readout on the actual fixed presentation; it does not claim a canonical ideal-class linking form.

### 38.3 Finite precision implementation entirely by scalar polynomial arithmetic

The preparation at each step can be carried out directly by finite Hensel lifts, without computing roots or an irreducible factorization. Suppose F=R_j/p^a_j is known mod p^k with k≥1, and d=d_(j+1), m=d_j−1 (pad polynomial to bound m). Mod p write F=T^d V_0 with V_0(0)≠0. Choose G_1=T^d monic, V_1 a representative of V_0 of degree≤m−d. Given G_i,V_i with F≡G_i V_i mod p^i (i<k), compute the error polynomial E=(F−G_i V_i)/p^i mod p, of degree≤m. Choose
   B ≡ E V_0^(-1) mod T^d in F_p[T]/T^d, deg B<d,
   A=(E−B V_0)/T^d in F_p[T], deg A≤m−d.
The inverse V_0 modulo T^d is elementary because its constant coefficient is nonzero; the numerator is divisible by T^d by construction. Set G_(i+1)=G_i+p^i B and V_(i+1)=V_i+p^i A. The product correction mod p^(i+1) equals E by construction, G stays monic degree d and V integral polynomial with unit constant. The correction is unique: reduce mod T^d to force B, then A. Thus by induction these finite residues are exactly the prepared monic and unit factors, with degree bounds preserved. The case d=0 is terminal with G=1, V=F. All lifts use finite integral arithmetic only. This also proves preparation continuity at each requested precision without invoking approximate roots.

Given original H and g coefficients modulo p^K, retain the current precision at a step. Remainder by a known monic degree d_j polynomial uses integral coefficient subtraction, hence is well defined at that precision. If R_j≡0 at that precision one must increase precision; otherwise the content a_j is known, and dividing by p^a_j reduces available precision by exactly a_j. Prepare the normalized remainder using the preceding finite lift, then swap (H_(j+1),H_j) to get the next pair at precision K−s_j. Since e=s_L, **initial precision K=e+1 suffices** for every step (remaining precision before its content exceeds that content), including terminal residue unit. This is the same unconditional precision as §36.2 and exact for worst-case homogeneous top rank by §37.3. If e is unknown simply increase K until a terminal step is reached; the successful scalar recursion certifies its all exponents and phase for the specified H and g. For the actual f, the N cyclic coefficients mod p^K come from the exact signed Teich sums of §18.2, and changing to T basis Y=1+T is an integral monic change, giving the initial remainder. No Weierstrass factor of the infinite series is needed as input.

This unconditional procedure does not negate the stronger §37.3 nonhomogeneous precision bound. If r<N, actual signed coefficients modulo p^e suffice to determine Smith factors and phase, even though the direct descent may exhaust its current precision at its terminal residue. One can use any exact polynomial lift of that observed residue (e.g. integer coefficients in a monic basis), compute its own scalar staircase at as much precision as needed using its **known exact polynomial** coefficients, and by §37.3 all such lifts give the same exponents and phase. For adaptive stopping with unknown e, take an exact polynomial lift at observed precision K, discard it if it has a common factor over Q_p with exact H=ω_n (for integer lift this is tested by ordinary rational polynomial gcd). Otherwise compute its full staircase by increasing its internally available precision. Trust the answer if its top exponent e_K<K, or if e_K=K and r_K<N, which by §§36–37 covers every compatible lift. Otherwise increase observed precision. It terminates at worst by K=e+1. This carefully separates observed actual signed precision from freely chosen higher digits in an exact computational lift; the latter are not additional information about actual f. In the homogeneous r=N case p^e alone cannot identify the unit sign (the actual signed series fixes it, but not that truncated observation).

### 38.4 Actual ordinary and golden depth deficit is the sum of scalar-step saturation defects

For this same exact descent, let t∈pZ_p. At stage j define
   x_j=v_p(g_j(t)), y_j=v_p(H_j(t)), z_j=v_p(H_(j+1)(t)),
   m_j=min(x_j,y_j).
Use v_p(0)=∞. The two entries at each pair cannot both be infinite since the two polynomials/power series have no common Q_p root in the open disc (their quotient is finite); the initial actual g=f and H satisfy this by finite control and unit factorization. Likewise y_j,z_j cannot both be infinite at a smaller pair. At terminal step H_(L+1)=1, z_L=0, define m_(L+1)=0. At a nonterminal step m_(j+1)=min(y_j,z_j) by the swap. Because the ideals generated by g_j,H_j and p^a_j H_(j+1),H_j are equal, specialization to t yields the exact numerical identity
    m_j=min(y_j,a_j+z_j).
The unit U_j has valuation zero at t∈pZ_p, so no approximation is used. Define the integral local deficit
   Δ_j=a_j+m_(j+1)−m_j.
If y_j,z_j finite then direct substitution gives
   **Δ_j = min(a_j,max(0,a_j+z_j−y_j)), 0≤Δ_j≤a_j.**
If y_j=∞ (z_j finite), Δ_j=0; if z_j=∞ (y_j finite), Δ_j=a_j. These are the exact limiting interpretations; no ∞−∞ subtraction is used. Summing over all stages telescopes with e=Σ a_j:
   **e−min(v_p(g_0(t)),v_p(H_0(t)))=Σ_(j=0)^L Δ_j.**
In the actual golden tower at t=p, H_0(p)=u^N−1 has valuation n, f(p) has exact golden depth D by §17.1, so
   **e−min(D,n)=Σ_j Δ_j(p).**
At t=0, H_0(0)=0 and f(0) has valuation b_1, hence
   **e−b_1=Σ_j Δ_j(0).**
This explains the exact excess of the largest Smith exponent over the two arithmetic twist depths by specific steps of the same scalar Smith-and-phase descent, at arbitrary-depth and without a valuation field. Equality to either lower bound holds exactly when all corresponding defects vanish, equivalently each active step a_j>0 satisfies a_j+z_j≤y_j (using the stated infinite conventions). This is a finer decomposition of the lower bounds and top-rank equality criterion in §37.4, not a redefinition of D or b_1.

There is an additional simplification after the first step. At every j≥1 the polynomial quotient q_j in dividing g_j=H_(j−1) by H_j has mod-p polynomial T^(d_(j−1)−d_j), because both are monic distinguished and the degrees strictly differ. Thus v_p(q_j(t))≥1 for t∈pZ_p. From
   g_j(t)−q_j(t) H_j(t)=p^a_j U_j(t) H_(j+1)(t)
one gets:
- if x_j≤y_j, then x_j is finite, the right-hand valuation is x_j (strict ultrametric inequality versus q_j H_j), hence Δ_j=0;
- if x_j>y_j, then y_j finite, both left terms have valuation ≥y_j+1, so a_j+z_j≥y_j+1, and Δ_j≥1 since a_j≥1.
Thus for j≥1, the defect is positive **iff x_j>y_j**, and the total actual golden surplus e−min(D,n) is at least the number of such strict comparison stages (and also includes the initial defect). This criterion covers exact equality x_j=y_j, which gives zero deficit; it does not assume a generic absence of cancellation when x_j>y_j. The initial g=f need not be monic, so this strict rule is not claimed at j=0. In particular the scalar descent can locate all stages responsible for a golden-depth or ordinary-depth surplus rather than simply output its size. Relation §37.4 still supplies its actual normalized Fibonacci residue sign in the lower-bound-attainment branch; the phase product here determines the residue even if that bound is not attained. No WSS prime is identified and no sign is asserted for every hypothetical prime.

### 38.5 Sharp converse in abstract distinguished models, and exact limit of the scalar theorem

The numerical staircase restrictions from §38.1 are exact for general distinguished pairs, not additional hidden inequalities. Choose any N=d_0>d_1>...>d_L>0, d_(L+1)=0, integer a_0≥0 and a_j≥1 for 1≤j≤L, and any unit scalars u_0,...,u_L∈Z_p^×. If L=0 require a_0>0 for a nonzero quotient. Set H_(L+1)=1 and choose any monic distinguished H_L of degree d_L. For j=L,L−1,...,1 define backwards
   **H_(j−1)=T^(d_(j−1)−d_j) H_j + p^a_j u_j H_(j+1)**,
and set g_0=p^a_0 u_0 H_1. Every H_j is monic distinguished of degree d_j: the first term is monic highest degree and lower coefficients divisible p, except for its monic top coefficient; the added term has smaller degree and p-divisible coefficients. Ordinary division of H_(j−1) by H_j has exactly prescribed quotient T^(d_(j−1)−d_j) and remainder p^a_j u_j H_(j+1), since the latter has smaller degree. The initial g_0 has degree d_1<d_0 (or is scalar when L=0). All pairs are coprime over Q_p by descending from H_(L+1)=1 through these nonzero scalar remainder identities. Thus the prescribed a_j,d_j,u_j are exactly their preparation staircase, yielding every allowed multiset shape and either weighted residue sign by varying a scalar unit. This proves sharp algebraic realizability (and no extra admissibility constraints based on the degree/content descent itself).

Crucially the construction freely chooses H_0, not the actual fixed cyclotomic ω_n, and freely chooses g_0, not the signed golden measure. It is not a claim that every shape or sign occurs in the actual golden tower. The actual arithmetic restrictions of §§17–37 and the new specialization-deficit decomposition remain meaningful; arbitrary abstract models alone cannot decide the golden existence question. The reverse construction is a rigorous scope/obstruction test distinguishing purely algebraic staircase possibilities from fixed-family arithmetic.

**Exact controls.** Portable Node BigInt replay: 111 nonzero synthetic profiles, 78 with specialization D≥2,30 with repeated multiplier factor (9 also arbitrary repeated monic divisor),111 complete scalar Smith and weighted phase comparisons against independent exact matrix Bareiss/Smith inverse,215 exact scalar stages,2,901 verified Hensel digit preparations including precision reruns and reverse models. 111 e+1 precision completions,111 plain e-digit terminal stalls,55 nonhomogeneous arbitrary exact lifts at observed p^e precision matching entire Smith and phase. 860 scalar-step specialization defect identities at four t values (0,p,−p,2p),416 strict-comparison controls,111 ordinary and111 golden-specialization telescoping comparisons,332 positive total-deficit controls. 24 sharp reverse-construction models with chains up to six stages,84 prescribed degree/content stages and84 prescribed residue unit checks, complete Smith and weighted sign independently checked. Separately eight actual fixed signed measure D0 nonexceptional panels,344 exact Teich cylinder cells and actual normalized Fibonacci residue/unit scalar termination; no actual D≥1 example. All PASS. No native or WSS-prime-existence claim.

**Independent audit.** Full mathematical proof and exact replay PASS. See [experiments #4130](https://github.com/the-omega-institute/trureturing-experiments/pull/4130). Actual fixed signed D0 panels are separate from nonzero, repeated and abstract reverse models; no WSS prime, external application or kernel Lean claim.

## 39. Primitive tame content ideals, exact row support and global restrictions on the actual signed Smith staircase

**Repository-first and scope.** Actual protected source-theories/dev 768cbe1b4f5b871c254a99a098ffca25afb9764d, this volume blob 7d89ea8e8d2f35a310ac276657908209bd50ab09 contains merged §§17–19 literal signed Teich coefficients and actual monogenic tower, §§24–25 primitive *wild frequency* energy and norm bounds, §§36–38 weighted phase and scalar Smith staircase. Actual native dev 9f935ce707baa16b1e2e0c1f7ef07144c3e6414c still has Problems/wall-sun-sun-golden-unit-lift.md blob 42988bfe969dacdca1dc15320efcb065ceb22c1f; organization searches for GoldenAnalyticMoment primitive tame content, WSS tame coefficient content histogram and GoldenMonogenicTower half orbit support found no duplicate. Native suppliers GoldenAnalyticMoment (signed_weight_block, weight_full_distribution) blob 40ca02dbfbbbb94d4f31b105acfa91a4f6ae9eb8, GoldenMonogenicTower (cyclotomic_rank) blob 72a4392971c90b7405ecc3e2765083b12eabf2f1, original GoldenRayFiltration blob c9cb00421ce09b09229ef592687a50d33a84fa1d and ExceptionalDeepHistogram blob 75c8a20856ea612ea1faa9e4bad1754dbe797356 were inspected on protected dev 50502f00186b1ec13de56e26f2aa45e87f70319b. We use actual §18 finite control (not arbitrary signed arrays) to ensure nonzero primitive tame rows. Classical background: Ferrero–Washington, *The Iwasawa invariant μ_p vanishes for abelian number fields*, Ann. Math. 109 (1979), 377–395, [original](https://annals.math.princeton.edu/1979/190-2/p05); Sharifi [Iwasawa Theory Ch.5](https://math.ucla.edu/~sharifi/notes/iwasawa-ch05.html), Dirichlet character interpolation; J. L. Massey, D. J. Costello, J. Justesen, *Polynomial weights and code constructions*, IEEE Trans. Inf. Theory 19 (1973), [original](https://www.isiweb.ee.ethz.ch/archive/massey_pub/pdf/BI419.pdf), classical polynomial coefficient weight-retaining theorem, plus Lucas' classical digit binomial identity. The support inequality is proved below for the precise algebraic form needed, not claimed new in general. The new project contribution is a **single-level primitive tame content ideal**, all simultaneous local contents and analytic degree thresholds, exact row cancellation and energy/support certificates constraining the actual initial Smith step and all primitive tame coefficient branches. This is different from §25's primitive wild Fourier evaluation at a resonant tower step. Pure number theory; no external application or WSS-prime existence claim. Only the j=1 branch has the actual monogenic ideal-class identification proved in §19; other primitive branches are signed multiplier and analytic series comparisons, not asserted monogenic class groups.

### 39.1 Actual half-orbit polynomials and nonzero residue condition

Let p odd ≠5, q=p−1, h=q/2, d=φ(q), n≥1, N=p^(n−1), M=p^n, u=1+p. Choose τ primitive Teichmüller root of order q in Z_p with designated primitive residue. In K_0=Q(μ_q) identify τ with its corresponding algebraic root (embedded in Q_p). Index literal §18.2 cell weights by
   b_(a,t)=[τ^t u^(−a)]_M,  0≤a<N, 0≤t<q,
   w_(a,t)=w_(M mod5)(b_(a,t) mod5) ∈ {−1,0,1}.
The sign in u^(−a) makes a the exponent of Y in the actual ordinary characteristic coefficient, not the analytic shifted coordinate. The antipodal §17 reflection gives w_(a,t+h)=−w_(a,t). Define integer half-orbit polynomials
   **R_a(X)=Σ_(0≤t<h) w_(a,t)X^t, deg<h**.
For each primitive tame j∈(Z/q)^× (necessarily odd), put τ_j=τ^(−j) and
   C_(a,j)=Σ_(t<q) w_(a,t)τ^(−jt)=2R_a(τ_j),
   F_(n,j)(Y)=Σ_(a<N) C_(a,j)Y^a.
This is an exact algebraic equality, including factor two. In j=1 it is exactly the actual f image in §18.2, not an approximation. By actual finite A_1 control §18, f(0)≠0; projection Y↦1 gives Σ_a 2R_a(τ_1)=f(0)≠0 in the designated p-adic embedding. Thus at least one row satisfies R_a(τ_1)≠0 **as an algebraic integer**. The same row is nonzero at every primitive conjugate (there is only one irreducible Φ_q over Q). More generally a row is algebraically zero at all primitive evaluations iff Φ_q divides R_a in Z[X] (ordinary monic division), and is otherwise nonzero at every primitive evaluation. The latter criterion is necessary: deg R_a<h may exceed φ(q), so a nonzero coefficient row is not by itself proof of a nonzero primitive value. Let S_n (denoted S when n fixed) be the number of rows with this nonzero algebraic primitive value. We proved S≥1 from the actual finite control, and omit all zero rows when taking a norm.

The primitive j signed series actually arises from the same §17 integral on replacing χ_5 by even Dirichlet character χ_5 ω^(1−j): the tame regularization factor remains exactly 2 (its p-coordinate is 1), and the extra Teich unit ω^(1−j) changes the characteristic coordinate integrand ω^(−1) into ω^(−j). Thus F_(n,j) is the ordinary reduction of the corresponding integral characteristic series f_j(T), with T=Y−1, f_1=f. The same classical Ferrero–Washington μ=0 theorem gives finite distinguished degree λ_j for each even nontrivial character (χ_5 prevents triviality). No full tame class presentation is assumed for j≠1. The nonzero f_j(0) also follows from algebraic conjugacy of f_1(0) in the finite tame sum, independently of the μ theorem.

Define the first multiplier content
   **a_(n,j)=min_a v_p(R_a(τ_j))** (v_p(0)=∞),
finite nonnegative by the nonzero-row observation; factor two is a p-adic unit. This is the initial scalar preparation content of F_(n,j) in Z_p[Y]/(Y^N−1) since the basis change T=Y−1 is integral unimodular. In j=1 it is exactly the smallest Smith exponent including zeros of the actual N-rank presentation, hence the content of §38 step zero. For other j it is a property of the signed multiplier, not an actual class-group invariant.

### 39.2 Simultaneous content and analytic degree threshold via tame polynomial divisors

The cyclotomic polynomial Φ_q is split with distinct roots modulo p, since q=p−1 and all primitive roots of order q lie in F_p^×. Its roots have unique Teich lifts τ_j in Z_p; pairwise differences are units. For each k≥1, define the largest monic split divisor
   **G_(n,k)(X)=∏_(j: a_(n,j)≥k) (X−τ_j) mod p^k.**
This is equivalently the unique largest monic divisor of Φ_q over (Z/p^k)[X] that divides every R_a. Indeed every monic divisor lifts the corresponding distinct-root factor mod p by Hensel uniqueness, so is a product of a subset of these linear factors. A polynomial vanishes modulo p^k at each chosen root iff divisible by their product, by ordinary monic division and CRT (pairwise differences units). This proves the exact characterization including k>1, with no field gcd implicitly performed over a nonfield. In particular
   deg G_(n,k)=#{j:a_(n,j)≥k},   **A_tot:=Σ_j a_(n,j)=Σ_(k≥1) deg G_(n,k)**.
Here A_tot is the scalar sum of primitive contents at the designated level (not a class group). The total is finite. The divisor subsets are nested as k increases. The exact signed refinement §17 and the multiplicative coordinates imply R_(coarse a)=Σ_(fine a':a'≡a mod N_coarse) R_(fine a'), where N_coarse=p^(n−1) and N_fine=p^n for levels n and n+1 as integer polynomials (sort literal p sibling lifts with the same tame exponent); so a_(n+1,j)≤a_(n,j), and G_(n+1,k) divides G_(n,k). This is an exact simultaneous tame content filtration across ordinary levels.

For the analytic degree histogram, define finite moment polynomials
   M_(n,i)(X)=Σ_(a<N) binom(a,i) R_a(X), 0≤i<N.
Then F_(n,j)(1+T) has i-th coefficient 2 M_(n,i)(τ_j), and in characteristic p the ordinary divisor is T^N. Therefore for every 0≤r≤N the monic field gcd
   **H_(n,r)=gcd_(F_p[X])(Φ_q, M_(n,0),...,M_(n,r−1))**
(with H_(n,0)=Φ_q) has degree exactly #{j:λ_j≥r}, using μ=0 to interpret the least nonzero infinite coefficient; the finite relation itself only concerns the first r coefficients. In particular H_(n,N)=G_(n,1) mod p. Degree differences give the exact histogram of λ_j below N. For j=1 this means its true actual λ and its level truncation, while the other branches remain analytic comparisons as stated. This is a finite polynomial procedure for all primitive tame threshold counts at once, not a numerical search over primes. At fixed n and j with positive content, divide the coefficients by p^a_(n,j); their least nonzero T coefficient mod p gives the exact first descending degree d_(n,j)<N of §38. In j=1 this is the first actual Smith staircase drop.

### 39.3 Uniform simultaneous content bound by literal primitive row norm and energy

Fix a row R_a with nonzero algebraic primitive value (existing by §39.1). Let s_a count its nonzero coefficients, 1≤s_a≤h. The absolute algebraic norm Norm_(K0/Q)(R_a(τ)) is a nonzero ordinary integer. Since p splits in K0 and the p-adic embeddings above p are exactly τ↦τ_j, its p-valuation is Σ_j v_p(R_a(τ_j))≥A_tot. Thus p^A_tot divides its absolute norm. Every complex primitive conjugate has absolute value≤s_a; hence p^A_tot≤s_a^d<p^d. This already excludes simultaneous divisibility at all primitive tame roots at any ordinary level.

A sharper bound uses exact odd-frequency orthogonality on the half-row. In the complex embedding, for t,s∈[0,h) the sum Σ_(j odd mod q) τ^(j(t−s)) equals h if t=s and zero otherwise, by a finite geometric sum over j=1+2k. Thus
   Σ_(j odd mod q) |R_a(τ^j)|²=h s_a.
All primitive exponents are odd; AMGM on the d nonzero primitive absolute squares implies
   **p^(2A_tot) d^d ≤ (h s_a)^d ≤ h^(2d).**
The elementary bound φ(q)^2≥q/2 follows multiplicatively over prime powers: φ(ℓ^b)^2/ℓ^b=ℓ^(b−2)(ℓ−1)^2≥1 except ℓ=2,b=1 giving 1/2. Consequently h^4/d² ≤ q^3/8 < p³, so squaring the preceding inequality yields the strict integer conclusion
   **4 A_tot < 3d**.
If h²<pd (a directly checkable arithmetic condition), then the same unsquared inequality gives
   **2 A_tot < d**.
In particular the sharper bound holds for q a power of two because d=h and h<p. These are arithmetic inequalities for all allowed p and every ordinary level with the actual finite-control nonzero row, not an unconditional solution of the WSS problem. They sharpen the trivial A_tot<d and bound the actual golden minimum Smith exponent a_(n,1)≤A_tot, uniformly in n. The exact inequality with s_a can be stronger for a sparse nonzero row, and depends only on an integer count, without approximating norms. For any target integer k, at most floor(A_tot/k) primitive branches can have initial content≥k, giving an immediate exact obstruction on the gcd degree from §39.2.

Define the full **single-level primitive tame energy**, no wild transform:
   E_n=Σ_(a<N,j primitive)|C_(a,j)|².
For each divisor l|q let V_l(M) be the exact orbit energy of §25 (squared sums of signed weights over the subgroup of order l, at this one level). Finite tame Fourier orthogonality restricted to exponents divisible by l gives Σ_(a,j:l|j)|C_(a,j)|²=(q/l)V_l(M), as in §25's two-dimensional derivation but without wild transform. Möbius inclusion-exclusion yields
   **E_n=Σ_(l|q) μ(l)(q/l)V_l(M), 0<E_n≤q W(M)**,
where W(M)=T(M)−T(M/p) is the exact number of nonzero signed unit cells and T residues are the literal §25 formula. Even l give zero because their subgroup contains antipodal pairs, and E_n>0 by §39.1. This is exact integral tame energy, not the previous primitive wild frequency energy S_prim.

For each nonzero algebraic row, the norm lower bound and AMGM give Σ_j |C_(a,j)|²≥4d p^(2A_tot/d). Sum over all S nonzero rows (the others contribute exactly zero), then raise to d to obtain the all-integer certificate
   **p^(2A_tot) (4d S)^d ≤ E_n^d ≤ (q W(M))^d.**
Here S is literal number of nonzero primitive algebraic rows, obtainable by reducing R_a modulo Φ_q. In particular this combines simultaneous content with row support, and can constrain the actual scalar staircase initial degree by the next theorem. It uses the actual nonzero algebraic row condition, not the false claim that every nonzero signed row survives the primitive projection.

### 39.4 Exact support lower bound from the initial Smith staircase degree

The following classical coefficient-weight property is recalled in its needed exact form (Massey–Costello–Justesen). If 0≠P(Y)∈F_p[Y] has degree<N=p^k and order m=v_(Y−1)(P) with 0≤m<N, write m=Σ_(i=0)^(k−1) m_i p^i. Then
   **wt(P)≥∏_i(m_i+1)**,
where wt is the number of nonzero ordinary Y coefficients. The bound is attained by P=(Y−1)^m because (Y−1)^m=∏_i(Y^(p^i)−1)^m_i, the exponents have unique base-p digits, and every binomial coefficient in the i-th factor is nonzero mod p. For k=0, N=1, the bound is 1 by empty product.

For the lower bound induct on k. Set H=p^(k−1), m=aH+b (0≤a<p, 0≤b<H). Write P=Σ_(i=0)^(p−1) Y^(iH) P_i(Y), deg P_i<H. Expand Y^(iH)=[1+(Y−1)^H]^i in characteristic p and put Q_j=Σ_(i≥j) binom(i,j)P_i. Thus P=Σ_j (Y−1)^(jH) Q_j(Y). Each Q_j has degree<H, so its expansion in (Y−1) has distinct degree interval from every other block. Exact order m=aH+b means Q_j=0 for j<a and Q_a has order b. For any ordinary coefficient index l where [Y^l]Q_a≠0, the vector v_i=[Y^l]P_i has vanishing binomial moments Σ_i binom(i,j)v_i=0 for j<a. If its nonzero support size were t≤a, the first t such equalities form an invertible t×t system on the t distinct indices i mod p: polynomials binom(i,j) have degrees j and nonzero leading coefficients 1/j! for j<t≤p, so their evaluation determinant is Vandermonde times nonzero scalar. Thus all v_i would vanish, contradiction. Every such column l contributes at least a+1 nonzero coefficients of P. By induction wt(P)≥(a+1)wt(Q_a)≥(a+1)∏ lower digits(b_i+1), proving the exact order-dependent bound including all equality cases of m. Only this polynomial fact is used, no coding application.

Apply it for each primitive branch to the nonzero polynomial ̅F_(n,j)(Y)= reduction of p^(−a_(n,j)) F_(n,j)(Y) modulo p (all coefficients integral). Division by p^a cannot create a nonzero coefficient at an algebraically zero row, and reduction mod p can only delete further nonzero entries. Hence its support ≤S. Its exact (Y−1)-order is d_(n,j), the initial normalized scalar staircase degree in §39.2. If d_(n,j)=Σ_i m_(j,i)p^i, define
   B_n=max_(j primitive) ∏_i(m_(j,i)+1).
Then
   **S≥B_n; p^(2A_tot)(4d B_n)^d≤E_n^d≤(q W(M))^d.**
In particular one can use just the actual golden first degree d_(n,1) for a valid lower support bound, including when a_(n,1)>0 (λ≥N) and when a_(n,1)=0 (d_(n,1)=λ<N). This is a strict exact support/energy obstruction for candidate contents and initial Smith staircase degree on the actual signed coefficient family. It is sharper than the mere statement some algebraic row is nonzero. It does not assert that every abstract support-saturating polynomial is realizable by the actual sign table.

### 39.5 Exact primitive cancellation for one odd-prime tame factors

For q a power of two, all odd exponents are primitive; the half-row powers form the degree-h cyclotomic basis (Φ_q=X^h+1). Therefore R_a has nonzero primitive value iff at least one of its coefficients is nonzero, and primitive R_a energy exactly h s_a. In particular S≥ceil(W(M)/q) since each nonzero row has at most q nonzero full signed cells, with the zero rows having none. This supplies a second exact support lower bound in that family.

More generally suppose q=2^v ℓ^b with v,b≥1 and ℓ odd prime. Put c=2^(v−1)ℓ^(b−1), so h=cℓ and d=c(ℓ−1). The elementary cyclotomic identity is
   Φ_q(X)=Σ_(i=0)^(ℓ−1)(−1)^i X^(ic).
Because deg R_a<h, divisibility by Φ_q is equivalent to R_a=Φ_q Q with deg Q<c; monicity of Φ_q makes Q integral. Thus a row has zero primitive value **iff each length-ℓ chain of its coefficients at t=r+ic, 0≤r<c, has the exact alternating pattern w_(a,r+ic)=(−1)^i q_r** with q_r∈{−1,0,1}. This covers nonzero signed rows that disappear at every primitive evaluation, an essential distinction from the power-of-two case or a generic sparsity assumption.

There is a direct energy and support certificate for the same cancellation. Of the odd tame Fourier exponents, those not primitive are exactly the odd multiples of ℓ. For j=ℓ k odd k, τ^(j i c)=(-1)^i. Orthogonality on the remaining c odd k modulo 2c yields the primitive R_a energy
   **h s_a − c Σ_(r<c) (Σ_(i<ℓ) (−1)^i w_(a,r+ic))²
      = c Σ_(r<c) Σ_(i<i'<ℓ)(x_i−x_i')², x_i=(−1)^i w_(a,r+ic).**
The last equality is the elementary ℓ-point variance identity, since s_a=Σ x_i². It is nonnegative exactly, and vanishes iff every chain is constant in x_i, giving the cancellation pattern above without evaluating a single root. Summing over rows and multiplying by four gives the actual full primitive tame energy E_n. Moreover for each chain x_i∈{−1,0,1}, ℓΣ x_i²−(Σ x_i)²≤ℓ²−1: if all ℓ entries nonzero then their sum is odd (absolute≥1), otherwise Σ x_i²≤ℓ−1. Thus each active row contributes at most 4 c²(ℓ²−1) to E_n, giving the precise further support guarantee S≥ceil(E_n/[4 c²(ℓ²−1)]). The exact chain criterion itself counts S, including when some signed rows vanish. No such one-prime cancellation classification is asserted for q with multiple distinct odd prime factors; in that general case monic Φ_q reduction, exact Möbius energy and the weight inequality remain valid.

These results use the actual signed measure and existing finite control to constrain the actual golden scalar staircase and simultaneous primitive tame content family. They neither infer a prime with D>0 nor settle WSS prime existence; the other tame entries remain signed analytic multiplier data.

**Exact controls.** Portable Node BigInt replay: 18 fixed small-prime actual signed panels (p=3,7,11,13,17,19,23,31; levels 1–2 and selected level 3), 2,792 literal signed cells, 190 rows (167 nonzero primitive,23 zero primitive, including one **nonzero signed row with zero primitive value**),167 exact algebraic norm determinants,945 split local valuations,2 positive primitive content entries (not an actual golden WSS example),20 exact split content-layer divisors with192 row divisibility checks,82 literal coarse refinements,190 field moment gcd degree histograms,89 normalized branch support orders,190 exact primitive row energy calculations and18 orbit/aggregate integer support inequalities,127 one-odd-prime row chain classifications (14 zero),31 power-of-two row identities,18 uniform and18 sharpened content bounds,18 fixed nonexceptional golden Fibonacci normalized residues. Pure finite polynomial support check independently exhausts 23,087 nonzero coefficient polynomials over F_2,F_3,F_5 at fixed prime-power lengths, plus25 sharp monomial equality controls. All PASS. These fixed actual panels are D0 for the golden j=1 branch; other primitive entries are comparison multiplier/analytic data only. No WSS prime or security application or kernel-checked Lean claim.

**Independent audit.** Full mathematical proof and exact replay PASS. See [experiments #4135](https://github.com/the-omega-institute/trureturing-experiments/pull/4135). Actual fixed golden panels D0; other primitive contents analytic comparison data only. No WSS prime, external application or kernel Lean claim.

## 40. Adjacent signed-cylinder conductor, exact first Smith transition and a uniform primitive class-jump ceiling

**Repository-first and scope.** Actual protected source-theories/dev eeffad26a02f878e2b7a358d3f883cf316c37346, this volume blob f565034fd5f0c9efd1ec684de4aad9f8fd549d99 includes merged §39 primitive tame content and support, §38 scalar Smith staircase, §29 integral cyclotomic gluing (full Smith formula conditional on previous homogeneity), §30 general Smith gluing, and §§17–25 literal signed measure/finite control/primitive wild norm energy. Actual trureturing/dev 9f935ce707baa16b1e2e0c1f7ef07144c3e6414c, Problems/wall-sun-sun-golden-unit-lift.md blob 42988bfe969dacdca1dc15320efcb065ceb22c1f; native GoldenAnalyticMoment blob 40ca02dbfbbbb94d4f31b105acfa91a4f6ae9eb8 and GoldenMonogenicTower blob 72a4392971c90b7405ecc3e2765083b12eabf2f1 previously inspected. Books/dev 093c9813876559f1751de7f4a753da563ef9007b, books/example-primer/en/ch02-lucas.md blob e4f61e257a32e430fdd2d5f33c9e4005daf77ea5, exact symbolic Fibonacci/φ arithmetic. The RH repository main 2692ad46c708b7f4e23f322c3d2f14d8d01e9a90 README blob f752bd2ee55cd6e4a992dc2ab3d85a4584656cef concerns the archived complex-zero formalization and its imports, not a supplier of these p-adic signed content identities; no RH implication is used. Organization searches for WSS primitive conductor floor signed difference, GoldenAnalyticMoment sibling mismatch staircase, GoldenMonogenicTower half orbit difference norm found no duplicate exact theorem (one other Golden cubic continuation hit). Classical inputs are finite cyclic coefficient projection, cyclotomic Eisenstein power basis, elementary monic polynomial division, CRT, and the polynomial coefficient-weight theorem credited in §39 (Massey–Costello–Justesen, 1973, [original](https://www.isiweb.ee.ethz.ch/archive/massey_pub/pdf/BI419.pdf)); ordinary local Eisenstein integer basis as in Sutherland [MIT 18.785 Lecture 11](https://math.mit.edu/classes/18.785/2016fa/LectureNotes11.pdf). The new project contribution is the exact adjacent first scalar-step classification including the entire mismatched normalized residue, a uniform primitive conductor ceiling from actual half-row differences, and combined signed support constraints without assuming depth-one resonance. Pure arithmetic only; no WSS-prime existence, no new native Lean claim, no assertion that other primitive tame signed series give monogenic class components.

### 40.1 Adjacent level signed difference coordinates and exact first scalar-step transition

Fix p odd ≠5, q=p−1, h=q/2, d=φ(q), a coarse level n≥1 with N=p^(n−1), fine level n+1 of size pN and upper cyclotomic degree H=(p−1)N. Use the exact actual half-orbit integer polynomials R_a^(n) and R_(a+iN)^(n+1) from §39, where 0≤a<N,0≤i<p. The signed distribution refinement gives the literal polynomial relation
   R_a^(n)=Σ_(i=0)^(p−1) R_(a+iN)^(n+1).
Fix primitive tame j∈(Z/q)^×, τ_j=τ^(−j) as before. Write c_(a,i)=2 R_(a+iN)^(n+1)(τ_j), c_a=2 R_a^(n)(τ_j)=Σ_i c_(a,i), and form difference coefficients
   D_(a,i)=c_(a,i)−c_(a,p−1), 0≤i<p−1.
Then the full fine multiplier F(Y)=Σ_(a,i) c_(a,i)Y^(a+iN) has coarse projection F_L(Y)=Σ_a c_aY^a in S_L=Z_p[Y]/(Y^N−1). Its primitive cyclotomic projection at a primitive pN-th root ζ is
   E_j=F(ζ)=Σ_(a,i<p−1) D_(a,i) ζ^(a+iN),
since Q(Y)=Φ_(pN)(Y)=Σ_(i=0)^(p−1)Y^(iN) is zero at ζ. The difference polynomial of degree <H is the unique upper representative, in the integral Y-power basis (equivalently the monic T=Y−1 basis). The actual j=1 E_1=f(ζ−1) is nonzero by actual finite class control at level n+1 (§18 finite quotient, §19 monogenic multiplier; no cyclotomic root may annihilate f). All primitive tame analogues E_j are algebraic conjugates of E_1 in Q(μ_q,μ_(pN)), hence nonzero. Likewise coarse f_j multiplier nonzero via f(0) as in §39. This nonvanishing is an explicit prerequisite for all minima below.

Put α=ζ−1, O=Z_p[α] the cyclotomic DVR, v_α=H v_p. Define
   a_j=min_a v_p(c_a),   b_j=min_(a,i) v_p(c_(a,i)),
   δ_j=min_(a,i<p−1) v_p(D_(a,i)),   m_j=v_α(E_j).
The first two are exactly the initial scalar staircase contents for the coarse/fine signed multipliers, actual class exponents including zero for j=1. The third is the upper coefficient content, finite because E_j≠0. Change of Y/T basis is integral unimodular; in the upper T-power basis the first nonzero coefficient of E_j/p^δ_j mod p at index u_j<H gives
   **m_j=H δ_j+u_j, 0≤u_j<H, δ_j=⌊m_j/H⌋**.
This is exact integral-basis valuation: distinct fractional powers have distinct grade residues modulo H. The same δ_j equals the minimum over all sibling pair differences (differences to the last sibling generate every pair difference by subtraction, and are a subset). If a finer projection has repeated factors no change in this scalar statement is needed; only the upper cyclotomic polynomial itself is Eisenstein.

Let k_j=min(a_j,δ_j). The elementary signed coefficient relation
   **p c_(a,p−1)=c_a−Σ_(i<p−1)D_(a,i)**
shows every fine coefficient is divisible by p^(max(0,k_j−1)), while b_j≤k_j by coarse sums and differences. Define the common residual discrepancy polynomial, using the cyclic Y basis of length N,
   Z_j(Y)=Σ_(a<N) [ (c_a−Σ_i D_(a,i))/p^k_j mod p ] Y^a ∈ F_p[Y]/(Y^N−1).
Equivalently this is the difference of the divided lower and upper representatives, mapped to the common ring F_p[T]/T^N (Y^N=1 there). This is exactly the gluing comparison of §29 but applied to the *actual multiplier's first normalized residue* at arbitrary previous Smith shape. If k_j=0, Z_j=0 automatically by the displayed p times identity. For general k_j:
   **b_j=k_j iff Z_j=0; b_j=k_j−1 iff Z_j≠0.**
Indeed if Z=0 each last coefficient divisible by p^k and so are all other siblings because the D_i are divisible by p^k; if Z≠0 some last coefficient has precise valuation k−1. The latter is possible only for k≥1. This is a complete content transition requiring only the coarse coefficients and upper reduced differences, not a previous homogeneous class hypothesis.

In the incompatible case Z≠0 the formula is stronger than the minimum: at precision p^b, every fine sibling lies in the same normalized residue class, namely the corresponding coefficient of Z, because D_i divisible by p^k=p^(b+1). Thus the entire fine normalized residual polynomial in F_p[Y]/(Y^(pN)−1) is
   **overline(F/p^b)= (Σ_(i=0)^(p−1)Y^(iN)) Z_j(Y)=T^H Z_j(1+T).**
The last identity follows because Q(Y) mod p=(Y−1)^H. Here and below Z is the representative of degree<N in Y, then degree<N in T; no ambiguity about the cyclic quotient. Let d_(fine,j)<pN be the first prepared degree of F/p^b (§38.1), let ℓ_(fine,j)∈F_p^× be its first nonzero T coefficient. In this mismatch case
   **d_(fine,j)=H+ord_T Z_j(1+T), ℓ_(fine,j)=leading T coefficient of Z_j(1+T)**,
and the number of its nonzero normalized ordinary Y coefficients is **exactly p times wt_Y(Z_j)**. The sign of the discrepancy is lower minus upper as written; reversing it would change the initial residue unit. This exact whole-residue and sibling replication statement also follows by integral polynomial division F/p^b=Q B+p V where V is the integral upper representative of E/p^k; reducing lower Q=p gives B mod p=Z. It does not require any weighted approximation.

If Z=0, b=k and at least one of a,δ equals k. The compatible cases give a complete readout:
- If a=k, the divided coarse residue is nonzero and the divided upper residue agrees in F_p[T]/T^N. Its grade is therefore u_j=d_(coarse,j)<N and δ=k. Since the fine normalized polynomial projects to this coarse residue, d_(fine,j)=d_(coarse,j) and its leading coefficient the same. Also m_j=bH+d_(fine,j).
- If a>k, then δ=k and compatibility requires divided upper T-order u_j≥N. Its upper mod-p residue is nonzero and u_j<H, so d_(fine,j)=u_j∈[N,H) with the same leading coefficient; m_j=bH+d_(fine,j).

These exhaust compatibility. In the incompatible case if a>k, then δ=k and divided lower residue is zero, Z is minus divided upper residue, so u_j=ord_T Z<N, giving m_j=bH+d_(fine,j) exactly also in this subcase. If a=k and δ>k, or δ=k with u_j≥N, the upper common residue is zero, Z equals the divided coarse residue, and d_(fine,j)=H+d_(coarse,j). Otherwise (a=k=δ and u_j<N) Z is their actual difference in C and its order must be computed; equality of the leading residues alone does not suffice. This distinguishes every first-step branch, including the possibility of deeper common-residue cancellation.

In particular at every adjacent level:
   **a_j≥b_j, δ_j≥b_j; δ_j≥b_j+1 iff Z≠0 iff d_(fine,j)≥H;**
   **a_j>b_j iff d_(fine,j)≥N.**
The last identity follows either by compatible cases/mismatch above or by direct projection T^N in characteristic p. If the coarse content drops by at least two, a_j>b_j+1≥k_j, so the compatible case has d_fine<H, or the mismatch case has upper residual u_j<N. In both cases m_j=b_j H+d_fine and the sharp restriction is
   **m_j=b_j H+d_(fine,j)<(b_j+1)H+N**.
A large primitive upper grade at least (b_j+1)H+N thus permits at most one unit of coarse content drop (it must be a mismatch if δ>b). No complete finite Smith vector is asserted to follow solely from the first step. The result supplies the exact first a_j/d_j/leading unit data to §38 and its residual coefficient vector when the mismatch occurs, complementing the earlier full Smith gluing formulas.

**Precision and actual input.** The coarse coefficients and the upper reduced differences modulo p^(k_j+1) suffice: their minimum k is visible, Z computable after division, and in compatible cases the normalized lower or upper residue determines the leading degree/unit. This observed component precision is sharp in general when k≥1. For example in a fixed synthetic fine cyclic ring, F=p^k and F'=p^(k−1)Q+p^(k+1) have the same zero component observations mod p^k and both have k_j=k (coarse lower content k; upper content k or k+1 respectively), yet the first is compatible with b=k and the second mismatched with b=k−1. Both are nonsingular at all current roots since their upper and lower values are nonzero constants. This is only a synthetic precision-boundary example, not an actual golden multiplier. Direct observation of fine coefficients mod p^(b+1) always determines its first-step content/order/unit, as in ordinary preparation. The possible extra digit in the separated component representation comes from the precise division by p in the sibling sum/difference reconstruction, not a loss of information in the actual full signed coefficients.

### 40.2 Uniform primitive conductor bound from surviving differences (all ordinary levels)

Use the same actual row differences
   Q_(a,i,i')(X)=R_(a+iN)^(n+1)(X)−R_(a+i'N)^(n+1)(X), 0≤i<i'<p.
Their integer half-row coefficients belong to {−2,−1,0,1,2}, and they need not themselves survive primitive algebraic projection. Since E_1≠0, some difference to the last sibling is nonzero in Q(μ_q) under τ_1, otherwise all upper coefficients D_(a,i) vanish and E_1=0. This implies that very algebraic difference is nonzero at every primitive tame conjugate (individual other differences may vanish by Φ_q divisibility). In particular the primitive pair-difference support count S_diff below is strictly positive. This uses the existing finite control at the actual fine level; it is not an assumption that every nonzero signed difference survives.

For each algebraically surviving difference Q, its absolute norm in Q(μ_q) is a nonzero integer. Every primitive p-adic local grade is at least δ_j by the common sibling-difference minimum (2 is a p-adic unit), so if Δ_tot=Σ_j δ_j then p^Δ_tot divides that norm. At every complex primitive embedding |Q(τ_j)|≤Σ_t |[X^t]Q|≤2h=q=p−1. Thus
   **p^Δ_tot≤q^d<p^d, so Σ_j⌊m_j/H⌋=Δ_tot<d.**
This is a uniform actual primitive conductor restriction independent of the wild level n, stronger than a bound growing linearly with n. It directly uses the bounded signed half-row difference coefficients, not a synthetic arbitrary p-adic multiplier or a numerical prime test. Consequences (each exact integer):
   **m_j≤dH−1 for every primitive j; M_tot:=Σ_j m_j≤(2d−1)H−d.**
Indeed each δ_j≤d−1 and u_j≤H−1, and their simultaneous sum has Δ_tot≤d−1. The actual golden primitive class increment at the fine level is m_1=b_(n+1)−b_n in the *class length* notation of §18 (here distinct from our content b_j), because the characteristic determinant factors over the lower and primitive upper roots and f differs from its monic factor by a unit. Thus the inequality m_1<φ(p−1)H bounds actual golden primitive increment at every level, without depth-one assumptions. In the conditional depth-one resonant branch H=λ it says m<φ(p−1)λ, so every actual high-jump alternative requiring m≥rλ for r≥φ(p−1) is impossible. This narrows the sufficient large-jump thresholds of §23; we do not infer noncontainment of a particular cyclotomic subfield merely from falling below its sufficient threshold. Nor does it exclude WSS primes.

Since δ_j≥b_j and the mismatch requires δ_j≥b_j+1, the simultaneous count of mismatched first-step transitions in this actual fine layer is at most Δ_tot−Σ_j b_j≤d−1−Σ_j b_j. In particular at least one primitive branch has δ_j=0 (hence m_j<H and no mismatch), and high common content plus mismatches cannot occur simultaneously in too many primitive branches. Only j=1 has actual monogenic ideal-class Smith exponents; these bounds on the others concern genuine signed analytic multiplier content and primitive evaluation, as in §39.

### 40.3 Exact adjacent primitive energy and support test for the conductor floors

Let E_n,E_(n+1) denote the single-level primitive tame energies of §39, summing |C_(a,j)|² over rows and primitive tame j. For every coarse row and primitive tame j, the elementary variance identity gives
   p Σ_i |c_(a,i)|²−|Σ_i c_(a,i)|² = Σ_(i<i') |c_(a,i)−c_(a,i')|².
Using literal signed refinement, sum to obtain the exact nonnegative primitive pair-difference energy
   **E_diff=p E_(n+1)−E_n=Σ_(a,i<i',j primitive) |2 Q_(a,i,i')(τ_j)|².**
It is strictly positive because some difference survives algebraically. This is also the prior §25 primitive wild energy divided by N: that orthogonality formula subtracts the imprimitive wild transforms and multiplies the row variance by N. The identity is valid at any level by the same finite Fourier calculation, not only the resonant branch. Norm lower bound for each algebraically surviving difference and AMGM over its primitive conjugates, as in §39, now give the new exact aggregate conductor certificate
   **p^(2Δ_tot) (4d S_diff)^d ≤ E_diff^d**,
where S_diff is number of pair rows Q with nonzero primitive algebraic value. No norm is taken of a zero row. S_diff is computable by exact monic Φ_q reduction of the literal half-polynomial differences, and E_diff by adjacent §39 orbit energies or directly by the sums above.

A stronger lower support guarantee comes from the exact upper normalized degree u_j of §40.1. The reduced upper difference polynomial Σ_(a,i<p−1) D_(a,i)Y^(a+iN), after dividing by p^δ_j and reducing mod p, is nonzero with exact (Y−1)-order u_j<H. Pad its coefficient vector with zeros to length pN, a power of p. The §39 polynomial weight theorem gives at least ∏(base-p digits of u_j plus one) nonzero coefficients. Every such coefficient corresponds to a last-sibling difference polynomial of nonzero algebraic value, necessarily counted in S_diff; dividing by p-power and reducing cannot create support outside original algebraic nonzero rows. Thus
   B_diff = max_(j primitive) ∏_digits(u_j)(digit+1),
   **S_diff≥B_diff, p^(2Δ_tot)(4d B_diff)^d≤E_diff^d.**
Together with the uniform Δ_tot<d and exact transition classification, this is a pure arithmetic obstruction for candidate adjacent primitive conductor and Smith staircase patterns from the actual bounded sign table. It is different from §39's individual-level content/support certificate and does not rely on root geometry at resonance.

Finally at every adjacent layer the normalized fine degree remains equal to the previous first degree (and the leading residue the same) whenever a_j=b_j, while at a strict content drop it jumps into [N,pN). Since the integer content is nonincreasing and eventually zero by μ=0, each primitive analytic branch has finitely many strict content drops, at most its initial a_(1,j); the simultaneous number of such branch-transitions is at most Σ_j a_(1,j), bounded by §39. Once a_(n,j)=0, subsequent initial T-orders equal λ_j<N and subsequent primitive grades equal λ_j exactly by §40.1. This is an exact stabilization statement for the signed character conductors, with onset at first zero content (and from next layer for upper primitive evaluations), not a claim that a content plateau cannot be arbitrarily long. Higher class exponents still use the complete Smith recursion. No actual WSS-exception example or RH-to-WSS inference is made.

**Exact controls.** Portable Node BigInt replay: 1,404 synthetic adjacent signed-coefficient transitions with 66 compatible plateaus,408 compatible strict drops and930 mismatches,384 coarse drops of at least two,930 whole normalized sibling replication checks,18 sharp separated-precision examples (included in total synthetic transitions). The synthetic multipliers are not actual signed golden exceptions. Twelve fixed actual adjacent panels at p=3,7,11,13,17,19,23,31, selected levels1–3, with4,232 literal signed cells,146 exact row refinements,51 primitive tame branch transitions (49 plateaus,2 strict drops, no mismatch in these fixed actual panels),1,934 exact algebraic pair-difference norms and11,619 split local valuations,36 algebraically vanishing pair differences,12 exact uniform conductor/aggregate support/energy checks. All twelve actual golden j=1 panels independently verified normalized Fibonacci depth D0 and upper m_1=0. Other primitive branches have analytic multiplier data only. The explicit mismatched and high-drop cases are synthetic algebraic controls, not observed actual WSS phenomena. All PASS. No native or WSS-prime existence claim.

**Independent audit.** Full mathematical proof and exact replay PASS. See [experiments #4145](https://github.com/the-omega-institute/trureturing-experiments/pull/4145). Actual fixed golden D0 panels separate from synthetic mismatches, no actual WSS prime, no RH implication or kernel Lean claim.

## 41. Exact cyclotomic contact-shell ramification, different threshold and the finite golden derivative residue

**Repository-first and prior art.** Actual protected source-theories/dev 1541275d5396244d4111034a7fbdb2aaf3765f3b, this volume blob 00ae921869469e9f36a43496a41118564b858149 includes merged §40 primitive conductor ceiling, §§20,22–23 depth-one Eisenstein eigenfield and cyclotomic contact/intersection, §24 actual signed value E, §36.4 leading finite signed coefficient identity. In particular §36.4 explicitly gives E_*=overline(E/α^m)=−U0(−1)^k overline((q_j−a_j)/p^k) for m=λk+j, and U0=f_λ=χ_5(p)F_q/p² mod p in the strict depth-one resonance. Actual native GoldenMonogenicTower and GoldenAnalyticMoment suppliers (blobs 72a4392971c90b7405ecc3e2765083b12eabf2f1 and 40ca02dbfbbbb94d4f31b105acfa91a4f6ae9eb8) provide the preceding arithmetic interfaces, not the present field theorem. Organization searches for WSS cyclotomic contact shell residual, GoldenMonogenicTower ramification polygon and GoldenAnalyticMoment derivative cancellation found no duplicate project theorem. Classical background: C. Greve and S. Pauli, *Ramification Polygons, Splitting Fields, and Galois Groups of Eisenstein Polynomials*, Int. J. Number Theory 8 (2012), [original](https://math-sites.uncg.edu/sites/pauli/publications/galois.pdf), ramification polygons as normalized conjugate-distance polygons; S. Pauli and B. Sinclair, *Enumerating Extensions of (π)-Adic Fields with Given Invariants*, [arXiv:1504.06671](https://arxiv.org/abs/1504.06671), standard ramification residual polynomials; K. Keating, *Perturbing Eisenstein polynomials over local fields*, J. Théor. Nombres Bordeaux 30 (2018), [original](https://www.numdam.org/item/JTNB_2018__30_2_681_0/), coefficient perturbation under uniformizer changes. We use elementary Eisenstein integer bases, different and Newton polygon root valuations as in §22 and Sutherland [MIT 18.785 Lecture 11](https://math.mit.edu/classes/18.785/2016fa/LectureNotes11.pdf). General ramification polygons and residual polynomials are classical; the new project contribution is the exact *relative cyclotomic contact-shell residual* for the actual conditional golden characteristic polynomial, the corresponding conjugate-distance restrictions and the exact derivative cancellation threshold linked to the finite signed moment. This is a written theorem, not a claim of full field classification, native Lean proof or existence of WSS primes. Synthetic Eisenstein examples below demonstrate algebraic sharpness only, never actual golden primes.

### 41.1 Actual conditional branch and simple-pole contact clusters

Assume actual golden depth D=1 (d=2 in §17) and resonant distinguished degree λ=(p−1)p^s for p odd ≠5 and integer s≥0. Put h=p^s, N=p h, Q(T)=Φ_N(1+T)=Σ q_iT^i, P(T)=Σ a_iT^i the actual monic degree-λ Eisenstein characteristic polynomial from §20, β a root, L=Q_p(β). Work in a common algebraic closure of Q_p with w=λ v_p, so w(β)=1, O_L=Z_p[β], residue F_p. Put C=Q_p(ζ_N), α_a=ζ_N^a−1 for primitive exponents a, all grade one. Recall m=w(Q(β))≥λ, finite by actual class control, and t=max_a w(β−α_a). The exact §23 formula is m=t+Σ_(j=0)^s c_j min(t,p^j), where c_0=(p−2)h and c_j=(p−1)p^(s−j) for 1≤j≤s. In particular t=1 iff m=λ, and m=(r+1)λ exactly at t=p^r. We work in the strict branch **m>λ, t>1**, so P(0)/p≡1 and ρ=overline(p/β^λ)=−1 by §20.3. The normalized class jump m is actual §24 primitive cyclotomic evaluation grade =w_C(f(α_a)); §40 now bounds m<φ(p−1)λ. No actual exceptional prime is asserted.

For distinct Q roots, w(α_a−α_b)=p^j with j=v_p(a−b), 0≤j≤s. Partition the Q roots into equivalence classes under w(α_a−α_b)≥t (and include equality reflexively). If p^r<t<p^(r+1), 0≤r<s, these are exponent congruence classes modulo p^(r+1), each size q_0=p^(s−r). If t=p^r for 1≤r≤s, these are classes modulo p^r, each size q_0=p^(s−r+1). If t>h they are singletons, q_0=1. These counts follow directly from the primitive residue exponents at level p^(s+1); in particular q_0 is a p-power in every strict branch. Within a cluster Q differences are all ≥t, and if t is not a power p^j then all distinct within-cluster differences are >t.

Assign each P root β' to the Q cluster containing any of its nearest Q roots. All P roots have the same maximum contact t by Galois transitivity of irreducible P and invariance of Q. The assignment is well-defined: any two nearest roots' mutual distance has grade ≥t by ultrametricity. It is Galois equivariant and surjective because the group acts transitively on primitive Q-root clusters. Every cluster has the same number of P roots assigned to it; since both polynomials have degree λ, this number equals q_0. For each fixed β and nearest α, if β' belongs to a different cluster, choose its nearest α'. Then w(α−α')<t and the strict ultrametric equality gives w(β−β')=w(α−α'). In particular the exact number of P conjugates at grade p^j is c_j for each p^j<t: the same number of Q clusters times the same q_0 elements in each. Within the assigned cluster all P differences have grade ≥t. These are exact counts of roots with multiplicity (P separable in characteristic zero). This transports the outer cyclotomic conjugate-distance hierarchy, rather than merely deducing field containment.

### 41.2 Exact normalized residual polynomial at the contact shell

Let K be a finite extension containing all roots of P,Q and the scaling element θ specified below; use its valuation ring and residue field, which may be larger than F_p. Choose θ of grade t. All Q factors at β have w(β−α_b)≤t by maximality, so Q(β+θ X)/Q(β)=∏_b(1+θ X/(β−α_b)) has integral coefficients. Outside the assigned cluster the ratios have strictly positive grade and reduce to zero, so their factors reduce to one. Inside the cluster w(β−α_b)=t exactly, by ultrametricity and maximality; thus each contributes a linear factor with unit coefficient.

For P−Q, every coefficient difference satisfies w(a_i−q_i)+i≥m by §20 coefficient minimum. At X=0 we have (P−Q)(β)=−Q(β), while each positive-order Taylor coefficient of (P−Q)(β+θ X) is a sum of terms
   (a_i−q_i) binom(i,j) β^(i−j) θ^j, j≥1,
with grade ≥m+j(t−1)>m. Thus the whole normalized residual relation is exactly
   **overline(P(β+θX)/Q(β)) = overline(Q(β+θX)/Q(β))−1.**
The normalization is by the actual nonzero Q(β), and the strict t>1 is essential to make all positive-order perturbation terms disappear.

To interpret the left residual, factor P in K. Exactly q_0 roots (including β) are in its assigned cluster, by the preceding equivariant count; for the others w(β−β')<t and their values match the outer Q grades with multiplicity. Factor out θ from each inner term and β−β' from each outer term. The valuation of the resulting scalar equals
   q_0 t + Σ_(outer β') w(β−β') = q_0 t + Σ_(outer α_b) w(β−α_b) = m.
After dividing by Q(β) that scalar is a unit, the outer factors reduce to one, and the inner monic linear factors have integral roots (β'−β)/θ. Thus the normalized residual polynomial, up to nonzero scalar, records precisely the residue classes of the q_0 assigned roots at that contact scale, with multiplicities. This argument establishes the count directly without a separate approximate root-lifting assumption.

**Strictly between cyclotomic distance grades.** If t is not any p^j and t>1, choose θ=β−α. Distinct Q roots of its assigned cluster have mutual grade >t, so (β−α_b)/θ has residue 1 for every b inside. The Q residual is hence (1+X)^q_0. Because q_0 is a p-power (including 1),
   **overline(P(β+θX)/Q(β))=X^q_0.**
Therefore all assigned P roots reduce to zero at scale θ. Equivalently every other P conjugate in the same cluster has grade **strictly greater than t** from β. (If q_0=1 none remain.) The same reasoning at each root proves the entire P cluster is strictly closer pairwise. This rules out a P ramification break exactly at a contact t that lies strictly between consecutive Q distance grades.

**Exactly on a cyclotomic distance grade.** If t=p^r with 1≤r≤s, choose α=ζ_N^a−1 nearest and choose θ=ζ_N^a(ζ_N^(p^r)−1), which has grade t. Nearest-cluster Q roots are α_(a+u p^r) for u mod p^(s−r+1). Since
    (α_(a+u p^r)−α)/θ = ((ζ_N^(p^r))^u−1)/(ζ_N^(p^r)−1),
the residue is u mod p by the finite geometric sum (including zero for p|u). Thus the p residues of Q shifts form all F_p values, each with multiplicity q_0/p. Put z=overline((β−α)/θ). This residue lies in the residue field of K; it is nonzero and **not in F_p**: if it equalled any u∈F_p, an allowed Q root with that shift would give contact strictly greater than t, contradicting maximality. Consequently z^p−z≠0. The ratios above yield exactly
   overline(Q(β+θX)/Q(β)) = [∏_(u∈F_p)(z+X−u)/(z−u)]^(q_0/p)
       = [1+(X^p−X)/(z^p−z)]^(q_0/p).
Again q_0/p is a p-power, giving
   **overline(P(β+θX)/Q(β)) = [(X^p−X)/(z^p−z)]^(q_0/p).**
This is an exact contact-shell residual polynomial, with the chosen normalization, not only its Newton polygon. Its roots are all F_p, each multiplicity q_0/p. Among the q_0 assigned P roots, exactly q_0/p (including β) have scaled residue zero, so q_0/p−1 other P roots are strictly closer than t; exactly (p−1)q_0/p other P roots have grade equal to t. The p residue classes are p subclusters each of size q_0/p, pairwise different classes at distance grade t. At the top boundary t=h (s≥1), q_0=p, so all p−1 remaining conjugates are at grade h. Combined with the exact outer counts, the entire ramification polygon of P (Newton polygon of P(β(1+X))/β^λ, whose nonzero root grades are w(β'−β)−1) equals the cyclotomic polygon of Q. Nonetheless **L≠C** at m=(s+1)λ by the actual boundary obstruction §23.2a, not a converse containment theorem.

There is an explicit sharp abstract example: for s≥1 take the synthetic P=Q−p^(s+1). It is Eisenstein with m=(s+1)λ and finite ordinary quotients (P irreducible, distinct from Q, any ordinary p-power root shift of degree λ would have minimal polynomial Q). The §23 boundary proof applies to this algebraic model and excludes L=C, whereas the preceding shell theorem gives identical ramification polygon and different. Thus neither polygon nor different is sufficient in general to certify a cyclotomic eigenfield, even under the resonant depth-one algebraic assumptions. This example is not an actual golden measure or WSS prime.

### 41.3 Exact different threshold, derivative cancellation, and the finite signed golden test

All derivatives are ordinary formal derivatives. For the actual P Eisenstein field, the different exponent is δ_L=w(P'(β)) by the monogenic integral-basis theorem; the cyclotomic different exponent is δ_C=(s+1)λ−h as in §23. (This is also the discriminant exponent over Q_p since the residue degree is one.) Let γ=1+β, ω_h(T)=(1+T)^h−1. The identity Q(T)ω_h(T)=(1+T)^N−1, differentiated at β, gives
   Q'(β) = [N γ^(N−1)−h γ^(h−1) Q(β)]/ω_h(β).
The denominator has exact grade h and leading residue ω_h(β)/β^h≡1: for h=p^s, the coefficient of β^h is 1, and all intermediate binomial coefficients are p-divisible, hence grades at least λ+1>h (for h=1 the equality is literal). The two numerator terms have respective grades (s+1)λ and sλ+m, with the first strictly smaller because m>λ. Therefore
   **w(Q'(β))=δ_C, overline(Q'(β)/β^δ_C)=ρ^(s+1)=(−1)^(s+1).**

Put
   m' = min_(1≤i<λ)( λ v_p(q_i−a_i)+i−1+λ v_p(i) ),
with infinity for a zero derivative difference. Since the finite terms have distinct grades modulo λ, this is the exact grade of Q'(β)−P'(β) (leading terms of P,Q agree, constant difference has derivative zero). In particular m'≥m−1. If m'≠δ_C then strict ultrametricity gives
   **δ_L=min(δ_C,m').**
For m'>δ_C this includes affinity to the cyclotomic different and m'=∞. In particular **m−1>δ_C implies δ_L=δ_C** without needing all coefficient differences. If the unique winning index j=m mod λ of §20 is nonzero and p∤j, differentiation of its difference contributes at grade m−1 exactly. Hence m'=m−1, and δ_L=min(δ_C,m−1) except at equality. This is a direct determination from the actual finite signed moment grade in every such case; for j divisible by p or j=0 no equality m'=m−1 is assumed.

At the possibly cancelling equality m'=δ_C the unique winning derivative index i satisfies i−1≡−h mod λ, so i=λ−h+1. When s=0 this equals λ and is excluded, so a derivative tie is impossible then. If s≥1, i=(p−2)h+1≡1 mod p and 1≤i<λ. The equality of grades forces v_p(q_i−a_i)=s. Put κ=overline((q_i−a_i)/p^s). Its derivative term's leading residue at grade δ_C is i ρ^s κ=(−1)^s κ. Therefore
   **overline(P'(β)/β^δ_C)=(−1)^s(−1−κ),**
and δ_L=δ_C if κ≠−1, while δ_L>δ_C iff κ=−1. In the cancellation case the leading monic derivative λ β^(λ−1) gives the universal upper bound δ_L≤(s+1)λ−1, since its grade is distinct modulo λ from every other derivative term. Hence the possible excess is at most h−1. This is an exact derivative cancellation criterion; it does not infer the resulting excess from κ alone.

There is a special boundary where the derivative tie can be determined **directly from the actual finite signed cyclotomic moment E without computing P**. Assume
   m=δ_C+1=(s+1)λ−h+1, s≥1.
Then j=m mod λ=λ−h+1 is nonzero and p∤j, the winning difference index has valuation s, and m'=m−1=δ_C; thus κ above is exactly the winning coefficient residue of §20. Let α=ζ_N−1 in the degree-λ cyclotomic field and E=f(α)=Σ_(l<λ)E_l α^l the actual signed cyclic moment expanded in its integral power basis (§24, §36.4). The exact §36.4 identity gives E_*=(−1)^s overline(E_j/p^s)=−U0 (−1)^s κ, hence overline(E_j/p^s)=−U0 κ. Since m>λ, U0=f_λ=overline(χ_5(p)F_q/p²), q=p−χ_5(p). Consequently
   **δ_L>δ_C iff overline(E_j/p^s)=U0=overline(χ_5(p)F_q/p²) at m=δ_C+1;**
otherwise δ_L=δ_C. All quantities on the right are actual signed arithmetic residues, not synthetic coefficients: E_j comes from the finite signed primitive value by monic cyclotomic reduction, and U0 from the normalized golden quotient identity. At this very boundary h+j=λ+1, so in §36.4 the frozen tie-step top exponent satisfies e−s=2. Thus its exact canonical action-weighted coefficient is c_f=(overline(E_j/p^s))^(-1), and c_P=U0 c_f. The new exact fixed-generator cross-link is **δ_L>δ_C iff c_P=1 iff c_f=U0^(-1)** at m=δ_C+1. This uses the fixed cyclic presentation coefficient (a change of generator can multiply it by a square); the ordinary sign of the action-weighted Gauss phase alone is not a complete discriminator of equality to 1. In particular a nonsquare c_P excludes derivative cancellation, whereas a square c_P need not imply it. This determines the exact cancellation branch, not the excess beyond δ_C once cancellation occurs. If m′ tie occurs at another m where its winning derivative index is not the winning undifferentiated coefficient, this direct *single leading E coefficient* criterion is not asserted. The general coefficient criterion κ=−1 still holds.

These statements are conditional on the actual D=1 resonant branch and m>λ; no formula for Q'(β)'s leading residue at m=λ is assumed (it may have a tie of its own).

### 41.4 Last partial contact: exact relative depth and Galois congruence obstruction

Suppose s≥1 and p^(s−1)<t<h, equivalently sλ<m<(s+1)λ. By §23.2a strict threshold for r=s, L contains C_s=Q_p(ζ_(p^s)); its relative degree over C_s is p. There is an exact assigned cluster of p roots. The cluster stabilizer in the common Galois closure acts transitively on that cluster: any two P roots are globally conjugate, and a map between these two roots preserves their assigned Q cluster by equivariance. An invariant ultrametric partition of this p-element transitive set has equal-sized classes, whose size divides p. Thus no threshold can partition it into any nontrivial proper blocks, and all distinct P-root differences within this cluster have the same grade z_*. The shell theorem also gives z_*>t in this strict interval. The p roots are precisely the relative C_s-conjugates of β: the Q clusters are indexed by the primitive lower root (1+α_a)^p=ζ_N^(ap), and strict contact gives the nearest unique lower cyclotomic root in L by Krasner as in §23.2a. More formally the cluster containing β is preserved by any Galois automorphism fixing L, and uniquely labels a primitive p^s root lying in L (the one within grade >h of γ^p), so the subgroup fixing that C_s embedding preserves the cluster; its orbit of β has degree p, equal to cluster size. Therefore relative conjugate differences are exactly these internal differences.

The exact outer contribution to the different is Σ_(j=0)^(s−1)c_j p^j = δ_C−(p−1)h=sλ−h. Consequently
   **z_*=(δ_L−sλ+h)/(p−1).**
If δ_L=δ_C, then z_*=h, and the entire ramification polygon is cyclotomic even if field identification has not been proved. If j=m mod λ is nonzero and p∤j, and m−1<δ_C, then δ_L=m−1 and the §23 contact formula in this interval (slope p) gives
   **z_*=(m−1−sλ+h)/(p−1)=(pt−1)/(p−1).**
In particular if m is not divisible by p−1 then z_* is not an integer, because λ is divisible by p−1 and h≡1 mod p−1. Thus in this conditional branch **L/C_s is not Galois**: had it been Galois, all relative conjugates would belong to the totally ramified eigenfield L itself, whose normalized w has integral value group, making every difference grade integral. If m is divisible p−1 this particular obstruction vanishes; no converse Galois criterion is claimed. The condition can be checked from actual finite signed m without computing a splitting field.

The strict upper bound m<φ(p−1)λ of §40 now constrains which contact-shell and derivative thresholds can occur in the actual golden family, while the results here identify finer ramification data at every surviving threshold. They narrow the conditional arithmetic alternatives, but do not assert the existence of a prime in this branch or any conclusion about unrestricted WSS.

**Exact controls.** Portable Node BigInt replay computes Hasse-Taylor coefficient grade minima directly in the integral power basis and exact rational Newton polygon slopes of P(β+X), independently of the root-cluster theorem. 2,043 synthetic strict resonant Eisenstein profiles (797 between-grade,25 exact cyclotomic-boundary,1,221 above all grades), 4,820 outer conjugate-distance count checks and2,043 shell residual monomial-support checks (from exact scaled coefficient heights; multiplicities by Newton slopes),2,043 derivative comparisons (88 derivative ties,45 cancellations,48 special finite-moment boundary residue checks),1,431 exact derivative-from-winning comparisons,1,347 high different equalities,12 distinct exact top-boundary profiles with full cyclotomic polygon,416 last prime-degree cluster distance checks and114 fractional-grade non-Galois obstructions. Separately five fixed actual golden D0 signed primitive moment controls (p=3,7,11,13,17),586 literal Teich cells and exact normalized Fibonacci residues, all nonexceptional. All PASS. The strict-resonant examples are synthetic (including the explicit noncyclotomic top-boundary model), not actual WSS exceptions. The arithmetic actual theorem uses §24 and §36 finite signed E, not these test polynomial twists as an assumption. Written proof only.

**Independent audit.** Full mathematical proof and exact replay PASS. See [experiments #4158](https://github.com/the-omega-institute/trureturing-experiments/pull/4158). D1 resonant profiles synthetic; actual finite signed moment theorem conditional, fixed D0 actual controls separate. No WSS prime or kernel Lean claim.

## 42. Relative prime-degree normal closure from the actual golden different and finite signed residue

**Repository-first and attribution.** Actual protected source-theories/dev 1910ea9c4c79924471e4a897194e52477ea736d1, WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md blob 00ae921869469e9f36a43496a41118564b858149 contains merged §40 (uniform primitive conductor ceiling), §§20,23,24,36.4 (actual depth-one characteristic polynomial, cyclotomic contact and finite signed leading residue). Independent proof/replay PASS §41 contact-shell ramification source PR #1558 is now in actual protected dev 0707c1400fc4b450ac03373906f9d571d5fdb62a, WSS volume blob a4e6f29ed97ba3f888f0702fdb2d072ee5a60147. Organization searches for WSS relative normal closure derivative radical, GoldenMonogenicTower relative degree p Galois and GoldenAnalyticMoment relative splitting field found no duplicate exact result. The general one-segment Eisenstein splitting-field theory is classical and explicitly credited: C. Greve and S. Pauli, *Ramification Polygons, Splitting Fields, and Galois Groups of Eisenstein Polynomials*, Int. J. Number Theory 8 (2012), [original, Theorems 7.3 and 8.2](https://math-sites.uncg.edu/sites/pauli/publications/galois.pdf). We give a direct relative degree-p proof using Hensel and Kummer and the classical local different/ramification filtration (Serre, *Local Fields*, Ch. III–IV). The new project contribution is the exact identification of the **relative normal-closure radical, Galois group, tame and residue degrees, and ramification break directly in terms of the actual conditional golden eigenfield different and finite signed leading coefficient**, including the stronger uniform different-excess bound. This is not a claim of general priority for local-field classification, a classification of the full absolute splitting field, or a WSS-prime existence result. Pure number theory, written proof only.

### 42.1 The last relative prime-degree cluster and its exact normal closure radical

Keep actual §41 notation: strict depth-one resonance D=1, λ=(p−1)h, h=p^s, s≥1, P(T) the actual monic degree-λ Eisenstein characteristic factor, β a root, L=Q_p(β), w=λv_p with w(β)=1, residue F_p. Put Q(T)=Φ_(ph)(1+T), m=w(Q(β)), t nearest primitive shifted root distance, and assume
   **m>sλ (equivalently t>p^(s−1)).**
This covers the last partial contact interval, the top boundary and the high-contact branch. Since s≥1, m>λ and ρ=overline(p/β^λ)=−1 by §20.3. By exact §23.2a containment L contains K=C_s=Q_p(μ_(p^s)), so [L:K]=p and L/K totally ramified. The relative minimal polynomial g(T)=Σ_(j=0)^p g_j T^j of β over K is monic Eisenstein: β is a uniformizer of L and generates L over K, and the valuations/conjugate product give the usual Eisenstein coefficients. The residue field is F_p throughout K and L, μ_(p−1)⊂Q_p⊂L, w restricted to K takes values in pZ.

The p relative conjugates are exactly the last lower-cyclotomic cluster. More explicitly, choose α_a=ζ_(ph)^a−1 closest to β. Then γ^p=(1+β)^p is uniquely closer than grade h to the primitive p^s root ζ_(ph)^(ap) by §23.2a. The same equivariant lower-root map for every P conjugate partitions the λ roots into φ(p^s) clusters of p. An automorphism fixing the designated embedding of K preserves this cluster, and its orbit of β has size [L:K]=p, hence exhausts it. For the other clusters all conjugate differences match the outer Q grades p^r, r≤s−1, with the exact multiplicities of §41.1. This remains true when t=h or t>h (the finer nearest-root clusters then have size p or 1 respectively, but the coarse p-relative cluster is defined by the lower root). Inside a relative cluster the p roots are transitively permuted over K. Every invariant ultrametric partition into equal-size blocks has block size dividing p, so no nontrivial proper cluster partition can occur. Consequently all distinct relative differences have the same grade z>1. (In the partial interval §41.2 gives z>t>1; at/above the top threshold all relative distances have grade h>1.)

Let δ=w(g'(β)) be the relative different exponent in L. By separability it equals the sum of the p−1 nonzero relative conjugate-distance grades:
   **δ=(p−1)z.**
Define q=p−1 for this section. Let θ be any root of
   **θ^q=−g'(β)**.
We prove directly that M=L(θ) is the full splitting field of g over K, regardless of whether L/K is itself Galois.

For 1≤j≤p, the derivative term j g_j β^(j−1) has grade w(jg_j)+j−1, with w(jg_j) in pZ since jg_j∈K. Thus distinct nonzero terms have distinct residues modulo p, so δ is the exact minimum of these grades; no derivative cancellation is hidden. For each 2≤i≤p−1, every Hasse derivative term satisfies
   w(binom(j,i) g_j β^(j−i)) ≥ w(jg_j β^(j−1))−(i−1) ≥ δ−(i−1),
because binom(j,i)/j=binom(j−1,i−1)/i is integral p-adically for i<p. Hence
   w(g^[i](β)) ≥ δ−(i−1) = (p−i)z+(i−1)(z−1) > (p−i)z.
With w(θ)=z, the monic degree-q polynomial
   R(Z)=g(β+θZ)/(θ^p Z)
has integral coefficients in L(θ), constant g'(β)/θ^q=−1, intermediate coefficients of positive grade and top coefficient 1. Thus its residual polynomial is Z^q−1, split with q distinct roots in F_p^×. The complete local field L(θ) admits a unique root lifting each by Hensel, since q is prime to p. The nonzero relative conjugates β+θ Z are all in L(θ), so the splitting field over K is contained there.

Conversely let ξ be any nonzero relative difference in the splitting field M of g. It has grade z. From g(β+ξ)/ξ=0 and the same strict Hasse inequality, ξ^q/(−g'(β)) is a unit of residue 1. The ratio −g'(β)/ξ^q has a unique q-th root u with residue 1 in M by Hensel (its inverse is also a principal unit). Then (ξu)^q=−g'(β). Any two such radical roots differ by μ_q already in L, so L(θ)=L(ξu)⊂M. Thus equality holds. This is a direct degree-p specialization of classical one-segment local splitting theory, not new general splitting-field machinery.

### 42.2 Exact tame and residual degrees, affine Galois group and ramification break

Put
   **c=overline(−g'(β)/β^δ)∈F_p^×, T_c=ord_(F_p^×)(c), g0=gcd(q,δ), e_t=q/g0.**
The symbol g0 is an integer gcd, not the polynomial g. Principal units in L are q-divisible with unique principal roots because q is prime to p. Decompose −g'(β)=β^δ τ(c) times a principal q-th power, with τ(c) its Teichmüller lift. Therefore its class in L^×/(L^×)^q is determined by the pair (δ mod q,c) and its exact order is
   **D_t=lcm(e_t,T_c).**
Because μ_q⊂L, adjoining a q-th radical gives a cyclic Galois extension over L, with degree equal to that class order. For completeness if the degree is l, its cyclic image in μ_q fixes θ^l, hence a^l=(θ^l)^q with a=−g'(β), so class order divides l. Conversely if a^r is a q-th power of x∈L, then θ^r/x∈μ_q⊂L, so θ^r∈L and every automorphism's multiplier has order dividing r. Hence l divides the class order. Thus [M:L]=D_t exactly.

The ramification index of M/L is a multiple of e_t since w(θ)=δ/q has denominator e_t relative to Z. The unit ξ=θ^e_t / β^(δ/g0) in M satisfies ξ^g0=(−g'(β))/β^δ; therefore its residue has g0-th power equal to c. If f is the residue extension degree, the existence of such a root in F_(p^f)^× requires T_c | (p^f−1)/g0, by cyclicity. Since p^f−1=q(1+p+...+p^(f−1)), and p≡1 mod T_c, this is equivalent to T_c | e_t f, so f is a multiple of f_t=T_c/gcd(T_c,e_t). Their product e_t f_t equals D_t. A finite extension of p-adic local fields has degree its ramification index times residue degree, so both lower divisibility requirements are equalities. Consequently
   **e(M/L)=e_t, f(M/L)=f_t=T_c/gcd(T_c,e_t), [M:L]=e_t f_t.**
This uses the actual root-of-unity residue and not just its quadratic character.

The Galois group of M/K acts faithfully and transitively on the p relative roots. Its order pD_t, where D_t|q. Its Sylow p-subgroup is unique since the number of such subgroups divides D_t≤p−1 and is 1 mod p. It is cyclic C_p and normal. The stabilizer Gal(M/L) is cyclic C_(D_t) by the radical description, intersects it trivially and has complementary order. Its action on C_p is faithful: the centralizer of a p-cycle in S_p is precisely that cyclic group, so no nonidentity stabilizer element centralizes it. Thus
   **Gal(M/K) ≅ C_p ⋊ C_(D_t)** with the faithful action (unique image subgroup of Aut(C_p)=F_p^× of order D_t, up to choice of generators). In particular L/K is Galois iff D_t=1, equivalently δ divisible by q and c=1. This is relative normal closure only, not any claim about the whole absolute splitting field over Q_p.

Since M/L is tame of index e_t, its different exponent is e_t−1 (unramified part contributes zero). By transitivity of the different in a tower,
   δ_(M/K)=e_t δ+e_t−1.
Here M/K is Galois with total ramification index p e_t, residue degree f_t. Its inertia order is p e_t and wild inertia is the unique cyclic p-Sylow C_p. For all positive lower indices its nontrivial ramification groups are therefore C_p until one last break B, with no other nontrivial proper wild subgroup. Hilbert's different formula gives δ_(M/K)=p e_t−1+B(p−1). Hence
   **B=e_t(z−1), with unique positive upper break z−1.**
Indeed the lower-to-upper Herbrand integral divides this positive interval by [G_0:G_i]=e_t. The derived B is an integer since e_t δ/q is integral. This determines all lower and upper ramification group orders of the relative normal closure, including the possibly nontrivial tame and residue pieces; it does not assert that L/K has those Galois groups if L/K is nonnormal.

### 42.3 Actual outer leading residue and conversion from the global characteristic derivative

Let δ_L=w(P'(β)) and δ_C=(s+1)λ−h as in §41. The outer conjugates differentiate the full polynomial with
   P'(β)=g'(β) Π_outer(β−β'),   δ_outer=sλ−h=δ_C−λ.
We refine the known outer grade to its exact leading residue:
   **overline(Π_outer(β−β')/β^δ_outer)=(−1)^s.**
To prove it, choose nearest shifted primitive α=ζ_(ph)^a−1. Assign P roots to lower cyclotomic clusters as in §42.1; outer clusters have p P roots and p Q roots each, so pair their roots bijectively within each cluster. For every outer pair β',α' the cross difference w(α−α') equals some p^r with r≤s−1<t. Consequently (β−β')/(α−α') has residue 1 by the strict ultrametric estimate. If multiple nearest α' are possible, the chosen corresponding lower cluster determines the same leading difference, because inner-cluster differences are strictly greater than the outer grade. Also β/α has residue 1 since t>1. Hence the normalized leading outer product equals that for the cyclotomic Q roots at α.

For Q'(α), the literal derivative identity Q'(α)=p^(s+1)ζ_(ph)^(a(ph−1))/ω_h(α), with ω_h(α)=(1+α)^h−1 leading α^h, gives normalized lead (−1)^(s+1) as in §41. The inner p Q roots over C_s are indexed by a(1+u h) for u∈F_p. For u≠0 the corresponding difference α−α_(a(1+uh)) divided by α^h has residue −u: factor −ζ^a[(ζ^(ah))^u−1] and use the finite geometric sum and ω_h(α)/α^h residue 1. The product of these p−1 residues is Π_(u∈F_p^×)(−u)=−1 by Wilson/cyclicity (p odd). Divide the Q derivative residue by this to obtain the stated outer sign (−1)^s. This argument applies equally at top boundary and high contact and makes no identification L=C.

Thus the relative normal closure parameters become
   **δ=δ_L−sλ+h, c=(−1)^(s+1) overline(P'(β)/β^δ_L).**
Both expressions use the actual characteristic P on the fixed normalized eigenfield. From the monic relative g derivative term pβ^(p−1), which cannot cancel another derivative grade modulo p as in §42.1, one also gets
   δ≤w(p)+p−1=λ+p−1,
   **δ_L≤δ_C+(p−1), z≤h+1.**
This improves the general §41 excess bound h−1 whenever s≥2 (for s=1 the two bounds agree). It is an actual last-relative-step constraint, not a bound on unrelated arbitrary extensions.

### 42.4 Exact relative Galois and ramification consequences from finite signed moments

Keep actual f=UP, strict resonance m>sλ and m>λ, U0=overline(U(0))=χ_5(p)F_(p−χ_5(p))/p² mod p by §20.3. Write E=f(α)=Σ E_i α^i in the cyclotomic integral power basis at primitive α, and m=λk+j. In §41 denote the derivative perturbation grade m′=w(Q′(β)−P′(β)) (possibly infinite), and δ_C=(s+1)λ−h. The following conditions yield exact relative group data.

**High derivative threshold.** If m′>δ_C (in particular if m−1>δ_C), then δ_L=δ_C and P′ normalized residue is (−1)^(s+1) by §41.3. Thus δ=λ=q h, c=1, D_t=1 and
   **L/K is itself cyclic of degree p, with unique positive break h−1.**
This includes the actual top contact m=(s+1)λ for s≥1, since m−1>δ_C. It does **not** imply L=C: top boundary excludes C⊂L by §23.2a. The synthetic P=Q−p^(s+1) of §41 is therefore a noncyclotomic field with cyclic relative degree-p extension and the same absolute conjugate-distance polygon, not an actual golden prime. Conversely an arbitrary cyclic relative extension need not equal the cyclotomic one.

**Winner below derivative threshold.** Assume the winning j=m mod λ is nonzero with p∤j and m−1<δ_C. Then m′=m−1, δ_L=m−1, denominator δ=m−1−sλ+h. The normalized difference term in Q′−P′ has residue j(−1)^k κ_j, where κ_j=overline((q_j−a_j)/p^k), so the normalized P′ residue is its negative. From exact §36.4 relation overline(E_j/p^k)=−U0 κ_j, one obtains the exact radical residue
   **c=(−1)^(s+k+1) j · overline(E_j/p^k) / U0 in F_p^×.**
Thus m and the winning normalized finite signed coefficient determine D_t, e_t, f_t and all relative Galois closure ramification break data through §42.2, with no factorization of P needed in this case. In particular δ mod q ≡ m mod q (h≡1 mod q), hence e_t=q/gcd(q,m). This recovers and refines the nonintegral relative Galois obstruction of §41: if m is not divisible q then L/K non-Galois with an exact nontrivial tame index in its normal closure. Even when m divisible q, the nontrivial residue c can still force a normal closure extension. If the winning j is divisible p or zero, this direct residue formula is not asserted.

**Derivative tie without cancellation.** At m′=δ_C, let i=λ−h+1, κ=overline((q_i−a_i)/p^s)≠0 as in §41.3. If κ≠−1, the normalized P′ residue is (−1)^s(−1−κ); hence δ=λ=q h, c=1+κ. This residue is nonzero and not 1. Consequently e_t=1 and D_t=f_t=ord_(F_p^×)(1+κ)>1: L/K is strictly **non-Galois**, its relative normal closure over L is entirely unramified of that degree, and its Galois closure over K has inertia C_p and positive upper/lower break h−1. The full conjugate-distance polygon is still cyclotomic. At the special actual boundary m=δ_C+1, i=j and k=s, with winning normalized signed coefficient from §36.4,
   **c=1−overline(E_j/p^s)/U0 = 1−c_P^(-1)**,
where c_P=U0(overline(E_j/p^s))^(-1) is the exact fixed-generator weighted pairing coefficient of §41.3. Only in the noncancelling branch c_P≠1 is this a nonzero radical unit. Thus the residue-field degree of this relative normal closure is directly the multiplicative order of that actual signed coefficient combination. An ordinary Gaussian sign alone cannot determine that order. At any other derivative tie where i is not the winning undifferentiated coefficient, the displayed finite E_j formula is not assumed.

**Derivative tie with cancellation (or any δ_L>δ_C in this last branch).** Put r=δ_L−δ_C. The uniform relative bound above gives 1≤r≤q. If r<q, δ=λ+r is not divisible q, so e_t=q/gcd(q,r)>1 and L/K is non-Galois (its tame normal closure index is exact, while c still needs the actual later normalized derivative coefficient). If r=q, δ=λ+q=q(h+1) is the maximum relative different. The unique relative derivative term at this grade must be the leading p β^(p−1) (the other indices have different residues mod p); its normalized residue is overline(p/β^λ)=−1. Hence c=1 and e_t=f_t=1. Thus in the strict-excess branch
   **L/K is Galois iff δ_L−δ_C=p−1**, and then cyclic with unique positive break h.
This is a sharp exact cyclicity criterion once the actual different excess is known. Cancellation at the special signed-moment boundary gives the strict-excess regime but not automatically its exact value r; no claim of determining r from that single residue is made. This distinguishes relative normal closure from equality of fields and records the remaining arithmetic information precisely.

These are conditional finite coefficient and local-field consequences on the actual golden depth-one resonant branch with m>sλ. They use the actual normalized finite signed cyclotomic moment only where the winning coefficient controls the derivative; no existence of a WSS prime, no implication from RH, and no complete general field classification is asserted.

### 42.5 Sharp abstract family realizing the boundary normal-closure alternatives

The following explicit construction shows the local algebra alone does not force a particular actual golden boundary outcome. Let s≥1, K=C_s with π=ζ_(p^s)−1, and choose η∈O_K^×. Consider the **synthetic** relative monic polynomials
   g_i(T)=T^p−π+pη T^i, 1≤i≤p−1, or g_p(T)=T^p−π.
They are Eisenstein over K. Let β be a root, L=K(β). Since β is a relative uniformizer, v_p(β)=1/λ (λ=(p−1)p^s), so [Q_p(β):Q_p]≥λ from the valuation denominator and ≤λ=[L:Q_p]; hence L=Q_p(β). The monic norm polynomial P=Norm_(K/Q_p)(g_i) is its irreducible Eisenstein minimal polynomial over Q_p, of degree λ. The constant has p-valuation one (Norm of −π), P(p) has valuation one, and all ordinary cyclotomic quotients are finite once m below is finite (a p-power cyclotomic root shift with this degree would have minimal polynomial Q). Also π/β^p has residue 1, because β^p=π−pηβ^i or exactly π, and the difference grade λ+i>p.

For i≥2 or the pure g_p case, and for i=1 if η residue is not 1, the identity
   (1+β)^p−ζ_(p^s)=Σ_(j=1)^(p−1) binom(p,j)β^j−pηβ^i
(with no last term in the pure case) has grade λ+1: the linear term dominates, or combines with the i=1 term to a unit multiple of pβ under the stated condition. The p roots of X^p−ζ_(p^s) are primitive order p^(s+1), pairwise distance grade h. If any of the p differences from γ=1+β had grade at least h, all would, forcing product grade ≥p h>λ+1, impossible. Hence all p differences have the same grade t=(λ+1)/p, strictly between p^(s−1) and h (s≥1). All other Q-root differences are strictly below that grade by their different lower cyclotomic root. Therefore the global nearest contact is exactly t, and the §23 function gives
   **m=sλ−h+p t=δ_C+1.**
These are exact last-relative derivative boundary models, not assumed actual arithmetic inputs.

For 2≤i≤p−1, the relative derivative is p β^(p−1)+pη i β^(i−1), whose unique lower grade is λ+i−1, with normalized leading residue −i η_bar. Thus δ_L−δ_C=i−1 (any r=1,...,q−1), radical residue c=i η_bar, which ranges over all nonzero F_p as η varies. Every allowed nonmaximal cancellation excess and every radical unit residue is therefore realizable abstractly. In the pure g_p model, δ_rel=λ+q, radical residue 1, giving maximal excess q and cyclic relative extension. For i=1 with η_bar≠1, the relative derivative has grade λ and radical residue c=η_bar (nonzero and not 1), so this realizes every noncancelling radical residue at that boundary, including every possible unramified relative closure degree greater than one. The corresponding fields obey all the splitting and ramification formulas above. This is a precise sharpness result for the local degree/valuation model and a demonstration of which distinctions require the actual golden signed measure; it does not say any member is an actual WSS prime.

### 42.6 Complete actual boundary cancellation readout from one finite signed layer

At the specific actual boundary m=δ_C+1=λs+j_0, j_0=λ−h+1 and s≥1, even the entire cancellation excess and resulting relative normal closure can be read without factoring P. Retain q=p−1 and use the finite resonant layer of size N=ph=λ+h. Put D(T)=Q(T)−P(T). The unique winning index j_0 of §20 implies every coefficient of D is divisible by p^s, and those of index<j_0 by p^(s+1), while the j_0 coefficient has valuation s. These statements follow directly because distinct grades λv_p(D_i)+i have minimum m. The actual E=f(α)=−U(α)D(α), with α=ζ_N−1. In O_C/p≅F_p[T]/T^λ reduction of E/p^s gives the exact congruence
   **overline(D/p^s) = −overline U(T)^(-1) overline(E/p^s) in F_p[T]/T^λ.**
Here E/p^s is integral and its α-power coefficients below j_0 vanish mod p. The unit U mod p satisfies f mod p=T^λ U, and its first q coefficients suffice. They are the coefficients of f mod p at indices λ,...,λ+q−1, all strictly below N since q≤h−1 for s≥1. Thus these U coefficients are obtained from the *same finite actual signed cyclic multiplier* at the resonant layer (ordinary divisor mod p=T^N), no infinite factorization or higher layer. The E/p^s residues come from its upper cyclotomic projection at precision p^(s+1), using monic reduction in the degree-λ basis. This is one finite signed layer's input at certified precision.

For each i=j_0,...,j_0+q−1 one has i≤λ−1 and i mod p=1+(i−j_0)∈{1,...,p−1}. The cyclotomic coefficient q_i is divisible by p^s because Q'(α) has unique minimum grade δ_C, forcing λ v_p(iq_i)+i−1≥δ_C; with i unit and i−j_0<λ this gives v_p(q_i)≥s. Hence the actual residues
   **A_i=overline(q_i/p^s)+[T^i](overline U^(-1)·overline(E/p^s))=overline(a_i/p^s)**
are well defined. Each multiplication at this index uses only the first i−j_0+1≤q entries of U^(-1) because E/p^s has zeros below j_0. The inverse is a finite triangular power-series calculation over F_p with nonzero U0. There is no rounding in dividing the integral residues by p^s. The sign in this formula is plus because D=Q−P and E=−UD.

Let r be the least integer 0≤r<q with A_(j_0+r)≠0, if any. Then the actual derivative grade is exactly δ_L=δ_C+r. Indeed for i<j_0 the derivative grade of Q is >δ_C and D is divisible p^(s+1), so these terms have coefficient valuation at least s+1 after multiplying by i, and cannot compete anywhere in the interval [δ_C,δ_C+q−1] (its upper end is strictly less than λ(s+1)). For i≥j_0 the derivative terms of P have grade ≥δ_C, since §41 proves this boundary derivative tie; equivalently the derivative grade cannot be smaller by unique grades modulo λ. The first q possible grades [δ_C,δ_C+q−1] therefore correspond exactly to the above i window with unit i and coefficient valuation s. Distinct grades give the stated minimum and no cancellation between terms. The normalized P' leading residue is (−1)^s i A_i, so the relative radical residue is
   **δ=λ+r, c=−(j_0+r) A_(j_0+r) in F_p^×.**
If every A_i in the window is zero, then δ_L≥δ_C+q, and the uniform relative bound §42.3 forces δ_L=δ_C+q. Then δ=λ+q and c=1 by the maximal-excess proof. These cases completely determine δ,c, and thus the relative normal closure group, its tame/degree pieces and ramification break from §42.2, at the actual derivative boundary. In particular the initial case r=0 reproduces c=1−E_j/(p^s U0) of §42.4; the case r>0 includes every formerly unresolved cancellation excess; no further precision or factorization is required. The finite formula is conditional on the actual m=δ_C+1 and D1 resonant hypotheses, not a way of manufacturing such a prime. It does not determine the analogous derivative tie at other values of m merely from a single leading coefficient, nor the absolute splitting field.

**Exact controls.** Portable Node BigInt replay:3,518 strict last-branch synthetic global polynomial profiles, including2,361 high-derivative cyclic classifications,27 noncancelling derivative ties with unramified closure,432 cancelling ties (428 small-excess nonGalois and4 maximal-excess cyclic),698 exact below-threshold signed-style radical residue/group checks,27 direct boundary noncancel signed-style checks;3,518 exact Kummer class order, finite-field residue extension degree and Hilbert different break computations. Independent exact relative construction over Z_p[ζ_(p^s)−1] and polynomial norm to Q_p in189 retained last-branch models,189 direct relative derivative/outer leading sign comparisons; together with144 explicit sharp boundary realizations (124 small excess,16 noncancel,4 maximal),1,685 strict relative Hasse coefficient checks. All sharp boundary alternatives match prescribed radical residues and excess, including arbitrary unit residues in each small-excess synthetic branch. Five fixed actual golden D0 signed panels586 literal Teich cells independently check normalized Fibonacci residue and primitive nonexceptional valuation. An additional 432 full triangular boundary readouts across2,960 unit/coefficient-window residues recover every exact relative different and radical residue, including all previously cancelling cases, from the finite signed-style layer projection alone. All PASS. Synthetic relative polynomials and direct signed-style moment controls are not actual golden exceptions; the actual conditional formula uses the authentic signed E and U0 of §§24,36. No native Lean or WSS-prime existence claim.

**Independent audit.** Consolidated §42 including §42.6 full mathematical proof and updated exact replay PASS. See [experiments #4165](https://github.com/the-omega-institute/trureturing-experiments/pull/4165). Actual conditional signed layer boundary readout, separate synthetic sharp models and actual fixed D0 controls. No WSS existence or native Lean claim.

## 43. Exact boundary Artin–Schreier residual and the actual signed unramified cyclotomic twist

**Repository-first and prior art.** Actual protected source-theories/dev 25a7d43026bb50b3e447970e0ee3adb8da1a99f3, WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md blob 6081bdc69a4db2f3ed2fdaee287c5391ddece4a6 contains merged §42 (last degree-p normal closure), §41 (contact-shell residual and Galois clusters), §40 (primitive conductor ceiling), §§20,23–24 (actual depth-one resonant P, contact/intersection and finite signed E) and §36.4 (exact leading coefficient relation). Organization searches for WSS unramified twist Artin Schreier boundary, GoldenMonogenicTower diagonal cyclotomic twist and GoldenAnalyticMoment unramified residue parameter found no matching prior project theorem. Classical background: Greve–Pauli, *Ramification Polygons, Splitting Fields, and Galois Groups of Eisenstein Polynomials*, Int. J. Number Theory 8 (2012), [original](https://math-sites.uncg.edu/sites/pauli/publications/galois.pdf), notably the use of products of root clusters for intermediate subfields in Section 6; Pauli–Sinclair, *Enumerating Extensions of (π)-Adic Fields with Given Invariants*, [arXiv:1504.06671](https://arxiv.org/abs/1504.06671), classical residual polynomials; Serre, *Local Fields*, Ch. III–IV, unique finite unramified extension, arithmetic Frobenius and cyclic ramification breaks. The Artin–Schreier polynomial over F_p, Hensel lifting and cyclic degree-p Kummer classification are classical. The new project result at a **nonfinal or final exact cyclotomic contact boundary** determines a canonical noncyclotomic degree-p substep, an exact unramified compositum, and the complete diagonal Kummer twist parameter from the actual finite signed constant coefficient. No assumption of L Galois or actual existence of WSS primes. Pure number theory, written proof only.

### 43.1 Actual exact boundary cluster and canonical cyclic degree-p substep

Assume the actual conditional golden depth D=1, λ=(p−1)p^s, s≥1, P(T)=Σ a_iT^i the actual monic Eisenstein characteristic factor from §20. Let β be its root, L=Q_p(β), w=λv_p on the common algebraic closure, w(β)=1, residue F_p; h=p^s, N=ph, Q(T)=Φ_N(1+T). Take an exact boundary
   **1≤r≤s, m=w(Q(β))=(r+1)λ, t=p^r**
as in §23. The strict branch m>λ holds, so ρ=overline(p/β^λ)=−1 and actual U0=f_λ=overline(χ_5(p)F_(p−χ_5(p))/p²) by §20.3. Fix nearest α=ζ−1 with ζ primitive of order N. Write γ=1+β; m finite because all ordinary class levels finite. The actual finite signed primitive value E=f(α) has exactly this grade m by §24. The existing §40 uniform bound m<φ(p−1)λ in particular restricts which r can actually occur; none is asserted to occur.

By §23.2a, K=C_r=Q_p(μ_(p^r)) is contained in L, while C_(r+1) is not. Across all P roots, the nearest cluster map of §41 groups relative K-conjugates into clusters of p^(s−r+1) roots, indexed by the uniquely closest primitive lower p^r root after powering γ by p^(s+1−r). The lower root lies in L by Krasner (strict m>rλ). Two Q primitive roots are in the same group exactly when their primitive exponents agree mod p^r. The group fixing the designated K embedding has orbit of β of size [L:K]=p^(s−r+1); since the lower root is fixed and all such roots assigned to that cluster equal this size, it is precisely the relative orbit. We need the finer p-shell subdivision at the exact boundary.

Choose the cyclotomic shift
   θ=ζ(ζ^(p^r)−1), w(θ)=t.
Its leading residue relative to β^t is 1, since ζ residue1 and (1+α)^(p^r)−1 has leading α^(p^r) (all lower binomial terms are divisible p and have grade>t); β/α residue1 because t>1. Thus ̅(θ/β^t)=1. Under this scaling the §41.2 boundary shell residual root classes for the P cluster are exactly F_p, each of multiplicity n_0=p^(s−r); in particular label the relative P roots by
   λ_B(β')=overline((β'−β)/β^t)∈F_p.
Two roots have equal label iff their mutual grade>t; different labels have grade t. This follows from subtraction of their scaled differences, and the contact-shell theorem supplies every label.

Let ℳ be a finite Galois splitting field over K containing L and the other algebraic elements used below. For σ∈Gal(ℳ/K), all relative β images are in this cluster, β^σ/β residue1 because their differences grade≥t>1, and F_p is fixed by every residue automorphism. Therefore exactly
   λ_B(σβ') = λ_B(β')+λ_B(σβ).
The action on labels is a translation, not an arbitrary permutation. Since the group is transitive and every label occurs, the translation map is a surjective homomorphism onto the additive group F_p. Its kernel fixes the block partition labelwise and is exactly the setwise stabilizer of the block containing β. It contains the stabilizer of β itself. Hence its fixed field
   **K'⊂L, [K':K]=p, Gal(K'/K)≅C_p**
is a canonical block field (independent of choosing a different base label in the same relative orbit). It is not C_(r+1), because L does not contain that next cyclotomic layer. This gives a forced degree-p cyclic *noncyclotomic* substep even when [L:K]>p and L/K is not Galois.

Its ramification break is also exact. Let B be the block of β, size n_0, and θ_B=Π_(β_i∈B)β_i. This product lies in K' by block stability, and w(θ_B)=n_0, giving a uniformizer of K' because [L:K']=n_0 totally ramified. Similarly for any other label block B', let g_B,g_B' be monic polynomials having exactly the block roots, of degree n_0; both are over K' as it is normal over K, and the first is the minimal polynomial over K' by degree. Choose β'∈B'. Every difference from β' to a member of B has grade t, so w(g_B(β'))=n_0 t. Also g_B'(β')=0, so evaluating g_B−g_B' at β' gives that exact grade. All its terms have distinct grades modulo n_0 (coefficients in K', w(K'^×)=n_0 Z, w(β')=1), so its unique minimum, a multiple n_0, must be the constant term (index zero). The two signed constant terms differ by ±(θ_B−θ_B'), yielding w(θ_B−θ_B')=n_0 t exactly. In K' normalized valuation, all nontrivial cyclic conjugate distances of its uniformizer are t. Hence
   **K'/K has unique positive lower and upper break t−1=p^r−1, different exponent (p−1)p^r.**
This is equal to the next cyclotomic p-step's break, but does not identify its field. The argument does not use a Galois hypothesis on L itself or approximate roots.

### 43.2 Exact Artin–Schreier parameter from the actual finite signed leading moment

At the same boundary choose z=overline((β−α)/θ)=overline((β−α)/β^t) in the residue of a common splitting field. By maximal contact z∉F_p, and the §41.2 Q shell formula in the θ scaling is
   overline(Q(β+θX)/Q(β)) = [1+(X^p−X)/(z^p−z)]^(n_0).
The scale ratio θ/β^t has residue1, so using β^t in place of θ gives the identical polynomial. Now the normalized polynomial Q(β+β^t X)/Q(β) has coefficients in L and integral valuations by §41.2; hence its residual coefficients lie in F_p. In particular its coefficient of X^(p n_0) is (z^p−z)^(-n_0)∈F_p^×. The residue of any finite p-adic extension is a perfect finite field, and n_0 is a p-power, so
   **c=z^p−z∈F_p^×.**
This is the precise Artin–Schreier parameter, not simply a statement that z is outside F_p. Its residue degree is exactly p: iterating Frobenius gives z^(p^j)=z+jc for integers j≥0, and the first positive return is j=p. Replacing α by another nearest root changes z by an F_p translate in the same normalized scale (the nearest shifts differ by residues in F_p), so c is independent of that choice. We determine its sign and value from actual arithmetic next.

For each outer Q distance shell p^j<t, j=0,...,r−1, compare normalized differences (α−α_b)/α^(p^j). At j≥1, write primitive exponent b=a(1+u p^j) with u modulo p^(s+1−j), p∤u. The shift geometric sum gives residue −u mod p relative to α^(p^j) (the cyclotomic power shift has leading α^(p^j)), each u∈F_p^× appearing p^(s−j) times, an odd multiplicity. The product of all nonzero residues −u is −1. For j=0 use b=a(1+u) with u≠0,−1 mod p (primitive b and distinct residue), each occurring h=p^s times. The normalized residue −u product remains −1 because the omitted u=−1 factor equals 1. Thus the product of normalized differences on each outer shell is −1. Since β differs from α by grade t> every outer grade and β/α residue1, replacing α by β in the differences and scale preserves every residue. The total outer product normalized by β to the sum of outer grades has residue
   **(−1)^r**.
This sign is independent of choice of primitive exponent a; it is exactly the number r of strict outer shells, not s.

The coefficient of X^(p n_0) in the normalized Q shell is the product of the scaled inner ratios, after outer factors reduce to 1. Equivalently it is the normalized outer product divided by the normalized Q(β), so its residue is (−1)^r / overline(Q(β)/β^m). Since c∈F_p, c^(-n_0)=c^(-1). Therefore
   **c=(−1)^r overline(Q(β)/β^m)**.
At m=(r+1)λ, the winning coefficient difference index is j=0, with κ=overline((p−a_0)/p^(r+1))∈F_p^×. Because ρ=−1, the normalized Q(β) lead is (−1)^(r+1)κ. It follows that c=−κ. By the exact authentic finite signed value E=f(α)=Σ_(i<λ) E_i α^i from §24 and §36.4, the leading constant coefficient identity is
   overline(E_0/p^(r+1))=−U0 κ.
Thus the actual exact Artin–Schreier parameter is
   **c = overline(E_0/p^(r+1)) / U0 in F_p^×, U0=overline(χ_5(p) F_(p−χ_5(p))/p²).**
Here E_0 is the coefficient of α^0 in the actual primitive finite signed evaluation, not the ordinary first-layer f(0). Its valuation r+1 is certified by the exact boundary hypothesis. It can be computed by monic cyclotomic reduction of the finite signed cyclic polynomial at precision p^(r+2), and U0 by the preceding signed coefficient or normalized Fibonacci quotient. The normalized E_0 residue is unchanged under a different primitive root ζ in C, since E/p^(r+1) is integral of grade zero and C/Q_p totally ramified fixes residue field. Thus c is consistent with the designated golden coordinate. No inference of WSS existence from this conditional residue formula.

### 43.3 The missing next cyclotomic layer becomes exactly unramified over L

Let j=s−r≥0 and ζ'=ζ^(p^j), primitive order p^(r+1). Put γ'=γ^(p^j). For ε=γ/ζ−1 we have grade t=p^r and normalized residue overline(ε/β^t)=z. For each power step before the last, the grade is p^l t<h; hence in (1+ε)^p−1 the ε^p term is uniquely minimal (linear and higher intermediate terms have coefficient p, grade at least λ+grade ε, strictly greater than p times that grade when grade<h). Repeating j steps gives
   w(γ'−ζ')=h, overline((γ'−ζ')/β^h)=z^(p^j)=:z'.
For j=0 this is the original shell residue. In particular z'^p−z'=c because c∈F_p. The element defining this residue lies in the actual compositum LC_(r+1), since γ',β∈L and ζ' generates C_(r+1). Thus its residue field contains F_(p^p). Since C_(r+1)/K cyclic p and C_(r+1) not contained in L, [LC_(r+1):L]=p (restriction of the Galois degree-p group, or the prime degree intersection). The residue extension already has degree p, so
   **LC_(r+1)/L is unramified of exact degree p.**
There is no alternative ramification factor. Let U_p/Q_p denote the unique unramified degree-p extension in the common local algebraic closure. As L totally ramified with residue F_p, LU_p/L is unramified degree p, hence by uniqueness
   **LC_(r+1)=LU_p.**
This conclusion does not need L/K Galois, and concerns only the next layer, not the whole C_(s+1) if r<s. It generalizes the last-boundary noncyclotomic cyclic relative step with precise unramified complement.

### 43.4 Exact diagonal field and Frobenius orientation

Put U=K U_p, the unramified degree-p extension of K. The compositum M_0=C_(r+1) U_p=C_(r+1)U is contained in LU_p. Since C_(r+1)/K totally ramified p and U/K unramified p, their intersection is K and Gal(M_0/K)≅C_p×C_p. Let σ_c be the cyclotomic generator over K sending ζ'↦ζ' ζ_p, where ζ_p=(ζ')^(p^r)=ζ^(p^s) (equivalently exponent 1+p^r on the primitive root). Let F_U be arithmetic Frobenius of U/K, p-power on residue. The group Gal(LU_p/L) is generated by arithmetic Frobenius σ, acting as F_U on U. Its restriction to C_(r+1) is nontrivial since C_(r+1) not contained in L; write σζ'=ζ'ζ_p^u for u∈F_p.

The exact orientation is determined by z' above. Since σ fixes γ',β, and acts on residue by p-th power,
   σ(z')=overline((γ'−σζ')/β^h)=z'−u,
where (ζ_p^u−1)/β^h has residue u, by the same binomial top term: ζ_p−1=(1+α)^h−1 leading α^h, β/α residue 1. On the other hand σ(z')=z'^p=z'+c. Hence u=−c and
   **restriction Gal(LU_p/L) to M_0 = <(σ_c^(−c), F_U)>**.
Both projections nontrivial since c≠0. The fixed diagonal field F=M_0∩L has degree p over K, is totally ramified (inside L) and differs from C_(r+1) and U. It is uniquely specified by this diagonal subgroup; there is no assumption the larger LU_p/K is Galois.

We show it is exactly the block field K' of §43.1. Take any common Galois extension containing L and M_0 (for example a normal closure over K). If an automorphism fixes M_0, it fixes ζ' and U_p pointwise, hence fixes the residue z' belonging to F_(p^p), the residue of U_p. It sends β to a relative conjugate with label v=overline((β^σ−β)/β^t)∈F_p. If v≠0, the same successive p-power argument on γ^σ/γ gives normalized leading difference ((γ^σ)^(p^j)−γ^(p^j))/β^h residue v^(p^j)=v. If v=0, the difference grade is >h after powering: initial >t and each min(px,x+λ) (or larger at the tie) preserves strictness relative to the successive bounds, so the residue is zero. As β^σ/β residue 1, in either case σ(z')=z'+v. Fixing z' forces v=0, so the automorphism belongs to the translation kernel defining K'. Thus K'⊂M_0 by Galois correspondence. Since K'⊂L and degree p over K, K'=F. We have obtained the canonical exact field identity
   **K' = (C_(r+1)U_p)^{<(σ_c^(−c),F_U)>}, K' C_(r+1)=C_(r+1)U_p,**
with c explicitly determined by the actual signed finite coefficient in §43.2. The orientation uses arithmetic (not geometric) Frobenius and the fixed cyclotomic generator σ_c. A change of nearest root within the labelled cluster changes ζ' by a p-th root of unity, fixed by σ_c and does not change the generator or c. Thus the diagonal specification has no hidden arbitrary sign choice in this coordinate.

A fully explicit cyclic Kummer generator for this unramified twist is available without any abstract normal-basis choice. Set ℓ=ζ_p−1∈K, let
   **a_ur=1+ℓ^p∈K^×.**
Write u=1+ℓ Z and consider [(1+ℓ Z)^p−a_ur]/ℓ^p. It is monic integral over K with residue Z^p−Z−1: the linear coefficient p/ℓ^(p−1) has residue −1 from the cyclotomic Eisenstein polynomial, and all intermediate terms i=2,...,p−1 have strictly positive residual valuation (w_K binom(p,i)+i w_K ℓ−p w_K ℓ=(i−1)w_K ℓ). This Artin–Schreier residual has degree p irreducible over F_p by the nonzero translation orbit and is separable. In U it admits each of its residue roots by Hensel; choose one and form u as above. Then u^p=a_ur and u generates U over K, since its normalized difference Z has residue degree p. Its conjugates u ζ_p^v have normalized differences residues Z+v. Thus arithmetic Frobenius maps u↦ζ_p u exactly, because this uniquely lifts the residue translation by 1. Taking integer representative c∈{1,...,p−1}, the product ζ' u^c is invariant under the diagonal (σ_c^(−c),F_U). Its p-th power is (ζ')^p a_ur^c. It is not in K: σ_c alone acts on it by ζ_p≠1. The fixed field has degree p, hence
   **K'=K(ζ' u^c)=K(√[p]{(ζ')^p a_ur^c}).**
This is an explicit Kummer unramified twist, with orientation specified by the actual signed residue c. The radical unit a_ur need not be guessed from approximate p-adic data; it is exactly 1+(ζ_p−1)^p. Changing the chosen p-th root u multiplies by μ_p⊂K and leaves the field unchanged. This field is a relative substep, not an identification of the remaining higher wild extension L/K'.

### 43.5 Sharp synthetic family at every boundary and twist parameter

For arbitrary s≥1,1≤r≤s and nonzero c∈F_p, choose representative 1≤c≤p−1; K=C_r, η=ζ_(p^r), ζ_p=η^(p^(r−1)), a_ur=1+(ζ_p−1)^p as above. Put q_0=p^(s−r+1) and consider the synthetic relative polynomial
   **g(T)=(1+T)^q_0 − η a_ur^c.**
It is monic Eisenstein over K: 1−η a_ur^c has exact valuation 1 (η−1 uniformizer, a_ur−1 grade p^r>1), all intermediate positive-degree binomial coefficients divisible p, and the top coefficient 1. Let β be a root, L=K(β), so w=λ v_p with wβ=1 and λ=[L:Q_p]=(p−1)p^s; valuation denominator implies L=Q_p(β). The global norm polynomial P=Norm_(K/Q_p)(g) is its monic irreducible Eisenstein degree-λ factor, since it is the minimal polynomial and β uniformizer. Its constant has exactly p-valuation 1 and P(p) valuation1, so it satisfies the abstract depth-one polynomial condition. It is not the actual signed golden characteristic polynomial.

Here γ^q_0=η a_ur^c, so w(γ^q_0−η)=p h: (ell=zeta_p−1) has grade h, a_ur−1=ℓ^p grade p h, and exponent c is prime to p so first binomial term unique leading. All q_0 roots of X^q_0−η are primitive p^(s+1) roots with mutual distance grades≥p^r. Their product of differences from γ has grade p h=q_0 p^r. If one distance were <p^r, all would equal that smaller grade by strict ultrametric inequality; if one were >p^r, all would be ≥p^r and the sum strictly greater. Both impossible. Thus all these distances exactly p^r. Any other primitive root lowers by powering to a different η': its distance from these roots has grade <p^r by primitive exponent congruence, so its distance from γ is that smaller grade. Hence the global nearest t=p^r and m=(r+1)λ, with no common ordinary cyclotomic root (P irreducible distinct from Q, since m finite). The intermediate w'=γ^(q_0/p) satisfies (w')^p=η a_ur^c, so embeds the known diagonal K' over K; its field is exactly the degree-p twist of §43.4. For the parameter sign, choose ζ' satisfying (ζ')^p=η, u with u^p=a_ur as above; w'=ζ' u^c times a p-th root in K. Its normalized difference relative ζ_p−1 has residue c times the Artin–Schreier root Z plus an F_p translation, so its Frobenius shift is c, exactly the parameter specified in §43.2–4. The same conclusion follows from exact norm polynomial leading coefficient in the replay.

Thus every nonzero diagonal twist parameter at every allowed abstract contact boundary is algebraically realizable, including synthetic boundaries that would violate actual §40 signed-measure conductor ceiling. This distinguishes the precise algebraic relative-field result from the remaining arithmetic problem of the authentic golden signed measure. No synthetic construction is asserted to arise from an actual WSS prime, and no global existence claim is made.

**Exact controls.** Portable Node BigInt replay:130 synthetic exact boundary profiles,130 full normalized Q and P residual-polynomial coefficient checks using integral β-power Hasse grades and residues (not only polygon support),130 leading finite signed-style E_0 twist parameter checks,190 independent outer shell product/Wilson sign computations. 586 explicit finite Artin–Schreier Frobenius orbit steps,46 diagonal subgroup orientation and order tests,46 normalized unramified unit coefficient-grade checks. Independently construct34 sharp relative Kummer twist norm polynomials over actual cyclotomic base rings, including nonfinal r<s, then verify exact global boundary m, entire shell residual and the prescribed unramified twist sign from E_0;34 global Eisenstein norms and34 exact parameter confirmations. Separately five fixed actual golden D0 signed primitive panels (p=3,7,11,13,17),586 literal Teich cells and normalized Fibonacci residues, all nonexceptional. All PASS. Synthetic boundary examples and signed-style unit twists are separate from authentic golden signed moments in the conditional actual theorem; no actual D1 example. Written proof only, no WSS-prime existence claim.

**Independent audit.** Full mathematical proof and exact replay PASS. See [experiments #4174](https://github.com/the-omega-institute/trureturing-experiments/pull/4174). Conditional actual signed boundary; synthetic all-level sharp twists separate from fixed actual golden D0 controls. No WSS prime or kernel Lean claim.

## 44. Exact unit-norm obstruction and maximal abelian subfield at a nonfinal contact boundary

**Repository-first.** Protected source-theories/dev 43d2b9a1da4eba2752856ce6bc424ae4b066934e, actual manuscript blob 4492e38c6aa67c9ebc2d94e14f3883d8598e37be contains §§20,23–24,36–43 predecessor chain (§43 merged from #1574, exact source head d8c98981f11afcc7d419e31d91077f5619522bc3). Use the authentic f=UP and signed upper projection E=f(α), not a generic polynomial as an actual golden prime. Classical inputs: Milne, *Class Field Theory*, [Norm Limitation Theorem, §3](https://www.jmilne.org/math/CourseNotes/CFTc.pdf); [Kedlaya, Overview of local class field theory](https://kskedlaya.org/cft/sec_localrecip.html), norm groups of nonnormal extensions and reciprocity; elementary determinant/resultant differentiation and logarithmic derivative. New project attachment: an exact first residual norm obstruction, expressed by a finite list of linear orbit sums in the actual signed coefficient vector, decides whether the already constructed §43 diagonal subfield is maximal abelian or whether a strictly larger abelian subfield is forced. No global WSS existence, native Lean, or novelty claim for classical LCFT itself.

### 44.1 Exact rational norm congruence

Assume §43: actual depth D=1, λ=(p−1)p^s, s≥1, m=(r+1)λ, 1≤r≤s, Q=Φ_(p^(s+1))(1+T), actual P monic Eisenstein, β root, L=Q_p(β). Put
   P=Q+p^(r+1)B,  deg B<λ, B_0 a unit.
Indeed the unique winning grade m has index zero, so all coefficients P−Q are divisible by p^(r+1), and exactly that order at zero. The actual Artin–Schreier twist parameter c of §43 is B_0 mod p=E_0/(p^(r+1)U_0) mod p. Let K'=C_r(ζ' u^c) with ζ' primitive p^(r+1), u the explicit unramified p-root of §43 and c represented by an integer. It is abelian over Q_p as a subfield of C_(r+1)U_p. Its norm subgroup has an exact rational description. Normalize local reciprocity so p acts as arithmetic Frobenius on unramified fields and a unit v acts on cyclotomic roots by inverse exponent v^(-1). For x=p^a v in Q_p^×, fixing C_r requires v≡1 mod p^r; write v≡1+b p^r mod p^(r+1). The action on ζ' u^c has exponent −b+ac in μ_p by §43's chosen orientation. Therefore
   **N_(K'/Q_p)(K'^×)={p^a v : v≡1+ac p^r mod p^(r+1)}.**
In particular every norm from L lies in this group. For an integral uniformizer β, λ is even and Q(0)=p, hence N_(L/Q_p)(β)=P(0)=p(1+p^r B_0), exactly confirming the orientation independent of the Artin convention. All unit norms from L lie in 1+p^(r+1)Z_p. We now determine whether that inclusion is strict.

### 44.2 First variation of the unit norm at the next precision

Assume nonfinal r<s (in the final case K'=L). For any H∈Z_p[T] with H(0) unit, H(β) is a unit. Write Hbar for its reduction, and bars of B for coefficients modulo p. The ordinary norm is Res(P,H) since O_L=Z_p[β]; for C=Q_p(α), α a root of Q, the comparison norm is Res(Q,H). The latter unit norm is 1 mod p^(s+1) by cyclotomic reciprocity, hence 1 mod p^(r+2) when r<s. The resultant is an integral polynomial in the coefficients; its first-order variation at step p^(r+1) gives
   **(N_L H(β)−1)/p^(r+1) ≡ −[T^(λ−1)](Bbar · Hbar'/Hbar) mod p.**
To verify the sign and coefficient rigorously, work over F_p[ε]/(ε²), at Qbar=T^λ and Pbar+εBbar=T^λ+εBbar. The determinant of multiplication by Hbar on the monic quotient is a unit. For the derivative formula, one may factor Hbar over the algebraic closure, where every root z is nonzero and multiplicities are allowed since Hbar(0)≠0. By the resultant identity Res(P,H)=(-1)^(λ deg H)lead(H)^λ Π_(z root H)P(z), division by Res(T^λ,H)=H(0)^λ gives first-order relative change Σ_z Bbar(z)/z^λ, roots with multiplicity. Expanding Hbar'/Hbar=Σ_z 1/(T−z)=−Σ_(n≥1)(Σ_z z^(−n))T^(n−1) at zero shows this is exactly the negative coefficient displayed. A constant H gives both zero. Also H(0)^λ=1 in F_p for nonzero H(0), since p−1 divides λ. This derivation handles repeated factors and degree drops mod p, because the derivative of the integral resultant at reduced polynomials can be taken directly there (the first argument stays monic). Since (p^(r+1))²≡0 mod p^(r+2), no higher term affects the congruence.

For a fixed H with nonzero constant define b_n=[T^(n−1)]Hbar'/Hbar, n≥1. In characteristic p, b_(pn)=b_n^p=b_n, either from the displayed root formula with multiplicity or from the product decomposition into factors (1−aT^j). Thus the residue defect is
   **−Σ_(1≤j≤λ, p∤j) S_j b_j,   S_j=Σ_(k≥0, p^k j≤λ) Bbar_(λ−p^k j).**
These sums partition exactly all λ coefficients of B into disjoint p-power chains. The b_j for p∤j and j≤λ are independent and arbitrary when H ranges over integral representatives of degree<λ with H(0)=1. Indeed λ divisible by p since s≥1, so each such j is <λ. Formally construct Hbar=Π_(1≤j<λ,p∤j)(1−a_jT^j) and truncate above degree λ−1: in increasing j, the coefficient b_j is −j a_j plus contributions only from earlier factors (higher powers of T cannot contribute). Since j a unit, assign it arbitrarily by unique a_j. Truncation leaves all b_j with j<λ unchanged, and b_λ=b_(λ/p) automatically for the resulting ordinary polynomial, so nothing lost at the endpoint. Lift its coefficients integrally. This proves that the displayed linear pairing has image F_p iff some S_j nonzero, else zero. It is a full test of all units, since any O_L unit is H(β) with deg H<λ and H(0) unit.

### 44.3 Exact maximal abelian criterion and actual signed readout

Unit norm subgroups are closed (continuous image of compact O_L^×). If some S_j≠0, a unit has norm 1+p^(r+1)a mod p^(r+2), a≠0. The closed subgroup it generates is precisely 1+p^(r+1)Z_p by the usual odd-p logarithm isomorphism, and the reverse inclusion for all norms was proved above. Since N_L(β) has valuation one and lies in N(K'), combining this with rational norm congruence gives equality of full norm subgroups. By the classical norm limitation theorem (valid also if L nonnormal), the maximal abelian subextension of L/Q_p is exactly K'. Conversely if every S_j=0, every unit norm lies in 1+p^(r+2)Z_p, and the inclusion of full norm subgroups is strict: elements of valuation zero cannot be produced by nonzero powers of N_L(β). Norm limitation and abelian reciprocity now force maximal abelian extension degree at least p[K':Q_p], containing K' strictly. In fact an exact degree-p next abelian step exists: over Q_p the quotient norm group is cyclic because N_L(β) has valuation one and the remaining quotient Z_p^×/N_L(O_L^×) is cyclic for odd p. Its degree divides λ. Thus
   **K' maximal abelian in L/Q_p iff (S_j)_j not identically zero.**
The opposite branch implies an actual additional totally ramified abelian layer, not necessarily C_(r+2) or an ordinary untwisted cyclotomic extension. This criterion does not require L Galois; if r=s the equality K'=L already follows from degree and no first variation test is needed.

The obstruction vector is directly computable from actual signed data. In the cyclotomic power basis and at precision p^(r+2), E=f(α)=U(α)(P−Q)(α), hence in F_p[T]/T^λ,
   **Bbar=Ubar^(-1) · overline(E/p^(r+1)).**
All B residues are defined because P−Q divisible by p^(r+1). Ubar modulo T^λ is supplied by coefficients λ,...,2λ−1 of f mod p, since f mod p=T^λ Ubar. The next ordinary cyclic layer of size pN, N=p^(s+1), satisfies pN>2λ; its finite signed coefficient data mod p determine these digits exactly (ordinary relation reduces to T^(pN)). The upper cyclotomic projection at size N determines E/p^(r+1) mod p exactly, using p^(r+2) precision; both come from the actual signed refinements, with no need to factor P. The first entry B_0=c is nonzero. In particular the all-zero obstruction branch requires substantial cancellation in the p-chain ending at λ: Σ_(k=0)^s B_(λ−λ/p^k)=0 mod p. A nonzero constant twist alone therefore does not settle maximality.

For sharpness of the finite algebra dichotomy, in the synthetic models take any r<s and any c∈Fp^× lifted to a unit. Choosing B=c (constant) yields exactly one nonzero chain; choosing B=c(1−T^(λ−λ/p)) gives all chain sums zero. Both P=Q+p^(r+1)B are Eisenstein, have exact m=(r+1)λ by distinct basis grades, and satisfy the same §43 boundary hypotheses and value c. They do not assert existence of a real golden exception; they show why additional actual signed coefficients matter beyond the scalar Artin–Schreier parameter. Pure number theory and written proof only.

### 44.4 Complete maximal abelian subfield from finite norm generators

There is also an unconditional finite completion of the preceding first-step test within the same actual boundary hypothesis. Write N_L(O_L^×)=1+p^a Z_p. Existence of a follows from closedness and inclusion in 1+p^(r+1)Z_p, whose odd-p logarithm identifies closed subgroups with p-adic ideals; the subgroup is nonzero because the rational unit 1+p has norm (1+p)^λ, of exact unit depth s+1 by the binomial lifting lemma. Thus
   **r+1≤a≤s+1.**
Let k=s+2, M=λ(s+1). The exact unit conductor a is determined by the finite resultants
   R_i=Res(P,1−T^i) mod p^(s+1),  1≤i<M,
   **a=min(s+1, min_(1≤i<M) v_p(R_i−1))**,
where a zero residue has truncated valuation s+1. Indeed every unit H(β) modulo β^M can be written as an integral residue representative from {1,...,p−1} times a product Π_(i=1)^(M−1)(1−β^i)^{e_i}, 0≤e_i<p: recursively cancel the first nonzero residue of the ratio at each grade using e_i, since 1−β^i has leading coefficient −1. A remaining ratio is in 1+β^M O_L=1+p^(s+1)O_L. Its norm is 1 mod p^(s+1) by the integral multiplication determinant. Rational residue representatives also have norm ≡1 mod p^(s+1), because their λ-th powers have this congruence by Fermat and the binomial lifting lemma. Hence these R_i generate the entire unit norm image at the chosen precision. If all vanish relative to 1 at that precision, the prior rational norm supplies exact a=s+1. This finite endpoint avoids any unproven assertion about higher norm-residue layers.

Let w=P(0)/p=N_L(β)/p, a unit with v_p(w−1)=r, known modulo p^a from P modulo p^(a+1). Then
   **N_L(L^×)={p^j v : v≡w^j mod p^a}.**
Indeed β generates the valuation of L, and its unit norm group is exactly as above. Norm limitation determines the maximal abelian subfield F uniquely. Explicitly let U_d be the unramified degree d=p^(a−r) field over Q_p, and C_a the primitive p^a cyclotomic field. Their compositum has Galois group (Z/p^a)^××C_d. Its subgroup generated by (w^(-1), arithmetic Frobenius) has order d (because v_p(w−1)=r). The fixed field of this diagonal subgroup has precisely the displayed norm group by local reciprocity, and hence is F. In particular F/Q_p is cyclic, totally ramified, degree φ(p^a), and F∩C_a=C_r by the exact order and fixed subgroup; this agrees with §23 and §43. At a=r+1 it is exactly K'. The finite algebra obstruction of §44.2 determines the first possible increase of a without computing this larger collection of resultants, whereas the finite resultant collection always determines a completely. This is a full classification of the maximal abelian field *within the actual conditional boundary*, not a claim on nonabelian splitting fields.

### 44.5 Actual finite signed input suffices for the entire classification

No P input from infinite root factorization is necessary for §44.4. For k=s+2 choose an ordinary signed cyclic layer with size N'=p^ell so large that N'≥kλ and ell−floor(log_p(kλ−1))≥k. The exact identity v_p(binomial(p^ell,i))=ell−v_p(i), 1≤i≤p^ell (see §28), implies
   ω=(1+T)^(p^ell)−1 ∈ (p^k,T^(kλ)).
Let G be the ordinary signed polynomial representative of f mod ω at that layer, with coefficients taken modulo p^k. Its residue mod p has order λ, since N'>λ and f mod p=T^λ U. The scalar finite preparation in §38.3 therefore computes its prepared monic degree-λ factor P_G mod p^k. This equals P mod p^k: in O_L/p^k, T maps to β, so T^(kλ)=0 by total ramification; thus G=f=0 there. Its preparation unit is invertible there (unit constant), hence P_G(β)=0 mod p^k. Both P_G and P monic degree λ, and 1,β,...,β^(λ−1) are an integral basis, so their coefficients agree mod p^k. All claims remain valid for any choice of integral representative of the signed residues. Consequently this single sufficiently high finite signed ordinary layer supplies all the resultants and the normalized constant w at certified precision, and hence the exact maximal abelian subfield from §44.4. This bound is sufficient, not claimed minimal; the simpler local obstruction needs fewer digits and far smaller layers.


**Exact controls.** Direct modular determinant (unit pivot, exact BigInt) on 17 synthetic degree 18–100 Eisenstein boundary profiles: 119 unit norm congruences, 9 nonzero and 8 zero obstruction profiles, 552 independently specified logarithmic-derivative coordinates, 51 direct linear-resultant comparisons, 17 uniformizer norm checks. Additional 8 complete synthetic conductor profiles, 424 finite unit norm generators, 80 norm subgroup controls, 48 exact diagonal order checks, and 8 monic preparation stability checks under a T^(kλ) perturbation. All PASS. Synthetic zero/nonzero cases only; the finite signed formula is conditional on the actual golden branch.

**Independent audit.** Complete §44.1–5 mathematical proof and exact replay independently PASS. See [experiments #4177](https://github.com/the-omega-institute/trureturing-experiments/pull/4177). Actual conditional signed readout and complete maximal abelian classification; synthetic controls only, no actual WSS-prime or native Lean claim.

## 追加锚（本行以下为增补区）
