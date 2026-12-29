# Six-label full-cross no-zero near-unit actual support reduction without reciprocity

Dec30 2026. Prereg dec30-rt-nozero-six-label-fullcross-support-prereg.md. Parent requested determinant-cone contradiction, then orthogonal doubled cluster continuation. Actual nozero-antipodal-three-cluster-extension and fullcross-budget-rounds results supply mandatory selected coalescing pair contacts, exact price alternation, and arbitrary actual multiplicities without reciprocal partners. Nozero-fullcross-orientation supplies actual separator rule independent of reciprocal radial bound; actual #1562 arity≤4 and #1610 ordered gain monotonicity. No rank/CP equality claimed in entire remaining orthogonal-doubled distinct-ray branch.

## 1. Statement and opposite doubled cluster impossibility

Assume an actual no-positive-price-zero rank2 PSD no-both-active optimal row sequence, t→1, η→0, full orthogonal signed-cross Hausdorff limit, exactly six actual positive-price labels. For sufficiently late rows, each of four shrinking clusters is nonempty and orthogonal pair counts differ by≤1 by exact alternation. Thus the only count distribution is 2,2,1,1: 3,1,1,1 is impossible since the size3 cluster has an orthogonal singleton. If two doubled clusters are opposite (one family), the orthogonal target signs are singleton actual labels x,y. Each doubled cluster pair forces EVERY chosen contact to consist of its two endpoints plus x,y (actual uniform no-reciprocity coalescing-pair lemma). In the contact on one sign, balance gives
 z_x w_x+z_y w_y=−Σ_{endpoints} z_i w_i,
with all coefficients positive. The determinant with w_x of the left side is z_y det(w_x,w_y), so fixed sign (or zero) independent of weights. The determinant with w_x of the right side is strictly one sign: w_x near perpendicular, both endpoint directions in one shrinking cluster, so both determinant terms have that same strict sign. In the opposite doubled sign's contact the right-side determinant instead has the opposite strict sign, because its endpoints approach the contrary direction. This contradicts fixed determinant sign on the left. No angle magnitude ratio or positive lower bound on product weights, and no exact floor or reciprocity needed. Thus opposite doubled clusters impossible; this corrects the earlier provisional four-cycle contact-graph discussion in that branch.

## 2. Orthogonal doubled configuration and exact orientation

The only possible distribution has doubled orthogonal clusters, opposite singleton signs. Let increasing-price labels a,b in first doubled cluster and c,d in the other, e opposite the first, f opposite the second. Exchange family names if needed so
 W_a<W_c<W_b<W_d
by two-cluster alternation. Choose continuous angular coordinates with a,b near0; c,d nearπ/2, e nearπ, f near3π/2 (reflect if needed). All these labels actual even if copies. Write θ_i for angles in chosen local arcs. Mandatory a,b contact uses precisely c,f and no e,d; mandatory c,d contact uses b,e and no a,f. Hence W_a<W_f<W_b and W_c<W_e<W_d. Different orthogonal families' prices distinct; W_e and W_f distinct too since normalized cross gain tends1.

Actual balances force strict determinant signs:
 det(w_c,w_f)>0 and det(w_b,w_e)<0.
Indeed positive combination c,f equals negative combination a,b whose direction lies nearπ; determinant with c nearπ/2 positive. Ditto positive b,e equals negative combination c,d near3π/2; determinant with b near0 negative. Since each relevant feature has norm positive and each weight strictly positive in an actual selected contact, no margin or radial bound is needed. Hence actual angles satisfy
 θ_f<θ_c+π,    θ_e>θ_b+π.                     (1)
Differences are nearπ, not ambiguous modulo2π. We use this even for identical-ray copies of either doubled cluster.

## 3. Every actual e,f contact must have four labels, and the only remaining order is f<e

Normalized ℓ_ef→1, so C_ef>t eventually (actual e,f contact required irrespective of sign of dot). Consider an atom containing e,f, raw size≤4. Size2 impossible because near orthogonal directions are independent. A size3 contact using b cannot balance: by (1), determinant with b of positive combination b,e is strictly negative, whereas determinant with b of −f nearπ/2 positive. Similarly third c impossible: determinant with c of c,f is positive, whereas determinant with c of −e near0 negative. Thus any possible size3 would use a or d.

