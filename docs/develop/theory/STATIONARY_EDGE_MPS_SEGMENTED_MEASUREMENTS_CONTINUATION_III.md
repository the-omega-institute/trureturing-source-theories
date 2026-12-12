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
