"""Independent finite recovery audit. Writes only beside this file; no remote access.

The proof of global optimality is in corrected-append.txt. Numerical searches
are diagnostics, while the symbolic certificate and explicit Kraus replay test
the formulas at high precision, including tiny contrast and capacity kinks.
"""
from pathlib import Path
import hashlib
import json
import os
import subprocess
import math
import numpy as np
import mpmath as mp
import sympy as sy
from scipy.optimize import differential_evolution, minimize

ROOT = Path(__file__).resolve().parent
mp.mp.dps = 180
PIN = 'dec8be9f58a8731f6506329d1f9d3af944efc3f1'
SOURCE = 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md'
env = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0')
raw = subprocess.check_output(['git', '-C', '/Users/macstudio/omega/trureturing-source-theories',
                               'show', f'{PIN}:{SOURCE}'], env=env)
assert hashlib.sha256(raw).hexdigest() == 'f6cdb3669605ae4682062f3fd90a0675ca19a9c3a408ae8376b23338ad0097df'
excerpt = raw[raw.index(b'## 99.'):]
assert excerpt == (ROOT.parent/'recovery-sharp-audit/pinned-sections-99-100.txt').read_bytes()
(ROOT/'pinned-sections-99-100.txt').write_bytes(excerpt)
manifest = {'pin': PIN, 'path': SOURCE, 'full_sha256': hashlib.sha256(raw).hexdigest(),
            'excerpt_sha256': hashlib.sha256(excerpt).hexdigest(), 'inputs': {}}
for name in ['exact-finite-recovery.txt', 'finite-recovery-correction.txt',
             'recovery-sharp-audit/audit.txt', 'recovery-sharp-audit/appendix-draft.txt',
             'spectator-recovery-criterion.txt', 'reverse-deficiency-slope.txt']:
    data = (ROOT.parent/name).read_bytes()
    manifest['inputs'][name] = {'sha256': hashlib.sha256(data).hexdigest(), 'bytes': len(data)}
(ROOT/'source-manifest.json').write_text(json.dumps(manifest, indent=2)+'\n')

# Exact identities for the supporting hyperplane, including the saturation kink.
aa, bb, pp, uu, hh = sy.symbols('a b p u H', positive=True)
cc = sy.sqrt(uu*(pp-uu)/(aa*bb))
cu = sy.diff(cc, uu)
cm = uu/(2*aa*bb*cc)
assert sy.simplify((hh*cu+2*hh*cm)**2 - (1+(hh*cu)**2) - (hh**2/(aa*bb)-1)) == 0
left_cm = sy.simplify(cm.subs(uu, aa))
right_cm = 1/(2*bb*sy.sqrt((pp-aa)/bb))
assert sy.simplify(left_cm-right_cm) == 0
assert sy.simplify(cu.subs(uu, pp*aa).subs(bb, 1-aa)-(1-2*aa)/(2*aa*(1-aa))) == 0

I = mp.eye(2)
Z = mp.diag([1, -1])
X = mp.matrix([[0, 1], [1, 0]])
e = mp.matrix([[0, 1], [0, 0]])
EPS = mp.mpf('1e-145')
def close(x, y, tol=EPS):
    assert abs(x-y) < tol, (mp.nstr(x, 30), mp.nstr(y, 30))
def matrix_close(x, y, tol=EPS):
    assert max(abs(v) for v in x-y) < tol
def tn(x):
    return sum(abs(v) for v in mp.eighe(x, eigvals_only=True))
def eigmin(x):
    return min(mp.eighe(x, eigvals_only=True))
def fmt(x):
    return mp.nstr(x, 52)
def cap(a, u, v):
    if min(u, v) <= a:
        return mp.sqrt(max(mp.mpf(0), u*v)/(a*(1-a)))
    return mp.sqrt(a*(u+v-a)/(a*(1-a)))

def attaining_kraus(a, u, v):
    b = 1-a
    m = u+v
    if min(u, v) <= a:
        low = max(mp.mpf(0), m-b, min(u, v))
        high = min(a, max(u, v))
        assert low <= high+EPS
        n = (low+high)/2
        t = (n-v)/(u-v) if u != v else mp.mpf(1)/2
        U, W = t*u, (1-t)*v
    else:
        n = a
        U = a*(v-a)/(m-2*a)
        W = a-U
    L, B = u-U, v-W
    vals = [U, W, L, B]
    assert min(vals) > -EPS
    U, W, L, B = [max(mp.mpf(0), w) for w in vals]
    kd = mp.diag([mp.sqrt(U/a), mp.sqrt(B/b)])
    ka = mp.matrix([[0, mp.sqrt(L/b)], [mp.sqrt(W/a), 0]])
    return [kd, ka]

