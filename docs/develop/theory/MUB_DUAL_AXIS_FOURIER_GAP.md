# Dual-axis obstruction and a quantitative angular exclusion for dimension-six Fourier comparison charts

This is a linked continuation of the normalized mixed-common-root slope-one Fourier comparison investigated in [the preceding coordinate-axis study](https://github.com/the-omega-institute/trureturing/pull/47277#issuecomment-8092908885). It addresses unequal incident offsets and establishes a positive-width exclusion, not merely an isolated direction. The argument concerns the literal quaternionic comparison model of the dimension-six MUB problem. It does not settle unrestricted dimension-six MUB existence.

Author contribution: Alexa, MUB research line, 27 December 2026. Mathematical argument and exact arithmetic checks; native formalization and frozen coverage remain outstanding.

## 1. Setup and exact assertion

Use the normalized physical Incident model from [KramersAffineYObstruction.lean](https://github.com/the-omega-institute/trureturing/blob/306dd86e0b881625c52b583fc6afe581bdde4c8d/D5/S3/Quantum/FourierCircuit/KramersAffineYObstruction.lean), with its existing row norm, mean, mode, flatPair and literal relative definitions. The existing native mean-covariance identity is used only under its stated hypotheses; the preceding physical frame-to-chart normalization is recorded in [the Fourier gauge derivation](https://github.com/the-omega-institute/trureturing/pull/47277#issuecomment-8090214672). Earlier [equal-offset componentwise equality](https://github.com/the-omega-institute/trureturing/pull/47277#issuecomment-8090895268) and [affine-mean obstruction](https://github.com/the-omega-institute/trureturing/pull/47277#issuecomment-8092669214) retain their scopes.

**Theorem 1 (Dual-coordinate-axis comparison obstruction).** Let two normalized Incident triples have rows $U_i=(x_i,-t,s,y_i)$ and $V_i=(z_i,-v,u,w_i)$, squared quaternionic norm six, and both physical complex components Fourier-flat of mass one. Suppose both incident complex means are nonzero and each lies on a coordinate axis. Then the literal relative rows $\overline U_i V_i$ cannot have both physical complex components Fourier-flat of mass six. The statement places no equal-offset restriction on the Incident model. It has no frame-to-chart rank or distinctness assumption inside that model.

**Theorem 2 (Quantitative angular obstruction).** Under the same model assumptions on rows and relative comparison, let the two nonzero incident mean pairs be $(a,b)$ and $(c,e)$. If
$$
1000\min(|a|,|b|)\le\max(|a|,|b|),\qquad
1000\min(|c|,|e|)\le\max(|c|,|e|),
$$
then the relative rows cannot be Fourier-flat of mass six on both physical components. There is no lower bound on mean magnitude and the offsets may differ. No sharpness assertion is made for the width.

## 2. Sign normalization and the axis model

Take scaled physical incident quaternion rows U_i=(x_i,-t,s,y_i), V_i=(z_i,-v,u,w_i), each row norm squared 6 and actual normalized Fourier squared magnitudes 1 of each complex physical component. Means x,y form corresponding mixed incident complex mean xbar+i ybar; analogously zbar+i wbar. When the mean is purely imaginary we rotate the incident rows by right multiplication by -K: (x,-t,s,y)*(-K)=(y,-s,-t,-x), changing normalized row parameters to x'=y, y'=-x,s'=-t,t'=s. Its physical complex components are exactly -i beta,-i alpha, so separate Fourier flatness and pairwise distinct Born profiles persist. W=star U V transforms by corresponding left/right unit factors ±K; these act on two physical complex components by swaps, fixed phases and/or conjugation, hence preserve their Fourier magnitudes (the two nonzero frequencies exchange under conjugation). Relative product, offsets and projective normal ranks are preserved under these actual label changes, as in previous axis-to-diagonal reduction. Thus both incident means can be normalized to real (not assumed positive). Multiplying all rows of either incident by -1 independently preserves actual Fourier flatness, and W changes only by sign. Normalize s=u=1 since mean gates give s²=1,u²=1. This leaves signed real means a=mean x,c=mean z and all sign branches retained. The nonzero-mean assumption ensures a,c are nonzero. The normalized incident offsets are (2-a²)/6 and (2-c²)/6. No complementary covariance radical is divided by in this proof.

Let p=mode x, q=mode y, r=mode z, l=mode w in the native normalized Fourier convention; each has norm 1. Set C=Re(bar p q), E=Re(bar r l). Native actual_mean_covariance with imaginary mean zero gives a²=C² and c²=E², so C,E nonzero and mu=a/C,nu=c/E each ±1. The literal row-norm harmonic (existing native private incident_harmonic, obtained by Fourier of the constant x_i²+y_i²) is 2a p + overline(p²+q²)=0. Since p²+q²=2C p q, we have q=-mu bar p², C=-mu Re(p³), and a=-Re(p³) independently of mu. Similarly l=-nu bar r² and c=-Re(r³). Actual physical mean gates t²=1-a², v²=1-c² and unit p,r imply t=eta Im(p³), v=delta Im(r³), with eta,delta each ±1; if a radical is zero this still covers both. All sixteen choices (mu,nu,eta,delta) are retained after s=u=1.


## 3. Exact Laurent model of literal relative W; six necessary gates
Work in Gaussian integer Laurent ring Z[i][p±1,r±1]. Conjugation sends i→-i, p→p^-1, r→r^-1; actual unit p,r evaluations make this literal complex conjugation. Three real Fourier profiles encoded as triples (mean, positive mode, negative mode), with negative mode conjugate of positive. Multiply every incident quaternion row by 2 to clear halves. With coefficients doubled, U's four real coordinate profiles are:
 X = (−p³−p^-3, 2p, 2p^-1),
 T = (i eta (p³−p^-3), 0,0) [this is twice actual **negative** t],
 S = (2,0,0),
 Y = (0,−2mu p^-2,−2mu p²).
 V profiles Z,Vt,Vs,W analogous r,nu,delta. In any cyclic length three Fourier convention, componentwise product corresponds to cyclic convolution (AB)_k=Σ_{j=0}² A_j B_{k-j mod3}. Hence literal quaternion star(U)*V, now multiplied by 4 relative to native scale, has Fourier triples
 A=XZ+T Vt+S Vs+Y W,
 B=X Vt−T Z−S W+Y Vs,
 D=X Vs−S Z+T W−Y Vt,
 F=X W−T Vs+S Vt−Y Z.
Here A,B,D,F are re/imI/imJ/imK respectively. These are ordinary quaternion multiplication signs, not a choice of relative chart W independent of incidents. All products cyclic convolution; plus/minus componentwise.
Physical complex alpha=A+iB, beta=D+iF must each have all three normalized squared Fourier magnitudes 96 (=6×4²). For a,b real sequence Fourier triples, this is equivalent to three necessary real/algebraic equations
 g_mean=a0*bar a0+b0*bar b0−96=0;
 g_area=a1*bar b1−bar a1*b1=0 (equal nonzero conjugate Fourier magnitudes);
 g_amp=a1*bar a1+b1*bar b1−96=0 (average of those equal magnitudes).
Use six rows ordered [mean(A,B),mean(D,F),area(A,B),area(D,F),amp(A,B),amp(D,F)]. These are exact Laurent polynomials, obtained via finite sums. No positivity or approximation introduced.


## 4. Characteristic-zero rank plus conic constraints
Full exact Gaussian Laurent expansion proves every monomial p^a r^b of these six polynomials has |a|≤5 and a+b∈{−6,0,6} for every sign combination. Put h=p/r, j=r⁶. Then p^a r^b=h^a j^{(a+b)/6}; multiply each row by h⁵ to obtain polynomial coefficients in h. Write matrix M(h), six rows × 3 columns, whose columns collect the j^-1,1,j coefficients. Actual nonzero h,j satisfy M(h)·(j^-1,1,j)^T=0. Thus all 20 three-row determinants vanish. Moreover for any two rows A,B, the algebraic (not Hermitian) cross product C=A×B is zero when dependent; when independent, C spans their one-dimensional common kernel and therefore is proportional to (j^-1,1,j). In both cases C0 C2−C1²=0. All 15 two-row conic polynomials consequently vanish. Using both rank and conic is essential; determinants alone leave additional branches.

The following exact arithmetic procedure computes these Gaussian integer polynomials; no modular approximation enters the proof. It takes primitive pseudo-remainder Euclidean gcd over Q(i): coefficients are exact Gaussian integers; each pseudo-remainder step multiplies dividend by divisor's nonzero lead coefficient and cancels top term, then divides by exact Gaussian content, preserving roots and gcd over Q(i). Gaussian content computed by Euclidean nearest lattice division, with exact quotient asserted. After primitive normalization by first nonzero coefficient, the gcd of all nonzero determinants and conic polynomials is exactly:
* mu=nu, eta=delta: h⁶(1−h)^4;
* mu=nu, eta=−delta: h⁷(1−h)^2(1−i mu eta h)^2;
* mu=−nu, eta=delta: h⁶(1+h)^2;
* mu=−nu, eta=−delta: h⁷.
All four classes each four sign cases, checked by exact coefficient arithmetic. 232 nonzero minors and 240 nonzero conic polynomials total. This is characteristic-zero gcd computation, not an argument based on finite-field absence. The gcd generates the ideal over Q(i)[h], since Euclidean algorithm and nonzero scalar factors are exact. Thus actual complex h evaluated at a common zero must annihilate the displayed gcd; h≠0.


## 5. Exceptional roots

The first row of $M$ is the mean-alpha gate. Evaluating it at each possible nonzero root of the displayed gcd gives the following exact table. All sign combinations in each row are included.

| Sign class | Root h | Mean-alpha row |
| --- | --- | --- |
| mu=nu, eta=delta | 1 | (0,480,0) |
| mu=nu, eta=-delta | 1 | (80,320,80) |
| mu=nu, eta=-delta | -i mu eta | (16,64 i mu eta,-16) |
| mu=-nu, eta=delta | -1 | (0,-160,0) |

The remaining sign class has only zero roots. The first and fourth rows cannot annihilate $(j^{-1},1,j)$. The second row would imply $|j+j^{-1}|=4$, and the third would imply $|j-j^{-1}|=4$, both impossible for unit $j$. This proves Theorem 1, including unequal offsets. No inference about mean squares at a fourth root is needed.

## 6. Smaller algebraic certificate

Instead of taking gcd over all 35 constraints, choose only two raw polynomials per sign class (row numbers 0-based as section 3, mijk determinant of rows i,j,k, cij conic of cross product of rows i,j): mu=nu,eta=delta selects m012,c14; mu=nu,eta≠delta selects c01,c13; mu≠nu,eta=delta selects c12,c14; both unequal m014,m124. Strip h powers (respectively (6,10),(8,14),(10,10),(7,9)) and primitive Gaussian content. Exact gcd equals residual factor G=(1−h)^4, (1−h)^2(1−i mu eta h)^2, (1+h)^2, or 1 respectively. For reproducibility, apply the extended Euclidean algorithm to the selected polynomials after the indicated factors and primitive Gaussian content are removed. Clear rational denominators and restore the raw-polynomial factors. This produces U(h),V(h), a nonzero Gaussian scale S and d such that U(h) A_raw(h)+V(h) B_raw(h)=S h^d G(h), with maximum multiplier degrees 19 and d in {9,10,14}. Exact coefficient convolution checks such identities in all sixteen sign cases. Both raw constraints vanish at an actual nonzero h, so G(h)=0 directly.

## 7. Uniform certified positive gap for complete dual-axis phase model
Use exact Laurent moment polynomials g1…g6 derived in sections 2–3, where each incident physically scaled row doubles its coordinates and relative W consequently scales by 4. These six equations have target 96. For all p,r on unit circle and all signs (mu,nu,eta,delta)∈{±1}⁴, the pure dual-axis model (even degenerate choices where p³ purely imaginary) has max_j |g_j|>40. This bound is new stronger quantitative certificate, not merely the earlier exact no-go.
Exact finite covering proof: every monomial of every gate has exponents (a,b) with a+b∈{-6,0,6}. Set h=p/r, j=r⁶; |h|=|j|=1. Each polynomial is Σ c_{a,k} h^a j^k with |a|≤5 and |k|≤1; Gaussian integer coefficients from literal Fourier convolution. For unit vectors h,h0, integer a (including negative) gives |h^a−h0^a|≤|a|·|h−h0| by telescoping and reciprocal equality of unit modulus. Therefore each gate has global separate Lipschitz constants Lx=Σ|a|(|Re c|+|Im c|), Ly=Σ|k|(|Re c|+|Im c|). Cover every unit h and j by signed Cayley parameter h=σ(1−x²+2ix)/(1+x²), j=τ(1−y²+2iy)/(1+y²), x,y∈[-1,1], σ,τ=±1. This covers both semicircles and hence full torus. Derivative norm of Cayley map is 2/(1+x²)≤2, so for box centered at rational x0=k/2^n, y0=l/2^m of halfwidths 2^-n,2^-m, gate variation ≤2Lx·2^-n+2Ly·2^-m. At center evaluate exact Gaussian rational gate using common positive integer denominator (D_x)^5 D_y, where D_x=(2^n)^2+k² and D_y=(2^m)^2+l². Numerators use Gaussian integer powers of (2^n)^2−k²+2ik2^n) with sign σ, reciprocal powers conjugate, padded with denominator powers. All integer arithmetic. If the absolute real OR imaginary numerator of a gate divided by denominator >40+Lipschitz bound, that gate magnitude stays >40 on whole closed box. Otherwise subdivide one axis into two covering children; choose the axis with larger maximum Lx·2^-n or maximum Ly·2^-m across gates, choosing y on equality; splitting compares integers exactly. The child centers in the chosen coordinate are (2k−1)/2^(n+1) and (2k+1)/2^(n+1), with the other coordinate unchanged. No unresolved cap accepted. All 16 signs ×4 signed Cayley initial boxes recursively covered by the exact rational algorithm just specified. Exact check totals: 135,104 nodes, 67,584 certified terminal closed boxes, maximum coordinate refinement depth 10, 599,984 exact gate tests, all branches finite. The proof is a rigorous exact rational rectangle cover with analytic Lipschitz bounds, not sampled point testing or floating point approximations. All signs complete the cover.


## 8. Perturbing the incident means

Use independent right -K label rotations if imaginary-dominant, as in section 2, to assume |b|≤r|a| and |e|≤r|c| with a,c nonzero and r=1/1000. Sign flips of each whole incident normalize s,u>0; physical flatness and relative conditions preserved. By the Incident mean gates |a|,|b|≤1 and t²=1−a²,s²=1−b². Let p=mode x,q=mode y unit, C=Re(bar p q). Native harmonic 2a p+2b q+overline(p²+q²)=0, equivalently (a p+b q=-C\bar p\bar q\). Thus |C|=|a p+b q|, and reverse triangle gives ||a|−|C||≤|b|. In particular nonzero C since |a|>|b|. Choose mu=sgn(a C)∈±1 and q0=−mu bar p². Multiplying harmonic by p and solving q conjugate gives
 |q−q0|≤ (|a−mu C|+|b|)/|C| ≤2r/(1−r)≤(201/100)r.
Set a0=−Re(p³). Since C0=Re(bar p q0)=mu a0 and |C−C0|≤|q−q0|, it follows |a−a0|≤|b|+(201/100)r<(31/10)r. Set s0=1 and t0=eta Im(p³), choosing sign eta to make t0 agree in sign with t (if either zero any nearest sign). Then |s−s0|=b²/(1+s)≤r². Same-sign square root difference satisfies |t−t0|²≤|t²−t0²|=|a²−a0²|≤2|a−a0|<(62/10)r.
Define exact dual-axis model U0 with x0 mean a0 and modes p,bar p, y0 mean zero and modes q0,bar q0, s0,t0 as above. The row-norm harmonic vanishes identically because q0=-mu bar p² and a0=−Re(p³); mean of x0²+y0² is a0²+4, plus intercept squares 2−a0² yields squared row norm 6. Its physical components exactly flat with mass one by unit modes and actual mean gates. Literal row deviations satisfy |x_i−x0_i|<(31/10)r (same p), |y_i−y0_i|≤|b|+2|q−q0|<(51/10)r, |s−s0|≤r², and |t−t0|²<(62/10)r. The total squared Euclidean quaternion row deviation is less than ((31/10)²+(51/10)²)r²+r⁴+(62/10)r<7r. Same independently for V0. No assumption on absolute mean magnitude other than nonzero; the relative ratio controls division by C even arbitrarily near zero.


## 9. Propagation and proof of the quantitative theorem

All actual and model incident row norms equal sqrt(6). Quaternion norm multiplication and the triangle inequality show that the scaled relative rows differ in Euclidean norm by at most 8 sqrt(42r)<52 sqrt(r)=Delta. For an actual pair (alpha re/im or beta re/im), both its real mean pair and its two complex-coefficient vector at normalized nonzero Fourier mode have Euclidean norm sqrt(96): physical mean gate directly; nonzero modes sum of the two conjugate flatness equations. The model counterpart differs by at most Delta in Euclidean 2-vector norm by projection and averaging complex Fourier coefficient vectors (triangle inequality), not sqrt(2) Delta. For z=(a,b) the mean and amplitude gate are z* z−96; area gate a bar b−bar a b is z* J z with J the signed 2-by-2 coordinate swap of operator norm one. Thus for every gate, subtracting its actual zero, Cauchy-Schwarz gives model residual ≤2||z||·||d||+||d||² <2√96·52√r+2704r <1040√r+2704r. Since 31²<1000, at r≤1/1000 this is <1040/31+2704/1000<40. Contradiction. This proves Theorem 2. 

## 10. Status and outstanding claims

The characteristic-zero elimination checks all sixteen sign combinations (232 nonzero minors and 240 nonzero conics). Direct quaternion and Fourier formula controls over two split primes separately checked 1,568 panels; these controls are supplemental, and neither assertion relies on finite-field absence. The angular assertion uses the exact rational cover of section 7, not a sampled numerical search. The mathematical argument and exact arithmetic verification were independently reviewed within the research effort. A main-repository native proof of the new polynomial and interval certificates, their attachment to the exact Incident suppliers, and canonical frozen coverage remain outstanding. The unrestricted varying-angle comparison and general MUB6 problem remain open. This continuation establishes a scoped unequal-offset obstruction and its uniform neighborhood extension, not a second novelty count for the previously excluded equal-offset axis cases.

## 追加锚（本行以下为增补区）
