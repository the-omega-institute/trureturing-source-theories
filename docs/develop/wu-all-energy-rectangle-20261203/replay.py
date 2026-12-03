from fractions import Fraction as Q
from math import factorial

def exponential_sum(x, order):
    return sum((x**j / factorial(j) for j in range(order + 1)), Q(0))

value = Q(31, 5)
truncation = 28
tail = value**(truncation+1) / factorial(truncation+1) / (1 - value/(truncation+2))
assert exponential_sum(value, truncation) + tail < 500
assert exponential_sum(Q(3), 7) > 17
assert exponential_sum(Q(7), 10) > 500
assert 2*Q(71,156)/Q(255,1456)==Q(3976,765)>5

def mixed(xi, a, b):
    return (a + (1-a)*xi)*(1-(1-b)*xi)

def derivative(xi, a, b):
    return (1-a)*(1-(1-b)*xi) - (1-b)*(a+(1-a)*xi)

cells = [
    (Q(1,600), Q(11,6000), Q(153,1250), Q(75719356956391333,36008789062500000000)),
    (Q(11,6000), Q(1,500), Q(63,500), Q(262652735562353999,115228125000000000000)),
]
q = Q(1,10)
gamma = Q(9,4*4097)
for s_low, s_high, x, expected in cells:
    assert x**3 >= s_high
    assert derivative(Q(1,5), x*x, x)>0 and derivative(Q(1,5), x, x*x)>0
    assert -4+256*(1-derivative(0, x*x, x))+16*(1-derivative(0, x, x*x))>0
    xi = q - Q(3,5)*s_low
    m1, m2 = mixed(xi,x*x,x), mixed(xi,x,x*x)
    lower = gamma*(Q(887,1000)-4*q+256*(q-m1)+16*(q-m2))+s_low*(Q(31,5)+1-s_low)/4
    assert lower == expected and lower > Q(21,10000)
cost = Q(51,200)*(Q(3,500)+Q(1,512))
assert cost==Q(25959,12800000)
assert Q(21,10000)-cost==Q(921,12800000)>Q(1,15000)
assert Q(21,10000)+Q(71,468)-Q(51,200)*Q(8,500)>Q(1,15000)
print('Exact two-cell cold floors and all-energy entropy comparisons passed.')
