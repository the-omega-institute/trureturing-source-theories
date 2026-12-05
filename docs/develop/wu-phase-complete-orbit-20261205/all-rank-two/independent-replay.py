#!/usr/bin/env python3
"""Independent exact audit. No repository writes, builds, sampling proof, or Lean.

Run from this directory: PYTHONDONTWRITEBYTECODE=1 python3 -B replay.py
Pinned manuscript excerpts and arithmetic output are worker-owned evidence.
"""
from pathlib import Path
from fractions import Fraction as Q
import hashlib
import html
import os
import re
import subprocess
import sympy as S

HERE = Path(__file__).resolve().parent
THEORY = Path('/Users/macstudio/omega/trureturing-source-theories')
PIN = '421d8ffe00c880fb37aded0665bc8961088cc540'
ENV = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0',
           PYTHONDONTWRITEBYTECODE='1')
R = S.Rational


def git(*args):
    return subprocess.check_output(['git', *args], cwd=THEORY, env=ENV)


assert git('rev-parse', PIN+'^{commit}').decode().strip() == PIN
print('Immutable Theory pin:', PIN)
print('Observed mutable checkout HEAD:', git('rev-parse', 'HEAD').decode().strip())
prefix = 'docs/develop/theory/ContextualSpacetimeQuantum/'
volumes = {}
digests = {}
for name in ['WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md',
             'WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md',
             'WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md']:
    data = git('show', PIN+':'+prefix+name)
    volumes[name] = data.decode()
    digests[name] = hashlib.sha256(data).hexdigest()
    print('Pinned blob SHA256:', name, digests[name])

sections = [('WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md',
             ['40.1', '40.2', '40.3', '40.4', '42.1', '42.2', '43', '44']),
            ('WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md',
             ['109', '118']),
            ('WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md', ['2'])]
snapshot = ['Immutable source commit '+PIN+'\n']
for name, numbers in sections:
    text = volumes[name]
    for number in numbers:
        marker = '## '+number+'. '
        begin = text.index(marker)
        end = text.find('\n## ', begin+len(marker))
        if end < 0:
            end = len(text)
        snapshot.append('\nSOURCE '+name+' SHA256 '+digests[name]+'\n'+text[begin:end])
(HERE/'pinned-sections.txt').write_text('\n'.join(snapshot))

for name in ['proof.txt', 'all-rank-two.txt']:
    p = HERE.parent/'paired-rank-two-frontier'/name
    print('Reviewed proof SHA256:', name, hashlib.sha256(p.read_bytes()).hexdigest())

# Literal signed jumps, including the physical occupation-preserving swap.
e = S.Matrix([[0, 1], [0, 0]])
z = S.diag(1, -1)
I2 = S.eye(2)
jw, jc = S.kronecker_product(e, I2), S.kronecker_product(z, e)
swap = S.Matrix([[1, 0, 0, 0], [0, 0, 1, 0],
                 [0, 1, 0, 0], [0, 0, 0, -1]])
assert swap*jw*swap.H == S.kronecker_product(z, e)
assert swap*jc*swap.H == S.kronecker_product(e, I2)
assert swap*(jc*jc.H)*swap.H == S.kronecker_product(e*e.H, I2)
assert jw*jw.H+jw.H*jw == S.eye(4)
assert jc*jc.H+jc.H*jc == S.eye(4)
assert jw*jc+jc*jw == S.zeros(4)
assert jw.H*jc+jc*jw.H == S.zeros(4)
print('PASS literal CAR jumps and fermionic swap preserve actual cold q')

abs2 = lambda x: S.expand(x*S.conjugate(x))
values = []
for label in 'abcdxyzt':
    real, imag = S.symbols(label+'_re '+label+'_im', real=True)
    values.append(real+S.I*imag)
a, b, c, d, x, y, zz, t = values
u, vv = S.Matrix(values[:4]), S.Matrix(values[4:])
amplitudes = [(u.H*jw*vv)[0], (vv.H*jw*u)[0],
              (u.H*jc*vv)[0], (vv.H*jc*u)[0]]
