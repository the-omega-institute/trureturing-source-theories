"""Independent, local exact/Arb replay. Run with python3.12 -B replay.py.

No eigensolver, random input, network, shared-checkout writes or builds.
All inputs are exact rational complex matrices. Transcendental operations
use python-flint/Arb at 256 bits; assertions use outward interval bounds.
"""
from fractions import Fraction
from itertools import product
import hashlib
import json
from pathlib import Path
import sys

import sympy as sp
from flint import arb, acb, acb_mat, ctx

assert sys.version_info >= (3, 12)
ctx.prec = 256
Q = sp.Rational
I = sp.I
Z = sp.diag(1, -1)
e = sp.Matrix([[0, 1], [0, 0]])
J = [sp.kronecker_product(e, sp.eye(2)), sp.kronecker_product(Z, e)]
N = [j.H * j for j in J]
assert J[1][0, 1] == 1 and J[1][2, 3] == -1
assert J[0][0, 2] == 1 and J[0][1, 3] == 1
assert J[0]*J[1] + J[1]*J[0] == sp.zeros(4)
assert J[0].H*J[1] + J[1]*J[0].H == sp.zeros(4)
for j, n in zip(J, N):
    assert j*j.H == sp.eye(4)-n
    assert j*j == sp.zeros(4)


def rotation(a, b, c, s, phase):
    r = sp.eye(4)
    r[a, a] = r[b, b] = c
    r[a, b] = -sp.conjugate(phase)*s
    r[b, a] = phase*s
    return r


v = sp.Matrix([1, I, 2, 1+I])
frames = [
    sp.eye(4)-2*v*v.H/(v.H*v)[0],
    rotation(0, 3, Q(20, 29), Q(21, 29), I)
    * rotation(1, 2, Q(7, 25), Q(24, 25), (3+4*I)/5)
    * rotation(0, 1, Q(12, 13), Q(5, 13), I),
]
frames = [sp.simplify(u) for u in frames]
for u in frames:
    assert sp.simplify(u.H*u) == sp.eye(4)


def R(x):
    x = sp.Rational(x)
    return arb(int(x.p))/int(x.q)


def C(x):
    return acb(R(sp.re(x)), R(sp.im(x)))


def mat(a):
    return acb_mat([[C(x) for x in row] for row in a.tolist()])


def diag(a):
    return acb_mat([[acb(a[i]) if i == k else 0
                     for k in range(len(a))] for i in range(len(a))])


def dagger(a):
    return a.transpose().conjugate()


def f(x):
    return arb(0) if x.is_zero() else x*x.log()


def power(x, s):
    return arb(0) if x.is_zero() else x**s


TOL = arb(2)**(-190)
residual_bounds = {}


def residual(name, x):
    if isinstance(x, acb):
        residual(name+'.imag', x.imag)
        x = x.real
    assert x.contains(0), (name, str(x))
    assert abs(x) < TOL, (name, str(x))
    upper = float(abs(x).upper())
    residual_bounds[name] = max(residual_bounds.get(name, 0), upper)


def A(s, beta):
    if beta.is_zero():
        return arb(1)/2
    pp = s*s/(s-1)
    return pp*(beta/(2*s)).sinh()*(beta*(s-1)/(2*s)).sinh()/(beta*(beta/2).sinh())


