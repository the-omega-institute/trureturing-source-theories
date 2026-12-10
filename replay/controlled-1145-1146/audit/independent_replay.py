#!/usr/bin/env python3
"""Independent exact symbolic/rational replay of ../controlled/proof.txt.

Run: python3 -B independent_replay.py
Requires SymPy. No floating-point assertion, Lean, network, repository mutation,
or input from the separate Pro review. Analytic quantifiers are proved in the
adjacent theory-appendix.txt; finite examples are additional cross-checks.
"""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, localcontext
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from pathlib import Path
import json
import sympy as S

ROOT = Path(__file__).resolve().parent
PIN = "63a3e9fc7fc0e0445a585a5aa36f9329e873ff51"
BITS = 400
GRID = 1 << BITS
LOG_TERMS = 150
certificates = []


def exact(name, expression):
    assert S.simplify(expression) == 0, (name, expression)
    certificates.append(name)


def symbolic():
    # All powers, arbitrary real complex coordinates: a Hessian SOS identity.
    x, y, H, J, k = S.symbols("x y H J k", real=True)
    d, p = S.symbols("d p", positive=True)
    r2 = x*x + y*y
    f = r2**(p/2)*d**(1-p)
    v = S.Matrix([H, J, k])
    hess = (v.T*S.hessian(f, (x, y, d))*v)[0]
    W = S.Matrix([H-k*x/d, J-k*y/d])
    sos = p*r2**(p/2-1)/d**(p-1)*(W.dot(W))
    sos += p*(p-2)*r2**(p/2-2)/d**(p-1)*(x*W[0]+y*W[1])**2
    # Divide each term by one common positive factor. Combining powers is
    # legitimate on this check's domain d>0, r2>0; X=0 is handled analytically.
    normalized = S.Add(*[
        S.powsimp(term/(r2**(p/2-2)*d**(-p-1)), force=True)
        for term in S.Add.make_args(S.expand(hess-sos))])
    exact("perspective Hessian SOS, all p=2n>=2 (away from X=0)",
          S.factor(normalized))
    # At X=0, p=2 is quadratic and p>=4 has zero Hessian in X.
    n = S.symbols("n", integer=True, positive=True)
    exact("Feynman/gamma coefficient after integration in s",
          S.expand_func(S.gamma(2*n)/(2*n-1)-S.gamma(2*n-1)))
    exact("diagonal beta normalization, all integer n>=1",
          S.expand_func(S.gamma(2*n-1)/S.gamma(2*n)-1/(2*n-1)))

    # Weighted variance and exact inverse dual form, tested symbolically at m=3.
    al = S.symbols("alpha0:3", positive=True)
    h = S.symbols("h", positive=True)
    A = sum(al)
    one = S.ones(3, 1)
    avec = S.Matrix(al)
    D = S.diag(*al)
    M = S.diag(*[1/a for a in al])-h*one*one.T
    Minv = D + h/(1-h*A)*avec*avec.T
    exact("quadratic inverse / Sherman-Morrison", S.trace((M*Minv-S.eye(3)).T*(M*Minv-S.eye(3))))
    # The paper's centered formula equals the inverse form for every complex f.
    fr = S.Matrix(S.symbols("f0:3", real=True))
    fi = S.Matrix(S.symbols("g0:3", real=True))
    c = S.Matrix(S.symbols("c0:3", real=True))
    for part, label in [(fr, "real"), (fi, "imaginary")]:
        fb = (avec.T*part)[0]/A
        cf = (c.T*part)[0]
        dual = (part-fb*one).dot(D*(part-fb*one))+(fb-cf)**2/(1/A-h)
        functional = part-cf*one
        exact(f"centered dual formula ({label} part)",
              S.factor(dual-(functional.T*Minv*functional)[0]))

    # Exact variance at arbitrary positive d_i, complex real/imaginary split.
    ds = S.symbols("d0:3", positive=True)
    for part in (fr, fi):
        total = sum(part)
        exact("quadratic merging variance",
              sum(part[i]**2/ds[i] for i in range(3))-total**2/sum(ds)
              -sum((part[i]-ds[i]*total/sum(ds))**2/ds[i] for i in range(3)))

    # Scalar inequality: a global rational derivative sign certificate.
    s = S.symbols("s", positive=True)
    psi = s*s-1-2*S.log(s)
    G = psi-12*(s-1)**2/(s*s+5)
    derivative = 2*(s-1)**3*(s**3+3*s*s+15*s+25)/(s*(s*s+5)**2)
    exact("sharp scalar rational derivative certificate", S.diff(G, s)-derivative)
    exact("scalar minimum at s=1", G.subs(s, 1))
    exact("scalar Jensen polynomial factorization",
          (s*s+5)*((s+2)**2+9)-12*(s+2)**2
          -(s-1)**2*(s*s+6*s+17))
    exact("continuous scalar ratio at s=1", S.limit((s-1)**2/psi, s, 1)-S.Rational(1,2))

    # The small eigenvalue, without assuming a positive Schur residual.
    b, u, w, R = S.symbols("b u w R", positive=True)
    lam = ((1-b)*u+b*w-S.sqrt(((1-b)*u-b*w)**2+4*b*(1-b)*R))/2
    poly = S.series(lam, b, 0, 3).removeO().expand()
    exact("low eigenvalue first coefficient", poly.coeff(b,1)-(w-R/u))
    exact("low eigenvalue second coefficient", poly.coeff(b,2)+R*(u*w-R)/u**3)

    # Nonlinear entropy coefficient = weighted JS, cellwise then normalized.
    t, U, W = S.symbols("t U W", positive=True)
    V = t*U+(1-t)*W
    cell = t*U*(S.log(U)+1)+(1-t)*W*(S.log(1-t)+S.log(W))-V*S.log(V)
    js = t*U*S.log(U/V)+(1-t)*W*S.log(W/V)
    exact("aligned nonlinear JS coefficient cell identity",
          S.expand_log(cell-js-t*U-(1-t)*W*S.log(1-t), force=True))
    # Critical leakage contributes additively; no Taylor division by its size.
    ell, kap, nonlinear = S.symbols("ell kappa nonlinear", positive=True)
    exact("critical V=kappa/ell contribution", ell*(kap/ell)+nonlinear-(kap+nonlinear))

    delta = S.symbols("delta", positive=True)
    A0sq = (1-S.sqrt(1-delta**2))/2
    Duv = -S.log(1-delta**2)/2
    exact("nested sharp scalar limit", S.limit(A0sq/Duv, delta, 0, dir="+")-S.Rational(1,2))
    def entcontrast(z):
        return ((1+z)*S.log(1+z)+(1-z)*S.log(1-z))/2
    JS = (1-t)*entcontrast(delta/(1-t))-entcontrast(delta)
    exact("nonlinear symmetric-profile coefficient", S.limit(JS/delta**2, delta, 0)-t/(2*(1-t)))
    exact("nonlinear symmetric-profile score", S.limit(4*t*A0sq/JS, delta, 0)-2*(1-t))

    # Physical Petz sandwich: cancellation of the actual retained Q.
    q0, q1, U, V = S.symbols("q0 q1 U V", positive=True)
    aa, bb, xr, xi = S.symbols("a b xr xi", real=True)
    P = S.Matrix([[aa,xr+S.I*xi],[xr-S.I*xi,bb]])
    Broot = S.diag(S.sqrt(q0*U),S.sqrt(q1*V))
    Qi = S.diag(1/S.sqrt(q0),1/S.sqrt(q1))
    Y = Broot*Qi*P*Qi*Broot
    target = S.Matrix([[aa*U,S.sqrt(U*V)*(xr+S.I*xi)],
                       [S.sqrt(U*V)*(xr-S.I*xi),bb*V]])
    exact("actual Petz sandwich, including complex phase", S.trace((Y-target).conjugate().T*(Y-target)))


