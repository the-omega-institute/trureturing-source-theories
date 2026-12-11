#!/usr/bin/env python3
"""Independent exact audit; no author code or nonstandard packages imported.

Determinants use the permutation formula, not the author's elimination.
All numeric acceptance uses Fraction. Inputs are local immutable packet files.
Adapted from the supplied independent audit by changing paths only.
"""
from fractions import Fraction as F
from itertools import combinations, permutations
from pathlib import Path
from decimal import Decimal, localcontext
import hashlib
import json

ROOT = Path(__file__).resolve().parent
checks = 0
minor_counts = {}
matrix_counts = {}

def check(ok, message):
    global checks
    checks += 1
    if not ok:
        raise AssertionError(message)

def unique_object(pairs):
    d = {}
    for key, val in pairs:
        if key in d:
            raise ValueError('duplicate JSON key: ' + key)
        d[key] = val
    return d

def read_json(name):
    return json.loads((ROOT / ('author-verification.json' if name == 'verification.json' else name)).read_text(),
                      object_pairs_hook=unique_object,
                      parse_constant=lambda s: (_ for _ in ()).throw(ValueError(s)))

def mat(raw, n):
    check(type(raw) is list and len(raw) == n and
          all(type(row) is list and len(row) == n for row in raw), 'matrix shape')
    return [[F(v) for v in row] for row in raw]

def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]

def lin(*terms):
    n = len(terms[0][1])
    check(all(len(m) == n and all(len(row) == n for row in m)
              for _, m in terms), 'linear combination dimensions')
    return [[sum(t * m[i][j] for t, m in terms)
             for j in range(n)] for i in range(n)]

def mm(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]

def trace(m):
    return sum(m[i][i] for i in range(len(m)))

def pair(a, b):
    return sum(a[i][j]*b[j][i] for i in range(len(a)) for j in range(len(a)))

def tensor(a, b):
    return [[a[i][j]*b[k][l] for j in range(len(a)) for l in range(len(b))]
            for i in range(len(a)) for k in range(len(b))]

def block(a, b):
    n = len(a)
    return [row + [F(0)]*n for row in a] + [[F(0)]*n + row for row in b]

def determinant(m):
    n = len(m)
    value = F(0)
    for p in permutations(range(n)):
        term = F((-1)**sum(p[i] > p[j] for i in range(n) for j in range(i+1, n)))
        for i in range(n):
            term *= m[i][p[i]]
        value += term
    return value

def psd(m, name, group):
    n = len(m)
    check(all(len(row) == n for row in m) and
          all(m[i][j] == m[j][i] for i in range(n) for j in range(n)), name+' symmetric')
    matrix_counts[group] = matrix_counts.get(group, 0) + 1
    for size in range(1, n+1):
        for ix in combinations(range(n), size):
            minor_counts[group] = minor_counts.get(group, 0) + 1
            check(determinant([[m[i][j] for j in ix] for i in ix]) >= 0,
                  name+' principal minor '+str(ix))

def parity(m):
    v = (1, -1, -1, 1)
    return [[v[i]*v[j]*m[i][j] for j in range(4)] for i in range(4)]

def decimal(x):
    with localcontext() as context:
        context.prec = 40
        return str(Decimal(x.numerator) / Decimal(x.denominator))

C = read_json('certificate.json')
old_verification = read_json('verification.json')
check(set(C) == {'format','parameters','source','recovery_plus','source_count_law',
                'recovery_count_law','full','collapsed'}, 'complete certificate fields')
check(C['format'] == 'exact-rational-physical-two-copy-petz-v1', 'certificate format')
check(C['parameters'] == {'N':2, 'a':'399/401', 'c':'40/401', 'b':'9/10'}, 'fixture')
a, c, b = F(399,401), F(40,401), F(9,10)
check(a*a+c*c == 1 and 0 < a < 1 and 0 < b < 1 and 0 < c < 1, 'physical domain')
I2, I4 = eye(2), eye(4)
X = [[F(0),F(1)],[F(1),F(0)]]
Z = [[F(1),F(0)],[F(0),F(-1)]]
Pz = lin((F(1,2),I2),(b/2,X))
rho_block = lin((F(1,2),Pz))
sigma = {j:lin((F(1,4),I2),(j*a/4,Z)) for j in (1,-1)}
root_numerator = {1:[[F(20),F(0)],[F(0),F(1)]],
                  -1:[[F(1),F(0)],[F(0),F(20)]]}
Y = {}
for j in (1,-1):
    d = root_numerator[j]
    check(lin((F(1,802),mm(d,d))) == sigma[j], 'actual reference square root')
    Y[j] = lin((F(1,802),mm(mm(d,lin((2,Pz))),d)))
    check(Y[j] == lin((F(1,4),I2),(c*b/4,X),(j*a/4,Z)), 'ordinary Petz block')
