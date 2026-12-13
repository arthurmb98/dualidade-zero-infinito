# Dualidade zero e infinito

Programa computacional de Arthur Moura Barbosa.

No estado fundamental da cadeia de Ising com campo transverso, o gap que vai a zero e o alcance da correlação que vai ao infinito descrevem o mesmo ponto. A proposta está em `docs/proposta.html` e `docs/proposta.pdf`. O parecer fica em `docs/parecer.html` e `docs/parecer.pdf`. O artigo com os resultados e as referências está em `docs/artigo.html` e `docs/artigo.pdf`.

## Cálculo

```bash
python3 -m venv --system-site-packages .venv
.venv/bin/pip install -e ".[dev]"
.venv/bin/python -m pytest
.venv/bin/python -m dualidade.experiment
```

A busca usa cadeias de 6, 8, 10 e 12 sítios. Fica a que mais aproxima as duas faces de h/J = 1. A rede só substitui a regressão linear se errar menos no conjunto separado. Os números saem em `results/summary.json`.

## API e página

```bash
.venv/bin/python -m dualidade.api
cd web && npm install && npm run dev
```

A API fica em `http://127.0.0.1:8000`. A página, em `http://127.0.0.1:5173`, consome `/api/summary`, `/api/cases` e `/api/simulate`.

O desenho da cadeia usa um campo longitudinal fraco para uma das faces ordenadas ficar visível. Gap e alcance continuam os do estado simétrico.
