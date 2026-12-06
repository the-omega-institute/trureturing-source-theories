"""Exact rational LP obstruction and original physical-deficit fixtures.
Use --propose once to save an LP basis; default replay needs stdlib only.
"""
import sys
sys.dont_write_bytecode=True
import exact_replay as E
from fractions import Fraction as F
from pathlib import Path
import json
HERE=Path(__file__).resolve().parent
PT=(F(2),F(147,1000),F(2,5))
PRIMAL=[F(0)]*32
for i,v in [(4,1),(14,1),(16,F(1,4)),(24,F(1,2)),(25,F(1,2)),(29,F(1,2)),(31,F(1,4))]:PRIMAL[i]=F(v)
EXTENDED_PRIMAL=[F(0)]*32
for i,v in [(4,1),(10,F(1,20)),(14,F(9,10)),(15,F(1,20)),(16,F(1,5)),(24,F(3,5)),(25,F(2,5)),(29,F(3,5)),(31,F(1,5))]:EXTENDED_PRIMAL[i]=F(v)
def dot(a,b):return sum((x*y for x,y in zip(a,b)),F(0))
def logterm(pt):
 mass=[E.evaluate(m,pt) for m in E.M];T=sum(mass)
 lo,hi=E.logs(T);lo*=T;hi*=T
 for m in mass:
  a,b=E.logs(m);lo-=m*b;hi-=m*a
 lo-=T*E.LK[1];hi-=T*E.LK[0]
 assert lo>0
 return (lo,hi),T

def objective_interval(pt,v):
 value=dot([E.evaluate(p,pt) for p in E.COST],v);(a,b),T=logterm(pt)
 return ((value+E.AL*a)/T,(value+E.AU*b)/T)

def check_obstruction():
 data=json.loads((HERE/'obstruction-certificate.json').read_text());fam=data['old_dual']
 assert [str(x) for x in PRIMAL]==data['primal']
 assert all(v>=0 for v in PRIMAL)
 assert all(dot(row,PRIMAL)==1 for row in E.A)
 assert all(dot(row,PRIMAL)<=b for row,b in zip(E.B,E.BETA))
 ys,zs,slack,obj=E.prepare(json.dumps(fam,sort_keys=True),False)
 # One optimal primal and its polynomial dual stay feasible on this entire line.
 box=((F(2),F(2)),(F(147,1000),F(3,20)),(F(2,5),F(2,5)))
 assert all(E.bounds(z,box)[1]<=0 for z in zs)
 assert all(E.bounds(s,box)[0]>=0 for s in slack)
 primalpoly=E.plus(*(E.times(p,v) for p,v in zip(E.COST,PRIMAL)))
 # Equality on r=2,u=2/5, polynomially in c.
 gap=E.plus(primalpoly,E.times(obj,-1));assert E.bounds(gap,box)==(F(0),F(0))
 val=objective_interval(PT,PRIMAL);assert val[1]<-F(3,10**6) and val[0]>-F(4,10**6)
 violation=dot(E.COUPLED,PRIMAL);assert violation==F(17,2)>8
 efam=data['extended_dual'];pointbox=tuple((x,x) for x in PT)
 ey,ez,es,eo=E.prepare(json.dumps(efam,sort_keys=True),True)
 assert all(E.evaluate(z,PT)<=0 for z in ez) and all(E.evaluate(p,PT)>=0 for p in es)
 assert all(dot(row,EXTENDED_PRIMAL)==1 for row in E.A)
 assert all(dot(row,EXTENDED_PRIMAL)<=b for row,b in zip(E.B+[E.COUPLED],E.BETA+[F(8)]))
 assert dot([E.evaluate(p,PT) for p in E.COST],EXTENDED_PRIMAL)==E.evaluate(eo,PT)
 extended_val=objective_interval(PT,EXTENDED_PRIMAL);assert extended_val[0]>F(8,10**6)
 left=(F(2),F(1475187,10000000),F(2,5)) # c=.1475187
 right=(F(2),F(1475188,10000000),F(2,5)) # c=.1475188
 a=objective_interval(left,PRIMAL);b=objective_interval(right,PRIMAL)
 assert a[1]<0<b[0]
 # Strict increase on this line for .147<=c<=.15.
 # H'=3 c^2[(1+u^3)log(T/K)-log(c^3)-u^3 log(c^3 u^3)].
 # Bound polynomial E' below and the positive entropy derivative below.
 derivative={k:F(0) for k in []}
 for k,v in primalpoly.items():
  if k[1]:
   nk=(k[0],k[1]-1,k[2]);derivative[nk]=derivative.get(nk,F(0))+k[1]*v
 ep=E.bounds(derivative,box)[0]
 cl,ch=box[1];u=F(2,5);v=u**3
 Tmin=9+(1+v)*cl**3
 hprime=3*cl**2*((1+v)*(E.logs(Tmin)[0]-E.LK[1])-3*E.logs(ch)[1]-v*(3*E.logs(ch)[1]+3*E.logs(u)[1]))
 assert hprime>0 and ep+E.AL*hprime>0
 return dict(verdict='PASS',roots=[str(x) for x in PT],primal_nonzero={str(i):str(x) for i,x in enumerate(PRIMAL) if x},old_normalized_optimum_interval=list(map(str,val)),coupled_lhs=str(violation),coupled_rhs='8',extended_normalized_optimum_interval=list(map(str,extended_val)),threshold_line={'r':'2','u':'2/5','c_bracket':[str(left[1]),str(right[1])],'negative_endpoint_interval':list(map(str,a)),'positive_endpoint_interval':list(map(str,b)),'strictly_increasing_unnormalized_derivative_lower':str(ep+E.AL*hprime)},interpretation='Exact optimum of an enlarged transition LP, not a physical counterexample.')

