"""Independent finite-matrix checks; fixtures are NOT strict seeds or expanders."""
import numpy as np
import json
from pathlib import Path
rng=np.random.default_rng(3681)
errs=[]
def adj(x):return x.conj().T
def pwr(x,t):
 a,u=np.linalg.eigh(x);assert min(a)>0
 return (u*a**t)@adj(u)
def log(x):
 a,u=np.linalg.eigh(x);assert min(a)>0
 return (u*np.log(a))@adj(u)
def D(x,y):return float(np.trace(x@(log(x)-log(y))).real)
def tn(x):return float(np.abs(np.linalg.eigvalsh(x)).sum())
def trE(x):
 n=len(x)//2
 return np.trace(x.reshape(2,n,2,n),axis1=1,axis2=3)
def near(a,b,tol=2e-10):
 e=float(np.max(np.abs(np.asarray(a)-b)));errs.append(e);assert e<tol,e
 return e
def density(n):
 z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));x=z@adj(z)+2*np.eye(n)
 return x/np.trace(x)
def ds(x,y):
 a,b=len(x)//2,len(y)//2;z=np.zeros((2*(a+b),)*2,complex)
 for i in range(2):
  for j in range(2):
   z[i*(a+b):i*(a+b)+a,j*(a+b):j*(a+b)+a]=x[i*a:(i+1)*a,j*a:(j+1)*a]
   z[i*(a+b)+a:(i+1)*(a+b),j*(a+b)+a:(j+1)*(a+b)]=y[i*b:(i+1)*b,j*b:(j+1)*b]
 return z
def law(x,y):
 a,u=np.linalg.eigh(x);b,v=np.linalg.eigh(y)
 vals=np.log(a[:,None]/b[None,:]).ravel();weights=(a[:,None]*np.abs(adj(u)@v)**2).ravel()
 idx=np.argsort(vals);res=[]
 for i in idx:
  if weights[i]<1e-14:continue
  if res and abs(vals[i]-res[-1][0])<1e-8:res[-1][1]+=float(weights[i])
  else:res.append([float(vals[i]),float(weights[i])])
 return np.array(res)