check(lin((1,sigma[1]),(1,sigma[-1])) == lin((F(1,2),I2)), 'T sigma = I/2')
physical = {'rho':block(rho_block,rho_block)}
for s in (1,-1):
    physical['sigma'+str(s)] = block(sigma[s],sigma[-s])
    physical['Y'+str(s)] = block(Y[s],Y[-s])
    check(mm(mm(X,Y[-s]),X) == Y[s], 'controlled unitary produces fair independent flag')
for name, state in physical.items():
    psd(state, name, 'physical')
    check(trace(state) == 1 and determinant(state) > 0, name+' faithful and trace one')
check(mm(mm(X,Pz),X) == Pz, 'controlled unitary fixes source')
ret_return = lin((1,Y[1]),(1,Y[-1]))
check(ret_return == lin((F(1,2),I2),(c*b/2,X)), 'equal phase marginals')
H = [[F(1),F(1)],[F(1),F(-1)]]  # unnormalized Hadamard
to_x = lambda m: lin((F(1,2),mm(mm(H,m),H)))
P = to_x(Pz)
Qplus = to_x(lin((2,Y[1])))
Qminus = to_x(lin((2,Y[-1])))
check(P == [[F(19,20),F(0)],[F(0),F(1,20)]], 'source in retained X basis')
check(Qplus == [[F(437,802),F(399,802)],[F(399,802),F(365,802)]], 'recovery X basis')
check(mm(Qplus,Qminus) != mm(Qminus,Qplus), 'noncommuting phase targets')
for name,state in [('P',P),('Q+',Qplus),('Q-',Qminus)]:
    psd(state,name,'physical')
    check(trace(state)==1 and determinant(state)>0, name+' normalized faithful')
S, Q, Qm = tensor(P,P), tensor(Qplus,Qplus), tensor(Qminus,Qminus)
check(S == mat(C['source'],4) and Q == mat(C['recovery_plus'],4), 'complete tensor targets')
check(Qm == parity(Q) and parity(S)==S, 'third target and source symmetry')
for name,state in [('S',S),('Q',Q),('VQV',Qm)]:
    psd(state,name,'physical')
    check(trace(state)==1 and determinant(state)>0, name+' tensor normalization')

m, n = (1-b)/2, (1-c*b)/2
p = [(1-m)**2,2*m*(1-m),m*m]
r = [(1-n)**2,2*n*(1-n),n*n]
for key,w in [('source_count_law',p),('recovery_count_law',r)]:
    check(type(C[key]) is list and len(C[key])==3, key+' cardinality')
    check([F(v) for v in C[key]]==w and sum(w)==1 and min(w)>0, key+' law')
# All four words: count multiplicities 1,2,1; the same reverse prepares uniformly.
for label, single, w in [('source',P,p),('return',to_x(ret_return),r)]:
    product = tensor(single,single)
    for k,indices in enumerate([(0,),(1,2),(3,)]):
        check(all(product[i][i]==w[k]/len(indices) for i in indices), label+' sufficient count')
check(m==F(1,20) and 2*m==F(1,10) and p[1]+p[2]==F(39,400) and p[2]==F(1,400), 'rare support')
check(p[1]/r[1] != p[2]/r[2], 'nonzero counts have different likelihood ratios')
# A reverse from the merged binary law to these two count laws is unique.
# Its zero-record column would have a negative entry, hence is not stochastic.
merged_zero_column = [((1-r[0])*p[k]-(1-p[0])*r[k])/(p[0]-r[0]) for k in range(3)]
check(merged_zero_column[0]==1 and min(merged_zero_column)<0, 'no exact merged-to-count reverse at fixture')

