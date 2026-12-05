"""Independent exact CAR and source-generator review; no author-code imports."""
from sympy import Matrix, Rational as Q, symbols, eye, diag, trace, expand, factor, simplify, sqrt, kronecker_product as kron

x,y,c,s,v,t=symbols('x y c s v t',real=True)
e,eb,f,fb=symbols('e eb f fb')
A=Matrix([[3+x,0,0,e],[0,3+y,f,0],[0,fb,3-y,0],[eb,0,0,3-x]])/2
B=Matrix([[5+3*x,0,0,3*e],[0,5+3*y,3*f,0],[0,3*fb,5-3*y,0],[3*eb,0,0,5-3*x]])/2
R=Matrix([[9+7*x,0,0,7*e],[0,9+7*y,7*f,0],[0,7*fb,9-7*y,0],[7*eb,0,0,9-7*x]])/36
Jw=Matrix([[0,0,1,0],[0,0,0,1],[0,0,0,0],[0,0,0,0]])
Jc=Matrix([[0,1,0,0],[0,0,0,0],[0,0,0,-1],[0,0,0,0]])
T=diag(1,-1,-1,1)
U=kron(eye(2),Matrix([[c,s],[s,-c]]))
assert (A*A-B).applyfunc(lambda z: expand(z).subs(e*eb,1-x*x).subs(f*fb,1-y*y).expand())==Matrix.zeros(4)
assert (A*B-18*R).applyfunc(lambda z: expand(z).subs(e*eb,1-x*x).subs(f*fb,1-y*y).expand())==Matrix.zeros(4)
def reduce(q):
    q=expand(q).subs(e*eb,1-x*x).subs(f*fb,1-y*y)
    q=expand(q)
    terms=q.as_poly(c,s)
    total=0
    for (i,j),co in terms.terms():
        assert i%2==0 and j%2==0, (i,j,co)
        total+=co*(1-v)**(i//2)*v**(j//2)
    return factor(total)

gamma=Q(9,4)/(1+t**3)
qalpha=Q(9,4)*(t-1)*(t*t-1)/(t**3-1)  # alpha beta
Ar,Br,Rr=(U*M*U.T for M in (A,B,R))
occ=[]; F=[]; G=[]
for J in (Jw,Jc):
    occ.append(reduce(trace(Rr*J*J.T)))
    F.append(reduce(trace(Br*J*Ar*J.T)/18))
    G.append(reduce(trace(Ar*J*Br*J.T)/18))
print('Actual empty occupations:',occ)
print('Signed warm forward/reverse:',F[0],G[0])
print('Signed cold forward/reverse:',F[1],G[1])
V=factor(sum(gamma*(1+(t**3-1)*z-t*t*ff-t*gg)-qalpha*z for z,ff,gg in zip(occ,F,G)))
phase=(e*fb+eb*f)/2
C0=factor(V.subs({x:0,y:0,e:0,eb:0,f:0,fb:0,v:0}))
a=factor(((gamma*(t**3-1)-qalpha)*Q(7,36)-gamma*(t*t-t)*Q(1,18)))
k=factor(gamma*(t*t+t)/24)
w=1-2*v
pred=C0+a*((1+w)*x+(1-w)*y)+k*(1-w*w)*(x*y-1-phase)
assert factor(V-pred)==0
print('ALL-v CAR coefficient identity: PASS')
print('C0_reduced =',C0,'a =',a,'k =',k)

for tq in (Q(4,3),Q(3,2)):
    av,kv,Cv=[factor(z.subs(t,tq)) for z in (a,k,C0)]
    h=factor(-av/(2*kv))
    P=factor(Cv-2*kv-av*av/(2*kv))
    S=factor(Cv-3*kv)  # global for 4/3; at v=1/2 only for 3/2
    gap=factor(P-S)
    if tq==Q(4,3):
        assert (av,kv,h,gap)==(Q(1059,13468),Q(9,104),Q(-353,777),Q(354511,6976424))
        assert 0<av<kv
    else:
        assert (av,kv,h,gap)==(Q(537,5320),Q(9,112),Q(-179,285),Q(2449,144400))
        assert 0<av<2*kv and av*av<2*kv*kv
    # At x=y=h, same positive real phase and v=1/2, e=f=sqrt(1-h^2).
    realize={t:tq,v:Q(1,2),x:h,y:h,e:sqrt(1-h*h),eb:sqrt(1-h*h),f:sqrt(1-h*h),fb:sqrt(1-h*h)}
    assert simplify(V.subs(realize)-P)==0
    print('t=',tq,'gamma=',factor(gamma.subs(t,tq)),'alpha_beta=',factor(qalpha.subs(t,tq)))
    print(' a=',av,'k=',kv,'x=y=',h,'C0_reduced=',Cv)
    print(' proposed physical min reduced=',P,'spectral at v=1/2=',S,'gap=',gap)
    # Exact all-spectrum benchmark is deliberately not asserted.

# Completely separate construction from the source's Wick-word degrees (3.20)-(3.27).
# No Lindblad formula is assumed in building this 16-dimensional superoperator.
from itertools import product

def source_generator(tq):
    aq=1/(1+tq**3); bq=1-aq
    locals_=[]
    for J in (T*Jw,T*Jc):
        locals_.append([(eye(4),0),(J,1),(J.T,1),(J*J.T-aq*eye(4),2)])
    basis=[(U0*U1,n0+n1) for (U0,n0),(U1,n1) in product(*locals_)]
    mat=Matrix.hstack(*(Z.reshape(16,1) for Z,n in basis))
    gen=mat*diag(*(n for Z,n in basis))*mat.inv()
    def source_L(X):
        return (gen*X.reshape(16,1)).reshape(4,4)
    def jumps_L(X,jumps):
        ret=Matrix.zeros(4)
        for K in jumps:
            Pe=K*K.T;Po=K.T*K
            ret+=bq*(Pe*X+X*Pe-2*K*X*K.T)+aq*(Po*X+X*Po-2*K.T*X*K)
        return ret
    for Z,n in basis:
        assert source_L(Z)==n*Z
        assert (jumps_L(Z,(Jw,Jc))-n*Z).applyfunc(simplify)==Matrix.zeros(4)
    print('t=',tq,'all 16 Wick words: source L = signed jumps (Jw,Jc): PASS')
    return source_L

for tq in (Q(4,3),Q(3,2)):
    L=source_generator(tq)
    av,kv,Cv=[factor(z.subs(t,tq)) for z in (a,k,C0)]
    h=-av/(2*kv); d=sqrt(1-h*h)
    vals={v:Q(1,2),x:h,y:h,e:d,eb:d,f:d,fb:d,c:sqrt(Q(1,2)),s:sqrt(Q(1,2))}
    Aq=Ar.subs(vals); Bq=Br.subs(vals)
    Gibbs_sixth=diag(1,sqrt(tq),sqrt(tq),tq)  # scalar cancels
    H=Gibbs_sixth.inv()
    direct_E=Q(1,16)*trace(Bq*Gibbs_sixth*L(H*Aq*H)*Gibbs_sixth)
    predicted_E=(V+qalpha*sum(occ)).subs(vals|{t:tq})
    assert simplify(direct_E-predicted_E)==0
    print('t=',tq,'source (2.4) directly at parent minimizer: E=',factor(direct_E),'PASS')

# Universal square identity, without division by any physical coordinate.
cm,sm,cd,sd,aa,kk,ww=symbols('cm sm cd sd aa kk ww',real=True)
left=2*aa*cm*cd-2*aa*ww*sm*sd-2*kk*(1-ww*ww)*sm*sm
right=-2*kk-aa*aa/(2*kk)+2*kk*(cm+aa*cd/(2*kk))**2+2*kk*(ww*sm-aa*sd/(2*kk))**2
assert factor(expand(right-left).subs(cm*cm,1-sm*sm).subs(cd*cd,1-sd*sd))==0
print('ALL-v two-square identity under circle relations: PASS')

# Exact auxiliary parity-block characteristic polynomials.
zz,CC,uu=symbols('zz CC uu',real=True)
lam=kk*(1-ww*ww)
C=CC-lam
Z=diag(1,-1); X=Matrix([[0,1],[1,0]])
Hv=C*eye(4)+aa*(1+ww)*kron(Z,eye(2))+aa*(1-ww)*kron(eye(2),Z)+lam*kron(Z,Z)-lam*kron(X,X)
polye=(zz-CC)**2-4*aa*aa-lam*lam
polyo=(zz-CC+2*lam)**2-4*aa*aa*ww*ww-lam*lam
cp=Hv.charpoly(zz)
assert factor(cp.as_expr().subs(cp.gen,zz)-polye*polyo)==0
assert factor(expand(kk*kk*(1+uu)**2-(4*aa*aa*uu+kk*kk*(1-uu)**2))-4*uu*(kk*kk-aa*aa))==0
bell=Matrix([0,1,1,0])
assert (Hv.subs(ww,0)*bell-(CC-3*kk)*bell)==Matrix.zeros(4,1)
print('ALL-v auxiliary parity-block eigenvalues and Bell attainment: PASS')
print('PASS: independent all-v CAR, source Dirichlet normalization, square identity, and auxiliary spectral certificate')
