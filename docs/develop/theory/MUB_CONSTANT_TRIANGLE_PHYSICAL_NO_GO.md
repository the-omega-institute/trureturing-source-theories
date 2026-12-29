# Complete constant-axial triangle exclusion for an actual common-Kramers physical quartet

## Statement and prerequisite scope

In a hypothetical complex mutually unbiased quartet in dimension six with a common projective skew antiunitary of square −I, there can be NO triangle all three of whose physical quaternionic packet links have constant axial projection magnitudes. Thus the graph on the four bases whose edges are such constant-axial links is triangle-free, and the four-edge case, if it exists, must be a four-cycle (K2,2). This is stronger than exclusion of five/six constant links and also excludes the four-edge triangle-plus-pendant case. It does NOT exclude arbitrary common-Kramers quartets or the unrestricted dimension-six MUB conjecture.

Use the independently established physical results as prerequisites: dependent quaternionic triples cannot occur within the hypothetical common-Kramers quartet (#1629); the actual Fourier-equivalent pair is excluded using credited Jaming restricted theorem (#1573); every physical constant-axial pair is the central-star one-parameter family and has opposite-side squared magnitude f(x)=(1−x)/(1+3x), with balanced x=1/3 the credited Brierley–Weigert D0 pair and excluded from any quartet. The actual H2 matching sign frustration says every complete constant triangle has distinct projective sign columns at each anchor. Equal incident side magnitudes with distinct signs are excluded by the proved exact equal-axial physical no-go. Unequal incident constants with distinct signs obey the proved explicit resultant relation
 F_eps(x,y)=9xy(x+y−2)+3(x+y)−2+eps*9√(xy)(1−x)(1−y)=0,
where eps=+1 equal quadratic chirps, eps=−1 opposite. The singular x+y=2/3 branch has been fully excluded by the original relative row equations and exact homogeneous quotient resultant. The five-link proof showed that no such incident pair can have both values low (<1/3), and that every all-constant triangle must be cyclically oriented by directing links from their low side to their high side. These are actual necessary conditions from the established library/theory, not assumptions on an arbitrary physical orientation.

The new proof first obtains a finite exact algebraic control set for all low-side values of such a cyclic triangle, then independently checks the literal complex B-C orientation gate at one anchor across the complete parameter chart, not solely the quaternionic mass constraints.

## 1. Exact finite low-side root set

Let x,y,z in (0,1/3) be the three low-side values of the cyclic triangle, ordered so at each successive anchor the two relevant side parameters are x,f(y), then y,f(z), then z,f(x) (follow the cycle in the appropriate direction). Squaring the necessary F_eps relation to eliminate eps and the positive square root gives the polynomial
 R(a,b)=[9ab(a+b−2)+3(a+b)−2]^2−81ab(1−a)^2(1−b)^2.
Define P(X,Y)=(1+3Y)^4 R(X,f(Y)), an exact integral polynomial of bidegree (4,4). The cycle therefore requires
 P(x,y)=P(y,z)=P(z,x)=0.
Let Q(X,Y)=Res_Z(P(Y,Z),P(Z,X)) using the full degree-four homogeneous-list Sylvester determinant. Its bidegree is (16,16); let U(X)=Res_Y(P(X,Y),Q(X,Y)) using the full degree4/16 lists. Then U(x)=0, and cyclic relabeling gives U(y)=U(z)=0. This necessary implication holds when any specialization loses leading coefficients: a finite actual common root gives the homogeneous degree-(m+n−1) evaluation vector in the nullspace of the Sylvester matrix, even when the degree drops or the specialized polynomial vanishes identically. The resultant polynomial identities are computed with the generic degree lists before specialization. No root at infinity is mistaken for a finite allowed low-side value.

The companion exact rational polynomial calculation produces deg U=128 and nonzero U(2) mod1009 =398. It factors U over Q as factors with degree/multiplicity (1,8),(6,1),(6,2), four factors (12,1), and three factors (18,1). Exact Sturm/root-isolation routines give respective root counts in the OPEN interval (0,1/3):
 0,1,0, 2,0,2,2, 1,1,1.
The count excludes any endpoints explicitly by exact polynomial evaluation. Thus exactly TEN distinct real roots in this interval cover all actual low parameters. The exact replay isolates each by rational intervals of width ≤10^-55 and checks disjointness and counts. For readable identification only, their approximate order is:
 0.00202,0.00347,0.03426,0.04568,0.09056,
 0.12786,0.18396,0.23177,0.25459,0.28218.
These rounded displays are not used in the certificate. Label the ordered exact roots by 0,...,9.

Using the rational root intervals, the exact reciprocal f and exact outward square-root bounds, test all 10×10 ordered possible choices of x=root_i, y_high=f(root_j), both chirp branch signs eps. Every F_eps interval except the following ten is strictly separated from zero:
 (i,j,eps)=(0,5,+),(1,4,−),(2,6,+),(3,3,−),(4,7,+),
 (5,8,+),(6,9,+),(7,1,−),(8,0,−),(9,2,+).
Thus every actual cyclic triangle's selected anchor side pair must occur in these ten exact interval panels. We do not assert any surviving quaternionic or physical pair actually exists; these are overinclusive necessary candidates.

## 2. Literal orientation gate after non-singular adjugate at the anchor

At an anchor with low side x to B and high side y to C, the distinct projective sign normal form has one disagreement row0, and agrees on rows1,2. Let t1=√x,t2=√y, C1=√(1−x),C2=√(1−y), and positive rotors c1=√((1+t1)/2),s1=√((1−t1)/2), and similarly c2,s2. As in the preceding unequal-rotor actual proof set
 A=c1 c2+s1 s2, B=c1 c2−s1 s2, C=s1 c2+c1 s2, D=s1 c2−c1 s2.
Use e=±√3 for the minority twist ζ=(-1+i e)/2. The actual normalized source chirp signs are σ_B=e/√3 and σ_C=eps σ_B. In the normalized mass calculation, multiply row0 beta by ζ for equal chirps (eps=+1), or row0 alpha by ζ for opposite. Raw row0 quaternion (real, I, J, K components) is
 raw0=(-D v,−C u,B u,A v)
with u=cos theta_0,v=sin theta_0. Write pa,qa,pb,qb for the mass-normalized minority component coordinates obtained by rotating the indicated component by ζ. The majority two raw rows have alpha=A cos(theta_i)+i B sin(theta_i), beta=C sin(theta_i)+i D cos(theta_i).

The previous exact half-angle argument gives P=cos psi,Q=sin psi,c=cos half-difference, with c≠0 by independence. To avoid confusing these P,Q with the triangle polynomials of Section1, in the following formulas N_P,N_Q denote adjugate numerators only. Define
 M=[[B pa,A qa],[C qb,D pb]], T=det M,
 (N_P,N_Q)^T=adj(M)(AB,CD)^T, N=N_P²+N_Q².
The actual imaginary equations imply T P=c N_P,T Q=c N_Q,T²=c²N. The two previously proved homogeneous quartics are
 F=N(u²+v²)−2T²−2T[(A pa+D qb)N_P+(B qa+C pb)N_Q],
 G=(A²+B²)T²−(B²N_P²+A²N_Q²)(u²+v²)+2T(A pa N_P+B qa N_Q).
Both must vanish.

In an actual case T cannot vanish. If it does, c≠0 forces N_P=N_Q=0. For equal chirps, ignoring their nonzero prefactors, these two linear forms in u,v are
 (3b−2)u+ABe v, ABe u+(2−3a)v
with a=A²,b=B². For opposite they are
 (3b−1)u+CDe v, CDe u+(1−3a)v.
Their respective coefficient determinants both equal −2(6ab−3a−3b+2), the earlier U-factor (not the univariate triangle U of Section1). Its vanishing is equivalent to x+y=2/3, the completely excluded sum branch. All prefactors are nonzero on unequal interior rotors. A genuine (u,v) nonzero cannot annul either invertible coefficient matrix. Consequently T≠0 and N>0. The actual half-angle equations give
 2cP=2T N_P/N, 2cQ=2T N_Q/N.

For the literal B0-C0 quaternion block overlap, before positive Fourier scaling, add the three original relative quaternion rows. Let
 rr=(A N_P,B N_Q,C N_Q,D N_P).
The majority two rows are multiplied by the conjugate of the minority twist ζ in their respective chirped component, relative to the original row0. Rotate rr's beta pair by conjugate ζ for equal chirps and rr's alpha pair by conjugate ζ for opposite. Explicitly replace its indicated real pair (a,b) by ((−a+e b)/2,(−e a−b)/2). Therefore the actual overlap quaternion, multiplied by the positive N, is exactly
 g=N raw0+2T rr.
This is checked by the majority half-angle sums, the two equations above, and the actual common-row phase normalization; no unknown phase is left in the sum. A negative common representative sign would also be harmless for the gate.

By the established literal central-star solution of the physical A-to-B and A-to-C pair slope equations, the source positive slope chirp p_i=p omega^(-σ i²) determines the target q_j=(2/p) omega^(σ j²+σ). In particular the actual target B0 and C0 orientations, scaled by their strictly positive transverse normalizing factors, are the imaginary quaternions
 n_B=(0,C1,−t1,e t1),
 n_C=(0,C2,−t2,eps e t2).
The signs are those of the actual normalized source quadratic chirps; independently changing the representative physical ray orientation changes only an overall sign and cannot correct nonzero overlap gate. The actual complex B0-C0 mutual unbiasedness therefore requires the literal dot
 H=n_B · (g n_C conj(g))=0,
where dot is the usual real coordinate inner product on imaginary quaternions and g is the scaled relative overlap above. The quaternion multiplication is the ordinary Hamilton product; the previous equal-axial proof used precisely this physical angle gate in its closed-root special case. This is not an abstract Gram necessary test: it is one of the actual physical complex MU gates for every putative triangle in the normalized chart.

F,G are homogeneous degree4 in u,v; g is homogeneous degree3 (raw0 linear, N quadratic, T quadratic, rr linear), and H is homogeneous degree6. The necessary common nonzero projective root is thus fully covered by two charts (u,v)=(1,w) or (w,1), w∈[-1,1]. Rescaling by the larger-absolute coordinate brings every real nonzero (u,v) to one of these charts; no exceptional infinity or zero-coordinate case is omitted.

## 3. Complete exact outward interval exclusion of all projective charts

The companion standalone Python verifier uses exact SymPy rational polynomial operations ONLY for the finite resultant and rational root isolation. All subsequent arithmetic is exact fixed-grid outward interval arithmetic implemented with integers and scale 10^45: addition and negation are exact; multiplication bounds use floor/ceiling of all four endpoint products divided by the scale; reciprocal uses floor/ceiling of scale-squared divided by the reversed nonzero endpoints; square takes zero when crossing zero and uses exact endpoint extrema; square root uses integer square roots of scaled endpoints, rounding the upper endpoint outward if not a perfect square. Thus every computed interval encloses all real values over its input box. Conversion of the exact rational root intervals uses outward floor/ceiling. No binary floating point affects any check.

For each of the ten retained (i,j,eps) panels, test BOTH e=+√3 and e=−√3 and BOTH projective charts. For a chart box w∈[-1,1], compute the literal F,G and H above with interval arithmetic; close a box as soon as at least one interval is strictly separated from zero. If none is, bisect at an exact grid point and continue with both closed subboxes, so their union covers the parent including the midpoint. There is no acceptance by a numerical tolerance or by a failed iteration. Every leaf in all forty charts is closed by an actual nonzero interval. The exact replay terminates after 1544 boxes with terminal certificates 522 by F,150 by G,120 by H (792 terminal boxes total), maximum bisection depth nine. It verifies all 200 side/sign exclusions and the exact rational resultants and low-root counts before this coverage. Therefore no common projective zero F=G=H=0 can occur in any candidate panel. Since an actual triangle necessarily gives one of these panels and a real projective zero, contradiction.

The calculation is finite exact rational/root-isolation/interval proof; no numerical minimization, unproved extrapolation, arbitrary accuracy threshold, or external physical conjecture is used. The finite coverage could be independently reproduced by any implementation of the same directed interval operations, and the explicit gate formulas above allow a separate direct quaternion check.

## 4. Consequences and remaining chart

Every physical constant-axial edge graph on four bases in a hypothetical common-Kramers quartet is triangle-free. It has at most four edges; if it has exactly four edges, by the elementary classification of triangle-free four-vertex graphs it is the four-cycle: a vertex of degree three would force all others to be independent, leaving exactly three edges; so all degrees are ≤2, and a four-edge graph then has every degree exactly two. Thus only the cycle remains at the four-edge boundary; the triangle-plus-pendant configuration is eliminated. Three-edge configurations may be a path or a star, and are not excluded by this argument. No claim that the residual four-cycle is physically realizable is made.

Exact replay receipt (actual local stdin Python EXIT0): degree128 U with ten interior root counts; 200 exact physical sign/pair interval tests retaining ten; 40 closed projective charts, 1544 visited boxes, 792 terminal leaves [522,150,120], max depth9. Prerequisite proofs for distinct-sign equal/unequal cases, sign frustration, balance and dependent triples are separately written/replayed and must be credited in any publication.
