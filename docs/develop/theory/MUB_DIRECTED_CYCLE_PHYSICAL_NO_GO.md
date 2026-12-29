# Strict low-side growth and complete constant-edge cycle exclusion

## Statement and physical prerequisites

In a hypothetical complex mutually unbiased quartet in dimension six sharing a projective skew antiunitary of square −I, the graph of constant-axial physical quaternionic packet links must be a FOREST. It has at most THREE edges; the complete remaining four-constant-link C4 class is impossible. This does not exclude mixed quartets with zero to three constant links, general common-Kramers quartets or unrestricted dimension-six MUB6.

Prerequisites: independent induced quaternionic triples (#1629); no actual Fourier-equivalent pair (#1573 and credited Jaming restricted theorem); constant-axial pairs have both sides constant and reciprocal squared magnitudes f(x)=(1−x)/(1+3x); balanced x=1/3 is the credited D0 restricted no-four branch. The exact same-sign physical exclusion proves ANY two incident constant links must have distinct projective sign columns, even if target-target link nonconstant. The prior equal-axial distinct-sign proof excludes equal side values. The unequal homogeneous resultant factorization with singular sum-branch exclusion then supplies
 F_eps(x,y)=9xy(x+y−2)+3(x+y)−2+eps*9√(xy)(1−x)(1−y)=0,
where eps=+1 for equal quadratic chirps, eps=−1 opposite. The exact no-two-low theorem says such an incident pair cannot both be below 1/3. This new proof establishes for EVERY low-high incident pair 0<x<1/3<y<1 that eps=+1 and f(y)>x strictly.

## 1. Rationalizing the actual resultant curve

Put z=√(xy)∈(0,1/√3), q=x+y. Since F_eps is affine in q with positive coefficient d²=3(3z²−3eps z+1)=9z²−9eps z+3, it gives
 q=[2−eps*9z(z−eps)^2]/d²,
 1+z²−q=(1−3z²)^2/d².
For plus chirps suppose f(y)≤x, equivalent to q+3z²≥1. Exact substitution gives
 d²(q+3z²−1)=(3z−1)(9z³−9z²+3z+1).
The second factor is positive (9z(z²−z+1/3)>0). Hence z≥1/3; equality forces q=2/3, x=y=1/3, contrary to strict low/high. Thus z>1/3 in the plus nonincrease case. For minus chirps no extra nonincrease assumption is needed.

Define s=3eps z−1 and positive d=√(s²−s+1). Here s≠0 (plus s>0, minus s<−1). Set m=(d−1)/s=(s−1)/(d+1). Exact conic rationalization gives
 s=(1+2m)/(1−m²), d=(1+m+m²)/(1−m²),
 z=eps(2+2m−m²)/(3(1−m²)).
The denominators are nonzero by the strict bounds below.

Plus nonincrease: 0<s=3z−1<√3−1<3/4, d<1 and d>1−s/2 by squaring positive sides. Thus m>−1/2 and m=(s−1)/(d+1)<−1/8 because s−1<−1/4 and d+1≤2. Use closed rational I_plus=[−1/2,−1/8] for exact root counts, with physical values strict interior.
Minus: put h=−s=1+3z in (1,1+√3)⊂(1,11/4). Then m=(1−√(h²+h+1))/h. Squaring positive sides gives d<1+7h/8 since (1+7h/8)²−d²=(3h/64)(16−5h)>0, and d>1+7h/10 since d²−(1+7h/10)²=h(51h−40)/100>0. Hence −7/8<m<−7/10, in strict interior of I_minus=[−7/8,−7/10].

Let A,B,C,D be real unequal-rotor coefficients of the established actual row formula, a=A²,b=B². Their identities a+b=1+z, ab=(q+2z)/4 and a−b=√(1−q+z²)=(1−3z²)/d>0 give the exact rational functions:
 plus:
 a=(2m³+3m+4)/[6(m+1)(m²+m+1)],
 b=(2m³−3m−2)/[2(m−1)(m²+m+1)];
 minus:
 a=3m/[2(m−1)(m²+m+1)],
 b=(m+2)(2m+1)²/[6(m+1)(m²+m+1)].
All actual square-root signs retained; unequal rotors imply A,B,C,D nonzero and 0<b<a<1. Necessary representations, not sufficient physical realizations.

## 2. Actual homogeneous mass quartics and physical H gate

Exactly the earlier minority-row normalization (see complete triangle certificate) applies: e=±√3, raw minority row0 quaternion (-D v,-C u,B u,A v) with u²+v²=1. Start pa,qa,pb,qb=(-Dv,-Cu,Bu,Av) and rotate beta by ζ=(-1+i e)/2 for plus/equal chirps or alpha for minus/opposite. The actual imaginary matrix is
 M=[[B pa,A qa],[C qb,D pb]],
 T=det M, (Np,Nq)^T=adj(M)(AB,CD)^T, N=Np²+Nq².
Mass equations imply T P=c Np,T Q=c Nq,T²=c²N with c≠0 by independence. T cannot vanish: otherwise Np=Nq=0 and their two linear forms in u,v have coefficient determinant proportional to −2(6ab−3a−3b+2), requiring x+y=2/3, the completely excluded physical sum branch. Thus N>0. The two homogeneous necessary quartics are
 F=N(u²+v²)−2T²−2T[(A pa+D qb)Np+(B qa+C pb)Nq],
 G=(A²+B²)T²−(B²Np²+A²Nq²)(u²+v²)+2T(A pa Np+B qa Nq).

For the actual B0-C0 physical gate define rr=(A Np,B Nq,C Nq,D Np), rotating its beta pair (equal) or alpha pair (opposite) by conjugate ζ, i.e. (a0,b0)→((-a0+e b0)/2,(-e a0−b0)/2). Then g=N raw0+2T rr is the literal relative overlap times positive N (previously written and native physical gate bridge). Let t1=√x,t2=√y,C1=√(1−x),C2=√(1−y). The actual central-star target axes, scaled positively, are nB=(0,C1,−t1,e t1), nC=(0,C2,−t2,eps e t2). Actual complex MU requires H=nB·(g nC conjugate(g))=0. Equivalently the target coefficients are t1=AB−CD,t2=AB+CD,C1=CA+BD,C2=CA−BD. Both primitive signs e are included.

For reproducible algebra use same convention as prior resultant: double T,Np,Nq (scales F,G by4 and H by16, harmless). Set u=1 in homogeneous lists but preserve full degrees4,4,6. For plus let r=ABe, for minus r=CDe, each nonzero; transform v=w/r and multiply each degree d polynomial by r^d (4,4,6). Reduce A²+D²=B²+C²=1,e²=3. Every resulting coefficient lies in Z[a,b], and transformation invertible on entire projective line including u=0. Replay constructs Hamilton products from literal rows, not numerical gate.

Substitute rational a(m),b(m) above with common denominator Dm=6(m²−1)(m²+m+1), nonzero throughout both intervals. If maximum total a,b degree is n, multiply by Dm^n giving integral coefficients in m. Exact script performs this coefficient-wise without cancellation of any potential actual root. Call resulting homogeneous quartics f,g and sextic h. Necessary equations f=g=h=0.

## 3. Exact linear common factor, nonzero residual resultants and H control

Use polynomials
 ca=2m³+3m+4, cb=2m³−3m−2,
 q2=2m²+2m−1, q4=2m⁴+4m³−6m²−8m−1, q4p=2m⁴+4m+3,
 sext=8m⁶+8m⁵+8m⁴+4m³−17m²−26m−12,
 dec=8m^10+8m^9+68m^8+176m^7+254m^6+278m^5+119m^4−172m³−292m²−168m−36.
Exact contents of f,g as polynomials in w under the denominator convention:
 plus Cf=4374(m−1)^3(m+1)^5 cb q4, Cg=ca Cf;
 minus Cf=4374(m−1)^5(m+1)^3 ca q4, Cg=2(m+1) Cf.
Both primitive quartics have identical linear homogeneous factor L:
 plus (2m³−2)w+ca u,
 minus (2m³+4m²+4m+2)w+cb u.
Exact replay checks contents, divisibility and both full homogeneous cubic quotient resultants after dividing the primitive quartics by L:
 plus:
 18874368 m²(m−1)^9(m+2)²(2m+1)^3(m²−2m−2)^4
  (m²+m+1)^12 q2^4 cb² ca² q4p q4² sext dec;
 minus:
 2359296 m²(m+1)^6(m+2)²(2m+1)^3(m²−2m−2)^4
  (m²+m+1)^12 q2^4 cb^5 ca² q4p q4² sext dec.
These are full cubic homogeneous lists; no projective common root of quotients possible if resultant nonzero, even if specialized leading coefficient drops.

Every displayed content/resultant factor nonzero on actual intervals. Factors m,m±1,m+2,2m+1,m²+m+1 immediate from strict bounds. The factor m²−2m−2≠0 since z>0. q4≠0 from exact identity 1−3z²=q4/[3(m−1)^2(m+1)^2]>0. For ca,cb,q2,q4p,sext,dec the exact rational Sturm count on EACH closed interval I_plus,I_minus is zero. Thus every actual common root f=g=0 lies on L=0. Its w coefficient is 2(m−1)(m²+m+1) for plus, 2(m+1)(m²+m+1) for minus, nonzero. No u=0 root survives. Evaluate at homogeneous direction (u,w)=(L_w,−L_u) without dividing.

Exact gate sextic h contents:
 plus Ch=8503056(m−1)^5(m+1)^8 cb²;
 minus Ch=8503056(m−1)^8(m+1)^5 ca²,
also nonzero. Evaluate primitive homogeneous sextic at stated L direction. Full exact evaluations:
 plus: 165888(m−1)^6(2m+1)^8(m²+m+1)^7 ca^5 Ggate(m),
 minus: −165888(m+1)^6(2m+1)^8(m²+m+1)^7 cb^5 Ggate(m),
where SAME explicit degree12 polynomial:
 Ggate(m)=24m^12−320m^10−592m^9−468m^8−408m^7+156m^6+1368m^5+1398m^4+180m³−414m²−184m−11.
Its exact Sturm count on BOTH closed rational intervals I_plus and I_minus is zero. All other factors nonzero by above checks. Therefore actual physical homogeneous H gate cannot vanish in either restricted parameter case. Both primitive signs e included simultaneously: reductions eliminate e via e²=3 after invertible signed scaling r. No sign-dependent or projective branch lost.

Consequently opposite chirps impossible for ANY low-high constant incident pair, equal chirps impossible if f(y)≤x. Strict actual low-side growth f(y)>x established.

## 4. Global cycle contradiction

Orient each constant link from its low side (<1/3) to high side (>1/3), a strict orientation by reciprocity and credited D0 exclusion. All incident constant pairs have distinct projective signs by same-sign physical exclusion, so no vertex has two outgoing edges by no-two-low. On any undirected constant-edge cycle, each cycle vertex has outdegree at most one in that subgraph; total outdegree equals number of cycle vertices. Thus every cycle vertex has exactly one outgoing edge, and cycle directed. Let its successive outgoing low constants be x_i. At vertex i incoming edge has high side f(x_{i−1}), outgoing edge low side x_i. Strict law gives f(f(x_{i−1}))>x_i, i.e. x_{i−1}>x_i. Impossible around any finite cycle. Hence graph acyclic. On four vertices forest has at most three edges, excluding every four/five/six-edge constant chart (including remaining C4).

Forests with ≤3 constant links not excluded; strict scoped progress, not unrestricted MUB6.

Exact replay receipt: companion dec30-mub-directed-cycle-physical-no-go-replay.py actual Python stdin EXIT0. Both parameter-specialized quartic contents, homogeneous linear divisor, cubic quotient resultants PASS; both literal Hamilton gate contents and homogeneous linear evaluations PASS; seven named polynomials on each exact rational interval zero Sturm roots, strict z² boundary factor identity PASS. No floating arithmetic or approximate root selection.
