# General near-minimum symmetric torsion cap and projected lattice-simplex equivalence

Let \(s\ge2\) and \(d\ge2\). In an onto integral matrix from a unit-box fibre with an integral target, prescribe actual free-span rank \(s\), codimension one, exactly \(s+1\) endpoint-forced coordinates, and free-lattice saturation quotient \((\mathbb Z/d)^s\). Put \(P=d^s\). Fix an integer coprime cap
\[
 P<B<P+d^{s-1},\qquad \gcd(B,d)=1.
\]
Then the intrinsic parameters are attainable **if and only if** there exist \(s+1\) integer vertices \(w_0,\ldots,w_s\) of a lattice simplex in \(\{0,\ldots,d\}^s\) such that:

1. The normalized full volume \(\left|\det(w_1-w_0,\ldots,w_s-w_0)\right|=B\).
2. For each \(1\le k\le s-1\), every \(k+1\) selected vertices and each projection onto \(k\) distinct coordinate axes give a normalized projected \(k\)-simplex volume at most \(\lfloor B/d^{s-k}\rfloor\).

Every attaining simplex yields a genuine actual positive-unit-box free face with arbitrary prescribed residual torsion class, and a complete feasible-scale spectrum for that construction (positive multiples of the class order). This extends both the symmetric rank-two gap and the rank-three cube volume equivalence. For \(s=2,3\) all proper projected conditions are automatic by the interval and square triangle-volume bounds. In higher rank the extra projected conditions are genuine geometric restrictions.

**Necessity.** In a unimodular basis with saturated free span horizontal, free-lattice equality is \(d\mathbb Z^s\). Sign-normalize the endpoint-forced columns inward. Each of their vertical heights is nonzero and all have the same sign, as a zero height, or two heights of opposite sign, permits inward movement compensated by an arbitrarily small real free correction at a simultaneous strict free point. Reverse vertical sign if needed. Every full minor formed by an independent free \(s\)-tuple and one forced column is \(d^s\) times a nonzero integer times its positive integer height. The strict bound \(B<2d^s\) forces every height to be one and each independent divided free tuple unimodular. Choose an actual free tuple and set it as \(d e_1,\ldots,d e_s\). The forced columns are \(w_j+v\). Mixed minors using \(s-1\) of the chosen free columns and two forced columns bound all pairwise coordinate differences by \(B/d^{s-1}<d+1\); hence all such differences have absolute value≤d, and all vertices translate into the stated cube. For each choice of \(k+1\) forced columns and the \(s-k\) chosen free coordinate axes complementary to a projection, subtract one forced column from the other forced columns and expand on the height row. The full determinant has absolute value \(d^{s-k}\) times the projected \(k\)-simplex determinant. This proves condition 2. Every mixed full minor includes at least one free column and is divisible by \(d\); the unique all-forced panel must attain coprime \(B\), proving condition 1.

**Sufficiency.** Take two free copies of each \(d e_i\), and exactly the specified forced \(w_j+v\), all with unit caps, target \(y=\sum (d+u_i)e_i\), \(0\le u_i<d\). Heights enforce all forced zero, and both free copies with coefficient \((1+u_i/d)/2\) are strictly feasible. This gives actual free span and torsion, and onto follows from coprime full minors \(d^s\) (all free types and one forced) and \(B\) (all forced). Any nonzero mixed full minor uses different free coordinate types (duplicate makes it zero); expanding with the chosen free columns and height row gives exactly the projected volume expression above. Hence all mixed minors≤B and the exact max is B. At scale \(m>0\), forced coordinates stay zero and the two counts of each free type must sum to \(m(d+u_i)/d\in[m,2m)\). Integer feasibility iff \(d\mid m u_i\) for all i by splitting each sum into two counts within \([0,m]\). This is the order-spectrum claim.

**Rank four, \(d=2\).** Every admissible coprime candidate in the near-min interval is attainable. Exact grid enumeration gives:

| B | Raw normalized-volume simplices | Satisfying all proper projected conditions |
|---:|---:|---:|
|17|12288|2304|
|19|5952|1920|
|21|3264|3264|
|23|1152|1152|

All counts are unordered five-point subsets of the 81-point grid; the exact replay examines all 25,621,596 such subsets. For each qualifying volume it tests every projected tetrahedron of the five vertices (all five omissions and all four coordinate omissions), requiring \(2\lvert\det\rvert\le B\). Lower dimensional projected conditions are automatic: interval differences≤2, projected triangle determinant≤4. The first witness for B17 consists of zero and \((0,0,1,2),(0,1,2,0),(1,2,1,1),(2,0,2,1)\); for B19 zero and \((0,0,1,2),(0,1,2,0),(1,2,0,1),(2,0,1,1)\); B21 same as B19 with last vertex \((2,0,2,1)\); B23 same as B21 with penultimate vertex \((1,2,0,2)\). All four are valid actual constructions by the proved iff. In contrast rank3,d2 has forbidden B11. No classification for arbitrary larger \(s,d\), arbitrary codimension, or defect-preserving literal categorical maps is asserted.
