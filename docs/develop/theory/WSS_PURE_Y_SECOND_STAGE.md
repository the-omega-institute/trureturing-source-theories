# Complete next literal Y stage after every first nonabelian departure

Actual source-first protected dev WSS_ALL_FIRST_NONABELIAN_Y_EXITS.md blob 95a48f163cccae4f758835cadb2db33339ca057b fetched anew, exact previous all-depth metabelian #1813 blob20194d2c2af9bfd078e7d43febf37b3c2d849a12. Prior first-departure theorem classifies every possible first nonabelian C over a metabelian terminal quotient. Here classify exactly the NEXT literal Y stage over every such first-departure group, at every allowed prime/depth, including a genuinely new exceptional rational power constraint. No claim about further descendants or actual signed golden occurrence/security.

## Statement

Keep prescribed actual F_a,D=r=1,e=1,b=B0≠0,a≥2,m=p^s,s=a−1,p≥7,q=p−1. Literal pure Y W as in protected source: class d, lower factors order p and abelianization C_m×C_p. Suppose its characteristic quotient by terminal top has FIRST nonabelian derived stage n0=d_old−1=t q+h+2, where t≥1 and h odd,1≤h≤q−3; bracket coefficient J∈Fp^* in exact predecessor tame eigenbasis. Current n=d−1=n0+1=tq+h+3, L=ceil(n/q)=t+1 (also previous L). Let H0=max(1,L−s) and H1=max(1,ceil((n+1)/q)−s). Prior rational parameter A≡1 mod p^H0 in Z/p^LZ.

There is precisely one current bracket and scalar action lift for each admissible previous A,J. The exact additional A condition is:
 * If h=q−3 and s=1 (so n=(t+1)q, A=1+p^t u), then **u=(−1)^(t+1) qJ/2 mod p**, in particular nonzero. This is not the metabelian H1 constraint.
 * Otherwise A≡1 mod p^H1 (equal to H0 unless n multiple q and s≤t).
The power B=x^m has exactly p choices when h=q−3 (top trivial), one otherwise, and y^p=1. Every such normalized candidate embeds with p fields per prescribed actual predecessor. Thus exact second-stage pure Y class count over a first-departure precursor equals the preceding first-departure count
 E0=(p−1)p^(t(q−1)+h+2+min(s,t))
 multiplied by p, except when h=q−3 and s≥t+1, when multiplied by p². These count only descendants whose immediate previous quotient was a first departure (not all nonmetabelian fields at the current depth, and not mixed/greater-width paths).

## 1. Genuine log and two-dimensional bracket target

Let Z=γ_(n+1) order p, and W0=γ_n=γ_(n0+1) order p² (preimage of previous top). C/Z nonabelian derived with all brackets in previous top, so [C,C]⊂W0. Lower weight [C,W0]⊂γ_(n+2)=1, hence C class2 and W0 central in C. Take direct exact class-two additive log of C only, product v*v′=v+v′+[v,v′]/2. Let b=log c_1, β conjugation by y, α conjugation by x, T=β−1. Literal lower-chain argument of preceding source gives T^n=0, ker T=Z and T C=log γ3; b_i=T^i b give consecutive lower digits, with central correction versus literal group commutator. On last two layers actual bracket correction vanishes by weight. Put w=b_(n−2), z=b_(n−1), top Z=<z>, β w=w+z, β z=z.

The quotient W0/Z is order p; p w∈Z. Tame action on w is triangular with leading r^(n−1) and on z scalar r^n. Multiplying τ w by p then comparing τ(pw) forces pw=0 because r distinct1. Thus W0 elementary abelian order p², and brackets factor through V=C/(pC+Z). The actual previous additive module from protected first-departure theorem gives V=Fp[T]/T^q. On V, β=1+T, α=id, τ=gσ action from exact preceding cyclotomic module. The previous bracket into W0/Z has support total index≤h in T basis by protected theorem.

Choose w_e tame eigenvector in W0 of char r^(n−1) with same leading w (prime-to-p averaging), so T_W w_e=z, T_W z=0 where T_W=β−1 on W0. This follows since averaged w differs by top multiple. τ T_W τ^-1=r T_W. On W0, α fixes both w_e,z: fixes top, previous w line, and commutes tame, whose two chars differ.

