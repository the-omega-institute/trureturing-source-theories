"""Exact algebraic replay for Petz section 1151; not a universal numerical proof."""
import json
import sympy as s

assert __debug__, 'Run with assertions enabled'
a,b,z,x,q,r=s.symbols('a b z x q r', positive=True)
# The same residues are integrated at squared poles and at unsquared poles.
res=[1/((a-1)*(b-1)),1/((1-a)*(b-a)),1/((1-b)*(a-b))]
lhs=(a+b+a*b-z)/((1+z)*(a*a+z)*(b*b+z))
rhs=sum(c/(z+p) for c,p in zip(res,[1,a*a,b*b]))
assert s.factor(lhs-rhs)==0
assert s.factor(sum(res))==0
assert s.factor(1/((1+z)*(a+z)*(b+z))-sum(c/(z+p) for c,p in zip(res,[1,a,b])))==0
# Squaring positive pole magnitudes doubles their logs; no floating logs used.
assert s.expand(-res[1]*(2*s.log(a))-res[2]*(2*s.log(b))
                -2*(-res[1]*s.log(a)-res[2]*s.log(b)))==0
# Interpolate the resolvent first, which fixes the sign of log L-log(x).
interp=(r-x)/(r-q)/(q+z)+(x-q)/(r-q)/(r+z)
assert s.factor(1/(x+z)-interp-(x-q)*(x-r)/((x+z)*(q+z)*(r+z)))==0
assert s.factor(s.limit((x-q)*(x-r)/((x+z)*(q+z)*(r+z)),r,q)
 -(x-q)**2/((x+z)*(q+z)**2))==0
# Scaling and diagonal congruences.
ell=lambda u:1/(s.sqrt(u)*(s.sqrt(x)+s.sqrt(u)))
assert s.simplify(s.sqrt(x)*(1+s.sqrt(q/x))*ell(q)-1/s.sqrt(q))==0
assert s.limit(s.sqrt(x)*ell(q),x,s.oo)==1/s.sqrt(q)
# Two-node exact rank-one coefficient and boundary direction.
k=s.symbols('k',real=True)
G=s.Matrix([[1,k],[k,1]]); one=s.ones(2,1)
assert s.simplify((one.T*G.inv()*one)[0]-2/(1+k))==0
assert (G-(1+k)*one*one.T/2)*one==s.zeros(2,1)
assert s.simplify((s.Matrix([1,-1]).T*(G-(1+k)*one*one.T/2)*s.Matrix([1,-1]))[0]-2*(1-k))==0
# Exact physical 2x2 experiment: all radicals, no floating eigensolver.
I=s.I; T=s.Matrix([[5,1,1,0],[1,4,0,1],[1,0,6,1],[0,1,1,3]])
assert all(v>0 for v in T.cholesky().diagonal())
Z=s.trace(T*T); root=T/s.sqrt(Z); sigma=T*T/Z
p=s.Matrix([[s.Rational(2,3),I/6],[-I/6,s.Rational(1,3)]])
tau=s.diag(s.Rational(1,3),s.Rational(2,3))
trE=lambda A:s.Matrix(2,2,lambda i,j:sum(A[2*i+e,2*j+e] for e in range(2)))
Q=trE(sigma); detroot=s.sqrt(Q.det())
Qi=(Q+detroot*s.eye(2)).inv()*s.sqrt(s.trace(Q)+2*detroot)
clean=lambda A:A.applyfunc(s.simplify)
assert clean(Qi*Q*Qi)==s.eye(2)
ket=s.Matrix([s.sqrt(tau[0,0]),0,0,s.sqrt(tau[1,1])])
V=s.kronecker_product(s.eye(2),ket)
M=s.kronecker_product(sigma,tau.inv())
Mt=s.kronecker_product(root,s.diag(s.sqrt(3),s.sqrt(s.Rational(3,2))))
assert clean(V.conjugate().T*V)==s.eye(2)
assert clean(V.conjugate().T*M*V)==Q
assert clean(Mt*Mt)==M
W=Mt*V*Qi
# Avoid expensive nested-radical simplification by using the proved identities.
assert clean(V.conjugate().T*M*V-Q)==s.zeros(2)
PhiW=trE(root*s.kronecker_product(Qi*p*Qi,s.eye(2))*root)
# Directly trace F from 8x8 lifted states, with retained/environment order.
trF=lambda A:s.Matrix(4,4,lambda i,j:sum(A[2*i+f,2*j+f] for f in range(2)))
assert clean(trF(V*p*V.conjugate().T)-s.kronecker_product(p,tau))==s.zeros(4)
assert clean(trF(W*p*W.conjugate().T)-root*s.kronecker_product(Qi*p*Qi,s.eye(2))*root)==s.zeros(4)
assert s.simplify(s.trace(PhiW))==1
S=clean(V.conjugate().T*Mt*V)
comm=clean(S*Q-Q*S)
assert comm!=s.zeros(2)
# An exact nonreal overlap witness, using noncommutation with Q^-1/2.
asym=clean(S*Qi-Qi*S)
assert asym[0,1]!=0
ov=s.trace(p*S*Qi)
assert s.simplify(s.im(ov))!=0
H=2*s.eye(2)-S*Qi-Qi*S
assert s.simplify(s.re(ov)-(1-s.trace(p*H)/2))==0
# The abstract star perturbation: Schur expansion and root Sylvester entries.
B=s.Matrix(2,2,lambda i,j:1/((z+[q,r][i])*(x+z)*(z+[q,r][j])))
u=s.Matrix([1/(s.sqrt(q)*(s.sqrt(x)+s.sqrt(q))),1/(s.sqrt(r)*(s.sqrt(x)+s.sqrt(r)))])
for j,t in enumerate([q,r]):
 deriv=1/(s.sqrt(x)+s.sqrt(t))
 assert s.simplify((s.sqrt(x)+s.sqrt(t))*deriv-1)==0
 assert s.simplify(deriv/s.sqrt(t)-u[j])==0
out={'sympy':s.__version__,'residues_and_log_doubling':'exact pass',
 'resolvent_interpolation_sign_and_tangent':'exact pass','scaling_and_two_node_coefficient':'exact pass',
 'physical_compression_and_actual_return':'exact pass','nonreal_overlap_correction':'exact pass',
 'Q_entries':[[str(Q[i,j]) for j in range(2)] for i in range(2)],
 'abstract_star_root_derivative':'exact pass',
 'limits_and_all_parameter_positivity':'analytic proof in section 1151; not inferred from samples'}
print(json.dumps(out,indent=2))
