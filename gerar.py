"""Reconstrói a base fictícia e o painel offline com a biblioteca padrão."""
import csv
import json
import math
import random
from pathlib import Path

PASTA = Path(__file__).resolve().parent
SETORES = [
    ("Montagem", 33000, 48),
    ("Expedição", 25500, 35),
    ("Manutenção", 14500, 54),
    ("Administrativo", 9800, 10),
]


def poisson(media, rng):
    produto = 1.0
    contagem = 0
    while produto > math.exp(-media):
        produto *= rng.random()
        contagem += 1
    return contagem - 1


def gerar():
    rng = random.Random(42)
    linhas = []
    for ano in (2024, 2025):
        for mes in range(1, 13):
            for setor, carga, taxa in SETORES:
                horas = round(carga * rng.uniform(0.88, 1.12) * (1.08 if ano == 2025 else 1))
                media = horas * taxa / 1_000_000 * (0.72 if ano == 2025 else 1)
                acidentes = poisson(media, rng)
                dias = sum(rng.randint(1, 12) for _ in range(acidentes) if rng.random() < 0.38)
                linhas.append(dict(mes=f"{ano}-{mes:02}-01", setor=setor, horas=horas,
                                   acidentes=acidentes, dias_perdidos=dias))
    return linhas


if __name__ == "__main__":
    dados = gerar()
    with (PASTA / "seguranca.csv").open("w", newline="", encoding="utf-8") as arquivo:
        writer = csv.DictWriter(arquivo, fieldnames=list(dados[0]))
        writer.writeheader()
        writer.writerows(dados)
    modelo = (PASTA / "painel.html.in").read_text(encoding="utf-8")
    (PASTA / "index.html").write_text(modelo.replace("__BASE__", json.dumps(dados)), encoding="utf-8")