total = sum(abs2(h) for h in amplitudes)
squares = (abs2(a*t-d*x-b*zz+c*y)
           +abs2(S.conjugate(a)*x+S.conjugate(d)*t)
           +abs2(S.conjugate(b)*y+S.conjugate(c)*zz))
assert S.expand((u.H*u)[0]*(vv.H*vv)[0]-total-squares) == 0
print('PASS all-complex transition: full 16-real-variable polynomial = three squares')

# Derive the directed cost directly from the physical generator expansion.
ri, rj, odds = S.symbols('ri rj odds', real=True)
raw = odds**3*ri**3+rj**3-odds**2*ri**2*rj-odds*ri*rj**2
assert S.expand(raw-(odds*ri-rj)**2*(odds*ri+rj)) == 0
k = lambda u, v: S.expand((2*u-v)**2*(2*u+v))
r = S.Symbol('r', positive=True)
T = r**3+1
roots = [r, S.Integer(1), S.Integer(0), S.Integer(0)]
W = S.Matrix(4, 4, lambda i, j: S.Symbol('W%d%d' % (i+1, j+1)))
degrees = [sum(W[i,j]+W[j,i] for j in range(4)) for i in range(4)]
warm_raw = sum(k(roots[i], roots[j])*W[i,j] for i in range(4) for j in range(4))
warm = warm_raw/(4*T)
w = (r**3*sum(W[0,j] for j in range(4))+sum(W[1,j] for j in range(4)))/T
Scross = W[0,1]+W[1,0]
m = k(1,r)/(4*T)
gamma, f, v = R(9,4*4097), R(765,1456), R(19,20)
af = 4*f
Ac = 256*r*r+16*r
Dc = 4*gamma*Ac
mu = [v*k(1,r)-af+Dc, S.Integer(0), S.Integer(0), S.Integer(0)]
cost = S.Matrix(4,4,lambda i,j:
    v*k(roots[i],roots[j])-af*roots[i]**3
    +(Dc if (i,j) in [(0,1),(1,0)] else 0))
slacks = S.Matrix(4,4,lambda i,j: S.factor(cost[i,j]-mu[i]-mu[j]))
assert slacks[1,0] == 0
assert all(slacks[i,j] == 0 for i in [2,3] for j in [2,3])
assert S.expand(slacks[0,0]-((3*v-af)*r**3-2*mu[0])) == 0
assert slacks[1,1] == 3*v-af
assert S.expand(slacks[0,1]-(r-1)*(v*(7*r*r+5*r+7)-af*(r*r+r+1))) == 0
for j in [2,3]:
    assert S.expand(slacks[0,j]-((8*v-af)*r**3-mu[0])) == 0
    assert slacks[1,j] == 8*v-af
    assert S.expand(slacks[j,0]-(v*r**3-mu[0])) == 0
    assert slacks[j,1] == v
weighted_slack = sum(slacks[i,j]*W[i,j] for i in range(4) for j in range(4))
assert S.expand(sum(cost[i,j]*W[i,j] for i in range(4) for j in range(4))
                -weighted_slack-sum(mu[i]*degrees[i] for i in range(4))) == 0
certificate = 4*T*(v*(warm-m)-f*(w-1/T)-gamma*Ac*(1-Scross)/T)
assert S.cancel(certificate-weighted_slack-mu[0]*(degrees[0]-1)) == 0

# Exact uniform bounds on every slack, including both closed endpoints.
lo, hi = R(7,4), R(7,3)
assert S.factor(S.diff(k(1,r),r)) == (r-2)*(3*r+2)
assert k(1,lo) == R(15,64) < R(13,27) == k(1,hi)
assert S.diff(Dc,r) == gamma*(2048*r+64)
assert Dc.subs(r,hi) == R(12880,4097)
mu_upper = v*R(13,27)-af+R(12880,4097)
assert mu_upper < R(7,4)
assert 3*v-af > R(7,10)
assert lo**3 > 5
assert R(7,10)*5-2*R(7,4) == 0  # both previous estimates are strict
assert 5*v > af
assert (8*v-af)*5-R(7,4) > 0
assert v*5-R(7,4) > 0
print('PASS adjusted degree certificate: only zero cells are 21 and the null block')
print('Uniform mu1 upper bound =', mu_upper, '<7/4; 3v-af =', 3*v-af, '>7/10')

