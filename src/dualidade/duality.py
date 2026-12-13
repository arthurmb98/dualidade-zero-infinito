"""Where the closing gap and the growing range sit on the field axis."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from dualidade.observables import measure

KNOWN_CRITICAL_FIELD = 1.0


@dataclass(frozen=True)
class DualityReport:
    n: int
    h_gap: float
    h_xi: float
    h_entropy_slope: float
    face_distance: float
    distance_to_known: float
    curve: list[dict[str, float]]

    def as_dict(self) -> dict[str, object]:
        return {
            "n": self.n,
            "h_gap": self.h_gap,
            "h_xi": self.h_xi,
            "h_entropy_slope": self.h_entropy_slope,
            "face_distance": self.face_distance,
            "distance_to_known": self.distance_to_known,
            "curve": self.curve,
        }


def _field_of_extreme(curve: list[dict[str, float]], key: str, *, minimum: bool) -> float:
    pick = min if minimum else max
    return float(pick(curve, key=lambda row: row[key])["field"])


def _steepest_entropy_field(curve: list[dict[str, float]]) -> float:
    if len(curve) < 2:
        return float(curve[0]["field"])
    best_field = float(curve[0]["field"])
    best_slope = -1.0
    for left, right in zip(curve, curve[1:], strict=False):
        delta_h = right["field"] - left["field"]
        if delta_h == 0:
            continue
        slope = abs(right["entropy"] - left["entropy"]) / delta_h
        if slope > best_slope:
            best_slope = slope
            best_field = float(0.5 * (left["field"] + right["field"]))
    return best_field


def scan(n: int, fields: np.ndarray, coupling: float = 1.0) -> DualityReport:
    """Sweep the field and locate the two faces of the critical point."""
    curve = [measure(n, float(field), coupling) for field in fields]
    h_gap = _field_of_extreme(curve, "gap", minimum=True)
    h_xi = _field_of_extreme(curve, "xi", minimum=False)
    h_entropy = _steepest_entropy_field(curve)
    face_distance = abs(h_gap - h_xi)
    distance_to_known = abs(h_gap - KNOWN_CRITICAL_FIELD) + abs(h_xi - KNOWN_CRITICAL_FIELD)
    return DualityReport(
        n=n,
        h_gap=h_gap,
        h_xi=h_xi,
        h_entropy_slope=h_entropy,
        face_distance=face_distance,
        distance_to_known=distance_to_known,
        curve=curve,
    )


def choose_best(reports: list[DualityReport]) -> DualityReport:
    """Prefer the chain whose two faces sit closest to the known critical field."""
    return min(
        reports,
        key=lambda report: (report.distance_to_known, report.face_distance, report.n),
    )
