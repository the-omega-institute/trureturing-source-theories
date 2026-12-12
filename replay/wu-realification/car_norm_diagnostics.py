"""Small independent checks of the actual signed generators; no Lean or network."""
import itertools
import json

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply

I = np.eye(2, dtype=complex)
e = np.array([[0, 1], [0, 0]], dtype=complex)
X = e + e.T
Y = 1j * (e.T - e)
Z = np.diag([1, -1]).astype(complex)


def tensor(*xs):
    out = np.ones((1, 1), dtype=complex)
    for x in xs:
        out = np.kron(out, x)
    return out


def jumps(signs):
    n = len(signs)
    return [tensor(*[e if h == j else Z if h < j and signs[h, j] == -1 else I
                      for h in range(n)]) for j in range(n)]


def generator(A, js, fields):
    out = np.zeros_like(A, dtype=complex)
    for j, b in zip(js, fields):
        z = np.exp(b)
        for v, rate in ((j, 2 / (1 + z)), (j.conj().T, 2 * z / (1 + z))):
            h = v.conj().T @ v
            out += rate * ((h @ A + A @ h) / 2 - v.conj().T @ A @ v)
    return out


def evolve(A, js, fields, t):
    d = len(A)
    eye = sparse.eye(d, format='csc', dtype=complex)
    sup = sparse.csc_matrix((d * d, d * d), dtype=complex)
    for j, b in zip(js, fields):
        z = np.exp(b)
        for v, rate in ((j, 2 / (1 + z)), (j.conj().T, 2 * z / (1 + z))):
            v = sparse.csc_matrix(v)
            h = v.getH() @ v
            sup += rate * ((sparse.kron(eye, h) + sparse.kron(h.T, eye)) / 2
                           - sparse.kron(v.T, v.getH()))
    return expm_multiply(-t * sup, A.reshape(-1, order='F')).reshape((d, d), order='F')


def ref(fields):
    return np.real(np.diag(tensor(*[np.diag([1, np.exp(b)]) / (1 + np.exp(b))
                                   for b in fields])))


def power(A, p):
    val, U = np.linalg.eigh((A + A.conj().T) / 2)
    assert val.min() > 0
    return (U * val**p) @ U.conj().T


def norm(A, D, p):
    g = D**(1 / (2 * p))
    val = np.linalg.eigvalsh(g[:, None] * A * g[None, :])
    return float(np.sum(np.maximum(val, 0)**p)**(1 / p))


def energy(rho, js, fields, s):
    a, th, K = 1 - 1 / s, 1 / s, s * s / (s - 1)
    ra, rt = power(rho, a), power(rho, th)
    out = 0j
    for j, b in zip(js, fields):
        z = np.exp(b)
        out += K / (2 * (1 + z)) * (
            z * np.trace(rho @ j @ j.conj().T) + np.trace(rho @ j.conj().T @ j)
            - z**a * np.trace(ra @ j @ rt @ j.conj().T)
            - z**th * np.trace(rt @ j @ ra @ j.conj().T))
    return float(np.real(out))


def deficit(rho, js, fields, s, cap):
    vals = np.linalg.eigvalsh(rho)
    ent = np.sum(vals * np.log(vals)) - np.sum(np.real(np.diag(rho)) * np.log(ref(fields)))
    K = s * s / (s - 1)
    alpha = K * np.sinh(cap / (2 * s)) * np.sinh(cap * (1 - 1 / s) / 2) / (cap * np.sinh(cap / 2))
    return energy(rho, js, fields, s) - alpha * ent


rng = np.random.default_rng(20261212)


def positive(d, even=False):
    A = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    A = A @ A.conj().T + np.eye(d)
    if even:
        par = tensor(*([Z] * (d.bit_length() - 1)))
        A = (A + par @ A @ par) / 2
    return A / np.trace(A)


report = {'scope': 'finite matrix diagnostics supporting the ordinary proof, not a proof by sampling',
          'inputs': {}, 'pinned_sources': [], 'exact_pauli': {}, 'fixtures': []}
for n in range(1, 5):
    js = jumps(-np.ones((n, n), dtype=int))
    gaps = []
    for word in itertools.product(range(4), repeat=n):
        A = tensor(*[[I, X, Y, Z][j] for j in word])
        chi, degree, off = 1, 0, 0
        for letter in word:
            if letter in (1, 2):
                degree += 1
                off += 1
                chi *= -1
            else:
                degree += 1 - chi if letter == 0 else 1 + chi
        assert np.array_equal(generator(A, js, [0] * n), degree * A)
        if off % 2 == 0 and any(word):
            gaps.append(degree)
    assert min(gaps) == 2
    report['exact_pauli'][str(n) + '_flag_modes'] = {'strings_checked': 4**n, 'even_gap': min(gaps)}

