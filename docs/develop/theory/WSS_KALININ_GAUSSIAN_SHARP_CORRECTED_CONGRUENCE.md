# Sharp correction of Kalinin's Gaussian higher-power conjecture: exact all-exponent classification and optimal bound 29/25

## Primary problem and priority

Nikita Kalinin, *Wolstenholme's theorem over Gaussian integers*, arXiv:2504.07978v1, 30 March 2025, §3 Conjecture 1, equation (5), [PDF page 6](https://arxiv.org/pdf/2504.07978v1#page=6), journal DOI [10.7169/facm/250713-21-7](https://doi.org/10.7169/facm/250713-21-7), asks for a universal congruence of inverse-power sums. The paragraph immediately after the display explicitly suggests that a lower bound of the form p > c k for an absolute constant c may be necessary. The literal all-k claim has already been refuted and is **not** counted here as another first solution.

In particular the protected library's prior exact result, normal merge #45466 on 19 Dec 2026, at [problem page](https://the-omega-institute.github.io/trureturing-mdbook/Problems/kalinin-2025-gaussian-higher-power-congruence-refutation.html), explicitly certifies the counterexample p=29, k=25, residue 634114+73167i modulo 29^4. Its last section expressly leaves the absolute-constant restriction separate. The present theorem answers that remaining question quantitatively and gives an exact necessary-and-sufficient condition for every exponent and prime, not a second counterexample presented as a new conjecture.

Priority exclusions: the same paper's Conjecture 2 is already solved by Bo Jiang and Zhi-Wei Sun, *On p-adic congruences involving √d*, [arXiv:2504.12242v1, Theorem 1.1](https://arxiv.org/pdf/2504.12242v1#page=2), 16 April 2025; this theorem includes the full split and inert characteristic polynomials, and is already indexed in [protected library](https://the-omega-institute.github.io/trureturing-mdbook/Library/Algebra/jiangsun2025padic.html). The intended inert-prime Conjecture 3 is already solved more strongly by Kevin Calderon, *Ljunggren–Jacobsthal and Bailey-Type Congruences for Rectangular Gaussian Binomial Coefficients*, [arXiv:2608.00347v1](https://arxiv.org/abs/2608.00347), Theorem 1.2, 31 July 2026. Neither is a new first-solve claim here. Nikita Kalinin and Faith Shadow Zottor, [arXiv:2602.00206](https://arxiv.org/abs/2602.00206), analyzes centered Gaussian **positive** power sums and specific high-depth Bernoulli-controlled valuations; this is related prior methodology, not the inverse-power arbitrary-k criterion.

The exact title, DOI, arXiv identifier, authors, citations and theorem terms were searched, including the protected published note, latest primary papers, MathDB entry 367972, and related public registries. The bounded search identified the prior original refutation and the above two prior solutions; it did not locate the exact all-(p,k) classification or optimal constant result below. Mathematical proof and bounded priority remain distinct; this result should not be counted a second time as the already refuted literal conjecture. No claim of absolute publication priority is made.

## Statement

Let p be an odd rational prime, k≥1 an integer, and work in the localized Gaussian ring R=Z_(p)[i], where i²=−1 and every rational integer coprime to p is invertible. Define

    U_p={a+bi : 1≤a,b≤p−1, p∤a²+b²},
    S_p(k)=sum_{z in U_p} z^(−k).

Every summand is defined because z inverse equals conjugate(z)/(a²+b²). Set

    t = 3 − ((k−1) mod 4) in {0,1,2,3},
    J = k+t = 4 ceil(k/4),
    w = p(1+i)/2.

Kalinin's exponent of divisibility is exactly m=t+1. Define the ordinary integer

    C_p(J) = 0                              if (p−1) does not divide J,
             3                              if (p−1) divides J and p≡1 mod4,
             2 − 1_{p²−1 divides J}          if (p−1) divides J and p≡3 mod4.

Then, for every odd p and every k≥1, the following exact residue formula holds in R:

    S_p(k) ≡ (−1)^t binom(J−1,t) w^t C_p(J) (mod p^(t+1)).       (A)

Consequently, for all p>3 (in particular all original p>17),

    S_p(k) ≡ 0 mod p^(t+1)
        iff (p−1) does not divide J OR p divides binom(J−1,t).   (B)

When neither condition holds the valuation, in the coordinate-wise sense of divisibility by the rational prime p, is exactly t. Formula (A) itself also covers p=3, with its coefficient C_p taken literally.

Furthermore, among real constants c such that the original congruence holds for every prime p>17 and every k≥1 satisfying p>c k, the smallest is

    c = 29/25.                                                  (C)

This is a theorem for the entire original prime and exponent range under the precise extra bound suggested by the author, and the optimal bound is sharp.

## Proof: exact centered fourfold symmetry

Put V={v=z−w : z∈U_p}. Every v is a unit of R because modulo p it equals z, and its norm is a rational p-unit. The map v↦iv permutes V: for z=a+bi, the new original point w+i(z−w)=(p−b)+ai lies in the literal square 1..p−1 in each coordinate. Its norm is a²+b² modulo p. Thus both domain boundaries and the unit filter are preserved. This is an exact rotation about the square center, not a rotation of an approximating residue lattice.

