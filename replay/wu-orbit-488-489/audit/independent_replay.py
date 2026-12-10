#!/usr/bin/env python3
"""Independent exact audit. Reads no peer output; writes JSON beside itself."""
from pathlib import Path
import json
import sympy as s

OUT = Path(__file__).resolve().parent
R = s.Rational
x = [R(2), R(1), R(1,8), R(1,16)]
cost = [s.Matrix(4,4,lambda i,j: R(9,4*(1+t**3))*(t*x[i]-x[j])**2*(t*x[i]+x[j])-f*x[i]**3)
        for t,f in [(2,R(765,1456)),(16,R(765,364))]]
constant = R(3161745,5963776)
Jw=s.zeros(4); Jw[1,0]=Jw[3,2]=1
Jc=s.zeros(4); Jc[2,0]=-1; Jc[3,1]=1
J=[Jw,Jc]
def scalar_cost(A,G):
    return sum(G[i,j]*s.expand(s.conjugate(A[i,j])*A[i,j]) for i in range(4) for j in range(4))
assert sum(scalar_cost(A,G) for A,G in zip(J,cost))+constant==0
assert Jw*Jc+Jc*Jw==s.zeros(4)
assert Jw.H*Jc+Jc*Jw.H==s.zeros(4)
# A self-contained base sign/equality identity on both complex cold blocks.
ch,cl,hr,hi,lr,li=s.symbols('ch cl hr hi lr li',real=True)
th=hr+s.I*hi; tl=lr+s.I*li
Vbase=s.zeros(4)
for (i,j),c,t in [((0,2),ch,th),((1,3),cl,tl)]:
    Vbase[i,i]=Vbase[j,j]=c; Vbase[i,j]=-s.conjugate(t); Vbase[j,i]=t
base_value=s.expand(sum(scalar_cost(Vbase.H*A*Vbase,G) for A,G in zip(J,cost))+constant)
base_formula=R(3825,1024)*s.expand((ch*tl-cl*th)*s.conjugate(ch*tl-cl*th))+R(34425,30848)*(hr**2+hi**2)**2+R(34425,246784)*(lr**2+li**2)**2
base_remainder=s.rem(s.rem(s.expand(base_value-base_formula),ch**2+hr**2+hi**2-1,ch),cl**2+lr**2+li**2-1,cl)
assert s.expand(base_remainder)==0

# Reconstruct all 38 coefficients of IX.484.3 from the printed row definitions.
n=38
def unit(k):
    a=s.zeros(1,n); a[k]=1; return a
v=[[unit(16*a+4*i+j) for i in range(4) for j in range(4)] for a in range(2)]
def cell(a,i,j): return v[a][4*i+j]
def occ(a,i): return sum((cell(a,i,j) for j in range(4)),s.zeros(1,n))
E=[]
for a in range(2):
    for i in range(4): E.append(occ(a,i)+sum((cell(a,j,i) for j in range(4)),s.zeros(1,n)))
for a in range(2): E.append(sum((unit(32+3*a+p) for p in range(3)),s.zeros(1,n))-sum((cell(a,i,i) for i in range(4)),s.zeros(1,n)))
def pair(i,j): return cell(0,i,j)+cell(0,j,i)+cell(1,i,j)+cell(1,j,i)
def gram_test(a,u):
    l=[cell(a,i,i) for i in range(4)]
    ab=(l[0]-l[1]-l[2]+l[3])/2
    ac=(l[0]-l[1]+l[2]-l[3])/2
    bc=(l[0]+l[1]-l[2]-l[3])/2
    return -sum((u[p]**2*unit(32+3*a+p) for p in range(3)),s.zeros(1,n))-2*(u[0]*u[1]*ab+u[0]*u[2]*ac+u[1]*u[2]*bc)
partition={(0,1):0,(2,3):0,(0,2):1,(1,3):1,(0,3):2,(1,2):2}
def Q(b,i,j,t):
    a=1-b
    return unit(32+3*b+partition[tuple(sorted((i,j)))])+cell(a,i,j)+cell(a,j,i)+2*t*(occ(b,i)-occ(b,j))
