"""Exact finite certificates for the Petz refinements; universal claims are proved in the append."""
import json
from math import comb, factorial
import sympy as s

assert __debug__, 'Run without -O'
t, x, z = s.symbols('t x z', real=True)
a, b, nu, k, delta = s.symbols('a b nu k delta', positive=True)
alpha = (1 + nu)/(2 + nu)
J = s.ones(2)
D = s.Matrix([[1, k], [k, 1 + nu - delta]]) - alpha*J
assert s.factor(D.det() - (2*alpha*k-k*k-(1-alpha)*delta)) == 0
assert s.factor((2*alpha*k-k*k-(1-alpha)*k)-k*(3*alpha-1-k)) == 0
assert s.factor((s.Matrix([[1,k],[k,2-delta]])-s.Rational(2,3)*J).det()
                -(4*k-3*k*k-delta)/3) == 0
assert s.factor(1 + 1/(1+nu) - 1/alpha) == 0
# Recheck the exact kernel identity via the two rational decompositions.
res = [1/((a-1)*(b-1)), 1/((1-a)*(b-a)), 1/((1-b)*(a-b))]
assert s.factor(sum(res)) == 0
assert s.factor((a+b+a*b-z)/((1+z)*(a*a+z)*(b*b+z))
                - sum(c/(z+p) for c,p in zip(res,[1,a*a,b*b]))) == 0
assert s.factor(1/((1+z)*(a+z)*(b+z))
                - sum(c/(z+p) for c,p in zip(res,[1,a,b]))) == 0
# Independently reconstruct the Legendre-beta polynomial family.
# The x-law has characteristic function (t/2)/sinh(t/2).
N = 10
series = s.series((t/2)/s.sinh(t/2), t, 0, 2*N+1).removeO().expand()
mom = [s.expand(series).coeff(t,n)*s.factorial(n)/s.I**n for n in range(2*N+1)]
polys=[]
for n in range(N+1):
    shifted=s.Poly(s.legendre(n,1-2*t),t)
    f=s.expand(s.I**n*s.factorial(n)*sum(c*s.rf(s.Rational(1,2)+s.I*x,j)/s.factorial(j)
                         for (j,),c in shifted.terms()))
    assert s.degree(f,x)==n
    assert s.expand(s.conjugate(f)-f)==0
    expected=0 if n%2 else s.I**n*s.factorial(n)*s.Rational(comb(n,n//2)**2,16**(n//2))
    assert s.simplify(f.subs(x,0)-expected)==0
    polys.append(f)
checks=0
for n,f in enumerate(polys):
    for m,g in enumerate(polys):
        value=sum(c*mom[j] for (j,),c in s.Poly(s.expand(f*s.conjugate(g)),x).terms())
        expected=s.Rational(factorial(n)**2,2*n+1) if n==m else 0
        assert s.simplify(value-expected)==0, (n,m)
        checks+=1
# Full (including odd moments) rational Hankel systems, independent of author replay.
exact=[]
for r in range(1,N+2):
    hankel=s.Matrix(r,r,lambda i,j:mom[i+j])
    e=s.eye(r)[:,0]
    value=(e.T*hankel.inv()*e)[0]
    formula=sum(s.Rational((4*m+1)*comb(2*m,m)**4,256**m) for m in range((r-1)//2+1))
    assert value==formula
    exact.append({'r':r,'coefficient':str(value)})
# Canonical rare-flag optimizer: c_i proportional to (G^-1 1)_i.
g11,g12,g22=s.symbols('g11 g12 g22', real=True)
G=s.Matrix([[g11,g12],[g12,g22]])
one=s.ones(2,1); c=G.inv()*one
assert s.factor((one.T*c)[0]**2/(c.T*G*c)[0]-(one.T*G.inv()*one)[0])==0
# Legendre evaluation term and exact ratio used by the logarithmic asymptotic.
m=s.symbols('m', positive=True, integer=True)
assert s.simplify(((4*m+5)/(4*m+1))*((2*m+1)/(2*(m+1)))**4
 - ((4*m+5)*(2*m+1)**4/(16*(4*m+1)*(m+1)**4)))==0
print(json.dumps({'sympy':s.__version__,'bounded_and_ceiling_determinants':'exact pass',
 'squared_and_unsquared_residues':'exact pass','Legendre_beta_degree_max':N,
 'Legendre_full_cross_moment_checks':checks,'full_Hankel_evaluation_checks':exact,
 'rare_flag_optimizer':'exact pass',
 'universal_bounds_limits_and_logarithmic_rate':'analytic proof; not inferred from finite checks'},indent=2))
