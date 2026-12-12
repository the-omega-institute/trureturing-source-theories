#!/usr/bin/env python3
"""Independent exact checks, without importing the submitted replay."""
import itertools
import json
import sympy as S

I = S.I
R = S.Rational
e = S.Matrix([[0, 1], [0, 0]])
Id = S.eye(2)
X = e + e.H
Y = I*(e.H-e)
Z = S.diag(1, -1)
kron = S.kronecker_product
checks = []


def ck(name, condition):
    assert condition, name
    checks.append(name)


def zero(a):
    return all(S.expand(x) == 0 for x in a)


def hs(a):
    return S.expand(S.trace(a.H*a))


def comm(a, b):
    return a*b-b*a


def tensor(items):
    return kron(*items) if len(items) > 1 else items[0]


def jumps(n, bits, backward=False):
    pairs = list(itertools.combinations(range(n), 2))
    negative = {p for p, b in zip(pairs, bits) if b}
    out = []
    for j in range(n):
        out.append(tensor([e if j == h else
                           Z if ((j, h) in negative if backward else (h, j) in negative)
                           else Id for h in range(n)]))
    return out


def LF(a, ff):
    # At tracial odds: FF*+F*F=I, hence K_F+K_F*=I-Ad_F-Ad_F*.
    return sum((a-f.H*a*f-f*a*f.H for f in ff), S.zeros(a.rows))


# Explicit unitary convention, as a polynomial identity in a Hermitian input.
a, b, c, d, t = S.symbols('a b c d t', real=True)
rho = S.Matrix([[a, c+I*d], [c-I*d, b]])
P = (Id+Y)/2
Q = Id-P
U = S.Matrix([[1, 1], [I, -I]])/S.sqrt(2)
Omega = (kron(P, rho)+kron(Q, rho.conjugate()))/2
A, B = S.re(rho), S.im(rho)
ck('unitary convention', zero(U.H*U-Id) and zero(U*U.H-Id))
ck('P is plus-Y eigenprojection', zero(U*S.diag(1, 0)*U.H-P))
ck('realification normalized block sign', zero(2*Omega-S.BlockMatrix([[A, B], [-B, A]]).as_explicit()))
ck('unitary pair encoding', zero(Omega-kron(U, Id)*S.diag(rho, rho.conjugate())*kron(U.H, Id)/2))
ck('active jumps commute with encoding unitary', zero(comm(kron(U, Id), kron(Id, e))))
ck('rank-one exact commutator payment', hs(comm(P, e)) == R(1, 2))

