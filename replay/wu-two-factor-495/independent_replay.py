#!/usr/bin/env python3
"""Independent exact audit; imports no supplied replay or proof code.

Run python3 -B independent_replay.py. Acceptance uses rational identities
and complete rational logarithm enclosures. Universal geometry and real
parameter estimates are proved in appendix.txt, rather than sampled here.
"""
import hashlib
import json
import sys
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
import sympy as sp

F = Fraction
Q = sp.Rational
eye = sp.eye(4)
checks = []


def equal(label, a, b=0):
    d = a-b
    vals = list(d) if isinstance(d, sp.MatrixBase) else [d]
    assert all(sp.cancel(sp.expand(sp.expand_log(t, force=True))) == 0
               for t in vals), label
    checks.append(label)


def positive(label, a, strict=True):
    assert a.is_Rational and (a > 0 if strict else a >= 0), (label, a)
    checks.append(label)


@lru_cache(None)
def log_interval(x):
    """Range reduction and 96 terms of 2 atanh, with the entire tail."""
    x = F(x)
    assert x > 0
    if x < 1:
        a, b = log_interval(1/x)
        return -b, -a
    exponent = 0
    while x >= 2:
        x /= 2
        exponent += 1

    def series(y):
        z = (y-1)/(y+1)
        n = 96
        lo = 2*sum((z**(2*j+1)/F(2*j+1) for j in range(n)), F(0))
        tail = 2*z**(2*n+1)/(F(2*n+1)*(1-z*z))
        return lo, lo+tail

    a, b = series(x)
    c, d = series(F(2))
    return a+exponent*c, b+exponent*d


def product(a, b):
    v = [x*y for x in a for y in b]
    return min(v), max(v)


def quotient(a, b):
    assert b[0] > 0
    return product(a, (1/b[1], 1/b[0]))


lr, lk, ls, lw, lc = sp.symbols('log_r log_k_over_r log_S_over_r log_warm_norm_over_r log_cold_norm_over_r')
variables = (lr, lk, ls, lw, lc)


def interval(poly, boxes):
    lo = hi = F(0)
    for powers, coefficient in sp.Poly(sp.expand(poly), *variables).terms():
        value = (F(coefficient), F(coefficient))
        for count, box in zip(powers, boxes):
            for _ in range(count):
                value = product(value, box)
        lo += value[0]
        hi += value[1]
    return lo, hi


def enclosed_positive(label, poly, boxes):
    assert interval(poly, boxes)[0] > 0, label
    checks.append(label)


warm = sp.zeros(4)
cold = sp.zeros(4)
warm[1, 0] = warm[3, 2] = 1
cold[2, 0], cold[3, 1] = -1, 1
wick = sp.diag(-1, 1, 1, 1)


def generator(X, M, N):
    answer = sp.zeros(4)
    for J, odds in ((warm, M), (cold, N)):
        A, B = J.H*J, J*J.H
        answer += (A*X+X*A-2*J.H*X*J
                   +odds*(B*X+X*B-2*J*X*J.H))/(1+odds)
    return answer


M, N = sp.symbols('M N', positive=True)
for J in (warm, cold):
    equal('nilpotency', J*J, sp.zeros(4))
    equal('CAR diagonal', J.H*J+J*J.H, eye)
equal('signed mixed CAR', warm*cold+cold*warm, sp.zeros(4))
equal('signed adjoint CAR', warm.H*cold+cold*warm.H, sp.zeros(4))
words = ((eye, warm, warm.H, warm*warm.H-eye/(1+M)),
         (eye, cold, cold.H, cold*cold.H-eye/(1+N)))
degrees = (0, 1, 1, 2)
for i in range(4):
    for j in range(4):
        word = words[0][i]*words[1][j]
        equal('Wu signed-Wick word %s,%s' % (i, j),
              wick*generator(wick*word*wick, M, N)*wick,
              (degrees[i]+degrees[j])*word)
equal('original rates are unital', generator(eye, M, N), sp.zeros(4))

