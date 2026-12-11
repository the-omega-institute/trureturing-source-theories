#!/usr/bin/env python3
"""Offline exact premises. Python + SymPy; no writes, heat-root fits or network.
Optional --source-root ROOT also checks immutable prior bytes and virtual capacity.
Analytic IFT, continuum norm and statistical assertions are proved in the append.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sympy as S

Q = S.Rational
L = S.Matrix([[24,-Q(17,2),-7,-Q(17,2)],
 [-Q(17,2),Q(25087,1024),-Q(8191,1024),-8],
 [-7,-Q(8191,1024),23,-Q(8193,1024)],
 [-Q(17,2),-8,-Q(8193,1024),Q(25089,1024)]])
e = S.eye(4)
x = S.Matrix([[-3,0,1,2]])
eps = Q(1,10000)
b = [((-L)**j)[0,:]/S.factorial(j) for j in range(6)]
A = S.Matrix([[v[0]-v[3],v[2]-v[3],int(j==0),int(j==2)]
              for j,v in enumerate(b[:4])])
A5 = S.Matrix([[v[0]-v[3],v[2]-v[3],int(j==0),int(j==1),int(j==2)]
               for j,v in enumerate(b[:5])])
assert A.det() == -Q(2093347843,131072)
assert A5.det() == -Q(1146391813892147697399799,108086391056891904)
a = S.Matrix([[-5,-1,0,0]])*A.inv()
a1,a3 = a[1],a[3]
assert a == S.Matrix([[0,-Q(12346654699,100480696464),0,Q(3276800,2093347843)]])
hrow = S.Matrix([[b[4][0]-b[4][3],b[4][2]-b[4][3],0,0]])*A.inv()
h,h43 = hrow[1],hrow[3]
assert hrow == S.Matrix([[0,Q(1146391813892147697399799,1726245220768731365376),0,-Q(3269107463694429,274379288477696)]])
beta = S.Matrix([[-5,-1,0,0,0]])*A5.inv()
assert beta == S.Matrix([[0,0,0,a3-a1*h43/h,a1/h]])
u,c,s = S.symbols('u c s', real=True)
base = S.Matrix([v[3]-v[1] for v in b[:4]])
z = -A.inv()*(base+S.Matrix([0,eps-u,0,0]))
z0,z2,D0,D2 = z
assert z0 == Q(224231427,669871309760000)-Q(3173351427,66987130976)*u
assert z2 == Q(119399219197,2009613929280000)+Q(72293580803,200961392928)*u
assert D0 == -z0
assert D2 == -Q(84609066084987,54875857695539200)+Q(1086730885404675,137189644238848)*u
k4 = (b[4][3]-b[4][1]+(b[4][0]-b[4][3])*z0+(b[4][2]-b[4][3])*z2).subs(u,0)
assert k4 == -Q(4456982046460854859959799,17262452207687313653760000)
assert S.expand(b[4][3]-b[4][1]+(b[4][0]-b[4][3])*z0+(b[4][2]-b[4][3])*z2) == k4+h*u
B0 = ((2-5*z0-z2)/2).subs(u,0)
assert B0 == Q(2009552547934699,2009613929280000)
assert S.expand((2-5*z0-z2)/2) == B0+a1*u/2
us = S.solve(z0,u)[0]
assert us == Q(24914603,3525946030000)
assert 0 < us < eps
for end in (0,us):
    zz = [t.subs(u,end) for t in z]
    assert zz[0]>=0 and zz[1]>0 and 1-zz[0]-zz[1]>0
    assert abs(zz[2])<Q(1,20) and abs(zz[3])<Q(1,10)
    assert eps/2-abs(eps-end)/2>=0
    assert eps/2+abs(eps-end)/2<=eps
assert z0.subs(u,0)>0 and z0.subs(u,us)==0
rrow = x-a1*b[1]-a3*b[3]
r = rrow[0]
assert rrow == S.Matrix([[r,-3*r,r,r]])
assert r == Q(2093271043,4186695686)
r4row = b[4]-h*b[1]-h43*b[3]
r4 = r4row[0]
assert r4row == S.Matrix([[r4,-3*r4,r4,r4]])
assert r4 == -Q(3448531492259069961,71926884198697140224)
rp = (x-beta[3]*b[3]-beta[4]*b[4])[0]
assert x-beta[3]*b[3]-beta[4]*b[4] == S.Matrix([[rp,-3*rp,rp,rp]])
assert rp == r-a1*r4/h and rp > Q(49,100)
assert abs(a1*r4/h)<Q(1,1000)
CF = h/(-a1)
assert CF == Q(1146391813892147697399799,212113912588838895616)
ratios = [abs(r4-eps*h)/(r-eps*a1),abs(-3*r4)/(3*r),h/(-a1),abs(4*r4)/(4*r)]
assert max(ratios)==CF
# Independent coefficient replay of both native slack identities (31).
p = S.Matrix(S.symbols('p0:4')); v = S.Matrix(S.symbols('v0:4'))
aa,bb = S.symbols('aa bb'); m,n = sum(p),sum(v)
ell1 = (b[1]*(p-v))[0]+aa-bb
ell3 = (b[3]*(p-v))[0]; ell4=(b[4]*(p-v))[0]
Z = p[1]+v[0]+v[2]+v[3]; slack=eps*m-aa
assert S.expand(2*B0-(x*(p-v))[0]+a1*ell1+a3*ell3-((r-eps*a1)*(1-m)+3*r*(1-n)-a1*(slack+bb)+4*r*Z))==0
assert S.expand(k4-ell4+h*ell1+h43*ell3-((r4-eps*h)*(1-m)+3*r4*(1-n)-h*(slack+bb)+4*r4*Z))==0
# Evaluate actual native supports, retaining positivity BEFORE reflection.
U = e-S.Matrix([0,1,-2,1])*S.Matrix([[0,1,-2,1]])/3
assert L*S.ones(4,1)==S.zeros(4,1)
assert all((U*L*U)[i,j]<0 and L[i,j]<0 for i in range(4) for j in range(4) if i!=j)
dual = [(a1,a3),(a1,a3),(Q(50425692175,100471554192),-Q(4849664,2093157379)),(-Q(1146675197,12560068626),Q(3145728,2093344771))]
expected = [B0+32*a3*c,(100663296000000*c+1339705814174699)/S.Integer(2009613929280000),(5959267123200*c+53589755728487)/S.Integer(80377243353600),(12079595520000*c+251193671835197)/S.Integer(251201372520000)]
bounds=[]
for (Qi,Qj),(A1,A3),want in zip([(e,e),(e,U),(U,e),(U,U)],dual,expected):
    hi=x-A1*b[1]*Qi-A3*b[3]*Qi
    lo=-x+A1*b[1]*Qj+A3*b[3]*Qj
    sh=max(hi)+eps*max(-A1,0); sl=max(lo)+eps*max(A1,0)
    assert sh>0 and sl>0
    got=(sh+sl+64*c*abs(A3))/2
    assert S.expand(got-want)==0
    bounds.append(got)
gamma=min((bounds[0]-bb).subs(c,cc) for bb in bounds[1:] for cc in (0,Q(1,10000)))
assert gamma==Q(22351293003317541,200324514789859609280000)
um=2*gamma/(-a1)
assert um==Q(67053879009952623,36922578647848898470000) and 0<um<us
d4=-k4/256; ds=(-k4-h*us)/256; dm=(-k4-h*um)/256
assert ds==Q(2303346771004751875,2326091195337374957568)
assert 0<ds<dm<d4 and -k4/(4*CF)>gamma
# Polynomial and complete contact Jacobian checks.
C3=S.expand(S.chebyshevt(3,2*s-1)); nodes3=[0,Q(1,4),Q(3,4),1]
V3=S.Matrix([[t**j for j in range(4)] for t in nodes3])
assert S.simplify(V3.det()*S.prod(S.diff(C3,s,2).subs(s,t) for t in nodes3[1:3])) == -Q(81,2)
P=S.prod(s-t for t in nodes3)
assert S.expand(P)==s**4-2*s**3+Q(19,16)*s**2-Q(3,16)*s
assert all(S.simplify(-S.diff(P,s).subs(s,t)/S.diff(C3,s,2).subs(s,t))==Q(1,512) for t in nodes3[1:3])
assert -a3*k4==Q(4456982046460854859959799,11027928800614265764026777600)
assert 32*a3/Q(10000)==Q(262144,52333696075)
P5=-S.expand(S.chebyshevt(4,2*s-1))
assert P5==-128*s**4+256*s**3-160*s**2+32*s-1
nodes5=[0,(1-1/S.sqrt(2))/2,Q(1,2),(1+1/S.sqrt(2))/2,1]
V5=S.Matrix([[t**j for j in range(5)] for t in nodes5])
w=V5.inv()[4,:].applyfunc(S.simplify)
assert w==S.Matrix([[16,-32,32,-32,16]]) and sum(abs(t) for t in w)==128
assert [S.simplify(P5.subs(s,t)) for t in nodes5]==[-1,1,-1,1,-1]
assert all(S.simplify(S.diff(P5,s).subs(s,t))==0 for t in nodes5[1:4])
second=[S.simplify(S.diff(P5,s,2).subs(s,t)) for t in nodes5[1:4]]
assert second==[-128,64,-128]
assert S.simplify(V5.det()*S.prod(second))==256*S.sqrt(2)
assert [S.sign(a1*t/h) for t in w]==[-1,1,-1,1,-1]
out={"arithmetic":"PASS","det_A5":str(A5.det()),"beta":list(map(str,beta)),"u_star":str(us),"u_mix":str(um),"d_star":str(ds),"d_mix":str(dm),"d4":str(d4),"r_prime":str(rp),"quartic_weights":list(map(str,w)),"gamma0":str(gamma)}
ap=argparse.ArgumentParser(); ap.add_argument('--source-root',type=Path); args=ap.parse_args()
if args.source_root:
    pin='1cfb207a24cbc172890aef5009f46c164ccecaff'
    paths=['docs/develop/theory/FOUR_VERTEX_BOUNDARY_CONTROL_MASS_WINDOWS.md','docs/develop/theory/ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION.md','docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION.md','docs/develop/four-vertex-exact-positivity-face-20261211/author/proof.txt','docs/develop/four-vertex-exact-positivity-face-20261211/audit.txt','scripts/theory_capacity.py']
    env=dict(os.environ,GIT_NO_LAZY_FETCH='1',GIT_OPTIONAL_LOCKS='0')
    hashes={}
    for path in paths:
        raw=subprocess.check_output(['git','-C',str(args.source_root),'show',pin+':'+path],env=env)
        assert raw==(args.source_root/path).read_bytes(),path
        hashes[path]=hashlib.sha256(raw).hexdigest()
    prior=(args.source_root/paths[0]).read_bytes()
    append=Path(__file__).with_name('theory-append.md').read_bytes()
    anchor='## 追加锚（本行以下为增补区）'.encode()
    assert prior.rstrip().endswith(anchor) and append.lstrip().startswith(b'## 23.')
    joined=prior+append
    assert joined[:len(prior)]==prior and append.rstrip().endswith(anchor)
    lines=lambda raw:raw.count(b'\n')+int(bool(raw) and not raw.endswith(b'\n'))
    assert lines(joined)<=5000
    out['source']={'pin':pin,'sha256':hashes,'prior_bytes':len(prior),'prior_lines':lines(prior),'append_bytes':len(append),'append_lines':lines(append),'virtual_lines':lines(joined),'capacity':5000,'prior_prefix_unchanged':True}
print(json.dumps(out,indent=2))
