"""Compare the singlet formula to total-spin projections after every loss pattern."""
from itertools import combinations
from math import comb
import numpy as np


def formula(n, excitations, losses):
    tails = np.zeros(n + 1)
    for lost in combinations(range(n), losses):
        split = sum(
            (2 * j in lost) != (2 * j + 1 in lost)
            for j in range(excitations)
        )
        singles = sum(j not in lost for j in range(2 * excitations, n))
        active = split + singles
        for v in range(split + 1):
            weight = comb(split, v) / 2**split
            for count in range(v + 1):
                if count <= 2 * v - active:
                    probability = 1.0
                else:
                    probability = comb(active, v - count) / comb(active, v)
                tails[count] += weight * probability
    return tails / comb(n, losses)


def lowering(n):
    matrix = np.zeros((2**n, 2**n))
    for word in range(2**n):
        for site in range(n):
            if word >> site & 1:
                matrix[word ^ (1 << site), word] = 1
    return matrix


def dark_input(n, excitations, rng):
    cols = [i for i in range(2**n) if i.bit_count() == excitations]
    matrix = lowering(n)[:, cols]
    _, singular, vectors = np.linalg.svd(matrix, full_matrices=False)
    kernel = vectors[singular < 1e-8, :]
    coeff = rng.normal(size=len(kernel)) + 1j * rng.normal(size=len(kernel))
    psi = np.zeros(2**n, complex)
    psi[cols] = coeff @ kernel / np.linalg.norm(coeff)
    assert np.linalg.norm(matrix @ psi[cols]) < 1e-10
    return psi


def spin_tails(n, losses, psi):
    survivors = n - losses
    dim = 2**survivors
    ladder = lowering(survivors)
    magnetic = np.diag([i.bit_count() - survivors / 2 for i in range(dim)])
    casimir = ladder.T @ ladder + magnetic @ (magnetic - np.eye(dim))
    energies, vectors = np.linalg.eigh(casimir)
    spin = vectors @ np.diag(np.sqrt(energies + 0.25) - 0.5) @ vectors.T
    counts, basis = np.linalg.eigh(spin + magnetic)
    tails = np.zeros(n + 1)
    for lost in combinations(range(n), losses):
        order = [j for j in range(n) if j not in lost] + list(lost)
        block = psi.reshape([2] * n).transpose(order).reshape(dim, -1)
        probabilities = np.sum(abs(basis.T @ block) ** 2, axis=1)
        for c in range(n + 1):
            tails[c] += probabilities[counts > c - 0.5].sum()
    return tails / comb(n, losses)


def main():
    rng = np.random.default_rng(5320)
    for n, m, losses in [(4, 2, 2), (6, 3, 3), (7, 3, 2), (8, 4, 4)]:
        prediction = formula(n, m, losses)
        if n == 4:
            assert np.allclose(prediction[:3], [1, 1 / 3, 1 / 6])
        for _ in range(3):
            psi = dark_input(n, m, rng)
            observation = spin_tails(n, losses, psi)
            assert max(abs(observation - prediction)) < 1e-11
        print((n, m, losses), "count tails", prediction[:m + 1])


if __name__ == "__main__":
    main()
