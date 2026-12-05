"""Independent exact audit. Run python3 -B audit-replay.py; no source writes.

The author checker is imported unchanged. Its mathematical routines are replayed;
the mutable-working-tree equality check is replaced by explicit pinned-object
readback, with the mismatch recorded. No Lean, network, or remote operation.
"""
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import hashlib
import importlib.util
import json
import os
import subprocess
import sys

import sympy as S

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / 'cubic-frontier-next'
EXPECTED = {
    'proof.txt': '9a2f962a2c8b9cd2d15456447035165d77d59e7049511364dd7e2bf975b296d0',
    'check.py': 'd7a10029ddd33adb2e25c5c44751fe949bb98956474067bb224ca61c56deaf4b',
}
for name, digest in EXPECTED.items():
    assert hashlib.sha256((SOURCE/name).read_bytes()).hexdigest() == digest

spec = importlib.util.spec_from_file_location('author_checker', SOURCE/'check.py')
author = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = author
spec.loader.exec_module(author)


def rational(x):
    x = S.simplify(S.expand_complex(x))
    assert x.is_Rational, x
    return F(int(x.p), int(x.q))


def independent_vertices():
    out = set()

    def add(edges=(), loops=(), triangle=False):
        for directions in product((0, 1), repeat=len(edges)):
            w = [F(0)]*16
            for (i, j), reverse in zip(edges, directions):
                if reverse:
                    i, j = j, i
                w[4*i+j] = F(1, 2) if triangle else F(1)
            for i in loops:
                w[5*i] = F(1, 2)
            out.add(tuple(w))

    add(loops=range(4))
    for edge in combinations(range(4), 2):
        add(edges=[edge], loops=[i for i in range(4) if i not in edge])
    for j in (1, 2, 3):
        rest = [i for i in range(1, 4) if i != j]
        add(edges=[(0, j), tuple(rest)])
    for omitted in range(4):
        add(edges=list(combinations([i for i in range(4) if i != omitted], 2)),
            loops=[omitted], triangle=True)
    assert len(out) == 57
    return out


def directed_energy(U, roots, t, jump):
    """Independent spectral-cell evaluation, with target first."""
    K = U.adjoint()*jump*U
    total = sum(r**3 for r in roots)
    cost = sum((t*roots[i]-roots[j])**2*(t*roots[i]+roots[j])
               * S.expand_complex(K[i, j]*S.conjugate(K[i, j]))
               for i in range(4) for j in range(4))
    return rational(S.Rational(9, 4*(1+t**3))*cost/total)


def fixture_cross_checks(witness):
    e = S.Matrix([[0, 1], [0, 0]])
    Jw = S.kronecker_product(e, S.eye(2))
    Jc = S.kronecker_product(S.diag(1, -1), e)
    unsigned = S.kronecker_product(S.eye(2), e)
    V = S.Matrix([[99, 20*S.I], [20*S.I, 99]])/101
    cold = S.kronecker_product(S.eye(2), V)
    W = S.eye(4)
    W[1, 1] = W[2, 2] = S.Rational(9999, 10001)
    W[1, 2] = W[2, 1] = S.Rational(200, 10001)*S.I
    roots = [1, 8, 2, 14]
    total = 3265
    P = V*S.diag(1, 0)*V.adjoint()
    R = S.kronecker_product(S.eye(2), P)
    diameter = F(2743, 3265)
    records = []
    for U, original in zip((cold, cold*W), witness['physical_fixtures']):
        ew = directed_energy(U, roots, 2, Jw)
        ec = directed_energy(U, roots, 16, Jc)
        eu = directed_energy(U, roots, 16, unsigned)
        assert ew == F(original['warm_energy'])
        assert ec == F(original['signed_cold_energy'])
        rho = U*S.diag(*(r**3 for r in roots))*U.adjoint()/total
        Q = U*S.diag(1, 0, 1, 0)*U.adjoint()
        comm = Q*Jw-Jw*Q
        N = rational(S.trace(comm.adjoint()*comm))
        distance = rational(S.trace((R-Q).adjoint()*(R-Q)))
        excess = rational(S.trace(rho*(R-Q)))
        marginal_difference = F(original['s'])-F(9, 3265)
        assert distance <= 2*N
        assert 0 <= marginal_difference <= excess <= diameter*distance/2
        assert marginal_difference <= diameter*N
        linear_penalty = F(1875, 2)*marginal_difference/(4*total*diameter)
        assert ew >= F(6, 653)+linear_penalty
        assert linear_penalty >= F(original['same_marginal_energy_penalty'])
        # Correct interval-comparison direction: lower(actual) > upper(bound).
        actual_lower = F(original['actual_signed_deficit']['lower'])
        bound_upper = F(original['new_same_marginal_bound']['upper'])
        assert actual_lower > bound_upper
        records.append({
            'label': original['label'], 'warm_energy': str(ew),
            'literal_signed_cold_energy': str(ec),
            'unsigned_cold_energy_diagnostic': str(eu),
            'signed_minus_unsigned_cold_energy': str(ec-eu),
            'projection_distance_squared': str(distance),
            'crossing_mass_N': str(N), 'same_state_marginal_difference': str(marginal_difference),
            'optional_linear_penalty': str(linear_penalty),
            'strict_interval_gap_actual_minus_upper_bound': str(actual_lower-bound_upper),
        })
    return records


