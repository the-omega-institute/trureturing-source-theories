#!/usr/bin/env python3
"""Bounded, single-process replay. Exact fractions plus small mpmath matrices.

Writes verification.json beside this script. No build, external process,
large tensor, or physical inverse-radius certification is performed.
"""
import os
for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
            'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[key] = '1'
from pathlib import Path
from fractions import Fraction as F
from math import comb, factorial
from itertools import product
import hashlib
import json
import subprocess
import mpmath as mp

mp.mp.dps = 75
OUT = Path(__file__).resolve().parent
# Publication-only plumbing: source reads are pinned; output stays beside this script.
REPO = Path(os.environ.get('JACOBI_THEORY_REPO', str(OUT.parent.parent)))
PIN = '69a89706fff14ae184c2e42d11af1789b3400ea7'
EXPECTED_SOURCES = {
    'docs/develop/theory/JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md':
        '944cd02c9147a44e832ebb00db9048704279df68827d665a9be04edb8d98d077',
    'docs/develop/theory/JACOBI_KMS_ACTIVE_LABEL_CUTOFF_CONTINUATION_I.md':
        'e91c5a97a27c54b8fe530a37f303e1d24a0ddcf79a17dd025ef4b12647704d6b',
    'docs/develop/theory/JACOBI_KMS_ACTIVE_LABEL_CUTOFF_CONTINUATION_II.md':
        '9949dc1fa567924c0bce74e58d13ba8c031daaea6dc8da595465818f7c3dbaf2',
    'replay/jacobi-105/audit.txt':
        '2a0985064a663662e8acecfa369d772e581f226c3b7d92828791e610e4c3cc0d',
    'replay/jacobi-105/correction.txt':
        '43b9b868f45bd9715b657bd3e40d875bba18a27f4503ff82ebe4c8e27565be0c',
}
CHECKS = []

def fmt(x):
    return mp.nstr(x, 40)

def check(name, value, detail=None):
    CHECKS.append(dict(name=name, passed=bool(value), detail=detail))
    if not value:
        raise AssertionError(name + ': ' + str(detail))

def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0

def mult(n0, n2, l):
    return factorial(n0+n2+l)//(factorial(n0)*factorial(n2)*factorial(l))

