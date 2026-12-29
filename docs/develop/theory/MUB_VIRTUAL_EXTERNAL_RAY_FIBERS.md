# Exact virtual-coordinate external-ray fibers for the repeated-row physical MUB triple

<a id="generic-v1"></a>

Repository-first suppliers: source-theories #1613 fixed+swapped row involution and #1620 virtual quaternion tetrahedron coordinate normalization; #1617 exact upper one-ray margin and new explicit lower-bound proof dec30-mub-explicit-single-ray-lower-mass. Protected dev 80a01398... and source dev bbd32fc2... at investigation start, books dev 093c9813... inspected. Searches for virtual fixed line/common horizontal circle/tangent rank two returned prior strict triangle and other incident-relative charts, not this specific external-ray mass-fiber classification. This proof gives an exact two-parameter quaternionic search and physical orientation criterion, not a no-four-bases theorem or assertion that every quaternionic mass solution has a physical lift.

## 1. Actual normalized prior line triple is a horizontal circle

Work in the actual normalized fixed+swapped common-Kramers triple of #1620, with virtual tetrahedral line f_* in plus H² as constructed in the explicit lower-mass theorem. In coordinates plus f_0 and its quaternion orthogonal complement, use exact prior fixed and plus-orbit coordinate line representatives

  f_i=(1/sqrt(3),sqrt(2/3)omega^i), s_i=(−sqrt(2/3)omega^(−i),1/sqrt(3)), i∈Z/3,

where omega is the primitive complex cube root and i indexes the three prior tetrahedral vertices, distinct from virtual root f_* and its orthogonal complement s_*. Choose any unit coordinate w_0 in the quaternion minus line. The actual swapped quaternion packet line representatives are

  v_{i,±}=(s_i ± w_0 p_i)/sqrt(2)

with unit quaternions p_i: choose the actual orbit-ray phases and then choose the right quaternion line representative so its plus projection matches the specified s_i. Physical complex axes are still retained separately, exactly as in #1620.

For each distinct pair prior labels i,j, the normalized quaternion overlap between their plus lines is <s_i,s_j>=±i/sqrt(3) (vertical complex imaginary), and between minus lines in these representatives is conj(p_i)p_j. Pairwise actual complex MU implies quaternion packet MU; both sign combinations between orbit packets have squared quaternion overlap 1/3. Their two half-weight overlap equations give

  Re( <s_i,s_j> conj(conj(p_i)p_j))=0.

Therefore the vertical i-coordinate of conj(p_i)p_j is zero for every distinct prior pair. Replace w_0 by w_0 p_0, which makes p_0=1 and all these relative products unchanged. Each of p_1,p_2 then lies in the real span of 1,J,K (horizontal imaginary plane) and the remaining condition on conj(p_1)p_2 is exactly vanishing two-dimensional determinant of their horizontal vectors. These two horizontal vectors are collinear. Choose a horizontal quaternion unit J in that common line (arbitrary if both horizontal vectors vanish), so J i=−i J. Consequently every p_i lies in a single real unit circle

  p_i = cos(theta_i) + J sin(theta_i).

Its physical meaning is a minus-coordinate gauge for this ACTUAL line triple; it does not automatically specify the complex orientations of any of the prior Kramers pairs.

## 2. Full quaternion mass fiber of an external line

Let d be any individual actual MU external complex ray of this triple. Its quaternion line has squared masses 1/3 against each of the nine actual prior quaternion packets (sum the two complex squared overlaps of the actual prior Kramers pair). The previously proved margins imply 0<ell<1/2 for its minus mass. Its three coordinate magnitudes in the natural quaternion basis (virtual f_*, virtual s_*, w_0) are exactly

  |x|²=1−2ell, |y|²=ell, |z|²=ell.

This follows from the virtual line projection identity of the lower bound theorem, which only uses the three fixed quaternion masses; the orthogonal residual plus component has norm² q−(1−2ell)=ell. Alternatively summing the three fixed mass equations gives |x|²+2|y|²=1, then the full unit norm gives |y|²=|z|². Choose the right quaternion LINE representative of d so its first coordinate x=sqrt(1−2ell)>0 is real (actual complex orientation is tracked separately).

Each fixed overlap mass equation is
  |x/sqrt(3)+sqrt(2/3)omega^(−i) y|²=1/3.
Since x²+2|y|²=1 and x>0, their real cross terms vanish. The three Re(omega^(−i)y)=0 force the complex scalar part of y to vanish. Write
  y=sqrt(ell) exp(i phi) J.
Set a=sqrt(2/3), b=1/sqrt(3), and define exact quaternion arrays
  S_i=−a x omega^i + b y,   R_i=p_i S_i.
The real quaternion inner product is Re(conj R z). The orbit packet overlaps with d are (S_i±conj(p_i)z)/sqrt(2), whose two squared quaternion masses equal 1/3 iff norm sum equals 2/3 and their real cross term vanishes. The norm sum is automatic because |S_i|²=2/3−ell (the cross term between complex omega^i and horizontal y is zero) and |z|²=ell. Thus the sole remaining quaternion mass constraints are precisely
  Re(conj(R_i) z)=0 for i=0,1,2,   |z|²=ell.

