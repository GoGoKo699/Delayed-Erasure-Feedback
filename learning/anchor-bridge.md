# From feedback-assisted communication to delayed acknowledgments

The educational anchor is Sumeet Khatri, Ludovico Lami, and Mark M. Wilde, *Principles of Quantum Communication Theory: A Modern Approach*, arXiv:2011.04672v3. The [versioned PDF](https://arxiv.org/pdf/2011.04672v3) is dated 6 November 2026 on its title page. The [arXiv version record](https://arxiv.org/abs/2011.04672v3) dates the revision to 4 November 2026.

| Read in the anchor | Use in this project |
| --- | --- |
| §4.5.2, erasure channel | A delivered carrier retains its input state. An erased carrier gives Bob an orthogonal flag with probability $p$. The flag identifies a missing slot regardless of the input message. |
| §5.3.1, binary state discrimination | A surviving classical bit may narrow four messages to two. On those branches Bob uses the equal-prior Helstrom measurement on the retained qubit. |
| §5.3.2, multiple state discrimination | The decoder is a positive operator-valued measure (POVM), with one effect for each possible guess. Perfect discrimination requires orthogonal supports. |
| §§6.1–6.2, trace distance and fidelity | Trace distance quantifies the best distinguishability of two states. For qubits it is half the distance between their Bloch vectors, which determines the best success probability after a surviving classical bit selects two candidates. |
| Chapter 7, quantum entropies and information | Entropy and mutual information control what a near-perfect pair measurement would imply about the average states. Follow the explicit inequalities in the project's [robust bound](../science/robust-bound.md). |
| §18.1, finite-use classical feedback protocols | The forward systems remain quantum and the return signals are classical. The project adds a precise restriction on when a return message can change the encoder. |

## How the model changes

The project uses $q$ for the dimension of a forward carrier, $n$ for the fixed number of uses, $p$ for the erasure probability, and $d$ for the return delay. An acknowledgment originating in slot $i$ can first affect transmission $i+d$. For $d=1$ the acknowledgment arrives between consecutive transmissions. The receiver knows each flag as it arrives and may retain surviving states for a terminal measurement. The comparison permits arbitrary causal classical feedback and local quantum memories and assumes no initial shared entanglement.

Let $S$ be the set of surviving slots and $K=|S|$. Among $q^k$ equally likely messages, the per-pattern success ceiling is $\min(1,q^{K-k})$. The formal proof uses Wilde's finite-blocklength dimension bound, a [research dependency](https://arxiv.org/html/2610.00440v1#S4). Average the ceiling over the erasure patterns to obtain the immediate-feedback benchmark. The delayed problem asks whether one causal encoder can reach that ceiling on every pattern.

## Four qubit slots with a three-slot delay

Take $q=2$, $n=4$, $d=3$ and two message bits $x,y$. Send $x,y,x\oplus y$ in the first three slots. Before slot 4, Alice learns only the outcome of slot 1. If slot 1 arrived, send $y$. If it erased, send $x$, which differs from both directions still awaiting acknowledgment.

For survivor set $\lbrace 2,4\rbrace$, Bob receives $y,x$ and recovers both bits. For survivor set $\lbrace 1,4\rbrace$, the fourth send changes to $y$, again giving both bits. When only slot 4 survives, Bob receives $x$ and guesses the remaining uniform bit with probability $1/2$. Each of these results reaches the corresponding dimension ceiling.

## Steps supplied by the project

1. [Timing and fixed-pattern model](../science/model.md). This specifies the blind prefix and why receiver operations can be viewed as a measurement on the surviving systems when all later slots erase.
2. [Threshold and equality proof](../science/threshold.md). Pending acknowledgments determine which finite-field directions can be reused. The converse turns simultaneous perfect pair decoding into a bound on overlaps across the blind prefix.
3. [Five-slot qubit example](../science/qubit-example.md). Four slots occur before any acknowledgment can affect a send. The fifth uses the first acknowledgment. A square of pure qubit states in slot 4 gives perfect discrimination when the surviving classical bit is $x$ and Helstrom success $(1+1/\sqrt{2})/2$ when it is $y$ or $x\oplus y$. The square optimizes the fourth carrier within this schedule.
4. [Quantitative bound](../science/robust-bound.md). Entropy and frame bounds turn the exact obstruction into a positive loss estimate above the threshold.
5. [Three-symbol frontier](../science/three-symbol-threshold.md). Repeat the dimension argument with three survivors. For qubits, $x,y,z,x\oplus y\oplus z$ attain the blind four-slot benchmark. If those slots are followed by a send with the first acknowledgment available, condition on the first delivered bit. The other three blind columns already use all two-bit directions, so no fifth slot can be perfectly paired with each of those columns.

Continue with the [milestone map](milestones.md) for the dependency order or the [science index](../science/README.md) for the proofs.
