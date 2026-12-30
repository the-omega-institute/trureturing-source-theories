# Third χ-tail sharp X length and next Y obstruction for the exceptional mixed path
Source first: protected source-theories #1925 normal merge (verified normally merged), exact `WSS_EXCEPTIONAL_SECOND_SWITCH_EXACT_CENSUS.md`. Same prescribed actual base and p≥7, e=p^v,v≥1, 2e≤p^s. Start with pure X class2e, Y and e−1 X steps (χ² tail), then Y and l−1 X steps (χ³ tail). This paper classifies existence of the latter X-tail length, not full population, and gives next Y necessary conditions with one actual sufficient case. Benign conditional number theory only, no actual WSS prime occurrence.

## 1. Sharp third-tail length l≤2e
Restricted Lazard in the normal N of class≤3 gives elementary character spaces Mχ length2e, Wχ² length e, Zχ³ length l. Inductively central top extends χ³; tame distinctness forces [M,M]⊂W, [M,W]⊂Z and no other brackets (χ⁴,χ⁵,χ⁶ not χ,χ²,χ³ for p≥7). In particular this preserves class3. M,W remain unchanged elementary. Write R=α−1 on Z and choose z canonical from C(y,U^(e−1)w)=[y,old χ² top]; literal X layers generate Z by R successively. Z is elementary since C is bilinear on elementary M,W and α-equivariance generates. x power unchanged tame trivial. Write A=1+R.

Use cyclic bases v_a,h_a,w_a of predecessor, 0≤a<e. Then α^e on M sends v_a to v_a+h_a, fixes h_a; on W it is identity. On Z, α^e=1+R^e by Frobenius. Equivariance yields
C(h_a,w_b)=R^e C(v_a,w_b), R^e C(h_a,w_b)=0.
Thus R^(2e) kills every bracket value, and in particular z, proving l≤2e. No assumption l≤e used.

Every 1≤l≤2e is realizable with the explicit diagonal predecessor:
B(v_a,h_b)=δ_ab w_a, B(v_a,v_b)=B(h_a,h_b)=0;
C(v_a,w_b)=δ_ab A^a z, C(h_a,w_b)=δ_ab A^a R^e z.
α equivariance including wrap follows from the exact α shifts of bases: α v_(e−1)=v_0+h_0 gives factor 1+R^e=A^e, and α h_(e−1)=h_0 works because R^(2e)=0. Jacobi on M triples is immediate: v,v,v zero; v,v,h and v,h,h nonzero terms require all indices equal then cancel; h,h,h zero. All triples involving W or Z vanish by absent further brackets. Tame scaling genuine. Canonical B normalization unchanged; C(y,U^(e−1)w)=z since sum all w_a equals U^(e−1)w. Lower weights: general equivariance gives
C(T^iy,U^j w)= λ(((R−U)/(1+U))^i U^j w)
with Z-linear λ on Z[U]/U^e, hence value divisible by R^max(0,i+j−e+1). This follows termwise: surviving U-degree≤e−1 forces R-degree at least i+j−e+1. Therefore T^iy weight i+1, U^jw weight2e+1+j, R^rz weight3e+1+r respect bracket weights; α−1 raises one. BCH and C_(p^s) semidirect give actual lower factors as before (2e and l≤p^s). Earlier χ² tail literal top remains canonical U^(e−1)w modulo Z, hence its y commutator equals z exactly; subsequent X on central Z exact. Any earlier χ² corrections in Z cannot change the canonical C normalization since [M,Z]=0. Literal generators and lower bounds force class3e+l. Each normalized marked group path gives actual embedded arithmetic fields by protected χ²,χ³ top rule. No aggregate count asserted for l>1.

