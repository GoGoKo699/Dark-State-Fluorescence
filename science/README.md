# When lost atoms make a dark ensemble fluoresce

Take $`n`$ distinguishable two-level atoms with the same collective lowering operator
$`J_-=\sum_i |0\rangle\langle1|_i`$. Start in its kernel with exactly $`m\le n/2`$
excitations. Discard a uniformly chosen set of $`\ell`$ atoms instantaneously, without
releasing their information to the observer. Couple the survivors to an initially empty
field with the sole Markov jump $`\sqrt\gamma J_-`$, $`\gamma>0`$, without driving. Count
all subsequent emitted photons until extinction. The discarded atoms and any initial
preparation light are excluded.

## The law

For every input in this subspace the averaged photon number $`C`$ has the same
distribution. Take $`\ell/n\to\alpha\in(0,1)`$.

* At $`m/n\to p\in(0,1/2)`$, $`C`$ converges to a geometric random variable on the
  nonnegative integers with tail $`\Pr(C\ge c)\to[\alpha p/(1-2p+\alpha p)]^c`$.
* In the crossover $`(n-2m)/\sqrt n\to\delta\ge0`$, put $`\sigma^2=\alpha(1-\alpha)`$ and
  $`b=(1-\alpha)\delta`$. Then for $`x\ge0`$,

```math
\Pr(C/\sqrt n\ge x)\ \longrightarrow\
\overline{\Phi}\!\left(\frac{x+b}{\sigma}\right)
+e^{-2bx/\sigma^2}\overline{\Phi}\!\left(\frac{x-b}{\sigma}\right).
```

Here $`\overline{\Phi}`$ is the standard normal upper tail. A singlet therefore gives the
absolute value of a centered normal of variance $`\alpha(1-\alpha)`$ after scaling. The
release grows as the square root of the system size even though all inputs were perfectly
dark.

## A worked example

Take four atoms in two singlets and discard a uniformly chosen pair. In two of six cases
an entire singlet survives and stays dark. In the other four the survivors are two
independent maximally mixed spins. Of their four equally weighted spin states, two emit
no photons, one emits one and one emits two. Averaging gives probabilities 2/3, 1/6 and
1/6 for zero, one and two photons. A fixed erased pair can instead spare an intact
singlet with certainty.

## Proof route

- [The exact count distribution after loss](counts.md)
- [From a geometric tail to a half-normal law](crossover.md)
- [When even the radiation field forgets the encoded state](radiation.md)

See [how to reproduce the example checks](../verification/README.md), the
[learning map](../learning/README.md) and [related work](../references/README.md).

[Project overview](../README.md)

## [When does the last photon arrive?](last-photon.md)

At half filling after loss of a fixed fraction, the last photon arrives on a random logarithmic time scale set by the residual spin and its centered waiting time has Gumbel fluctuations.
