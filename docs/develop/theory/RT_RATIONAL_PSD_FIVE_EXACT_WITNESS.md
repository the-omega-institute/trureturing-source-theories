# Exact five-by-five field separation: real PSD rank 3, rational PSD rank 4

## Statement
For the integer nonnegative matrix
M =
[1 1 0 0 1
 1 2 0 1 0
 0 0 1 2 2
 0 1 1 1 1
 1 0 1 1 4],
the ordinary real symmetric asymmetric PSD rank is exactly 3, whereas the rational-restricted PSD rank is exactly 4. This is a new 5×5 witness, not a submatrix or relabel of previous protected 6×6 matrix. Neither minimal matrix order nor a new public-problem KPI is asserted.

## Real upper and ordinary-rank lower
Write s=sqrt(2). Use real vectors
u1=(1,0,0), u2=(0,1,0), u3=(1+s,-1-s,1), u4=(0,0,1), u5=(-1,0,1);
v1=(1,1,0), v2=(1,s,1), v3=(0,0,1), v4=(0,1,1), v5=(1,0,-1).
The literal dot matrix is
[1 1 0 0 1
 1 s 0 1 0
 0 0 1 -s s
 0 1 1 1 -1
 -1 0 1 1 -2].
Its entrywise square equals M. Thus A_i=u_i u_i^T, B_j=v_j v_j^T realize M in size3. Every dot square was independently replayed as exact pairs a+b√2 without approximation.

The top-left 4×4 minor has determinant -2 (expand the second-last row after eliminating row2–row1), so rank(M)≥4. Since determinant of full M is zero, ordinary rank is exactly4, though only the lower matters. Any PSD factorization of size≤2 has ordinary matrix rank≤dim S²=3 by vectorization of the trace pairing. Real PSD rank≥3, matching explicit factors.

## Rigidity for every hypothetical rational size3
Assume M_ij=tr(X_i Y_j) with X_i,Y_j∈S³_+(Q). All factors nonzero because every row and column has a positive entry. If tr(UV)=0 for PSD U,V, then UV=0 (since U^1/2 V U^1/2 PSD trace zero; its vanishing implies V^1/2 U^1/2=0). Thus ranges at every zero contact are orthogonal.

Two Y-factors with different column supports in M cannot have their ranges contained in the same one-dimensional subspace: nonzero PSD matrices on a common one-dimensional range are positive scalar multiples, and then their trace columns have identical support. Hence the span of their two ranges has dimension≥2. Exactly the same reasoning applies to X-factors from distinct row supports.

- X1 is orthogonal to ranges of Y3,Y4, since M13=M14=0. Column3 support={3,4,5} and column4 support={2,3,4,5} differ. Therefore X1 has rank≤1 and is nonzero, hence rank1.
- X2 is orthogonal to Y3,Y5; M23=M25=0. Column5 support={1,3,4,5} differs from column3. Hence X2 rank1.
- Y1 is orthogonal to X3,X4; M31=M41=0. Row3 support={3,4,5} and row4 support={2,3,4,5} differ. Hence Y1 rank1.
- Y2 is orthogonal to X3,X5; M32=M52=0. Row5 support={1,3,4,5} differs from row3. Hence Y2 rank1.

Every rational rank-one PSD matrix is α uu^T for a nonzero rational vector u and positive rational α: pick diagonal entry d>0 at i, set u equal to column i, and α=1/d; rank1 makes every entry's 2×2 minor equality give this representation. Therefore four positive corner entries of M have the form α_i β_j (u_i^T v_j)^2 with α_i,β_j positive rational and dot products rational/nonzero. Their cross ratio M11*M22/(M12*M21) must be a rational square since scaling coefficients cancel. But this cross ratio equals 2, a contradiction (rational square root would imply infinite descent in integer parity). Consequently no rational size3 factorization exists; rank_Q≥4.

## Integer PSD size4 upper
Let e1,e2,e3,e4 be standard unit vectors in R⁴, write v² for vv^T. The following are rational (indeed integer) PSD matrices:
A1=e1²;
A2=e2²+e3²;
A3=(e1−e2)²+(e4−e3)²;
A4=e4²;
A5=(e4−e1)²;
B1=(e1+e2)²;
B2=(e1+e2+e3+e4)²;
B3=e4²;
B4=(e2+e4)²;
B5=(e1−e4)².
Trace products of rank-one summands are literal squared dot products. Direct expansion gives all 25 M entries; the replay checks both ordinary matrix multiplication traces and independent sum-of-dot-squares contractions. Thus rational rank≤4; the preceding obstruction proves equality.

## Evidence and priority
Core source archive donor: protected #2079 (prior 6×6 real3/rational-separation lower) / #4707, #2084 / #4711 (real-rank≤2 rational equality), and prior exact size4 completion notes for that 6×6 witness. This five-by-five construction came from solving exact shared zero contacts in a different support pattern, not extracting any previous result. Real dot matrix uses a single irrational sqrt2 with all visible squares integral. Standard library direct replay `experiments/rational-psd-five-exact/replay.py` EXIT 0: 25 exact real Q(√2) Gram squares, 25 literal integer PSD traces, 25 independent dot traces, 25 rank4 minors, four rank-forcing zero-contact patterns, nonsquare ratio.
Primary historical reference Fawzi–Gouveia–Robinson arXiv:1404.4864 and ORL 44 (2016) 59–60; 2015 survey arXiv:1407.4095 §2.2 identifies original 8×6 example. Searches exact rational-restricted PSD rank / minimum size / rank3 returned no smaller competing primary construction, but this bounded screen is not sufficient for historical first priority. A 4×5 or 4×4 example remains open here; no general lower on order. Within the specific strategy forcing rank1 by two independent zero contacts, a rectangular 4-row positive 2×2 cross-ratio cannot have both column corners forced: each would be annihilated by both remaining rows, so their rank-one ranges would coincide. This is only an obstruction to that gadget, not a general minimum-size theorem.
Independent review and untouched replay passed; prior #2079 6×6 support-submatrix and permutation checks found zero alignments. No global-first or minimum-order claim.
