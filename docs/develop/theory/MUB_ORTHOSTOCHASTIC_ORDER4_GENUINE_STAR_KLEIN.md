# The genuine three-matching star forces the Klein four magnitude family

This short exact argument closes the final star case left in Section4 of `dec31-orthostochastic-four-multiple-ising-closure-proof.md`. Let B be any strictly positive real doubly stochastic 4×4 matrix, with three multiply balanced row pairs incident to one central row. If the three nonzero equal-product matchings are distinct, B is necessarily exactly a Klein four group-circulant matrix after relabeling rows and columns. In particular it is orthostochastic, independently of any other naive equations. Together with the ≤2-matching star result, ANY three-edge star of multiple witnesses in a positive naive matrix suffices for lift.

Write the central squared row as b=(a,b,c,d)>0 with a+b+c+d=1. (The scalar b in this notation is its second entry.) The products of central row entries of B with another squared row are the SQUARES of the actual positive magnitude products. Equal pairing and the three distinct matchings let us label the three product arrays
 P₁=(u,u,v,v),    P₂=(w,z,w,z),    P₃=(m,n,n,m).
Put f_j=b_j(1−b_j). Actual column sums give P₁+P₂+P₃=f, since the central row product with itself is b_j². Taking the centered contrast (+,+,−,−),
2(u−v)=f₀+f₁−f₂−f₃=2(ab−cd).
The last equality follows by writing (a+b) and (c+d) as complementary sums and expanding their squares. Thus u−v=ab−cd.

The actual neighbor row1 is P₁ divided coordinatewise by the central positive row b. Its row sum one gives
 u(1/a+1/b)+v(1/c+1/d)=1.
Substitute u=v+ab−cd. Since
1−(ab−cd)(1/a+1/b)
 = 1−(a+b)+cd(a+b)/(ab)
 = c+d+cd(a+b)/(ab)
 = cd(1/a+1/b+1/c+1/d),
and the sum of positive reciprocals is nonzero, this forces v=cd, u=ab. Therefore row1 must be (b,a,d,c). The same proof on the other two matchings forces row2=(c,d,a,b) and row3=(d,c,b,a).

Thus the actual B is
[[a,b,c,d],[b,a,d,c],[c,d,a,b],[d,c,b,a]].
Its magnitude matrix is the entrywise absolute value of the standard real quaternion left-multiplication matrix of the unit quaternion √a+√b i+√c j+√d k, since the sum of squared quaternion components is a+b+c+d=1. The quaternion norm is multiplicative, hence this real linear matrix is orthogonal. This establishes the claimed exact lift.

Consequently the complete real positive graph theorem now closes every multiply balanced graph containing a triangle, a four-cycle, or a three-edge star. In particular ≥4 edges always suffice. A potential counterexample with exactly three multiply balanced edges must have graph equal to a four-vertex PATH on each side on which there are three edges; with fewer than three edges the theorem asserts nothing. No unrestricted Chen–Dey order-four result is claimed.
