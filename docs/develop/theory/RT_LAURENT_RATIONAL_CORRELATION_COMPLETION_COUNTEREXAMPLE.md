# Rational partial correlation completion also fails (one-anchor extension)

The unrestricted rational partial PSD-completion question already fails with integer entries. It remains false even if every prescribed diagonal equals one (a rational point of a graph elliptope). This is a distinct strengthening, not a second KPI.

For the nine original specified diagonal values d_i>0, define rational k_i=2/(1+d_i)>0 and c_i=(1−d_i)/(1+d_i). Then exactly k_i² d_i+c_i²=1. Introduce one new vertex e with diagonal 1. Specify every e–i entry as c_i; for each originally specified i,j entry a_ij, specify new entry k_i k_j a_ij+c_i c_j. Leave exactly the original ten missing positions unknown. All new entries are rational, all ten diagonals equal 1.

Given the original real Gram v_i, adjoin a unit vector e orthogonal to its span, and set w_i=k_i v_i+c_i e. These have unit norm and give an exact real completion of the new rational partial matrix. Conversely, in any real PSD completion let e,w_i be Gram vectors. Then v_i=(w_i−c_i e)/k_i has the original Gram on all specified entries, including the original squared norms. In particular ⟨v_a,v_b⟩=√5. If the new completed matrix were rational, this projection and rescaling expresses the original Gram entrywise as (⟨w_i,w_j⟩−c_i c_j)/(k_i k_j), also rational, contradiction. The original completion is unique, so the new completion is likewise unique. Its rank is exactly five: the anchor e is unit and orthogonal to the recovered original rank-four span, and the transformation is invertible in both directions.

The 2026 Laurent–Mascarin–Telen *The Algebraic Boundary of Graph Elliptopes* (arXiv:2605.02484v1, https://arxiv.org/html/2605.02484v1) addresses a different algebraic-boundary problem; targeted full-text searches show no occurrence of rational completion or irrational. This corollary directly gives a rational graph-elliptope point with no rational correlation completion, independent of the algebraic-boundary classification.

Exact Python replay executes original literal witness and one-anchor congruence: positive semidefinite rank 5, all ten unit diagonal entries, exact rational prescribed entries, ten irrational free entries, and exact recovery of original G. Exit 0.

Independent mathematical review and exact replay passed.
