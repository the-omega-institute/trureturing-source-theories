# Four multiple-balanced row-pair witnesses suffice: triangle and four-cycle closure

This strengthens the earlier exact duplicate-row and five-multiple-witness theorem `dec31-orthostochastic-duplicate-five-multiple-balanced-proof.md` for the positive order-four Chen–Dey naive problem. Call a pair of rows multiply balanced if its four positive entrywise products can be split into equal pairs, equivalently if it has at least two distinct naive signed zero-sum witnesses modulo global sign. Define the graph of multiply balanced row pairs on the four rows. We prove that if this graph contains a triangle or a four-cycle, then the actual positive doubly stochastic naive matrix has a real orthogonal lift. In particular at least FOUR of the six row pairs (or column pairs by transposition) being multiply balanced suffices. In fact a triangle of only three such pairs already suffices. Every possible unrestricted positive counterexample must have an acyclic multiply balanced graph with at most three edges on BOTH sides. No full order-four conclusion is made.

Use the centered log coordinates g_i of positive magnitude rows in the three Walsh axes on four columns, as in the preceding theorem. A multiply balanced row pair i,j is equivalent to g_i+g_j being zero or on one Walsh axis. The actual row squared probabilities are normalized exp(2 g_i·d(j)), where d(j) is the three-component vector of Walsh signs at j. The column sums are one. We will reduce to the preceding all-six multiply balanced theorem, or directly to duplicate rows/columns or a constructive block lift.

## 1. Any triangle of multiply balanced row pairs

Label its three rows 0,1,2 and put A=g₀+g₁,B=g₀+g₂,C=g₁+g₂. These are three zero or single-axis vectors. Their actual squared-row log profiles (up to additive constants fixed by row normalization) are
2g₀=A+B−C,   2g₁=A−B+C,   2g₂=−A+B+C.
We determine row3 by column sums, not from any presumed additional equal-pair equations.

If A,B,C occupy three different Walsh axes, allowing one zero on an unused axis, the hypothetical fourth log profile −A−B−C completes the four sign patterns
(+,+,−), (+,−,+), (−,+,+), (−,−,−)
on those three axes. These form one coset of the four Walsh sign patterns (componentwise product +1). Multiplying all three signs by a fixed product-+1 sign vector permutes the four column positions. Thus the four normalized exponential probability rows are permutations by the transitive four-element Klein group of a single row; their column sums are exactly one. The actual first three rows are those same three rows, so column normalization forces the actual fourth row to equal this hypothetical one. Therefore 2g₃=−A−B−C (uniqueness of centered logarithms). In particular every missing pair sum is minus one of A,B,C, hence is zero or axis-supported.

If exactly two axes are used and two of A,B,C share an axis, relabel the three rows so A=aα,B=bα,C=cβ for distinct Walsh axes α,β and real a,b,c. (When one of A,B,C is zero it may instead be assigned to either used axis and the previous case also applies.) The two sign functions α(j),β(j) take every combination of ±1 exactly once. A normalized exponential row with centered profile hα+kβ has the exact product form
(1/4)(1+tanh(h) α(j))(1+tanh(k) β(j)),
by independent normalization of the two binary signs. The first row has h=a+b,k=−c; the next two have h=a−b and −(a−b), respectively, both k=c. Let u=tanh(a+b),v=tanh(c). The sum of the second and third rows is (1/2)(1+vβ), since their α factors cancel. Therefore by actual column sums the fourth row is
1−(1/4)(1+uα)(1−vβ)−(1/2)(1+vβ)
=(1/4)(1−uα)(1−vβ).
Its centered profile is exactly −(a+b)α−cβ=−A−B−C. Again all missing pair sums are axis-supported.

If at most one axis is used, the three known probability rows are constant within the two coordinate groups of that matching. Their complement in each column is also constant within those groups. By actual positivity the fourth centered log uses that same one axis (or is zero). Thus all six pair sums are supported on it. In every case all six row pairs are multiply balanced, so the earlier all-six theorem gives a real orthogonal lift.

## 2. Four-cycle: log-sum geometry and elementary block reduction

Label the missing edges 01 and 23, so 02,03,12,13 are multiply balanced. Put S=Σ_i g_i and p_i=g₀+g_i. The two fully known complementary partitions (02,13) and (03,12) show S has support at most two.