def instrument_error(a, p, H, ks):
    d = mp.diag([a, 1-a])
    effect = sum((k.H*k for k in ks), mp.zeros(2))
    assert eigmin(effect) > -EPS and eigmin(I-effect) > -EPS
    # Explicit inactive trace-and-prepare Kraus operators, not population repair.
    L = [mp.sqrt(d[i,i]*(I-effect)[j,j])*mp.matrix(
        [[1 if (r,c)==(i,j) else 0 for c in range(2)] for r in range(2)])
         for i in range(2) for j in range(2)]
    matrix_close(effect+sum((k.H*k for k in L), mp.zeros(2)), I)
    errors = []
    for sign in [-1, 1]:
        tau = d+sign*H*X
        active = sum((k*tau*k.H for k in ks), mp.zeros(2))
        inactive = sum((k*tau*k.H for k in L), mp.zeros(2))
        target_active = p*d+sign*H*X
        assert eigmin(tau) > -EPS and eigmin(target_active) > -EPS
        errors.append((tn(active-target_active)+tn(inactive-(1-p)*d))/2)
    close(errors[0], errors[1])
    return errors[0]

# Both capacity branches, both kinks, their intersection, zero populations,
# zero mass and unit mass. Attainment checked directly in matrix coordinates.
capacity_cases = [
    ('zero_mass', '0.2', '0', '0'),
    ('zero_u', '0.2', '0', '0.7'),
    ('zero_v', '0.2', '0.7', '0'),
    ('row_branch', '0.2', '0.1', '0.6'),
    ('column_branch', '0.2', '0.3', '0.4'),
    ('left_kink', '0.2', '0.2', '0.5'),
    ('right_kink', '0.2', '0.5', '0.2'),
    ('kink_intersection', '0.2', '0.2', '0.2'),
    ('unit_mass_plateau', '0.2', '0.45', '0.55'),
    ('unit_mass_row', '0.2', '0.1', '0.9'),
    ('balanced_unit_mass', '0.5', '0.5', '0.5'),
]
for label, a, u, v in capacity_cases:
    a, u, v = map(mp.mpf, (a,u,v))
    ks = attaining_kraus(a,u,v)
    out = sum((k*mp.diag([a,1-a])*k.H for k in ks), mp.zeros(2))
    matrix_close(out, mp.diag([u,v]))
    close(sum((k*X*k.H for k in ks), mp.zeros(2))[0,1], cap(a,u,v))
    assert eigmin(I-sum((k.H*k for k in ks), mp.zeros(2))) > -EPS
    assert cap(a,u,v) <= 1+EPS

# Independent capacity maximization over the original Choi diagonal variables.
rng = np.random.default_rng(20261205)
capacity_residuals = []
for j in range(70):
    a = float(rng.uniform(.005,.5))
    m = float(rng.uniform(.01,1))
    u = float(rng.uniform(.001,.999))*m
    v = m-u
    nlow, nhigh = max(0.,m-(1-a)), min(a,m)
    n = (nlow+nhigh)/2
    Ulow,Uhigh = max(0.,n-v),min(u,n)
    U = (Ulow+Uhigh)/2
    initial = [U/u,(n-U)/v]
    def numerator(q):
        U,W = u*q[0],v*q[1]
        return math.sqrt(max(0.,U*(v-W)))+math.sqrt(max(0.,W*(u-U)))
    constraints = [{'type':'ineq','fun':lambda q:a-u*q[0]-v*q[1]},
                   {'type':'ineq','fun':lambda q:(1-a)-(u+v-u*q[0]-v*q[1])}]
    fit = minimize(lambda q:-numerator(q), initial, bounds=[(0,1),(0,1)],
                   constraints=constraints, method='SLSQP',
                   options={'ftol':1e-13,'maxiter':1000})
    want = math.sqrt(u*v if min(u,v)<=a else a*(m-a))
    residual = abs(numerator(fit.x)-want)
    assert residual < 2e-7, (j,fit.message,residual)
    capacity_residuals.append(residual)

