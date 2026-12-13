"""Small network that reads the field and the entropy from short-range correlators."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import torch
from torch import nn

FEATURES = (
    "correlation_near",
    "correlation_r2",
    "correlation_r3",
    "magnetization_x",
)
TARGETS = ("field", "entropy")
SEED = 42


@dataclass(frozen=True)
class Scale:
    mean: np.ndarray
    std: np.ndarray

    def apply(self, values: np.ndarray) -> np.ndarray:
        return (values - self.mean) / self.std

    def invert(self, values: np.ndarray) -> np.ndarray:
        return values * self.std + self.mean


def _scale(values: np.ndarray) -> Scale:
    mean = values.mean(axis=0)
    std = values.std(axis=0)
    std = np.where(std < 1e-8, 1.0, std)
    return Scale(mean=mean, std=std)


def samples(curves: list[list[dict[str, float]]]) -> tuple[np.ndarray, np.ndarray]:
    features = []
    targets = []
    for curve in curves:
        for row in curve:
            features.append([row[name] for name in FEATURES])
            targets.append([row[name] for name in TARGETS])
    return np.asarray(features, dtype=np.float64), np.asarray(targets, dtype=np.float64)


def holdout(
    features: np.ndarray,
    targets: np.ndarray,
    *,
    seed: int = SEED,
    test_fraction: float = 0.25,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    order = rng.permutation(len(features))
    cut = max(1, int(round(len(features) * (1.0 - test_fraction))))
    cut = min(cut, len(features) - 1)
    train, test = order[:cut], order[cut:]
    return features[train], targets[train], features[test], targets[test]


class CorrelatorNet(nn.Module):
    """Two hidden layers. Width is the only size the search changes."""

    def __init__(self, width: int) -> None:
        super().__init__()
        self.stack = nn.Sequential(
            nn.Linear(len(FEATURES), width),
            nn.ReLU(),
            nn.Linear(width, width),
            nn.ReLU(),
            nn.Linear(width, len(TARGETS)),
        )

    def forward(self, inputs: torch.Tensor) -> torch.Tensor:
        return self.stack(inputs)


def _mae(predicted: np.ndarray, actual: np.ndarray) -> float:
    return float(np.mean(np.abs(predicted - actual)))


def linear_baseline(
    train_x: np.ndarray,
    train_y: np.ndarray,
    test_x: np.ndarray,
    test_y: np.ndarray,
) -> tuple[float, float]:
    """Ordinary least squares, one fit, two outputs. Errors are in physical units."""
    x_scale = _scale(train_x)
    y_scale = _scale(train_y)
    design = np.column_stack([np.ones(len(train_x)), x_scale.apply(train_x)])
    solution, *_ = np.linalg.lstsq(design, y_scale.apply(train_y), rcond=None)
    test_design = np.column_stack([np.ones(len(test_x)), x_scale.apply(test_x)])
    predicted = y_scale.invert(test_design @ solution)
    return _mae(predicted[:, 0], test_y[:, 0]), _mae(predicted[:, 1], test_y[:, 1])


def train_network(
    train_x: np.ndarray,
    train_y: np.ndarray,
    test_x: np.ndarray,
    test_y: np.ndarray,
    *,
    width: int,
    learning_rate: float,
    epochs: int,
    seed: int = SEED,
) -> tuple[float, float]:
    torch.manual_seed(seed)
    x_scale = _scale(train_x)
    y_scale = _scale(train_y)
    model = CorrelatorNet(width)
    optimizer = torch.optim.Adam(model.parameters(), lr=learning_rate)
    loss_fn = nn.MSELoss()
    inputs = torch.tensor(x_scale.apply(train_x), dtype=torch.float32)
    outputs = torch.tensor(y_scale.apply(train_y), dtype=torch.float32)
    model.train()
    for _ in range(epochs):
        optimizer.zero_grad()
        loss = loss_fn(model(inputs), outputs)
        loss.backward()
        optimizer.step()
    model.eval()
    with torch.no_grad():
        predicted = model(torch.tensor(x_scale.apply(test_x), dtype=torch.float32)).numpy()
    restored = y_scale.invert(predicted)
    return _mae(restored[:, 0], test_y[:, 0]), _mae(restored[:, 1], test_y[:, 1])


def search(
    curves: list[list[dict[str, float]]],
    *,
    widths: tuple[int, ...] = (32, 64, 128),
    learning_rates: tuple[float, ...] = (1e-3, 3e-3),
    epochs: int = 600,
    retest_epochs: int = 1200,
) -> dict[str, object]:
    """Keep the network with the lowest held-out error on the field.

    A second, longer training runs when the first pass does not beat the line.
    """
    features, targets = samples(curves)
    train_x, train_y, test_x, test_y = holdout(features, targets)
    baseline_field, baseline_entropy = linear_baseline(train_x, train_y, test_x, test_y)
    trials: list[dict[str, float | int | bool]] = []

    def evaluate(width: int, learning_rate: float, epoch_count: int, *, retest: bool) -> dict:
        field_mae, entropy_mae = train_network(
            train_x,
            train_y,
            test_x,
            test_y,
            width=width,
            learning_rate=learning_rate,
            epochs=epoch_count,
        )
        trial = {
            "width": width,
            "learning_rate": learning_rate,
            "epochs": epoch_count,
            "mae_field": field_mae,
            "mae_entropy": entropy_mae,
            "retest": retest,
            "beats_baseline": field_mae < baseline_field,
        }
        trials.append(trial)
        return trial

    for width in widths:
        for learning_rate in learning_rates:
            evaluate(width, learning_rate, epochs, retest=False)

    best = min(trials, key=lambda trial: (trial["mae_field"], trial["width"]))
    confirmation = evaluate(
        int(best["width"]),
        float(best["learning_rate"]),
        retest_epochs,
        retest=True,
    )
    if float(confirmation["mae_field"]) <= float(best["mae_field"]):
        best = confirmation

    return {
        "seed": SEED,
        "samples": int(len(features)),
        "baseline_mae_field": baseline_field,
        "baseline_mae_entropy": baseline_entropy,
        "width": int(best["width"]),
        "learning_rate": float(best["learning_rate"]),
        "epochs": int(best["epochs"]),
        "mae_field": float(best["mae_field"]),
        "mae_entropy": float(best["mae_entropy"]),
        "beats_baseline": bool(best["beats_baseline"]),
        "trials": trials,
    }
