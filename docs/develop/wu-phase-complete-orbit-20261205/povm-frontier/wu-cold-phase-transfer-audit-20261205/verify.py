"""Independent exact identities and small matrix checks; no repository writes."""
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as sp


def exact_checks():
    b, e, u, t = sp.symbols("b e u t", positive=True)
    a = 1 - b
    g = b - e
    s = e + g * u
    A = 2 * a * (1 - e) / (1 - s) - 1
    D = 1 - 2 * b * e / s
    K = 4 * g**2 * u * (1 - u) / (s * (1 - s))
    q = (A + (D - A) * t)**2 + K * t * (1 - t)
    H = a * b * u + e * (1 - e) * (1 - u)
    mu = K - (D - A)**2
    qp1 = 2 * D * (D - A) - K
    identities = {
        "physical_mu": mu - 4 * u * (1 - u) * g**2 * H / (s**2 * (1 - s)**2),
        "physical_vertex": D**2 + qp1**2 / (4 * mu) - (1 - 4 * a * b * e * (1 - e) / H),
        "physical_qprime1": qp1 + 8 * b * e * u * (1 - u) * g**2 / (s**2 * (1 - s)),
        "pure_limit_q": q.subs(e, 0) - (1 - (1 - A.subs(e, 0)**2) * (1 - t)**2),
        "equatorial_radius": (2 * (a + g * u) - 1)**2 + 4 * g**2 * u * (1 - u)
                              - ((a - b)**2 + 4 * (a * b - e * (1 - e)) * u),
    }
    B, x, z = sp.symbols("B x z", real=True)
    rad = (1 + B * z)**2 - x * (1 - z**2)
    identities["fidelity_curvature_numerator"] = (
        sp.diff(rad, z, 2) * rad / 2 - sp.diff(rad, z)**2 / 4 - x * (1 - B**2 - x)
    )
    result = {name: str(sp.factor(expr)) for name, expr in identities.items()}
    assert all(v == "0" for v in result.values()), result
    return result


def root(A):
    vals, vecs = np.linalg.eigh((A + A.conj().T) / 2)
    assert vals.min() > -2e-12
    return (vecs * np.sqrt(np.maximum(vals, 0))) @ vecs.conj().T


def fidelity(A, B):
    return float(np.linalg.svd(root(A) @ root(B), compute_uv=False).sum())


def entropy(A):
    vals = np.linalg.eigvalsh(A)
    return float(-sum(v * np.log(v) for v in vals if v > 0))


def logmat(A):
    vals, vecs = np.linalg.eigh(A)
    assert vals.min() > 0
    return (vecs * np.log(vals)) @ vecs.conj().T


def relative_entropy(A, B):
    return float(np.trace(A @ (logmat(A) - logmat(B))).real)


def trace_norm(A):
    return float(np.linalg.svd(A, compute_uv=False).sum())


def sld(A, derivative):
    vals, vecs = np.linalg.eigh(A)
    transformed = vecs.conj().T @ derivative @ vecs
    return float(np.sum(2 * abs(transformed)**2 / (vals[:, None] + vals[None, :])).real)


def physical(a, u, e, phi):
    b = 1 - a
    g = b - e
    rho = np.diag([a * (1 - e), a * e + g * u,
                   b * (1 - e) - g * u, b * e]).astype(complex)
    rho[1, 2] = g * np.sqrt(u * (1 - u)) * np.exp(1j * phi)
    rho[2, 1] = rho[1, 2].conjugate()
    return rho


def derivative(rho):
    out = np.zeros_like(rho)
    out[1, 2] = 1j * rho[1, 2]
    out[2, 1] = out[1, 2].conjugate()
    return out


def encode(rho, effects, dw=2, dc=2):
    tensor = rho.reshape(dw, dc, dw, dc)
    return [np.einsum("acbd,dc->ab", tensor, M) for M in effects]


def gamma(rho, dw=2, dc=2):
    return rho.reshape(dw, dc, dw, dc).transpose(0, 3, 2, 1).reshape(dw * dc, dw * dc)


