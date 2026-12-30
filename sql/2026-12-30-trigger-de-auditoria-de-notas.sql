-- Exercício: trigger de auditoria em lançamento de notas (Educação)
-- Nível: avançado
--
-- Enunciado:
-- Uma faculdade fictícia quer registrar toda alteração de nota feita depois
-- do lançamento inicial. Crie as tabelas aluno e nota (nota entre 0 e 10) e
-- uma tabela nota_auditoria. Escreva um TRIGGER AFTER UPDATE que grave, para
-- cada mudança de valor, a nota antiga, a nova e a data/hora da alteração.
-- Depois:
--   a) altere duas notas e uma terceira sem mudar o valor;
--   b) mostre a auditoria (só mudanças reais devem aparecer);
--   c) comprove que a restrição CHECK rejeita nota 11;
--   d) liste os alunos com a maior variação (nova - antiga) registrada.
-- Todos os dados são fictícios. O script roda no SQLite.
--
-- Desafio extra:
-- Crie um segundo trigger BEFORE DELETE em nota que impeça apagar notas
-- (RAISE(ABORT, ...)) e teste a tentativa de exclusão.

PRAGMA foreign_keys = ON;

CREATE TABLE aluno (
    id   INTEGER PRIMARY KEY,
    nome TEXT NOT NULL
);

CREATE TABLE nota (
    id       INTEGER PRIMARY KEY,
    aluno_id INTEGER NOT NULL REFERENCES aluno(id),
    prova    TEXT NOT NULL,
    valor    REAL NOT NULL CHECK (valor BETWEEN 0 AND 10)  -- restrição de domínio
);

CREATE TABLE nota_auditoria (
    id          INTEGER PRIMARY KEY,
    nota_id     INTEGER NOT NULL,
    valor_antigo REAL NOT NULL,
    valor_novo   REAL NOT NULL,
    alterado_em  TEXT NOT NULL
);

-- O trigger só dispara se o valor realmente mudou (cláusula WHEN).
-- OLD e NEW representam a linha antes e depois do UPDATE.
CREATE TRIGGER trg_auditoria_nota
AFTER UPDATE OF valor ON nota
WHEN OLD.valor <> NEW.valor
BEGIN
    INSERT INTO nota_auditoria (nota_id, valor_antigo, valor_novo, alterado_em)
    VALUES (OLD.id, OLD.valor, NEW.valor, datetime('now'));
END;

INSERT INTO aluno VALUES (1, 'Ana'), (2, 'Bruno'), (3, 'Carla');
INSERT INTO nota (id, aluno_id, prova, valor) VALUES
    (1, 1, 'P1', 6.0),
    (2, 2, 'P1', 4.5),
    (3, 3, 'P1', 8.0);

-- a) duas mudanças reais e uma "mudança" que mantém o mesmo valor
UPDATE nota SET valor = 7.5 WHERE id = 1;   -- +1.5
UPDATE nota SET valor = 6.5 WHERE id = 2;   -- +2.0
UPDATE nota SET valor = 8.0 WHERE id = 3;   -- igual: não audita

-- b) auditoria: deve ter exatamente 2 linhas
SELECT a.nome, n.prova, au.valor_antigo, au.valor_novo
FROM nota_auditoria au
JOIN nota  n ON n.id = au.nota_id
JOIN aluno a ON a.id = n.aluno_id
ORDER BY au.id;

-- d) maior variação registrada
SELECT a.nome, au.valor_novo - au.valor_antigo AS variacao
FROM nota_auditoria au
JOIN nota  n ON n.id = au.nota_id
JOIN aluno a ON a.id = n.aluno_id
ORDER BY variacao DESC;

-- c) esta instrução deve FALHAR (CHECK constraint failed). Está comentada para
-- o script rodar do início ao fim; descomente para ver o erro.
-- UPDATE nota SET valor = 11 WHERE id = 1;
