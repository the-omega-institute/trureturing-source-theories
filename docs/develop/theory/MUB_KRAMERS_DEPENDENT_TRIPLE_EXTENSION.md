# Every dependent quaternionic H³ MU triple extends to the published three-parameter quartet family

**Theorem.** Let three pairwise mutually unbiased quaternionic ray bases in H³ be dependent, meaning some choice of one ray from each is right-linearly dependent. Then they are equivalent to the first three bases of Chterental–Đoković Example5.6, hence admit a fourth MU basis in that published family. In particular no dependent triple is maximal under inclusion. No claim is made that every independent triple extends, that the quartet itself is new, or that the full published Problem6.3 is solved. This is an additional exact classification component, complementary to the all-or-none dependence dichotomy and the exhaustive classification of quartets with at least one dependent face.

Primary context: Chterental–Đoković arXiv:0708.4051, Theorem5.4 classifies quaternionic MUB triples into six normalized parameter families and Example5.6 gives specific quartets; Problem6.3 asks classification of all maximal sets. MacGregor Hexagon2612.01010v2 §§1–2 provides the order-three quaternionic Fourier normal form and the dependent repeated-profile/shared-equilateral-vertex criterion. Here we identify every dependent triple directly with an extendible Example5.6 subfamily using Gram geometry, without assuming an a priori common reflection or extracting from the six-family case list.

## 1. Common reflection forced by just one dependent face

Normalize one basis A to I, with the other two B,C represented by diagonal-Fourier quaternionic phase vectors p^B,p^C. By the primary dependence criterion their A-anchor profile repeats a row pair r≠s; hence the two equilateral vertex sets
 T_U={p^U_r ω^j conj(p^U_s):j∈F3}, U=B,C,
intersect. Pick a common actual vertex z. Independent cyclic Fourier column relabels make p^B_r conj(p^B_s)=p^C_r conj(p^C_s)=z. Common diagonal left unitary multiplying row r by conj z makes p^B_r=p^B_s and p^C_r=p^C_s, preserving every coordinate ray of A. Permute coordinate rows so r,s become 0,1; as all F3 permutations affine, the Fourier-diagonal ray form and equality of chosen two row phases are preserved.

The ordinary row0,1 swap reflection S then preserves all three bases. Its one-dimensional minus space has unit m=(e0−e1)/sqrt2 and its plus space has quaternion dimension2. Each basis has one fixed plus ray and two transposed rays of the form (g_i±m)/sqrt2, i=0,1,2, where g_i is a unit plus vector (normalize the Fourier index1 ray's nonzero minus coefficient as in the quartet classification). The fixed ray is the unique plus quaternion line perpendicular to g_i. This works for all pure and constant profiles too.

## 2. Exact three-vector Gram coplanarity

Pairwise MU across the transposed pairs gives |<g_i,g_j>±1|²/4=1/3. Thus <g_i,g_j> is purely imaginary and has squared norm1/3. Write the three normalized offdiagonal axes h01,h02,h12=sqrt3 times these Gram entries. They are unit imaginary quaternions. Set the actual Gram entries G01=h01/sqrt3, G02=h02/sqrt3,G12=h12/sqrt3.

Project g_1,g_2 off the unit quaternionic line g_0. Their residual squared norms both equal 2/3. They lie in the one-dimensional quaternionic orthogonal complement of g_0 in the plus space. Therefore their inner product achieves equality in quaternionic Cauchy–Schwarz, with squared norm 4/9. Its explicit value is
 G12−conj(G01)G02 = h12/sqrt3+h01 h02/3
because h01 is imaginary. Taking norm square gives
 4/9=1/3+1/9+(2/(3sqrt3)) Re(conj(h12) h01 h02).
Hence Re(conj(h12) h01 h02)=0. For pure imaginary axes this is exactly the scalar triple product h12·(h01×h02), since h01h02 has real part −h01·h02 and imaginary part h01×h02. Therefore the three axes lie in one real plane (or a line) in Im H. No nondegenerate planar determinant assumption is needed.

Simultaneously right rephase all g_i AND m by one unit quaternion so their Gram axes rotate into Span(i,j) and h01=i; this preserves the original three ray bases. Write h02=A_axis, h12=X_axis. Choose the unit planar B_axis=−i X_axis A_axis; planar triple product stays in the plane, and −i B_axis A_axis=X_axis exactly by unit imaginary squares. Choose any unit planar C_axis. Put a=−1/2+(sqrt3/2)A_axis, b=−1/2+(sqrt3/2)B_axis, c=−1/2+(sqrt3/2)C_axis. These are allowed Example5.6 parameters.

## 3. Extend by literal Gram equivalence

The first three published bases I,F,A(a,b,c)/sqrt3 have the plus-complement vectors
 g'_0=(1,0), g'_1=(i/sqrt3,−i sqrt(2/3)),
 g'_2=(A_axis/sqrt3,−b A_axis sqrt(2/3))
in the same row0,1 reflection coordinates, as derived entrywise in the all-dependent quartet classification. Their normalized Gram axes are i,A_axis,−i B_axis A_axis=X_axis, exactly the actual three-vector Gram of the given triple. Equal Gram matrices induce a quaternionic-linear isometry on their plus spans by the norm-of-linear-combination identity; both spans are all H² because g0,g1 are unit with inner product modulus1/sqrt3<1. Extend the plus unitary by aligning m with the published minus unit vector. It maps the original three transposed pairs and their unique fixed plus rays to the published first three bases, so it is a common unitary equivalence of the triples.

The fourth published basis B(a,b,c)/sqrt3 is MU to these three by Example5.6 (and its Gram check is explicitly replayed in the dependent-quartet classification). Pull it back via this actual unitary: it gives a fourth MU basis for the original dependent triple. No new existence claim for the known Example5.6 quartet is used, only its exhaustiveness as an extension class for every dependent triple.

Consequently, in the publicly posed maximal-family classification, any maximal set of size three must be independent; any quartet with a dependent face is the published family by the separate dependence dichotomy and complete dependent-quartet classification; any extra quartet must be all-independent. Pairs are always extendible by the standard order-three quaternionic Fourier normal form and a complex chirp basis (a single basis also extends). Thus, with maximum four already established by MacGregor, excluding all-independent quartets would finish the set-level classification of maximal sizes and types (all independent triples maximal, the known Example5.6 family exhaustive among quartets); if all-independent quartets exist, their own classification and independent-triple extendibility still require further work. No assertion of worldwide novelty is made solely from absence of search results.
