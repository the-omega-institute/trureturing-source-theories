"""Exact cold-block complex unitary-orbit exclusion for Wu's cubic CAR deficit.

Run: python3 -B compression_orbit_replay.py --arithmetic-module /existing/path/exact_pinching_obstruction.py
Standard library only; reads the explicitly selected existing arithmetic module.
No network, subprocess, build access, or helper copy is needed.
The unchanged arithmetic module is the published Theory §460 certificate,
SHA-256 77a147ca34ec7a792254c4a6b8381fad43a9c1f3f5b7b000f5aa65a928a64886.
This script certifies the finite constants used by Theory section 462.
"""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import argparse
import importlib.util
import sys

# Publication adjustment: reuse the existing section 460 module in place.
# An explicit path avoids inventing a repository location for an artifact.
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--arithmetic-module', type=Path, required=True,
                    help='existing section 460 exact_pinching_obstruction.py')
args = parser.parse_args()
ARITHMETIC_PATH = args.arithmetic_module.expanduser().resolve(strict=True)
ARITHMETIC_SHA256 = hashlib.sha256(ARITHMETIC_PATH.read_bytes()).hexdigest()
if ARITHMETIC_SHA256 != '77a147ca34ec7a792254c4a6b8381fad43a9c1f3f5b7b000f5aa65a928a64886':
    raise SystemExit('The supplied arithmetic module differs from the section 460 source.')
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('exact_pinching_obstruction', ARITHMETIC_PATH)
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)  # Imports definitions; its __main__ is not run.
from exact_pinching_obstruction import (
    I, SCALE, LN2, xc, xm, xconj, xscale, xmatmul, xtrace,
    analyze, power_root,
)


def dot(a, b):
    return sum((x*y for x, y in zip(a, b)), Q(0))


def bloch(A, start):
    # A = tr(A)/2 I + a_x sigma_x + a_y sigma_y + a_z sigma_z.
    i, j = start, start+1
    assert A[i][i][1] == A[j][j][1] == 0
    assert A[i][j] == xconj(A[j][i])
    return (A[i][j][0], -A[i][j][1], (A[i][i][0]-A[j][j][0])/2)


def blocktrace(A, start):
    return A[start][start][0]+A[start+1][start+1][0]


def exact_root_energy(Y, Y2, Y3, T, t, pairs):
    J = [[xc() for _ in range(4)] for _ in range(4)]
    for i, j, sign in pairs:
        J[i][j] = xc(sign)
    Js = [[xconj(J[j][i]) for j in range(4)] for i in range(4)]
    empty = {i for i, j, sign in pairs}
    field = sum(Y3[i][i][0]*(t**3 if i in empty else 1) for i in range(4))
    mixed1 = xtrace(xmatmul(xmatmul(xmatmul(Y2, J), Y), Js))
    mixed2 = xtrace(xmatmul(xmatmul(xmatmul(Y, J), Y2), Js))
    return Q(9, 4*(1+t**3))*(field-t*t*mixed1-t*mixed2)/T


