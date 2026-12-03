# Delayed Erasure Feedback

How late can an acknowledgement arrive before it costs decoding accuracy? Alice sends a payload of two or three symbols over $n$ independent uses of a $q$-dimensional flagged quantum erasure channel, without shared entanglement. Feedback generated in slot $i$ is usable before slot $i+d$. Bob guesses at the end of the block.

For prime-power $q$, one-bit acknowledgements attain the instantaneous-feedback benchmark in the following regimes.

| Payload | Exact saturation regimes |
| --- | --- |
| Two symbols | $\min(n,d)\le q+1$ |
| Three symbols | $\min(n,d)\le q+1$, or even $q$ with $n=q+2\le d$ |

Alice sends linear combinations of the payload, choosing directions based on outstanding transmissions and confirmed successes. Outside these regimes, even arbitrary quantum encoders and receiver feedback instruments lose success probability. At delay $q+2$ in even order, a blind block of $q+2$ slots reaches its benchmark. A block one slot longer misses its own benchmark because the first confirmed symbol leaves too many possible pairs of survivors to serve with a single new carrier.

With five qubit slots and delay four, a single square-encoded qubit and one delayed acknowledgement strictly improve on the optimal classical protocol. For erasure probability $p=1/2$:

| Protocol | Average success |
| --- | ---: |
| Instantaneous feedback benchmark | $115/128$ |
| Optimal delayed classical code | $113/128$ |
| Delayed square-state code | $(111+2\sqrt{2})/128$ |

The square code is optimal within its fixed schedule of classical sends. The precise optimum over all quantum protocols is open.

## Read and reproduce

- Start with the [scientific account](science/README.md), including the [two-symbol threshold](science/threshold.md), [three-symbol threshold](science/three-symbol-threshold.md), [explicit two-symbol gap](science/robust-bound.md), and [five-slot witness](science/qubit-example.md).
- Use the [learning route](learning/README.md) for the textbook bridge and the 30 milestones.
- See the [related work](references/RELATED_WORK.md) for attribution and [verification](verification/README.md) for the scope of the finite checks. The [LLM reading guide](llms.txt) maps questions to the relevant proof.

Run `python3 verification/verify.py` at the repository root. The script uses the Python standard library and checks exact finite cases, including all erasure patterns in the five-slot example.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
