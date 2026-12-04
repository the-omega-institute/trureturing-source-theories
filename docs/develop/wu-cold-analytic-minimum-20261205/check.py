#!/usr/bin/env python3
"""Elementary exact checks and separate numerical diagnostics for proof.txt.

Does not import or execute any historical partition/certificate evaluator.
"""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import math
import os
import subprocess

import numpy as np
import sympy as sp
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
GAMMA = Q(9, 16388)
BETA = 272 * GAMMA
A0 = Q(54900, 372827)
q0, a, b, S = Q(109, 2000), Q(27, 500), Q(11, 200), Q(23, 1000)
C = A0 + 6 * GAMMA * (256 * Q(19, 50) + 16 * Q(61, 100))
assert C == Q(4659966, 9320675) < Q(1, 2)
assert 4 * (a - S) * (1 - S - b) == Q(14291, 125000) > Q(1, 9)
assert b**2 * (1 - b) < Q(19, 50)**6
assert b * (1 - b)**2 < Q(61, 100)**6
assert A0 == 4095 * GAMMA - Q(765, 364)

continuations = []
mstar = Q(10000059728699063, 10**24)
for delta, floor in ((Q(1, 10**8), Q(1, 2 * 10**8)),
                     (Q(1, 5 * 10**7), Q(1, 2 * 10**12)),
                     (Q(1, 10**13), Q(1, 10**8))):
    initial = mstar if floor == Q(1, 10**8) else Q(1, 10**8)
    lower = initial - C * delta
    assert q0 - delta > a and lower > floor
    assert Q(72, 512125) > mstar
    continuations.append(dict(delta=str(delta), q_lower=str(q0 - delta),
                              asserted_strict_floor=str(floor),
                              computed_lower=str(lower), surplus=str(lower-floor)))

# Symbolic occupation curvature, with y=sqrt(1-x^2), x'=-2/d.
x, y, d = sp.symbols('x y d', positive=True)
k, f, h, g01, c0, q = sp.symbols('k f h g01 c0 q', real=True)
F = c0 + sp.Rational(A0.numerator, A0.denominator)*q - 2*g01*x - k*x*x - 2*(f+h*x)*y
def Dq(expr):
    return sp.diff(expr, q) - 2/d*sp.diff(expr, x) + 2*x/(d*y)*sp.diff(expr, y)
curvature = 8/d**2 * (-k+(f+h*x*(3-2*x*x))/y**3)
assert sp.factor((Dq(Dq(F))-curvature)*d*d*y**3).subs(y*y, 1-x*x).expand() == 0

# Symbolic stationary quartic, t=tan(theta), phi=2 theta.
t = sp.symbols('t', real=True)
b1, b2, m11, m12, m22 = sp.symbols('b1 b2 m11 m12 m22', real=True)
xx, yy = (1-t*t)/(1+t*t), 2*t/(1+t*t)
fcirc = b1*xx+b2*yy-m11*xx*xx-2*m12*xx*yy-m22*yy*yy
P = (-2*b1*t*(1+t*t)+b2*(1-t*t)*(1+t*t)
     +4*(m11-m22)*t*(1-t*t)-2*m12*(1-6*t*t+t**4))
assert sp.cancel(sp.diff(fcirc,t)*(1+t*t)**3/2-P) == 0

# Original 2-by-2 rotation, arbitrary complex phase z with conjugate 1/z.
z = sp.symbols('z', nonzero=True)
ct, st = sp.symbols('ct st', real=True)
e = sp.Matrix([[0,1],[0,0]])
Z = sp.diag(1,-1)
V = sp.Matrix([[ct,z*st],[-st/z,ct]])
Vstar = sp.Matrix([[ct,-z*st],[st/z,ct]])
La = (e-e.T/z**2)/2
Lb = (e+e.T/z**2)/2
Lc = -Z/(2*z)
rotation_diff = Vstar*e*V-(La+(ct*ct-st*st)*Lb+2*ct*st*Lc)
for entry in rotation_diff:
    assert sp.cancel(entry).subs(ct*ct,1-st*st).expand() == 0

