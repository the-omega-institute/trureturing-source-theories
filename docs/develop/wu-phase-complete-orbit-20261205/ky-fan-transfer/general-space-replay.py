"""Exact complex physical fixtures, separate from the m=2 entropy replay.

Uses SymPy exact Gaussian rationals, no floating acceptance tests.
The exterior calculation expands a determinant in the joint eigenbasis,
independently of the replacement-wedge computation in the manuscript.
"""
from itertools import combinations
import json
import sympy as S


def clean(a):
    return S.simplify(S.expand_complex(a))


def zero(a):
    assert clean(a) == 0, a


def matrix_zero(a):
    for v in a:
        zero(v)


def fixture(m, mode, spectrum):
    n = 2*m
    masses = list(map(S.Rational, spectrum))
    masses = [x/sum(masses) for x in masses]
    assert masses == sorted(masses, reverse=True)
    # Physical coordinate order: low cold warm slots, then high cold slots.
    # Spectral column order: top m, then bottom m.
    U = S.zeros(n)
    pairs = []
    for i in range(m):
        hi, lo = m+i, (i+1) % m
        U[hi, i] = 1
        U[lo, m+i] = 1
        pairs.append((hi, lo, i, m+i))
    c, t = S.Rational(12,13), S.Rational(5,13)
    phase = S.Rational(3,5) + S.I*S.Rational(4,5)
    G = S.eye(n)
    chosen = pairs if mode == 'maximum' else [(2*m-1, 0, m-1, m)]
    # For a single middle-pair rotation those are its actual initial slots.
    if mode != 'maximum':
        hi = next(r for r in range(n) if U[r,m-1] == 1)
        lo = next(r for r in range(n) if U[r,m] == 1)
        # A cyclic derangement for m=2 sends the two middle lines to the
        # same warm slot. Use a fresh assignment in this minimum fixture.
        if hi % m == lo % m:
            other = (lo+1) % m
            U.row_swap(lo,other)
            lo = other
        assert hi % m != lo % m
        chosen = [(hi,lo,m-1,m)]
    for hi,lo,_,_ in chosen:
        G[lo,lo] = G[hi,hi] = c
        G[lo,hi] = t*phase
        G[hi,lo] = -t*S.conjugate(phase)
    U = (G*U).applyfunc(clean)
    matrix_zero(U.H*U-S.eye(n))
    rho = (U*S.diag(*masses)*U.H).applyfunc(clean)
    matrix_zero(rho-rho.H)
    zero(S.trace(rho)-1)
    X = rho[:m,m:]
    s = clean(S.trace(rho[:m,:m]))
    L = sum(masses[m:]); C = 1-2*L; z = s-L
    cold = S.Matrix([[s,S.trace(X)],[S.trace(X.H),1-s]])
    matrix_zero(cold-S.diag(s,1-s))
    assert 0 <= z <= C/2
    hs2 = clean(S.trace(X.H*X))
    singular = []
    for ev,multiplicity in (X.H*X).eigenvals().items():
        singular += [S.sqrt(ev)]*multiplicity
    b = clean(sum(singular))
    zero(b*b-(z*(C-z) if mode == 'maximum' else z*(masses[m-1]-masses[m]-z)))
    if mode != 'maximum':
        zero(hs2-b*b)
        assert X.rank() <= 1
    # Exterior determinant coefficients: the physical low basis vectors
    # expressed in the eigenbasis are the first m columns of U.H.
    q = U.H[:,:m]
    norm = mean = second = 0
    for occupied in combinations(range(n),m):
        coefficient = clean(q.extract(occupied,range(m)).det())
        weight = clean(coefficient*S.conjugate(coefficient))
        energy = sum(masses[i] for i in occupied)
        norm += weight; mean += weight*energy; second += weight*energy*energy
    zero(norm-1); zero(mean-s); zero(second-s*s-hs2)
    g = masses[m-1]-masses[m]
    assert clean(hs2-z*(g-z)) >= 0
    # Polar phase for this weighted permutation cross block; complete zero
    # slots to a unitary without changing its trace dual value.
    V = S.zeros(m)
    used_r = set(); used_c = set()
    for r in range(m):
        for k in range(m):
            if X[r,k] != 0:
                value = clean(X[r,k]/S.sqrt(clean(X[r,k]*S.conjugate(X[r,k]))))
                V[r,k] = value; used_r.add(r); used_c.add(k)
    for r,k in zip(sorted(set(range(m))-used_r),sorted(set(range(m))-used_c)):
        V[r,k] = 1
    matrix_zero(V.H*V-S.eye(m)); zero(S.trace(V.H*X)-b)
    seed = S.eye(m).row_join(V).col_join(V.H.row_join(S.eye(m)))
    # seed/2 is a projection, hence the seed is positive semidefinite.
    matrix_zero(seed*seed-2*seed)
    for k in [2,3,4,7]:
        # The exact character sum removes the cross blocks. The common
        # success is evaluated directly as an ordinary matrix trace.
        zero(S.trace(rho*(seed/k))-(1+2*b)/k)
    return {'m':m,'mode':mode,'s':str(s),'z':str(z),'b':str(b),
            'hs_squared':str(hs2),'exterior_basis_size':S.binomial(n,m).__int__(),
            'complex_nonreal_cells':sum(clean(S.im(v)) != 0 for v in rho),
            'physical_marginal_exact':True,'exterior_variance_exact':True,
            'polar_seed_positive_normalized_by_character_sum':True}


def main():
    rows = []
    for m in [2,3,4]:
        for spectrum in [list(range(2*m,0,-1)),[3]*(m)+[1]*(m),[1]+[0]*(2*m-1)]:
            for mode in ['maximum','minimum']:
                rows.append(fixture(m,mode,spectrum))
    return {'status':'PASS','arithmetic':'exact Gaussian rationals and symbolic square roots',
            'sympy_version':S.__version__,'cases':rows,
            'scope':'General-space norm, actual marginal, determinant variance and polar phase fixtures. No higher-dimensional entropy-envelope assertion.'}


if __name__ == '__main__':
    print(json.dumps(main(),indent=2))
