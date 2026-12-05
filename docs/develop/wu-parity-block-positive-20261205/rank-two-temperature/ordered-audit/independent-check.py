"""Independent ordered crossed-rank-two audit. No supplied replay imports.

Run: python3 independent-check.py
Exact identities establish algebra; the finite numerical checks are diagnostics.
"""
import hashlib
import json
import subprocess
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as sy

HERE = Path(__file__).resolve().parent
PIN = '45d1468f4aeb1ae131b21011f2fe0ca6d4030d6b'
REPO = Path('/Users/macstudio/omega/trureturing-source-theories')
SOURCE = 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_IV.md'


def zero(expr):
    assert sy.factor(expr) == 0, sy.factor(expr)


# The complementary-pure polynomial and its midpoint value.
d0, d1, U, z, h, BB = sy.symbols('d0 d1 U z h BB', real=True)
q = lambda z: d1 + (d0-d1)*z - U*z*(1-z)
Q = d0*d1 + ((d0-d1)**2-U*(d0+d1))*h + U**2*h**2
zero(q(z)*q(1-z)-Q.subs(h,z*(1-z)))
zero(Q.subs(h,sy.Rational(1,4))-q(sy.Rational(1,2))**2)
affine = sy.expand(Q-(U*h-BB)**2)
assert sy.degree(affine,h) <= 1
print('EXACT: complementary product, midpoint, affine shortfall proof: PASS')

# Coefficient/entropy identities, with no integral-p specialization.
X, TT, P, beta, ell, alpha = sy.symbols('X T P beta ell alpha', positive=True)
gam = P/(2*(1+X))
uu = gam*TT
astar = P*(X+1-TT)/(2*(X-1)*beta)
entropy = ell+beta/(X+1)       # ell = log(1+exp(-beta))
C = ell+beta/2               # log(2 cosh(beta/2))
mid = P/4-uu/4-alpha*C
zero(uu/4-mid-(astar*entropy-(astar-alpha)*C))
zero(P/4-uu/2-astar*beta*(X-1)/(2*(X+1)))
D1 = gam-astar*ell
D0 = gam*X-astar*(ell+beta)
zero((D0-D1)/gam-((X+1)*TT-4*X)/(X-1))
zero(astar*entropy/gam-((X+1-TT)/(X-1)+astar*ell/gam))
print('EXACT: sharp Gibbs entropy shortfall and diagonal identities: PASS')

y, u = sy.symbols('y u', positive=True)
zz = (y-1)/(y+1)
phi = (1-u)*(1-u+2*y*zz)-(zz+u)**2
zero(sy.diff(phi,u)+2*(1+zz+y*zz))
ustar = (1+y**-2)/4
factored = (y-1)*(3*y+1)*(y*y+1)/(2*y*(y+1)**2)
zero(phi.subs(u,ustar)-factored)
zero((((X+1)*TT-4*X)/(X-1)).subs({X:y*y,TT:2*y})-2*y*zz)
zero(((X+1-TT)/(X-1)).subs({X:y*y,TT:2*y})-zz)
print('EXACT: monotone-u comparison and nonnegative factored remainder: PASS')

# Direct signed 4x4 CAR endpoint traces. The phase xi is arbitrary unit
# modulus; a left diagonal phase multiplies the lowering operator by a
# scalar phase, which cancels in both directed traces. This covers U(2).
c, s, xi, v, lam = sy.symbols('c s xi v lam', nonzero=True)
lr, lb, mr, mb = sy.symbols('lambda_r lambda_b mu_r mu_b')
mu = 1-lam
O = sy.Matrix([[c,s*xi],[-s/xi,c]])
Od = sy.Matrix([[c,-s*xi],[s/xi,c]])
W = sy.kronecker_product(sy.eye(2),O)
Wd = sy.kronecker_product(sy.eye(2),Od)
e = sy.Matrix([[0,1],[0,0]])
Z = sy.diag(1,-1)
Jw = sy.kronecker_product(e,sy.eye(2))
Jc = sy.kronecker_product(Z,e)


