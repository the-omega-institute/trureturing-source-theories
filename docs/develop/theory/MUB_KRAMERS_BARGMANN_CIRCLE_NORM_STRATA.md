# Independent actual Bargmann and unit-circle obstructions beyond the shape determinant norm

Continue source #1891: the actual all-independent quaternionic quartet shape image lies on a proper algebraic hypersurface by the character-free cross-mass cube invariant I and exact finite-free multiplication norm. Here derive two further distinct actual compatibility conditions, show they are genuinely independent in characteristic zero on the coherent finite algebraic branch cover (not merely additional names or numerical checks), and identify the regular local codimension-two stratum. A separate zero-mean exceptional classification uses the same exact joint certificate. We do not claim complete quartet exclusion or global dimension≤2 from these invariants alone: rank-degenerate branches remain.

## 1. A different actual three-row complex Bargmann invariant

At a coordinate anchor A, write the three external quaternion unit rows p_u=α_u+β_u J, u=B,C,D. Their complex spinors (α_u,conj β_u) are unit in C². The complex scalar part of the actual quaternion relative row is the spinor overlap
 a_uv = conj α_u α_v + β_u conj β_v.
The literal row dot offset k_uv=2|a_uv|²−1 is the Hopf Gram off-diagonal. In each row m, define the actual complex Bargmann product
 B_m=a_BC,m a_CD,m a_DB,m, a_DB=conj(a_BD).
The three complex spinors lie in C², so their 3-by-3 complex Gram determinant vanishes. Expanding its determinant, using unit diagonal, gives
 1−(|a_BC|²+|a_CD|²+|a_BD|²)+2 Re B_m=0.
Consequently Re B_m=(1+k_BC,m+k_CD,m+k_BD,m)/4, exactly (no orientation assumption for the imaginary sign).

From each of the three actual faces at A, its alpha adjacent-product vector L_t is the zero-sum triangle with actual signed Fourier mode difference determined by that face's oriented moments. Let the raw triangles be chosen before their common unit product-phase corrections. For the ACTUAL B vector, multiplicativity of adjacent products gives
 conj(B_(r+1)) B_(r+2)=η U_r,
 U_r=raw L^{ABC}_r raw L^{ACD}_r conj(raw L^{ABD}_r),
for a common unit η (the product of the first and third triangle correction phases and the conjugate of the second). For any three complex values B, the imaginary part of Σ Re(B_r) conj(B_(r+1)) B_(r+2) is zero: it is the augmented determinant of the three rows (Re B_r,Im B_r,Re B_r), with two identical columns. Equivalently expand the two real components and pair conjugate terms.

By the same exact cube cancellation principle as the prior actual mass determinant, multiply the cube of that weighted sum by the conjugate of the product of the actual adjacent values; the latter product equals Π|B_r|² real. Removing the common η phase cancels its cube and conjugate. Therefore a genuinely different necessary compatibility condition is
 BARG = Im(conj(U_0 U_1 U_2)(Σ_r W_r U_r)^3)=0,
 W_r=1+k_BC,r+k_CD,r+k_BD,r,
using weights four times the actual real Bargmann values (positive scaling does not alter vanishing).

To represent BARG polynomially in the same shape branch algebra as #1891, use for each face t the scaled alpha triangle entries
 A_{t,0}=2 y_0,
 A_{t,1}=J_t=(y2−y0−y1)+i sqrt(3) Δα_t,
 A_{t,2}=−2y_0−J_t,
where y_r=x_(r+1)x_(r+2) and Δα=(k_other2−k_other1)/2. These equal 2 L0 times the raw L_r with L0=sqrt(y0)>0, by the actual Fourier triangle identity used in #1884. The positive face scalings multiply U by a common positive scalar and BARG by its sixth power, so no change of vanishing. This proof requires no mass-circle solution and no physical complex orientation lift. It is a separate consequence of actual C² row spinor Gram rank.

## 2. Three polynomial actual unit-circle necessary gates

Use the scaled raw products in the earlier mass phase invariant I. Denote by R'_r the relative scaled adjacent rows (conj T_ABC·T_ABD), P'=Π R'_r, w_r=k_ACD,r−k_ABC,r k_ABD,r and Q=Σ w_r R'_r. Let actual multiplier M_r=conj(α^C_r β^C_r) α^D_r β^D_r. Its squared norm is
 ℓ_r= x_C,r(1−x_C,r) x_D,r(1−x_D,r)
     = (1−k_C,r²)(1−k_D,r²)/16.
