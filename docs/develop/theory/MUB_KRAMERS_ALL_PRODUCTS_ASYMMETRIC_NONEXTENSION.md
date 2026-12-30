# Every compact fixed-product asymmetric minimal-shape triple family eventually has no all-independent fourth

This is a substantially stronger no-extension result than the prior exact explicit chamber and average-determinant asymptotic threshold. It uses the actual cross-frame quaternion multiplication and separate complex Fourier closure, not merely local Gram inequalities. For any compact interval [p0,p1]⊂(0,1), there exists r_*>0 such that, for every 0<r<r_* and every t>0 with p=rt∈[p0,p1], the actual independent quaternionic MU triple with unique minimal shape c0=2^(1/3) and other shapes c0(1+√3 r), c0(1+√3 t) cannot extend to an all-independent quaternionic quartet. The prior exact minimal-face iff establishes actual existence of each such triple; choose r_* also small enough to ensure r<t. The result is uniform over this entire compact product interval, all allowed signs and all choices of actual initial triple. It does not exclude dependent quaternionic fourths or arbitrary complex fourths, and does not quantify r_* numerically.

## 1. Physical limit forced by the actual minimal-anchor shape data

Suppose the claimed uniform obstruction fails. There is a sequence of actual all-independent quaternionic quartets A,B,C,D with minimal anchor A and deviations r_n→0, t_n=p_n/r_n→∞, p_n∈[p0,p1], and fourth deviation s_n>0. The previously proved actual midpoint Gram gate yields
 p_n+(r_n+t_n+2p_n)s_n≤1.
Hence s_n→0 and q_n=t_n s_n≤1−p_n. Pass to a subsequence with p_n→p∈[p0,p1], q_n→q∈[0,1−p], in particular p,q<1 strictly. Pass also to fixed coherent signs, or simply to subsequential limits of the signed means. The previous actual shape/moment formula at minimal anchor A says each relative first-component squared magnitude profile, expressed as a Bloch dot, has three values
          k_xy − d(x,y), k_xy, k_xy+d(x,y),
 k_xy²=xy, d(x,y)>0,
 d(x,y)^4 + 2(3+2√3(x+y)+3xy)d(x,y)^2=3(1−xy)^2.
The order of those three values is immaterial here. In particular d(r_n,t_n),d(s_n,t_n)→0 from the bound d(x,t_n)^2≤√3/(4t_n). Also k_(r_n,s_n)→0, and d(r_n,s_n)→d0 where d0²=2√3−3>0, by the positive-root formula and r_n,s_n→0. Thus at A the two relative profiles associated with pairs B,C and C,D converge to constants of absolute value √p and √q, respectively, strictly below one. The remaining B,D relative profile converges, up to permutation, to three distinct values −d0,0,d0.

## 2. Literal Fourier chart and separate closure survive the limit

For each actual quaternionic quartet use the established common anchor gauge of the preceding intrinsic reconstruction: A the coordinate basis, the large-shape anchor C the standard three-point Fourier frame F. The two remaining MU frames are D_(α_i+β_i J)F and D_(γ_i+δ_i J)F, with each diagonal quaternion unit, α_i,β_i,γ_i,δ_i∈C and J z=conj(z)J. This gauge can be chosen separately for each quartet; the bounds and intrinsic profile multisets above do not depend on those row permutations or phase choices. Use sequential compactness of the finite collection of unit quaternion coefficients to take a further convergent subsequence, and if needed fix the finite relative row permutations. The resulting four limit frames are still pairwise MU because orthonormality and squared overlap equalities are closed. The first-component squared magnitudes |α_i|² and |γ_i|² converge to constant-in-i values x=(1±√p)/2 and y=(1±√q)/2, with 0<x,y<1. Hence all four limiting complex component arrays have constant positive magnitudes.

For any quaternionic row h_i=a_i+b_i J, the entries of F^*D_h F are
                 Â_(j−i) + B̂_(−j−i) J
