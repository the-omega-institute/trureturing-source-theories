#!/usr/bin/env python3
"""Exact physical loss checks on complex frames near warm saturation.

No author imports. Radical inequalities are checked by rational squaring;
the universal proof is (A10) in appendix.txt.
"""
import json
import sympy as s

I=s.eye(4)
J=s.zeros(4); J[2,0]=-1; J[3,1]=1
A=s.zeros(4); A[1,0]=A[3,2]=1


def probabilities(U,J):
    B=U.H*J*U
    return B.applyfunc(lambda x:s.expand_complex(x*s.conjugate(x)))


def rotation(i,j,t,phase=1):
    c=(1-t*t)/(1+t*t); z=2*t/(1+t*t)
    G=s.eye(4); G[i,i]=G[j,j]=c
    G[i,j]=phase*z; G[j,i]=-s.conjugate(phase)*z
    return G


frames=[('cold_saturated',rotation(0,2,s.Rational(1,3),s.I)
         *rotation(1,3,s.Rational(1,3),s.I))]
for n in [3,17,257]:
    base=rotation(0,2,s.Rational(1,n),s.I)*rotation(1,3,s.Rational(1,n),s.I)
    base=base*rotation(0,1,s.Rational(1,11),s.I)*rotation(2,3,s.Rational(1,13),1)
    base=base*rotation(0,3,s.Rational(1,4096),s.I)
    frames.append(('complex_planes_'+str(n),base.applyfunc(s.expand)))

checks=[]
for label,U in frames:
    assert all(s.expand(x)==0 for x in U.H*U-I)
    W,C=probabilities(U,A),probabilities(U,J)
    u,Z=1-W[1,0],C[0,2]+C[0,3]
    # |sqrt(a)-sqrt(b)|^2 <= 9u, after one safe squaring.
    b=C[2,1]+C[3,0]-9*u
    assert b<=0 or b*b<=4*C[2,1]*C[3,0]
    for P in [s.Rational(1),s.Rational(9,7),s.Rational(5)]:
        deficit=1-(P*(C[2,0]+C[3,0])+C[2,1]+C[3,1])/(P+1)
        assert deficit>=0
        # deficit <= 2sqrt(Z)+20sqrt(u), after safe squaring.
        b=deficit**2-4*Z-400*u
        assert b<=0 or b*b<=6400*Z*u
    checks.append({'frame':label,'weighted_column_tests':3,'polar_test':True,
                   'warm_contraction_loss':str(u)})

mat=s.Matrix([[2,1,1],[1,1,0],[1,0,1]])
assert set(mat.eigenvals())=={0,1,3}
print(json.dumps({'status':'PASS','method':'exact rational squaring',
                  'checks':checks,'two_amplitude_error_matrix_eigenvalues':[0,1,3]},indent=2))
