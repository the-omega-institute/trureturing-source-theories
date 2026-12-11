#!/usr/bin/env python3
"""Independent exact left-contact audit, adapted from the accepted independent verifier.

Standard library only; no author-code imports. Affine coordinates: (1,t,r,b,v).
Run: python3 -B independent_verify.py (no arguments; adjacent frozen inputs)
The certificate's paths are existential upper-bound witnesses, not minimizers.
"""
import hashlib
import json
import sys
assert __debug__, "Run without -O"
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

    def at(self, point):
        return sum((x*y for x, y in zip(self.c, point)), Q())

    def at_center(self):
        return self.at(SELECTION_POINT)

    def margin(self):
        # Exact independent-coordinate minimum on the current CLOSED slab.
        cb = self.c[3]
        extremum = B_LO if cb >= 0 else B_HI
        return (self.at(FIXTURE)+cb*(extremum-FIXTURE[3])
                -RADIUS*sum(abs(self.c[i]) for i in (1,2,4)))

    def serial(self):
        return list(map(str, self.c))


def asa(x):
    return x if isinstance(x, A) else A(x)


FIXTURE = (Q(1), Q(F(1,4), F(2,15)), Q(F(1,5)),
          Q(F(1,2), F(1,5)), Q(F(1,25)))
RADIUS = F(1, 10_000_000)
t, r, b, v = [A(coefficients=[int(i == k) for i in range(5)]) for k in range(1,5)]
ZERO = A()
CONTACT = F(18,23)
LEFT_LO = CONTACT-F(2,100000)
RIGHT_HI = FIXTURE[3]+RADIUS
B_LO, B_HI = Q(LEFT_LO), Q(CONTACT)
SELECTION_POINT = FIXTURE[:3]+(Q(CONTACT-F(1,100000)),)+FIXTURE[4:]
RATE = 2*b/3-A(F(12,23))  # rate per actual TWO-edge pair, left
LEFT_CYCLE = ['Y'+s for s in '+---+----+---+----+----']
RIGHT_CYCLE = ['Y'+s for s in '---+----+---+----+---+-']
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
margin_classes = {}


def require_box_nonnegative(form, group, strict=False):
    margin = form.margin()
    assert margin.sign() > (0 if strict else -1), (group, form.serial(), str(margin))
    checks[group] = checks.get(group, 0)+1
    kind = 'positive' if margin.sign()>0 else ('affine_identity' if form==0 else 'contact_zero')
    bins=margin_classes.setdefault(group,{'positive':0,'affine_identity':0,'contact_zero':0})
    bins[kind]+=1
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
    require_box_nonnegative(-RATE, 'nonpositive_pair_rate')
    # Primitivity of original Alice/core graphs, with parallel edges counted.
    for n in (9,4):
        G = [[1,n],[1,0]]
        assert all(sum(G[i][k]*G[k][j] for k in range(2)) > 0
                   for i in range(2) for j in range(2))
    assert len(MATRICES)+len(PREPARATIONS)+2 == 11


def verify_upper(cert):
    flat = cert['columns']
    assert len(flat) == 3*N_COLUMNS
    columns = [[A(coefficients=flat[3*j+p]) for p in range(3)] for j in range(N_COLUMNS)]
    assert any(all(x == 0 for x in col) for col in columns)
    seen = set()
    assert len(cert['witnesses']) == 4*N_COLUMNS
    for j, label, i, paths in cert['witnesses']:
        assert type(j) is int and type(i) is int and 0 <= j < N_COLUMNS and 0 <= i < N_COLUMNS
        assert label in MATRICES and (j,label) not in seen
        seen.add((j,label))
        assert len(paths) == 3
        # ONE i is selected before the universal loop over input predecessors p.
        for p, path in enumerate(paths):
            assert len(path) == 2 and all(type(x) is int and 0 <= x < 3 for x in path)
            k, l = path
            cost = MATRICES[label][p][k]+RETURN[k][l]+columns[j][l]
            require_box_nonnegative(RATE+columns[i][p]-cost, 'upper_whole_paths')
    assert seen == {(j,label) for j in range(N_COLUMNS) for label in MATRICES}
    return columns


def verify_lower(cert):
    cycle = cert['cycle']
    assert len(cycle) == 23
    assert cycle == EXPECTED_CYCLE
    seed = SEED[:]
    for x in seed:
        require_box_nonnegative(x, "eigenrow_in_unit_interval")
        require_box_nonnegative(1-x, "eigenrow_in_unit_interval")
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
    # A fixed original Bob terminal differs from a free terminal by <=3
    # after any nonempty word: compare the last edge, with SAME predecessor.
    for mat in list(MATRICES.values())+PREPARATIONS+[RETURN,LOOP]:
        for p in range(3):
            for j in range(3):
                for k in range(3):
                    require_box_nonnegative(3-mat[p][j]+mat[p][k], 'Bob_endpoint_spread_le_3')
            for j in range(3):
                require_box_nonnegative(12+mat[p][j], 'all_physical_costs_abs_le_12')
                require_box_nonnegative(12-mat[p][j], 'all_physical_costs_abs_le_12')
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



