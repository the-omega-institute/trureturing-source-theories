"""Exact residue verification with three types sharing the same pole."""
from sympy import I, Matrix, cancel, diff, limit, symbols

z, y = symbols("z y")
base = z**2 + 1
symmetric_load = base / 2 + 2 * z**2 / base
asymmetric_load = base / 4 + 3 * z**2 / base
root = I * (z + 1) / (z - 1)


def F(exponent):
    return z * (1 + y**(2 * exponent)) / (1 - y**(2 * exponent))


def G(exponent):
    return 2 * z * y**exponent / (1 - y**(2 * exponent))


data = [(2, 1, asymmetric_load), (1, 2, asymmetric_load), (2, 2, symmetric_load)]
residues = []
for b, c, load in data:
    denominator = load + F(b) + F(c)
    assert cancel(denominator.subs(y, root)) == 0
    slope = diff(denominator, y).subs(y, root)
    assert cancel(slope) != 0
    vector = Matrix([G(b), G(c)])
    residue = (-(vector * vector.T).subs(y, root) / (slope * z)).applyfunc(
        lambda entry: limit(cancel(entry), z, 0)
    )
    residues.append(residue)

assert residues[0] == Matrix([[I / 2, 0], [0, 0]])
assert residues[1] == Matrix([[0, 0], [0, I / 2]])
assert residues[2] == Matrix([[I / 4, I / 4], [I / 4, I / 4]])
assert Matrix([[m[0, 0], m[1, 1], m[0, 1]] for m in residues]).det() != 0
print("Three actual shared poles and independent exact normalized residues verified")
