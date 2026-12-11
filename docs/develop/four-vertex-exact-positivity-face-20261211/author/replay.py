#!/usr/bin/env python3
"""Single-process replay: exact rational branch checks, then heat diagnostics.

Run: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B replay.py
No solver, network, repository mutation, or generated cache is used.
The finite-time contact roots are numerical diagnostics; the proof uses IFT.
"""
import os
for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
            'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[key] = '1'
import hashlib
import json
from pathlib import Path
import sympy as sp
import mpmath as mp

OUT = Path(__file__).resolve().parent
THEORY = Path('/Users/macstudio/omega/trureturing-source-theories')
RESEARCH = Path('/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d')
PIN = '013b719c03379627d4afb6152c666f40ed6ed67f'
Q = sp.Rational
C = sp.symbols('c', real=True)
EPS = Q(1,10000)
CLO, CHI, CTEST = Q(1,20000), Q(1,10000), Q(1,5000)
L = sp.Matrix([[24,-Q(17,2),-7,-Q(17,2)],
 [-Q(17,2),Q(25087,1024),-Q(8191,1024),-8],
 [-7,-Q(8191,1024),23,-Q(8193,1024)],
 [-Q(17,2),-8,-Q(8193,1024),Q(25089,1024)]])
E = sp.eye(4)
ONE = sp.ones(4,1)
X = sp.Matrix([[-3,0,1,2]])  # sqrt(14) times the actual target.
u = sp.Matrix([0,1,-2,1])/sp.sqrt(6)
U = sp.eye(4)-2*u*u.T
P = sp.eye(4)-ONE*ONE.T/4
zeta = sp.Matrix([3,-1,-1,-1])/sp.sqrt(12)
h = sp.Matrix([0,-1,0,1])/sp.sqrt(2)
B = sp.Matrix.hstack(zeta,u,h)
J = sp.Matrix([[32,-sp.sqrt(2),0],[-sp.sqrt(2),Q(63,2),sp.sqrt(3)/1024],
               [0,sp.sqrt(3)/1024,Q(65,2)]])
assert sp.simplify(B*J*B.T-L) == sp.zeros(4)
assert L*ONE == sp.zeros(4,1)
assert all(L[i,j]<0 for i in range(4) for j in range(4) if i!=j)
assert U*ONE==ONE and U*E[:,0]==E[:,0] and X*U==X
assert 0 < sp.sqrt(3)/1024 < Q(1,256)
assert all(J[:k,:k].det()>0 for k in (1,2,3))

# Native seven-variable jet map, retaining the raw stationary heat term.
F = sp.zeros(6,7)
for j in range(6):
    F[j,:4] = ((-L)**j*E[:,0]/sp.factorial(j)).T
    if j<3:
        F[j,4+j]=1
X7 = X.row_join(sp.zeros(1,3))
D = sp.Matrix.hstack(E[:,0]-E[:,3],E[:,2]-E[:,3])
M = (F[:4,:4]*D).row_join(sp.Matrix([1,0,0,0])).row_join(sp.Matrix([0,0,1,0]))
assert M.det() == -Q(2093347843,131072)
MI = M.inv()
base = F[:4,:4]*(E[:,3]-E[:,1])+sp.Matrix([0,EPS,0,0])
w0 = -MI*base
w = sp.simplify(MI*(sp.Matrix([0,0,0,64*C])-base))
p = E[:,3]+D*w[:2,0]
d = p-E[:,1]
coef = sp.Matrix.vstack(d,sp.Matrix([w[2],EPS,w[3]]))
assert sp.simplify(F[:4,:]*coef)==sp.Matrix([0,0,0,64*C])
VALUE = sp.factor((X*d)[0]/2)

# Exact exposed face normal. Tangent target coefficients are (0,a1,0,a3).
ALPHA = (X*D).row_join(sp.zeros(1,2))*MI
assert ALPHA[0]==0 and ALPHA[2]==0
A1,A3 = ALPHA[1],ALPHA[3]
assert A1 == -Q(12346654699,100480696464)
assert A3 == Q(3276800,2093347843)
assert A1<0 and A3>0
normal = sp.simplify(X7-A1*F[1,:]-A3*F[3,:])
R0,R1 = normal[0],normal[1]
assert R0==normal[2]==normal[3] and R0>R1
assert R0>0 and -R1>0 and R0-EPS*A1>0
assert normal[4]==normal[6]==0 and normal[5]==-A1
assert sp.simplify(VALUE-(R0-R1-EPS*A1+64*C*A3)/2)==0