r=2;rho0,sigma0=density(4),density(4)
p,q=trE(rho0),trE(sigma0);l=pwr(q,-.5)@p@pwr(q,-.5)
_,u=np.linalg.eigh(l);rot=np.kron(u,np.eye(r))
rho0,sigma0=adj(rot)@rho0@rot,adj(rot)@sigma0@rot
p,q=trE(rho0),trE(sigma0);l=pwr(q,-.5)@p@pwr(q,-.5)
assert np.linalg.norm(p@q-q@p)>1e-4
near(l,np.diag(np.diag(l)))
y0=pwr(sigma0,.5)@np.kron(l,np.eye(r))@pwr(sigma0,.5)
delta0=D(rho0,sigma0)-D(p,q);assert delta0>0
score0=tn(rho0-y0)**2/delta0;assert score0<6
th=.02;xi=np.eye(4)/4;rs=rho0-th*xi;ss=sigma0-th*xi
assert min(np.linalg.eigvalsh(rs))>0 and min(np.linalg.eigvalsh(ss))>0
d4=np.diag([-.75,-.25,.25,.75]);r4=np.diag(np.sqrt(1-np.diag(d4)**2));j4=np.diag([1,1,-1,-1])
c=np.array([[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]])/np.sqrt(3)
s4=np.block([[d4,r4@j4],[j4@r4,-d4]])
kh=np.eye(8)/8;h=kh+s4/16;near(s4@s4,np.eye(8));near(trE(h),np.eye(2)/2)
hs=.75*np.log(1.5)+.25*np.log(.5);near(D(h,kh),hs)
a,b=ds(rs,th*h),ds(ss,th*kh);near(trE(a),p);near(trE(b),q)
yb=pwr(b,.5)@np.kron(l,np.eye(6))@pwr(b,.5)
delta=D(a,b)-D(p,q);e=tn(a-yb)
rt,st=ds(rs,th*np.eye(2)/2),ds(ss,th*np.eye(2)/2)
yt=pwr(st,.5)@np.kron(l,np.eye(3))@pwr(st,.5)
dt=D(rt,st)-D(p,q);et=tn(rt-yt)
near(dt,delta-th*hs)
near(et,tn(rs-pwr(ss,.5)@np.kron(l,np.eye(2))@pwr(ss,.5))+th/2*tn(np.eye(2)-l))
near(trE(rt),p);near(trE(st),q)
records=[]
for d in [1,2,3]:
 om=np.eye(d)/d;n=4*d
 v1=np.diag(np.exp(2j*np.pi*np.arange(d)/max(1,d)));v2=np.roll(np.eye(d),1,axis=0)
 block=np.zeros((n,n),complex)
 for t,v in enumerate([np.eye(d),v1,v2,np.eye(d)]):block[t*d:(t+1)*d,t*d:(t+1)*d]=v
 ud=np.kron(c,np.eye(d))@block
 wh=np.block([[np.eye(n),np.zeros((n,n))],[np.zeros((n,n)),adj(ud)@np.kron(j4,np.eye(d))]])
 w=ds(np.eye(4*d),wh);rho=w@np.kron(a,om)@adj(w);sig=np.kron(b,om)
 y=pwr(sig,.5)@np.kron(l,np.eye(6*d))@pwr(sig,.5)
 near(w@sig,sig@w);near(w@np.kron(l,np.eye(6*d)),np.kron(l,np.eye(6*d))@w)
 near(y,np.kron(yb,om));near(trE(rho),p);near(trE(sig),q)
 near(tn(rho-y),e);near(D(rho,sig)-D(p,q),delta)
 near(law(rho,sig),law(a,b));near(law(np.kron(a,om),sig),law(a,b))
 # Explicit actual flag Petz reverse: identity/spectator preparation on
 # the seed, normalized maximally mixed environmental preparation on hard.
 decoded=ds(np.kron(rs,om),th*np.kron(kh,om))
 near(tn(rho-decoded),th/2)
 near(tn(rho-sig),tn(rho0-sigma0)+th/2)
 near(tn(rt-st),tn(rho0-sigma0))
 pin=.5+tn(rho-sig)/4;pout=.5+tn(rt-st)/4
 near(pin-pout,th/8)
 near(tn(np.kron(a-b,om)),tn(a-b))
 # The supported Petz formula on every encoded basis matrix.
 # Kraus operators for the environmental block measurement/channel.
 kraus=[]
 for t in range(d):
  k=np.zeros((3,6*d),complex)
  for s in range(r):k[s,s*d+t]=1
  kraus.append(np.kron(np.eye(2),k))
 for t in range(n):
  k=np.zeros((3,6*d),complex);k[2,r*d+t]=1
  kraus.append(np.kron(np.eye(2),k))
 near(sum(adj(k)@k for k in kraus),np.eye(12*d))
 near(sum(k@rho@adj(k) for k in kraus),rt)
 near(sum(k@sig@adj(k) for k in kraus),st)
 f=pwr(st,-.5)@rt@pwr(st,-.5)
 direct=pwr(sig,.5)@sum(adj(k)@f@k for k in kraus)@pwr(sig,.5)
 near(direct,decoded)
 fy=pwr(st,-.5)@yt@pwr(st,-.5)
 near(pwr(sig,.5)@sum(adj(k)@fy@k for k in kraus)@pwr(sig,.5),y)
 records.append({'d':d,'exact_common_loss':delta,'exact_common_score':e*e/delta,'flag_loss':dt,'flag_score':et*et/dt,'flag_residual':tn(rho-decoded),'one_copy_flag_success_drop':pin-pout})
report={'status':'PASS','scope':'Finite algebra fixtures only; no strict seed or certified toy expander','seed_score':score0,'largest_identity_discrepancy':max(errs),'checks':len(errs),'records':records}
print(json.dumps(report,indent=2))
