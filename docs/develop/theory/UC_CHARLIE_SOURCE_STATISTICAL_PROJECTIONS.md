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