# Exact feasibility throughout the entire interval: all tests are affine in c.
for cv in (CLO,CHI,CTEST):
    pp=p.subs(C,cv)
    ww=w.subs(C,cv)
    assert pp[1]==0 and all(pp[j]>0 for j in (0,2,3)) and sum(pp)==1
    assert abs(ww[2])<Q(1,20) and abs(ww[3])<Q(1,10)
    # Native lift: offset midpoint and opposite half quadratic differences.
    for sg in (-1,1):
        assert 0<Q(1,40)+sg*ww[2]/2<Q(1,20)
        assert abs(sg*ww[3]/2)<Q(1,20)

# Exact upper duals for all three competing ordered label components.
a1,a3=sp.symbols('a1 a3')
components=[]
for i,j in ((0,0),(0,1),(1,0),(1,1)):
    qi=sp.diag(U if i else E,sp.eye(3))
    qj=sp.diag(U if j else E,sp.eye(3))
    fi,fj=F*qi,F*qj
    if i==0:
        aa,bb=A1,A3
    else:
        ri=X7-a1*fi[1,:]-a3*fi[3,:]
        rj=-X7+a1*fj[1,:]+a3*fj[3,:]
        equations=([ri[2]-ri[3],rj[0]-rj[1]] if j==0 else
                   [ri[0]-ri[3],rj[1]-rj[2]])
        sol=sp.solve(equations,(a1,a3))
        aa,bb=sol[a1],sol[a3]
    ri=sp.simplify(X7-aa*fi[1,:]-bb*fi[3,:])
    rj=sp.simplify(-X7+aa*fj[1,:]+bb*fj[3,:])
    assert ri[4]==ri[6]==rj[4]==rj[6]==0
    hi=max(ri[:4])+EPS*max(Q(0),ri[5])
    hj=max(rj[:4])+EPS*max(Q(0),rj[5])
    assert hi>0 and hj>0  # mass H, independent of m0 in [0,H].
    bound=sp.factor((hi+hj+64*C*abs(bb))/2)
    gaps=[sp.factor((VALUE-bound).subs(C,cv)) for cv in (CLO,CHI)]
    assert all(g>0 for g in gaps) if (i,j)!=(0,0) else all(g==0 for g in gaps)
    components.append({'labels':('+' if not i else '-')+('+' if not j else '-'),
        'a1':str(aa),'a3':str(bb),'upper_half_gap_times_sqrt14':str(bound),
        'gap_at_window_endpoints_times_sqrt14':list(map(str,gaps))})

GAP = Q(296936092763047939,1402271603529017264960000)
assert min(Q(g) for row in components[1:]
           for g in row['gap_at_window_endpoints_times_sqrt14']) == GAP

# Check the native finite-time dual gradient identities symbolically, before
# substituting any approximate heat roots or weights.
rt,st,mu=sp.symbols('r_T s_T mu_1')
mass=sp.Matrix([[1,1,1,1,0,0,0]])
slope_hi=sp.Matrix([[-EPS,-EPS,-EPS,-EPS,0,1,0]])
slope_lo=sp.Matrix([[0,0,0,0,0,-1,0]])
pos=[-sp.eye(7)[k,:] for k in range(4)]
high=(rt-EPS*mu)*mass-mu*slope_hi+(rt-st)*pos[1]
low=-st*mass-mu*slope_lo+(rt-st)*sum((pos[k] for k in (0,2,3)),sp.zeros(1,7))
assert sp.simplify(high-sp.Matrix([[rt,st,rt,rt,0,-mu,0]]))==sp.zeros(1,7)
assert sp.simplify(high+low)==sp.zeros(1,7)

# Demonstrate noncoverage by the old strict reserve, at m0=1/2.
y0,y1,y2,y3,q2=sp.symbols('y0 y1 y2 y3 q2')
y=sp.Matrix([y0,y1,y2,y3])
jet=F[:4,:4]*y+sp.Matrix([0,0,q2,0])
sol=sp.solve(list(jet-sp.Matrix([-Q(7,40),-EPS,0,0]))+[sum(y)],
             (y0,y1,y2,y3,q2))
