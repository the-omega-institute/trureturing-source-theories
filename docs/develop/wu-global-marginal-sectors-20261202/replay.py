"""Rational interval replay for the occupation bounds and the CAR witness.

Interval primitives are adapted from the sibling separated-cubic replay.
Run with python3 -B replay.py.
"""

from dataclasses import dataclass
from fractions import Fraction as F


@dataclass(frozen=True)
class Interval:
    lo: F
    hi: F

    def __add__(self, other):
        other = interval(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-interval(other))

    def __rsub__(self, other):
        return interval(other) + (-self)

    def __mul__(self, other):
        other = interval(other)
        products = (self.lo * other.lo, self.lo * other.hi,
                    self.hi * other.lo, self.hi * other.hi)
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = interval(other)
        assert other.lo > 0
        return self * Interval(1 / other.hi, 1 / other.lo)


def interval(value):
    return value if isinstance(value, Interval) else Interval(F(value), F(value))


def root(value, degree):
    def bracket(x):
        assert 0 <= x <= 1
        low, high = F(0), F(1)
        for _ in range(106):
            mid = (low + high) / 2
            if mid**degree <= x:
                low = mid
            else:
                high = mid
        assert low**degree <= x <= high**degree
        return Interval(low, high)

    value = interval(value)
    return Interval(bracket(value.lo).lo, bracket(value.hi).hi)


def log_on_unit_octave(x):
    assert 1 <= x <= 2
    z = (x - 1) / (x + 1)
    low = 2 * sum(z**(2*j + 1) / (2*j + 1) for j in range(30))
    return Interval(low, low + 2*z**61 / (61*(1 - z*z)))


LOG_TWO = log_on_unit_octave(F(2))


def log_interval(value):
    def bound(x):
        assert x > 0
        k = 0
        while x < 1:
            x *= 2
            k -= 1
        while x > 2:
            x /= 2
            k += 1
        return log_on_unit_octave(x) + k*LOG_TWO

    value = interval(value)
    return Interval(bound(value.lo).lo, bound(value.hi).hi)


def entropy_term(p):
    return p*log_interval(p)


def cell(t, x, y):
    z = t*x - y
    return F(9, 4*(1+t**3))*z*z*(t*x + y)


def cell_derivative(t, x, y, dx, dy):
    return (F(9, 4*(1+t**3))*(t*x-y)
            * (t*dx*(3*t*x+y)-dy*(t*x+3*y)))


ALPHA = interval(F(255, 1456)) / LOG_TWO
COLD_FIELD = ALPHA * log_interval(F(4097, 4096))
COLD_SLOPE = F(765, 364)


def report(name, value, low, high):
    value = interval(value)
    assert F(low) <= value.lo <= value.hi <= F(high), (
        name, float(value.lo), float(value.hi)
    )
    print(f"{name}: [{low}, {high}]")


def binary_entropy(q):
    return -entropy_term(q) - entropy_term(1-q)


def occupation_score(q):
    energy = cell(16, root(q, 3), root(1-q, 3))
    return energy - COLD_FIELD - COLD_SLOPE*q


def cube_root_ratio(q):
    if q <= 1:
        return root(q, 3)
    return interval(1) / root(1/q, 3)


def gain_floor(low, high):
    # omega + omega^(-2) decreases on this range of omega, while
    # omega^(-1) + omega^2 increases.
    omega_left = cube_root_ratio((1-low)/low)
    omega_right = cube_root_ratio((1-high)/high)
    gamma = F(9, 4*4097)
    first = 256*(omega_left + interval(1)/(omega_left*omega_left))
    second = 16*(interval(1)/omega_right + omega_right*omega_right)
    return gamma*(first+second)/9


low_q = F(1, 23000)
high_q = F(7, 15)
top_q = F(51, 100)
upper_mid_q = F(13, 25)
cut = F(123, 1000)
report("low cold occupation score", occupation_score(low_q),
       "0.000011", "0.000012")
