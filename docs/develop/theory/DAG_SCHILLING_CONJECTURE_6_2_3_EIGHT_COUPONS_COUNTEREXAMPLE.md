# Counterexample to Schilling's 2020 triple-package conjecture, n=3k+2

## Exact source and scope

Judith Schilling, *Untersuchungen zur Asymptotik und zum Erwartungswert im verallgemeinerten Coupon-Collector-Problem*, PhD thesis, Karlsruhe Institute of Technology (doctoral examination 11 March 2020), printed p.73, §6.2.3, Conjecture 6.2.3 (Vermutung 6.2.3), public primary PDF https://d-nb.info/1207392987/34 (PDF page 80, zero-based). The conjecture asserts that for n=3k+2 and s=3 there is a unique α* and the global expected-completion-time minimizers are precisely the relabelings of her defined D^(α*)_{n,3}. The support definition immediately before the conjecture has probability α for each triple {1,2,j}, j=3,...,n, and β for each of k disjoint triples partitioning labels 3,...,n, with β=(1−(n−2)α)/k. At n=8,k=2 this is exactly the family studied below.

We refute the **existence of any globally minimizing point in that family** at n=8. Therefore the full conjecture is false, without needing to address its uniqueness clause. No claim about the actual global minimizer or its optimum value. This is distinct from Conjecture 6.2.2 (n=3k+4) and from both seven-coupon simultaneous-comparison questions of Zderzhikov and Shabanov (2026) §8, including the already solved three-missing question #47399.

## Probability identity

Let p be a distribution on three-element subsets of [8] with each label hit with positive probability. Define h(S)=Σ_{D:D∩S≠∅} p(D), for nonempty S⊆[8]. The waiting time T until every label occurs has tail P(T>r)=Σ_{∅≠S⊆[8]} (−1)^(|S|+1)(1−h(S))^r for r≥0, by inclusion-exclusion over absent labels after r i.i.d. rounds. Because h(S)>0 all geometric series converge; the finite sum interchanges with the tail sum, giving

E_p T = Σ_{∅≠S⊆[8]} (−1)^(|S|+1)/h(S).

Relabeling the distribution preserves this expression. If an individual label has zero hit probability then E_p T=∞ directly.

## Entire claimed family has expected time > 27/5

Write x=α, b=(1−6x)/2. Canonical support consists of six triples {1,2,j}, j=3,...,8, each of probability x, and triples {3,4,5}, {6,7,8}, each of probability b. Nonnegative probabilities and their sum imply 0≤x≤1/6, and every x in this interval gives a normalized distribution. At x=0 labels 1,2 never occur, so expected time is infinite. At 0<x≤1/6 all coupons have positive hit probability, including the b=0 endpoint.

For a missing-set subset S let a=|S∩{3,4,5}|, c=|S∩{6,7,8}|, d=1_{a>0}+1_{c>0}, and w=(-1)^(a+c) C(3,a)C(3,c). The three nonempty selections from hub labels {1,2} have total inclusion-exclusion coefficient +w and identical hit probability 6x+d b. With neither hub selected, and a+c>0, the coefficient is −w and hit probability (a+c)x+d b. Hence directly

E_can(x)=Σ_{a,c=0}^3 w/(6x+d b) − Σ_{0≤a,c≤3,a+c>0} w/((a+c)x+d b).

All denominators positive for 0<x≤1/6. Combining fractions gives E_can(x)=N(x)/D(x), where

N=3456x^6−6408x^5+2280x^4−1064x^3+227x^2−4x+1,
D=6x(x−1)(2x−1)(3x−1)(4x−1)(6x+1).

For 0<x≤1/6 all four factors x−1,2x−1,3x−1,4x−1 are strictly negative, so D>0. To prove E_can>27/5 it suffices to show P=5N−27D>0 on [0,1/6]. Explicitly,

P=5−182x+1783x^2−1270x^3−14520x^4+12672x^5−6048x^6.

