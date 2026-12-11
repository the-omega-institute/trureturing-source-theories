#!/usr/bin/env python3
"""Exact rational verification; no solver, build, network or outside writes."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sympy as s

OUT = Path(__file__).resolve().parent
REPO = Path('/Users/macstudio/omega/trureturing-source-theories')
ROOT = Path('/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d')
PIN = 'a36fdd760dba9458bbd39c3771ded76fbad61d3f'
Q = s.Rational
E = s.eye(4)
one = s.ones(4, 1)
L = s.Matrix([[24,-Q(17,2),-7,-Q(17,2)],
 [-Q(17,2),Q(25087,1024),-Q(8191,1024),-8],
 [-7,-Q(8191,1024),23,-Q(8193,1024)],
 [-Q(17,2),-8,-Q(8193,1024),Q(25089,1024)]])
u = s.Matrix([0,1,-2,1])/s.sqrt(6)
U = E-2*u*u.T
X = s.Matrix([[-3,0,1,2]])
zeta = s.Matrix([3,-1,-1,-1])/s.sqrt(12)
h = s.Matrix([0,-1,0,1])/s.sqrt(2)
B = s.Matrix.hstack(zeta,u,h)
J = s.Matrix([[32,-s.sqrt(2),0],[-s.sqrt(2),Q(63,2),s.sqrt(3)/1024],
              [0,s.sqrt(3)/1024,Q(65,2)]])
assert s.simplify(B*J*B.T-L) == s.zeros(4)
assert L*one == s.zeros(4,1)
assert U*one == one and U*E[:,0] == E[:,0] and X*U == X
assert all((U*L*U)[i,j]<0 and L[i,j]<0
           for i in range(4) for j in range(4) if i!=j)
assert all(J[:k,:k].det()>0 for k in (1,2,3))
assert 0<s.sqrt(3)/1024<Q(1,256)
F=s.zeros(6,7)
for j in range(6):
    F[j,:4]=(((-L)**j)*E[:,0]/s.factorial(j)).T
    if j<3: F[j,4+j]=1
D=s.Matrix.hstack(E[:,0]-E[:,3],E[:,2]-E[:,3])
A=(F[:4,:4]*D).row_join(s.Matrix([1,0,0,0])).row_join(s.Matrix([0,0,1,0]))
assert A.det()==-Q(2093347843,131072)
AI=A.inv()
tan=s.zeros(7,4)
tan[:4,:2]=D
tan[4,2]=1
tan[6,3]=1
assert F[:4,:]*tan*AI==s.eye(4)
eps=Q(1,10000)
c=s.symbols('c',real=True)
base=s.Matrix.vstack(E[:,3]-E[:,1],s.Matrix([0,eps,0]))
zref=-AI*(F[:4,:]*base)
z=zref+AI*s.Matrix([0,0,0,64*c])
chord=base+tan*z
ref=chord.subs(c,0)
assert s.simplify(F[:4,:]*chord)==s.Matrix([0,0,0,64*c])
X7=X.row_join(s.zeros(1,3))
aa=X7*tan*AI
a1,a3=aa[1],aa[3]
assert aa[0]==aa[2]==0
assert a1==-Q(12346654699,100480696464)
assert a3==Q(3276800,2093347843)
B0=s.factor((X7*ref)[0]/2)
Bval=s.factor((X7*chord)[0]/2)
assert B0==Q(2009552547934699,2009613929280000)
assert s.simplify(Bval-B0-32*a3*c)==0
k4=s.factor((F[4,:]*ref)[0])
assert k4==-Q(4456982046460854859959799,17262452207687313653760000)
dcrit=abs(k4)/256
KT=-a3*k4
for cv in [Q(0),Q(1,10000),Q(1,5000)]:
    zz=z.subs(c,cv)
    pp=E[:,3]+D*zz[:2,0]
    assert pp[1]==0 and sum(pp)==1 and all(pp[j]>0 for j in (0,2,3))
    assert abs(zz[2])<Q(1,20) and abs(zz[3])<Q(1,10)
    assert all(0<Q(1,40)+sg*zz[2]/2<Q(1,20) for sg in (-1,1))
    assert abs(zz[3]/2)<Q(1,20)
normal=X7-a1*F[1,:]-a3*F[3,:]
r0,s0=normal[0],normal[1]
assert normal==s.Matrix([[r0,s0,r0,r0,0,-a1,0]])
assert r0>0>s0 and a1<0<a3
assert s.factor((r0-s0-eps*a1)/2)==B0
# Independent native absolute supports of each ordered label component.
pairs=[]
for i,j in [(0,0),(0,1),(1,0),(1,1)]:
    qi=s.diag(U if i else E,s.eye(3))
    qj=s.diag(U if j else E,s.eye(3))
    fi,fj=F*qi,F*qj
    if i==0: A1,A3=a1,a3
    elif j==0: A1,A3=Q(50425692175,100471554192),-Q(4849664,2093157379)
    else: A1,A3=-Q(1146675197,12560068626),Q(3145728,2093344771)
    ri=X7-A1*fi[1,:]-A3*fi[3,:]
    rj=-X7+A1*fj[1,:]+A3*fj[3,:]
    hi=max(ri[:4])+eps*max(Q(0),ri[5])
    hj=max(rj[:4])+eps*max(Q(0),rj[5])
    assert hi>0 and hj>0
    bound=s.factor((hi+hj+64*c*abs(A3))/2)
    gaps=[s.factor((Bval-bound).subs(c,cv)) for cv in (Q(0),Q(1,10000))]
    assert all(v>0 for v in gaps) if i or j else all(v==0 for v in gaps)
    pairs.append(dict(pair=('+' if not i else '-')+('+' if not j else '-'),
                      a1=str(A1),a3=str(A3),bound=str(bound),endpoint_gaps=list(map(str,gaps))))
gamma0=min(Q(g) for p in pairs[1:] for g in p['endpoint_gaps'])
assert gamma0==Q(22351293003317541,200324514789859609280000)
# Exact first variation of the alternation equations under quartic forcing.
x=s.symbols('x')
C3=32*x**3-48*x**2+18*x-1
P4=s.expand(x*(x-Q(1,4))*(x-Q(3,4))*(x-1))
assert P4==x**4-2*x**3+Q(19,16)*x**2-Q(3,16)*x
for node in [0,Q(1,4),Q(3,4),1]: assert P4.subs(x,node)==0
assert s.diff(P4,x).subs(x,Q(1,4))==Q(3,32)
assert s.diff(P4,x).subs(x,Q(3,4))==-Q(3,32)
assert s.diff(C3,x,2).subs(x,Q(1,4))==-48
assert s.diff(C3,x,2).subs(x,Q(3,4))==48
assert -s.diff(P4,x).subs(x,Q(1,4))/s.diff(C3,x,2).subs(x,Q(1,4))==Q(1,512)
assert -s.diff(P4,x).subs(x,Q(3,4))/s.diff(C3,x,2).subs(x,Q(3,4))==Q(1,512)
C4=128*x**4-256*x**3+160*x**2-32*x+1
assert s.expand(s.chebyshevt(4,2*x-1)-C4)==0
# Residual comparison gives a quantified quartic/cap-four strict gap.
hrow=F[4,:]*tan*AI
h41,h43=hrow[1],hrow[3]
assert hrow[0]==hrow[2]==0
n4=F[4,:]-h41*F[1,:]-h43*F[3,:]
r4,s4=n4[0],n4[1]
assert n4==s.Matrix([[r4,s4,r4,r4,0,-h41,0]])
assert s.factor(r4-s4-eps*h41)==k4
CC=[abs(r4-eps*h41)/(r0-eps*a1),abs(s4)/(-s0),
    abs(h41)/(-a1),abs(r4-s4)/(r0-s0)]
C=max(CC)
assert C==Q(1146391813892147697399799,212113912588838895616)
p=s.Matrix(s.symbols('p0:4')); v=s.Matrix(s.symbols('v0:4'))
ap,av=s.symbols('ap av')
zz=s.Matrix.vstack(p-v,s.Matrix([0,ap-av,0]))
m,n=sum(p),sum(v)
S=eps*m-ap
Z=p[1]+v[0]+v[2]+v[3]
loss=(r0-eps*a1)*(1-m)-s0*(1-n)-a1*(S+av)+(r0-s0)*Z
quart=(r4-eps*h41)*(1-m)-s4*(1-n)-h41*(S+av)+(r4-s4)*Z
assert s.expand(loss-(2*B0-(X7*zz)[0]+a1*(F[1,:]*zz)[0]+a3*(F[3,:]*zz)[0]))==0
assert s.expand(quart-(k4-(F[4,:]*zz)[0]+h41*(F[1,:]*zz)[0]+h43*(F[3,:]*zz)[0]))==0
assert abs(k4)/(4*C)>gamma0
# Source bytes are compared with the requested Git object, not just labelled.
env=dict(os.environ,GIT_NO_LAZY_FETCH='1',GIT_OPTIONAL_LOCKS='0')
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=REPO,env=env,text=True).strip()
repo_paths=[
 'docs/develop/theory/ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION.md',
 'docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION.md',
 'docs/develop/theory/VANISHING_CENTER_MASS_STAR_TRANSPORT.md',
 'docs/develop/four-vertex-exact-positivity-face-20261211/author/proof.txt',
 'docs/develop/four-vertex-exact-positivity-face-20261211/audit.txt']
sources=[]
for rel in repo_paths:
    blob=subprocess.check_output(['git','show',f'{PIN}:{rel}'],cwd=REPO,env=env)
    assert (REPO/rel).read_bytes()==blob
    sources.append(dict(path=str(REPO/rel),sha256=hashlib.sha256(blob).hexdigest(),pinned_object_match=True))
for rel in [
 'crossdomain-next-dec11/heat/proof.txt',
 'next-original-wave-dec11/kron-centered-transport/proof.txt',
 'next-original-wave-dec11/delivery-kron-cubic/manuscript.txt']:
    pp=ROOT/rel
    sources.append(dict(path=str(pp),sha256=hashlib.sha256(pp.read_bytes()).hexdigest()))
goal=json.loads((ROOT/'goal.json').read_text())
focus=goal['original_problem_decisive_tests_and_transfers_20261126']['directions'][3]
record=dict(status='all exact assertions passed',pin=PIN,observed_checkout_head=head,focus=focus,sources=sources,
 determinant=str(A.det()),zref=list(map(str,zref)),B0=str(B0),c_slope=str(32*a3),
 k4=str(k4),quartic_saturation_threshold=str(dcrit),T_correction=str(KT),
 h41=str(h41),h43=str(h43),r4=str(r4),s4=str(s4),comparison_C=str(C),
 comparison_C_candidates=list(map(str,CC)),mixed_gap_gamma0=str(gamma0),
 components=pairs,scope='exact rational premises and polynomial first variations; analytic proof in proof.txt; no heat root numerics, Lean, independent audit or external writes')
(OUT/'verification.json').write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({k:record[k] for k in ['status','pin','B0','c_slope','k4','quartic_saturation_threshold','T_correction','comparison_C','mixed_gap_gamma0']},indent=2))