def scalar(a, p, H):
    lower = p*a
    upper = min(a,p/2)
    def C(u): return mp.sqrt(u*(p-u)/(a*(1-a)))
    def Cp(u): return (p-2*u)/(2*a*(1-a)*C(u))
    def derivative(u): return u-lower-H*H*(1-C(u))*Cp(u)
    if H == 0 or a == mp.mpf(1)/2:
        u = lower
        status = 'zero_contrast' if H == 0 else 'balanced'
    elif derivative(upper) <= 0:
        u = upper
        status = 'saturated'
    else:
        # Center the variable at lower to resolve arbitrarily small corrections.
        lo = mp.mpf(0)
        hi = min(upper-lower, H*H*(1-p)*Cp(lower))
        for _ in range(640):
            mid = (lo+hi)/2
            if derivative(lower+mid) < 0: lo=mid
            else: hi=mid
        u = lower+(lo+hi)/2
        status = 'interior'
    D = H*(1-C(u))
    x = u-lower
    value = mp.sqrt(x*x+D*D)
    if H:
        cm = u/(2*a*(1-a)*C(u))
        gm = -(x+2*D*H*cm)/(2*value)
        assert -mp.mpf(1)/2-EPS <= gm <= EPS
        if status == 'interior': close(derivative(u),0)
        if status == 'saturated': assert derivative(u) <= EPS
    else: gm=mp.mpf(0)
    return u,value,status,gm

def two_scalar(a,p,H,m,u):
    v=m-u
    C=cap(a,u,v)
    return (abs(m-p)+max(abs(m-p),mp.sqrt((2*u-m-p*(2*a-1))**2+4*H*H*(1-C)**2)))/2

# Full physical parameter range, not just 2a<p and small H. Includes singular
# active target states H=p*sqrt(ab), balanced d, and both p<2a and p>2a.
boundary_results=[]
for a,p in [(mp.mpf(1)/100,mp.mpf(1)/10), (mp.mpf(1)/5,mp.mpf(3)/5),
            (mp.mpf(1)/5,mp.mpf(2)/5),
            (mp.mpf(3)/10,mp.mpf(4)/5), (mp.mpf(49)/100,mp.mpf(99)/100),
            (mp.mpf(1)/10,mp.mpf(3)/20), (mp.mpf(2)/5,mp.mpf(1)/2),
            (mp.mpf(1)/2,mp.mpf(3)/5)]:
    H=p*mp.sqrt(a*(1-a))
    u,value,status,gm=scalar(a,p,H)
    ks=attaining_kraus(a,u,p-u)
    close(value,instrument_error(a,p,H,ks))
    close(value,two_scalar(a,p,H,p,u))
    close(eigmin(p*mp.diag([a,1-a])+H*X),0)
    boundary_results.append({'a':fmt(a),'p':fmt(p),'H':fmt(H),'u':fmt(u),
                             'epsilon':fmt(value),'status':status,'mass_subgradient':fmt(gm)})

# Exact endpoint test equality at an algebraic, physical H. Also check both
# one-sided u derivatives and their common m component at the capacity kink.
a=mp.mpf(1)/100;p=mp.mpf(3)/5;b=1-a
Ca=mp.sqrt((p-a)/b);Cu=(p-2*a)/(2*a*b*Ca)
Hcrit=mp.sqrt(a*(1-p)/((1-Ca)*Cu))
assert Hcrit<p*mp.sqrt(a*b)
u,value,status,gm=scalar(a,p,Hcrit)
close(u,a)
x=a-p*a;D=Hcrit*(1-Ca)
close(x-D*Hcrit*Cu,0)
assert x>0
cm_row=a/(2*a*b*Ca)
cm_plateau=1/(2*b*Ca)
close(cm_row,cm_plateau)
close(value,instrument_error(a,p,Hcrit,attaining_kraus(a,a,p-a)))
transition={'a':'1/100','p':'3/5','H_critical':fmt(Hcrit),
            'u_at_transition':fmt(u),'epsilon':fmt(value),
            'left_u_derivative':'0','right_u_derivative_positive':True,
            'mass_derivatives_agree':True}

# A genuinely independent two-dimensional global search; use unit-square
# coordinates (m,u/m). Include the exact analytic candidate as a diagnostic.
global_residuals=[]
for j in range(35):
    a=float(rng.uniform(.005,.5));p=float(rng.uniform(.02,.98))
    H=p*math.sqrt(a*(1-a))*(1 if j%3==0 else float(rng.uniform(.001,1)))
    us,ans,status,gm=scalar(mp.mpf(a),mp.mpf(p),mp.mpf(H))
    def f(q):
        m,r=q;u=m*r;v=m-u
        C=math.sqrt(max(0.,u*v if min(u,v)<=a else a*(m-a))/(a*(1-a)))
        return (abs(m-p)+max(abs(m-p),math.hypot(2*u-m-p*(2*a-1),2*H*(1-C))))/2
    fit=differential_evolution(f,[(0,1),(0,1)],seed=j,tol=1e-10,popsize=12,maxiter=700)
    residual=fit.fun-float(ans)
    assert -1e-9 < residual < 2e-8,(j,residual,fit.x)
    global_residuals.append(residual)

