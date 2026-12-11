"""Independent exact audit checks. No author-checker import and no output writes."""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,os,subprocess,time
import sympy as s
from flint import acb,arb,acb_mat,ctx
ctx.prec=256
ctx.threads=1
START=time.monotonic()
REPO=Path('/Users/macstudio/omega/trureturing-source-theories')
TARGET=Path('/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/dec11-original-frontiers/continuation-dec12/mps-physical-ridge-continuation')
PIN='e0db3410cc04388b8cc6a4e60d441ad438227eac'
OLD='1105aa3e4ac98693e9ed570ce4c927d17914d563'
ENV={**os.environ,'GIT_NO_LAZY_FETCH':'1','GIT_OPTIONAL_LOCKS':'0'}
sources=[]
for suffix in ('','_CONTINUATION_I','_CONTINUATION_II'):
    name='docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS'+suffix+'.md'
    fresh=subprocess.check_output(['git','show',PIN+':'+name],cwd=REPO,env=ENV)
    old=subprocess.check_output(['git','show',OLD+':'+name],cwd=REPO,env=ENV)
    assert fresh==old
    sources.append(dict(path=name,bytes=len(fresh),sha256=hashlib.sha256(fresh).hexdigest(),pins_equal=True))
Emax=F(158,3110321)
gamma=F(917,17910000)
eta=F(1,7500)-F(3,79600)
px=F(13814,13819)*F(224336663936,5635986328125)
assert eta==F(571,5970000)
assert px==F(3098986675611904,77883695068359375)
assert gamma-Emax==F(22384357,55705849110000)>0
assert eta-Emax==F(832733291,18568616370000)>0
assert F(3,512)-2*Emax==F(9169171,1592484352)>0
entropy2=(px-F(1,100))**2/(7*px*(1-px))
assert entropy2==F(86129515937358619480152030724081,25956763263048367845010123431415808)
assert entropy2>F(331819,100000000)>Emax
assert F(8,25)-F(1,225)*F(9,16)*F(4,5)**2==F(199,625)
assert F(3,1)*F(1,250)**2/(4*F(199,625))==F(3,79600)
# Reconstruct the chart from the original real frame, independently of sine formulas.
w=[s.sqrt(s.Rational(2,3))*s.exp(2*s.pi*s.I*j/3).expand(complex=True) for j in range(3)]
u=s.Matrix([s.re(x) for x in w]);v=s.Matrix([-s.im(x) for x in w])
K=u*v.T-v*u.T
P=s.ones(3)/3
C=P+(s.eye(3)-P)/75
field=s.QQ.algebraic_field(s.sqrt(3),s.I)
z0,z1=field.zero,field.one
conv=lambda x:field.from_sympy(s.expand(x))
conj=lambda x:conv(s.conjugate(field.to_sympy(x)))
charts={}
for delta,sigma in [(0,1),(0,-1),(1,1)]:
    chart=[]
    for i in range(3):
        for j in range(3):
            cp=(1+delta)*s.exp(2*s.pi*s.I*(i+j)/3).expand(complex=True)/450
            const=C[i,j]+sigma*(1-delta)*K[i,j]/150
            assert s.simplify(const-(74+3*int(i==j)+sigma*(1-delta)*s.sin(2*s.pi*(i-j)/3))/225)==0
            chart.append({-1:conv(s.conjugate(cp)),0:conv(const),1:conv(cp)})
    charts[delta,sigma]=chart
# [3,7] has odd true blocks, so blockwise even-mask resetting would erase it.
lengths=[3,7];vertices=[0,0];T=sum(lengths);B=len(lengths)
counts={(0,)*9:1}
for ell,root in zip(lengths,vertices):
    state={(root,n):mult for n,mult in counts.items()}
    for step in range(ell):
        nxt=defaultdict(int)
        for (prev,n),mult in state.items():
            for dest in range(3):
                nn=list(n);nn[3*dest+prev]+=1
                nxt[dest,tuple(nn)]+=mult
        state=nxt
    counts={n:mult for (end,n),mult in state.items() if end==root}
