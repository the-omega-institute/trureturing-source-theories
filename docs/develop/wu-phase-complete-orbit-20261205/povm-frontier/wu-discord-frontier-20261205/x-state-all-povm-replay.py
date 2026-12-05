"""Check the algebraic curvature criterion for both signed-Wu fixtures."""

from fractions import Fraction
from pathlib import Path
import runpy


roots = (Fraction(3, 40), Fraction(1), Fraction(1, 8), Fraction(2))
normalizer = sum(root**3 for root in roots)
a_base, b, c, d_base = (root**3 / normalizer for root in roots)
cosine = Fraction(9999, 10001)
sine = Fraction(200, 10001)
a = cosine**2 * a_base + sine**2 * d_base
d = sine**2 * a_base + cosine**2 * d_base
corner = cosine * sine * (a_base - d_base)
assert a + b + c + d == 1
assert 0 < corner**2 < a * d
assert corner**2 > (a * d - b * c)**2

s = a + c
intercept = 2 * b / (1 - s) - 1
slope = 2 * a / s - 1 - intercept
coherence = 4 * corner**2 / (s * (1 - s))
quadratic = slope**2 - coherence
linear = 2 * intercept * slope + coherence
vertex = intercept**2 - linear**2 / (4 * quadratic)

assert -Fraction(89, 100) < quadratic < -Fraction(88, 100)
assert Fraction(64, 100) < vertex < Fraction(65, 100)
print("PASS: quadratic coefficient in (-89/100, -88/100)")
print("PASS: vertex value in (64/100, 65/100)")
print("Both physical cold rotations preserve the all-POVM entropy optimum.")

wu = runpy.run_path(str(Path(__file__).resolve().parent.parent
                        / "wu-discord-worker-20261205" / "replay.py"))
rotation = wu["eye"](4)
rotation[0][0] = rotation[3][3] = cosine
rotation[0][3], rotation[3][0] = -sine, sine
unrotated_masses = [root**3 / normalizer for root in roots]
rho = wu["conjugate"](rotation, wu["diag"](unrotated_masses))
root_matrix = wu["conjugate"](rotation, wu["diag"](roots))
root_square = wu["conjugate"](rotation, wu["diag"]([root**2 for root in roots]))
lowering = [[0, 1], [0, 0]]
warm_jump = wu["kron"](lowering, wu["eye"](2))
warm_energy = wu["exact_energy"](rho, root_matrix, root_square, normalizer,
                                 2, warm_jump)

log = wu["logq"]
binary_entropy = wu["binary"]
joint_entropy = sum((wu["entterm"](mass) for mass in unrotated_masses),
                    wu["Iv"](0))
warm_zero = a + b
cold_rotation_square = Fraction(11, 61)**2
cold_zero = s + (1 - 2 * s) * cold_rotation_square
warm_field = warm_zero * log(Fraction(9)) + (1 - warm_zero) * log(Fraction(9, 8))
cold_field = cold_zero * log(Fraction(4097)) + (1 - cold_zero) * log(Fraction(4097, 4096))
alpha = Fraction(255, 1456) / log(Fraction(2))
warm_coefficient = Fraction(9, 28) / log(Fraction(2))
cold_deficit = (wu["cold_qubit"](s, cold_zero, cold_rotation_square)
                - alpha * (cold_field - binary_entropy(s)))
conditional_divergence = warm_field + binary_entropy(s) - joint_entropy
upper = cold_deficit + warm_energy - alpha * conditional_divergence
warm_slack = (wu["diagonal_warm"](warm_zero, 1 - warm_zero)
              - warm_coefficient * (warm_field - binary_entropy(warm_zero)))
one_effect = upper - (alpha / warm_coefficient) * warm_slack
best_entropy = binary_entropy((1 - wu["rootq"](
    (2 * warm_zero - 1)**2 + 4 * corner**2, 2)) / 2)
discord = binary_entropy(s) - joint_entropy + best_entropy
simplified = cold_deficit + Fraction(71, 156) * warm_energy - alpha * discord

assert one_effect.lo > Fraction(198, 10**6)
assert upper.hi < Fraction(199, 10**6)
assert simplified.hi < -Fraction(1, 100000)
print("PASS: full optimized certificate in (198/10^6, 199/10^6)")
print("PASS: simplified optimized certificate below -1/100000")