Write M_l=sum_{v∈V}v^(−l) for l≥1. Rotating shows M_l=i^(−l)M_l. If 4 does not divide l, the factor 1−i^(−l) is a unit in R: it equals 2 or 1±i, whose norms are 4 or 2. Hence M_l=0 exactly, not merely mod p. This applies without distinguishing split and inert primes.

Now z=v+w and w∈pR. The formal binomial series for a negative integral exponent, reduced modulo w^(t+1), gives

    (v+w)^(−k) ≡ sum_{j=0}^t (−1)^j binom(k+j−1,j) w^j v^(−k−j)
                   (mod p^(t+1)).

One can obtain this finite congruence algebraically by multiplying by the unit (1+w/v)^k; its omitted terms have at least t+1 factors of w/v. No convergence assumption, factorial denominator inversion or prime-size restriction on k is needed. Upon summing over V, every term j<t vanishes exactly because 4∤(k+j). By choice of t the unique surviving candidate has k+t=J divisible by 4. Thus

    S_p(k) ≡ (−1)^t binom(J−1,t) w^t M_J (mod p^(t+1)).         (D)

Only M_J modulo p is needed. Since v≡z mod p and the units are invertible, M_J≡sum_{z∈U_p} z^(−J) mod p.

## Exact evaluation of the surviving modular power sum

In the inert case p≡3 mod4, identify R/pR with F_{p²}, using its element i of order four. The admitted residue set U_p is all nonzero field elements with both coordinates nonzero, i.e. F_{p²}^× with the two disjoint axes F_p^× and iF_p^× removed. The sum over the full multiplicative group of order p²−1 is −1 if p²−1 divides J and 0 otherwise, by the finite-field geometric progression. The sum on each axis is −1 if p−1 divides J and zero otherwise, because i^(−J)=1. Subtracting both axes gives exactly the inert value C_p(J) above.

In the split case p≡1 mod4, identify R/pR with F_p×F_p by the two evaluations i↦±r for a square root r of −1. The full units are pairs of nonzero field values; each fixed nonzero value in either component occurs p−1 times. The sum of inverse J-th powers in either component is therefore (p−1)(−1)=1 when p−1 divides J and zero otherwise. The two axes are disjoint subsets of this unit set because their coordinates are nonzero in both projections. Each axis contributes −1 in either projection if p−1 divides J, and zero otherwise. Removal gives 3 in both components if p−1 divides J, and zero otherwise, exactly the scalar C_p(J). This full-group-minus-axes argument is consistent with the already published Jiang–Sun characteristic-polynomial result.

Substitute into (D) to prove (A). Since w^t=p^t((1+i)/2)^t and (1+i)/2 is a unit with norm 1/2, the residue vanishes modulo p^(t+1) exactly when p divides the rational integer binom(J−1,t) C_p(J). For p>3 the nonzero alternatives for C_p(J) are 1, 2 or 3, all p-units. This proves (B), and nonzero normalized residue shows the exact valuation t in all failing cases. The original condition p>17 is more than enough; no assertion about vanishing beyond the specified modulus is needed.

## Optimal absolute constant for the original p>17 range

If a split prime p>17 fails the proposed divisibility, then p−1 divides J. Therefore J≥p−1 and k≥J−3≥p−4. The smallest split prime in this range is 29, so

    p/k ≤ p/(p−4) ≤ 29/25,

where the last ratio decreases with p>4. If an inert prime p>17 fails, then p−1 divides J and 4 divides J. Since p−1≡2 mod4, their least positive common multiple is 2(p−1), giving k≥2p−5 and p/k≤p/(2p−5)<1. In either case p>29k/25 is impossible at a failed pair. Hence c=29/25 works.

For sharpness take p=29 and k=25. Then t=3, J=28, C_p(J)=3, and binom(27,3)≡−4 mod29, so this pair fails by (B). It satisfies p>c k for every c<29/25. The strict inequality at c=29/25 excludes this precise boundary case, as it should. Thus no smaller constant works.

There is an infinite parametric family of failures along split primes p>17 with k=p−4: here t=3 and C=3, while binom(p−2,3)≡−4 mod p. The proof of optimality does not require an assertion on prime distribution; the explicit p29 case suffices. The exact residue from (A) at this pair is 634114+73167i modulo 707281, matching the previously kernel-certified protected witness. At p=19,k=36 the inert residue is 2 modulo 19, an elementary independent check, not a new first-solve KPI.

## Evidence and boundaries

The accompanying JavaScript replay uses exact BigInt modular Gaussian inverse arithmetic, compares the original inverse-power sum against (A) and criterion (B), and tests the sharp bound and protected witness. Output: PASS, 1,654 (p,k) panels, 1,662,736 direct term summations, 313 failed literal conjecture instances (178 split, 135 inert), including 294 large-exponent panels around p²−1, p(p−1), and 2p(p−1). This replay is supplemental to the all-domain proof.

This result completes the previously unresolved absolute-constant question and classifies the exact original target congruence, but does not compute arbitrary higher valuations in the affirmative cases; those may depend on deeper arithmetic. It is not a claim of a WSS existence theorem. The written proof is exact; no native Lean formalization or independent approval is claimed in this draft.

Source-version limitation: arXiv:2504.07978v1 is the directly verified public text, and the protected December problem page quotes its exact scope. The journal DOI is indexed but its publisher full text could not be retrieved through the available search interface; no assertion that an inaccessible journal revision retains precisely the same wording is made.