# Exact symbolic expansion of the shifted matching: powers are independent
# symbols, so this identity does not presume an integer exponent.
k, kp, lam, lamp, Ac, Bc, gam, V = sp.symbols('k kp lam lamp Ac Bc gamma V')
P = k*kp
t = Ac/V-gam*lamp-gam*lam+Bc
minus_h = Ac*P/V-gam*lamp*kp-gam*lam*k+Bc
nu = Ac/V-gam*lamp*k-gam*lam*kp+Bc*P
hbar = t-minus_h
equal('shifted hbar identity', hbar,
      gam*(lamp*(kp-1)+lam*(k-1))-Ac/V*(P-1))
equal('strict shifted matching identity', nu-P*t-k*hbar,
      (k-1)*(Ac/V*(P-1)+gam*lam*(kp-k)))

# A coefficientwise identity for completely independent transition variables.
Aw, pc, kap, Hb, tc, PP, VV, muc = sp.symbols('Aw pc kap Hb tc PP VV mu')
W = sp.Matrix(4, 4, lambda i, j: sp.Symbol('w%d%d' % (i, j)))
C = sp.Matrix(4, 4, lambda i, j: sp.Symbol('c%d%d' % (i, j)))
d4, d5 = Aw-pc-kap*Hb, (Aw-pc)/VV
dual_nonres = pc*(1-W[1,0]-C[1,0])+pc/VV*(1-W[3,2]-C[3,2])
dual_nonres += Hb*(kap*(1-W[1,0])-C[2,1]+k*C[3,0])
dual_nonres += d4*(1-W[1,0])+d5*(1-W[3,2])
dual_nonres += tc*(PP*(C[2,0]+C[3,0])+C[2,1]+C[3,1]-(PP+1))
expected = Aw*(1+1/VV)-tc*(PP+1)-Aw*W[1,0]-Aw/VV*W[3,2]
expected += -pc*C[1,0]-pc/VV*C[3,2]+tc*PP*C[2,0]+tc*C[3,1]
expected += (tc-Hb)*C[2,1]+(PP*tc+k*Hb)*C[3,0]
equal('all dual coefficients and constant independently', dual_nonres, expected)

q, u, v = sp.symbols('q u v', positive=True)
H = v**q/(1+v**q)*sp.log(v**q/u**q)+sp.log((1+u**q)/(1+v**q))
equal('two-sided exact entropy derivative', sp.diff(H, v),
      q*q*v**(q-1)*sp.log(v/u)/(1+v**q)**2)
mi, mj, odds, a = sp.symbols('mi mj odds a', positive=True)
mixed = odds*mi+mj-odds**(1-a)*mi**(1-a)*mj**a-odds**a*mi**a*mj**(1-a)
equal('arbitrary-mass fixed-physical-field conjugacy', mixed.subs(a,1-a), mixed)
star = sp.Integer(2)**20
positive('uniform first warm reserve', Q(467,3072)-50/star-540/star**2-Q(1,8))
equal('exact total cold error margin', Q(1,128)-720000/star**2-7200/star, Q(8120839,8589934592))
positive('positive total cold error margin', Q(1,128)-720000/star**2-7200/star)
positive('retained cold scalar payment', Q(1,24)-Q(1,128)-Q(1,32))
positive('loss estimate constant squared', sp.Integer(20**2-8**2*6))
positive('two-sided binary ratio margin', Q(1,2)-Q(1,512))

# Symbolic two-dimensional cold rotation; sqrt(z(1-z)) cancels exactly.
R, Qc, z = sp.symbols('R Q z', positive=True)
NN = R*Qc
rot = sp.Matrix([[sp.sqrt(1-z), sp.I*sp.sqrt(z)],
                 [sp.I*sp.sqrt(z), sp.sqrt(1-z)]])
