#!/usr/bin/env python3
"""Read-only source-pin verification and independent finite consistency checks.
Run with python3 -B; writes only checks-output.json next to this script.
No Git command, build, network, seed search, or expander certification.
"""
from pathlib import Path
from fractions import Fraction
from functools import lru_cache
import hashlib
import json
import struct
import zlib
import numpy as np

HERE = Path(__file__).resolve().parent
REPO = Path('/Users/macstudio/omega/trureturing-source-theories')
CAND = Path('/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/dec11-original-frontiers/continuation-dec12/petz-score-witness-budget')
PIN = 'a50b6437e6fb48e4fd22225e85ed7179a0bf349a'

# Read existing object bytes directly, without executing Git or fetching objects.
indices = []
for path in sorted((REPO / '.git/objects/pack').glob('*.idx')):
    data = path.read_bytes()
    assert data[:8] == b'\xfftOc\x00\x00\x00\x02'
    count = struct.unpack_from('>I', data, 8 + 255 * 4)[0]
    indices.append((path.with_suffix('.pack'), data, count))

def lookup(oid):
    key = bytes.fromhex(oid)
    for pack, idx, count in indices:
        lo, hi = 0, count
        while lo < hi:
            mid = (lo + hi) // 2
            if idx[1032 + 20*mid:1052 + 20*mid] < key:
                lo = mid + 1
            else:
                hi = mid
        if lo < count and idx[1032 + 20*lo:1052 + 20*lo] == key:
            offset = struct.unpack_from('>I', idx, 1032 + 24*count + 4*lo)[0]
            if offset & 0x80000000:
                offset = struct.unpack_from('>Q', idx, 1032 + 28*count + 8*(offset & 0x7fffffff))[0]
            return pack, offset
    raise RuntimeError('Object absent locally: ' + oid)

def delta_apply(base, delta):
    pos = 0
    def integer():
        nonlocal pos
        value, shift = 0, 0
        while True:
            c = delta[pos]; pos += 1
            value |= (c & 127) << shift
            if not c & 128:
                return value
            shift += 7
    assert integer() == len(base)
    target_size = integer()
    result = bytearray()
    while pos < len(delta):
        command = delta[pos]; pos += 1
        if command & 128:
            offset = size = 0
            for j in range(4):
                if command & (1 << j):
                    offset |= delta[pos] << (8*j); pos += 1
            for j in range(3):
                if command & (16 << j):
                    size |= delta[pos] << (8*j); pos += 1
            size = size or 65536
            assert offset + size <= len(base)
            result.extend(base[offset:offset+size])
        else:
            assert command
            result.extend(delta[pos:pos+command]); pos += command
    assert len(result) == target_size
    return bytes(result)

@lru_cache(None)
def packed(pack, offset):
    with pack.open('rb') as stream:
        stream.seek(offset)
        c = stream.read(1)[0]
        kind, size, shift = (c >> 4) & 7, c & 15, 4
        while c & 128:
            c = stream.read(1)[0]
            size |= (c & 127) << shift; shift += 7
        base = None
        if kind == 6:
            c = stream.read(1)[0]; distance = c & 127
            while c & 128:
                c = stream.read(1)[0]
                distance = ((distance + 1) << 7) | (c & 127)
            base = packed(pack, offset-distance)
        elif kind == 7:
            base = obj(stream.read(20).hex())
        decoder = zlib.decompressobj()
        chunks = []
        while not decoder.eof:
            chunk = stream.read(65536)
            assert chunk
            chunks.append(decoder.decompress(chunk))
        content = b''.join(chunks)
    assert len(content) == size
    if base is not None:
        return base[0], delta_apply(base[1], content)
    return {1:'commit', 2:'tree', 3:'blob', 4:'tag'}[kind], content

@lru_cache(None)
def obj(oid):
    loose = REPO / '.git/objects' / oid[:2] / oid[2:]
    if loose.exists():
        header, content = zlib.decompress(loose.read_bytes()).split(b'\0', 1)
        kind, size = header.decode().split()
        assert int(size) == len(content)
    else:
        kind, content = packed(*lookup(oid))
    raw = kind.encode() + b' ' + str(len(content)).encode() + b'\0' + content
    assert hashlib.sha1(raw).hexdigest() == oid
    return kind, content