If W_f<W_e, a,e opposite pair surrounds f (W_a<W_f<W_e), so size3 a,e,f contradicts ordered monotonicity ℓ_ae≥ℓ_af even though outer→0 inner→1. Size3 d,e,f also impossible: f,d opposite surround e (W_f<W_e<W_d). If W_e<W_f instead, then price chain
 W_a<W_c<W_e<W_f<W_b<W_d.
Mandatory a,b contact order high-to-low b,f,c,a has negative-perpendicular intermediate f first, so exact separator orientation gives θ_a≤θ_b (strict if distinct rays, equality copies), with no reciprocal radial bound. Mandatory c,d contact high-to-low d,b,e,c has negative-perpendicular b first (relative to d nearπ/2), giving θ_c≤θ_d. Thus (1) gives θ_e>θ_a+π and θ_f<θ_d+π. In a,e,f, determinant with a of positive a,e is negative while det(a,−f)>0; impossible. In d,e,f, determinant with d of positive d,f is positive while det(d,−e)<0; impossible. All size3 contacts eliminated.

Now suppose W_e<W_f. In mandatory a,b contact, f,b are consecutive, so C_fb≤1 by general cut lemma, yielding θ_f−θ_b≤3π/2 (difference near3π/2). In mandatory c,d contact, c,e consecutive, so C_ce≤1 implies θ_e−θ_c≥π/2 (difference nearπ/2). Subtract:
 θ_f−θ_e≤π+θ_b−θ_c.
By (1), θ_f−θ_e<θ_c−θ_b. These imply θ_f−θ_e<π/2: if θ_c−θ_b≤π/2 use second strict inequality, otherwise first upper bound is <π/2. Angle θ_f−θ_e nearπ/2 positive, hence w_e·w_f>0 in THIS price regime, and e,f cannot be consecutive in any true atom (general consecutive cut).

Any size4 e,f contact must use one a/b and one c/d: choosing both a,b would contradict their mandatory support a,b,c,f (no e), and choosing both c,d contradicts mandatory c,d,b,e (no f). Four possibilities:
* a,c: W_a<W_c<W_e, opposite pair a,e surrounds orthogonal c, monotone outer ℓ_ae→0 vs inner ℓ_ac→1, impossible.
* b,d: W_f<W_b<W_d, opposite f,d surrounds orthogonal b, impossible similarly.
* a,d: if W_f<W_e, W_a<W_f<W_e yields opposite a,e monotone contradiction. If W_e<W_f, full price order is a,e,f,d, e,f consecutive positive contradiction just proved.
* b,c: if W_e<W_f, price order c,e,f,b again puts e,f consecutive positive, impossible. If W_f<W_e this choice not excluded by these arguments (possible ties between b,e or c,f do not change the statement).

Since e,f actually co-contact, necessarily W_f<W_e and EVERY true e,f atom has support EXACTLY {b,c,e,f}. No claim of its existence independent of actual row assumption. All needed inequalities are uniform late because outer-opposite ℓ→0 and orthogonal inner ℓ→1.

## 4. Consequent other mandatory support and remaining obstacle

Pair a,d is orthogonal-cluster and strict C>t, so actual co-contact required. Its atoms cannot contain b or c: if with b then mandatory a,b support excludes d, if with c mandatory c,d support excludes a. They cannot contain both e,f because mandatory e,f support now b,c,e,f excludes a,d. Size2 impossible independent near orthogonal a,d. Hence every actual a,d contact consists of EXACTLY one of triples {a,d,e} or {a,d,f}, and at least one triple occurs. In particular at least one of L_ae,L_df is strictly positive, rather than both missing.

Thus the remaining six-label branch consists of orthogonal doubled clusters with actual mandatory 4-supports {a,b,c,f}, {c,d,b,e}, {b,c,e,f}, and one or both three-supports {a,d,e},{a,d,f}. If all clusters individually one signed ray, the prior nozero-six-label-single-ray-cp theorem gives C_cf=C_be=t, forcing all cross C in mandatory b,c,e,f equal and incompatible with C_bc<1<C_ef; hence this single-ray subcase impossible. For arbitrary distinct doubled rays the two middle floor status can differ or both be strict. No physical CP rank equality proof yet, and no claim that this residual support family is feasible. Exact replay checks all angular sign/index deductions and combinatorial support cases; written proof, no native or full RT claim.