# Exact rational physical obstruction, no eigensolver or rounded eigenvalues.
v = sp.Matrix([1,-14,2,7])
R = v*v.T/250
assert R*R == R and sp.trace(R) == 1
assert R[0,0]+R[2,2] == sp.Rational(1,50)
assert R[0,1]+R[2,3] == 0
L = [sp.kronecker_product(Z,(e-e.T)/2),
     sp.kronecker_product(Z,(e+e.T)/2),
     sp.kronecker_product(Z,-Z/2)]
g = sp.Matrix(3,3,lambda i,j: sp.Rational(BETA.numerator,BETA.denominator)
              *sp.re(sp.trace(R*L[i]*R*L[j].conjugate().T)))
beta = sp.Rational(BETA.numerator,BETA.denominator)
assert g[0,0] == g[0,1] == g[0,2] == 0
assert g[1,1] == beta*sp.Rational(196,15625)
assert g[2,2] == beta*sp.Rational(9,100)
assert g[1,2] == -beta*sp.Rational(21,625)
X, Y2, dd = Q(297,320), 1-Q(297,320)**2, Q(24,25)
assert X > Q(9,10) and 0 < Y2 < Q(4,25) and 3-2*X*X > 1
curvature_upper = 8/dd**2*BETA*(Q(4841,62500)-Q(21,625)*Q(225,16))
assert curvature_upper == -Q(98761,192800) < -Q(1,2)
exact_curvature_float = 8/float(dd**2)*float(BETA)*(float(Q(4841,62500))
                            -float(Q(21,625)*X*(3-2*X*X))/float(Y2)**1.5)

# Exact original-matrix checks at each joint rank, with complex entries/phases.
I2 = sp.eye(2)
qw = sp.Matrix([[sp.Rational(3,5),4*sp.I/5],[4*sp.I/5,sp.Rational(3,5)]])
u = sp.zeros(4)
for (i,j),c,s,phase in [((0,3),sp.Rational(3,5),sp.Rational(4,5),sp.I),
                        ((1,2),sp.Rational(5,13),sp.Rational(12,13),sp.Integer(1))]:
    u[i,i],u[i,j],u[j,i],u[j,j] = c,phase*s,-sp.conjugate(phase)*s,c
frame = sp.kronecker_product(qw,I2)*u
assert sp.simplify(frame.conjugate().T*frame) == sp.eye(4)
Jw, Jc = sp.kronecker_product(e,I2), sp.kronecker_product(Z,e)
num_diagnostics=[]
max_physical_identity_error=0.0

def trust_minimum(M, bv):
    mu, U = np.linalg.eigh(M)
    hh = U.T@bv
    top = mu[-1]
    mask = np.abs(mu-top) < 1e-13
    if np.linalg.norm(hh[mask]) < 1e-13:
        vv = np.zeros(2)
        vv[~mask] = -hh[~mask]/(2*(top-mu[~mask]))
        if vv@vv <= 1+1e-13:
            vv[np.flatnonzero(mask)[0]] = math.sqrt(max(0,1-vv@vv))
            vv = U@vv
            return float(bv@vv-vv@M@vv), vv, 'singular'
    def secular(tau):
        return np.sum((hh/(2*(tau-mu)))**2)-1
    lo = top+1e-12
    hi = top+max(1,np.linalg.norm(bv))
    tau = brentq(secular,lo,hi,xtol=1e-14)
    vv = -U@(hh/(2*(tau-mu)))
    return float(bv@vv-vv@M@vv), vv, 'regular'

