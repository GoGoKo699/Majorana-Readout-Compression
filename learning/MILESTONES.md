# 30 milestones

Eleven background milestones connect a delayed fermionic question to binary discrimination. Nineteen further steps develop the two protocols and the operator expansion needed to rule out better scaling.

Within each phase, the preceding step supplies the starting point for the next question. The second phase uses the whole first phase. Each target identifies the inference to carry forward.

## Background and preliminaries

Use [Watrous, chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf), the [worked bridge](BRIDGE.md) and the [model](../science/model.md).

**M01 · What labels a fermionic mode?** Pair its two Hermitian Majorana generators and state their anticommutation rule.

**M02 · Why does a product need a phase?** Reverse the order on taking the adjoint and count the swaps.

**M03 · What does degree mean?** Count the generators in a monomial independently of its qubit representation.

**M04 · What is total parity?** Identify the full product and its two equal sectors.

**M05 · Which questions preserve parity?** Commute an even product through the full monomial.

**M06 · How many outcomes must be simulated?** Translate a binary mean into probabilities without requiring a returned quantum state.

**M07 · What information arrives late?** Separate the fixed family from the actual requested subset.

**M08 · Why allow a classical label?** Represent a memory as an instrument with a rank limit in each branch.

**M09 · How can an instrument be tested?** Use the normalized positive and negative eigenspaces as a binary ensemble.

**M10 · What controls the optimal sign?** Apply trace-norm duality to the difference of output states.

**M11 · Which guarantee is required?** Connect universal contrast, one specimen and a bounded coherent register to the discrimination test.

## Mechanism and result

Follow [the proof](../science/result.md) in the order below. Use [the finite checks](../verification/README.md) to test examples and [the source comparison](../references/README.md) to place the contribution.

**M12 · Why can one qubit be discarded exactly?** Store the sector label and the internal sector state.

**M13 · How can a random mode subset help?** Route selected generators to the retained register before tracing out the others.

**M14 · What if a question is only partly retained?** Return an independent sign so the visibility becomes an inclusion probability.

**M15 · How fast does that probability fall?** Bound the product in both the small and large deficit regimes.

**M16 · Why refine classically?** Account for every Kraus label without weakening a converse.

**M17 · What is the normalized branch input?** Extract its probability and effective rank from the positive effect.

**M18 · How is the question pulled back?** Apply polar decomposition to the compressed eigenspace difference.

**M19 · Which square root is needed?** Use Schatten Hölder to bound squared trace norm by an operator affinity.

**M20 · How do monomials diagonalize the average?** Derive their signs from intersection size.

**M21 · Why does fixed degree matter?** Distinguish a uniform subset of given cardinality from independent inclusion.

**M22 · What makes a sign cancel?** Generate a uniform subset with paired choices and isolate a mixed pair.

**M23 · How likely is cancellation?** Control the surviving colors during the first quarter of pair drawings.

**M24 · Why is one end of the spectrum insufficient?** Check the full parity coefficient at even degree.

**M25 · What can rank say about low degrees?** Apply fermion hypercontractivity at a fixed norm pair and evaluate the support factor.

**M26 · How is the other end controlled?** Multiply by the parity unitary to reverse degree and preserve all singular values.

**M27 · What if only two qubits are lost?** Apply the direct endpoint mass bound when exponential estimates are weak.

**M28 · How do the two bounds combine?** Separate the small-exponent loss from large-exponent decay of total weight.

**M29 · Why is a fixed fraction of the memory sometimes insufficient?** Translate the visibility exponent into a savings law for growing degree.

**M30 · How far does the conclusion reach?** Relate the parity exception, the proven memory interval and the distinct problem of estimating many observables.

[Return to the question](../README.md)

## Applying the final milestone to [saving modes or measuring across a cut](../science/crossing-visibility.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) (Cambridge, 2018) for the operational meaning of trace distance and fidelity. Separate the support of a conditional Gaussian effect into fixed occupations and mixed modes. Bound the latter by the retained dimension. Compare your calculation with the [finite check](../verification/check_crossing_visibility.py).