def rank_and_tie_examples(vertices):
    examples = [
        (1, 0, 0, 0), (2, 1, 0, 0), (4, 2, 1, 0),
        (14, 8, 2, 1), (4, 3, 2, 1), (2, 1, 1, 0),
        (1, 1, 0, 0), (1, 1, 1, 0), (1, 1, 1, 1),
    ]
    e = S.Matrix([[0, 1], [0, 0]])
    Jw = S.kronecker_product(e, S.eye(2))
    out = []
    for data in examples:
        roots = tuple(map(F, data))
        a, b, c, d = roots
        A, B, H = author.expressions(roots)
        raw = min(A, B)
        assert raw <= min(H)
        T = sum(r**3 for r in roots)
        pairs = ((0, 1), (2, 3)) if A <= B else ((0, 2), (1, 3))
        # Density in physical order: warm0=cold columns' low members,
        # warm1=the same columns' high members.
        arranged = [roots[pairs[0][1]], roots[pairs[1][1]],
                    roots[pairs[0][0]], roots[pairs[1][0]]]
        assert directed_energy(S.eye(4), arranged, 2, Jw) == raw/(4*T)
        assert min(author.vertex_cost(v, roots) for v in vertices) == raw
        if A <= B:
            beta = min([(B-A)/2]+[h-A for h in H])
            for v in vertices:
                crossing = sum(v[4*i+j] for i in range(4) for j in range(4)
                               if (i < 2) != (j < 2))
                assert author.vertex_cost(v, roots)-beta*crossing >= A
        out.append({'roots': [str(x) for x in roots],
                    'rank': sum(x > 0 for x in roots),
                    'A': str(A), 'B': str(B), 'H': list(map(str, H)),
                    'physical_attained_minimum': str(raw/(4*T))})
    return out


def physical_obstruction_constraints():
    w = [[F(0) for j in range(4)] for i in range(4)]
    for i, j, z in [(1, 0, F(3, 4)), (2, 0, F(1, 4)),
                    (2, 1, F(1, 4)), (3, 2, F(1, 2)), (3, 3, F(1, 4))]:
        w[i][j] = z
    rows = list(map(sum, w))
    assert w[3][3] == F(1, 4) > rows[3]*(1-rows[3]) == F(3, 16)
    assert sum(w[i][i] > 0 for i in range(4)) == 1
    # (K^2)_{41} has just the nonzero summand K_43 K_31.
    assert [j for j in range(4) if w[3][j]*w[j][0]] == [2]
    assert w[3][2]*w[2][0] == F(1, 8)
    return {'row_masses': list(map(str, rows)),
            'fourth_loop_weight': '1/4', 'fourth_physical_row_coupled_cap': '3/16',
            'single_nonzero_diagonal_violates_trace_K_zero': True,
            'nilpotence_entry_41_only_nonzero_summand_squared_modulus': '1/8'}


def pinned_bindings():
    names = [
        'WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md',
        'WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md',
        'WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION.md',
        'WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_II.md',
        'WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md',
        'WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md',
        'WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md',
    ]
    env = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0')
    bindings = []
    for name in names:
        path = author.PREFIX+name
        data = subprocess.check_output(['git', 'show', author.PIN+':'+path],
                                       cwd=author.REPO, env=env)
        current = (author.REPO/path).read_bytes()
        bindings.append({'git_object': author.PIN+':'+path,
                         'pinned_sha256': hashlib.sha256(data).hexdigest(),
                         'working_sha256': hashlib.sha256(current).hexdigest(),
                         'working_equals_pin': current == data,
                         'pin_is_prefix_of_working': current.startswith(data)})
    return bindings


def main():
    identities = author.symbolic_checks()
    vertices, counts = author.vertices()
    assert set(vertices) == independent_vertices()
    witness = author.fixtures(vertices)
    assert witness['A'] == '120' and witness['B'] == '2160'
    assert witness['H'] == ['4392', '2820', '1404', '2115/2']
    assert all(x['beta_raw'] == '1875/2' for x in witness['physical_fixtures'])
    obstruction = author.obstruction(vertices)
    result = {
        'status': 'PASS_EXACT_MATHEMATICS_WITH_PIN_READ_DIRECTLY',
        'audited_files_sha256': EXPECTED,
        'original_unmodified_main_result': {
            'status': 'FAIL_WORKING_FILE_EQUALS_PIN_ASSERTION',
            'path': author.PREFIX+'WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md',
            'all_prior_mathematical_assertions': 'PASS',
        },
        'symbolic_checks': identities, 'vertex_count': len(vertices), 'vertex_counts': counts,
        'independent_graph_enumeration_equals_author_basic_solutions': True,
        'witness': witness,
        'independent_fixture_cross_checks': fixture_cross_checks(witness),
        'rank_and_tie_replays': rank_and_tie_examples(vertices),
        'triangle_relaxation_obstruction': obstruction,
        'additional_physical_constraints': physical_obstruction_constraints(),
        'pinned_source_bindings': pinned_bindings(),
        'universal_claims_basis': 'analytic audit.txt; examples are not universal proofs',
        'competing_444_used_as_input': False,
        'lean_compiled': False, 'remote_writes': False, 'shared_source_writes': False,
    }
    (HERE/'audit-replay.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'status': result['status'], 'vertices': len(vertices),
                      'mathematical_verdict': 'approve',
                      'rank_and_tie_examples': len(result['rank_and_tie_replays']),
                      'result': str(HERE/'audit-replay.json')}, indent=2))


if __name__ == '__main__':
    main()
