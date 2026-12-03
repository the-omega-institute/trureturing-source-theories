# UC Charlie-source statistical projections

This mathematical continuation of [UC separable source noise and Gaussian testing](UC_SEPARABLE_SOURCE_NOISE_AND_GAUSSIAN_TESTING.md), published in [Theory PR #261](https://github.com/the-omega-institute/trureturing-source-theories/pull/261) at `13a87fa069764d439773a137d8847719e3cc3e75`, studies a specified proper subclass of its classical observational model. The antecedents are [Requests #1303](https://github.com/the-omega-institute/trureturing-requests/issues/1303), especially the [original exact fixture](https://github.com/the-omega-institute/trureturing-requests/issues/1303#issuecomment-7362467335), and Sihag–Patra–Pan, [arXiv:2612.00261v1](https://arxiv.org/html/2612.00261v1), Eq. (4), Theorem 1/Eq. (7), Appendix B and §IX. The external paper supplies the network setting; the projection and testing statements below are derived here for the class actually defined below. They do not address the distinct unflagged $2\times2$ source construction.

The supplied derivations are `statistical-projections-charlie-source-only.txt`, `charlie-source-reverse-kl-ising.txt`, `charlie-source-chernoff-exponent.txt` and `charlie-source-chernoff-symmetric.txt` (2026-12-03). Codex assembled and checked their mathematical arguments and recomputed the physical fixture. The auxiliary Pro answer supplies the induced norm formula and the fixed-parameter nonuniqueness example in §5; its attempted universal uniqueness argument is explicitly withdrawn in its own §8 and is not used. These are ordinary mathematical proofs and finite calculations; formalization status belongs to the main repository's ledger. Intake uses `generic-v1`; published bytes and numbering are preserved, with subsequent additions or linked corrections after the append anchor.

## 1. The observed class and its exact capacities

Let $\mathcal U$ denote the full binary independent-source class of the previous volume. Define $\mathcal C\subseteq\mathcal U$ by

$$
Q(a,b,c)=\gamma_c\int A(a\mid b,\alpha)B(b\mid\alpha,c)\,d\lambda(\alpha),
\qquad \gamma_0+\gamma_1=1.
$$

Here the left source $\alpha$ and right binary source label $c$ are independent; Charlie returns $c$ for both values of $b$. Alice and Bob may randomize, and latent alphabets are unrestricted. Extra right-source randomness conditional on $c$ is absorbed into Bob's response by independence. All probability laws are normalized, null laws may have zeros, logarithms are natural, and $0\log0=0$ with the usual infinite-KL convention. Unless a fixed marginal is explicitly imposed, every observed probability may vary in a projection onto $\mathcal C$.

**Theorem 1.1 (Necessity and sufficiency for Charlie returning his source).** Put $i=(b,a)$ and $f(i)=(b,1-a)$. If both Charlie marginal masses are positive, a law $Q$ belongs to $\mathcal C$ exactly when

$$
Q(i\mid C=0)+Q(f(i)\mid C=1)\le1\quad\text{for all four }i.
$$

Including zero marginal masses, the equivalent closed description is

$$
Q(i,0)Q(f(i),1)\le
[Q(C=0)-Q(i,0)][Q(C=1)-Q(f(i),1)]\quad\text{for all }i.
$$

Proof. For necessity presample Alice's answers at both inputs using an independent seed in the left source. Conditional on that source, presample Bob's answer separately for $c=0,1$. This produces two potentials $(b_0,a_0),(b_1,a_1)$ whose laws are the observed conditional laws. Equal $b$ forces equal $a$, since both use the same Alice table. Each forbidden pair $i,f(i)$ is therefore disjoint, giving the inequalities.

For sufficiency couple the two conditional laws on $K_{4,4}$ minus the matching $i\leftrightarrow f(i)$. The singleton weighted Hall conditions are precisely the four inequalities. Every set of two or more left vertices has all four right vertices as neighbors, so its Hall condition follows from normalization. Finite transport gives a coupling on compatible pairs. Sample this pair at the left source independently of Charlie's label with law $\gamma$. Bob uses $b_c$ and the compatible potentials specify Alice's table, with an arbitrary value at an unused input. This attains $Q$. If one Charlie mass is zero, sample the sole slice's $(b,a)$ at the left source and fill the unused Alice input arbitrarily; every such slice is attainable. Multiplying the positive-marginal inequalities gives the homogeneous formulas, which become tautologies for a zero row. Thus they describe the same closed class. The four conditional left sides sum to two, so at most one can exceed one.

## 2. Aggregation, attained lifts and statistical distances

Fix $P\notin\mathcal C$ and its unique offending $i$. Aggregate into

$$
M=\begin{pmatrix}r&A\\B&t\end{pmatrix},\qquad
r=P(i,0),\quad A=P(C=0)-r,\quad
t=P(f(i),1),\quad B=P(C=1)-t,
\qquad \Delta=rt-AB>0.
$$

The rows are Charlie's labels; each row's offending cell is a singleton fiber, and its other three cells form the complementary fiber. In particular $r,t>0$. This is an observed four-cell aggregation, not a claim that the physical sources are two dimensional.

**Lemma 2.1 (Boundary lift with equality in aggregation).** Every $Q\in\mathcal C$ aggregates to a normalized table $N$ with $\det N\le0$. Every nonnegative normalized table with $\det N=0$ lifts to $\mathcal C$. The lift using $P$'s conditional distribution inside each positive-mass fiber attains equality in the aggregation bounds for TV, $D(P\|Q)$ and $H^2(P,Q)=1-\sum_x\sqrt{P_xQ_x}$. If $P$ is positive, it also preserves $D(Q\|P)$ and every affinity $\sum_xP_x^zQ_x^{1-z}$, $0<z<1$.

Proof. Necessity is the offending inequality in Theorem 1.1. A determinant-zero table is a product of its row and column marginals. With positive row masses its offending conditional sum equals one. The other three conditional sums are nonnegative and total one, hence each is at most one regardless of how the complementary fibers are filled. A zero row is covered by the degenerate case of Theorem 1.1. For a positive-$P$ fiber of mass $M_j$ set $Q_x=N_jP_x/M_j$. On a zero-$P$ fiber choose any conditional law. Direct substitution gives equality for the stated quantities, including the standard zero and infinite-cost conventions for forward KL. Aggregation bounds follow respectively from the triangle inequality, log-sum and Cauchy–Schwarz (or Hölder for general affinities). For positive $P$, equality in conditional KL or strict Hölder determines these fiber conditionals uniquely whenever $N_j>0$.

**Theorem 2.2 (Sharp TV with free or fixed Charlie marginal).** Set $a=\min(r,t)$, $b=\max(r,t)$, $c=\min(A,B)$, $d=\max(A,B)$. Then

$$
\inf_{Q\in\mathcal C}\operatorname{TV}(P,Q)=
\begin{cases}
\Delta/(b+d),&\Delta/(b+d)\le d-c,\\
2\sqrt b-1+a-b,&\Delta/(b+d)>d-c.
\end{cases}
$$

If $m=P(C=0)$ is required to stay fixed, the answer is instead $\Delta/\max(m,1-m)$. Both infima are attained in the eight-cell class.

Proof. At table TV cost at most $\delta\le a$, total downward changes of the diagonal entries are at most $\delta$. Their product is at least $b(a-\delta)$: for reductions $e,f$ of $a,b$, expand $(a-e)(b-f)\ge ab-b(e+f)$. Total upward changes of the off-diagonals are at most $\delta$, so their product is at most

$$
H(\delta)=\begin{cases}d(c+\delta),&\delta\le d-c,\\(c+d+\delta)^2/4,&\delta\ge d-c.\end{cases}
$$

Attain both bounds simultaneously by removing $\delta$ from the smaller diagonal and adding it first to the smaller off-diagonal until equality, then equally to both. The continuous strictly increasing function $H(\delta)-b(a-\delta)$ is negative at zero and positive at $a$. Its unique zero gives the closest table with nonpositive determinant and has determinant zero. Solving in the two regimes gives the displayed formula, using $a+b+c+d=1$ in the second regime. Lemma 2.1 supplies the attained lift.

For fixed $m$, let $x=r-N_{00}$ and $y=t-N_{11}$. The constraint is $x/m+y/(1-m)\ge\Delta/[m(1-m)]$. Rowwise TV is at least $|x|+|y|$, so its cost is at least $\Delta/\max(m,1-m)$. Put the entire conditional correction into the row with smaller mass, transferring it from the offending cell to its complementary fiber. This is feasible because the required conditional decrease $r/m+t/(1-m)-1$ is at most either offending conditional probability. The corrected sum is one, so all other capacities hold by Lemma 2.1. This construction keeps the marginal and attains the bound.

**Theorem 2.3 (Positive forward KL and Hellinger projections).** For the same $P\notin\mathcal C$,

$$
\begin{aligned}
\inf_{Q\in\mathcal C}D(P\|Q)&=I_M(\mathrm{row};\mathrm{column}),\\
\inf_{Q\in\mathcal C}H^2(P,Q)&=
1-\sqrt{\frac{1+\sqrt{1-4(\sqrt{rt}-\sqrt{AB})^2}}2}.
\end{aligned}
$$

Both are strictly positive and attained. The forward-KL aggregate is uniquely the product of $M$'s marginals; its eight-cell lift is unique when $P$ is positive. For $P\in\mathcal C$ all three distances are zero.

Proof. A finite-cost determinant-negative table can be moved toward $M$ until the first determinant-zero point, decreasing the cost by convexity in the null table and its zero value at $M$. For a product table $uv^{\mathsf T}$ the KL decomposition is

$$
D(M\|uv^{\mathsf T})=I_M+D(M_{\rm row}\|u)+D(M_{\rm col}\|v).
$$

Both marginals of $M$ are positive since $r,t>0$. The decomposition gives the optimum and uniqueness. For Hellinger the product affinity is $U^{\mathsf T}SV$ with $S_{ij}=\sqrt{M_{ij}}$, $U_i=\sqrt{u_i}$, $V_j=\sqrt{v_j}$, and $\|U\|_2=\|V\|_2=1$. Taking coordinatewise absolute values cannot decrease a nonnegative matrix's bilinear form, so the optimum is its largest singular value. Its squared singular values sum to one and have product $(\sqrt{rt}-\sqrt{AB})^2$, giving the formula. Positive determinant excludes independence and makes both distances positive. All optimizers lift with equality by Lemma 2.1.

## 3. Exact strict separation in the original physical family

**Proposition 3.1 (A full-classical law at positive distance from the smaller class).** Keep exactly the three-label left source, depolarized Bell right source, Alice tables, separable Bob projections and fixed Charlie effects of the previous volume, Proposition 1.1. At $u=1/8$, visibility $v=1$ and $s=7v/10=7/10$, the eight probabilities in order $000,001,010,011,100,101,110,111$ are

$$
P=\frac1{320}(17,3,34,6,3,17,120,120).
$$

This law belongs to $\mathcal U$ but not $\mathcal C$. Its offending pair is $(b,a)=(1,0)$ for $c=0$ and $(1,1)$ for $c=1$, and

$$
M=\frac1{160}\begin{pmatrix}17&70\\13&60\end{pmatrix},\quad
\Delta=\frac{11}{2560},\quad m=\frac{87}{160},\quad n=M_{\rm col}(0)=\frac3{16}.
$$

The exact TV distances, with free and fixed Charlie marginal respectively, are $11/2080$ and $11/1392$. The forward-KL and squared Hellinger distances are the strictly positive values of Theorem 2.3 for this $M$.

Proof. The original family has $k=u(1+s)/4$, $l=u(1-s)/4$, $d_c=1/2-u$ and tables $P(a,0,c)=\left(\begin{smallmatrix}k&l\\l&k\end{smallmatrix}\right)$, $P(a,1,c)=\left(\begin{smallmatrix}2k&2l\\d_c&d_c\end{smallmatrix}\right)$. These give the displayed probabilities directly. In the previous volume's witness notation, $D^2=2809/25600$, $D=53/160$ and $W=19/25600>0$. Its Theorem 3.1 gives full-classical attainment; indeed $1/8>16660/167157$. The positive determinant proves exclusion from $\mathcal C$ independently of that full-classical construction.

For free marginal, $\Delta/(b+d)=11/2080<d-c=57/160$. Transfer this amount from $r$ to $B$, obtaining

$$
N_{\rm free}=\begin{pmatrix}21/208&7/16\\9/104&3/8\end{pmatrix}.
$$

It has zero determinant and first-row mass $7/13$, different from $87/160$. For fixed marginal transfer $11/1392$ from $t$ to $B$, obtaining

$$
N_{\rm fixed}=\begin{pmatrix}17/160&7/16\\1241/13920&511/1392\end{pmatrix}.
$$

Both tables lift as in Lemma 2.1. The forward-KL product table is $\frac1{2560}\left(\begin{smallmatrix}261&1131\\219&949\end{smallmatrix}\right)$, which also keeps the Charlie marginal. In particular the exact positive KL distance is

$$
\frac1{160}\left(17\log\frac{272}{261}+70\log\frac{1120}{1131}
+13\log\frac{208}{219}+60\log\frac{960}{949}\right),
$$

and the exact positive Hellinger value is Theorem 2.3 with $\sqrt{rt}-\sqrt{AB}=(\sqrt{1020}-\sqrt{910})/160$. This is a strict observable separation of the two classical classes for the original physical construction.

The following rational calculation recomputes the fixture from the Bell trace identity, rather than taking its eight-cell table as input. Here $X,Z$ are Pauli matrices and the weights and response tables are the original ones. It checks this finite fixture and its attained table distances.

```python
from fractions import Fraction as F
I = ((F(1), F(0)), (F(0), F(1)))
X = ((F(0), F(1)), (F(1), F(0)))
Z = ((F(1), F(0)), (F(0), F(-1)))
zero = ((F(0), F(0)), (F(0), F(0)))
def combine(A, B, a=F(1), b=F(1)):
    return tuple(tuple(a*A[i][j]+b*B[i][j] for j in range(2)) for i in range(2))
H0 = (combine(I, X, F(1,2), F(1,2)),
      combine(I, Z, F(1,2), F(1,2)), zero)
O = (combine(X, Z, F(7,10), F(-7,10)),
     combine(X, Z, F(-7,10), F(-7,10)))
weights = (F(1,8), F(1,8), F(3,4))
alice = ((0,0), (1,0), (0,1))
P = {(a,b,c): F(0) for a in range(2) for b in range(2) for c in range(2)}
for x, w in enumerate(weights):
    for b in range(2):
        H = H0[x] if b == 0 else combine(I, H0[x], F(1), F(-1))
        for c in range(2):
            C = combine(I, O[b], F(1,2), F((-1)**c,2))
            # <Phi+|H tensor C|Phi+> = Tr(H^T C)/2.
            P[alice[x][b],b,c] += w*sum(H[i][j]*C[i][j] for i in range(2) for j in range(2))/2
assert [P[k] for k in sorted(P)] == [F(x,320) for x in (17,3,34,6,3,17,120,120)]
r, t = P[0,1,0], P[1,1,1]
m = sum(p for (a,b,c),p in P.items() if c == 0)
A, B = m-r, 1-m-t
M = (r,A,B,t)
delta = r*t-A*B
assert delta == F(11,2560) and m == F(87,160)
dfree, dfixed = delta/(t+A), delta/max(m,1-m)
assert (dfree,dfixed) == (F(11,2080),F(11,1392))
for N, cost in (((r-dfree,A,B+dfree,t),dfree),
                ((r,A,B+dfixed,t-dfixed),dfixed)):
    assert sum(N) == 1 and min(N) >= 0 and N[0]*N[3] == N[1]*N[2]
    assert sum(abs(p-q) for p,q in zip(M,N))/2 == cost
s, u = F(7,10), F(1,8)
Bs = (4-3*s+s*s)/(1+s)
D2 = F(1,4)-(1+3*s)*u/2+(s+3)**2*u*u/4
assert D2 == F(53,160)**2
assert 2*P[0,0,0]*(F(53,160)-F(1,2)+Bs*u) == F(19,25600)
print("EXACT_UC_PROJECTION_FIXTURE_PASSED")
```

## 4. Reverse KL and its different symmetry transition

**Theorem 4.1 (Reverse KL as a two-spin product free energy).** Assume $P$ is positive on all eight cells and outside $\mathcal C$. For its offending aggregate define

$$
J=\tfrac14\log\frac{rt}{AB}>0,\quad
h=\tfrac14\log\frac{rA}{Bt},\quad
k=\tfrac14\log\frac{rB}{At},\qquad
M_{xy}=\frac{e^{Jxy+hx+ky}}{Z},\quad x,y\in\{+1,-1\}.
$$

Then, with $\phi(m)=\frac{1+m}2\log(1+m)+\frac{1-m}2\log(1-m)$,

$$
\inf_{Q\in\mathcal C}D(Q\|P)
=\log(Z/4)+\min_{m,n\in[-1,1]}
[\phi(m)+\phi(n)-Jmn-hm-kn].
$$

All minimizers are interior and obey $m=\tanh(h+Jn)$, $n=\tanh(k+Jm)$. If $J<1$, the aggregate and its eight-cell lift are unique; simultaneous iteration converges from any initial means with sup-norm error at most $J^l$ times its initial error after $l$ steps.

Proof. Reverse KL decreases under aggregation. Convexity in its first argument moves any determinant-negative table toward $M$ until the first zero determinant with strictly smaller cost. Lemma 2.1 lifts every product with equality, so minimizing over products is exact, including initially allowed zero entries in $Q$. A product with means $m,n$ has entropy contribution $\phi(m)+\phi(n)-2\log2$ and mean log-density $Jmn+hm+kn-\log Z$, giving the formula. Infinite endpoint derivatives of $\phi$ exclude boundary minimizers for finite fields. Differentiating gives the two equations. Since $\phi''(m)=1/(1-m^2)$, the Hessian is bounded below by $(1-J)I$. The simultaneous update is a sup-norm contraction with constant at most $J$. Strict convexity and conditional KL equality give both uniqueness assertions and the contraction estimate.

For the original physical family, throughout its $\mathcal C$-violating branch,

$$
r=\frac{u(1+s)}2,\quad A=\frac{1-u}2,\quad
B=\frac{u(2-s)}2,\quad t=\frac{1-2u}2,\quad
\Delta=\frac{u(2s-1-3su)}4.
$$

Consequently $1<rt/(AB)=[(1+s)/(2-s)][(1-2u)/(1-u)]<17/13$ for $0<u<1/2$, $0\le s\le7/10$. Thus $J<\frac14\log(17/13)<1$ uniformly, including arbitrarily small positive $u$. This projects onto all of $\mathcal C$, not onto a restricted physical subfamily.

**Proposition 4.2 (Reverse-KL splitting at $J=1$).** In the unrestricted eight-cell observation space, lift

$$
M_{xy}=\frac{e^{Jxy}}{4\cosh J},\qquad J>0,
$$

using uniform conditionals on each three-cell fiber. It gives a positive $P\notin\mathcal C$. For $0<J\le1$ its reverse-KL projection is uniquely the uniform product; for $J>1$ it has exactly two, with equal row and column means $\pm m_J$, where $\operatorname{atanh}(m_J)=Jm_J$ and $0<m_J<1$. Each lifts to a different member of $\mathcal C$, whereas forward KL stays unique.

Proof. The offending conditional sum is $1+\tanh J$; each other matched sum is $(1-\tanh J)/3<1$. Here $h=k=0$ and $-Jmn\ge-J(m^2+n^2)/2$, with equality precisely at $m=n$. The minimization reduces to two copies of $\phi(m)-Jm^2/2$. The ratio $\operatorname{atanh}(m)/m$ increases strictly from one to infinity, by its positive power series. For $J\le1$ zero is the sole minimum, including equality; for $J>1$ zero is a maximum and the two roots $\pm m_J$ are the only minima. Lemma 2.1 and positive conditional KL equality complete the lift and uniqueness statements. This example is not asserted to lie in the original physical family.

## 5. Fixed unknown iid testing, exact exponent and saddle criteria

In this section $P>0$ and $P\notin\mathcal C$. A randomized test $T_n$ accepts $P$ with probability $T_n(x^n)$. The experiment has alternative $P^{\otimes n}$ and null $\{Q^{\otimes n}:Q\in\mathcal C\}$: one unknown $Q$ generates all observations. Define

$$
R_n=\inf_{T_n}\max\left\{\mathbb E_{P^{\otimes n}}(1-T_n),\
\sup_{Q\in\mathcal C}\mathbb E_{Q^{\otimes n}}T_n\right\},\quad
A(z;P,Q)=\sum_xP_x^zQ_x^{1-z},\quad
C(P,Q)=-\log\inf_{0<z<1}A(z;P,Q).
$$

For a null law with zeros, $A(0+;P,Q)=1$ and $A(1-;P,Q)=P(\operatorname{supp}Q)$, not necessarily one. Endpoint values below always mean these one-sided limits. In particular an infimum for a fixed $Q$ may occur only at an endpoint.

**Theorem 5.1 (Exact composite iid type exponent and attained reduction).** The limit exists and equals

$$
E(P):=\lim_{n\to\infty}-\frac1n\log R_n
=\min_{Q\in\mathcal C}C(P,Q)
=\min_{u,v\in\Delta_2}C(M,uv^{\mathsf T})>0.
$$

The maximum and sum risks have the same exponent. An empirical-type test on the four aggregate outcomes attains it; the null in that test is all tables with nonpositive determinant. Every minimizing product lifts to an attained least-favorable law in $\mathcal C$.

Proof. For the eight-cell test, accept $P$ on types $\nu$ satisfying $D(\nu\|P)<d(\nu):=\inf_{Q\in\mathcal C}D(\nu\|Q)$. Each error type under either hypothesis has exponent at least

$$
E_0=\inf_\nu\max\{D(\nu\|P),d(\nu)\}
=\inf_{Q\in\mathcal C}\inf_\nu\max\{D(\nu\|P),D(\nu\|Q)\}
=\inf_{Q\in\mathcal C}C(P,Q).
$$

The middle equality uses that maximum with a fixed number commutes with an infimum, followed by commuting the two infima. For the last equality restrict $\nu$ to $\operatorname{supp}Q$ and write the maximum as $\sup_{0\le z\le1}[zD(\nu\|P)+(1-z)D(\nu\|Q)]$. Finite-dimensional convex minimax and entropy minimization give $-\log\sum_{\operatorname{supp}Q}P^zQ^{1-z}$, with the stated endpoints. There are at most $(n+1)^8$ types, hence both uniform errors are at most $(n+1)^8e^{-nE_0}$. Conversely every fixed $Q$ gives the ordinary binary Chernoff lower bound on achievable risk exponent. This proves the limit. Sum and maximum differ by at most a factor two.

Hölder within fibers gives $C(P,Q)\ge C(M,N)$. A determinant-negative $N$ can be moved along its segment toward $M$ to a determinant-zero table. Concavity of every affinity in $N$, and $A(z;M,M)=1\ge A(z;M,N)$, improve all $z$ simultaneously, so Chernoff information does not increase. Every determinant-zero table is a product and its lift preserves every affinity by Lemma 2.1. Thus the reduction is exact. Lower semicontinuity of the supremum of the continuous interior-$z$ costs on the compact product family gives attainment. At $z=1/2$ the maximal affinity is strictly below one on that compact family, proving positivity. Applying the same type argument to the closed aggregate null $\det N\le0$, with at most $(n+1)^4$ types, proves the asserted four-cell test.

**Proposition 5.2 (Induced norm and a conditional interchange criterion).** Write $W_z=M^{\circ z}$ for entrywise powers, $p=1/(1-z)$, $q=1/z$, and

$$
F(z)=\max_{u,v\in\Delta_2}A(z;M,uv^{\mathsf T})
=\|W_z\|_{\ell_p^2\to\ell_q^2},\qquad 0<z<1.
$$

This is also the maximal affinity over $\det N\le0$. The exact general formula, without an interchange assumption, is

$$
E(P)=-\log\max_{u,v}\inf_{0<z<1}A(z;M,uv^{\mathsf T}).
$$

The envelope $F$ is strictly convex in the interior, has endpoint limits one, and has a unique interior minimizer $z_*$. If some maximizing product $R_*$ at $z_*$ has $\partial_z A(z_*;M,R_*)=0$, then it forms the saddle

$$
A(z_*;M,N)\le A(z_*;M,R_*)\le A(z;M,R_*)
\quad(\det N\le0,\ 0<z<1),
$$

and $E(P)=-\log F(z_*)$. Uniqueness of the maximizing product at $z_*$ is a sufficient condition for that derivative criterion.

Proof. Substitute $x_i=u_i^{1-z}$, $y_j=v_j^{1-z}$, so $\|x\|_p=\|y\|_p=1$ and the affinity is $x^{\mathsf T}W_zy$. Duality gives the norm formula; absolute values show that restricting to nonnegative vectors loses nothing. The determinant reduction is the simultaneous segment argument in Theorem 5.1. Every fixed-$z$ maximizing product is positive: adding a small missing coordinate gives a gain of order $\epsilon^{1-z}$ against normalization loss of order $\epsilon$. For strict convexity choose a maximizing product at an interior convex combination of two parameters. It is positive and differs from $M$, so its own sum of exponentials has strictly positive second derivative, giving the strict convexity inequality for $F$. Hölder gives $F(z)<1$ inside, and any positive product bounds its endpoint limits below by one; the upper bound is one. Therefore $z_*$ is unique and interior. A zero derivative makes $z_*$ minimize the convex fixed-$R_*$ affinity, proving the saddle and interchange. If the maximizer at $z_*$ is unique, compactness forces every sequence of maximizing products at parameters tending to $z_*$ to converge to it. The difference-quotient bounds then identify the envelope derivative at $z_*$ with its partial derivative. That partial derivative extends continuously to product boundary points on compact interior $z$ intervals because $q^{1-z}\log q\to0$. Thus $F'(z_*)=0$ proves the sufficient condition.

**Theorem 5.3 (Asymmetric weak-coupling saddle and failure of a single likelihood ratio).** If $0<J\le1$, the saddle of Proposition 5.2 exists with a unique $R_*$ and a unique eight-cell least-favorable law. For the original physical violating branch this always applies. Nonetheless the likelihood-ratio test against that single law at threshold one can have worst null error equal to one for every sample size.

Proof. For fixed $z$, holding one product marginal fixed gives the unique best response $u_i\propto(\sum_jM_{ij}^zv_j^{1-z})^{1/z}$, and similarly for $v$. In log odds $x=\log(u_0/u_1)$, $y=\log(v_0/v_1)$ the simultaneous updates are

$$
x'=\frac1z\log\frac{r^ze^{(1-z)y}+A^z}{B^ze^{(1-z)y}+t^z},\qquad
y'=\frac1z\log\frac{r^ze^{(1-z)x}+B^z}{A^ze^{(1-z)x}+t^z}.
$$

For positive $a,b,c,d$ with $ad>bc$, the maximal derivative of $\log[(ae^s+b)/(ce^s+d)]$ is $(\sqrt{ad}-\sqrt{bc})/(\sqrt{ad}+\sqrt{bc})$, attained at $e^s=\sqrt{bd/(ac)}$. Thus each update has Lipschitz constant

$$
L_z=\frac{1-z}{z}\tanh(zJ)<(1-z)J\le1-z<1.
$$

A positive global maximizing pair exists and is a fixed point; contraction on finite log odds gives uniqueness and geometric convergence from any starting point. The envelope criterion now gives the saddle. More generally $L_{z_*}<1$ alone suffices at the envelope minimizer, even if $J>1$. A determinant-negative table improves strictly on the segment at $z_*$ and cannot maximize there. Any least-favorable table must maximize this same affinity, so the aggregate is unique; strict Hölder inside positive fibers gives the unique lift. The physical bound in §4 makes the contraction factor uniformly at most $\frac14\log(17/13)$ over its entire violated branch.

For the likelihood-ratio assertion choose an aggregate cell $j$ with $M_j>R_{*,j}$, which exists since $M\ne R_*$. The point mass on that aggregate cell has zero determinant and lifts to $\mathcal C$ with $P$'s conditionals. Under this fixed iid null the full likelihood ratio is $(M_j/R_{*,j})^n>1$ with probability one. Hence that single-pair test accepts $P$ surely. The uniform exponent is attained by the type test, not certified by a uniform error bound for this likelihood-ratio rule.

**Proposition 5.4 (Positive fixed-$z$ nonuniqueness).** Let $M=\left(\begin{smallmatrix}499/1000&1/1000\\1/1000&499/1000\end{smallmatrix}\right)$ and $z=1/3$. Then the fixed-$z$ affinity has at least two distinct maximizing products, although $M$ is positive with positive determinant. This table lifts using uniform three-cell conditionals to a positive eight-cell input outside $\mathcal C$.

Proof. Put $a=(499/1000)^{1/3}<4/5$, $b=1/10$, so $W=\left(\begin{smallmatrix}a&b\\b&a\end{smallmatrix}\right)$, $p=3/2$, $q=3$. For $y=(1,0)$ the norm objective $\|Wy\|_3$ is $2^{-1/3}$. The unique swap-invariant unit vector $y=(2^{-2/3},2^{-2/3})$ has value $2^{-1/3}(a+b)<2^{-1/3}$. Compactness gives a maximizer; it is not swap invariant, so its swap is a distinct maximizer. Optimizing $x$ for a given $y$ is unique by Hölder, so these give distinct products (indeed interior ones). The lift follows as in Proposition 4.2. This refutes universal fixed-$z$ uniqueness; it does not by itself refute interchange at the minimizing $z$. Strict positivity or a nonlinear Perron argument without an additional contraction condition cannot supply the missing universal claim.

The statistical distinction is essential. Every eight-cell point mass belongs to $\mathcal C$, hence $\operatorname{conv}(\mathcal C)$ is the whole observation simplex. If the null may independently redraw a point-mass law for each observation with weights $P_x$, it produces exactly $P^{\otimes n}$ and no positive testing exponent is possible. This differs from selecting one unknown $Q\in\mathcal C$ once and retaining that same law for all iid observations, as required in Theorem 5.1. A prior mixture of fixed laws $Q^{\otimes n}$ also must not be replaced by the product of their one-observation mixture.

## 6. Symmetric Chernoff saddle beyond contraction

**Theorem 6.1 (Symmetric Chernoff transition).** For the positive symmetric aggregate $M_{xy}=e^{Jxy}/(4\cosh J)$, $J>0$, and its positive eight-cell lift of Proposition 4.2, an affinity saddle exists for every $J$. Define

$$
L(J)=\frac{\log\cosh J}{J},\qquad z_0(J)=\frac{\operatorname{atanh}L(J)}{J}.
$$

For $J>1$ let $z_c(J)\in(0,1/2)$ be the unique positive solution of $e^{-2Jz_c}=1-2z_c$. There is one transition $J_{\rm crit}>1$, characterized by $z_0(J_{\rm crit})=z_c(J_{\rm crit})$. Up to and including this transition the least-favorable product is uniquely uniform. Above it there are exactly two, with equal row and column means of opposite signs. Each lifts to a distinct least-favorable member of $\mathcal C$ and attains the fixed unknown iid exponent in Theorem 5.1. Reverse KL already splits for every $J>1$; the two criteria are different.

Proof. Put $\beta=1-z$, $a=e^J/(4\cosh J)$, $b=e^{-J}/(4\cosh J)$, $d=a^z$, $o=b^z$. The matrix $M^{\circ z}$ is positive definite since $d>o$. Cauchy–Schwarz in its inner product bounds a product affinity by the geometric mean of the two diagonal affinities. Equality forces proportional marginal-power vectors and hence equal normalized marginals. Thus all maximizing products have $u=v=(p,1-p)$, and maximize

$$
G_z(p)=d[p^{2\beta}+(1-p)^{2\beta}]+2o[p(1-p)]^\beta.
$$

The maxima are interior because an endpoint perturbation gains a positive order-$\epsilon^\beta$ term against order-$\epsilon$ loss. If $z\ge1/2$, concavity of the first term and strict concavity of the second give the unique maximum $p=1/2$. For $0<z<1/2$ and $p>1/2$, differentiation gives the sign of $G_z'(p)$ as the sign of

$$
\frac{\sinh((1-2z)x)}{\sinh x}-e^{-2Jz},\qquad x=\tfrac12\log\frac p{1-p}.
$$

For $0<k<1$, $\sinh(kx)/\sinh x$ decreases strictly from $k$ to zero: its log derivative is $k\coth(kx)-\coth x<0$, since $y\coth y$ increases by $\sinh y\cosh y>y$. Hence the sole maximum is uniform if $e^{-2Jz}\ge1-2z$, including equality; otherwise there are exactly two, $p,1-p$, with $x>0$ the unique root of the displayed equation. For $J\le1$ the uniform case holds for all $z$. For $J>1$, strict convexity of $e^{-2Jz}-1+2z$, its negative derivative at zero and positive value at $1/2$ prove that splitting occurs exactly at $0<z<z_c$.

The envelope $F(z)=\max_pG_z(p)$ is strictly convex with endpoint limits one by Proposition 5.2. At each $z$ all its maximizers have the same partial $z$ derivative: either there is one, or the two are related by $p\leftrightarrow1-p$. Compactness and the difference-quotient envelope bounds therefore make $F$ differentiable even in the split region. At its unique interior minimum $z_*$ each maximizing product has zero partial derivative and hence is a saddle. Conversely every least-favorable product must maximize at $z_*$, so the above list is exhaustive.

The uniform product affinity is $g(z)=\cosh(Jz)/(\cosh J)^z$, whose unique minimum is $z_0$. If $J\le1$, or $J>1$ and $z_0\ge z_c$, then $F\ge g$ with equality at $z_0$, so $z_*=z_0$ and the least-favorable law is uniquely uniform. If $z_0<z_c$, then $F'(z_c)=g'(z_c)>0$, whence $z_*<z_c$ and there are exactly two. Equivalently the split condition is

$$
\frac{\operatorname{atanh}L(J)}J<\frac{L(J)}{1+L(J)}.
$$

Indeed $e^{-2Jz_0}=(1-L)/(1+L)$, and the negative-sign interval of $e^{-2Jz}-1+2z$ is $(0,z_c)$.

Finally $z_c$ increases strictly from zero to $1/2$ as $J$ increases from one to infinity: increasing $J$ decreases the defining function at every positive $z$. In contrast $z_0$ decreases strictly. For $\lambda>1$, $T(x)=\tanh(\lambda\operatorname{atanh}x)$ is strictly concave on $(0,1)$, because $T'>0$ and $(\log T')'=2(x-\lambda T(x))/(1-x^2)<0$. The identity $L(J)=\int_0^1\tanh(Jt)\,dt$ and strict Jensen give $L(\lambda J)<T(L(J))$, hence $z_0(\lambda J)<z_0(J)$. Also $1-L(J)\sim(\log2)/J$, so $z_0\to0$. These limits prove existence and uniqueness of $J_{\rm crit}>1$. At equality the uniform fixed-$z$ maximum is still unique. This transition concerns unrestricted observed inputs; the original physical family stays in the weak-coupling region.

