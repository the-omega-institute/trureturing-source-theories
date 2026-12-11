"""Exact finite replay for Theory XXII 1155; Python 3 + SymPy, assertions on.
Universal inequalities and limits are proved in the manuscript, not by samples.
"""
import json
import sympy as s
R=s.Rational
I=s.I
checks={}
def zero(x):
    if isinstance(x,s.MatrixBase):
        assert all(s.simplify(v)==0 for v in x),x
    else: assert s.simplify(x)==0,x

def ptr_e(x):
    return s.Matrix(2,2,lambda i,j:sum(x[2*i+k,2*j+k] for k in range(2)))

def log_matrix(x):
    out=s.zeros(x.rows)
    for lam,mult,vecs in x.eigenvects():
        assert lam>=0
        if lam==0: continue
        U=s.Matrix.hstack(*vecs)
        out+=s.log(lam)*U*(U.conjugate().T*U).inv()*U.conjugate().T
    return out.applyfunc(s.simplify)

def derivative(q,x):
    return s.Matrix(2,2,lambda i,j:x[i,j]*(1/q[i] if q[i]==q[j]
        else (s.log(q[i])-s.log(q[j]))/(q[i]-q[j])))

# Rational resolvent remainder, its repeated-node tangent, and log affine term.
x,a,b,t=s.symbols('x a b t',positive=True)
interp=((b-x)/(b-a)/(a+t)+(x-a)/(b-a)/(b+t))
zero(1/(x+t)-interp-(x-a)*(x-b)/((x+t)*(a+t)*(b+t)))
zero(1/(x+t)-(1/(a+t)-(x-a)/(a+t)**2)
     -(x-a)**2/((x+t)*(a+t)**2))
la,lb=s.symbols('la lb',real=True)
zero(((b-x)*la+(x-a)*lb)/(b-a)
     -(la+(x-a)*(la-lb)/(a-b)))
checks['resolvent_interpolation_tangent_and_affine_term']=True

# Rational positive square root with unequal Q, coherent reference, complex p.
S=s.Matrix([[3,0,0,1],[0,2,2,0],[0,2,5,0],[1,0,0,3]])
assert S.is_positive_definite
sigma=S*S/57; root=S/s.sqrt(57)
q=[R(6,19),R(13,19)];Q=s.diag(*q)
zero(ptr_e(sigma)-Q)
p=s.Matrix([[R(2,3),R(1,6)+I/10],[R(1,6)-I/10,R(1,3)]])
assert p.is_positive_definite
qi=s.diag(*[1/s.sqrt(v) for v in q]);C=qi*p*qi
P=[s.diag(1,0),s.diag(0,1)]
E=[s.kronecker_product(s.eye(2),v) for v in P]
assert sigma*E[0]!=E[0]*sigma
logs=log_matrix(sigma);lq=s.diag(*map(s.log,q))

def sectors(weights):
    charges=[]; hs=[]; betas=[]; states=[]; sources=[]
    for j,w in enumerate(weights):
        J=s.zeros(4,2);J[j,0]=1;J[j+2,1]=1
        Qj=ptr_e(E[j]*sigma*E[j])
        W=root*J*qi;Y=W*p*W.conjugate().T
        zero(Y-root*s.kronecker_product(C,P[j])*root)
        zero(W.conjugate().T*W-qi*Qj*qi)
        beta=s.simplify(s.trace(Y));betas.append(beta);states.append(Y)
        rho=s.kronecker_product(p,w*P[j]);sources.append(rho)
        if w:
            V=s.sqrt(w)*J;M=sigma/w
            zero(V.conjugate().T*V-w*s.eye(2))
            zero(V.conjugate().T*M*V-Qj)
            zero(root/s.sqrt(w)*V*qi-W)
            h=s.simplify(s.trace(p*(V-W).conjugate().T*(V-W)))
            delta=s.trace(p*(w*lq+derivative(q,Qj-w*Q)))-s.trace(rho*logs)+w*s.log(w)
        else:
            h=beta;delta=s.trace(p*derivative(q,Qj))
        hs.append(s.simplify(h));charges.append(s.expand_log(s.simplify(delta),force=True))
    zero(sum(betas)-1)
    zero(sum(states,s.zeros(4))-root*s.kronecker_product(C,s.eye(2))*root)
    tau=s.diag(*weights)
    loss=s.trace(p*lq)-s.trace(s.kronecker_product(p,tau)*logs)
    loss+=sum(w*s.log(w) for w in weights if w)
    zero(s.expand_log(sum(charges)-loss,force=True))
    return charges,hs,betas
