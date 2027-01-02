# Strictly nonmaximal full-Schmidt-rank optimum for always-guess measurement discrimination

Datta--Biswas--Saha--Augusiak, arXiv:2012.07069v2 Section IV, suggests investigating ensembles whose optimal probability is achieved by nonmaximally entangled states. A closely related prior result already exists: Sedlák--Ziman, *Optimal single-shot strategies for discrimination of quantum measurements*, PRA 90, 052312 (2014), [arXiv:1408.0934](https://arxiv.org/abs/1408.0934), Section VII, explicitly treats unambiguous discrimination of two trine measurements with nonmaximal probes. We credit it and do **not** count the broad phenomenon as a new first. The following explicit result is for the narrower, always-guess **minimum-error** Datta Eq. (5)--(6) task, with no inconclusive outcome, two equiprobable full-rank POVMs and a strict interior optimum. Bounded exact model searches found the credited unambiguous prior but no matching always-guess full-rank construction. This is optional refinement and not a separate public KPI without stronger independent priority evidence.

Take Alice's qubit and two equiprobable three-outcome measurements. Let v_1,v_2,v_3 be unit trine Bloch vectors,

    v_1=(1,0,0), v_2=(-1/2,sqrt(3)/2,0), v_3=(-1/2,-sqrt(3)/2,0),

and delta=(1/4,-1/4,0). Denote D_a=v_a·sigma+delta_a I. Its eigenvalues are delta_a±1, and sum_a D_a=0. Define

    M_±^a=I/3 ± D_a/6,   a=1,2,3.

Their sums are I and every effect has smallest eigenvalue >=1/3-(1+1/4)/6=1/8>0. Thus this is a literal pair of full-rank destructive POVMs with uniform prior.

**Claim.** The unrestricted optimal success value B in Datta Eq.(6) exceeds that of every maximally entangled pure probe and every separable probe. Moreover a pure optimum exists and every pure optimum has full Schmidt rank two but unequal Schmidt coefficients.

For arbitrary Bob dimension and arbitrary pure probe, its Alice marginal is a qubit density rho=(I+r·sigma)/2 with ||r||<=1. By Schmidt decomposition the probe is a canonical purification of rho up to a Bob isometry (Schmidt rank at most two). A conditional Bob ensemble is thus, up to isometric conjugation, the pair of subnormalized matrices (sqrt(rho) M_±^a sqrt(rho))^T with prior 1/2. No access to post-measurement Alice output is assumed. The binary Helstrom optimization for each a over every q=2-outcome Bob decoding POVM is exact: for two Hermitian PSD operators X,Y the maximum of Tr(EX)+Tr((I-E)Y) over 0<=E<=I equals (Tr(X+Y)+||X-Y||_1)/2, attained by the positive spectral projector of X-Y. Apply independently at all three a and use M_+^a-M_-^a=D_a/3. The full optimized success for this rho is

    B(r)=1/2+(1/12) sum_a ||sqrt(rho) D_a sqrt(rho)||_1.

For interior r the two eigenvalues of each sandwiched D_a have opposite signs because its determinant is det(rho)(delta_a^2-1)<0. Thus its squared trace norm is trace^2 minus four times determinant. Its trace is delta_a+v_a·r and det(rho)=(1-||r||^2)/4. Therefore throughout the closed ball (also by continuity at the boundary)

    B(r)=1/2+(1/12) sum_a sqrt((delta_a+v_a·r)^2+(1-||r||^2)(1-delta_a^2)).

A maximally entangled pure probe has r=0, giving B(0)=3/4. The gradient of the sum of square roots at zero is sum_a delta_a v_a=(v_1-v_2)/4, nonzero, so a strictly better interior point exists. Explicitly take r=(1/10,0,0). The three radicands in the displayed formula are exactly 1681/1600, 1629/1600, 397/400. Their square roots sum to more than 41/40+1+39/40=3, so this explicit full-Schmidt-rank nonmaximal probe beats 3/4 without numerical optimization.

Every pure product probe has ||r||=1 and the objective reduces to 1/2+(1/12)sum_a |delta_a+v_a·r|. For any unit r,

    sum_a |v_a·r|=max_{signs} (sum_a sign_a v_a)·r <= 2,

because the all-equal sign combinations sum to zero and every other sign choice sums to plus or minus twice one trine vector. Also sum_a |delta_a|=1/2. Hence the entire boundary success is <=1/2+(5/2)/12=17/24<3/4. This bounds the optimized single-system success D too, since its optimum can use pure Alice inputs and is precisely the product-probe score. Separable mixed probes cannot exceed the product maximum by convexity: for a mixture, the optimum over Bob decoders of its affine success value is at most the weighted sum of the pure-component optima.

The displayed continuous function attains its maximum on the closed Bloch ball. The strictly larger interior witness excludes r=0, and the strict boundary bound excludes every ||r||=1. Every pure optimum therefore has 0<||r||<1, equivalently full Schmidt rank with unequal Schmidt coefficients. Arbitrary mixed bipartite probes and arbitrary finite extra Bob dimension cannot increase this maximum: a mixed probe is a convex combination of pure probes; the optimization of linear success over all decoders is convex in the probe, and every pure component has Schmidt rank at most two so its value is among the displayed Bloch-ball optimization. This proves the claim for exactly the full operational Eq.(6) optimization, not a comparison against selected decoder strategies.

No numerical root search is needed to prove the optimum is interior and nonmaximal; no exact maximizing coordinate or closed optimum value is claimed. The companion rational script checks exact radicands, strict rational separators, positivity endpoint and trine Gram/sign bound. This result credits the earlier unambiguous phenomenon and does not double-count the two distinct main steering/advantage results.
