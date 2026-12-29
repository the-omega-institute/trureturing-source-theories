# RT uniform finite outlier label count, including arbitrary duplicate multiplicities

Actual ordinary CP-rank-gap positive-price finite recovery row with rank-two reciprocal PSD normalized Gram, no-bidirectionally-active, fixed positive-price zero, all positive-price zero contacts pair-only by actual #1571/#1599. Arbitrary number of radius levels. At least three distinct axes, hence m>=7. Actual protected dev suppliers rechecked: ReciprocalPriceOrder blob 84630d5ca7cb379042bae1f4a5f21ce5d9ebc314, ReciprocalPlanarAtomArity blob 6e699ff1c48f4576cde87cfaf1694f8648903320, CollapsingSectorMoments blob ca998c738ab41281c0e37089bdedb0fe2bf5ec04. Use prior actual #1619 duplicate support and exact midpoint identity, #1524 source cap and newly proved high-radius sparsity. The new theorem controls all actual positive-price labels on outlier axes, not just distinct axes.

For epsilon in (0,1], set lambda=epsilon²/8 and H(q)=(ceil(1280/q)+1)^2, the prior uniform high-axis count bound for q∈(0,1]. Let an outlier axis mean its high normalized squared radius >=1+epsilon. Its lower reciprocal radius is <=1/(1+epsilon). There exists an absolute finite K(epsilon) independent of m, t, prices, branches and other levels, such that at most K(epsilon) actual nonzero positive-price labels lie on outlier axes.

## 1. High-radius duplicates impossible at sufficiently small delta

All squared radii D<20 by prior universal min-W source cap delta<=1/(2m+1), t>=14/15 and normalized radius bound A<20. For two distinct actual labels on the same signed ray, #1619 gives two companion distinct-axis rays with common strictly negative normalized dot -h to duplicate vector, companions have mutual normalized dot -1. Actual literal midpoint t C_dd=C_du² gives
 2h=1−D+delta(D+h²).
Cauchy gives h²<=D max squared radius<400 and D+h²<420. If D>=1+q, q>0, and delta<=q/420, the right side < -q+q=0, impossible because h>0. Hence any high signed class of radius squared >=1+q is singleton at delta<=q/420.

## 2. A low outlier duplicate requires a high outlier companion

If D<=1/(1+epsilon), then 1−D>=epsilon/(1+epsilon)>=epsilon/2. Thus 2h>=epsilon/2 by exact duplicate identity, and h>=epsilon/4. In coordinate chart along duplicate unit direction both companions have equal horizontal projection x=−h/sqrt(D), so x²>=epsilon²/16 as D<=1. Write companions (x,u),(x,−v). Their mutual normalized dot -1 implies u v=1+x²>0. Hence at least one vertical square >=1+x² (if both smaller product would be smaller). The squared radius of that companion is at least 1+2x²>=1+epsilon²/8=1+lambda. Thus at least one companion is on a high signed ray of radius squared >=1+lambda. This argument does not assume equal companion radii, nor a fixed choice of companion across duplicate pairs.

## 3. Count all actual outlier labels

First assume delta<=lambda/420. Every high signed ray with squared radius >=1+lambda is singleton by Section 1; there are at most H(lambda) such high labels by high-radius sparsity (one high sign per relevant reciprocal axis because lambda>0). In particular high sign of every epsilon-outlier axis is singleton. For any fixed low signed class on an epsilon-outlier axis, distinct copies have mutual C>1>t, hence strict distinct W. Sort its d actual labels by W. Every consecutive pair forces a duplicate atom with both companion labels strictly between those W by #1619 midpoint strict order. Section 2 ensures at least one high singleton companion of squared radius >=1+lambda. Pick one actual such label for each of the d−1 consecutive pairs; strict price intervals are disjoint, so picks are distinct. Thus d<=1+H(lambda) even if companion axes/radii vary. Since there are at most H(epsilon) outlier axes, number of actual outlier labels <= H(epsilon)[2+H(lambda)].

If instead delta>lambda/420, any signed class of d labels has at most 1+1/delta copies: choose all its d labels. Every unordered pair of copies has C>1 and one active B>=1/t−t>=2delta. These selected directed entries are distinct, their sources belong to this class, and physical coefficients>=1. Sum those d source caps: d(d−1)delta<=d. Hence d<=1+1/delta<1+420/lambda. Across at most H(epsilon) outlier axes, and two signed classes per axis, count <= 2 H(epsilon)(1+420/lambda). This proof also covers all copies without restriction on their price order.

Consequently one explicit uniform bound is
 K(epsilon)=H(epsilon) max(2+H(lambda),2 ceil(1+420/lambda)).
All outlier labels (not just axes) are finite uniformly even as t→1. In a hypothetical sequence with unbounded axis count, deleting all labels on axes beyond any fixed radius threshold leaves only a uniformly bounded number of deleted positive-price nonzero labels. Fixed positive-price zero labels need not be deleted; they are outside the nonzero radius count and the prior side proof already works with them excluded from oriented lists. This does not prove full multi-level closure or uniform count of near-unit labels.

## Exact replay

The companion exact rational script checks the high threshold, low companion radius bound and disjoint interval counting controls. The physical duplicate/contact arguments and high-axis theorem supply universal proof.
