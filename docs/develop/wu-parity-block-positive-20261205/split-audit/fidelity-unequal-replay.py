#!/usr/bin/env python3
"""Independent signed-matrix replay; no imports of author or other audit code.

Run: PYTHONDONTWRITEBYTECODE=1 python3 fidelity-unequal-replay.py
The algebraic proof of the global minimum is in fidelity-unequal-audit.txt.
This program verifies its physical reduction and exact strict switch.
"""
import json
from pathlib import Path

import sympy as S


def check_zero(expr):
    assert S.simplify(S.expand(expr)) == 0, expr


def tr(a):
    return S.trace(a)


I2, Z = S.eye(2), S.diag(1, -1)
e = S.Matrix([[0, 1], [0, 0]])
Jw, Jc = S.kronecker_product(e, I2), S.kronecker_product(Z, e)
checks = {}


def parity_power(s, d, x, y, hx, hy):
    return S.Matrix([
        [s+d*x, 0, 0, d*hx],
        [0, s+d*y, d*hy, 0],
        [0, d*hy, s-d*y, 0],
        [d*hx, 0, 0, s-d*x],
    ])/2


def symbolic_signed_traces():
    sr, sb, dr, db = S.symbols('sr sb dr db', real=True)
    x, y, hx, hy, c, q = S.symbols('x y hx hy c q', real=True)
    Rr = parity_power(sr, dr, x, y, hx, hy)
    Rb = parity_power(sb, db, x, y, hx, hy)
    H, P = db*sr-sb*dr, dr*db
    Bw_b = sr*sb/2-P*x*y/2+H*(x+y)/4
    Bw_r = sr*sb/2-P*x*y/2-H*(x+y)/4
    Bc_b = sr*sb/2+P*x*y/2+H*(x-y)/4
    Bc_r = sr*sb/2+P*x*y/2-H*(x-y)/4
    check_zero(tr(Rb*Jw*Rr*Jw.T)-Bw_b)
    check_zero(tr(Rr*Jw*Rb*Jw.T)-Bw_r)
    check_zero(tr(Rb*Jc*Rr*Jc.T)-Bc_b)
    check_zero(tr(Rr*Jc*Rb*Jc.T)-Bc_r)
    O = S.Matrix([[c, -q], [q, c]])
    U = S.kronecker_product(I2, O)
    pull = U.T*Jc*U
    # The TT trace is sr*sb+dr*db=1 for the physical common spectrum.
    expected_b = c*c*q*q*(sr*sb+P) + c**4*Bc_b+q**4*Bc_r \
        + c*c*q*q*P*hx*hy
    expected_r = c*c*q*q*(sr*sb+P) + c**4*Bc_r+q**4*Bc_b \
        + c*c*q*q*P*hx*hy
    for left, right in [(tr(Rb*pull*Rr*pull.T), expected_b),
                        (tr(Rr*pull*Rb*pull.T), expected_r)]:
        check_zero(S.expand(left-right).subs(hx**2, 1-x**2).subs(hy**2, 1-y**2))
    ze, ze_bar, zo, zo_bar = S.symbols('ze ze_bar zo zo_bar')

    def complex_power(s, d):
        return S.Matrix([
            [s+d*x, 0, 0, d*hx*ze],
            [0, s+d*y, d*hy*zo, 0],
            [0, d*hy*zo_bar, s-d*y, 0],
            [d*hx*ze_bar, 0, 0, s-d*x],
        ])/2

    kappa = tr(complex_power(sr, dr)*Jc*complex_power(sb, db)*Jc)
    check_zero(kappa+dr*db*hx*hy*ze_bar*zo/2)
    # For unit phases, choose the cold azimuth so exp(2i phi)*ze_bar*zo=1.
    # Then both directed cross terms attain the same favorable real part.
    checks['complex_phase_kappa_and_simultaneous_alignment'] = True
    checks['general_signed_power_trace_identities'] = True