def main():
    Yinteger = [[xc(184801), xc(), xc(0,239400), xc(48000)],
                [xc(), xc(369602), xc(0,24000), xc(0,-478800)],
                [xc(0,-239400), xc(0,-24000), xc(2548816), xc()],
                [xc(48000), xc(0,478800), xc(), xc(5097632)]]
    # Scale only the root, preserving the density and normalized deficit.
    Y = [[xscale(z, Q(1,160801)) for z in row] for row in Yinteger]
    Y2 = xmatmul(Y, Y)
    Y3 = xmatmul(Y2, Y)
    T = xtrace(Y3)
    rho = [[xscale(z, 1/T) for z in row] for row in Y3]
    Pc = [[rho[i][j] if i//2 == j//2 else xc()
           for j in range(4)] for i in range(4)]
    q = rho[0][0][0]+rho[1][1][0]
    w = rho[0][0][0]+rho[2][2][0]
    alpha, gamma, theta = I(Q(255,1456))/I(*LN2), Q(9,16388), Q(71,156)
    r, pc = analyze(rho), analyze(Pc)
    H = r['intrinsic_negative_entropy']-pc['intrinsic_negative_entropy']
    k = I(q)*I(4097*q).log()+I(1-q)*I(Q(4097,4096)*(1-q)).log()

    # a1,a2 are the Bloch vectors of (Y)_00,(Y^2)_00;
    # b1,b2 are those of the respective high cold blocks.
    a1, a2, b1, b2 = bloch(Y,0), bloch(Y2,0), bloch(Y,2), bloch(Y2,2)
    aa, AA, bb, BB = dot(a1,a1), dot(a2,a2), dot(b1,b1), dot(b2,b2)
    aA, bB = dot(a1,a2), dot(b1,b2)
    ga, gb = aa*AA-aA*aA, bb*BB-bB*bB
    assert ga > 0 and gb > 0  # Here the rotation cost really has rank two.
    N = 256**2*AA*bb+16**2*aa*BB+2*256*16*aA*bB
    scalar = 128*blocktrace(Y2,0)*blocktrace(Y,2)+8*blocktrace(Y,0)*blocktrace(Y2,2)
    nuclear = (I(N)+8192*I(ga*gb).sqrt()).sqrt()
    Ustar = (scalar+2*nuclear)/T
    Useparate = (scalar+512*I(AA*bb).sqrt()+32*I(aa*BB).sqrt())/T
    assert (Useparate-Ustar).lo > 0
    Fstar = gamma*(1+4095*q-Ustar)-alpha*(k+H)
    Fseparate = gamma*(1+4095*q-Useparate)-alpha*(k+H)
    assert Fstar.lo > SCALE*Q(1,40000)
    assert Fstar.hi < SCALE*Q(27,10**6)
    assert (Fstar-Fseparate).lo > SCALE*Q(1,10**6)

    # Polynomial verification retains the literal signed physical jumps.
    ec = exact_root_energy(Y,Y2,Y3,T,16,[(0,2,1),(1,3,1)])
    ew = exact_root_energy(Y,Y2,Y3,T,2,[(0,1,1),(2,3,-1)])
    assert r['Ec'].lo <= ec*SCALE <= r['Ec'].hi
    assert r['Ew'].lo <= ew*SCALE <= r['Ew'].hi
    g = I(ew)-pc['Ew']
    lower = Fstar+theta*ew+(1-theta)*g
    Factual = I(ec)-alpha*(k+H)
    assert (Factual-Fstar).lo > 0
    assert g.lo > 0
    assert lower.lo > SCALE*Q(18,100000)
    assert lower.hi < r['deficit'].lo

    # Regress the DISPROVED global sufficient route on the same actual state.
    _, V = power_root(rho,r['roots'],square_root=True)
    v = sum((V[i][j].r*V[i][j].r+V[i][j].s*V[i][j].s
             for i in range(2) for j in range(2,4)),I(0))
    qi, bi = I(q), I(1-q)
    table, product = [qi-v,v,v,bi-v], [qi*qi,qi*bi,bi*qi,bi*bi]
    assert all(x.lo > 0 for x in table)
    mutual = sum((x*(x/y).log() for x,y in zip(table,product)),I(0))
    m1, m2 = (qi*(qi-v)*(bi-v)).cbrt(), (bi*(qi-v)*(bi-v)).cbrt()
    cc = 1-alpha/gamma*I(Q(4097,4096)).log()
    measured = gamma*(cc-Q(1056,273)*q+256*(qi-m1)+16*(qi-m2))+alpha*mutual
    failed_bound = measured+theta*ew+(1-theta)*g
    assert failed_bound.hi < -SCALE*Q(1,1000)
    assert r['deficit'].lo > SCALE*Q(18,100000)
    assert r['deficit'].hi < SCALE*Q(19,100000)
    hq = -qi*qi.log()-bi*bi.log()
    entropy_slack = hq-mutual-H
    assert entropy_slack.lo > SCALE*Q(16,10000)

    # New §461 occupation box, all eight nested warm restrictions, and the
    # inherited full-rank root box are verified on the common physical input.
    assert Q(3,25000) < q < Q(2724999,50000000)
    assert Q(39,500) < w < Q(149,1000)
    rows = [(Q(1,2000),Q(99,1000),Q(31,250)),
            (Q(1,1000),Q(12,125),Q(127,1000)),
            (Q(1,500),Q(929,10000),Q(131,1000)),
            (Q(1,200),Q(11,125),Q(137,1000)),
            (Q(1,100),Q(21,250),Q(141,1000)),
            (Q(1,50),Q(81,1000),Q(1451,10000)),
            (Q(1,25),Q(157,2000),Q(149,1000)),
            (Q(1),Q(39,500),Q(149,1000))]
    for Qmax, wmin, wmax in rows:
        if q <= Qmax:
            assert wmin < w < wmax
    ev = [I(a,b) for a,b in r['roots']]
    roots = [z.cbrt() for z in ev]
    ratio_r, ratio_c, ratio_u = roots[3]/roots[2], roots[1]/roots[2], roots[0]/roots[1]
    for z, lo, hi in [(ratio_r,Q(49,25),Q(51,25)),
                       (ratio_c,Q(7,100),Q(1,5)),
                       (ratio_u,Q(4,25),Q(41,50))]:
        assert z.lo > lo*SCALE and z.hi < hi*SCALE
    cr = rho[0][2][0]-rho[1][3][0]
    ci = rho[0][2][1]-rho[1][3][1]
    s = (1-I((1-2*q)**2+4*(cr*cr+ci*ci)).sqrt())/2
    z = s-ev[0]-ev[1]
    assert s.lo > max(Q(1,32768),(3*q/4)**3)*SCALE
    assert s.hi < min(Q(23,1000),q)*SCALE
    hs = -s*s.log()-(1-s)*(1-s).log()
    assert (alpha*hs/theta-ew).lo > 0
    assert q < Q(1,25) and z.lo > SCALE*(q-Q(1,4097))**2/100
    loop = xm(xm(xm(Yinteger[0][2],Yinteger[2][1]),Yinteger[1][3]),Yinteger[3][0])
    assert loop[1] != 0

    # Uniform operator-norm tube around the WHOLE complex block-unitary orbit.
    # Raw-root scale is Yinteger/160801, not a normalized density distance.
    eps = Q(1,10**6)
    m, M, Aderivative = Q(7,10), Q(33), Q(13068)
    assert Q(112801,160801)-eps > m
    assert 32+Q(48000,160801)+eps < M
    assert Q(36000) < T < Q(37000)
    Q0 = blocktrace(Y3,0)
    assert (Q0-6534*eps)/(T+13068*eps) > Q(1,100)
    assert (Q0+6534*eps)/(T-13068*eps) < Q(11,1000)
    assert (3*I(M/m).log()).hi < 12*SCALE
    assert I(Q(4097*11,1000)).log().hi < 4*SCALE
    assert I(Q(4097*989,4096*1000)).log().lo > -4*SCALE
    Lipschitz = gamma*(4096+256+16)*Aderivative+Q(253,1000)*16*Aderivative
    assert alpha.hi < SCALE*Q(253,1000)
    assert Lipschitz < 85000
    tube_margin = T/Q(40000)-85000*eps-(T+13068*eps)/50000
    assert tube_margin > 0

    intervals = {'cold_orbit_minimum_F':Fstar,
                 'separately_rearranged_F':Fseparate,
                 'original_cold_remainder_at_seed':Factual,
                 'joint_directed_cold_trace_maximum':Ustar,
                 'separate_directed_trace_upper_bound':Useparate,
                 'true_cold_pinching_entropy':H,
                 'binary_cold_Gibbs_entropy':k,
                 'actual_signed_warm_gain':g,
                 'full_signed_conditional_bound_at_seed':lower,
                 'actual_original_deficit_at_seed':r['deficit'],
                 'failed_measured_full_warm_signed_bound':failed_bound,
                 'measured_entropy_loss_over_true_entropy':entropy_slack,
                 'physical_cold_marginal_least_eigenvalue':s,
                 'true_marginal_displacement_s_minus_L':z,
                 'joint_root_ratio_r':ratio_r,'joint_root_ratio_c':ratio_c,
                 'joint_low_root_ratio_u':ratio_u}
    report = {
        'status':'PASS_EXACT_COMPLEX_COLD_BLOCK_ORBIT_AND_TUBE_EXCLUSION',
        'fixed_theory_revision':'22967a32c7237606910e58d86f7d4eba12d104c0',
        'basis':'cold-first 00,01,10,11',
        'jumps':{'cold':'E02+E13','warm':'E01-E23'},
        'seed':'Theory (460.5), root scaled by 1/160801',
        'physical_density_rank':4,'rotation_cost_rank':2,
        'orbit':'rho_U=U Y^3 U*/Tr(Y^3), U=diag(U0,U1), arbitrary U0,U1 in U(2)',
        'orbit_bound':'Delta(rho_U)>1/40000+(71/156)Ew(rho_U)+(85/156)g(rho_U)',
        'tube_condition':'X=X*, inf_U ||X-U(Yinteger/160801)U*||op<=1/1000000',
        'tube_bound':'Delta(X^3/Tr(X^3))>1/50000+(71/156)Ew+(85/156)g',
        'original_global_conjecture_resolved':False,
        'negative_actual_deficit_verified':False,
        'normalization_transfer':'original homogeneous deficit is Tr(X^3) times Delta',
        'q':str(q),'w_at_seed':str(w),'raw_root_cubic_mass':str(T),
        'exact_primary_energies':{'cold':str(ec),'warm':str(ew)},
        'nonreal_diagonal_rephasing_cycle_imaginary':str(loop[1]),
        'gram_determinants':{'a':str(ga),'b':str(gb)},
        'rotation_frobenius_squared':str(N),'rotation_scalar_cost':str(scalar),
        'intervals':{name:x.coarse() for name,x in intervals.items()},
        'tube_constants':{'epsilon':str(eps),'spectral_lower':str(m),
                          'spectral_upper':str(M),'cube_trace_norm_derivative':str(Aderivative),
                          'cold_remainder_Lipschitz_upper':'85000',
                          'proved_derivative_upper':str(Lipschitz),
                          'raw_tube_margin':str(tube_margin)},
        'eigenvalue_enclosures_ascending':{
            name:[[str(a),str(b)] for a,b in data['roots']]
            for name,data in [('rho',r),('cold_pinch',pc)]},
        'characteristic_polynomials_ascending':{
            'rho':r['characteristic'],'cold_pinch':pc['characteristic']},
        'interval_scale':SCALE,'logarithm_terms':90,'sturm_extra_bisections':195,
        'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'arithmetic_sha256':ARITHMETIC_SHA256,
        'validation_scope':'Exact arithmetic plus analytic proof; no builds, Lean, kernel, independent review, or official acceptance.'
    }
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()
