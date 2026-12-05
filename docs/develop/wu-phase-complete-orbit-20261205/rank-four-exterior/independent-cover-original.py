"""Independent exact arithmetic audit of the full-rank exterior and ratio sectors.

No imported proof/checker code and no floating-point decisions.
"""
from fractions import Fraction as F
from itertools import product, permutations
from pathlib import Path
import hashlib
import json
import os
import subprocess
import sys

assert sys.version_info >= (3,12)
PIN='73722774e7aa582fce9d21b4cc21c357dccb5873'
THEORY=Path('/Users/macstudio/omega/trureturing-source-theories')
INPUTS=Path('../paired-rank-two-frontier').resolve()
ENV=dict(os.environ,GIT_NO_LAZY_FETCH='1',GIT_OPTIONAL_LOCKS='0')
manifest={}
for name in ('all-rank-three.txt','rank-three-replay.py'):
    path='docs/develop/wu-phase-complete-orbit-20261205/rank-three/'+name
    data=subprocess.check_output(['git','show',f'{PIN}:{path}'],cwd=THEORY,env=ENV)
    assert data==(INPUTS/name).read_bytes()
    manifest[path]=hashlib.sha256(data).hexdigest()
for name in ('WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md','WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_II.md','WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md','WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md'):
    path='docs/develop/theory/ContextualSpacetimeQuantum/'+name
    data=subprocess.check_output(['git','show',f'{PIN}:{path}'],cwd=THEORY,env=ENV)
    manifest[path]=hashlib.sha256(data).hexdigest()
for name in ('rank-four-localization.txt','rank-four-localization-replay.py','rank-four-ratio.txt','rank-four-ratio-replay.py','thin-spectral-tail.txt'):
    manifest[str(INPUTS/name)]=hashlib.sha256((INPUTS/name).read_bytes()).hexdigest()
Path('source-pins.json').write_text(json.dumps({'theory_pin':PIN,'sha256':manifest},indent=2)+'\n')
print('PASS exact accepted input bytes at Theory #450',flush=True)

# Independent logarithm constants, 40 terms and a compact 10^20 grid.
def bracket(x,n=40):
    z=(x-1)/(x+1)
    terms=F(0); power=z
    for j in range(n):
        terms+=2*power/(2*j+1)
        power*=z*z
    return terms,terms+2*power/((2*n+1)*(1-z*z))

def rounded_bracket(x):
    lo,hi=bracket(x)
    grid=10**20
    return F((lo*grid).__floor__(),grid), F((hi*grid).__ceil__(),grid)

ln2lo,ln2hi=rounded_bracket(F(2))
_,ln98hi=rounded_bracket(F(9,8))
_,lncoldhi=rounded_bracket(F(4097,4096))
alow=F(255,1456)/ln2hi
ahigh=F(255,1456)/ln2lo
gamma=F(9,16388); theta=F(71,156); field=F(352,91); af=F(765,364)
cold=gamma-ahigh*lncoldhi
lowcoef=(3-af)/8-ahigh*ln98hi
highcoef=F(765,1456)+ahigh*ln98hi
assert lowcoef>0

# Positive series with independent 60-bit down-rounded arithmetic.
scale=2**60
def log_lower(x):
    assert x>=1
    p,q=x.numerator,x.denominator
    exponent=0
    while p>=2*q:
        q*=2; exponent+=1
    assert q<=p<2*q
    z=(p-q)*scale//(p+q)
    z2=z*z//scale
    power=z; total=0
    for j in range(24):
        total+=power//(2*j+1)
        power=power*z2//scale
    return exponent*ln2lo+F(2*total,scale)

R=(F(7,4),F(7,3)); C=(F(0),F(217,300)); U=(F(0),F(1))
RC=(F(49,25),F(51,25)); CC=(F(7,100),F(1,5)); UC=(F(4,25),F(41,50))
regions=[(R,(C[0],CC[0]),U,True),(R,(CC[1],F(7,20)),U,True),(R,(F(7,20),C[1]),U,False),((R[0],RC[0]),CC,U,True),((RC[1],R[1]),CC,U,True),(RC,CC,(U[0],UC[0]),True),(RC,CC,(UC[1],U[1]),True)]

def volume(box):
    result=F(1)
    for lo,hi in box: result*=hi-lo
    return result

assert sum(volume(b[:3]) for b in regions)==volume((R,C,U))-volume((RC,CC,UC))
# Membership is constant on each elementary interval and on every boundary.
for r,c,u in product(*[sorted(set([outer[0],outer[1],inner[0],inner[1]])) for outer,inner in [(R,RC),(C,CC),(U,UC)]]):
    interior=all(a<x<b for x,(a,b) in zip((r,c,u),(RC,CC,UC)))
    covered=any(all(a<=x<=b for x,(a,b) in zip((r,c,u),reg[:3])) for reg in regions)
    assert covered== (not interior)
