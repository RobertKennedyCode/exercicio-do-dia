"""
Exercício: contagem e agrupamento com dicionários e Counter (educação)
Nível: básico

Enunciado:
Uma secretaria acadêmica fictícia tem a lista de matrículas abaixo,
cada uma como (curso, situação):

  ("Estatística","ativa"), ("Direito","ativa"), ("Estatística","ativa"),
  ("Computação","ativa"), ("Direito","ativa"), ("Computação","cancelada"),
  ("Direito","ativa"), ("Estatística","trancada"), ("Computação","ativa")

a) Conte quantas matrículas existem por situação.
b) Conte as matrículas por curso e por situação.
c) Calcule, por curso, o percentual de matrículas ativas.
d) Mostre o curso com o maior percentual de ativas.
"""
from collections import Counter, defaultdict

matriculas = [
    ("Estatística", "ativa"), ("Direito", "ativa"), ("Estatística", "ativa"),
    ("Computação", "ativa"), ("Direito", "ativa"), ("Computação", "cancelada"),
    ("Direito", "ativa"), ("Estatística", "trancada"), ("Computação", "ativa"),
]

# a) Counter conta ocorrências de cada valor
por_situacao = Counter(situacao for _, situacao in matriculas)
print("a)", dict(por_situacao))

# b) defaultdict(Counter) cria o contador do curso na primeira vez que ele aparece
por_curso = defaultdict(Counter)
for curso, situacao in matriculas:
    por_curso[curso][situacao] += 1
print("b)")
for curso, cont in sorted(por_curso.items()):
    print(f"   {curso}: {dict(cont)}")

# c) Percentual de ativas = ativas / total do curso * 100
percentual = {c: 100 * cont["ativa"] / sum(cont.values()) for c, cont in por_curso.items()}
for curso, pct in sorted(percentual.items()):
    print(f"c) {curso}: {pct:.1f}% ativas")

# d) max com key escolhe a chave de maior valor
melhor = max(percentual, key=percentual.get)
print(f"d) Maior percentual de ativas: {melhor} ({percentual[melhor]:.1f}%)")

assert por_situacao["ativa"] == 7
assert melhor == "Direito" and percentual["Direito"] == 100.0

"""
Desafio extra:
Leia as matrículas de um arquivo CSV (módulo csv) e gere um relatório
ordenado do maior para o menor percentual de ativas. Use Counter.most_common()
para listar as duas situações mais frequentes.
"""
