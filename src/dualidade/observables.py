"""Gap, correlations, correlation length, and half-chain entanglement."""

from __future__ import annotations

import numpy as np

from dualidade.hamiltonian import GroundState, ground_state


def zz_correlation(state: np.ndarray, n: int) -> np.ndarray:
    """C(r) = <Z_0 Z_r> for r = 0 ... n/2. Bit 0 means spin +1."""
    probabilities = np.abs(state) ** 2
    distances = n // 2
    correlations = np.empty(distances + 1, dtype=float)
    for distance in range(distances + 1):
        total = 0.0
        bit = 1 << distance
        for basis, probability in enumerate(probabilities):
            left = 1.0 if (basis & 1) == 0 else -1.0
            right = 1.0 if (basis & bit) == 0 else -1.0
            total += left * right * probability
        correlations[distance] = total
    return correlations


def transverse_magnetization(state: np.ndarray, n: int) -> float:
    """<X_0> of a real state vector. Bit 0 of the basis index is site 0."""
    if state.size != 1 << n:
        raise ValueError("state size does not match n")
    even = state[0::2]
    odd = state[1::2]
    return float(2.0 * np.dot(even, odd))


def correlation_length(correlations: np.ndarray, n: int) -> float:
    """Second-moment length of C(r) minus its value at the far side of the ring.

    Subtracting the far-point value removes the long-range plateau. What remains
    is the decaying piece, whose length grows as the critical point is approached.
    """
    if n < 4 or len(correlations) != n // 2 + 1:
        return 0.0
    plateau = float(correlations[-1])
    full = np.empty(n, dtype=float)
    half = n // 2
    for distance in range(n):
        folded = distance if distance <= half else n - distance
        full[distance] = float(correlations[folded]) - plateau
    full[half] = 0.0
    wave = 2.0 * np.pi / n
    angles = np.arange(n)
    structure_zero = float(np.sum(full))
    structure_min = float(np.sum(full * np.cos(wave * angles)))
    if structure_min <= 1e-12 or structure_zero <= structure_min:
        return 0.0
    length = np.sqrt(structure_zero / structure_min - 1.0) / (2.0 * np.sin(np.pi / n))
    return float(length)


def half_chain_entropy(state: np.ndarray, n: int) -> float:
    """Von Neumann entropy, in bits, of the first n/2 sites."""
    if n % 2 != 0:
        raise ValueError("half-chain entropy expects an even number of sites")
    kept = n // 2
    traced = n - kept
    amplitudes = state.reshape((1 << traced, 1 << kept))
    rho = amplitudes.T @ amplitudes
    eigenvalues = np.linalg.eigvalsh(rho)
    eigenvalues = eigenvalues[eigenvalues > 1e-12]
    return float(-np.sum(eigenvalues * np.log2(eigenvalues)))


def spin_up_probabilities(state: np.ndarray, n: int) -> list[float]:
    """Probability that each site has Z = +1. Bit 0 is spin up."""
    probabilities = np.abs(state) ** 2
    ups: list[float] = []
    for site in range(n):
        bit = 1 << site
        ups.append(float(sum(p for s, p in enumerate(probabilities) if (s & bit) == 0)))
    return ups


def measure(n: int, field: float, coupling: float = 1.0) -> dict[str, float]:
    """Observables of the even ground state at one field."""
    solved: GroundState = ground_state(n, field, coupling)
    correlations = zz_correlation(solved.state, n)
    return {
        "field": float(field),
        "energy": solved.energy,
        "gap": solved.gap,
        "xi": correlation_length(correlations, n),
        "entropy": half_chain_entropy(solved.state, n),
        "correlation_near": float(correlations[1]),
        "correlation_r2": float(correlations[min(2, len(correlations) - 1)]),
        "correlation_r3": float(correlations[min(3, len(correlations) - 1)]),
        "correlation_end": float(correlations[-1]),
        "magnetization_x": transverse_magnetization(solved.state, n),
    }
