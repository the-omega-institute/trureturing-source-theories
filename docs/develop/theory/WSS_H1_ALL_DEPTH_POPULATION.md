# Complete actual h=1 literal pure Y population at EVERY depth (p≥7)

Source-first protected all-first-departure formula, through-χ-wrap and complete elementary-tail theorem, #1865 actual high-exponent class2 structure and arithmetic, prior h1 maximum-depth/marginal/all-exponents censuses, #1892 actual class3 stages and absolute χ-wrap barrier. Here remove pinned-A restriction at intermediate class2 depths and combine exact row/field counts into the full h1 population. Benign conditional local arithmetic only.

## Statement and notation

Fix actual prescribed golden F_a,D=r=1,e=1,b=B0≠0,p≥7,q=p−1,s=a−1≥1; a marked literal pure Y first nonabelian departure of type h=1 at n0=tq+3,t≥1. Here n=d−1 lower-chain depth. Put
  ρ=tq+2, n_s=(t+1)q+2, n_f=2tq+3, n_*=n_f+1, n_cap=(2t+1)q,
  r=(q−4)/2, U=t(q−1)+q+2, H=(p−1)p^U.
Let T(n) be the total actual embedded fields over the prescribed base at depth n having exactly this first departure t,h=1, summing all normalized parameters. Zero for n<n0 or n>n_cap. The following gives every intervening depth, including branches that will not reach maximal cap.

**Elementary interval n0≤n≤n_s (prior results restated).**
E0=(p−1)p^[t(q−1)+3+min(s,t)], κ=q−3. For k=n−n0, 0≤k≤κ,
 T(n)=E0 p^[k+floor(k/2)+1_{k=κ and s≥t+1}].
At k=κ+1 (early χ) and k=κ+2 (early χ²=n_s), T(n)=p T(n0+κ).

**High-exponent class2 interval n_s≤n<n_f.**
Define P(n) as stage exponent measured from n_s: let m=n−n_s, C=floor(m/q), R=m mod q; P(n)=C(3q/2−1)+sum of first R entries of the cyclic list for residues 3,4,...,q,1,2, where e_j=2 at odd 3≤j≤q−1, e_j=1 at even 4≤j≤q−2, e_q=2, e_1=1, e_2=0. Thus P(n_s)=0 and P(n_f)=(t−1)(3q/2−1)+2.
Write L=ceil((n−ρ)/q), d(n)=max(0,floor(n/q)−t−s), H'=max(1,t+2−s). If s≥2 set Lmin=max(L,H',floor(n/q)−s+1), and S(n)=p^(t+1−Lmin)−p when Lmin<t, else0. Then:
 - for s≥2 and n<(t+s)q,
    T(n)=H p^[P(n)+r] S(n) + H p^[P(n)+r+1];
 - for s≥2 and n≥(t+s)q,
    T(n)=H p^[P(n)+r] S(n) + H p^[P(n)+r−d(n)];
 - for s=1,
    T(n)=H p^[P(n)+r−d(n)].
At last class2 n=n_f,
 T(n_f)=H p^[P(n_f)+r] if s≥t+1,
 T(n_f)=H p^[P(n_f)+r−1−(t−s)] if s≤t.
These formulas overlap the elementary formula at n_s identically.

**Class3 interval.**
Define baseline exponent B=t(5q/2−2)+4 if s≥t+1, and B=t(5q/2−3)+s+3 if s≤t.
 T(n_*)=(p−1)p^B.
For k=1,...,r, odd depth n_o=2tq+2k+3 has
 T(n_o)=2(p−1)p^[B+2k−1],
and next even nontrivial depth n_e=2tq+2k+4 (k<r) has
 T(n_e)=(p−1)p^[B+2k].
When s≤t only k<r odd and even have this formula; T(n_o(r))=T(n_e(r))=0. When s=t+1, odd k=r valid, even final n_cap zero. When s≥t+2 final even n_cap has T=(p−1)p^[B+2r+1]. For p7 r=1, empty k<r range and n_* only class3 in s≤t case. This is a complete conditional census for every h1 depth for every natural t,s, not higher h or mixed lower paths.

## 1. Actual elementary starting data and per-presentation weight

