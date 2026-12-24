"""
Exercício: teste exato de Fisher em decisões por vara (Direito)
Nível: intermediário

Enunciado:
Em uma amostra fictícia de pedidos de tutela, a Vara A concedeu 8 de 10
e a Vara B concedeu 2 de 9. Com amostras pequenas, o qui-quadrado não é
indicado (frequências esperadas baixas).
  a) Monte a tabela 2x2 e verifique as frequências esperadas.
  b) Calcule o p-valor bilateral do teste exato de Fisher usando a
     distribuição hipergeométrica.
  c) Confira com scipy.stats.fisher_exact e interprete (alfa = 5%).
  d) Calcule a razão de chances amostral.
Todos os dados são fictícios.

Desafio extra:
Obtenha o p-valor por simulação de permutação (20 mil sorteios, semente
fixa) e compare com o valor exato.
"""
from math import comb

import numpy as np
from scipy import stats  # usado só para conferência

# a) Tabela 2x2: linhas = vara; colunas = concedeu / negou
a, b = 8, 2   # Vara A: concedeu, negou
c, d = 2, 7   # Vara B: concedeu, negou
n1, n2 = a + b, c + d          # tamanho de cada vara
k = a + c                      # total de concessões
n = n1 + n2

esperado_min = min(n1 * k / n, n1 * (n - k) / n, n2 * k / n, n2 * (n - k) / n)
print(f"Menor frequência esperada: {esperado_min:.2f}")
assert esperado_min < 5  # critério que desaconselha o qui-quadrado


def p_hiper(x: int) -> float:
    """P(Vara A ter x concessões | margens fixas): hipergeométrica."""
    return comb(n1, x) * comb(n2, k - x) / comb(n, k)


# b) Bilateral: soma as probabilidades <= à da tabela observada.
# A tolerância 1e-9 evita erro de ponto flutuante em empates.
p_obs = p_hiper(a)
suporte = range(max(0, k - n2), min(n1, k) + 1)
p_valor = sum(p_hiper(x) for x in suporte if p_hiper(x) <= p_obs * (1 + 1e-9))
print(f"p-valor exato (manual): {p_valor:.4f}")

# c) Conferência com a biblioteca
odds, p_scipy = stats.fisher_exact([[a, b], [c, d]])
print(f"p-valor scipy: {p_scipy:.4f}")
assert abs(p_valor - p_scipy) < 1e-9
print("Rejeita H0 (alfa 5%)" if p_valor < 0.05 else "Não rejeita H0 (alfa 5%)")

# d) Razão de chances amostral = (a*d)/(b*c)
razao = (a * d) / (b * c)
print(f"Razão de chances: {razao:.2f}")
assert abs(razao - odds) < 1e-9

# Desafio extra: permutação. Embaralha os rótulos de vara mantendo as margens.
rng = np.random.default_rng(42)
rotulos = np.array([1] * k + [0] * (n - k))      # 1 = concedeu
vara_a = np.arange(n) < n1                        # primeiras n1 posições = Vara A
sorteios = 20_000
contagens = np.array([rng.permutation(rotulos)[vara_a].sum() for _ in range(sorteios)])
p_perm = np.mean([p_hiper(int(x)) <= p_obs * (1 + 1e-9) for x in contagens])
print(f"p-valor por permutação: {p_perm:.4f}")
assert abs(p_perm - p_valor) < 0.01
print("Todos os testes passaram.")
