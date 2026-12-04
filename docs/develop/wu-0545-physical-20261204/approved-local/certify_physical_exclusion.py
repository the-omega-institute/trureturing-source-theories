"""Exact two-step same-state exclusion of the saved Wu parent-6253 box.

Run: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3.12 -B certify_physical_exclusion.py
No partition reader, cover, numerical optimizer, subprocess, or external write.
"""
import contextlib
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import resource
import sys
import time
from fractions import Fraction as Q

assert sys.version_info[:2] == (3, 12) and not sys.flags.optimize
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
PARENT = ROOT.parent / 'next-wu-below-0550-analytic-20261204'
FOLLOW = PARENT / 'followup'
OLD = ROOT.parent / 'next-wu-below-0570-20261204'
DOCS = Path('/Users/macstudio/omega/trureturing-source-theories/docs/develop')
PUB74 = DOCS / 'wu-0550-sharp-20261204'
PUB401 = DOCS / 'wu-05495-transport-20261204'
sys.path.insert(0, str(FOLLOW))
import relaxed0545 as F

C, I = F.C, F.I


def identity(path):
    data = path.read_bytes()
    return dict(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())


def atomic_json(path, value):
    temporary = path.with_name(path.name + '.tmp')
    temporary.write_text(json.dumps(value, sort_keys=True, indent=2) + '\n')
    temporary.replace(path)


