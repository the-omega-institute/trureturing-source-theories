# Real positive order-four naive matrices: duplicate rows and five multiple-balanced pairs always lift

This is an exact real closure of a further part of Chen–Dey Question5 at n=4 (arXiv:2001.10691v1, §3 p.4 and §5 p.7; also Chterental–Đoković Problem6.2). It does not assume rational entries or use squareclass independence. It proves (i) any duplicate row or column of a strictly positive doubly stochastic naive matrix forces an actual real orthogonal lift; and (ii) if at least FIVE of the six row pairs, or at least FIVE of the six column pairs, have multiple naive signed zero-sum witnesses modulo global sign, then the matrix is orthostochastic. Therefore an unrestricted positive counterexample must have no duplicate magnitude rows/columns and at least TWO uniquely signed pairs on EACH side. The arbitrary residual remains open.

Throughout X=√B entrywise positive, with each row and column squared sum one. The naive hypotheses are exactly the original signed-radical equations, not a strengthened global sign premise.

## 1. An exact lift whenever there are two identical rows

Permute rows so the last two magnitude rows coincide, equal w=(w₀,w₁,w₂,w₃)>0. Write the other rows x,y, and h_j=w_j². Then h_j>0, h_j<1/2 by positive column squared sums, and Σ h_j=1. The naive equation for the two identical rows means a subset of the h_j sums to 1/2. Since every h_j is less than 1/2 and positive, exactly two terms are required on each side. Permute columns so
h₀+h₁=h₂+h₃=1/2.
Set ℓ_j=1−2h_j>0 and write normalized positive unit two-vectors
v_j=(c_j,s_j)=(x_j/√ℓ_j,y_j/√ℓ_j).
Call v_i,v_j equal when the vectors coincide, and complementary when v_j=(s_i,c_i).

For any distinct columns i,j, the naive four radical terms are x_i x_j, y_i y_j, w_i w_j, w_i w_j. If the two bottom terms have opposite signs, cancellation forces x_i x_j=y_i y_j. Positivity and the unit two-vector equations then give c_i c_j=s_i s_j, hence v_j=(s_i,c_i): dividing by the positive s_i c_j gives reciprocal coordinate ratios, and the unit norm fixes the vector. If the bottom terms have the same sign, cancellation requires
2w_i w_j ≤ x_i x_j+y_i y_j ≤ √(ℓ_i ℓ_j),
where the second inequality is Cauchy–Schwarz on two positive two-vectors. The squared comparison 4h_i h_j versus ℓ_i ℓ_j has difference 2(h_i+h_j)−1. Consequently:
- if h_i+h_j>1/2, only the opposite-bottom case is possible, forcing complementary vectors;
- if h_i+h_j=1/2, either vectors are complementary or Cauchy equality holds, forcing v_i=v_j (the absolute difference alternative cannot equal the positive sum).
This reasoning uses every possible signed cancellation, including equality/degeneracy cases.

Sort within the original half-sum groups so h₀≥h₁ and h₂≥h₃. If h₀≠h₂, assume h₀>h₂ without loss of generality. Then h₀+h₂>1/2 and h₀+h₃>1/2. Thus v₂=v₃=(s₀,c₀). Within the first group v₁=v₀ or v₁=(s₀,c₀). In the latter case the top x-row norm gives
1=ℓ₀ c₀²+ℓ₁ s₀²+(ℓ₂+ℓ₃)s₀²
 =ℓ₀+2(1−ℓ₀)s₀²
using ℓ₀+ℓ₁=ℓ₂+ℓ₃=1. Since 1−ℓ₀>0 this requires s₀²=1/2, and then both vectors are equal as well. Hence both original groups have equal normalized vectors.

If h₀=h₂>1/4, then v₂=(s₀,c₀) by the high-high comparison. Within each half-sum group vectors are equal or complementary. If either group is equal and the other complementary, the same norm calculation (with groups exchanged if necessary) forces all vectors involved equal. If both groups are equal we are done. If both groups complementary, the ordered vectors are v₀,swap(v₀),swap(v₀),v₀. Re-pair columns as (0,3),(1,2); h sums are still 1/2 because h₀=h₂ and h₁=h₃, and vectors within each new group are equal.

In the remaining case h₀=h₂=1/4, every h is 1/4 and every ℓ is 1/2. Every v_j is either v₀ or swap(v₀) by the equality case above. If m is the number of copies of v₀, the x-row norm reads
m c₀²+(4−m)s₀²=2.
Together with c₀²+s₀²=1 this gives (m−2)(c₀²−s₀²)=0. Thus all vectors coincide when c₀=s₀, or there are two of each kind. Choose a column pairing with vectors equal in each group; every pairing has h sums 1/2 in this uniform case.

