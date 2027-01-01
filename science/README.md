# A quartic threshold for local cluster-state repair

## A chain with coherent crosstalk

On N sites prepare the open path graph state G by applying controlled-Z on each neighboring pair of plus states. Its stabilizers Kᵢ are Xᵢ times Z on each neighbor. For a center i from 2 through N−1 let Pᵢ=Zᵢ₋₁ Zᵢ₊₁. Apply commuting unwanted rotations and then attempt a repair using an arbitrary product V of one-site unitaries. Optimize squared overlap with the original pure state,

```math
F_N(\theta)=\max_{V=\otimes_i V_i}
\left|\langle G|V\prod_{i=2}^{N-1}\exp(i\theta P_i)|G\rangle\right|^2.
```

No extra sites, discarded outcomes, entangling corrections or relabeling are allowed. The angles are known, so the optimum gives a limit even to perfect local calibration.

## Results

1. For individual angles of magnitude at most π/4, exact correction is possible if and only if no two adjacent centers have nonzero angles.
2. For a common nonzero angle tending to zero and N tending to infinity, with no relative speed restriction,

```math
-\log F_N(\theta)=(4+o(1))N\theta^4.
```

The logarithm is natural. In particular the fidelity tends to one below the N^(−1/4) angle scale and zero above that scale within the small-angle regime. The result concerns full-state fidelity and does not predict a computational threshold for a measurement-based algorithm.

## An exact obstruction on four sites

A single Pᵢ acts on G as Xᵢ. For nonadjacent selected centers these substitutions commute past one another, so the corresponding inverse X rotations repair the state exactly. For adjacent centers i,i+1 consider the cut between them. Gates within either side do not affect Schmidt coefficients. The crossing gates are one controlled-Z and two ZZ rotations with angles u,v. They involve just four sites, in order a,b,c,d.

For completeness, the amplitudes on those four sites are

```math
2^{-2}(-1)^{bc}\exp\{iu(-1)^{a+c}+iv(-1)^{b+d}\},
\quad a,b,c,d\in\{0,1\}.
```

Tracing c,d leaves the identity plus two anticommuting Pauli terms divided by four. The terms are X on a with coefficient cos(2u) and Y on a times X on b with coefficient −sin(2u)cos(2v). Equivalently the eigenvalues, each twice, are

```math
\frac{1\pm\sqrt{1-\sin^2(2u)\sin^2(2v)}}4 .
```

When both angles are nonzero in the stated interval the Schmidt rank is four. The ideal path has rank two across that cut, and one-site rotations preserve the spectrum. This proves the finite criterion. A single cut alone does not determine the loss on a long chain.

## Proof route

[Why every neighboring pair contributes](bulk-fidelity.md) gives the argument. [Prior work](../references/README.md) identifies the tools used. The [finite checks](../verification/README.md) probe the model and its boundary cases.
