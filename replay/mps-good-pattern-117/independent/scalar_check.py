#!/usr/bin/env python3
"""Exact/interval checks of the analytic comparisons and continuous transfer."""
import json
import os
from pathlib import Path
from fractions import Fraction as F
from flint import arb, ctx
ctx.prec, ctx.threads = 512, 1
ROOT = Path(__file__).resolve().parent
REPO = Path(os.environ.get('THEORY_SOURCE_REPO','/Users/macstudio/omega/trureturing-source-theories'))


def ab(f):
    return arb(f.numerator)/f.denominator


def main():
    pc = F(3098986675611904,77883695068359375)
    cx, tau = F(13814,13819), F(1,100)
    curvature = (pc-tau)**2/(14*pc*(1-pc))
    assert 0 < tau < pc < F(1,2)
    assert curvature == F(86129515937358619480152030724081,51913526526096735690020246862831616)
    assert 2*curvature > F(331819,10**8) > F(158,3110321)
    t, p = ab(tau), ab(pc)
    entropy = t*(t/p).log()+(1-t)*((1-t)/(1-p)).log()
    assert entropy/7 > ab(curvature)
    beta = arb(7891499)/223466851793111
    g = -ab(tau)/7*(1-beta).log()
    assert g < arb(2)/49375
    T = 600000
    p_lo, p_hi = (-arb(T)*158/3110321).exp(), (-arb(T)*2/49375).exp()
    a, b = arb(3)/10**11, arb(2)/10**9
    u = arb(T)**(-arb(3)/2)
    assert arb(2)**(-44) < p_lo < p_hi < a < b < u
    bad = (-arb(T)/49375-(T//7)*entropy).exp()/ab(cx)
    assert bad < arb('7.110e-618')
    original = json.loads((REPO/'replay/mps-finite-original-116/author/check-result.json').read_text())['original_even_closed']
    scores = original['wiener_samples']
    max_bound = arb(0)
    for left,right in zip(scores,scores[1:]):
        ratio = arb(2)**(right['m']-left['m'])
        bound = (ratio*arb(left['upper'])*arb(right['upper'])).sqrt()
        if bound > max_bound:
            max_bound = bound
    assert max_bound.overlaps(arb(original['continuous_wiener_upper']))
    assert max_bound < arb('3.543e-15') < p_lo/5
    good_upper = 2*max_bound+2*bad**2/p_lo
    assert good_upper < arb('7.087e-15')
    lower_at_b = arb('1e-54')*b/(2*b)**2
    assert lower_at_b == arb('1.25e-46') or (lower_at_b-arb('1.25e-46')).contains(0)

    # Supplement the conditional large-T proof by explicit safe constants.
    # For |theta-phi|<=T^(-1/2), G >= exp(-1/(5184T)) S.
    # Unsigned closed kernel >= (8/75)*exp(-1/5184).
    # Even kernel >= unsigned/64 - parity_error, hence eventually >=1/1200.
    # The null even-orientation kernel contains half of that self kernel.
    threshold = 2000000
    gamma = arb(917)/17910000
    par = arb(79)/216*(arb(125)/128)**((threshold-3)//4)
    even_local = arb(1)/600*(-arb(1)/5184).exp()-par
    assert even_local > arb(1)/1200
    # A_full e0 >= 1/(2400*pi*sqrt(T)); C has a stronger bound.
    full_lower = 1/(2400*arb.pi()*arb(threshold).sqrt())
    tau_star = 2*(arb(200)/199)**9*(-gamma*threshold).exp()
    deletion_loss = 2*arb(threshold+1).sqrt()*tau_star.sqrt()
    # Both central dimensions are <= T/4500+3.
    low_loss = (arb(threshold)/4500+3).sqrt()*arb(threshold)**(-arb(3)/2)
    assert deletion_loss+low_loss < full_lower
    # Each ratio to full_lower decreases for T>=threshold: low_loss follows
    # sqrt(T/4500+3)/T; the deletion ratio follows sqrt(T(T+1))*exp(-gamma*T/2).
    assert 1/arb(threshold)+1/arb(threshold+1) < gamma
    margins = {
        'threshold_even_T':threshold,
        'near_diagonal_even_kernel_lower':str(even_local),
        'null_full_constant_column_lower':str(full_lower),
        'central_deletion_pointwise_loss_upper':str(deletion_loss.upper()),
        'high_cut_pointwise_loss_upper':str(low_loss.upper()),
        'positive_high_witness_uniform_margin_at_threshold':str(full_lower-deletion_loss-low_loss),
        'scope':'High-space positive test only for every even T>=2000000; low/low nonzero support at those T is unproved.'
    }
    result = {
        'status':'PASS',
        'entropy_curvature_exact':str(curvature), 'entropy_per7':str(entropy/7),
        'double_curvature':str(2*ab(curvature)), 'good_angle_rate_g':str(g),
        'p_interval':[str(p_lo),str(p_hi)],'u':str(u),
        'bad_source_upper':str(bad.upper()),
        'scales_used':[s['m'] for s in scores],
        'all_scale_original_source_upper':str(max_bound.upper()),
        'all_scale_good_source_upper':str(good_upper.upper()),
        'source_lower_at_t_b':str(lower_at_b),
        'conditional_large_T_positive_test':margins,
        'scope':'All-scale interpolation is reconstructed from the prior enclosures; these scalars are not a new replay of all prior matrix inverses.'
    }
    (ROOT/'scalar-result.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
