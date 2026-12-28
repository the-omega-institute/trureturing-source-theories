# Marginal-only noise: fixed-width fidelity and skew-prior teaching decisions

## 1. Scope and actual library interfaces

This is a finite decision experiment, motivated by the Institute's [intelligence roadmap](https://github.com/the-omega-institute/intelligence/issues/1) and the existing literal two-bit request/teaching studies [#106](https://github.com/the-omega-institute/intelligence/issues/106) (merged #107 at e22c91ac0392d6056b031757ac174241fec5a91b) and [#108](https://github.com/the-omega-institute/intelligence/issues/108) (merged #109 at edfa58edc8791e1bcfa93492a399c37b67a650e6). Those papers compare actual address accuracy in particular teaching menus and retain their precise thresholds. We instead quantify a generic finite one-packet request experiment and a decision-value bound; none of the results claims to settle those studies anew.

Actual library anchors at trureturing commit a5c03a5b389c7ca1496e4779b3c6476b0903698a: [FreeInformationValue](https://github.com/the-omega-institute/trureturing/blob/a5c03a5b389c7ca1496e4779b3c6476b0903698a/D5/S3/ConceptDynamics/DecisionValue/FreeInformationValue.lean) blob b760afb939c6f160724f9781854dac7ddd24bbae; [RobustMinimaxKernelBound](https://github.com/the-omega-institute/trureturing/blob/a5c03a5b389c7ca1496e4779b3c6476b0903698a/D5/S3/Observer/MeasureSeparation/RobustMinimaxKernelBound.lean) blob ce74c790c584fcfd92c62f183f7acf8c79186368. We use the ordinary reveal-and-garble argument of [Blackwell's experiment comparison](https://doi.org/10.1214/aoms/1177729032). The result is about exact mathematical fidelity and Bayes decision loss, not a deployed communication system. Formal proofs are scoped separately. No literature priority is asserted.

The mask is chosen before the experiment from a specified set of distributions, independently of the request, coding randomness and other private data. It is added coordinatewise in a finite group. We study a single fixed-width packet; no feedback or sequential adaptation within the packet. The encoder and decoder share their selected strategy, but random variables count as stated: a private stochastic encoder draws a codeword invisible to the decoder, shared randomness may select complete policies. The receiver cannot observe the realized mask. For binary skew-prior decisions the minority request has probability $\beta\in[0,1/2]$. Loss is the probability of an incorrect decision. The adversary knows the strategy but may not select its law conditional on a random seed.

## 2. Exact robust uniform fidelity for arbitrary finite group size

**Theorem 2.1 (width-independent uniform fidelity).** Let the request alphabet be a finite additive group of size $q\ge2$ (an abelian group suffices), and transmit a uniformly chosen request in $n\ge1$ group-valued coordinates. For coordinate $i$, prescribe the probability $p_i\in[0,1-1/q]$ that its additive noise is nonzero; impose no inter-coordinate independence. Write $p_*=\min_i p_i$. The best guaranteed uniform-prior correctness, even with shared coding randomness and arbitrary stochastic encoders and decoders, is exactly $1-p_*$. The best guaranteed worst-message correctness is the same.

Proof. Send the request on one coordinate with the smallest mismatch probability and read it directly. For the matching upper bound define $\alpha= q p_* /(q-1)$. With probability $\alpha$ take a uniformly random full group mask. With the remaining probability choose a product mask whose coordinate mismatch probability is $(p_i-p_*)/(1-\alpha)$, distributing each nonzero mass arbitrarily. These residual probabilities are nonnegative and at most $1-1/q$, since $p_i\le1-1/q$. Each coordinate then has mismatch exactly $p_i$. If $\alpha=1$ take the uniform mask alone. This one law is independent of every encoding strategy. On the uniform branch, for any input word the output is uniform on the group product; the request has its original prior even conditioned on all shared randomness. Revealing the branch can only help the decoder. Uniform-prior correctness is at most $(1-\alpha)+\alpha/q=1-p_*$. This upper bound on average correctness also bounds worst-message correctness, and the one-coordinate protocol attains it pointwise. At $q=2$ this is precisely the binary result, regardless of packet length. It does not imply width-independent Bayes correctness for biased priors.

## 3. Deterministic binary codebooks: exact adverse BSC

**Theorem 3.1.** Let two deterministic binary codewords differ in positions $S\ne\varnothing$. Choose $j\in S$ with minimum $p_j$ among the differing coordinates, and let $d$ be their XOR difference. There is an admissible mask law making the entire observation Blackwell-equivalent to one binary symmetric channel (BSC) of error $p_j$, for every prior and any decision loss depending only on the input. Furthermore the coordinate $j$ observation is exactly that BSC for every admissible law. Thus among distinct deterministic codebooks the optimal robust Bayes error for minority prior $\beta$ is $\min(\beta,p_*)$.

Proof. Translate the first codeword to zero. If $p_j<1/2$, let $Z$ be Bernoulli $p_j$, independently of a mask $V$ with $V_j=0$. For $i\in S\setminus\{j\}$ give $V_i$ mean $(p_i-p_j)/(1-2p_j)$, and for $i\notin S$ give it mean $p_i$; independent bits suffice. These parameters are valid by the choice of $j$. Set $N=V\oplus Zd$. It has all the required marginals, and the observation for bit $B$ is $V\oplus (B\oplus Z)d$. Its coordinate $j$ reads $B\oplus Z$ exactly; given that bit the rest is synthesized from the independent $V$. Therefore each experiment is a garbling of the other. If $p_j=1/2$, all differing coordinates have marginal $1/2$; take $Z$ fair and $V_i=0$ there, retaining the nondiffering marginals independently. The claim holds. If the codewords coincide, the output is uninformative. Reading the best coordinate attains the minimax error for arbitrary laws, and the adverse law above shows that all deterministic codebooks are bounded by the BSC risk. This adverse law may depend on $d$, so it cannot be applied independently to every branch of a hidden randomized codebook.

## 4. Exact skew-prior minimax and the sharp depolarizing criterion

Now assume binary coordinates have equal mismatch $p\in[0,1/2]$. Define a common law $D$: with probability $1-2p$ use the zero mask; with probability $2p$ use the uniform binary mask. Thus its per-word probability at zero is $1-2p+2p/2^n$, and every nonzero word has probability $2p/2^n$. For distinct deterministic codewords the Bayes minimum error under this law is

$$
L_n(\beta,p)=\min\left(\beta,\;p\left[2\beta+\frac{1-2\beta}{2^{n-1}}\right]\right).
$$

Indeed, for $\beta<1/2$, every received word other than the minority codeword favors the majority under $D$. At the minority codeword, choose the minority iff its likelihood weighted by $\beta$ exceeds the majority likelihood weighted by $1-\beta$; comparing these contributions yields exactly the displayed minimum. This bound applies to any randomized code, by revealing the seed and its deterministic component. Write $R_n^{\mathrm{priv}}$ and $R_n^{\mathrm{shared}}$ for minimax error with private and shared randomness; both are at least $L_n$.

**Theorem 4.1 (sharp closed regime).** Suppose $n\ge2$, $0<p<1/2$, $0<\beta<1/2$ and $L_n<\beta$. The universal lower bound $L_n$ is attained, by a private stochastic encoder and deterministic decoder, if and only if

$$
\beta\le\frac{1}{2+(n-2)2^{n-1}}.
$$

If this inequality fails, even optimal shared randomized coding has strictly larger minimax error. If $L_n=\beta$, constant majority guessing attains it for all widths; if $\beta=1/2$, Theorem 2.1 gives exact $p$; zero mismatch and unit-width cases are also covered directly. The endpoints $p=0,p=1/2$ require no interior-polytope argument and have errors zero and $\beta$ respectively.

Proof of sufficiency. Send the minority as zero and use the fixed decoder that chooses minority iff the received word is zero. For the majority privately draw a nonzero word $d$ with mass

$$
a(d)=\frac{\sum_{i:d_i=1}c_i-\beta}{1-\beta},
\quad c_i\ge\beta,
\quad\sum_i c_i=2\beta+\frac{1-2\beta}{2^{n-1}}.
$$

Nonnegativity is immediate; summing over all nonzero words, each coordinate occurs $2^{n-1}$ times, so the masses sum to one. Such $c_i$ exist precisely when the displayed threshold holds. On a fixed noise word $d=0$ this protocol makes no error. On each nonzero mask $d$ it makes error $\beta+(1-\beta)a(d)=\sum_{i:d_i=1}c_i$. Taking expectation under any joint mask law with the prescribed marginals gives exactly $p\sum_i c_i=L_n$, without using independence or a shared seed. This proves sharpness in the specified regime.

Necessity. At $D$ each mask has strictly positive probability. The likelihood gap is strict on every received word under the hypotheses, so every deterministic coding/decoder component that attains $L_n$ under $D$ has distinct codewords and the unique Bayes decoder “minority only at its own codeword.” Any optimizing shared randomized protocol must consist of such components after all its seeds are revealed; otherwise its average error at $D$ exceeds the lower bound. Translate each minority codeword to zero using the additive invariance, leaving a distribution $a(d)$ over nonzero majority differences. Conditional error at each mask is then the same linear expression as above. The set of admissible mask laws is the intersection of the simplex with fixed coordinate-bit mean hyperplanes. Since $D$ is strictly positive on every word, it lies in the relative interior of this polytope. An affine function maximized there is constant on the polytope, so its coefficient vector is in the span of the constant function and the coordinate indicators (orthogonality to every feasible zero-sum zero-marginal perturbation). The error coefficient is zero at zero, hence has the form $\sum_i c_i d_i$. For each singleton mask it is at least $\beta$, so $c_i\ge\beta$. Normalizing the masses forces the stated sum condition. Existence requires $n\beta\le2\beta+(1-2\beta)/2^{n-1}$, equivalent to the threshold. A finite mixed strategy simplex is compact and the worst-case risk is continuous; if the criterion fails and $L_n<\beta$, equality is unattainable and the gap is strict.

**Corollary 4.2 (two-coordinate exact decision advantage).** At width two, the threshold is $1/2$, so for every equal $p$ and prior $\beta$,

$$
R_2^{\mathrm{priv}}=R_2^{\mathrm{shared}}=\min(\beta,p(\beta+1/2)).
$$

For example at $p=\beta=1/8$ the error is $5/64$ instead of the deterministic optimum $1/8$, giving correctness $59/64$ vs $7/8$. At $p=1/8,\beta=1/10$ it is $3/40$ instead of $1/10$. Private stochastic encoding suffices, so this example demonstrates real decision improvement over deterministic coding, not a private/shared separation. When $\beta=1/2$ it is the ordinary fidelity theorem and has no gain over reading one bit.

## 5. Exact polynomial finite optimization outside the closed regime

**Theorem 5.1 (exchangeable minimax LP).** For equal $p$ and arbitrary finite $n$, the optimal *shared-randomized* minimax Bayes error has an exact linear program of size $O(n^3)$. Put $w_l$ for the adversarial distribution of mask Hamming weight, with $w_l\ge0$, $\sum_l w_l=1$, $\sum_l l w_l=np$. Let $q_l=w_l/\binom nl$ be the per-word mass. For a codeword difference of Hamming weight $k$ the minimum Bayes error is

$$
R_k(w)=\sum_{j=0}^{k}\sum_{l=0}^{n-k}\binom kj\binom{n-k}l
\min\{(1-\beta)q_{j+l},\ \beta q_{k-j+l}\}.
$$

Then $R_n^{\mathrm{shared}}=\max_w\min_{1\le k\le n} R_k(w)$. For each $k,j,l$ introduce $u_{k,j,l}$ constrained nonnegative and at most each of the two indicated terms, and constrain $r$ to be at most each corresponding weighted sum of $u$. Maximize $r$.

Proof. The finite strategy space of deterministic codeword pairs and decoders, mixed by common randomness, and the compact convex marginal polytope satisfy finite-dimensional minimax. The minimized risk at a fixed noise law is concave in that law, and invariant under coordinate permutations. Averaging any adversarial law over permutations therefore cannot decrease its minimized risk. Equivariance gives exchangeable per-word masses by Hamming weight. By XOR translation set the majority codeword to zero; for difference $d$ of weight $k$, group received words by $j$ ones in the support of $d$ and $l$ elsewhere. For each received word the two likelihood-weighted error contributions are exactly the terms inside the minimum. A coincident codebook yields $\beta$ and is redundant since every Bayes risk is at most $\beta$. Finally each $u$ may be set equal to the indicated minimum, so the LP is exact. There are $\sum_{k=1}^n(k+1)(n-k+1)=O(n^3)$ terms. This is not a proof that private randomization equals shared randomization outside the proven closed regime.

**Theorem 5.2 (exact four-coordinate separation from the lower bound).** At $n=4$, $p=\beta=1/8$, the exact shared minimax Bayes error is $23/448$, strictly above the depolarizing lower bound $11/256$ and strictly below the deterministic $1/8$.

Here is an exact two-sided certificate. For the adversarial law take per-word masses indexed by weights zero through four:

$$
(q_0,q_1,q_2,q_3,q_4)=(73/112,1/16,1/112,1/112,1/112).
$$

They satisfy total mass one and mean weight $4p=1/2$. The five grouped Bayes errors for separation weights zero through four are $(1/8,11/112,23/448,23/448,23/448)$, giving the desired lower bound. For a shared protocol, majority word zero, minority word $d$, select its weight $k=2,3,4$ with probabilities $(27/49,47/147,19/147)$ and choose its support uniformly. At a received word let $j$ be its weight on this support and $l$ off it. Choose minority for $k=2$ iff $(j,l)=(2,0)$; for $k=3$ at $(3,0)$ certainly and at $(3,1)$ with probability $29/47$; for $k=4$ iff $j\ge3$. All other decisions are majority. For every literal mask $s$ the expected conditional error is exactly $(23/224)|s|$ by finite support enumeration. Therefore every admissible noise law gives $(23/224)\,4p=23/448$. The accompanying replay checks all 16 mask coefficients and the five Bayes values using exact fractions. The two sides certify optimality without trusting a numerical solver. The four-coordinate private optimum is not claimed here.

## 6. Exact limiting skew-prior risk

**Theorem 6.1.** For any fixed equal $p\in[0,1/2]$ and prior $\beta\in[0,1/2]$, both private and shared minimax Bayes errors converge to $2\beta p$ as width grows. In contrast to the deterministic optimum $\min(\beta,p)$, this can be a substantial improvement when the prior is skewed; for uniform requests it is just $p$.

Proof. The universal depolarizing law yields the lower bound $L_n\to2\beta p$. For an upper bound use a private encoder: minority word zero; majority word uniform on the binary cube, independent of every noise law. Declare minority if the received Hamming weight is at most $t_n=\lfloor n/2-n^{3/4}\rfloor$ for sufficiently large $n$. Under the minority input the probability of a missed decision is at most $np/(t_n+1)$, by Markov's inequality, without independence. Under the majority input the received word is exactly uniform after any independent additive mask. Its false-positive probability is the lower tail of a fair Binomial $(n,1/2)$, bounded by $\exp(-2\sqrt n)$ using Hoeffding. Hence

$$
R_n^{\mathrm{priv}}\le \beta\frac{np}{t_n+1}+(1-\beta)e^{-2\sqrt n}
\longrightarrow 2\beta p.
$$

The shared optimum is no worse and the same lower bound applies. This theorem identifies which objective benefits from arbitrary-width randomized request design: biased-prior decisions may improve without contradicting the uniform fidelity limit.

## 7. End-to-end information-value envelope

For a one-step teaching menu of the type in #106/#108, use the uniform-mask mixture of Theorem 2.1. Let $V_{\rm clean}$ be best expected downstream utility with a clean request, allowing the same menus and observation/communication budgets. Let $V_{\rm fixed}$ be best utility of a lesson selected without receiver-private request information, allowing exactly the same public context and sender-side information as the original experiment. This comparison assumes the receiver may observe the intended lesson identity in both value benchmarks if it is revealed in the proof, and no mode revelation changes available actions, costs, or state outside the described observation. Then the marginal-only worst-case guaranteed utility is at most

$$
(1-\alpha)V_{\rm clean}+\alpha V_{\rm fixed}.
$$

Indeed revealing the mode cannot hurt; on the residual branch a clean-request experiment can simulate its known residual noise. On the uniform branch, the observed codeword is independent of the receiver's private request and history conditional on the legal context/shared randomness. Reveal the actual selected lesson; conditional on its selection the experiment has precisely the fixed-lesson information available in the corresponding strengthened baseline. Its utility is at most that baseline after averaging. This comparison is an upper envelope, not generally a tight result, and does not replace the precise literal address-accuracy thresholds in #106/#108. If a sender already has extra state information or revealing the lesson changes the budget, the fixed baseline has to include those facts.

## 8. Evidence and limitations

The proofs and exact finite certificates concern a fixed single additive lesson-request experiment. Standard finite minimax and experiment comparison are credited; no worldwide priority claim. Native evidence, if delivered, is tracked against its actual Lean declarations and frozen ledger. The exact mathematical scopes above do not entail performance for real-trained models, arbitrary unknown conditional noise, sequential requests, or arbitrary decision tasks at a constrained teaching budget.

Independent proof review checked the full deterministic BSC construction, strict interior necessity, closed two-coordinate solution, polynomial LP, literal four-coordinate certificate, and asymptotic bound. Exact independent BigInt controls: 1,467 two-coordinate prior/marginal panels, 93,888 deterministic strategies, 122,368 endpoint crossings; 1,800 wide sharp-regime law panels with 75,600 encoder weights and 73,800 shifted Bayes values; 500 heterogeneous-width laws and 5,700 overlap checks; 548 exchangeable panels through width 9 with 2,697 pair weights and 39,114 grouped terms checked against literal MAP. The independent four-coordinate calculation confirmed all 16 fixed-mask error coefficients and five Bayes risks. These are rigorous finite corroborations, not a claim that the written LP, threshold, or asymptotic proof has been compiled in Lean.

## Further append-only developments

## 9. Private versus shared randomness: a strict finite-width separation

This closes the specific question left open after Theorem 5.2: whether a private stochastic encoder and independently randomized decoder can attain the shared four-coordinate optimum. The negative answer below includes a positive rational separation, not just the failure of an example protocol. The model, loss, and mask marginal constraints are unchanged. The public result in [source #1427](https://github.com/the-omega-institute/trureturing-source-theories/pull/1427) gave the common-coin optimum; the native uniform-fidelity and finite teaching envelope supplier is [AdditiveMarginalFidelity](https://github.com/the-omega-institute/trureturing/blob/2267af177a939fb774776d9d1fcd1ada95055320/D5/S3/Observer/MeasureSeparation/AdditiveMarginalFidelity.lean), blob `232162bafcf7f5b5d63fa1ffa67a88ce947398d6`. This section is a written finite decision theorem, not a claim that this particular nonconvex private optimization was compiled by that earlier Lean module. More broadly, shared/private coding distinctions are studied in the channel-state minimax literature, e.g. [Shannon meets von Neumann](https://ieeexplore.ieee.org/document/8984275); the precise marginal-only fixed-width, biased-prior claim here is different. No priority claim is made.

**Theorem 9.1.** At $n=4$ and $p=\beta=1/8$, the shared minimax error equals $r=23/448$ but every private stochastic encoder and independently randomized decoder has worst-case error strictly greater than $r+10^{-26}$. In particular, the two minimax values are strictly different, although Section 6 shows the gap vanishes in the limit of growing width at fixed prior and marginal. This proof gives a conservative lower bound on the finite gap, not the exact private optimum.

Write $G=\mathbb F_2^4$, $e_i$ for the coordinate unit words, $Q(s)=(73,7,1,1,1)_{|s|}/112$, and $\mathcal P$ for the simplex slice with every bit mean $1/8$. The law $Q$ is strictly positive and lies in $\mathcal P$. The private encoder has majority and minority mass functions $x,y$ on $G$; the decoder declares minority with probability $t(z)\in[0,1]$ on input $z$. Its conditional error at the literal mask $s$ is

$$E(s)=\tfrac78\sum_a x(a)t(a+s)+\tfrac18\sum_b y(b)(1-t(b+s)).$$

Theorem 5.2 supplies the exact shared strategy of risk $r$, and the minimum Bayes errors under $Q$ for deterministic codeword distances $0,1,2,3,4$ are $1/8,11/112,r,r,r$. One can obtain these values directly by summing the pointwise minimum of $7Q(z+a)/8$ and $Q(z+b)/8$ over $z$. Consequently every codeword pair and every decoder has error at least $r$ under $Q$. For a pair attaining $r$ its distance is at least two, and every strict Bayes decision is mandatory: at $z=b$, $t(z)=1$; at $z=a$, $t(z)=0$; outside $z=b$ a positive minority decision is allowed only if $|z+b|=1$ and $|z+a|\ge2$. In that latter case both likelihood contributions equal $7/896$ and either decision may be used. All strict pointwise likelihood gaps are integer multiples of $1/896$.

**Lemma 9.2 (rigidity of exact Bayes-compatible private strategies).** Suppose the error under $Q$ is exactly $r$. Then for all $a\in A=\operatorname{supp}x$, $b\in B=\operatorname{supp}y$ each pair must attain its Bayes minimum $r$ with the same $t$. In particular $A$ is at distance at least two from $B$, and $B$ has size at most two. Indeed $t(b)=1$ for every $b\in B$, so for each different $b,b'\in B$ the Bayes rule for the pair $(a,b)$ permits $t(b')>0$ only at distance one from $b$. A binary cube has no triangle of distance-one pairs. If $B=\{0,e_1\}$ after translation and coordinate permutation, the intersection of the two closed distance-one neighborhoods is precisely $B$, so $t$ is its indicator. If $B=\{0\}$ after translation, $t(0)=1$, $t(e_i)=u_i\in[0,1]$, and $t$ vanishes at all other points. No symmetry of $x$ or of the decoder is assumed.

**Lemma 9.3 (uniform strict robust gap for exact Bayes compatibility).** Every private strategy satisfying Lemma 9.2 has worst-case error strictly greater than $r+1/2000000$.

Suppose otherwise, and set $\varepsilon=448/2000000<1/4000$. For each $s$ of weight $k\ge2$ let

$$v_s=\delta_s-\sum_{i:s_i=1}\delta_{e_i}+(k-1)\delta_0.$$

This signed vector has zero total mass and zero bit means, and both $Q\pm v_s/448$ belong to $\mathcal P$: the nonzero coefficients have magnitude at most three and the smallest $Q$ atom is $1/112$. Because both perturbed laws have risk at most $r+1/2000000$ while $E(Q)=r$, one gets

$$\left|E(s)-\sum_{i:s_i=1} E(e_i)\right|\le\varepsilon.$$

Here $E(0)=0$, since each noiseless codeword has the correct mandatory decision. The bound holds also at weights zero and one with zero error. Write $c_i=E(e_i)$ and take expectation under $Q$ to obtain $|r-(\sum_i c_i)/8|\le\varepsilon$.

If $B$ has two points, translate and permute to $\{0,e_1\}$. The decoder is its indicator; shifting by $e_1$ preserves it and the majority's support is at distance at least two. Thus $c_1=0$, and $c_i=1/8$ for the other three singleton masks: they move every minority word out of $B$ and cannot move a majority word into $B$. But $r-3/64=1/224>\varepsilon$, contradiction.

If $B=\{0\}$, the majority mass $x$ vanishes at $0$ and every singleton. No singleton mask can move a majority word to an accepted decoder point: a move to $0$ would require a singleton majority, while a move to $e_j$ with $u_j>0$ would require a majority word at distance one from $e_j$, prohibited by Bayes compatibility. Therefore $c_i=(1-u_i)/8$. Put $U=\sum_i u_i$. For clarity, this conclusion also follows directly by averaging over uniformly chosen masks: the uniform mean of $E$ is $1/8+(3/4)(1+U)/16$, because translations permute the cube, while its discrepancy from $(\sum_i c_i)/2$ is at most $\varepsilon$. Together with the expectation inequality under $Q$, this shows $|U-5/7|\le(320/3)\varepsilon$, whence $U<3/4$ since $\varepsilon<1/4000$.

Define $Tf(s)=f(s)+\sum_i u_i f(s+e_i)$. Its inverse exists with supremum-norm bound $1/(1-U)<4$: $\|Tf\|_\infty\ge(1-U)\|f\|_\infty$ by evaluating at a maximum of $|f|$; injectivity implies surjectivity in this finite vector space. The operator preserves the five-dimensional affine space $\mathcal A=\operatorname{span}\{1,s_1,s_2,s_3,s_4\}$, and injectivity implies that its restriction is onto that space. Convolution with $t$ equals $T$, so the exact conditional-risk expression gives

$$T(x-\delta_0/7)=\tfrac87(E-1/8).$$

Let $z\in\mathcal A$ be the inverse image of $(8/7)(\sum_i c_i s_i-1/8)$. The robust perturbation bound and inverse estimate imply $\|x-\delta_0/7-z\|_\infty<5\varepsilon$. Define the unique affine function $z_*(s)=(|s|-1)/7$ with value $-1/7$ at zero and zero at each singleton. Since $x$ vanishes on those five points, $|(z-z_*)(0)|<5\varepsilon$ and $|(z-z_*)(e_i)|<5\varepsilon$. For any $s$ of weight $k$, affine interpolation gives $|z(s)-z_*(s)|\le (k+|1-k|)5\varepsilon\le35\varepsilon$. Consequently $\|x-\delta_0/7-z_*\|_\infty<40\varepsilon$. The sum of the function $\delta_0/7+z_*$ over the cube is $1/7+(32-16)/7=17/7$, whereas $x$ sums to one. Their total mass difference $10/7$ is less than $16\cdot40\varepsilon<640/4000$, impossible. This proves the lemma. In the exact affine case this calculation is equivalent to the nonvanishing Walsh multiplier $1+U-2\sum_{i\in J}u_i>0$ on every cube character.

**Lemma 9.4 (rounding almost Bayes-compatible strategies).** Suppose a private strategy has error at most $r+10^{-26}$ under $Q$. Delete from each encoder mass function all points of mass less than $\eta=10^{-8}$ and renormalize. The removed mass is at most $16\eta$ in each encoder, and there is at least one surviving point in each. Every surviving pair has distance at least two: the minimum Bayes gap at distances zero and one is $21/448$, in particular greater than $1/896$, so if such a pair survives it contributes at least $\eta^2/896>10^{-26}$ to the original expected excess over $r$. For every surviving pair, at every strict Bayes decision the decoder is within $\alpha=896\cdot10^{-26}/\eta^2=896\cdot10^{-10}$ of the mandatory value (zero or one). Otherwise that point/pair alone contributes more than $10^{-26}$ to the same nonnegative excess. Opposite mandatory values at one output are impossible, since $2\alpha<1$. Round the decoder at all mandatory outputs to their required values, leaving the other coordinates unchanged. The resulting strategy attains exactly $r$ at $Q$, since all surviving pairs have distance at least two and all strict decisions now agree, with ties immaterial. For any mask, changing the two encoder distributions costs at most their sum of total variation distances $32\eta$, and changing the decoder costs at most $\alpha$. Thus if the original worst-case risk is at most $r+10^{-26}$, the new risk is at most

$$r+10^{-26}+32\eta+\alpha< r+1/2000000,$$

contradicting Lemma 9.3. This gives Theorem 9.1 with an explicit rational margin. It also shows why equality of privately randomized and common-coin strategies cannot be established by convextifying private encoder/decoder policies independently: the common optimal strategy jointly randomizes both decisions, and the exact Bayes-face constraints make this correlation necessary for this example.

Independent nonauthor review checked the exact Bayes-face classification, both minority-support cases, affine perturbation, strict-dominance inverse, approximate-affine mass contradiction, and the finite trimming/rounding with every rational constant. The stronger uniform averaging estimate was checked independently. The exact replay uses 22,632 pointwise and affine checks, enumerates all 48 allowable binary support cliques, and independently recomputes all 16 shared mask coefficients; all pass.
