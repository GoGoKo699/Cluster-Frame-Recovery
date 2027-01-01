# A quartic threshold for local cluster-state repair

**When can local calibration erase a coherent two-qubit fault?**

In an open cluster chain, a ZZ rotation between the two neighbors of a site acts like a one-qubit rotation at that site. This exact substitution survives any set of nonadjacent centers. Two adjacent centers spoil it.

**On an open N-site cluster chain with uniform next-nearest ZZ rotations of small angle θ, optimal fidelity F after arbitrary one-site unitaries satisfies −log F ∼ 4Nθ⁴ as N grows and θ vanishes.**

The target is the same labeled pure chain, with no measurement or sacrificed sites. Here θ is the angle in exp(iθ ZZ). At θ=c N^(−1/4) optimal squared fidelity tends to exp(−4c⁴). A product of inverse X rotations reaches this limit even against arbitrary site-dependent one-qubit unitaries.

## Read and reproduce

- [Model and result](science/README.md) · [Why every neighboring pair contributes](science/bulk-fidelity.md)
- [Worked tutorial](learning/tutorial.md) · [30 milestones and source bridge](learning/README.md)
- [Related work](references/README.md) · [Bibliography](references/references.bib) · [Reader guide](llms.txt)

From the repository root with Python 3.11 or later, run

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

[Expected output and test boundaries](verification/README.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
