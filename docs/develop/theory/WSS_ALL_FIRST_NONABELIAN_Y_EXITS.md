# Complete first departures from metabelian literal pure Y chains at every depth

Actual source-first protected #1813 WSS_ALL_DEPTH_METABELIAN_Y.md blob20194d2c2af9bfd078e7d43febf37b3c2d849a12 and #1814 WSS_ALL_DEPTH_P3_PURE_Y_RIGIDITY.md blob57fc67abbd83f2b48dad6de8728f1b2f8758fb5a (dev read). Separate immediately preceding first-threshold theorem WSS_FIRST_NONABELIAN_PURE_Y.md (#1822) handles n=q+3, with direct cyclotomic additive class-two model and full arithmetic embedding. Here generalize to ALL depths whose characteristic previous quotient has abelian derived subgroup. This classifies every possible first departure along any actual literal pure Y chain, not later extensions of already nonmetabelian chains. Conditional local number theory only.

## Theorem

Use same prescribed actual golden F_a,D=r=1,e=1,b=B0≠0, a≥2, m=p^(a−1), p≥7, q=p−1. Wild W has literal pure Y chain, class d=n+1, all cyclic lower factors order p, abelianization C_m×C_p; assume its quotient by terminal Z=γ_d has abelian derived subgroup. Do NOT assume C=γ2 abelian.

A nonabelian derived C exists if and only if
 n=t q+h+2,   t≥1,   h∈{1,3,5,...,q−3}.
For every such n, let s=a−1, L=ceil(n/q)=t+1 and H=max(1,L−s). The exact conditional number of nonmetabelian first-departure fields is
 (p−1) p^( n−floor((n−1)/q)+L−H )
 = (p−1) p^( t(q−1)+h+2+min(s,t) ).
This is exactly p−1 times the protected metabelian census at that depth. Each admissible normalized A∈Z/p^LZ with A≡1 mod p^H and every nonzero bracket coefficient J∈Fp^* have p^(n−floor((n−1)/q)) actual embedded fields. The metabelian fields correspond to J=0. For all other n, every literal pure Y extension of a metabelian predecessor is metabelian. Thus no first departure at tame terminal residue 0,1,2 or any even residue, and none before second occurrence of each odd residue h+2. At p3 the set is empty, recovering #1814. No claim about deeper descendants of a previous nonmetabelian stage.

## 1. Exact classification of the possible first alternating brackets

As in #1814 and the first-threshold proof, C/Z abelian, so C class at most2; only C is given exact additive log, group product v*v′=v+v′+[v,v′]/2 valid odd p. Put b=log c_1, α,β conjugations by x,y, T=β−1, w=T^(n−1)b (literal terminal when n≥4; smaller nonabelian impossible by weight). T raises lower filtration and induces literal y-bracket on consecutive cyclic factors, hence generates every lower line by T^i b, T C=log γ3, ker T=Z, T^n=0. The additive alternating form takes values in Z order p and factors through
 V=C/(p C+Z)=Fp[T]/T^k, k=min(q,n−1),
by #1813 preceding exact module O/(π^(n−1)), O=Z_p[ζ_p], π=ζ_p−1,v_π(p)=q. On this quotient β=1+T and α=id because preceding rational A≡1 mod p. The actual tame action τ on V is gσ from #1813, with σ(ζ)=ζ^r, g=σ(π)/π, and triangular leading multipliers r^(i+1) on T^i b.

Write bracket coefficients relative to w as B(u,v). β preserves B (β fixes w), so in T basis B_(i+1,j)+B_(i,j+1)+B_(i+1,j+1)=0 with indices ≥k zero. As in first-threshold proof, induct on rows from right to left gives B_ij=0 whenever i+j≥k. In particular any pairing B(T^i u,T^j v)=0 if i+j≥k, for arbitrary u,v.

