# Dashboard de RH · Segurança do trabalho

Uma queda na contagem de acidentes pode acompanhar uma redução nas horas trabalhadas. Este estudo compara os dois indicadores em quatro setores fictícios ao longo de 24 meses. O filtro de setor permite investigar se a tendência geral também aparece em cada área.

## Explorar o painel

Baixe o repositório completo, mantenha as pastas juntas e abra **[Seguranca.pbip](Seguranca.pbip)** no Power BI Desktop atualizado. Na guia **Página Inicial**, clique em **Atualizar** para carregar os 96 registros sintéticos incorporados ao modelo. O relatório inclui um filtro de setor, uma tabela de indicadores anuais, a frequência mensal e um gráfico de acidentes por setor e ano. Para obter um arquivo único após a atualização, use **Arquivo → Salvar como** e selecione o formato Power BI (.pbix).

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

## Modelo de dados

A tabela de importação `Seguranca` usa uma consulta Power Query com dados fictícios incorporados. O relatório abre em outra máquina sem configurar caminhos de arquivos ou credenciais. As medidas DAX somam acidentes, horas e dias perdidos e calculam a frequência usando os totais do contexto de filtro. O CSV documenta a mesma base em formato aberto, e `gerar.py` permite reproduzir a amostra com Python.
