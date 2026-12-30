# Single exchanged pair with commuting complementary structure: a forbidden spectral region

Consider an actual all-independent quaternionic MU quartet A,C,B,D in H^3 and a quaternionic unitary W with W^2=-I exchanging A and C and preserving B and D individually as ray sets. Assume W commutes their intrinsic J2=J_BD. We prove the normalized anticommutator of J1=J_AC and J2 must have spectrum {-a,0,a} with 0<a<3/5. The stated threshold excludes the whole continuous a≥3/5 branch, not the entire single-exchange class.

## 1. Actual normalization and odd constraints

As in the independently reviewed full double-exchange theorem, W anticommutes J1, because otherwise its projective complex qutrit action is a rank-one reflection or identity, which cannot carry a MU ray basis to another. Normalize J1=i,W=j. Since J2 commutes j and is skew-Hermitian, write J2=A+jB for real A skew and B symmetric. Then A²−B²=-I, AB+BA=0. A=0 would give anticommutation of the intrinsic structures, already excluded. Thus A rank2, its kernel real line E; B preserves E and L=E-perp. On E B=±1. On L, choose real orthogonal basis so B=diag(b,-b), A=[[0,a],[-a,0]], a>0, a²+b²=1. The a=1 case has normalized anticommutator spectrum {-1,0,1} and is previously excluded by mixed-endpoint theorem. After changing sign of intrinsic J2 and relabeling L coordinates with orientation as necessary, take B_E=1 and b≥0. Put a=2cd, b=c²−d², c≥d>0,c²+d²=1. Then normalized Hermitian anticommutator -(J1J2+J2J1)/2 = -iA has eigenvalues {-a,0,a}.

In J2's complex chart take coordinates E R+, h+=(c,jd)R+, h−=(jd,c)R−, where R±=(1±k)/sqrt(2); the L pair entries are quaternion columns in the above physical L basis. The columns form an orthonormal quaternionic frame Q. Direct multiplication using jc· etc gives J2 Q=Q i and WQ=Q diag(i,i,-i). Thus W acts in Y chart as projective rank-one reflection. Both B,D must have exactly one fixed ray and a swapped pair: if one were fully fixed, every ray of the other MU basis has minority projection squared1/3 (minority h− is an actual ray of the fixed basis); yet every permutation involution of three rays has a fixed ray, whose minority weight is 0 or1, impossible. Hence each fixed ray b0,d0 is in the majority plane (a fixed minority would force all its orthogonal basis rays in majority individually fixed). The swapped other rays are (h−±u_B)/sqrt(2), (h−±u_D)/sqrt(2) after allowed phases, with u_B,u_D complex unit vectors in majority C². Actual cross MU gives Re<u_B,u_D>=0 and |<u_B,u_D>|²=1/3 by the two equations |1±<u_B,u_D>|²/4=1/3. Hence u_B,u_D orthonormal over R and the absolute imaginary pairing 1/sqrt3.

The W-odd parts of their centered Cartans are exactly the real lines of majority-to-minority Hermitian cross matrices specified by u_B,u_D. In X's complex chart W is ordinary conjugation exchanging A,C, so X odd dimension2 and its even plane is graph type. Under actual projection from physical Y to X, an odd matrix with majority complex cross vector (z=x+iy,u=w+iv) maps to pure imaginary skew matrix with respective upper entries in physical coordinates E,1,2 equal to d x,c y,v. Indeed R+ z R−* = xk+yi, and multiplying first column cross by -jd gives dxi−dyk, the second by c gives c xk+c yi; the L cross is i v plus k w because c²+d²=1. Hence T_odd has kernel exactly real u-line. Cross MU orthogonality to dimension2 X odd plane in dimension3 requires rank on Y odd plane at most1. Thus its kernel line belongs to this plane. Choose real orthonormal basis of Y odd plane consisting of (0,1) and (z,iv); v real, x²+y²+v²=1. Absolute imaginary symplectic pairing is unchanged by real orthogonal change of plane basis, so v²=1/3 and x²+y²=2/3. The X graph axial direction g (orthogonal to its odd plane) is proportional to g_raw=(v,-cy,dx) in physical (E,1,2) coordinates by the actual axial convention for skew matrix. In particular 1/3<g_E²<1, and with C=c²,D=d² its exact reciprocal is 1/g_E²=1+3(C y²+D x²).

## 2. Sum of actual fixed projectors and scalar graph obstruction

