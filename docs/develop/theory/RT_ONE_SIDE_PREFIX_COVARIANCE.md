# Actual one-side reciprocal price-prefix inequalities and exposed floor-free covariance direction

Dec31 2026. Source #1599 actual side-axis balance, #1524 actual strict/floor moment conversion, #1610/#1637 actual order/consecutive negativity, and new pair-only zero orthogonal side collapse. After this collapse, rank2,m≥3 exact-three-level singleton class lies on one strict side of every positive-price zero. This note gives additional necessary finite-t conditions for the remaining one-side class, not full closure.

## 1. Transform and exact cut inequality

Fix one positive-price pair-only zero o with all nonzero positive-price labels on a single side. For above use g_i=n_i, w_i^{price}=W_i; below use g_i=π_i, w_i^{price}=1/W_i uniformly. Denote transformed price by s_i and normalized feature by v_i=wfeature_i/√δ so G_ij=δ v_i·v_j. Then ∑_i g_i v_i=0 (in fact separately on each axis) by actual #1599. Actual cross moments for distinct strict C_ij>t are (k/t)g_i g_j C_ij min(s_i,s_j); floor caps same upper bound when C=t, by exact identity n_i n_j min(W_i,W_j)=π_i π_j min(1/W_i,1/W_j). Diagonal L_ii=k g_i² s_i d_i. True atom balance of v remains. All indices in this proof nonzero positive-price labels; zero labels do not contribute to vector/covariance sums.

At any proper weakly ordered transformed price cut with low subset V and high U (s_j≤s_i for j∈V,i∈U; any total tie extension is allowed), set X=Σ_{j∈V}g_j v_j, Y=Σ_{j∈V}g_j s_j v_j. Thus Σ_U g_i v_i=−X. In strict C case actual G_ij L_ij=(k/t)g_i g_j s_j C_ij G_ij, while floor C=t, G=-δ gives ≥ same RHS. Sum cut and use C=1+δdot:
 ∑_{i∈U,j∈V}G_ij L_ij
 ≥ (kδ/t)[−X·Y + δ Σ_{i∈U,j∈V}g_i g_j s_j (v_i·v_j)^2].
On the other hand for each actual atom S=Σ_{j∈V}z_j v_j and Σ_U z_i v_i=−S. Hence cross sum =−δ Σ_atoms ||S||². Combining and dividing positive kδ/t,
 X·Y ≥ δ Σ_{i∈U,j∈V}g_i g_j s_j (v_i·v_j)^2 +(t/k) Σ_atoms ||Σ_{j∈V}z_j v_j||².
This retains actual nonnegative atom contribution; floor slack can further strengthen. If some cross nonorthogonal pair, square term strictly positive. In rank2,m≥3 nonorthogonality graph connected (otherwise mutually orthogonal components force at most two axes), so every proper nonempty cut has strict X·Y>0. Thus both prefix vector sums X,Y nonzero. In particular no proper transformed price cut can have prefix a union of complete reciprocal axes (since each complete axis g-balanced), nor any prefix whose partial axis contributions happen to cancel. For singleton reciprocal axes, every internal cut strictly inside global price range crosses at least one reciprocal price interval: the union of the intervals is connected by STRICTLY POSITIVE overlaps. Indeed if positive-length overlap graph disconnected, order its interval components on line; each component's union is an interval, and different component unions can only meet at an endpoint or be disjoint. A weakly ordered cut between consecutive components (put all earlier complete axes in V, later in U, allocating common endpoint ties accordingly) has X=0, contradiction. Tied reciprocal own interval length zero already excluded in rank2,m≥3 by previous overlap theorem. This is distinct from earlier negative-overlap local no-isolated condition. It gives exact price-prefix pruning: any total W order prefix comprising a nonempty proper set of whole reciprocal axes is impossible, even with tie completion, since cross min formula remains exact for weak ordering.

## 2. Exposed floor-free column equation