For bracket B:V×V→W0, actual β equivariance yields
 B_(i+1,j)+B_(i,j+1)+B_(i+1,j+1)=T_W B_ij
in T-power basis. The preceding bracket vanishes mod Z for i+j>h. In particular T_W B_ij=0 when i+j≥q−1 because h≤q−3. Induct rows from right to left (same as first-departure) gives B_ij=0 for i+j≥q. Hence polynomial pairing support degree<q<p.

## 2. Unique continued bracket

Use exact finite polynomial D=log(1+T) on V (truncated degree<q), and D_W=T_W on W0. The identity B(exp(uD)v,exp(uD)v′)=exp(uD_W)B(v,v′) holds for every u∈Fp by β equivariance and finite exp-log. Both sides polynomials degree<p by support. Comparing linear coefficients yields
 B(Dv,v′)+B(v,Dv′)=D_W B(v,v′).
Take the same tame eigenbasis e_i=D^i e_0, e_0=(1/q)Σ r^(-j)τ^j b (leading unit), τ(e_i)=r^(i+1)e_i. As before τDτ^-1=rD. This is exactly predecessor eigenbasis mod V (central corrections vanish). By the displayed recurrence and D_W²=0,
 B(e_i,e_j)=(-1)^i [B(e_0,e_(i+j))−i D_W B(e_0,e_(i+j−1))],
with zero beyond vector indices and term i=0 interpreted without negative index. Tame into W0 eigenchars r^(n−1),r^n permits only B(e_0,e_h)=J w_e and B(e_0,e_(h+1))=K z, since n−1≡h+2,n≡h+3 modq and 0≤index<q. J inherited nonzero. At index sum h+1 (even), taking i=j=(h+1)/2 gives K=(h+1)J/2. It follows all brackets precisely:
 * sum i+j=h: (-1)^i J w_e;
 * sum i+j=h+1: (-1)^i(K−iJ) z;
 * all others zero.
Conversely this is alternating, tame-equivariant, and satisfies D derivation into W0 by direct index recurrence (boundary indices q cause zero since h+1≤q−2). Thus it is β-equivariant by exponentiation: for arbitrary u the polynomial exp(-uD_W) B(exp(uD)v,exp(uD)v′) has derivative zero and degree≤h+2<p, so is constant (or finite binomial derivation identity), yielding actual u=1 equivariance. The bracket support in the original triangular T basis also ≤h+1; its maximal diagonal agrees exactly with e basis, in particular B(b,T^(h+1)b)=K z and T_W B(b,T^h b)=J z. The bracket radical contains T^(h+2)V.

## 3. Exact cyclotomic additive C and α normalization

Again y^p lies in C, β-fixed hence in central Z. Tame top exponent n≡h+3 (even) differs from1, so y^p=1. From α(y)=c_1 y, (cy)^p=1. Pair correction to additive log of product c β(c)⋯β^(p−1)(c) vanishes: each bracket B(β^i b,β^j b) is polynomial in i,j over Fp with coefficients W0 and total degree≤h+1≤q−2=p−3 by support. Inner ordered summation raises degree at most1 (binomial polynomial identity) and outer full Fp summation degree≤p−2 gives zero, precisely argument of protected first-departure theorem. Thus Φ_p(1+T)b=0 and by cyclic T module and exact size p^n the additive log ring R=O/(π^n), b=1, β=multiplication ζ_p. Here W0=(π^(n−2)) and elementary, w,z its ordinary generators (w_e differs by top). The actual C group is class2 with above bracket W0, not abelian.

Preceding rational scalar A residue mod p^L is unique because current and previous L same. On current log C write α(v)=A v+F(v), F valued W0, kills pC+Z (in fact kills W0). Indeed difference reduces to preceding top correction, α fixes W0, A≡1 modp, so F is Fp-linear from V to W0. The exact identity αβ=Inn(c)βα gives
 F(Tv)−T_W F(v)=B(b,β v),
using α=id on V. The recurrence uniquely determines F(T^i b) from F(b):
 F(T^i b)=T_W^i F(b)+Σ_(j=0..i−1) T_W^(i−1−j) B(b,β T^j b).
