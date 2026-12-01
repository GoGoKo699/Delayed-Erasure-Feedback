# An explicit deficit above the threshold

For any integer $`q\ge2`$, $`M=q^2`$, and $`\min(n,d)\ge q+2`$, every permitted protocol has success at most

```math
U_{q,n}(p)-2^{-20}q^{-6}p^{n-2}(1-p)^2.
```

The constant is conservative. It quantifies the strict gap without appealing to compactness.

## From pair errors to approximate product overlap

Use $`\ell=q+2`$ sites of the blind prefix. Suppose every pair's best discrimination error is at most $`e=2^{-20}q^{-6}`$, where pair discrimination is legitimate by the [fixed-pattern reduction](threshold.md#removing-the-later-feedback-from-the-two-survivor-patterns). Write $`\bar\rho_{ij}`$ for the average state and work in natural logarithms. Put $`f=h(e)+e\ln(q^2-1)`$, where $`h`$ is binary entropy, and $`u=\sqrt{2f}`$.

Fano's inequality and the Holevo bound imply for each pair

```math
D(\bar\rho_{ij}\|I/q^2)+\mathbb E_m S(\rho^m_{ij})\le f .
```

By quantum Pinsker, $`\|\bar\rho_{ij}-I/q^2\|_1\le u`$, and reductions give $`\|\bar\rho_i-I/q\|_1\le u`$. Weak monotonicity, $`S(ij)+S(ik)\ge S(j)+S(k)`$, bounds each average single-site entropy by $`2f`$. Consequently $`\mathbb E_m I(i:j)_{\rho^m}\le4f`$. Pinsker and Jensen then bound $`\mathbb E_m\|\rho^m_{ij}-\rho^m_i\otimes\rho^m_j\|_1`$ by $`2u`$.

## A dimension bound for centered features

Let $`X_i`$ have rows equal to the coordinates of $`(\rho_i^m-\bar\rho_i)/q`$ in an orthonormal real basis of traceless Hermitian matrices. Put $`A_i=X_iX_i^\top`$. Its support lies in the subspace orthogonal to the all-ones vector. Using $`S(\rho)\ge1-\mathrm{tr}(\rho^2)`$ and $`\mathrm{tr}(\bar\rho_i^2)\le1/q+u^2`$ yields

```math
\mathrm{tr}A_i\ge1-1/q-2u^2.
```

For a traceless operator $`H`$ with Hilbert–Schmidt norm one, the variance of $`\mathrm{tr}(\rho_i^m H)`$ is at most $`\mathbb E_m\mathrm{tr}(\rho_i^m H^2)\le1/q+u`$. This gives $`\|A_i\|_\infty\le1/q+u`$. For $`i\ne j`$, the Frobenius norm of $`X_i^\top X_j`$ equals the Hilbert–Schmidt norm of the centered product average. Project both factors onto their traceless subspaces. Replacing the uncentered product average by $`\bar\rho_{ij}`$ costs at most $`2u`$ in norm, replacing $`\bar\rho_{ij}`$ by $`I/q^2`$ costs at most $`u`$, and the projected product of the marginal means contributes at most $`u^2`$. Thus $`\|X_i^\top X_j\|_{\mathrm F}\le3u+u^2`$.

For $`x=\mathrm{tr}\sum_i A_i`$, Cauchy–Schwarz on the centered subspace and the individual norm and cross bounds give

```math
\frac{x^2}{q^2-1}\le (1/q+u)x+\ell(\ell-1)(3u+u^2)^2.
```

Since $`f\le e[1+\ln(1/e)+\ln(q^2-1)]\le2^{-13}q^{-4}`$, we have $`u\le1/(64q^2)`$. The trace bound gives $`x\ge \ell/4`$ and $`x/(q^2-1)-1/q-u\ge1/(4q^2)`$. The left side after subtracting $`(1/q+u)x`$ is thus at least $`\ell/(16q^2)`$, whereas the remaining right side is at most $`\ell(q+1)/(256q^4)`$, a contradiction for $`q\ge2`$.

At least one pair has error above $`e`$. The event that precisely that pair survives has probability $`p^{n-2}(1-p)^2`$. All other patterns respect the dimension cap, yielding the claimed global deficit. Fixing a shared random seed before this reasoning does not change the bound, so it also applies to mixtures.

## Stronger bound from projection angles

For the same parameters, the deficit is at least $`c_qp^{n-2}(1-p)^2`$, with

```math
c_q=\min\left(\frac{1}{2q^2},\frac{1}{80(q+1)}\right).
```

For qubits the proof gives $`c_2=1/150`$. Write $`M=q^2`$, let $`e_{ij}`$ denote the optimal average error for the pair $`i,j`$ in the first $`\ell=q+2`$ sites, and set $`E=\sum_{i\lt j}e_{ij}`$. Each pair's two-survivor event has probability $`p^{n-2}(1-p)^2`$, and the events are disjoint. The dimensional bound for the other events gives $`U_{q,n}(p)-P_{\rm succ}\ge Ep^{n-2}(1-p)^2`$. It remains to lower-bound $`E`$.

### Pair errors bound single-site impurity

For each pair choose an optimal $`M`$-outcome POVM $`\{D_m\}`$ and put $`\delta^m_{ij}=1-\lambda_{\max}(\rho^m_{ij})`$. The operators act in dimension $`M`$, so $`\sum_m\mathrm{tr}D_m=M`$. Also $`\lambda_{\max}(D_m)\ge\mathrm{tr}(D_m\rho^m_{ij})`$, hence

```math
\sum_m\bigl(\mathrm{tr}D_m-\lambda_{\max}(D_m)\bigr)\le Me_{ij}.
```