ss=R(37,1048576)
B=[pair(0,1),pair(2,3),Q(0,1,2,R(1)),gram_test(0,[0,R(-475187,524288),-1]),cell(1,0,0)+(2*ss-1)*occ(1,0),Q(1,0,1,R(1,1048576)),gram_test(1,[1,R(-4865,1048576),R(-11325,1048576)]),gram_test(1,[1,R(-1309,262144),R(1629,1048576)]),gram_test(1,[1,R(-229,65536),R(113015,524288)])]
bp=s.Matrix([1,1,2,0,ss**2,1+R(1,1048576)**2,0,0,0])
Y=s.Matrix([0,0,-278489186849631,182659093186266,-3455428172957467,-1154824291036293,-649353763855720,641726548934644,-3004815764300355,-6354995546807])/10**18
Z=-s.Matrix([159523539505484480,32444341862046,653056896321955,3657872660622309,360199773539445212,364582434613959505,32813012946265437,226519634988985558,42627812522671])/10**18
cc=s.Matrix([*list(cost[0]),*list(cost[1]),*[0]*6])
res=cc-s.Matrix.vstack(*E).T*Y-s.Matrix.vstack(*B).T*Z
eta=max(0,-min(res))
beta=constant+sum(Y[:8])+(bp.T*Z)[0]
budget=5*eta-beta
assert eta==R(5570488584079,39093744435200000000000000000)
assert beta==R(-1796260114171642670007,4002222325104640000000000000000)
assert budget<R(9,20000000000)
assert all(res[4*i+j]+eta>R(17,10) for i,j in [(0,0),(0,1),(0,2),(0,3),(2,0),(3,0)])
assert res[16+12]+eta>R(1,260)
assert res[11]+eta>R(1,1900)
assert -Z[1]>R(1,31000)
assert -Z[4]>R(9,25)
eps=R(1,10**9); b=R(9,20000000000)
assert 2*b/R(17,10)<eps
assert R(9,25)*(R(1,14000)-ss)**2>b
assert 2*R(1,14000)+R(120,10**9)<R(1,6900)
# First p bound from W23 and error 14 eps.
assert b*1900+14*eps<R(1,1000)**2
# P23 slack lower bound, using BOTH cold directions with their phases retained.
p=s.Symbol('p',real=True)
slack=2*p*(1-p)-28*eps-16*p*(1-p)/118**2-R(4,9000**2)
assert s.diff(slack,p).subs(p,R(1,1000))>0
assert slack.subs(p,R(705,10**8))>31000*b
# Angle from ||off||^2 < p+5eps; sin x >= x-x^3/6.
kbound=R(1,365)
assert R(705,10**8)+5*eps < (kbound-kbound**3/6)**2
# Remaining geometric comparisons, deliberately using rational upper bounds.
delta=kbound**2/2 # 1-cos(kappa) < delta
assert 2*eps<R(1,22000)**2
assert R(1,22000)+2*delta<R(1,18000)
assert R(1,118)+R(1,22000)+delta<R(1,116)
assert R(1,14000)/(1-eps)<R(1,118)**2
assert (1+R(2,116)*R(10000,9999))*R(1,18000)<R(1,14000)
assert 1-R(1,116)**2>R(9999,10000)**2
assert R(1,116)*R(1,14000)*R(10000,9999)<R(1,10**6)
# Localization's final HS comparisons.
h=R(10001,10000); q=R(1,14000)
assert h*(eps+q)<R(1,118)**2
assert R(1,118)+R(1,22000)<R(1,116)
assert (2*h-1)*q+h*120*eps<R(1,118)**2
assert eps+(eps+q)**2<R(1,12000)**2
assert R(1,118)+R(1,12000)<R(1,116)
assert R(2001,1000)*R(3,116**2)<R(1,47)**2

# Independently form the full real Hessian by bilinear commutator contraction.
# The coordinate variables below are already the differences (L minus H).
a,b0,d,da,db,dd=s.symbols('a b d da db dd',real=True)
params=(a,b0,d,da,db,dd)
V=s.zeros(4)
for (i,j),u,v0,w in [((0,2),a,b0,d),((1,3),a+da,b0+db,d+dd)]:
    V[i,i]=V[j,j]=1-w
    V[i,j]=-u+s.I*v0
    V[j,i]=u+s.I*v0
JV=[(V.H*A*V).applyfunc(s.expand) for A in J]
edges=[(0,1),(0,3),(2,1),(2,3)]
generators=[]
for imag in [False,True]:
    for i,j in edges:
        F=s.zeros(4)
        F[i,j]=s.I if imag else 1
        F[j,i]=s.I if imag else -1
        generators.append(F)
def comm(A,B): return A*B-B*A
first=[[comm(A,F) for F in generators] for A in JV]
def inner(A,B,G):
    return sum(G[i,j]*s.re(s.expand(s.conjugate(A[i,j])*B[i,j])) for i in range(4) for j in range(4))
