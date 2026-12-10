#!/usr/bin/env python3
"""Exact replay for the proposed section 488, Python 3 + SymPy.

Run python3 -B check_exact.py. No input files, optimizer, network, Git,
compiler, floating-point comparisons, or file writes. Assertions required.
The universal analytic arguments are in append.txt, not inferred from samples.
"""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
import json
import sys
import sympy as S

assert not sys.flags.optimize
PIN = 'd00cec0879dbe482e6c63557eb7d136fc5bd4f9a'
I = range(4)
x = list(map(F, ['2', '1', '1/8', '1/16']))
cost = [[F(9, 4*(1+t**3))*(t*x[i]-x[j])**2*(t*x[i]+x[j])
         -f*x[i]**3 for i,j in product(I, repeat=2)]
        for t,f in [(2,F(765,1456)),(16,F(765,364))]]
offset = F(3161745,5963776)
assert sum(v**3 for v in x) == F(36873,4096)
alpha_log2=F(9,2)*F(15,8)*F(255,32)/(12*F(4095,128))
assert alpha_log2==F(255,1456)
assert [3*alpha_log2,12*alpha_log2]==[F(765,1456),F(765,364)]
entropy_log2=3*sum(v**3 for v in x)-sum(v**3*k for v,k in zip(x,[3,0,-9,-12]))
assert entropy_log2==F(12399,4096) and alpha_log2*entropy_log2==offset
expected_cost=[
 ['327/182','2565/364','2102523/186368','17209755/1490944',
  '-765/1456','327/1456','250155/186368','2102523/1490944',
  '1283427/745472','130275/745472','327/745472','2565/1490944',
  '11137635/5963776','1283427/5963776','-765/5963776','327/5963776'],
 ['-180/21931','899307/1491308','49938435/44914688','7007575347/6108397568',
  '-244773/1491308','-45/43862','99332019/763549696','49938435/359317504',
  '-765/186368','-1876221/763549696','-45/22457344','899307/6108397568',
  '6929667/6108397568','-765/1490944','-244773/6108397568','-45/179658752']]
assert cost==[list(map(F,row)) for row in expected_cost]
for a,t in enumerate((2,16)):
    for i,j in product(I,repeat=2):
        energy = F(9,4*(1+t**3))*(t**3*x[i]**3+x[j]**3
                    -t**2*x[i]**2*x[j]-t*x[i]*x[j]**2)
        assert energy-(F(765,1456),F(765,364))[a]*x[i]**3 == cost[a][4*i+j]

# Reconstruct all 38 coefficients of IX.484.3 independently.
s0 = F(37,1048576)
uw = [F(0),-F(475187,524288),F(-1)]
uc = [[F(1),-F(4865,1048576),-F(11325,1048576)],
      [F(1),-F(1309,262144),F(1629,1048576)],
      [F(1),-F(229,65536),F(113015,524288)]]
y = [F(v,10**18) for v in [0,0,-278489186849631,182659093186266,
     -3455428172957467,-1154824291036293,-649353763855720,
     641726548934644,-3004815764300355,-6354995546807]]
d = [F(v,10**18) for v in [159523539505484480,32444341862046,
     653056896321955,3657872660622309,360199773539445212,
     364582434613959505,32813012946265437,226519634988985558,
     42627812522671]]
rhs = [F(1),F(1),F(2),F(0),s0*s0,1+F(1,1048576)**2,F(0),F(0),F(0)]

def rows(v):
    M = [[[v[16*a+4*i+j] for j in I] for i in I] for a in range(2)]
    q = [[sum(r) for r in mat] for mat in M]
    gd = [v[32:35],v[35:38]]
    E = [sum(M[a][i][j]+M[a][j][i] for j in I) for a in range(2) for i in I]
    E += [sum(gd[a])-sum(M[a][i][i] for i in I) for a in range(2)]
    def H(a,u):
        ell=[M[a][i][i] for i in I]
        A=(ell[0]-ell[1]-ell[2]+ell[3])/2
        B=(ell[0]-ell[1]+ell[2]-ell[3])/2
        C=(ell[0]+ell[1]-ell[2]-ell[3])/2
        return -sum(gd[a][i]*u[i]**2 for i in range(3))-2*(A*u[0]*u[1]+B*u[0]*u[2]+C*u[1]*u[2])
    def P(i,j):return sum(M[a][i][j]+M[a][j][i] for a in range(2))
    def Q(b,i,j,t,p):return gd[b][p]+M[1-b][i][j]+M[1-b][j][i]+2*t*(q[b][i]-q[b][j])
    B=[P(0,1),P(2,3),Q(0,1,2,F(1),2),H(0,uw),
       M[1][0][0]+(2*s0-1)*q[1][0],Q(1,0,1,F(1,1048576),0)]
    B += [H(1,u) for u in uc]
    return E,B

