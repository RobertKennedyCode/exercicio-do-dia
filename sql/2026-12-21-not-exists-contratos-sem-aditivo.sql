/*
Exercício: NOT EXISTS, LEFT JOIN e subconsulta correlacionada (Direito)
Nível: intermediário

Enunciado:
Um escritório fictício controla "contratos" (id, cliente, valor, vigencia_fim)
e "aditivos" (id, id_contrato, data). Escreva consultas que:
  a) listem os contratos que NUNCA tiveram aditivo (use NOT EXISTS);
  b) obtenham o mesmo resultado com LEFT JOIN ... IS NULL e comparem;
  c) mostrem, para cada contrato, a quantidade de aditivos e a data do
     último (subconsulta correlacionada);
  d) listem contratos com valor acima da média dos contratos do mesmo cliente.

Como executar: SQLite (módulo sqlite3 do Python ou o CLI sqlite3).
Todos os dados são fictícios.
*/

CREATE TABLE contratos (
    id          INTEGER PRIMARY KEY,
    cliente     TEXT NOT NULL,
    valor       REAL NOT NULL,
    vigencia_fim TEXT NOT NULL
);
CREATE TABLE aditivos (
    id          INTEGER PRIMARY KEY,
    id_contrato INTEGER NOT NULL REFERENCES contratos(id),
    data        TEXT NOT NULL
);

INSERT INTO contratos VALUES
    (1, 'Alfa Ltda',  12000.0, '2027-03-31'),
    (2, 'Alfa Ltda',  30000.0, '2027-06-30'),
    (3, 'Beta S.A.',   8000.0, '2026-12-31'),
    (4, 'Beta S.A.',  15000.0, '2027-09-30'),
    (5, 'Gama ME',     5000.0, '2027-01-31');
INSERT INTO aditivos VALUES
    (1, 2, '2026-08-10'),
    (2, 2, '2026-11-05'),
    (3, 4, '2026-10-20');

-- a) NOT EXISTS: para cada contrato, testa se NÃO há linha em aditivos.
--    Vantagem: não se confunde com NULLs (diferente de NOT IN).
SELECT c.id, c.cliente
FROM contratos c
WHERE NOT EXISTS (SELECT 1 FROM aditivos a WHERE a.id_contrato = c.id)
ORDER BY c.id;

-- b) Equivalente com LEFT JOIN: contratos sem par ficam com a.id NULL.
SELECT c.id, c.cliente
FROM contratos c
LEFT JOIN aditivos a ON a.id_contrato = c.id
WHERE a.id IS NULL
ORDER BY c.id;

-- c) Subconsultas correlacionadas: executadas uma vez por contrato.
SELECT c.id, c.cliente,
       (SELECT COUNT(*)    FROM aditivos a WHERE a.id_contrato = c.id) AS qtd_aditivos,
       (SELECT MAX(a.data) FROM aditivos a WHERE a.id_contrato = c.id) AS ultimo_aditivo
FROM contratos c
ORDER BY c.id;

-- d) Valor acima da média do próprio cliente.
SELECT c.id, c.cliente, c.valor
FROM contratos c
WHERE c.valor > (SELECT AVG(c2.valor) FROM contratos c2 WHERE c2.cliente = c.cliente)
ORDER BY c.id;

/*
Desafio extra:
Liste os contratos cuja vigência termina em até 60 dias de 2026-12-21 e que
não têm aditivo. Depois, explique por que "NOT IN (SELECT id_contrato ...)"
daria resultado errado se aditivos.id_contrato aceitasse NULL.
*/
