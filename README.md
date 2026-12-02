# Dashboard de RH · Segurança do trabalho

Uma queda na contagem de acidentes pode acompanhar uma redução nas horas trabalhadas. Este estudo compara os dois indicadores em quatro setores fictícios ao longo de 24 meses. O filtro de setor permite investigar se a tendência geral também aparece em cada área.

## Explorar o painel

Baixe o projeto e abra `index.html` no navegador. Selecione um setor para atualizar os cartões, o gráfico e a tabela mensal. O painel funciona offline. Para gerar novamente o HTML e o CSV, execute `python gerar.py` com Python 3.9 ou superior na pasta do projeto.

## Resultado da simulação

| Indicador | 2024 | 2025 |
| --- | ---: | ---: |
| Acidentes | 39 | 27 |
| Horas trabalhadas | 993.308 | 1.097.922 |
| Acidentes por milhão de horas | 39,3 | 24,6 |
| Dias perdidos | 117 | 67 |

Na simulação, as horas trabalhadas aumentaram e a frequência de acidentes caiu aproximadamente 37,4%. O gerador define uma frequência esperada menor para 2025. Essa diferença ilustra como interpretar o indicador e não mede a eficácia de uma intervenção real. Em setores com poucas horas, um único acidente pode provocar um pico mensal.

## Base e cálculo

`seguranca.csv` contém 96 registros sintéticos, um por setor e mês. A coluna `mes` usa o primeiro dia do mês como referência. `horas` é o total de horas trabalhadas; `acidentes` conta os eventos simulados; `dias_perdidos` soma os dias atribuídos aos eventos do mês. A simulação usa semente fixa e não requer dados individuais.

Para calcular a frequência em qualquer filtro, divida o total de acidentes pelo total de horas selecionadas e multiplique por um milhão. Isso pondera corretamente setores e períodos com diferentes volumes de trabalho.

## Reproduzir no Power BI

Importe `seguranca.csv` como UTF-8, separado por vírgulas, e nomeie a tabela como `seguranca`. Defina `mes` como data, `setor` como texto e as demais colunas como números inteiros. Crie as medidas abaixo individualmente (ajuste o separador de argumentos conforme a configuração regional).

```dax
Total de acidentes = SUM(seguranca[acidentes])

Horas trabalhadas = SUM(seguranca[horas])

Dias perdidos = SUM(seguranca[dias_perdidos])

Frequência por milhão de horas =
    DIVIDE([Total de acidentes] * 1000000, [Horas trabalhadas])
```

Para reproduzir o gráfico, use o mês da hierarquia de data no eixo, o ano na legenda e a frequência como valor. Adicione uma segmentação de dados por setor e compare os totais anuais com a tabela acima.
