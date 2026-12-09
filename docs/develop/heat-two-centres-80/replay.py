#!/usr/bin/env python3
"""Exact assembly and inversion of the seven-vertex passive heat matrix."""
from pathlib import Path
import hashlib
import json
import sympy as S

Q = S.Rational
# Centres 0 and 1. Left leaves 2,3,4; right leaves 5,6.
EDGES = [(0,1,Q(5,4)), (0,2,Q(1)), (0,3,Q(1)),
         (0,4,Q(2)), (1,5,Q(3,2)), (1,6,Q(3,2))]
U = [Q(0),Q(2),Q(0),Q(0),Q(1),Q(0),Q(0)]
M0 = [Q(2),Q(3),Q(1),Q(4),Q(2),Q(2),Q(5)]
M1 = [Q(2),Q(3),Q(2),Q(3),Q(2),Q(3),Q(4)]


def full_physical_matrix(masses,z):
    # b=log(2), z a positive integer; coth(b*z),csch(b*z) rational.
    t = Q(1,2)**z
    coth = (1+t*t)/(1-t*t)
    csch = 2*t/(1-t*t)
    K = S.diag(*[masses[v]*(z*z+U[v]) for v in range(7)])
    for v,w,normalized_weight in EDGES:
        effusivity = masses[v]*masses[w]*normalized_weight
        K[v,v] += effusivity*z*coth
        K[w,w] += effusivity*z*coth
        K[v,w] -= effusivity*z*csch
        K[w,v] -= effusivity*z*csch
    return K,coth,csch


def expected_from_reduction(m,z,C,D):
    a,c=m[0],m[1]
    F,G=Q(5,4)*z*C,Q(5,4)*z*D
    fl={i: w*z*C for v,i,w in EDGES if v==0 and i!=1}
    ql={i: w*z*D for v,i,w in EDGES if v==0 and i!=1}
    pr={j: w*z*C for v,j,w in EDGES if v==1}
    rr={j: w*z*D for v,j,w in EDGES if v==1}
    h={i:z*z+U[i]+a*fl[i] for i in fl}
    k={j:z*z+U[j]+c*pr[j] for j in pr}
    A0=z*z+U[0]+c*F+sum(m[i]*(fl[i]-a*ql[i]**2/h[i]) for i in h)
    A1=z*z+U[1]+a*F+sum(m[j]*(pr[j]-c*rr[j]**2/k[j]) for j in k)
    delta=A0*A1-a*c*G**2
    y={1:G/delta}
    y.update({i:ql[i]*A1/(G*h[i])*y[1] for i in h})
    y.update({j:c*rr[j]/k[j]*y[1] for j in k})
    return y,h,k,A0,A1,delta,F,G,pr,rr

rows=[]
for z in (1,2,3,5,8):
    K,C,D=full_physical_matrix(M0,z)
    Kp,_,_=full_physical_matrix(M1,z)
    # Exact full inverse, hence all current balance constraints are tested.
    Z=K.inv()
    Zp=Kp.inv()
    assert K*Z == S.eye(7)
    assert Kp*Zp == S.eye(7)
    assert K != Kp
    for j in range(1,7):
        assert Z[0,j] == Zp[0,j] > 0
    expected,h,k,A0,A1,delta,F,G,pr,rr=expected_from_reduction(M0,z,C,D)
    for j in range(1,7):
        assert expected[j] == Z[0,j]
    assert Z[0,0] == A1/(M0[0]*delta)
    assert Z[1,1] == A0/(M0[1]*delta)
    for j in (5,6):
        assert rr[j]*Z[0,1]/Z[0,j]-pr[j] == (z*z+U[j])/M0[1]
    for i in (2,3,4):
        w=Q(2) if i==4 else Q(1)
        assert (G/(w*z*D))*(Z[0,i]/Z[0,1])*h[i] == A1
    assert (G/Z[0,1]+M0[0]*M0[1]*G**2)/A1 == A0
    # Exact recovery of both split masses from one scalar self datum each.
    recovered_left=1/(h[2]*(Z[2,2]-(M0[0]*z*D/h[2])**2*Z[0,0]))
    recovered_right=1/(k[5]*(Z[5,5]-(M0[1]*Q(3,2)*z*D/k[5])**2*Z[1,1]))
    assert recovered_left == M0[2]
    assert recovered_right == M0[5]
    assert Z[2,2] != Zp[2,2]
    assert Z[5,5] != Zp[5,5]
    rows.append({'z':z, 'cross_Z01':str(Z[0,1]),
                 'delta_Z22':str(Z[2,2]-Zp[2,2]),
                 'delta_Z55':str(Z[5,5]-Zp[5,5]),
                 'all_six_channel_differences':'0',
                 'full_K_residual':'0', 'recovered_m2':str(recovered_left),
                 'recovered_m5':str(recovered_right)})

# Independently check the lifted ratio coefficient used in mass recovery.
X,C,a,u,v,d,e,f=S.symbols('X C a u v d e f')
hi=X**2+u+a*X*C
hl=X**2+v+2*a*X*C
hip=X**2+u+e+(a+d)*X*C
hlp=X**2+v+f+2*(a+d)*X*C
poly=S.Poly(S.expand(hlp*hi-hl*hip),X)
assert poly.coeff_monomial(X**3)==d*C
assert poly.coeff_monomial(X**2)==f-e
# A direct symbolic check that identical types enter a loaded diagonal
# only through their total mass, including u=0.
x1,x2,beta,Qc,m,u=S.symbols('x1 x2 beta Qc m u')
h=X**2+u+m*beta*X*C
loaded=(x1+x2)*beta*X*C-m*(x1+x2)*beta**2*X**2*Qc**2/h
assert S.diff(loaded,x1)==S.diff(loaded,x2)

