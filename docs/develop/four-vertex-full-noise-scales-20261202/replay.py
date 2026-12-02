from sympy import Matrix, Rational, factorial, simplify, sqrt, symbols
from sympy import chebyshevt, cos, pi


s = symbols("s")
for rank in range(1, 6):
    nodes = [(1 - cos(pi * i / rank)) / 2 for i in range(rank + 1)]
    weight_sum = 0
    for i, node in enumerate(nodes):
        denominator = 1
        for j, other in enumerate(nodes):
            if i != j:
                denominator *= node - other
        signed_weight = simplify((-1) ** (rank - i) / denominator)
        assert signed_weight.is_positive
        weight_sum += signed_weight
        assert simplify(chebyshevt(rank, 2 * node - 1) - (-1) ** (rank - i)) == 0
    assert simplify(weight_sum - 2 ** (2 * rank - 1)) == 0

centered_laplacian = Matrix(
    [[32, -sqrt(2), 0], [-sqrt(2), Rational(63, 2), Rational(1, 256)],
     [0, Rational(1, 256), Rational(65, 2)]]
)
centered_port = Matrix([sqrt(3) / 2, 0, 0])
target = Matrix([-6 / sqrt(42), 0, 1 / sqrt(7)])
jets = [(-centered_laplacian) ** j * centered_port / factorial(j) for j in range(6)]
matrix = Matrix.vstack(*(jets[j].T for j in (3, 4, 5)))
direction = matrix.inv()[:, 2].applyfunc(simplify)
assert matrix * direction == Matrix([0, 0, 1])
gain = simplify(target.dot(direction))
expected = (
    12956325508499374560 * sqrt(14) + 89553749954471699374080 * sqrt(42)
) / 2101512137030184983336953
assert simplify(gain - expected) == 0
assert gain.is_positive
print("Extremal interpolation weights and physical quintic gain verified exactly.")
