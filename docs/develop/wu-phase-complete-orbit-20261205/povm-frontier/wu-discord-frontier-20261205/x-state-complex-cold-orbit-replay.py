"""Interpolate the signed energy under a complex cold rotation."""

from fractions import Fraction
from pathlib import Path
import runpy


root = Path(__file__).resolve().parent.parent
wu = runpy.run_path(str(root / "wu-discord-worker-20261205" / "replay.py"))
eye, diag, kron, conjugate = (wu[name] for name in ("eye", "diag", "kron", "conjugate"))
roots = [Fraction(3, 40), Fraction(1), Fraction(1, 8), Fraction(2)]
normalizer = sum(value**3 for value in roots)
interaction = eye(4)
interaction[0][0] = interaction[3][3] = Fraction(9999, 10001)
interaction[3][0] = Fraction(200, 10001)
interaction[0][3] = -interaction[3][0]
masses = [value**3 / normalizer for value in roots]
rho = conjugate(interaction, diag(masses))
power_one, power_two = (conjugate(interaction, diag([value**k for value in roots]))
                        for k in (1, 2))
lowering = [[0, 1], [0, 0]]
cold_jump = kron(diag([1, -1]), lowering)
warm_jump = kron(lowering, eye(2))


def cold_energy(cosine, sine):
    unitary = kron(eye(2), [[cosine, sine], [-sine, cosine]])
    matrices = (conjugate(unitary, matrix) for matrix in (rho, power_one, power_two))
    return wu["exact_energy"](*matrices, normalizer, 16, cold_jump)


zero = cold_energy(1, 0)
unit_change = cold_energy(0, 1) - zero
v = Fraction(9, 25)
interior_change = cold_energy(Fraction(4, 5), Fraction(3, 5)) - zero
quadratic = (interior_change - v * unit_change) / (v**2 - v)
alpha_ln2 = Fraction(255, 1456)
s = rho[0][0] + rho[2][2]
w = rho[0][0] + rho[1][1]
linear = unit_change - quadratic - 12 * alpha_ln2 * (1 - 2 * s)
warm_energy = wu["exact_energy"](rho, power_one, power_two, normalizer, 2, warm_jump)
log = wu["logq"]
relative_entropy_zero = (
    w * log(Fraction(9)) + (1 - w) * log(Fraction(9, 8))
    + s * log(Fraction(4097)) + (1 - s) * log(Fraction(4097, 4096))
    - sum((wu["entterm"](mass) for mass in masses), wu["Iv"](0))
)
constant = warm_energy + zero - alpha_ln2 / log(Fraction(2)) * relative_entropy_zero
assert Fraction(18, 10**6) < linear < Fraction(19, 10**6)
assert Fraction(139, 1000) < quadratic < Fraction(140, 1000)
assert Fraction(622, 10**6) < constant.lo <= constant.hi < Fraction(623, 10**6)
print("PASS: Delta(v)=D0+D1*v+D2*v^2 has both coefficients positive.")
print("Exact outward enclosure of the attained minimum:", wu["labels"](constant))