def symbolic_objective():
    kw, kc, aw, ac, C0, sr, sb, dr, db, gap = S.symbols(
        'kw kc aw ac C0 sr sb dr db gap', real=True)
    v, x, y, hprod = S.symbols('v x y hprod', real=True)
    gw, gc, Tw, Tc, Pw, Pc, Qw, Qc, abw, abc, alpha, Dent = S.symbols(
        'gw gc Tw Tc Pw Pc Qw Qc abw abc alpha Dent', real=True)
    P, H = dr*db, db*sr-sb*dr
    zw, zc = S.Rational(1, 2)+gap*(x+y)/2, \
        S.Rational(1, 2)+gap*(1-2*v)*(x-y)/2
    Wb, Wr = sr*sb/2-P*x*y/2+H*(x+y)/4, sr*sb/2-P*x*y/2-H*(x+y)/4
    base = sr*sb/2+v*(1-v)*P+P*((1-v)**2+v*v)*x*y/2+P*v*(1-v)*hprod
    Cb, Cr = base+H*(1-2*v)*(x-y)/4, base-H*(1-2*v)*(x-y)/4
    direct = gw*(1+(Tw-1)*zw-Pw*Wb-Qw*Wr) \
        + gc*(1+(Tc-1)*zc-Pc*Cb-Qc*Cr) \
        - alpha*Dent-abw*(zw-S.Rational(1, 2))-abc*(zc-S.Rational(1, 2))
    c0 = gw*(1+Tw-(Pw+Qw)*sr*sb)/2 \
        + gc*(1+Tc-(Pc+Qc)*sr*sb)/2-alpha*Dent
    aw0 = (gw*(Tw-1)-abw)*gap/2-gw*(Pw-Qw)*H/4
    ac0 = (gc*(Tc-1)-abc)*gap/2-gc*(Pc-Qc)*H/4
    kw0, kc0 = gw*(Pw+Qw)*P/4, gc*(Pc+Qc)*P/4
    L = 4*kc0*v*(1-v)
    reduced = c0-L+(aw0+ac0*(1-2*v))*x+(aw0-ac0*(1-2*v))*y \
        +(2*(kw0-kc0)+L)*x*y-L*hprod
    check_zero(direct-reduced)
    z2, s2, u2, w2 = S.symbols('z2 s2 u2 w2', real=True)
    L0 = kc*(1-w2)
    quad = -L0+(2*(kw-kc)+L0)*(z2-s2)-L0*(1-z2-s2)
    target = -2*kc+2*kw*z2+2*kc*u2-2*(kw-kc)*s2
    check_zero((quad-target).subs(u2, w2*(1-z2)))
    checks['physical_deficit_coefficients_and_transformed_quadratic'] = True


