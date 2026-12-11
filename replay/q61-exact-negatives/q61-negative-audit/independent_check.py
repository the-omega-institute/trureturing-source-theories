#!/usr/bin/env python3
"""Independent audit: no author-code imports; exact vertex certificates.

Run with python3 -B independent_check.py. Input files are read-only.
Q(sqrt(2)) order uses integer square-root isolation, independently of the
author's rational-square implementation. All affine extrema are enumerated
at EVERY box vertex and cross-checked against coefficient-sign extrema.
"""
from fractions import Fraction as F
from functools import total_ordering
from itertools import product
from math import isqrt, lcm
from pathlib import Path
import hashlib
import json
import re

HERE = Path(__file__).resolve().parent
INPUT = HERE.parent / 'q61-negative-threshold'

@total_ordering
class Quad:
    def __init__(self, a=0, b=0):
        if isinstance(a, Quad):
            assert b == 0
            self.a, self.b = a.a, a.b
        else:
            self.a, self.b = F(a), F(b)
    def __add__(self, other):
        q = Quad(other)
        return Quad(self.a+q.a, self.b+q.b)
    __radd__ = __add__
    def __neg__(self): return Quad(-self.a, -self.b)
    def __sub__(self, other): return self + -Quad(other)
    def __rsub__(self, other): return Quad(other) + -self
    def __mul__(self, other):
        q = Quad(other)
        return Quad(self.a*q.a+2*self.b*q.b, self.a*q.b+self.b*q.a)
    __rmul__ = __mul__
    def __truediv__(self, rational):
        assert not isinstance(rational, Quad)
        return Quad(self.a/F(rational), self.b/F(rational))
    def sign(self):
        den = lcm(self.a.denominator, self.b.denominator)
        a, b = int(self.a*den), int(self.b*den)
        if not b: return (a > 0)-(a < 0)
        root = isqrt(2*b*b)
        assert root*root < 2*b*b < (root+1)*(root+1)
        if b > 0:
            return 1 if a >= 0 or root >= -a else -1
        return 1 if a > 0 and a > root else -1
    def __eq__(self, other):
        q = Quad(other)
        return self.a == q.a and self.b == q.b
    def __lt__(self, other): return (self-Quad(other)).sign() < 0
    def record(self): return [str(self.a), str(self.b)]

class Aff:
    def __init__(self, value=0):
        self.c = value.c if isinstance(value, Aff) else (
            tuple(map(F, value)) if isinstance(value, (tuple, list)) else (F(value),)+(F(0),)*4)
        assert len(self.c) == 5
    def __add__(self, other): return Aff(tuple(x+y for x,y in zip(self.c, Aff(other).c)))
    __radd__ = __add__
    def __neg__(self): return Aff(tuple(-x for x in self.c))
    def __sub__(self, other): return self + -Aff(other)
    def __rsub__(self, other): return Aff(other) + -self
    def __mul__(self, rational): return Aff(tuple(x*F(rational) for x in self.c))
    __rmul__ = __mul__
    def __truediv__(self, rational): return self* (1/F(rational))
    def __eq__(self, other): return self.c == Aff(other).c
    def at(self, point): return sum((q*x for q,x in zip((Quad(1),)+tuple(point), self.c)), Quad())
    def record(self): return list(map(str, self.c))

T, U, B, W = [Aff(tuple(int(i==j) for i in range(5))) for j in range(1,5)]
RETURN = [[Aff(x) for x in row] for row in ((0,1,1),(0,0,1),(0,1,0))]
LOOP = [[Aff(-1) for _ in range(3)] for _ in range(3)]

def critical(angle, toll, minus, y_axis=False, preparation=False):
    delta = angle-int(minus)
    core = [[Aff(0), Aff(1) if minus else 1-angle, Aff(1)],
            [delta if minus else Aff(0), Aff(0), Aff(1)],
            [Aff(0), Aff(1) if preparation else -toll, Aff(0)]]
    shift = [-delta/3, 2*delta/3, -delta/3]
    perm = (0,2,1) if y_axis else (0,1,2)
    return [[core[perm[i]][perm[j]]+shift[perm[j]]-10*int(preparation)
             for j in range(3)] for i in range(3)]