report("high cold occupation left score", occupation_score(high_q),
       "-0.00388", "-0.00387")
report("high cold occupation tail score", occupation_score(top_q),
       "0.00047", "0.00048")
assert occupation_score(F(2, 5)).hi < occupation_score(high_q).lo
assert high_q < F(1, 2) < top_q <= upper_mid_q <= 1-high_q
report("cold energy gain coefficient floor", gain_floor(high_q, top_q),
       "0.03256", "0.03257")
coherence_entropy_cap = log_interval(1 + 2*root(2*cut, 2))
report("entropy allowance at U_0",
       binary_entropy(high_q)-coherence_entropy_cap, "0.0014", "0.0020")
assert -F("0.00388") + cut*F("0.03256") > F(1, 100000)

# Constants for both cold occupation ends when R>=16.
assert cut < F(1, 8)
assert F(19, 20)**3 < F(12, 13) < F(39, 40)**3
assert F(8, 7) < F(21, 20)**3
assert F(21, 20)+F(20, 19)**2 < 3
assert F(20, 19)+F(21, 20)**2 < 3
assert F(17, 48) < F(36, 11)
assert LOG_TWO.hi*4 < 16*F(11, 60)
assert F(255, 273) > F(9, 10)
assert ALPHA.hi < F(13, 50)
assert 1-F(26, 225)*(1+F(1, 16**3)) > F(22, 25)
assert F(53, 47) < F(25, 24)**3
quadratic = cut*(F(25, 24)+F(24, 25)**2)/9-F(1, 48)
linear = cut*2/9-(F(25, 24)**2-1)/2
assert quadratic > 0 and 32*quadratic+linear > 0
assert 16**2*quadratic+16*linear-F(28, 25) > F(1, 10)
assert cut*F(19, 20)*16**2/9-F(4, 3) > F(1, 10)
assert F(1, 40)-F(33, 2048) > F(1, 125)
assert F(13, 25)*16**2/125 > F(1, 10)
assert F("0.550")**3 < F(1, 6) < F("0.551")**3
assert 1-F(1, 6*16**3) > F("0.9999")
assert (F("0.9999")-F("0.551"))**2*(F("0.9999")+F("0.550")) - (
    F(26, 225)+F(1, 6))*(1+F(1, 16**3)) > F(1, 40)

for t, bound in [(16, F(1, 2100)), (2, F(1, 5))]:
    gamma = F(9, 4*(1+t**3))
    quadratic = gamma*(t*t+t)
    slope = gamma*(t**3-1) - quadratic - F(765, 1456)*(4 if t == 16 else 1)
    constant = gamma - ALPHA*log_interval(1+F(1, t**3))
    minimum = constant - slope*slope/(4*quadratic)
    assert minimum.lo > bound
    print(f"pure conditional qubit at t={t}: deficit > {bound}")
assert F(1, 2100)-F(1, 8192) > F(1, 4000)

# In the cold eigenbasis rotate both warm blocks by
# U=[[cos,-sin],[sin,cos]].  In this basis J_2=e tensor I and
# J_16=diag(U^*eU,-U^*eU).  Keep its second block signed.
cos, sin = F(45, 53), F(28, 53)
assert cos*cos+sin*sin == 1
a = F(1, 9)*F(1, 5)**3
b = F(1, 9)-a
c = F(8, 9)*F(2, 15)**3
d = F(8, 9)-c
base = (a, b, c, d)
assert 0 < a < d and min(base) > 0 and sum(base) == 1
warm_jump = ((0, 0, 1, 0), (0, 0, 0, 1), (0, 0, 0, 0), (0, 0, 0, 0))
cold_jump = (
    (cos*sin, cos*cos, 0, 0),
    (-sin*sin, -cos*sin, 0, 0),
    (0, 0, -cos*sin, -cos*cos),
    (0, 0, sin*sin, cos*sin),
)
swapped = (3, 1, 2, 0)
jumps = ((2, warm_jump), (16, cold_jump))


