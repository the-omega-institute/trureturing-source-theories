# First nonabelian literal pure Y class: exact threshold and complete conditional census for p≥7

Actual source-first protected dev #1813 WSS_ALL_DEPTH_METABELIAN_Y.md blob 20194d2c2af9bfd078e7d43febf37b3c2d849a12 and #1814 WSS_ALL_DEPTH_P3_PURE_Y_RIGIDITY.md blob 57fc67abbd83f2b48dad6de8728f1b2f8758fb5a fetched anew. These establish the complete cyclotomic module and actual embedded-field count for metabelian Y, and the separate all-depth p3 rigidity. This theorem exhibits exactly where this rigidity first fails at every allowed p≥7. Pure local arithmetic conditional on the same specified actual golden data; no security or actual signed occurrence inference.

## Statement

Keep D=r=1,e=1,b=B0≠0,a≥2, prescribed actual F_a, m=p^(a−1), p≥7 odd, q=p−1. Wild W has abelianization C_m×C_p, class exactly d, lower factors γ_i/γ_(i+1) of order p for all 2≤i≤d, literal pure Y chain c_1=[x,y], c_(i+1)=[y,c_i] giving those lines; do NOT assume C=γ2 abelian. Then:

1. Every such group is metabelian for d<p+3. Hence the protected #1813 metabelian count is its complete pure Y census through d=p+2.
2. At d=p+3 (n=d−1=q+3), complete pure Y count is p^(p+3) for *every* a≥2. Exactly p^(p+2) are metabelian and (p−1)p^(p+2) nonmetabelian. Precisely the new nonmetabelian parameter J∈Fp^* is nonzero, where [log c_1,T log c_1]=J log c_n, T=β−1 on class-two C log. Each of the p allowed rational scalar residues A≡1 mod p in Z/p²Z and each J∈Fp has the same p^(p+1) actual fields.
3. These statements are only about the literal pure Y class; mixed maximal-class paths and higher-width depths are not classified here. Together with #1814 this shows a true qualitative distinction between p3 and p≥7.

## 1. Sharp obstruction to an earlier first nonabelian stage

Induct from d2. Suppose first nonabelian C occurs at n=d−1. Quotient by central top Z=<w> order p has abelian C/Z by minimality, so [C,C]⊂Z. Only C is class at most2; take exact additive class-two log on C (valid for odd p), product a*b=a+b+[a,b]/2. Full W not logarithmized. Write α and β conjugation by x,y, T=β−1 on C log, b=log c_1. As in #1814, T raises lower filtration and induces the literal y-bracket on every successive quotient. Thus T^n=0, ker T=Z, T C=γ3 (under log), and b_i=T^i b for i=0,...,n−1 generate their successive lines, including top. Each b_i differs from log c_(i+1) only by possible central correction due BCH; the final line is literal when n≥3, since commutators with predecessors then vanish by weight. In particular w=b_(n−1) when potential nonabelian stage n≥4.

The bracket alternating form into Z order p factors through V=C/(pC+Z). By #1813 the exact preceding module C/Z=O/(π^(n−1)), O=Z_p[ζ_p], π=ζ_p−1 with v_π(p)=q. Thus V=Fp[T]/(T^k), k=min(q,n−1), literal basis b_i mod pC+Z, and β=1+T, α=id on V because previous rational A≡1 mod p. Prior tame action triangular on V with diagonal χ^(i+1) in the b_i basis (actual τ on c is geometric sum, τ Tτ^-1=β^r−1).

Define B_ij by [b_i,b_j]=B_ij w, 0≤i,j<k. Since β fixes w and preserves bracket,
 B_(i+1,j)+B_(i,j+1)+B_(i+1,j+1)=0,
with out-of-range entries zero. This recurrence gives B_ij=0 for i+j≥k: induct from row i=0 (trivial for j≥k), compute row i+1 from right to left as −B_(i,j+1)−B_(i+1,j+1). Let h=max{i+j:B_ij≠0}, so 1≤h≤k−1≤q−1 by alternation. Choose nonzero B_ij at sum h. Tame action on its bracket is exactly χ^(h+2) (all higher-index correction pairs zero by maximal h), whereas top char χ^n. Thus n≡h+2 mod q. Total lower weight gives n+1=d≥(i+2)+(j+2)=h+4, i.e. n≥h+3. Therefore n−(h+2) is a positive multiple of q, and n≥q+h+2≥q+3. This proves abelian rigidity before n=q+3, for every a, without assuming no prior nonmetabelian groups (minimality induction). At n=q+3, any nonzero bracket must have h=1, since h≡1 mod q and 1≤h≤q−1. Consequently at this first possible stage all C brackets are exactly
 [v,v′]=J(v_0 v′_1−v_1 v′_0)w,
where v_0,v_1 are first two mod pC+Z coordinates. The case J=0 is included as the metabelian branch.

## 2. Necessary exact additive cyclotomic structure even when J nonzero