The two majority unit vectors u_B,u_D are an orthonormal real rotation/reflection of (0,1),(z,iv); therefore P_{u_B}+P_{u_D} equals the sum of the two latter rank-one complex projectors. Fixed rays b0,d0 are the respective complex orthogonal complements of u_B,u_D in majority. Consequently their centered projector sum in the Y chart is N_Y=P_{b0}+P_{d0}-2I/3 with diag(2/3,0,-2/3) in (E,h+,h−), E-h+ upper offdiag ivz, all others zero. This is actual physical data in S_Y, regardless of orientation of the real rotation/reflection. Project its transported physical quaternionic matrix Q N_Y Q* onto real symmetric matrices of X. Since R+ i R+*=j, the E-h+ cross complex number ivz=-v y+i v x gives real E,1 upper entry -c v y and E,2 entry d v x. The h− diagonal gives L diagonal -2d²/3,-2c²/3, its offdiag is purely j and drops under real projection. Hence N=T_R(N_Y) is real symmetric traceless, with diag(2/3,-2D/3,-2C/3) and only nonzero upper offdiagonal entries N_E1=v(-cy), N_E2=v(dx).

Cross MU implies N trace-orthogonal to X even plane. Take any real orthonormal frame g,m,n with g=g_raw/||g_raw||. The actual graph row-phase theorem (from full double-swap and earlier total odd2 proofs) gives even generators
R1=[[0,C0/sqrt2,S0/sqrt2],[C0/sqrt2,1,0],[S0/sqrt2,0,-1]],
R2=[[0,S0/sqrt2,-C0/sqrt2],[S0/sqrt2,0,1],[-C0/sqrt2,1,0]],
where C0²+S0²=1. Orthogonality to both gives
(N_mm-N_nn)^2+4N_mn² = 2(N_gm²+N_gn²)
by squaring their two linear equations and adding. Using trace N=0 and decomposing at g, the left-hand side equals 2tr(N²)+(g^TNg)²−4||Ng||². Right side equals 2||Ng||²−2(g^TNg)². Thus
2tr(N²)+3(g^TNg)²−6||Ng||²=0.
Multiply by ||g_raw||^4 to avoid divisions.

## 3. Exact forbidden region

Set X=x²,Y=2/3−X,L1=C Y,L2=D X,G=1/3+L1+L2=||g_raw||². The three exact unnormalized quantities are
A0=g_raw^T N g_raw=2/9+(2/3)(C L1+D L2),
N2=tr N²=(4/9)(1+C²+D²)+(2/3)(L1+L2),
H=||N g_raw||²=(1/3)(2/3+L1+L2)^2+L1(1/3−2D/3)^2+L2(1/3−2C/3)^2.
Thus F=2 N2 G²+3 A0²−6 H G must vanish.

For 1/2≤C≤9/10, put C=1/2+(2/5)u, X=(2/3)t, u,t∈[0,1]. The exact polynomial -F is positive throughout this rectangle: its bivariate Bernstein coefficients (degrees 4 in u,3 in t) are all at least 313/50625 (companion exact SymPy replay computes them using the explicit formulas above and validates the lower bound). This includes both endpoints and all phase signs because only x²,y² occur. Therefore a=2sqrt(C(1-C))≥3/5 is impossible, since C≥1/2 and a decreases as C increases. The surviving branch has a strictly between 0 and3/5. This is a structural forbidden spectral interval for a hypothetical single-exchange symmetry, not an unrestricted MUB6 claim and not the completion of the commuting branch.

## Full commuting-complement exclusion

# Complete commuting-complement single-swap exclusion (exact resultant delta)

Continue the physical single-swap normalization and actual graph equations in the preceding spectral-region argument. We strengthen the forbidden spectral region to the whole commuting-complement case. In particular there is no quaternionic unitary W²=-I swapping A,C and preserving B,D individually in an all-independent quaternionic MU quartet, if W commutes J_BD. The other anti-commuting-complement branch remains open. No unrestricted MUB6 assertion.

Use the exact previous variables c,d>0, c²+d²=1,C=c²∈(1/2,1), X=x², x²+y²=2/3,v²=1/3, t1=-cy,t2=dx, h=t1²+t2²>0,G=h+v². The endpoint C=1/2 corresponds a=1 and was previously excluded. Let g_raw=(v,t1,t2), and N the actual transported fixed-projector sum from the preceding proof.

## 1. Second physical equation: difference of fixed projectors

In the complex majority plane of Y, use the real orthonormal basis u=(0,1), u'=(z,iv), z=x+iy of the actual odd plane. Then u_B,u_D are obtained by a real orthogonal 2x2 coefficient matrix. Their projector difference is a nonzero coefficient combination of P_u−P_u' and uu'^*+u'u^*, with coefficients on the unit circle (possibly an overall sign). The fixed rays b0,d0 are their respective complex orthogonal complements in majority, hence P_b0−P_d0=−(P_uB−P_uD). Both fixed rays are actual, so their centered difference is in S_Y and its physical complex real projection lies in the orthogonal complement of X even plane.

