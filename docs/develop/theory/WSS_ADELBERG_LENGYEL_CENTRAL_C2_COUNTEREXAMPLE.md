# Adelberg–Lengyel central Stirling 2025 Conjecture 2 — complete counterexample

Primary source: Arnold Adelberg and Tamás Lengyel, “New Results on the 2-Adic Valuation of the Central Stirling Numbers S(2k,k),” published Fibonacci Quarterly 63.2 (2025), pp146–162, DOI https://doi.org/10.1080/00150517.2025.2491983 . The author-uploaded 31 July 2024 preprint, §5 p17, lines1416–1421, explicitly states the conjecture for all h≥5 and odd c≥1, asking for an integer j(c) independent of h such that
ν₂(S(c2^h−2,c2^{h−1}−1))=2h+j(c).
It lists j at c=1,3,...,21 but c is universally quantified. Source https://www.researchgate.net/publication/382731171_NEW_RESULTS_ON_THE_2-ADIC_VALUATION_OF_THE_CENTRAL_STIRLING_NUMBERS_S2K_K . The final DOI landing page confirms publication metadata; the full typeset final contents were not provided by the indexed access. The author preprint statement is unambiguous.

**Negative answer.** Take the same odd c=43 at h=5 and h=6, both inside the stated domain. The exact ordinary second-kind Stirling residues modulo 2^15=32768 are:
- h=5: n=1374, k=687, S(1374,687)≡22528=11·2^11 mod32768, so its valuation is exactly 11. The required j(43)=11−10=1.
- h=6: n=2750, k=1375, S(2750,1375)≡16384=2^14 mod32768, so its valuation is exactly 14. The required j(43)=14−12=2.
One integer j(43) cannot be both 1 and 2. This refutes the entire universal conjecture, not merely a guessed expression for j. No claim about h≥6 or asymptotic stabilization.

Exact independent residue computation is reproducible in three distinct ways. The replay /agent_notes/jan1-lengyel-central-c2-refutation-replay.py uses:
1. Recurrence S(i,j)=jS(i−1,j)+S(i−1,j−1), initialized S(0,0)=1, S(0,j>0)=S(i>0,0)=0; descending j permits in-place exact modular evaluation. 708,297 + 2,836,625 cells.
2. Inclusion-exclusion k!S(n,k)=Σ_{j=1}^k (−1)^{k−j} C(k,j) j^n; with f=k! and v=ν₂(f), evaluate numerator modulo 2^(v+15). The two v values are 680 and 1367; numerator residues divided by 2^v are exactly 30720 and 16384. Divide the remaining odd factorial unit by its modular inverse modulo 32768 to recover the same S residues. No loss of precision because cancellation of 2^v is exact at the larger modulus.
3. Complete homogeneous ordinary generating coefficient S(n,k)=[x^{n−k}]∏_{j=1}^k (1−jx)^−1. Ascending in-place coefficient updates multiply each factor's geometric series exactly modulo 32768. 471,969 +1,890,625 cells.
All three return exactly the two displayed residues; Python EXIT0. This is an exact finite mathematical counterexample, not a floating estimate or a statistical test.

Prior search: DOI, complete title, author names, “Conjecture 2”, “j(c)”, c=43, central Stirling counterexample, arXiv, alphaXiv, aiXiv, Hexagon, IsItSolved, author index/citation searches reveal the author source and adjacent prior results but no matching prior resolution. Org exact DOI issue search returned unrelated #22943 (Peter Bala OEIS central odd divisibility); exact central Stirling/j(c) PR search empty, other numeric issue searches noisy and unrelated; root should independently confirm full recent active PR/development registry. This is distinct from already-delivered 2022 statistical conjecture and from 1994/2025 C1 uniform power-of-two-column result. No absolute worldwide priority guarantee; first-solution candidate only after independent audit and normal merge.
