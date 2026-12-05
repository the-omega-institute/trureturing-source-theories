"""Replay the supplied checker, then assert the exact published fixtures."""
from pathlib import Path
import runpy

replay = runpy.run_path(str(Path(__file__).with_name("replay.py")))
Q = replay["Q"]
check = replay["check_cross_penalty"]

for roots, expected in (
    ((Q(1), Q(3, 4), Q(1, 4), Q(0)), Q(41, 368)),
    ((Q(1), Q(3, 4), Q(1, 4), Q(1, 20)), Q(5063, 46004)),
):
    assert check(roots) == expected
    k = [[(2*u-v)**2*(2*u+v) for v in roots] for u in roots]
    total = sum(x**3 for x in roots)
    paired = k[1][0] + k[3][2]
    other = k[2][0] + k[3][1]
    triangle = (k[1][0]+k[2][0]+k[2][1]+k[3][3])/2
    assert triangle < min(paired, other)
    assert paired/(4*total) == expected
    first = 32*(k[1][0]+k[2][0]-k[2][1])
    dual = (first, 64*k[1][0]-first, 64*k[2][0]-first-1,
            64*k[3][2]-(64*k[2][0]-first-1))
    slack = [[64*k[i][j]-dual[i]-dual[j]-int((i<2)!=(j<2))
              for j in range(4)] for i in range(4)]
    assert slack[0][0] == 133 and slack[1][1] == 60 and slack[2][2] == 16
    if roots[3] == 0:
        assert slack == [[133,235,417,474], [0,60,170,197],
                         [0,0,16,7], [26,8,0,-15]]
        spread = (roots[0]**3-roots[3]**3)/total
        assert (roots[2]**3+roots[3]**3)/total == Q(1,92)
        assert 1/(256*total*spread) == Q(1,256)
    else:
        assert total == Q(11501,8000) and paired == Q(5063,8000)
        assert other == Q(5873,8000) and triangle == Q(2157,4000)
        assert slack[3][3] == -Q(1748,125)
        assert (min(slack[3][0:2]), slack[2][3],
                min(slack[0][3],slack[1][3]),
                min(slack[0][2],slack[1][2])) == (
                    Q(112,25),Q(828,125),Q(23758,125),170)
    print(f"PASS exact physical fixture {expected}; triangle cost strictly below both paired costs.")
print("PASS modified slack matrices, faithful 5063/46004, and same-state slope 1/256.")