ybase=y.subs(sol)+ONE/8
jbase=max(sum(max(Q(0),v) for v in ybase),sum(max(Q(0),-v) for v in ybase))
assert jbase>1

exact={'pin':PIN,'graph':{'M':'256','gamma':'1','q':'sqrt(3)/1024','L':str(L)},
 'window':{'H':'1','m0':'any fixed value in [0,1]','eps0':'1/20',
           'eps1':str(EPS),'rho':'1/20','c_lo':str(CLO),'c_hi':str(CHI)},
 'tangent_determinant':str(M.det()),'leading_parameters_p0_p2_D0_D2':list(map(str,w)),
 'leading_risk_times_sqrt14':str(VALUE),'a1':str(A1),'a3':str(A3),
 'spatial_residual':list(map(str,normal[:4])),
 'minimum_competitor_gap_times_sqrt14':str(GAP),
 'native_dual_gradient_identities':'symbolically exact',
 'components':components,'old_reserve_J_at_c0_m0_half':str(jbase),
 'cap_three_gap_constant_times_sqrt14':str(32*A3*(CTEST-CHI)),
 'status':'all rational assertions passed'}

# Analytic heat power series for the four face features; mp.expm independently
# checks the raw heat values and moment identities at the final contact ages.
mp.mp.dps=100
N=64

def mm(v):
    return mp.mpf(str(v.p))/int(v.q)

def mp_mat(a):
    return mp.matrix([[mm(a[i,j]) for j in range(a.cols)] for i in range(a.rows)])

mpL=mp_mat(L); mpD=mp_mat(D); mpMI=mp_mat(MI); mpw0=mp_mat(w0)
mpalpha=mp_mat(ALPHA)
raw=[]
row=E[:,0].T
for k in range(N+1):
    if k:
        row=row*(-L)/k
    raw.append(row)
face=[]; affine=[]
for k,row in enumerate(raw):
    ar=(row*D).row_join(sp.Matrix([[int(k==0),int(k==2)]]))
    face.append(ar*MI)
    affine.append((row*(E[:,3]-E[:,1]))[0]+int(k==1)*EPS+(ar*w0)[0])
assert all(affine[j]==0 for j in range(4))
assert all(face[k][j]==int(k==j) for k in range(4) for j in range(4))


