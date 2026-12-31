# Exact radical alternative container packing addendum (2021 counterexample)
The alternative from §2 of /agent_notes/jan01-kallrath-2021-container-disjoint-counterexample-proof.md can be made explicitly algebraic, with pairwise feasibility for the precise range 2≤b≤5/2 (b=2+ε), not just a continuity statement. This does not change the separate global near-equal perimeter minimizer localization threshold in the main proof.

Let q=√(b²−1), b∈[2,5/2]. Six actual centers, disk radii respectively (b−1,1,b−1,1,1,1), are
 P0=(2,0);
 P1=(1,q);
 P2=(2(2−b²)/b²,4q/b²);
 P3=(4/b²−3,q(4/b²−1));
 P4=(-1,-q);
 P5=(1,-q).
These are the same circular-ring construction as §2, with P_i on the circle of center-position radial distance b+1−r_i. Literal squared norms are 4 for i=0,2 and b² otherwise. Thus all disks fit in the circular container center0 and radius b+1=3+ε. There is no angle approximation.

For each unordered pair i<j, compute s_ij=|P_i−P_j|²−(r_i+r_j)² by direct substitution q²=b²−1. The six cyclic neighbors 01,12,23,34,45,05 have s=0. The remaining factors are
  02: 4(b−1)(4+4b+b²−b³)/b²;
  03,25: 16(b−1)(b+1)/b²;
  04,24: 8;
  13,15: 4(b²−2);
  14: 4(b−1)(b+1);
  35: 4(3b²−4)/b².
Every nonconsecutive slack is strictly positive in the stated range. For 02, b²(b−1)≤(5/2)²(3/2)=75/8<12≤4+4b, which proves strict positivity exactly. Consequently the entire alternative is valid for every ε∈[0,1/2]. This addendum verifies an explicit larger interval for the comparison packing; it does not claim that the global perimeter minimum remains type B throughout that interval. The analytically proven sufficiently-small-positive-ε interval remains the complete refutation.
The replay below independently expands and factors all 15 squared slack polynomials over Q[b,q]/(q²−b²+1); no approximations. 
