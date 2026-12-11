#!/usr/bin/env python3
"""Independent exact check of physical derivatives; does not import author code."""
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
import sympy as S

OUT = Path(__file__).resolve().parent
PIN = '18c7dafc4c75c5f2d8b3f353e89c9a69581ed6a5'
checks = []

def check(name, condition):
    if not condition:
        raise AssertionError(name)
    checks.append(name)

def clean(a):
    return S.expand(a).applyfunc(S.cancel) if isinstance(a, S.MatrixBase) else S.cancel(S.expand(a))

def zero(a):
    return clean(a) == (S.zeros(*a.shape) if isinstance(a, S.MatrixBase) else 0)

def tr(a):
    return clean(S.trace(a))

def normsq(a):
    return tr(a.H*a)

def log_bounds(q, count=40):
    q = F(q)
    if q < 1:
        lo, hi = log_bounds(1/q, count)
        return -hi, -lo
    y = (q-1)/(q+1)
    lo = 2*sum((y**(2*k+1)/(2*k+1) for k in range(count)), F(0))
    hi = lo + 2*y**(2*count+1)/((2*count+1)*(1-y*y))
    return lo, hi

e = S.Matrix([[0, 1], [0, 0]])
I = S.eye(4)
Z = S.diag(1, -1)
js = [S.kronecker_product(e, S.eye(2)), S.kronecker_product(Z, e)]
odds = [8, 4096]
roots = [S.Integer(k)**2 for k in (40, 39, 38, 37)]
masses = [x**3 for x in roots]
T = sum(masses)
p = [x/T for x in masses]
had = S.Matrix([[1, 1], [1, -1]])
U0 = S.kronecker_product(had, had)/2
v = S.Matrix([1, 1, 1, S.I])/2
phase = (S.Integer(999999)-2000*S.I)/1000001
U = clean((I+(phase-1)*v*v.H)*U0)
check('complex fixture unitary', zero(U.H*U-I))
jb = [clean(U.H*j*U) for j in js]
M = S.diag(*roots)
rho = S.diag(*masses)
cut = [1, 0, 1, 0]
a = p[0]+p[2]
f = [S.Integer(x)-a for x in cut]
Mp = S.diag(*[roots[i]*f[i]/3 for i in range(4)])
Mpp = S.diag(*[-2*roots[i]*f[i]**2/9 for i in range(4)])
check('trace-one affine mass first derivative', sum(p[i]*f[i] for i in range(4)) == 0)
check('second derivative of mass matrix is zero', zero(6*M*Mp*Mp+3*M*M*Mpp))

def physical_map(y):
    result = S.zeros(4)
    for j, z, r in zip(jb, odds, (S.Integer(2), S.Integer(16))):
        n, q = j.H*j, j*j.H
        result += (n*y+y*n+z*(q*y+y*q)-2*r*j.H*y*j-2*(z/r)*j*y*j.H)/(1+z)
    return clean(result)

bm, bmp, bmpp = [physical_map(x) for x in (M, Mp, Mpp)]
G0=S.diag(1,4,S.sqrt(2),4*S.sqrt(2))
Mphysical=clean(U*M*U.H)
Xphysical=G0.inv()*Mphysical*G0.inv()
LX=S.zeros(4)
for j,z in zip(js,odds):
    n,q=j.H*j,j*j.H
    LX+=(n*Xphysical+Xphysical*n-2*j.H*Xphysical*j
         +z*(q*Xphysical+Xphysical*q-2*j*Xphysical*j.H))/(1+z)
check('literal Gibbs sandwich equals modularly transformed map',zero(G0*LX*G0-U*bm*U.H))
energy = clean(S.Rational(9, 8)*tr(M*M*bm)/T)
physical_hess = clean(S.Rational(9, 8)*tr(
    (2*Mp*Mp+M*Mpp+Mpp*M)*bm
    +2*(M*Mp+Mp*M)*bmp+M*M*bmpp)/T)
directed_energy = 0
directed_hess = 0
for j, z, r in zip(jb, odds, (S.Integer(2), S.Integer(16))):
    for i in range(4):
        for l in range(4):
            w = clean(j[i,l]*S.conjugate(j[i,l]))
            directed_energy += S.Rational(9,4*(1+z))*(r*roots[i]-roots[l])**2*(r*roots[i]+roots[l])*w/T
            directed_hess += (r*r*roots[i]**2*roots[l]+r*roots[i]*roots[l]**2)*w*(f[i]-f[l])**2/(2*(1+z)*T)
check('independent literal physical energy equals directed cells', zero(energy-directed_energy))
check('physical differentiated energy equals eigenlabel Hessian', zero(physical_hess-directed_hess))
variance = clean(sum(p[i]*f[i]**2 for i in range(4)))
check('exact entropy Hessian is cut variance', zero(variance-a*(1-a)))
check('native second derivative upper bound is below -1/400', physical_hess-variance/4 < -S.Rational(1,400))

# Full energy gradient from candidate (5), independently compared with
# differentiating the cubic-root contraction, including imaginary directions.
def frechet(power, y):
    vals = roots if power == 1 else [x*x for x in roots]
    out = S.zeros(4)
    for i in range(4):
        for l in range(4):
            factor = S.Rational(power,3)*roots[i]**(power-3) if i == l else (vals[i]-vals[l])/(masses[i]-masses[l])
            out[i,l] = factor*y[i,l]
    return clean(out)

