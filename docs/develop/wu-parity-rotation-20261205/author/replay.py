"""Replay a faithful cubic state with a strictly interior optimal cold angle."""

from fractions import Fraction
from pathlib import Path
import runpy

BASE = Path(__file__).resolve().parent.parent
TOOLS = BASE / "wu-phase-complete-orbit-20261205" / "wu-discord-worker-20261205" / "replay.py"
wu = runpy.run_path(str(TOOLS))
Q = Fraction
eye, diag, kron, trace, multiply, conjugate, transpose = (
    wu[name] for name in ("eye", "diag", "kron", "tr", "mm", "conjugate", "transpose")
)
roots = [Q(3, 40), Q(1), Q(1, 8), Q(2)]
mass = sum(root**3 for root in roots)
rotation = eye(4)
for pair, parameter in [((0, 3), Q(1, 100)), ((1, 2), Q(3, 100))]:
    plane = wu["rotation"](parameter)
    for i, row in enumerate(pair):
        for j, column in enumerate(pair):
            rotation[row][column] = plane[i][j]

power, power_square, source = (
    conjugate(rotation, diag([root**k for root in roots])) for k in (1, 2, 3)
)
rho = [[entry / mass for entry in row] for row in source]
warm_zero = rho[0][0] + rho[1][1]
cold_zero = rho[0][0] + rho[2][2]
lowering = [[0, 1], [0, 0]]
cold_jump = kron(diag([1, -1]), lowering)
warm_jump = kron(lowering, eye(2))


def mixed(left, right, second_jump):
    return trace(multiply(multiply(multiply(left, cold_jump), right), second_jump)) / mass


forward = mixed(power, power_square, transpose(cold_jump))
reverse = mixed(power_square, power, transpose(cold_jump))
phase = mixed(power, power_square, cold_jump)
assert Q(7, 10000) < phase < Q(73, 100000)
assert forward + reverse + 2 * phase <= 1
gamma = Q(9, 4 * 4097)
alpha_ln2 = Q(255, 1456)
affine_slope = (gamma * 4095 - 12 * alpha_ln2) * (1 - 2 * cold_zero)


def orientation_coefficients(phase_sign):
    phase_term = 1 + 2 * phase_sign * phase
    linear = affine_slope - gamma * (256 * (phase_term - 2 * reverse)
                                     + 16 * (phase_term - 2 * forward))
    quadratic = 272 * gamma * (phase_term - forward - reverse)
    return linear, quadratic


linear, quadratic = orientation_coefficients(1)
opposite_linear, opposite_quadratic = orientation_coefficients(-1)
assert -Q(7, 100000) < linear < -Q(68, 10**6)
assert Q(139, 1000) < quadratic < Q(140, 1000)
assert opposite_linear > 0 and opposite_quadratic >= 0
v = -linear / (2 * quadratic)
assert Q(247, 10**6) < v < Q(249, 10**6)
improvement = linear**2 / (4 * quadratic)
assert Q(8, 10**9) < improvement < Q(9, 10**9)

log = wu["logq"]
alpha = alpha_ln2 / log(Q(2))
relative_entropy = (
    warm_zero * log(Q(9)) + (1 - warm_zero) * log(Q(9, 8))
    + cold_zero * log(Q(4097)) + (1 - cold_zero) * log(Q(4097, 4096))
    - sum((wu["entterm"](root**3 / mass) for root in roots), wu["Iv"](0))
)
warm_energy = wu["exact_energy"](rho, power, power_square, mass, 2, warm_jump)
cold_energy = wu["exact_energy"](rho, power, power_square, mass, 16, cold_jump)
minimum = warm_energy + cold_energy - alpha * relative_entropy - improvement
assert minimum.lo > 0

print("PASS: v in (247/10^6,249/10^6), improvement in (8/10^9,9/10^9)")
print("PASS: opposite azimuth attains its best value only at the pole")
print("Attained minimum:", wu["labels"](minimum))

warm_bias = Q(511, 513)
forward_warm, reverse_warm = Q(8, 513), Q(64, 513)
warm_cross_deficit = 1 - forward_warm - reverse_warm
warm_linear = (
    warm_bias * (Q(7, 4) - Q(765, 1456))
    - Q(1, 2) * (reverse_warm - forward_warm)
) / 2
warm_quadratic = Q(3, 8) * warm_cross_deficit
cold_axis_penalty = gamma * 272 * warm_cross_deficit / 2
assert warm_linear == Q(4605, 7904)
assert warm_quadratic == Q(49, 152)
assert cold_axis_penalty == Q(294, 4579)
assert warm_linear / (2 * warm_quadratic) == Q(4605, 5096) < 1
assert warm_linear / (2 * (warm_quadratic - cold_axis_penalty)) == Q(1109805, 983528) > 1
gap = warm_quadratic * (1 - warm_linear / (2 * warm_quadratic))**2
assert gap == Q(241081, 80557568) > 0
print("PASS: strict common-axis gap", gap)
