# From a geometric tail to a half-normal law

[Model and result](README.md) · [Learning map](../learning/README.md)

Use the variables defined in the [finite distribution](counts.md). The chance of cutting
a particular singlet is $`2\ell(n-\ell)/(n(n-1))`$. Exposing a uniform permutation gives
variance $`O(n)`$ for $`s`$, since exchanging two positions changes the number cut by at
most two and the exposure martingale couples possible next positions by a transposition.
Also $`u`$ is hypergeometric with expectation $`(n-2m)(1-\ell/n)`$ and variance at most
$`n-2m`$. At fixed subcritical filling $`s/n\to2p\alpha(1-\alpha)`$,
$`u/n\to(1-2p)(1-\alpha)`$ in probability. The conditional binomial ratio is a product of
$`c`$ factors of the form $`(v-i)/(r-v+i+1)`$. Taking limits for fixed $`c`$ proves the
first claim.

In the crossover $`r/n\to\sigma^2`$, $`u/\sqrt n\to b`$, and
$`(2v-r)/\sqrt n\Rightarrow Y=\sigma Z-b`$ with $`Z`$ standard normal by the conditional
binomial central limit theorem. For $`c=\lceil x\sqrt n\rceil`$, one can expand both
binomial coefficients at $`r/2`$. On bounded windows the shift $`z`$ from the center
satisfies $`|z|=O(\sqrt r)`$, so Stirling's formula gives

```math
\ln\binom{r}{r/2+z}=r\ln 2-\frac12\ln(\pi r/2)-2z^2/r+o(1).
```

Subtract the expressions at $`z=v-c-r/2`$ and $`z=v-r/2`$. The compulsory emission branch
caps the result at one. This yields the limiting conditional tail
$`\min(1,\exp((2xY-2x^2)/\sigma^2))`$. The window complement has arbitrarily small
probability by tightness. Splitting the Gaussian integral at $`Y=x`$ and completing the
square proves the [crossover formula](README.md). Indeed the part above the split has
probability $`\overline\Phi((x+b)/\sigma)`$. In the integral below it, exponential
tilting shifts the normal mean to $`2x-b`$ and supplies the factor $`e^{-2bx/\sigma^2}`$.

---

Previous · [The exact count distribution after loss](counts.md)

Next · [When even the radiation field forgets the encoded state](radiation.md)
