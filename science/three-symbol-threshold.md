# The three-symbol latency threshold

Take $M=q^3$ equally likely classical messages in the [flagged erasure model](model.md), where $q$ is a prime power. Write $K$ for the number of survivors and $U_3=\mathbb{E}[\min(1,q^{K-3})]$ for the instantaneous-feedback benchmark. For every erasure probability $0\lt p\lt 1$, delayed feedback attains $U_3$ exactly in the following regimes.

| Regime | Attaining code |
| --- | --- |
| $\min(n,d)\le q+1$ | An extended Reed–Solomon code with a causal change of directions after the first acknowledgment |
| $q$ even and $n=q+2\le d$ | A fixed $q+2$-column code from a hyperoval |

Each construction uses orthogonal symbols and at most one bit of feedback per slot. Outside these regimes there is a strictly positive deficit, even for arbitrary quantum encoders and arbitrary classical receiver feedback with delay $d$. The lower bound on the deficit below is existential.

For qubits at delay four, a four-slot block attains its benchmark using three bits and their parity. A five-slot block with the same delay falls strictly short of its own benchmark, even though the first acknowledgment can now affect a send. The comparison concerns saturation of the benchmark at each blocklength.

## Causal construction

Represent the message by $m\in\mathbb F_q^3$. A carrier encodes the field value of a linear form on $m$ in an orthogonal basis. Use the $q+1$ forms with coefficient vectors $(1,t,t^2)$ for $t\in\mathbb F_q$, together with $(0,0,1)$. Any three are independent by the Vandermonde determinant, including triples involving $(0,0,1)$. If $q$ is even, $(0,1,0)$ extends the set to $q+2$ forms. A minor containing this extra vector and two parameterized vectors is nonzero because squaring is injective in characteristic two. A minor containing both extra vectors and one parameterized vector is also nonzero. These forms give the two blind-block constructions.

For $d\le q+1$, Alice chooses the form before each send using only the acknowledgments that have arrived.

1. Before any confirmed success, choose an original form absent from the pending sends. At most $d-1$ sends are pending.
2. Once a success with form $a$ is confirmed, work in the two-dimensional quotient of the space of linear forms by the span of $a$. The remaining original forms project to distinct nonzero directions. Choose a quotient direction absent from all pending sends and use one fixed representative. The quotient has $q+1$ directions, so there is room to keep choosing while only one success is confirmed.
3. With two confirmed successes, choose a form outside their span. After three confirmed successes, any form suffices.

The first two actual survivors are independent. Before a confirmation they use distinct original forms, and after the first confirmation the next form has a nonzero quotient direction. When the third actual survivor is sent, the two earlier survivors may both be pending, one may be confirmed, or both may be confirmed. The original triple property, the distinct quotient directions, and the span rule cover these cases respectively. Bob reconstructs the schedule from the flags. His first $\min(K,3)$ observations leave $q^{3-\min(K,3)}$ equally likely messages, so he attains the benchmark on every pattern.

## Constraints from the blind prefix

Wilde's dimension bound holds [pattern by pattern](https://arxiv.org/html/2610.00440v1#S4.SS1). Since every pattern has positive probability, exact overall saturation requires perfect decoding on every three-survivor pattern. The first $L=\min(n,d)$ sends occur before any feedback can reach Alice. If only three blind carriers survive, the [trace-preserving reduction](threshold.md#removing-the-later-feedback-from-the-two-survivor-patterns) pulls the decoder back to a POVM on the three carriers. Its argument applies to any fixed set of blind survivors. There are $q^3$ messages in a $q^3$-dimensional space, so their three-carrier marginals form an orthonormal basis of pure states.

