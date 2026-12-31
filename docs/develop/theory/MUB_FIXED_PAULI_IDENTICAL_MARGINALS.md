# Nondegenerate identical marginals in fixed Pauli-orbit measurements, all n>=4

## Public question and precise priority boundary

Jef Pauwels, Cyril Branciard, Alejandro Pozas-Kerstjens and Nicolas Gisin, *Symmetric Localizable Multipartite Quantum Measurements from Pauli Orbits*, arXiv:2509.01851v2 (27 May 2026), §V.1 near Eq.31, https://arxiv.org/html/2509.01851v2, prove that fully party-permutation-invariant (PPI) fiducials for their fixed Pauli group exist only for odd n. They explicitly conjecture even n remains impossible when weakening PPI to coincident one-qubit marginals, and ask whether odd n admits genuinely different such solutions. The literal even-order coincident-marginal condition allows maximally mixed reductions and is already contradicted by the later authors' 1-uniform even-order endpoint (Pauwels–Gisin, arXiv:2607.16020v2 Theorem 2, Nov 2026). We credit that prior rather than claim the literal weak even conjecture as new. We establish the strong nondegenerate version for every n>=4 (in particular all even n>=4) within the same fixed Pauli subgroup and same axes. We also provide an odd-order example whose unequal two-party purities exclude local-unitary equivalence, even after party permutation, to any fully PPI state. The latter addresses the explicit odd-order genuinely-different question. Targeted searches by the original statement, equal/same orientation and odd fiducial did not identify a later matching odd example; the original authors' all-order EJM has the opposite sign of the final Y component, not identical local marginals. Their even-family limiting I/2 is degenerate; no priority is claimed for it or for their earlier finite searches. The search is bounded, not exhaustive.

## Theorem

For every n>=4 there exists a fiducial for G=⟨Z_j Z_(j+1), X^{⊗n}⟩ with a complete orthonormal orbit and all n one-qubit Bloch vectors precisely
    2^(1−n) (1,1,1).
This gives identical, nonzero, regular tetrahedra in the *same* fixed Pauli axes. For n=5 the fiducial is not local-unitary-equivalent to any permutation-invariant pure state, even up to party relabeling. No claim is made that the odd-order witness is unique, nor that n=2 admits such nonzero regular coincident margins.

## Construction and reduction

Use the exact phase-state frame, bit labeling, original EJM phase a_u and physical Pauli conjugations in §§1–2 of the odd-tunable EJM main proof. Put m=n−1 and let theta=pi for the sign-flip support D. The modified fiducial is
    |psi_D> = S(n) H_m 2^(-n/2) sum_u a_u (-1)^[u in D] |u>.
It is automatically a normalized equal-weight superposition in the simultaneous eigenbasis of the same fixed group: hence its Pauli orbit is a complete orthonormal basis. The original baseline component is sign(P)2^(1−n), with sign=-1 solely for the last Y, +1 otherwise. By the main proof's crossing formula the new normalized component is
    2^(1−n) [sign(P)−2 Re K_D(P)].
Thus it suffices that Re K_D is 0 for all physical Pauli masks except last Y, for which it must be -1. The full complex crossing coefficient uses
    K_D(P) = sum_{u in D, u+s not in D} i^p(-1)^(z·u) a_u conjugate(a_(u+s)),
and away from the special vertex zero the coefficient is the exact character
    k_b(u)=i^(p−|s|) (-1)^((s+z)·u).

### All n>=9

Let c_i in F2^3 be the periodic low-coordinate coefficient columns
    c_0=001, c_1=010, c_2=100, c_3=111, c_(i+4)=c_i, 0<=i<m,
and put c_m=000. Define L = {ell(a):a in F2^3}, where ell(a)_i=a·c_i, ell(a)_m=0. Take
    t=e_(m−1)+e_m, D=t+L.
All eight directions are distinct since c0,c1,c2 span the dual. Every nonzero ell has at least two ones in each complete four-column block: the four bits sum to zero, and cannot all vanish. As m>=8, ell has at least four low ones. All elements of D have last bit 1. The element t has low weight 1, whereas every other element of D has low weight at least 3, since toggling one low bit lowers weight by at most one. Thus neither zero nor any physical Pauli shift belongs to D, with the sole exception of t itself, which is the last-Y shift. (Every listed physical shift has low weight at most two; verify against the explicit table in the main proof.)

