"""Independent 80-digit literal-matrix cross-check; numerical, not interval proof."""
import json
from pathlib import Path
import mpmath as mp

mp.mp.dps = 80
q = lambda a, b=1: mp.mpf(a) / b
I = mp.eye(2)
e = mp.matrix([[0, 1], [0, 0]])
Z = mp.diag([1, -1])
P0, P1 = mp.diag([1, 0]), mp.diag([0, 1])
PX = (I + e + e.H) / 2


def kron(A, B):
    return mp.matrix([[A[i // B.rows, j // B.cols] * B[i % B.rows, j % B.cols]
                       for j in range(A.cols * B.cols)] for i in range(A.rows * B.rows)])


def tr(A):
    return sum(A[i, i] for i in range(A.rows))


def spectrum(A):
    return mp.eighe(A)


def power(A, exponent):
    values, vectors = spectrum(A)
    return vectors * mp.diag([x ** exponent for x in values]) * vectors.H


def entropy(A):
    values, _ = spectrum(A)
    return -sum(x * mp.log(x) for x in values if x > 0)


def partial_C(A):
    return mp.matrix([[sum(A[2*i+k, 2*j+k] for k in range(2))
                       for j in range(2)] for i in range(2)])


def partial_W(A):
    return mp.matrix([[sum(A[2*k+i, 2*k+j] for k in range(2))
                       for j in range(2)] for i in range(2)])


def energy(A, J, odds):
    A1, A2 = power(A, q(1, 3)), power(A, q(2, 3))
    return mp.re(q(9, 4*(1+odds**3)) *
                 (tr(A*(odds**3*J*J.H+J.H*J))
                  - odds**2*tr(A2*J*A1*J.H)
                  - odds*tr(A1*J*A2*J.H)))


def information(A, M):
    tau = partial_C(A)
    out = entropy(tau)
    for effect in [M, I-M]:
        B = partial_C(kron(I, effect)*A)
        p = mp.re(tr(B))
        if p > 0:
            out -= p*entropy(B/p)
    return out


def fmt(x):
    return mp.nstr(x, 45)


def check():
    s, w, c = q(23, 100000), q(1, 9), q(3, 2000)
    tau0 = mp.matrix([[s, 8*c], [8*c, 1-s]])
    tau1 = mp.matrix([[s, -c], [-c, 1-s]])
    rho = w*kron(P0, tau0)+(1-w)*kron(P1, tau1)
    dw, dc = mp.diag([w, 1-w]), mp.diag([q(1, 4097), q(4096, 4097)])
    D = kron(dw, dc)
    Jw, Jc = kron(e, I), kron(Z, e)
    alpha, theta = q(255, 1456)/mp.log(2), q(71, 156)
    roots, _ = spectrum(rho)
    records = []
    for eta in [mp.mpf(0), q(1, 1000)]:
        R = mp.matrix([[mp.cos(eta), 1j*mp.sin(eta)],
                       [1j*mp.sin(eta), mp.cos(eta)]])
        U = kron(I, P0)+kron(R, P1)
        state = U*rho*U.H
        sigma, tau = partial_W(state), partial_C(state)
        Ew, Ec = energy(state, Jw, 2), energy(state, Jc, 16)
        Emarg = energy(sigma, e, 16)
        Dc = -entropy(sigma)-mp.re(tr(sigma*mp.diag([mp.log(dc[i, i]) for i in range(2)])))
        Dactual = -entropy(state)-mp.re(tr(state*mp.diag([mp.log(D[i, i]) for i in range(4)])))
        delta = Ew+Ec-alpha*Dactual
        delta_c = Emarg-alpha*Dc
        mutual = entropy(tau)+entropy(sigma)-entropy(state)
        Ieig, IX = information(state, P0), information(state, PX)
        old = delta_c+theta*Ew-alpha*(mutual-Ieig)
        new = delta_c+theta*Ew-alpha*(mutual-IX)
        values, _ = spectrum(state)
        spectrum_error = max(abs(values[i]-roots[i]) for i in range(4))
        marginal_error = mp.norm(sigma-mp.diag([s, 1-s]))
        low = mp.matrix([[state[2*i, 2*j] for j in range(2)] for i in range(2)])
        high = mp.matrix([[state[2*i+1, 2*j+1] for j in range(2)] for i in range(2)])
        cross = mp.matrix([[state[2*i, 2*j+1] for j in range(2)] for i in range(2)])
        commutator = mp.norm(low*high-high*low)
        assert min(values) > 0
        assert spectrum_error < mp.mpf('1e-70') and marginal_error < mp.mpf('1e-70')
        assert abs(tr(cross)) < mp.mpf('1e-70')
        assert old < 0 < new <= delta
        if eta:
            assert commutator > 0 and mp.norm(cross) > 0
        if not eta:
            assert abs(Ieig) < mp.mpf('1e-70')
            assert IX >= 16*c*c
            assert q(-2, 10**6) < old < q(-1, 10**6)
            assert old+alpha*16*c*c > q(7, 10**6)
        records.append({k: fmt(v) for k, v in dict(
            eta=eta, warm_energy=Ew, actual_signed_cold_energy=Ec,
            marginal_cold_energy=Emarg, cold_delta=delta_c,
            actual_relative_entropy=Dactual, actual_signed_deficit=delta,
            I_eigenbasis=Ieig, I_X=IX, eigenbasis_certificate=old,
            exact_X_information_certificate=new,
            spectrum_error=spectrum_error, marginal_error=marginal_error,
            warm_block_commutator_norm=commutator,
            cold_cross_block_norm=mp.norm(cross)).items()})
    return {'method': 'independent literal 4x4 eigendecomposition, 80 decimal digits',
            'rigorous_interval_proof': False, 'mpmath_version': mp.__version__,
            'assertions_passed': True, 'records': records}


if __name__ == '__main__':
    result = check()
    Path('independent-check.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