For exact diagonalization of the skew recurrence, define D=log(1+T)=Σ_(j=1..k−1)(−1)^(j+1)T^j/j on Fp vector space V. All denominators invertible since k≤p−1. This is finite ordinary polynomial calculus on V only, not log of full W. Its powers have leading T^i, and exp(u D)=(1+T)^u for every u∈Fp, via truncated formal inverse exponential-log identities (denominators ≤k−1 prime to p). For u∈Fp, β^u preserves B, hence B(exp(uD)v,exp(uD)v′)=B(v,v′). In the polynomial left side all terms of total degree≥k vanish by support (D^i has order≥i). Degree≤k−1<p. Equality at all p scalars therefore is a polynomial identity, whose linear coefficient yields B(Dv,v′)+B(v,Dv′)=0. Also τDτ^-1=rD because τβτ^-1=β^r and finite truncated log of a power scales. Here r is primitive residue mod p.

Choose tame eigenvector e_0=(1/q)Σ_(j=0..q−1) r^(-j) τ^j b, so τ e_0=r e_0 and e_0≡b mod T by leading action r. Put e_i=D^i e_0; this is a triangular basis with leading T^i b coefficient1 and τ e_i=r^(i+1)e_i. Iterated skew identity gives
 B(e_i,e_j)=(−1)^i B(e_0,e_(i+j)) for i+j<k,
zero for i+j≥k. Alternation forces B(e_0,e_h)=0 when h even (including h=0), because compare B(e_h,e_0) with B(e_0,e_h), p odd. Tame equivariance into top char r^n requires h+2≡n mod q. Since 0≤h<k≤q, at most one h. If nonzero, h is odd, B determined by one nonzero scalar J=B(e_0,e_h), and its maximal nonzero total index in both triangular bases is h. On the original T basis, B(b,T^h b)=J and B vanishes whenever index sum>h. In particular radical contains T^(h+1)V.

Lower-central weight requires n+1≥h+4, i.e. n≥h+3. Together n≡h+2 modq this gives n≥q+h+2, hence k=q (once a first departure possible). So far h∈{1,3,...,q−1}. The top coefficient h=q−1 is impossible by actual group power, as follows.

## 2. Exact exclusion of the last alternating index

Since y^p belongs to C by abelianization and β fixes it, ker T=Z gives y^p central. α fixes y^p. Thus (c_1 y)^p=y^p, and taking exact class-two log of the resulting C product gives
 Φ b=−(1/2)Σ_(0≤i<j<p)[β^i b,β^j b]∈Z,
 Φ=Φ_p(1+T)=Σ_(i=0..q) binom(p,i+1) T^i.
Moreover β^p=id, because its pth power is inner by central y^p. Hence Φ T=0.

Actual αβ=Inn(c_1)βα gives in C additive log:
 αT v−Tα v=[b,βα v]=[b,β v].
Here last equality because α=id on V, and bracket factors V. The discrepancy lies in Z, killed by T and p. Thus for i≥1,
 α T^i b=T^i α b+[b,β T^(i−1)b].
Apply α to Φ b: all discrepancy terms for 1≤i<q vanish because binomial(p,i+1) divisible p, and only i=q coefficient1 remains. Since αb−b∈TC and ΦT=0, we obtain
 α Φ b=Φ b+[b,β T^(q−1)b].
But Φ b∈Z, α fixes Z, so last bracket zero. As T^q=0 in V, this is B(b,T^(q−1)b)=0. Were h=q−1 it would be J≠0 by triangular basis, contradiction. Thus h≤q−3. This is a uniform actual group obstruction, recovering p3's complete elimination of first departures.

## 3. Exact norm correction disappears at every remaining allowed index

For h odd ≤q−3=p−4, the polynomial
 B(β^i b,β^j b)=Σ B(T^u b,T^v b) binom(i,u)binom(j,v)
has total degree≤h over Fp by support, with denominators units. For each monomial i^u j^v with u+v≤h, the integer-ordered sum Σ_(0≤i<j<p) i^u j^v is zero mod p. Indeed inner Σ_(0≤i<j) i^u is a polynomial in j over Fp of degree≤u+1: expand i^u in binomial polynomials binom(i,k) (basis since k! unit) and use Σ_(i=0..j−1) binom(i,k)=binom(j,k+1) since k+1≤h+1<p. Multiplication by j^v yields degree≤h+1≤p−3<p−1. Sum over all j∈Fp of every monomial of degree< p−1 vanishes (constant sums p=0; positive degrees use cyclic nonzero field group). Thus entire pair correction vanishes. By §2, Φ b=0, and exact cyclotomic order/size yields additive C log R=O/(π^n), b=1,w=π^(n−1), as #1813. Even though ring module is additive commutative, actual C group is nonabelian for J≠0. The bracket from §1 is defined using its reduction V=R/(π^q), not via an assumed ring multiplication property.

