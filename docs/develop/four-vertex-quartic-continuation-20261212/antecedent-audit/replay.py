#!/usr/bin/env python3
"""Independent exact audit premises. Writes only beside this script; no builds."""
import hashlib
import itertools
import json
import os
from pathlib import Path
import subprocess
import sympy as S

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / 'four-vertex-mass-windows'
REPO = Path('/Users/macstudio/omega/trureturing-source-theories')
PIN = 'a36fdd760dba9458bbd39c3771ded76fbad61d3f'
Q = S.Rational
I = S.eye(4)
one = S.ones(4, 1)
raw = S.Matrix([[-3, 0, 1, 2, 0, 0, 0]])
eps = Q(1, 10000)
L = S.zeros(4)
for a, b, w in [(0, 1, Q(17, 2)), (0, 2, 7), (0, 3, Q(17, 2)),
                (1, 2, Q(8191, 1024)), (1, 3, 8), (2, 3, Q(8193, 1024))]:
    L[a, b] = L[b, a] = -w
    L[a, a] += w
    L[b, b] += w
u = S.Matrix([0, 1, -2, 1])
U = I - u * u.T / 3
assert U * one == one and U * I[:, 0] == I[:, 0]
assert raw[:, :4] * U == raw[:, :4]
Lm = U * L * U
assert L * one == S.zeros(4, 1) and Lm * one == S.zeros(4, 1)
assert all(A[i, j] < 0 for A in [L, Lm] for i in range(4) for j in range(4) if i != j)
B = S.Matrix.hstack(S.Matrix([3, -1, -1, -1]) / S.sqrt(12),
                    u / S.sqrt(6), S.Matrix([0, -1, 0, 1]) / S.sqrt(2))
Jc = S.simplify(B.T * L * B)
assert Jc == S.Matrix([[32, -S.sqrt(2), 0], [-S.sqrt(2), Q(63, 2), S.sqrt(3)/1024],
                      [0, S.sqrt(3)/1024, Q(65, 2)]])
assert all(Jc[:i, :i].det() > 0 for i in [1, 2, 3])

# Jets in complete native coordinates, with ordinary Taylor normalization.
F = S.zeros(6, 7)
for j in range(6):
    F[j, :4] = (I[:, 0].T * (-L)**j) / S.factorial(j)
    if j < 3:
        F[j, 4+j] = 1
V = S.zeros(7, 4)
V[:4, 0] = I[:, 0] - I[:, 3]
V[:4, 1] = I[:, 2] - I[:, 3]
V[4, 2] = V[6, 3] = 1
base = S.Matrix([0, -1, 0, 1, 0, eps, 0])
A = F[:4, :] * V
assert A.det() == -Q(2093347843, 131072)
W = V * A.inv()
assert F[:4, :] * W == S.eye(4)
assert W[:, 0] == S.eye(7)[:, 4] and W[:, 2] == S.eye(7)[:, 6]
zref = -A.inv() * F[:4, :] * base
ref = base + V * zref
assert F[:4, :] * ref == S.zeros(4, 1)
c = S.symbols('c', real=True)
zc = zref + A.inv() * S.Matrix([0, 0, 0, 64*c])
chord = base + V * zc
assert F[:4, :] * chord == S.Matrix([0, 0, 0, 64*c])
a = raw * W
a1, a3 = a[1], a[3]
assert a == S.Matrix([[0, -Q(12346654699, 100480696464), 0, Q(3276800, 2093347843)]])
B0 = (raw * ref)[0] / 2
k4 = (F[4, :] * ref)[0]
h4 = F[4, :] * W
h41, h43 = h4[1], h4[3]
assert h4[0] == h4[2] == 0
assert B0 == Q(2009552547934699, 2009613929280000)
assert k4 == -Q(4456982046460854859959799, 17262452207687313653760000)
K = -a3*k4
d4 = abs(k4)/256
assert K == Q(4456982046460854859959799, 11027928800614265764026777600)
assert d4 == Q(4456982046460854859959799, 4419187765167952295362560000)
assert S.simplify((raw*chord)[0]/2 - B0 - 32*a3*c) == 0
margins = []
for cv in [Q(0), Q(1,10000), Q(1,5000)]:
    zz = zc.subs(c, cv)
    pp = I[:,3] + V[:4,:] * zz
    assert pp[1] == 0 and sum(pp) == 1
    vals = [pp[j] for j in [0,2,3]] + [Q(1,20)-abs(zz[2]), Q(1,10)-abs(zz[3])]
    assert all(v > 0 for v in vals)
    margins.append({'c': str(cv), 'minimum_stated_slack': str(min(vals))})

