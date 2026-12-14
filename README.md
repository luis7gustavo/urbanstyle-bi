# UrbanStyle | Receita alta não garante lucro

Estudo de visualização em Power BI com uma reprodução parcial da análise em SQL. **Pergunta:** o que muda se priorizarmos campanhas pelo lucro em vez da receita?

## 1. Visão executiva: volume não é rentabilidade

![Cartões do painel: receita líquida de 853 mi, lucro total de -2 mi e margem de contribuição exibida de -0,21%](assets/kpis.png)

No recorte mostrado, o painel exibe **853 mi de receita líquida** e **−2 mi de lucro total**. O cartão “Margem de Contribuição” mostra **−0,21%**. São valores exibidos, arredondados pelo painel. A fórmula original dessa margem não foi auditada.

## 2. Visão analítica: a ordem muda conforme a métrica

![Recorte das campanhas no Power BI com receita líquida e lucro total lado a lado](assets/campanhas.png)

- **Google / Moda Feminina / Vendas** aparece com 84 mi de receita líquida e 2 mi de lucro.
- **Google / Calçados / Vendas** aparece com menos receita (62 mi), mas mais lucro (7 mi).
- **Google / Moda Masculina / Vendas** aparece com 46 mi de receita e −2 mi de lucro. É um caso para investigar custos e composição, não uma recomendação automática para cortar investimento.

**Decisão de comunicação:** trocar “Desempenho das campanhas por receita líquida” por “As campanhas de maior receita nem sempre lideram em lucro”. O título novo dirige a atenção ao contraste que as duas barras permitem verificar.

## 3. SQL: compare os dois rankings

O [CSV](data/campanhas_amostra.csv) contém **três linhas transcritas do gráfico**, em milhões de reais e com o arredondamento exibido. A [consulta SQL](sql/ranking.sql) atribui duas posições à mesma campanha com funções de janela. A execução não precisa de Power BI, conexão ou dependências externas:

```sh
python consulta.py
python -m unittest discover -s tests -v
```

| Campanha Google / Vendas | Posição por receita | Posição por lucro |
| --- | ---: | ---: |
| Moda Feminina | 1 | 2 |
| Calçados | 2 | 1 |
| Moda Masculina | 3 | 3 |

Essas posições valem **somente para as três campanhas da amostra**, não para todo o painel. A consulta foi escrita para este case, não extraída do arquivo Power BI. As capturas documentam o desenho e a leitura do dashboard. O PBIX, o dataset original, a fórmula das medidas e o contexto completo dos filtros não acompanham este estudo. Não há conclusão de causalidade nem de tendência mensal.
