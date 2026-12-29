# RT collapsing adjacent co-contact physical moment blow-up in two intermediate sectors

Dec 30 2026. Actual source-theory suppliers: #1524 RT_NONUNIFORM_SIGNED_RANK_ONE_FOUR_CP.md corrected moment conversion; #1599 RT_RECIPROCAL_ANTIPODAL_AXIS_EXTREMAL_RIGIDITY.md protected blob 52f1a656a6c98cf40217a5a2231b0bd616fffcab; #1610 actual normalized price order; #1632 universal planar atom arity; #1637 adjacent-ray endpoint/orientation and arbitrary-axis sector exclusion; #1640 all-axis equal-radius exclusion; #1642 near-isotropy robustness and necessary unit-threshold degeneration. The new theorem uses actual saturated row moments in addition to the prior geometric necessary constraints. It does not exclude arbitrary unbounded branch ratios, multiplicities, or the full RT problem.

## 1. Actual hypotheses and notation

Restrict a genuine finite optimal recovery row to positive-price labels. Assume M≥t>0, t<1, δ=1−t, C_ij=√(M_ij M_ji), G=C−J PSD rank two, reciprocal partners for every nonzero feature and no bidirectionally active distinct pair. Actual feature vectors w_i satisfy G_ij=w_i·w_j. Branch size n_i>0 integer, reference k>0 integer, price π_i>0, W_i=π_i/n_i. The explicit true law has nonnegative product vectors z_i on common positive supports, Σ_i z_i w_i=0, L_ij=Σ_atoms z_i z_j. Literal route conversion #1524/#1599 is N_ij=(C_ij/M_ij)L_ij. For any strict C_ij>t exactly one route active. By #1610 this is i→j precisely when W_i>W_j, with M_ij=C_ij²/t, and N_ij=k n_i π_j. Thus in the true law
  L_ij=(C_ij/t) k n_i π_j  if C_ij>t and W_i>W_j.
This is the actual active equality, not an upper bound; in particular the right side is positive. It implies an actual atom where both labels occur. Zero-price labels may be ignored by the prior reduction.

Use normalized feature v_i=w_i/√δ and relative norm p_i=||v_i||. Let a,b be any actual labels on two adjacent oriented nonzero signed rays, of strictly acute angle γ. Then C_ab>1>t, so L_ab>0. Label as a the higher normalized price and b the lower; W_a>W_b strictly. Reflect and rotate coordinates as necessary so a has angle 0 and b angle γ. This is a change of Euclidean coordinates, not a price or route reversal. Every actual atom containing these selected labels has exactly four distinct nonzero signed rays by #1637, with nonzero residual a,x,y,b, actual ordered gauge and price order (after selecting high-price endpoint as a)
  W_a>W_x>W_y>W_b.
No other nonzero feature may be in the atom, including duplicate labels or paired axes, by the actual arity and adjacency theorem; additional zero features vanish in the vector balance. The intermediates have angles
  θ_x=π−s, θ_y=π+γ+r, 0<s,r<π/2, π/2<γ+s+r<π.
Distinct actual endpoint labels are fixed; x,y may vary as actual labels across all true atoms, including copies from other classes. Let J_X and J_Y be the unions of the actual labels in these respective intermediate positions in atoms containing a,b. They are disjoint by their strict angular ranges, neither contains either endpoint, and both are nonempty since L_ab>0. Let P⊆J_X×J_Y consist of ordered pairs appearing together as the intermediates of at least one such atom. All pairs between these selected labels that appear in a given atom have C>t (strict four-distinct-ray property). In particular every i∈J_X∪J_Y satisfies C_ai,C_ib>t and strict price order W_a>W_i>W_b; every (i,j)∈P satisfies C_ij>t and W_i>W_j.

## 2. Exact projected positive-balance inequalities on every selected atom

Write in the a,b coordinates:
  v_a=(p_a,0),
  v_b=(p_b cosγ, λ), λ=p_b sinγ>0,
  v_x=(−p_x cos s, α_x), α_x=p_x sin s>0,
  v_y=(−p_y cos(γ+r),−β_y), β_y=p_y sin(γ+r)>0.
The last horizontal coefficient may have either sign; the following bound uses its absolute value. Let
 c=min(p_a,p_b cosγ)>0,
 h=max over selected atoms of max(p_x |cos s|, p_y |cos(γ+r)|),
 ε=h/c.
