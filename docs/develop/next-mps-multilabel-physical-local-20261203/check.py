"""Small independent floating-point checks, using only the Python stdlib.

Run: /opt/homebrew/bin/python3.12 check.py
This corroborates finite identities; it does not prove asymptotic theorems.
"""

import hashlib
import itertools
import json
import math
from pathlib import Path


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3))
             for j in range(3)] for i in range(3)]


def power(a, n):
    out = [[float(i == j) for j in range(3)] for i in range(3)]
    while n:
        if n & 1:
            out = matmul(out, a)
        a = matmul(a, a)
        n //= 2
    return out


def physical(phi, delta):
    e = [1 / math.sqrt(2), -1 / math.sqrt(2), 0]
    f = [1 / math.sqrt(6), 1 / math.sqrt(6), -2 / math.sqrt(6)]
    u = [math.cos(phi) * x + math.sin(phi) * y for x, y in zip(e, f)]
    v = [-math.sin(phi) * x + math.cos(phi) * y for x, y in zip(e, f)]
    r = 1 / 75
    m = [[1 / 3 + r * (float(i == j) - 1 / 3)
          + r * (u[i] * v[j] + delta * v[i] * u[j])
          for j in range(3)] for i in range(3)]
    a = [[r * (v[i] * v[j] - u[i] * u[j]) for j in range(3)] for i in range(3)]
    b = [[r * v[i] * u[j] for j in range(3)] for i in range(3)]
    return m, a, b


def root_transfer(m, n):
    return [[math.sqrt(m[i][j] * n[i][j]) for j in range(3)] for i in range(3)]


phi0, theta = 0.23, 0.4
params = [(-0.4, 0.0), (0.2, 35.0), (0.8, 70.0), (-0.4, 0.0)]
base, a, b = physical(phi0, 0)
flat = lambda m: [x for row in m for x in row]
p0 = [x / 3 for x in flat(base)]
h = [[[s * a[i][j] + d * b[i][j] for j in range(3)]
      for i in range(3)] for s, d in params]
info = lambda u, v: sum(u[i][j] * v[i][j] / base[i][j]
                           for i in range(3) for j in range(3)) / 3

# Independently enumerate actual paths in every endpoint sector.
small_t, ell = 10000, 4
models = [physical(phi0 + s / math.sqrt(small_t), d / math.sqrt(small_t))[0]
          for s, d in params]
paths = list(itertools.product(range(3), repeat=ell + 1))
vectors = [[math.sqrt(math.prod(m[p[t]][p[t - 1]] for t in range(1, ell + 1)) / 3)
            for p in paths] for m in models]
mass_error = overlap_error = 0.0
for q, m in enumerate(models):
    mp = power(m, ell)
    for i, j in itertools.product(range(3), repeat=2):
        actual = sum(vectors[q][z] ** 2 for z, p in enumerate(paths)
                     if p[-1] == i and p[0] == j)
        mass_error = max(mass_error, abs(actual - mp[i][j] / 3))
for q, m in enumerate(models):
    for w, n in enumerate(models):
        gp = power(root_transfer(m, n), ell)
        for i, j in itertools.product(range(3), repeat=2):
            actual = sum(vectors[q][z] * vectors[w][z] for z, p in enumerate(paths)
                         if p[-1] == i and p[0] == j)
            overlap_error = max(overlap_error, abs(actual - gp[i][j] / 3))
assert mass_error < 1e-13 and overlap_error < 1e-13

# Exact finite-list cross moments, by enumeration of the SAME reference words.
probs = [[x / 3 for x in flat(m)] for m in models]
word_error = 0.0
for q, p in enumerate(probs):
    for w, pp in enumerate(probs):
        actual = sum(math.prod(p[e] * pp[e] / p0[e] for e in word)
                     for word in itertools.product(range(9), repeat=3))
        formula = sum(p[e] * pp[e] / p0[e] for e in range(9)) ** 3
        word_error = max(word_error, abs(actual - formula))
assert word_error < 1e-12

