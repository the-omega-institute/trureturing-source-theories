"""Finite-matrix checks of the slope calculation and the first-pole response.

The asymptotic proof is in proof.txt. The long finite chain in the second
check serves as a numerical approximation to the half-line only.
"""
import mpmath as mp

mp.mp.dps = 100


def jacobi(size, t, s):
    matrix = mp.zeros(size)
    for site in range(size - 1):
        hopping = s if site == 3 else t
        matrix[site, site + 1] = matrix[site + 1, site] = hopping
    return matrix


def logistic(value):
    return 1 / (1 + mp.exp(value))


def spectral_function(matrix, function):
    values, basis = mp.eigsy(matrix)
    return basis * mp.diag([function(value) for value in values]) * basis.T


def covariance(hamiltonian):
    return spectral_function(hamiltonian, logistic)


def reference(hamiltonian):
    density = covariance(hamiltonian)
    factor = spectral_function(hamiltonian, lambda x: 1 / (2 * mp.cosh(x / 2)))
    retained = density[1:, 1:]
    inverse = spectral_function(retained, lambda x: 1 / mp.sqrt(x * (1 - x)))
    transfer = mp.zeros(hamiltonian.rows)
    transfer[:, 1:] = factor[:, 1:] * inverse
    return density, transfer


def orbital_entry(matrix):
    return (matrix[0, 0] - matrix[1, 1]) / 2


def pole_entry(vector):
    return mp.re(mp.j * (vector[0] ** 2 - vector[1] ** 2))


def onsite_slope(t):
    hamiltonian = jacobi(4, t, 0)
    _, transfer = reference(hamiltonian)
    values, basis = mp.eigsy(hamiltonian)
    occupations = [logistic(value) for value in values]
    divided_difference = mp.matrix(4)
    for i in range(4):
        for j in range(4):
            if i == j:
                divided_difference[i, j] = -occupations[i] * (1 - occupations[i])
            else:
                divided_difference[i, j] = (occupations[i] - occupations[j]) / (values[i] - values[j])
    derivative = mp.matrix(4)
    for col in range(4):
        w = mp.zeros(4)
        w[col, col] = 1
        direction = basis.T * w * basis
        variation = basis * mp.matrix([[divided_difference[i, j] * direction[i, j]
                                        for j in range(4)] for i in range(4)]) * basis.T
        recovered = transfer * variation * transfer.T
        derivative[:, col] = mp.matrix([variation[0, 0], variation[1, 1],
                                        recovered[0, 0], recovered[1, 1]])
    onsite = mp.lu_solve(derivative, mp.matrix([0, 0, 1, 1]))
    green = (mp.j * mp.pi * mp.eye(4) - hamiltonian) ** -1
    u = green[:, 3]
    direct_variation = green * mp.diag(list(onsite)) * u
    recovered_variation = transfer * direct_variation
    gibbs_slope = mp.re(2 * mp.j * (u[0] * direct_variation[0] - u[1] * direct_variation[1]))
    petz_slope = mp.re(2 * mp.j * (u[0] * recovered_variation[0] - u[1] * recovered_variation[1]))
    scaled_ratio = (petz_slope / gibbs_slope - 1) / t**2
    assert petz_slope < gibbs_slope < 0
    return onsite[3] * t**6, gibbs_slope * t**2, scaled_ratio


def finite_observations(size, t, s, perturbation):
    hamiltonian = jacobi(size, t, s)
    density, transfer = reference(hamiltonian)
    input_hamiltonian = hamiltonian.copy()
    input_hamiltonian[:4, :4] += perturbation
    input_density = covariance(input_hamiltonian)
    recovered = density + transfer * (input_density - density) * transfer.T
    return hamiltonian, transfer, orbital_entry(input_density), orbital_entry(recovered)


def pole_check():
    # A nonzero collar perturbation at fixed connected hopping. Checking
    # the difference formula does not require diagonal uncut targets.
    t, s = mp.mpf('0.15'), mp.mpf('0.05')
    perturbation = mp.diag([0, 0, 0, mp.mpf('0.01')])
    large = 32
    hamiltonian, transfer, base_gibbs, base_petz = finite_observations(large, t, s, perturbation)
    y = 2 * t / (mp.sqrt(mp.pi**2 + 4 * t**2) + mp.pi)
    c = s**2 * y / t * (1 + y**2)
    full_green = (mp.j * mp.pi * mp.eye(large) - hamiltonian) ** -1
    prefix = full_green[:4, :4]
    local_transfer = (transfer * full_green)[:2, :4]
    u = prefix[:, 3]
    middle = perturbation * (mp.eye(4) - prefix * perturbation) ** -1
    p = c * pole_entry(u + prefix * middle * u)
    q = c * pole_entry(u[:2, :] + local_transfer * middle * u)
    print('Predicted Gibbs and Petz coefficients:', mp.nstr(p, 12), mp.nstr(q, 12))
    for size in (8, 9, 12, 13, 16, 20, 24):
        _, _, gibbs, petz = finite_observations(size, t, s, perturbation)
        signed_scale = (-1)**(size - 4) * y**(2 * (size - 4))
        ratios = ((gibbs - base_gibbs) / signed_scale / p,
                  (petz - base_petz) / signed_scale / q)
        print('N =', size, 'observed/predicted:', *(mp.nstr(ratio, 12) for ratio in ratios))
        assert abs(ratios[0] - 1) < mp.mpf('1e-3')
        assert abs(ratios[1] - 1) < mp.mpf('0.5')


if __name__ == '__main__':
    exact_ratio = 5 * mp.pi**2 / 384 - 1 / mp.pi**2
    print('Predicted scaled excess:', mp.nstr(exact_ratio, 15))
    for coupling in ('0.05', '0.02', '0.01', '0.005'):
        t = mp.mpf(coupling)
        w4, gibbs, ratio = onsite_slope(t)
        print('t =', coupling, 't^6 w4, t^2 F_G, scaled excess:',
              *(mp.nstr(value, 15) for value in (w4, gibbs, ratio)))
        assert abs(w4 / (-mp.mpf(9216) / 5) - 1) < mp.mpf('0.01')
        assert abs(gibbs / (-mp.mpf(18432) / (5 * mp.pi**7)) - 1) < mp.mpf('0.01')
        assert abs(ratio - exact_ratio) < mp.mpf('0.001')
    pole_check()