def exact_schur_checks():
    p = F(2, 5)
    V, beta, alpha = p*(1-p), (1-p)**2, p**2
    q = alpha/beta
    for m in range(1, 9):
        mass, dim = F(0), 0
        counts = {}
        for n0 in range(m+1):
            for n2 in range(m-n0+1):
                l = m-n0-n2
                pref = mult(n0, n2, l)
                for r in range(l//2+1):
                    v = choose(l, r)-choose(l, r-1)
                    d = l-2*r
                    dim += pref*v*(d+1)
                    norm = sum(q**k for k in range(d+1))
                    for L in range(0, min(d, 3)+1):
                        tail = sum(q**k for k in range(L+1, d+1))/norm
                        check('rational thermal tail m=%d d=%d L=%d' % (m,d,L),
                              tail <= q**(L+1)/(1-q))
                    for k in range(d+1):
                        w = pref*v*V**(n0+n2)*(alpha*beta)**r*beta**(d-k)*alpha**k
                        mass += w
                        key = (n0, r+d-k, r+k, n2)
                        counts[key] = counts.get(key, F(0))+w
        check('exact total dimension m=%d'%m, dim == 4**m)
        check('exact full Fock null mass m=%d'%m, mass == 1)
        for (n0,nH,nL,n2), val in counts.items():
            target = (F(factorial(m), factorial(n0)*factorial(nH)*
                        factorial(nL)*factorial(n2)) *
                      V**(n0+n2)*beta**nH*alpha**nL)
            check('exact multinomial coupling m=%d counts=%s'%(m,(n0,nH,nL,n2)),
                  val == target)

    # Exact rational trigonometric fixture: cos=4/5, sin=3/5.
    # Occupations (3/5,1/5): an exact gauge-invariant quasi-free density.
    u, B, A, w = F(8,25), F(12,25), F(2,25), F(3,25)
    bp = B*F(16,25)+A*F(9,25)
    ap = B*F(9,25)+A*F(16,25)
    off = (B-A)*F(12,25)
    check('exact rational full density mass', u+B+A+w == 1)
    check('exact rational quasi-free determinant', u*w == A*B)
    check('exact determinant under rotation', bp*ap-off*off == A*B)
    check('surrogate normalization defect exact',
          1-(u+bp+A*B/bp+w) == off*off/bp)
    for d in range(0, 7):
        tr = F(0)
        for k in range(d+1):
            val = sum(F(choose(d-k,i)*choose(k,i))*bp**(d-k-i)*ap**(k-i)*off**(2*i)
                      for i in range(min(k,d-k)+1))
            tr += val
            if d <= 4:
                # Independently sum tensor word entries for normalized symmetric vectors.
                words = [bits for bits in product((0,1), repeat=d) if sum(bits)==k]
                mat = ((bp, off), (off, ap))
                direct = sum((mpfprod([mat[x][y] for x,y in zip(a,b)])
                              for a in words for b in words), F(0))/len(words)
                check('rational symmetric tensor diagonal d=%d k=%d'%(d,k), val == direct)
        check('exact symmetric carrier trace d=%d'%d,
              tr == sum(B**(d-k)*A**k for k in range(d+1)))

    # Taylor algebra with rational formal coefficients: log(1-K sin^2(sh)).
    # G=(g-K)s^2 h^2 + [-(g-K)/3-K^2/2]s^4 h^4+O(h^6).
    for g,K,s in ((F(4,5),F(3,5),F(7)), (F(9,10),F(1,2),F(11,3))):
        z2, z4 = s*s, -s**4/F(3)
        quartic = g*z4-K*z4-K*K*z2*z2/F(2)
        check('exact formal quartic identity %s'%s,
              quartic == s**4*(-(g-K)/F(3)-K*K/F(2)))

    # log(x)>2(x-1)/(x+1) for x>1: derivative of the difference
    # equals (x-1)^2/[x(x+1)^2]. For x=9/4 this is xi>10/13.
    xi_lower = 2*(F(9,4)-1)/(F(9,4)+1)
    a_exact,delta_exact,Khalf = F(1,50),F(1,5),F(1,3)
    lower = xi_lower*(2*delta_exact*Khalf/a_exact-F(1,3))-F(1,2)
    check('exact rational gap bound ensures a<xi/2',a_exact<xi_lower/2)
    check('certified rational lower bound on quartic J1',lower==F(341,78) and lower>0,
          str(lower))

def mpfprod(items):
    result = F(1)
    for x in items:
        result *= x
    return result

p = mp.mpf(2)/5
V, alpha, beta, delta = p*(1-p), p*p, (1-p)**2, 1-2*p
xi = mp.log(beta/alpha)
theta = mp.log(p/(1-p))
a = mp.mpf('0.02')

def I1(t):
    return mp.log(1-p+p*mp.exp(t))-p*t

def I2(t):
    return mp.log(1+2*V*(mp.cosh(t)-1))

def I1prime(t):
    return p*mp.exp(t)/(1-p+p*mp.exp(t))-p

I = I1(a)
b = mp.findroot(lambda t: I2(t)-I, (a/mp.sqrt(2), a))
g1,g2 = xi-a,xi

def K(g):
    return 1-mp.exp(-g)

def kap(g):
    return g-K(g)

S = mp.sqrt(kap(g2))/(mp.sqrt(kap(g2))-mp.sqrt(kap(g1)))
C,D = S-1,mp.mpf(1)
Astar = kap(g1)*S*S
J1 = delta*g1*K(g1)/I1prime(a)-K(g1)**2/2-kap(g1)/3
J2 = -K(g2)**2/2-kap(g2)/3
Q1,Q2 = S**4*J1,(S-1)**4*J2

def logistic(t):
    return 1/(1+mp.exp(-t))

def rot(t):
    return mp.matrix([[mp.cos(t),-mp.sin(t)],[mp.sin(t),mp.cos(t)]])

def density(L):
    u,w = mp.det(mp.eye(2)-L),mp.det(L)
    result=mp.zeros(4)
    result[0,0],result[3,3]=u,w
    for i in range(2):
        for j in range(2):
            result[i+1,j+1]=L[i,j]-(w if i==j else 0)
    return result

def matrix_log(M):
    vals,U=mp.eigsy(M)
    return U*mp.diag([mp.log(x) for x in vals])*U.T

def tr(M):
    return sum(M[i,i] for i in range(M.rows))

rho=mp.diag([V,beta,alpha,V])
logrho=mp.diag([mp.log(V),mp.log(beta),mp.log(alpha),mp.log(V)])

def state(j,c,h):
    s = c if j==1 else c-1
    z = mp.sin(s*h)**2
    if j==1:
        t=mp.findroot(lambda t:I1(t)+delta*(xi-t)*z-I,(a,a*(1-mp.mpf('1e-4'))))
        eigs=(1-p,logistic(theta+t))
    else:
        t=mp.findroot(lambda t:I2(t)+delta*xi*z-I,(b,b*(1-mp.mpf('1e-4'))))
        eigs=(logistic(-theta+t),logistic(theta+t))
    R=rot(-s*h)
    tau=density(R*mp.diag(eigs)*R.T)
    u,w=tau[0,0],tau[3,3]
    M=mp.matrix([[tau[1,1],tau[1,2]],[tau[2,1],tau[2,2]]])
    ev,_=mp.eigsy(M)
    Al,Bl=ev[0],ev[1]
    g=mp.log(Bl/Al)
    bp,ap,x=M[0,0],M[1,1],M[0,1]
    qs=[u,bp,mp.det(M)/bp,w]
    P=[V,beta,alpha,V]
    f=[mp.log(P[k]/qs[k]) for k in range(4)]
    d=sum(P[k]*f[k] for k in range(4))
    G=g*z+mp.log(1-K(g)*z)
    return dict(t=t,tau=tau,u=u,w=w,M=M,Al=Al,Bl=Bl,g=g,z=z,
                bp=bp,ap=ap,x=x,qs=qs,f=f,d=d,G=G)

def diagspin(d,k,bp,ap,x):
    return sum(choose(d-k,i)*choose(k,i)*bp**(d-k-i)*ap**(k-i)*abs(x)**(2*i)
               for i in range(min(k,d-k)+1))

def numerical_checks():
    check('fixture S>3',S>3,fmt(S))
    check('quadratic loss tie',abs(Astar-kap(g2)*(S-1)**2)<mp.mpf('1e-65'))
    check('opposite quartic signs',Q1>0>Q2,[fmt(Q1),fmt(Q2)])
    check('positive covariance determinant',V*V*a*a*b*b>0)
    check('distinct marginal deviations',b*mp.sqrt(2*V)>a*mp.sqrt(V))
    states={}
    for hstr in ('0.000001','0.0000005','-0.0000005'):
        h=mp.mpf(hstr)
        for j in (1,2):
            for c in (C,(C+S)/2,S):
                st=state(j,c,h)
                ev,_=mp.eigsy(st['tau'])
                check('full-density faithfulness %s %d %s'%(hstr,j,fmt(c)),min(ev)>0)
                check('full-density normalization %s %d %s'%(hstr,j,fmt(c)),
                      abs(tr(st['tau'])-1)<mp.mpf('1e-67'))
                ent=tr(rho*(logrho-matrix_log(st['tau'])))
                check('actual full entropy exact root %s %d %s'%(hstr,j,fmt(c)),
                      abs(ent-I)<mp.mpf('1e-65'),fmt(ent-I))
                check('exact analytic center %s %d %s'%(hstr,j,fmt(c)),
                      abs(st['d']-(I-delta*st['G']))<mp.mpf('1e-65'))
                check('surrogate unnormalized exactly %s %d %s'%(hstr,j,fmt(c)),
                      abs(1-sum(st['qs'])-abs(st['x'])**2/st['bp'])<mp.mpf('1e-65'))
                check('center endpoint lower %s %d %s'%(hstr,j,fmt(c)),
                      st['d']>=state(j,S,h)['d']-mp.mpf('1e-65'))
                if c==S:
                    states[j,hstr]=st
    quartics=[]
    for j,Q in ((1,Q1),(2,Q2)):
        errors=[]
        for hstr in ('0.000001','0.0000005'):
            h=mp.mpf(hstr)
            st=states[j,hstr]
            measured=(st['G']-Astar*h*h)/h**4
            err=abs(measured-Q)
            errors.append(err)
            quartics.append(dict(j=j,h=hstr,coefficient=fmt(measured),
                                  predicted=fmt(Q),relative_error=fmt(err/abs(Q))))
            check('quartic coefficient sign j=%d h=%s'%(j,hstr),measured*Q>0)
            check('quartic numeric accuracy j=%d h=%s'%(j,hstr),err/abs(Q)<mp.mpf('0.00002'))
        check('quartic remainder ratio j=%d'%j,mp.mpf('3.98')<errors[0]/errors[1]<mp.mpf('4.02'),
              fmt(errors[0]/errors[1]))
        check('angle parity j=%d'%j,abs(states[j,'0.0000005']['d']-
              states[j,'-0.0000005']['d'])<mp.mpf('1e-65'))

    # Exact block likelihood identity on finite FULL (grouped) Fock powers.
    finite=[]
    h=mp.mpf('0.0001')
    for j in (1,2):
        st=state(j,S,h)
        for m in (2,4,6):
            pmass,qmass=mp.mpf(0),mp.mpf(0)
            measured_entropy,mean_remainder=mp.mpf(0),mp.mpf(0)
            maxerr=mp.mpf(0)
            for n0 in range(m+1):
                for n2 in range(m-n0+1):
                    l=m-n0-n2
                    pref=mult(n0,n2,l)
                    for r in range(l//2+1):
                        v=choose(l,r)-choose(l,r-1)
                        d=l-2*r
                        for k in range(d+1):
                            Fdk=diagspin(d,k,st['bp'],st['ap'],st['x'])
                            py=pref*v*V**(n0+n2)*(alpha*beta)**r*beta**(d-k)*alpha**k
                            qy=(pref*v*st['u']**n0*st['w']**n2*
                                mp.det(st['M'])**r*Fdk)
                            pmass+=py
                            qmass+=qy
                            N=(n0,r+d-k,r+k,n2)
                            L=mp.log(py/qy)
                            baseline=sum(N[i]*st['f'][i] for i in range(4))
                            rem=-mp.log(Fdk/st['bp']**d)+k*mp.log(mp.det(st['M'])/st['bp']**2)
                            maxerr=max(maxerr,abs(L-baseline-rem))
                            measured_entropy+=py*L
                            mean_remainder+=py*rem
            check('finite Fock normalized P j=%d m=%d'%(j,m),abs(pmass-1)<mp.mpf('1e-65'))
            check('finite Fock normalized Q j=%d m=%d'%(j,m),abs(qmass-1)<mp.mpf('1e-65'))
            check('finite exact likelihood remainder j=%d m=%d'%(j,m),maxerr<mp.mpf('1e-64'))
            check('actual unconditioned measured entropy identity j=%d m=%d'%(j,m),
                  abs(measured_entropy-m*st['d']-mean_remainder)<mp.mpf('1e-64'))
            finite.append(dict(j=j,m=m,null_mass=fmt(pmass),alternative_mass=fmt(qmass),
                               maximum_identity_error=fmt(maxerr),
                               measured_entropy=fmt(measured_entropy),
                               analytic_entropy_center=fmt(m*st['d']),
                               mean_logarithmic_remainder=fmt(mean_remainder)))

    return quartics,finite

def Phi(x):
    return mp.erfc(-x/mp.sqrt(2))/2

def phi(x):
    return mp.exp(-x*x/2)/mp.sqrt(2*mp.pi)

sigma1,sigma2=a*mp.sqrt(V),b*mp.sqrt(2*V)
corr=1/mp.sqrt(2)

def Gamma(x1,x2):
    # Plackett's one-dimensional correlation integral for the bivariate CDF.
    # This is used only at moderate finite thresholds in the switch fixture.
    t1,t2=x1/sigma1,x2/sigma2
    cov=mp.quad(lambda r:mp.exp(-(t1*t1-2*r*t1*t2+t2*t2)/(2*(1-r*r)))/
                (2*mp.pi*mp.sqrt(1-r*r)), [0,corr])
    return Phi(t1)+Phi(t2)-Phi(t1)*Phi(t2)-cov

def gaussian_checks():
    # Scale k so the critical quantile remains in a moderate range.
    k=(sigma2-sigma1)/(delta*(Q1-Q2))
    critical=Phi(-1)
    records=[]
    for eps in (mp.mpf('0.1'),critical,mp.mpf('0.3')):
        z=mp.sqrt(2)*mp.erfinv(2*eps-1)
        B1=-delta*Q1*k+sigma1*z
        B2=-delta*Q2*k+sigma2*z
        lo=min(B1,B2)-10*(sigma1+sigma2)
        hi=min(B1,B2)
        for _ in range(105):
            mid=(lo+hi)/2
            if Gamma(mid+delta*Q1*k,mid+delta*Q2*k)>eps:
                hi=mid
            else:
                lo=mid
        crossing=(lo+hi)/2
        check('Gaussian crossing residual epsilon='+fmt(eps),
              abs(Gamma(crossing+delta*Q1*k,crossing+delta*Q2*k)-eps)<mp.mpf('1e-28'))
        check('strict common error gap epsilon='+fmt(eps),crossing<min(B1,B2))
        t1=(crossing+delta*Q1*k)/sigma1
        t2=(crossing+delta*Q2*k)/sigma2
        independent=Phi(t1)+mp.quad(
            lambda z:phi(z)*Phi((t2-corr*z)/mp.sqrt(1-corr*corr)),
            [t1,mp.mpf(0),mp.inf])
        check('independent Gaussian conditional integral epsilon='+fmt(eps),
              abs(independent-eps)<mp.mpf('1e-28'))
        if eps<critical:
            check('branch 2 marginally worse below switch',B2<B1)
        elif eps>critical:
            check('branch 1 marginally worse above switch',B1<B2)
        else:
            check('exact Gaussian binary tie at switch',abs(B1-B2)<mp.mpf('1e-65'))
        records.append(dict(epsilon=fmt(eps),binary1=fmt(B1),binary2=fmt(B2),
                            common=fmt(crossing),binary_gap=fmt(min(B1,B2)-crossing)))
    # Algebraic demonstration of the strict large-k obstruction, using exact centers.
    obstruction=[]
    # These are three scalar root evaluations, not full m-copy computations.
    for m in (mp.mpf('1e40'),mp.mpf('1e60'),mp.mpf('1e80')):
        h=m**(-mp.mpf(1)/10)
        shifts=[]
        for j in (1,2):
            st=state(j,S,h)
            shifts.append(delta*mp.sqrt(m)*(st['G']-Astar*h*h))
        check('opposite divergent centered shifts m='+fmt(m),shifts[0]>0>shifts[1])
        obstruction.append(dict(m=fmt(m),h=fmt(h),normalized_shift1=fmt(shifts[0]),
                                 normalized_shift2=fmt(shifts[1])))
    return dict(k=fmt(k),critical_epsilon=fmt(critical),records=records,
                obstruction_scalar_rows=obstruction)

def main():
    git_env=dict(os.environ,GIT_NO_LAZY_FETCH='1',GIT_OPTIONAL_LOCKS='0')
    resolved=subprocess.check_output(['git','rev-parse','--verify',PIN+'^{commit}'],
                                     cwd=str(REPO),env=git_env,text=True).strip()
    check('requested exact Theory pin',resolved==PIN,resolved)
    sources=[]
    for rel,expected in EXPECTED_SOURCES.items():
        # Another owner may advance this shared read-only checkout. Read immutable
        # objects directly, with lazy fetch disabled, without changing its state.
        raw=subprocess.check_output(['git','show',PIN+':'+rel],cwd=str(REPO),env=git_env)
        digest=hashlib.sha256(raw).hexdigest()
        check('fixed source bytes '+rel,digest==expected,digest)
        sources.append(dict(path=rel,commit=PIN,bytes=len(raw),sha256=digest))
    original_rel='replay/jacobi-105/proof.txt'
    raw=subprocess.check_output(['git','show',PIN+':'+original_rel],cwd=str(REPO),env=git_env)
    check('original supplied author proof bytes',hashlib.sha256(raw).hexdigest()==
          '7748c24c2396e4376cd046fb8bc8f721433d552cae56d043237f2b761fbc34be')
    sources.append(dict(path=original_rel,commit=PIN,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()))
    exact_schur_checks()
    quartics,finite=numerical_checks()
    gauss=gaussian_checks()
    result=dict(pin=PIN,
                source_reads='Immutable git show at the exact pin, with lazy fetch and optional locks disabled',
                scope='One fixed null-axis Schur PVM; all postprocessings and all original continuum costs',
                fixture_is_not_a_physical_inverse_radius_certificate=True,
                arithmetic='Exact rational checks and 75-digit mpmath; no directed intervals',
                source_receipts=sources,
                fixture={name:fmt(value) for name,value in
                         (('p',p),('a',a),('b',b),('C',C),('D',D),('S',S),('I',I),
                          ('Astar',Astar),('J1',J1),('J2',J2),('Q1',Q1),('Q2',Q2),
                          ('sigma1',sigma1),('sigma2',sigma2))},
                quartic_checks=quartics,finite_full_density_checks=finite,
                gaussian_switch=gauss,checks_passed=len(CHECKS),checks=CHECKS)
    (OUT/'verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({key:result[key] for key in ('pin','checks_passed','fixture',
                     'quartic_checks','finite_full_density_checks','gaussian_switch')},indent=2))

if __name__=='__main__':
    main()
