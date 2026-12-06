#!/usr/bin/env python3
"""Exact rational certificates plus labelled numerical physical illustrations.

No builds, networks, checkout writes or hidden coefficient proxies.
Run with Python >=3.12; mpmath is used only for the numerical illustration.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

assert sys.version_info >= (3, 12), sys.version


def exact_row(n):
    t = F(1, n)
    p = t**4 / (1 + t**4)
    q = t**2 / (1 + t**2)
    p0, q0 = 1-p, 1-q
    sA = p0*p
    sB = 2*t**4 / ((1+t**4)*(1+t**2)**2)
    H = p/q+p0/q0
    root_diag_00_sq = q0-sB
    root_diag_11_sq = q-sB
    assert 0 < p < q < F(1, 2)
    assert 0 < sB < q0*q
    assert root_diag_00_sq > 0 and root_diag_11_sq > 0
    assert root_diag_00_sq*root_diag_11_sq - sB**2 == q0*q-sB > 0
    assert root_diag_00_sq+root_diag_11_sq+2*sB == 1
    assert H*sB == 2*sA  # exact paired energy balance
    assert sA/(p0*p) == 1  # saturated positive-root budget
    assert sB/(q0*q) == 2*t**2/(1+t**4)
    assert p0*p0+sA == p0 and p*p+sA == p
    # The three entries of each density lie on |00>,|11>; environmental
    # partial trace kills its cross entry. These are the actual marginals.
    assert root_diag_00_sq+sB == q0
    assert root_diag_11_sq+sB == q
    L0, L1 = p0/q0, p/q
    assert L0 <= F(5,4) and L1 > 0
    assert sB <= 2*p
    recovered_rare = p+sB*(L0-L1)
    assert 0 < recovered_rare <= F(7,2)*p
    # e <= 2(1+sqrt(7/2))*sqrt(p) < 6sqrt(p), exactly:
    assert F(7,2) < 4
    score_below_six_certified = n >= 8
    if score_below_six_certified:
        assert p < F(1,4096)
        # Analytic input log 2 > 1/2 gives log(1/p)>12log2>6.
        # With Delta>=p log(1/p), e^2<36p, this is strict score < 6.
        assert 12*F(1,2) == 6
    return {
        'n': n,
        'p': str(p), 'q': str(q), 'sA': str(sA), 'sB': str(sB),
        'root_determinant_positive_certificate': str(q0*q-sB),
        'paired_u_squared': str(2*sA), 'paired_v_squared': str(H*sB),
        'source_root_coherence_fraction': '1',
        'reference_root_coherence_fraction': str(sB/(q0*q)),
        'recovered_rare_mass': str(recovered_rare),
        'supported_source_rank': 1, 'supported_reference_rank': 2,
        'true_score_below_six_by_analytic_certificate': score_below_six_certified,
    }


def exact_constants():
    # Small-w bound for a>=3/4,b>=1/4:
    assert (1+F(1,8))/(2*F(3,4)) == F(3,4)
    # kappa(3/4)=4sqrt(3)/7; the square is 48/49<1.
    assert F(48,49) < 1
    # Large-w bound: t>=33/8>4 and kappa(4)=4/5.
    assert F(1,4)*(1+32)/2 == F(33,8) > 4
    # Middle-w z>2/5: log2>1/2, sqrt32>5 imply k(log32)>25/62>2/5.
    assert 32 > 5**2
    assert F(25,62) > F(2,5)
    assert (1-F(2,5))/(1-F(2,5)/2) == F(3,4)
    # 4sqrt3/7 > 4/5 and >3/4, with all sides positive.
    assert F(48,49) > F(16,25)
    assert F(48,49) > F(9,16)
    # New boundary score coefficient: 8+8sqrt6/7 < 8+2sqrt2.
    assert F(64*6,49) < 8
    # eta <= (29/2)c^2 <=15c^2 <=3/5<1 for c<=1/5.
    assert F(29,2) < 15 and 15*F(1,5)**2 == F(3,5) < 1
    return {
        'new_boundary_score_coefficient': '8+8*sqrt(6)/7',
        'old_unrestricted_score_coefficient': '8+2*sqrt(2)',
        'strict_improvement_squared_radical_comparison': '384/49 < 8',
        'middle_window_log_certificate': 'log(2)>1/2; sqrt(32)>5; 25/62>2/5',
        'eta_bound': 'eta <= (29/2)*c^2 <= 15*c^2 <= 3/5',
        'all_checks_passed': True,
    }


def numerical_row(n):
    import mpmath as mp
    mp.mp.dps = 110
    t = mp.mpf(1)/n
    p, q = t**4/(1+t**4), t**2/(1+t**2)
    p0, q0 = 1-p, 1-q
    sA = p0*p
    sB = 2*t**4/((1+t**4)*(1+t**2)**2)
    psi = mp.matrix([mp.sqrt(p0),mp.sqrt(p)])
    X = psi*psi.T
    Y = mp.matrix([[mp.sqrt(q0-sB),-mp.sqrt(sB)],
                   [-mp.sqrt(sB),mp.sqrt(q-sB)]])
    B = Y*Y
    eigvals, eigvecs = mp.eigsy(B)
    logB = eigvecs*mp.diag([mp.log(v) for v in eigvals])*eigvecs.T
    joint_relative_entropy = -(psi.T*logB*psi)[0]
    retained_relative_entropy = p0*mp.log(p0/q0)+p*mp.log(p/q)
    Delta = joint_relative_entropy-retained_relative_entropy
    R = Y*mp.diag([p0/q0,p/q])*Y
    residual = X-R
    residual_eigs = mp.eigsy(residual,eigvals_only=True)
    e = sum(abs(v) for v in residual_eigs)
    h0, h1 = mp.sqrt(p/q), mp.sqrt(p0/q0)
    u2, v2 = 2*sA, (h0*h0+h1*h1)*sB
    r = mp.sqrt(sA*sB)*(h0+h1)
    theta = (h0+h1)/mp.sqrt(2*(h0*h0+h1*h1))
    Lp, Lq = mp.log(p0/p), mp.log(q0/q)

    def k(v):
        return (v/2)/mp.sinh(v/2) if v else mp.mpf(1)

    x, y, z = k(Lp), k(Lq), k(Lp-Lq)
    centered_endpoint = (1-x)**2*u2+(1-y)**2*v2+2*(1-x)*(1-y)*r
    centered_energy = (1-x*x)*u2+(1-y*y)*v2+2*(z-x*y)*r
    C00 = p0-mp.sqrt(q0-sB)*mp.sqrt(p0/q0)
    C11 = p-mp.sqrt(q-sB)*mp.sqrt(p/q)
    energy = C00*C00+C11*C11+u2+v2+2*z*r
    endpoint = C00*C00+C11*C11+u2+v2+2*r
    F0 = X-Y*mp.diag([mp.sqrt(p0/q0),mp.sqrt(p/q)])
    endpoint_direct = mp.fsum(v*v for v in F0)
    entropy = -p0*mp.log(p0)-p*mp.log(p)
    scale = mp.mpf('1e-90')
    assert Delta >= entropy-scale
    assert energy <= Delta+scale
    assert abs(endpoint-endpoint_direct) < scale
    assert abs(u2-v2) < scale
    assert abs(r-theta*mp.sqrt(u2*v2)) < scale
    assert abs(R[0,0]+R[1,1]-1) < scale
    assert e*e < 6*Delta
    return {key: mp.nstr(value,45) for key,value in {
        't': t, 'p':p, 'q':q, 'a':mp.mpf(1), 'b':sB/(q0*q),
        'x':x, 'y':y, 'z_minus':z, 'theta_minus':theta,
        'centered_endpoint_over_centered_energy':centered_endpoint/centered_energy,
        'centered_boundary_limit':1+1/mp.sqrt(2),
        'full_endpoint_over_logistic_energy':endpoint/energy,
        'full_endpoint_boundary_limit':(5+2*mp.sqrt(2))/5,
        'logistic_energy_over_p':energy/p,
        'endpoint_squared_over_p':endpoint/p,
        'actual_error_squared_over_p':e*e/p,
        'actual_error_squared_over_p_limit':4*(3+2*mp.sqrt(2)),
        'true_loss':Delta, 'binary_entropy_lower_bound':entropy,
        'true_score':e*e/Delta, 'analytic_score_upper_bound':36/mp.log(1/p),
    }.items()}


def main():
    result = {
        'kind':'analytic-proof-with-exact-rational-certificates',
        'python':sys.version.split()[0],
        'exact_constants':exact_constants(),
        'exact_family_rows':[exact_row(n) for n in (2,4,8,16,64,256)],
        'exact_general_family_identities':{
            'marginals':'Tr_E(A)=diag(1-p,p); Tr_E(Y^2)=diag(1-q,q)',
            'support':'A and B live on span{|00>,|11>}; B is positive definite there',
            'paired_CS':'r=(h0+h1)*sqrt(sA*sB)=theta*u*v',
            'balance':'(p/q+(1-p)/(1-q))*sB=2*(1-p)*p',
            'source_coherence':'a=1',
            'reference_coherence':'b=2*t^2/(1+t^4)',
            'true_loss_obstruction':'Delta>=H_bin(p)>=p*log(1/p)',
            'source_rank_extension':'tensor common tau of rank r; all scalars invariant',
        },
        'numerical_illustrations':{
            'status':'mpmath 110-digit evaluations; not certified log intervals',
            'rows':[numerical_row(n) for n in (8,32,256,4096,65536)],
        },
        'checks':{
            'exact_rational_checks':'passed',
            'numerical_physical_consistency_checks':'passed',
            'Lean_build':'not run (user prohibition)',
            'kernel_acceptance':'not claimed',
        },
    }
    path = Path(__file__).with_name('replay.json')
    path.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps({'exact_replay':'passed','numerical_illustrations':'passed',
                      'output':str(path),'exact_rows':6,'numerical_rows':5}))


if __name__ == '__main__':
    main()