Put n=q+3 throughout. Since y^p∈C and β fixes y^p, ker T=Z implies y^p top central. But tame top char χ^n=χ³≠χ (q≥6), so y^p=1 (τ(y)=y^r and top multiplier r³). Even without tame, α fixes y^p since central. Exact α(y)=c_1 y implies (c_1 y)^p=y^p. The additive class-two log on C gives
 Φ_p(1+T)b + (1/2) Σ_(0≤i<j<p) [β^i b,β^j b]=0.
On the bracket quotient first two coordinates of β^i b are (1,i), so pair sum coefficient J Σ(j−i)=J p(p²−1)/6, an integer divisible by p since p≥7. Hence Φ_p(1+T)b=0. This differs decisively from p3, where pair correction can survive. As b generates the full additive cyclic T module via literal lines, C log=R=O/(π^n) by exact order p^n and the same Eisenstein argument of #1813. This is only an additive/module isomorphism, not an assertion C multiplication commutative. Let b=1, w=π^(n−1), β=multiplication ζ_p. The bracket formula in §1 uses reduction modulo π² (p∈π^q, q≥6).

On C/Z, α multiplication by a rational scalar A from #1813. Since n−1=q+2 and n=q+3 both ceil(/q)=2, A has a unique rational residue in Z/p²Z, A≡1 mod p (p² annihilates both modules). Thus write
 α(v)=A v+f(v)w
with f an Fp-valued additive functional killing pC and Z (α fixes Z, A≡1). It factors through V=R/(π^q). The actual relation αβ=Inn(c_1)βα gives
 αT v−Tα v=[b,βα v]=[b,β v]=J(v_0+v_1)w.
So exactly
 f(Tv)=J(v_0+v_1).
This forces f(b_1)=J,f(b_2)=J and f(b_i)=0 for all i≥3, while f(b_0) is the only free scalar. In particular all f vanish on (π³). Conversely every such f makes α additive automorphism (A unit and correction in fixed central top, f(w)=0), preserves bracket (α=id modπ²), and meets exact αβ relation on C.

## 3. Genuine tame action and unique normalized f

Construct C as class-two log group on R with bracket above for every J∈Fp; additive group finite odd order, alternating bilinear central bracket gives genuine multiplication, inverse −v, associativity by bilinearity. β preserves bracket because modulo π² it has determinant 1, fixes w, and β^p=id. Form N=C⋊_β C_p generator y. Let c=exp(b) (write b also for group element where unambiguous), z=c y. The norm calculation §2 gives z^p=1. N generated by c,y because the literal y brackets generate every lower line: log c_2=T b+Jw/2, log c_i=T^(i−1)b for i≥3 (central correction vanishes after first); hence actual top is w.

Choose integer r∈{1,...,p−1} primitive mod p. As y^p=1 this is its required Teich exponent modulo order y. On C define σ:ζ_p→ζ_p^r, g=σ(π)/π, and
 τ_C(v)=g σ(v)+κ v_0 w, with κ=J r(r²−1)/12 mod p.
This is the unique additive map intertwining β→β^r and sends b to exact log of z^r y^−r: product c β(c) ... β^(r−1)c has additive part g b and BCH pair correction κw by Σ(j−i)=r(r²−1)/6, inverse 2. Indeed the formula transports b_i under (β^r−1)^i, central correction killed for i≥1. It is an additive automorphism because gσ invertible and nilpotent central correction (v_0(w)=0), and preserves bracket because on modπ², gσ has determinant r³ (leading coefficients r,r²), and action on w is r^n=r³. It intertwines β with β^r since v_0 is β-invariant, w β-fixed. Thus τ_N extends by y↦y^r as automorphism N; on z it sends z↦z^r by construction. Since y,z generate N and both order p, τ_N^q=id, exact tame order q.

For each fixed A,J, each f allowed by §2 extends to automorphism α of N by α(y)=c y: intertwining αβ=Inn(c)βα is exactly compatibility of semidirect action, and (cy)^p=1 verifies relation y^p=1. It is invertible on C and quotient C_p. The affine family of such f is stable under conjugation α↦τ_N α τ_N^-1. Indeed conjugation on C preserves the rational scalar A (τ_C additive), correction still top with functional killing pC+Z. On y^r it sends y^r=τ_N y to τ_N(c y)=z^r; since raising to r is bijective as a function on the finite p-group (inverse exponent mod its exponent), it sends y to z. Thus it remains in the same affine family. Averaging its q conjugates at the level of Fp-linear functionals f gives one with τ_C α=α τ_C (q invertible); and both maps then commute also on y by α(τ y)=(cy)^r=τ(α y). There is exactly one such f: difference of two solutions kills T C, hence is a multiple of coefficient v_0. Intertwining tame requires r f(v)=r³ f(v) on leading basis, and r²≠1 because q≥6. Therefore no nonzero difference. This constructs and uniquely normalizes the actual tame-compatible α for every A,J, no implicit choice of additional phase/parameter.

## 4. Exact x powers for every a≥2, with no shallow-depth approximation

