"""HTTP API for the curves, the three cases, and a short live chain."""

from __future__ import annotations

import json
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, model_validator

from dualidade.cases import case_texts
from dualidade.hamiltonian import pinned_ground_state
from dualidade.observables import measure, spin_up_probabilities

ROOT = Path(__file__).resolve().parents[2]
SUMMARY_PATH = ROOT / "results" / "summary.json"


class SimulateRequest(BaseModel):
    field: float = Field(ge=0.0, le=4.0)
    n: int = Field(default=8, ge=4, le=10)

    @model_validator(mode="after")
    def even_length(self) -> SimulateRequest:
        if self.n % 2 != 0:
            raise ValueError("n must be even")
        return self


def _summary() -> dict[str, object]:
    if not SUMMARY_PATH.exists():
        raise HTTPException(status_code=404, detail="results/summary.json is missing")
    loaded = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))
    if not isinstance(loaded, dict):
        raise HTTPException(status_code=500, detail="summary has an unexpected shape")
    return loaded


def create_app() -> FastAPI:
    app = FastAPI(title="Dualidade zero e infinito", version="0.1.0")
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://127.0.0.1:5173", "http://localhost:5173"],
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/api/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/api/summary")
    def summary() -> dict[str, object]:
        return _summary()

    @app.get("/api/cases")
    def cases() -> list[dict[str, str]]:
        best = _summary().get("best")
        if not isinstance(best, dict):
            raise HTTPException(status_code=500, detail="best result is missing")
        return case_texts(int(best["n"]), float(best["h_gap"]), float(best["h_xi"]))

    @app.post("/api/simulate")
    def simulate(body: SimulateRequest) -> dict[str, object]:
        pinned = pinned_ground_state(body.n, body.field)
        reading = measure(body.n, body.field)
        return {
            "field": body.field,
            "n": body.n,
            "p_up": spin_up_probabilities(pinned, body.n),
            "gap": reading["gap"],
            "xi": reading["xi"],
            "entropy": reading["entropy"],
            "magnetization_x": reading["magnetization_x"],
            "display": "pinned",
        }

    return app


app = create_app()


def main() -> None:
    import uvicorn

    uvicorn.run("dualidade.api:app", host="127.0.0.1", port=8000, reload=False)


if __name__ == "__main__":
    main()
