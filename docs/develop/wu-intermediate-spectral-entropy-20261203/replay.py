"""Exact arithmetic for proof.txt; no search, builds, or third-party packages.

Reuse the Gaussian-rational and outward-interval arithmetic in the explicitly
requested sibling proof's replay. run_path does not execute its main().
The universal entropy argument is proved in proof.txt, not tested by sampling.
"""
from fractions import Fraction as Q
from pathlib import Path
import runpy

helper = Path(__file__).resolve().parent.parent / 'wu-warm-energy-20261203/replay.py'
d = runpy.run_path(str(helper))
for name in ('B', 'C', 'LOG2', 'sqrt', 'cbrt', 'log', 'xlog', 'eye', 'mm',
             'adj', 'spectral', 'rotation', 'exact_identity', 'display',
             'commutator_nonzero'):
    globals()[name] = d[name]


def main():
    # Uniform theorem: all comparisons here are rational, including log cancellation.
    f0 = Q(4106571979, 3687300000000)
    theta = Q(71, 156)
    alpha_c = Q(255, 1456) * Q(65, 63) * 12
    assert alpha_c == Q(425, 196)
    loss = alpha_c / 2 - theta
    assert loss == Q(9617, 15288)
    floor = f0 - loss / 750
    assert floor == Q(645843900623, 2348810100000000)
    assert floor - Q(1, 4000) == Q(58641375623, 2348810100000000) > 0
    floor600 = f0-loss/600
    assert floor600 == Q(51111096041, 782936700000000)
    assert floor600-Q(1, 16000) == Q(2177552291, 782936700000000) > 0
    assert Q(1, 750) > Q(1, 1150)

    # One complex faithful fixture, with rational embedded cube roots.
    o = [[C(Q(35, 37)), C(Q(-12, 37))],
         [C(Q(12, 37)), C(Q(35, 37))]]
    u0 = [[o[i % 2][j % 2] if i//2 == j//2 else C()
           for j in range(4)] for i in range(4)]
    frame = mm(mm(rotation(0, 2, C(1)), rotation(0, 3, C(0, 1))), u0)
    assert exact_identity(mm(adj(frame), frame))
    roots = [Q(53, 800), Q(53, 100), Q(1, 8), Q(1)]
    mass = sum(x**3 for x in roots)
    ev = [x**3/mass for x in roots]
    assert max(ev)/min(ev) == Q(512000000, 148877) < 4096
    rho = spectral(frame, ev)
    sigma = [[rho[i][j]+rho[i+2][j+2] for j in range(2)] for i in range(2)]
    q = sigma[0][0].r
    w = rho[0][0].r + rho[1][1].r
    s = (1-sqrt((2*q-1)**2+4*sigma[0][1].norm2()))/2
    assert Q(1, 10) < q < Q(11, 100)
    assert Q(1067, 10000) < q < Q(1068, 10000)
    assert Q(1, 600) < s.lo < s.hi < Q(1, 500)
    assert Q(195, 100000) < s.lo < s.hi < Q(196, 100000)
    assert Q(1, 14) < w < Q(4, 25)
    assert Q(1295, 10000) < w < Q(1296, 10000)
    assert s.lo > max(Q(1, 32768), (3*q/4)**3)
    assert s.hi < Q(23, 1000)
    assert 1-max(ev) > Q(1, 10**6)
    assert (rho[0][1]*rho[1][2]*rho[2][0]).i > 0
    assert commutator_nonzero(rho)
    fs = eye(4)
    fs[1][1] = fs[2][2] = C()
    fs[1][2] = fs[2][1] = C(1)
    fs[3][3] = C(-1)
    assert commutator_nonzero(mm(mm(fs, rho), fs))

    jr = [[C(int((i, j) in ((0, 2), (1, 3)))) for j in range(4)] for i in range(4)]
    jc = [[C(int((i, j) == (0, 1))-int((i, j) == (2, 3)))
           for j in range(4)] for i in range(4)]
    def energy(t, jump):
        transformed = mm(mm(adj(frame), jump), frame)
        return Q(9, 4*(1+t**3))/mass * sum(
            (t*roots[i]-roots[j])**2*(t*roots[i]+roots[j])*transformed[i][j].norm2()
            for i in range(4) for j in range(4))
    er, ec = energy(2, jr), energy(16, jc)
    assert Q(1, 750) < er < Q(1, 600)
    assert Q(161, 100000) < er < Q(162, 100000)
    alpha = Q(255, 1456)/LOG2
    dg = [Q(k, 9*4097) for k in (1, 4096, 8, 32768)]
    rel = sum((xlog(p) for p in ev), B(0))-sum(
        (rho[i][i].r*log(dg[i]) for i in range(4)), B(0))
    deficit = er+ec-alpha*rel
    assert deficit.lo > floor600
    assert Q(407, 100000) < deficit.lo < deficit.hi < Q(408, 100000)

    # Upper surrogate for the FULL older measured bound, including warm terms.
    vr = spectral(frame, [sqrt(p) for p in ev])
    vc = sum((vr[i][j].norm2() for i in (0, 2) for j in (1, 3)), B(0))
    b = 1-q
    mutual = xlog(q-vc)+2*xlog(vc)+xlog(b-vc)-2*xlog(q)-2*xlog(b)
    b42 = Q(9, 4*4097)*(4096*q+b
        -256*cbrt(q*(q-vc)*(b-vc))-16*cbrt(b*(q-vc)*(b-vc)))
    b42 = b42-alpha*(log(Q(4097, 4096))+12*q*LOG2)+alpha*mutual
    assert (b42+er).hi < Q(-3, 10000)
    assert er < Q(1944, 512125)

    # Exact limit energy of the faithful obstruction family; no small-epsilon scan.
    ss = Q(1, 513)
    z = Q(21, 40)
    etau = Q(1, 4)*(2*z-1)**2*(2*z+1)/(1+z**3)
    assert etau == Q(82, 73261)
    e0 = ss/4+(1-ss)*etau
    assert e0 == Q(80399, 50110524)
    assert Q(1, 650) < e0 < Q(1, 600)
    q0 = (ss*35**2+(1-ss)*12**2)/37**2
    assert Q(1, 10) < q0 < Q(11, 100)
    assert ss > max(Q(1, 32768), (3*q0/4)**3)
    print('PASS: exact sector constants, faithful complex fixture, and obstruction limit.')
    for name, value in [('uniform floor at 1/750', floor),
                        ('uniform floor at 1/600', floor600), ('q', q), ('w', w), ('s', s),
                        ('E_2', er), ('Delta', deficit),
                        ('old measured bound upper surrogate', b42+er),
                        ('obstruction limit energy', e0)]:
        display(name, value)


if __name__ == '__main__':
    main()
