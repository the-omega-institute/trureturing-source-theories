"""Check the finite Petz identities and the tail asymptotics in proof.txt.

Run with python3 replay.py (NumPy is needed for the finite matrix check).
The infinite-dimensional claims use the proof in proof.txt.
"""

from math import exp, fsum, isqrt, log, log1p, sqrt

import numpy as np


LOG2 = log(2)
C = 5 / 24
BELL_LOSS = 3 * log(13) / 8


def log_probabilities(k, spectrum):
    constant_reference = spectrum == "constant" or (
        spectrum == "mixed" and k.bit_length() % 2 == 1
    )
    log_source_rare = -LOG2 - C * k
    log_reference_rare = log(3 / 5) if constant_reference else -(k + 0.5) * LOG2
    source = log_source_rare, log1p(-exp(log_source_rare))
    reference = log_reference_rare, log1p(-exp(log_reference_rare))
    return source, reference


def classical_divergence(log_source, log_reference):
    return fsum(exp(a) * (a - b) for a, b in zip(log_source, log_reference))


def tail_penalties(k, half_lag, spectrum):
    source_pairs, reference_pairs = [], []
    source_sites, reference_sites = [], []
    forward_internal, reverse_internal = [], []
    reverse_asymptotic = []
    for offset in range(1, half_lag + 1):
        j = k + offset
        a = log(k + 1) - log(j) - log(j + 1)
        b = -offset * LOG2
        source, reference = log_probabilities(j, spectrum)
        source_pairs.append(a)
        reference_pairs.append(b)
        source_sites.extend(a + value for value in source)
        reference_sites.extend(b + value for value in reference)
        forward_internal.append(exp(a) * classical_divergence(source, reference))
        reverse_internal.append(exp(b) * classical_divergence(reference, source))
        reverse_asymptotic.append(exp(b + reference[0]) * C / 2)

    source_tail = -log1p(half_lag / (k + 1))
    reference_tail = -half_lag * LOG2
    source_pairs.append(source_tail)
    reference_pairs.append(reference_tail)
    source_sites.append(source_tail)
    reference_sites.append(reference_tail)

    forward = classical_divergence(source_sites, reference_sites) / (k + 1)
    reverse = classical_divergence(reference_sites, source_sites) / (k + 1)
    expected_forward = (
        classical_divergence(source_pairs, reference_pairs) + fsum(forward_internal)
    ) / (k + 1)
    expected_reverse = (
        classical_divergence(reference_pairs, source_pairs) + fsum(reverse_internal)
    ) / (k + 1)
    assert abs(forward - expected_forward) < 2e-12
    assert abs(reverse - expected_reverse) < 2e-12
    return forward, reverse, fsum(reverse_asymptotic)


def bell_density(phase):
    vector = np.array([1, 0, 0, phase], dtype=complex) / sqrt(2)
    return np.eye(4) / 16 + (3 / 4) * np.outer(vector, vector.conj())


def spectral_function(matrix, function):
    values, vectors = np.linalg.eigh(matrix)
    assert np.min(values) > 0
    return (vectors * function(values)) @ vectors.conj().T


def matrix_divergence(source, reference):
    return fsum(
        float(np.trace(p @ (spectral_function(p, np.log) - spectral_function(q, np.log))).real)
        for p, q in zip(source, reference)
    )


def inclusion_predual(blocks, m):
    # The head uses H_m, lag bit, a, b in that order. Each scalar tail
    # cell has only a and b, and all cells map to the same retained tail.
    head = np.einsum("hzabizcb->haic", blocks[0].reshape(m, 2, 2, 2, m, 2, 2, 2))
    tail = sum(np.einsum("abcb->ac", block.reshape(2, 2, 2, 2)) for block in blocks[1:])
    return head.reshape(2 * m, 2 * m), tail


