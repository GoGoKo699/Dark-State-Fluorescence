# When even the radiation field forgets the encoded state

[Model and result](README.md) · [Learning map](../learning/README.md)

The fixed-size random loss gives an averaged law. For fixed, known subsets one can also
choose a large common dark subspace where the field alone is almost independent of the
encoded state for all subsets at once.

Let $`D=\binom nm-\binom n{m-1}`$ be the original dark dimension, exponential in both
regimes. For every fixed subset of discarded atoms, the radiation channel into the entire
output field is a measurement followed by state preparation. Tracing the discarded atoms
removes coherence between different survivor magnetic numbers because total excitation is
fixed. Within each magnetic number, a spin ladder couples identically in every
multiplicity copy. At the end each ladder has reached its own bottom. Tracing the
survivors removes cross terms between different spins and multiplicity labels. Hence
measuring survivor $`(J,M)`$ and preparing the corresponding temporal radiation state
gives the same channel, also on reference-entangled inputs. There are at most $`(n+1)^2`$
effects, each a positive contraction on the original dark space.

Choose a Haar isometry $`V`$ from dimension $`K=\lfloor D/n^{10}\rfloor`$ into that
space. For each effect $`E`$, and fixed unit vector $`x`$, Haar concentration bounds the
chance of

```math
\left|\langle x,V^\dagger E Vx\rangle-\mathrm{Tr}(E)/D\right|>n^{-4}
```

by $`2\exp(-cD/n^8)`$ for an absolute positive constant. To see the bound, diagonalize
the effect and write the squared components of a uniform complex sphere point as
independent unit exponentials divided by their sum. The sum is at least $`D/2`$ except
with exponentially small probability. For the centered numerator the coefficients lie in
$`[-1,1]`$ and sum to zero. The moment bound $`-\ln(1-y)-y\le y^2`$ for $`|y|\le1/2`$
gives the stated tail by exponential Markov bounds, with an adjusted constant.

Union bound over a one-quarter net of size at most $`9^{2K}`$, all effects and even all
$`2^n`$ subsets. Approximating a maximizing vector by its net point at most doubles the
resulting operator norm bound. Thus one isometry gives compressed effects within
$`2n^{-4}`$ of their scalar means. The mean depends on the subset only through its size.
Each effect discrepancy contributes at most its operator norm to the diamond norm of the
field channel discrepancy, by trace duality against any reference contraction. Summation
yields $`O(n^{-2})`$ full diamond distance to the field prepared from the maximally mixed
dark state. The dimension loss is only logarithmic in encoded qubits. This asserts
neither correctability of the discarded atoms nor privacy against access to them. The
embedding is existential.

---

Previous · [From a geometric tail to a half-normal law](crossover.md)

Next · [Earlier work and sources](../references/README.md)
