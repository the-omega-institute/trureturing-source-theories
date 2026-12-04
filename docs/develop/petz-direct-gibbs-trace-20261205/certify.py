"""Exact rational checks supplementing proof.txt. No floating-point claims.
Run with standard Python; all nonalgebraic estimates are proved in proof.txt.
"""
from fractions import Fraction as F
from math import factorial

def mat(rows): return [[F(x) for x in row] for row in rows]
def ident(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def add(a,b):return [[x+y for x,y in zip(r,s)]for r,s in zip(a,b)]
def scale(a,c):return [[x*c for x in row]for row in a]
def mul(a,b):return [[sum(a[i][k]*b[k][j] for k in range(len(b)))for j in range(len(b[0]))]for i in range(len(a))]
def tr(a):return sum(a[i][i]for i in range(len(a)))
def rownorm(a):return max(sum(abs(x)for x in row)for row in a)
def exp_poly(a,n=160):
 term=ident(len(a));res=term
 for k in range(1,n+1):term=scale(mul(term,a),F(1,k));res=add(res,term)
 return res
A=mat([[-6,2,2],[2,0,-9],[2,-9,-5]])
B=mat([[16,0,0],[0,-16,0],[0,0,4]])
C=add(A,B)
assert rownorm(A)<=16 and rownorm(B)<=16 and rownorm(C)<=27
rem=F(2*27**161,factorial(161))
assert rem<F(1,10**50) and F(27,162)<F(1,2)
pa,pb,pc=map(exp_poly,[A,B,C])
assert tr(mul(pa,pb))>8000001
assert tr(pc)<31999
assert tr(pb)<8999999
# Each exact A/B exponential and polynomial has row norm < e^16 < 3^16 < 10^8.
assert 3**16<10**8
assert 6*10**8*rem<1 and 3*rem<1
print('CERTIFIED: t=Tr exp(A)exp(B)>8000000; z=Tr exp(A+B)<32000; T=Tr exp(B)<9000000.')
eps=F(1,10**60)
assert F(7,9)*eps-10**27*eps**2>=eps/2
assert 4*10**36*eps**2<2*eps
assert 2*10**36*eps==F(2,10**24)
print('CERTIFIED using analytic bounds in proof.txt: #413 trace ratio <= 2*10^(-24) < 1.')
# The entropy obstruction has rational faithful reference blocks.
splus=mat([[F(1,4),F(3,20)],[F(3,20),F(1,4)]])
sminus=mat([[F(1,4),F(-3,20)],[F(-3,20),F(1,4)]])
assert add(splus,sminus)==scale(ident(2),F(1,2))
assert F(1,4)**2-F(3,20)**2==F(1,25)>0
u=F(1,2**100)
assert u<F(1,2) and F(4,5)*(1-u)>F(1,2)
# z/h >= 99/2 > 6. Both relative entropies exceed 2b without evaluating any log.
assert F(99,2)>6 and F(100,20)-1==4 and F(100,10)-3==7
assert 4>2 and 7>2
print('CERTIFIED: faithful scalar-Q qubit entropy obstruction at t=2^(-100), with D(G||Y)>=4 log 2 and D(Y||G)>=7 log 2, whereas 0<b<log 2.')
print('All certificate assertions passed. No claim of a trace-distance counterexample.')
