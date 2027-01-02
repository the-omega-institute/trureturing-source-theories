# Rank-four n5: exact cross-row Spin(6) wedge transport

This is a supplementary necessary relation for the actual anchored chart in jan02-rankfour-spin6.md, not a full rank-four classification.

Fix one pair of settings in the anchored chart, with balanced Hermitian involutions H_bc and unit simple bivectors β_bc=L(H_bc) in R^6. The literal normalized overlap matrix has blocks uI+i v H_bc and is √n times a unitary block matrix; zero row/column sums remove the linear terms. For distinct b,b' its row orthogonality is
 Σ_c H_bc H_b'c = −n/(n−1) I.
The corresponding column identity holds with the summation indices interchanged, reversing the product order if needed. Taking Hermitian parts shows the sum of the trace-free anticommutators is zero.

In the same fixed real Hodge basis as the previous dossier, the trace-free anticommutator of two traceless Hermitian spinor generators is the injective real linear grade-four image of the exterior product of their two Spin(6) bivectors. This follows from the Clifford product of grade-two forms: the symmetric product has only scalar and exterior grade four, and the chiral volume identifies grade four with grade two on the spinor module. To avoid relying on orientation conventions, the companion replay gives a direct complete matrix verification independent of this description. The 15 literal traceless Hermitian Pauli tensor matrices basis maps via (1/2)dρ(iH) to a basis of real skew 6×6 matrices. For all 225 ordered basis pairs it computes both the wedge-four coefficient vector in the same fixed coordinate basis and the trace-free anticommutator coefficient vector in the Pauli basis. The exact linear map between these vectors has rank 15 and agrees on all pairs. Bilinearity proves the claimed injective identification for arbitrary actual linear combinations.

Consequently the actual cross-row and cross-column wedge equations are
 Σ_c β_bc∧β_b'c=0  (b≠b'),
 Σ_b β_bc∧β_bc'=0  (c≠c').
No local four-setting assumption is needed beyond the balanced incident triangle holonomies; this follows from actual pair block unitarity in the anchor chart.

For each column c choose a unit normal w_c to all five planes of that column, which exists by the isotropic row/column theorem. Suppose the five chosen w_c are linearly independent. Let W=span(w_c), dim W=5, and take a nonzero v∈W^⊥. For distinct rows b,b', set
 ζ_c= * (β_bc∧β_b'c),
the real Hodge dual in R^6 of their wedge-four. As both planes lie in w_c^⊥, ζ_c lies in w_c∧w_c^⊥: this is immediate in an orthonormal basis with w_c first. Write ζ_c=w_c∧z_c. The exact wedge equation gives Σ ζ_c=0. Contract with v, perpendicular to all w_c. Then Σ_c <v,z_c> w_c=0. Independence forces <v,z_c>=0 for every c, so all ζ_c lie in Λ²W. If β_bc and β_b'c span four dimensions, their wedge-four is a nonzero decomposable four-form, and ζ_c is the nonzero bivector of its orthogonal complement. Since the latter plane lies in W, v lies in the original four-dimensional span:
 v ∈ span(P_bc,P_b'c)
for every c and every transverse pair of row planes. The same conclusion with row/column swapped holds whenever chosen row normals are independent. For nontransverse pairs ζ_c=0 and the lemma deliberately makes no stronger assertion. If the five normals are dependent, the contraction coefficients instead lie in their exact linear relation space; no independence is assumed for the general chart.

This constrains a potentially generic rank-four physical chart by a single common vector lying in every four-dimensional transverse pair span within each column (and analogously rows). It does not imply all planes share a common normal or the whole 4-UM is reducible. The remaining dependent-normal and global compatibility cases remain open; no user KPI or independent open-problem claim.

Replay: 225 exact literal matrix anticommutator/wedge pair identities, grade-four map rank 15, and 50 exact rational independent-normal transport panels pass. These test the geometry and sign convention, not existence of a physical quartet.
