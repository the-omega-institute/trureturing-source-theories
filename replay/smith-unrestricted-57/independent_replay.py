#!/usr/bin/env python3
"""Independent original-coordinate 56-query replay. Python standard library.
No author imports, minimax, repository access, or probabilistic acceptance.
"""
from collections import Counter, deque
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import random

ROWS = ((0,1),(0,2),(2,1),(0,3),(3,1))
NAMES = ('ab','ac','cb','ad','db')
LENGTHS = (4,5,4,5)*5+(1,)*4
OFFSETS = tuple(sum(LENGTHS[:i]) for i in range(24))
TYPES = tuple(i for i,n in enumerate(LENGTHS) for _ in range(n))
PREFIX = tuple(OFFSETS[q]+j for j in range(2) for q in range(20))


def boundary(horizontal, d):
    out = [0]*4
    for q,x in enumerate(horizontal):
        u,v = ROWS[q//4]
        out[u] -= x; out[v] += x
    return tuple(x%d for x in out)


def current(horizontal, d):
    assert boundary(horizontal,d) == (0,)*4
    upper = [x if q%4<2 else 0 for q,x in enumerate(horizontal)]
    return tuple(x%d for x in horizontal)+tuple(-x%d for x in boundary(upper,d))


def physical(c):
    return tuple(c[q] for q in TYPES)


def geometry():
    out=[]; n=8
    for q,length in enumerate(LENGTHS[:20]):
        u,v=ROWS[q//4]; layer=int(q%4>=2)
        path=[2*u+layer]+list(range(n,n+length-1))+[2*v+layer]
        n+=length-1
        out.extend(zip(path,path[1:]))
    out.extend((2*v+1,2*v) for v in range(4))
    assert n==78 and len(out)==len(set(out))==94
    return tuple(out)


EDGES=geometry()
DIRECT_CHECKED=set()


def check_current(c,d):
    b=[0]*78
    for (u,v),x in zip(EDGES,physical(c)):
        b[u]-=x; b[v]+=x
    assert not any(x%d for x in b)


def girth():
    adj=[[] for _ in range(78)]
    for i,(u,v) in enumerate(EDGES):
        adj[u].append((v,i)); adj[v].append((u,i))
    best=95
    for cut,(s,t) in enumerate(EDGES):
        queue=deque([(s,0)]); seen={s}
        while queue:
            u,k=queue.popleft()
            if u==t:
                best=min(best,k+1); break
            for v,i in adj[u]:
                if i!=cut and v not in seen:
                    seen.add(v); queue.append((v,k+1))
    assert best==9
    return best


@lru_cache(None)
def error_catalogue(d):
    """Direct sparse errors: exact conservation, no branch classification."""
    out={}
    for n in range(3):
        for positions in combinations(range(20),n):
            for values in product(range(1,d),repeat=n):
                h=[0]*20
                for q,x in zip(positions,values): h[q]=x
                out.setdefault(boundary(h,d),[]).append((tuple(zip(positions,values)),2*n))
    return out


def unanimous_fibre(reports,d):
    out={}
    for errors,cost in error_catalogue(d).get(boundary(reports,d),[]):
        h=list(reports)
        for q,x in errors: h[q]=(h[q]-x)%d
        c=current(h,d); check_current(c,d)
        assert c not in out
        out[c]=cost
    return out


def single_edge(sigma,d):
    for e,(u,v) in enumerate(ROWS):
        delta=sigma[v]
        if delta and all(x==((-delta if j==u else delta if j==v else 0)%d)
                         for j,x in enumerate(sigma)):
            return e,delta
    return None


def marked_fibre(samples,d):
    marked=[q for q in range(20) if len(set(samples[q][:2]))>1]
    unmarked=[q for q in range(20) if q not in marked]
    baseline=[s[0] for s in samples]
    choices=[[(x,sum(y!=x for y in samples[q])) for x in range(d)] for q in marked]
    out={}
    for tuple_choices in product(*choices):
        cost=sum(c for _,c in tuple_choices)
        if cost>4: continue
        h=baseline.copy()
        for q,(x,_) in zip(marked,tuple_choices): h[q]=x
        sigma=boundary(h,d)
        if not any(sigma):
            out[current(h,d)]=cost
        if cost<=2:
            found=single_edge(sigma,d)
            if found:
                e,delta=found
                for q in unmarked:
                    if q//4==e:
                        other=h.copy(); other[q]=(other[q]-delta)%d
                        out[current(other,d)]=cost+2
    for c,cost in out.items():
        assert cost==sum(sum(x!=c[q] for x in s) for q,s in enumerate(samples))
        check_current(c,d)
    signature=(d,tuple((q,len(samples[q]),tuple(sorted(Counter(samples[q]).values()))) for q in marked))
    if signature not in DIRECT_CHECKED:
        # Separate exhaustive coefficient recursion: no syndrome/row selection.
        domains=[[(x,sum(y!=x for y in s)) for x in range(d)] for s in samples]
        suffix=[0]*21
        for q in range(19,-1,-1): suffix[q]=suffix[q+1]+min(n for _,n in domains[q])
        direct={}
        def visit(q,h,cost):
            if cost+suffix[q]>4: return
            if q==20:
                if not any(boundary(h,d)): direct[current(h,d)]=cost
                return
            for x,n in domains[q]:
                if cost+n+suffix[q+1]<=4: visit(q+1,h+[x],cost+n)
        visit(0,[],0)
        assert direct==out,'Independent exhaustive coefficient list differs'
        DIRECT_CHECKED.add(signature)
    return out


def update(live,q,r):
    return {c:n+(c[q]!=r) for c,n in live.items() if n+(c[q]!=r)<=4}


def weight(live): return sum(5-n for n in live.values())


class Decoder:
    def __init__(self,word,d):
        self.word=tuple(word); self.d=d; self.used=[0]*24
        self.trace=[]; self.replies=[]; self.tags=[]; self.live={}
    def read(self,q):
        assert self.used[q]<LENGTHS[q],('capacity',q,self.used)
        p=OFFSETS[q]+self.used[q]; self.used[q]+=1
        self.trace.append(p); r=self.word[p]%self.d; self.replies.append(r)
        return r
    def observe(self,q):
        r=self.read(q); self.live=update(self.live,q,r)
        assert self.live,('illegal word',self.trace)
        return r
    def finish(self):
        old_queries=len(self.trace); budget=weight(self.live)-1
        while len(self.live)>1:
            available=[q for q in range(24) if self.used[q]<LENGTHS[q]
                       and len({c[q] for c in self.live})>1]
            assert available,'Distance-nine separator failed'
            before=weight(self.live); self.observe(available[0])
            assert weight(self.live)<before
        assert len(self.trace)-old_queries<=budget
    def run(self):
        d=self.d
        samples=[[self.read(q)] for q in range(20)]
        for q in range(20): samples[q].append(self.read(q))
        marked=[q for q in range(20) if samples[q][0]!=samples[q][1]]
        if marked:
            k=len(marked); assert k<=4
            for q in marked:
                while self.used[q]<LENGTHS[q]: samples[q].append(self.read(q))
            minima=[len(samples[q])-max(Counter(samples[q]).values()) for q in marked]
            M=sum(minima); assert M<=4
            self.live=marked_fibre(samples,d); assert self.live
            self.tags.append('marked-k%d-M%d'%(k,M))
            self.tags.append('marked-k%d-min%d'%(k,min(minima)))
            self.tags.append('marked-k%d-shape-'%k+'-'.join(map(str,sorted(minima))))
            W=weight(self.live)
            if k==1: assert W<=(10 if M==1 else 11)
            elif k==2:
                assert W<=(6 if M==2 else 4)
                if M>2: assert all(c[q]==samples[q][0] for c in self.live for q in range(20) if q not in marked)
            elif k==3:
                assert W<=2 if M==4 else len(self.live)==1
            else: assert len(self.live)==1
            self.finish()
            assert len(self.trace)<= {1:53,2:51,3:50,4:52}[k]
        else:
            reports=[s[0] for s in samples]; sigma=boundary(reports,d)
            self.live=unanimous_fibre(reports,d); assert self.live
            if not any(sigma):
                self.tags.append('zero')
                base=current(reports,d)
                a=(self.observe(20)-base[20])%d
                b=(self.observe(21)-base[21])%d
                self.tags.append('zero-verticals-%d'%((a!=0)+(b!=0)))
                if a==b==0:
                    for j,q in enumerate(q for e in range(5) for q in (4*e,4*e+2)):
                        if (self.observe(q)-base[q])%d:
                            self.tags.append('zero-first-nonzero-%d'%(j+1)); break
                    else: self.tags.append('zero-ten-zeros')
                    assert len(self.live)<=2
                else:
                    assert weight(self.live)<= (7 if a and b else 12)
                self.finish()
            elif (found:=single_edge(sigma,d)):
                e,delta=found; u,v=ROWS[e]
                self.tags.append('single-'+NAMES[e])
                h=reports.copy(); h[4*e]=(h[4*e]-delta)%d; base=current(h,d)
                a=(self.observe(20+u)-base[20+u])%d
                b=(self.observe(20+v)-base[20+v])%d
                if a not in (0,delta):
                    self.tags.append('single-third-first')
                    assert weight(self.live)<=8
                elif b not in (0,-delta%d):
                    self.tags.append('single-third-second')
                    assert weight(self.live)<=6
                else:
                    self.tags.append('single-normal-%d%d'%(a!=0,b!=0))
                    q=4*e+(0 if a==0 else 2); common=delta if a==0 else 0
                    r=(self.observe(q)-base[q])%d
                    if r!=common:
                        self.tags.append('single-probe-away'); assert weight(self.live)<=5
                    elif e==0:
                        self.tags.append('single-ab-fourth')
                        r=(self.observe(5 if a==0 else 6)-base[5 if a==0 else 6])%d
                        self.tags.append('single-ab-fourth-'+('zero' if r==0 else 'minus' if r==-delta%d else 'third'))
                        assert weight(self.live)==(13 if r==0 else 5 if r==-delta%d else 3)
                    else:
                        self.tags.append('single-peripheral-common'); assert weight(self.live)<=11
                assert len(self.trace)-40+weight(self.live)-1<=16
                self.finish()
            else:
                self.tags.append('other-support-%d'%sum(x!=0 for x in sigma))
                assert all(c==4 for c in self.live.values())
                rows={q//4 for c in self.live for q in range(20) if c[q]!=reports[q]}
                assert len(rows)<=4
                for e in sorted(rows):
                    for j in range(4): self.observe(4*e+j)
                assert len(self.live)==1
        assert len(self.live)==1 and len(self.trace)<=56
        assert len(self.trace)==len(set(self.trace))
        c=next(iter(self.live)); check_current(c,d)
        assert sum(self.word[p]%d!=c[TYPES[p]] for p in range(94))<=4
        return physical(c)


def replay(word,target,d,stats,witnesses):
    assert len(word)==len(target)==94
    assert sum(x!=y for x,y in zip(word,target))<=4
    dec=Decoder(word,d); actual=dec.run(); assert actual==target
    stats['words']+=1; stats['queries'][len(dec.trace)]+=1
    for tag in dec.tags:
        stats['branches'][tag]+=1
        if tag not in witnesses:
            witnesses[tag]={'d':d,'honest':list(target),'word':list(word),
                            'queries':dec.trace,'replies':dec.replies,'branches':dec.tags}
    if len(dec.trace)>stats['maximum']:
        stats['maximum']=len(dec.trace)
        witnesses['longest']={'d':d,'honest':list(target),'word':list(word),
                              'queries':dec.trace,'replies':dec.replies,'branches':dec.tags}


def materialize_prefix(reports,c,d,extra=()):
    word=list(physical(c))
    for p in PREFIX: word[p]=reports[TYPES[p]]
    for p,x in extra: word[p]=x%d
    return word


def exact_counts():
    summary=[]
    for d in range(2,9):
        catalogue=error_catalogue(d)
        assert len(catalogue[(0,)*4])==1+30*(d-1)
        single=[]; other=Counter()
        for sigma,errors in catalogue.items():
            if not any(sigma): continue
            found=single_edge(sigma,d)
            if found:
                e,delta=found
                assert len(errors)==6*d+(24 if e==0 else 8)
                assert Counter(c for _,c in errors)==Counter({2:4,4:len(errors)-4})
                single.append((e,delta,len(errors)))
            else:
                assert all(c==4 for _,c in errors)
                E={q//4 for es,_ in errors for q,_ in es}
                assert len(E)<=4
                pairs={tuple(sorted({q//4 for q,_ in es})) for es,_ in errors}
                assert len(errors)==16*len(pairs)
                other[(sum(x!=0 for x in sigma),len(pairs),len(E))]+=1
        assert len(single)==5*(d-1)
        # Covers every possible divergence of a legal unanimous transcript.
        summary.append({'d':d,'zero_count':1+30*(d-1),
                        'single_counts':{'ab':6*d+24,'each_peripheral':6*d+8},
                        'possible_syndromes':len(catalogue),
                        'other_signature_counts':{str(k):v for k,v in sorted(other.items())}})
    return summary


def prelude_checks(stats,witnesses):
    cases=leaves=0
    for d in range(2,7):
        for e in range(5):
            for delta in range(1,d):
                reports=[0]*20; reports[4*e]=delta
                initial=unanimous_fibre(reports,d)
                u,v=ROWS[e]; base_h=reports.copy(); base_h[4*e]=0; base=current(base_h,d)
                def walk(live,extra,stage,a=None,b=None):
                    nonlocal leaves
                    if stage==0: q=20+u
                    elif stage==1: q=20+v
                    elif stage==2 and a in (0,delta) and b in (0,-delta%d): q=4*e+(0 if a==0 else 2)
                    elif stage==3 and e==0 and extra[-1][1]==(delta if a==0 else 0): q=5 if a==0 else 6
                    else:
                        assert len(extra)+weight(live)-1<=16
                        c=next(iter(live)); word=materialize_prefix(reports,c,d,extra)
                        replay(word,physical(c),d,stats,witnesses); leaves+=1
                        return
                    p=OFFSETS[q]+(2 if q<20 else 0)
                    for r in range(d):
                        after=update(live,q,r)
                        if after:
                            walk(after,extra+[(p,r)],stage+1,r if stage==0 else a,r if stage==1 else b)
                walk(initial,[],0); cases+=1
    return {'single_edge_delta_cases':cases,'all_legal_terminal_prelude_traces':leaves}


def representative_words(stats,witnesses):
    rng=random.Random(560094)
    # One honest suffix for every candidate at every possible small syndrome.
    fibre_cases=0
    for d in (2,3,4):
        for sigma,errors in error_catalogue(d).items():
            # The first sparse error itself has exactly this observed divergence.
            reports=[0]*20
            for q,x in errors[0][0]: reports[q]=x
            live=unanimous_fibre(reports,d)
            cs=list(live)
            for i,c in enumerate(cs):
                for other in cs[:i]:
                    assert sum(n for n,x,y in zip(LENGTHS,c,other) if x!=y)>=9
            for c in live:
                replay(materialize_prefix(reports,c,d),physical(c),d,stats,witnesses)
            fibre_cases+=1
    # Complete binary normalized ab fibre, including all remaining suffix errors.
    reports=[1]+[0]*19; live=unanimous_fibre(reports,2)
    fresh=[p for p in range(94) if p not in PREFIX]
    binary=0
    for c,cost in live.items():
        for n in range(5-cost):
            for positions in combinations(fresh,n):
                word=materialize_prefix(reports,c,2,[(p,1-c[TYPES[p]]) for p in positions])
                replay(word,physical(c),2,stats,witnesses); binary+=1
    assert binary==5976
    # Zero branch: every location/amplitude of its first nonzero horizontal probe,
    # plus every vertical reply pair, with honest suffix static completion.
    zero_cases=0
    for d in (2,3,4,6):
        reports=[0]*20; initial=unanimous_fibre(reports,d)
        for a,b in product(range(d),repeat=2):
            live=update(update(initial,20,a),21,b)
            if not live: continue
            extra=[(90,a),(91,b)]
            if a or b:
                for c in live:
                    replay(materialize_prefix(reports,c,d,extra),physical(c),d,stats,witnesses); zero_cases+=1
            else:
                previous=extra.copy()
                live0=live
                for q in (q for e in range(5) for q in (4*e,4*e+2)):
                    for r in range(1,d):
                        after=update(live0,q,r)
                        for c in after:
                            replay(materialize_prefix(reports,c,d,previous+[(OFFSETS[q]+2,r)]),physical(c),d,stats,witnesses); zero_cases+=1
                    previous.append((OFFSETS[q]+2,0)); live0=update(live0,q,0)
                c=next(iter(live0))
                replay(materialize_prefix(reports,c,d,previous),physical(c),d,stats,witnesses); zero_cases+=1
    # Representative marked words cover the claimed cost divisions. All rows
    # and both lengths occur; the specified one-path suffixes are exhausted below.
    marked_cases=0; frequency_patterns=set()
    for d in (2,3,4,5,6):
        h=[0]*20; h[1]=1; h[2]=-1; h[4]=2; h[5]=-2
        shift=current(h,d); target=physical(shift)
        for k in range(1,5):
            for _ in range(250):
                qs=rng.sample(range(20),k)
                positions=[OFFSETS[q]+rng.randrange(2) for q in qs]
                remaining=rng.randrange(5-k)
                choices=[p for q in qs for p in range(OFFSETS[q],OFFSETS[q]+LENGTHS[q]) if p not in positions]
                # Also place errors on unmarked later segments / verticals.
                choices += [90,91,92,93]
                positions += rng.sample(choices,remaining)
                word=list(target)
                for p in positions: word[p]=(word[p]+rng.randrange(1,d))%d
                replay(word,target,d,stats,witnesses); marked_cases+=1
                frequency_patterns.add(tuple(sorted(tuple(sorted(Counter(word[OFFSETS[q]:OFFSETS[q]+LENGTHS[q]]).values(),reverse=True)) for q in qs)))
        # Specified nonmodal/multimodal cases on a length-four and length-five path.
        for q in (0,1,6,7,16,19):
            n=LENGTHS[q]
            for errors in product(range(d),repeat=n-2):
                # First prefix values differ, and actual static cost is <=4.
                values=(1,0)+errors
                base=shift[q]
                word=list(target)
                for j,x in enumerate(values): word[OFFSETS[q]+j]=(base+x)%d
                if sum(x!=y for x,y in zip(word,target))<=4:
                    replay(word,target,d,stats,witnesses); marked_cases+=1
    return {'all_syndrome_fibres':fibre_cases,'binary_ab_complete_words':binary,
            'zero_branch_completions':zero_cases,'marked_static_words':marked_cases,
            'marked_frequency_patterns':len(frequency_patterns)}


def main():
    stats={'words':0,'maximum':0,'queries':Counter(),'branches':Counter()}; witnesses={}
    distance=girth(); counts=exact_counts()
    prelude=prelude_checks(stats,witnesses)
    families=representative_words(stats,witnesses)
    required={'zero','zero-verticals-0','zero-verticals-1','zero-verticals-2','zero-ten-zeros',
              'zero-first-nonzero-10','single-third-first','single-third-second','single-probe-away',
              'single-ab-fourth-zero','single-ab-fourth-minus','single-ab-fourth-third',
              'single-peripheral-common','other-support-2','other-support-3','other-support-4',
              'marked-k1-M1','marked-k1-M2','marked-k1-M3','marked-k1-M4',
              'marked-k2-M2','marked-k2-M3','marked-k2-M4','marked-k3-M3','marked-k3-M4','marked-k4-M4'}
    required.update({'marked-k2-shape-1-3','marked-k2-shape-2-2','marked-k3-shape-1-1-2'})
    required.update('single-'+x for x in NAMES)
    required.update('single-normal-'+x for x in ('00','01','10','11'))
    assert required<=set(stats['branches']),required-set(stats['branches'])
    assert stats['maximum']==56
    result={'status':'PASS','independent_author_imports':False,'geometry':{'vertices':78,'edges':94,'girth':distance},
            'exact_unanimous_counts':counts,'prelude_checks':prelude,'static_families':families,
            'static_words':stats['words'],'max_queries':stats['maximum'],
            'separate_exhaustive_marked_coefficient_fibres':len(DIRECT_CHECKED),
            'query_histogram':dict(sorted(stats['queries'].items())),
            'branch_counts':dict(sorted(stats['branches'].items())),
            'required_branch_coverage':sorted(required),'incorrect_currents':0,'repeated_coordinates':0,
            'witnesses_sha256':hashlib.sha256((json.dumps(witnesses,sort_keys=True,indent=2)+'\n').encode()).hexdigest(),
            'scope':'Finite original-coordinate corroboration. Universal proof and inherited lower bound establish exactness; response uses Proposition 45.8 without a new ambient reconstruction.'}
    here=Path(__file__).resolve().parent
    (here/'replay-witnesses.json').write_text(json.dumps(witnesses,sort_keys=True,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__': main()