## 2. Fourth χ switch: necessary conditions
Suppose at class3e+l it admits another Y rather than X. New top t=[y,R^(l−1)z] char χ⁴, distinct from earlier chars and trivial for p≥7. Restricted Lazard class≤4<p; exact same earlier M,W,Z lifted via tame spaces, new top central order p. The only new potentially nonzero brackets are E:M×Z→Fp t and K:W×W→Fp t, because of tame and weights; [Z,Z] central weight too high, or character distinct. E invariant under α, normalized E(y,R^(l−1)z)=1. Define μ(z′)=E(y,z′) and λ_j=C(v0,w_j)∈Z. Then
E(T^iy,z′)=μ((−R/(1+R))^i z′),
C(v_a,w_b)=A^a λ_(b−a),
Σ_j λ_j=z.
The E first-input kernel is exactly T^l M: polynomial substitution T↦−R/(1+R) identifies M/T^l with Z, and μ nonzero top implies perfect multiplication pairing by order argument. Invariance gives
E(h_a,z′)=−E(v_a,R^e z′)
since α^e(v_a)=v_a+h_a and A^(−e)=1−R^e using R^(2e)=0. Also C(h_a,w)=R^e C(v_a,w). Full Jacobi on M,M,W specializes:
K(B(u,v),w)=E(u,C(v,w))−E(v,C(u,w)).
Other Jacobi supply existing conditions but this identity alone gives obstructions.

If l≤e then C(H,W)=E(H,Z)=0. Set v=h_b and sum b over cyclic basis so B(v_a,Σ h_b)=w_a. Thus K=0. Consequently E(u,C(v,w)) symmetric u,v. Perfectness of E then gives C(T^l M,W)=0: swap any u∈T^l M with all v. If l<e, evaluate C(T^ly,U^(e−1−l)w) modulo R: formula of §1 gives (−1)^l z mod R, nonzero. Contradiction. Hence no next Y at l<e, including l=1.

At l=e existence is genuine: choose diagonal B,C of §1 (here R^e=0), define E(v_a,A^b z)=δ_ab, E(h_a,Z)=0, K=0. A^b z basis because l=e, α cyclic and seam harmless. E normalizes top since R^(e−1)z=Σ A^b z. Jacobi M,M,W exactly symmetric E(v_a,C(v_b,w_c)) (nonzero only a=b=c); other new Jacobi vanish (K=0, E top central). Prior Jacobi unchanged. E weight via formula above, so BCH/literal next Y produces class4e+1. Arithmetic χ⁴ top rule applies.

For e<l≤2e, put S=Σ v_b=T^(e−1)y, J=R^e C(S,w0). It has leading coefficient1 at R^e because modulo R, C(S,w0)=Σ λ_j=z. α S=S+h0, hence R^e C(S,w_c)=A^c J by equivariance (the h0 term becomes R^(2e)C and vanishes; iteration includes wrap). Summing Jacobi with u=v_a,v=h_b over b and using B(v_a,Σ h_b)=w_a gives exact
K(w_a,w_c)= μ(A^(c−a)J)+E(S,R^e C(v_a,w_c)).
If l<2e, second term zero by E polynomial degree≥2e−1≥l. Hence K(w0,w_c)=μ(A^c J). Its skew invariance implies functional f on Fp[X]/X^(l−e), f(g)=μ(g(R)J), is anti-invariant under X↦−X/(1+X), because inverse powers (1+X)^c span ring (l−e≤e) and skew K(w0,w_c)=−K(w0,w_(−c)). Top f(X^(l−e−1))=1. On top the inverse substitution acts sign (−1)^(l−e−1), so l−e must be even. In particular l=e+1 impossible. This is necessity only, not existence for intermediate even difference.
If l=2e, sum the same row formula over c at a=0. First term is μ(R^(e−1)J)=1 via geometric sum. Second term is E(S,R^e z)=μ((−R/(1+R))^(e−1) R^e z)=1 (e odd, top normalized). Hence row sum2, impossible: an α-invariant alternating form on cyclic W satisfies K(w0,w_c)=−K(w0,w_(−c)), so row sum0 in odd char. This excludes l=2e.

Conclusion: X-tail sharp length 2e; next Y possible at l=e, impossible at l<e and l=2e and odd l−e between, other cases genuinely open. No further arbitrary-path classification or original prime occurrence claim. Independent review required.

Exact standalone `experiments/wss-mixed-x-switched-tail/third-switch.js` 3125 bytes, actual hosted V8 PASS 62 diagonal panels (p=7,11,13; e=p; all 1≤l≤2e), 761,083 exact controls. Full basis Jacobi3, C alpha transport, canonical bracket, Jacobi4 at l=e and normalized top; additional arbitrary normalized λ and μ row sums, leading term and parity for p=e=7,11 and p=7,e=49. Not a local field enumeration or native Lean verification. Exact arithmetic top rule used as protected predecessor supplier.
