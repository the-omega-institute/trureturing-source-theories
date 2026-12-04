#!/usr/bin/env python3
"""Independent exact enumeration and constants for the physical comparison audit."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import json
import os
import subprocess

HERE = Path(__file__).resolve().parent
REPO = Path('/Users/macstudio/omega/trureturing-source-theories')
PIN = '34b900aec76f4bb7ce3b52ea43657c10575ca253'
SOURCE = 'docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md'
checks = {}


def check(name, condition):
    assert condition, name
    checks[name] = True


def mm(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(3)) for j in range(3)]
            for i in range(3)]


def add(a, b):
    return [[a[i][j]+b[i][j] for j in range(3)] for i in range(3)]


def scale(t, a):
    return [[t*x for x in row] for row in a]


r = F(1, 75)
L = 1+2*r
P = [[F(1, 3)]*3 for _ in range(3)]
Q = [[F(i == j)-F(1, 3) for j in range(3)] for i in range(3)]
Sc = [[F(1,3), -F(2,3), F(1,3)],
      [-F(2,3), F(1,3), F(1,3)],
      [F(1,3), F(1,3), -F(2,3)]]
Ss = [[F(1), F(0), -F(1)], [F(0), -F(1), F(1)], [-F(1), F(1), F(0)]]
J = [[F(0), -F(1), F(1)], [F(1), F(0), -F(1)], [-F(1), F(1), F(0)]]
zero = [[F(0)]*3 for _ in range(3)]
check('Sc_squared_Q', mm(Sc, Sc) == Q)
check('Ss_hat_squared_3Q', mm(Ss, Ss) == scale(3, Q))
check('Sc_Ss_anticommute', add(mm(Sc,Ss),mm(Ss,Sc)) == zero)
check('J_hat_squared_minus_3Q', mm(J,J) == scale(-3,Q))
check('plane_operators_annihilate_constants', all(sum(row)==0 for a in [Sc,Ss,J] for row in a))


def paths(start, end):
    return [(start,)+p+(end,) for p in product(range(3), repeat=6)]


def counts(path):
    # Transition convention here is (source,destination), unlike verify.py.
    return Counter(zip(path, path[1:]))


def erase_loops(path):
    return (path[0],)+tuple(b for a,b in zip(path,path[1:]) if a != b)


def coarse(n):
    return (all(n[i,i]%2 == 0 for i in range(3)) and
            all((n[i,j]+n[j,i])%2 == 1 for i,j in combinations(range(3),2)))


circle = [(0,1),(1,2),(2,0)]
directed = []
coarse_words = []
circulations = Counter()
unit_profiles = Counter()
interior_table = Counter()
poly_records = []
H = [[P[i][j]+r*Q[i][j] for j in range(3)] for i in range(3)]


def phase(e):
    return e[0] if e[0] == e[1] else 3-sum(e)


for path in paths(0,0):
    n = counts(path)
    if coarse(n):
        coarse_words.append(path)
        flux = [n[a,b]-n[b,a] for a,b in circle]
        assert len(set(flux)) == 1 and flux[0] in [-1,1]
        sigma = flux[0]
        units = [('loop',i) for i in range(3) for _ in range(n[i,i]//2)]
        units += [('pair',min(a,b),max(a,b)) for a,b in circle
                  for _ in range(min(n[a,b],n[b,a]))]
        assert len(units) == 2
        # Reconstruct every transition count from the oriented backbone and units.
        rebuilt = Counter(circle if sigma == 1 else [(b,a) for a,b in circle])
        for unit in units:
            if unit[0] == 'loop':
                rebuilt[unit[1],unit[1]] += 2
            else:
                _,a,b = unit
                rebuilt[a,b] += 1
                rebuilt[b,a] += 1
        assert rebuilt == n
        circulations[sigma] += 1
        unit_profiles[sigma,tuple(sorted(units))] += 1
    if {e for e in n if n[e]%2} != set(circle):
        continue
    directed.append(path)
    extra = tuple(sorted(e for e in n for _ in range((n[e]-int(e in circle))//2)))
    assert len(extra) == 2
    interior_table[extra] += 1
    e,f = extra
    T = F(2,9) if phase(e) == phase(f) else -F(1,9)
    JJ = J[e[1]][e[0]]*J[f[1]][f[0]]/3
    poly = (H[e[1]][e[0]]*H[f[1]][f[0]]+r*r*(T+JJ)/4,
            r*r*(T-JJ)/2, r*r*(T+JJ)/4)
    poly_records.append((path,extra,poly))

expected = {
    ((0,0),(0,0)):5, ((1,1),(1,1)):1, ((2,2),(2,2)):1,
    ((0,0),(1,1)):3, ((0,0),(2,2)):3, ((1,1),(2,2)):1,
    ((0,1),(1,0)):3, ((0,2),(2,0)):3, ((1,2),(2,1)):1,
}
check('all_729_rooted_words', len(paths(0,0)) == 729)
check('interior_directed_21_word_table', interior_table == expected and len(directed)==21)
check('endpoint_coarse_168_words_both_signs', len(coarse_words)==168 and circulations=={-1:84,1:84})
check('endpoint_unique_two_unit_decomposition', len(unit_profiles)==42)

coeff = (
    sum(poly[1]**2 for _,_,poly in poly_records)/r**4,
    sum(2*poly[1]*poly[2] for _,_,poly in poly_records)/r**4,
    sum(poly[2]**2 for _,_,poly in poly_records)/r**4,
)
check('interior_exact_squared_difference', coeff == (F(35,54),F(0),F(7,216)))

# Rebuild all canonical witness supports directly from paths with deleted loops.
witnesses = []
for start,end in product(range(3),repeat=2):
    all_paths = paths(start,end)
    other = [k for k in range(3) if k not in [start,end]]
    backbones = [(start,other[0],other[1],end),(start,other[1],other[0],end)] if start==end else [
        (start,other[0],start,end),(start,end,other[0],end)]
    specifications = [(b,None,F(11,5),F(20,3)) for b in backbones]
    if start != end:
        specifications += [((start,other[0],end),pad,F(3),F(12)) for pad in range(3)]
    prior_supports = set()
    for backbone,pad,S,V in specifications:
        u,v = {},{}
        for i in range(3):
            want = [4*int(j==i)+int(j==pad) for j in range(3)]
            group = [path for path in all_paths if erase_loops(path)==backbone and
                     [counts(path)[j,j] for j in range(3)]==want]
            assert group
            u.update({path:F(1,len(group)) for path in group})
        for i,j in combinations(range(3),2):
            want = [2*int(k in [i,j])+int(k==pad) for k in range(3)]
            group = [path for path in all_paths if erase_loops(path)==backbone and
                     [counts(path)[k,k] for k in range(3)]==want]
            assert group
            v.update({path:F(2,len(group)) for path in group})
        assert sum(x*x for x in u.values())==S
        assert sum(x*x for x in v.values())==V
        assert not (u.keys() & v.keys())
        support = u.keys() | v.keys()
        assert not (support & prior_supports)
        prior_supports.update(support)
        if start==end==0:
            assert all(coarse(counts(path)) for path in support)
        witnesses.append((start,end,backbone,pad,u,v))
check('canonical_witness_norms_and_disjoint_supports_all_nine_sectors', len(witnesses)==36)
check('both_endpoint_cycle_witness_supports_inside_coarse_projection', True)

C0 = F(1,3)+r*r/(6*L*L)
A0 = C0*C0/F(11,5)+(1-C0)**2/F(20,3)
B0 = C0*C0/3+(1-C0)**2/12
m2 = L**4*A0
p = L**4*(6*F(8,25)**3*A0+2*L*F(8,25)**2*B0)
check('canonical_probability_reconstructed', p==F(2099675017496,48944091796875))
check('intersection_removed_norm_lower_bound', m2==F(144990349,1113750000) and m2>F(1,8))
for start,end,backbone,pad,u,v in witnesses:
    if start != 0 or end != 0 or backbone != (0,1,2,0):
        continue
    inner_u = tuple(sum(u.get(path,0)*poly[k] for path,_,poly in poly_records) for k in range(3))
    inner_v = tuple(sum(v.get(path,0)*poly[k] for path,_,poly in poly_records) for k in range(3))
    check('loop_witness_full_polynomial_inner_product', inner_u==(L*L/3+r*r/6,r*r/3,r*r/6))
    check('loop_witness_sum_full_polynomial_inner_product',
          tuple(a+b for a,b in zip(inner_u,inner_v))==(L*L,0,0))

D = F(49,72)*r**4/m2
Dplane = F(25,16)*r**4/L**4
Elo = F(24,25)*r*r/(4*F(79,75))
U = p*D/(7*(1-p*D))
check('interior_geometry_constant', D==F(154,932080815))
check('plane_geometry_constant', Dplane==F(25,562448656) and Dplane<D)
check('pair_rate_lower_coefficient', Elo==F(2,49375))
check('interior_count_rate_upper_coefficient', U==F(4199350034992,4147258968010555614431))
check('interior_strict_ratio_40000', 40000*U<Elo)

# Endpoint estimates use rationalization, uniform entry bounds and exact angle means.
single_factor_error = F(1,12)/F(8,25)
coordinate_error = F(1,6)+2*F(79,225)*single_factor_error
D1 = 1458*r**4
U1 = p*D1/(7*(1-p*D1))
check('endpoint_single_factor_error', single_factor_error==F(25,96))
check('endpoint_coordinate_error_below_half', coordinate_error==F(151,432) and coordinate_error<F(1,2))
check('endpoint_word_bound_conservative', 168*coordinate_error**2 < F(729,4))
check('endpoint_projection_bound', 8*F(729,4)*r**4==D1 and Dplane<D1)
check('endpoint_log_domain', 0<p*D1<1)
check('endpoint_strict_ratio_100', 100*U1<Elo)
check('endpoint_simple_rational_bounds', p<F(43,1000) and D1<F(47,1000000))
check('endpoint_stated_rational_chain', U1<F(2021,7*(10**9-2021))<Elo/100)

env = dict(os.environ,GIT_NO_LAZY_FETCH='1',GIT_OPTIONAL_LOCKS='0')
source = subprocess.check_output(['git','-C',str(REPO),'show',PIN+':'+SOURCE],env=env)
check('read_source_matches_pin', source==(REPO/SOURCE).read_bytes())
pins = {name:sha256((HERE.parent/name).read_bytes()).hexdigest()
        for name in ['proof.txt','endpoint-h1.txt','verify.py']}
pins.update(theory_commit=PIN,theory_sha256=sha256(source).hexdigest(),
            independent_checker_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
result = {
    'status':'pass', 'method':'standard-library exact rational arithmetic and exhaustive legal words',
    'checks':checks, 'input_pins':pins,
    'rooted_seven_edge_words':729, 'interior_directed_sector_words':21,
    'endpoint_coarse_sector_words':168, 'endpoint_words_per_circulation_sign':84,
    'endpoint_two_unit_profiles_per_sign':21, 'canonical_witness_planes':len(witnesses),
    'constants':{k:str(v) for k,v in dict(p=p,m_squared=m2,D=D,Dplane=Dplane,
        E_pair_lower_coefficient=Elo,C2_interior_upper_coefficient=U,
        endpoint_coordinate_error_coefficient=coordinate_error,D1=D1,
        C2_endpoint_upper=U1,endpoint_upper_ratio=U1/Elo).items()},
    'analytic_scope':'Monodromy, span invariance, orientation averaging and intersection geometry are audited analytically in audit.txt; enumeration does not replace them.'
}
(HERE/'independent-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ['checks','input_pins']},indent=2))
print('Exact checks passed:',len(checks))