## 7. Fisher geometry and the cubic Chernoff coefficient

**Proposition 7.1 (Interior local expansions with attained lifts).** Let $m,n\in(0,1)$ be the first row and column masses of $M$, let $M_0=M_{\rm row}M_{\rm col}^{\mathsf T}$, and write

$$
M=M_0+\Delta S,\quad S=\begin{pmatrix}1&-1\\-1&1\end{pmatrix},\quad
A_2=\sum_{ij}\frac1{(M_0)_{ij}}=\frac1{m(1-m)n(1-n)},\quad
A_3=\sum_{ij}\frac{S_{ij}}{(M_0)_{ij}^2},\quad
\frac{A_3}{A_2}=(1-2m)(1-2n)A_2.
$$

As $\Delta\downarrow0$, uniformly on compact interior sets of margins,

$$
\begin{aligned}
\inf_{Q\in\mathcal C}D(P\|Q)&=\tfrac12A_2\Delta^2+O(\Delta^3),\\
\inf_{Q\in\mathcal C}H^2(P,Q)&=\tfrac18A_2\Delta^2+O(\Delta^3),\\
z_*&=\tfrac12+\frac{A_3}{24A_2}\Delta+O(\Delta^2),\\
E(P)&=\tfrac18A_2\Delta^2-\tfrac1{16}A_3\Delta^3+O(\Delta^4).
\end{aligned}
$$

Here $P$ is any positive eight-cell lift with this offending aggregate, and $E$ is for the fixed unknown iid null. All distances and the exponent have the attained reductions proved above.

Proof. The exact identity $M-M_0=\Delta S$ follows by expanding a normalized $2\times2$ determinant. Taylor expansion of forward KL gives its quadratic term. Also $\sqrt{rt}-\sqrt{AB}=\Delta/(\sqrt{rt}+\sqrt{AB})$; substitution into Theorem 2.3 gives the Hellinger coefficient. The signed direction has zero row and column sums, and is Fisher-orthogonal to tangent directions of the product family.

For the remaining terms, at $\Delta=0$ the log-odds best responses in Theorem 5.3 are constant in the other marginal. Their first $\Delta$ derivatives at the original margins vanish, since the first variation of $\sum_jM_{ij}^zv_j^{1-z}$ is proportional to $\sum_jS_{ij}=0$, and likewise for columns. The analytic implicit function theorem therefore puts the maximizing product's pair of first-coordinate masses at $(m,n)+O(\Delta^2)$, with the same bound after $z$ differentiation on compact interior parameter intervals. The affinity gradient along the product family at $M_0$ is also $O(\Delta^2)$, so optimization improves $A(z;M,M_0)$ only by $O(\Delta^4)$, including its $z$ derivative. Taylor expansion gives

$$
A(z;M,M_0)=1+\frac{z(z-1)}2A_2\Delta^2
+\frac{z(z-1)(z-2)}6A_3\Delta^3+O(\Delta^4).
$$

This last remainder is uniform even for $0\le z\le1$. Since $F\ge A(z;M,M_0)$ and equality holds to the displayed order at $z=1/2$, its minimizing parameter has $z(1-z)\ge1/4-O(\Delta)$, hence tends to $1/2$ and is interior. Now $F'(z_*)=0$ and the derivative of $z(z-1)(z-2)/6$ at $1/2$ is $-1/24$, giving the expansion for $z_*$. Substituting into $-\log F$ gives $A_2\Delta^2/8-A_3\Delta^3/16+O(\Delta^4)$. The quadratic coefficient is the Fisher metric in the normal direction; the tilt's first correction and the cubic exponent record asymmetry of the margins.

For the original violated branch, $\Delta=u(2s-1-3su)/4$. Near a transverse positive $\mathcal C$ boundary, TV is linear in the visibility or weight gap while KL, squared Hellinger and the symmetric iid exponent are quadratic. This interior statement does not assert uniformity as $u\to0$ or at another zero-probability boundary.

## 8. Outstanding scope

For a general positive asymmetric aggregate with $J>1$, outside the contraction criterion $L_{z_*}<1$ or the explicit zero-derivative saddle criterion, existence of a common affinity saddle remains open here. The exact type exponent and the product max-inf formula in Theorem 5.1 and Proposition 5.2 do not depend on resolving that question. The fixed-$z$ norm formula, or the nonuniqueness example, alone proves neither unconditional interchange nor its failure. The symmetric theorem resolves only its stated specialization. None of these source-only projection statements replaces the full-classical boundary or Gaussian minimax results of the previous volume.

## 追加锚（本行以下为增补区）

## 9. Two instrument levels and arbitrary finite readouts

This continuation extends the finite coupling argument of §1, gives an exact finite-sample transfer criterion, and supplies four further sufficient saddle cases for the question left open in §8. The notation and proofs of §§1–7 remain in force. For finite nonempty alphabets $B,A$, the source-label model is the instrumental model with instrument $C$, treatment $B$ and outcome $A$: a single random response table $(A_b)_{b\in B}$ is independent of $C$, and Bob selects $b$ conditional on that table and $C$. Equivalently, the potential readouts at all instrument levels have a common joint law in which equal treatments always have equal outcomes. Sampling this joint law independently of $C$ constructs the response model; presampling the responses gives the converse.

**Theorem 9.1 (Minimum incompatible mass and fixed-instrument TV).** Let $p(b,a),q(b,a)$ be the conditional readout laws at two instrument levels. A pair of readouts is incompatible exactly when their treatments agree and their outcomes differ. The minimum incompatible mass over all couplings is

$$
e=\max_{b\in B}\left[\sum_{a\in A}\max\{p(b,a),q(b,a)\}-1\right]_+.
$$

Thus a common-table model exists exactly when every displayed capacity is at most one. If the instrument masses are fixed at $m,1-m>0$, the exact joint observed TV distance to this model with the same masses is $\min(m,1-m)e$, attained by a response model.

Proof. Write $P_b=\sum_a p(b,a)$, $Q_b=\sum_a q(b,a)$ and $G_b=\sum_a\min(p(b,a),q(b,a))$. Every coupling puts at least $P_b+Q_b-1$ mass in the common treatment block $b$, at most $G_b$ of which can agree in outcome. This proves the lower bound, since $\sum_a\max(p,q)=P_b+Q_b-G_b$.

We use the following elementary finite coupling fact, also the antecedent identified in §14: two normalized treatment masses have a coupling attaining every diagonal lower bound $[P_b+Q_b-1]_+$ simultaneously. Indeed, minimize total diagonal mass over the compact coupling polytope. If its $b$ diagonal exceeds that bound, the mass outside both its row and column is $1-P_b-Q_b+w_{bb}>0$. Choose a positive entry $w_{jk}$ there and move a small equal mass from $(b,b),(j,k)$ to $(b,k),(j,b)$. Both new entries are off diagonal; no other diagonal increases, and total diagonal decreases, a contradiction.

At most one treatment $i$ has $P_i+Q_i>1$. If there is none, the preceding fact gives a zero-diagonal treatment coupling; lift its blocks with the conditional outcome laws, omitting zero blocks. Otherwise put $E=P_i+Q_i-1>0$ and $D=\min(E,G_i)$. First couple $D$ exact agreements in block $i$, assigning $D\min(p(i,a),q(i,a))/G_i$ to outcome $a$ if $G_i>0$; if $G_i=0$, $D=0$ and this step is empty. Remove these masses from both marginals. Their residual total is $M_0=1-D$. If it is zero we are done. Otherwise normalize by $M_0$ and apply the finite coupling fact to the residual treatment masses. For $b\ne i$, $P_b+Q_b\le1-E\le1-D$, so their residual diagonal lower bounds are zero. The residual $i$ diagonal is exactly $E-D$. Lift all positive blocks with the residual conditional outcome laws. If $E-D>0$, then $D=G_i$ exhausted every common outcome mass at $i$, so its residual outcome supports are disjoint. Precisely $E-D$ is incompatible. If $E-D=0$, none is incompatible. This attains $e$ and handles all zero-mass cases.

If $e>0$, use its offending treatment $i$ and $S=\{a:p(i,a)\ge q(i,a)\}$. Compatible readouts cannot simultaneously belong to the events $(i,S)$ in the first slice and $(i,A\setminus S)$ in the second. Their original probability sum is $1+e$. Any compatible repair must decrease that sum by at least $e$. Each slice's event change is bounded by its conditional TV, so weighted joint TV is at least $\min(m,1-m)e$. For attainment take the optimal coupling above. On each incompatible pair replace the less-weighted slice's outcome by its partner's outcome, keeping its treatment. The repaired pair is compatible, the other slice is unchanged, and the changed slice has conditional TV at most $e$. Sampling these repaired potentials independently of $C$ realizes the matching upper bound. For $e=0$ use the original compatible coupling. For binary outcomes the capacities reduce to $p(b,0)+q(b,1)\le1$ and $p(b,1)+q(b,0)\le1$, besides normalization bounds; these recover §1's inequalities.

## 10. A three-level obstruction with sharp quantitative repairs

**Theorem 10.1 (Bonet obstruction, fixed-marginal distance and contextual fraction).** For $0<\eta\le1/2$, take three instrument levels and binary treatment and outcome, in readout order $(0,0),(0,1),(1,0),(1,1)$:

$$
q_0=(0,0,\eta,1-\eta),\qquad
q_1=(0,\eta,0,1-\eta),\qquad
q_2=(\eta,0,0,1-\eta).
$$

Every pair admits a common table, but the three together do not. With fixed positive instrument masses $m_0,m_1,m_2$, their exact joint TV distance to the three-level common-table model with those same masses is $\eta\min_c m_c$. Their contextual fraction is exactly $\eta$, where this fraction is the least $\lambda$ expressing the conditional family as $(1-\lambda)$ times a common-table family plus $\lambda$ times an arbitrary conditional family, with the same $\lambda$ at every level.

Proof. For $(q_0,q_1)$ and $(q_0,q_2)$ the treatment-1 capacity in Theorem 9.1 is one and the treatment-0 capacity is $\eta$. For $(q_1,q_2)$ the two capacities are $2\eta$ and $1-\eta$. Thus all pairs pass, including at $\eta=1/2$. But the table $(A_0,A_1)=(0,0)$ has zero prior mass under $q_1$, since neither of its possible readouts occurs there; $(1,0)$ similarly has zero mass under $q_2$. Together these force $A_1=1$, contradicting $q_0(1,0)=\eta$.

More quantitatively set $E_0=\{(1,0)\}$, $E_1=\{(0,1),(1,1)\}$ and $E_2=\{(0,0),(1,1)\}$. For a fixed Alice table, eligibility for these events sums to at most two: if $A_1=1$, $E_0$ is impossible; if $A_1=0$, exactly one of $E_1,E_2$ is eligible. Actual event probabilities are bounded by eligibility, so every common-table family obeys

$$
W=q_0(1,0)+q_1(0,1)+q_1(1,1)+q_2(0,0)+q_2(1,1)\le2.
$$

Our family has $W=2+\eta$. This is exactly Bonet's original [Instrumentality Tests Revisited, UAI 2001, arXiv:1301.2258v1, §5, Eq. (11)](https://arxiv.org/pdf/1301.2258v1), under $z_3=c_0,z_2=c_1,z_1=c_2$, $x_1=b_1,x_2=b_0,y_1=a_0,y_2=a_1$. Its five terms in original order become $q_1(1,1),q_0(1,0),q_2(1,1),q_1(0,1),q_2(0,0)$. The inequality and qualitative obstruction are known, rather than a new instrumental facet.

Any repair must decrease $W$ by at least $\eta$. A slice's event change is at most its TV, hence fixed-marginal joint TV is at least $\eta\min_c m_c$. If level zero is cheapest, move its $\eta$ mass from $(1,0)$ to $(1,1)$. A common table distribution places mass $\eta$ on $(A_0,A_1)=(0,1)$ and $1-\eta$ on $(1,1)$. At level zero always choose $B=1$; at level two choose $B=0$ on table $(0,1)$; at level one choose $B=0$ on a fraction $\eta/(1-\eta)$ of table $(1,1)$; otherwise choose $B=1$. This is valid since $\eta\le1/2$. If level one is cheapest, move its rare $(0,1)$ mass to $(0,0)$, making it identical to level two. Use tables $(0,0),(1,1)$ with masses $\eta,1-\eta$: always choose $B=1$ at level zero, and choose $B=0$ just on table $(0,0)$ at the other levels. If level two is cheapest, move its rare $(0,0)$ mass to $(0,1)$ and use tables $(1,0),(1,1)$ with the same masses, choosing $B=1$ at level zero and $B=0$ just on $(1,0)$ at the other levels. These attain the bound, also for ties.

For contextual fraction, $W\le2$ on the common-table part and $W\le3$ on every conditional family, so $2+\eta\le2+\lambda$. Conversely subtract weight $\eta$ of the deterministic conditional family reading $(1,0),(0,1),(0,0)$ at levels zero, one, two respectively. The remaining weight $1-\eta$ always reads $(1,1)$ and has a common table. Thus $\lambda=\eta$ exactly, independently of the instrument masses.

**Proposition 10.2 (An exact counterexample to dropping the fixed marginal).** The fixed-marginal qualifier in Theorem 10.1 is essential. At $\eta=1/2$, $m_c=1/3$, its fixed-marginal distance is $1/6$, whereas a free-marginal repair costs only $1/9$.

Proof. Move joint mass $1/9$ from $(C,B,A)=(0,1,0)$ to $(1,0,0)$. The new instrument marginal is $(2/9,4/9,1/3)$ and the conditional vectors are

$$
(0,0,1/4,3/4),\qquad(1/4,3/8,0,3/8),\qquad(1/2,0,0,1/2).
$$

Sample tables $(0,0),(0,1),(1,1)$ with masses $1/4,1/4,1/2$, independently of this new instrument. At level zero choose $B=1$. At level two choose $B=A_0$. At level one choose $B=0$ on $(0,0)$, $B=1$ on $(0,1)$, and $B=0$ with probability $3/4$ on $(1,1)$. These give exactly the displayed vectors. The joint TV of the move is $1/9<1/6$; no claim that $1/9$ is the free-marginal optimum is needed.

## 11. Exact finite-sample transfer and the physical TV curve

**Theorem 11.1 (Sharp criterion for the proportional reverse kernel).** Return to binary $A,B,C$. Fix $P\notin\mathcal C$ with offending pair $i,f(i)$, and suppose both complementary fiber masses are positive. Write $x=P(i\mid0)$, $y=P(f(i)\mid1)$ and, for the three other indices $j$, put

$$
p'_j=\frac{P(j\mid0)}{1-x},\qquad
q'_j=\frac{P(f(j)\mid1)}{1-y},\qquad
d=\left[\max_j(p'_j+q'_j)-1\right]_+.
$$

Let $T$ be the four-cell aggregation of §2 and $L$ its Markov reverse kernel using $P$'s conditionals within each fiber, so $L(M)=P$. Then $L$ sends every normalized $N$ with $\det N\le0$ into $\mathcal C$ if and only if $d=0$. Under this condition the original and four-cell experiments have the same attainable coordinatewise upper bounds on alternative error and worst null error, for every sample size $n$ and randomized tests against one fixed unknown iid null. Consequently every minimax risk monotone in these two errors agrees. For arbitrary complement vectors the exact obstruction to this particular kernel is

$$
\max_{N:\det N\le0}\ \inf_{\substack{Q\in\mathcal C\\Q_C=(L(N))_C}}
\operatorname{TV}(L(N),Q)=\frac d2.
$$

Proof. With positive row masses let $a,b$ be the offending conditional probabilities under $N$. Its null constraint is $a+b\le1$. The other three capacities under $L(N)$ are $(1-a)p'_j+(1-b)q'_j\le p'_j+q'_j$. Thus $d=0$ is sufficient; zero rows are automatic by Theorem 1.1. For necessity choose any positive row masses and $a=b=0$: every upper bound is then attained. This proves the iff for the stated kernel, without claiming necessity for every possible reverse randomization.

Given an original test, independently apply $L$ to each aggregate observation before using it. Its alternative error is identical because $L(M)=P$; its worst aggregate-null error is at most the original worst null error. Conversely compose an aggregate test with $T$ observationwise: every original null maps to an aggregate null, and the alternative maps to $M$. These two constructions prove equality of the achievable upper bounds, and hence of the stated risks. They use one fixed law throughout the iid sample, as in §5.

For the quantitative assertion, the offending capacity is at most one and every other capacity excess is at most $d$. For row masses $m,1-m$, Theorem 2.2 (equivalently the binary case of Theorem 9.1) gives fixed-marginal distance at most $\min(m,1-m)d\le d/2$. A zero row has distance zero. Take $a=b=0$ and $m=1/2$, namely $N=\left(\begin{smallmatrix}0&1/2\\1/2&0\end{smallmatrix}\right)$. Its largest capacity excess is exactly $d$, so it attains $d/2$.

**Proposition 11.2 (Exact physical interval and a full-classical fixture).** On the physical violated branch $1/2<s\le7/10$, $0<u<(2s-1)/(3s)$, the criterion of Theorem 11.1 is exactly

$$
u\ge\frac{1-s}{3-2s}.
$$

Thus a nonempty interval of physical violations with this exact finite-sample reduction exists exactly when

$$
\frac{5-\sqrt{13}}2<s\le\frac7{10},\qquad
\frac{1-s}{3-2s}\le u<\frac{2s-1}{3s}.
$$

In particular $u=19/100,s=7/10$ is full-classical in $\mathcal U$, has $\Delta=19/400000>0$, and admits the exact four-cell minimax reduction against $\mathcal C$.

Proof. Put $k=u(1+s)/4$, $l=u(1-s)/4$, $A=(1-u)/2$, $B=u(2-s)/2$ as in §3. The two $b=0$ complement sums are $k/A+k/B$ and $l/A+l/B$. Since $u<4/21$ and $s\le7/10$, their larger value is bounded by

$$
\frac{(4/21)(17/10)}{2(1-4/21)}+
\frac{17/10}{2(2-7/10)}=\frac{111}{130}<1.
$$

The remaining sum is $(1-2u)/(1-u)+(1-s)/(2-s)$, which is at most one exactly at the stated lower bound for $u$. Comparing that bound with the strict violated upper bound gives $s^2-5s+3<0$, hence precisely the displayed visibility interval. At $s=7/10$ the weight bounds are $3/16$ and $4/21$, strictly enclosing $19/100$. Substitution into $\Delta=u(2s-1-3su)/4$ gives $19/400000$. Finally $19/100>16660/167157$, so the complete physical classicality theorem in the previous volume, Theorem 3.1, gives membership in $\mathcal U$. Positive determinant excludes $\mathcal C$ and yields the positive fixed unknown iid testing exponent of §5.

**Proposition 11.3 (Exact free-marginal physical TV curve).** Throughout the original range $0<u<1/2$, $0\le s\le7/10$,

$$
\inf_{Q\in\mathcal C}\operatorname{TV}(P_{u,s},Q)
=\frac u2\left[s-\frac1{2-3u}\right]_+.
$$

For fixed $u$ and strictly positive distance $D$, this is the exact calibration $s=1/(2-3u)+2D/u$.

Proof. The largest $b=0$ conditional capacity is $u(1+s)/(1-s^2u^2)\le340/351<1$. Multiplying each $b=1$ capacity minus one by $1-s^2u^2$ gives $u(2s-1-3su)$ and $u(-1-2s+3su)$; the latter is negative throughout the range. Thus violation occurs precisely when $s>1/2$, $u<(2s-1)/(3s)\le4/21$. On this branch

$$
r=\frac{u(1+s)}2,\quad A=\frac{1-u}2,\quad
B=\frac{u(2-s)}2,\quad t=\frac{1-2u}2,
\qquad\Delta=\frac{u(2s-1-3su)}4.
$$

Here $t>r$, $A>B$, and $A-B\ge11/42>17/105\ge r$. Therefore moving mass from $r$ to $B$ reaches determinant zero before the off-diagonals balance: its cost is at most $r<A-B$. The linear branch of Theorem 2.2 is exact and gives $\Delta/(t+A)$, with $t+A=(2-3u)/2$. Simplification gives the formula. Outside this branch the capacities hold, so the distance is zero. Rearrangement in the positive-distance case gives the calibration.

## 12. Four further sufficient Chernoff saddle cases

Let $M=\left(\begin{smallmatrix}r&A\\B&t\end{smallmatrix}\right)$ be positive, normalized and determinant-positive, with $J,h,k$ as in Theorem 4.1. For $0<z<1$, write $\beta=1-z$, $\mathscr A_z(R)=\sum M_{ij}^zR_{ij}^{\beta}$, and $F(z)=\max_{R\in\mathcal K}\mathscr A_z(R)$, where $\mathcal K$ is the compact set of product probability tables. Proposition 5.2 gives strict convexity of $F$, endpoint limits one, and a unique interior minimizer $z_*$. A maximizing product is interior: adding a missing marginal coordinate gains order $\epsilon^\beta$ against order $\epsilon$ loss. In log odds $x=\log(u_0/u_1)$, $y=\log(v_0/v_1)$, put $a=r^z,b=A^z,c=B^z,d=t^z$. The unique coordinate maximizers are

$$
f_z(y)=\frac1z\log\frac{ae^{\beta y}+b}{ce^{\beta y}+d},\qquad
g_z(x)=\frac1z\log\frac{ae^{\beta x}+c}{be^{\beta x}+d}.
$$

Both are strictly increasing, with global Lipschitz constant $L_z=(\beta/z)\tanh(zJ)$. A saddle product below means $\mathscr A_{z_*}(R)\le\mathscr A_{z_*}(R_*)\le\mathscr A_z(R_*)$ for all products $R$ and all interior $z$. The segment argument of §5 extends the first inequality to every aggregate null $\det N\le0$. Thus each such product lifts to a least-favorable eight-cell null and gives $E(P)=-\log F(z_*)$; uniqueness refers to observed laws, with the unique lift when $P$ is positive.

**Theorem 12.1 (A one-point criterion including the contraction threshold).** For $J>1$ let $z_c\in(0,1/2)$ be the unique positive root of $e^{-2Jz_c}=1-2z_c$. The fixed-$z$ maximizing product is unique for every $z\ge z_c$, including equality. In particular $F'(z_c)$ exists. If $F'(z_c)\le0$, then $z_*\ge z_c$ and there is a unique saddle product. The derivative condition is equivalent to $z_*\ge z_c$, rather than a necessary condition for a saddle outside that region.

Proof. The function $\tanh q/q$ strictly decreases for $q>0$, since $q<\sinh q\cosh q$. Hence $L_z$ strictly decreases from $J$ to zero, and $L_z=1$ is equivalent to the displayed equation with its zero endpoint root excluded. For $z>z_c$ the two best responses are contractions. At equality each response derivative is at most one and equals one at only one input; integration gives strict shortening between any two distinct finite inputs. Two distinct simultaneous fixed points would therefore satisfy both $|x_1-x_2|<|y_1-y_2|$ and the reverse strict inequality, an impossibility. Existence follows from an interior global maximum. Thus the maximum is unique also at equality. The compact optimizing difference-quotient argument of Proposition 5.2 gives differentiability there and at every unique maximum. Strict convexity gives $F'(z_c)\le0$ iff $z_*\ge z_c$. At that minimizer the unique active product has partial tilt derivative zero, proving its saddle by convexity in $z$.

Equality does not give a uniform geometric rate: at $M=\left(\begin{smallmatrix}27&1\\1&27\end{smallmatrix}\right)/56$, $z=1/3$, one has $J=(3/2)\log3$, $L_z=1$. Since $f=g$ is increasing, $f(f(x))=x$ forces $f(x)=x$. With $w=e^{x/3}$ this equation is $(w-1)^3=0$. The uniform product is the sole stationary product but $(f\circ g)'(0)=1$. Its exact tilt slope satisfies $\partial_z\mathscr A_z/\mathscr A_z=(1/4)\log(27^3/14^4)<0$. In contrast $M=\left(\begin{smallmatrix}64&1\\1&64\end{smallmatrix}\right)/130$, $z=1/3$, has $L_z=6/5>1$ and equation $(w-1)(w^2-3w+1)=0$. Its three positive roots are $1,(3\pm\sqrt5)/2$. The central profile is a minimum since $(f\circ g)'(0)=36/25>1$; the other two are equal global maxima with equal tilt slopes by spin reversal. This is a two-peak example, without establishing a strict minimax gap.

**Theorem 12.2 (Strong asymmetric field).** If $k=0$ and $h\ge3J>0$, the fixed-$z$ global maximizing product is unique at every interior tilt, and there is a unique saddle product for arbitrarily large $J$. Joint reversal of the two spins and exchange of the spins give the corresponding other field directions.

Proof. The coefficient ratios put $f_z(\mathbb R)$ inside $I=[2(h-J),2(h+J)]$. Direct differentiation gives

$$
g_z'(x)=\frac\beta z\frac{\sinh(2zJ)}{\cosh(\beta x+2zh)+\cosh(2zJ)}.
$$

On $I$, $\beta x+2zh\ge2(h-J)$. Convexity of $\sinh$ gives $\sinh(2zJ)\le z\sinh(2J)$, so $g_z$ is Lipschitz there by $\sinh(2J)/\cosh(2(h-J))$. Globally $f_z$ is $J$-Lipschitz because $L_z<\beta J<J$. Thus $f_z\circ g_z$ contracts $I$ by at most $J\sinh(2J)/\cosh(2(h-J))<1$: indeed

$$
J\sinh(2J)<\tfrac12Je^{2J}<\tfrac12e^{4J}\le\cosh(4J)\le\cosh(2(h-J)),
$$

using $J<e^{2J}$. Every fixed point lies in $I$, so the global maximum is unique at every $z$. The differentiable-envelope argument at $z_*$ gives the unique saddle.

**Theorem 12.3 (Nonzero equal fields at every strength).** If $A=B$ and $r\ne t$, there is a unique fixed-$z$ global maximizing product for every interior $z$, hence a unique saddle product. Equivalently this covers nonzero equal fields $h=k$ at every $J>0$.

Proof. By jointly reversing spins assume $r>t$. The symmetric powered matrix $M^{\circ z}$ is positive definite. Cauchy–Schwarz in its inner product shows the maximum is attained with equal marginals; equality forces every maximizing pair to have equal normalized marginals. With their first mass $p$, maximize

$$
G_z(p)=d_1p^{2\beta}+d_2(1-p)^{2\beta}+2o[p(1-p)]^\beta,
\qquad d_1=r^z>d_2=t^z,\quad o=A^z.
$$

For $p<1/2$ its complement has strictly larger value, and $G_z'(1/2)>0$, so every maximum has $p>1/2$. If $\beta\le1/2$, the first two terms are concave and the last is strictly concave, proving uniqueness. Otherwise put $\xi=\tfrac12\log[p/(1-p)]>0$, $\kappa=2\beta-1\in(0,1)$. Differentiation gives the sign of $G_z'$ as the sign of

$$
\frac{(d_1-d_2)\cosh(\kappa\xi)+(d_1+d_2)\sinh(\kappa\xi)}{2\sinh\xi}-o.
$$

Both ratios in the numerator over $\sinh\xi$ strictly decrease: their log derivatives are $\kappa\tanh(\kappa\xi)-\coth\xi<0$ and $\kappa\coth(\kappa\xi)-\coth\xi<0$. The latter follows since $q\coth q$ increases, with derivative numerator $\sinh q\cosh q-q>0$. Their positive sum decreases from infinity to zero, crossing $o$ exactly once. Boundary marginals cannot maximize by the inward perturbation argument. Thus the global maximum is unique, and Proposition 5.2 supplies the saddle. This does not assert uniqueness of all stationary points. The zero equal field is instead the symmetry transition of §6.

**Theorem 12.4 (Opposite fields at every strength).** If $r=t$, a saddle product exists for every $J>0$, including arbitrary opposite fields $h=-k$. This assertion does not require uniqueness of the product.

Proof. The transformation $(x,y)\mapsto(-y,-x)$ swaps the two diagonal product cells and fixes each off-diagonal cell, so it preserves the entire affinity and its partial tilt derivative. Distinct stationary products are strictly ordered in both coordinates, since $y=g_z(x)$ is strictly increasing. By Theorem 13.1 below there are at most two global maximizing products. The symmetry reverses their order, so if there are two it exchanges them. Therefore all active products have the same tilt derivative. The left and right envelope slopes in Theorem 13.2 consequently agree at every tilt. At $z_*$ all active slopes are zero; each active product is a saddle by convexity of its fixed-product affinity.

## 13. Two peaks and the exact remaining gap criterion

**Theorem 13.1 (At most two fixed-tilt optimizer peaks).** Every positive determinant-positive $2\times2$ table has at most three stationary products and at most two local maxima of its fixed-$z$ product affinity, for every $0<z<1$. In particular there are at most two global maximizing products, including possible degenerate maxima.

Proof. Each increasing response has derivative $f'(s)=C/[\cosh(\beta(s-s_0))+K]$, $C,K>0$. For $\ell=\log f'$,