mixed=sectors([R(3,4),R(1,4)])
pure=sectors([s.Integer(1),s.Integer(0)])
checks['coherent_kraus_split_both_moments_actual_return_and_loss_sum']=True
checks['complex_noncommuting_source_and_unsupported_sector']=True

# A second rational coherent reference has sector moments NOT commuting with Q.
T2=s.Matrix([[3,1,1,0],[1,3,0,-1],[1,0,4,1],[0,-1,1,4]])
assert T2.is_positive_definite
sig2=T2*T2/58; qs=[R(11,29),R(18,29)];Q2=s.diag(*qs)
zero(ptr_e(sig2)-Q2)
J2=s.Matrix([[0,0],[1,0],[0,0],[0,1]])
qb=ptr_e(E[1]*sig2*E[1]);assert qb*Q2!=Q2*qb
qi2=s.diag(*[1/s.sqrt(z) for z in qs]);w2=T2/s.sqrt(58)*J2*qi2
zero(w2*p*w2.conjugate().T-T2/s.sqrt(58)*s.kronecker_product(qi2*p*qi2,P[1])*T2/s.sqrt(58))
db2=s.trace(p*derivative(qs,qb));bb2=s.simplify(s.trace(p*w2.conjugate().T*w2))
checks['noncommuting_sector_first_moment_actual_kraus_identity']=True

# Certify log-linear inequalities at these examples with rational log enclosures.
def log_bounds(v,N=100):
    v=R(v);k=0
    while v>2: v/=2;k+=1
    while v<1: v*=2;k-=1
    def unit(z):
        u=(z-1)/(z+1)
        lo=2*sum(u**(2*j+1)/R(2*j+1) for j in range(N))
        tail=2*u**(2*N+1)/((2*N+1)*(1-u*u))
        return lo,lo+tail
    lo,hi=unit(v);l2,u2=unit(R(2))
    return (lo+k*l2,hi+k*u2) if k>=0 else (lo+k*u2,hi+k*l2)

def lower(expr):
    expr=s.expand(expr);out=expr
    for l in expr.atoms(s.log):
        assert l.args[0].is_Rational
        c=s.expand(expr).coeff(l);assert c.is_Rational
        lo,hi=log_bounds(l.args[0]);out=out.subs(l,lo if c>=0 else hi)
    assert not out.has(s.log)
    return s.simplify(out)

def nonnegative(expr):
    val=lower(s.expand_log(s.expand(expr),force=True))
    assert val.is_nonnegative is True, str(val)
for charges,hs,betas in [mixed,pure]:
    for d,h in zip(charges,hs):
        nonnegative(d);nonnegative(2*d-h)
nonnegative(db2);nonnegative(2*db2-bb2)
nonnegative(R(3,2)*pure[0][0]-pure[1][0])
nonnegative(2*pure[0][1]-pure[2][1])
checks['rational_log_enclosures_charge_and_amplitude_inequalities']=True