residual=[]
for n in range(38):
    v=[F(int(k==n)) for k in range(38)]
    E,B=rows(v)
    residual.append((cost[0]+cost[1]+[F(0)]*6)[n]
                    -sum(a*b for a,b in zip(y,E))+sum(a*b for a,b in zip(d,B)))
eta=max(F(0),-min(residual))
beta=offset+sum(y[:8])-sum(a*b for a,b in zip(d,rhs))
assert eta == F(5570488584079,39093744435200000000000000000)
assert beta == -F(1796260114171642670007,4002222325104640000000000000000)
budget=5*eta-beta
B0=F(9,20000000000)
assert 0<budget<B0
repaired=[v+eta for v in residual]
assert min(repaired)>=0 and min(d)>0
warm_indices=[0,1,2,3,8,12]
assert min(repaired[k] for k in warm_indices)>F(17,10)
assert repaired[11]>F(1,1900)
assert d[1]>F(1,31000) and d[4]>F(9,25)
eps=F(1,10**9)
qbar=F(1,14000)
assert 2*B0/F(17,10)<eps
assert s0<qbar and F(9,25)*(qbar-s0)**2>B0

# Projector, polar pair, swap bootstrap, and normal-coordinate radii.
assert (1-2*eps)**2<1-3*eps # 1-sqrt(1-3eps)<2eps
assert 2*B0*1900+28*eps < 2*F(1,1000)**2
assert 1900*B0+14*eps < F(1,1000)**2
assert qbar/(1-eps)<F(1,118**2)
sqrt3eps_upper=F(1,18257)
assert 3*eps<sqrt3eps_upper**2
assert 2*(sqrt3eps_upper+2*eps)<F(1,9000)
p_bound=(31000*B0+28*eps+F(4,9000**2))/(2-F(16,118**2))/(1-F(1,1000))
pbar=F(705,10**8)
assert p_bound<pbar
# sqrt(p)<1/30 follows already from p<1/1000.
assert 4*eps*F(1,30)+4*eps**2<eps
kbar=F(1,365)
assert pbar+5*eps<(kbar-kbar**3/6)**2
sqrt2eps_upper=F(1,22360)
assert 2*eps<sqrt2eps_upper**2
delta=sqrt2eps_upper+kbar**2
assert delta<F(1,18000)
r=F(1,116)
assert F(1,118)+kbar**2/2+delta<r
cmin=F(9999,10000)
assert cmin**2<1-r*r
phase_bound=delta*(1+2*r/cmin)
assert phase_bound<F(1,14000)
assert 2*r*F(1,14000)/(2*cmin)<F(1,10**6)
assert r*r/(1+cmin)<F(1,116**2)

# Polynomial Hessian from the literal signed jumps. No decimal coefficients.
xh,yh,xl,yl,dh,dl=S.symbols('xh yh xl yl dh dl',real=True)
params=(xh,yh,xl,yl,dh,dl)
V=S.eye(4)
for (i,j),xx,yy,dd in [((0,2),xh,yh,dh),((1,3),xl,yl,dl)]:
    V[i,i]=V[j,j]=1-dd
    V[i,j]=-xx+S.I*yy
    V[j,i]=xx+S.I*yy
Jw=S.zeros(4); Jc=S.zeros(4)
Jw[1,0]=Jw[3,2]=1
Jc[2,0]=-1; Jc[3,1]=1
assert Jw*Jw==S.zeros(4) and Jc*Jc==S.zeros(4)
assert Jw*Jc+Jc*Jw==S.zeros(4)
assert Jw*Jc.H+Jc.H*Jw==S.zeros(4)
assert Jw*Jw.H+Jw.H*Jw==S.eye(4)
assert Jc*Jc.H+Jc.H*Jc==S.eye(4)
Js=[V.H*Jw*V,V.H*Jc*V]
Cs=[S.Matrix(4,4,[S.Rational(v.numerator,v.denominator) for v in row]) for row in cost]
edges=[(0,1),(0,3),(2,1),(2,3)]
def direction(k):
    H=S.zeros(4)
    i,j=edges[k%4]
    H[i,j]=1 if k<4 else S.I
    H[j,i]=-1 if k<4 else S.I
    assert H.H==-H
    return H
