# Ordinary Petz marginal noise and boundary testing — continuation XII

> The atomizer is `generic-v1`. This volume contains ordinary mathematical proofs. The main library records their formalization and freezing. New sections follow the final append anchor.

This continuation starts at §907 and uses the physical conventions and scalar integrals of Continuation XI at Theory revision `fa71f2c56a66464183d46dd5110a89e72fd650a8`. The results below are deductions from the supported relative-entropy and square-root calculations in that volume. [Continuation XI](https://github.com/the-omega-institute/trureturing-source-theories/blob/fa71f2c56a66464183d46dd5110a89e72fd650a8/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XI.md)

## 907. The forward Schur energy on the actual singular support

**Theorem 907.1 (Coefficient four with one main flag and zero source cross block).** Let $h^2=s$, $c=1-r$ and $Q=\operatorname{diag}(1,s)/(1+s)$. Consider a finite joint reference $B=\mathcal B/(1+s)$ with actual retained marginal $Q$ and main and tail blocks
$$
\mathcal B=\begin{pmatrix}M&V\\V^*&N\end{pmatrix},\qquad
M=c\operatorname{diag}(1,s),\qquad V=t\sqrt s\binom{G}{F}.
$$
The main environment has one flag. The two retained diagonal blocks of $N$ are $A_0,sB_0$ with $\operatorname{Tr}A_0=\operatorname{Tr}B_0=r$. The tail has actual retained marginal $rQ$ after division by $1+s$. The row $F$ is on physical high tail coordinates, the row $G$ is on physical low tail coordinates, and both annihilate $\ker N$. Let $A=A_M\oplus A_T$ be a source with $\operatorname{Tr}A_T=r$, supported on $B$, and with retained marginal $P$ in a fixed compact set of faithful qubit densities. Write $L$ for the low retained unit vector, $p=\langle L,PL\rangle$, $\Delta=D(A\Vert B)-D(P\Vert Q)$, and $e=\|A-\mathcal R_B(P)\|_1$ for the actual ordinary Petz error. Suppose $r,s\to0$, $r=O(s)$ and
$$
\eta=\|M^{-1/2}VN^{-1/2}\|_2=o\!\left(\min\{1,\sqrt{s\log(1/r)}\}\right),
$$
using the supported inverse. Then $e^2\le(4\|PL\|^2/p+o(1))\Delta$ uniformly on positive loss, in particular $\limsup e^2/\Delta\le4$. For any common reference in this class the actual product Petz channel has normalized trace-distance error at most $\sqrt{1-(1-C\Delta_*)_+^{2m}}$ on $m$ copies, where $\Delta_*=\sup_P\Delta$. The forward channel is the exact partial trace.

*Proof.* Work on the common reference support of $\mathcal B$ and $M\oplus N$, which coincide for $\eta<1$ by the relative Schur bound. Let $\bar B=(M\oplus N)/(1+s)$ and $\bar\Delta=D(A\Vert\bar B)-D(P\Vert Q)$. If $P_M=A_M/c$ and $P_T=\operatorname{Tr}_{\rm env}(A_T)/r$, splitting the relative entropy gives
$$
\bar\Delta=cD(P_M\Vert P)+rD(P_T\Vert P)
+r\big[D(A_T/r\Vert B_T/r)-D(P_T\Vert Q)\big],\qquad B_T=N/(1+s).
$$
All three contributions are nonnegative. In particular $P_M=P+O(r)$ and $c\|P_M-P\|_1\le C\sqrt{r\bar\Delta}$ by the retained mass identity and Pinsker on the second contribution. With zero cross block the Gibbs control in §889 gives $\|\sqrt{A_T}-\sqrt P Q^{-1/2}\sqrt{B_T}\|_2^2\le C\bar\Delta$. Indeed its entropy term is exactly the last two contributions in the displayed split. The supported version follows by faithful mixing at the same tail marginal and passing to the limit as in §905. By Schatten Hölder the tail Gram states differ by $O(\sqrt{r\bar\Delta})$, since both tail factors have squared norm $r$. The main purification factors differ by $O(\sqrt{r\bar\Delta})$ by the compact spectral floor. Thus the baseline trace residual is $O(\sqrt{r\bar\Delta})$, and the squared distance of its purification factor from a source purification is $O(\bar\Delta)$.

Write $R_M=(M+\xi I)^{-1}$ and $R_N=(N+\xi I)^{-1}$ on the positive supports. In the difference of log traces from $\bar B$ to $B$, the off-diagonal resolvent entries pair with zero source entries. The main diagonal increment is at least $R_M V R_N V^* R_M$ and the tail diagonal increment is positive. These are the inverse Schur identities, or the diagonal terms in the relative Neumann series in $V$. Hence $\Delta-\bar\Delta$ is bounded below by the integrated main quadratic with metric $A_M$. In an eigenbasis of $N$ with positive eigenvalues $\beta$, let $T_f,T_g$ be the diagonal forward and reverse pieces of that quadratic. The same metric is used in both. For example, with $I(y,z)=z\int_0^\infty ((y+\xi)(z+\xi)^2)^{-1}\,d\xi$, the forward term on any set $J$ of columns is
$$
T_{f,J}=t^2(P_M)_{LL}\sum_{\beta\in J}|F_\beta|^2 I(\beta,cs).
$$
The reverse corresponding integrand is $c(P_M)_{HH} t^2s |G_\beta|^2/[(c+\xi)^2(\beta+\xi)]$. Put $\ell=\log(1/r)$ and $d_0=\sqrt\ell$. Split only the actual positive spectral columns at $\beta=s e^{-d_0}$, using subscripts $S,D$ for shallow and deep. Since $N\le2\operatorname{diag}(A_0,sB_0)$, integrating the reverse term between $2r$ and a fixed positive constant gives $T_g\ge c_0t^2s\ell\|G\|^2$. Integrating the forward term on each deep column up to $cs$ gives $T_{f,D}\ge c_0d_0 t^2\|F_D\|^2/s$.

The metric $A_M$ has a uniform floor. On deep columns its full quadratic, including its mixed term, dominates a fixed positive multiple of both diagonal pieces. For shallow columns put $z=cs$ and use the profile $z/(z+\xi)$ for the forward row. The pointwise reverse profile is bounded by one. The square of the first profile integral against $(\beta+\xi)^{-1}d\xi$, divided by its second profile integral, is bounded by $2+\log_+(z/\beta)$ by the scalar formula of §896. Thus the absolute shallow mixed term, summed by Cauchy–Schwarz, is at most $C\sqrt{(1+d_0)T_{f,S}}\,t\sqrt s\,\|G\|$. Using the full $T_g$ bound and $d_0=o(\ell)$, this costs $o(T_{f,S}+T_g)$. Together the two parts give
$$
\Delta\ge\bar\Delta+(1-o(1))T_{f,S}+c_1(T_{f,D}+T_g)
$$
with $c_1>0$. All the spectral pieces are on the actual support.

For the recovery, use $R=M\oplus N$ and the linear term $Y$ of $\sqrt{\mathcal B}$ at $R$. Write $Y_f,Y_g$ for its two bridge contributions. Apply the commuting row weight $W_0=\operatorname{diag}(1,h^{-1})\oplus h^{-1}I$. Its conversion to the actual weight $R_h=Q^{-1/2}/\sqrt{1+s}$ is contractive. The relative square-root estimate of §879 gives
$$
\|W_0(\sqrt{\mathcal B}-\sqrt R-Y)\|_2
 \le C\eta\big(\|W_0Y_f\|_2+\|W_0Y_g\|_2\big).
$$
On an actual tail eigenvector the forward denominator is $\sqrt{cs}+\sqrt\beta$ and the reverse denominator is $\sqrt c+\sqrt\beta$. By Lemma 864.2 the weighted forward term is $O(\sqrt{T_f})$, its deep part is $O(\sqrt{T_{f,D}/d_0})$, and the weighted reverse term is $O(t\|G\|)=O(\sqrt{T_g/(s\ell)})$. Independently both weighted terms have absolute norm $O(\eta)$. For the forward term use $t\|F N^{-1/2}\|\le C\eta$ and the denominator at least $\sqrt\beta$. For the reverse term use $th\|G N^{-1/2}\|\le C\eta$ and $\|N\|=O(r)=O(s)$. Consequently the weighted remainder and the quadratic Gram term are $o(\sqrt\Delta)$ by the rate for $\eta$.

In the linear Gram term the baseline normalized tail factor has operator norm $O(\sqrt r)$ by the upper bound on $N$. The reverse main-row term carries a factor $h$ and the reverse tail-row term meets that baseline tail factor. Their combined trace norm is $O((h+\sqrt r)t\|G\|)=o(\sqrt{T_g})$ by $r=O(s)$ and $\ell\to\infty$. The relevant products have rank bounded by the main dimension. The forward tail-row term is negligible for the same reason. In the remaining shallow main-row term the baseline normalized main block is $\sqrt c\,I$. Its full trace norm, including its adjoint, is
$$
2\sqrt c\,\|PL\|\,t\left(\sum_{\beta\in S}
 \frac{|F_\beta|^2}{(\sqrt{cs}+\sqrt\beta)^2}\right)^{1/2}.
$$
Lemma 864.2 bounds its square by $4c\|PL\|^2 T_{f,S}/(P_M)_{LL}$. Add the $o(\sqrt\Delta)$ terms and the baseline trace residual. This gives the coefficient in the theorem.

For the product bound remove the reverse tail-row main-column block of the normalized recovery factor by the unitary row rotation of §897. The main factor has a fixed singular-value floor after normalization by $P$. The skew-adjoint generator has norm $O(t\|G\|)=O(\eta)$. Its opposite block after multiplying the baseline is $O(\sqrt r\,t\|G\|)=o(\sqrt{T_g})$. All quadratic rotation errors are $O(\eta)(\sqrt{T_f}+t\|G\|)=o(\sqrt\Delta)$, as for the weighted remainder. Thus the rotated recovery factor is within $O(\sqrt\Delta)$ of the baseline in Hilbert–Schmidt norm. Its Gram state is the original ordinary return. Combining this with the baseline source purification bound and tensorizing their overlaps proves the common-channel estimate. $\square$

**Proposition 907.2 (An active singular tail with divergent completion cost and nonzero limiting score).** There is a fixed finite-dimensional family in Theorem 907.1 for which every split $E$ reducing $D=\operatorname{diag}(A_0,sB_0)$ and the retained projections and containing the two bridge inputs, and every supported completion $H\le CD$ of §905 for any fixed $C$, incurs $b+b_E=\Omega(n)$, with $\log(1/s)=\log(1/r)=\sqrt n$. The forward bridge on the same coupled singular tail supplies a nonzero leading residual. More precisely, take $P=\operatorname{diag}(p_H,p_L)$ faithful and fixed, and put $a=1/8$. With the convention for $I$ above,
$$
\lim\frac e t=\frac{2p_L\sqrt a}{1+\sqrt a},\qquad
\lim\frac{\Delta}{t^2}
 =a\big[p_L I(a,1)+p_H I(1,a)\big]>0 .
$$
The reference is common to all such sources, and both limits are uniform on compact faithful diagonal sets.

*Proof.* Take $r=s=t=e^{-\sqrt n}$, $d=\epsilon=2^{-n}$ and $\alpha=r/8$. Use disjoint environment labels $X_0,X_1,X_2,Y_0,Y_1$ and a star label in the tail. The coupled block is on the high $X$ and low $Y$ coordinates. There its two physical diagonals are $D_H=\alpha\operatorname{diag}(d,d\epsilon,1)$ and $D_L=\alpha\operatorname{diag}(d,d\epsilon)$. Put $u=(1,1,d)^T$, $v=(\sqrt{1+d},1)^T$, and $m=u^*D_Hu=v^*D_Lv=\alpha d(1+d+\epsilon)$. Use off-diagonal $D_Huv^*D_L/m$. Whitening by the physical diagonal gives an identity with one saturated rank-one cross block, so this matrix $N$ is positive with the single kernel line generated by $k=(u,-v)$. The zero coherence trace follows from the disjoint labels. On high $Y$ put equal fillers with total conditional mass $r/8$, and do the same on low $X$. Give the two star coordinates the remaining conditional masses so that each conditional has trace $r$. These masses are positive and of order $r$. The only tail coherence is the stated coupled block.

The high forward row is $F=\sqrt\alpha(-2d,d,1)$ on $X$, and the reverse row $G$ is the square root of the isolated low star conditional mass. The forward row annihilates $k$, and the physical weighted norm $\|F D_H^{-1/2}\|$ is bounded. Its supported inverse norm against $N$ is bounded by the same norm. Indeed the whitened column $D^{-1/2}F^*$ is orthogonal to the white kernel $D^{1/2}k$, and the whitened matrix on its support has eigenvalues at least one. Solving the linear equation in those coordinates gives the claimed quadratic inverse bound. The reverse supported inverse is immediate on the isolated low star. Thus $\eta=O(t)$, giving positivity with the same support and both exact reference marginal and rate hypotheses. The bridge joins different environment flags and has zero retained trace.

All $X$ coordinates have distinct high conditional eigenvalues, separated from the padded high $Y$ and star values. Each occurs in $F$, so any allowed $E$ contains them all. The inactive compression is then physically diagonal. On the normalized line of $k$ the shorted eigenvalue is of order $\alpha d\epsilon$ by its inverse moment. The log expectation of $D$ is $\log\alpha+\log d+\big(1/2+O(d)\big)\log\epsilon+O(d^2|\log d|)$ there, since its squared weight on the deepest pair is $2/(4+d+d^2)$ and on the shallow coordinate is $d^2/(4+d+d^2)$. Thus the shorted Jensen gap is $\tfrac12\log(1/\epsilon)-O(1)$. Proposition 906.1 applies to every allowed split and proves the asserted growth.

The normalized coupled block $N/\alpha$ has top eigenvalue $1+O(d^2)$ with unit eigenvector $z=X_2+O(d)$, by its Schur complement against the remaining block of norm $O(d)$ and its off-diagonal of size $O(d)$. Every other positive eigenvalue is at least $\alpha d\epsilon$ in the original scale. To see this, its nonzero spectrum is the nonzero spectrum of $W^{1/2}DW^{1/2}$ for the whitened matrix $W$ just described, and $W$ has positive eigenvalues at least one. The row satisfies $|Fz|^2=\alpha(1+o(1))$ and $\|F(I-|z\rangle\langle z|)\|=O(\sqrt\alpha d)$.

Construct $A_T$ in the actual $N$ eigenbasis. Outside the coupled block use the matching conditional diagonal masses multiplied by $p_H$ or $p_L$. On $z$, whose eigenvalue is $\beta$, use mass $p_H\beta$, and give zero mass to the rest of the coupled block. Adjust the high star mass by $O(d)$ to make $\operatorname{Tr}A_T=r$. This size bound follows because the discarded total conditional mass of the coupled coordinates is $O(\alpha d/s)=O(d)$ and $|\beta-\alpha|=O(\alpha d^2)$. The star stays positive. The disjoint high and low labels give a diagonal retained marginal for $A_T$, and $A_M=P-\operatorname{Tr}_{\rm env} A_T$ is positive and diagonal with $A_M=cP+O(d)$. This gives both exact source marginal and support inclusion. In the baseline split the diagonal relative-entropy ratios on every unchanged padded coordinate are precisely $p_j/q_j$. The high star adjustment costs $O(d)$ in the log trace after subtracting its retained term. On $z$ the ratio is $p_H/q_H$ while its low retained probability is $O(d^2)$. Its remaining contribution after the retained subtraction is $O(r d^2(1+\log(1/s)))$. The main contribution after the same subtraction is $c D(P_M\Vert P)=O(d^2)$. Thus $\bar\Delta=O(d)=o(t^2)$.

Compute the entropy increment using the two actual diagonal resolvent Schur terms. Each lies between its second-order quadratic and $(1-\eta^2)^{-1}$ times that quadratic. The source is diagonal in the main retained basis and in the actual tail eigenbasis. At the top the deep forward term is $O(t^2 d^2(1+\log(1/\epsilon)))$ by the eigenvalue floor and the forward integral. At the bottom it vanishes by the chosen source weights. The reverse terms on the isolated star are, respectively, $O(t^2sr(1+\log(1/(sr))))$ and $O(t^2r)$ from its eigenvalue of order $sr$ and source mass of order $r$. The only leading terms are the forward ones on $z$. Substituting $\xi=s u$ and $\beta/s\to a$, the top quadratic divided by $t^2$ tends to $p_L a I(a,1)$, and the bottom one tends to $p_H a I(1,a)$. This proves the loss limit. In the trace expansion of Theorem 907.1 only the main low row to $z$ and its adjoint survive at order $t$. The coefficient is $2\sqrt c\,p_L\,|Fz|/(\sqrt{cs}+\sqrt\beta)$, which proves the residual limit. $\square$

## 追加锚（本行以下为增补区）

## 908. Correction of the loss coefficient in Proposition 907.2

**Proposition 908.1 (Loss and score of the active singular tail).** For the physical family of Proposition 907.2 with $a=1/8$, the corrected limits are
$$
\lim\frac{\Delta}{t^2}=p_La I(a,1)=p_L\frac{8\log 8-7}{49},\qquad
\lim\frac{e}{t}=\frac{2p_L\sqrt a}{1+\sqrt a}.
$$
In particular $e^2/\Delta$ tends to $4p_L\big[(1+\sqrt a)^2 I(a,1)\big]^{-1}$. Both limits are uniform on compact faithful diagonal label sets.

*Proof.* Use the actual common positive support and the two Schur quadratics of Proposition 907.2. At the shallow eigenvector $z$ the tail source mass is $p_H\beta$ and the forward row contributes $|Fz|^2$, with $\beta/s\to a$ and $|Fz|^2/s\to a$. The main quadratic divided by $t^2$ is
$$
c(P_M)_{LL}s|Fz|^2\int_0^\infty\frac{d\xi}{(cs+\xi)^2(\beta+\xi)}
\ \longrightarrow\ p_L a I(a,1).
$$
The tail quadratic divided by $t^2$ is
$$
p_H\beta s|Fz|^2\int_0^\infty\frac{d\xi}{(cs+\xi)(\beta+\xi)^2}
=p_H s\,\frac{\beta}{s}\frac{|Fz|^2}{s}
 \int_0^\infty\frac{du}{(c+u)(\beta/s+u)^2}.
$$
It is of order $s$ because its source weight is a tail mass. This factor was missing in the loss limit of §907.2. The other tail coordinates and the baseline loss are already $o(t^2)$ by the estimates of that proposition. The relative Schur correction is $1+O(\eta^2)$, so this gives the corrected loss. The weighted square-root expansion yields the stated residual from its leading main-to-$z$ entry and its adjoint. $\square$

## 追加锚（本行以下为增补区）
