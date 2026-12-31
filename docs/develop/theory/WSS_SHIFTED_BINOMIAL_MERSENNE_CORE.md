# Odd-order Mersenne half-slope core classification

For every integer m≥2, let p=2, a=2^m−1, b=2^{m−1}−1 (coprime), A=2^{m−1}. Use signed digit reduction and core z=b−δ∈[0,a] from the main proof. If a is a Mersenne prime and m>2, the order of p is m (odd prime), so this is genuinely nonprimitive odd-order territory. The proof also works for composite a of this form.

**Exact interior result.** For 0<z<a, eventual vanishing occurs if and only if the Hamming weight of its m-bit representation is at most m−2. In contrast, every interior z of weight m−1 is good. The endpoint z=0 is bad and z=a is good by the general endpoint argument.

Proof. The T=0 edge selects S=z mod 2 and maps z to (z+aS)/2, exactly cyclic right rotation of the m-bit representation: for even z, shift right and insert 0; for odd z, shift right and insert 1 (since a=2^m−1). In particular it preserves Hamming weight.

The only other possible edge is S=0,T=1, integral iff z is odd. It maps z to (z+b)/2 = (z−1)/2+2^{m−2}. In the m-bit word of (z−1)/2, the top bit is 0 and the next bit equals the top bit of the original z. If that original bit is 0, adding 2^{m−2} inserts one 1 after the bottom 1 was dropped, preserving weight. If it is 1, adding 2^{m−2} carries once into the zero top bit, preserving the weight of (z−1)/2 and therefore decreasing the original weight by one. No edge increases weight. All these edges preserve the interior by the strict numerator bounds proved previously.

Target z=b has m−1 ones, so every interior state of lower weight is bad. Each word with exactly m−1 ones has a single zero and is a cyclic rotation of b, hence good by T=0 edges. No interior word has weight m. This gives the entire core including endpoints.

This is not a full all-shift solution outside the bounded core. The general recurrence for exterior z is: even z bad iff z/2 bad; odd z bad iff both (z+a)/2 and (z+b)/2 bad. It contracts to core and gives a complete recursion, but we do not claim it as a new closed arithmetic solution to the full Problem 6.8. The m=3 exact global family is proved independently in the main proof. The weight obstruction gives an explicit infinite parametric explanation of the odd-order phenomenon; no analogous obstruction exists with −1 in the subgroup, as proved earlier.
