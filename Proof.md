# A constructive threshold bound for one-way BB84

Write $q$ for the observed error in either basis, $\eta$ for the private flip probability, and $m$ for the number of sifted bits per block. The results are:

1. At $(q,\eta,m)=(0.130137,0.393,2000)$ the rate exceeds $2.98\cdot10^{-18}$ bits per sifted bit by an independent lower-bound calculation. The official interval also excludes zero.
2. For unrestricted finite blocks, let $s_*$ be the unique root in $(0,1)$ of $s^3+3s^2-s-1=0$. Then
   $$q_{\sup}\ \ge\ q_*:=\frac{1-\sqrt{1-s_*^2}}2=0.13115101070766013618\ldots.$$

## From the protocol to a binary experiment

Use the symmetric security reduction in the task statement. The protocol is noisy repetition as in Kern and Renes, arXiv:0712.1494, §2.1.1, Eq. (19), where the physical and local errors are denoted by $p$ and $q$ respectively. For independent private flips $F_i$, put $T_i=X_i\oplus F_i$, $U=T_1$, and publish $V_i=T_1\oplus T_i$ for $i>1$. Set $V_1=0$. The uniform string $T$ is independent of $F$, and $U$ is uniform given $V$. No decision by Bob affects the blocks retained.

For clarity, independent bit and phase errors are worst here. With Bell weights $p_{00}=1-2q+t$, $p_{01}=p_{10}=q-t$, $p_{11}=t$, set $p_{\cdot j}=\sum_i p_{ij}$. From the pure signal $\sum_j(-1)^{xj}\sqrt{p_{\cdot j}}|j\rangle$ use diagonal Kraus operators with entries $\sqrt{p_{ij}/p_{\cdot j}}$ and append the classical flag $i$. Their squared effects sum to identity. The output is the mixture of the unnormalized vectors $\sum_j(-1)^{xj}\sqrt{p_{ij}}|i,j\rangle$, exactly the conditional purification marginal after tracing Bob. At $t=q^2$ the flag is independent. Tensoring this channel and applying data processing proves the minimum of Eve's conditional entropy occurs at independence; Bob's law does not change.

Put $z=1-2q$, $s=2\sqrt{q(1-q)}$, $d=1-2\eta$, $x=sd$, and $R=\sqrt{z^2+x^2}$. Removing the known pattern $V$ by bit flips for Bob and phase flips for Eve gives $m$ independent observations conditional on $U$. Bob sees a binary symmetric channel of crossover $p=(1-zd)/2$; Eve sees either $\rho^{\otimes m}$ or $(Z\rho Z)^{\otimes m}$, where
$$\rho=\tfrac12\begin{pmatrix}1+z&x\\x&1-z\end{pmatrix}.$$
Write $H_E,H_B$ for the two conditional entropies in **nats**. The achievable rate in bits is $(H_E-H_B)/(m\ln 2)$. In particular
$$H_B=\sum_{k=0}^m {m\choose k}p^k(1-p)^{m-k}\ln\left(1+\left(\frac p{1-p}\right)^{m-2k}\right).$$
This is the expected negative log posterior given $U=0$, equal by symmetry to the unconditional expectation.

## A trace gap with nonnegative pieces

In a real eigenbasis of $\rho$ let $\lambda_\pm=(1\pm R)/2$, $D=\operatorname{diag}(\lambda_+,\lambda_-)^{\otimes m}$ and
$$O=\begin{pmatrix}c&b\\b&-c\end{pmatrix},\qquad c=z/R,\quad b=x/R,\qquad B=\sqrt D\,O^{\otimes m}\sqrt D.$$
The eigenvector signs are chosen so $O$ represents $Z$. The average state has the nonzero spectrum of the Gram matrix formed from the two weighted eigenbases, namely $\frac12\left(\begin{smallmatrix}D&B\\B&D\end{smallmatrix}\right)$. Taking the sum and difference of its two components gives, for $f(a)=a\ln a$, $f(0)=0$,
$$H_E=G(D,B):=\tfrac12\operatorname{Tr}[f(D+B)+f(D-B)]-\operatorname{Tr}f(D).$$
Indeed the scaling by $1/2$ cancels the input entropy $\ln2$. Both signs are positive semidefinite. The gap is homogeneous under simultaneous positive scaling and additive over direct sums. Pinching into subspaces reducing $D$ can only decrease the gap: in an eigenbasis of each compressed matrix, scalar Jensen applied to the original spectral measure bounds the sum of $f$ of the diagonal entries by the original trace. Pinching all the way to single coordinates and using midpoint convexity shows each compressed gap is nonnegative. Thus any collection of such pieces may be retained for a lower bound.

## Arbitrarily long finite blocks