def reduce_rot(a):
    poly = sy.Poly(sy.expand(a),c,s)
    out = 0
    for (i,j),co in poly.terms():
        assert i%2==0 and j%2==0
        out += co*(1-v)**(i//2)*v**(j//2)
    return sy.expand(out)


def reduce_powers(a):
    return sy.expand(sy.expand(a).subs({lr*lb:lam,mr*mb:mu}))


endpoint_seeds = [
    (sy.diag(lam,mu,0,0),sy.diag(lr,mr,0,0),sy.diag(lb,mb,0,0)),
    (sy.diag(0,0,mu,lam),sy.diag(0,0,mr,lr),sy.diag(0,0,mb,lb)),
    (sy.diag(lam,0,mu,0),sy.diag(lr,0,mr,0),sy.diag(lb,0,mb,0)),
    (sy.diag(0,mu,0,lam),sy.diag(0,mr,0,lr),sy.diag(0,mb,0,lb)),
]
A, B = lb*mr, lr*mb
hh = v*(1-v)
expected = [
    (1,lam*(1-v)+mu*v,0,0,hh+(1-v)**2*A+v*v*B,hh+(1-v)**2*B+v*v*A),
    (0,mu*(1-v)+lam*v,0,0,hh+(1-v)**2*B+v*v*A,hh+(1-v)**2*A+v*v*B),
    (lam,1-v,A,B,hh,hh),
    (mu,v,B,A,hh,hh),
]
endpoint_table = []
for name, (R,Ar,Ab), wanted in zip(['++','--','+-','-+'],endpoint_seeds,expected):
    R,Ar,Ab = (W*M*Wd for M in (R,Ar,Ab))
    occ = [reduce_rot(sy.trace(R*J*J.T)) for J in (Jw,Jc)]
    F = [reduce_powers(reduce_rot(sy.trace(Ab*J*Ar*J.T))) for J in (Jw,Jc)]
    G = [reduce_powers(reduce_rot(sy.trace(Ar*J*Ab*J.T))) for J in (Jw,Jc)]
    row = (occ[0],occ[1],F[0],G[0],F[1],G[1])
    for got,want in zip(row,wanted):
        zero(got-want)
    endpoint_table.append({'endpoint':name,'z_w,z_c,F_w,G_w,F_c,G_c':[str(sy.factor(t)) for t in row]})
print('EXACT: all six physical occupation/trace fields at all four endpoints: PASS')

# Literal parity-corner trace, including the relative minus sign in Jc.
a0,a1,a2,a3,b0,b1,b2,b3,k,kbar,l,lbar,K,Kbar,L,Lbar = sy.symbols(
    'a0 a1 a2 a3 b0 b1 b2 b3 k kbar l lbar K Kbar L Lbar')
Ar = sy.Matrix([[a0,0,0,k],[0,a1,l,0],[0,lbar,a2,0],[kbar,0,0,a3]])
Ab = sy.Matrix([[b0,0,0,K],[0,b1,L,0],[0,Lbar,b2,0],[Kbar,0,0,b3]])
zero(sy.trace(Ar*Jc*Ab*Jc)+kbar*L+Kbar*l)
zero(sy.trace(Ar*Jw*Ab*Jw.T)-(a0*b2+a1*b3))
zero(sy.trace(Ar*Jc*Ab*Jc.T)-(a0*b1+a2*b3))
print('EXACT: signed parity-corner phase coefficient: PASS')

# Independent Theorem 208.1 proof: divide bilinear interpolation by the
# common product square root; the two odds R,S vary independently.
Rr,Ss,g00,g01,g10,g11,LL = sy.symbols('R S g00 g01 g10 g11 L',positive=True)
po = Rr*Ss
qo = Rr/Ss
probs = [po*qo/((1+po)*(1+qo)),po/((1+po)*(1+qo)),
         qo/((1+po)*(1+qo)),1/((1+po)*(1+qo))]
den = sy.sqrt(po*qo)/((1+po)*(1+qo))
zero(sum(g*p for g,p in zip((g00,g01,g10,g11),probs))/den-
     (g00*Rr+g11/Rr+g01*Ss+g10/Ss))
print('EXACT: independent-odds four-gap reduction: PASS')

# Finite high-precision one-mode diagnostics, including beta=0 and
# exponents near both ends of (1,infinity). Not a substitute for proof.
mp.mp.dps = 80
M = mp.mpf


def coeff(p,bt):
    if not bt:
        return M('0.5')
    pp = p*p/(p-1)
    return pp*mp.sinh(bt/(2*p))*mp.sinh(bt*(p-1)/(2*p))/(bt*mp.sinh(bt/2))


def one_constants(p,bt,al):
    X = mp.exp(bt)
    P = p*p/(p-1)
    ga = P/(2*(1+X))
    U = ga*(mp.exp(bt/p)+mp.exp(bt*(p-1)/p))
    ell = mp.log1p(mp.exp(-bt))
    D1 = ga-al*ell
    D0 = ga*X-al*(ell+bt)
    S = ell+bt/(1+X)
    mid = P/4-U/4-al*(ell+bt/2)
    return U,D0,D1,S,mid


min_bound = mp.inf
max_entropy_error = M(0)
checks = 0
for pstr in ['1.001','1.1','1.5','2','3.1415926535897932384626','7','1000']:
    p=M(pstr)
    for btstr in ['0','0.00001','0.03','0.8','3','20','100']:
        bt=M(btstr)
        ast=coeff(p,bt)
        for fraction in [M(0),M('.25'),M(1)]:
            al=fraction*ast
            U,D0,D1,S,mid=one_constants(p,bt,al)
            B=max(M(0),U/4-mid)
            E=max(M(0),ast*S-(ast-al)*mp.log(2*mp.cosh(bt/2)))
            max_entropy_error=max(max_entropy_error,abs(B-E))
            assert abs(B-E)<M('1e-65')
            for z0 in [M(0),M('.01'),M('.2'),M('.5'),M('.8'),M('.99'),M(1)]:
                q1=D1+(D0-D1)*z0-U*z0*(1-z0)
                q2=D1+(D0-D1)*(1-z0)-U*z0*(1-z0)
                assert min(q1,q2)>-M('1e-65')
                short=U*z0*(1-z0)-mp.sqrt(max(M(0),q1*q2))
                assert short<=B+M('1e-65')
                checks+=1
        U,D0,D1,S,mid=one_constants(p,bt,ast)
        gap=mp.sqrt(D0*D1)-ast*S
        min_bound=min(min_bound,gap)
        assert gap>=-M('1e-65')
print('DIAGNOSTIC: complementary one-mode samples:',checks,'PASS')

# Direct floating-point rank-two states with genuinely complex frames,
# compared with exact endpoint interpolation plus the signed phase term.
rng=np.random.default_rng(20261205)
je=np.array(Jw).astype(complex)
jc=np.array(Jc).astype(complex)
parity=np.diag([1,-1,-1,1])


def unitary():
    raw=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
    q, rr=np.linalg.qr(raw)
    return q@np.diag(np.diag(rr)/abs(np.diag(rr)))


def entropy_num(eig):
    return -sum(t*np.log(t) for t in eig if t>0)


def delta(p,bw,bc,la,vecs):
    rr=1/p
    mu=1-la
    matrices=[sum(t**aa*np.outer(vec,np.conjugate(vec)) for t,vec in zip([la,mu],vecs))
              for aa in (1,rr,1-rr)]
    rho, ar, ab=matrices
    al=float(coeff(M(p),M(max(bw,bc))))
    energy=0
    zs=[]
    for bt,J in [(bw,je),(bc,jc)]:
        X=np.exp(bt)
        gam=p*p/(p-1)/(2*(1+X))
        zz=np.trace(rho@J@J.conj().T).real
        F=np.trace(ab@J@ar@J.conj().T).real
        G=np.trace(ar@J@ab@J.conj().T).real
        energy+=gam*(1+(X-1)*zz-np.exp((1-rr)*bt)*F-np.exp(rr*bt)*G)
        zs.append(zz)
    rel=-entropy_num([la,mu])+sum(np.logaddexp(0,-bt)+bt*zz for bt,zz in zip([bw,bc],zs))
    return energy-al*rel, matrices


max_phase_error=0.0
min_gap=1e100
min_four_gap_margin=1e100
for ii in range(144):
    p=float([1.03,1.5,2,np.pi,8,30][ii%6])
    bw=float(rng.uniform(0,4)); bc=bw+float(rng.uniform(0,4))
    if ii%12==0: bw=bc=0.0
    if ii%12==1: bw=0.0
    if ii%12==2: bc=bw
    la=float([0,1,.5][ii%3]) if ii<18 else float(rng.uniform())
    Ue,Uo,Oc=unitary(),unitary(),unitary()
    seed=[]
    for inds,block in [([0,3],Ue),([1,2],Uo)]:
        vec=np.zeros(4,complex); vec[inds]=block[:,0]; seed.append(vec)
    big=np.kron(np.eye(2),Oc)
    vecs=[big@vec for vec in seed]
    value, _ = delta(p,bw,bc,la,vecs)
    min_gap=min(min_gap,value)
    eps=[]
    for inds in [(0,1),(3,2),(0,2),(3,1)]:
        ev=[big[:,i] for i in inds]
        dv,_=delta(p,bw,bc,la,ev)
        eps.append(dv)
    xx=abs(Ue[0,0])**2; yy=abs(Uo[0,0])**2
    weights=[xx*yy,(1-xx)*(1-yy),xx*(1-yy),(1-xx)*yy]
    bilin=sum(q0*w0 for q0,w0 in zip(eps,weights))
    ar=sum(t**(1/p)*np.outer(a,np.conjugate(a)) for t,a in zip([la,1-la],seed))
    ab=sum(t**(1-1/p)*np.outer(a,np.conjugate(a)) for t,a in zip([la,1-la],seed))
    kap=np.trace(ar@jc@ab@jc)
    pull=big.conj().T@jc@big
    ca=pull[0,1]; cb=pull[1,0]
    gam=p*p/(p-1)/(2*(1+np.exp(bc)))
    UU=gam*(np.exp(bc/p)+np.exp((1-1/p)*bc))
    predicted=bilin-2*UU*np.real(ca*np.conjugate(cb)*kap)
    max_phase_error=max(max_phase_error,abs(value-predicted))
    assert abs(value-predicted)<2e-11
    v0=abs(Oc[0,1])**2
    spectral=la**(1/p)*(1-la)**(1-1/p)+la**(1-1/p)*(1-la)**(1/p)
    twoL=UU*v0*(1-v0)*spectral
    margin=np.sqrt(max(0,eps[0]*eps[1]))+np.sqrt(max(0,eps[2]*eps[3]))-twoL
    min_four_gap_margin=min(min_four_gap_margin,margin)
    assert min(eps)>-2e-11 and margin>-2e-11 and value>-2e-11
print('DIAGNOSTIC: 144 complex rank-two physical states, including lambda endpoints: PASS')

# Opposite-order sharpening: if alpha*C_c <= alpha_c*(beta_c/2)*tanh(beta_c/2),
# the cold shortfall vanishes, independently of the warm pure comparison.
opposite=[]
for bc0 in [M('.2'),M(1),M(3)]:
    p=M(3)
    threshold=coeff(p,bc0)*(bc0/2)*mp.tanh(bc0/2)/mp.log(2*mp.cosh(bc0/2))
    bw0=max(M(1),bc0)
    while coeff(p,bw0)>threshold:
        bw0*=2
    U,D0,D1,S,mid=one_constants(p,bc0,coeff(p,bw0))
    assert U/4-mid<=0
    opposite.append({'p':'3','beta_c':str(bc0),'beta_w':str(bw0),
                     'alpha_w':mp.nstr(coeff(p,bw0),20),'zero_shortfall_threshold':mp.nstr(threshold,20)})
print('DIAGNOSTIC: explicit opposite-order zero-shortfall region: PASS')

pin_bytes=subprocess.check_output(['git','show',f'{PIN}:{SOURCE}'],cwd=REPO)
assert (REPO/SOURCE).read_bytes()==pin_bytes
report={
    'pin':PIN,'canonical_source':str(REPO/SOURCE),
    'canonical_source_sha256':hashlib.sha256(pin_bytes).hexdigest(),
    'proof_sha256':hashlib.sha256((HERE.parent/'ordered-proof.txt').read_bytes()).hexdigest(),
    'official_source_excerpt_sha256':hashlib.sha256((HERE/'source-inputs.txt').read_bytes()).hexdigest(),
    'exact_checks':'complementary polynomial; midpoint; entropy shortfall; diagonal product bound; factored remainder; all four signed CAR endpoints; signed corner interference; independent odds reduction',
    'endpoint_trace_table':endpoint_table,
    'diagnostics':{
        'one_mode_shortfall_samples':checks,'complex_states':144,
        'maximum_phase_identity_error':max_phase_error,
        'minimum_sampled_physical_deficit':min_gap,
        'minimum_sampled_four_gap_margin':min_four_gap_margin,
        'maximum_entropy_identity_error_80dps':mp.nstr(max_entropy_error,10),
        'minimum_sampled_diagonal_bound_margin':mp.nstr(min_bound,10),
        'opposite_order_examples':opposite,
        'scope':'finite diagnostics supplement the analytic universal proof; not interval certificates',
    },
}
(HERE/'independent-check-output.json').write_text(json.dumps(report,indent=2)+'\n')
print('All exact assertions and diagnostics passed.')