If it has two nonzero axis components A,B (S=A+B), each of p₂,p₃ is individually A or B. If p₂=p₃ then g₂=g₃. If they differ, p₂+p₃=S and 2g₀=p₁+p₂+p₃−S=p₁, so g₀=g₁. Identical centered log row profiles imply identical magnitude rows since their norm fixes the multiplicative constant. In either case the proved duplicate theorem gives the lift.

If S has support one, all four known cross sums lie on that same axis: two single-axis vectors adding to a nonzero axis cannot have a nonzero off-axis component. The same situation applies if S=0 and the two known cross sums p₂,p₃ happen to be supported on the same axis, or one vanishes (if both vanish, choose any axis). Thus in this case the four products between the row groups {0,1} and {2,3} are each constant within the TWO column groups of the matching. This directly gives reciprocal ratios within those two column groups: each top row has the same ratio of magnitudes at the two positions of a column group, and all bottom rows have the inverse ratio. In particular all four 2×2 MAGNITUDE blocks are positive rank one. Write
 X=[[A u r^T, B w s^T],
    [C v (Jr)^T,D z (Js)^T]],
with positive unit two-vectors u,w,v,z,r,s, block norms A,B,C,D>0, and J the coordinate swap. The swapped column vectors are exactly the reciprocal-ratio result; the row-side vectors are initially independent. The two-row and two-column squared group sums give C=B,D=A,A²+B²=2 as in the earlier squareclass argument. Column norm equations then force either A=B=1, or both r,s have uniform coordinates. Indeed the first left column squared total is A² r₀²+B² r₁²=1, equivalent to (A²−B²)(r₀²−r₁²)=0, and similarly for s. If A≠B the two columns in each group now have identical magnitudes throughout, giving the duplicate-column theorem. If A=B=1, row norm equations give u_i²+w_i²=1 and v_i²+z_i²=1; positivity and unit vectors give w=Ju,z=Jv. Then the explicit signed block matrix
 [[u r^T,u⊥ s^T],[v (r⊥)^T,v⊥ (s⊥)^T]]
where w⊥=(w₁,−w₀), has exactly the required magnitudes and is orthogonal (top and bottom row Gram identities plus zero cross dots r·r⊥ and s·s⊥). Thus this common-axis case closes without requiring the missing pair sums initially axis-supported.

## 3. Four-cycle with two genuinely distinct known axes: exact two-spin obstruction

Only S=0 and p₂,p₃ supported on distinct nonzero axes remain. Denote their actual nonzero axis vectors by A,B and p₁ by C, which may a priori occupy several axes. The identity g₀=(C+A+B)/2 and the other three pair sums give the four centered squared-log profiles
2g₀=C+A+B,   2g₁=C−A−B,
2g₂=−C+A−B,  2g₃=−C−A+B.
Use row labels (s,t)=(+,+),(−,−),(+,−),(−,+) in this order. Choose independent column Walsh signs (a,b) from the axes of A and B; their product ab is the third axis, with an absorbed global sign if the chosen original conventions differ. Write A_0,B_0 for the signed amplitudes of A,B, and C_A,C_B,C_C for C's coordinates in these three sign axes. The actual squared row probabilities are normalized
 exp[s A_0 a+t B_0 b+s t(C_A a+C_B b+C_C ab)].
This follows exactly from the centered log profiles just displayed. For each row set relative signs u=s a, v=t b. Then the same normalized four-point probability law on (u,v) has exponent
 (A_0+C_A t)u+(B_0+C_B s)v+C_C u v.
Take the uniform distribution on the four row labels (s,t). The actual column sums are all one, so the output signs (a,b) are uniform; equivalently
 E[s u]=E[t v]=E[s t u v]=0,
where the outer expectation averages rows and the inner relative-sign law exactly.

For the ordinary two-spin law P(u,v) proportional to exp(H u+L v+J uv) with both signs ±1, its mean m_u(H,L,J) is differentiable in L and
 ∂m_u/∂L=Cov(u,v)=4(P_{++}P_{--}−P_{+-}P_{-+}).
The latter determinant is (e^{2J}−e^{−2J})/Z², because the one-spin fields cancel in each product. Thus if J≠0, m_u is strictly monotone in L with the sign of J throughout all finite H,L. The same applies to m_v in H. This exact monotonicity follows from the explicit four finite terms and positivity, not an approximation.

