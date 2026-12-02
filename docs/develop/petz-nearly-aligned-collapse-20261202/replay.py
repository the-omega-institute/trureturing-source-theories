"""Numerical cross-check of the analytic proof. Run with Python and mpmath 1.3."""
import mpmath as mp


def tensor(left, right):
    rows, cols = right.rows, right.cols
    return mp.matrix([
        [left[i // rows, j // cols] * right[i % rows, j % cols]
         for j in range(left.cols * cols)]
        for i in range(left.rows * rows)
    ])


def partial_trace(matrix):
    return mp.matrix([
        [sum(matrix[2*i+k, 2*j+k] for k in range(2)) for j in range(2)]
        for i in range(2)
    ])


def spectral(values, vectors, function):
    return vectors * mp.diag([function(x) for x in values]) * vectors.H


def trace(matrix):
    return sum(matrix[i, i] for i in range(matrix.rows))


def norm_one(matrix):
    return sum(abs(x) for x in mp.eighe(matrix, eigvals_only=True))


def k(gap):
    return gap / (2 * mp.sinh(gap/2)) if gap else mp.mpf(1)


def divided_kernel(a, b):
    def f(x):
        return x * mp.log(x) / (x-1) if x != 1 else mp.mpf(1)

    if a == b:
        divided = (a-1-mp.log(a))/(a-1)**2 if a != 1 else mp.mpf("0.5")
    else:
        divided = (f(a)-f(b))/(a-b)
    return (1+mp.sqrt(a))*(1+mp.sqrt(b))*divided


def audit(a, b, label):
    pmat, qmat = partial_trace(a), partial_trace(b)
    av, au = mp.eighe(a)
    bv, bu = mp.eighe(b)
    pv, pu = mp.eighe(pmat)
    qv, qu = mp.eighe(qmat)
    assert min(av) > 0 and min(bv) > 0 and min(pv) > 0 and min(qv) > 0
    x = spectral(av, au, mp.sqrt)
    y = spectral(bv, bu, mp.sqrt)
    delta = mp.re(
        trace(a * (spectral(av, au, mp.log) - spectral(bv, bu, mp.log)))
        - trace(pmat * (spectral(pv, pu, mp.log) - spectral(qv, qu, mp.log)))
    )
    assert delta > 0
    dim_env = mp.eye(2)
    overlap = abs((pu.H * qu)[1, 0])
    p, q = pv[0], qv[0]
    alpha = mp.re((qu.H * pmat * qu)[0, 0])
    likelihoods, cells = [], []
    for i in range(2):
        ji = tensor(pu[:, i] * pu[:, i].H, dim_env)
        for j in range(2):
            fj = tensor(qu[:, j] * qu[:, j].H, dim_env)
            h = pv[i] / qv[j]
            likelihoods.append(h)
            cells.append(x*ji*fj - mp.sqrt(h)*ji*fj*y)

    energy = mp.re(sum(
        k(mp.log(h/other_h)) * trace(cell.H * other_cell)
        for h, cell in zip(likelihoods, cells)
        for other_h, other_cell in zip(likelihoods, cells)
    ))
    assert 0 <= energy <= delta
    mixed = [au.H * cell * bu for cell in cells]
    spectral_loss = mp.mpf(0)
    for i in range(4):
        for j in range(4):
            ratios = [h*bv[j]/av[i] for h in likelihoods]
            spectral_loss += mp.re(sum(
                mp.conj(mixed[c][i, j]) * mixed[d][i, j]
                * divided_kernel(ratios[c], ratios[d])
                for c in range(4) for d in range(4)
            ))
    assert abs(spectral_loss - delta) < mp.mpf("1e-30") * delta

    def rotated(s):
        root = spectral(bv, bu, lambda v: v**(mp.mpf("0.5")+1j*s))
        retained = spectral(qv, qu, lambda v: v**(-mp.mpf("0.5")-1j*s))
        amplitude = root * tensor(retained, dim_env)
        return amplitude * tensor(pmat, dim_env) * amplitude.H

    returned = rotated(0)
    e = norm_one(a-returned)
    h0, h1 = pv[1]/qv[1], pv[0]/qv[0]
    diagonal_root = qu * mp.diag([mp.sqrt(h1), mp.sqrt(h0)]) * qu.H
    d0 = mp.norm(x-tensor(diagonal_root, dim_env)*y)
    assert d0 <= 2*mp.sqrt(energy) + mp.sqrt(2)*(mp.sqrt(1-p)-mp.sqrt(p))*overlap
    assert d0 <= mp.sqrt(2/(1+k(mp.log(h1/h0))))*(mp.sqrt(energy)+4*overlap)
    angle_term = 4*(1-2*p)*overlap
    commutator_term = 16*(mp.sqrt(p)+mp.sqrt(h0*q))*d0
    for s in (mp.mpf("-1.5"), mp.mpf("0.25"), mp.mpf("2")):
        assert norm_one(rotated(s)-returned) <= angle_term + (1+abs(s))*commutator_term
    assert e <= mp.sqrt(2*delta) + angle_term + (1+mp.log(2)/mp.pi)*commutator_term

    print(label, "S =", mp.nstr(e*e/delta, 9), "alpha/Delta =", mp.nstr(alpha/delta, 9),
          "sin(theta)/sqrt(Delta) =", mp.nstr(overlap/mp.sqrt(delta), 8))


def witness(t, p):
    flip = mp.matrix([[0, 1], [1, 0]])
    phase = mp.matrix([[0, -1j], [1j, 0]])
    z = mp.diag([1, -1])
    q = mp.exp(-1/t**2)
    sine = t/mp.sqrt(mp.log(1/t))
    cosine = mp.sqrt(1-sine**2)
    rotation = mp.matrix([[cosine, -sine], [sine, cosine]])
    pmat = rotation * mp.diag([1-p, p]) * rotation.T
    qmat = mp.diag([1-q, q])
    tau = mp.eye(2)/2 + t**3*z
    a = tensor(pmat, tau+t*flip) + t**8*tensor(phase, z)
    b = tensor(qmat, tau) + q*t**8*tensor(flip, flip)
    return a, b


def binomial_risk(t, n):
    threshold = -n*mp.log1p(-2*t)/(mp.log1p(2*t)-mp.log1p(-2*t))
    cut = int(mp.floor(threshold))
    return (mp.betainc(n-cut, cut+1, 0, mp.mpf("0.5")-t, regularized=True)
            + mp.betainc(cut+1, n-cut, 0, mp.mpf("0.5"), regularized=True))/2


if __name__ == "__main__":
    mp.mp.dps = 140
    a_factor = mp.matrix([[2, 0, 0, 0], [1j, 1, 0, 0], [1, 1j, 2, 0], [0, 1, 1j, 1]])
    b_factor = mp.matrix([[1, 0, 0, 0], [1, 3, 0, 0], [1j, 1, 1, 0], [1, 2j, 1, 2]])
    a = a_factor*a_factor.H
    b = b_factor*b_factor.H
    audit(a/trace(a), b/trace(b), "generic complex pair")
    for denominator in (5, 8, 12):
        t = mp.mpf(1)/denominator
        audit(*witness(t, 10*t*t), f"t=1/{denominator}, population limit 5")
        audit(*witness(t, t), f"t=1/{denominator}, diverging population")
    for denominator in (10, 20, 40):
        t = mp.mpf(1)/denominator
        print(f"lambda=2, N={denominator**2}, binomial risk",
              mp.nstr(binomial_risk(t, denominator**2), 9))
    print("lambda=2 Gaussian limit", mp.nstr(mp.erfc(1/mp.sqrt(2))/2, 9))
