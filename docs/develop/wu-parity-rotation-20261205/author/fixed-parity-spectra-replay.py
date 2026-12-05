"""Certify the full cold-rotated parity orbit of the fixed faithful spectrum."""

from fractions import Fraction
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
wu = runpy.run_path(str(
    ROOT / "wu-phase-complete-orbit-20261205" / "wu-discord-worker-20261205" / "replay.py"
))
Q = Fraction
kron, diag, eye = (wu[name] for name in ("kron", "diag", "eye"))
log = wu["logq"]
alpha_ln2 = Q(255, 1456)
alpha = alpha_ln2 / log(Q(2))
roots = [Q(3, 40), Q(1), Q(1, 8), Q(2)]
mass = sum(root**3 for root in roots)
entropy = sum((wu["entterm"](root**3 / mass) for root in roots), wu["Iv"](0))
lowering = [[0, 1], [0, 0]]
warm_jump = kron(lowering, eye(2))
cold_jump = kron(diag([1, -1]), lowering)


def endpoint_polynomial(even_sign, odd_sign):
    values = roots.copy()
    if even_sign == 1:
        values[0], values[3] = values[3], values[0]
    if odd_sign == -1:
        values[1], values[2] = values[2], values[1]
    probabilities = [root**3 / mass for root in values]
    rho = diag(probabilities)
    power, squared = (diag([root**k for root in values]) for k in (1, 2))
    warm_zero, cold_zero = probabilities[0] + probabilities[1], probabilities[0] + probabilities[2]
    field = (warm_zero * log(Q(9)) + (1 - warm_zero) * log(Q(9, 8))
             + cold_zero * log(Q(4097)) + (1 - cold_zero) * log(Q(4097, 4096)))

    def cold_energy(cosine, sine):
        rotation = kron(eye(2), [[cosine, sine], [-sine, cosine]])
        arguments = (wu["conjugate"](rotation, matrix) for matrix in (rho, power, squared))
        return wu["exact_energy"](*arguments, mass, 16, cold_jump)

    v = Q(9, 25)
    energy_at_zero = cold_energy(1, 0)
    energy_change = cold_energy(0, 1) - energy_at_zero
    middle_change = cold_energy(Q(4, 5), Q(3, 5)) - energy_at_zero
    quadratic = (middle_change - v * energy_change) / (v**2 - v)
    linear = energy_change - quadratic - 12 * alpha_ln2 * (1 - 2 * cold_zero)
    warm_energy = wu["exact_energy"](rho, power, squared, mass, 2, warm_jump)
    constant = warm_energy + energy_at_zero - alpha * (field - entropy)
    return constant, linear, quadratic


for even_sign, odd_sign in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
    constant, linear, quadratic = endpoint_polynomial(even_sign, odd_sign)
    if (even_sign, odd_sign) == (-1, 1):
        assert linear > 0 and quadratic > 0
        assert (constant + linear + quadratic).hi < Q(7, 50)
        assert Q(865, 10**8) < constant.lo <= constant.hi < Q(866, 10**8)
        print("Attained full orbit minimum:", wu["labels"](constant))
    else:
        minimizer = max(Q(0), min(Q(1), -linear / (2 * quadratic)))
        assert quadratic > 0
        assert (constant + linear * minimizer + quadratic * minimizer**2).lo > Q(1, 4)

gamma = Q(9, 4 * 4097)
even_low, odd_high, odd_low, even_high = roots
cross_span = ((even_high - even_low) * (odd_high**2 - odd_low**2)
              + (even_high**2 - even_low**2) * (odd_high - odd_low))
phase_half_width_max = gamma * 272 * cross_span / (8 * mass)
assert phase_half_width_max < Q(3, 250)
assert Q(11, 100) > 4 * phase_half_width_max
print("PASS: three endpoint gaps dominate phase interference for every v")
