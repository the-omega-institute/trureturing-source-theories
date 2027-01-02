# Quantum-coherent literal sphere entropy: exact Pythagorean identity and NPT no-advantage theorem

## Statement

Use the actual bounded count alphabet {0,2,4} sphere pair margins from /agent_notes/jan03-dag-sphere-galois-proof.md, with normalized pair laws P^*_{VE}, P^*_{VT}, P^*_{ET}, unique scalar entropy maximum p*, positive on all flags, mass M=6F+2. Let each V,E,T register now be a finite quantum Hilbert space with the corresponding coordinate basis, and let Q be ANY finite-dimensional quantum memory with any fixed density matrix σ, possibly singular. Allow ANY coherent or entangled full density matrix ρ on V⊗E⊗T⊗Q satisfying the three actual reduced-state margins
  ρ_VEQ = diag(P^*_{VE})⊗σ,
  ρ_VTQ = diag(P^*_{VT})⊗σ,
  ρ_ETQ = diag(P^*_{ET})⊗σ.
These are pair-Q product marginal promises, not arbitrary pair marginals. No requirement that ρ is initially classical-quantum, separable, block-diagonal or commuting.

Then its entropy-optimal and quantum conditional-information-optimal density operator is uniquely
  ρ* = diag(p*)⊗σ.
In fact, for every feasible ρ, if p_h=Tr ρ_hh and Δ denotes dephasing the VET labels (not Q), with ρ_hh=p_h σ_h on p_h>0, one has the exact identities
  I(V:T|EQ)_ρ − I_min
    = D(ρ||ρ*)
    = D(ρ||Δρ) + Σ_{p_h>0} p_h D(σ_h||σ) + D(p||p*),
where I_min=min classical I(V;T|E). Every divergence is finite, including singular σ and boundary p. All three terms are nonnegative. Thus even arbitrary quantum coherence, entanglement and conditioning on Q cannot lower the sphere conditional-information gap under these explicit pair-record constraints. The actual feasible set DOES contain rational NPT-entangled states (qubit Q, maximally mixed σ), proved below. In nats, quantum Pinsker yields the dimension-independent exact inference stability
  I(V:T|EQ)_ρ − I_min ≥ 1/2 ||ρ−ρ*||_1².
The same strictly positive bounds and asymptotic M I_min→log(3^9/2^14) apply to the quantum minimum. When σ has rational entries, every nonzero supported matrix coordinate of ρ* proportional to a nonzero entry of σ generates the same full symmetric Galois field as p*_h; no supported nonzero coordinate of this optimum is expressible by radicals, and the bounded-degree algebraic gate exclusion holds. Regardless of σ, the trace of every flag block is the same algebraically obstructed p*_h. No complexity-hardness or unrestricted quantum marginal realizability claim.

## Sources

Actual protected donors: prior literal marginal topology #2081/#4709 and native SuspensionLiteralSphere #48608; native SphereEntropyFiber and separately recovered SuspensionSphereEntropy establish the earlier scalar maximum entropy chart. Matrix-valued literal reconstruction donor includes protected native ProjectionValuedLiteralFiber and the corresponding source-theory undecidability dossier; no projection-valued restriction is imposed on the present PSD state. The new exact bridge combines full reduced-state marginals, actual literal topology, entropy and Galois group. Repository/book search of conditional mutual information, Holevo, pinching Pythagorean found prior Hilbert–Schmidt pinching geometry in trureturing-books quantum-geometry/en/ch08-erasure-and-time-arrows.md and ch33-s05-consensus-and-pointer-bases.md (two-by-two norm decomposition) and broader ch30-s05-entanglement-and-entropy.md. This is a finite exact relative-entropy Pythagorean identity in a genuine entire marginal-fibre, not the prior Hilbert–Schmidt norm identity.

Classical/numerical priority as in scalar Galois dossier. Quantum ingredients credited: standard finite-dimensional relative entropy, positivity/equality (Klein inequality), and quantum Pinsker, Watrous, *The Theory of Quantum Information* (2018), chapter 5, official author's website https://jhwatrous.github.io/books-and-courses.html; pinching entropy increase and relative entropy of coherence, Baumgratz–Cramer–Plenio, PRL 113 140401 (2014), arXiv:1311.0275v3 equation (1) and derivation; Holevo quantity identity, Watrous lecture notes https://cs.uwaterloo.ca/~watrous/TQI-notes/TQI-notes.12.pdf §12.1.3. These standard ingredients and general information projections are not claims of priority. Present specific result is the full coherent literal topology family with exact Galois obstruction, arithmetic gate restriction and entangled feasible state. No new public KPI.

