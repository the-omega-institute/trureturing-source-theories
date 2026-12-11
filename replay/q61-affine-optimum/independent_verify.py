#!/usr/bin/env python3
"""Independent exact replay of §213 and the fixed affine Q6.1 certificate.

Standard library only; no author-code imports. Affine coordinates: (1,t,r,b,v).
Run: python3 -B independent_verify.py [affine_certificate.json]
The certificate's paths are existential upper-bound witnesses, not minimizers.
"""
import hashlib
import json
import sys
from fractions import Fraction as F
from pathlib import Path


class Q:
    """Exact positive embedding of Q(sqrt(2)); no floating-point comparisons."""
    def __init__(self, a=0, b=0):
        self.a, self.b = F(a), F(b)

    def __add__(self, other):
        other = other if isinstance(other, Q) else Q(other)
        return Q(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.a, -self.b)

    def __sub__(self, other):
        return self + -asq(other)

    def __mul__(self, other):
        other = asq(other)
        return Q(self.a*other.a + 2*self.b*other.b,
                 self.a*other.b + self.b*other.a)

    __rmul__ = __mul__

    def sign(self):
        a, b = self.a, self.b
        if not a:
            return (b > 0) - (b < 0)
        if not b:
            return (a > 0) - (a < 0)
        if a > 0 and b > 0:
            return 1
        if a < 0 and b < 0:
            return -1
        # For opposite signs compare |a| and |b|sqrt(2) by squaring.
        delta = a*a - 2*b*b
        assert delta != 0  # irrationality of sqrt(2)
        return ((delta > 0) - (delta < 0)) * (1 if a > 0 else -1)

    def __lt__(self, other):
        return (self - other).sign() < 0

    def __eq__(self, other):
        other = asq(other)
        return self.a == other.a and self.b == other.b

    def __str__(self):
        return f'{self.a} + ({self.b})*sqrt(2)'


def asq(x):
    return x if isinstance(x, Q) else Q(x)


class A:
    """A rational affine form on the four independently varying parameters."""
    def __init__(self, c=0, coefficients=None):
        self.c = tuple(map(F, coefficients)) if coefficients is not None else (F(c), F(0), F(0), F(0), F(0))
        assert len(self.c) == 5

    def __add__(self, other):
        other = asa(other)
        return A(coefficients=[x+y for x, y in zip(self.c, other.c)])

    __radd__ = __add__

    def __neg__(self):
        return A(coefficients=[-x for x in self.c])

    def __sub__(self, other):
        return self + -asa(other)

    def __rsub__(self, other):
        return asa(other) + -self

    def __mul__(self, scalar):
        return A(coefficients=[F(scalar)*x for x in self.c])

    __rmul__ = __mul__

    def __truediv__(self, scalar):
        return self * (1/F(scalar))

    def __eq__(self, other):
        return self.c == asa(other).c

    def at_center(self):
        return sum((x*y for x, y in zip(self.c, CENTER)), Q())

    def margin(self):
        # Exact minimum on the entire closed box; attained at a corner.
        return self.at_center() - RADIUS*sum(abs(x) for x in self.c[1:])

    def serial(self):
        return list(map(str, self.c))


def asa(x):
    return x if isinstance(x, A) else A(x)


CENTER = (Q(1), Q(F(1,4), F(2,15)), Q(F(1,5)),
          Q(F(1,2), F(1,5)), Q(F(1,25)))
RADIUS = F(1, 10_000_000)
t, r, b, v = [A(coefficients=[int(i == k) for i in range(5)]) for k in range(1,5)]
ZERO = A()
RATE = A(F(6,23)) - b/3  # rate per actual TWO-edge pair
RETURN = [[A(x) for x in row] for row in ((0,1,1), (0,0,1), (0,1,0))]
LOOP = [[A(-1) for _ in range(3)] for _ in range(3)]


