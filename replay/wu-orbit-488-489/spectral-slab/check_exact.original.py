#!/usr/bin/env python3
"""Exact audit of the near-spectrum extension, not the separate orbit proof.

Standard library only; no compiler, network, imported author checker, or writes.
Run: python3 -B check_exact.py > exact-output.json
The uniform fixed-spectrum Hessian and geometric localization are stated inputs.
"""

from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
THEORY = Path('/Users/macstudio/omega/trureturing-source-theories')
MANUSCRIPTS = THEORY / 'docs/develop/theory/ContextualSpacetimeQuantum'
PREFIX = 'WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_'
checks = {}
values = {}


def verify(name, condition):
    assert condition, name
    checks[name] = True


def record(name, value):
    values[name] = str(value)
    return value


delta, eps = F(1, 10**15), F(1, 10**9)
x0 = (F(2), F(1), F(1, 8), F(1, 16))
T0 = sum(x**3 for x in x0)
alpha_log2 = F(255, 1456)
f = (3 * alpha_log2, 12 * alpha_log2)
verify('original_mass', T0 == F(36873, 4096))
verify('original_field_prices', f == (F(765, 1456), F(765, 364)))
verify('root_box_contains_full_segment', min(x0)-delta > F(1, 32) and max(x0)+delta < 3)

# log(2) = integral_1^2 1/t dt lies strictly between 1/2 and 1.
verify('alpha_less_than_one_from_log2_gt_half', 2*alpha_log2 < 1)
verify('spectral_log_bound', F(1, 32)**3 / (4*3**3) > F(1, 2**22))
verify('gibbs_log_bound', F(1, 9*4097) > F(1, 2**16))


def g(t, r, s):
    return F(9, 4*(1+t**3))*(t*r-s)**2*(t*r+s)


coefficient_sums = [F(9*(t**3+t*t+t+1), 4*(1+t**3)) for t in (2, 16)]
verify('each_energy_absolute_coefficient_sum_lt_9_over_2', all(a < F(9, 2) for a in coefficient_sums))
verify('cubic_monomial_lipschitz_27', 3*3**2 == 27)
record('energy_lipschitz_majorant', F(486))
record('entropy_lipschitz_majorant', F(4*27*(22+16)))
record('total_lipschitz_majorant', F(486+4*27*38))
verify('total_lipschitz_lt_4600', 486+4*27*38 < 4600)
verify('both_field_prices_lt_3', all(a < 3 for a in f))
verify('cost_lipschitz_lt_203', F(9, 2)*27+3*27 < 203)

maxcost = []
for t, field in zip((2, 16), f):
    c = [g(t, r, s)-field*r**3 for r in x0 for s in x0]
    maxcost.append(max(map(abs, c)))
record('base_warm_cost_max', maxcost[0])
record('base_cold_cost_max', maxcost[1])
record('base_sum_cost_max', sum(maxcost))
verify('perturbed_sum_cost_max_lt_13', sum(maxcost)+406*delta < 13)

# The literal IX.484.3 floor is in unnormalized Phi, not Delta.
eta = F(5570488584079, 39093744435200000000000000000)
beta = -F(1796260114171642670007, 4002222325104640000000000000000)
B0 = record('base_dual_budget', 5*eta-beta)
B = record('perturbed_dual_budget', B0+4600*delta)
Bmax = F(23, 50*10**9)
record('budget_ceiling', Bmax)
record('budget_ceiling_margin', Bmax-B)
verify('perturbed_budget_lt_ceiling', B < Bmax)
verify('floor_uses_correct_T', (beta-5*eta)/T0 == -F(7359289369922495097461687, 147609972588454871040000000000000000))