At i=q the right side zero: only last two terms can survive, B(b,β T^(q−1)b)=0 by support, and T_W B(b,β T^(q−2)b)=0 since sum q−2≥h+1 lies at most at z-only diagonal. Thus any F(b)∈W0 gives such a linear map V→W0. Moreover F kills T^(h+3)V by support and square-zero T_W; specifically
 F(T^(h+2)b)=B(b,β T^(h+1)b)+T_W B(b,β T^h b)
             = (K+J)z=(h+3)Jz/2.
Here β=1+T; all higher-index terms vanish, and T_W kills z. Conversely α=A+F invertible on additive C (unit A and W0 correction), bracket-preserving since identity on V and W0, and satisfies exact αβ=Inn(c)βα.

## 4. Actual group construction and unique compatible tame α

For given inherited J, construct additive C=R with class2 bracket of §2 in actual V from gσ eigenbasis, W0 eigenbasis w_e,z via averaging gσ on W0 as above. Bilinear alternating bracket central in C gives genuine group law, β preserves because equivariance. N=C⋊_β C_p generator y; z_y=c y has order p by norm correction §3, and y,c generate N by literal chain (avoid confusing z_y with top z).

Define σ(ζ)=ζ^r, g=σ(π)/π; let G=log(product c,β(c),...,β^(r−1)(c)) = g+K0 for K0∈W0 (exact class2 correction). Define τ_C(v)=G σ(v), ring multiplication only as additive map (not actual C group multiplication). This is uniquely forced by τ c=power norm and intertwining β→β^r on literal module. It is additive automorphism since G unit, and on V and W0 agrees gσ because K0∈W0 of valuation n−2, deep in π^q and W0 products zero. Thus it preserves bracket by designed equivariance. It extends to τ_N with y→y^r, and z_y→z_y^r by defining product. Since y,z_y generate and both order p, τ_N^q=id. Necessity follows same literal formula from x tame-fixed. On W0 it gives precisely chosen eigenbasis.

For every F solving §3, α=A+F on C extends to N by α(y)=cy, as αβ=Inn(c)βα and (cy)^p=1; invertible on C and quotient. Conjugation by τ_N preserves this affine family: rational scalar A commutes with additive action, top-two correction still linear V→W0, and image of y^r=τ_N y is (cy)^r, so image of y is cy (raising to r bijective on finite p-group). Average F over q conjugates to make α commute τ_N. Uniqueness: difference of two solutions G0 satisfies G0 T=T_W G0 and commutes tame (induced V/W0). D action then intertwines D_W, and G0(e_0)=0 since char χ of e0 differs from both W0 chars χ^(h+2),χ^(h+3) (even if latter trivial). Therefore G0(e_i)=D_W^i G0(e0)=0 for all i. Thus exactly one F per A,J. The reducing F on predecessor agrees uniquely with protected first-departure action because it satisfies same relation & tame, hence no hidden extra predecessor normalization.

## 5. Exact power constraint, including exceptional nonzero digit

