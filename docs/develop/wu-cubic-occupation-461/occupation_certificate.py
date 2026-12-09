"""Exact fixed-(2,16) occupation certificates for Wu's cubic CAR deficit.

Run python3 -B occupation_certificate.py. Standard library; stdout is JSON.
The analytic reduction is in proof.txt. Floating point proposes tangents only.
Root/log enclosure primitives adapt the attributed Section 65 certificate;
the fixed-odds reduction, one-dimensional cover and sectors are this attempt.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import log1p
from pathlib import Path
import hashlib
import json

PIN = 'a4e737ee70cc697a5e20bc185ddd421b4e92675c'
ROOT_SCALE = 10**18
LOG_SCALE = 10**24
GAMMA = Q(9, 16388)
THETA = Q(71, 156)
GAIN_COEFFICIENT = Q(85, 156)
FIELD = Q(54900, 372827)
Q_START = Q(1, 10240)
MARGIN = Q(1, 100000)
# (upper cold occupation, cold loss allowance, lower warm cut, upper warm cut)
# The last row uses the inherited positive cold cut for q >= 1/5.
ROWS = [
    (Q(1, 2000), Q(3, 10000), Q(99, 1000), Q(31, 250)),
    (Q(1, 1000), Q(13, 25000), Q(12, 125), Q(127, 1000)),
    (Q(1, 500), Q(81, 100000), Q(929, 10000), Q(131, 1000)),
    (Q(1, 200), Q(33, 25000), Q(11, 125), Q(137, 1000)),
    (Q(1, 100), Q(181, 100000), Q(21, 250), Q(141, 1000)),
    (Q(1, 50), Q(117, 50000), Q(81, 1000), Q(1451, 10000)),
    (Q(1, 25), Q(139, 50000), Q(157, 2000), Q(149, 1000)),
    (Q(1), Q(57, 20000), Q(39, 500), Q(149, 1000)),
]


def icbrt(n):
    if n == 0:
        return 0
    x = 1 << ((n.bit_length()+2)//3)
    while True:
        y = (2*x+n//(x*x))//3
        if y >= x:
            break
        x = y
    assert x**3 <= n < (x+1)**3
    return x


@lru_cache(maxsize=8192)
def roots(x):
    assert x >= 0
    n = icbrt(x.numerator*ROOT_SCALE**3//x.denominator)
    lo, hi = Q(n, ROOT_SCALE), Q(n+1, ROOT_SCALE)
    assert lo**3 <= x <= hi**3
    return lo, hi


def log_unit(x):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    z2, power, lo = z*z, z, Q(0)
    for j in range(28):
        lo += 2*power/(2*j+1)
        power *= z2
    return lo, lo+2*power/(57*(1-z2))


LN2 = log_unit(Q(2))


@lru_cache(maxsize=8192)
def logs(x):
    assert x > 0
    y, n = x, 0
    while y > 2:
        y /= 2
        n += 1
    while y < 1:
        y *= 2
        n -= 1
    lo, hi = log_unit(y)
    if n >= 0:
        lo, hi = lo+n*LN2[0], hi+n*LN2[1]
    else:
        lo, hi = lo+n*LN2[1], hi+n*LN2[0]
    ilo = lo.numerator*LOG_SCALE//lo.denominator
    ihi = -((-hi.numerator*LOG_SCALE)//hi.denominator)
    ans = Q(ilo, LOG_SCALE), Q(ihi, LOG_SCALE)
    assert ans[0] <= lo <= hi <= ans[1]
    return ans


ALPHA_LO = Q(255, 1456)/logs(Q(2))[1]
ALPHA_HI = Q(255, 1456)/logs(Q(2))[0]
CONSTANT_LO = GAMMA-ALPHA_HI*logs(Q(4097, 4096))[1]
assert FIELD == 4095*GAMMA-Q(765, 364)


def seed(l, u):
    """Proposal only: a rational tangent depth, checked below with exact bounds."""
    lf, uf = float(l), float(u)
    b = 1-lf
    omega = (b/lf)**(1/3)
    acoef = float(GAMMA)*(256+16*omega)
    left, right = 0.0, b
    for _ in range(48):
        d = (left+right)/2
        aa = ((1+d/lf)*(b*b+lf*d))**(1/3)
        ap = (b*b/lf+lf+2*d)/(3*aa*aa)
        up = log1p(d/uf)-2*log1p(-d/b)+(lf/uf)*log1p(uf*d/(b*b))
        slope = -acoef*ap+float(ALPHA_LO)*up
        if slope < 0:
            left = d
        else:
            right = d
    d = Q(round((left+right)*0.5*10**12), 10**12)
    assert 0 < d < 1-l
    return d


def tangent_bounds(l, u, d):
    b = 1-l
    al, au = roots((1+d/l)*(b*b+l*d))
    n = b*b/l+l+2*d
    apl, apu = n/(3*au*au), n/(3*al*al)
    p, m, t = logs(1+d/u), logs(1-d/b), logs(1+u*d/(b*b))
    ul = ((u+d)*p[0]-d+2*((b-d)*m[0]+d)
          +(l/u)*((b*b/u+d)*t[0]-d))
    upl = p[0]-2*m[1]+(l/u)*t[0]
    upu = p[1]-2*m[0]+(l/u)*t[1]
    omega = roots(b/l)[1]
    result = []
    for end in (Q(0), b):
        shift = end-d
        ah = au+(apl if shift < 0 else apu)*shift
        ulower = ul+(upu if shift < 0 else upl)*shift
        assert ah > 0
        result.append((ah, ulower, omega))
    return result


def certify_cell(l, u, allowance):
    d = seed(l, u)
    floors = []
    for ah, ul, omega in tangent_bounds(l, u, d):
        # Alpha was reduced on the NONNEGATIVE exact U before taking tangents.
        slope = FIELD-GAMMA*(256+16*omega)*ah+ALPHA_LO*ul
        for q in (l, u):
            floors.append(CONSTANT_LO+q*slope+allowance)
    return min(floors), d


def cold_cover(left, right, allowance, record):
    stack = [(left, right, 0)]
    leaves = tested = max_depth = 0
    length = Q(0)
    minimum = None
    digest = hashlib.sha256()
    while stack:
        l, u, depth = stack.pop()
        tested += 1
        floor, d = certify_cell(l, u, allowance)
        if floor > 0:
            leaves += 1
            length += u-l
            max_depth = max(max_depth, depth)
            if minimum is None or floor < minimum:
                minimum = floor
            line = {'l':str(l), 'u':str(u), 'd':str(d), 'floor':str(floor)}
            record.append(line)
            digest.update((json.dumps(line, sort_keys=True)+'\n').encode())
        else:
            assert depth < 28, (l, u, allowance, floor)
            assert tested < 100000
            mid = (l+u)/2
            stack.extend([(mid, u, depth+1), (l, mid, depth+1)])
    assert length == right-left
    assert tested == 2*leaves-1
    assert minimum > 0
    return {'closed_interval':[str(left),str(right)],
            'loss_allowance':str(allowance), 'leaves':leaves,
            'tested':tested, 'max_depth':max_depth,
            'length':str(length), 'minimum_positive_floor':str(minimum),
            'leaf_stream_sha256':digest.hexdigest()}


def warm_lower(w, upper_side):
    xl, xu = roots(w)
    yl, yu = roots(1-w)
    gap = 2*xl-yu if upper_side else yl-2*xu
    assert gap > 0
    return THETA*Q(1,4)*gap*gap*(2*xl+yl)


def main():
    lower_records = []
    new_lower_cut = Q(3, 25000)
    lower_margin = Q(1, 10**9)
    lower_cut_cover = cold_cover(Q_START, new_lower_cut, -lower_margin,
                                 lower_records)
    left = Q_START
    results, leaf_groups = [], []
    for upper, allowance, warm_low, warm_high in ROWS:
        right = min(upper, Q(1,5))
        records = []
        cover = cold_cover(left, right, allowance, records)
        lower_surplus = warm_lower(warm_low, False)-allowance
        upper_surplus = warm_lower(warm_high, True)-allowance
        assert min(lower_surplus, upper_surplus) > MARGIN
        results.append({'q_at_most':str(upper),
                        'cold_floor_strict':str(-allowance),
                        'w_at_most':str(warm_low), 'w_at_least':str(warm_high),
                        'lower_cut_surplus_exact':str(lower_surplus),
                        'upper_cut_surplus_exact':str(upper_surplus),
                        'cover':cover})
        leaf_groups.append(records)
        left = right
    assert left == Q(1,5)
    assert sum((Q(r['cover']['length']) for r in results), Q(0)) == Q(1,5)-Q_START
    # Allowances increase, so each row covers the UNION of its preceding leaves.
    assert all(ROWS[i][1] < ROWS[i+1][1] for i in range(len(ROWS)-1))
    assert all(low < Q(1,9) < high for _,_,low,high in ROWS)
    leaves_path = Path(__file__).with_name('certificate-leaves.json')
    leaves_path.write_text(json.dumps({'lower_cut':lower_records,
                                      'rows':leaf_groups}, separators=(',',':'))+'\n')
    print(json.dumps({'status':'PASS', 'theory_pin':PIN,
                      'physical_odds':[2,16], 'exponent':3,
                      'scope':'all complex PSD densities, every rank',
                      'retained_actual_signed_gain_coefficient':str(GAIN_COEFFICIENT),
                      'strict_deficit_margin':str(MARGIN),
                      'new_complete_cold_cut':str(new_lower_cut),
                      'new_slice_strict_cold_floor':str(lower_margin),
                      'new_lower_cut_cover':lower_cut_cover,
                      'rows':results,
                      'total_leaves':lower_cut_cover['leaves']+sum(r['cover']['leaves'] for r in results),
                      'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                      'leaf_artifact_sha256':hashlib.sha256(leaves_path.read_bytes()).hexdigest(),
                      'inherited_analytic_cold_regions':['q <= 1/10240','q >= 1/5'],
                      'arithmetic':'rational admission; integer-cubed roots; 28-term log series with tail; no Lean'},indent=2))


if __name__ == '__main__':
    main()
