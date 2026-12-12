#!/usr/bin/env python3
"""Read-only independent audit; stdout is the sole generated evidence file.
Run: /opt/homebrew/bin/python3.12 -B audit-check.py > audit-evidence.json
"""
import hashlib
import json
import os
import subprocess
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
PIN = '27670b791901b9399bd7304529419775ffc4e8d9'
ENV = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0',
           GIT_TERMINAL_PROMPT='0', PYTHONDONTWRITEBYTECODE='1')


def git(*args):
    return subprocess.check_output(['git', '-C', str(REPO), *args], env=ENV)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def logarithm(x):
    """Independent 48-term rational atanh enclosure with binary reduction."""
    assert isinstance(x, F) and x > 0
    if x < 1:
        l, h = logarithm(1/x)
        return -h, -l
    if x > 2:
        l, h = logarithm(x/2)
        a, b = logarithm(F(2))
        return l+a, h+b
    z = (x-1)/(x+1)
    power = z
    total = F(0)
    for j in range(48):
        total += 2*power/(2*j+1)
        power *= z*z
    return total, total + 2*power/(97*(1-z*z))


def upper_root25(x):
    den = 2**80
    a, b = 0, den
    while b-a > 1:
        c = (a+b)//2
        if F(c, den)**25 > x:
            b = c
        else:
            a = c
    assert F(a, den)**25 <= x <= F(b, den)**25
    return F(b, den)


def scalar_check():
    margins = []
    # A uniform partition, different from the author's adaptive certificate.
    for i in range(256):
        l, h = F(1, 8)+F(3*i, 2048), F(1, 8)+F(3*(i+1), 2048)
        peak = max(l, min(F(8, 25), h))
        m = F(337, 2000)*upper_root25(peak**8*(1-peak)**17)
        a = F(211, 500)*(1-2*h)
        d = l*logarithm(9*l)[0]+(1-l)*logarithm(9*(1-l)/8)[0]
        assert d > 0 and m > 0 and a >= 0
        margin = F(211, 1500)/logarithm(F(2))[1]*d-max(F(0), 4*m-a)**2/(16*m)
        assert margin > F(1, 100000), i
        margins.append(margin)
    t, p = F(1025, 8833), F(40000, 100020001)
    d = t*logarithm(9*t)[0]+(1-t)*logarithm(9*(1-t)/8)[0]
    center = F(211, 1500)/logarithm(F(2))[1]*d+F(57, 1000000)*p
    assert F(1, 9) < t < F(1, 8) and center > F(1, 100000)
    assert logarithm(F(17666))[1] < 10
    assert logarithm(F(36873))[1] < 11
    radius = F(1, 10**11)
    assert F(1, 8833)-radius > F(1, 17666)
    assert F(31, 8833)-2*radius > 0
    lipschitz = 2*F(625, 136)*(1+2*17666)+44
    assert lipschitz < 400000
    assert F(1, 100000)-400000*radius > F(1, 200000)
    # These rounded-down rational lower bounds keep evidence compact.
    def floor12(x):
        return str(F((x*10**12).__floor__(), 10**12))
    return dict(partition='256 equal closed cells on [1/8,1/2]',
                minimum_certified_floor12=floor12(min(margins)),
                center_certified_floor12=floor12(center),
                ball_lipschitz_upper=str(lipschitz))


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def transpose(a):
    return list(map(list, zip(*a)))


def mm(a, b):
    return [[sum((x*y for x, y in zip(row, col)), F(0))
             for col in zip(*b)] for row in a]


def scale(a, c):
    return [[c*x for x in row] for row in a]


def add(a, b):
    return [[x+y for x, y in zip(r, s)] for r, s in zip(a, b)]


def comm(a, b):
    return add(mm(a, b), scale(mm(b, a), -1))


def kron(a, b):
    return [[x*y for x in ar for y in br] for ar in a for br in b]


def power(a, n):
    out = eye(len(a))
    for _ in range(n):
        out = mm(out, a)
    return out


def tr(a):
    return sum(a[i][i] for i in range(len(a)))


