#!/usr/bin/env python3
"""Offline structural and finite algebra replay, Python 3.10+, standard library.

Adapts finite checks from the supplied mathematical audits (The Omega Institute,
CC-BY-4.0). General analytic and statistical proofs are in the append and inputs.
Reads only this packet; prints JSON to stdout and writes no files.
"""
from fractions import Fraction as R
from itertools import product
from pathlib import Path
import hashlib
import json
import math
import re

HERE = Path(__file__).resolve().parent


def sha(data):
    return hashlib.sha256(data).hexdigest()


def binom(m, k, p):
    return math.comb(m, k) * p**k * (1-p)**(m-k)


def perspective(d, n, lam):
    return d*math.log1p(lam*math.sqrt(n/d)) if d else 0.0


def gaussian(t, z):
    return math.exp(-z*z/(4*t))/math.sqrt(4*math.pi*t)


def run():
    manifest = json.loads((HERE/'manifest.json').read_text())
    for name, record in manifest['files'].items():
        data = (HERE/name).read_bytes()
        assert sha(data) == record['sha256'] and len(data) == record['bytes'], name
    identity = json.loads((HERE/'pinned/identity.json').read_text())
    base = (HERE/'pinned/base-volume.txt').read_bytes()
    assert sha(base) == '191c3554b17c39075b98cc987676e288fc13c98aed464b0ae6f20525acdd0e76'
    assert hashlib.sha1(b'blob '+str(len(base)).encode()+b'\0'+base).hexdigest() == identity['blob']
    assert identity['pin'] == '6d31b66ebf679de0fd73befed7cbe80d45ced0eb'
    for record in identity['inputs']:
        assert sha((HERE/record['path']).read_bytes()) == record['sha256']
    cap = (HERE/'pinned/theory_capacity.py').read_text()
    limit = int(re.search(r'^LIMIT = (\d+)$', cap, re.M).group(1))
    assert limit == 5000
    append = (HERE/'publication/theory-append.md').read_bytes()
    combined = base+append
    text = append.decode()
    anchor = '## 追加锚（本行以下为增补区）'
    assert base.decode().rstrip().endswith(anchor)
    assert text.lstrip().startswith('## 86. ') and text.rstrip().endswith(anchor)
    assert combined[:len(base)] == base
    assert len(combined.splitlines()) <= limit
    assert re.findall(rb'^## (\d+)\. ',base,re.M)[-1] == b'85'
    assert re.findall(r'^## (\d+)\. ',text,re.M) == ['86']
    assert not any(ord(c)<32 and c not in '\n\t' for c in text)

    # Apply the exact addition-only unified patch in memory, checking context.
    patch = (HERE/'publication/theory-append.patch').read_text().splitlines(True)
    source = base.decode().splitlines(True)
    output, cursor, hunk_count = [], 0, 0
    for line in patch[2:]:
        if line.startswith('@@ '):
            m = re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@[^\n]*\n',line)
            assert m
            start = int(m.group(1))-1
            assert start >= cursor
            output.extend(source[cursor:start]); cursor = start; hunk_count += 1
        elif line.startswith(' '):
            assert source[cursor] == line[1:]
            output.append(line[1:]); cursor += 1
        elif line.startswith('+'):
            output.append(line[1:])
        else:
            raise AssertionError('non-addition patch line: '+repr(line))
    output.extend(source[cursor:])
    assert hunk_count == 1 and ''.join(output).encode() == combined
    targets = json.loads((HERE/'publication/request-targets.json').read_text())
    assert [t['label'] for t in targets['targets']] == [
        'Lemma 86.1','Theorem 86.2','Corollary 86.3','Theorem 86.4','Proposition 86.5']
    for target in targets['targets']:
        fragment = append[target['append_start_byte']:target['append_end_byte']]
        assert fragment.decode() == target['exact_text']
        assert sha(fragment) == target['fragment_sha256']
    assert '**only when $F_n\\geq0$**' in text
    assert 'F_1=-\\alpha\\log2<0' in text

    # Exact packet integrals and geometry on the literal graph.
    w = R(1,8)
    norm = 30/w**5*(w*w*w**3/3-2*w*w**4/4+w**5/5)
    energy = 30/w**5*(w*w*w-4*w*w**2/2+4*w**3/3)
    assert norm == 1 and energy == 640 and 1/(2*energy) == R(1,1280)
    assert 1-R(3,8)+R(1,4) == R(7,8)
    assert 2*R(7,8)**2 == R(49,32) and 2*R(11,8)**2 == R(121,32)
    geometry = 0
    for x in [R(1,4),R(5,16),R(3,8)]:
        for y in [R(1,4),R(1,2),R(3,4)]:
            assert 1-x+y < x+1+y and 1-x+y >= R(7,8)
            geometry += 1
    # Far-tent examples gamma=1; endpoint zeros, exact distance and seminorm.
    for epsilon in [R(1,128),R(1,64),R(1,32)]:
        M = R(1); width = 4*epsilon/M; left = R(3,4)-width
        assert 0<width<R(1,2) and left>R(1,4)
        assert 2*epsilon*2/width == M
        assert 1-R(3,8)+left == R(11,8)-width

    tents = 0
    for n in [1,2,3,7]:
        cs = [R(1,4)+(R(j)-R(1,2))/(2*n) for j in range(1,n+1)]
        radius = R(1,8*n)
        assert cs[0]-radius-R(1,4) == R(1,8*n)
        assert cs[-1]+radius < R(3,4)
        nodes = sorted({R(0),R(1),*(c-radius for c in cs),*cs,*(c+radius for c in cs)})
        for signs in product([-1,1],repeat=n):
            values = [sum(signs[j]*max(R(0),1-8*n*abs(x-cs[j])) for j in range(n)) for x in nodes]
            assert max(map(abs,values)) == 1
            assert all(abs((values[i+1]-values[i])/(nodes[i+1]-nodes[i])) <= 8*n for i in range(len(nodes)-1))
            tents += 1

    # Rational binomial maxima, score identities and a certified interval bound.
    intervals = [(R(1,4),R(3,4)),(R(1,2),R(1,2)),(R(1,1000),R(1,100)),
                 (R(99,100),R(999,1000)),(R(1,3),R(2,3)),(R(1,2),R(500001,1000000))]
    binomial_cases = score_cases = 0
    for m in [1,2,3,5,10,24]:
        for lo,hi in intervals:
            maxima = [binom(m,k,min(hi,max(lo,R(k,m)))) for k in range(m+1)]
            z = sum(maxima); q = [v/z for v in maxima]
            vmin = min(lo*(1-lo),hi*(1-hi))
            assert sum(q)==1 and all(v>0 for v in q)
            assert z>=1 and 4*vmin*(z-1)**2 <= m*(hi-lo)**2
            if lo == hi: assert z == 1
            for p in [lo,(lo+hi)/2,hi]:
                laws = [binom(m,k,p) for k in range(m+1)]
                derivs = [laws[k]*(k-m*p)/(p*(1-p)) for k in range(m+1)]
                assert sum(laws)==1 and sum(derivs)==0
                assert sum(laws[k]*(k-m*p)**2 for k in range(m+1)) == m*p*(1-p)
                assert sum(map(abs,derivs))**2 <= m/(p*(1-p))
                assert sum(max(R(0),v) for v in derivs)==sum(map(abs,derivs))/2
                assert all(laws[k]<=maxima[k] for k in range(m+1))
                score_cases += 1
            binomial_cases += 1

    # Two Jensen operations, including an empty seed design (float corroboration).
    designs = [(0.25,0,0),(0.25,1,5),(0.5,2,4)]
    for lam in [0.01,0.5,2.0]:
        avg = sum(weight*perspective(d,n,lam) for weight,d,n in designs)
        db = sum(weight*d for weight,d,n in designs); nb = sum(weight*n for weight,d,n in designs)
        assert avg <= perspective(db,nb,lam)+1e-12
        assert math.log1p(lam)+math.log1p(lam*math.sqrt(3)) <= perspective(2,4,lam)+1e-12
    # R1: negative F_1 cannot be squared after inversion; not a physical policy.
    alpha = R(1,4)
    assert ((1-alpha)*1-1)<0 and all(((1-alpha)*n-1)>0 for n in range(2,20))
    f1 = -float(alpha)*math.log(2); lam = 1e-6
    assert f1 <= lam*lam and f1 <= math.log1p(lam)
    assert lam*lam < math.expm1(f1)**2
    assert max(f1,0)==0
    for f in [0.0,0.2,2.0]:
        for d in [0.5,1.0,3.0]:
            n = d*(math.expm1(f/d)/0.5)**2
            assert abs(perspective(d,n,0.5)-f)<1e-12

    # Killed-star image signs are exact; series/spectral checks are finite floats.
    for m in range(-20,21):
        parity = (-1)**m
        assert parity-1 == (0 if m%2==0 else -2)
        assert parity+1 == (2 if m%2==0 else 0)
    kernel_cases = 0; max_error = 0.0; L = 7/8
    for t in [0.05,0.075,0.1,0.2]:
        for r in [0.25,0.625,0.75]:
            for s in [0.25,0.625,0.75]:
                nd = sum((-1)**m*(gaussian(t,r-s+2*m*L)+gaussian(t,r+s+2*m*L)) for m in range(-40,41))
                dd = sum(gaussian(t,r-s+2*m*L)-gaussian(t,r+s+2*m*L) for m in range(-40,41))
                off = 2/3*(sum(gaussian(t,r+s+2*m*L) for m in range(-40,41) if m%2==0)
                           -sum(gaussian(t,r-s+2*m*L) for m in range(-40,41) if m%2))
                spectral = 2/(3*L)*(sum(math.cos((n+0.5)*math.pi*r/L)*math.cos((n+0.5)*math.pi*s/L)*math.exp(-((n+0.5)*math.pi/L)**2*t) for n in range(100))
                    -sum(math.sin(n*math.pi*r/L)*math.sin(n*math.pi*s/L)*math.exp(-(n*math.pi/L)**2*t) for n in range(1,101)))
                error = max(abs(off-(nd-dd)/3),abs(off-spectral))
                assert error < 3e-14
                max_error = max(max_error,error); kernel_cases += 1
    for r in [R(5,8),R(11,16),R(3,4)]:
        for s in [R(1,4),R(1,2),R(3,4)]:
            assert 2*R(7,8)-abs(r-s)-(r+s) == 2*(R(7,8)-max(r,s)) > 0
    for eta in [R(1,10),R(1,4),R(1,3)]:
        for theta in [R(1,2)-eta,R(1,2),R(1,2)+eta]:
            assert (1/theta+1/(1-theta))/4 <= 1/(1-4*eta**2)

    return {'status':'PASS','theory_pin':identity['pin'],'base_lines':len(base.splitlines()),
            'append_lines':len(append.splitlines()),'after_lines':len(combined.splitlines()),
            'limit':limit,'remaining_lines':limit-len(combined.splitlines()),
            'prior_bytes_preserved':True,'addition_only_patch_replayed':True,
            'manifest_files_verified':len(manifest['files']),'exact_request_targets':len(targets['targets']),
            'packet_norm_squared':str(norm),'packet_form_energy':str(energy),
            'packing_distance':'7/8','far_tent_distance':'11/8-w_epsilon','sequential_lower_constant':'121/32',
            'geometry_cases':geometry,'signed_tent_families':tents,'binomial_cases':binomial_cases,
            'score_cases':score_cases,'R1_nonnegative_inversion_checked':True,
            'killed_star_float_cases':kernel_cases,'killed_star_max_abs_error':max_error,
            'scope':'Offline structural checks, exact finite rational algebra and labeled floating corroboration; not analytic proof, native ingestion, Lean/kernel verification or official acceptance.'}


if __name__ == '__main__':
    print(json.dumps(run(),indent=2))