M=s.zeros(8)
for i in range(8):
    for j in range(i,8):
        z=0
        for A,F,G in zip(JV,first,cost):
            z+=inner(F[i],F[j],G)+inner(A,(comm(F[i],generators[j])+comm(F[j],generators[i]))/2,G)
        M[i,j]=M[j,i]=s.Poly(s.expand(z),*params).as_expr()
    print('independent real Hessian row',i,'done',flush=True)
# Q(z)=z^* H z. Real representation [[Re H,-Im H],[Im H,Re H]].
assert M[:4,:4]==M[4:,4:]
assert M[:4,4:]==-M[4:,:4]
assert M[:4,4:]==-M[:4,4:].T
H=M[:4,:4]-s.I*M[:4,4:]
assert (H-H.H).applyfunc(s.expand)==s.zeros(4)
radius=[R(1,116),R(1,116),R(1,116**2),R(1,14000),R(1,14000),R(1,10**6)]
def bound(expr):
    return sum(abs(v)*s.prod(r**n for r,n in zip(radius,ex)) for ex,v in s.Poly(expr,*params).terms())
diag=[]; entry=s.zeros(4); data=[]
for i in range(4):
    base=H[i,i].subs(dict.fromkeys(params,0))
    error=bound(H[i,i]-base)
    diag.append(base-error)
    row={'index':i,'base':str(base),'error':str(error),'lower':str(base-error),'lower_decimal':float(base-error)}
    data.append(row)
    for j in range(i+1,4):
        entry[i,j]=entry[j,i]=bound(s.re(H[i,j]))+bound(s.im(H[i,j]))
weights=[R(1,10)]*3+[R(1)]
gersh=[diag[i]-sum(entry[i,j]*weights[j]/weights[i] for j in range(4) if j!=i) for i in range(4)]
assert min(gersh)>R(3,1000)
rounded_diag=[R(3073,1000),R(13816,1000),R(2301,1000),R(4043,10**6)]
rounded_entry=s.zeros(4)
for i,j,num in [(0,1,22401),(0,2,5556),(0,3,3297),(1,2,242),(1,3,284),(2,3,248)]:
    rounded_entry[i,j]=rounded_entry[j,i]=R(num,10**6)
assert all(diag[i]>rounded_diag[i] for i in range(4))
assert all(entry[i,j]<rounded_entry[i,j] for i in range(4) for j in range(i+1,4))
rounded_gersh=[rounded_diag[i]-sum(rounded_entry[i,j]*weights[j]/weights[i] for j in range(4) if j!=i) for i in range(4)]
assert min(rounded_gersh)>R(3,1000)
maxima=[max(abs(c) for c in G) for G in cost]
assert sum(maxima)<13
fourth_prefactor=2*sum(maxima)*4**4
assert fourth_prefactor*kbound**2/24<R(3,1000)

result={'basis':'e0=11,e1=01,e2=10,e3=00','constant':str(constant),'Gibbs_Phi':'0',
        'base_factorization':'3825/1024*abs(cH*tL-cL*tH)**2 + 34425/30848*abs(tH)**4 + 34425/246784*abs(tL)**4',
        'base_factorization_exact_polynomial_remainder':'0',
        'dual':{'eta':str(eta),'beta':str(beta),'budget':str(budget),'budget_decimal':float(budget),'warm23_residual':str(res[11]+eta),'P23_price':str(-Z[1]),'L_price':str(-Z[4])},
        'hessian_diagonal':data,'hessian_offdiagonal_bounds':[[str(c) for c in entry.row(i)] for i in range(4)],
        'hessian_offdiagonal_decimals':[[float(c) for c in entry.row(i)] for i in range(4)],
        'gershgorin_exact':[str(v) for v in gersh],'gershgorin_decimals':[float(v) for v in gersh],
        'rounded_diagonal':[str(v) for v in rounded_diag],
        'rounded_offdiagonal':[[str(v) for v in rounded_entry.row(i)] for i in range(4)],
        'rounded_gershgorin':[str(v) for v in rounded_gersh],
        'cost_maxima':[str(v) for v in maxima],'fourth_derivative_prefactor':str(fourth_prefactor),
        'remainder_over_kappa_squared_upper':str(fourth_prefactor*kbound**2/24),
        'hermitian_real_representation_checked':True,'all_exact_assertions_pass':True}
(OUT/'independent-exact.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2),flush=True)