# Exact native generator gap and sharp flags for every internal sign pattern n<=3.
gap_results = []
for n in range(1, 4):
    for bits in itertools.product([0, 1], repeat=n*(n-1)//2):
        ff = jumps(n, bits)
        aa = jumps(n, bits, backward=True)
        k = 2**n
        spectra = {}
        for labels in itertools.product(range(4), repeat=n):
            # Original unsigned Pauli strings diagonalize the literal generator.
            word = tensor([[Id, X, Y, Z][x] for x in labels])
            v = LF(word, ff)
            lam = S.trace(word.H*v)/k
            ck(f'Pauli generator n={n} signs={bits} word={labels}', zero(v-lam*word))
            ck(f'Pauli gap n={n} signs={bits} word={labels}', lam == 0 if not any(labels) else lam >= 1)
            spectra[str(lam)] = spectra.get(str(lam), 0)+1
        for j, aj in enumerate(aa):
            quadrature = I*(aj.H-aj)
            p = (S.eye(k)+quadrature)/2
            ck(f'sharp projection n={n} signs={bits} letter={j}',
               zero(p.H-p) and zero(p*p-p) and zero(p.conjugate()-(S.eye(k)-p)))
            ck(f'degree one n={n} signs={bits} letter={j}', zero(LF(quadrature, ff)-quadrature))
            payment = sum((hs(comm(p, f)) for f in ff), S.Integer(0))
            ck(f'optimal payment n={n} signs={bits} letter={j}', payment == R(k, 4))
        gap_results.append({'n': n, 'negative_bits': list(bits), 'spectrum': spectra})

# Native two-CAR averaging data; independent exact spectral calculation.
Jw, Jc = kron(e, Id), kron(Z, e)
H = kron(Id, Y)+R(3, 10)*kron(X, Y)+R(2, 5)*kron(Y, Id)
ck('H eigenvalues', H.eigenvals() == {R(-3, 2): 1, R(-1, 2): 1, R(1, 2): 1, R(3, 2): 1})
ck('H imaginary Hermitian', H.H == H and H.conjugate() == -H)
ck('averaging commutators and norm', S.trace(H*H) == 5 and hs(comm(H, Jw)) == 1 and hs(comm(H, Jc)) == R(141, 25))
ck('triangle sign', H[0, 1]*H[1, 2]*H[2, 0] == 3*I/25)
ck('endpoint ratio', (R(1, 4)-R(3, 200))/(R(1, 4)+R(3, 200)) == R(47, 53))
ck('phase constants', R(3, 10)**2*R(2, 5)**2+R(2, 5)**2+R(3, 10)**2 == R(661, 2500)
   and R(3, 25)**2/R(661, 2500) == R(36, 661)
   and R(288, 661)/(16*R(53, 200)) == R(3600, 35033))

# Noncommuting rho/bar(rho) fixtures, absent from the submitted replay.
M = S.Matrix([[3, I, 1, 0], [-I, 4, 0, 1], [1, 0, 5, I], [0, 1, -I, 6]])
ck('new root positive by strict diagonal dominance', M.H == M and all(M[i, i] > sum(abs(M[i, j]) for j in range(4) if j != i) for i in range(4)))
ck('new root does not commute with conjugate', not zero(comm(M, M.conjugate())))
fixture_results = []
for s, ell in [(R(2), 6), (R(3), 6), (R(4), 8), (R(5, 2), 10), (R(5, 3), 10)]:
    rd = int(ell/s)
    rn, rt, ra = M**ell, M**rd, M**(ell-rd)
    total = S.trace(rn)
    ck(f'noncommuting normalized density s={s}', not zero(comm(rn, rn.conjugate())))
    enc = lambda w: kron(P, w)+kron(Q, w.conjugate())
    en, et, ea = enc(rn), enc(rt), enc(ra)
    ck(f'noncommuting real root and powers s={s}', et.conjugate() == et and et.H == et and et*ea == en)
    for name, j in [('warm', Jw), ('cold', Jc)]:
        jj = kron(Id, j)
        ck(f'unchanged active pure terms s={s} {name}',
           S.trace(en*jj*jj.H)/(2*total) == S.trace(rn*j*j.H)/total
           and S.trace(en*jj.H*jj)/(2*total) == S.trace(rn*j.H*j)/total)
        ck(f'unchanged active mixed terms s={s} {name}',
           S.trace(ea*jj*et*jj.H)/(2*total) == S.trace(ra*j*rt*j.H)/total
           and S.trace(et*jj*ea*jj.H)/(2*total) == S.trace(rt*j*ra*j.H)/total)
    overlap = S.trace(ra*rt.conjugate())/total
    ck(f'overlap transpose equality s={s}', overlap == S.trace(rt*ra.conjugate())/total and overlap.is_real and 0 < overlap < 1)
    flag = kron(e, S.eye(4))
    # Literal transformed generator B at z=1, with no cell formula.
    Broot = et-flag.H*et*flag-flag*et*flag.H
    flagenergy = s*s/(s-1)*S.trace(ea*Broot)/(8*total)
    tax = s*s/(s-1)*(1-overlap)/8
    ck(f'noncommuting direct flag cost s={s}', flagenergy == tax)
    fixture_results.append({'s': str(s), 'overlap': str(overlap), 'tax': str(tax)})

AA = R(136, 375)+R(141, 25)*R(260, 4097)
margin = 4*(R(125, 106)-(R(50, 47)**3)*AA)
ck('full real-band exact reserve', AA == R(1107092, 1536375) and margin == R(84318619250, 67632690129) and margin > 1)
ck('native positivity constants', R(1, 2)*5/R(47, 200) == R(500, 47) and R(43, 100)-R(1, 1880) > R(21, 50))

result = {'status': 'PASS', 'independent_exact_checks': len(checks),
          'checks': checks, 'flag_systems': gap_results,
          'noncommuting_conjugate_fixtures': fixture_results,
          'curvature_margin': str(margin),
          'scope': 'Independent exact finite identities; all-n and continuum claims are audited analytically in audit.txt.'}
print(json.dumps(result, indent=2))
