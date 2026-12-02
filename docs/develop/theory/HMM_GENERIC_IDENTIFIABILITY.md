# Generic identifiability of rational hidden Markov families

> This volume uses the generic-v1 atomizer. Numbered claims and their source bytes are stable after publication. New results and corrections are appended after the anchor at the end of the volume.

## 1. Source and proof record

The decision problem is Problem 36 of Markel Zubia and Nils Jansen, *On the Computational Complexity of Hidden Markov Model Identification*, arXiv:2610.09104v1. We use Definitions 1–5, equation (15), Theorem 37 and Appendix H. Section 8 identifies generic-identification hardness as an open question in v1. These results concern the global rival quantifier in Problem 36. Problem 33 concerns local identifiability and lies outside the scope of this volume. [Source v1](https://arxiv.org/html/2610.09104v1#Thmtheorem36)

The publication combines two separately reviewed research manuscripts dated 2 December 2026. The transcript-reduction audit independently derived the result and required clarification of empty domains and of the equal-law pairs used for statistical risk. The archived full-classification proof incorporates those corrections. The separate connected-box audit verified the positive-minimum bound, the quadratic fiber calculation and the risk transfer. Its account of the sources records the access limitation for the original Koiran article. Dörfler et al. state the bit-model threshold result explicitly. The supplied oracle research contributed the auxiliary two-component construction as documented in the provenance record. The manuscript and audits are ordinary mathematical prose and the finite checks use exact arithmetic. [Full-classification audit](../hmm-generic-identifiability-20261202/full-complexity/audit.txt) · [Connected-box audit](../hmm-generic-identifiability-20261202/connected-box/audit.txt) · [Source checks and attribution](../hmm-generic-identifiability-20261202/connected-box/source-provenance.txt)

## 2. The decision predicate and encoding

An input gives a rational semialgebraic domain $\Theta\subseteq\mathbb R^K$ and explicit rational polynomial entry lists for the map $\phi(\theta)=(\pi(\theta),A(\theta),B(\theta))$ to labeled $d$-state HMMs on one finite alphabet $\Sigma$. The domain formula and parameter list are explicit, and rational coefficients and monomial exponents have binary encodings. Let $D_a=\operatorname{diag}(B_{1a},\ldots,B_{da})$. With the emit-then-transition convention, the probability of $a_1\cdots a_\ell$ is $\pi D_{a_1}A\cdots D_{a_\ell}A\mathbf1$. Write $\equiv$ for equality on every finite word, including the empty word. The bad set is

$$
\operatorname{Bad}_\phi=\{\theta\in\Theta:\exists\theta'\in\Theta,\ \phi(\theta')\equiv\phi(\theta),\ \phi(\theta')\ne\phi(\theta)\}.
$$

The inequality compares numerical triples entry by entry. Multiple parameters giving the same triple contribute no distinct rival. The dimension is semialgebraic dimension in the supplied parameter space, with $\dim\varnothing=-1$. The literal decision accepts exactly when $\dim\operatorname{Bad}_\phi<\dim\Theta$. Appendix H also accepts when $\Theta=\varnothing$. In the scalar variant the numerical inequality is replaced by inequality of the specified latent scalar. Write $\mathrm{coETR}$ for the class $\forall\mathbb R$, the complement of the polynomial-time many-one closure of ETR.

## 3. Full complexity classification

**Theorem 3.1 (Problem 36).** Under deterministic polynomial-time many-one reductions, Problem 36 for explicitly encoded rational polynomial HMM families on rational semialgebraic domains is complete for $P^{\mathrm{ETR}[O(\log n)]}$, deterministic polynomial time with $O(\log(n+2))$ adaptive calls to ETR on inputs of bit length $n$. This holds both for the literal strict dimension comparison, which rejects an empty domain, and for the Appendix H convention, which accepts it.

**Theorem 3.2 (Fixed binary affine reduction and two-state eigenvalue).** The completeness in Theorem 3.1 holds with two hidden states, a binary alphabet, uniform stationary initialization, strictly positive transitions and emissions, symmetric invertible transitions, and rational affine entry maps on explicitly supplied semialgebraic domains. On this same subclass and under the same two empty-domain conventions, generic identification of the nontrivial transition eigenvalue $\lambda=\operatorname{tr}(A)-1$ is complete for $P^{\mathrm{ETR}[O(\log n)]}$ under deterministic polynomial-time many-one reductions. In both hardness reductions all domains are nonempty.

### Dimension thresholds

For two models on the same alphabet take $R_a=\operatorname{diag}(D_aA,D'_aA')$, $r_0=(\pi,-\pi')$ and an all-ones column $e$ of the combined state dimension. Their word probabilities agree exactly when there are a square matrix $F$ of that dimension, a row $c$, and one square matrix $U_a$ per symbol satisfying

$$
r_0=cF,\qquad Fe=0,\qquad FR_a=U_aF\quad(a\in\Sigma).
$$

The rows of $F$ then span an invariant space containing $r_0$ and annihilating $e$. In the other direction use a basis of the span of the rows $r_0R_w$ over all words $w$, padded with zero rows. Use existential variables for the coefficients and all entry evaluations, including repeated-squaring gates for binary exponents. Membership of the parameter and rival in $\Theta$ and a disjunction of entry differences give an existential description of $\operatorname{Bad}_\phi$ of polynomial length, with just $\theta$ free. For two-state transitions use the difference of the traces in the scalar variant. A point of $\Theta$ that violates the required HMM conditions supplies an existential invalidity certificate, and the affine and prescribed-size restrictions can be checked on the lists.

Koiran's dimension result in its bit-model threshold form supplies a polynomial-size ETR sentence for $\dim S\ge r$ when $S$ is given by an existential formula. Apply it to the free-coordinate sets $\Theta$ and $\operatorname{Bad}_\phi$. Binary search each dimension in $\{-1,0,\ldots,K\}$, which uses $O(\log(n+2))$ total calls since $K$ is explicitly listed. Compare the dimensions and apply the chosen empty-domain convention. This is the threshold used in Zubia–Jansen Appendix H. Dörfler et al. state it in Lemma 9 and Appendix D and mention binary search for the analogous dimension step in §6. [Koiran, Theorem 6](https://doi.org/10.1006/jcom.1999.0502) · [Dörfler et al.](https://arxiv.org/html/2407.12528v1#A4) · [Zubia–Jansen, Appendix H](https://arxiv.org/html/2610.09104v1#A8)

### Oracle transcripts and the affine HMM

Fix a deterministic oracle machine for a language in the class and polynomial time and $q=O(\log(n+2))$ query clocks sufficient for its actual execution. Simulate each of the $N=2^q$ padded binary answer words in lexicographic order with $0<1$. Pad unused slots by true queries, reject overrunning paths, and replace a malformed ETR query by a false one. For word $j$, take $W_j$ to be the realization set of only its yes queries, with disjoint witness variables. A conjunction with no queries lives on a one-point space. Pad the witness spaces to a common ambient dimension $K$ by forcing extra coordinates to zero.

The greatest index $j_*$ with nonempty $W_{j_*}$ is the actual padded answer word. The actual positive answers have witnesses. At the first differing position of any larger word the query is the same by determinism, the actual answer is no, and the simulated yes therefore makes its witness set empty. This uses the yes-witness asymmetry of lexicographic oracle optimization in the work of Krentel and Wagner. [Krentel](https://doi.org/10.1016/0022-0000(88)90039-6) · [Wagner](https://doi.org/10.1016/0304-3975(87)90049-1)

Set $M=K+1$. For $j=0,\ldots,N-1$, let $C_j$ be the cube in $\mathbb R^{M(N-1)}$ with its first $Mj$ coordinates free in $[0,1]$ and the rest zero. Include a component $(j,0,W_j,C_j)$ for every path and a component $(j,1,W_j,C_j)$ precisely for a rejecting path. This finite union has a polynomial-size explicit semialgebraic description. At a realized label the component dimension is $Mj+\dim W_j$, in $[Mj,Mj+K]$. These intervals are strictly ordered. The all-zero word has no yes requirements, so the domain is nonempty.

Use uniform initialization and give both hidden states Bernoulli emission probability $p_j=1/4+j/(4N)$ for symbol $1$. Put

$$
A_s=\begin{pmatrix}5/8+s/8&3/8-s/8\\3/8-s/8&5/8+s/8\end{pmatrix},
\qquad
\lambda_s=(1+s)/4.
$$

All entries are affine on the supplied coordinates. Both states have the same emission law, so all output words have the Bernoulli product law at $p_j$. The marginal separates labels. At a fixed label, equality of $s$ gives the same triple, and distinct $s$ gives distinct transitions and eigenvalues under the same observation law. Thus precisely the realized rejecting labels contribute bad points. The maximal dimension is attained at $j_*$, where the comparison is strict exactly when the simulated path accepts. The proof works for either bad set. The number of paths, their witness lists and the dimensions of the cubes are polynomially bounded. [Full classification proof](../hmm-generic-identifiability-20261202/full-complexity/proof.txt)

## 4. Fixed disconnected boxes

**Theorem 4.1 (Binary disconnected box).** On the prescribed nonempty domains $\{0,1\}\times[0,1]^k$ of dimension $k$ with $k$ growing, Problem 36 is $\mathrm{coETR}$-complete under deterministic polynomial-time many-one reductions, even with two hidden states, binary outputs, uniform stationary initialization, strictly positive transitions and emissions, symmetric invertible transitions, and rational polynomial entry maps of degree at most five. The lower bound also holds for generic identification of $\lambda_s=(1+s)/4$ with transition matrix $A_s$ as in §3, and on that fixed-transition subclass the eigenvalue decision is $\mathrm{coETR}$-complete.

**Theorem 4.2 (Auxiliary disconnected-box construction).** On the prescribed domains $\{0,1\}\times[0,1]\times[0,1]^k$, Problem 36 is $\mathrm{coETR}$-complete under deterministic polynomial-time many-one reductions even with two hidden states, a growing alphabet, uniform stationary initialization, strictly positive transitions and emissions, symmetric invertible transitions, and rational polynomial entry maps of degree at most six. The lower bound holds also for the same latent eigenvalue with transition matrix $A_s$. That fixed-transition eigenvalue decision is $\mathrm{coETR}$-complete.

### Residual sum and prescribed dimension

Reduce from the complement of ETR-INV. Its variables are in $[1/2,2]$ and the equations are $x_i=1$, $x_ix_j=1$, or $x_i+x_j=x_\ell$. Ensure at least one equation and as many coordinates as needed by padding. Substitute $x_i=(1+3u_i)/2$ and write $f_\ell(u)$ for the residual of equation $\ell$. If there are $r\ge1$ equations, set $h(u)=\sum_{\ell=1}^r f_\ell(u)^2/(16r)$ and $Z=h^{-1}(0)$ in the cube. The absolute residual bounds $1,3,7/2$ give $0\le h\le49/64$ and $\deg h\le4$. Feasibility is exactly $Z\ne\varnothing$. Malformed ETR-INV words can be mapped using a fixed well-formed infeasible system, as they lie in the complement. [Abrahamsen, Adamaszek and Miltzow, Definition 5 and Theorem 7](https://arxiv.org/pdf/1704.06969v4)

On $\{0,1\}\times[0,1]^k$ take $A_s$ from §3 with Bernoulli parameter $1/2+s h(u)/4$ in both hidden states. For $Z=\varnothing$ the two branches have disjoint emissions and the bad set is empty. For $Z\ne\varnothing$ the bad set is $\big(\{0\}\times[0,1]^k\big)\cup\big(\{1\}\times Z\big)$ of dimension $k$. Equality within a branch forces equality of the whole numerical model. In particular, an $s=1$ rival for an $s=0$ point must use a zero of $h$.

For the auxiliary construction with the extra $y$ coordinate, emit a probability vector encoded by $v=(y,s h(u),s h(u)u_1,\dots,s h(u)u_k)$ with $m=k+3$ symbols. The encoding takes $p_i=(1+v_i)/(2m)$ for $i<m$ and $p_m=1-\sum_{i<m}p_i$ in both rows. All entries are positive and $v$ is recovered affinely. The output laws agree exactly when $v$ agrees. The bad set is empty for $Z=\varnothing$, and otherwise consists of the whole $s=0$ branch together with $\{1\}\times[0,1]\times Z$. Matching across branches fixes $y$ and requires $h=0$ at $s=1$. This gives full dimension $k+1$. The degree bound follows from the terms $sh(u)u_i$. [Auxiliary construction and attribution](../hmm-generic-identifiability-20261202/connected-box/proof.txt)

Both prescribed dimensions are known from the input shape. In either case test $\dim\operatorname{Bad}_\phi\ge\dim\Theta$ by one threshold reduction to ETR. Replacing numerical difference by $s'\ne s$ gives the same assertion for the scalar variant. Each reduction preserves positivity and stochasticity, and all polynomial lists have polynomial bit length. If the restricted problems are defined as total languages, the complement test can include an existential certificate of failure of a pointwise restriction. Domain syntax, degree and size checks use the explicit lists. [Fixed binary proof](../hmm-generic-identifiability-20261202/full-complexity/proof.txt)

## 5. Injective connected boxes

**Theorem 5.1 (Injective connected unit box).** On a single prescribed unit box $[0,1]^D$ with growing $D$, Problem 36 is $\mathrm{coETR}$-complete under deterministic polynomial-time many-one reductions, even with two hidden states, uniform stationary initialization, strictly positive transitions and emissions, symmetric invertible transitions, and injective rational polynomial entry maps of degree at most five. The reduction uses an alphabet that grows with the input, has an affine inverse on the numerical model image, and has output fibers of size at most two. The same lower bound holds for generic identification of $\lambda_s$ with $A_s$ as in §3, and that fixed-transition eigenvalue decision is $\mathrm{coETR}$-complete.

### A polynomial-size strict feasibility test

Keep $h$ from §4 with $k\ge2$. Write $b(X)$ for the binary bit length of a positive integer $X$ and take

$$
B=\max(576r,6k),\quad
L=k8^k(4+b(B)+2k)+8+b(r),\quad
N=b(L).
$$

If the equations have no solution, $\min h\ge2^{-L}$. Indeed $P=256rh=\sum_\ell(4f_\ell)^2$ is an integer polynomial of degree at most four. Each $4f_\ell$ has coefficient $\ell^1$ norm at most $24$, so $P$ has coefficient height at most $576r$. The cube is a compact connected component of the closed set defined by its $2k$ linear inequalities. Jeronimo–Perrucci–Tsigaridas, Theorem 1, with even degree bound $4$, gives a positive minimum for $P$ of at least $(2^{4-k/2}B4^k)^{-k8^k}\ge 2^{-k8^k(4+b(B)+2k)}$. Divide by $256r$. The integer $L$ has polynomial bit length and the real bound $2^{-L}$ is used only in the proof. [Positive-minimum theorem](https://doi.org/10.1137/110857751)

Take $z\in[0,1]^N$, let $t_0=1/4$ and $t_i=z_i/4$, and write $w=(u,z)$. Set

$$
H(w)=h(u)+\sum_{i=1}^N(t_i-t_{i-1}^2)^2,\qquad T(w)=t_N^2/16.
$$

Feasibility implies $H<T$ somewhere, by taking a zero of $h$ and the exact chain $a_0=1/4$, $a_i=a_{i-1}^2$, $t_i=a_i$. Conversely $H<T$ implies $t_N>0$ and $|t_i-t_{i-1}^2|<t_N/4$ at every step. Squaring is $1/2$-Lipschitz on $[0,1/4]$. Iteration gives $|t_N-a_N|<t_N/2$, so $T<a_N^2/4=2^{-4\cdot2^N-2}<2^{-L}$. Then $h\le H<T$ contradicts the lower bound on infeasible inputs. Every entry uses coefficients of polynomial bit length, since the chain only uses local equations.

### Exact fibers and dimension

Use $\Theta=[0,1]^{1+k+N}$ on $(s,w)$, with $A_s$ as in §3. Let $m=k+N+2$. Feed $v=\big(w,(1+Q)/(N+2)\big)$ to the emission rule in §4, where $Q=sH-Ts(1-s)$. The chain residuals have absolute value at most $1/4$ and $T\le1/256$, which yields $-1\le Q\le1+N$ and $v\in[0,1]^{m-1}$. The degree is at most five and the map has an affine inverse on its image by reading $s$ from $A_s$ and $w$ from $v$. Output equality fixes $w$, then

$$
Q(s,w)-Q(s',w)=(s-s')\big[T(w)(s+s'-1)+H(w)\big].
$$

When $T=0$ we have $H>0$, since $H=0$ forces the exact chain ending in $a_N>0$. When $T>0$ the only possible distinct partner has $s'=c(w)-s$ with $c(w)=1-H(w)/T(w)$. The bad set is exactly
$\{(s,w):H(w)<T(w),\ 0\le s\le c(w),\ s\ne c(w)/2\}$.
Numerical and eigenvalue bad sets coincide because the transition determines $s$. If a solution exists, $H<T$ holds on a nonempty relative open set of the box, containing a point with $w$ interior even for a boundary root of $h$. At such a point the strict condition $0<s<c(w)/2$ gives an ambient open subset of the bad set. Infeasibility gives an empty bad set. The affine inverse preserves the dimension comparison on the numerical image. The emissions in this construction have identical rows.

The dimension threshold uses the known ambient dimension of the box. A two-point witness to noninjectivity can be added to the complement test for the total language. All other validation and reduction size bounds follow as in §§3–4. [Connected-box proof](../hmm-generic-identifiability-20261202/connected-box/proof.txt)

## 6. Transfer to latent correlation and exact risks

**Theorem 6.1 (Latent eigenvalue and equal-law risks).** Under stationary initialization of $A_s$, the hidden sign $Z_t\in\{-1,1\}$ has $\mathbb E[Z_tZ_{t+\ell}]=((1+s)/4)^\ell$ for every integer $\ell\ge0$. In the transcript reduction, any feasible rejecting label supplies an equal-output-law pair by taking one parameter from each copy of that label. In the binary disconnected-box reduction with feasible equations, take any $s=0$ point and an $s=1$ point at a zero of $h$. In the auxiliary disconnected-box reduction with feasible equations use a common $y$ and a zero of $h$ at $s=1$. In the connected-box reduction with feasible equations use $s=0,1$ at a common $w$ with $h=0$ and the exact squaring chain. For each such constructed instance and every sample size $n\ge1$, or the entire infinite output sequence, the minimax risk over the whole instance for estimating $\lambda_s$ from outputs under absolute loss is $1/8$. For the auxiliary disconnected-box and connected-box constructions with feasible equations the squared-loss minimax risk is $1/64$ for all these sample sizes and for the infinite sequence. Estimators may know the input family and use independent randomness. A prior with masses $\alpha,1-\alpha$ on such a pair has optimal absolute-loss Bayes risk $\min(\alpha,1-\alpha)/4$ for $0\le\alpha\le1$. The equal-weight prior on the pair is least favorable for absolute loss and also attains the squared-loss minimax risk in the auxiliary disconnected-box and connected-box constructions. For each fixed infeasible instance of these two reductions, both minimax risks tend to zero as $n\to\infty$, uniformly over its parameters, and the infinite observation experiment has zero risk. In the binary disconnected box, infeasibility gives zero risk from the infinite sequence, since the two branches have separable limiting frequencies. For a fixed positive lag $\ell$, the feasible-instance minimax risks in the auxiliary disconnected-box and connected-box constructions for estimating the hidden correlation are $\big((1/2)^\ell-(1/4)^\ell\big)/2$ and $\big((1/2)^\ell-(1/4)^\ell\big)^2/4$ for absolute and squared loss respectively.

### Proof of the transfer

For loss exponent $j$, the risk is $\inf_{\widehat\lambda}\sup_{\theta\in\Theta}\mathbb{E}_\theta|\widehat\lambda-\lambda(\theta)|^j$, with the estimator measurable in the available output sample and independent randomization. The centered hidden sign is an eigenfunction, giving $\mathbb E[Z_{t+1}\mid Z_t]=\lambda_sZ_t$ and $\mathbb E Z_t^2=1$. Iterating proves the correlation identity. For every positive lag the correlation is strictly increasing as a function of $\lambda_s$ on its range. The scalar multiplies an actual latent correlation in each statistical experiment.

The specified pairs have the same law on all finite cylinders, hence also on the whole output sigma-field. The transcript argument only needs a realized rejecting component, which can have dimension below the maximum even when the generic decision is affirmative. In the connected box $H=0$ gives $Q(0,w)=Q(1,w)=0$. For a common output-law pair the estimator has one distribution, say that of $V$, at the two endpoints $a=1/4$, $b=1/2$. Absolute risks average to at least $(b-a)/2$ by the triangle inequality. Squared risks average to $\mathbb E(V-(a+b)/2)^2+(b-a)^2/4$. Their maximum is at least their average and the constant midpoint $3/8$ attains both bounds over the entire family. For the two-point absolute-loss prior, multiplying the triangle inequality by $\min(\alpha,1-\alpha)$ gives the lower bound, attained by reporting the more probable endpoint. The equal-weight prior argument is the identical-distribution case of the two-point minimax method. For a fixed lag use endpoints $a^\ell,b^\ell$ and their midpoint.

In an infeasible prescribed-box instance, $\lambda$ is constant on every output probability vector $p$ fiber. The cube or disconnected box is compact, and the continuous $\lambda$ factors through $p$ as a uniformly continuous function on its compact image. Let $\omega(\delta)$ be the largest eigenvalue difference at sup-norm probability distance at most $\delta$. Then $\omega(\delta)\to0$ by compactness. Estimate by the $\lambda$ of a parameter with $p$ closest to the empirical frequencies in sup norm. The minimizer exists and fixed sample size gives finitely many frequency vectors, so arbitrary tie choices give a measurable estimator. For loss exponent $j\in\{1,2\}$ and $\epsilon>0$ its uniform risk is bounded by

$$
\omega(2\epsilon)^j+(1/4)^j\,\frac{m}{4n\epsilon^2}.
$$

This follows from the triangle inequality, the Bernoulli-coordinate variance bound and the union bound. Take $\epsilon=n^{-1/4}$. Infinite empirical frequencies recover the vector almost surely by the strong law. [Transcript transfer](../hmm-generic-identifiability-20261202/full-complexity/proof.txt) · [Box transfer](../hmm-generic-identifiability-20261202/connected-box/proof.txt)

## 7. Four-state dependent binary extension

**Proposition 7.1 (Dependent binary observations).** The transcript lower bound of Theorem 3.1 and the hardness direction for the largest nontrivial transition eigenvalue persist for a family with four hidden states, binary outputs, rational affine entry maps, uniform stationary initialization and strictly positive, symmetric invertible transitions. The covariance of the symbol-$1$ indicator at every integer lag $\ell\ge1$ is $(1/16)^2(1/8)^\ell$ at every parameter. A feasible rejecting transcript supplies an equal-law pair for this eigenvalue with endpoints $1/4,1/2$, yielding the exact absolute-loss minimax risk $1/8$ over the constructed instance at every sample size $n\ge1$ and on the infinite path.

### Proof of the product-chain extension

Use an independent stationary chain $T$ with diagonal entries $9/16$ and off-diagonal entries $7/16$. Its nontrivial eigenvalue is $1/8$. Give the four-state hidden process transition $T\otimes A_s$ and uniform initialization. With $X_t$ the sign of the $T$ coordinate, use emission probability $p_j+X_t/16$ for symbol $1$. All entries remain positive and affine, and the transition is symmetric invertible. Condition on the $T$ path to see that the law depends only on $p_j$ and the fixed $T$. The one-symbol marginal separates labels. The spectrum is $\{1,1/8,\lambda_s,\lambda_s/8\}$, so the largest nontrivial eigenvalue is $\lambda_s$ and the second hidden sign has the correlation in Theorem 6.1. At positive lags conditional independence of emissions and the covariance of $X_t$ give the displayed positive covariance. The dimension and pair-risk arguments therefore persist. The general numerical-triple upper bound still applies, while the trace-based scalar upper bound in Theorem 3.2 is a two-state statement. [Product-chain proof and audit](../hmm-generic-identifiability-20261202/full-complexity/audit.txt)

## 8. Attribution and exact replays

Trureturing issue #26566 already gives basic $\exists\mathbb R$ and $\mathrm{coETR}$ hardness via feasibility-controlled semialgebraic domain components. Here lexicographic transcript order is realized in maximal component dimensions, and the rejecting labels are realized in the observation-equivalence bad locus. The connected-box reduction instead encodes the ETR-INV instance inside an injective map on a single connected domain. The priority record is limited to the documented repository and literature searches. [Prior issue #26566](https://github.com/the-omega-institute/trureturing/issues/26566) · [Provenance and search record](../hmm-generic-identifiability-20261202/connected-box/source-provenance.txt)

The archive includes both complete proofs and both independent audits. From the repository root the following Python 3 commands use only the standard library. The first checks 138 oracle trees, dimension padding and the absolute-risk midpoint. The second checks oracle selection, exact rational connected-box fibers and the minimax endpoints. The universal claims follow from the mathematical proofs. [Transcript replay](../hmm-generic-identifiability-20261202/full-complexity/replay.py) · [Connected-box replay](../hmm-generic-identifiability-20261202/connected-box/replay.py)

~~~sh
python3 -B docs/develop/hmm-generic-identifiability-20261202/full-complexity/replay.py
python3 -B docs/develop/hmm-generic-identifiability-20261202/connected-box/replay.py
~~~

## 追加锚（本行以下为增补区）
