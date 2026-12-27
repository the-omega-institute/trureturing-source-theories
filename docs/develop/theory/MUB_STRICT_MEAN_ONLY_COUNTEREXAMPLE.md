# Strict unequal-offset mean-only solutions and the essential nonconstant Fourier gate

Author contribution: Alexa, MUB research line, 27 December 2026.

This linked continuation of [the relative mean-plane ellipse and finite phase recovery](MUB_RELATIVE_MEAN_ELLIPSE.md) answers the remaining question of mean-gate sufficiency. It uses the actual normalized physical Incident model in [KramersAffineYObstruction](https://github.com/the-omega-institute/trureturing/blob/6c2dc749b8b15defbda9c2677df1d0a59449f193/D5/S3/Quantum/FourierCircuit/KramersAffineYObstruction.lean) and the literal [actual mean-plane decomposition](https://github.com/the-omega-institute/trureturing/blob/6c2dc749b8b15defbda9c2677df1d0a59449f193/D5/S3/Quantum/FourierCircuit/KramersNearMaximalMean.lean). The previously established exclusions continue to hold; this paper constructs examples outside those excluded regions.

Source contract: `generic-v1` (append-only; original manuscript maintained unchanged).

<a id="generic-v1"></a>

**Theorem 1.1 (Mean-gate insufficiency).** There is a continuous family of pairs of literal normalized physical Incident triples with strict nonzero unequal affine offsets, both offsets in (1/4,1/3), nonzero covariance magnitudes less than one, and opposite handedness, for which both actual relative mean gates of mass six hold but the two actual relative alpha nonconstant Fourier squared magnitudes are unequal. This is a counterexample to sufficiency of the mean gates, not a mutually unbiased quartet construction or claim of a frame-level normal-rank pattern.

## 1. Exact one-parameter boundary crossing
For parameter E∈(0,1), let σ=√(1−E²)>0, f=E−iσ, ρ=√((1+E)/2)+i√((1−E)/2), so |ρ|=1 and f=conj(ρ)^2. For V take r=−ρ, l=−conj ρ=r f. Put c=e=k=E/√(2(1+E)), u=v=√(1−k²), all real positive. The complex covariance of V is f with real C_V=E, imaginary T_V=−σ, negative handedness. Its harmonic holds because
 c+e f = k(1+conj(ρ)^2)=2k Re(ρ) conj(ρ)=E conj(ρ),
 r³(c+e f)=−E ρ²=−E conj(f).
Both actual incident mean gates and unit modes hold. As in generic reconstruction, inverse Fourier rows then give literal Incident V (row norm 6). Set x(E)=k²=E²/[2(1+E)], with 0<x<1/4.

At C_U=0 take d=i, q=i p for any unit p, a=b=0 and t=s=1. The row harmonic and all incident gates hold. This is the maximal-offset incident endpoint, handedness +1. In the literal relative mean-plane formula:
M=2u (real), B=0,D=−2k. Choose positive real A*=√6 and F*=√(6−4k²)∈(√5,√6). To realize both relative mean gates the centered R must equal
Z(E)=√6−2u+i√(6−4k²).
Here P_U=p+i q=0, Q_U=p−i q=2p, so actual centered term R=2p conj(Q_V), Q_V=r−i l. Its squared modulus is |R|²=4|Q_V|²=8(1−σ) by exact polarization norms.

Define continuous scalar discrepancy on [0,1]:
g(E)=|Z(E)|²−8(1−√(1−E²))
    =8−8 x(E)−4√6√(1−x(E))+8√(1−E²).
Since g(0)=16−4√6>0 and g(1)=6−6√2<0, by IVT at least one E*∈(0,1) solves g(E*)=0. It is unique and a simple zero: x'(E)=E(2+E)/(2(1+E)²)>0, and
g'(E)=x'(E)[−8+2√6/√(1−x(E))]−8E/√(1−E²)<0,
because x(E)<1/4 implies 2√6/√(1−x(E))<4√2<8. No decimal approximations are involved.

Put W(E)=2 conj(Q_V(E)), then W(E*) is nonzero with |W(E*)|=|Z(E*)|. Choose p*=Z(E*)/W(E*) (exact complex unit), and R=p*W(E*)=Z(E*) so both actual relative mean gates hold.

## 2. Perturb to strict nonzero unequal incident offsets
Use real parameter ε in a neighborhood of 0 and local angle φ near a real φ* with exp(iφ*)=p*. Set p=exp(iφ), d(ε)=ε+i√(1−ε²), q=p d. Let
K(ε,φ)=−ε conj(d) conj(p)^3,
b=Im K / Im d,
a=Re K−ε b,
t=√(1−a²), s=√(1−b²).
Because Im d>0 near ε=0 these are smooth real functions, a=b=0 at ε=0, with t=s=1 then. By construction a+b d=K; hence p³(a+b d)=−ε conj(d). This is the exact actual incident harmonic after using unit p,d. The mean gates and unit modes hold; as before inverse Fourier real profiles construct literal Incident U for all small ε,φ. In particular nonzero ε implies |a+b d|=|ε|>0 so a,b cannot both vanish; U has strict nonmaximal offset.

Retain the V above, parameter E variable near E*. Compute actual mean-plane quantities M(ε,E,φ), B,D,R from the literal prior formulas, using actual means, intercepts and modes. Define smooth targets A*=√(6−B²), F*=√(6−D²) using positive signs. These are smooth locally since at ε=0,E* one has B=0, D²=4k²<1. Define complex function
G(ε,E,φ)=R−[(A*−Re M)+i(F*−Im M)].
The two real equations G=0 are exactly the two relative mean gates with those signs.

At ε=0, G(0,E,φ)=exp(iφ) W(E)−Z(E). At (0,E*,φ*) it vanishes. Derivatives in phase and E at that point are
G_φ=i Z, G_E=p* W'−Z'.
The first is nonzero and orthogonal to Z in real Euclidean C. The second has nonzero projection along Z, since
2 Re(conj Z (p*W'−Z'))=(|W|²)'−(|Z|²)'=−g'(E*)>0.
The two real Jacobian columns are linearly independent. The usual real implicit-function theorem therefore supplies E(ε),φ(ε) smooth near zero with G=0 and E(0)=E*, φ(0)=φ*. For every sufficiently small ε>0 both actual means are nonzero, both absolute covariances strictly between 0 and 1, and S_U>0>T_V, so opposite handedness. The incident affine offsets (2−a²−b²)/6 and (2−2k²)/6 are unequal by continuity (they differ at ε=0), and in (1/4,1/3): the V inequality follows k²∈(0,1/4), U follows small nonzero means. Their centered real profile planes are rank two because d,f nonreal. All literal U,V Incident rows have squared norm six and incident flatPair gates. Both relative mean gates hold exactly for all those ε.
 
This is a continuum of strict normalized physical Incident mean-gate solutions, not a numerical fitting exercise. It refutes a proposed universal contradiction from only the two relative mean gates under these normalized assumptions. It neither asserts full relative Fourier-flatness nor establishes a frame-level strict normal-rank pattern or complete dimension-six MU quartet; those require the relative nonconstant Fourier gates and physical frame attachment. In particular it is entirely consistent with the proven covariance gap band: ε small, V covariance E*>0 with opposite handedness lies outside that band. No duplicate count of prior excluded slices.

## 3. Exact supplier sign check
For unit p,d and real mean a, define x_i=a+p ω^(−i)+conj p ω^i for ω=exp(2πi/3), and y similarly with q. Literal native mode x has real (2x0−x1−x2)/6 and imaginary √3(x1−x2)/6; inverse formula gives p exactly. Unit modes yield mean of x²+y²=a²+b²+4; harmonic 2a p+2b q+conj(p²+q²)=0 gives zero nonconstant modes. Thus row norm after adding t²+s² is six and both individual complex flatPair conditions follow. Their mixed relative mean formula is precisely protected normalized mean-plane decomposition, not an independently prescribed R.

## 4. Rationally bracket the unique boundary crossing
Use E,x(E),u,σ,g(E) as in section 1. At E=9/10, x=81/380, σ²=19/100>(2/5)², 6(1−x)=897/190<(11/5)². Therefore
g(9/10)>8−8(81/380)−4(11/5)+8(2/5)>0.
At E=49/50, x=2401/9900, σ²=99/2500<(1/5)², 6(1−x)>(21/10)². Hence
g(49/50)<8−8(2401/9900)−4(21/10)+8(1/5)<0.
Monotonicity gives 9/10<E*<49/50.

## 5. Literal alpha nonconstant-mode area
At ε=0 and E=E*, write ρ=α+iβ with α=√((1+E)/2), β=√((1−E)/2)>0; r=−ρ,l=−conj ρ, c=e=k, u=v=√(1−k²), t=s=1, a=b=0, q=i p. Set d0=α−β>0, g0=α+β. Then Q_V=r−i l=−d0+i d0, W=2 conj Q_V=−2d0−2i d0. The exact root gives p=Z/W, where Z_A=√6−2u>0, Z_F=√(6−4k²)>0. Write p=P+iQ. Since |p|=1 and W nonzero,
 P+Q=−Z_F/(2d0),
 P−Q=−Z_A/(2d0).
These identities follow by direct multiplication of Z with conj W and its norm-square denominator.

Let A_i and B_i denote literal real and imI coordinate profiles of relative quaternion W_i (distinguish the centered scalar W above). Native row product gives
 A_i=x_i z_i+y_i w_i+t v+s u,
 B_i=−v x_i+u y_i+t z_i−s w_i.
The nonconstant Fourier mode of a real product x z equals mean x·mode z+mean z·mode x+conj(mode x·mode z); this follows by cyclic length-three Fourier convolution with normalized coefficients. Therefore
 A_1=k(1+i)p+conj p(l−i r)
     =(k−g0)(P−Q)+i(k+g0)(P+Q),
 B_1=u(−1+i)p+r−l
     =−u(P+Q)+i[u(P−Q)−2β].
For actual relative alpha Fourier equality, the two nonconstant Fourier squared magnitudes of A_i+i B_i must agree; their difference is ±4 Im(A_1 conj B_1), so nonzero imaginary area is an obstruction. Exact substitution yields
4 d0² Im(A_1 conj B_1)
= −u(k+g0) Z_F² + u(g0−k) Z_A² + 4β d0(g0−k) Z_A.

Every factor is bounded exactly using 9/10<E*<49/50. We have 0<k<1/2, 4/5<u<1, 1<g0≤√2<3/2, 0<d0<1, 0<β<1/4, 0<Z_A<1 (because √6<5/2, u>4/5), and Z_F²>5. Thus g0−k>0. The first term is strictly less than −(4/5)·1·5=−4. The second term is strictly less than 1·(3/2)·1=3/2, and the third strictly less than 4·(1/4)·1·(3/2)·1=3/2. The sum is strictly below −1. Since d0>0, the actual alpha area is strictly negative at the boundary solution.

The IFT family of literal Incident profiles is continuous in ε, including the actual nonzero modes. Strict negativity therefore persists for sufficiently small positive ε, while the two mean gates hold by construction. Thus strict nonzero unequal-offset normalized Incident pairs satisfying both actual relative mean gates exist, but their actual relative alpha nonconstant Fourier magnitudes are unequal. This is a rigorous nonempty family of relaxed-chart solutions proving mean-plane and finite-phase restrictions alone cannot finish the entire problem; the nonconstant Fourier gates carry essential information. No numerical sampling, full MUB quartet claim, or assertion of frame-level normal rank pattern.

## 6. Status and scope

The construction is a written analytic implicit-function argument, with 21 supplemental exact rational and symbolic checks (including both strict sign brackets and the literal relative alpha area formula and its scaled expression). It uses no fitted numerical configurations as a proof. Native formalization of the analytic existence family is outstanding. The theorem concerns the normalized Incident model, not a proof or refutation of unrestricted dimension-six MUB existence.

## 追加锚（本行以下为增补区）
