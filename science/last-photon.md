# When does the last photon arrive?

In the [half-filled experiment](README.md), take even n, a discarded fraction tending to α strictly between zero and one, and the original jump strength γ. Let T be the last emission time after the loss, zero for an empty record. Set σ² = α(1−α). If R is the Euclidean norm of three independent standard normal variables, then

```math
\frac{\gamma\sqrt n}{\ln n}T\ \Rightarrow\ \frac{1}{2\sigma R}.
```

Thus the end of the pulse has a random leading scale, even when loss size and filling are known exactly. Conditioning on the residual spin and total emitted count reveals smaller fluctuations with a Gumbel law. These statements average over the missing sites.

## Random residual spin

Any event in the timing record gives a permutation-invariant effect after subset averaging. The [singlet reduction](counts.md) applies without changing the event. Conditional on s broken singlets the active spins are maximally mixed. Unbroken singlets have spin zero. For spin J set A = 2J+1. Its probability is

```math
\frac{A^2}{s/2+J+1}\,2^{-s}\binom{s}{s/2-J}.
```

Indeed multiply the spin multiplicity by A and divide by the full dimension. Given J the starting magnetic level is uniform, so the total count C is uniform on 0 through A−1. The [cut concentration](crossover.md) gives s/n → σ² in probability. For x = A/√s on compact positive intervals, Stirling's formula gives a lattice mass equal to 2/√s times

```math
\sqrt{2/\pi}\, x^2 e^{-x^2/2}
```

up to relative error tending to zero. The mesh is 2/√s and this density integrates to one, so compact approximation proves convergence on the half line. Consequently A/√n and C/A converge jointly to σR and an independent uniform variable on (0,1). In particular the probability of no emission tends to zero.

## Resolve the end of a pulse

As the remaining number of photons falls from C to one the rates are γi(A−i). This follows by applying the jump operator to successive magnetic levels. The no-jump evolution of each level is scalar, giving independent exponential waiting times. With independent rate-one exponentials Eᵢ, conditional on A and C,

```math
\gamma A T=\sum_{i=1}^C E_i\left(\frac1i+\frac1{A-i}\right).
```

The first sum has the law of the maximum of C independent rate-one exponentials, by the spacings of exponential order statistics. Subtract ln C and its distribution function tends to exp(−exp(−x)). The second sum has mean ln(A/(A−C)) + O(1/(A−C)) by integral comparison, and variance O(1/(A−C)). Independence between sums is unnecessary. For C/A bounded away from either endpoint and A growing, this proves

```math
\gamma A T-\ln\frac{CA}{A-C}\ \Rightarrow\ \mathrm{Gumbel}.
```

The estimates are uniform on those interior windows. One may give the centered variable any finite value for C = 0. The excluded probability becomes arbitrarily small as the windows expand, and the same limiting fluctuation is independent of the two limiting spin and count variables by conditioning. The centering equals half ln n plus a tight remainder, proving the first limit. A deterministic replacement of A by its mean would erase the leading randomness. This analysis assumes a single undriven common channel and ideal detection.

## Check the example

Run `python3 verification/check_last_photon.py` from the repository root using Python 3.10 or later. The test sums exact angular momentum multiplicities, checks the four-atom conditional mean and compares the two formulas for mean extinction time on every active ladder through size 24. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.

[Overview](../README.md) · [Worked example](../learning/README.md#last-photon) · [Code](../verification/check_last_photon.py)
