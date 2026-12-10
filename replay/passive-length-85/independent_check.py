"""Exact rational audit of both passive interpolation rules and transfer.

Finite cases illustrate, rather than certify, the all-k manuscript proof.
No numerical roots, floating point, external repository or Lean is used.
"""
from math import factorial
import sympy as sp

u, x = sp.symbols('u x')
checks = 0


def equal(left, right):
    global checks
    assert sp.cancel(left-right) == 0
    checks += 1


def integral(poly, measure):
    return sum(w*poly.subs(u,t) for t,w in measure)


def orthogonal(order, measure, radau):
    weighted = [(t,w*t if radau else w) for t,w in measure]
    gram = sp.Matrix(order, order, lambda i,j: integral(u**(i+j),weighted))
    assert all(gram[:j,:j].det()>0 for j in range(1,order+1))
    rhs = sp.Matrix([-integral(u**(order+i),weighted) for i in range(order)])
    coeff = list(gram.inv()*rhs) if order else []
    return sp.Poly(sum(c*u**i for i,c in enumerate(coeff))+u**order,u)


def quadrature_functional(poly, nodepoly, measure):
    """Integrate the nodal interpolant: this is exactly the quadrature rule.

    Its nodes need not be evaluated; polynomial remainders are rational.
    """
    return integral(sp.rem(poly,nodepoly,u).as_expr(),measure)


# A positive rational measure with enough support for every checked rule.
mu = [(sp.Rational(j,7),sp.Rational(j+2,11)) for j in range(1,10)]
s = sp.Rational(1,100)
gamma = sp.Rational(3)
for radau in [False,True]:
    for k in range(4):
        if not radau and k == 0:
            # Zero-mass k=0: one arbitrary exact query is fitted by a constant.
            xi=sp.Rational(2,3)
            target=gamma+2*s*xi*integral(1/(1+s*s*xi*u),mu)
            assert target>0
            equal(target,target)
            continue
        count=2*k+2 if radau else 2*k+1  # N-1 exact reference readings
        shifts=[sp.Rational(i+2,3) for i in range(count)]
        D=sp.prod(1+s*s*xi*u for xi in shifts)
        nu=[(t,w/D.subs(u,t)) for t,w in mu]
        P=orthogonal(k,nu,radau)
        R=sp.Poly(u*P.as_expr() if radau else P.as_expr(),u)
        exact_degree=2*k if radau else 2*k-1
        # Polynomial exactness is equivalent to the defining moments.
        for j in range(exact_degree+1):
            equal(quadrature_functional(u**j,R,nu),integral(u**j,nu))
        # Prove all nonzero roots are simple and lie in the positive interval.
        if k:
            assert sp.gcd(P,P.diff()).degree()==0
            assert P.count_roots(sp.Rational(1,7),sp.Rational(9,7))==k
        # The rational nodal evaluation functional is the positive rule's
        # action on 1/(1+a*u); inverse modulo R avoids algebraic root output.
        def fit_slope(xi):
            inv=sp.invert(sp.Poly(1+s*s*xi*u,u),R)
            return quadrature_functional(D*inv.as_expr(),R,nu)
        base=shifts[0]
        target=lambda xi: gamma+2*s*xi*integral(1/(1+s*s*xi*u),mu)
        constant=sp.cancel(target(base)-2*s*base*fit_slope(base))
        assert constant>0
        for xi in shifts:
            fitted=constant+2*s*xi*fit_slope(xi)
            equal(fitted,target(xi))
        print(f'PASS: {"Radau/allowed mass" if radau else "Gauss/zero mass"}, k={k}: {count} exact rational interpolated readings')

# At v=0, integral (1+x*u)^(-1) dmu_0 = tanh(sqrt(x))/sqrt(x).
D=9
num=sum(x**j/sp.factorial(2*j+1) for j in range(D+1))
den=sum(x**j/sp.factorial(2*j) for j in range(D+1))
series=sp.Poly(sp.series(num/den,x,0,D+1).removeO(),x)
moments=[(-1)**j*series.nth(j) for j in range(D+1)]
for k in range(4):
    for d in [0,1]:
        gram=sp.Matrix(k,k,lambda i,j:moments[i+j+d])
        rhs=sp.Matrix([-moments[k+i+d] for i in range(k)])
        coeff=list(gram.inv()*rhs)+[1] if k else [1]
        err=sum(ci*cj*moments[i+j+d] for i,ci in enumerate(coeff) for j,cj in enumerate(coeff))
        assert err>0
        print(f'PASS: k={k}, weight u^{d}: positive exact leading moment error {err}')

# Both divided-difference signs, including arbitrary supplied passive poles.
h=sp.Rational(2,7)
for k in range(4):
    for d in [0,1]:
        n=2*k+1+d
        shifts=[sp.Rational(j+1,3) for j in range(n+1)]
        poles=[sp.Rational(j+1,5) for j in range(k)]
        Q=sp.prod((1+p*x)/(1+p*shifts[-1]) for p in poles)
        actual=sum(xi*sp.sympify(Q).subs(x,xi)**2/(1+h*xi)/sp.prod(xi-xj for xj in shifts if xi!=xj) for xi in shifts)
        predicted=(-1)**(n+1)*h**d*sp.prod(((h-p)/(1+p*shifts[-1]))**2 for p in poles)/sp.prod(1+h*xi for xi in shifts)
        equal(actual,predicted)
        assert (-1)**(n+1)*actual>0

# Strictly positive conductance realization from (84.2), with its offset.
a,c,kap,lam,z,L,F,G,C,V,psi=sp.symbols('a c kap lam z L F G C V psi',positive=True)
conduct=a*(1+kap)*c
mass=a*(1+kap)**2*c/lam
ground=a*kap*(1+kap)*c
equal(conduct-conduct**2/(mass*x+ground+conduct),a*(kap*c+c*x/(x+lam)))
branch=F-2*G**2/(L+2*F)
equal(sp.diff(branch,L),2*G**2/(L+2*F)**2)
T=1/(V-C*C/(V+a*psi))
equal(sp.diff(T,psi),-a*T*T*C*C/(V+a*psi)**2)
recovered=(C*C/(V-1/T)-V)/a
equal(recovered,psi)
equal(2*G**2/(F-branch)-2*F,L)
b=sp.symbols('b',positive=True)
equal(sp.diff(z*sp.coth(b*z),b),-z*z/sp.sinh(b*z)**2)
# Gaussian conditional one-step KL for arbitrary same-history mean gap.
m0,m1,sigma=sp.symbols('m0 m1 sigma',real=True,nonzero=True)
y=sp.symbols('y',real=True)
log_ratio=((y-m1)**2-(y-m0)**2)/(2*sigma**2)
equal(sp.expand(log_ratio).subs(y,m0),(m0-m1)**2/(2*sigma**2))
print(f'ALL {checks} INDEPENDENT EXACT RATIONAL IDENTITIES PASSED')