The scale λ>0 of R'_r relative to the raw adjacent values satisfies λ²=256ℓ_1ℓ_2 because each face's T-vector used factor 4 L0 N0 (and L0,N0 are adjacent row1,2 positive moduli). Let D=ℓ_0ℓ_1ℓ_2. Then |P'|=λ³D. Actual coherent character η has η³=K=conj(P')/(λ³D).

If Q≠0 and I=0, the exact character theorem of #1884 gives its unique determinant-compatible value η=K Q/conj Q. Consequently the actual corrected adjacent products are
 P_r^actual=η R'_r/λ = N_r/T,
 N_r=conj(P') R'_r Q²,
 T=(λ²)² D |Q|².
All these expressions in the last two lines are polynomial in the formal shape branch coordinates; T is positive on the actual full-support nonzero-Q chart. The equality follows by multiplying Q/conj Q by Q/Q and using the positive product normalization.

The literal mass equations give 4 Re(z M_i)=w_i with |z|=1. For any two rows i,j, solving the two real projections algebraically (including possible linear dependence) yields the identity
 w_i² ℓ_j+w_j² ℓ_i−2 w_i w_j Re(conj M_i M_j)
       =16 Im(conj M_i M_j)².
One direct proof writes z=x+iy with x²+y²=1 and expands both sides: the left side is sixteen times the squared two-dimensional determinant of the real vectors M_i,M_j multiplied by x²+y². No division by that determinant is needed. Let e be the remaining row index. Then conj M_i M_j is either P_e^actual or its conjugate, depending on cyclic order; real part and squared imaginary part are the same. Multiplying the preceding equality by T² gives each exact polynomial gate
 J_ij = T²(w_i²ℓ_j+w_j²ℓ_i)−2T w_i w_j Re N_e−16(Im N_e)² =0.
If Q=0, T=0 and every N_e=0, so these polynomial gates also hold trivially: no actual branch is lost by using them. They do NOT assert sufficiency of the determinant, circle or total quaternionic cyclic compatibility. Together with BARG they give additional actual algebraic equations in the same finite branch cover, not extra artificial variables.

## 3. Coherent joint norms and exact modular coefficients

Use the rank-49,152 finite free algebra A over the localized integral shape base S of #1891. All I,BARG,J are elements of A by their polynomial expressions. Introduce indeterminates Y,Z and take multiplication norms
 H(Y)=Norm_A(I+Y BARG),
 L(Y,Z)=Norm_A(I+Y BARG+Z J_01).
Every actual nonminimal all-independent quaternionic quartet gives one coherent branch where I=BARG=J_01=0, so every coefficient of both H and L must vanish at its actual shape tuple (outside the specified localization exceptions). Indeed after real specialization and extension to rational function field in Y,Z, the actual branch evaluation maps the multiplying element to zero, hence its multiplication determinant is zero. This joint norm retains coherence of the SAME branch, unlike simply requiring separate norms to vanish possibly on different branches.

The exact finite-field certificates in the companion replay prove the following. In both cases use the specified distinct split quartic roots, nonzero denominator units, nonzero skew squares and common normalized cubic split from the earlier norm method; pass to the quadratic extension of the base prime field (nonresidue certified) to split all s square roots. Each enumeration covers all 49,152 formal branches.

* Prime 433, shapes (190,253,17,210), common cubic roots (59,64,310), three quartic root sets (241,254,343,384), (31,261,297,312), (334,408,412,432). Exactly 32 branches have I=0, exactly 184 have BARG=0, and none have both zero. Therefore the lowest nonzero coefficient of H is [Y^32]H, the product of BARG on the 32 I-zero branches and I on the others. Its exact value mod433 is 243, nonzero. Norm(I) itself vanishes at this specialization.
* Prime 601, shapes (454,349,164,306), common cubic roots (308,398,496), three quartic root sets (155,218,329,549), (130,330,367,583), (57,260,287,316). Exactly 288 branches have I=0, 536 BARG=0, and 24 have both zero. Every one of the 24 joint-zero branches has J_01 nonzero. Therefore H(Y) is identically zero in this specialization, whereas the coefficient [Y^264 Z^24]L is nonzero, exactly 4 mod601. To see this coefficient product uniquely, first minimize total Y/Z degree to 288 (all I-nonzero factors must contribute constants). Then minimize Z degree to 24 (each joint-zero factor must contribute ZJ, all other I-zero factors must contribute Y BARG). All remaining factors are I. The replay computes this exact product.

These finite coefficients prove the new actual shape constraints are nonzero polynomials after clearing denominators. Mere modular nonimplication by itself would not prove characteristic-zero independence, because an equation might coincide after localization or reductions; the following exact regular lifts handle that subtlety.

## 4. Characteristic-zero strict nonimplication and regular joint branch

The verifier evaluates derivatives of I and BARG with respect to all four shape coordinates using dual numbers over the exact finite fields. Each monic root is differentiated implicitly: m²=M gives m'=M'/(2m); common centered cubic roots satisfy u'=((X0'/2)u+m0')/(3u²−X0/2); each R root satisfies R'=−P_shape'/P_R; and s²=h gives s'=h'/(2s). All denominator units are explicitly checked. Other operations obey ordinary exact product and quotient rules. Thus the derivative vectors are exact derivatives on the formal branch, not numerical finite differences.