Es=[direction(k) for k in range(8)]
@lru_cache(None)
def qvalue(keys):
    H=sum((Es[k] for k in keys),S.zeros(4))
    q=0
    for J,C in zip(Js,Cs):
        D=J*H-H*J
        DD=D*H-H*D
        q+=sum(C[i,j]*(S.conjugate(D[i,j])*D[i,j]
               +S.re(S.conjugate(J[i,j])*DD[i,j])) for i,j in product(I,repeat=2))
    out=S.Poly(S.expand(q),*params)
    assert all(a.is_Rational for a in out.coeffs())
    return out

dx,dy,dd=S.symbols('dx dy dd',real=True)
closeparams=(xh,yh,dh,dx,dy,dd)
close={xl:xh+dx,yl:yh+dy,dl:dh+dd}
radii=list(map(S.Rational,['1/116','1/116','1/13456','1/14000','1/14000','1/1000000']))
def normbound(poly):
    P=S.Poly(poly.as_expr().subs(close),*closeparams)
    return sum(abs(a)*S.prod(v**n for v,n in zip(radii,e)) for e,a in P.terms())

diag=[qvalue((k,)) for k in range(8)]
for k in range(4):assert diag[k]==diag[k+4]
# Warm phase invariance gives a Hermitian form on all complex directions.
# Check the full real quadratic matrix too, not just the six displayed bounds.
cross={}
for i in range(8):
    for j in range(i+1,8):
        cross[i,j]=(qvalue((i,j))-diag[i]-diag[j])/2
for i in range(4):
    assert cross[i,i+4].is_zero
    for j in range(i+1,4):
        assert cross[i,j]==cross[i+4,j+4]
        assert cross[i,j+4]==-cross[j,i+4]

low=list(map(S.Rational,['3','13','2','1/250']))
upper={(0,1):S.Rational(23,1000),(0,2):S.Rational(3,500),
       (0,3):S.Rational(17,5000),(1,2):S.Rational(1,4000),
       (1,3):S.Rational(3,10000),(2,3):S.Rational(13,50000)}
diagout=[]; offout={}
for i in range(4):
    base=diag[i].coeff_monomial(1)
    err=normbound(diag[i]-base)
    assert base-err>low[i]
    diagout.append(dict(base=str(base),error_bound=str(err),strict_lower=str(low[i])))
for (i,j),u in upper.items():
    bound=normbound(cross[i,j])+normbound(cross[i,j+4])
    assert bound<u
    offout[f'{i}{j}']=dict(coefficient_bound=str(bound),strict_upper=str(u))
weight=list(map(S.Rational,['1/10','1/10','1/10','1']))
ddmargin=[low[i]-sum(upper[min(i,j),max(i,j)]*weight[j]/weight[i]
                    for j in range(4) if j!=i) for i in range(4)]
assert min(ddmargin)>S.Rational(3,1000)
maxima=[max(map(abs,c)) for c in cost]
assert sum(maxima)<13
remainder_coeff=F(2*13*4**4,24)*kbar**2
assert remainder_coeff==F(832,3*365**2)<F(3,1000)

result=dict(status='PASS',theory_pin=PIN,arithmetic='Fraction and exact SymPy polynomial coefficients',
    sympy_version=S.__version__,cost_matrices=[[list(map(str,c[4*i:4*i+4])) for i in I] for c in cost],
    original_normalization=dict(alpha_times_log2=str(alpha_log2),entropy_over_log2=str(entropy_log2),
                                offset=str(offset)),
    dual=dict(eta=str(eta),beta=str(beta),budget=str(budget),strict_budget=str(B0),
              all_38_repaired_residuals=list(map(str,repaired)),prices=list(map(str,d))),
    localization=dict(p_upper=str(p_bound),p_rounded=str(pbar),kappa_upper=str(kbar),
                      column_distance_upper=str(delta),phase_distance_upper=str(phase_bound)),
    hessian=dict(diagonal=diagout,offdiagonal=offout,weighted_margins=list(map(str,ddmargin)),
                 all_8_real_directions_checked=True),
    remainder=dict(cost_maxima=list(map(str,maxima)),coefficient_upper=str(remainder_coeff),
                   strict_gap=str(F(3,1000)-remainder_coeff)),
    scope='Entire physical complex fixed Gibbs-spectrum orbit, cubic actual odds (2,16); analytic proof in append.txt')
print(json.dumps(result,sort_keys=True,indent=2))
