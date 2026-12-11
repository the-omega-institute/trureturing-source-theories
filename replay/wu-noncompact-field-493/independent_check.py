#!/usr/bin/env python3
"""Independent exact audit; imports no author code. Python 3 + SymPy, assertions on.

Finite examples verify the literal matrix normalization. The continuum argument
is in independent-audit.txt and the native section 493, not a sample-grid claim.
"""
import hashlib
import json
from pathlib import Path
import sympy as sp

checks = []
Q = sp.Rational
I = sp.eye(4)
zero = sp.zeros(4)


def equal(label, left, right=0):
    value = left-right
    entries = list(value) if isinstance(value, sp.MatrixBase) else [value]
    assert all(sp.simplify(t) == 0 for t in entries), label
    checks.append(label)


def positive(label, value):
    assert value > 0, (label, value)
    checks.append(label)


warm = sp.zeros(4)
cold = sp.zeros(4)
warm[1, 0] = warm[3, 2] = 1
cold[2, 0], cold[3, 1] = -1, 1
wick = sp.diag(-1, 1, 1, 1)


def generator(X, odds):
    out = sp.zeros(4)
    for J, H in zip((warm, cold), odds):
        def K(V):
            A = V.H*V
            return (A*X+X*A)/2-V.H*X*V
        out += (2*K(J)+2*H*K(J.H))/(1+H)
    return out


# Independent comparison with the actual v1 signed-Wick definition, (3.20):
# gamma_j is a nonzero multiple of the raising operator; its centered degree-2
# word is a nonzero multiple of J_j J_j* - a_j I. Test the entire 16-word basis
# at SYMBOLIC physical odds; this also checks all spectator signs and rates.
M, N = sp.symbols('M N', positive=True)
words = [[I, warm.H, warm, warm*warm.H-I/(1+M)],
         [I, cold.H, cold, cold*cold.H-I/(1+N)]]
degree = [0, 1, 1, 2]
for i in range(4):
    for j in range(4):
        word = words[0][i]*words[1][j]
        equal('original signed Wick degree %d,%d' % (i, j),
              wick*generator(wick*word*wick, (M, N))*wick,
              (degree[i]+degree[j])*word)
equal('positive generator is unital', generator(I, (M, N)), zero)
for name, J in [('warm', warm), ('cold', cold)]:
    equal(name+' CAR', J.H*J+J*J.H, I)
    equal(name+' nilpotent', J*J, zero)
equal('mixed signed CAR', warm*cold+cold*warm, zero)
equal('mixed signed adjoint CAR', warm.H*cold+cold*warm.H, zero)

# Thermal centering: use independent symbols u, P=u^(q-1), r, t=r^(q-1).
u, P, r, t = sp.symbols('u P r t', positive=True)
gamma = 1/(1+u*P)
f = (u-1)*(P-1)/(u*P-1)
a = (gamma*(u*P-1+P+u)-f)/2
b = (gamma*(1-u*P+P+u)+f)/2
equal('thermal leading coefficient', a, gamma*u*P*(u+P-2)/(u*P-1))
equal('thermal constant coefficient', b, gamma*(2*u*P-u-P)/(u*P-1))
equal('root 1', a-gamma*P-gamma*u+b)
equal('root 1/u', a/(u*P)-2*gamma+b)
equal('thermal coefficient monotonicity', sp.diff(f, P),
      (u-1)**2/(u*P-1)**2)
k, g = sp.symbols('k g', positive=True)
h = g*(r+t-2)-k*(r*t-1)
nu = k+(2*g-k)*r*t-g*(r+t)
equal('noncompact exact cold matching', nu-r*h,
      (r-1)*(g*(t-r)+k*(r*t-1)))
equal('adaptive Young coefficient', 9*(1+1/(r-1)), 9*r/(r-1))
positive('strict universal warm reserve', Q(1, 6)-Q(5, 64)-Q(45, 65536)-Q(1, 16))
equal('exact universal reserve coefficient', Q(1, 6)-Q(5, 64)-Q(45, 65536),
      Q(17273, 196608))
positive('second universal reserve', Q(1, 6)-Q(5, 64)-Q(1, 16))
positive('warm off-diagonal sign margin', Q(1, 10)-Q(2, 256))

# Independent complex Householder frame, different from the author witness.
v = sp.Matrix([1, 2*sp.I, 2-sp.I, 1+sp.I])
complex_frame = I-2*v*v.H/(v.H*v)[0]
equal('independent complex frame unitary', complex_frame.H*complex_frame, I)
permutation = sp.zeros(4)
for i, j in enumerate([2, 0, 3, 1]):
    permutation[j, i] = 1
