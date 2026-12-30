# Complete equal-tilt equal-phase-magnitude two-balanced signed chart exclusion

Dec31 cycle. Continues actual signed rank33 all-independent quaternionic MU quartet after both-balanced orthogonal-kernel theorem. For both actual pure odd operators balanced in their two Cartan decompositions, use auxiliary phased axes g_X,g_Y and genuine oblique residual phase phi_X,phi_Y. Let r=a/b,t=c/d be their literal real support-axis tilt ratios in respective physical E,L kernel frames, tau=cot(phi_X),sigma=cot(phi_Y). We prove complete exclusion of |r|=|t| and |tau|=|sigma|, with arbitrary nonorthogonal angle between distinct physical kernel axes (orthogonal earlier separately). The proof identifies an exact physical normalizer copy relation, now excluded by global quaternionic double-swap symmetry theorem. No claim every balanced pair satisfies these equal-magnitude assumptions.

## 1. Actual coordinate signs and odd cross equations

Use physical real axes E,f,n for X and E,f',n' for Y with f'=j f+k n,n'=−k f+j n, j²+k²=1 (orientation-preserving L frame). The signed T weights s=sqrt(1-lambda²)>0 real cross E-L, l=−lambda≠0 imaginary L skew, zero imaginary E-L, others1. Both balanced pair normal forms have g_X=aE+b f,m_X=−bE+a f, g_Y=cE+d f',m_Y=−dE+c f', their auxiliary real graph even coefficients C_X,S_X and C_Y,S_Y with circles. Residual kernel phases p+iq and u+iv, where p=cos phi_X,q=sin phi_X,u=cos phi_Y,v=sin phi_Y. All a,b,c,d,p,q,u,v nonzero by earlier actual endpoint/zero-phase exclusions. Choose b,d>0 by local axis signs; equality of |r|,|t| allows r=t and hence a=c,b=d after orienting Y's f',n' simultaneously opposite if needed. To see this is a legitimate actual graph gauge, with f'',n'' both reversed choose g''=−g',m''=m', so t flips sign, and H line sign unimportant. Its even matrices are transformed by C_new=−C_Y,S_new=S_Y (negate R2 to match), retaining exact same actual space; residual phase on n' line unchanged. Thus no physical restriction by r=t. Orientation of L rotation may shift by pi, all expressions below use its actual j,k afterward.

Put tau=p/q, sigma=u/v. By |tau|=|sigma| and unit phases, take signs epsilon=sigma/tau∈{±1}, eta=v/q∈{±1}. Then u=epsilon eta p, v=eta q and define mu=epsilon eta. Literal other odd generators K_X,K_Y are pure quaternionic complex cross operators relative to kernel n,n', with coefficients (q+i p) g_X and (v+i u) g_Y (same irrelevant normalization). Actual odd-odd cross pairing yields
 s r t j+(2j²−1)+l tau sigma=0.                         (1)
Indeed real E-L cross gives s ac q v j, real L skew-symmetric-coordinate pair gives b d q v cos2δ, imaginary L skew gives l b d p u; dividing by nonzero b d q v gives (1). No sign assumption on tau,sigma.

For clarity derive the exact odd-even linear system. Express T(K_X) in Y local axes E,f',n' and divide by nonzero b q. Its complex Hermitian entries relevant to trace are:
  E-f': s r k, E-n': s r j, f'-f':2jk, n'-n':−2jk,
  f'-n':(2j²−1)+i l tau,
  E-E:0.
This follows by rotating real L symmetric cross and preserving orientation of its imaginary skew. Let actual Y g'=(c,d),m'=(-d,c) in support axes E,f'. Its prior even generators are
 R1=m'm'^T−P_n'+C_Y Sym(g',m')/sqrt2+S_Y Sym(g',n')/sqrt2,
 R2=S_Y Sym(g',m')/sqrt2−C_Y Sym(g',n')/sqrt2+Sym(m',n'),
 where cross n' columns multiplied by u−iv and rows conjugated. Define real trace functionals of the displayed physical T(K_X) on the four basic terms:
 L0=2k[j(1+c²)−s r c d],
 L1=sqrt2 k[(c²−d²)s r+2cd j],
 Lg/ sqrt2 = −sqrt2 d l tau / v,
 Lm=−2u s r j/d−2c l tau/v.
