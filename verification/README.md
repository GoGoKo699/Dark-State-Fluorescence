# Reproducing the checks

Diagonalize the surviving spins for every loss location on small, randomly prepared dark
states.

## Run locally

From the project root in a Python 3.12 environment, install the
[tested dependencies](requirements.txt) and run [the program](check.py). The calculations
need no data files.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

## Comparison

The program constructs the collective lowering matrix in the occupation basis and samples
vectors in its null space at fixed excitation. For each subset it computes survivor total
spin and magnetic number directly by matrix diagonalization. It compares the count tails
with the broken-singlet formula. The program uses four, six, seven and eight atoms, with
three draws at each size from a seeded generator.

## What to expect

For six atoms with three excitations and three losses, the probabilities of at least one,
two and three photons are 0.55, 0.10 and 0.05. Across all four examples each absolute
discrepancy is below 10⁻¹¹. These tests concern the finite count law. The large-subspace
guarantee uses a separate analytic concentration proof.

The [proof](../science/README.md) gives the full validity conditions.

[Project overview](../README.md) · [Learning map](../learning/README.md)
