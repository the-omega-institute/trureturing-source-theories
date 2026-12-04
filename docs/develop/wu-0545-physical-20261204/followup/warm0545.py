"""Finite certified warm-gain updates using already proved spectral inputs.

The conditional direct/completion inequalities are the literal inherited
joint_warm_gain inequalities. S1 and S3 from the inherited sharpening proof
give a stronger beta and projection-angle input for those same inequalities.
For each cap c, min(c-2,conditional_gain) is an ALL-energy gain. Only the
listed finite caps/updates are used; no limiting fixed point is assumed.
"""
from fractions import Fraction as Q
import certificate as C

R=C.R
I=C.I


def conditional(a,b,l,r,cap,sharp=True):
    assert cap>=2
    s,v=I(a,b),I(l,r)
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    assert u.lo>0 and (I(cap)*u).hi*3<=C.SCALE
    residual,w,t,trace2=R.joint_thermal_bounds(s,v,cap)
    beta=(t-I(8).sqrt()*w.sqrt())/3 if sharp else t/3-w.sqrt()
    assert beta.lo>eta.sqrt().hi
    if sharp:
        gapbeta=beta-eta.sqrt()
        dg=(gapbeta**2+4*u).sqrt()
        eps=(2*u/(dg*(dg+gapbeta))).sqrt().cap(s.sqrt()/beta)
    else:
        eps=(u.sqrt()/(beta-eta.sqrt())).cap(s.sqrt()/beta)
    assert 2*eps.hi<C.SCALE
    offsq=9*(1-trace2)
    assert offsq.lo>0
    off=(1-4*eps**2).sqrt()*offsq.sqrt()-2*eps*(9*residual/u).sqrt()
    z=I(2).sqrt()*(eta.sqrt()/beta).cbrt()
    assert off.lo>0 and z.hi<C.SCALE
    zu=I(Q(z.hi,C.SCALE))
    gap=(1-zu)**2*(1+4*zu+zu**2)/(9*(1+zu+zu**2)**2)
    direct=gap*I(Q(off.lo,C.SCALE))**2/4
    d=1-4*u/(1-s-u)
    completion=gap*(1-4*eps**2)*offsq*d/(4*d+36*gap*eps**2)
    return direct,completion


def gain(a,b,l,r,inherited,details=False):
    best=max(inherited,R.joint_warm_gain(a,b,l,r))
    records=[]
    caps=[Q(41,20),Q(21,10),Q(11,5)]
    # Three actual finite adaptive updates, with small rational endpoints.
    # A cap above the currently proved floor may improve that floor.
    for j in range(6):
        cap=caps[j] if j<3 else 2+best+Q(1,10000)
        try:
            direct,completion=conditional(a,b,l,r,cap,True)
            low=max(direct.lo,completion.lo)
            rounded=Q(low*10**9//C.SCALE,10**9)
            accepted=max(Q(0),min(cap-2,rounded))
            best=max(best,accepted)
            records.append(dict(cap=str(cap),direct=direct.show(),completion=completion.show(),
                                accepted=str(accepted)))
        except (AssertionError,ZeroDivisionError):
            records.append(dict(cap=str(cap),domain_certified=False))
    return (best,records) if details else best
