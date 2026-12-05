"""Exact, local checks for proof.txt; no network or shared writes.

Run: python3 -B check.py. Requires SymPy. All certificate comparisons use
integers/rationals and outward rational root/log enclosures. No float tests.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import hashlib
import json
import os
import subprocess

import sympy as sp

HERE = Path(__file__).resolve().parent
PIN = 'dec8be9f58a8731f6506329d1f9d3af944efc3f1'
REPO = Path('/Users/macstudio/omega/trureturing-source-theories')
PREFIX = 'docs/develop/theory/ContextualSpacetimeQuantum/'
GAP = Path('/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/wu-phase-complete-orbit-20261205/gap')
SCALE = 10**36


def down(x):
    return F((x*SCALE).__floor__(), SCALE)


def up(x):
    return F((x*SCALE).__ceil__(), SCALE)


@dataclass(frozen=True)
class I:
    lo: F
    hi: F

    def __post_init__(self):
        object.__setattr__(self, 'lo', down(F(self.lo)))
        object.__setattr__(self, 'hi', up(F(self.hi)))
        assert self.lo <= self.hi

    def __add__(self, y):
        y = interval(y)
        return I(self.lo+y.lo, self.hi+y.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, y):
        return self + -interval(y)

    def __rsub__(self, y):
        return interval(y) + -self

    def __mul__(self, y):
        y = interval(y)
        ends = [a*b for a in (self.lo,self.hi) for b in (y.lo,y.hi)]
        return I(min(ends), max(ends))

    __rmul__ = __mul__

    def __truediv__(self, y):
        y = interval(y)
        assert y.lo > 0 or y.hi < 0
        return self*I(1/y.hi, 1/y.lo)

    def json(self):
        return {'lower':str(self.lo), 'upper':str(self.hi)}


def interval(x):
    return x if isinstance(x,I) else I(F(x),F(x))


def logbase(x):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    power, value = z, F(0)
    for j in range(44):
        value += 2*power/(2*j+1)
        power *= z*z
    return I(value, value+2*power/(89*(1-z*z)))


LOG2 = logbase(F(2))


def logq(x):
    x = F(x)
    assert x > 0
    shift = 0
    while x > 2:
        x /= 2
        shift += 1
    while x < 1:
        x *= 2
        shift -= 1
    return logbase(x)+shift*LOG2


def rootq(x, degree):
    x = F(x)
    assert x >= 0
    scale = 2**120
    low, high = 0, scale
    while F(high,scale)**degree < x:
        high *= 2
    while high-low > 1:
        mid = (high+low)//2
        if F(mid,scale)**degree <= x:
            low = mid
        else:
            high = mid
    assert F(low,scale)**degree <= x <= F(high,scale)**degree
    return I(F(low,scale),F(high,scale))


def rational(x):
    x = sp.cancel(sp.expand_complex(x))
    assert x.is_Rational, x
    return F(int(x.p),int(x.q))


def k(u,v):
    return (2*u-v)**2*(2*u+v)


def expressions(roots):
    a,b,c,d = roots
    A = k(b,a)+k(d,c)
    B = k(c,a)+k(d,b)
    H = []
    for i in range(4):
        ids = [j for j in range(4) if j != i]
        H.append((sum(k(roots[l],roots[j]) for j,l in combinations(ids,2))
                  +3*roots[i]**3)/2)
    return A,B,H


def symbolic_checks():
    u,v,a,b,c,d = sp.symbols('u v a b c d', real=True)
    assert sp.expand(k(v,u)-k(u,v)-(v-u)*(7*v*v+5*u*v+7*u*u)) == 0
    assert sp.expand(2*k(u,v)-k(u,u)-k(v,v)
                     -(u-v)*(13*u*u+5*u*v+v*v)) == 0
    assert sp.expand(k(d,a)+k(c,b)-k(c,a)-k(d,b)
                     -(a-b)*(c-d)*(2*(a+b)+4*(c+d))) == 0
    # Exact factor for the strict square-root coercivity comparison.
    x,y = sp.symbols('x y', nonnegative=True)
    assert sp.expand(9*(x*x-y*y)**2*(x*x+y*y)-8*(x**3-y**3)**2
                     -(x-y)**4*(x*x+4*x*y+y*y)) == 0
    A0 = F(17,64)*(1+F(8,343))
    Hfloors = [F(1029,128),F(3,2),F(1089,896),F(63,128)]
    beta_floor = F(9675,43904)
    assert A0 == F(5967,21952)
    assert min([(F(63,64)-A0)/2]+[h-A0 for h in Hfloors]) == beta_floor
    return {'orientation_identity':True,'loop_identity':True,
            'third_pairing_identity':True,'strict_coercivity_factorization':True,
            'cone_A_upper_coefficient':str(A0),'cone_beta_lower_coefficient':str(beta_floor)}


def vertices():
    """Enumerate every rational basic feasible point of (6)."""
    columns = []
    for i in range(4):
        for j in range(4):
            v = [0]*4
            v[i] += 1
            v[j] += 1
            columns.append(v)
    mat = sp.Matrix(4,16,lambda i,j:columns[j][i])
    found = set()
    for ids in combinations(range(16),4):
        sub = mat[:,list(ids)]
        if sub.det() == 0:
            continue
        z = sub.inv()*sp.ones(4,1)
        if any(t < 0 for t in z):
            continue
        full = [F(0)]*16
        for i,t in zip(ids,z):
            full[i] = rational(t)
        found.add(tuple(full))
    counts = {}
    for vertex in found:
        support = [(i,j,z) for i in range(4) for j in range(4)
                   if (z := vertex[4*i+j])]
        for i in range(4):
            assert sum(vertex[4*i+j]+vertex[4*j+i] for j in range(4)) == 1
        loops = sum(i == j for i,j,z in support)
        key = {4:'four_loops',2:'one_edge_two_loops',1:'triangle_loop',0:'two_edges'}[loops]
        assert len(support) == {'four_loops':4,'one_edge_two_loops':3,
                                'triangle_loop':4,'two_edges':2}[key]
        assert all(z == (F(1,2) if i == j or key == 'triangle_loop' else 1)
                   for i,j,z in support)
        counts[key] = counts.get(key,0)+1
    assert counts == {'four_loops':1,'one_edge_two_loops':12,
                     'triangle_loop':32,'two_edges':12}, counts
    return sorted(found), counts


def vertex_cost(vertex,roots):
    return sum(k(roots[i],roots[j])*vertex[4*i+j]
               for i in range(4) for j in range(4))


def exact_energy(U,roots,t,J):
    M1 = U*sp.diag(*roots)*U.adjoint()
    M2 = U*sp.diag(*(r*r for r in roots))*U.adjoint()
    M3 = U*sp.diag(*(r**3 for r in roots))*U.adjoint()
    T = sum(r**3 for r in roots)
    m23 = rational(sp.trace(M2*J*M1*J.adjoint())/T)
    m13 = rational(sp.trace(M1*J*M2*J.adjoint())/T)
    occupation = rational(sp.trace(M3*(t**3*J*J.adjoint()+J.adjoint()*J))/T)
    energy = F(9,4*(1+t**3))*(occupation-t*t*m23-t*m13)
    return energy, m23, m13


def cold_qubit(s,q):
    x,y = rootq(s,3),rootq(1-s,3)
    z = (q-s)/(1-2*s)
    m23 = (x*x+(y*y-x*x)*z)*(y-(y-x)*z)
    m13 = (x+(y-x)*z)*(y*y-(y*y-x*x)*z)
    E = F(9,4*4097)*(1+4095*interval(q)-256*m23-16*m13)
    field = logq(F(4097,4096))+12*q*LOG2
    h = -s*logq(s)-(1-s)*logq(1-s)
    alpha = interval(F(255,1456))/LOG2
    return E, E-alpha*(field-h), E-alpha*field, h


def fixtures(all_vertices):
    roots = [F(14),F(8),F(2),F(1)]
    T = sum(r**3 for r in roots)
    A,B,H = expressions(roots)
    beta = min([(B-A)/2]+[h-A for h in H])
    assert A == 120 and beta > 0 and min(vertex_cost(v,roots) for v in all_vertices) == A
    # A commutator-corrected degree-polytope inequality, checked at ALL vertices.
    for v in all_vertices:
        N = sum(v[4*i+j] for i in range(4) for j in range(4) if (i<2)!=(j<2))
        assert vertex_cost(v,roots)-beta*N >= A
    M = A/(4*T)
    assert M == F(6,653)
    RA = interval(F(152,653))-F(1792,29385)*rootq(F(14),2)
    sq = [rootq(F(r**3,T),2) for r in roots]
    RA_direct = ((sq[0]-rootq(8,2)*sq[1])*(sq[0]-rootq(8,2)*sq[1])
                 +(sq[2]-rootq(8,2)*sq[3])*(sq[2]-rootq(8,2)*sq[3]))/9
    RB = ((sq[0]-rootq(8,2)*sq[2])*(sq[0]-rootq(8,2)*sq[2])
          +(sq[1]-rootq(8,2)*sq[3])*(sq[1]-rootq(8,2)*sq[3]))/9
    assert max(RA.lo,RA_direct.lo) <= min(RA.hi,RA_direct.hi)
    assert RA.hi < RB.lo
    threshold = F(9477,1136000)
    assert 0 < RA.lo < RA.hi < threshold < M
    assert interval(M).lo > 2*RA.hi
    theta = F(71,156)
    global_new = theta*M-F(243,64000)
    global_old = theta*RA-F(243,64000)
    assert global_new == F(209173,543296000) and global_old.hi < 0

    e = sp.Matrix([[0,1],[0,0]])
    Jw = sp.kronecker_product(e,sp.eye(2))
    Jc = sp.kronecker_product(sp.diag(1,-1),e)
    assert Jc[0,1] == 1 and Jc[2,3] == -1
    V = sp.Matrix([[99,20*sp.I],[20*sp.I,99]])/101
    U0 = sp.kronecker_product(sp.eye(2),V)
    W = sp.eye(4)
    for i in [1,2]:
        W[i,i] = sp.Rational(9999,10001)
    W[1,2] = W[2,1] = sp.I*sp.Rational(200,10001)
    raw_roots = [1,8,2,14]
    records = []
    for label,U in [('attaining',U0),('marginal_correction',U0*W)]:
        assert U.adjoint()*U == sp.eye(4)
        rho = U*sp.diag(*(r**3 for r in raw_roots))*U.adjoint()/T
        assert sp.trace(rho) == 1 and rho == rho.adjoint()
        sigma = sp.Matrix(2,2,lambda i,j:rho[i,j]+rho[2+i,2+j])
        q = rational(sigma[0,0])
        if label == 'attaining':
            s = F(9,3265)
            assert q == F(1390609,33306265)
        else:
            s = (9+504*F(200,10001)**2)/3265
        assert sp.simplify(sigma.det()-sp.Rational(s.numerator,s.denominator)*(1-sp.Rational(s.numerator,s.denominator))) == 0
        assert F(1,10240) < q < F(2724999,50000000)
        warm = rational(rho[0,0]+rho[1,1])
        assert F(1,14) < warm < F(4,25)
        assert F(2744,3265) < F(19,20)
        ew,mw23,mw13 = exact_energy(U,raw_roots,2,Jw)
        ec,mc23,mc13 = exact_energy(U,raw_roots,16,Jc)
        penalty = beta*(s-F(9,3265))**2/(8*T)
        assert ew >= M+penalty
        Q = U*sp.diag(1,0,1,0)*U.adjoint()
        comm = Q*Jw-Jw*Q
        N = rational(sp.trace(comm.adjoint()*comm))
        assert ew >= (A+beta*N)/(4*T)
        assert (s-F(9,3265))**2 <= 2*N
        alpha = interval(F(255,1456))/LOG2
        marginal_energy,marginal_delta,marginal_remainder,h = cold_qubit(s,q)
        old_same = marginal_remainder+theta*RA
        new_same = marginal_remainder+theta*(M+penalty)
        entropy_spectral = sum((F(r**3,T)*logq(F(r**3,T)) for r in raw_roots),interval(0))
        relative_entropy = (entropy_spectral+logq(F(9,8))+logq(F(4097,4096))
                            +3*warm*LOG2+12*q*LOG2)
        delta = interval(ew+ec)-alpha*relative_entropy
        assert delta.lo > new_same.hi and delta.lo > global_new
        spectral_diameter = F(max(raw_roots)**3-min(raw_roots)**3,T)
        marginal_gap = s-F(9,3265)
        assert 0 <= marginal_gap <= spectral_diameter*N
        linear_penalty = beta*marginal_gap/(4*T*spectral_diameter)
        assert ew >= M+linear_penalty
        if label == 'attaining':
            assert ew == M and N == 0 and penalty == 0
            assert old_same.hi < -F(6,10000)
            assert new_same.lo > F(14,10000)
        else:
            assert penalty > 0 and N > 0
        records.append({'label':label,'spectrum':['2744/3265','512/3265','8/3265','1/3265'],
                        'rho':[[str(sp.cancel(rho[i,j])) for j in range(4)] for i in range(4)],
                        'cold_marginal':[[str(sp.cancel(sigma[i,j])) for j in range(2)] for i in range(2)],
                        'q':str(q),'s':str(s),'warm_occupation':str(warm),
                        'warm_energy':str(ew),'signed_cold_energy':str(ec),
                        'warm_mixed_traces_23_13':[str(mw23),str(mw13)],
                        'signed_cold_mixed_traces_23_13':[str(mc23),str(mc13)],
                        'spectral_minimum':str(M),'beta_raw':str(beta),'crossing_mass_N':str(N),
                        'same_marginal_energy_penalty':str(penalty),
                        'cold_qubit_energy':marginal_energy.json(),
                        'cold_qubit_delta':marginal_delta.json(),
                        'old_same_marginal_bound':old_same.json(),'new_same_marginal_bound':new_same.json(),
                        'actual_signed_deficit':delta.json()})
    return {'A':str(A),'B':str(B),'H':[str(h) for h in H],
            'R_A':RA.json(),'R_B':RB.json(),'orbit_minimum':str(M),
            'old_global_floor':global_old.json(),'new_global_floor':str(global_new),
            'physical_fixtures':records}


def obstruction(all_vertices):
    roots = [F(1),F(3,4),F(1,4),F(0)]
    T = sum(r**3 for r in roots)
    A,B,H = expressions(roots)
    assert T == F(23,16) and A == F(41,64) and B == F(51,64)
    assert H == [F(225,128),F(85,64),F(67,64),F(69,128)]
    costs = [(vertex_cost(v,roots),v) for v in all_vertices]
    minimum = min(c for c,v in costs)
    optimizers = [v for c,v in costs if c == minimum]
    # Zero root gives a strict cost comparison to every other vertex.
    assert len(optimizers) == 1
    w = optimizers[0]
    assert minimum == H[3] and w[15] == F(1,2)
    assert minimum/(4*T) == F(3,32) < A/(4*T) == F(41,368)
    capped = [F(0)]*16
    for i,j,z in [(1,0,F(3,4)),(2,0,F(1,4)),(2,1,F(1,4)),(3,2,F(1,2)),(3,3,F(1,4))]:
        capped[4*i+j] = z
    for i in range(4):
        assert sum(capped[4*i+j]+capped[4*j+i] for j in range(4)) == 1
        assert capped[4*i+i] <= F(1,4)
    capped_cost = vertex_cost(capped,roots)/(4*T)
    assert capped_cost == F(151,1472) < A/(4*T)
    # Exact positive fourth-root witness: this is not solely a singular face.
    full = [F(1),F(3,4),F(1,4),F(1,1000)]
    Af,Bf,Hf = expressions(full)
    assert Hf[3] < min(Af,Bf,*Hf[:3])
    return {'raw_roots':[str(r) for r in roots],'A':str(A),'B':str(B),'H':[str(h) for h in H],
            'unique_relaxed_optimizer':[[str(w[4*i+j]) for j in range(4)]for i in range(4)],
            'relaxed_floor':str(minimum/(4*T)),'paired_floor':str(A/(4*T)),
            'forbidden_diagonal_weight':'1/2 > 1/4',
            'diagonal_capped_feasible_relaxation_cost':str(capped_cost),
            'positive_fourth_root_triangle_obstruction':True,
            'physical_orbit_minimum_outside_attained_region':'not determined'}


def source_binding():
    env = dict(os.environ,GIT_NO_LAZY_FETCH='1',GIT_OPTIONAL_LOCKS='0')
    names = ['WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md',
             'WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md',
             'WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION.md',
             'WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_II.md',
             'WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md',
             'WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md',
             'WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md']
    sources = []
    for name in names:
        path = PREFIX+name
        data = subprocess.check_output(['git','show',PIN+':'+path],cwd=REPO,env=env)
        working_data = (REPO/path).read_bytes()
        sources.append({'path':str(REPO/path),'pin':PIN,'sha256':hashlib.sha256(data).hexdigest(),
                        'working_bytes_equal_pin':working_data == data,
                        'working_bytes_preserve_pin':working_data.startswith(data)})
    for path in [GAP/'proof.txt',GAP/'spectral-marginal-stability.txt']:
        sources.append({'path':str(path),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
    return sources


def main():
    identities = symbolic_checks()
    all_vertices, counts = vertices()
    witness = fixtures(all_vertices)
    issue = obstruction(all_vertices)
    result = {'status':'PASS_EXACT_DIRECTED_MINIMUM_AND_SAME_MARGINAL_CORRECTION',
              'pin':PIN,'symbolic_checks':identities,
              'degree_polytope_vertices':len(all_vertices),'vertex_types':counts,
              'witness':witness,'first_obstruction':issue,'source_bindings':source_binding(),
              'universal_proof':'proof.txt sections 2--5; finite checks are not universal sampling',
              'shared_repository_mutations':False,'lean_or_official_acceptance_claimed':False}
    (HERE/'check-results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':result['status'],'vertices':len(all_vertices),
                      'warm_orbit_minimum':witness['orbit_minimum'],
                      'whole_spectral_orbit_deficit_floor':witness['new_global_floor'],
                      'first_obstruction':issue['forbidden_diagonal_weight'],
                      'result':str(HERE/'check-results.json')},indent=2))


if __name__ == '__main__':
    main()