If C_C≠0, the equality E[s u]=0 reads
(1/4)Σ_{t=±1}[m_u(A_0+C_A t,B_0+C_B,C_C)−m_u(A_0+C_A t,B_0−C_B,C_C)]=0.
If C_B≠0 the two bracketed differences are nonzero and have the same strict sign by the just-proved monotonicity, impossible. Hence C_B=0. The equality E[t v]=0 gives C_A=0 in exactly the same way.

If C_C=0, the two relative signs are independent:
 E[u|s,t]=tanh(A_0+C_A t),   E[v|s,t]=tanh(B_0+C_B s).
The third uniformity condition factors exactly:
 E[s t u v]
 = (1/4)[tanh(A_0+C_A)−tanh(A_0−C_A)]
          [tanh(B_0+C_B)−tanh(B_0−C_B)].
Strict monotonicity of tanh forces C_A=0 or C_B=0.

In both cases C is zero or lies on a single actual Walsh axis. Therefore the two missing pair sums C and −C are also equal-paired. The all-six previous theorem gives an actual real orthogonal lift, finishing the genuinely distinct-axis four-cycle.

Any simple graph with at least four edges on four vertices has either a triangle or a four-cycle (an acyclic graph has at most three edges). These two cases therefore prove the full four-or-more multiply balanced theorem. The transpose gives the column version. A counterexample can have at most three multiply balanced edges on either side, and those graphs must be forests. This does not settle forests of up to three edges nor arbitrary unique signed witnesses.

## 4. Additional star reduction (not used in the four-edge theorem)

If three multiply balanced edges share one row and their nonzero matching axes use at most TWO distinct axes, then this star also gives a lift. This is an optional stronger scoped result, included with exact proof below.

Put row0's squared probabilities b_j>0. For each of the other three rows, b_j B_ij is the square of the positive magnitude product X_0j X_ij, so it is constant or depends on only the one matching sign of that edge. By column sums,
 b_j(1−b_j)=Σ_{i=1}³ b_j B_ij.
If at most two matching axes are used, choose independent used signs α,β (adding an arbitrary unused second sign if necessary). The Walsh coefficient on their product γ vanishes in this last equation. For the two complementary pairs of γ signs, this coefficient is twice the difference of the products of the two b entries in each group: if their sums are S and 1−S, expand S−(b_0²+b_3²)−[(1−S)−(b_1²+b_2²)]=2(b_0b_3−b_1b_2). Therefore b_0b_3=b_1b_2 after labeling the γ groups. Positivity gives vanishing γ coefficient in the log of b as well, i.e. the centered log magnitude g₀ is supported on α,β. All other g_i are p_i−g₀ for their known axis vectors p_i, so likewise their squared rows factor exactly as (1+u_i α)(1+v_i β)/4.

Uniform columns give Σ_i u_i=Σ_i v_i=0. An A-axis edge from row0 forces v_i=−v_0; a B-axis edge forces u_i=−u_0; a zero edge forces both. If exactly two edges use A and one B, write the four pairs as (u,v),(u₁,−v),(u₂,−v),(−u,v₃). Then Σu gives u₂=−u₁, and Σv gives v₃=v. By injectivity and oddness of tanh, the corresponding centered log components have the same equal/opposite relations. Every missing pair sum therefore uses only one axis: rows1,2 have A-components opposite; rows1/2 with row3 have B-components opposite. If exactly one edge uses A, one B, and one is zero, the conditions similarly force the four pairs to be (u,v),(u,−v),(−u,v),(−u,−v); all missing sums again use one axis. The two-B-one-A case exchanges labels.

If all known edges lie on one axis A, use the previous missing-coefficient argument with either of the unused axes: the two missing Walsh coefficients of b(1−b) vanish, hence the two corresponding log coefficients vanish. Thus g₀ and all g_i use the one axis and all six multiply balanced. If all p_i are zero, all missing sums equal −2g₀; the same argument shows both/all missing Walsh coefficients vanish, hence uniform rows. These cover every star using at most two nonzero matching axes. The genuine star with three distinct axes, and path-shaped forests, are still open without other assumptions.