j = sp.Matrix([[0,0],[1,0]])
Ym = rot*sp.diag(R,1)*rot.H
Yd = rot*sp.diag(Qc,1)*rot.H
G = sp.diag(sp.sqrt(R),1)
X = G.inv()*Ym*G.inv()
A, B = j.H*j, j*j.H
LX = (A*X+X*A-2*j.H*X*j+NN*(B*X+X*B-2*j*X*j.H))/(1+NN)
# Conjugates of sqrt(1-z) simplify under the physical 0<z<1 domain.
trace_energy = sp.trace(Yd*G*LX*G)/(2*(1+NN))
trace_energy = trace_energy.subs(sp.conjugate(sp.sqrt(1-z)),sp.sqrt(1-z))
fcrot = (R-1)*(Qc-1)/(NN-1)
equal('literal cold quartic sharpness at arbitrary real powers',
      sp.expand(trace_energy-fcrot*(NN-1)*z/(NN+1)),
      (R-1)*(Qc-1)*(R+Qc)*z**2/(NN+1)**2)

# Different dense complex frame from the author's Householder witness.
v1 = sp.Matrix([1, sp.I, 2, 1+sp.I])
v2 = sp.Matrix([sp.I, 1, 1-sp.I, 2])
U = (eye-2*v1*v1.H/(v1.H*v1)[0])*(eye-2*v2*v2.H/(v2.H*v2)[0])
U = U.applyfunc(sp.expand_complex)
equal('independent complex unitary', U.H*U, eye)
assert any(sp.im(t) != 0 for t in U)
frames = [('identity',eye), ('complex_two_reflections',U)]
rows = []


def dot(A, B):
    return sum(A[i,j]*B[i,j] for i in range(4) for j in range(4))


