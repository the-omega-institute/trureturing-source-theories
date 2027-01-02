# Appendix: logarithmic and harmonic prime-density consequences of the fourth-power Fibonacci determinant budget

This appendix belongs to the single fourth-power Fibonacci WSS dossier. Assume validation of the preceding actual p^4 lattice-division theorem and its exact integral, giving updated protected conservative W-weight budget
 C=9041783/3640000.
The logarithmic averaging method is explicitly PRIOR: Ogarko, More than one third of primes are non-Wieferich, arXiv:2612.36233v2, Theorem1.2, Remark1.3, §7.2 and §7.5 (https://arxiv.org/html/2612.36233v2) applies the corresponding scale average to BASE-2 Wieferich primes and then harmonic partial summation. We do not claim that invention. The new contribution here is the Fibonacci-specific quantitative application using the additional p^4 budget, including both split/inert class estimates and uniform wide multiplicative window form. No new standalone PR/KPI, no new ordinary-density claim beyond the preceding main theorem, no WSS existence or nonexistence claim.

## A1. Results with exact normalization

Let W denote WSS primes p>5 and N their complement among primes (finitely many exceptional convention choices irrelevant). Let C_class be either all rational primes, the split class in Q(sqrt5), or its inert class. Write delta_class=1 for all primes and =1/2 for either split or inert. Put
 I_class=34/9 for all primes, and =16/3 for either split or inert,
 eta_class=1−C/(delta_class I_class).
Then
 eta_all=42383953/123760000 > 0.34246,
 eta_split=eta_inert=1994651/29120000 > 0.06849.
In particular
 liminf_{X→infinity} [sum_{p<=X,p∈N∩C_class} (log p)/p]/[delta_class log X] >= eta_class,
 liminf_{X→infinity} [sum_{p<=X,p∈N∩C_class} 1/p]/[delta_class log log X] >= eta_class.
These are lower weighted and lower conventional logarithmic densities relative to prime class; not lower ordinary counting density. Strong uniform window version: as X→infinity and Y/X→infinity (joint limit over all real X<Y satisfying both), both
 liminf [sum_{X<=p<=Y,p∈N∩C_class} (log p)/p]/[sum_{X<=p<=Y,p∈C_class} (log p)/p] >= eta_class,
 liminf [sum_{X<=p<=Y,p∈N∩C_class} 1/p]/[sum_{X<=p<=Y,p∈C_class} 1/p] >= eta_class.
No relation constraining Y/X to a fixed power of X is needed; ratio tending infinity suffices even when log log Y−log log X tends zero. This is compatible with, but different from, the already protected fixed-ratio local windows.

## A2. Actual scale budget on all sufficiently large real scales

For all primes use q=(q1+q2)/2, nonnegative compactly supported piecewise affine on [alpha,beta]=[4/3,15], integral 34/9 (protected #2188 profile and prior local-window theorem). The preceding p^4 proof gives, for all legal L multiples of3 tending infinity,
 (1/L) sum_{p∈W} q(p/L) log p <= C+o(1).
For a chosen split/inert class, use the one actual individual determinant assigning shape1 to that class; its unconditional G budget less common b, dyadic, all reflection, and partial clearing gives the SAME C. Drop the other class's nonnegative W-only profile to get
 (1/L) sum_{p∈W∩C_class} q1(p/L) log p <= C+o(1).
Here q1 nonnegative support [4/3,15], integral 16/3; this is a truly individual matrix bound, not an unjustified estimate on a class extracted from the averaged matrix. The PNT class weight delta_class enters comparison to the all-prime class measure only, not W budget. Both q and q1 are globally Lipschitz when extended by zero outside support, with endpoints zero.

Extend either inequality to real L→infinity uniformly by replacing L by nearest positive multiple L' of3, |L−L'|<=3. For p in support of either term, p<=beta max(L,L')=O(L). The difference q(p/L)−q(p/L') is O(1/L) from Lipschitz continuity, uniformly in p; and sum_{p<=O(L)} log p=O(L) by PNT. Dividing by L, this error is O(1/L); changing the outer coefficient from 1/L to 1/L' has likewise error O(1/L). Same for q1 and any prime subset. Thus for every epsilon>0 there exists L0(epsilon) such that the applicable inequality with C+epsilon holds at EVERY real L>=L0, not merely a subsequence. This is the only all-scale requirement for the averaging argument.

## A3. Scale average yields uniform logarithmic-weight window estimate

Use common notation Q for the chosen q or q1, I=int_alpha^beta Q(x) dx, delta for delta_class, and W_A = W∩C_class. For any X>=beta L0(epsilon), Y>=X, integrate the actual inequality against dL/L over [X/beta, Y/alpha]. The interval nonempty and every L>=L0. Terms nonnegative; Tonelli (indeed finitely many primes per bounded integration interval) yields
 sum_{p∈W_A, X<=p<=Y} log p * int_{X/beta}^{Y/alpha} Q(p/L) dL/L²
 <= (C+epsilon) [log(Y/X)+log(beta/alpha)].
For EVERY p∈[X,Y], the integral is FULL kernel mass divided by p, since substitution t=p/L gives dL/L²=−dt/p and image [alpha*p/Y,beta*p/X] contains [alpha,beta]. Consequently, writing s=(C+epsilon)/I and K=s log(beta/alpha),
 A_X(Y):=sum_{p∈W_A,X<=p<=Y} (log p)/p <= s log(Y/X)+K.
The bound holds simultaneously for all Y>=X>=beta L0, with K independent of X,Y, exact support boundary constant beta/alpha=45/4. There is no need to ignore weighted contributions from prime boundary strips, and no assumption of asymptotic WSS density.

For all class primes, theta_class(t)=sum_{p<=t,p∈C_class} log p = delta t+o(t) by ordinary PNT or fixed-modulus PNT/AP. For any epsilon'>0, for all sufficiently large X the error |theta_class(t)−delta t|<=epsilon' t uniformly for t>=X (same bound at X− by a negligible jump). Partial summation on [X,Y] therefore gives
 T_class(X,Y):=sum_{p∈C_class,X<=p<=Y} (log p)/p
 = delta log(Y/X)+O(epsilon' [1+log(Y/X)]).
This follows by integrating dtheta_class(t)/t: boundary errors at most 2epsilon' plus integral epsilon' log(Y/X), and endpoint prime changes O(log X/X). Uniform as X→infinity. In particular if log(Y/X)→infinity, T_class/(delta log(Y/X))→1, and previous bound implies
 limsup A_X(Y)/T_class(X,Y) <= C/(delta I)
by first X,Y in the joint limit, then epsilon,epsilon'→0. The complement yields the claimed uniform weighted lower eta. Fixing X large depending on epsilon and letting Y→infinity, contributions of finitely many smaller p are O(1); ordinary all-prime-class asymptotic delta log Y follows by same PNT partial summation, yielding the all-X weighted lower statement. We do not require either prime measure to have a density limit.

## A4. Harmonic weights by exact all-X Abel summation

For Y>=X>1 let A_X(t) from §A3. Exact Stieltjes/Abel summation (use left endpoint mass included by taking X^−) gives
 B_X(Y):=sum_{p∈W_A, X<=p<=Y} 1/p
 = A_X(Y)/log Y + int_X^Y A_X(t) dt/[t (log t)^2].
The previous upper bound holds for EVERY t>=X; inserting it gives
 B_X(Y) <= s log(log Y/log X) + K/log X.
Indeed the function of t, log(t/X), vanishes at X; its boundary term divided by log Y plus the integral equals int_X^Y dt/(t log t)=log(log Y/log X) by integration by parts. The constant K contributes K/log Y+K(1/log X−1/log Y)=K/log X. This is an exact uniform upper bound, not an inference from cumulative weighted densities applied to a possibly narrow interval.

For unrestricted class primes, partial summation of theta_class against 1/(t log t), with |theta_class(t)−delta t|<=epsilon' t uniformly for t>=X, gives
 H_class(X,Y):=sum_{p∈C_class,X<=p<=Y} 1/p
 = delta log(log Y/log X) + O(epsilon' [log(log Y/log X)+1/log X]).
To see this, differentiate 1/(t log t), absolute derivative (log t+1)/(t²(log t)^2); multiplying by error bound epsilon' t and integrating gives epsilon'[log(log Y/log X)+1/log X−1/log Y], and the two boundary errors are O(epsilon'/log X). Endpoint prime issue O(1/X) negligible and can be absorbed for large X. This uses only PNT/AP with uniform tail error, not an unproved relative estimate on short intervals. For the joint limit write u=log X→infinity, v=log(Y/X)→infinity. Then
 log X * log(log Y/log X) = u log(1+v/u) >= uv/(u+v) -> infinity,
using log(1+x)>=x/(1+x). Thus the 1/log X errors in BOTH previous inequalities are negligible relative to actual harmonic interval main term, even if log(log Y/log X) tends to zero. It follows H_class/[delta log(log Y/log X)]→1 in this joint limit, B_X/H_class upper limsup <= C/(delta I), complement gives claimed harmonic relative lower eta. For ordinary cumulative all-X statement take fixed large X depending on epsilon and let Y→infinity, then finitely many initial primes negligible compared with log log Y and PNT summation gives denominator delta log log Y. Let epsilon→0. This proves both forms without passing to any special sequence.

## A5. Exact arithmetic and scope

New actual budget C=89/27−661/1638−77/250−73371/10^6−13/540−413/125000=9041783/3640000. Thus
 1−C/(34/9)=42383953/123760000≈0.3424689156,
 1−C/[(1/2)(16/3)]=1994651/29120000≈0.0684976305.
Both strict displayed decimal lower bounds follow exact rational comparisons. Companion replay uses the actual accepted affine profiles, exact support masses, and exact rational L-integrations against Q(p/L)/L² for finite windows, confirming full kernel mass/p including boundary primes. Analytic inequalities and unconditional PNT/AP are written arguments, not Lean claims. The fourth-power budget is conditional on its preceding mathematical verification; no claim that weighted bounds imply improved lower ordinary density or solve WSS. No additional independent problem KPI.
