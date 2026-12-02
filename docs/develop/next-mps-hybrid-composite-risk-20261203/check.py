"""Finite physical checks for proof.txt. No builds or global optimization."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import sqrt, log
import numpy as np

a, b, r = F(24, 25), F(79, 75), F(1, 75)
umax = b * 6 * r * r / (8 * a * a)
kappa = b * b / (2 * a**3 * (1 - umax))
assert umax == F(79, 518400)
assert kappa == F(3900625, 6219852) < F(2, 3)
assert a / (4 * b) == F(18, 79)

ref_u = np.array([1., -1., 0.]) / sqrt(2)
ref_v = np.array([1., 1., -2.]) / sqrt(6)
P = np.ones((3, 3)) / 3
Q = np.eye(3) - P


def matrix(angle, orientation, delta):
    u = np.cos(angle) * ref_u + np.sin(angle) * ref_v
    v = orientation * (-np.sin(angle) * ref_u + np.cos(angle) * ref_v)
    return P + float(r) * (Q + np.outer(u, v) + delta * np.outer(v, u))


def sector_data(M, ell, z):
    dest, source = z
    vectors, counts = [], []
    for internal in product(range(3), repeat=ell - 1):
        path = (source,) + internal + (dest,)
        mult = np.zeros(9, dtype=int)
        probability = 1 / 3
        for j, i in zip(path[:-1], path[1:]):
            probability *= M[i, j]
            mult[3*i + j] += 1
        vectors.append(sqrt(probability))
        counts.append(tuple(mult))
    return np.array(vectors), counts


def pure_error(u, v):
    A, B, w = np.dot(u, u), np.dot(v, v), np.dot(u, v)
    if A + B == 0:
        return 0.
    disc = (A - B)**2 + 4 * max(0., A * B - w*w)
    return w*w / (A + B + sqrt(disc))


physical_cases = 0
spectral_cases = 0
for h in [0.2, 0.7, 1.]:
    for s0, s1 in product([-1, 1], repeat=2):
        M = matrix(0.23, s0, 0.)
        N = matrix(0.71, s1, h)
        assert np.all(M >= float(a)/3 - 1e-15)
        assert np.all(N <= float(b)/3 + 1e-15)
        G = np.sqrt(M*N)
        E = -2*log(max(np.linalg.eigvals(G).real))
        for tilt in np.linspace(0, 1, 41):
            H = M**tilt * N**(1-tilt)
            D = -log(max(np.linalg.eigvals(H).real))
            assert D <= float(kappa) * E + 2e-14
        for ell in [2, 3, 4]:
            e_original = e_edge = e_count = e_coarse = 0.
            diameter = 0
            for z in product(range(3), repeat=2):
                v, counts = sector_data(M, ell, z)
                w, counts2 = sector_data(N, ell, z)
                assert counts == counts2
                assert abs(np.dot(v, v) - np.linalg.matrix_power(M, ell)[z]/3) < 1e-14
                assert abs(np.dot(v, w) - np.linalg.matrix_power(G, ell)[z]/3) < 1e-14
                groups = defaultdict(list)
                cells = defaultdict(list)
                for index, count in enumerate(counts):
                    groups[count].append(index)
                    cells[tuple(c//2 for c in count)].append(index)
                cv = np.array([sqrt(len(idx))*v[idx[0]] for idx in groups.values()])
                cw = np.array([sqrt(len(idx))*w[idx[0]] for idx in groups.values()])
                assert abs(np.dot(cv, cv) - np.dot(v, v)) < 1e-14
                assert abs(np.dot(cv, cw) - np.dot(v, w)) < 1e-14
                for idx in cells.values():
                    diameter = max(diameter, max(sum(abs(x-y) for x, y in zip(counts[i], counts[j]))
                                                   for i in idx for j in idx))
                for singleton in range(9):
                    p, q = M.flat[singleton]/3, N.flat[singleton]/3
                    u, u2 = sqrt(p)*v, sqrt(q)*w
                    e_original += pure_error(u, u2)
                    e_edge += .5*np.minimum(u*u, u2*u2).sum()
                    for idx in groups.values():
                        e_count += pure_error(u[idx], u2[idx])
                    for idx in cells.values():
                        e_coarse += pure_error(u[idx], u2[idx])
            assert abs(e_count - e_edge) < 1e-12
            assert e_original <= e_coarse + 1e-12 <= e_count + 2e-12
            assert e_coarse >= .5*np.exp(-log(float(b/a))*diameter)*e_edge - 1e-12
            physical_cases += 1

        # Check the finite spectral comparison on actual endpoint mixtures.
        nulls = [matrix(t, s0, 0) for t in [.1, .8, 1.5]]
        alts = [matrix(t, s1, h) for t in [.2, .9, 1.6, 2.3]]
        for z in product(range(3), repeat=2):
            U = np.column_stack([sector_data(X, 3, z)[0]/sqrt(len(nulls)) for X in nulls])
            V = np.column_stack([sector_data(X, 3, z)[0]/sqrt(len(alts)) for X in alts])
            A, B = U@U.T, V@V.T
            la, va = np.linalg.eigh(A)
            lb, vb = np.linalg.eigh(B)
            ia, ib = la > 1e-14, lb > 1e-14
            la, va, lb, vb = la[ia], va[:, ia], lb[ib], vb[:, ib]
            overlaps = va.T@vb
            K = np.sum((la[:, None]*lb[None, :])/(la[:, None]+lb[None, :])*overlaps**2)
            bayes = (np.trace(A+B) - np.abs(np.linalg.eigvalsh(A-B)).sum())/4
            W = np.column_stack([U, V])
            eigenvalues, eigenvectors = np.linalg.eigh(W.T@W)
            root = (eigenvectors*np.sqrt(np.maximum(0, eigenvalues)))@eigenvectors.T
            pgm = np.sum(root[:len(nulls), len(nulls):]**2)
            assert K/2 <= bayes + 1e-12
            assert bayes <= pgm + 1e-12
            assert pgm <= 4*K + 1e-12
            spectral_cases += 1

print('Exact rational constants passed.')
print(f'{physical_cases} physical singleton/long-block compression and count-pinching cases passed.')
print(f'{spectral_cases} actual endpoint-mixture spectral comparisons passed.')
print('492 all-tilt transfer comparisons passed; no continuum optimization or build claimed.')
