/*
Exercício: CASE WHEN e tabela dinâmica (pivot) de notas (educação)
Nível: básico

Enunciado:
Uma escola fictícia guarda as notas em formato "longo" na tabela
notas (aluno, disciplina, bimestre, nota). Escreva consultas que:
  a) classifiquem cada nota em 'Aprovado' (>= 6), 'Recuperação' (>= 4)
     ou 'Reprovado' (< 4), usando CASE WHEN;
  b) transformem os bimestres em colunas (pivot) para a disciplina
     'Matemática', com a média ao final;
  c) contem quantos alunos há em cada faixa de situação.

Como executar: SQLite (módulo sqlite3 do Python ou o CLI sqlite3).
Todos os dados são fictícios.

Desafio extra:
Mostre apenas os alunos cuja nota do 2º bimestre foi menor que a do
1º em Matemática (queda de desempenho), com a diferença calculada.
*/

CREATE TABLE notas (
    aluno      TEXT NOT NULL,
    disciplina TEXT NOT NULL,
    bimestre   INTEGER NOT NULL,
    nota       REAL NOT NULL
);

INSERT INTO notas VALUES
    ('Ana',   'Matemática', 1, 7.5), ('Ana',   'Matemática', 2, 8.0),
    ('Ana',   'Matemática', 3, 8.5), ('Ana',   'Matemática', 4, 9.0),
    ('Bruno', 'Matemática', 1, 5.0), ('Bruno', 'Matemática', 2, 4.5),
    ('Bruno', 'Matemática', 3, 6.0), ('Bruno', 'Matemática', 4, 6.5),
    ('Carla', 'Matemática', 1, 3.5), ('Carla', 'Matemática', 2, 3.0),
    ('Carla', 'Matemática', 3, 4.0), ('Carla', 'Matemática', 4, 5.0),
    ('Ana',   'História',   1, 9.0), ('Bruno', 'História',   1, 6.0);

-- a) CASE WHEN avalia as condições em ordem e devolve a primeira verdadeira.
SELECT aluno, disciplina, bimestre, nota,
       CASE
           WHEN nota >= 6 THEN 'Aprovado'
           WHEN nota >= 4 THEN 'Recuperação'
           ELSE 'Reprovado'
       END AS situacao
FROM notas
WHERE disciplina = 'Matemática'
ORDER BY aluno, bimestre;

-- b) Pivot manual: cada coluna usa MAX(CASE ...) para "pegar" a nota
--    do bimestre desejado; as demais linhas do grupo viram NULL e são
--    ignoradas pelo MAX.
SELECT aluno,
       MAX(CASE WHEN bimestre = 1 THEN nota END) AS b1,
       MAX(CASE WHEN bimestre = 2 THEN nota END) AS b2,
       MAX(CASE WHEN bimestre = 3 THEN nota END) AS b3,
       MAX(CASE WHEN bimestre = 4 THEN nota END) AS b4,
       ROUND(AVG(nota), 2)                       AS media
FROM notas
WHERE disciplina = 'Matemática'
GROUP BY aluno
ORDER BY aluno;

-- c) Contagem por faixa, com a média anual de cada aluno em subconsulta.
SELECT CASE
           WHEN media >= 6 THEN 'Aprovado'
           WHEN media >= 4 THEN 'Recuperação'
           ELSE 'Reprovado'
       END AS situacao,
       COUNT(*) AS qtd_alunos
FROM (SELECT aluno, AVG(nota) AS media
      FROM notas
      WHERE disciplina = 'Matemática'
      GROUP BY aluno)
GROUP BY situacao
ORDER BY qtd_alunos DESC;

-- Desafio extra (solução): quedas do 1º para o 2º bimestre.
SELECT aluno, b1, b2, ROUND(b1 - b2, 2) AS queda
FROM (SELECT aluno,
             MAX(CASE WHEN bimestre = 1 THEN nota END) AS b1,
             MAX(CASE WHEN bimestre = 2 THEN nota END) AS b2
      FROM notas
      WHERE disciplina = 'Matemática'
      GROUP BY aluno)
WHERE b2 < b1
ORDER BY queda DESC;
