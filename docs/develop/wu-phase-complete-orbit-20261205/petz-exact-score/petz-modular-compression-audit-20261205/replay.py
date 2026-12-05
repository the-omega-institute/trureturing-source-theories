"""Independent finite algebra checks, not a strict seed or expander certificate."""
from pathlib import Path
import contextlib
import io
import runpy
import numpy as np


def adj(x):
    return x.conj().T


def power(x, t):
    v, u = np.linalg.eigh(x)
    assert v.min() > 0
    return (u * v ** t) @ adj(u)


def inverse_root(x):
    v, u = np.linalg.eigh(x)
    mask = v > 1e-12
    return (u[:, mask] * v[mask] ** (-0.5)) @ adj(u[:, mask]), u[:, mask] @ adj(u[:, mask])


def logm(x):
    v, u = np.linalg.eigh(x)
    assert v.min() > 0
    return (u * np.log(v)) @ adj(u)


def rel(x, y):
    return float(np.trace(x @ (logm(x) - logm(y))).real)


def norm1(x):
    return float(np.linalg.svd(x, compute_uv=False).sum())


def marginal(x):
    e = x.shape[0] // 2
    return np.einsum('iaja->ij', x.reshape(2, e, 2, e))


def esum(x, y):
    ex, ey = x.shape[0] // 2, y.shape[0] // 2
    out = np.zeros((2, ex+ey, 2, ex+ey), complex)
    out[:, :ex, :, :ex] = x.reshape(2, ex, 2, ex)
    out[:, ex:, :, ex:] = y.reshape(2, ey, 2, ey)
    return out.reshape(2*(ex+ey), 2*(ex+ey))


worst = 0.0


def near(x, y, tol=2e-10):
    global worst
    error = float(np.linalg.norm(np.asarray(x)-np.asarray(y)))
    worst = max(worst, error)
    assert error < tol, error


def unitary(n, rng):
    return np.linalg.qr(rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)))[0]


def state(n, rng):
    z = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n))
    z = z @ adj(z)+np.eye(n)
    return z/np.trace(z)


def law_entries(x, y):
    a, u = np.linalg.eigh(x)
    b, v = np.linalg.eigh(y)
    return (a[:, None]/b[None, :]).ravel(), (a[:, None]*np.abs(adj(u)@v)**2).ravel()


def atom_weights(x, y, atoms):
    values, weights = law_entries(x, y)
    out = np.zeros(len(atoms))
    for value, weight in zip(values, weights):
        j = np.argmin(np.abs(atoms-value))
        assert abs(atoms[j]-value) < 2e-9
        out[j] += weight
    return out


