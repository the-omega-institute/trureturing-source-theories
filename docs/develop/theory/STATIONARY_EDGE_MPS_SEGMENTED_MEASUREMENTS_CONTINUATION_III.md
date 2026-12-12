# Stationary edge MPS and segmented measurements, continuation III

Author: The Omega Institute
License: CC-BY-4.0

This volume continues [Continuation II](STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS_CONTINUATION_II.md) with its original physical model, sector weights and spectral cutoffs.

## 121. A source-bearing low-band slice with logarithmically many blocks

**theorem 121.1 (matched physical slice exponents).** For every even $T\ge10^{12}$, use the original contrast-$1$ physical model and the prescribed balanced supply of $B=\lceil\log T\rceil$ closed stationary blocks. The original low/low bands contain a nonzero good- and total-source slice with both eigenvalues at least $T^{-16}$. Its squared Sylvester energy has rate $E=E_{\mathrm{pair}}(1)$ on the supplied parity-sector setting. Its exact two-resolvent Wiener energy at $t=e^{-sT}$ has rate $E+s$ and its floor at $q=e^{-sT}$ has rate $E+2s$, with logarithmic error $O(\log T)$ uniform over the stated closed endpoint tuples and $0\le s\le E$.

Proof. The source and angular overlap are those of Continuation II §111. The actual physical block mass places the polynomial slice inside both original low bands.