## 1. Actual support and scalar trace law

Let h=(v,e,t) range over the full ambient coordinate set, with allowed flags as in the scalar construction. For each h, the diagonal Q block X_h=ρ_hh is PSD. Taking the diagonal blocks of the three actual reduced-state equalities gives the literal pair-operator marginal sums
  Σ_{h projects to r} X_h = P^*_r σ.
For any forbidden pair row P^*_r=0, PSD summands must all vanish. Every nonflag belongs to such a row, hence X_h=0 off flags. Positivity of the entire ρ then forces every off-diagonal entry touching a nonflag to vanish: if a vector u has ⟨u,ρu⟩=0, then ||ρ^(1/2)u||²=0 and hence ρu=0. Thus ρ is supported on the flag subspace tensored with Q. Likewise summing any pair margin gives ρ_Q=σ, so for a vector in ker σ, each full label's diagonal expectation vanishes; ρ is supported in Q on supp σ (no other hypotheses needed).

Take traces of X_h to get p_h≥0, total1 and the exact classical full pair marginals. By the scalar chart p is in the one-dimensional primitive signed interval and p* is the unique positive maximizer. Dephase VET labels, so Δρ=⊕_h X_h. This preserves all three pair-Q marginals by the actual literal block sums above, and is feasible. For each h with p_h>0, write X_h=p_h σ_h, density matrix σ_h. All σ_h supported on supp σ since Σ X_h=σ. Also supp ρ⊂supp Δρ: a vector in the kernel of a diagonal block X_h is killed as a full single-label vector by positivity, and the direct sum of these kernels is ker Δρ. Thus D(ρ||Δρ) finite, as are D(σ_h||σ), D(p||p*) and D(ρ||ρ*) with ρ*=diag(p*)⊗σ. All zero conventions are legitimate at the boundary.

## 2. Exact information-geometric identity, no quantum advantage

Let H be Shannon entropy, S von Neumann entropy in nats. The classical scalar optimum p* satisfies the stationary condition from prior proof. In the literal signed chart p_h−p*_h=s(h)(t−t*)/M, and
  Σ_h s(h) log p*_h = log[(a*)^N / ((b*)^(N−1)(b*+2))]=0;
the normalization term cancels because signs balanced. Therefore Σ_h p_h log p*_h = Σ_h p*_h log p*_h = −H(p*), hence
  D(p||p*)=H(p*)−H(p).
This includes boundary p by 0log0.

Now use the fixed pair-Q marginals. Their entropies are H(P^*_{VE})+Sσ, H(P^*_{ET})+Sσ, and H(P^*_E)+Sσ for the common E,Q marginal. Thus
  I(V:T|EQ)_ρ = C + Sσ − Sρ,
  C=H(P^*_{VE})+H(P^*_{ET})−H(P^*_E),
while I_min=C−H(p*). Therefore
  I(V:T|EQ)_ρ−I_min=H(p*)+Sσ−Sρ.
The state ρ*=diag(p*)⊗σ is feasible by direct marginalization and has entropy H(p*)+Sσ. On its support logρ* is the sum of log p*_h times identity in each flag block and logσ. By the support result and fixed ρ_Q,
  Tr ρ logρ*=Σ_h p_h log p*_h+Tr σ logσ = −H(p*)−Sσ.
Consequently D(ρ||ρ*)=H(p*)+Sσ−Sρ equals the conditional information gap. Klein inequality proves unique equality iff ρ=ρ*, so ρ* is the unique optimizer of both entropy and CMI over the entire coherent density-matrix fibre.

The exact decomposition follows from block-dephasing:
 D(ρ||Δρ)=S(Δρ)−Sρ,
because logΔρ is block diagonal on its support and traces against ρ and Δρ agree. The direct-sum normalized entropy gives
 S(Δρ)=H(p)+Σ p_h Sσ_h.
The ensemble's Holevo defect satisfies
 Σ p_h D(σ_h||σ)=Sσ−Σ p_h Sσ_h
by direct expansion with Σ p_h σ_h=σ. Combining these identities and D(p||p*)=H(p*)−H(p) yields
 D(ρ||ρ*)=D(ρ||Δρ)+Σ p_h D(σ_h||σ)+D(p||p*).
All vanish at the unique optimizer; otherwise at least one is positive. This is an exact information geometry decomposition of hidden coherence, hidden Q-record information and hidden scalar marginal reconstruction, not a Hilbert–Schmidt surrogate.

