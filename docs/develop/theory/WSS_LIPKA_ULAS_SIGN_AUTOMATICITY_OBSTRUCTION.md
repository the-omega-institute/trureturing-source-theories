# Negative answer to Lipka–Ulas preprint Question 5.8: automatic ±1 coefficients, nonautomatic signs in every base

**Source and scope.** Lipka and Ulas, *A Fibonacci type sequence with Prouhet-Thue-Morse coefficients*, arXiv:2109.15243v1 (30 September 2021), Question 5.8, printed pp. 29–30, https://arxiv.org/pdf/2109.15243 (lines 1259–1275 in the searchable original): do automatic coefficients in the actual recurrence with r(0)=0 and r(1)=1 force an automatic sign sequence? The following explicitly refutes even a stronger restriction a(n)∈{-1,+1}, with 2-automatic coefficients and a zero predicate not automatic in any integer base. The paper's own specific Thue–Morse positive result remains valid. Its journal version DOI 10.1080/10236198.2022.2065918 cannot be accessed via the checked connector; this uses preprint numbering and explicitly verified statement. The recent Liu manuscript https://hexagonmath.org/pdf/2612.01887v3 treats conjectures 5.2, 5.5, 5.6, not 5.8. Exact organization PR searches for Lipka and Q5.8 found #2076/#4703 (neighboring Q5.7) only, not a Q5.8 solution. Public searches for the title, Question 5.8, automatic coefficient/sign recurrences and counterexamples found no matching answer; this is bounded priority screening, not a universal first-priority guarantee.

## 1. Explicit pulse sequence and its automaticity

For j=0,1,2,3 put b(j)=0. For each integer m≥2 use the dyadic interval [2^m,2^(m+1)). Set

- b(2^m)=−1;
- b(2^m+2^i)=+2, 0≤i≤m−2;
- b(2^m+2^(m−1)+2^i)=−2, 0≤i≤m−2;
- all other b(j)=0.

These pulse indices are disjoint in each level, and levels are disjoint. Their canonical binary languages are respectively 10^{≥2}, 10^+10^*, and 110^*10^* (the positive train has at least one zero after the leading one). They are regular and give a 2-DFAO by a finite product of their recognizers; initial zeros do not alter a represented index. Thus b is 2-automatic.

Set S(j)=sum_{t=1}^j b(t), S(0)=0. Each complete level totals −1. Hence at 2^m, S=−(m−1); the positive train raises S by twice the count of pulse locations already passed, and the negative train decreases it similarly. More explicitly, C(q,t)=0 for t≤0 and C(q,t)=min(q,1+floor(log_2 t)) for t>0. For j≥4, m=floor(log_2 j), t=j−2^m, we have
 S(j)=−(m−1)+2 C(m−1,t)−2 C(m−1,t−2^(m−1)).
For j<4 it is zero. The finite count formula is exact since C counts exponents 0≤i<q with 2^i≤t. In particular this identifies b(j)=S(j)−S(j−1), not an arbitrary auxiliary function.

## 2. Literal ±1 scalar recurrence

Write A(e) for the map (x,y)↦(ex+y,x). For the six-letter coefficient words
 M=(−1,−1,−1,+1,−1,−1),
 P=(+1,−1,+1,−1,−1,+1),
 I=(−1,−1,+1,−1,−1,+1),
direct multiplication in reading order gives M(x,y)=(x,y−2x), P(x,y)=(x,y+2x), I(x,y)=(x,y).

Encode b(j)=−2,−1,0,2 respectively by MM, MI, II, PP, each length12. Their transfer is (x,y)↦(x,y+2 b(j)x). Start writing word j at coefficient index 12(j−1)+2, j≥1. Set a(0)=a(1)=+1. Then a(n)∈{−1,+1} and is 2-automatic: for n≥2 compute j=1+floor((n−2)/12) and i=(n−2) mod12. The relation n=12(j−1)+2+i with 0≤i<12 is synchronized 2-recognizable (fixed addition, fixed multiplication, finite remainder). Each output fiber is obtained by intersection with the regular b(j) fiber and existential projection; uniqueness of j,i ensures well-defined coefficient. Thus both coefficient fibers are regular. This uses the standard closure of synchronized automata under fixed linear arithmetic (see Shallit, The Logical Approach to Automatic Sequences, chapter First-order logic and automatic sequences).

Define the literal sequence by r(0)=0, r(1)=1 and r(n+2)=a(n+2)r(n+1)+r(n) for n≥0. Starting with column (1,0), induction over its actual coefficient blocks gives
 (r(12j+1),r(12j))=(1,2 S(j)).
All transfer and induction steps use the original recurrence, not an abstract sampled sequence substituted for it.

## 3. Direct infinite binary kernel

For every d,e≥0 set w_d=2^(d+3)+1. The integer 2^e w_d lies in level m=d+3+e, at t=2^e, after exactly e+1 positive pulses and before any negative pulse. Therefore
 S(2^e w_d)=−(m−1)+2(e+1)=e−d,
 r(2^e·12w_d)=2(e−d).

Write f(n)=1_{r(n)=0}. The functions f_e(n)=f(2^e n), elements of the binary kernel, are pairwise distinct: at n=12w_e the e-th function is 1 while every h≠e function is 0. Their infinite family contradicts the finite-kernel characterization of 2-automaticity. Thus f is not 2-automatic. In particular the ternary sign cannot be 2-automatic, because projecting its zero symbol recovers f. The same witness family also distinguishes the binary kernels of the positive-only output by evaluating at n=12w_e for e<h.

## 4. No other integer base (elementary replacement for invoking full Cobham theorem)