```text
An asymptotically source-bearing TRUE low/low slice on logarithmic-block
supplies in the original continuous O(2) stationary MPS

Research date: 12 December 2026.
Read-only Theory pin: 950ce6e54f90a05788e8df8ed781229806f4fcd2.
Author: this independent Codex research attempt. No additional scientific
reviewer, Oracle, Lean run, repository edit or external publication.

RESULT AND PRECISE LIMITATION

For a prescribed balanced supply with B=ceil(log T) true stationary blocks,
there is a genuine asymptotic, source-bearing slice INSIDE the original
low/low bands p<lambda,mu<T^(-3/2). Both eigenvalues in this slice are at
least T^(-16). With the original physical sector masses and original
central syntheses, its exact Sylvester energy has exponent E; its exact
two-resolvent Wiener energy at t=exp(-sT) has exponent E+s; and its exact
Sylvester floor at q=exp(-sT) has exponent E+2s. These statements hold for
the total source and the actual good-pattern source, uniformly over all
closed endpoint tuples and 0<=s<=E. In particular they apply on the fixed
interior interval E/3<=s<=2E/3.

This newly establishes asymptotic nonzero good low/low source, and a
matched bound on an explicitly specified part of that source, on a legal
sublinear-block supply. Sections 117 and 120 expressly leave asymptotic
nonemptiness unestablished. The mechanism is the ACTUAL unnormalized
closed-sector mass: it makes the polynomial source scales physically
low/low. This is a scoped extension of the common-seam result of Section
111, not a solution of the exponentially deep spectrum. The complete
low/low energy, W5, the unrestricted minimax exponent and (61.5) remain
open. In particular no upper bound on a slice is promoted to an upper
bound on the full filtered source. No physical slower-than-E obstruction
is claimed.

1. EXACT SOURCE, VERSION AND LITERATURE CHECK

The following files were read by exact git show in the shared canonical
checkout /Users/macstudio/omega/trureturing-source-theories, with
GIT_NO_LAZY_FETCH=1 and GIT_OPTIONAL_LOCKS=0, at the pin above:

  docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md
    SHA-256 b12ee8e95bb276fce600b453f83b969bd26cba49f227ff32440dc4d0eaea67d9
  .../STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS_CONTINUATION_I.md
    SHA-256 76e3a6dbb3b46133c8eb25fc9a849a78c541cbe96c16915f0e7fb0af0602fd5d
  .../STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS_CONTINUATION_II.md
    SHA-256 ec36a1509a90c3f300abe1a722e55feb2d54e00dc8f515224b13ca303e1d9d02

Continuation II Sections 111--120 were read, including the distinction
between Sections 112--113's dimension-45 family and the original family.
The source-bearing seam construction, its original deletion bounds and
its sparse closed-supply extension are credited to Section 111 and its
supplied original author. Section 115's matched polynomial HIGH/HIGH
source result is a credited neighbor; it does not give the conclusion
below for the original absolute LOW/LOW cutoff on this growing-block
supply. Section 117 gives nonzero good low/low source at T=600000 in one
block, and a conditional one-block sign mechanism. Sections 118--119
preserve the actual denominator, count coherence and quantitative bad
subtraction. Section 120 gives its separate uniform upper rate, and
explicitly claims no nonempty low-band asymptotic. Neither its fibre
entropy inequality nor its beta=1/40000 bound is used below.

The public arXiv abstract pages for 2011.04645v2 and 2011.04645 were
retrieved on this research date, as was the v2 HTML full text. They agree
that the latest listed version is v2, revised 12 May 2021. The paper is
Milan Mosonyi, Zsombor Szilagyi and Mihaly Weiner, On the error exponents
of binary state discrimination with composite hypotheses, DOI
10.1109/TIT.2021.3125683. Its Theorem IV.15 was opened: it assumes BOTH
hypothesis sets are finite collections of pure states. It is not a
continuum-MPS ridge theorem. Its proof's finite Gram conditioning is not
used here. Saved source extracts and retrieval hashes are in evidence.json.
This is repository-derived research, not a worldwide priority claim.

2. UNCHANGED PHYSICAL MODEL AND PRESCRIBED SUPPLY

All logarithms are natural. Let r=1/75, a=24/25, b=79/75, R=b/a=79/72,
E=E_pair(1), p=exp(-ET), u=T^(-3/2), and retain the accepted bracket

  2/49375 <= E <= 158/3110321 =: E_max.

The physical tensors are the ORIGINAL nine physical-edge tensors

  B_ij(M)=sqrt(M_ij)|i><j|,
  M(W,delta)=P+r(I-P)+r(u_1 u_2^T+delta u_2 u_1^T),
  P=11^T/3, delta=0 or 1,

where W=(u_1,u_2) is an ordered real orthonormal frame of 1-perp and both
orientations are present. Entries lie in [a/3,b/3]. The tensors remain
length-one injective. The original parent Hamiltonian has the established
41/81 LOWER bound on its gap; no assertion that 41/81 is the exact gap is
introduced.

For every sufficiently large EVEN integer T prescribe, BEFORE observing
anything,

  B=B_T=ceil(log T), L=floor(T/B), r_T=T-BL,
  ell_b=L+1 for 1<=b<=r_T, ell_b=L otherwise.                 (2.1)

Thus B=o(T), all lengths are positive, their sum is T, and L tends to
infinity. Consider every original CLOSED endpoint tuple
z=((v_b,v_b))_(b=1)^B. Endpoint sectors are unnormalized. Under each
hypothesis one common frame is used in all B blocks, and the hypothesis
frames have independent probability Haar priors. The null orientations
have masses 1/2,1/2; the duplicate alternative is merged to mass one.
There are no added physical preparations, no singleton supply, no
per-block parity reset and no frame resampling.

Keep just the ORIGINAL ONE globally even aggregate directed-count mask.
Transition j->i indexes column j. For legal aggregate counts n its full
physical coordinate is exactly

  3^(-B/2) sqrt(N_z(n)) product_ij q_delta,sigma,ij(theta)^(n_ij/2),
  n_ij even,
  q_delta,sigma,ij(theta)=(74+3*1_(i=j))/225
     + sigma(1-delta)sin(2pi(i-j)/3)/225
     + (1+delta)cos(theta+2pi(i+j)/3)/225.                 (2.2)

N_z counts legal tuples in the TRUE blocks (2.1). All such physical word
amplitudes and their coherence are retained. Taking count coordinates is
the common isometry, not an added count measurement.

Keep Definition 94.1's original four distinct extreme deletions and
central labels

  K_0={|k|<=ceil(T/18000)} intersect [-T/2+2,T/2-2],
  K_1={|l|<=ceil(T/9000)}  intersect [-T/2+2,T/2-2].       (2.3)

Fourier coefficients have negative first and positive second index, with
probability Haar normalization and ALL complex phases. Let R_rev reverse
words within each original closed block. With the ORIGINAL central
syntheses put

  Z=(X_+ + R_rev X_+)/2, Y=alternative synthesis,
  A=Z^*Z, C=Y^*Y, D=Z^*Y.                               (2.4)

This is the unitary orientation reduction, retaining the actual half
masses, of Sections 111,118,119. Only the odd TOTAL source is identically
zero. Let P_G,P_B be the actual seven-edge witness-pattern projections
of Section 118.6, with cutoff 1/100 and
N=sum_b floor(ell_b/7). Write D_G=Z^*P_GY, D_B=Z^*P_BY, so D=D_G+D_B.
No commutation of those pattern projections with reversal, counts or
class spectral projections is assumed.

Set v=T^(-16) and take the TRUE class spectral projections

  H_0=1_[v,u)(A), H_1=1_[v,u)(C),
  L_0=1_(p,u)(A), L_1=1_(p,u)(C).                        (2.5)

For S=D or D_G write S_M=H_0 S H_1. All weighted expressions below use
the eigenvalues/eigenvectors of the ORIGINAL A,C. There is no separately
recomputed covariance after applying P_G. H_i and L_i are analysis
projections; no implementation of them as an additional physical
measurement is assumed.

3. THE NEW MATCHED SLICE THEOREM

One may take the conservative explicit threshold T_0=10^12. For every
even T>=T_0, every closed tuple z and
each S in {D,D_G}, simultaneously,

  ||A||,||C|| < u,   p < v < u,   H_i <= L_i,             (3.1)
  10^(-30) T^(-20) p <= ||S_M||_F^2 <= 9 T^2 p.         (3.2)

In particular H_0 D_G H_1 is nonzero inside BOTH original open low cuts
at every sufficiently large even clock, uniformly in the actual roots.

For the EXACT Sylvester ridge denominator let

  K_p(S_M)=sum_ab |(S_M)_ab|^2/(lambda_a+mu_b+p).

Then

  (10^(-30)/3) T^(-20) p <= K_p(S_M)
                              <= (9/2) T^18 p.          (3.3)

For EVERY 0<=s<=E, t=exp(-sT), the EXACT two-resolvent energy satisfies

  W_t(S_M)=t ||(A+tI)^(-1/2)S_M(C+tI)^(-1/2)||_F^2,
  (10^(-30)/4)T^(-20) exp(-(E+s)T)
     <= W_t(S_M) <= 9T^34 exp(-(E+s)T).                 (3.4)

For q=exp(-sT), the exact source-restricted Sylvester floor satisfies

  F_q(S_M)=sum_ab q^2 |(S_M)_ab|^2/(lambda_a+mu_b+q)^2,
  (10^(-30)/9)T^(-20) exp(-(E+2s)T)
     <= F_q(S_M) <= (9/4)T^34 exp(-(E+2s)T).             (3.5)

The constants and T_0 are independent of the endpoint tuple. Bounds
(3.4)--(3.5) have ONE polynomial remainder uniform over 0<=s<=E. The same
exponents hold after summing squared energies over all 3^B closed tuples,
since 3^B <= 3 T^2. These are sums over orthogonal physical sectors, never
a coherent sum of endpoint sources.

For S=D, (3.5) is a positive spectral subsum of the central physical
floor. For S=D_G it is the corresponding good-source quadratic quantity.
It is not identified with the floor of a new pair of postselected states.

4. PROOF: ACTUAL SECTOR MASSES PUT THE SPECTRA BELOW u

On 1-perp the original transition has operator norm at most 2r. Hence

  M^ell=P+(M-P)^ell,
  (M^ell)_vv <= 1/3+(2/3)(2r)^ell.

The unmasked stationary sector mass for z at any fixed frame is
3^(-B) product_b (M^ell_b)_(v_b v_b). Integrating the common frame,
applying the one global parity projection, making the positive central
column deletion and applying the even-orientation physical projection
can only decrease its trace. Consequently

  ||A||,||C|| <= max(Tr A,Tr C)
    <= 9^(-B) exp(2B(2r)^L) <= 2T^(-2) eventually.       (4.1)

Here B=ceil(log T), log9>2 and B(2r)^L tends to zero. Thus (4.1) is
strictly below T^(-3/2) eventually. Also E>=2/49375>0 implies p<T^(-16)
eventually. This proves (3.1), and H_i=1_[v,infinity)(A or C) for these
clocks. The small sector mass was NOT divided out; dividing it out would
destroy precisely the conclusion about the original absolute low bands.

5. PROOF: A UNIFORM, SOURCE-COUPLED COMMON-SEAM LOWER BOUND

This step supplies details of the Section 111 common-seam argument in
the present growing-block regime so that no fixed-B local limit is
assumed. Put kappa=(125/128)^(1/4). For any two physical transitions write
H_ij=sqrt(M_ij N_ij), rho=rho(H). Its entries are in [a/3,b/3], and rho<=1.
If x is a positive right Perron vector, min x/max x>=a/b, by comparing
rows of Hx. The ROW stochastic Doob matrix

  P_ij=H_ij x_j/(rho x_i)

has every entry at least a^2/(3b). Therefore, for every ell>=1 and root v,

  (H^ell)_vv=rho^ell(P^ell)_vv >= (a^2/(3b))rho^ell.

This Doob matrix is only an inequality device. The physical stationary
law remains the uniform law, and its factor stays 1/3 per true block.
The unsigned physical cross kernel U_z consequently satisfies

  U_z(M,N)=3^(-B) product_b(H^ell_b)_(v_bv_b)
                       >= (a^2/(9b))^B rho^T.           (5.1)

For an identical-frame self kernel the simpler bound is (a/9)^B,
because each entry of M^ell is at least a/3.

Proposition 90.2, as used in Section 118, gives for the ONE global even
kernel, uniformly in both angles and all roots,

  |U_(z,even)-U_z/64|
       <= 3^(-B) R^B kappa^(T-3B) rho^T.               (5.2)

All eight gauge terms have positive signs because the total T is even
and every endpoint is closed, even if individual true lengths are odd.
Since B=O(log T), (5.1)--(5.2) imply uniformly, eventually,

  U_(z,even)(M,N) >= (1/128)(a^2/(9b))^B rho^T.         (5.3)

For self kernels replace a^2/(9b) by a/9. For example the single explicit
condition 128(3bR/a^2)^B kappa^(T-3B)<=1 suffices for both comparisons.

Let (theta_*,phi_*) be an actual maximizing null-plus/alternative frame
pair, so rho(H(theta_*,phi_*))=exp(-E/2). Such a pair exists by compactness.
Transposing the null preserves this root since the alternative is
symmetric, so a plus-orientation minimizing pair is available. Set
tau_*=theta_*-phi_*.

Use full even-mask Fourier labels temporarily, with hats for the Grams,
and the diagonal seam map (J_tau)_kl=1_(k=l)exp(ik tau). Its norm is <=1
also when restricted to the original rectangular central label spaces.
Let X_tau=A J_tau C and S_tau=<D,X_tau>_HS. The exact Fourier composition
identity of (111.6), in the negative-first-index convention, is

  hat S_tau = integral K_1(theta,phi) K_10(phi,psi)
                         K_e(psi,theta+tau) dtheta dphi dpsi/(2pi)^3.
                                                               (5.4)

These are full physical angular kernels of the unchanged even-mask
features. They are nonnegative at real angles. K_e is the even null
orientation average, K_1 the alternative self kernel, K_10 the cross
kernel. At theta=phi=phi_* and psi=theta_*, (5.3) implies

  K_1 >= (a/9)^B/128,
  K_e >= (a/9)^B/256,
  K_10 >= (a^2/(9b))^B sqrt(p)/128.                    (5.5)

The factor 1/2 in the second line is the original orientation average;
no null half mass is lost or added. The cross kernel has no extra half
factor, by R_rev Y=Y.

Every positive nonzero word/count feature has logarithmic derivative
bounded by T/72. Indeed |q'|/q<=1/36 and the amplitude exponents sum to
T/2. Positive sums and their kernels inherit the corresponding bound
T/72 per angular argument; the even null average is still positive.
Restrict each of the three angles in (5.4) to a radius-1/T arc about its
center above. Each of the three kernel factors loses at most exp(-1/36).
The product Haar volume is (pi T)^(-3). Thus

  hat S_tau* >= c T^(-3) c_*^B sqrt(p),
  c=2^(-22) exp(-1/12) pi^(-3),
  c_*=a^4/(729b)>1/1000.                               (5.6)

Using B<=log T+1 and log1000<7 gives c_*^B>=T^(-7)/1000.
Also c>2^(-28), since exp(-1/12)>1/2 and pi^3<32. Therefore, eventually

  hat S_tau* > 10^(-12) T^(-10) sqrt(p).               (5.7)

All positivity in this argument is BEFORE the original Fourier and
spectral cuts. No positive filtered angular kernel is asserted.

Both original column deletions must now be included. The exact budget
of (118.9)/(111.12) is

  tau_c(T)=4*144^9(1+79^2 T^2)75^(-T)
              +4(200/199)^9 exp(-Gamma T),
  Gamma=917/17910000 > E_max.

Positive deletion and product telescoping give |hat S_tau-S_tau|<=
6 sqrt(tau_c(T)), uniformly over sectors and phases. This is exactly
the original central deletion, including the extreme deletions; no
enlarged cutoff has replaced it. Because Gamma>E_max>=E, the error is
o(T^(-10)sqrt(p)). From (5.7) we can consequently use the safe bound

  Re S_tau* >= 10^(-13) T^(-10) sqrt(p) eventually.      (5.8)

The bare ORIGINAL physical source estimate of Section 111/118 gives

  ||D||_F <= R^B sqrt(p) <= 2T sqrt(p),                 (5.9)

where log R < R-1=7/72<1/10 and B<=log T+1 were used. Bounds
(5.8)--(5.9) are uniform in every actual closed root tuple.

6. PROOF: BOTH TRUE CLASS CUTS AND THE ACTUAL GOOD SOURCE

Let X=A J_tau* C and X_v=H_0 X H_1. Since H_0,H_1 commute with their OWN
Grams, their complementary eigenvalues are <v, and ||A||_F,||C||_F<=1,

  ||X-X_v||_F <= v||C||_F+v||A||_F <= 2v.             (6.1)

This uses both class factors; no bare projection estimate of D is used.
Equations (5.8)--(5.9) give

  |<D,X_v>| >= 10^(-13)T^(-10)sqrt(p)
                         -4T^(-15)sqrt(p)
                 >= 10^(-14)T^(-10)sqrt(p) eventually. (6.2)

Because ||X_v||_F<=1 and X_v=H_0 X_v H_1, Cauchy--Schwarz gives

  ||H_0 D H_1||_F >= 10^(-14) T^(-10) sqrt(p).         (6.3)

The actual bad-pattern source estimate, Section 118.18/119.3, supplies
WITHOUT an extra endpoint factor

  ||D_B||_F <= c_cross^(-B) sqrt(p) exp(-N Delta),
  c_cross=13814/13819,
  Delta=D_Bern(1/100 || 3098986675611904/77883695068359375)>0,
  N>=T/7-B.                                           (6.4)

Thus ||D_B||_F/sqrt(p) is exp(-Delta T/7+O(log T)), and is eventually
less than 10^(-15)T^(-10). Contract (6.4) by BOTH H_i and use the ordinary
Hilbert norm triangle inequality. There is no good/bad orthogonality
claim after the cuts. Equations (6.3)--(6.4) imply

  ||H_0 D_G H_1||_F >= 10^(-15)T^(-10)sqrt(p).

Together with ||D||_F<=2T sqrt(p), ||D_G||_F<=3T sqrt(p) eventually,
this proves (3.2) for both sources. In particular the assertion concerns
the good source AFTER both actual class cuts, not merely a nonempty
class trace or a count row.

7. PROOF: KEEPING THE ACTUAL RIDGE DENOMINATORS

On this spectral rectangle the original eigenvalues satisfy
v<=lambda,mu<u<1. Neither a Fourier index nor a Rayleigh quotient is
substituted for these true eigenvalues. In their actual class eigenbases,

  2v <= lambda+mu+p <= 3,
  v^2 <= (lambda+t)(mu+t) <= 4     (0<t<=1),
  4v^2 <= (lambda+mu+q)^2 <= 9    (0<q<=1).

Applying these inequalities to the EXACT nonnegative spectral sums,
with (3.2) and v=T^(-16), proves (3.3)--(3.5). This is bounding the
original Sylvester and resolvent denominators, not changing them. No
diagonal inverse of a Fourier matrix or inverse of a different compressed
covariance appears. The estimates are simultaneous at all ridges in
the displayed ranges. Taking logarithms gives errors O(log T) uniformly
in s. Summing over the actual orthogonal closed sectors changes only
that polynomial remainder. This completes the proof.

For completeness, here are conservative explicit threshold controls;
they justify T_0=10^12 without any large matrix computation. All hold at
T_0 and persist for T>=T_0 by the indicated elementary monotonicity.
Write x=log T and use B<=x+1.

  * B<=sqrt(T)/2, so L>=sqrt(T). Hence
    2B(2r)^L <= 2(x+1)exp(-3sqrt(T)) < 1/2.
    The last expression decreases here; exp(1/2)<2 proves (4.1).
  * 128(3bR/a^2)^B kappa^(T-3B) has logarithm at most
    9+4x-3T/512<0. Indeed -log kappa>=3/512,
    -3log kappa<1, log(3bR/a^2)<3, and log128<5.
    The displayed upper bound decreases for T>=T_0.
  * E T>=T/25000>16x gives p<v. Also 2T^(-2)<u.
  * Put delta=Gamma-E_max>4*10^(-7). Dividing the central
    deletion error 6sqrt(tau_c) by sqrt(p) bounds it above by
    exp(32)T exp(-T)+18exp(-T/5000000). The two terms are each
    <(10^(-12)/4)T^(-10), since respectively
    70+11x-T<0 and 41+10x-T/5000000<0.
    Both left sides decrease for T>=T_0. In deriving the first term
    use log75>3, E_max<10^(-4), and
    960*144^5<exp(32); in the second use (200/199)^(9/2)<3/2.
  * 4T^(-15)<=10^(-14)T^(-10) holds already at T_0 and strengthens
    thereafter. This is more than enough for (6.2).
  * The rational curvature margin in (119.12) gives Delta/7>1/1000.
    Also Delta<1 and log(1/c_cross)<1. Consequently (6.4), divided
    by sqrt(p), is <=exp(-T/1000+2x+2), which is
    <10^(-15)T^(-10) since T/1000>47+12x here. The difference
    T/1000-47-12x increases for T>=T_0.

These estimates also ensure that the original central intervals do not
contain any of the four deleted extreme labels, while the full deletion
budget still accounts for them. The threshold is deliberately loose;
it is not an observed nonempty-band computation at T=10^12.

8. EXACT NEW CONDITION AND WHAT STILL NEEDS PROOF

The newly determined condition is: on the explicit supply (2.1), for ALL
large even T and every closed root tuple, the actual good low/low source
has a nonzero polynomial spectral slice carrying squared-source exponent
E, exact Sylvester exponent E, exact Wiener exponent E+s and exact
source-floor exponent E+2s, uniformly across the interior ridge range.
This is genuine low/low in the original absolute eigenvalues. It does
not rely on normalizing the closed sectors to probability one.

A further consequence is that Section 117's particular HIGH-space
positive-test sign mechanism cannot extend unchanged to all B=o(T)
supplies with this same absolute u=T^(-3/2): here 1_[u,infinity)(A)=
1_[u,infinity)(C)=0 while the good low/low source is nonzero. No sign
of its filtered angular kernel is concluded either way. This is an
actual physical boundary to that proposed extension, not a claim that
the one-block mechanism was incorrect.

This result leaves the rectangle with p<lambda<v OR p<mu<v uncontrolled.
Those eigenvalues may be exponentially small. A positive spectral
subsum can establish nonemptiness and a lower bound but cannot certify
the full upper rate. The new slice therefore neither proves nor refutes
the target sup_t G_T(t)<=exp(-ET+o(T)). In particular the inequalities
here are consistent with a faster E+s slice and a rate-E or slower
contribution elsewhere. No matched FULL low/low rate is claimed.

The raw count barrier C_min<E remains the credited result of base
Sections 24,53--54,63--64 and Section 119. It is not used in this proof.
At no point is min(a_n,b_n) treated as a lower bound for a filtered
coherent source, and at no point is a summand's norm confused with the
norm of the coherent aggregate. All source lower bounds come instead
from the positive FULL ANGULAR three-kernel identity followed by
controlled original column and spectral deletions and bad subtraction.

There is no new POVM, no unrestricted prior theorem, no contiguous
one-block asymptotic low/low theorem, no other-mask or other-contrast
extension, and no physical counterexample to (61.5). The result is an
ordinary analytic proof on the original model with a newly specified
legal sublinear supply. It should be reviewed under precisely this
scope, rather than described as a full closure of the requested
small-ridge frontier.
```