results = {}
expected_fields = {'preparations','trace_positive_majorants','upper_bound','eta','D0','D1','gamma','lower_bound'}
for name, outcomes in [('full',3),('collapsed',2)]:
    packet = C[name]
    check(set(packet)==expected_fields, name+' complete packet')
    for key,size in [('preparations',outcomes),('trace_positive_majorants',2),('gamma',outcomes)]:
        check(type(packet[key]) is list and len(packet[key])==size, name+' '+key+' cardinality')
    A = [mat(raw,4) for raw in packet['preparations']]
    pp, rr = (p,r) if outcomes==3 else ([p[0],p[1]+p[2]],[r[0],r[1]+r[2]])
    for k in range(outcomes):
        psd(A[k],name+' preparation '+str(k),'primal')
        check(trace(A[k])==1 and parity(A[k])==A[k], name+' density and both signs')
    upper = []
    for j,(target,weights) in enumerate([(S,pp),(Q,rr)]):
        error = lin((1,target),*[(-weights[k],A[k]) for k in range(outcomes)])
        majorant = mat(packet['trace_positive_majorants'][j],4)
        check(trace(error)==0, name+' traceless contrast')
        psd(majorant,name+' Z'+str(j),'primal')
        psd(lin((1,majorant),(-1,error)),name+' Z-H'+str(j),'primal')
        upper.append(2*trace(majorant))
    ub = max(upper)
    check(ub==F(packet['upper_bound']),name+' primal value')
    eta = F(packet['eta'])
    check(0<=eta<=1,name+' valid dual label weights')
    d0, d1 = mat(packet['D0'],4), mat(packet['D1'],4)
    for j,(d,weight) in enumerate([(d0,eta),(d1,1-eta)]):
        psd(lin((weight,I4),(-1,d)),name+' dual upper '+str(j),'dual')
        psd(lin((weight,I4),(1,d)),name+' dual lower '+str(j),'dual')
    gam = [F(v) for v in packet['gamma']]
    for k in range(outcomes):
        cap = lin((gam[k],I4),(-pp[k],d0),(-rr[k]/2,d1),(-rr[k]/2,parity(d1)))
        psd(cap,name+' every outcome dual cap '+str(k),'dual')
    lb = pair(d0,S)+pair(d1,Q)-sum(gam)
    check(lb==F(packet['lower_bound']) and lb<=ub,name+' dual value')
    check(ub-lb<F(15,10**9),name+' width < 1.5e-8')
    results[name] = {'lower':str(lb),'upper':str(ub),'width':str(ub-lb),
                     'decimal_lower':decimal(lb),'decimal_upper':decimal(ub),
                     'individual_primal_error_bounds':[str(v) for v in upper]}
    prior = old_verification['bounds'][name]
    check(F(prior['lower_rational'])==lb and F(prior['upper_rational'])==ub and
          F(prior['interval_width'])==ub-lb, name+' existing verification agrees')

lf, uf = F(results['full']['lower']), F(results['full']['upper'])
lm, um = F(results['collapsed']['lower']), F(results['collapsed']['upper'])
check(F('1.00905324')<lf<=uf<F('1.00905326'), 'full displayed interval')
check(F('1.00919575')<lm<=um<F('1.00919578'), 'merged displayed interval including upper')
gain = lm-uf
check(gain>F('0.0001425') and lf-1>F('0.009053'), 'strict gains')
R = F(1,10**6)
check(gain-8*R>F('0.000134') and lf-4*R>1, 'robust window')
pair_square = a*a*(1+(c*b)**2)
pair_difference = lin((1,Q),(-1,Qm))
check(mm(mm(pair_difference,pair_difference),pair_difference)==lin((pair_square,pair_difference))
      and trace(mm(pair_difference,pair_difference))==2*pair_square,
      'recovered pair spectrum is +radius,-radius,0,0')
check(pair_square<1, 'recovered pair radius squared < 1')
# Source/return gap: exact one-copy residual, retained N=2 L1 law distance.
source_return_square = a*a+(1-c)**2*b*b
for j in (1,-1):
    contrast = lin((1,rho_block),(-1,Y[j]))
    check(trace(contrast)==0 and determinant(contrast)==-source_return_square/16,
          'source/return block eigenvalues give full norm')
retained_two_copy_norm = sum(abs(p[k]-r[k]) for k in range(3))
check(source_return_square==F(26476101,16080100), 'source/return full-norm square')
check(source_return_square>F(32,25)**2 and retained_two_copy_norm<F(32,25), 'strict joint/retained test gap')
bayes_gap_lower = (F(32,25)-retained_two_copy_norm)/4
check(bayes_gap_lower>0, 'positive source/return equal-prior decision gap')
check(matrix_counts['primal']==13 and matrix_counts['dual']==13 and
      minor_counts['primal']+minor_counts['dual']==390, 'all 26 critical 4x4 PSD obligations')
digest=hashlib.sha256((ROOT/'certificate.json').read_bytes()).hexdigest()
check(old_verification['certificate_sha256']==digest and old_verification['status']=='PASS', 'verification digest')
result = {'status':'PASS','arithmetic':'standard-library Fraction; permutation determinants; no author code imported',
          'checks':checks,'matrix_counts':matrix_counts,'principal_minor_counts':minor_counts,
          'bounds':results,'strict_count_gain_lower':str(gain),'robust_count_gain_lower':str(gain-8*R),
          'ternary_minus_every_binary_lower':str(lf-1),
          'robust_ternary_minus_every_binary_lower':str(lf-1-4*R),
          'recovered_pair_radius_squared':str(a*a*(1+(c*b)**2)),
          'source_return_one_copy_norm_squared':str(source_return_square),
          'source_return_retained_two_copy_full_norm':str(retained_two_copy_norm),
          'source_return_two_copy_equal_prior_risk_gap_strict_lower':str(bayes_gap_lower),
          'impossible_coarsening_reverse_zero_column':[str(v) for v in merged_zero_column],
          'certificate_sha256':digest,
          'note':'CPTP coverage, arbitrary N reductions and Lipschitz transfer are proved in audit.txt, not inferred from numeric checks.'}
(ROOT/'verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
