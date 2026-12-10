"""Independent exact audit of the root controlled-Petz scalar closure.

The analytic sign and all-degree induction arguments are in scalar-audit.txt.
SymPy is used only as reproducible exact algebra, not as a proof assistant.
"""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json
import subprocess
import sys

import sympy as s

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "controlled"
u, h, v, z, w = s.symbols("u h v z w", nonzero=True)
A, B = s.symbols("A B")
C, S = A + u*B, u*A
ch, sh = (z + 1/z)/2, (z - 1/z)/2
ch2, sh2 = (z*z + z**-2)/2, (z*z - z**-2)/2
T, J = A*ch+B*sh, C*ch+s.Rational(2, 3)*S*sh
Ks, Kc = (2*A*S/3+B*C)/2, (A*C+2*B*S/3)/2
E1 = h*sh2-ch2+1
E2 = ch-1-(ch2-1)/4
O1 = h*ch2-s.Rational(3, 2)*sh2+2*h
O2 = sh-sh2/8-3*h/4
D = (u+h)*T*J-(S*ch+C*sh)*(T+J-2*A)-(u+h)*A*A
assert s.cancel(D-Ks*E1-2*A*S*E2-Kc*O1-2*A*C*O2) == 0
assert s.cancel(E2+(ch-1)**2/2) == 0

f = s.sinh(u)/u
k = s.diff(f, u)/u
assert s.simplify(f-s.diff(f, u, 2)-2*k) == 0
assert s.simplify(f+u*s.diff(f, u)-s.cosh(u)) == 0
assert s.simplify(s.sinh(u)-3*u*k-u*u*s.diff(k, u)) == 0
b = s.diff(f, u)
assert s.simplify(k*u*b-b*b) == 0
assert s.simplify(k*(2*s.sinh(u)/3-b)+u*b*s.diff(k,u)/3-b*s.diff(f,u,2)) == 0

ee1 = v*s.sinh(2*v)-s.cosh(2*v)+1
oo1 = v*s.cosh(2*v)-s.Rational(3, 2)*s.sinh(2*v)+2*v
assert s.expand(s.diff(ee1-oo1,v,2).rewrite(s.exp)
                - (s.exp(2*v)-(1+4*v)*s.exp(-2*v))) == 0

# The polynomial lower bound after multiplying by u^2 sinh(u)^2.
P = s.Rational(1,3)+4*u*u/15+u**4/25
diff = ((s.cosh(4*u)-1)/8-2*u*u*s.cosh(2*u)/3-u*u/3
        -2*u**4*(s.cosh(2*u)-1)/15-u**6*(s.cosh(2*u)-1)/50)
assert s.simplify(s.expand_trig(diff
    -(s.cosh(u)**2*(s.sinh(u)**2-u*u)-P*u*u*s.sinh(u)**2))) == 0
assert s.series(diff,u,0,8).removeO() == 0
coefficients = {}
for m in (8, 10, 12):
    ff=lambda j:s.prod(range(m-j+1,m+1))
    coeff = 2**(m+3)-s.Rational(32,3)*ff(2)-s.Rational(8,15)*ff(4)-s.Rational(1,50)*ff(6)
    assert coeff == {8:s.Rational(2272,15),10:s.Rational(1520),12:s.Rational(58592,5)}[m]
    assert s.expand(diff).series(u,0,m+1).removeO().coeff(u,m)*s.factorial(m)/2**(m-6) == coeff
    coefficients[str(m)] = str(coeff)

# Inductive ratio <=13/4 for m>=12: substitute m=12+w, expand numerator.
m=s.symbols("m",integer=True,positive=True)
ratio_gap=s.expand(13*(m-4)*(m-5)-4*(m+2)*(m+1))
assert s.Poly(ratio_gap.subs(m,12+w),w).all_coeffs() == [9,87,0]
assert s.Rational(13,4)<4

poly=s.Poly(s.expand(P*(1-4*u/15)-s.Rational(1,12)-4*u/15),u)
bernstein=[s.simplify(sum(poly.nth(j)*s.Rational(5,2)**j*s.binomial(i,j)/s.binomial(5,j)
                for j in range(i+1))) for i in range(6)]
assert bernstein == [s.Rational(1,4),s.Rational(13,180),s.Rational(11,180),s.Rational(19,180),s.Rational(293,720),s.Rational(7,16)]
assert P.subs(u,s.Rational(5,2)) == s.Rational(57,16)
assert P.subs(u,s.Rational(5,2))/3-s.Rational(3,4)==s.Rational(7,16)

# Exact operator translation in exponential coordinates p=e^u/(2 cosh u).
# z=e^u and w=e^h; f(u),f'(u) represented symbolically as A,B.
cu, su=(z+1/z)/2,(z-1/z)/2
chh,shh=(w+1/w)/2,(w-1/w)/2
p,r=z/(2*cu),1/(2*z*cu)
e_t=z*w
tangent=((A+B)*w+(A-B)/w)/2
assert s.cancel(tangent-(A*chh+B*shh))==0
j_entry=(s.Rational(1,3)+1/(12*p))*e_t+(s.Rational(1,3)+1/(12*r))/e_t
assert s.cancel(j_entry-(cu*chh+2*su*shh/3))==0
assert s.cancel((s.Rational(1,3)+1/(12*p))*p+(s.Rational(1,3)+1/(12*r))*r-s.Rational(1,2))==0

sources = {name: sha256((SOURCE/name).read_bytes()).hexdigest() for name in
           ("hyperbolic-proof.txt", "hyperbolic-oracle-proof.txt", "hyperbolic_exact.py", "hyperbolic_exact_output.txt")}
author = subprocess.run([sys.executable,str(SOURCE/"hyperbolic_exact.py")],capture_output=True,text=True,check=True)
result = {
 "status":"exact-algebra-passed; analytic proof audited separately",
 "source_sha256":sources,
 "root_decomposition_residual":"0",
 "contact_h0_to_h3":"0",
 "polynomial_scaled_coefficients":coefficients,
 "ratio_induction_gap_at_m_12_plus_w":str(s.expand(ratio_gap.subs(m,12+w))),
 "bernstein":[str(x) for x in bernstein],
 "operator_tangent_and_J_residuals":"0",
 "author_replay_stdout":author.stdout,
 "author_replay_stderr":author.stderr,
 "analytic_audit":"scalar-audit.txt"
}
(HERE/"scalar-audit.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
