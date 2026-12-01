# The first five-slot separation

Take four equally likely messages $`(x,y)`$, $`q=2`$, $`n=5`$, and $`d=4`$. The sole feedback usable in the block is the message from slot 1, which arrives before slot 5. Let $`A=x`$, $`B=y`$, and $`C=x\oplus y`$. Write $`U=U_{2,5}(p)`$ and $`w=p^3(1-p)^2`$, the probability of a particular two-survivor pattern.

## Exact delayed classical benchmark

On the event that slot 5 is erased, the first four sends are a four-use code without feedback. By Wilde's exact classical result (Theorem 7.2), its deficit from the four-slot dimension bound is at least $`p^2(1-p)^2/2`$. This converse allows arbitrary backward classical feedback in the delayed problem because no such feedback can change the first four sends. On the remaining patterns the dimension bound still applies. Hence the classical success is at most $`U-w/2`$.

The code $`(B,A,A,C)`$ in slots 1–4 attains that bound. In slot 5 send $`A`$ if slot 1 survived and $`B`$ if it erased. Every two-survivor pattern except $`\{2,3\}`$ gives two independent bits. The pair $`\{2,3\}`$ gives only $`A`$, so its conditional success is $`1/2`$. Any three surviving carriers determine both bits, and any single survivor gives a balanced bit. The classical optimum is therefore $`U-w/2`$ for all $`0\lt p\lt 1`$.

## One-qubit advantage

In slots 1–3 send $`A`$, $`B`$, $`C`$. In slot 4 encode the two bits as a pure qubit with Bloch vector

```math
\mathbf r_{xy}=\frac{1}{\sqrt{2}}\big(0,\,(-1)^y,\,(-1)^{x+y}\big).
```

In slot 5 send $`B`$ if slot 1 survived and $`A`$ if it erased. The four signals form a square on a great circle, equivalent to the four BB84 states up to a rotation. They sum to twice the identity as density operators, so the single-carrier POVM with effects $`\rho_{xy}/2`$ attains conditional success $`1/2`$ if only slot 4 survives.

If two carriers survive and one of them is slot 4, the other reveals one of $`A,B,C`$. Conditioned on a value of $`A`$, the remaining two qubits are antipodal and hence exactly distinguishable. Conditioned on $`B`$ or $`C`$, their squared overlap is $`1/2`$, yielding Helstrom success $`(1+1/\sqrt{2})/2`$. The only deficient pairs are $`\{2,4\}`$ and $`\{3,4\}`$. Every pattern with at least three survivors has two independent classical bits. The resulting terminal success is

```math
P_{\mathrm{square}}=U-\big(1-1/\sqrt{2}\big)w.
```

This exceeds the exact classical optimum by $`(1/\sqrt{2}-1/2)w\gt 0`$. When $`p=1/2`$, the instantaneous benchmark is $`115/128`$, exact delayed classical success is $`113/128`$, and the square code achieves $`(111+2\sqrt{2})/128`$, approximately 0.889285.

The tetrahedral state set used in Wilde's four-slot code is another option for the fourth slot. With the same fifth-slot schedule it loses $`(2-2\sqrt{2/3})w`$, because all four pairs involving slot 4 incur the same Helstrom deficit. The square allocates more distinguishability to the bit that constrains two survivor pairs.

## Optimality within this schedule

Fix the four classical carrier rules above and vary the four message states in slot 4 over all qubit density operators, with Bloch vectors $`\mathbf r_m`$. The four pairs of survivors involving slot 4 impose the matchings $`A,A,B,C`$ on the messages. Each matching partitions them into two candidate pairs. For $`j\in\{A,B,C\}`$ let $`t_j`$ be the mean squared distance of the two Bloch-vector pairs in that matching. Then $`t_j\le4`$, and

```math
2(t_A+t_B+t_C)
=\sum_{m\lt m'}\|\mathbf r_m-\mathbf r_{m'}\|^2
=4\sum_m\|\mathbf r_m\|^2-\big\|\sum_m\mathbf r_m\big\|^2
\le16.
```

Binary Helstrom success for Bloch vectors $`\mathbf r,\mathbf s`$ is $`1/2+\|\mathbf r-\mathbf s\|/4`$. Cauchy–Schwarz bounds the sum of the four relevant mean distances by $`2\sqrt{t_A}+\sqrt{t_B}+\sqrt{t_C}`$. For fixed $`t_A`$, the last two terms are maximized together at $`t_B=t_C=(8-t_A)/2`$. The expression $`2\sqrt{t_A}+\sqrt{2(8-t_A)}`$ is increasing on $`[0,4]`$, giving optimum at $`(4,2,2)`$. The square attains both bounds and the other patternwise bounds. Thus it is optimal for these fixed send rules. Optimizing all quantum encoders, including encoders that entangle carriers or use richer feedback, remains open. The general [robust converse](robust-bound.md) gives an upper bound below $`U`$ for that larger class.
