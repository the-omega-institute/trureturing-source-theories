"""Finite author algebra checks; manuscript supplies the general proofs."""
import hashlib,json,math,random
from fractions import Fraction
from pathlib import Path
random.seed(20261205)
rows=[]
for nd,nn in [(2,3),(4,5),(7,6)]:
    f=[1/math.sqrt(nd)]*nd; g=[1/math.sqrt(nn)]*nn
    W=[[random.uniform(-2,2) for _ in g] for _ in f]
    v=[sum(W[i][j]*f[i] for i in range(nd)) for j in range(nn)]
    w=[sum(W[i][j]*g[j] for j in range(nn)) for i in range(nd)]
    w0=sum(a*b for a,b in zip(w,f)); u=[a-w0*b for a,b in zip(w,f)]
    P=[[f[i]*v[j]+u[i]*g[j] for j in range(nn)] for i in range(nd)]
    aa=[random.uniform(-1,1) for _ in f]; bb=[random.uniform(-1,1) for _ in g]
    B=[[f[i]*bb[j]+aa[i]*g[j] for j in range(nn)] for i in range(nd)]
    err=abs(sum((W[i][j]-P[i][j])*B[i][j] for i in range(nd) for j in range(nn)))
    norms=sum(x*x for x in v)+sum(x*x for x in u)
    assert err<1e-12 and abs(norms-sum(x*x for row in P for x in row))<1e-12
    assert norms<=sum(x*x for row in W for x in row)+1e-12
    rows.append({'dimensions':[nd,nn],'pairing_error':err,'orthogonal_two_product_norm':True})
for s in range(1,31):
    assert Fraction(1,2*s+2)-Fraction(1,2*s+3)==Fraction(1,(2*s+2)*(2*s+3))
for alpha in [.001,.03,.5,3]:
    for lam in [0,alpha/100,alpha,alpha*50]:
        assert math.sqrt(lam)/(lam+alpha)<=1/(2*math.sqrt(alpha))+1e-12
p=Path(__file__)
report={'role':'publication author; not independent review','two_product_checks':rows,'radial_linear_integral_exact_cases':30,'spectral_inverse_weight_bound':True,'endpoint_condition':'d-2r=0; uniform epsilon_j -> 0 is essential','script_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'limitations':'Finite checks do not prove analytic trace estimates or inverse-log upper stability.'}
Path('author-check.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
