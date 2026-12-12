"""Independent literal-matrix diagnostics; the audit contains the continuum proof."""
import json
import math

import numpy as np
from scipy.linalg import expm


def kron_all(xs):
    out = np.ones((1, 1), dtype=complex)
    for x in xs:
        out = np.kron(out, x)
    return out


def power(x, t):
    p, u = np.linalg.eigh((x + x.conj().T) / 2)
    assert p.min() > -2e-13
    # These fixtures have either a resolved faithful spectrum or exact zero roots.
    p = np.where(p < 2e-14, 0.0, p)
    return (u * p ** t) @ u.conj().T


def scalar(z):
    assert abs(z.imag) < 2e-10
    return float(z.real)


def system(fields, signs):
    e = np.array([[0, 1], [0, 0]], dtype=complex)
    z = np.diag([1, -1])
    jumps = []
    m = len(fields)
    for j in range(m):
        jumps.append(kron_all([
            e if i == j else z if i < j and signs[i, j] == -1 else np.eye(2)
            for i in range(m)
        ]))
    d = kron_all([np.diag([1, math.exp(b)]) / (1 + math.exp(b)) for b in fields])
    return jumps, d


def generator(x, jumps, fields):
    out = np.zeros_like(x, dtype=complex)
    for j, b in zip(jumps, fields):
        def kv(v):
            a = v.conj().T @ v
            return (a @ x + x @ a) / 2 - v.conj().T @ x @ v
        out += 2 * (kv(j) + math.exp(b) * kv(j.conj().T)) / (1 + math.exp(b))
    return out


def alpha(s, cap):
    if cap == 0:
        return 0.5
    return s * s / (s - 1) * math.sinh(cap / (2 * s)) * math.sinh(cap * (1 - 1 / s) / 2) / (cap * math.sinh(cap / 2))


def relative(rho, d):
    p = np.linalg.eigvalsh(rho)
    positive = p[p > 0]
    return float(np.sum(positive * np.log(positive)) - np.sum(np.diag(rho).real * np.log(np.diag(d).real)))


def deficit(rho, fields, signs, s, cap):
    jumps, d = system(fields, signs)
    k = s * s / (s - 1)
    theta = 1 / s
    ra, rt = power(rho, 1 - theta), power(rho, theta)
    cell_energy = 0
    for j, b in zip(jumps, fields):
        jd = j.conj().T
        odds = math.exp(b)
        cell_energy += k / (2 * (1 + odds)) * scalar(
            odds * np.trace(rho @ j @ jd) + np.trace(rho @ jd @ j)
            - odds ** (1 - theta) * np.trace(ra @ j @ rt @ jd)
            - odds ** theta * np.trace(rt @ j @ ra @ jd)
        )
    gd = np.diag(d).real ** (theta / 2)
    x = rt / np.outer(gd, gd)
    lx = generator(x, jumps, fields)
    direct_energy = k / 4 * scalar(np.trace(ra @ (lx * np.outer(gd, gd))))
    max_errors['direct_vs_cell'] = max(max_errors['direct_vs_cell'], abs(cell_energy - direct_energy))
    return direct_energy - alpha(s, cap) * relative(rho, d), x