Let s=a−1≥1 and B=x^m∈C. The rational integer scalar N(A)=Σ_(i=0..m−1) A^i has exact p-adic valuation s for any rational p-adic unit lift A≡1 modp by the LTE proof in #1813, including A=1. Its class in R has valuation qs truncated at n. On C, every α^i b=A^i b+i f(b)w, by induction using A≡1 modp and f(w)=0. All these values reduce to b modulo π², so their actual pairwise bracket vanishes. Therefore iterating α(y)=cy yields exact prefix
 α^m(y)=(N(A)b + binom(m,2)f(b)w)y=N(A)y,
since p divides m and binom(m,2). Likewise α^m on C is A^m because m correction vanishes, and A^m=1 mod p² for m divisible p. These are exact for all a and do not assume C elementary.

On N, inner B sends y→ (B*−β B)y, whose log prefix is −π B−[B,β B]/2. The required equality α^m=Inn(B) on C already forces B in radical of bracket form, since α^m=id on C. For J≠0 the radical is precisely (π²); for J=0 bracket zero anyway. Thus necessary π B=−N(A). Conversely this equation has solutions (qs≥1), and all have valuation qs−1≥q−1≥5 if qs<n; otherwise B∈kerπ=Z. Hence all B lie in (π³), central in C, f(B)=0. Also (A−1)B=0 since valuation at least q+q−1=2q−1≥q+3=n, or B top. Thus α(B)=B automatically. The twisted τ_C correction κ v_0 w vanishes on every B, so its tame-fixed solutions exactly those of the metabelian equation in #1813. Existence by averaging the affine solution set (π τ_C(B)=σ(πB)), uniqueness because top χ³ nontrivial. There is exactly one B per A, independent J. Consequently α^m=Inn(B) on both C and y with α(B)=B.

Now W = N⋊_α Z modulo central x^m B^-1 has exact order m p^(n+1) and tame τ by x fixed, τ_N above. Derived C exactly, successive lower groups γ_(i+2)=π^i R under log: [y,C] yields these lines and commutator correction top, while [x,C] lies in π C and for deeper terms in next π-power (A−1 has valuation≥q or zero, f correction top kills π³, group conjugation correction central also compatible); [C,C] has weight top and vanishes when one argument in π². Literal Y line still generated by y iterates. More explicitly the chain generated by c_i has the specified filtration, and relations [x,π^i C], [y,π^i C], [C,π^i C] are all inside π^(i+1) C with group operation (for i=n−1 all vanish); lower containment both directions follows. Every actual group with extracted parameters is quotient of this same-order presentation. This proves all normalized groups at n=q+3, with parameters exactly A (p choices) and J (p choices); S=0, B and f uniquely determined. Distinct J invariant under top lift shifts as w literal and c,Tc do not change (center), no isomorphism identification over fixed marked prior quotient. J=0 recovers #1813; J≠0 genuine nonabelian derived C.

## 5. Actual absolute embedding and sharp counts

Top reduction removes J bracket and correction f, leaves C/Z=O/(π^(n−1)), A same rational scalar (L=2), B reduced and S=0. Hence for each A the predecessor is precisely one #1813 normalized metabelian triple. At n−1=q+2, both current/predecessor permit all p A residues (H=1), B unique (top chars χ² and χ³ nontrivial), S=0. From #1813 the actual predecessor count per triple is p^((q+2)−floor((q+1)/q))=p^(q+1)=p^p, for all a≥2. Over each such actual embedded predecessor, each J gives the actual normalized group lift above. Nonsplit by commuting quotient y, previous terminal whose bracket in full is w independent of all central lift shifts. Top ψ=χ³ distinct from 1,χ since q≥6. Thus local H²=0 and abs H¹dim1 vs quotient dim0 exactly as prior #1813, gives p actual embedded fields per fixed predecessor and normalized candidate. Same F_a, total ramification by unchanged abelianization. All candidate counts are disjoint by characteristic preceding quotient and canonical J. Therefore:
 A choices p × predecessor fields p^p × top fields p × J choices p
 = p^(p+3),
with p^(p+2) metabelian (J=0) and (p−1)p^(p+2) nonmetabelian (J≠0). This proves exact first nonabelian threshold, not merely a family of abstract groups or finite experiment. No claim at later depths except protected metabelian census.

## Supplementary replay

Companion experiments/wss-first-nonabelian-y/replay.py implements the actual finite cyclotomic ring with integer carry, central class2 C product, semidirect N product, literal τ, exact unique f by finite scan, A/B powers at a2/a3, and exact α/τ/N multiplication relations. Tests p7,11,13 every A and J, representative associative and map controls, no full-group BCH. Replay only finite supplementary evidence; analytic/local arithmetic proof above supplies universal claim. Exact receipt appended after fresh run. Paper-level proof; independent entire mathematical audit and unchanged exact replay passed before publication.

Fresh exact Python EXIT0 PASS {'panels': 678, 'relations': 9098, 'assoc': 678, 'normal': 339, 'tame': 401}. Replay3515B SHA256 6dbb158c50bec15078340da775a8049770febc7a2be73d4fcf448ab8ce8ada0b Git e11012d06b8cb28405db6b31f8e2968a3a5140d5. All p7,11,13 scalar A and J (including J0), exact a2/3 powers, actual automorphism compatibility and representative group product controls; no actual occurrence or computational absolute field assertion.
