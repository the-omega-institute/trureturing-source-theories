# Actual all-axis cut covariance: negative price-overlap graph is connected

Dec31 2026. Source-first actual #1599 side-axis balance, #1524 corrected strict/floor L moment conversion, current all-rank pair-only zero orthogonal side collapse, and earlier dec31-rt-singleton-price-interval-overlap-proof.md (one-axis local inequality). New global arbitrary CUT theorem strengthens prior no-isolated-negative-overlap and price interval connectivity. No unrestricted RT or complete m≥9 exclusion.

## 1. Actual paired difference law and variance

Assume genuine finite reciprocal singleton positive-price no-bidirectionally-active row, G=C−J PSD, 0<t<1, δ=1−t. Work on any one-side nonorthogonal component of axes obtained from pair-only zero cut orthogonality (or assume all studied axes on one side and orthogonal to removed components). Use g_i=n_i,s_i=W_i above; g_i=π_i,s_i=1/W_i below, with normalized v_i=wfeature_i/√δ. Actual pair-axis side balances give g_+ r_+=g_- r_-=m_a>0 on each axis a, e_a unit direction of HIGHER transformed-price endpoint +, v_+=r_+e_a,v_−=−r_−e_a,r_+r_−=1. Define I_a=[s_{a−},s_{a+}]. Prior local theorem excludes tied endpoint prices for nonorthogonal neighbor; ties harmless in algebra.

Let normalized actual factor coordinate Y_a=(z_{a+}/g_{a+}−z_{a−}/g_{a−})/√k. Then per actual atom balance gives Σ_a m_a e_a Y_a=0 on studied component: orthogonal outside components' sums vanish separately (project vector balance), or all nonzero axes already studied. Let D_ab=Σ_atoms Y_aY_b, PSD Gram; equivalently D_ab=P_{a+ b+}−P_{a+ b−}−P_{a− b+}+P_{a− b−}, P_ij=L_ij/(k g_i g_j). For ANY bipartition of studied axes A,B, the actual exact cross identity is
 Σ_{a∈A,b∈B}m_a m_b (e_a·e_b)D_ab
 =Σ_atoms (Σ_A m_a e_a Y_a)·(Σ_B m_b e_b Y_b)
 =−Σ_atoms ||Σ_A m_a e_aY_a||² ≤0.
No price ordering of this axis cut assumed; it may interleave arbitrary axis intervals.

## 2. Four-entry cross baseline and floor signs

For a≠b, signs σ,τ∈{+1,−1}, let r_{aσ}>0 denote norm on that signed ray and s_{aσ} its transformed price. Let c_ab=e_a·e_b and write
 C_{aσ,bτ}=1+δ σ τ r_{aσ}r_{bτ}c_ab≥t.
Actual strict/floor moment identity yields
 P_{aσ,bτ}=(1/t)C_{aσ,bτ}min(s_{aσ},s_{bτ})−E_{aσ,bτ}
with E≥0 zero unless C=t (floor), including transformed reciprocal min identity. Compute exact four-entry difference:
 D_ab=(1/t)(H_ab+δ c_ab R_ab)−Σ_{σ,τ}σ τ E_{aσ,bτ},
 H_ab=|I_a∩I_b|,
 R_ab=Σ_{σ,τ}r_{aσ}r_{bτ}min(s_{aσ},s_{bτ})>0.
First term H is usual four-min inclusion-exclusion; can verify by integrating product of indicator differences 1_{[0,s_+]}−1_{[0,s_-]}. Second term all positive radial coefficients because two σ τ factors cancel. When any E>0, C=t forces σ τ r r c_ab=−1, hence −σ τ c_ab E≥0. Multiply D by c_ab:
 c_ab D_ab=(1/t)(c_ab H_ab+δ c_ab² R_ab)+F_ab,
 F_ab=−Σ σ τ c_ab E_{aσ,bτ}≥0.
This holds even orthogonal c=0 (strict C=1 eliminates deficits anyway), and exact floor equality not assumed.

Substitute in §1 and multiply by t>0. Obtain exact all-axis cut identity
 −Σ_{a∈A,b∈B}m_a m_b c_ab H_ab
 = δ Σ_{a,b}m_a m_b c_ab² R_ab
   +t Σ_atoms ||Σ_A m_a e_a Y_a||²
   +t Σ_{a,b}m_a m_b F_ab.
All right terms nonnegative; first STRICT if any two cross axes nonorthogonal. This strengthens the earlier per-axis difference theorem by retaining global partial-variance and arbitrary cut exact cancellation of internal interactions. It is not obtained merely by summing per-axis inequalities (which would count internal edges).

## 3. Connectivity and exact order-prefix pruning

Define negative-overlap graph on one-side axes: a,b adjacent iff e_a·e_b<0 AND |I_a∩I_b|>0, with e oriented to higher transformed W. For any proper nonempty axis cut in a connected nonorthogonal component, at least one cross nonorthogonal pair exists. Therefore RHS above strictly positive, so there must be a strictly negative term c_ab H_ab across that cut. Thus negative-overlap graph itself CONNECTED on each nonorthogonal component. In rank2,m≥3, the nonorthogonal axis graph connected, so this graph connected on ALL axes (and in particular ≥m−1 edges). This is stronger than both previous local no-isolated-negative-edge and mere strict interval overlap connectivity. On a disconnected orthogonal component decomposition, no edge across components, consistent.

This yields sound extra finite order-prefix pruning for singleton label order search. Once either signed label of an axis is placed, its higher-price direction is determined by the later sign in this chosen total order (same-axis ties already excluded). For two started axes, whether their intervals have nonempty overlap in strict index order is determined from endpoints already seen if either interval completed; two currently open intervals necessarily overlap in index-time. Actual positive-length overlap implies strict index overlap for ANY total tie completion, though index overlap may include actual tied-price zero-length (safe necessary relaxation). An axis already completed before another started cannot have actual positive overlap. For each DFS prefix build a SUPerset graph of possible negative-overlap edges: allow all edges between two unstarted, or started-uncompleted and unstarted when orientations not known; between started axes require negative dot of fixed higher endpoint orientations and no already-certified nonoverlap. For completed vs unstarted forbid. Every actual completion's negative-overlap graph is contained in this superset, so if superset disconnected entire prefix subtree impossible. This check is O(m²) and monotone as prefix extends (potential edges only removed), and valid for exact sign-order search without radial values. Also complete-prefix union-of-whole-axes rejection follows immediately (no overlap across completed/unstarted cut). No claim it suffices to exclude m9 or all axis counts; actual mandatory triangle and physical moment/cap constraints remain.

Companion exact rational controls verify four-entry overlap identity, covariance-plus-floor sign, arbitrary axis-cut sum and atom variance, plus prefix possible-edge rule preservation over finite interval orders. Synthetic moment controls explicitly not asserted actual optimizing law realizations.
