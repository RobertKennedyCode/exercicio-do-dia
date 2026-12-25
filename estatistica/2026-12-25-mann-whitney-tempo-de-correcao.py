"""
Exercício: teste U de Mann-Whitney e teste de permutação (Educação)
Nível: avançado

Enunciado:
Dois métodos de correção de redações (A: manual; B: com apoio de rubrica
automatizada) foram aplicados em amostras pequenas e assimétricas de
tempo de correção, em minutos (dados fictícios). Como as amostras são
pequenas e fortemente assimétricas, o teste t não é apropriado.
  a) Calcule a estatística U de Mann-Whitney "na mão" (por postos, com
     tratamento de empates) e a aproximação normal com correção de
     continuidade e de empates.
  b) Confira o resultado com scipy.stats.mannwhitneyu.
  c) Faça um teste de permutação exato para a diferença de medianas e
     compare o valor-p com o de (a).
  d) Calcule o tamanho de efeito (probabilidade de superioridade, U/(n1*n2)).
Todos os dados são fictícios.

Desafio extra:
Estime por simulação o poder do teste de Mann-Whitney quando B reduz o
tempo em 20% (lognormal), com n = 12 por grupo, e compare com o poder do
teste t de Welch nos mesmos dados.
"""
import itertools
import math

import numpy as np
from scipy import stats

A = np.array([14, 18, 22, 25, 25, 31, 36, 44, 58, 90], dtype=float)
B = np.array([10, 12, 15, 17, 19, 22, 25, 27, 33], dtype=float)


def mann_whitney_manual(x, y):
    """Devolve (U1, valor-p bilateral pela aproximação normal)."""
    n1, n2 = len(x), len(y)
    n = n1 + n2
    # Postos médios para empates: scipy.stats.rankdata faz isso.
    postos = stats.rankdata(np.concatenate([x, y]))
    r1 = postos[:n1].sum()
    # U1 = soma dos postos de x menos o mínimo possível n1(n1+1)/2.
    u1 = r1 - n1 * (n1 + 1) / 2
    mu = n1 * n2 / 2
    # Variância corrigida para empates: subtrai sum(t^3 - t) por grupo empatado.
    _, contagens = np.unique(np.concatenate([x, y]), return_counts=True)
    termo_empates = (contagens**3 - contagens).sum()
    var = n1 * n2 / 12 * ((n + 1) - termo_empates / (n * (n - 1)))
    # Correção de continuidade de 0,5 em direção à média.
    z = (abs(u1 - mu) - 0.5) / math.sqrt(var)
    p = 2 * stats.norm.sf(z)
    return u1, p


def permutacao_mediana(x, y):
    """Teste de permutação exato para a diferença de medianas (bilateral)."""
    todos = np.concatenate([x, y])
    n1 = len(x)
    obs = abs(np.median(x) - np.median(y))
    extremos = total = 0
    for idx in itertools.combinations(range(len(todos)), n1):
        mask = np.zeros(len(todos), dtype=bool)
        mask[list(idx)] = True
        d = abs(np.median(todos[mask]) - np.median(todos[~mask]))
        extremos += d >= obs - 1e-12   # tolerância numérica
        total += 1
    return extremos / total


def poder(n=12, reducao=0.20, sigma=0.6, sims=2000, alfa=0.05, semente=2026):
    """Desafio: poder de Mann-Whitney vs. Welch com dados lognormais."""
    rng = np.random.default_rng(semente)
    mw = tw = 0
    mu = math.log(40)
    for _ in range(sims):
        x = rng.lognormal(mu, sigma, n)
        y = rng.lognormal(mu + math.log(1 - reducao), sigma, n)
        mw += stats.mannwhitneyu(x, y, alternative="two-sided").pvalue < alfa
        tw += stats.ttest_ind(x, y, equal_var=False).pvalue < alfa
    return mw / sims, tw / sims


if __name__ == "__main__":
    u1, p_manual = mann_whitney_manual(A, B)
    # method="asymptotic" e use_continuity=True reproduzem a conta manual.
    res = stats.mannwhitneyu(A, B, alternative="two-sided",
                             use_continuity=True, method="asymptotic")
    print(f"U1 manual = {u1:.1f} | scipy = {res.statistic:.1f}")
    print(f"p manual  = {p_manual:.4f} | scipy = {res.pvalue:.4f}")
    assert math.isclose(u1, res.statistic)
    assert math.isclose(p_manual, res.pvalue, rel_tol=1e-6)

    p_perm = permutacao_mediana(A, B)
    print(f"p (permutação exata, medianas) = {p_perm:.4f}")

    # d) Probabilidade de superioridade: P(A > B) + 0,5 * P(A = B)
    ps = u1 / (len(A) * len(B))
    print(f"Prob. de superioridade P(A>B) = {ps:.2f}")
    print("Interpretação: com alfa = 0,05, "
          + ("há evidência de diferença nos tempos." if p_manual < 0.05
             else "não há evidência suficiente de diferença."))

    pm, pt = poder()
    print(f"Poder (n=12, -20%): Mann-Whitney = {pm:.2f} | Welch = {pt:.2f}")
    assert 0 <= pm <= 1 and 0 <= pt <= 1