$\square$

## 122. Attribution and proof scope

The source and angular overlap are those of Continuation II §111. The actual physical block mass places the polynomial slice inside both original low bands. The exponent of the full low/low source and the unrestricted minimax exponent remain open.

The proof and audit SHA-256 digests are `915de865f707669029f7c057f35791dc83a7d286f28d11ae8d46aa1788efb156` and `58d6ab551a38caa0a65cc4e1e5c85801e60dffaa3e511c58d030057aecf89469`.

## 追加锚（本行以下为增补区）

## 123. All-endpoint fibres and explicit collective separation

**theorem 123.1 (unpinched collective test for prescribed block supplies).** For the original nine-tensor stationary edge MPS at $r=1/75$ and contrast one, each prescribed positive-integer supply sequence with total length $T$ and $B=o(T)$ blocks has full unpinched Haar Sylvester energy at most $\exp(-T/40000+o(T))$. The actual joint Haar square-root test has this bound on both worst classwise errors for the full continuous $O(2)$ frame classes, with independent frame choices across the hypotheses. The exponent is strictly above the full-edge benchmark. The floor and all-mask coefficient bounds hold as proved below, with the original parent gap.

Proof. The integer endpoint and mask allocation transfers the existing coefficient certificate to the full state. The Haar block calculation then bounds the actual joint binary test.