These finite maxima may equally be taken over the finite occurring label pairs, independent of the number of copies or atom weights. The actual vector balance divided by √δ and projected horizontally gives
 c (z_a+z_b)≤h(z_x+z_y).
Thus z_a+z_b≤ε(z_x+z_y) in every selected atom. Since its endpoints are positive, ε>0 (if h=0 such balance would already be impossible).

The perpendicular balance is
  β_y z_y=α_x z_x+λ z_b.
Since all coefficients and z are positive, it implies z_x≤(β_y/α_x)z_y. The first balance also gives z_b≤ε(z_x+z_y). Substituting it into the right-hand side yields
  (β_y−λε)z_y≤(α_x+λε)z_x.
Whenever β_y>λε for every selected atom, define
  Λ=max over selected atoms of max(1+(α_x+λε)/(β_y−λε), 1+β_y/α_x).
Then on EACH selected atom,
  z_a+z_b≤εΛ z_x,   z_a+z_b≤εΛ z_y.
The coefficients α_x,β_y may vary per atom; all such variations are accounted for by the maximum. These are deterministic, exact inequalities from the actual positive products, not numerical shape approximations. They are useful even without any limiting regime whenever the stated denominator is positive.

## 3. Exact saturated branch and price moment comparisons

Fix either J=J_X or J=J_Y, and let i denote the corresponding intermediate label in each selected atom, so z_a+z_b≤εΛ z_i. Multiply by z_b≥0 and sum over all atoms containing both a and b. Every non-selected atom has z_a z_b=0, hence the left sum contains exactly L_ab. On the right, group occurrences by actual label i∈J; each selected atom contributes one such i, no duplicate counting within an atom. Extending each partial sum to the full true law only increases the right-hand side because all products are nonnegative. Consequently
  L_ab≤εΛ Σ_{i∈J} L_ib.
All cross pairs i,b in this sum are strict active, because the actual label i co-appears with a,b in at least one strict four-ray atom and W_i>W_b. The literal active equality in Section 1 gives
  (C_ab/t) k n_a π_b ≤ εΛ Σ_i (C_ib/t) k n_i π_b.
The common factor k π_b/t is strictly positive; exact cancellation yields
  n_a C_ab ≤ εΛ Σ_{i∈J} n_i C_ib.              (A)
This holds for J_X and J_Y SEPARATELY, not merely their union.

Likewise multiply z_a+z_b≤εΛ z_i by z_a and sum over the same atoms. This yields L_ab≤εΛ Σ_i L_ai, where all pairs a,i strict active because W_a>W_i. Literal equality and cancellation of the common positive k n_a/t gives
  π_b C_ab ≤ εΛ Σ_{i∈J} π_i C_ai.              (B)
Again each disjoint sector individually satisfies the inequality. The left branch n_a is the higher-price endpoint; the left price π_b is the lower-price endpoint. Interchanging these or replacing π_b with W_b without its branch factor would be incorrect.

There is also a sharper mixed moment inequality retaining which intermediate pairs actually co-occur. Since 4 z_a z_b≤(z_a+z_b)^2 and the latter is at most (εΛ)^2 z_x z_y (multiply the two nonnegative bounds from Section 2), sum over selected atoms and then extend each nonnegative partial sum L_ij for (i,j)∈P:
  4 L_ab≤(εΛ)^2 Σ_{(i,j)∈P} L_ij.
Each oriented pair in P has strict C_ij>t and W_i>W_j, hence literal saturation gives L_ij=(C_ij/t) k n_i π_j. Cancelling k/t yields
  4 n_a π_b C_ab ≤ (εΛ)^2 Σ_{(i,j)∈P} n_i π_j C_ij.       (C)
The sparse co-appearance set P, not an assumed full Cartesian family, enters this inequality. It is valid even if intermediate classes carry many actual copies. Replacing P by its full Cartesian superset and using a positive upper bound for C gives a weaker product of sector total masses; the stronger form (C) uses only actual active pair moments. No assumption on own moments, all branches full, or a uniform finite set of nonzero labels across rows is necessary.

## 4. Uniform near-isotropy consequence, including arbitrary growable axis multiplicities

