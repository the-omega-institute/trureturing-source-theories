# Uniform multiplicative windows of non-WSS primes (corollary, not additional solve)

From the same prior #2094 θ=25/36 q-kernel bound, G−B=47117/15552, for every fixed 0<a<b,
 liminf_{L→∞ legal} (1/L)∑_{aL≤p≤bL,p∉W} q(p/L)logp
 ≥ ∫_a^b q(x)dx−(G−B),
because PNT gives the full-prime weighted integral and summation over W in that window is bounded above by the full W sum. Let M_q=max_{[a,b]}q>0. When the right side Δ is positive,
 liminf_{L→∞ legal} [# {p∈[aL,bL],p∉W} / # {p∈[aL,bL]}] ≥ Δ/[M_q(b−a)].
Indeed q≤M_q, log p=log L+O_{a,b}(1), and the prime count in a fixed positive multiplicative interval is (b−a)L/log L·(1+o(1)) by PNT. To obtain arbitrary X→∞ with window [X,(b/a)X], round L=X/a to nearest multiple36; endpoints differ by bounded absolute constants, so count difference O(1) negligible. For θ25/36 the exact source PL replay gives M_q=31/54 on each window:
- [a,b]=[5/2,25/2], dilation5: Δ=133/15552; local lower density 133/89280>0.00148 (0.148%).
- [2,12], dilation6: Δ=9953/77760; local lower density 9953/446400>0.02229 (2.229%).
- [2,14], dilation7: Δ=20321/77760; local lower density 20321/535680>0.03793 (3.793%).

Consequently every sufficiently large [X,5X] contains a non-WSS prime, and in fact positive asymptotic relative lower density over this sliding window. This is a useful explicit local consequence of the determinant q inequality, not the main multiscale density innovation and not a separately counted open problem. Exact check is in the companion experiment’s `window_replay.py`, reusing the protected #4756 actual replay.py (blob e75030d4a7bc5d32d802f916f3394b0492ece2f7) without copying prior arithmetic. Independent analytical audit and literal donor replay passed.