def critical(theta, toll, plus, y=False, preparation=False):
    # Literal (213.1), using 0<theta<1 (checked below on the whole box).
    a = theta if plus else theta-1
    cap = 1-a if plus else A(1)  # min(1,1-a)
    descent = A(0) if plus else a  # -max(0,-a)
    C = [[A(0), cap, A(1)], [descent, A(0), A(1)],
         [A(0), A(1) if preparation else -toll, A(0)]]
    shifts = [-a/3, 2*a/3, -a/3]
    local = [[C[i][j]+shifts[j]-(10 if preparation else 0)
              for j in range(3)] for i in range(3)]
    order = [0,2,1] if y else [0,1,2]
    return [[local[order[i]][order[j]] for j in range(3)] for i in range(3)]


MATRICES = {
    'X+': critical(t,r,True), 'X-': critical(t,r,False),
    'Y+': critical(b,v,True,True), 'Y-': critical(b,v,False,True),
}
PREPARATIONS = [critical(theta,toll,plus,y,True)
                for theta,toll,y in ((t,r,False),(b,v,True))
                for plus in (True,False)]
PREPARATIONS.append([[x-10 for x in row] for row in RETURN])

checks = {}
positive_margins = {}


def require_box_nonnegative(form, group, strict=False):
    margin = form.margin()
    assert margin.sign() > (0 if strict else -1), (group, form.serial(), str(margin))
    checks[group] = checks.get(group, 0)+1
    if margin.sign() > 0:
        if group not in positive_margins or margin < positive_margins[group]:
            positive_margins[group] = margin


def verify_chamber():
    d, e, ell = t-r, b-v, A(F(1,3))
    c, h = 3*b-2, 1-d-e
    W = c+h
    slacks = [r, t-r, 1-t, v, d-v, b-d, 1-b, c, h,
              ell, ell-(1-b), ell-(1-2*t+r), ell-(2-2*b-d),
              (2-2*b-v)-(ell+h), (3-3*b-d)-(ell+h),
              (1-d)-(ell+W), (1-b)-(d-v),
              1-(1-b+d+t), (1-b+d+t)-(b+v),
              (2*b-1)-t, 2*t-c, (2*b-1)-ell, (ell+W)-(2*b-1)]
    for f in slacks:
        require_box_nonnegative(f, 'strict_chamber', strict=True)
    require_box_nonnegative(-RATE, 'negative_pair_rate', strict=True)
    # Primitivity of original Alice/core graphs, with parallel edges counted.
    for n in (9,4):
        G = [[1,n],[1,0]]
        assert all(sum(G[i][k]*G[k][j] for k in range(2)) > 0
                   for i in range(2) for j in range(2))
    assert len(MATRICES)+len(PREPARATIONS)+2 == 11


def verify_upper(cert):
    flat = cert['columns']
    assert len(flat) == 99
    columns = [[A(coefficients=flat[3*j+p]) for p in range(3)] for j in range(33)]
    assert any(all(x == 0 for x in col) for col in columns)
    seen = set()
    assert len(cert['witnesses']) == 132
    for j, label, i, paths in cert['witnesses']:
        assert type(j) is int and type(i) is int and 0 <= j < 33 and 0 <= i < 33
        assert label in MATRICES and (j,label) not in seen
        seen.add((j,label))
        assert len(paths) == 3
        # ONE i is selected before the universal loop over input predecessors p.
        for p, path in enumerate(paths):
            assert len(path) == 2 and all(type(x) is int and 0 <= x < 3 for x in path)
            k, l = path
            cost = MATRICES[label][p][k]+RETURN[k][l]+columns[j][l]
            require_box_nonnegative(RATE+columns[i][p]-cost, 'upper_whole_paths')
    assert seen == {(j,label) for j in range(33) for label in MATRICES}
    return columns