def mixed(a, j, b):
    return tr(mm(mm(mm(a, j), b), transpose(j)))


def matrix_check():
    i, z, e = eye(2), [[F(1), F(0)], [F(0), F(-1)]], [[F(0), F(1)], [F(0), F(0)]]
    jw, jc, unsigned = kron(e, i), kron(z, e), kron(i, e)
    zero = scale(eye(4), 0)
    for j in (jw, jc):
        assert mm(j, j) == zero
        assert add(mm(j, transpose(j)), mm(transpose(j), j)) == eye(4)
    assert add(mm(jw, jc), mm(jc, jw)) == zero
    assert add(mm(jw, transpose(jc)), mm(transpose(jc), jw)) == zero
    def rot(a, b, c):
        return [[F(a, c), F(-b, c)], [F(b, c), F(a, c)]]
    u, v = rot(9999, 200, 10001), rot(2499, 100, 2501)
    block = [[F(0) for _ in range(4)] for _ in range(4)]
    for a in range(2):
        for b in range(2):
            block[a][b], block[a+2][b+2] = u[a][b], v[a][b]
    warm = kron(u, i)
    frame = mm(warm, block)
    assert mm(transpose(frame), frame) == eye(4)
    raw = mm(mm(block, [[F([1, 4, 2, 6][a] if a == b else 0)
                        for b in range(4)] for a in range(4)]), transpose(block))
    q = mm(mm(warm, raw), transpose(warm))
    p = u[0][1]**2
    krot = 4*p*(1-p)
    exponents = [(2, 1), (3, 1), (3, 2), (5, 2), (5, 3), (25, 8), (25, 17)]
    for degree, theta_num in exponents:
        aa, bb = power(raw, degree-theta_num), power(raw, theta_num)
        aq, bq = power(q, degree-theta_num), power(q, theta_num)
        factored = (aa[0][0]-aa[2][2])*(bb[1][1]-bb[3][3])
        assert mixed(aa, jc, bb)-mixed(aq, jc, bq) == krot*factored
        assert mixed(aa, unsigned, bb) == mixed(aq, unsigned, bq)
        assert mixed(aq, jc, bq) != mixed(aq, unsigned, bq)
    rho = scale(power(q, 5), F(1, 8833))
    assert tr(rho) == 1 and rho == transpose(rho)
    parity = kron(z, z)
    assert comm(rho, parity) != zero
    x = [[F(0), F(1)], [F(1), F(0)]]
    direction = kron(mm(mm(u, x), transpose(u)), z)
    assert mm(direction, direction) == eye(4) and tr(direction) == 0
    eps = F(1, 2*10**11)
    coherent = add(rho, scale(direction, eps))
    marginal = [[sum(coherent[2*a+c][2*b+c] for c in range(2))
                 for b in range(2)] for a in range(2)]
    c = comm(coherent, kron(marginal, i))
    norm2 = sum(y*y for row in c for y in row)
    assert norm2 == 4*eps**2*F(6783, 8833)**2 > 0
    assert comm(coherent, parity) != zero
    return dict(exact_cold_identity_exponents=[str(F(n, k)) for n, k in exponents],
                signed_and_unsigned_traces_distinct=True,
                center_spectrum=['1/8833', '32/8833', '1024/8833', '7776/8833'],
                coherent_discord_commutator_HS_squared=str(norm2))


def main():
    evidence = json.loads((HERE/'audit-evidence.json').read_text())
    for name, expected in evidence['author_files_sha256'].items():
        assert digest((HERE/name).read_bytes()) == expected
    author = subprocess.check_output([__import__('sys').executable, '-B', str(HERE/'replay.py')], cwd=HERE)
    assert json.loads(author) == json.loads((HERE/'exact-evidence.json').read_text())
    assert scalar_check() == evidence['independent_scalar']
    assert matrix_check() == evidence['independent_matrix']
    print(json.dumps({'verdict':'PASS','independent_scalar':scalar_check(),
                      'independent_matrix':matrix_check()}, indent=2))


if __name__ == '__main__':
    main()