where Â,B̂ are the discrete complex Fourier transforms with the same 1/3 normalization. Its squared norm is |Â_(j−i)|²+|B̂_(−j−i)|². The map (i,j)↦(j−i,−j−i) is bijective on F3² because its linear determinant is 2≠0 mod3. Consequently quaternionic mutual unbiasedness implies each of |Â_k|²,|B̂_k|² is individually constant in k (subtract pairs with the other index held fixed). Equivalently each complex row has vanishing cyclic autocorrelation Σ_i conj(a_i) a_(i+1)=0, by the elementary three-point Fourier identity. This holds for both limit arrays of each of B,D relative C and for the two complex component arrays of relative B-D. It requires no independence or nondegeneracy of the limit quartet.

## 3. Constant positive component magnitudes force root-of-unity ratios

Let a_i∈C have constant magnitude m>0 and zero cyclic autocorrelation. Put L_i=conj(a_i)a_(i+1)/m². The three L_i are units with sum zero and product exactly one. Three unit complex numbers with zero sum are a rotated equilateral triple: after dividing by L0, one has |1+L1/L0|=1, so Re(L1/L0)=−1/2 and L1/L0=ω or ω², and the third is the remaining cube root. Their product condition then forces L0³=1. Thus all L_i∈μ3 and in particular a_i/a_0∈μ3. Apply to each of α,β,γ,δ in the limit. This is an exact finite phase conclusion; no arbitrary decimal approximation or unverified chirp classification.

## 4. A two-term root-of-unity row with all distinct interference cannot be Fourier-flat

The relative quaternion row from B to D is
 conj(α_i+β_i J)(γ_i+δ_i J)
 = [conj(α_i)γ_i+β_i conj(δ_i)] + [conj(α_i)δ_i−β_i conj(γ_i)]J.
Its first complex component therefore has the form a_i=A ξ_i+B ψ_i with A,B∈C nonzero and ξ_i,ψ_i∈μ3. Both coefficients are nonzero since all four underlying magnitudes are strictly positive. Its real squared magnitude depends only on ψ_i/ξ_i through |A|²+|B|²+2 Re(conj(A)B ψ_i/ξ_i). The physical B-D target profile from section1 has three distinct limiting squared magnitudes ((1−d0)/2,1/2,(1+d0)/2), so the three ratios ψ_i/ξ_i must be distinct. Every permutation of μ3 has the form ω^{k i} times a fixed cube root, k∈{1,2}; absorb the fixed cube root into B. Every μ3-valued length-three row ξ_i can be expressed as ξ_i=ω^{c i²+d i} times a constant, by quadratic interpolation over F3 (the three inputs distinct and 2 invertible). Absorb the constant into both coefficients. Thus a_i=ω^{c i²+d i}(A+Bω^{ki}), k≠0 mod3.

Expand its cyclic autocorrelation exactly:
 Σ_i conj(a_i)a_(i+1)
 = ω^{c+d} Σ_i ω^{2ci} [ |A|²+|B|²ω^k
              +conj(A)Bω^{k(i+1)}+conj(B)Aω^(−ki) ].
If c=0, only the first two terms survive the sum, yielding 3ω^d(|A|²+|B|²ω^k), nonzero since |B|²>0 and ω^k nonreal while |A|² real. If c≠0, exactly one of 2c+k and 2c−k vanishes mod3. Thus precisely one cross coefficient survives, a nonzero scalar times conj(A)B or conj(B)A. In either case the autocorrelation is nonzero, contradicting the literal physical separate Fourier closure of B-D established in section2.

This contradiction disposes of every hypothetical sequence, hence proves the uniform assertion. In particular for every fixed p∈(0,1), the entire sufficiently asymmetric minimal-shape triple tail is genuinely nonextendible to any all-independent quaternionic quartet. No critical exceptional p survives. The proof uses actual quaternion multiplication and actual pairwise MU conditions, not only mass compatibility, and its finite phase argument is exact and independent of the signs. The earlier explicit quantitative bound remains useful but is not claimed to be the threshold for this nonconstructive compactness theorem.
