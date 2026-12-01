# Delayed Erasure Feedback

How late can an acknowledgement arrive before it costs decoding accuracy? Alice sends one of $`q^2`$ classical messages over $`n`$ independent uses of a $`q`$-dimensional flagged quantum erasure channel, without shared entanglement. Feedback generated in slot $`i`$ is usable before slot $`i+d`$. Bob guesses at the end of the block.

For prime-power $`q`$, one-bit acknowledgements attain the instantaneous-feedback benchmark exactly when $`\min(n,d)\le q+1`$. Alice sends linear combinations of two symbols, avoiding the directions of unacknowledged transmissions until the first confirmed success. Above the threshold, even arbitrary quantum encoders and receiver feedback instruments lose success probability. At the frontier, saturation for arbitrary $`q`$ is equivalent to existence of an affine plane of order $`q`$.

With five qubit slots and delay four, a single square-encoded qubit and one delayed acknowledgement strictly improve on the optimal classical protocol. For erasure probability $`p=1/2`$:

| Protocol | Average success |
| --- | ---: |
| Instantaneous feedback benchmark | $`115/128`$ |
| Optimal delayed classical code | $`113/128`$ |
| Delayed square-state code | $`(111+2\sqrt{2})/128`$ |

The square code is optimal within its fixed schedule of classical sends. The precise optimum over all quantum protocols is open.

## Read and reproduce

- Start with the [scientific account](science/README.md), including the [latency theorem](science/threshold.md), [robust gap](science/robust-bound.md), and [five-slot witness](science/qubit-example.md).
- Use the [learning route](learning/README.md) for the textbook bridge and the 30 milestones.
- See the [related work](references/RELATED_WORK.md) for attribution and [verification](verification/README.md) for the scope of the finite checks. The [LLM reading guide](llms.txt) maps questions to the relevant proof.

Run `python3 verification/verify.py` at the repository root. The script uses the Python standard library and checks exact finite cases, including all erasure patterns in the five-slot example.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
