# Reading map

[Worked tutorial](tutorial.md) · [Scientific statement](../science/README.md)

## Source bridge

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), the author's 2018 prepublication draft. Sections 2.1.3 and 3.2.1 connect reduced density operators and pure-state overlap. Here F is the square of the absolute overlap. Section 2.3.1 identifies passing a local test with a projector expectation. The four-sign obstruction and the disjoint-block argument are additional graph-state steps.

The first 11 steps connect the physical inputs with the mathematical question. The remaining 19 follow the proof from its local mechanism to the complete operational claim. Read each stage in order. Each row builds on the preceding step unless another dependency is named.

## Background

| Step | Question | Understanding target and connection | Source |
|---|---|---|---|
| M01 | What is a cluster chain? | Link neighboring controlled-Z gates to a path graph. | [Model](../science/README.md) |
| M02 | How are stabilizers obtained? | Conjugate each plus-state X operator through preparation. | [Model](../science/README.md) |
| M03 | What is an error center? | Distinguish the middle site from the two rotated sites. | [Model](../science/README.md) |
| M04 | Which repairs are available? | Fix the output graph and allow every one-site unitary. | [Model](../science/README.md) |
| M05 | What is the score? | Translate pure-state fidelity into squared overlap. | [§3.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |
| M06 | How is a local test represented? | Associate an effect with a subspace of the block. | [§2.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |
| M07 | What survives tracing a subsystem? | Recover local statistics from a reduced state. | [§2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |
| M08 | How can one cut certify failure? | Use invariance of Schmidt coefficients under local rotations. | [Model](../science/README.md) |
| M09 | Which gates cross the cut? | Keep only the two next-neighbor rotations and one graph edge. | [Model](../science/README.md) |
| M10 | Why do isolated substitutions work? | Show the missing center can be replaced by a one-site X. | [Model](../science/README.md) |
| M11 | What prevents an exact repair? | Compare the ranks at two adjacent nonzero angles. | [Model](../science/README.md) |

## Research argument

| Step | Question | Understanding target and connection | Source |
|---|---|---|---|
| M12 | What changes under composition? | Count anticommuting signs once per neighboring pair. | [Correction](../science/bulk-fidelity.md) |
| M13 | Why are subset labels orthogonal? | Find the leftmost site with a surviving Z. | [Correction](../science/bulk-fidelity.md) |
| M14 | Which probabilistic model computes overlap? | Read squared trigonometric coefficients as Bernoulli probabilities. | [Correction](../science/bulk-fidelity.md) |
| M15 | How much past information matters? | Build a two-state transfer matrix. | [Correction](../science/bulk-fidelity.md) |
| M16 | Which term controls a long chain? | Separate its two eigenvalue contributions. | [Correction](../science/bulk-fidelity.md) |
| M17 | Why track a boundary prefactor? | Keep control even when Nθ⁴ vanishes. | [Correction](../science/bulk-fidelity.md) |
| M18 | What is a suitable bulk test? | Use only stabilizers supported in one interval. | [Bulk test](../science/bulk-fidelity.md) |
| M19 | Why rank four? | Count independent interior stabilizers in the reduced state. | [Bulk test](../science/bulk-fidelity.md) |
| M20 | What sets the required separation? | Pull the tests through the commuting preparation gates. | [Bulk test](../science/bulk-fidelity.md) |
| M21 | How are rotations optimized locally? | Enlarge the candidate correction by every further unitary. | [Retuning](../science/bulk-fidelity.md) |
| M22 | Why does linear order cancel? | Compare X and ZZ at each individual center. | [Retuning](../science/bulk-fidelity.md) |
| M23 | What appears at quadratic order? | Retain exactly the neighboring error products. | [Retuning](../science/bulk-fidelity.md) |
| M24 | Why may a large rotation be close to optimal? | Identify the subgroup preserving the support. | [Retuning](../science/bulk-fidelity.md) |
| M25 | How is the nontrivial correction controlled? | Bound the generator transverse to that subgroup. | [Retuning](../science/bulk-fidelity.md) |
| M26 | Which errors can its tangent remove? | Count at most three flipped signs per site. | [Retuning](../science/bulk-fidelity.md) |
| M27 | What survives every local retuning? | Count four-sign patterns on the block interior. | [Retuning](../science/bulk-fidelity.md) |
| M28 | Why multiply pass probabilities? | Use disjoint backward supports on product input. | [Limit](../science/bulk-fidelity.md) |
| M29 | Why take the block limit last? | Keep perturbation constants finite at each fixed size. | [Limit](../science/bulk-fidelity.md) |
| M30 | Which calibration law results? | Combine the constructive overlap and the bulk converse. | [Model](../science/README.md) |