CRITICAL = [critical(a,u,minus,y) for a,u,y in ((T,U,False),(B,W,True)) for minus in (False,True)]
PREP = [critical(a,u,minus,y,True) for a,u,y in ((T,U,False),(B,W,True)) for minus in (False,True)]
PREP.append([[x-10 for x in row] for row in RETURN])
ALL = CRITICAL + PREP + [RETURN, LOOP]

def extrema(form, box):
    # Enumerate the vertices, including duplicated degenerate-coordinate ends.
    values = [form.at(v) for v in product(*box)]
    low, high = min(values), max(values)
    chosen_low = tuple(ends[0 if c >= 0 else 1] for c,ends in zip(form.c[1:],box))
    chosen_high = tuple(ends[1 if c >= 0 else 0] for c,ends in zip(form.c[1:],box))
    assert low == form.at(chosen_low) and high == form.at(chosen_high)
    return low, high

def affine_step(row, mat, box):
    result, choices, margins = [], [], []
    for j in range(3):
        candidates = [row[i]+mat[i][j] for i in range(3)]
        # Search for a branch valid on the WHOLE box; do not trust a seed.
        valid = [i for i in range(3) if all(extrema(c-candidates[i],box)[0] >= 0 for c in candidates)]
        assert valid, ('no universal affine predecessor', j)
        chosen = valid[0]
        result.append(candidates[chosen]); choices.append(chosen)
        margins.extend(extrema(c-candidates[chosen],box)[0] for c in candidates)
    return result, choices, margins

def check_appendix(text, data, title, stop):
    section = text.split(title,1)[1].split(stop,1)[0]
    listed_origins = [(int(j),int(p),int(e)) for j,p,e in re.findall(r'^  (\d+): \((\d+),(\d+)\)$',section,re.M)]
    assert listed_origins == [(i,*pe) for i,pe in enumerate(data['origins']) if i]
    table = {}
    for line in section.splitlines():
        if not re.match(r'^\s*\d+ \|',line): continue
        j, ds, paths = line.split('|')
        table[int(j)] = (list(map(int, ds.split())),
            [[[int(pair[0]),int(pair[1])] for pair in group.split()] for group in paths.split('/')])
    assert set(table) == set(range(len(data['columns'])))
    for record in data['records']:
        ds, paths = table[record['column']]
        e = record['edge']
        assert ds[e] == record['dominator']
        assert paths[e] == [[p['via'],p['end']] for p in record['paths']]

