# Dashboard de RH · Segurança do trabalho

![Página Treinamento e acidentes no Power BI com filtros de setor e ano e frequência de acidentes por faixa de horas de curso](docs/treinamento-power-bi.png)

**Quem acumulou mais horas de curso teve menos acidentes por hora trabalhada?** Neste cenário fictício, a frequência foi de 36,8 acidentes por milhão de horas no grupo com até 7 horas de curso e de 21,5 no grupo com 16 horas ou mais. O relatório permite explorar essa associação por setor e ano.

| Página no Power BI | O que explorar |
| --- | --- |
| Segurança do trabalho | Acompanhe os totais nos cartões e compare a frequência mensal e os acidentes por setor. |
| Treinamento e acidentes | Filtre por ano e setor para comparar cada faixa de curso usando o mesmo denominador. |

## Explorar o painel

Baixe o repositório completo, mantenha as pastas juntas e abra **[Seguranca.pbip](Seguranca.pbip)** no Power BI Desktop atualizado. Na guia **Página Inicial**, clique em **Atualizar** para carregar os 288 registros sintéticos incorporados ao modelo. O relatório inclui um filtro de setor, uma tabela de indicadores anuais, a frequência mensal e um gráfico de acidentes por setor e ano. Para obter um arquivo único após a atualização, use **Arquivo → Salvar como** e selecione o formato Power BI (.pbix).

## Resultado da simulação

![Resumo visual da simulação com frequência anual e frequência por horas de curso](docs/indicadores.svg)

| Indicador | 2024 | 2025 |
| --- | ---: | ---: |
| Acidentes | 39 | 27 |
| Horas trabalhadas | 993.308 | 1.097.922 |
| Acidentes por milhão de horas | 39,3 | 24,6 |
| Dias perdidos | 117 | 67 |

Na simulação, as horas trabalhadas aumentaram e a frequência de acidentes caiu aproximadamente 37,4%. O gerador define uma frequência esperada menor para 2025. Essa diferença ilustra como interpretar o indicador e não mede a eficácia de uma intervenção real. Em setores com poucas horas, um único acidente pode provocar um pico mensal.

## Treinamento e acidentes

Na segunda página, selecione o ano e o setor para comparar grupos pelas horas de curso acumuladas nos 12 meses anteriores ao mês observado. O gráfico usa acidentes por milhão de horas **trabalhadas**. A tabela mostra tanto os acidentes quanto a exposição usada como denominador.

| Horas de curso | Acidentes | Horas trabalhadas | Frequência |
| --- | ---: | ---: | ---: |
| 0 a 7 h | 24 | 652.280 | 36,8 |
| 8 a 15 h | 27 | 740.627 | 36,5 |
| 16 h ou mais | 15 | 698.323 | 21,5 |

O cenário atribui às faixas mais treinadas uma frequência esperada menor. Os resultados descrevem grupos fictícios e não estabelecem um efeito causal individual. Os totais de cada setor e mês são repartidos entre as três faixas.

## Base e cálculo

`seguranca.csv` contém 288 registros sintéticos, um por setor, mês e faixa de treinamento. A coluna `mes` usa o primeiro dia do mês como referência. `horas` é o total de horas trabalhadas; `acidentes` conta os eventos simulados; `dias_perdidos` soma os dias atribuídos aos eventos do mês. A simulação usa semente fixa e não requer dados individuais.

Para calcular a frequência em qualquer filtro, divida o total de acidentes pelo total de horas selecionadas e multiplique por um milhão. Isso pondera corretamente setores e períodos com diferentes volumes de trabalho.

## Modelo de dados

A tabela de importação `Seguranca` usa uma consulta Power Query com dados fictícios incorporados. O relatório abre em outra máquina sem configurar caminhos de arquivos ou credenciais. As medidas DAX somam acidentes, horas e dias perdidos e calculam a frequência usando os totais do contexto de filtro. O CSV documenta a mesma base em formato aberto, e `gerar.py` permite reproduzir a amostra com Python.
