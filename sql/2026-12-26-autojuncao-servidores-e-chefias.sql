/*
Exercício: auto-junção (self join) e CTE, servidores e chefias (Direito/Gestão)
Nível: intermediário

Enunciado:
Em um órgão fictício, a tabela servidores guarda id, nome, cargo, salario
e id_chefe (NULL para quem não tem chefe). Escreva consultas para:
  a) Listar cada servidor com o nome do seu chefe (quem não tem chefe
     deve aparecer com 'Sem chefia').
  b) Listar os servidores que ganham mais que o próprio chefe.
  c) Contar quantos subordinados diretos cada chefe tem, mostrando apenas
     quem tem pelo menos 2.
Todos os dados são fictícios.

Desafio extra:
Mostre o nível hierárquico de cada servidor (0 para quem não tem chefe)
usando uma CTE recursiva.
*/

-- Preparação (SQLite)
CREATE TABLE servidores (id INTEGER PRIMARY KEY, nome TEXT, cargo TEXT,
                         salario REAL, id_chefe INTEGER);
INSERT INTO servidores VALUES
 (1, 'Helena', 'Diretora',  15000, NULL),
 (2, 'Otávio', 'Coordenador', 9000, 1),
 (3, 'Marina', 'Coordenadora', 9500, 1),
 (4, 'Paulo',  'Analista',  9800, 2),
 (5, 'Livia',  'Analista',  6000, 2),
 (6, 'Caio',   'Técnico',   4000, 3),
 (7, 'Renata', 'Técnica',   4200, 2);

-- a) Auto-junção: a mesma tabela aparece duas vezes, com apelidos (s e c).
--    LEFT JOIN mantém quem não tem chefe; COALESCE troca o NULL pelo texto.
SELECT s.nome, COALESCE(c.nome, 'Sem chefia') AS chefe
FROM servidores s
LEFT JOIN servidores c ON c.id = s.id_chefe
ORDER BY s.id;

-- b) Compara o salário do servidor com o do chefe (INNER JOIN basta,
--    pois sem chefe não há comparação).
SELECT s.nome, s.salario, c.nome AS chefe, c.salario AS salario_chefe
FROM servidores s
JOIN servidores c ON c.id = s.id_chefe
WHERE s.salario > c.salario;

-- c) Agrupa pelo chefe; HAVING filtra grupos (WHERE filtra linhas).
SELECT c.nome AS chefe, COUNT(*) AS subordinados
FROM servidores s
JOIN servidores c ON c.id = s.id_chefe
GROUP BY c.id, c.nome
HAVING COUNT(*) >= 2
ORDER BY subordinados DESC;

-- Desafio extra: CTE recursiva. O caso base pega a raiz (nível 0); a parte
-- recursiva desce um nível a cada junção com os subordinados.
WITH RECURSIVE hierarquia(id, nome, nivel) AS (
    SELECT id, nome, 0 FROM servidores WHERE id_chefe IS NULL
    UNION ALL
    SELECT s.id, s.nome, h.nivel + 1
    FROM servidores s JOIN hierarquia h ON s.id_chefe = h.id
)
SELECT nivel, nome FROM hierarquia ORDER BY nivel, nome;
