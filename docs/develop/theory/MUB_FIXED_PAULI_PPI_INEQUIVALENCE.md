# All-order non-PPI inequivalence supplement

The same-orientation proof constructs a fixed Pauli-orbit fiducial for every n>=4 with all one-qubit Bloch vectors 2^(1-n)(1,1,1), and proves an explicit odd five-party example is not local-unitary-equivalent to any PPI state. In fact every fiducial in that construction (all n>=4) enjoys the same genuine inequivalence.

For n>=9, compare the constructed phase state to the product-phase baseline b_u=-i i^wt(u), before the repair at zero and the sign flips. All normalized computational amplitudes in this frame have magnitude 2^(-n/2). The constructed phase factors differ from b only at zero and the eight labels of its affine sign-flip support D. For an arbitrary physical Pauli, conjugate it into the phase-state frame; the result has the monomial form i^p X^s Z^z, with a permutation of labels u→u+s. Its expectation is a sum of 2^n unit-modulus phase products times 2^(-n). At most 18 oriented products have at least one changed endpoint among the nine exceptional labels, and each such product changes in modulus by at most two. Consequently every physical Pauli expectation changes from the product-phase baseline by at most delta=36/2^n.

For the baseline the exact expectation formula is mean_u i^(p−|s|)(−1)^((s+z)·u). Its magnitude is one if s+z=0 and zero otherwise. For a product of two distinct-site physical Paulis, the combined binary frequency s+z is the XOR of the individual frequencies (any global phase from multiplying monomials has no effect on magnitude). Thus its baseline magnitude is one exactly when the two individual frequencies coincide.

Writing m=n−1, the three X,Y,Z frequencies on sites 0,1,2 (from the exact conjugation table in the main proof) are:
- site 0: e_0; e_1+...+e_m; e_0+...+e_m;
- site 1: e_0+e_1; e_0+e_2+...+e_m; e_1+...+e_m;
- site 2: e_1+e_2; e_1+e_3+...+e_m; e_2+...+e_m.

For n>=4, sites 0 and 1 share exactly the single frequency corresponding to Y_0 and Z_1, whereas sites 0 and 2 have no common frequency. Therefore one joint Pauli expectation of the baseline pair (0,1) has magnitude one; all nine joint Pauli expectations for pair (0,2) vanish. In the constructed state the corresponding sums of joint expectation squares obey
    J_01 >= (1−delta)^2,
    J_02 <= 9 delta^2.
As n>=9, delta<=9/128<1/4, so (1−delta)^2>9 delta^2. In the two-qubit Pauli basis, Tr rho_jk^2 = (1+||r_j||^2+||r_k||^2+J_jk)/4. The single-qubit terms are identical by the same-orientation theorem, hence Tr rho_01^2 > Tr rho_02^2.

For the five exact small-order sign-flip supports, the literal circuit/Pauli replay gives:
|n|Tr rho_01^2|Tr rho_02^2|
|---|---|---|
|4|55/128|39/128|
|5|207/512|135/512|
|6|783/2048|519/2048|
|7|3567/8192|2095/8192|
|8|15279/32768|8199/32768|

A fully party-permutation-invariant pure state (even invariant only up to phase) has identical two-party reduced spectra under every pair relabeling. Applying local unitaries preserves all two-party purities, and applying a party permutation merely permutes those numbers. Consequently none of our explicit all-order n>=4 states is local-unitary-equivalent, with or without party relabeling, to any such PPI state. In particular this proves genuine inequivalent relaxed solutions for every odd n>=5, the range beyond the three-qubit special case. No claim about odd n=3 is made; the publicly posed existence of genuinely different odd solutions is answered, and the proof supplies every odd order at least five. No additional public conjecture is claimed beyond the same-orientation result.