rng = np.random.default_rng(261033686)
max_errors = {k: 0.0 for k in ['direct_vs_cell', 'additivity', 'tensor_flag', 'real_output', 'entropy_additivity', 'norm_clock', 'chernoff_symmetry']}
cases = []
for sign in [-1, 1]:
    signs = np.ones((2, 2), dtype=int)
    signs[0, 1] = signs[1, 0] = sign
    for fields, cap in [([0.0, 0.0], 0.0), ([0.0, 1.3], 2.0), ([0.7, 2.1], 2.1)]:
        a = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
        rho = a @ a.conj().T + np.eye(4) * 0.4
        rho /= np.trace(rho)
        for s in [1.25, math.sqrt(2), 2.0, 2.7, 4.0, 7.3]:
            base, x = deficit(rho, fields, signs, s, cap)
            theta = 1 / s
            f = scalar(np.trace(power(rho, 1 - theta) @ power(rho.conj(), theta)))
            fr = scalar(np.trace(power(rho, theta) @ power(rho.conj(), 1 - theta)))
            max_errors['chernoff_symmetry'] = max(max_errors['chernoff_symmetry'], abs(f - fr))
            n = 2
            rho_n = np.kron(rho, rho)
            signs_n = np.ones((4, 4), dtype=int)
            signs_n[:2, :2] = signs
            signs_n[2:, 2:] = signs
            fields_n = fields * n
            copies, _ = deficit(rho_n, fields_n, signs_n, s, cap)
            max_errors['additivity'] = max(max_errors['additivity'], abs(copies - n * base))
            _, d = system(fields, signs)
            dn = np.kron(d, d)
            max_errors['entropy_additivity'] = max(max_errors['entropy_additivity'], abs(relative(rho_n, dn) - n * relative(rho, d)))
            y = np.array([[0, -1j], [1j, 0]])
            p = (np.eye(2) + y) / 2
            omega = (np.kron(p, rho_n) + np.kron(np.eye(2) - p, rho_n.conj())) / 2
            ext_signs = np.ones((5, 5), dtype=int)
            ext_signs[1:, 1:] = signs_n
            encoded, xext = deficit(omega, [0.0] + fields_n, ext_signs, s, cap)
            predicted = n * base + s * s / (8 * (s - 1)) * (1 - f ** n)
            max_errors['tensor_flag'] = max(max_errors['tensor_flag'], abs(encoded - predicted))
            max_errors['real_output'] = max(max_errors['real_output'], float(np.max(abs(xext.imag))), float(np.max(abs(omega.imag))))
            assert np.linalg.eigvalsh(omega).min() > 0
            assert np.linalg.eigvalsh(xext).min() > 0
            assert abs(np.trace(omega) - 1) < 1e-13
            cases.append({'sign': sign, 'fields': fields, 'cap': cap, 's': s, 'N': n, 'overlap': f})
            # Check the ORIGINAL clock against direct differentiation at fixed X.
            jumps, d = system(fields, signs)
            h = 2e-5
            def bfun(q):
                return q - 1 if cap == 0 else math.sinh((1 - 1 / q) * cap / 2) / math.sinh(cap / (2 * q))
            op = np.column_stack([generator(np.eye(16)[:, i].reshape(4, 4), jumps, fields).reshape(16) for i in range(16)])
            def lognorm(eta):
                q = s + eta
                tau = 0.5 * math.log(bfun(q) / bfun(s))
                flowed = (expm(-tau * op) @ x.reshape(16)).reshape(4, 4)
                gd = np.diag(d).real ** (1 / (2 * q))
                mass = np.linalg.eigvalsh(flowed * np.outer(gd, gd))
                return math.log(np.sum(mass ** q)) / q
            derivative = (lognorm(h) - lognorm(-h)) / (2 * h)
            expected = -base / (s * s * alpha(s, cap))
            max_errors['norm_clock'] = max(max_errors['norm_clock'], abs(derivative - expected))

# A singular orthogonal conjugate pair checks the limiting constants exactly:
# |+y><+y| and |-y><-y| have zero overlap and one-flag tax K/8.
y = np.array([[0, -1j], [1j, 0]])
pure = (np.eye(2) + y) / 2
singular_cases = []
for s in [math.sqrt(2), 2.0, 3.5]:
    for n in [1, 2, 3]:
        rho_n = kron_all([pure] * n)
        p = pure
        omega = (np.kron(p, rho_n) + np.kron(np.eye(2) - p, rho_n.conj())) / 2
        base, _ = deficit(pure, [0.3], np.ones((1, 1)), s, 0.8)
        ext, _ = deficit(omega, [0.0] + [0.3] * n, np.ones((n + 1, n + 1)), s, 0.8)
        residual = abs(ext - n * base - s * s / (8 * (s - 1)))
        # Fractional powers of numerical zero can magnify roundoff here.
        assert residual < 2e-6
        singular_cases.append({'s': s, 'N': n, 'error': residual})

assert all(v < 2e-7 for v in max_errors.values()), max_errors
result = {'status': 'PASS', 'kind': 'independent numerical diagnostics, not continuum proof or official acceptance', 'faithful_cases': len(cases), 'max_absolute_errors': max_errors, 'cases': cases, 'singular_boundary_cases': singular_cases}
print(json.dumps(result, indent=2))
