# The inessential extension of Hall Proposition 2.16 is false (two-tetrahedron solid torus)

## Exact target, distinction and priority

Layne Hall, *Three-manifolds that do not admit veering triangulations*, arXiv:2610.37057v1 (October 2026), §2.1 sets the standing manifold class to orientable compact irreducible 3-manifolds with nonempty boundary consisting of tori. In §2.4 Proposition 2.16, an invariant total order on lifted cusps implies every **essential** ideal triangulation is coorientably branchable. Immediately following that proposition the paper suggests the essentiality hypothesis might be removable. The literal extension to all ideal triangulations in the standing manifold class is false, as follows. This is distinct from the already independently established negative answer to Hall's §2.3 question concerning an invariant extension of an acyclic branching (two separate assertions). The present example is branchable without a coorientation; it does not refute the stronger *unoriented* branchability empirical observation in the next sentence. It is not hyperbolic, nor is any hyperbolic-only extension settled by this example.

Primary Hall reference https://arxiv.org/html/2610.37057v1, Definition 2.12 and Fact 2.14, Proposition 2.16 and Remark 2.18. The latter identifies the invariant-order property on a single cusp orbit with relative convexity of the peripheral subgroup. The current example has a singleton cusp set, so it requires no ordering theorem. Project priority search for inessential cusp order / Hall branchability on protected source and core PRs, beyond the separately sealed acyclic-order theorem, found no matching example. A bounded primary literature search found Hall's exact statement, not a prior counterexample to it. No broader historical or hyperbolic claim.

## Actual gluing and topology

Take two oriented tetrahedra named 0,1, vertices 0,1,2,3, with the following four face-pairings. A row (i,a,j,b,p) identifies face missing a of tetrahedron i to face missing b of j, by the permutation p of the four vertex labels:

    (0,0,0,1,(1,0,2,3))
    (0,2,1,0,(1,3,0,2))
    (0,3,1,1,(3,2,0,1))
    (1,2,1,3,(1,2,3,0)).

All four permutations are odd, so the face pairing is orientable with the indicated tetrahedron orientations. They pair all eight distinct face occurrences. Signed edge union-find gives precisely two edge owners, valences 1 and 11, with no edge reversal. The two cyclic edge links traverse exactly their respective numbers of wedges. All eight corner triangles are in one connected vertex link; on the link the endpoint quotient has four vertices and the face identifications give twelve edges and eight triangles, so it is an orientable connected closed surface of Euler characteristic zero, hence torus. The dual graph is connected. This is a valid oriented ideal triangulation of a connected compact manifold M with exactly one torus boundary, not just a formal incidence diagram.

The usual dual spine (one generator per non-tree dual face, one relator per edge cycle) gives its fundamental group. Choose the second face pairing as the dual spanning tree. Label the first, third and fourth pairings g1,g2,g3; a forward crossing contributes that generator, a reverse crossing its inverse. The two oriented edge cycle words are

    g1,
    g3 g2^{-1} g1 g2 g3 g3 g1^{-1} g2^{-1}.

After g1=1, the second freely reduces to g3^3 g2^{-1}, eliminating g2. Thus π1(M) is infinite cyclic.

For completeness, this forces M to be a solid torus, not merely a group-Z pseudomanifold. In its orientable prime decomposition exactly one factor contains the torus boundary. That factor has nontrivial fundamental group by half-lives-half-dies (the image of the torus H1 in its H1 has rank one). The free product of factor groups is Z, hence the boundary factor has group Z and every other closed factor is simply connected. By the Poincaré theorem the closed factors are S³. The boundary prime factor is irreducible. Its torus π1≅Z² cannot inject into Z; the Loop Theorem gives a compressing disk, and compression of a torus boundary in an irreducible compact connected orientable 3-manifold yields a sphere bounding a ball. Reattaching the one-handle gives a solid torus. These are standard Loop Theorem/prime decomposition facts; see A. Hatcher, Notes on Basic 3-Manifold Topology, §1.2 item (3), https://pi.math.cornell.edu/~hatcher/3M/3Mfds.pdf (compressible torus surgery), and standard half-lives-half-dies. The solid torus has surjective peripheral inclusion onto its Z fundamental group, so its universal cover has only one lifted boundary component (the index of that peripheral image is one). Consequently its ideal cusp set has one element. The singleton total order is invariant under π1. Every edge connects that same lifted cusp to itself, so this triangulation is indeed inessential.

## No coorientable branching (complete literal finite certificate)

Orienting every edge owner gives exactly 2²=4 possible global orientation assignments. For any triangular face, a locally acyclic edge orientation is equivalent to excluding the two directed 3-cycle orientations. In local increasing vertex order a<b<c, write u,v,w for the bits on ab,bc,ac (each includes the signed edge-transport parity). A cycle occurs exactly when u=v and u≠w. The attached exact replay builds the true owner quotient, checks signed transports, then tries all four global assignments and verifies at least one directed triangle cycle in each. Hence no locally acyclic edge orientation exists. By Hall Fact 2.14 (coorientable branching iff locally acyclic edge orientation), no coorientable branching exists.

This contradicts the possible removal of essentiality in Proposition 2.16 with all its other hypotheses retained. The proof is tiny because a compressible torus boundary is allowed in the stated standing class. Essentiality cannot be dropped at this level of generality. It leaves the analogous question restricted to hyperbolic or boundary-incompressible manifolds untouched.

## Explicit ordinary (not necessarily coorientable) branching witness

For tetrahedron 0 order its local vertices as (2,1,0,3), and for tetrahedron 1 as (0,2,1,3). In each triangular face the middle vertex in the induced order determines the unoriented long edge (between the two extreme vertices). Every literal face pairing above maps its middle vertex to the middle vertex of the paired face. Hence these local orders define an ordinary branching by Hall Fact 2.14. The appended replay checks all 24² ordered pairs and finds exactly four (local-order solutions) satisfying the face-long-edge equality, including this witness. This confirms that the example specifically refutes the coorientable implication, not the distinct possibility that every inessential triangulation with cusp order is ordinarily branchable.