class Case:
    def __init__(self, frame, s, betas):
        self.s = R(s)
        self.pp = self.s*self.s/(self.s-1)
        self.betas = [R(b) for b in betas]
        self.a = [1/(1+b.exp()) for b in self.betas]
        self.t = [(b/self.s).exp() for b in self.betas]
        self.gamma = [self.pp*a/2 for a in self.a]
        self.coeff = [A(self.s, b) for b in self.betas]
        self.alpha = self.coeff[1]
        self.loga = [a.log() for a in self.a]
        self.frame = frame
        self.u = mat(frame)
        self.js = [mat(j) for j in J]
        self.ns = [mat(n) for n in N]
        self.weights = []
        self.occupations = []
        self.exact_weights = []
        self.exact_occupations = []
        for j, n in zip(J, N):
            z = frame.H*j*frame
            w = [[sp.simplify(z[i, k]*sp.conjugate(z[i, k]))
                  for k in range(4)] for i in range(4)]
            nu = [sp.simplify((frame.H*n*frame)[i, i]) for i in range(4)]
            for i in range(4):
                assert sum(w[i]) == 1-nu[i]
                assert sum(w[k][i] for k in range(4)) == nu[i]
                assert w[i][i] <= nu[i]*(1-nu[i])
            self.exact_weights.append(w)
            self.exact_occupations.append(nu)
            self.weights.append([[R(x) for x in row] for row in w])
            self.occupations.append([R(x) for x in nu])
        aw, ac = self.a
        d = [aw*ac, aw*(1-ac), (1-aw)*ac, (1-aw)*(1-ac)]
        self.g = diag([x**(1/(2*self.s)) for x in d])
        self.ginv = diag([x**(-1/(2*self.s)) for x in d])

    def cost(self, j, u, v):
        t = self.t[j]
        return self.gamma[j]*(t*u-v)*(power(t*u, self.s-1)-power(v, self.s-1))

    def spectral(self, roots):
        x = [R(z) for z in roots]
        p = [power(z, self.s) for z in x]
        energy = [sum(self.cost(j, x[i], x[k])*self.weights[j][i][k]
                      for i in range(4) for k in range(4)) for j in range(2)]
        h = sum(f(z) for z in p)-f(sum(p))
        h -= sum(sum(p)*self.loga[j] + self.betas[j]*sum(
            p[i]*self.occupations[j][i] for i in range(4)) for j in range(2))
        return sum(energy)-self.alpha*h, energy, h

    def source_energy(self, roots):
        x = [R(z) for z in roots]
        m = self.u*diag(x)*dagger(self.u)
        ms = self.u*diag([power(z, self.s-1) for z in x])*dagger(self.u)
        obs = self.ginv*m*self.ginv
        values = []
        for j, a in zip(self.js, self.a):
            n = dagger(j)*j
            nn = j*dagger(j)
            lj = ((n*obs+obs*n)*a - (dagger(j)*obs*j)*(2*a)
                  + (nn*obs+obs*nn)*(1-a) - (j*obs*dagger(j))*(2*(1-a)))
            values.append((ms*self.g*lj*self.g).trace()*(self.pp/4))
        return values

    def qubit(self, j, z, n, nu):
        zs, ns = power(z, self.s), power(n, self.s)
        energy = (nu*(1-nu)*(self.cost(j, z, z)+self.cost(j, n, n))
                  + (1-nu)**2*self.cost(j, z, n)+nu**2*self.cost(j, n, z))
        h = (f(zs)+f(ns)-f(zs+ns)-(zs+ns)*self.loga[j]
             - self.betas[j]*(nu*zs+(1-nu)*ns))
        return energy, h

    def repeated(self, m0, n0):
        m, n, one = R(m0), R(n0), arb(1)
        roots = (m0, n0, n0, 1)
        deficit, energies, h = self.spectral(roots)
        for j, source in enumerate(self.source_energy(roots)):
            residual('literal_source_minus_cells', source-energies[j])
        p, q = power(m, self.s), power(n, self.s)
        mi = f(p)+2*f(q)+f(p+2*q+1)-2*f(p+q)-2*f(q+1)
        rhs = self.alpha*mi
        sumh = arb(0)
        for j in range(2):
            remainder = arb(0)
            es = arb(0)
            for i, z in [(0, m), (3, one)]:
                nu = self.occupations[j][i]
                eq, hq = self.qubit(j, z, n, nu)
                es += eq
                sumh += hq
                fq = eq-self.coeff[j]*hq
                assert fq > -TOL
                rhs += fq+(self.coeff[j]-self.alpha)*hq
                for k, zz in [(0, m), (3, one)]:
                    kk = self.gamma[j]*(self.t[j]**(self.s-1)
                        *(power(z, self.s-1)-power(n, self.s-1))*(zz-n)
                        +self.t[j]*(z-n)*(power(zz, self.s-1)-power(n, self.s-1)))
                    if i == k:
                        remainder += kk*(nu*(1-nu)-self.weights[j][i][i])
                    else:
                        remainder -= kk*self.weights[j][i][k]
            residual('mode_repeated_decomposition', energies[j]-es-remainder)
            assert remainder > -TOL
            rhs += remainder
        residual('entropy_mass_table_identity', sumh-h-mi)
        residual('full_deficit_decomposition_3_5', deficit-rhs)
        assert deficit > -TOL
        return deficit

    def gap(self, roots):
        m, y, x, one = [R(z) for z in roots]
        delta = self.spectral(roots)[0]
        anchor = self.spectral((roots[0], roots[2], roots[2], 1))[0]
        d = power(x, self.s)-power(y, self.s)
        ss = 1+power(m, self.s)+power(x, self.s)
        jplus = f(ss+power(x, self.s))-f(ss+power(y, self.s))-f(power(x, self.s))+f(power(y, self.s))
        ksum = sum(self.gamma[j]*self.betas[j].exp()+self.alpha*self.loga[j] for j in range(2))
        slack = delta-anchor+d*ksum+self.alpha*jplus
        assert slack > -TOL
        for j in range(2):
            q = self.gamma[j]*(self.betas[j].exp()-1)-self.alpha*self.betas[j]
            assert q > -TOL
        return slack


def exact_cubic():
    count = 0
    for u, (tw, tc), (m, n) in product(frames, [(1, 2), (2, 4), (2, 2)],
                                      [(0, 0), (0, Q(2, 5)), (Q(1, 7), Q(2, 5)),
                                       (Q(2, 5), Q(2, 5)), (0, 1), (1, 1)]):
        roots = [m, n, n, sp.Integer(1)]
        mm = u*sp.diag(*roots)*u.H
        for j, t in zip(J, [tw, tc]):
            nn = j.H*j
            gam = Q(9, 4*(1+t**3))
            physical = gam*sp.trace((t**3*(sp.eye(4)-nn)+nn)*mm**3
                -t**2*mm**2*j*mm*j.H-t*mm*j*mm**2*j.H)
            z = u.H*j*u
            cells = gam*sum((t*roots[i]-roots[k])**2*(t*roots[i]+roots[k])
                             *z[i, k]*sp.conjugate(z[i, k])
                             for i in range(4) for k in range(4))
            assert sp.expand(physical-cells) == 0
        count += 1
    return count