```text
An all-endpoint fibre bound and an explicit collective separation
for the ORIGINAL stationary edge MPS
12 December 2026

1. Statement, novelty boundary, and fixed source

All source reads in this argument use the immutable Theory commit
0fd07b0e52c4ea17f89e5ec8194562f7f5a06328 in the shared checkout
/Users/macstudio/omega/trureturing-source-theories. The four manuscripts
are STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md and its continuations
I, II, III in docs/develop/theory. Their SHA-256 hashes, in that order, are

b12ee8e95bb276fce600b453f83b969bd26cba49f227ff32440dc4d0eaea67d9
76e3a6dbb3b46133c8eb25fc9a849a78c541cbe96c16915f0e7fb0af0602fd5d
ec36a1509a90c3f300abe1a722e55feb2d54e00dc8f515224b13ca303e1d9d02
9de85d3623655b1c7f55a1e031d19be35426fdb3d9f73a264495604451c7da62

The result below concerns the original nine physical tensors, bond
dimension three, r=1/75, contrast h=1. It does NOT use the enlarged
dimension-45 family of II Sections 112-113.

THEOREM. Prescribe ANY sequence of positive integer true block lengths
S_T=(ell_1,...,ell_B), sum ell_b=T, with B=o(T). No parity of T or of
individual lengths, lower bound on individual lengths, convergent block
profile, or B log T=o(T) is required. Let A_H,C_H be the ORIGINAL
unpinched stationary supplied states averaged over the full physical
Haar null and alternative families. The two null orientation circles
have probability masses 1/2 each; the duplicate symmetric alternative
circle is merged to probability mass one. Under either hypothesis ONE
frame is common to ALL true blocks. The two hypothesis frames vary
independently.

For the exact physical Sylvester energy and floor, in their actual
class eigenbases, put

 K_H=sum_ab lambda_a mu_b |<a,b>|^2/(lambda_a+mu_b),
 F_H(q)=sum_ab lambda_a mu_b |<a,b>|^2
                         q^2/(lambda_a+mu_b+q)^2.

With beta=1/40000, the actual joint square-root binary POVM

 E_0=(A_H+C_H)^(-1/2) A_H (A_H+C_H)^(-1/2), E_1=I-E_0,

on the joint support, completed on its complement, satisfies

 K_H <= exp[-beta T+o(T)],
 sup_{M in null} Tr rho_M E_1,
 sup_{N in alternative} Tr rho_N E_0 <= exp[-beta T+o(T)].       (1)

The two displayed error bounds hold simultaneously. The test is real
and retains the actual joint Gram feedback; it is independent of the
unknown frames. Therefore its guaranteed exponent exceeds the exact
full-edge minimax exponent C_E(1), since the pinned base Section 58 gives

 C_E(1)<1/43000<1/40000,
 beta-1/43000=3/1720000.                                    (2)

This is a quantitative strict collective-versus-full-edge separation
on every legal sparse supply, for the ORIGINAL injective family with
the fixed parent-gap LOWER bound 41/81. That gap is not asserted exact.
For arbitrary independent Borel priors, even supply-dependent ones,
the exact original physical floor consequently satisfies

 F_pi(q) <= exp[-beta T+o(T)] q  (q>0).                      (3)

One remainder works for all q and all such priors on the specified
supply sequence.

There is also an all-sector source conclusion. Use the ORIGINAL
coefficient syntheses with any realizable global count mask, weights
alpha_epsilon=(8/25)^|epsilon|, both null orientations, four extreme
deletions, and the original central Fourier cutoffs of Definition 94.1.
For the exact class Grams A_z,epsilon,C_z,epsilon and signed cross source
D_z,epsilon, define

 W_t(S)=t ||(A+tI)^(-1/2) S (C+tI)^(-1/2)||_F^2.

Then, for EVERY t>0 simultaneously,

 sum_{z,epsilon} W_t(D_z,epsilon) <= exp[-beta T+o(T)].       (4)

The same bound holds after BOTH original class spectral cuts, including
the original open low/low cuts (p,T^(-3/2)), p=exp(-E_pair(1)T).
The bound also holds for the unpinched physical source with all original
endpoint sectors and no mask measurement. Thus (1) is proved directly
for the actual original states, without identifying a postselected
source or an auxiliary covariance with the physical joint test.

PRIOR COVERAGE. Base Sections 14-17,45-48,57-61; I Sections 86,90-94,
96-97; II Sections 106-120; and III Sections 121-122 were checked for
the distinctions relevant here. Strict separation itself is already
known in base Sections 57-60 with a smaller explicit improvement over
C_E. The closed/global-even fibre leverage and beta certificate are
credited inputs from II Section 120, not new claims here. That section
explicitly excludes ordered open endpoints, other masks, an arbitrary-
prior physical energy extension and a native minimax conclusion.
III Sections 121-122 give a source-bearing polynomial spectral slice
for a logarithmic-block closed supply, not a full inverse bound.

The new steps here are a legal SAME-fibre allocation for arbitrary true
endpoints and masks, including arbitrary short blocks, its transfer to
the FULL unpinched original source, and the resulting beta guarantee
for the ACTUAL joint physical POVM. The full E_pair+s target is still
open: beta<E_pair(1), and neither (1) nor (3) asserts that target.

2. Unchanged physical objects and the exact fibre inequality

Write q_{delta,sigma,ij}(theta) for the original chart in II (120.1),
with a transition j->i. All entries are in [8/25,79/225]. A physical
endpoint tuple is z=((i_b,j_b))_b, not necessarily closed. For aggregate
directed counts n let N_z(n) be the number of actual path tuples with
these lengths and endpoints. In the common orthonormal count-sum basis,
the coordinate of the full physical vector is

 f_{delta,sigma,z}(theta)[n]
       =3^(-B/2) sqrt(N_z(n)) prod_e q_{delta,sigma,e}(theta)^(n_e/2).
                                                               (5)

This is a common isometry, NOT an extra physical count measurement.
All word coherence is retained. The label space for the null is the
direct sum of the two Haar circles, with their square-root half masses.
The ranges from those two circles occupy the SAME physical sector.
Let U_z,V_z be the corresponding synthesis maps, and

 A_z=U_z^*U_z, C_z=V_z^*V_z, D_z=U_z^*V_z,
 u_n=U_z^*e_n, v_n=V_z^*e_n, a_n=||u_n||^2, b_n=||v_n||^2.

The maps have finite rank even though the label spaces are continuous.
In particular D_z=sum_n u_n v_n^*, with its full complex phase.

Partition counts into fibres f by the THREE loops and THREE unordered
off-diagonal totals. In the masked problem also keep the SAME mask
epsilon; in the unpinched problem there is no mask restriction. Set

 M_f=sum_{m in f}N_z(m), r_n=N_z(n)/M_f.

The alternative is symmetric at each SAME physical angle. Its row
functions in a fibre are therefore proportional to sqrt(N_z(n)). If
g_f=sum_{n in f}sqrt(r_n)e_n, then v_n=sqrt(r_n)w_f, where
w_f=V_z^*g_f and C_z=sum_f w_fw_f^*. Also A_z=sum_nu_nu_n^*.
Consequently for every t>0,

 W_t(u_n v_n^*)
  =t [u_n^*(A_z+tI)^(-1)u_n]
      [v_n^*(C_z+tI)^(-1)v_n]
  <=t min(1,a_n/t) min(r_n,b_n/t)
  <=min(b_n,a_n r_n).                                    (6)

Both own-class spectral projections commute with their respective
resolvents and contract this Hilbert norm. For any count subset S,
triangle inequality and Cauchy--Schwarz give

 W_t(sum_{n in S}u_nv_n^*)
       <= |S| sum_{n in S}min(b_n,a_nr_n).                (7)

No positivity after a Fourier or spectral filter is used.

For the coefficient problem replace (5) by

 sqrt(alpha_epsilon) 3^(-B/2) sqrt(N_z(n))
                    prod_e q_e(theta)^((n_e-epsilon_e)/2),
 n=epsilon mod 2.                                      (8)

In each fibre the additional function prod q_e^(-epsilon_e/2) is
COMMON to all its rows. Thus (6)-(7) remain exact, including after
the original Fourier column deletions. Fourier extraction is a linear
map on the row functions, so it preserves their proportionality. Null
orientations are never declared orthogonal physical sectors or replaced
by a blockwise reversal on an open tuple.

3. A legal fibre allocation for EVERY sparse length pattern

Use the incidence convention div n=incoming counts minus outgoing
counts. Every realizable count has

 div n=sum_b(e_{i_b}-e_{j_b}), ||div(n/T)||_1<=2B/T.       (9)

Let tau=n/T and sigma=(tau+tau^T)/2. Write H for conditional entropy,

 H(tau)=-sum_ij tau_ij log(tau_ij/tau_j), tau_j=sum_i tau_ij.

The following purely combinatorial assertion is the missing legal-
pattern input. It applies either without a mask or with a fixed mask.

ALLOCATION LEMMA. Fix c>0. For all sufficiently large T/B, if n is
realizable and n_ij>=cT for all nine entries, then its SAME fibre has

 log M_f >= T H(sigma)-eta_c(T,B),
 eta_c(T,B)<=C_c [sqrt(TB)+B+B log(1+T/B)].              (10)

In the masked version every count used on the right is congruent to
the original n mod 2. There is no reset of parity at a true boundary.
All prescribed starts, ends and lengths are retained exactly.

PROOF. Put L=floor(sqrt(T/B)). Call lengths <L short, and choose ONE
actual realizing path tuple for n. Retain its actual path in each short
block. Its total length S satisfies S<=BL<=sqrt(TB). There is at least
one long block when T/B is large. The retained short paths preserve
their original endpoints, counts and, when relevant, individual masks.

First construct a bounded reservation m_b in each long block. In the
unmasked case reserve its single edge j_b->i_b when these are distinct,
and reserve zero edges when they coincide. This has the required
divergence and length at most one.

In the masked case let epsilon_b be the count parity of that block in
the chosen realizing tuple, and beta_b=e_{i_b}-e_{j_b}. Regard epsilon_b
as a 0/1 integer matrix. The vector

 delta_b=(beta_b-div epsilon_b)/2

is integral and has zero sum. Because there are three vertices, each
component of div epsilon_b lies in [-2,2]. Parity then implies every
component of delta_b lies in {-1,0,1}, so its positive mass is at most
one. If delta_b is nonzero, add TWO copies of the edge from its negative
vertex to its positive vertex to epsilon_b. Otherwise add nothing.
The resulting m_b is nonnegative, has divergence beta_b, equals
epsilon_b modulo two, and has length at most 11. It need not by itself
be connected. Its length has the SAME parity as ell_b.

Let s be the sum of the retained short counts. The residual
n-s-sum_long m_b is balanced. In the masked case it is even. All its
entries are still >=cT/2 eventually, because S+11B=o(T). In the
unmasked case put h=1; in the masked case put h=2. Divide this residual
by h to obtain a balanced integer matrix R. For a balanced three-
vertex matrix the three consistently oriented differences

 R_10-R_01=R_21-R_12=R_02-R_20=d

coincide. Thus all three unordered pair totals have the SAME parity d.
If d is odd, add h copies of the directed triangle 0->1->2->0 to the
reservation of one long block and subtract them from the residual.
If d is even, do nothing. The remaining residual is nonnegative and
balanced, and all its unordered totals are divisible by 2h. No choice
of local even masks has been imposed: the actual short masks and the
reserved long masks sum to the original global mask.

Let m_b now include this possible triangle. In the masked case
|m_b|<=17, and in the unmasked case |m_b|<=4. For each unordered edge
e={i,j} define Q_e as its residual total divided by 2h. Define G_i as
the residual loop count at i divided by h. The remaining number of
length units in long block b is

 h_b=(ell_b-|m_b|)/h, H_*=sum_long h_b,
 H_*=2 sum_e Q_e+sum_i G_i.

All these are integers. The h_b are positive eventually. Their total
length is T-S-sum|m_b|. Each Q_e and G_i is bounded below by a fixed
positive multiple of T; moreover G=sum_i G_i is a fixed positive
fraction of H_*, since the original loops were dense.

For each e independently distribute Q_e among the long blocks by
floors plus unit increments in fractional cells, giving integers Q_be
with exact column sum Q_e and

 |Q_be-h_b Q_e/H_*|<1.

Set R_b=h_b-2sum_e Q_be. These are integer loop capacities. They sum
to G, and |R_b-h_b G/H_*|<6. Hence R_b>=0 once L is sufficiently
large. Round the fractional loop table R_b G_i/G to an integer table
G_bi with EXACT row sums R_b and column sums G_i, each cell changing
by less than one. To justify this rounding, floor the table; its
fractional parts are a feasible bipartite flow for the integral row
and column deficits, with unit capacities on strictly fractional
cells. Integral max flow supplies the required 0/1 increments.
Consequently

 |G_bi-h_b G_i/H_*|<7.

Fill block b with h Q_be copies in EACH direction of e, and h G_bi
loops at i, in addition to m_b. The resulting integer counts n'_b
have exactly length ell_b and divergence beta_b. Every entry is at
least c' ell_b for a c'>0 depending only on c, once L is large. Thus
the directed graph is connected and admits an Euler trail from its
prescribed j_b to its prescribed i_b. In the masked case the added
counts are even, so n'_b retains epsilon_b. Together with the short
paths, their aggregate n' has EXACTLY the original loops and unordered
totals, and EXACTLY the original global mask when imposed. It belongs
to the required fibre at the ORIGINAL endpoints and lengths.

Here are quantitative error controls to make the entropy step explicit.
The reservation has total size O(B), the short counts size S, and
rounding each long block changes its target proportional residual
table by O(1) in l1. Removing mass at most S+17B, symmetrizing the
residual and renormalizing changes sigma by O((S+B)/T). Therefore

 sum_long ||n'_b-ell_b sigma||_1 <= C_c(S+B).

Both sigma and the connecting segments to n'_b/ell_b have all entries
bounded below by a fixed positive constant depending only on c.
The entropy derivative is log(tau_j/tau_ij), bounded on this region.
Also H(sigma)<=log3. It follows that

 sum_long ell_b H(n'_b/ell_b)
                >= T H(sigma)-C_c(S+B).                (11)

For completeness, actual Euler multiplicities supply the needed
exponential count, not just one Euler word. At each vertex order its
outgoing multiset as a destination queue. At every vertex other than
the prescribed final vertex, reserve its LAST exit to be the direct
edge to that final vertex. The fraction of queues satisfying both
reservations is at least (c')^2. The queue walk from the prescribed
start can stop only at the prescribed final vertex. If it stopped
before exhausting all edges, some nonempty residual queue would still
contain its reserved last edge into that exhausted final vertex;
residual balance gives a contradiction. Thus the walk exhausts every
queue. Different queue systems give different words. The usual
multinomial type bounds give, for each long block,

 N_{i_b,j_b}(n'_b)
   >= (c')^2 (ell_b+1)^(-9)
                          exp[ell_b H(n'_b/ell_b)].

Multiplying these independent WORD COUNTS, using the single fixed short
word in each short block, gives a lower bound on N_z(n'), hence on M_f.
Finally sum_long log(ell_b+1)<=B log(1+T/B) by concavity (or by adding
the other positive lengths before applying concavity). Insert (11)
and S<=sqrt(TB). This proves (10). This is a count argument; it does
not resample a frame, change a stationary boundary factor, or prepare
additional physical blocks. QED.

The elementary queue injection in the other direction works also for
arbitrary endpoints: concatenate the outgoing queues in TRUE block
order, and reconstruct each path using its prescribed start and length.
Thus N_z(n)<=prod_j n_j!/prod_i n_ij!<=exp[T H(tau)]. Together with
(10), for every dense retained count,

 r_n <= exp[-T(H(sigma)-H(tau))+eta_c(T,B)].              (12)

For an explicit check on the O_c estimates in the allocation proof, let
M=S+sum_long|m_b|<=S+17B and N=T-M. Let V be the symmetrized residual
count table divided by N. Since it is obtained by symmetrizing after
removing a nonnegative table of mass M,
||V-sigma||_1<=2M/T. In each long block the off-diagonal rounding
changes at most six entries by less than h, and loop rounding changes
three entries by less than 7h; hence its added table differs from
(ell_b-|m_b|)V by at most 27h in l1. Including the reservation gives
||n'_b-ell_b V||_1<=27h+2|m_b|. Sum these inequalities and then use
sum_long ell_b<=T to obtain the asserted C_c(S+B) bound. Also
V_ij>=c/4 eventually, while h_b->infinity uniformly over long blocks;
the bounded rounding errors therefore give n'_{b,ij}/ell_b>=c/8
eventually, after a further harmless decrease of this constant. These
are fixed positive bounds depending only on c and justify the entropy
Lipschitz and last-exit constants uniformly in all roots and lengths.

4. Transfer of the balanced-flow certificate, with the imbalance paid

Use exactly I_0,I_1,J of II (119.6), defined on ALL probability matrices
by the same formulas; each hypothesis angle still optimizes separately
but stays common to all true blocks. The queue upper bound and (5) give

 a_n<=3^(-B)exp[-T I_0(tau)],
 b_n<=3^(-B)exp[-T I_1(tau)].                            (13)

For coefficient rows (8), alpha_epsilon/prod q_e^epsilon_e<=1,
so the same inequalities hold before column deletion, and the original
column deletions only contract row norms. No angular Fourier index is
substituted for an eigenvalue.

If J(tau)<E=E_pair(1), Pinsker applied at an alternative minimizer gives

 ||tau_ij-tau_j N_ij||_1 < sqrt(2E) <1/90.

Here E<=158/3110321<1/18000 is the pinned original pair bracket.
From (9), the incoming marginal differs from the outgoing marginal by
at most 2B/T in l1. Since N_ij>=8/25, every outgoing marginal obeys

 tau_j >=8/25-1/90-2B/T.

It follows that every entry obeys

 tau_ij >=(8/25)(8/25-1/90-2B/T)-1/90>2/25

eventually along EVERY specified B=o(T) sequence. Thus the allocation
lemma applies to all retained J<E counts, uniformly with c=2/25.

Define on the compact simplex

 K_0(tau)=D(tau||tau^s), tau^s=(tau+tau^T)/2,
 F_*(tau)=max{I_1(tau), I_0(tau)+H(tau^s)-H(tau)}.

All these functions are continuous, including at zero entries: the
transition entries have a fixed positive lower bound, x log x extends
continuously, and D(tau||tau^s) has no singularity since tau^s>=tau/2.
On balanced matrices H(tau^s)-H(tau)=K_0(tau). On unbalanced matrices
the correction is exactly

 H(tau^s)-H(tau)-K_0(tau)
    = entropy(outgoing marginal tau)
                        -entropy(marginal tau^s).       (14)

It must not be silently omitted. It tends uniformly to zero as the
imbalance tends to zero. Alternatively continuity of F_* alone suffices.

The credited pointwise certificate of II Theorem 120.3 states, for
EVERY balanced probability flow, including its boundary,

 max{I_1,I_0+K_0}>beta=1/40000.                          (15)

This is the only numerical entropy supplier used here. Its proof in
the pin uses the literal original q chart, both null orientations,
relative-entropy duality with alpha=1/250, z_0=1/500, and a nonnormal
Perron Schur bound. In particular it supplies the exact positive margin

 delta_*-beta=1322958517/29550937500000000>0,
 delta_*=740096396017/29550937500000000.

There is no extrapolation of sampled angular minima in (15). By
compactness, (9), (14), and (15), there is a modulus omega(x)->0 such
that ALL realized counts on these supplies satisfy

 F_*(tau)>=beta-omega(B/T).                              (16)

One can obtain the modulus by taking the infimum over matrices of
imbalance <=2x. Any sequence violating this assertion has a convergent
subsequence to a balanced matrix, contradicting (15). This pays for
ordered open endpoints rather than asserting that their flows balance.

For J<E, (6), (12), (13), and (16) imply, simultaneously for every ridge,

 W_t(u_nv_n^*)
   <=3^(-B) exp[-beta T+T omega(B/T)+eta_{2/25}(T,B)].    (17)

For J>=E use the weaker, unconditional consequence of (6),
W_t(u_nv_n^*)<=min(a_n,b_n)<=3^(-B)e^(-ET).
There are at most binom(T+8,8)<=(T+1)^9 counts per sector. Apply (7)
to ALL counts, using a common upper bound for their individual norms.
Sum the squared sector norms over 9^B endpoints, and, when present,
at most 512 masks. The resulting bound is

 sup_{t>0} sum W_t(D)
 <=512*3^B (T+1)^18
       {exp[-beta T+T omega(B/T)+eta_{2/25}(T,B)]+e^(-ET)}
 =exp[-beta T+o(T)].                                    (18)

The factor 512 may be omitted in the unpinched case. Every error term
depends only on T,B, and tends to o(T) on the specified sequence.
In particular B log(1+T/B)=o(T) even when B log T is not o(T).
All ridges use this ONE remainder. Both class cuts contract the same
weighted Hilbert norm, proving the assertion about the true low/low
cuts. Different endpoint and mask sectors are summed as squared
orthogonal-sector norms, never as a coherent endpoint source.

5. From the exact unpinched source to the actual joint physical test

Apply (18) to U_z,V_z of (5), without a mask instrument or column
deletion. In positive singular bases write

 (D_z)_ab=sqrt(lambda_a mu_b)<a,b>.

All zero label modes have zero source. Put

 mathcal W(t)=sum_z t sum_ab |(D_z)_ab|^2/
                                      ((lambda_a+t)(mu_b+t)).

For positive lambda,mu, x=lambda+mu,

 1/x=integral_0^infinity dt/(x+t)^2
       <=integral_0^infinity dt/((lambda+t)(mu+t)).

Thus, by finite nonnegative summation,

 K_H <= integral_0^infinity mathcal W(t) dt/t.            (19)

This inequality retains the exact ORIGINAL Sylvester denominator. It
does not replace the joint resolvent by the two separate class inverses.
The two-resolvent estimate is only an upper-bounding route to K_H;
the physical test and its error comparison use the full joint Gram.

The shared physical count subspace has dimension
D_T<=9^B binom(T+8,8)=exp[o(T)]. The actual class overlap matrix is a
contraction, so mathcal W(t)<=D_T t. Also mathcal W(t)<=Z_T/t where
Z_T=Tr(A_H C_H). The original positive transfer bound gives

 Z_T<=(79/72)^(2B) exp(-ET).

For clarity its proof uses G_ij=sqrt(M_ijN_ij), positive Perron vector
x with max x/min x<=79/72, and each entry of G^ell bounded by
(79/72)rho(G)^ell. The stationary factors 3^(-2B) cancel the 9^B
endpoint count when summing squared fixed-pair overlaps. Integrate
the original independent Haar frames and use rho(G)^(2T)<=e^(-ET).

Take p=exp(-ET). The low, middle and high pieces of (19) are bounded by

 integral_0^p mathcal W(t)dt/t <=D_T p,
 integral_p^1 mathcal W(t)dt/t <=ET sup_t mathcal W(t),
 integral_1^infinity mathcal W(t)dt/t <=Z_T.

Equation (18) and beta<E prove (1)'s K_H bound.

The ACTUAL joint square-root effect in (1) has Haar Bayes error at most
4K_H, by base Proposition 14.1. Its proof uses the off-diagonal block
of sqrt([[U^*U,U^*V],[V^*U,V^*V]]), retaining all cross feedback and
orientation interactions. The pointwise full-Haar Loewner comparison
rho_M<=C(T+1) A_H, rho_N<=C(T+1) C_H from that same proposition
transfers the SAME test to both full continuous physical classes.
Their worst classwise errors are at most 8C(T+1)K_H. This proves (1),
and all objects are real in the physical basis. These are both-sided
O(2) suprema, not a test depending on a specified minimizing pair.

For any independent priors pi, evaluate this SAME test on their
original mixtures. The any-effect inequality gives K_pi<=2R_pi(test),
and the scalar inequality (x-q)^2>=0 gives

 F_pi(q)<=q K_pi/4<=q R_pi(test)/2.

The uniform worst-class bound already proved yields (3), including
supply-dependent priors and every common floor q>0 simultaneously.

Finally the full-edge benchmark C_E(1) for B=o(T) is the one in base
Section 57.1: the coefficient is the product of the TRUE stationary
block contractions of q_0^s q_1^(1-s), with log equal to T log rho+O(B).
The physical net likelihood argument and the tilted variance converse
there prove its minimax interpretation. The exact rational estimate
in base Section 58 proves C_E(1)<1/43000. No new floating estimate is
needed for the strict inequality (2). This completes the proof.

6. Exact scope and remaining small-s problem

The allocation is new mathematical input for ALL endpoints and ALL
realizable masks; it includes odd true lengths and arbitrarily many
true singleton blocks, provided only their number is o(T). The proof
does not require a large block of length Omega(T), nor B log T=o(T).
It retains actual path counts, the original stationary factor once per
true block, and a single common angle under each hypothesis.

The beta energy is a full source upper bound and yields a concrete
physical testing exponent. It is stronger in endpoint and physical-
test scope than the closed/even good-source beta bound in II Section
120, and it supplies an explicit guarantee larger than the earlier
full-edge upper bound. It is NOT claimed to be the first qualitative
strict coherent gain, an exact optimal rate, or a slower-than-E_pair
physical obstruction.

In particular the still missing assertion F_pi(e^(-sT))<=
exp[-(E_pair(1)+s)T+o(T)] is NOT proved on its unresolved interval.
This argument yields beta+s there. The exponentially small spectrum
below III Section 121's polynomial slice remains uncontrolled at rate
E_pair. No change of model, physical dimension, radius, original parent,
prior quantifier, mask, Fourier cutoff, or denominator has been used to
claim that stronger conclusion.

This is an ordinary analytic proof using the stated pinned suppliers.
The accompanying exact integer checks test the new reservation and
allocation algebra on finite legal fixtures; they do not substitute
for the all-length proof or certify an asymptotic spectrum. No Lean,
external review, official acceptance, Oracle, repository mutation,
additional worktree, external messages or dispatch was used.
```

$\square$

## 124. Provenance and scope

Continuation II §120 supplies the balanced-flow coefficient certificate. Sections 121–122 supply a source-bearing low-band slice. The new allocation covers arbitrary prescribed true endpoints and every realizable mask, including odd lengths and short blocks. The result addresses the original nine-tensor model and both continuous frame classes. The exact minimax exponent and the full small-$s$ bound at $E_{\rm pair}(1)+s$ remain open. [Requests #1241](https://github.com/the-omega-institute/trureturing-requests/issues/1241)

mps/proof.txt SHA-256 `f3348a5ef15a94fa42760ac7d2693497318038d439f48f43fb1241e458168803`.

mps-audit/audit.txt SHA-256 `ae5ac91984b362ad40c710de09d5f9a70489c8fbf928f839040b52ec229905ea`.

## 追加锚（本行以下为增补区）