def at_pin(path):
    kind, commit = obj(PIN)
    assert kind == 'commit'
    tree = commit.splitlines()[0].split()[1].decode()
    for component in path.split('/'):
        kind, content = obj(tree)
        assert kind == 'tree'
        cursor, entries = 0, {}
        while cursor < len(content):
            stop = content.index(b'\0', cursor)
            name = content[cursor:stop].split(b' ', 1)[1].decode()
            entries[name] = content[stop+1:stop+21].hex()
            cursor = stop + 21
        tree = entries[component]
    kind, content = obj(tree)
    assert kind == 'blob'
    return tree, content

evidence = json.loads((CAND / 'source-evidence.json').read_text())
sources = []
paths = [s['path'] for s in evidence['sources']]
paths.append('docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_X.md')
paths.append('docs/develop/wu-phase-complete-orbit-20261205/petz-exact-score/inherited/expander-proof-audit.txt')
for path in paths:
    oid, raw = at_pin(path)
    assert raw == (REPO / path).read_bytes(), path
    record = {'path':path, 'blob':oid, 'bytes':len(raw), 'sha256':hashlib.sha256(raw).hexdigest()}
    if len(sources) < len(evidence['sources']):
        expected = evidence['sources'][len(sources)]
        assert (oid, len(raw), record['sha256']) == (expected['git_blob_sha1'], expected['bytes'], expected['sha256'])
    sources.append(record)

def herm(x): return (x + x.conj().T) / 2
def function(x, f):
    values, vectors = np.linalg.eigh(herm(x))
    return (vectors * f(values)) @ vectors.conj().T
def sqrt(x): return function(x, lambda v: np.sqrt(np.maximum(v, 0)))
def invsqrt(x):
    def f(v):
        ans = np.zeros_like(v); mask = v > 1e-12
        ans[mask] = v[mask]**(-.5)
        return ans
    return function(x, f)
def log(x):
    def f(v):
        ans = np.zeros_like(v); mask = v > 1e-12
        ans[mask] = np.log(v[mask])
        return ans
    return function(x, f)
def trace(x): return float(np.trace(x).real)
def norm(x): return float(np.linalg.svd(x, compute_uv=False).sum())
def entropy(x, y): return trace(x @ (log(x)-log(y)))
def ptr(x, n): return np.einsum('iaja->ij', x.reshape(2, n, 2, n))
def embed(head, tail, r, n):
    out = np.zeros((2,r+n,2,r+n), complex)
    out[:,:r,:,:r] = head.reshape(2,r,2,r)
    out[:,r:,:,r:] = tail.reshape(2,n,2,n)
    return out.reshape(2*(r+n),2*(r+n))
def erase(x, r, n):
    blocks = x.reshape(2,r+n,2,r+n)
    head = blocks[:,:r,:,:r].reshape(2*r,2*r)
    tail = np.einsum('iaja->ij', blocks[:,r:,:,r:])
    return embed(head, tail, r, 1)

