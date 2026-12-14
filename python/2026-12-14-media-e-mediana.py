"""
Exercício: média e mediana das notas de uma turma
Nível: básico

Enunciado:
Uma turma teve as notas abaixo. Calcule a média e a mediana e
explique qual representa melhor o desempenho do grupo.

Notas: 7.0, 8.0, 7.5, 8.5, 1.0
"""
from statistics import mean, median

notas = [7.0, 8.0, 7.5, 8.5, 1.0]

# A média soma todos os valores e divide pela quantidade
media = mean(notas)

# A mediana é o valor central da lista ordenada
mediana = median(notas)

print(f"Média: {media:.2f}")      # 6.40
print(f"Mediana: {mediana:.2f}")  # 7.50

# Interpretação: a nota 1.0 puxa a média para baixo.
# A mediana representa melhor o aluno típico desta turma.

# Desafio extra: retire a nota 1.0 e compare os dois valores.
