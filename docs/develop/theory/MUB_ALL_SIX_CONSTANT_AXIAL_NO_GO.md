# Complete all-six constant-axial common-Kramers physical quartet exclusion

## The theorem and exact scope

A complex mutually unbiased quartet in dimension six sharing a projective skew antiunitary of square −I cannot have its six quaternionic packet-transition links all row-constant in the magnitudes of their physical axial projections. This is the complete exclusion of this constant-axial six-link physical class, including unequal magnitudes, not just a thin algebraic subset. It is not a proof of the unrestricted dimension-six MUB conjecture, nor an exclusion of common-Kramers quartets with nonconstant links.

Use the previously established exact physical results in the project: #1629 eliminates differing complex quartet lifts with a dependent induced quaternionic prior triple; #1573 eliminates the physical Fourier pair branch via the credited primary Jaming restricted no-four result; the constant-axial central-star pair classification gives both side magnitudes in (0,1) and the reciprocal relation below, with the balanced D0 case excluded by the explicitly credited Brierley–Weigert restricted D0 theorem. The actual alternative-H2 matching sign-frustration theorem ensures distinct projective axial sign columns for any two incident constant-axial links in the remaining chart. The prior complete equal-axial no-go excludes equal squared magnitude constants on two such incident links. The unequal-rotor homogeneous resultant was then factored exactly, and its singular sum branch completely eliminated in the preceding independent-testable proof. We use these actual physical input suppliers, not arbitrary scalar profile data.

In particular, at each fixed anchor the three directed side-specific squared axial constants x1,x2,x3∈(0,1) are pairwise distinct; their three actual incident pair chirp branch signs eps_ij∈{±1} have product −1. Each pair satisfies precisely the necessary non-sum resultant relation
 9x_i x_j(x_i+x_j−2)+3(x_i+x_j)−2
   +eps_ij 9√(x_i x_j)(1−x_i)(1−x_j)=0.          (1)
The sign parity is the actual physical majority-sign frustration together with the fact that a simultaneous global reversal of the target quaternion frame conjugates its quadratic cubic chirp. The remaining proof below is self-contained real algebra from these necessary physical conditions.

## 1. A new exact three-target symmetric identity

Since the three eps_ij multiply to −1, choose signs sigma_i∈{±1} with sigma_i sigma_j=−eps_ij simultaneously. For example sigma_1=1, sigma_2=−eps_12, sigma_3=−eps_13, and the remaining condition follows from the parity. Let t_i=sigma_i√x_i. These are algebraically chosen signed representatives used only in the argument; no actual physical orientation is changed. Pairwise distinct x_i imply the three t_i are distinct real numbers, all nonzero in (−1,1). Equation (1) now says every pair of the three signed values solves the SAME symmetric polynomial
 H(t,u)=9t²u²(t²+u²−2)+3(t²+u²)−2−9tu(1−t²)(1−u²)=0.         (2)

Write E=t1+t2+t3, F=t1t2+t1t3+t2t3, G=t1t2t3. For any pair t,u and its complementary remaining root r, the pair sum p=t+u=E−r and pair product q=tu=F−r(E−r). The literal polynomial H(t,u) in the symmetric pair variables is
 H=9p²q²+9p²q+3p²−27q³−36q²−15q−2.
Substitute p=E−r,q=F−r(E−r), and take the ordinary polynomial remainder in r modulo r³−Er²+Fr−G. The exact remainder is C0+C1 r+C2 r², with
 C0=−9E³G+9E²F²+9E²F+3E²+36EFG+18EG−27F³−36F²−15F−18G²−2,
 C1=−9(F+1)(E³−3EF−E+3G),
 C2=3(3E²F+3E²+3EG−9F²−12F−4).
This polynomial identity is directly verifiable by finite expansion or the companion exact rational-polynomial replay. For each of the three distinct roots r, both the cubic and the substituted H vanish by its own complementary pair (2); hence this remainder vanishes at three distinct points. A polynomial of degree at most two with three distinct roots is identically zero and all C_i=0.

If F=−1, C2/3=0 yields 3EG−1=0. Substituting this in C0 at F=−1 gives C0=−2−18G²<0, contradiction. Thus F≠−1. From C1=0 obtain K=E³−3EF−E+3G=0. The exact identity
 C2/3−E K=−(E²−3F−2)²
then gives E²−3F=2. From K=0 this also gives E+3G=0. In particular
 S=x1+x2+x3=t1²+t2²+t3²=E²−2F=(E²+4)/3≥4/3.             (3)
Moreover E²=9G²=9x1x2x3, so S=(4+9x1x2x3)/3. The latter is strictly >4/3 here, but the weak lower already suffices. This is a new intrinsic actual three-link identity derived from the exact necessary physical chirp constraints, rather than a separate conjectured Gram inequality.

For clarity this one-anchor algebra is not internally inconsistent: the cubic with E=1/2,F=−7/12,G=−1/6 is 12r³−6r²−7r+2=0 after scaling. Its three distinct nonzero roots lie respectively in (−4/5,−3/5), (1/5,3/10), (9/10,99/100), by exact endpoint signs and degree. Their squared magnitudes are distinct within (0,1); the same remainder identity has C0=C1=C2=0 for those E,F,G, so all pair equations H hold. This is only an algebraic local control, not a quaternionic or physical triple construction. The actual no-go comes from combining anchors and the reciprocal edge law.

## 2. Global reciprocal contradiction

For any real x1,x2,x3 in (0,1) write S=sum, P=sum_{i<j} x_i x_j, R=x1x2x3>0. The exact product (1−x1)(1−x2)(1−x3)≥0 yields P≥S−1+R. Thus
 product_i (1+3x_i)=1+3S+9P+27R
 >=12S−8+36R
 >=8+36R
 >8.
The second inequality is precisely (3) at each actual anchor. Consequently for EACH of the four actual bases X,
 product_{Y≠X} (1+3x_{X,Y})/2 > 1.                      (4)

But the actual constant-axial pair classification gives the opposite side magnitude x_{Y,X}=(1−x_{X,Y})/(1+3x_{X,Y}). Therefore, for each of the six unordered links XY, its two directed factors satisfy the literal identity
 [(1+3x_{X,Y})/2] * [(1+3x_{Y,X})/2]=1.
The product of all four anchor quantities in (4) is accordingly EXACTLY1, by regrouping the 12 factors into six reciprocal edge pairs. The four strict inequalities make the same product strictly greater than1; contradiction.

This closes the entire all-six constant axial chart of actual physical common-Kramers quartets. All boundary exclusions were supplied by the proved prior actual geometry, and the only new inference beyond those established suppliers is the three-target symmetric identity and the global reciprocal product contradiction. No claims are made for quartets with nonconstant physical axial links, no generalized probability statement is made, and the known restricted Fourier and D0 results are credited, not presented as new proofs.

## 3. Exact replay scope

The companion rational-polynomial replay derives the symmetric pair expression, computes the exact cubic remainder and checks its coefficients and the decisive square identity. It verifies the F=−1 contradiction, the nonvacuous local algebraic-control cubic signs and all coefficients, and the actual reciprocal product identities/strict estimate on exact rational controls. The earlier two exact resultant/quotient scripts separately supply the prerequisites for (1), and the previously reviewed physical chirp-sign and all-six sign-frustration proofs supply its actual applicability.