def diagnostic(Tq,cq):
    T,c=mm(Tq),mm(cq); delta=c*T**3
    aa=[mm(affine[k])*T**k/(2*delta) for k in range(N+1)]
    hh=[[mm(face[k][j])*T**(k-j) for k in range(N+1)] for j in range(4)]
    def poly(v,s,der=0):
        return mp.fsum(v[k]*mp.factorial(k)/mp.factorial(k-der)*s**(k-der)
                       for k in range(der,len(v)))
    def fit(s1,s2):
        nodes=[mp.mpf(0),s1,s2,mp.mpf(1)]
        mat=mp.matrix([[poly(hh[j],s) for j in range(4)] for s in nodes])
        rhs=mp.matrix([(-1)**(3-i)-poly(aa,s) for i,s in enumerate(nodes)])
        return mp.lu_solve(mat,rhs),mat,nodes
    def stationary(s1,s2):
        q,_,_=fit(s1,s2)
        return tuple(poly(aa,s,1)+mp.fsum(q[j]*poly(hh[j],s,1) for j in range(4))
                     for s in (s1,s2))
    s1,s2=mp.findroot(stationary,(mp.mpf(1)/4,mp.mpf(3)/4),tol=mp.mpf('1e-85'))
    q,mat,nodes=fit(s1,s2)
    ww=mpw0+2*c*mpMI*mp.matrix([T**(3-j)*q[j] for j in range(4)])
    pp=mp.matrix([0,0,0,1])+mpD*ww[:2,0]
    dd=pp-mp.matrix([0,1,0,0])
    weights=mp.lu_solve(mat.T,mp.matrix([mpalpha[j]*T**(-j) for j in range(4)]))
    assert all(weights[i]*(-1)**(3-i)>0 for i in range(4))
    ages=[T*s for s in nodes]
    heats=[mp.expm(-t*mpL)[:,0] for t in ages]
    residual=mp.matrix([-3,0,1,2])-sum((v*k for v,k in zip(weights,heats)),mp.zeros(4,1))
    mu=[mp.fsum(weights[i]*ages[i]**j for i in range(4)) for j in range(3)]
    assert abs(mu[0])<mp.mpf('1e-55') and abs(mu[2])<mp.mpf('1e-75') and mu[1]<0
    assert max(abs(residual[j]-residual[0]) for j in (2,3))<mp.mpf('1e-55')
    assert residual[0]>0 and residual[1]<0 and residual[0]>residual[1]
    assert min(pp[j] for j in (0,2,3))>0 and abs(pp[1])<mp.mpf('1e-80')
    assert abs(ww[2])<mp.mpf(1)/20 and abs(ww[3])<mp.mpf(1)/10
    primal=(-3*dd[0]+dd[2]+2*dd[3])/2
    dual=delta*mp.fsum(abs(v) for v in weights)+(residual[0]-residual[1]-mm(EPS)*mu[1])/2
    assert abs(primal-dual)<mp.mpf('1e-55')
    raw_contact=[]
    for i,t in enumerate(ages):
        g=(heats[i].T*dd)[0]+ww[2]+mm(EPS)*t+ww[3]*t*t
        raw_contact.append(abs(g/(2*delta)-(-1)**(3-i)))
    assert max(raw_contact)<mp.mpf('1e-55')
    rco=[aa[k]+mp.fsum(q[j]*hh[j][k] for j in range(4)) for k in range(N+1)]
    third_lower=6*rco[3]-mp.fsum(abs(rco[k])*k*(k-1)*(k-2) for k in range(4,N+1))
    # Uniform derivative-series remainder, C=50 > ||L||_infinity and ||dd||_1<=2.
    tail=mp.mpf(2)*50**3/c*(50*T)**(N-2)/mp.factorial(N-2)
    assert third_lower-tail>0
    # All final results are diagnostics: root localization is not interval arithmetic.
    return {'T':str(Tq),'c':str(cq),'normalized_ages':[mp.nstr(t,45) for t in nodes],
      'parameters_p0_p2_D0_D2':[mp.nstr(v,45) for v in ww],
      'signed_weights_times_T3':[mp.nstr(v*T**3,45) for v in weights],
      'slope_moment':mp.nstr(mu[1],45),'risk':mp.nstr(primal/mp.sqrt(14),45),
      'primal_dual_difference':mp.nstr(abs(primal-dual),8),
      'max_raw_expm_contact_defect':mp.nstr(max(raw_contact),8),
      'third_derivative_series_lower_diagnostic':mp.nstr(third_lower,20),
      'derivative_series_tail_bound':mp.nstr(tail,8)}

checks=[diagnostic(Q(1,2**power),cv) for power in (24,32,48) for cv in (CLO,CHI)]

source_paths=[
 THEORY/'docs/develop/theory/ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION.md',
 THEORY/'docs/develop/theory/ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION_CONTINUATION_I.md',
 THEORY/'docs/develop/four-vertex-mass-coupled-causal-20261202/proof.txt',
 THEORY/'docs/develop/four-vertex-mass-coupled-causal-audit-20261202/audit.txt',
 THEORY/'docs/develop/four-vertex-mass-coupled-causal-20261202/replay.py',
 THEORY/'docs/develop/robin-cubic-saturation-threshold-20261204/proof.txt',
 RESEARCH/'crossdomain-dec06-round7/port/proof.txt',
 RESEARCH/'four-vertex-positive-state-critical-risk/finite-horizon-mass-dual.txt',
 RESEARCH/'four-vertex-exact-drift-optimal-design/proof.txt']
provenance={'theory_commit':PIN,'checkout_read_only':str(THEORY),
 'sources':[{'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in source_paths],
 'scope':'ordinary proof with exact rational premise verification; numerical finite-time heat replay; no Lean or independent audit claimed'}
(OUT/'sources.json').write_text(json.dumps(provenance,indent=2)+'\n')
(OUT/'verification.json').write_text(json.dumps({'exact':exact,'heat_diagnostics':checks},indent=2)+'\n')
print(json.dumps({'exact_status':exact['status'],'heat_runs':len(checks),
 'minimum_competitor_gap_times_sqrt14':min(float(sp.Rational(g)) for v in components[1:] for g in v['gap_at_window_endpoints_times_sqrt14']),
 'runs':checks},indent=2))
