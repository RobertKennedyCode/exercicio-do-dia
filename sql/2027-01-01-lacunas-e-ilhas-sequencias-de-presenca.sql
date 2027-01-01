-- Exercício: lacunas e ilhas (gaps and islands) em registros de presença (Educação)
-- Nível: avançado
--
-- Enunciado:
-- Uma escola fictícia registra em presenca(aluno_id, dia) cada dia letivo em
-- que o aluno compareceu. Para identificar sequências de presença, escreva
-- consultas que:
--   a) agrupem os dias consecutivos de cada aluno em "ilhas" (sequências),
--      mostrando início, fim e quantidade de dias de cada ilha;
--   b) mostrem, para cada aluno, a maior sequência de presença;
--   c) listem as lacunas (intervalos de dias sem presença entre duas ilhas).
-- Considere dias consecutivos no calendário (sem tratar fins de semana).
-- Todos os dados são fictícios. O script roda no SQLite.
--
-- Desafio extra:
-- Refaça o item (a) sem funções de janela, usando apenas subconsulta
-- correlacionada (NOT EXISTS) para achar o início e o fim de cada ilha,
-- e confirme que o resultado é idêntico.

CREATE TABLE aluno (
    id   INTEGER PRIMARY KEY,
    nome TEXT NOT NULL
);

CREATE TABLE presenca (
    aluno_id INTEGER NOT NULL REFERENCES aluno(id),
    dia      TEXT NOT NULL,            -- formato AAAA-MM-DD
    PRIMARY KEY (aluno_id, dia)
);

INSERT INTO aluno VALUES (1, 'Ana'), (2, 'Bruno');

INSERT INTO presenca VALUES
    (1, '2026-11-02'), (1, '2026-11-03'), (1, '2026-11-04'),   -- ilha de 3 dias
    (1, '2026-11-09'), (1, '2026-11-10'),                      -- ilha de 2 dias
    (1, '2026-11-13'),                                         -- ilha de 1 dia
    (2, '2026-11-02'),                                         -- ilha de 1 dia
    (2, '2026-11-05'), (2, '2026-11-06'), (2, '2026-11-07'), (2, '2026-11-08');  -- 4 dias

-- a) Técnica clássica: dia - ROW_NUMBER() é constante dentro de uma ilha.
-- Em uma sequência consecutiva, o dia (como número juliano) cresce 1 por linha,
-- assim como o ROW_NUMBER; a diferença entre os dois só muda quando há lacuna.
CREATE VIEW ilhas AS
WITH numerado AS (
    SELECT aluno_id,
           dia,
           julianday(dia) - ROW_NUMBER() OVER (PARTITION BY aluno_id ORDER BY dia) AS grupo
    FROM presenca
)
SELECT aluno_id,
       MIN(dia) AS inicio,
       MAX(dia) AS fim,
       COUNT(*) AS dias
FROM numerado
GROUP BY aluno_id, grupo;

SELECT a.nome, i.inicio, i.fim, i.dias
FROM ilhas i JOIN aluno a ON a.id = i.aluno_id
ORDER BY a.nome, i.inicio;

-- b) maior sequência por aluno (em caso de empate, a mais antiga)
SELECT nome, inicio, fim, dias
FROM (
    SELECT a.nome, i.inicio, i.fim, i.dias,
           ROW_NUMBER() OVER (PARTITION BY i.aluno_id ORDER BY i.dias DESC, i.inicio) AS pos
    FROM ilhas i JOIN aluno a ON a.id = i.aluno_id
)
WHERE pos = 1
ORDER BY nome;

-- c) lacunas: o intervalo entre o fim de uma ilha e o início da seguinte.
-- LEAD traz o início da próxima ilha; a lacuna vai do dia seguinte ao fim
-- até o dia anterior ao próximo início.
SELECT nome,
       date(fim, '+1 day')                     AS lacuna_inicio,
       date(proximo_inicio, '-1 day')          AS lacuna_fim,
       CAST(julianday(proximo_inicio) - julianday(fim) - 1 AS INTEGER) AS dias_ausente
FROM (
    SELECT a.nome, i.fim,
           LEAD(i.inicio) OVER (PARTITION BY i.aluno_id ORDER BY i.inicio) AS proximo_inicio
    FROM ilhas i JOIN aluno a ON a.id = i.aluno_id
)
WHERE proximo_inicio IS NOT NULL
ORDER BY nome, lacuna_inicio;

-- Desafio extra: mesma resposta do item (a) sem funções de janela.
-- Início de ilha: dia sem presença no dia anterior.
-- Fim de ilha: o menor "fim" (dia sem presença no dia seguinte) a partir do início.
SELECT a.nome, ini.dia AS inicio, fim.dia AS fim,
       CAST(julianday(fim.dia) - julianday(ini.dia) AS INTEGER) + 1 AS dias
FROM presenca ini
JOIN presenca fim
  ON fim.aluno_id = ini.aluno_id
 AND fim.dia >= ini.dia
 AND NOT EXISTS (SELECT 1 FROM presenca p
                 WHERE p.aluno_id = fim.aluno_id AND p.dia = date(fim.dia, '+1 day'))
JOIN aluno a ON a.id = ini.aluno_id
WHERE NOT EXISTS (SELECT 1 FROM presenca p
                  WHERE p.aluno_id = ini.aluno_id AND p.dia = date(ini.dia, '-1 day'))
  AND NOT EXISTS (SELECT 1 FROM presenca p2     -- fim é o primeiro fim após o início
                  WHERE p2.aluno_id = ini.aluno_id AND p2.dia >= ini.dia AND p2.dia < fim.dia
                    AND NOT EXISTS (SELECT 1 FROM presenca p3
                                    WHERE p3.aluno_id = p2.aluno_id AND p3.dia = date(p2.dia, '+1 day')))
ORDER BY a.nome, ini.dia;
