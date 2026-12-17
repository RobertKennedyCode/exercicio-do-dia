/*
Exercício: funções de janela (RANK e AVG OVER) em notas de turmas fictícias
Nível: avançado

Enunciado:
Uma faculdade (fictícia) registra as notas finais dos alunos por turma.
Para cada aluno, mostre: turma, nome, nota, a posição dele na turma
(maior nota = 1º; empates compartilham a posição), a média da turma e a
diferença entre a nota do aluno e essa média (arredondada a 2 casas).
Exiba apenas os 2 primeiros colocados de cada turma (incluindo empates).

Como executar: SQLite 3.25+ (suporta funções de janela).
*/

CREATE TABLE notas (
    turma TEXT NOT NULL,
    aluno TEXT NOT NULL,
    nota  REAL NOT NULL
);

-- Dados inteiramente fictícios
INSERT INTO notas (turma, aluno, nota) VALUES
    ('A', 'Aluno 1', 9.0),
    ('A', 'Aluno 2', 7.5),
    ('A', 'Aluno 3', 9.0),
    ('A', 'Aluno 4', 6.0),
    ('B', 'Aluno 5', 8.0),
    ('B', 'Aluno 6', 5.5),
    ('B', 'Aluno 7', 8.5),
    ('B', 'Aluno 8', 7.0);

-- Solução
-- A consulta interna calcula as janelas; a externa filtra pela posição
-- (não dá para usar RANK() direto no WHERE, por isso a subconsulta).
SELECT turma, aluno, nota, posicao, media_turma, dif_media
FROM (
    SELECT
        turma,
        aluno,
        nota,
        -- RANK: empates dividem a posição e a seguinte "pula" (1,1,3)
        RANK() OVER (PARTITION BY turma ORDER BY nota DESC)       AS posicao,
        -- AVG OVER sem ORDER BY: média da turma inteira, sem colapsar linhas
        ROUND(AVG(nota) OVER (PARTITION BY turma), 2)             AS media_turma,
        ROUND(nota - AVG(nota) OVER (PARTITION BY turma), 2)      AS dif_media
    FROM notas
)
WHERE posicao <= 2
ORDER BY turma, posicao, aluno;

/*
Resultado esperado:
    A | Aluno 1 | 9.0 | 1 | 7.88 |  1.13
    A | Aluno 3 | 9.0 | 1 | 7.88 |  1.13
    B | Aluno 7 | 8.5 | 1 | 7.25 |  1.25
    B | Aluno 5 | 8.0 | 2 | 7.25 |  0.75

Na turma A os dois empatados em 1º ocupam as duas vagas; o aluno com 7.5 é 3º
e fica de fora.

Desafio extra:
1. Troque RANK por DENSE_RANK e explique o que muda na turma A.
2. Acrescente a coluna "nota_anterior" com LAG(nota) por turma, ordenada
   por nota, para ver a distância até o colega logo abaixo.
3. Mostre também o percentual do aluno em relação à maior nota da turma
   usando MAX(nota) OVER (PARTITION BY turma).
*/
