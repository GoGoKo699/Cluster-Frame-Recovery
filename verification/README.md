# Reproduction

Use Python 3.11 or later from the repository root.

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

The direct simulation constructs all computational amplitudes at ten sites, applies one-site rotations and compares to the transfer recursion. It checks isolated errors, a nonzero fourth Schmidt coefficient at a faulty cut and convergence of the finite-chain loss coefficient. It does not numerically optimize over local rotations.

## Example output

```text
angle 0.2, loss per neighboring pair 3.58721498
angle 0.05, loss per neighboring pair 3.97603019
angle 0.01, loss per neighboring pair 3.99904736
```

The final digits may vary with the numerical libraries. The script tests finite instances. The [proof](../science/bulk-fidelity.md) establishes the quantified result.
