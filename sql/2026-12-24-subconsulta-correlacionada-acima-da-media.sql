/*
Exercício: subconsulta correlacionada e alunos acima da média do curso (educação)
Nível: básico

Enunciado:
Uma faculdade fictícia guarda as notas finais na tabela notas
(aluno, curso, nota). Escreva consultas que:
  a) mostrem a média de cada curso (GROUP BY);
  b) listem os alunos com nota acima da média do próprio curso,
     usando uma subconsulta correlacionada;
  c) mostrem, para cada aluno, a diferença entre a nota e a média do curso.

Como executar: módulo sqlite3 do Python ou CLI sqlite3.
Todos os dados são fictícios.

Desafio extra:
Liste os alunos cuja nota é a maior do curso (inclusive empates) sem usar
funções de janela, e depois reescreva a letra (b) com uma CTE e JOIN.
*/

CREATE TABLE notas (
    aluno TEXT NOT NULL,
    curso TEXT NOT NULL,
    nota  REAL NOT NULL
);

INSERT INTO notas VALUES
    ('Ana',    'Direito',    8.5), ('Bruno',  'Direito',    6.0),
    ('Carla',  'Direito',    7.0), ('Diego',  'Direito',    9.0),
    ('Elisa',  'Estatística', 5.5), ('Fábio',  'Estatística', 7.5),
    ('Gabi',   'Estatística', 9.5), ('Heitor', 'Estatística', 7.5);

-- a) Média por curso: o resultado base para as demais consultas.
SELECT curso, ROUND(AVG(nota), 2) AS media
FROM notas
GROUP BY curso
ORDER BY curso;

-- b) A subconsulta é "correlacionada" porque usa n.curso da consulta externa:
--    ela é reavaliada para cada linha, calculando a média do curso daquele aluno.
SELECT n.aluno, n.curso, n.nota
FROM notas n
WHERE n.nota > (SELECT AVG(m.nota) FROM notas m WHERE m.curso = n.curso)
ORDER BY n.curso, n.nota DESC;

-- c) Também é possível usar a subconsulta na lista de colunas.
SELECT n.aluno, n.curso, n.nota,
       ROUND(n.nota - (SELECT AVG(m.nota) FROM notas m
                       WHERE m.curso = n.curso), 2) AS diferenca
FROM notas n
ORDER BY n.curso, diferenca DESC;

-- Desafio extra (resolução): maior nota do curso, com empates.
SELECT n.aluno, n.curso, n.nota
FROM notas n
WHERE n.nota = (SELECT MAX(m.nota) FROM notas m WHERE m.curso = n.curso);

-- Desafio extra: letra (b) com CTE e JOIN (calcula a média uma vez por curso).
WITH medias AS (
    SELECT curso, AVG(nota) AS media FROM notas GROUP BY curso
)
SELECT n.aluno, n.curso, n.nota
FROM notas n
JOIN medias m ON m.curso = n.curso
WHERE n.nota > m.media
ORDER BY n.curso, n.nota DESC;