def family(name, expected_box, expected_lam, axis, signs, eigenrow, expected_minimum, loop_minimum, prefix_minimum, title, stop):
    raw = (INPUT/name).read_bytes()
    data = json.loads(raw)
    assert data['format'] == 'native-affine-columns-v1'
    assert data['variable_order'] == ['1','t','r','b','v']
    box = [tuple(Quad(*end) for end in interval) for interval in data['box']]
    assert box == expected_box
    lam = Aff(data['lambda_coefficients']); assert lam == expected_lam
    assert data['lower_axis'] == axis and data['lower_sign_word'] == signs
    assert data['lower_initial_row'] == eigenrow
    gain = Aff(data['lower_period_gain']); assert gain == lam*len(signs)
    for lo,hi in box: assert lo <= hi
    for a in (T,B): assert extrema(a,box)[0] > 0 and extrema(a,box)[1] < 1
    assert extrema(U,box)[0] > 0 and extrema(T-U,box)[0] > 0
    assert extrema(W,box)[0] > 0 and extrema(B-W,box)[0] > 0
    value_range = tuple(x/2 for x in extrema(lam,box))
    assert -F(1,4) < value_range[0] <= value_range[1] < 0
    cols = [[Aff(f) for f in col] for col in data['columns']]
    assert cols[0] == [Aff(0)]*3 and all(len(c)==3 for c in cols)
    max_entry = max(extrema(f,box)[1] for c in cols for f in c)
    assert max_entry == F(1,3)
    seen, minima, all_slacks = set(), [], []
    for r in data['records']:
        j,e,d = r['column'],r['edge'],r['dominator']
        assert (j,e) not in seen and 0 <= j < len(cols) and e in range(4) and d in range(len(cols))
        seen.add((j,e)); assert len(r['paths']) == 3
        for i,p in enumerate(r['paths']):
            k,l = p['via'],p['end']; assert k in range(3) and l in range(3)
            slack = lam+cols[d][i]-CRITICAL[e][i][k]-RETURN[k][l]-cols[j][l]
            assert slack == Aff(p['slack_coefficients'])
            low,high = extrema(slack,box)
            assert low >= 0 and low == Quad(*p['minimum'])
            minima.append(low)
            all_slacks.append(dict(column=j,edge=e,incoming=i,dominator=d,via=k,end=l,
                                   coefficients=slack.record(),minimum=low.record(),maximum=high.record()))
    assert seen == set(product(range(len(cols)),range(4)))
    assert min(x for x in minima if x>0) == expected_minimum
    expected_stats = dict(columns=len(cols),records=len(seen),inequalities=len(minima),zero_minima=sum(x==0 for x in minima),
                          least_positive_minimum=expected_minimum.record(),maximum_column_entry=max_entry.record())
    assert expected_stats == data['statistics']
    # Rebuild the origin recipe using all nine paths at the exact seed.
    seed = [Quad(*x) for x in data['construction_seed']]
    rebuilt = [[Aff(0)]*3]
    assert data['origins'][0] is None
    for parent,e in data['origins'][1:]:
        assert parent in range(len(rebuilt)) and e in range(4)
        col=[]
        for i in range(3):
            candidates = [CRITICAL[e][i][k]+RETURN[k][l]+rebuilt[parent][l] for k,l in product(range(3),repeat=2)]
            col.append(min(candidates,key=lambda x:x.at(seed))-lam)
        rebuilt.append(col)
    assert rebuilt == cols
    check_appendix((INPUT/'proof.txt').read_text(),data,title,stop)
    row=[Aff(x) for x in eigenrow]; initial=row[:]
    rows=[row]; predecessor=[]; competitor_margins=[]; physical=[]
    for sign in signs:
        for mat in (CRITICAL[2*axis+int(sign=='-')],RETURN):
            physical.append(mat)
            row,choices,margins=affine_step(row,mat,box)
            rows.append(row);predecessor.append(choices);competitor_margins.extend(margins)
    # Equality on N need only hold at fixed b; prove exact restriction.
    identity_bounds=[extrema(f-g-gain,box) for f,g in zip(row,initial)]
    assert all(lo==hi==0 for lo,hi in identity_bounds)
    lowest_prefix=min(extrema(f,box)[0] for rr in rows for f in rr)
    assert lowest_prefix == prefix_minimum and lowest_prefix >= -1
    costs=[extrema(f,box) for m in ALL for rr in m for f in rr]
    assert len(costs)==99 and min(lo for lo,hi in costs)>=-12 and max(hi for lo,hi in costs)<=12
    preparation_max=max(extrema(f,box)[1] for m in PREP for rr in m for f in rr)
    assert preparation_max <= -7
    # For UR <= LL, a single legal path through k=j suffices for an upper bound.
    assert all(extrema(m[i][j]+RETURN[j][j]+2,box)[1] <= 0 for m in PREP for i,j in product(range(3),repeat=2))
    loop_slacks=[extrema(CRITICAL[1][i][k]+RETURN[k][j]+1,box)[0] for i,j,k in product(range(3),repeat=3)]
    assert len(loop_slacks)==27 and min(loop_slacks)==loop_minimum and min(loop_slacks)>0
    out=dict(PASS=True,certificate=name,sha256=hashlib.sha256(raw).hexdigest(),**expected_stats,
             value_range=[x.record() for x in value_range],all_upper_slacks=all_slacks,
             physical_period_length=len(physical),period_sign_word=signs,period_gain=gain.record(),
             physical_rows=[[f.record() for f in rr] for rr in rows],physical_predecessors=predecessor,
             lower_competitors=len(competitor_margins),lower_zero_margins=sum(x==0 for x in competitor_margins),
             minimum_raw_prefix=lowest_prefix.record(),maximum_preparation_entry=preparation_max.record(),
             least_loop_path_margin=min(loop_slacks).record(),whole_domain_eigenidentity=True)
    return out,box,physical,lam