def povm(rng, d, count, rank_one):
    rows = count if rank_one else count * d
    Z = rng.normal(size=(rows, d)) + 1j * rng.normal(size=(rows, d))
    Q, _ = np.linalg.qr(Z)
    chunks = [Q[i:i+1] for i in range(count)] if rank_one else np.split(Q, count)
    effects = [V.conj().T @ V for V in chunks]
    assert np.max(abs(sum(effects) - np.eye(d))) < 1e-12
    return effects


def copies_in_cut(rho, N):
    out = np.array([[1.0]], complex)
    for _ in range(N):
        out = np.kron(out, rho)
    axes = [2 * j for j in range(N)] + [2 * j + 1 for j in range(N)]
    return out.reshape([2] * (4 * N)).transpose(axes + [2 * N + j for j in axes]).reshape(4**N, 4**N)


def matrix_checks():
    rng = np.random.default_rng(20261205)
    eq = [np.array([[1, v], [v, 1]], complex) / 2 for v in [1, -1]]
    errors, margins = {}, []
    def close(label, observed, expected, tol=2e-9):
        err = abs(observed - expected)
        errors[label] = max(errors.get(label, 0), float(err))
        assert err < tol, (label, observed, expected, err)
    for a, u, e in [(0.75, .03, .03**3), (.5, .08, .08**3), (.2, .06, .06**3),
                    (.75, .08, .08), (.75, .2, .2), (.35, .3, .4)]:
        b = 1 - a
        phi, psi = .31, 2.14
        R, S = [physical(a, u, e, p) for p in [phi, psi]]
        c2 = (b - e)**2 * u * (1 - u)
        x = 4 * c2 * np.sin((phi - psi) / 2)**2
        m = b * (1 - e) + a * e
        w = a + (b - e) * u
        U, V = encode(R, eq), encode(S, eq)
        close("global_fidelity", fidelity(R, S), 1 - m + np.sqrt(m*m - x))
        close("equatorial_fidelity", sum(fidelity(P, Q) for P, Q in zip(U, V)), np.sqrt(1-x))
        close("unhalved_trace_residual", trace_norm(R-S), 2*np.sqrt(x))
        close("encoded_trace_residual", sum(trace_norm(P-Q) for P, Q in zip(U, V)), 2*np.sqrt(x))
        loss = x * np.log(b*(1-e)/(a*e)) / (b-e)
        close("actual_relative_entropy", relative_entropy(R, S), loss)
        gt = np.sqrt((2*w-1)**2 + 4*c2)
        ratio = np.log((1+gt)/(1-gt))/gt if gt > 1e-12 else 2
        close("encoded_relative_entropy", sum(relative_entropy(2*P, 2*Q)/2 for P, Q in zip(U,V)), x*ratio)
        close("global_sld", sld(R, derivative(R)), 4*c2/m)
        dU = encode(derivative(R), eq)
        close("equatorial_sld", sum(sld(P,Q) for P,Q in zip(U,dU)), 4*c2)
        qeq = (2*w-1)**2 + 4*c2
        hmin = entropy(2*U[0])
        close("conditional_entropy", hmin, entropy(np.diag([(1+np.sqrt(qeq))/2, (1-np.sqrt(qeq))/2])))
        tau = sum(encode(R, [np.eye(2)]))
        tauinvroot = np.linalg.inv(root(tau))
        returned = root(S) @ np.kron(tauinvroot @ tau @ tauinvroot, np.eye(2)) @ root(S)
        close("ordinary_petz_return", trace_norm(returned-S), 0)
        for j in range(16):
            M = povm(rng, 2, 5, bool(j % 2))
            RM, SM = encode(R,M), encode(S,M)
            measured_fidelity = sum(fidelity(P,Q) for P,Q in zip(RM,SM))
            average_entropy = sum(np.trace(P).real*entropy(P/np.trace(P).real) for P in RM)
            margins.append(float(measured_fidelity-np.sqrt(1-x)))
            assert measured_fidelity >= np.sqrt(1-x)-1e-10
            assert average_entropy >= hmin-1e-10
        # A non-product, classical-feedback cold policy on two copies.
        first = povm(rng,2,4,True)
        RF,SF = encode(R,first),encode(S,first)
        feedback_fidelity = 0
        for P,Q in zip(RF,SF):
            second = povm(rng,2,5,False)
            feedback_fidelity += fidelity(P,Q)*sum(fidelity(T,Z) for T,Z in zip(encode(R,second),encode(S,second)))
        assert feedback_fidelity >= (1-x)-1e-10
    joint = []
    for N in [2,3]:
        a,u,e = .75,.08,.08
        b=1-a
        R,S = [copies_in_cut(physical(a,u,e,p),N) for p in [.31,2.14]]
        d=2**N
        RG,SG=gamma(R,d,d),gamma(S,d,d)
        assert np.linalg.eigvalsh(RG).min()>0
        c2=(b-e)**2*u*(1-u)
        x=4*c2*np.sin((.31-2.14)/2)**2
        m=b*(1-e)+a*e
        fg=m+np.sqrt((1-m)**2-x)
        close("tensor_gamma_fidelity",fidelity(RG,SG),fg**N)
        for rank_one in [True,False]:
            M=povm(rng,d,d+2,rank_one)
            RM,SM=encode(R,M,d,d),encode(S,M,d,d)
            RGM=encode(RG,[P.T for P in M],d,d)
            SGM=encode(SG,[P.T for P in M],d,d)
            close("transpose_encoder_identity", max(np.max(abs(P-Q)) for P,Q in zip(RM,RGM)),0)
            close("transpose_encoder_identity", max(np.max(abs(P-Q)) for P,Q in zip(SM,SGM)),0)
            measured=sum(fidelity(P,Q) for P,Q in zip(RM,SM))
            assert measured>=fg**N-1e-10
            joint.append({"N":N,"rank_one":rank_one,"encoded_fidelity":measured,"PPT_lower_bound":float(fg**N)})
    return {"maximum_absolute_errors":errors,"random_single_copy_POVMs":96,
            "minimum_random_fidelity_margin":min(margins),"joint_tests":joint}