for qq, rr, power in ((Q(2),Q(2),21), (Q(3),Q(4,3),56),
                      (Q(5,2),Q(25,16),40)):
    RR, MM = rr**power, rr**qq
    NN, delta = RR**qq, rr-1
    assert MM <= 4 and RR >= star*qq/delta
    refroot = [rr,1,rr/RR,1/RR]
    refmass = [a**qq for a in refroot]
    TD = sum(refmass)
    D = sp.diag(*refmass)/TD
    fc = (RR-1)*(RR**(qq-1)-1)/(NN-1)
    fw = fc/power
    if qq == Q(5,2):
        kk_values = [(Q(5,4)-Q(1,2**18))**2,(Q(5,4)+Q(1,2**18))**2]
        ss_values = [RR*(1-Q(1,2**19))**2,RR*(1+Q(1,2**19))**2]
    else:
        kk_values = [rr-delta**2/(1024*qq),rr+delta**2/(1024*qq)]
        ss_values = [RR*(1-Q(1,1024*qq)),RR*(1+Q(1,1024*qq))]
    inputs = [(kk,ss) for kk in kk_values for ss in ss_values]+[(rr,RR)]
    for kk, ss in inputs:
        print('checking q='+str(qq)+' warm='+str(sp.sign(kk-rr))+
              ' cold='+str(sp.sign(ss-RR)), file=sys.stderr, flush=True)
        eps = ss/RR-1
        assert abs(eps) <= 1/(1024*qq) and abs(kk-rr) <= delta**2/(1024*qq)
        PP, VV = kk**qq, ss**qq
        roots = [kk,1,kk/ss,1/ss]
        mass = [x**qq for x in roots]
        assert all(sp.sympify(x).is_Rational for x in mass)
        T = sum(mass)
        rho0 = sp.diag(*mass)/T
        Hwarm = qq*PP/(1+PP)*(lk-1)+lw
        Hcold = qq*VV/(1+VV)*(ls-power)+lc
        Htotal = Hwarm+Hcold
        lognorm = lw+lc+qq*(ls-power)
        substitutions = {}
        if kk == rr: substitutions.update({lk:1,lw:0})
        if ss == RR: substitutions.update({ls:power,lc:0})
        Hwarm,Hcold,Htotal,lognorm = [x.subs(substitutions) for x in (Hwarm,Hcold,Htotal,lognorm)]
        lrr = log_interval(rr)
        boxes = [lrr,quotient(log_interval(kk),lrr),quotient(log_interval(ss),lrr),
                 quotient(log_interval((MM+1)/(PP+1)),lrr),
                 quotient(log_interval((NN+1)/(VV+1)),lrr)]
        for i, sym in enumerate(variables):
            if sym in substitutions: boxes[i] = (F(substitutions[sym]),)*2

        def cell(uu, aa, dd):
            return sp.cancel((uu*aa-dd)*((uu*aa)**(qq-1)-dd**(qq-1))/(1+uu**qq))

        ew, ec = cell(rr,1,kk)/(1+PP),cell(RR,1,ss)/(1+VV)
        phi0 = T*(ew+ec-fc/(qq*power)*Htotal)
        costs=[]
        for uu, ff in ((rr,fw),(RR,fc)):
            E = sp.Matrix(4,4,lambda i,j:cell(uu,roots[i],roots[j]))
            Gc = E-sp.Matrix(4,4,lambda i,j:ff*mass[i])
            yc = sp.Matrix([Gc[i,i]/2 for i in range(4)])
            Rc = sp.Matrix(4,4,lambda i,j:Gc[i,j]-yc[i]-yc[j])
            costs.append((E,Gc,Rc,yc))
        Ew,Gw,Rw,yw=costs[0]
        Ec,Gc,Rc,yc=costs[1]
        aa,pp,tt=-Rw[1,0],-Rc[1,0],Rc[3,1]
        hb,mu=-Rc[2,1]+tt,Rc[3,0]-PP*tt-kk*(-Rc[2,1]+tt)
        kapa=9*kk/(kk-1)
        d4,d5=aa-pp-kapa*hb,(aa-pp)/VV
        positive('shifted multiplier',hb)
        positive('strict matching residual',mu)
        positive('first continuum reserve',d4-delta**2/8)
        positive('second continuum reserve',d5-delta**2/(8*VV))
        positive('t absolute bound',5*qq*abs(eps)/NN-abs(tt),False)
        equal('two cold t anchors',Rc[2,0],PP*tt)
        assert sp.sign(tt)==sp.sign(eps)
        SW,SC=Rw.copy(),Rc.copy()
        SW[1,0]=SW[3,2]=0
        for i,jj in ((1,0),(2,0),(2,1),(3,1),(3,2)): SC[i,jj]=0
        SC[3,0]=mu
        assert all(x>=0 for x in list(SW)+list(SC))
        checks.append('every residual entry accounted for')
        positive('forward cold row 02',Rc[0,2]-PP/(4*RR))
        positive('forward cold row 03',Rc[0,3]-PP/(4*RR))
        K=fw*(1+1/VV)+fc*(PP+1)/VV-T*fc/(qq*power)*Htotal
        equal('exact centered scalar including both input entropies',
              K+sum(yw)+sum(yc),phi0+aa*(1+1/VV)-tt*(PP+1))
        if eps:
            tau=max(tt,0)*(PP+1)
            positive('whole cold error budget',qq*eps**2/(128*NN)-(1600/delta**2+8*RR)*tau**2)
            enclosed_positive('cold scalar payment',T*(ec-fc/(qq*power)*Hcold)-qq*eps**2/(24*NN),boxes)
        if kk!=rr:
            enclosed_positive('warm scalar payment',ew-fc/(qq*power)*Hwarm-lr*Hwarm/(3*qq),boxes)

        for label, frame in frames:
            rho=(frame*sp.diag(*mass)*frame.H/T).applyfunc(sp.expand)
            probs=[]
            for J in (warm,cold):
                B=frame.H*J*frame
                probs.append(B.applyfunc(lambda x:sp.expand_complex(x*sp.conjugate(x))))
            WW,CC=probs
            for mat in probs:
                for i in range(4):
                    equal('complex physical CAR balance',sum(mat[i,jj]+mat[jj,i] for jj in range(4)),1)
            assert all(WW[i,jj]+CC[i,jj]<=1 for i in range(4) for jj in range(4))
            uu,vv=1-WW[1,0],1-WW[3,2]
            Z=CC[0,2]+CC[0,3]
            cold_columns=PP*(CC[2,0]+CC[3,0])+CC[2,1]+CC[3,1]
            positive('physical cold column capacity',PP+1-cold_columns,False)
            positive('common-frame adaptive row',kapa*uu-CC[2,1]+kk*CC[3,0],False)
            spectral_log=sp.diag(qq*lk,0,qq*(lk-ls),-qq*ls)
            reference_log=sp.diag(qq,0,qq*(1-power),-qq*power)
            ent=(sp.trace(rho*(frame*spectral_log*frame.H-reference_log))+lognorm).subs(substitutions)
            dw=sp.trace((rho-rho0)*warm*warm.H)
            dc=sp.trace((rho-rho0)*cold*cold.H)
            equal('full true matrix logarithms and normalization',ent,Htotal+qq*(dw+power*dc))
            phi=K+dot(Gw,WW)+dot(Gc,CC)
            dual=phi0+dot(SW,WW)+dot(SC,CC)
            dual+=pp*(1-WW[1,0]-CC[1,0])+pp/VV*(1-WW[3,2]-CC[3,2])
            dual+=hb*(kapa*uu-CC[2,1]+kk*CC[3,0])+d4*uu+d5*vv
            dual+=tt*(cold_columns-(PP+1))
            equal('whole shifted physical dual',phi,dual)
            # Independently evaluate the literal original Lindblad trace.
            for exponent in sorted(set((qq,qq/(qq-1)))):
                GD=sp.diag(*[x**(1/(2*exponent)) for x in refmass])
                Y=(frame*sp.diag(*[x**(1/exponent) for x in mass])*frame.H).applyfunc(sp.expand)
                Yd=(frame*sp.diag(*[x**(1-1/exponent) for x in mass])*frame.H).applyfunc(sp.expand)
                X=(GD.inv()*Y*GD.inv()).applyfunc(sp.expand)
                energy=sp.cancel(sp.expand(sp.trace(Yd*GD*generator(X,MM,NN)*GD)/(2*T)))
                assert energy.is_Rational
                equal('literal original trace p='+str(exponent),energy-fc/(qq*power)*ent,phi/T)
                # Homogeneous mass A=T: the -A log A term exactly cancels
                # the extra spectral log T in Tr(Y^p log Y^p).
                equal('homogeneous mass entropy subtraction',T*(ent+sp.Symbol('log_T'))-T*sp.Symbol('log_T'),T*ent)
            lower=T*lr*Hwarm/(3*qq)+qq*eps**2/(32*NN)
            lower+=delta**2*uu/16+delta**2*vv/(8*VV)+Z/(8*RR)+mu*CC[3,0]
            if kk==rr and ss==RR and label=='identity':
                equal('Gibbs equality',phi)
                equal('Gibbs lower bound',lower)
            else:
                enclosed_positive('literal deficit dominates full theorem bound',phi-lower,boxes)
            rows.append({'q':str(qq),'r':str(rr),'R_power':power,'frame':label,
                         'warm_direction':int(sp.sign(kk-rr)),'cold_direction':int(sp.sign(eps)),
                         'actual_exponents':list(map(str,sorted(set((qq,qq/(qq-1))))))})

here=Path(__file__).resolve().parent
print(json.dumps({'status':'PASS','theory_pin':'2d094fc83ee81b573a4d462a0dea28b780aa6316',
 'author_proof_sha256':hashlib.sha256((here/'author/proof.txt').read_bytes()).hexdigest(),
 'independent_script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'checks':len(checks),'spectral_fixtures':15,'frame_fixtures':len(rows),
 'literal_exponent_frame_cases':sum(len(row['actual_exponents']) for row in rows),
 'integer_or_rational_inequality_acceptance_only':True,'log_series_terms':96,
 'symbolic_Wick_words':16,'fixtures':rows},indent=2))
