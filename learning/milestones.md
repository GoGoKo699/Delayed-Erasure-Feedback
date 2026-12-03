# Learning milestones

The first 12 milestones build the communication and decoding model. The remaining 18 follow the causal construction, converse, quantitative gap, and five-slot advantage through their joint implications. Every milestone describes a scientific understanding target, with the claims and proofs available in the [scientific account](../science/README.md).

Section numbers refer to the [selected educational anchor](anchor-bridge.md).

## Background and preliminaries

### M01 · A classical message in a quantum carrier

What is the difference between the message label and the state sent through the channel?

**Understanding target** — Distinguish the uniformly chosen classical input from the density operator that represents it in a $q$-dimensional carrier.

**Connection and dependencies** — Start with one preparation and one sent system. Multiple labels may have distinct states even when a single measurement cannot identify them perfectly.

**Sources** — Anchor §§5.3.1–5.3.2. [Communication model](../science/model.md).

### M02 · A flag for a missing carrier

What can Bob learn from a carrier that was erased?

**Understanding target** — Explain how an orthogonal flag reveals the slot outcome while remaining independent of the input label.

**Connection and dependencies** — M01 supplies the input state. The flag separates knowledge of which system arrived from knowledge carried by that system.

**Sources** — Anchor §4.5.2. [Communication model](../science/model.md).

### M03 · A complete erasure pattern

What does conditioning on a particular list of surviving slots do to the experiment?

**Understanding target** — Assign probability $(1-p)^Kp^{n-K}$ to a specified pattern with $K$ survivors and explain why the prior on the message stays uniform.

**Connection and dependencies** — M02 supplies the single-slot channel. Independent repetitions separate the weight of each pattern from its conditional decoding problem.

**Sources** — Anchor §4.5.2. [Communication model](../science/model.md).

### M04 · A terminal decoder

How does a receiver combine carrier outcomes into one guess?

**Understanding target** — Describe a measurement with a decision effect for each message and the meaning of its average success over the prior.

**Connection and dependencies** — M01–M03 specify the states and flags. A receiver with memory can postpone the measurement until the full survivor set is known.

**Sources** — Anchor §§5.3.1–5.3.2. [Communication model](../science/model.md).

### M05 · Orthogonal supports and perfect decoding

What does error-free discrimination require of a set of mixed states?

**Understanding target** — Explain why a perfect decoder requires mutually orthogonal supports and why $D$ perfectly decoded messages in dimension $D$ force rank-one states.

**Connection and dependencies** — M04 supplies decision effects. Their certainty on a label's support and zero response on other supports yield the equality condition used in the converse.

**Sources** — Anchor §5.3.2. [Threshold proof](../science/threshold.md).

### M06 · Marginal states and purity

What does a pure marginal reveal about correlations with the remaining systems?

**Understanding target** — Explain why a state with a pure marginal factorizes across that subsystem and its complement, and apply this rule to overlapping pairs.

**Connection and dependencies** — M01 and M05 supply density operators and rank one. The rule will constrain any entangled encoding whose surviving pairs decode perfectly.

**Sources** — Anchor §4.3.1. [Threshold proof](../science/threshold.md).

### M07 · The time order of classical feedback

Which receiver outcomes can influence each forward transmission?

**Understanding target** — For a slot $t$, identify the feedback that can already have arrived and the outcomes held only by Bob.

**Connection and dependencies** — M02 supplies outcomes; M04 supplies receiver actions. The classical link makes past observations usable as encoder controls, subject to $i+d\le t$.

**Sources** — Anchor §18.1. [Communication model](../science/model.md).

### M08 · The dimension bound

What limits the chance of guessing $q^2$ messages in a pattern with $K$ survivors?

**Understanding target** — Interpret the ceiling $\min(1,q^K/q^2)$ and recognize its cases at zero, one, and at least two survivors.