For these n residues h+2∈{3,5,...,q−1}, tame top ψ=χ^n differs from χ, hence y^p=1. It also differs from trivial. The previous and current L are identical (n−1 and n in same q-block), and both H restrictions from #1813 equal max(1,L−s) since neither crosses n+1 past the block endpoint. Previous S=0 and B unique because previous top residue h+1 is nonzero and not1. Thus every permitted previous rational A has a unique rational lift as residue mod p^L (same modulus). Write on current C log α(v)=A v+f(v)w, f additive Fp functional killing pC+Z. Equation from §2 forces
 f(Tv)=B(b,β v).
This determines f on TV and leaves only f(b) free, because right side kills T^(q−1)V (h≤q−3). By support it also forces f(T^(h+2)V)=0. Conversely each such functional defines invertible additive α (A unit, central correction) preserving bracket (mod V identity) and exact αβ=Inn(c_1)βα relation. The p-power condition on A will be inherited without additional restriction.

## 4. Actual construction for every allowed A,J; tame and power completeness

For each allowed h,n and any J (including zero), choose the explicit alternating form of §1 in eigenbasis of V from gσ and D. It is β-invariant by skew recurrence and exp (or direct finite binomial identity), since total degree≤h<p; indeed skew D gives alternating derivative zero for the polynomial B(exp(uD)v,exp(uD)v′), of degree<p, so constant. It is tame-equivariant because basis eigencharacters and h+2≡n. It factors through V and has radical containing π^(h+1). Construct actual class-two C log group on R with this central bracket into w; alternating bilinearity and centrality give associativity, inverse −v. β is an automorphism (preserves bracket, fixes w) with β^p=1. Let N=C⋊_β C_p, y generator; c=exp(b), z=c y. Norm proof §3 gives z^p=1. Actual literal iterated commutators c_i have log T^(i−1)b plus possibly a central correction (because β action, exact class2 product), with correct leading unit digit. At last step this correction vanishes by lower weights, since bracket factors through modπ^(h+1) and n−2>h; thus w is actual canonical terminal. In particular y,z generate N.

Define actual tame map τ_C on R by
 τ_C(v)=g σ(v)+κ v_0 w,
 κ=(1/2)Σ_(0≤i<j<r) B(β^i b,β^j b),
where choose r∈{1,...,p−1} primitive (y order p). This is exactly the image of b given by product c β(c)⋯β^(r−1)(c), and intertwines β with β^r because v_0 is β-invariant and w fixed. It is additive automorphism (gσ invertible, correction top), bracket-preserving because mod V unchanged and gσ takes w→r^n w, matching equivariance. Therefore τ_N extends by y→y^r. In fact z→z^r by exact defining product, and y,z generate both order p, so τ_N^q=id and tame order q. This also proves necessity of the formula from τ(x)=x,τ(y)=y^r since actual c and β chain determine C.

Each f solving the affine relation in §3 gives α automorphism N by α(y)=c y, since αβ=Inn(c)βα and (cy)^p=1; invertibility on C and quotient. As in first-threshold proof, conjugation by τ_N preserves this affine family: scalar A rational commutes with additive τ_C, top correction transforms linearly, and conjugated α sends y^r→z^r, hence y→z by unique r-th root function in finite p-group. Average orbit of f over q conjugations to get one commuting with τ_N (q invertible). Uniqueness: difference kills T C, thus multiple v_0; to be tame-intertwining it must have r vs r^n eigen equality, impossible since ψ≠χ. This constructs exactly one actual tame-compatible f per A,J.

