# Exact diagonal maximal-abelian field census and embedded twist tree

<a id="generic-v1"></a>

Repository-first: actual source-theories #1596 WSS_LAURENT_NORM_CONDUCTOR.md and WSS_EXCEPTIONAL_CAYLEY_GLOBAL_HISTOGRAM.md §44.4 supply exact maximal abelian field and norm group; #1612 WSS_LAURENT_ALL_DEPTH_CENSUS.md supplies the all-depth canonical digit support and chain construction. This is a new field-level refinement of that coefficient census, not a re-claim of the conductor formula. No occurrence claim for authentic golden coefficients.

Fix p odd, 1≤r≤s, put k=s−r, λ=(p−1)p^s, Q=Φ_(p^(s+1))(1+T), P=Q+p^(r+1)B, deg B<λ, B(0) a p-adic unit. Let L=Q_p(β), P(β)=0. Work over full coefficient residues B modulo p^(k+1): the extra digit beyond the conductor readout is needed for the normalized uniformizer norm w=P(0)/p=1+p^r B(0) modulo p^(s+1). For d=0,...,k write
  S_d=Σ_(i=1)^d λ/p^i, Δ_d=dλ−S_d, f_d=p^(−Δ_d) (S_0=Δ_0=0),
  g_d=f_d−f_(d+1) if d<k, and g_k=f_k.

**Theorem.**
1. For every fixed unit constant coefficient B(0) modulo p^(k+1), among the p^((k+1)(λ−1)) remaining coefficient residues, the fraction with unit-norm conductor a≥r+1+d is exactly f_d. The exact conductor a=r+1+d has fraction g_d, independently of this constant coefficient. In particular every allowed conductor occurs for every fixed B(0); these are counts of abstract Eisenstein polynomial residues, not golden prime statistics.
2. At conductor a=r+1+d, there are exactly (p−1)p^d distinct embedded maximal abelian fields
  F_a(w)=(C_a U_(p^(a−r)))^{< (w^(−1), arithmetic Frobenius) >},
where w ranges over units of exact depth r modulo p^a. Here C_a=Q_p(μ_(p^a)), U_n denotes the unramified degree n extension, all in a fixed algebraic closure. Each field occurs for exactly
  p^(k−d+(k+1)(λ−1)) g_d
full coefficient residues in this abstract family. Each such residue has integral lifts realizing a genuine totally ramified local Eisenstein extension; this does not assert that it arises from the actual golden characteristic factor. At a=s+1 these fields are L itself.
3. For r≤a≤b≤s+1, with the common root F_r=C_r, inclusion of two distinct-level embedded fields is precisely
  F_a(w)⊂F_b(v) iff v≡w mod p^a.
Thus the field tree has p−1 branches at its first level above C_r, and p successors at every later step before the top. For any two twists at levels a≤b, let c=min(a,v_p(w−v)), with ∞ permitted, using any integral representatives (the truncated value is independent of them). Then
  F_a(w)∩F_b(v)=F_c(w mod p^c),
  F_a(w)F_b(v)=F_b(v) U_(p^(a−c)).
The compositum has ramification index φ(p^b), residue degree p^(a−c), and total degree φ(p^b)p^(a−c). These are statements about actual embedded local fields in a common closure, not just their abstract isomorphism classes.

## Proof

**Fixed constant refinement of the chain count.** Reverse B to V=X^λB(1/X), so its top coefficient is exactly B(0). At conductor threshold a≥r+1+d, #1612 requires V_j supported on p^(d−1−j) multiples for digit j=0,...,d−1 and then imposes all affine chain equations. At first digit, compress by p^(d−1): W_0=F(X^p)−F(X), deg F≤λ/p^d, F(0)=0. Its top coefficient equals the highest coefficient of F; fixing any prescribed nonzero top residue leaves precisely p^(λ/p^d−1) choices. For later digit j put e=d−1−j. By #1612 the permissible vectors are an affine fiber of the prime-free chain map on support p^e, with dimension λ/p^(e+1). The kernel contains X^λ−X^(λ/p), since these monomials occupy consecutive positions of the same p-chain and both exponents are divisible by p^e (s≥d+1). Its top coordinate is one. Thus projection onto the top coordinate in every nonempty affine fiber is surjective with equal fibers, each of exact size p^(λ/p^(e+1)−1). This preserves every low and high chain equation, rather than imposing the coefficient support alone. The full top constant can therefore be fixed independently at every digit without reducing feasibility. For j≥d there are no readout constraints at precision p^d, so each remaining digit has p^(λ−1) choices under its fixed top coordinate. Multiplying gives
  p^(S_d−d+(k+1−d)(λ−1)) = p^((k+1)(λ−1)−Δ_d).
For d=0 this is simply the full fixed-constant inventory. Subtracting the next threshold for d<k gives the exact fraction g_d; for d=k use the full threshold. Since Δ_(d+1)−Δ_d=λ−λ/p^(d+1)>0, every g_d is positive. This also covers k=0 (no readout constraints).