def asymptotic_checks():
    mp.mp.dps=80
    b=mp.mpf(1)/4
    a=1-b
    rows=[]
    limits={"copywise_cubic":(mp.exp(-2*b*b)-mp.exp(-2*b))**2/4,
            "joint_PPT_linear":(mp.exp(-2*b*b/(1-b))-mp.exp(-2*b))**2/4,
            "encoded_loss_coefficient":4*b*b*mp.log(a/b)/(a-b)}
    for power in [3,1]:
        for k in [2,4,6,8,12]:
            u=mp.mpf(10)**(-k)
            e=u**power
            N=10**k
            m=b*(1-e)+a*e
            c2=(b-e)**2*u*(1-u)
            x=4*c2
            fi=1-m+mp.sqrt(m*m-x)
            fo=mp.sqrt(1-x)
            fg=m+mp.sqrt((1-m)**2-x) if power==1 else None
            delta=x*mp.log(b*(1-e)/(a*e))/(b-e)
            w=a+(b-e)*u
            gt=mp.sqrt((2*w-1)**2+4*c2)
            dt=x*mp.log((1+gt)/(1-gt))/gt
            bound=((fo if power==3 else fg)**N-fi**N)**2/4
            rows.append({"epsilon_power":power,"u":mp.nstr(u,8),"N":N,
                         "F_input_power":mp.nstr(fi**N,20),
                         "F_lower_power":mp.nstr((fo if power==3 else fg)**N,20),
                         "reverse_error_lower_bound":mp.nstr(bound,20),
                         "Delta_over_u_log":mp.nstr(delta/(u*mp.log(1/u)),20),
                         "Delta_T_over_u":mp.nstr(dt/u,20),
                         "unhalved_residual_over_sqrt_u":mp.nstr(2*mp.sqrt(x/u),20)})
    return {"lambda":1,"b":"1/4","limits":{k:mp.nstr(v,35) for k,v in limits.items()},"rows":rows}


def main():
    base=Path(__file__).resolve().parent
    inputs=[base.parent/"wu-discord-frontier-20261205"/name for name in
            ["cold-phase-fidelity-transfer.txt","collapsing-exact-faithful-optimum.txt","x-state-all-povm.txt"]]
    inputs.append(Path("/Users/macstudio/omega/trureturing-source-theories/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md"))
    out={"source_sha256":{str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs},
         "exact_zero_identities":exact_checks(),"matrix_checks":matrix_checks(),"asymptotics":asymptotic_checks()}
    (base/"verification.json").write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(out,indent=2))


if __name__=="__main__":
    main()
