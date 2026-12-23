"""
Exercício: distribuição de Poisson em chamados de suporte (negócios)
Nível: intermediário

Enunciado:
Uma central de suporte fictícia recebe, em média, 4 chamados por hora
(taxa lambda = 4), supondo chegadas independentes.
  a) P(X = 6) em uma hora.
  b) P(X <= 2) em uma hora.
  c) P(X >= 8) em uma hora.
  d) Com 2 horas de observação, qual a taxa esperada e P(X = 0)?
  e) Compare com uma simulação de 200 mil horas (semente fixa).
"""
import math

import numpy as np
from scipy import stats  # usado só para conferência


def pmf(k: int, lam: float) -> float:
    """P(X = k) = e^-lam * lam^k / k!"""
    return math.exp(-lam) * lam**k / math.factorial(k)


lam = 4.0

# a) Probabilidade pontual
pa = pmf(6, lam)
# b) Acumulada: soma de P(0), P(1), P(2)
pb = sum(pmf(k, lam) for k in range(3))
# c) Complementar: 1 - P(X <= 7)
pc = 1 - sum(pmf(k, lam) for k in range(8))
# d) Processo de Poisson: a taxa escala com o tempo (lambda * 2 = 8)
lam2 = lam * 2
pd = pmf(0, lam2)
print(f"a) {pa:.4f}  b) {pb:.4f}  c) {pc:.4f}  d) {pd:.6f}")

# e) Simulação de Monte Carlo
rng = np.random.default_rng(2026)
amostra = rng.poisson(lam, 200_000)
print(f"Simulação: P(X=6)={np.mean(amostra == 6):.4f}, "
      f"P(X<=2)={np.mean(amostra <= 2):.4f}, P(X>=8)={np.mean(amostra >= 8):.4f}")

# Conferências com SciPy e com a simulação
assert abs(pa - stats.poisson.pmf(6, lam)) < 1e-12
assert abs(pb - stats.poisson.cdf(2, lam)) < 1e-12
assert abs(pc - stats.poisson.sf(7, lam)) < 1e-12
assert abs(np.mean(amostra == 6) - pa) < 0.005
assert abs(np.mean(amostra <= 2) - pb) < 0.005
print("Todas as verificações passaram.")

"""
Desafio extra:
Quantos atendentes são necessários se cada um resolve 5 chamados por
hora e se deseja que a probabilidade de a demanda de uma hora exceder a
capacidade seja menor que 5%? Encontre o menor número de atendentes.
"""
