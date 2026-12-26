"""
Exercício: correlação de Spearman entre frequência e nota (Educação)
Nível: intermediário

Enunciado:
Em uma turma fictícia de 10 alunos, temos a frequência (%) e a nota final.
  a) Calcule o coeficiente de correlação de Spearman (rho) sem usar
     bibliotecas externas, tratando empates com postos médios.
  b) Interprete o resultado.
  c) Teste a significância por permutação (5.000 embaralhamentos).
Todos os dados são fictícios.

Desafio extra:
Compare com a correlação de Pearson e explique quando o Spearman é
preferível (relações monótonas não lineares, outliers, dados ordinais).
"""
import random
import statistics as st

freq = [95, 88, 70, 60, 92, 75, 55, 85, 70, 98]
nota = [8.5, 7.0, 6.0, 4.5, 9.0, 6.0, 5.0, 7.5, 5.5, 9.5]


def postos(v):
    """Posto médio: valores empatados recebem a média dos postos que ocupam."""
    ordem = sorted(range(len(v)), key=lambda i: v[i])
    r = [0.0] * len(v)
    i = 0
    while i < len(v):
        j = i
        while j + 1 < len(v) and v[ordem[j + 1]] == v[ordem[i]]:
            j += 1
        media = (i + j) / 2 + 1          # postos começam em 1
        for k in range(i, j + 1):
            r[ordem[k]] = media
        i = j + 1
    return r


def pearson(x, y):
    mx, my = st.mean(x), st.mean(y)
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    den = (sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y)) ** 0.5
    return num / den


def spearman(x, y):
    # Spearman = Pearson aplicado aos postos (correto também com empates)
    return pearson(postos(x), postos(y))


rho = spearman(freq, nota)
print(f"Spearman rho = {rho:.3f}")
print(f"Pearson  r   = {pearson(freq, nota):.3f}")

# c) Teste de permutação: sob H0 (sem associação), embaralhar as notas não
#    muda a distribuição de rho. p = proporção de |rho*| >= |rho| observado.
random.seed(42)
cont, B = 0, 5000
y = nota[:]
for _ in range(B):
    random.shuffle(y)
    if abs(spearman(freq, y)) >= abs(rho) - 1e-12:
        cont += 1
p = (cont + 1) / (B + 1)
print(f"p (permutação) = {p:.4f}")

# Interpretação: rho próximo de +1 indica que maior frequência acompanha
# maior nota (associação, não causalidade).
assert 0.9 < rho <= 1.0
assert p < 0.01
assert postos([10, 20, 20, 30]) == [1.0, 2.5, 2.5, 4.0]
print("Interpretação: associação monótona positiva forte e significativa.")
