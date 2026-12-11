#!/usr/bin/env python3
"""Small rational certificates for the audit; no build or numerical solver."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import hashlib
import json
import os
import subprocess

OUT = Path(__file__).resolve().parent
REPO = Path('/Users/macstudio/omega/trureturing-source-theories')
PIN = '69a89706fff14ae184c2e42d11af1789b3400ea7'
MANUSCRIPT = 'docs/develop/theory/ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION_CONTINUATION_II.md'
BASE = OUT.parent
INPUTS = {
    'candidate': (BASE / 'heat-linear-distinct-ages.txt', '7879ef859806f75329e36bc5c3ef95df6feb3b45e1018f2b98c2069e0855c04c'),
    'approved_age_proof': (BASE / 'heat-joint-maximum-age-audit/appendix-ready-proof.txt', '064f06d6afacf5502fa48810e29aa85edb7bbac35ddd8ce71cdfbab3a289ef5e'),
}

def add(a, b):
    c = [F(0)] * max(len(a), len(b))
    for j, v in enumerate(a):
        c[j] += v
    for j, v in enumerate(b):
        c[j] += v
    return trim(c)

def scale(a, s):
    return trim([v*s for v in a])

def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a

def mul(a, b):
    c = [F(0)] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return trim(c)

def integral(a):
    return sum((F(2)*v/F(j+1) for j, v in enumerate(a) if j % 2 == 0), F(0))

def remainder(a, b):
    r = list(a)
    while len(r) >= len(b) and any(r):
        offset = len(r)-len(b)
        coefficient = r[-1]/b[-1]
        for j, v in enumerate(b):
            r[offset+j] -= coefficient*v
        trim(r)
    return r

env = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0')
pinned = subprocess.check_output(['git', '--no-optional-locks', 'show', PIN+':'+MANUSCRIPT], cwd=REPO, env=env)
assert hashlib.sha256(pinned).hexdigest() == '9d91e6846b9c988da344b9d21bc348a18dd1e4fab38af3c5fdc818954f9d9b87'
section_start = pinned.index(b'## 82.')
section_end = pinned.rfind('## 追加锚'.encode())
assert hashlib.sha256(pinned[section_start:section_end]).hexdigest() == 'f03084860de661addd4824e47cb8e20fed6bfc62af74af9e6fa1cd05308f64c9'
identities = {'theory': {'commit': PIN, 'path': MANUSCRIPT, 'sha256': hashlib.sha256(pinned).hexdigest(), 'source': 'immutable pinned Git blob', 'sections_82_83_sha256': hashlib.sha256(pinned[section_start:section_end]).hexdigest()}}
for name, (path, expected) in INPUTS.items():
    data = path.read_bytes()
    assert hashlib.sha256(data).hexdigest() == expected
    identities[name] = {'path': str(path), 'bytes': len(data), 'sha256': expected}

# Literal packet: squared normalization avoids irrational arithmetic.
w = F(1, 8)
packet_norm_squared = 30/w**5 * (w**5/F(3)-w**5/F(2)+w**5/F(5))
packet_energy = 30/w**5 * (w**3-2*w**3+F(4, 3)*w**3)
assert packet_norm_squared == 1 and packet_energy == 640

# Exact Legendre orthogonality and the polynomial-division certificate
# underlying Gaussian exactness through degree 2D-1. Positivity and the
# location/simplicity of the roots are justified in audit.txt, not tested.
legendre = [[F(1)], [F(0), F(1)]]
for n in range(1, 8):
    legendre.append(scale(add(scale([F(0)]+legendre[n], F(2*n+1)), scale(legendre[n-1], F(-n))), F(1, n+1)))
orthogonality_cases = exactness_cases = 0
for degree in range(1, 9):
    p = legendre[degree]
    assert len(p)-1 == degree
    for power in range(degree):
        assert integral([F(0)]*power+p) == 0
        orthogonality_cases += 1
    for power in range(2*degree):
        monomial = [F(0)]*power+[F(1)]
        assert integral(remainder(monomial, p)) == integral(monomial)
        exactness_cases += 1

# Two small explicit positive Gauss rules, with rational squared nodes.
explicit_rule_cases = 0
for degree, squared_node, outer_weight, center_weight in [
    (2, F(1, 3), F(1), F(0)),
    (3, F(3, 5), F(5, 9), F(8, 9)),
]:
    assert 0 < squared_node < 1 and outer_weight > 0
    assert 2*outer_weight+center_weight == 2
    for power in range(2*degree):
        got = F(0) if power % 2 else 2*outer_weight*squared_node**(power//2)+(center_weight if power == 0 else 0)
        want = F(0) if power % 2 else F(2, power+1)
        assert got == want
        explicit_rule_cases += 1

# Algebraic checks of the explicit disk/tail choices for representative
# rational parameters. The universal symbolic identities are in audit.txt.
disk_cases = 0
for C2 in [F(1), F(4), F(16), F(64)]:
    for h in [F(1, 4), F(1, 16), F(1, 64)]:
        d_squared = F(1, 16)
        c = d_squared/(C2+3)
        B = c+(C2+3)/h**2
        R = B/(B-c)
        assert c > 0 and B > c and R > 1
        assert d_squared/c == C2+3
        assert h**2*B > C2+3
        assert ((B+c)-R*(B-c))/2 == c/2
        assert 1-1/R == c/B
        disk_cases += 1

# The high-moment filter inherited from the approved age proof.
filter_cases = 0
for m in range(1, 13):
    for K in range(1, m+1):
        coefficients = [0]*(m+1)
        for h in range(K, m+1):
            for j in range(m-h+1):
                coefficients[h+j] += comb(m, h)*comb(m-h, j)*(-1)**j
        assert all(coefficients[j] == 0 for j in range(K))
        for q in range(K, m+1):
            assert coefficients[q] == (-1)**(q-K)*comb(m, q)*comb(q-1, K-1)
        assert sum(abs(x) for x in coefficients) <= 3**m
        filter_cases += 1

result = {
    'status': 'pass',
    'arithmetic': 'Python standard-library Fraction/integer arithmetic only',
    'inputs': identities,
    'packet': {'norm_squared': str(packet_norm_squared), 'form_energy': str(packet_energy)},
    'legendre': {'degrees': list(range(1, 9)), 'orthogonality_cases': orthogonality_cases, 'division_exactness_cases': exactness_cases},
    'explicit_positive_gauss_rules': {'degrees': [2, 3], 'moment_cases': explicit_rule_cases},
    'tail_disk_parameter_cases': disk_cases,
    'high_moment_filter_cases': filter_cases,
    'boundary': 'Finite exact certificates only; analytic bounds and the Borsuk-Ulam/statistical argument are proved in audit.txt. No Lean/kernel validation, build, remote access, Pro, or delegation.',
}
target = OUT / 'exact-checks.json'
temporary = target.with_suffix('.json.tmp')
temporary.write_text(json.dumps(result, indent=2)+'\n')
os.replace(temporary, target)
print(json.dumps({'status': 'pass', 'output': str(target), 'orthogonality_cases': orthogonality_cases, 'division_exactness_cases': exactness_cases, 'explicit_gauss_moment_cases': explicit_rule_cases, 'tail_disk_parameter_cases': disk_cases, 'high_moment_filter_cases': filter_cases}))
