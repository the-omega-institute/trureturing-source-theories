from fractions import Fraction as Q
from functools import lru_cache

def log_series(y, order=10):
    partial = 2*sum((y**(2*j+1)/(2*j+1) for j in range(order)), Q(0))
    tail = 2*y**(2*order+1)/((2*order+1)*(1-y*y))
    return partial, partial + tail

@lru_cache(None)
def log_bounds(number):
    assert number >= 1
    dyadic_power = 0
    while number >= 2:
        number /= 2
        dyadic_power += 1
    low, high = log_series((number-1)/(number+1))
    log2_low, log2_high = log_series(Q(1, 3))
    return low+dyadic_power*log2_low, high+dyadic_power*log2_high

def cube_root_upper(number):
    lower, upper = 0, 10000
    while upper-lower > 1:
        midpoint = (lower+upper)//2
        if Q(midpoint, 10000)**3 >= number:
            upper = midpoint
        else:
            lower = midpoint
    result = Q(upper, 10000)
    assert result**3 >= number
    return result

def mixed(xi, a, b):
    return (a+(1-a)*xi)*(1-(1-b)*xi)

def derivative(xi, a, b):
    return (1-a)*(1-(1-b)*xi)-(1-b)*(a+(1-a)*xi)


occupation_min, occupation_max = Q(1, 10), Q(1, 5)
gamma = Q(9, 4*4097)
entropy_coefficient_upper = Q(51, 200)
theta = Q(71, 156)
log2_low, log2_high = log_bounds(Q(2))
alpha_factor = Q(255, 1456)
assert Q(1, 4) < alpha_factor/log2_high
assert alpha_factor/log2_low < entropy_coefficient_upper
assert 2*theta/alpha_factor > 5

margins = []
for index in range(92):
    s_left, s_right = Q(index, 4000), Q(index+1, 4000)
    x_upper = cube_root_upper(s_right)
    xi_lower = occupation_min - Q(3, 5)*s_left
    assert 0 <= xi_lower <= occupation_max
    assert derivative(occupation_max, x_upper*x_upper, x_upper)>0
    assert derivative(occupation_max, x_upper, x_upper*x_upper)>0
    # Both mixed terms are subtracted, so the bracket derivative increases.
    bracket_derivative = -4+256*(1-derivative(xi_lower, x_upper*x_upper, x_upper))
    bracket_derivative += 16*(1-derivative(xi_lower, x_upper, x_upper*x_upper))
    assert bracket_derivative>0
    m1 = mixed(xi_lower, x_upper*x_upper, x_upper)
    m2 = mixed(xi_lower, x_upper, x_upper*x_upper)
    entropy_lower = Q(0) if not s_left else s_left*(log_bounds(1/s_left)[0]+1-s_left)
    cold_floor = gamma*(Q(887,1000)-4*occupation_min
                        +256*(occupation_min-m1)+16*(occupation_min-m2))+entropy_lower/4

    penalty, dual_exponent = min(
        (entropy_coefficient_upper*(s_right*log_bounds(Q(1+2**j))[1]+Q(1,2**(5+j))), j)
        for j in range(13)
    )
    margin = cold_floor-penalty
    assert margin > Q(1,6000), (index, dual_exponent, margin)
    assert cold_floor+theta/3-entropy_coefficient_upper*Q(3,20)>Q(1,6000)
    margins.append((margin,index,dual_exponent))

assert Q(92,4000)==Q(23,1000)
assert log_bounds(Q(1000,23))[1] < 4
assert Q(23,1000)*5 < Q(3,20)
assert gamma*16**2/1000 > Q(1,8000)
worst, index, exponent = min(margins)
print(f'All 92 rational cells passed. Least bound exceeds 1/6000 at cell {index}, j={exponent}.')
