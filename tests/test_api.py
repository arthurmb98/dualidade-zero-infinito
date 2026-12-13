"""The API serves the finished run and a short chain."""

from fastapi.testclient import TestClient

from dualidade.api import create_app


def test_health_summary_cases_and_simulation():
    client = TestClient(create_app())
    assert client.get("/api/health").json()["status"] == "ok"

    summary = client.get("/api/summary")
    assert summary.status_code == 200
    best = summary.json()["best"]
    assert best["n"] in (6, 8, 10, 12)
    assert abs(best["h_gap"] - 1.0) < 0.15

    cases = client.get("/api/cases").json()
    assert [item["id"] for item in cases] == ["ordenado", "critico", "desordenado"]

    simulated = client.post("/api/simulate", json={"field": 1.0, "n": 8})
    assert simulated.status_code == 200
    body = simulated.json()
    assert len(body["p_up"]) == 8
    assert body["gap"] > 0

    rejected = client.post("/api/simulate", json={"field": 1.0, "n": 7})
    assert rejected.status_code == 422
