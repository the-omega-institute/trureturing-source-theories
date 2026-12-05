from fractions import Fraction as Q


def unit_log_bounds(x, terms=24):
    assert 1 <= x <= 2
    z = (x - 1) / (x + 1)
    lower = 2 * sum(z ** (2*j + 1) / (2*j + 1) for j in range(terms))
    remainder = 2*z**(2*terms + 1) / ((2*terms + 1)*(1-z*z))
    return lower, lower + remainder


def root_bounds(x, steps=60):
    assert 0 <= x <= 1
    lower, upper = Q(0), Q(1)
    for _ in range(steps):
        middle = (lower + upper) / 2
        if middle**3 < x:
            lower = middle
        else:
            upper = middle
    assert lower**3 <= x <= upper**3
    return lower, upper


log2_low, log2_high = unit_log_bounds(Q(2))
alpha16_upper = Q(255, 1456) / log2_low
assert alpha16_upper < Q(253, 1000) < Q(13, 50)
assert 4*log2_high < Q(11, 60)*16
assert Q(4, 9)*Q(13, 50)*(1 + Q(1, 16**3)) < Q(3, 25)
assert Q(16**2 - 1, 16**2 + 16 + 1) > Q(9, 10)
assert (Q(15, 8)/3)**3 < Q(1, 4)
assert Q(5, 8)*(1 + Q(1, 16)) < Q(9, 11)

q0, q1, v0 = Q(7, 20), Q(13, 25), Q(29, 200)
assert q0 < q1 < 1-q0
assert Q(20, 7)**7 * Q(20, 13)**13 > Q(191, 100)**20
assert 2*v0*(1-2*v0) < Q(91, 200)**2
assert 2*(1-4*v0) > Q(1, 2)
omega_upper = Q(123, 100)
assert omega_upper**3 > (1-q0)/q0
assert 1 - 2*omega_upper/3 == Q(9, 50)
assert 1 - omega_upper**2/3 > 0
assert 16**2*Q(9, 50) > 4
quadratic = q0*(1-omega_upper) + Q(5, 8)*v0
linear = q0*(1-omega_upper**2) + Q(5, 8)*v0
constant = Q(22, 25) - 4*q0
assert (quadratic, linear, constant) == (Q(81, 8000), -Q(8889, 100000), -Q(13, 25))
assert quadratic > 0 and 32*quadratic + linear > 0
assert 256*quadratic + 16*linear + constant == Q(4061, 6250) > Q(1, 2)
assert ((1-q1)/q1) < Q(39, 40)**3
assert 16**2/Q(40)-4 > 0
assert Q(22, 25) + q1*(16**2/Q(40)-4) > Q(1, 2)

for mass, left, right, alpha_bound, floor, target in (
    (Q(9, 50), Q(5646, 10000), Q(5647, 10000), Q(253, 1000),
     Q(6838120919, 1800000000000), Q(1, 300)),
    (Q(1, 6), Q(550, 1000), Q(551, 1000), Q(13, 50),
     Q(540559804447, 18000000000000), Q(1, 40)),
):
    other = Q(9999, 10000)
    assert 0 < left**3 < mass < right**3 and right < other
    assert other**3 < 1-mass/16**3
    assert mass*(1 + Q(1, 16**3)) < 1
    score = (other-right)**2*(other+left)
    score -= (Q(4, 9)*alpha_bound + mass)*(1+Q(1, 16**3))
    assert score == floor > target

q = Q(1, 23000)
left, right = root_bounds(q)
other_left, _ = root_bounds(1-q)
gamma = Q(9, 4*(1+16**3))
energy_lower = gamma*(other_left-16*right)**2*(other_left+16*left)
assert other_left > 16*right
log_ref_upper = unit_log_bounds(1+Q(1, 16**3))[1]
field_upper = alpha16_upper*log_ref_upper + Q(765, 364)*q
assert energy_lower-field_upper > Q(1, 100000)
assert q < Q(9, 50*16**3) < Q(1, 1+16**3)
assert Q(7, 20) < Q(7, 15)

assert Q(1, 4)-Q(2, 40) == Q(1, 5)
assert q0*Q(1, 5)-Q(1, 100) == Q(3, 50)
assert gamma/2 == Q(9, 8*4097)
for m in (2, 4, 8, 16):
    conditional = [Q(2*i, m*(m+1)) for i in range(1,m+1)]
    assert sum(conditional) == 1 and min(conditional)>0
    assert len(set(m*x for x in conditional)) == m
print('All rational occupation, faithful example and likelihood checks passed.')
