"""Verify the saved finite certificate without search, floats, or generator imports.

Independent interval implementation: 35 log terms, binary-search cube roots,
and exact sorted interval coverage. Run python3 -B verify_certificate.py.
"""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import hashlib
import json


def point(x):
    return (F(x), F(x))


def plus(a,b):
    return (a[0]+b[0], a[1]+b[1])


def minus(a,b):
    return (a[0]-b[1], a[1]-b[0])


def times(a,b):
    ends = [x*y for x in a for y in b]
    return (min(ends), max(ends))


def over(a,b):
    assert b[0] > 0
    return times(a,(1/b[1],1/b[0]))


def scale(a,c):
    return times(a,point(c))


@lru_cache(maxsize=4096)
def cube(x):
    assert x >= 0
    grid = 10**22
    target = x.numerator*grid**3//x.denominator
    lo, hi = 0, 1 << ((target.bit_length()+2)//3+1)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**3 <= target:
            lo = mid
        else:
            hi = mid
    assert lo**3 <= target < (lo+1)**3
    ans = (F(lo,grid),F(lo+1,grid))
    assert ans[0]**3 <= x <= ans[1]**3
    return ans


def log_reduced(x):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    power, ans = z, F(0)
    for j in range(35):
        ans += 2*power/(2*j+1)
        power *= z*z
    return (ans, ans+2*power/(71*(1-z*z)))


@lru_cache(maxsize=8192)
def log(x):
    assert x > 0
    y, exponent = x, 0
    while y < 1:
        y *= 2
        exponent -= 1
    while y > 2:
        y /= 2
        exponent += 1
    a = plus(log_reduced(y), scale(log_reduced(F(2)),exponent))
    grid = 10**30
    lo = F(a[0].numerator*grid//a[0].denominator,grid)
    hi = F(-((-a[1].numerator*grid)//a[1].denominator),grid)
    assert lo <= a[0] <= a[1] <= hi
    return (lo,hi)


GAMMA = F(9,16388)
ALPHA = over(point(F(255,1456)),log(F(2)))
CONSTANT = minus(point(GAMMA),times(ALPHA,log(F(4097,4096))))
FIELD = 4095*GAMMA-F(765,364)
THETA = F(71,156)


def check_leaf(item, allowance):
    l,u,d = (F(item[k]) for k in ['l','u','d'])
    b = 1-l
    assert 0 < l < u <= F(1,5)
    assert 0 < d < b
    assert F(item['floor']) > 0
    a = cube((1+d/l)*(b*b+l*d))
    ap = over(point(b*b/l+l+2*d),scale(times(a,a),3))
    p,m,t = log(1+d/u),log(1-d/b),log(1+u*d/(b*b))
    entropy = plus(minus(scale(p,u+d),point(d)),
                   scale(plus(scale(m,b-d),point(d)),2))
    entropy = plus(entropy,scale(minus(scale(t,b*b/u+d),point(d)),l/u))
    entropy_prime = plus(minus(p,scale(m,2)),scale(t,l/u))
    omega = cube(b/l)[1]
    floor = None
    for end in [F(0),b]:
        shift = end-d
        a_upper = plus(a,scale(ap,shift))[1]
        u_lower = plus(entropy,scale(entropy_prime,shift))[0]
        assert a_upper > 0
        # Alpha is reduced before taking a possibly negative entropy tangent.
        slope = FIELD-GAMMA*(256+16*omega)*a_upper+ALPHA[0]*u_lower
        for q in [l,u]:
            bound = CONSTANT[0]+q*slope+allowance
            floor = bound if floor is None else min(floor,bound)
    assert floor > 0, (l,u,floor)
    return floor


def verify_group(items, interval, allowance, expected):
    left,right = map(F,interval)
    pointer = left
    least = None
    digest = hashlib.sha256()
    assert len(items) == expected['leaves']
    assert 2*len(items)-1 == expected['tested']
    for item in items:
        assert F(item['l']) == pointer
        pointer = F(item['u'])
        x = check_leaf(item,allowance)
        least = x if least is None else min(least,x)
        digest.update((json.dumps(item,sort_keys=True)+'\n').encode())
    assert pointer == right
    assert sum((F(x['u'])-F(x['l']) for x in items),F(0)) == right-left
    assert str(right-left) == expected['length']
    assert digest.hexdigest() == expected['leaf_stream_sha256']
    return str(least)


def energy_lower(w,upper):
    a,b = cube(w),cube(1-w)
    gap = 2*a[0]-b[1] if upper else b[0]-2*a[1]
    assert gap > 0
    return THETA*F(1,4)*gap*gap*(2*a[0]+b[0])


def main():
    root = Path(__file__).parent
    receipt = json.loads((root/'certificate-output.json').read_text())
    artifact = root/'certificate-leaves.json'
    leaves = json.loads(artifact.read_text())
    assert receipt['status'] == 'PASS'
    assert receipt['source_sha256'] == hashlib.sha256((root/'occupation_certificate.py').read_bytes()).hexdigest()
    assert receipt['leaf_artifact_sha256'] == hashlib.sha256(artifact.read_bytes()).hexdigest()
    assert F(receipt['new_complete_cold_cut']) == F(3,25000)
    assert F(receipt['new_slice_strict_cold_floor']) == F(1,10**9)
    new_floor = verify_group(leaves['lower_cut'],[F(1,10240),F(3,25000)],
                             -F(1,10**9),receipt['new_lower_cut_cover'])
    last = F(1,10240)
    rows = []
    for i,r in enumerate(receipt['rows']):
        qmax = F(r['q_at_most'])
        upper = min(qmax,F(1,5))
        allowance = -F(r['cold_floor_strict'])
        floor = verify_group(leaves['rows'][i],[last,upper],allowance,r['cover'])
        lo,hi = F(r['w_at_most']),F(r['w_at_least'])
        assert lo < F(1,9) < hi
        assert energy_lower(lo,False)-allowance > F(1,100000)
        assert energy_lower(hi,True)-allowance > F(1,100000)
        if i:
            assert allowance > -F(receipt['rows'][i-1]['cold_floor_strict'])
        rows.append({'q_at_most':str(qmax),'minimum_verified_cell_floor':floor})
        last = upper
    assert last == F(1,5)
    assert receipt['total_leaves'] == len(leaves['lower_cut'])+sum(map(len,leaves['rows']))
    print(json.dumps({'status':'PASS','verification':'independent rational interval implementation; no floating point',
                      'checked_closed_leaves':receipt['total_leaves'],
                      'new_cold_cut':'3/25000','new_slice_margin':'1/1000000000',
                      'minimum_verified_new_slice_cell_floor':new_floor,
                      'rows':rows,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},indent=2))


if __name__ == '__main__':
    main()
