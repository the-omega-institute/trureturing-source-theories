"""Read pinned sources and record exact replay evidence without modifying inputs."""
import contextlib
from datetime import datetime, timezone
from fractions import Fraction as Q
import hashlib
import io
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import time
from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
AUTHOR = HERE.parent / 'wu-discord-frontier-20261205'
THEORY = Path('/Users/macstudio/omega/trureturing-source-theories')
MAIN = Path('/Users/macstudio/omega/trureturing')
PIN = 'e8b6a13f30565ab3808f57664a5ca8c1f51775ab'
MAIN_PIN = 'ff5cc20af238d94fae6537e4e06d3f1e61112957'
PREFIX = 'docs/develop/theory/ContextualSpacetimeQuantum/'
WU_HTML = Path('/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/next-wu-exceptional-gibbs-four-root-20261203/wu-v1.html')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def git(repo, *args):
    env = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0')
    return subprocess.check_output(['git', '-C', str(repo), *args], env=env)


def write_json(name, obj):
    (HERE/name).write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n')


def enclosure(value):
    """Outward rounding to exact multiples of 10^-18, using integer arithmetic."""
    if isinstance(value, Q):
        lo = hi = value
    else:
        lo, hi = value.lo, value.hi
    scale = 10**18
    lower = (lo.numerator*scale)//lo.denominator
    upper = -((-hi.numerator*scale)//hi.denominator)
    return {'lower': str(Q(lower, scale)), 'upper': str(Q(upper, scale)),
            'midpoint_display_only': format(float((lo+hi)/2), '.16g')}


def replay():
    source = AUTHOR/'replay.py'
    before = source.read_bytes()
    saved = {}

    def profile(frame, event, arg):
        if event == 'return' and frame.f_code.co_name == 'verify' and Path(frame.f_code.co_filename).resolve() == source.resolve():
            saved.update(frame.f_locals)

    output = io.StringIO()
    started = time.monotonic()
    sys.setprofile(profile)
    try:
        with contextlib.redirect_stdout(output):
            module = runpy.run_path(str(source), run_name='__main__')
    finally:
        sys.setprofile(None)
    elapsed = time.monotonic()-started
    assert source.read_bytes() == before
    (HERE/'exact-replay.stdout.txt').write_text(output.getvalue())
    a1, a2, b1, b2 = (saved[k] for k in ['a1','a2','b1','b2'])
    s = saved['s']
    # Literal signed cold energy for the original warm-diagonal 4x4 state.
    # The two cold jumps are e and -e, so their two mixed signs cancel.
    cold_actual = saved['gamma']*(4096*s+1-s
        -256*(a2[0]*a1[1]+b2[0]*b1[1])
        -16*(a1[0]*a2[1]+b1[0]*b2[1]))
    # tau=d_w exactly, hence D(rho||d_w tensor d_c)=I(W:C)+D(sigma||d_c).
    actual_relative_entropy = saved['eig_loss']+saved['cold_entropy']
    delta_actual = saved['warm']+cold_actual-saved['alpha']*actual_relative_entropy
    assert delta_actual.lo > Q(9, 100000)
    assert saved['new'].hi < delta_actual.lo
    assert Q(1, 10240) < s < Q(2724999, 50000000)
    gap = saved['high_a']-saved['low_b']
    assert 0 < saved['z'].lo and saved['z'].hi < gap.lo
    exact = {k: enclosure(saved[k]) for k in [
        'warm','cold_delta','old','new','z','r','c_root','ratio',
        'low_a','high_a','low_b','high_b','eig_loss']}
    exact.update({k: enclosure(v) for k, v in {
        'actual_signed_cold_energy': cold_actual,
        'actual_relative_entropy': actual_relative_entropy,
        'actual_signed_deficit': delta_actual,
        'middle_joint_gap': gap,
        'classical_Pinsker_information_gain': 16*saved['c']**2,
        'old_parabolic_surplus_limit': (s-Q(1,4097))**2/100}.items()})
    result = {'source': str(source), 'source_sha256': digest(before),
              'execution': 'runpy.run_path(exact_source, run_name="__main__"), unmodified source',
              'previous_direct_CLI_execution': 'python3 -B ../wu-discord-frontier-20261205/replay.py; exit 0',
              'python': sys.version, 'assertions_enabled': sys.flags.optimize == 0,
              'elapsed_seconds_display_only': elapsed, 'exit_code': 0,
              'stdout': output.getvalue(), 'additional_actual_signed_deficit_check': 'PASS',
              'interval_note': 'All endpoints are rational outward enclosures; display decimals do not decide assertions.',
              'enclosures': exact}
    write_json('exact-replay.json', result)
    return result


def sources():
    manifest = {'recorded_utc': datetime.now(timezone.utc).isoformat(),
                'theory': {'root': str(THEORY), 'commit': PIN, 'files': []},
                'main': {'root': str(MAIN), 'commit': MAIN_PIN, 'files': []},
                'local_inputs': [], 'publications': []}
    excerpts = []
    selections = {
        'WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md': [(30, 149)],
        'WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md': [(1231, 1256), (1367, 1410)],
        'WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md': [
            (298, 362), (1422, 1452), (3812, 3900), (4180, 4210), (4304, 4321),
            (4433, 4475), (4597, 4611)],
        'WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md': [(4755, 4780), (4860, 4882)]}
    for name, spans in selections.items():
        path = PREFIX+name
        data = git(THEORY, 'show', PIN+':'+path)
        manifest['theory']['files'].append({'path': path, 'bytes': len(data),
            'sha256': digest(data), 'working_bytes_match_pin': (THEORY/path).read_bytes() == data})
        lines = data.decode().splitlines()
        for a,b in spans:
            excerpts.append(f'THEORY {PIN}:{path} lines {a}-{b}\n'+'\n'.join(lines[a-1:b]))
    names = ['WuOneModeCubic','WuCubicConditionalTensorization','WuAlignedRealPowerOrbit',
             'WuPhysicalProductCut','WuColdSignedGibbs','WuCubicOperatorBridge']
    for name in names:
        path = 'D5/S3/Quantum/Semigroups/'+name+'.lean'
        data = git(MAIN, 'show', MAIN_PIN+':'+path)
        manifest['main']['files'].append({'path': path, 'bytes': len(data), 'sha256': digest(data),
                                        'working_bytes_match_pin': (MAIN/path).read_bytes() == data})
    for name in ['proof.txt','replay.py','oracle-discord.txt','oracle-discord.request.json','oracle-discord.sse']:
        path = AUTHOR/name
        data = path.read_bytes()
        manifest['local_inputs'].append({'path': str(path), 'bytes': len(data), 'sha256': digest(data),
                                        'role': 'reviewed author input' if name in ['proof.txt','replay.py'] else 'fallible advisory input, not authority'})
    data = WU_HTML.read_bytes()
    soup = BeautifulSoup(data, 'html.parser')
    for node_id in ['S2.E1','S2.E4','S3.Thmtheorem1','S3.E22',
                    'S3.E23','S3.E24','S3.E25','S3.E26','S3.E27','S3.E54','S3.E55']:
        node = soup.find(id=node_id)
        assert node is not None
        excerpts.append('WU arXiv:2610.33686v1 '+node_id+'\n'+node.get_text(' ',strip=True))
    manifest['publications'].append({'url': 'https://arxiv.org/html/2610.33686v1',
                                    'path': str(WU_HTML), 'bytes': len(data), 'sha256': digest(data)})
    for name in ['koashi-winter-v1.pdf','koashi-winter-v1.txt']:
        data = (HERE/name).read_bytes()
        manifest['publications'].append({'url': 'https://arxiv.org/pdf/quant-ph/0310037v1',
                                        'path': str(HERE/name), 'bytes': len(data), 'sha256': digest(data)})
    kw = (HERE/'koashi-winter-v1.txt').read_text()
    a = kw.index('Theorem 1')
    b = kw.index('In order', a)
    excerpts.append('KOASHI-WINTER quant-ph/0310037v1 Theorem 1 and single-copy proof\n'+kw[a:b])
    text = '\n\n'.join(excerpts)+'\n'
    (HERE/'source-excerpts.txt').write_text(text)
    manifest['source_excerpts_sha256'] = digest(text.encode())
    write_json('source-hashes.json', manifest)
    return manifest


if __name__ == '__main__':
    os.chdir(HERE)
    manifest = sources()
    result = replay()
    print(json.dumps({'source_inputs_recorded': len(manifest['local_inputs']),
                      'exact_replay_exit': result['exit_code'],
                      'actual_signed_deficit': result['enclosures']['actual_signed_deficit']}, indent=2))
