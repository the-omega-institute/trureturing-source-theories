"""Exact identities plus exploratory high-precision physical replay.
The mathematical certificate is proof.txt, not these floating-point scores.
"""
import sympy as S
import mpmath as mp

p,h,t,e=S.symbols('p h t e', real=True)
q=1-p; D=p*q-h*h; a=S.Rational(1,2)
u=q*(p-q)-2*h*h
w=-h*(q*q+h*h)/q
P=S.Matrix([[p,h],[h,q]])
X=D*S.Matrix([[p-q,h],[h,0]])
H=S.Matrix([[h,q],[q,-h]])
checks={
 'exact_source_determinant':S.factor((a*P+t*X).det()-D*(a*a+a*t*u-t*t*D*h*h))==0,
 'commuting_optimal_field':S.simplify((H+S.diag(u/h,0))*P-P*(H+S.diag(u/h,0)))==S.zeros(2),
 'optimal_source_identity':S.simplify(X-h*P*(H+S.diag(u/h,0)))==S.zeros(2),
}
A=S.diag(u,0); W=S.Matrix([[0,w],[0,0]])
E=X-(A*P+P*A)/2-W*P-P*W.T
r2=q*q+h*h; scale=1+2*r2/q
checks['optimal_trace_error']=S.simplify(E-S.Matrix([[h*h*scale,h*q*scale/2],[h*q*scale/2,0]]))==S.zeros(2)
checks['optimal_loss_quadratic']=S.factor(S.trace(X*(h*H+A))-2*S.trace(X*A)+S.trace(P*A*A)+2*q*w*w-h*h*r2*scale)==0
k,g,v=S.symbols('k g v', real=True)
source=[];effect=[]
for sign in [1,-1]:
 bj=a-sign*e; tj=a+sign*k*S.sqrt(p)*v
 xp=S.Matrix([[p*(k*k*tj+(1-k*k)*bj),h*tj],[h*tj,q*tj]])
 eff=S.Matrix([[bj,-sign*k*S.sqrt(p)*g],[-sign*k*S.sqrt(p)*g,a]])
 checks['boundary_source_det_'+str(sign)]=S.factor((xp.det()-(1-k*k)*p*q*bj*tj).subs(h*h,k*k*p*q))==0
 checks['boundary_effect_det_'+str(sign)]=S.factor(eff.det()-(a*bj-k*k*p*g*g))==0
 source.append(xp);effect.append(eff)
checks['exact_marginal']=S.simplify(sum(source,S.zeros(2))-P)==S.zeros(2)
checks['exact_reference_marginal']=S.simplify(sum(effect,S.zeros(2))-S.eye(2))==S.zeros(2)
T=S.sqrt(a)*((a+2*e)/S.sqrt(a+e)-(a-2*e)/S.sqrt(a-e))
J=-S.log(1-4*e**2)/2+4*e**2/(1-4*e**2)
print('EXACT SYMBOLIC CHECKS',checks)
assert all(checks.values())
print('T series:',S.series(T,e,0,9))
print('J series:',S.series(J,e,0,10))
print('4T^2/J series:',S.series(4*T*T/J,e,0,8))
ss=S.sqrt(1-4*e**2)
csym=2*(1+ss)+2*(1-ss)/(-S.log(ss))
print('optimized boundary series:',S.series(csym,e,0,8))
# An exact rational point in the theorem's e<=1/8 domain.
e0=S.Rational(9,82)
beta=S.sqrt(a)*(S.sqrt(a+e0)-S.sqrt(a-e0))
ww=S.sqrt(a)*(1/S.sqrt(a-e0)+1/S.sqrt(a+e0))
vv=1/(a-e0)+1/(a+e0)
s0=S.Rational(40,41)
assert S.simplify(beta**2-(1-s0)/2)==0
assert S.simplify(ww**2/vv-(1+s0)/2)==0
print('boundary radical identities at e=9/82: exact pass')

def tr(M):return M[0,0]+M[1,1]
def eigfun(M,fn):
 ev,U=mp.eighe(M)
 return U*mp.diag([fn(x) for x in ev])*U.T

def replay(ee):
 pp=ee**8; qq=1-pp; hh=mp.sqrt(pp*qq/2)
 PP=mp.matrix([[pp,hh],[hh,qq]])
 tau=ee**40; QQ=mp.diag([1-tau,tau]); sqQ=mp.diag([mp.sqrt(1-tau),mp.sqrt(tau)])
 invQ=mp.diag([1/mp.sqrt(1-tau),1/mp.sqrt(tau)])
 loss=-tr(PP*eigfun(PP,mp.log))+tr(PP*eigfun(QQ,mp.log))
 norm=mp.mpf(0); positivity=[]
 for sign in [1,-1]:
  eff=mp.matrix([[mp.mpf('.5')-sign*ee,-sign*ee*mp.sqrt(pp/2)],[-sign*ee*mp.sqrt(pp/2),mp.mpf('.5')]])
  B=sqQ*eff*sqQ
  rho=mp.matrix([[pp*(mp.mpf('.5')-sign*ee/2),hh/2],[hh/2,qq/2]])
  sqrtB=eigfun(B,mp.sqrt); Y=sqrtB*invQ*PP*invQ*sqrtB
  loss+=tr(rho*(eigfun(rho,mp.log)-eigfun(B,mp.log)))
  norm+=sum(abs(x) for x in mp.eighe(rho-Y,eigvals_only=True))
  positivity.append(min(mp.eighe(rho,eigvals_only=True)))
 score=norm**2/loss
 return loss,score,(6-score)/ee**2,min(positivity)
mp.mp.dps=110
print('EXPLORATORY MPMATH; NOT OUTWARD-ROUNDED CERTIFICATES')
for text in ['0.1','0.05','0.02','0.01']:
 ee=mp.mpf(text)
 vals=replay(ee)
 print(text,'loss',mp.nstr(vals[0],16),'score',mp.nstr(vals[1],20),'(6-score)/e^2',mp.nstr(vals[2],16),'min_source_eig',mp.nstr(vals[3],8))

mp.mp.dps=160
print('smallest-parameter replay at 160 digits:',*[mp.nstr(x,35) for x in replay(mp.mpf('0.01'))])