We have therefore always found a half-sum column pairing, relabelled (0,1),(2,3), with equal normalized vectors within each group. Write their first group as (c,s) and second as (d,e). The x-row sum gives c²+d²=1 because each group has ℓ total one. Positivity and unit norms imply d=s,e=c.

Construct the actual orthogonal rows explicitly. The bottom signed rows can be
w=(w₀,w₁,w₂,w₃),   w'=(w₀,w₁,−w₂,−w₃).
Their norm/orthogonality follow from the half sums. Their common perpendicular plane has orthonormal basis
p=(√2 w₁,−√2 w₀,0,0),    q=(0,0,√2 w₃,−√2 w₂).
The top signed rows are c p+s q and s p−c q. These two are orthonormal by c²+s²=1, and perpendicular to both bottom rows. Their magnitudes match x,y exactly because e.g. ℓ₀=1−2h₀=2h₁ and similarly for each paired coordinate. The signed matrix therefore is an actual orthogonal lift of B. Transposition gives the duplicate-column case.

## 2. Multiple signed witnesses are exactly the equal-paired product condition

For four positive terms, a signed zero-sum modulo simultaneous sign reversal is either a singleton equal to the sum of the other three, or a partition into two equal-sum pairs. The singleton case is unique: that term is strictly larger than any of the others, and no two-pair partition can have equal sums since pairing that largest term with any positive term strictly exceeds the sum on the other side. If two distinct two-pair sign partitions exist, e.g. a+b=c+d and a+c=b+d, subtraction gives b=c and a=d; the same argument after permutation applies to any two distinct balanced partitions. Conversely a multiset of two equal positive pairs admits at least two balanced partitions (all three if all four equal). Thus the condition of multiple witnesses modulo global sign is exactly that the four products can be partitioned into equal actual magnitudes. With exactly two distinct values, there is exactly one of the three balanced sign cuts that is forbidden, namely the cut separating the two equal-value groups.

## 3. All six row pairs equal-paired: centered log geometry and matching

Let d_A,d_B,d_C denote the three Walsh sign vectors on four columns, each with two plus and two minus signs, and with pairwise orthogonal centered profiles. We may use the convention d_A=(+,+,−,−), d_B=(+,−,+,−), d_C=(+,−,−,+)=d_A d_B; replacing their signs merely changes a coordinate sign. The log of any positive magnitude row, after subtracting its mean, is uniquely Σ g_{i,k} d_k. Denote its three centered coordinates by g_i∈R³. The centered log of the coordinatewise product of rows i,j is g_i+g_j. Products equal in two pairs exactly mean this vector is zero or is supported on a single Walsh axis (the matching of those two equal groups). A nonzero vector on axis k forbids exactly the balanced sign cut d_k, as just proved.

Suppose all six row pairs satisfy this property. Let S=Σ_{i=0}³ g_i. Since the two pair sums in any complementary pair partition add to S, its support has dimension at most two.

If S has two nonzero coordinate components A,B (here A,B denote actual nonzero orthogonal axis vectors and S=A+B), every complementary row-pair partition must split these two components: its pair sums are exactly A and B in either order. Put p_i=g₀+g_i for i=1,2,3, and let m count how many of these are A. Then 2g₀=p₁+p₂+p₃−S=(m−1)A+(2−m)B. Directly for each of m=0,1,2,3, three of the four g_i coincide, with the common value A/2 or B/2. For example m=3 gives all g_i=B/2 for i>0; m=2 gives g₀=A/2 and the two A-paired rows also A/2; the other two cases exchange A and B. Equality of centered log profiles makes magnitude rows proportional by a positive constant, and their unit row norms force equality. Thus the duplicate theorem already proves lift. One can also exclude this S pattern directly using column sums since the fourth squared row is 1−3 times the common squared row, hence has the same matching axis; however duplicate reduction suffices here.

If every pair sum is supported on the same axis A, then all g_i are supported there too, by subtracting one pair sum from two others to recover 2g_i. Every row has two equal magnitudes in the same column matching. Permute columns to write each squared row as (u_i,u_i,v_i,v_i) with u_i+v_i=1/2, both positive. The two identical columns with entries u_i satisfy a naive sign equation. Each u_i<1/2 and Σ_i u_i=1, so it gives two indices i,j with u_i+u_j=1/2. This means u_j=v_i and v_j=u_i, hence g_j=−g_i; the complementary two rows similarly have opposite g. Therefore S=0 and this complementary row partition has both pair sums zero (no forbidden colors).