even={n:mult for n,mult in counts.items() if all(k%2==0 for k in n)}
assert even and even.get((10,0,0,0,0,0,0,0,0))==1
assert all(ell%2 for ell in lengths) # no per-block all-even count is possible
inds=list(range(-T//2,T//2+1))
central=[k for k in inds if abs(k)<=1 and k not in [T//2,T//2-1,-T//2,-T//2+1]]
assert central==[-1,0,1]
polys={}
for n in even:
    for key,chart in charts.items():
        coeff={0:z1}
        for e,nn in enumerate(n):
            for repeat in range(nn//2):
                out={}
                for k,a in coeff.items():
                    for l,b in chart[e].items():out[k+l]=out.get(k+l,z0)+a*b
                coeff=out
        polys[n,key]=[coeff.get(k,z0) for k in inds]
nf=len(inds)
mat=lambda:[[z0 for j in inds] for i in inds]
a,c,d,dm=mat(),mat(),mat(),mat()
for n,mult in even.items():
    plus,minus,alt=[polys[n,key] for key in [(0,1),(0,-1),(1,1)]]
    z=[(x+y)/2 for x,y in zip(plus,minus)]
    factor=field.convert(s.Rational(mult,3**B))
    for i in range(nf):
        for j in range(nf):
            a[i][j]+=factor*conj(z[i])*z[j]
            c[i][j]+=factor*conj(alt[i])*alt[j]
            d[i][j]+=factor*conj(z[i])*alt[j]
            dm[i][j]+=factor*conj(plus[i])*alt[j]
assert d==dm
assert all(a[i][j]==conj(a[j][i]) and c[i][j]==conj(c[j][i]) for i in range(nf) for j in range(nf))
def ball(x):
    r,im=s.expand(field.to_sympy(x)).as_real_imag()
    return acb(arb(str(r.coeff(s.sqrt(3),0)))+arb(str(r.coeff(s.sqrt(3))))*arb(3).sqrt(),
               arb(str(im.coeff(s.sqrt(3),0)))+arb(str(im.coeff(s.sqrt(3))))*arb(3).sqrt())
def bm(m):return acb_mat([[ball(x) for x in row] for row in m])
def adj(m):return acb_mat([[m[j,i].conjugate() for j in range(m.nrows())] for i in range(m.ncols())])
def eye(n):return acb_mat([[int(i==j) for j in range(n)] for i in range(n)])
def score(a,c,d,t):
    return (t*((a+t*eye(a.nrows())).inv()*d*(c+t*eye(c.nrows())).inv()*adj(d)).trace()).real
ix=[inds.index(k) for k in central]
sub=lambda m:[[m[i][j] for j in ix] for i in ix]
full=list(map(bm,[a,c,d]));cen=list(map(bm,[sub(a),sub(c),sub(d)]))
budget=ball(sum((a[i][i]+c[i][i] for i in range(nf) if i not in ix),z0)).real
controls=[]
for tstr in ['1','1/19','1/4096']:
    t=arb(tstr)
    f=score(*full,t);q=score(*cen,t)
    gap=f-q
    assert gap>0 and gap<budget
    controls.append(dict(t=tstr,full=str(f),central=str(q),gap=str(gap),trace_budget=str(budget)))
# Exact 512-character equality at algebraic angles theta=0, phi=pi/2.
q0=[sum(poly.values(),z0) for poly in charts[0,1]]
iunit=conv(s.I)
q1=[sum((coeff*iunit**k for k,coeff in poly.items()),z0) for poly in charts[1,1]]
h=[[ (ball(q0[3*i+j])*ball(q1[3*i+j])).sqrt() for j in range(3)] for i in range(3)]
H=acb_mat(h)
direct=acb(0)
for n,mult in even.items():
    term=acb(mult)/(3**B)
    for e,nn in enumerate(n):term*=h[e//3][e%3]**nn
    direct+=term
filtered=acb(0)
gauges=0
for mask in range(512):
    signs=[[1 if mask&(1<<(3*i+j)) else -1 for j in range(3)] for i in range(3)]
    sh=acb_mat([[signs[i][j]*h[i][j] for j in range(3)] for i in range(3)])
    term=acb(1)/(512*3**B)
    for ell,root in zip(lengths,vertices):term*=(sh**ell)[root,root]
    filtered+=term
    if all(signs[i][j]*signs[j][k]==signs[i][0]*signs[0][k] for i in range(3) for j in range(3) for k in range(3)):
        gauges+=1
        for ell,root in zip(lengths,vertices):
            assert ((sh**ell)[root,root]-(signs[0][0]**ell)*(H**ell)[root,root]).contains(0)
assert gauges==8
assert (direct-filtered).contains(0)
# A second exact noncommuting physical P_G example of the uniform lemma.
I=s.eye(3);g=s.Matrix([1,s.I,2]);pg=I-g*g.conjugate().T/6
assert pg*pg==pg
vec=[s.Matrix([1,2,s.I])/5,s.Matrix([s.I,2,0])/7,s.Matrix([2,0,1])/11]
outer=lambda w:w*w.conjugate().T
q0=outer(vec[0]);q1=outer(vec[1]);inc0=outer(vec[2]);inc1=outer(vec[0])/3
assert q0*pg!=pg*q0 and q1*pg!=pg*q1
lemma=[]
for tq in [s.Rational(1,2),s.Rational(1,137),s.Rational(1,65536)]:
    def f(q):return I-tq*(q+tq*I).inv()
    def b(a,c):return s.simplify(tq*s.trace(f(a)*pg*f(c)*pg))
    gap=s.simplify(b(q0+inc0,q1+inc1)-b(q0,q1))
    bound=s.trace(inc0+inc1)
    assert 0<=gap<=bound
    lemma.append(dict(t=str(tq),gap=str(gap),budget=str(bound)))
# The scale factor and both endpoint complement costs are scalar exact identities.
lam,mu,t=s.symbols('lam mu t', positive=True)
assert s.simplify(t*(s.Rational(1,64))**2/((lam/64+t)*(mu/64+t))-
                 s.Rational(1,64)*(64*t)/((lam+64*t)*(mu+64*t)))==0
receipt=json.loads((TARGET/'verification.json').read_text())
for name,key in [('proof.txt','proof_sha256'),('checks.py','checker_sha256')]:
    assert hashlib.sha256((TARGET/name).read_bytes()).hexdigest()==receipt[key]
print(json.dumps(dict(status='passed',independent=True,sources=sources,
  rate_constants=dict(gamma=str(gamma),eta=str(eta),px=str(px),twice_bad_entropy_lower=str(entropy2)),
  physical_fixture=dict(supply=lengths,closed_vertices=vertices,T=T,global_even_cells=len(even),
    blockwise_even_cells=0,orientation_source_equality=True,central_labels=central,
    parity_gauges=gauges,global_character_difference=str(direct-filtered),deletion_controls=controls),
  physical_projection_deletion=lemma,elapsed_seconds=time.monotonic()-START,
  limit='Diagnostic ridges and finite identities; no original low-band existence, asymptotic transfer rate, or all-supply E verdict.'),indent=2))
