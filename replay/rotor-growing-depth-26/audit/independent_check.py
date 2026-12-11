"""Small independent exact/interval audit; no simulation or author-code imports.

Run: python3 -B independent_check.py
Mathematical estimates, measurable controls and limits are checked in review.txt.
"""
from fractions import Fraction as Q
from hashlib import sha256
from math import comb, factorial
from pathlib import Path
import os
import subprocess
from mpmath import iv

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
THEORY = Path('/Users/macstudio/omega/trureturing-source-theories')
PIN = 'ba770bc4521b82e020a0b5950444d17f916e9ef3'
SOURCE_PIN = '54c867f2c750996f34b751b073f30c39212cb8a3'
ENV = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0')


def git(*args):
    return subprocess.check_output(['git', *args], cwd=THEORY, env=ENV)


def blob(path):
    return git('show', PIN + ':' + path)


def check_sources():
    expected = {
        'docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK.md':
            '7a50409297df96e9097609f2e858666c8291cec61c14ff5a5366e50920619a91',
        'docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK_CONTINUATION_I.md':
            '7c6c3e068703fb9b66ece8dde0c36915d45796835de3f06af7d2fb39737741cf',
    }
    for path, digest in expected.items():
        data = blob(path)
        assert sha256(data).hexdigest() == digest
        # The old pin is used only to identify the cited bytes, not as a
        # second mutable or alternative mathematical baseline.
        assert git('rev-parse', PIN + ':' + path) == git(
            'rev-parse', SOURCE_PIN + ':' + path)
        print('SOURCE', path, digest)
    prior = {
        'crossdomain-next-dec11/rotor/proof.txt':
            'e31b81ee4d4bf94877c8b8ceaf623dbf785283ed53ad3b774914da886a2679e1',
        'rotor-feedback-holonomy-next/proof.txt':
            'f2cbc60f46d0f3e34017a719d0eaee4f7721aef2f64128e9c3950c60607ec83a',
        'next-rotor-joint-stopping-scale-20261203/proof.txt':
            '73519f15a6b727f9b4e4efadb094a1dc5adce39ebfd50cbac33f159471f1c52a',
    }
    for path, digest in prior.items():
        data = (ROOT / path).read_bytes()
        assert sha256(data).hexdigest() == digest
        print('PRIOR', path, digest)
    assert blob('replay/rotor-design-chance-25/author/proof.txt') == (
        ROOT / 'crossdomain-next-dec11/rotor/proof.txt').read_bytes()
    print('PASS literal Theory #1226 preserved author bytes equal prior row-1 proof')
    print('TARGET SHA256', sha256((HERE.parent / 'rotor-full-feedback/proof.txt').read_bytes()).hexdigest())


