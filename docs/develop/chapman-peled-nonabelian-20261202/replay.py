#!/usr/bin/env python3
"""Exact finite checks for the lattice, matrix, and transport arguments."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product
from math import gcd, prod


def compose(a, b):
    return tuple(a[x] for x in b)


def inverse(a):
    return tuple(a.index(x) for x in range(len(a)))


def moved(a, b):
    return Fraction(sum(x != y for x, y in zip(a, b)), len(a))


def subset(items, mask):
    return tuple(x for i, x in enumerate(items) if mask & (1 << i))


def determinant(matrix):
    r = len(matrix)
    if not r:
        return 1
    total = 0
    for order in permutations(range(r)):
        sign = (-1) ** sum(order[i] > order[j] for i in range(r) for j in range(i+1, r))
        term = sign
        for i in range(r):
            term *= matrix[i][order[i]]
        total += term
    return total


@lru_cache(None)
def rank_index(rows, width):
    """Rank and index of row lattice in saturation, by determinantal divisors."""
    for h in range(min(len(rows), width), 0, -1):
        index = 0
        for chosen in combinations(rows, h):
            for columns in combinations(range(width), h):
                minor = tuple(tuple(row[i] for i in columns) for row in chosen)
                index = gcd(index, abs(determinant(minor)))
                if index == 1:
                    return h, index
        if index:
            return h, index
    return 0, 1


def lattice_contains(rows, row, width):
    if row in rows:
        return True
    return rank_index(rows, width) == rank_index(rows + (row,), width)


edges = tuple(combinations(range(4), 2))
faces = tuple(combinations(range(4), 3))


def signed_row(face, support):
    i, j, k = face
    return tuple(int(e == (i, j)) + int(e == (j, k)) - int(e == (i, k)) for e in support)


def check_lattices():
    generated_cases = 0
    assignment_cases = 0
    for smask in range(1 << len(edges)):
        support = subset(edges, smask)
        rows = tuple(signed_row(face, support) for face in faces)
        width = len(support)
        # All possible zero-row sets, including those unattainable as kernels.
        for mask in range(1 << len(rows)):
            zero_rows = subset(rows, mask)
            rank, index = rank_index(zero_rows, width)
            base = ()
            for row in zero_rows:
                if rank_index(base + (row,), width)[0] > len(base):
                    base += (row,)
            initial_index = rank_index(base, width)[1]
            assert len(base) == rank
            assert initial_index ** 2 <= 3 ** rank
            for row in zero_rows:
                if not lattice_contains(base, row, width):
                    old_index = rank_index(base, width)[1]
                    base += (row,)
                    new_index = rank_index(base, width)[1]
                    assert old_index % new_index == 0 and old_index >= 2 * new_index
            assert rank_index(base, width) == (rank, index)
            assert len(base) <= 2 * width
            assert all(lattice_contains(base, row, width) for row in zero_rows)
            generated_cases += 1
        # The zero-row lattice detects exactly the zero set, even modulo 4.
        for modulus in (2, 3, 4):
            for labels in product(range(1, modulus), repeat=width):
                zero = tuple(sum(a*b for a,b in zip(row, labels)) % modulus == 0 for row in rows)
                zero_rows = tuple(row for row, vanishes in zip(rows, zero) if vanishes)
                assert tuple(lattice_contains(zero_rows, row, width) for row in rows) == zero
                assignment_cases += 1
    print('Signed lattice generation and zero-set determination:', generated_cases, assignment_cases)


def mm(a, b, q):
    return ((a[0]*b[0]+a[1]*b[2]) % q, (a[0]*b[1]+a[1]*b[3]) % q,
            (a[2]*b[0]+a[3]*b[2]) % q, (a[2]*b[1]+a[3]*b[3]) % q)


def mi(a, q):
    det = (a[0]*a[3]-a[1]*a[2]) % q
    scale = pow(det, -1, q)
    return tuple(scale*x % q for x in (a[3], -a[1], -a[2], a[0]))


def canon(a, q):
    scale = pow(next(x for x in a if x), -1, q)
    return tuple(x*scale % q for x in a)


def scalar(a):
    return a[1] == a[2] == 0 and a[0] == a[3]


def projective_action(a, q):
    lines = tuple((x,1) for x in range(q)) + ((1,0),)
    def image(v):
        x, y = v
        out = ((a[0]*x+a[1]*y) % q, (a[2]*x+a[3]*y) % q)
        if out[1]:
            return (out[0]*pow(out[1],-1,q) % q, 1)
        return (1,0)
    return tuple(lines.index(image(v)) for v in lines)


def check_actions():
    count = 0
    for q in (2, 3, 5, 7, 11):
        all_matrices = (a for a in product(range(q),repeat=4) if (a[0]*a[3]-a[1]*a[2]) % q)
        reps = {canon(a, q) for a in all_matrices}
        identity = tuple(range(q+1))
        assert len(reps) == q*(q*q-1)
        for a in reps:
            p = projective_action(a, q)
            assert (p == identity) == scalar(a)
            if p != identity:
                assert moved(p,identity) >= Fraction(1,2)
            assert compose(p,projective_action(mi(a,q),q)) == identity
            count += 1
        for u in range(1,q):
            for v in range(q):
                aff = tuple((u*x+v) % q for x in range(q))
                if aff != tuple(range(q)):
                    assert moved(aff,tuple(range(q))) >= Fraction(1,2)
    for m in range(3,41):
        identity = tuple(range(m))
        for sign, offset in product((1,-1),range(m)):
            a = tuple((sign*x+offset) % m for x in range(m))
            if a != identity:
                assert moved(a,identity) >= Fraction(1,2)
        t = tuple((x+1) % m for x in range(m))
        r = tuple((-x) % m for x in range(m))
        assert compose(t,r) != compose(r,t)
    print('Projective movement and inverse checks:', count, 'classes; affine and dihedral checked')


def check_matrix_words():
    I = (1,0,0,1)
    count = 0
    # K5, initialize the star at 0. First batch knows 12,23,34;
    # next knows 13 and 24 using prior edges; final batch knows 14.
    # Use a,b,c as exceptions; other edges follow their witnesses.
    for q in (2,3):
        reps = {canon(a,q) for a in product(range(q),repeat=4) if (a[0]*a[3]-a[1]*a[2])%q}
        for a,b,c in product(sorted(reps),repeat=3):
            labels = {(0,i):I for i in range(1,5)}
            labels.update({(1,2):a,(2,3):b,(3,4):c})
            labels[1,3] = mm(a,b,q)
            labels[2,4] = mm(b,c,q)
            labels[1,4] = mm(labels[1,3],c,q)
            act = {e:projective_action(z,q) for e,z in labels.items()}
            for i,j,k in combinations(range(5),3):
                hol = mm(mm(labels[i,j],labels[j,k],q),mi(labels[i,k],q),q)
                perm = compose(compose(act[i,j],act[j,k]),inverse(act[i,k]))
                assert scalar(hol) == (perm == tuple(range(q+1)))
            for i,j,k in ((1,2,3),(2,3,4),(1,3,4)):
                assert scalar(mm(mm(labels[i,j],labels[j,k],q),mi(labels[i,k],q),q))
            count += 1
    print('Batched matrix word reconstruction and scalar residuals:', count, 'assignments')


def check_wreath():
    # S3 on three sheets inside C2 on two blocks, exhaustive edges and triples.
    local = tuple(permutations(range(3)))
    id6 = tuple(range(6))
    id2 = (0,1)
    entries = []
    for q,h0,h1 in product((id2,(1,0)),local,local):
        h = (h0,h1)
        a = tuple(3*q[v]+h[v][u] for v in range(2) for u in range(3))
        repaired = tuple(3*v+h[v][u] for v in range(2) for u in range(3))
        assert moved(a,repaired) == moved(q,id2)
        entries.append((q,a,repaired))
    count = 0
    for (q,a,a0),(r,b,b0),(s,c,c0) in product(entries,repeat=3):
        curvature = moved(compose(compose(a,b),c),id6)
        quotient = moved(compose(compose(q,r),s),id2)
        assert quotient <= curvature
        next_curvature = moved(compose(compose(a0,b0),c0),id6)
        assert next_curvature <= curvature + moved(a,a0)+moved(b,b0)+moved(c,c0)
        count += 1
    print('Wreath quotient/edit Hamming inequalities:', count, 'triples')


def check_constants():
    assert Fraction(14,1024)<Fraction(1,48)
    assert Fraction(1,24)-Fraction(14,1024)>Fraction(1,48)
    assert Fraction(1,48)-Fraction(1,256)>Fraction(1,64)
    assert 64*2**14 == 2**20
    assert Fraction(2**20,2**28)==Fraction(1,256)
    assert Fraction(3,5)*2 > Fraction(9,8)
    assert (4**2-1)//3 == 5
    for q in (Fraction(1,16),Fraction(1,8)):
        b = q/(1-q)
        assert q+(1-q)*b == 2*q
    print('Rational entropy, Chernoff, repair and marking constants: passed')


def check_sampling():
    layers = (Fraction(1, 64), Fraction(1, 16), Fraction(1, 64), Fraction(1, 8))
    p = Fraction(1,4)
    survive = prod(1 - layer for layer in layers)
    pstar = 1-survive
    last = (p-pstar)/(1-pstar)
    assert 0 <= last <= 1
    layers += (last,)
    outcomes = (0, 1)
    joint = {pair: Fraction(0) for pair in product(outcomes, repeat=2)}
    for first, second in product(product(outcomes, repeat=len(layers)), repeat=2):
        probability = prod(
            layer if present else 1 - layer
            for indicators in (first, second)
            for present, layer in zip(indicators, layers)
        )
        joint[any(first), any(second)] += probability
    assert tuple(joint.values()) == ((1 - p)**2, (1 - p)*p, p*(1 - p), p**2)
    print('Exact two-face Bernoulli union law:', ', '.join(map(str, joint.values())))


if __name__ == '__main__':
    check_lattices()
    check_actions()
    check_matrix_words()
    check_wreath()
    check_constants()
    check_sampling()
    print('All finite checks passed.')
