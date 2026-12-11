#!/usr/bin/env python3
"""Exact standalone verification of the attached native affine certificates.
Only the Python standard library; reads adjacent static data; writes stdout.
No discovery code or predecessor replay is imported.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import total_ordering
from itertools import product, permutations
from pathlib import Path
import hashlib
import json

@total_ordering
@dataclass(frozen=True)
class K:
    a: Q = Q(0)
    b: Q = Q(0)
    def __init__(self, a=0, b=0):
        if isinstance(a, K):
            assert b == 0
            a, b = a.a, a.b
        object.__setattr__(self, 'a', Q(a))
        object.__setattr__(self, 'b', Q(b))
    def __add__(self, other):
        other = K(other)
        return K(self.a + other.a, self.b + other.b)
    __radd__ = __add__
    def __neg__(self): return K(-self.a, -self.b)
    def __sub__(self, other): return self + -K(other)
    def __rsub__(self, other): return K(other) + -self
    def __mul__(self, other):
        other = K(other)
        return K(self.a * other.a + 2*self.b*other.b,
                 self.a * other.b + self.b * other.a)
    __rmul__ = __mul__
    def __truediv__(self, other):
        other = K(other)
        norm = other.a**2 - 2*other.b**2
        assert norm
        return self * K(other.a/norm, -other.b/norm)
    def __eq__(self, other):
        if not isinstance(other, (K, Q, int)): return NotImplemented
        other = K(other)
        return self.a == other.a and self.b == other.b
    def __lt__(self, other):
        z = self - K(other)
        a, b = z.a, z.b
        if not b: return a < 0
        if not a: return b < 0
        if (a > 0) == (b > 0): return a < 0
        diff = a*a - 2*b*b
        assert diff != 0
        return (a < 0) if diff > 0 else (b < 0)
    def rec(self): return [str(self.a), str(self.b)]

ZERO = (Q(0),)*5
const = lambda x: (Q(x), Q(0), Q(0), Q(0), Q(0))
var = lambda i: tuple(Q(j == i) for j in range(5))
T, R_TOLL, B, V_TOLL = map(var, range(1, 5))
def add(a, b): return tuple(x+y for x, y in zip(a, b))
def neg(a): return tuple(-x for x in a)
def sub(a, b): return add(a, neg(b))
def scale(a, u): return tuple(x*Q(u) for x in a)
def parse(a):
    assert len(a) == 5
    return tuple(map(Q, a))
def evaluate(a, at): return sum((x*y for x, y in zip(a, (K(1),)+tuple(at))), K())
def bound(a, box):
    lo = hi = K(a[0])
    for coefficient, (left, right) in zip(a[1:], box):
        lo += coefficient*(left if coefficient >= 0 else right)
        hi += coefficient*(right if coefficient >= 0 else left)
    return lo, hi

def literal_matrices():
    ret = []
    for axis, (angle, toll) in enumerate(((T, R_TOLL), (B, V_TOLL))):
        for sign in '+-':
            delta = angle if sign == '+' else sub(angle, const(1))
            C = ((ZERO, sub(const(1), angle) if sign == '+' else const(1), const(1)),
                 (ZERO if sign == '+' else sub(angle, const(1)), ZERO, const(1)),
                 (ZERO, neg(toll), ZERO))
            shifts = [scale(delta, Q(-1, 3)), scale(delta, Q(2, 3)), scale(delta, Q(-1, 3))]
            p = (0, 1, 2) if axis == 0 else (0, 2, 1)
            ret.append(tuple(tuple(add(C[p[i]][p[j]], shifts[p[j]]) for j in range(3)) for i in range(3)))
    return ret

R_int = ((0,1,1), (0,0,1), (0,1,0))
R_mat = tuple(tuple(const(x) for x in row) for row in R_int)
L_mat = tuple((const(-1),)*3 for _ in range(3))
MATS = literal_matrices()

def affine_row_step(row, matrix, box):
    at = tuple((left+right)/2 for left, right in box)
    out, choices, margins = [], [], []
    for j in range(3):
        candidates = [add(row[i], matrix[i][j]) for i in range(3)]
        choice = min(range(3), key=lambda i: evaluate(candidates[i], at))
        selected = candidates[choice]
        for candidate in candidates:
            margin = bound(sub(candidate, selected), box)[0]
            assert margin >= 0, ('row branch fails', j, margin.rec())
            margins.append(margin)
        choices.append(choice)
        out.append(selected)
    return tuple(out), choices, margins

def preparations():
    result = []
    for e, matrix in enumerate(MATS):
        # Its local parked -> active coupling is changed to +1 before fee.
        active, parked = (1,2) if e < 2 else (2,1)
        toll = R_TOLL if e < 2 else V_TOLL
        new = [list(row) for row in matrix]
        new[parked][active] = add(new[parked][active], add(const(1), toll))
        result.append(tuple(tuple(sub(x, const(10)) for x in row) for row in new))
    result.append(tuple(tuple(sub(x, const(10)) for x in row) for row in R_mat))
    return tuple(result)
PREPS = preparations()

def scalar_lower_gain(data):
    return parse(data['lower_period_gain'])

def verify_certificate(path):
    data = json.loads(path.read_text())
    assert data['format'] == 'native-affine-columns-v1'
    assert data['variable_order'] == ['1','t','r','b','v']
    box = [tuple(K(*x) for x in entry) for entry in data['box']]
    for lo, hi in box: assert lo <= hi
    assert box[0][0] > 0 and box[0][1] < 1 and box[2][0] > 0 and box[2][1] < 1
    assert box[1][0] > 0 and box[1][1] < box[0][0]
    assert box[3][0] > 0 and box[3][1] < box[2][0]
    columns = [tuple(map(parse, c)) for c in data['columns']]
    assert all(len(c) == 3 for c in columns)
    assert columns[0] == (ZERO, ZERO, ZERO)
    lam = parse(data['lambda_coefficients'])
    lam_bounds = bound(lam, box)
    assert lam_bounds[1] < 0
    maximum_column_entry = max(bound(c, box)[1] for column in columns for c in column)
    assert maximum_column_entry == K(Q(1,3))
    seen, margins = set(), []
    for record in data['records']:
        j, e, dominator = (record[key] for key in ('column','edge','dominator'))
        assert (j,e) not in seen and 0 <= j < len(columns) and 0 <= e < 4
        seen.add((j,e))
        assert 0 <= dominator < len(columns) and len(record['paths']) == 3
        for incoming, witness in enumerate(record['paths']):
            middle, end = witness['via'], witness['end']
            assert 0 <= middle < 3 and 0 <= end < 3
            lhs = add(add(MATS[e][incoming][middle], R_mat[middle][end]), columns[j][end])
            rhs = add(lam, columns[dominator][incoming])
            slack = sub(rhs, lhs)
            assert slack == parse(witness['slack_coefficients'])
            minimum, _ = bound(slack, box)
            assert minimum >= 0
            assert minimum == K(*witness['minimum'])
            margins.append(minimum)
    assert seen == set(product(range(len(columns)), range(4)))
    stats = dict(columns=len(columns), records=len(seen), inequalities=len(margins),
                 zero_minima=sum(x == 0 for x in margins),
                 least_positive_minimum=min(x for x in margins if x > 0).rec(),
                 maximum_column_entry=maximum_column_entry.rec())
    assert stats == data['statistics']

    # Reconstruct the finite affine recipe listed in proof.txt.
    seed = tuple(K(*x) for x in data['construction_seed'])
    reconstructed = [(ZERO,ZERO,ZERO)]
    assert data['origins'][0] is None
    for j, (parent, e) in enumerate(data['origins'][1:],1):
        assert 0 <= parent < j and 0 <= e < 4
        column=[]
        for incoming in range(3):
            candidates=[add(add(MATS[e][incoming][k],R_mat[k][l]),reconstructed[parent][l])
                        for k,l in product(range(3),repeat=2)]
            column.append(sub(min(candidates,key=lambda f:evaluate(f,seed)),lam))
        reconstructed.append(tuple(column))
    assert reconstructed == columns

    # At every real point in the box, every whole Bob competitor is included.
    row = tuple(const(x) for x in data['lower_initial_row'])
    initial_row = row
    physical = []
    edge_choices = []
    lower_margins = []
    prefix_minima = [K(0)]
    for sign in data['lower_sign_word']:
        e = 2*data['lower_axis'] + (sign == '-')
        for mat in (MATS[e], R_mat):
            physical.append(mat)
            row, choices, losses = affine_row_step(row, mat, box)
            edge_choices.append(choices)
            lower_margins.extend(losses)
            prefix_minima.append(min(bound(x,box)[0] for x in row))
            assert prefix_minima[-1] >= -1
    gain = scalar_lower_gain(data)
    assert scale(lam, len(data['lower_sign_word'])) == gain
    for a,b in zip(row, initial_row):
        low, high = bound(sub(sub(a,b),gain), box)
        assert low == high == 0

    # All 99 literal costs are present and bounded; domination retains duration.
    all_mats = tuple(MATS) + tuple(PREPS) + (R_mat,L_mat)
    assert len(all_mats) == 11 and sum(len(row) for mat in all_mats for row in mat) == 99
    for mat in all_mats:
        for rr in mat:
            for cost in rr:
                lo, hi = bound(cost, box)
                assert lo >= -12 and hi <= 12
    # Preparation <= -7 entrywise, hence U <= L and UR <= LL.
    for mat in PREPS:
        for rr in mat:
            for cost in rr: assert bound(cost,box)[1] <= -7
    loop_margin = []
    # Lower-bound the actual pair minimum by checking ALL paths, not one.
    for i,j,k in product(range(3), repeat=3):
        cost = add(MATS[1][i][k],R_mat[k][j])
        margin = bound(add(cost,const(1)),box)[0]
        assert margin >= 0
        loop_margin.append(margin)

    return dict(PASS=True, file=path.name, sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                domain=data['box'], **stats, lambda_bounds=[x.rec() for x in lam_bounds],
                physical_period_length=len(physical), lower_sign_word=data['lower_sign_word'],
                whole_period_gain=list(map(str,gain)),
                lower_physical_predecessors=edge_choices,
                lower_column_competitors=len(lower_margins),
                minimum_physical_prefix_entry=min(prefix_minima).rec(),
                lower_zero_competitor_margins=sum(x==0 for x in lower_margins),
                literal_costs=99, preparation_entries_checked=45,
                loop_competing_paths_checked=len(loop_margin),
                least_loop_path_margin=min(loop_margin).rec())

def field_row(row, matrix):
    return tuple(min(row[i]+matrix[i][j] for i in range(3) if row[i] is not None) for j in range(3))
def field_matmul(a,b):
    return tuple(tuple(min(a[i][k]+b[k][j] for k in range(3)) for j in range(3)) for i in range(3))
def concrete_native():
    at = (K(Q(1,4),Q(2,15)),K(Q(1,5)),K(Q(18,23)),K(Q(1,20)))
    mats = [tuple(tuple(evaluate(x,at) for x in rr) for rr in mat) for mat in MATS]
    rr = tuple(tuple(K(x) for x in row) for row in R_int)
    word = [mat for sg in '+---+----+---+----+----' for mat in (mats[2 if sg=='+' else 3],rr)]
    q = word[0]
    for mat in word[1:]: q = field_matmul(q,mat)
    want = ((Q(-3,460),Q(457,460),Q(-3,460)),
            (Q(-463,460),Q(-3,460),Q(-463,460)),
            (Q(-3,460),Q(457,460),Q(-3,460)))
    assert q == tuple(tuple(K(x) for x in row) for row in want)
    E = (K(0),K(1),K(0));gain=K(Q(-3,460))
    assert field_row(E,q) == tuple(x+gain for x in E)
    cycles = [(0,), (1,), (2,), (0,1), (0,2), (1,2), (0,1,2), (0,2,1)]
    means = []
    for cyc in cycles:
        means.append(sum((q[cyc[i]][cyc[(i+1)%len(cyc)]] for i in range(len(cyc))),K())/len(cyc))
    assert all(x == gain for x in means)
    # Literal closed Bob walk chosen by endpoint DP; no reset at returns.
    row = (K(0),None,None);paths=[[0],None,None]
    for mat in word:
        candidates = [min((row[i]+mat[i][j],i) for i in range(3) if row[i] is not None) for j in range(3)]
        row = tuple(x for x,i in candidates)
        paths = [paths[i]+[j] for j,(x,i) in enumerate(candidates)]
    assert row[0] == gain and paths[0][0] == paths[0][-1] == 0
    closed = paths[0]
    assert sum((word[k][closed[k]][closed[k+1]] for k in range(len(word))),K()) == gain
    assert any(x != y for x,y in zip(closed,closed[1:]))
    constant_costs = [sum((mat[i][i] for mat in word),K()) for i in range(3)]
    assert constant_costs == [K(0)]*3
    # Independent starts use one actual L or RL, then all-endpoint iterations.
    start_checks=[]
    minus_one=tuple(tuple(K(-1) for _ in range(3)) for _ in range(3))
    for alice in ('A','B'):
        for bob in ('free',0,1,2):
            s=tuple(K(0) if bob == 'free' or bob==i else None for i in range(3))
            if alice=='B':s=field_row(s,rr)
            s=field_row(s,minus_one);assert s==(K(-1),)*3
            for _ in range(3):
                for mat in word:s=field_row(s,mat)
            assert min(s) >= 3*gain-2
            start_checks.append(dict(alice=alice,bob=bob,final_row=[x.rec() for x in s]))
    # Irrational v within the certified interval gives a nonrational exact value.
    v=K(Q(1,20)-Q(1,10000),Q(1,10000))
    assert K(Q(99,2000)) < v < K(Q(21,400))
    vv=(K(Q(1,23))-v)/46
    assert vv.b != 0 and vv < 0
    return dict(parameters=[x.rec() for x in at],value=K(Q(-3,21160)).rec(),
                period_product=[[x.rec() for x in row] for row in q],
                simple_cycle_means=[x.rec() for x in means],
                constant_Bob_costs=[x.rec() for x in constant_costs],
                legal_closed_Bob_path=closed,closed_Bob_cost=gain.rec(),starts=start_checks,
                quadratic_toll=v.rec(),quadratic_toll_exact_value=vv.rec())

def six_edge_consumer():
    s=K(0,1)
    at=(K(Q(2,3))-(s-1)/1000,s/3,
        K(Q(3,4))+(s-1)/1000,K(Q(2,3))+(s-1)/1000)
    box=[(K(Q(199,300)),K(Q(2,3))), (K(Q(7,15)),K(Q(19,40))),
         (K(Q(149,200)),K(Q(151,200))), (K(Q(33,50)),K(Q(67,100)))]
    assert all(lo < x < hi for x,(lo,hi) in zip(at,box))
    value=(at[0]-at[1]-K(Q(1,3)))/6
    assert value==K(Q(1003,18000),Q(-1003,18000)) and value < 0
    return dict(parameters=[x.rec() for x in at],value=value.rec(),all_four_parameters_irrational=True)

def chamber_forms():
    d=sub(T,R_TOLL);e=sub(B,V_TOLL);c=sub(scale(B,3),const(2))
    h=sub(sub(const(1),d),e);w=add(c,h);ell=const(Q(1,3))
    return [R_TOLL,sub(T,R_TOLL),sub(const(1),T),V_TOLL,sub(d,V_TOLL),sub(B,d),sub(const(1),B),c,h,
            ell,sub(ell,sub(const(1),B)),sub(ell,add(sub(const(1),scale(T,2)),R_TOLL)),
            sub(ell,sub(sub(const(2),scale(B,2)),d)),
            sub(sub(sub(sub(const(2),scale(B,2)),V_TOLL),ell),h),
            sub(sub(sub(sub(const(3),scale(B,3)),d),ell),h),
            sub(sub(sub(const(1),d),ell),w),add(sub(sub(const(1),B),d),V_TOLL),
            sub(sub(B,d),T),sub(add(add(sub(const(1),B),d),T),add(B,V_TOLL)),
            sub(sub(scale(B,2),const(1)),T),sub(scale(T,2),c),
            sub(sub(scale(B,2),const(1)),ell),sub(add(ell,w),sub(scale(B,2),const(1)))]

def main():
    root=Path(__file__).resolve().parent
    native=verify_certificate(root/'native-certificate.json')
    six=verify_certificate(root/'six-edge-certificate.json')
    box=[tuple(K(*x) for x in entry) for entry in native['domain']]
    chamber=[bound(f,box)[0] for f in chamber_forms()]
    assert len(chamber)==23 and all(x>0 for x in chamber)
    out=dict(PASS=True, arithmetic='rational pairs with squared-rational exact order; no floats',
             native=native,six_edge=six,
             native_entire_strict_chamber_slacks=[x.rec() for x in chamber],
             concrete=concrete_native(),six_edge_irrational_consumer=six_edge_consumer(),
             scope='Every real parameter point of each box; all physical Alice words and whole legal Bob responses. Finite tables certify universal Bellman inequalities, not a sampled-word extrapolation. No full Q6.1 algorithm is claimed.')
    print(json.dumps(out,indent=2))
if __name__=='__main__': main()
