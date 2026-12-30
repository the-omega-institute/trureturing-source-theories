# Regular signed reconstruction excludes every compatible real reflection symmetry

Dec31 cycle. In the exact regular opposite-pair reconstruction (positive definite fourth-square matrix B) for quaternionic qutrit MU pairs, there cannot be a first pair X with a common real rank-one reflection P preserving both of its intrinsic complex ray sets and compatible with the signed intrinsic pairing. Here compatible means P's negative real line is the exceptional E line or is a real line in the common plane L in the canonical signed chart. This is a genuine physical quaternionic obstruction for this symmetry class, not a general rank33 exclusion or a theorem for arbitrary X. Singular B is included only if its admissible fourth line is P-invariant.

## 1. Reflection covariance and uniqueness of the opposite pair

Let P=I−2 h h^T on the common real coordinate space for a real unit h wholly in E or L. This orthogonal reflection is block-diagonal E versus L. It acts on each complex chart by unitary conjugation and commutes with the signed block quaternion rotation Q: that rotation has scalar quaternion entries on E and separately on L, so any real block-diagonal matrix commutes with it. The real weight operator T_R on E-L cross entries and block-diagonal entries commutes with conjugation by P; likewise the imaginary skew parts are preserved as their L mode and cross subspace, so full cross pairing T commutes with this conjugation. Thus P acts as the same quaternionic reflection in the two physical charts.

If P preserves both ray sets of actual X, then P S_X P=S_X, hence U=T(S_X) invariant. The operator B=4I/3−Σ_i P_i² is invariant because it only depends on U and an orthonormal operator basis change preserves its square sum. In the regular case, the previously proved unique fourth line Q_4 in U^perp satisfies Q_4²=B, hence conjugation by P must preserve that line. (In singular B this holds when that fourth line is assumed invariant.) Therefore the constructed opposite S_Y=(U⊕R Q_4)^perp is P-invariant. Its two individual centered Cartans are unique as proved by the commutator/Hodge criterion. P must permute these two actual Cartans, and so either preserve both ray sets individually or exchange them.

## 2. Rank-one reflection cannot exchange a complex MU pair

Suppose it exchanges two complex qutrit MU ray sets C,D. With actual unitary representative matrix C, after adjusting the phases and labels of D we may take D=P C. Their relative flat matrix would be
 C^* P C=I−2 u u^*, u=C^* h, ||u||=1.
Each offdiag squared modulus must be1/3, giving 4 p_i p_j=1/3 for all distinct i,j with p_i=|u_i|². In particular p_i>0; comparing products yields all p_i=1/3. But then each offdiag square is 4/9, not 1/3. Thus exchange is impossible. P preserves both opposite ray sets individually.

The actual quaternionic basis rays corresponding to the intrinsic complex rays are therefore preserved as sets in all four bases, by one and the same quaternionic unitary P commuting with the physical coordinate rotations. No claim that P preserves arbitrary complex dimension-six lifts is needed.

## 3. Common rank-one quaternionic reflection contradicts all-independent quartet

The quaternionic eigenline of P with eigenvalue -1 is H h, and its +1 eigenspace is the quaternionic two-plane h^perp. A permutation of three rays of a basis induced by involution P is either identity or a transposition. If all fixed, every fixed quaternionic line must lie in one of these two eigenspaces: for unit x, Px=x a implies a²=1 and quaternion unit a real ±1. A complete basis of fixed rays must include the unique negative eigenline H h, since it spans H³. At most one of four pairwise quaternionically MU bases can contain that same ray.

If the permutation is a transposition it has a single fixed ray. That ray cannot be the negative eigenline, because the two other rays would then lie in h^perp and P is scalar +1 there, preserving them separately. Hence every transposition basis has its fixed ray in the common quaternionic positive two-plane. At least three of the four bases have transpositions, giving three actual rays from different bases in the same quaternionic two-plane, contrary to all-independent condition. (The fixed-basis case also has positive-plane rays, but not needed.) This proves the obstruction.

The theorem is valid for any first-pair real reflection of this kind, independently of how that symmetry was discovered. For example it includes singular-H product-zero direction configurations where the actual computational/Fourier pair parity involution's distinguished negative axis aligns with E or a real L axis, but the theorem itself does not assume product-zero. The remaining generic rank33 chart has no such assumed reflection. The proof is exact analytic; the only scalar obstruction is the equal offdiag rank-one-reflection identity. Companion replay checks this polynomial identity and finite permutation possibilities (three labels).
