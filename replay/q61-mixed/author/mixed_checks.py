"""Replay the mixed-toll results with the independent original-edge matrices."""
import replay

K, F, Z, O = replay.K, replay.F, replay.Z, replay.O
theta_x = K(0, F(1, 2))
r_x = K(0, F(1, 4))
theta_y = K(0, F(1, 3))
d = theta_x-r_x


def mixed_game(a_y):
    edges = {'R': replay.R, 'L': replay.L,
             'UI': tuple(tuple(x-10 for x in row) for row in replay.R)}
    for axis, theta, r in (('X', theta_x, r_x), ('Y', theta_y, theta_y+a_y)):
        for sign in '+-':
            edges[axis+sign] = replay.physical(theta, r, axis, minus=sign=='-')
            edges['U'+axis+sign] = replay.physical(theta, r, axis, minus=sign=='-', prep=True)
    return edges


def run_word(edges, state, word):
    for label in word:
        state = replay.row(state, edges[label])
    return state


def check_seam():
    edges = mixed_game(Z)
    state, x = (Z, Z, Z), Z
    minus_count = 0
    distinguishable = set()
    for k in range(256):
        minus = x >= O-d
        state = run_word(edges, state, ('X-' if minus else 'X+', 'R', 'Y+', 'R'))
        x = x+d-(O if minus else Z)
        minus_count += minus
        gain = -(k+1)*(theta_x+theta_y)/3+K(minus_count)/3
        assert state == (gain, gain+x, gain+x)
        if Z < x < O-d:
            suffix = min(run_word(edges, (Z, x, x), ('X-', 'R')))
            assert suffix == (O-theta_x)/3-(O-d-x)
            distinguishable.add(suffix)
    assert len(distinguishable) > 100
    print('PASS: 256 actual mixed-seam macros with', len(distinguishable),
          'distinct witnessed continuation gains')


def check_high_axis():
    for a_y in (O, O + O/3):
        edges = mixed_game(a_y)
        nodes, arcs, roots = replay.graph(edges)
        value, _, _ = replay.maximum_cycle_mean(nodes, arcs)
        for root, start in zip(roots, replay.STARTS):
            scores = replay.horizon_graph(nodes, arcs, root, 4)
            assert scores == replay.literal_horizons(edges, start, True, 4)
        print('PASS: mixed always-reset a_Y =', a_y, 'has', len(nodes),
              'physical states and exact value', value)


if __name__ == '__main__':
    check_seam()
    check_high_axis()