The sampled zero predicate is 1_{S(j)=0}; all its maximal zero runs can be computed exactly. Initial j=0,1,2,3 form one run of length4. For m even, S is always odd and thus nonzero. For m=2k+3 (k≥0), the first zero is reached at the positive pulse i=k; the next pulse i=k+1 terminates the run. The negative train has precisely the same pattern. Hence the two maximal zero runs at this level have starts
 2^(2k+3)+2^k and 2^(2k+3)+2^(2k+2)+2^k
and both lengths 2^k. Since each dyadic boundary itself is nonzero and every run is followed by a nonzero pulse, this exhausts all maximal zero runs. In particular the set of their lengths is exactly {2^k:k≥0}.

Suppose f were automatic in some integer base B≥2. Its sampled zero predicate j↦f(12j) would be B-automatic by synchronized fixed multiplication. The set of maximal finite zero-run lengths would then be B-recognizable, since the condition is first-order definable from addition, order, and that unary predicate: an existing starting j, all indices j≤t<j+ℓ zero, j+ℓ nonzero, and either j=0 or j−1 nonzero. The closure follows by product, complement, and synchronized projection of regular languages (Shallit, *The Logical Approach to Automatic Sequences*, chapter First-order logic and automatic sequences). Thus the set of powers of two has a regular canonical B-representation language.

Apply the pumping lemma to any sufficiently long word in that language. Split it xyz with nonempty y so that xy^kz is accepted for every k≥1 (using k≥1 preserves a nonzero first digit). Let L=length(y)>0 and q=B^L. The numerical value of xy^kz is A q^k+C for fixed real rational constants A,C, and A>0: explicitly with X,Y,Z the values of x,y,z and c=length(z),
 V_k=B^c [X q^k + Y (q^k−1)/(q−1)] + Z,
 A=B^c(X+Y/(q−1)). Since the canonical first digit is nonzero it belongs to x or (if x empty) y; hence X+Y>0. Every V_k is a positive power of two. Thus V_{k+1}/V_k is an integral power of 2, but converges to q=B^L. The set {2^t:t∈Z} is discrete in the positive reals, so q itself is a power of two. Unique prime factorization forces integer B to be a power of two. Grouping binary digits into blocks of its logarithm (padding the final high-order block) converts any B-DFAO to a 2-DFAO: read binary digits least significant first, hold incomplete blocks in a finite buffer, and use the padded final digit in the output function. This contradicts section 3. Therefore f and the sign sequence are not automatic in any integer base. This proves the literal preprint Q5.8 in full under the existential-base interpretation.

## 5. Structural companions, not new open-problem counts

There is sharp logarithmic growth: in level m, |S|≤m−1, and the second coefficient of the first row of every prefix transfer of the four length12 words has absolute value at most 2. Thus |r(n)|≤4 log_2 n+O(1). At the first negative pulse j=2^m+2^(m−1)+1, S(j−1)=m−1. The third prefix of MM has first row (−3,2), so r(12(j−1)+4)=−3+4(m−1)=4m−7, giving limsup |r(n)|/log_2 n=4. This is not a constant-factor pointwise asymptotic.

The integer sequence is 2-regular: for a leading-zero-safe MSD-first DFA for b, while reading the digits of j maintain row C of counts of smaller equal-length prefixes by state, and one-hot row E of the single equal prefix. For transition matrices B0,B1 and input digit t,
 C' = C(B0+B1)+[t=1] E B0, E'=E B_t.
Then S(j) is the output column evaluated at C+E (b(0)=0). This is an integral digit-linear representation. Fixed shifts preserve regularity (e.g. by finite kernel for shifts: for 2^e n+r+1, carries occur only at r=2^e−1; a shifted generator is enough). Multiplication by an automatic finite-valued mask preserves regularity using tensor products, and interleaving finitely many positions via n=mq+i with fixed m preserves it: for a binary decimation n↦2^e n+r, first split n by residue modulo m; quotient of the resulting argument is an affine kernel element with residue <2^e. In particular each of the 12 within-block output positions is an integer affine function of S(j−1) determined by the finite pulse type b(j), and the actual r(n) is regular by the shifts/masks/interleaving closure. Reducing a digit-linear representation modulo every integer q≥2 yields finitely many possible row vectors and therefore a 2-automatic modular sequence. This companion distinguishes exact modular finite-state predictability from sign predictability.

## 6. Verification boundary and repository anchors

Protected dev tip observed 10e35599c466354e25bb219835c0d8131a4f17e7. Actual source D5/S0/Automata/FiniteKernelDFAO.lean blob bc101859501817ca375e92f07d5c0343aaf5ba6e defines kKernel / IsKAutomatic with finite subtype and proves equivalence to concrete DFAO; it is directly imported in the native module. Existing analogous interfaces D5/S1/Recurrence/KRegularAffineSubsequence.lean and KRegularInterleaving.lean are relevant to section 5. The native exact module proves the pulse-sum formula as a concrete definition, range of successive differences, literal 12-step transfer and exact actual scalar recurrence with ±1 coefficients, all d,e witness formula, and the infinite binary zero-predicate kernel via the existing IsKAutomatic. Its coefficient 2-automaticity proof and any-base pumping/recognizable-arithmetic closure, and the structural companions above are written-level (no native claim for those bridges). The replay performs all 1,572,852 coefficient steps (131,071 blocks), checks every pulse against the closed count formula, 15 complete zero runs, 105 in-range kernel witnesses, and 15 sharp growth controls; no finite test substitutes for the analytic arguments. No independent world-priority guarantee or duplicate Q5.7 KPI.
