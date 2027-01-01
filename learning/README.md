# Learning map

How much light escapes a dark ensemble when some atoms disappear?

The first 12 questions build the angular momentum and counting model. The remaining 18
connect random erasure, asymptotic statistics and the information available in the whole
field.

## Guided reading

Tobias Brandes,
[Coherent and Collective Quantum Optical Effects in Mesoscopic Systems](https://arxiv.org/pdf/cond-mat/0409771v2#page=60)
(2004), Section 3.1.1, especially the spin ladder on pp. 60–62.

Section 3.1.1 explains how a collective photon transition preserves total spin j and
lowers the magnetic number by one. Here J and M denote the corresponding spin and
magnetic number of the survivors, while m counts the original excitations. Following the
ladder to its lower endpoint gives J + M photons. The extra step is to identify the
survivor spin distribution after atoms have been removed from an arbitrary state in the
initial dark subspace.

[Read the model and example](../science/README.md) ·
[Find the sources](../references/README.md)

## Background

### M01 · What makes an ensemble dark?

Identify the kernel of the collective lowering operator as the states with no allowed
radiative descent.

Start here · [Model and result](../science/README.md)

### M02 · How do excitations label a magnetic sector?

Convert the number of occupied sites to the magnetic number by subtracting half the site
count.

Builds on M01 · [The exact count distribution after loss](../science/counts.md)

### M03 · What remains fixed on a collective ladder?

Keep the spin label while decreasing the magnetic number at every emission.

Builds on M02 · [The exact count distribution after loss](../science/counts.md)

### M04 · How many photons does a ladder emit?

Count the integer steps from the starting number to the bottom, retaining the exact jump
rates.

Builds on M03 · [The exact count distribution after loss](../science/counts.md)

### M05 · How can two atoms hold one excitation in darkness?

Apply the sum of lowering operators to a singlet and track the cancellation.

Builds on M01, M03 · [The exact count distribution after loss](../science/counts.md)

### M06 · What changes when one partner disappears?

Trace one half of a singlet and recognize its survivor as maximally mixed.

Builds on M05 · [The exact count distribution after loss](../science/counts.md)

### M07 · Why can states with the same spin differ?

Separate the angular momentum representation from the multiplicity that labels equivalent
copies.

Builds on M03, M05 · [The exact count distribution after loss](../science/counts.md)

### M08 · How does permutation symmetry act on multiplicities?

Use the irreducible permutation action at fixed spin and the bottom magnetic number.

Builds on M07 · [The exact count distribution after loss](../science/counts.md)

### M09 · How many copies of a given spin occur?

Subtract neighboring magnetic-sector dimensions to isolate the number of ladders starting
there.

Builds on M07 · [The exact count distribution after loss](../science/counts.md)

### M10 · Why can computational basis inputs share a spin law?

Use equal diagonals of permutation-invariant spin projectors on a fixed-weight slice.

Builds on M09 · [The exact count distribution after loss](../science/counts.md)

### M11 · Which photons count after atom loss?

Separate the initial removal of atoms from all later emissions into the common channel.

Builds on M04, M06 · [Model and result](../science/README.md)

### M12 · What must an averaged law preserve?

Identify the fixed excitation number and erased subset size as the remaining data in a
symmetric count experiment.

Builds on M08, M10, M11 · [Model and result](../science/README.md)

## Developing the result

### M13 · Why does averaging remove dependence on the initial dark vector?

Show that each averaged effect is scalar on the dark multiplicity space.

Builds on M08, M12 · [The exact count distribution after loss](../science/counts.md)

### M14 · Which dark input makes the count easy?

Choose a product of singlets and ground states with the prescribed excitation number.

Builds on M05, M13 · [The exact count distribution after loss](../science/counts.md)

### M15 · How many sites can still radiate?

Remove intact singlets from the calculation and count split pairs and surviving
individual atoms.

Builds on M06, M14 · [The exact count distribution after loss](../science/counts.md)

### M16 · How is the surviving excitation number sampled?

Draw a fair binomial count on the split pairs even when additional ground spins are
present.

Builds on M10, M15 · [The exact count distribution after loss](../science/counts.md)

### M17 · How does spin multiplicity become a photon distribution?

Divide each ladder multiplicity by the fixed magnetic-sector dimension and express the
count through the ladder label.

Builds on M04, M09, M16 · [The exact count distribution after loss](../science/counts.md)

### M18 · Why is some emission compulsory?

For a positive magnetic number even the smallest admissible spin has a positive distance
to its bottom.

Builds on M17 · [The exact count distribution after loss](../science/counts.md)

### M19 · What gives the finite binomial tail ratio?

Telescope consecutive multiplicity differences and check both branches at the compulsory
count.

Builds on M17, M18 · [The exact count distribution after loss](../science/counts.md)

### M20 · What happens for two lost atoms out of four?

Recover the three possible photon counts by separating two broken pairs from one intact
pair.

Builds on M13, M19 · [Model and result](../science/README.md)

### M21 · How do the split-pair numbers concentrate?

Compute the probability of cutting a given pair and bound variance by bounded changes
under a transposition.

Builds on M15 · [From a geometric tail to a half-normal law](../science/crossover.md)

### M22 · Why is the count geometric at fixed subcritical filling?

Take a fixed number of factors from the ratio as the individual ground population remains
extensive.

Builds on M16, M19, M21 ·
[From a geometric tail to a half-normal law](../science/crossover.md)

### M23 · Which fluctuation competes with a small filling deficit?

Compare the surviving individual ground count to the typical square-root fluctuation of
the split spins.

Builds on M21 · [From a geometric tail to a half-normal law](../science/crossover.md)

### M24 · How do both branches persist in the critical window?

Apply Stirling’s formula at moving weights and retain the probability-one branch in the
Gaussian limit.

Builds on M19, M23 ·
[From a geometric tail to a half-normal law](../science/crossover.md)

### M25 · How is the two-tail formula obtained?

Complete the square on the nonsaturated part and add the probability of compulsory
emission.

Builds on M24 · [From a geometric tail to a half-normal law](../science/crossover.md)

### M26 · What singles out a half-normal law?

Set the scaled deficit to zero and combine the two equal tails.

Builds on M25 · [From a geometric tail to a half-normal law](../science/crossover.md)

### M27 · What field information survives beyond a count?

Separate temporal waveforms by initial ladder and explain why the discarded atoms and
final spins erase cross terms.

Builds on M03, M11 ·
[When even the radiation field forgets the encoded state](../science/radiation.md)

### M28 · How can one subspace handle all loss locations?

Concentrate the compressed ladder effects on a shared net and charge the number of
subsets in the union bound.

Builds on M13, M27 ·
[When even the radiation field forgets the encoded state](../science/radiation.md)

### M29 · Why is the bound valid with a quantum reference?

Convert operator norm errors to field-channel errors by trace duality and sum over ladder
outcomes.

Builds on M28 ·
[When even the radiation field forgets the encoded state](../science/radiation.md)

### M30 · Which conclusions apply to arbitrary dark inputs?

Separate the exact averaged law from the large-subspace guarantee for fixed loss
positions and retain the field-only restriction.

Builds on M22, M26, M29 · [Model and result](../science/README.md)

[Reproduce the checks](../verification/README.md) · [Project overview](../README.md)

<a name="last-photon"></a>

## When does the last photon arrive?

For a spin-one survivor at the top of its ladder, which decay rate sets the width of the last waiting time? Compare the result with a detector assuming two independent excited atoms.

**Solution.** The top and middle states both jump at rate 2γ. The total time has mean 1/γ. Independent atoms would wait at rates 2γ and γ, giving mean 3/(2γ). A count of two photons alone cannot select the timing model.

[Full argument](../science/last-photon.md) · [Check the calculation](../verification/check_last_photon.py)
