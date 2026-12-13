"""The three regimes the page explains. Numbers are filled from a finished run."""

from __future__ import annotations


def _decimal(value: float) -> str:
    return f"{value:.3f}".replace(".", ",")


def case_texts(best_n: int, h_gap: float, h_xi: float) -> list[dict[str, str]]:
    gap = _decimal(h_gap)
    reach = _decimal(h_xi)
    return [
        {
            "id": "ordenado",
            "title": "Cadeia ordenada",
            "field": "h bem menor que 1",
            "body": (
                "Os vizinhos se seguram. A correlação entre pontas da cadeia continua alta: "
                "isso é ordem, uma constante, não um alcance infinito. A sobra que ainda decai "
                "é curta. O gap no setor par permanece aberto. No desenho, um campo longitudinal "
                "fraco escolhe uma das duas faces e os spins aparecem alinhados."
            ),
        },
        {
            "id": "critico",
            "title": "Ponto crítico",
            "field": (
                f"em torno de h = 1, nesta busca o gap mínimo ficou em {gap} "
                f"e o maior alcance em {reach}"
            ),
            "body": (
                f"Na cadeia de {best_n} sítios que melhor se aproximou do valor conhecido, "
                "as duas faces se encontram aqui. O gap é o menor da varredura. O alcance da "
                "parte que decai é o maior. Zero e infinito, no sentido deste cálculo, são esse "
                "mesmo lugar visto por duas medidas. A cadeia ainda é finita, então o infinito "
                "aparece como um alcance que cresce com o tamanho, não como um número sem fim."
            ),
        },
        {
            "id": "desordenado",
            "title": "Cadeia desordenada",
            "field": "h bem maior que 1",
            "body": (
                "O campo transversal manda mais que o vizinho. Cada spin responde a ele e a "
                "correlação ao longo da cadeia cai depressa. O alcance encolhe, o gap volta a "
                "abrir, a entropia da metade da cadeia desce. No desenho, a probabilidade de "
                "apontar para cima fica perto de um meio: o alinhamento agora é transversal, "
                "não longitudinal."
            ),
        },
    ]