From protected first-departure theorem: scalar residue A on metabelian quotient C/W of length ρ is modulo p^(t+1), A≡1 mod p^max(1,t+1−s). Per A,J, where J≠0, first departure actual embedded field count p^[t(q−1)+3]. Elementary continuation has r freely chosen even coefficients K2,...,K_(q−4) (K0=K1=J, odd forced); at shallow χ, Kχ=K_(q−2)=−Σ_(l=0..q−3)K_l. This affine row function is surjective onto Fp for fixed J and all but last free coefficient: last even index q−4=2r and adjacent odd coefficient K_(q−3)=(r+1)K_(q−4)+linear earlier term by alternating triangular equation; thus coefficient of last free in sum is r+2=(p−1)/2 nonzero. In particular fixing Kχ gives exactly p^(r−1) row choices.

At n_s, admissible A/rows:
 - s≥2: a0=min(v_p(A−1),t+1) must ≥H'=max(1,t+2−s) (shallow trivial scalar bound); all p^r free rows independent of A.
 - s=1: shallow special scalar condition A=1+p^t a with a=(-1)^(t+1)Σ K=(-1)^t Kχ, so a0≥t and E=(-1)^t a=Kχ. Each E∈Fp has p^(r−1) rows.
For every fixed A,J,row satisfying these, actual n_s field count p^U: first departure p^[t(q−1)+3], fixed-row elementary κ steps p each plus shallow trivial p B choices, following χ net p by B selection/α freedom, χ² net1 by S selection. Any higher α scalar digit at shallow χ acts trivially on quotient R/W and is included in this count, not a new independent A residue. Actual local arithmetic and this uniform weight already proved; no assumptions of distribution of arbitrary unmarked fields. This gives starting count H times number A/row choices for each J.

## 2. All high-exponent actual brackets/α without pinning A prematurely

Prior high-exponent census proof §§1–2: throughout n_s<n≤n_f, every current actual C class2 additive cyclotomic R; W=π^ρR central,W²=0; all normalized bracket lifts given by integral exterior free blocks, p choices precisely odd nonχ residues, unique otherwise, with norm pair zero and true lower filtration. That construction and proof does not require pinned scalar. Fix any actual preceding A on R/W, integer representative mod p^(t+1), choose A=1 for residue A=1 (so v_p treated infinite where actual formula uses valuation). α=A+F with protected recurrence determined by u=F(b), and Lie preservation iff F|W=(A²−A)I.

For n_s<n<n_f, W width w=n−ρ≤tq, W⊂p^t R, p^tW=0; hence F(W)=0 for every recurrence lift, so necessary/sufficient scalar condition exactly A−1 kills W:
 a0≥ceil(w/q)=L.
For n=n_f with W width tq+1, prior exact leading F(w0)=(-1)^t J p^t w0 forces A≡1+(-1)^t Jp^t mod p^(t+1), equivalently E=J with valuation t. This is necessary/sufficient Lie preservation at final, and no additional bracket condition there. At each eligible step tame averaging α unique unless χ, then p, and actual N with norm, y^p S (S0 except χ) and τ as prior. Thus ONLY x carry remains. Actual brackets/α and their multiplicities are independent of s except scalar condition and prior eligibility.

## 3. Small scalar valuation a0<t: exact earlier truncation

This can occur only s≥2 by initial data. Let cutoff n_a=(a0+s)q. Since a0≥H', a0+s≥t+2, so n_a>n_s. For n<n_a and n<n_f satisfying scalar condition, every x carry lifts with usual multiplicity. Verify:
 v_p(A^m−1)=a0+s (LTE), hence α^m scalar identity in this depth; its exact F correction has degree≥ρ+qs=(t+s)q+2>n_a. The y-prefix N_m(A)b+M_m(A)u simplifies N because latter vanishes in this depth. Put B_*=-N/π, with vπ(B_*)=qs−1 and B_*=p^(s−1) times a unit times B1=-p/π (leading b_(q−1)). The protected elementary row implies B(B_*,R)⊂π^((t+s)q)R, zero at n≤n_a. Its self-bracket B(B_*,βB_*) has even higher order≥(t+2s)q, zero. Thus πB=−N gives all y-prefix candidates B=B_*+top, all radical at this depth, with full α^m=InnB. Actual tame-stable affine B choices one except trivial p; prior selection at next χ and S0 at χ² follows same argument earlier (only one prior affine B choice compatible when old trivial).