# Retain the fixed-orbit localization interface in the supplied brief.
verify('warm_defect_lt_eps', 2*Bmax/F(17, 10) < eps)
qcut, s0 = F(1, 14000), F(37, 2**20)
record('cold_occupation_margin', F(9, 25)*(qcut-s0)**2-Bmax)
verify('cold_occupation_lt_1_over_14000', qcut > s0 and F(9, 25)*(qcut-s0)**2 > Bmax)
verify('warm_swap_initial_lt_1_over_1000', 1900*Bmax+14*eps < F(1, 1000)**2)
verify('P23_price_gt_1_over_31000', F(32444341862046, 10**18) > F(1, 31000))
pbound = record('warm_swap_upper_bound', (31000*Bmax+28*eps+F(4, 9000**2))/((2-F(16, 118**2))*F(999, 1000)))
pmax = F(72, 10**7)
verify('warm_swap_lt_7_point_2_e_minus_6', pbound < pmax)

# Eliminate square roots by sign-safe squaring.
amp_rhs = F(1, 18000)-2*eps
verify('cold_amplitude_error_lt_1_over_9000', amp_rhs > 0 and 3*eps < amp_rhs**2)
polar_cross_allowance = F(1, 4)-eps
verify('offblock_bound_p_plus_5eps', polar_cross_allowance > 0 and pmax < polar_cross_allowance**2)
kmax = F(1, 365)
sin_lower = kmax-kmax**3/6
record('sine_radius_margin', sin_lower**2-pmax-5*eps)
verify('kappa_lt_1_over_365', pmax+5*eps < sin_lower**2)
column_allowance = F(1, 18000)-kmax**2
verify('block_column_comparison_lt_1_over_18000', column_allowance > 0 and 2*eps < column_allowance**2)

# Operator-norm commutator bounds: 8k^2+8k^2 in each mode.
verify('quadratic_cost_error_lt_6500_delta_kappa_squared', 16*(203+203) < 6500)
remainder = record('fourth_order_remainder_coefficient', F(2*13*4**4, 24*365**2))
verify('remainder_lt_0_point_0021', remainder < F(21, 10000))
gap = record('strict_transverse_margin_coefficient', F(3, 1000)-6500*delta-remainder)
verify('transverse_margin_positive', gap > 0)

# Polynomial identities for the cold-rotation law at symbolic root odds R.
def padd(a, b):
    n = max(len(a), len(b))
    return tuple((a[i] if i < len(a) else F(0))+(b[i] if i < len(b) else F(0)) for i in range(n))


def pscale(a, s):
    return tuple(s*x for x in a)