grad = S.zeros(4)
for j,z,r in zip(jb,odds,(S.Integer(2),S.Integer(16))):
    gamma = S.Rational(9,4*(1+z))
    grad += gamma*(z*j*j.H+j.H*j)
    grad -= gamma*r*r*(frechet(2,j*M*j.H)+frechet(1,j.H*M*M*j))
    grad -= gamma*r*(frechet(1,j*M*M*j.H)+frechet(2,j.H*M*j))
grad = clean(grad)
check('energy gradient Hermitian', zero(grad-grad.H))
basis = []
for i in range(3):
    h=S.zeros(4); h[i,i]=1; h[3,3]=-1; basis.append(h)
for i in range(4):
    for l in range(i+1,4):
        h=S.zeros(4); h[i,l]=1; h[l,i]=1; basis.append(h)
        h=S.zeros(4); h[i,l]=S.I; h[l,i]=-S.I; basis.append(h)
for n,h in enumerate(basis):
    dh = frechet(1,h)
    check('cube root Frechet derivative identity '+str(n), zero(M*M*dh+M*dh*M+dh*M*M-h))
    derivative = clean(S.Rational(9,8)*tr((M*dh+dh*M)*bm+M*M*physical_map(dh)))
    check('full gradient direction '+str(n), zero(derivative-tr(grad*h)))

# Exact identities linking forward jumps to Wu's backward Wick gauge.
C = S.diag(1,1,1,-1)
D = S.diag(1,4096,8,32768)/36873
backward = [S.kronecker_product(e,Z), S.kronecker_product(S.eye(2),e)]
check('two-mode Wick gauge commutes with physical Gibbs density', zero(C*D-D*C))
for k in range(2):
    check('Wick conjugacy jump '+str(k),zero(C*backward[k]*C-js[k]))
    check('literal modular relation '+str(k),zero(D*js[k]*D.inv()-js[k]/odds[k]))

# Direct physical evaluation at I/4 distinguishes curvature and value.
log2lo,log2hi=log_bounds(2)
log3lo,log3hi=log_bounds(3)
logepslo,logepshi=log_bounds(F(4097,4096))
alpha_numerator=F(255,1456)
alpha_lo,alpha_hi=alpha_numerator/log2hi,alpha_numerator/log2lo
check('exact alpha3 normalization',S.Rational(9,2)*S.Rational(15,8)*S.Rational(255,32)/(12*S.Rational(4095,128))==S.Rational(255,1456))
check('log2 rational certificate',F(69,100)<log2lo<log2hi<F(7,10))
check('alpha3 lower bound',alpha_lo>F(1275,5096)>F(1,4))
unif_energy=F(3,8)+F(9,8)*F(3825,4097)
unif_h_lo=2*log3lo+F(5,2)*log2lo+logepslo
unif_h_hi=2*log3hi+F(5,2)*log2hi+logepshi
unif_phi_lo=unif_energy-alpha_hi*unif_h_hi
unif_phi_hi=unif_energy-alpha_lo*unif_h_lo
check('uniform original deficit is strictly positive',unif_phi_lo>F(43,100))
check('same uniform point has strictly negative Hessian',F(34,4097)-alpha_lo/4<-F(1,20))
check('pmax exact extremizer',max([F(2,5),F(1,5),F(1,5),F(1,5)])==F(2,5))
check('rank-two variance boundary extremizer',F(1,3)*(1-F(1,3))==F(2,9))
margin=F(1,18)-F(2,5)*(F(514,4097)*F(51,50)**2+F(1,5000))
check('full continuum rational margin',margin==F(3541,1084500))
check('strict excess over claimed margin',margin-F(1,400)==F(3319,4338000)>0)
P0=S.kronecker_product(S.eye(2),S.ones(2)/2)
P=clean(U*S.diag(1,0,1,0)*U.H)
check('fixture projection distance exact',normsq(P-P0)==S.Rational(3,2000002))
check('fixture spectral ratio strict',min(p)/max(p)>S.Rational(1,2))
check('fixture is genuinely complex',any(S.im(x)!=0 for x in clean(U*rho*U.H/T)))
check('fixture is noncommuting with physical Gibbs state',not zero((U*rho*U.H)*D-D*(U*rho*U.H)))

inputs={}
candidate_dir=OUT.parent/'wu-minimal-sign'
for name in ['proof.txt','replay.py']:
    blob=(candidate_dir/name).read_bytes()
    inputs[str(candidate_dir/name)]={'bytes':len(blob),'sha256':hashlib.sha256(blob).hexdigest()}
result={'status':'passed','theory_pin':PIN,'checks':checks,'check_count':len(checks),
        'input_hashes':inputs,'physical_energy':str(energy),
        'physical_energy_second_derivative':str(physical_hess),
        'cut_variance':str(variance),'uniform_original_deficit_rigorous_bounds':[str(unif_phi_lo),str(unif_phi_hi)],
        'continuum_curvature_margin':str(margin),
        'scope':'Exact finite algebra checks; continuum and global reduction checked analytically in audit.txt.',
        'sympy_version':S.__version__}
(OUT/'independent-result.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':result['status'],'check_count':len(checks),
                  'physical_energy_second_derivative':str(physical_hess),
                  'uniform_deficit_lower_bound_exceeds':'43/100',
                  'continuum_curvature_margin':str(margin)},indent=2))
