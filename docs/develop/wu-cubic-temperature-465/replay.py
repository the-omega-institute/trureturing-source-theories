"""Exact finite certificate for a nonlocal physical two-temperature Wu sector.

Python standard library only. All admitting predicates use integer/rational
outward arithmetic. See Theory §465 for phase exhaustion and chord comparison.
The arithmetic helper is the existing Theory §463 replay.
"""
from fractions import Fraction as Q
from pathlib import Path
import hashlib,json,sys
from importlib.util import module_from_spec, spec_from_file_location

helper_path = Path(__file__).resolve().parent.parent / "wu-cubic-orbit-463" / "replay.py"
helper_spec = spec_from_file_location("wu_cubic_orbit_replay", helper_path)
A = module_from_spec(helper_spec)
helper_spec.loader.exec_module(A)
I,S=A.I,A.S
a,b,d=A.A0,A.B0,A.C0

def root(x,y,c=-1,s=0):
    assert c*c+s*s==1
    z=A.z
    return [[z(a),z(),z(0,d),z(x)],
            [z(),z(2*a),z(y*c,y*s),z(0,-2*d)],
            [z(0,-d),z(y*c,-y*s),z(b),z()],
            [z(x),z(0,2*d),z(),z(2*b)]]

def spectral_data(x,y):
    R=root(x,y);R2=A.mm(R,R);R3=A.mm(R2,R)
    T,Q0=A.tr(R3),A.bt(R3,0);B=T-Q0;q=Q0/T
    rr=[I(l,h) for l,h in A.roots(R)]
    pp=A.block_eigen(R3,0)+A.block_eigen(R3,2)
    H=3*sum((r*r*r*r.log() for r in rr),I(0))-sum((A.xlog(v) for v in pp),I(0))
    Kbase=Q0*I(q).log()+B*I(1-q).log()+H
    av,aa,bv,bb=A.bloch(R,0),A.bloch(R2,0),A.bloch(R,2),A.bloch(R2,2)
    ca=A.dot(av,av)*A.dot(aa,aa)-A.dot(av,aa)**2
    cb=A.dot(bv,bv)*A.dot(bb,bb)-A.dot(bv,bb)**2
    assert ca>0 and cb>0
    return dict(x=x,y=y,T=T,Q=Q0,B=B,Kbase=Kbase,
                n4=A.dot(aa,aa)*A.dot(bv,bv),n2=A.dot(av,av)*A.dot(bb,bb),
                n3=2*A.dot(av,aa)*A.dot(bv,bb),cross=I(ca*cb).sqrt(),
                c2=A.bt(R2,0)*A.bt(R,2)/2,c1=A.bt(R,0)*A.bt(R2,2)/2)

def constants():
    def masses(x,y):
        return (9*(a**3+(2*a+b)*d*d)+34*x*x+(4*a+b)*y*y,
                9*4097+3*((a+2*b)*x*x+(2*a+b)*y*y))
    qlo,tlo=masses(Q(2,5),Q(2,5));qhi,thi=masses(Q(3,5),Q(3,5))
    assert 36000<tlo<thi<38000 and qhi<400
    assert Q(9,1000)<qlo/thi<qhi/tlo<Q(3,250)
    assert a+b==17 and a*b-d*d==16
    assert I(12).log().lo>2*S and I(12).log().hi<Q(5,2)*S
    assert I(24).log().hi<Q(16,5)*S
    alpha12=Q(3,4)*Q(12**2-1,12**2+12+1)/I(12).log()
    alpha24=Q(3,4)*Q(24**2-1,24**2+24+1)/I(24).log()
    assert alpha12.hi<Q(7,25)*S and alpha24.lo>Q(2,9)*S
    vprime=Q(6517,250);uprime=Q(243,64)
    assert Q(3,2)*(a*a+d*d)-Q(1,10)>Q(26,5)
    # Bound gamma_t*J_t'/xy by taking t>=12 in a positive inverse-power sum.
    jprime_gamma=(Q(1296,39*12)+Q(729,3900*12**3)+Q(8262,780*12**2))
    assert jprime_gamma<Q(57,20)
    phase=(vprime-uprime)*Q(2,9)-Q(57,20)
    assert phase>2
    assert (3*I(99).log()).hi<14*S
    assert I(Q(3,250)*(1+24**3)).log().hi<6*S
    curvature_xy=6*33*(Q(157,64)+Q(7,25)*20)*2
    assert curvature_xy<3200
    # For f_U(t), -alpha'' K<=0; |alpha'|<=1/64; K'<=100;
    # -K''<=3Q/t^2. The energy's two mixed second derivatives are negative.
    curvature_t=Q(27*38000,12**5)+2*Q(1,64)*Q(3*400,12)+Q(3,8)*Q(3*400,12**2)
    assert curvature_t<12
    error_xy=2*Q(3200,8*100**2)
    error_t=Q(12,8*4**2)
    surplus=Q(1,3)-error_xy-error_t
    assert error_xy==Q(2,25) and error_t==Q(3,32) and surplus==Q(383,2400)>0
    return {'alpha_12':alpha12.coarse(),'alpha_24':alpha24.coarse(),
            'phase_raw_derivative_lower_coefficient':str(phase),
            'claimed_phase_raw_derivative_coefficient':'2',
            'gamma_J_prime_upper_coefficient':str(jprime_gamma),
            'amplitude_curvature_upper':'3200','computed_amplitude_curvature':str(curvature_xy),
            'temperature_curvature_upper':'12','computed_temperature_curvature':str(curvature_t),
            'amplitude_chord_error':str(error_xy),'temperature_chord_error':str(error_t),
            'strict_raw_surplus_over_T_div_100000':str(surplus)}