# Independent second dual certificate for Ew >= m within the closed band.
nu = [k(1,r), 0, 0, 0]
plain_slacks = S.Matrix(4,4,lambda i,j:k(roots[i],roots[j])-nu[i]-nu[j])
assert plain_slacks[1,0] == 0
assert S.factor(plain_slacks[0,1]) == (r-1)*(7*r*r+5*r+7)
assert 3*5-2*R(13,27)>0 and 5-R(13,27)>0
assert 8*5-R(13,27)>0
assert S.expand(warm_raw-k(1,r)
    -sum(plain_slacks[i,j]*W[i,j] for i in range(4) for j in range(4))
    -k(1,r)*(degrees[0]-1)) == 0
print('PASS independent unadjusted dual certificate Ew >= k(1,r)/(4T)')

# Independent replay of the two thermal identities and its original excess B.
k2 = S.Matrix(4,4,lambda i,j:k(roots[i],roots[j]).subs(r,2))
assert k2 == S.Matrix([[24,45,64,64],[0,3,8,8],[8,1,0,0],[8,1,0,0]])
e36 = sum(k2[i,j]*W[i,j] for i in range(4) for j in range(4))
rhs1 = (8*W[0,0]+45*W[0,1]+56*(W[0,2]+W[0,3])
        +W[1,1]+7*(W[1,2]+W[1,3]))
rhs2 = (24*W[0,1]+40*(W[0,2]+W[0,3])+6*W[1,1]
        +8*(W[1,2]+W[1,3])+8*(W[2,0]+W[3,0])+4*(W[2,1]+W[3,1]))
assert S.expand(e36+9*Scross-8*degrees[0]-degrees[1]-rhs1) == 0
assert S.expand(e36-27*(w.subs(r,2)-R(1,9))-rhs2-3*(1-degrees[1])) == 0
assert 1-R(4,3)*f-R(1408,3)*gamma == R(62189,1491308)>0
print('PASS thermal W1, W2, signed W3 consequence and B=62189/1491308>0')

# Cold support weights, diagonal Jensen square, entropy cancellation.
weights = S.Matrix(2,2,lambda i,j:256*roots[i]**2*roots[j]+16*roots[i]*roots[j]**2)
assert weights == S.Matrix([[272*r**3,256*r*r+16*r],
                            [256*r+16*r*r,272]])
assert S.factor(weights[0,1]-weights[1,0]) == 240*r*(r-1)
q1, q2, q = S.symbols('q1 q2 q', real=True)
physical_q = (r**3*q1+q2)/T
assert S.cancel(physical_q*(1-physical_q)
    -(r**3*q1*(1-q1)+q2*(1-q2))/T-r**3*(q1-q2)**2/T**2) == 0
assert S.expand(1+4095*q-272*q*(1-q)-(1+3823*q+272*q*q)) == 0
lam = R(352,91)
assert 4*f/gamma-3823 == lam
assert R(9,28)-R(255,1456) == R(213,1456)>0
theta, hstar = R(71,156), R(9477,1136000)
assert 1-R(255,1456)/R(9,28) == theta
print('PASS physical cold weights and Jensen square; alpha(2)-alpha(16)=213/(1456 log2)>0')

# Complete-square lower bound, using only log2 > 2/3 and log(1+x) < x.
lower_c0 = gamma-R(3,2)*R(255,1456)/4096
lower_Fmin = lower_c0-gamma*lam**2/1088
assert lower_c0 == R(23702787,48867180544)
assert lower_Fmin == R(36097261857,75597528301568)>R(19,40000)
assert lam/544 == R(11,1547)
print('PASS exact F floor:',lower_Fmin,'>19/40000; rational excess =',lower_Fmin-R(19,40000))