Write M1, M2 for real projections of P_u−P_u' and uu'^*+u'u^* transported by Q from preceding proof. The first Y matrix has diagonal (-2/3,+2/3,0) in (E,h+,h−), E-h+ cross ivz (same as N_Y). Therefore M1 has diagonal (-2/3,2C/3,2D/3) and same real cross as N; indeed M1−N=diag(-4/3,2/3,2/3)=−2(P_E−I/3). The second Y matrix has E-h+ cross z, zero diagonals. As R+ z R+*=x+jy, M2 has real E,1 cross c x and E,2 cross d y, all other entries zero. Thus some nonzero coefficient combination of M1,M2 is trace-orthogonal to the X even graph plane. Since N itself is trace-orthogonal, the two residual vectors of E=P_E and M2 on that plane must be proportional (possibly zero), using tracelessness of R1,R2. This deduction includes every coefficient orientation and does not divide by either coefficient.

## 2. Eliminate actual graph orientation without divisions

Take unnormalized mutually orthogonal coordinate vectors
g0=(v,t1,t2), m0=(h,-v t1,-v t2), n0=(0,-t2,t1).
Their squared norms are respectively G,hG,h, all positive. For arbitrary real symmetric M let
W_R(M)=m0^T M m0−G n0^T M n0;
W_I(M)=2 m0^T M n0;
V_R(M)=g0^T M m0;
V_I(M)=g0^T M n0.
In the corresponding orthonormal g,m,n frame, the graph even equations from R1,R2 can be combined as w(M)+(C0+i S0) conjugate(v_graph(M))=0, where
w(M)=M_mm−M_nn+2iM_mn = (W_R+i sqrt(G) W_I)/(hG),
v_graph(M)=sqrt(2)(M_gm+iM_gn)=sqrt(2)(V_R+i sqrt(G)V_I)/(G sqrt(h)).
Both formulas follow directly by dividing by the coordinate norms, so the scale factor between them is common to all M. Use the actual equation for N to eliminate C0+iS0 by cross multiplication, not division. Then for each M orthogonal to the graph plane its residual vanishes:
R'_M=(W_R+i sqrt(G)W_I)(V_R(N)−i sqrt(G)V_I(N))−(W_R(N)+i sqrt(G)W_I(N))(V_R−i sqrt(G)V_I).
This is linear over R in M, and kills N and I directly. Thus from section 1, R'_E and R'_{M2} obey real linear dependence: det of their real/imaginary components zero. This remains necessary even if either N projection component vanishes; no assumption of nonzero complex amplitude, no lost phase branch.

Writing R'_M = R0(M)+i sqrt(G) R1(M), the determinant divided by sqrt(G)>0 is R0(E)R1(M2)−R1(E)R0(M2), where
R0=W_R V_R(N)+G W_I V_I(N)−W_R(N)V_R−G W_I(N)V_I,
R1=W_I V_R(N)−W_R V_I(N)−W_I(N)V_R+W_R(N)V_I.

## 3. Exact polynomial certificate

The companion exact SymPy replay constructs the matrices and vectors above and reduces the determinant polynomial modulo c²+d²=1, x²+y²=2/3, v²=1/3 by rational Gröbner reduction. It verifies exactly
R0(E)R1(M2)−R1(E)R0(M2)
= 4cd (6CX−2C−3X)^3 (6CX−2C−3X−1) Q(C,X)/19683,
with
Q=-216 C^4 X^2+144 C^4 X+216 C^3 X^3+216 C^3 X^2−252 C^3 X+4 C^3−324 C^2 X^3−54 C^2 X^2+198 C^2 X+12 C^2+162 C X^3−72 C X−18 C−27 X^3+9 X+2.
The leading two bracketed factors are -3h and -3G, both nonzero. Also c,d>0, leaving Q=0.

Let f(C,X)=-81F/2, where F is the explicit scalar graph obstruction in the preceding proof (and still must vanish). Exact elimination over X gives
Res_X(f,Q)=22674816 C^5(C−1)^5(2C−1)^9 [4 C^4−8 C^3−20 C^2+24 C+9].
A common root in X forces this polynomial in C to vanish, including potential degree drops (Sylvester resultant necessity does not require both leading coefficients nonzero at specialization). All displayed factors are nonzero for C∈(1/2,1), because final quartic is 4p²+24p+9 with p=C(1−C)>0. Contradiction. Together with the already excluded endpoints a=0 and a=1, this proves full exclusion of the commuting complementary-structure case of a single order-two exchange.