A finite exact Bernstein positivity certificate suffices, not a numerical minimization. For each interval [a,b]=[i/36,(i+1)/36], i=0,...,5, substitute x=a+(b−a)t, 0≤t≤1. If P(x)=Σ_{j=0}^6 p_j x^j, the new power coefficients are q_j=Σ_{h=j}^6 p_h C(h,j) a^(h−j)(b−a)^j. The Bernstein coefficients of degree 6 are b_k=Σ_{j=0}^k q_j C(k,j)/C(6,j), with P(a+(b−a)t)=Σ_{k=0}^6 b_k C(6,k)t^k(1−t)^(6−k). The basis functions are nonnegative on [0,1] and sum to 1.

The exact MINIMUM of the seven coefficients on each of the six intervals, in increasing order, is:
3236345/2519424,
835/19683,
6037/314928,
955/1152,
59800/19683,
14921105/2519424.
Every minimum is strictly positive. Thus P>0 on the entire closed interval, and E_can(x)>27/5 for every admissible positive x, while x=0 gives ∞.

## Explicit superior distribution

Choose the literal triples and probabilities:
123: 17/50;
456: 3/10;
478: 3/25;
578: 3/25;
678: 3/25.
(Here concatenated digits denote 3 distinct labels.) All other 51 triples have zero probability. These positive weights sum to 1 and every label occurs in at least one positive atom. The same exact inclusion-exclusion identity over the 255 nonempty subsets gives

E_candidate = 2390335/447678,
27/5 − E_candidate = 135631/2238390 >0.

Therefore this single admissible rational law has strictly smaller expected time than every family member and every relabeling. This establishes the counterexample for every allowed α including boundary points.

## Reproducible evidence

Companion dec30-schilling8-6-2-3-counterexample-replay.py, 1844 bytes; exact local file SHA256 2eed7ab1b4f6bef918c341ff525c939035639dbb63f4dab116fd825dd2fa6cc3; Git blob 40a23a66f92e6e87f53fa0e34fa905abb9a9a4b8. Actual Python/SymPy replay EXIT0: all 255 literal canonical masks, symbolic rational identity N/D, 42 exact rational Bernstein coefficients/minima, all 255 competitor masks and exact strict difference. No numerical optimization is a proof premise; no Lean kernel claim yet.

## Prior-art review, bounded through 30 December 2026

Read primary Schilling thesis title, author, exact conjecture and preceding distribution definition. Searches by exact German and English conjecture number, author plus eight coupons/three-subsets, n=3k+2, package distribution, generalized coupon collector variants. The nearest new primary works:
- Berend–Sher, arXiv:2509.17201 (v1 2025, v2 2026), *On a Conjecture of Schilling Regarding the Coupon Collector's Problem*, published Stochastic Models (2026), DOI 10.1080/15326349.2026.2671340, addresses the different claim that uniform over all size-s packages is not optimal except s=n−1; not conjecture 6.2.3's particular nonuniform eight-label family.
- Zderzhikov–Shabanov arXiv:2611.38970v1 (28 Nov 2026) solves divisible draws and s=2; §8 discusses Schilling 6.2.2 for n=7, not 6.2.3 for n=8.
- Schilling's 2021 IPL paper DOI 10.1016/j.ipl.2021.106112 concerns uniform-distribution conjectures, not a proof or disproof of the 6.2.3 family.
- Direct current AIRR catalogue https://airr.science/ text search found neither Schilling nor coupon collector, and site-limited queries for them and MathDB queries returned no matching record. (This matters since another candidate parity binomial edge ideal conjecture did have a discovered AIRR solution.)
- GitHub connected live default branch search across trureturing, source-theories, books, research: CouponEight and CouponTriple no results; issue/PR indexing search for 6.2.3 Schilling, Schilling eight coupon, Schilling 3k+2 no matches. Schilling code query returned homonym citations, no actual conjecture. Existing seven-coupon #47399 is distinctly three missing. Live code search indicated trureturing b7b7b5ae73fedbba47e8cc252062c56714b3ce7c, source-theories 17f3b71ec4256e49f6b04d4314fbb272ad0ac09d and books 9fc7485bc2a5962ba568e06b99f49cf7f13354d0.
No prior solution was found in these bounded searches. This is not logically exhaustive proof of worldwide priority. An independent primary-source and mathematical review reproduced the literal inclusion-exclusion and 42 strict exact coefficients; it found no earlier settlement in its targeted search. Scholarly worldwide priority remains bounded by the searches.
