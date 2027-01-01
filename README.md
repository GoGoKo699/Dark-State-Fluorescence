# Dark-state fluorescence

**How much light escapes a dark ensemble when some atoms disappear?**

A random loss of a fixed fraction of atoms makes every dark state at a common filling
emit the same photon-count distribution, averaged over loss locations. **Below half
filling the count stays finite in distribution. At half filling it grows on the
square-root scale.**

```math
\frac{C}{\sqrt n}\ \Rightarrow\ \sqrt{\alpha(1-\alpha)}\,|Z|\qquad (m=n/2).
```

Here $`C`$ counts photons emitted after losing a fraction approaching
$`0\lt \alpha\lt 1`$ of the atoms, and $`Z`$ is standard normal. The
[finite law and crossover](science/README.md) also cover a deficit of order $`\sqrt n`$
from the singlet sector.

The loss is instantaneous. The surviving atoms have a single common lowering channel,
with no drive. A separate large-subspace result concerns access to the emitted field
alone. It makes no recovery guarantee for the erased atoms.

## Why does the answer lose its dependence on the initial state?

Averaging over the missing sites lets us replace any dark input by a simple collection of
singlets and ground-state atoms. Each broken pair leaves a maximally mixed spin. Adding
the angular momenta of these spins gives the entire count distribution.

## Read the argument

- [Model, main result and example](science/README.md)
- [The exact count distribution after loss](science/counts.md)
- [From a geometric tail to a half-normal law](science/crossover.md)
- [When even the radiation field forgets the encoded state](science/radiation.md)
- [Learning map and guided reading](learning/README.md)
- [Related results and bibliography](references/README.md)
- [Question index](llms.txt)

## Reproduce the checks

Diagonalize the surviving spins for every loss location on small, randomly prepared dark
states. Run these commands from the project root with Python 3.12.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

See the [verification guide](verification/README.md) for the comparison and its limits.

## When does the last photon arrive?

At half filling after loss of a fixed fraction, the last photon arrives on a random logarithmic time scale set by the residual spin and its centered waiting time has Gumbel fluctuations.

[Derivation and scope](science/last-photon.md) · [Worked example](learning/README.md#last-photon) · [Finite check](verification/check_last_photon.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