# A second genuine double star: no repeated type, all unknown masses and
# grounds recovered exactly from five channels at just three shifts.
EDGES6 = [(0,1,Q(5,4)), (0,2,Q(1)), (0,3,Q(2)),
          (1,4,Q(3,2)), (1,5,Q(5,2))]
M6 = [Q(2),Q(3),Q(1),Q(4),Q(2),Q(5)]
U6 = [Q(0),Q(2),Q(0),Q(1),Q(0),Q(3)]
data6={}
for zz in (1,2,3):
    tt=Q(1,2)**zz
    CC,DD=(1+tt**2)/(1-tt**2),2*tt/(1-tt**2)
    KK=S.diag(*[M6[v]*(zz**2+U6[v]) for v in range(6)])
    for v,w,ww in EDGES6:
        AA=M6[v]*M6[w]*ww
        KK[v,v]+=AA*zz*CC
        KK[w,w]+=AA*zz*CC
        KK[v,w]-=AA*zz*DD
        KK[w,v]-=AA*zz*DD
    ZZ=KK.inv()
    assert KK*ZZ==S.eye(6)
    data6[zz]={'C':CC, 'D':DD, 'Y':list(ZZ[0,1:])}
# Right ratios at two shifts recover c and each right ground.
def Y6(zz,v): return data6[zz]['Y'][v-1]
def pq6(zz,w): return w*zz*data6[zz]['C'],w*zz*data6[zz]['D']
right_ground={}
c_values=[]
for j,ww in ((4,Q(3,2)),(5,Q(5,2))):
    tt=[]
    for zz in (1,2):
        pp,rr=pq6(zz,ww)
        tt.append(rr*Y6(zz,1)/Y6(zz,j)-pp)
    cc=Q(3)/(tt[1]-tt[0])
    c_values.append(cc)
    right_ground[j]=cc*tt[0]-1
assert c_values==[M6[1],M6[1]]
cc=c_values[0]
# R=h_3/h_2, so (R*f_2-f_3)*a + R*u_2-u_3=(1-R)*s.
left_matrix=[]
left_rhs=[]
for zz in (1,2,3):
    f2,q2=pq6(zz,Q(1))
    f3,q3=pq6(zz,Q(2))
    R=Y6(zz,2)*q3/(Y6(zz,3)*q2)
    left_matrix.append([R*f2-f3,R,-1])
    left_rhs.append((1-R)*zz**2)
LM=S.Matrix(left_matrix)
aa,uu2,uu3=LM.inv()*S.Matrix(left_rhs)
assert (aa,uu2,uu3)==(M6[0],U6[2],U6[3])
left_mass_matrix=[]
left_mass_rhs=[]
right_mass_matrix=[]
right_mass_rhs=[]
for zz in (1,2,3):
    F,G=pq6(zz,Q(5,4))
    f2,q2=pq6(zz,Q(1))
    h2=zz**2+uu2+aa*f2
    A1=(G/q2)*(Y6(zz,2)/Y6(zz,1))*h2
    A0=(G/Y6(zz,1)+aa*cc*G**2)/A1
    ll=[]
    for i,ww,ui in ((2,Q(1),uu2),(3,Q(2),uu3)):
        ff,qq=pq6(zz,ww)
        hh=zz**2+ui+aa*ff
        ll.append(ff-aa*qq**2/hh)
    rr=[]
    for j,ww in ((4,Q(3,2)),(5,Q(5,2))):
        pp,qq=pq6(zz,ww)
        kk=zz**2+right_ground[j]+cc*pp
        rr.append(pp-cc*qq**2/kk)
    left_mass_matrix.append([1]+ll)
    left_mass_rhs.append(A0-zz**2-cc*F)
    right_mass_matrix.append([1]+rr)
    right_mass_rhs.append(A1-zz**2-aa*F)
LMM,RMM=S.Matrix(left_mass_matrix),S.Matrix(right_mass_matrix)
u0,mm2,mm3=LMM.inv()*S.Matrix(left_mass_rhs)
u1,mm4,mm5=RMM.inv()*S.Matrix(right_mass_rhs)
assert (u0,mm2,mm3)==(U6[0],M6[2],M6[3])
assert (u1,mm4,mm5)==(U6[1],M6[4],M6[5])
unique6={
 'experiment':'5 channels Z_01,...,Z_05 at z=1,2,3; only b=log(2) and EDGES6 normalized weights are supplied.',
 'recovered_masses':[str(t) for t in (aa,cc,mm2,mm3,mm4,mm5)],
 'recovered_normalized_grounds':[str(t) for t in (u0,u1,uu2,uu3,right_ground[4],right_ground[5])],
 'left_ratio_matrix_determinant':str(LM.det()),
 'left_ground_and_mass_matrix_determinant':str(LMM.det()),
 'right_ground_and_mass_matrix_determinant':str(RMM.det()),
 'status':'PASS; exact finite global recovery on this explicitly normalized class.'
}

receipt={
 'status':'PASS',
 'method':'Exact rational full 7x7 physical inverse, independently assembled from six cable conormal blocks.',
 'tree':'7 vertices, 6 strictly positive length cables; centre degrees 4 and 3.',
 'known_normalization':'w=A/(m_v*m_w); b=log(2), no masses set to one by a gauge.',
 'grounds_U':[str(x) for x in U],
 'first_masses':[str(x) for x in M0],
 'alias_masses':[str(x) for x in M1],
 'checked_shifts':rows,
 'six_vertex_unique_reconstruction':unique6,
 'all_shift_alias_proof':'Theorem 80.1 and Example 80.4',
 'symbolic_ratio_coefficients':str(poly.as_expr()),
 'replay_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
}
print(json.dumps(receipt,indent=2)+'\n')