# Rank-one check independent of the inherited high-purity theorem.
# The warm pure deficit is >= 1/4-alpha*log(9/8)+(1/4-f)w+(3/2)w^2.
rank_one_warm_floor = R(1,4)-R(3,2)*R(255,1456)/8-(f-R(1,4))**2/6
assert rank_one_warm_floor > R(1,5)
print('PASS rank-one warm floor >',rank_one_warm_floor,'>1/5, plus cold F(q)>19/40000')

# Exact rank-two six-cost specialization and global ratio exclusion.
H = [(3*r**3+1)/2,(r**3+3)/2,(k(1,r)+T)/2,(k(1,r)+T)/2]
assert S.simplify((r**3+1)/(4*T)) == R(1,4)
assert S.cancel(H[0]/(4*T)-R(1,8)-r**3/(4*T)) == 0
assert S.cancel(H[1]/(4*T)-R(1,8)-1/(4*T)) == 0
assert S.simplify(H[2]/(4*T)-R(1,8)-k(1,r)/(8*T)) == 0
assert theta*hstar == R(243,64000)
assert hstar < R(1,96) < R(1,8) < R(1,4)
x = S.Symbol('x',positive=True)
fA = (2*x-1)**2*(2*x+1)/(4*(1+x**3))
assert S.cancel(S.diff(fA,x)-(2*x-1)*(2*x**3+3*x**2+12*x+2)/(4*(1+x**3)**2)) == 0
assert fA.subs(x,R(3,7)) == R(13,1480)>hstar
assert fA.subs(x,R(4,7)) == R(15,1628)>hstar
print('PASS ratio endpoints:',R(13,1480),'and',R(15,1628),'>',hstar)
print('Endpoint strict gaps:',R(13,1480)-hstar,R(15,1628)-hstar)
print('Rank-two triangles in fact have normalized cost >=1/8 (stronger than inherited 1/96)')
global_floor = R(1,5)*gamma*256/1000
assert global_floor == R(72,2560625)
assert theta*(R(13,1480)-hstar)>global_floor
assert R(19,40000)>global_floor and gamma/2>global_floor
print('PASS additional uniform all-rank-two floor Delta >',global_floor)

# Physical exact fixtures: all fractional powers are formed in the ACTUAL frame.
def simplify(M):
    return M.applyfunc(S.simplify)


def givens(i,j,p,phase):
    co, si = (1-p*p)/(1+p*p), 2*p/(1+p*p)
    U = S.eye(4)
    U[i,i] = U[j,j] = co
    U[i,j], U[j,i] = -S.conjugate(phase)*si, phase*si
    assert simplify(U.H*U) == S.eye(4)
    return U


coldV = S.Matrix([[3,4*S.I],[4*S.I,3]])/5
base = S.kronecker_product(I2,coldV)*S.Matrix.hstack(
    S.eye(4)[:,2],S.eye(4)[:,0],S.eye(4)[:,3],S.eye(4)[:,1])
mix = givens(0,3,R(1,7),S.I)*givens(1,2,R(1,9),R(3,5)+R(4,5)*S.I)
signed_difference_found = False
for rr in [R(7,4),R(2),R(7,3)]:
    for name,U in [('product',base),('complex',simplify(mix*base))]:
        assert simplify(U.H*U) == S.eye(4)
        TT = rr**3+1
        rho = simplify(U*S.diag(rr**3,1,0,0)*U.H/TT)
        p1 = simplify(U*S.diag(rr,1,0,0)*U.H)
        p2 = simplify(U*S.diag(rr**2,1,0,0)*U.H)
        def energy(J,t):
            return S.factor(R(9,4*(1+t**3))*(
                S.trace(rho*(t**3*J*J.H+J.H*J))
                -t*t*S.trace(p2*J*p1*J.H)/TT
                -t*S.trace(p1*J*p2*J.H)/TT))
        ew, ec = energy(jw,2),energy(jc,16)
        warm_occupation = S.factor(S.trace(rho*jw*jw.H))
        actual_q = S.factor(S.trace(rho*jc*jc.H))
        product_cold = gamma*(1+3823*actual_q+272*actual_q**2)
        mr = k(1,rr)/(4*TT)
        exact_gap = S.factor(v*(ew-mr)+ec-product_cold-f*(warm_occupation-1/TT))
        assert ew >= mr and exact_gap>=0
        if name == 'product':
            assert ew == mr and exact_gap == 0
            assert simplify(rho-S.kronecker_product(S.diag(1,rr**3)/TT,
                                                    coldV[:,0]*coldV[:,0].H)) == S.zeros(4)
        difference = S.factor(ec-energy(S.kronecker_product(I2,e),16))
        if difference != 0:
            signed_difference_found = True
        print('PASS exact physical fixture:',rr,name,'q=',actual_q,
              'Ew-m=',ew-mr,'signed-minus-unsigned=',difference,
              'comparison_gap=',exact_gap)
