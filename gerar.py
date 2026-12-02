"""Reconstrói a base fictícia com a biblioteca padrão."""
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


def distribuir_por_curso(linhas):
    """A faixa considera as horas de curso nos 12 meses anteriores ao mês observado."""
    rng = random.Random(77)
    faixas = ["0 a 7 h", "8 a 15 h", "16 h ou mais"]
    for linha in linhas:
        total = linha["horas"]
        primeira = round(total * rng.uniform(0.26, 0.36))
        segunda = round(total * rng.uniform(0.30, 0.40))
        horas = [primeira, segunda, total - primeira - segunda]
        # Hipótese da simulação: menor frequência esperada nas faixas com mais curso.
        pesos = [h * fator for h, fator in zip(horas, [1.6, 1.0, 0.55])]
        eventos = rng.choices(range(3), weights=pesos, k=linha["acidentes"])
        dias = [0, 0, 0]
        for _ in range(linha["dias_perdidos"]):
            dias[rng.choice(eventos)] += 1
        for i, faixa in enumerate(faixas):
            yield dict(linha, faixa_curso=faixa, horas=horas[i],
                       acidentes=eventos.count(i), dias_perdidos=dias[i])


def atualizar_modelo(dados):
    caminho = PASTA / "Seguranca.SemanticModel" / "model.bim"
    modelo = json.loads(caminho.read_text(encoding="utf-8"))
    tabela = modelo["model"]["tables"][0]
    registros = []
    for linha in dados:
        ano, mes, _ = linha["mes"].split("-")
        valores = [ano, mes, linha["setor"], linha["horas"], linha["acidentes"],
                   linha["dias_perdidos"], linha["faixa_curso"]]
        literais = [json.dumps(valor, ensure_ascii=False) for valor in valores]
        registros.append("{" + ", ".join(literais) + "}")
    tabela["partitions"][0]["source"]["expression"] = [
        "#table(type table [Ano=text, Mês=text, Setor=text, Horas=Int64.Type, "
        "Ocorrências=Int64.Type, Dias=Int64.Type, Faixa=text], {",
        ",\n".join(registros), "})",
    ]
    caminho.write_text(json.dumps(modelo, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    dados = list(distribuir_por_curso(gerar()))
    with (PASTA / "seguranca.csv").open("w", newline="", encoding="utf-8") as arquivo:
        writer = csv.DictWriter(arquivo, fieldnames=list(dados[0]))
        writer.writeheader()
        writer.writerows(dados)
    atualizar_modelo(dados)