frames = [I, permutation, complex_frame]
cases = []
for q, rr, ratio in [(Q(2), Q(2), 9),
                     (Q(3), Q(3, 2), 20),
                     (Q(5, 2), Q(36, 25), 24)]:
    R = rr**ratio
    odds = (rr**q, R**q)
    roots = sp.Matrix([rr, 1, rr/R, 1/R])
    masses = roots.applyfunc(lambda x: x**q)
    T = sum(masses)
    D = sp.diag(*masses)/T
    assert R >= 256*q/(rr-1) and 1 < odds[0] <= 4
    equal('reference density trace', sp.trace(D), 1)
    # Positive-generator Heisenberg invariance is Tr(D L(Eij))=0.
    for i in range(4):
        for j in range(4):
            e = sp.zeros(4); e[i, j] = 1
            equal('actual Gibbs stationary', sp.trace(D*generator(e, odds)))
    fc = (R-1)*(R**(q-1)-1)/(R**q-1)
    fw = fc/ratio
    matrices = []
    for u, H, charge in [(rr, odds[0], fw), (R, odds[1], fc)]:
        G = sp.Matrix(4, 4, lambda i, j:
            ((u*roots[i]-roots[j]) *
             ((u*roots[i])**(q-1)-roots[j]**(q-1)))/(1+H)-charge*masses[i])
        centers = [G[i, i]/2 for i in range(4)]
        centered = sp.Matrix(4, 4, lambda i, j: G[i, j]-centers[i]-centers[j])
        matrices.append((G, centered, centers))
    Gw, Rw, yw = matrices[0]
    Gc, Rc, yc = matrices[1]
    A, p, h, nu = -Rw[1, 0], -Rc[1, 0], -Rc[2, 1], Rc[3, 0]
    kap = 9*rr/(rr-1)
    d4, d5 = A-p-kap*h, (A-p)/odds[1]
    positive('first reserve in each exact case', d4-(rr-1)**2/16)
    positive('second reserve in each exact case', d5-(rr-1)**2/(16*odds[1]))
    positive('matched cold cost in each exact case', nu-rr*h)
    for i in range(4):
        for j in range(4):
            expected_w = 0 if i == j else -1 if (i, j) in [(1, 0), (3, 2)] else 1
            expected_c = 0 if i == j or (i, j) in [(2, 0), (3, 1)] else -1 if (i, j) in [(1, 0), (2, 1), (3, 2)] else 1
            assert sp.sign(Rw[i, j]) == expected_w
            assert sp.sign(Rc[i, j]) == expected_c
    checks.append('all 32 centered-cost signs in exact case')
    for frame_id, U in enumerate(frames):
        rho = U*sp.diag(*masses)*U.H/T
        log_mass_units = sp.diag(1, 0, 1-ratio, -ratio)
        # The omitted -log T cancels between the two actual matrix logarithms.
        entropy_units = sp.trace(rho*(U*log_mass_units*U.H-log_mass_units))
        dw = sp.trace((rho-D)*warm*warm.H)
        dc = sp.trace((rho-D)*cold*cold.H)
        equal('true matrix-log entropy on orbit', entropy_units, dw+ratio*dc)
        W = (U.H*warm*U).applyfunc(lambda x: sp.expand_complex(x*sp.conjugate(x)))
        C = (U.H*cold*U).applyfunc(lambda x: sp.expand_complex(x*sp.conjugate(x)))
        K = fw*(1+1/odds[1])+fc*(odds[0]+1)/odds[1]
        phi = K+sum(Gw[i, j]*W[i, j]+Gc[i, j]*C[i, j]
                    for i in range(4) for j in range(4))
        equal('Gibbs evaluation of centered constant', K+sum(yw)+sum(yc),
              A*(1+1/odds[1]))
        SW, SC = Rw.copy(), Rc.copy()
        SW[1, 0] = SW[3, 2] = SC[1, 0] = SC[2, 1] = SC[3, 2] = 0
        SC[3, 0] = nu-rr*h
        dual = sum(SW[i, j]*W[i, j]+SC[i, j]*C[i, j]
                   for i in range(4) for j in range(4))
        dual += p*(1-W[1, 0]-C[1, 0])+p/odds[1]*(1-W[3, 2]-C[3, 2])
        dual += h*(kap*(1-W[1, 0])-C[2, 1]+rr*C[3, 0])
        dual += d4*(1-W[1, 0])+d5*(1-W[3, 2])
        equal('entire exact physical dual', phi, dual)
        energies = []
        for actual_s in [q, q/(q-1)]:
            # Keep D and rho fixed; change only the actual exponent.
            xr = masses.applyfunc(lambda x: x**(1/actual_s))
            yr = masses.applyfunc(lambda x: x**(1-1/actual_s))
            G0 = sp.diag(*[sp.sqrt(x) for x in xr])
            Y = U*sp.diag(*xr)*U.H
            Ydual = U*sp.diag(*yr)*U.H
            X = G0.inv()*Y*G0.inv()
            # ss'/4 divided by g=ss'/2 gives exactly 1/2.
            energy = sp.simplify(sp.trace(Ydual*G0*generator(X, odds)*G0)/(2*T))
            equal('literal original deficit, actual s='+str(actual_s),
                  energy-fc*entropy_units/ratio, phi/T)
            energies.append(energy)
        equal('same-density conjugate trace energy', *energies)
        if frame_id == 0:
            equal('physical equality at Gibbs', phi)
        else:
            positive('strict deficit off Gibbs', phi)
        cases.append({'q':str(q), 's_pair':[str(q),str(q/(q-1))],
                      'r':str(rr), 'R':str(R), 'frame':frame_id,
                      'deficit_over_g_decimal':str(sp.N(phi/T, 16))})

print(json.dumps({'status':'PASS', 'source_pin':'334b046c5e1e16858903e8624921d4f1c949d094',
                  'author_code_imported':False, 'exact_checks':len(checks),
                  'symbolic_original_Wick_words':16,
                  'literal_matrix_cases':len(cases)*2,
                  'actual_exponents_include':'2,3,3/2,5/2,5/3',
                  'cases':cases}, indent=2))
