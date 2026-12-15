/*
Exercício: LEFT JOIN entre clientes e processos de um escritório fictício
Nível: intermediário

Enunciado:
Um escritório de advocacia (fictício) guarda clientes e processos em duas
tabelas. Liste TODOS os clientes com a quantidade de processos ativos e a
soma do valor dessas causas. Clientes sem processo ativo devem aparecer
com 0. Ordene pelo valor total (maior primeiro) e, em caso de empate,
pelo nome.

Como executar: script compatível com SQLite (cole em um banco vazio).
*/

CREATE TABLE clientes (
    id   INTEGER PRIMARY KEY,
    nome TEXT NOT NULL
);

CREATE TABLE processos (
    id          INTEGER PRIMARY KEY,
    cliente_id  INTEGER NOT NULL REFERENCES clientes(id),
    situacao    TEXT NOT NULL,      -- 'ativo' ou 'arquivado'
    valor_causa REAL NOT NULL
);

-- Dados inteiramente fictícios
INSERT INTO clientes (id, nome) VALUES
    (1, 'Empresa Alfa'),
    (2, 'Cooperativa Beta'),
    (3, 'Instituto Gama'),
    (4, 'Comércio Delta');

INSERT INTO processos (id, cliente_id, situacao, valor_causa) VALUES
    (1, 1, 'ativo',     15000),
    (2, 1, 'ativo',      5000),
    (3, 1, 'arquivado', 90000),
    (4, 2, 'ativo',     32000),
    (5, 3, 'arquivado',  8000);

-- Solução
SELECT
    c.nome,
    COUNT(p.id)                     AS processos_ativos,  -- ignora os NULL
    COALESCE(SUM(p.valor_causa), 0) AS valor_total        -- troca NULL por 0
FROM clientes AS c
LEFT JOIN processos AS p
       ON p.cliente_id = c.id
      AND p.situacao = 'ativo'  -- filtro no ON: mantém clientes sem processo ativo
GROUP BY c.id, c.nome
ORDER BY valor_total DESC, c.nome;

/*
Resultado esperado:
    Cooperativa Beta | 1 | 32000.0
    Empresa Alfa     | 2 | 20000.0
    Comércio Delta   | 0 | 0
    Instituto Gama   | 0 | 0

Ponto de atenção: se o filtro p.situacao = 'ativo' estivesse no WHERE,
as linhas sem correspondência (NULL) seriam descartadas e o LEFT JOIN
se comportaria como um INNER JOIN.

Desafio extra:
Liste apenas os clientes que NÃO têm nenhum processo ativo, usando
NOT EXISTS. Compare com uma solução usando LEFT JOIN e IS NULL.
*/