def moments_and_heat():
    # Expand the Haar expectation directly, using even cosine moments.
    def moment(n):
        return {k: Q(comb(n, k) * comb(k, k // 2) *
                     comb(n-k, (n-k)//2)) for k in range(0, n+1, 2)}
    assert moment(2) == {0: 2, 2: 2}
    assert moment(4) == {0: 6, 2: 24, 4: 6}
    assert moment(6) == {0: 20, 2: 180, 4: 180, 6: 20}
    # Fourth cumulant coefficients in (a^4,a^2 b^2,b^4).
    assert [6-3*4, 24-3*8, 6-3*4] == [-6, 0, -6]

    # Independent formal heat derivatives. Keys are (power of t,
    # power of d, power of kappa4, spatial derivative order of psi).
    def plus(*items):
        ans = {}
        for p in items:
            for key, c in p.items():
                ans[key] = ans.get(key, Q(0)) + c
        return {key: c for key, c in ans.items() if c}
    def scale(p, c):
        return {key: v*c for key, v in p.items()}
    def shift(p, d=0, k=0, derivative=0):
        return {(t, a+d, b+k, r+derivative): c
                for (t, a, b, r), c in p.items()}
    def dt(p):
        ans = shift(scale(p, Q(1,2)), d=1, derivative=2)
        extra = {(t-1,d,k,r): t*c for (t,d,k,r),c in p.items() if t}
        return plus(ans,extra)
    F = {(0,0,0,0): Q(1), (1,0,1,4): Q(1,24)}
    F1,F2 = dt(F),dt(dt(F))
    assert F1 == plus(shift(scale(F,Q(1,2)),d=1,derivative=2),
                      {(0,0,1,4): Q(1,24)})
    assert F2 == plus(shift(scale(F,Q(1,4)),d=2,derivative=4),
                      {(0,1,1,6): Q(1,24)})
    time = plus(F,F1,scale(F2,Q(1,2)))
    # E F(s+D*) through fourth order, m4 = 3 d^2 + kappa4.
    space = plus(F,shift(scale(F,Q(1,2)),d=1,derivative=2),
                 shift(scale(F,Q(1,8)),d=2,derivative=4),
                 shift(scale(F,Q(1,24)),k=1,derivative=4))
    residual = plus(space,scale(time,-1))
    assert residual == {(0,1,1,6): Q(-1,48),
                        (1,0,2,8): Q(1,576)}
    assert all(r >= 6 for _,_,_,r in dt(F2))
    assert Q(60**2,1152*Q(1,2000)) == 6250
    # Integral from T to infinity of log(x)^3/x^2.
    p = [Q(6),Q(6),Q(3),Q(1)]
    assert [p[i] - ((i+1)*p[i+1] if i<3 else 0)
            for i in range(4)] == [0,0,0,1]
    print('PASS exact Haar moments, cumulant, heat derivatives and residual coefficients')
    print('PASS completed-square factor 6250 and summable-envelope antiderivative')


def interval_constants():
    iv.dps = 60
    L=1+iv.sqrt(2); eta=iv.exp(-L**2*iv.log(2)); B=iv.mpf('3.27')
    def rate(t): return 2*(iv.mpf('2.25')+eta**2-iv.cos(t)-2*eta*iv.cos(L*t))
    def deriv(t): return 2*iv.sin(t)+4*eta*L*iv.sin(L*t)
    def support(t):
        return 2*(iv.sqrt(iv.mpf('1.25')-iv.cos(t))+
                  iv.sqrt(1+eta**2-2*eta*iv.cos(L*t)))
    theta=iv.mpf(['3.22648','3.22650']); a=2*iv.pi/L
    assert iv.pi/2<a<iv.pi<B<3*iv.pi/2
    assert 2*iv.pi<L*iv.pi<L*B<3*iv.pi
    assert 2*(1+iv.cos(a))-8*eta>iv.mpf('.1427')
    assert 2*iv.cos(B)+4*eta*L**2 < iv.mpf('-1.57')
    assert deriv(iv.mpf('3.22648'))>0 and deriv(iv.mpf('3.22650'))<0
    d=rate(theta); c=rate(0)
    assert iv.mpf('6.4888')<d<iv.mpf('6.4890')
    T=4*iv.log(d/c)/(d-c)
    assert iv.mpf('.9679')<T<iv.mpf('.9680')
    assert iv.mpf('.00060')<support(B)-support(theta)<iv.mpf('.00061')
    # Explicit admissible constants for proof (8), over the whole action set.
    pi_deficit=iv.mpf('1.57')/2*(iv.mpf('3.22648')-iv.pi)**2
    assert pi_deficit>B**2/2000
    m4_lipschitz=27+24*(1+eta)**2+(12*(1+eta)**2+54)*2*eta*L
    assert m4_lipschitz<60
    assert 5+2*eta<iv.mpf('5.04')
    density=iv.exp(-d/16)/iv.sqrt(iv.pi*d)
    assert density>iv.mpf('.14')
    print('PASS global c0=1/2000, C0=60, support H<5.04')
    print('pi deficit lower:',pi_deficit)
    print('m4 derivative upper:',m4_lipschitz)
    print('d:',d,'T:',T)
    # Obstruction is rigorous with rational endpoints, not decimal erf cancellation.
    assert Q('6.4888')/8>Q('0.9')**2 and Q('6.4890')/8<1
    assert Q('0.9')**3/36 == Q(81,4000)>Q(1,50)
    print('PASS raw full-depth limiting error >81/4000>1/50 at U=1/2')
    return L,eta


def physical_rotor(L,eta):
    # Exact integer frequencies for z=(-L)^j(n-mL) in the basis (1,L^-1).
    def mul(u,v): return (u[0]*v[0]+2*u[1]*v[1],u[0]*v[1]+u[1]*v[0])
    def power(u,n):
        ans=(1,0)
        for _ in range(n): ans=mul(ans,u)
        return ans
    def conj(u): return (u[0],-u[1])
    def freq(z,j):
        r,s=mul(z,power((1,-1),j))
        return -s,r-s
    g=4*iv.pi**2; kappa=8*iv.log(2)/(g*L)
    beta=iv.mpf('.5'); sigma=1; c0=iv.log(2)
    assert 1/(2*beta)==sigma**2
    for j in (1,2,11,17):
        f0,f1=freq((1,0),j),freq((-1,1),j)
        assert abs(f0[0]*f1[1]-f1[0]*f0[1])==1
        # The exact reset quadratic form is 2 sqrt(2) j (a^2+b^2).
        for aa,bb in ((1,0),(0,1),(1,1),(2,-1)):
            z=(aa-bb,bb)
            zz=mul(z,z); zc=mul(conj(z),conj(z))
            u=mul((1,1),zz); v=mul((-1,1),zc)
            assert (j*(u[0]+v[0]),j*(u[1]+v[1])) == (0,2*j*(aa*aa+bb*bb))
        K=kappa*L**(-2*j)
        # sigma=1,c0=log2,gamma=K^(-1/2) realizes the exact OU K,V.
        # min(Sigma)/K > V/K and >1 proves Gamma and BOTH conditional
        # covariance matrices positive, without an ill-conditioned subtraction.
        minimum_over_K=(1+L**(-2))*j/(kappa*L)
        assert minimum_over_K>8*iv.log(2)-4>1
        attenuation=[iv.exp(-g*K*m*n) for m,n in (f0,f1)]
        phase=[2*iv.pi*abs(n)*iv.sqrt(K)/iv.sqrt(L*iv.log(2))
               for m,n in (f0,f1)]
        if j>=11:
            tol=iv.mpf('1e-7') if j==11 else iv.mpf('1e-11')
            assert abs(attenuation[0]-iv.mpf('.5'))<tol
            assert abs(attenuation[1]-eta)<tol
            assert abs(phase[0]-1)<tol and abs(phase[1]-L)<tol
        print('PHYSICAL row',j,'actual retained frequencies',f0,f1,
              'min(Sigma)/K',minimum_over_K)
    # Fixed x!=0 gives W=x^2+2xZ and P(W>0)=Phi(|x|/2);
    # Q>0 gives N(Q,4Q). At Q=0 the probability is zero, not Phi(0).
    # Test exact two-arm correction algebra, including arbitrarily small alpha.
    Hlo,Hhi=1-Q(2,10**9),1-Q(1,10**9)
    Flo,Fhi=Q(3,5),Q(1,5)
    u=(Hhi-Hlo)/(Flo-Fhi); Hp=Hhi+u*Fhi
    assert Hp==Hlo+u*Flo
    for alpha in (Q(1,2),Q(1,10**80)):
        p,q=alpha/Hp,u*alpha/Hp
        assert p+q<=1
        assert p*Hlo+q*Flo==p*Hhi+q*Fhi==alpha
    print('PASS original physical covariance/phase mapping and two-arm exact mixture algebra')
    print('Work-law continuum bounds and full-policy quantifiers are proved in review.txt.')


if __name__=='__main__':
    assert __debug__
    check_sources()
    moments_and_heat()
    physical_rotor(*interval_constants())
    print('ALL INDEPENDENT CHECKS PASSED (small exact/interval checks; no physical-row simulation)')
