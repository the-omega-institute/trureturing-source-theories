# Complete two-balanced orthogonal physical kernel-axis exclusion in signed rank33

Dec31 cycle. Continues actual all-independent quaternionic MU quartet signed opposite intrinsic spectrum {lambda,-lambda,-lambda}, 0<|lambda|<1, after rank33 reduction. Here both actual pure odd kernel operators have equal squared-norm decomposition (1/2 in each of their two actual Cartans), and their real axial kernel lines in L are mutually perpendicular. We prove complete exclusion of this physical chart, with genuinely oblique phased axes and both nonzero cosine phases; all other axis/phase cases already excluded by preceding balanced theorems. This removes the whole both-balanced orthogonal-kernel class, not either single-balanced general case or unrestricted MUB6.

## 1. Actual balanced pair normalizations and physical axes

Use prior exact balanced auxiliary graph conjugation and real even/odd normalization for each pair. Physical real axes E,f,n for X; its pure odd H_X=i(E f^T−f E^T)/sqrt2 axial n. The other pair has physical axes E,n,−f (right-handed rotation of L by pi/2): its H_Y pure odd E-n, axial f. This choice is possible precisely under the present orthogonal axial line hypothesis; signs of unit operators and physical coordinate axes are free. Both pairs have auxiliary phased axis and real support rotation
 g_X=a E+b f, m_X=−b E+a f,
 g_Y=c E+d n, m_Y=−d E+c n,
 a²+b²=c²+d²=1.
Their real auxiliary phases on kernel n and −f respectively have p+iq and u+iv as unit phases; p=cos phi_X,q=sin phi_X,u=cos phi_Y,v=sin phi_Y. Prior exact balanced exclusions remove any a,b,c,d zero (axis aligned or perpendicular), and any p,q,u,v zero (q/v zero would give total odd2). Consequently all these eight parameters nonzero. Choose b,d positive by simultaneous signs of local g,m (the actual basis sets and H line unaffected). The phase signs q,v can be either; they cancel below without any new assumption. Set
 r=a/b, t=c/d, R=r²>0,T=t²>0,
 tau=p/q, sigma=u/v (nonzero real).
Physical T has weight s=sqrt(1-lambda²)>0 on real E-L cross, l=−lambda nonzero on imaginary L skew, zero on imaginary E-L cross, weight1 otherwise. l²+s²=1.

In each local coordinate system (physical E,f,n for X, E,n,−f for Y) the two even generators before its phase on kernel n-local are
 R1=m m^T−P_n+(C/sqrt2)(gm^T+mg^T)+(S/sqrt2)(gn^T+ng^T),
 R2=(S/sqrt2)(gm^T+mg^T)−(C/sqrt2)(gn^T+ng^T)+(mn^T+nm^T),
 C²+S²=1;
 actual other odd generator before phase is i(gn^T−ng^T)/sqrt2. Their actual physical images are obtained by multiplying cross n columns by conjugate of p+iq (or u+iv), and transposes by its conjugate; no change to real support block. These are the earlier literal balanced auxiliary formulas, not restrictive extra assumptions on the even parameters. H_X,H_Y are killed by T.

## 2. Odd–odd plus odd–even cross equations force exact norm relation

The other odd directions K_X,K_Y are pure cross between their respective g and kernel n; physical coefficients proportional to q+i p and v+i u. Their actual cross pairing under T in common E,f,n axes is b d(−q v+l p u) (up to the same positive normalization). Indeed L bases rotated by pi/2 negate the real symmetric L cross coefficient and preserve the imaginary skew orientation; their real exceptional cross entries are in different slots E-n versus E-f. Thus
 l tau sigma=1.                                      (1)

Compute actual K_X vs Y even equations. In Y local coordinates E,n,−f, the T(K_X) entries relevant to the trace are real E−n (second local coordinate) s a q, and cross between local second and third coordinates −b q+i l b p, with zero diagonal. In reverse (K_Y vs X), the sign on the real exceptional cross is reversed, and the symmetric L cross coefficient also negated while its imaginary skew stays oriented. Substitute the literal even matrices of Section1. For side X let C_X,S_X be its even parameters, and define scaled Cx=C_X/sqrt2,Sx=S_X/sqrt2. Put
 A0=−s t, B0=l sigma/q=1/(tau q).