$$
\ell''=-\beta^2\frac{K\cosh(\beta(s-s_0))+1}{[\cosh(\beta(s-s_0))+K]^2}<0,
\qquad Sf=\ell''-\tfrac12(\ell')^2<0.
$$

The same holds for $g$. The Schwarzian chain rule for $H=f\circ g$ gives $SH=(Sf\circ g)(g')^2+Sg<0$, hence $((H')^{-1/2})''=-(SH)(H')^{-1/2}/2>0$. Also $H'(x)\to0$ at both infinite ends because $g'(x)\to0$ and $f'$ is bounded. Strict convexity therefore makes $\{H'>1\}$ either empty or a single bounded interval. Thus $H(x)-x$ strictly decreases, possibly then strictly increases and decreases again; if the interval is empty it strictly decreases, since equality $H'=1$ can occur at at most one point. As $H$ is bounded, $H(x)-x$ tends to positive infinity on the left and negative infinity on the right. There are at most three zeros and at most two crossings from positive to negative; tangencies add no maxima.

Profile the affinity by the unique smooth column optimizer $y=g(x)$. Its column derivative vanishes, and strict concavity of the row objective in its first probability gives the profile derivative the sign of $f(g(x))-x$. Stationary products are precisely the zeros just counted. Local maxima correspond to decreasing sign crossings, including a degenerate decreasing crossing. Boundaries cannot be local maxima because a missing marginal coordinate has a strictly improving inward perturbation. This proves the count for both profile and joint affinity.

**Theorem 13.2 (Strict gap iff the two active slopes are opposed and nonzero).** Define the two ordered affinity values

$$
V=\max_{R\in\mathcal K}\inf_{0<z<1}\mathscr A_z(R),\qquad
W=\min_{0<z<1}\max_{R\in\mathcal K}\mathscr A_z(R)=F(z_*).
$$

Then $V=W$ if and only if some product maximizing at $z_*$ has zero partial tilt derivative. Otherwise there are exactly two active products $R_-,R_+$ and

$$
\partial_z\mathscr A_{z_*}(R_-)<0<\partial_z\mathscr A_{z_*}(R_+),\qquad V<W.
$$

Conversely those two strict signs force the strict gap. The actual iid exponent is $-\log V$; the envelope expression is $-\log W$, so in the strict case the former is larger.

Proof. On any compact interior tilt interval, both the affinity and its first tilt derivative are jointly continuous on $\mathcal K$, including zero product cells, because $q^\epsilon\log q\to0$ at zero for every $\epsilon>0$. Compactness and optimizing difference-quotient bounds therefore give, with $\mathcal T(z)$ the active set,

$$
F'_-(z)=\min_{R\in\mathcal T(z)}\partial_z\mathscr A_z(R),\qquad
F'_+(z)=\max_{R\in\mathcal T(z)}\partial_z\mathscr A_z(R).
$$

For example, evaluation at a fixed active product gives one bound; subsequences of neighboring optimizers converge to active products and the uniform first-order expansion gives the other. Thus at $z_*$ the minimum active slope is nonpositive and the maximum is nonnegative. A zero active slope makes $z_*$ minimize that product's convex affinity, proving the saddle and $V=W$.

Conversely $R\mapsto\inf_z\mathscr A_z(R)$ is upper semicontinuous, as the infimum of continuous functions, so its maximum is attained on compact $\mathcal K$. If $V=W$, choose an attaining $\widehat R$. Then

$$
W=\inf_z\mathscr A_z(\widehat R)\le\mathscr A_{z_*}(\widehat R)\le F(z_*)=W.
$$

All inequalities are equalities. Thus $\widehat R$ is an interior active product whose affinity has an interior minimum at $z_*$, and its partial derivative is zero. No endpoint extension for zero product cells is used. If no active slope is zero, Theorem 13.1 and the envelope slope bounds force exactly two active products with the displayed strict opposite signs. The attained-maximum argument then excludes equality, giving $V<W$. Conversely the two strict signs, with at most two active products, exclude every zero active slope and give the same conclusion. The exact product max-inf exponent is Proposition 5.2.

## 14. Attribution and the outstanding asymmetric case

The original physical network antecedent remains Sihag–Patra–Pan, [arXiv:2612.00261v1](https://arxiv.org/html/2612.00261v1), in the scope specified at the start of this volume. Bonet's original paper cited in Theorem 10.1 supplies the known qualitative instrumental tests and three-level inequality. It reports two-instrument sufficiency for its specified small alphabet sizes; arbitrary finite readout sufficiency here is supplied by Theorem 9.1's coupling proof, rather than attributed to an arbitrary-alphabet assertion in Bonet. No literature novelty of the quantitative extensions is asserted by this attribution.

The verified and merged main-repository [Lean PR #38824, finite forbidden-matching coupling bounds](https://github.com/the-omega-institute/trureturing/pull/38824), is an antecedent only for simultaneous minimum diagonal mass for arbitrary finite normalized nonnegative coupling marginals over an ordered field, its forbidden-matching reindexing, and the sufficient Boolean application constructing one Alice table, Bob potentials and independent-source weights. This citation does not certify the arbitrary-outcome instrumental transfer, the projection distances, the three-level quantitative results, finite-sample testing or strong-coupling Chernoff claims of this continuation.

The supplied source proofs are `source-label-instrumental-transfer.txt`, `charlie-aggregate-finite-sample.txt`, `charlie-chernoff-asymmetric-strong-field.txt`, and the exact physical curve in `statistical-projections-charlie-source-only.txt` (2026-12-03). Codex assembled the continuation from them. The independent analytic approve reviews in `symmetry-and-instrument-review` and `asymmetric-chernoff-review` check the instrumental/symmetry transfer and strong-coupling arguments, respectively; the finite-sample result was directly checked by the caller. Proposition 10.2 and the exact examples in Theorem 12.1 retain the reviews' scope checks. These are source-level mathematical arguments; formalization and coverage remain governed by the main repository's ledger.

The four sufficient cases in §12 extend the resolved scope of §8. The general positive asymmetric case outside these criteria remains outstanding: it is still unknown here whether two equal global peaks with strictly opposed nonzero tilt slopes can occur at the envelope minimizer, or whether such a configuration is impossible. Theorem 13.2 characterizes that possible obstruction without claiming to realize or exclude it. The symmetric two-peak examples in §§5–6 and Theorem 12.1 do not resolve it. The exact max-inf testing exponent remains valid independently of this open question.

## 追加锚（本行以下为增补区）

## 15. Universal binary saddle, zero cells and exact block stability

This continuation closes the opposed-tilt-derivative case left outstanding in §14, on the canonical [Theory #263](https://github.com/the-omega-institute/trureturing-source-theories/pull/263) revision `af47ef65282f6eca318234d0c881904227908ed4`. The original network antecedent is Sihag–Patra–Pan, [arXiv:2612.00261v1](https://arxiv.org/html/2612.00261v1), Eq. (4) and §IX, through [Theory #261](https://github.com/the-omega-institute/trureturing-source-theories/pull/261) and current [Requests #1303](https://github.com/the-omega-institute/trureturing-requests/issues/1303). The results here concern the downstream binary determinant-null problem of §§2 and 5. They do not apply that reduction to the separate unflagged source construction in the request.

For a normalized binary table $M$ with $\det M>0$, put $\mathcal K=\{uv^{\mathsf T}:u,v\in\Delta_2\}$, $\mathcal D=\{N\ge0:\sum N_{ij}=1,\det N\le0\}$, $\beta=1-z$ and

$$
\mathscr A_z(N)=\sum_{ij}M_{ij}^zN_{ij}^{1-z},\qquad
F(z)=\max_{R\in\mathcal K}\mathscr A_z(R),\qquad 0<z<1.
$$

Zero to a strictly positive power is zero. All logarithms are natural. For positive $M$, use its spin parameters $J>0,h,k$ from Theorem 4.1, so $M_{\sigma\tau}=e^{J\sigma\tau+h\sigma+k\tau}/Z$, with the first row and column labeled $+1$.

**Theorem 15.1 (Complete positive fixed-tilt bifurcation).** Let $M$ be strictly positive and $0<z<1$. If its diagonal cells differ, its maximizing product is unique, without any restriction on the off-diagonal cells. If its diagonal cells agree, transpose the table if necessary so $h-k\ge0$, and define

$$
\psi(t)=\frac{\beta}{z}\log\frac{e^{zJ}e^t+e^{-zJ}}{e^{-zJ}e^t+e^{zJ}},\qquad
d_0+\psi(d_0)=h-k.
$$

There is exactly one maximizing product if $\psi'(d_0)\le1$, including equality, and exactly two if $\psi'(d_0)>1$. In the latter case the products are exchanged by $(p,q)\mapsto(1-q,1-p)$, where $p,q$ are their first-row and first-column probabilities. This covers arbitrary unequal off-diagonal cells.

Proof. Every maximizing marginal is interior: fixing the other marginal leaves a strictly positive coefficient on each coordinate power $u_i^\beta$, and an inward perturbation at zero gains order $\epsilon^\beta$ against order $\epsilon$ loss. Strict concavity in either marginal gives its unique best response. In log odds $x=\log[p/(1-p)]$, $y=\log[q/(1-q)]$, set $X=\beta x+2zh$, $Y=\beta y+2zk$. The stationary equations are

$$
X=2h+\psi(Y),\qquad Y=2k+\psi(X),\qquad
\psi'(t)=\frac{\beta}{z}\frac{\sinh(2zJ)}{\cosh t+\cosh(2zJ)}.
$$

The function $\psi$ is odd, bounded and increasing. For $L=\log\psi'$,

$$
L''(t)=-\frac{1+\cosh(2zJ)\cosh t}{[\cosh t+\cosh(2zJ)]^2}<0.
$$

Transpose if necessary to have $D=h-k\ge0$. With $s=(X+Y)/2$, $d=(X-Y)/2$, the first stationary equation after subtraction becomes

$$
d+\tfrac12[\psi(s+d)-\psi(s-d)]=D.
$$

For every real $s$ its left side is strictly increasing in $d$, ranges from minus to plus infinity and is zero at $d=0$. Thus it defines a unique $d(s)\ge0$, even in $s$. The remaining equation is $W(s)=H$, where $H=h+k$ and

$$
W(s)=s-\tfrac12[\psi(s+d(s))+\psi(s-d(s))].
$$

For $s\ge0$ put $a=\psi'(s+d(s))$, $b=\psi'(s-d(s))$. Evenness and decrease of $\psi'$ with absolute argument give $a\le b$ and

$$
d'(s)=\frac{b-a}{2+a+b}\ge0,\qquad W'(s)=\frac{2(1-ab)}{2+a+b}.
$$

The product $ab$ strictly decreases for $s>0$. Indeed, at fixed $s,d\ge0$, the partial derivatives of $L(s+d)+L(s-d)$ are $L'(s+d)+L'(s-d)<0$ for $s>0$ and $L'(s+d)-L'(s-d)\le0$; these signs follow from oddness and strict decrease of $L'$. Combine them with $d'\ge0$. Boundedness of $\psi$ bounds $d(s)$, so $ab\to0$ and $W(s)\to\infty$. Also $W$ is odd with $W(0)=0$. Hence on the positive half-line $W$ either increases strictly throughout or decreases to one minimum and then increases strictly.

Joint spin reversal, followed by transposition if needed, permits $H\ge0$ while retaining $D\ge0$. If $H>0$, then $M_{++}>M_{--}$. The reflection $(p,q)\mapsto(1-q,1-p)$ preserves each off-diagonal product mass and exchanges the diagonal masses. It strictly improves affinity when $p+q<1$. Every maximizer therefore has $x+y\ge0$ and $s=\beta(x+y)/2+zH>0$. The shape just proved gives exactly one positive root of $W(s)=H$. A maximizer exists and is stationary, so it is unique. Reversing the relabelings covers both unequal-diagonal orders.

If $H=0$, the reflection preserves affinity for every tilt and sends $s$ to $-s$. At $s=0$, $d=d_0$ and $ab=\psi'(d_0)^2$. If this is at most one, strict decrease of $ab$ gives only the root $s=0$. Otherwise there are exactly three roots $0,\pm s_*$. The central root cannot maximize: in the original log odds write the best responses as $x=f(y)$, $y=g(x)$. The derivative of the affinity profiled over $y$ has the sign of $f(g(x))-x$. At the central root the derivative of this difference is $\psi'(d_0)^2-1>0$, making it a strict local minimum of the profile. Existence and reflection then force both remaining roots to be global maxima. This proves the full classification, including the threshold.

**Theorem 15.2 (Universal positive saddle and closure of the gap).** For every strictly positive normalized $M$ with $\det M>0$, $F$ is differentiable and strictly convex on $(0,1)$, with endpoint limits one and a unique interior minimizer $z_*$. Every maximizing product $R_*$ at $z_*$ satisfies

$$
\mathscr A_{z_*}(N)\le\mathscr A_{z_*}(R_*)\le\mathscr A_z(R_*)
\quad(N\in\mathcal D,\ 0<z<1).
$$

Consequently $V=W$ in Theorem 13.2 and the fixed unknown iid exponent is $E=-\log F(z_*)>0$. The least-favorable products are precisely the fixed-$z_*$ maximizers in Theorem 15.1. In particular the least-favorable product is unique for unequal diagonal cells. For a positive eight-cell $P$ outside the Charlie-source class $\mathcal C$, these conclusions apply to its offending aggregate, and each such product has the unique proportional-fiber lift of Lemma 2.1; this gives all least-favorable laws in $\mathcal C$.

Proof. At each tilt the active products are either a singleton or a reflected pair. In the pair case $M$ has equal diagonals and reflection is an invariance for every tilt, so the two active partial tilt derivatives agree. On a closed interior tilt interval these derivatives extend continuously to boundary products because $t^{1-z}\log t\to0$ uniformly as $t\downarrow0$. The compact maximum-envelope argument of Theorem 13.2 therefore gives differentiability and the common active slope. For strict convexity choose an active positive product at an interior interpolation of two tilts. It differs from $M$, so its exponential-sum affinity has strictly positive second derivative. Comparing its endpoint values with $F$ proves the strict convexity inequality. Strict Hölder gives $F(z)<1$; any fixed positive product has affinity tending to one at both endpoints. Thus $z_*$ exists uniquely in the interior, and every active product there has partial derivative $F'(z_*)=0$. Its convex tilt profile is minimized there.

For $\det N<0$, move on the segment from $N$ toward $M$ to the first determinant-zero point $R=(1-t)N+tM$, $0<t<1$. Concavity and Hölder give $\mathscr A_z(R)\ge(1-t)\mathscr A_z(N)+t>\mathscr A_z(N)$, since $N\ne M$. Every normalized determinant-zero table is a product, so this proves the left saddle inequality for all $\mathcal D$. The attained type argument of Theorem 5.1 gives the exponent and the saddle gives its envelope formula. Any least-favorable product $R$ must satisfy $\inf_z\mathscr A_z(R)=F(z_*)$, hence must maximize at $z_*$; conversely all active products are saddles. Strict segment improvement excludes determinant-negative least-favorable tables. Aggregation and the attained lifts in Lemma 2.1 transfer the result to positive $P$. Equality at $z_*$ forces its positive-fiber conditionals by strict Hölder. The previously hypothetical opposed nonzero slopes cannot occur.

**Theorem 15.3 (Saddle with zero cells).** Let $M$ instead be any normalized nonnegative binary table with $\det M>0$, so its diagonal masses $r,t$ are positive. The envelope $F$ remains strictly convex with endpoint limits one and a unique interior minimizing tilt $z_*$. At least one product $R_*$ gives the saddle of Theorem 15.2 against all $\mathcal D$, and the fixed unknown iid exponent is again $-\log F(z_*)>0$. Differentiability of the limiting envelope and uniqueness of the saddle product are not assumed.

Proof. Choose strictly positive normalized determinant-positive $M_\epsilon\to M$. On any closed interior tilt interval the affinities converge uniformly over products by joint continuity on a compact domain, hence so do their envelopes. The positive-table saddle tilts stay uniformly away from both endpoints. Near zero use the first diagonal point mass to get $F_\epsilon(z)\ge r_\epsilon^z$. Near one use the uniform product to get

$$
F_\epsilon(z)\ge4^{-(1-z)}\sum_{ij}(M_\epsilon)_{ij}^z\ge4^{-(1-z)}.
$$

Both bounds approach one uniformly at the respective endpoints, whereas at any fixed interior tilt strict Hölder and compactness give $F(z)<1$ because $M$ is not a product. A subsequence of saddle pairs converges to $(z_*,R_*)$ with interior tilt. For every fixed interior $z$ and every product $R$, pass the saddle inequalities to the limit. The segment argument then extends the left inequality to $\mathcal D$.

For strict convexity select a product maximizing at an interior interpolation. If it has full support, its positive-overlap ratios $M_{ij}/R_{ij}$ cannot all be one: equality on the support of $M$ would exhaust the unit mass of $R$ and force $R=M$. Thus its exponential-sum profile is strictly convex. If it is on the boundary, at least one coordinate is deterministic. Optimizing the other coordinate by Hölder gives the normalized restriction of $M$ to that row or column, and the profile is $m^z$. Its mass $m$ lies strictly between zero and one since $r,t>0$, so this too is strictly convex. The active-product interpolation argument proves strict convexity of $F$; the same two endpoint bounds give its limits one and uniqueness of $z_*$. The finite-alphabet type proof in Theorem 5.1 still applies with zeros: types outside a law's support have infinite divergence, and entropy minimization is taken on the common support. It yields the same Chernoff variational formula, now evaluated by the saddle. No continuity at a joint zero-cell/endpoint-tilt parameter was used.

**Proposition 15.4 (Exact diagonal boundary and balanced entropy condition).** For $M=\operatorname{diag}(r,t)$, $r,t>0$, $r+t=1$, all fixed-tilt maximizing products have equal marginals $(p,1-p)$ and

$$
F(z)=\begin{cases}
\max(r,t)^z,&0<z\le1/2,\\
\bigl(r^{z/(2z-1)}+t^{z/(2z-1)}\bigr)^{2z-1},&1/2<z<1.
\end{cases}
$$

If $r\ne t$, the optimizer is the point mass on the larger diagonal for $z\le1/2$, and is unique with $p=r^{z/(2z-1)}/[r^{z/(2z-1)}+t^{z/(2z-1)}]$ for $z>1/2$. Its saddle tilt satisfies $z_*>1/2$ and its saddle product is unique. If $r=t=1/2$, the fixed-tilt optimizers are the two diagonal point masses for $z<1/2$, every equal-marginal product for $z=1/2$, and the uniform product for $z>1/2$. Nevertheless there are exactly two saddle products: their common marginal satisfies

$$
H(p)=-p\log p-(1-p)\log(1-p)=\tfrac12\log2.
$$

Here $z_*=1/2$ and $E=(\log2)/2$.

Proof. Cauchy–Schwarz in the positive diagonal matrix with entries $r^z,t^z$ bounds the bilinear affinity by the geometric mean of the two equal-marginal objectives. Equality forces proportional marginal-power vectors and hence equal normalized marginals. It remains to maximize $r^zp^{2(1-z)}+t^z(1-p)^{2(1-z)}$. This is strictly convex when $z<1/2$, affine at $1/2$, and strictly concave when $z>1/2$, giving the displayed complete list and formula. In the unequal case the sole active product at $1/2$ has partial derivative $\max(r,t)^{1/2}\log\max(r,t)<0$; the compact envelope argument makes $F$ differentiable there, so its unique minimizer is to the right. In the balanced case $F(z)=2^{-z}$ on the left and $2^{z-1}$ on the right. At $z=1/2$, an equal-marginal product has partial derivative $2^{-1/2}[2H(p)-\log2]$. Its convex tilt profile is minimized there exactly when this derivative vanishes. Binary entropy increases strictly from zero to $\log2$ on $[0,1/2]$ and is reflection symmetric, giving exactly two solutions. The continuum of fixed-tilt maximizers thus does not imply a continuum of saddles, and the limiting envelope has a corner.

**Theorem 15.5 (Exact block tensorization and optimizer count).** Fix an integer $n\ge1$. On pairs of binary sequences let $\mathcal P_n=\{U\times V:U,V\text{ arbitrary laws on }\{0,1\}^n\}$; dependence across times within either coordinate is allowed. Let $\mathcal D_n$ be the laws whose conditional next-pair table has determinant at most zero at every time given every full two-coordinate past of positive probability. For every nonnegative normalized $M$ with $\det M>0$ and every $0<z<1$,

$$
\max_{N\in\mathcal P_n}\sum_w(M^{\otimes n}_w)^zN_w^{1-z}
=\max_{N\in\mathcal D_n}\sum_w(M^{\otimes n}_w)^zN_w^{1-z}
=F(z)^n.
$$

Any one-step saddle product from Theorem 15.3 tensors to a saddle against either block null. For iid repetitions of one fixed unknown block law, with $n$ fixed and the number of repetitions tending to infinity, the minimax Chernoff exponent per repetition is $nE$ for either null.

If $M$ is strictly positive, let $m_z\in\{1,2\}$ be the number of one-step maximizing products in Theorem 15.1. Every fixed-$z$ maximizer in $\mathcal P_n$ is a tensor over time of one-step maximizers, and there are exactly $m_z^n$. At $z_*$ these are precisely all saddle products in $\mathcal P_n$, so their count is one or $2^n$. This count is asserted for the unrestricted product block null and strictly positive $M$.

Proof. For $\mathcal P_n$, condition each sequence law on its own first symbol. The conditional remaining sequences still have a product law, so induction bounds their affinity by $F(z)^{n-1}$. The outer sum is the affinity of the first-symbol product marginals and is at most $F(z)$. The same induction for $\mathcal D_n$ uses its conditional determinant constraint and the one-step bound over $\mathcal D$; zero-probability histories contribute zero. Tensors of one-step optimizers attain equality in both classes. A one-step saddle $R_*$ therefore gives $F(z_*)^n$ on the left and the profile $\mathscr A_z(R_*)^n$ on the right, proving the block saddle. Both block families are compact: the conditional determinant conditions can be written as homogeneous polynomial inequalities in history-and-next-symbol masses. The finite-alphabet type proof applies to a fixed block alphabet and gives exponent $-\log F(z_*)^n=nE$ for a single fixed unknown iid block law.

For the positive-table count, factor a product-block affinity at the last time. It is at most $F(z)$ times the affinity of the product history marginals, itself at most $F(z)^{n-1}$. Equality forces the history product to maximize and, at every separately reachable pair of histories, forces the pair of last conditional marginals to be a one-step maximizing pair. Induction makes all history masses positive, since all one-step maximizers are interior. Those conditional marginal pairs range over a Cartesian product of the two sets of histories. Each marginal has a unique partner by strict concavity of the one-step best response. Fixing either history therefore forces the other conditional marginal to be constant across all its histories, and then forces the first to be constant too. This proves temporal factorization by induction. The $m_z$ distinct one-step choices yield exactly $m_z^n$ distinct tensors. At $z_*$ each factor has zero tilt derivative by Theorem 15.2, so each tensor profile does too and is a block saddle. Conversely a saddle must use the unique envelope-minimizing tilt and maximize there, completing the count.

The sampling distinction is exact. With only one observed block of growing length $n$, if the null is all of $\mathcal P_n$ (or $\mathcal D_n$), its arbitrary deterministic sequence laws include every point mass. For a randomized alternative-acceptance function $\phi$, the worst null acceptance is at least $\mathbb E_{M^{\otimes n}}\phi$. Hence its maximum error is at least $\max\{1-\mathbb E\phi,\mathbb E\phi\}\ge1/2$, and the constant test $\phi=1/2$ attains equality for every $n$. This does not conflict with the exponent for iid repetitions of one fixed unknown block law.

The supplied proof sources are `universal-chernoff/proof.txt` and `universal-chernoff/boundary-and-blocks.txt` (2026-12-03). Codex assembled this continuation from them while their independent audit was ongoing; no completed independent audit is claimed here. These are ordinary source-level proofs closing the stated binary gap, with no external-priority claim or claim of Lean verification. Earlier source bytes, atom identities and the historical outstanding statement in §14 remain intact; the present section supplies its subsequent resolution.

## 追加锚（本行以下为增补区）

## 16. All-positive-rate binary transfer and exact ternary coexistence

This continuation follows [Theory #264](https://github.com/the-omega-institute/trureturing-source-theories/pull/264), on canonical `dev` revision `0aee4dc675fe52ee33a968abd28f9822c932d5cd`. Its external testing reference is Tomamichel–Hayashi, [arXiv:1511.04874v3](https://arxiv.org/abs/1511.04874v3), §III-B.2, Proposition 15, and §IV-A.3, Eqs. (56)–(58). For two coordinates their sampling class permits independent sequence laws with just one permutation-invariant marginal. Their error-exponent formula near the mutual-information threshold uses orders greater than $1/2$; the paragraph after (58) asks about smaller orders. Lapidoth–Pfister, [arXiv:1805.11059v3](https://arxiv.org/abs/1805.11059v3), already give the iid-product type tradeoff in Corollary 2, its Rényi Fenchel biconjugate in Theorem 3, and a ternary counterexample with small diagonal entries in Example 14. The results below supply binary equality at every positive rate, a direct type proof for the larger sampling class, and a different, diagonal-dominant ternary example with an exact optimizer set and rate interval. No priority for the existence of a general ternary gap is asserted.

Let $P$ be a strictly positive law on finite $\mathcal X\times\mathcal Y$. A randomized test $T_n\in[0,1]$ accepts $P^{\otimes n}$, with errors

$$
\alpha_n=1-\mathbb E_{P^{\otimes n}}T_n,\qquad
\beta_n=\sup_{Q\in\mathcal Q_n}\mathbb E_QT_n,
\quad
\mathcal Q_n=\{U\times V:U\text{ or }V\text{ is permutation invariant}\}.
$$

Here $U,V$ are arbitrary laws on $\mathcal X^n,\mathcal Y^n$; invariance means invariance under every permutation of the $n$ positions. Write $a_n(R)=\inf\{\alpha_n:\beta_n\le e^{-nR}\}$ for $R>0$. Also set

$$
I_\nu=D(\nu\|\nu_X\nu_Y),\quad
A_z(Q)=\sum_{xy}P_{xy}^zQ_{xy}^{1-z},\quad
F(z)=\max_{Q=u v^{\mathsf T}}A_z(Q),\quad
\ell(z)=-\log F(z),\quad 0<z<1.
$$

All logarithms are natural. Product marginals may have zeros, with the usual KL support convention. These finite-alphabet product alternatives are an external testing class. The ternary construction does not assert a ternary version of the UC reduction: the original Sihag–Patra–Pan [arXiv:2612.00261v1](https://arxiv.org/html/2612.00261v1), the Charlie-source class, and the separate unflagged construction retain the scope specified in §§1 and 15.

**Theorem 16.1 (Exact exponent with one permutation-invariant marginal).** For every strictly positive finite table $P$ and every $R>0$, the limit exists and

$$
e_P(R):=\lim_{n\to\infty}-\frac1n\log a_n(R)
=\min_{\nu:I_\nu\le R}D(\nu\|P).
$$

The same limit holds if $\mathcal Q_n$ is restricted to the unknown iid products $(u v^{\mathsf T})^{\otimes n}$.

Proof. Put $d=|\mathcal X||\mathcal Y|$ and $k=|\mathcal X|+|\mathcal Y|$. For a joint $n$-type $\nu$, let $\mathsf T_\nu$ be its type class. If $U$ is permutation invariant, it is uniform conditional on each $X$-type. For a fixed $y^n$ of type $\nu_Y$, the fraction of the $X$-type class compatible with joint type $\nu$ is

$$
\frac{|\mathsf T_\nu|}{|\mathsf T_{\nu_X}||\mathsf T_{\nu_Y}|}
\le(n+1)^k e^{-nI_\nu}.
$$

The fraction is independent of the particular $y^n$, since permutations act transitively on its type class. Conditioning on $y^n$ and the $X$-type proves this bound for $(U\times V)(\mathsf T_\nu)$ even when $V$ has arbitrary dependence across positions. Interchanging the coordinates proves the bound when only $V$ is invariant. Accept $P$ exactly on types with $I_\nu>R+(k+d+1)\log(n+1)/n$. There are at most $(n+1)^d$ types, so $\beta_n\le e^{-nR}$. Under $P^{\otimes n}$ the probability of a type is at most $e^{-nD(\nu\|P)}$. Summation and compactness give the lower bound on the asserted exponent: minima over $I_\nu\le R+o(1)$ tend to the minimum over $I_\nu\le R$.

Conversely fix $\nu$ with $I_\nu<R$ and approximate it by $n$-types $\nu_n$. Under $Q_n=(\nu_{n,X}\nu_{n,Y})^{\otimes n}$, the type has probability at least $(n+1)^{-d}e^{-nI_{\nu_n}}$. Conditional on that joint type, both $Q_n$ and $P^{\otimes n}$ are uniform. Thus every admissible test has conditional acceptance at most $(n+1)^d e^{-n(R-I_{\nu_n})}\to0$. Its $P$-error is at least $(1-o(1))(n+1)^{-d}e^{-nD(\nu_n\|P)}$. This bounds the upper exponent by $D(\nu\|P)$. For $I_\nu=R>0$, use $\nu_t=(1-t)\nu+t\nu_X\nu_Y$: its marginals stay fixed, $I_{\nu_t}\le(1-t)I_\nu<R$, and $D(\nu_t\|P)\to D(\nu\|P)$ by positivity of $P$. This includes the boundary in the converse. The converse products are iid and the achieving test works for the larger class, proving both claims. This argument does not extend the positive-table boundary step to tables with zeros, since that mixing can leave their support.

**Lemma 16.2 (Affine variational identity and all active laws).** For $0<z<1$,

$$
\ell(z)=\min_\nu\{zD(\nu\|P)+(1-z)I_\nu\}
=(1-z)I_z^{\downarrow\downarrow}(X:Y),
$$

where $I_z^{\downarrow\downarrow}=\min_{u,v}D_z(P\|u v^{\mathsf T})$ is exactly Eq. (58) of Tomamichel–Hayashi. Every minimizing $\nu$ is the normalized tilt $P^zQ^{1-z}/A_z(Q)$ of an affinity-maximizing product $Q$, and conversely every such tilt minimizes the displayed expression. In each case $Q=\nu_X\nu_Y$.

Proof. For a fixed product $Q$, on its support the Gibbs identity gives

$$
zD(\nu\|P)+(1-z)D(\nu\|Q)
=D\!\left(\nu\middle\|\frac{P^zQ^{1-z}}{A_z(Q)}\right)-\log A_z(Q).
$$

Outside that support the left side is infinite. Minimizing first over $\nu$ and then over products, or in the opposite order, gives the identity, since $\min_{u,v}D(\nu\|uv^{\mathsf T})=I_\nu$. A minimizing pair must attain both minima: the Gibbs equality fixes the tilt, and the KL marginal decomposition fixes $Q=\nu_X\nu_Y$. Conversely, pairing a maximizing $Q$ with its tilt attains the joint minimum and therefore both separate minima. In particular every maximizing product is interior: fixing either marginal gives a strictly positive coefficient for each coordinate power with exponent $1-z<1$, so opening a missing coordinate strictly improves the affinity. The Rényi identity follows directly from $D_z(P\|Q)=\log A_z(Q)/(z-1)$.

**Theorem 16.3 (Binary all-positive-rate Rényi equality).** If $|\mathcal X|=|\mathcal Y|=2$ and $P$ is strictly positive, then, for every $R>0$ and for either sampling class of Theorem 16.1,

$$
e_P(R)=\sup_{0<z<1}\frac{\ell(z)-(1-z)R}{z}
=\sup_{0<z<1}\frac{1-z}{z}\bigl(I_z^{\downarrow\downarrow}(X:Y)-R\bigr).
$$

This is the all-positive-rate extension of the first formula in Eq. (57) for positive binary tables, allowing all orders $0<z<1$. For $R\ge I_P$ the value is zero.

Proof. If $P$ is independent, $\ell=0$ and both sides are zero. Otherwise relabel one coordinate if necessary to make its determinant positive. Theorem 15.1 and its reflection symmetry show that all active products have the same partial tilt derivative at every interior $z$, not just at the Chernoff minimizer. The compact envelope argument of Theorem 15.2 makes $\ell$ differentiable. It is concave by Lemma 16.2, and its derivative is continuous in the interior (a derivative has the intermediate-value property, excluding jumps of this monotone derivative).

Let $\nu_z$ be any active tilt. Lemma 16.2 and the supporting affine function give

$$
\ell'(z)=D(\nu_z\|P)-I_{\nu_z},\qquad
I_{\nu_z}=\ell(z)-z\ell'(z).
$$

Thus its mutual information is a continuous function of $z$, independent of the choice of active product. Comparison in Lemma 16.2 with any fixed point mass $\delta$ gives $(1-z)I_{\nu_z}\le zD(\delta\|P)$, so $I_{\nu_z}\to0$ as $z\downarrow0$. Comparison with $\nu=P$ gives $zD(\nu_z\|P)\le(1-z)I_P$, so $\nu_z\to P$ and $I_{\nu_z}\to I_P$ as $z\uparrow1$. For $0<R<I_P$, some interior $z$ therefore has $I_{\nu_z}=R$. Every $\nu$ with $I_\nu\le R$ obeys

$$
D(\nu\|P)\ge\frac{\ell(z)-(1-z)I_\nu}{z}
\ge\frac{\ell(z)-(1-z)R}{z}.
$$

At the chosen $z$, $\nu_z$ attains equality, proving the formula. If $R\ge I_P$, the constrained minimum is zero using $P$; every affine bound is nonpositive because $\ell(z)\le(1-z)I_P$, and its limit as $z\uparrow1$ is zero. Relabeling preserves all quantities and both sampling classes.

**Theorem 16.4 (Exact diagonal-dominant ternary coexistence).** Put

$$
z_0=\frac37,\quad \beta_0=\frac47,\quad s_*=4^{1/7},\quad U=s_*^4,
\quad \rho=\frac2{U-2},\quad L=\rho^{7/3},\quad b=\frac1{3L+6}.
$$

On $\{1,2,3\}^2$, let $P_{ii}=Lb$ and $P_{ij}=b$ for $i\ne j$. This is strictly positive and diagonal dominant. At $z_0$, its maximizing products are exactly $u u^{\mathsf T}$ with $u=(1/3,1/3,1/3)$ or one of the three permutations of $(2/3,1/6,1/6)$. Set $F_0=F(z_0)=b^{3/7}(\rho+2)3^{-1/7}$ and $R_0=-\log F_0>0$. The normalized active slopes $\sigma=\partial_z A_{z_0}(u u^{\mathsf T})/F_0$ satisfy

$$
\begin{aligned}
\sigma_+&=-\log(3L+6)+\frac{\rho}{\rho+2}\log L+2\log3
\in(17/100,19/100),\\
\sigma_-&=-\log(3L+6)+\frac{\rho(U^2+2)}{3U(\rho+2)}\log L
+2\log3-\tfrac23\log2
\in(-13/100,-11/100).
\end{aligned}
$$

The plus sign labels the uniform product; the minus sign labels each ordered product.

Proof. The powered matrix is $P^{z_0}=b^{z_0}[(\rho-1)I+\mathbf1\mathbf1^{\mathsf T}]$, a positive definite matrix. Cauchy–Schwarz in its matrix inner product bounds an arbitrary bilinear affinity by the geometric mean of its two equal-marginal affinities. Equality forces the marginal-power vectors to be proportional, hence their normalized marginals equal. Maximizing marginals are interior by the argument in Lemma 16.2. It remains to maximize, on the ternary simplex,

$$
G(u)=\kappa\sum_i u_i^{2\beta_0}+S^2,
\qquad \kappa=\rho-1>0,\quad S=\sum_i u_i^{\beta_0}.
$$

The stationary coordinates have a common value of $\phi(x)=\kappa x^{2\beta_0-1}+Sx^{\beta_0-1}$. With $S$ fixed, $\phi'$ has exactly one positive zero and changes there from negative to positive. Thus there are at most two coordinate sizes. If two larger coordinates are equal, perturb them oppositely. The first variation of $S$ vanishes, while the second variation of $G$ is $4\beta_0\phi'(u_{\rm large})>0$. Such a point cannot maximize. Every nonuniform maximum consequently has the form $u=(s^7,1,1)/(s^7+2)$, up to permutation, with $s>1$.

Stationarity along this profile is equivalent to

$$
\kappa=K(s)=\frac{(s^4+2)(s^2+s+1)}{s^3}
=s^3+s^2+s+2/s+2/s^2+2/s^3.
$$

Direct differentiation gives the profile derivative the sign of $\kappa-K(s)$ for $s>1$. Also $K''(s)=6s+2+4/s^3+12/s^4+24/s^5>0$, $K'(1)=-6$, and $K(s)\to\infty$. The relation $s_*^7=4$ gives $K(s_*)=(4-U)/(U-2)=\kappa$. The exact bounds below give $\kappa<K(1)=9$ and $K'(s_*)>0$. Hence there are precisely two roots on $s>1$; the smaller is a strict profile minimum and the larger is $s_*$. Every global maximum is therefore uniform or one of the three stated ordered points. Their values agree, since after clearing the profile denominators the difference is

$$
\kappa(U^2+2)+(U+2)^2-3U(\kappa+3)
=(U-1)[\kappa(U-2)+U-4]=0.
$$

Existence of a maximum now makes all four candidates global maxima, with no others. The uniform value gives $F_0$. Strict Hölder makes $F_0<1$, since $P$ is not a product.

For an active product the normalized tilt has both marginals $u$ by Lemma 16.2. Differentiating the affinity thus gives $\sigma=\log b+D_{\rm diag}\log L+2H(u)$. At the uniform and ordered points the diagonal tilted masses are respectively $\rho/(\rho+2)$ and $\rho(U^2+2)/[3U(\rho+2)]$, while their marginal entropies are $\log3$ and $\log3-(\log2)/3$. These give the two explicit slopes.

Here is a runnable exact-rational certificate for their strict signs and the two inequalities used in the optimizer proof. It brackets $s_*$ by $12190136542/10^{10}$ and $12190136543/10^{10}$ and $L$ by $1962081/10^4$ and $1962082/10^4$. For $1\le x\le2$, the logarithm series with $t=(x-1)/(x+1)$ is $2\sum_{j\ge0}t^{2j+1}/(2j+1)$; after 16 terms its remainder is between zero and $2t^{33}/[33(1-t^2)]$. Range reduction uses powers of two. Thus every endpoint and assertion below is rational, with no floating-point or root-finding assumption.

```python
from fractions import Fraction as Q
def iv(x):
    return x if isinstance(x, tuple) else (Q(x), Q(x))
def add(x, y):
    a, b = iv(x); c, d = iv(y)
    return a+c, b+d
def scale(x, c):
    a, b = iv(x)
    return tuple(sorted((a*c, b*c)))
def mul(x, y):
    v = [a*b for a in iv(x) for b in iv(y)]
    return min(v), max(v)
def div(x, y):
    a, b = iv(y)
    assert a > 0
    return mul(x, (1/b, 1/a))
def logs(x):
    assert 1 <= x <= 2
    t = (x-1)/(x+1)
    v = 2*sum(t**(2*j+1)/Q(2*j+1) for j in range(16))
    return v, v+2*t**33/(33*(1-t*t))
def logp(x):
    assert x >= 1
    k = 0
    while x > 2:
        x /= 2; k += 1
    return add(logs(x), scale(logs(Q(2)), k))
def logiv(x):
    a, b = iv(x)
    return logp(a)[0], logp(b)[1]
s = Q(12190136542, 10**10), Q(12190136543, 10**10)
assert s[0]**7 < 4 < s[1]**7
u = s[0]**4, s[1]**4
rho = div(2, add(u, -2))
L = Q(1962081, 10000), Q(1962082, 10000)
assert L[0]**3 < rho[0]**7 and rho[1]**7 < L[1]**3
assert rho[1] < 10
x = s[0]
assert 3*x*x+2*x+1-2/x**2-4/x**3-6/x**4 > 0
du = div(rho, add(rho, 2))
do = div(mul(rho, add(mul(u, u), 2)), scale(mul(u, add(rho, 2)), 3))
shared = add(scale(logiv(add(scale(L, 3), 6)), -1), scale(logiv(3), 2))
sp = add(shared, mul(logiv(L), du))
sm = add(add(shared, mul(logiv(L), do)), scale(logiv(2), Q(-2, 3)))
assert Q(17, 100) < sp[0] < sp[1] < Q(19, 100)
assert Q(-13, 100) < sm[0] < sm[1] < Q(-11, 100)
print("EXACT_TERNARY_COEXISTENCE_CERTIFICATE_PASSED")
```

**Corollary 16.5 (Strict saddle gap and an attained open rate interval).** For the ternary $P$ of Theorem 16.4, $z_0$ is the unique minimizer of $F$, and

$$
\max_{Q\text{ product}}\inf_{0<z<1}A_z(Q)
<\inf_{0<z<1}\max_{Q\text{ product}}A_z(Q)=F_0.
$$

Let $\nu_-,\nu_+$ be respectively an ordered and the uniform active tilt, and set

$$
I_-=R_0+\tfrac37\sigma_-,\quad
I_+=R_0+\tfrac37\sigma_+,\qquad
D_\pm=R_0-\tfrac47\sigma_\pm.
$$

These are exactly $(I_{\nu_\pm},D(\nu_\pm\|P))$, and $0<I_-<R_0<I_+<I_P$. For every $I_-<R<I_+$, in both sampling classes of Theorem 16.1,

$$
e_P(R)>\sup_{0<z<1}\frac{\ell(z)-(1-z)R}{z}
=\frac{R_0-(4/7)R}{3/7}.
$$

At either endpoint $I_\pm$ equality holds. In particular the open interval contains $(R_0-33/700,R_0+51/700)$ and $e_P(R_0)>R_0$, whereas the full-order Rényi expression equals $R_0$ there.

Proof. Each fixed-product affinity is convex in $z$. The tangent of the positive-slope active profile forces $F(z)>F_0$ for $z>z_0$; the negative-slope profile forces the same for $z<z_0$. If the two ordered optimum values were equal, upper semicontinuity of $Q\mapsto\inf_z A_z(Q)$ on the compact product simplex would supply an attaining $Q$. The inequalities $\inf_z A_z(Q)\le A_{z_0}(Q)\le F_0$ would both be equalities. This would be one of the four active products, with zero derivative at its interior profile minimum, contradicting Theorem 16.4. This proves the strict saddle gap.

For any active tilt, Lemma 16.2 and the fixed-product derivative give $D-I=-\sigma$ and $z_0D+(1-z_0)I=R_0$, proving the endpoint formulas. Both $I$ and $D$ are positive: diagonal scaling of $P^{z_0}$ leaves rank greater than one, so its tilt is not independent; a tilt equal to $P$ would force its product $Q$ to equal $P$, also impossible. Comparison of the affine minimum with $\nu=P$ gives $R_0\le(1-z_0)I_P$, and hence $I_+\le I_P-z_0D_+/(1-z_0)<I_P$. The slope signs give the remaining ordering and the stated rational interval bounds.

For any $\nu$ with $I_\nu\le R$, Lemma 16.2 gives $D(\nu\|P)\ge[R_0-(1-z_0)R]/z_0$. Equality would force $I_\nu=R$ and make $\nu$ an affine minimizer at $z_0$. Lemma 16.2 and the complete active set show that its mutual information must then be $I_-$ or $I_+$. Compactness of the constrained simplex therefore makes the inequality strict at every intermediate rate. To identify the Rényi supremum there, interpolate the two points $(I_-,D_-)$ and $(I_+,D_+)$ in the plane to a point with first coordinate $R$. Every affine support inequality from Lemma 16.2 lies below its second coordinate, while the $z_0$ support equals that coordinate. This proves the displayed supremum without asserting that the interpolated point is realized by a single law. At the endpoints the actual tilted laws attain the bound.

One can also express the symmetric obstruction as $\min_\nu\max\{D(\nu\|P),I_\nu\}>R_0$. Indeed equality or a smaller value would contradict $e_P(R_0)>R_0$, and the minimum is attained. This minimum equals $-\log\max_Q\inf_z A_z(Q)$: write $I_\nu=\min_QD(\nu\|Q)$, commute the two minima through the maximum with fixed $D(\nu\|P)$, and use the simple Chernoff variational identity for each fixed $Q$. That identity follows by minimizing the Gibbs formula over $\nu$ and maximizing its affine weight over $z\in[0,1]$; on the support of $Q$ this is convex minimax on compact simplexes, and the endpoint values are the one-sided limits. Thus both the saddle obstruction and the rate interval describe the external product-law experiment, with the iid portion consistent with Lapidoth–Pfister's prior biconjugate theorem and different Example 14.

**Corollary 16.6 (Sharp resampling time and complete equality cases).** On the uniform three-point probability space let $E$ be averaging, $p=7/4$, and $\lambda=(\rho-1)/(\rho+2)$. For every real function $f$,

$$
\lambda E(f^2)+(1-\lambda)(Ef)^2\le(E|f|^p)^{2/p}.
$$

Equality holds exactly for constant functions and scalar multiples of permutations of $(U,1,1)$, including zero. No larger $\lambda$ satisfies the inequality for every $f$. The Markov semigroup $S_t=\exp[-t(I-E)]$ is contractive from $L^p$ to $L^2$ exactly for $t\ge-\tfrac12\log\lambda$, with those same equality cases at the threshold.

Proof. Replacing $f$ by $|f|$ increases the left side strictly if nonzero entries have opposite signs, since $1-\lambda>0$. For nonnegative nonzero $f$ put $u_i=f_i^p/\sum_jf_j^p$. After scaling, the inequality is precisely $G(u)\le(\rho+2)3^{1-2/p}$, the uniform maximum in Theorem 16.4. That theorem gives all equality cases; the ordered vector has $f$-ratio $4^{1/p}:1:1=U:1:1$. The quadratic form increases strictly with $\lambda$ on a nonconstant vector, proving sharpness using an ordered equality vector. Finally $S_t=E+e^{-t}(I-E)$ is self-adjoint and $S_t^2=E+e^{-2t}(I-E)$, so $\|S_tf\|_2^2=\langle f,S_{2t}f\rangle$ is exactly the displayed quadratic form with parameter $e^{-2t}$. This proves the time threshold and equality transfer. The two equality types have the opposite tilt slopes in Theorem 16.4; this is the equality mechanism relating sharp resampling to failure of the testing saddle, without a priority claim about hypercontractivity.

The strict saddle gap also survives all sufficiently small positive entry perturbations, including ones breaking permutation symmetry. If $|\log P'_{ij}-\log P_{ij}|\le\epsilon$, every affinity, and hence each of the two ordered optimum values, changes by a factor between $e^{-\epsilon}$ and $e^\epsilon$. Their logarithmic gap changes by at most $2\epsilon$. Taking $\epsilon$ less than half the original positive gap proves persistence; exact coexistence and its equality classification are asserted for the displayed symmetric table.

**Proposition 16.7 (Complete triangular fixed-tilt classification and block count).** For $M=\left(\begin{smallmatrix}r&A\\0&t\end{smallmatrix}\right)$ with $r,A,t>0$ and $r+A+t=1$, every fixed-$z$ maximizing product is interior. It is unique if $r\ne t$. If $r=t$, let $\eta=(1-z)/z$ and let $d_*$ be the unique solution of

$$
d_*=\log(A/r)+\eta\log(1+e^{-d_*}).
$$

There is one maximizing product if $\eta/(1+e^{d_*})\le1$, and two otherwise, exchanged by $(p,q)\mapsto(1-q,1-p)$. Their partial tilt derivatives agree. In Theorem 15.5 the product-block maximizers for this triangular support also factor over time, giving $m_z^n$ fixed-tilt maximizers and one or $2^n$ saddle products according as $m_{z_*}=1$ or $2$.

Proof. A boundary maximizer, after optimizing its nondeterministic marginal, is the normalized restriction of $M$ to a row or column. A restriction containing two cells makes opening the deterministic marginal strictly improve the affinity, since both remaining coefficients are positive. A one-cell restriction is a diagonal point mass, from which an adjacent positive cell gives the same improvement in the other coordinate. Thus no boundary product maximizes; strict coordinate concavity gives unique best responses.

Use log odds $x,y$, $\beta=1-z$, $u=\beta x+z\log(A/t)$, $v=-\beta y+z\log(A/r)$, and $B(w)=\log(1+e^{-w})$. The best-response equations, obtained by differentiating in the two marginal probabilities, are

$$
u=\log(A/t)+\eta B(v),\qquad v=\log(A/r)+\eta B(u).
$$

Put $s=(u-v)/2$, $d=(u+v)/2$, $c=\tfrac12\log(A^2/(rt))$ and $H=\tfrac12\log(r/t)$. The equations become

$$
d=c+\tfrac\eta2[B(d+s)+B(d-s)],\qquad
W(s):=s+\tfrac\eta2[B(d+s)-B(d-s)]=H.
$$

For each $s$ the first equation has a unique solution $d(s)$: its left side minus right side is strictly increasing from minus to plus infinity. It is even and $d(s)\ge c$. For $s\ge0$, set $a=\eta/(1+e^{d+s})$, $b=\eta/(1+e^{d-s})$. Implicit differentiation gives

$$
d'(s)=\frac{b-a}{2+a+b}\ge0,\qquad W'(s)=\frac{2(1-ab)}{2+a+b}.
$$

For $g(w)=\log[\eta/(1+e^w)]$, $g'$ is negative and strictly decreasing. The partial derivatives of $g(d+s)+g(d-s)$ in $s>0$ and $d$ are respectively $g'(d+s)-g'(d-s)<0$ and $g'(d+s)+g'(d-s)<0$. Hence $ab$ strictly decreases on $s>0$. Since $d\ge c$, $a\to0$ and $b\le\eta$; thus $W'\to2/(2+b)$ up to a vanishing error and is eventually bounded below by a positive constant. Consequently $W$ is odd, tends to infinity, and on the positive axis either increases throughout or first decreases to one minimum and then increases.

If $r>t$, the stated reflection preserves off-diagonal product masses and exchanges diagonal masses, so a maximizing product has $x+y\ge0$. It then has $s=[\beta(x+y)+z\log(r/t)]/2>0$. The positive-axis shape gives exactly one root of $W(s)=H>0$, proving uniqueness. Joint reversal followed by transposition covers $r<t$. If $r=t$, the central root is $s=0$, $d=d_*$. When $a b\le1$ there, it is the sole root. Otherwise there are three roots; the center is a strict profile minimum, since the product of the two log-odds response derivatives is $[\eta/(1+e^{d_*})]^2>1$. Existence and reflection make the remaining pair global maxima. Reflection preserves the affinity for every $z$ when $r=t$, so their partial tilt derivatives agree. This supplies all least-favorable products at $z_*$ directly, with the saddle already ensured by Theorem 15.3.

For the block assertion, condition on the first symbols as in Theorem 15.5. Interior first marginals make every allowed first-symbol pair contribute positively, so equality forces the conditional product on the remaining $n-1$ positions to maximize for each allowed pair. Inductively it is a tensor of one-step maximizers. The bipartite support graph has edges $(0,0),(0,1),(1,1)$ and is connected. At every later position, each optimal row marginal has a unique optimal column partner, and conversely, by strict best-response concavity. Following these three edges forces all conditional choices at that position to agree across the first symbols. Induction proves the full temporal factorization. The $m_z$ choices at each time yield $m_z^n$ distinct products. The common active derivative and the envelope minimum make every factor's derivative zero at $z_*$, giving precisely the stated saddle count.

The supplied derivations are `universal-chernoff/hoeffding-transfer.txt`, `ternary-obstruction.txt`, `ternary-certificate.py`, `ternary-semigroup.txt` and `triangular-support.txt` (2026-12-03), assembled here by Codex with the exact-rational certificate replayed. The local extracts of Tomamichel–Hayashi v3 and Lapidoth–Pfister v3 were read for the cited scope. Independent audit and release are caller-owned; this continuation asserts ordinary mathematical proofs and finite rational calculations, with no external-priority or Lean-verification claim. Earlier manuscript bytes, numbering, authorship, source metadata and licenses are retained.

## 追加锚（本行以下为增补区）

## 17. Zero-cell binary rates and the minimal rectangular asymmetric gap

This appendix follows merged [Theory #265](https://github.com/the-omega-institute/trureturing-source-theories/pull/265), at canonical `dev` revision `968be6cdba0a49993a071624989f9e14368bb0e5`. It completes the zero-cell rate boundary left explicit in Theorem 16.1, then gives a strictly positive $2\times3$ asymmetric Hoeffding duality gap of minimal total alphabet size. The sampling classes, errors, $e_P(R)$, $F$, $\ell$ and $I_z^{\downarrow\downarrow}$ are those of §16, now with $D(\nu\|P)=+\infty$ unless $\nu$ is supported on $S=\operatorname{supp}P$. Zero to a positive power is zero. The Tomamichel–Hayashi and Lapidoth–Pfister antecedents and the external product-experiment scope in §16 remain in force: in particular Lapidoth–Pfister already established general failure and a ternary example. This section asserts neither priority nor a $2\times3$ symmetric Chernoff gap; the positive $3\times3$ symmetric gap remains Theorem 16.4 and Corollary 16.5. It makes no additional UC-network reduction or Lean-proof claim.

**Theorem 17.1 (Every nonnegative binary law, at every positive rate).** For any normalized nonnegative $2\times2$ law $P$, every $R>0$, and either sampling class of Theorem 16.1,

$$
e_P(R)=\min_{\substack{\nu\in\Delta(S)\\ I_\nu\le R}}D(\nu\|P)
=\sup_{0<z<1}\frac{\ell(z)-(1-z)R}{z}
=\sup_{0<z<1}\frac{1-z}{z}\bigl(I_z^{\downarrow\downarrow}(X:Y)-R\bigr).
$$

The value is zero for $R\ge I_P$. In particular, for $P=\operatorname{diag}(1/2,1/2)$ it is $[\log2-R]_+$, despite the corner of $\ell$ at $z=1/2$.

Proof. If $\det P=0$, $P$ is a product (also when a marginal is deterministic), so $a_n(R)\ge1-e^{-nR}$, $F(z)=1$ and all asserted values are zero. Otherwise relabel one coordinate so $\det P>0$. The diagonal entries are positive; the support is full, triangular up to transposition, or diagonal. The full-support case is Theorem 16.3.

The type proof of Theorem 16.1 applies on $\Delta(S)$: unsupported types have $P$-probability zero, supported types approximate every supported law, and $D(\cdot\|P)$ is continuous on this compact simplex. Only approximation of $I_\nu=R>0$ from below needs repair. For triangular support write $\nu=\left(\begin{smallmatrix}x&1-x-y\\0&y\end{smallmatrix}\right)$. Then

$$
I_\nu=-(1-x)\log(1-x)-(1-y)\log(1-y)+(1-x-y)\log(1-x-y).
$$

Positive information forces $x,y>0$. Mixing toward the supported off-diagonal point replaces them by $(1-\epsilon)x,(1-\epsilon)y$. Where $1-x-y>0$, the partial derivatives are $\log[(1-x)/(1-x-y)]$ and $\log[(1-y)/(1-x-y)]$, both strictly positive. Thus every such mixture strictly lowers information. If initially $x+y=1$, the same conclusion follows by continuity at zero and strict decrease on every positive mixture interval. Divergence tends to its original value. For diagonal support, $I_\nu=h(x)$ for $\nu=\operatorname{diag}(x,1-x)$; mix toward its more massive diagonal point, choosing either at equality. Binary entropy strictly decreases from any positive value and divergence remains continuous. These support-preserving approximations supply precisely the missing converse boundary step; compactness supplies the direct bound as before. This proves the constrained type formula for both sampling classes.

The Gibbs argument of Lemma 16.2 remains valid on $S\cap\operatorname{supp}Q$, giving

$$
\ell(z)=\min_{\nu\in\Delta(S)}\{zD(\nu\|P)+(1-z)I_\nu\}.
$$

Its equality classification also remains valid: all minimizers are normalized tilts of maximizing products and each such product is the product of its tilt's marginals. For triangular $P$, Proposition 16.7 gives either a unique interior optimizer or a reflected pair with identical partial tilt derivatives. Hence $\ell$ is differentiable at every interior $z$, including its bifurcation. Indeed on a closed interior tilt interval the partial derivatives of the affinity are continuous on the compact product simplex, using $t^{1-z}\log t\to0$ at $t=0$ and omitting $P$'s zero cells; the compact envelope argument applies.

For unequal diagonal $P=\operatorname{diag}(r,t)$, Proposition 15.4 gives

$$
F(z)=\begin{cases}\max(r,t)^z,&0<z\le1/2,\\
(r^{z/(2z-1)}+t^{z/(2z-1)})^{2z-1},&1/2<z<1.
\end{cases}
$$

At $z=1/2$ the unique optimizer is the larger diagonal point mass. Its partial logarithmic derivative is $\log\max(r,t)$, and the same compact envelope argument proves differentiability there; away from that order the optimizer is unique as well. Thus in both triangular and unequal-diagonal cases $\ell$ is differentiable and concave, with continuous derivative. For every active tilt $\nu_z$,

$$
I_{\nu_z}=\ell(z)-z\ell'(z),\qquad
\ell'(z)=D(\nu_z\|P)-I_{\nu_z}.
$$

Comparison with any supported point mass $\delta$ gives $(1-z)I_{\nu_z}\le zD(\delta\|P)$, hence $I_{\nu_z}\to0$ at zero. Comparison with $P$ gives $zD(\nu_z\|P)\le(1-z)I_P$, hence $\nu_z\to P$ and $I_{\nu_z}\to I_P$ at one. The continuous information therefore attains every $0<R<I_P$. The active tilt at that information attains the affine lower bound, proving the Rényi equality. For $R\ge I_P$, use $P$ in the constrained minimum and let $z\uparrow1$ in the dual, whose value tends to zero.

Finally, on balanced diagonal support $D(\nu\|P)=\log2-I_\nu$, and every entropy in $[0,\log2]$ occurs. This proves the stated constrained minimum. Here $\ell(z)=z\log2$ for $z\le1/2$ and $(1-z)\log2$ for $z\ge1/2$. For $R<\log2$ the dual is attained at $1/2$ and equals $\log2-R$; for $R\ge\log2$ its supremum is zero as $z\uparrow1$. At $z=1/2$ every product with common marginal $(p,1-p)$ maximizes and its normalized tilt is $\operatorname{diag}(p,1-p)$. Their entropies fill the entire missing subgradient interval; differentiability at this balanced corner is neither true nor needed.

**Theorem 17.2 (Exact rectangular coexistence and its slope difference).** Put $z_0=1/5$ and, for $0\le p\le1$,

$$
A(p)=p^4+(1-p)^4,\quad C(p)=(p^{4/5}+(1-p)^{4/5})^5,\quad
K(y)=\frac{2-C(p)}{A(p)-1/8},\qquad p=\frac{y^5}{1+y^5},\quad y>1.
$$

Define $B(w)$ and the exact root by

$$
\begin{aligned}
B(w)&=7w^{10}+146w^9+1295w^8+6342w^7+18599w^6+33054w^5\\
&\quad+34212w^4+18520w^3+3944w^2-272w-160,\\
B(w_*)&=0,\quad w_*>0,\quad
y_* =\frac{w_*+2+\sqrt{(w_*+2)^2-4}}2,\\
\frac{1488203562409}{10^{12}}&<y_*<\frac{1488203562410}{10^{12}},\quad
p_* =\frac{y_*^5}{1+y_*^5},\quad k_* =K(y_*).
\end{aligned}
$$

For $P_0=[\left(\begin{smallmatrix}k_*&0&1\\0&k_*&1\end{smallmatrix}\right)]/[2(k_*+1)]$, exactly three products maximize the $z_0$ affinity. Their row marginals are $(p,1-p)$ with $p=1/2,p_*,1-p_*$; their unique column marginals are

$$
q(p)=\frac{(k_*p^4,\ k_*(1-p)^4,\ C(p))}{H},\qquad H=k_*/8+2.
$$

All three are nondegenerate maxima after profiling over $q$. Write $\sigma_c,\sigma_o$ for the central and either ordered logarithmic affinity derivative, respectively. With $t=1-p_*$, $C=C(p_*)$, and

$$
\begin{aligned}
\Delta={}&-25k_*[p_*^4\log p_*+t^4\log t]\\
&-5C\left[\log C+\frac{y_*^4\log p_*+\log t}{y_*^4+1}\right]
-\frac{25k_*}{8}\log2,
\end{aligned}
$$

the exact slope difference and its strict certificate are

$$
\frac{14}{100}<\Delta<\frac{15}{100},\qquad
\sigma_o-\sigma_c=\frac{\Delta}{5H}>0.
$$

Proof. For a fixed row marginal and any tilt, put $c_j=\sum_iP_{ij}^z u_i^{1-z}$. Hölder, or strict concavity in the column marginal, gives the unique best response $q_j=c_j^{1/z}/\sum_l c_l^{1/z}$ when all $c_j>0$, and the optimized affinity $(\sum_jc_j^{1/z})^z$. Thus for the unnormalized table at $z_0$ the profiled sum is $H(p)=k_*A(p)+C(p)$ and the normalized affinity is $(H(p)/[2(k_*+1)])^{1/5}$. At $p=1/2$ it is based on $H=k_*/8+2$.

Exact differentiation gives

$$
K'(y)=\frac{160y^{13}(y-1)(y+1)(y^2+1)B(y+y^{-1}-2)}{(7y^{10}+10y^5+7)^2(y^4+y^3+y^2+y+1)^3}.
$$

The coefficients of $B$ have exactly one sign change, $B(0)<0$, and its leading coefficient is positive. Descartes' rule, counting multiplicity, gives exactly one positive root, and it is simple. Since $y+y^{-1}-2$ strictly increases on $y>1$, $K$ strictly decreases to $y_*$ and strictly increases thereafter, with $K''(y_*)>0$. Also $K(1+)=16/15$, so $k_*<16/15$. For $p>1/2$,

$$
H(1/2)-H(p)=(A(p)-1/8)(K(y)-k_*)\ge0,
$$

with equality only at $p_*$. Reflection supplies $1-p_*$. The endpoints are strictly lower, since $K$ strictly increases beyond $y_*$ and has its finite limit at infinity. The center is nondegenerate because $A''(1/2)=6$ and $H''(1/2)=6(k_*-16/15)<0$. At $p_*$ the displayed difference and $K''(y_*)>0$ prove a strictly negative second derivative. Thus these are all global maxima, each interior, and their column responses are the stated positive vectors.

For general tilt at fixed $k_*$ set

$$
H_z(p)=k_*[p^{(1-z)/z}+(1-p)^{(1-z)/z}]
+(p^{1-z}+(1-p)^{1-z})^{1/z}.
$$

Differentiation at $z_0$ gives the first two terms in $\Delta$ for the ordered point and $\partial_zH_z(1/2)|_{z_0}=(25k_*/8)\log2$ for the center. The logarithmic derivative of $(H_z/[2(k_*+1)])^z$ at a tie differs by $z_0\Delta/H$, giving the formula. Profiling has not changed the partial tilt slope of each active product: the unique interior column optimum has zero derivative in its feasible column directions. The following standalone Python replay proves the root bracket and strict rational bounds. It uses only rational arithmetic. For $1\le x\le2$, the 16-term logarithm sum has positive remainder at most $2a^{33}/[33(1-a^2)]$, $a=(x-1)/(x+1)$; reduction by powers of two and $\log x=-\log(1/x)$ cover the other arguments.

```python
from fractions import Fraction as Q
def iv(x):
    return x if isinstance(x, tuple) else (Q(x), Q(x))
def add(x, y):
    a, b = iv(x); c, d = iv(y)
    return a+c, b+d
def scale(x, c):
    return tuple(sorted(a*c for a in iv(x)))
def mul(x, y):
    v = [a*b for a in iv(x) for b in iv(y)]
    return min(v), max(v)
def div(x, y):
    a, b = iv(y)
    assert a > 0
    return mul(x, (1/b, 1/a))
def power(x, n):
    a, b = iv(x)
    assert a >= 0
    return a**n, b**n
def logs(x):
    assert 1 <= x <= 2
    a = (x-1)/(x+1)
    v = 2*sum(a**(2*j+1)/Q(2*j+1) for j in range(16))
    return v, v+2*a**33/(33*(1-a*a))
def logp(x):
    assert x >= 1
    k = 0
    while x > 2:
        x /= 2; k += 1
    return add(logs(x), scale(logs(Q(2)), k))
def logiv(x):
    a, b = iv(x)
    return logp(a)[0], logp(b)[1]
def logprob(x):
    return scale(logiv(div(1, x)), -1)
def B(w):
    v = Q(0)
    for c in (7,146,1295,6342,18599,33054,34212,18520,3944,-272,-160):
        v = v*w+c
    return v
y = Q(1488203562409, 10**12), Q(1488203562410, 10**12)
assert B(y[0]+1/y[0]-2) < 0 < B(y[1]+1/y[1]-2)
fifth = power(y, 5)
p = tuple(a/(1+a) for a in fifth)
t = div(1, add(fifth, 1))
y4 = power(y, 4)
C = div(power(add(y4, 1), 5), power(add(fifth, 1), 4))
A = add(power(p, 4), power(t, 4))
k = div(add(2, scale(C, -1)), add(A, Q(-1, 8)))
assert 0 < k[0] <= k[1] < Q(16, 15)
outer = add(mul(power(p, 4), logprob(p)), mul(power(t, 4), logprob(t)))
inner = div(add(mul(y4, logprob(p)), logprob(t)), add(y4, 1))
ordered = add(scale(mul(k, outer), -25), scale(mul(C, add(logiv(C), inner)), -5))
central = scale(mul(k, logiv(2)), Q(25, 8))
delta = add(ordered, scale(central, -1))
assert Q(14, 100) < delta[0] < delta[1] < Q(15, 100)
print("EXACT_RECTANGULAR_COEXISTENCE_CERTIFICATE_PASSED")
```

**Theorem 17.3 (Positive continuation, strict rate interval and minimal alphabet size).** There is $v_0>0$ and a real-analytic function $k(v)$ near zero with $k(0)=k_*$ such that, for every $0<v<v_0$,

$$
\epsilon=v^5,\qquad
P_v=\frac1{2(k(v)+\epsilon+1)}
\begin{pmatrix}k(v)&\epsilon&1\\\epsilon&k(v)&1\end{pmatrix}>0
$$

has exactly three maximizing products at $z_0=1/5$. Their row parameters are $1/2,p(v),1-p(v)$, with $p(0)=p_*$, and their column marginals are the unique Hölder responses. If $\sigma_c(v),\sigma_o(v)$ are their logarithmic affinity slopes and $\ell_v=-\log F_v$, put

$$
I_c=\ell_v(z_0)+z_0\sigma_c(v),\qquad
I_o=\ell_v(z_0)+z_0\sigma_o(v).
$$

Then $0<I_c<I_o<I_{P_v}$. For every $I_c<R<I_o$, in both sampling classes of §16,

$$
e_{P_v}(R)>\sup_{0<z<1}\frac{\ell_v(z)-(1-z)R}{z}
=\frac{\ell_v(z_0)-(1-z_0)R}{z_0}.
$$

Equality holds at $R=I_c,I_o$. Thus total alphabet size $|\mathcal X|+|\mathcal Y|=5$ is sufficient and necessary for a strict asymmetric positive-rate gap, even allowing zero cells in the smaller alphabets.

Proof. At $z_0$, the unnormalized profiled sum for this perturbation is

$$
G(p,k,v)=[k^{1/5}p^{4/5}+v(1-p)^{4/5}]^5
+[vp^{4/5}+k^{1/5}(1-p)^{4/5}]^5+C(p).
$$

It is real analytic near the three interior maxima with $k>0$, and invariant under $p\mapsto1-p$. The implicit-function theorem at the nondegenerate ordered maximum gives a stationary branch $p=p(k,v)$ near $p_*$. For its height excess over the center,

$$
\Phi(k,v)=G(p(k,v),k,v)-G(1/2,k,v),\qquad
\partial_k\Phi(k_*,0)=A(p_*)-1/8>0.
$$

The derivative of the optimizing $p$ contributes zero by stationarity. A second implicit-function theorem therefore gives $k(v)$ with $\Phi(k(v),v)=0$. The center stays stationary by reflection, and reflection gives the third branch.

This continues global coexistence, not just stationary ties. Choose three disjoint closed interior neighborhoods of the original maxima small enough that $G_{pp}<0$ on each at $(k_*,0)$. On the compact complement the original value is separated from its maximum by a strictly positive amount. Uniform convergence of $G$ on $[0,1]$ preserves that exclusion, and uniform $C^2$ convergence on the neighborhoods preserves strict concavity there. Each neighborhood thus has exactly one maximizing critical point, the branch just constructed, and their tied heights make all three global, with no others. Normalization and taking the positive power $z_0$ preserve the maximizing set. The uniquely optimized column marginal is positive and strictly concave in its column directions.

The partial tilt derivatives converge as $v\downarrow0$: the only potentially singular new terms contain $\epsilon^{z_0}\log\epsilon\to0$, while all three row and column marginals stay interior. Thus $\sigma_o(v)-\sigma_c(v)\to\Delta/(5H)>0$. The active tilted laws have exactly the two displayed mutual informations, by Lemma 16.2 and $D-I=-\sigma$. They have positive information: the first two columns of $P_v^{\circ z_0}$ have nonzero determinant since $k(v)>\epsilon$, and multiplication by positive row and column factors preserves rank. Their divergences $D_c,D_o$ to $P_v$ are also positive: equality would make the tilt $P_v$, hence its product $Q=P_v$ by full-support Gibbs equality, contrary to that rank. Comparing the affine minimum with $\nu=P_v$ gives

$$
z_0D_j+(1-z_0)I_j=\ell_v(z_0)\le(1-z_0)I_{P_v},\qquad j=c,o,
$$

so $I_j<I_{P_v}$. At zero the exact information separation is $I_o-I_c=\Delta/(25H)$; continuity makes it positive for the asserted positive perturbations.

For $I_c<R<I_o$, every feasible $\nu$ has $D(\nu\|P_v)\ge[\ell_v(z_0)-(1-z_0)R]/z_0$. Equality forces $I_\nu=R$ and makes $\nu$ an affine minimizer at $z_0$. The complete three-product classification and Lemma 16.2 allow only $I_c$ or $I_o$, a contradiction. Compactness makes the inequality strictly positive at the constrained minimum. Interpolating the two active points $(I_j,D_j)$ in the information-divergence plane proves that every dual affine bound is at most the displayed line, while the $z_0$ bound attains it. The active tilted laws prove equality at the two endpoints. This establishes an asymmetric low-rate gap; it does not require opposed signs of the slopes or assert that $z_0$ minimizes $F_v$.

If either alphabet is a singleton, every law is independent, giving exponent and dual zero at all $R>0$. Every pair with total size below five is either of this kind or binary-binary, which Theorem 17.1 covers including all zero-cell cases. The positive $2\times3$ construction proves sufficiency at five and completes minimality.

The inputs for this appendix are the supplied derivations `binary-hoeffding-zero-cells.txt` and `rectangular-rate-gap.txt`, and the rational arithmetic in `rectangular-certificate.py` and `ternary-certificate.py` (2026-12-03). Codex assembled the proofs and the self-contained replay above; no private path is needed to check its inequalities. Earlier source bytes, numbering, authorship, metadata and licenses are retained. Independent audit and release are caller-owned.

## 追加锚（本行以下为增补区）

## 18. A positive rectangular symmetric Chernoff gap and its rational certificate

This continuation follows [Theory #266](https://github.com/the-omega-institute/trureturing-source-theories/pull/266), at pinned `dev` revision `176f2fbe6236f7d13f0c0a6e8bba852f95cec2d9`, and uses the universal binary saddle from [Theory #264](https://github.com/the-omega-institute/trureturing-source-theories/pull/264), §15. The asymmetric rate gap in Theorem 17.3 needed distinct active slopes; the symmetric Chernoff gap below requires strictly opposed nonzero slopes at the envelope minimum. Here “symmetric” describes the testing risk, not a symmetry of the displayed table. The references and sampling distinction of §16 remain in force: Tomamichel–Hayashi, [arXiv:1511.04874v3](https://arxiv.org/abs/1511.04874v3), §III-B.2, Proposition 15 and §IV-A.3, Eqs. (56)–(58), permit independent sequence laws with one permutation-invariant marginal; Lapidoth–Pfister, [arXiv:1805.11059v3](https://arxiv.org/abs/1805.11059v3), Corollary 2, Theorem 3 and Example 14, treat the iid-product tradeoff, its biconjugate and an earlier ternary counterexample. No external priority is claimed. These are external product-law experiments with the UC scope of §16 unchanged.

For a normalized positive table $P$ on finite alphabets, retain $A_z(Q)$ and $F(z)$ from §16 and put

$$
V(P)=\max_{Q=u v^{\mathsf T}}\inf_{0<z<1}A_z(Q),\qquad
W(P)=\inf_{0<z<1}\max_{Q=u v^{\mathsf T}}A_z(Q),\qquad
\Gamma(P)=\log W(P)-\log V(P).
$$

Both marginals vary freely, including boundary laws; a fixed product in $V$ is held fixed as $z$ varies. All logarithms are natural. The next theorem gives an analytic existence proof; Theorem 18.2 independently specifies a rational witness and a quantitative certificate without assuming exact coexistence for that witness.

**Theorem 18.1 (Continuation of the split binary saddle).** There is a strictly positive $2\times3$ law $P$ and an interior tilt $z_e$ at which exactly two products maximize affinity, with equal heights and strictly opposed nonzero logarithmic tilt slopes. The tilt $z_e$ uniquely minimizes $F$, and $V(P)<W(P)$.

Proof. Choose $J$ sufficiently large and take $P^0_{xy}=e^{Jxy}/(4\cosh J)$, $x,y\in\{-1,+1\}$. By Theorem 6.1 its saddle tilt $z_*$ lies strictly below the splitting threshold $z_c<1/2$: the positive root of $e^{-2Jz_c}=1-2z_c$ tends to $1/2$, whereas the uniform-branch minimizing tilt $\operatorname{atanh}(\log(\cosh J)/J)/J$ tends to zero. Near $z_*$ there are exactly two maximizing products, with equal row and column first masses $p(z)>1/2$ or $1-p(z)$. They are nondegenerate after optimizing the column marginal. To see nondegeneracy explicitly, specialize Theorem 15.1 to zero fields: its nonzero root $s>0$ satisfies $W(s)=s-\psi(s)=0$ and $W'(s)>0$, since $\psi'$ strictly decreases there and $\psi(s)/s=1$. Thus the composed best-response derivative is $\psi'(s)^2<1$. The row-profile derivative has the sign of the composed response minus the row variable, with positive smooth proportionality at its root; its second derivative is therefore strictly negative. The implicit-function theorem gives analytic maximizing branches. Reflection preserves their entire tilt profiles, so both have zero tilt slope at $z_*$ by Theorem 15.2.

For $b>0$, small $\epsilon>0$ and real $h$, multiply the first two entries in row $+$ by $e^h$, those in row $-$ by $e^{-h}$, and adjoin the column $\epsilon(1,b)^{\mathsf T}$. Call the raw table $m$ and its mass $Z(h,\epsilon)$. Hölder optimization over the column marginal gives the row-profiled affinity $[G/Z]^z$, where

$$
\begin{aligned}
G(p,z,h,\epsilon)&=\sum_{j=1}^2
\left[e^{zh}(P^0_{+j})^z p^{1-z}
+e^{-zh}(P^0_{-j})^z(1-p)^{1-z}\right]^{1/z}
+\epsilon C_z(p;b),\\
C_z(p;b)&=[p^{1-z}+b^z(1-p)^{1-z}]^{1/z}.
\end{aligned}
$$

The linear expression in $\epsilon$ extends analytically through zero near the two interior maxima. Their disjoint small neighborhoods can be chosen with $G_{pp}<0$ at the base. The compact complement in $[0,1]$ has strictly smaller height. Uniform convergence on $[0,1]$ and uniform $C^2$ convergence on those neighborhoods preserve these properties for nearby parameters. Each neighborhood consequently contains exactly one continued local maximum, and all global maxima belong to this pair.

Write their analytic heights as $G_+,G_-$, their difference as $D$, and their common base height as $H(z)$. At $h=\epsilon=0$, stationarity gives

$$
D_h=2(2p(z)-1)H(z)>0,\qquad
D_\epsilon=C_z(p(z);b)-C_z(1-p(z);b).
$$

Indeed a normalized tilted joint law at a maximizing product has that product's marginals, by Lemma 16.2. Differentiating its raw affinity in $h$ gives $z$ times its row-sign mean; taking the $1/z$ power gives $\partial_h\log G_\pm=\pm(2p-1)$. Optimizer variations vanish by stationarity. The implicit-function theorem now gives an analytic global tie $h=h(z,\epsilon)$ with

$$
h(z,\epsilon)=-\epsilon r_b(z)+O(\epsilon^2),\qquad
r_b(z)=\frac{C_z(p(z);b)-C_z(1-p(z);b)}{2(2p(z)-1)H(z)},
$$

also after one $z$ derivative. Some fixed $b>0$ satisfies $r_b'(z_*)\ne0$. For a proof, put $d=(1-z)/z$, $\beta=1-z$, and expand locally as $b\downarrow0$:

$$
C_z(p;b)=p^d+z^{-1}p^{d-\beta}(1-p)^\beta b^z+O(b^{2z}).
$$

The remainder has $z$ derivative $O(b^{2z}(1+|\log b|))$, including differentiation of the analytic branch $p(z)$. The coefficient $K(z)$ of $b^z$ in $r_b(z)$ is positive at $z_*$, because $p>1/2$ and $d-\beta>\beta$ when $z_*<1/2$. Hence

$$
r_b'(z_*)=r_0'(z_*)+b^{z_*}[K'(z_*)+K(z_*)\log b]
+O(b^{2z_*}(1+|\log b|)).
$$

If $r_0'(z_*)\ne0$ the constant term persists; otherwise the nonzero $b^{z_*}\log b$ term dominates. Either case proves the choice of $b$ analytically.

At a tie let $\sigma_\pm$ be the partial $z$ derivatives of the two log affinities, holding $h,\epsilon$ fixed. Profiling preserves the fixed-product partial slope by stationarity of both marginal optimizations. Differentiating $z\log(G/Z)$ and the identity $D(z,h(z,\epsilon),\epsilon)=0$ gives

$$
\sigma_+-\sigma_- =\frac{zD_z}{G_+}
=-\frac{zD_hh_z}{G_+}
=\epsilon\frac{z_*D_h(z_*,0,0)}{H(z_*)}r_b'(z_*)+O(\epsilon^2)
$$

at $z=z_*+O(\epsilon)$. The mean slope on the tie is analytic and vanishes at $(z_*,0)$. Its $z$ derivative there is strictly positive. In fact the smooth binary log envelope touches from above the fixed-product log affinity through a base optimizer. The latter has second derivative equal to the variance of $\log(P^0/Q)$ under its positive tilt, strictly positive since $P^0$ is not a product. The envelope's second derivative is at least that variance. A further implicit-function theorem therefore gives $z_e=z_*+O(\epsilon)$ at which the mean slope is zero. The displayed nonzero first-order difference makes the two slopes strictly opposed for every sufficiently small positive $\epsilon$. The tied branches are exactly the global maximizers, and $m/Z$ is strictly positive.

For fixed positive $Q$, $\log A_z(Q)$ is convex as a log sum of exponentials. Its tangent at $z_e$ on the positive-slope branch is strictly above the tied value to the right, and the negative-slope branch gives the same strict inequality to the left. Thus $z_e$ uniquely minimizes $F$. Finally $Q\mapsto\inf_z A_z(Q)$ is upper semicontinuous on the compact product simplex, hence attains $V$. Equality $V=W$ would force its optimizer to maximize at $z_e$ and to minimize its own tilt profile there. Neither of the two active products has zero slope, a contradiction. This proves strict separation.

**Theorem 18.2 (Specified positive rational witness).** Set exactly

$$
a=\frac{99501602477358681656}{10^{20}},\qquad
m=\begin{pmatrix}400a&a&401/100\\a^{-1}&400a^{-1}&401/10000\end{pmatrix},\qquad
P=\frac{m}{Z},\quad Z=\sum_{ij}m_{ij}.
$$

This strictly positive rational law satisfies $\Gamma(P)>5\times10^{-13}$.

Proof. For a fixed row first mass $p$, optimizing the column marginal gives

$$
B_z(p)=\log\max_v A_z((p,1-p)v^{\mathsf T})
=z\log\frac{G_z(p)}Z,\qquad
G_z(p)=\sum_{j=1}^3[m_{0j}^zp^{1-z}+m_{1j}^z(1-p)^{1-z}]^{1/z}.
$$

Put $z_0=466435764/10^9$ and $\delta=10^{-7}$. The complete ball-arithmetic replay below proves the following derivative structure at each of $z_0,z_0+\delta,z_0-\delta$. There is exactly one local maximum in each of $(0.18,0.19)$ and $(0.80,0.825)$, and exactly one local minimum in $(0.49,0.51)$, with no other stationary points. On the seven consecutive intervals with endpoints

$$
(0.001,0.18,0.19,0.49,0.51,0.80,0.825,0.999)
$$

it certifies, respectively, the signs $G'>0,G''<0,G'<0,G''>0,G'>0,G''<0,G'<0$. The adjacent strict first-derivative signs bracket every root on the curvature intervals. Each column's derivative is positive when $p/(1-p)<m_{0j}/m_{1j}$ and negative for the reverse inequality. The checked bounds $1/999<m_{0j}/m_{1j}<999$ therefore control both omitted endpoint tails and exclude endpoint maxima. The bisection only refines the two already proved unique maxima; no numerical root guess is assumed.

Let $p_-,p_+$ be those maxima at $z_0$, and fix their unique positive Hölder column optimizers there to obtain products $Q_-,Q_+$. The replay proves

$$
\left.\partial_z\log A_z(Q_-)\right|_{z_0}<0
<\left.\partial_z\log A_z(Q_+)\right|_{z_0},\qquad
L:=\min\{B_{z_0}(p_-),B_{z_0}(p_+)\}>-1.
$$

These partial slopes equal $\partial_z B_z(p_\pm)|_{z_0}$ because the column optimizer is stationary. Convex fixed-product tangents imply $\log A_z(Q_-)\ge L$ for $z\le z_0$ and $\log A_z(Q_+)\ge L$ for $z\ge z_0$. Thus $\log W\ge L$, without any exact-height assumption at $z_0$.

For every product with $p\le1/2$, evaluate its tilt infimum at $z_0+\delta$ and optimize its column marginal. The certified derivative structure bounds its log affinity by the larger of the left local maximum and $B_{z_0+\delta}(1/2)$. For $p\ge1/2$, use $z_0-\delta$ and the right local maximum or midpoint. If $U$ is the largest of these four log values, $\log V\le U$. All eight lower-minus-upper comparisons in the replay are strictly greater than $5\times10^{-13}$, so $\Gamma\ge L-U>5\times10^{-13}$.

The following script is standalone Python 3 with `python-flint==0.6.0` (Arb), at 160-bit precision. Rational endpoints and inputs are converted to enclosing balls; strict comparisons succeed only when the entire ball has the indicated sign. Recursive subdivision certifies the full intervals. Numerical search selected $a$; the proof consists of these derivative enclosures and the convex tangent argument.

```python
from fractions import Fraction as Q
from flint import arb, ctx, fmpq

ctx.prec = 160


def point(value):
    fraction = Q(value)
    return arb(fmpq(fraction.numerator, fraction.denominator))


def segment(low, high):
    return arb(point((low + high) / 2), point((high - low) / 2))


scale = point("0.99501602477358681656")
columns = [(400 * scale, 1 / scale), (scale, 400 / scale),
           (point("4.01"), point("0.0401"))]
mass = sum(left + right for left, right in columns)
center_tilt = Q("0.466435764")
tilt_step = Q("0.0000001")
regions = list(map(Q, ("0.001", "0.18", "0.19", "0.49",
                       "0.51", "0.80", "0.825", "0.999")))
signs = [(1, 1), (2, -1), (1, -1), (2, 1), (1, 1), (2, -1), (1, -1)]


def profile(row_mass, tilt, order):
    complement = 1 - row_mass
    beta = 1 - tilt
    reciprocal = 1 / tilt
    left_weight = row_mass ** beta
    right_weight = complement ** beta
    height, gradient, curvature, tilt_gradient = (arb(0) for _ in range(4))
    for left_cell, right_cell in columns:
        left_term = left_cell ** tilt * left_weight
        right_term = right_cell ** tilt * right_weight
        column_sum = left_term + right_term
        column_power = column_sum ** reciprocal
        height += column_power
        if order in (1, 2):
            first = beta * (left_term / row_mass - right_term / complement)
            scale_derivative = reciprocal * column_power / column_sum
            gradient += scale_derivative * first
            if order == 2:
                second = beta * (beta - 1) * (left_term / row_mass**2 + right_term / complement**2)
                curvature += scale_derivative * (
                    second + (reciprocal - 1) * first**2 / column_sum
                )
        elif order == 3:
            column_tilt = (
                left_term * (left_cell / row_mass).log()
                + right_term * (right_cell / complement).log()
            )
            tilt_gradient += column_power * (
                reciprocal * column_tilt / column_sum
                - reciprocal**2 * column_sum.log()
            )
    if order == 1:
        return gradient
    if order == 2:
        return curvature
    if order == 3:
        return (height / mass).log() + tilt * tilt_gradient / height
    return tilt * (height / mass).log()


def verify_sign(low, high, tilt, order, sign, depth=0):
    value = profile(segment(low, high), tilt, order)
    if sign * value > 0:
        return 1
    assert depth < 24, (low, high, order, sign, value)
    center = (low + high) / 2
    return (verify_sign(low, center, tilt, order, sign, depth + 1)
            + verify_sign(center, high, tilt, order, sign, depth + 1))


def root_interval(low, high, tilt):
    assert profile(point(low), tilt, 1) > 0
    assert profile(point(high), tilt, 1) < 0
    for _ in range(85):
        mid = (low + high) / 2
        derivative = profile(point(mid), tilt, 1)
        if derivative > 0:
            low = mid
        else:
            assert derivative < 0
            high = mid
    return segment(low, high)


def extrema(tilt):
    counts = [
        verify_sign(low, high, tilt, order, sign)
        for low, high, (order, sign) in zip(regions, regions[1:], signs)
    ]
    # The three isolated stationary points are a maximum, a minimum,
    # and a maximum. Each maximum is strictly on its own side of 1/2.
    left = root_interval(regions[1], regions[2], tilt)
    right = root_interval(regions[5], regions[6], tilt)
    return left, right, sum(counts)


for left, right in columns:
    # This ensures each column derivative separately has the same sign
    # outside the explicitly partitioned p interval.
    assert left / right > point(Q(1, 999))
    assert left / right < 999

tilt = point(center_tilt)
left, right, count = extrema(tilt)
assert profile(left, tilt, 3) < 0
assert profile(right, tilt, 3) > 0
lower_logs = [profile(p, tilt, 0) for p in (left, right)]
assert all(value > -1 for value in lower_logs)

upper_logs = []
for direction in (1, -1):
    shifted = point(center_tilt + direction * tilt_step)
    left, right, count_shifted = extrema(shifted)
    count += count_shifted
    chosen = left if direction == 1 else right
    # Maximizing over the corresponding closed row half interval gives the
    # interior local maximum or the midpoint. The endpoints are excluded
    # by strict monotonicity up to the interior maxima.
    upper_logs.extend((profile(chosen, shifted, 0),
                       profile(point(Q(1, 2)), shifted, 0)))

differences = [lo - hi for lo in lower_logs for hi in upper_logs]
for difference in differences:
    assert difference > point("0.0000000000005"), difference

print("Certified logarithmic gap > 5e-13")
print("Stationary profile partition size:", count)
print("RATIONAL_RECTANGULAR_SYMMETRIC_GAP_PASSED")
```

**Corollary 18.3 (All alphabet shapes and the two sampling classes).** A strictly positive rational law with $V<W$ exists on an $m\times n$ alphabet exactly when $\min(m,n)\ge2$ and $\max(m,n)\ge3$. Thus five is the minimum total alphabet size, even if zero cells are allowed in smaller shapes. For each positive law considered here, the symmetric maximum-error exponent for either the fixed unknown iid products or the larger one-permutation-invariant-marginal class of §16 is

$$
E(P)=\min_\nu\max\{D(\nu\|P),I_\nu\}=-\log V(P).
$$

Consequently the rational witness has $E(P)-[-\log W(P)]>5\times10^{-13}$; the analytic examples also have strict separation. The gap persists on an open set of positive normalized tables.

Proof. A singleton alphabet makes every law a product and $V=W=1$. For binary-binary tables, determinant zero means a product; otherwise relabel a coordinate to make the determinant positive and apply Theorems 15.2–15.3, including every zero-cell support. This proves necessity.

For a larger allowed shape embed the rational $2\times3$ witness, transposing if necessary, on a subrectangle with mass $c=1-10^{-40}$ and distribute the remaining rational mass uniformly over all other cells. Use the witness itself if there are no other cells. A base-supported product has affinity $c^z$ times its former affinity. The lower-tangent proof of Theorem 18.2 therefore gives $W_{\rm new}\ge c e^L$. For any new product, its restriction to the subrectangle is a subprobability product; if both restricted marginal masses are nonzero, normalize them. At the one of $z_0\pm\delta$ selected by this normalized row's side of $1/2$, its inner contribution is at most the old profiled affinity, hence at most $e^U$, since $c^z$ and both marginal-mass factors are at most one. If either mass is zero the inner contribution is zero and either tilt works. Hölder bounds the outside contribution by $(1-c)^z\le10^{-16}$, since both selected tilts exceed $2/5$. Thus $V_{\rm new}\le e^U+10^{-16}$. With $x=5\times10^{-13}$ the certificate gives

$$
e^L-e^U>e^{-1}(1-e^{-x})>x/6>10^{-14},
$$

using $e^{-1}>1/3$ and $1-e^{-x}>x/2$ for $0<x<1$. Also $e^L\le1$ by Hölder. The mass loss is at most $10^{-40}$, so $c e^L>e^U+10^{-16}$. This supplies a positive rational witness in every allowed shape.

For the exponent, let $R_n=\inf_{T_n}\max\{1-\mathbb E_{P^{\otimes n}}T_n,\sup_{Q\in\mathcal Q_n}\mathbb E_QT_n\}$, with either original sampling class. Accept $P$ on types satisfying $D(\nu\|P)<I_\nu$. The type bound in Theorem 16.1 bounds each alternative type probability by a polynomial times $e^{-nI_\nu}$ in the larger class, while the $P$-type bound is a polynomial times $e^{-nD(\nu\|P)}$. Every error type therefore has exponent at least $\min_\nu\max\{D(\nu\|P),I_\nu\}$, up to the polynomial type count. Conversely each fixed iid product belongs to both classes and gives the ordinary Chernoff converse. Finally $I_\nu=\min_{Q=u v^{\mathsf T}}D(\nu\|Q)$; commute the two minima through the maximum with fixed $D(\nu\|P)$, then use the fixed-$Q$ Gibbs Chernoff identity, with its one-sided endpoints as in Theorem 5.1. This proves the formula and the common limit. It preserves the distinction between iid products and independent sequence laws with one invariant marginal; it does not identify their finite-sample risks.

If $|\log P'_{ij}-\log P_{ij}|\le\eta$, every affinity, and hence $V,W$, changes by a factor between $e^{-\eta}$ and $e^\eta$. Their logarithmic gap changes by at most $2\eta$, proving open persistence. This also gives rational existence from Theorem 18.1, separately from the specified witness.

The supplied inputs are `perturbation-proof.txt`, `rational-witness-proof.txt` and `rational-symmetric-gap.py` (2026-12-03). Codex assembled the analytic argument and embedded the complete certificate, replayed with Python-flint 0.6.0; its output is `Certified logarithmic gap > 5e-13`, partition size `7351`, and `RATIONAL_RECTANGULAR_SYMMETRIC_GAP_PASSED`. Earlier manuscript bytes, atoms, numbering, authorship, source metadata and licenses are retained. Independent review and final publication are caller-owned; these are source-level proofs without a Lean-verification claim.

## 追加锚（本行以下为增补区）

## 19. Finite-support multipartite testing, coordinate blocks and recovery

This continuation is based on pinned `dev` revision `bdfe60660f5da7d60ed303878f1f6a78d9a2f124` and retains the external product-experiment scope of §§15–18. The original sampling classes are Tomamichel–Hayashi, [arXiv:1511.04874v3](https://arxiv.org/abs/1511.04874v3), Eq. (41) and Proposition 15 (independent coordinate sequences, all but one permutation invariant), Eq. (44) and Proposition 18 (permutation-invariant Markov laws), and Eq. (42) and Proposition 16 (recovery with a fixed marginal). The original binary hypothesis-testing tradeoff for iid bipartite products is Lapidoth–Pfister, [arXiv:1805.11059v3](https://arxiv.org/abs/1805.11059v3), Corollary 2; their Theorem 3 identifies its Rényi biconjugate, and Example 14 already shows a gap. Here arbitrary finite supports, coordinate blocks and the exact recovery endpoint are treated directly by types. No general equality with that biconjugate or external priority is claimed.

All alphabets are finite and nonempty, all logarithms are natural, and $0\log0=0$. Write $S=\operatorname{supp}P$ and $\Delta(S)$ for laws supported on $S$; $D(\nu\|P)$ is continuous there. A randomized test $T_n$ accepts $P^{\otimes n}$, with $\alpha_n=1-\mathbb E_{P^{\otimes n}}T_n$ and $\beta_n=\sup_{Q\in\mathcal Q_n}\mathbb E_QT_n$. For $R>0$ put

$$
a_n(R)=\inf_{\beta_n\le e^{-nR}}\alpha_n,\qquad
e_P(R)=\lim_{n\to\infty}-n^{-1}\log a_n(R),\qquad
s_P=\lim_{n\to\infty}-n^{-1}\log\inf_{T_n}(\alpha_n+\beta_n).
$$

The limits asserted below exist; using $\max(\alpha_n,\beta_n)$ instead of their sum gives the same $s_P$, and $-\log0=+\infty$. For a partition $\pi$ of the coordinates define the block total correlation

$$
C_\pi(\nu)=D\!\left(\nu\middle\|\bigotimes_{B\in\pi}\nu_B\right)
=\sum_{B\in\pi}H(\nu_B)-H(\nu).
$$

**Lemma 19.1 (Strict descent by positive noisy posteriors).** If $C_\pi(\nu)>0$, there are laws arbitrarily close to $\nu$, with exactly its support, having strictly smaller $C_\pi$. More precisely, regarding the $b=|\pi|$ blocks as variables $A_i$, observe each through $K_i=\delta\operatorname{Id}+(1-\delta)U_i$, $0<\delta<1$, where $U_i$ outputs the uniform law on its alphabet. With observations $W_i$, and $\nu^w=\operatorname{law}(A\mid W=w)$,

$$
C_\pi(\nu)=\operatorname{TC}(W)
+\sum_{i=1}^b I(A_i;W_{-i}\mid W_i)
+\sum_w\Pr(W=w)C_\pi(\nu^w),
\qquad
\operatorname{TC}(W)\ge\tfrac12(\delta/2)^{2b}
\left\|\nu-\bigotimes_i\nu_i\right\|_1^2>0.
$$

Every posterior has exactly the support of $\nu$; as $\delta\downarrow0$ all of them tend to $\nu$ uniformly in $w$. At least one has correlation at most $C_\pi(\nu)-\operatorname{TC}(W)$.

Proof. The total correlation of the coordinate pairs $(A_i,W_i)$ equals $C_\pi(\nu)$: conditional independence and locality of the channels cancel $\sum_iH(W_i\mid A_i)$ against $H(W\mid A)$. Expanding instead first in $W$ gives $\operatorname{TC}(W)+\sum_iH(A_i\mid W_i)-H(A\mid W)$. Inserting $H(A_i\mid W_i)=H(A_i\mid W)+I(A_i;W_{-i}\mid W_i)$ gives the identity and the posterior bound. All likelihood factors are positive and converge uniformly to the same positive constant for each output, proving the support and convergence assertions. Moreover $K_i^{-1}=\delta^{-1}\operatorname{Id}-(\delta^{-1}-1)U_i$ has induced $\ell^1$ norm at most $2/\delta$. The difference between the observed joint law and the product of its marginals is $(\bigotimes_iK_i)(\nu-\bigotimes_i\nu_i)$. Applying the inverse norm bound and Pinsker's inequality proves the displayed strict lower bound. This works also for dependence invisible in every pairwise marginal.

**Proposition 19.2 (Exact type fibers and unrestricted coordinate blocks).** Let $P$ be on $\mathcal X_1\times\cdots\times\mathcal X_k$. Fix a subset $J$ of coordinates. In $\mathcal Q_n^J$, the coordinate sequence laws are independent, arbitrary for $i\in J$, and permutation invariant for $i\notin J$. If $J\ne\varnothing$, let $\pi_J$ consist of the block $J$ and the remaining singleton blocks; if $J=\varnothing$, use all singleton blocks. At every $n$, for every test, its worst acceptance over $\mathcal Q_n^J$ is unchanged if the sequences in $J$ are allowed one arbitrary joint block law. After averaging the test over simultaneous permutations of all positions, write $t_\nu$ for its acceptance on joint type $\nu$ and $\mathsf T_\nu$ for that type class. Then the exact worst acceptance is

$$
\beta_n(t)=\max_\lambda\sum_{\nu:\,\nu_B=\lambda_B\ (B\in\pi_J)}
m_\pi(\nu\mid\lambda)t_\nu,
\qquad
m_\pi(\nu\mid\lambda)=\frac{|\mathsf T_\nu|}{\prod_{B\in\pi_J}|\mathsf T_{\lambda_B}|}.
$$

Here $\lambda$ ranges over tuples of block $n$-types. For a prescribed $\beta\in[0,1]$, maximal $P^{\otimes n}$ acceptance separates into one finite Neyman–Pearson optimization per $\lambda$: fill mass $\beta$ in decreasing order of $P^{\otimes n}(\mathsf T_\nu)/m_\pi(\nu\mid\lambda)$, with at most one randomized boundary type in each fiber (unused mass and zero-ratio ties are harmless).

Proof. Fix the laws outside $J$. Every joint string in $J$ is realizable by a product of Dirac laws on its separate coordinates. Every joint block law is a convex combination of these strings, so the supremum of the linear acceptance functional is unchanged. The null class is stable under simultaneous permutations, while $P^{\otimes n}$ is invariant; averaging therefore preserves first error and cannot increase worst acceptance.

For a block type $\lambda_B$, an invariant sequence law is uniform conditional on that type. If there is an arbitrary block, fix any one of its strings of type $\lambda_J$. The number of compatible collections of the other block strings with joint type $\nu$ is $|\mathsf T_\nu|/|\mathsf T_{\lambda_J}|$: simultaneous permutations act transitively on the exceptional type class and give equal fibers over its strings. Dividing by the other type-class sizes gives $m_\pi$. With no exceptional block the ratio follows directly by independent uniform sampling. Conditioning arbitrary null laws on their block types proves the upper bound, and fixing the exceptional string and taking the other blocks uniform attains every fiber distribution. The exceptional string splits into Dirac coordinate laws, so this attainment is in the original class. Each $\nu$ belongs to exactly one $\lambda$; thus the constraints $\sum m_\pi t_\nu\le\beta$ are independent knapsack problems with fractional choices $0\le t_\nu\le1$, giving the stated ordering.

For later use, multinomial bounds give, uniformly over $n$-types,

$$
\operatorname{poly}(n)^{-1}e^{-nC_\pi(\nu)}
\le m_\pi(\nu\mid(\nu_B)_B)
\le\operatorname{poly}(n)e^{-nC_\pi(\nu)},\qquad
\operatorname{poly}(n)^{-1}e^{-nD(\nu\|P)}
\le P^{\otimes n}(\mathsf T_\nu)\le e^{-nD(\nu\|P)}
\quad(\nu\in\Delta(S)).
$$

The second probability is zero for unsupported types. Throughout this section polynomial factors have fixed degrees depending only on the finite alphabets and the specified finite family of partitions. For iid products over the block alphabets, the displayed formula for $\beta_n(t)$ is an upper bound and a lower bound up to a polynomial factor: the empirical block product assigns its tuple of marginal types probability at least $(n+1)^{-\sum_B|\mathcal X_B|}$ and has conditional joint-type law $m_\pi$ there. This comparison concerns block-iid products; for $|J|>1$ they need not be independent across the original coordinates.

**Theorem 19.3 (Finite-support product rates and the sharp loss of symmetry).** For $\mathcal Q_n^J$ and every $R>0$,

$$
e_P(R)=\min_{\nu\in\Delta(S):\,C_{\pi_J}(\nu)\le R}D(\nu\|P),\qquad
s_P=\min_{\nu\in\Delta(S)}\max\{D(\nu\|P),C_{\pi_J}(\nu)\}.
$$

These are also the exponents for iid products over the blocks of $\pi_J$. In particular, for all-but-one invariant coordinate sequences, and for fully iid coordinate products, $C_{\pi_J}$ is the ordinary total correlation $\sum_iH(\nu_i)-H(\nu)$, on every finite support. If $J$ may be chosen from a fixed nonempty finite family, use $C(\nu)=\min_J C_{\pi_J}(\nu)$ in both formulas.

Proof. Symmetrize first as in Proposition 19.2. There are polynomially many types. Accept only supported types with $C(\nu)>R+c\log(n+1)/n$, where $c$ absorbs the type count and all upper polynomial factors. This ensures the exact constraint $\beta_n\le e^{-nR}$. The type bounds and compactness of $\Delta(S)$ show $\liminf -n^{-1}\log a_n(R)\ge\min_{C\le R}D(\nu\|P)$.

Conversely fix $\nu\in\Delta(S)$ with $C(\nu)<R$, choose an attaining partition, and approximate $\nu$ by supported $n$-types $\nu_n$. The null attaining its type fiber has mass at least $\operatorname{poly}(n)^{-1}e^{-nC_{\pi}(\nu_n)}$ on that type. Thus every admissible symmetrized test has $t_{\nu_n}\le\operatorname{poly}(n)e^{-n(R-C_\pi(\nu_n))}\to0$, and its first error is at least $(1-o(1))P^{\otimes n}(\mathsf T_{\nu_n})$. The resulting upper exponent is $D(\nu\|P)$. For a point with $C(\nu)=R>0$, apply Lemma 19.1 to a partition attaining the minimum: its nearby posteriors stay in $S$ and have $C\le C_\pi<R$. Continuity of divergence therefore makes the strict-sublevel infimum equal the closed-sublevel minimum. This proves the asymmetric limit. The empirical block-iid null has the same type exponent and is uniform within each type, so the same converse holds for block-iid products even without first symmetrizing; the achieving test already works for the larger class.

For the symmetric bound, reject unsupported types and supported types with $D(\nu\|P)\ge C(\nu)$. Each rejected supported type has first-error cost $D=\max(D,C)$, and each accepted type has null-error cost at least $C=\max(D,C)$. Summing gives the lower bound on the symmetric exponent. Conversely approximate a minimizing supported law by supported types and use the fiber null for an attaining partition. On that type the two errors contribute $p(1-t)$ and $qt$, where $p=P^{\otimes n}(\mathsf T_\nu)$ and $q\ge\operatorname{poly}(n)^{-1}e^{-nC(\nu)}$ up to a vanishing change of exponent. Their sum is at least $\min(p,q)$ and their maximum at least half that value, giving the upper exponent $\max(D,C)$. The empirical block-iid null gives the identical bound. No descent argument is needed for this symmetric formula. A finite union of classes changes only the fixed polynomial factors; in the converse choose an attaining partition, also at a closed-sublevel boundary.

The all-but-one condition is sharp for general guarantees. If $J$ contains two alphabets with at least two symbols, choose a positive correlated law on that pair and independent positive laws on all remaining coordinates. Then $C_{\pi_J}(P)=0$ but ordinary total correlation is positive. Compactness and $D(\nu\|P)=0$ only at $P$ give strictly positive symmetric exponent and strictly positive first-error exponent for $0<R<\operatorname{TC}(P)$ under the iid coordinate-product null. Both exponents for $\mathcal Q_n^J$ are zero. Indeed $P^{\otimes n}$ itself is a mixture of nulls obtained by fixing the unrestricted pair's two sequences and using the unchanged iid laws on the other coordinates; hence $a_n(R)=1-e^{-nR}$ and $\inf(\alpha_n+\beta_n)=1$ at every $n$.

**Theorem 19.4 (Free-marginal conditional independence transfer).** Let $P$ be on $(Y,X_1,\ldots,X_k)$. In the null, $Y^n$ has any law and the $X_i^n$ are independent conditional on $Y^n$. All but a specified subset $J$ of the sequence kernels are covariant: $Q_i(\sigma x_i^n\mid\sigma y^n)=Q_i(x_i^n\mid y^n)$ for every position permutation $\sigma$. Use $\pi_J$ as above and put

$$
G_\pi(\nu)=\sum_{B\in\pi}H_\nu(X_B\mid Y)-H_\nu(X_1,\ldots,X_k\mid Y)
=\sum_y\nu_Y(y)C_\pi(\nu_{X\mid y}).
$$

Then for every $R>0$,

$$
e_P(R)=\min_{\nu\in\Delta(S):\,G_{\pi_J}(\nu)\le R}D(\nu\|P),\qquad
s_P=\min_{\nu\in\Delta(S)}\max\{D(\nu\|P),G_{\pi_J}(\nu)\}.
$$

The same exponents hold for iid conditionally independent block laws. When at most one leaf kernel is unrestricted, the blocks are singletons and these formulas apply to iid conditionally independent leaves and to the original fully permutation-invariant Markov class (44). A finite union of allowed $J$ uses $\min_JG_{\pi_J}$.

Proof. At each fixed $y^n$ a grouped $J$ kernel is a mixture of products of Dirac outputs. Its pointwise worst acceptance is attained by such a tuple, so grouping again changes no supremum, including before symmetrization. Simultaneous averaging preserves the iid $P$ law and the null class. Given $y^n$, the stabilizer of that string acts transitively on each conditional type class. A covariant kernel is therefore uniform conditional on its $(Y,X_B)$ type. The number of joint outputs of type $\nu$ is $|\mathsf T_\nu|/|\mathsf T_{\nu_Y}|$. Dividing by the conditional block-type sizes $|\mathsf T_{\nu_{YB}}|/|\mathsf T_{\nu_Y}|$ gives the exact fiber ratio

$$
m_Y(\nu\mid(\nu_{YB})_B)
=\frac{|\mathsf T_\nu|\,|\mathsf T_{\nu_Y}|^{|\pi|-1}}
{\prod_{B\in\pi}|\mathsf T_{\nu_{YB}}|}
=\operatorname{poly}(n)^{\pm1}e^{-nG_\pi(\nu)}.
$$

If there is an exceptional block, fix its output string too; the stabilizer of $y^n$ is transitive on its conditional type, so the same equal-fiber counting proves the ratio. Conditioning on all marginal types bounds any null type probability by the upper polynomial bound. Each compatible tuple is attained by fixing a $y^n$ and the exceptional output, and drawing the other outputs conditionally uniform. These kernels extend covariantly to the whole orbit of $y^n$ because their conditional uniform laws are invariant under its stabilizer; define them by uniform independent outputs on other orbits. A deterministic exceptional tuple splits into the original unrestricted coordinate kernels. With no exception use conditional uniform outputs on every leaf. Thus the exact symmetrized supremum is the maximum of the corresponding fiber sums, just as in Proposition 19.2.

For the original class (44), take $Y^n$ uniform on its type class and all conditional outputs uniform in their designated types. This is an invariant joint Markov law and attains the same ratio. Conversely an invariant joint Markov law admits covariant conditional kernels on its positive-probability input orbits, extended as above elsewhere, so it satisfies the upper bound. The empirical iid Markov block law $\nu_Y\prod_B\nu_{B\mid Y}$ has divergence $G_\pi(\nu)$ from $\nu$, joint-type probability at least a reciprocal polynomial times $e^{-nG_\pi(\nu)}$, and uniform conditional distribution within the joint type. Consequently the type arguments of Theorem 19.3 prove both rate bounds for all these classes. At a boundary $G_\pi(\nu)=R>0$, some positive-weight $Y$ slice has positive block correlation; apply Lemma 19.1 only in that slice, keeping $\nu_Y$ fixed and every positive support cell positive. This decreases $G_\pi$ and preserves support, supplying the required strict approximants. The symmetric proof and the finite-union argument require no other change.

**Theorem 19.5 (Fixed-marginal recovery and its exact support endpoint).** Let $P$ be on $(X,Y,Z)$, $M=P_{XY}$, and let $\mathcal Q_n=\{M^{\otimes n}Q_{Z^n\mid Y^n}\}$ as in (42). For arbitrary sequence kernels, covariant kernels, and iid kernels the same conclusions below hold. Define on $\Delta(S)$

$$
\begin{aligned}
B(\nu)&=D(\nu_{XY}\|M)+I_\nu(X;Z\mid Y)\\
&=D(\nu_Y\|M_Y)+\sum_{y,z}\nu(y,z)D(\nu_{X\mid y,z}\|M_{X\mid y}),\\
b(y,z)&=\sum_{x:(x,y,z)\in S}M(x\mid y),\quad
w=\sum_{y:M_Y(y)>0}M_Y(y)\max_z b(y,z),\quad R_0=-\log w.
\end{aligned}
$$

Then $0<w\le1$, $\min_{\Delta(S)}B=R_0$, and at every $n$ the exact zero-error criterion is $a_n(R)=0$ if and only if $R\le R_0$. In particular equality belongs to the zero-error regime. The complete positive-rate formulas are

$$
e_P(R)=\begin{cases}
+\infty,&0<R\le R_0,\\
\displaystyle\min_{\nu\in\Delta(S):\,B(\nu)\le R}D(\nu\|P),&R>R_0,
\end{cases}
\qquad
s_P=\min_{\nu\in\Delta(S)}\max\{D(\nu\|P),B(\nu)\}.
$$

Proof. For a joint type whose $XY$ projection is supported on $M$, fix compatible $y^n,z^n$. There are $|\mathsf T_\nu|/|\mathsf T_{\nu_{YZ}}|$ strings $x^n$ making that type, all with the same $M_{X\mid Y}^{\otimes n}$ probability. Summing over the $|\mathsf T_{\nu_Y}|$ possible $y^n$ gives the exact maximum type mass

$$
\sup_{Q_{Z^n\mid Y^n}}(M^{\otimes n}Q)(\mathsf T_\nu)
=\frac{|\mathsf T_\nu|\,|\mathsf T_{\nu_Y}|}{|\mathsf T_{\nu_{YZ}}|}
\prod_{x,y}M(x,y)^{n\nu_{XY}(x,y)}
=\operatorname{poly}(n)^{\pm1}e^{-nB(\nu)}.
$$

Choose a compatible output for each $y^n$ of the required type to attain it. A covariant kernel attains it by uniform choice in the conditional $Z$ type class. The iid kernel $\nu_{Z\mid Y}$ has the same type exponent and is uniform within joint types, since $D(\nu\|M\nu_{Z\mid Y})=B(\nu)$. These facts give the symmetric formula by the type proof above, and give the asymmetric achievability and converse on $B<R$.

For the endpoint, conditional on $y^n,z^n$ the probability of $S^n$ is $\prod_t b(y_t,z_t)$. Maximizing each factor and then averaging over iid $M_Y$ gives $\sup_Q(M^{\otimes n}Q)(S^n)=w^n$, attained by a deterministic memoryless choice $z_*(y)\in\arg\max_zb(y,z)$. Acceptance $1_{S^n}$ thus has zero first error precisely when $R\le R_0$. Any zero-first-error randomized test must equal one at every point of $S^n$, so no such test is feasible for $R>R_0$; compactness of the finite test cube then gives $a_n(R)>0$ there. Positivity of $w$ follows because every positive $M_Y$ slice contains some support cell.

To compute $\min B$, in a nonempty $(y,z)$ support fiber the least divergence from $M_{X\mid y}$ is $-\log b(y,z)$, attained by restricting and renormalizing that conditional law. Choose $z_*(y)$ and then choose $\nu_Y(y)=M_Y(y)\max_zb(y,z)/w$; the remaining minimization is the Gibbs identity with value $-\log w$. Finally $B$ is convex: it is $D(\nu_Y\|M_Y)+D(\nu\|\nu_{YZ}M_{X\mid Y})$, the second reference being affine in $\nu$. It is continuous on the finite support simplex. For $R>R_0$, mixing a point with $B=R$ toward a minimizer of $B$ supplies supported strict-sublevel approximants. This completes that converse, and only that rate range uses the closed-sublevel formula.

For example, with no $Y$, uniform $X$ on $m\ge2$ symbols, and $Z=X$, one has $w=1/m$. At $R=\log m$ the equality test has zero first error for every $n$, whereas the closed-sublevel minimum is zero, and for every $R>\log m$ the actual exponent is zero. This distinguishes the exact finite-sample endpoint from a limiting Rényi-order prescription.

**Proposition 19.6 (Opening rare support: exact lift and matching binomial count).** Let $P_0,P_1$ have the same $XY$ marginal $M$, and suppose $P_1$ is positive on $A=\{(x,y,z):M(x,y)>0\}$. Put $S_0=\operatorname{supp}P_0$, $P_\epsilon=(1-\epsilon)P_0+\epsilon P_1$, and compute $w<1$ and $R_0=-\log w$ from $S_0$ as in Theorem 19.5. Set $u=1-w$. For $0<R<R_0$ there is a unique $m_R\in(0,u)$ with $d(m_R\|u)=R$, where $d$ is binary relative entropy, and

$$
\begin{aligned}
e_{P_\epsilon}(R)&=m_R\log(1/\epsilon)
+\min_{\substack{\nu\in\Delta(A):\,B(\nu)\le R\\\nu(S_0^c)=m_R}}F(\nu)+o(1),\\
F(\nu)&=\sum_{a\in S_0}\nu(a)\log\frac{\nu(a)}{P_0(a)}
+\sum_{a\in A\setminus S_0}\nu(a)\log\frac{\nu(a)}{P_1(a)}.
\end{aligned}
$$

Here $B$ uses the fixed $M$, and $a$ denotes a full triple. These formulas hold for each of the three recovery classes in Theorem 19.5. For $R\ge R_0$,

$$
\lim_{\epsilon\downarrow0}e_{P_\epsilon}(R)
=\min_{\nu\in\Delta(S_0):\,B(\nu)\le R}D(\nu\|P_0).
$$

At $R=R_0$ this finite limit differs from $e_{P_0}(R_0)=+\infty$; for $R>R_0$ it equals $e_{P_0}(R)$.

Proof. For any $\nu\in\Delta(A)$ the KL chain rule gives

$$
B(\nu)=\min_qD(\nu\|Mq),\qquad
D(\nu\|Mq)=B(\nu)+\sum_y\nu_Y(y)D(\nu_{Z\mid y}\|q_{Z\mid y}).
$$

Every recovery law $Mq$ puts mass at least $u$ on $S_0^c$. For $m=\nu(S_0^c)\le u$, binary coarse graining and monotonicity in its second argument give $B(\nu)\ge d(m\|u)$. This bound has an exact lift: take $Q_*=Mq_*$ with $q_*(z\mid y)=1_{z=z_*(y)}$ maximizing support probability, so $Q_*(S_0)=w$, and set

$$
\nu_m(a)=\begin{cases}
\dfrac{1-m}{w}Q_*(a),&a\in S_0,\\
\dfrac{m}{u}Q_*(a),&a\in A\setminus S_0.
\end{cases}
\qquad
B(\nu_m)=D(\nu_m\|Q_*)=d(m\|u)\quad(0\le m\le u).
$$

The equality follows from the upper bound $B\le D(\cdot\|Q_*)$ and the matching coarse-graining lower bound. The function $d(m\|u)$ strictly decreases from $R_0$ to zero on $[0,u]$, so $m_R$ is exactly the least outside mass in the compact feasible set $K_R=\{\nu\in\Delta(A):B(\nu)\le R\}$, and its minimum-mass face is nonempty.

Uniformly on $\Delta(A)$,

$$
D(\nu\|P_\epsilon)=\nu(S_0^c)\log(1/\epsilon)+F(\nu)+O(\epsilon).
$$

Indeed on $S_0$ the logarithms of $P_\epsilon/P_0$ are uniformly $O(\epsilon)$, and off $S_0$ one has $P_\epsilon=\epsilon P_1$ exactly. The continuous $F$ is bounded. The support $A$ has recovery endpoint zero, so Theorem 19.5 identifies $e_{P_\epsilon}(R)$ with the minimum of this expression on $K_R$. A minimizer on the minimum-mass face gives the asserted upper bound. Any minimizing sequence $\nu_\epsilon$ has outside mass tending to $m_R$, since otherwise its positive excess times $\log(1/\epsilon)$ would exceed that upper bound. Compactness, continuity of $F$, and nonnegativity of that excess give the matching constant by taking subsequences. For $R\ge R_0$, the minimum feasible outside mass is zero; the same argument gives the second formula, since $F=D(\cdot\|P_0)$ on $\Delta(S_0)$. For $R<R_0$ the first formula diverges to $+\infty$, agreeing with the hard-support exponent; the exceptional positive-rate limit is at equality.

There is also exact finite-sample attainment of the leading coefficient. Let $N=\sum_{t=1}^n1_{(X_t,Y_t,Z_t)\notin S_0}$ and let $g:\{0,\ldots,n\}\to[0,1]$ be nonincreasing. Conditional on the entire $y^n,z^n$ under any recovery kernel, the indicators are independent Bernoulli variables with probabilities $1-b(y_t,z_t)\ge u(y_t):=1-\max_zb(y_t,z)$. Coupling these Bernoulli variables with common uniforms proves that the maximal expectation of $g(N)$ is attained by the coordinatewise deterministic kernel $z_*(y_t)$. Averaging iid $Y_t\sim M_Y$, the resulting indicators are iid Bernoulli with parameter $\sum_yM_Y(y)u(y)=u$. Under $P_\epsilon$ they are iid Bernoulli with parameter $p_\epsilon=\epsilon v$, $v=P_1(S_0^c)>0$. Hence the two exact risks for the acceptance test $g(N)$ are

$$
\beta_n(g)=\sum_{j=0}^ng(j)\binom nj u^j(1-u)^{n-j},\qquad
\alpha_n(g)=1-\sum_{j=0}^ng(j)\binom nj p_\epsilon^j(1-p_\epsilon)^{n-j}.
$$

For small $\epsilon$ with $p_\epsilon<m_R$, use the randomized lower-count threshold that fills null probability exactly $e^{-nR}$. Binomial type bounds, or Stirling's formula, give $-n^{-1}\log\Pr\{\operatorname{Bin}(n,u)\le\lfloor nm\rfloor\}\to d(m\|u)$ for $0<m<u$; strict monotonicity forces its threshold divided by $n$ to tend to $m_R$. The first error lies between the two upper tails with and without the boundary count, so its exponent is $d(m_R\|p_\epsilon)=m_R\log(1/\epsilon)+O(1)$. This proves the matching coefficient by a statistic with an exact worst-null binomial law, while the full type test supplies the constant term above.

The author/reviewer inputs for this continuation are `support-preserving-multipartite-rates.txt`, `multipartite-type-fibers-and-noisy-descent.txt`, `conditional-independence-testing-and-recovery-endpoint.txt` and `rare-support-opening-recovery-rates.txt` (2026-12-03), assembled here by Codex; Lemma 19.1 uses their posterior construction in place of analytic descent. The cited local Tomamichel–Hayashi v3 and Lapidoth–Pfister v3 extracts were read for sampling and attribution scope. External priority remains unclaimed. This is an ordinary mathematical source continuation, with no new UC-network reduction or formal-verification assertion. Earlier manuscript bytes, numbering, authorship, source metadata and licenses are retained.

## 追加锚（本行以下为增补区）

## 20. Quantum support testing, matched marginals and exact recovery rank

This append-only continuation of §19 is based on Theory `dev` revision `3f00557e814ed31588f56f8b8e3ec5d77a57fb4c`. Its supplied source is `quantum-recovery-support-and-minimum-kraus-rank.txt` (2026-12-03), all nine proof sections, assembled here by Codex. Theorem 19.5 supplies the classical fixed-input recovery experiment and support-endpoint interpretation; the quantum experiment below is defined separately, with the true physical $XY$ marginal as input. No preceding theorem is restated or changed. External research priority for the rank, testing and stability conclusions remains unclaimed. These are ordinary mathematical proofs, with formalization and freezing left to the main repository; earlier authorship, source metadata and licenses are retained.

All spaces are nonzero finite-dimensional complex Hilbert spaces; $n\ge1$ is an integer, logarithms are natural, and channels are completely positive and trace preserving (CPTP) on the full matrix algebra. Write $\tau$ for a density operator, or $|\tau\rangle\langle\tau|$ when its defining unit vector is displayed. For an arbitrary joint channel $\mathcal R:Y^{\otimes n}\to Y^{\otimes n}Z^{\otimes n}$ set

$$
\sigma_{\mathcal R}=(\mathrm{id}_{X^{\otimes n}}\otimes\mathcal R)(\tau_{XY}^{\otimes n}),\qquad
\alpha_n(T)=1-\operatorname{Tr}(T\tau^{\otimes n}),\qquad
\beta_n(T)=\sup_{\mathcal R}\operatorname{Tr}(T\sigma_{\mathcal R}),\quad 0\preceq T\preceq I.
$$

Thus $T$ accepts the true state and $I-T$ is the other effect. No product, covariance, label-preservation or output-$XY$ constraint is imposed on this full joint channel class. Rank constraints and output-marginal constraints will always be stated explicitly. Kraus rank means the minimum number of Kraus operators representing the channel on every input matrix. The finite representation dependency is [Watrous, Theorems 2.22, 2.26 and Corollary 2.27](https://github.com/the-omega-institute/trureturing/blob/9551c4348fadb1a4691378cbe83f18d93477c645/Library/Quantum/watrous2018theory.md#complete-channel-representations), implemented in [FiniteKrausRepresentation](https://github.com/the-omega-institute/trureturing/blob/9551c4348fadb1a4691378cbe83f18d93477c645/Blueprint/D5/S3/Quantum/Foundation/FiniteKrausRepresentation.md). That Blueprint uses output-first Choi coordinates; our input-first coordinates below differ by a tensor swap. Throughout,

$$
D(\rho,\omega)=\tfrac12\|\rho-\omega\|_1,\qquad
F_{\mathrm{sq}}(\rho,\omega)=\|\sqrt\rho\sqrt\omega\|_1^2.
$$

The distance convention agrees with [FiniteTraceDistance, Definition 1.11](https://github.com/the-omega-institute/trureturing/blob/9551c4348fadb1a4691378cbe83f18d93477c645/Blueprint/D5/S3/Quantum/Foundation/FiniteTraceDistance.md); for a pure target $F_{\mathrm{sq}}(\tau,\sigma)=\operatorname{Tr}(\tau\sigma)$. A subscript on $I$ denotes its space, $\|\cdot\|_{\mathrm{op}}$ is operator norm, and $\|\cdot\|_F$ is Frobenius norm.

**Theorem 20.1 (The support endpoint over all joint channels).** Let $\Pi$ be the support projection of any $\tau_{XYZ}$ and let $w=\max_{\mathcal R}\operatorname{Tr}(\Pi\sigma_{\mathcal R})$ on one copy. Then

$$
\min_{T:\alpha_n(T)=0}\beta_n(T)=w^n.
$$

In particular zero first error under the budget $\beta_n\le e^{-nR}$ is possible exactly for $R\le-\log w$, including equality, with $-\log0=+\infty$.

Proof. If $\operatorname{Tr}((I-T)\tau^{\otimes n})=0$, positivity implies $(I-T)\Pi^{\otimes n}=0$. Self-adjointness kills both cross blocks, so $T\succeq\Pi^{\otimes n}$. Consequently the least worst acceptance is obtained by the support effect itself.

Here is the positive-payoff product argument, including the physical input. Purify $\tau_{XY}$ as $\sum_i|u_i\rangle_{XE}|i\rangle_Y$ and define $V|i\rangle=|u_i\rangle$. For a one-copy effect $P$ on $X$ and the channel output $O=YZ$, the input-first Choi matrix and its positive payoff coefficient are

$$
J_{\mathcal R}=\sum_{ij}|i\rangle\langle j|\otimes\mathcal R(|i\rangle\langle j|),\quad
C=(V^\dagger\otimes I_O)(P\otimes I_E)(V\otimes I_O)\succeq0.
$$

In this formula the middle operator is reordered to the factor order $X,E,O$. Expanding matrix units shows that retaining the purifying $E$ gives $(V\otimes I_O)J_{\mathcal R}(V^\dagger\otimes I_O)$, hence the actual payoff is $\operatorname{Tr}(CJ_{\mathcal R})$. The channel optimization and its dual are

$$
\max_{J\succeq0,\ \operatorname{Tr}_O J=I_Y}\operatorname{Tr}(CJ)
=\min_{\Lambda=\Lambda^\dagger,\ \Lambda\otimes I_O\succeq C}\operatorname{Tr}\Lambda.
$$

The primal has the positive definite feasible point $I_Y\otimes I_O/\dim O$, and a sufficiently large scalar $\Lambda$ is strictly dual feasible. The primal set is compact and finite-dimensional SDP duality gives attainment on both sides. Every dual feasible $\Lambda$ is positive because $\Lambda\otimes I_O\succeq C\succeq0$. If $A\succeq C\succeq0$ and $B\succeq C'\succeq0$, then

$$
A\otimes B-C\otimes C'=(A-C)\otimes B+C\otimes(B-C')\succeq0.
$$

Tensoring optimal dual variables therefore bounds the two-copy maximum by the product of one-copy maxima; product optimal channels give the reverse bound. Apply this inductively to the product input and $P=\Pi$, using $\operatorname{supp}(\tau^{\otimes n})=\Pi^{\otimes n}$. This proves the formula and the stated endpoint.

This positive maximum-payoff rule is the scope of Molina–Watrous, [arXiv:1104.1140v2, §4(a)](https://arxiv.org/abs/1104.1140v2), with the SDP-product antecedent Mittal–Szegedy, *Product Rules in Semidefinite Programming*, FCT 2007. Berta–Tomamichel, [arXiv:1502.07973v2, Proposition 2](https://arxiv.org/abs/1502.07973v2), proves multiplicativity of optimized fidelity of recovery. In the pure-target case used below its squared fidelity is this support payoff. For a mixed target the support payoff and fidelity are distinct, and the present positive-SDP proof supplies the support statement directly.

**Theorem 20.2 (General Gram formula and exact Kraus realization).** Let $m\ge1$, let $p_i>0$ with $\sum_i p_i=1$, and choose unit vectors $z_i\in Z$ for $1\le i\le m$. Give $X$ and $Y$ exactly these orthonormal basis labels, and set

$$
|\tau\rangle=\sum_i\sqrt{p_i}|i\rangle_X|i\rangle_Y|z_i\rangle_Z,\quad
G_{ij}=\langle z_i|z_j\rangle,\quad D_p=\operatorname{diag}(p_i),\quad
\tau_{XY}=\sum_{ij}\sqrt{p_ip_j}G_{ji}|ii\rangle\langle jj|.
$$

The full CPTP support optimum is

$$
w=\max_{Q\succeq0,\ Q_{ii}\le1}\operatorname{Tr}(D_pGD_pQ)
=\max_{Q\succeq0,\ Q_{ii}=1}\operatorname{Tr}(D_pGD_pQ).
$$

The minimum Kraus rank among maximizing channels equals the minimum rank of an optimal correlation matrix $Q$. The same statements hold on $n$ copies with $p^{\otimes n}$ and $G^{\otimes n}$, for arbitrary joint channels.

Proof. For any complete Kraus family $K_a:Y\to YZ$, put $a_{ai}=\langle i,z_i|K_a|i\rangle$ and $Q_{ij}=\sum_a a_{ai}\overline{a_{aj}}$. Expanding the actual $XY$ input and the target overlap gives

$$
\operatorname{Tr}(\tau\sigma_{\mathcal R})
=\sum_{ij}p_ip_jG_{ji}Q_{ij}=\operatorname{Tr}(D_pGD_pQ).
$$

The matrix $Q$ is positive with rank no larger than the number of Kraus operators; completeness gives $Q_{ii}\le\sum_a\|K_a|i\rangle\|^2=1$. Adding $\operatorname{diag}(1-Q_{ii})$ keeps positivity and increases the objective by $\sum_i p_i^2(1-Q_{ii})$, so every maximum has unit diagonal.

Conversely factor any correlation matrix of rank $r$ as $Q=AA^\dagger$ with $r$ columns, write $A_{ia}=a_{ai}$, and define $K_a|i\rangle=a_{ai}|i,z_i\rangle$. The vectors $|i,z_i\rangle$ are orthonormal in $i$, so $\sum_aK_a^\dagger K_a=I_Y$, and these operators realize the displayed payoff. Their column independence gives exactly Kraus rank $r$: the Choi matrix is the sum of their vectorized outer products, of rank $r$, and any Kraus representation is such a factorization. An optimal physical channel with any diagonal deficit would produce a Gram value strictly below the maximum by the preceding diagonal completion. Thus its Gram has unit diagonal and optimal value, proving both rank inequalities. Tensor-string labels give the identical argument without any factorization assumption on the channel.

**Theorem 20.3 (Tetrahedral recovery and exponential exact rank).** For uniform $p_i=1/4$ take the qubit vectors

$$
z_1=(1,0),\qquad z_{k+2}=(1/\sqrt3,\sqrt{2/3}\,e^{2\pi ik/3}),\quad k=0,1,2.
$$

The unique optimal Gram matrix is $G$, its value is $1/2$, and its rank is two. On $n$ copies the unique optimal Gram is $G^{\otimes n}$, the value is $2^{-n}$, and the minimum Kraus rank for exact attainment is $2^n$.

Proof. Direct summation gives $\sum_i|z_i\rangle\langle z_i|=2I_2$ and $|G_{ij}|^2=1/3$ for $i\ne j$. The four projector vectors have Hilbert–Schmidt Gram $(2/3)I_4+(1/3)\mathbf1\mathbf1^\mathsf T$, which is invertible. They therefore span the four-dimensional real space $\operatorname{Herm}(2)$. Let $W$ have row $i$ equal to $\langle z_i|$, so $G=WW^\dagger$ and $W^\dagger W=2I_2$. For any feasible $Q$,

$$
\operatorname{Tr}(GQ)\le2\operatorname{Tr}Q\le8.
$$

Equality is attained by $Q=G$. Equality in the first inequality implies that the range of $Q$ lies in $\operatorname{Ran}W$: for two positive matrices, trace-zero product forces their positive square-root compression to vanish. Thus $Q=WLW^\dagger$ for a positive $L$. Unit diagonal says $\langle z_i|L|z_i\rangle=1$ for every $i$. The spanning property forces $L=I_2$, establishing uniqueness.

For tensor strings put $m_n=4^n$ and $d_n=2^n$. The tensor frame has frame operator $d_nI_{d_n}$, and its projectors span $\operatorname{Herm}(d_n)$: tensor products of a real Hermitian basis are a real Hermitian basis, as seen from their nondegenerate Hilbert–Schmidt pairing. The same range and diagonal argument with $W^{\otimes n}$ proves uniqueness. The uniform-weight score is $m_n^{-2}\operatorname{Tr}(G^{\otimes n}Q)$; its maximum is $d_n/m_n=2^{-n}$. Apply Theorem 20.2 for the rank lower bound. Tensoring the two-Kraus realization attains that bound.

**Theorem 20.4 (Sharp isometry loss, its rate and minimal labels).** For any uniform-weight Gram family the best single-Kraus, hence isometric, score is

$$
V_1=\frac1{m^2}\max_{\|v\|=1}\left(\sum_i|\langle z_i|v\rangle|\right)^2.
$$

For the one-copy tetrahedral family this is $(2+\sqrt3)/8<1/2$. For its $n$-copy family,

$$
\frac\pi4\,2^{-n}\le V_1^{(n)}<2^{-n}.
$$

Consequently the isometry and unrestricted support-payoff exponential rates both equal $\log2$, although their exact thresholds differ. Four labels are minimal for an isometry loss in a uniform-weight Gram family.

Proof. A one-Kraus channel yields $Q=aa^\dagger$ with $|a_i|\le1$. Maximizing $a^\dagger Ga$ on these disks permits every $|a_i|=1$: with all other coordinates fixed it is convex in the real and imaginary parts of one coordinate, so its maximum on that disk has a boundary representative. Such a vector gives the physical isometry $|i\rangle\mapsto a_i|i,z_i\rangle$. Since $a^\dagger Ga=\|W^\dagger a\|^2$, directional duality and independent phase alignment give the displayed formula.

For the tetrahedron put $x_i=|\langle z_i|v\rangle|^2$. Tightness gives $\sum_i x_i=2$. In Bloch coordinates $x_i=(1+r_i\cdot r)/2$ with $\|r\|=\|r_i\|=1$. The overlaps give $r_i\cdot r_j=-1/3$ for $i\ne j$, hence $\sum_i r_i=0$ and $\sum_i r_ir_i^\mathsf T=(4/3)I_3$. Therefore $\sum_i x_i^2=4/3$. Define the quadratic

$$
h(x)=\frac14+\frac32(\sqrt3-1)x+\left(\frac94-\frac{3\sqrt3}{2}\right)x^2.
$$

It satisfies $h(1/3)=1/\sqrt3$, $h'(1/3)=\sqrt3/2$ and $h(1)=1$. Hermite interpolation gives $\sqrt x-h(x)=f'''(\xi)(x-1/3)^2(x-1)/6\le0$ for $0<x\le1$, since $f'''(x)=3/(8x^{5/2})>0$; continuity covers zero. The two moments fix $\sum_i h(x_i)=1+\sqrt3$. At $v=z_1$ the values are $(1,1/3,1/3,1/3)$, attaining the majorant. Hence $V_1=(1+\sqrt3)^2/16=(2+\sqrt3)/8$.

In complex dimension $d\ge2$, Haar-uniform unit $v$ has $|\langle z_i|v\rangle|^2\sim\operatorname{Beta}(1,d-1)$, with density $(d-1)(1-x)^{d-2}$. Integration gives

$$
\mathbb E|\langle z_i|v\rangle|=\frac{\sqrt\pi}{2}\frac{\Gamma(d)}{\Gamma(d+1/2)}\ge\frac{\sqrt\pi}{2\sqrt d}.
$$

The inequality follows from $\Gamma(d+1/2)/\Gamma(d)=\mathbb E\sqrt T\le\sqrt d$ for a unit-scale gamma variable $T$ of shape $d$. The maximum sum of absolute overlaps is at least its mean, giving $V_1\ge\pi/(4d)$. Use $d=2^n$; the strict upper bound follows from the unique rank-$2^n$ optimum in Theorem 20.3 and compactness of the phase set.

For minimality, the reusable dependency is the nonstrict Li–Tam complex bound $r^2\le m$ ([Library note, Theorem 1(b) and Corollary 2(a), p. 904](https://github.com/the-omega-institute/trureturing/blob/9551c4348fadb1a4691378cbe83f18d93477c645/Library/Convexity/litam1994extremecorrelation.md); [CommutingRandomUnitaryRecovery, `extreme_rank_sq_le` and `phase_gram_max`](https://github.com/the-omega-institute/trureturing/blob/9551c4348fadb1a4691378cbe83f18d93477c645/Blueprint/D5/S3/Quantum/Recovery/CommutingRandomUnitaryRecovery.md)). Explicitly, if $Q=AA^\dagger$ has full column rank $r$ and $r^2>m$, the real map $H\mapsto\operatorname{diag}(AHA^\dagger)$ from $\operatorname{Herm}(r)$ has a nonzero kernel element. Small $\epsilon>0$ makes $A(I\pm\epsilon H)A^\dagger$ distinct correlation matrices with midpoint $Q$, so $Q$ is not extreme. A linear objective on the compact correlation set has an extreme maximizer (its maximizing exposed face has an extreme point). For $m\le3$ its rank must be one. Theorem 20.2 then gives an isometric optimum. This uses the existing correlation-matrix result, without identifying the present physical input with the different random-unitary experiment.

**Theorem 20.5 (Every forced rank and the sharp $d^2$ label count).** For every integer $d\ge2$ there is a uniform-weight Gram family with $m=d^2$ labels and $Z=\mathbb C^d$ whose unique optimal correlation matrix has rank $d$. Its optimum is $1/d$, and the exact minimum Kraus rank on $n$ copies is $d^n$. Within Gram families fewer than $d^2$ labels cannot force minimum optimal Kraus rank $d$.

Proof. On the basis indexed by $\mathbb Z/d\mathbb Z$, put $X|k\rangle=|k+1\rangle$, $Z|k\rangle=\omega^k|k\rangle$, $\omega=e^{2\pi i/d}$, and $W_{ab}=X^aZ^b$. Then $ZX=\omega XZ$ and the $d^2$ Weyl matrices are orthogonal for the Hilbert–Schmidt inner product. Choose a unit $v$ with $\langle v|W_{ab}|v\rangle\ne0$ for all $(a,b)$. Such $v$ exists: a nonzero complex matrix cannot have identically zero quadratic form, by complex polarization. The squared modulus of each form is a nonzero real homogeneous polynomial. Their finite product is nonzero and cannot vanish on an open set. If it vanished everywhere on the unit sphere, homogeneity would make it vanish on every vector, a contradiction.

Set $z_{ab}=W_{ab}v$. Conjugating a Weyl basis matrix by $W_{ab}$ multiplies it by the character $\omega^{bs-at}$, for its indices $(s,t)$. These characters of $(\mathbb Z/d\mathbb Z)^2$ are pairwise distinct, including when $d$ is composite. Summing them shows

$$
\sum_{ab}|z_{ab}\rangle\langle z_{ab}|=dI_d.
$$

Moreover every Weyl coefficient of $|v\rangle\langle v|$ is nonzero, because the adjoint of a Weyl matrix is another one up to phase. Fourier projection of the orbit onto each character therefore produces a nonzero multiple of the corresponding Weyl matrix. The complex span of the orbit projectors is the full matrix algebra. Since they are Hermitian, their real span is $\operatorname{Herm}(d)$: taking the Hermitian part of a complex linear combination gives its real-coefficient expression for any Hermitian target.

For $W$ with rows $\langle z_{ab}|$, tightness gives $W^\dagger W=dI$, so $G\preceq dI$. The bound $\operatorname{Tr}(GQ)\le d\operatorname{Tr}Q\le dm$ is attained by $G$. Equality forces $Q=WLW^\dagger$ with $\langle z_{ab}|L|z_{ab}\rangle=1$, and informational completeness forces $L=I$. The normalized value is $d/m=1/d$. Tensoring the frame and its spanning projectors gives the same uniqueness proof with dimension $d^n$ and $d^{2n}$ labels. Apply Theorem 20.2. Finally if $m<d^2$, the Li–Tam argument in Theorem 20.4 supplies an extreme maximizing correlation matrix of rank at most $\lfloor\sqrt m\rfloor<d$. Its physical realization rules out a forced rank $d$. No equiangularity assumption or SIC existence conjecture is used.

**Theorem 20.6 (Exactly when ordinary Petz is optimal).** In the general family of Theorem 20.2 let $M=\sum_i p_i|z_i\rangle\langle z_i|$. The ordinary, unrotated Petz channel for discarding $Z$, with reference $\tau_{YZ}$, has Gram $Q=G$ and score $\operatorname{Tr}(M^2)$. It maximizes the support payoff if and only if every $z_i$ is an eigenvector of $M$. If the graph joining $i,j$ when $G_{ij}\ne0$ is connected, this criterion is equivalent to $M$ being scalar on its support. Furthermore

$$
I(X:Z\mid Y)_\tau=H(M),\qquad
\max_{\mathcal R}F_{\mathrm{sq}}(\tau,\sigma_{\mathcal R})=e^{-I(X:Z\mid Y)_\tau}
\quad\Longleftrightarrow\quad M\text{ has flat nonzero spectrum}.
$$

Proof. The physical marginals are $\tau_Y=D_p$ and $\tau_{YZ}=\sum_i p_i|i,z_i\rangle\langle i,z_i|$. The ordinary Petz formula gives

$$
\mathcal P(A)=\tau_{YZ}^{1/2}(D_p^{-1/2}AD_p^{-1/2}\otimes I_Z)\tau_{YZ}^{1/2},\qquad
\mathcal P(|i\rangle\langle j|)=G_{ij}|i,z_i\rangle\langle j,z_j|.
$$

Here $p_i>0$, so $D_p$ is faithful and the formula is already a full-space CPTP map. This is the supported-core convention in [ReferencePetzChannel, `completed_reference_petz_channel`](https://github.com/the-omega-institute/trureturing/blob/9551c4348fadb1a4691378cbe83f18d93477c645/Blueprint/D5/S3/Quantum/Recovery/ReferencePetzChannel.md): its complement reset is zero for a faithful input reference. Substitution in Theorem 20.2 gives $Q=G$ and $\sum_{ij}p_ip_j|G_{ij}|^2=\operatorname{Tr}(M^2)$.

The correlation SDP with $H=D_pGD_p$ has dual $\min\operatorname{Tr}\Lambda$ over real diagonal $\Lambda\succeq H$. The primal $Q=I$ and a large dual diagonal are strictly feasible. With $G=WW^\dagger$, complementary slackness says that $Q=G$ is optimal exactly when a dual feasible $\Lambda$ satisfies

$$
(\Lambda-H)W=0,\qquad
\Lambda_{ii}\langle z_i|=p_i\langle z_i|M.
$$

Necessity of the eigenvector condition follows. For sufficiency suppose $Mz_i=\mu_i z_i$ and take $\Lambda_{ii}=p_i\mu_i$. Distinct eigenvalue blocks are orthogonal. On a block of eigenvalue $\mu$, the matrix $F=D_p^{1/2}W$ satisfies $F^\dagger F=\mu P$ on its spanned eigenspace, since all contributions to that eigenspace come from this block. Its nonzero squared singular values equal $\mu$, so $\mu I-FF^\dagger\succeq0$. Congruence by $D_p^{1/2}$ gives the block inequality $\Lambda-H\succeq0$. The annihilation equation also holds, proving optimality. Nonorthogonal eigenvectors of a Hermitian matrix have the same eigenvalue, proving the connected-graph assertion. For example, two vectors with overlap modulus $0<c<1$ and weights $p,1-p$ have optimum $p^2+(1-p)^2+2p(1-p)c$, whereas Petz gives the same expression with $c^2$ in place of $c$; ordinary Petz is not universally optimal.

The target is pure, so $H(XYZ)=0$, $H(XY)=H(M)$, and the equal nonzero spectra of $\tau_{YZ}$ and $\tau_Y$ are $p$. This gives the conditional information formula. If the positive eigenvalues $\lambda_j$ of $M$ are not all equal, strict Jensen with weights $\lambda_j$ gives

$$
\log\operatorname{Tr}(M^2)=\log\sum_j\lambda_j\lambda_j
>\sum_j\lambda_j\log\lambda_j=-H(M).
$$

Even the Petz score then exceeds $e^{-H(M)}$. If $M=P/k$ on a rank-$k$ support, every $z_i$ belongs to that support, Petz is optimal by the criterion, and its score is $1/k=e^{-H(M)}$. This proves the equivalence. The comparison is the recovery bound of Fawzi–Renner, [arXiv:1410.0664v3](https://arxiv.org/abs/1410.0664v3), expressed with natural logarithms and squared fidelity as $F_{\mathrm{sq}}^{\mathrm{rec}}\ge e^{-I}$. That theorem guarantees a recovery channel; it does not assert that ordinary Petz attains the optimum. The criterion and the saturation classification above are derived for this family. In particular the tetrahedral and Weyl frames saturate the bound on every tensor power while requiring exponential exact Kraus rank.

**Theorem 20.7 (Rank versus relative precision through a tight POVM).** Assume uniform weights and $\sum_i|z_i\rangle\langle z_i|=(m/d)I_d$. For $1\le r\le d$ let $V_r$ be the best score over channels of Kraus rank at most $r$. Then

$$
V_r=\frac1d\max_{\rho\succeq0,\ \operatorname{Tr}\rho=1,\ \operatorname{rank}\rho\le r}
\left(\sum_i\sqrt{\frac{q_i(\rho)}m}\right)^2,\qquad
q_i(\rho)=\frac dm\langle z_i|\rho|z_i\rangle.
$$

Thus the parenthesized sum is classical affinity to the uniform law for the POVM $E_i=(d/m)|z_i\rangle\langle z_i|$. If the projectors span $\operatorname{Herm}(d)$, equality $V_r=1/d$ requires $r=d$. For every tight frame,

$$
dV_r\ge\frac dr\left[\frac{\Gamma(r+1/2)\Gamma(d)}{\Gamma(r)\Gamma(d+1/2)}\right]^2
\ge\left[\frac{\Gamma(r+1/2)}{\sqrt r\,\Gamma(r)}\right]^2
\ge\left(1-\frac1{2r}\right)^2.
$$

All these statements apply to tensor frames. In particular, for $0<\epsilon<1$, rank $\min(d^n,\lceil1/\epsilon\rceil)$ attains at least $(1-\epsilon)d^{-n}$ on $n$ copies, uniformly in $n$.

Proof. For a rank-at-most-$r$ channel, Theorem 20.2 yields $Q=AA^\dagger$ with $A$ having $r$ columns and each row in the unit ball. The score is $m^{-2}\|W^\dagger A\|_F^2$. Successively maximizing this positive quadratic objective in each row ball gives a row-unit matrix with at least the same score. Such a matrix is physically realizable with at most $r$ Kraus operators. Frobenius duality therefore gives

$$
m\sqrt{V_r}=\max_{\|B\|_F=1}\ \max_{\|A_{i\cdot}\|=1}
\operatorname{Re}\operatorname{Tr}(B^\dagger W^\dagger A)
=\max_{\|B\|_F=1}\sum_i\|\langle z_i|B\|.
$$

Here $B$ is $d\times r$, and independent row alignment attains the inner maximum. The matrices $BB^\dagger$ are exactly the states of rank at most $r$. Squaring gives the formula and its scaling. Cauchy–Schwarz bounds the squared affinity by one, with equality precisely when $q_i=1/m$ for all $i$. Informational completeness then forces $\rho=I_d/d$, because all $\langle z_i|(\rho-I_d/d)|z_i\rangle$ vanish.

Choose $\rho=P_r/r$ for a Haar-uniform rank-$r$ orthogonal projection. For $r<d$, each $X_i=\langle z_i|P_r|z_i\rangle$ has $\operatorname{Beta}(r,d-r)$ law, with density $x^{r-1}(1-x)^{d-r-1}/B(r,d-r)$; for $r=d$, $X_i=1$ deterministically. Hence

$$
\mathbb E\sqrt{X_i}=\frac{\Gamma(r+1/2)\Gamma(d)}{\Gamma(r)\Gamma(d+1/2)}.
$$

The maximum sum of square roots is at least its expectation, which proves the first lower bound, also at $r=d$. Jensen for a gamma variable of shape $d$ gives the second bound as in Theorem 20.4. For a unit-scale gamma variable $T$ of mean and variance $r$,

$$
\mathbb E(\sqrt T-\sqrt r)^2\le\frac{\mathbb E(T-r)^2}{r}=1,\qquad
\mathbb E(\sqrt T-\sqrt r)^2=2r-2\sqrt r\,\mathbb E\sqrt T.
$$

Thus $\Gamma(r+1/2)/(\sqrt r\Gamma(r))\ge1-1/(2r)$, proving the last bound. Tensor-frame tightness and informational completeness are preserved, so replace $d$ by $d^n$. Finally $(1-1/(2r))^2\ge1-1/r$, which gives the precision assertion; if $d^n$ is smaller, the exact optimum uses rank $d^n$.

**Theorem 20.8 (Exact finite-sample risks, including rank constraints).** Assume the uniform tight frame has a finite group acting transitively on its labels by unitaries up to phases. Use its product action on $n$ copies, and in this theorem write $m,d,\tau,V_r$ for the tensor-frame label count, dimension, pure target and optimum of Theorem 20.7. For $r\ge d$ put $V_r=1/d$. Let $\beta_r(T)$ be worst acceptance over the full joint channels of Kraus rank at most $r$. Every effect satisfies

$$
\beta_r(T)\ge V_r\operatorname{Tr}(T\tau),
$$

and $T=t\tau$ attains equality for every $0\le t\le1$. Consequently, for $0\le\beta\le1$,

$$
\min_{T:\beta_r(T)\le\beta}\alpha(T)=\max(0,1-\beta/V_r),\qquad
\min_T\max\{\alpha(T),\beta_r(T)\}=\frac{V_r}{1+V_r},\qquad
\min_T\{\alpha(T)+\beta_r(T)\}=V_r.
$$

Both the tetrahedral frame and the Weyl orbit satisfy the group assumption. For unrestricted rank the formulas hold for every uniform tight frame, without a group assumption.

Proof. Compactness gives a maximizing row-unit Gram $Q$ of rank at most $r$. Its physical realization is supported on the span of the orthonormal vectors $e_i=|i,i,z_i\rangle$, where its matrix is $\sigma_{ij}=m^{-1}G_{ji}Q_{ij}$ and $|\tau\rangle=m^{-1/2}\sum_i e_i$. Write $U_gz_i=\eta_i z_{\pi_g i}$, $|\eta_i|=1$. Then

$$
G_{\pi_g i,\pi_g j}=\eta_i\overline{\eta_j}G_{ij},\qquad
Q'_{\pi_g i,\pi_g j}=\eta_i\overline{\eta_j}Q_{ij}
$$

defines another feasible correlation matrix of the same rank. The corresponding $\sigma'$ is just the permutation of $\sigma$ in the $e_i$ basis, so its target overlap is still $V_r$. Average these physical alternatives over the finite group. Although this average need not obey the rank constraint, its payoff is at most the supremum over the original class, which is all that is needed. The averaged positive operator commutes with the transitive label permutations. Their fixed subspace in this span is the single line through $|\tau\rangle$. Thus $\overline\sigma|\tau\rangle=V_r|\tau\rangle$ and $\overline\sigma\succeq V_r\tau$. This gives the lower bound for every positive $T$. The support payoff definition gives equality for $t\tau$. Choosing $t=\min(1,\beta/V_r)$ gives the first curve; balancing $1-t=tV_r$ gives the symmetric maximum risk, and minimizing $1-t+tV_r$ gives the sum risk.

The orientation-preserving tetrahedral rotation group is implemented by qubit unitaries on its four projector rays, and acts transitively; the Weyl group acts transitively on its orbit up to phases. Their finite product groups do the same on tensor strings. For unrestricted rank the ordinary Petz alternative instead gives the direct certificate $\sigma_{ij}=m^{-1}|G_{ij}|^2$. Tightness gives row sums $1/d$, so $\sigma|\tau\rangle=d^{-1}|\tau\rangle$ and $\sigma\succeq d^{-1}\tau$. The same proof gives all three curves without averaging. In the original $d_0$-dimensional frame the unrestricted $n$-copy symmetric risk is $1/(d_0^n+1)$, with exponent $\log d_0$; the zero-first-error budget endpoint is also $\log d_0$.

**Theorem 20.9 (Exact preservation of the physical output $XY$ marginal).** In Theorem 20.2 impose the additional constraint $\operatorname{Tr}_Z\sigma_{\mathcal R}=\tau_{XY}$. Let $\mathcal C$ be the connected components of the graph with edges $G_{ij}\ne0$, and put $M_c=\sum_{i\in c}p_i|z_i\rangle\langle z_i|$. The exact support optimum is

$$
w_{\mathrm{pres}}=\sum_{c\in\mathcal C}\|M_c\|_{\mathrm{op}}^2.
$$

For a connected uniform tight frame of dimension $d$, the $n$-copy optimum is $d^{-2n}$. Its full finite-sample curves are those of Theorem 20.8 with $V=d^{-2n}$, without a rank constraint. Hence both the zero-first-error endpoint and the symmetric exponent are $2\log d$. The tetrahedral and the Weyl constructions have connected graphs.

Proof. Take a Stinespring isometry $U:Y\to YZE$. Conditioning the preserved $XY$ output on $X=i$ gives the pure $Y$ state $|i\rangle\langle i|$. Since $p_i>0$, this forces $U|i\rangle=|i\rangle|w_i\rangle_{ZE}$ with unit $w_i$. The coefficient between $|ii\rangle$ and $|jj\rangle$ in the output marginal equals its input coefficient times $\langle w_j|w_i\rangle$. Whenever $G_{ij}\ne0$, preservation therefore forces $\langle w_j|w_i\rangle=1$, hence $w_i=w_j$. The vector is constant on each connected component. Writing $\rho_c$ for the unnormalized $XY$ block of $\tau_{XY}$ on $c$, every possible recovered state has the form

$$
\sigma=\sum_c\rho_c\otimes\theta_c
$$

for states $\theta_c$ on $Z$. Conversely, measuring only the orthogonal component subspaces of $Y$ and appending $\theta_c$ preserves the input: different component blocks were already incoherent. Such states are therefore physically attainable. Expanding the target overlap in one block gives

$$
\langle\tau|(\rho_c\otimes\theta_c)|\tau\rangle
=\sum_{i,j\in c}p_ip_j\langle z_j|z_i\rangle\langle z_i|\theta_c|z_j\rangle
=\operatorname{Tr}(\theta_c M_c^2).
$$

Choosing a top eigenvector of each $M_c$ proves the operator-norm formula.

For a connected tight frame $M=I_d/d$, so the value is $d^{-2}$. Its tensor overlap graph stays connected: change one coordinate at a time along a one-copy path, keeping all other coordinates fixed, whose self-overlaps are one. Thus the formula applies on every tensor power. Appending $I_{d^n}/d^n$ is an admissible recovery. The Schmidt coefficients of $|\tau\rangle^{\otimes n}$ across $X^nY^n:Z^n$ are all $d^{-n/2}$, so its output $\tau_{XY}^{\otimes n}\otimes I_{d^n}/d^n$ has the target vector as eigenvector of eigenvalue $d^{-2n}$. It consequently dominates $d^{-2n}\tau^{\otimes n}$. Scaled support effects attain the bound, and the proof of the three testing curves in Theorem 20.8 applies. Finally informationally complete frame projectors cannot have a disconnected overlap graph: different components would span orthogonal subspaces and all projectors would be block diagonal, failing to span the off-diagonal Hermitian matrices. This covers the Weyl family; the tetrahedral overlaps are all nonzero directly.

**Theorem 20.10 (Sharp stable variation, uniformly in tensor powers).** Let $d\ge2$, let the $m$ uniform unit vectors be a tight frame on $\mathbb C^d$, and assume their overlap graph is connected. Define

$$
L_{ij}=\frac dm|G_{ij}|^2,\qquad \gamma=1-\lambda_2(L)>0.
$$

For any full joint recovery channel with $D(\operatorname{Tr}_Z\sigma_{\mathcal R},\tau_{XY})\le\delta$, $0\le\delta\le1$, some state $\theta$ on $Z$ satisfies

$$
D(\sigma_{\mathcal R},\tau_{XY}\otimes\theta)\le\sqrt{\delta/\gamma},\qquad
\operatorname{Tr}(\tau\sigma_{\mathcal R})\le\left(\frac1d+\sqrt{\frac\delta{d\gamma}}\right)^2.
$$

Let $V(\delta)$ be the best support score under this marginal-distance constraint. If $\gamma\ge\gamma_0>0$, then with constants independent of $m,d,\delta$,

$$
c\left(\frac{\sqrt\delta}{d^{3/2}}+\frac\delta d\right)
\le V(\delta)-\frac1{d^2}
\le C_{\gamma_0}\left(\frac{\sqrt\delta}{d^{3/2}}+\frac\delta d\right),
\quad c=\frac12\left(\frac{\sqrt\pi}{2\sqrt2}-\frac12\right)>0,\quad
C_{\gamma_0}=\max\{2/\sqrt{\gamma_0},1/\gamma_0\}.
$$

On $n$ copies these bounds hold for arbitrary collective channels with $d$ replaced by $d^n$ and the same $\gamma,c,C_{\gamma_0}$. For the tetrahedral frame $\gamma=2/3$. Its unrestricted attaining channel is uniquely ordinary Petz, on every tensor power, and its output marginal has distance exactly $1-(2/3)^n$ from the true $XY$ marginal.

Proof. Tightness makes $L$ symmetric stochastic. The matrix $|G_{ij}|^2$ is the Hilbert–Schmidt Gram of the frame projectors, so $L\succeq0$ and its spectrum lies in $[0,1]$. Connectivity makes its eigenvalue one simple, giving the stated positive gap.

Use a Stinespring isometry $U:Y\to YZE$ for the arbitrary channel and set $w_i=(\langle i|_Y\otimes I_{ZE})U|i\rangle$, so $\|w_i\|\le1$, and $\overline w=m^{-1}\sum_iw_i$. In the diagonal-label basis $|ii\rangle$ the support projection of $\tau_{XY}$ is $(d/m)\overline G$. Its expectation under $\tau_{XY}$ is one; expanding its expectation under the recovered marginal and using the variational bound for half trace distance gives

$$
1-\delta\le\frac1m\sum_{ij}L_{ij}\langle w_j|w_i\rangle
\le\|\overline w\|^2+(1-\gamma)\left(\frac1m\sum_i\|w_i\|^2-\|\overline w\|^2\right)
\le1-\gamma(1-\|\overline w\|^2).
$$

The middle inequality is the spectral-gap bound on the mean-zero vector field, coordinate by coordinate in $ZE$. Thus $1-\|\overline w\|^2\le\delta/\gamma$. If $\overline w\ne0$, put $w=\overline w/\|\overline w\|$ and $\theta=\operatorname{Tr}_E|w\rangle\langle w|$. Purify the physical input with a further register $F$ as $m^{-1/2}\sum_i|ii\rangle|z_i\rangle_F$. The actual output purification and the purification appending $w$ have overlap $m^{-1}\sum_i\langle w|w_i\rangle=\|\overline w\|$. The half trace distance of pure states of overlap $a$ is $\sqrt{1-|a|^2}$, as diagonalizing their two-dimensional difference shows. Partial trace contracts this distance, proving the first bound. If $\overline w=0$, then $\delta\ge\gamma$ and any $\theta$ works since state distance is at most one. These steps use the trace-distance convention and contraction supplied by the cited FiniteTraceDistance framework; they do not assume output label preservation.

For the sharper score bound put $a_i=(\langle z_i|\otimes I_E)w_i$. The Gram expansion, applied coordinatewise in $E$, and $G\preceq(m/d)I$ give

$$
\operatorname{Tr}(\tau\sigma_{\mathcal R})\le\frac1d\frac1m\sum_i\|a_i\|^2.
$$

Split $w_i=\overline w+(w_i-\overline w)$. Tightness makes the mean part's average squared amplitude $\|\overline w\|^2/d\le1/d$. The other part has average squared amplitude at most

$$
\frac1m\sum_i\|w_i-\overline w\|^2
=\frac1m\sum_i\|w_i\|^2-\|\overline w\|^2\le\delta/\gamma.
$$

The triangle inequality in the Hilbert direct sum of these amplitude spaces now bounds the square root of the average by $1/\sqrt d+\sqrt{\delta/\gamma}$. This proves the score bound. Subtracting $d^{-2}$ and expanding gives $2\sqrt\delta/(d^{3/2}\sqrt\gamma)+\delta/(d\gamma)$, establishing the upper variation inequality.

For a physical lower linear term, mix the channel appending any pure state with ordinary Petz, with mixing weight $\delta$. The append channel has zero marginal disturbance and score $d^{-2}$; Petz has score $d^{-1}$, and its marginal disturbance is at most one. Convexity of half trace distance therefore gives

$$
V(\delta)-d^{-2}\ge\delta(d^{-1}-d^{-2})\ge\frac\delta{2d}.
$$

For the lower square-root term fix a unit $z\in\mathbb C^d$. For each $i$ take a unit $v_i\perp z$ and choose its phase so that, with $a_i=\langle z_i|z\rangle$ and $b_i=\langle z_i|v_i\rangle$,

$$
\overline{a_i}b_i=|a_i|\sqrt{1-|a_i|^2}.
$$

Indeed use the normalized projection of $z_i$ onto $z^\perp$ and adjust its phase; zero or unit overlap permits any compatible choice. For $0\le s\le1$ define the two physical isometries

$$
U_\pm|i\rangle=|i\rangle(\sqrt{1-s}\,z\ \pm\sqrt s\,v_i).
$$

Each branch is unit and distinct labels are orthogonal. Because every $v_i\perp z$, both output $XY$ marginals are $(1-s)\tau_{XY}+s\omega_{XY}$ for a density operator $\omega_{XY}$ independent of the sign. Thus $D(\operatorname{Tr}_Z\sigma_\pm,\tau_{XY})\le s$ in the stated half trace norm, with no missing factor of two. Since the vector $a=Wz$ satisfies $Ga=(m/d)a$, their scores obey the exact sign convention

$$
\operatorname{Tr}(\tau\sigma_\pm)
=\frac{1-s}{d^2}+\frac{s}{m^2}b^\dagger Gb
\ \pm\frac{2\sqrt{s(1-s)}}{md}\sum_i|a_i|\sqrt{1-|a_i|^2}.
$$

The signs refer to these two isometries, not an error estimate. Choose the plus sign and discard the nonnegative quadratic term. For Haar-uniform $z$, $|a_i|^2$ has exactly the $\operatorname{Beta}(1,d-1)$ law used in Theorem 20.4. With $B$ denoting the Euler beta function,

$$
\mathbb E\bigl[|a_i|\sqrt{1-|a_i|^2}\bigr]
=(d-1)B(3/2,d-1/2)
=\frac{\sqrt\pi}{2}\frac{d-1}{d}\frac{\Gamma(d-1/2)}{\Gamma(d)}
\ge\frac{\sqrt\pi}{4\sqrt d}.
$$

For the inequality, Jensen for a gamma variable of shape $d-1/2$ gives $\Gamma(d)/\Gamma(d-1/2)\le\sqrt{d-1/2}$, and $(d-1)/d\ge1/2$. Some $z$ therefore attains at least this average sum. With $0<s=\delta\le1/2$ the plus-channel score increment is at least

$$
\frac{\sqrt\pi}{2}\frac{\sqrt{s(1-s)}}{d^{3/2}}-\frac{s}{d^2}
\ge\left(\frac{\sqrt\pi}{2\sqrt2}-\frac12\right)\frac{\sqrt\delta}{d^{3/2}}.
$$

Here $\sqrt{1-s}\ge1/\sqrt2$ and $\sqrt{s/d}\le1/2$. Taking the larger of this construction and the linear mixture bounds half their sum with the claimed $c$. For $\delta>1/2$, $\sqrt\delta/d^{3/2}\le\delta/d$ since $d\ge2$, so the linear bound alone is at least one quarter of their sum, which is stronger than the stated $c$. At $\delta=0$ Theorem 20.9 gives equality. This proves the sharp order with explicit uniform constants.

For tensor powers the stochastic matrix is $L^{\otimes n}$. All one-copy eigenvalues are nonnegative, so its largest eigenvalue below one is still $\lambda_2(L)$, obtained by taking one nonconstant eigenvector and constants in the other factors. Thus its gap is the original $\gamma$. The entire upper proof and the two physical lower constructions apply with $m^n,d^n$, proving uniformity for joint channels, without a product-channel restriction. In the tetrahedral case $L$ has diagonal $1/2$ and off-diagonal $1/6$, so its eigenvalues are $1,1/3,1/3,1/3$ and $\gamma=2/3$.

Finally Theorem 20.3 gives a unique optimal Gram on every tetrahedral tensor power. Its unit diagonal forces equality in $\sum_a|\langle i,z_i|K_a|i\rangle|^2\le\sum_a\|K_a|i\rangle\|^2=1$, so every $K_a|i\rangle$ lies in the line through $|i,z_i\rangle$. Hence this Gram fixes the entire channel on matrix units; it is ordinary Petz. On one copy its output $XY$ marginal $\mu$ has diagonal $1/4$ and off-diagonal entries equal to those of $\tau_{XY}$ divided by three, giving on the diagonal-label span

$$
\mu=\tfrac13\tau_{XY}+\tfrac23 I_4/4.
$$

The true marginal is $P/2$ for a rank-two projection $P$. Thus $\mu$ has eigenvalue $1/3$ on $P$ and $1/6$ on its orthogonal complement. On $P^{\otimes n}$, $\mu^{\otimes n}$ is uniform and has total mass $(2/3)^n$; outside it the true tensor marginal vanishes. Splitting the commuting difference over these orthogonal blocks gives

$$
D(\mu^{\otimes n},\tau_{XY}^{\otimes n})=1-(2/3)^n.
$$

This establishes the exact disturbance needed for unrestricted attainment in this example, alongside the rank threshold and the stable variation bounds.

## 追加锚（本行以下为增补区）

## 21. Recovery coefficients, the exact two-marginal frontier and its environment rank

This append-only continuation of §20 uses Theory `dev` revision `7503303c101014618ca7f5a4530132a3db7e4767` and the supplied source `quantum-marginal-disturbance-leading-coefficient.txt` (2026-12-03), assembled here by Codex. It refines the recovery experiment of Theorems 20.9–20.10 without changing any earlier statement, bytes, numbering, authorship, source metadata or license. The positive-payoff, recovery, correlation-matrix and trace-distance references in §20 retain their stated scopes. The related mechanism that converts a connected graph of overlapping input states into channel rigidity and quantitative stability is also attributed to Mayer–Knill, *Quantum Process Fidelity Bounds from Sets of Input States*, Physical Review A **98**, 052326 (2018), [doi:10.1103/PhysRevA.98.052326](https://doi.org/10.1103/PhysRevA.98.052326). That attribution concerns the graph/stability mechanism; the particular matched-input experiment and formulas below are proved here. No research priority is claimed, and these source proofs make no formalization or freezing assertion.

Retain the finite-dimensional CPTP and half trace-distance conventions of §20. Unless an equiangular hypothesis is specified, let $z_1,\ldots,z_m\in\mathbb C^d$, $d\ge2$, be unit vectors with $\sum_i|z_i\rangle\langle z_i|=(m/d)I_d$ and connected nonzero-overlap graph. Put $G_{ij}=\langle z_i|z_j\rangle$, $P_i=|z_i\rangle\langle z_i|$, and

$$
|\tau\rangle=m^{-1/2}\sum_i|ii\rangle|z_i\rangle,\qquad
L_{ij}=\frac dm|G_{ij}|^2,\qquad
\lambda=\|L|_{\mathbf1^\perp}\|_{\mathrm{op}}<1.
$$

Here $L$ is positive semidefinite, symmetric and stochastic, as proved in Theorem 20.10. On $n\ge1$ copies write $M=m^n$, $D=d^n$, $z_{\boldsymbol i}=\bigotimes_{a=1}^nz_{i_a}$, $P_{\boldsymbol i}=|z_{\boldsymbol i}\rangle\langle z_{\boldsymbol i}|$, and $L_n=L^{\otimes n}$. A joint channel $\mathcal R:Y^n\to Y^nZ^n$ has actual output $\sigma=(\mathrm{id}_{X^n}\otimes\mathcal R)(\tau_{XY}^{\otimes n})$. Its two disturbances and agreements are

$$
\delta_{XY}=\tfrac12\|\sigma_{X^nY^n}-\tau_{XY}^{\otimes n}\|_1,\quad
\epsilon_{YZ}=\tfrac12\|\sigma_{Y^nZ^n}-\tau_{YZ}^{\otimes n}\|_1,\qquad
q_{XY}=1-\delta_{XY},\quad q_{YZ}=1-\epsilon_{YZ}.
$$

The input is always the true $XY$ marginal. In particular, the two output constraints are separate physical conditions, not restrictions on an auxiliary Gram matrix. Environments in Stinespring representations may have arbitrary finite dimension; no bound on Kraus rank is imposed until Theorem 21.6.

For later use, choose a Stinespring isometry $U:Y^n\to Y^nZ^nE$ and its diagonal field $w_{\boldsymbol i}=(\langle\boldsymbol i|_{Y^n}\otimes I)U|\boldsymbol i\rangle$. On fields use $\langle f,g\rangle=M^{-1}\sum_{\boldsymbol i}\langle f_{\boldsymbol i},g_{\boldsymbol i}\rangle$, so $\|w\|^2\le1$. Let $N$ be the fiber projection $(Nf)_{\boldsymbol i}=(P_{\boldsymbol i}\otimes I_E)f_{\boldsymbol i}$. If $E_{XY}$ and $E_{YZ}$ denote the expectations of the support projections of the two true marginals in the corresponding returned marginals, direct expansion gives

$$
q_{XY}\le E_{XY}=\langle w,L_nw\rangle,\qquad
q_{YZ}\le E_{YZ}\le\langle w,Nw\rangle+1-\|w\|^2.
$$

Indeed the true $XY$ support projection on the diagonal-label span is $(D/M)\overline{G^{\otimes n}}$, giving the first identity exactly as in Theorem 20.10. The true $YZ$ support projection is $\sum_{\boldsymbol j}|\boldsymbol j,z_{\boldsymbol j}\rangle\langle\boldsymbol j,z_{\boldsymbol j}|$. Since the channel input on $Y^n$ is $I_M/M$, its expectation has diagonal-label contribution $\langle w,Nw\rangle$; the contributions with returned $Y$ label different from its input are at most their total probability $1-\|w\|^2$. Finally, for any support projection $\Pi$ of a reference state $\rho$, the variational formula for half trace distance gives $1-D(\omega,\rho)\le\operatorname{Tr}(\Pi\omega)$. These facts apply to all joint channels, including those that change the label.

**Theorem 21.1 (The uniform high-copy coefficient).** Let $V_n(\delta)$ be the maximum of $\operatorname{Tr}(\tau^{\otimes n}\sigma)$ subject only to $\delta_{XY}\le\delta$, $0\le\delta\le1$. For every integer $0\le k<n$,

$$
\begin{aligned}
D V_n(\delta)&\ge D^{-1}+\delta(1-D^{-1}),\\
D V_n(\delta)&\le\min\left\{1,\left[\sqrt{Q_{n,k}}+\sqrt{\frac{\delta}{1-\lambda^{k+1}}}\right]^2\right\},\qquad
Q_{n,k}=\sum_{j=0}^k\binom nj d^{-(n-j)}.
\end{aligned}
$$

For each fixed $0<\eta<\log d$ this implies the uniform relative limit

$$
\sup_{e^{-n(\log d-\eta)}\le\delta\le1}
\left|\frac{d^n V_n(\delta)}{\delta}-1\right|\longrightarrow0.
$$

Consequently $V_n(\delta_n)=(\delta_n+o(\delta_n))/d^n$ for every $0<\delta_n\le1$ with $\limsup_n n^{-1}\log(1/\delta_n)<\log d$, including every fixed positive budget.

Proof. The first field identity gives $\langle w,L_nw\rangle\ge1-\delta$, hence $\langle w,(I-L_n)w\rangle\le\delta$, because $\|w\|^2\le1$. Decompose label functions orthogonally by subsets $S\subseteq\{1,\ldots,n\}$: the $S$ component is centered in each coordinate in $S$ and constant in the others. The restriction of $L_n$ to it has norm at most $\lambda^{|S|}$. Thus, writing low for $|S|\le k$ and high for $|S|>k$,

$$
\|w_{\mathrm{high}}\|^2\le\frac{\delta}{1-\lambda^{k+1}}.
$$

Define the contraction $(Af)_{\boldsymbol i}=(\langle z_{\boldsymbol i}|\otimes I_E)f_{\boldsymbol i}$. An $S$ component depends only on $i_S$. Independently averaging the other coordinates in its squared amplitude inserts $I_d/d$ in each missing $Z$ coordinate by tightness, while the remaining rank-one projections are bounded by the identity. This proves, with the arbitrary environment retained,

$$
\|Af_S\|^2\le d^{-(n-|S|)}\|f_S\|^2,\qquad
\|Aw_{\mathrm{low}}\|\le\sqrt{Q_{n,k}}\,\|w_{\mathrm{low}}\|\le\sqrt{Q_{n,k}}.
$$

The second inequality is the triangle inequality followed by Cauchy–Schwarz over the orthogonal $S$ components. The Gram-score bound from Theorem 20.10 is $\operatorname{Tr}(\tau^{\otimes n}\sigma)\le\|Aw\|^2/D$. Apply the contraction bound to the high part and combine the two norms. The unrestricted score is $1/D$ by Theorem 20.6, giving the other upper bound.

For the lower bound, the channel appending a fixed pure extension preserves $XY$ exactly and has score $D^{-2}$. Ordinary Petz has score $D^{-1}$ and disturbance at most one. Their mixture with Petz weight $\delta$ is physical and proves the stated lower bound. Take $k=\lfloor\sqrt n\rfloor$ for sufficiently large $n$. Since $Q_{n,k}\le d^{-n}(k+1)(nd)^k=d^{-n+o(n)}$ and $\lambda^{k+1}\to0$, uniformly for the displayed budget interval one has $Q_{n,k}/\delta\le e^{-\eta n+o(n)}\to0$. The upper relative bound tends to one, while the lower relative bound is at least one. This proves the uniform statement and its sequential consequence.

**Theorem 21.2 (Both tetrahedral endpoints and their limiting region).** For the tetrahedral frame of Theorem 20.3 put $a_n=(2/3)^n$ and $b_n=2^{-n}$. Exact preservation of the returned $YZ$ marginal forces $\delta_{XY}\ge1-a_n$, and ordinary Petz attains equality. Every joint channel obeys

$$
1-\delta_{XY}\le\bigl(\sqrt{a_n}+\sqrt{\epsilon_{YZ}}\bigr)^2.
$$

Exact $XY$ preservation forces $\epsilon_{YZ}\ge1-b_n$, attained by appending $I_D/D$. The limit points of feasible upper-budget pairs $(\delta,\epsilon)\in[0,1]^2$ are exactly $\delta+\epsilon\ge1$. More precisely, mixing Petz with the channel appending $I_D/D$, with Petz weight $t\in[0,1]$, gives the actual pair

$$
(\delta_{XY},\epsilon_{YZ})=(t(1-a_n),(1-t)(1-b_n)).
$$

For the score in Theorem 21.1 the tetrahedral lower bound can also use Petz weight $\min\{1,\delta/(1-a_n)\}$. The unrestricted value $2^{-n}$ is reached exactly when $\delta\ge1-a_n$.

Proof. Decompose the diagonal field as $w_{\boldsymbol i}=z_{\boldsymbol i}\otimes u_{\boldsymbol i}+v_{\boldsymbol i}$, with $v_{\boldsymbol i}$ orthogonal to the frame line in its $Z^n$ factor. The $YZ$ support bound above gives $\|v\|^2=\|w\|^2-\|Nw\|^2\le\epsilon_{YZ}$, and $\|u\|^2\le1$. On the line-valued part the $L_n$ quadratic form is represented on $u$ by $(L\circ G)^{\otimes n}$, where $\circ$ is entrywise product. For the tetrahedron $L\circ G=I_4/3+G/6$, whose top eigenvalue is $2/3$. Since $0\preceq L_n\preceq I$, the triangle inequality for $\sqrt{L_n}w$ proves the asserted inequality. Setting $\epsilon_{YZ}=0$ proves its endpoint lower bound. Petz maps $I_M/M$ to the true $YZ$ marginal, and Theorem 20.10 gives its exact $XY$ disturbance $1-a_n$.

At the opposite endpoint Theorem 20.9 and connectedness force the entire recovered state to be $\tau_{XY}^{\otimes n}\otimes\theta$. Its $YZ$ marginal is $I_M/M\otimes\theta$. Testing the true $YZ$ support gives expectation $M^{-1}\sum_{\boldsymbol i}\operatorname{Tr}(P_{\boldsymbol i}\theta)=1/D=b_n$. Hence its distance is at least $1-b_n$. For $\theta=I_D/D$, each $Y$ block commutes with its reference rank-one state, and diagonalizing it gives distance exactly $1-b_n$. Each endpoint channel realizes one true marginal exactly. Homogeneity of the norm on the segment from that reference marginal therefore gives both exact mixture distances, not just upper estimates. Passing to limits in the universal inequality forces $\delta+\epsilon\ge1$. These mixtures approach every boundary point; increasing upper budgets gives the rest of the half-plane in the square. Finally the improved score mixture uses Petz's actual disturbance. Uniqueness of the unrestricted tetrahedral attaining channel in Theorem 20.10 excludes attainment below that disturbance threshold.

**Theorem 21.3 (The finite-copy equiangular resolvent bound).** Suppose now that the one-copy frame is complex equiangular and tight with $m>d\ge2$. Then

$$
|G_{ij}|^2=\frac{m-d}{d(m-1)}\quad(i\ne j),\qquad
L=P+\lambda(I-P),\quad \lambda=\frac{d-1}{m-1}\in(0,1),
$$

where $P$ is the constant-label projection. Let $K\sim\operatorname{Bin}(n,1-1/d)$ and define, for $\xi>1$,

$$
R_n(\xi)=\mathbb E\frac1{\xi-\lambda^K}
=\sum_{k=0}^n\frac{\binom nk d^{-(n-k)}(1-1/d)^k}{\xi-\lambda^k}.
$$

For every $s>0$ the equation $sR_n(\xi)=1$ has exactly one root $\xi=\xi_n(s)>1$. Every joint channel satisfies $q_{XY}+s q_{YZ}\le\xi_n(s)$. In fact this is the exact support value for the actual two-distance budget set, with physical attainment proved in Theorem 21.4. For the tetrahedron its root equation is

$$
s\sum_{k=0}^n\frac{\binom nk 2^{-n}}{\xi-3^{-k}}=1.
$$

Proof. Tightness and equiangularity give the overlap value by summing $|G_{ij}|^2=m/d$ in a row, and then give the stated two eigenvalues of $L$. The field bounds yield

$$
q_{XY}+s q_{YZ}\le\langle w,(L_n+sN)w\rangle+s(1-\|w\|^2)
\le\lambda_{\max}(L_n+sN).
$$

The last step uses $\|w\|\le1$ and $\lambda_{\max}(L_n+sN)\ge s$, by testing a unit vector in $\operatorname{Ran}N$. The operator acts identically on every environment component, so its largest eigenvalue is independent of environment dimension.

Identify $\operatorname{Ran}N$ with scalar coefficient fields by $u_{\boldsymbol i}\mapsto z_{\boldsymbol i}u_{\boldsymbol i}$, tensor the identity if an environment is present. On one copy the compression $NPN$ is $G/m$ in these coordinates; its eigenvalues are $1/d$ on the $d$-dimensional range of $G$ and zero on its complement. The compression of $I-P$ is its complement. The spectral subset expansion of $(\xi I-L_n)^{-1}$ therefore has commuting compressed factors. In their simultaneous diagonalization its eigenvalues are

$$
\mathbb E\frac1{\xi-\lambda^{K'}},\qquad
K'=\sum_{a=1}^n B_a,\quad
\Pr(B_a=1)=1-p_a,\quad p_a\in\{1/d,0\},
$$

with independent Bernoulli variables. The function $k\mapsto(\xi-\lambda^k)^{-1}$ strictly decreases. Coupling Bernoulli variables shows that this mean is largest precisely when every $p_a=1/d$; replacing even one by zero strictly lowers it. Thus the compressed resolvent has norm $R_n(\xi)$, with maximal eigenspace exactly the tensor product of the one-copy $\operatorname{Ran}G$ subspaces, of dimension $D$ before adjoining the environment.

For $\xi>1$, congruence by $(\xi I-L_n)^{-1/2}$ shows

$$
L_n+sN\preceq\xi I\quad\Longleftrightarrow\quad
s\|N(\xi I-L_n)^{-1}N\|_{\mathrm{op}}\le1.
$$

Here the norm equality for the two products with the square root follows from their common nonzero singular values. The term $\Pr(K=0)/ (\xi-1)$ is positive, so $R_n$ decreases continuously from infinity to zero. Its unique root is therefore exactly $\lambda_{\max}(L_n+sN)$, proving the bound and the eigenspace description. Moreover $L_n\succeq\lambda^n I$ gives $\xi_n(s)\ge s+\lambda^n>s$.

**Theorem 21.4 (Physical attainment in both actual half trace distances).** In Theorem 21.3, every support direction $(1,s)$, $0<s<\infty$, is attained by a label-preserving Stinespring channel with environment dimension $D$. Let $\xi=\xi_n(s)$ and

$$
h_n(\xi)=\mathbb E(\xi-\lambda^K)^{-2}.
$$

Its actual agreements are

$$
q_{YZ}=\frac1{s^2h_n(\xi)}=\xi_n'(s),\qquad
q_{XY}=\xi-\frac1{s h_n(\xi)}=\xi-s\xi_n'(s).
$$

Consequently the compact downward-closed feasible set of lower bounds on $(q_{XY},q_{YZ})$ inside $[0,1]^2$ is determined exactly by these support numbers and the axis values one. Equivalently these formulas describe the complete finite-copy frontier for upper budgets on both physical marginal distances.

Proof. Use an environment identified with $\overline{\mathbb C^d}$ in each copy. On one copy put

$$
A_i=z_i\otimes\overline{z_i}=\operatorname{vec}(P_i),\qquad
B=\operatorname{vec}(I_d/d),\qquad C_i=A_i-B.
$$

Then $PA=B$, $NB=A/d$, $\langle B,C_i\rangle=0$, $\|B\|^2=1/d$ and $\|C_i\|^2=1-1/d$ for every label. On $n$ copies take $v=A^{\otimes n}$ and $\widetilde w=(\xi I-L_n)^{-1}v$. The compressed-resolvent maximum of Theorem 21.3 gives $N\widetilde w=R_n(\xi)v=v/s$, and thus $(L_n+sN)\widetilde w=\xi\widetilde w$. More explicitly,

$$
\widetilde w_{\boldsymbol i}
=\sum_{S\subseteq[n]}\frac1{\xi-\lambda^{|S|}}
\bigotimes_{a\in S}C_{i_a}\ \bigotimes_{a\notin S}B,
$$

with factors put in coordinate order. Rowwise orthogonality of these tensor terms proves $\|\widetilde w_{\boldsymbol i}\|^2=h_n(\xi)>0$, independent of $\boldsymbol i$. Set $w_{\boldsymbol i}=\widetilde w_{\boldsymbol i}/\sqrt{h_n(\xi)}$ and define the full isometry $U|\boldsymbol i\rangle=|\boldsymbol i\rangle_{Y^n}w_{\boldsymbol i}$. Distinct returned labels are orthogonal, so this is a physical CPTP channel on the entire input algebra. Its two support expectations sum to $\xi$ with weight $s$.

It is necessary to verify that these expectations equal the actual agreements. For $XY$, the returned matrix is supported on $|\boldsymbol i\boldsymbol i\rangle$ and has entries of $\tau_{XY}^{\otimes n}$ multiplied by $\langle w_{\boldsymbol j},w_{\boldsymbol i}\rangle$. In one coordinate

$$
\langle B,C_i\rangle=0,\qquad
\langle C_j,C_i\rangle=|G_{ij}|^2-1/d.
$$

Equiangularity makes the latter depend only on whether $i=j$. Expanding the tensor expression for $w$ therefore makes its row Gram depend only on the coordinatewise equality pattern. Multiplying by the true marginal entries shows that the returned $XY$ matrix belongs to the algebra spanned by tensor products of $I_m$ and $\overline G$. It commutes with the true support projection and is scalar on that support. The true marginal itself is uniform there, of rank $D$. If a density matrix is scalar on the rank-$r$ support of a reference $\Pi/r$, with no cross block, its scalar there is at most $1/r$; splitting the difference into the support and its complement gives half trace distance exactly $1-\operatorname{Tr}(\Pi\omega)$. This proves $q_{XY}=E_{XY}$ here.

For $YZ$, tracing out $X^n$ makes the state block diagonal in $Y^n$, with blocks $M^{-1}\operatorname{Tr}_E|w_{\boldsymbol i}\rangle\langle w_{\boldsymbol i}|$. The elementary vectorization identities are

$$
\operatorname{Tr}_E|B\rangle\langle B|=I_d/d^2,\quad
\operatorname{Tr}_E|A_i\rangle\langle B|=P_i/d,\quad
\operatorname{Tr}_E|B\rangle\langle A_i|=P_i/d,\quad
\operatorname{Tr}_E|A_i\rangle\langle A_i|=P_i.
$$

After expanding the tensor rows, every block is a linear combination of tensor products of $I_d$ and the corresponding $P_{i_a}$. It commutes with $P_{\boldsymbol i}$ and has a label-independent eigenvalue on that line. Thus the whole returned marginal is scalar on the true $YZ$ support, with no cross block there; that reference is uniform on its rank-$M$ support. The same distance calculation gives $q_{YZ}=E_{YZ}=\|Nw\|^2$, in the actual half trace norm. Since $N\widetilde w=v/s$ and $\|v\|=1$, this is $1/(s^2h_n(\xi))$; the eigenvalue equation gives the other formula. Differentiating $sR_n(\xi_n(s))=1$ and using $R_n'=-h_n$ gives the derivative identity.

The set of channels is compact in its finite-dimensional Choi representation, and trace distance is continuous. The set of lower agreement bounds is therefore compact; it is convex because channel mixtures make each distance no larger than its corresponding mixture, and it is downward closed inside the square. Exact $XY$ preservation and exact $YZ$ preservation are separately possible, giving both axis values one. Separation of a convex downward-closed set uses only nonnegative support directions: a negative coefficient can be replaced by zero by decreasing that coordinate. Thus all the stated support values, attained by the preceding physical channels, determine the whole feasible budget set.

**Theorem 21.5 (Centered balanced transition and the SIC scale).** Under the equiangular assumptions set

$$
t_n=d^{-n/2},\qquad
H_n(\xi)=\mathbb E\frac{1_{\{K\ge1\}}}{\xi-\lambda^K},\qquad
s_c=\frac1{H_n(1)}.
$$

Then $s_c\to1$. Uniformly for $\theta$ in compact real intervals,

$$
\xi_n(s_c+\theta t_n)
=1+t_n\frac{\theta+\sqrt{\theta^2+4}}2+o(t_n).
$$

Writing $b_n^*=\max_{\mathcal R}\min\{q_{XY},q_{YZ}\}$ for the best balanced agreement, one has

$$
b_n^*=\frac1{1+s_c}+\frac{t_n}{2}+o(t_n),\qquad
\min_{\mathcal R}\max\{\delta_{XY},\epsilon_{YZ}\}
=\frac{s_c}{1+s_c}-\frac{t_n}{2}+o(t_n).
$$

If the frame is symmetric informationally complete (SIC), so $m=d^2$, then $s_c=1+O((2/(d+1))^n)=1+o(t_n)$. The root transition can then be centered at $s=1$, and the balanced disturbance is $1/2-d^{-n/2}/2+o(d^{-n/2})$. In particular the tetrahedral transition at $s=1+\theta2^{-n/2}$ and its balanced disturbance have these formulas with $d=2$.

Proof. Since $K\to\infty$ in probability and $\lambda^K\le\lambda<1$ on $K\ge1$, bounded convergence gives $H_n(1)\to1$ and $H_n'(1)\to-1$. Its first two derivatives on $\xi\ge1$ are uniformly bounded by constants depending only on $\lambda$. As $\Pr(K=0)=d^{-n}=t_n^2$, for $x$ in any fixed compact subset of $(0,\infty)$,

$$
R_n(1+xt_n)=\frac{t_n}{x}+H_n(1)+xt_n H_n'(1)+O(t_n^2).
$$

Multiplication by $s_c+\theta t_n$ in the root equation gives, after subtraction of one and division by $t_n$, $\theta+1/x-x+o(1)=0$, uniformly on those sets. The unique positive solution is $x=(\theta+\sqrt{\theta^2+4})/2$. For bounded $\theta$, choose fixed positive lower and upper $x$ bracketing all these roots. Strict monotonicity in $\xi$ first localizes the true roots in that compact interval, and bracketing on either side of the limiting root then proves uniform convergence. This also justifies the stated $o(t_n)$ without presupposing root localization.

By the full convex support description in Theorem 21.4,

$$
b_n^*=\inf_{s\ge0}\frac{\xi_n(s)}{1+s},
$$

including the two axis limits. Indeed $(b,b)$ belongs to the downward-closed set exactly when $b(1+s)$ is at most every support value. Let $x=(\theta+\sqrt{\theta^2+4})/2$. In the centered window the derivative formula gives

$$
\xi_n'(s_c+\theta t_n)\longrightarrow\frac{x^2}{1+x^2},\qquad
\frac{\xi_n(s_c+\theta t_n)}{1+s_c+\theta t_n}
=\frac1{1+s_c}+\frac{t_n}{4}\sqrt{\theta^2+4}+o(t_n),
$$

uniformly for bounded $\theta$. For the first formula the $K=0$ contribution to $h_n(1+xt_n)$ is $1/x^2$, and the remaining contribution tends uniformly to one. The derivative of the ratio has numerator $g_n(s)=(1+s)\xi_n'(s)-\xi_n(s)$. The function $\xi_n$ is convex, being the top eigenvalue of an affine Hermitian pencil, and is smooth by its strictly monotone root equation. Thus $g_n'(s)=(1+s)\xi_n''(s)\ge0$. At each fixed negative $\theta$ the limiting numerator is negative, and at each fixed positive $\theta$ it is positive. A global minimum is therefore bracketed in the centered window; applying this for arbitrarily small fixed $|\theta|$ puts any minimizer at $s=s_c+o(t_n)$. The ratio expansion gives the claimed balanced value and disturbance.

For a SIC, $\lambda=1/(d+1)$ and $\mathbb E\lambda^K=(1/d+(1-1/d)\lambda)^n=(2/(d+1))^n$. Also

$$
H_n(1)-1=-t_n^2+\mathbb E\left[1_{\{K\ge1\}}\frac{\lambda^K}{1-\lambda^K}\right].
$$

Its absolute value is $O((2/(d+1))^n)$ because $1-\lambda^K\ge1-\lambda$ on $K\ge1$. The same bound holds for $s_c-1$. The strict inequality $2/(d+1)<d^{-1/2}$ for $d\ge2$ proves the stated smaller-than-transition scale and all specializations.

**Theorem 21.6 (Unique channel and minimum exact Kraus rank on interior support directions).** Suppose the equiangular tight frame is informationally complete: the real span of $P_1,\ldots,P_m$ is $\operatorname{Herm}(d)$. For every $n\ge1$ and $0<s<\infty$, there is exactly one channel attaining the unrestricted optimum $q_{XY}+s q_{YZ}=\xi_n(s)$. Its minimum Kraus rank is $D=d^n$. In particular this holds on every tetrahedral tensor power. The bound of Theorem 21.3 remains valid under any rank cap, but a cap smaller than $D$ excludes exact attainment. The statement is about full channels, independent of a chosen environment representation, and about the interior support directions; it makes no uniqueness assertion at the axis endpoints.

Proof. Fix an arbitrary Stinespring environment for an attaining channel. The upper-bound chain in Theorem 21.3 and $\xi_n(s)>s$ force $\|w\|^2=1$ and $w$ to belong to the top eigenspace of $L_n+sN$. Each diagonal row initially has norm at most one; their average squared norm is now one, so every row has norm one. Thus no isometry output has a component with a returned $Y$ label different from its input, and the entire channel is determined by its diagonal fields, not merely its support tests.

Put $v=(\xi I-L_n)w=sNw$. It is in $\operatorname{Ran}N$ and satisfies $N(\xi I-L_n)^{-1}Nv=v/s$. Conversely this compressed-resolvent eigenspace maps bijectively to the top eigenspace by $(\xi I-L_n)^{-1}$. The strict maximization in Theorem 21.3 identifies its coefficient fields, in each environment component, with $\operatorname{Ran}(G^{\otimes n})$. Such a coefficient field has the form $\langle z_{\boldsymbol i}|u\rangle$ for a common $u\in\mathbb C^D$. Consequently $v_{\boldsymbol i}=P_{\boldsymbol i}u$ in that component, up to a common scalar absorbed in $u$. Tightness makes this parametrization injective and shows that it covers the whole $D$-dimensional coefficient subspace. This explicitly identifies the top eigenspace before making any restriction on the environment.

Expand the resolvent in a norm-convergent geometric series. On one copy, $L^\ell$ sends the matrix field $P_i$ to $\lambda^\ell P_i+(1-\lambda^\ell)I_d/d$. Therefore the fields in the top eigenspace are precisely $w_{\boldsymbol i}=F_{\boldsymbol i}u$ componentwise in the environment, where the Hermitian positive matrices are

$$
F_{\boldsymbol i}=\sum_{\ell=0}^{\infty}\xi^{-\ell-1}
\bigotimes_{a=1}^n\left[\lambda^\ell P_{i_a}+(1-\lambda^\ell)I_d/d\right].
$$

Each $F_{\boldsymbol i}$ is positive definite: already the $\ell=1$ tensor term is positive definite. Write the common environment-component vectors as the columns of a $D$-by-$\dim E$ matrix $B_0$, and set $C_0=B_0B_0^\dagger\succeq0$. Row normalization, the entire remaining trace-preservation constraint for the label-preserving isometry, is

$$
\operatorname{Tr}(F_{\boldsymbol i}^2 C_0)=1\qquad\hbox{for every }\boldsymbol i.
$$

We now prove independently that the test matrices $F_{\boldsymbol i}^2$ span $\operatorname{Herm}(D)$. Put $Q=I_d/d$. Expanding $F$ in tensor words choosing $P_{i_a}$ or $Q$ in each coordinate gives a strictly positive coefficient for every word: the single term $\ell=1$ already has this property. Squaring preserves nonnegative word coefficients because $P_i^2=P_i$, $P_iQ=QP_i=P_i/d$, and $Q^2=Q/d$. Every word still has a strictly positive coefficient, for example from its product with the all-$Q$ word. Now put $T_i=P_i-Q$. Replacing each $P_i$ by $Q+T_i$ gives

$$
F_{\boldsymbol i}^2=\sum_{S\subseteq[n]}c_S
\bigotimes_{a\in S}T_{i_a}\ \bigotimes_{a\notin S}Q,
\qquad c_S>0,
$$

again in coordinate order, with coefficients independent of labels. To isolate a specified subset $S$, average this family over every label outside $S$ and apply identity-minus-label-average in every coordinate in $S$. Tightness gives $m^{-1}\sum_i T_i=0$, so this linear combination of family members kills every other subset and leaves exactly the displayed $S$ term with its nonzero coefficient $c_S$. Informational completeness says that the $T_i$ span the traceless Hermitian space; $Q$ spans its scalar complement. Tensor products of these real spaces span $\operatorname{Herm}(D)$, by the Hilbert–Schmidt pairing or an orthogonal Hermitian basis. Varying the remaining labels and $S$ therefore proves the asserted full span, including its identity component. This averaging argument proves actual spanning rather than merely counting the number of constraints.

The eigenvalues of $F_{\boldsymbol i}$ depend only on which of the $n$ factors lie on their frame line or its orthogonal complement. Hence $h=\operatorname{Tr}F_{\boldsymbol i}^2$ is positive and independent of the label. The scalar solution $C_0=I_D/h$ satisfies every row constraint. Since the $F_{\boldsymbol i}^2$ span the full Hermitian space, it is the unique Hermitian solution and in particular the unique positive solution. The construction in Theorem 21.4 is exactly this solution, by vectorizing $F_{\boldsymbol i}$; its $h$ is $h_n(\xi)$.

For every input matrix unit the channel is consequently fixed as

$$
\mathcal R(|\boldsymbol i\rangle\langle\boldsymbol j|)
=|\boldsymbol i\rangle\langle\boldsymbol j|\otimes
F_{\boldsymbol i} C_0 F_{\boldsymbol j}.
$$

This proves full-channel uniqueness, including all input coherences. To compute its exact Kraus rank, stack the vectorized Kraus columns: their coefficient map is the composition of $B_0$ with $u\mapsto(F_{\boldsymbol i}u)_{\boldsymbol i}$. This latter map is injective, either from the resolvent parametrization or from positive definiteness of each $F_{\boldsymbol i}$. The resulting Choi rank is therefore $\operatorname{rank}B_0=\operatorname{rank}C_0=D$. Any Kraus representation has at least its Choi rank in columns, while the explicit $D$-dimensional environment attains it. This also shows why allowing an arbitrary environment does not remove the rank lower bound. All equality constraints used above were necessary for the actual two-distance optimum, so no other channel can evade the conclusion through slack support tests.

The supplied continuation up through the centered transition had, according to the caller, an independent Pro review with no blockers. The final environment-rank argument was checked here directly through the strict compressed-resolvent eigenspace, the subset-averaging spanning proof and the full matrix-unit channel formula; no new external review is asserted. All conclusions in this appendix have the mathematical scope stated in their hypotheses. Earlier sources and the §20 literature retain their attribution, and external priority remains unclaimed.

## 追加锚（本行以下为增补区）
