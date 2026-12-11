"""Exact Q(sqrt(2)) replay for the positive mixed-toll rotation."""
from mixed_checks import d, mixed_game, run_word, theta_x, theta_y, r_x, K, F, Z, O

a = K(F(1, 8))
e = d-a
q = O-theta_x
assert Z<a<d and Z<e<q and theta_y+a>d
assert e.a*q.b != e.b*q.a
edges = mixed_game(a)
raw = run_word(edges, (Z, Z, Z), ('Y+', 'R'))
u = min(raw)
z = a
assert raw == (u, u+z, u+z-a)
phases = set()
suffix_gains = set()
for _ in range(320):
    if z < O-e:
        raw = run_word(edges, raw, ('X+', 'R', 'Y+', 'R'))
        z += e
        u -= (theta_x+theta_y)/3
    else:
        raw = run_word(edges, raw, ('X-', 'R', 'X+', 'R', 'Y+', 'R'))
        z += e-q
        u += (q-theta_x-theta_y)/3
    assert raw == (u, u+z, u+z-a)
    if theta_x<z<O-e:
        value = min(run_word(edges, (Z, z, z-a), ('X-', 'R')))
        assert value == q/3-(q-z+a+r_x)
        phases.add(z)
        suffix_gains.add(value)
assert len(phases)==len(suffix_gains)>40
print("PASS: 320 actual positive-excess mixed macros with", len(phases),
      "distinct scores for the common continuation X- R")