def verify_lower(cert):
    cycle = cert['cycle']
    assert len(cycle) == 23
    assert cycle == ['Y-' if x == '-' else 'Y+' for x in '---+----+---+----+---+-']
    seed = [A(0), A(1), b-v]
    require_box_nonnegative(b-v, 'eigenrow_between_zero_and_one', strict=True)
    require_box_nonnegative(1-(b-v), 'eigenrow_between_zero_and_one', strict=True)
    row = seed[:]
    ledger = []
    for label in cycle:
        out, choices = [], []
        for destination in range(3):
            candidates = [(row[p]+MATRICES[label][p][k]+RETURN[k][destination], p, k)
                          for p in range(3) for k in range(3)]
            chosen, p, k = min(candidates, key=lambda item: item[0].at_center())
            for competitor, _, _ in candidates:
                require_box_nonnegative(competitor-chosen, 'lower_competitors')
            out.append(chosen)
            choices.append([p,k,destination])
        row = out
        ledger.append({'pair': label, 'paths_by_destination': choices,
                       'row_affine': [x.serial() for x in row]})
    assert row == [x+23*RATE for x in seed], 'affine eigenidentity failed'
    return ledger


def verify_physical_reductions():
    for row in RETURN:
        assert min(x.at_center() for x in row) == 0
        for x in row:
            require_box_nonnegative(x, 'return_nonnegative')
    # Preparation followed by R <= L followed by L, componentwise.
    # The selected k=j path is enough for this UPPER bound.
    for prep in PREPARATIONS:
        for p in range(3):
            for j in range(3):
                require_box_nonnegative(-7-prep[p][j], 'preparation_le_minus7')
                require_box_nonnegative(-2-(prep[p][j]+RETURN[j][j]), 'preparation_pair_le_LL')
                require_box_nonnegative(LOOP[p][j]-prep[p][j], 'terminal_preparation_le_L')
    # L <= X- R requires ALL paths to be >= -1, not just a diagonal path.
    for p in range(3):
        for k in range(3):
            for j in range(3):
                require_box_nonnegative(MATRICES['X-'][p][k]+RETURN[k][j]+1,
                                        'loop_le_Xminus_pair', strict=True)
    # R followed by L resets each prescribed Bob start to the constant -1 row.
    for p in range(3):
        for j in range(3):
            assert min((RETURN[p][k]+LOOP[k][j]).at_center() for k in range(3)) == -1
    # Free, 0, 1, 2 Bob starts; Alice at A or B. None is restarted inside a word.
    for start in (None,0,1,2):
        active = range(3) if start is None else [start]
        for alice in ('A','B'):
            row = [A(0) if j in active else None for j in range(3)]
            for mat in ([LOOP] if alice == 'A' else [RETURN,LOOP]):
                row = [min((row[p]+mat[p][j] for p in range(3) if row[p] is not None),
                           key=lambda x:x.at_center()) for j in range(3)]
            assert all(x == -1 for x in row)
            checks['actual_reset_conventions'] = checks.get('actual_reset_conventions',0)+1


def main():
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('affine_certificate.json')
    raw = path.read_bytes()
    cert = json.loads(raw)
    assert set(cert) == {'columns','witnesses','radius','pair_rate','cycle'}
    assert F(cert['radius']) == RADIUS
    assert cert['pair_rate'] == '(6/23) + (-1/3)b'
    verify_chamber()
    columns = verify_upper(cert)
    ledger = verify_lower(cert)
    verify_physical_reductions()
    value = RATE/2
    assert value.at_center() == Q(F(13,276), F(-1,30))
    old_periodic_rate = Q(0, F(-13,450))
    assert (value.at_center()-old_periodic_rate).sign() > 0
    result = {
        'status':'PASS', 'theory_pin':'f7793740bb84fe42c7b0242c5f57b55d00445f38',
        'certificate_sha256':hashlib.sha256(raw).hexdigest(),
        'affine_coordinate_order':['1','t','r','b','v'],
        'closed_box_radius':str(RADIUS),
        'columns':len(columns), 'single_dominator_transitions':len(cert['witnesses']),
        'period_physical_edges':2*len(cert['cycle']),
        'rate_per_physical_edge_affine':value.serial(),
        'center_value':str(value.at_center()),
        'checks':checks,
        'least_positive_box_margins':{k:str(v) for k,v in positive_margins.items()},
        'lower_affine_eigenidentity':True,
        'lower_path_ledger':ledger,
    }
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
