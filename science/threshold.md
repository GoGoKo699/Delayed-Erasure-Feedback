# Exact latency threshold

For $`M=q^2`$, prime-power $`q`$, and the [flagged erasure model](model.md), the instantaneous benchmark is attainable **if and only if** $`\min(n,d)\le q+1`$. A deterministic encoder using one-bit delayed acknowledgements attains it. The necessity holds for every integer $`q\ge2`$, arbitrary feedback allowed by the delay, and arbitrary quantum encoders without shared entanglement.

## Achievability

Write the message as $`(x,y)\in\mathbb F_q^2`$. Choose one representative for each of the $`q+1`$ one-dimensional subspaces of $`\mathbb F_q^2`$. A choice $`(a,b)`$ sends $`ax+by`$ as one orthogonal symbol. Alice processes arrived acknowledgements before each send.

- If no success is confirmed, select a direction absent from all outstanding sends. There are at most $`\min(n-1,d-1)`$ outstanding directions.
- If exactly one successful direction is confirmed, select a different one.
- If two distinct successes are confirmed, any direction suffices.

Use a fixed ordering to make the choice deterministic. When the second surviving transmission is sent, the first survivor's direction is either outstanding or the unique confirmed direction. The new direction is different in both cases. Bob obtains two independent equations as soon as two carriers survive. With one survivor, its value leaves exactly $`q`$ equally likely messages. With zero survivors all $`q^2`$ remain possible. Bob obtains the correct direction sequence from the flags alone and guesses uniformly if the message is ambiguous. Every survivor count attains its own dimension bound.

## Removing the later feedback from the two-survivor patterns

Let $`L=\min(n,d)`$, the number of blind initial sends. There is no feedback to Alice in this prefix. Bob's operations during this prefix act on systems disjoint from Alice's retained systems, so they can be deferred for a fixed erasure pattern. After fixing shared randomness, denote Alice's pre-feedback state on the first $`L`$ transmitted carriers by $`\rho_m`$.

Consider a full pattern in which precisely carriers $`i`$ and $`j`$ in the prefix survive. Bob receives their marginal $`\rho^m_{ij}`$; every other output is a fixed flag. Each later operation at Alice can depend on a Bob transcript branch, but for that branch it is trace preserving, local to Alice, and all its forward outputs are erased. It therefore leaves Bob's subnormalized branch state unchanged. Substituting this fact into each branch pulls Bob's entire protocol back to a POVM on the two surviving carriers. Storing these carriers and doing the optimal discrimination POVM attains the resulting optimum. This argument permits arbitrary receiver instruments and Alice memory.

## Product-basis rigidity

Assume exact overall saturation and $`L\ge3`$. On every two-survivor pattern in the prefix, $`q^2`$ states must be perfectly distinguished in dimension $`q^2`$. Their supports must be mutually orthogonal. Each support is one dimensional, so each marginal $`\rho^m_{ij}`$ is pure. A pure marginal factors from all other systems. Fix a message and three distinct sites $`i,j,k`$. Factoring out the pure $`ij`$ state makes the $`ik`$ marginal a product. Its purity forces the factor on $`i`$ to be pure. Varying $`i`$ proves every site has a pure state $`| v_i(m)\rangle`$.

For any two sites the $`q^2`$ resulting products form an orthonormal basis. Its identity resolution, traced at one site, gives

```math
\sum_{m'} |v_i(m')\rangle\langle v_i(m')|=q I.
```

Fix $`m`$. At each site the sum over $`m'\ne m`$ of $`|\langle v_i(m),v_i(m')\rangle|^2`$ is $`q-1`$. Each $`m'\ne m`$ contributes on at most one site, because a nonzero overlap at both $`i`$ and $`j`$ would violate pair orthogonality. Each contribution is at most one. Thus $`L(q-1)\le q^2-1`$, giving $`L\le q+1`$. The [robust converse](robust-bound.md) rules out approaching equality arbitrarily closely at fixed parameters above this threshold.

## When the blind prefix has length $`q+1`$

For any integer $`q\ge 2`$, equality in the overlap count forces each nonzero local overlap between distinct messages to have modulus one. At every site the rays thus form an orthogonal alphabet, and the identity resolution shows it has exactly $`q`$ symbols. Label the rays by their symbols at each site. The $`q^2`$ words form an index-one orthogonal array of strength two: any two columns contain each ordered pair exactly once.

Conversely, this array can replace the list of finite-field directions in the protocol. The sender chooses a column label with precisely the same outstanding and confirmed rules. Every two distinct columns decode the message, and each one is balanced. The threshold case $`L=q+1`$ is therefore equivalent to existence of an affine plane of order $`q`$. The array gives the plane by treating words as points and each fixed column value as a line, with columns as parallel classes. Conversely the incidence of points with the parallel classes gives the array. An affine plane extends to a projective plane by adding a point at infinity to each parallel class, and deletion of a line reverses this construction. Known projective-plane nonexistence therefore gives strict nonsaturation at this frontier for orders six and ten. See [related work](../references/RELATED_WORK.md) for the quantum Latin square analogue and the nonexistence sources.