def floor_grid(v):
    v = F(v)
    return F((v.numerator*GRID)//v.denominator, GRID)


def ceil_grid(v):
    return -floor_grid(-F(v))


@dataclass(frozen=True)
class I:
    lo: F
    hi: F

    @staticmethod
    def point(v):
        v = F(v)
        return I(v,v)

    @staticmethod
    def bounds(lo,hi):
        assert lo <= hi
        return I(floor_grid(lo),ceil_grid(hi))

    def __add__(self, other):
        other = other if isinstance(other,I) else I.point(other)
        return I.bounds(self.lo+other.lo,self.hi+other.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi,-self.lo)

    def __sub__(self,other):
        return self+(-other if isinstance(other,I) else -I.point(other))

    def __rsub__(self,other):
        return I.point(other)+(-self)

    def __mul__(self,other):
        other = other if isinstance(other,I) else I.point(other)
        products = [x*y for x in (self.lo,self.hi) for y in (other.lo,other.hi)]
        return I.bounds(min(products),max(products))

    __rmul__ = __mul__

    def __truediv__(self,other):
        other = other if isinstance(other,I) else I.point(other)
        assert not other.lo <= 0 <= other.hi
        return self*I.bounds(1/other.hi,1/other.lo)

    def overlaps(self,other):
        return max(self.lo,other.lo) <= min(self.hi,other.hi)


def sqrt_fraction(q):
    q = F(q)
    assert q >= 0
    if not q:
        return I.point(0)
    k = isqrt((q.numerator*GRID*GRID)//q.denominator)
    lo = F(k,GRID)
    return I(lo,lo if lo*lo==q else F(k+1,GRID))


def log_unit(q):
    """Exact outward atanh-series enclosure, q in [1,2]."""
    assert 1 <= q <= 2
    z = I.point((q-1)/(q+1))
    z2 = z*z
    power = z
    total = I.point(0)
    for j in range(LOG_TERMS):
        total += power/F(2*j+1)
        power *= z2
    tail = 2*power/(F(2*LOG_TERMS+1)*(I.point(1)-z2))
    return I.bounds(2*total.lo,2*total.hi+tail.hi)


LOG_TWO = None


def log_fraction(q):
    assert q > 0
    power = 0
    while q < 1:
        q *= 2
        power -= 1
    while q > 2:
        q /= 2
        power += 1
    return log_unit(q)+power*LOG_TWO


def log_interval(v):
    assert v.lo > 0
    return I(log_fraction(v.lo).lo,log_fraction(v.hi).hi)


def ylog(v):
    if v.hi == 0:
        return I.point(0)
    assert v.lo > 0
    return v*log_interval(v)


def entropy(A,B,r2):
    """Tr(T log T), by certified two-eigenvalue formula; r2=|X|^2."""
    det = A*B-r2
    assert A>0 and B>0 and det>=0
    high = (I.point(A+B)+sqrt_fraction((A-B)**2+4*r2))/2
    low = I.point(det)/high if det else I.point(0)
    return ylog(high)+ylog(low)


def norm2(z):
    return z[0]*z[0]+z[1]*z[1]


def cadd(z,w):
    return (z[0]+w[0],z[1]+w[1])


def cmul(v,z):
    return (v*z[0],v*z[1])


def clogmean(A,B):
    return I.point(1/A) if A==B else log_fraction(A/B)/(A-B)


def decimal(q):
    with localcontext() as ctx:
        ctx.prec = 18
        return str(Decimal(q.numerator)/Decimal(q.denominator))


def interval_json(v):
    return {"lower":str(v.lo),"upper":str(v.hi),
            "display":[decimal(v.lo),decimal(v.hi)]}


def physical_case(name,a,u,v,z,q0=F(2,3)):
    """Actual Umegaki loss, actual Petz output, and independent C reduction."""
    b = 1-a
    assert sum(u)==sum(v)==1 and len(u)==len(v)==len(z)
    x = (sum(w[0] for w in z),sum(w[1] for w in z))
    c = []
    for U,V in zip(u,v):
        nr,dr = isqrt((U*V).numerator),isqrt((U*V).denominator)
        assert F(nr*nr,dr*dr)==U*V
        c.append(F(nr,dr))
    fine_ent = I.point(0)
    diag_source = I.point(0)
    reference_pairing = I.point(0)
    matched_reference_pairing = I.point(0)
    E = I.point(0)
    his = []
    e = I.point(0)
    singular = 0
    for U,V,X,C in zip(u,v,z,c):
        A,B = a*U,b*V
        det = A*B-norm2(X)
        assert det>=0
        singular += det==0
        fine_ent += entropy(A,B,norm2(X))
        diag_source += A*log_fraction(A)+B*log_fraction(B)
        reference_pairing += A*log_fraction(q0*U)+B*log_fraction((1-q0)*V)
        matched_reference_pairing += A*log_fraction(a*U)+B*log_fraction(b*V)
        his.append(clogmean(A,B))
        E += his[-1]*norm2(X)
        residual = cadd(X,cmul(-C,x))
        e += 2*sqrt_fraction(norm2(residual))
    coarse_ent = entropy(a,b,norm2(x))
    actual_delta = fine_ent-reference_pairing-coarse_ent+a*log_fraction(q0)+b*log_fraction(1-q0)
    reduced_delta = fine_ent-diag_source-coarse_ent+a*log_fraction(a)+b*log_fraction(b)
    matched_delta = fine_ent-matched_reference_pairing-coarse_ent+a*log_fraction(a)+b*log_fraction(b)
    assert actual_delta.overlaps(reduced_delta), name
    assert actual_delta.overlaps(matched_delta), name
    assert actual_delta.lo>0, name
    E -= clogmean(a,b)*norm2(x)
    assert E.lo>0, name
    assert actual_delta.hi>=E.lo, name
    score = e*e/actual_delta
    # In two flags the real PSD dual quadratic is maximized by f=(1,+/-1).
    # Complex tests are included: the single relative phase enters affinely
    # through its cosine. Product profiles instead use the closed quotient.
    assert len(u)==2
    if u==v:
        imbalance=max(F(0),2*max(u)-1)
        optimal_coefficient=4*I.point(1-imbalance**2)/clogmean(a,b)
    else:
        al=[I.point(1)/hh for hh in his]
        At=sum(al)
        kk=I.point(1)/At-clogmean(a,b)
        assert kk.lo>0
        possibilities=[]
        for sign in (-1,1):
            fs=[1,sign]
            fb=sum(aa*ff for aa,ff in zip(al,fs))/At
            cf=sum(cc*ff for cc,ff in zip(c,fs))
            centered=sum(aa*(ff-fb)*(ff-fb) for aa,ff in zip(al,fs))
            possibilities.append(4*(centered+(fb-cf)*(fb-cf)/kk))
        optimal_coefficient=I(max(q.lo for q in possibilities),max(q.hi for q in possibilities))
    assert score.hi<optimal_coefficient.lo, name
    def sr(q):
        return S.Rational(q.numerator,q.denominator)
    blocks=[S.Matrix([[sr(a*U),sr(X[0])+S.I*sr(X[1])],
                      [sr(X[0])-S.I*sr(X[1]),sr(b*V)]]) for U,V,X in zip(u,v,z)]
    noncommuting_blocks=blocks[0]*blocks[1]!=blocks[1]*blocks[0]
    assert norm2(x)<=a*b
    row = {"name":name,"singular_source_blocks":singular,
           "a":str(a),"b":str(b),"u":list(map(str,u)),"v":list(map(str,v)),
           "coherences":[list(map(str,w)) for w in z],"q0":str(q0),
           "independent_matched_environment_q0":str(a),
           "matched_and_unmatched_actual_losses_overlap":True,
           "noncommuting_source_blocks":noncommuting_blocks,
           "noncommuting_retained_P_Q":bool(norm2(x) and q0!=F(1,2)),
           "actual_loss":interval_json(actual_delta),
           "quadratic_energy":interval_json(E),"error":interval_json(e),
           "score":interval_json(score),"loss_over_energy":interval_json(actual_delta/E),
           "exact_two_flag_optimal_coefficient":interval_json(optimal_coefficient)}
    print(name+": score in ["+decimal(score.lo)+", "+decimal(score.hi)+"]")
    return row


def physical_checks():
    global LOG_TWO
    LOG_TWO = log_unit(F(2))
    u,v = [F(9,25),F(16,25)],[F(16,25),F(9,25)]
    rows = []
    rows.append(physical_case("faithful complex finite",F(4,5),u,v,
                             [(F(1,25),F(2,25)),(F(-1,50),F(1,100))]))
    rows.append(physical_case("two singular source blocks",F(4,5),u,v,
                             [(F(72,625),F(96,625)),(F(-24,125),F(0))]))
    # Full support, complex phase and amplitude far smaller than sqrt(b).
    k = 1000
    a, rootab = F(k*k,1+k*k),F(k,1+k*k)
    amp = rootab/F(10**35)
    rows.append(physical_case("rare super-small complex amplitude",a,u,v,
                             [cmul(U*amp,(F(3,5),F(4,5))) for U in u]))
    for k in (10,100,1000):
        a,rootab = F(k*k,1+k*k),F(k,1+k*k)
        rows.append(physical_case(f"aligned nonlinear t=1/4 k={k}",a,u,v,
                                 [(rootab*U/2,F(0)) for U in u]))
        rows.append(physical_case(f"aligned supported boundary t=9/16 k={k}",a,u,v,
                                 [(rootab*U*F(3,4),F(0)) for U in u]))
    for scale in (1,10**8):
        z=(F(3,100*scale),F(4,100*scale))
        rows.append(physical_case(f"product centered complex scale={scale}",F(1,2),
                                 [F(1,2)]*2,[F(1,2)]*2,[z,cmul(-1,z)]))
    return rows


def main():
    assert __debug__, "Run with assertions enabled."
    symbolic()
    print(f"PASS: {len(certificates)} exact symbolic identities")
    rows=physical_checks()
    result={"theory_pin":PIN,"proof_sha256":sha256((ROOT/'../controlled/proof.txt').read_bytes()).hexdigest(),
            "replay_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),
            "sympy_version":S.__version__,"symbolic_certificates":certificates,
            "arithmetic":{"kind":"outward rational dyadic intervals","bits":BITS,"log_terms":LOG_TERMS,
                          "log_tail":"2*z^(2N+1)/((2N+1)*(1-z^2)); range reduced to 1<=x<=2"},
            "physical_checks":rows,
            "scope":"Exact identity replay and finite certified examples; universal analytic quantifiers are in theory-appendix.txt. No Lean or external acceptance."}
    (ROOT/'replay.json').write_text(json.dumps(result,indent=2)+'\n')
    print(f"PASS: {len(rows)} actual physical loss/return interval checks")


if __name__ == '__main__':
    main()
