"""Independent audit replay; exact algebra is evidence, finite matrix probes are diagnostics."""
from pathlib import Path
import hashlib
import json
import os
import subprocess
import sympy as s
import numpy as np

ROOT=Path(__file__).resolve().parent
REPO = Path(os.environ.get("WU_THEORY_REPO", ROOT))
PIN='35bb2b06a3847e1a424a004c90520fb8bb20ddb7'
REL='docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_IV.md'
source=subprocess.check_output(['git','--no-optional-locks','show',PIN+':'+REL],cwd=REPO,env={**os.environ,'GIT_NO_LAZY_FETCH':'1','GIT_OPTIONAL_LOCKS':'0'})
assert hashlib.sha256(source).hexdigest() == "88f73903b0c44a2b0fcdcd352e6ed98d8d2767da72c502c09f8b25492ac39caa"
proof=(ROOT/'../hot-sum-proof.txt').read_bytes()
Q=s.Rational
X,li,lk=s.symbols('X li lk',positive=True)
r=s.symbols('r',positive=True)
b=1-r
literal=X*li+lk-X**b*li**b*lk**r-X**r*li**r*lk**b
paired=((X*li)**r-lk**r)*((X*li)**b-lk**b)
assert s.simplify(s.expand_power_base(s.expand(paired-literal)))==0
q,t,h=s.symbols('q t h',real=True)
lower=(q-Q(1,2))**2+Q(13,20)*q
qstar=s.solve(s.diff(lower,q),q)[0]
tracial=s.factor(lower.subs(q,qstar))
assert qstar==Q(7,40) and tracial==Q(351,1600)
assert s.expand(lower-tracial-(q-Q(7,40))**2)==0
exp_partial=sum(Q(7,10)**k/s.factorial(k) for k in range(4))
assert exp_partial==Q(12013,6000)>2
# Rebuild the polynomial by integrating the ODE bound, not copied coefficients.
lo=t-t**3/3
upper=s.integrate(1-lo**2,(t,0,t))
assert s.expand(upper)==t-t**3/3+Q(2,15)*t**5-t**7/63
U=s.expand(upper+t**7/63)
L=s.expand(U-t/2+s.integrate(U,(t,0,t))/2)
assert L==t/2+t**2/4-t**3/3-t**4/24+Q(2,15)*t**5+t**6/90
assert s.expand(s.diff(L,t)-(Q(1,2)-t**2-t**3/6))==t/2+Q(2,3)*t**4+t**5/15
cap=Q(2,5)
assert Q(1,2)-cap**2-cap**3/6==Q(247,750)>0
S=s.expand(L.subs(t,Q(1,5)+h)+L.subs(t,Q(1,5)-h))
assert S==Q(603619,2812500)+Q(191,1875)*h**2+Q(59,300)*h**4+h**6/45
assert all(c>=0 for c in s.Poly(S,h).all_coeffs())
loss=s.factor(L.subs(t,cap))
margin=s.factor(tracial-loss)
assert loss==Q(153992,703125)
assert margin==Q(16387,45000000)>0

# Literal signed 4-by-4 matrices, with known zero powers preserved exactly.
e=np.array([[0.,1.],[0.,0.]],complex)
Z=np.diag([1.,-1.])
JUMPS=[np.kron(e,np.eye(2)),np.kron(Z,e)]
rng=np.random.default_rng(20261205)
frames=[np.eye(3,dtype=complex)]
for _ in range(3):
    A=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
    frames.append(np.linalg.qr(A)[0])
spectra=[np.array(x) for x in ([1.,0.,0.],[.27,.73,0.],[.13,.31,.56],[.2,.2,.6])]
ps=[1.01,np.sqrt(2.),2.,np.pi,6.,101.]
betas=[(0.,0.),(.8,0.),(.4,.4),(.61,.19),(.04,.71)]
errors={k:0. for k in ('signed_spectral','thermal_energy','thermal_entropy','thermal_net','compression_trace','compression_determinant','p2_tracial_row')}
minimum_comparison=float('inf'); minimum_deficit=float('inf'); minimum_p2_lower=float('inf')
count=0

def trace(a):
    z=np.trace(a)
    assert abs(z.imag)<1e-10
    return float(z.real)

def coeff(p,beta):
    r=1/p; b=1-r; X=np.exp(beta)
    return 1/(2*r*b*(1+X)),X

def energy(p,beta,rho,pr,pb,J):
    gamma,X=coeff(p,beta)
    return gamma*(trace(rho@(X*J@J.conj().T+J.conj().T@J))-X**(1-1/p)*trace(pb@J@pr@J.conj().T)-X**(1/p)*trace(pr@J@pb@J.conj().T))

def alpha(p,beta):
    if beta==0: return .5
    r=1/p; b=1-r
    return np.expm1(-r*beta)*np.expm1(-b*beta)/(-np.expm1(-beta))/(2*r*b*beta)

