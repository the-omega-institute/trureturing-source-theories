"""Two-sided rational enclosures for exact relaxed physical lower functions.

These functions do not assert attainment by a density matrix. They allow an
enclosure failure to be distinguished from a genuine failure of the scalar
relaxation, while checking its conditional warm-energy consistency.
"""
from fractions import Fraction as Q
import certificate as C

I=C.I
R=C.R


def cold(s,q):
    x,y=s.cbrt(),(1-s).cbrt()
    xi=(q-s)/(1-2*s)
    assert 0<xi.lo<=xi.hi<C.SCALE//2
    aa,bb=y*y-x*x,y-x
    f1=(x*x+aa*xi)*(y-bb*xi)
    f2=(x+bb*xi)*(y*y-aa*xi)
    return R.COLD.GAMMA*(R.COLD.CC-R.COLD.LAM*q+256*(q-f1)+16*(q-f2))


def universal(sa,sb,vl,vr,qa,qb,ka,kb):
    s,v,q,k=I(sa,sb),I(vl,vr),I(qa,qb),I(ka,kb)
    u=s*(1-s)*v
    h=s*R.COLD.entropy((1-s)*v)+(1-s)*R.COLD.entropy(s*v)
    rec=C.P.recovery_interval(s,v)
    return cold(s,q)+R.COLD.THETA*k*u+R.COLD.ALPHA*(R.COLD.entropy(s)-h+rec)


source=C.formula_source
assert source.count('I(ka)')==1
source=source.replace('I(ka)','I.lift(ka)')
namespace=dict(C.NS)
exec(compile(source,'<same pointwise signed function, interval energy coordinate>','exec'),namespace)
scalar_signed=namespace['sharp_cold_formula']


def signed(sa,sb,vl,vr,qa,qb,ka,kb):
    k=I(ka,kb)
    return scalar_signed(sa,sb,vl,vr,qa,qb,k,k)+R.COLD.ALPHA*C.P.recovery_interval(I(sa,sb),I(vl,vr))


def gain_functions(sa,sb,vl,vr,ka,kb,sharp=True,details=False):
    """Enclose the POINTWISE unrounded gain functions, not tile-frozen ones."""
    s,v,k=I(sa,sb),I(vl,vr),I(ka,kb)
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    assert u.lo>0 and (k*u).hi*3<=C.SCALE
    residual,w,t,trace2=C.NS['joint_thermal_bounds'](s,v,k)
    beta=(t-I(8).sqrt()*w.sqrt())/3 if sharp else t/3-w.sqrt()
    assert beta.lo>eta.sqrt().hi
    gapbeta=beta-eta.sqrt()
    dg=(gapbeta**2+4*u).sqrt()
    eps=((2*u/(dg*(dg+gapbeta))).sqrt() if sharp else u.sqrt()/gapbeta).cap(s.sqrt()/beta)
    assert 2*eps.hi<C.SCALE
    offsq=9*(1-trace2)
    assert offsq.lo>0
    off=(1-4*eps**2).sqrt()*offsq.sqrt()-2*eps*(9*residual/u).sqrt()
    z=I(2).sqrt()*(eta.sqrt()/beta).cbrt()
    assert off.lo>0 and z.hi<C.SCALE
    gap=(1-z)**2*(1+4*z+z**2)/(9*(1+z+z**2)**2)
    direct=gap*off**2/4
    d=1-4*u/(1-s-u)
    completion=gap*(1-4*eps**2)*offsq*d/(4*d+36*gap*eps**2)
    if details:
        return dict(direct=direct,completion=completion,epsilon=eps,gap=gap,
                    a=(1-4*eps**2).sqrt()*offsq.sqrt(),d=d,residual_ratio=residual/u)
    return direct,completion


def tilted(sa,sb,qa,qb):
    s,q=I(sa,sb),I(qa,qb)
    cc,tt=I(R.CEXP),I(R.TILT)
    d=cc*tt+(1-cc*tt)*s
    e=1-(1-1/tt)*s
    dual=-s*d.log()-(1-s)*e.log()
    return cold(s,q)+R.COLD.ALPHA*dual


def universal_q_derivative(sa,sb,qa,qb):
    s,q=I(sa,sb),I(qa,qb)
    x,y=s.cbrt(),(1-s).cbrt()
    aa,bb=y*y-x*x,y-x
    xi=(q-s)/(1-2*s)
    d1=aa*y-bb*x*x-2*aa*bb*xi
    d2=bb*y*y-aa*x-2*aa*bb*xi
    return R.COLD.GAMMA*(-R.COLD.LAM+272-(256*d1+16*d2)/(1-2*s))


def allowed_energy(s,v):
    """Find a rational k strictly satisfying the conditional gain constraints.

This chooses and checks one finite rational k; it is not a fixed-point
assumption in any physical certificate.
"""
    lo,hi=Q(2),Q(21,10)
    for _ in range(42):
        k=(lo+hi)/2
        direct,comp=gain_functions(s,s,v,v,k,k)
        floor=2+Q(max(direct.lo,comp.lo),C.SCALE)
        ceiling=2+Q(max(direct.hi,comp.hi),C.SCALE)
        if k<floor:lo=k
        elif k>ceiling:hi=k
        else:break
    k=hi+Q(1,10**10)
    direct,comp=gain_functions(s,s,v,v,k,k)
    assert (I(k)-2).lo>max(direct.hi,comp.hi)
    return k


def values(s,v,q,k):
    return universal(s,s,v,v,q,q,k,k),signed(s,s,v,v,q,q,k,k)