# Enumerate absolute native endpoint vertices rather than importing dual support code.
vertices = [S.zeros(7,1)]
for j, d0, d1, d2 in itertools.product(range(4), [0,Q(1,20)], [0,eps], [-Q(1,20),Q(1,20)]):
    vertices.append(S.Matrix.vstack(I[:,j], S.Matrix([d0,d1,d2])))
def support(row):
    return max((row*v)[0] for v in vertices)
component_duals = [('++', I, I, a1, a3), ('+-', I, U, a1, a3),
    ('-+', U, I, Q(50425692175,100471554192), -Q(4849664,2093157379)),
    ('--', U, U, -Q(1146675197,12560068626), Q(3145728,2093344771))]
components = []
gaps = []
for name, qi, qj, b1, b3 in component_duals:
    fi = F * S.diag(qi, S.eye(3))
    fj = F * S.diag(qj, S.eye(3))
    hi = support(raw-b1*fi[1,:]-b3*fi[3,:])
    hj = support(-raw+b1*fj[1,:]+b3*fj[3,:])
    assert hi > 0 and hj > 0
    value = S.factor((hi+hj+64*c*abs(b3))/2)
    gap = [S.factor((B0+32*a3*c-value).subs(c,v)) for v in [0,Q(1,10000)]]
    assert all(g > 0 for g in gap) if name != '++' else gap == [0,0]
    if name != '++':
        gaps += gap
    components.append({'component': name, 'bound': str(value), 'gaps': list(map(str,gap))})
gamma0 = min(gaps)
assert gamma0 == Q(22351293003317541,200324514789859609280000)

# Independently solve the complete six-equation linearization.
x = S.symbols('x')
q = S.symbols('q0:4')
s1, s2 = S.symbols('s1 s2')
p = sum(q[j]*x**j for j in range(4))
eq = S.Matrix([p.subs(x,0)+1, p.subs(x,s1)-1, p.subs(x,s2)+1,
               p.subs(x,1)-1, S.diff(p,x).subs(x,s1), S.diff(p,x).subs(x,s2)])
point = dict(zip(q,[-1,18,-48,32])) | {s1:Q(1,4),s2:Q(3,4)}
Jac = eq.jacobian(list(q)+[s1,s2]).subs(point)
forcing = S.Matrix([0,Q(1,4)**4,Q(3,4)**4,1,4*Q(1,4)**3,4*Q(3,4)**3])
variation = -Jac.inv()*forcing
assert variation == S.Matrix([0,-Q(3,16),Q(19,16),-2,Q(1,512),Q(1,512)])
assert Jac.det() != 0
quartic_nodes = [0,(2-S.sqrt(2))/4,Q(1,2),(2+S.sqrt(2))/4,1]
weights = [S.simplify(1/S.prod(si-sj for j,sj in enumerate(quartic_nodes) if j != i))
           for i,si in enumerate(quartic_nodes)]
assert S.simplify(sum(abs(w) for w in weights)) == 128
assert S.expand(S.chebyshevt(4,2*x-1)) == 128*x**4-256*x**3+160*x**2-32*x+1

