# At p=3, every literal pure Y chain has abelian derived subgroup, at every depth

Actual source context: #1711 WSS_Y_CHAIN_FIRST_WRAP.md blob104a1ed4b6094990d83abae0fd18fb7e5bc8a3b6, #1728 WSS_D5_P3_Y_TERMINAL.md blob5b38bccdd498988e999cebcace020b491943abe1, #1773 p3 class7 (original direct group induction). The separate all-depth metabelian Y theorem `docs/develop/theory/WSS_ALL_DEPTH_METABELIAN_Y.md` supplies exact cyclotomic module for prior abelian step, its scalar A congruent 1 mod p on C and actual embedding census. This rigidity proof removes the metabelian hypothesis *for p=3*. It does not claim all maximal-class paths at arbitrary depth are pure Y, excludes neither switched/non-Y paths nor larger width, and says nothing about actual signed occurrence.

## Theorem

Let p=3, prescribed conditional golden D=r=1,e=1,b=B0≠0,a≥2, wild group of class d≥2, every lower factor γ_j/γ_(j+1) order3 for 2≤j≤d, with abelianization C_(3^(a−1))×C_3, and literal Y chain c_1=[x,y], c_(i+1)=[y,c_i] generates these lines. Then C=γ2 is abelian. Consequently the all-depth metabelian Y field census holds for the entire literal pure Y class in this conditional setting. In particular d8 entire pure Y count 729/2187/6561 at a2/a3/a≥4.

## Direct proof

Induct in n=d−1, from n=1 where C has order3. At next n, quotient by central top Z=<w> of order3 gives exact previous Y chain, so C/Z abelian by induction. Hence [C,C]⊂Z central; only C (not full group) has class at most2. Since 2 invertible on this finite 3-group, take exact class-two additive log on C with multiplication a*b=a+b+[a,b]/2, bracket equal group commutator, preserving group automorphisms. This standard class2 correspondence follows directly from central commutator identities; no class≥3 Lazard used.

Write α,β conjugation by x,y on additive C, T=β−1, b=log c_1. The chain b,Tb,...,T^(n−1)b has successive nonzero lower-coordinate digits because β−1 on each lower filtration quotient gives the literal y bracket modulo the next line; equivalently log([y,c_i])=T(log c_i) plus an element of central Z (BCH central error, which does not affect lower line; at highest step it vanishes by lower weights). Therefore T raises the filtration, gives surjection on consecutive cyclic lines and kills top. This proves ker T=Z, T C=γ3 under log (each successive nonzero image spans the whole corresponding subgroup by descending triangular collection), and αb−b∈T C (x centralizes C modulo γ3). Here T C assertion also holds at n=2; n=1 base separate.

The additive bracket has values in Z order3 and kills 3C+Z. In the previous quotient C/Z, the exact cyclotomic module proved separately is O/(π^(n−1)), O=Z_3[ζ_3], π=ζ_3−1 with v_π(3)=2, and α acts by rational A≡1 mod3. Thus V=C/(3C+Z) is exactly F3[T]/(T^min(2,n−1)), β=1+T, α=id. If dim V≤1 its alternating bracket is zero, hence C abelian already. Otherwise V has ordered basis b,Tb (images). Write [b,Tb]=Jw, J∈F3; all brackets are determined by this alternating form. In particular [b,β b]=Jw, [b,β² b]=2Jw, [β b,β² b]=Jw because β b=b+Tb, β² b=b+2Tb in V, and [b,βTb]=Jw since T²=0 in V.

Since y³ belongs to C and is fixed by β, ker T=Z implies y³∈Z, central in full W. Thus β³=id and α(y³)=y³. But α(y)=c_1 y, so (c_1 y)^3=y³. Cancelling y³, the product c_1 β(c_1) β²(c_1) is identity. Exact class-two log in C makes its additive value
 (3+3T+T²)b + ([b,β b]+[b,β² b]+[β b,β² b])/2=0.
The sum of bracket coefficients is 1+2+1=4≡1 mod3 and inverse of 2 is 2, hence defining Φ=3+3T+T² gives
 Φ b = −2Jw=Jw.
Also Φ T=β³−1=0.

Now actual αβ=Inn(c_1) βα. In exact additive class2 log this says
 αT v − Tα v = [b,βα v]=[b,β v],
where last equality follows because α=id on V, through which bracket factors. On b and Tb respectively this yields
 αTb=Tαb+Jw,
 αT²b=TαTb+Jw=T²αb+Jw
using Tw=0. Apply α to Φ b:
 α Φ b=3αb+3αTb+αT²b
       =Φ αb+Jw
       =Φ b+Jw.
Last equality because αb−b∈T C and ΦT=0. But Φ b=Jw∈Z and α fixes top pointwise. Therefore Φ b=Φ b+Jw, forcing J=0. This proves bracket identically zero, hence C abelian. All possible first nonabelian terminal lifts exhausted, regardless prior rational scalar A and power B. Induction closes for every n. No noncentral y³ assumption taken; proved from chain β kernel.

## Scope and arithmetic count

Now for every literal pure Y group at p3 the prior all-depth metabelian theorem applies. With n=d−1, q=2, s=a−1, L=ceil(n/2), H=max(1,ceil((n+1)/2)−s), the exact conditional field count is
 3^(n−floor((n−1)/2)+L−H+1_{2|n}+1_{n odd})
 =3^(n−floor((n−1)/2)+L−H+1).
This follows from previous theorem after removing its abelian C assumption, including actual per-normalized-triple torsor counts, not rederived from purely formal tables. At d8 n7, exponent 6,7,8 for s1,2,≥3. This does not classify mixed Y terminal switches or nonmaximal-class depths; no actual occurrence/security claim. The separate broad metabelian theorem for p>3 remains explicitly scoped, as V can have dimension p−1 and the two-dimensional alternating argument no longer exhausts bracket.

## Exact supplementary replay

`experiments/wss-all-depth-p3-pure-y-rigidity/replay.py` 660B, SHA256 68b63640b3aec4307d84db4156c9c4c2e4da3e3b23237188e7e8d455e7bcb999, Git 905e44ff5a5ae8df76f2856b2b658cad767c4960. Fresh Python EXIT0 PASS 243 bilinear invariance and 3 exhaustive central consistency cases. This exercises all F3 alternating coefficient choices and exact BCH pair correction/discrepancy signs. The arbitrary-depth proof is symbolic above and relies on separate cyclotomic theorem; not a finite-depth extrapolation or a Lean claim. Independent audit required before deposition.
