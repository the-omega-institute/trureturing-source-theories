"""Algebra replay only: toy unitaries are not certified expanders.

The toy seed is below six. The conditional strict theorem is analytic.
No scipy, network, background job or generated cache is required.
"""
import numpy as np
import sympy as sp


def adj(a):
    return a.conj().T


def power(a, t):
    values, vectors = np.linalg.eigh(a)
    assert values.min() > 0
    return (vectors * np.exp(t * np.log(values))) @ adj(vectors)


def logarithm(a):
    values, vectors = np.linalg.eigh(a)
    assert values.min() > 0
    return (vectors * np.log(values)) @ adj(vectors)


def entropy(a):
    values = np.linalg.eigvalsh(a)
    assert values.min() > 0
    return float(-np.sum(values * np.log(values)))


def relative(a, b):
    return float(np.trace(a @ (logarithm(a) - logarithm(b))).real)


def trace_norm(a):
    return float(np.abs(np.linalg.eigvalsh(a)).sum())


def retained(a):
    size = a.shape[0] // 2
    return np.trace(a.reshape(2, size, 2, size), axis1=1, axis2=3)


def environmental_sum(a, b):
    """Direct sum the environments of two retained-qubit operators."""
    sa, sb = a.shape[0] // 2, b.shape[0] // 2
    out = np.zeros((2 * (sa + sb), 2 * (sa + sb)), complex)
    for i in range(2):
        for j in range(2):
            out[i*(sa+sb):i*(sa+sb)+sa,
                j*(sa+sb):j*(sa+sb)+sa] = a[i*sa:(i+1)*sa, j*sa:(j+1)*sa]
            out[i*(sa+sb)+sa:(i+1)*(sa+sb),
                j*(sa+sb)+sa:(j+1)*(sa+sb)] = b[i*sb:(i+1)*sb, j*sb:(j+1)*sb]
    return out


def near(a, b, tol=3e-12):
    err = float(np.linalg.norm(a-b))
    assert err < tol, err
    return err


cs = sp.Matrix([[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]]) / sp.sqrt(3)
ds = sp.diag(*[sp.Rational(i, 4) for i in [-3,-1,1,3]])
rs = sp.diag(sp.sqrt(7)/4, sp.sqrt(15)/4, sp.sqrt(15)/4, sp.sqrt(7)/4)
js = sp.diag(1,1,-1,-1)
ss = ds.row_join(rs*js).col_join((js*rs).row_join(-ds))
assert sp.simplify(cs * cs.T) == sp.eye(4)
assert ss * ss == sp.eye(8)
assert sp.trace(ss) == 0
print("Exact symbolic conference and involution identities: PASS")

q = np.diag([2/3, 1/3])
p = np.array([[3/5, 1/10], [1/10, 2/5]])
epsilon = 1/3
theta = 1/20
c = np.array(cs.evalf(), float)
d4, r4 = np.array(ds, float), np.array(rs.evalf(), float)
s8 = np.array(ss.evalf(), float)
k = np.kron(q, np.eye(4)/4)
h = k + epsilon*s8/8
near(retained(h),q)
rho0 = np.kron(p, np.diag([1/4, 3/4]))
sigma0 = np.kron(q, np.diag([3/5, 2/5]))
l0 = power(q, -1/2) @ p @ power(q, -1/2)
y0 = power(sigma0, 1/2) @ np.kron(l0, np.eye(2)) @ power(sigma0, 1/2)
delta0 = relative(rho0, sigma0)-relative(p, q)
score0 = trace_norm(rho0-y0)**2/delta0
assert 0 < score0 < 2
print(f"Toy seed score={score0:.14g}; below six, NOT a strict seed")