assert signed_difference_found

# Run immutable inherited arithmetic, never scripts from a moving HEAD.
for rel in ['docs/develop/wu-cold-small-occupation-20261202/replay.py',
            'docs/develop/wu-interior-low-warm-occupation-20261202/replay.py']:
    code = git('show', PIN+':'+rel)
    print('Pinned inherited replay SHA256:',rel,hashlib.sha256(code).hexdigest())
    proc = subprocess.run(['python3','-B','-'],input=code,cwd=HERE,
                          env=ENV,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    print(proc.stdout.decode(),end='')
    assert proc.returncode == 0,(rel,proc.returncode)

# Exact tests used by the upper-q sector, complementing the inherited §42 replay.
assert Q(5,8)*Q(17,16)<Q(9,11)
assert Q(2)*Q(29,200)*(1-Q(58,200))<Q(91,200)**2
assert (Q(123,100))**3>Q(13,7)
assert Q(1)-Q(2,3)*Q(123,100)+Q(1,3)/Q(123,100)**2>Q(9,50)
assert Q(1)-Q(1,3)*Q(123,100)**2+Q(2,3)/Q(123,100)>0
assert Q(27,4)>Q(15,8)**3
assert Q(12,13)<Q(39,40)**3
upper_poly = lambda t: Q(81,8000)*t*t-Q(8889,100000)*t-Q(13,25)
assert upper_poly(16)==Q(4061,6250)>Q(1,2)
assert Q(22,25)+Q(13,25)*(Q(256,40)-4)>Q(1,2)
assert (Q(20,7))**7*(Q(20,13))**13>(Q(191,100))**20
print('PASS exact rational constants in inherited upper-q sector [7/20,1]')

# Original v1 equations, including the actual positive-INVERTIBLE quantifier.
original = HERE.parents[1]/'next-wu-cubic-unequal-separated-quartic-window-20261203'/'source-v1.html'
if original.exists():
    data = original.read_bytes()
    text = data.decode()
    excerpt = ['Original local Wu v1 HTML SHA256 '+hashlib.sha256(data).hexdigest()]
    for ident in ['S3.E54','S3.E55','S3.Thmtheorem1']:
        pos = text.index('id="'+ident+'"')
        end = text.find('</table>',pos)+8 if ident!='S3.Thmtheorem1' else pos+4000
        block = text[pos:end]
        excerpt.append(ident+'\n'+'\n'.join(html.unescape(a) for a in
            re.findall(r'<math\b[^>]*\balttext="([^"]*)"',block)))
    pos = text.index('id="S3.E54"')
    context = re.sub(r'<annotation.*?</annotation>','',text[pos-6500:pos],flags=re.S)
    context = re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',context)))
    excerpt.append('Original quantifier context before (3.54):\n'+context)
    (HERE/'wu-v1-equations.txt').write_text('\n\n'.join(excerpt)+'\n')
    print(excerpt[0])

print('ALL INDEPENDENT EXACT AUDIT CHECKS PASSED.')
print('Universal conclusions additionally use the analytic arguments in review.txt.')
