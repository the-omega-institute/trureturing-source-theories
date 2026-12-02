"""Verify explicit certificates with rational and Q(sqrt(2)) arithmetic only."""
from exact_explore import *
from itertools import product
from pathlib import Path
import json

rho = (29*ROOT-41)/96
value = (29-17*ROOT)/96
reset_d = {'0': (994-703*ROOT)/240,
           'L': (-194+137*ROOT)/240, 'u': Z, 'start': Q(1)}
origins = {'0': Z, 'L': L, 'u': a+eps, 'start': HALF}
by_name = {edge[0]: edge for edge in edges}
words = {'P': ('p1', 'p2'), 'Q': ('q1', 'q2'), 'r': ('r',)}
period = 'QQPQPQQPQPQP'


def matrix(edge):
    _, _, _, displacement, gain, lo, hi = edge
    return ((gain+displacement/2, gain+displacement/2+HALF-lo),
            (gain-displacement/2+hi-HALF, gain-displacement/2))


def score_step(v, edge):
    mat = matrix(edge)
    return tuple(min(v[i]+mat[i][j] for i in range(2)) for j in range(2))


def macro(x, name):
    loss = Z
    state = ('A', x)
    for label in words[name]:
        state, step_loss = physical_step(state, by_name[label])
        loss += step_loss
    assert state[0] == 'A'
    return state[1], loss, len(words[name])


def chains():
    result = {}
    for label, origin in origins.items():
        xs = [origin]
        while xs[-1] >= eps:
            x = xs[-1]
            assert x != b
            xs.append(x+a if x < b else x-b)
            assert len(xs) < 100
        result[label] = xs
    return result


def closed_phase_certificate():
    xs = chains()
    phases = {}
    for label, chain in xs.items():
        for j, x in enumerate(chain):
            assert x not in phases
            phases[x] = (reset_d[label]-2*j*rho, label, j)
    assert len(phases) == 36
    assert a in phases
    assert all(-Q(1) <= row[0] <= Q(1) for row in phases.values())
    rows, tight = [], 0
    for x, (d, label, j) in phases.items():
        for name in words:
            y, loss, duration = macro(x, name)
            assert y in phases
            residual = loss-rho*duration+d-phases[y][0]
            assert residual >= Z
            tight += residual == Z
            rows.append({'source': x.pair(), 'chain': label, 'index': j,
                         'label': name, 'destination': y.pair(),
                         'duration': duration, 'loss': loss.pair(),
                         'certificate_residual': residual.pair()})
    return xs, phases, rows, tight


def compressed_returns(xs):
    rows = []
    minima = []
    for source in ('0', 'L', 'u'):
        grouped = {}
        for j, x in enumerate(xs[source]):
            acts = [('r', '0', 1+cm*x, 2*j+1)]
            if x < b:
                acts.append(('Qlow', '0', cp*(b-x), 2*j+2))
            if x < eps:
                acts.append(('Plow', 'u', cp*(eps-x), 2*j+2))
            elif x > b:
                acts.append(('Pupper', 'L', cm*(x-b), 2*j+2))
            for name, target, loss, duration in acts:
                reduced = loss-rho*duration
                residual = reduced+reset_d[source]-reset_d[target]
                assert residual >= Z
                row = {'source': source, 'index': j, 'kind': name,
                       'destination': target, 'duration': duration,
                       'loss': loss.pair(), 'reduced': reduced.pair(),
                       'residual': residual.pair()}
                rows.append(row)
                if name not in grouped or reduced < grouped[name][0]:
                    grouped[name] = (reduced, row)
        minima += [entry[1] for entry in grouped.values()]
    return rows, minima


def check_physical_graph():
    states, arcs = graph()
    # Direct column minima independently verify all reachable physical arcs.
    for i, j, name, loss in arcs:
        src, x = states[i]
        dst, y = states[j]
        v = ((x-HALF)/2, -(x-HALF)/2)
        w = score_step(v, by_name[name])
        assert w[0]-w[1]+HALF == y
        gain = sum(w, Z)/2
        assert gain == lam+h*(y-x)+offsets[dst]-offsets[src]-loss
    found, _ = minimum_mean(len(states), arcs)
    assert found == rho
    d, tight = potential(len(states), arcs, rho)
    cycle = tight_cycle(len(states), tight)
    assert len(cycle) == 24
    assert sum((arc[3] for arc in cycle), Z) == 24*rho
    return {'states': [{'vertex': v, 'phase': x.pair(), 'potential': d[i].pair()}
                       for i, (v,x) in enumerate(states)],
            'arcs': [{'source': i, 'destination': j, 'label': name, 'loss': loss.pair()}
                     for i,j,name,loss in arcs],
            'tight_arc_count': len(tight)}


