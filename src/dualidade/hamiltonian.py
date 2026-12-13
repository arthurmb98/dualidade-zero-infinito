"""Even-parity transverse-field Ising chain on a ring."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh

_REP_CACHE: dict[int, tuple[np.ndarray, dict[int, int]]] = {}


def representatives(n: int) -> tuple[np.ndarray, dict[int, int]]:
    """Bit strings smaller than their global spin flip. One per even state."""
    cached = _REP_CACHE.get(n)
    if cached is not None:
        return cached
    mask = (1 << n) - 1
    reps = np.array([s for s in range(1 << n) if s < (s ^ mask)], dtype=np.int64)
    index = {int(s): i for i, s in enumerate(reps.tolist())}
    cached = (reps, index)
    _REP_CACHE[n] = cached
    return cached


def _zz_energy(state: int, n: int, coupling: float) -> float:
    energy = 0.0
    for site in range(n):
        left = 1.0 if ((state >> site) & 1) == 0 else -1.0
        right = 1.0 if ((state >> ((site + 1) % n)) & 1) == 0 else -1.0
        energy -= coupling * left * right
    return energy


def even_hamiltonian(n: int, field: float, coupling: float = 1.0) -> sparse.csr_matrix:
    """H = -J sum Z_i Z_{i+1} - h sum X_i, restricted to the even sector."""
    if n < 2:
        raise ValueError("n must be at least 2")
    reps, index = representatives(n)
    mask = (1 << n) - 1
    dim = len(reps)
    rows: list[int] = []
    cols: list[int] = []
    data: list[float] = []
    for row, state in enumerate(reps.tolist()):
        rows.append(row)
        cols.append(row)
        data.append(_zz_energy(state, n, coupling))
        for site in range(n):
            flipped = state ^ (1 << site)
            representative = flipped if flipped < (flipped ^ mask) else flipped ^ mask
            rows.append(row)
            cols.append(index[representative])
            data.append(-field)
    return sparse.csr_matrix((data, (rows, cols)), shape=(dim, dim))


def expand_even_state(coefficients: np.ndarray, n: int) -> np.ndarray:
    """Lift an even-sector vector to the full 2^n basis."""
    reps, _ = representatives(n)
    mask = (1 << n) - 1
    state = np.zeros(1 << n, dtype=float)
    scale = 1.0 / np.sqrt(2.0)
    for amplitude, representative in zip(coefficients, reps.tolist(), strict=True):
        state[representative] = amplitude * scale
        state[representative ^ mask] = amplitude * scale
    return state


@dataclass(frozen=True)
class GroundState:
    energy: float
    gap: float
    state: np.ndarray


def _lowest_pair(matrix: sparse.csr_matrix) -> tuple[np.ndarray, np.ndarray]:
    dim = matrix.shape[0]
    if dim <= 1024:
        values, vectors = np.linalg.eigh(matrix.toarray())
        return values[:2], vectors[:, :2]
    values, vectors = eigsh(matrix, k=2, which="SA", tol=1e-8)
    order = np.argsort(values)
    return values[order], vectors[:, order]


def ground_state(n: int, field: float, coupling: float = 1.0) -> GroundState:
    """Lowest even eigenpair. The gap is inside the even sector."""
    matrix = even_hamiltonian(n, field, coupling)
    values, vectors = _lowest_pair(matrix)
    ground = np.real(vectors[:, 0])
    norm = np.linalg.norm(ground)
    ground = ground / norm
    return GroundState(
        energy=float(values[0]),
        gap=float(values[1] - values[0]),
        state=expand_even_state(ground, n),
    )


def pinned_ground_state(
    n: int,
    field: float,
    coupling: float = 1.0,
    pin: float = 0.05,
) -> np.ndarray:
    """Full-space ground state with a weak longitudinal field, for display."""
    if n > 10:
        raise ValueError("pinned display is limited to 10 sites")
    dim = 1 << n
    diagonal = np.zeros(dim)
    for state in range(dim):
        energy = 0.0
        for site in range(n):
            spin = 1.0 if ((state >> site) & 1) == 0 else -1.0
            neighbor = 1.0 if ((state >> ((site + 1) % n)) & 1) == 0 else -1.0
            energy -= coupling * spin * neighbor
            energy -= pin * spin
        diagonal[state] = energy
    rows = list(range(dim))
    cols = list(range(dim))
    data = diagonal.tolist()
    for state in range(dim):
        for site in range(n):
            flipped = state ^ (1 << site)
            if flipped > state:
                rows.extend((state, flipped))
                cols.extend((flipped, state))
                data.extend((-field, -field))
    matrix = sparse.csr_matrix((data, (rows, cols)), shape=(dim, dim))
    _, vectors = _lowest_pair(matrix)
    ground = np.real(vectors[:, 0])
    return ground / np.linalg.norm(ground)
