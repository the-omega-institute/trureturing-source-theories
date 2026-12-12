"""Replay the strict clipped versus eventually uncut separation exactly."""
from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "q61-three-next"))
from replay import K, P, N, J, S, Z, matrices, execute

p, q, radius = S, K(1), K(F(5, 4))
h = K(F(9, 20))
params = p, q, radius, h*p, -h*q, Z
width = 2*radius
full = K(F(5, 12), F(-1, 30))
uncut = K(0, F(9, 40))
assert full > uncut > K(F(9, 32))

for a in range(3):
    for b in range(3-a):
        k = a+b
        shift = a*p-b*q
        rate = (h*shift-max(Z, abs(shift)-width)/2)/(k+1)
        assert rate <= full
        if abs(shift) <= width:
            assert rate <= uncut

phase, _, clips = execute([N, N], Z, params)
assert phase == -radius and clips == 1
phase, gain, clips = execute([P, P, J], phase, params)
assert phase == -radius and clips == 1 and gain == 3*full
phase, gain, clips = execute([P, J, P, J], -radius, params)
assert phase == -radius and clips == 0 and gain == 4*uncut

# Execute independently in both columns of the raw physical matrices.
def apply_raw(row, word):
    raw = matrices(*params)
    for letter in word:
        row = tuple(min(row[i]+raw[letter][i][j] for i in (0, 1))
                    for j in (0, 1))
    return row

head = apply_raw((Z, Z), [N, N])
tail = apply_raw(head, [P, P, J])
assert all(tail[j]-head[j] == 3*full for j in range(2))
tail_uncut = apply_raw(head, [P, J, P, J])
assert all(tail_uncut[j]-head[j] == 4*uncut for j in range(2))
print("full", full.data())
print("eventually uncut", uncut.data())
print("one strict clip per full optimal period")
