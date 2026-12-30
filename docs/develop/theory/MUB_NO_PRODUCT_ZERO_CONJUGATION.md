# A complex qutrit MU pair has no product-zero two-plane odd under a conjugation

Dec31 08:49 SGT. Strengthens the earlier exact fifteen-plane singular subspace classification. Let A,B be any two complex MU orthonormal frames in C³, and let K be ANY antiunitary involution on C³. Let S_AB be the four-real-dimensional span of the two traceless diagonal projector spaces. If its K-odd intersection has dimension2, it must be one of the six graph-type planes, not any of the nine product-zero planes. This theorem is purely complex qutrit geometry and does not require a quaternionic quartet, signed angle, constant axial profile, or pure-L mode. It excludes the entire product-zero total-odd2 branch remaining in the signed-spectrum classification. Graph-type oblique cases remain open.

## Exact proof

The complete singular-plane classification (dec30-mub-intrinsic-anticommutation.md §2) is an exact classification of any real 2D linear subspace of singular matrices in S_AB. Every Hermitian matrix odd under an antiunitary conjugation K is imaginary skew in a K-fixed real basis, hence singular in odd dimension3. Thus if the total odd intersection has dimension2 it must be one of the fifteen classified planes. (Dimension>2 is already excluded by that finite plane classification.) The product-zero planes are direct sums of one line of traceless singular diagonal matrices in A and one line of traceless singular diagonal matrices in B.

Assume such a product-zero plane is K-odd. The surviving nonzero diagonal matrix from each of the two bases has three distinct real eigenvalues lambda,-lambda,0, lambda≠0. Since K sends H to -H, it must exchange the two nonzero eigenlines and fix the zero eigenline. Therefore K preserves BOTH actual complex basis ray sets, and its induced permutation on EACH is a transposition (exactly one fixed line). This conclusion needs actual product-zero plane membership, not simply that K has fixed lines somewhere.

Normalize the actual complex MU pair as A=I,B=F where F_ij=omega^(ij)/sqrt3 (standard unique complex Hadamard of order3, actual row/column phases and ray relabels). K preserves the standard coordinate rays, hence in this chart acts as
 (K v)_i=d_i conjugate(v_(sigma^-1(i))),
where |d_i|=1 and sigma is the induced permutation of A. Every transposition of three labels in Z3 is an affine reversal sigma(i)=-i+b, b∈Z3; it is its own inverse.

Applying K to the j-th Fourier ray gives exactly
 (K F_j)_i=d_i omega^(-sigma^-1(i) j)/sqrt3
          =d_i omega^(i j - b j)/sqrt3.
As K also preserves B, its action on j=0 implies d_i=d_0 omega^(k i) for a fixed k∈Z3 (the image F_k of Fourier ray0, up to common unit phase d_0). Substitute in the displayed formula:
 K F_j=d_0 omega^(-b j) F_(j+k).
Thus the induced permutation on B is a TRANSLATION, not a reversal. Since K²=Id on actual vectors, its induced permutation must have order dividing2. A translation on Z3 has order1 or3, so k=0 and K fixes EVERY B ray. This contradicts the required B transposition from its own nonzero diagonal odd matrix. There is no missing overall phase possibility: the phases d_0 omega^(-b j) do not affect the induced ray permutation; order-two was only used on permutations.

Therefore no product-zero plane can be the odd intersection. By the full fifteen-plane classification the only possible total-odd2 cases are the six graph planes (and actual conjugation uniqueness there forces K to exchange A,B rather than preserve both). The result does not say that each graph odd-plane can actually occur in a quaternionic quartet.

## Signed-spectrum consequence

In the earlier signed {lambda,-lambda,-lambda} chart the actual centered pair spaces each have cross imaginary kernel intersection1. When a pair has a second total odd direction, that 2D odd plane is singular and must now be graph-type. The preceding pure-L graph exclusion applies if this plane also contains the pure skew L mode; an oblique graph-type odd plane is not automatically excluded. Thus the former product-zero remaining case is fully removed, but the oblique graph and quotient-real graph cases remain.

Exact replay dec31-mub-no-product-zero-conjugation-replay.py actual Python stdin EXIT0: 27 exact affine Fourier-conjugation exponent controls and translation order-two identities. The full proof is the analytic monomial/Fourier action above.