def base_energy(t, jump, roots):
    return sum(jump[i][j]**2 * cell(t, roots[i], roots[j])
               for i in range(4) for j in range(4))


roots = tuple(root(p, 3) for p in base)
mass_rate = a*d/(d-a)
mixing_rate = a*d/(d-a)**2
speeds = (-interval(mass_rate)/(3*roots[0]*roots[0]), interval(0),
          interval(0), interval(mass_rate)/(3*roots[3]*roots[3]))
energy_quadratic = interval(0)

for t, jump in jumps:
    assert jump[0][0] == jump[3][3] and jump[0][3] == jump[3][0] == 0
    for i in range(4):
        for j in range(4):
            weight = jump[i][j]**2
            change = jump[swapped[i]][swapped[j]]**2-weight
            energy_quadratic += (
                weight*cell_derivative(t, roots[i], roots[j], speeds[i], speeds[j])
                + mixing_rate*change*cell(t, roots[i], roots[j])
            )

base_warm = base_energy(2, warm_jump, roots)
base_cold = base_energy(16, cold_jump, roots)
base_entropy = sum(entropy_term(p) for p in base)
endpoint_entropy = (sum(entropy_term(p) for p in (a+d, b, c))
                    - base_entropy)
q = (a+c)*cos*cos+(b+d)*sin*sin
cold_offdiag = (a+c-b-d)*cos*sin
assert F(28, 100) < q < F(29, 100)
assert abs(cold_offdiag) > F(44, 100)

# The exact warm occupation is Gibbs, so k_2(1/9)=0.
report("endpoint test W+g-alpha H(1)", base_warm+energy_quadratic
       - ALPHA*endpoint_entropy, "-0.000020", "-0.000018")

amp = F(999, 1000)
radicand = (d-a)**2+4*amp*amp*a*d
assert radicand < (a+d)**2
gap = root(radicand, 2)
masses = ((a+d-gap)/2, b, c, (a+d+gap)/2)
assert masses[0].lo > 0
mixing = (1-interval(d-a)/gap)/2
powers = tuple(root(p, 3) for p in masses)

energy = sum(
    (jump[i][j]**2 + mixing*(jump[swapped[i]][swapped[j]]**2-jump[i][j]**2))
    * cell(t, powers[i], powers[j])
    for t, jump in jumps for i in range(4) for j in range(4)
)
entropy = sum(entropy_term(p) for p in masses)
coherence_entropy = entropy-base_entropy
warm_field = log_interval(F(9, 8))+LOG_TWO/3
full_entropy = entropy+warm_field+log_interval(F(4097, 4096))+12*q*LOG_TWO
physical_deficit = energy-ALPHA*full_entropy
pinching_remainder = energy-base_cold-ALPHA*coherence_entropy
report("faithful test W+s^2(g-alpha H(1))", base_warm
       + amp*amp*(energy_quadratic-ALPHA*endpoint_entropy),
       "-0.0000184", "-0.0000182")
report("faithful exact entropy with quadratic energy", base_warm
       + amp*amp*energy_quadratic-ALPHA*coherence_entropy,
       "-0.0000156", "-0.0000154")
report("faithful exact F", pinching_remainder, "0.00109", "0.00110")
report("faithful conditional cold deficits", physical_deficit-pinching_remainder,
       "0.01311", "0.01312")
report("faithful physical Wu deficit", physical_deficit, "0.01420", "0.01422")

# Spectral check for the faithful state with matched cold bases in proof.txt.
logical_gap = root(F(16, 25)**2+4*F(1, 40)**2, 2)
largest = (F(47, 50)+logical_gap)/2
middle_high = (F(47, 50)-logical_gap)/2
assert middle_high.lo > F(1, 20)
report("matched-basis example normalized middle cube gap",
       (middle_high-F(1, 20))/largest, "0.124", "0.126")
print("All rational checks passed.")