Conversely, for a given actual prior line triple with these coordinate p_i, for every ell∈(0,1/2) and phi, choose ANY z of squared norm ell in the real orthogonal complement of these three quaternion rows. The line (x,y,z) then is unit and all nine prior quaternion packet squared overlap masses equal 1/3 exactly. Such z always exists because three real rows in four real quaternion coordinates have nonzero orthogonal complement. This is only a converse for quaternionic mass constraints. The actual complex orientation test remains essential below; the theorem explicitly demonstrates that quaternionic masses alone cannot exclude an external line throughout the surviving chart.

## 3. Pair ranks are never degenerate

The rows have equal squared norm 2/3−ell. For i≠j let P_ij=conj(p_i)p_j, a unit quaternion with vertical i-coordinate zero. Their real inner product is
  G_ij=Re(conj S_i P_ij S_j)=Re(P_ij S_j conj S_i)
by cyclicity of the real quaternion scalar part. The vertical i-coordinate of S_j conj S_i comes solely from the product of their complex terms, since the mixed terms are horizontal and y conj y is real. It equals ±(a² x²)(sqrt(3)/2)=±(1−2ell)/sqrt(3). Thus, by Cauchy on the real hyperplane orthogonal to i and |P_ij|=1,
  G_ij² ≤ |S_i|²|S_j|² − (1−2ell)²/3.
Consequently every two-row Gram determinant satisfies the exact uniform bound
  G_ii G_jj−G_ij² ≥ (1−2ell)²/3 >0.
In particular rank R is always two or three. At rank three the orthogonal complement is one-dimensional, so for each fixed (ell,phi) exactly two z signs are possible, as literal quaternion line representatives with x positive real. This is not merely an upper bound: there are exactly two reduced mass solutions for a fixed rank-three parameter pair, and at rank two the kernel intersection with the norm sphere is a circle. On the proven physical upper band the pair determinant is uniformly at least (221/40221)²/3.

## 4. Exact rank-two characterization and finite exceptional fibers

Define
  k = b sqrt(ell)/(a x) = sqrt( ell/[2(1−2ell)] ) >0.
Use ordinary auxiliary complex phase P_i=exp(i theta_i) to encode the horizontal quaternion circle p_i; it is a scalar bookkeeping coordinate, not an identification of horizontal J with the physical vertical i.

Suppose the three rows are dependent. Take nonzero real coefficients lambda_i with sum lambda_i R_i=0. Expanding p_i S_i in complex scalar/J components gives
  p_i S_i = −a x cos(theta_i)omega^i − b sqrt(ell) sin(theta_i)e^(−i phi)
     + [ b sqrt(ell) cos(theta_i)e^(i phi) − a x sin(theta_i)omega^(−i)] J.
Define C=sum lambda_i cos(theta_i), S=sum lambda_i sin(theta_i). The two complex equations are
  sum lambda_i cos(theta_i)omega^i = −k S e^(−i phi),
  sum lambda_i sin(theta_i)omega^(−i) = k C e^(i phi).

Write v_i=lambda_i exp(i theta_i) in the auxiliary complex plane and V_r=sum_i v_i omega^(ri), r=0,1,2. Since the lambda_i cos and sin values are real, taking the appropriate conjugate gives exactly
  V_0=C+iS,
  V_1=i k e^(−i phi) V_0,
  V_2=i k e^( i phi) V_0.

V_0 is nonzero because otherwise all three Fourier coefficients vanish, forcing all lambda_i zero. By the exact three-point inverse Fourier transform,
  v_i = (V_0/3)[1+2 i k cos(phi+2 pi i/3)].
The bracket has real part one, so every v_i and lambda_i is nonzero. If psi=arg V_0 modulo pi, the projective phase of v_i equals that of P_i; therefore cos(theta_i−psi)≠0 and
  tan(theta_i−psi)= 2 k cos(phi+2 pi i/3)       (all i∈Z/3).

Conversely, if such psi exists modulo pi with finite slopes, then the projective phase of P_i equals that of e^(i psi)[1+2 i k cos(phi+2 pi i/3)]. Choose unique real nonzero lambda_i so
  lambda_i P_i=(e^(i psi)/3)[1+2 i k cos(phi+2 pi i/3)].
The sum of these v_i is e^(i psi), and their two other Fourier coefficients are exactly the stated expressions, by cube-root orthogonality. Thus both scalar/J relation equations hold, giving a nontrivial real row dependence. By Section3 this means rank exactly two. This proves the full rank-two criterion in both directions.

For fixed actual prior horizontal phases theta_i, the function
  F(psi)=sum_i tan(theta_i−psi)
must vanish at such a point, since the three cosine values sum zero. On the projective real circle psi modulo pi, it has at most three distinct poles (the individual tangent poles). On every connected interval between consecutive poles it is strictly decreasing, derivative −sum_i sec²(theta_i−psi)<0. As psi increases from one pole to the next, the contributions from the left pole approach +infinity and from the right pole −infinity; coincident poles only increase the same-signed divergence. Thus each interval contains exactly one zero, giving at most three distinct projective roots. This argument covers coincident theta directions and all pole positions, with no pole itself admitted.

