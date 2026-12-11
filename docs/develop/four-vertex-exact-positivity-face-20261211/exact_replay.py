#!/usr/bin/env python3
"""Portable exact premises from the audited authored replay. No file I/O.
Run: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B exact_replay.py
Needs SymPy; heat roots and continuum/private-seed proofs are separate.
"""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS',
            'NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):
    os.environ[key]='1'
import json
import sympy as sp
PIN='013b719c03379627d4afb6152c666f40ed6ed67f'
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

# Explicitly compare the printed leading formulas, not only their jet equations.
assert sp.simplify(w-sp.Matrix([
 12582912*C/sp.Integer(2093347843)+Q(224231427,669871309760000),
 Q(119399219197,2009613929280000)-272629760*C/sp.Integer(2093347843),
 -12582912*C/sp.Integer(2093347843)-Q(224231427,669871309760000),
 6329395200*C/sp.Integer(2093347843)-Q(84609066084987,54875857695539200)])) == sp.zeros(4,1)
assert sp.simplify(VALUE-104857600*C/sp.Integer(2093347843)-Q(2009552547934699,2009613929280000))==0
print(json.dumps(exact,indent=2))