stats = []
saved = json.loads((CAND / 'replay-output.json').read_text())
replayed = json.loads((HERE / 'candidate-replay.json').read_text())
assert saved['status'] == replayed['status'] == 'passed'
assert len(saved['fixtures']) == len(replayed['fixtures']) == 27
for stored, rerun in zip(saved['fixtures'], replayed['fixtures']):
    for key, value in stored.items():
        if isinstance(value, (float, int)):
            assert abs(value-rerun[key]) < 5e-10
        else:
            assert value == rerun[key]
    kind, d, eps = stored['kind'], stored['d'], stored['epsilon']
    r, theta = (2,.02) if kind == 'coherent' else (1,.1)
    if kind == 'coherent':
        q = np.array([[.5,.2],[.2,.5]])
        p = sqrt(q) @ np.diag([.4,1.6]) @ sqrt(q)
        xx = np.array([[0,1],[1,0]]); zz = np.diag([1,-1])
        ah = np.kron(p-theta*np.eye(2)/2,np.eye(2)/2)+.001*np.kron(zz,xx)
        bh = np.kron(q-theta*np.eye(2)/2,np.eye(2)/2)+.001*np.kron(xx,zz)
    else:
        ah, bh = np.diag([.2,.7]), np.diag([.45,.45])
        if kind == 'singular':
            r = 2
            ah, bh = np.kron(ah,np.diag([1,0])), np.kron(bh,np.diag([1,0]))
    n = 4*d
    dd = np.kron(np.diag([-.75,-.25,.25,.75]),np.eye(d))
    rr = sqrt(np.eye(n)-dd@dd)
    c = np.array([[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]])/np.sqrt(3)
    # Different deterministic unitaries from the candidate's random fixtures.
    phase = np.diag(np.exp(1j*np.arange(d)))
    fourier = np.exp(2j*np.pi*np.outer(np.arange(d),np.arange(d))/d)/np.sqrt(d)
    twists = np.zeros((n,n),complex)
    for j,u in enumerate([np.eye(d),phase,fourier,np.eye(d)]):
        twists[j*d:(j+1)*d,j*d:(j+1)*d] = u
    u = np.kron(c,np.eye(d))@twists
    s = np.block([[dd,rr@u],[u.conj().T@rr,-u.conj().T@dd@u]])
    assert np.linalg.norm(s@s-np.eye(2*n)) < 1e-11
    assert np.linalg.norm(ptr(s,n)) < 1e-11
    assert abs(np.linalg.norm(rr@u,'fro')**2/n-11/16) < 1e-12
    rho = embed(ah,theta*(np.eye(2*n)+eps*s)/(2*n),r,n)
    sig = embed(bh,theta*np.eye(2*n)/(2*n),r,n)
    p,q = ptr(rho,r+n),ptr(sig,r+n)
    ll = invsqrt(q)@p@invsqrt(q)
    lm,lp = np.linalg.eigvalsh(ll); g=lp-lm
    assert 1-lm >= .25-1e-12 and lp-1 >= .25-1e-12 and g >= 1-1e-12
    rt,st = erase(rho,r,n),erase(sig,r,n)
    assert np.linalg.norm(ptr(rt,r+1)-p)+np.linalg.norm(ptr(st,r+1)-q) < 1e-12
    y=sqrt(sig)@np.kron(ll,np.eye(r+n))@sqrt(sig)
    yt=sqrt(st)@np.kron(ll,np.eye(r+1))@sqrt(st)
    assert abs(trace(y)-1)+abs(trace(yt)-1) < 1e-11
    assert np.linalg.norm(erase(y,r,n)-yt) < 1e-12
    keep=np.zeros((r+1,r+n)); keep[:r,:r]=np.eye(r)
    envks=[keep]
    for j in range(n):
        one=np.zeros((r+1,r+n)); one[r,r+j]=1; envks.append(one)
    jointks=[np.kron(np.eye(2),a) for a in envks]
    sti=invsqrt(st); sigroot=sqrt(sig)
    support=sqrt(st)@sti
    def reverse(z):
        return sigroot@sum(a.conj().T@sti@z@sti@a for a in jointks)@sigroot+trace((np.eye(len(st))-support)@z)*sig
    assert np.linalg.norm(reverse(st)-sig) < 1e-12
    assert np.linalg.norm(reverse(yt)-y) < 1e-12
    assert abs(trace(reverse(np.eye(len(st))))-len(st)) < 1e-10
    assert abs(norm(rho-reverse(rt))-theta*eps) < 1e-12
    de=entropy(rho,sig)-entropy(p,q); dt=entropy(rt,st)-entropy(p,q)
    e,et=norm(rho-y),norm(rt-yt); ell=e-et
    debit=theta*((1+eps)*np.log1p(eps)+(1-eps)*np.log1p(-eps))/2
    v=sum(np.sqrt(g*g+4*g*eps*t+4*eps*eps) for t in [-.75,-.25,.25,.75])/8
    gain=et*et-e*e+6*(de-dt)
    assert abs(de-dt-debit) < 1e-12
    assert abs(ell-theta*(v-g/2)) < 1e-12
    assert 0 < ell <= theta*11*eps**2/(16*(g-1.5*eps))+1e-13
    assert ell <= theta*44*eps**2/61+1e-13
    assert gain >= theta*eps**2*7/61-1e-12
    assert dt > 0 and et >= theta*g/2-1e-12
    assert de > dt and e*e/de < 6
    for key,actual in [('input_score',e*e/de),('output_score',et*et/dt),('Delta',de),('Delta_T',dt),('witness_loss',ell),('surplus_gain',gain)]:
        assert abs(stored[key]-actual) < 5e-10
    stats.append({'kind':kind,'d':d,'epsilon':eps,'debit':debit,'witness_loss':ell,'gain':gain,'Delta_T':dt,'input_score':e*e/de,'output_score':et*et/dt})

