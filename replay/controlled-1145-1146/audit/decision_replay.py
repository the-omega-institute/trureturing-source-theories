#!/usr/bin/env python3
"""Independent exact replay of collective.txt and phase-deficiency.txt.

Run with assertions: python3 -B decision_replay.py
Reuses only this seat's rational interval primitives from independent_replay.py.
No author replay, Pro output, floating-point assertion, Lean or network.
Schur LAN and the cyclic radius theorem are published inputs, not discoveries.
"""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from math import comb, factorial
import json
import sympy as S

from independent_replay import I, sqrt_fraction, interval_json, decimal

ROOT=Path(__file__).resolve().parent
PIN='63a3e9fc7fc0e0445a585a5aa36f9329e873ff51'
IDENTITIES=[]


def exact(name,expr):
    assert S.simplify(expr)==0,(name,expr)
    IDENTITIES.append(name)


def sr(q):
    q=F(q)
    return S.Rational(q.numerator,q.denominator)


def symbolic():
    a,b,u,v,wr,wi=S.symbols('a b u v wr wi',positive=True)
    d=a*u+b*v
    beta=b*v/d
    # Both real coordinates are arbitrary in these polynomial identities.
    wr,wi=S.symbols('wr wi',real=True)
    w=wr+S.I*wi
    c=S.conjugate(w)/S.sqrt(u*v)
    normalized=S.Matrix([[a*u/d,S.sqrt(a*b)*w/d],
                         [S.sqrt(a*b)*S.conjugate(w)/d,b*v/d]])
    canonical=S.Matrix([[1-beta,S.sqrt(a*b*u*v)*S.conjugate(c)/d],
                        [S.sqrt(a*b*u*v)*c/d,beta]])
    exact('exact conditional M_(conj(w)/sqrt(uv), beta) identification',
          S.trace((normalized-canonical).conjugate().T*(normalized-canonical)))
    exact('conditional Poisson intensity, before count averaging',
          v*(1-S.conjugate(c)*c)-(v-(wr*wr+wi*wi)/u))
    exact('conditional coherent amplitude, with lower-left phase',
          S.sqrt(v)*c-S.conjugate(w)/S.sqrt(u))
    n=S.symbols('n',integer=True,nonnegative=True)
    exact('common count intensity expectation',d*n*beta-n*b*v)

    # Rank-one weighted difference: the exact Helstrom block polynomial.
    p,q,c=S.symbols('p q c',positive=True)
    T=S.Matrix([[p-q*c*c,-q*c*S.sqrt(1-c*c)],
                [-q*c*S.sqrt(1-c*c),-q*(1-c*c)]])
    z=S.symbols('z')
    exact('weighted pure-pair Helstrom characteristic polynomial',
          T.charpoly(z).as_expr()-(z*z-(p-q)*z-p*q*(1-c*c)))
    exact('weighted pure-pair trace-norm discriminant',
          (p-q)**2+4*p*q*(1-c*c)-((p+q)**2-4*p*q*c*c))

    # Cyclic rank-one radius/KKT algebra for an arbitrary active prefix.
    R,A,V=S.symbols('R A V',positive=True)
    k=S.symbols('k',integer=True,positive=True)
    exact('active-prefix radius quadratic',
          S.factor((A*A/(1+k*R)+V/R-1)*R*(1+k*R))
          -(-k*R*R+(A*A+k*V-1)*R+V))
    rootp=S.symbols('sqrt_p',positive=True)
    C=(1+k*R)/A
    qi=C*rootp-R
    exact('active KKT gradient is common',rootp**2/(qi+R)**2-1/C**2)
    exact('active normalization',C*A-k*R-1)
    # The finite Fourier projector, all labels and all residue classes.
    for L in range(3,11):
        w=S.symbols('omega')
        modulus=S.cyclotomic_poly(L,w)
        for j in range(L):
            conjphase=w**((-j)%L)
            exact(f'phase conjugation L={L}, label={j}',
                  S.rem(w**j*conjphase-1,modulus,w))
        for residue in range(L):
            # Check the roots-of-unity filter on one complete period.
            for photon in range(L):
                poly=sum(w**((h*(photon-residue))%L) for h in range(L))
                exact(f'residue Fourier filter L={L}, r={residue}, n={photon}',
                      S.rem(poly-(L if photon==residue else 0),modulus,w))

    # Exact finite flag inverse with an arbitrary phase, including all labels.
    A,B,X,Y=S.symbols('A B X Y',real=True)
    M=S.Matrix([[A,X+S.I*Y],[X-S.I*Y,B]])
    Z=S.diag(1,-1)
    minus=Z*M*Z
    exact('flag read/Z/discard is exactly inverse to fair restoration',
          S.trace(((M+Z*minus*Z)/2-M).conjugate().T*((M+Z*minus*Z)/2-M)))
    # Kraus maps 4->2 and 2->4, with their completeness equations.
    Kplus=S.Matrix([[1,0,0,0],[0,1,0,0]])
    Kminus=S.Matrix([[0,0,1,0],[0,0,0,-1]])
    exact('forward finite flag map Kraus completeness',
          S.trace((Kplus.T*Kplus+Kminus.T*Kminus-S.eye(4))**2))
    Lplus=Kplus.T/S.sqrt(2)
    Lminus=Kminus.T/S.sqrt(2)
    exact('reverse finite flag map Kraus completeness',
          S.trace((Lplus.T*Lplus+Lminus.T*Lminus-S.eye(2))**2))