Check αB fixed: scalar (A−1)B_* degree exactly (a0+s)q−1; F(B_*) starts at (t+s)q−1 by early F(b_(q−1)) leading grade q−3 w0, higher pR deeper, see previous all-exponents proof. Thus αB−B=0 at n<n_a, but at n=n_a (trivial top) scalar leading nonzero and F contribution deeper, so impossible regardless bracket. If scalar condition already failed earlier, that is earlier termination; otherwise this exact power obstruction is terminal. No lineage with a0<t can reach n_f (final A pin). At any endpoint n<n_f therefore exact eligibility
 a0≥L, n<q(a0+s), and A initially allowed H',
 equivalent a0≥Lmin in statement. Each A with exact valuation a0<t has (p−1)p^(t−a0) residues; sum from Lmin to t−1 equals p^(t+1−Lmin)−p if Lmin<t, else0. All p^r early rows allowed, no reduced carry tests. Once eligible every intermediate earlier eligible (L increases and scalar cutoff monotone), ordinary stage factors P(n). This proves S(n) term, not merely a candidate upper bound.

## 4. High scalar a0≥t: generalized exact delayed tests

Now write A=1+p^t a modulo p^(t+1), E=(-1)^t a∈Fp, including E0 when A=1. All scalar conditions n<n_f automatic. The earlier pinned-A all-exponents carry proof extends unchanged except replace leading scalar digit J by E in first D1 test. Spell out why the entire recurrence survives:
- N=N_m(A), M exact sums, val≥s, N≡p^s mod p^(s+1), A−1 val≥t (or 0 scalar). B_*=-N/π. For any actual bracket, inner y-prefix equation solved by B=B_*+Δ with πΔ=−M u−B(B_*,βB_*)/2, Δ chosen degree≥ρ+qs−1 (zero if truncates), all other choices add top. Since W central and α|W=A², αΔ−Δ=0 (degree≥(2t+s)q+1>n_f) even if A not pinned. Thus same exact αB fixedness reduction p^(s−1)L' D1, L'=N/p^s unit, D1=(A−1)B1+F(B1).
- Identity π(αB_*−B_*)=−[α^m b−b−B(B_*,b)] follows protected recurrence with all extra terms killed by same val t bounds (A=1 gives scalar differences zero). Every nonχ power relation automatic from actual previous and tame; χ power on b follows from previous trivial B fixed by identity, y solved by prefix; hence no new χ constraint. B tame choices/trivial and subsequent χ B selection, S0 χ² selection exactly same as all-exponents proof. No assumption current A^m identity at active high depths, explicit prefix solves full nonmetabelian power.
- D1 leading degree (t+1)q−1 with coefficient E−Kχ, using earlier F(b_(q−1)) row sum =−Kχ. Thus no actual trivial test before n_a=(t+s)q. First active trivial requires Kχ=E, test at reduced depth (t+1)q. For s1 already imposed at elementary n_s; for s≥2 only imposed when actual endpoint reaches n_a. At each later active trivial n=j q, exact reduced depth n'=(j−s+1)q test D1=0 modulo π^n'. Latest earlier odd bracket digit at n'−1 determines top variation q/2 δJ' ≠0 by earlier two-line difference proof, whose dependence on A only modulo p (A≡1) and lower filtration, unchanged. Thus exactly one of p choices satisfies each subsequent test, all lower digits already zero by earlier actual extension (same delayed-induction argument). No future reduced restriction imposed on a shorter endpoint: only tests whose actual depths have been reached. Distinct ordered reduced parameters, independent of later B/S/field multiplicities. The number of such later tests through n is d(n)=max(0,floor(n/q)−t−s). Their effect divides exact unrestricted stage count by p^d. This is a count of true descendants, not a selection based on a future cap.

The proof gives necessity and sufficiency per actual starting n_s field and the stated exact stage multiplicity P(n)−d, under its appropriate initial Kχ condition. Specifically for s≥2 before n_a all p possible E with all p^r rows, after n_a each E has p^(r−1) rows with Kχ=E. For s1 the initial condition already ties E=Kχ, each E p^(r−1), all endpoints n≥n_s at/after first test. Multiply by H per A,J,row, sum E p choices; obtain high-A terms in formulas. At n_f E=J only, so if s≥t+1 there was no active actual trivial test (n_f<(t+s)q), all p^r rows; if s≤t select Kχ=J and p^(r−1) rows with d=t−s later tests. Hence stated T(n_f). Actual n_f bracket lift p choices already accounted as final top3 in P(n_f).