Each second eigenvalue of $`D_m`$ is therefore at most $`Me_{ij}`$. In its eigenbasis, the probability of the top eigenvector in $`\rho^m_{ij}`$ is at most $`1-\delta^m_{ij}`$. Since $`D_m\le I`$, the correct outcome probability is at most $`1-\delta^m_{ij}(1-Me_{ij})`$. Writing $`\bar\delta_{ij}=M^{-1}\sum_m\delta^m_{ij}`$, for $`ME\lt1`$ this yields

```math
\bar\delta_{ij}\le\frac{e_{ij}}{1-Me_{ij}}\le\frac{e_{ij}}{1-ME}.
```

Fix a message and three distinct sites $`i,j,k`$. Let $`\phi_{ij},\phi_{ik}`$ be top eigenvectors of the two corresponding marginals. On the three sites, consider $`P=|\phi_{ij}\rangle\langle\phi_{ij}|\otimes I_k`$ and $`Q=|\phi_{ik}\rangle\langle\phi_{ik}|\otimes I_j`$. Their sum has expectation $`2-t`$, with $`t=\delta^m_{ij}+\delta^m_{ik}`$. The norm bound $`\|P+Q\|\le1+\|PQ\|`$ gives $`\|PQ\|\ge1-t`$. Let $`a,b`$ be the largest squared Schmidt coefficients of $`\phi_{ij},\phi_{ik}`$ across site $`i`$. The overlap between the isometries $`|z\rangle_k\mapsto|\phi_{ij}\rangle|z\rangle_k`$ and $`|w\rangle_j\mapsto|\phi_{ik}\rangle|w\rangle_j`$ is a contraction of the two coefficient matrices over site $`i`$. Its norm is at most the product of their norms, $`\sqrt{ab}`$. Thus $`a+b\ge 2(1-t)`$ when $`t\le1`$.

Set $`\eta_i^m=1-\lambda_{\max}(\rho_i^m)`$. Tracing the top pair eigenvector over its other site gives $`\eta_i^m\le\delta_{ij}^m+1-a`$ and $`\eta_i^m\le\delta_{ik}^m+1-b`$. Averaging these two bounds yields $`\eta_i^m\le3t/2`$, which also holds for $`t\gt1`$ since $`\eta_i^m\le1`$. Averaging over $`j,k`$ and $`m`$, and summing over $`i`$, gives

```math
(\ell-1)\sum_i\bar\eta_i\le6\sum_{i\lt j}\bar\delta_{ij}\le\frac{6E}{1-ME},
```

where $`\bar\eta_i=M^{-1}\sum_m\eta_i^m`$.

### Product approximation and a lower bound on its errors

For each message and site choose a top eigenvector $`v_i^m`$ of $`\rho_i^m`$. The joint probability of the two local top-eigenvector projectors on $`\rho_{ij}^m`$ is at least $`1-\eta_i^m-\eta_j^m`$ by the union bound. Thus the purified distance from $`\rho_{ij}^m`$ to $`|v_i^mv_j^m\rangle`$ is at most $`\sqrt{\eta_i^m+\eta_j^m}`$. Apply the original pair POVM as a binary test for the correct outcome, with error $`e_{ij}^m`$ on $`\rho_{ij}^m`$ and error $`\widetilde e_{ij}^m`$ on $`|v_i^mv_j^m\rangle`$. Contractivity and the triangle inequality for purified distance, whose distance from a binary distribution to the always-correct distribution is the square root of its error, give

```math
\sqrt{\widetilde e_{ij}^m}\le\sqrt{e_{ij}^m}+\sqrt{\eta_i^m+\eta_j^m}.
```

Let $`E'`$ sum the optimal average pair errors on the product vectors. Minkowski's inequality over pairs and messages bounds

```math
\sqrt{E'}\le\sqrt{E}+\sqrt{(\ell-1)\sum_i\bar\eta_i}\le\sqrt{E}\left(1+\sqrt{\frac{6}{1-ME}}\right).
```

For distinct messages $`m,m'`$, set $`a_i=|\langle v_i^m|v_i^{m'}\rangle|^2`$. The Welch bound at each site gives $`\sum_{m\lt m'}a_i\ge M(q-1)/2`$, since the sum of all squared overlaps is the squared Hilbert–Schmidt norm of the sum of the $`M`$ rank-one projectors in dimension $`q`$. For each message pair the first two terms of the inclusion-exclusion bound for independent events with probabilities $`a_i`$ give $`\sum_{i\lt j}a_i a_j\ge\sum_i a_i-1`$. Summing over messages and using $`\ell=q+2`$ gives

```math
\sum_{i\lt j}\sum_{m\lt m'}a_i a_j\ge\frac{M(q-1)}{2}.
```

On carriers $`i,j`$, binary Helstrom discrimination of the two pure product words gives a lower bound of $`1-\sqrt{1-a_i a_j}\ge a_i a_j/2`$ on the sum of their two conditional errors in any $`M`$-outcome decoder. A binary decoder can assign every other outcome arbitrarily between the two messages, so its error sum is at most that of the original decoder on those messages. Summing counts each message error $`M-1`$ times. It follows that $`M(M-1)E'\ge M(q-1)/4`$, or $`E'\ge1/[4(q+1)]`$.

For $`E\ge1/(2M)`$ the stated bound already holds. Otherwise $`E'\le E(1+\sqrt{12})^2\le20E`$, which gives $`E\ge1/[80(q+1)]`$. For $`q=2`$, the hypothesis $`E\le1/150`$ instead gives $`1-4E\ge73/75`$ and $`E'\le(1+\sqrt{450/73})^2/150\lt1/12`$, contradicting the product bound. The argument applies to each fixed shared random seed and hence to mixtures.
