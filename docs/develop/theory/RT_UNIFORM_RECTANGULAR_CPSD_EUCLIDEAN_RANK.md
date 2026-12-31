# The exact Euclidean-algorithm complex CPSD rank of every uniform rectangular complete bipartite Gram

**Theorem.** For positive integers p,q define the completely positive matrix of order p+q
U_{p,q} = [[q I_p, J_{p×q}], [J_{q×p}, p I_q]].
Then
cpsd-rank_C(U_{p,q}) = p+q-gcd(p,q).
The same expression is a lower bound on the real CPSD rank; for p=2 or q=2 it is attained over the real field by the complete two-row profile theorem, and for p=q the exact real Hadamard dichotomy is the distinct theorem already proved in /agent_notes/dec31-hadamard-cpsd-gap-proof.md. The ordinary rank is p+q-1 and classical CP rank pq; these follow directly from the unit-weight edge Gram factor. This companion does not count another open-problem KPI, since the exact rectangular formula was not found explicitly posed in the screened primary literature (the balanced Hadamard question was).

## Exact upper bound via Euclidean-algorithm Fourier blocks

The balanced case p=q=r has complex CPSD representation of dimension r: multiply the two rank-one projection families associated with coordinate and normalized complex Fourier bases of C^r by sqrt(r). Their same-family trace Gram diagonals are r, cross trace products are uniformly 1, and same-family offdiagonals zero. This is exactly U_{r,r} (equivalently r M_r), the known construction from Gribling–de Laat–Laurent 2017 Proposition 2.3.

For p<=q write q=a p+b with 0<=b<p. Partition the q right vertices into a disjoint groups of p, plus the remaining b right vertices. For each size-p group independently put one balanced Fourier block of size p on the p left vertices and those p right vertices, all other right-vertex factors zero in that block. If b>0, adjoin a factorization of U_{p,b} (on the same p left vertices and the b remaining right vertices) in an orthogonal direct-sum block. This produces U_{p,q}: every pair (left i,right j) occurs in exactly one block with trace product 1; each left diagonal is a p+b=q; each right diagonal is p; all same-family offdiagonals are zero. If b=0 no remaining block is needed. By induction on p+q, applying symmetry when p>q, the constructed total dimension is q when b=0 (equal to p+q-gcd(p,q)), or a p+(p+b-gcd(p,b))=p+q-gcd(p,q) when b>0. The upper construction is exact, not based on approximating Fourier coefficients.

## Matching lower bound

Use induction on p+q, and by symmetry let p<=q. Suppose a complex Hermitian PSD trace Gram factorization of U_{p,q} is given, with left factors X_1,...,X_p and right factors Y_1,...,Y_q. Within each partition the ranges are pairwise orthogonal because trace products vanish. The respective squared Hilbert–Schmidt norms are q and p, and every cross trace product is 1. Both sums are equal:
||sum_i X_i - sum_j Y_j||_HS² = p q + q p - 2 p q=0.
Write S for this common operator. Restrict to the support of S and let d be its dimension. As in the balanced proof, all factors are S times their respective support projections P_i,Q_j; each P_i and Q_j commutes with S, and within either family projections sum to the identity on the support.

Assume for contradiction d < p+q-g, g=gcd(p,q). Then d<2q since p<=q and g>=1. The q nonzero mutually orthogonal Y_j must include one rank-one matrix Y_j0, or their total support dimension would already be at least 2q. Its sole eigenvalue is sqrt(p), because Tr(Y_j0²)=p; hence its support lies in the eigenspace E=ker(S-sqrt(p)I) within the support of S.

We analyze this entire eigenspace:
- Every Q_j commutes with S, so Q_j|E is an orthogonal projection. If it is nonzero, Tr(Y_j²) receives an E contribution p rank(Q_j|E) >= p. But its total squared norm is exactly p. Thus the contribution consumes the entire norm, rank(Q_j|E)=1, and Y_j vanishes on the complement. Conversely if Q_j|E=0 then Y_j vanishes on E. Consequently there is a subset J of the right indices such that all those Y_j, j in J, are entirely supported on E and are sqrt(p) times rank-one projections, while the other Y_j vanish there. Since the right support projections resolve the identity, E has dimension m=|J|>=1, and S|E=sqrt(p) I_E.
- Every left factor X_i meets E, since Tr(X_i Y_j0)=1>0. More precisely summing Tr(X_i Y_j)=1 over j in J gives
m = Tr(X_i sum_{j in J}Y_j) = p rank(P_i|E).
The right side is an integer multiple of p, as P_i commutes with S. Thus m is a positive multiple of p, the integer r=m/p>=1 is the same rank on E for every left projection, and m<=q.
- If m=q, then p divides q, so g=p and d>=m=q=p+q-g, contradiction.
- If m<q, remove the orthogonal block E and discard the right factors supported on E. Because every X_i and Y_j commutes with S, this restriction is an exact decomposition into orthogonal blocks. The remaining Y_j have lost nothing and retain squared norms p. The remaining X_i lose precisely p rank(P_i|E)=m from their squared norms, leaving q-m>0. Every remaining cross product stays 1 because the remaining right factors vanish on E, and same-family orthogonality stays intact. Hence the restricted factorization on dimension d-m is an actual CPSD factorization of U_{p,q-m}. The smaller parameter sum permits induction, which gives
d-m >= p+q-m-gcd(p,q-m)=p+q-m-g
because m is a multiple of p. Hence d>=p+q-g, contradiction.

This completes the lower bound. The base case p=q=1 also follows directly from one nonzero scalar factor; more generally whenever p divides q the simple count of q mutually orthogonal nonzero factors alone gives the needed lower bound q. All other cases strictly reduce the positive parameter sum. The proof works for real PSD factors as well, so the same number is universally a real lower bound. It does not assert that the complex Fourier blocks can all be chosen real.

## Priority and exact evidence

A limited primary search for CPSD rank of rectangular uniform complete bipartite matrices and gcd formulations found the balanced family of Gribling, de Laat and Laurent (2017) but no matching rectangular formula. We cite that balanced construction as above rather than claim it new. The Euclidean block construction and matching common-spectrum peeling argument are the cross-family extension. There is no additional independently mapped public open-question KPI here.

The exact replay /agent_notes/dec31-cpsd-rectangular-euclidean-replay.py constructs the actual Euclidean partition of the full p×q cross-edge grid into disjoint square blocks, checks the precise degree/trace-Gram incidence counts and dimension formula for 900 panels (p,q=1,...,30), covering 216225 edges, and checks 1492 possible lower-bound Euclidean recursion identities. It composes exact balanced Fourier representations whose trace Gram identities already have a separate cyclotomic replay in the Hadamard proof. The general lower bound is mathematical, not inferred from finite replay. Written proof plus exact replay, no Lean claim; independent audit requested.