If S has just one nonzero component, all pair sums would have to lie on that axis: two single-axis vectors summing to a nonzero single-axis vector cannot contain a nonzero component off that axis (cancellation would require both along the other axis and give zero). The preceding argument then gives S=0, contradiction.

It remains to treat S=0. Every complementary pair has opposite sums, hence forbids the same color if the sum is nonzero and forbids none if zero. For each of the three complementary row partitions form its allowed set of balanced sign colors {A,B,C} after eliminating this at-most-one forbidden color. Each set has size at least two. We need choose three distinct colors. Hall's condition is automatic for one or two of these sets; the only possible failure is all three sets the same two-element subset, i.e. all complementary partitions forbid the same nonzero axis A. But then all pair sums lie along A and the duplicate-column argument just given forces a whole complementary row partition with both sums zero. That partition permits all three colors, contradiction. Thus there exists a distinct color for each complementary row partition.

To obtain an actual global sign matrix, regard the three balanced sign vectors as the three nonzero elements of the Klein four group, where multiplication is componentwise sign product (with all-plus as zero). Give row0 the all-plus signs, and each other row the sign vector assigned to the complementary partition containing its edge with row0. These three labels are distinct. The product of two distinct nonzero labels is the remaining label, exactly the color prescribed to their mutual edge (opposite the remaining row0 edge). Hence every row pair has a permitted sign cut for its actual products. The four signed rows have their original squared entries, unit norms, and all pairwise scalar products zero. This gives the desired real orthogonal lift.

## 4. Five equal-paired row pairs suffice

Only one row pair may fail the equal-paired hypothesis. Permute rows so it is (2,3); all other five products have centered log sums either zero or on an axis. As before put S=Σ g_i and p_i=g₀+g_i. The two complementary partitions (02,13) and (03,12) consist entirely of known axis sums. Thus S has at most two nonzero components.

If S has two, write them A,B. Both p₂ and p₃ are individually one of A,B. If p₂=p₃ then g₂=g₃. If p₂≠p₃ then p₂+p₃=S, and the identity 2g₀=p₁+p₂+p₃−S gives g₀=g₁. Both cases give two identical magnitude rows after unit normalization, hence the complete duplicate theorem applies. If S=0 then the missing pair sum g₂+g₃=−p₁ is also axis-supported or zero, so all six pairs satisfy Section3.

Finally suppose S consists of one nonzero axis component A. The four known sums in the two fully known complementary partitions must all be supported on that axis, as argued above. If p₁ also is supported there or zero, then the missing S−p₁ is too, giving all six. Otherwise p₁ is supported on a distinct axis C with its A component zero. From the four cross sums supported on A, the off-A components of g₀,g₁ coincide and those of g₂,g₃ are their negatives. Since 2 times this shared off-A component is exactly p₁, it is along C, with no third component. Write g_i=α_i e_A+β_i e_C, with β₀=β₁=−β₂=−β₃ and α₀+α₁=0.

The Walsh sign axes d_A,d_C are independent signs on the four columns (each combination occurs exactly once). Since each squared row is the normalized exponential of twice its log magnitude, the row probabilities are exactly
B_ij=e^{2α_i d_A(j)+2β_i d_C(j)}/(4 cosh(2α_i) cosh(2β_i))
    =(1/4)(1+u_i d_A(j))(1+v_i d_C(j)),
where u_i=tanh(2α_i), v_i=tanh(2β_i). This formula follows by expanding the two ordinary two-point exponential normalizations; no approximation is involved. The column sums are one, so taking their d_A Walsh coefficient gives Σ_i u_i=0. Since α₀+α₁=0 and tanh is odd, u₀+u₁=0. Thus u₂+u₃=0. Strict monotonicity and oddness give α₂+α₃=0. Hence S has zero A component, contrary to the assumed nonzero S. This closes the only remaining five-pair case.

Together the hypotheses of at least five multiple signed row-pair witnesses imply an actual orthogonal lift; transposition gives the corresponding column theorem. In particular any positive counterexample to the unrestricted order-four naive statement would have at least two uniquely signed row pairs, at least two uniquely signed column pairs, and no identical rows or columns. The proof does not assume or conclude that a general naive B satisfies the five-pair hypothesis, and the remaining chart of unique signed witnesses is not closed here.