def finite_matrix_check(k, half_lag, spectrum):
    m = 2 * k
    j = k + half_lag
    p, q = [], []
    for pair in range(1, j + 1):
        source, reference = log_probabilities(pair, spectrum)
        p.extend(exp(value) / (pair * (pair + 1)) for value in source)
        q.extend(exp(value) * 2.0 ** (-pair) for value in reference)
    u = np.sqrt(p[:m])
    p_head = (np.diag(p[:m]) + np.outer(u, u)) / 2
    q_head = np.diag(q[:m])
    p_tail = p[m:] + [1 / (j + 1), 1 / (k + 1)]
    q_tail = q[m:] + [2.0 ** (-j), 2.0 ** (-k)]
    bell_p, bell_q = bell_density(1j), bell_density(1)
    for density in (bell_p, bell_q):
        transposed = density.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
        assert abs(np.linalg.eigvalsh(transposed)[0] + 5 / 16) < 2e-14

    p_blocks = [np.kron(np.kron(p_head, np.eye(2) / 2), bell_p)]
    q_blocks = [np.kron(np.kron(q_head, np.eye(2) / 2), bell_q)]
    p_blocks.extend(mass * bell_p / 2 for mass in p_tail)
    q_blocks.extend(mass * bell_q / 2 for mass in q_tail)
    p_out = inclusion_predual(p_blocks, m)
    q_out = inclusion_predual(q_blocks, m)
    for blocks in (p_blocks, q_blocks, p_out, q_out):
        assert abs(sum(np.trace(x) for x in blocks) - 1) < 2e-14

    # Ordinary Petz predual from the original block densities.
    relative = []
    for p_block, q_block in zip(p_out, q_out):
        inverse_sqrt = spectral_function(q_block, lambda values: 1 / np.sqrt(values))
        relative.append(inverse_sqrt @ p_block @ inverse_sqrt)
    relative_head, relative_tail = relative
    embedded_head = np.einsum(
        "haic,zy,bd->hzabiycd",
        relative_head.reshape(m, 2, m, 2),
        np.eye(2),
        np.eye(2),
    ).reshape(8 * m, 8 * m)
    embedded_tail = np.kron(relative_tail, np.eye(2))
    embedded = [embedded_head] + [embedded_tail] * (len(q_blocks) - 1)
    returned = []
    for sigma, relative in zip(q_blocks, embedded):
        root = spectral_function(sigma, np.sqrt)
        returned.append(root @ relative @ root)
    expected_head = np.kron(np.kron(p_head, np.eye(2) / 2), bell_q)
    assert np.linalg.norm(returned[0] - expected_head) < 2e-13
    for block, mass in zip(returned[1:], q_tail):
        expected = mass * (2 ** k) / (2 * (k + 1)) * bell_q
        assert np.linalg.norm(block - expected) < 2e-13

    forward, reverse, _ = tail_penalties(k, half_lag, spectrum)
    loss = matrix_divergence(p_blocks, q_blocks) - matrix_divergence(p_out, q_out)
    assert abs(loss - (BELL_LOSS + forward / 2)) < 2e-11
    assert abs(matrix_divergence(p_blocks, returned) - loss) < 2e-11
    assert abs(matrix_divergence(returned, p_blocks) - (BELL_LOSS + reverse / 2)) < 2e-11


def main():
    matrix_count = 0
    for spectrum in ("constant", "geometric", "mixed"):
        for k in (1, 2, 3, 6):
            for half_lag in (0, 1, 2, 4):
                finite_matrix_check(k, half_lag, spectrum)
                matrix_count += 1
    print(f"{matrix_count} finite matrix Petz and two-orientation identity checks passed")

    k = 10_000
    for spectrum in ("constant", "geometric"):
        for half_lag in (0, 1, isqrt(k), k, 3 * k):
            forward, reverse, reverse_asymptotic = tail_penalties(k, half_lag, spectrum)
            expected_forward = LOG2 * log1p(half_lag / k)
            expected_reverse = (1 - 2.0 ** (-half_lag)) / 16 if spectrum == "constant" else 0
            assert abs(reverse_asymptotic - expected_reverse) < 2e-12
            assert abs(forward - expected_forward) < 0.002
            assert abs(reverse / 2 - reverse_asymptotic) < 0.002
            print(f"{spectrum:9} K={k:5} h={half_lag:5}  F/2={forward/2:.8f}  G/2={reverse/2:.8f}")

    for exponent in (14, 15):
        k = 2 ** exponent
        half_lag = isqrt(k)
        forward, reverse, reverse_asymptotic = tail_penalties(k, half_lag, "mixed")
        expected_reverse = 1 / 16 if exponent % 2 == 0 else 0
        assert forward / 2 < 0.005
        assert abs(reverse_asymptotic - expected_reverse) < 2e-12
        assert abs(reverse / 2 - expected_reverse) < 0.001
        print(f"mixed     K={k:5} h={half_lag:5}  F/2={forward/2:.8f}  G/2={reverse/2:.8f}")


if __name__ == "__main__":
    main()
