# Scientific account

1. [Channel and feedback model](model.md) defines the causal delay, resource accounting, and imported instantaneous benchmark.
2. [Two-symbol latency threshold](threshold.md) proves the one-bit acknowledgement protocol and the converse against arbitrary quantum encoders. It also characterizes equality at the frontier for any alphabet dimension.
3. [Three-symbol latency threshold](three-symbol-threshold.md) proves the parity-dependent frontier and the loss of saturation when the first acknowledgment can affect a send at delay $q+2$.
4. [Explicit two-symbol deficit](robust-bound.md) quantifies the loss above the threshold.
5. [Five-slot separation](qubit-example.md) derives the exact delayed classical optimum, exhibits a square-state quantum code that beats it, and proves optimality within that code's classical schedule.

The coding question is terminal average success for a fixed number of classical messages. The two- and three-symbol results show how the payload changes the schedules that retain the instantaneous optimum. In a five-slot two-symbol example above the threshold, nonorthogonal encoding improves on the optimal classical code with the same delay.

[Related work and attribution](../references/RELATED_WORK.md) · [Finite verification](../verification/README.md) · [Learning map](../learning/milestones.md)