Write s=a−1, m=p^s, B=x^m∈C. Inherited A satisfies H0=max(1,L−s), so A^m=1 mod p^L by LTE (#1813). On log C, α^m=A^m plus mF (because A≡1 modp, F(W0)=0), so identity. Thus B must lie bracket radical. Iterating α(y)=cy, α^i b=A^i b+iF(b), all with same mod V b, whose pair brackets vanish. Prefix exact N(A)b+binom(m,2)F(b)=N(A), N(A)=Σ A^i, since p|binom(m,2). Consequently α^m=Inn(B) on y iff π B=−N(A) (the bracket correction to inner prefix B*−β B vanishes by radical). All solutions have valuation qs−1≥q−1≥h+2 when qs<n, otherwise B∈kerπ=Z; hence indeed radical. LTE v_p N(A)=s. Also these B have valuation≥q−1≥5 (or top), so τ_C(B)=gσ(B) because K0 σ(B)=0; tame-fixed solutions exist by averaging affine πB equation since π gσ(B)=σ(πB), and their count is p if top χ^n trivial (h=q−3), one otherwise. They differ by top, so remaining α(B)=B condition independent of choice. This equation is
 (A−1)B+F(B)=0.

If h<q−3, then q−1≥h+3, so F(B)=0. If s≥2, then valuation B≥2q−1≥h+3 or top, so also F(B)=0. In either case exact A condition is the ordinary metabelian H1=max(1,ceil((n+1)/q)−s): where qs<n, valuation (A−1)B=q(v_p(A−1)+s)−1, and where qs≥n B top and equation automatic. This agrees H0 unless n multiple q and s≤t, where H1=H0+1. For h=q−3, s1, n=(t+1)q special, inherited A=1+p^t u mod p^(t+1), u∈Fp. N(A)≡p mod p² (binomial sum or p terms expansion), and p=−π^q times a unit with constant1 by shifted cyclotomic relation. Thus πB=−N(A) has π-adic leading coefficient +1 at degree q, and B leading +1 at degree q−1=h+2. From §3 and F vanishing on higher indices, F(B)=(h+3)J z/2=q J z/2. Meanwhile (A−1)B has top coefficient (−1)^t u because p^t leading (−1)^t π^(tq) and (t+1)q−1=n−1. Hence α(B)=B precisely when
 (−1)^t u+ qJ/2=0,
i.e. u=(−1)^(t+1) qJ/2 nonzero. This exceptional correction has genuine sign, not the metabelian restriction u=0. No other α^m or tame conditions remain.

Now form W from N⋊_α Z modulo central x^m B^-1 for allowed A,B,J. Exact order m p^(n+1), tame extends by x fixed. Derived C, literal Y lower chain π^i via commutator support and central corrections: β difference raises each filtration layer with leading shift; α differential (A−1)+F lands in next layer because F values W0 and F kills π^(h+3), h+3≤q≤n−2; group α commutator central corrections have support W0 similarly. [C,π^i] in π^(i+1) whenever nonzero since W0 deep and radical at π^(h+2), and last two literal chain steps have no correction. Thus exact d=n+1 and all lower factors cyclic order p. Reducing top gives exact previous A,J,F reduced, B reduced and y^p0; in particular B reduction unique by prior nontrivial top, and previous F unique. Candidate count distinct over fixed marked quotient: literal top shifts of x,y do not affect derived labels, A, bracket, B; all candidates are genuine. Converse necessity already extracted every relation and same order identifies all candidates.

## 6. Exact actual field counts, not just group candidates

For prescribed first-departure predecessor, actual top extension ψ=χ^n has even residue h+3, hence ψ≠χ, so actual H²=0. Other Tate H¹ sizes same as #1813 (trivial or foreign χ), difference dim1. Nonsplit by commuting quotient y and previous terminal whose bracket is actual z≠0 independent of central lifts. Thus p embedded fields per candidate over each actual predecessor, same maximal abelian F_a and total ramification as prior. The protected first-departure result counts every previous A,J equally with exact p^(n0−t) fields.

If h<q−3, A,H unchanged and B unique, so multiply preceding E0 by p. If h=q−3, top trivial gives p choices B, hence p² fields per eligible previous field. At s1, prior A count p (u any), only one nonzero u per J allowed by exact exceptional equation; hence previous 1/p eligible, net factor p. For 2≤s≤t, H1=H0+1, precisely 1/p previous A eligible, net p. For s≥t+1=L, H0=H1=1, all previous A allowed, net p². This proves stated exact second-stage census. No claim first departures occurring at this same depth from different metabelian predecessors are included; their count remains separate protected theorem. Still no complete arbitrary-depth nonmetabelian descendants.

## Exact supplementary replay

experiments/wss-pure-y-second-stage/replay.py 4594B, SHA256 375b3fdf851b1717f7567b313d01f37c15e26b4bd9b9a114fe86fef12284519f, Git48150b1143f6ac992c4ddbb2a56765881ee3962a. Fresh ordinary Python EXIT0 PASS {'panels':24,'pair':1888,'normal':24,'power':720,'special':72,'relations':29072,'assoc':720}. Exact finite ring carry, V/W0 eigenbasis, continued bracket, τ and α maps, all exceptional u at p7/11, every allowable h, t1/2, s1–3 representative prior A (all low digit cases, selected higher cases), literal semidirect product and a2 α^p iteration. The exact affine normalization is solved on W0 and then all basis relations checked. Field embedding counts use symbolic actual protected arithmetic, not replayed as standalone field computations. Paper-level proof; full independent mathematical audit and untouched exact replay passed.
