"""Replay exact capacity identities and the physical scalar optimum."""
from fractions import Fraction
import mpmath as mp
import sympy as sp

u, v, n = sp.symbols("u v n", positive=True)
total = u + v
from_first_to_zero = n * (v-n) / (total-2*n)
from_first_to_one = n - from_first_to_zero
from_second_to_zero = u - from_first_to_zero
from_second_to_one = v - from_first_to_one
assert sp.cancel(from_first_to_zero*(total-n) - n*from_second_to_one) == 0
assert sp.cancel(from_first_to_one*(total-n) - n*from_second_to_zero) == 0
assert Fraction(1, 5) < 1/(sp.sqrt(5)+2)

small, big, p, H, shift = sp.symbols("a b p H shift", positive=True)
cap = sp.sqrt((p+shift/small)*(p-shift/big))
error = sp.sqrt(shift**2+H**2*(1-cap)**2)
expected_derivative = -H*(1/small-1/big)/2
# The positive square root of (1-p)^2 equals 1-p for 0<p<1.
assert sp.simplify(sp.diff(error,shift).subs(shift,0).subs(
    sp.sqrt((p-1)**2),1-p) - expected_derivative) == 0
print("PASS exact branch-capacity saturation and strict filter derivative.")

capacity_at_mass_p = sp.sqrt(u*(p-u)/(small*big))
u_derivative = (p-2*u)/(2*small*big*capacity_at_mass_p)
mass_derivative = u/(2*small*big*capacity_at_mass_p)
certificate = (H*u_derivative+2*H*mass_derivative)**2 - (1+(H*u_derivative)**2)
assert sp.cancel(certificate - (H**2/(small*big)-1)) == 0
print("PASS exact active-mass certificate for the full positivity domain.")

mp.mp.dps = 75
active_probability = mp.mpf(4)/7
c = mp.mpf(1)/49727
initial_a = 2*c**2/(1+mp.sqrt(1-4*c**2))
V = 1/(8*mp.sqrt(2))
for contrast in map(mp.mpf, ("0.000000001","0.0001","0.001","0.5","1")):
    a = initial_a + c**2*contrast**2/8
    b = 1-a
    H = c*contrast*active_probability*V
    p = active_probability
    assert 0 < H <= min(p*mp.sqrt(a*b),(p-a)/5) and 2*a < p

    def capacity(u):
        return mp.sqrt(u*(p-u)/(a*b))

    def gradient(u):
        first = (p-2*u)/(2*a*b*capacity(u))
        return u-p*a-H**2*(1-capacity(u))*first

    lower, upper = p*a, a
    assert gradient(lower) < 0
    if gradient(upper) > 0:
        for _ in range(200):
            middle = (lower+upper)/2
            if gradient(middle) < 0:
                lower = middle
            else:
                upper = middle
    optimum = upper
    x = optimum-p*a
    deficit = H*(1-capacity(optimum))
    value = mp.sqrt(x*x+deficit**2)
    assert value < H*(1-p)
    mass_derivative = -(x+deficit*H*capacity(optimum)/(p-optimum))/(2*value)
    assert -mp.mpf(".5") < mass_derivative < 0
    if optimum < a:
        assert abs(gradient(optimum)) < mp.mpf("1e-57")
    else:
        assert gradient(optimum) <= 0
    assert optimum <= a and 0 < p-optimum <= b
    print("delta", mp.nstr(contrast,4), "optimum", mp.nstr(value,19),
          "saturated", optimum == a, "relative improvement",
          mp.nstr(1-value/(H*(1-p)),12))