def schur_checks():
    q=S.symbols('q')
    checked=0
    for n in range(17):
        total=0
        dimension=0
        for ell in range(n//2+1):
            D=comb(n,ell)-(comb(n,ell-1) if ell else 0)
            degree=n-2*ell
            dimension+=D*(degree+1)
            mass=D*sum((1-q)**(n-ell-j)*q**(ell+j) for j in range(degree+1))
            total+=mass
            # Avoid division at q=0 by clearing the exact powers.
            ratio=(1-S.Rational(ell,n-ell+1))
            rhs=comb(n,ell)*ratio*sum((1-q)**(n-ell-j)*q**(ell+j) for j in range(degree+1))
            assert S.expand(mass-rhs)==0
            if ell:
                assert mass.subs(q,0)==0
            else:
                assert mass.subs(q,0)==1
            checked+=1
        assert dimension==2**n
        assert S.expand(total-1)==0
    print(f'PASS: {checked} finite Schur masses, 17 normalizations/dimensions, including singular q=0')
    return checked


def sq(x):
    if x.lo>=0:
        return I.bounds(x.lo*x.lo,x.hi*x.hi)
    if x.hi<=0:
        return I.bounds(x.hi*x.hi,x.lo*x.lo)
    return I.bounds(0,max(x.lo*x.lo,x.hi*x.hi))


def sqrtI(x):
    assert x.lo>=0
    return I(sqrt_fraction(x.lo).lo,sqrt_fraction(x.hi).hi)


def exp_neg(lam,terms=220):
    lam=F(lam)
    assert lam>=0
    if not lam:
        return I.point(1)
    assert lam<F(terms+2)
    term=F(1)
    total=F(1)
    for j in range(1,terms+1):
        term*=lam/F(j)
        total+=term
    nextterm=term*lam/F(terms+1)
    tail=nextterm/(1-lam/F(terms+2))
    return I.bounds(1/(total+tail),1/total)


def residue_probabilities(lam,L,terms=220):
    lam=F(lam)
    eneg=exp_neg(lam,terms)
    subtotal=[F(0)]*L
    term=F(1)
    subtotal[0]=term
    for j in range(1,terms+1):
        term*=lam/F(j)
        subtotal[j%L]+=term
    tail=term*lam/F(terms+1)/(1-lam/F(terms+2))
    return [I.bounds(eneg.lo*s,eneg.hi*(s+tail)) for s in subtotal]


def prefix_intervals(p):
    L=len(p)
    order=sorted(range(L),key=lambda r:p[r].lo+p[r].hi,reverse=True)
    assert all(p[order[j]].lo>p[order[j+1]].hi for j in range(L-1))
    for k in range(1,L+1):
        active=order[:k]
        active_sum=sum(sqrtI(p[r]) for r in active)
        V=sum((p[r] for r in order[k:]),I.point(0))
        if k==L:
            R=(sq(active_sum)-1)/k
        else:
            B=1-sq(active_sum)-k*V
            R=(-B+sqrtI(sq(B)+4*k*V))/(2*k)
        if R.lo<=0:
            continue
        C=(1+k*R)/active_sum
        candidates=[C*sqrtI(p[r])-R for r in range(L)]
        if all(candidates[r].lo>0 for r in active) and all(candidates[r].hi<0 for r in order[k:]):
            weights=[candidates[r] if r in active else I.point(0) for r in range(L)]
            total=sum(weights,I.point(0))
            assert total.lo<=1<=total.hi
            return {'active_residues':active,'order':order,'radius':interval_json(R),
                    'q_by_original_residue':[interval_json(x) for x in weights]}
    raise AssertionError(('no certified active prefix',L,p))


def exact_prefix_examples():
    cases=[('one active',[S.Rational(98,100),S.Rational(1,100),S.Rational(1,100)]),
           ('two active',[S.Rational(100,137),S.Rational(36,137),S.Rational(1,137)]),
           ('all active',[S.Rational(9,17),S.Rational(4,17),S.Rational(4,17)]),
           ('uniform orthogonal',[S.Rational(1,4)]*4),
           ('zero active-boundary weight',[S.Rational(15,16),S.Rational(3,80),S.Rational(1,40)])]
    output=[]
    for name,p in cases:
        order=sorted(range(len(p)),key=lambda r:p[r],reverse=True)
        matches=[]
        for k in range(1,len(p)+1):
            active=order[:k]
            A=sum(S.sqrt(p[r]) for r in active)
            V=sum(p[r] for r in order[k:])
            B=1-A*A-k*V
            R=S.simplify((-B+S.sqrt(B*B+4*k*V))/(2*k))
            if R==0:
                continue
            weights=[S.simplify((1+k*R)*S.sqrt(p[r])/A-R) if r in active else S.Integer(0) for r in range(len(p))]
            inactive=[S.simplify((1+k*R)*S.sqrt(p[r])/A-R) for r in order[k:]]
            # SymPy's exact algebraic sign is decisive for these rational cases.
            if not all(w.is_nonnegative is True for w in weights):
                continue
            if not all(w.is_nonpositive is True for w in inactive):
                continue
            assert S.simplify(sum(weights)-1)==0
            assert S.simplify(sum(p[r]/(R+weights[r]) for r in range(len(p)))-1)==0
            matches.append({'k':k,'R':str(R),'q':list(map(str,weights))})
        assert matches,name
        if name=='zero active-boundary weight':
            assert {m['k'] for m in matches}=={1,2}
            assert all(m['R']=='1/4' for m in matches)
        output.append({'name':name,'p':list(map(str,p)),'compatible_prefixes':matches})
    print('PASS: exact active-prefix cases, including tied/zero-boundary weights')
    return output


def poisson_mass(lam,n,eneg):
    if not lam:
        return I.point(1 if n==0 else 0)
    return eneg*(lam**n/F(factorial(n)))


def helstrom_block(p,q,c2):
    if not p.hi or not q.hi:
        return I.point(0)
    rad=sq(p-q)+4*p*q*(1-c2)
    assert rad.lo>=0
    out=(p+q-sqrtI(rad))/4
    return I.bounds(max(F(0),out.lo),min(out.hi,min(p.hi,q.hi)/2))


def helstrom_case(name,u,v,z,kappa=F(2),cutoff=26):
    total=(sum(x[0] for x in z),sum(x[1] for x in z))
    norm=lambda x:x[0]*x[0]+x[1]*x[1]
    t=norm(total)
    s=[V-norm(Z)/U for U,V,Z in zip(u,v,z)]
    y=[(1-t)*V for V in v]
    A=F(0)
    for U,V,Z in zip(u,v,z):
        C=S.sqrt(sr(U*V))
        assert C.is_Rational
        C=F(int(S.numer(C)),int(S.denom(C)))
        residual=(Z[0]-C*total[0],Z[1]-C*total[1])
        A+=norm(residual)/U
    assert all(x>=0 for x in s+y) and A>=0
    rates0=[kappa*x for x in s]
    rates1=[kappa*x for x in y]
    e0=[exp_neg(x) for x in rates0]
    e1=[exp_neg(x) for x in rates1]
    c2=exp_neg(kappa*A)
    masses0=[[poisson_mass(rate,n,eneg) for n in range(cutoff+1)] for rate,eneg in zip(rates0,e0)]
    masses1=[[poisson_mass(rate,n,eneg) for n in range(cutoff+1)] for rate,eneg in zip(rates1,e1)]
    risk=I.point(0)
    for i in range(cutoff+1):
        for j in range(cutoff+1):
            risk+=helstrom_block(masses0[0][i]*masses0[1][j],
                                 masses1[0][i]*masses1[1][j],c2)
    # Outside the retained square, each block risk is <= (p+q)/4.
    tail0=1-sum(masses0[0],I.point(0))*sum(masses0[1],I.point(0))
    tail1=1-sum(masses1[0],I.point(0))*sum(masses1[1],I.point(0))
    radius=I.bounds(risk.lo,risk.hi+(max(F(0),tail0.hi)+max(F(0),tail1.hi))/4)
    assert 0<radius.lo<=radius.hi<F(1,2)
    print(f'{name}: certified limiting Helstrom risk [{decimal(radius.lo)}, {decimal(radius.hi)}]')
    return {'name':name,'kappa':str(kappa),'source_rates':list(map(str,rates0)),
            'return_rates':list(map(str,rates1)),'rotation_A':str(A),
            'pure_overlap_squared':interval_json(c2),'count_cutoff_per_flag':cutoff,
            'risk':interval_json(radius),'tail_risk_upper':str((max(F(0),tail0.hi)+max(F(0),tail1.hi))/4)}


def main():
    assert __debug__
    symbolic()
    print(f'PASS: {len(IDENTITIES)} exact symbolic identities, with every cyclic phase label for L=3,...,10')
    schur=schur_checks()
    prefixes=exact_prefix_examples()
    pois=[]
    for L,lam in [(3,F(1,100)),(3,F(1)),(4,F(1,10)),(5,F(1)),(7,F(3)),(8,F(10))]:
        row=prefix_intervals(residue_probabilities(lam,L))
        row.update({'L':L,'lambda':str(lam)})
        pois.append(row)
        print(f'cyclic L={L}, lambda={lam}: active={row["active_residues"]}, R~{row["radius"]["display"][0]}')
    u,v=[F(9,25),F(16,25)],[F(16,25),F(9,25)]
    helstrom=[helstrom_case('aligned, unequal marked rates',u,v,[(U/2,F(0)) for U in u]),
              helstrom_case('aligned, one zero source rate',u,v,[(U*F(3,4),F(0)) for U in u]),
              helstrom_case('complex, unequal total rates',u,v,[(F(1,10),F(1,5)),(F(-1,20),F(1,40))])]
    inputs={name:sha256((ROOT/'../controlled'/name).read_bytes()).hexdigest() for name in ['proof.txt','collective.txt','phase-deficiency.txt']}
    result={'theory_pin':PIN,'input_sha256':inputs,'replay_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
            'arithmetic_dependency_sha256':sha256((ROOT/'independent_replay.py').read_bytes()).hexdigest(),
            'symbolic_identities':IDENTITIES,'schur_sector_cases':schur,'exact_prefix_examples':prefixes,
            'poisson_residue_prefix_cases':pois,'physical_limit_helstrom_cases':helstrom,
            'scope':'Ordinary proofs. Published Schur comparison and XIV 966.2 radius are reused. Finite exact checks do not replace their analytic quantifiers.'}
    (ROOT/'decision-replay.json').write_text(json.dumps(result,indent=2)+'\n')
    print('PASS: decision replay complete; no floating-point assertion')


if __name__=='__main__':
    main()