for roots in [(1,0,0,0),(1,2,0,0),(1,2,3,0),(1,2,3,4)]:
    T=sum(r**3 for r in roots)
    Y=sp.simplify(frame*sp.diag(*roots)*frame.conjugate().T)
    RR=sp.simplify(Y**3/T)
    assert RR[0,1]+RR[2,3] == 0
    ss=sp.simplify(RR[0,0]+RR[2,2])
    if ss > sp.Rational(1,2):
        swap=sp.kronecker_product(I2,e+e.T)
        Y=sp.simplify(swap*Y*swap)
        RR=sp.simplify(Y**3/T)
        ss=1-ss
    assert 0 <= ss <= sp.Rational(1,2)
    def H(a1,a2):
        return sp.simplify(sp.Rational(GAMMA.numerator,GAMMA.denominator)/T
            *(256*sp.trace(Y**2*a1*Y*a2.conjugate().T)
              +16*sp.trace(Y*a1*Y**2*a2.conjugate().T)))
    for phase in [sp.Integer(1),sp.I,(3+4*sp.I)/5]:
        LL=[sp.kronecker_product(Z,(e-sp.conjugate(phase)**2*e.T)/2),
            sp.kronecker_product(Z,(e+sp.conjugate(phase)**2*e.T)/2),
            sp.kronecker_product(Z,-sp.conjugate(phase)*Z/2)]
        GG=sp.Matrix(3,3,lambda i,j:sp.re(H(LL[i],LL[j])))
        assert GG == GG.T
        original=[]
        predicted=[]
        for cc, sn in [(sp.Integer(1),sp.Integer(0)),
                       (sp.Rational(4,5),sp.Rational(3,5)),
                       (sp.Rational(5,13),-sp.Rational(12,13))]:
            VV=sp.Matrix([[cc,phase*sn],[-sp.conjugate(phase)*sn,cc]])
            UU=sp.kronecker_product(I2,VV)
            JJ=sp.simplify(UU.conjugate().T*Jc*UU)
            xx1,yy1=cc**2-sn**2,2*cc*sn
            assert sp.simplify(JJ-(LL[0]+xx1*LL[1]+yy1*LL[2])) == sp.zeros(4)
            vec=sp.Matrix([1,xx1,yy1])
            assert sp.simplify(H(JJ,JJ)-(vec.T*GG*vec)[0]) == 0
            Rt=sp.simplify(UU*RR*UU.conjugate().T)
            qq=sp.simplify(Rt[0,0]+Rt[2,2])
            assert qq == ss+(1-2*ss)*sn**2
            # Warm diagonal term and both warm mixed traces are invariant.
            assert sp.simplify(UU*Jw-Jw*UU) == sp.zeros(4)
            cold=sp.Rational(GAMMA.numerator,GAMMA.denominator)*(1+4095*qq)-H(JJ,JJ)
            original.append(sp.simplify(cold-sp.Rational(765,364)*qq))
            predicted.append(sp.simplify(sp.Rational(A0.numerator,A0.denominator)*qq-(vec.T*GG*vec)[0]))
        for j in [1,2]:
            assert sp.simplify((original[j]-original[0])-(predicted[j]-predicted[0])) == 0

        # Separate floating-point diagnostic of the exact circle minimizer.
        M=np.array(GG[1:3,1:3],dtype=float)
        bv=np.array([-float(A0)*(1-2*float(ss))/2-2*float(GG[0,1]),-2*float(GG[0,2])])
        minimum, vv, branch=trust_minimum(M,bv)
        coeff=sp.Poly(P,t)
        vals={b1:bv[0],b2:bv[1],m11:M[0,0],m12:M[0,1],m22:M[1,1]}
        pc=np.array([float(j.subs(vals)) for j in coeff.all_coeffs()])
        pc=np.trim_zeros(pc,'f')
        angles=[math.pi]
        if len(pc)>1:
            angles += [2*math.atan(r.real) for r in np.roots(pc) if abs(r.imag)<1e-7]
        brute=min(bv@np.array([math.cos(phi),math.sin(phi)])
                  -np.array([math.cos(phi),math.sin(phi)])@M@np.array([math.cos(phi),math.sin(phi)])
                  for phi in angles)
        assert abs(brute-minimum)<2e-10
        theta=math.atan2(vv[1],vv[0])/2
        pf=complex(phase)
        vf=np.array([[math.cos(theta),pf*math.sin(theta)],
                     [-pf.conjugate()*math.sin(theta),math.cos(theta)]])
        uf=np.kron(np.eye(2),vf)
        yf=np.array(Y,dtype=complex)
        jj=uf.conj().T@np.array(Jc,dtype=complex)@uf
        N=float(GAMMA)/T*(256*np.trace(yf@yf@jj@yf@jj.conj().T)
                           +16*np.trace(yf@jj@yf@yf@jj.conj().T)).real
        qq=float(ss)+(1-2*float(ss))*math.sin(theta)**2
        actual_angle_part=float(A0)*qq-N
        constant_angle_part=float(A0)/2-float(GG[0,0])
        err=abs(actual_angle_part-(constant_angle_part+minimum))
        assert err<2e-12
        max_physical_identity_error=max(max_physical_identity_error,err)
        num_diagnostics.append(dict(rank=sum(j>0 for j in roots),phase=str(phase),
                                    branch=branch,error=err))