def box_description():
    return {'t_r_v_independent_closed_radius':str(RADIUS),
            'b_lower':str(B_LO), 'b_upper':str(B_HI)}


def record_summary():
    return {'domain':box_description(), 'checks':dict(checks),
            'least_positive_margins':{k:str(v) for k,v in positive_margins.items()},
            'margin_classes':{k:dict(v) for k,v in margin_classes.items()}}


def configure(side):
    global B_LO,B_HI,SELECTION_POINT,RATE,N_COLUMNS,EXPECTED_CYCLE,SEED
    checks.clear()
    positive_margins.clear()
    margin_classes.clear()
    if side == 'left':
        B_LO,B_HI = Q(LEFT_LO),Q(CONTACT)
        SELECTION_POINT = FIXTURE[:3]+(Q(CONTACT-F(1,100000)),)+FIXTURE[4:]
        RATE,N_COLUMNS,EXPECTED_CYCLE,SEED = 2*b/3-A(F(12,23)),42,LEFT_CYCLE,[A(0),A(1),A(0)]
    else:
        B_LO,B_HI = Q(CONTACT),RIGHT_HI
        SELECTION_POINT = FIXTURE
        RATE,N_COLUMNS,EXPECTED_CYCLE,SEED = A(F(6,23))-b/3,33,RIGHT_CYCLE,[A(0),A(1),b-v]


def verify_one_side(cert,side):
    configure(side)
    assert set(cert) == {'columns','witnesses','radius','pair_rate','cycle'}
    assert F(cert['radius']) == RADIUS
    assert cert['pair_rate'] == ('(-12/23) + (2/3)b' if side=='left' else '(6/23) + (-1/3)b')
    verify_chamber()
    # These strict checks justify the literal branch formulas independently.
    for theta in (t,b):
        require_box_nonnegative(theta,'literal_angles',strict=True)
        require_box_nonnegative(1-theta,'literal_angles',strict=True)
    columns=verify_upper(cert)
    lower_ledger=verify_lower(cert)
    verify_physical_reductions()
    assert (-RATE).margin() == 0  # closed contact equality is included
    zero_columns=[j for j,c in enumerate(columns) if all(x==0 for x in c)]
    result=record_summary()
    result.update({'column_count':len(columns), 'zero_columns':zero_columns,
                   'single_dominator_records':len(cert['witnesses']),
                   'physical_edge_rate':(RATE/2).serial(),
                   'comparison_eigenrow':[x.serial() for x in SEED],
                   'period_physical_edges':2*len(cert['cycle']),
                   'lower_affine_eigenidentity':True,
                   'lower_ledger':lower_ledger})
    return result


def full_product(cycle,check=True):
    # Separate singular row for EACH original Bob start: no reset anywhere.
    # Every destination retains a genuine 46-edge Bob path.
    matrix,paths,comparisons=[],[],[]
    for start in range(3):
        row=[None,None,None]
        row[start]=A(0)
        row_paths=[None,None,None]
        row_paths[start]=[start]
        for step,label in enumerate(cycle):
            new_row,new_paths=[],[]
            for destination in range(3):
                candidates=[(row[p]+MATRICES[label][p][k]+RETURN[k][destination],p,k)
                            for p in range(3) if row[p] is not None for k in range(3)]
                chosen,p,k=min(candidates,key=lambda item:item[0].at_center())
                for cost,_,_ in candidates:
                    slack=cost-chosen
                    comparisons.append(slack)
                    if check:
                        require_box_nonnegative(slack,'full_product_competitors')
                new_row.append(chosen)
                new_paths.append(row_paths[p]+[k,destination])
            row,row_paths=new_row,new_paths
        matrix.append(row)
        paths.append(row_paths)
    return matrix,paths,comparisons


