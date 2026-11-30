# Ordinary Petz recovery under marginal-preserving noise and boundary testing

## 1. Scope and provenance

This volume owns the ordinary Petz recovery of a retained marginal under partial trace, its faithful regularization, and the resulting one-copy statistical experiments. The manuscript is an append-only reference input for the main trureturing repository, with generic-v1 digestion. Subsequent corrections and extensions belong after the final append anchor.

The ordinary proofs below synthesize the research manuscripts “Ordinary Petz at a singular joint reference under marginal-preserving faithful noise” and “Blind one-copy tests of the two-qubit Petz regularization” (25 November 2026). The source synchronization was implemented in an sshx worker using the first manuscript and the separately reviewed second manuscript supplied by the coordinator. Both companion exact symbolic replays were executed on the rational two-qubit data. The proofs in this volume have ordinary mathematical status. Formal coverage is recorded by the separate main-repository freezing and settlement ledger.

## 2. Setting and the accepted faithful tangent anchor

**定义 2.1（Actual recovery and deficit）。** Let $E,B$ be nonzero finite-dimensional complex Hilbert spaces, $m=\dim E$, $d=\dim B$, in factor order $E\otimes B$. Write $N=\operatorname{Tr}_E$. All traces are unnormalized, all logarithms natural, and the trace norm is full (unhalved). Let $Z,\rho$ be positive semidefinite trace-one joint matrices with $\operatorname{supp}\rho\subseteq\operatorname{supp} Z$ and $P=NZ>0$. Set $p=N\rho$. For any retained matrix $x$ define

$$
R_Z(x)=\sqrt Z(I_E\otimes P^{-1/2}xP^{-1/2})\sqrt Z,\qquad
\Delta=D(\rho\Vert Z)-D(p\Vert P),\qquad n=\|\rho-R_Z(p)\|_1.
$$

Here $D(A\Vert B)=\operatorname{Tr}A(\log A-\log B)$ on compatible supports and $+\infty$ when support containment fails, with $0\log 0=0$. Data processing gives $\Delta\ge0$. The partial trace identity gives $R_Z(P)=Z$ and $\operatorname{Tr}R_Z(x)=\operatorname{Tr}x$. The recovery formula uses the actual retained marginal $p$ of the source.

**注记 2.2（Pinned Lean anchor）。** PR 34116 merged at ec070acbd5dd7e8c5a729ebe8f8be01d063486e4. The accepted theorem D5.S3.Quantum.Recovery.PetzTangentTraceNorm.faithful_traceNorm_tangent quantifies over every nonempty finite environment index type $E$ with decidable equality, every complex matrix $H$ and every positive definite joint matrix $Z$ indexed by $\mathrm{Fin}\,2\times E$ with $\operatorname{Re}\operatorname{Tr}Z=1$. In the Lean factor order $B\otimes E$, put $P=\operatorname{partialTraceRight}Z$, $h=\operatorname{partialTraceRight}H$ and let $p_0,p_1$ be the two eigenvalues of $P$. Writing $\delta=2\sqrt{p_0p_1}$, the precise coefficient and conclusion are

$$
\begin{aligned}
\kappa(\delta)&=\begin{cases}1&\delta=1,\\ \max\{2,(3-\delta)/(1+\delta)\}&0<\delta<1,\end{cases}\\
\|H-R_Z(h)\|_1^2 &\le \kappa(\delta)
\operatorname{Re}\operatorname{Tr}\big(H^\dagger D\log_Z[H]-h^\dagger D\log_P[h]\big).
\end{aligned}
$$

The definition of $\kappa$ is parityMultiplier, with its exceptional coincident-node case. Here $D\log$ denotes the log derivative used by logDeriv, and $R_Z$ denotes partialTracePetz in Lean. Swapping the tensor factors by the permutation unitary identifies that setting with Definition 2.1. The exact merged [trace-norm theorem](https://github.com/the-omega-institute/trureturing/blob/ec070acbd5dd7e8c5a729ebe8f8be01d063486e4/D5/S3/Quantum/Recovery/NoncommutingQubit/PetzTangentTraceNorm.lean#L86) and [PR 34116](https://github.com/the-omega-institute/trureturing/pull/34116) supply the faithful anchor.

The proof consumes faithful_weighted_tangent, whose left side is $\sum_{ij}|(U^\dagger(H-R_Z(h))U)_{ij}|^2/((\lambda_i+\lambda_j)/2)$, for a joint diagonalizing unitary $U$ with eigenvalues $\lambda_i>0$, and whose right side is the same $\kappa$ times the BKM difference. Its entrywise physical arcsine bound uses paired_parity_bound, valid for complex $a,b,c,d$, real $g,\beta,\delta$ with $g>0$, $0<\delta\le1$, $g^2+\beta^2\le1$. Its precise inequality is

$$
|g(a+b)+\beta(c+d)|^2\le\kappa(\delta)\int_0^\infty\sqrt{1+t}
\left(\frac{|a/(1+t)+b\delta/(\delta^2+t)|^2}{2}
+\frac{|c(g+1)/(1+t)+d\delta(g+\delta)/(\delta^2+t)|^2}{2(g^2+t)}\right)dt.
$$

This gives the proof chain via [faithful_weighted_tangent and physical_entry_arcsine_and_bound](https://github.com/the-omega-institute/trureturing/blob/ec070acbd5dd7e8c5a729ebe8f8be01d063486e4/D5/S3/Quantum/Recovery/NoncommutingQubit/PetzTangentPhysical.lean#L720) and [paired_parity_bound](https://github.com/the-omega-institute/trureturing/blob/ec070acbd5dd7e8c5a729ebe8f8be01d063486e4/D5/S3/Quantum/Recovery/NoncommutingQubit/PetzTangentReciprocalGram.lean#L752).

## 3. Regularization with exactly preserved marginals

**定理 3.1（Finite entropy loss and quantitative recovery stability）。** For every pair of Definition 2.1 and $0\le e\le1$, put

$$
M(X)=I_E/m\otimes NX,\qquad F_e=(1-e)\mathrm{id}+e M,\qquad
Z_e=F_e(Z),\quad \rho_e=F_e(\rho).
$$

Then $NZ_e=P$, $N\rho_e=p$, and $Z_e\ge e\lambda_{\min}(P) I/m$. If $e>0$ and $p>0$, both joint states are faithful. With $Y_e=R_{Z_e}(p)$, $Y=R_Z(p)$, $n_e=\|\rho_e-Y_e\|_1$, $\Delta_e=D(\rho_e\Vert Z_e)-D(p\Vert P)$ and $K=P^{-1/2}pP^{-1/2}$, one has

$$
\begin{aligned}
0&\le\Delta_e\le (1-e)\Delta,\qquad \lim_{e\downarrow0}\Delta_e=\Delta,\\
L&=\sqrt{\operatorname{Tr}PK^2},\qquad
\|Y_e-Y\|_1\le 2L\sqrt{e\|MZ-Z\|_1},\\
|n_e-n|&\le e\|M\rho-\rho\|_1+2L\sqrt{e\|MZ-Z\|_1}
\le 2e+2\sqrt{2}L\sqrt e .
\end{aligned}
$$

The same recovery modulus holds for any two joint references $Z',Z$ with common faithful $P$ and any Hermitian retained matrix $x$, with $K=P^{-1/2}xP^{-1/2}$ and $\|Z'-Z\|_1$ in place of $e\|MZ-Z\|_1$.

Proof. The replacement map $M$ discards $E$ and prepares $I_E/m$. It is CPTP and $NM=N$. Joint convexity applies to the original supported pair and the replacement pair, for which the tensor-product logarithm gives $D(M\rho\Vert MZ)=D(p\Vert P)$. Subtracting the common output entropy proves the upper bound, and data processing proves the lower bound, also when $p$ is singular. Lower semicontinuity follows by taking the supremum over $a\downarrow0$ of $\operatorname{Tr}X\log X-\operatorname{Tr}X\log(\max(T,aI))$ for $D(X\Vert T)$ on densities. These expressions are continuous and increase to the support-aware entropy by diagonalizing $T$. Thus $\liminf\Delta_e\ge\Delta$, giving convergence.

For positive semidefinite $A,B$, set $U=\sqrt A,V=\sqrt B,D=U-V,W=\operatorname{sign}D$. Since $A-B=UD+DV$, cyclicity gives $\operatorname{Tr}W(A-B)=\operatorname{Tr}|D|(U+V)\ge\operatorname{Tr}D^2$ in an eigenbasis of $D$, using nonnegative diagonal entries of $U,V$. Trace norm duality gives $\|\sqrt A-\sqrt B\|_2^2\le\|A-B\|_1$, where $\|\cdot\|_2$ is the Hilbert–Schmidt norm. Now let $J=I_E\otimes K$, $S'=\sqrt{Z'}$, $S=\sqrt Z$. The identity $S'JS'-SJS=(S'-S)JS'+SJ(S'-S)$ and $\|JS'\|_2=\|SJ\|_2=L$ by the partial trace identity give the modulus by Schatten Hölder. Applying it to $Z_e$ and using the reverse triangle inequality for the residual yields the displayed bounds, independent of the joint rank and environment dimension except through the explicitly fixed marginal. For a density $p$, $0\le K\le\lambda_{\min}(P)^{-1}I$ and $\operatorname{Tr}PK=1$, so $L\le\lambda_{\min}(P)^{-1/2}$.

**推论 3.2（Retention of a strict finite-pair score）。** For every pair as in Definition 2.1 with $\Delta>0$ and $n^2/\Delta>c$ for a real $c\ge0$, let $\eta=n/\sqrt{\Delta}-\sqrt c>0$, $A=2+2\sqrt{2}L$. Every $0<e<1$ with $e\le\eta^2\Delta/(4A^2)$ satisfies $\Delta_e>0$ and $n_e^2/\Delta_e\ge(\sqrt c+\eta/2)^2/(1-e)>c$. For each fixed pair with positive finite loss the quotient converges to $n^2/\Delta$.

Proof. The error bound in Theorem 3.1 is at most $A\sqrt e\le\eta\sqrt\Delta/2$. Consequently $n_e\ge(\sqrt c+\eta/2)\sqrt\Delta>0$. The equality case of relative entropy data processing (Petz's equality theorem for supported pairs) implies $\Delta_e>0$. Apply the actual loss contraction and the two pointwise limits. If faithful sources are desired when $p$ is singular, mixing $\rho_e$ with $Z_e$ at a further sufficiently small positive proportion preserves a strict inequality, by continuity of entropy and the actual recovered state at fixed $e>0$. In that secondary mixture the marginal moves towards $P$.

## 4. Supported tangents and their finite-loss normalization

**定理 4.1（Transfer of the faithful tangent bound）。** For every joint reference $Z$ as in Definition 2.1, let $\Pi=\operatorname{supp}Z$, $H=H^\dagger=\Pi H\Pi$ with $\operatorname{Tr}H=0$ and $h=NH$. On the support define

$$
g_Z(H)=\int_0^\infty\operatorname{Tr}\left[H_\Pi(Z_\Pi+tI)^{-1}H_\Pi(Z_\Pi+tI)^{-1}\right]dt,\qquad G_Z(H)=g_Z(H)-g_P(h).
$$

For real sufficiently small $s$, $\rho_s=Z+sH$ is a supported density. Set $\Delta(s)=D(\rho_s\Vert Z)-D(P+sh\Vert P)$. Then

$$
\Delta(s)=\tfrac12 s^2 G_Z(H)+o(s^2),\qquad
\rho_s-R_Z(P+sh)=s(H-R_Z(h)).
$$

For $0<e\le1$, with $H_e=F_e(H)$ as in Theorem 3.1, one has $0\le G_{Z_e}(H_e)\le (1-e)G_Z(H)$ and $G_{Z_e}(H_e)\to G_Z(H)$. If $d=2$, the supported direction satisfies

$$
\|H-R_Z(h)\|_1^2\le\kappa(2\sqrt{\det P})G_Z(H).
$$

When $G_Z(H)>0$, the actual infinitesimal squared-score limit is therefore bounded by $2\kappa(2\sqrt{\det P})<6$.

Proof. On the support, $|s|\|Z_\Pi^{-1/2}H_\Pi Z_\Pi^{-1/2}\|_\infty<1$ suffices for positivity. Differentiating the trace entropy gives first derivative $\operatorname{Tr}H(\log Z_\Pi+I)$ and second derivative $\operatorname{Tr}H D\log_{Z_\Pi}[H]=g_Z(H)$ by the log resolvent formula. The output uses the same computation at faithful $P$. The first variations of both relative entropies vanish since the directions have trace zero. The residual identity follows from linearity. Apply the finite-loss contraction to $(Z+sH,Z)$, whose regularized source is $Z_e+sH_e$ with unchanged output. Divide by $s^2/2$ and let $s\to0$ for fixed $e$.

For energy convergence, $Z_e\ge(1-e)Z$ implies $\Pi(Z_e+tI)^{-1}\Pi\le((1-e)Z_\Pi+tI)^{-1}$ for $t>0$. For $e\le1/2$ the integrand with $H$ is dominated by $\|H\|_2^2/(\lambda_{\min}(Z_\Pi)/2+t)^2$ and converges by continuity of the inverse. The energy of $eMH$ is bounded by $e^2\|MH\|_2^2/(e\lambda_{\min}(P)/m)=O(e)$, and the mixed term by the BKM Cauchy–Schwarz inequality. Thus $g_{Z_e}(H_e)\to g_Z(H)$. Apply the accepted faithful theorem from Note 2.2 to $(Z_e,H_e)$ at the identical $P$. The Hermitian-direction recovery modulus in Theorem 3.1 and $H_e\to H$ allow passage to the limit. If $G_Z(H)=0$ the resulting residual vanishes. Otherwise the expansion yields the factor of two in the infinitesimal quotient. In particular the positive-marginal restriction is retained even for singular joint references.

## 5. Sharp regularity at a support boundary

**定理 5.1（Support/kernel crossing for arbitrary fixed faithful reference noise）。** Keep $Z,P$ as above, let $Q=I-\Pi$, and take any fixed faithful joint density $\tau>0$ with $N\tau=P$. For $0\le e\le1$ let $Z_e=(1-e)Z+e\tau$. For every Hermitian retained matrix $x$, set $J=I_E\otimes P^{-1/2}xP^{-1/2}$ and $T=Q\sqrt{(Q\tau Q)|_Q}Q$, extended by zero on $\Pi$ (zero if $Q=0$). Then in every fixed finite matrix norm

$$
\begin{aligned}
\sqrt{Z_e}&=\sqrt Z+\sqrt e\,T+O(e),\\
R_{Z_e}(x)-R_Z(x)&=\sqrt e\,(TJ\sqrt Z+\sqrt ZJT)+O(e),\\
\lim_{e\downarrow0}\frac{\|R_{Z_e}(x)-R_Z(x)\|_1}{\sqrt e}&=2\|TJ\sqrt Z\|_1 .
\end{aligned}
$$

The coefficient is positive exactly when $QJ\Pi\ne0$, equivalently $[J,\Pi]\ne0$. In that case the change has order $\Theta(\sqrt e)$, and in the zero-coefficient case it is $O(e)$. If $x>0$ and $Q\ne0$, the zero-coefficient case has order $\Theta(e)$.

Proof. Write the positive square root in support/kernel blocks as

$$
\sqrt{Z_e}=\begin{pmatrix}A_e&B_e\\B_e^\dagger&C_e\end{pmatrix},\qquad S_0=\sqrt{Z_\Pi}.
$$

The root modulus proves convergence to $S_0\oplus0$. Hence for sufficiently small $e$, $A_e\ge aI$ for some fixed $a>0$, and $C_e\ge0$. The off-diagonal equation obtained by squaring is $A_e B_e+B_e C_e=e\tau_{\Pi Q}$. The Sylvester map is invertible, because in separate eigenbases every coordinate is multiplied by an eigenvalue sum at least $a$. Its Hilbert–Schmidt inverse bound gives $B_e=O(e)$. The top equation gives $A_e^2-S_0^2=e(\tau_{\Pi\Pi}-Z_\Pi)-B_eB_e^\dagger=O(e)$. Apply the same argument to $A_e(A_e-S_0)+(A_e-S_0)S_0$ to get $A_e-S_0=O(e)$. The bottom equation $C_e^2=e\tau_{QQ}-B_e^\dagger B_e$ implies $(C_e/\sqrt e)^2=\tau_{QQ}+O(e)$. The Sylvester map with second factor $\sqrt{\tau_{QQ}}>0$ gives $C_e/\sqrt e=\sqrt{\tau_{QQ}}+O(e)$. When $Q=0$ only the top equation is needed.

The resulting root expansion gives the recovery expansion by multiplication. Its leading coefficient is Hermitian off-diagonal with trace norm $2\|TJ\sqrt Z\|_1$, by the paired positive and negative singular values of the off-diagonal blocks. The restrictions of $T$ to $Q$ and $\sqrt Z$ to $\Pi$ are invertible, proving the crossing equivalence. For $J>0$ the new recovery has $Q$-block trace $e\operatorname{Tr}(TJT)+O(e^{3/2})$ from these block estimates, with positive coefficient if $Q\ne0$. The old $Q$ block vanishes, giving the claimed lower bound by trace duality.

For the product noise of Theorem 3.1, $\rho_e-\rho=O(e)$, so the residual $\rho_e-R_{Z_e}(p)$ changes with the negative of the same leading coefficient. In the tangent family $Z+sH$ the exact identities $F_e(Z)=Z_e=R_{Z_e}(P)$ give a remainder $O(|s|e)$ after expanding the recovery of $h=NH$. These are pointwise fixed-reference boundary expansions. The uniform weighted modulus of Theorem 3.1 uses only the common marginal.

## 6. A rational two-qubit family and a fixed measurement

**命题 6.1（An actual sharp crossing at a fixed marginal）。** Take $E=B=\mathbb C^2$ and order the orthonormal basis as $(00,+,-,11)$ with $\psi_\pm=(01\pm10)/\sqrt2$ and $P_v=|v\rangle\langle v|$. Use

$$
\begin{aligned}
Z&=(P_{00}+P_+)/2,\quad H=P_+-P_{00},\quad \rho_s=Z+sH,\quad -1/2\le s\le1/2,\\
P&=\operatorname{diag}(3/4,1/4),\quad h=\operatorname{diag}(-1/2,1/2),\quad p_s=P+sh .
\end{aligned}
$$

The input matrices have rational computational-basis entries for rational $s$. For the product regularization and $Y_{s,e}=R_{Z_e}(p_s)$,

$$
\lim_{e\downarrow0}\|Y_{s,e}-Y_{s,0}\|_1/\sqrt e=(2\sqrt2/3)|s|.
$$

In particular the exponent $1/2$ is sharp at fixed $P$ and dimension four. On the same family $G_Z(H)=8/3$, $\Delta(s)=4s^2/3+o(s^2)$ and $\|H-R_Z(h)\|_1=4/3$.

Proof. Partial traces give the displayed $P,h$. On $\Pi=\operatorname{span}(00,+)$ the two weights of $\rho_s$ are $1/2-s,1/2+s$. Hence $g_Z(H)=4$ and $g_P(h)=(4/3+4)/4=4/3$. The tangent recovery on $\Pi$ is diagonal with entries $-1/3,1/3$. In the $(+,-)$ block the lifted likelihood $J_s=I_E\otimes P^{-1/2}p_sP^{-1/2}$ has off-diagonal entry $4s/3$. On the kernel, the compression of $\tau=I_E/2\otimes P$ is $\operatorname{diag}(1/4,1/8)$, so $TJ_s\sqrt Z=(2s/(3\sqrt2))|-\rangle\langle+|$. Theorem 5.1 gives the limit, and Theorem 4.1 gives the entropy expansion.

**定理 6.2（Fixed binary POVM and critical copy limit）。** On the same family let $W=|+\rangle\langle-|+|-\rangle\langle+|$ extended by zero, and measure the fixed POVM $\{(I+W)/2,(I-W)/2\}$ independently on each copy of the two joint hypotheses $\rho_{s,e}=F_e(\rho_s)$ and $Y_{s,e}$. For every sequence $e=e_N\in(0,1]$ tending to zero and $s=s_N\in[-1/2,1/2]$, with $N s_N^2 e_N\to\ell\in[0,\infty]$, the optimal equal-prior average measured error and optimal maximum conditional measured error converge to

$$
\Phi(-\sqrt{2\ell}/3)
$$

with $\Phi$ the standard normal CDF and the value zero at $\ell=\infty$.

Proof. The effects are positive and sum to $I$, as $\|W\|_\infty=1$. The middle block of $Z_e$ and its positive square root are

$$
M_e=\begin{pmatrix}1/2-e/4&-e/8\\-e/8&e/4\end{pmatrix},\qquad
d_e=\sqrt{e(8-5e)}/8,\qquad
\sqrt{M_e}=\begin{pmatrix}A&B\\B&C\end{pmatrix}=(M_e+d_e I)/\sqrt{1/2+2d_e}.
$$

The square identity follows from Cayley–Hamilton with $\operatorname{Tr}M_e=1/2$ and $\det M_e=d_e^2$, and positivity selects the root. In particular $AC-B^2=d_e$ and $B=-e/(8\sqrt{1/2+2d_e})$. Write $J=I_E\otimes P^{-1/2}hP^{-1/2}$. Its middle block is $(2/3)I+(4/3)W$. The reference cancels exactly from the difference $Y_{s,e}-\rho_{s,e}=s(R_{Z_e}(h)-H_e)$, and the off-diagonal entry of $H_e$ is $e/4$. The first effect has outcome probability $1/2$ plus the middle off-diagonal entry on these real densities. Multiplying the root blocks therefore gives the two first-outcome probabilities $u,v$ exactly,

$$
u=1/2-e/8+se/4,\qquad v-u=sf(e),\qquad f(e)=-e/3+(4/3)d_e+(8/3)B^2=(\sqrt2/3)\sqrt e+O(e).
$$

Thus $u,v\to1/2$ uniformly in the physical $s$ interval. Put $b_N=v-u$. For $0<\ell<\infty$, $I_N=Nb_N^2/[u(1-u)]\to I=8\ell/9$. The one-copy log likelihood of $v$ against $u$ takes values $\log(1+b_N/u)$ and $\log(1-b_N/(1-u))$. Taylor expansion gives means under the two hypotheses respectively $-b_N^2/(2u(1-u))+O(|b_N|^3)$ and $+b_N^2/(2u(1-u))+O(|b_N|^3)$, and variances $b_N^2/(u(1-u))+O(|b_N|^3)$. The remainders sum to zero in the limit and the centered increments are uniformly $O(|b_N|)$. The triangular-array Lindeberg theorem gives log likelihood limits $N(-I/2,I)$ and $N(I/2,I)$ (normal laws). The zero threshold likelihood test minimizes the equal-prior average error, and both conditional errors tend to $\Phi(-\sqrt I/2)$. The maximum conditional error is at least the optimal average error, yielding the same minimax limit. For $\ell=0$, the Bernoulli relative entropy is $O(b_N^2)$, so additivity and Pinsker give product total variation tending to zero. Random guessing attains the limit $1/2$ for both criteria. For $\ell=\infty$, the empirical mean threshold $(u+v)/2$ oriented by the sign of $v-u$ has both errors at most $1/(Nb_N^2)$ by Chebyshev. These proofs allow changing signs and vanishing perturbations.

## 7. Fixed versus noise-dependent blind measurements

**定理 7.1（Sharp repeated blind POVM constants）。** Use exactly the hypotheses of Theorem 6.2. A one-copy POVM is blind if it gives equal laws at $e=0$ for every physical $s$. Consider sequences with $s=s_N\to0$, $e=e_N\downarrow0$, and $Ns_N^2e_N\to\ell\in[0,\infty]$. Among all fixed finite blind POVMs repeated independently, the best limiting equal-prior and maximum conditional errors are $\Phi(-\sqrt{2\ell}/3)$. Among sequences of finite blind POVMs (arbitrary finite outcome counts) that may depend on $s,e,N$ and are repeated independently within each experiment, the sharp limits of the infima of these errors are $\Phi(-\sqrt\ell/2)$. A binary POVM depending only on $e$ attains the second limit. The constants are strictly distinct for $0<\ell<\infty$.

Proof. At $e=0$, $R_Z(h)-H=(2/3)(P_{00}-P_+)$. Consequently blindness is exactly equality of the $00$ and $++$ diagonals of every effect. Write an arbitrary effect's diagonal as $(a,a,b,c)$ and $z=\operatorname{Re}E_{+,-}$. Positivity and completeness give $|z|\le\sqrt{ab}$, $\sum a=\sum b=\sum c=1$ and $\sum z=0$. For each effect, write $p=\operatorname{Tr}E Z_e$, $g=\operatorname{Tr}E H_e$, and $d=\operatorname{Tr}E(R_{Z_e}(h)-H_e)$. From the matrices in Theorem 6.2 the two exact laws are $q=p+sg$, $r=q+sd$, where

$$
\begin{aligned}
p&=(1-3e/8)a+eb/4+ec/8-ez/4,&g&=e(c-a)/4+ez/2,\\
d&=\beta_e(b-a)+2f(e)z,&\beta_e&=e/6+(8/3)BC .
\end{aligned}
$$

Indeed the $--$ diagonal of the recovery derivative minus $H_e$ is $(2/3)(e/4)+(8/3)BC$, the $11$ entry is zero, and the trace is zero. The off-diagonal is $f(e)$ from Theorem 6.2. Here $B=O(e), C=O(\sqrt e)$, using its root block. In particular, with $k=2\sqrt2/3$,

$$
d=d_0+R,\qquad d_0=k\sqrt e\,z+eb/6,\qquad |R|\le C_0(ea+e^{3/2}(b+c)+e\sqrt{ab}).
$$

Let $p_*=a+eb/4+ec/8$. Rows with $p_*=0$ for $e>0$ are zero effects and can be omitted. By $|z|\le\sqrt{ab}$ and $\sqrt{eab}\le a+eb/4$, one has $q/p_*=1+O(\sqrt e+|s|)$, $|g|/p_*=O(1)$ and $|d|/q=O(1)$ uniformly for sufficiently small $e,|s|$. Squaring the remainder with the factor three bound and using $a^2/p_*\le a$, $(b+c)^2/p_*\le8(b+c)/e$, $ab/p_*\le b$ gives $\sum R^2/p_*=O(e^2)$. Weighted Cauchy–Schwarz gives

$$
|d_0|/\sqrt e\le\sqrt b(k\sqrt a+\tfrac13\sqrt{eb/4}),\qquad
d_0^2/(ep_*)\le b(k^2+1/9)=b.
$$

Thus, using Cauchy–Schwarz also on the mixed remainder, the squared score norm $J_{s,e}=\sum d^2/q$ obeys uniformly over all finite blind POVMs

$$
J_{s,e}/e=\sum d_0^2/(ep_*)+O(\sqrt e+|s|)\le1+O(\sqrt e+|s|).
$$

In a fixed finite POVM, rows with $a>0$ contribute $k^2z^2/a\le(8/9)b$ in the limit. Rows with $a=0$ have $z=0$ and contribute $(b/6)^2/(b/4+c/8)\le b/9$. Hence

$$
J_{s,e}/e\longrightarrow I(M)=k^2\sum_{a>0}z^2/a+\sum_{a=0}\frac{(b/6)^2}{b/4+c/8}\le8/9,
$$

with the zero row interpreted as zero. The fixed effects $(I\pm W)/2$ attain $8/9$ since both have $a=b=c=1/2$ and $z=\pm1/2$.

For the moving test, choose $\theta\in(0,\pi/2)$ with $\tan^2\theta=2e$, $v=\cos\theta\,\psi_-+\sin\theta\,\psi_+$. The effect $E=P_v+\sin^2\theta\,P_{00}$ and its complement form a blind POVM, since the two projectors in $E$ have orthogonal supports. For $E$, $(a,b,c,z)=(2e,1,0,\sqrt{2e})/(1+2e)$. The rare outcome has $q\sim9e/4$ and $d\sim3e/2$, by the exact formulas and $s\to0$. Its complement has $q\to1$ and opposite $d$. Hence $J_{s,e}/e\to1$.

For any sequence of repeated blind POVMs the relative increment $\zeta=sd/q$ under the source law has mean zero, variance $V=s^2J_{s,e}$ and $|\zeta|=O(|s|)$ uniformly. The log likelihood increment $\log(1+\zeta)$ has mean $-V/2+O(|s|V)$, second moment $V+O(|s|V)$ and third absolute moment $O(|s|V)$. Under the recovery law, weighting each expectation by $1+\zeta$ changes the mean to $V/2+O(|s|V)$ and preserves the second moment estimate. For a subsequence with $J_{s,e}/e\to I$ and finite $\ell$, the summed log likelihood converges under the two hypotheses to normal laws with means $\mp\ell I/2$ and variance $\ell I$ when $\ell I>0$, by Lindeberg and the uniform vanishing increment bound. If $\ell I=0$, the source log likelihood tends to zero in probability from its mean and variance. The optimal average error is $\tfrac12\mathbb E_q\min(1,\exp L_N)$, where $L_N$ is the summed log likelihood, so bounded continuity gives $\Phi(-\sqrt{\ell I}/2)$ in both cases. When $\ell I>0$ the two conditional threshold errors have that limit, and for $\ell I=0$ random guessing suffices for the maximum conditional criterion. Every sequence has such subsequences because the coefficients $J_{s,e}/e$ are bounded, with all accumulation points at most one (and at most $8/9$ for each fixed finite POVM). This proves the lower bounds including for a sequence approaching the infima. The displayed attaining POVMs give the matching limits. For $\ell=\infty$ and either attaining POVM, the repeated score $d/q$ has source mean zero and variance $J_{s,e}$, recovery mean $sJ_{s,e}$ and variance at most $(1+O(|s|))J_{s,e}$. The mean-score threshold $sJ_{s,e}/2$, oriented by the sign of $s$, has conditional errors $O(1/(Ns^2J_{s,e}))\to0$. This finishes both endpoint cases as well.

## 8. Outstanding global problem and sources

**开放问题 8.1（The ordinary finite-displacement constant）。** For retained qubit dimension define $C(2)$ as the supremum of $\|\rho-R_Z(p)\|_1^2/\Delta$ over the supported pairs of Definition 2.1 with $\Delta>0$, allowing every finite nonzero environment dimension. The same supremum describes all finite CPTP maps $\mathcal N$ with output reference rank two, using the inverse on that output support and ordinary recovery $\sqrt Z\,\mathcal N^\dagger((\mathcal NZ)^{-1/2}(\mathcal N\rho)(\mathcal NZ)^{-1/2})\sqrt Z$. Indeed a Stinespring isometry $V$ with $\mathcal N(X)=\operatorname{Tr}_E(VXV^\dagger)$ sends the input support into $E\otimes\operatorname{supp}(\mathcal NZ)$: the expectation of the complementary output projection in $VZV^\dagger$ is zero. It preserves both relative entropies, and the joint recovery is exactly the isometric image of the original recovery by $V^\dagger(I_E\otimes A)V=\mathcal N^\dagger(A)$. Thus it preserves the full trace norm of the residual. Partial traces are themselves CPTP, giving equality of the two suprema. The ordinary assertion $C(2)=6$ remains open. Theorem 3.1 and Corollary 3.2 reduce a strict finite-pair violation to faithful references, preserving the individual marginals in the first regularization. Theorem 4.1 bounds the common-reference infinitesimal quotient. Establishing a global sharp finite-displacement bound would require controlling the actual recovery and entropy along finite displacements, including unbounded environment dimensions. The boundary experiment of Sections 6–7 quantifies a different observable, the blind measured decision error for one fixed physical family.

The literature inputs used in the proofs are joint convexity and data processing of quantum relative entropy, Petz's equality theorem, Schatten Hölder, the resolvent identity for the log derivative, and the Lindeberg central limit theorem. The fixed-marginal identities, boundary expansions, and measured asymptotics are repo-derived ordinary proofs. The two independent symbolic replays checked the partial traces, root square identity, signed recovery entries, crossing coefficient, BKM coefficient and binary Fisher limits $8/9$ and $1$. The quantification over arbitrary finite matrix sizes and the statistical limits follow from the proofs. Formal acceptance of the faithful theorem and its consumers is pinned in Note 2.2.

## 追加锚（本行以下为增补区）

## 9. Weighted environment truncation and finite-copy testing

This supplement extends the finite-displacement problem in Section 8 by comparing actual ordinary Petz outputs under a specified environment compression and by exhibiting its two-qubit obstruction.

**定理 9.1（Weighted kept-block Sylvester transport）。** Let $\rho,\sigma$ be joint densities on finite nonzero $E\otimes B$ with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. In this section write $T=\operatorname{Tr}_E$, $P=T\rho$, $Q=T\sigma$, $L=Q^{-1/2}PQ^{-1/2}$ and $M=I_E\otimes L$. Restrict $B$ to $\operatorname{supp}Q$, so $Q>0$. The actual recovered density is $Y=\sqrt\sigma M\sqrt\sigma$. For any orthogonal projection $J$ on $E$ and $K=I_E-J$, use their lifts by $I_B$ and the channel $\Phi$ to $JE\oplus\mathbb C f$ given by

$$
\Phi(W)=JWJ\oplus\operatorname{Tr}_{KE}(KWK).
$$

Put $\rho'=\Phi(\rho)$, $\sigma'=\Phi(\sigma)$ and let $Y'$ be the ordinary Petz output from $\sigma'$ and the actual retained marginal of $\rho'$. Write $r=\|\rho-Y\|_1$, $r'=\|\rho'-Y'\|_1$ and the actual deficits $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$ and $\Delta'=D(\rho'\Vert\sigma')-D(P\Vert Q)$. Use the common environment $JE\oplus KE\oplus\mathbb C f$, extending the respective states by zero. In the original two blocks write

$$
S=\sqrt\sigma=\begin{pmatrix}H&G\\G^\dagger&C\end{pmatrix},\quad
D=\sqrt{H^2+GG^\dagger},\quad F=\sqrt{\operatorname{Tr}_{KE}(C^2+G^\dagger G)},\quad X=D-H.
$$

Use $A_J=I_{JE}\otimes\sqrt L$, $A_K=I_{KE}\otimes\sqrt L$, $A_f=\sqrt L$, with $\sqrt M$ lifted to the common space. Define $x=\|XA_J\|_2$, $t=\operatorname{Tr}(MK\sigma)$, $b=\|G^\dagger A_J\|_2^2$, and $a=\|S\sqrt M-\sqrt{\sigma'}\sqrt M\|_2$ in that space. Then

$$
\begin{aligned}
a^2&=x^2+2t+b,&\|Y-Y'\|_1&\le\min(2,2a),\\
DX+XH&=GG^\dagger,&HX+XH+X^2&=GG^\dagger,\\
XA_J&=\int_0^\infty e^{-sD}GG^\dagger e^{-sH}A_J\,ds .
\end{aligned}
$$

These identities include singular kept blocks. Writing $V=XA_J$, its weighted Sylvester equation is $DV+VH=GG^\dagger A_J+X[A_J,H]$. For $c=\|[A_J,H]\|_2$, $\kappa=\|L\|_\infty$ and $w_\sigma=\operatorname{Tr}(K\sigma)$, one has

$$
x\le c/\sqrt2+\sqrt{b+c^2/2},\qquad x^2\le\kappa\|G\|_2^2,\qquad a^2\le4\kappa w_\sigma.
$$

Proof. Support containment implies $\rho\le c_0\sigma$ for some finite $c_0$, so both retained marginals are supported on $Q$ and $\rho'\le c_0\sigma'$. The environment Kraus operators of $\Phi$ are the kept inclusion composed with $J$ and the operators $|f\rangle\langle k|$ for an orthonormal basis of $KE$. Their adjoint products sum to $I_E$. Summing the two diagonal environment marginals preserves $P,Q$ exactly, so the likelihood $L$ is common. The compressed square root is $D\oplus0\oplus F$ on the common space. The amplitudes $U=S\sqrt M$ and $U'=\sqrt{\sigma'}\sqrt M$ give $Y=UU^\dagger$, $Y'=U'U'^\dagger$, both with squared Hilbert–Schmidt norm of the amplitude equal to $\operatorname{Tr}(LQ)=1$. The discarded column contributes $t=\|GA_K\|_2^2+\|CA_K\|_2^2$, the off-diagonal discarded row contributes $b$, and the flag contributes $\|FA_f\|_2^2=t$. The full discarded row weight is $\operatorname{Tr}(KY)=b+\|CA_K\|_2^2$. Including the kept block gives the stated squared amplitude identity. Factoring the difference of the two amplitude products and using Schatten Hölder gives the trace bound.

Square-root monotonicity gives $D\ge H\ge0$. Expand $D^2-H^2=GG^\dagger$ to obtain the two Sylvester identities. In separate eigenbases for $D,H$, the coefficient of the first Sylvester map is $d+h$ for eigenvalues $d,h\ge0$. At $d=h=0$ the corresponding block of $X$ vanishes since $\ker D\subseteq\ker H$ and $X$ annihilates $\ker D$. Integration of $e^{-s(d+h)}$ on the positive-sum blocks proves the formula. Multiplying the first identity by $A_J$ on the right and commuting $A_J$ across $H$ gives the weighted equation.

For the estimates let $A=A_J$. Taking the trace of the quadratic identity against $A^2$ and expanding the double commutator gives

$$
x^2=b-2\operatorname{Tr}(XAHA)-\operatorname{Tr}([X,A][A,H]).
$$

The middle trace is nonnegative. Since $X,A\ge0$, the trace $\operatorname{Tr}(AXAX)$ is nonnegative and $\|[X,A]\|_2^2=2x^2-2\operatorname{Tr}(AXAX)\le2x^2$. Cauchy–Schwarz gives $x^2\le b+\sqrt2 cx$ and solving the quadratic yields the first estimate. The unweighted trace gives $\|X\|_2^2\le\|G\|_2^2$. Also $t\le\kappa w_\sigma$ and $b\le\kappa\|G\|_2^2\le\kappa w_\sigma$ because the discarded diagonal block of $\sigma$ is $C^2+G^\dagger G$. Substituting into the amplitude identity gives the final estimate.

**命题 9.2（Vanishing weighted tails with a strict change of actual recovery）。** There is a supported two-qubit pair with joint reference of rank three and $Q\ge(3/16)I$, and with the compressor of Theorem 9.1, for which $t=b=w_\rho=0$ with $w_\rho=\operatorname{Tr}(K\rho)$. Nevertheless $x>0$, $\Phi(Y)=Y$ under the common embedding, and $Y'\ne Y$. Its actual residual decreases strictly under the compression. There is a family of faithful joint pairs approaching this example through the same compressor, with $t,b,w_\rho=O(\epsilon^2)$ and $Q_\epsilon\ge(3/32)I$ for $0<\epsilon<1$, for which the recovery gap tends to a positive value. Both original and compressed entropy defects are positive in the limit and their squared scores are below one.

Proof. Take $E=B=\mathbb C^2$, with $J=|0\rangle\langle0|$ on $E$ and retained coordinates $e_0,e_1$. Set

$$
H_0=\begin{pmatrix}2&1\\1&2\end{pmatrix},\quad
G_0=\operatorname{diag}(0,1),\quad C_0=\operatorname{diag}(0,2),\quad
S_0=\begin{pmatrix}H_0&G_0\\G_0&C_0\end{pmatrix},\quad \sigma=S_0^2/16.
$$

The kernel of $S_0$ is spanned by $|1\rangle\otimes e_0$. On the complementary coordinates $(00,01,11)$ it is tridiagonal with diagonal $2$ and adjacent entries $1$, hence has eigenvalues $2+\sqrt2,2,2-\sqrt2$. Thus $\sqrt\sigma=S_0/4$ and $\operatorname{Tr}\sigma=1$. The kept block of $S_0^2$ is $A_0=\begin{pmatrix}5&4\\4&6\end{pmatrix}$, the discarded block is $\operatorname{diag}(0,5)$, and $Q=Q_0/16$ with $Q_0=\begin{pmatrix}5&4\\4&11\end{pmatrix}$ of eigenvalues $13,3$. For a unit vector $z$ write $P_z=|z\rangle\langle z|$. Put $v=\sqrt{Q_0}e_0/\sqrt5$ and $\rho=P_{|0\rangle\otimes v}$. It is supported in $\sigma$ and $P=P_v$, $L=(16/5)P_{e_0}$. Both weighted tails vanish since $G_0,G_0^\dagger,C_0$ annihilate $e_0$. The two recovered states have kept unit vectors $h=H_0 e_0/\sqrt5$ and $d=\sqrt{A_0}e_0/\sqrt5$. If $Xe_0=0$, Hermiticity gives $X=\operatorname{diag}(0,u_0)$ and the $01$ coordinate of $HX+XH+X^2=GG^\dagger$ forces $u_0=0$ since $H_{01}=1/4$. This contradicts $GG^\dagger\ne0$.

For any positive definite two-by-two matrix $A$, Cayley–Hamilton verifies $\sqrt A=(A+\sqrt{\det A}I)/\sqrt{\operatorname{Tr} A+2\sqrt{\det A}}$. Consequently the respective slopes of $v,h,d$ are $\alpha,1/2,\beta$, where

$$
\alpha=4/(5+\sqrt{39}),\qquad \beta=4/(5+\sqrt{14}),\qquad 0<\alpha<\beta<1/2.
$$

Two real unit vectors of slopes $u,v_1$ and positive first coordinates have pure-state trace distance $R(u,v_1)=2|u-v_1|/\sqrt{(1+u^2)(1+v_1^2)}$, by diagonalizing the difference on their span. Increasing the angle $\arctan s-\arctan\alpha$ for $\alpha<s\le1/2$ proves $r=R(\alpha,1/2)>r'=R(\alpha,\beta)$. The actual output gap is $R(\beta,1/2)$ and $x^2=2-2(1+\beta/2)/\sqrt{(1+1/4)(1+\beta^2)}$.

For the exact defects set $u=(1+\alpha^2)^{-1/2}$, $v_1=\alpha u$, $k_\pm=(11\pm\sqrt{65})/2$, and $p_*=(5u^2+8uv_1+6v_1^2-k_-)/(k_+-k_-)$. The log expectations at the pure vector are

$$
\begin{aligned}
m&=(13\log13+12\log3)/25,\\
s&=(u/2+v_1/\sqrt2)^2\log((2+\sqrt2)^2)+(u^2/2)\log4
 +(u/2-v_1/\sqrt2)^2\log((2-\sqrt2)^2),\\
s'&=p_*\log k_++(1-p_*)\log k_- .
\end{aligned}
$$

Indeed the $e_0$ weights on the eigenspaces of $Q_0$ are $1/5,4/5$, which become $13/25,12/25$ in $v$. The three reference weights are the squared overlaps with $(1/2,\pm1/\sqrt2,1/2)$ and $(1/\sqrt2,0,-1/\sqrt2)$, and $p_*$ is the $k_+$ weight for $A_0$. Purity cancels the source entropies and the normalization logarithms cancel between the reference and its marginal. Thus $\Delta=m-s$ and $\Delta'=m-s'$. The pinned directed interval replay of these exact expressions gives

$$
\begin{aligned}
r&\in(0.2431802107,0.2431802108),&r'&\in(0.1745435495,0.1745435496),\\
r-r'&\in(0.0686366611,0.0686366612),&\|Y-Y'\|_1&\in(0.0690038604,0.0690038605),\\
\Delta&\in(0.0731558158,0.0731558159),&\Delta'&\in(0.0455696576,0.0455696577),\\
r^2/\Delta&\in(0.8083651886,0.8083651888),&r'^2/\Delta'&\in(0.6685468418,0.6685468419),\\
x^2&\in(0.0011907376,0.0011907377).
\end{aligned}
$$

For faithful approximation let $z_\epsilon^2=\|S_0+\epsilon I\|_2^2=16+12\epsilon+4\epsilon^2$, $\sigma_\epsilon=(S_0+\epsilon I)^2/z_\epsilon^2$, $Q_\epsilon=T\sigma_\epsilon$, $v_\epsilon=\sqrt{Q_\epsilon}e_0/\sqrt{(Q_\epsilon)_{00}}$, and $\delta=\epsilon^2$. Put $\rho_\epsilon=(1-\delta)P_{|0\rangle\otimes v_\epsilon}+\delta\sigma_\epsilon$. Both states are faithful for $0<\epsilon<1$. Their actual likelihood is $(1-\delta)P_{e_0}/(Q_\epsilon)_{00}+\delta I$. In particular $Q_\epsilon\ge Q_0/z_\epsilon^2\ge(3/32)I$, with least eigenvalue tending to $3/16$. Substitution gives

$$
\begin{aligned}
w_{\sigma,\epsilon}&=(5+4\epsilon+2\epsilon^2)/z_\epsilon^2,& w_{\rho,\epsilon}&=\delta w_{\sigma,\epsilon},\\
t_\epsilon&=(1-\delta)\epsilon^2/(5+4\epsilon+2\epsilon^2)+\delta w_{\sigma,\epsilon},&
b_\epsilon&=\delta/z_\epsilon^2.
\end{aligned}
$$

The compressor preserves the two retained marginals for each $\epsilon$, and these marginals may vary with $\epsilon$. Continuity of square roots and the retained inverse gives convergence of the recoveries and residuals. In the logarithm expectation the pure source component lies in the fixed positive spectral subspace of $S_0$, where the reference logarithms converge, and in the uniformly positive kept block after compression. The reference-mixture term contributes $\delta\operatorname{Tr}(\sigma_\epsilon\log\sigma_\epsilon)$ and its compressed counterpart, both tending to zero. Source entropies and retained terms are continuous. Hence both defects and both squared scores converge. This family rules out a modulus tending to zero in the weighted tails $t,b$ even with $w_\rho$ included, at the stated dimensions and marginal floor, for this compressor.

**定理 9.3（Same-copy simulation and strict Bayes gap）。** Under Theorem 9.1 let $N\ge1$ be any finite integer. Define the decoder from $JE\oplus\mathbb C f$ to $E$ by keeping the kept block and replacing the flag by a fixed density on $KE$ while retaining its retained-system marginal. If $K=0$, decode the unused flag to any fixed environment density. The prescribed product channels $\Phi^{\otimes N}$ and the product decoder compare the triples $(\rho^{\otimes N},\sigma^{\otimes N},Y^{\otimes N})$ and $((\rho')^{\otimes N},(\sigma')^{\otimes N},(Y')^{\otimes N})$ with worst per-hypothesis unhalved trace error in either direction bounded by

$$
\min\big(2,\,2\sqrt{N\max(2w_\rho,2w_\sigma,a^2)}\big).\tag{9.1}
$$

For the binary experiment $(\rho,Y)$ use $\max(2w_\rho,a^2)$ in this expression. These are bounds for the specified product maps, hence also upper bounds for the respective optimal errors when the processing is optimized over all CPTP maps. Each collective POVM event has simulation error at most half the corresponding trace error.

In Proposition 9.2 the equal-prior optimal Bayes error strictly increases for every finite $N\ge1$. Writing

$$
r_N=2\sqrt{1-|\langle v,h\rangle|^{2N}},\qquad
r'_N=2\sqrt{1-|\langle v,d\rangle|^{2N}},
$$

the increase is $(r_N-r'_N)/4>0$. Every reverse CPTP simulation of this binary pair has maximum per-hypothesis unhalved trace error at least $(r_N-r'_N)/2$. The prescribed forward compressor has exact benchmark error $2\sqrt{1-|\langle h,d\rangle|^{2N}}$. For each fixed $N$, the strict Bayes gap persists for sufficiently small positive $\epsilon$ in the faithful family of Proposition 9.2.

Proof. Write $f(A,B)=\|\sqrt A\sqrt B\|_1$ for root fidelity. For $W=\rho,\sigma$ the compressed and decoded densities both dominate $JWJ$ in the relevant common embedding. Since $\sqrt W JWJ\sqrt W=(\sqrt W J\sqrt W)^2$, monotonicity of the square root gives root fidelity at least $1-w_W$ with $W$. The source and reference forward simulations are exact. For the actual benchmarks the normalized amplitudes of Theorem 9.1 have real Hilbert–Schmidt overlap $1-a^2/2$. Vectorizing them gives purifications, so $f(Y,Y')\ge g=(1-a^2/2)_+$. The common-space extensions of the compressor and decoder dephase between $E$ and the flag, then respectively fix the flag and fix $E$. They therefore fix the corresponding embedded target states. Contractivity bounds the benchmark errors in both directions by the common-space distance of the tensor powers. Multiplicativity of root fidelity and the fidelity–trace inequality yield the reverse source and reference bounds $2\sqrt{1-(1-w_W)^{2N}}$ and the two benchmark bounds $2\sqrt{1-g^{2N}}$. Using $1-(1-u)^N\le Nu$ for $0\le u\le1$ gives (9.1), with the trivial upper bound $2$. The event estimate follows from trace duality for effects. At bounded $N\Delta$, the binary error bound tends to zero along any family with positive $\Delta$ and $w_\rho+a^2=o(\Delta)$.

For the example the angle order from Proposition 9.2 gives $0<|\langle v,h\rangle|<|\langle v,d\rangle|<1$. The pure-state trace formula and tensor-product overlaps give $r_N>r'_N$ for every finite $N\ge1$. By the Helstrom formula the two optimal equal-prior errors are $1/2-r_N/4$ and $1/2-r'_N/4$. If a reverse CPTP map has maximum per-hypothesis trace error $q$, then trace contractivity and the triangle inequality imply $r_N\le r'_N+2q$. The forward formula follows because the specified compressor fixes both kept pure densities. At each fixed copy number continuity of the tensor-product densities and trace norms gives the strict faithful gap.

### 9.4 Sources and scope

The three results are repo-derived ordinary proofs from “Weighted ordinary Petz comparison for a projection and external flag” (25 November 2026), independently approved in the sshx review with run ID `37c949e5411f902b6ac0d741`. The pinned research artifacts in `petz-weighted-environment-truncation-proof` are `proof.txt` (SHA-256 `49341ee6e760de214eaf38978895658bfc174b28142edcc7401cdfba69ba2654`), `replay.py` (SHA-256 `2301116be5102ed4a6d668ba4b8ece532d91d03fdb8804af7ecc84d897cafd67`) and `independent-review-result.json` (SHA-256 `c899a5155e527aaba841474188b5be7816251d5ec55810871358883c7b0d082d`). The exact scalar replay `python3 -I -B replay.py` passed all nine open intervals using 55-digit directed Decimal arithmetic, enclosing the correctly rounded square roots and logarithms by adjacent decimals. The fidelity and Helstrom formulas used in Theorem 9.3 are standard quantum testing identities. The scope of (9.1) is equation (7) of the approved proof. Both squared scores in the witness are strictly below one. The bounded-dimension compression question for a strict margin above squared score six and the assertion $C(2)=6$ remain open.

## 追加锚（本行以下为增补区）

## 10. Protected compression, exact reverse transport and binary decision comparison

This batch extends Theorems 9.1 and 9.3 with spectral protection and ordinary Petz reverse transport. It computes the optimal binary simulation errors for Proposition 9.2 and gives a separate entropy-exact compression with strict improvement of the recomputed binary experiment. Use the notation of Section 9, including full trace norms, natural logarithms and the actual deficits. The prior Section 8 problem remains open.

**定理 10.1（Exact reverse benchmark and protected spectral threshold）。** Allow any environment-local CPTP map $\Phi=\Phi_E\otimes\mathrm{id}_B$ from $E\otimes B$ to $E'\otimes B$, and put $T'=\operatorname{Tr}_{E'}$. Define $\rho',\sigma',Y',r',\Delta'$ as in Theorem 9.1. Then $T'\Phi=T$, $0\le\Delta'\le\Delta$, and a common CPTP channel $\mathcal A$ from the compressed space to the original space has

$$
\begin{aligned}
\mathcal A_0(W)&=\sqrt\sigma\,\Phi^\dagger((\sigma')^{-1/2}W(\sigma')^{-1/2})\sqrt\sigma,\\
\mathcal A(W)&=\mathcal A_0(W)+\operatorname{Tr}((I-s')W)\tau,\qquad s'=\operatorname{supp}\sigma',
\end{aligned}
$$

where $\tau$ is any fixed original density and the inverse uses the support. The supported ordinary Petz maps compose as $R_{\sigma,T}=\mathcal A R_{\sigma',T'}$ on the retained support. In particular

$$
\mathcal A(\sigma')=\sigma,\qquad \mathcal A(Y')=Y,\qquad
r'\ge r-\|\rho-\mathcal A(\rho')\|_1.
\tag{10.1}
$$

For the projection and one-flag compressor of Theorem 9.1, let $R$ be a joint projection satisfying $R\le\operatorname{supp}\sigma$, $[R,\sigma]=0$ and $R\le\Pi=J\otimes I_B$. Put $e_R=\operatorname{Tr}(\rho(I-R))$ and $w_R=\operatorname{Tr}(Y(I-R))$. Then

$$
\begin{aligned}
(\mathcal A\Phi)(RXR)&=RXR\quad\text{for every joint operator }X,\\
\|\rho-\mathcal A(\rho')\|_1&\le \min(2,4\sqrt{e_R}),\\
a&\le 2\sqrt{w_R},\qquad w_R=\operatorname{Tr}(M\sigma(I-R)),\\
|r-r'|&\le 2\sqrt{w_\rho(1-w_\rho)}+2w_\rho+4\sqrt{w_R}
\le 2\sqrt{e_R}+2e_R+4\sqrt{w_R}.
\end{aligned}
\tag{10.2}
$$

Here $a$ and $w_\rho$ are the quantities of Section 9. For $d=\dim B$, let $\Omega=\sum_\lambda E_\lambda\rho E_\lambda$ be the pinching by the spectral projections of $\sigma$, and $e_k=1-\sum_{j=1}^k\lambda_j^\downarrow(\Omega)$, padding by zero eigenvalues. For every nonnegative integer $k$ there is a projection $J$ of rank at most $dk$ with $\dim E'\le dk+1$ and $r'\ge r-4\sqrt{e_k}$. In retained dimension two, for $\eta>0$ and $\Delta>0$ the sufficient strict threshold is

$$
\frac{r^2}{\Delta}>6+\eta,\qquad
e_k<\frac{(\sqrt{6+\eta}-\sqrt6)^2}{16}\Delta
\quad\Longrightarrow\quad
\Delta'>0,\qquad \frac{(r')^2}{\Delta'}>6 .
\tag{10.3}
$$

For any prescribed $J$ let $B_J=(\Pi\sigma\Pi)|_{\Pi}$ and use its support inverse to form $V_J=\sqrt\sigma\,\Pi B_J^{-1/2}\Pi$ (with the inverse extended by zero off the kept space). Then $\zeta_J=1-|\operatorname{Tr}(\rho V_J)|^2\ge w_\rho$ and $r'\ge r-2\sqrt{\zeta_J}$. In (10.3) the spectral condition can alternatively be replaced by $\zeta_J<(\sqrt{6+\eta}-\sqrt6)^2\Delta/4$.

Proof. Support containment gives $\rho\le c_0\sigma$ and hence $\rho'\le c_0\sigma'$. The marginals are preserved and joint data processing gives the deficit inequality. The formula for $\mathcal A_0$ is CP and its trace is $\operatorname{Tr}(s'W)$ by trace duality. The complement preparation term completes the trace. If $V_i$ are Kraus operators of $\Phi$, positivity of their contributions to $\sigma'$ gives $s'V_i\sqrt\sigma=V_i\sqrt\sigma$. Substituting the compressed ordinary Petz formula for any retained operator cancels the two inverse roots against the square roots, leaving $s'$ on either side of the lifted retained operator. Those projections disappear inside the Kraus sandwiches by the preceding identity. Since $\Phi^\dagger(I_{E'}\otimes L)=I_E\otimes L$ for every retained matrix $L$, this proves composition. Substitution of $Q$ and $P$ yields the two identities in (10.1), and contraction and the triangle inequality give its residual bound.

For spectral protection, $B_JR=RB_J=\sigma R$ on the kept space. Thus $B_J^{-1/2}R=\sigma^{-1/2}R$ and substitution into the kept part of the reverse map fixes every $RXR$. With $\Lambda=\mathcal A\Phi$, write $\rho-R\rho R=(I-R)\rho+R\rho(I-R)$. Hilbert–Schmidt Cauchy–Schwarz after factoring $\sqrt\rho$ bounds its trace norm by $2\sqrt{e_R}$. Since $\Lambda$ fixes $R\rho R$, the contraction estimate for the difference gives $\|\rho-\Lambda(\rho)\|_1\le4\sqrt{e_R}$.

For the weighted comparison decompose $\sigma=\sigma_0+\sigma_1$ with $\sigma_0=R\sigma R$ and $\sigma_1=(I-R)\sigma(I-R)$. The summands have orthogonal supports. Compression fixes $\sigma_0$ and $\Phi(\sigma_1)$ is orthogonal to $R$ in the common flagged embedding. Their square roots therefore add separately before and after compression. The common head cancels in the weighted root difference, and both tail amplitudes have squared Hilbert–Schmidt norm $\operatorname{Tr}(M\sigma_1)=w_R$ by the adjoint identity. Commutation of $R$ and $\sqrt\sigma$ proves the equality with the benchmark tail. The amplitude bound follows by the triangle inequality. The two normalized amplitudes give $\|Y-Y'\|_1\le2a$ as in Theorem 9.1. For $\rho-\rho'$ the removed off-diagonal blocks have total trace norm at most $2\sqrt{w_\rho(1-w_\rho)}$ by factoring through $\sqrt\rho$. The discarded diagonal block and the added positive flag block each have trace $w_\rho$. This gives (10.2) by the reverse triangle inequality and $w_\rho\le e_R$. In particular, to protect both weights one may pinch $(\rho+2Y)/3$ by $\sigma$ and choose its leading common eigenvectors. For a commuting $R$ with $u_R=(e_R+2w_R)/3$, (10.2) gives $|r-r'|\le6\sqrt{u_R}+6u_R$ by Cauchy–Schwarz.

The operator $\Omega$ commutes with $\sigma$ and is supported on its positive support. Choose $R$ from a common eigenbasis on that support, taking the first $k$ eigenvectors of $\Omega$ or the whole support if $k$ exceeds its dimension. Then $e_R=e_k$. Expanding these vectors in a retained basis of size $d$ gives at most $dk$ environment coordinates spanning a space whose projection $J$ protects $R$. This includes $k=0$, where the source and benchmark after compression both equal $P$ and the deficit is zero. For a positive spectral cutoff of $\sigma$ the same reasoning applies to its spectral projection, with the corresponding source and benchmark weights in (10.2). A cutoff at zero may use the positive support. Under the strict condition in (10.3), (10.1)–(10.2) imply $r'>\sqrt{6\Delta}\ge\sqrt{6\Delta'}$. If $\Delta'=0$, supported Petz equality for $T'$ forces $\rho'=Y'$, a contradiction.

The kept-to-kept branch of $\Lambda$ has Kraus operator $V_J$. Its adjoint product is the kept reference support projection on $\Pi$. Since $\rho\le c_0\sigma$, $\operatorname{Tr}(\rho V_J^\dagger V_J)=1-w_\rho$. Cauchy–Schwarz gives $\zeta_J\ge w_\rho$. For a purification of $\rho$, the squared overlap of the original purification with its image by $\Lambda$ is the sum of $|\operatorname{Tr}(\rho V)|^2$ over Kraus operators $V$ of $\Lambda$. It is at least $1-\zeta_J$. The pure-state fidelity–trace bound for a pure density and an arbitrary density, followed by partial-trace contraction, gives $\|\rho-\Lambda(\rho)\|_1\le2\sqrt{\zeta_J}$. Applying (10.1) proves the alternate condition by the same threshold argument.

**定理 10.2（Reverse transport of the actual tensor-power experiment）。** For every integer $N\ge1$ define the ordered binary experiments $O_N=(\rho^{\otimes N},Y^{\otimes N})$ and $C_N=((\rho')^{\otimes N},(Y')^{\otimes N})$ on their actual joint carriers. The copywise compression uses independent flags when $\Phi$ is the compressor of Section 9. Define directed deficiency for any two ordered binary experiments $U=(U_0,U_1)$ and $V=(V_0,V_1)$ by

$$
\delta(U\to V)=\inf_{\Gamma\ {\rm CPTP}}\max_{i=0,1}\|\Gamma(U_i)-V_i\|_1.
$$

For the hypotheses of Theorem 10.1, the product reverse channel $\mathcal A_N=\mathcal A^{\otimes N}$ sends both compressed benchmark and reference exactly to the original tensor powers. In the protected projection setting put $e_N=1-(1-e_R)^N$ and $g=(1-2w_R)_+$. With $q_N=\|\rho^{\otimes N}-\mathcal A_N((\rho')^{\otimes N})\|_1$,

$$
\begin{aligned}
\delta(C_N\to O_N)&\le q_N\le \min(2,4\sqrt{e_N}),\\
q_N&\le 2\sqrt{1-(1-2e_N)_+^2},\\
\|\Phi^{\otimes N}(Y^{\otimes N})-(Y')^{\otimes N}\|_1
&\le 2\sqrt{1-g^{2N}}\le\min(2,4\sqrt{Nw_R}).
\end{aligned}
\tag{10.4}
$$

For any prior $\pi$ on the first hypothesis and any finite decision problem with losses in $[0,1]$, the infimum of Bayes risk over collective POVMs on $C_N$ is at most the corresponding risk on $O_N$ plus $\pi q_N/2$. Along positive-deficit families with bounded $N\Delta$, $e_R=o(\Delta)$ suffices for vanishing reverse simulation error. With the additional condition $w_R=o(\Delta)$ the prescribed forward simulation error vanishes as well.

Proof. Ordinary Petz benchmarks tensorize by multiplicativity of partial traces, roots and support inverses. The product channel has exact benchmark and reference recovery by (10.1). Also $(\mathcal A_N\Phi^{\otimes N})(R^{\otimes N}XR^{\otimes N})=R^{\otimes N}XR^{\otimes N}$ on every joint operator, by expanding within the protected subspace in tensor matrix units. The protected source tail equals $e_N\le Ne_R$. The gentle estimate of Theorem 10.1 gives the first bound. The Kraus operator $V_J$ is a contraction with $V_J R=R$ and $V_J^\dagger R=R$, the second identity following from contraction and the first. Hence $V_J^{\otimes N}$ is the identity on $R^{\otimes N}$, with zero cross blocks and complementary norm at most one. The real part of its expectation under $\rho^{\otimes N}$ is at least $1-2e_N$. The purification argument of Theorem 10.1 gives the second bound. For the forward estimate the normalized amplitudes have real overlap $1-a^2/2\ge1-2w_R$, giving root fidelity at least $g$. Fidelity multiplicativity, the fidelity–trace bound and contraction under the compressor give the forward estimate on the actual output. The source maps forward exactly. More precisely, for $F=f(\Phi Y,Y')$ the forward benchmark tensor error vanishes along a sequence exactly when $N(1-F)\to0$, by $2(1-F^N)\le\|(\Phi Y)^{\otimes N}-(Y')^{\otimes N}\|_1\le2\sqrt{1-F^{2N}}$.

For a POVM on $O_N$, its pullback by $\mathcal A_N^\dagger$ is a POVM on $C_N$. Each hypothesis contributes an expected loss given by an effect between zero and the identity, namely the sum of POVM effects weighted by the loss for that hypothesis. Its change in expectation is bounded by half the full trace error since the state error is traceless. The benchmark error is zero, yielding the prior-weighted assertion. Taking infima and using $e_N\le Ne_R$ proves the limits. A single global projection onto $J^{\otimes N}$ followed by one external flag is also allowed in Theorem 10.1, with $e_R,w_R$ replaced by $1-(1-e_R)^N,1-(1-w_R)^N$. Its benchmark is recomputed on that global-flag space. Both copy constructions have retained dimension $d^N$.

**定理 10.3（Exact deficiency for two pure hypotheses）。** Let $U_i=P_{u_i}$ and $V_i=P_{v_i}$ be pairs of unit-vector densities on arbitrary nonzero finite-dimensional carriers. For $a_0=|\langle u_0,u_1\rangle|$, $b_0=|\langle v_0,v_1\rangle|$ and $s_c=\sqrt{1-c^2}$, one has

$$
\delta(U\to V)=(s_{b_0}-s_{a_0})_+,
\tag{10.5}
$$

with attainment by a common CPTP map on the full carriers.

Proof. The trace norms of the pure contrasts are $2s_{a_0}$ and $2s_{b_0}$, using the two-dimensional span and determinant of the difference. Contractivity and the triangle inequality give the lower bound. Rephase the second vector in each pair for real nonnegative overlap. For any such pair $(z_0,z_1)$ with overlap $c<1$, its orthonormal sum and difference vectors are $(z_0+z_1)/\sqrt{2(1+c)}$ and $(z_0-z_1)/\sqrt{2(1-c)}$. Let the map from $\mathbb C^2$ into the carrier with these columns be denoted by $U_z$. For $c=1$ take columns $z_0,0$. On the canonical qubit the two pure projectors are $(I+(-1)^i s_c X+c Z)/2$, where $X$ interchanges coordinates and $Z=\operatorname{diag}(1,-1)$. Their images by $U_z$ give the original states also at $c=1$.

If $a_0\ge b_0$, $a_0>0$ and $b_0<1$, use $U=U_u$, $V=U_v$, $P_U=UU^\dagger$, $p_0=(1+b_0/a_0)/2$ and any fixed target density $\tau$. The channel is

$$
\Gamma(W)=p_0 VU^\dagger WUV^\dagger
 +(1-p_0)VXU^\dagger WUXV^\dagger
 +\operatorname{Tr}((I-P_U)W)\tau.
\tag{10.6}
$$

The first two Kraus adjoint products sum to $P_U$ because $V^\dagger V=I$. The last term is CP with Kraus adjoint products summing to $I-P_U$, as is seen by taking a spectral decomposition of $\tau$ and a basis of the complementary input subspace. On the input span the canonical transformation fixes the $X$ coefficient and scales the $Z$ coefficient by $b_0/a_0$. Both output differences have eigenvalues $\pm(s_{b_0}-s_{a_0})/2$, proving attainment including the rank-one input encoding with $a_0=1$.

If $a_0\le b_0$ and $b_0>0$, use unit ancilla vectors $\eta_0=(1,0)$ and $\eta_1=(a_0/b_0,\sqrt{1-(a_0/b_0)^2})$. The product vectors $v_i\otimes\eta_i$ have the same Gram matrix as the $u_i$. The linear map $W_0u_i=v_i\otimes\eta_i$ is consequently well-defined and isometric on their span. Extend it by zero on the complement and send $W$ to $\operatorname{Tr}_{\rm anc}(W_0WW_0^\dagger)+\operatorname{Tr}((I-P_U)W)\tau$. The partial trace Kraus adjoint products sum to $P_U$ and the complement term supplies the remainder. This maps both hypotheses exactly. At $a_0=b_0=0$ a span isometry with the same complement term gives exactness. At $b_0=1$ the constant channel to $V_0$ also suffices, including the one-dimensional target. These cases exhaust the overlap endpoints.

**定理 10.4（Optimal directed errors for Proposition 9.2）。** Use precisely the states $v,h,d$ and the slopes $\alpha,1/2,\beta$ of Proposition 9.2. Write $c_h=|\langle v,h\rangle|$, $c_d=|\langle v,d\rangle|$, $c_{hd}=|\langle h,d\rangle|$. For every integer $N\ge1$,

$$
\begin{aligned}
\delta(O_N\to C_N)&=0,\\
\delta(C_N\to O_N)&=\delta_N=\sqrt{1-c_h^{2N}}-\sqrt{1-c_d^{2N}}>0,\\
B_N&=2\sqrt{1-c_{hd}^{2N}} .
\end{aligned}
\tag{10.7}
$$

With the added constraint that a simulator preserve the retained input marginal on the benchmark hypothesis, the optimum in each direction is $B_N$. This includes all collective environment-only CPTP channels with the identity on the retained factors. In particular $\delta_N\le B_N/2<B_N$. For an arbitrary finite decision set and losses in $[0,1]$, the compressed optimal risk minus the original optimal risk lies in $[0,\delta_N/2]$, and its supremum over such problems and priors is $\delta_N/2$.

Proof. The actual benchmarks from the two references are the pure kept states of Proposition 9.2. The overlap of real unit vectors of positive first coordinate and slopes $x,y$ is $(1+xy)/\sqrt{(1+x^2)(1+y^2)}$. The angle order $0<\alpha<\beta<1/2$ gives $0<c_h<c_d<1$ and $0<c_{hd}<1$. Tensorization gives overlaps $c_h^N,c_d^N$ and Theorem 10.3 yields (10.7). Explicitly for reverse simulation let the input isometry $U$ have sum and difference columns of the two vectors $(|0\rangle\otimes v)^{\otimes N},(|0\rangle\otimes d)^{\otimes N}$ in the compressed kept block, and the target isometry $V$ have the columns from $(|0\rangle\otimes v)^{\otimes N},(|0\rangle\otimes h)^{\otimes N}$ on the original carrier. In (10.6) take $p_0=(1+(c_h/c_d)^N)/2$ and $\tau=\rho^{\otimes N}$ to obtain both errors equal to $\delta_N$. The exact forward channel is the ancillary construction in Theorem 10.3 with the spans interchanged, ancilla overlap $(c_h/c_d)^N$ and target complement density $(\rho')^{\otimes N}$. The maps use the joint pair spans and act also on the unused flag coordinates through the complement term. The one-copy exact forward channel can also be tensorized. Since the two nonorthogonal inputs have distinct pure outputs, an exact measure-and-prepare realization would require disjoint outcome laws to prepare them, which trace contractivity forbids.

Under retained-benchmark-marginal preservation, the partial trace of the benchmark error already has norm $B_N$ by the pure trace-distance formula. The physical product compressor and Section 9 decoder attain this bound in their respective directions since they fix the kept block and send the source exactly. The triangle inequality on the retained pure densities gives $2\delta_N\le B_N$. Thus an unrestricted exact forward simulator must change the benchmark retained marginal, and any optimal unrestricted reverse simulator changes it as well. Both environment marginals of each pair are the same kept pure factor. An environment-only measurement therefore has the same law on both hypotheses.

For a pure pair of overlap $c$ and prior $\pi\in[0,1]$ on the first hypothesis, the optimum binary zero-one loss is

$$
e(c,\pi)=\frac{1-\sqrt{1-4\pi(1-\pi)c^2}}{2}.
\tag{10.8}
$$

Indeed on the span the prior-weighted difference has trace $2\pi-1$ and determinant $-\pi(1-\pi)(1-c^2)$, and the positive spectral projector maximizes the correct decision probability against effects between zero and the identity. The scalar cases at prior or overlap endpoints give the same formula. Taking $c=c_h^N,c_d^N$ proves a strictly positive risk gap at every interior prior. Rationalizing the difference of square roots shows that it increases with $4\pi(1-\pi)$, so its maximum is $\delta_N/2$ at $\pi=1/2$. For general bounded losses the exact forward channel allows every compressed decision to be reproduced on the original pair. Conversely, pullback through the reverse optimizer increases each conditional loss by at most $\delta_N/2$ times its maximum loss, by the effect estimate in Theorem 10.2. This yields the risk bound, with the maximum attained by equal-prior binary loss. It is also the classical decision-procedure deficiency in the half-trace-norm convention for this pair. At fixed interior prior and fixed states, (10.8) gives $e(c^N,\pi)\sim\pi(1-\pi)c^{2N}$. The two Chernoff rates are $-2\log c_h$ and $-2\log c_d$, respectively, and $\delta_N\sim c_d^{2N}/2$ while $B_N\to2$.

For the faithful approximation of Proposition 9.2, these directed deficiencies converge at each fixed $N$. Indeed changing both pairs changes the objective of every common CPTP simulator by at most the sum of the maximum trace distances within the two perturbed pairs, by contraction and triangle inequalities. This bound passes to the infima, and tensor powers converge by telescoping. The retained-marginal-preserving optima also converge to $B_N$ by the partial-trace lower bound and the errors of the prescribed compressor and decoder. The strictly positive reverse deficiency and strict fixed-interior-prior testing gap persist sufficiently near the limiting pure model at each fixed $N$.

**定理 10.5（Entropy-exact compression and strict reverse decision comparison）。** In the general setting of Theorem 10.1, assume $D(\rho\Vert\sigma)=D(\rho'\Vert\sigma')$. Then $\Delta'=\Delta$ and $\mathcal A(\rho')=\rho$ by supported Petz equality, so $r'\ge r$ and for $\Delta>0$ the squared score cannot decrease. In every finite tensor power the common channel $\mathcal A_N$ simulates the original actual binary experiment exactly from the compressed experiment. In particular $\delta(C_N\to O_N)=0$ and every Bayes risk for arbitrary collective POVMs and finite decisions weakly decreases under this compression.

For a prior $\pi$ let $Z'_N=\pi(\rho')^{\otimes N}-(1-\pi)(Y')^{\otimes N}$ and $Z_N=\pi\rho^{\otimes N}-(1-\pi)Y^{\otimes N}$. With Jordan parts $(Z'_N)_+,(Z'_N)_-$, equality of the two Helstrom risks holds precisely when

$$
\mathcal A_N((Z'_N)_+)\,\mathcal A_N((Z'_N)_-)=0 .
\tag{10.9}
$$

There is a strict example of this entropy equality with faithful joint reference on $\mathbb C^2\otimes\mathbb C^2$ and environment dephasing. It has pure source, positive deficit and $r'>r$. At every finite $N$ and every interior prior the compressed actual error is strictly lower. Its genuine projection-and-one-flag extension with environment dimensions three to two also has faithful reference and the same strict testing property.

Proof. Exact recovery of the source follows from the equality theorem on compatible supports. The reverse recovery of the benchmark and reference follows from (10.1). Hence contractivity orders the residuals and the adjoint POVM pullback reproduces all conditional laws at each $N$. For any Hermitian $Z'=Z'_+-Z'_-$ put $U=\mathcal A_N(Z'_+)$ and $V=\mathcal A_N(Z'_-)$. The trace norm equals $\operatorname{Tr}U+\operatorname{Tr}V$ exactly when these positive operators have orthogonal supports. In the equality direction, take a norming Hermitian contraction $H$ for $U-V$. The nonnegative traces $\operatorname{Tr}((I-H)U)$ and $\operatorname{Tr}((I+H)V)$ sum to zero, and their vanishing puts the respective supports in the $+1$ and $-1$ eigenspaces of $H$. Orthogonality gives the converse by simultaneous diagonalization. Since the Helstrom value is $(1-\|Z_N\|_1)/2$ by maximizing the contrast over effects, this proves (10.9). In Kraus terms, equality holds exactly when every Kraus image of the positive support is orthogonal to every Kraus image of the negative support. This follows because a sum of positive operators has support equal to the span of their supports. If also $\Phi(Y)=Y'$, the two channels map the actual hypotheses in both directions, giving equality of their decision regions.

For the strict example work in environment-first order and let $J_0,J_1$ be the embeddings of the retained $\mathbb C^2$ into environment levels zero and one. Write $e_0,e_1$ for the retained coordinate vectors and set

$$
H_*=\operatorname{diag}(2,1),\qquad G_*=\operatorname{diag}(0,1),\qquad
C_*=\begin{pmatrix}2&1\\1&2\end{pmatrix},\qquad
S_*=\frac1{\sqrt{17}}\begin{pmatrix}H_*&G_*\\G_*&C_*\end{pmatrix}.
$$

The Schur complement of $H_*$ in the unnormalized block matrix is $\begin{pmatrix}2&1\\1&1\end{pmatrix}>0$, so $S_*>0$. Take $\sigma=S_*^2$, $u=J_0e_0$, $\rho=P_u$. Multiplication gives the kept, cross and second diagonal blocks of $17\sigma$ as

$$
\operatorname{diag}(4,2),\qquad\begin{pmatrix}0&0\\1&3\end{pmatrix},\qquad
\begin{pmatrix}5&4\\4&6\end{pmatrix}.
$$

Their diagonal traces sum to $17$, proving normalization and faithfulness. Compress by dephasing the two environment levels, labeling the second level as the flag. Thus $\sigma'=D_*^2\oplus F_*$ where $D_*=\operatorname{diag}(2,\sqrt2)/\sqrt{17}$ and $F_*=\begin{pmatrix}5&4\\4&6\end{pmatrix}/17$. The joint source remains the same pure kept state and its eigenvalue in each reference is $4/17$, giving $D(\rho\Vert\sigma)=D(\rho'\Vert\sigma')=\log(17/4)$. The retained marginals are $P=P_{e_0}$ and $Q=M_*/17$ with $M_*=\begin{pmatrix}9&4\\4&8\end{pmatrix}$. Put $l=Q^{-1/2}e_0$. By the two-by-two square-root identity in Proposition 9.2,

$$
l_0>0,\qquad z=l_1/l_0=-4/(8+\sqrt{56})\in(-1/3,0),
\qquad l_0+3l_1>0,\qquad l^\dagger Ql=1.
$$

The eigenvalues of $M_*$ are $(17\pm\sqrt{65})/2$ and their weights in $e_0$ are $(1\pm1/\sqrt{65})/2$. Consequently

$$
\Delta=\Delta'=\frac12\left[
(1+1/\sqrt{65})\log\frac{17+\sqrt{65}}8+
(1-1/\sqrt{65})\log\frac{17-\sqrt{65}}8
\right]>0 ,
$$

because both log arguments exceed one.

The recomputed benchmark has two orthogonal flag blocks $Y'=|a_*\rangle\langle a_*|\oplus|b_*\rangle\langle b_*|$ with $a_*=D_*l$, $b_*=\sqrt{F_*}l$, and $\|a_*\|^2+\|b_*\|^2=1$. The original benchmark is $Y=|S_*J_0l\rangle\langle S_*J_0l|+|S_*J_1l\rangle\langle S_*J_1l|$. The reverse Kraus embeddings on the two blocks are $L_0=S_*J_0 D_*^{-1}$ and $L_1=S_*J_1 F_*^{-1/2}$, both isometries by the displayed diagonal blocks. Their cross vector is

$$
L_0^\dagger L_1 b_*=D_*^{-1}J_0^\dagger\sigma J_1 l
 =c_* e_1,\qquad c_*=(l_0+3l_1)/\sqrt{34}>0 .
\tag{10.10}
$$

For every finite $N\ge1$ and interior prior, the all-kept block of $Z'_N$ is the difference of positive rank-one terms $\pi P_{e_0^{\otimes N}}-(1-\pi)|a_*^{\otimes N}\rangle\langle a_*^{\otimes N}|$. Their vectors are independent since both entries of $a_*$ are nonzero. The determinant of the difference on their span is negative, by expanding the second vector in the first vector and its orthogonal complement. It has one positive eigenvector $w_N=\alpha_N e_0^{\otimes N}+\beta_N a_*^{\otimes N}$ with $\beta_N\ne0$, because $\langle a_*^{\otimes N},e_0^{\otimes N}\rangle\ne0$ and the first vector is neither parallel nor orthogonal to the second. The sector with the first copy flagged and the others kept contributes the nonzero negative ket $b_*\otimes a_*^{\otimes(N-1)}$. Under the respective Kraus products the inner product of these positive and negative kets equals

$$
\langle w_N,c_* e_1\otimes a_*^{\otimes(N-1)}\rangle
=c_*\overline{\beta_N}\,\overline{(a_*)_1}\,\|a_*\|^{2(N-1)}\ne0 .
$$

By (10.9) the contraction under $\mathcal A_N$ is strict, so the compressed Helstrom error is strictly lower. At endpoint priors both errors vanish. At equal priors and one copy this gives $r'>r$. For all finite $N$, any forward CPTP simulator has error at least $\big(\|(\rho')^{\otimes N}-(Y')^{\otimes N}\|_1-\|\rho^{\otimes N}-Y^{\otimes N}\|_1\big)/2>0$ by contraction and the triangle inequality. The physical pushforward $\Phi(Y)$ has faithful blocks since $H_*l,G_*l$ are independent and $G_*l,C_*l$ are independent. The recomputed $Y'$ has rank two. The original pure source $u$ lies outside the support spanned by $S_*J_0l,S_*J_1l$, since $S_*u$ is proportional to $u$ and $l$ is nonparallel to $e_0$. Thus recovery of the physical transported pair $(\rho',\Phi(Y))$ is also impossible, since $\rho'\le c\Phi(Y)$ for a finite $c$ would imply the corresponding support containment of their recovered images.

For an actual reduction of dimension three to two let $0<\theta<1$, add an isolated environment level two and set $\sigma_\theta=(1-\theta)\sigma\oplus\theta Q$ with source $u$ supported on level zero as before. Keep level zero and send levels one and two into the same external flag by the channel of Theorem 9.1. This has faithful reference and retained marginal $Q$, and the source eigenvalue in both references is $(1-\theta)4/17$. The joint relative entropy is preserved and the deficit is $\Delta_\theta=\Delta-\log(1-\theta)>0$. The compressed reference has kept root $D_\theta=\sqrt{1-\theta}\,D_*$ and flag block $F_\theta=(1-\theta)F_*+\theta Q$. Its two benchmark vectors are $a_\theta=D_\theta l$ and $b_\theta=\sqrt{F_\theta}l$. The kept reverse Kraus operator $\sqrt{\sigma_\theta}J_0D_\theta^{-1}$ is an isometry. One of the flag reverse Kraus operators is $\sqrt{\sigma_\theta}J_1 F_\theta^{-1/2}$, using level one. Its action on $b_\theta$ gives $\sqrt{\sigma_\theta}J_1l$. The cross vector in (10.10) is now $\sqrt{1-\theta}\,c_* e_1$. Both coordinates of $a_\theta$ remain nonzero. The entire tensor-power overlap argument applies with these substituted vectors, selecting that flag Kraus branch and the kept isometries for the other factors. The nonorthogonal images persist in the positive Kraus sums regardless of the additional flag branch. This proves strict comparison at all finite copy counts and interior priors for each fixed $\theta$.

For either fixed reference, mixing the source with the reference as $\rho_t=(1-t)\rho+t\sigma$ (or with $\sigma_\theta$) gives faithful joint pairs at $0<t<1$. The reverse channel recovers the mixture exactly, so two-way data processing proves entropy equality. By linearity of the retained ordinary Petz map, the recomputed benchmarks mix with their respective references in the same proportions. The one-copy residuals scale by $1-t$, preserving strictness and positivity and hence positive deficits by supported equality. For any fixed $N$ and interior prior, strict testing persists for sufficiently small $t>0$ by continuity of the tensor contrasts. The pure-source all-prior conclusion is for the unmixed witness. For fixed positive mixing in finite dimensions the hypotheses are faithful and sufficiently close to an endpoint prior both contrasts are sign-definite, yielding the same trivial risk.

**命题 10.6（Limits of the comparison criteria）。** Under the hypotheses of Theorem 10.1 without entropy equality, write $g_N(\pi)=\|Z'_N\|_1-\|\mathcal A_N(Z'_N)\|_1$ and $q_N$ as in Theorem 10.2. Then

$$
g_N(\pi)\ge0,\qquad
\left|\|Z'_N\|_1-\|Z_N\|_1-g_N(\pi)\right|\le \pi q_N,\qquad
q_N\le\min(2,Nq_1).
$$

In particular $g_N(\pi)>\pi q_N$ suffices for strict improvement of binary testing by compression even with approximate source recovery. Also, if a hypothetical positive-deficit witness has $r^2/\Delta>6+\eta$ for $\eta>0$, adjoining a common maximally mixed environment spectator of dimension $s$ gives the same score while its protected spectral tail at every fixed joint rank $k$ tends to one as $s\to\infty$.

Proof. Contractivity proves nonnegativity of $g_N$. The benchmark is recovered exactly, so the difference between $Z_N$ and $\mathcal A_N(Z'_N)$ has trace norm $\pi q_N$. Telescoping the product densities proves the last bound. For the spectator, let $\omega_s=I_s/s$ and tensor it with both original states, permuting it into the environment. Product entropy cancellation, trace-norm multiplicativity and the Petz root formula show that $\Delta,r$ are preserved and the benchmark becomes $Y\otimes\omega_s$. The pinched source becomes $\Omega\otimes\omega_s$ because the distinct eigenvalues of the joint reference are those of $\sigma$ scaled by $1/s$, with corresponding projections $E_\lambda\otimes I_s$. Its top-$k$ mass is at most $k\|\Omega\|_\infty/s$. The conditional obstruction pertains to a rank bound obtained solely from such normalized spectral tails. For example a projection keeping the whole original environment and a fraction $\alpha>0$ of spectator coordinates gives $r'=\alpha r$ and $\Delta'=\alpha\Delta$, by direct sum decomposition of the kept product block and the flag pair $P,Q$. Its squared score is $\alpha r^2/\Delta$. Discarding the common spectator by partial trace itself is an entropy-exact environment compression.

### 10.7 Sources, scope and verification

Theorems 10.1–10.2 and the spectral-tail limitation in Proposition 10.6 use “A spectral-tail theorem sufficient to retain a score above six” and its independent ordinary proof of same-copy reverse transport. The supplied research directory is *petz-weighted-environment-truncation-review*. Its answer.txt has SHA-256 1749851617140073627f4871f69e82e601f92e3fe814894e3f7f85ad6aad5b86 and its independent-review-result.json has SHA-256 90dadef79dd41f85aadccea2b71ba43935c3c09dc36c8ea466ffb807176c8643. The approved review run is 51abfd80ed1276406cab9410.

Theorems 10.3–10.4 use “Exact binary quantum experiment deficiency for the weighted Petz obstruction” in *petz-weighted-truncation-binary-deficiency*. The approved proof.txt has SHA-256 07ca5ee995e9611c29af06224ddf1a5676310f7b8ddfbb228028deb9f31bcd6d and its independent-review-result.json has SHA-256 1130f0e8416c2eb49840e9782d31f4fc57f64e822159418ddbdc6c5b32ffe882. The approved review run is 57c79550b610f3aa2da4822e. Its pinned finite matrix replay tested the actual pair and channels for $N=1,2,3$ with endpoint and unequal-carrier cases. Independent exact arithmetic certified the scalar enclosures. In particular the one-copy reverse unhalved deficiency is approximately $0.0343183305783$, the maximum bounded-loss risk gap is $0.0171591652892$ and the retained-marginal-preserving unhalved deficiency is $0.0690038604283$.

Theorem 10.5 and the approximate testing bound in Proposition 10.6 use “Entropy-exact environment compression and ordinary Petz testing” in *petz-entropy-exact-compression-score*. The approved proof.txt has SHA-256 98777ba77c725ffe7ab80987553020b772f1446684852044242e34b5bc6e4dfe and its independent-review-result.json has SHA-256 89f20da3d7696c66b4a68c73b0d355141aa926d75139be77d0551e36a6353810. The approved review run is dfd70c403cf0eb111c9580e2. The pinned rational replay and independent matrix calculation certified the base dephasing values $0.966719838800<r<0.966719838802$, $0.966849221413<r'<0.966849221415$ and $0.690326352952<\Delta<0.690326352955$. The corresponding squared scores lie in $(1.35377599,1.35377601)$ and $(1.35413838,1.35413841)$. The strict analytic overlap proof covers the entire family of finite copy counts and interior priors specified above.

The ordinary proofs and explicit channel constructions are repo-derived, assembled by an sshx implementation worker using the three independently approved research inputs with hashes checked against the receipts. The literature-attested equality and completion ingredients follow Petz, *Sufficient subalgebras and the relative entropy of states of a von Neumann algebra*, CMP 105 (1986), 123–131, and *Sufficiency of channels over von Neumann algebras*, QJM 39 (1988), 97–108, with local source suppliers CanonicalPetzEquality.lean and ReferencePetzChannel.lean cited by the research reviews. The exact pure-state Gram construction is the binary instance of Chefles, Jozsa and Winter, *On the existence of physical transformations between sets of quantum states*, IJQI 2 (2004), 11–21, Theorem 2 [arXiv:quant-ph/0307227](https://arxiv.org/abs/quant-ph/0307227). Related comparison locators are Alberti and Uhlmann, Rep. Math. Phys. 18 (1980), 163–176, and Jenčová, *Comparison of quantum binary experiments*, Rep. Math. Phys. 70 (2012), 237–249, Sections 3–4 [arXiv:1110.4792](https://arxiv.org/abs/1110.4792). The latter identifies the classical decision and testing deficiency conventions, with the general equivalence against every comparator restricted to abelian source experiments. The equality of decision and state-simulation deficiencies here follows from the explicit pure-pair optimizers. The Gram and sum/difference constructions also draw on the local GramIsometryExtension.lean and BinaryPureRecordDecoding.lean source locators. The standard Holevo–Helstrom formula and quantum Chernoff bound of Audenaert et al., Phys. Rev. Lett. 98 (2007), 160501, provide the testing antecedents. The attribution is scoped to the inspected local sources and the review receipts.

The protected-tail threshold gives a conditional finite-dimensional reduction. Every available entropy-exact environment compressor preserves a strict input squared score above six, when such an input exists. The obstruction of Proposition 9.2 has scores below one, and the base faithful-reference example in Theorem 10.5 has scores below two. Uniform bounded-output compression on the strict-score class and the assertion $C(2)=6$ of Section 8 remain outstanding. The current proofs have ordinary mathematical status.

## 追加锚（本行以下为增补区）

## 11. Ordinary Petz benchmark drift under environment erasure

Use the setting of Section 9 with retained qubit $B$, finite environment $E$, and joint densities $\rho,\sigma$ satisfying $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. Write $P=\operatorname{Tr}_E\rho$, $Q=\operatorname{Tr}_E\sigma>0$, and $L=Q^{-1/2}PQ^{-1/2}$. For any CPTP map $T:E\to F$, set $\Phi=T\otimes\mathrm{id}_B$, $\sigma'=\Phi(\sigma)$ and $\rho'=\Phi(\rho)$. The marginals of $\rho',\sigma'$ are still $P,Q$. Put
$$
Y=\sqrt{\sigma}(I_E\otimes L)\sqrt{\sigma},\qquad
Y_0=\Phi(Y),\qquad Y_1=\sqrt{\sigma'}(I_F\otimes L)\sqrt{\sigma'}.
$$
Both benchmarks have trace $\operatorname{Tr}(QL)=1$ and are supported on $\sigma'$. Use ordinary traces, natural logarithms, unhalved trace norms, root fidelity $f(U,V)=\|\sqrt U\sqrt V\|_1$, and $d_{\rm B}^2(U,V)=2(1-f(U,V))$. Write $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$ and $\Delta_T=D(\rho'\Vert\sigma')-D(P\Vert Q)$.

**Theorem 11.1 (The Pauli Gram defect).** For every such pair and channel,
$$
\Gamma=\operatorname{Tr}_B L\bigl(\operatorname{Tr}_F Y_1-\operatorname{Tr}_E Y\bigr)\ge0,
\qquad \|Y_1-Y_0\|_1^2\le\Gamma.
\tag{11.1}
$$
In particular, equality of the retained benchmark marginals at the actual $P$ is equivalent to $Y_0=Y_1$.

Proof. On complex Hilbert–Schmidt spaces let $\mathcal L_\omega,\mathcal R_\omega$ denote left and right multiplication by $\omega$, and let $\mathcal K_\omega(X)=\sqrt\omega X\sqrt\omega$. The block operator with diagonal $\mathcal L_\sigma,\mathcal R_\sigma$ and off-diagonal $\mathcal K_\sigma$ is positive by factoring it with the column $(\mathcal L_\sigma^{1/2},\mathcal R_\sigma^{1/2})^{\mathsf T}$. Conjugate by $\operatorname{diag}(\Phi,\Phi)$. Unital Schwarz for $\Phi^\dagger$ bounds the resulting diagonals above by $\mathcal L_{\sigma'},\mathcal R_{\sigma'}$. For the left diagonal the quadratic form is bounded by $\operatorname{Tr}\sigma\,\Phi^\dagger(XX^\dagger)=\operatorname{Tr}\sigma'XX^\dagger$, and the right diagonal uses $X^\dagger X$ instead.

Write $U=\Phi\mathcal K_\sigma\Phi^\dagger\succeq0$ for the off-diagonal operator. Add $tI$ to the enlarged diagonals to obtain commuting positive definite operators $A_t,B_t$. The Schur complement gives $(A_t^{-1/2}UA_t^{-1/2})^2\preceq A_t^{-1/2}B_t A_t^{-1/2}$. Monotonicity of the positive square root gives $U\preceq A_t^{1/2}B_t^{1/2}$. Let $t\downarrow0$. Thus, including for singular references,
$$
0\preceq\mathcal D:=\mathcal K_{\sigma'}-\Phi\mathcal K_\sigma\Phi^\dagger
\preceq\mathcal K_{\sigma'},\qquad \mathcal D(I)=0.
$$
The identity follows from $\Phi^\dagger(I)=I$ and $\Phi(\sigma)=\sigma'$. For $\widehat L=I_F\otimes L$, the adjoint sends $\widehat L$ to $I_E\otimes L$. Hence $\mathcal D\widehat L=Y_1-Y_0$ and $\Gamma=\langle\widehat L,\mathcal D\widehat L\rangle$. For every Hermitian $H$,
$$
|\operatorname{Tr}H(Y_1-Y_0)|^2\le\Gamma\langle H,\mathcal D H\rangle
\le\Gamma\operatorname{Tr}(\sigma'H^2).
\tag{11.2}
$$
The last step uses $\sqrt{s_i s_j}\le(s_i+s_j)/2$ in a $\sigma'$ eigenbasis. Taking the supremum over Hermitian contractions gives (11.1). The three standard Pauli matrices $X_i$ are unscaled, with $\operatorname{Tr}X_iX_j=2\delta_{ij}$. Their lifts $\widehat X_i=I_F\otimes X_i$ give the real positive semidefinite matrix $G_{ij}=\langle\widehat X_i,\mathcal D\widehat X_j\rangle$. If $L=\ell_0 I+\sum_i\ell_iX_i$, then $\Gamma=\ell^{\mathsf T}G\ell$ by $\mathcal D(I)=0$.

**Theorem 11.2 (Comparison at positive likelihood floor).** If $P\succeq mQ$ for any $m>0$, then
$$
d_{\rm B}^2(Y_0,Y_1)\le\frac{\Gamma}{4m},\qquad
\|Y_0^{\otimes N}-Y_1^{\otimes N}\|_1\le\min\{2,\sqrt{N\Gamma/m}\}
\quad(N\ge1).
\tag{11.3}
$$
There is no lower eigenvalue requirement on $Q$ beyond positivity or on the nonzero spectrum of $\sigma'$.

Proof. Both benchmarks dominate $m\sigma'$. For a POVM $(E_j)$ put $s_j=\operatorname{Tr}\sigma'E_j$, $u_j=\operatorname{Tr}Y_0 E_j$, $v_j=\operatorname{Tr}Y_1 E_j$, omitting $s_j=0$ since $u_j=v_j=0$ there. Apply (11.2) to $H=\sum_j h_j E_j$. Unital Schwarz gives $H^2\preceq\sum_j h_j^2E_j$ for real $h_j$. Taking $h_j=(v_j-u_j)/s_j$ yields $\sum_j(v_j-u_j)^2/s_j\le\Gamma$. Since $u_j,v_j\ge ms_j$, the squared Hellinger distance $\sum_j(\sqrt{u_j}-\sqrt{v_j})^2$ is at most $\Gamma/(4m)$.

On $\operatorname{supp}\sigma'$ measure the spectral projections of $C=Y_0^{-1/2}\sqrt{Y_0^{1/2}Y_1Y_0^{1/2}}\,Y_0^{-1/2}$. Since $Y_1=CY_0 C$, an eigenvalue $c_j$ gives $v_j=c_j^2u_j$. The resulting affinity is $\sum_j\sqrt{u_jv_j}=\operatorname{Tr}(CY_0)=f(Y_0,Y_1)$, giving the Bures bound. In general, fidelity multiplicativity and the trace-distance–fidelity inequality give
$$
\|Y_0^{\otimes N}-Y_1^{\otimes N}\|_1
\le 2\sqrt{1-f(Y_0,Y_1)^{2N}}
\le 2\sqrt{N d_{\rm B}^2(Y_0,Y_1)}.
\tag{11.4}
$$

With prior $w$ on the benchmark, replacing $Y_0^{\otimes N}$ by $Y_1^{\otimes N}$ in the encoded experiment with source $(\rho')^{\otimes N}$ changes every decision risk with losses in $[0,1]$, and hence the optimal risk, by at most $w\|Y_0^{\otimes N}-Y_1^{\otimes N}\|_1/2$. A decision's conditional loss is the expectation of an effect between zero and the identity, and the benchmark difference is traceless. This gives the same comparison in both directions using the identity channel. At equal priors the multiplier is $1/4$. In particular $\Gamma=o(m\Delta)$ suffices along positive-deficit sequences with $N\Delta=O(1)$.

**Theorem 11.3 (Complete erasure of a coherent environment).** For $F=\mathbb C$ and $T=\operatorname{Tr}_E$, set $K=1+\sqrt2$. Then for every joint reference in the stated setting,
$$
d_{\rm B}^2(Y_0,P)\le (K+1/4)\Gamma,\qquad
\|Y_0^{\otimes N}-P^{\otimes N}\|_1\le\min\{2,2\sqrt{(K+1/4)N\Gamma}\}.
\tag{11.5}
$$
This includes singular $P$ and arbitrary reference coherences. In the bounded $N\Delta$ window, $\Gamma=o(\Delta)$ suffices for vanishing benchmark replacement error.

Proof. First let $L=|e\rangle\langle e|/q$ for unit $e$ and $q=\langle e,Qe\rangle$. Use a retained basis starting with $e$ and write the roots in retained-index blocks,
$$
\sqrt\sigma=\begin{pmatrix}A&B_0^\dagger\\ B_0&C_0\end{pmatrix},\qquad
\sqrt Q=\begin{pmatrix}a&\bar b\\ b&c\end{pmatrix}.
$$
Here $A,B_0,C_0$ are environmental Hilbert–Schmidt vectors, with $A,C_0$ Hermitian. Squaring the roots and taking the environmental trace gives
$$
\delta=a^2-\|A\|_2^2=c^2-\|C_0\|_2^2=\|B_0\|_2^2-|b|^2,\qquad
(a+c)b=\operatorname{Tr}((A+C_0)B_0).
$$
The first diagonal entry of the benchmark difference gives $\Gamma=\delta/q^2$. Set $h=(A+C_0)/(a+c)$, so $\|h\|_2\le1$ by $\delta\ge0$ and $\langle h,B_0\rangle=b$. With $t=(1-\|h\|_2^2)|b|^2$, expanding the squared norms gives $\|B_0-bh\|_2^2=\delta-t$ and $\|A-ah\|_2^2=ac(1-\|h\|_2^2)-\delta$. Thus $0\le t\le\delta$ and
$$
\|a B_0-bA\|_2\le a\sqrt{\delta-t}+\sqrt{ac\,t}
\le\sqrt{(a^2+ac)\delta}.
$$
The recomputed state is the projector onto $v=(a,b)^{\mathsf T}/\sqrt q$, where $q=a^2+|b|^2$. The transported state is the partial trace of the first block column times its adjoint, divided by $q$. Its mass on $(-\bar b,a)^{\mathsf T}/\sqrt q$ is therefore $\|aB_0-bA\|_2^2/q^2$. Since $f(Y_0,P)^2=\langle v,Y_0v\rangle$, this proves the rank-one estimate
$$
d_{\rm B}^2(Y_0,P)\le 2(a^2+ac)\Gamma\le K\Gamma.
\tag{11.6}
$$
The last inequality uses $a^2+c^2\le\operatorname{Tr}Q=1$ and the largest eigenvalue $K/2$ of $\left(\begin{smallmatrix}1&1/2\\1/2&0\end{smallmatrix}\right)$.

For general $L$ let $m=\lambda_{\min}(L)\in[0,1]$. At $m=1$, $L=I$ and the benchmarks coincide. Otherwise $L=mI+(1-m)L_*$ with $L_*$ rank one and $\operatorname{Tr}(QL_*)=1$. For any encoder the two benchmarks then mix those for $L_*$ with the shared component $m\sigma'$. Because $\mathcal D(I)=0$, $\Gamma=(1-m)^2\Gamma_*$. Joint concavity of root fidelity bounds the Bures square by $(1-m)d_{\rm B,*}^2$. In complete erasure this gives coefficient $K/(1-m)$. For $0<m<1$, (11.3) also gives $1/(4m)$. Their minimum is bounded by their common value $K+1/4$ at $m=1/(1+4K)$. The endpoint $m=0$ follows from (11.6), and (11.4) gives the tensor bound.

**Theorem 11.4 (Erasure inside retained sectors).** Let $E=\bigoplus_f E_f$ be any finite orthogonal decomposition and $\sigma=\bigoplus_f\sigma_f$. The channel $T$ records $f$ and traces out $E_f$. Then for every supported source, including sources with cross-sector coherences,
$$
d_{\rm B}^2(Y_0,Y_1)\le\min\{2,2^{5/3}\Gamma^{2/3}\}.
\tag{11.7}
$$
The bound is uniform over all sector dimensions and all $Q>0$. The sector hypothesis supplies equal benchmark masses on each retained label.

Proof. For the inclusion $J_f:E_f\hookrightarrow E$, the Kraus operators of $T$ are $|f\rangle\langle j|J_f^\dagger$ over an orthonormal basis $(|j\rangle)$ of each $E_f$. Their adjoint products sum to $I_E$. Put $Q_f=\operatorname{Tr}_{E_f}\sigma_f$ and $q_f=\operatorname{Tr}Q_f$. The benchmark blocks and their common masses are
$$
Y_{0,f}=\operatorname{Tr}_{E_f}\bigl[\sqrt{\sigma_f}(I_{E_f}\otimes L)\sqrt{\sigma_f}\bigr],
\quad Y_{1,f}=\sqrt{Q_f}L\sqrt{Q_f},\qquad p_f=\operatorname{Tr}(LQ_f).
$$
Cyclicity gives $\operatorname{Tr}Y_{i,f}=p_f$ and $\sum_f p_f=\sum_f q_f=1$. Put $\Gamma_f=\operatorname{Tr}L(Y_{1,f}-Y_{0,f})\ge0$ by the half-density comparison for the sector partial trace. Then $\Gamma=\sum_f\Gamma_f$. Zero masses give zero blocks. If $Q_f$ has rank one, positivity confines $\sigma_f$ to the same retained line, so both blocks equal $p_f$ times the projection onto that line.

Take $L=\lambda|e\rangle\langle e|$ first. Then $\lambda\ge1$ by $\operatorname{Tr}QL=1$. On a full-rank branch of positive mass, normalize the reference to $\sigma_f/q_f$ and the likelihood to $q_f L/p_f$. The benchmarks become $Y_{i,f}/p_f$, and the local defect is $q_f\Gamma_f/p_f^2$. For the diagonal entries $a,c$ of $\sqrt{Q_f/q_f}$ in the basis starting with $e$, $a^2\le p_f/(\lambda q_f)$ and $a+c\le\sqrt2$. Multiply (11.6) by $p_f$ and use additivity of root fidelity over direct sums. The contribution to the global Bures square is bounded by
$$
\min\!\left\{2p_f,\,2\sqrt2\,\Gamma_f\sqrt{\frac{q_f}{\lambda p_f}}\right\}
\le 2^{4/3}\Gamma_f^{2/3}(q_f/\lambda)^{1/3}.
$$
The last step is $\min(x,y)\le x^{1/3}y^{2/3}$. Hölder with exponents $3/2,3$ gives the sum bound $2^{4/3}\lambda^{-1/3}\Gamma^{2/3}$. For $m=\lambda_{\min}(L)<1/2$, the mixture argument of Theorem 11.3 costs a factor $(1-m)^{-1/3}\le2^{1/3}$. For $m\ge1/2$, (11.3) and the bound by two give $\min(2,\Gamma/2)\le\min(2,2^{5/3}\Gamma^{2/3})$.

Combining (11.7) with (11.4) gives the tensor bound $\min\{2,2\sqrt{2^{5/3}N\Gamma^{2/3}}\}$ and the same prior-weighted risk comparison. Thus $\Gamma=o(\Delta^{3/2})$ suffices when $N\Delta=O(1)$ along positive-deficit sequences.

**Proposition 11.5 (Sharp power and exact collective risk).** Use sectors of dimensions two and one, with the sector-erasure channel of Theorem 11.4. For $\varepsilon>0$ put $\Pi=|0\rangle\langle0|$ on the retained qubit and define
$$
Z_1=\varepsilon\Pi,\qquad Z_2=\begin{pmatrix}\varepsilon^2&\varepsilon\\\varepsilon&1\end{pmatrix},\qquad
R_0=Z_1^2+Z_2^2,\qquad n_\varepsilon=\operatorname{Tr}R_0=1+3\varepsilon^2+\varepsilon^4.
$$
Use $\sigma_0=(Z_1^2\oplus Z_2^2)/(2n_\varepsilon)$ in sector zero and $\sigma_1=I/4$ in sector one. Each sector has trace $1/2$. Set $Q=R_0/(2n_\varepsilon)+I/4\succeq I/4$, $\lambda=1/\langle0|Q|0\rangle$, and $P=\sqrt Q\,\lambda\Pi\sqrt Q$. The actual source is $\rho=0\oplus P$. It is a supported density with retained marginal $P$, and its likelihood is $L=\lambda\Pi$.

Since $Z_2^2=(1+\varepsilon^2)Z_2$, $R_{0,00}=2\varepsilon^2+\varepsilon^4$ and $\det R_0=\varepsilon^2(1+\varepsilon^2)$. By Cayley–Hamilton,
$$
\sqrt{R_0}=\frac{R_0+\sqrt{\det R_0}\,I}{\sqrt{n_\varepsilon+2\sqrt{\det R_0}}}.
$$
Its first column $(a_0,b_0)^{\mathsf T}$ has entries $\varepsilon+\varepsilon^2+O(\varepsilon^3)$ and $\varepsilon-\varepsilon^2+O(\varepsilon^3)$. Sector one has identical benchmark blocks. Since $\lambda\to4$, sector zero gives
$$
p_0=\frac{\lambda(2\varepsilon^2+\varepsilon^4)}{2n_\varepsilon}\sim4\varepsilon^2,\qquad
\Gamma=\frac{\lambda^2}{2n_\varepsilon}\bigl[a_0^2-\varepsilon^2-\varepsilon^4\bigr]\sim16\varepsilon^3.
$$
The normalized transported block is $\left(\begin{smallmatrix}1+\varepsilon^2&\varepsilon\\\varepsilon&1\end{smallmatrix}\right)/(2+\varepsilon^2)$, which tends to $I/2$. The normalized recomputed block is the projector onto $(a_0,b_0)^{\mathsf T}/\sqrt{2\varepsilon^2+\varepsilon^4}$, which tends to $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$. Its limiting root fidelity with the transported block is $1/\sqrt2$. Consequently $d_{\rm B}^2(Y_0,Y_1)\sim 4(2-\sqrt2)\varepsilon^2$, so $d_{\rm B}^2/\Gamma^\alpha$ diverges for every $\alpha>2/3$ even with $Q\succeq I/4$.

For $\varepsilon\downarrow0$ and integers $N\ge1$ with $N\varepsilon^2\to c\in[0,\infty)$, the number $J$ of sector-zero labels has law $\operatorname{Bin}(N,p_0)$ under both hypotheses. The product trace distance is the expectation of the conditional distance given the label string, since the labels form orthogonal blocks. Common sector-one factors have trace norm one. At fixed $J=j$, the conditional distance tends to $\|I/2^j-(|+\rangle\langle+|)^{\otimes j}\|_1=2(1-2^{-j})$. The distances are bounded by two and $\Pr(J>k)\le Np_0/(k+1)$, so the error in replacing the conditional distance by its limit tends to zero after truncation. Since $\mathbb E[2^{-J}]=(1-p_0/2)^N\to e^{-2c}$, the optimal equal-prior risk is
$$
\frac12-\frac14\|Y_0^{\otimes N}-Y_1^{\otimes N}\|_1\ \longrightarrow\ \frac12 e^{-2c}.
\tag{11.8}
$$
A measurement attaining this limit reads the labels, measures each sector-zero qubit in the $|+\rangle,|-\rangle$ basis, and declares $Y_0$ if any minus outcome occurs. At fixed $j$ its conditional errors under $Y_0$ and $Y_1$ tend to $2^{-j}$ and zero, respectively. The same tail bound gives the limiting average error.

For the actual pair, $D(\rho\Vert\sigma)=D(\rho'\Vert\sigma')=\log4$ because the encoder acts identically on sector one, which contains the source. Hence $\Delta_T=\Delta=\log4+\operatorname{Tr}(P\log Q)$. Direct expansion gives $Q_{00}=1/4+\varepsilon^2+O(\varepsilon^4)$ and $Q_{10}=\varepsilon/2+O(\varepsilon^3)$. With $\operatorname{Tr}Q=1$, the smaller eigenvalue is $1/4+\varepsilon^2/2+O(\varepsilon^4)$. The larger-eigenvalue projection has weight $\varepsilon^2+O(\varepsilon^4)$ in $|0\rangle$, by the formula $(Q-\lambda_{\min}(Q)I)/(\lambda_{\max}(Q)-\lambda_{\min}(Q))$. Multiplying that weight by $\lambda_{\max}(Q)/Q_{00}$ gives its weight in $P$, namely $3\varepsilon^2+O(\varepsilon^4)$. Therefore
$$
\Delta_T=\Delta=(2+3\log3)\varepsilon^2+O(\varepsilon^4),\qquad
\frac{\Gamma}{\Delta^{3/2}}\longrightarrow\frac{16}{(2+3\log3)^{3/2}}.
$$
In the window $N\Delta\to s\in[0,\infty)$, (11.8) is $\tfrac12\exp[-2s/(2+3\log3)]$.

A faithful version replaces $Z_i$ by $Z_i+\varepsilon^4 I$, recomputes the rare-sector normalization and $P$, and mixes the new pure source with weight $\varepsilon^8$ of the new $\sigma$. The perturbation of $R_0$ and its determinant is $O(\varepsilon^4)$, so the root formula changes its first column by $O(\varepsilon^3)$. The transported column norms squared change by $O(\varepsilon^5)$. These orders preserve the leading defect, mass and conditional limits. The $O(\varepsilon^4)$ perturbation of $Q$ preserves the entropy expansion, and the final source mixture changes the entropies by $O(\varepsilon^8\log(1/\varepsilon))$ by finite-dimensional entropy continuity and $\sigma\succeq c_0\varepsilon^8 I$ for some $c_0>0$ and small $\varepsilon$. The benchmark mixtures scale the defect by $(1-\varepsilon^8)^2$ and perturb each tensor benchmark in trace norm by at most $2N\varepsilon^8$. Entropy equality is exact because the rare sector of the mixed source is proportional to the reference and the encoder acts identically on sector one.

**Proposition 11.6 (The power for coherent references).** For arbitrary physical compression, (11.1) and the fidelity–trace distance inequality give $d_{\rm B}^2(Y_0,Y_1)\le\sqrt{\Gamma}$. The power $1/2$ is attained in order by a family with $Q\succeq I/4$ and a two-dimensional output environment. A three-dimensional output version preserves the same entropy loss exactly.

Proof. In the environment use three orthogonal labels. Put $\psi_1=|1\rangle$, $\psi_2=\sqrt{\varepsilon}|0\rangle+\sqrt{1-\varepsilon}|1\rangle$, and $\chi=(|1\rangle_E\otimes\psi_1+|2\rangle_E\otimes\psi_2)/\sqrt2$. Take the reference $\sigma=|\chi\rangle\langle\chi|/2+|3\rangle\langle3|\otimes I/4$. Then $Q=I/4+(|\psi_1\rangle\langle\psi_1|+|\psi_2\rangle\langle\psi_2|)/4$. Let $\lambda=4/(1+\varepsilon)$, $L=\lambda|0\rangle\langle0|$, and $P=\sqrt Q\,L\sqrt Q$. The actual source is $\rho=|3\rangle\langle3|\otimes P$, supported on $\sigma$.

Apply projective dephasing on the environmental labels. The root of the reference on labels 1 and 2 is $|\chi\rangle\langle\chi|/\sqrt2$. The likelihood expectation on $\chi$ is $\lambda\varepsilon/2$. The conditional benchmark states on the two labels are the respective $\psi_f$ projectors, with zero weight allowed. Both benchmarks share the block $L/4$ on label 3. Put $p=\varepsilon/(1+\varepsilon)$. The three probabilities are $(p/2,p/2,1-p)$ for $Y_0$ and $(0,p,1-p)$ for $Y_1$. Pairing their difference with $L$ gives $\Gamma=2p^2$, while their root fidelity is $1-p+p/\sqrt2$. Hence
$$
d_{\rm B}^2(Y_0,Y_1)=(\sqrt2-1)\sqrt{\Gamma},\qquad
\|Y_0^{\otimes N}-Y_1^{\otimes N}\|_1=2\bigl(1-(1-p/2)^N\bigr).
$$
For the second identity, on every label string with no 1 the transported probability is bounded by the recomputed one. The sum of their pointwise minima is therefore the transported probability of seeing no 1. The conditional quantum states are identical on those strings. Reading the labels and declaring $Y_0$ if any 1 appears achieves the optimal equal-prior error $(1-p/2)^N/2$.

The encoder is the identity on the reference block containing the source, so both actual relative entropies are $\log4$. The entries $Q_{00}=1/4+\varepsilon/4$, $Q_{11}=3/4-\varepsilon/4$, and $Q_{10}=\sqrt{\varepsilon(1-\varepsilon)}/4$ give a smaller eigenvalue $1/4+\varepsilon/8+O(\varepsilon^2)$. The weight of $|0\rangle$ on the larger eigenspace is $\varepsilon/4+O(\varepsilon^2)$ from its spectral projection. The weight in $P$ is $3\varepsilon/4+O(\varepsilon^2)$ after multiplying by the larger eigenvalue and dividing by $Q_{00}$. Thus
$$
\Delta_T=\Delta=(1/2+(3/4)\log3)\varepsilon+O(\varepsilon^2).
$$
Along $N\Delta\to s$, the optimal error converges to $\tfrac12\exp[-s/(1+(3/2)\log3)]$.

Grouping labels 1 and 3 and tracing out the group of dimension two gives an output of dimension two. The grouped reference block is $\operatorname{diag}(1/4,1/2)$. Its recomputed benchmark is $L/4$, and its transported block is $L/4+(p/2)|1\rangle\langle1|$. The two retained occupations are orthogonal. The benchmark on label 2 and all three effective probabilities are unchanged. The measurement reads the output label and the retained occupation on the grouped sector. This yields the same $\Gamma$, Bures distance, and exact product risk. By Theorem 11.3, output dimension one gives the linear bound.

Both examples have faithful versions with the same leading scales. Mix the reference with weight $\varepsilon^8$ of the normalized joint identity, recompute $P$ from the new reference marginal using the rank-one likelihood, then mix the source with weight $\varepsilon^8$ of the new reference. The marginal inverse remains uniformly bounded. The operator-norm square-root inequality for positive matrices bounds each joint or output square-root change by $O(\varepsilon^4)$. In fixed dimension each benchmark changes in trace norm by $O(\varepsilon^4)$. This preserves the leading defect and the critical product risk by tensor telescoping. The Bures distance changes by $O(\varepsilon^2)$, so the leading Bures square is preserved. For three labels the rare sector of the faithful source is proportional to the reference and the encoder is the identity on label 3. This preserves $\Delta_T=\Delta$. Finite-dimensional entropy continuity and the reference spectral floor of order $\varepsilon^8$ bound the change in $\Delta$ by $O(\varepsilon^8\log(1/\varepsilon))$.

### 11.7 Sources and verification

The ordinary recovery convention is the partial-trace instance of Petz's channel recovery formula. [Petz, *Sufficiency of channels over von Neumann algebras*](https://doi.org/10.1093/qmath/39.1.97)

Review `fac4dd900e4154acf8534d22`, attempt 1, verified the flagged determinant argument and derived the coherent complete-erasure extension and improved coefficient. Review `663d80464792b8a942002dae`, attempt 1, independently checked the half-density and POVM comparisons, the improved erasure bound, the sector normalizations and power bound, and the physical witness through the exact tensor trace-distance limit underlying (11.8). The attaining label-and-qubit measurement, entropy expansion with $\Delta_T=\Delta$, and faithful variant are additional derivations on that witness. Review `36f213dd15a16d9e26e2cf9f`, attempt 1, independently checked the general square-root bound, the coherent three-label witness, its exact entropy equality and risk, and its faithful approximation. The two-label version follows by grouping two labels while the retained occupations still distinguish the transported mass. Each power is optimal within its stated class. The displayed prefactors are upper bounds. The risk limit compares the two encoded benchmarks.

## 追加锚（本行以下为增补区）

## 12. Testing against the same encoded source

**Theorem 12.1 (Exact entropy preservation and strict risk separation).** There is a five-flag dephasing family with $Q\succeq I/4$ and $\Delta_T=\Delta$ exactly. As $\varepsilon\downarrow0$, it satisfies $\Gamma/\varepsilon^2\to2$ and $\Delta/\varepsilon\to1+3\log(3/2)$. Let $r_{i,N}$ be the minimum equal-prior error for testing the encoded source $R$ against $Y_i$ on $N$ copies. For integers $N$ with $N\varepsilon\to c>0$, put $A_c=\operatorname{Pois}(3c/2)^{\otimes2}$ and $B_c=\operatorname{Pois}(c)\otimes\operatorname{Pois}(2c)$. Then

$$
r_{0,N}\longrightarrow r_0(c)=\tfrac12 e^{-c},\qquad
r_{1,N}\longrightarrow r_1(c)=\tfrac12\sum_{k,\ell\ge0}
\min\{A_c(k,\ell),e^{-c}B_c(k,\ell)\}<r_0(c).
$$

Both the source and reference can be chosen faithful with the same exact entropy equality and limits.

Proof. Use the tensor order $E\otimes B$ of Proposition 11.6. Take orthonormal flags $(1,+),(2,+),(1,-),(2,-),3$. For $0<\varepsilon<1/3$ set $w=1/2$, $a=1/4$, $t=3\varepsilon$, and

$$
v_\pm=\sqrt{\varepsilon}|0\rangle\pm\sqrt{1-\varepsilon}|1\rangle,\qquad
\chi_\pm=\frac{|1,\pm\rangle\otimes|1\rangle+|2,\pm\rangle\otimes v_\pm}{\sqrt2},
$$

$$
\sigma=\frac w2\sum_\pm|\chi_\pm\rangle\langle\chi_\pm|+a|3\rangle\langle3|\otimes I,\qquad
\rho=\frac t2\sum_\pm|\chi_\pm\rangle\langle\chi_\pm|+(1-t)|3\rangle\langle3|\otimes|0\rangle\langle0|.
$$

Let $T$ be pinching by the five flag projections and $\Phi=T\otimes\mathrm{id}_B$. The source is supported on the reference. On each four-dimensional flag-pair sector the conditional states agree before and after pinching. The two sectors have source mass $t/2$ and reference mass $w/2$ each. The flag-3 block is fixed, and the source there lies on the reference eigenvalue $a$. Hence

$$
D(\rho\Vert\sigma)=D(\Phi\rho\Vert\Phi\sigma)
=t\log(t/w)+(1-t)\log((1-t)/a).
$$

Pinching preserves the partial trace over $E$, so subtracting the actual marginal relative entropy gives $\Delta_T=\Delta$. Each $\chi_\pm$ has retained marginal $(|1\rangle\langle1|+|v_\pm\rangle\langle v_\pm|)/2$. The off-diagonal entries cancel between the signs, giving

$$
P=\operatorname{diag}(1-u,u),\quad u=t(1-\varepsilon/2),\qquad
Q=\operatorname{diag}(q_0,q_1),\quad q_0=(1+\varepsilon)/4,\quad q_1=(3-\varepsilon)/4.
$$

For the marginal term write $f(x)=(1-x)\log((1-x)/q_0)+x\log(x/q_1)$. On $[u,t]$ its derivative $\log(xq_0/((1-x)q_1))$ is $O(\log(1/\varepsilon))$. Since $t-u=3\varepsilon^2/2$, replacing $f(u)$ by $f(t)$ gives

$$
\Delta=(1-t)\log(q_0/a)+t\log(q_1/w)+O(\varepsilon^2\log(1/\varepsilon))
=(1+3\log(3/2))\varepsilon+O(\varepsilon^2\log(1/\varepsilon)).
$$

Put $L=Q^{-1/2}PQ^{-1/2}=\operatorname{diag}(L_0,L_1)$, with $L_0=(1-u)/q_0$ and $L_1=u/q_1$. Set $\mu_1=L_1$ and $\mu_2=\varepsilon L_0+(1-\varepsilon)L_1$. For a joint reference $C$ with marginal $Q$, its ordinary Petz benchmark is $\sqrt C(I_E\otimes L)\sqrt C$. On either coherent pair the reference root is $\sqrt{w/2}|\chi_\pm\rangle\langle\chi_\pm|$, and the likelihood expectation is $(\mu_1+\mu_2)/2$. Pinching splits the resulting mass equally between the two flags. For the recomputed benchmark each dephased reference block has coefficient $w/4$ on its retained rank-one projector and is weighted by $\mu_1$ or $\mu_2$. Both benchmark blocks on flag 3 are $aL$.

Read the flag and, on flag 3, the retained occupation. The conditional pure state on each of the first four flags is common to all hypotheses, and the sign is fair within each flag class under all three. In the order of classes 1 and 2 followed by occupations 1 and 0 on flag 3, the exact probabilities are

$$
\begin{aligned}
R=\Phi\rho &\quad (t/2,t/2,0,1-t),\\
Y_0 &\quad (w(\mu_1+\mu_2)/4,w(\mu_1+\mu_2)/4,aL_1,aL_0),\\
Y_1 &\quad (w\mu_1/2,w\mu_2/2,aL_1,aL_0).
\end{aligned}
$$

Pairing the first two mass differences with $\mu_1,\mu_2$ gives

$$
\Gamma=\operatorname{Tr}[(I_E\otimes L)(Y_1-Y_0)]
=\frac w4(\mu_2-\mu_1)^2=\frac w4\varepsilon^2(L_0-L_1)^2.
$$

Since $L_0\to4$ and $L_1/\varepsilon\to4$, this gives $\Gamma/\varepsilon^2\to2$. Also $\mu_1/\varepsilon\to4$ and $\mu_2/\varepsilon\to8$, so the first three probabilities divided by $\varepsilon$ tend respectively to $(3/2,3/2,0)$, $(3/2,3/2,1)$, and $(1,2,1)$.

The orthogonal flag and occupation blocks have common conditional states, so the cell measurement preserves the trace distance on every tensor power. Given the first three counts, the fourth is determined and the ordered cell string is uniform under each hypothesis. The count likelihood ratio test therefore attains the quantum optimum at each $N$, with error equal to half the sum of the pointwise minima of the count masses. For rare probabilities $p_1,p_2,p_3$, the mass at fixed counts $n_1,n_2,n_3$ with $s=\sum_j n_j$ is

$$
(N)_s\prod_{j=1}^3\frac{p_j^{n_j}}{n_j!}\left(1-\sum_{j=1}^3p_j\right)^{N-s}
\longrightarrow
e^{-\sum_j\lambda_j}\prod_{j=1}^3\frac{\lambda_j^{n_j}}{n_j!},
\qquad \lambda_j=\lim Np_j.
$$

Here $(N)_s=N!/(N-s)!$, and a zero rate gives a count identically zero in the limit. The expected total count stays bounded, so Markov's inequality bounds the tails uniformly. The limiting law also has finite mean. Summing over finite count sets and bounding both tails gives total variation convergence under each hypothesis, hence convergence of the minimum errors.

The source has third count zero, and each limiting benchmark has an independent $\operatorname{Pois}(c)$ third count. Only third count zero contributes to either overlap. The first two counts have law $A_c$ for both $R$ and $Y_0$, and law $B_c$ for $Y_1$. This yields the two stated limits. For every $c>0$, choose an integer $\ell>c/\log(4/3)$. At $(0,\ell)$ the ratio $A_c(0,\ell)/B_c(0,\ell)=(3/4)^\ell$ is strictly below $e^{-c}$ and $B_c(0,\ell)>0$. The overlap with $e^{-c}B_c$ is strictly less than its total mass $e^{-c}$. Every window $N\Delta\to d>0$ gives this comparison at $c=d/(1+3\log(3/2))$.

For the faithful version let $\delta=\varepsilon^8$ and $\sigma_\delta=(1-\delta)\sigma+\delta I_{10}/10$. On each flag-pair sector take the source block to be $t/2$ times the normalized restriction of $\sigma_\delta$. On flag 3 take $(1-t)((1-\delta)|0\rangle\langle0|+\delta I/2)$. Both states are positive definite. The pair contributions depend only on the sector masses before and after pinching, and the common block is fixed, so the joint entropy equality and $\Delta_T=\Delta$ hold exactly.

The new total reference mass of the two pairs is $w_\delta=(1-\delta)w+4\delta/5$, and its flag-3 eigenvalue is $a_\delta=(1-\delta)a+\delta/10$. The new joint relative entropy is

$$
t\log(t/w_\delta)+(1-t)\bigl[\log((1-t)/a_\delta)-h(\delta/2)\bigr],
$$

where $h(x)=-x\log x-(1-x)\log(1-x)$. Its change is $O(\delta\log(1/\delta))$. Both joint states and their marginals change by $O(\delta)$ in trace norm. The uniform marginal reference floor and finite-dimensional entropy continuity give the same $O(\delta\log(1/\delta))$ bound for the change in $D(P\Vert Q)$.

Recomputing the likelihood from these marginals changes it by $O(\delta)$ in operator norm by the uniform floor. The positive square-root inequality bounds each reference-root change by $O(\sqrt\delta)$ in operator norm. Expanding the Petz sandwiches in fixed dimension and using trace-norm contractivity of $\Phi$ bounds each benchmark change by $O(\sqrt\delta)$ in trace norm. The trace pairing then changes $\Gamma$ by $O(\sqrt\delta)=o(\varepsilon^2)$. By tensor telescoping and the Helstrom formula, each optimal error changes by at most

$$
\frac N4\bigl(\|R_\delta-R\|_1+\|Y_{i,\delta}-Y_i\|_1\bigr)=O(N\varepsilon^4)\longrightarrow0.
$$

Independent review `727b4068155cab3df32dd99b`, attempt 1, approved the construction and checked the entropy identities, benchmark probabilities, defect, finite-copy optimum, Poisson limits, strict comparison, and faithful perturbation with no equation corrections. Lean formalization of Theorem 12.1 is ongoing.

## 追加锚（本行以下为增补区）

## 13. An explicit gap for binary commuting retained marginals

The earlier weighted Gram analysis of commuting retained marginals proved a dimension-independent qualitative gap below six at retained reference rank two by ruling out sequences of scores tending to six. This section quantifies that gap and gives two criteria for transferring the resulting estimate to the original recovery at noncommuting retained marginals.

**Theorem 13.1 (Uniform binary commuting-output bound).** Let $\Phi$ be a finite-dimensional CPTP map and let $\rho,\sigma$ be density matrices with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. Write $P=\Phi(\rho)$ and $Q=\Phi(\sigma)$ for the actual retained marginals. Suppose $\operatorname{rank}Q=2$ and $[P,Q]=0$. With natural logarithms and the unhalved trace norm, set

$$
\begin{aligned}
\mathcal R_{\sigma,\Phi}(X)&=
\sqrt{\sigma}\,\Phi^\dagger(Q^{-1/2}XQ^{-1/2})\sqrt{\sigma},\\
R&=\mathcal R_{\sigma,\Phi}(P),\qquad
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q),\qquad
C=\frac{59999}{10000}.
\end{aligned}
$$

Here $\Phi^\dagger$ is the trace adjoint and the inverse is taken on $\operatorname{supp}Q$. Then

$$
\|\rho-R\|_1^2\le C\Delta.
\tag{13.1}
$$

The bound holds for every binary POVM on an arbitrary finite-dimensional input, including the rank-one reference case. The optimal uniform coefficient at retained reference rank two remains open.

Proof. On $\operatorname{supp}\sigma$, each positive input is dominated by a finite multiple of $\sigma$. It therefore has output supported on $\operatorname{supp}Q$. The restricted channel is CPTP, and $\mathcal R_{\sigma,\Phi}$ is CPTP on $\operatorname{supp}Q$ because the formula is completely positive and its trace is $\operatorname{Tr}(Q Q^{-1/2}XQ^{-1/2})=\operatorname{Tr}X$ there.

Use a finite Stinespring isometry $V$ into $E\otimes K$, with $K=\operatorname{supp}Q$ after the channel restriction. Put $A=V\rho V^\dagger$ and $B=V\sigma V^\dagger$. Partial trace over $E$ gives $P,Q$. For a retained operator $L$ write $\widehat L=I_E\otimes L$. Since $\sqrt B=V\sqrt{\sigma}V^\dagger$ and the restricted channel has adjoint $L\mapsto V^\dagger\widehat L V$, the partial-trace Petz return is $VRV^\dagger$. Isometric invariance preserves the joint relative entropy and the trace error.

First take $A,B$ faithful on $E\otimes K$. In a common retained eigenbasis let $p_i,q_i$ be the respective eigenvalues of $P,Q$ and $F_i$ the lifted eigenprojections for $i=0,1$. Order the likelihoods as $h=h_0=p_0/q_0\le h_1=p_1/q_1$, so that $h\le1\le h_1$ by $\sum_i q_i h_i=1$. Define

$$
\begin{aligned}
S_i&=\sqrt A F_i, & T_i&=\sqrt{h_i}F_i\sqrt B, & W_i&=S_i-T_i,\\
S&=\sum_i S_i=\sqrt A, & T&=\sum_i T_i, & W&=\sum_i W_i=S-T.
\end{aligned}
$$

The two families $(S_i)_i$ and $(T_i)_i$ are each orthogonal for the Hilbert–Schmidt pairing $\langle X,Y\rangle=\operatorname{Tr}(X^\dagger Y)$ by $F_0F_1=0$ and cyclicity of trace. Their squared norms satisfy $\|S_i\|_2^2=p_i=\|T_i\|_2^2$ by the actual partial traces. Thus $\|S\|_2=\|T\|_2=1$, with $S^\dagger S=A$ and $T^\dagger T$ equal to the partial-trace return.

Take matrix entries with the eigenbasis of $A$ on the left and that of $B$ on the right, with eigenvalues $\mu_\alpha,\lambda_\beta$, respectively. At entry $(\alpha,\beta)$ set

$$
a_i=h_i\lambda_\beta/\mu_\alpha,\qquad x_i=\log a_i,\qquad
z_i=(S_i)_{\alpha\beta},\qquad \delta_i=(1-\sqrt{a_i})z_i.
$$

The entry of $T_i$ is $\sqrt{a_i}z_i$, and $\delta_i=(W_i)_{\alpha\beta}$. For $a,b>0$ define the scalar kernels

$$
\begin{aligned}
f(a)&=\frac{a\log a}{a-1},&
\mathcal B(a,b)&=(1+\sqrt a)(1+\sqrt b)\frac{f(a)-f(b)}{a-b},\\
K(t)&=\frac{t/2}{\sinh(t/2)},&
c(t)&=\frac{t}{2}\coth(t/2).
\end{aligned}
$$

Use continuous values at removable singularities. In particular $K(0)=c(0)=1$. Direct expansion of the divided difference gives

$$
\begin{aligned}
\mathcal L(x,y)
&=(1-e^{x/2})(1-e^{y/2})\mathcal B(e^x,e^y)\\
&=\frac{e^x x(e^y-1)-e^y y(e^x-1)}{e^x-e^y}\\
&=-\frac{x+y}{2}+e^{(x+y)/2}K(x-y)-c(x-y).
\end{aligned}
\tag{13.2}
$$

Write $\mathbf B_{\alpha\beta}=(\mathcal B(a_i,a_j))_{i,j=0,1}$. In the sum of $\delta^\dagger\mathbf B_{\alpha\beta}\delta$ over spectral entries, the $K$ and $c$ terms in (13.2) have off-diagonal sums zero separately. Indeed $x_i-x_j=\log(h_i/h_j)$ is constant across entries, and the corresponding pairings are those of $T_i,T_j$ and $S_i,S_j$. On the diagonal the two terms sum to $\|T_i\|_2^2-\|S_i\|_2^2=0$. Splitting the linear term into the common spectral logarithm and the two likelihood logarithms yields

$$
\begin{aligned}
\sum_{\alpha,\beta}\delta^\dagger\mathbf B_{\alpha\beta}\delta
&=-\sum_{\alpha,\beta}\log(\lambda_\beta/\mu_\alpha)|S_{\alpha\beta}|^2
  -\sum_i p_i\log h_i\\
&=D(A\Vert B)-D(P\Vert Q)=\Delta.
\end{aligned}
\tag{13.3}
$$

The likelihood contribution uses $\sum_{\alpha,\beta}\overline z_i z_j=0$ for $i\ne j$ and $\sum_{\alpha,\beta}|z_i|^2=p_i$. In the spectral contribution $|S_{\alpha\beta}|^2$ is $\mu_\alpha$ times the squared overlap of the eigenvectors, which gives the joint entropy.

Let $G_{ij}=K(\log(h_i/h_j))$ and $g=G_{01}=K(\log(h_1/h))$. Applying (13.2) at $(x,y)$ and $(x/2,y/2)$ and using $K(t/2)=\cosh(t/4)K(t)$ and $2c(t/2)-c(t)=K(t)$ gives $\mathcal L(x,y)-2\mathcal L(x/2,y/2)=(1-e^{x/2})(1-e^{y/2})K(x-y)$. Dividing by $(1-e^{x/2})(1-e^{y/2})$ and extending by continuity gives

$$
\mathcal B(a,b)-K(\log(a/b))
=\frac{2\mathcal B(\sqrt a,\sqrt b)}{(1+a^{1/4})(1+b^{1/4})},
\qquad
\mathcal B(a,b)=(1+\sqrt a)(1+\sqrt b)
\int_0^\infty\frac{t\,dt}{(1+t)(a+t)(b+t)}.
\tag{13.4}
$$

The integral follows by taking the divided difference in $f(a)=\int_0^\infty a\,dt/((1+t)(a+t))$. It exhibits $\mathbf B_{\alpha\beta}-G$ as a Gram matrix with nonnegative entries. Also $G=\left(\begin{smallmatrix}1&g\\g&1\end{smallmatrix}\right)$ with $0<g\le1$. At the first diagonal entry the remainder is $r(a_0)$, where differentiation of $f$ gives

$$
r(a)=\mathcal B(a,a)-1=\int_0^1\frac{2u\,du}{1+(\sqrt a-1)u}
\ge \frac{3}{1+2\sqrt a}.
\tag{13.5}
$$

The inequality is Jensen's inequality for the probability measure $2u\,du$.

At each entry rotate both $\delta_i$ by a common phase to make their sum real and nonnegative. Taking real parts $d_i$ preserves this sum and can only decrease the energy because $\mathbf B_{\alpha\beta}$ is real symmetric positive semidefinite. If $d_0d_1<0$, the logistic form obeys $d^{\mathsf T}Gd=(d_0+d_1)^2+2(g-1)d_0d_1\ge(d_0+d_1)^2$. When both real parts are nonnegative, (13.4) gives energy at least $(1+r(a_0))d_0^2+d_1^2$. Weighted Cauchy–Schwarz gives coefficient $(1+r(a_0))/(2+r(a_0))$ for the squared sum in this case. A zero sum is covered by positivity. In either case,

$$
\delta^\dagger\mathbf B_{\alpha\beta}\delta
\ge \left(\frac12+\frac1{m(a_0)}\right)|W_{\alpha\beta}|^2,
\qquad m(a)=2+\frac4{r(a)}.
\tag{13.6}
$$

Put $e=\|A-T^\dagger T\|_1$ and $w=\|W\|_2$. Take $Z$ to be the Hermitian unitary sign of $A-T^\dagger T$, assigning either sign on its kernel. Let $Y=SZ$, $b=|\langle Y,W\rangle|$, and at each entry set $x=\sqrt{a_0}$. The entries of $xY$ are exactly those of $Y'=\sqrt h\,Z\sqrt B$, since the factor $\sqrt{\lambda_\beta/\mu_\alpha}$ cancels the left spectral factor of $\sqrt A$ and supplies the right spectral factor of $\sqrt B$. The weights $|Y_{\alpha\beta}|^2$ have total mass one. In this probability law, with $m_1=\mathbb E[x]$, one has

$$
\mathbb E[x^2]=h,\qquad m_1\le\sqrt h\le1,\qquad
\mathbb E[(x-1)^2]=\|Y-Y'\|_2^2=1+h-2m_1.
\tag{13.7}
$$

Sum (13.6) and apply weighted Cauchy–Schwarz to the $Y,W$ pairing. By (13.5),

$$
\Delta\ge \frac{w^2}{2}+\frac{b^2}{N},\qquad
N=\sum_{\alpha,\beta}m(a_0)|Y_{\alpha\beta}|^2
\le 2+\frac43(1+2m_1)\le6.
\tag{13.8}
$$

Expanding $S^\dagger S-T^\dagger T$ gives $e=\operatorname{Re}\langle SZ,W\rangle+\operatorname{Re}\langle TZ,W\rangle$. The real pairings are each at most $w$, so $e\le2w$ and $e\le b+w$. Using $N\le6$ and $e^2\le2(b^2+w^2)$ in (13.8) yields $\Delta\ge w^2/3+e^2/12$. This also gives $e=0$ at zero loss.

Set $\varepsilon=1/10000$ and suppose $e>0$ and $e^2\ge(6-\varepsilon)\Delta$. The reciprocal bound $1/(6-\varepsilon)\le1/6+\varepsilon/30$ gives $w^2/e^2\le1/4+\varepsilon/10$. The inequality $(1+t)^{-1/2}\ge1-t/2$ for $t\ge0$, together with $e\le2w$, now gives

$$
\frac{e}{w}\ge 2-\frac{2\varepsilon}{5},\qquad
\frac{\Delta}{w^2}\le\frac{4}{6-\varepsilon}\le \frac23+\frac{\varepsilon}{8}.
\tag{13.9}
$$

The real pairing with $Y$ is at least $e-w$. It follows that $\|W/w-Y\|_2^2\le 4\varepsilon/5\le\varepsilon$ and $b/w\ge1-2\varepsilon/5$. Equations (13.8)–(13.9) force

$$
N\ge\frac{(1-2\varepsilon/5)^2}{1/6+\varepsilon/8}\ge6-10\varepsilon.
\tag{13.10}
$$

The last inequality has cleared-denominator slack $7\varepsilon/60+141\varepsilon^2/100$. The upper bound on $N$ gives $m_1\ge1-15\varepsilon/4$. Using $m_1^2\le h\le1$ in (13.7) gives both $1-h\le15\varepsilon/2$ and $\|Y-Y'\|_2^2\le15\varepsilon/2$.

Suppose first that $g\ge1/4$. At entries with $|x-1|\le1/8$, (13.5) gives $r(a_0)\ge12/13$. Use the same rotation and real parts as in (13.6). Opposite signs give coefficient at least one for the squared sum. For two nonnegative real parts of positive sum, put $u=d_0/(d_0+d_1)$. Keeping the logistic cross term and the first diagonal remainder gives the normalized lower bound

$$
(1+r(a_0))u^2+(1-u)^2+2g u(1-u)
\ge 1-\frac32u+\frac{63}{26}u^2\ge\frac{43}{56}.
$$

The final number is the minimum of the quadratic. Zero sums are covered by positivity. On the complementary entries with $|x-1|>1/8$, the restriction of $Y$ has Hilbert–Schmidt norm at most $8\|Y-Y'\|_2<24\sqrt{\varepsilon}$. The restriction of $W/w$ there has norm at most $25\sqrt{\varepsilon}$. By (13.3) the remaining entries then give

$$
\frac{\Delta}{w^2}\ge\frac{43}{56}(1-25^2\varepsilon)=\frac{645}{896}.
$$

This exceeds the upper bound $2/3+\varepsilon/8$ by $44677/840000$.

Suppose now that $g<1/4$. The function $K$ decreases on $[0,\infty)$ since $s\cosh s>\sinh s$ for $s>0$. The identity $K(\log 64)=16\log 2/21>8/21>1/4$ uses $\log 2=\int_1^2 dt/t>1/2$. Hence $h_1/h>64$. The probability identities give $p_1(1-h/h_1)=1-h$ and $q_1\le p_1$, so $p_1\le(15/2)(64/63)\varepsilon<8\varepsilon$. Unitarity of $Z$ and the two true partial traces give $\|F_1Y\|_2^2=p_1$ and $\|Y'F_1\|_2^2=h q_1$. Approximating $W/w$ on the left by $Y$ and on the right by $Y'$ gives

$$
\begin{aligned}
\|F_1W\|_2/w &\le \sqrt{p_1}+\sqrt{\varepsilon}\le4\sqrt{\varepsilon},\\
\|WF_1\|_2/w &\le \sqrt{h q_1}+\sqrt{\varepsilon}+\sqrt{15\varepsilon/2}\le7\sqrt{\varepsilon}.
\end{aligned}
$$

The two opposite blocks satisfy

$$
\begin{aligned}
F_0WF_1 &= F_0SF_1-\sqrt h\,F_0\sqrt B F_1,\\
(F_1WF_0)^\dagger &= F_0SF_1-\sqrt{h_1}\,F_0\sqrt B F_1 .
\end{aligned}
$$

Subtracting gives $\sqrt h\|F_0\sqrt B F_1\|_2\le (11/7)w\sqrt{\varepsilon}$ because $\sqrt{h_1/h}-1>7$. The first block identity gives $\|F_0SF_1\|_2\le (7+11/7)w\sqrt{\varepsilon}$. Self-adjointness of $S$ gives $\|[S,F_1]\|_2=\sqrt 2\|F_0SF_1\|_2<13w\sqrt{\varepsilon}$, using $2(7+11/7)^2<13^2$. Hence $W_1=F_1W+[S,F_1]$ has $\|W_1\|_2\le17w\sqrt{\varepsilon}$.

Summing the logistic part of (13.4) yields the full two-term energy estimate

$$
\begin{aligned}
\Delta
&\ge \|W_0\|_2^2+\|W_1\|_2^2+2g\operatorname{Re}\langle W_0,W_1\rangle\\
&=w^2-2(1-g)\operatorname{Re}\langle W-W_1,W_1\rangle.
\end{aligned}
$$

For $v=\|W_1\|_2/w$ one has $0\le v\le17/100$ and $\operatorname{Re}\langle W-W_1,W_1\rangle/w^2\le v-v^2$ by Cauchy–Schwarz. Since $0\le1-g\le1$ and $v-v^2\ge0$, it follows that

$$
\frac{\Delta}{w^2}\ge1-2v+2v^2\ge\frac{3589}{5000}.
$$

The quadratic decreases on the stated interval and the last value exceeds $2/3+\varepsilon/8$ by $12269/240000$. This is the second contradiction to (13.9) and proves the faithful estimate.

To pass to the supported $A,B$ from the Stinespring reduction, set $B_*=(I_E/\dim E)\otimes Q$ and put $A_\tau=(1-\tau)A+\tau B_*$ and $B_\tau=(1-\tau)B+\tau B_*$ for $\tau\in(0,1)$. These approximants are faithful, with retained pair $((1-\tau)P+\tau Q,Q)$, which commutes at the same reference rank. Joint convexity gives $D(A_\tau\Vert B_\tau)\le(1-\tau)D(A\Vert B)$. Lower semicontinuity then gives convergence to the finite $D(A\Vert B)$. The retained relative entropy converges by continuity of $x\log x$ and the fixed positive reference on $K$. Continuity of the square root and the fixed supported inverse give convergence of the Petz return in trace norm. The closed inequality (13.1) passes to the limit, including singular retained $P$. A binary POVM produces diagonal retained matrices. If its reference has rank one, $P=Q$ by support inclusion, $R=\sigma$, and Pinsker's inequality gives $\|\rho-R\|_1^2\le2\Delta$.

**Corollary 13.2 (Transfer through either physical output pinching).** Keep the supported input pair, reference output rank two and definitions of Theorem 13.1, allowing arbitrary $P,Q$ on $K$. Let $P_0$ be the pinching of $P$ in an eigenbasis of $Q$, and $Q_0$ the pinching of $Q$ in an eigenbasis of $P$. Define

$$
j_P=D(P\Vert P_0),\qquad
j_Q=D(P\Vert Q)-D(P\Vert Q_0)=\operatorname{Tr}P(\log Q_0-\log Q).
$$

Then the return of the original channel satisfies

$$
\|\rho-R\|_1\le
\min\!\left\{
\sqrt{C(\Delta+j_P)}+\sqrt{2j_P},
\ \sqrt{C(\Delta+j_Q)}+2\sqrt{1-e^{-j_Q}}
\right\}.
\tag{13.11}
$$

In particular, if either $j=j_P$ or $j=j_Q$ satisfies

$$
j\le \left(\frac{\sqrt6-\sqrt C}{\sqrt C+2}\right)^2\Delta,
\tag{13.12}
$$

then $\|\rho-R\|_1^2\le6\Delta$. The constants are independent of the smallest positive eigenvalue of $Q$.

Proof. Compose the restricted channel with pinching in a $Q$ eigenbasis. The actual output pair becomes $P_0,Q$. The relative entropy removed from the output is $D(P\Vert Q)-D(P_0\Vert Q)=D(P\Vert P_0)$ because the trace against both diagonal logarithms depends only on $P_0$. A zero diagonal of $P_0$ gives a zero row and column of $P$ by positivity, so the identity applies on the corresponding support. The pinched channel has loss $\Delta+j_P$. The pinching is self-adjoint for the trace pairing and fixes $Q^{-1/2}P_0Q^{-1/2}$. The ordinary Petz return for this channel is therefore $\mathcal R_{\sigma,\Phi}(P_0)$. Contractivity of the supported Petz channel and natural-log Pinsker give

$$
\|R-\mathcal R_{\sigma,\Phi}(P_0)\|_1\le \|P-P_0\|_1\le\sqrt{2j_P}.
$$

Theorem 13.1 and the triangle inequality give the first estimate in (13.11).

For pinching in a $P$ eigenbasis, the output pair becomes $P,Q_0$. Here $Q_0$ is positive on $K$, and data processing under the pinching gives $j_Q\ge0$. The new loss is $\Delta+j_Q$. Use the same Stinespring isometry as in the theorem and write the original and pinched Petz returns on its range as $UU^\dagger$ and $U_0U_0^\dagger$, where

$$
U=\sqrt B\,\widehat{Q^{-1/2}P^{1/2}},\qquad
U_0=\sqrt B\,\widehat{Q_0^{-1/2}P^{1/2}}.
$$

The second formula uses the adjoint of the output pinching, which fixes the diagonal $Q_0^{-1/2}P Q_0^{-1/2}$. Both amplitudes have Hilbert–Schmidt norm one. For $U_0$ the squared norm is $\operatorname{Tr}(Q Q_0^{-1/2}P Q_0^{-1/2})=\operatorname{Tr}P$ by diagonality in the $P$ basis. If $p_i$ are the eigenvalues of $P$ in that basis and $q_i=\langle i|Q|i\rangle$, then

$$
\langle U,U_0\rangle=\operatorname{Tr}(P Q^{1/2}Q_0^{-1/2})
=\sum_i p_i\frac{\langle i|\sqrt Q|i\rangle}{\sqrt{q_i}}.
$$

Spectral Jensen gives $\langle i|\sqrt Q|i\rangle/\sqrt{q_i}\ge e^{-\ell_i/2}$ for $\ell_i=\log q_i-\langle i|\log Q|i\rangle$. Jensen under the probabilities $p_i$ gives $\langle U,U_0\rangle\ge e^{-j_Q/2}$ since $\sum_i p_i\ell_i=j_Q$. The vectorizations are unit purifications of the two returns, so trace-norm contractivity under partial trace and the pure-state trace formula bound the unhalved distance of the returns by $2\sqrt{1-e^{-j_Q}}$. The argument permits zero eigenvalues of $P$. Applying Theorem 13.1 to the pinched channel and taking the triangle inequality proves the second estimate in (13.11).

Each estimate is at most $\sqrt{C(\Delta+j)}+2\sqrt j\le\sqrt{C\Delta}+(\sqrt C+2)\sqrt j$ for the respective loss. Under (13.12) the upper bound is $\sqrt{6\Delta}$.

### 13.3 Sources and verification

The ordinary channel recovery formula is Petz's. Yang's faithful Poisson-strip identity represents the same entropy loss in strip form. Equations (13.2)–(13.4) derive the spectral Gram representation used here directly for commuting retained marginals. [Petz, *Sufficiency of channels over von Neumann algebras*, QJM 39 (1988), 97–108](https://doi.org/10.1093/qmath/39.1.97) · [Yang, *Quantum data processing equality*, arXiv:2609.33815v2, Theorem II.1 and Eq. (II.5)](https://arxiv.org/html/2609.33815v2#S2.E5)

The two contradiction margins were checked by exact rational arithmetic.

## 追加锚（本行以下为增补区）

## 14. Environment entropy and the endpoint mass of the conditional BKM law

### 14.1 The physical resolvent law

Use the factor order $E\otimes B$ of Definition 2.1. The channel is the finite CPTP partial trace $N=\operatorname{Tr}_E$, with $N^\dagger(Y)=I_E\otimes Y$. Let $\sigma>0$ be a joint density, $X=X^\dagger$ with $\operatorname{Tr}X=0$, and $b=\dim B$. Put

$$
\begin{gathered}
U_t=\sigma+tX,\qquad Q=I_E\otimes N\sigma,\qquad x=I_E\otimes NX,\qquad Q_t=Q+tx,\\
M=\|\sigma^{-1/2}X\sigma^{-1/2}\|>0,\qquad
\mathcal F(U)=\operatorname{Tr}[U\log U]-\operatorname{Tr}[(NU)\log(NU)],\qquad
H_0=\left.\frac{d^2}{dt^2}\mathcal F(U_t)\right|_{t=0}>0.
\end{gathered}
$$

On the complex Hilbert–Schmidt space let $L_A(Y)=AY$ and $R_A(Y)=YA$. For $v>0$ define

$$
A_v=L_Q+vR_\sigma,\qquad C_v=L_x+vR_X,\qquad
B_v=A_v^{-1/2}C_vA_v^{-1/2},\qquad
z_v=A_v^{-1/2}(X-C_vA_v^{-1}\sigma).
$$

Left and right multiplication by Hermitian matrices are self-adjoint on this space and are positive semidefinite as operators when their multipliers are positive semidefinite. Since $-M\sigma\le X\le M\sigma$ and $N$ is positive, $-MA_v\le C_v\le MA_v$ and $\operatorname{spec}(B_v)\subseteq[-M,M]$.

For $U_t>0$ the relative modular operator is $L_{Q_t}R_{U_t}^{-1}$. Its negative logarithm paired against $U_t^{1/2}$ yields $\mathcal F(U_t)$, since $\operatorname{Tr}[U_t\log Q_t]=\operatorname{Tr}[(NU_t)\log(NU_t)]$. The negative-log integral gives

$$
\mathcal F(U_t)=\int_0^\infty
\left(\langle U_t,(A_v+tC_v)^{-1}U_t\rangle_{\rm HS}
-\frac{\operatorname{Tr}U_t}{1+v}\right)\,dv.
$$

Indeed the modular resolvent factors as $R_{U_t}^{1/2}(A_v+tC_v)^{-1}R_{U_t}^{1/2}$ and $R_{U_t}^{1/2}(U_t^{1/2})=U_t$. With $w_v=A_v^{-1}\sigma$, one has $U_t=(A_v+tC_v)w_v+tA_v^{1/2}z_v$. Expanding gives affine terms in $t$ and the remainder

$$
\mathcal F(U_t)-\mathcal F(\sigma)-t\left.\frac{d}{ds}\mathcal F(U_s)\right|_{s=0}
=t^2\int_0^\infty\langle z_v,(I+tB_v)^{-1}z_v\rangle_{\rm HS}\,dv.
\tag{14.1}
$$

For each fixed faithful pair, $z_v$ is bounded near zero and $w_v=v^{-1}I+O(v^{-2})$ as $v\to\infty$. Then $X-C_vw_v=O(v^{-1})$ and $z_v=O(v^{-3/2})$. For any $U_t>0$, the inequality $U_t\ge c_t\sigma$ for some $c_t>0$ gives $I+tB_v\ge c_t I$ by positivity of $N$. These bounds justify integration of the remainder and extraction of its $t^2$ coefficient at zero. In particular $\int_0^\infty\|z_v\|_{\rm HS}^2\,dv=H_0/2$. The probability law in (14.1) is

$$
\pi(J)=\frac{2}{H_0}\int_0^\infty
\|\mathbf 1_J(B_v)z_v\|_{\rm HS}^2\,dv
$$

for Borel $J\subseteq[-M,M]$.

### 14.2 Endpoint estimate

**Theorem 14.1 (Environment-entropy endpoint bound).** In the setting of §14.1, let $S=S(\sigma_E)=-\operatorname{Tr}[\sigma_E\log\sigma_E]$ for the actual environment marginal $\sigma_E=\operatorname{Tr}_B\sigma$. For $0<\varepsilon\le M$ set $a=(\sqrt{2M\varepsilon}+\varepsilon)^2$. Then

$$
\pi\{|\lambda|\ge M-\varepsilon\}\le T_\varepsilon,\qquad
T_\varepsilon=\min\left\{1,\frac{4a}{H_0}
\left[2+S+\log\left(1+\frac{4bM^2}{a}\right)\right]\right\}.
\tag{14.2}
$$

The bound allows arbitrary finite $\dim E$ and is uniform in the smallest joint and retained eigenvalues at fixed displayed parameters.

Proof. Let $P_j=|j\rangle\langle j|\otimes I_B$ for an eigenbasis of $\sigma_E$ and $\tau_j=\operatorname{Tr}(P_j\sigma)>0$. The $\tau_j$ are its eigenvalues and sum to one. The orthogonal Hilbert–Schmidt projections $L_{P_j}$ commute with $A_v$ and $C_v$, since $P_j$ commutes with $Q,x$ and left and right actions commute. They therefore commute with $A_v^{-1/2}$, $B_v$ and every spectral projection $F$ of $B_v$. Thus $\|Fz_v\|_{\rm HS}^2=\sum_j\|FL_{P_j}z_v\|_{\rm HS}^2$.

For small $v$, $A_v\ge L_Q$ and $\|B_v\|\le M$ give the bound $\|FL_{P_j}z_v\|_{\rm HS}^2\le K_j$ for every $F$, where

$$
K_j=2\|L_Q^{-1/2}(P_jX)\|_{\rm HS}^2+
2M^2\|L_Q^{-1/2}(P_j\sigma)\|_{\rm HS}^2.
$$

Pinching $\sigma$ in a retained eigenbasis of $N\sigma$ gives $\sigma\le b$ times its pinching by Cauchy–Schwarz on the $b$ summands of a vector. Each diagonal environment block is bounded by its trace times $I_E$, so $\sigma\le bQ$ and $Q^{-1}\le b\sigma^{-1}$. Writing $W=\sigma^{-1/2}X\sigma^{-1/2}$ gives $\operatorname{Tr}X\sigma^{-1}X=\operatorname{Tr}\sigma W^2\le M^2$. Orthogonality and commutation with $L_Q$ now give

$$
\sum_jK_j=2\operatorname{Tr}XQ^{-1}X+2M^2\operatorname{Tr}\sigma Q^{-1}\sigma
\le 4bM^2.
$$

For the other two estimates take $F=\mathbf 1_{[M-\varepsilon,M]}(B_v)$, $P=P_j$, $\tau=\tau_j$, $D=M\sigma-X\ge0$, and $D_B=MQ-x\ge0$. Since $MA_v-C_v=L_{D_B}+vR_D$ and $F(MI-B_v)F\le\varepsilon F$, compression of the positive summands gives

$$
F A_v^{-1/2} R_D A_v^{-1/2} F\le (\varepsilon/v) F,\qquad
F A_v^{-1/2} L_{D_B} A_v^{-1/2} F\le \varepsilon F.
\tag{14.3}
$$

At intermediate $v$ use

$$
FL_P z_v=(MI-B_v)F A_v^{-1/2}R_\sigma(P)
-F A_v^{-1/2}R_D(P).
$$

By (14.3), $\|FA_v^{-1/2}R_D^{1/2}\|_{\rm op}^2\le\varepsilon/v$. Also $\|R_D^{1/2}(P)\|_{\rm HS}^2=\operatorname{Tr}PDP\le2M\tau$. The inequality $A_v\ge vR_\sigma$ gives $\|A_v^{-1/2}R_\sigma(P)\|_{\rm HS}^2\le\operatorname{Tr}P\sigma P/v=\tau/v$. Since $\|(MI-B_v)F\|\le\varepsilon$, the triangle inequality gives

$$
\|FL_P z_v\|_{\rm HS}^2\le a\tau/v.
$$

For large $v$ apply $B_vA_v^{-1/2}A_v=A_v^{-1/2}C_v$ to $P$. Using $A_v(P)=QP+vP\sigma$ and $C_v(P)=xP+vPX$ yields

$$
vFL_P z_v=(B_v-MI)F A_v^{-1/2}L_Q(P)
+F A_v^{-1/2}L_{D_B}(P).
$$

The rank-one environment projection gives $\operatorname{Tr}PQP=\operatorname{Tr}\sigma=1$ and $\operatorname{Tr}PxP=\operatorname{Tr}X=0$, hence $\operatorname{Tr}PD_BP=M$. The inequality $A_v\ge L_Q$ gives $\|A_v^{-1/2}L_Q(P)\|_{\rm HS}^2\le1$. Factoring the second term through $L_{D_B}^{1/2}$ in (14.3) bounds its norm by $\sqrt{M\varepsilon}$. Thus

$$
\|FL_P z_v\|_{\rm HS}^2\le(\sqrt{M\varepsilon}+\varepsilon)^2/v^2\le a/v^2.
$$

Replacing $X$ by $-X$ negates $B_v,z_v$ and exchanges the two endpoints while preserving $\tau_j,K_j$. The three estimates therefore hold at either endpoint.

For either tail put $K'_j=K_j+a\tau_j^2$ and split its $j$th integral at $v_0=a\tau_j/K'_j\le v_1=1/\tau_j$. Integrating $K'_j$, $a\tau_j/v$, and $a/v^2$ on the three successive intervals gives

$$
\int_0^\infty\|FL_{P_j}z_v\|_{\rm HS}^2\,dv
\le a\tau_j\left[2+\log\left(\frac{K'_j}{a\tau_j^2}\right)\right].
$$

Extract one power of $\tau_j$ from the logarithm and apply Jensen with weights $\tau_j$ to the remaining sum.

$$
\begin{aligned}
\sum_j\tau_j\log\left(\frac{K'_j}{a\tau_j^2}\right)
&=\sum_j\tau_j\log\left(\frac{K'_j}{a\tau_j}\right)
-\sum_j\tau_j\log\tau_j\\
&\le \log\left(\sum_j K'_j/a\right)+S\\
&\le \log(1+4bM^2/a)+S.
\end{aligned}
$$

The last step uses $\sum_j\tau_j^2\le1$. Add the two tail estimates and normalize by $H_0/2$ to obtain (14.2).

### 14.3 The secant gap

**Corollary 14.2 (Physical secant constraint).** Assume $0<M<1$ and let $\rho=\sigma+X$. Write $d=D(\rho\Vert\sigma)-D(N\rho\Vert N\sigma)$ and $h=D(\sigma\Vert\rho)-D(N\sigma\Vert N\rho)$. Put $q=h/d$ and $\alpha=H_0/(d+h)-1$. For $0<\varepsilon\le M$ define

$$
G_\varepsilon=\frac{(1-T_\varepsilon)(2M\varepsilon-\varepsilon^2)}{(1-M^2)(1+M)^2}.
$$

Then $d>0$ and

$$
1+\alpha\le\frac{2[2-q(1-M^2)]}{(1+q)[1+(1-M^2)G_\varepsilon]}.
\tag{14.4}
$$

If $q\ge1$, write $r=H_0/M^2$ and $L=2+S+\log(1+128b/r)$. Then

$$
M^2-\alpha\ge \frac{H_0}{768L}.
\tag{14.5}
$$

Proof. Differentiating the joint and retained trace entropies shows that the two Bregman remainders of $\mathcal F$ are the forward and reverse losses of the physical pair. Apply (14.1) at $t=1$ to get $d=(H_0/2)\mathbb E y$ for $y=(1+\lambda)^{-1}$. For $h$, subtract the remainder's value from its derivative at $t=1$. The difference for $t^2/(1+t\lambda)$ is $(1+\lambda)^{-2}$, so $h=(H_0/2)\mathbb E y^2$. In particular $c=\mathbb E y=2d/H_0>0$ and $\mathbb E y^2=qc$.

Write $e=y-1$, $e_-=-M/(1+M)$ and $e_+=M/(1-M)$. The secant defect satisfies

$$
g=(e-e_-)(e_+-e)=\frac{M^2-\lambda^2}{(1-M^2)(1+\lambda)^2}\ge0.
$$

On $|\lambda|<M-\varepsilon$, its numerator is at least $2M\varepsilon-\varepsilon^2$ and its denominator is at most $(1-M^2)(1+M)^2$. Hence $\mathbb E g\ge G_\varepsilon$ by (14.2). Expanding the product in $y$ gives

$$
\left[\frac{2}{1-M^2}-q\right]c=\frac{1}{1-M^2}+\mathbb E g .
$$

The coefficient of $c$ is positive. Substituting this identity into $1+\alpha=2/[(1+q)c]$ proves (14.4). For $q\ge1$ its numerator divided by $1+q$ is at most $1+M^2$, as it decreases in $q$. Also $T_\varepsilon\to0$ as $\varepsilon\downarrow0$ for each fixed admissible pair. Thus the law gives zero mass to the endpoints and the secant correction is strictly positive for sufficiently small $\varepsilon$.

To get (14.5), first note $0<r\le1$. The scalar divided difference of $\log$ at positive $p,s$ is $\int_0^1[(1-t)p+ts]^{-1}dt\le(1/p+1/s)/2$ by convexity of the reciprocal. Diagonalizing $\sigma$ therefore bounds the joint BKM quadratic form by $\operatorname{Tr}X\sigma^{-1}X\le M^2$. The retained BKM quadratic form is nonnegative and is subtracted in $H_0$.

Set $u=r/(96L)$ and $\varepsilon=Mu$, so $0<u\le1$. Then $a=M^2u(\sqrt2+\sqrt u)^2\le6M^2u$. For $s>0$ the function $s[2+S+\log(1+4bM^2/s)]$ increases, since its derivative is $2+S+\log(1+4bM^2/s)-4bM^2/(s+4bM^2)>0$. Consequently

$$
T_\varepsilon
\le\frac{24u}{r}\big[2+S+\log(1+64bL/r)\big]
\le\frac{24u}{r}(L+\log L)\le\frac12.
$$

Here $1+64bL/r\le L(1+128b/r)$ and $\log L\le L$ because $L\ge1$. With $k=(1-M^2)G_\varepsilon$ we have

$$
\frac{M^2u}{8}\le k=\frac{(1-T_\varepsilon)M^2(2u-u^2)}{(1+M)^2}\le M^2.
$$

The lower bound uses $2u-u^2\ge u$ and $(1+M)^2\le4$. At $q\ge1$, (14.4) gives $M^2-\alpha\ge(1+M^2)k/(1+k)\ge k$. Now $M^2u/8=H_0/(768L)$ as claimed. In particular, at fixed $b$, an entropy bound and a positive lower bound on $H_0/M^2$ give a uniform relative separation of $\alpha/M^2$ from one when $q\ge1$.

### 14.4 Sources and scope

The endpoint estimate and the secant bounds are repo-derived ordinary proofs from `petz-environment-entropy-endpoint-law.txt`. Independent mathematical review `6b0b61646a90d6670b6e0162`, attempt 1, approved the endpoint estimate and (14.4) in the source prefix with SHA-256 `5e029c6f462d17d54456b531b886f4b372a22d6b4a598584bc168dd4ea183485`. Equation (14.5) follows from the separate scalar calculation above. The ordinary assertion $C(2)=6$ in Open Problem 8.1 remains open.

## 追加锚（本行以下为增补区）

## 15. Exact qubit flag pooling and reverse deficiency

Use the factor order $E\otimes B$ of Definition 2.1, with $B$ a qubit and an orthonormal basis of flags $j$ on $E$. Let $\sigma=\bigoplus_j S_j$ be the joint reference density, $Q=\sum_j S_j$ its retained marginal, and $P=\operatorname{Tr}_E\rho$ the retained marginal of a joint source $\rho$. For $P$ supported on $Q$, put $M=Q^{-1/2}PQ^{-1/2}$, with the inverse on $\operatorname{supp}Q$. The ordinary Petz state is $Y=\bigoplus_j\sqrt{S_j}M\sqrt{S_j}$. A deterministic grouping $j\mapsto g(j)$ defines a CPTP map $\Phi$ with Kraus operators $|g(j)\rangle\langle j|\otimes I_B$. It preserves the retained marginal and has output reference $\sigma'=\bigoplus_g S_g$, where $S_g=\sum_{j\in g}S_j$. In the notation of §11 the two output benchmarks are

$$
Y_0=\Phi(Y)=\bigoplus_g\sum_{j\in g}\sqrt{S_j}M\sqrt{S_j},
\qquad
Y_1=R_{\sigma'}(P)=\bigoplus_g\sqrt{S_g}M\sqrt{S_g}.
$$

The actual encoded source is $\rho'=\Phi(\rho)$. All logarithms are natural. The trace norm $\|\cdot\|_1$ is unhalved, and $d_{\rm tr}(A,B)=\tfrac12\|A-B\|_1$ for states.

### 15.1 Exact pooling identity and equality cases

**Theorem 15.1 (Groupwise Pauli formula).** The following formulas hold for any Hermitian $M=m_0 I+\mathbf m\cdot\boldsymbol{\sigma}$, where $\boldsymbol{\sigma}=(X,Y_{\rm P},Z)$ denotes the unscaled Pauli matrices. Work in one group and omit zero blocks. Write $S_j=(w_jI+\mathbf v_j\cdot\boldsymbol{\sigma})/2$, with $w_j=\operatorname{Tr}S_j$ and $|\mathbf v_j|\le w_j$. Put

$$
w=\sum_j w_j,\qquad \mathbf v=\sum_j\mathbf v_j,\qquad
d_j=w_j+\sqrt{w_j^2-|\mathbf v_j|^2},\qquad
D=\sum_j d_j,\qquad d=w+\sqrt{w^2-|\mathbf v|^2}.
$$

If $w=0$, both benchmark blocks vanish. For $w>0$ define

$$
C=\sum_j\frac{\mathbf v_j\mathbf v_j^{\mathsf T}}{d_j}
   -\frac{\mathbf v\mathbf v^{\mathsf T}}d,\qquad
H=(\operatorname{Tr}C)I_3-C.
$$

Then $C,H\succeq0$, $\operatorname{Tr}C=d-D$, and the group defect $B_g=(Y_1-Y_0)_g$ satisfies

$$
B_g=\tfrac12(H\mathbf m)\cdot\boldsymbol{\sigma},\qquad
\|B_g\|_1=|H\mathbf m|,\qquad
\operatorname{Tr}(M B_g)=\mathbf m^{\mathsf T}H\mathbf m.
\tag{15.1}
$$

For $\mathbf m\ne0$, set $\mathbf u=\mathbf m/|\mathbf m|$ and $c_\perp=\operatorname{Tr}[(I_3-\mathbf u\mathbf u^{\mathsf T})C]$. Then

$$
|\mathbf m|c_\perp\le \|B_g\|_1
\le |\mathbf m|\sqrt{(d-D)c_\perp}.
\tag{15.2}
$$

For a nonscalar $M$, a nonzero group has $B_g=0$ exactly when the nonzero $S_j$ are all proportional or every $S_j$ commutes with $M$. For scalar $M$ every group has zero defect.

Proof. The Pauli anticommutator identity and the eigenvalues of $\mathbf v_j\cdot\boldsymbol{\sigma}$ give

$$
\sqrt{S_j}=\tfrac12\left(\sqrt{d_j}\,I+
\frac{\mathbf v_j\cdot\boldsymbol{\sigma}}{\sqrt{d_j}}\right).
$$

Indeed the right side squares to $S_j$ and has eigenvalues $(d_j\pm|\mathbf v_j|)/(2\sqrt{d_j})\ge0$. For $\sqrt{S_j}(\mathbf m\cdot\boldsymbol{\sigma})\sqrt{S_j}$ the scalar coefficient is $\mathbf v_j\cdot\mathbf m/2$ and the Pauli coefficient is

$$
\sqrt{\det S_j}\,\mathbf m+\frac{(\mathbf v_j\cdot\mathbf m)\mathbf v_j}{2d_j}.
$$

The scalar coefficients sum to the scalar coefficient for $S_g$. The contribution $m_0 S_j$ also sums to its counterpart for $S_g$. The identity $|\mathbf v_j|^2/d_j=2w_j-d_j$, and its version for $S_g$, give $\operatorname{Tr}C=d-D$. Since $\sqrt{\det S_j}=(d_j-w_j)/2$, subtracting the Pauli coefficients proves the first formula in (15.1). Its eigenvalues are $\pm|H\mathbf m|/2$, and $\operatorname{Tr}(\sigma_i\sigma_k)=2\delta_{ik}$ for the three Pauli matrices.

Let $\mathbf r_j=\mathbf v_j/w_j$, $\mathbf r=\mathbf v/w$, and $f(\mathbf r)=\sqrt{1-|\mathbf r|^2}$. In the open unit ball the Hessian of $f$ is

$$
-\frac{I_3}{\sqrt{1-|\mathbf r|^2}}
-\frac{\mathbf r\mathbf r^{\mathsf T}}{(1-|\mathbf r|^2)^{3/2}}
\preceq -I_3.
$$

Thus $f+|\cdot|^2/2$ is concave there and on the closed ball by continuity. Applying Jensen's inequality with weights $w_j/w$ gives

$$
d-D\ge \tfrac12\sum_j w_j|\mathbf r_j-\mathbf r|^2.
\tag{15.3}
$$

In particular $d=D$ holds exactly when the $\mathbf r_j$ coincide. Expanding the weighted covariance gives

$$
C=\sum_j d_j
\left(\frac{\mathbf v_j}{d_j}-\frac{\mathbf v}{D}\right)
\left(\frac{\mathbf v_j}{d_j}-\frac{\mathbf v}{D}\right)^{\mathsf T}
+\frac{d-D}{Dd}\mathbf v\mathbf v^{\mathsf T}.
$$

This proves $C\succeq0$, so $0\preceq H\preceq(d-D)I_3$. Since $\mathbf u^{\mathsf T}H\mathbf u=c_\perp$, Cauchy–Schwarz gives the lower bound in (15.2), and $H^2\preceq(d-D)H$ gives the upper bound. If $d=D$ all $\mathbf r_j$ coincide and $H=0$. If $d>D$, the transverse trace of the covariance expression vanishes exactly when $\mathbf v$ and every $\mathbf v_j/d_j-\mathbf v/D$ belong to $\mathbb R\mathbf m$. This is equivalent to $\mathbf v_j\in\mathbb R\mathbf m$ for every $j$, which is equivalent to $[S_j,M]=0$ by the Pauli commutator identity. Equation (15.2) makes vanishing transverse trace equivalent to zero defect. The case $\mathbf m=0$ follows directly from (15.1). Every $d_j$ used in the proof is positive, including for a rank-one block.

For a physical likelihood, the scalar $\Gamma$ of (11.1) is $\sum_g\mathbf m^{\mathsf T}H_g\mathbf m$, since tracing out the remaining flag sums the group defects. Equation (15.1) gives the individual benchmark differences for the deterministic grouping in §11.

### 15.2 Physical score and a common reverse channel

Let the actual source be block diagonal, $\rho=\bigoplus_j\rho_j$, with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$ and finite positive $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$. Put $R_j=\rho_j-Y_j$ and $n=\sum_j\|R_j\|_1$. Suppose each group admits a Hermitian contraction $A_g$ such that

$$
\operatorname{Tr}(A_g R_j)\ge (1-\varepsilon)\|R_j\|_1
\qquad(j\in g),\qquad 0\le\varepsilon<1.
$$

Then

$$
\|\rho'-Y_1\|_1\ge L,\qquad
L=(1-\varepsilon)n-\sum_g|\mathbf m|\sqrt{(d_g-D_g)c_{\perp,g}},
\tag{15.4}
$$

where the summand is zero for $w_g=0$ or $\mathbf m=0$. If $L>0$, the actual compressed score satisfies

$$
\frac{\|\rho'-Y_1\|_1^2}{\Delta_\Phi}\ge \frac{L^2}{\Delta},
\qquad
\Delta_\Phi=D(\rho'\Vert\sigma')-D(P\Vert Q)>0.
$$

Indeed trace-norm duality, followed by summation over the groups, gives $\|\rho'-Y_0\|_1\ge(1-\varepsilon)n$. Apply the triangle inequality and (15.2) to $Y_1-Y_0$ to get (15.4). Data processing for $\Phi$ gives $\Delta_\Phi\le\Delta$ and data processing for the output partial trace gives $\Delta_\Phi\ge0$. If $\Delta_\Phi=0$, equality in the relative-entropy data-processing inequality for that partial trace would give $\rho'=Y_1$ by Petz recovery. This contradicts $L>0$. To obtain the group-test condition for $0<\varepsilon<1$, choose a sign contraction of each $R_j$ and a member of a finite operator-norm $\varepsilon$-net of Hermitian contractions within distance $\varepsilon$ of it. Refine the partition by the selected net member. The trace bound follows from trace-norm duality. Singleton groups meet the condition at $\varepsilon=0$. If the original groups obey the proportionality or commutation conditions of Theorem 15.1, every subgroup still obeys the same condition. The number of groups needed for such an exact partition can grow with the flag count. For example, a collection of pairwise distinct normalized blocks all failing to commute with $M$ can only be grouped as singletons.

Suppose every group has zero defect at $M$. There is a single reverse CPTP map from the pooled to the original recovered experiment for the whole family of positive semidefinite affine likelihoods $\alpha I+\beta M$ with real $\alpha,\beta$ and $\operatorname{Tr}[Q(\alpha I+\beta M)]=1$. The family includes the reference at likelihood $I$. In a proportional group $S_j=(w_j/w)S_g$, keep the retained state and restore label $j$ with probability $w_j/w$. In a commuting group for nonscalar $M$, measure its eigenbasis, keep the resulting eigenstate, and restore label $j$ with probability equal to its diagonal reference weight divided by the total reference weight on that eigenline. A zero total weight can use any label because the family has zero mass there. Each likelihood acts by the same scalar on the given eigenline in every block, so this operation gives each original recovered block. Read the pooled flag to select the group channel and complete zero groups by state preparation. For scalar $M$ the normalized family consists of the reference alone and a preparation channel suffices. The encoder and the common reverse channel tensorize for every positive integer number of copies.

### 15.3 A faithful binary separation with an unequal prior

Take $S_\pm=(I\pm(3/5)Z)/4$, $\rho_\pm=(I+(1/2)X)/4$, and let $\Phi$ erase the entire flag. Then $Q=I/2$, $P=(I+(1/2)X)/2$, and $M=I+(1/2)X$. The joint densities are faithful. Since $\rho_\pm=P/2$, $\operatorname{Tr}\rho\log\rho=\operatorname{Tr}P\log P-\log 2$. The diagonal entries of each $\rho_\pm$ in the $Z$ basis equal $1/4$, and the scalar part of $\log S_\pm$ is $\tfrac12\log[(1-(3/5)^2)/16]$. Thus

$$
\Delta=-\tfrac12\log(1-(3/5)^2)=\log(5/4),\qquad
Y_\pm=\frac{I\pm(3/5)Z+(2/5)X}{4}.
$$

The formula for $Y_\pm$ follows because $\sqrt{S_\pm}X\sqrt{S_\pm}=(1/5)X$. The source-minus-recovery blocks are $[(1/10)X\mp(3/5)Z]/4$. Each has trace norm $\sqrt{37}/20$, so

$$
\|\rho-Y\|_1=\frac{\sqrt{37}}{10},\qquad
\frac{\|\rho-Y\|_1^2}{\Delta}=\frac{37}{100\log(5/4)}<6.
$$

The last bound follows from $\log(5/4)\ge1/5$.

Consider the reference and recovered state $(\sigma,Y)$ and their actual images $(\Phi(\sigma),Y_0)$. With prior $\pi$ on $Y$, the minimum binary error is $(1-\|\pi Y-(1-\pi)\sigma\|_1)/2$. In fact the error for an effect $T$ declaring $Y$ is $\pi-\operatorname{Tr}T[\pi Y-(1-\pi)\sigma]$, and the positive spectral projection maximizes the trace. At $\pi=1/2$, the trace norm $\|Y-\sigma\|_1=\|Y_0-\Phi(\sigma)\|_1=2/5$ gives error $2/5$ in both experiments. At $\pi=5/8$, write $t=(1-\pi)/\pi=3/5$. In each flag the block of $Y-t\sigma$ is

$$
\frac{(2/5)I\ \pm(6/25)Z+(2/5)X}{4}.
$$

Its Pauli numerator has length $2\sqrt{34}/25>2/5$, so the two eigenvalues have opposite signs. The two blocks have total trace norm $2\sqrt{34}/25$. The pooled signed difference is $[(2/5)I+(2/5)X]/2$, positive semidefinite with trace norm $2/5$. The minimum error after pooling therefore exceeds the original minimum by

$$
\frac{\sqrt{34}-5}{40}.
\tag{15.5}
$$

In the original experiment the optimal positive-outcome effect projects onto the positive eigenline separately in each flag. If a reverse channel has maximum per-hypothesis trace-distance error $e$, applying this decision to its outputs changes the original Bayes error by at most $e$, because an effect changes probability by at most the trace distance. Pulling the decision back through the channel gives a decision on the encoded states, so $e$ is at least (15.5).

For this source, $\rho'=P$ and $Y_1=P$, whereas $Y_0=(I+(2/5)X)/2$. Hence $\|Y_1-Y_0\|_1=1/10$. The actual compressed loss and residual both vanish, so the positive-loss score is undefined after erasure.

### 15.4 Attained one-copy deficiency for three hypotheses

Fix $0<\kappa<1$, $0<b<1$, and $s=b\sqrt{1-\kappa^2}$. Let $j\in\{-1,1\}$, $a\in\{-1,0,1\}$, and use

$$
S_j=\frac{I+j\kappa Z}{4},\qquad
P_a=\frac{I+abX}{2},\qquad
\rho_{a,j}=P_a/2.
$$

The ordinary Petz state $Y_a$ has blocks $Y_{a,j}=(I+j\kappa Z+asX)/4$. Its actual encoded image under the flag trace is $V_a=(I+asX)/2$. Write $\mathsf F=(Y_a)_a$ and $\mathsf E=(V_a)_a$. For experiments $\mathsf G=(G_a)_a$ and $\mathsf H=(H_a)_a$, define

$$
\delta(\mathsf G,\mathsf H)=
\inf_{\mathcal R\ {\rm CPTP}}\max_a d_{\rm tr}(\mathcal R(G_a),H_a).
$$

**Theorem 15.2 (Attained three-hypothesis deficiency).** All pairwise one-copy equal-prior errors agree in $\mathsf E$ and $\mathsf F$. The directional deficiencies are

$$
\delta(\mathsf F,\mathsf E)=0,\qquad
\delta(\mathsf E,\mathsf F)=\tfrac12\sqrt{s^2(1-u)^2+(\kappa-z)^2}>0,
\tag{15.6}
$$

where

$$
u=\frac{s^2}{s^2+\lambda},\qquad z=\frac{\kappa}{1+\lambda},\qquad
u^2+z^2=1,\qquad \lambda>0.
$$

The multiplier is unique and the deficiency is attained by a common decoder.

Proof. The forward encoder is the flag trace. Conjugate the negative flag by $X$ and leave the positive flag fixed. The resulting joint state is the product of the uniform flag with $W_a=(I+\kappa Z+asX)/2$. Discarding that independent flag and adjoining it with inverse conjugation give exact channels in both directions between $(W_a)_a$ and $\mathsf F$. Composing any decoder with these channels and using trace-distance contractivity shows that the two target experiments have the same deficiency from $\mathsf E$. The trace norm of $W_a-W_{a'}$ is $|a-a'|s$, which equals $\|V_a-V_{a'}\|_1$. This proves the pairwise claim.

Since $V_a$ is diagonal in the $X$ basis, a channel on these inputs is determined by its outputs on the two eigenprojections of $X$. Every pair of qubit densities is realizable by measuring that basis and preparing the corresponding state. Conjugation by $Z$ reverses $a$ for both $V_a$ and $W_a$. Average a decoder with the decoder obtained by conjugating its input and output by $Z$. Convexity of trace distance and invariance under conjugation show that its maximum error cannot increase. The averaged preparation states have Bloch vectors $(u,y,z)$ and $(-u,-y,z)$, with $u^2+y^2+z^2\le1$. Their mixture for hypothesis $a$ has Bloch vector $(as u,as y,z)$. The central error is $|\kappa-z|/2$ and each endpoint error is

$$
\tfrac12\sqrt{s^2(1-u)^2+s^2y^2+(\kappa-z)^2}.
$$

The endpoint error dominates the central one. Taking $y=0$ preserves feasibility and weakly decreases the objective. Hence four times the squared deficiency is the minimum of $\psi(u,z)=s^2(1-u)^2+(\kappa-z)^2$ on the closed unit disk.

The function $s^4/(s^2+\lambda)^2+\kappa^2/(1+\lambda)^2$ decreases continuously from $1+\kappa^2$ to $0$ for $\lambda\ge0$. The unique value $1$ determines the claimed $\lambda$. For $p=(u,z)$ on the unit circle, $\nabla\psi(p)=-2\lambda p$. For any feasible $q$,

$$
\psi(q)-\psi(p)=(q-p)^{\mathsf T}
\begin{pmatrix}s^2&0\\0&1\end{pmatrix}(q-p)
+2\lambda(1-p^{\mathsf T}q)\ge0.
$$

The minimum is positive because $(1,\kappa)$ is outside the disk. Measuring $X$, preparing the pure states with Bloch vectors $(\pm u,0,z)$, adjoining the uniform flag, and undoing the flag-controlled conjugation attains (15.6) simultaneously. For $\kappa=3/5$ and $b=1/2$ the value is approximately $0.0383980$.

Requiring the decoder to restore the reference exactly imposes $z=\kappa$. The same disk optimization then gives $u=\sqrt{1-\kappa^2}$ and the attained reverse error $s(1-\sqrt{1-\kappa^2})/2$. For $\kappa=3/5$ and $b=1/2$ this error equals $1/25$. The unrestricted optimizer has $z=\kappa/(1+\lambda)<\kappa$ and gives strictly smaller error.

For the two endpoint sources $\rho_{a,j}=P_a/2$, the joint entropy calculation in §15.3 gives $\Delta=-\tfrac12\log(1-\kappa^2)>0$, independently of $b$. Equation (15.6) compares ordinary Petz states with their encoded images. The recomputed ordinary Petz states for full flag erasure are the retained states $P_a$.

### 15.5 Exact reverse recovery on singular supports

The following criterion holds in arbitrary finite retained dimension. Use the same deterministic pooling with block-diagonal reference, and let $M$ be a physical likelihood. For each nonzero group write $S=\sum_j S_j$. On the Hilbert–Schmidt space of operators on $\operatorname{supp}S$, compress $M$ to this support and define

$$
\mathcal S(B)=\sqrt S\,B\sqrt S,\qquad
\mathcal K_j(B)=\sqrt{S_j}\,B\sqrt{S_j},\qquad
\mathcal K=\sum_j\mathcal K_j,\qquad
\mathcal A=\mathcal S^{-1/2}\mathcal K\mathcal S^{-1/2},\qquad
x=\mathcal S^{1/2}M.
$$

Here the powers of $\mathcal S$ are powers of a positive definite Hilbert–Schmidt operator. Each $\mathcal K_j$ is positive semidefinite on this space. The half-density operator comparison in the proof of Theorem 11.1 gives $0\preceq\mathcal K\preceq\mathcal S$. In that comparison apply the block-sum map to $\bigoplus_jS_j$ on this group and evaluate on its output support. Its adjoint repeats the output operator in every block. The comparison holds also for unnormalized blocks and singular references because its proof uses the Schur complement and continuity. Thus $0\preceq\mathcal A\preceq I$.

**Proposition 15.3 (Reverse channel and recomputation).** One reverse channel sends the pooled reference and the encoded ordinary Petz state to their respective original states exactly if and only if every nonzero group satisfies

$$
\mathcal A(I-\mathcal A)x=0.
\tag{15.7}
$$

The same condition characterizes common reverse recovery for the normalized positive semidefinite affine likelihood family including $I$ and $M$. Equality of the recomputed and encoded ordinary Petz states holds exactly when $(I-\mathcal A)x=0$ in every group. The two conditions coincide if each nonzero group contains an $S_j$ faithful on $\operatorname{supp}S$. In general, (15.7) allows the component of $x$ in $\ker\mathcal A$ in addition to its component in the $1$-eigenspace.

Proof. For the supported pair $(Y,\sigma)$, any reverse channel gives equality in relative-entropy data processing by applying data processing in both directions. By Petz's equality theorem this implies exact recovery by the reference Petz channel of the pooling map. On the output support of one group the channel is

$$
B\longmapsto \bigoplus_j\mathcal K_j\mathcal S^{-1}(B).
$$

Its trace on a group equals $\operatorname{Tr}B$ since $\sum_jS_j=S$. A projection onto the output reference support followed by this channel, and state preparation on the complementary outcome, gives a CPTP completion. It preserves the reference and recovers $Y$ exactly when it sends the encoded group block $\mathcal K M$ to $(\mathcal K_j M)_j$. This is equivalent to $\mathcal K_j(M-\mathcal S^{-1}\mathcal K M)=0$ for every $j$. Summing gives $\mathcal K(M-\mathcal S^{-1}\mathcal K M)=0$. Conversely the vanishing quadratic form of this sum forces the quadratic form of each positive $\mathcal K_j$ to vanish on $M-\mathcal S^{-1}\mathcal K M$, so each $\mathcal K_j$ kills that operator. Changing variables by $\mathcal S^{1/2}$ gives (15.7). Linearity then gives a common reverse channel for the affine family. For recomputation, $\mathcal K M=\mathcal S M$ is exactly $(I-\mathcal A)x=0$. If any $S_j$ is faithful on the group support, $\mathcal K_j$ is positive definite there and $\ker\mathcal A=\{0\}$. The eigenspace assertions follow from $0\preceq\mathcal A\preceq I$.

For a physical singular example, take $S_{e,\pm}=\Pi_{e,\pm}/4$ for $e=x,z$, where $\Pi_{e,\pm}$ are the eigenprojections of $X$ or $Z$ for eigenvalues $\pm1$. Pool the two $z$ flags and carry through the two $x$ flags. Use source blocks $\rho_{e,+}=(3/8)\Pi_{e,+}$ and $\rho_{e,-}=(1/8)\Pi_{e,-}$. They are supported on the corresponding reference blocks, giving finite loss. Summation gives $Q=I/2$ and $P=(I+(X+Z)/4)/2$, hence $M=I+(X+Z)/4$. In the pooled $z$ group, the encoded block is $(I+Z/4)/4$ and the recomputed block is $M/4$. The encoded group block for any affine likelihood is the sum of its two $Z$-diagonal label blocks. Measuring $Z$ and restoring the corresponding flag recovers them exactly. Acting identically on the two $x$ flags completes the common reverse channel.

### 15.6 An affinity gap on the $N\Delta$ scale

Keep the reference and recovered states of §15.4. Fix $0<\kappa<1$ and take $b\downarrow0$ with $b^2+\kappa^2<1$. For the endpoint hypotheses $a=\pm1$ now use joint sources with blocks $\rho_{a,j}=(I+j\kappa Z+abX)/4$. They are faithful, converge to the reference, and have retained states $P_a=(I+abX)/2$, so $Y_a$, $V_a$ and $W_a$ are as above for this $b$. The central retained state may be realized by the reference itself. Let

$$
h(r)=-\tfrac{1+r}{2}\log\tfrac{1+r}{2}
      -\tfrac{1-r}{2}\log\tfrac{1-r}{2}.
$$

Both endpoint sources have the same entropy loss

$$
\Delta(b)=h(\kappa)-h\!\left(\sqrt{\kappa^2+b^2}\right)-\log 2+h(b),
\qquad
\lim_{b\downarrow0}\frac{\Delta(b)}{b^2}
=c_\kappa=\tfrac12\left(\frac{\operatorname{atanh}\kappa}{\kappa}-1\right)>0.
\tag{15.8}
$$

Indeed their $Z$ diagonals agree with those of the reference, so $D(\rho_a\Vert\sigma)$ equals the joint reference entropy minus the joint source entropy. Each joint entropy is $\log 2$ plus $h$ at the corresponding Bloch radius, while $D(P_a\Vert Q)=\log 2-h(b)$. Expanding at fixed $\kappa>0$ using $h'(\kappa)=-\operatorname{atanh}\kappa$ and $h''(0)=-1$ gives (15.8). The positivity follows from $\operatorname{atanh}\kappa>\kappa$. The endpoint source residual norm is $b(1-\sqrt{1-\kappa^2})$, obtained by subtracting the recovered $X$ coefficient in each block. At $\kappa=3/5$ the score $\|\rho_a-Y_a\|_1^2/\Delta(b)$ tends to $(1/25)/c_\kappa<1$, since $\operatorname{atanh}\kappa\ge\kappa+\kappa^3/3$ gives $c_\kappa\ge\kappa^2/6>1/25$ at this value. Thus this physical realization lies below every strict $6+\eta$ threshold with $\eta>0$ for sufficiently small $b$.

For states $A,B$ let $f(A,B)=\|\sqrt A\sqrt B\|_1$ denote root fidelity and $\mathcal B(A,B)=\operatorname{Tr}(\sqrt A\sqrt B)$ their affinity. Appending the uniform flag and undoing the flag-controlled conjugation preserve both quantities. In dimension two the squared trace norm of $\sqrt A\sqrt B$ is the sum of its two squared singular values plus twice their product, so $f(A,B)^2=\operatorname{Tr}(AB)+2\sqrt{\det A\det B}$. For the two pairs this gives

$$
f(W_+,W_-)=f(V_+,V_-)=\sqrt{1-s^2},
\qquad s=b\sqrt{1-\kappa^2}.
$$

For $W_\pm$ the quantities in the formula are $(1+\kappa^2-s^2)/2$ and $(1-\kappa^2-s^2)/4$ for the trace product and each determinant, respectively. The $V_\pm$ values are obtained by setting the common $Z$ coefficient to zero. The fidelity equality persists on all tensor powers by multiplicativity.

For a pair of qubit states of Bloch vectors $\mathbf r_\pm$ with equal radius $r$, the square-root formula of §15.1 yields affinity $\tfrac12(d+\mathbf r_+\cdot\mathbf r_-/d)$ for $d=1+\sqrt{1-r^2}$. Using $d+r^2/d=2$ gives

$$
\mathcal B(W_+,W_-)=1-\frac{s^2}{1+\sqrt{1-\kappa^2-s^2}},\qquad
\mathcal B(V_+,V_-)=\sqrt{1-s^2}=1-\frac{s^2}{1+\sqrt{1-s^2}}.
$$

In particular $D_N=\mathcal B(V_+,V_-)^N-\mathcal B(W_+,W_-)^N>0$ for every $N\ge1$, and tensor products multiply the affinities.

For completeness, affinity is nondecreasing under CPTP maps by the half-density argument of Theorem 11.1 applied with two states. On Hilbert–Schmidt space use left multiplication by $A$ and right multiplication by $B$ as the diagonal operators, and $\mathcal L_{\sqrt A}\mathcal R_{\sqrt B}$ as the off-diagonal operator. The block matrix is positive by factoring with the column of the two commuting positive square roots. Conjugating the block matrix by $\operatorname{diag}(\Psi,\Psi)$ for a CPTP map $\Psi$, unital Schwarz for $\Psi^\dagger$ bounds the diagonals by $\mathcal L_{\Psi(A)}$ and $\mathcal R_{\Psi(B)}$. Adding $tI$ to both diagonals, the Schur complement and square-root monotonicity give the upper bound on the transported off-diagonal operator by the product of the square roots of the enlarged diagonals. Let $t\downarrow0$ and pair this operator inequality against the identity. Since $\Psi^\dagger(I)=I$, it yields $\mathcal B(\Psi(A),\Psi(B))\ge\mathcal B(A,B)$.

If two states $A,B$ have trace distance at most $e$, then $\|\sqrt A-\sqrt B\|_2\le\sqrt{2e}$, where $\|\cdot\|_2$ is the Hilbert–Schmidt norm. To see the square-root inequality, write $T=\sqrt A-\sqrt B$ and use $\operatorname{sgn}T$ as a trace-norm test for $A-B=\sqrt A\,T+T\sqrt B$. Cyclicity gives $\operatorname{Tr}|T|(\sqrt A+\sqrt B)$, which is at least $\operatorname{Tr}T^2$ because in an eigenbasis of $T$ the diagonal of $\sqrt A+\sqrt B$ bounds the absolute diagonal of $T$. Expanding the difference of two affinities under the trace and using Cauchy–Schwarz with $\|\sqrt A\|_2=1$ for each state therefore bounds the affinity change by $2\sqrt{2e}$ when both arguments change by at most $e$ in trace distance.

Apply these two inequalities to any decoder from $(V_a^{\otimes N})_a$ to $(Y_a^{\otimes N})_a$, composing with the exact channel to $(W_a^{\otimes N})_a$. Its maximum trace-distance error $e$ bounds the error on each endpoint after the composition. The decoder's output affinity is at least the input affinity and differs from the target affinity by at most $2\sqrt{2e}$. Therefore $e\ge D_N^2/8$ for collective decoders as well. Write $\mathsf E^N$ and $\mathsf F^N$ for the two experiments of tensor powers with the same hypothesis on all copies. If $N\Delta(b)\to\ell\in(0,\infty)$ along positive integers $N$ as $b\downarrow0$, set $\gamma=(1-\kappa^2)\ell/c_\kappa$. Then $Ns^2\to\gamma$, $Ns^4\to0$, and taking logarithms of the exact affinity expressions gives

$$
\liminf_{b\downarrow0}\delta(\mathsf E^{N},\mathsf F^{N})
\ge\frac18\left[
 e^{-\gamma/2}-e^{-\gamma/(1+\sqrt{1-\kappa^2})}
\right]^2>0.
\tag{15.9}
$$

The strict sign follows from $0<\kappa<1$ and $\gamma>0$. The scale uses the entropy loss of the actual endpoint sources, and the deficiency concerns the recovered hypotheses and their encoded images.

### 15.7 Sources and scope

The pooling identities specialize the benchmark comparison of §11 to a block-diagonal reference and deterministic grouping. The ordinary recovery and relative-entropy equality steps use Petz's channel theorem. Independent mathematical reviews checked the pooling and Bayes-risk formulas, the attained one-copy errors, the support criterion, and the collective affinity bound. Lean verification is pending. The strict score-preservation and coherent-environment cases of Open Problem 8.1 remain open. [Petz, *Sufficiency of channels over von Neumann algebras*, QJM 39 (1988), 97–108](https://doi.org/10.1093/qmath/39.1.97)

## 追加锚（本行以下为增补区）

## 16. Local Helstrom risks for ordinary Petz flag pooling

Erasing the flag in §15.6 strictly increases the limiting binary Bayes error on the scale $N\Delta\to\ell\in(0,\infty)$ at every fixed interior prior. The unpooled experiment has a displaced thermal oscillator limit. Its optimal risk is attained asymptotically by a finite-copy collective POVM. With classical feedback and one copy measured at a time, the attainable limiting risk equals that of the pooled experiment.

### 16.1 Supported sources and the local testing problem

Use the factor order and flag trace $\Phi=\operatorname{Tr}_E$ of §15. Fix $0<\kappa<1$. For $j=\pm1$, $a\in[-1,1]$ and $0<b<\sqrt{1-\kappa^2}$, take the reference and actual joint source blocks

$$
S_j=\frac{I+j\kappa Z}{4},
\qquad
\rho_{a,j}=\frac{I+j\kappa Z+abX}{4}.
$$

Every source block and reference block is positive definite, since $\kappa^2+a^2b^2<1$. The central source is the reference. The retained states are $Q=I/2$ and $P_a=(I+abX)/2$. The ordinary Petz state $Y_a$ for this reference and partial trace and its actual pooled image $V_a$ are

$$
Y_{a,j}=\sqrt{S_j}(I+abX)\sqrt{S_j}
       =\frac{I+j\kappa Z+asX}{4},
\qquad
V_a=\Phi(Y_a)=\frac{I+asX}{2},
\qquad s=b\sqrt{1-\kappa^2}.
\tag{16.1}
$$

Here $\sqrt{S_j}X\sqrt{S_j}=\sqrt{1-\kappa^2}\,X/4$. The ordinary Petz state recomputed after erasure is $P_a$. The two experiments in this section use $Y_a$ and $V_a$.

Let $\mathcal C$ conjugate by $X$ on the negative flag, act by the identity on the positive flag and then trace out the flag. The state after the controlled conjugation is the product of a uniform flag and $W_a=(I+\kappa Z+asX)/2$. Adjoining a uniform flag and undoing the conjugation defines a channel $\mathcal J$ with $\mathcal J(W_a)=Y_a$, while $\mathcal C(Y_a)=W_a$. Both channels are independent of $a$ and tensorize.

The binary hypotheses are $a=+1$ and $a=-1$, with prior $\pi$ on plus and $1-\pi$ on minus. The entropy loss $\Delta(b)=D(\rho_a\Vert\sigma)-D(P_a\Vert Q)$ of either endpoint source is given by (15.8). In the joint limit $N\to\infty$, $b=b_N\to0$, $N\Delta(b_N)\to\ell\in(0,\infty)$, set

$$
\xi=\sqrt{\frac{(1-\kappa^2)\ell}{c_\kappa}},
\qquad
c_\kappa=\frac12\left(\frac{\operatorname{atanh}\kappa}{\kappa}-1\right).
\tag{16.2}
$$

Then $\sqrt N\,s_N\to\xi>0$ and $Ns_N^4\to0$. Write $R_N^Y(\pi)$ and $R_N^V(\pi)$ for the optimal binary errors on $Y_a^{\otimes N}$ and $V_a^{\otimes N}$, respectively, with the same $a$ on all copies.

### 16.2 Exact limiting risks at fixed polarization

Let $\Phi_{\rm G}$ be the standard normal distribution function. On $L^2(\mathbb R)$ let $\mathsf Q,\mathsf P$ be position and momentum with $[\mathsf Q,\mathsf P]=iI$. Let $D(z)=\exp(zA^\dagger-\bar z A)$, with $A$ the oscillator annihilation operator and $\mathsf Q=(A+A^\dagger)/\sqrt2$. Define

$$
p=\frac{1-\kappa}{1+\kappa},
\qquad
\tau_0=(1-p)\sum_{n=0}^\infty p^n|n\rangle\langle n|,
\qquad
d=\frac{\xi}{\sqrt{2\kappa}},
\qquad
\tau_\pm=D(\pm d/\sqrt2)\tau_0D(\pm d/\sqrt2)^\dagger.
$$

**Theorem 16.1 (Local Bayes risks).** In the joint limit of §16.1, the limits for $0<\pi<1$ are

$$
\begin{aligned}
R_{\rm cl}(\pi)
 &=\lim_{N\to\infty}R_N^V(\pi)
 =\pi\Phi_{\rm G}(q_\pi-\xi)+(1-\pi)\Phi_{\rm G}(-q_\pi-\xi),
 \qquad q_\pi=\frac{\log((1-\pi)/\pi)}{2\xi},\\
R_{\rm q}(\pi)
 &=\lim_{N\to\infty}R_N^Y(\pi)
 =\frac{1-\|\pi\tau_+-(1-\pi)\tau_-\|_1}{2}
 <R_{\rm cl}(\pi).
\end{aligned}
\tag{16.3}
$$

Both convergences are uniform on $[0,1]$, with limiting error zero at both endpoints. The gap has a positive minimum on every closed subinterval of $(0,1)$. At $\pi=1/2$ the classical limit is $\Phi_{\rm G}(-\xi)$, and the two limits at this prior are the respective limiting minimax risks.

Proof. The states $V_a$ commute in the $X$ basis. Measuring all $X$ eigenvalues $\epsilon_i=\pm1$ gives the full statistical experiment, since the measured eigenstates can be prepared again. Under endpoint $a$, $T_N=N^{-1/2}\sum_i\epsilon_i$ converges in distribution to $\mathcal N(a\xi,1)$ by the bounded triangular-array central limit theorem, with means $\mathbb E_a\epsilon_i=as_N$ and variances $1-s_N^2$ at the endpoints. The log likelihood ratio of plus to minus is $\sqrt N\log[(1+s_N)/(1-s_N)]\,T_N$. Its coefficient tends to $2\xi$, so the Bayes threshold for $T_N$ tends to $q_\pi$. The limiting distributions give zero probability to the threshold. This yields the first line of (16.3).

For the quantum limit, let $\theta_s=\arctan(s/\kappa)$ and $r_s=\sqrt{\kappa^2+s^2}$. For $a=\pm1$ the qubit $W_a$ and the rotation $\widetilde W_a=e^{-ia\theta_sY_{\rm P}/2}W_0e^{ia\theta_sY_{\rm P}/2}$ have the same eigenbasis. Their Bloch radii are $r_s$ and $\kappa$, respectively. Their relative entropy is the Bernoulli relative entropy at parameters $(1+r_s)/2$ and $(1+\kappa)/2$. At fixed $0<\kappa<1$, Taylor expansion in the first parameter bounds it by $O((r_s-\kappa)^2)=O(s^4)$. Relative-entropy additivity and Pinsker's inequality give $\|W_a^{\otimes N}-\widetilde W_a^{\otimes N}\|_1=o(1)$ simultaneously for both labels.

In Guţă and Kahn's Eq. (1.1), take $\mu=(1+\kappa)/2$ and $\mathbf u=(0,-a\sqrt N\,\theta_{s_N}/2)$, so their $U(\mathbf u/\sqrt N)=\exp(i(u_xX+u_yY_{\rm P})/\sqrt N)$ gives $\widetilde W_a$. The parameters lie in a fixed bounded interval in each coordinate. In their Eq. (1.2), $\alpha_{\mathbf u}=-u_y+iu_x$ and the oscillator displacement is $\sqrt{2\mu-1}\,\alpha_{\mathbf u}\to a\xi/(2\sqrt\kappa)=ad/\sqrt2$. Its thermal parameter is $(1-\mu)/\mu=p$. Strong continuity of the displacement unitaries gives trace-norm continuity of their conjugation of $\tau_0$ by finite-rank approximation. The two channels $T_N^{\rm GK}$ and $S_N^{\rm GK}$ of Theorem 1.1 and Eqs. (1.3)–(1.4), together with the radial comparison, therefore satisfy

$$
\max_{a=\pm1}\|T_N^{\rm GK}(W_a^{\otimes N})-\tau_a\|_1\to0,
\qquad
\max_{a=\pm1}\|S_N^{\rm GK}(\tau_a)-W_a^{\otimes N}\|_1\to0.
\tag{16.4}
$$

Guţă and Kahn's §7.3, Theorem 7.9, gives the two-state reduction for their fixed-Bloch-radius family and the pure-case minimax risk $(1-\sqrt{1-e^{-4|\mathbf u|^2}})/2$. The radial comparison applies the reduction to the actual full-rank recovered states in (16.1). [Guţă and Kahn, *Local asymptotic normality for qubit states*, Phys. Rev. A 73, 052108 (2006), arXiv:quant-ph/0512075v3](https://arxiv.org/html/quant-ph/0512075v3)

Each channel in (16.4) transfers binary decisions with a change in error bounded by its maximum per-hypothesis trace distance. Together with the exact flag channels this proves convergence to the Helstrom expression in (16.3). Each finite or limiting optimal risk is $1$-Lipschitz in the prior, since every test has error affine in $\pi$ with slope in $[-1,1]$. Pointwise convergence on the compact prior interval, including the endpoints, thus yields uniform convergence. At the symmetric prior, conjugation by $Z^{\otimes N}$ interchanges the endpoints for $W$ and $V$, and position parity interchanges them for the oscillator. Averaging a Bayes-optimal test with its conjugate with outcomes interchanged gives equal conditional errors and preserves its Bayes risk. This gives the minimax claims.

### 16.3 Strict mixed-state gap and finite-copy POVMs

By Mehler's identity the thermal density has a continuous position kernel

$$
K(x,y)=\sqrt{\kappa/\pi_{\rm c}}\,
        \exp[-A_0(x^2+y^2)+B_0xy],
\qquad
A_0=\frac{1+p^2}{2(1-p^2)},\qquad B_0=\frac{2p}{1-p^2},
$$

Here $\pi_{\rm c}$ denotes the circle constant, and $2A_0-B_0=\kappa$. Indeed the thermal density is the sum of the real Hermite projectors weighted by $(1-p)p^n$. The series converges in Hilbert–Schmidt norm and Mehler's formula sums the pointwise kernel. The translated kernels are $K_\pm(x,y)=K(x,y)\exp[\pm\kappa d(x+y)-\kappa d^2]$. The $\mathsf Q$ measurement has densities $\sqrt{\kappa/\pi_{\rm c}}\exp[-\kappa(x\mp d)^2]$. After the outcome rescaling $x\mapsto\sqrt{2\kappa}\,x$, these are $\mathcal N(\pm\xi,1)$.

Fix $0<\pi<1$ and put $L_\pi=\pi\tau_+-(1-\pi)\tau_-$ and $t=\log((1-\pi)/\pi)/(4\kappa d)$. The optimal effect based on $\mathsf Q$ alone is the multiplication projection $P_t=1_{(t,\infty)}$ for declaring plus. Take $f_+,f_-$ to be the normalized indicators of $[t+2,t+3]$ and $[t-1,t-1/2]$, respectively. Their span reduces $P_t$, whose compression is $\operatorname{diag}(1,0)$ in this basis. The kernel of $L_\pi$ is strictly positive whenever $x+y>2t$, so $B_\pi=\langle f_+,L_\pi f_-\rangle>0$. Write $A_\pi=\langle f_+,L_\pi f_+\rangle$ and $C_\pi=\langle f_-,L_\pi f_-\rangle$. Define $F_\pi$ to agree with $P_t$ on the orthogonal complement of the span and to project onto the largest eigenline of the compression of $L_\pi$ on the span. This increases the success term $\operatorname{Tr}(P_t L_\pi)$ by the largest eigenvalue of the compression minus $A_\pi$, namely

$$
G_\pi=\frac{\sqrt{(A_\pi-C_\pi)^2+4B_\pi^2}-(A_\pi-C_\pi)}{2}>0.
\tag{16.5}
$$

Consequently $R_{\rm cl}(\pi)-R_{\rm q}(\pi)\ge G_\pi$. Continuity of the two risks gives the positive minimum gap on each closed interior prior interval.

For the actual recovered input $Y_a^{\otimes N}$, the effect for plus is $(\mathcal C^{\otimes N})^\dagger (T_N^{\rm GK})^\dagger(F_\pi)$, with its complement for minus. This can be written entirely as a finite-dimensional effect. On the $N$ retained qubits use the total-spin decomposition of Guţă and Kahn's Eq. (4.5), $\bigoplus_J\mathcal H_J\otimes\mathcal M_{N,J}$ with multiplicity spaces $\mathcal M_{N,J}$. For the spin isometry $I_J:|J,m\rangle\mapsto|J-m\rangle$ of their Eq. (5.1), their channel traces out the multiplicities after these isometries. Thus the two effects on the original flagged copies are $E_{N,\pi}$ and $I-E_{N,\pi}$ with

$$
E_{N,\pi}=(\mathcal C^{\otimes N})^\dagger
\left(\bigoplus_J(I_J^\dagger F_\pi I_J)\otimes I_{\mathcal M_{N,J}}\right).
\tag{16.6}
$$

Each spin-block matrix has entries $\langle J-m|F_\pi|J-m'\rangle$. The compressions lie between zero and identity, and the adjoint of $\mathcal C^{\otimes N}$ is unital and positive. This proves validity for each $N$. By (16.4) the error tends to $R_{\rm cl}(\pi)-G_\pi$ and is strictly below the optimal pooled error for all sufficiently large $N$. Replacing $F_\pi$ by $1_{(0,\infty)}(L_\pi)$ in (16.6) attains the exact limit $R_{\rm q}(\pi)$. [Guţă and Kahn, arXiv:quant-ph/0512075v3, §§4.1 and 5](https://arxiv.org/html/quant-ph/0512075v3#S5)

If a decoder from the pooled experiment has maximum per-hypothesis trace-distance error $e$, pulling back an optimal unpooled decision through it gives $R_N^V(\pi)\le R_N^Y(\pi)+e$. Write $\mathsf E^N=(V_a^{\otimes N})_a$ and $\mathsf F^N=(Y_a^{\otimes N})_a$ as in §15.6. With the deficiency convention of §15.4 this gives

$$
\liminf_{N\to\infty}\delta(\mathsf E^N,\mathsf F^N)
\ge R_{\rm cl}(\pi)-R_{\rm q}(\pi)>0
\qquad(0<\pi<1).
\tag{16.7}
$$

This holds for the binary pair and for the experiment enlarged by the central reference.

### 16.4 Simulation of classical-feedback single-copy measurements

A policy $\mathcal P$ measures each copy once with a POVM on a standard Borel outcome space, chosen measurably from prior classical records and hypothesis-independent randomization. The policy retains classical records only. Let $\mathsf H_{N,a}^{\mathcal P}$ be the law of its transcript. Randomization can be included in the transcript and then dropped by marginalization. By the exact channels of §16.1, the policies on the original flagged recovered copies and on the $W$ copies give the same class of transcript laws. In particular a flagged POVM pulls back to a qubit POVM via $\mathcal J^\dagger$ at each history.

**Theorem 16.2 (Uniform simulation).** Consider

$$
W_{N,a}=\frac{I+\kappa_N Z+as_N X}{2},
\qquad V_{N,a}=\frac{I+as_NX}{2},
\qquad |a|\le1.
$$

Assume $0<\kappa_N<1$, $0<s_N\le\sqrt{1-\kappa_N^2}$, $\sqrt N\,s_N\to\xi\in(0,\infty)$, and $N(1-\kappa_N^2)\to\infty$. Let $\mathsf B_{N,a}$ be the law of measuring $X$ on each pooled copy $V_{N,a}$. Then

$$
\sup_{\mathcal P}\inf_{\mathcal K}\sup_{|a|\le1}
\big\|\mathcal K\mathsf B_{N,a}-\mathsf H_{N,a}^{\mathcal P}\big\|_{\rm TV}
\longrightarrow0.
\tag{16.8}
$$

Here $\|\cdot\|_{\rm TV}$ is half the variation norm on probability differences and $\mathcal K$ is a Markov kernel independent of $a$. It may depend on $N$ and the policy. The assumptions include fixed $0<\kappa<1$ with (16.2) and cover varying polarization in the stated range. For a physical realization at varying polarization one can use $S_{N,j}=(I+j\kappa_N Z)/4$ and the source blocks $(I+ab_NX)/4$ of §15.4, with $b_N=s_N/\sqrt{1-\kappa_N^2}<1$ for all sufficiently large $N$. The source and reference are then faithful.

Proof. Use the label $0$ as reference. At any history, the outcome law of the next qubit POVM has density $1+as_N y$ with respect to its reference law. To see this, dominate the operator measure by its scalar trace measure. Its positive matrix density $F$ gives

$$
p_0=\operatorname{Tr}(FW_{N,0}),\qquad y=\frac{\operatorname{Tr}(FX)}{2p_0}.
$$

On the support of the trace measure, $p_0>0$. Measurable score versions on the joint reference law of the history and next outcome follow by taking the Radon–Nikodym derivative of the joint signed measure with conditional kernel $\operatorname{Tr}(E(\cdot)X/2)$. The conditional density formula holds outside a reference-null set by uniqueness on a countable determining class for the outcome space. The common linear form in $a$ gives the same versions for all labels, with other laws absolutely continuous relative to the reference. A draw of the policy's independent randomization alone has score zero.

The score has reference conditional mean zero and satisfies

$$
|y|\le (1-\kappa_N^2)^{-1/2},
\qquad
v=\mathbb E_0[y^2\mid\text{past}]\le1.
\tag{16.9}
$$

The first bound is the operator norm of $W_{N,0}^{-1/2}(X/2)W_{N,0}^{-1/2}$. For the second, $(XW_{N,0}+W_{N,0}X)/2=X/2$. Hilbert–Schmidt Cauchy–Schwarz with $F^{1/2}W_{N,0}^{1/2}$ and $F^{1/2}XW_{N,0}^{1/2}$ bounds $(\operatorname{Tr}(FX)/2)^2$ by $p_0\operatorname{Tr}(FXW_{N,0}X)$. Integrating gives (16.9) because the POVM integrates to $I$.

Extend the reference transcript by a fair sign $U_i$ at each copy, independent of the outcome at that step and the past. Define the new conditional likelihood as $1+as_N G_i$, with $G_i=y_i+\sqrt{1-v_i}\,U_i$. The controller uses its original record to choose measurements. Conditional on the augmented past, $G_i$ has reference mean zero and second moment one, with $|G_i|\le C_N=1+(1-\kappa_N^2)^{-1/2}$. If the POVM choice is randomized at a step, it can first be drawn using its original conditional kernel and included in the conditioning for (16.9). Mean zero and second moment one then also hold conditional on the augmented past before that draw. The assumptions imply $C_N/\sqrt N\to0$ and $s_NC_N\to0$, so these likelihoods define probability kernels for large $N$. Summing over the auxiliary signs recovers the policy's original law at every $a$.

Under the augmented reference, $Z_N=N^{-1/2}\sum_i G_i$ converges in law to a standard normal and $J_N=N^{-1}\sum_iG_i^2\to1$ in $L^2$. For the first assertion the conditional characteristic function at $t/\sqrt N$ equals $1-t^2/(2N)$ with remainder bounded by $|t|^3 C_N/(6N^{3/2})$, using $\mathbb E_0[|G_i|^3\mid\text{past}]\le C_N$. Iteration gives a total error $O(C_N/\sqrt N)$ for fixed $t$. For the second assertion the $G_i^2-1$ are orthogonal martingale differences with conditional second moments at most $C_N^2$, so $\mathbb E_0[(J_N-1)^2]\le C_N^2/N$.

The likelihood of the augmented transcript satisfies

$$
L_{N,a}=\prod_{i=1}^N(1+as_N G_i),\qquad
\log L_{N,a}=a\sqrt N\,s_N Z_N-\frac{a^2Ns_N^2}{2}J_N+\mathcal R_{N,a},
\qquad
\mathbb E_0\sup_{|a|\le1}|\mathcal R_{N,a}|=O(Ns_N^3 C_N)=o(1).
$$

The remainder bound follows by summing the cubic Taylor bound and using the conditional third absolute moment estimate. Iterating conditional second moments gives $\mathbb E_0L_{N,a}^2=(1+a^2s_N^2)^N$. Therefore on any fixed finite parameter grid the likelihood vector converges in distribution under the reference to $(\exp(a\xi Z-a^2\xi^2/2))_a$ for $Z\sim\mathcal N(0,1)$, and its coordinates are uniformly integrable. These are the likelihoods of $\Gamma_a=\mathcal N(a\xi,1)$ relative to $\Gamma_0$.

For such a grid, couple the reference likelihood vectors with expected $\ell^1$ distance tending to zero by the Skorokhod representation theorem and uniform integrability. Lift this coupling to the transcripts and the Gaussian observation via their reference regular conditional laws given their likelihood vectors. The conditional kernels of the lifted coupling preserve the two reference marginals. At label $a$ the two tilts of the coupling by the respective likelihoods have total variation distance $\frac12\mathbb E|L_{N,a}-\exp(a\xi Z-a^2\xi^2/2)|$. Taking the appropriate marginal bounds the error of each simulator by the same quantity. Both kernels are constructed from the reference laws and work for every label on the grid.

To extend to the interval, at each augmented step the relative entropy from label $a$ to label $a'$ is bounded by its chi-squared divergence and hence by $(a-a')^2s_N^2/(1-s_N C_N)$. This follows by integrating the squared likelihood difference $(a-a')^2s_N^2G_i^2$ divided by $1+a's_NG_i$ under the conditional reference kernel. The relative-entropy chain rule and Pinsker give a total variation bound $|a-a'|\sqrt{Ns_N^2/[2(1-s_NC_N)]}$ for the augmented laws. For $\Gamma_a,\Gamma_{a'}$ the corresponding bound is $|a-a'|\xi/2$. Applying contractivity of total variation under each kernel therefore controls the error between grid points by a constant times the mesh. The convergence on each fixed grid is uniform over policies. Otherwise a sequence of violating policies would contradict the characteristic function, remainder and moment bounds and the resulting coupling along that sequence. Choosing the mesh small and then taking $N$ large proves uniform simulation between the augmented laws and $\Gamma_a$ in both directions.

For $\mathsf B_{N,a}$ the same argument uses the independent $X$ outcomes as $G_i$, with $C_N=1$ and likelihood factors $1+as_NG_i$. Thus $\mathsf B_{N,a}$ and $\Gamma_a$ also simulate one another with uniformly vanishing error. Compose the pooled-to-Gaussian kernel, the Gaussian-to-augmented-transcript kernel and deletion of the auxiliary signs. This proves (16.8). It also transfers all bounded-loss decisions on each policy's transcript, with the maximum change in conditional risk bounded by the simulation error for loss in $[0,1]$.

For the fixed-$\kappa$ physical binary family of §16.1, let $R_N^{\rm ad}(\pi)$ be the infimum over these policies and final decisions. Measuring $X$ separately on $W_{N,a}$ gives exactly $\mathsf B_{N,a}$, while (16.8) gives $R_N^{\rm ad}(\pi)\ge R_N^V(\pi)-o(1)$ uniformly in $\pi$. Hence $R_N^{\rm ad}(\pi)\to R_{\rm cl}(\pi)$ uniformly, and the collective limit is strictly smaller at each interior prior.

### 16.5 Rare outcomes at a vanishing reference eigenvalue

**Proposition 16.3 (Poisson and Gaussian risk comparisons).** For $N>4$ take

$$
\kappa_N=\sqrt{1-4/N},\qquad b=\tfrac12,\qquad
s_N=b\sqrt{1-\kappa_N^2}=N^{-1/2}.
$$

Use reference blocks $S_{N,j}=(I+j\kappa_N Z)/4$ and actual source blocks $\rho_{N,a,j}=(I+abX)/4$ for $|a|\le1$. Both are faithful at every finite $N$. In each flag the smaller reference eigenvalue is $(1-\kappa_N)/4\to0$. The Petz and pooled states and the exact flag transformations have the form (16.1) with $\kappa_N,s_N$. The source blocks have uniform $Z$ diagonals and are $P_a/2$. As in §15.4 this gives

$$
\Delta_N=-\tfrac12\log(1-\kappa_N^2)=\tfrac12\log(N/4).
$$

The entropy loss grows along this sequence. The measurement scale is $\sqrt N\,s_N=1$ and $N(1-\kappa_N^2)=4$.

On each qubit after $\mathcal C$ measure the projection onto the unit vector

$$
f_N=N^{-1/2}|0\rangle+\sqrt{1-1/N}\,|1\rangle,\qquad Z|0\rangle=|0\rangle.
$$

Its success probability under label $a$ is

$$
p_{N,a}=\frac{1+\kappa_N}{2N}
       +\frac{1-\kappa_N}{2}\left(1-\frac1N\right)
       +a s_N\frac{\sqrt{1-1/N}}{\sqrt N},
\qquad Np_{N,a}\longrightarrow2+a.
$$

The count is sufficient for this product measurement. Its binomial law converges in total variation to $\operatorname{Pois}(2+a)$, since the binomial formula gives pointwise convergence and the bounded means control the tails. At the endpoints the limiting risk for the count is therefore

$$
R_{\rm P}(\pi)=\sum_{k=0}^{\infty}
   \min\!\left\{\pi e^{-3}\frac{3^k}{k!},(1-\pi)e^{-1}\frac{1}{k!}\right\}.
\tag{16.10}
$$

The optimal pooled-copy error converges to $R_{\rm cl}(\pi)$ in (16.3) with $\xi=1$ by the commuting calculation, which uses $s_N$ alone.

For the first prior let $T=e^{-2}3^{50}/2$ and $\pi_1=(1+T)^{-1}$. The Poisson likelihood ratio at count 50 is $2T$. The improvement over always declaring minus contributed by this count is

$$
\pi_1 e^{-3}\frac{3^{50}}{50!}-(1-\pi_1)e^{-1}\frac{1}{50!}
=(1-\pi_1)e^{-1}/50!>e^{-202},
$$

using $T>1$ and $\log 50<4$. The Gaussian likelihood ratio for an observation $x$ is $e^{2x}$. Its improvement over always declaring minus is bounded by $\pi_1\Pr_{+}\{x\ge(\log T)/2\}$. The threshold exceeds the plus mean $1$ by more than $(50-5)/2$, since $\log 3>1$ and $\log 2<1$. The standard normal Chernoff bound makes this improvement at most $e^{-2025/8}<e^{-202}$. Hence $R_{\rm P}(\pi_1)<R_{\rm cl}(\pi_1)$, with a positive limiting risk gap for an actual single-copy measurement sequence. In particular a pooled-to-transcript simulation with vanishing total variation error at both endpoints is impossible for this measurement sequence, since it would transfer its decisions to the pooled experiment.

For the second prior let $T'=e^{-2}/2$ and $\pi_2=(1+T')^{-1}$. The Poisson likelihood ratio $e^{-2}3^k$ exceeds $T'$ at every count, so $R_{\rm P}(\pi_2)=1-\pi_2$ by always declaring plus. The Gaussian likelihood ratio is below $T'$ on a half-line of positive probability under both hypotheses, giving $R_{\rm cl}(\pi_2)<R_{\rm P}(\pi_2)$. These priors give strict comparisons in both directions for the two limiting classical experiments on the same physical sequence.

### 16.6 Exact prior window at finite copy count

For the encoded pair $V_\pm=(I\pm sX)/2$ and unpooled pair $W_\pm=(I+\kappa Z\pm sX)/2$, write $s=b\sqrt{1-\kappa^2}$ with $0<b<1$. At $N\ge2$ the unpooled binary risk is strictly smaller exactly for priors $\pi\in(0,1)$ satisfying

$
\left|\log\frac{1-\pi}{\pi}\right|<N\log\frac{1+b}{1-b}.
$

At $N=1$ the same criterion applies except at $\pi=1/2$, where both risks are $(1-s)/2$.

To prove the criterion, use the real $X$ basis of each qubit. All entries of the two matrices are positive and their off-diagonals agree. For basis strings $x,y$ with signed sums $S_x,S_y$, the ratio of product entries is $v^{(S_x+S_y)/2}$ with $v=(1+s)/(1-s)$. The diagonal test reports plus at $S_x>h$, where $h=\log((1-\pi)/\pi)/\log v$. If $-N<h<N$ and $h\ne0$, the strings with sums $N,-N$ give a nonzero cross entry of the signed Helstrom operator. If $h=0$ and $N\ge2$, use sums $N,-N+2$ and assign ties to minus. The two-dimensional projection replacement used for the oscillator strictly improves each such test.

Outside the open diagonal window a constant decision attains the pooled risk. The unpooled test strictly improves it exactly when the signed operator is indefinite. The determinant of $W_+-\lambda W_-$ vanishes at $(1-\kappa^2)(1-\lambda)^2=s^2(1+\lambda)^2$, giving extreme generalized eigenvalues $(1+b)/(1-b)$ and its reciprocal. Tensor products raise these extrema to their $N$-th powers, which determines the stated window including equality at the boundaries. For $N=1,\pi=1/2$, the unweighted difference is $sX$, and its sign is diagonal in the pooled test basis.

## 追加锚（本行以下为增补区）

## 17. The critical Poisson and coherent limit for ordinary Petz flag pooling

Use the physical source of §16.5 with flag index $j=pm1$ and a common label $ain[-1,1]$ on all $N$ copies. Take reference blocks $S_{N,j}=(I+jkappa_N Z)/4$ and source blocks $\rho_{N,a,j}=(I+ab_NX)/4$, where $0<\kappa_N<1$ and $0<b_N\le1$. The retained reference is $Q=I/2$ and the retained source is $P_{N,a}=(I+ab_NX)/2$. With $s_N=b_N\sqrt{1-\kappa_N^2}$, (16.1) gives the recovered flag blocks $Y_{N,a,j}=(I+j\kappa_N Z+as_NX)/4$. Before discarding the flag, the controlled conjugation of §16.1 makes the joint state a product of a uniform flag and

$$
W_{N,a}=\frac{I+\kappa_N Z+as_NX}{2}.
$$

Thus the channels $\mathcal C$ and $\mathcal J$ of §16.1 identify the recovered flagged experiment with the $W$ experiment exactly. The original flag trace gives $V_{N,a}=(I+as_NX)/2$. As in §16.5, the source blocks are $P_{N,a}/2$ and have uniform $Z$ diagonals. Evaluating the reference logarithm on these diagonals gives the entropy loss $\Delta_N=-\tfrac12\log(1-\kappa_N^2)$ at every $a$. The reference is faithful for each $N$, so this calculation also applies when $|ab_N|=1$, with $0\log 0=0$ in the source entropy.

Assume

$$
N(1-\kappa_N^2)\longrightarrow\nu\in(0,\infty),
\qquad
\sqrt N\,s_N\longrightarrow\xi>0.
\tag{17.1}
$$

The source constraint implies $\xi^2\le\nu$. Put $\lambda_a=(\nu-a^2\xi^2)/4$ and $\alpha_a=a\xi/2$. Write $\operatorname{Pois}(\lambda)$ also for the corresponding diagonal state on a count register. The convention $\operatorname{Pois}(0)=\delta_0$ includes the boundary $\xi^2=\nu$ at both endpoints.

### 17.1 Spin labels at a vanishing eigenvalue

**Lemma 17.1 (Spin deficit and highest weight).** Set $r_{N,a}=\sqrt{\kappa_N^2+a^2s_N^2}$, $\theta_{N,a}=\arctan(as_N/\kappa_N)$ and $p_{N,a}=(1-r_{N,a})/(1+r_{N,a})$. In the total-spin decomposition of $W_{N,a}^{\otimes N}$, the spin deficit $L=N/2-J$ has law $w_{N,a}$ supported on $0,\ldots,\lfloor N/2\rfloor$. Under (17.1),

$$
\sup_{|a|\le1}
\big\|w_{N,a}-\operatorname{Pois}(\lambda_a)\big\|_{\rm TV}\longrightarrow0.
\tag{17.2}
$$

Replacing the spin state in each block by the highest-weight projector rotated through $\theta_{N,a}$ about the $Y_{\rm P}$ axis changes the full state by at most $p_{N,a}=O(N^{-1})$ in $d_{\rm tr}$. The multiplicity state in each block is maximally mixed.

Proof. The one-qubit state is the conjugate of $(I+r_{N,a}Z)/2$ by $\exp(-i\theta_{N,a}Y_{\rm P}/2)$. For the diagonal product, write $r=r_{N,a}$, $q=(1-r)/2$ and $p=q/(1-q)$. On the spin-$J$ summand $\mathcal H_J\otimes\mathcal M_{N,J}$, the product is diagonal in the magnetic index $m=-J,\ldots,J$ and scalar on the multiplicity space. At $m=J-k$ its eigenvalue is $(1-q)^{N-L}q^L p^k$. This follows because the eigenvalue of $\tfrac12\sum_i Z_i$ is $m$, with $N/2-m=L+k$. The block probability is $\dim\mathcal M_{N,J}$ times the sum of these eigenvalues over $k=0,\ldots,2J$. Conditional on a block of positive probability, the spin weights are $p^k/\sum_{h=0}^{2J}p^h$. These are the block decomposition and probabilities of Eqs. (4.6)–(4.7) of Guţă and Kahn with $\mu=1-q$. At $q=0$ the diagonal product lies wholly in the $J=N/2$ highest-weight line. A common rotation preserves the block probabilities and acts as the spin-$J$ rotation on each spin factor. [Guţă and Kahn, *Local asymptotic normality for qubit states*, Phys. Rev. A **73**, 052108 (2006), arXiv:quant-ph/0512075v3, Eq. (4.6)](https://arxiv.org/html/quant-ph/0512075v3#S4.E6) · [Eq. (4.7)](https://arxiv.org/html/quant-ph/0512075v3#S4.E7)

The conditional highest-weight probability is at least $1-p$. Replacing the diagonal spin state by that projector costs at most $p$ in half trace norm. The same bound holds after rotation and averaging over blocks. Uniformly over $a$, $p_{N,a}\le (1-\kappa_N)/(1+\kappa_N)=O(N^{-1})$.

On the diagonal product, the joint measurement of $J$ and $m$ couples $L$ to $N/2-m\sim\operatorname{Bin}(N,q)$, with disagreement probability at most $p$. Moreover,

$$
Nq=\frac{N(1-\kappa_N^2)-a^2Ns_N^2}{2(1+r_{N,a})}
\longrightarrow\lambda_a
$$

uniformly in $a$, since $\kappa_N\le r_{N,a}\le1$. The binomial probability at each fixed count converges uniformly to the corresponding Poisson probability. Indeed, the finite falling-factorial term in the binomial formula tends to its Poisson counterpart after scaling by $N$, and $(1-q)^N-\exp(-Nq)$ tends to zero uniformly as $q=O(N^{-1})$. Both tails beyond a fixed count cutoff are uniformly bounded by their bounded means divided by the cutoff. This gives uniform total variation convergence, including at mean zero, and proves (17.2).

### 17.2 Uniform channels to and from the limit

**Theorem 17.2 (Two-way critical experiment).** There are channels $T_N$ and $S_N$ independent of $a$ such that, for the coherent state $|\alpha\rangle=D(\alpha)|0\rangle$ in the oscillator convention of §16.2,

$$
\begin{gathered}
\Omega_a=\operatorname{Pois}(\lambda_a)\otimes
                   |\alpha_a\rangle\langle\alpha_a|,\
e_N=\sup_{|a|\le1}d_{\rm tr}\big(T_N(Y_{N,a}^{\otimes N}),\Omega_a\big)
\longrightarrow0,\
\sup_{|a|\le1}d_{\rm tr}\big(S_N(\Omega_a),Y_{N,a}^{\otimes N}\big)
\le e_N .
\end{gathered}
\tag{17.3}
$$

The count and oscillator are independent conditional on $a$. The pooled experiment $a\mapsto V_{N,a}^{\otimes N}$ converges in both randomization directions to $a\mapsto\mathcal N(a\xi,1)$, with errors uniform over the same interval.

Proof. Use the isometry $I_J:|J,J-k\rangle\mapsto|k\rangle$, as in §16.3 and Guţă and Kahn's Eq. (5.1). The spin-$J$ rotation of the highest-weight vector is the symmetric tensor of $2J$ rotated up states. Its image under $I_J$ has coefficient at $0\le k\le2J$ equal to

$$
\sqrt{\binom{2J}{k}}\,
\cos(\theta_{N,a}/2)^{2J-k}\sin(\theta_{N,a}/2)^k.
\tag{17.4}
$$

This is their Eq. (4.12) with $m=J-k$ and real signed amplitude $\zeta=\sin(\theta_{N,a}/2)$. The sign gives the negative real displacement when $a<0$. [Guţă and Kahn, arXiv:quant-ph/0512075v3, Eq. (4.12)](https://arxiv.org/html/quant-ph/0512075v3#S4.E12) · [Eq. (5.1)](https://arxiv.org/html/quant-ph/0512075v3#S5.E1)

For bounded $L$ and fixed $k$, (17.4) converges uniformly in $a$ to $e^{-\alpha_a^2/2}\alpha_a^k/\sqrt{k!}$. In fact $2J=N-2L$ and $\sqrt N\sin(\theta_{N,a}/2)\to\alpha_a$ uniformly by (17.1). The factor $\sqrt{\binom{2J}{k}/N^k}$ tends uniformly to $1/\sqrt{k!}$, and the cosine factor tends uniformly to $e^{-\alpha_a^2/2}$ by expanding its logarithm. The squared coefficients of the spin vector have binomial mean $2J\sin^2(\theta_{N,a}/2)$, which is uniformly bounded. The coherent squared coefficients have Poisson mean $\alpha_a^2$, also bounded. Markov's inequality on the squared-coefficient tails and convergence on each finite set of indices give uniform vector-norm convergence for bounded $L$. Half trace distance between the resulting projectors is at most the vector-norm difference.

The forward channel first applies $\mathcal C^{\otimes N}$. It measures the total-spin summand, discards the multiplicity factor, applies $I_J$ and records $L=N/2-J$. Lemma 17.1 bounds the error of replacing the conditional spin state by its rotated highest weight. For any fixed cutoff in $L$, the preceding vector estimate then bounds the distance of the low-count blocks from the common coherent state with amplitude $\alpha_a$. The remaining block weights are uniformly small as the cutoff grows, by (17.2) and the uniformly bounded Poisson means. Replacing the count law $w_{N,a}$ with $\operatorname{Pois}(\lambda_a)$ costs at most the distance in (17.2). These estimates give the forward convergence in (17.3).

For the reverse channel, read $L$ and, when $0\le L\le\lfloor N/2\rfloor$, set $J=N/2-L$ and $P_J=I_J I_J^\dagger$. For oscillator input $B$ use the trace-preserving decoder

$$
B\longmapsto I_J^\dagger P_J B P_J I_J+
                    \operatorname{Tr}[(I-P_J)B]\,\omega_J ,
\tag{17.5}
$$

where $\omega_J$ is a fixed spin density. Append the maximally mixed multiplicity state and undo the spin transform. For other counts prepare a fixed $N$-qubit density. Finally apply $\mathcal J^{\otimes N}$ to restore the flags. On the actual recovered experiment the composition $S_N T_N$ is exact, since the spin blocks are diagonal in their label, their multiplicity states are already maximally mixed and their oscillator images lie in $P_J$. Contractivity applied to the forward error gives the reverse bound.

For the pooled family, measuring each copy in the $X$ basis and preparing the recorded eigenstates are exact channels in the two directions. Under $a=0$ the $X$ outcomes are independent fair signs, with likelihood factors $1+as_N X_i$. The reference-likelihood argument for $\mathsf B_{N,a}$ in §16.4 therefore gives the two uniform Gaussian simulations. For that argument the score bound is $1$ and the estimates require only $\sqrt N\,s_N\to\xi$.

### 17.3 Endpoint risk and the product count

**Proposition 17.3 (Endpoint risk and matching count).** With prior $\pi$ on $a=+1$ and $1-\pi$ on $a=-1$, the optimal collective error for $Y_{N,a}^{\otimes N}$ converges uniformly on $[0,1]$ to

$$
R_{\rm end}(\pi)=\frac{1-\sqrt{1-4\pi(1-\pi)e^{-\xi^2}}}{2}.
\tag{17.6}
$$

At $\pi=1/2$ this also gives the limiting minimax error. For any fixed real $z$, displacing the oscillator by $z$, measuring number and adding the radial count in (17.3) gives the law

$$
\operatorname{Pois}\big(\nu/4+z^2+a\xi z\big).
\tag{17.7}
$$

This same count experiment is the uniform total variation limit of a product measurement on the actual recovered copies.

Proof. The endpoint count laws coincide. The coherent states have amplitudes $\pm\xi/2$ and squared overlap $e^{-\xi^2}$. For unit vectors $u,v$ and nonnegative weights $U,B$, the signed difference $U|u\rangle\langle u|-B|v\rangle\langle v|$ has trace $U-B$ and determinant $-UB(1-|\langle u,v\rangle|^2)$ on their span when the span is two-dimensional. Its trace norm is $\sqrt{(U+B)^2-4UB|\langle u,v\rangle|^2}$, also valid for a one-dimensional span or a zero weight. The Helstrom formula gives (17.6). The count factor leaves this norm unchanged. A channel with maximum per-label trace-distance error $e$ changes the conditional error of any test by at most $e$. Applying both channels in (17.3) bounds the optimal Bayes risk difference by $e_N$ at every prior.

A finite-copy attaining sequence measures the spin label after $\mathcal C^{\otimes N}$ and uses the Helstrom effect for the two rotated highest-weight vectors in that block. The common endpoint block probabilities leave the prior unchanged. The replacement bound in Lemma 17.1 shows that the resulting risk differs from the finite-copy optimum by at most $2\sup_a p_{N,a}$. Conjugating by $Z^{\otimes N}$ on the reduced qubits interchanges the endpoints, as does oscillator parity in the limit. Symmetrizing the equal-prior test with its conjugate and interchanging its decisions equalizes the two conditional errors, giving the minimax assertion. The formula holds at $\xi^2=\nu$, where the endpoint radial count is zero almost surely. In particular the proof allows finite-copy pure $W_{N,\pm1}$ when $b_N=1$. The centre $a=0$ has vacuum oscillator state and radial mean $\nu/4$.

For the count, the displaced coherent state has mean number $(z+\alpha_a)^2$ and a Poisson number distribution. The independent counts add to a Poisson variable of mean $\lambda_a+(z+\alpha_a)^2=\nu/4+z^2+a\xi z$. On each actual recovered copy apply $\mathcal C$ and project onto $f_{N,z}=(z/\sqrt N)|0\rangle+\sqrt{1-z^2/N}\,|1\rangle$ for $N\ge z^2$, in the qubit $Z$ basis with $Z|0\rangle=|0\rangle$. The success probability satisfies

$$
N\langle f_{N,z},W_{N,a}f_{N,z}\rangle
=\frac{1+\kappa_N}{2}z^2+
 \frac{N(1-\kappa_N)}2\left(1-\frac{z^2}{N}\right)+
 a\sqrt N\,s_N z\sqrt{1-\frac{z^2}{N}}.
\tag{17.8}
$$

It converges uniformly to the mean in (17.7), since $N(1-\kappa_N)/2\to\nu/4$. The binomial count converges uniformly in total variation by the point-probability and tail argument in Lemma 17.1. At $(\nu,\xi,z)=(4,1,1)$ the endpoint laws are $\operatorname{Pois}(3)$ and $\operatorname{Pois}(1)$, recovering the readout in §16.5.

### 17.4 The centre against a composite endpoint alternative

**Proposition 17.4 (Parity and the value of the radial record).** Give the centre prior $\pi\in(0,1)$ and the endpoint pair total prior $1-\pi$. In (17.3) the optimal error for the equally weighted endpoint mixture equals the minimum of $\pi$ times the central error plus $1-\pi$ times the worse endpoint error. Set

$$
\alpha=\xi/2,\qquad c=e^{-2\alpha^2},\qquad g_\pm=(1\pm c)/2,
\qquad h=\frac{1}{\cosh(\alpha^2)}.
$$

Write $p_\lambda(k)$ for the Poisson probability at $k$, $U_k=\pi p_{\lambda_0}(k)$ and $B_k=(1-\pi)p_{\lambda_1}(k)$. The common optimal risk is

$$
\frac12\left(1-\sum_{k\ge0}
 \left[B_k g_-+\sqrt{(U_k+B_k g_+)^2-4U_k B_k g_+h}\right]\right).
\tag{17.9}
$$

For every interior prior this risk is strictly smaller than the optimum using the oscillator alone. The same value is the limit of the optimal collective risk on the three physical labels for either criterion.

Proof. Oscillator parity fixes the vacuum and exchanges the two endpoints, whose radial laws agree. Averaging any effect with its parity conjugate preserves the central error and the average endpoint error and makes the two endpoint errors equal. The average is a lower bound on the worse endpoint error for every effect, so the two optima coincide.

The endpoint oscillator mixture has weights $g_+$ and $g_-$ on the normalized even and odd combinations of $|\alpha\rangle$ and $|-\alpha\rangle$. The vacuum is orthogonal to the odd line, and its squared overlap with the even line is $2e^{-\alpha^2}/(1+c)=h$. At radial count $k$ the signed Helstrom operator has odd contribution of trace norm $B_k g_-$ and an even difference of two weighted rank-one projectors. The norm formula in the proof of Proposition 17.3 gives the radical in (17.9). Reading the count and applying the corresponding Helstrom effect attains (17.9). Pulling this effect back through $T_N$ attains the limit on the physical family. Applying $S_N$ to transfer finite-copy decisions in the other direction gives the matching lower bound for both criteria, since averages and maxima of conditional errors change by at most the maximum per-label error.

When the count is discarded, the sum of radicals is replaced by the radical at $(U,B)=(\pi,1-\pi)$. The odd contributions still sum to $(1-\pi)g_-$. Each radical is the Euclidean norm of

$$
\big(\sqrt h\,(U_k-B_k g_+),\ \sqrt{1-h}\,(U_k+B_k g_+)\big).
$$

Since $0<h<1$ and $g_+>0$, this is an injective linear image of $(U_k,B_k)$. For $\lambda_1>0$ the pairs at $k=0,1$ have different ratios $U_k/B_k$ because $\lambda_0>\lambda_1$. For $\lambda_1=0$ the pair at $k=0$ has both entries positive and the pair at $k=1$ has only its first entry positive. In either case the two images are noncollinear, so applying the strict triangle inequality to those terms and the triangle inequality to the rest makes the sum strictly greater than the norm of its sum. This increases the signed trace norm and lowers the error in (17.9).

### 17.5 Sequential readout with bounded quantum memory

**Theorem 17.5 (Sequential approximation).** Fix $M>0$ with $N(1-\kappa_N)/2\le M$ for all sufficiently large $N$. For an integer $K\ge0$ with $K+1\ge M$, there is a sequential channel on the flagged copies that uses a quantum memory of dimension at most $K+1$ between copies and stores a classical label in $\{0,\ldots,K\}$ or a failure value. Its output $\widetilde T_{N,K}(Y_{N,a}^{\otimes N})$ satisfies, for all sufficiently large $N$,

$$
\sup_{|a|\le1}d_{\rm tr}\big(
  \widetilde T_{N,K}(Y_{N,a}^{\otimes N}),\Omega_a\big)
\le 2\left(\frac{e M}{K+1}\right)^{(K+1)/2}+e_N.
\tag{17.10}
$$

Thus any fixed positive error tolerance is achievable for all sufficiently large $N$ with a quantum register independent of $N$.

Proof. Apply $\mathcal C$ to each incoming flag and qubit. On the reduced system set $D_t=\sum_{i=1}^t (I-Z_i)/2$ for the prefix down count. The law of $D_N$ on $W_{N,a}^{\otimes N}$ is binomial with mean $N(1-\kappa_N)/2$ for all $a$, since the $Z$ diagonal is independent of $a$. Let $\Pi_{N,K}=1_{\{D_N\le K\}}$. The tail $\eta=\operatorname{Tr}[(I-\Pi_{N,K})W_{N,a}^{\otimes N}]$ is at most $(e M/(K+1))^{K+1}$. Indeed, for $m=K+1$ the binomial factorial-moment bound is $\Pr(D_N\ge m)\le\mathbb E\binom{D_N}{m}\le M^m/m!\le(eM/m)^m$.

Construct the spin transform by successively coupling the current spin $J$ to a spin one-half using the Clebsch–Gordan isometry. Start at $t=0$ in spin zero. After $t$ inputs, record $L_t=t/2-J$ and store $k=J-m$ coherently, where $m$ is the current magnetic index. For a basis component of the incoming qubit with down index $d\in\{0,1\}$, the next magnetic index is $m'=m+1/2-d$. For the summand $J'=J+1/2$, the new pair is $(L_t,k+d)$. For an allowed summand $J'=J-1/2$, it is $(L_t+1,k+d-1)$. The two summands therefore preserve the identity $D_t=L_t+k$ on the spin basis of the prefix and update the count by $d$. Here $d$ denotes a basis index in the isometry, and the operation retains the superposition of magnetic indices within each summand.

The successive summand choices label an orthonormal path basis of the multiplicity space. Later couplings use the current spin and act on its spin factor, so measuring the successive summand labels and forgetting the earlier labels has the same final action as tracing out that path basis in $T_N$. The final count is $L_N$ and the final spin factor is mapped to number by $I_J$, using this choice of spin decomposition in $T_N$.

At each step retain the summands with $0\le L_t\le K$ and project their spin factors onto the span of $0\le k\le\min(K,2J)$. Route the complementary outcomes to a fixed failure output and discard further inputs on that branch. The orthogonal summand and overflow projections complete a trace-preserving instrument. On the subspace $D_N\le K$, every prefix has down count at most $K$ since all of the single-site down projections commute. The prefix coupling intertwines the prefix down count with $L_t+k$. Both terms are nonnegative, so overflow has zero probability on that subspace throughout the instrument. The truncated and full channels thus agree there. Between copies the instrument holds the current classical label and a coherent register of dimension at most $K+1$. The time $t$ is a predetermined index and the final isometry uses at most the first $K+1$ number states.

Projecting a purification of the input with $\Pi_{N,K}$ and normalizing gives squared overlap $1-\eta$ with the original purification. Taking the partial trace gives distance at most $\sqrt\eta$ from the normalized projected input. Contractivity for both channels and agreement on the projected input give distance at most $2\sqrt\eta$ between their outputs. The same bound is automatic if $\eta=1$. Combining this estimate with (17.3) proves (17.10). For fixed $\nu$ one may choose $K=O(\log(1/\varepsilon)/\log\log(1/\varepsilon))$ as $\varepsilon\downarrow0$ to make the tail term at most $\varepsilon/2$, since its logarithm decreases as $-\tfrac12(K+1)\log(K+1)+O(K)$. The optimal memory requirement for critical reception is open.

Independent mathematical reviews checked the uniform limit, the composite risk and the sequential memory construction.

## 追加锚（本行以下为增补区）

## 18. Sharp quantum memory order for critical reconstruction

Continue under (17.1), with $0<\xi^2\le\nu<\infty$, and write $A=\xi/2$, $\alpha_a=aA$ and $\lambda_a=(\nu-a^2\xi^2)/4$ for $|a|\le1$. We consider simultaneous reconstruction of the actual recovered experiment $a\mapsto Y_{N,a}^{\otimes N}$ in half trace distance $d_{\rm tr}$. An encoder stores a quantum register of dimension at most $m$ together with a classical record. The decoder acts on the stored quantum register conditional on that record. Both maps are independent of $a$. The classical record may have arbitrarily many outcomes, including a measurable record with a measurable family of conditional decoder channels. Its size is unrestricted in the lower bound.

For each tolerance $\varepsilon>0$ let $m_*(\varepsilon)$ be the least positive integer $m$ for which there is a sequence of such encoder-decoder channels $\mathcal R_N$ satisfying

$$
\limsup_{N\to\infty}\sup_{|a|\le1}
d_{\rm tr}\big(\mathcal R_N(Y_{N,a}^{\otimes N}),Y_{N,a}^{\otimes N}\big)
\le\varepsilon .
\tag{18.1}
$$

An $m$ is chosen independently of $N$ for each $\varepsilon$.

**Theorem 18.1 (Quantum memory for uniform reconstruction).** In the critical experiment (17.1), the quantum dimension satisfies

$$
m_*(\varepsilon)=\Theta_{\nu,\xi}\left(
\frac{\log(1/\varepsilon)}{\log\log(1/\varepsilon)}
\right)
\qquad(\varepsilon\downarrow0).
\tag{18.2}
$$

The upper order is attained by the one-pass spin recursion of Theorem 17.5, with a bounded classical label and the decoder of Theorem 17.2. The lower order holds for arbitrary joint encoders and arbitrary classical records. In particular, it includes the boundary $\xi^2=\nu$.

### 18.1 A finite-vector quantum memory bound

**Lemma 18.2 (Reconstruction of overlapping pure states).** Let $m\ge1$, $d=m+1$, and let $\psi_0,\ldots,\psi_m$ be unit vectors spanning a $d$-dimensional space $\mathcal H$. Let $G=(\langle\psi_i,\psi_j\rangle)_{i,j=0}^m$, $g=\lambda_{\min}(G)>0$ and $\mu=\min_{i,j}|\langle\psi_i,\psi_j\rangle|>0$. For a channel $\mathcal R$ on $\mathcal H$ that factors through a quantum register of dimension at most $m$ and an arbitrary classical record, define

$$
f=\max_{0\le i\le m}\big(1-\langle\psi_i,
  \mathcal R(|\psi_i\rangle\langle\psi_i|)\psi_i\rangle\big).
$$

Then

$$
f\ge \left(\frac{g}{2[d+6(d-1)/\mu]}\right)^2 .
\tag{18.3}
$$

Proof. First suppose the record is finite. The encoder is an instrument with completely positive maps $\mathcal E_\ell$ into $M_m$ whose sum is trace preserving, and the conditional decoders $\mathcal D_\ell$ are channels from $M_m$ into $M_d$. Padding a smaller memory register is allowed. The channel $\mathcal R=\sum_\ell\mathcal D_\ell\mathcal E_\ell$ has a Kraus representation with matrices $B_x$ on $\mathcal H$ of rank at most $m$, since each composite Kraus matrix is the product of a matrix from $\mathcal H$ to $\mathbb C^m$ and a matrix back to $\mathcal H$. Trace preservation gives $\sum_x B_x^\dagger B_x=I_{\mathcal H}$.

For every $i$ write $B_x\psi_i=c_{x,i}\psi_i+r_{x,i}$ with $\langle\psi_i,r_{x,i}\rangle=0$. In the Kraus space with orthonormal basis $|x\rangle$ set $c_i=\sum_x c_{x,i}|x\rangle$ and $R_i=\sum_x r_{x,i}\otimes|x\rangle$. The Stinespring isometry sends $\psi_i$ to $\psi_i\otimes c_i+R_i$. Consequently

$$
1-f\le\|c_i\|^2
=\langle\psi_i,\mathcal R(|\psi_i\rangle\langle\psi_i|)\psi_i\rangle
\le1,\qquad
\|R_i\|^2=1-\|c_i\|^2\le f.
$$

Its preservation of the inner product of $\psi_i$ and $\psi_0$ gives

$$
\begin{aligned}
\langle\psi_i,\psi_0\rangle(1-\langle c_i,c_0\rangle)
={}&\langle\psi_i\otimes c_i,R_0\rangle
+\langle R_i,\psi_0\otimes c_0\rangle+\langle R_i,R_0\rangle .
\end{aligned}
$$

Each of the first two terms has absolute value at most $\sqrt f$ and the last at most $f$. Using $\|c_i\|,\|c_0\|\le1$ therefore yields

$$
|1-\langle c_i,c_0\rangle|\le\frac{2\sqrt f+f}{\mu},
\qquad
\|c_i-c_0\|^2\le\frac{4\sqrt f+2f}{\mu}.
\tag{18.4}
$$

The frame operator $\sum_i|\psi_i\rangle\langle\psi_i|$ has the same eigenvalues as $G$ because the $d$ vectors form a basis, so it is at least $gI_{\mathcal H}$. Since $\operatorname{rank}B_x\le m<d$, for each $x$ there is a unit vector $h_x\in\ker B_x$. Thus $\|B_x-c_{x,0}I_{\mathcal H}\|_{\rm HS}^2\ge\|(B_x-c_{x,0}I_{\mathcal H})h_x\|^2=|c_{x,0}|^2$, where $\|\cdot\|_{\rm HS}$ is the Hilbert–Schmidt norm. Applying the frame bound to each of these matrices and summing gives

$$
\begin{aligned}
g(1-f)
&\le g\sum_x |c_{x,0}|^2
\le g\sum_x\|B_x-c_{x,0}I_{\mathcal H}\|_{\rm HS}^2\\
&\le\sum_{i,x}\|(B_x-c_{x,0}I_{\mathcal H})\psi_i\|^2\\
&=\sum_i\big(\|c_i-c_0\|^2+\|R_i\|^2\big)
\le df+(d-1)\frac{4\sqrt f+2f}{\mu}.
\end{aligned}
\tag{18.5}
$$

The equality uses $r_{x,i}\perp\psi_i$, and the $i=0$ coefficient difference vanishes. If $f\le1/2$, then $1-f\ge1/2$ and $f\le\sqrt f$, giving $g/2\le[d+6(d-1)/\mu]\sqrt f$. This proves (18.3) in that case. If $f>1/2$, (18.3) holds since $g\le1$ by $\operatorname{Tr}G=d$ and $d\ge2$.

For a general classical record, let $\mathcal E$ be the instrument on its outcome space and $\ell\mapsto\mathcal D_\ell$ the measurable family of channels from $M_m$ into $M_d$. This includes finite, countable and standard Borel records. The set of these channels is compact in the induced trace norm $\|\cdot\|_{1\to1}$, by finite dimensionality and the closed bounded set of channel Choi matrices. For any $\delta>0$ partition this channel space into finitely many measurable sets of diameter at most $\delta$, and choose one channel representative in each nonempty set. Pull the partition back along $\ell\mapsto\mathcal D_\ell$ and aggregate the instrument over each resulting record set. The new decoder chooses the representative channel for that set. It defines a finite-record encoder-decoder pair with the same quantum dimension. For every input density $\rho$, the encoder's positive matrix-valued output measure $\mathcal E(d\ell)(\rho)$ has total trace one. The decoder replacement changes the output by at most

$$
\int \delta\,\operatorname{Tr}\big(\mathcal E(d\ell)(\rho)\big)=\delta
$$

in trace norm. In finite matrix dimension this integral estimate follows by using the positive matrix density of the output measure with respect to its scalar trace measure. Thus the changed maximum infidelity differs from $f$ by at most $\delta$. Apply (18.3) to the finite approximation and let $\delta\downarrow0$. This proves the bound for arbitrary such records.

### 18.2 The common zero count and coherent Gram bound

Consider a channel $\mathcal R$ on the limit experiment $\Omega_a$ of (17.3) using quantum memory dimension at most $m$ and an arbitrary classical record, and set

$$
u=\sup_{|a|\le1}d_{\rm tr}(\mathcal R(\Omega_a),\Omega_a).
$$

Discard the decoded count. Contractivity and the rank-one test $|\alpha_a\rangle\langle\alpha_a|$ imply that the decoded oscillator has infidelity at most $u$ against that pure state. Writing $\mathcal Q_\ell$ for the oscillator-to-oscillator channel obtained by supplying a fixed input count $\ell$ and discarding the output count, this infidelity is

$$
\sum_{\ell\ge0}p_{\lambda_a}(\ell)
\big(1-\langle\alpha_a,\mathcal Q_\ell(|\alpha_a\rangle
\langle\alpha_a|)\alpha_a\rangle\big)\le u.
$$

Every summand is nonnegative, and the input count zero has probability $p_{\lambda_a}(0)=e^{-\lambda_a}\ge e^{-\nu/4}$ at every label. Therefore

$$
1-\langle\alpha_a,\mathcal Q_0(|\alpha_a\rangle\langle\alpha_a|)\alpha_a\rangle
\le e^{\nu/4}u
\qquad (|a|\le1).
\tag{18.6}
$$

Supplying count zero before encoding is a parameter-independent channel and preserves the same storage constraint. The conditional pure-state reconstruction channel $\mathcal Q_0$ is thus common to all the oscillator hypotheses. The argument also applies when $\lambda_{\pm1}=0$, since it uses only the uniformly positive zero-count probabilities.

For $m\ge1$ let $d=m+1$ and choose $d$ equally spaced amplitudes $\beta_i=-A+2Ai/m$ for $0\le i\le m$, corresponding to labels $a_i=\beta_i/A$. Their vectors $\psi_i=|\beta_i\rangle$ have nonzero pairwise overlaps. Restrict the input of $\mathcal Q_0$ to their span $\mathcal H$. With $P_{\mathcal H}$ its orthogonal projection, complete the compression of the decoded oscillator to a channel by

$$
B\longmapsto P_{\mathcal H}BP_{\mathcal H}
                  +\operatorname{Tr}[(I-P_{\mathcal H})B]\,\omega ,
$$

where $\omega$ is a fixed density on $\mathcal H$ and the output is identified with an operator on $\mathcal H$. This cannot increase any of the chosen pure-state infidelities, because each $\psi_i\in\mathcal H$ and the added term has nonnegative expectation.

The vectors are linearly independent, as follows from their first $d$ number coefficients, forming the square matrix

$$
F_{ki}=e^{-\beta_i^2/2}\frac{\beta_i^k}{\sqrt{k!}},
\qquad 0\le k,i\le m .
$$

Indeed $F$ factors as the diagonal factorial weights, the Vandermonde matrix $V_{ki}=\beta_i^k$ and the diagonal coherent weights. All factors are invertible. Their Gram matrix $G$ dominates $F^\dagger F$ since the remaining number coefficients add a positive semidefinite matrix. The smallest pairwise modulus is $\mu=e^{-2A^2}$ by $|\langle\beta_i,\beta_j\rangle|=e^{-(\beta_i-\beta_j)^2/2}$. Applying Lemma 18.2 on $\mathcal H$ to the completed channel and using (18.6) gives

$$
u\ge e^{-\nu/4}
\left(\frac{g}{2[d+6(d-1)/\mu]}\right)^2,
\qquad g=\lambda_{\min}(G).
\tag{18.7}
$$

For an explicit bound on $g$, the columns of $V^{-{\mathsf T}}$ are the coefficient vectors of the Lagrange polynomials

$$
L_i(z)=\prod_{j\ne i}\frac{z-\beta_j}{\beta_i-\beta_j}.
$$

The sum of absolute coefficients of each numerator is at most $\prod_{j\ne i}(1+|\beta_j|)\le(1+A)^m$. The absolute denominator is $(2A/m)^m i!(m-i)!\ge(2A/m)^m$. Hence every coefficient is bounded in modulus by $[(1+A)m/(2A)]^m$. Bounding the operator norm by the Hilbert–Schmidt norm of the $d\times d$ matrix gives $\|V^{-1}\|\le d[(1+A)m/(2A)]^m$. Restoring the factorial and coherent diagonal weights and using $\sqrt{m!}\le m^{m/2}$ yields

$$
\begin{aligned}
\|F^{-1}\|&\le e^{A^2/2}\sqrt{m!}\,d
                     \left(\frac{(1+A)m}{2A}\right)^m,\\
g&\ge\|F^{-1}\|^{-2}
\ge e^{-A^2}d^{-2}\left(\frac{2A}{1+A}\right)^{2m}m^{-3m}.
\end{aligned}
\tag{18.8}
$$

Combining (18.7) and (18.8), every $m$-dimensional memory scheme on the limit experiment satisfies

$$
u\ge b_m:=
e^{-\nu/4}
\left(
\frac{e^{-A^2}(m+1)^{-2}(2A/(1+A))^{2m}m^{-3m}}
 {2[(m+1)+6m e^{2A^2}]}
\right)^2
\ge \exp\big(-C_{\nu,\xi}m\log(m+1)\big)
\tag{18.9}
$$

for some finite positive constant $C_{\nu,\xi}$ independent of $m$. The final inequality follows by taking logarithms, since the $m$-dependent terms have order at most $m\log(m+1)$ and $A>0$ is fixed.

### 18.3 Transfer to physical copies and the attaining sequential order

Proof of Theorem 18.1. For any physical finite-copy reconstruction channel $\mathcal R_N$ with maximum error $u_N$ and quantum register dimension at most $m$, form the channel $T_N\mathcal R_N S_N$ on the limit experiment, using the two parameter-independent channels of Theorem 17.2. Its encoder first applies $S_N$, and its decoder finishes with $T_N$, so the intermediate quantum dimension and classical record are the same as for $\mathcal R_N$. By (17.3), contractivity and the triangle inequality,

$$
\sup_{|a|\le1}d_{\rm tr}\big(T_N\mathcal R_N S_N(\Omega_a),\Omega_a\big)
\le u_N+2e_N.
\tag{18.10}
$$

Consequently $u_N\ge b_m-2e_N$ by (18.9). For each fixed $m$, this proves that the liminf of the optimal physical error is at least $b_m$. A sequence satisfying (18.1) therefore has $\varepsilon\ge b_m$, which implies

$$
m\log(m+1)\ge C_{\nu,\xi}^{-1}\log(1/\varepsilon).
$$

Inverting this inequality for small $\varepsilon$ gives the lower order in (18.2).

For the upper order choose a constant $M>\nu/4$, so that $N(1-\kappa_N)/2\le M$ for all sufficiently large $N$. Take the truncated sequential spin recursion $\widetilde T_{N,K}$ of Theorem 17.5 with $m=K+1\ge M$. It keeps the current deficit $L_t=t/2-J$ as a bounded classical label, stores $k=J-m_{\rm mag}$ coherently, where $m_{\rm mag}$ is the magnetic index, and couples to the next copy by the two Clebsch–Gordan summand transitions of §17.5. The failure branch completes the instrument. The retained register has dimension at most $K+1$ and the classical label is in $\{0,\ldots,K\}$ or a failure value. The final number-space embedding is an isometry on the stored register, with its output count determined by the record (a fixed output is used on failure). Apply $S_N$ of Theorem 17.2 after this embedding and readout. Thus the physical decoder reconstructs the recovered flagged copies, including restoration of the maximally mixed multiplicity and flag factors as in (17.5) and its subsequent channel construction. The resulting physical reconstruction error satisfies

$$
\begin{aligned}
\sup_{|a|\le1}d_{\rm tr}\big(S_N\widetilde T_{N,K}
(Y_{N,a}^{\otimes N}),Y_{N,a}^{\otimes N}\big)
&\le 2\left(\frac{eM}{K+1}\right)^{(K+1)/2}+2e_N ,
\end{aligned}
\tag{18.11}
$$

by (17.10), (17.3) and contractivity of $S_N$. For sufficiently small $\varepsilon$, one can choose $m=K+1=O_\nu(\log(1/\varepsilon)/\log\log(1/\varepsilon))$ to make the first term at most $\varepsilon/2$. Indeed its logarithm is $-\tfrac12 m\log m+\tfrac12 m\log(eM)+\log 2$. For this fixed $K$ the remaining term tends to zero as $N\to\infty$. This proves (18.1) with the claimed upper order and completes the proof.

The dimension order in (18.2) concerns uniform reconstruction on the entire interval of labels. The optimal constants and the memory required for reconstruction of a fixed finite set of hypotheses remain open.

## 追加锚（本行以下为增补区）

## 19. Finite-label joint memory at the critical scale

Continue under (17.1) with $\xi>0$ and the storage convention of §18. For any fixed set of $r$ distinct labels, the minimum quantum dimension for joint reconstruction at sufficiently small asymptotic error is exactly $r$. [§18.3, closing paragraph](#183-transfer-to-physical-copies-and-the-attaining-sequential-order)

For a label set $\Lambda\subseteq[-1,1]$, let $E_N(m;\Lambda)$ and $E_\infty(m;\Lambda)$ be the infima of the worst-case half-trace-distance reconstruction errors over joint codes with quantum dimension at most $m$, for $Y_{N,a}^{\otimes N}$ and $\Omega_a$ respectively. Write $\delta_N$ and $\gamma_N$ for the uniform forward and reverse simulation errors of $T_N$ and $S_N$ in Theorem 17.2. A physical code $\mathcal R_N$ gives a limit code $T_N\mathcal R_N S_N$, and a limit code $\mathcal R_\infty$ gives a physical code $S_N\mathcal R_\infty T_N$. In each composition the comparison channels act before encoding and after decoding, using the original code's storage. Contractivity and the triangle inequality add at most $\delta_N+\gamma_N$ to the error in either direction. Taking infima gives

$$
\big|E_N(m;\Lambda)-E_\infty(m;\Lambda)\big|
\le \delta_N+\gamma_N\longrightarrow0 .
\tag{19.1}
$$

For $\Lambda=\{a_1,\ldots,a_r\}$, the amplitudes $\alpha_{a_i}=a_i\xi/2$ are distinct. The first $r$ number coefficients form a Vandermonde matrix with invertible diagonal weights, so the coherent vectors span an $r$-dimensional space. Encode this span isometrically into an $r$-dimensional register, retain the Poisson count classically and decode by the inverse isometry. Completing the encoder off the span with a fixed state gives a channel, and the code is exact on the restricted limit experiment. For $m<r$, choose $m+1$ of the labels. The common zero-count reduction (18.6) and Lemma 18.2 give a strictly positive error bound, since the chosen vectors are independent and their pairwise overlaps are nonzero. Thus $E_\infty(r;\Lambda)=0$, whereas $E_\infty(m;\Lambda)>0$ for every $1\le m<r$. By (19.1), dimension $r$ gives vanishing physical error, and for $r\ge2$ every tolerance below $E_\infty(r-1;\Lambda)$ requires at least $r$ dimensions asymptotically.

For the equally spaced amplitudes of §18.2, retain the denominator $(2A/m)^m i!(m-i)!$ in each Lagrange coefficient vector, where $A=\xi/2$. Summing their coefficient $\ell^1$ bounds gives

$$
\|V^{-1}\|
\le \left(\frac{(1+A)m}{2A}\right)^m
     \sum_{i=0}^m\frac{1}{i!(m-i)!}
= \frac{1}{m!}\left(\frac{(1+A)m}{A}\right)^m .
$$

With the coherent and number weights of (18.8), $\|F^{-1}\|\le e^{A^2/2}\sqrt{m!}\,\|V^{-1}\|$. Hence the coherent Gram matrix satisfies

$$
g=\lambda_{\min}(G)\ge e^{-A^2}m!
      \left(\frac{A}{(1+A)m}\right)^{2m}.
\tag{19.2}
$$

Using $m!\ge(m/e)^m$ in (19.2) and substituting into (18.7) gives $E_\infty(m;[-1,1])\ge\exp(-2m\log m-O_{\nu,\xi}(m))$. By (19.1) it also bounds the asymptotic physical error at each fixed $m$.

The optimal quantum dimension for one-pass reconstruction of a fixed finite label set and the detailed dimension–error tradeoff at positive error remain open.

## 追加锚（本行以下为增补区）

## 20. One-pass quantum memory for fixed finite label sets

**Theorem 20.1 (Finite-label one-pass reconstruction).** Under (17.1), fix $\Lambda=\{a_1,\ldots,a_r\}\subseteq[-1,1]$ with $r\ge1$ distinct labels. In the storage model of §§18–19, the encoder may use an arbitrary classical record and reads the $N$ physical copies once in order. The decoder acts after the stream. There are channels independent of the unknown $a\in\Lambda$ whose total retained quantum register between incoming copies has dimension at most $2r$ and whose physical reconstruction error satisfies

$$
\max_{a\in\Lambda}d_{\rm tr}\!\left(
\mathcal D_N\mathcal E_N(Y_{N,a}^{\otimes N}),Y_{N,a}^{\otimes N}
\right)=O(N^{-1/3}).
\tag{20.1}
$$

The dimension counts all quantum state carried between copies. The current input and ancillas discarded within its processing step are local to that step. By §19, the minimum fixed one-pass dimension for vanishing error is at least $r$. Its exact value remains open for $r\ge2$. For $r=1$, the decoder can prepare the known state exactly with dimension one.

Proof. Apply the flag reduction $\mathcal C$ from §17 to each copy, leaving $W_{N,a}$. Write $q_N=(1-\kappa_N)/2=O(N^{-1})$. For sufficiently large $N$, partition the stream into $B$ consecutive blocks of sizes $\ell\le n_b\le2\ell$, where $\ell=\lfloor N^{1/3}\rfloor$ and $B=O(N/\ell)$. In each block the full spin channel of §17 records $J_b$ and retains the spin factor. The reverse appends the maximally mixed multiplicity state and undoes the spin transform, so it exactly reconstructs $W_{N,a}^{\otimes n_b}$ from the full block output. Write $\sigma_a$ for the product of these full outputs and $\mathcal R$ for the product reverse, extended to prepare a fixed reduced state on a classical failure outcome.

Run the coupling recursion of §17.5 with cutoff $K=1$ in each block. It retains a spin register of dimension at most two, stores the current deficit $L_t=t/2-J$ classically and routes overflow to failure. At a block end it outputs $J_b$ and its spin register, supported on $0\le k_b\le\min(1,2J_b)$, where $k_b=J_b-m_b$. Regard that register as embedded in the full spin space and use a single failure outcome for the stream if any block overflows. Let $\tau_a$ be the resulting truncated block output, before compression. The shared output space contains all full spin-label and spin sectors and one orthogonal failure flag. The full output has zero weight on failure.

Let $D_b$ count down spins in the product $Z$ basis of block $b$ and let $\Pi=\bigotimes_b 1_{\{D_b\le1\}}$. On the range of $\Pi$, every prefix of every block has down count at most one. The Clebsch–Gordan recursion intertwines the prefix down count with $L_t+k$, with both summands nonnegative. Every cutoff therefore succeeds with certainty and preserves the occupied spin coherences. Recording the successive summands and forgetting their path traces out the multiplicity factor as in §17.5. Hence the full and truncated block channels agree on the joint subspace. The $Z$ diagonal gives $D_b\sim\operatorname{Bin}(n_b,q_N)$ for every $a$. The union bound and the second binomial factorial moment give

$$
\eta_a=\operatorname{Tr}\!\left[(I-\Pi)W_{N,a}^{\otimes N}\right]
 \le \sum_{b=1}^B\binom{n_b}{2}q_N^2=O(\ell/N).
$$

Projecting and normalizing a purification gives overlap $\sqrt{1-\eta_a}$, so the normalized projected input is within $d_{\rm tr}$ distance $\sqrt{\eta_a}$ of the input. Contractivity for both channels and agreement on that projected state give $d_{\rm tr}(\tau_a,\sigma_a)\le2\sqrt{\eta_a}$.

By Lemma 17.1, given $J_b$ the conditional spin state's weights before rotation are proportional to $p_{N,a}^{\,k_b}$, with $p_{N,a}=(1-r_{N,a})/(1+r_{N,a})=O(N^{-1})$ uniformly in $a$. Replacing the conditional state by the rotated highest-weight projector costs at most $p_{N,a}$ per block in $d_{\rm tr}$. Telescoping the conditional products and averaging over their original spin labels gives total error $O(B/N)$. Call a history valid if all final deficits $L_b=n_b/2-J_b$ are at most one. Since $D_b=L_b+k_b$ on the joint spin basis, the full spin law assigns probability at most $\eta_a$ to invalid histories. Keep the full spin probabilities on valid histories and replace the invalid mass by the common failure outcome.

For each valid history, project each rotated highest-weight vector onto $k_b\le1$ and normalize it to $\psi_{b,a,J_b}$. Its $k_b=0$ coefficient before projection is positive for large $N$. By (17.4) the squared coefficients before projection have binomial law with parameters $2J_b\le n_b$ and $\sin^2(\theta_{N,a}/2)=O(N^{-1})$. The probability of any $k_b\ge2$ in the conditional pure product is at most $\sum_b\binom{2J_b}{2}\sin^4(\theta_{N,a}/2)=O(\ell/N)$ uniformly in the history and $a$. The normalized joint projection is the product of the normalized block projections, so the distance between the two conditional pure densities is $O(\sqrt{\ell/N})$. Thus the ideal output $\omega_a$, consisting of these pure products on valid histories and failure otherwise, satisfies

$$
\max\{d_{\rm tr}(\omega_a,\sigma_a),\,d_{\rm tr}(\tau_a,\omega_a)\}
 = O(1/\ell+\sqrt{\ell/N}).
\tag{20.2}
$$

Retain the spin labels classically. Start the compression in a fixed unit vector in $\mathbb C^r$. For each valid prefix $(J_1,\ldots,J_b)$, let $c_{b-1,a}$ denote the previous code vector for $a$ and the preceding history. Choose an isometry into $\mathbb C^r$ on the span of the $r$ candidates $c_{b-1,a}\otimes\psi_{b,a,J_b}$, $a\in\Lambda$. Their images define the next code vectors. The span has dimension at most $r$, and the isometry depends only on the known family and the observed history. Complete it to a channel by projecting onto the span and sending the complementary trace to a fixed state. Complete the inverse on its image in the same way, with output in the preceding code and the spin subspace for $J_b$. Starting with the final code and iterating these inverses backwards along the stored history recovers each ideal pure product exactly. The encoder and decoder pass the classical failure outcome through and can complete any unused branches by fixed outputs.

On the actual input, run this same compression as each truncated block finishes. During the next block only the $r$-dimensional code and the at most two-dimensional current spin are kept coherently. At the block boundary the current spin is absorbed into the code before another input is read. The combined retained dimension is therefore at most $2r$.

Let $\mathcal A$ be the compression followed by its expansion on the truncated outputs, so $\mathcal A(\omega_a)=\omega_a$. Then

$$
d_{\rm tr}\big(\mathcal R\mathcal A(\tau_a),W_{N,a}^{\otimes N}\big)
\le d_{\rm tr}(\tau_a,\omega_a)+d_{\rm tr}(\omega_a,\sigma_a)
=O(N^{-1/3}),
$$

using contractivity, exact block reversal on $\sigma_a$, and (20.2). Applying $\mathcal J^{\otimes N}$ from §17 to restore the independent flags and undo the controlled conjugation yields (20.1).

The finite-family span isometries reuse the sequential pure-state compression in Blume-Kohout, Croke and Zwolak. The block spin truncation above supplies the conditional pure products and error bound for the actual Petz states. [Quantum data gathering](https://doi.org/10.1038/srep01800)

## 追加锚（本行以下为增补区）

## 21. Finite entropy-defect certificates from conditional resolvent moments

This section extends the physical resolvent law of §14.1 to supported finite displacements and applies it to the squared ordinary Petz residual in Open Problem 8.1. Use the factor order $E\otimes B$ and the partial trace $N=\operatorname{Tr}_E$ of Definition 2.1. Let $\sigma,\rho$ be joint densities with $\operatorname{supp}\rho\subseteq S=\operatorname{supp}\sigma$. Put $P=N\sigma$, $Q=N\rho$ and $H=\rho-\sigma$. The expectation of $I_E\otimes(I-\Pi_P)$ in $\sigma$ is zero, where $\Pi_P$ projects onto $\operatorname{supp}P$. Positivity gives $(I_E\otimes(I-\Pi_P))\sqrt{\sigma}=0$, so $S\subseteq E\otimes\operatorname{supp}P$. Restricting the retained space to $\operatorname{supp}P$ gives $P>0$ and preserves the partial trace and the quantities below. Write

$$
\begin{aligned}
\Delta&=D(\rho\Vert\sigma)-D(Q\Vert P),\\
R_\sigma(Y)&=\sqrt{\sigma}(I_E\otimes P^{-1/2}YP^{-1/2})\sqrt{\sigma},\\
\mathcal E&=\|\rho-R_\sigma(Q)\|_1^2 .
\end{aligned}
$$

### 21.1 The physical measure and moment bounds

**Theorem 21.1 (Exact endpoint measure and polynomial moment hierarchy).** Assume $0<\Delta<\infty$ and choose $a\ge0$ with $-\sigma\le H\le a\sigma$. On the Hilbert–Schmidt space $\mathcal X_S=\{X:X=X\Pi_S\}$, with $\Pi_S$ the projection onto $S$, write $L_A(X)=AX$ and $\mathsf R_A(X)=XA$ for left and right multiplication. For $v\ge0$ put

$$
\begin{aligned}
A_v &= L_{I_E\otimes P}+v\mathsf R_\sigma,
& C_v &= L_{I_E\otimes NH}+v\mathsf R_H,\\
D_v &= A_v^{-1/2}C_v A_v^{-1/2},
& z_v &= A_v^{-1/2}(H-C_v A_v^{-1}\sigma),\\
U_v &= I+D_v,
& \beta &= 1+a .
\end{aligned}
$$

Then $0\le U_v\le\beta I$ and $J=\int_0^\infty\|z_v\|_{\rm HS}^2\,dv$ is finite and positive. There is a probability measure $\mu$ on $[0,\beta]$ given by

$$
\int f(u)\,d\mu(u)=\frac1J\int_0^\infty\langle z_v,f(U_v)z_v\rangle_{\rm HS}\,dv
\quad\text{for bounded Borel }f.
$$

It satisfies $\mu(\{0\})=0$ and $\Delta=J\int u^{-1}\,d\mu(u)$, including when zero belongs to the closed support. If $m_j=\int u^j\,d\mu(u)$, then $m_0=1$. For every integer $d\ge0$ define

$$
(G_d)_{ij}=m_{i+j+1},\qquad
(b_d)_i=m_i\quad(0\le i,j\le d),\qquad
L_d=b_d^{\mathsf T}G_d^\dagger b_d ,
$$

where $G_d^\dagger$ is the Moore–Penrose inverse. The lower bounds $J L_d$ increase to $\Delta$. A step $L_{d+1}=L_d$ occurs only at exactness, and $J L_d=\Delta$ holds exactly when $\operatorname{supp}\mu$ has at most $d+1$ distinct positive points. Among probability measures on $[0,\beta]$ with the moments through $m_{2d+1}$ and a finite inverse moment, $L_d$ is the sharp lower bound for the inverse moment. In particular $L_0=1/m_1$, and for a nonconstant law

$$
L_1=\frac1{m_1}+\frac{(m_2-m_1^2)^2}{m_1(m_1m_3-m_2^2)} .
\tag{21.1}
$$

A sharp lower bound using $m_1,m_2,\beta$ alone is $L_{\rm H}=1/\beta$ if $m_1=\beta$. If $m_1<\beta$, define

$$
c=\frac{\beta m_1-m_2}{\beta-m_1},\qquad
L_{\rm H}=\frac{c+\beta-m_1}{c\beta}
=\frac1{m_1}+\frac{m_2-m_1^2}{m_1\beta c}.
\tag{21.2}
$$

Here $c>0$, and $J L_{\rm H}=\Delta$ exactly for support contained in $\{c,\beta\}$. For a nonconstant law, $L_1\ge L_{\rm H}>L_0$, with equality in the first comparison exactly for support contained in $\{c,\beta\}$. All three values agree for a constant law.

Proof. The space $\mathcal X_S$ is invariant under the displayed operators. The supported reference is invertible on $S$ and $P>0$, so $A_v$ is positive definite. Such an $a$ exists by invertibility on $S$. The joint order bound, its partial trace and positivity of left and right multiplication give $-A_v\le C_v\le aA_v$. This gives the bounds on $U_v$.

Let $\rho_t=\sigma+tH$, $P_t=N\rho_t$ and $\Delta(t)=D(\rho_t\Vert\sigma)-D(P_t\Vert P)$. For $0\le t<1$, both $\rho_t$ on $S$ and $P_t$ on the retained space are positive definite. Put $\mathcal F(X)=\operatorname{Tr}(X\log X)-\operatorname{Tr}((NX)\log(NX))$. On $\mathcal X_S$, the positive relative modular operator $L_{I_E\otimes P_t}\mathsf R_{\rho_t}^{-1}$ has commuting left and right factors. Its negative logarithm paired with $\sqrt{\rho_t}$ in the Hilbert–Schmidt inner product equals $\mathcal F(\rho_t)$. Indeed the left logarithm contributes $-\operatorname{Tr}(P_t\log P_t)$ and the right logarithm contributes $\operatorname{Tr}(\rho_t\log\rho_t)$. The scalar integral for the negative logarithm and the factorization of its resolvent give

$$
\mathcal F(\rho_t)=\int_0^\infty
\left(\langle \rho_t,(A_v+tC_v)^{-1}\rho_t\rangle_{\rm HS}
-\frac{\operatorname{Tr}\rho_t}{1+v}\right)\,dv .
$$

In this formula the modular resolvent is $\mathsf R_{\rho_t}^{1/2}(A_v+tC_v)^{-1}\mathsf R_{\rho_t}^{1/2}$, and $\mathsf R_{\rho_t}^{1/2}\sqrt{\rho_t}=\rho_t$. Put $w_v=A_v^{-1}\sigma$. Then $\rho_t=(A_v+tC_v)w_v+tA_v^{1/2}z_v$, so the integrand is affine in $t$ plus $t^2\langle z_v,(I+tD_v)^{-1}z_v\rangle_{\rm HS}$. Near $v=0$, $z_v$ is bounded. At infinity, inversion on $\mathcal X_S$ gives $w_v=v^{-1}\Pi_S+O(v^{-2})$, whence $C_vw_v=H+O(v^{-1})$ and $z_v=O(v^{-3/2})$. Thus $J<\infty$. The quadratic term is integrable since $I+tD_v\ge(1-t)I$. Subtracting the integrable constant and quadratic terms at any fixed $t\in(0,1)$ shows the affine coefficient is integrable. The integrated quadratic term is $O(t^2)$ near zero, so the integrated linear coefficient is $\left.\frac{d}{dt}\mathcal F(\rho_t)\right|_{t=0}$. Differentiation of the trace entropy on the supports gives this coefficient as $\operatorname{Tr}(H\log\sigma)-\operatorname{Tr}((NH)\log P)$. Subtracting the affine part therefore yields

$$
\frac{\Delta(t)}{t^2}=\int_0^\infty\langle z_v,(I+tD_v)^{-1}z_v\rangle_{\rm HS}\,dv .
\tag{21.3}
$$

If $J=0$, (21.3) gives $\Delta(t)=0$ for $0<t<1$. Supported relative entropy is continuous through $t=1$, by continuity of $x\log x$ at zero and the fixed reference logarithms on their supports. This would contradict $\Delta>0$. Thus the normalized integral of the spectral measures of $U_v$ against $z_v$ defines the stated probability measure. By (21.3), $\Delta(t)/t^2=J\int(1-t+tu)^{-1}\,d\mu(u)$. As $t\uparrow1$, the integrand increases to $1/u$ on $[0,1]$ with value $+\infty$ at zero, and it is bounded by one on $(1,\beta]$. Monotone and dominated convergence on the respective sets give the endpoint formula and exclude an atom at zero.

For a real polynomial $f$, let $V_\mu(f)=\int(2f(u)-uf(u)^2)\,d\mu(u)$. The endpoint formula yields the exact gap

$$
\Delta-J V_\mu(f)=J\int\frac{(1-uf(u))^2}{u}\,d\mu(u)\ge0.
\tag{21.4}
$$

For degree at most $d$ the objective is $2 b_d^{\mathsf T}x-x^{\mathsf T}G_dx$ in the coefficient vector $x$. The matrix $G_d$ is the Gram matrix of $1,u,\ldots,u^d$ for $u\,d\mu(u)$. As $u>0$ almost surely, a polynomial in its kernel vanishes $\mu$-almost surely, so $b_d$ is orthogonal to the kernel. Thus the maximum is attained at $G_dx=b_d$ and equals $L_d$. For $d=0$ this gives $1/m_1$. If $\mu$ is nonconstant then $G_1$ is positive definite, and the orthogonal basis $1,u-m_2/m_1$ for $u\,d\mu(u)$ gives (21.1). For a constant law the degree-zero value is exact.

If $f_d$ maximizes the degree-$d$ objective, then $r_d(u)=1-uf_d(u)$ satisfies $\int u^i r_d(u)\,d\mu(u)=0$ for $0\le i\le d$. Exactness in (21.4) forces $r_d$ to vanish on the closed support by continuity. Its constant coefficient is one and its degree is at most $d+1$, so the support must have at most $d+1$ points, all positive. Interpolating $1/u$ on such a support proves the converse. If $L_{d+1}=L_d$, the same $f_d$ maximizes at degree $d+1$, and testing the normal equations with $r_d$ gives $\int r_d^2\,d\mu=0$. Hence equality of successive values forces exactness. The degree-$d$ trial $\beta^{-1}\sum_{j=0}^d(1-u/\beta)^j$ has residual $(1-u/\beta)^{d+1}$. Consequently

$$
0\le\frac{\Delta}{J}-L_d
\le\int\frac{(1-u/\beta)^{2d+2}}{u}\,d\mu(u)\longrightarrow0
\tag{21.5}
$$

by domination by the finite inverse moment.

The same objective gives the lower bound for every measure with the specified moments. If the actual support has at most $d+1$ points, it attains the lower bound. Otherwise $r_d$ has degree $d+1$, since a lower degree would allow testing its orthogonality against itself and force exactness. It has $d+1$ simple roots in the interior of the convex hull of $\operatorname{supp}\mu$. In fact, if there were at most $d$ sign-changing roots there, multiplying $r_d$ by the product of the linear factors for those roots would give a polynomial of fixed sign on the support. The integral would be nonzero because the support has more than $d+1$ points and this product has the same distinct zeros as $r_d$. This contradicts orthogonality. The roots $x_i$ are positive. For the Lagrange cardinal polynomials $\ell_i$ of degree $d$ at these roots, the weights $\int\ell_i\,d\mu=\int\ell_i^2\,d\mu$ are positive and sum to one. The equality follows by dividing $\ell_i^2-\ell_i$ by $r_d$ and using orthogonality, with a zero difference when $d=0$. Dividing any polynomial of degree at most $2d+1$ by $r_d$ likewise leaves only the integral of its degree-$d$ interpolating remainder. The probability measure at the $x_i$ with these weights therefore matches all the prescribed moments. Since $x_i f_d(x_i)=1$, it attains $L_d$ in (21.4).

For the two-moment bound, if $m_1=\beta$ the law is concentrated at $\beta$. Otherwise $\beta m_1-m_2=\int u(\beta-u)\,d\mu>0$ since $u>0$ almost surely and $\mu([0,\beta))>0$. Thus $0<c\le m_1<\beta$. The quadratic polynomial $q(u)=[1-(1-u/c)^2(1-u/\beta)]/u$ has

$$
\frac1u-q(u)=\frac{(u-c)^2(\beta-u)}{c^2\beta u}\quad(0<u\le\beta).
$$

The probability weights $(\beta-m_1)/(\beta-c)$ at $c$ and $(m_1-c)/(\beta-c)$ at $\beta$ match the first two moments. On this measure the reciprocal agrees with $q$, giving (21.2) and proving sharpness. The displayed gap gives the equality condition. Also $\int (u-c)^2(\beta-u)\,d\mu\ge0$ bounds $m_3$ above by the third moment of this two-point measure, with equality exactly for support in $\{c,\beta\}$. For that measure the Gram determinant $m_1m_3-m_2^2$ equals $(m_2-m_1^2)c\beta$, as follows by expanding the determinant using the two weights. Substitution into (21.1) gives the comparison with (21.2).

For the connection to the tangent bound, let $h$ and $g$ be the second and third derivatives of $\mathcal F(\sigma+tH)$ at $t=0$. The uniform bound on $D_v$ in (21.3) gives $\Delta(t)=Jt^2-J(m_1-1)t^3+O(t^4)$, so $h=2J$ and $g=-6J(m_1-1)$. The degree-zero condition $\mathcal E\le6J/m_1$ is therefore the cubic test $\mathcal E(3h-g)\le9h^2$. At degree $d$, the sufficient test is $\mathcal E\le 6J L_d$. Every pair with $\mathcal E<6\Delta$ passes at a finite degree by (21.5). At $\mathcal E=6\Delta$, a finite-degree test passes exactly when the physical measure has finite support.

### 21.2 Exact comparisons for an actual coherent pair

**Proposition 21.2 (Strict separation from the cubic test).** A retained qubit with a five-dimensional environment admits a faithful reference and a noncommuting singular endpoint with $P=Q=\operatorname{diag}(15/16,1/16)$ such that

$$
6J L_0\le\frac{725386489}{899712000}
<\mathcal E=\frac{43109801641}{40000000000}
<\frac{206384013}{128000000}\le6J L_1 .
\tag{21.6}
$$

The same reference and the faithful endpoint $\rho_t=\sigma+t(\rho-\sigma)$ at $t=99/100$ satisfy

$$
\frac{6J_t L_0(t)}{t^2}\le\frac{725386489}{891432960}
<\frac{\mathcal E_t}{t^2}=\frac{43109801641}{40000000000}
<\frac{51809792641893}{32000000000000}\le\frac{6J_t L_1(t)}{t^2}.
\tag{21.7}
$$

Here $J_t,L_d(t),\mathcal E_t$ are computed for the pair $(\sigma,\rho_t)$.

Proof. On $E_0\otimes B$ with $E_0=\mathbb C^3$, start with $\sigma_0=\operatorname{diag}(s)\otimes P$ and $\rho_0=\operatorname{diag}(r)\otimes P$, where

$$
s=(1/1000,131/250,19/40),\qquad r=(1/20,0,19/20).
$$

Both are densities with marginal $P$, so recovery of the marginal gives $\sigma_0$. The squared residual is $\mathcal E_0=(131/125)^2=17161/15625$, and the defect is $\Delta_0=(\log 50)/20+(19/20)\log 2>0$. Their likelihoods $\lambda_i=r_i/s_i$ are $50,0,2$.

More generally, for this product construction with $s_i>0$ write $d_i=\lambda_i-1$. At a diagonal joint entry with retained eigenvalue $p$, the resolvent eigenvalues of $A_v,C_v$ are $p(1+v s_i)$ and $v p s_i d_i$. The corresponding squared entry of $z_v$ is $p s_i^2 d_i^2/(1+v s_i)^3$. The substitution $w=v s_i/(1+v s_i)$ gives measure $p s_i d_i^2(1-w)\,dw$ at $u=1+d_i w$. The other entries of $z_v$ vanish. Summing over the retained indices uses $\sum p=1$, so the unnormalized moments $M_j=Jm_j$ in this product construction are

$$
M_j=\sum_i s_i d_i^2\int_0^1(1-w)(1+d_iw)^j\,dw
=\sum_i s_i d_i^2\sum_{l=0}^j\binom jl\frac{d_i^l}{(l+1)(l+2)} .
\tag{21.8}
$$

For $(\sigma_0,\rho_0)$ this gives $(M_0,M_1,M_2,M_3)=(17/10,213/10,31283/60,1562571/100)$. Write $J_0=M_0$ and $L_{d,0}$ for the corresponding values. With $\beta=50$, (21.1) and (21.2) give

$$
6 J_0 L_{0,0}=\frac{289}{355}
<\frac{17161}{15625}
<\frac{53061}{48250}=6 J_0 L_{{\rm H},0}
<6 J_0 L_{1,0}=\frac{9214191666}{5488833845}.
\tag{21.9}
$$

On a second block $E_1\otimes B$ with $E_1=\mathbb C^2$, put $\sigma_1=(I_2/2)\otimes P$ and $H_1=(|00\rangle\langle11|+|11\rangle\langle00|)/32$ in the environment-first product basis. Then $NH_1=0$ and $\rho_1=\sigma_1+H_1$ is faithful. The affected block has diagonal $15/32,1/32$ and determinant $14/1024>0$. The two different diagonal entries give $[\sigma_1,\rho_1]\ne0$. Since $\|H_1\|_\infty=1/32=\lambda_{\min}(\sigma_1)$, the order bound $-\sigma_1\le H_1\le\sigma_1$ gives $0\le U_v\le2I$ in this block.

Take $\eta=1/100$. On $(E_0\oplus E_1)\otimes B$, set $\sigma=(1-\eta)\sigma_0\oplus\eta\sigma_1$ and $\rho=(1-\eta)\rho_0\oplus\eta\rho_1$. Both marginals are $P$. The reference is faithful and the endpoint is singular, with coherence between different retained and environmental indices in the second block. The exact Petz residual is $\rho-\sigma$. Additivity of the block trace norms gives $\mathcal E=((1-\eta)131/125+\eta/16)^2$. The defect is $(1-\eta)\Delta_0+\eta D(\rho_1\Vert\sigma_1)>0$ by the entropy identity for equally weighted direct sums.

The unnormalized measures $J\mu$ add with the block weights. Indeed, the diagonal block subspaces of Hilbert–Schmidt matrices reduce $A_v,C_v$ and contain the corresponding components of $z_v$. On a block of weight $\gamma$, the operators on that subspace are those of the unweighted pair at $\gamma v$ because the common marginal is $P$ and the marginal direction is zero. The vector component is $\gamma$ times the unweighted vector at $\gamma v$. Changing variables in the spectral integral then leaves one factor of $\gamma$. This gives linearity of all unnormalized moments and of $J V_\mu(f)$ at each fixed $f$.

Let $J_1$ be the resolvent mass of the unweighted coherent block. Its conditional Hessian is the joint Hessian since $NH_1=0$. In the eigenbasis of $\sigma_1$ the logarithmic divided differences are bounded by $32$ by the mean value theorem. Therefore $2J_1\le32\|H_1\|_{\rm HS}^2=1/16$. Its first unnormalized moment is nonnegative. Using (21.8) for the first block yields

$$
6J L_0\le \frac{6[(1-\eta)M_0+\eta/32]^2}{(1-\eta)M_1}
=\frac{725386489}{899712000}.
$$

For $f(u)=1/4-u/160$, the first block gives

$$
J_0V_{\mu_0}(f)
=2(M_0/4-M_1/160)-(M_1/16-M_2/320+M_3/25600)
=\frac{2084687}{7680000}.
$$

On $[0,2]$ the polynomial is positive and $uf(u)\le1/2$, so the coherent block contributes a nonnegative value. Thus $6J L_1\ge6(1-\eta)2084687/7680000=206384013/128000000$. The strict comparisons in (21.6) follow by cross multiplication.

Replacing $H$ by $tH$ multiplies $z_v$ by $t$ and replaces $U_v$ by $1-t+tU_v$, so that $J_t=t^2J$ and $\mathcal E_t=t^2\mathcal E$. In the first block the moments before the common $t^2$ factor become $M_j(t)=\sum_{l=0}^j\binom jl(1-t)^{j-l}t^l M_l$. In the second block $1-t+tU_v$ still has spectrum in $[0,2]$. Substituting $M_j(t)$ for $M_j$ in the last two bounds gives the rational bounds in (21.7) at $t=99/100$, with strictness again by cross multiplication. This endpoint is faithful since $\rho_t\ge(1-t)\sigma>0$, and $[\sigma,\rho_t]=t[\sigma,\rho]\ne0$.

### 21.3 Failure of a uniform degree with three environment levels

**Proposition 21.3 (Fixed-dimensional obstruction).** For every fixed degree $d\ge0$ there are physical pairs with a retained qubit, a three-dimensional environment and equal marginals for which $6J L_d<\mathcal E<6\Delta$. The pairs can be chosen with both densities faithful.

Proof. Keep $P=\operatorname{diag}(15/16,1/16)$ and take the product construction of (21.8) with, for integer $k\ge2$,

$$
s(k)=\left(k^{-3},\frac{1+k^{-1}-2k^{-3}}{2},\frac{1-k^{-1}}{2}\right),
\qquad r(k)=(k^{-1},0,1-k^{-1}).
$$

These are probability vectors with $s(k)>0$ and likelihoods $k^2,0,2$. The equal marginals give the exact quantities

$$
\mathcal E(k)=(1+k^{-1}-2k^{-3})^2\longrightarrow1,\qquad
\Delta(k)=k^{-1}\log(k^2)+(1-k^{-1})\log2\longrightarrow\log2.
$$

Every pair has positive finite defect, and $\mathcal E(k)<6\Delta(k)$ for sufficiently large $k$ since $\log2\ge1/2$. By (21.8), the $k^2$ likelihood contributes mass $(k^2-1)^2/(2k^3)\sim k/2$ to $J(k)$. The other two likelihoods have total mass $O(1)$, so $J(k)\sim k/2$.

Under $\mu_k$, the scaled variable $X=U/k^2$ lies in $[0,1]$, where $U$ denotes the coordinate of the unscaled law. The normalized component from the $k^2$ likelihood is the image of the probability density $2(1-w)$ on $[0,1]$ under $w\mapsto k^{-2}+(1-k^{-2})w$. Its weight tends to one, so every fixed moment of $X$ tends to the corresponding moment of the beta law with parameters $1,2$. For fixed $d$ the Gram matrix of $1,X,\ldots,X^d$ for the weight $X$ times this limiting law is positive definite, because the density is positive on $(0,1)$ and a nonzero polynomial has finitely many roots. Entrywise moment convergence implies convergence of the inverses for sufficiently large $k$. In particular $L_d(\operatorname{law}(X))$ approaches a finite limit. The substitution $f(u)=k^{-2}q(u/k^2)$ is a bijection of the degree-$d$ trial spaces and scales the variational value by $k^{-2}$. Hence

$$
J(k)L_d(\mu_k)=\frac{J(k)}{k^2} L_d(\operatorname{law}(X))\longrightarrow0 .
\tag{21.10}
$$

For sufficiently large $k$ both strict comparisons follow. At each such fixed $k$, moving the endpoint slightly toward its reference makes it faithful. Its moments depend continuously on the segment parameter by the transformation used in (21.7). The Gram matrix at the initial pair is positive definite because the physical measure has interval support, so the finite-degree bound is continuous there. The residual and supported entropy defect are continuous as well, preserving both strict inequalities. The sharpness assertion of Theorem 21.1 also applies to lower bounds for the inverse moment that use only a fixed initial list of moments and the support ceiling. A list ending at an even index is contained in the list through the next odd index. Equation (21.10) therefore persists for such abstract moment lower bounds used in the same residual test.

### 21.4 Sources and the outstanding global bound

The prior physical tangent estimates are those of Note 2.2. In the faithful retained-qubit setting, the tangent BKM difference is $h$, and the actual residual is $H-R_\sigma(NH)$ by linearity and $R_\sigma(P)=\sigma$. Thus the accepted tangent estimate gives $\mathcal E\le\kappa h$ with the coefficient $\kappa$ of that note. Combined with Theorem 21.1 it certifies coefficient six whenever $2\kappa\le6L_d$. [Physical entry bound, `physical_entry_arcsine_and_bound`](https://github.com/the-omega-institute/trureturing/blob/ec070acbd5dd7e8c5a729ebe8f8be01d063486e4/D5/S3/Quantum/Recovery/NoncommutingQubit/PetzTangentPhysical.lean#L720) and [faithful trace-norm tangent theorem, `faithful_traceNorm_tangent`](https://github.com/the-omega-institute/trureturing/blob/ec070acbd5dd7e8c5a729ebe8f8be01d063486e4/D5/S3/Quantum/Recovery/NoncommutingQubit/PetzTangentTraceNorm.lean#L86)

Theorem 21.1 and Propositions 21.2–21.3 are ordinary mathematical proofs from the research note “Finite entropy-defect certificates for ordinary Petz recovery from resolvent moments” and await Lean formalization. The global sharp assertion $C(2)=6$ in Open Problem 8.1 remains open. Its upper bound requires $\mathcal E\le6J\sup_d L_d$ for every supported retained-qubit pair with positive defect, including degenerating joint and marginal spectra. A strict violation would have $\mathcal E>6J\sup_d L_d$, with a positive margin at the limit.

## 追加锚（本行以下为增补区）

## 22. Shifted resolvents and lower-endpoint support tests

Use the $E\otimes B$ order, the natural logarithms of Definition 2.1, and the supported pair $(\sigma,\rho)$ of §21. Write $P=N\sigma$, $Q=N\rho$ and $\rho_t=(1-t)\sigma+t\rho$, with $Q_t=N\rho_t$ and $\Delta(t)=D(\rho_t\Vert\sigma)-D(Q_t\Vert P)$. Let $\nu$ be the unnormalized spectral measure of $(U_v,z_v)$ integrated over $v$ as in Theorem 21.1, so $\nu=J\mu$ when $J>0$. The construction and (21.3) apply before normalization, including at $\Delta=0$. Taking $t\uparrow1$ in (21.3), by monotone convergence on $[0,1]$ and bounded convergence on $(1,\infty)$, gives $\nu(\{0\})=0$ and $\Delta=\int u^{-1}\,d\nu(u)$. Here $\Delta=\Delta(1)$ is finite by the support assumption and $\Delta(t)\to\Delta$ by continuity of the trace entropy on the fixed supports. Write $\lambda(du)=u^{-1}\nu(du)$ on $u>0$ and set $\lambda(\{0\})=0$.

### 22.1 Exact shift and uniform absolute bounds

**Theorem 22.1 (Shifted defect and lower-endpoint tail).** For every $a>0$ put $t=(1+a)^{-1}$ and $h_2(t)=-t\log t-(1-t)\log(1-t)$. Then $\rho_t\ge a\sigma/(1+a)$ and the defect satisfies

$$
\begin{aligned}
\frac{\Delta(t)}{t}&=\int\frac{d\nu(u)}{u+a},\\
g(a):=\Delta-\frac{\Delta(t)}{t}
 &=\int\frac{a}{u+a}\,d\lambda(u)
 \ \le\ \frac{h_2(t)}{t}=(1+a)\log(1+a)-a\log a .
\end{aligned}
\tag{22.1}
$$

The error $g(a)$ is nonnegative, and its upper bound is the supremum over supported pairs at each fixed shift $a$. For every $\delta>0$,

$$
\lambda((0,\delta])\le
\inf_{a>0}(1+\delta/a)^2\log(1+a)
\le 4\log(1+\delta)\le4\delta .
\tag{22.2}
$$

The order in $\delta$ is attained by diagonal pairs with two environmental levels and equal retained marginals.

Proof. Multiplying (21.3) by $t$ and using $1-t+tu=t(u+a)$ gives the first equality in (22.1). Subtracting it from the inverse moment gives the second. For the upper bound prepare

$$
\omega_{LEB}=(1-t)|0\rangle\langle0|\otimes\sigma+
t|1\rangle\langle1|\otimes\rho .
$$

For either system $X=EB$ or $B$, write $S_X,T_X$ for its two conditional densities and $A_X=(1-t)S_X+tT_X$. Expanding the logarithms gives

$$
t D(T_X\Vert S_X)-D(A_X\Vert S_X)
=(1-t)D(S_X\Vert A_X)+tD(T_X\Vert A_X)=I(L:X)_\omega .
$$

The last equality follows from the entropy of a block-diagonal classical–quantum state. In general $A\ge pX$ for densities implies $D(X\Vert A)\le-\log p$ for $0<p\le1$. Indeed $\log(A+\epsilon I)\ge\log(X+\epsilon I)+(\log p) I$ by operator monotonicity, and tracing with $X$ and sending $\epsilon\downarrow0$ gives the inequality on the support. Applying it to each weighted branch yields $I(L:EB)\le h_2(t)$. Subtracting the two ensemble identities gives

$$
t\Delta-\Delta(t)=I(L:E\mid B)_\omega
=I(L:EB)_\omega-I(L:B)_\omega\in[0,h_2(t)] .
\tag{22.3}
$$

The lower bound follows from data processing under the partial trace and the upper bound from $I(L:B)\ge0$. This proves (22.1), and the integral there increases to $\Delta$ as $a\downarrow0$.

Define the two branch defects

$$
d_\rho(a)=D(\rho\Vert\rho_t)-D(Q\Vert Q_t),\qquad
d_\sigma(a)=D(\sigma\Vert\rho_t)-D(P\Vert Q_t).
$$

Equation (22.3) gives $g=d_\rho+a d_\sigma$. For $a>0$ the mixture denominators are positive definite on $S=\operatorname{supp}\sigma$ and $\operatorname{supp}P$, respectively. On these fixed supports the Fréchet derivative is

$$
D\log_A[K]=\int_0^\infty(A+sI)^{-1}K(A+sI)^{-1}\,ds,\qquad
\operatorname{Tr}(A D\log_A[K])=\operatorname{Tr}K .
$$

The formula $\log A=\int_0^\infty[(1+s)^{-1}I-(A+sI)^{-1}]\,ds$ follows from the scalar integral by spectral calculus. Differentiating it is valid by the bound $\|K\|/(m+s)^2$ on any neighborhood with eigenvalue floor $m>0$. The trace identity uses cyclicity and $\int_0^\infty A(A+sI)^{-2}\,ds=I$. Primes denote $a$-derivatives. In $d_\rho'+a d_\sigma'$ the two numerators combine to $\rho+a\sigma=(1+a)\rho_t$ and $Q+aP=(1+a)Q_t$. Thus

$$
d_\rho'+a d_\sigma'=(1+a)(-\operatorname{Tr}\rho_t'+\operatorname{Tr}Q_t')=0 .
$$

Differentiation in (22.1) is justified locally near $a_0>0$ by the bound $4/a_0^2$ on $(u+a)^{-2}$ in the finite measure $\nu$. Consequently

$$
\begin{aligned}
d_\sigma(a)&=g'(a)=\int\frac{d\nu(u)}{(u+a)^2}\le\log((1+a)/a),\\
d_\rho(a)&=g(a)-a g'(a)=\int\frac{a^2}{(u+a)^2}\,d\lambda(u)\le\log(1+a).
\end{aligned}
\tag{22.4}
$$

Both defects are nonnegative by data processing. For the upper bounds, drop the retained relative entropy in each defect and apply the domination inequality to $\rho_t\ge a\sigma/(1+a)$ and $\rho_t\ge\rho/(1+a)$, respectively. On $0<u\le\delta$ the kernel in the second identity is at least $(1+\delta/a)^{-2}$. Taking $a=\delta$ after bounding the mass gives (22.2).

For diagonal pairs, denote the entries by $p_b s_i^b$ and $q_b r_i^b$ in the basis $\lvert i\rangle_E\otimes\lvert b\rangle_B$, with positive $p_b,q_b,s_i^b$ and $r_i^b\ge0$. The diagonal subspace reduces the pencil and contains $z_v$. On an entry with $s=s_i^b$ and $r=r_i^b$, the eigenvalues of $A_v$ and $A_v+C_v$ are $p_b(1+vs)$ and $q_b(1+vr)$. The corresponding component of $H-C_v A_v^{-1}\sigma$ is $q_b(r-s)/(1+vs)$. Therefore that entry contributes to $\nu$ the image measure

$$
\frac{q_b^2}{p_b}s_i^b d_i^2(1-w)\,dw
\quad\text{at}\quad
u=\frac{q_b}{p_b}(1+d_i w),\qquad
d_i=\frac{r_i^b}{s_i^b}-1,\quad w=\frac{v s_i^b}{1+v s_i^b},\quad 0<w<1 .
\tag{22.5}
$$

Indeed $|z_v(i,b)|^2=q_b^2(r-s)^2/[p_b(1+vs)^3]$ and $dv=dw/[s(1-w)^2]$.

Take equal retained marginals and independent environmental laws $s=(1-e,e)$ and $r=(0,1)$ with $0<e<1$. In (22.5) the first level gives $d\nu(u)=(1-e)u\,du$ on $(0,1)$ after summing $b$. The second level lies above $1$. Hence the whole inverse-moment tail is $(1-e)\delta$ for $0<\delta\le1$. In this example $I(L:B)=0$ and the joint information in (22.3) reduces to the environmental Holevo information, which is $h_2(t+(1-t)e)-(1-t)h_2(e)$. Sending $e\downarrow0$ gives $h_2(t)$ and proves sharpness at every fixed $a$.

### 22.2 Exact slope and support tests

**Theorem 22.2 (Support gap as the lower-endpoint slope).** Let $\Pi_X$ be the support projection of $X$. For each fixed supported pair, set $c=\operatorname{Tr}(P\Pi_Q)-\operatorname{Tr}(\sigma\Pi_\rho)$. Then

$$
\lim_{a\downarrow0}\frac{d_\rho(a)}{a}
=\lim_{\delta\downarrow0}\frac{\lambda((0,\delta])}{\delta}=c .
\tag{22.6}
$$

The coefficient $c$ is the difference in reference acceptance probabilities between the retained and joint source-support tests. Both tests accept the source with certainty.

Proof. For densities $X,Y$ with $\operatorname{supp}X\subseteq\operatorname{supp}Y$, work on $\operatorname{supp}Y$. Put $K_s=X+sI$ and $W_s=K_s^{-1/2}Y K_s^{-1/2}$ for $s>0$. The resolvent difference quotient

$$
\frac{K_s^{-1}-(K_s+aY)^{-1}}{a}
=K_s^{-1/2}W_s(I+aW_s)^{-1}K_s^{-1/2}
$$

is positive and bounded above by $K_s^{-1}Y K_s^{-1}$, to which it converges. The logarithm resolvent formula integrated against $X$ gives the difference quotient of $\operatorname{Tr}(X\log(X+aY))$ at zero. At $a=0$ the trace pairing uses the positive eigenvalues of $X$. In an eigenbasis of $X$ the dominating integral is

$$
\int_0^\infty\operatorname{Tr}(X K_s^{-1}Y K_s^{-1})\,ds
=\sum_{x_j>0}\langle j|Y|j\rangle\int_0^\infty\frac{x_j}{(x_j+s)^2}\,ds
=\operatorname{Tr}(\Pi_XY).
$$

By dominated convergence and $\log(1+a)/a\to1$, the limit of $D(X\Vert(X+aY)/(1+a))/a$ is $1-\operatorname{Tr}(\Pi_XY)$. Subtracting the limits for $(\rho,\sigma)$ and $(Q,P)$ proves the first equality. Positivity and the vanishing trace of $\rho$ against $I_E\otimes(I-\Pi_Q)$ imply $\Pi_\rho\le I_E\otimes\Pi_Q$. Thus $c=\operatorname{Tr}[\sigma(I_E\otimes\Pi_Q-\Pi_\rho)]\ge0$. Each support test minimizes reference acceptance among effects that accept its source with certainty. In fact if $0\le F\le I$ and $\operatorname{Tr}(FX)=1$, then $(I-F)\sqrt X=0$, so $F\ge\Pi_X$.

For the second limit define $\lambda_a(A)=\lambda(aA)/a$ on $[0,\infty)$ and let $\gamma_a$ be the pushforward of $(1+x)^{-2}\lambda_a(dx)$ under $y=(1+x)^{-1}$ to $[0,1]$. Its mass is $d_\rho(a)/a\le1$ by (22.4). For every $b>0$ the same identity gives

$$
\int_{[0,1]}\frac{d\gamma_a(y)}{(1+(b-1)y)^2}
=\int_{[0,\infty)}\frac{d\lambda_a(x)}{(x+b)^2}
=\frac{d_\rho(ab)}{a b^2}\longrightarrow\frac{c}{b}.
\tag{22.7}
$$

Along any sequence $a\downarrow0$, diagonal subsequence extraction gives convergence of every moment of $\gamma_a$. The mass bound and uniform polynomial approximation extend this convergence to every continuous function on $[0,1]$. The limiting positive functional is integration against a finite measure $\gamma$ by the Riesz representation theorem. The left side of (22.7) therefore converges along this subsequence to the integral against $\gamma$ for every $b>0$. Differentiate its identity with $c/b$ at $b=1$. At each order the kernel derivatives are uniformly bounded on $[0,1]$ for $b$ near $1$. The $n$th derivative gives $(-1)^n(n+1)!\int y^n\,d\gamma(y)=(-1)^n n!c$. Hence the moments of $\gamma$ coincide with those of $c\,dy$ on $[0,1]$. Polynomial approximation identifies the measures.

The rescaled mass is $\lambda((0,a])/a=\int_{[1/2,1]} y^{-2}\,d\gamma_a(y)$ since $\lambda_a(\{0\})=0$. Along every extracted subsequence this integral tends to $c\int_{1/2}^1 y^{-2}\,dy=c$, by continuous upper and lower cutoffs at $1/2$, where the limit measure has no atom. Any sequence of masses staying away from $c$ would itself have such a subsequence. This proves (22.6), including $c=0$.

### 22.3 Physical product channel with one binary label

**Proposition 22.3 (Block reuse at bounded defect).** For $M\ge1$, regroup $(E\otimes B)^{\otimes M}$ as $E^{\otimes M}\otimes B^{\otimes M}$ and put $N_M=N^{\otimes M}$, $\rho_M=\rho^{\otimes M}$, $\sigma_M=\sigma^{\otimes M}$ and $\rho_{M,t}=(1-t)\sigma_M+t\rho_M$. Define $\Delta_M(t)$ as the entropy defect of $\rho_{M,t}$ relative to $\sigma_M$ under $N_M$. Theorem 22.1 and both branch identities (22.4) apply to the physical block pencil of $(\sigma_M,\rho_M)$, with the same absolute bounds for every $M$. The support slope for each fixed block is

$$
c_M=\big(\operatorname{Tr}(P\Pi_Q)\big)^M-\big(\operatorname{Tr}(\sigma\Pi_\rho)\big)^M .
\tag{22.8}
$$

If $M\Delta\le C$, then $0\le M\Delta-\Delta_M(t)\le(1-t)C+h_2(t)$. These statements also apply to a finite channel and its product through a Stinespring isometry. For the ordinary Petz map $R_M$ of the product channel at $\sigma_M$, set $r_M=\|\rho_M-R_M(N_M\rho_M)\|_1$ in the partial-trace setting, or use the corresponding product-channel output in place of $N_M\rho_M$. The minimum equal-prior error for testing $\rho_{M,t}$ against its ordinary Petz reconstruction is exactly $1/2-t r_M/4$.

Proof. Relative entropy is additive on products since on their supports the logarithm of a tensor product is the sum of the logarithms acting on each factor. Thus $\Delta_M(1)=M\Delta$. One Bernoulli label $L$ prepares either $\sigma_M$ or $\rho_M$ for the entire block. The ensemble identity gives

$$
tM\Delta-\Delta_M(t)=I(L:E^{\otimes M}\mid B^{\otimes M})\in[0,h_2(t)].
\tag{22.9}
$$

Applying (22.1) and (22.4) to this block gives the shifted integral $\Delta_M(t)/t$, the two branch integrals, and the bound $4\log(1+\delta)$ for its inverse-moment tail. In particular $M\Delta-\Delta_M(t)/t\le h_2(t)/t$ uniformly over blocks. Equation (22.9) gives the claimed bound at bounded $M\Delta$. For pairs varying with $M$, if $M\Delta\to d<\infty$ and $t_M\to1$ from below, both $\Delta_M(t_M)$ and $\Delta_M(t_M)/t_M$ tend to $d$. At fixed $t$, (22.9) and nonnegativity of the defect place every limit point of $\Delta_M(t)$ in $[\max(0,td-h_2(t)),td]$. The support projections and their reference traces tensorize, giving (22.8) and its interpretation as the increase in reference rejection at zero source rejection. For the equal-marginal example in §22.1, the block environment has reference mass $1-e^M$ on configurations of zero source likelihood. Each contributes its reference mass times $\delta$ by (22.5), so the block tail is $(1-e^M)\delta=(1-\exp(-M\Delta))\delta$ for $0<\delta\le1$, where $\Delta=-\log e$.

For a finite channel $\Phi$, use an isometry $V$ into $E\otimes B$ with $\Phi(X)=\operatorname{Tr}_E(VXV^\dagger)$, and use $V^{\otimes M}$ for its product. Relative entropy and the joint testing trace norms are preserved by the isometry. On the retained support the ordinary Petz map is

$$
R_{\sigma,\Phi}(Y)=\sqrt{\sigma}\,\Phi^\dagger(P^{-1/2}YP^{-1/2})\,\sqrt{\sigma},
\qquad P=\Phi(\sigma).
$$

The relation $\Phi^\dagger(Z)=V^\dagger(I_E\otimes Z)V$ shows that the partial-trace recovery after dilation is the isometric image of this recovery. The adjoint, the square roots and the support inverses tensorize, giving $R_M=R_{\sigma,\Phi}^{\otimes M}$. The partial-trace formula has the same property. These maps preserve trace on the retained support and recover the reference, as follows by the adjoint trace pairing and $R_\sigma(P)=\sigma$ on the dilation.

For the source-versus-reference label test with priors $t$ and $1-t$, let $T_X,S_X$ be the two endpoint block states on $X=B^{\otimes M}$ or $E^{\otimes M}\otimes B^{\otimes M}$. Its optimal error is

$$
p_e(X)=\frac{1-\|tT_X-(1-t)S_X\|_1}{2}.
$$

Indeed, the success probability of a source-acceptance effect $F$ is $(1-t)+\operatorname{Tr}[F(tT_X-(1-t)S_X)]$. The maximum selects the positive spectral part, whose trace is half the sum of the trace norm and the trace of the signed difference. Every retained test pulls back to the joint space, so $p_e(E^{\otimes M}\otimes B^{\otimes M})\le p_e(B^{\otimes M})\le\min(t,1-t)$, with the upper bound from a constant decision. Moreover $I(L:E^{\otimes M}\mid B^{\otimes M})\le H(L\mid B^{\otimes M})\le h_2(p_e(B^{\otimes M}))$. The first inequality follows from $I(L:E^{\otimes M}B^{\otimes M})\le h_2(t)$. For the second, measuring the optimal retained effect and using data processing bounds the conditional entropy by the entropy of $L$ given its estimate. Given the estimate, the binary error indicator determines $L$, so its unconditional entropy bounds that last conditional entropy.

In the equal-prior recovery test the hypotheses are the mixture and the recovery of its own output. In the partial-trace notation, linearity and $R_M(N_M\sigma_M)=\sigma_M$ give

$$
\rho_{M,t}-R_M(N_M\rho_{M,t})=t[\rho_M-R_M(N_M\rho_M)] .
\tag{22.10}
$$

Applying the same effect optimization at equal priors to these two densities gives $1/2-t r_M/4$. The squared residual is $t^2r_M^2$. If $M\Delta>0$ then the shifted integral is positive and $\Delta_M(t)\le tM\Delta$ by (22.9), so the squared score is at least $t\,r_M^2/(M\Delta)$. In particular a squared score above $6+\eta$ persists above $6+\eta/2$ at $t=(6+\eta/2)/(6+\eta)$, with the mixture bounded below by $(1-t)\sigma_M$. This includes the one-copy pair.

### 22.4 Failure of uniform relative control at fixed shift

**Proposition 22.4 (Diagonal obstruction).** For a retained qubit with fixed $P=I_2/2$ and a two-level environment there are supported diagonal pairs with $\Delta\downarrow0$ for which $\int(u+a)^{-1}\,d\nu(u)/\Delta\to0$ at every fixed $a>0$. Their squared Petz score tends to zero.

Proof. In (22.5) take $0<\varepsilon<1$, $p=(1/2,1/2)$, $q=(\varepsilon,1-\varepsilon)$, $s^0=s^1=(1/2,1/2)$, $r^0=(1,0)$ and $r^1=s^1$. The reference is faithful. Expanding the classical relative entropies gives $\Delta=\sum_b q_b D(r^b\Vert s^b)=\varepsilon\log 2$. The diagonal Petz reconstruction has entries $q_b s_i^b$, so the two changed entries have differences $\varepsilon/2$ and $-\varepsilon/2$. Thus $\mathcal E=\varepsilon^2$ and the squared score is $\varepsilon/\log 2$. Only $b=0$ contributes to $\nu$, with $d_i=1,-1$ and $u=2\varepsilon(1\pm w)$ in (22.5). All its inverse-moment mass lies in $(0,4\varepsilon]$, and

$$
0\le \frac{\int (u+a)^{-1}\,d\nu(u)}{\Delta}
=\frac{1}{\Delta}\int\frac{u}{u+a}\,d\lambda(u)
\le\frac{4\varepsilon}{4\varepsilon+a}\longrightarrow0 .
$$

For each fixed $\varepsilon$ the support gap in (22.6) is $1-3/4=1/4$. The obstruction concerns relative approximation over unrestricted pairs. The sharp assertion $C(2)=6$ in Open Problem 8.1 remains open.

### 22.5 Sources

The proofs are repo-derived from §§4–5 of “Fixed-degree obstruction and interior approximation for the physical Petz pencil” (29 November 2026), in physical-pencil-tail.txt, and the last paragraph of its companion physical-checks.txt. The spectral representation is (21.3). The compact moment argument above gives a direct proof of the slope.

## 追加锚（本行以下为增补区）

## 23. Fixed coherent near-pure qubit shapes and finite-loss recovery

On the base of §22 (source commit `81a95fb0ae42a3d4e3ff887450839b404780f770`), this section extends the boundary analysis to fixed coherent block shapes in arbitrary finite environment dimension. The finite-loss result uses the actual normalized states and their partial traces. The tangent limit refines the bound of Note 2.2 along the same reference path.

### 23.1 Reference and source shapes

Use block order $B\otimes E$, with retained qubit $B$, finite nonzero environment $E$, and $N=\operatorname{Tr}_E$. The matrices $B_E,B_E'$ act on $E$. Fix density matrices $A,D>0$ on $E$ and a complex matrix $B_E$ with $\operatorname{Tr}B_E=0$ and $F=A-B_ED^{-1}B_E^\dagger>0$. For $0<\varepsilon<1$ put $t=\sqrt{\varepsilon}$ and $L=\log(1/\varepsilon)$. The norm $\|\cdot\|_2$ is the Hilbert–Schmidt norm. The joint reference and its marginal are

$$
H_t=\begin{pmatrix}t^2 A&tB_E\\tB_E^\dagger&D\end{pmatrix},
\qquad
\sigma_\varepsilon=\frac{H_t}{1+t^2},\qquad
P_\varepsilon=N\sigma_\varepsilon=\frac{\operatorname{diag}(t^2,1)}{1+t^2}.
\tag{23.1}
$$

Set $k=\operatorname{Tr}(B_ED^{-1}B_E^\dagger)$, $\gamma=\operatorname{Tr}[D(\log D-\log F)]$ and $h=2(1-\operatorname{Tr}\sqrt D\sqrt F)$. The product shape is $B_E=0,\ A=D$.

### 23.2 Finite-loss extension

**Theorem 23.1 (Finite loss at fixed near-pure shapes).** Fix $A'=A'^\dagger$, $B_E'$ and $Z=Z^\dagger$ on $E$ with $\operatorname{Tr}Z=0$ and $F'=A'-B_E'D^{-1}B_E'^\dagger>0$. Put $a=\operatorname{Tr}A'$, $c=\operatorname{Tr}(B_E'-B_E)$ and $f'=a-|c|^2>0$. For all sufficiently small $\varepsilon>0$, the source and its actual marginal are faithful and given by

$$
\rho_\varepsilon=\frac{1}{1+a t^2}
 \begin{pmatrix}t^2 A'&tB_E'\\tB_E'^\dagger&D+t Z\end{pmatrix},
\qquad
Q_\varepsilon=N\rho_\varepsilon=\frac{1}{1+a t^2}
 \begin{pmatrix}a t^2&t c\\ t\bar c&1\end{pmatrix}.
\tag{23.2}
$$

Write $R_\sigma$ for the ordinary Petz map of $N$ at $\sigma=\sigma_\varepsilon$, $\Delta_\varepsilon=D(\rho_\varepsilon\Vert\sigma_\varepsilon)-D(Q_\varepsilon\Vert P_\varepsilon)$, and $S_\varepsilon=\|\rho_\varepsilon-R_\sigma(Q_\varepsilon)\|_1^2/\Delta_\varepsilon$ when $\Delta_\varepsilon>0$. Then

$$
\Delta_\varepsilon=\varepsilon L\,\eta+O(\varepsilon),\qquad
\eta=\|(B_E'-B_E)D^{-1/2}\|_2^2-|c|^2
    =\|(B_E'-B_E)D^{-1/2}-c\sqrt D\|_2^2 .
\tag{23.3}
$$

The logarithmic term cancels exactly when $B_E'-B_E=cD$. In that case $\Delta_\varepsilon=\varepsilon g+o(\varepsilon)$ with

$$
g=\tfrac12\operatorname{Tr}[Z\,\mathcal L_D(Z)]
  +D_{\rm gen}(F'\Vert F)-D_{\rm gen}(f'\Vert 1)+|c|^2\gamma,
\qquad
D_{\rm gen}(X\Vert Y)=\operatorname{Tr}[X(\log X-\log Y)-X+Y],
\tag{23.4}
$$

where $\mathcal L_D=D\log_D$ with the scalar divergence evaluated as a $1\times1$ case. With or without cancellation the actual Petz residual satisfies

$$
\begin{aligned}
\rho_\varepsilon-R_\sigma(Q_\varepsilon)&=t\,\mathcal R_1+O(t^2),\\
\mathcal R_1&=\begin{pmatrix}0&J\\ J^\dagger&Z-cD^{-1/2}B_E^\dagger\sqrt D-\bar c\sqrt D B_ED^{-1/2}\end{pmatrix},
\qquad J=B_E'-B_E-c\sqrt F\sqrt D .
\end{aligned}
\tag{23.5}
$$

On the cancellation locus $J=c(D-\sqrt F\sqrt D)$. If $\eta>0$ then $S_\varepsilon=O(L^{-1})\to0$. For a nonproduct reference, $\gamma>h>0$. If $\eta=0$ and $g>0$ then

$$
\lim_{\varepsilon\downarrow0}S_\varepsilon=\frac{\|\mathcal R_1\|_1^2}{g}
\le 2+\frac{4h}{\gamma}<6.
\tag{23.6}
$$

If $\eta=g=0$ at a nonproduct reference, then $Z=0,\ c=0,\ B_E'=B_E$. For $k>0$ one has $A'=A$. For $k=0$ one has $B_E=B_E'=0$ and $A'=aA$ for arbitrary $a>0$. Both cases give exactly zero defect and zero residual. Thus for each fixed nonproduct pair of shapes there is a shape-dependent $\varepsilon_0>0$ such that $S_\varepsilon<6$ whenever $0<\varepsilon<\varepsilon_0$ and $\Delta_\varepsilon>0$. At the product reference the bound is $S_\varepsilon\le2$ whenever the score is defined.

Proof. The reference Schur complement is $t^2F$. The source has positive large block $D+tZ$ for small $t$, and its Schur complement divided by $t^2$ tends to $F'$. Also $|c|^2\le\|B_E'D^{-1/2}\|_2^2<a$ by Hilbert–Schmidt Cauchy–Schwarz and $\operatorname{Tr}D=1$. The normalizers and the entries of the marginals follow by taking the respective traces. In the estimates below all matrix data are fixed. In finite dimension the stated matrix remainders hold in any fixed norm.

For the analytic block reduction consider an unnormalized matrix with blocks $t^2 H,tC,tC^\dagger,D+tJ_0$ as in (23.1) or (23.2). At $t=0$ the zero cluster and the positive $D$ cluster have a fixed gap. The spectral projection $\Pi(t)$ onto the latter is real analytic by integrating $(zI-H(t))^{-1}$ on a fixed contour enclosing that cluster, where $H(t)$ denotes the full block matrix. Its range is the graph of $X_t=\Pi(t)_{01}\Pi(t)_{11}^{-1}$ since the projected lower-coordinate columns span that range. Invariance gives $t^2 H X_t+tC=X_t(D+tJ_0+tC^\dagger X_t)$, so $X_t=tCD^{-1}+O(t^2)$. The two column blocks of a unitary diagonalizer are

$$
\binom{I}{-X_t^\dagger}(I+X_tX_t^\dagger)^{-1/2},
\qquad
\binom{X_t}{I}(I+X_t^\dagger X_t)^{-1/2}.
$$

Its diagonal blocks are $I+O(t^2)$. The small block after rotation is $t^2H-tCX_t^\dagger-tX_tC^\dagger+X_tDX_t^\dagger+O(t^3)=t^2(H-CD^{-1}C^\dagger)+O(t^3)$. The large block is $D+tJ_0+O(t^2)$ because every graph correction contains at least two powers of $t$. After normalization the diagonal forms of $\sigma_\varepsilon,\rho_\varepsilon$ are $\operatorname{diag}(t^2F_s,D_s),\operatorname{diag}(t^2F_r,D_r)$, respectively, with $F_s=F+O(t)$, $F_r=F'+O(t)$, $D_s=D+O(t^2)$ and $D_r=D+tZ+O(t^2)$.

If $U_s,U_r$ denote the two diagonalizers and $V_t=U_s^\dagger U_r$, then $(V_t)_{01}=tK+O(t^2)$ for $K=(B_E'-B_E)D^{-1}$, and $(V_t)_{11}=I+t^2 M_2+O(t^3)$. The $11$ block of $V_t^\dagger V_t=I$ gives $M_2+M_2^\dagger=-K^\dagger K$. In the reference basis the source diagonal blocks are

$$
F^{(s)}=t^2(F_r+KDK^\dagger)+O(t^3),\qquad
D^{(s)}=D_r+t^2(M_2D+DM_2^\dagger)+O(t^3).
$$

The rotation of the large block feeds $t^2KDK^\dagger$ into the small block, while the rotated small block contributes only $O(t^4)$ in the large block. Using $D$ in the order-$t^2$ rotation terms costs $O(t^3)$. In this basis the reference logarithm is $\operatorname{diag}(-LI+\log F_s,\log D_s)$. The unbounded term therefore contributes $t^2L\operatorname{Tr}(KDK^\dagger)$ to the relative entropy with error $O(t^3L)=o(t^2)$. The bounded small-block rotation contributes $-t^2\operatorname{Tr}(KDK^\dagger\log F)+o(t^2)$. The large-block rotation contributes

$$
\operatorname{Tr}[(D_r-D^{(s)})\log D_s]
=t^2\operatorname{Tr}(D\log D\, K^\dagger K)+o(t^2)
$$

by cyclicity and the relation for $M_2+M_2^\dagger$. These are the rotation terms, since the source's own entropy uses its own diagonal blocks.

The unrotated large-block term is $D_{\rm gen}(D_r\Vert D_s)+\operatorname{Tr}(D_r-D_s)$. Trace one of both normalized forms gives the exact identity $\operatorname{Tr}(D_r-D_s)=t^2\operatorname{Tr}(F_s-F_r)$, which combines with the unrotated small-block term to give $t^2 D_{\rm gen}(F_r\Vert F_s)$. The divergence $D_{\rm gen}(X\Vert Y)$ is the Taylor remainder of $\operatorname{Tr}X\log X$ after the linear term at $Y$. Its Hessian at $D$ in direction $Z$ is $\operatorname{Tr}[Z\,\mathcal L_D(Z)]$, with

$$
\mathcal L_D(Z)=\int_0^\infty(D+sI)^{-1}Z(D+sI)^{-1}\,ds.
$$

The fixed positive spectral floor near $D$ justifies differentiation by the integrable resolvent bound and makes the Hessian continuous. Hence $D_{\rm gen}(D_r\Vert D_s)=t^2\operatorname{Tr}[Z\,\mathcal L_D(Z)]/2+o(t^2)$. Altogether the joint expansion is

$$
\begin{aligned}
D(\rho_\varepsilon\Vert\sigma_\varepsilon)
={}&t^2L\operatorname{Tr}(KDK^\dagger)
+t^2\big\{\tfrac12\operatorname{Tr}[Z\,\mathcal L_D(Z)]
 +D_{\rm gen}(F'\Vert F)\\
&\hspace{5.2em}+\operatorname{Tr}(D\log D\,K^\dagger K)
 -\operatorname{Tr}(KDK^\dagger\log F)\big\}+o(t^2).
\end{aligned}
$$

Applying the same calculation to the true normalized marginals gives the scalar blocks $D=1$, $F=1$, $F'=f'$, zero drift and $K=c$. Both bounded rotation terms vanish. Thus $D(Q_\varepsilon\Vert P_\varepsilon)=t^2|c|^2L+t^2D_{\rm gen}(f'\Vert 1)+o(t^2)$. Expanding the square in (23.3) uses $\operatorname{Tr}(B_E'-B_E)=c$ and $\operatorname{Tr}D=1$. At cancellation $K=cI$, so the two bounded joint rotation terms combine to $|c|^2\gamma$ in (23.4).

For the square root let $G_t=\sqrt{\sigma_\varepsilon}(P_\varepsilon^{-1/2}\otimes I_E)=\sqrt{H_t}\operatorname{diag}(t^{-1}I_E,I_E)$, where normalization cancels exactly. In the reference spectral basis the root has small block $t\sqrt F+O(t^2)$ and large block $\sqrt D+O(t^2)$ before restoring the original coordinates. Rotating back gives

$$
G_t=\begin{pmatrix}
\sqrt F+O(t)&t B_ED^{-1/2}+O(t^2)\\
D^{-1/2} B_E^\dagger+O(t)&\sqrt D+O(t^2)
\end{pmatrix}.
\tag{23.7}
$$

In particular the upper-right block before column scaling has leading term $t B_ED^{-1}\sqrt D$. Multiplying $G_t(Q_\varepsilon\otimes I_E)G_t^\dagger$ by blocks, the order-$t$ upper-right terms are $tB_E+tc\sqrt F\sqrt D$. The order-$t$ lower-right terms are $tcD^{-1/2}B_E^\dagger\sqrt D+t\bar c\sqrt D B_ED^{-1/2}$. The upper-left block is $O(t^2)$ and the lower-right constant is $D$. Subtraction gives (23.5), including at $\eta>0$.

On cancellation put $x=f'$. The trace-zero condition on $B_E$ gives $\operatorname{Tr}F'=x-k$ and $\operatorname{Tr}F=1-k$, so $x>k$. The middle difference in (23.4) splits as

$$
\begin{aligned}
D_{\rm gen}(F'\Vert F)-D_{\rm gen}(x\Vert 1)
={}&(x-k)D\big(F'/(x-k)\,\Vert\,F/(1-k)\big)\\
 &+(x-k)\log((x-k)/(1-k))-x\log x .
\end{aligned}
$$

The normalized divergence is nonnegative and is zero exactly at equal normalized blocks by strict convexity of the trace entropy, whose Hessian above is positive definite. For $k=0$ the scalar difference is identically zero. For $k>0$ its derivative $\log((x-k)/((1-k)x))$ has the sign of $x-1$, so its unique minimum is zero at $x=1$.

For positivity of the shape gap, use eigenvalues $d_i,f_j$ of $D,F$ and their eigenbases $u_i,v_j$. The weights $d_i|\langle u_i,v_j\rangle|^2$ sum to one, and the weighted means of $\sqrt{f_j/d_i}$ and $-\log(f_j/d_i)$ are $\alpha=\operatorname{Tr}\sqrt D\sqrt F$ and $\gamma$. Jensen gives $\gamma\ge-2\log\alpha$. Cauchy–Schwarz gives $\alpha\le\sqrt{1-k}\le1$, with equality at $1$ exactly at the product shape. Thus $\gamma>h>0$ on the nonproduct branch. Now $g=0$ there forces $Z=0$ by the positive Hessian and $c=0$ by $\gamma>0$. Equality in the middle difference gives $F'=F$ at $k>0$, or $F'=aF$ at $k=0$. In the latter case each retained block has the same conditional environment density in source and reference. The source changes the retained weights to $(at^2,1)/(1+at^2)$. The ordinary Petz map reweights the reference blocks by those weights, and joint and retained relative entropies both equal the divergence of the two weight distributions.

To bound the positive-loss score, write a Hermitian contraction as $W=\begin{pmatrix}U&V\\V^\dagger&T\end{pmatrix}$ and put

$$
\delta_W=\operatorname{Tr}[(D-\sqrt D\sqrt F)V]-\operatorname{Tr}[\sqrt D B_ED^{-1/2}T].
$$

By cyclicity this is the trace of the product of the row $(\sqrt D-\sqrt F,-B_ED^{-1/2})$ with the column $\binom{V}{T}\sqrt D$. Their squared Hilbert–Schmidt norms are respectively $h$, using $\operatorname{Tr}F=1-k$, and $\operatorname{Tr}D(V^\dagger V+T^2)\le1$, by $W^2\le I$. Hence $|\delta_W|^2\le h$. On cancellation (23.5) gives $\operatorname{Tr}(W\mathcal R_1)=\operatorname{Tr}(TZ)+2\operatorname{Re}(\bar c\,\delta_W)$. The bound $|\operatorname{Tr}(TZ)|^2\le\operatorname{Tr}[Z\,\mathcal L_D(Z)]$ follows from the BKM Cauchy–Schwarz inequality applied to $T-\operatorname{Tr}(DT)I$ and $Z$. In detail, the inverse of $\mathcal L_D$ is the logarithmic mean map $\Omega_D(Y)=\int_0^1D^sYD^{1-s}\,ds$ by their eigenbasis multipliers. The squared norm of the centered $T$ in $\Omega_D$ is at most $\operatorname{Tr}(DT^2)-(\operatorname{Tr}DT)^2\le1$ by the arithmetic-mean bound on the logarithmic mean. Centering leaves the pairing with $Z$ unchanged. With $g_Z=\operatorname{Tr}[Z\,\mathcal L_D(Z)]/2$ and $g_c=|c|^2\gamma$, trace norm duality and scalar Cauchy–Schwarz now give

$$
\|\mathcal R_1\|_1\le \sqrt{2g_Z}+\sqrt{(4h/\gamma)g_c}
\le\sqrt{(2+4h/\gamma)\,g}.
$$

For $\eta>0$, (23.3) and (23.5) give the vanishing score. For $\eta=0$ and $g>0$, (23.4) and (23.5) give the limit (23.6). In both cases positivity and the finite-$\varepsilon$ strict bound follow for sufficiently small $\varepsilon$. At the product shape $\sigma_\varepsilon=P_\varepsilon\otimes D$, the Petz output is $Q_\varepsilon\otimes D$ and the defect is exactly $D(\rho_\varepsilon\Vert Q_\varepsilon\otimes D)$ by the tensor-product logarithm. Measuring the positive spectral part of the difference reduces this relative entropy by data processing to binary relative entropy. Its second derivative in the first probability $p$ is $1/[p(1-p)]\ge4$, while the difference of the measured probabilities is half the full trace norm. This gives the bound $2$. On cancellation at the product shape, (23.4) gives $g=0$ exactly when $Z=0$ and $F'=f'D$, in which case $\rho_\varepsilon=Q_\varepsilon\otimes D$ and recovery is exact.


### 23.3 Tangent dual limit

**Theorem 23.2 (Uniform tangent limit along a fixed reference shape).** For the reference (23.1), let $\Omega_J(Y)=\int_0^1J^sYJ^{1-s}\,ds$ for $J>0$. On Hermitian matrices use the real trace pairing and define the conditional BKM Hessian and its recovery dual by

$$
\mathcal H_\sigma=\Omega_\sigma^{-1}-N^\dagger\Omega_{P_\varepsilon}^{-1}N,\qquad
\Xi_{\sigma_\varepsilon}(W)=\sup_{X=X^\dagger}\left\{2\langle W,X-R_\sigma(NX)\rangle-\langle X,\mathcal H_\sigma X\rangle\right\}.
$$

Here $N^\dagger$ lifts the retained matrix by tensoring with $I_E$. For $W=\begin{pmatrix}U&V\\V^\dagger&T\end{pmatrix}$ use the same $\delta_W$ as in §23.2 and set $v_D(T)=\operatorname{Tr}[T\Omega_D(T)]-(\operatorname{Tr}DT)^2$. For a fixed nonproduct reference shape,

$$
\Xi_{\sigma_\varepsilon}(W)=v_D(T)+\frac{2|\delta_W|^2}{\gamma}
     +O\!\left(\frac{\|W\|_\infty^2}{L}\right).
\tag{23.8}
$$

The estimate holds for all Hermitian $W$ below a reference-shape-dependent $\varepsilon_0>0$, with one implicit constant for all $W$. In particular, for $\xi(\sigma_\varepsilon)=\sup_{W=W^\dagger,\,\|W\|_\infty\le1}\Xi_{\sigma_\varepsilon}(W)$,

$$
\lim_{\varepsilon\downarrow0}\xi(\sigma_\varepsilon)
=\max_{W=W^\dagger,\,\|W\|_\infty\le1}
   \left(v_D(T)+2|\delta_W|^2/\gamma\right)
\le 1+\frac{2h}{\gamma}<3.
\tag{23.9}
$$

At the product shape, $\Xi_{\sigma_\varepsilon}(W)\le\|W\|_\infty^2$ and the limit is $v_D(T)$ with the same order of error.

Proof. Write $M=\Omega_{P_\varepsilon}$, $C_t=M-N\Omega_\sigma N^\dagger$, $r=R_\sigma^\dagger W$, $b=N\Omega_\sigma W$ and $d=b-Mr$. The Hessian is positive semidefinite by the expansion of data processing at $\sigma_\varepsilon$. The pairing may use all Hermitian directions since $\mathcal H_\sigma\sigma=0$ and $R_\sigma(N\sigma)=\sigma$, so subtracting $(\operatorname{Tr}X)\sigma$ has no effect. Also $C_t I=0$ and $\operatorname{Tr}d=0$. When $C_t v=d$, substitution gives $\mathcal H_\sigma\Omega_\sigma(W+N^\dagger v)=W-N^\dagger r$. Completing the square and using $b-(M-C_t)r=d+C_t r$ yields

$$
\Xi_{\sigma_\varepsilon}(W)=\langle W,\Omega_\sigma W\rangle-\langle r,Mr\rangle+\langle d,v\rangle .
\tag{23.10}
$$

Use the analytic reference diagonalizer from §23.2 and write $N_0=B_ED^{-1}$. Conjugation by $\operatorname{diag}(-I,I)$ exchanges $H_t$ and $H_{-t}$, so the graph is odd and the diagonal spectral blocks of $H_t$ are $t^2F_t,D_t$ with $F_t=F+O(t^2)$ and $D_t=D+O(t^2)$. The diagonalizer has diagonal blocks $I+O(t^2)$ and off-diagonal blocks $tN_0+O(t^3),-tN_0^\dagger+O(t^3)$. The diagonal sectors of $\Omega_{H_t}$ act by $t^2\Omega_{F_t}$ and $\Omega_{D_t}$. If $\mathscr L_A,\mathscr R_A$ denote left and right multiplication by $A$, the upper mixed sector acts by

$$
\begin{aligned}
\Lambda_t(Y)
&=(LI+\mathscr R_{\log D_t}-\mathscr L_{\log F_t})^{-1}
       (\mathscr R_{D_t}-t^2\mathscr L_{F_t})(Y)\\
&=\frac{YD}{L}+\frac{(\log F)YD-YD\log D}{L^2}
  +O(\|Y\|_2/L^3).
\end{aligned}
\tag{23.11}
$$

The first line follows from the scalar logarithmic mean in eigenbases of the two blocks. The logs are uniformly bounded and have $O(t^2)$ errors by analytic matrix functional calculus on the fixed positive spectral intervals. Expanding the inverse in $1/L$ gives the second line, absorbing $O(t^2\|Y\|_2/L)$.

Write $e=E_{00}$ and $X_z=\begin{pmatrix}0&z\\\bar z&0\end{pmatrix}$ on $B$. After lifting and rotating, their $(00,01,11)$ blocks are

$$
\begin{aligned}
e &: (I+O(t^2),\ tN_0+O(t^3),\ t^2N_0^\dagger N_0+O(t^4)),\\
X_z &: (-tJ_z+O(t^3|z|),\ zI+O(t^2|z|),\ tJ_z+O(t^3|z|)),
\qquad J_z=zN_0^\dagger+\bar z N_0 .
\end{aligned}
$$

Remove the common normalization of the logarithmic means by multiplying all pairings by $1+t^2$. The retained $e,e$ contribution is $t^2$, the joint small-block contribution $t^2\operatorname{Tr}F+O(t^4)$, and the joint mixed contribution $2t^2 k/L+O(t^2/L^2)$ since $\operatorname{Tr}(N_0^\dagger N_0 D)=k$. The joint large-block contribution is $O(t^4)$. For the $e,X_z$ entry the potential term of order $t/L$ is $-2t\operatorname{Re}(z\operatorname{Tr}B_E^\dagger)/L=0$, and both rotated diagonal sectors are $O(t^3|z|)$. For $X_z,X_w$ the retained multiplier is $(1-t^2)/L$, while the mixed-sector trace of $\Lambda_t(I)$ is $1/L-\gamma/L^2+O(L^{-3})$. The two rotated diagonal sectors together are $O(t^2|zw|)$. Thus

$$
\begin{aligned}
(1+t^2)\langle e,C_t e\rangle
   &=t^2[k-2k/L+O(L^{-2}+t^2)],\\
(1+t^2)\langle e,C_t X_z\rangle
   &=O((t/L^2+t^3)|z|),\\
(1+t^2)\langle X_z,C_t X_w\rangle
   &=2\gamma L^{-2}\operatorname{Re}(\bar z w)
       +O((L^{-3}+t^2)|zw|).
\end{aligned}
\tag{23.12}
$$

By (23.7), $r=N(G_t^\dagger W G_t)$ has $r_{11}=\operatorname{Tr}DT+O(t\|W\|_\infty)$ and
$r_{01}=\operatorname{Tr}(\sqrt D\sqrt F\,V)+\operatorname{Tr}(\sqrt D B_E D^{-1/2}T)+O(t\|W\|_\infty)$, with $\|r\|_\infty=O(\|W\|_\infty)$. For $b=N\Omega_\sigma W$, rotation changes the blocks of $W$ by $O(t\|W\|_\infty)$. In the two pairings with $e,X_z$ the leading mixed contributions after removing normalization are $2t\operatorname{Re}\operatorname{Tr}(B_E^\dagger V)/L$ and $2\operatorname{Re}(\bar z\operatorname{Tr}(DV))/L$ by (23.11). The rotated diagonal contributions are $O(t^2\|W\|_\infty)$ and $O(t|z|\|W\|_\infty)$ respectively. Subtracting the retained mean of $r$ gives

$$
(1+t^2)\langle e,d\rangle=O((t/L+t^2)\|W\|_\infty),\qquad
(1+t^2)\langle X_z,d\rangle
=\frac{2}{L}\operatorname{Re}(\bar z\,\delta_W)
  +O((L^{-2}+t)|z|\|W\|_\infty).
\tag{23.13}
$$

The first two terms of (23.10) equal $v_D(T)+O(\|W\|_\infty^2/L)$. Indeed the joint large sector gives $\operatorname{Tr}[T\Omega_D(T)]$ up to $O(t\|W\|_\infty^2)$, with other sectors bounded by $O((L^{-1}+t^2)\|W\|_\infty^2)$. The retained large entry gives $(\operatorname{Tr}DT)^2$ up to the same total order by (23.7) and the retained multipliers.

Modulo the identity use the basis $e,X_{1/\sqrt 2},X_{i/\sqrt 2}$ and let $\widehat C,\widehat d$ be the matrix and covector of the pairings. With $S=\operatorname{diag}(t,L^{-1},L^{-1})$, (23.12)–(23.13) give

$$
S^{-1}\widehat C S^{-1}=\operatorname{diag}(k,\gamma,\gamma)+O(L^{-1}),\qquad
S^{-1}\widehat d=(0,\sqrt 2\operatorname{Re}\delta_W,\sqrt 2\operatorname{Im}\delta_W)^{\mathsf T}
+O(\|W\|_\infty/L).
$$

For $k>0$ the scaled matrix has an inverse with $O(L^{-1})$ error from the inverse of the displayed limit, by the inverse identity and its fixed spectral floor. For $k=0$ the reference is exactly block diagonal, $C_t e=0$, and $\langle e,d\rangle=0$ since $b_{00}=(P_\varepsilon)_{00}\operatorname{Tr}(AU)$ and $r_{00}=\operatorname{Tr}(AU)$. Delete this null coordinate and invert the two coherence coordinates. Thus $C_t v=d$ is solvable in both nonproduct cases, and $\langle d,v\rangle=2|\delta_W|^2/\gamma+O(\|W\|_\infty^2/L)$. The contraction bounds $v_D(T)\le1$, $|\delta_W|^2\le h$ proved in §23.2, together with uniformity and compactness, give (23.9). For a product reference the tensor factors give $C_t=d=0$ exactly. Equation (23.10) then gives the same variance limit from its first two terms, and $\langle W,\Omega_\sigma W\rangle\le\operatorname{Tr}(\sigma W^2)$ gives the pointwise product bound.

The dual $\Xi$ uses the Hessian quadratic form. The squared score $S_\varepsilon$ in Theorem 23.1 uses the full forward entropy defect. At a fixed reference the infinitesimal comparison with the physical squared score uses the factor $2$ from the entropy expansion in Theorem 4.1. The finite-pair bound (23.6) follows from the actual block trace and residual expansions.

### 23.4 Sources and range

The explicit tangent limit was proposed in the Chrono ChatGPT Pro broker observation `worth.result.json` (29 November 2026). An independent Codex audit checked the trace-zero cancellation, the order of the Petz square-root factors and the uniform tangent remainder in `boundary-shape-audit.txt`, §§1–5. The revised finite-loss continuation is from `finite-boundary-shape.txt`, §§1–5, including the normalized block trace calculation and both zero-coefficient cases. These three records are in `research/crossdomain-open-anchor-01a1da1d/petz-qubit-tangent-four-by-four-20261129/`. The pre-existing faithful tangent comparison is Note 2.2. The ordinary Petz formula is as in Definition 2.1. [Petz, *Sufficiency of channels over von Neumann algebras*, QJM 39 (1988), 97–108](https://doi.org/10.1093/qmath/39.1.97) · [Lindblad, *Completely positive maps and entropy inequalities*, CMP 40 (1975), 147–151](https://doi.org/10.1007/BF01609396)

The new results are ordinary proofs. The reference and source shapes, including the environment dimension, are held fixed as $\varepsilon\downarrow0$. The threshold and errors can depend on the fixed data, including their spectral floors and the positive coefficients used in the quotient. Open Problem 8.1 for unrestricted finite-loss pairs remains outstanding.

## 追加锚（本行以下为增补区）

## 24. Physical Helstrom density and sharp Bayes risk loss

This section identifies the conditional resolvent measure of §§21–22 by the optimal binary tests of the actual pair. It uses natural logarithms and the full trace norm. Let $\rho,\sigma$ be finite-dimensional densities with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$, and let $\mathcal N$ be a finite CPTP map. Write $Q=\mathcal N(\rho)$, $P=\mathcal N(\sigma)$ and $\Delta=D(\rho\Vert\sigma)-D(Q\Vert P)$. There is a finite $\beta\ge1$ with $\rho\le\beta\sigma$, since $\sigma$ is positive definite on its support. Then $Q\le\beta P$, so both relative entropies are finite. For Hermitian $X$ write $X_+$ for its positive part and $X_-=(-X)_+$ for its negative part.

### 24.1 Identification of the physical measure

**Theorem 24.1 (Helstrom density of the conditional resolvent measure).** For $u\ge0$ define

$$
H(u)=\operatorname{Tr}(\rho-u\sigma)_+-\operatorname{Tr}(Q-uP)_+
    =\tfrac12\bigl(\|\rho-u\sigma\|_1-\|Q-uP\|_1\bigr).
$$

For a partial trace $\mathcal N=\operatorname{Tr}_E$ let $\nu$ be the unnormalized physical spectral measure of §21, with $\lambda(du)=u^{-1}\nu(du)$ on $u>0$ and $\lambda(\{0\})=0$ as in §22. For general $\mathcal N$ take these measures from a Stinespring isometry followed by the partial trace. In either case $H$ is continuous, nonnegative and zero on $[\beta,\infty)$. The measures and their total entropy mass satisfy

$$
d\nu(u)=H(u)\,du,\qquad
d\lambda(u)=\frac{H(u)}{u}\,du\quad(u>0),\qquad
\nu(\{0\})=0,\qquad
\Delta=\int_0^\infty \frac{H(u)}{u}\,du .
\tag{24.1}
$$

In particular, the physical measures are independent of the dilation. This includes rank loss and singular reference states under the stated support condition. The normalization $\mu=\nu/J$ of §21 uses $J=\nu([0,\beta])$ and is defined when $J>0$.

Proof. Both Hermitian operands have trace $1-u$. Since $2\operatorname{Tr}X_+=\|X\|_1+\operatorname{Tr}X$, the norm formula follows. The effect variational formula $\operatorname{Tr}X_+=\max_{0\le F\le I}\operatorname{Tr}(FX)$ follows by choosing the positive spectral projection of $X$. The adjoint of $\mathcal N$ is positive and unital and hence takes each output effect to an input effect. This proves $H\ge0$. The norm formula gives continuity. The order bounds by $\beta$ give vanishing on $[\beta,\infty)$. Extend $H$ to $u\le0$ by the same positive-part difference. Both operands are then positive with the same trace, so $H(u)=0$ there.

For a density pair $(X,Y)$ with $\operatorname{supp}X\subseteq\operatorname{supp}Y$, compress to $\operatorname{supp}Y$. This preserves the positive-part traces and relative entropy and makes $Y$ positive definite. The finite-dimensional affine-pencil formula of Péter E. Frenkel (arXiv:2208.12194v4, Theorem 6) expresses $D(X\Vert Y)$ as the integral of $\operatorname{Tr}((1-s)X+sY)_-$ against $ds/(|s|(s-1)^2)$. The affine trace correction is zero for densities. The pencil is positive on $[0,1]$. On the two outer intervals, put $s=u/(u-1)$. Then $(1-s)X+sY=(1-s)(X-uY)$, with $1-s>0$ for $0<u<1$ and $1-s<0$ for $u>1$. The weight, Jacobian and scalar from the negative part satisfy $|ds/du|\,|1-s|/(|s|(s-1)^2)=1/u$. Writing $f_{X,Y}(u)=\operatorname{Tr}(X-uY)_+$ gives Frenkel's formula in the forward-profile form

$$
D(X\Vert Y)
=\int_0^1\frac{f_{X,Y}(u)-(1-u)}{u}\,du
 +\int_1^\infty\frac{f_{X,Y}(u)}{u}\,du .
\tag{24.2}
$$

The first numerator is $\operatorname{Tr}(X-uY)_-$ since the trace is $1-u$. It is at most $u$ by the effect variational formula applied to $uY-X$. The second integral has bounded support by $X\le\beta_{X,Y}Y$ for some finite $\beta_{X,Y}$. Thus subtracting the two finite formulas for $(\rho,\sigma)$ and $(Q,P)$ cancels the trace terms and yields the entropy identity of (24.1).

Put $\rho_t=(1-t)\sigma+t\rho$, $Q_t=(1-t)P+tQ$ and $\Delta(t)=D(\rho_t\Vert\sigma)-D(Q_t\Vert P)$ for $0<t<1$. The Helstrom profile difference for this experiment is $H_t(y)=tH((y-1+t)/t)$ by homogeneity of the positive part. Apply (24.2) to this experiment and change variables $y=1-t+tu$. The portion with $u\le0$ vanishes, and

$$
\frac{\Delta(t)}{t^2}=\int_0^\infty\frac{H(u)}{1-t+tu}\,du .
\tag{24.3}
$$

For the physical partial trace on $E\otimes B$, let $\Pi_P$ be the retained reference support projection. The projection $W=I_E\otimes(I_B-\Pi_P)$ has $\operatorname{Tr}(W\sigma)=\operatorname{Tr}((I_B-\Pi_P)P)=0$. This trace equals $\|W\sqrt{\sigma}\|_{\rm HS}^2$, so $S=\operatorname{supp}\sigma$ lies in $E\otimes\operatorname{supp}P$. The same corner contains $\operatorname{supp}\rho\subseteq S$. Restrict the retained space to $\operatorname{supp}P$, where $P>0$, and take the joint space to be the entire corner $E\otimes\operatorname{supp}P$. The channel there is still the literal partial trace over $E$. In fact, if $j$ is the inclusion of $\operatorname{supp}P$ into $B$, then

$$
\operatorname{Tr}_E\!\big((I_E\otimes j)X(I_E\otimes j^\dagger)\big)
=j\,(\operatorname{Tr}_E X)\,j^\dagger
$$
for every operator $X$ on the corner.

Write $K=\rho-\sigma$ and work on the right-supported Hilbert–Schmidt space $\mathcal X_S=\{M:M=M\Pi_S\}$ of operators on this corner, where $\Pi_S$ projects onto $S$. Use $L_A(M)=AM$ and $\mathsf R_A(M)=MA$ for left and right multiplication. Left multiplications preserve $\mathcal X_S$, and so do right multiplications by the supported joint matrices. For $v\ge0$ put

$$
\begin{aligned}
A_v&=L_{I_E\otimes P}+v\mathsf R_\sigma,
& C_v&=L_{I_E\otimes(Q-P)}+v\mathsf R_K,\\
y_v&=A_v^{-1}\sigma,
& b_v&=K-C_v y_v,\\
U_v&=I+A_v^{-1/2}C_v A_v^{-1/2},
& z_v&=A_v^{-1/2}b_v.
\end{aligned}
$$

The joint bound $-\sigma\le K\le(\beta-1)\sigma$ and its partial trace imply $-A_v\le C_v\le(\beta-1)A_v$. Thus $A_v>0$, $0\le U_v\le\beta I$, and $A_v+tC_v\ge(1-t)A_v$ for $0\le t<1$.

For a density $X$ supported and positive definite on $S$, define $\mathcal F(X)=\operatorname{Tr}(X\log X)-\operatorname{Tr}((\mathcal N X)\log(\mathcal N X))$ and $Y=I_E\otimes(\mathcal N X)$. Here $Y$ is positive definite on the joint corner, since $X\ge c_X\sigma$ for some $c_X>0$ and $\mathcal N X\ge c_X P$. Choose orthonormal eigenvectors $|x_j\rangle$ of $X$ on $S$ and $|y_i\rangle$ of $Y$ on the corner, with respective positive eigenvalues $x_j,y_i$. The matrix units $|y_i\rangle\langle x_j|$ form an orthonormal basis of $\mathcal X_S$ and jointly diagonalize $L_Y$ and $\mathsf R_X$ with eigenvalues $y_i$ and $x_j$. The component of $X$ in this basis is $x_j\langle y_i|x_j\rangle$. Inserting $\sum_i|\langle y_i|x_j\rangle|^2=1$ into the trace term gives the integral

$$
\begin{aligned}
&\int_0^\infty
\left(\langle X,(L_Y+v\mathsf R_X)^{-1}X\rangle_{\rm HS}
       -\frac{\operatorname{Tr}X}{1+v}\right)\,dv\\
&\qquad=\sum_{i,j}|\langle y_i|x_j\rangle|^2
       \int_0^\infty\left(\frac{x_j^2}{y_i+v x_j}
                                -\frac{x_j}{1+v}\right)\,dv\\
&\qquad=\sum_{i,j}|\langle y_i|x_j\rangle|^2 x_j(\log x_j-\log y_i)
       =\mathcal F(X).
\end{aligned}
$$

Each scalar integrand is bounded at zero and $O(v^{-2})$ at infinity. Its primitive is $x_j[\log(v+y_i/x_j)-\log(1+v)]$, which tends to zero at infinity. The last equality uses $\log Y=I_E\otimes\log(\mathcal N X)$ and the defining trace pairing of the partial trace.

Apply this integral with $X=\rho_t=\sigma+tK$ for $0\le t<1$, so that $L_Y+v\mathsf R_X=A_v+tC_v$. Denote its integrand by $G_v(t)$. The decomposition $\rho_t=(A_v+tC_v)y_v+t b_v$ gives, by expanding the quadratic form,

$$
\begin{aligned}
G_v(t)&=G_v(0)+t\,\alpha_v
 +t^2\langle z_v,[(1-t)I+tU_v]^{-1}z_v\rangle_{\rm HS},\\
\alpha_v&=\langle y_v,C_v y_v\rangle_{\rm HS}
  +2\operatorname{Re}\langle y_v,b_v\rangle_{\rm HS}
  -\frac{\operatorname{Tr}K}{1+v}.
\end{aligned}
$$

The quadratic term follows by factoring $A_v+tC_v=A_v^{1/2}[(1-t)I+tU_v]A_v^{1/2}$. Near zero $y_v,b_v,z_v$ are bounded because $A_v\ge L_{I_E\otimes P}>0$. At infinity $\mathsf R_\sigma$ is positive definite on $\mathcal X_S$ and $\mathsf R_\sigma^{-1}\sigma=\Pi_S$. Expanding $(\mathsf R_\sigma+v^{-1}L_{I_E\otimes P})^{-1}$ for large $v$ gives $y_v=\Pi_S/v+O(v^{-2})$. Consequently $C_v y_v=K+O(v^{-1})$ since $\Pi_S K=K$, so $b_v=O(v^{-1})$. The order $A_v\ge v\mathsf R_\sigma$ gives $\|A_v^{-1/2}\|=O(v^{-1/2})$ and $z_v=O(v^{-3/2})$.

In particular $\int_0^\infty\|z_v\|_{\rm HS}^2\,dv<\infty$. The inverse in the remainder is bounded in norm by $(1-t)^{-1}$, so the remainder is integrable at every interior $t$ and its integral is $O(t^2)$ near zero. At any single fixed $t_*\in(0,1)$, both $G_v(t_*)$ and $G_v(0)$ are integrable by the scalar calculation. Subtracting these terms and the integrable remainder in the expansion at $t_*$ gives integrability of $\alpha_v$. Integrating the expansion and differentiating at zero now identifies $\int_0^\infty\alpha_v\,dv$ with $D\mathcal F(\sigma)[K]$. Differentiating the trace entropy on the fixed positive supports gives

$$
D\mathcal F(\sigma)[K]
=\operatorname{Tr}(K\log\sigma)-\operatorname{Tr}((\mathcal N K)\log P),
$$

where the identity contributions cancel by trace preservation. Substitution into the Bregman difference $\mathcal F(\rho_t)-\mathcal F(\sigma)-tD\mathcal F(\sigma)[K]$ gives $D(\rho_t\Vert\sigma)-D(Q_t\Vert P)=\Delta(t)$ by expanding the two relative entropies. This proves the physical transform (21.3) directly on $\mathcal X_S$ for every $0<t<1$.

The maps $v\mapsto U_v,z_v$ are norm continuous, so $v\mapsto\langle z_v,\varphi(U_v)z_v\rangle_{\rm HS}$ is continuous for continuous $\varphi$ on $[0,\beta]$ by continuous spectral calculus. The bounded real Borel functions for which this pairing is measurable form a vector space closed under bounded monotone pointwise limits by the spectral theorem. The functional monotone class theorem extends measurability from the algebra of continuous functions to all bounded Borel functions. In particular, integrating $\langle z_v,\mathbf1_M(U_v)z_v\rangle_{\rm HS}$ defines $\nu(M)$ for each Borel $M\subseteq[0,\beta]$. Monotone convergence gives countable additivity, and the total mass is $\int_0^\infty\|z_v\|_{\rm HS}^2\,dv$. Thus $\nu$ is the finite positive integrated spectral measure, with

$$
\int\varphi(u)\,d\nu(u)=
\int_0^\infty\langle z_v,\varphi(U_v)z_v\rangle_{\rm HS}\,dv
$$

for bounded Borel $\varphi$ by simple function approximation. The resolvent remainder just derived is therefore $\Delta(t)/t^2=\int(1-t+tu)^{-1}\,d\nu(u)$, including when $J=0$.

The finite measures $\nu$ and $H(u)\,du$ therefore have equal transforms for $0<t<1$. For $|t|<1/\max(1,\beta)$ the geometric series of $(1-t+tu)^{-1}$ in $t(1-u)$ converges uniformly on $[0,\beta]$. Uniqueness of the power series coefficients gives equality of the integrals of every $(1-u)^k$. These polynomials span the polynomials in $u$. Uniform polynomial approximation on $[0,\beta]$ yields equality of the integrals of every continuous function, which identifies the two Borel measures. This proves the density, excludes an atom at zero, and gives the formula for $\lambda$. If $J=0$, continuity and nonnegativity give $H\equiv0$ and $\Delta=0$. Conversely the entropy identity and continuity give $H\equiv0$ when $\Delta=0$.

For a Stinespring isometry $V$ write $\mathcal N(X)=\operatorname{Tr}_E(VXV^\dagger)$. Isometric conjugation preserves the nonzero spectrum of each Hermitian operand and the relative entropy on the fixed reference support. The joint pair $(V\rho V^\dagger,V\sigma V^\dagger)$ and its retained pair satisfy the hypotheses just proved. Their Helstrom difference is exactly $H$, so (24.1) identifies the same measures for every such isometry.

### 24.2 Sharp lower tails and the support slope

**Theorem 24.2 (Absolute and retained-dominated relative tails).** For every $\delta>0$ the supremum of $\lambda((0,\delta])$ over the supported finite pairs and channels of Theorem 24.1 equals

$$
\begin{cases}
\delta,&0<\delta\le1,\\
1+\log\delta,&\delta\ge1 .
\end{cases}
\tag{24.4}
$$

For a specified $0<m\le1$, the supremum of $\lambda((0,\delta])/\Delta$ over such pairs with $Q\ge mP$ and $\Delta>0$ equals $\min(1,\delta/m)$ at each $\delta>0$. This includes coherent joint pairs with equal retained marginals at $m=1$. Over unrestricted pairs the relative supremum is $1$ for every $\delta>0$, even with retained reference $P=I_2/2$. Even for faithful diagonal pairs with fixed joint reference $I_4/4$, all the entropy mass can lie in an interval shrinking to zero while the squared ordinary Petz score tends to zero.

Proof. Equal traces give the second expression

$$
H(u)=\operatorname{Tr}(u\sigma-\rho)_+-\operatorname{Tr}(uP-Q)_+ .
$$

The two expressions for $H$ and the effect formula give $0\le H(u)\le\min(1,u)$, since $\operatorname{Tr}(F\rho)\le1$ and $u\operatorname{Tr}(F\sigma)\le u$ for every effect. Integration of $\min(1,u)/u$ gives (24.4). For the sharp supremum use a two-level classical environment with scalar retained output and $\sigma=\operatorname{diag}(1-e,e)$, $\rho=\operatorname{diag}(0,1)$ for $0<e<1$. The exact gap is $(1-eu)_+-(1-u)_+$, with scalar positive parts. The tail equals $(1-e)\delta$ for $\delta\le1$. For $\delta\ge1$ and $e<1/\delta$, the density on $[1,\delta]$ is $1/u-e$, so the tail equals $1+\log\delta-e\delta$. In both ranges $e\downarrow0$ approaches the stated bound.

If $Q\ge mP$, taking traces gives $m\le1$. For $0<u\le m$ the retained negative-part term is zero and the density is $\operatorname{Tr}(\sigma-\rho/u)_+$. It is nondecreasing in $u$, since for each effect the pairing with $\sigma-\rho/u$ is nondecreasing. Its average on $(0,\delta]$ is at most its average on $(0,m]$ for $0<\delta\le m$. Hence

$$
\lambda((0,\delta])\le\frac{\delta}{m}\lambda((0,m])
\le\frac{\delta}{m}\Delta .
\tag{24.5}
$$

For $\delta\ge m$ use the total mass $\Delta$. To prove sharpness, take two classical retained flags with reference weights $(1/2,1/2)$ and source weights $(m/2,1-m/2)$. Given the first flag take the conditional environment laws $p=(\varepsilon,1-\varepsilon)$ in the reference and $q=(0,1)$ in the source, where $0<\varepsilon<1$. Given the second flag use $(1/2,1/2)$ in both. Forget the environment. The retained ratio on the two flags is $m$ and $2-m$, which gives $Q\ge mP$. The second flag contributes zero to $H(u)$ and to $\Delta$. The first flag contributes

$$
H(u)=\tfrac12\bigl[(m-(1-\varepsilon)u)_+-(m-u)_+\bigr],\qquad
\Delta=\frac m2\log\frac1{1-\varepsilon}.
$$

The defect follows by subtracting the relative entropy of the flag weights from the joint classical relative entropy. On $0<u\le m$ the density is $\varepsilon/2$. For $0<\delta\le m$ the ratio is $\delta\varepsilon/[m\log(1/(1-\varepsilon))]$, which tends to $\delta/m$ as $\varepsilon\downarrow0$. For $\delta\ge m$ the ratio is at least the ratio at $m$, whose limit is $1$.

Take $\varepsilon=1/2$ and let $m\downarrow0$ in the same physical family. The two positive parts vanish for $u\ge2m$, so $\lambda((0,2m])=\Delta=(m/2)\log 2$. For each fixed $\delta>0$ this gives relative mass $1$ as soon as $2m\le\delta$. The diagonal ordinary Petz map reconstructs the reference environment law conditioned on each flag with the actual source flag weights. The first flag has reconstructed weights $(m/4,m/4)$ and actual weights $(0,m/2)$. The second flag agrees exactly, so the full residual norm is $m/2$ and the squared score is $m/(2\log 2)$. This is a physical escape of normalized entropy mass as the retained lower domination constant tends to zero. The behavior of the tail under a positive lower bound on the squared Petz score remains a separate question.

The escape also occurs with a faithful source and fixed faithful joint reference. For $0<m\le1$ take the diagonal weights

$$
\sigma=I_4/4,\qquad
\rho=\operatorname{diag}\!\left(\frac m8,\frac{3m}8,\frac{2-m}4,\frac{2-m}4\right),
$$

and merge atoms $1,2$ and atoms $3,4$ into the two respective retained flags. This is a partial trace over two environment levels in the flag basis. Here $P=I_2/2$ and $Q=\operatorname{diag}(m/2,1-m/2)$. The second flag's conditional environment law is uniform in both states and its positive parts cancel. The first flag gives

$$
\begin{aligned}
H(u)
 &= (m/8-u/4)_++(3m/8-u/4)_+-(m/2-u/2)_+\\
 &=\begin{cases}
 (u-m/2)/4,&m/2\le u\le m,\\
 (3m/2-u)/4,&m\le u\le 3m/2,\\
 0,&\text{otherwise}.
 \end{cases}
\end{aligned}
$$

Thus the closed support of $H$ is $[m/2,3m/2]$. The conditional law on the first flag is $(1/4,3/4)$ in the source and $(1/2,1/2)$ in the reference, giving

$$
\Delta=\frac m2\left(\frac14\log\frac12+\frac34\log\frac32\right)
      =\frac m8\log\frac{27}{16}.
$$

The recovered weights on the first flag are $(m/4,m/4)$, so the two discrepancies have absolute value $m/8$ each and the full residual norm is $m/4$. Hence the squared score is $m/(2\log(27/16))$, which tends to zero as $m\downarrow0$. The interval contains all the entropy mass, so the relative supremum is $1$ for every fixed $\delta>0$ even within this faithful family.

**Proposition 24.3 (Exact lower-endpoint support slope).** Write $\Pi_X$ for the support projection of a positive matrix $X$. For every fixed pair of Theorem 24.1,

$$
\lim_{u\downarrow0}\frac{H(u)}{u}
=\lim_{\delta\downarrow0}\frac{\lambda((0,\delta])}{\delta}
=\operatorname{Tr}(P\Pi_Q)-\operatorname{Tr}(\sigma\Pi_\rho).
\tag{24.6}
$$

Proof. For densities $X,Y$ and $u>0$ the effect formula writes $\operatorname{Tr}(Y-X/u)_+$ as the maximum of $\operatorname{Tr}(FY)-\operatorname{Tr}(FX)/u$. The kernel projection $I-\Pi_X$ gives a lower bound of $\operatorname{Tr}(Y(I-\Pi_X))$. For the upper limit, choose a sequence $u\downarrow0$ along which the limsup is attained and a maximizing effect at each $u$. The optimum is nonnegative, so the maximizing effects satisfy $\operatorname{Tr}(FX)\le u\operatorname{Tr}(FY)\le u$. By compactness a subsequence converges to an effect $F_0$ with $\operatorname{Tr}(F_0X)=0$. Positivity gives $F_0^{1/2}X^{1/2}=0$, so $F_0\le I-\Pi_X$. Dropping the nonnegative penalty from the maximum along the subsequence bounds the limsup by $\operatorname{Tr}(F_0Y)\le\operatorname{Tr}(Y(I-\Pi_X))$. Subtract the limits for $(X,Y)=(\rho,\sigma)$ and $(Q,P)$ using the negative-part expression for $H$. The bounded density $H(u)/u$ has the same limit as its average on $(0,\delta]$. The difference in (24.6) is the retained minus joint reference acceptance of the source-support tests. Both tests have source acceptance one. This also gives the tail slope of Theorem 22.2 directly from binary tests.

### 24.3 Asymmetric tents and sharp fixed-prior Bayes risk

**Theorem 24.4 (Sharp fixed-prior Bayes risk loss).** Assign prior $\pi$ to $\rho$ and $1-\pi$ to $\sigma$. Let $\operatorname{BayesLoss}_\pi$ be the optimal error after $\mathcal N$ minus the optimal error before $\mathcal N$, with all binary effects allowed on each space. For $0<\pi<1$ set $u_0=(1-\pi)/\pi$ and $h=H(u_0)$. Then

$$
h^2\le\frac{\Delta}{2}\min(u_0,1),\qquad
\operatorname{BayesLoss}_\pi=\pi h
\le \sqrt{\frac{\pi\min(\pi,1-\pi)}{2}}\,\sqrt{\Delta}.
\tag{24.7}
$$

At $\pi=0,1$ the loss is zero. For every strictly intermediate prior the coefficient is the supremum of $\operatorname{BayesLoss}_\pi/\sqrt{\Delta}$ for $\Delta>0$, already over faithful classical pairs. The coefficient uniform in the prior is $1/\sqrt{8}$.

Proof. Write $f(u)=\operatorname{Tr}(\rho-u\sigma)_+$ and $g(u)=\operatorname{Tr}(Q-uP)_+$. Both are convex, nonincreasing and $1$-Lipschitz, as each is a maximum of affine functions with slopes in $[-1,0]$ by the effect formula. Suppose first that $h>0$. Take any subgradient $c$ of $f$ at $u_0$. Put $b=-c$ and $a=1-b$, so $a,b\ge0$ and $a+b=1$. The tangent to $f$ gives $f(u)\ge f(u_0)+c(u-u_0)$. On the left, $g(u)\le g(u_0)+(u_0-u)$ by the Lipschitz bound. On the right, $g(u)\le g(u_0)$ by monotonicity. Together with $H\ge0$ this gives the asymmetric tent

$$
H(u)\ \ge\
\begin{cases}
\max(0,h-a(u_0-u)),&0\le u\le u_0,\\
\max(0,h-b(u-u_0)),&u\ge u_0 .
\end{cases}
\tag{24.8}
$$

At zero $H(0)=0$, so $h\le a u_0$ and $a>0$. The compact support of $H$ forces $b>0$. Define $x=h/u_0$, $\ell=u_0-h/a\ge0$ and $r=u_0+h/b$. Integrating the two branches against $du/u$ gives

$$
\begin{aligned}
\int_{\ell}^{u_0}\frac{a(u-\ell)}u\,du
  &= h-a\ell\log(u_0/\ell),\\
\int_{u_0}^r\frac{b(r-u)}u\,du
  &= br\log(r/u_0)-h .
\end{aligned}
$$

At $\ell=0$ the product with $\ell$ is interpreted by continuity. Since $a\ell=u_0(a-x)$ and $br=u_0(b+x)$, their sum and (24.1) give

$$
\Delta\ge u_0 D\bigl((b+x,a-x)\Vert(b,a)\bigr)\ge 2h^2/u_0 .
\tag{24.9}
$$

The second inequality is binary Pinsker in natural logarithms. For reference probability $q\in(0,1)$ the binary relative entropy as a function of the first source probability $p$ vanishes with its first derivative at $p=q$ and has second derivative $1/(p(1-p))\ge4$. Integration gives $D((p,1-p)\Vert(q,1-q))\ge2(p-q)^2$, with the finite endpoint cases by continuity. In (24.9) one may take $b=\operatorname{Tr}(F\sigma)$ for any optimal input Helstrom effect $F$ at $u_0$, since the slope of its active affine function is a subgradient of $f$.

For the swapped hypotheses set

$$
H_{\rm rev}(s)=\operatorname{Tr}(\sigma-s\rho)_+-\operatorname{Tr}(P-sQ)_+
             =s H(1/s),\qquad s>0 .
$$

The second equality uses the negative-part expression for $H$. Substitution in (24.1) gives $\Delta=\int_0^\infty H_{\rm rev}(s)\,ds/s^2$. This identity uses the forward entropy defect and remains finite when a reverse relative entropy is infinite. At $s_0=1/u_0$ the height is $s_0 h$. Apply the subgradient argument of (24.8) to the two swapped profiles at $s_0$. Now let $c$ be the chosen subgradient of $s\mapsto\operatorname{Tr}(\sigma-s\rho)_+$, $b=-c$, and $a=1-b$. At zero the swapped gap vanishes, so $h\le a$ and $a>0$. If $h=a$, the left branch is $as$ on $[0,s_0]$ and would have infinite integral against $ds/s^2$. Hence $h<a$. The left endpoint is $L=s_0(1-h/a)>0$. When $b>0$ the right endpoint is $R=s_0(1+h/b)$. The weighted integrals of the two branches are

$$
\begin{aligned}
\int_L^{s_0}\frac{a(s-L)}{s^2}\,ds
  &=-a\log(1-h/a)-h,\\
\int_{s_0}^R\frac{b(R-s)}{s^2}\,ds
  &=h-b\log(1+h/b)\qquad (b>0).
\end{aligned}
$$

For $b=0$ the right branch is constant at $s_0h$ on $[s_0,\infty)$ and its integral is $h$. Thus in either case

$$
\Delta\ge -a\log(1-h/a)-b\log(1+h/b)
        = D\bigl((b,a)\Vert(b+h,a-h)\bigr)\ge2h^2 ,
\tag{24.10}
$$

where the term with prefactor $b$ is zero when $b=0$. The binary reference in (24.10) has positive entries for $h>0$, so the same Pinsker argument applies. The quadratic inequalities also hold when $h=0$. Combining them gives the first inequality in (24.7).

A test that chooses $\rho$ on effect $F$ has success probability $(1-\pi)+\operatorname{Tr}(F(\pi\rho-(1-\pi)\sigma))$. Maximization gives $(1-\pi)+\pi f(u_0)$ before the channel and $(1-\pi)+\pi g(u_0)$ after. Hence the error increase is $\pi h$. Substituting $u_0=(1-\pi)/\pi$ gives (24.7). At the extreme priors a constant decision has zero error.

To prove sharpness fix $0<\pi<1$, take $0<w<\min(1,1/u_0)$ and $0<\varepsilon<1/2$, and use the faithful classical laws

$$
\sigma=(w/2,w/2,1-w),\qquad
\rho=\bigl(u_0w(1/2+\varepsilon),u_0w(1/2-\varepsilon),1-u_0w\bigr).
$$

Merge the first two atoms, so $P=(w,1-w)$ and $Q=(u_0w,1-u_0w)$. At $u_0$ the input operand has entries $(u_0w\varepsilon,-u_0w\varepsilon,1-u_0)$ and the output operand has entries $(0,1-u_0)$. Thus $h=u_0w\varepsilon$. In the joint relative entropy the first two atoms contribute $u_0w\log u_0$ plus the relative entropy within the merged atom weighted by $u_0w$. The output relative entropy includes the same $u_0w\log u_0$ and the same term from the unmerged atom. Their difference is

$$
\begin{aligned}
\Delta
&=u_0w\bigl[(1/2+\varepsilon)\log(1+2\varepsilon)
           +(1/2-\varepsilon)\log(1-2\varepsilon)\bigr]\\
&=u_0w\bigl[2\varepsilon^2+O(\varepsilon^4)\bigr].
\end{aligned}
$$

The expansion follows from the logarithm Taylor series, with the odd terms canceling. At fixed $w$ the quotient $\pi h/\sqrt{\Delta}$ tends to $\pi\sqrt{u_0w/2}$ as $\varepsilon\downarrow0$. Taking $w\uparrow\min(1,1/u_0)$ gives the coefficient in (24.7). For a physical partial trace on two environment levels and two retained flags, split the unmerged atom into two equal parts in each state. This gives four positive joint weights in each state. Forgetting the environment merges the two atoms within each flag. The split leaves relative entropy and each positive-part trace unchanged by homogeneity, so the same sharp limit holds for faithful joint states on the whole tensor product. The maximum of $\pi\min(\pi,1-\pi)$ on $[0,1]$ is $1/4$ at $\pi=1/2$. At that prior the two-atom faithful example $\sigma=(1/2,1/2)$ and $\rho=(1/2+\varepsilon,1/2-\varepsilon)$ with scalar output already gives $\operatorname{BayesLoss}_{1/2}=\varepsilon/2$ and $\Delta=2\varepsilon^2+O(\varepsilon^4)$.

### 24.4 Environment compression and finite-copy testing

**Corollary 24.5 (Entropy mass removed by a marginal-preserving encoder).** Let a finite CPTP joint encoder $\Gamma$ satisfy $\mathcal N'\Gamma=\mathcal N$ for a retained channel $\mathcal N'$ on the encoded space. This includes an environment-local encoder followed by tracing out the encoded environment. Use primed states $\rho'=\Gamma(\rho)$ and $\sigma'=\Gamma(\sigma)$ and write $\Delta'$ and $\lambda'$ for their defect and entropy measure with retained channel $\mathcal N'$. Then $0\le H'(u)\le H(u)$ for all $u\ge0$ and $\lambda-\lambda'$ is the physical entropy measure for $\Gamma$ on $(\rho,\sigma)$. Its mass is

$$
d=\Delta-\Delta'
 =D(\rho\Vert\sigma)-D(\rho'\Vert\sigma').
$$

For the product encoder $\Gamma^{\otimes N}$ and any finite integer $N\ge1$, the corresponding entropy mass removed is exactly $Nd$. With a single binary label for the whole block and one prior $\pi$, the optimal collective Bayes errors satisfy

$$
\operatorname{BayesLoss}^{(N)}_\pi
\le\sqrt{\frac{\pi\min(\pi,1-\pi)}2\,Nd}.
\tag{24.11}
$$

For an arbitrary CPTP encoder of the block the same estimate uses its actual block entropy loss in place of $Nd$. For either type of encoder, if $\eta_N$ denotes the collective reverse deficiency in full trace norm, then $\operatorname{BayesLoss}^{(N)}_\pi\le \eta_N/2$.

Proof. The retained pair $(Q,P)$ is common. The difference $H-H'$ therefore equals $\operatorname{Tr}(\rho-u\sigma)_+-\operatorname{Tr}(\rho'-u\sigma')_+$, the nonnegative testing gap for $\Gamma$. Both input pairs are supported since $\rho'\le\beta\sigma'$. By (24.1), subtracting the densities gives the encoder's entropy measure and subtracting the defects cancels the retained relative entropy. The same argument applies to the product channels on the tensor-power states. Relative entropy is additive on tensor powers, by the tensor-product logarithm on the supports and trace normalization, so the mass difference is $Nd$. Applying (24.7) to the block encoder gives (24.11) with optimal collective tests. For the direct product channel $\mathcal N^{\otimes N}$ on the original pair, the same bound uses $N\Delta$ as its block entropy loss. Applying (24.7) directly to any collective encoder and the two block states gives the claim with that encoder's actual entropy loss. If the collective encoder preserves the retained channel via a factorization, the same density subtraction identifies the mass difference in that case as well.

For the deficiency, let $\rho_N=\rho^{\otimes N}$ and $\sigma_N=\sigma^{\otimes N}$, and write $\Gamma_N$ for the encoder. Define

$$
\eta_N=\inf_{\mathcal A\ {\rm CPTP}}\max\!\left\{
\|\rho_N-\mathcal A\Gamma_N(\rho_N)\|_1,\,
\|\sigma_N-\mathcal A\Gamma_N(\sigma_N)\|_1
\right\}.
$$

Pull back an optimal input effect and its complement through the adjoint of a single decoder $\mathcal A$. This gives a valid encoded test. The two state differences in the definition of $\eta_N$ are traceless Hermitian, so each effect pairing has absolute value at most half the corresponding full trace norm. The weighted sum of the two decision error changes is at most half the maximum reconstruction error. The optimal encoded error is at most the error of the pulled-back test. Taking the infimum over decoders proves the claimed direction, equivalently $\eta_N\ge 2\operatorname{BayesLoss}^{(N)}_\pi$. An upper estimate for $\eta_N$ requires a recovery bound. Equations (24.7) and (24.11) compare the physical hypotheses $\rho,\sigma$ and their encoded images. Control of testing against a recomputed ordinary Petz output requires estimates for its own reference and recovery map.

### 24.5 Sources and scope

The literature input is Péter E. Frenkel's finite-dimensional positive-part integral for relative entropy, Theorem 6 of *Integral formula for quantum relative entropy implies data processing inequality* (arXiv:2208.12194v4). Equation (24.2) is its forward form. The main repository contains this entropy identity in `D5/S3/Quantum/Divergence/ForwardHockeyStickIntegral.lean`, `integral_forwardProfile_eq_umegaki`, and its affine-pencil counterpart in `UmegakiPencilIntegral.lean`. [Frenkel, arXiv:2208.12194v4](https://arxiv.org/abs/2208.12194v4) · [Quantum 7, 1102 (2023)](https://doi.org/10.22331/q-2023-09-07-1102)

The identification of the actual conditional pencil measure and its dilation invariance, the sharp tail bounds and escape, the Helstrom proof of the support slope, and the sharp Bayes loss and encoder comparisons are ordinary derivations from the supplied research note *The ordinary Petz entropy-loss measure and the actual binary testing gap*, `helstrom-density-and-sharp-risk-loss.txt` (29 November 2026). The supported-pencil derivation follows §1 of *Fixed-degree obstruction and interior approximation for the physical Petz pencil*, `physical-pencil-tail.txt` (29 November 2026), and gives (21.3). The earlier support slope is (22.6). The kernel bridge connecting the physical conditional resolvent construction to the forward Helstrom density remains outstanding. Unrestricted ordinary Petz recovery, including the sharp assertion $C(2)=6$ in Open Problem 8.1, remains outstanding.

## 追加锚（本行以下为增补区）

## 25. Identical binary testing curves and different ordinary Petz residuals

Let $T=\operatorname{Tr}_E$ be a finite-dimensional partial trace and let $\rho,\sigma$ be density matrices with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$, so $D(\rho\Vert\sigma)<\infty$. Write $P=T\sigma$, $Q=T\rho$ and $B=P^{-1/2}QP^{-1/2}$, with the inverse on $\operatorname{supp}P$ and zero on its orthogonal complement. Define the ordinary Petz benchmark $Y$, residual $R$, entropy loss $\Delta$ and score $S$ by

$$
Y=\sigma^{1/2}(B\otimes I_E)\sigma^{1/2},\qquad
R=\|\rho-Y\|_1,\qquad
\Delta=D(\rho\Vert\sigma)-D(Q\Vert P),\qquad
S=\frac{R^2}{\Delta}\quad(\Delta>0).
$$

We use natural logarithms and the full trace norm. The complete joint and retained binary testing curves are $u\mapsto\|\rho-u\sigma\|_1$ and $u\mapsto\|Q-uP\|_1$ for $u\ge0$. By (24.1) their difference divided by $2u$ is the entropy-loss density for $u>0$. Thus the curves determine $\Delta$.

### 25.1 A faithful six-atom example

**Theorem 25.1 (Exact testing agreement and small-loss separation).** There are faithful diagonal pairs on $\mathbb C^2\otimes\mathbb C^3$ with common $\sigma,P,Q$ and fixed $T$ that have identical joint and retained binary testing curves and identical optimal binary testing risks on every finite number of copies, but ordinary Petz residuals $3/4$ and $2/3$. There is a faithful family with the same agreement at each $0<t\le1$, common positive loss $\Delta_t=(49/96)t^2+O(t^3)$ and residuals $3t/4$ and $2t/3$. Any estimate using the common data has worst expected absolute error at least $t/24$ across the two alternatives, including when the estimate is randomized. Dividing this error by $\sqrt{\Delta_t}$ gives a limit inferior of at least $\sqrt{6}/42$ as $t\downarrow0$.

Proof. Take $\sigma=I_6/6$ and the diagonal entries of $6\rho_\pm$ from the arrays

$$
X_+=\begin{pmatrix}1/4&3/4&1/2\\1/2&1/2&7/2\end{pmatrix},
\qquad
X_-=\begin{pmatrix}1/2&1/2&1/2\\1/4&3/4&7/2\end{pmatrix},
$$

with rows indexed by the retained coordinate. The arrays have the same multiset and row means $1/2,3/2$. They give $P=I_2/2$ and $Q=\operatorname{diag}(1/4,3/4)$. Swapping the first two corresponding cells between the rows conjugates the source and fixes $\sigma$. Taking tensor powers of this unitary transports all binary tests with their two hypothesis probabilities. The retained pairs are identical.

The entries of $6Y$ are the row means repeated within each row. The first and second row sums of absolute deviations are $1/2,4$ for $X_+$ and $0,4$ for $X_-$. Dividing by six gives $R_+=3/4$ and $R_-=2/3$.

Under the uniform reference law on the cells, let $X$ be the cell ratio in either array and $M$ its conditional mean given the row. For $0<t\le1$ replace each ratio $x$ by $1+t(x-1)$. The entries stay positive and the permutation still relates the arrays. The row means become $1+t(M-1)$ and the deviations scale by $t$. For $f(z)=z\log z$ the common loss is

$$
\Delta_t=\mathbb E f(1+t(X-1))-\mathbb E f(1+t(M-1)).
$$

Strict Jensen's inequality in the second row gives $\Delta_t>0$. At $t=1$, evaluation gives $\Delta_1=(7/12)\log 7-(5/8)\log 3-(1/6)\log 2$. In the Taylor expansion $f(1+y)=y+y^2/2+O(y^3)$, the linear terms cancel since $\mathbb E X=\mathbb E M=1$. The second moments are $\mathbb E X^2=109/48$ and $\mathbb E M^2=5/4$, giving the quadratic coefficient $49/96$. The two scores tend to $54/49$ and $128/147$ as $t\downarrow0$, a difference of $34/147$.

Any estimator from the common data has the same output law in the two alternatives. For every possible real output, the sum of its two absolute errors is at least $|3t/4-2t/3|=t/12$. Taking expectations and then the larger error gives $t/24$. The ratio of this bound to $\sqrt{\Delta_t}$ tends to $\sqrt{6}/42$.

For these diagonal pairs the curves give the stop-loss transforms $\mathbb E(X-u)_+$ and $\mathbb E(M-u)_+$. Their right derivatives at $u$ are $-\Pr(X>u)$ and $-\Pr(M>u)$, which determine the two laws. The residual is $\mathbb E|X-M|$, which depends on the coupling even with both laws fixed. Here $\mathbb E[X\mid M]=M$, and the two arrays realize different martingale couplings under the same reference and partial trace. This is the classical forward-starting straddle cost of Hobson and Klimmek, *Robust price bounds for the forward starting straddle*, §2, (2.1). [Hobson–Klimmek, arXiv:1304.2141](https://arxiv.org/abs/1304.2141)

### 25.2 Separation across an attainable strict score threshold

**Theorem 25.2 (Conditional strict-threshold separation).** Fix $K>2$. If a finite-dimensional partial-trace pair has positive finite entropy loss and ordinary Petz score $S>K$, there exist two pairs with the witness's retained dimension and a common physical partial trace, joint reference and retained matrices $P,Q$, with scores strictly on opposite sides of $K$. The joint pairs are unitarily equivalent, so the complete testing curves and all finite-copy optimal binary risks agree for the two alternatives, both jointly and after the partial trace. A finite-dimensional CPTP witness with finite relative entropy and positive loss also suffices.

Proof. For a partial-trace witness let $H_0=\operatorname{supp}P$. If $\Pi$ projects onto $H_0^\perp$, then $\operatorname{Tr}((\Pi\otimes I_E)\sigma)=0$. Positivity implies $\sigma^{1/2}(\Pi\otimes I_E)=0$. Thus $\sigma$ and, by support inclusion, $\rho$ are supported in $H_0\otimes H_E$. Work on $H_0$ and extend by zero to restore the original retained dimension.

Replace the witness source by $\rho_s=(1-s)\rho+s\sigma$ for sufficiently small $s>0$. Both relative entropies are continuous on the fixed reference supports. Since the Petz map is linear and recovers $\sigma$ from $P$, the new residual is $(1-s)R$. The score therefore stays strictly above $K$ and the new marginal $Q_s\ge sP$ is positive definite on $H_0$. Use the perturbed pair from here on. If $B$ were scalar on $H_0$, normalization would give $B=I_{H_0}$ and $Q=P$. Then $Y=\sigma$ and quantum Pinsker gives $R^2\le2D(\rho\Vert\sigma)=2\Delta$, contradicting $S>K$.

Take orthonormal eigenvectors of $B$ with distinct positive eigenvalues $a<b$ and rank-one projections $E_a,E_b$. Choose $0<d<\min(a,b-a)$ and $0<\kappa<\min(\lambda_{\min}(P),\lambda_{\min}(Q)/b)$, with eigenvalue minima on $H_0$. Then

$$
P_0=P-\kappa(E_a+E_b),\qquad
Q_0=Q-\kappa(aE_a+bE_b)
$$

are positive definite on $H_0$. Construct two auxiliary pairs on $H_0\otimes(\mathbb C^3\oplus\mathbb C)$. The three-coordinate block has common reference $(\kappa/3)(E_a+E_b)\otimes I_3$. The source is diagonal on its support and the ratios to the reference have the arrays

$$
L_+=\begin{pmatrix}a-d&a+d&a\\a&a&3b-2a\end{pmatrix},
\qquad
L_-=\begin{pmatrix}a&a&a\\a-d&a+d&3b-2a\end{pmatrix}.
$$

The row means are $a,b$. Put reference $P_0$ and source $Q_0$ on the singleton flag. The partial traces of the resulting auxiliary states are exactly $P,Q$, which also gives trace one for each state. The source support is contained in the reference support. Swapping the first two corresponding cells between rows fixes the reference and conjugates the sources, with the identity on the filler flag and unused dimensions. The auxiliary pairs thus have a common finite entropy loss $\Delta_g$.

On the three-coordinate block the benchmark repeats $a,b$ with weight $\kappa/3$ per cell. On the singleton flag the benchmark is $P_0^{1/2}BP_0^{1/2}$ for both alternatives. The two exchanged entries in the $b$ row stay below $b$ and have the same sum, so the sums of deviations in that row agree. The $a$ row contributes an excess of $2d$ in the $+$ array before weighting. The auxiliary residuals consequently satisfy $R_{g,+}-R_{g,-}=2\kappa d/3>0$.

Take the direct sum of the perturbed witness pair with weight $1-w$ and the auxiliary pair with weight $w$, for $0<w<1$. These blocks use orthogonal environment flags in a single tensor product with the retained space. The partial trace still gives $P,Q$, and the benchmark acts blockwise with the same $B$. The residuals are $(1-w)R+wR_{g,\pm}$. Relative entropy is weighted additive for block sums with matching weights. Since each component has marginals $P,Q$, the common loss is $(1-w)\Delta+w\Delta_g$. For sufficiently small $w>0$ the mixed scores satisfy $S_+>S_->K$.

Give each mixed pair weight $\lambda$ and put reference $P$ and source $Q$ on a new singleton environment flag of weight $1-\lambda$. This flag has zero entropy loss and benchmark $P^{1/2}BP^{1/2}=Q$. The residuals and the common loss each scale by $\lambda$, so the scores become $\lambda S_\pm$. Any $\lambda$ with $K/S_+<\lambda<K/S_-<1$ gives $\lambda S_-<K<\lambda S_+$. The common reference and retained matrices persist throughout the construction. The cell permutation extended by the identity on the other flags proves unitary equivalence and hence the asserted testing agreement.

For a finite-dimensional CPTP witness $\mathcal N$, take a Stinespring isometry $V$ with $\mathcal N(X)=\operatorname{Tr}_E(VXV^\dagger)$. The output matrices are unchanged, and $\mathcal N^\dagger(B)=V^\dagger(B\otimes I_E)V$. The ordinary Petz benchmark for the dilated pair is $V[\sigma^{1/2}\mathcal N^\dagger(B)\sigma^{1/2}]V^\dagger$, since $(V\sigma V^\dagger)^{1/2}=V\sigma^{1/2}V^\dagger$. Isometric invariance of trace norm and relative entropy preserves the residual and loss. The partial-trace construction therefore applies to this supported witness.

The common reference in Theorem 25.2 is constructed from the witness, and the environment may grow. For $K=6+\eta$ with $\eta>0$, an existing score above $K$ implies that the testing curves, retained matrices, constructed common reference and fixed partial trace cannot decide strict membership at $K$. The existence of a score above $6$ and the full-channel compressor dimension remain open here.

Theorems 25.1 and 25.2 follow the research note *Identical Helstrom curves can give different ordinary Petz residuals*, `helstrom-profile-petz-residual-separation.txt` (29 November 2026).

## 追加锚（本行以下为增补区）

## 26. Sharp noise bounds and spectral escape for the physical Helstrom measure

Let $T=\operatorname{Tr}_E$ for finite-dimensional densities $\rho,\sigma$ with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. Write $P=T\sigma$, $Q=T\rho$ and use the physical density $H(u)=(\|\rho-u\sigma\|_1-\|Q-uP\|_1)/2$ of §24. Put $d\nu=H(u)\,du$, $d\Lambda=H(u)\,du/u$, $J=\int d\nu>0$ and $\Delta=\int d\Lambda$. The probability laws are $\mu=\nu/J$ and $\eta=\Lambda/\Delta$. With $a=\Delta/J$ one has $u\,d\eta=d\mu/a$ and $\int u\,d\eta=1/a$.

For $\rho_t=(1-t)\sigma+t\rho$, let $\Delta(t)=D(\rho_t\Vert\sigma)-D(T\rho_t\Vert P)$. By (24.1) and (24.3) the normalized trajectory is

$$
F_\mu(t)=\frac{\Delta(t)}{t^2J}
        =\int_0^\infty\frac{d\mu(u)}{1-t+tu}\qquad(0<t\le1),
\qquad F_\mu(0)=1,\quad F_\mu(1)=a.
$$

Indeed the change $y=1-t+tu$ multiplies the tilted Helstrom gap and the integration element each by $t$, and the gap vanishes for $y<1-t$. At $t=1$ the formula is the exact entropy endpoint (24.1). We observe an additive uniform error $\|\widetilde F-F_\mu\|_{\infty,[0,1]}\le\varepsilon$ for an unknown source. With $J$ known, this corresponds to error $t^2J\varepsilon$ on the raw loss for $t>0$. Wasserstein distance $W_1$ uses the cost $|u-v|$ unless a different cost is specified.

### 26.1 Faithful lower bound with the exact endpoint disclosed

**Theorem 26.1 (Bounded physical pairs with noisy trajectory agreement).** For every integer $n\ge1$ there are faithful diagonal sources $\rho_\pm$ and a common faithful diagonal reference $\sigma$ on $\mathbb C^{n+3}\otimes\mathbb C^2$ with the same $T$, both marginals $P,Q$ common, common $J>0$, and exactly equal positive endpoint loss $\Delta_+(1)=\Delta_-(1)$. Both $\mu_\pm$ are supported in $[11/16,21/16]$ with equal moments of orders $0,\ldots,n-1$, and

$$
\|F_{\mu_+}-F_{\mu_-}\|_{\infty,[0,1]}\le \frac{32}{11}\left(\frac5{16}\right)^n,
\qquad
\min\{W_1(\mu_+,\mu_-),W_1(\eta_+,\eta_-)\}\ge\frac1{4(n+1)}.
$$

For either law the worst expected $W_1$ error at noise $\varepsilon$ is $\Omega(1/\log(1/\varepsilon))$ even with $\sigma,T,P,Q,J,\Delta$ and the matched moments disclosed. The worst expected total variation error is at least $1/2$ under the convention with maximum distance one.

Proof. Put $d=1/[2(n+1)]$, $h=d/4$, $m_j=3/4+jd$ for $0\le j\le n+1$, and $k(s)=(h-|s|)_+/2$. Define

$$
L(m)=\int_{-h}^h\frac{k(s)}{m+s}\,ds,\quad
A=\sum_{j=0}^{n}(-1)^j\binom njL(m_j),\quad
B=\sum_{j=0}^{n}(-1)^j\binom njL(m_{j+1}).
$$

The $n$th forward difference equals the integral of the $n$th derivative over $[0,d]^n$ with the derivative evaluated at the starting point plus the sum of the coordinates. Here $(-1)^nL^{(n)}(m)=n!\int_{-h}^h k(s)/(m+s)^{n+1}\,ds>0$, with denominators at least $11/16$. Thus $A,B>0$. Set $\lambda=A/B$ and $c_j=(-1)^j[\binom nj+\lambda\binom n{j-1}]$, taking out-of-range coefficients to be zero. In the shifted sum write $j=i+1$. The factor $(-1)^{i+1}$ gives

$$
\sum_{j=0}^{n+1}c_j L(m_j)=A-\lambda B=0.
$$

The same two signed differences annihilate polynomials in $m_j$ of degree below $n$. All $c_j$ have sign $(-1)^j$, so for $w_j=|c_j|/\sum_i|c_i|$ each parity has total weight $1/2$.

Give row $j$ reference mass $P_j=w_j/2$ and an extra row reference mass $1/2$. Split each row equally between the two environment cells to form $\sigma$. In the plus source use likelihoods $m_j+h,m_j-h$ on even rows and $m_j,m_j$ on odd rows. In the minus source activate the odd rows instead. The extra row has both likelihoods $2-\sum_j w_jm_j\in[3/4,5/4]$. Multiply the likelihoods by their reference cell masses to get $\rho_\pm$. The common row means give the same retained source $Q$ and trace one, and every reference and source cell is strictly positive.

For a row of reference mass $p$ with cell likelihoods $c\pm h$, its positive-part gap is $p[(c+h-u)_++(c-h-u)_+-2(c-u)_+]/2=p(h-|u-c|)_+/2$. Constant rows give zero. Thus $J=h^2/8$ by the parity weights and $\int k=h^2/2$. Integrating a translated bump against $u^\ell$ gives a polynomial in its center of degree $\ell$, while integrating against $1/u$ gives $L(m_j)$. This proves the moment matching and the exact endpoint cancellation with positive $\Delta$.

Opposite parities have support distance at least $d-2h=d/2$, preserved by reweighting with $1/u$. For the unshifted binomial signed law on the centers, normalized to positive and negative mass one, the cumulative masses are $2^{1-n}(-1)^j\binom{n-1}j$ for $0\le j<n$. Their absolute values sum to one, so integrating the absolute cumulative function gives $W_1=d$. The shifted law has the same norm. The signed difference $\mu_+-\mu_-$ is a convex combination of the first signed law and the negative of its shift, convolved with the common normalized bump. Duality and the coupling that adds the same bump displacement give $W_1(\mu_+,\mu_-)\le d$. On both supports $|u-1|\le5/16$. The expansion of $[1+t(u-1)]^{-1}$ through degree $n-1$ cancels in the difference of the two probability integrals. The remaining integrand has absolute value at most $(5/16)^n/(1-5/16)$ for every $t\in[0,1]$, which proves the uniform bound.

Report the midpoint trajectory with the common side data. It lies within $(16/11)(5/16)^n$ of either trajectory and has the exact common endpoint. A single estimate at this observation has sum of its two errors at least the separation, also after expectation over any source-independent randomization. Use the smallest $n\ge1$ with $(16/11)(5/16)^n\le\varepsilon$ to get the lower bound $1/[8(n+1)]$. Disjoint supports give the total variation assertion. The retained dimension is $n+3$ and the environment dimension is two, so sharpness here is uniform over finite dimensions with growing retained dimension.

### 26.2 Logarithmic upper bound down to zero

**Theorem 26.2 (Recovery with a common upper cutoff).** Suppose $\mu,\mu'$ are probabilities supported on $[0,B]$ for a known $B\ge1$, with finite inverse moments $a,a'$ and corresponding entropy laws $\eta,\eta'$. If $\|F_\mu-F_{\mu'}\|_\infty\le\varepsilon$, then for sufficiently small $B\varepsilon>0$,

$$
W_1(\mu,\mu')+W_1(\eta,\eta')\le\frac{CB}{\log(1/(B\varepsilon))}
$$

with an absolute $C$. The same bound holds for discrepancy at most $\varepsilon$ on $[0,1/(64B+1)]$ and separately at the endpoint. On $[11/16,21/16]$ the minimax order is $\Theta(1/\log(1/\varepsilon))$ for each law, including the physical class with the exact side data of Theorem 26.1.

Proof. Set $x=u/B$ and $m_k=\int x^k\,d\mu(u)$, with primes for the second law. For $0\le y\le1$ set $t=y/(64B+y)$. The readout $(1-t)F_\mu(t)$ is the integral of $(1+yx/64)^{-1}$. If the two readouts differ uniformly by at most $\delta$, the Taylor polynomial of their difference through degree $N$ has sup norm at most $\delta+3\cdot64^{-N}$ on $[0,1]$, by summing the omitted geometric series with moment differences bounded by two. Each shifted Chebyshev coefficient of a polynomial of sup norm $M$ is at most $2M$ by cosine orthogonality. The sum of absolute monomial coefficients of $T_\ell(2y-1)$ is at most $7^\ell$, by the recurrence with bounds $1,3$ for the first two polynomials and $6\cdot7^\ell+7^{\ell-1}\le7^{\ell+1}$. Summing over the Chebyshev expansion gives

$$
|m_k-m_k'|\le 3\cdot7^N64^k(\delta+3\cdot64^{-N}),\qquad 0\le k\le N .
\tag{26.1}
$$

Here $\delta=\varepsilon$. The zeroth moments of $\eta,\eta'$ equal one. For $k\ge1$ the $k$th moment in the $x$ coordinate is $m_{k-1}/(Ba)$ by $u\,d\eta=d\mu/a$. Since $a,a'\ge1/B$ and $|a-a'|\le\varepsilon$, the difference of these moments is bounded by $|m_{k-1}-m'_{k-1}|+B\varepsilon$.

For the Kantorovich dual estimate, anchor a 1-Lipschitz test $f$ at zero on $[0,1]$. The even periodic function $f((1+\cos\theta)/2)$ is 1-Lipschitz and bounded by one. Convolve with the positive kernel $(\sin(j\theta/2)/\sin(\theta/2))^4$ normalized to integral one, with $j=\lfloor m/2\rfloor+1$. Before normalization the integral is $\gtrsim j^3$ on $|\theta|\le1/j$, and the first absolute moment is $O(j^2)$ by the bound $\min(j^4,C|\theta|^{-4})$ on $[-\pi,\pi]$. The resulting even trigonometric polynomial has degree at most $m$ and gives a polynomial $p$ on $[0,1]$ with sup norm at most one and $\|f-p\|_\infty=O(1/m)$. Its monomial coefficient sum is at most $3\cdot7^m$ by the same shifted Chebyshev estimate.

Take $N=4m$ in (26.1). Pairing $p$ with each signed probability difference in the $x$ coordinate yields, including the uniform approximation error,

$$
O(1/m)+O\!\left((7^5\cdot64)^m B\varepsilon\right)
      +O\!\left((7^5/64^3)^m\right).
$$

The last base is less than one. Choose $m=\lfloor\log(1/(B\varepsilon))/(2\log(7^5\cdot64))\rfloor$ and rescale the cost by $B$. At exact agreement the same estimates tend to zero as $m\to\infty$. For noisy inference choose any compatible law from the known support class, imposing exact side data whenever supplied. The true law is feasible and the two compatible trajectories differ by at most $2\varepsilon$. Taking $B=21/16$ and using Theorem 26.1 gives the asserted two-sided order on the fixed window.

### 26.3 Spectral escape with a common exact mean

**Theorem 26.3 (Physical failure of uniform Euclidean recovery).** For every $N\ge1$ there are faithful diagonal pairs on $\mathbb C^{3N+2}\otimes\mathbb C^2$ with common $\sigma,T,P,Q$ and fixed positive $J$ and $\Delta$ across all $N$. The two entropy laws have the same first moment $J/\Delta$, and

$$
\|F_{\mu_+}-F_{\mu_-}\|_{\infty,[0,1]}\le \frac4{7N},
\qquad W_1(\eta_+,\eta_-)\ge\frac7{64}.
$$

Thus over the physical class with unrestricted upper support and finite dimensions, even disclosing these exact data leaves worst expected Euclidean $W_1$ error for $\eta$ at least $7/128$ at every positive noise level.

Proof. For $c\ge1$ let $\tau_c$ be the normalized triangular bump $(h_c-|u-c|)_+$ with $h_c=c/8$. It is the dilation of $\tau_1$ by $c$, so its inverse moment is $k/c$ for $k=\int u^{-1}d\tau_1$. At $m_j=16^j$, $1\le j\le N$, use block laws

$$
\mu_{j,+}=\tfrac13\tau_{m_j}+\tfrac23\tau_{4m_j},\qquad
\mu_{j,-}=\tau_{2m_j}.
$$

Both inverse moments are $k/(2m_j)$ since $1/3+(2/3)/4=1/2$. The block supports lie in disjoint intervals $[7m_j/8,9m_j/2]$. Put

$$
\mu_\pm=\tfrac12\tau_{c_N}+\frac1{2N}\sum_{j=1}^N\mu_{j,\pm},
\qquad c_N^{-1}=1-\frac1{2N}\sum_{j=1}^N m_j^{-1}.
$$

Here $1\le c_N\le32/31$ and the base bump lies strictly to the left of all blocks. Both inverse moments are exactly $a=k/2$. The signed difference of the two laws has zero mass on each block, hence its cumulative function is bounded by $1/(2N)$ in absolute value. The kernel $(1-t+tu)^{-1}$ is decreasing in $u$ and has total variation at most $8/7$ on the union's convex hull since $u\ge7/8$. Integration by parts gives the curve bound.

Let $f(u)=\operatorname{dist}(u,\operatorname{supp}\mu_-)$, a 1-Lipschitz function vanishing on the minus law and the base bump. In a block centered at $m=m_j$ the minus interval is $[7m/4,9m/4]$. Its distance from the lower and upper plus bumps is at least $5m/8$ and $5m/4$ respectively, each at least $u/4$ on the corresponding plus bump. All earlier minus bumps and the base lie below $9m/64$ and all later minus bumps lie above or at $28m$, so these exterior intervals also have distance at least $u/4$. The blocks carry half of $\mu_+$, giving $\int f\,d\eta_+\ge1/(8a)\ge7/64$ since $a\le8/7$. At every fixed cutoff $b$, the number of blocks with support meeting $[0,2b]$ is bounded independently of $N$. There $(u-b)_+\ge u/2$, so each sequence has $\liminf_{N\to\infty}\int(u-b)_+\,d\eta_\pm\ge1/(4a)$ despite its fixed first moment $1/a$.

For a physical realization, use one retained row per distinct bump, including the common base. Write $q_c$ for that bump's mass in the candidate in which it occurs, with $q_{c_N}=1/2$, and set $J=1/1024$. Give row $c$ reference mass $P_c=2Jq_c/h_c^2$. Since $c\ge1$ and $\sum_c q_c=3/2$, both $\sum_c P_c$ and $\sum_c cP_c$ are at most $192J<1/2$. Add an inert row with $P_*=1-\sum_cP_c$ and likelihood $c_*=(1-\sum_c cP_c)/P_*>0$. Split every reference row equally between two environment cells. Active rows have likelihoods $c\pm h_c$, absent rows both $c$, and the inert row both $c_*$. This gives faithful trace-one sources and reference, with retained reference $(P_c,P_*)$ and retained source $(cP_c,c_*P_*)$ common to both alternatives. By the row formula in Theorem 26.1 an active bump has mass $P_c h_c^2/2=Jq_c$. The exact endpoint is $\Delta=Jk/2$ and the exact mean is $2/k$, independent of $N$.

For $2/(7N)\le\varepsilon$ the midpoint is an admissible observation under both alternatives with the exact shared side data. The triangle inequality, also after expectation for randomized estimates, gives the stated worst expected error.

### 26.4 Compactification and clipping

**Theorem 26.4 (Compactified recovery and a tail criterion).** For $s=u/(1+u)$ let $\eta_s$ be the image probability on $[0,1]$. For finite inverse moments $a,a'\ge a_{\min}>0$ and uniform trajectory discrepancy at most $\varepsilon$, $W_1(\eta_s,\eta_s')\le C/\log(a_{\min}/\varepsilon)$ for sufficiently small $\varepsilon/a_{\min}>0$. Exact trajectories identify the law without a common upper support bound. For $B>0$ set $T_B(\eta)=\int(u-B)_+\,d\eta$. Then

$$
W_1(\eta,\eta')\le T_B(\eta)+T_B(\eta')+(1+B)^2W_1(\eta_s,\eta_s').
$$

In particular, uniformly integrable upper first-moment tails suffice for uniform Euclidean recovery.

Proof. At $t=(1+z)/(2+z)$ one has $1-t+tu=(1-t)(1+zs)/(1-s)$ and $u\,d\eta=d\mu/a$. Thus

$$
\frac{(1-t)F_\mu(t)}a=\int\frac{s}{1+zs}\,d\eta_s(s)\qquad(z\ge0).
$$

The right side lies in $[0,1]$. In comparing the normalized readouts use $0\le(1-t)F_{\mu'}(t)\le a'$ and $|a-a'|\le\varepsilon$ from the endpoint to get discrepancy at most $2\varepsilon/a_{\min}$. The same estimate holds with separately observed endpoints at this accuracy. Take $z=y/64$ for $y\in[0,1]$. The geometric coefficients give the moments of orders $1,2,\ldots$ and the masses agree. Apply the coefficient extraction (26.1) with the one-order shift and the same polynomial approximation with $N=4m$. This yields the logarithmic bound in the cost $|u/(1+u)-v/(1+v)|$. At exact agreement all moments match, and polynomial density on $[0,1]$ gives equality of the image laws and hence of the original laws.

The map $s\mapsto\min(B,s/(1-s))$, extended by $B$ at $s=1$, is $(1+B)^2$-Lipschitz. Couple each original law to its clipping, with cost $T_B$, then use this Lipschitz bound for the clipped laws. Uniformly integrable tails give a uniform bound on $\int u\,d\eta=1/a$, hence a uniform positive lower bound on $a$. First take $B$ large and then take the noise small in the clipping inequality.

### 26.5 Sources and scope

The physical density and trajectory identity are (24.1) and (24.3). Weihao Kong and Gregory Valiant, *Spectrum Estimation from Samples*, Propositions 1–2, give a bounded-support $W_1$ upper bound in terms of moment errors and a separated pair of atomic laws with exactly matched low moments, respectively. The entropy-trajectory readout, faithful partial-trace witnesses, exact entropy-endpoint constraint and physical spectral escape are established above. [Kong–Valiant, arXiv:1602.00061v5, §4](https://arxiv.org/abs/1602.00061v5)

This section records the independently reviewed ordinary Petz arguments in *A logarithmic inverse bound for the physical Helstrom measure* and *Spectral escape for noisy entropy-trajectory inversion*. Formalization is separate. $C(2)$, $C(3)$ and threshold compression remain open.

## 追加锚（本行以下为增补区）

## 27. Sharp cubic logarithmic recovery with a physical gap-mass floor

Fix $r=5/16$, $L=1-r=11/16$, $U=1+r=21/16$ and $\ell=U-L=5/8$. Let $\rho,\sigma$ be finite-dimensional positive semidefinite trace-one matrices with $L\sigma\le\rho\le U\sigma$, and let $T$ be a positive trace-preserving linear map on matrices with finite-dimensional output. Write $P=T\sigma$ and $Q=T\rho$. Positivity gives $LP\le Q\le UP$. In the notation of §§24 and 26 put

$$
\begin{aligned}
H(u)&=\operatorname{Tr}(\rho-u\sigma)_+-\operatorname{Tr}(Q-uP)_+,
& J&=\int_L^U H(u)\,du,
& \Delta&=\int_L^U \frac{H(u)}u\,du,\\
d\mu(u)&=\frac{H(u)}J\,du,
& d\lambda(u)&=\frac{H(u)}{u\Delta}\,du,
& F_\mu(t)&=\int_L^U \frac{d\mu(u)}{1-t+tu}.
\end{aligned}
$$

Here $\lambda$ is the normalized entropy law denoted by $\eta$ in §26. The laws are defined for $J>0$. The trajectory has $F_\mu(0)=1$ and $F_\mu(1)=\Delta/J$. For $\rho_t=(1-t)\sigma+t\rho$ and $0<t\le1$, it equals the entropy loss $D(\rho_t\Vert\sigma)-D(T\rho_t\Vert P)$ divided by $t^2J$. Both laws use the cost $|u-v|$ for $W_1$, and all logarithms are natural.

### 27.1 Upper bound from curvature moments

**Theorem 27.1 (Cubic logarithmic stability with positive gap mass).** Fix $J_{\min}>0$. For any two experiments in the specified Loewner window with $J,J'\ge J_{\min}$ and $\|F_\mu-F_{\mu'}\|_{\infty,[0,1]}\le\varepsilon$, one has for sufficiently small $\varepsilon>0$

$$
W_1(\mu,\mu')+W_1(\lambda,\lambda')
\le \frac{C(J_{\min})}{\log^3(1/\varepsilon)}.
$$

The same constant works in all finite dimensions, for all positive trace-preserving maps and for noncommuting pairs. The exact trajectory determines both laws.

Proof. For any trace-one pair $A,B$ with $LB\le A\le UB$, the profile $f_{A,B}(u)=\operatorname{Tr}(A-uB)_+$ is convex by the effect variational formula
$f_{A,B}(u)=\max_{0\le E\le I}\operatorname{Tr} E(A-uB)$.
It equals $1-u$ on $u\le L$ and zero on $u\ge U$. Its distributional second derivative $\kappa_{A,B}$ is the probability on $[L,U]$ with cumulative function $1+(f_{A,B})'_+(u)$, including possible endpoint atoms. Integrating the right derivative back from the zero right tail gives

$$
f_{A,B}(u)=\int (v-u)_+\,d\kappa_{A,B}(v).
$$

The affine left tail shows that $\kappa_{A,B}$ has mean one. Applying the effect variational formula to the output and using that the adjoint of $T$ is positive and unital gives $H\ge0$. The common tails give $H=0$ off $[L,U]$. If either reference is singular, compress the corresponding pair to its reference support. The Loewner inequalities ensure equal supports within the pair, and the compression preserves the profile and relative entropy. Applying (24.2) separately to the input and output cancels the trace term and yields the stated formula for $\Delta$. For the tilted pair, $y=1-t+tu$ gives the tilted gap $tH(u)$ by positive-part homogeneity and $dy=t\,du$. This gives the trajectory formula, including $t=1$, with continuous extension to zero.

Set $x=(u-L)/\ell$ and let $\bar\mu$ denote the image of $\mu$ on $[0,1]$. Write $\xi$ for the image of $(\kappa_{\rho,\sigma}-\kappa_{Q,P})/J$ under the same map. It is a signed measure with zero mass and first moment. The hinge and the integration element each contribute one factor of $\ell$, so $\bar\mu$ has density $\ell^2\int(s-x)_+\,d\xi(s)$. For the two experiments put $\tau=\xi-\xi'$ and $\zeta=\bar\mu-\bar\mu'$. Then $\|\tau\|_{\rm TV}\le4/J_{\min}$, where the norm is the total variation mass, and $\int d\tau=\int s\,d\tau=0$. Integrating the hinge against $x^k$ gives the exact triangular relation

$$
\int s^{k+2}\,d\tau(s)
=\frac{(k+1)(k+2)}{\ell^2}\int x^k\,d\zeta(x),
\qquad k\ge0,\qquad \ell^2=\frac{25}{64}.
\tag{27.1}
$$

Indeed $\int_0^s x^k(s-x)\,dx=s^{k+2}/[(k+1)(k+2)]$.

For $0\le z\le1/64$ take $t=z/(\ell+z(1-L))$, which lies in $[0,16/645]$. Then

$$
(1+t(L-1))F_\mu(t)=\int_0^1\frac{d\bar\mu(x)}{1+zx},
\qquad 128/129\le 1+t(L-1)\le1 .
$$

The resulting transform difference has sup norm at most $\varepsilon$. With $y=64z$, put $b_k=\int x^k\,d\zeta(x)$. The polynomial $\sum_{k=0}^N(-y/64)^k b_k$ has sup norm at most $\varepsilon+3\cdot64^{-N}$ on $[0,1]$, because $|b_k|\le2$ and the omitted geometric tail is at most $(2/63)64^{-N}$. As in (26.1), a polynomial of degree $N$ and sup norm $M$ on $[0,1]$ has monomial coefficient sum at most $3M7^N$. The shifted Chebyshev coefficients are bounded by $2M$ by cosine orthogonality. The recurrence gives coefficient sums at most $7^k$ for $T_k(2y-1)$, starting with $1,3$ and using $6\cdot7^k+7^{k-1}\le7^{k+1}$. It follows that

$$
|b_k|\le 3\cdot7^N64^k(\varepsilon+3\cdot64^{-N}),\qquad 0\le k\le N .
\tag{27.2}
$$

For a real 1-Lipschitz test $f$ on $[0,1]$, subtract $f(0)$ and put $G_f(s)=\int_0^s(s-x)f(x)\,dx$. Then $\int f\,d\zeta=\ell^2\int G_f\,d\tau$, and $G_f''=f$. The sup norms of $G_f,G_f',G_f''$ and the Lipschitz constant of $G_f''$ are at most one. In particular the even periodic function $g(\theta)=G_f((1+\cos\theta)/2)$ is $C^2$ and $g''$ is Lipschitz with an absolute constant by the chain rule.

For the polynomial approximation let $A_y g(\theta)=(g(\theta+y)+g(\theta-y))/2$. Taylor's formula gives a remainder bounded by $\operatorname{Lip}(g'')|y|^3/6$ after the linear and quadratic terms. The symmetric differences cancel the linear terms, and the combination $(4A_y-A_{2y})g/3$ cancels the quadratic term. Thus

$$
\left\|\frac{4 A_y g-A_{2y}g}{3}-g\right\|_\infty
\le \tfrac23\operatorname{Lip}(g'')|y|^3.
$$

For an integer $m\ge1$ set $j=\lfloor m/3\rfloor+1$. Average this combination over $-\pi\le y\le\pi$ against the kernel $K_j(y)=(\sin(jy/2)/\sin(y/2))^6$ normalized by its integral, using its continuous value at zero. The unnormalized kernel is even and nonnegative. It equals $\left|\sum_{a=0}^{j-1} e^{iay}\right|^6$ and has degree $3(j-1)$. On $|y|\le1/j$ it is at least $(2j/\pi)^6$, so its integral is at least $2(2/\pi)^6j^5$. The bound $K_j(y)\le\min(j^6,\pi^6|y|^{-6})$ and a split at $1/j$ give $\int_{-\pi}^{\pi}|y|^3 K_j(y)\,dy\le(\pi^6+1/2)j^2$. The normalized average therefore approximates $g$ uniformly to $O(j^{-3})$ and has sup norm at most $(5/3)\|g\|_\infty$.

For frequency $k$, the two averages use the kernel multipliers at $k$ and $2k$, respectively. Both vanish for $|k|>3(j-1)$. The average is even and real, hence is a polynomial in $\cos\theta$, which gives a real polynomial $p$ of degree at most $m$ on $[0,1]$ with $\|G_f-p\|_\infty=O(m^{-3})$ and $\|p\|_\infty\le5/3$.

Use $N=4m$ in (27.2). By (27.1) and the vanishing mass and first moment, all moments of $\tau$ of orders from zero through $m$ have absolute value at most $C m^2 7^{4m}64^m(\varepsilon+3\cdot64^{-4m})$ with an absolute $C$. The coefficient sum of $p$ is at most $5\cdot 7^m$. Estimating the integral of $G_f-p$ against $\tau$ and pairing the polynomial with these moments gives

$$
\left|\int f\,d\zeta\right|\le
\frac{C}{J_{\min}m^3}
+C m^2\left[(7^5\cdot64)^m\varepsilon+(7^5/64^3)^m\right].
$$

The second exponential base is less than one. For $m=\lfloor\log(1/\varepsilon)/(2\log(7^5\cdot64))\rfloor$, the noise term decays exponentially in $m$ as well. Kantorovich duality and rescaling the cost by $\ell$ give the asserted bound for $\mu$. At exact agreement let $m$ tend to infinity with $\varepsilon=0$.

For a positive Lipschitz weight $w$ on $[L,U]$ bounded below by $c>0$, the reweighting map $\omega\mapsto w\omega/\int w\,d\omega$ is Lipschitz in $W_1$. To see this, anchor each 1-Lipschitz test at $L$. Both the product with $w$ and its Lipschitz constant are uniformly bounded. For $a=\int w\,d\omega$ and $a'=\int w\,d\omega'$, one has $a,a'\ge c$ and $|a-a'|\le\operatorname{Lip}(w)W_1(\omega,\omega')$. In the difference of the two normalized integrals, bound the signed product integral by duality and the normalization error by $|a-a'|/(aa')$ times the uniform product bound. Taking $w(u)=1/u$ proves the claim for $\lambda$. For noisy inference one may choose any compatible experiment in the stated class with the disclosed side data. The true experiment is feasible and the compatible trajectories differ by at most twice the observation error.

### 27.2 Attainment by faithful diagonal partial trace

**Theorem 27.2 (Sharpness at every interior mass floor with a retained qubit).** Set $J_{\max}=25/512$. For every $0<J_{\min}<J_{\max}$ there is a fixed $J_*\in[J_{\min},J_{\max})$ and a sequence of pairs of faithful diagonal experiments in the window. Each pair has a common faithful reference, the same partial trace onto $\mathbb C^2$, $P=Q=I_2/2$ in both alternatives, common exact mass $J_*$ and a common exact positive endpoint loss $\Delta$. The reference and endpoint loss may depend on the pair index. For either law the worst expected $W_1$ error at uniform trajectory noise $\varepsilon$ is $\Omega(\log^{-3}(1/\varepsilon))$ even when $\sigma,T,P,Q,J_*,\Delta$ are disclosed.

Proof. Use the faithful diagonal pairs of Theorem 26.1, indexed by $n\ge1$, with their original retained row and two environment cells per row. The cell likelihoods lie in $[L,U]$, including the common extra row, so the original full sources obey the same Loewner inequalities. The old gaps $H_\pm^{\rm old}$ have common mass $J_{\rm old}=1/[512(n+1)^2]$. Their difference has vanishing $u^{-1}$ integral, transport separation for each old normalized law at least $1/[4(n+1)]$, and normalized trajectory discrepancy at most $(32/11)r^n$.

First forget both the original row and environment labels by mapping each joint state to its trace. Write $H^e_\pm$ for the resulting scalar-output gaps. The old retained profiles agree within each pair, so $H^e_+-H^e_-=H_+^{\rm old}-H_-^{\rm old}$. The erased gaps share the exact endpoint integral. They also have a common mass $J_e$ since the old gap masses agree. For a diagonal source and reference the input curvature law is the distribution of its cell likelihood $X$ under the reference weights. The scalar output profile is $(1-u)_+$, with curvature $\delta_1$. Integrating the hinge on $[L,U]$ yields $(v-L)^2/2$, so the common erased mass is $J_e=(\mathbb E X^2-1)/2$. Since $\mathbb E X=1$ and $|X-1|\le r$, it satisfies $0\le J_e\le r^2/2=J_{\max}$.

For a fixed target $J_*\in[J_{\min},J_{\max})$ choose a fixed $\theta>0$ with $\theta J_{\max}<\min(J_*,J_{\max}-J_*)$. On the environment $\mathbb C^{2(n+3)}\oplus\mathbb C^2$ give the first summand reference weight $\theta$ with the old full diagonal reference and cell likelihoods. Give the second summand weight $1-\theta$ with reference masses $(1-\theta)/2$ on each of two cells and the same likelihoods $1\pm s_n$ in both alternatives. Choose

$$
s_n^2=\frac{2(J_*-\theta J_e)}{1-\theta},
\qquad 0<s_n<r.
\tag{27.3}
$$

Both summands have mean likelihood one, so each combined source has trace one. The bounds in (27.3) follow from $0\le J_e\le J_{\max}$ and the strict inequalities on $\theta$. Erasing the binary summand alone has mass $s_n^2/2$. The combined erasure gap is the weighted sum of the two gaps because the full profile is additive on weighted diagonal blocks and both component scalar output profiles equal $(1-u)_+$. Thus each combined gap has exactly mass $J_*$ and their difference is $\theta(H_+^{\rm old}-H_-^{\rm old})$. Their exact entropy endpoint losses agree and satisfy $J_*/U\le\Delta\le J_*/L$.

Tensor both environment sources and the common environment reference with $I_2/2$ on the retained qubit. Every reference and source entry is positive on the full tensor product. The Loewner window is preserved, and tensoring with the same trace-one positive qubit leaves the full positive-part traces unchanged. Partial trace over the whole environment yields $P=Q=I_2/2$ with positive definite marginals. This realizes the scalar-output profiles with a faithful fixed-dimensional retained system.

Write $\Delta_{\rm old}$ for the common old entropy loss. The two new signed differences of normalized laws are exactly $\theta J_{\rm old}/J_*$ times the old $\mu$ difference and $\theta\Delta_{\rm old}/\Delta$ times the old $\lambda$ difference, respectively. By homogeneity of the Lipschitz dual norm and the old separations,

$$
\begin{aligned}
W_1(\mu_+,\mu_-)&\ge\frac{\theta J_{\rm old}}{4J_*(n+1)},\\
W_1(\lambda_+,\lambda_-)&\ge \frac{L}{U}\frac{\theta J_{\rm old}}{4J_*(n+1)},\\
\|F_{\mu_+}-F_{\mu_-}\|_\infty
&\le\frac{\theta J_{\rm old}}{J_*}\frac{32}{11}r^n .
\end{aligned}
$$

The second inequality uses $\Delta_{\rm old}\ge J_{\rm old}/U$ and $\Delta\le J_*/L$. For example, when $J_{\min}\le1/64$ take $J_*=1/64$ and $\theta=1/4$, which satisfy the strict conditions. Then $s_n^2=1/24-2J_e/3\in[7/768,1/24]$, the common endpoint loss lies in $[1/84,1/44]$, and the separations for $\mu$ and $\lambda$ are at least $1/[128(n+1)^3]$ and $11/[2688(n+1)^3]$, respectively. The midpoint trajectory is within $r^n/[22(n+1)^2]$ of either trajectory in this example.

In general the midpoint has the exact shared endpoint and uniform error at most a constant times $r^n/(n+1)^2$ for each alternative. For each sufficiently small $\varepsilon>0$ one can choose $n=O(\log(1/\varepsilon))$ to make that error at most $\varepsilon$. Any estimate at the midpoint with the shared side data has the sum of its two errors at least the corresponding separation by the triangle inequality. This also holds after expectation for a randomized estimate. The lower order follows for both laws, with constants allowed to depend on the chosen floor. The input dimension grows with $n$.

### 27.3 The maximal gap mass

**Theorem 27.3 (Uniqueness at maximal gap mass).** In the specified window $J\le J_{\max}=25/512$. At equality $H(u)=(r-|u-1|)_+/2$ and both normalized laws are unique. A floor larger than $J_{\max}$ gives an empty class.

Proof. Integrate the two curvature representations on $[L,U]$. The hinge integral is $(v-L)^2/2$, and both curvature laws have mass one and mean one. Consequently

$$
2J=\operatorname{Var}(\kappa_{\rho,\sigma})-\operatorname{Var}(\kappa_{Q,P})
\le r^2.
$$

Equality requires input variance $r^2$, which forces the input law onto $\{L,U\}$ with equal weights by the mean. It also requires zero output variance, so the output law is $\delta_1$. Their hinge difference gives the stated tent. Equal reference weights with likelihoods $L,U$ and erasure, tensored with $I_2/2$ as above, attain equality with faithful states. Normalizing the tent and its $u^{-1}$ reweighting then determines both laws.

### 27.4 Sources and scope

This section records the independently checked ordinary proof *The sharp cubic logarithmic rate with a lower bound on physical gap mass*. The entropy identity is (24.2), the finite-difference input is Theorem 26.1, and (27.2) uses the moment extraction of Theorem 26.2, also used for compactification in §26.4. The earlier bounded-support moment methods of Weihao Kong and Gregory Valiant are cited in §26.5. Here the curvature representation integrates the Lipschitz test twice, and the order-three Jackson construction applies to that integral. Formal coverage belongs to the separate main-repository ledger. $C(2)$, $C(3)$ and threshold compression remain open. [Kong–Valiant, arXiv:1602.00061v5, §4](https://arxiv.org/abs/1602.00061v5)

## 追加锚（本行以下为增补区）


## 28. Exact collective reverse deficiency for a two-flag ordinary Petz experiment

Let $T$ trace out a two-valued flag from a joint system of dimension four, retaining a qubit with Pauli matrices $X,Z$. For $0<a,b<1$ put $c=\sqrt{1-a^2}$ and take the faithful reference $\sigma$ and source $\rho$ with blocks $\sigma_\pm=(I\pm aZ)/4$ and $\rho_\pm=(I+bX)/4$. Write $Y=\mathcal R_{\sigma,T}(T\rho)$ for the ordinary Petz state. Since $T\sigma=I/2$, each recovered block is $2\sqrt{\sigma_\pm}\,(T\rho)\sqrt{\sigma_\pm}$. In the $Z$ basis this leaves the diagonal of $\sigma_\pm$ and multiplies the source off-diagonal by $c$. Thus

$$
Y_\pm=\frac{I+cbX\pm aZ}{4},\qquad
T\rho=\frac{I+bX}{2},\qquad TY=\frac{I+cbX}{2}.
$$

These states are faithful since the recovered normalized blocks have squared Bloch length $a^2+c^2b^2<1$. Use natural logarithms and $D(A\|B)=\operatorname{Tr}A(\log A-\log B)$. The source is its retained state tensored with a fair flag. Its entropy contribution to the loss is $-\log 2$. The average expectation of the two reference block logarithms in $T\rho$ is $-\log 4+\log c$, since its two $Z$-basis probabilities are $1/2$. Subtracting the retained reference contribution gives the single-copy loss and squared residual

$$
\Delta=D(\rho\|\sigma)-D(T\rho\|T\sigma)=-\log c,\qquad
\|\rho-Y\|_1^2=a^2+(1-c)^2 b^2\le 2(1-c)<2\Delta.
$$

Here $\|H\|_1=\operatorname{Tr}|H|$ is the full trace norm. The residual follows by diagonalizing the difference of the two qubit blocks. The retained hypotheses are distinct already at one copy, with $\|T\rho-TY\|_1=(1-c)b>0$.

**Theorem 28.1 (Uniform collective Bayes risk limits).** Use one common label across $N$ copies, with targets $\rho^{\otimes N},Y^{\otimes N}$ and encoder $T^{\otimes N}$. Along any faithful sequence with $a\to0$, $N\Delta\to\lambda\in(0,\infty)$ and $N(1-b)\to0$, put $q=e^{-\lambda/2}$. The joint and retained minimum errors converge uniformly for prior $\pi\in[0,1]$ on $\rho$ to

$$
e_{\rm joint}(\pi)=\frac{1-\sqrt{1-4\pi(1-\pi)q}}{2},\qquad
e_{\rm ret}(\pi)=\min\{\pi,(1-\pi)q\}.
$$

Proof. Use $b=1$ as an auxiliary endpoint at each fixed $a$. The one-copy changes in full trace norm for $\rho,Y$ are $1-b,c(1-b)$, respectively. Tensor telescoping gives $N$ times these bounds, and applying the encoder contracts them. For a traceless Hermitian change $H$ and any effect $M$, $|\operatorname{Tr}MH|\le\|H\|_1/2$. Each prior-weighted error therefore changes by at most $N(1-b)/2$, uniformly in the effect and prior, and so do the two optima.

At the auxiliary endpoint, both source blocks are copies of the normalized pure state $P=(I+X)/2$ with weights $1/2$. The recovered normalized blocks are the pure states $Q_\pm=(I+cX\pm aZ)/2$. The unitary acting by $I$ in the plus flag and $X$ in the minus flag fixes $P$ and turns $Q_-$ into $Q_+$. After this conjugation the common fair flag can be discarded and reinserted by exact channels. The pure joint pair on $N$ qubits has squared overlap $q_N=((1+c)/2)^N$. The retained pair is diagonal in the $X$ basis. Only the all-plus string occurs under the source, and it has probability $q_N$ under recovery. The two laws reduce to $(1,0)$ and $(q_N,1-q_N)$ by recording this event. A common preparation channel draws the recovered string law conditioned on the recorded event or its complement, reconstructing both diagonal states.

The binary Holevo–Helstrom formula for states $A,B$ is $(1-\|\pi A-(1-\pi)B\|_1)/2$. For the pure pair the determinant of the contrast on its span is $-\pi(1-\pi)(1-q_N)$ and its trace is $2\pi-1$, giving the square root above with $q_N$. The two classical laws give the minimum above with $q_N$. Since $\log((1+c)/2)/(-\log c)\to-1/2$, one has $q_N\to q$. Joint continuity of the two formulas on the compact prior and overlap domain, and the uniform finite-$b$ estimate, give the result. For $0<\pi<1$ the joint error is strictly smaller than either term of the retained minimum. Indeed $e_{\rm joint}<\min(\pi,1-\pi)$ because $q<1$, and $e_{\rm joint}(1-e_{\rm joint})=\pi(1-\pi)q$ then gives $e_{\rm joint}<(1-\pi)q$.

**Theorem 28.2 (Attained binary reverse deficiency).** For a labeled experiment $(A_i)_i$ with retained states $(B_i)_i$, let its reverse deficiency be $\inf_{\mathcal R\ {\rm CPTP}}\max_i\|\mathcal R(B_i)-A_i\|_1$, where the same completely positive trace-preserving decoder serves every label. In the faithful limit of Theorem 28.1 this deficiency is

$$
\delta(q)=\frac{\sqrt{(1-q)(1+3q)}-(1-q)}{1+q}.
$$

For the reduced experiment with pure targets of squared overlap $q\in(0,1)$ and laws $(1,0),(q,1-q)$ the value is attained. At the auxiliary $N$-copy endpoint it is attained with $q_N$ in place of $q$.

Proof. A channel compressing to the span of the two target vectors and filling the orthogonal complement with a fixed state in that span fixes the targets and contracts their distances. In the span let $p,v$ be their unit Bloch vectors, so $p\cdot v=2q-1$. Set $m=1-q$, $s=|qp-v|=\sqrt{m(1+3q)}$ and $e=(qp-v)/s$. Prepare the states with Bloch vectors $p-\delta(q)e$ and $-e$ on outcomes $0,1$. The first is valid since $p\cdot e=m/s$ and $\delta(q)s\le s^2/(1+q)\le2m$. The second is pure. The two reconstructed Bloch vectors are $p-\delta(q)e$ and

$$
q(p-\delta(q)e)-me=v+\delta(q)e
$$

by $s=(1+q)\delta(q)+m$. Full trace norm between qubit states is Euclidean distance of their Bloch vectors, giving error $\delta(q)$ for both labels.

For the converse take $\pi=q/(1+q)$. The retained error is $\pi$ and the joint error is $(1-s/(1+q))/2$. A decoder of maximum full trace-norm error $D_{\max}$ allows the joint optimal effect to be pulled back to the retained system, increasing the error by at most $D_{\max}/2$. The retained-minus-joint gap at this prior equals $\delta(q)/2$, which gives the matching lower bound. The event measurement, the common fair flags and inverse controlled conjugation lift the preparation to the original auxiliary experiment. The exact reduction channels in both directions and contractivity preserve the optimum.

At finite $b$, for each decoder on the common input and output spaces, the change in its maximum error is bounded by the maximum target change plus the maximum retained change, by the triangle inequality and contractivity. This is at most $2N(1-b)$ and the bound passes to the infima. Continuity in $q$ proves the faithful limit.

**Proposition 28.3 (Independent recovered-reference entropy loss).** For the same physical states write $\Delta'=D(\rho\|Y)-D(T\rho\|TY)$, $r=\sqrt{1-c^2(1-b^2)}$ and $k=cb^2/r$. Then

$$
\Delta'=
\frac{(1+b)\log(1+cb)+(1-b)\log(1-cb)}{2}
-\frac{(1+k)\log(1+r)+(1-k)\log(1-r)}{2}.
$$

For every $\lambda,L>0$ there are faithful paths satisfying Theorem 28.1 with $\Delta'\to L$, $\Delta'/\Delta\to\infty$ and $\|\rho-Y\|_1^2/\Delta\to2$. The limiting risks and binary deficiency along these paths depend only on $\lambda$.

Proof. The source expectation of the spectral projections of $TY$ has weights $(1\pm b)/2$. The normalized recovered blocks have eigenvalues $(1\pm r)/2$ and Bloch axes $(cb,0,\pm a)/r$, giving source weights $(1\pm k)/2$. The source entropy difference and the fair-flag log normalization cancel, leaving the displayed retained-minus-joint cross-log formula.

As $a\to0$ and $b\to1$ jointly, set $\ell=\log(1/(1-b))$. Factor $1-r=(1-b)c^2(1+b)/(1+r)$ to isolate the term $(1-k)\ell/2$. The positive-eigenvalue log terms both tend to $\log 2$. The regular factor $c^2(1+b)/(1+r)$ tends to one, and $|(1-b)\log(1-cb)|\le(1-b)\ell\to0$. Since $b\le r\le1$, one has $0\le1-b^2/r\le1-b^2$, hence $|(1-k)-(1-c)|\ell\le (1-b^2)\ell\to0$. It follows that $\Delta'=(1-c)\ell/2+o(1)$.

Take $c=1-\varepsilon$, $a=\sqrt{1-c^2}$, $b=1-\exp(-2L/\varepsilon)$ and $N=\lfloor\lambda/\varepsilon\rfloor$ for sufficiently small $\varepsilon>0$. Then $N(1-b)\to0$, $N\Delta\to\lambda$ and $\Delta'\to L$ while $\Delta\to0$. Since $a^2=(1-c)(1+c)$ bounds the squared residual from below and $2(1-c)$ bounds it from above, the score tends to $2$.

**Theorem 28.4 (Three-label floor-attainment threshold).** Add the ordinary Petz state $\widetilde Y$ of the same source and encoder using the faithful reference with its two flag blocks exchanged. The two recovered states are distinct and $T\widetilde Y=TY$. In the faithful collective window of Theorem 28.1, the three-label reverse deficiency converges. Put $d=\sqrt{1-q^4}$ and let $q_\ast\in(0,1)$ be the unique solution of

$$
4(1-q_\ast)=(1+q_\ast)(1+q_\ast^2)^2.
$$

The limit equals $d$ for $\lambda\le-2\log q_\ast$, with a common decoder attaining $d$ in the limiting experiment. For $\lambda>-2\log q_\ast$ the limit is strictly larger than $d$ and than the deficiency of every two-label restriction. The actual ternary value in this strict regime remains open.

Proof. Swapping the reference flags swaps $Y$ and preserves the original loss $\Delta$. At $b=1$ the controlled conjugation of Theorem 28.1 gives the source $P$ and pure recovered states $Q_+,Q_-$, with a common fair flag. Their one-copy recovered vectors in the $X$ basis are $\sqrt{(1+c)/2}|+\rangle\pm\sqrt{(1-c)/2}|-\rangle$. At $N$ copies both overlaps with the source vector are $\sqrt{q_N}$ and the mutual inner product is $t_N=c^N$. The two recovered laws are both $(q_N,1-q_N)$ after the exact reduction, and the source law is $(1,0)$. The same finite-$b$ comparison of decoder objectives applies simultaneously to all three labels, since flag swap preserves the trace-norm bound for the recovered state.

Use parameters $q,t$ for the source's squared overlap with either recovered vector and their mutual inner product, taking $(q,t)=(q_N,t_N)$ at finite endpoint or $(e^{-\lambda/2},e^{-\lambda})$ in the limit. Define $u=(1+t)/2$, $v=(1-t)/2$ and express the recovered vectors as $\sqrt u\,|E\rangle\pm\sqrt v\,|O\rangle$ in their orthonormal even and odd directions. The source vector is orthogonal to $|O\rangle$ and its squared overlap with $|E\rangle$ is $h=q/u\le1$. Write $E,O,P_0$ for the rank-one densities of these directions and the source. The common reconstructed recovered state $W$ obeys a worst-error floor $d_t=\sqrt{1-t^2}$ by the triangle inequality, since the two recovered densities differ by $2d_t$ in full trace norm.

Suppose both recovered errors are at most $d_t$. For the Hermitian contraction $K=|E\rangle\langle O|+|O\rangle\langle E|$, the recovered expectations are $+d_t$ and $-d_t$. Applying $K$ to the positive-sign recovered density minus $W$ and to $W$ minus the negative-sign recovered density forces $\operatorname{Tr}KW=0$ and saturation in each norm test. For a saturated Hermitian contrast $H=H_+-H_-$, the nonnegative traces $\operatorname{Tr}((I-K)H_+)$ and $\operatorname{Tr}((I+K)H_-)$ sum to zero. This supports $H_\pm$ on the $\pm1$ eigenspaces of $K$, respectively. It follows that $W$ is supported on the span of $|E\rangle,|O\rangle$. The two radius-$d_t$ Bloch balls are tangent there, so $W=uE+vO$ is their unique common point.

If $A$ is the density prepared at outcome $0$, then $qA\le W$ because $W=qA+(1-q)B$ for the other preparation $B$. Thus $A$ is supported on the same span. Averaging by the sign change of $|O\rangle$ fixes $P_0$ and $W$, preserves feasibility and weakly decreases the source error. The averaged $A=xE+(1-x)O$ has

$$
\|A-P_0\|_1=1-x+\sqrt{(1+x)^2-4xh}.
$$

Indeed the odd eigenvalue of $A-P_0$ is $1-x$, and the even block in the span of the source and $|E\rangle$ has trace $x-1$ and determinant $-x(1-h)$. The expression is nonincreasing on $[0,1]$. For $0<h<1$, the radicand exceeds $(1+x-2h)^2$ by $4h(1-h)$, which bounds the derivative above by zero. For $h=1$ the expression is $2(1-x)$. At $x=1$ the error is $2\sqrt{1-h}$ and $A=E$ is feasible since $q\le u$. Choosing $B=(uE+vO-qE)/(1-q)$ gives a density and attains the floor exactly when $2\sqrt{1-h}\le d_t$. The infimum is a minimum because one may project onto the span of the three target vectors, fill the orthogonal complement with a fixed state and minimize over the compact set of pairs of preparations. Failure of the inequality therefore implies strict excess.

For convergence, realize the endpoint vectors in a fixed three-dimensional space with source $\sqrt h\,|E\rangle+\sqrt{1-h}\,|F\rangle$ for a third orthonormal direction $|F\rangle$. Compression to the target span and re-embedding preserve the deficiency, including when the span has dimension two. Since $q_N\to q$ and $t_N=e^{-N\Delta}\to q^2$, these densities and the observed laws converge. Uniformly over the two preparations, the objective changes by at most the maximum target trace-norm change plus the maximum $\ell^1$ change of the laws. This proves convergence of the minima, and the faithful replacement bound carries it to the physical experiments.

For $t=q^2$, the condition $4(1-h)\le d_t^2$ simplifies to $4(1-q)\le(1+q)(1+q^2)^2$. On $[0,1]$ the left side decreases from $4$ to $0$ and the right side increases from $1$ to $8$, proving the unique threshold with the stated orientation in $\lambda$. Always preparing the midpoint attains deficiency $d$ for the two recovered labels alone. Each source–recovery pair has value $\delta(q)$ by Theorem 28.2. With $s=\sqrt{(1-q)(1+3q)}$, one has $(1+q)^2(1-q^2)-s^2=(1-q)q^2(3+q)>0$ and $\delta(q)<s/(1+q)<d$. This gives the strict separation.

### 28.5 Sources and scope

Section 15.4 studies a one-copy family of three Petz outputs from different sources at a fixed reference, with distinct retained states, equal-prior testing agreement and deficiency in the half-trace-norm convention. The collective family here uses one source as a label and two ordinary recoveries from different references as the other labels. Its two recovered retained laws coincide and its deficiency uses full trace norm.

The ordinary partial-trace recovery formula is the finite-dimensional specialization of Petz's channel formula, implemented locally at `partialTracePetz_joint` in `D5/S3/Quantum/Recovery/BKMFlagRefinementPetz.lean`. The testing formula is the Holevo–Helstrom binary minimum-error formula. Frenkel's relative-entropy integral and Jenčová's recoverability via hypothesis testing give related interfaces. [Petz, *Sufficiency of channels over von Neumann algebras*, QJM 39 (1988), 97–108](https://doi.org/10.1093/qmath/39.1.97) · [Helstrom, *Detection theory and quantum mechanics*, Information and Control 10 (1967), 254–291](https://doi.org/10.1016/S0019-9958(67)90302-6) · [Frenkel, *Integral formula for quantum relative entropy implies data processing inequality*, arXiv:2208.12194v4, Theorem 6](https://arxiv.org/abs/2208.12194v4) · [Jenčová, *Recoverability of quantum channels via hypothesis testing*](https://doi.org/10.1007/s11005-024-01775-2)

This chapter records the repo-derived mathematical proof *Exact collective reverse deficiency for a two-flag ordinary Petz experiment*, research file `petz-recovered-reference-collective-deficiency.txt` (SHA-256 `758cc1a8b5b8c4625d958b7e813af0d960cddb725173683cfb1ebc3ad11934cb`), approved in independent read-only Codex CLI review `6b0ce052a46b2e23a86e4fed`, attempt 1. The single-copy identities have uncompiled Lean drafts, including `PetzRecoveredReferenceLoss.draft.lean`, and binary kernel development is separate. The validation here is mathematical review. The general $C(2)=6$ question remains open.

## 追加锚（本行以下为增补区）


## 29. Large-window reverse deficiency and composite testing for three Petz labels

Use the source $\rho$, the ordinary Petz recovery $Y$, and the recovery $\widetilde Y$ with the reference flags swapped, as in §28 and Theorem 28.4. A single label specifies all $N$ copies. The retained system is the output of $T^{\otimes N}$. The reverse deficiency is the infimum over one CPTP decoder of its maximum error over the labels, measured in the full trace norm $\|H\|_1=\operatorname{Tr}|H|$. [Theory PR #87](https://github.com/the-omega-institute/trureturing-source-theories/pull/87)

At the auxiliary pure endpoint $b=1$ of §28, controlled $X$ on the minus flag leaves the source fixed and gives a common fair flag independent of the qubit. On discarding that flag the source vector is $|+\rangle^{\otimes N}$ and the alternatives tensor the vectors $\sqrt{(1+c)/2}|+\rangle\pm\sqrt{(1-c)/2}|-\rangle$. Their squared overlaps with the source and their mutual inner product are, respectively,

$$
q_N=\left(\frac{1+c}{2}\right)^N,\qquad t_N=c^N,\qquad c=\sqrt{1-a^2}.
$$

In the retained $X$-basis laws, the event that all copies are plus gives $(1,0)$ for the source and $(q_N,1-q_N)$ for both recoveries. Given that event or its complement, the corresponding conditional recovered law reconstructs the original diagonal states for all labels. On the joint side the fair flags can be reinserted and the controlled conjugation inverted. These exact channels in both directions preserve testing by effect pullback and reverse deficiency by composition and trace-norm contractivity. We may restrict to the span of the joint target vectors. For decoding, compress to the span and send the complement to a fixed density in it. For testing, compress effects and lift them by zero extension.

Write $(q,t)=(q_N,t_N)$ at finite $N$ and use $(q,t)=(e^{-\lambda/2},e^{-\lambda})$ in the limiting experiment of Theorem 28.4. Put $u=(1+t)/2$, $v=(1-t)/2$ and $h=q/u$, with subscripts $N$ for the physical endpoint. The normalized sum and difference of the alternative vectors give orthonormal vectors $|E\rangle,|O\rangle$, with alternatives $\sqrt u\,|E\rangle\pm\sqrt v\,|O\rangle$. The source has vector $|p\rangle=\sqrt h\,|E\rangle+\sqrt{1-h}\,|F\rangle$ since its overlaps with the alternatives are equal and positive. Here $|F\rangle$ is the normalized orthogonal source component when $h<1$. Write $P,Q_\pm$ for the three densities and $E,O,F$ for the direction projectors. AM–GM gives $t_N\le q_N^2$. Strict convexity of $x\mapsto x^N$ on $[c,1]$ for $N>1$ gives $q_N<u_N=(1+t_N)/2$. For $N=1$ one has $q_1=u_1$ and the target span is two-dimensional, with $P=E$.

**Theorem 29.1 (Uniform large-window reverse deficiency).** For the reduced endpoint experiment let $\delta_3(q,t)$ be the three-label reverse deficiency. For $0<q<1$, $0\le t\le q^2$ and $q\le u$, it satisfies

$$
\begin{aligned}
L(q,t)&=\frac{1-t+(1+t)q(1-h)}{1+uq}\le\delta_3(q,t),\\
\delta_3(q,t)&\le\max\left\{1,\frac q2+\sqrt{1-t^2+q^2(v-t/2)^2}\right\},\\
1+\frac q2-\frac72q^2&\le\delta_3(q,t)\le1+\frac q2+\frac18q^2.
\end{aligned}
$$

The largest two-label deficiency is $\sqrt{1-t^2}$. At $N=1$ the three-label deficiency equals this value. In the iterated critical window, first take the limit of Theorem 28.4 at fixed $\lambda$ and then send $\lambda$ to infinity. The limiting three-label value is $1+\tfrac12 e^{-\lambda/2}+O(e^{-\lambda})$. For the faithful physical experiment, write $\delta_{3,b,N}$ for the three-label value and $\delta_{2,b,N}^{\max}$ for the largest pair value. As $q_N\to0$ with $N(1-b)=o(q_N)$,

$$
\delta_{3,b,N}=1+\tfrac12 q_N+o(q_N),\qquad
\frac{\delta_{3,b,N}-\delta_{2,b,N}^{\max}}{q_N}
=\frac12+O\left(q_N+\frac{N(1-b)}{q_N}\right).
$$

Proof. When $h=1$, one may adjoin a direction $F$ for the bounds because compression with a fixed replacement density and inclusion in the larger space give equal optima. For preparations $A,B$ on outcomes $0,1$ let $W=qA+(1-q)B$ and let $e$ be their worst error. The effect estimate $|\operatorname{Tr}SH|\le\|H\|_1/2$ for $0\le S\le I$ and traceless Hermitian $H$ gives $\operatorname{Tr}FA\ge1-h-e/2$. Applying it with $Q_+,Q_-$ to their respective contrasts with $W$ and averaging gives

$$
e\ge2\bigl(1-\operatorname{Tr}W(uE+vO)\bigr)
\ge 1-t+(1+t)\operatorname{Tr}FW
\ge 1-t+(1+t)q(1-h-e/2).
$$

The middle bound uses $u\ge v$ and $\operatorname{Tr}W(E+O)\le1-\operatorname{Tr}WF$. This yields $L(q,t)$. For the upper bound choose $A=(E+F)/2$ and $B=uE+vO$. The source error is $1$ since $A-P$ has eigenvalues $\pm1/2$ in the even span. The $F$ component of $W-Q_\pm$ contributes $q/2$. The $E,O$ block has diagonal $(-qt/2,-qv)$, off-diagonal $\mp\sqrt{uv}$, and negative determinant $v(q^2t/2-u)$. Its eigenvalues have opposite signs, so their difference is the square root in the upper bound. The identity

$$
L(q,t)-(1+q/2)=
\frac{-t(1-q/2)-(2+u/2)q^2}{1+uq}
$$

and $0\le t\le q^2$, $u\le1$ give the uniform lower estimate. Since $|v-t/2|=|1/2-t|\le1/2$, the upper estimate follows from $\sqrt{1+q^2/4}\le1+q^2/8$.

The recovered pair has identical retained laws and joint distance $2\sqrt{1-t^2}$, so the triangle inequality and the midpoint preparation give its exact deficiency. Each source–recovery pair has the value of Theorem 28.2. It is below $\sqrt{1-q^2}\le\sqrt{1-t^2}$ because $(1+q)^2(1-q^2)-(1-q)(1+3q)=(1-q)q^2(3+q)>0$. At $N=1$ the preparations $E,O$ give source error zero and the recovered midpoint $uE+vO$ in the physical two-dimensional span, attaining the pair floor. Since $1-\sqrt{1-t^2}=O(q^4)$ uniformly, the endpoint excess over the largest pair is $q/2+O(q^2)$. Substituting $q=e^{-\lambda/2}$ gives the iterated limit.

For the faithful comparison, the one-copy changes in full trace norm when replacing $b$ by $1$ are $1-b$ for the source and $c(1-b)$ for either recovery by the block formulas of §28. Tensor telescoping bounds each target change by $N(1-b)$ and partial trace gives the same marginal bound. For each decoder the two maximum errors differ by at most $2N(1-b)$ by contractivity and the triangle inequality. Infima preserve this bound for the three labels and for each pair, and taking the largest pair value preserves it again. Applying the uniform endpoint estimates yields the faithful assertions in the actual overlap scale $q_N$.

**Theorem 29.2 (Exact endpoint composite type-II errors).** Use one effect $S$ to accept the source against both recoveries. For $0\le\varepsilon\le1$, the type-I error is $1-\operatorname{Tr}SP$ and the type-II error is $\max_{\pm}\operatorname{Tr}SQ_\pm$ on the joint system, with the analogous definitions on the retained system. Minimize type-II subject to type-I at most $\varepsilon$. The endpoint optima for every $N\ge1$ are

$$
\beta_{\mathrm{joint},1,N}(\varepsilon)
=u\left(\sqrt{(1-\varepsilon)h}-\sqrt{\varepsilon(1-h)}\right)_+^2,\qquad
\beta_{\mathrm{ret},1,N}(\varepsilon)=q(1-\varepsilon),
$$

where $z_+=\max(z,0)$ and $(q,t)=(q_N,t_N)$.

Proof. Averaging $S$ with its conjugate under the sign flip of $|O\rangle$ preserves source acceptance and makes both alternative acceptances equal to their previous average. Thus the minimax cost is the simple cost against $uE+vO$. Compression to the even span preserves source acceptance and only decreases the cost, which becomes $ux$ with $x=\langle E|S|E\rangle$. Let $\gamma=1-\varepsilon$ and $y=\langle p|S|p\rangle\ge\gamma$. Splitting the overlap using $S$ and $I-S$ and applying Cauchy–Schwarz to their positive square roots gives

$$
\sqrt h\le\sqrt{xy}+\sqrt{(1-x)(1-y)}.
$$

When $0<h<1$ and $\varepsilon<h$, the right side is the cosine of the difference of $\arccos\sqrt x$ and $\arccos\sqrt y$. Hence $\arccos\sqrt x\le\arccos\sqrt h+\arccos\sqrt\gamma<\pi/2$. The resulting lower bound on $x$ is attained by projection onto $\sqrt\gamma\,|p\rangle+\sqrt{1-\gamma}\,|p_\perp\rangle$, where $|p_\perp\rangle=-\sqrt{1-h}\,|E\rangle+\sqrt h\,|F\rangle$. This effect has source acceptance $\gamma$ and $E$ acceptance $(\sqrt{\gamma h}-\sqrt{(1-\gamma)(1-h)})^2$. For $h<1$ and $\varepsilon\ge h$, the effect $\gamma F/(1-h)$ is feasible and gives zero cost. At $h=1$ the source density is $E$ and the effect $\gamma E$ gives cost $u\gamma$ in the two-dimensional experiment. The retained law forces acceptance at outcome $0$ to be at least $\gamma$. Accepting with probability $\gamma$ there and rejecting outcome $1$ attains $q\gamma$.

**Theorem 29.3 (Faithful composite testing at the overlap scale).** Write $\beta_{b,N}$ for either the joint or retained optimum of the faithful experiment, and $\beta_{1,N}$ for its corresponding endpoint optimum. For $d_N=N(1-b)/2$ and $d_N\le\varepsilon\le1$,

$$
\beta_{1,N}\bigl(\min\{1,\varepsilon+d_N\}\bigr)-d_N
\le\beta_{b,N}(\varepsilon)\le\beta_{1,N}(\varepsilon-d_N)+d_N.
$$

If $q_N\to0$, $d_N=o(q_N)$ and $\varepsilon_N/q_N\to s\in(0,\infty)$, then

$$
\frac{\beta_{\mathrm{joint},b,N}(\varepsilon_N)}{q_N}
\longrightarrow\frac{(\sqrt 2-\sqrt s)_+^2}{2},\qquad
\frac{\beta_{\mathrm{ret},b,N}(\varepsilon_N)}{q_N}
\longrightarrow1.
$$

Proof. The trace-norm bounds of Theorem 29.1 give probability changes of at most $d_N$ for each effect and each label on the same physical spaces. A faithful-feasible effect is endpoint-feasible at the enlarged allowance, giving the lower bound. For the upper bound use the common endpoint-optimal effect at $\varepsilon'=\varepsilon-d_N$, lifted to the physical space. For $h<1$ this uses the tilted projection when $\varepsilon'<h$ and the effect $(1-\varepsilon')F/(1-h)$ when $\varepsilon'\ge h$. At $h=1$ use $(1-\varepsilon')E$. The retained test randomizes on the all-plus event at the same stricter allowance.

For $r=\varepsilon/q_N$ the scaled endpoint joint expression is exactly

$$
\frac{\beta_{\mathrm{joint},1,N}(r q_N)}{q_N}
=\left(\sqrt{1-rq_N}-\sqrt{r(u_N-q_N)}\right)_+^2.
$$

Since $t_N\le q_N^2$, one has $u_N-q_N=1/2+O(q_N)$. The scaled joint expression differs from $(1-\sqrt{r/2})_+^2$ by $O_R(q_N)$ uniformly for $0\le r\le R$ with fixed $R<\infty$, using the square roots on the displayed arguments and the Lipschitz bound for the squared positive part on bounded intervals. The scaled retained expression is $1-rq_N$. The comparison shifts $r$ by at most $d_N/q_N$ and allows an additive error of $d_N/q_N$ in scaled cost. For the stated sequences both shifted arguments tend to $s$ and continuity gives the limits, including at $s=2$. For $s>2$ the stricter allowance eventually exceeds $h_N$ since $h_N/q_N\to2$, so the faithful joint cost is at most $d_N$.

**Proposition 29.4 (Positive very small type-I allowance).** At zero allowance both faithful optima equal $1$, while both pure endpoint optima equal $q_N$. There are strictly positive allowances $\varepsilon_N=o(q_N)$ for which both faithful optima tend to $1$ even along paths with $q_N\to0$ and $d_N=o(q_N)$.

Proof. For a full-rank source $A$, $\operatorname{Tr}(I-S)A=0$ forces $S=I$. At the endpoint set $\varepsilon=0$ in Theorem 29.2. For $0<b<1$, let $m_N=((1-b)/4)^N$ be the least eigenvalue of the faithful joint source and set $\varepsilon_N=q_Nm_N>0$. On the retained space the least source eigenvalue is $((1-b)/2)^N\ge m_N$. Thus on either space every feasible $S$ has $\operatorname{Tr}(I-S)\le\varepsilon_N/m_N=q_N$. Every alternative density $B$ obeys $B\le I$, so $\operatorname{Tr}SB\ge1-q_N$. The identity effect gives the upper bound $1$. The fact that $q_N\to0$ forces $N\to\infty$ since $q_N>2^{-N}$. Thus $m_N\le4^{-N}\to0$, proving $\varepsilon_N/q_N\to0$ even under the additional condition $d_N=o(q_N)$.

### 29.5 Sources and scope

This chapter records the mathematical proofs from the repo-derived research note *petz-three-state-large-window.txt* (SHA-256 1d5261f52ca48646de2699d3febdbbd0af142c57e4f65722b20793a6feaae88a). Independent analytic review 6b0ce56c2e49d3d705ab52cb, attempt 1, checked the bounds and formulas and identified the two-dimensional one-copy case and the zero-cost effect branch in the faithful comparison. Both corrections are included here. Lean formalization and frozen coverage of the four claims remain outstanding. The exact three-label deficiency above the pair floor and its next asymptotic coefficient remain open here, as does the general faithful testing limit below the overlap scale.

## 追加锚（本行以下为增补区）

## 30. Predetermined, adaptive and collective Fisher information for two Petz biases

Use the two ordinary Petz recoveries $Y,\widetilde Y$ of §§28–29, obtained from the same source with the two flag-swapped references. With $0<a,b<1$, set $c=\sqrt{1-a^2}$, $s=cb$ and $Y_\theta=((1+\theta)Y+(1-\theta)\widetilde Y)/2$ for $-1\le\theta\le1$. Conjugating by $X$ on the minus flag gives the qubit $\omega_\theta=(I+sX+a\theta Z)/2$ tensored with an independent fair flag. Averaging each conjugated effect over the flag gives an equivalent qubit effect. Conversely, tensor each qubit effect with the flag identity and undo the conjugation to implement it physically, including on blocks and at each adaptive step. The retained state is $(I+sX)/2$ for every $\theta$, so its Fisher information is zero at every copy count. [Theory PR #88](https://github.com/the-omega-institute/trureturing-source-theories/pull/88)

Fix $0<\theta_0<1$. The nominal magnitude $\theta_0$ is known and the sign is unknown when the protocol is chosen. Information is for the local parameter $\theta$ at $+\theta_0$ and $-\theta_0$, with every design choice held fixed as a function of the observed history. Write $I_N^{\rm prod}, I_N^{\rm ad}, I_N^{\rm coll}$ for the suprema of the smaller of the two classical Fisher informations over predetermined products, adaptive single-copy measurements and unrestricted collective measurements, respectively. The adaptive class allows arbitrary measurable classical feedback and parameter-independent randomization, measuring each fresh copy and discarding it with no quantum storage.

Put $k=a^2\theta_0^2$. The pointwise single-copy symmetric logarithmic derivative (SLD) information at either sign is

$$
Q=\frac{a^2(1-s^2)}{1-s^2-k}.
$$

For Bloch vector $\boldsymbol r=(s,0,a\theta)$ the faithful qubit SLD information is $|\dot{\boldsymbol r}|^2+(\boldsymbol r\cdot\dot{\boldsymbol r})^2/(1-|\boldsymbol r|^2)$. The SLD spectral measurement attains it at a specified sign. The sum of the centered one-copy SLDs is an SLD on the tensor power and has information $NQ$, an upper bound for every $N$-copy POVM. For the limiting claims use the faithful finite-information window

$$
a\to0,\qquad N(-\log c)\to\lambda\in(0,\infty),\qquad N(1-b)\to0.
$$

Thus $Na^2\to2\lambda$, $(1-s)/a^2\to1/2$ and $Q/a^2\to q=1/(1-\theta_0^2)$.

### 30.1 Predetermined product information

**Theorem 30.1 (Exact common product design).** For every $N$, $I_N^{\rm prod}=NC$, where $C$ also bounds the sign-averaged information of any one-copy POVM and

$$
C=\begin{cases}
a^2/(1-k),& k\le(1-s)/(1+s),\\
a^2(1-s)/(2(\sqrt{k(1-s^2)}-k)),& k>(1-s)/(1+s).
\end{cases}
$$

In the faithful window, $I_N^{\rm prod}\to2\lambda c_0$, with $c_0=1$ for $\theta_0\le1/2$ and $c_0=1/[4\theta_0(1-\theta_0)]$ for $\theta_0>1/2$.

Proof. Write a qubit effect as $w(I+xX+yY_{\rm P}+zZ)$, with $Y_{\rm P}$ the Pauli matrix, the Bloch vector of length at most one, the weights summing to one and their weighted Bloch vector vanishing. The outcome contributes $wa^2z^2/(1+sx+a\theta z)$ to information. Its sign average increases with $z^2$ at fixed $x$. Splitting each weight equally between $(x,0,\pm\sqrt{1-x^2})$ preserves completeness and gives equal information at the two signs. The maximum sign average divided by $a^2$ is therefore the maximum mean of $f(x)=(1-x^2)(1+sx)/D(x)$ over mean-zero laws on $[-1,1]$, where $D(x)=(1+sx)^2-k(1-x^2)>0$. For general POVMs the same calculation uses effect densities with respect to the half-trace measure.

In the first branch the tangent $f(0)+f'(0)x$ majorizes $f$. Multiplication of the difference by $D(x)(1-k)^2$ gives $-x^2B(x)$, where $B$ is affine with endpoint values $B(\pm1)=(1\pm s)^2[k(1\pm s)-(1\mp s)]\le0$. The mean is bounded by $f(0)=1/(1-k)$ and the Pauli $Z$ projections attain it.

In the second branch set $r=(1+x)/(1+sx)$. The ratio $f(x)/(1-x)$, extended at $x=1$, becomes $r/[1-kr(2-(1+s)r)/(1-s)]$. Its derivative has the sign of $1-k(1+s)r^2/(1-s)$, so its maximum occurs at $r_\star=\sqrt{(1-s)/(k(1+s))}<1$. The maximizing value is $C/a^2$ and $x_\star=(r_\star-1)/(1-sr_\star)<0$. The bound $f(x)\le(C/a^2)(1-x)$ has mean $C/a^2$. It is attained by two effects with directions $(x_\star,0,\pm\sqrt{1-x_\star^2})$, each of weight $1/[2(1-x_\star)]$, and the effect with direction $(1,0,0)$ of weight $-x_\star/(1-x_\star)$. The weights sum to one and the weighted Bloch vector is zero.

Repeating the attaining common POVM gives $NC$ at both signs. For any predetermined sequence, the sign average of the sum of the copy informations is at most $NC$. Conditioning on the independent seed extends the bound to randomized predetermined designs. In the window, $(1-s)/(a^2(1+s))\to1/4$. At $\theta_0=1/2$ the first branch applies at every finite point because this ratio exceeds $1/(1+c)^2>1/4$. Substitution in the respective formulas gives $C/a^2\to c_0$.

### 30.2 Classical feedback and its collective gap

**Theorem 30.2 (Adaptive separation).** At any finite $N$,

$$
I_N^{\rm ad}\le NQ-(Q-C)\sum_{i=0}^{N-1}
\left(1-\sqrt{1-(1-k)^i}\right).
$$

In the faithful window set $\kappa=2\lambda\theta_0^2$ and $u=\sqrt{1-e^{-\kappa}}$. A common two-stage policy gives the strict lower separation in

$$
2\lambda c_0<\liminf I_N^{\rm ad}\le\limsup I_N^{\rm ad}
\le2\lambda\bigl[q-(q-c_0)J(\kappa)\bigr]<2\lambda q,
\qquad
J(\kappa)=\int_0^1\left(1-\sqrt{1-e^{-\kappa v}}\right)\,dv
=\frac{2(u-\log(1+u))}{\kappa}.
$$

Proof. Let $P_\pm^i$ be the history laws after $i$ copies, including the independent classical random seed. At each history $h$ the same POVM $M_h$ serves both signs. Its conditional outcome density relative to the half-trace measure is uniformly bounded below near either sign at fixed faithful $a,b$, by twice the least eigenvalue of the qubit state. The derivative of the density is bounded by the affine state formula. The joint score is the sum of the conditional scores, which have conditional mean zero, so total information is the sum of their expected conditional informations. Including the seed gives an upper bound also when the reported transcript omits it.

The conditional deficits $D_\pm(h)=Q-I_{\pm\theta_0}(M_h)$ are nonnegative, and $D_+(h)+D_-(h)\ge2(Q-C)$ by Theorem 30.1. At step $i+1$ the sign-averaged deficit is therefore at least $(Q-C)\int\min(dP_+^i,dP_-^i)$. The prefix implements a POVM on the first $i$ copies, so data processing bounds its total variation by trace distance, defined as half the trace norm of the state difference. For $\omega_\pm=\omega_{\pm\theta_0}$ the squared Uhlmann fidelity is

$$
F(\omega_+,\omega_-)=\operatorname{Tr}(\omega_+\omega_-)
+2\sqrt{\det(\omega_+)\det(\omega_-)}=1-k.
$$

Fidelity multiplies on tensor products. With the upper Fuchs–van de Graaf bound this gives

$$
\begin{aligned}
\operatorname{TV}(P_+^i,P_-^i)
&\le \tfrac12\|\omega_+^{\otimes i}-\omega_-^{\otimes i}\|_1
\le \sqrt{1-(1-k)^i},\\
\int\min(dP_+^i,dP_-^i)
&=1-\operatorname{TV}(P_+^i,P_-^i)\ge1-\sqrt{1-(1-k)^i}.
\end{aligned}
$$

The overlap is one at $i=0$. Summation bounds the sign average and hence the smaller information. The average of the overlap lower bounds converges to $J(\kappa)$ by Riemann sums. Substituting $\sqrt{1-e^{-\kappa v}}$ gives the closed form. Here $q>c_0$ on both branches and $J(\kappa)>0$, giving a gap of at least $2\lambda(q-c_0)J(\kappa)$ to the collective limit in Theorem 30.3.

For the lower bound fix $0<t<1$ and $\max\{1/2,c_0/q\}<p_{\rm cut}<1$. Use the attaining common POVM for the first $m=\lfloor tN\rfloor$ copies and compute the exact posterior of the two nominal signs under an equal design prior. When its larger value is at least $p_{\rm cut}$, use the selected sign's SLD spectral measurement for each remaining copy. Otherwise continue with the common POVM. Conjugation by $X$ and outcome relabeling exchange the two signs and preserve the policy, so its two informations coincide. Given a confident history, the posterior-weighted second-stage information per copy is at least $p_{\rm cut}Q$. On other histories it is $C$. Thus the policy improves on $NC$ by at least

$$
(N-m)\Pr_{\rm mix}(\mathrm{confident})\,(p_{\rm cut}Q-C).
$$

Write $L=\log(p_{\rm cut}/(1-p_{\rm cut}))$. Confidence is the event that the absolute log likelihood ratio is at least $L$, and by symmetry its probability under the equal mixture equals that under the plus sign. For $\theta_0\le1/2$, the $Z$-measurement log likelihood ratio at the plus sign is $(2K-m)\log((1+a\theta_0)/(1-a\theta_0))$, with $K\sim\operatorname{Bin}(m,(1+a\theta_0)/2)$. The binomial central limit theorem gives a normal limit $G$ with mean $4\lambda t\theta_0^2$ and variance $8\lambda t\theta_0^2$. The confidence probability has limit inferior at least $\Pr(G>L)>0$.

For $\theta_0>1/2$, the formula for $x_\star$ gives $(1+x_\star)/a^2\to u_0=1/[2(2\theta_0-1)]$. The probabilities of the two effects at $x_\star$ at the plus sign, divided by $a^2$, tend to

$$
d_\pm=\frac{1/2+u_0\pm\theta_0\sqrt{2u_0}}{4},\qquad d_+>d_->0.
$$

Positivity follows from $(1/2+u_0)^2-2\theta_0^2u_0=(u_0-1/2)^2+2(1-\theta_0^2)u_0>0$. The probabilities swap at the minus sign and the third probability is sign-independent. At the plus sign the two rare counts converge jointly to independent Poisson variables of means $\mu_\pm=2\lambda t d_\pm$, by the multinomial law of rare events. The log likelihood ratio is the finite-sample count difference times the log ratio of the two rare probabilities. For any integer $j$ with $j\log(d_+/d_-)>L$, the count pair $(j,0)$ is eventually confident and gives a limiting lower bound $e^{-(\mu_++\mu_-)}\mu_+^j/j!>0$. In either branch the prefactor $(N-m)(p_{\rm cut}Q-C)$ tends to $2\lambda(1-t)(p_{\rm cut}q-c_0)>0$. This proves the strict improvement.

### 30.3 Common collective block optimum

**Theorem 30.3 (Attainment with sublinear blocks).** In the same faithful window $I_N^{\rm coll}\to2\lambda q$. For any integers $\ell_N\to\infty$ with $\ell_N/N\to0$, a common three-outcome POVM on each block of $\ell_N$ copies attains this limit at both signs.

Proof. In the $X$ basis write the one-copy diagonal as $(1-w,w)$ and the off-diagonal entry as $z$, where $w=(1-s)/2$ and $z=a\theta/2$. For a block of $\ell\ge2$ let $e_j$ be the tensor vector with its sole minus at position $j$, $E$ the projection onto their span and $S$ the projection onto $\ell^{-1/2}\sum_j e_j$. Measure $(S,E-S,I-E)$. In the one-excitation subspace the diagonal entries are $(1-w)^{\ell-1}w$ and the off-diagonal entries are $(1-w)^{\ell-2}z^2$. With $U=(1-w)w$ and $V=z^2$, the first two outcomes have probabilities

$$
p_S=(1-w)^{\ell-2}[U+(\ell-1)V],\qquad
p_\perp=(1-w)^{\ell-2}(\ell-1)(U-V).
$$

Their derivatives are opposite with absolute value $(1-w)^{\ell-2}(\ell-1)a^2|\theta|/2$. The third outcome has zero derivative. As $\ell=\ell_N$ grows, $w/a^2\to1/4$ and $(1-w)^{\ell-2}\to1$. At either sign the two probabilities divided by $\ell a^2$ tend to $\theta_0^2/4$ and $(1-\theta_0^2)/4$, and the derivative magnitudes divided by $\ell a^2$ tend to $\theta_0/2$. The first two outcomes therefore contribute $1$ and $\theta_0^2/(1-\theta_0^2)$ in units of $\ell a^2$ to the Fisher information. Independent blocks add their informations and use $\ell_N\lfloor N/\ell_N\rfloor$ copies, a fraction tending to one. The physical lift above implements these projections with no dependence on $\theta_0$ or its sign. The additive SLD bound $NQ$ gives the matching collective upper limit.

### 30.4 Sources and scope

The physical recoveries and the loss $-\log c$ are those of §28, with the flag-swapped recovery of Theorem 28.4. The Fisher designs and separation are repo-derived ordinary proofs from *petz-two-flag-common-fisher-design.txt* (SHA-256 00bc348a92dda2c5de2888caec68d2129eb2dc9343448aa11fc0848fbd9b8135), *petz-adaptive-single-copy-fisher-separation.txt* (273f9ec192b4010c95acf4cd8e77db7bed13595b9f1f53beb169250c01c8d720) and *petz-collective-fisher-one-excitation.txt* (183b11fe1802a17507a65efe8f68f2441553f6a88a56361d8eef37f31da1cf91). Independent analytic review 6b0d00bed126886a7e0b7ac6, attempt 1, approved the strict separations and checked the common designs and the normalized trace-distance convention.

The literature inputs are the pointwise SLD measurement bound and attainment, the qubit SLD formula (Zhong et al., Eq. 11) and the trace-distance upper bound with squared fidelity. [Braunstein and Caves, *Statistical distance and the geometry of quantum states*, Phys. Rev. Lett. 72 (1994), 3439–3443](https://doi.org/10.1103/PhysRevLett.72.3439) · [Zhong, Sun, Ma, Wang and Nori, *Fisher information under decoherence in Bloch representation*, Phys. Rev. A 87 (2013), 022337](https://doi.org/10.1103/PhysRevA.87.022337) · [Fuchs and van de Graaf, *Cryptographic distinguishability measures for quantum-mechanical states*, IEEE Trans. Inf. Theory 45 (1999), 1216–1227](https://doi.org/10.1109/18.761271)

The Lean draft *PetzTwoFlagCommonFisherDesign.draft.lean* concerns the finite qubit POVM envelope, and the separate *PetzAdaptiveFisherChain.lean* source concerns the finite classical score and overlap argument. Formal coverage of the three physical theorems remains outstanding. The exact adaptive optimum within the bounds of Theorem 30.2 also remains open here.

## 追加锚（本行以下为增补区）

## 31. Common projective recovery of the SLD Fisher increment at every bias scale

This section extends §30.3 to the Fisher increment over Pauli $Z$ uniformly in the bias, using a joint readout of the $Z$ count and permutation symmetry.

### 31.1 Physical measurement and exact finite-block bounds

Use the faithful two-flag ordinary Petz family $Y_\theta$ of §§28 and 30, with $0<a,b<1$, $c=\sqrt{1-a^2}$, $s=bc$ and $|\theta|\le1$. The flag blocks are $(I+sX\pm a\theta Z)/4$. The fixed unitary $U$ that applies $X$ on the minus flag gives $\omega_\theta\otimes I_F/2$, where $\omega_\theta=(I+sX+a\theta Z)/2$ and $I_F$ is the flag identity. The unprocessed retained qubit is $(I+sX)/2$ at every $\theta$. Its readout alone has zero Fisher information at any copy count, as does the flag alone. Use Fisher information for the local parameter $\theta$, with the design held fixed and inward derivatives at the endpoints.

Put $p=(1+a\theta)/2$, $D=1-a^2\theta^2$, $R=D-s^2$ and $\tau=s^2/D$. Here $R=a^2(1-\theta^2)+c^2(1-b^2)>0$ even at $|\theta|=1$, so $0<\tau<1$. The one-copy $Z$ and symmetric logarithmic derivative (SLD) informations are respectively

$$
I_Z=\frac{a^2}{D},\qquad Q=\frac{a^2(1-s^2)}{R},\qquad
Q-I_Z=\frac{s^2a^4\theta^2}{DR}.
$$

**Theorem 31.1 (Common projective refinement).** For every integer $m\ge1$, let $\Pi_k$ project onto the words with $k$ plus signs in the $Z$ basis and let $P_{\rm sym}$ project onto the fully permutation-symmetric subspace. The joint projectors $P_{\rm sym}\Pi_k$ and $(I-P_{\rm sym})\Pi_k$ lift to a physical projective measurement on $m$ copies of $Y_\theta$. The measurement is independent of $\theta$ and has exactly equal information $I_m$ at the two signs of every magnitude. Its count marginal has information $mI_Z$, and

$$
(m-1)\tau^{2m-1}(Q-I_Z)\le I_m-mI_Z\le m(Q-I_Z).
\tag{31.1}
$$

At $\theta=0$ it gives $I_m=mI_Z=mQ$.

Proof. Every tensor permutation preserves the weight, and its group average is $P_{\rm sym}$, so $P_{\rm sym}$ commutes with each $\Pi_k$. The joint projectors are orthogonal and sum to the identity. Each projector $E$ lifts as $(U^{\otimes m})^\dagger(E\otimes I_{F^{\otimes m}})U^{\otimes m}$, with the qubit and flag factors grouped for the tensor product. On the qubits, $X^{\otimes m}$ exchanges $\omega_\theta^{\otimes m}$ and $\omega_{-\theta}^{\otimes m}$ and relabels $k$ as $m-k$ while preserving $P_{\rm sym}$. Thus the two laws agree after relabeling, and the local probability derivatives agree up to the sign from reversing the parameter.

The count $K$ is binomial with parameters $m,p$, so its information is $m(p')^2/[p(1-p)]=mI_Z$. In weight $k$ the invariant space is spanned by the normalized Dicke sum of the $\binom{m}{k}$ words. For a fixed row word there are $\binom{k}{j}\binom{m-k}{j}$ column words at $j$ exchanges of a plus and a minus. Each corresponding tensor matrix entry is $p^{k-j}(1-p)^{m-k-j}(s/2)^{2j}=p^k(1-p)^{m-k}\tau^j$. Taking the Dicke expectation and dividing by the count probability gives the conditional symmetric-outcome probability

$$
f_k(\tau)=\frac{\sum_{j=0}^{\min(k,m-k)}\binom{k}{j}\binom{m-k}{j}\tau^j}{\binom{m}{k}},
\qquad f_k(1)=1,\qquad A_k:=f_k'(1)=\frac{k(m-k)}m.
$$

Indeed $A_k$ is the expected number of elements of a uniform $k$-subset outside the fixed row's plus set, with inclusion probability $k/m$ at each of the $m-k$ sites. For $0<k<m$ both the constant and a positive-degree coefficient are positive, giving $0<f_k(\tau)<1$. At $k=0,m$ the conditional outcome is deterministic and adds zero information.

The conditional binary score has mean zero at each count. The Fisher chain rule therefore gives the exact increment

$$
I_m-mI_Z=(\tau')^2\sum_{k=1}^{m-1}\Pr(K=k)
\frac{f_k'(\tau)^2}{f_k(\tau)(1-f_k(\tau))},
\qquad \tau'=\frac{2a^2\theta s^2}{D^2}.
\tag{31.2}
$$

Nonnegative coefficients and degree at most $m$ give $f'_k(\tau)\ge\tau^{m-1}A_k$. The inequality $1-\tau^j\le j(1-\tau)$ gives $1-f_k(\tau)\le(1-\tau)A_k$. Since $f_k(\tau)\le1$, each quotient in (31.2) is at least $\tau^{2m-2}A_k/(1-\tau)$. Counting ordered plus-minus site pairs gives $\mathbb E[A_K]=(m-1)p(1-p)$. Using $p(1-p)=D/4$ and $1-\tau=R/D$ yields

$$
\frac{(\tau')^2p(1-p)}{1-\tau}=\tau(Q-I_Z),
$$

which gives the lower bound in (31.1). The qubit SLD formula in §30 gives $Q$. The sum of the one-copy SLDs is an SLD on the product and has squared expectation $mQ$ since each SLD has mean zero. The pointwise SLD bound on classical information gives the upper bound, including for physical POVMs because adjoining the independent fair flags leaves the SLD information unchanged. At zero bias $\tau'=0$ and $Q=I_Z$.

### 31.2 Uniform recovery and the sharp shrinking-bias coefficient

**Theorem 31.2 (All-bias SLD increment).** In the faithful window $a\to0$, $N(-\log c)\to\lambda\in(0,\infty)$ and $N(1-b)\to0$, take any integer block sizes $m=m_N\to\infty$ with $m/N\to0$. Apply Theorem 31.1 to $\lfloor N/m\rfloor$ disjoint blocks and the same physically lifted single-copy $Z$ readout to every remaining copy. Let $I_N^{\rm part}$ be the information of this partition. Then, uniformly for $0<|\theta|\le1$,

$$
\frac{I_N^{\rm part}-NI_Z}{N(Q-I_Z)}\longrightarrow1,
\qquad
\frac{I_N^{\rm coll}-NI_Z}{N(Q-I_Z)}\longrightarrow1,
$$

where $I_N^{\rm coll}$ is the common collective optimum of §30 at the nominal pair $\pm|\theta|$. At zero bias both informations equal $NQ$ exactly. For every nonzero shrinking magnitude $|\theta_N|\to0$, the common product optimum is eventually $I_N^{\rm prod}=NI_Z$ and

$$
\frac{I_N^{\rm part}-I_N^{\rm prod}}{\theta_N^2}\longrightarrow2\lambda,
\qquad
\frac{I_N^{\rm coll}-I_N^{\rm prod}}{\theta_N^2}\longrightarrow2\lambda.
\tag{31.3}
$$

Proof. The partition and the $r_N=N-m\lfloor N/m\rfloor$ remainder positions are fixed independently of the magnitude, the sign and all outcomes. The remainder uses identical projectors on each physical copy, reporting the product of the flag sign and the original qubit's $Z$ sign. Its information is $r_N I_Z$. Independent score variances add, so $I_N^{\rm part}-NI_Z=\lfloor N/m\rfloor(I_m-mI_Z)$, and the partition is exactly common. By (31.1) the first ratio is at least $(1-r_N/N)(1-1/m)\tau^{2m-1}$. The collective ratio is at least the partition ratio and at most one by the pointwise bound $NQ$.

In this window $Na^2\to2\lambda$ and $1-s^2=a^2+c^2(1-b^2)=O(1/N)$. Uniformly on $|\theta|\le1$, $1-\tau\le(1-s^2)/(1-a^2)$. Thus each ratio's deficit from one is bounded by

$$
\frac{r_N}{N}+\frac1m+(2m-1)\frac{1-s^2}{1-a^2}
=O\!\left(\frac1m+\frac mN\right).
$$

This bound applies even to arbitrarily small nonzero biases. At zero, the finite-block equality and the remainder give $NQ$, which also bounds the optimum. For shrinking bias, Theorem 30.1 applies in its $Z$ branch eventually because $(1-s)/(a^2(1+s))=(1-s^2)/[a^2(1+s)^2]\ge1/4$. In the same limit $D\to1$, $s^2\to1$ and $R/a^2=1-\theta_N^2+c^2(1-b^2)/a^2\to1$. Consequently

$$
\frac{N(Q-I_Z)}{\theta_N^2}=\frac{(Na^2)s^2}{D(R/a^2)}\longrightarrow2\lambda .
$$

The uniform squeeze gives (31.3), with sharpness from the collective SLD upper bound.

### 31.3 One-excitation comparison and provenance

For the $X$-basis one-excitation measurement of §30.3, let $w=(1-s)/2$ and $\eta=a^2\theta^2/(1-s^2)$. Its exact block efficiency relative to $mQ$ is $(1-w)^{m-2}(m-1)\eta/[1+(m-1)\eta]$ for $m\ge2$. The external outcome has zero score since the total one-excitation probability is $m(1-w)^{m-1}w$. Even optimized partitions of that measurement lose to the $Z$ product when $N\theta_N^6\to0$ along nonzero shrinking biases. The projective refinement in §31.1 keeps the $Z$ count and obtains the positive increment from the conditional symmetry readout, including in that regime.

Theorems 31.1–31.2 are repo-derived ordinary proofs from *petz-symmetry-assisted-fisher-all-biases.txt* (SHA-256 3c9533af34b857b831d75507687738e91721484ab3d1019444dbdde9dac697f7), approved by independent analytic review 6b0d034eb3fa6d5a7bfae619, attempt 1. The comparison uses *petz-one-excitation-shrinking-bias-block-scale.txt* (SHA-256 278b120be5d1c09985af228f75bc4e7d24879d89aa67333676b1cc5f26ae31d5), independently approved in review 6b0d02899ce971c9cf55c3ec, attempt 1. The literature input is the SLD formula and measurement bound cited in §30.4. Formal coverage of the new results remains outstanding.

## 追加锚（本行以下为增补区）

## 32. Gaussian–Poisson symmetry readout and reverse deficiency

This appendix extends the common physical readout of §31 from Fisher information to the whole record. It uses Theorem 17.2 for the full quantum targets on each sign pair. [§31, PR #91](https://github.com/the-omega-institute/trureturing-source-theories/pull/91)

### 32.1 Two-way limit of the physical record

**Theorem 32.1 (Uniform Gaussian–Poisson limit).** Use the faithful two-flag family $Y_{N,\theta}$ of §31 with $0<a_N,b_N<1$, $c_N=\sqrt{1-a_N^2}$ and $s_N=b_Nc_N$. Assume $a_N\to0$, $N(-\log c_N)\to\lambda\in(0,\infty)$ and $N(1-b_N)\to0$. For integers $m=m_N\to\infty$ with $m/N\to0$, record the total $Z$ count and the symmetry outcome on each of $B=\lfloor N/m\rfloor$ blocks using Theorem 31.1, and the lifted single-copy $Z$ outcomes on the remainder. Let $P_{N,\theta}$ be the law of this record. There are Markov kernels in both directions between this record and the experiment

$$
X\sim\mathcal N(\sqrt{2\lambda}\,\theta,1),\qquad
F\sim\operatorname{Pois}\big(\lambda(1-\theta^2)/2\big),\qquad X\perp F ,
\tag{32.1}
$$

with errors in total variation tending to zero uniformly on $[-1,1]$. Both kernels are independent of $\theta$. At $\theta=\pm1$ the limiting count is zero almost surely.

Proof. The fixed flag-dependent unitary of §31 gives the qubit $\omega_{N,\theta}=(I+s_N X_{\rm P}+a_N\theta Z_{\rm P})/2$ with an independent fair flag, where $X_{\rm P}$ and $Z_{\rm P}$ are Pauli matrices. Write $p=(1+a_N\theta)/2$, $\tau=s_N^2/(1-a_N^2\theta^2)$ and $h=1-\tau$. A block count $K$ is $\operatorname{Bin}(m,p)$. Conditional on $K=k$, a symmetry failure has probability $e_k=1-f_k(\tau)$ for the Dicke polynomial of §31.1, with $A_k=f_k'(1)=k(m-k)/m$. Set

$$
e_* = h\,\mathbb E A_K
    = \frac{m-1}{4}(1-s_N^2-a_N^2\theta^2).
$$

For $0\le j\le m$, the difference $jh-[1-(1-h)^j]$ lies in $[0,j(j-1)h^2/2]$ by summing $1-(1-h)^i\le ih$ over $0\le i<j$. The nonnegative Dicke coefficients therefore give

$$
\mathbb E|e_K-e_*|
\le h\,\mathbb E|A_K-\mathbb E A_K|+\tfrac m2 h^2\mathbb E A_K .
$$

Since $A_K=m/4-(K-m/2)^2/m$, its mean absolute deviation is at most $2[p(1-p)+m(p-1/2)^2]$. Uniformly in $\theta$, $h=O(N^{-1})$, $Na_N^2\to2\lambda$ and $N(1-s_N^2)\to2\lambda$. Coupling the flags conditional on the unchanged $Z$ data now replaces them by independent $\operatorname{Bern}(e_*)$ flags, independent of all $Z$ data, with whole-record error at most $B\mathbb E|e_K-e_*|=O(1/m+m/N)$.

In this comparison experiment the total $Z$ count $S_N$ and total failure count are independent with laws $\operatorname{Bin}(N,p)$ and $\operatorname{Bin}(B,e_*)$. Given the two totals, independent uniform subsets of the $N$ copy positions and $B$ block positions reconstruct the counts, remainder outcomes and flags. This is an exact parameter-independent reverse kernel for the comparison experiment. The failure count has Poisson approximation error at most $B e_*^2=O(m/N)$. Its mean $B e_*$ tends uniformly to $\lambda(1-\theta^2)/2$ because $B(m-1)/N\to1$. Two Poisson means can be compared by adding an independent count of mean equal to their difference. Embed the finite failure count into the nonnegative integers and clip to $B$ on return.

For $S_N$, jitter $(2S_N-N)/\sqrt N$ uniformly within its cell of width $2/\sqrt N$. Stirling's expansion on cell centers $|z|\le M$ gives cell density $(2\pi)^{-1/2}\exp[-(z-a_N\sqrt N\,\theta)^2/2]+o(1)$ uniformly for fixed $M$, since $p=1/2+O(N^{-1/2})$. The means converge uniformly to $\sqrt{2\lambda}\,\theta$. Integrating on bounded cells and using uniform binomial Chebyshev bounds and Gaussian tails gives convergence in total variation. Rounding to the nearest count cell, clipped at the two ends, exactly inverts the jitter on finite count laws. Total variation contracts under rounding. Combining these kernels with the two-total reduction and the whole-record bound gives (32.1) in both directions.

### 32.2 Exact reverse deficiency on a fixed sign pair

**Theorem 32.2 (Optimal common preparation).** Under Theorem 32.1, fix a known magnitude $0<\theta_0\le1$ and write

$$
\Delta_N(\theta_0)=\inf_{\mathcal R}\max_{\eta=\pm1}
 d_{\rm tr}\big(\mathcal R(P_{N,\eta\theta_0}),Y_{N,\eta\theta_0}^{\otimes N}\big),
 \qquad d_{\rm tr}(\rho,\sigma)=\tfrac12\|\rho-\sigma\|_1 ,
$$

where a single classical-to-quantum preparation $\mathcal R$ serves both signs. Put $x=\sqrt{2\lambda}\,\theta_0$, $c=e^{-x^2/2}$, $d=\sqrt{1-c^2}$, $\mu=(\mathcal N(x,1)+\mathcal N(-x,1))/2$ and $M(y)=\tanh(xy)$. For $A_\phi(y)=\sqrt{\cos^2\phi+M(y)^2\sin^2\phi}$,

$$
\lim_{N\to\infty}\Delta_N(\theta_0)=E(x)
=\tfrac12\max_{0\le\phi\le\pi/2}
\left[c\cos\phi+d\sin\phi-\mathbb E_\mu A_\phi(Y)\right]>0 .
\tag{32.2}
$$

At any maximizing angle $\phi$, the single limiting preparation sends observation $y$ to the logical qubit with Bloch vector

$$
\big(\cos\phi,\ 0,\ M(y)\sin\phi\big)/A_\phi(y).
\tag{32.3}
$$

Every maximizing angle is interior. At $\theta_0=0$ the common target can be prepared exactly.

Proof. Apply a common Hadamard after the exact fair-flag reduction. The qubit is then $(I+s_N Z_{\rm P}+a_N\theta X_{\rm P})/2$. In the notation of Theorem 17.2 the label is $\theta$, the longitudinal coefficient is $\kappa_N=s_N$ and its transverse scale is $a_N$. The source constraint holds because $a_N\le\sqrt{1-s_N^2}$. Equation (17.1) thus has $\nu=2\lambda$ and $\xi=\sqrt{2\lambda}$. Transport the theorem's two channels through flag reduction and restoration. The full limiting targets on the pair are coherent states $|\pm x/2\rangle$ with an independent Poisson count of mean $\lambda(1-\theta_0^2)/2$. The Poisson factor of (32.1) is also common to the two signs. Averaging over the input count and tracing out the output count can only decrease the error. Independently appending the common output count preserves it. These reductions include the deterministic count at $\theta_0=1$.

The coherent-state overlap has modulus $c$. Compressing to the span of the targets and replacing any orthogonal mass by a fixed state in the span is trace preserving and fixes the targets. In a real basis of the span the target Bloch vectors are $(c,0,\pm d)$. Reflect the observation and swap the targets, and average the resulting preparation with the original. Convexity makes the two errors equal and bounds them by the original worst error. Averaging the prepared matrices with their complex conjugates then gives planar Bloch vectors $(u(y),0,v(y))$ with $u$ even, $v$ odd and $u^2+v^2\le1$. The two Gaussian laws have densities $1\pm M$ relative to $\mu$. Thus the reconstructed Bloch vectors are $(U,0,\pm V)$ for $U=\mathbb E_\mu u(Y)$, $V=\mathbb E_\mu M(Y)v(Y)$, and the common error is half the Euclidean distance from $(U,V)$ to $(c,d)$.

In direction $n=(\cos\phi,\sin\phi)$ the support of the attainable $(U,V)$ is $\mathbb E_\mu A_\phi(Y)$ by pointwise maximization over the unit disk. Rule (32.3) realizes it at interior angles. Let $g(\phi)$ be the bracket in (32.2). The support gap $g(\phi)$ lower-bounds twice the reconstruction error. At $\phi=0$ it equals $c-1<0$. At $\phi=\pi/2$ it equals $d-[2\Phi(x)-1]>0$, where $\Phi$ is the standard normal distribution function and $2\Phi(x)-1=\mathbb E_\mu|M(Y)|$ is the Gaussian testing distance in total variation. The square $[-x,x]^2$ lies strictly inside its circumscribing disk up to the four corners, so its Gaussian mass $[2\Phi(x)-1]^2$ is strictly below the disk mass $1-e^{-x^2}=d^2$. The derivative of $A_\phi(Y)$ is bounded in absolute value by $1$ and tends to zero almost surely as $\phi\uparrow\pi/2$, since $M(Y)\ne0$ almost surely. Hence the left derivative of $g$ there is $-c<0$. A maximum lies in the interior, where differentiation of the support gives $g'(\phi)=n'(\phi)\cdot[(c,d)-(U,V)]$ for rule (32.3). Stationarity makes the error vector parallel to $n$, with positive component $g(\phi)$. Its length equals the support gap, proving attainment.

To transfer the optimum to finite $N$, compose the classical forward kernel, the limiting preparation with the common output count, and the quantum reverse channel. Contraction and the triangle inequality give $\Delta_N\le E(x)$ plus the errors of those two simulations. Conversely, compose the classical reverse kernel, any finite-$N$ preparation and the quantum forward channel to get $E(x)\le\Delta_N$ plus the errors in that direction. Both error sums tend to zero. The first composition gives a physical sequence attaining the limit. The full limiting trace distance $d$ strictly exceeds the readout distance even though §31 recovers the asymptotic SLD information increment.

### 32.3 Weak and large displacement

**Theorem 32.3 (Sharp asymptotics).** First take $N\to\infty$ at fixed $\lambda$ and fixed $\theta_0>0$ as in Theorem 32.2. Then vary $x=\sqrt{2\lambda}\,\theta_0$ in the resulting family of limiting experiments. For every maximizing angle $\phi_x$ in (32.2), as $x\downarrow0$,

$$
E(x)=\frac{x}{2}-\frac{3}{2^{8/3}}x^{5/3}+o(x^{5/3}),
\qquad \cos\phi_x\sim(x/2)^{1/3}.
\tag{32.4}
$$

As $x\to\infty$ in the limiting family, allowing $\lambda$ to grow,

$$
E(x)\sim\Phi(-x)\sim\frac{e^{-x^2/2}}{\sqrt{2\pi}\,x}.
\tag{32.5}
$$

Proof. Write $u=\cos\phi$, $v=\sqrt{1-u^2}$ and subtract the objective in (32.2) from $d$. This gives $2E(x)=d-\min_{0\le u\le1} L_x(u)$ with

$$
L_x(u)=d(1-v)+(1-c)u+\mathbb E_\mu[\sqrt{u^2+v^2M^2}-u] .
$$

All terms are nonnegative. Coupling $Y=Z+xS$ with a standard normal $Z$ and an independent fair sign $S$ yields $\mathbb E_\mu M^2\sim x^2$ and $\mathbb E_\mu M^4=O(x^4)$ by domination using $|\tanh(xY)|/x\le |Z|+1$ for $x\le1$. At the trial point $u=(x/2)^{1/3}$, the bound $\sqrt{u^2+t}-u\le t/(2u)$ gives $L_x=O(x^{5/3})$. Since $d(1-v)\ge du^2/2$ and $d\sim x$, every minimizing $u$ is $O(x^{1/3})$. On the event $1\le|Y|\le2$, whose probability is bounded below, $x/2\le|M(Y)|\le2x$ for small $x$. At a minimizer $v\ge1/2$ and the square-root increment equals $v^2M^2/(\sqrt{u^2+v^2M^2}+u)$. Its expectation is bounded below by a positive constant times $x^2/(u+x)$. Thus every minimizer also has $u$ bounded below by a positive constant times $x^{1/3}$.

For $u=r x^{1/3}$ with $r$ in compact subintervals of $(0,\infty)$, the Taylor error after $t/(2u)$ in the square-root increment is at most $t^2/(8u^3)$ in absolute value. With $t=v^2M^2$ this costs $O(x^4/u^3)=O(x^3)$ in expectation. Since $(1-c)u=O(x^{7/3})$ and $d(1-v)=du^2/(1+v)$, uniformly on those intervals

$$
L_x(r x^{1/3})/x^{5/3}=r^2/2+1/(2r)+o(1).
$$

The limiting function has unique minimum $3/2^{5/3}$ at $r=2^{-1/3}$. The localization and uniform expansion give the minimizing-angle asymptotic and (32.4), using $d=x+O(x^3)$.

For large $x$, put $q=\Phi(-x)$. Preparing the target selected by the sign of $Y$ incurs error $d q$ at either sign. The triangle inequality and contraction under any common preparation give $d\le 1-2q+2E(x)$. Therefore $q-(1-d)/2\le E(x)\le dq\le q$, with $1-d=e^{-x^2}/(1+d)=o(q)$ by the Gaussian tail asymptotic. This proves (32.5).

### 32.4 Sources and scope

These are repo-derived ordinary proofs. The independent analytic reviews below all recorded terminal approvals at attempt 1.

- Theorem 32.1 uses *petz-symmetry-readout-gaussian-poisson.txt* (SHA-256 345a0a869f7413715845aa73f4ce78bd7b5ec8410b002b9569fb66d502fe0939), review 6b0d049a9cd236beb5653687. The literature input is the bound for independent Bernoulli sums. [Le Cam, *An approximation theorem for the Poisson binomial distribution*, Pacific J. Math. 10 (1960), 1181–1197](https://doi.org/10.2140/pjm.1960.10.1181)
- Theorem 32.2 uses *petz-symmetry-readout-exact-binary-reverse-deficiency.txt* (SHA-256 86f13c8747fda4acf96bbd4a813baa10eb088de8e469586acb5098568aa20a03), review 6b0d055861c28bf69d3be68f, and the existing quantum channels of Theorem 17.2.
- Theorem 32.3 uses *petz-gaussian-reverse-deficiency-small-signal.txt* (SHA-256 6a80a1bc8ef53fc2b66a578bc63fb65e876d88394efd18fc9f28797e8b8e45fa), review 6b0d061a99e796b268943fd8.

Lean formalization of the new results remains outstanding.

## 追加锚（本行以下为增补区）

## 33. Common recovery for three labels of the symmetry readout

This appendix extends the joint readout and exact endpoint decoder of §32 to the labels $\theta=-1,0,+1$. [§32, PR #92, merge da9ff79a71583d7083746aa305c8aca2af1c5dfc](https://github.com/the-omega-institute/trureturing-source-theories/commit/da9ff79a71583d7083746aa305c8aca2af1c5dfc)

### 33.1 The limiting experiments and the classical threshold

Use the faithful two-flag family, scaling and physical record $P_{N,\theta}$ of Theorem 32.1. First take $N\to\infty$ at fixed $\lambda>0$ and put $x=\sqrt{2\lambda}$, $q=e^{-x^2/4}$ and $c=q^2$. Theorem 32.1 gives the readout law $\mathsf P_\theta$ of independent $Y\sim\mathcal N(x\theta,1)$ and $F\sim\operatorname{Pois}(x^2(1-\theta^2)/4)$. For the full quantum experiment, the fair-flag reduction and common Hadamard give the qubit $(I+s_N Z_{\rm P}+a_N\theta X_{\rm P})/2$. Apply the two-way channels of Theorem 17.2 with longitudinal coefficient $s_N$, transverse scale $a_N$ and $(\nu,\xi)=(2\lambda,x)$, as in §32.2. The condition $a_N^2\le 1-s_N^2$ holds, and the theorem applies to all three labels. The full limit is

$$
\Omega_\theta=\operatorname{Pois}\!\big(x^2(1-\theta^2)/4\big)\otimes
|\theta x/2\rangle\langle\theta x/2|.
$$

Thus both endpoint counts are zero almost surely and the centre count is zero with probability $q$. Define

$$
D_3(x)=\inf_{\mathcal R}\max_{\theta\in\{-1,0,+1\}}
d_{\rm tr}\big(\mathcal R(\mathsf P_\theta),\Omega_\theta\big),
\qquad d_{\rm tr}(\rho,\sigma)=\tfrac12\|\rho-\sigma\|_1,
$$

where a single preparation channel $\mathcal R$ serves all three labels. The corresponding finite-$N$ deficiency from $P_{N,\theta}$ to $Y_{N,\theta}^{\otimes N}$ converges to $D_3(x)$. In each direction, composing the classical simulation, a preparation and the quantum simulation adds at most the sum of the two simulation errors by contraction and the triangle inequality. The same argument holds on each pair. The large and weak limits below are taken in this limiting family, with $x\to\infty$ or $x\downarrow0$ after the fixed-$\lambda$ limit.

**Theorem 33.1 (Exact classical risk and quantum comparison).** For every $x>0$ the unique $h>0$ solving

$$
\Phi(h-x)=2q\Phi(-h)=R_3(x)
\tag{33.1}
$$

gives the classical minimax classification risk, where $\Phi$ is the standard normal distribution function. The reverse deficiency satisfies

$$
R_3(x)-\frac{2q^2}{1+c}\ \le\ D_3(x)\ \le\ \sqrt{1-c^2}\,R_3(x).
\tag{33.2}
$$

Proof. At positive count choose the centre. At zero count choose the centre for $|Y|\le h$ and the endpoint of the observed sign otherwise. The endpoint error $\Phi(h-x)$ increases strictly, while the centre error $2q\Phi(-h)$ decreases strictly. At $h=0$ the former is at most $e^{-x^2/2}/2<q$, by translating the Gaussian tail integral, and their ordering reverses as $h\to\infty$. At $F=0$ the unweighted endpoint-to-centre likelihood ratio on the matching half-line is $e^{x|Y|-x^2/2}/q$. Equating the weighted likelihoods at $|Y|=h$ gives the positive symmetric prior $\pi_-=\pi_+$ with

$$
\frac{\pi_0}{\pi_+}=\frac{e^{xh-x^2/2}}{q}=e^{xh-x^2/4}.
\tag{33.3}
$$

The matching endpoint has the greater endpoint density on each half-line. Its weighted likelihood relative to the centre is $e^{x(|Y|-h)}$, so the threshold is Bayes. Only the centre gives positive counts. At the crossing the three errors agree, so this Bayes risk equals the minimax risk and the prior is least favorable.

For the upper bound, copy the count and prepare the coherent state of the selected label. By convexity, each label’s reconstruction error is at most its classification error times the largest distance between the three coherent projectors, $\sqrt{1-c^2}$. For the lower bound, classify the full quantum targets. At positive count choose the centre. At zero count project onto the endpoint span, choosing the centre on its orthogonal complement and applying the symmetric Helstrom test on the span. Each endpoint incurs error $(1-\sqrt{1-c^2})/2\le c^2/2$. The vacuum has equal overlaps $\sqrt q$ with the endpoint vectors, whose mutual overlap is $c$. Its projection is along their normalized even sum, with squared norm $2q/(1+c)$. The total centre error is therefore $2q^2/(1+c)$, which bounds the worst quantum classification error. Composing this test with any preparation gives a classical classifier. Each success probability changes by at most the half trace distance of the reconstructed state from its target. The minimax bound (33.1) then gives the lower bound in (33.2).

### 33.2 Large displacement and all three pairs

**Theorem 33.2 (Sharp large-window comparison).** As $x\to\infty$,

$$
D_3(x)\sim \frac{8}{6^{1/4}\sqrt{2\pi}\,x}\,e^{-9x^2/32},
\qquad
\frac{D_3(x)}{\max_{i<j} D_{i,j}(x)}\longrightarrow 2^{3/4},
\tag{33.4}
$$

where $D_{i,j}$ is the optimum on the pair $\{i,j\}\subset\{-1,0,+1\}$. Either centre–endpoint pair gives the maximum for sufficiently large $x$.

Proof. For $h=x/4+u/x$, Mills' ratio gives, uniformly for bounded $u$,

$$
\frac{\Phi(h-x)}{B_x}\sim \frac43 e^{3u/4},
\qquad
\frac{2q\Phi(-h)}{B_x}\sim 8e^{-u/4},
\qquad B_x=\frac{e^{-9x^2/32}}{\sqrt{2\pi}\,x}.
$$

The ratio of the two leading terms is $e^u/6$. Monotonicity brackets the crossing at $u=\log 6+o(1)$ by testing $\log 6\pm\varepsilon$ for each $\varepsilon>0$. Substitution yields $R_3(x)\sim (8/6^{1/4})B_x$. The quantum test error in (33.2) is $O(e^{-x^2/2})=o(B_x)$, so the threshold preparation attains the leading coefficient. Equation (33.3) gives $\pi_0/\pi_+\to6$, hence the least favorable prior tends to $(1/8,3/4,1/8)$ in label order.

For a centre–endpoint pair, the signed one-sided threshold $h_2$ equalizes $\Phi(h_2-x)$ and $q\Phi(-h_2)$. The same likelihood ratio with $h_2$ gives a Bayes equalizer and the exact classical minimax risk $R_2(x)$. Copying the count and preparing the selected state gives $D_{0,\pm1}\le R_2(x)$. At zero count the quantum projection onto the endpoint vector recognizes it exactly and has conditional centre error $q$. With positive counts classified as centre, the total error is at most $q^2$, so postcomposition gives $D_{0,\pm1}\ge R_2(x)-q^2$. The coefficient $8$ in the tail estimate is now $4$, giving $h_2=x/4+(\log 3+o(1))/x$ and $D_{0,\pm1}(x)\sim (4/3^{1/4})B_x$. The prior ratio $e^{xh_2-x^2/4}$ tends to $3$, giving weights $3/4$ at the centre and $1/4$ at the endpoint. By (32.5) the endpoint pair has $D_{-1,+1}(x)=E(x)\sim\Phi(-x)=o(B_x)$. Dividing the leading coefficients proves (33.4).

### 33.3 Weak displacement and the optimal endpoint decoder

**Theorem 33.3 (Exact common recovery in the weak window).** For every sufficiently small $x>0$, $D_3(x)=E(x)$, with the centre error strictly below the two endpoint errors under one common preparation.

Proof. Copy the count, prepare the vacuum at positive count and use the attaining decoder (32.3) at zero count. Each endpoint then has error $E(x)$. At the centre, conditional on zero count, $Y\sim\mathcal N(0,1)$. Put $u=\cos\phi_x$ and $v=\sin\phi_x$ for a maximizing angle in (32.2). The last Bloch coordinate of (32.3) is odd in $Y$, so the mean vector is $(U_0,0,0)$ with

$$
U_0=\mathbb E\!\left[\left(1+\frac{v^2}{u^2}\tanh^2(xY)\right)^{-1/2}\right],
\qquad
0\le 1-U_0\le \frac{x^2}{2u^2}=O(x^{4/3}).
$$

The bound uses $1-(1+t)^{-1/2}\le t/2$, $|\tanh(xY)|\le x|Y|$, $\mathbb E Y^2=1$ and $u\sim(x/2)^{1/3}$ from (32.4). The pure state with Bloch vector $(1,0,0)$ is the normalized even endpoint sum, since it is the top eigenvector of the sum of the endpoint projectors. Its squared vacuum overlap is $2q/(1+c)=1/\cosh(x^2/4)$. Its half trace distance to vacuum is $\sqrt{1-1/\cosh(x^2/4)}=O(x^2)$. Positive-count blocks match exactly, so the centre error is at most

$$
q\left(\frac{1-U_0}{2}+\sqrt{1-\frac{1}{\cosh(x^2/4)}}\right)
=O(x^{4/3})=o(x).
$$

Since $E(x)\sim x/2$ by (32.4), the common decoder has worst error $E(x)$ for all sufficiently small $x>0$. Restricting any preparation to the endpoint subexperiment gives the lower bound $D_3(x)\ge E(x)$.

### 33.4 Sources and scope

These repo-derived ordinary proofs synthesize *petz-symmetry-readout-three-label-recovery.txt* (SHA-256 f55b29934c421bf2c8f314ba99bdc6795713179f581a499a7a7aebaec820c563) with the two-way quantum theorem of §17.2 and the physical readout and binary decoder of §32. The appendix follows the canonical theory-volume-template. Independent analytic reviews via sshx recorded terminal approvals at attempt 1.

- 6b0d074b942e31b5aba6f4ad covers source §§1–3, including the full quantum comparison and sharp coefficient.
- 6b0d084098d8cf85b5faf431 covers source §4, including all three pair comparisons and the prior limits.
- 6b0d094c32ca3e8f15aa2e4c covers source §5, including the centre estimate and exact weak-window equality.

The results concern the stipulated faithful two-flag family and the ordered limits above. Lean coverage of the results in §33 remains outstanding.

## 追加锚（本行以下为增补区）

## 34. Affinity and Fisher rigidity for the two affine qubit biases

Use the qubit $\omega_\theta=(I+sX+a\theta Z)/2$ of §30. The recovered blocks of §28 and the flag swap of Theorem 28.4 give the two joint states. The controlled-$X$ conjugation and fair-flag reduction in §30 preserve each Born probability and lift each qubit POVM back to the physical system, also at each feedback history. In this appendix $b$ denotes the signed coefficient in the pair $\omega_\pm=(I+sX\pm bZ)/2$, with $b=a\theta_0$ at the two nominal biases of §30. Write $b_{\rm flag}$ for the attenuation called $b$ in §30. [Physical reduction and lift, §30](https://github.com/the-omega-institute/trureturing-source-theories/blob/d2419d8ca271c4db685d6c00e67cef78561f1173/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md#30-predetermined-adaptive-and-collective-fisher-information-for-two-petz-biases)

### 34.1 Sharp affinity of finite measurements

**Theorem 34.1 (Physical Born affinity and equality).** Let $s^2+b^2\le1$ and $M=(E_i)_i$ be any finite qubit POVM. Write $E_i=w_i(I+x_iX+y_iY_{\rm P}+z_iZ)$ with $w_i=\operatorname{Tr}(E_i)/2$, setting the coordinates to zero for a zero effect. For the Born laws $p_\pm$, put $B(M)=\sum_i\sqrt{p_+(i)p_-(i)}$ and $r=\sqrt{1-b^2}$. Then $B(M)\ge r$, with equality for the Pauli $Z$ measurement. For $b^2<1$ the quantitative bound is

$$
B(M)-r\ge\frac{b^2}{4}G(M),\qquad
G(M)=\sum_i w_i\left[(1-x_i^2-z_i^2)+
\left(1-\frac{s^2}{r^2}\right)x_i^2\right].
$$

For $b\ne0$ and $s^2+b^2<1$, equality in $B(M)\ge r$ holds exactly when every nonzero effect is a positive multiple of a $Z$ eigenprojection.

Proof. Positivity gives $x_i^2+y_i^2+z_i^2\le1$ and completeness gives $\sum_i w_i=1$ and $\sum_i w_i x_i=0$. The Born masses are $w_i(1+sx_i\pm bz_i)$, including zeros. Suppress the index and let $A=1+sx$, $H=\sqrt{A^2-b^2z^2}$ and, for $b^2<1$, $L=r+sx/r$. Direct expansion gives

$$
H^2-L^2=b^2\left[(1-x^2-z^2)+\left(1-\frac{s^2}{r^2}\right)x^2\right]\ge0.
$$

Hence $H\ge |L|$. Since $H\le A\le2$ and $L\le r+|s|/r\le2$, we have $4(H-L)\ge H^2-L^2$. Sum with weights $w_i$ and use $\sum_i w_i L_i=r$. In the faithful case with $b\ne0$, equality requires $x_i=0$ and $z_i^2=1$ at positive weight. Positivity then gives $y_i=0$. These directions attain equality, including for the two $Z$ projections themselves. At $b^2=1$ the bound follows from nonnegativity and $Z$ gives disjoint laws. At $b=0$ the two laws coincide.

### 34.2 Affinity along the feedback path

**Theorem 34.2 (Exact prefix recursion and accumulated affinity excess).** On fresh copies of $\omega_\pm$, consider a finite tree of single-copy feedback actions $M_h$, using the same finite POVM at a given history $h$ under either sign. The outcomes are the reported labels of that POVM and may vary with $h$. Let $p_h,q_h$ be the two masses of a history and $B_k=\sum_{|h|=k}\sqrt{p_hq_h}$ with $B_0=1$. For every depth $k$ before the horizon,

$$
B_{k+1}=\sum_{|h|=k}\sqrt{p_hq_h}\,B(M_h).
$$

Consequently $B_N\ge r^N$. For $b^2<1$,

$$
B_N-r^N\ge\frac{b^2}{4}\sum_{k=0}^{N-1}r^{N-1-k}
\sum_{|h|=k}\sqrt{p_hq_h}\,G(M_h).
$$

For $b\ne0$ and $s^2+b^2<1$, equality in $B_N\ge r^N$ holds exactly when every action before $N$ at a common positive-mass history refines the $Z$ measurement as in Theorem 34.1.

Proof. Index a child by $(h,i)$ with $i$ in the outcome set of $M_h$. For its two masses use the product formulas $p_{h,i}=p_h p_+(i\mid M_h)$ and $q_{h,i}=q_h p_-(i\mid M_h)$. These formulas use the Born probabilities of the specified action even when a prefix has zero probability under one sign. Taking square roots and summing gives the recursion. Subtract $rB_k$ from both sides and iterate to obtain the exact sum with each $b^2G(M_h)/4$ on the right replaced by $B(M_h)-r$. Each term is nonnegative. In the faithful case $r>0$, so the vanishing terms at common positive-mass histories give the stated equality condition by Theorem 34.1.

For the prefix laws $P_\pm^k$, Cauchy–Schwarz on the product of the difference and the sum of their square roots gives $\operatorname{TV}(P_+^k,P_-^k)\le\sqrt{1-B_k^2}$. Thus their overlap is at least $1-\sqrt{1-B_k^2}\ge1-\sqrt{1-(1-b^2)^k}$. These are the history laws immediately before the next action in the Fisher deficit argument of Theorem 30.2. There $b^2=a^2\theta_0^2$, and the accumulated excess in the theorem quantifies the improvement in the affinity lower bound for the policy's own prefixes.

### 34.3 Rigidity at the one-sign SLD coefficient

**Theorem 34.3 (Near-optimal local Fisher information forces a smaller affinity deficit).** Fix $0<\theta_0<1$. Take $a\to0$ with $a>0$, $s=1-a^2/2+o(a^2)$ and $b=a\theta_0$. This includes the window of §30 with $s=\sqrt{1-a^2}\,b_{\rm flag}$, $Na^2\to2\lambda$ and $N(1-b_{\rm flag})\to0$. Let $M_a$ be any sequence of finite POVMs, with outcome sets allowed to vary with $a$. Write $I_-(M_a)$ for the Fisher information in the local parameter $\theta$ at $-\theta_0$ in the family $\omega_\theta$, holding the effects fixed when differentiating. If $I_-(M_a)/a^2\to1/(1-\theta_0^2)$, the leading coefficient of the one-sign SLD information from §30, then

$$
\lim_{a\to0}\frac{1-B(M_a)}{a^2}
=\frac{\theta_0^2}{1+\theta_0^2+\sqrt{(1-\theta_0^2)(1+3\theta_0^2)}}
<\frac{\theta_0^2}{2}.
$$

The coefficient on the right of the strict inequality is attainable by $Z$ and is optimal over all finite POVMs by Theorem 34.1.

Proof. For sufficiently small $a$, the two states are faithful since $1-s^2-b^2=a^2(1-\theta_0^2)+o(a^2)$. The Born derivative is $a w_i z_i$. Put probability weights $\omega_i=w_i(1-x_i)$ on the outcomes, using completeness and centering. For $-1<x<1$ define

$$
\ell^2=\frac{1-x}{1+x},\quad v=\frac{z}{1+x},\quad
\delta=1-s,\quad d_a=\frac{1-s^2-b^2}{2\delta},\qquad
S=\frac{\delta}{2}\left[(v-b/\delta)^2+\ell^2-v^2\right].
$$

Here $v^2\le\ell^2$, $S\ge0$, and $d_a\to1-\theta_0^2>0$. Completing the square gives $(1+sx-bz)/(1+x)=d_a+S$. Dividing the Born Fisher sum by $a^2$ gives the $\omega$-mean of $f=(v^2/\ell^2)/(d_a+S)$. At $x=\pm1$ set $f=0$ because $z=0$. In particular $x=1$ has zero $\omega$-mass.

The mean of $1/d_a-f$ tends to zero, so the $\omega$-mass at $x=-1$ tends to zero. On $-1<x<1$ the deficit is at least $(1-v^2/\ell^2)/d_a$, and on $S\ge\varepsilon>0$ it is at least $1/d_a-1/(d_a+\varepsilon)$. Thus $v^2/\ell^2\to1$ and $S\to0$ in $\omega$-probability on these outcomes. Since $\delta/a^2\to1/2$, the first square in $S$ yields $av\to2\theta_0$. Taking $\ell>0$ gives $a\ell\to2\theta_0$. The definitions now give $(1+x)/a^2\to1/(2\theta_0^2)$ and $z/a\to1/\theta_0$ in $\omega$-probability.

With $A$ and $H$ from Theorem 34.1, the identity $\sum_iw_i A_i=1$ and $A-H=b^2z^2/(A+H)$ express $(1-B(M_a))/a^2$ as the $\omega$-mean of

$$
g=\frac{\theta_0^2 z^2}{(1-x)(A+H)}.
$$

Assign $g=0$ at $x=\pm1$, where the original deficit contribution vanishes. Elsewhere $z^2/(1-x)\le1+x$ and $A/(1+x)\ge(1+s)/2$, so $0\le g\le2\theta_0^2/(1+s)$ uniformly over the outcome sets. The forced limits give $A/a^2\to(1+\theta_0^2)/(2\theta_0^2)$ and $H/a^2\to\sqrt{(1-\theta_0^2)(1+3\theta_0^2)}/(2\theta_0^2)$. Hence $g$ converges in $\omega$-probability to the displayed coefficient. Uniform boundedness gives convergence of its mean. The square root in the denominator strictly exceeds $1-\theta_0^2$, proving the strict inequality.

For an explicit attaining sequence fix $t\ge0$ and use the two projective directions $\pm(-\sqrt{1-a^2t^2},0,at)$. The rare outcome has mass $p_\pm=a^2u_\pm+o(a^2)$ with $u_\pm=(1+t^2\pm 2\theta_0t)/4>0$ and derivative $a^2t/2$ in $\theta$. The complementary probabilities and derivatives give $I_\pm/a^2\to t^2/(1+t^2\pm2\theta_0 t)$ and $(1-B)/a^2\to(\sqrt{u_+}-\sqrt{u_-})^2/2$. For $t>0$ the inequality $\sqrt{(1+t^2)^2-4\theta_0^2t^2}>|1-t^2|$ gives $\sqrt{u_+}+\sqrt{u_-}>t$. Since $u_+-u_-=\theta_0t$, the affinity deficit coefficient is strictly less than $\theta_0^2/2$ at finite $t$, also at $t=0$ where it is zero. The difference of the square roots tends to $\theta_0$ as $t\to\infty$. The minus-sign Fisher limit reaches $1/(1-\theta_0^2)$ at $t=1/\theta_0$ alone, as the gap has numerator $(1-\theta_0t)^2$. At this value the affinity coefficient is $2\theta_0^2/(\sqrt{1+3\theta_0^2}+\sqrt{1-\theta_0^2})^2$, equal to the limit above.

### 34.4 Sources and scope

The repo-derived ordinary proofs are from *petz-feedback-qubit-affinity-proof.txt* (SHA-256 26b927f52e4a9009e0089a1eea676a35af673c7c3467e5afa928234cb3718887). The independent analytic review in *petz-affinity-rigidity-independent-codex.log* approved the full proof, including zero Born masses in the finite recursion and varying finite outcome sets in the rigidity limit. The literature inputs for the SLD benchmark in §30 are the measurement bound and attainment of Braunstein and Caves and the faithful-qubit Bloch formula of Zhong et al., Eq. (11). [Braunstein and Caves, Phys. Rev. Lett. 72 (1994), 3439–3443](https://doi.org/10.1103/PhysRevLett.72.3439) · [Zhong et al., Phys. Rev. A 87 (2013), 022337](https://doi.org/10.1103/PhysRevA.87.022337)

The rigidity premise is local one-copy near-optimality at the specified sign. The exact adaptive optimum for the two signs in Theorem 30.2 remains open. Canonical validation of the Lean drafts and formal coverage remain outstanding.

## 追加锚（本行以下为增补区）

## 35. Centered Gibbs windows for ordinary Petz recovery

### 35.1 The supported score and its variance

Let $\sigma$ be a density on a finite-dimensional $B\otimes E$, let $S=\operatorname{supp}\sigma$, and denote its faithful restriction to $S$ by the same symbol. If $V$ includes $S$ into $B\otimes E$, write $T(X)=\operatorname{Tr}_E(VXV^\dagger)$ and $T^\dagger(b)=V^\dagger(b\otimes I_E)V$. Work on the retained space where $P=T\sigma>0$. For a positive definite matrix $D$ put $J_D(X)=D^{1/2}XD^{1/2}$. Ordinary Petz recovery on these spaces is $R=J_\sigma T^\dagger J_P^{-1}$. It is completely positive, $\operatorname{Tr}R(b)=\operatorname{Tr}(P J_P^{-1}(b))=\operatorname{Tr}b$, and $R(P)=\sigma$. Isometric inclusion reproduces the ambient recovery with the supported inverse. The joint logarithms, exponential and trace below act on the fixed space $S$.

**Theorem 35.1 (Arithmetic and geometric variance of the ordinary Petz score).** For any Hermitian contraction $W$ on $S$, put $b=R^\dagger W$, $Y=T^\dagger b$, $K=W-Y$, $a=\operatorname{Tr}Pb^2$ and $u=\operatorname{Tr}bJ_P(b)$. If $p_i$ are the eigenvalues of $P$, define $\delta=\min_{i,j}2\sqrt{p_i p_j}/(p_i+p_j)$. Then $\operatorname{Tr}\sigma K=0$, $\|K\|_\infty\le2$, and

$$
v=\operatorname{Tr}\sigma K^2
\le(1+\sqrt a)^2-4u\le v_\delta,\qquad
v_\delta=
\begin{cases}
4(1-\delta)&0<\delta\le1/2,\\
1+(4\delta-1)^{-1}&1/2\le\delta\le1.
\end{cases}
$$

For a retained qubit with eigenvalues $p,q$, $\delta=2\sqrt{pq}$.

Proof. Both adjoints are unital and positive, giving the contraction bounds for $b,Y$ and $\operatorname{Tr}\sigma Y=\operatorname{Tr}Pb=\operatorname{Tr}\sigma W$. Use the real pairing $\langle C,D\rangle=\operatorname{Tr}CD$ on Hermitian matrices. The arithmetic operator $M_\sigma(C)=(\sigma C+C\sigma)/2$ exceeds $J_\sigma$ in quadratic form, since the difference $L=M_\sigma-J_\sigma$ has coefficients $(\sqrt{\sigma_i}-\sqrt{\sigma_j})^2/2$ in an eigenbasis. Write $f=\operatorname{Tr}\sigma W^2\le1$, $m=\langle W,J_\sigma W\rangle$, $x=\langle Y,J_\sigma Y\rangle$ and $a_S=\operatorname{Tr}\sigma Y^2$. Then $0\le m\le f$ and $0\le x\le a_S\le a\le1$. The bound $a_S\le a$ follows from $Y^2\le T^\dagger(b^2)$ by inserting $I-VV^\dagger\ge0$ in the compression. The identity $TJ_\sigma W=J_P b$ gives $\langle W,J_\sigma Y\rangle=u$ and $mx\ge u^2$ by Cauchy–Schwarz.

Expanding the arithmetic square and applying Cauchy–Schwarz for $L$ gives

$$
v\le f+a_S-2u+2\sqrt{(f-m)(a_S-x)}
 \le1+a-2u+2\sqrt{(1-m)(a-x)}.
$$

If $x=0$ then $u=0$, $b=0$ by faithfulness of $P$, and $v=f$. For $x>0$, the product in the last square root is at most $(1-u^2/x)(a-x)=a+u^2-x-au^2/x\le(\sqrt a-u)^2$. In the $P$ eigenbasis the coefficients defining $u$ and $a$ are $\sqrt{p_i p_j}$ and $(p_i+p_j)/2$ against $|b_{ij}|^2$, so $\delta a\le u\le a\le\sqrt a$. This yields the first bound. The maximum of $1+2s+(1-4\delta)s^2$ on $0\le s\le1$ is at $s=1$ for $\delta\le1/2$ and at $s=(4\delta-1)^{-1}$ for $\delta\ge1/2$. This proves the second bound.

### 35.2 Explicit auxiliary windows

For a faithful retained density $\eta$ let $H=\log\eta-\log P$, $A=T^\dagger H$ and $h=(\lambda_{\max}(H)-\lambda_{\min}(H))/2$. Put $d=\|H\|_\infty$, so $h\le d$. Use natural logarithms and Umegaki entropy $D(\cdot\Vert\cdot)$. Set $F(C)=\log\operatorname{Tr}_S\exp(\log\sigma+C)$ and $\Phi(\eta,t;W)=F(A+tK)$.

**Theorem 35.2 (Balanced Gibbs partition windows).** Under the hypotheses of Theorem 35.1 put $\beta=1+v_\delta/4$ and

$$
B_\delta(t)=\log\frac{v_\delta e^{2t}+4e^{-v_\delta t/2}}{4+v_\delta}.
$$

For $t\ge0$ the auxiliary partition satisfies

$$
\Phi(\eta,t;W)\le
\min\left\{\frac{(\beta t+h)^2}{2}-D(P\Vert\eta),\ B_\delta(t)+2th\right\}.
$$

In particular, for $t>0$, $\delta\ge9/16$ and $h\le t/4$ give $\Phi\le(289/200)t^2$, and $\delta\ge1/3$ and $h\le t/18$ give $\Phi\le(961/648)t^2$. Both are strictly below $3t^2/2$. On $0<t\le1/30$ the same threshold holds for the larger respective windows $h\le51t/176$ and $h\le3t/44$. Also, on $0<t\le2/3$, if $\delta\ge9/16$ and $d\le(3/200)t^2$, then $\Phi<3t^2/2$.

Proof. By Golden–Thompson, $F(tK)$ is at most the log moment of the spectral law of $K$ under $\sigma$, assigning an eigenprojection $E_z$ mass $\operatorname{Tr}\sigma E_z$. This law has mean zero, variance at most $v_\delta$ and support in $[-2,2]$. With $\ell=-v_\delta/2$, majorize $e^{tz}$ for $z\le2$ by its linear Taylor polynomial at $\ell$ plus $C(z-\ell)^2$. The integral remainder gives the valid coefficient $C=t^2\int_0^1(1-s)e^{t(\ell+s(2-\ell))}\,ds\ge0$. The expectation of this quadratic increases with the variance. Its value at variance $v_\delta$ is the exact exponential moment of the centered law on $\{\ell,2\}$ with mass $v_\delta/(4+v_\delta)$ at $2$, since the majorant is equal there and at $\ell$. Thus $F(tK)\le B_\delta(t)$.

For a scalar law on an interval of width $2d_0$, the second derivative of its log moment is the variance under exponential tilting. It is at most $d_0^2$ by measuring squared distance to the midpoint. Integrating twice gives a bound by the linear mean term plus $s^2d_0^2/2$ at parameter $s$. The two-point law above has half-width $\beta$, giving $B_\delta(t)\le\beta^2t^2/2$. Unital positivity places the spectrum of $A$ in the spectral interval of $H$, and $\operatorname{Tr}\sigma A=-D(P\Vert\eta)$. Golden–Thompson and the same scalar argument give $F(sA)\le-sD(P\Vert\eta)+s^2h^2/2$. Convexity of $F$ by Gibbs variationality, with weights proportional to $\beta t$ and $h$ on the respective rescaled fields, yields the first bound. Zero weights are interpreted by limits. The explicit constants follow from $\beta\le29/20$ and $\beta\le5/3$ at the two balance cutoffs.

For the second bound use the function $(s,z)\mapsto F(sA+zK)$ and its normalized Gibbs state $\gamma$. Its mixed derivative is

$$
\int_0^1\operatorname{Tr}\!\left(\gamma^v A_c\gamma^{1-v}K_c\right)\,dv,\qquad
X_c=X-\operatorname{Tr}(\gamma X)I_S .
$$

This follows by differentiating the Gibbs expectation of $A$. In the $\gamma$ eigenbasis the associated quadratic form has logarithmic-mean coefficients. Integrating weighted arithmetic–geometric mean bounds each by the arithmetic mean. Its quadratic form on $X_c$ is thus at most $\operatorname{Tr}\gamma X_c^2$, which is at most the squared spectral half-width of $X$. Cauchy–Schwarz now bounds the mixed derivative by $2h$ in absolute value. At $z=0,s=1$, Gibbs variationality gives $F(A)=\sup_\theta\{D(T\theta\Vert P)-D(\theta\Vert\sigma)-D(T\theta\Vert\eta)\}\le0$ by data processing. Since $F(0)=0$, integration over $[0,1]\times[0,t]$ gives $\Phi(\eta,t;W)\le F(tK)+2th$.

Taylor's integral remainder at zero also gives $F(tK)\le v_\delta(e^{2t}-1-2t)/4$, since for a spectral value $z\le2$ the quadratic remainder coefficient is bounded by its value at $z=2$. For $0<x=2t\le1/15$, $(e^x-1-x)/x^2\le1/[2(1-x/3)]\le45/88$ by the term ratios. Thus $F(tK)/t^2\le81/88$ and $\le15/11$ at the respective cutoffs. Subtract these bounds from $3/2$ and divide by two to obtain the short-$t$ radii. For $x\le4/3$, the ratio is increasing by its positive series. At $x=4/3$ it is strictly below $33/40$, since $\sum_{j=0}^6x^j/j!+(x^7/7!)/(1-x/8)=4355803/1148175<19/5$. This gives $F(tK)<(297/200)t^2$ at $\delta\ge9/16$. Gibbs variationality gives $\Phi\le F(tK)+d$, proving the quadratic window.

### 35.3 Parity and a norm-controlled defect

**Theorem 35.3 (Robust parity for the ordinary Petz partition).** Use the same supported data and let $S_0$ be a self-adjoint unitary on $S$ commuting with $\sigma$. Put $K_\pm=(K\pm S_0KS_0)/2$ and $e=\|K_+\|_\infty$. For every real $t$,

$$
\Phi(\eta,t;W)\le \frac{\big[(\sqrt{v_\delta}+e)|t|+h\big]^2}{2}-D(P\Vert\eta).
$$

If $\delta>1/4$ and $t\ne0$, $e+h/|t|\le\sqrt3-\sqrt{v_\delta}$ suffices for $\Phi\le3t^2/2$. The displayed bound also gives the sufficient test $(\sqrt{v_\delta}+e)|t|+h\le\sqrt{3t^2+2D(P\Vert\eta)}$. At $\eta=P$ and $e=0$, the threshold holds for $\delta\ge1/4$ with strict inequality for $t\ne0$, including $\delta=1/4$.

Proof. Conjugation fixes $\sigma$ and changes the sign of $K_-$. Both pieces are centered since $K$ is centered. The mixed traces $\operatorname{Tr}\sigma K_-K_+$ and $\operatorname{Tr}\sigma K_+K_-$ vanish by conjugation, so $\operatorname{Tr}\sigma K_-^2\le v_\delta$. The spectral law of $K_-$ under $\sigma$ is symmetric, including a possible mass at zero, as the conjugation exchanges opposite eigenprojections. Also $\|K_-\|_\infty\le2$. Thus its $2n$-th moment is at most $v_\delta4^{n-1}$ for $n\ge1$. The coefficients satisfy

$$
\frac{v_\delta4^{n-1}}{(2n)!}\le\frac{(v_\delta/2)^n}{n!}.
$$

Indeed equality holds at $n=1$, and the successive ratios for $4^{n-1}n!/(2n)!$ are $2/(2n+1)\le2/3\le v_\delta/2$. Consequently the spectral moment of $e^{tK_-}$ is bounded by $1+(v_\delta/4)(\cosh(2t)-1)\le e^{v_\delta t^2/2}$. At $v_\delta=3$ the quartic coefficient gap in the last inequality is $5/8$, giving strictness when $t\ne0$. Golden–Thompson gives $F(tK_-)\le v_\delta t^2/2$. The centered even part has spectrum in $[-e,e]$, giving $F(sK_+)\le e^2s^2/2$ by the scalar interval bound. Apply convexity of $F$ to the three fields $tK_-,tK_+,A$ divided by positive weights summing to one. With weights proportional to $|t|\sqrt{v_\delta}, |t|e,h$ the quadratic terms sum to half the square of the sum of these three lengths. Take limits for vanishing lengths. The mean term of $A$ is $-D(P\Vert\eta)$. This proves the estimate and the matched endpoint claim.

### 35.4 The actual source and direct criteria

**Proposition 35.4 (Physical sign test and comparison).** For any density $\rho$ supported on $S$ put $Q=T\rho$, $C_\rho=\rho-R(Q)$, $r=\|C_\rho\|_1$ and $\Delta=D(\rho\Vert\sigma)-D(Q\Vert P)$. With faithful $Q$ and $r>0$, use $W=\operatorname{sgn}(C_\rho)$ with value zero on its kernel, $\eta=Q$ and $t=r/3$. Any bound $\Phi\le3t^2/2$ at those data gives $r^2\le6\Delta$. Conversely a strict partition violation for any faithful $\eta$, real $t$ and Hermitian contraction $W$ yields a physical violation by taking the supported Gibbs state. The physical windows from Theorems 35.2 and 35.3 lie inside the direct Pinsker criterion $h_Q\le r/3$ with $h_Q$ the half-width of $\log Q-\log P$. At $Q=P$ one has $r^2\le2\Delta$.

Proof. Put $\Gamma=\exp(\log\sigma+A+tK)/\exp\Phi$. Taking its logarithm gives

$$
\Phi=t\operatorname{Tr}\rho K-\Delta-D(Q\Vert\eta)+D(\rho\Vert\Gamma),
\qquad
\operatorname{Tr}\rho K=\operatorname{Tr}WC_\rho .
$$

For the physical sign test this gives $\Phi\ge r^2/3-\Delta$ with $t\in(0,2/3]$ since both states in the residual are densities. If $r=0$, data processing suffices even for a singular marginal. For $\rho=\Gamma$ write $w=\operatorname{Tr}\Gamma K$ and $n=\|\Gamma-R(T\Gamma)\|_1$. Then $|w|\le n$ and

$$
n^2-6\Delta=(n^2-w^2)+(w-3t)^2
+6(\Phi-3t^2/2)+6D(T\Gamma\Vert\eta).
$$

This argument uses the true retained Gibbs marginal $T\Gamma$, with the auxiliary density $\eta$ freely chosen.

Set $s=\|Q-P\|_1$. Pairing $Q-P$ with the centered log difference gives $D(Q\Vert P)+D(P\Vert Q)\le h_Qs$. Pinsker gives $s\le h_Q$ and $D(Q\Vert P)\le h_Qs-s^2/2$. Contractivity of $R$ and $R(P)=\sigma$ give $r\le\|\rho-\sigma\|_1+s$. For $s\le r$, joint Pinsker gives the direct relative-entropy test $\Delta\ge(r-s)^2/2-D(Q\Vert P)$. If $h_Q\le r/3$, this lower bound is at least $r^2/2-rh_Q\ge r^2/6$, using $(h_Q-s)(r-s)\ge0$. At $Q=P$, apply joint Pinsker with $\Delta=D(\rho\Vert\sigma)$. For the first bound in Theorem 35.2, and for the parity estimate, use $D(P\Vert Q)\le h_Q^2/2$ in their entropy-assisted threshold tests. Writing $\gamma_0=\beta$ or $\gamma_0=\sqrt{v_\delta}+e$, the test implies $\gamma_0^2+2\gamma_0 h_Q/t\le3$. Since $\gamma_0\ge2/\sqrt3$, this gives $h_Q/r\le5/(12\sqrt3)<1/3$. For the second bound of Theorem 35.2 use $B_\delta(t)\ge0$ by Jensen to obtain $h_Q\le3t/4$. The explicit quadratic window also lies inside $h_Q\le r/3$.

If a product unitary $U_B\otimes U_E$ fixes $\sigma$ and restricts to $S_0$ on $S$, partial trace intertwines conjugation by $S_0$ with conjugation by $U_B$. In particular $U_B P U_B^\dagger=P$. The square roots and the supported inverse in $R$ then give $S_0R(D)S_0=R(U_B D U_B^\dagger)$, and the adjoints give equivariance of $T^\dagger R^\dagger$ under $S_0$. With $W_+=(W+S_0WS_0)/2$, it follows that $K_+=W_+-T^\dagger R^\dagger W_+$ and $e\le2\|W_+\|_\infty$. If $S_0C_\rho S_0=-C_\rho$, the sign with zero on the invariant kernel is odd by spectral calculus. Under the stated covariance this residual condition is equivalent to equality of the even part of $\rho$ and $R$ of the even part of $Q$. More generally the physical sign test allows $2\|W_+\|_\infty+3h_Q/r\le\sqrt3-\sqrt{v_\delta}$ for $\delta>1/4$.

### 35.5 Coherent witnesses

**Proposition 35.5 (Coherent sources in the balanced and parity windows).** The balanced windows contain sources with noncommuting faithful retained matrices and arbitrarily small joint spectral floors, even when the joint relative-order ratio and the negative cubic-to-quadratic derivative ratio diverge. The parity window also contains a coherent two-qubit family with a genuine even defect at $\delta=69/269$.

Proof. Let $P=\operatorname{diag}(p,1-p)$ for $p=9/10$ or $p=24/25$. Take a two-dimensional environment block and a one-dimensional flag. On the first block write $X=|0\rangle\langle1|+|1\rangle\langle0|$, $D_0=P\otimes I_2/2+(|00\rangle\langle11|+|11\rangle\langle00|)/100$, $L=\operatorname{diag}(1,-1,0,0)/10$, $M=X\otimes|0\rangle\langle0|$ and $\varepsilon=10^{-6}$. For sufficiently small $z>0$ set

$$
\sigma_z=(1-z^5)D_0\oplus z^5 P,\qquad
\rho_z=[(1-z^5-z^3)D_0+L+\varepsilon M]\oplus(z^5+z^3)P .
$$

Both are densities since at $z=0$ the diagonal of $D_0+L$ is bounded below by $1/50$ and the off-diagonal perturbations have norm at most $1/100+\varepsilon$. Their marginals are $P$ and $Q=P+\varepsilon X$, so $[P,Q]\ne0$. The log resolvent identity gives $\|\log Q-\log P\|_\infty\le\varepsilon/(1-p-\varepsilon)\le1/39999$. The reference Petz map on the two blocks is $(1-z^5)R_{D_0}\oplus z^5\operatorname{id}$, where $R_{D_0}$ uses the first-block partial trace. Thus $r$ tends to $\|L+\varepsilon M-\varepsilon R_{D_0}(X)\|_1\ge1/5-4\varepsilon$ by contractivity. Hence $r\ge1/6$ for small $z$. For $p=9/10$ one has $\delta=3/5$ and $d<r^2/600$. For $p=24/25$ one has $1/3<\delta<9/16$ and $d<r/54$. In both cases these are physical instances of Theorem 35.2, with an actual joint coherence across the two retained eigenlines.

On the flag the relative-order ratio is $1+z^{-2}$. Along the line $\sigma_z+s(\rho_z-\sigma_z)$, the second and third derivatives $h_2,g_3$ at zero of joint minus marginal $\operatorname{Tr}D\log D$ have flag contributions $z$ and $-1/z$, from $(z^5+sz^3)\log(z^5+sz^3)$. The first block and the retained term have bounded derivatives since their reference spectra stay bounded below. The input second derivative is at least $\|\rho_z-\sigma_z\|_2^2\ge\|L\|_2^2=1/50$, using the logarithm's divided differences on $(0,1]$ and orthogonality of $L$ to $D_0,M$. The retained second derivative is at most $2\varepsilon^2/(1-p)$. Thus $h_2$ stays positive and bounded, $-g_3/(3h_2)$ diverges, and $r^2(3h_2-g_3)>9h_2^2$ eventually. Fixed joint order cutoffs and these earlier derivative tests therefore miss the family. Its direct Pinsker certificate follows from Proposition 35.4.

For the parity family let $p=529/538$, $q=9/538$, $P=\operatorname{diag}(p,q)$, let $Z$ be Pauli $Z$, and set $\sigma=P\otimes I_2/2+(q/4)(|00\rangle\langle11|+|11\rangle\langle00|)$. It obeys $\sigma\ge(q/4)I$, $T\sigma=P$, and is invariant under $S_0=Z\otimes Z$. Here $\delta=69/269$ and $v_\delta=800/269$. For $0<\varepsilon\le q^2/100000$, $|\kappa|\le1/2000$ and $a_0=q/32$, put

$$
Q=P+\varepsilon X,\quad
B_0=(Q-TR(Q))\otimes I_2/2,\quad
\rho=R(Q)+B_0+a_0 I_2\otimes(X+\kappa Z).
$$

The correction gives $T\rho=Q$ exactly. By covariance $B_0$ is odd, and contractivity and the traceless retained qubit spectrum give $\|B_0\|_\infty\le\varepsilon$. Since $Q\ge P/2$ we have $R(Q)\ge(q/8)I$. The Hermitian correction has trace zero and norm $\le\varepsilon+2a_0<q/8$, so $\rho$ is a faithful density. Its residual terms commute and $\|B_0\|_\infty<a_0$, giving $W=I_2\otimes(X+\kappa Z)/\sqrt{1+\kappa^2}$ and $r=4a_0\sqrt{1+\kappa^2}$. Thus $\|W_+\|_\infty=|\kappa|/\sqrt{1+\kappa^2}$. The diagonal expectations of $T^\dagger R^\dagger(I_2\otimes Z)$ on $|00\rangle,|01\rangle$ agree, which gives $\|I_2\otimes Z-T^\dagger R^\dagger(I_2\otimes Z)\|_\infty\ge1$. Hence the even defect of $K$ is genuine for $\kappa\ne0$. The resolvent bound gives $h_Q\le\varepsilon/(q-\varepsilon)\le q/50000$. The physical parity test holds since

$$
2\|W_+\|_\infty+3h_Q/r
\le1/1000+24/50000<1/200<7/1076<\sqrt3-\sqrt{800/269}.
$$

Here $[Q,P]\ne0$. To see noncommutation of the score, let $v_0=(\sqrt\sigma)_{00,11}>0$ and $\beta_0=v_0(\sqrt{p/2}+\sqrt{q/2})/\sqrt{pq}$. The odd part of $b$ is $\beta_0 X/\sqrt{1+\kappa^2}$ by partial tracing $\sqrt\sigma(I_2\otimes X)\sqrt\sigma$, and the even part is diagonal by covariance. Thus $[P,b]\ne0$ and $[\sigma,K]_{01,11}=-[q/4+(p-q)\beta_0/2]/\sqrt{1+\kappa^2}\ne0$. Appending an unused environment dimension realizes either family with ambient-singular $\sigma$ on the same active support.

### 35.6 Sources and scope

The repo-derived proofs use *petz-gibbs-balanced-marginal-variance-proof.txt* (SHA-256 8417ee6a6f6e1e7394fbba6a4de178a19ded4a981eeb1721bbf705e154076af5), including the mixed derivative from the independent *petz-gibbs-balanced-marginal-window-audit-codex.log*, and *petz-gibbs-parity-robust-window-proof.txt* (SHA-256 5d3ff6c377fb3ddde38267ed80fdba190944611e05968eb7d7164de30b83cb72). The parity verification checked the even moment coefficients, strict quartic gap, fixed-support covariance and the exact residual sign. The trace-exponential input is Golden–Thompson. [Forrester and Thompson, *The Golden–Thompson inequality*, arXiv:1408.2008](https://arxiv.org/abs/1408.2008)

The unrestricted estimate for arbitrary auxiliary $\eta$ and joint witnesses remains open, as does general $C(2)=6$ in Open Problem 8.1. The results in this section are ordinary mathematical proofs with formal coverage outstanding.

## 追加锚（本行以下为增补区）


## 36. Appendix · Sharp conditional variance and a relative-coherence Gibbs window

### 36.1 Ordinary Petz on the reference support

Let $A$ be a density on $\mathbb C^2\otimes E$ with $E$ finite and faithful retained marginal $P=\operatorname{Tr}_E A=\operatorname{diag}(p,q)$ in a chosen eigenbasis, $p\ge q>0$. Let $B=\operatorname{diag}(p\alpha,q\beta)$ be the retained dephasing of $A$, with environmental densities $\alpha,\beta$. First take $A=B$. The coherent case below has the same support $S=\operatorname{supp} B$ by its relative order hypothesis. Write $\iota:S\hookrightarrow\mathbb C^2\otimes E$ and $\Pi=\iota\iota^*$. Use $J$ for either joint reference on $S$ or its zero extension, as required by the formula. Put

$$
\begin{aligned}
T(X)&=\operatorname{Tr}_E(\iota X\iota^*),&
T^*(N)&=\iota^*(N\otimes I_E)\iota,\\
L_P&=P^{-1/2}\otimes I_E,& C_J&=\iota^*\sqrt J L_P,\\
R_J(N)&=C_J(N\otimes I_E)C_J^*,&
b_J&=R_J^*(W)=\operatorname{Tr}_E(C_J^*WC_J).
\end{aligned}
$$

The ordinary Petz map $R_J$ is completely positive and trace preserving since $\operatorname{Tr}_E J=P$. It sends $P$ to $J$. For any Hermitian contraction $W$ on $S$, set $K_J=W-T^*b_J$. Both $b_J$ and $T^*b_J$ are contractions by unital positivity. Hence $\|K_J\|_\infty\le2$ and $\operatorname{Tr}_S JK_J=0$. For a faithful auxiliary density $\eta$ on the retained qubit and $t\in\mathbb R$ define, with natural logarithms,

$$
Z_J(\eta,t)=\operatorname{Tr}_S\exp\bigl(\log J+T^*(\log\eta-\log P)+tK_J\bigr),
\qquad \operatorname{halfOsc}(H)=\frac{\lambda_{\max}(H)-\lambda_{\min}(H)}2.
$$

### 36.2 Exact arithmetic variance at fixed marginal and overlap

**Theorem 36.1 (Sharp residual variance for arbitrary conditional matrices).** For $J=B$, write the zero extension of $W$ in retained blocks $[D_0,U;U^*,D_1]$. Set $\zeta=\operatorname{Tr}(\sqrt\alpha U\sqrt\beta)$, $z=|\zeta|$, $d_0=\operatorname{Tr}\alpha D_0$, $d_1=\operatorname{Tr}\beta D_1$, $s=\sqrt{q/p}$ and $\delta=2\sqrt{pq}$. Then $z\in[0,1]$ and

$$
\operatorname{Var}_B(K_B)\le F_P(z)-p d_0^2-q d_1^2,\qquad
F_P(z)=
\begin{cases}
1+2z+(1-4\delta)z^2,&0\le z\le s,\\
1+(2-4q)z+z^2-4pz^3,&s\le z\le1.
\end{cases}
$$

This holds for arbitrary, possibly noncommuting and singular, $\alpha,\beta$. Over finite environments and conditional pairs at fixed $P,z$, the supremum is $F_P(z)$ even for faithful references and retained-odd unitary tests. The fixed-$P$ supremum is $\max_{0\le z\le1}F_P(z)$. Over faithful $P$ the uniform supremum is $7/4$.

**Proof.** The upper off-diagonal block of $\sqrt B\,\iota W\iota^*\sqrt B$ is $\sqrt{pq}\sqrt\alpha U\sqrt\beta$. The inverse retained factors cancel $\sqrt{pq}$, so $b_B$ has upper entry $\zeta$ and diagonal entries $d_0,d_1$. Schatten Hölder gives $z\le1$. The zero-extended contraction satisfies $U=\Pi_\alpha U\Pi_\beta$, where $\Pi_\alpha,\Pi_\beta$ are the conditional supports. For $L=\iota W\iota^*-b_B\otimes I_E$ we have

$$
\iota^* L^2\iota-K_B^2=\iota^*L(I-\Pi)L\iota\ge0.
$$

In the ambient expansion let $c=\operatorname{Tr}((p\alpha+q\beta)U)$. The trace of the square of the lifted $b_B$ against $B$ is $pd_0^2+qd_1^2+z^2$. The real mixed trace is $pd_0^2+qd_1^2+\operatorname{Re}(\bar\zeta c)$. Since the trace of the squared test is at most one, compression bounds the variance by $1-pd_0^2-qd_1^2+z^2-2\operatorname{Re}(\bar\zeta c)$.

Rotate $U,\zeta,c$ by a common phase to make $\zeta=z$. The bound is phase invariant. Write $a=\sqrt\alpha$, $b=\sqrt\beta$, $M=(I_E+U)/2$, $D=(I_E+\operatorname{Re}U)/2$, where $\operatorname{Re}X=(X+X^*)/2$. For any complex contraction $U$, expansion gives

$$
\begin{aligned}
M^*aM-\operatorname{Re}(aU)&=(I_E-M)^*a(I_E-M)\ge0,\\
D-MM^*&=(I_E-UU^*)/4\ge0,\qquad
D-M^*M=(I_E-U^*U)/4\ge0,\qquad 0\le D\le I_E.
\end{aligned}
$$

Trace against $b\ge0$, then apply Hilbert–Schmidt Cauchy–Schwarz to the cyclic product $\operatorname{Tr}[(aM)(bM^*)]$. This yields

$$
z=\operatorname{Tr}b\operatorname{Re}(aU)\le \operatorname{Tr}bM^*aM
\le\|aM\|_2\|bM^*\|_2\le\sqrt{uv},
\quad u=\operatorname{Tr}\alpha D,\quad v=\operatorname{Tr}\beta D .
$$

Here $u,v\in[0,1]$ and $\operatorname{Re}c=2(pu+qv)-1$. The minimum of $pu+qv$ subject to $uv\ge z^2$ is $\delta z$ for $z\le s$, reached at $(u,v)=(sz,z/s)$, and $q+pz^2$ for $z\ge s$, reached at $(z^2,1)$. For $z>0$, minimize $pz^2/v+qv$ on $[z^2,1]$, whose unconstrained minimizer is $z/s$. At $z=0$ the minimum is zero. The minima agree at $s$. Substituting into $1+2z+z^2-4z(pu+qv)$ gives the envelope. Both minima are at least $z^2$, since $\delta=2ps\ge s$ and $q+pz^2=z^2+q(1-z^2)$. The resulting cubic equals $7/4-(z-1/2)^2(4z+3)$.

For sharpness, at target overlap $x\in[0,1]$ use the minimizing pair $(u_x,v_x)$ and the three joint flag columns

$$
(pu_x,qv_x),\quad(p(1-u_x),0),\quad(0,q(1-v_x)),
\qquad U=\operatorname{diag}(1,-1,-1).
$$

Replace each column $c_i$ by $(1-\epsilon)c_i+\epsilon(p,q)/3$. This preserves $P$, produces a faithful reference for $0<\epsilon<1$, and gives $W^2=I$. The signed recovered entry $g_\epsilon(x)$ is the signed sum of the geometric means of the three columns divided by $\sqrt{pq}$. It is jointly continuous in $(\epsilon,x)$, with $g_0(x)=x$, so the convergence is uniform at fixed $P$. At any interior target $z$, continuity therefore yields $x_\epsilon\to z$ with $g_\epsilon(x_\epsilon)=z$. The positive flag mass tends to the minimum at $z$. For the mixed conditionals the variance is $1+2z+z^2-4z(pu+qv)$, where $pu+qv$ is the positive flag mass. At $z=0$ two equal columns with opposite signs give variance one. At $z=1$ a single positive column gives zero. For $q<1/5$, $F_P(1/2)=7/4-3q/2$. Take the faithful flag approximation at each $q>0$ before letting $q\downarrow0$.

### 36.3 Parity and diagonal auxiliary scaling

**Theorem 36.2 (Explicit Gibbs bounds at a block-diagonal reference).** For any faithful $\eta$, let $\eta_0=\exp(\operatorname{diag}\log\eta)/\operatorname{Tr}\exp(\operatorname{diag}\log\eta)$ in the retained basis, and put $h_0=|(\log\eta)_{01}|$. Then

$$
\log Z_B(\eta,t)\le \tfrac12(\mathcal B|t|+h_0)^2-D(\eta_0\|\eta),
\qquad
\mathcal B=
\begin{cases}
\sqrt7/2,& W\text{ retained-odd},\\
23/16,& W\text{ arbitrary}.
\end{cases}
$$

In particular, faithful diagonal auxiliaries are admissible at every diagonal scale and give coefficients $7/8$ and $529/512$ of $t^2$, respectively. The same diagonal bounds hold for singular diagonal auxiliaries by regularization. For faithful $\eta$ with $h_0\le(\sqrt3-\mathcal B)|t|$, the bound is at most $3t^2/2$, strictly below at nonzero $t$ including the outer edge. For any fixed $0\le\kappa<\sqrt3-\mathcal B$, $h_0\le\kappa |t|$ gives quadratic slack at least $[3-(\mathcal B+\kappa)^2]t^2/2$.

**Proof.** For an odd test, the retained sign $\operatorname{diag}(1,-1)\otimes I_E$ preserves $S$ and $B$, and conjugates $K_B$ to its negative. Its $B$-weighted spectral variable $X$ is symmetric, supported in $[-2,2]$, and has $\mathbb E X^{2m}\le V4^{m-1}$ for $V=7/4$ and $m\ge1$. With $a_m=m!4^{m-1}/(2m)!$, $a_1=1/2$ and $a_{m+1}/a_m=2/(2m+1)\le2/3\le V/2$. The even series therefore gives $\mathbb E e^{tX}\le e^{Vt^2/2}$. Golden–Thompson on $S$ bounds $Z_B(P,t)$ by this spectral moment.

For arbitrary $W$ use the following scalar estimate also used below. For centered $X\in[-2,2]$ with $\mathbb E X^2\le V$, $0<V\le4$, Taylor expansion of $e^{tx}$ at $a=-V/2$ for $t\ge0$ has remainder divided by $(x-a)^2$ equal to $t^2\int_0^1(1-y)e^{t(a+y(x-a))}\,dy$. It increases in $x$. Replacing $x$ by $2$ in that coefficient gives a quadratic majorant whose expected value increases with the second moment. It agrees at $a,2$ with the centered two-point law of variance $V$, with mass $V/(4+V)$ at $2$. Thus for either sign of $t$,

$$
\log\mathbb E e^{tX}\le
\log\frac{V e^{2|t|}+4 e^{-V|t|/2}}{4+V}
\le \tfrac12(1+V/4)^2t^2 .
$$

The last step integrates the tilted variance twice from zero. Every law on an interval has variance at most the squared half-width by measuring squared distance to its midpoint, and tilting preserves the interval. For $X$ the $B$-weighted spectral variable of $K_B$, Golden–Thompson with $V=7/4$ gives the matched bound with $\mathcal B=23/16$.

For diagonal faithful $\eta_0$ use $B_0=\operatorname{diag}((\eta_0)_{00}\alpha,(\eta_0)_{11}\beta)$. It has support $S$ and $\log B+T^*(\log\eta_0-\log P)=\log B_0$ there. For a retained input $N$, the ambient $(i,j)$ return block under either reference is $N_{ij}\sqrt{\alpha_i}\sqrt{\alpha_j}$, where $\alpha_0=\alpha$ and $\alpha_1=\beta$. Cancellation of the retained weights works on both conditional supports, including the off-diagonal blocks, so $R_{B_0}=R_B$ and the score is the same. Apply the matched bounds at $B_0$.

For general faithful $\eta$, $G=\log\eta-\log\eta_0$ is a scalar plus the off-diagonal part of $\log\eta$. The lift $T^*G$ has half oscillation at most $h_0$ and mean $-D(\eta_0\|\eta)$ at $B_0$. More generally, at a reference $J$ a lift with mean $m$ and half oscillation at most $h$ satisfies $F(uT^*G)\le um+u^2h^2/2$ for $F(C)=\log\operatorname{Tr}_S e^{\log J+C}$ by the same tilted-variance bound and Golden–Thompson. Convexity of $F$ gives, when $F(tK_J)\le\mathcal B^2t^2/2$,

$$
F(tK_J+T^*G)\le m+\frac{\mathcal B^2t^2}{2\lambda}+\frac{h^2}{2(1-\lambda)}
\qquad(0<\lambda<1).
$$

Allocate the weights in proportion to $\mathcal B|t|,h$, with zero lengths by limits. This gives the displayed bound with $J=B_0$. The same allocation at $J=B$ with $G=\log\eta-\log P$ gives the alternative radius $\operatorname{halfOsc}(\log\eta-\log P)$ and entropy offset $-D(P\|\eta)$. On the stated outer edge with nonzero $t$, $h_0>0$ implies $D(\eta_0\|\eta)>0$.

For a pure auxiliary define $Z$ by replacing $\eta$ by $(1-\epsilon)\eta+\epsilon I_2/2$ and taking $\epsilon\downarrow0$. The resulting trace exponential compresses the finite generator $\log J-T^*\log P+tK_J$ to $S\cap(\operatorname{ran}\eta\otimes E)$, and the trace is zero if the intersection is zero. In the Gibbs variational principle the divergent negative eigenvalue penalizes the expectation of $T^*(I-\eta)$. Compactness forces maximizing density limits with finite objective onto its kernel, the stated intersection. Testing densities there gives the reverse bound on the limit. If the intersection is zero, the penalty has strictly positive minimum on unit vectors in $S$, so the partition tends to zero. For diagonal $\eta$ the uniform matched bound passes to this limit.

### 36.4 Relative retained coherence and the true joint score

**Theorem 36.3 (Relative Sylvester variance transfer and Gibbs threshold).** Suppose $A$ and its retained dephasing $B$ satisfy $(1-r)B\le A\le(1+r)B$ with $0\le r\le1/16$. They have common support $S$, and for every Hermitian contraction on it,

$$
\begin{aligned}
\|C_A-C_B\|_2^2&\le 2r^2/(1-r),\\
|\operatorname{Var}_A(K_A)-\operatorname{Var}_B(K_B)|&\le4r+8\sqrt2\,r/\sqrt{1-r}\le16r,\\
\log Z_A(P,t)&\le 729t^2/512,\\
\log Z_A(\eta,t)&\le\tfrac12\bigl((27/16)|t|+h\bigr)^2-D(P\|\eta),
\qquad h=\operatorname{halfOsc}(\log\eta-\log P)
\end{aligned}
$$

for faithful $\eta$. In particular $h\le\gamma|t|$, $\gamma=\sqrt3-27/16>0$, gives the $3t^2/2$ threshold, strict for $t\ne0$. These constants hold for arbitrarily small positive $q$ and arbitrary conditional ranks.

**Proof.** On $S$ put $X=\sqrt A-\sqrt B$ and $G=B^{-1/2}(A-B)B^{-1/2}$, so $\|G\|_\infty\le r$. The order hypothesis gives $A^{-1/2}BA^{-1/2}\le I_S/(1-r)$. In a common eigenbasis of $B$ and $L_P|_S$, with $Bv_j=b_jv_j$, the Sylvester identity $\sqrt A X+X\sqrt B=A-B$ gives

$$
Xv_j=(\sqrt A+\sqrt{b_j}I_S)^{-1}\sqrt B\,G\sqrt{b_j}v_j,
\qquad \|Xv_j\|\le r\sqrt{b_j}/\sqrt{1-r}.
$$

Insert $\sqrt A A^{-1/2}$ before $\sqrt B$ and use contractivity of $(\sqrt A+\sqrt{b_j}I_S)^{-1}\sqrt A$ for this bound. Squaring and summing with the **right** weights of $L_P^2$ gives the first estimate since $\operatorname{Tr}BL_P^2=\operatorname{Tr}PP^{-1}=2$. For retained unit $v$, the isometry $V_v:e\mapsto v\otimes e$ satisfies $\|C_J V_v\|_2=1$ by trace preservation. The difference between the two quadratic forms of $W$ on these amplitudes is bounded by $2\|(C_A-C_B)V_v\|_2$. Taking the supremum over $v$ gives $\|b_A-b_B\|_\infty\le2\sqrt2\,r/\sqrt{1-r}$.

Both residuals are centered. Since $\|A-B\|_1\le\|\sqrt B\|_2^2\|G\|_\infty\le r$, $\|K_J\|_\infty\le2$ and $\|K_A-K_B\|_\infty\le\|b_A-b_B\|_\infty$, expanding the difference of squared scores bounds the variance change by $4r+4\|b_A-b_B\|_\infty$. At $r\le1/16$, $2/(1-r)\le32/15<9/4$, proving the rounded transfer. Theorem 36.1 now gives $\operatorname{Var}_A(K_A)\le11/4$. Apply the two-point bound of Theorem 36.2 with $V=11/4$, whose mass at $2$ is $11/27$ and whose other point is $-11/8$. Golden–Thompson and the allocation with $G=\log\eta-\log P$ yield the two partition bounds. At the outer edge for $t\ne0$, $D(P\|\eta)>0$. At fixed faithful $P$, the full half oscillation diverges when a pure auxiliary is approached by the regularization above.

### 36.5 Coherent family and actual marginal comparison

**Proposition 36.4 (Real coherent examples and the physical region).** For the coherent references of Theorem 36.3 and any density $\rho$ on $S$, put $Q=T\rho$, $n=\|\rho-R_A(Q)\|_1$, $\Delta=D(\rho\|A)-D(Q\|P)$. For faithful $Q$ and $n>0$, the physical condition $h_Q=\operatorname{halfOsc}(\log Q-\log P)\le\gamma n/3$ gives $n^2<6\Delta$. There are real references with relative norm exactly $1/16$ and physical sources with $[Q,P]\ne0$ satisfying it, for every $0<q<1/2$.

**Proof.** With $\Gamma$ the normalized Gibbs density defining $Z_A(\eta,t)$, expansion of its logarithm gives the exact identity on $S$,

$$
\log Z_A(\eta,t)
=t\operatorname{Tr} W(\rho-R_A(Q))-\Delta-D(Q\|\eta)+D(\rho\|\Gamma).
$$

This holds for singular $\rho$ on $S$ as well. At the residual sign $W=\operatorname{sgn}(\rho-R_A(Q))$, $\eta=Q$ and $t=n/3$ the lower bound is $n^2/3-\Delta$. The strict partition threshold gives the claimed result. For $n=0$ the non-strict inequality follows from data processing. For a free auxiliary, the identity permits a Gibbs optimizer with marginal different from $\eta$.

For the example take $E=\mathbb C^2$, $\alpha=\operatorname{diag}(3/4,1/4)$, $\beta=\operatorname{diag}(1/4,3/4)$, and $C=[0,1;1,0]$. Use the joint reference

$$
A=B^{1/2}\left(I+\tfrac1{16}\begin{bmatrix}0&C\\ C^*&0\end{bmatrix}\right)B^{1/2},
\qquad B=\operatorname{diag}(p\alpha,q\beta).
$$

The off-diagonal block is nonzero and traceless, so the retained marginal is $P$ and the dephasing is $B$. The relative difference has norm exactly $1/16$. The commutator with $P\otimes I_E$ is nonzero for $p>q$. The actual joint return satisfies $R_A(P)=A$. Adding an unused environmental direction gives the same formulas on an ambient-singular reference. Write $X_R$ for the retained copy of $C$. Put $\epsilon=q/8192$, $\tau=\operatorname{diag}(1,0)$ and $\rho=A+\operatorname{diag}(1,-1,0,0)/32+\epsilon X_R\otimes\tau$. From $A\ge 15B/16$ the lower bounds on the two diagonal blocks of $15B/16+\operatorname{diag}(1,-1,0,0)/32$ are $15p/64-1/32$ and $15q/64$, both at least $q/8$. Thus $\rho$ is a density faithful on the active support. It has $Q=P+\epsilon X_R$, so $[P,Q]\ne0$. Contractivity gives $n\ge1/16-4\epsilon>1/32$. Along the segment from $P$ to $Q$ the logarithm resolvent gives $h_Q\le\epsilon/(q-\epsilon)=1/8191<\gamma n/3$, using $\gamma>1/24$.

The direct physical Pinsker bound already works on the wider region $h_Q\le n/3$ for general joint references with faithful $Q,P$. With $d=\|Q-P\|_1$, midpoint trace duality and two retained Pinsker inequalities give $d^2\le D(Q\|P)+D(P\|Q)\le h_Qd$, and $D(Q\|P)\le h_Qd-d^2/2$. Contractivity gives $\|\rho-A\|_1\ge n-d$. Thus in this region

$$
\Delta\ge n^2/2-nh_Q+(n-d)(h_Q-d)\ge n^2/6.
$$

For $n>0$ the joint Pinsker step is strict, by measurement in the Helstrom projection and strict binary Pinsker for distinct probabilities. At block-diagonal $B$, changing base to $B_0$ from $\log Q$ preserves $\Delta$ as well as the return map, and the wider physical criterion uses $h_Q=|(\log Q)_{01}|$. For diagonal physical $Q$ the identity $\Delta=D(\rho\|R_B(Q))$ holds blockwise, including one occupied block, and gives $n^2\le2\Delta$.

### 36.6 Sources and scope

The signed flags and the two scalar branches come from *petz-gibbs-variance-sharp-flags-proof.txt* §§5–6 (SHA-256 `bda00799a0a8c0b00553e90d5559922292b73ee12fd38b941e6383b4cc5f3b44`). The midpoint transfer and diagonal change of base use *petz-odd-conditional-coherent-variance-proof.txt* (SHA-256 `eb51e2a022995bec72c1fc38a59f4ea95d12668fbe0f6a2e3b9434d44074bc7b`). The weighted estimate and its free-auxiliary application use *petz-relative-retained-coherence-sylvester-proof.txt* (SHA-256 `ff460091e22d965da4eb6cdcdbb25cc0ff2c271b5fd75b8ead9b01e462550a09`), whose right-weighted Sylvester step comes from *petz-bounded-rank-degenerate-reference-floor/proof.txt* §4. The independent analytical audit *petz-coherent-gibbs-independent-audit-codex.log* checked the supported matrix identities, both sharpness branches, the two-point majorant, and the small-eigenvalue transfer. Its separate numerical checks included ambient-singular supports and genuinely coherent references down to $q=10^{-40}$.

The $7/4$ sharpness concerns arithmetic variance. The optimal matrix log-partition coefficient is a separate question. The earlier lifted-marginal proof in *coherent-qubit-flag-gibbs.txt* already gives the unrestricted $3t^2/2$ threshold for retained-block-diagonal references via the physical finite-loss estimate and square completion. The explicit window of Theorem 36.3 is for free auxiliaries at genuinely retained-coherent references. Its physical application falls inside the wider Pinsker region above.

## 追加锚（本行以下为增补区）

## 37. Ordinary Petz fidelity for blocks with distinct environment labels

**Theorem 37.1 (Fidelity, sharp trace bound, and exact recovery).** Let $R,E$ be finite-dimensional Hilbert spaces with fixed orthonormal bases. Let $Q=\operatorname{diag}(q_i)$ on $R$ and $\kappa=\operatorname{diag}(x_e)$ on $E$ be faithful densities, and let $P$ be any density on $R$. Put $\tau=P\otimes\kappa$ and $\Sigma=Q\otimes\kappa$. Let $\sigma$ be a density with the product diagonal of $\Sigma$, block diagonal for a partition of the product basis such that each block contains at most one vector for each environment label $e$. Assume $\operatorname{Tr}_R\sigma=\kappa$. This assumption holds in particular if each block also contains at most one vector for each retained label $i$. Blocks may have arbitrary sizes and complex entries subject to positivity. The actual partial trace $\operatorname{Tr}_E$ gives the retained marginals $P,Q$ of $\tau,\sigma$. Both environment marginals equal $\kappa$.

Assume $\Delta=D(\tau\|\sigma)-D(P\|Q)<\infty$, with natural logarithms. Define the ordinary Petz channel and its returned source by

$$
\mathcal R_\sigma(X)=\sqrt\sigma\,(Q^{-1/2}XQ^{-1/2}\otimes I_E)\,\sqrt\sigma,
\qquad \rho_P=\mathcal R_\sigma(P).
$$

For root fidelity $F(A,B)=\|\sqrt A\sqrt B\|_1$ and the full trace norm,

$$
F(\tau,\rho_P)\ge e^{-\Delta/2},\qquad
\|\tau-\rho_P\|_1^2\le 4(1-e^{-\Delta})\le 4\Delta.
$$

The uniform linear coefficient $4$ is sharp. Moreover, $\rho_P=\tau$ if and only if $\Delta=0$, equivalently $\sigma|i,e\rangle=q_i x_e|i,e\rangle$ for every $i$ with $P_{ii}>0$ and every $e$. The conclusions include singular $\sigma$ of finite loss and arbitrary rank of $P$, with no lower spectral floor on the faithful marginals. The block hypothesis can be replaced by diagonality of the compression of every spectral projection of $\sigma$ to each fixed environment label, in the displayed retained basis.

For every integer $N\ge1$, forward partial trace sends $\tau^{\otimes N}$ and $\sigma^{\otimes N}$ to $P^{\otimes N},Q^{\otimes N}$ exactly. In the reverse binary experiment $\mathcal R_\sigma^{\otimes N}$ sends $Q^{\otimes N}$ to $\sigma^{\otimes N}$ exactly and $P^{\otimes N}$ to $\rho_P^{\otimes N}$ with error

$$
\tfrac12\|\tau^{\otimes N}-\rho_P^{\otimes N}\|_1\le\sqrt{1-e^{-N\Delta}}.
$$

**Proof.** Write $v=|i,e\rangle$, $a_v=q_i x_e$ and $w_v=P_{ii}x_e$. Every spectral function of $\sigma$ has diagonal compression to a fixed $e$. Thus its trace against $\tau$ uses only the diagonal weights $w_v$, which sum to one. In particular the compression of $\sigma$ summed over $e$ gives $Q$. The map $\mathcal R_\sigma$ is completely positive and trace preserving by this marginal identity, and $\mathcal R_\sigma(Q)=\sigma$.

Let $\nu_v$ be the spectral law of $\sigma$ at $v$. Its mean is $a_v$. Choose $v$ with probability $w_v$, then $\lambda$ with law $\nu_v$. The mass at zero is $\operatorname{Tr}\tau\,\Pi_{\ker\sigma}=0$ by finite loss. The product relative entropy identity gives $D(\tau\|\Sigma)=D(P\|Q)$. Therefore $\Delta=\operatorname{Tr}\tau(\log\Sigma-\log\sigma)$, with the latter logarithm evaluated on the support of $\sigma$. For $Y=\sqrt{\lambda/a_v}$ under the mixture,

$$
\Delta=-2\mathbb E\log Y,\qquad \mathbb E(Y^2\mid v)=1,\qquad
e^{-\Delta/2}\le\gamma:=\mathbb E Y\le1.
$$

The last inequalities use Jensen's inequality for the logarithm and Cauchy–Schwarz. For the physical overlap put $A=\sqrt\Sigma$, $B=\sqrt\sigma$ and $K=Q^{-1/2}P Q^{-1/2}\otimes I_E$. The row-first Hilbert–Schmidt vectorizations of $A\sqrt K$ and $B\sqrt K$ are unit purifications with row states $AKA=\tau$ and $BKB=\rho_P$. Since $K$ connects only coordinates in the same environment label and $B$ compresses diagonally there, their inner product is

$$
\operatorname{Tr} KAB=\sum_v(P_{ii}/q_i)\sqrt{a_v}\,B_{vv}
=\sum_v w_v\,B_{vv}/\sqrt{a_v}=\gamma.
$$

The purification characterization gives $F\ge\gamma$. The pure-state distance is $2\sqrt{1-\gamma^2}$, which bounds the row-state distance by contractivity under partial trace. Use $1-e^{-\Delta}\le\Delta$ for the linear bound. The tensor powers of these same purifications have overlap $\gamma^N$, so the same partial trace argument proves the reverse experimental bound.

If $\Delta=0$, equality in the scalar bounds gives $Y=1$ almost surely. This means exactly that $\nu_v$ is concentrated at $a_v$ whenever $w_v>0$, or $\sigma v=a_vv$ on those basis vectors. The spectral condition conversely gives $\Delta=0$. The trace estimate then gives $\rho_P=\tau$. If $\rho_P=\tau$, the same Petz channel reverses both inputs because it sends $Q$ to $\sigma$. Data processing under the forward and reverse channels gives equality of the two relative entropies.

For sharpness take $R=E=\mathbb C^2$ and let $h\downarrow0$. Use

$$
x=(1+h^2)^{-1},\quad y=h^2 x,\quad (q_1,q_2)=(h^4,1)/(1+h^4),\quad
\kappa=\operatorname{diag}(x,y),\quad
P=\begin{pmatrix}y&r\sqrt{xy}\\r\sqrt{xy}&x\end{pmatrix},\quad r=1-h^2.
$$

Add to $\Sigma$ the real off-diagonal coupling $\epsilon=h^8$ between $(1,1)$ and $(2,2)$ and its adjoint. Both partial traces are unchanged. The active block $M$ has diagonal $a=xq_1, b=yq_2$ and determinant $ab-\epsilon^2>0$ for small $h$ since $\epsilon/\sqrt{ab}\sim h^5$. Also $\det P=xy(1-r^2)>0$. The two active diagonal weights in $\tau$ are both $xy$, so the trace of the block logarithm gives exactly

$$
\Delta=-xy\log(1-\epsilon^2/(ab))\sim h^{12}.
$$

The square root of the active block is $(M+\sqrt{ab-\epsilon^2}I)/d$, with $d=\sqrt{a+b+2\sqrt{ab-\epsilon^2}}\sim\sqrt b\sim h$. This formula follows by squaring and using the characteristic equation of $M$. Multiplying the actual Petz factors gives

$$
(\rho_P)_{(2,1),(2,2)}
=\sqrt{xq_2}\,\frac{r\sqrt{xy}}{\sqrt{q_1 q_2}}\,\frac{\epsilon}{d}
=\frac{\epsilon r x\sqrt y}{\sqrt{q_1}d}\sim h^6,
\qquad \tau_{(2,1),(2,2)}=0.
$$

A Hermitian test of operator norm one on this conjugate pair gives a full trace norm at least twice the absolute entry. The upper bound then gives $\|\tau-\rho_P\|_1\sim 2h^6$, so the quotient tends to $4$ as both retained spectra and the environment spectrum approach the boundary.

### 37.1 Source and scope

The ordinary proof is from *petz-ordinary-fidelity-distinct-environment-blocks-proof.txt* (SHA-256 `c48dc99df0acadfddfc4c87bbc058a51c1b81cff1c033672d44fbb1732f472e8`). The sharpness family comes from *joint-spectral-escape.proof.txt* §§3–4. The independent review `6b0d51048131bd5847267ca2`, attempt 1, approved the theorem and gave the direct block calculation used above. The exact block cases in *petz-product-source-fidelity-replay.py* check a three-coordinate coherence block with a rank-one source and a singular reference with finite positive loss. The theorem concerns product sources and the stated spectral-compression condition. Even a path of couplings between distinct environment labels can produce a spectral projection joining two retained labels in the same environment, so the hypothesis concerns spectral projections as well as matrix entries of the reference.

## 追加锚（本行以下为增补区）