# General lemma, including genuinely noncommuting positive diagonal blocks.
rng=np.random.default_rng(20261212)
lemma=[]
for m in [1,2,4]:
    a=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
    b=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
    bb=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
    a=a@a.conj().T+.2*np.eye(m); b=b@b.conj().T+.3*np.eye(m)
    h=np.block([[a,bb],[bb.conj().T,-b]])
    excess=norm(h)-trace(a)-trace(b)
    bound=2*np.linalg.norm(bb,'fro')**2/.5
    assert 0 < excess <= bound+1e-11
    assert np.count_nonzero(np.linalg.eigvalsh(h)>0)==m
    lemma.append({'n':m,'excess':excess,'bound':bound})

# Rank hypotheses and commutator identity for a generic environmental channel.
n,k,m=8,3,4
iso,_=np.linalg.qr(rng.normal(size=(k*m,n))+1j*rng.normal(size=(k*m,n)))
ks=[iso[j*k:(j+1)*k,:] for j in range(m)]
gg=sum(a@a.conj().T for a in ks); gi=invsqrt(gg)
composite=[b.conj().T@gi@a for a in ks for b in ks]
assert np.linalg.norm(sum(a.conj().T@a for a in composite)-np.eye(n)) < 1e-11
assert np.linalg.norm(sum(a@a.conj().T for a in composite)-np.eye(n)) < 1e-11
assert all(np.linalg.matrix_rank(a,tol=1e-10)<=k for a in composite)
assert all(abs(np.trace(a))**2 <= k*np.linalg.norm(a,'fro')**2+1e-12 for a in composite)
w,_=np.linalg.qr(rng.normal(size=(2*n,2*n))+1j*rng.normal(size=(2*n,2*n)))
s=w@np.diag([1]*n+[-1]*n)@w.conj().T
nn=sum(np.kron(np.eye(2),a)@s@np.kron(np.eye(2),a.conj().T) for a in composite)
energy=trace(s@nn)
comm=sum(np.linalg.norm(np.kron(np.eye(2),a)@s-s@np.kron(np.eye(2),a),'fro')**2 for a in composite)
assert abs(comm-(4*n-2*energy)) < 1e-10
f=sum(np.kron(np.eye(2),a)@s@np.kron(np.eye(2),a.conj().T) for a in ks)
assert norm(f)**2 <= 2*n*energy+1e-10
rot,_=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))
sr=np.kron(rot,np.eye(n))@s@np.kron(rot.conj().T,np.eye(n))
x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
def block_energy(s):
    return sum(np.linalg.norm(x@s[i*n:(i+1)*n,j*n:(j+1)*n]-s[i*n:(i+1)*n,j*n:(j+1)*n]@x,'fro')**2 for i in range(2) for j in range(2))
assert abs(block_energy(s)-block_energy(sr)) < 1e-10
assert Fraction(11,16)/(1-Fraction(3,64))==Fraction(44,61)
assert 3-4*Fraction(44,61)==Fraction(7,61)
assert Fraction(1,80000)/16==Fraction(1,1280000)

out={'status':'passed','immutable_pin':PIN,'pin_verified_by':'local object SHA-1 and tree traversal, no Git commands','sources':sources,
     'candidate_sha256':{name:hashlib.sha256((CAND/name).read_bytes()).hexdigest() for name in ['proof.txt','replay.py','replay-output.json','source-evidence.json']},
     'candidate_replay_matches':True,'independent_fixture_count':len(stats),'fixtures':stats,'generic_lemma':lemma,
     'rank_check':{'input_n':n,'output_cap':k,'composite_kraus':len(composite),'hs_squared_sum':sum(np.linalg.norm(a,'fro')**2 for a in composite),'commutator_identity_residual':abs(comm-(4*n-2*energy)),'retained_rotation_energy_residual':abs(block_energy(s)-block_energy(sr))},
     'strict_seed_tested':False,'expander_gap_tested':False,'formal_verification':False}
(HERE/'checks-output.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
print(json.dumps({'status':'passed','pin':PIN,'sources':len(sources),'fixtures':len(stats),'strict_seed_tested':False,'expander_gap_tested':False}))