def source_audit(obstacle):
    # Bind exactly the saved failure and its executable inputs, without
    # replaying even one accepted parent or reading an accepted partition.
    for name, expected in obstacle['artifacts'].items():
        assert identity(FOLLOW / name) == expected, name
    inherited = json.loads((PARENT / 'source-check.json').read_text())
    for name, expected in inherited['local_inputs'].items():
        assert identity(OLD / name) == expected, name
    equalities = [
        (OLD / name, PUB74 / name)
        for name in ['sharp_replay.py', 'proof.txt', 'sharpening.txt',
                     'sharp-validation.json']
    ] + [
        (PARENT / 'certificate.py', PUB401 / 'certificate.py'),
        (FOLLOW / 'certificate.py', PUB401 / 'followup/certificate.py'),
    ]
    for left, right in equalities:
        assert left.read_bytes() == right.read_bytes(), (left, right)
    # Run the original portable source/AST/retained-validation check in this
    # process. Its main() reads files and emits JSON; it runs no cover.
    path = PUB74 / 'verify-source.py'
    spec = importlib.util.spec_from_file_location('published_wu_source_check', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    captured = io.StringIO()
    with contextlib.redirect_stdout(captured):
        module.main()
    original = json.loads(captured.getvalue())
    assert original['status'] == 'PASS'
    # The original exact scalar/CAR audit checks the literal Jw and signed Jc.
    # The new argument below uses only warm energy; it never replaces Jc.
    algebra = C.R.algebra_audit()
    delivery = json.loads((PARENT / 'publication/delivery-receipt.json').read_text())
    assert delivery['pr'].endswith('/401') and delivery['status'] == 'delivered'
    assert delivery['merge_commit'] == 'c6e7c987a0dc97f45a90a378347ca41ac8e43e67'
    return dict(
        original_portable_source_check=original,
        original_scalar_and_signed_CAR_audit=algebra,
        publication_401=dict(pr=delivery['pr'], merge_commit=delivery['merge_commit'],
                             evidence='retained local delivery receipt, no fresh network read'),
        exact_published_file_equalities=[str(left) for left, _ in equalities],
        accepted_partition_opened=False,
        accepted_numeric_certificates_replayed=False)


def refined_parameters(s, v, rbar):
    """Valid simultaneous parameters whenever the SAME state's r <= rbar.

    rbar bounds both ||X||^2+||F||^2 and ||F||^2. The c-bound is from
    marginal diagonality. Lemmas 74.2/74.3 then supply beta and epsilon.
    """
    u = s * (1-s) * v
    eta, b0 = s-u, 1-s-u
    d = 1-4*u/b0
    assert u.lo > 0 and eta.lo > 0 and d.lo > 0
    assert (b0-rbar).lo > 0
    beta = ((b0-rbar).sqrt()-I(8).sqrt()*rbar.sqrt())/3
    g = beta-eta.sqrt()
    assert g.lo > 0
    dg = (g**2+4*u).sqrt()
    epsilon = (2*u/(dg*(dg+g))).sqrt().cap(s.sqrt()/beta)
    chi = 2*rbar/(b0+rbar)
    assert 0 <= chi.lo <= chi.hi < C.SCALE
    assert 0 <= epsilon.lo <= epsilon.hi < C.SCALE//2
    a2 = 9*(1-4*epsilon**2)*(1-chi)
    assert a2.lo > 0
    z = I(2).sqrt()*(eta.sqrt()/beta).cbrt()
    assert 0 <= z.lo <= z.hi < C.SCALE
    f = (1-z)**2*(1+4*z+z**2)/(9*(1+z+z**2)**2)
    kappa = f/4
    assert kappa.lo > 0
    gain = kappa*a2*d/(d+36*kappa*epsilon**2)
    return dict(beta=beta, epsilon=epsilon, chi=chi, z=z, kappa=kappa,
                a_squared=a2, d=d, completed_gain=gain)


def main():
    start = time.monotonic()
    obstacle_path = FOLLOW / 'obstacle-0545.json'
    obstacle = json.loads(obstacle_path.read_text())
    assert obstacle['status'] == 'PASS_RELAXED_BOUND_OBSTACLE'
    audit = source_audit(obstacle)
    box = obstacle['residual']
    assert box['failed_parent_index'] == 6253 and box['old_journal_id'] == [991, 6]
    sa, sb = map(Q, box['s'])
    vl, vr = map(Q, box['v'])
    qa, qb = map(Q, box['q'])
    ka, kb = map(Q, box['energy_ratio'])
    assert (sa+sb)/2 == Q(6267, 5120000) and sb-sa == Q(2, 10**12)
    assert (vl+vr)/2 == Q(635640679779, 10**12) and vr-vl == Q(2, 10**10)
    assert (ka+kb)/2 == Q(2045483626773, 10**12) and kb-ka == Q(2, 10**10)
    assert qa == Q(109, 2000) and qb-qa == Q(1, 10**10)
    s, v, k = I(sa, sb), I(vl, vr), I(ka, kb)
    u = s*(1-s)*v
    assert u.lo > 0 and (k*u).hi*3 < C.SCALE
    assert 0 < sa < sb < qa < qb < 1-sb and 0 < vl < vr < 1
    assert Q(783, 640000) <= sa < sb <= Q(627, 512000)
    assert Q(101, 160) <= vl < vr <= Q(51, 80)

    # Stage 1. Keep the actual r in the inherited warm quadratic, rather
    # than minimizing it away and forgetting its distance from the minimizer.
    old = F.gain_functions(sa, sb, vl, vr, ka, kb, details=True)
    assert old['completion'].show() == obstacle['conditional_energy_gain_completion']
    a, b, d, kap = old['a'], 6*old['epsilon'], old['d'], old['gap']/4
    xcut = I(Q(1, 100))
    assert d.lo > 0 and kap.lo > 0 and b.lo > 0
    at_cut = a-b*xcut
    assert at_cut.lo > 0
    half_derivative = (d+kap*b**2)*xcut-kap*a*b
    assert half_derivative.lo > 0
    cut_gain = d*xcut**2+kap*at_cut**2
    cut_gap = cut_gain-(k-2)
    assert Q(cut_gap.lo, C.SCALE) > Q(26, 10**7)
    # G(x)=d*x^2+kap*(a-b*x)_+^2 is increasing for x>=1/100:
    # its derivative is positive up to a/b by the half_derivative check,
    # and thereafter equals 2*d*x. Therefore x<1/100 for any actual state.

    # Stage 2. Apply the SAME physical energy inequality again, now with
    # valid smaller residual bounds. No two energy inequalities are added.
    rbar = u/10000
    new = refined_parameters(s, v, rbar)
    improved_gain = new['completed_gain']
    contradiction = improved_gain-(k-2)
    assert Q(improved_gain.lo, C.SCALE) > Q(463, 10000)
    assert Q(contradiction.lo, C.SCALE) > Q(818, 10**6)

    result = dict(
        status='PASS_PHYSICAL_BOX_INFEASIBLE',
        statement='No trace-one complex PSD 4x4 density realizes the saved closed q,s,v,E/u box.',
        exact_closed_box=box,
        physical_jumps=dict(warm='e tensor I', cold='Z tensor e',
                            basis='warm-first 00,01,10,11',
                            gamma_t='9/[4(1+t^3)]'),
        physical_scope=dict(arbitrary_complex_coherence=True, joint_ranks=[1,2,3,4],
                            singular_and_repeated_spectra=True,
                            cold_sign_unchanged=True,
                            exclusion_uses_warm_energy_only=True,
                            q_not_needed_in_the_contradiction=True),
        stage1=dict(
            warm_inequality='E/u-2 >= d*x^2+kappa*(a-b*x)_+^2, x=sqrt(r/u)',
            old_completed_gain=old['completion'].show(),
            coefficients={n: z.show() for n, z in [('a',a),('b',b),('d',d),('kappa',kap)]},
            x_cut='1/100', positive_part_at_cut=at_cut.show(),
            half_derivative_at_cut=half_derivative.show(),
            warm_gain_at_cut=cut_gain.show(),
            gain_at_cut_minus_box_excess_cap=cut_gap.show(),
            analytic_tail_monotonicity=True,
            necessary_same_state_residual_ratio='r/u < 1/10000'),
        stage2=dict(
            residual_upper=rbar.show(),
            simultaneous_parameters={n:z.show() for n,z in new.items()},
            conditional_energy_ratio_lower=(2+improved_gain).show(),
            conditional_gain_minus_box_excess_cap=contradiction.show(),
            simple_exact_contradiction_gap_lower='409/500000',
            conditional_lower_not_asserted_unconditionally=True),
        physical_deficit_sign_claimed=False,
        physical_counterexample_claimed=False,
        full_occupation_slab_completed=False,
        whole_failed_parent_completed=False,
        new_independent_review=False,
        lean_or_official_acceptance=False,
        arithmetic='original 10^-24 outward integer intervals; directed integer square/cube roots; exact rational comparisons',
        accepted_partition_replayed=False,
        interval_sweeps=0, numeric_optimizers=0,
        computation_processes=1, external_writes=False,
        source_audit=audit,
        immutable_inputs={str(p):identity(p) for p in [obstacle_path,
            FOLLOW/'relaxed0545.py', FOLLOW/'proof-0545.txt',
            PARENT/'proof.txt', PUB74/'verify-source.py',
            PUB401/'proof.txt', PUB401/'followup/proof.txt']},
        own_sources={p.name:identity(p) for p in [ROOT/'proof.txt', Path(__file__).resolve()]},
        observed_wall_seconds=time.monotonic()-start,
        maximum_resident_set_size_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    atomic_json(ROOT/'physical-exclusion.json', result)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
