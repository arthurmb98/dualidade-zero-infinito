"""Sweep chain sizes, keep the closest duality, train the network, write results."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from dualidade.duality import KNOWN_CRITICAL_FIELD, DualityReport, choose_best, scan
from dualidade.hamiltonian import pinned_ground_state
from dualidade.model import search
from dualidade.observables import measure, spin_up_probabilities

ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "results"
SIZES = (6, 8, 10, 12)


def _round(value: float) -> float:
    return float(round(value, 6))


def _curve(report: DualityReport) -> list[dict[str, float]]:
    cleaned = []
    for row in report.curve:
        cleaned.append({key: _round(float(value)) for key, value in row.items()})
    return cleaned


def _frames(fields: np.ndarray) -> list[dict[str, object]]:
    """Pinned spins for the drawing, research numbers from the symmetric ground state."""
    frames = []
    for field in fields:
        pinned = pinned_ground_state(8, float(field))
        reading = measure(8, float(field))
        frames.append(
            {
                "field": _round(float(field)),
                "p_up": [_round(probability) for probability in spin_up_probabilities(pinned, 8)],
                "gap": _round(reading["gap"]),
                "xi": _round(reading["xi"]),
                "entropy": _round(reading["entropy"]),
                "magnetization_x": _round(reading["magnetization_x"]),
            }
        )
    return frames


def _figure(reports: list[DualityReport], best: DualityReport, path: Path) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    figure, axes = plt.subplots(1, 2, figsize=(9.2, 3.8), constrained_layout=True)
    for report in reports:
        fields = [row["field"] for row in report.curve]
        axes[0].plot(fields, [row["gap"] for row in report.curve], label=f"N = {report.n}")
        axes[1].plot(fields, [row["xi"] for row in report.curve], label=f"N = {report.n}")
    for axis, title in zip(axes, ("Gap no setor par", "Alcance da correlação"), strict=True):
        axis.axvline(KNOWN_CRITICAL_FIELD, color="#8a8175", linewidth=0.8, linestyle="--")
        axis.set_xlabel("campo h/J")
        axis.set_title(title)
        axis.legend(frameon=False, fontsize=8)
    axes[0].set_ylabel("energia")
    axes[1].set_ylabel("comprimento")
    figure.suptitle(f"Melhor cadeia: N = {best.n}", fontsize=11)
    figure.savefig(path, dpi=140)
    plt.close(figure)


def run(results_dir: Path = RESULTS) -> dict[str, object]:
    results_dir.mkdir(parents=True, exist_ok=True)
    fields = np.linspace(0.2, 2.2, 81)
    reports = [scan(n, fields) for n in SIZES]
    best = choose_best(reports)
    learned = search([report.curve for report in reports])
    display_fields = np.linspace(0.2, 2.2, 25)
    summary: dict[str, object] = {
        "seed": 42,
        "coupling": 1.0,
        "known_critical_field": KNOWN_CRITICAL_FIELD,
        "sizes": [
            {
                "n": report.n,
                "h_gap": _round(report.h_gap),
                "h_xi": _round(report.h_xi),
                "h_entropy_slope": _round(report.h_entropy_slope),
                "face_distance": _round(report.face_distance),
                "distance_to_known": _round(report.distance_to_known),
                "curve": _curve(report),
            }
            for report in reports
        ],
        "best": {
            "n": best.n,
            "h_gap": _round(best.h_gap),
            "h_xi": _round(best.h_xi),
            "h_entropy_slope": _round(best.h_entropy_slope),
            "face_distance": _round(best.face_distance),
            "distance_to_known": _round(best.distance_to_known),
        },
        "model": learned,
        "frames": _frames(display_fields),
    }
    (results_dir / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    _figure(reports, best, results_dir / "faces.png")
    return summary


def main() -> None:
    summary = run()
    best = summary["best"]
    learned = summary["model"]
    assert isinstance(best, dict)
    assert isinstance(learned, dict)
    print(
        f"best N={best['n']} h_gap={best['h_gap']} h_xi={best['h_xi']} "
        f"distance={best['distance_to_known']}"
    )
    print(
        f"network mae={learned['mae_field']:.4f} baseline={learned['baseline_mae_field']:.4f} "
        f"beats={learned['beats_baseline']}"
    )


if __name__ == "__main__":
    main()
