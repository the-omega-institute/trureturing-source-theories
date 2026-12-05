"""Exact arithmetic replay for the first triangular warm orbit certificate."""
from fractions import Fraction as Q

roots = (Q(1), Q(3, 4), Q(1, 4), Q(0))
cost = [[64 * (2 * u - v)**2 * (2 * u + v) for v in roots] for u in roots]
dual = tuple(Q(n, 2) for n in (59, 21, -11, 13))
slack = [[cost[i][j] - dual[i] - dual[j] for j in range(4)] for i in range(4)]
assert slack == [
    [133, 235, 417, 476],
    [0, 60, 170, 199],
    [0, 0, 14, 7],
    [28, 10, 0, -13],
]
assert sum(dual) == cost[1][0] + cost[3][2] == 41
assert sum(1 / slack[i][i] for i in range(3)) < Q(1, 10)
cap = Q(3, 4)
conductances = (Q(10), Q(7), Q(199))
lower_43 = Q(1, 2) - cap * sum(1 / x for x in conductances)
assert lower_43 > Q(3, 10)
assert cap / (conductances[0] * lower_43) < Q(1, 4)
assert 182 * Q(1, 4) < 170

total = sum(x**3 for x in roots)
value = Q(41, 64) / (4 * total)
assert value == Q(41, 368)
raw_triangle = (cost[1][0] + cost[2][0] + cost[2][1] + cost[3][3]) / 2
assert raw_triangle == Q(69, 2) < 41
assert Q(3111, 5120) < Q(41, 64)
margin = Q(71, 156) * value - Q(243, 64000)
assert margin == Q(2693029, 57408000) and margin > 0
print(f"PASS physical minimum {value} and original deficit floor {margin}.")

def check_cross_penalty(roots):
    cost = [[64 * (2 * u - v)**2 * (2 * u + v) for v in roots] for u in roots]
    first = (cost[1][0] + cost[2][0] - cost[2][1]) / 2
    second = cost[1][0] - first
    third = cost[2][0] - first - 1
    dual = (first, second, third, cost[3][2] - third)
    slack = [[cost[i][j] - dual[i] - dual[j] - ((i < 2) != (j < 2))
              for j in range(4)] for i in range(4)]
    assert all(slack[i][j] >= 0 for i in range(4) for j in range(4) if i != j)
    d1, d2, d3 = (slack[i][i] for i in range(3))
    c = -slack[3][3]
    assert min(d1, d2, d3 - c) > 0
    cap = (c - 1 / (1 / d1 + 1 / d2 + 1 / d3)) / 4
    assert cap > 0
    l = min(slack[3][0], slack[3][1])
    m = slack[2][3]
    n = min(slack[0][3], slack[1][3])
    f = min(slack[0][2], slack[1][2])
    assert min(l, m, n) > 0
    omega = Q(1, 2) - cap * (1 / l + 1 / m + 1 / n)
    assert omega > 0 and f > d3 * c * cap / ((d3 - c) * l * omega)
    paired = cost[1][0] + cost[3][2]
    triangle = (cost[1][0] + cost[2][0] + cost[2][1] + cost[3][3]) / 2
    assert triangle < min(paired, cost[2][0] + cost[3][1])
    return paired / (256 * sum(x**3 for x in roots))

assert check_cross_penalty(roots) == value
assert roots[0]**3 / total == Q(16, 23) and roots[2]**3 / total == Q(1, 92)
assert 1 / (64 * 4 * total * Q(16, 23)) == Q(1, 256)
full_rank_value = check_cross_penalty((Q(1), Q(3, 4), Q(1, 4), Q(1, 20)))
print(f"PASS same-marginal slope 1/256 and full-rank minimum {full_rank_value}.")

assert Q(5, 27) > Q(55, 324)
assert Q(7, 27) > Q(3, 12)
assert Q(1, 7) > Q(43, 324)
assert Q(9477, 1136000) < Q(1, 96)
triangle_margin = Q(71, 156) / 96 - Q(243, 64000)
assert triangle_margin == Q(7069, 7488000) > 0
print(f"PASS uniform triangle exclusion, original deficit floor {triangle_margin}.")