Pinch by Hamming weight $k$ in the eigenbasis. There $D$ is scalar $a_k=\lambda_+^{m-k}\lambda_-^k$ and $B$ compresses to $a_k O_k$ with $O_k$ the corresponding compression of $O^{\otimes m}$. For every eigenvalue $v\in[-1,1]$ of $O_k$,
$$\tfrac12[(1+v)\ln(1+v)+(1-v)\ln(1-v)]\ge v^2/2,$$
by the second derivative $1/(1-v^2)$ and continuity. Hence $H_E\ge\frac12\sum_k a_k\operatorname{Tr}O_k^2$. Expanding the trace as squared entries between strings of equal weight replaces $a_k$ by the geometric mean of the two equal string probabilities. The sum is exactly the constant Laurent coefficient of
$$[c^2+b^2\sqrt{\lambda_+\lambda_-}(w+w^{-1})]^m.$$
Each equal bit pair contributes to the constant term of the single-site polynomial and each unequal pair changes the weight difference by one. At $w=1$ the polynomial base is
$$A=1-\frac{s^2d^2}{1+s\sqrt{1-d^2}}.$$
For even $m$, divide the half-power polynomial by $A^{m/2}$. Its symmetric coefficients are a probability vector supported on $m+1$ positions. Its square has constant coefficient at least $1/(m+1)$ by Cauchy–Schwarz. Meanwhile $\ln(1+y)\le\sqrt y$ for $y\ge0$ (differentiate in $\sqrt y$), so Bob's sum is at most $C^m$, $C=2\sqrt{p(1-p)}=\sqrt{1-z^2d^2}$. Consequently
$$r\ge\frac{A^m/[2(m+1)]-C^m}{m\ln2}.$$
When $A>C$, some finite even $m$ makes this positive. As $d\downarrow0$, $(A-C)/d^2\to (1-s^2)/2-s^2/(1+s)$. This is strictly decreasing from positive to negative on $0<s<1$, and vanishes at the cubic stated above. For each $0<q<q_*$ choose a small **positive** rational $d$ first, then a sufficiently large finite $m$, then take the asymptotic number of blocks. This order requires no positive limiting rate as $m$ grows.

For an explicit example take $q=0.13115101070766$, $d=10^{-9}$ and $m=10^{37}$. Rounding the square root in the denominator of $A$ down to a multiple of $10^{-60}$ and comparing squares gives $A/C>1+10^{-34}$. Bernoulli's inequality in groups of $10^{34}$ gives $(A/C)^m>2^{1000}>2(m+1)$. `check_large_blocks` checks these rational inequalities. For the root bracket it tests the sign of $u(1-u)^2-(3u-1)^2$ at $u=4q(1-q)$, valid since $3u>1$ at both endpoints. The bracket width is $10^{-20}$. This argument uses no large matrix computation.

## Independent finite-block certificate

For the submitted length the preceding scalar bound is too coarse. Instead decompose tensor powers of a two-dimensional operator $L$ into copies of $(\det L)^a\operatorname{Sym}^{N}L$, $N=m-2a$, with multiplicity ${m\choose a}-{m\choose a-1}$. This follows by iterating the splitting of $\operatorname{Sym}^N\otimes\mathbb C^2$ into the fully symmetric part and the determinant times $\operatorname{Sym}^{N-1}$ (antisymmetrize one pair); weight counting gives the multiplicity by subtraction. The splitting is common to all operators, orthonormal for the unitary action. Apply it to both $D$ and $B$. The determinant sign $(-1)^a$ for the reflection merely interchanges the two signs in $G$.

Write $h=\lambda_-/\lambda_+$. Factor out $(\det\rho)^a\lambda_+^N$. In the normalized symmetric weight basis the remaining diagonal is $h^i$ and the coupling is $h^{(i+j)/2}(\operatorname{Sym}^N O)_{ij}$. Retain $140\le a\le330$ and $0\le i,j<24$ by the pinching inequality. For $b^2/c^2=P/Q$ in lowest terms, an entry of the coupling is
$$c^N\left(\sqrt{hP/Q}\right)^{i+j}\sqrt{\binom Ni/\binom Nj}\,K_j/P^j,\qquad K_j=[w^j](1+Pw)^{N-i}(1-Qw)^i.$$
Indeed fix an output string of weight $i$ and sum over input strings of weight $j$, counting their common ones. Logarithmic differentiation of the polynomial gives $K_{-1}=0,K_0=1$ and
$$(j+1)K_{j+1}=((N-i-j)P-(i-j)Q)K_j-PQ(N-j+1)K_{j-1}.$$

`verify.py` uses 85-digit directed decimal arithmetic for positive factors, repeated squaring for integer powers, and adjacent decimals around correctly rounded square roots and logarithms. It sums Bob's expression upwards. For the baseline $\sum h^i\ln(h^i)$ it multiplies a lower bound on the nonnegative factor by an upper bound on the nonpositive log, with the unit term bounded separately by the same formula. All block weights are rounded down.

On the integer grid of unit $10^{-44}$ the diagonal and coupling errors are each checked to be at most one grid unit per entry. For each sign the initial Frobenius error is therefore at most $2\cdot24$ units. Each plane rotation uses integer numerators $2^{112}-n^2,2^{57}n$ over $2^{112}+n^2$, exactly orthogonal for **any** integer $n$. Floating-point angles only choose $n$. Flooring each updated entry, or the shared diagonal shift, adds at most 24 units in Frobenius norm per rotation. Orthogonal conjugation preserves that norm. After $J$ rotations each diagonal is within $e=24(2+J)10^{-44}$ of the true rotated diagonal.

For computed diagonal $v$ take $y=\max(v,10^{-44})$. The true value $t\ge0$ satisfies $|t-y|\le e+10^{-44}$. With a downward slope approximation $l\le1+\ln y$, $|l|<110$, convexity gives $f(t)\ge lt-y\ge ly-y-110(e+10^{-44})$. Summation and diagonal Jensen give the required lower trace, regardless of convergence of the rotations. Subtract the upper baseline, discard negative lower bounds, weight and sum. After subtracting Bob's upper bound the positive difference divided by $m$ and an upper bound on $\ln2$ exceeds $2.98\cdot10^{-18}$. Continuity at fixed finite length also gives strict positivity in a neighborhood of the submitted error.

## Remaining gap

For the independent attack, measuring Eve's single-site pure signals in the $X$ basis gives crossover $(1-s)/2$. When $s\ge z$, additional independent flips simulate Bob's channel, so Eve can reproduce Bob's marginal with every Alice-side preprocessing and public transcript. This precludes one-way key and gives $q_{\sup}\le(1-1/\sqrt2)/2$. The interval between this upper bound and $q_*$ remains open here.