Suppose a sequence of actual rows satisfies η_n=max_i |p_i²−1|→0, with ≥3 axes. The preceding uniform robustness theorem #1642 forces t_n→1 and minimum projective angular gap γ_n→0. Select one smallest oriented adjacent pair in each row (the minimum projective separation is the smallest projective gap). Select ANY actual labels on those two classes, normalize higher price as a, and use Sections 1–3. Copies of the sign classes do not alter their directions or magnitudes; any selected pair has C_ab>1 and genuine co-contact.

For all selected atoms containing these endpoints, the intermediate offsets obey s,r→π/2 UNIFORMLY across all atoms in that row as n→∞, even if their number or support labels grow. To prove this uniformity, suppose otherwise and select an offending atom for an infinite subsequence. Its angles s,r lie in [0,π/2], so extract an angle limit. The actual normalized gains ℓ_ij=(C_ij−t)/(1−t)=1+v_i·v_j converge along these four selected normalized directions. Since t→1, the exact normalized ordered relation yields additive triangle identities at the limit. The endpoint directions coincide because γ→0, so ℓ_ax=ℓ_xb and ℓ_ay=ℓ_yb in the limit. The two additive triangles are
 ℓ_xb=ℓ_xy+ℓ_yb, ℓ_ay=ℓ_ax+ℓ_xy.
They imply ℓ_xy=0. Equal limiting normalized magnitudes are one, hence ℓ_xy=1+cos(s+r)=0, with s+r∈[π/2,π]. Thus s=r=π/2, contradiction to the offending choice. This argument uses no price convergence or bounded class/atom count, only the four selected actual normalized gain identities and compactness of two angles.

Consequently p_i→1 uniformly, γ→0, c→1, h→0; so ε→0. Also α_x,β_y→1 uniformly and λ→0. All denominators β_y−λε are strictly positive eventually, and Λ→2 uniformly. The exact rowwide upper bound C_ij≤1+δ(1+η) tends to one, including endpoints. Set
 κ=εΛ[1+δ(1+η)]/C_ab →0.
Then in every sufficiently late row, each separate intermediate sector J_X,J_Y satisfies
  n_a / Σ_{i∈J} n_i ≤ κ,
  π_b / Σ_{i∈J} π_i ≤ κ.
All denominators are positive because selected atoms exist and both unions nonempty. Thus the intermediate branch-size mass in EACH opposing nearly orthogonal sector diverges relative to the high-price endpoint branch n_a; each sector price mass diverges relative to the low-price endpoint π_b. Equation (C) additionally forces the actual co-appearing cross-pair weighted mass to dominate the endpoint mixed moment scale:
 Σ_{(i,j)∈P} n_i π_j C_ij/(n_a π_b C_ab) ≥ 4/(εΛ)^2 →∞.
These are new necessary physical blow-up constraints, not just the angular degeneracy of #1642.

As a corollary, for any fixed bound N on the number of positive-price NONZERO labels and any bound R on their branch-size dynamic range max n_i/min n_i, there exists a positive heterogeneity threshold ε(N,R)>0 for all such actual rows with ≥3 axes, UNIFORM over the entire 0<t<1, without angular separation. Indeed Σ_{i∈J} n_i≤N R n_a, hence n_a/Σ n_i≥1/(NR), contradicting κ→0 in a hypothetical η→0 sequence. The same argument applies with bounded price range max π_i/min π_i instead of branch-size range, using (B). No assumption that n or π values themselves stay bounded is needed, only the fixed ratio and label-count bounds. In the unrestricted near-equal problem at least one of these physical complexity scales must escape; the theorem does not prove none can.

## Exact replay

Independent BigInt rational replay constructs balanced four-vector contact-like panels with small horizontal intermediate projections and exact positive products, verifies the two individual projection bounds, accumulates nonnegative Gram moments across multiple overlapping actual-label-like supports and auxiliary nonnegative contributions, checks both separate linear moment sums and sparse quadratic co-appearance inequality, then verifies exact positive-factor cancellation in synthetic saturation-compatible moment accounts (with integer branch scaling). These synthetic panels are controls of the algebra and summation, NOT full optimizing physical row constructions; the universal conclusions use the actual literal saturation and true balance supplied above. No estimate is inferred from finite sampling.
