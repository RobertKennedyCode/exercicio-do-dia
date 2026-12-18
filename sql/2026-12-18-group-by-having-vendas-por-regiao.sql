/*
Exercício: GROUP BY e HAVING em vendas de uma loja fictícia
Nível: básico

Enunciado:
Uma loja de eletrônicos (fictícia) registra suas vendas na tabela "vendas"
(região, vendedor, valor). Escreva uma consulta que mostre, por região:
  - o número de vendas;
  - o faturamento total;
  - o ticket médio (arredondado a 2 casas).
Exiba apenas as regiões com faturamento total acima de R$ 10.000,
da maior para a menor faturamento.

Como executar: SQLite (ex.: sqlite3 ou módulo sqlite3 do Python).
*/

CREATE TABLE vendas (
    regiao   TEXT NOT NULL,
    vendedor TEXT NOT NULL,
    valor    REAL NOT NULL
);

INSERT INTO vendas (regiao, vendedor, valor) VALUES
    ('Norte',    'Ana',    4200.00),
    ('Norte',    'Bruno',  3100.50),
    ('Norte',    'Ana',    5400.00),
    ('Nordeste', 'Carla',  8800.00),
    ('Nordeste', 'Diego',  7300.00),
    ('Sul',      'Elisa',  2500.00),
    ('Sul',      'Fábio',  3900.00),
    ('Sudeste',  'Gabi',   6100.00),
    ('Sudeste',  'Hugo',   5900.00),
    ('Sudeste',  'Gabi',   4800.00);

-- Solução comentada
SELECT
    regiao,
    COUNT(*)                 AS qtd_vendas,     -- conta as linhas de cada grupo
    SUM(valor)               AS faturamento,    -- soma os valores do grupo
    ROUND(AVG(valor), 2)     AS ticket_medio    -- média por venda, 2 casas
FROM vendas
GROUP BY regiao                                  -- uma linha por região
HAVING SUM(valor) > 10000                        -- HAVING filtra GRUPOS (WHERE filtra linhas, antes do agrupamento)
ORDER BY faturamento DESC;

-- Resultado esperado:
-- Sudeste  | 3 | 16800.0 | 5600.0
-- Nordeste | 2 | 16100.0 | 8050.0
-- Norte    | 3 | 12700.5 | 4233.5
-- (Sul fica de fora: 6400.0 < 10000)

/*
Desafio extra:
Mostre também, para cada região aprovada, o vendedor com maior valor total
vendido na região (dica: subconsulta com GROUP BY regiao, vendedor, ou
função de janela ROW_NUMBER() OVER (PARTITION BY regiao ORDER BY SUM(valor) DESC)).
*/