At the first p433 specialization choose skew signs all minus, ordered common root tuple (123,374,369), and face branch indices (4,5,2) (zero-based, each ordered quartic root followed by its two square-root signs as implemented). Exact values:
 I=0, BARG=77, (J_01,J_02,J_12)=(90,107,79),
 grad I=(197,147,153,275).
All row support products are nonzero. In particular derivative in X0 is a unit. The simple split roots for all branch variables admit p-adic lifts by Hensel's lemma (work in the unramified quadratic extension of Q_433 if needed, with sqrt(3) lifting its specified root); hold the last three shape coordinates at arbitrary integer lifts and vary X0. Equivalently apply multivariate Hensel directly to the monic branch equations and the one equation I=0: the monic root derivatives are units, and its Schur complement is the nonzero implicit derivative 197. This produces a characteristic-zero shape point, all localization factors units, with a coherent algebraic branch I=0. The coefficient [Y^32]H stays a p-adic unit because its reduction is 243. Hence in characteristic zero the new necessary coherent coefficient condition is NOT implied by the previous mass-norm equation. In particular not every irreducible component of the earlier hypersurface can lie inside the new coherent obstruction. We do not assert the lifted point is real or physical; it is a rigorous algebraic nonimplication witness.

At the second p601 specialization choose all minus skew signs, ordered common root tuple (293,203,105), branch indices (6,1,6). Exact values:
 I=BARG=0;
 grad I=(113,19,259,56), grad BARG=(0,440,180,105);
 the (X0,X1) Jacobian minor is 438 mod601, nonzero;
 (J_01,J_02,J_12)=(579,127,343).
All supports again nonzero. Holding the last two shape coordinates at integer lifts, multivariate Hensel applied to the two phase-invariant equations together with the simple monic branch equations gives a characteristic-zero coherent algebraic branch satisfying both I=BARG=0, with the two-by-two minor still a unit. Hence H(Y) is identically zero at the lifted shape data. Nevertheless [Y^264 Z^24]L stays a unit (reduction 4), so the actual unit-circle necessary coefficient condition is not implied by the two phase determinant conditions even when jointly imposed on one coherent branch. This also provides a nonvacuous regular codimension-two algebraic branch intersection, albeit not a physical real solution.

The use of p-adic points here is purely exact algebraic nonimplication: if a polynomial implication held in characteristic zero over an algebraic closure, the Nullstellensatz or its radical ideal containment would persist under these characteristic-zero extension-field evaluations. The displayed witnesses refute such containment. We do not infer global pairwise coprimeness of all norm factors merely from these witnesses.

## 5. Exact regular/exceptional stratum distinction

On the open actual nonminimal branch chart where all the relevant monic roots are simple and the localization units are nonzero, the branch expressions vary real analytically with the four shape variables by the implicit function theorem. The derivatives above have explicit algebraic formulas throughout this chart. At any actual quartet branch where some two-by-two minor of grad I and grad BARG is nonzero, the two necessary equations I=BARG=0 define a local smooth codimension-two submanifold of intrinsic four-shape space. Thus every such regular actual quartet branch stratum has local shape dimension at most two; finite shape fibers and the prior finite gauge section give the same bound for its actual quaternionic moduli stratum. Any remaining branch not covered by this local bound lies in the explicit exceptional strata: a failed localization/simple-root condition, or all six gradient minors zero at I=BARG=0. These are algebraic conditions after clearing the indicated denominators. The preceding exact Jacobian certificate shows the regular two-equation branch intersection is algebraically nonvacuous; the independent J gates restrict it further.

This is NOT a proof that all components of the exceptional strata also have dimension at most two, nor that all algebraic regular solutions are physical. The independent zero-mean exceptional stratum theorem handles one such important chart globally. All calculations and reductions are exact and use actual relative component and quaternionic line data.