For any zero, let r_i=tan(theta_i−psi). Then its sum is zero, and the cosine identity gives
  sum_i r_i² = 6 k²,
so each zero determines a unique k≥0, hence ell=2k²/(1+4k²). If all r_i=0, k=0 and ell=0, excluded from the strict band. Otherwise k>0, and the labeled real tuple r_i/(2k) has sum zero and squared norm 3/2. The map phi↦(cos(phi+2pi i/3))_i is a parametrization of precisely that circle in the sum-zero plane, injective modulo 2pi (its cosine and sine basis vectors are orthogonal of equal norm sqrt(3/2)). Therefore each root determines exactly one phi modulo 2pi and a unique ell in (0,1/2). In particular the whole rank-two exceptional set of (ell,phi) for a given actual triple is finite, of cardinality at most the number of distinct prior projective p_i directions, hence at most three. If all prior phase directions coincide, the only sum-tan root yields k=0 so there is no rank-two exceptional parameter in the strict band. If at least two are different, the zeros are all nonzero-slope and supply exceptional parameters at the quaternion-mass level; distinct zeros could yield identical pairs, so the assertion is at most rather than equality. The proven actual mass margins can simply delete any exceptional parameters violating the band. Explicitly ell=(sum r_i²)/(3+2 sum r_i²).

This is a full classification of the dimension-jump fibers, not a generic dimension heuristic. It treats all phase coincidences and exclusions of poles exactly.

## 5. Actual external complex orientation test and remaining problem

Retain each of the nine actual prior Kramers packet lines' coordinate representative e_j and actual oriented Bloch axis n_j (right unit phase of its complex ray pair). For a quaternion external mass candidate d=(x,y,z) found above, its overlap Q_j=<e_j,d>_H has squared modulus exactly 1/3 and is nonzero. An actual complex ray of the external line is specified by a right unit quaternion t, modulo right complex phase, equivalently a unit Bloch orientation n=Ad(t)i. By the literal quaternion physical splitting identity, its two squared complex overlaps with the prior Kramers ray pair are equal iff
  n_j · Ad(Q_j/|Q_j|) n=0.
Because their sum is 1/3, equality is precisely the two MU masses 1/6. Equivalently use transported unit axis h_j=Ad(conj Q_j/|Q_j|)n_j and require h_j·n=0.

Therefore that physical external line has an actual MU complex ray iff these nine literal transported axes span a real subspace of dimension at most two. Necessity is direct and sufficiency uses any unit vector in its nonzero orthogonal complement as n, which lifts to a unit quaternion t by the usual quaternion action on the unit sphere; its actual complex ray then satisfies all eighteen required Born tests. If the span has dimension two, there are exactly two opposite possible n, the two Kramers partner rays; if rank one, the possible n form a great circle. The axes are unit, so rank zero is impossible. This tests actual prior physical ray orientations, not just packet mass data. No assertion that every quaternion solution passes this rank gate is made.

Thus the remaining fixed+swapped single-ray problem has a precise search: two real parameters ell,phi in the proven mass band, each with just two explicit sign-related quaternion line candidates at rank three, plus at most three finite exceptional parameter pairs with a circle fiber, followed by the actual nine-axis rank gate. This is strictly more structure than checking arbitrary quaternion phase triples. It does not settle the last physical gate, possible fourth orthogonal frame assembly, or unrestricted MUB6, but supplies a complete parameter-level reduction of all single-ray quaternionic mass constraints and their singular exceptional branch.

As a nonvacuous quaternionic mass-level exact example (not claimed physical prior complex orientations), choose prior horizontal phases p=(1,1,J). In its auxiliary phase list theta=(0,0,pi/2) the zero equation is −2 tan psi+cot psi=0, so tan² psi=1/2, sum slopes²=3, k²=1/2, ell=1/3. The two exceptional cosine tuples are opposite permutations of (−1/2,−1/2,1), in the allowed interior band. This verifies that the rank-two branch is genuinely nonempty in the quaternionic mass problem, not an artificially removed algebraic degeneracy.

Exact supplemental replay checks both Fourier directions by direct quaternion multiplication, the uniform pair wedge bound on rational phase panels, explicit rank-three and rank-two Gram controls, and the nonvacuous two-equal-phase branch. No assumption of physical realization of a mass-only control.

Independent nonauthor mathematical audit PASS: re-derived common horizontal circle from literal overlap constraints, virtual coordinate norm and mass reduction, pair Gram determinant bound, Fourier rank-two iff, nonzero V0/no tangent poles, projective exceptional count including repeated phases, and nine-axis physical complex orientation criterion. Direct exact replay passed 10,023 assertions, 4,116 pair controls, 1,372 generic rank-three panels, 42 constructed rank-two examples and 81 literal mass-only packet checks. No claim that every mass candidate has a physical lift or that a fourth basis exists.