js2 = jumps(-np.ones((2, 2), dtype=int))
W = tensor(Y, X)
P = (np.eye(4) + W) / 2
R = np.eye(4) - P
assert np.array_equal(W @ W, np.eye(4))
assert np.array_equal(W.conj(), -W)
assert np.array_equal(W @ tensor(Z, Z), tensor(Z, Z) @ W)
assert np.array_equal(generator(W, js2, [0, 0]), 2 * W)
assert np.trace(P @ generator(P, js2, [0, 0])) == 2
report['exact_pauli']['two_flag_B'] = 2

# The larger total-even algebra must not replace the per-copy-even tensor algebra.
A = tensor(X, I, X, I)
fourj = jumps(-np.ones((4, 4), dtype=int))
actual = generator(A, fourj, [0] * 4)
local = generator(tensor(X, I), js2, [0, 0])
independent = tensor(local, tensor(X, I)) + tensor(tensor(X, I), local)
assert np.array_equal(actual, 4 * A) and np.array_equal(independent, 6 * A)
report['exact_pauli']['total_even_is_insufficient'] = {'actual_eigenvalue': 4, 'independent_eigenvalue': 6}

fields0, cap, t, p, r = [0.7, 1.4], 1.4, 0.41, 1.7, 3.4
for car in (False, True):
    rho = positive(4, even=car)
    B = positive(4, even=car)
    for N in (1, 2):
        active_fields = fields0 * N
        nr = tensor(*([rho] * N))
        nb = tensor(*([B] * N))
        nf, k = (2, 4) if car else (1, 2)
        pf = P if car else (I + Y) / 2
        qf = np.eye(k) - pf
        n = 2 * N + nf
        signs = -np.ones((n, n), dtype=int) if car else np.ones((n, n), dtype=int)
        if not car:
            for copy in range(N):
                j = nf + 2 * copy
                signs[j, j + 1] = signs[j + 1, j] = -1
        fields = active_fields + [0] * nf if car else [0] * nf + active_fields
        js = jumps(signs)
        pair = (lambda H, Hc: tensor(H, pf) + tensor(Hc, qf)) if car else (
                lambda H, Hc: tensor(pf, H) + tensor(qf, Hc))
        omega = pair(nr, nr.conj()) / k
        encoded = pair(nb, nb.conj())
        assert np.max(np.abs(encoded.imag)) < 1e-14
        D = ref(fields)
        norm_error = abs(norm(encoded, D, p) - norm(B, ref(fields0), p)**N)
        evolved = evolve(encoded, js, fields, t)
        active_t = evolve(B, js2, fields0, t)
        nt = tensor(*([active_t] * N))
        mixing = (1 + np.exp(-(2 if car else 1) * t)) / 2
        expected = pair(mixing * nt + (1 - mixing) * nt.conj(),
                        mixing * nt.conj() + (1 - mixing) * nt)
        evolution_error = float(np.max(np.abs(evolved - expected)))
        lower = mixing * norm(active_t, ref(fields0), r)**N
        lower_slack = norm(evolved, D, r) - lower
        errors = {}
        for s in (1.3, 2.0, 3.7):
            K = s * s / (s - 1)
            overlap = float(np.trace(power(rho, 1 - 1 / s) @ power(rho.conj(), 1 / s)).real)
            expected_phi = N * deficit(rho, js2, fields0, s, cap) + K / (4 if car else 8) * (1 - overlap**N)
            errors[str(s)] = abs(deficit(omega, js, fields, s, cap) - expected_phi)
        # Also read back energy from the physical Gibbs congruence, not only density formula.
        s = 3.7
        g = D**(1 / (2 * s))
        rt = power(omega, 1 / s)
        inp = rt / g[:, None] / g[None, :]
        LX = generator(inp, js, fields)
        direct_energy = s*s/(4*(s-1)) * np.trace(power(rt, s-1) @ (g[:, None] * LX * g[None, :])).real
        readback_error = abs(direct_energy - energy(omega, js, fields, s))
        assert max(norm_error, evolution_error, readback_error, *errors.values()) < 2e-10
        assert lower_slack >= -2e-12
        report['fixtures'].append({'class': 'all_CAR_per_copy_even' if car else 'arbitrary_sign_independent_copies',
                                   'active_copies': N, 'modes': n, 'matrix_dimension': 2**n,
                                   'fields': fields, 'cap': cap, 'p': p, 'r': r, 't': t,
                                   'input_norm_error': norm_error, 'actual_semigroup_error': evolution_error,
                                   'flag_mixing': mixing, 'norm_lower_bound_slack': lower_slack,
                                   'deficit_errors': errors, 'Gibbs_energy_readback_error': readback_error})

report['status'] = 'PASS'
print(json.dumps(report, indent=2))
