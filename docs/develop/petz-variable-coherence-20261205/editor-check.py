"""Focused exact algebra and independent physical decimal diagnostics; no intervals."""
from pathlib import Path
import json
import sympy as S
import mpmath as m
p,e,k,q=S.symbols('p e k q',positive=True)
a=S.Rational(1,2)
# Independently expand the analytic small roots from trace and determinant.
def smallroot(T,H):
 return S.series(H/T+H**2/T**3,p,0,3).removeO().expand()
lam=smallroot(1,q*p*(1-p))
for d in [-1,1]:
 b=a+d*e
 lj=smallroot(a+d*q*p*e,q*p*(1-p)*a*b)
 assert S.factor((lj-b*lam).subs(q,1-k*k))==0
# Derive the exact scalar inequality underlying beta's strictness.
x=S.symbols('x',positive=True)
assert S.simplify(S.diff(S.log(x)-2*(x-1)/(x+1),x)-(x-1)**2/(x*(x+1)**2))==0
# Exact sign pairing: trace(R*) norm is 6k, and derivative squared /6 is -8kz.
D=S.diag(-1,1); z=S.symbols('z',real=True); O=S.zeros(2)
J=O.row_join(z*D).col_join((z*D).row_join(O))
sgn=O.row_join(-D).col_join((-D).row_join(O))
assert S.trace(sgn*J)==-4*z
assert S.simplify(2*(6*k)*S.trace(sgn*J)/6+8*k*z)==0
m.mp.dps=240
I=m.eye(2); D=m.diag([-1,1]); A=I/2; kv=m.mpf(3)/5

def tr(X): return sum(X[i,i] for i in range(X.rows))
def spec(X,f):
 w,V=m.eighe(X)
 return V*m.diag([f(x) for x in w])*V.H

def blk(B,C,L):
 return m.matrix([[B[i,j] if i<2 and j<2 else C[i,j-2] if i<2 else m.conj(C[j,i-2]) if j<2 else L[i-2,j-2] for j in range(4)] for i in range(4)])
def lift(B): return m.matrix([[B[i//2,j//2] if i%2==j%2 else 0 for j in range(4)] for i in range(4)])
def ptr(X):return m.matrix([[sum(X[2*i+h,2*j+h] for h in range(2)) for j in range(2)] for i in range(2)])
def norm(X):return sum(abs(w) for w in m.eighe(X,eigvals_only=True))
def quadlog(X,J):
 w,V=m.eighe(X); K=V.H*J*V
 return m.re(sum(abs(K[i,j])**2*(1/w[i] if w[i]==w[j] else (m.log(w[i])-m.log(w[j]))/(w[i]-w[j])) for i in range(4) for j in range(4)))
H=m.matrix([[m.mpf(1)/5+m.j/8,m.mpf(1)/3-m.j/7],[-m.mpf(1)/4+m.j/6,-m.mpf(1)/5-m.j/8]])
Z0=m.zeros(2); JH=blk(Z0,H,Z0)
rows=[]
for ts,es in [('0.02','0.03'),('0.00001','0.01'),('0.01','0.000001'),('0.0003','0.00002')]:
 t=m.mpf(ts);ee=m.mpf(es);ss=m.sqrt(1-t*t);tau=(t*ee)**12;qq=1-kv*kv
 P=m.matrix([[t*t,kv*t*ss],[kv*t*ss,ss*ss]]);Q=m.diag([1-tau,tau])
 rho0=blk(t*t*(A+qq*ee*D),kv*t*ss*A,ss*ss*A)
 M=blk(A+ee*D,t*ee*kv*D,A)
 sigma=lift(spec(Q,m.sqrt))*M*lift(spec(Q,m.sqrt))
 roots=spec(sigma,m.sqrt);Y=roots*lift(spec(Q,lambda x:1/m.sqrt(x))*P*spec(Q,lambda x:1/m.sqrt(x)))*roots
 logsigma=spec(sigma,m.log);logP=spec(P,m.log);logQ=spec(Q,m.log)
 R0=(rho0-Y)/(t*ee)
 logbase=spec(rho0,m.log)
 # General H and the real diagonal basis separately.
 gradloss=m.re(tr(JH*(logbase-logsigma)))/(t*ee)
 signR=spec(R0,m.sign);gradnorm=m.re(2*norm(R0)*tr(signR*JH)/6)
 z=m.re(H[1,1])
 assert abs(gradloss+8*kv*z)<30*(t+ee)
 assert abs(gradloss-gradnorm)<30*(t+ee)
 for scale in [m.mpf(0),1/m.log(t**-2),m.mpf(1)]:
  Z=scale*H;rho=rho0+t*ee*blk(Z0,Z,Z0)
  assert min(m.eighe(rho,eigvals_only=True))>0 and min(m.eighe(sigma,eigvals_only=True))>0
  assert max(abs(v) for v in ptr(rho)-P)<m.mpf('1e-200')
  assert max(abs(v) for v in ptr(sigma)-Q)<m.mpf('1e-200')
  loss=m.re(tr(rho*(spec(rho,m.log)-logsigma))-tr(P*(logP-logQ)))
  nn=norm(rho-Y);F=loss/(t*ee)**2-(nn/(t*ee))**2/6
  assert F>0 and loss>0
  hh=quadlog(rho,JH)/(m.log(t**-2)*sum(abs(v)**2 for v in H))
  assert hh>1
  rows.append(dict(t=ts,e=es,scale=m.nstr(scale,12),score=m.nstr(nn**2/loss,35),positive_F=m.nstr(F,22),hessian_over_log_HS2=m.nstr(hh,14),gradient_cancellation_over_t_plus_e=m.nstr(abs(gradloss-gradnorm)/(t+ee),14)))
out=dict(status='PASS',exact_checks=['small-root coefficient identity through p^2','strict beta scalar derivative','trace-norm derivative -8kz'],physical_decimal_cases=rows,decimal_precision=240,scope='Diagnostics only; no interval, Lean or universal numerical proof')
Path('editor-check-output.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