def lower_certificate():
    x, loss = L, Z
    strict = []
    physical_strict = []
    physical_state = ('A', L)
    physical_index = 0
    assert period.count('P') == 5 and period.count('Q') == 7
    for j, name in enumerate(period):
        x, ell, _ = macro(x, name)
        loss += ell
        if ell != Z:
            strict.append(j)
        for label in words[name]:
            edge = by_name[label]
            next_state, _ = physical_step(physical_state, edge)
            if physical_state[1]+edge[3] != next_state[1]:
                physical_strict.append({'index': physical_index, 'label': label})
            physical_state = next_state
            physical_index += 1
    assert x == L and strict == [11] and loss == 24*rho
    assert physical_strict == [{'index': 23, 'label': 'p2'}]
    assert 5*a-7*b == 17*ROOT/2-12
    assert loss == cm*(17*ROOT/2-12)
    # Same legal word, true all-zero Bob start and free terminal readout.
    v = (Z, Z)
    for name in words['P']:
        v = score_step(v, by_name[name])
    for n in range(4):
        assert v[0]-v[1]+HALF == L
        assert min(v) == Q(F(3, 4))-ROOT/2+24*n*value
        for symbol in period:
            for name in words[symbol]:
                v = score_step(v, by_name[name])
    return {'macro_word': period, 'duration': 24, 'P_count': 5, 'Q_count': 7,
            'total_centered_loss': loss.pair(), 'strict_clip_macro_index': strict[0],
            'strict_physical_clips': physical_strict,
            'phase': L.pair(), 'gain': (24*value).pair(),
            'physical_prelude': ['p1', 'p2']}


def exhaustive_bob(max_horizon=6):
    count = 0
    for start in ('A', 'B', 'C'):
        frontier = [(start, (), (Z, Z))]
        for n in range(1, max_horizon+1):
            new = []
            for src, word, v in frontier:
                for edge in edges:
                    if edge[1] != src:
                        continue
                    w = word+(edge,)
                    updated = score_step(v, edge)
                    brute = min(sum((matrix(e)[path[i]][path[i+1]]
                                     for i,e in enumerate(w)), Z)
                                for path in product((0,1), repeat=n+1))
                    assert min(updated) == brute
                    new.append((edge[2], w, updated))
                    count += 1
            frontier = new
    return count


def main():
    assert lam-rho == value and rho > (2-ROOT)/128000
    assert Z < rho < Q(F(1,1000))
    xs, phases, arc_rows, tight_count = closed_phase_certificate()
    return_rows, minima = compressed_returns(xs)
    physical = check_physical_graph()
    lower = lower_certificate()
    bob_count = exhaustive_bob()
    certificate = {
        'arithmetic': 'p+q*sqrt(2), encoded as [p,q] rational strings; exact signs by squaring',
        'epsilon': eps.pair(), 'value': value.pair(), 'loss_per_physical_edge': rho.pair(),
        'reset_potentials': {s: d.pair() for s,d in reset_d.items()},
        'chains': {s: [x.pair() for x in chain] for s,chain in xs.items()},
        'macro_arcs': arc_rows, 'first_clip_returns': return_rows,
        'first_clip_group_minima': minima, 'lower_certificate': lower,
        'independent_physical_graph': physical,
        'checks': {'closed_A_phases': len(phases), 'macro_inequalities': len(arc_rows),
                   'tight_macro_inequalities': tight_count,
                   'first_clip_arrows': len(return_rows),
                   'physical_states': len(physical['states']),
                   'physical_arcs': len(physical['arcs']),
                   'all_Alice_words_tested_with_all_Bob_endpoints': bob_count,
                   'brute_force_max_horizon': 6}}
    Path('certificate.json').write_text(json.dumps(certificate, indent=2)+'\n')
    print(json.dumps({'status': 'PASS', 'value': value.pair(), 'rho': rho.pair(),
                      **certificate['checks'], 'period': period}, indent=2))


if __name__ == '__main__':
    main()