For B=x^m, the required relation on C is α^m=Inn(B). Since m divisible p, α^m acts there by scalar A^m (successive f terms m=0 modp). Under inherited H, v_p(A−1)+s≥L, hence A^m=1 mod p^L by #1813 LTE, including A=1. Thus B must be bracket radical. On y, iterating α gives prefix product of α^i b=A^i b+i f(b)w. All have identical mod V b, so pair brackets vanish. Prefix exact N(A)b+binom(m,2)f(b)w=N(A), where N(A)=Σ A^i and p|binom(m,2). Hence α^m=Inn(B) on y iff π B=−N(A) (inner prefix B*−β B has no bracket if B radical). By LTE N(A) has valuation qs truncated; solutions B have valuation qs−1≥q−1≥h+2 if qs<n, otherwise in kerπ=Z. So all solutions automatically radical, f(B)=0, and (A−1)B=0 iff h_A+s≥ceil((n+1)/q)=L (where h_A=v_p(A−1)) exactly inherited H. For B top condition automatic. Thus α fixes B. On such B, τ correction κ v_0 w vanishes, so tame-fixed B precisely as #1813, existing by averaging affine solutions of πB=−N(A), unique since top ψ≠1. This is independent J.

Now form W=N⋊_α Z (infinite cyclic x) modulo central x^m B^-1; order m p^(n+1), tame extends with x fixed by α commuting τ_N and τ(B)=B. Derived C follows y,c chain and all commutators into it. Lower filtration γ_(i+2)=π^i R: β difference T raises, central bracket B(v,v′) vanishes if total π-index>h and if nonzero is top; α difference (A−1) plus f raises (f kills π^(h+2)); group product central corrections respect these inclusions. Conversely literal y brackets generate each line with leading coefficient1 and final w exact. Hence class d, all lower factors order p. Reducing top gives precisely previous metabelian triple A,B reduced,S=0. Every actual candidate with extracted normalized data is quotient of this same-order construction; top lift shifts of x,y leave c, iterated chain, J, A and powers unchanged. This exhausts normalized first departure cases, not just necessary constraints.

## 5. Actual conditional first departure counts

For each allowed A, preceding n−1 exactly same L,H, unique B and S0. Protected #1813 actual metabelian theorem gives exactly p^((n−1)−floor((n−2)/q)) embedded preceding fields per such triple. Here floor((n−2)/q)=floor((n−1)/q)=t. For each actual preceding field, construct each J as above, nonsplit (y and preceding terminal commute in quotient but [y,preceding terminal]=w independent of central lift). Top ψ=χ^n neither 1 nor χ, so H²=0, abs H¹dim1 vs quotient H¹dim0 and exactly p actual embedded fields per normalized candidate by #1813/#1711 actual torsor argument. This preserves same F_a and total ramification. All counted candidates disjoint by characteristic preceding quotient and canonical J. Thus each A,J has p^(n−t) fields. Count p^(L−H) A residues times p−1 nonzero J, yielding claimed formula. Because no top trivial/χ here, the protected metabelian count at n equals p^(n−t+L−H), so first exits exactly p−1 times it. At n=q+3 this is previous first-threshold count.

All first departures have now exact classification at every depth. The metabelian branch stays protected across all depths; descendant classification after a first departure is not implied. In particular does not solve all maximal-class pure Y counts at arbitrary d, still less mixed or larger-width or actual golden occurrence.

## Replay receipt

Companion experiments/wss-all-first-nonabelian-y-exits/replay.py uses exact cyclotomic p-carries, literal triangular tame eigenbasis on V, alternating forms for all allowed h, genuine class2 C and N products, normalizations, power and tame controls for p7,11,13, first two allowable tame wraps. Source and fresh exact receipt archived separately. This is supplementary finite algebra, not computational absolute field arithmetic; universal proof above consumes actual protected #1813. Paper-level proof; full independent mathematical audit and unchanged exact replay passed.

Fresh exact ordinary Python EXIT0 PASS {'panels': 44, 'pairings': 4768, 'tame': 224, 'relations': 16920, 'scalar': 396, 'power': 396, 'assoc': 792}. Replay4318B SHA256 97d5979dd94fb7244d524faf16316c45295c5fc95de0bf1e6ecb399a25518873 Git f47cd4ea12e5896bd3a205ce0a9b7c121374213e. Exact all h and first two wraps p7,11,13, J=±1 and representative A, a2–4. No actual occurrence or independent field computation.
