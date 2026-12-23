/*
Exercício: função de janela LAG e variação mensal do faturamento (negócios)
Nível: intermediário

Enunciado:
Uma loja fictícia registra o faturamento mensal por filial na tabela
faturamento (filial, mes, valor), com o mês no formato 'AAAA-MM'.
Escreva consultas que:
  a) mostrem, para cada filial, o faturamento do mês anterior usando LAG;
  b) calculem a variação percentual mês a mês (arredondada em 1 casa),
     deixando NULL no primeiro mês de cada filial;
  c) apontem, por filial, o mês de maior queda percentual.

Como executar: SQLite 3.25+ (módulo sqlite3 do Python ou CLI sqlite3).
Todos os dados são fictícios.

Desafio extra:
Calcule a média móvel de 3 meses do faturamento de cada filial
(AVG(...) OVER com ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) e
liste os meses em que o faturamento ficou abaixo dessa média.
*/

CREATE TABLE faturamento (
    filial TEXT NOT NULL,
    mes    TEXT NOT NULL,
    valor  REAL NOT NULL
);

INSERT INTO faturamento VALUES
    ('Centro', '2026-01', 10000), ('Centro', '2026-02', 11000),
    ('Centro', '2026-03',  9900), ('Centro', '2026-04', 12100),
    ('Norte',  '2026-01',  8000), ('Norte',  '2026-02',  7600),
    ('Norte',  '2026-03',  7980), ('Norte',  '2026-04',  6384);

-- a) LAG(valor) busca o valor da linha anterior dentro da mesma partição.
--    PARTITION BY filial reinicia a contagem em cada filial;
--    ORDER BY mes garante a ordem cronológica (AAAA-MM ordena como texto).
SELECT filial, mes, valor,
       LAG(valor) OVER (PARTITION BY filial ORDER BY mes) AS valor_anterior
FROM faturamento
ORDER BY filial, mes;

-- b) Variação percentual = (atual - anterior) / anterior * 100.
--    No primeiro mês LAG devolve NULL e a conta inteira vira NULL.
SELECT filial, mes, valor,
       ROUND((valor - LAG(valor) OVER w) * 100.0 / LAG(valor) OVER w, 1)
           AS variacao_pct
FROM faturamento
WINDOW w AS (PARTITION BY filial ORDER BY mes)
ORDER BY filial, mes;

-- c) Mês de maior queda por filial: uma CTE calcula a variação e, na
--    consulta seguinte, ROW_NUMBER ordena da pior variação para a melhor
--    (não é permitido aninhar uma janela dentro do ORDER BY de outra).
WITH variacoes AS (
    SELECT filial, mes,
           (valor - LAG(valor) OVER w) * 100.0 / LAG(valor) OVER w AS var_pct
    FROM faturamento
    WINDOW w AS (PARTITION BY filial ORDER BY mes)
),
ranqueadas AS (
    SELECT filial, mes, ROUND(var_pct, 1) AS variacao_pct,
           ROW_NUMBER() OVER (PARTITION BY filial ORDER BY var_pct) AS posicao
    FROM variacoes
    WHERE var_pct IS NOT NULL
)
SELECT filial, mes, variacao_pct
FROM ranqueadas
WHERE posicao = 1
ORDER BY filial;
-- Resultado esperado: Centro 2026-03 (-10.0) e Norte 2026-04 (-20.0).
