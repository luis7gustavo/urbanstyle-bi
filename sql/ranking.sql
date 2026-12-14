-- Escopo: três linhas arredondadas, transcritas do gráfico do case.
WITH ranked AS (
    SELECT id_campanha, canal, categoria, objetivo,
           receita_liquida_mi, lucro_total_mi,
           DENSE_RANK() OVER (ORDER BY receita_liquida_mi DESC) AS rank_receita,
           DENSE_RANK() OVER (ORDER BY lucro_total_mi DESC) AS rank_lucro
    FROM campanhas
)
SELECT id_campanha, canal, categoria, objetivo,
       receita_liquida_mi, lucro_total_mi, rank_receita, rank_lucro,
       rank_receita - rank_lucro AS posicoes_ganhas_ao_usar_lucro
FROM ranked
ORDER BY rank_receita, id_campanha;
