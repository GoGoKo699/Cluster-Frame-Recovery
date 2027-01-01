# Why every neighboring pair contributes

## An attaining local correction

Apply exp(−iθXᵢ) at every interior center. For any subset S of centers the product of X operators on G equals the product of P operators times a sign (−1) for each adjacent pair in S. This follows by commuting Xᵢ through the neighbors' Z operators while replacing stabilizers by their eigenvalue. The resulting vectors for distinct S are orthogonal. Indeed a nonempty subset of centers has a leftmost center, so the Z one site to its left occurs exactly once in the corresponding product. A nonempty Z string flips a stabilizer eigenvalue.

Expand the two rotation products. The overlap after repair is the expectation of the sign just described when centers are selected independently with probability p=sin²θ. If M=N−2, the exact amplitude is

```math
(1,0)
\begin{pmatrix}1-p&p\\1-p&-p\end{pmatrix}^{M}
\binom{1}{1}.
```

The largest eigenvalue near p=0 is (1−2p+√(1+4p−4p²))/2, equal to 1−2p²+O(p³). The other is O(p). The amplitudes at M=0 and 1 both equal one, so the dominant coefficient is 1+O(p²) and the other O(p²). Squaring and taking logarithms gives loss 4Mp²+O(Mp³+p²). The additive O(p²) term matters for uniformity when the total loss is small. This proves the upper bound on optimal negative log fidelity.

## A stationary bulk test

Call the corrected state above W(θ). Further arbitrary local unitaries still cover every candidate repair. Take a contiguous bulk block of L sites, fixed with L≥6. Test that all L−2 stabilizers centered strictly inside the block have eigenvalue +1. Their joint projector Π has rank four on that block. The ideal reduced state is Π/4. To verify this, expand the global stabilizer projector. A surviving product must have all its centers in the block since any outside center carries X or Y. A boundary center would place an uncanceled Z just outside. The remaining products are precisely the interior stabilizers.

The distribution of any block measurement after any additional one-site rotations is independent of the global length once the block has a two-site margin on either side. Pull its effects back through the one-site correction, the ZZ rotations and the controlled-Z preparation. The last two layers commute and are diagonal, so only gates initially touching the block remain relevant. Their support extends by at most two sites each way. The input is a product. In particular tests on blocks separated by four unused sites are independent. We may analyze each fixed L on one finite representative chain, with constants allowed to depend on L.

## Why local retuning cannot fix a pair

Expanding W(θ) on that fixed chain gives

```math
|W(\theta)\rangle=|G\rangle-
2\theta^2\sum_{i=2}^{N-2}P_i P_{i+1}|G\rangle+O_L(|\theta|^3).
```

Here N denotes the length of the fixed representative chain. At first order Xᵢ and Pᵢ cancel on G. Terms using a center twice cancel because XᵢPᵢ stabilizes G. For two distinct centers the second-order contribution is (XᵢXⱼ−PᵢPⱼ) on G. This vanishes except at adjacency, where the sign computed above gives the factor −2.

Let V be the best further product on the block for passing Π. The identity already has failure probability O_L(θ⁴). By the triangle inequality the norm of (I−Π)V applied to G is O_L(θ²). Since the ideal reduced state is Π/4, this is half the Frobenius norm of (I−Π)VΠ. Equivalently, the projector V†ΠV is within O_L(θ²) of Π in Frobenius norm, using the equal ranks.

We justify linearizing V even though the optimal rotations need not be unique. In the compact group of block product unitaries let H stabilize Π by conjugation. Small projector distance forces V close to H by compactness. In a neighborhood of H write V=h exp(iA) for h in H and A a sum of one-site Hermitians in a fixed complement to the stabilizer Lie algebra. This factorization follows from the inverse function theorem applied to multiplication at the identity and translation by h. On this complement the derivative A ↦ i[Π,A] is injective and thus bounded below in norm for fixed L. Taylor expansion then bounds the norm of A by a constant times the projector distance. The factor h leaves the pass probability invariant. We may therefore assume V=I+iA+O_L(θ⁴) with A of order θ².

A one-site Pauli acting on G flips at most three of the tested stabilizer signs, since only one center and its neighbors can meet that site. The first-order retuning iA applied to G has zero amplitude in every sector with four flipped interior signs. In contrast PᵢPᵢ₊₁ is precisely a string of four consecutive Z operators. There are L−5 such strings wholly inside the tested centers. Each has its own distinct four-sign pattern. No other pair can duplicate the pattern since it has only four sites. Orthogonal projection onto these failing sectors therefore yields

```math
1-\Pr(\text{pass})\ge4(L-5)\theta^4-O_L(|\theta|^5).
```

This bound holds for the best local retuning and hence for every retuning.

## From fixed blocks to the thermodynamic limit

Tile the chain with bulk blocks of L sites separated by four unused sites, omitting endpoints as needed. The ideal state lies in the intersection of the passing subspaces. Its fidelity is at most the probability of passing all tests. Independence gives a product bound with N/(L+4)+O(1) factors. Using negative log of one minus a probability bounded below by that probability gives

```math
\liminf_{N\to\infty,\ \theta\to0}
\frac{-\log F_N(\theta)}{N\theta^4}\ge
\frac{4(L-5)}{L+4}.
```

This first limit keeps L fixed, so the local Taylor bounds require no uniformity in L. Sending L to infinity afterwards recovers four. Together with the explicit rotation strategy this proves the joint limit.

[Model and theorem](README.md) · [Verification](../verification/README.md)
