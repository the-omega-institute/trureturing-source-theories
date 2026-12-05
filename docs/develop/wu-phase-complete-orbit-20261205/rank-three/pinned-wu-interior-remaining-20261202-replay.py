"""Exact rational replay for the cold-marginal sectors of Wu (3.54)."""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt

SCALE = 1 << 56


class Bounds:
    def __init__(self, lower, upper=None):
        lower = Q(lower)
        upper = lower if upper is None else Q(upper)
        assert lower <= upper
        self.lo = Q(lower.numerator * SCALE // lower.denominator, SCALE)
        self.hi = Q(-(-upper.numerator * SCALE // upper.denominator), SCALE)

    def __neg__(self):
        return Bounds(-self.hi, -self.lo)

    def __add__(self, other):
        other = interval(other)
        return Bounds(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-interval(other))

    def __rsub__(self, other):
        return interval(other) + (-self)

    def __mul__(self, other):
        other = interval(other)
        products = [x * y for x in (self.lo, self.hi) for y in (other.lo, other.hi)]
        return Bounds(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = interval(other)
        assert other.lo > 0
        return self * Bounds(1 / other.hi, 1 / other.lo)

    def __rtruediv__(self, other):
        return interval(other) / self


def interval(value):
    return value if isinstance(value, Bounds) else Bounds(value)


def square(value):
    value = interval(value)
    a, b = value.lo, value.hi
    lower = 0 if a <= 0 <= b else min(a * a, b * b)
    return Bounds(lower, max(a * a, b * b))


def sqrt(value):
    value = interval(value)

    def floor_root(x):
        assert x >= 0
        return isqrt(x.numerator * SCALE**2 // x.denominator)

    return Bounds(Q(floor_root(value.lo), SCALE), Q(floor_root(value.hi) + 1, SCALE))


def cbrt(value):
    value = interval(value)
    lo, hi = Q(0), max(Q(1), value.hi)
    assert value.lo >= 0
    for _ in range(60):
        mid = (lo + hi) / 2
        if mid**3 <= value.lo:
            lo = mid
        else:
            hi = mid
    lower = lo
    lo, hi = Q(0), max(Q(1), value.hi)
    for _ in range(60):
        mid = (lo + hi) / 2
        if mid**3 <= value.hi:
            lo = mid
        else:
            hi = mid
    return Bounds(lower, hi)


def unit_log(x):
    assert 1 <= x <= 2
    z = (x - 1) / (x + 1)
    terms = 20
    value = 2 * sum(z**(2*j+1) / (2*j+1) for j in range(terms))
    return Bounds(value, value + 2*z**(2*terms+1) / ((2*terms+1)*(1-z*z)))


LOG2 = unit_log(Q(2))


def log(value):
    value = interval(value)

    def endpoint(x):
        assert x > 0
        shift = 0
        while x < 1:
            x *= 2
            shift -= 1
        while x > 2:
            x /= 2
            shift += 1
        return unit_log(x) + shift * LOG2

    return Bounds(endpoint(value.lo).lo, endpoint(value.hi).hi)


@lru_cache(maxsize=None)
def alpha(t):
    return (Q(3, 4) * (t*t - 1) / (t*t + t + 1)) / log(t)


def gamma(t):
    return Q(9) / (4 * (1 + t**3))


def coefficient(k):
    """Evaluate the increasing scalar comparison at a rational upper endpoint."""
    assert k > 1
    return (k*log(k) - k + 1) / square(sqrt(k) - 1)


# (Minimum cold odds, minimum warm odds, maximum warm odds, marginal floor)
ROWS = (
    (96, 2, 4, Q(7, 500)),
    (128, 2, 4, Q(9, 1000)),
    (256, 2, 4, Q(1, 250)),
    (512, 2, 4, Q(1, 800)),
    (1024, 2, 4, Q(1, 1800)),
    (2048, 2, 4, Q(1, 4000)),
)


def check_table():
    total = 0
    for cold, warm_lo, warm_hi, floor in ROWS:
        first, last = int(64*warm_lo), int(64*warm_hi)
        assert Q(first, 64) == warm_lo and Q(last, 64) == warm_hi
        warm_factor = alpha(cold)
        worst = Q(0)
        for i in range(first, last):
            lo, hi = Q(i, 64), Q(i+1, 64)
            theta = 1 - warm_factor / alpha(hi)
            eps = (Q(27, 1000)*gamma(cold)*cold*cold / theta).hi
            assert 0 < eps < floor
            # Certified upper bounds on the two diagonal blocks and off-block of sqrt(rho).
            empty_hi = 1 / (1 + lo**3)
            filled_hi = hi**3 / (1 + hi**3)
            off = sqrt(eps / 2)
            x = sqrt(empty_hi * (1-floor)) + sqrt(filled_hi)*off
            y = sqrt(filled_hi * (1-floor)) + sqrt(empty_hi)*off
            operator_norm = (x+y+sqrt(square(x-y) + 4*square(off))) / 2
            largest_mass = min(Q(1), square(operator_norm).hi)
            k0 = largest_mass * (1 + hi**3) / (floor-eps)
            k1 = largest_mass * (1 + lo**(-3)) / (floor-eps)
            eta = warm_factor * (coefficient(k0) + coefficient(k1)) / 2
            worst = max(worst, eta.hi)
        assert worst < Q(999, 1000), (cold, warm_lo, warm_hi, floor, worst)
        total += last-first
        upper = -(-worst.numerator * 10**6 // worst.denominator)
        print(f"R >= {cold:4}, r in [{warm_lo},{warm_hi}], s >= {floor}: eta <= {upper}/10^6")
    print(f"Checked {total} closed warm-odds cells.")


def check_joint_bound():
    """Use a tangent of the #225 function on each allowed depth interval."""
    floor = Q(23, 1000)
    warm_weight = Q(32, 13)
    count = 0
    worst = Q(1)
    assert warm_weight * Q(23, 2000) - Q(27, 1000) > Q(1, 1000)
    for i in range(23, 200):
        lower, upper = Q(i, 1000), Q(i+1, 1000)
        b = 1-lower
        multiplier = 1 + cbrt(b/lower)/16

        @lru_cache(maxsize=None)
        def tangent(depth):
            root = cbrt((1+depth/lower)*(b*b+lower*depth))
            entropy, slope = Q(0), Q(0)
            for weight, offset, rate in ((1, upper, Q(1, 3)),
                                         (2, b, -Q(1, 3)),
                                         (lower, b*b, upper/3)):
                denominator = offset+rate*depth
                entropy += weight*depth*depth/denominator
                slope += weight*depth*(2*offset+rate*depth)/denominator**2
            value = Q(17, 16)-multiplier*root+Q(179, 200)*entropy
            derivative = Q(179, 200)*slope
            derivative -= multiplier*(b*b/lower+lower+2*depth)/(3*square(root))
            return value, derivative

        left, right = Q(0), b
        for _ in range(16):
            midpoint = (left+right)/2
            _, derivative = tangent(midpoint)
            if derivative.lo > 0:
                right = midpoint
            elif derivative.hi < 0:
                left = midpoint
            else:
                break
        center = (left+right)/2
        for j in range(23):
            energy_lo, energy_hi = Q(j, 2000), Q(j+1, 2000)
            retained = floor-energy_hi
            assert 0 < retained <= lower
            scaled_coherence = ((1-retained/upper)*(1-lower-retained)
                                / (1+2*sqrt(retained*(1-retained))))
            depth_lo = max(Q(0), 1-upper-scaled_coherence.hi-energy_hi/(2*lower))
            assert depth_lo <= b
            contact = max(center, depth_lo)
            value, derivative = tangent(contact)
            floor_value = min((value+(depth_lo-contact)*derivative).lo,
                              (value+(b-contact)*derivative).lo)
            signed = min(lower*floor_value, upper*floor_value) + warm_weight*energy_lo
            assert signed > Q(1, 1000), (i, j, signed)
            worst = min(worst, signed)
            count += 1
        tangent.cache_clear()
    assert count == 4071
    printable = worst.numerator*10**6 // worst.denominator
    print(f"Joint bound passed on {count} closed cells. Floor >= {printable}/10^6.")


def diagonalized(frame, values):
    return tuple(tuple(sum(frame[i][k]*frame[j][k]*values[k] for k in range(4))
                       for j in range(4)) for i in range(4))


def transpose(a):
    return tuple(zip(*a))


def product(a, b):
    columns = transpose(b)
    return tuple(tuple(sum(x*y for x, y in zip(row, column))
                       for column in columns) for row in a)


def mode_energy(mass, root, root_squared, t, jump):
    p = sum(mass[i][i] for i, _, _ in jump)
    first = sum(si*sj*root_squared[i][j]*root[b][a]
                for i, a, si in jump for j, b, sj in jump)
    second = sum(si*sj*root[i][j]*root_squared[b][a]
                 for i, a, si in jump for j, b, sj in jump)
    return gamma(t)*(t**3*p+1-p-t**2*first-t*second)


def blocks_unmatched(mass):
    """A simultaneous matched basis would diagonalize A and CC^T."""
    a = tuple(tuple(mass[i][j] for j in range(2)) for i in range(2))
    c = tuple(tuple(mass[i][j] for j in range(2, 4)) for i in range(2))
    gram = product(c, transpose(c))
    return product(a, gram) != product(gram, a)


def check_fixture():
    root_values = (Q(1, 25), Q(1), Q(2, 25), Q(2))
    divisor = sum(x**3 for x in root_values)
    probabilities = tuple(x**3/divisor for x in root_values)
    cold_cos, cold_sin = Q(35, 37), Q(12, 37)
    rotated = (
        (cold_cos, -cold_sin, 0, 0),
        (cold_sin, cold_cos, 0, 0),
        (0, 0, cold_cos, -cold_sin),
        (0, 0, cold_sin, cold_cos),
    )
    t = Q(1, 2000)
    c, s = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    corner = ((c, 0, 0, -s), (0, 1, 0, 0), (0, 0, 1, 0), (s, 0, 0, c))
    warm_frame = product(corner, rotated)
    frame = (warm_frame[0], warm_frame[2], warm_frame[1], tuple(-x for x in warm_frame[3]))
    identity = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
    assert product(frame, transpose(frame)) == identity
    mass = diagonalized(frame, probabilities)
    warm_mass = diagonalized(warm_frame, probabilities)
    rho_root = diagonalized(frame, root_values)
    rho_root2 = diagonalized(frame, tuple(x*x/divisor for x in root_values))
    rho_sqrt = diagonalized(frame, tuple(sqrt(p) for p in probabilities))
    q, w = mass[0][0]+mass[1][1], mass[0][0]+mass[2][2]
    marginal_off = warm_mass[0][1]+warm_mass[2][3]
    cold_small = (1 - sqrt((1-2*q)**2 + 4*marginal_off*marginal_off)) / 2
    assert Q(1, 10) < q < Q(11, 100) and Q(1, 14) < w < Q(4, 25)
    assert 0 < cold_small.lo <= cold_small.hi < (3*q/4)**3
    assert 1-max(probabilities) > Q(1, 10**6)
    assert blocks_unmatched(mass) and blocks_unmatched(warm_mass)
    assert warm_mass[0][1] + warm_mass[2][3] != 0
    # Values in cold-first order. Cubic roots have scale factors 1 and 1/divisor.
    cold_jump = ((0, 2, 1), (1, 3, 1))
    warm_jump = ((0, 1, 1), (2, 3, -1))
    warm_unsigned = ((0, 1, 1), (2, 3, 1))
    er = mode_energy(mass, rho_root, rho_root2, 2, warm_jump)
    eR = mode_energy(mass, rho_root, rho_root2, 16, cold_jump)
    assert 0 < er < Q(1, 10**5)
    assert er < Q(27, 1000)*gamma(16)*16**2
    assert mode_energy(mass, rho_root, rho_root2, 2, warm_unsigned) - er > Q(1, 20)
    pinch = tuple(tuple(mass[i][j] if i//2 == j//2 else Q(0)
                        for j in range(4)) for i in range(4))
    pinched_warm_energy = Q(0)
    for i in (0, 2):
        p, b = pinch[i][i], pinch[i+1][i+1]
        ldiff = sqrt((p-b)**2 + 4*pinch[i][i+1]**2)
        high, low = (p+b+ldiff)/2, (p+b-ldiff)/2
        occupation = (p - low) / ldiff
        high_root, low_root = cbrt(high), cbrt(low)
        root_empty = low_root + occupation*(high_root-low_root)
        root_filled = high_root - occupation*(high_root-low_root)
        square_empty = square(low_root) + occupation*(square(high_root)-square(low_root))
        square_filled = square(high_root) - occupation*(square(high_root)-square(low_root))
        pinched_warm_energy += gamma(2)*(8*p+b-4*square_empty*root_filled-2*root_empty*square_filled)
    gain = er-pinched_warm_energy
    assert Q(76, 10**8) < gain.lo <= gain.hi < Q(77, 10**8)

    a = alpha(16)
    relative_entropy = log(1+Q(1, 16**3)) + log(1+Q(1, 8))
    relative_entropy += 3*q*log(16) + 3*w*log(2)
    relative_entropy += sum(p*log(p) for p in probabilities)
    deficit = er+eR-a*relative_entropy
    assert Q(157, 10**5) < deficit.lo <= deficit.hi < Q(158, 10**5)

    # The actual conditional-plus-gain sum is at most E_r. Even adding E_r
    # to the measured cold lower bound in Theory #221 gives a negative value.
    v = sum(square(rho_sqrt[i][j]) for i in range(2) for j in range(2, 4))
    b = 1-q
    mutual = sum(p*log(p/reference) for p, reference in
                 ((q-v, q*q), (v, q*b), (v, q*b), (b-v, b*b)))
    m1, m2 = cbrt(q*(q-v)*(b-v)), cbrt(b*(q-v)*(b-v))
    old = gamma(16)*(16**3*q+b-16**2*m1-16*m2)
    old += a*(mutual-log(1+Q(1, 16**3))-3*q*log(16))
    assert (old+er).hi < -Q(17, 10**5)
    print("Faithful fixture: positive deficit and signed warm gain, negative #221 test.")


if __name__ == "__main__":
    assert Q(887, 1000) - Q(3, 4) - Q(1, 62) > Q(1, 10)
    assert Q(887, 1000) - Q(20, 23) > Q(1, 100)
    assert Q(243, 2600) < Q(3, 32)
    for occupation, floor in ((Q(3, 20), Q(1, 800)), (Q(11, 100), Q(1, 1800)),
                              (Q(17, 200), Q(1, 4000))):
        assert (3*occupation/4)**3 > floor
    assert Q(7, 8)**3 > Q(21, 32)
    check_table()
    check_joint_bound()
    check_fixture()