# Gaussian rational matrix arithmetic, independently retaining actual occupations.
def z(x=0,y=0):return F(x),F(y)
def za(a,b):return a[0]+b[0],a[1]+b[1]
def zn(a):return -a[0],-a[1]
def zm(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def zs(a,t):return a[0]*t,a[1]*t
def star(a):return a[0],-a[1]
def abs2(a):return a[0]**2+a[1]**2
def ident():return [[z(i==j) for j in range(4)] for i in range(4)]
def mm(a,b):return [[sumz([zm(a[i][k],b[k][j]) for k in range(4)]) for j in range(4)] for i in range(4)]
def sumz(v):
 a=z()
 for b in v:a=za(a,b)
 return a
def adj(a):return [[star(a[j][i]) for j in range(4)] for i in range(4)]
def comm(a,b):
 x,y=mm(a,b),mm(b,a)
 return [[za(x[i][j],zn(y[i][j])) for j in range(4)] for i in range(4)]
def hs(a):return sum(abs2(x) for row in a for x in row)
def givens(i,j,t,eta):
 g=ident();a=(1-t*t)/(1+t*t);b=2*t/(1+t*t)
 g[i][i]=g[j][j]=z(a);g[i][j]=zs(eta,b);g[j][i]=zs(star(eta),-b)
 return g
def serialize_matrix(a):return [[[str(x),str(y)] for x,y in row] for row in a]
def add_interval(a,b):return a[0]+b[0],a[1]+b[1]
def scale_interval(a,t):return (a[0]*t,a[1]*t) if t>=0 else (a[1]*t,a[0]*t)

def physical(c,u):
 pt=F(2),c,u;mass=[E.evaluate(m,pt) for m in E.M];T=sum(mass)
 U=[[z(i==j) for j in [3,1,2,0]] for i in range(4)]
 # Rightmost rotation acts first.
 for i,j,t,eta in [(0,3,F(1,100),z(1)),(1,2,F(1,700),z(0,1)),(0,1,F(1,600),z(F(3,5),F(4,5)))]:U=mm(givens(i,j,t,eta),U)
 assert mm(adj(U),U)==ident()
 diag=[[z(mass[i]/T if i==j else 0) for j in range(4)] for i in range(4)]
 rho=mm(mm(U,diag),adj(U));assert sum(rho[i][i][0] for i in range(4))==1
 jw=[[z() for _ in range(4)] for _ in range(4)];jw[0][2]=jw[1][3]=z(1)
 jc=[[z() for _ in range(4)] for _ in range(4)];jc[0][1]=z(1);jc[2][3]=z(-1)
 v=[];energy=[]
 for J,t,g in [(jw,2,F(1,4)),(jc,16,F(9,16388))]:
  j=mm(mm(adj(U),J),U);w=[abs2(j[i][k]) for i in range(4) for k in range(4)];v+=w
  roots=(F(2),F(1),c,c*u)
  energy.append(sum(g*(t*roots[i]-roots[k])**2*(t*roots[i]+roots[k])*w[4*i+k] for i in range(4) for k in range(4))/T)
 # Actual reduced matrices, rather than independently minimized marginals.
 warm=[[sumz([rho[2*i+k][2*j+k] for k in range(2)]) for j in range(2)] for i in range(2)]
 cold=[[sumz([rho[2*k+i][2*k+j] for k in range(2)]) for j in range(2)] for i in range(2)]
 w=warm[0][0][0];q=cold[0][0][0]
 wt=sum(mass[i]*v[4*i+j] for i in range(4) for j in range(4))/T
 qt=sum(mass[i]*v[16+4*i+j] for i in range(4) for j in range(4))/T
 assert w==wt and q==qt
 warmlift=[[warm[i//2][j//2] if i%2==j%2 else z() for j in range(4)] for i in range(4)]
 coldlift=[[cold[i%2][j%2] if i//2==j//2 else z() for j in range(4)] for i in range(4)]
 wc,cc=hs(comm(rho,warmlift)),hs(comm(rho,coldlift));assert wc>0 and cc>0
 parity=[1,-1,-1,1];parity_defect=sum(abs2(rho[i][j]) for i in range(4) for j in range(4) if parity[i]!=parity[j]);assert parity_defect>0
 # Original relative entropy, including the actual warm and cold fields.
 Drel=E.LK
 for m in mass:Drel=add_interval(Drel,scale_interval(E.logs(m),m/T))
 Drel=add_interval(Drel,scale_interval(E.logs(T),-1))
 Drel=add_interval(Drel,scale_interval(E.logs(F(2)),3*w+12*q));assert Drel[0]>0
 delta=(sum(energy)-E.AU*Drel[1],sum(energy)-E.AL*Drel[0])
 via_transition=objective_interval(pt,v);assert max(delta[0],via_transition[0])<=min(delta[1],via_transition[1])
 assert delta[0]>0
 for i in range(8):assert dot(E.A[i],v)==1
 for row,b in zip(E.B,E.BETA):assert dot(row,v)<=b
 assert dot(E.COUPLED,v)<=8
 return dict(roots=list(map(str,pt)),unitary=serialize_matrix(U),rho=serialize_matrix(rho),warm=serialize_matrix(warm),cold=serialize_matrix(cold),warm_occupation=str(w),cold_occupation=str(q),energies=list(map(str,energy)),relative_entropy_interval=list(map(str,Drel)),original_delta_interval=list(map(str,delta)),warm_nonclassical_commutator_norm2=str(wc),cold_nonclassical_commutator_norm2=str(cc),parity_offblock_norm2=str(parity_defect),decimal_delta=[float(x) for x in delta],decimal_w=float(w),decimal_q=float(q),coupled_lhs=str(dot(E.COUPLED,v)))

def gibbs_equality():
 pt=(F(2),F(1,8),F(1,2));mass=[E.evaluate(m,pt) for m in E.M];T=sum(mass)
 expected=[F(1,36873),F(4096,36873),F(8,36873),F(32768,36873)]
 diag=[mass[i]/T for i in (3,1,2,0)]
 assert diag==expected and sum(diag)==1
 # Physical nonzero directed jump cells in descending joint-eigenvalue order.
 w=[F(0)]*32
 for k in (4,14,24,29):w[k]=1
 roots=(F(2),F(1),F(1,8),F(1,16))
 energies=[]
 for m,t,g in [(0,2,F(1,4)),(1,16,F(9,16388))]:
  energies.append(sum(g*(t*roots[i]-roots[j])**2*(t*roots[i]+roots[j])*w[16*m+4*i+j] for i in range(4) for j in range(4))/T)
 assert energies==[F(0),F(0)]
 negative=objective_interval(pt,PRIMAL);assert negative[1]<0
 return dict(roots=list(map(str,pt)),physical_diagonal=list(map(str,diag)),energies=['0','0'],relative_entropy='0 because rho equals D exactly',delta='0',warm_occupation='1/9',cold_occupation='1/4097',old_relaxed_feasible_value_interval=list(map(str,negative)),interpretation='An exact physical zero inside the remaining lower sector. Strictly positive coverage of the entire requested box is impossible.')

if __name__=='__main__':
 if '--propose' in sys.argv:
  fam=E.propose(tuple((x,x) for x in PT),False)
  efam=E.propose(tuple((x,x) for x in PT),True)
  (HERE/'obstruction-certificate.json').write_text(json.dumps({'old_dual':fam,'extended_dual':efam,'primal':list(map(str,PRIMAL))},separators=(',',':'))+'\n')
 else:
  result={'obstruction':check_obstruction(),'gibbs_equality':gibbs_equality(),'physical_fixtures':[physical(F(147,1000),F(2,5)),physical(F(1,10),F(1,2))]}
  print(json.dumps(result,indent=2))