## 5. Exact stage multiplicities and full class3 census

To justify partial exponent P(n), per normalized actual eligible starting residue2 field: odd nonχ p bracket choices×p actual embedded fields; even nontrivial p fields; trivial p B choices×p fields; χ selects exactly one previous B carry (equal torsor multiplicities each), α p choices, unique S per preceding actual field, p embedded fields, so net p; χ² S0 selection 1/p via actual twist distribution and p fields, net1. This is protected arithmetic applied to each fixed normalized prior sequence, including prospective delayed tests independent of B/S field multiplicity (the proof in all-exponents note). If endpoint stops before selection, keep entire previous B or S population, hence partial exponent listed, not a full-cycle approximation. Full cycle sum 3q/2−1.

At n_f each actual field has exactly p embedded first-class3 descendants (one normalized group), established #1879. Substituting P(n_f) and r=(q−4)/2 into formulas gives baseline count (p−1)p^B. For each fixed early row, class3 post-baseline factor through odd k is p^(3k−1), through nontrivial even k p^(3k), final even p^(3r+1), from reviewed #1892. Row eligibility:
 - s≥t+1: r free even coefficients unrestricted initially; at odd k, previous k−1 fixed J and current in {0,J}, leaves r−k free, giving 2p^(r−k) rows vs baseline p^r; at even k<r exactly p^(r−k), final even k=r requires s≥t+2 and all J.
 - s≤t: initial relation Kχ=J, row count p^(r−1). At odd k<r, previous k−1 fixed J, current two choices, remaining free coefficients include last with nonzero Kχ slope, so 2p^(r−k−1) rows; even k<r p^(r−k−1). At final odd k=r prior rows all but last fixed J and Kχ=J forces last K=-3J, neither 0 nor J; no such continuation. High-exponent delayed-test multiplier p^{-(t−s)} independent of selected early row satisfying Kχ=J by its affine count proof. Thus multiply post-baseline stage factors by indicated row count ratios, giving all class3 formulas in statement. In particular previous deepest-depth counts recovered exactly.

All prior elementary formulas and new high/class3 formulas match at shared boundaries. The final χ obstruction excludes all n>n_cap. This is complete population for fixed t first departure h1, every s/n and actual prescribed base, including intermediate branches that terminate early; sum across distinct t if desired for total h1 first-departure contributions (characteristic first departure distinguishes). Not full h≥3/mixed classification or unrestricted WSS occurrence, no native Lean claim, no remote edits. Independent audit before deposit.

Exact supplementary replay receipts. `experiments/wss-h1-first-class3-continuation/all-depth-direct-replay.py`7333B SHA256 e44c452be5cd83543f63bed0a3e1e5fc2bdb058d00bc6a42511b4de18dd1fa7a Gitbb93e09cedfb5a7b6b6868181fd1aaab4bab7341, with previous exterior module.py (`jan01-wss-h1-class3-module.py`), actual EXIT0: p7,t3,s3,A=1+7² (a0=2<t) actual class2 powers valid at n26..29, exact nonzero trivial fixedness defect +1 at n30; p7,t2,s1,A=1(E0), Kχ=0 via K2=2J, delayed test at n24 raw defects1,5 with normalized row digits6,5 and exact q/2 slope, selects extra5; actual carries through n26 then exact last-class2 Lie defect6 at n27 (E≠J). PASS panels13, bracket756, Jacobi3672, alpha422, assoc168, power13, top11,literal422. Final failing candidates are not asserted actual groups. `experiments/wss-h1-first-class3-continuation/all-depth-count-replay.py`2389B SHA256 49a3af83e8b4117b411b6d85661ad2819846d83cfc169d57b44b0a09bd09be5b Git414acd3677e1268b863d8d5faf6f3a65ce04a57b ordinary Python EXIT0 p7,11,13,t1..3,s1..t+3. Direct finite row enumeration29899 incl exact χ histogram, independent scalar valuation summation and partial stage list compared with closed formulas 566 high-depth panels,120 class3 row counts,90 boundary interface identities. This validates census arithmetic, not arithmetic field occurrence. Independent review requested.
