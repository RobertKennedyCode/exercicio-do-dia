/*
Exercício: soma acumulada, média móvel e participação com funções de janela (Negócios)
Nível: avançado

Enunciado:
Uma rede fictícia de cafeterias registra a receita mensal de cada loja na
tabela receita_mensal (loja, mes no formato 'AAAA-MM', valor). Escreva uma
única consulta que, para cada loja e mês, mostre:
  a) a receita acumulada da loja desde o primeiro mês (running total);
  b) a média móvel dos últimos 3 meses (o mês atual e os 2 anteriores),
     exibida apenas quando houver 3 meses completos na janela;
  c) a participação percentual da loja na receita total da rede naquele mês;
  d) o ranking da loja dentro do mês (1 = maior receita).
Todos os dados são fictícios.

Desafio extra:
Conte quantos meses de queda cada loja teve, considerando queda o mês em
que a média móvel de 3 meses ficou abaixo da média móvel do mês anterior.
*/

-- Preparação (SQLite 3.25+ para funções de janela)
CREATE TABLE receita_mensal (loja TEXT, mes TEXT, valor REAL);
INSERT INTO receita_mensal VALUES
 ('Centro',  '2026-01', 10000), ('Centro',  '2026-02', 11000),
 ('Centro',  '2026-03', 12500), ('Centro',  '2026-04', 12000),
 ('Centro',  '2026-05', 11000), ('Centro',  '2026-06', 10500),
 ('Campus',  '2026-01',  8000), ('Campus',  '2026-02',  8500),
 ('Campus',  '2026-03',  9000), ('Campus',  '2026-04',  9800),
 ('Campus',  '2026-05', 10500), ('Campus',  '2026-06', 11200),
 ('Shopping','2026-01', 15000), ('Shopping','2026-02', 14000),
 ('Shopping','2026-03', 14500), ('Shopping','2026-04', 13000),
 ('Shopping','2026-05', 13500), ('Shopping','2026-06', 12000);

-- Solução (a, b, c, d)
-- PARTITION BY loja: cada loja é calculada separadamente.
-- ORDER BY mes + ROWS BETWEEN define o "quadro" (frame) da janela:
--   * UNBOUNDED PRECEDING .. CURRENT ROW = do início até a linha atual;
--   * 2 PRECEDING .. CURRENT ROW = três linhas (atual + 2 anteriores).
-- Uma janela sem PARTITION BY loja, mas com PARTITION BY mes, soma a rede
-- inteira naquele mês, o que dá o denominador da participação.
SELECT
    loja,
    mes,
    valor,
    SUM(valor) OVER (PARTITION BY loja ORDER BY mes
                     ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS acumulado,
    -- AVG sobre janela incompleta (meses 1 e 2) seria enganosa: o CASE
    -- só libera o valor quando COUNT(*) da janela é igual a 3.
    CASE WHEN COUNT(*) OVER (PARTITION BY loja ORDER BY mes
                             ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) = 3
         THEN ROUND(AVG(valor) OVER (PARTITION BY loja ORDER BY mes
                             ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2)
    END AS media_movel_3m,
    ROUND(100.0 * valor / SUM(valor) OVER (PARTITION BY mes), 1) AS pct_rede,
    RANK() OVER (PARTITION BY mes ORDER BY valor DESC) AS ranking_mes
FROM receita_mensal
ORDER BY loja, mes;

-- Desafio extra
-- Janelas não podem ser aninhadas na mesma consulta; por isso, uma CTE
-- calcula a média móvel e a consulta externa aplica o LAG sobre ela.
WITH mm AS (
    SELECT loja, mes,
           CASE WHEN COUNT(*) OVER w = 3 THEN AVG(valor) OVER w END AS media3
    FROM receita_mensal
    WINDOW w AS (PARTITION BY loja ORDER BY mes ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)
),
comp AS (
    SELECT loja, mes, media3,
           LAG(media3) OVER (PARTITION BY loja ORDER BY mes) AS media3_anterior
    FROM mm
)
SELECT loja,
       SUM(CASE WHEN media3 < media3_anterior THEN 1 ELSE 0 END) AS meses_de_queda
FROM comp
GROUP BY loja
ORDER BY meses_de_queda DESC, loja;
