#!/usr/bin/env python3
"""Portable exact constants from the independent audit; Python 3, standard library.

Run beside append.txt and the preserved replay artifacts: python3 -B replay.py.
Writes only replay-result.json. No Git, network, builds or archived slab runs.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json

OUT = Path(__file__).resolve().parent
checks = []


def check(name, truth):
    if not truth:
        raise AssertionError(name)
    checks.append(name)


# Verbatim arithmetic method of wu-audit/audit-check.py, N=96.
def log_bounds(q, N=96):
    q = F(q)
    assert q > 0
    if q < 1:
        lo, hi = log_bounds(1/q, N)
        return -hi, -lo
    z = (q-1)/(q+1)
    z2 = z*z
    term = z
    lo = F(0)
    for k in range(N):
        lo += 2*term/(2*k+1)
        term *= z2
    return lo, lo+2*term/((2*N+1)*(1-z2))


def linlog(terms):
    lo = hi = F(0)
    for c, q in terms:
        a, b = log_bounds(q)
        if c < 0:
            a, b = b, a
        lo += c*a
        hi += c*b
    return lo, hi


def compact_interval(lo, hi, scale=10**15):
    return [str(F((lo*scale).__floor__(), scale)),
            str(F((hi*scale).__ceil__(), scale))]


inputs = json.loads((OUT/'replay-inputs.json').read_text())
for name, digest in inputs['preserved_replay_sha256'].items():
    check('unchanged preserved bytes: '+name,
          hashlib.sha256((OUT/name).read_bytes()).hexdigest() == digest)

append = (OUT/'append.txt').read_bytes()
text = append.decode('utf-8')
lines = text.splitlines()
check('heading is first block', text.lstrip().startswith('## 496. '))
check('exact terminal append anchor', lines[-1] == inputs['append_anchor'])
check('only new section and terminal anchor',
      [x for x in lines if x.startswith('## ')] ==
      [lines[1] if not lines[0] else lines[0], inputs['append_anchor']])
target = inputs['target']
combined_lines = target['lines'] + len(lines)
check('pinned target plus payload within 5000 lines', combined_lines <= 5000)
check('next section after pinned 495', target['last_section'] == 495)
check('positive pinned target anchor boundary', target['terminal_anchor_verified'])

Ilo, Ihi = linlog([(F(1,8), F(1,8)), (F(25,8), F(25,8)),
                   (-F(9,4), F(9,8)), (-F(4), F(2))])
check('I(1/8)>329/1250', Ilo > F(329,1250))
boxes = []
for label, R, y, amin, Lmax, logmax, expected, excess in [
    ('i', F(21,5), F(997,1000), F(19,50), F(2297,2000), F(1437,1000),
     F(2933608841549827,234650000000000000),
     F(483841549827,234650000000000000)),
    ('ii', F(7,5), F(199,200), F(49,100), F(231,200), F(337,1000),
     F(14170863553,1040000000000), F(1170863553,1040000000000))]:
    llo, lhi = log_bounds(R)
    factor = 3*(R*R-1)/(4*(R*R+R+1))
    alpha_lo, alpha_hi = factor/lhi, factor/llo
    Llo, Lhi = log_bounds(F(25,8)/y**3)
    d = 2*(1-y**3)
    loss = F(9,2)*R**3/(1+R**3)
    bracket = F(329,1250)-d*Lmax
    C = amin*bracket-loss*d
    check(label+': log endpoint enclosure', lhi < logmax)
    check(label+': strict lower alpha', alpha_lo > amin)
    check(label+': strict upper entropy cost', Lhi < Lmax)
    check(label+': positive bracket', bracket > 0)
    check(label+': exact rational C', C == expected)
    check(label+': exact excess', C-F(1,80) == excess)
    check(label+': absolute margin', C > F(1,80))
    check(label+': normalized margin', C/F(25,8) > F(1,250))
    boxes.append(dict(box=label, R_max=str(R), y_min=str(y), d_max=str(d),
                      alpha_lower=str(amin), loss_coefficient=str(loss),
                      entropy_cost_upper=str(Lmax), C=str(C), excess=str(excess),
                      log_R_interval=compact_interval(llo,lhi),
                      alpha_R_interval=compact_interval(alpha_lo,alpha_hi),
                      entropy_cost_interval=compact_interval(Llo,Lhi)))
check('normalized margin from h^3/80', F(1,80)/F(25,8) == F(1,250))
check('instantaneous additive decay', F(4,3)*F(1,250) == F(2,375))
check('sharp clock slope at alpha=1/2', F(1,250)/(9*F(1,2)) == F(1,1125))

receipt = json.loads((OUT/'full-replay-receipt.json').read_text())
rows = []
for line in (OUT/'full-upper.log').read_text().splitlines():
    a,b,rad,n,d,depth = line.split()
    rows.append([a,b,rad,int(n),int(d),int(depth)])
check('preserved moderator receipt PASS', receipt['status'] == 'PASS')
check('preserved log matches receipt', rows == receipt['boxes'])
check('four matched upper slabs', len(rows) == 4)
check('certified leaves', sum(row[3] for row in rows) == receipt['certified'] == 72016)
check('disjoint leaves', sum(row[4] for row in rows) == receipt['disjoint'] == 470)
check('maximum depth', max(row[5] for row in rows) == 19)

result = dict(status='PASS', check_count=len(checks), checks=checks,
              replay_script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              manuscript_sha256=hashlib.sha256(append).hexdigest(),
              manuscript_lines=len(lines), projected_target_lines=combined_lines,
              I_interval=compact_interval(Ilo,Ihi), boxes=boxes, provenance=inputs,
              execution_scope='Exact rational constants and append/package checks only; '
              'moderator slab replay is attributed reused evidence; no slabs rerun. '
              'Continuum and physical identities are proved in append.txt, not by sampling.')
tmp = OUT/'replay-result.json.tmp'
tmp.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
tmp.replace(OUT/'replay-result.json')
print('PASS:', len(checks), 'bounded exact and packaging checks')
print('Payload lines:',len(lines),'projected target:',combined_lines,'/ 5000')
for box in boxes:
    print('Box',box['box']+':','C =',box['C'],'excess over 1/80 =',box['excess'])