# Native slack identities and the uniform explicit quartic deficit.
n0 = raw-a1*F[1,:]-a3*F[3,:]
r, s = n0[0], n0[1]
assert n0 == S.Matrix([[r,s,r,r,0,-a1,0]])
n4 = F[4,:]-h41*F[1,:]-h43*F[3,:]
r4,s4 = n4[0],n4[1]
assert n4 == S.Matrix([[r4,s4,r4,r4,0,-h41,0]])
assert r > 0 > s and a1 < 0 < a3
assert r-s-eps*a1 == 2*B0 and r4-s4-eps*h41 == k4
CF = max(abs(r4-eps*h41)/(r-eps*a1), abs(s4)/(-s),
         abs(h41)/(-a1), abs(r4-s4)/(r-s))
assert CF == Q(1146391813892147697399799,212113912588838895616)
pv = S.Matrix(S.symbols('p0:4')); vv = S.Matrix(S.symbols('v0:4'))
ap,av = S.symbols('ap av')
z = S.Matrix.vstack(pv-vv,S.Matrix([0,ap-av,0]))
m,n = sum(pv),sum(vv)
sl = eps*m-ap+av
zz = pv[1]+vv[0]+vv[2]+vv[3]
loss = (r-eps*a1)*(1-m)-s*(1-n)-a1*sl+(r-s)*zz
excess = (r4-eps*h41)*(1-m)-s4*(1-n)-h41*sl+(r4-s4)*zz
assert S.expand(loss-(2*B0-(raw*z)[0]+a1*(F[1,:]*z)[0]+a3*(F[3,:]*z)[0])) == 0
assert S.expand(excess-(k4-(F[4,:]*z)[0]+h41*(F[1,:]*z)[0]+h43*(F[3,:]*z)[0])) == 0
assert abs(k4)/(4*CF) > gamma0
cap3gap = 32*a3*(Q(1,5000)-Q(1,10000))
assert cap3gap == Q(262144,52333696075)
assert (F[3:6,:4]*S.Matrix.hstack(I[:,0]-I[:,3],I[:,1]-I[:,3],I[:,2]-I[:,3])).det() != 0

# Only immutable Git reads; the shared checkout's live HEAD is immaterial.
env = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0')
paths = ['docs/develop/theory/ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION.md',
    'docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION.md',
    'docs/develop/theory/FOUR_VERTEX_BOUNDARY_CONTROL_MASS_WINDOWS.md',
    'docs/develop/theory/VANISHING_CENTER_MASS_STAR_TRANSPORT.md',
    'docs/develop/four-vertex-exact-positivity-face-20261211/author/proof.txt',
    'docs/develop/four-vertex-exact-positivity-face-20261211/audit.txt']
receipts = []
for rel in paths:
    blob = subprocess.check_output(['git','show',PIN+':'+rel],cwd=REPO,env=env)
    receipts.append({'path':rel,'sha256':hashlib.sha256(blob).hexdigest(),'bytes':len(blob)})
inputs = [{'path':str(SOURCE/name),'sha256':hashlib.sha256((SOURCE/name).read_bytes()).hexdigest()}
          for name in ['brief.txt','proof.txt','verify_exact.py','verification.json']]
exact = {'B0':B0,'a1':a1,'a3':a3,'b':32*a3,'k4':k4,'K':K,'d4':d4,
         'h41':h41,'h43':h43,'r':r,'s':s,'r4':r4,'s4':s4,'C_F':CF,
         'gamma0':gamma0,'cap3_gap_star':cap3gap,'contact_jacobian_det':Jac.det()}
record = {'status':'all independent exact assertions passed','pin':PIN,
    'constants':{k:{'exact':str(v),'decimal':str(S.N(v,24))} for k,v in exact.items()},
    'zref':list(map(str,zref)), 'closed_window_margins':margins,
    'quartic_forcing_variation':list(map(str,variation)),
    'quartic_extraction_weights':list(map(str,weights)),
    'native_component_bounds':components,'pinned_sources':receipts,'audited_inputs':inputs,
    'limits':'Exact finite algebra only; continuum, uniformity and causal arguments are proved in audit.txt. No numerical horizon certification.'}
(HERE/'verification.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'status':record['status'],'constants':record['constants']},indent=2))
