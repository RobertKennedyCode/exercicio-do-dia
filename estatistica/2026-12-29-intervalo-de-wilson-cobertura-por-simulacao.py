"""
Exercício: intervalo de Wilson x intervalo de Wald para uma proporção (Educação)
Nível: avançado

Enunciado:
Um curso fictício de extensão aprovou 18 de 20 alunos numa avaliação final.
a) Calcule o intervalo de confiança de 95% para a taxa de aprovação pelo
   método de Wald (p ± z*sqrt(p(1-p)/n)) e pelo método de Wilson.
b) Por simulação (Monte Carlo), estime a cobertura real de cada método
   quando a verdadeira taxa é 0,90 e n = 20. A cobertura deveria ser ~95%.
c) Explique qual método é mais confiável com amostras pequenas.
Todos os dados são fictícios.

Desafio extra:
Repita (b) para n = 20, 50, 100 e 400 e verifique a partir de que tamanho
de amostra o método de Wald passa a cobrir próximo de 95%.
"""
import numpy as np
from scipy import stats

Z = stats.norm.ppf(0.975)  # ~1,96 para 95% de confiança


def wald(x, n, z=Z):
    """Intervalo de Wald: simples, mas ruim perto de 0 ou 1 e com n pequeno."""
    p = x / n
    e = z * np.sqrt(p * (1 - p) / n)
    return p - e, p + e


def wilson(x, n, z=Z):
    """Intervalo de Wilson: centro deslocado em direção a 0,5; nunca sai de [0, 1]."""
    p = x / n
    denom = 1 + z**2 / n
    centro = (p + z**2 / (2 * n)) / denom
    meia = z * np.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / denom
    return centro - meia, centro + meia


# a) Intervalos para 18 aprovados em 20
print("a) Wald  :", tuple(round(v, 4) for v in wald(18, 20)))
print("   Wilson:", tuple(round(v, 4) for v in wilson(18, 20)))
# Wald produz limite superior > 1 (impossível); Wilson fica dentro de [0, 1].
assert wald(18, 20)[1] > 1 and wilson(18, 20)[1] <= 1


def cobertura(p_real, n, metodo, reps=20000, semente=2026):
    """Fração de amostras simuladas cujo intervalo contém o valor verdadeiro."""
    rng = np.random.default_rng(semente)
    xs = rng.binomial(n, p_real, size=reps)
    acertos = 0
    for x in xs:
        lo, hi = metodo(x, n)
        acertos += lo <= p_real <= hi
    return acertos / reps


# b) Cobertura com p = 0,90 e n = 20
cw = cobertura(0.90, 20, wald)
cwi = cobertura(0.90, 20, wilson)
print(f"b) Cobertura Wald   (n=20): {cw:.3f}")
print(f"   Cobertura Wilson (n=20): {cwi:.3f}")
assert cw < 0.93 and cwi > cw  # Wald fica abaixo do nominal; Wilson é melhor

# c) Conclusão: com n pequeno ou p perto de 1, prefira Wilson (ou Clopper-Pearson).

# Desafio extra: cobertura por tamanho de amostra
print("Desafio extra (p = 0,90):")
for n in (20, 50, 100, 400):
    print(f"  n={n:>3}  Wald={cobertura(0.90, n, wald):.3f}  "
          f"Wilson={cobertura(0.90, n, wilson):.3f}")
# Resposta esperada: Wald só se aproxima de 0,95 com n em torno de 400.