def exact_switch():
    tw, tc = S.Rational(5, 4), S.Rational(25, 16)
    ab_c = S.Rational(9, 4)*(tc**2-1)/(tc**2+tc+1)
    ab_w = ab_c/2
    gam = lambda t: S.Rational(9, 4)/(1+t**3)
    coeff = lambda t, ab: (
        S.factor((gam(t)*(t**3-1)-ab)*S.Rational(7, 36)
                 - gam(t)*(t**2-t)*S.Rational(1, 18)),
        S.factor(gam(t)*(t**2+t)/24),
    )
    aw, kw = coeff(tw, ab_w)
    ac, kc = coeff(tc, ab_c)
    assert 0 < aw < 2*kw and 0 < ac < 2*kc
    x, w = -aw/(2*kw), -ac/(2*kc)
    h = S.sqrt(1-x*x)
    # Scaled positive powers: actual rho^r=Rr/18^(1/3), rho^b=Rb/18^(2/3).
    seed_r = parity_power(3, 1, x, x, h, h)
    seed_b = parity_power(5, 3, x, x, h, h)
    had = S.Matrix([[1, 1], [1, -1]])/S.sqrt(2)
    Uh = S.kronecker_product(I2, had)
    A_r, A_b = Uh*seed_r*Uh.T, Uh*seed_b*Uh.T
    root = S.sqrt(1-w*w)
    V = S.Matrix([[w, root], [root, -w]])
    # I_w/2 tensor a cold qubit, with eigenvalues (2lambda,2mu) on that qubit.
    B_r = S.kronecker_product(I2, (3*I2+V)/2)
    B_b = S.kronecker_product(I2, (5*I2+3*V)/2)

    def evaluate(Rr, Rb):
        rho = S.simplify(Rr**3/18)
        assert S.simplify(Rr*Rb/18-rho) == S.zeros(4)
        check_zero(tr(rho)-1)
        zw, zc = rho[0, 0]+rho[1, 1], rho[0, 0]+rho[2, 2]
        traces, energies = {}, []
        for name, t, jump, occ in [('warm', tw, Jw, zw), ('cold', tc, Jc, zc)]:
            Tb = S.simplify(tr(Rb*jump*Rr*jump.T)/18)
            Tr = S.simplify(tr(Rr*jump*Rb*jump.T)/18)
            traces[name] = [Tb, Tr]
            energies.append(S.factor(gam(t)*(1+(t**3-1)*occ-t**2*Tb-t*Tr)))
        # Fixed entropy and Gibbs normalizer cancel between these two states.
        alpha_times_varying_entropy = ab_w*(zw-S.Rational(1, 2)) \
            + ab_c*(zc-S.Rational(1, 2))
        remainder = S.factor(sum(energies)-alpha_times_varying_entropy)
        return rho, zw, zc, traces, energies, remainder

    A, B = evaluate(A_r, A_b), evaluate(B_r, B_b)
    C0_energy = sum(gam(t)*(1+t**3-(t*t+t)*S.Rational(5, 6))/2 for t in [tw, tc])
    M_A = S.factor(C0_energy-2*kc-aw*aw/(2*kw))
    M_B = S.factor(C0_energy-2*kw-ac*ac/(2*kc))
    check_zero(A[-1]-M_A)
    check_zero(B[-1]-M_B)
    direct_gap = S.factor(A[-1]-B[-1])
    expected_gap = S.Rational(17548955556191, 242617977987840)
    assert direct_gap == expected_gap and direct_gap > 0
    unsigned_cold = S.kronecker_product(I2, e)
    unsigned_Tb = S.factor(tr(A_b*unsigned_cold*A_r*unsigned_cold.T)/18)
    assert unsigned_Tb != S.Rational(1, 2)
    alpha = S.Rational(369, 3416)/S.log(tw)
    D0 = S.Rational(8, 9)*S.log(S.Rational(4, 9)) \
        + S.log(S.Rational(1, 18))/9 \
        + S.log(1+tw**3)+S.log(1+tc**3)-S.Rational(9, 2)*S.log(tw)

    # Exact genuinely complex, nonoptimal-azimuth physical state; integer roots
    # and rational unitaries allow an exact lower-bound comparison.
    P = S.zeros(4)
    P[0, 0], P[3, 3], P[0, 3], P[3, 0] = S.Rational(4, 5), S.Rational(1, 5), 2*S.I/5, -2*S.I/5
    P[1, 1], P[2, 2], P[1, 2], P[2, 1] = S.Rational(9, 25), S.Rational(16, 25), S.Rational(12, 25), S.Rational(12, 25)
    assert P*P == P and P.H == P
    Oc = S.Matrix([[S.Rational(3, 5), 4*S.I/5], [4*S.I/5, S.Rational(3, 5)]])
    Uc = S.kronecker_product(I2, Oc)
    Rr, Rb = Uc*(S.eye(4)+P)*Uc.H, Uc*(S.eye(4)+3*P)*Uc.H
    # evaluate uses jump.T (the jumps are real), not an incorrect transpose of rho.
    C = evaluate(Rr, Rb)
    assert S.factor(C[-1]-M_B) >= 0
    checks['exact_complex_density_with_signed_jump'] = True
    checks['strict_branch_switch_from_direct_4_by_4_matrices'] = True
    return {
        'p': 3, 'lambda': '4/9', 'mu': '1/18',
        't_w': str(tw), 't_c': str(tc),
        'alpha_beta_w': str(ab_w), 'alpha_beta_c': str(ab_c),
        'a_w': str(aw), 'k_w': str(kw), 'a_c': str(ac), 'k_c': str(kc),
        'warm_branch_x': str(x), 'cold_branch_w': str(w),
        'G': str(-direct_gap), 'hadamard_minus_cold_branch': str(direct_gap),
        'gap_decimal': str(S.N(direct_gap, 40)),
        'hadamard_occupations': [str(A[1]), str(A[2])],
        'cold_branch_occupations': [str(B[1]), str(B[2])],
        'hadamard_direct_traces_b_then_r': {k: list(map(str, v)) for k, v in A[3].items()},
        'cold_branch_direct_traces_b_then_r': {k: list(map(str, v)) for k, v in B[3].items()},
        'hadamard_direct_energies_w_then_c': list(map(str, A[4])),
        'cold_branch_direct_energies_w_then_c': list(map(str, B[4])),
        'hadamard_value_minus_common_entropy_constant': str(A[-1]),
        'cold_branch_value_minus_common_entropy_constant': str(B[-1]),
        'complex_sample_value_minus_common_entropy_constant': str(C[-1]),
        'unsigned_cold_trace_b_for_hadamard_state': str(unsigned_Tb),
        'alpha_exact': str(alpha), 'joint_Gibbs_entropy_constant_D0': str(D0),
        'hadamard_actual_deficit_decimal_diagnostic': str(S.N(A[-1]-alpha*D0, 40)),
        'cold_branch_actual_deficit_decimal_diagnostic': str(S.N(B[-1]-alpha*D0, 40)),
    }


symbolic_signed_traces()
symbolic_objective()
switch = exact_switch()
result = {'checks': checks, 'strict_switch': switch, 'all_assertions_passed': True}
out = Path(__file__).with_name('fidelity-unequal-replay-output.json')
out.write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result, indent=2))