def benchmark(x, y):
    p, q = marginal(x), marginal(y)
    l = power(q, -0.5) @ p @ power(q, -0.5)
    root = power(y, 0.5)
    return root @ np.kron(l, np.eye(x.shape[0]//2)) @ root


def forward(kraus, x):
    return sum(k @ x @ adj(k) for k in kraus)


def decoder_kraus(kraus, sigma):
    encoded = forward(kraus, sigma)
    inv, support = inverse_root(encoded)
    root = power(sigma, 0.5)
    reverse = [root @ adj(k) @ inv for k in kraus]
    # Explicit Kraus completion, including the singular encoded-reference case.
    a, u = np.linalg.eigh(sigma)
    v, w = np.linalg.eigh(np.eye(encoded.shape[0])-support)
    for j in np.flatnonzero(v > 0.5):
        for i in range(len(a)):
            reverse.append(np.sqrt(a[i])*np.outer(u[:, i], w[:, j].conj()))
    near(sum(adj(k)@k for k in reverse), np.eye(encoded.shape[0]))
    return reverse, encoded, support


print('Supplied replay (unmodified; algebra only):')
captured = io.StringIO()
with contextlib.redirect_stdout(captured):
    runpy.run_path(str(Path(__file__).resolve().parent.parent/'petz-strict-excess-worker-20261205/check.py'))
print(captured.getvalue(), end='')

print('\nIndependent replay with a correlated, noncommuting reference core:')
rng = np.random.default_rng(20261205)
rho0, sigma0 = state(4, rng), state(4, rng)
_, v = np.linalg.eigh(marginal(sigma0))
rot = np.kron(adj(v), np.eye(2))
rho0, sigma0 = rot @ rho0 @ adj(rot), rot @ sigma0 @ adj(rot)
p0, q = marginal(rho0), marginal(sigma0)
near(q, np.diag(np.diag(q)))
assert norm1(sigma0 @ rho0-rho0 @ sigma0) > 1e-3
eps, theta = float(np.linalg.eigvalsh(q).min()), 0.07
d4 = np.diag([-0.75, -0.25, 0.25, 0.75])
r4 = np.diag(np.sqrt(1-np.diag(d4)**2))
j4 = np.diag([1, 1, -1, -1])
c = np.array([[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]])/np.sqrt(3)
kcore = np.kron(q, np.eye(4)/4)
h = kcore+eps*np.block([[d4,r4@j4],[j4@r4,-d4]])/8
a, b = esum((1-theta)*rho0, theta*h), esum((1-theta)*sigma0, theta*kcore)
p = (1-theta)*p0+theta*q
loss = rel(a,b)-rel(p,q)
atoms0, _ = law_entries(a,b)
atoms = []
for x in sorted(atoms0):
    if not atoms or abs(x-atoms[-1]) > 1e-10:
        atoms.append(x)
atoms = np.asarray(atoms)
weights = atom_weights(a,b,atoms)
near(weights.sum(), 1)
near(np.dot(weights,np.log(atoms)),rel(a,b))
for d in [1, 3]:
    n, env = 4*d, 6*d
    vd = np.zeros((n,n),complex)
    for j,vj in enumerate([np.eye(d),unitary(d,rng),unitary(d,rng),np.eye(d)]):
        vd[j*d:(j+1)*d,j*d:(j+1)*d] = vj
    u = np.kron(c,np.eye(d)) @ vd
    dn, rn = np.kron(d4,np.eye(d)), np.kron(r4,np.eye(d))
    sn = np.block([[dn,rn@u],[adj(u)@rn,-adj(u)@dn@u]])
    wh = np.zeros((2*n,2*n),complex)
    wh[:n,:n],wh[n:,n:] = np.eye(n),adj(u)@np.kron(j4,np.eye(d))
    w = esum(np.eye(4*d),wh)
    easy = np.kron(a,np.eye(d)/d)
    sigma = np.kron(b,np.eye(d)/d)
    rho = w @ easy @ adj(w)
    near(w @ sigma,sigma @ w)
    near(marginal(rho),p)
    near(marginal(easy),p)
    near(marginal(sigma),q)
    near(rel(rho,sigma)-rel(p,q),loss)
    near(atom_weights(rho,sigma,atoms),weights)
    near(atom_weights(easy,sigma,atoms),weights)
    # Full operator eigenvalue multisets include d^2 repetitions.
    ratios,_ = law_entries(rho,sigma)
    near(np.sort(ratios),np.sort(np.repeat(atoms0,d*d)))
    # Retain the six-dimensional environmental core and discard the spectator.
    discard = []
    for j in range(d):
        ej = np.zeros((1,d)); ej[0,j] = 1
        discard.append(np.kron(np.eye(12),ej))
    near(forward(discard,easy),a)
    reverse,encoded,_ = decoder_kraus(discard,sigma)
    near(encoded,b)
    near(forward(reverse,a),easy)
    near(forward(reverse,b),sigma)
    x = state(12,rng)
    near(forward(reverse,x),np.kron(x,np.eye(d)/d))
    # Random environment encoder with a deliberately unused fourth output row.
    out, anc = 3, (env+2)//3
    iso = unitary(out*anc,rng)[:,:env].reshape(out,anc,env)
    ek = []
    for j in range(anc):
        z = np.zeros((out+1,env),complex); z[:out,:] = iso[:,j,:]
        ek.append(np.kron(np.eye(2),z))
    near(sum(adj(k)@k for k in ek),np.eye(2*env))
    rt = forward(ek,rho)
    reverse,st,support = decoder_kraus(ek,sigma)
    assert np.linalg.matrix_rank(st,tol=1e-10) == 6 < st.shape[0]
    near(marginal(rt),p)
    near(marginal(st),q)
    near(forward(reverse,st),sigma)
    l = power(q,-0.5) @ p @ power(q,-0.5)
    vals,vecs = np.linalg.eigh(st)
    root = (vecs*np.sqrt(np.maximum(vals,0))) @ adj(vecs)
    yt = root @ np.kron(l,np.eye(out+1)) @ root
    near(forward(reverse,yt),benchmark(rho,sigma))
    # Relative entropy evaluated on the actual output support.
    _,basis = np.linalg.eigh(st)
    basis = basis[:,np.linalg.eigvalsh(st)>1e-12]
    loss_t = rel(adj(basis)@rt@basis,adj(basis)@st@basis)-rel(p,q)
    assert -1e-10 <= loss_t <= loss+1e-10
    source_error = norm1(rho-forward(reverse,rt))
    contrast = norm1(rho-sigma)-norm1(rt-st)
    assert source_error >= contrast-1e-10
    # Unconditional hard/easy twin, including identical exact score.
    hs = np.kron(kcore,np.eye(d)/d)
    he = np.kron(h,np.eye(d)/d)
    hh = wh @ he @ adj(wh)
    near(marginal(hh),q)
    near(benchmark(hh,hs),hs)
    near(norm1(hh-hs),eps)
    near(norm1(he-hs),eps)
    near(rel(hh,hs),rel(h,kcore))
    assert eps*eps/rel(h,kcore) <= 2+1e-10
    print(f'd={d}: complete weighted law, full spectral multiplicities, true loss, '
          'exact twin recovery and singular-reference completed decoder PASS')

print(f'Largest independent discrepancy: {worst:.3g}')
print('PASS. Random unitaries are NOT certified expanders; no >6 seed is asserted.')