def main():
    const=constants();ds=[]
    for i in range(21):
        x=Q(40+i,100)
        for j in range(21):ds.append(spectral_data(x,Q(40+j,100)))
        if '--progress' in sys.argv:print('spectral row '+str(x),file=sys.stderr,flush=True)
    global_min=None;min_location=None;mins=[]
    for k in range(49):
        t=12+Q(k,4);lt=I(t).log();l1=I(1+t**3).log()
        alpha=Q(3,4)*(t*t-1)/(t*t+t+1)/lt;gamma=Q(9,4)/(1+t**3)
        minimum=None;loc=None
        for v in ds:
            joint=v['c2']*t*t+v['c1']*t+2*(I(v['n4']*t**4+v['n3']*t**3+v['n2']*t*t)+2*t**3*v['cross']).sqrt()
            K=v['Kbase']+v['T']*l1-3*v['B']*lt
            f=gamma*(t**3*v['Q']+v['B']-joint)-alpha*K
            h=f-Q(v['T'],100000)
            assert h.lo>Q(1,3)*S,(t,v['x'],v['y'],h.coarse())
            if minimum is None or h.lo<minimum:minimum=h.lo;loc=[str(v['x']),str(v['y'])]
        mins.append({'cold_root_odds':str(t),'minimum_h_lower':str(Q(minimum,S)),'xy':loc})
        if global_min is None or minimum<global_min:global_min=minimum;min_location=[str(t)]+loc
    report={'status':'PASS_EXACT_TWO_TEMPERATURE_CONTINUUM','theory_pin':'2a2954ec146f228038630ccb4a17bc5e7b917b62',
            'exponent':3,'cold_root_odds':['12','24'],'warm_root_odds':'any 1 <= t_w <= t_c',
            'matrix_amplitudes':{'x':['2/5','3/5'],'y':['2/5','3/5'],'phase':'all real'},
            'cold_block_unitaries':'all U(2) x U(2)',
            'strict_result':'Delta > 1/100000 + 383/(2400*T) + (2*x*y/T)*(1+cos(phi)) + theta*Ew + (1-theta)*g; theta=1-alpha_c/alpha_w',
            'grid_vertices':49*441,'closed_cells':48*400,'spectral_computations':441,
            'steps':{'x':'1/100','y':'1/100','cold_root_odds':'1/4'},
            'minimum_vertex_h_lower':str(Q(global_min,S)),'minimum_location':min_location,
            'constants':const,'temperature_minima':mins,
            'integer_arithmetic_grid':str(S),'sturm_bisections':A.BITS,'log_terms':A.NLOG,
            'no_floating_point_admission':True,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'arithmetic_sha256':hashlib.sha256(Path(A.__file__).read_bytes()).hexdigest()}
    print(json.dumps(report,indent=2))
if __name__=='__main__':main()