convergence = []
for total in [10**4, 10**5, 10**6, 10**7]:
    n = int(theta * total)
    ell = total - n
    models = [physical(phi0 + s / math.sqrt(total), d / math.sqrt(total))[0]
              for s, d in params]
    weights = [power(m, ell) for m in models]
    gram_error = moment_log_error = 0.0
    for q, m in enumerate(models):
        p = [x / 3 for x in flat(m)]
        for w, mm in enumerate(models):
            diff = [[h[q][i][j] - h[w][i][j] for j in range(3)] for i in range(3)]
            target = math.exp(-(1 - theta) * info(diff, diff) / 8)
            gp = power(root_transfer(m, mm), ell)
            for i, j in itertools.product(range(3), repeat=2):
                observed = gp[i][j] / math.sqrt(weights[q][i][j] * weights[w][i][j])
                gram_error = max(gram_error, abs(observed - target))
            pp = [x / 3 for x in flat(mm)]
            cross = sum((p[e] - p0[e]) * (pp[e] - p0[e]) / p0[e] for e in range(9))
            moment_log_error = max(moment_log_error,
                                   abs(n * math.log1p(cross) - theta * info(h[q], h[w])))
    convergence.append(dict(T=total, maximum_joint_gram_error=gram_error,
                            maximum_log_cross_moment_error=moment_log_error))
assert convergence[-1]['maximum_joint_gram_error'] < convergence[0]['maximum_joint_gram_error']
assert convergence[-1]['maximum_log_cross_moment_error'] < convergence[0]['maximum_log_cross_moment_error']

# Explicit rank-two unitary variation: all three weights positive but middle inactive.
means = [0.0, 0.8, 1.7]
aw = [0.35, 0.0001, 0.6499]
crossings = [(math.log(aw[i] / aw[j]) + (means[j] ** 2 - means[i] ** 2) / 2)
             / (means[j] - means[i]) for i in range(3) for j in range(i + 1, 3)]
left = min(crossings[0], crossings[1]) - 1
right = max(crossings[1], crossings[2]) + 1
intervals = [(left - 1, left), (right, right + 0.7)]
score = lambda i, y: math.log(aw[i]) + means[i] * y - means[i] ** 2 / 2
assert max(range(3), key=lambda i: score(i, left)) == 0
assert max(range(3), key=lambda i: score(i, right)) == 2
# Middle could win only above crossing(0,1) and below crossing(1,2).
assert crossings[0] > crossings[2]


def projection(mean, interval):
    lo, hi = interval
    # Positive difference of two normal cdfs, stable also in an extreme tail.
    if lo > mean:
        d = 0.5 * (math.erfc((lo - mean) / 2) - math.erfc((hi - mean) / 2))
    else:
        d = 0.5 * (math.erfc((mean - hi) / 2) - math.erfc((mean - lo) / 2))
    return (2 * math.sqrt(math.pi) / (2 * math.pi) ** 0.25) * d / math.sqrt(hi - lo)


pf = [projection(m, intervals[0]) for m in means]
pg = [projection(m, intervals[1]) for m in means]
cross = aw[0] * pf[0] * pg[0] - aw[2] * pf[2] * pg[2]
curvature = aw[0] * (pg[0] ** 2 - pf[0] ** 2) + aw[2] * (pf[2] ** 2 - pg[2] ** 2)
assert cross != 0
angle = math.copysign(min(0.01, abs(cross) / (1 + abs(curvature))), cross)
gain = math.sin(angle) ** 2 * curvature + 2 * math.sin(angle) * math.cos(angle) * cross
assert gain > 0


def rotated_success(t):
    return (aw[0] * (math.cos(t) * pf[0] + math.sin(t) * pg[0]) ** 2
            + aw[2] * (-math.sin(t) * pf[2] + math.cos(t) * pg[2]) ** 2)


direct_gain = rotated_success(angle) - rotated_success(0)
derivative_fd = (rotated_success(1e-5) - rotated_success(-1e-5)) / 2e-5
assert abs(direct_gain - gain) < 1e-15
assert abs(derivative_fd - 2 * cross) < 1e-10
rotation = dict(means=means, positive_weights=aw, inactive_middle=True,
                intervals=intervals, cross_element=cross, derivative=2 * cross,
                finite_difference_derivative=derivative_fd,
                rotation_angle=angle, success_gain=gain, direct_success_gain=direct_gain)

out = dict(input_sha256=hashlib.sha256(Path('proof.txt').read_bytes()).hexdigest(),
           method='Python stdlib floating point; not a proof or interval certificate',
           path_count=len(paths), singleton_word_count=9**3, list_parameters=params,
           duplicate_list_entry=True, max_endpoint_mass_error=mass_error,
           max_endpoint_overlap_error=overlap_error, max_likelihood_word_error=word_error,
           convergence=convergence, homodyne_rotation=rotation)
assert out['input_sha256'] == 'fe29e1cf629d79f4c105013e9ddb5d24c6606ba54753272ad667f9320d237abf'
Path('check-results.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out, indent=2))
