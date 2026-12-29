# No pure-plus external unbiased ray for a repeated-row common-Kramers triple

<a id="generic-v1"></a>

Suppliers: actual repeated-row common-Kramers triple with nontrivial row-swap involution from [#1611](https://github.com/the-omega-institute/trureturing-source-theories/pull/1611) and [#1613](https://github.com/the-omega-institute/trureturing-source-theories/pull/1613) (source-theories), quaternionic physical overlap convention from [#1482](https://github.com/the-omega-institute/trureturing-source-theories/pull/1482), single-ray upper mass theorem [#1617](https://github.com/the-omega-institute/trureturing-source-theories/pull/1617) (separate pending manuscript at proposal time). The present result excludes the zero minus-mass boundary for a single external complex ray, not merely for packets of a full common-Kramers fourth. No assumption that the fourth basis exists is used. The unrestricted MUB6 conjecture remains separate.

## 1. Statement and literal physical normalization

Let A,B,C be an actual repeated-row common-Kramers MU triple in complex dimension six as in #1613, excluding the earlier Fourier endpoints. Its skew antiunitary S squares to −Id and preserves each ray set. It commutes with the quaternion-linear unitary Hermitian row-swap involution T whose quaternion plus/minus dimensions are two and one. In every prior basis i=1,2,3 there is a fixed quaternion line f_i in plus with its two literal Kramers rays, and one swapped quaternion packet pair. Its four literal complex swapped rays are

  (s_{i,a} ± w_{i,a})/sqrt(2), a=0,1,

where the s pair is a Kramers pair spanning the quaternion line in plus orthogonal to f_i and the w pair is a full Kramers basis of minus. Because T commutes with S, representatives can be chosen by taking one actual complex swapped ray, its T image, and the S images of both; then the plus and minus projected pairs have the consistent Kramers orientations and phase choices. This is exactly the actual #1613 partial orbit normalization, now retaining both fixed and swapped rays.

**Theorem.** Every individual unit complex ray d that is MU to all 18 actual prior rays has strictly positive minus mass ||P_-d||². In combination with #1617 it therefore obeys

  0 < ||P_-d||² < 20000/40221.

For this theorem d need not be a member of a fourth basis, nor be supplied with a Kramers mate. Its S image is automatically MU to all three prior ray sets because S is antiunitary and preserves those sets. We prove that d cannot lie entirely in plus.

Assume ell=0, so d lies in plus and its Kramers line f_0=dH also lies in plus. The four fixed quaternion lines f_0,f_1,f_2,f_3 pairwise have squared quaternion overlap 1/3: each first complex ray is MU to both complex rays of the other fixed pair, giving the sum 2/6=1/3. This gives a quaternionic tetrahedron of four lines in H². We now normalize them directly, without presuming a complex embedding.

## 2. Direct quaternionic tetrahedron gauge

By a quaternionic unitary on plus, take f_0=(1,0). Choose coordinate representatives of each f_i, i=1,2,3, by right quaternion unit gauge so that their first coordinate is positive real 1/sqrt(3). Their second coordinates are sqrt(2/3) q_i with |q_i|=1. These choices are representatives of quaternion lines, not changes to actual complex rays: actual complex orientation is retained by independent right quaternion phases defined below.

The fixed pair masses give
  |1/3+(2/3) conjugate(q_i) q_j|²=1/3,
so Re(conjugate(q_i)q_j)=−1/2. Thus the three unit quaternions q_i sum zero. Left multiplying the second row by a unit quaternion sets one of them to 1. The other two are then −1/2 plus opposite imaginary vectors of length sqrt(3)/2. Simultaneous quaternion conjugation can rotate that imaginary direction to the complex imaginary i; equivalently use a common unit quaternion left row action and choose right line representative gauge back to positive first real coordinate. Relabel the three prior sets if needed. With primitive omega=exp(2 pi i/3), we have the literal coordinate representatives

  f_i=(1/sqrt(3), sqrt(2/3) omega^i),  i=1,2,3.

Their actual plus orbit lines are orthogonal quaternion complements, hence represented by complex spinors

  s_i=(-sqrt(2/3) omega^(−i), 1/sqrt(3)).

All physical orientations remain arbitrary right unit quaternions multiplying these representatives. Write n_i for the ordinary unit Bloch orientation of the actual fixed Kramers pair f_i, including i=0, and m_i for that of the actual plus orbit Kramers pair s_i (i=1,2,3). More precisely, a right quaternion phase t gives orientation Ad(t)i: this is a unit vector on the sphere of imaginary quaternions, with the axis i as vertical z. The two Kramers rays give opposite axes; swapping them changes only the sign. The convention follows from the quaternion decomposition h=a+bJ, |a|²−|b|² being the i-coordinate of h i conjugate(h) for unit h. Hence for an overlap quaternion C≠0 between coordinate lines, the actual pair of Kramers rays is complex-flat (its two squared component masses equal) iff

  n_left · Ad(C/|C|) n_right = 0.

This follows by applying the displayed unit quaternion identity to the normalized actual overlap conjugate(t_left) C t_right / |C|. An overlap lying in complex C acts by rotation about z through twice its complex argument. We use actual phase flatness from MU, not only quaternionic Born masses.

## 3. Fixed axis classification and the other-label plus orbit constraints

The f_0-f_i overlaps are positive real 1/sqrt(3), and for distinct i,j∈{1,2,3} the f_i-f_j overlaps are ±i/sqrt(3). Thus the actual fixed-pair flatness forces

  n_0 · n_i = 0,             n_i · D n_j = 0 (i≠j),
  D = diag(−1,−1,1),

where coordinates are horizontal x,y and vertical z. Put P=n_0^⊥, a real two-dimensional plane. Restrict the symmetric bilinear form defined by D to P. Its two eigenvalues are −1 and 1−2(n_0)_z². Indeed a horizontal direction in P has eigenvalue −1, and the trace of the restriction equals tr D−n_0·D n_0=−2(n_0)_z². This also covers n_0 vertical (any horizontal direction then suffices).

If the restriction is nondegenerate, no two of n_1,n_2,n_3 can be independent, since the third is orthogonal to both under this nondegenerate form and would be zero. All three therefore lie on a common projective line n in P. Pairwise D-orthogonality forces n·D n=0, so n_z²=1/2.

If the restriction is degenerate, it has rank one with a one-dimensional kernel. Pairwise orthogonality implies at most one of these three unit vectors can be outside that kernel (the form is a nonzero signed square of its one nonzero coordinate). Thus at least two prior axes lie on the same kernel line n, also satisfying n_z²=1/2. In either case there is an index i among the three prior labels whose two other fixed axes equal the same projective null line n.

Now examine the actual prior orbit line s_i. Since d=f_0t_0 lies entirely in plus and is MU to both actual T-swapped rays (s_{i,a}±w_{i,a})/sqrt2, each of its complex overlaps with s_{i,a} has squared modulus 1/3. Its automatically MU Kramers mate does also. Similarly each fixed Kramers ray of prior f_j, j≠i, is MU to those actual swapped rays and therefore each of its complex overlaps with s_{i,a} has squared modulus 1/3. Thus the complex-flat phase condition applies to three distinct quaternion fixed lines f_0,f_j,f_k versus s_i, the overlap quaternion mass being 2/3.

In the chosen literal coordinates,
  C_{0i} = <f_0,s_i> = −sqrt(2/3) omega^(−i),
  C_{ji} = <f_j,s_i> = (sqrt(2)/3)(omega^(−j)−omega^(−i))    (j≠i, j=1,2,3).
The normalized ratio C_{ji}/C_{0i} = (1−omega^(i−j))/sqrt(3) is unit complex with argument ±pi/6; for the two other j it has the two opposite signs. Define the transported s_i orientation m_i'=Ad(C_{0i}/|C_{0i}|)m_i. The three actual flatness gates are equivalent to m_i' perpendicular to n_0 and to the rotations of the two other n_j by the inverse of these ratio rotations, through ±pi/3 about z. Thus for our chosen i, m_i' is perpendicular to both R_z(pi/3)n and R_z(−pi/3)n.

A common choice of horizontal coordinate axes (rotation about z, commuting with all the above rotations) and a sign choice of the projective n let n=(1,0,1)/sqrt(2). Its ±pi/3 rotations are (1/2,±sqrt(3)/2,1)/sqrt(2). Their cross product is nonzero and lies on the line (−2,0,1). Hence m_i' must lie on this line. Since n_0 is orthogonal both to n and to m_i', writing n_0=(x,y,z) gives x+z=0 and −2x+z=0, thus x=z=0. Therefore n_0 is equatorial. This contradicts the degenerate alternative (which required (n_0)_z²=1/2).

We are left with the nondegenerate alternative, so all three prior fixed axes n_j lie on the same projective null line n. Apply the exact preceding calculation to each i separately. All three transported m_i' lie on the common projective line

  m = (−2,0,1)/sqrt(5).

Notice no assumption of orientation equality by magnitude has been made; it is forced by the actual six external/prior flatness relations.

## 4. Literal cyclic plus quaternion overlap and impossible minus transport

Choose actual swaps of the two complex orbit indices a=0,1 within each prior set if necessary so that every transported m_i'=m rather than −m. These swaps act jointly on the actual plus and minus Kramers pairs, preserving all MU gates and the orbit data. They can be implemented by choosing the S partner as the initial swapped ray, since S commutes with T. Choose a unit quaternion q_m with Ad(q_m)i=m. Since C_{0i}/|C_{0i}|=−omega^(−i), the actual orientation m_i is Ad(omega^i)m. Consequently the actual plus orbit coordinate representative can be chosen as

  s_i omega^i q_m.

Indeed its orientation is m_i; any unit quaternion with the same oriented axis differs by right multiplication by a complex unit phase. Such phase changes are legitimate changes of the representative of the actual complex ray; they can be applied simultaneously to the initial swapped ray and its T mate so the associated actual minus representative is changed by the very same phase. This is essential for preserving the literal relative phase gate. We have not separately adjusted the minus overlaps.

For each of the three oriented cyclic edges (1,2),(2,3),(3,1), with indices mod3, the actual quaternion plus overlap is the same quaternion

  A = conjugate(q_m) omega^(−i) <s_i,s_{i+1}> omega^(i+1) q_m
    = conjugate(q_m) (−i omega/sqrt(3)) q_m
    = 1/2 + (1/(2sqrt(3))) conjugate(q_m) i q_m.

Here <s_i,s_{i+1}> = conjugate(<f_i,f_{i+1}>)= −i/sqrt(3), and −i omega/sqrt(3)=1/2+i/(2sqrt(3)). The i-component of conjugate(q_m) i q_m is the vertical component m_z=1/sqrt(5). Its remaining horizontal magnitude is 2/sqrt(5). We may choose the common right complex phase of q_m to rotate this horizontal component so the J coefficient of A is positive real: this leaves Ad(q_m)i=m unchanged and again acts as the same representative phase on the associated minus rays. Writing A=a+bJ with J i=−i J, we have exactly

  a = 1/2+i/(2sqrt(15)),    b=1/sqrt(15),
  |a|²=4/15, |b|²=1/15.

For each actual minus relative overlap quaternion B of the corresponding oriented cyclic edge, write B=c+dJ. The two equal-half swapped rays per Kramers index yield literal equations for the complex scalar and J components, from both signs:

  |c|²=2/3−|a|²=2/5,  Re(a conjugate(c))=0,
  |d|²=2/3−|b|²=3/5,  Re(b conjugate(d))=0.

The second relation follows from the off-diagonal complex Kramers overlap (both plus and minus have the same possible minus sign on their J coefficient), so the sign cancels in the real cross product. None of these quantities vanish. In the complex plane, an exactly imaginary relative product forces c to be one of the two imaginary multiples of a with the stated modulus; likewise d is one of two imaginary multiples of b. Thus each actual oriented cyclic minus quaternion has the form

  B = epsilon i a sqrt(3/2) + eta i b *3 J
    = epsilon(r+s i)+eta t K,

where epsilon,eta independently ±1, K=iJ,
  r=−1/(2sqrt(10)), s=sqrt(3/8), t=sqrt(3/5).
These are unit quaternions. The source of B is literal minus overlap between actual unit quaternion representatives in the same minus H¹: if their coordinates are h_1,h_2,h_3 of norm one relative to one fixed quaternion unit vector, then B_ij=conjugate(h_i)h_j. Accordingly their oriented cycle product must be exactly

  B_12 B_23 B_31 = 1.

This is a necessary quaternionic gauge identity, not an independent phase choice or additional assumption.

We prove impossibility for all 4³ choices of epsilon,eta. Let rho_e=eta_e/epsilon_e=±1 and factor out the three real epsilon signs, so each factor is r+v_e with v_e=s i+rho_e t K. These vectors all lie in the same real two-dimensional plane. Quaternion multiplication therefore gives scalar part of their triple product equal to

  r³ − r sum_{e<f} v_e·v_f − (v_1×v_2)·v_3
  = r [r²−3s²−t² sum_{e<f} rho_e rho_f].

The cross term is zero by coplanarity. The sum of three pairwise signs is either 3 (all equal) or −1. Since r²=1/40, s²=3/8, t²=3/5, the bracket is respectively −29/10 or −1/2. The global product of epsilon signs changes only the overall real sign. In particular the absolute scalar part of the actual product is either

  29/(20sqrt(10)) or 1/(4sqrt(10)),

whose squares are respectively 841/4000 and 1/160, both strictly below one. It cannot equal quaternion 1. This contradicts the exact oriented minus cycle and completes the proof.

## 5. Scope, consequences and exact arithmetic

The single-ray exclusion ell=0 used actual fixed complex rays and actual swapped complex rays of all three prior bases, plus the common skew antiunitary of those bases. The external ray's skew partner was automatic, not an independent premise. The proof does not assert a fourth basis, nor that an arbitrary triple outside the repeated-row physical chart has an involution. Combined with the single-ray upper theorem #1617, every possible external complex MU ray of this actual triple has minus mass strictly in (0,20000/40221). This applies even to a fourth basis not sharing S.

A uniform but nonexplicit positive lower margin can also be deduced for the broader normalized configuration family on which the proof works. Fix plus H² and minus H, with the canonical skew quaternionic antiunitary on the corresponding complex space. Parameterize each prior i by orthonormal quaternion coordinate columns f_i,s_i in H² and a unit quaternion w_i in H, including their actual right quaternion phases; the two complex fixed rays are f_i,f_i J and the four complex swapped rays are (s_i ± w_i)/sqrt(2), (s_i J ± w_i J)/sqrt(2). All variables lie in a product of unit spheres with closed orthogonality conditions. Include one arbitrary unit complex external d and impose all actual cross-set and external MU equations as exact squared overlap equalities, hence continuous closed conditions. This larger parameter set is compact. The proof above applies to every member of it, even if strict no-Fourier assumptions fail in a limiting configuration, because only these normalized fixed+swapped data were used. If nonempty, the continuous function ||P_-d||² has a positive minimum on it, since its zero level is excluded. Actual repeated-row triples fit this parameterization through the established involution gauge. This qualitative compactness statement does not compute a lower constant for arbitrary rays; when D also has the common Kramers symmetry, the explicit lower bound 221/40221 from #1617 applies.

[Exact supplemental replay](https://github.com/the-omega-institute/trureturing-experiments/blob/5f6aca02ea9baec5f2f34f81c52497806eaa9a96/experiments/mub-no-pure-plus-single-ray/replay.js) ([PR #4222](https://github.com/the-omega-institute/trureturing-experiments/pull/4222)) checked literal tetra gauge masses and relative phases in the exact multiquadratic field, null-axis rotation constraints, mass split, and all sixty-four minus sign products via direct quaternion multiplication, with 251 exact assertions passing. Sixteen scalar squares are 841/4000 and forty-eight are 1/160. No numerical root finding or unverified external classification is used.

## 追加锚（本行以下为增补区）