def numeric_step(row,mat):
    return [min(row[i]+mat[i][j] for i in range(3) if row[i] is not None) for j in range(3)]

def period_details(at,physical):
    word=[[[f.at(at) for f in rr] for rr in mat] for mat in physical]
    matrix=[]; paths=[]
    for start in range(3):
        row=[Quad(0) if i==start else None for i in range(3)]
        pp=[[start] if i==start else None for i in range(3)]
        for mat in word:
            winners=[min((row[i]+mat[i][j],i) for i in range(3) if row[i] is not None) for j in range(3)]
            row=[v for v,i in winners];pp=[pp[i]+[j] for j,(v,i) in enumerate(winners)]
        matrix.append(row);paths.append(pp)
    cycles=[(0,),(1,),(2,),(0,1),(0,2),(1,2),(0,1,2),(0,2,1)]
    means=[sum((matrix[c[i]][c[(i+1)%len(c)]] for i in range(len(c))),Quad())/len(c) for c in cycles]
    for start in range(3):
        for end in range(3):
            p=paths[start][end]
            assert sum((word[k][p[k]][p[k+1]] for k in range(len(word))),Quad()) == matrix[start][end]
    return dict(matrix=[[x.record() for x in rr] for rr in matrix],cycle_means=[x.record() for x in means],
                constant_state_costs=[sum((m[i][i] for m in word),Quad()).record() for i in range(3)],
                closed_path_0=paths[0][0],closed_path_0_cost=matrix[0][0].record())

def short_horizons(at,lam,max_n=6):
    # Exact enumeration of every Alice word, all 11 labels, all 12 starts.
    mats=[[[f.at(at) for f in rr] for rr in mat] for mat in ALL]
    value=lam.at(at)/2
    results=[]
    outgoing={0:[(e,1) for e in range(9)]+[(10,0)],1:[(9,0)]}
    for bob in ('free',0,1,2):
        initial=[Quad(0) if bob=='free' or bob==i else None for i in range(3)]
        by_alice=[]
        for alice in (0,1):
            words=[(alice,initial)]
            best=[]
            for n in range(max_n+1):
                h=max(min(x for x in row if x is not None) for state,row in words)
                assert n*value-3 <= h <= n*value+1
                best.append(h)
                if n<max_n:
                    words=[(target,numeric_step(row,mats[e])) for state,row in words for e,target in outgoing[state]]
            by_alice.append(best)
        for alice in (0,1,'free'):
            hs=[max(a,b) for a,b in zip(*by_alice)] if alice=='free' else by_alice[alice]
            assert all(n*value-3<=h<=n*value+1 for n,h in enumerate(hs))
            results.append(dict(alice=alice,bob=bob,H=[x.record() for x in hs]))
    # Actual L / RL is exactly -1 for all 8 prescribed/free Bob initializations.
    for alice,bob in product((0,1),('free',0,1,2)):
        row=[Quad(0) if bob=='free' or bob==i else None for i in range(3)]
        if alice: row=numeric_step(row,mats[9])
        row=numeric_step(row,mats[10]);assert row == [Quad(-1)]*3
    return dict(max_horizon=max_n,all_twelve_start_conventions=results,actual_entry_checks=8)