Call actual nonzero label i **off-axis-floor-free** if C_ij>t for every distinct axis j. It may have C=t with its own reciprocal sign (and possibly same-axis duplicates, excluded in singleton branch). For normalized feature v_i=r_i e_i, r_i>0, unit direction e_i, define
 X(w)=Σ_j g_j min(s_j,w) v_j,
 T(w)=Σ_j g_j min(s_j,w) v_j v_j^T.
From actual GL=0 vector column balance Σ_j v_j L_ji=0, divide by k g_i/t and project onto any vector orthogonal to e_i. The own diagonal term is along e_i, as are all same-axis cross terms including floor deficits. All off-axis terms strict by hypothesis, so their exact baseline applies. Adding any missing same-axis baseline terms does not affect perpendicular projection. Therefore exact perpendicular identity
 P_{e_i^⊥}[X(s_i)+δ T(s_i) v_i]=0.
At the uniquely minimum transformed nonzero price i, s_j≥s_i all j, and ∑ g_j v_j=0, so X(s_i)=0, T(s_i)=s_i T0 with T0=Σ g_j v_jv_j^T. Thus e_i is eigenvector of total covariance T0 (δ s_i r_i>0). In exact three-level singleton case any LOW label (norm1/√a) is automatically off-axis-floor-free: with any other axis magnitude ≤√a, strict |cos|<1 gives v_i·v_j>−1 hence C>t. Unit can be floor-free if its finite possible high floor neighbors absent; no assumption all units or highs floor-free.

## 3. First two floor-free labels in planar singleton class

Suppose first two transformed-price nonzero labels i,j are both off-axis-floor-free, with strictly ordered s_i<s_j and no other nonzero price at or below s_j (apart from these two). In planar singleton m≥3 their axes are distinct: if reciprocal pair, the proper price cut immediately following them has complete-axis prefix, impossible by §1. They cannot have positive dot, because every positive cross-axis pair needs at least one gauge-intermediate NONZERO label strictly between its prices in the residual nonzero support, by actual #1632/#1637 consecutive-negative theorem after deleting all zero features and any paired axes (nonorthogonal selected pair prohibits paired axes in planar atom). This does not assume other zero labels pair-only merely from the chosen zero's antecedent. Thus cosθ=e_i·e_j≤0, with θ strictly between0 andπ after choosing reflection (distinct axes). Write e_i=(1,0), e_j=(cosθ,sinθ), eigenvalues λ1 along e_i and λ2 along its perpendicular by §2. Since only i lies below s_j,
 X(s_j)=(s_i−s_j)g_i v_i,
 T(s_j)=s_j T0+(s_i−s_j)g_i v_i v_i^T.
Project the floor-free j equation on e_j^⊥=(−sinθ,cosθ), divide by sinθ>0:
 δ s_j r_j(λ2−λ1) cosθ
 = (s_i−s_j) g_i r_i [1+δ r_i r_j cosθ].
Bracket is C_ij≥t>0. Since RHS strictly negative, cosθ≠0. Hence first two are STRICTLY obtuse, and λ2>λ1 (since cosθ<0). The first label is therefore the unique minimum covariance eigendirection, not merely an eigenvector. Quantitative exact identity
 δ (λ2−λ1) = (1−s_i/s_j) g_i (r_i/r_j) C_ij/|cosθ|.
The right side strictly positive; combine with actual price ratio s_j/s_i≥(C_ij/t)^2 if needed, and physical source/dimension constraints elsewhere. This theorem is conditional on first two floor-free labels and strict price cutoff, not a claim every actual row has such first two. For two low labels, their distinct-axis C>t makes that order strict, and each has no cross-axis floor, so cannot tie any distinct-axis label; same-axis reciprocal tie already excluded by previous singleton interval overlap result. Thus if the first two nonzero labels are low, hypotheses automatically hold and r_i/r_j=1. No general conclusion about high labels with floor deficits.

## Scope
These exact one-side prefix and local covariance restrictions hold at all finite t; they do not force complete price order failure for arbitrary m or settle remaining three radial levels. The replay verifies cut sign, balance, transformed min identities and projected eigenvalue formula exactly; synthetic controls not asserted actual law realizations.