# Explicit exceptional cases of the abstract minimization formula.
for M,bv in [(np.diag([0.,2.]),np.array([1.,0.])),
             (np.diag([0.,2.]),np.array([0.,0.])),
             (2*np.eye(2),np.array([0.,0.])),
             (2*np.eye(2),np.array([1.,1.]))]:
    value,vv,branch=trust_minimum(M,bv)
    assert abs(vv@vv-1)<2e-12
    assert abs(value-(bv@vv-vv@M@vv))<2e-12

# Read exact existing Git objects, with lazy fetching and optional locks disabled.
env={**os.environ,'GIT_NO_LAZY_FETCH':'1','GIT_OPTIONAL_LOCKS':'0'}
bindings=[]
for repo,pin,expected,files in [
    ('/Users/macstudio/omega/trureturing','898d7c358388',
     '898d7c35838866b83dbbcd50b52fae0b78ba35e8',[
      'Blueprint/D5/S3/Quantum/Semigroups/WuTwoTemperatureCubicPhysicalBridge.md',
      'Blueprint/D5/S3/Quantum/Semigroups/WuTwoTemperatureCubicDeficit.md',
      'Blueprint/D5/S3/Quantum/Semigroups/WuCubicAngularCertificate.md',
      'Blueprint/D5/S3/Quantum/Semigroups/WuAlignedCubicOrbit.md']),
    ('/Users/macstudio/omega/trureturing-source-theories','d592750534',
     'd5927505341dd344fcdfaa698926507354e2c67b',[
      'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md',
      'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_II.md'])]:
    commit=subprocess.run(['git','-C',repo,'rev-parse','--verify',pin+'^{commit}'],
                          env=env,check=True,capture_output=True,text=True).stdout.strip()
    assert commit==expected
    for file in files:
        raw=subprocess.run(['git','-C',repo,'show',pin+':'+file],
                           env=env,check=True,capture_output=True).stdout
        if file.endswith('CONTINUATION_II.md'):
            assert b'Theorem 76.1' in raw and b'10000059728699063' in raw
        if file.endswith('OCCUPATION_TRANSFER.md'):
            assert b'Theorem 45.2' in raw and b'23/1000' in raw
        bindings.append(dict(repo=repo,commit=commit,path=file,bytes=len(raw),
                             sha256=hashlib.sha256(raw).hexdigest()))
pred=HERE.parent/'next-wu-post-0545-frontier-20261204/proof-cold-orbit-extension.txt'
raw=pred.read_bytes()
bindings.append(dict(path=str(pred),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()))
source=HERE/'external-source-excerpt.txt'
assert source.is_file()
source_text=source.read_text()
assert all(s in source_text for s in ['2610.33686v1','Conjecture 3.14','Remark 3.15','(3.54)','(3.55)'])

out=dict(status='PASS_EXACT_ALGEBRA_AND_RATIONAL_CONTINUATIONS',
         scope='New proof checks only; historical theorems are inherited, not replayed.',
         derivative_upper=str(C),continuations=continuations,
         curvature_obstruction=dict(R='outer([1,-14,2,7],[1,-14,2,7])/250',
                                    s='1/50',q='109/2000',
                                    strict_rational_upper=str(curvature_upper),
                                    diagnostic_curvature=exact_curvature_float),
         exact_checks=dict(symbolic_curvature=True,symbolic_stationary_quartic=True,
                           arbitrary_phase_rotation=True,
                           rank_1_2_3_4_original_matrix_cases=12),
         floating_point_diagnostics=dict(not_a_certificate=True,cases=num_diagnostics,
                                        max_original_matrix_error=max_physical_identity_error,
                                        abstract_singular_cases_checked=3),
         source_bindings=bindings,
         external_source_excerpt_sha256=hashlib.sha256(source.read_bytes()).hexdigest())
(HERE/'check-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['status','derivative_upper','continuations','curvature_obstruction','exact_checks']},indent=2))
print('PASS: exact original matrices at ranks 1--4; 12 circle-minimum diagnostics; singular cases; pinned source bindings.')
