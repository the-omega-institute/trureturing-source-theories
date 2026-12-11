#!/usr/bin/env python3
"""Exact original seven-edge witness family and endpoint transport checks."""
from fractions import Fraction as F
from itertools import product, permutations
from collections import defaultdict, Counter
from pathlib import Path
import json
from flint import arb, ctx
ctx.prec, ctx.threads = 256, 1


def profile(w):
    backbone = [w[0]]
    loops = [0]*3
    parity = [0]*9
    for j,i in zip(w,w[1:]):
        parity[3*i+j] ^= 1
        if i == j:
            loops[i] += 1
        else:
            backbone.append(i)
    return tuple(backbone), tuple(loops), tuple(parity)


def main():
    groups = defaultdict(list)
    cells = Counter()
    for word in product(range(3),repeat=8):
        back, loops, parity = profile(word)
        groups[(back,loops)].append(word)
        cells[(word[0],word[-1],parity)] += 1
    planes = []
    for back in sorted({b for b,_ in groups}):
        if set(back) != set(range(3)):
            continue
        if len(back) == 4:
            pads = [None]
        elif len(back) == 3:
            pads = list(range(3))
        else:
            continue
        for pad in pads:
            u,v = {},{}
            base = [int(i == pad) for i in range(3)]
            for vertex in range(3):
                loops = tuple(base[i]+4*int(i == vertex) for i in range(3))
                words = groups[(back,loops)]
                for w in words:
                    u[w] = F(1,len(words))
            for unused in range(3):
                loops = tuple(base[i]+2*int(i != unused) for i in range(3))
                words = groups[(back,loops)]
                for w in words:
                    v[w] = F(2,len(words))
            s = sum(x*x for x in u.values())
            vv = sum(x*x for x in v.values())
            assert not (u.keys() & v.keys())
            assert (s,vv) == ((F(11,5),F(20,3)) if pad is None else (F(3),F(12)))
            assert sum(u.values()) == 3 and sum(v.values()) == 6
            pars = {profile(w)[2] for w in u.keys() | v.keys()}
            assert len(pars) == 1
            par = next(iter(pars))
            cellwords = cells[(back[0],back[-1],par)]
            count = len(u)+len(v)
            quadratic = F(9)/s+F(36)/vv
            assert F(1,cellwords)*quadratic*F(79,72)**7 < 1
            planes.append((u,v,(cellwords,count,str(s),str(vv),str(quadratic))))
    assert len(planes) == 36
    distribution = Counter(p[2] for p in planes)
    expected = {(21,14,'11/5','20/3','522/55'):6,
                (23,14,'11/5','20/3','522/55'):12,
                (19,6,'3','12','6'):12,
                (15,6,'3','12','6'):6}
    assert dict(distribution) == expected
    known = {(frozenset(u.items()),frozenset(v.items())) for u,v,_ in planes}
    for perm in permutations(range(3)):
        for u,v,_ in planes:
            transform = lambda w:tuple(perm[i] for i in w)
            mapped = (frozenset((transform(w),x) for w,x in u.items()),
                      frozenset((transform(w),x) for w,x in v.items()))
            assert mapped in known

    def chart(d,s,i,j,angle):
        return arb(74+3*(i == j))/225+s*(1-d)*(2*arb.pi()*(i-j)/3).sin()/225+(1+d)*(angle+2*arb.pi()*(i+j)/3).cos()/225
    checks = 0
    for eps in (-1,1):
        for shift in range(3):
            perm = tuple((eps*i+shift)%3 for i in range(3))
            for d,s,i,j in product((0,1),(-1,1),range(3),range(3)):
                angle = arb(2)/7
                lhs = chart(d,s,perm[i],perm[j],angle)
                rhs = chart(d,s*eps,i,j,eps*angle+4*arb.pi()*eps*shift/3)
                assert (lhs-rhs).contains(0)
                checks += 1
    result = {'status':'PASS','words':3**8,'planes':len(planes),
              'cell_distribution':[{'cell':list(k),'count':v} for k,v in distribution.items()],
              'all_S3_witness_transports_checked':6*36,
              'chart_covariance_interval_checks':checks,
              'analytic_covariance_identity':'q[d,s,pi(i),pi(j)](theta)=q[d,s*eps,i,j](eps*theta+4*pi*eps*shift/3)',
              'scope':'Local exact enumeration corroborates the invariant family; tensor products, cut tuples, even mask and symmetric Fourier cutoffs then transport the actual one-block projections.'}
    (Path(__file__).resolve().parent/'structural-result.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