**Actual local-field attachment.** These coefficient residues indeed define abstract genuine local extensions: any integral representative P is monic Eisenstein because Q is Eisenstein and the perturbation is divisible by p². Its root β is a uniformizer, B(β) a unit, and v_β(Q(β))=(r+1)λ exactly. The proofs of #1596 / §44.4 depend only on these local hypotheses when identifying the norm conductor and field. Thus they apply to every such abstract representative, not just authentic golden signed input. In particular
  N_L(L×)= {p^j u : u≡w^j mod p^a},
with a exactly the conductor determined by the Laurent tests. The maximal abelian field is F_a(w) by norm limitation and reciprocity. It is cyclic, totally ramified of degree φ(p^a) and satisfies F_a(w)∩C_a=C_r, as already in §44.4. If a=s+1 then [F_a:Q_p]=[L:Q_p]=λ, so F_a=L.

The modulus p^a of w is equivalent to specifying B(0) modulo p^(d+1); of these there are (p−1)p^d choices. Fixing one twist leaves p^(k−d) possible full constants modulo p^(k+1). From part 1 each of these contributes the identical p^((k+1)(λ−1))g_d residues. Distinct twists give distinct embedded fields: local reciprocity identifies the embedded field by its norm subgroup, and in the displayed norm subgroup the valuation-one coset's unit residue is precisely w mod p^a. Different constants modulo p^a give unequal norm subgroups. Hence the field count and exact multiplicity, and positivity ensures every twist at every level realized by abstract Eisenstein P. Actual golden data, if present, belong to exactly one of these fibers; no assertion of its location or distribution.

**Embedded inclusions and composita.** Write N_a(w)=〈p w〉(1+p^a Z_p) for the norm subgroup of F_a(w); at a=r set N_r=p^Z(1+p^r Z_p), corresponding to C_r. For a≤b, the norm subgroup condition N_b(v)⊂N_a(w) is equivalent to v≡w mod p^a: the unit parts are nested and the generator p v tests exactly that congruence. The norm-subgroup correspondence reverses inclusions of embedded finite abelian extensions in the common algebraic closure, so this is the asserted inclusion criterion. It shows every previous-level reduction gives a subfield and there are exactly p lifts of w at the next level (p−1 possibilities at level r+1 from w≡1 mod p^r).

Each field is cyclic and contains C_r; its intermediate subfields containing C_r are uniquely determined by their degrees φ(p^l), r≤l≤a, and they are exactly F_l(w mod p^l) by the inclusion criterion. Both fields contain C_r. Their intersection is therefore the deepest common reduced twist F_c, with c as defined; this also proves independence of representative choices. The compositum is finite abelian. Its degree is [F_a][F_b]/[F_c]=φ(p^b)p^(a−c). Its norm group is N_a∩N_b, whose intersection with Z_p× is 1+p^b Z_p. By local reciprocity, the inertia index, equivalently the ramification degree, is the unit group index φ(p^b), so residue degree is p^(a−c). The compositum contains the unique unramified subfield of that degree in the common closure, and also F_b, totally ramified. Their intersection is Q_p and their degree product already equals the compositum's degree; hence the exact displayed compositum equality. This proves the full embedded tree and pairwise compositum law without assuming that the originating L is Galois for a<s+1.

The actual golden maximal abelian field, conditional on the specified branch, obeys all these field statements; abstract residue counts and abstract realization do not determine existence of that branch for the golden unit.

## Exact finite controls

In four configurations (p,s,r)=(3,2,1),(3,3,1),(5,2,1),(3,1,1), for every full unit constant residue and every conductor, the authored replay independently constructs supported canonical digits with their prescribed top coordinate using chain equations, evaluates the actual Laurent polynomial coefficients and full fundamental divisor rows, and when below terminal deliberately enforces failure at the next depth by changing a nontop coordinate only. It additionally explicitly enumerates the diagonal fixed subgroups in the common cyclotomic/unramified Galois product, checking pairwise subgroup size/inclusion, field intersection degree, compositum degree, inertia and residue degrees. Actual hosted V8 PASS 108 polynomial constructions, 17,180 full rows, 188 fixed top checks, 6,368 chain/top-adjustment checks, 64 embedded fields, 1,136 pairwise inclusion/intersection and compositum controls, eight fixed-constant count positivity panels. Exact finite models, not actual golden prime occurrence. Independent mathematical review checked the chain kernel, count exponents, Eisenstein realization assumptions and norm-subgroup intersection/inclusion/compositum arguments against #1596, #1612 and §44.4; actual replay PASS. No authentic golden occurrence or distribution claim.


Reproduction: [exact experiment PR #4218](https://github.com/the-omega-institute/trureturing-experiments/pull/4218), [sealed code](https://github.com/the-omega-institute/trureturing-experiments/tree/2f9118382f6b9c492a2dafda0046df373711ae08/experiments/wss-abelian-twist-field-census).

## 追加锚（本行以下为增补区）
