"""
Exercício: regressão linear simples — horas de estudo x nota
Nível: intermediário

Enunciado:
Um curso (fictício) registrou, para 8 alunos, as horas semanais de estudo
e a nota final. Sem usar bibliotecas externas, calcule:
  a) o coeficiente de correlação de Pearson (r);
  b) a reta de mínimos quadrados  nota = a + b * horas;
  c) o R² do modelo;
  d) a nota prevista para quem estuda 7 horas por semana.
Interprete o coeficiente angular b.
"""
import math

horas = [2, 3, 4, 5, 6, 8, 9, 10]
notas = [4.5, 5.0, 5.8, 6.2, 7.1, 7.9, 8.6, 9.0]  # dados fictícios


def regressao(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    # Somas de quadrados e produtos cruzados centrados nas médias
    sxx = sum((xi - mx) ** 2 for xi in x)
    syy = sum((yi - my) ** 2 for yi in y)
    sxy = sum((xi - mx) * (yi - my) for xi, yi in zip(x, y))
    b = sxy / sxx             # inclinação: variação média da nota por hora extra
    a = my - b * mx           # intercepto: a reta passa pelo ponto (média x, média y)
    r = sxy / math.sqrt(sxx * syy)
    return a, b, r, r ** 2    # em regressão simples, R² = r²


a, b, r, r2 = regressao(horas, notas)
previsao = a + b * 7

print(f"r  = {r:.4f}")
print(f"reta: nota = {a:.4f} + {b:.4f} * horas")
print(f"R² = {r2:.4f}")
print(f"nota prevista para 7 h/semana = {previsao:.2f}")

# Verificações automáticas
assert 0.98 < r < 1.0
assert abs(b - 0.5) < 0.1 and b > 0
assert abs(previsao - 7.0) < 0.5

print(f"Interpretação: cada hora extra de estudo semanal se associa, em média, "
      f"a {b:.2f} ponto(s) a mais na nota (associação, não prova de causa).")

# Desafio extra:
# Calcule os resíduos (y - ŷ) e verifique que somam ~0. Depois, inclua um
# aluno atípico (20 h de estudo, nota 3.0) e compare r, b e R² antes e depois:
# o que isso diz sobre a sensibilidade da regressão a outliers?