def main():
    s=Quad(0,1)
    native_box=[(Quad('2499/10000','2/15'),Quad('2501/10000','2/15')),
                (Quad('1999/10000'),Quad('2001/10000')),(Quad('18/23'),Quad('18/23')),
                (Quad('99/2000'),Quad('21/400'))]
    six_box=[(Quad('199/300'),Quad('2/3')),(Quad('7/15'),Quad('19/40')),
             (Quad('149/200'),Quad('151/200')),(Quad('33/50'),Quad('67/100'))]
    n,nb,nphys,nlam=family('native-certificate.json',native_box,(Aff(F(1,23))-W)/23,1,
        '+---+----+---+----+----',[0,1,0],Quad('-62294/991875','2/45'),
        Quad('1799/6000','4/45'),Quad('-22/69'),'NATIVE SLAB (N)','SIX-EDGE BOX (S)')
    q,sb,sphys,slam=family('six-edge-certificate.json',six_box,(T-U-F(1,3))/3,0,
        '+--',[0,0,1],Quad('11/900'),Quad('541/1800'),Quad('-2/9'),'SIX-EDGE BOX (S)','END OF PROOF')
    gain=T-U-F(1,3)
    first=[-T/3,2*T/3,1-T/3]
    second=[F(1,3)-2*T/3,F(1,3)+T/3-U,F(4,3)-2*T/3]
    explicit_rows=[[Aff(0),Aff(0),Aff(1)],first,first,second,second,
                   [gain,gain,F(5,3)-T],[gain,gain,1+gain]]
    assert q['physical_rows']==[[f.record() for f in rr] for rr in explicit_rows]
    # Literal chamber, independently transcribed from immutable (213.3).
    d=T-U;e=B-W;c=3*B-2;h=1-d-e;ell=Aff(F(1,3));width=c+h
    chamber=[U,T-U,1-T,W,d-W,B-d,1-B,c,h,
        ell,ell-(1-B),ell-(1-2*T+U),ell-(2-2*B-d),
        2-2*B-W-ell-h,3-3*B-d-ell-h,1-d-ell-width,
        1-B-d+W,B-d-T,1-B+d+T-B-W,
        2*B-1-T,2*T-c,2*B-1-ell,ell+width-(2*B-1)]
    chamber_minima=[extrema(f,nb)[0] for f in chamber]
    assert len(chamber_minima)==23 and all(x>0 for x in chamber_minima)
    assert 8*991875**2-2025*62294**2==12429692100
    at=[Quad('1/4','2/15'),Quad('1/5'),Quad('18/23'),Quad('1/20')]
    detail=period_details(at,nphys)
    expected=[['-3/460','457/460','-3/460'],['-463/460','-3/460','-463/460'],['-3/460','457/460','-3/460']]
    assert detail['matrix']==[[Quad(x).record() for x in rr] for rr in expected]
    assert detail['cycle_means']==[Quad('-3/460').record()]*8
    assert detail['constant_state_costs']==[Quad().record()]*3
    assert nlam.at(at)/2==Quad('-3/21160')
    irr_n=at[:];irr_n[3]=Quad('1/20')+(s-1)/10000
    irr_s=[Quad('2/3')-(s-1)/1000,s/3,Quad('3/4')+(s-1)/1000,Quad('2/3')+(s-1)/1000]
    assert nlam.at(irr_n)/2==Quad('-1477/10580000','-1/460000')
    assert slam.at(irr_s)/2==Quad('1003/18000','-1003/18000')
    assert all(x.b for x in irr_s)
    threshold_checks=[]
    for point,box,lam,domain in ((irr_n,nb,nlam,'N'),(irr_s,sb,slam,'S')):
        assert all(lo<x<hi if lo<hi else x==lo for x,(lo,hi) in zip(point,box))
        val=lam.at(point)/2;assert val<0
        for offset in (Quad('-1/1000000'),Quad(),Quad('1/1000000')):
            z=val+offset;assert z<0
            numerator=Quad('1/23')-point[3] if domain=='N' else point[0]-point[1]-Quad('1/3')
            factor=46 if domain=='N' else 6
            assert (val>=z)==(numerator>=factor*z)
            threshold_checks.append(dict(domain=domain,value=val.record(),threshold=z.record(),closed_ge=val>=z))
    assert Quad('99/2000')-(Quad('1/25')+Quad('1/16000'))==Quad('151/16000')
    # A strict counterexample to extending N down to the known zero-cap face.
    assert Quad('1/25') < Quad('99/2000')
    out=dict(PASS=True,independence='No author or precursor Python imported; integer-isqrt field order; exhaustive vertex extrema.',
        native=n,six_edge=q,native_chamber_minima=[x.record() for x in chamber_minima],
        concrete_native=detail,closed_negative_threshold_checks=threshold_checks,
        native_small_horizons=short_horizons(at,nlam),six_edge_small_horizons=short_horizons(irr_s,slam))
    print(json.dumps(out,indent=2))

if __name__=='__main__': main()