for U3 in frames:
 for lam3 in spectra:
    full=np.zeros((4,4),complex); full[0,0]=1.; full[1:,1:]=U3
    lam=np.r_[0.,lam3]
    def power(a): return (full*lam**a)@full.conj().T
    rho=power(1.); sq=power(.5)
    entropy=-sum(x*np.log(x) for x in lam if x>0)
    D0=2*np.log(2.)-entropy
    tracialE=sum(energy(2.,0.,rho,sq,sq,J) for J in JUMPS)
    # At p=2 and zero temperature, a single scalar a determines the orbit value.
    roots=np.sqrt(lam3); x=abs(U3[2,:])**2; a=roots@x
    if roots.max()>roots.min():
      i=int(np.argmin(roots)); k=int(np.argmax(roots))
      xb=np.zeros(3); xb[i]=(roots[k]-a)/(roots[k]-roots[i]); xb[k]=1-xb[i]
    else: xb=np.array([1.,0.,0.])
    f=lambda xx: 2-2*(roots@xx)*(sum(roots)-roots@xx)-D0/2
    errors['p2_tracial_row']=max(errors['p2_tracial_row'],abs(f(x)-f(xb)),abs(f(x)-(tracialE-D0/2)))
    for beta in betas:
      Dbeta=-entropy+sum(np.log1p(np.exp(-bta))+bta*trace(rho@J@J.conj().T) for bta,J in zip(beta,JUMPS))
      E2=sum(energy(2.,bta,rho,sq,sq,J) for bta,J in zip(beta,JUMPS))
      minimum_p2_lower=min(minimum_p2_lower,E2-Dbeta/2)
      for bta,J in zip(beta,JUMPS):
        z=trace(rho@J@J.conj().T); T=trace(sq@J@sq@J.conj().T); tj=bta/2
        assert 0<=z+1e-14 and z<=1+1e-14 and T>=-1e-14
        Ej=energy(2.,bta,rho,sq,sq,J); E0=energy(2.,0.,rho,sq,sq,J)
        formula=1+np.tanh(tj)*(2*z-1)-2/np.cosh(tj)*T
        dDj=np.log1p(np.exp(-bta))-np.log(2.)+bta*z
        errors['thermal_energy']=max(errors['thermal_energy'],abs(Ej-formula))
        errors['thermal_entropy']=max(errors['thermal_entropy'],abs(dDj-(np.log(np.cosh(tj))+2*tj*(z-.5))))
        net=(2*np.tanh(tj)-tj)*(z-.5)+2*(1-1/np.cosh(tj))*T-np.log(np.cosh(tj))/2
        errors['thermal_net']=max(errors['thermal_net'],abs(Ej-E0-dDj/2-net))
      for p in ps:
        r=1/p; b=1-r; pr=power(r); pb=power(b)
        Ep=0.
        for bta,J in zip(beta,JUMPS):
          gamma,X=coeff(p,bta); Jspec=full.conj().T@J@full
          us=X*lam[:,None]; vs=lam[None,:]
          paired=float(np.sum(abs(Jspec)**2*(us**r-vs**r)*(us**b-vs**b))/(2*r*b*(1+X)))
          actual=energy(p,bta,rho,pr,pb,J)
          errors['signed_spectral']=max(errors['signed_spectral'],abs(actual-paired))
          Ep+=actual
        minimum_comparison=min(minimum_comparison,Ep-E2)
        delt=Ep-alpha(p,max(beta))*Dbeta
        minimum_deficit=min(minimum_deficit,delt)
        assert Ep-E2>-1e-10 and delt>=float(margin)-1e-10
        # Replay the attained 2-by-2 compression, including determinant.
        gam=[]; A=[]; B=[]; H=[]
        al=alpha(p,max(beta))
        for bta in beta:
          gj,X=coeff(p,bta); gam.append(gj); A.append(gj*X**b); B.append(gj*X**r); H.append(gj*(X-1)-al*bta)
        a=lam3**r@x; c=lam3**b@x; qv=lam3@x
        C=sum(gam)+al*entropy-al*sum(np.log1p(np.exp(-np.array(beta))))
        F=C+H[1]*(1-qv)-A[1]*a*(sum(lam3**b)-c)-B[1]*c*(sum(lam3**r)-a)
        dvec=(H[0]-H[1])*lam3-(A[0]-A[1])*a*lam3**b-(B[0]-B[1])*c*lam3**r
        # u1 and u2 spectral rows give an ON basis for the g-row complement.
        basis=U3[:2,:].conj().T
        Qmat=F*np.eye(2)+basis.conj().T@np.diag(dvec)@basis
        sc=(1-x)@dvec
        dc=sum(x[i]*dvec[(i+1)%3]*dvec[(i+2)%3] for i in range(3))
        errors['compression_trace']=max(errors['compression_trace'],abs(trace(Qmat)-(2*F+sc)))
        errors['compression_determinant']=max(errors['compression_determinant'],abs(np.linalg.det(Qmat).real-(F*F+F*sc+dc)))
        assert abs(Qmat[0,0].real-delt)<1e-10
        assert np.linalg.eigvalsh(Qmat).min()>=float(margin)-1e-10
        count+=1
assert max(errors.values())<1e-10
report={
 'pin':PIN,'source_path':REL,'source_sha256':hashlib.sha256(source).hexdigest(),
 'proof_sha256':hashlib.sha256(proof).hexdigest(),
 'exact':{'q_min':str(qstar),'tracial_gap':str(tracial),'loss_polynomial':str(L),'centered_sum':str(S),'loss_cap':str(loss),'margin':str(margin),'determinant_lower_bound':str(margin**2),'exp_partial':str(exp_partial),'L_derivative_lower_bound':str(Q(247,750))},
 'diagnostics':{'matrix_cases':count,'max_identity_errors':errors,'minimum_Ep_minus_E2':minimum_comparison,'minimum_original_deficit':minimum_deficit,'minimum_E2_minus_D_half':minimum_p2_lower,'scope':'Finite deterministic checks support identities only; continuum inequalities are proved in review.txt.'},
 'status':'PASS'
}
(ROOT/'replay-output.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