The two actual orthogonality equations from K_Y are exactly
 (a²−b²) A0 Cx − b B0 Sx = A0 a b,
 b B0 Cx +(a²−b²) A0 Sx = a B0.                    (2)
For Y same equations with (a,b,r,t,tau,q) replaced by (c,d,t,r,sigma,v) and A0=+s r, B0=l tau/v=1/(sigma v). These follow by literal trace multiplication; below we also verify the resulting actual matrix representatives satisfy all five odd–odd/odd–even cross equations exactly. The coefficient determinant
 Delta=A0²(a²−b²)²+b² B0²>0
because b,B0 nonzero. Thus no alternate solution:
 Cx = a b [A0²(a²−b²)+B0²]/Delta,
 Sx = a A0 B0(a²−2b²)/Delta.
The genuine circle constraint Cx²+Sx²=1/2 is equivalent to
 Delta=2a²(A0² b²+B0²).
Using a²=R/(1+R),b²=1/(1+R), B0²=1+1/tau² and exact (1), this reduces to
 z T f(R)+g(R)(1+1/tau²)=0,
 z R f(T)+g(T)(1+l² tau²)=0,                      (3)
 where z=s²∈(0,1), f(x)=−x²+4x−1, g(x)=(2x−1)(1+x).
These two equations alone exclude R or T equal to 1/2, 2, or either root of f (at each such boundary their terms cannot cancel; f(R)=0 leaves nonzero g(R), g(R)=0 leaves positive f(R), R=2 both positive). More broadly each R,T must lie either in (2−sqrt3,1/2) or (2+sqrt3,infinity) by signs of f,g; one each is impossible since large x requires opposite ratio at least2. We need only the nonvanishing factors just stated.

Set F=−R f(T)/g(T), G=−T f(R)/g(R); positive by (3). Let alpha=l² tau², beta=1/tau², so alpha,beta>0 and alpha beta=l²=1−z. Equations (3) give alpha=zF−1,beta=zG−1. Hence F,G>1. Multiplying and using alpha beta=1−z yields z²FG−z(F+G−1)=0. Since z>0,
 z=(F+G−1)/(FG),      h=tau²=F/(G−1).                (4)
The second identity follows beta=(G−1)/F. All denominators nonzero explicitly.

## 3. Simplify actual even generators and verify exact equations

Using Delta=2a²(A0² b²+B0²) and equation (3), the solved Cx simplifies exactly to
 Cx=(3R−1)/(2 r R).
Indeed Cx=[T(R−1)+G(1+R)]/[2r(T+G(1+R))]; substituting G=−T f(R)/g(R) cancels R−2 (nonzero). Similarly Cy=(3T−1)/(2 t T).

Write Sx=eps_X Dx sqrt((1+tau²)/(1+R)), eps_X=sign(q), q=eps_X/sqrt(1+tau²).
The solved value above gives
 Dx=−(1+R)(2R−1)/(2 r R tau s t),
 Dy=+(1+T)(2T−1)/(2 t T sigma s r).
These are nonzero by the antecedents. This scaling retains both signs of q,v: in R1 cross n, Sx multiplies p−iq=q(tau−i), so eps_X cancels; for R2 scale the entire generator by eps_X sqrt((1+R)(1+tau²)), an irrelevant nonzero real scaling. Thus no sign-choice or phase root dropped.

For plain notation let g0=(r,1),m0=(−1,r), D0=1+R, H0=1+tau² (unnormalized real support columns). In local X coordinates E,f,n the following actual spanning operators are therefore valid:
 A_X with zero support block and n diagonal, cross n column g0(1+i tau) (nonzero real rescale of K_X);
 B_X top block (m0 m0^T+Cx(g0 m0^T+m0 g0^T))/D0, n diagonal −1,
 cross n column Dx g0(tau−i)/D0;
 Z_X top block Dx H0(g0 m0^T+m0 g0^T)/D0, n diagonal0,
 cross n column (−Cx g0+m0)(tau−i).
