#!/usr/bin/env python3
"""Exact replay for proof.txt. Run: python3 -B replay.py (SymPy required).
Finite checks support the continuum proof, not a sample-grid proof.
No source imports, networking, repository mutation, or numerical optimizer.
"""
import hashlib
import json
from pathlib import Path
import sympy as S

checks = []
Q = S.Rational

def eq(name, lhs, rhs=0):
    diff = lhs-rhs
    entries = list(diff) if isinstance(diff, S.MatrixBase) else [diff]
    assert all(S.cancel(S.expand(t)) == 0 for t in entries), name
    checks.append(name)

def positive(name, value):
    assert value > 0, (name, value)
    checks.append(name)

# Generic thermal coefficients and the physical hyperbolic coefficient.
u, z, h, f = S.symbols('u z h f', positive=True)
H = u*z
phi = (u-1)*(z-1)/(H-1)
gamma = 1/(1+H)
A0 = (gamma*(H-1+z+u)-phi)/2
B0 = (gamma*(1-H+z+u)+phi)/2
eq('thermal A0', A0, gamma*H*(u+z-2)/(H-1))
eq('thermal B0', B0, gamma*(2*H-u-z)/(H-1))
eq('thermal root one', A0-gamma*z-gamma*u+B0)
eq('thermal root inverse u', A0/H-2*gamma+B0)
# Substitute sinh(log(v)/2)=(v-1)/(2 sqrt(v)).
eq('original hyperbolic coefficient',
   2*((u-1)/(2*S.sqrt(u)))*((z-1)/(2*S.sqrt(z)))/
   ((H-1)/(2*S.sqrt(H))), phi)
eq('thermal coefficient increases in power', S.diff(phi,z), (u-1)**2/(u*z-1)**2)

r, t, k, gam, mw = S.symbols('r t k gam mw', positive=True)
# t=r^(q-1), r*t=r^q. The continuum proof uses t>=r at q>=2.
hc = gam*(r+t-2)-k*(r*t-1)
nu = k+(2*gam-k)*r*t-gam*(r+t)
eq('new exact cold matching identity', nu-r*hc,
   (r-1)*(gam*(t-r)+k*(r*t-1)))
eq('warm endpoint lower bound identity',
   (1+r-mw+mw/r)-(r+4/r-3), (4-mw)*(r-1)/r)
eq('warm endpoint square', r+4/r-4, (r-2)**2/r)
positive('warm ratio margin', Q(1,10)-2*Q(1,256))
positive('reserve margin beyond theorem', Q(1,6)-Q(5,64)-Q(45,65536)-Q(1,16))
eq('exact reserve coefficient', Q(1,6)-Q(5,64)-Q(45,65536), Q(17273,196608))
positive('second reserve margin', Q(1,6)-Q(5,64)-Q(1,16))
eq('Young warm multiplier', 9*(1+1/(r-1)), 9*r/(r-1))
# This strict rational lower bound proves log(2)>2/3.
positive('positive atanh tail', 2*(Q(1,3)+Q(1,81))-Q(2,3))

Jw, Jc = S.zeros(4), S.zeros(4)
Jw[1,0] = Jw[3,2] = 1
Jc[2,0], Jc[3,1] = -1, 1
I = S.eye(4)
for label, J in [('warm',Jw),('cold',Jc)]:
    eq(label+' CAR', J.H*J+J*J.H, I)
    eq(label+' nilpotency', J*J, S.zeros(4))
eq('signed mixed CAR', Jw*Jc+Jc*Jw, S.zeros(4))
eq('signed mixed adjoint CAR', Jw.H*Jc+Jc*Jw.H, S.zeros(4))
wick = S.diag(-1,1,1,1)
wickw, wickc = Jw.copy(), Jc.copy()
wickw[1,0], wickc[2,0] = -1, 1
eq('signed Wick warm transport', wick*Jw*wick, wickw)
eq('signed Wick cold transport', wick*Jc*wick, wickc)
v = S.Matrix([1,S.I,1+S.I,2+S.I])
U = I-Q(2,9)*v*v.H
eq('dense complex unitary', U.H*U,I)
assert all(U[i,j] != 0 for i in range(4) for j in range(4))
assert any(S.im(entry) != 0 for entry in U)
W = (U.H*Jw*U).applyfunc(lambda a:S.expand_complex(a*S.conjugate(a)))
C = (U.H*Jc*U).applyfunc(lambda a:S.expand_complex(a*S.conjugate(a)))
for mode in [W,C]:
    for i in range(4):
        eq('complex-frame balance', sum(mode[i,j]+mode[j,i] for j in range(4)),1)
