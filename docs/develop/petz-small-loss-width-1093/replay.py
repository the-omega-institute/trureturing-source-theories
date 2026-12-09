#!/usr/bin/env python3
"""Direct matrix replay for the weak-noise geometric phase law."""
import json

from mpmath import mp

mp.dps = 105


def tensor(left, right):
    out = mp.matrix(left.rows * right.rows)
    for i in range(left.rows):
        for j in range(left.cols):
            for u in range(right.rows):
                for v in range(right.cols):
                    out[i * right.rows + u, j * right.cols + v] = left[i, j] * right[u, v]
    return out


def matrix_log(matrix):
    values, vectors = mp.eighe(matrix)
    assert min(values) > 0
    return vectors * mp.diag([mp.log(x) for x in values]) * vectors.H


def real_trace(matrix):
    return mp.re(sum(matrix[i, i] for i in range(matrix.rows)))


def replay(n):
    dimension = 3
    b = mp.mpf(3) / 5
    theta = mp.mpf(4)**(-n)
    normalizer = sum(mp.mpf(4)**(-j) for j in range(1, n + 1))
    omega = mp.zeros(dimension)
    reference = mp.zeros(2 * dimension)
    mu = mp.mpf(0)
    singleton_centres = []
    recorded_mass = pooled_mean = mp.mpf(0)
    for j in range(1, n + 1):
        for sign in (-1, 1):
            x = sign * 2**j
            weight = mp.mpf(4)**(-j) / (2 * normalizer)
            z = mp.expj(theta * x)
            mu += weight * mp.re(z)
            if len(singleton_centres) < dimension - 1:
                singleton_centres.append((weight, z))
                recorded_mass += weight
            else:
                pooled_mean += weight * z
            # A nearly singular ensemble of noncommuting pure programs.
            eta = mp.mpf("1e-9")
            phase = mp.expj(x / mp.mpf(7))
            program = mp.matrix([1, eta * phase, eta**2 * phase**2])
            program /= mp.norm(program)
            density = program * program.H
            conditional = mp.matrix([[1, b * mp.conj(z)], [b * z, 1]]) / 2
            omega += weight * density
            reference += weight * tensor(conditional, density)
    q = mp.matrix([[1, b * mu], [b * mu, 1]]) / 2
    source = tensor(mp.eye(2) / 2, omega)
    base = tensor(q, omega)
    original_loss = mp.log1p(b**2 * (1 - mu**2) / (1 - b**2)) / 2
    quantum_loss = real_trace(source * (matrix_log(base) - matrix_log(reference)))
    first_order = real_trace(source * (base**-1) * (reference - base))
    assert abs(first_order) < mp.mpf("1e-45")
    assert 0 < quantum_loss <= original_loss
    pooled_mass = 1 - recorded_mass
    classical_loss = (
        sum(-weight * mp.log(1 - b**2 * abs(z)**2) / 2 for weight, z in singleton_centres)
        - pooled_mass * mp.log(1 - b**2 * abs(pooled_mean / pooled_mass)**2) / 2
        + mp.log(1 - b**2 * mu**2) / 2
    )
    assert classical_loss / original_loss >= (1 - b**2) * (dimension - 1) / (8 * n)
    return {
        "scales": n,
        "original_loss": mp.nstr(original_loss, 18),
        "quantum_fraction": mp.nstr(quantum_loss / original_loss, 18),
        "record_fraction": mp.nstr(classical_loss / original_loss, 18),
        "program_spectral_floor": mp.nstr(min(mp.eighe(omega)[0]), 18),
    }


if __name__ == "__main__":
    print(json.dumps([replay(n) for n in (4, 9, 18)], indent=2))
