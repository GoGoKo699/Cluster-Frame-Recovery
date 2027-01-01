# When can local calibration erase a coherent two-qubit fault?

Number four sites from left to right. There are two possible unwanted rotations. One couples sites 1 and 3, the other sites 2 and 4. Each alone is perfectly removable. For instance, the cluster stabilizer at site 2 is Z₁X₂Z₃, so applying Z₁Z₃ to the ideal state gives exactly the same vector as applying X₂.

## Try both substitutions

Replacing both errors by X₂ and X₃ introduces one minus sign. To see it, move X₂ past Z₂Z₄ when making the second replacement. The replacements agree on the unperturbed state, but the first rotation has already changed that state by the time the second acts.

Under inverse X corrections and a common angle θ each selected center has weight p=sin²θ in the overlap sum. The only negative case is selecting both. The corrected amplitude is 1−2p². Thus the squared overlap loses 4θ⁴ at leading order. On four sites the central cut also has a nonzero smaller Schmidt pair after both rotations, independently ruling out exact repair.

## Why a long chain needs a separate argument

A single bad cut need only lose a small amount of fidelity. To count all bad pairs without assuming independent faults, test the interior stabilizers in long separated intervals. A neighboring pair flips four consecutive signs, while a small one-site correction can change at most three at first order. The intervals have disjoint causes in the original plus states. This is the source of the extensive loss.

[Return to the map](README.md) · [Read the proof](../science/bulk-fidelity.md)
