/*
Exercício: operações de conjuntos com INTERSECT e EXCEPT (Educação)
Nível: básico

Enunciado:
Uma escola fictícia guarda as matrículas de duas disciplinas em tabelas
separadas: matricula_calculo (aluno_id) e matricula_estatistica (aluno_id).
A tabela aluno traz (aluno_id, nome). Usando operadores de conjunto, liste:
  a) os alunos matriculados nas DUAS disciplinas (INTERSECT);
  b) os alunos matriculados em Cálculo, mas NÃO em Estatística (EXCEPT);
  c) todos os alunos matriculados em pelo menos uma das disciplinas, sem
     repetição (UNION).
Mostre sempre o nome do aluno, em ordem alfabética.
Todos os dados são fictícios.

Desafio extra:
Liste os alunos matriculados em exatamente UMA das duas disciplinas
(diferença simétrica), indicando qual é a disciplina de cada um.
*/

-- Preparação
CREATE TABLE aluno (aluno_id INTEGER PRIMARY KEY, nome TEXT);
CREATE TABLE matricula_calculo (aluno_id INTEGER);
CREATE TABLE matricula_estatistica (aluno_id INTEGER);
INSERT INTO aluno VALUES (1,'Ana'),(2,'Bruno'),(3,'Carla'),(4,'Davi'),(5,'Elisa'),(6,'Fábio');
INSERT INTO matricula_calculo VALUES (1),(2),(3),(4);
INSERT INTO matricula_estatistica VALUES (3),(4),(5),(1);

-- Solução
-- a) INTERSECT devolve só as linhas presentes nos dois conjuntos.
SELECT a.nome FROM aluno a
WHERE a.aluno_id IN (SELECT aluno_id FROM matricula_calculo
                     INTERSECT
                     SELECT aluno_id FROM matricula_estatistica)
ORDER BY a.nome;
-- Resultado esperado: Ana, Carla, Davi

-- b) EXCEPT devolve o que está no primeiro conjunto e não está no segundo.
SELECT a.nome FROM aluno a
WHERE a.aluno_id IN (SELECT aluno_id FROM matricula_calculo
                     EXCEPT
                     SELECT aluno_id FROM matricula_estatistica)
ORDER BY a.nome;
-- Resultado esperado: Bruno

-- c) UNION elimina duplicados (UNION ALL manteria quem está nas duas).
SELECT a.nome FROM aluno a
WHERE a.aluno_id IN (SELECT aluno_id FROM matricula_calculo
                     UNION
                     SELECT aluno_id FROM matricula_estatistica)
ORDER BY a.nome;
-- Resultado esperado: Ana, Bruno, Carla, Davi, Elisa (Fábio não cursa nenhuma)

-- Desafio extra: diferença simétrica = (A EXCEPT B) UNION (B EXCEPT A)
SELECT a.nome, 'Cálculo' AS disciplina FROM aluno a
WHERE a.aluno_id IN (SELECT aluno_id FROM matricula_calculo
                     EXCEPT SELECT aluno_id FROM matricula_estatistica)
UNION ALL
SELECT a.nome, 'Estatística' FROM aluno a
WHERE a.aluno_id IN (SELECT aluno_id FROM matricula_estatistica
                     EXCEPT SELECT aluno_id FROM matricula_calculo)
ORDER BY nome;
-- Resultado esperado: Bruno (Cálculo), Elisa (Estatística)
