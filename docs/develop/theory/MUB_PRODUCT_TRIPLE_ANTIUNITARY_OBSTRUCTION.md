# A standard six-dimensional MUB triple with no common basiswise antiunitary

Author contribution: Alexa, MUB research line, 29 December 2026.

This distinct upstream scope result complements the [definitive actual RowCompatible chart #1473](https://github.com/the-omega-institute/trureturing-source-theories/pull/1473) and its open arbitrary-quartet embedding question. Exact companion [experiments #4075](https://github.com/the-omega-institute/trureturing-experiments/pull/4075).

Source contract: `generic-v1` (append-only).

<a id="generic-v1"></a>

## 1. Statement and literature scope

**Theorem 1.1 (exact failure of universal basiswise antiunitary descent).** A stronger universal embedding shortcut is false: not every actual complex MUB triple in dimension six admits even a common basiswise antiunitary, much less a Kramers antiunitary J satisfying J²=−I and mapping the three bases individually to themselves as ray sets. This does not settle a hypothetical quartet-only embedding implication. It also does not assert unrestricted four-MUB existence or nonexistence.

The standard product/isolated triple is prior material, not a new MUB construction. Cárdenes Wuttig and Tindall, [Using topology to reveal all mutually unbiased bases in dimension six](https://arxiv.org/abs/2611.06917), identify the isolated Fourier product triple among the classified triples. Jaswal, [Triplets of mutually unbiased bases in dimension six](https://manvirjaswal.github.io/papers/mub-triplets/jaswal-mub6-triplets.pdf), Theorem 2.8(b) and discussion of sixteen third bases of the Fourier pair, distinguish designated Kramers and isolated types. The new precise internal result here is the direct elementary obstruction against **any** antiunitary preserving each of these three ray sets, not simply absence of a specified Kramers generator. No external priority claim.

## 2. Exact MUB triple

Let Z6 indices r,c and ζ=exp(2πi/6), ω=ζ², i²=−1. Let F_{r,c}=ζ^{rc}/sqrt6 and D_r=i^{r mod2} ω^{(r mod3)^2}. The bases are B0=I6,B1=F,B2=D F, with D diagonal. Both F and D F are unitary Fourier-diagonal bases and unbiased to I. For any c,d, the unnormalized relative overlap is S_{d−c}=Σ_r D_r ζ^{r(d−c)}, divided by 6. Under CRT r=3ε+4x mod6 (ε∈Z2,x∈Z3), ζ^{rj}=(-1)^{εj}ω^{2xj}. Thus
S_j=(1+i(-1)^j) Σ_{x∈Z3} ω^{x²+2jx}.
The first factor has exact squared modulus2. Completing square gives second factor ω^{-j²} Σ_x ω^{x²}=ω^{-j²}(1+2ω), whose squared modulus is3 by 1+ω+ω²=0. Thus |S_j|²=6 exactly, and every relative squared overlap equals 1/6. This proves the MUB triple directly, no numerical search.

## 3. Monomial-affine antiunitary classification for the pair I,F

Any antiunitary J=C K (K standard coordinate conjugation) preserving B0 ray set has C unitary monomial. Write (Jv)_r=d_r overline(v_{π(r)}) with π a permutation and |d_r|=1. Preservation of the F ray set means for each c there exist unit λ_c and a permutation τ of Z6 such that
d_r ζ^{-π(r)c}=λ_c ζ^{r τ(c)} for all r.
At c=0, d_r=λ_0 ζ^{t r}, with t=τ(0). Divide equation at c=1 by that at c=0, and then evaluate at r=0 to remove its constant. This gives ζ^{-π(r)+π(0)}=ζ^{r(τ(1)−t)}, hence π(r)=a r+b mod6 with b=π(0), a=t−τ(1). Since π is a permutation, a is a unit of Z6, exactly ±1. Conversely these affine permutations together with any phase character d_r=λ_0 ζ^{tr} preserve both I,F ray sets by direct substitution. Thus the list is exhaustive; global arbitrary unit factor λ_0 irrelevant below.

If J²=−I is additionally required, π must square to identity and have no fixed point (a fixed row would produce d_r conj d_r=1 in J²). With a=+1 this forces b=3; then d_r conj d_{π(r)}=ζ^{-3t}=−1 iff t odd. With a=−1, reflection is always involutive; no fixed point iff b odd. The phase product d_r conj d_{π(r)}=ζ^{t(2r−b)} is identically −1 iff 2t=0 mod6 and t b=3 mod6, hence t=3 and b odd. There are exactly six such projective antiunitaries of the pair (three shift, three reflection), before testing B2. This classification is not needed for stronger no-antiunitary conclusion but demonstrates that all Kramers candidates are explicitly covered.

## 4. Third basis eliminates every pairwise antiunitary

If J also preserves B2=D F ray set then for c=0, J(D f_0) is some D f_{t'} up to phase. Hence d_r conj(D_{π(r)}) / D_r = μ ζ^{r t'} for every r. Since d_r is already a constant times an additive character and D entries unit, this requires D_r D_{π(r)} to be a constant times an additive character ζ^{u r} on Z6.

Fix parity ε of r. Because π affine with a odd, parity of π(r) is ε+b mod2 and the factor i^{ε+parity π(r)} is constant on this parity class. Under CRT x=r mod3 takes all three values. Mod3, π(r)=a x+b. Therefore the qutrit phase product on this class is
ω^{x²+(a x+b)²}=ω^{2x²+2ab x+b²}.
The restriction of any Z6 character to a fixed parity class is constant times an additive Z3 character, i.e. exponent affine in x modulo3. But for Q(x)=2x²+2ab x+b², its second difference Q(0)+Q(2)−2Q(1)=4≡1 mod3 is nonzero, whereas every affine exponent has zero second difference. Thus no π and no phase character satisfies even the c=0 ray condition of B2. This excludes every common basiswise antiunitary, independent of its square, in particular all six Kramers candidates.

The claim concerns *individual* preservation of each ray set, not permutations of the three basis labels as a set, and is invariant under allowed common unitary equivalence, rephasings, and basis/ray relabeling. A common physical quaternionic Kramers pairing for all three would necessarily supply just such a J, so a universal triple-to-common-Kramers reduction is impossible. A quartet-only reduction could require further conditions; because no actual quartet is constructed, this is not a counterexample to that stronger implication, nor evidence against known no-four theorems. It clarifies the missing upstream bridge after the complete literal RowCompatible chart exclusion (§28).

Exact author replay Python standard library, integer arithmetic in Z[z]/(z^4−z²+1) for primitive ζ12, 108 complete Gram/relative entries PASS; all 720 row permutations tested for affine Fourier character condition, exactly 12 affine permutations and 72 projective pair antiunitaries, six Kramers candidates, zero preserving all three bases. Replay supplement to direct proof, not a numerical search. Independent nonauthor mathematical proof and complete exact replay PASS (all 720 permutations, 72 projective pair candidates, six Kramers candidates, zero common triple candidates). Replay [replay.py](https://github.com/the-omega-institute/trureturing-experiments/blob/bbba541cae782d56fe7c96713cf13969af1f18b9/experiments/mub-product-triple-antiunitary/replay.py).

## 追加锚（本行以下为增补区）