a = environmental_sum((1-theta)*rho0, theta*h)
b = environmental_sum((1-theta)*sigma0, theta*k)
ptheta = (1-theta)*p + theta*q
near(retained(a),ptheta)
near(retained(b),q)
chi = entropy(ptheta)-(1-theta)*entropy(p)-theta*entropy(q)
gap = (1-theta)*delta0+theta*relative(h,k)+chi
rad = np.sqrt((1/3)**2 + 2*epsilon*(1/3)*np.diag(d4) + epsilon**2)
expected_eigs = np.sort(np.concatenate([(1+rad)/8, (1-rad)/8]))
near(np.linalg.eigvalsh(h), expected_eigs)
near(relative(h,k), (expected_eigs*np.log(expected_eigs)).sum()
     - sum(x*np.log(x/4) for x in np.diag(q)))
dom = np.linalg.eigvalsh(power(b,-1/2) @ a @ power(b,-1/2))
moments = [0.25, 0.5, 1.5, 2.0, 1+0.7j]
target_moments = [np.trace(power(a,t) @ power(b,1-t)) for t in moments]
worst = 0

for d in [1,2,3,5]:
    omega = np.eye(d)/d
    # Deliberately simple test unitaries, with no expander assertion.
    v1 = np.diag(np.exp(2j*np.pi*np.arange(d)/max(d,1)))
    v2 = np.roll(np.eye(d), 1, axis=0)
    wd = np.zeros((4*d, 4*d), complex)
    for j, v in enumerate([np.eye(d), v1, v2, np.eye(d)]):
        wd[j*d:(j+1)*d, j*d:(j+1)*d] = v
    u = np.kron(c, np.eye(d)) @ wd
    dn, rn = np.kron(d4, np.eye(d)), np.kron(r4, np.eye(d))
    sn = np.block([[dn, rn@u], [adj(u)@rn, -adj(u)@dn@u]])
    wh = np.block([[np.eye(4*d), np.zeros((4*d,4*d))],
                   [np.zeros((4*d,4*d)), adj(u)@np.kron(np.array(js,float),np.eye(d))]])
    hard_sigma = np.kron(q, np.eye(4*d)/(4*d))
    hard_rho = hard_sigma+epsilon*sn/(8*d)
    rho = environmental_sum((1-theta)*np.kron(rho0,omega), theta*hard_rho)
    sigma = np.kron(b,omega)
    w = environmental_sum(np.eye(4*d), wh)
    errors = [near(sn@sn, np.eye(8*d)), near(retained(sn), np.zeros((2,2))),
              near(hard_rho, wh@np.kron(h,omega)@adj(wh)),
              near(rho, w@np.kron(a,omega)@adj(w)),
              near(w@sigma, sigma@w), near(retained(rho),ptheta),
              near(retained(sigma),q), near(relative(hard_rho,hard_sigma),relative(h,k)),
              near(relative(rho,sigma)-relative(ptheta,q),gap)]
    near(np.linalg.eigvalsh(d*rho), np.sort(np.repeat(np.linalg.eigvalsh(a), d)))
    near(np.linalg.eigvalsh(d*sigma), np.sort(np.repeat(np.linalg.eigvalsh(b), d)))
    near(np.linalg.eigvalsh(power(sigma,-1/2)@rho@power(sigma,-1/2)),
         np.sort(np.repeat(dom,d)))
    for t, target in zip(moments,target_moments):
        errors.append(near(np.trace(power(rho,t)@power(sigma,1-t)),target))
    l = power(q,-1/2)@ptheta@power(q,-1/2)
    y = power(sigma,1/2)@np.kron(l,np.eye(6*d))@power(sigma,1/2)
    expected_y = environmental_sum(
        (1-theta)*np.kron((1-theta)*y0+theta*sigma0,omega),
        theta*np.kron(ptheta,np.eye(4*d)/(4*d)))
    errors.append(near(y,expected_y))
    assert trace_norm(rho-y) >= trace_norm(rho0-y0)-4*theta-1e-12
    worst = max(worst,*errors)
    score = trace_norm(rho-y)**2/gap
    assert score < 6
    print(f"d={d}: gap={gap:.14g}, score={score:.10g}, tensor/marginal/modular identities PASS")

print(f"Largest displayed identity discrepancy: {worst:.3g}")
print("PASS. Algebra checks only; no numerical strict seed or numerical expander claim.")