For first and last X, every Z, and first and last Y, the exponent p−|s| is odd, so every generic k_b(u) is purely imaginary. All these crossing sums have zero real part, except that the last-Y mask includes the unique crossing u=t,v=0, where the special original phase changes its coefficient to -1 as computed in §3 of the main proof. Hence its real crossing part is exactly -1.

For internal X, s=e_(j−1)+e_j and z=0, so the generic real character has frequency s. If s in L, translation preserves D and the crossing sum is empty. Otherwise the affine cosets D and D+s are disjoint, so all retained vertices cross and contribute the generic character. Its restriction to L is nontrivial because c_(j−1)+c_j != 0 (adjacent columns differ). The sum therefore vanishes by translation.
For internal Y, s=e_(j−1)+e_j+e_m and z=e_j+...+e_(m−1); the character frequency below the final bit is e_(j−1)+sum_{k=j+1}^{m−1}e_k. Since L has last bit zero and s has last bit one, the affine cosets are disjoint. The restriction of this character to L is nontrivial because the following three-bit coefficient
    c_(j−1) + sum_{k=j+1}^{m−1} c_k
is never zero. Here is its exact value in numerical three-bit labels, by m mod 4 (rows) and j mod 4 (columns):
    0: 6,2,5,4
    1: 7,3,4,5
    2: 5,1,6,7
    3: 1,5,2,3.
Indeed every complete period sums to zero in F2^3, and the four prefix sums for length residues 0,1,2,3 are 0,1,3,7, so the listed coefficient equals c_(j−1)+prefix(m)+prefix(j+1). All entries are nonzero. The character sum over L cancels exactly, so the real crossing part is zero as required.

All physical Pauli components are therefore equal to +2^(1−n). This argument works for every n>=9, even or odd, not just an extrapolation across the even subsequence.

### Exact small-order supports

For n=4,5,6,7,8 take respectively the following supports, numerical bit labels in the convention of the main proof:
    4: {12,15}
    5: {24,30}
    6: {7,21,34,48}
    7: {9,61,84,96}
    8: {19,54,192,229}.
Direct signed-root sums evaluate the crossing real-part tuple at each qubit as (0,0,0) for all qubits except the last (0,-1,0), in X,Y,Z order. The standalone exact replay reproduces every crossing sum and literal physical circuit. This closes every order n>=4 with nonzero regular same-orientation marginals.

## Genuine odd-order distinction

For n=5 and D={24,30}, the exact physical ket after the literal last Hadamard and CNOT chain has Gaussian-integer amplitudes divided by 8 (sqrt(2^(n+1))). The exact two-qubit reduced matrices on pairs (0,1) and (0,2), in pair-coordinate order with its first index the low bit, are respectively the following arrays divided by 64:
    R01 =
    [18,     6−12i,  −2i,    2−2i
     6+12i,  16,     0,      2
     2i,     0,      16,    −4+10i
     2+2i,   2,     −4−10i, 14]
    R02 =
    [18,      2,    −2i,   −2+2i
     2,      16,     0,     2
     2i,      0,     16,   −2i
     −2−2i,   2,      2i,   14].
Both traces are 64 before scaling. Their exact purities are 207/512 and 135/512, respectively. A pure PPI state has identical two-party reduced spectra across every pair, because any pair is carried to any other by permutation. Local unitaries conjugate each reduced density and preserve purity; party permutations merely permute the multiset. Thus our state is not merely a different phase representative, but cannot be locally unitary-equivalent, with or without party permutation, to any fully PPI fiducial. Every member of its fixed Pauli orbit shares this same unequal pair-purity multiset.

The five-party example has all individual reductions equal with Bloch vector (1,1,1)/16, so meets exactly the relaxed nondegenerate condition. The unequal pair purities settle the advertised genuine-difference existence question constructively.

## Scope

The exact solution is for the same fixed abelian Pauli group and same local axes. It does not alter the prior theorem forbidding full PPI for even n, does not assert that every coincident-marginal state is obtained this way, and does not assert any extra multipartite entanglement-spectrum relation beyond the proved five-qubit inequivalence. The original odd tunable cosine-law result and the present coincident-marginal result answer different questions and should not be conflated. The degenerate literal even conjecture is credited to the prior 1-uniform endpoints, rather than double-counted as a first.
