# Removal of the unequal incident sum branch, including singular imaginary coefficient matrix

The explicit unequal-rotor resultant factors proved previously leave x+y=2/3 or the signed F_eps(x,y)=0. We now prove the SUM branch itself impossible under the same actual physical independent triangle hypotheses when x≠y. This strengthens the all-six constant axial chart finite fibres from five adjacent values to four, and forces every actual incident pair to satisfy its physically determined chirp quartic, not merely one of two branches. This is still necessary structure, not unrestricted MUB6 exclusion.

## 1. Exact specialization of the homogeneous resultant at U=0

Use the preceding notation a=A²,b=B², with unequal rotors 0<b<a<1, and x,y the actual positive squared axial constants. Assume x+y=2/3. Writing z=√(xy)>0, a+b=1+z and a−b=√((1−x)(1−y))=√(1/3+z²). Thus a>(1+1/√3)/2 and a<1; equivalently b=(3a−2)/(6a−3) from U=6ab−3a−3b+2=0, with 0<b<1/3. All denominators here are nonzero.

Take the transformed homogeneous quartics f,g of the preceding exact factorization (variable w=r v/u in chart u=1, where r=A B e for equal chirps and r=C D e for opposite). Set b=(3a−2)/(6a−3) formally. In the equal case both quartics have the squared factor L² with L=(2a−1)w−a; the opposite case L=(2a−1)w+a−1. This assertion is an exact rational polynomial divisibility checked by the independent-testable companion script, retaining the full degree4 homogeneous forms. Divide both specializations by the same L², leaving homogeneous quadratics. Their full degree2 Sylvester resultants are respectively
 equal:
 -64 a² (3a−2)^6 (3a²−1) (3a²−6a+2)^2 (3a²−3a+1)^6 (6a²−6a+1) / [6561 (2a−1)^20],
 opposite:
 -64 (a−1)^2 (3a−1)^6 (3a²−1)^2 (3a²−6a+2) (3a²−3a+1)^6 (6a²−6a+1) / [6561 (2a−1)^20].
Both are nonzero for a in the actual interval a>(1+1/√3)/2, a<1. Indeed 3a²−1>0, 3a²−6a+2=3(1−a)²−1<0, 3a²−3a+1>0 and 6a²−6a+1>0; all other displayed factors are nonzero. No omitted specialization of degree drop is needed because the resultant is the full fixed degree2 homogeneous Sylvester determinant. Therefore every common projective root of the original two quartics must lie on L=0. The homogeneous coefficient of w in L is 2a−1≠0, so u=0 is impossible; also v≠0 because a>0,1−a>0 and r≠0. Translating w=r v/u gives
 equal: v/u=(2−3b)/(A B e),
 opposite: v/u=(1−3b)/(C D e).
These are exactly the directions of the singular imaginary adjugate matrix (the two N components vanish). We now use the original real and imaginary equations rather than losing information at det zero.

## 2. Exact contradiction for the singular equal-chirp direction

Use the original normalized component minority values pa=−D v, qa=−C u, pb=(−B u−e A v)/2, qb=(e B u−A v)/2. Put p=P/c,q=Q/c with c≠0 by independence. Define f=D v/A,g=C u/B, both nonzero because the rotors are unequal and u,v nonzero. The first imaginary equation, divided only by nonzero A B c, yields
 f p+g q=−1.
The relation v/u above and U=0 imply (2−3b)(3a−2)=3ab; hence v²/u²=(2−3b)/(3a−2), giving u²=(3a−2)/(3(a−b)), v²=(2−3b)/(3(a−b)). Set H=3a²−3a+1>0. Direct substitution yields
 f²=(1−a)/(2H), g²=(2a−1)(3a−1)/(2H), so f²+g²=1.
Also A pa+D qb=−f and B qa+C pb=−g: for example the first ratio to f is −3a/2+ABe/(2(v/u))=−1 using ABe/(v/u)=3a−2; the second ratio is −3b/2−ABe(v/u)/2=−1. Dividing the original SUM of real equations by c² and using P²+Q²=1 yields
 p²+q²=2+2[(A pa+D qb)p+(B qa+C pb)q]=4.
The original real alpha equation divided by c², after replacing 1/c²=p²+q², is
 a+b−b p²−a q²−2a f p−2b g q=0.
Using p²+q²=4, fp+gq=−1 and a≠b, this simplifies to p²−2fp=3.

Let h=fq−gp. Exact identity (fp+gq)²+h²=(f²+g²)(p²+q²) gives h²=3, and p=f(fp+gq)−g h=−f−g h. Then p²−2fp=3(f²+g²)+4fgh=3+4fgh, which cannot equal3 because f,g,h are all nonzero. This contradicts the original equations.

## 3. Exact contradiction for the singular opposite-chirp direction

Now minority values are pa=(D v+e C u)/2, qa=(C u−e D v)/2, pb=B u, qb=A v. Define p=P/c,q=Q/c as before and f=A v/D,g=B u/C, both nonzero. The second imaginary equation yields
 fp+gq=1.
The direction v/u=(1−3b)/(CDe) and U=0 give (1−3b)(3a−1)=3(1−a)(1−b), hence v²/u²=(1−3b)/(3a−1), and u²=(3a−1)/(3(a−b)), v²=(1−3b)/(3(a−b)). With H as above, substitution gives
 f²=a/(2H), g²=(2a−1)(3a−2)/(2H), so f²+g²=1.
The real-sum coefficients are A pa+D qb=f, B qa+C pb=g: the first ratio equals (3(1−a)+CDe/(v/u))/2=1, the second equals (3(1−b)−CDe(v/u))/2=1. Consequently p²+q²=4. The original separate real beta equation similarly becomes
 C²+D²−C²p²−D²q²+2D²fp+2C²gq=0.
Since C²−D²=a−b≠0, combining these equations gives p²+2fp=3.
Again h=fq−gp has h²=3; p=f−gh. Thus p²+2fp=3−4fgh, contradicting nonzero f,g,h.

Both chirp types are thereby impossible on the sum branch. This argument covers both potential projective infinity and actual singular imaginary determinant; it does not assume the latter away. The use of the quadratic quotient resultants is exact symbolic rational arithmetic (see replay), not a root approximation.

## 4. Consequences

For every unequal incident pair of row-constant axial links with distinct projective signs in the independent chart, the only remaining necessary condition is
 9xy(x+y−2)+3(x+y)−2+epsilon*9√(xy)(1−x)(1−y)=0
with epsilon its actual equal/opposite chirp sign. At every anchor of an all-six constant-magnitude quartet, the three epsilon signs multiply to −1 by the earlier actual chirp frustration. For fixed x the signed quartic now gives at most FOUR possible adjacent squared axial values and no extra sum value. Thus after fixing any edge in the full quartet, at most 4^5=1024 side-constant configurations survive these necessary tests, and their field has transcendence degree at most one. No claim all those algebraic candidates lift physically, or that no such quartets remain, is made.

Companion exact replay derives the two specialized degree4 quartic pairs, proves divisibility by the full homogeneous linear-square factor and both complete degree2 quotient resultant identities, and checks the exact algebraic substitutions leading to f²,g² and the final two identities. The original full-resultant replay and finite-field checker are separate prior artifacts.