Quantum Pinsker in nats gives D(ρ||ρ*)≥||ρ−ρ*||_1²/2. Equivalently, data process to the two-outcome measurement of the positive and negative eigenspaces of ρ−ρ*; the classical total variation is exactly ||ρ−ρ*||_1/2, and classical Pinsker gives the same inequality. No assumption of full rank or fixed Q dimension.

Since p* generates the scalar S_(3F−1) field at each flag, each nonzero rational-σ coordinate p*_h σ_uv has the same generated field (nonzero rational factor). Its exact algebraic obstruction is thus shared by the quantum optimum, while arbitrary σ still leaves the nonradical trace p*_h of every flag block. Arbitrary coherent quantum states or entanglement do not change the positive minimum conditional information.

## 3. Rational genuine entangled feasible states

To demonstrate nonvacuity beyond classical-quantum mixtures, take Q of dimension2, σ=I_2/2, and work initially with unnormalized matrix counts of total trace M. Put A=|0><0| on every positive flag, B=|1><1| on every ordinary negative flag, and B+2σ=diag(1,2) on the exceptional negative flag. Because opposite signs share each row, their pair-Q row sums are A+B=I_2=2σ or A+B+2σ=2I_2=4σ, exactly the required count marginal times σ. All other diagonal blocks are zero.

Choose a positive flag h_+ and ordinary negative flag h_- with different V, E and T indices simultaneously. Such a choice exists in each suspension: use the top-apex starting flag on a top spoke and the bottom-apex terminal flag on a bottom spoke (with respect to their oriented triangular boundaries); their signs are respectively positive and negative, every coordinate differs, and choose the exceptional negative elsewhere. For tetrahedral F=4 the same choice can be made explicitly: oriented faces (0,2,1),(0,1,3),(1,2,3),(2,0,3), choose h_+=(0,{0,2},face0) and h_-=(3,{1,3},face1) and choose h* in face0. All indices differ and signs are + respectively −. If an arbitrary special choice had already been fixed, a different ordinary negative can be chosen; the theorem needs only the explicit family and arbitrary σ for uniqueness.

Add to the diagonal count matrix the coherence
  λ |h_+,0><h_-,1| + λ |h_-,1><h_+,0|,   λ=1/2.
The relevant two diagonal entries were both1, so the 2×2 block [[1,λ],[λ,1]] is strictly PSD; all remaining entries diagonal nonnegative. The exact mass remains M. Every actual pair-Q partial trace traces out at least one of V,E,T where h_+ and h_- differ, so the off-diagonal coherence contributes exactly zero to each required pair-Q reduced state. Normalizing by M gives rational density matrix feasible for all pair-Q promises.

Under partial transposition on Q, these two off-diagonal entries move to the block on |h_+,1>,|h_-,0>, whose diagonal entries were both zero. That block is [[0,λ],[λ,0]]/M with negative eigenvalue −λ/M=−1/(2M), and the eigenvector is the difference of those basis vectors. Therefore partial transpose is not PSD. A separable density matrix across VET versus Q would have positive partial transpose because each positive tensor factor stays positive under transpose and convex sums preserve positivity. Hence this is genuine NPT entanglement, not merely a classical or cq feasible variation. It cannot attain ρ* by the exact identity above.

The same construction works with singular σ=diag(1/2,1/2,0) in dimension3 by appending unused zero level. This explicitly tests the singular support branch without requiring arbitrary-rank spectral computation.

## 4. Replay and scope

/agent_notes/jan03-dag-sphere-quantum-entropy-replay.py builds actual sphere flags and sparse coherent density matrices, verifies all pair-Q partial traces and normalized mass by rational arithmetic, PSD by the explicit nontrivial 2×2 block, and verifies the NPT eigenvector exactly. It also computes all involved example entropies as formal rational linear combinations of prime logarithms, using exact spectra of the rational blocks. This verifies the exact decomposition I(V:T|EQ)=I(V;T|E)+D(ρ||Δρ)+χ for these actual rational coherent examples without decimal estimates. The general arbitrary coherent-state identity, support and optimum follow from the finite-dimensional analytic proof, not exhaustive enumeration. No remote writes, native theorem not yet claimed, and no distinct public-open KPI.

Untouched exact replay EXIT0: 16 coherent actual sphere panels F=4,6,8,12,32,64,128,256 each at Qdim2 and singular Qdim3, all three literal pair-Q reduced states plus edge-Q/Q checked exactly. Final F256 has 1536 flags, 1539 nonzero density entries, NPT eigenvalue −1/3076. Formal prime-log coefficient equality verifies both the CMI decomposition and relative entropy decomposition against a different positive rational feasible product reference. No floating point entropy or spectral evaluation.