def pmul(a, b):
    out = [F(0)]*(len(a)+len(b)-1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            out[i+j] += ai*bj
    return tuple(out)


def ppow(a, n):
    out = (F(1),)
    for _ in range(n):
        out = pmul(out, a)
    return out


def peq(a, b):
    return not any(padd(a, pscale(b, -1)))


Rm1, Rp1 = (F(-1), F(1)), (F(1), F(1))
R2m1, R2p1 = (F(-1), F(0), F(1)), (F(1), F(0), F(1))
R3p1, R3m1 = (F(1), F(0), F(0), F(1)), (F(-1), F(0), F(0), F(1))
A = pmul(pmul(ppow(Rm1, 2), Rp1), R3p1)
C = pmul(ppow(R2m1, 2), R2p1)
verify('cold_quadratic_polynomial_identity', peq(padd(C, pscale(A, -1)), pmul((F(0), F(1)), ppow(R2m1, 2))))
verify('cold_linear_entropy_cancellation', peq(pmul(pmul(ppow(Rm1, 2), Rp1), (F(1), F(1), F(1))), pmul(R2m1, R3m1)))
verify('cold_coefficient_matches_VI_408', peq(pmul(ppow(R2m1, 2), ppow((F(1), F(-1), F(1)), 2)), pmul(ppow(Rm1, 2), ppow(R3p1, 2))))

# Reconstruct the p-polynomial directly from all four target-first cells.
R = 16
h = F(1, 1+R**3)
transition = (((F(0), F(1), F(-1)), (F(1), F(-2), F(1))),
              ((F(0), F(0), F(1)), (F(0), F(1), F(-1))))
E = (F(0),)
for i, r in enumerate((1, R)):
    for j, s in enumerate((1, R)):
        E = padd(E, pscale(transition[i][j], h*g(R, r, s)))
paid_entropy_linear = f[1]*F(R**3-1, R**3+1)
deficit = padd(E, (F(0), -paid_entropy_linear))
verify('cold_constant_and_linear_terms_zero', deficit[:2] == (0, 0))
record('cold_energy_linear_coefficient', E[1])
record('cold_deficit_quartic_angle_coefficient', deficit[2])
verify('cold_coefficient_matches_VI_404', deficit[2] == F(8100, 58081))

# An independent physical four-by-four evaluation with literal signed CAR.
def mm(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def tr(a):
    return sum(a[i][i] for i in range(len(a)))


def transpose(a):
    return list(map(list, zip(*a)))


def trace_product(*matrices):
    out = matrices[0]
    for a in matrices[1:]:
        out = mm(out, a)
    return tr(out)


rotation = [[F(3, 5), -F(4, 5)], [F(4, 5), F(3, 5)]]
cold = mm(mm(rotation, [[F(1), F(0)], [F(0), F(16)]]), transpose(rotation))
Y = [[F(0) for _ in range(4)] for _ in range(4)]
for w, factor in enumerate((1, 2)):
    for i in range(2):
        for j in range(2):
            Y[2*w+i][2*w+j] = factor*cold[i][j]
Jw = [[F(0) for _ in range(4)] for _ in range(4)]
Jc = [[F(0) for _ in range(4)] for _ in range(4)]
Jw[0][2] = Jw[1][3] = F(1)
Jc[0][1], Jc[2][3] = F(1), F(-1)
Y2, Y3 = mm(Y, Y), mm(mm(Y, Y), Y)
mass = tr(Y3)
energies, occupations = [], []
for t, J in zip((2, 16), (Jw, Jc)):
    Jstar = transpose(J)
    numerator = (t**3*trace_product(Y3, J, Jstar)+trace_product(Y3, Jstar, J)
                 -t*t*trace_product(Y2, J, Y, Jstar)-t*trace_product(Y, J, Y2, Jstar))
    energies.append(F(9, 4*(1+t**3))*numerator/mass)
    occupations.append(trace_product(Y3, J, Jstar)/mass)
p = F(16, 25)
physical_paid_entropy = f[0]*(occupations[0]-F(1, 9))+f[1]*(occupations[1]-F(1, 4097))
physical_deficit = sum(energies)-physical_paid_entropy
verify('four_by_four_mass', mass == 36873 and mass/16**3 == T0)
verify('four_by_four_warm_energy_zero', energies[0] == 0)
verify('four_by_four_original_signed_energy', energies[1] == E[1]*p+E[2]*p*p)
verify('four_by_four_actual_entropy_field', physical_paid_entropy == paid_entropy_linear*p)
verify('four_by_four_original_deficit', physical_deficit == F(8100, 58081)*p*p)
record('physical_signed_fixture_deficit', physical_deficit)

input_paths = [HERE/'derivation.txt', HERE/'../close-implementation/brief.txt']
input_paths += [MANUSCRIPTS/(PREFIX+suffix+'.md') for suffix in ('IV', 'IX', 'X', 'VI', 'VII')]
input_paths += [MANUSCRIPTS/'WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md']
manifest = {str(p.resolve()): sha256(p.read_bytes()).hexdigest() for p in input_paths}
print(json.dumps({
    'status': 'PASS',
    'scope': 'Extension arithmetic and literal cold rotation only; no replay of the separate fixed-orbit proof or its audits.',
    'conditional_input': 'The supplied geometric localization and uniform Q_x0(V,K) >= (3/1000)||K||op^2 on its stated V-domain.',
    'theory_commit_observed_at_start': 'd00cec0879dbe482e6c63557eb7d136fc5bd4f9a',
    'checks_count': len(checks), 'checks': checks, 'exact_values': values,
    'input_sha256': manifest,
}, indent=2, sort_keys=True))
