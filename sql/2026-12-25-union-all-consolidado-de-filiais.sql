/*
Exercício: UNION ALL e COALESCE, consolidado de receitas de duas filiais (Negócios)
Nível: básico

Enunciado:
Uma rede fictícia de cursos livres guarda as receitas de cada filial em
tabelas separadas (receitas_norte e receitas_sul), com as mesmas colunas.
  a) Junte as duas tabelas em uma só consulta, indicando a filial de origem.
  b) Calcule a receita total por mês, somando as duas filiais.
  c) Algumas linhas têm desconto NULL (sem desconto). Calcule a receita
     líquida (valor - desconto) tratando o NULL como zero.
Todos os dados são fictícios.

Desafio extra:
Mostre, para cada mês, a filial que mais faturou (líquido) e a diferença
para a outra filial. Dica: pivote com CASE WHEN ou use funções de janela.
*/

-- ---------------------------------------------------------------
-- Preparação (SQLite): tabelas e dados fictícios
-- ---------------------------------------------------------------
CREATE TABLE receitas_norte (mes TEXT, curso TEXT, valor REAL, desconto REAL);
CREATE TABLE receitas_sul   (mes TEXT, curso TEXT, valor REAL, desconto REAL);

INSERT INTO receitas_norte VALUES
 ('2026-10', 'Python',      1200.0, NULL),
 ('2026-10', 'Estatística',  900.0, 100.0),
 ('2026-11', 'Python',      1500.0, 150.0),
 ('2026-11', 'SQL',          800.0, NULL);

INSERT INTO receitas_sul VALUES
 ('2026-10', 'SQL',         1000.0, 50.0),
 ('2026-10', 'Python',      1100.0, NULL),
 ('2026-11', 'Estatística',  700.0, NULL),
 ('2026-11', 'Python',      1300.0, 200.0);

-- ---------------------------------------------------------------
-- a) UNION ALL mantém todas as linhas (UNION removeria duplicatas,
--    o que apagaria vendas legítimas e idênticas). A coluna literal
--    'Norte'/'Sul' identifica a origem de cada linha.
-- ---------------------------------------------------------------
SELECT 'Norte' AS filial, mes, curso, valor, desconto FROM receitas_norte
UNION ALL
SELECT 'Sul'   AS filial, mes, curso, valor, desconto FROM receitas_sul
ORDER BY mes, filial;

-- ---------------------------------------------------------------
-- b) e c) Receita líquida por mês. COALESCE(desconto, 0) troca NULL
--    por zero; sem isso, valor - NULL resultaria em NULL e a linha
--    sumiria da soma.
--    A subconsulta (CTE) evita repetir o UNION ALL.
-- ---------------------------------------------------------------
WITH todas AS (
    SELECT 'Norte' AS filial, mes, curso, valor, desconto FROM receitas_norte
    UNION ALL
    SELECT 'Sul'   AS filial, mes, curso, valor, desconto FROM receitas_sul
)
SELECT mes,
       SUM(valor)                         AS bruta,
       SUM(COALESCE(desconto, 0))         AS descontos,
       SUM(valor - COALESCE(desconto, 0)) AS liquida
FROM todas
GROUP BY mes
ORDER BY mes;

/* Resultado esperado:
   2026-10 | 4200.0 | 150.0 | 4050.0
   2026-11 | 4300.0 | 350.0 | 3950.0
*/
