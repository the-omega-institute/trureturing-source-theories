from pathlib import Path
import json
import sympy as s

x,y,z,t=s.symbols('x y z t', real=True)
a=s.Function('a')(x,y,z)
b=s.Function('b')(x,y,z)
u=s.Function('u')(x,y,z)
coords=(x,y,z)
lap=lambda f: sum(s.diff(f,c,2) for c in coords)
div=lambda vec: sum(s.diff(v,c) for v,c in zip(vec,coords))
q=lap(a)/a
liouville=s.simplify(-div([a*a*s.diff(u/a,c) for c in coords])-a*(-lap(u)+q*u))
q_curve=lap(a+t*b)/(a+t*b)
r=s.simplify(s.diff(q_curve,t).subs(t,0)-(lap(b)-q*b)/a)
A,B,An,Bn=s.symbols('A B An Bn')
normal_flux=s.expand((A+t*B)*(An+t*Bn))
normal_derivative=s.diff(normal_flux,t).subs(t,0)
R,S,T=s.symbols('R S T', real=True, nonzero=True)
phase1=s.Matrix([R+S*S/(4*R),s.I*(R-S*S/(4*R)),s.I*S])
phase2=s.Matrix([-R-T*T/(4*R),s.I*(-R+T*T/(4*R)),s.I*T])
null1=s.simplify((phase1.T*phase1)[0])
null2=s.simplify((phase2.T*phase2)[0])
expected=s.Matrix([(S*S-T*T)/(4*R),-s.I*(S*S-T*T)/(4*R),s.I*(S+T)])
phase_sum=all(s.simplify(e)==0 for e in phase1+phase2-expected)
checks={
    'liouville_conjugation_residual_zero':liouville==0,
    'potential_derivative_residual_zero':r==0,
    'flux_product_derivative':str(normal_derivative),
    'flux_product_derivative_matches':s.expand(normal_derivative-(B*An+A*Bn))==0,
    'first_phase_exactly_null':null1==0,
    'second_phase_exactly_null':null2==0,
    'phase_sum_matches':phase_sum,
    'scope':'Exact algebra checks only; the analytic PDE, compactness, rank, incidence and probability proofs are in audit.txt.'
}
assert all(v for k,v in checks.items() if isinstance(v,bool))
Path(__file__).with_name('verification.json').write_text(json.dumps(checks,indent=2)+'\n')
print(json.dumps(checks,indent=2))