Here L0 is m'm'^T−P_n'; L1 is support Sym(g',m')/sqrt2; Lg is cross g'-n' with phase u−iv; Lm is cross m'-n' with that phase. For the last two formulas, write Rg=c s r j+d(2j²−1), Dg=d l tau, Rm=−d s r j+c(2j²−1), Dm=c l tau. Odd equation (1) is v Rg+u Dg=0, so Rg=−u Dg/v, Lg=2(u Rg−v Dg)=−2 Dg/v. Substitute (1) into Rm to obtain Rm=−s r j/d−c l tau sigma, and Lm stated. All divisions by v,d established nonzero.

Actual K_X vs Y even orthogonality gives precisely
 L1 C_Y+(Lg/sqrt2) S_Y=−L0,
 −(Lg/sqrt2) C_Y+L1 S_Y=−Lm.                        (2)
Its coefficient determinant L1²+(Lg/sqrt2)² strictly positive since d,l,tau,v nonzero. No extra solvability or circle condition imposed beyond actual quartet.

## 2. Equal magnitudes force literal auxiliary even parameter relation

Reverse X,Y. Since r=t and a=c,b=d, the reversed angle cosine is j, sine −k, so L0,L1 both negate. Its Lg/sqrt2 becomes mu times original because (sigma/q)/(tau/v)=epsilon eta=mu. Lm likewise becomes mu times original because p/u=mu and sigma/q=(mu)(tau/v), all the other variables agree. Thus reversed system for C_X,S_X, after multiplying equations by −1, is
 L1 C_X−mu (Lg/sqrt2) S_X=−L0,
 mu (Lg/sqrt2) C_X+L1 S_X=mu Lm.
By exact invertibility of (2), its unique solution is
 C_X=C_Y,       S_Y=−mu S_X.
This conclusion used all phase signs, not an assumption q,v positive.

## 3. Actual normalizer-copy identity and contradiction

Denote auxiliary real graph pair space before residual kernel phase by S0(C,S;g,m,n). It is invariant under ordinary physical conjugation K (even/odd direct sum). The literal actual X space is Ad_Dn(phi_X) S0(C_X,S_X;g_X,m_X,n), with Dn representing complex phase on the real line n; similarly actual Y.

Let P be the real orthogonal L-reflection fixing E and mapping f→f', n→−n'. Since r=t,a=c,b=d, it also maps g_X→g_Y and m_X→m_Y. In the literal auxiliary graph generators, changing sign of the n coordinate transforms S0(C,S) to S0(C,−S): R1's g-n cross sign changes, and negating the image of R2 restores canonical m-n coefficient with S changed, while H,K odd plane remains its whole span. Thus
 Ad_P S0(X) = S0(C_X,−S_X;g_Y,m_Y,n').
This P is a physical real block normalizer of T. It also transports a phase on n to identical phase on n' (sign of real line irrelevant). If epsilon=−1, use conjugation K on the ACTUAL space first: it changes phi_X to −phi_X and preserves auxiliary S0; if epsilon=+1 use no conjugation. Then
 Ad_P K^((1−epsilon)/2) S_X = Ad_Dn'(epsilon phi_X) S0(C_X,−S_X;g_Y,m_Y,n').

Now e^(i phi_Y)=u+i v=mu e^(i epsilon phi_X), as follows directly from u=epsilon eta p,v=eta q. The additional real phase multiplier mu=±1 on n' multiplies auxiliary S by mu (same sign-change argument). The actual Y has parameter pair (C_Y,S_Y)=(C_X,−mu S_X). Therefore its combined effect is exactly S0(C_X,mu S_Y)=S0(C_X,−S_X) before phase epsilon phi_X. This proves the exact actual space identity
 S_Y=Ad_P K^((1−epsilon)/2) S_X.
No relation only of scalar profiles: all actual centered operator spaces are mapped with literal phase and auxiliary even/odd generators.

But the independently established complete normalizer-copy no-go forbids precisely this identity in actual signed rank33. Equivalently P²=Id and actual block quaternion rotation Q yield W=Q P i if no conjugation, or W=Q P j if conjugation, each W²=−Id and exchanging both actual basis pairs; the global quaternionic double-swap theorem gives contradiction. Thus no two-balanced signed rank33 configuration can simultaneously have equal magnitude support tilts and equal phase cotangents.

The remaining double-balanced cases must differ in at least one of these magnitudes, as well as have nonorthogonal distinct N axes and genuine oblique/nonzero residual phases. This is a scoped exact exclusion, not unrestricted MUB6.
