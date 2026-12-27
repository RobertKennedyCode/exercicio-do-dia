"""
Exercício: teste de Kolmogorov-Smirnov de duas amostras (Direito)
Nível: intermediário

Enunciado:
Duas varas fictícias (X e Y) registraram o tempo de tramitação, em dias,
de processos de mesma natureza. Queremos saber se as distribuições dos
tempos diferem, e não apenas as médias.
  a) Calcule "na mão" as funções de distribuição empíricas (FDE) das duas
     amostras e a estatística D = máximo da diferença absoluta entre elas.
  b) Obtenha o valor-p assintótico (série de Kolmogorov) e compare com
     scipy.stats.ks_2samp.
  c) Faça um teste de permutação para D (5.000 permutações, semente fixa)
     e compare o valor-p.
  d) Indique em que ponto (dias) ocorre a maior diferença e interprete.
Todos os dados são fictícios.

Desafio extra:
Calcule a banda de confiança de 95% para a FDE da vara X pela desigualdade
DKW (epsilon = sqrt(ln(2/0,05) / (2n))) e verifique se a FDE da vara Y
sai da banda em algum ponto.
"""
import math

import numpy as np
from scipy import stats

X = np.array([45, 60, 62, 75, 80, 88, 95, 110, 120, 140, 150, 175], dtype=float)
Y = np.array([70, 90, 105, 130, 145, 160, 180, 200, 230, 260, 310, 400, 420], dtype=float)


def fde(amostra, pontos):
    """FDE: proporção de observações <= cada ponto."""
    ordenada = np.sort(amostra)
    return np.searchsorted(ordenada, pontos, side="right") / len(amostra)


def estatistica_d(a, b):
    """D e o ponto onde ocorre. O máximo só pode ocorrer em um valor observado."""
    pontos = np.sort(np.concatenate([a, b]))
    dif = np.abs(fde(a, pontos) - fde(b, pontos))
    i = int(np.argmax(dif))
    return dif[i], pontos[i]


def p_assintotico(d, n1, n2):
    """Série de Kolmogorov: P = 2 * soma_{k>=1} (-1)^(k-1) exp(-2 k^2 lambda^2)."""
    n_efetivo = n1 * n2 / (n1 + n2)
    lam = (math.sqrt(n_efetivo) + 0.12 + 0.11 / math.sqrt(n_efetivo)) * d  # correção de Stephens
    soma = sum((-1) ** (k - 1) * math.exp(-2 * k**2 * lam**2) for k in range(1, 101))
    return min(1.0, max(0.0, 2 * soma))


d, ponto = estatistica_d(X, Y)
print(f"a) D = {d:.4f} (maior diferença em {ponto:.0f} dias)")
print(f"   FDE X = {fde(X, [ponto])[0]:.3f} | FDE Y = {fde(Y, [ponto])[0]:.3f}")

p_man = p_assintotico(d, len(X), len(Y))
res = stats.ks_2samp(X, Y, method="asymp")
print(f"b) p manual (assintótico) = {p_man:.4f} | scipy asymp = {res.pvalue:.4f}")
print("   (a pequena diferença vem da correção de Stephens, que o scipy 'asymp' não usa)")
print(f"   D do scipy = {res.statistic:.4f} (deve coincidir com o manual)")
assert abs(res.statistic - d) < 1e-12

# c) Permutação: sob H0 os rótulos das varas são intercambiáveis.
rng = np.random.default_rng(2026)
todos = np.concatenate([X, Y])
n1 = len(X)
extremos = 0
n_perm = 5000
for _ in range(n_perm):
    p = rng.permutation(todos)
    if estatistica_d(p[:n1], p[n1:])[0] >= d - 1e-12:
        extremos += 1
# Soma 1 ao numerador e denominador: o valor observado conta como uma permutação.
p_perm = (extremos + 1) / (n_perm + 1)
print(f"c) p por permutação = {p_perm:.4f}")

print("d) Interpretação: ", end="")
if p_perm < 0.05:
    print("há evidência de que as distribuições diferem; a vara X concentra "
          "processos mais rápidos (FDE de X acima da de Y no ponto de máxima diferença).")
else:
    print("não há evidência suficiente de diferença entre as distribuições.")

# Desafio extra: banda DKW
eps = math.sqrt(math.log(2 / 0.05) / (2 * len(X)))
pontos = np.sort(todos)
fx, fy = fde(X, pontos), fde(Y, pontos)
fora = pontos[(fy < fx - eps) | (fy > fx + eps)]
print(f"Extra) epsilon DKW = {eps:.4f}; FDE de Y sai da banda de X em {len(fora)} ponto(s)"
      + (f", de {fora.min():.0f} a {fora.max():.0f} dias." if len(fora) else "."))