def inherited_cubic_strictness_algebra():
    s = sp.symbols('s', positive=True)
    c, d, e0, alpha = sp.symbols('c d e0 alpha', real=True, nonzero=True)
    nn = (d+2*e0)*(s*s+1)+(d-4*e0)*s
    qq = sp.log((1+s**3)/2)-3*s**3*sp.log(s)/(1+s**3)
    gg = (alpha*qq+c*(s-1)**2*(s+1)/(2*(1+s**3))
          -nn*nn/(8*c*(s+1)*(1+s**3)))
    p0 = ((d-4*e0)**2+4*(c-3*e0)*(c+3*e0))/(8*c)
    q0 = (d*d+4*d*e0+2*c*c+22*e0*e0)/(2*c)
    k0 = 3*(d+8*e0)**2/(8*c)
    dd = p0*(s*s-s**(-2))+q0*(s-1/s)-k0*(s-1)/(s+1)
    assert sp.simplify(sp.diff(gg, s)-s*s/(1+s**3)**2*(dd-9*alpha*sp.log(s))) == 0
    t = sp.symbols('t', positive=True)
    gam = Q(9, 4)/(1+t**3)
    ct, et = gam*t*(t+1)/2, gam*t*(t-1)/6
    dt = 2*gam*t*(t-1)*(t*t+4*t+1)/(3*(t*t+t+1))
    subs = {c: ct, d: dt, e0: et, s: t}
    assert sp.factor(dd.subs(subs)-9*3*(t*t-1)/(4*(t*t+t+1))) == 0
    assert sp.factor(nn.subs(subs)-2*ct*(t-1)*(t+1)) == 0
    assert sp.factor((4*p0+2*q0-k0/2).subs({c: ct, d: dt, e0: et}).subs(t, 1)-Q(9, 2)) == 0


def main():
    reviewed = Path('../next-wu-unequal-middle-extension-20261203/proof.txt')
    data = reviewed.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    assert sha == 'c6624b9894df2c5311809560299f4c72c1a6dabac7a7e20afa0e246f729ed468'
    Path('reviewed-source.txt').write_bytes(data)
    exact_count = exact_cubic()
    inherited_cubic_strictness_algebra()
    repeated_count = gap_count = 0
    min_slab = None
    for u, s, betas in product(frames, [Q(5, 4), Q(7, 4), 2, Q(9, 4), 3, Q(7, 2), 4, 5],
                                [(0, 0), (0, 4), (Q(7, 5), Q(19, 5)), (2, 4)]):
        c = Case(u, s, betas)
        for m, n in [(0, 0), (0, Q(2, 5)), (Q(1, 7), Q(2, 5)),
                     (Q(2, 5), Q(2, 5)), (0, 1), (1, 1)]:
            c.repeated(m, n)
            repeated_count += 1
        for roots in [(0, 0, Q(2, 5), 1), (0, Q(1, 7), Q(2, 5), 1),
                      (Q(1, 8), Q(1, 4), Q(3, 4), 1),
                      (Q(1, 2), Q(9999, 10000), Q(19999, 20000), 1)]:
            c.gap(roots)
            gap_count += 1
        if 2 <= s <= 4 and betas == (2, 4):
            value = c.spectral((Q(1, 2), Q(9999, 10000), Q(19999, 20000), 1))[0]
            assert value > R(Q(1, 100))
            low = float(value.lower())
            min_slab = low if min_slab is None else min(low, min_slab)
    bound = Fraction(1873, 2500)**2/32-Fraction(21, 5000)
    assert bound == Fraction(2668129, 200000000) > Fraction(1, 100)
    assert sum(Fraction(7, 3)**k/sp.factorial(k) for k in range(7)) == Q(1071641, 104976) > 10
    summary = {
        'status': 'PASS', 'reviewed_source_sha256': sha,
        'main_source_pin': '9fa67256b1c255c58d0297ff05490ea22b119070',
        'official_html_sha256_host_supplied': 'c768edadc718c7dfeb924329388d0e4998c4abb45e113db4ca398b6ea13b1892',
        'precision_bits': ctx.prec, 'residual_absolute_limit': '2^-190',
        'exact_cubic_cases_two_modes_each': exact_count,
        'rigorous_repeated_middle_cases': repeated_count,
        'rigorous_gap_cases': gap_count,
        'approximate_max_interval_magnitudes': residual_bounds,
        'inherited_cubic_strictness_symbolic_identities': 'PASS',
        'explicit_uniform_rational_bound': str(bound),
        'minimum_slab_sample_lower_bound_over_checked_cases': min_slab,
        'note': 'Replay supplements the analytic proof; it does not establish universal quantifiers.',
    }
    Path('replay-result.json').write_text(json.dumps(summary, indent=2)+'\n')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