# Direct optimization in four original parity Choi/Kraus variables, without
# substituting the capacity formula or forcing the active mass to equal p.
direct_residuals=[]
for j in range(8):
    a=float(rng.uniform(.025,.49));p=float(rng.uniform(.1,.9));H=p*math.sqrt(a*(1-a))
    us,ans,status,gm=scalar(mp.mpf(a),mp.mpf(p),mp.mpf(H))
    def f(q):
        s0,s1,t0,t1=q
        u=a*s0*math.cos(t0)**2+(1-a)*s1*math.sin(t1)**2
        v=a*s0*math.sin(t0)**2+(1-a)*s1*math.cos(t1)**2
        coh=math.sqrt(s0*s1)*math.cos(t0-t1)
        mass=u+v
        return (abs(mass-p)+max(abs(mass-p),math.hypot(u-v-p*(2*a-1),2*H*(1-coh))))/2
    fit=differential_evolution(f,[(0,1),(0,1),(0,math.pi/2),(0,math.pi/2)],
                               seed=100+j,popsize=15,maxiter=1200,tol=2e-9)
    residual=fit.fun-float(ans)
    assert -2e-9 < residual < 8e-8,(j,residual,fit.x)
    direct_residuals.append(residual)

# Literal generator in the pinned experiment: independent matrix exponential,
# in occupation tensor order rather than the theorem's flag-direct-sum order.
def kron(A,B):
    return mp.matrix([[A[i//B.rows,j//B.cols]*B[i%B.rows,j%B.cols]
                       for j in range(A.cols*B.cols)] for i in range(A.rows*B.rows)])
def vec(A): return mp.matrix([A[i,j] for i in range(A.rows) for j in range(A.cols)])
def unvec(x): return mp.matrix([[x[4*i+j] for j in range(4)] for i in range(4)])
c=mp.mpf(1)/49727
a0=2*c*c/(1+mp.sqrt(1-4*c*c));b0=1-a0
p=mp.mpf(4)/7;p0=1-p;M=1/(8*mp.sqrt(2))
Dhalf=kron(mp.diag([mp.sqrt(a0),mp.sqrt(b0)]),mp.diag([mp.sqrt(p0),mp.sqrt(p)]))
J1,J2=kron(e,I),kron(Z,e)
def generator_adjoint(A):
    out=mp.zeros(4)
    for jump,mass in [(J1,a0),(J2,p0)]:
        for J,coef in [(jump,2*mass),(jump.H,2*(1-mass))]:
            P=J.H*J
            out+=coef*((P*A+A*P)/2-J*A*J.H)
    return out
G=mp.zeros(16)
for i in range(4):
    for j in range(4):
        unit=mp.zeros(4);unit[i,j]=1
        col=vec(generator_adjoint(unit))
        for k in range(16):G[k,4*i+j]=col[k]
P=mp.expm(-mp.log(8)*G/2)
physical=[]
for dr in ['0','1e-40','1e-12','1e-7','0.0001','0.0008','0.0009','0.001','0.1','1']:
    delta=mp.mpf(dr)
    a=a0+c*c*delta*delta/8;b=1-a;H=c*delta*p*M
    u,value,status,gm=scalar(a,p,H)
    K=mp.diag([mp.sqrt(u/a),mp.sqrt((p-u)/b)])
    close(value,instrument_error(a,p,H,[K]))
    close(value,two_scalar(a,p,H,p,u))
    for sign in [-1,1]:
        omega=Dhalf*kron(I+sign*delta*X+delta*delta*mp.diag([b0,-a0]),I)*Dhalf
        rho=unvec(P*vec(omega))
        expected=kron(mp.diag([a,b]),mp.diag([p0,p]))+sign*delta*c*M*kron(X,mp.diag([0,p]))
        matrix_close(rho,expected)
        assert eigmin(omega)>0 and eigmin(rho)>0
    L=H*(1-p)
    if H: assert value<L
    row={'abs_delta':dr,'a_delta':fmt(a),'H':fmt(H),'u':fmt(u),
         'u_minus_pa':fmt(u-p*a),'epsilon':fmt(value),'linear_channel_error':fmt(L),
         'strict_improvement':bool(H and value<L),'status':status,'mass_subgradient':fmt(gm),
         'filter_first_entry':fmt(mp.sqrt(u/a))}
    if H:
        row['epsilon_over_linear']=fmt(value/L)
        row['relative_improvement']=fmt((L-value)/L)
        cp0=(1-2*a)/(2*a*(1-a))
        row['cubic_normalized_improvement']=fmt((L-value)/(H**3*(1-p)*cp0**2/2))
    physical.append(row)

# Exact saturated physical filter: at delta=1, both active populations, and
# the inactive preparation, are checked rather than reusing the old filter.
assert physical[-1]['status']=='saturated'
a=a0+c*c/8;b=1-a;H=c*p*M
u,value,_,_=scalar(a,p,H)
close(u,a)
K=mp.diag([1,mp.sqrt((p-a)/b)])
close(value,instrument_error(a,p,H,[K]))

# Same generator, spectator Gibbs state, and curved path; only the finite
# time changes. This is the signed finite-exact example, not a new model.
z2=mp.mpf(1)/64;P2=mp.expm(-mp.log(64)*G/2)
V0,V1=-mp.mpf(1)/64,mp.mpf(5)/256
mean2=p0*V0+p*V1
close(mean2,mp.mpf(1)/224)
S=p0*abs(V0)+p*abs(V1)-abs(mean2)
close(S,mp.mpf(3)/224)
for dr in ['1e-40','0.5','1']:
    delta=mp.mpf(dr);ell=c*delta
    a=a0+z2*c*c*delta*delta;d=mp.diag([a,1-a])
    for sign in [-1,1]:
        omega=Dhalf*kron(I+sign*delta*X+delta*delta*mp.diag([b0,-a0]),I)*Dhalf
        rho=unvec(P2*vec(omega))
        expected=kron(d,mp.diag([p0,p]))+sign*ell*kron(X,mp.diag([p0*V0,p*V1]))
        matrix_close(rho,expected)
        assert eigmin(omega)>0 and eigmin(rho)>0
        tau=d+sign*ell*mean2*X
        err=(tn(p0*(Z*tau*Z-d-sign*ell*V0*X))+
             tn(p*(tau-d-sign*ell*V1*X)))/2
        close(err,ell*S)

# Actual primal matrix tests for signed/zero-mean singular conditional states.
for a,ell,probs,vals in [
        (mp.mpf(1)/5,mp.mpf(1)/5,[mp.mpf(1)/5,mp.mpf(3)/10,mp.mpf(1)/2],
         [-mp.mpf(2),mp.mpf(1)/10,mp.mpf(1)/5]),
        (mp.mpf(1)/2,mp.mpf(1)/2,[mp.mpf(1)/2,mp.mpf(1)/2],[-mp.mpf(1),mp.mpf(1)])]:
    d=mp.diag([a,1-a]);mean=sum(w*v for w,v in zip(probs,vals))
    s=sum(w*max(abs(v)-abs(mean),0) for w,v in zip(probs,vals))
    for sign in [-1,1]:
        tau=d+sign*ell*mean*X;error=mp.mpf(0);completeness=mp.zeros(2)
        for w,v in zip(probs,vals):
            g=max(-1,min(1,v/mean)) if mean else mp.mpf(0)
            k0=mp.sqrt(w*(1+g)/2)*I;k1=mp.sqrt(w*(1-g)/2)*Z
            completeness+=k0.H*k0+k1.H*k1
            target=w*(d+sign*ell*v*X)
            assert eigmin(target)>-EPS
            error+=tn(k0*tau*k0.H+k1*tau*k1.H-target)/2
        matrix_close(completeness,I);close(error,ell*s)

result={'status':'PASS','precision_decimal_digits':mp.mp.dps,
        'source_pin':PIN,'independent_source_hash_verified':True,
        'symbolic_global_certificate':'(H*C_u+2*H*C_m)^2-(1+(H*C_u)^2)=H^2/(ab)-1',
        'stronger_scalar_scope':'all 0<a<=1/2, 0<p<1, 0<=H<=p*sqrt(a*(1-a))',
        'capacity_kraus_cases':[c[0] for c in capacity_cases],
        'independent_capacity_optimizations':{'count':len(capacity_residuals),'max_abs_residual':max(capacity_residuals)},
        'independent_two_scalar_optimizations':{'count':len(global_residuals),'max_abs_residual':max(abs(t) for t in global_residuals)},
        'independent_four_variable_instrument_optimizations':{'count':len(direct_residuals),'max_abs_residual':max(abs(t) for t in direct_residuals)},
        'positivity_boundary':boundary_results,'exact_saturation_transition':transition,
        'physical_curved_pair':physical,
        'signed_same_experiment':{'amplitudes':['-1/64','5/256'],'mean':'1/224',
                                  'epsilon':'3*c*abs(delta)/224','contrasts':['1e-40','1/2','1'],'both_signs':True},
        'unrestricted_CPTP':'analytic twirling/replacement/capacity proof; numerical diagnostics are not an SDP certificate'}
(ROOT/'independent-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