assert all(W[i,j]+C[i,j] <= 1 for i in range(4) for j in range(4))


def instance(exponent, root, field_ratio, direct=False):
    # R=r^field_ratio makes BOTH actual logarithms exact multiples of log(r).
    q, rr, ratio = Q(exponent), Q(root), S.Integer(field_ratio)
    R = rr**ratio
    M, N = rr**q, R**q
    delta = rr-1
    assert q>=2 and 1<M<=4 and R>=256*q/delta
    xx = S.Matrix([rr,1,rr/R,1/R])
    masses = xx.applyfunc(lambda a:a**q)
    T = sum(masses)
    fc = (R-1)*(R**(q-1)-1)/(N-1)
    fw = fc/ratio
    g = q*q/(2*(q-1))
    costs, reduced, ys = [], [], []
    for root_odds, odds, fmode in [(rr,M,fw),(R,N,fc)]:
        E = S.Matrix(4,4,lambda i,j:(
            odds*masses[i]+masses[j]
            -(odds/root_odds)*(masses[i]/xx[i])*xx[j]
            -root_odds*xx[i]*(masses[j]/xx[j]))/(1+odds))
        G = E-S.Matrix(4,4,lambda i,j:fmode*masses[i])
        yy = S.Matrix([G[i,i]/2 for i in range(4)])
        Rc = S.Matrix(4,4,lambda i,j:G[i,j]-yy[i]-yy[j])
        costs.append(G); reduced.append(Rc); ys.append(yy)
        # q' roots give exactly the same true directed cost at the same fields.
        xp = xx.applyfunc(lambda a:a**(q-1))
        up = root_odds**(q-1)
        Ep = S.Matrix(4,4,lambda i,j:(
            odds*masses[i]+masses[j]
            -(odds/up)*(masses[i]/xp[i])*xp[j]
            -up*xp[i]*(masses[j]/xp[j]))/(1+odds))
        eq('fixed-field conjugate directed costs', E, Ep)
    Gw,Gc = costs
    Rw,Rc = reduced
    A,p,h,nu = -Rw[1,0],-Rc[1,0],-Rc[2,1],Rc[3,0]
    kap = 9*rr/delta
    d4,d5 = A-p-kap*h,(A-p)/N
    eq('warm thermal gap formula', A,
       (M-1)*((rr-1)*(rr**(q-1)-1)/(M-1)-fw)/2)
    eq('cold/warm lower-pair scaling',
       S.Matrix([Rw[3,2],Rc[3,2]]),S.Matrix([-A/N,-p/N]))
    eq('cold thermal zeros', S.Matrix([Rc[2,0],Rc[3,1]]),S.zeros(2,1))
    coldA0 = (N/(1+N))*(R+R**(q-1)-2)/(N-1)
    eq('concrete cold matching identity',nu-rr*h,
       delta*((rr**(q-1)-rr)/(1+N)+(coldA0/N)*(M-1)))
    positive('first continuum reserve', d4-delta**2/16)
    positive('second continuum reserve', d5-delta**2/(16*N))
    positive('matched cold reserve', nu-rr*h)
    positive('cold02 reserve',Rc[0,2])
    assert A>delta**2/6 and p<=5*delta**2/64
    assert h<=5*q*delta/R**q and kap*h<=45*delta**2/65536
    Sw,Sc = Rw.copy(),Rc.copy()
    Sw[1,0]+=p+kap*h+d4; Sw[3,2]+=p/N+d5
    Sc[1,0]+=p;Sc[2,1]+=h;Sc[3,2]+=p/N;Sc[3,0]-=rr*h
    assert all(z>=0 for z in list(Sw)+list(Sc))
    K = fw*(1+1/N)+fc*(M+1)/N
    eq('exact centered constant',K+sum(ys[0])+sum(ys[1]),A*(1+1/N))
    eq('exact dual constant',p+p/N+kap*h+d4+d5,A*(1+1/N))
    polar_slack = kap*(1-W[1,0])-C[2,1]+rr*C[3,0]
    assert polar_slack>=0
    phi = K+sum(Gw[i,j]*W[i,j]+Gc[i,j]*C[i,j]
                for i in range(4) for j in range(4))
    dual = sum(Sw[i,j]*W[i,j]+Sc[i,j]*C[i,j]
               for i in range(4) for j in range(4))
    dual += p*(1-W[1,0]-C[1,0])+(p/N)*(1-W[3,2]-C[3,2])
    dual += h*polar_slack+d4*(1-W[1,0])+d5*(1-W[3,2])
    eq('entire physical dual identity',phi,dual)
    lower = delta**2/16*(1-W[1,0]+(1-W[3,2])/N)
    lower += (nu-rr*h)*C[3,0]+Rc[0,2]*C[0,2]
    positive('theorem bound on complex frame',phi-lower)
    D = S.diag(*masses)/T
    rho = U*S.diag(*masses)*U.H/T
    dw = S.trace((rho-D)*Jw*Jw.H)
    dc = S.trace((rho-D)*Jc*Jc.H)
    entropy_units = dw+ratio*dc # true Drel divided by q log(r)
    logD_units = S.diag(1,0,1-ratio,-ratio)
    # log(rho)=q log(r) U logD_units U* - log(T) I exactly.
    eq('true entropy from the two matrix logarithms',
       S.trace(rho*(U*logD_units*U.H-logD_units)),entropy_units)
    eq('trace-one normalization',S.trace(rho),1)
    entropy_charge = fw*dw+fc*dc # alpha_q Drel/g
    positive('true relative entropy',entropy_units)
    out = {'q':str(q),'r':str(rr),'R':str(R),'field_ratio_B_over_b':str(ratio),
           'actual_warm_field':f'{q}*log({rr})',
           'actual_cold_field':f'{q*ratio}*log({rr})',
           'spectrum_unnormalized':[str(x) for x in masses],
           'deficit_over_g_decimal':str(S.N(phi/T,25)),
           'true_entropy_over_q_log_r':str(entropy_units),
           'd4_over_delta_squared_decimal':str(S.N(d4/delta**2,25)),
           'matched_cold_reserve_decimal':str(S.N(nu-rr*h,25))}
    if direct:
        def lindblad(X):
            total=S.zeros(4)
            for J,odds in [(Jw,M),(Jc,N)]:
                jj,kk=J.H*J,J*J.H
                total+=(jj*X+X*jj-2*J.H*X*J
                       +odds*(kk*X+X*kk-2*J*X*J.H))/(1+odds)
            return total
        G0=S.diag(*[S.sqrt(a) for a in xx])
        Y0=U*S.diag(*xx)*U.H
        X=G0.inv()*Y0*G0.inv()
        eq('original observable sandwich',G0*X*G0,Y0)
        eq('original powered sandwich mass',S.trace(Y0**q),T)
        density_power=U*S.diag(*[a**(q-1) for a in xx])*U.H
        energy=S.simplify(S.trace(density_power*G0*lindblad(X)*G0)/(2*T))
        eq('literal signed Lindblad equals directed true deficit',energy-entropy_charge,phi/T)
        # Independently swap the two density powers in the literal matrix trace.
        Gp=S.diag(*[a**Q(q-1,2) for a in xx])
        Xp=Gp.inv()*density_power*Gp.inv()
        energy_p=S.simplify(S.trace(Y0*Gp*lindblad(Xp)*Gp)/(2*T))
        eq('literal fixed-field conjugate energy',energy,energy_p)
        eq('true entropy coefficient',entropy_charge,fc*entropy_units/ratio)
        out['literal_energy_over_g']=str(energy)
        out['literal_entropy_charge_over_g']=str(entropy_charge)
        out['literal_deficit_over_g']=str(phi/T)
    return out

instances=[instance(2,2,9),instance(3,Q(3,2),20,True),
           instance(Q(5,2),Q(36,25),20),instance(4,Q(4,3),32)]
print(json.dumps({'status':'PASS','source_pin':'334b046c5e1e16858903e8624921d4f1c949d094',
 'proof_sha256':hashlib.sha256(Path(__file__).with_name('proof.txt').read_bytes()).hexdigest(),
 'exact_checks':len(checks),'uniform_reserve_coefficient':'17273/196608 > 1/16',
 'sector':'q=max(s,s/(s-1)); 0<b<=log(4); exp(B/q)>=256*q/(exp(b/q)-1)',
 'frame':[[str(v) for v in U.row(i)] for i in range(4)],'instances':instances},indent=2))