# Singular physical endpoint: finite source support and a nonzero zero atom.
T=s.Matrix([[3,0,0,0],[0,1,1,0],[0,1,1,0],[0,0,0,2]])
ss=T*T/17;pp=s.diag(1,0);J=s.Matrix([[1,0],[0,0],[0,1],[0,0]])
k=s.Matrix([0,1,-1,0])/s.sqrt(2);Z=k*k.T;A0=J.T*Z*J
zero(ss*Z);assert A0!=s.zeros(2)
zero(s.trace(pp*A0))
qq=[R(11,17),R(6,17)];qmat=s.diag(*qq)
QG=ptr_e(E[0]*ss*E[0]);QB=ptr_e(E[1]*ss*E[1])
lg=log_matrix(ss)
dG=s.trace(pp*(s.diag(*map(s.log,qq))+derivative(qq,QG-qmat)))-lg[0,0]
dB=s.trace(pp*derivative(qq,QB))
zero(s.expand_log(dG+dB-(s.log(qq[0])-s.log(R(9,17))),force=True))
# The divergent coefficient is exactly Tr(p A0); all remaining terms finite.
z=s.symbols('z',positive=True)
endpoint=sum(pp[j,i]*A0[i,j]*(((qq[j]-z)*s.log(qq[i])+(z-qq[i])*s.log(qq[j]))/(qq[j]-qq[i])
    if qq[i]!=qq[j] else s.log(qq[i])+(z-qq[i])/qq[i])-pp[j,i]*A0[i,j]*s.log(z)
    for i in range(2) for j in range(2))
zero(endpoint)
checks['singular_log_endpoint_nonzero_zero_atom_annihilates_source']=True

# Exact pure/near-pure coefficient algebra and charge threshold.
eps,d,c=s.symbols('eps d c',nonnegative=True)
cL=(3-eps)/(2-eps)
zero(4*cL-6-2*eps/(2-eps))
zero(4*eps+4*s.sqrt(2*eps*d)-2*d-(8*eps-2*(s.sqrt(d)-s.sqrt(2*eps))**2))
th=(3-2*s.sqrt(2))/2
zero(4*th+4*s.sqrt(2*th)-2)
zero((4-4*c)*d+4*eps+4*s.sqrt(2*eps*d)
    -((6-4*c)*d+4*eps+4*s.sqrt(2*eps*d)-2*d))
checks['near_pure_and_strict_charge_threshold_algebra']=True

# Unnormalized pure-state norm, complex overlap and tensor products.
u=s.Matrix([R(1,2),I/3]);v=s.Matrix([R(1,3)+I/4,R(1,5)])
m=(u.conjugate().T*u)[0];nu=(v.conjugate().T*v)[0]
z=(u.conjugate().T*v)[0];h=s.simplify(m+nu-2*s.re(z))
for n in range(1,5):
    A=u;B=v
    for j in range(n-1): A=s.kronecker_product(A,u);B=s.kronecker_product(B,v)
    zero((A.conjugate().T*B)[0]-z**n)
    X=A*A.conjugate().T-B*B.conjugate().T
    rad=(m**n+nu**n)**2-4*s.expand_complex(z*s.conjugate(z))**n
    zero(2*s.trace(X*X)-s.trace(X)**2-rad)
    assert s.simplify(rad).is_nonnegative is True
zero((m+nu)**2-4*s.re(z)**2-(2*(m+nu)*h-h*h))
checks['unnormalized_complex_overlap_and_tensor_helstrom_discriminant']=4

# Reducing family: actual projection, exact risk and zero-g asymptotics.
beta=s.symbols('beta',positive=True)
rho=s.kronecker_product(p,P[0]);ret=(1-beta)*rho+beta*s.kronecker_product(p,P[1])
for n in range(1,5):
    A=rho;B=ret;effect=E[0]
    for j in range(n-1):
        A=s.kronecker_product(A,rho);B=s.kronecker_product(B,ret);effect=s.kronecker_product(effect,E[0])
    zero(s.trace(effect*A)-1)
    zero(s.trace(effect*B)-(1-beta)**n)
    zero((1-s.trace(effect*A)+s.trace(effect*B))/2-(1-beta)**n/2)
# delta_G=-log(1-beta)-beta, delta_B=beta; the first is quadratic.
zero(s.limit((-s.log(1-beta)-beta)/beta**2,beta,0)-R(1,2))
N=s.symbols('N',integer=True,positive=True);b0=s.symbols('b0',positive=True)
zero(s.limit((1-b0/N)**N,N,s.oo)-s.exp(-b0))
checks['actual_reducing_projection_risk_and_rare_flag_limit']=4
print(json.dumps({'status':'PASS','exact_checks':checks,'method':'symbolic identities, rational log enclosures; no floating-point acceptance'},indent=2,sort_keys=True))