assert 2*C[1]**3/(1+R[0]**3+2*C[1]**3)<F(1,8)
assert 272-256*C[1]-16*C[1]**2>0

# Re-derived interval bound, no companion functions loaded.
def lower(bounds,small,ratio=False):
    (a,b),(c,e)=bounds[:2]
    if ratio:
        d0=F(0); d1=e/7
        t0=1+a**3+c**3
        t1=1+b**3+e**3+d1**3
        m0=c**3/(1+b**3+c**3)
    else:
        v,w=bounds[2]
        d0=c*v; d1=e*w
        t0=1+a**3+c**3+d0**3
        t1=1+b**3+e**3+d1**3
        m0=(c**3+d0**3)/(1+b**3+c**3+d0**3)
    m1=(e**3+d1**3)/(1+a**3+e**3+d1**3)
    entropy=m0*(1-m0)
    if small or ratio:
        if m0: entropy+=m0*log_lower(1/m0)
    else:
        for root in (c,d0):
            mass=root**3/t1
            if mass: entropy+=mass*log_lower(1/mass)
    if ratio:
        extra=lowcoef*m0 if small else -highcoef*m1
    elif small:
        distance=max(F(0),2*v-1,1-2*w)
        extra=min(theta*c**3*distance**2*(1+2*v)/(4*t1),lowcoef*m0)
    else:
        extra=-highcoef*m1
    distance=max(F(0),a-2,2-b)
    warm=theta*distance**2*(2+a)/(4*t1)
    mixed=(256*e**2*b+16*e*b**2+256*d1**2+16*d1)/t0
    credit=272-256*e-16*e**2
    assert credit>0
    return cold+warm+alow*entropy+extra-gamma*(mixed+field**2/(4*credit))

stats=[]
def cover(box,small,ratio=False):
    target=F(1,100000) if ratio else F(1,200000)
    pending=[(box,0)]; leaves=0; depthmax=0; minvalue=None; coveredvolume=F(0)
    while pending:
        bounds,depth=pending.pop()
        value=lower(bounds,small,ratio)
        if value>target:
            leaves+=1; depthmax=max(depthmax,depth)
            minvalue=value if minvalue is None else min(minvalue,value)
            coveredvolume+=volume(bounds)
        else:
            assert depth<43,(bounds,value)
            weights=(1,1) if ratio else (1,2,bounds[1][1])
            k=max(range(len(bounds)),key=lambda i:(bounds[i][1]-bounds[i][0])*weights[i])
            lo,hi=bounds[k]; mid=(lo+hi)/2
            for half in ((lo,mid),(mid,hi)):
                child=list(bounds); child[k]=half
                pending.append((tuple(child),depth+1))
    assert coveredvolume==volume(box)
    floored=F((minvalue*10**18).__floor__(),10**18)
    assert floored>target
    row={'sector':'ratio' if ratio else 'exterior','box':[[str(x) for x in pair] for pair in box],'leaves':leaves,'maximum_depth':depthmax,'volume':str(coveredvolume),'minimum_leaf_floor_rounded_down':str(floored),'target':str(target)}
    stats.append(row)
    print('PASS',json.dumps(row),flush=True)

for r,c,u,small in regions: cover((r,c,u),small)
for c,small in [((F(0),F(7,20)),True),((F(7,20),C[1]),False)]: cover((R,c),small,True)

# Check all vertices of the two-row substochastic polytope: partial matchings.
# This is supplemental finite evidence for the analytic rearrangement argument.
for x0,x1,y in [(F(9),F(1),(F(7),F(4),F(2),F(0))),(F(3),F(3),(F(4),F(4),F(1),F(1)))]:
    for j,k in product(range(-1,4),repeat=2):
        if j==k and j>=0: continue
        value=(x0*y[j] if j>=0 else 0)+(x1*y[k] if k>=0 else 0)
        assert value<=x0*y[0]+x1*y[1]

# Uniform least-eigenvalue consequence of the new open box.
r,c,u=RC[1],CC[0],UC[0]
least=(c*u)**3/(1+r**3+c**3+(c*u)**3)
assert least>F(1,344*10**6)
assert theta*F(977,1000)*F(13,1480)-F(243,64000)==F(3869,35520000)>F(1,100000)
tail=F(19,40000)-3*F(1,10**6)-gamma*(272*F(1,10**6)+(768*F(11,200)+16)/100+(144*F(11,200)+256)/10000)
assert tail>F(1,8000)
condition=(RC[1]/(CC[0]*UC[0]))**3
print('PASS uniform lambda_4 >',least,'and condition number <',condition,flush=True)
print('PASS ratio exterior floor and thin-tail rational constants',flush=True)
Path('independent-statistics.json').write_text(json.dumps({'theory_pin':PIN,'covers':stats,'lambda4_lower_bound':str(least),'spectral_condition_number_upper_bound':str(condition),'thin_tail_lower_bound':str(tail)},indent=2)+'\n')
print('ALL INDEPENDENT EXACT CHECKS PASSED',flush=True)