**Connection and dependencies** — M03, M04, and M07 specify the pattern, decoder, and allowed controls. The [fixed-pattern research bound](https://arxiv.org/html/2610.00440v1#S4) supplies the extension to adaptive classical feedback.

**Sources** — Anchor §§5.3.2 and 18.1. [Communication model](../science/model.md).

### M09 · Binary quantum discrimination

How can two nonorthogonal pure states still carry useful information?

**Understanding target** — Relate the squared overlap $s$ to equal-prior success $(1+\sqrt{1-s})/2$.

**Connection and dependencies** — M04 and M05 give the decision problem and the error-free endpoint. The Helstrom formula measures what imperfect states contribute when exactly two labels remain.

**Sources** — Anchor §§5.3.1 and 6.1–6.2. [Five-slot example](../science/qubit-example.md).

### M10 · Two symbols and one linear equation

What does a nonzero linear functional reveal about a pair of field symbols?

**Understanding target** — Count the $q$ messages in each level set of a functional and explain why independent coefficient directions recover the full pair.

**Connection and dependencies** — M01 and M08 set the alphabet and the guessing ceiling. One functional uses all $q$ basis labels, and two independent equations use the full two-carrier dimension.

**Sources** — [Threshold construction](../science/threshold.md). [Bridge example](anchor-bridge.md).

### M11 · Readout after an ordinary bit

How does a classical observation change which quantum measurement is useful?

**Understanding target** — Explain how reading a uniform bit partitions four possible labels into two pairs and why Bob can select a different two-outcome measurement for each pair.

**Connection and dependencies** — M04, M09, and M10 supply the decoder, binary quantum success, and classical subsets. This is the operational use of quantum memory in the five-slot example.

**Sources** — Anchor §§5.3.1–5.3.2. [Five-slot example](../science/qubit-example.md).

### M12 · From pattern ceilings to the benchmark

Under what condition does an encoder reach the average immediate-feedback value?

**Understanding target** — Average the sector ceilings to get $\mathbb E[\min(1,q^K/q^2)]$ and infer that equality requires reaching each ceiling when $0\lt p\lt 1$.

**Connection and dependencies** — M03 and M08 supply positive pattern weights and individual bounds. M07 specifies the causal restriction on using the same encoder across them.

**Sources** — Anchor §§4.5.2 and 18.1. [Communication model](../science/model.md).

## Narrative and innovation

### M13 · The prefix without feedback

How many initial transmissions can use no return message?

**Understanding target** — Derive $L=\min(n,d)$ from the timing convention and identify which state is fixed before any feedback alters a transmission.

**Connection and dependencies** — M07 defines availability. In the first $L$ slots, an arbitrary encoder supplies one source state for each label and must accommodate different survivor pairs drawn from that same state.

**Sources** — Anchor §18.1. [Communication model](../science/model.md).

### M14 · The set of available directions

Why are there $q+1$ distinct coefficient directions for two field symbols?

**Understanding target** — Explain why scalar multiples represent the same information and count the directions represented by $(1,a)$ for $a\in \mathbb F_q$, together with $(0,1)$.

**Connection and dependencies** — M10 identifies the role of independence. Grouping nonzero functionals by direction translates that condition into a finite supply of choices.

**Sources** — [Threshold construction](../science/threshold.md).

### M15 · Sending before any known success

Which directions should the encoder avoid when every known slot erased?

**Understanding target** — Explain why avoiding all pending directions protects against a possible unacknowledged success and why at most $d-1$ slots are pending.

**Connection and dependencies** — M07 and M14 supply the timing and direction pool. Bounding the pending set makes a new choice possible when the effective delay is at most $q+1$.

**Sources** — [Threshold construction](../science/threshold.md). [Bridge example](anchor-bridge.md).

### M16 · Sending after a confirmed success

What should the encoder protect when it already knows one delivered direction?

**Understanding target** — Explain why avoiding that one direction suffices, including the case where an outstanding slot has already delivered a second independent equation.

**Connection and dependencies** — M10 and M15 cover independence and missing acknowledgments. Once a second direction actually arrives, later sends cannot reduce what Bob already has.

**Sources** — [Threshold construction](../science/threshold.md).

### M17 · The first two actual successes

What invariant makes the direction schedule work on every erasure pattern?

**Understanding target** — Prove that when the second carrier survives, the first successful direction is either still excluded as pending or is excluded as the confirmed direction.

**Connection and dependencies** — M15 and M16 supply the two encoder rules. M12 turns their pattern-wise result into optimal average success.

**Sources** — [Threshold construction](../science/threshold.md).

### M18 · Decoding a finite schedule

Why can Bob reconstruct the encoder's choices without receiving direction labels?

**Understanding target** — Trace the deterministic schedule from the receiver's erasure flags, including both outcomes of the first acknowledgment in the four-slot example.

**Connection and dependencies** — M07, M10, and M17 give the delayed information, equations, and guarantee. Bob uses known flags to determine which functionals his received symbols represent.

**Sources** — [Bridge example](anchor-bridge.md). [Threshold construction](../science/threshold.md).

### M19 · Isolating two prefix survivors

What does an erasure pattern with only two blind-prefix survivors allow the receiver to measure?

**Understanding target** — Explain why all later forward erasures leave the receiver with an effective measurement on the pair marginal, even when feedback is generated by arbitrary receiver operations.

**Connection and dependencies** — M04, M07, and M13 provide the ingredients. Bob can control subsequent local operations at Alice via feedback, but a later erased output supplies no new signal to him.

**Sources** — Anchor §18.1. [Communication model](../science/model.md). [Threshold proof](../science/threshold.md).

### M20 · Simultaneous pair product bases

What structure follows if every pair in the blind prefix is sufficient for error-free decoding?

**Understanding target** — Deduce that each pair marginal is rank one and each carrier is locally pure, so the states on a survivor pair form an orthogonal product basis.

**Connection and dependencies** — M05, M06, and M19 supply perfect-decoding rigidity, factorization, and a common ensemble for all pairs. This is where arbitrary quantum encoding meets a geometric constraint.

**Sources** — Anchor §5.3.2. [Threshold proof](../science/threshold.md).

### M21 · The overlap sum

What does a complete product basis on two slots imply about the local states on either one?

**Understanding target** — Derive the one-slot identity $\sum_m |v_i(m)\rangle\langle v_i(m)|=qI$ by tracing out the other slot, then obtain the off-diagonal squared-overlap sum $q-1$.

**Connection and dependencies** — M20 supplies complete pair bases. The one-site sum fixes how much overlap each message must have with all other labels at every slot.

**Sources** — Anchor §5.3.2. [Threshold proof](../science/threshold.md).

### M22 · The sharp delay converse

Why can perfect pair decoding hold on at most $q+1$ blind slots?

**Understanding target** — Compare the required overlap $L(q-1)$ with the maximum $q^2-1$, using the fact that two distinct messages can overlap on at most one site.

**Connection and dependencies** — M20 and M21 give pair orthogonality and the local sums. Together with M17, the bound establishes the exact threshold for prime-power $q$.

**Sources** — [Threshold proof](../science/threshold.md).

### M23 · Equality and orthogonal arrays

Why does reaching the frontier force an ordinary alphabet at every site?

**Understanding target** — Show that each nonzero off-diagonal overlap must have squared magnitude one when $L=q+1$, yielding a classical array in which every pair of columns contains every ordered symbol pair once.

**Connection and dependencies** — M20–M22 force equality in the counting argument. The array also gives a column-selection protocol, so the geometry characterizes saturation at this boundary.

**Transfer to three symbols** — Use the one-slot and two-slot resolutions obtained from a triple basis. Fix one site and count overlaps involving that site to derive the strength-three orthogonal array at length $q+2$.

**Sources** — [Two-symbol frontier](../science/threshold.md). [Three-symbol frontier](../science/three-symbol-threshold.md#constraints-from-the-blind-prefix).

### M24 · From exact obstruction to quantitative loss

What features of a perfect pair basis survive under a small decoding error?

**Understanding target** — Explain how accurate decoding bounds average pair entropy and near-uniformity of the average pair, then why these constrain the one-site states and their correlations.

**Connection and dependencies** — M04 and M20–M22 supply the decoding and exact geometry. Entropy and trace norm make the packing obstruction quantitative and certify a positive deficit from the benchmark.

**Sources** — Anchor §§6.1 and Chapter 7. [Robust bound](../science/robust-bound.md).

### M25 · A five-slot benchmark with only one usable acknowledgment

Which feedback can the fifth transmission use at $d=4$, and what if that fifth slot erases?

**Understanding target** — Identify the first four slots as one fixed four-carrier code and use their conditional classical deficit when slot 5 erases.

**Connection and dependencies** — M03, M07, M12, and M13 supply the pattern weights, causality, ceiling, and prefix. This isolates a compulsory classical loss despite one feedback opportunity.

**Sources** — [Five-slot example](../science/qubit-example.md). [Wilde's four-slot classical theorem](https://arxiv.org/html/2610.00440v1#S7).

### M26 · The exact classical five-slot code

How can an acknowledgment-dependent fifth send attain the classical upper bound?

**Understanding target** — Trace the classical schedule and explain why only one survivor pair repeats the same bit, whereas every larger pattern recovers the message.

**Connection and dependencies** — M10, M18, and M25 supply independent equations, schedule readout, and the upper bound. Exactly one deficient pair gives the entire optimal classical deficit.

**Sources** — [Five-slot example](../science/qubit-example.md).

### M27 · A square of qubit signals

Why does the schedule favor a square of four qubit states on a great circle?

**Understanding target** — Use antipodal pairs to recover the message exactly when $x$ survives. Use the squared overlap $1/2$ for pairs selected by $y$ or $x\oplus y$. Explain why the mean qubit state $I/2$ gives a four-outcome measurement that reaches the one-survivor ceiling.

**Connection and dependencies** — M08, M09, and M11 supply the ceiling, state discrimination, and classical selection of a candidate pair. Two possible survivor pairs carry information about $x$, so the geometry gives that bit more weight.

**Sources** — Anchor §§5.3.1–5.3.2 and 6.2. [Five-slot example](../science/qubit-example.md).

### M28 · Two small deficits versus one larger deficit

Why does the square code beat the exact classical optimum despite having more imperfect pairs?

**Understanding target** — Use the pattern weight $w=p^3(1-p)^2$ to compare the square's total deficit $(1-1/\sqrt{2})w$ with the classical deficit $w/2$.

**Connection and dependencies** — M03 and M25–M27 supply the weights and conditional scores. The advantage holds for every $0\lt p\lt 1$ with five forward uses, one timely acknowledgment, and a receiver that holds the slot-4 qubit until it selects the measurement.

**Sources** — [Five-slot example](../science/qubit-example.md).

### M29 · Optimal geometry for the fixed schedule

What bounds the gain from changing the four qubit states while the classical sends stay fixed?

**Understanding target** — Explain how the four relevant survivor pairs weight the three classical partitions in the ratio $2:1:1$. Use the sum of squared Bloch distances and the Helstrom formula to explain why a square optimizes this weighted discrimination task, including when mixed qubit states are allowed.

**Connection and dependencies** — M09 and M27–M28 give the geometry and success objective. Optimizing the signal set under fixed classical send rules leaves open the optimization over sender architectures and feedback strategies.

**Sources** — Anchor §§5.3.1 and 18.1. [Communication model](../science/model.md). [Five-slot example](../science/qubit-example.md).

### M30 · What latency changes

How do the coding construction, converse, and example fit into one account of delayed feedback?

**Understanding target** — Explain when the immediate-feedback benchmark is attainable, why the prefix rules it out beyond the threshold, and how a delayed quantum code can still improve on classical coding.

**Connection and dependencies** — M17–M24 give saturation and its limits. M25–M29 show how nonorthogonal signals help in a concrete regime above the threshold. For three symbols, use M23 to explain the even-order exception and why fixing the first delivered symbol in a longer block brings back the two-symbol obstruction.

**Sources** — [Scientific account](../science/README.md). [Three-symbol frontier](../science/three-symbol-threshold.md). [Robust bound](../science/robust-bound.md). [Five-slot example](../science/qubit-example.md).
