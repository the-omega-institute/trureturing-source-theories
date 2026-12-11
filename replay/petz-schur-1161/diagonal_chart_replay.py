"""Independent lower-fixture replay for the chart-wide 43/8 upper theorem.

Exact rational arithmetic certifies the strict sign and scalar majorant;
mpmath recomputes the true finite reference root and entropy separately.
The lower coefficient itself retains XVII Theorem 1043.1 attribution.
"""
from fractions import Fraction as Q
from math import factorial
import json
import mpmath as mp
from physical_replay import (actual, assemble, adj, root, entropy, tr, tn,
                             kron, marginal, logpos, EPS)
from independent_interval import I


def main():
    rational_excess=sum((Q(16,7)**k)/factorial(k) for k in range(7))-9
    assert rational_excess==Q(3936328,5294205)>0
    # 43/8 - (5+v-2v^2/3) = (2/3)(v-3/4)^2 exactly.
    assert Q(2,3)*Q(3,4)**2==Q(43,8)-5
    assert -2*Q(2,3)*Q(3,4)==-1
    epsilon=Q(1,1000)
    fixed_target=4*(1-epsilon)*(I(Q(4,5))/I(9).log()+Q(9,10))
    assert fixed_target.lo>5
    mp.mp.dps=140
    eps=mp.mpf(1)/1000; w=1-eps
    p,q=mp.mpf(1)/10,mp.mpf(9)/10
    ell=(q-p)/mp.log(q/p); kappa=ell*mp.sqrt(w)
    target=4*w*(ell+q)
    rows=[]
    for u in [mp.mpf('1e-3'),mp.mpf('1e-6')]:
        a=mp.diag([w,eps]); tau=mp.diag([eps,w]); s=(1-u)*tau
        uu=mp.matrix([[0,mp.sqrt(u)],[0,0]])
        b=root(a)*uu; c=s+adj(uu)*uu
        m=assemble([[a,b],[adj(b),c]])
        cross=mp.matrix([[0,-kappa*mp.sqrt(u)],[0,0]])
        rho=assemble([[p*a,cross],[adj(cross),q*tau]])
        vals,_=mp.eighe(rho)
        assert min(vals)>0
        pm=mp.diag([p,q]); assert mp.norm(marginal(rho,2)-pm)<EPS
        assert abs(tr(b))<EPS and abs(tr(c)-1)<EPS
        h=assemble([[root(a),mp.zeros(2)],[adj(uu),root(s)]])
        ylim=adj(h)*kron(pm,mp.eye(2))*h
        delta=-entropy(rho)+entropy(pm)-tr(rho*assemble([[logpos(a),mp.zeros(2)],[mp.zeros(2),logpos(s)]]))
        elim=tn(rho-ylim)
        yy,dd,qt,_=actual(m,[0,1],rho,mp.mpf('1e-25'))
        expectedq=mp.diag([1,mp.mpf('1e-50')])/(1+mp.mpf('1e-50'))
        assert mp.norm(qt-expectedq)<EPS
        assert abs(dd-delta)<mp.mpf('1e-20')
        assert tn(yy-ylim)<mp.mpf('1e-20')
        score=tn(rho-yy)**2/dd
        assert score>5 and score<mp.mpf(43)/8
        rows.append(dict(u=str(u),actual_loss=str(dd),actual_residual=str(tn(rho-yy)),
                         actual_score=str(score),limit_score=str(elim**2/delta)))
    assert abs(mp.mpf(rows[-1]['actual_score'])-target)<mp.mpf('0.00001')
    print(json.dumps(dict(rational_exp_excess=str(rational_excess),
                         fixed_epsilon_target=fixed_target.report(),
                         inherited_zero_epsilon_target=str(4*(ell+q)),
                         finite_physical=rows),indent=2))


if __name__=='__main__':
    main()
