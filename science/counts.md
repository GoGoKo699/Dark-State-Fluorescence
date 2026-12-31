# The exact count distribution after loss

[Model and result](README.md) · [Learning map](../learning/README.md)

Use the convention that the excited state has magnetic number $`+1/2`$. At excitation
$`m`$ the dark space consists precisely of magnetic bottom vectors of spin $`j=n/2-m`$.
Its multiplicity space is an irreducible representation of the permutation group by
Schur–Weyl duality. Every subset-averaged count effect commutes with all permutations, so
it is scalar on this space. It suffices to calculate using $`m`$ two-atom singlets and
$`n-2m`$ individual ground states.

Draw the discarded set. Let $`s`$ be the number of singlets cut exactly once and $`u`$
the number of surviving individual ground states. Uncut singlets have spin zero and
factor out. The remaining $`r=s+u`$ spins have $`s`$ maximally mixed sites and $`u`$
ground sites. Draw $`v\sim\mathrm{Bin}(s,1/2)`$. Every active basis string with
$`v`$ excitations has the same spin distribution, since spin projectors commute with
permutations. In that weight space the spin $`r/2-h`$ projector has rank
$`\binom rh-\binom r{h-1}`$ for $`0\le h\le\min(v,r-v)`$. This follows by subtracting
consecutive magnetic subspace dimensions, each allowed spin contributing one vector per
copy. The diagonal probability is the rank divided by $`\binom rv`$.

A spin $`J`$ at magnetic number $`M`$ emits exactly $`J+M`$ photons before reaching its
bottom, since every remaining positive ladder rate is $`\gamma(J+M)(J-M+1)`$. The final
states for different spin sectors are orthogonal. Here $`C=v-h`$. Summing the ranks gives
the exact conditional tail for nonnegative integer $`c`$,

```math
\Pr(C\ge c\mid s,u,v)=
\begin{cases}
1 & c\le 2v-r,\\
\binom r{v-c}/\binom rv & 2v-r\lt c\le v,\\
0 & c>v.
\end{cases}
```

In particular $`c=0`$ always gives one. The first branch is essential when the surviving
excitations exceed half of the active sites. A uniform subset, a binomial draw and this
scalar formula suffice for an exact simulation.

---

Previous · [Model and result](README.md)

Next · [From a geometric tail to a half-normal law](crossover.md)