Hermitian entries are understood for each cross row. Analogous Y operators use r,t,tau swapped with t,r,sigma, sign plus in Dy; move Y into common physical E,f,n by the real rotation O=[[1,0,0],[0,0,−1],[0,1,0]]. These are exact actual images of the balanced R1,R2 after the justified phase scaling.

For explicit review of equation derivation, the replay first constructs the unsimplified solutions Cx,Sx from the linear equations (2) (via their positive Delta), writes these same literal representative matrices with Dx=Sx sqrt((1+R)/(1+tau²)) eps_X, and verifies all five cross inner products involving either A_X or A_Y vanish identically under sigma=1/(l tau). It also symbolically verifies that the circle norm equality for the unsimplified solved Cx,Sx is equivalent to the first equation (3) with nonzero rational factor (and same swapped). The equations (2) themselves are reversible because their real coefficient determinant is strictly positive, as established. No new hidden orthogonality assumption.

## 4. Remaining actual even-even cross constraints reduce to three incompatible polynomials

We still require <T B_X,B_Y>=<T B_X,Z_Y>=<T Z_X,B_Y>=0. (The fourth even-even equation not needed.) Substitute the simplified representatives of Section3, using sigma=1/(l tau), l²=1−s² and (4). Literal exact matrix products in the replay yield the following three necessary polynomial equalities:
 P(R,T)=0, Q(R,T)=0, Q(T,R)=0,
 where
 P=4R³T³+10R³T²−10R³T+2R³+10R²T³+2R²T²−5R²T+3R²−10RT³−5RT²+5RT+2T³+3T²−1,
 Q=4R³T³−18R³T²+12R³T−2R³−10R²T³+R²T²+8R²T−3R²+19RT³+14RT²−5RT−3T³−5T²−T+1.
To make factor scope explicit, take the numerator of each rational trace after combining fractions, reduce l²+s²−1, remove any monomial factor in r,t,s,tau (all nonzero), and write remaining even polynomial in R,T,z,h. The replay verifies parity and the exact identities after (4):
 N00=−P,
 N01=−K Q/[R T(T+1)(R²−4R+1)(T²−4T+1)],
 N10=(2R−1)K Q(T,R)/[T(T+1)(2T−1)(R²−4R+1)L0],
 where K=(R+1)(2R−1)(T+1)(2T−1)(F+G−1) and L0=(R+1)(2R−1)(G−1).
All their displayed factors are nonzero by R,T>0, F,G>1, g and f nonzero. The original trace denominators are nonzero from r,t,s,l,tau,sigma and positive 1+R,1+T, etc; the exact source representative formulas above establish this before algebra. Thus the three polynomial conclusions are sound even at any special remaining shape (no generic degree division).

The exact finite polynomial resultants in T factor as
 Res_T(P,Q)=−1296 R^5 (R+1)^6 (2R−1)^2 (R²+3R−1)^2,
 Res_T(Q,Q(T,R))=1296 R^5 (R+1)^5 (11R²−13R+3)
                    *(4R^6−28R^5+32R^4+17R³−13R²−R+1).
Their gcd up to nonzero rational scalar is exactly R^5(R+1)^5, verified by exact Euclidean polynomial arithmetic. Since R>0, neither factor vanishes. Common T root of all three polynomials would make both resultants zero regardless of any special leading coefficient. Contradiction.

Therefore no all-independent actual quaternionic quartet of the signed rank33 chart can have both pure odd decompositions balanced and their physical axial kernel lines orthogonal. This is a complete exclusion of that two-sided physical chart. Nonorthogonal distinct lines with both balanced, or at least one unequal decomposition, remain. No unrestricted MUB6 or full signed-spectrum claim.
