"""
Exercício: teste t pareado - notas antes e depois de um programa de monitoria (Educação)
Nível: intermediário

Enunciado:
Uma faculdade fictícia ofereceu um programa de monitoria de estatística. As
notas de 12 alunos foram medidas numa prova antes e noutra prova equivalente
depois do programa (dados fictícios, mesmos alunos nas duas medições).
a) Calcule a diferença (depois - antes) de cada aluno, sua média e desvio padrão.
b) Teste, com 5% de significância, H0: média das diferenças = 0 contra
   H1: média das diferenças > 0 (as notas melhoraram).
c) Calcule o intervalo de confiança de 95% para a melhora média e o tamanho
   de efeito (d de Cohen para amostras pareadas).
d) Explique por que o teste pareado é preferível ao teste t para duas amostras
   independentes neste desenho.

Desafio extra:
Verifique a normalidade das diferenças (Shapiro-Wilk) e, como alternativa não
paramétrica, aplique o teste de Wilcoxon para amostras pareadas. As conclusões
coincidem?
"""
import numpy as np
from scipy import stats

# Dados fictícios: nota de cada aluno antes e depois da monitoria
antes = np.array([5.5, 6.0, 4.8, 7.2, 5.0, 6.5, 4.5, 5.8, 6.9, 5.2, 4.9, 6.1])
depois = np.array([6.4, 6.3, 5.9, 7.0, 6.2, 7.1, 5.6, 6.5, 7.4, 6.0, 5.3, 6.9])

# a) Diferenças individuais: o pareamento remove a variação entre alunos
dif = depois - antes
n = len(dif)
media_d = dif.mean()
dp_d = dif.std(ddof=1)  # ddof=1 -> desvio padrão amostral
print(f"a) diferença média = {media_d:.3f} | desvio padrão = {dp_d:.3f} | n = {n}")

# b) Estatística t = média / erro padrão, com n-1 graus de liberdade
ep = dp_d / np.sqrt(n)
t_obs = media_d / ep
p_valor = stats.t.sf(t_obs, df=n - 1)  # cauda superior (H1: média > 0)
print(f"b) t = {t_obs:.3f} | gl = {n-1} | p-valor (unilateral) = {p_valor:.5f}")
print("   Decisão:", "rejeita H0" if p_valor < 0.05 else "não rejeita H0")

# Conferência com a função pronta do SciPy (deve dar o mesmo resultado)
res = stats.ttest_rel(depois, antes, alternative="greater")
assert np.isclose(res.statistic, t_obs) and np.isclose(res.pvalue, p_valor)

# c) IC de 95% (bilateral) para a melhora média e d de Cohen pareado
t_crit = stats.t.ppf(0.975, df=n - 1)
ic = (media_d - t_crit * ep, media_d + t_crit * ep)
d_cohen = media_d / dp_d
print(f"c) IC95% = ({ic[0]:.3f}; {ic[1]:.3f}) | d de Cohen = {d_cohen:.2f}")

# d) Comparação: tratar as amostras como independentes ignora o pareamento
t_ind = stats.ttest_ind(depois, antes, alternative="greater")
print(f"d) t independente = {t_ind.statistic:.3f}, p = {t_ind.pvalue:.4f} "
      f"(menos poder que o pareado, p = {p_valor:.5f})")
print("   O pareado usa cada aluno como seu próprio controle e elimina a "
      "variabilidade entre alunos, aumentando o poder do teste.")

# Desafio extra: normalidade das diferenças e alternativa não paramétrica
sw = stats.shapiro(dif)
wil = stats.wilcoxon(dif, alternative="greater")
print(f"Extra) Shapiro-Wilk p = {sw.pvalue:.3f} (p > 0,05: sem evidência contra normalidade)")
print(f"       Wilcoxon p = {wil.pvalue:.5f} -> mesma conclusão do teste t: "
      f"{'sim' if (wil.pvalue < 0.05) == (p_valor < 0.05) else 'não'}")