def verify_full_product(side, left_branch_slacks=None):
    configure(side)
    matrix,paths,comparisons=full_product(LEFT_CYCLE)
    low=46*b/3-12
    high=6-23*b/3
    assert [matrix[i][i] for i in range(3)] == [high,high,low]
    for start in range(3):
        for dest in range(3):
            path=paths[start][dest]
            assert len(path)==47 and path[0]==start and path[-1]==dest
            # Replay retained paths from literal critical edges and literal R.
            cost=A(0)
            for h,label in enumerate(LEFT_CYCLE):
                cost+=MATRICES[label][path[2*h]][path[2*h+1]]+RETURN[path[2*h+1]][path[2*h+2]]
            assert cost==matrix[start][dest]
    minimum = low if side=='left' else high
    # Give the SAME phase of Alice's common cyclic word a comparison eigenrow
    # on each side, independently of the accepted rotated-phase transcript.
    common_seed=[A(0),A(1),A(0) if side=='left' else 9*b-7-v]
    for x in common_seed:
        require_box_nonnegative(x,'same_phase_eigenrow_in_unit_interval')
        require_box_nonnegative(1-x,'same_phase_eigenrow_in_unit_interval')
    common_out=[]
    for dest in range(3):
        candidates=[common_seed[p]+matrix[p][dest] for p in range(3)]
        chosen=min(candidates,key=lambda x:x.at_center())
        for competitor in candidates:
            require_box_nonnegative(competitor-chosen,'same_phase_eigenrow_competitors')
        common_out.append(chosen)
    assert common_out==[x+minimum for x in common_seed]
    connector=-2+4*b/3-v
    expected=[[high,high+1,connector+1],
              [connector,high,connector],
              [minimum,minimum+1,low]]
    assert matrix==expected
    require_box_nonnegative(connector+1,'positive_mixed_cycle_connector',strict=True)
    simple_cycles=[(0,),(1,),(2,),(0,1),(0,2),(1,2),(0,1,2),(0,2,1)]
    cycle_ledger=[]
    for cy in simple_cycles:
        cost=sum((matrix[cy[i]][cy[(i+1)%len(cy)]] for i in range(len(cy))),A(0))
        require_box_nonnegative(cost-len(cy)*minimum,'simple_cycle_mean_bound')
        cycle_ledger.append({'cycle':list(cy),'total':cost.serial(),'length':len(cy)})
    result=record_summary()
    result.update({'matrix':[[x.serial() for x in row] for row in matrix],
                   'diagonal_affine_values':[matrix[i][i].serial() for i in range(3)],
                   'diagonal_closed_Bob_paths':[paths[i][i] for i in range(3)],
                   'same_phase_comparison_eigenrow':[x.serial() for x in common_seed],
                   'same_phase_affine_eigenidentity':True,
                   'all_simple_cycles':cycle_ledger,
                   'minimum_cycle_mean_per_46_edges':minimum.serial()})
    if left_branch_slacks is not None:
        bad=[f.serial() for f in left_branch_slacks if f.margin().sign()<0]
        result['failed_left_selected_comparisons_on_right']=bad
        assert len(bad)==4
    return result,comparisons


def main():
    here=Path(__file__).resolve().parent
    left_raw=(here/'input-affine_certificate.json').read_bytes()
    right_raw=(here/'accepted-right-certificate.json').read_bytes()
    left_cert,right_cert=json.loads(left_raw),json.loads(right_raw)
    left_result=verify_one_side(left_cert,'left')
    right_result=verify_one_side(right_cert,'right')
    # Words are the SAME cyclic word, with a phase shift (all 46 edges retained).
    offsets=[i for i in range(23) if LEFT_CYCLE[i:]+LEFT_CYCLE[:i]==RIGHT_CYCLE]
    assert offsets
    left_product,left_comparisons=verify_full_product('left')
    right_product,_=verify_full_product('right',left_comparisons)
    # The full product need not have the same branch transcript on the two slabs.
    # Its diagonal FORMULAS, however, are identical rational affine forms.
    assert left_product['diagonal_affine_values']==right_product['diagonal_affine_values']
    result={'status':'PASS',
            'theory_pin':'f7793740bb84fe42c7b0242c5f57b55d00445f38',
            'accepted_merge':'844ba7cf3999eb4775ab91c25e3f429c152ce2d4',
            'certificate_sha256':{'left':hashlib.sha256(left_raw).hexdigest(),
                                  'right':hashlib.sha256(right_raw).hexdigest()},
            'affine_order':['1','t','r','b','v'],
            'left_theorem':left_result,'accepted_right_recheck':right_result,
            'right_phase_offsets_in_pairs':offsets,
            'common_word_full_product':{'left':left_product,'right':right_product},
            'derivative_in_b':{'left':'1/3','right':'-1/6'},
            'original_quantifiers':'whole Alice walk max, whole Bob response min; 12 independent start conventions; both terminals free',
            'additional_endpoint_corollary':'same asymptotic rate for independently fixed/free Alice and Bob terminals at feasible horizons; padding by at most 45 L edges and one terminal Y+; Bob endpoint score differs by at most 3',
            'scope':'fixed literal eleven-edge family on the two displayed closed slabs; arbitrary Q6.1 and Q6.2 remain open'}
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