A pure marginal factors from its complement, and the intersection of two pure marginals is pure. If $L\ge4$, intersecting the triples containing a given site gives a pure state there. Write $v_i(m)$ for the resulting unit vector for message $m$ at site $i$. For fixed $m$ and variable message $m'$, set $a_i(m')=|\langle v_i(m),v_i(m')\rangle|^2$. Tracing the triple identity resolution gives

$$
\sum_{m'} a_i(m')=q^2,
\qquad
\sum_{m'} a_i(m')a_j(m')=q \quad (i\ne j).
$$

For any $m'\ne m$, at most two $a_i(m')$ are nonzero, since the products on any triple are orthogonal. For each $i$, the sum of $a_i(m')a_j(m')$ over $j\ne i$ is therefore at most $a_i(m')$. Summing over $m'\ne m$ gives

$$
(L-1)(q-1)\le q^2-1,
$$

hence $L\le q+2$. If $L=q+2$, equality holds in the bound for every $i,m,m'$. Whenever $m'\ne m$ and $a_i(m')\gt0$, there is exactly one partner $a_j(m')=1$. Applying equality with $j$ fixed then gives $a_i(m')=1$. The local rays form an orthogonal alphabet of exactly $q$ symbols at each site by the single-site identity resolution. Each triple of columns contains every ordered symbol triple exactly once. This is an index-one orthogonal array of strength three.

### Why the blind frontier has even order

Fix one word $m$, choose a coordinate, and restrict to words with a different symbol in that coordinate. The $q^2$ words in this slice form an affine plane, with the remaining $q+1$ columns giving its parallel classes. In each class take the line having the same symbol as $m$. No three of these lines meet because any three matching symbols would identify $m$. In the projective completion, add the line at infinity. The $q+2$ chosen lines still have no triple intersection, as the original lines have different directions.

Each chosen line has $q+1$ points, one for each intersection with another chosen line. Consequently an unchosen projective line meets either zero or two chosen lines at each point. Counting its intersections with the $q+2$ chosen lines gives an even total. Thus $q$ must be even. This argument uses only the orthogonal array, without assuming a linear code.

## The first usable acknowledgment excludes the long-block frontier

Suppose $d=q+2$ and $n\gt d$. If the benchmark is saturated, the $d$ blind columns have the orthogonal-array structure above. Fix a symbol on slot 1 and restrict to the $q^2$ messages in that slice. Each message supplies the same slot-1 state. The sender's retained system factors from the blind carriers because they are pure for each message.

Consider all patterns with exactly slots $1,j,d+1$ surviving, where $2\le j\le d$. Only the feedback produced at slot 1 can affect slot $d+1$. For each feedback outcome, Bob's residual state from slot 1 and the feedback probability are common to the entire slice. Alice's conditional send in slot $d+1$ depends on the message and that outcome. It does not depend on $j$. Any feedback after slot 1 that changes a later send acts through forward carriers that are erased in these patterns. Those sends can be traced out branch by branch, as above.

For every positive-probability outcome, perfect decoding on pattern $\lbrace 1,j,d+1\rbrace$ therefore requires perfect discrimination of $q^2$ product states on slots $j$ and $d+1$. The common Bob side state can be absorbed into the POVM. In particular the states sent in slot $`d+1`$ are pure and complete a product basis with each of the earlier columns. For a continuous record this reasoning holds almost everywhere for each pattern and message, and the intersection of these finitely many full-measure sets is full measure. The old sliced columns already give perfect pair decoding. This would yield $q+2$ pure-state columns with perfect pair decoding for $q^2$ messages, contrary to the [two-symbol overlap bound](threshold.md#product-basis-rigidity).

## Strict separation from the supremum

If saturation fails by the blind-prefix argument, optimize the sum of the optimal discrimination scores for the blind triples over the compact set of blind-prefix ensembles. The decoder POVMs have finite dimension and finitely many guesses, so this optimization attains its maximum. The exact obstruction forces that maximum below the number of patterns.

For $d=q+2\lt n$, include the patterns $\lbrace 1,j,d+1\rbrace$ in the same score. It suffices to optimize over a compact relaxation that gives the receiver a separate terminal POVM for each such pattern. Purify each sender's blind-prefix state into a retained register of dimension at most $q^d$. Holding such a purification only enlarges the sender's allowed operations. Refine the slot-1 feedback instrument to record an individual Kraus branch and supply the refinement to Alice. A single Kraus operator on the $q$-dimensional received carrier has output support of dimension at most $q$. Its partial isometry can be absorbed into the terminal POVM, so only its positive effect $E_y$ matters. Every other receiver operation before the final surviving send can be deferred: it can neither affect the sender before slot $d+1$ nor send quantum information back to Alice. After the final survivor, the reduction discards all subsequent erased outputs. Thus the relaxation has a common slot-1 instrument, one conditional sender channel from the retained register to a $q$-dimensional carrier per branch, and terminal POVMs on at most three $q$-dimensional carriers. It contains the pattern scores of the original strategies.

To bound the required branch count, write $E_y=t_y F_y$ with $t_y=\mathrm{tr}(E_y)$ and $F_y$ of trace one. Zero-weight branches are irrelevant. The constraint is $\sum_y t_y F_y=I$ and $\sum_y t_y=q$. For a fixed blind-prefix ensemble, let $g_y$ be the total success contribution over the additional patterns with effect $F_y$ in place of $E_y$, keeping the same sender channel and terminal POVMs. The score with $E_y$ is $t_y g_y$. The pairs $(F_y,g_y)$ range over a compact set by continuity of the square root, channels and POVMs. Their weighted average with weights $t_y/q$ lies in its compact convex hull. Carathéodory's theorem represents that average with at most $q^2+2$ branches, preserving the normalization and the aggregate score. The same argument applies to an outcome integral. With this fixed bound, all variables belong to closed subsets of compact finite-dimensional sets, and the selected-pattern objective achieves its maximum.

If the maximum reached the number of selected patterns, each selected pattern would decode perfectly. The blind triples and slot-1 slices of the relaxed protocol would then obey the same exact arguments above, a contradiction. Each selected pattern has weight $p^{n-3}(1-p)^3$, so the strictly positive finite-dimensional score deficit gives a strictly positive unconditional loss. This establishes separation from the supremum without supplying a numerical constant.
