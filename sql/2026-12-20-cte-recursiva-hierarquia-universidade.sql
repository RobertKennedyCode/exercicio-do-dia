/*
Exercício: CTE recursiva para percorrer uma hierarquia (educação)
Nível: avançado

Enunciado:
Uma universidade fictícia guarda sua estrutura organizacional na tabela
"unidades" (id, nome, id_pai). A reitoria não tem pai (id_pai NULL).
Escreva uma consulta recursiva que:
  a) liste todas as unidades com o nível hierárquico (reitoria = 0);
  b) mostre o caminho completo de cada unidade (ex.: Reitoria > Centro de
     Ciências > Departamento de Estatística);
  c) conte quantas unidades existem abaixo de cada unidade (descendentes).

Como executar: SQLite (módulo sqlite3 do Python ou o CLI sqlite3).
*/

CREATE TABLE unidades (
    id     INTEGER PRIMARY KEY,
    nome   TEXT NOT NULL,
    id_pai INTEGER REFERENCES unidades(id)
);

INSERT INTO unidades (id, nome, id_pai) VALUES
    (1, 'Reitoria',                       NULL),
    (2, 'Centro de Ciências',             1),
    (3, 'Centro de Ciências Jurídicas',   1),
    (4, 'Depto. de Estatística',          2),
    (5, 'Depto. de Computação',           2),
    (6, 'Depto. de Direito Público',      3),
    (7, 'Laboratório de Dados',           5),
    (8, 'Núcleo de Prática Jurídica',     6);

-- a) e b) Nível e caminho: o caso base pega a raiz; o passo recursivo
-- junta cada filho à linha do pai, acumulando nível e caminho.
WITH RECURSIVE arvore(id, nome, nivel, caminho) AS (
    SELECT id, nome, 0, nome
    FROM unidades
    WHERE id_pai IS NULL
    UNION ALL
    SELECT u.id, u.nome, a.nivel + 1, a.caminho || ' > ' || u.nome
    FROM unidades u
    JOIN arvore a ON u.id_pai = a.id
)
SELECT nivel, caminho FROM arvore ORDER BY caminho;

-- c) Descendentes: para cada unidade, percorre-se a subárvore dela.
-- "raiz" guarda de qual unidade partimos; contamos linhas com id <> raiz.
WITH RECURSIVE sub(raiz, id) AS (
    SELECT id, id FROM unidades
    UNION ALL
    SELECT s.raiz, u.id
    FROM unidades u
    JOIN sub s ON u.id_pai = s.id
)
SELECT un.nome, COUNT(*) - 1 AS descendentes
FROM sub
JOIN unidades un ON un.id = sub.raiz
GROUP BY un.id, un.nome
ORDER BY descendentes DESC, un.nome;

/*
Resultado esperado em (c): Reitoria 7, Centro de Ciências 3,
Centro de Ciências Jurídicas 2, Depto. de Computação 1,
Depto. de Direito Público 1, demais 0.

Desafio extra:
Acrescente a coluna "orcamento" e calcule o orçamento acumulado de cada
unidade (própria + descendentes). Depois, detecte ciclos (uma unidade que
seja ancestral de si mesma) limitando a profundidade da recursão.
*/
