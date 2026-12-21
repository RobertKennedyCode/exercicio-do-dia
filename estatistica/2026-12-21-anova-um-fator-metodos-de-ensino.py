"""
Exercício: ANOVA de um fator para três métodos de ensino (educação)
Nível: avançado

Enunciado:
Três turmas fictícias de Estatística usaram métodos diferentes.
Notas finais (0 a 10):

  Expositivo : 5.8 6.2 6.0 5.5 6.4 5.9 6.1
  Problemas  : 7.0 6.8 7.4 7.1 6.6 7.3 6.9
  Invertida  : 6.5 6.9 7.2 6.7 6.4 7.0 6.6

a) Monte a tabela ANOVA: SQ entre, SQ dentro, graus de liberdade, QM e F.
b) Obtenha o p-valor e conclua com alfa = 0,05.
c) Calcule eta ao quadrado (tamanho do efeito).
d) Verifique a homogeneidade de variâncias (teste de Levene).
e) Se a ANOVA for significativa, aplique Tukey HSD para saber quais pares diferem.
"""
import statistics as st

from scipy import stats  # p-valor, Levene e Tukey; o resto é calculado à mão

grupos = {
    "Expositivo": [5.8, 6.2, 6.0, 5.5, 6.4, 5.9, 6.1],
    "Problemas":  [7.0, 6.8, 7.4, 7.1, 6.6, 7.3, 6.9],
    "Invertida":  [6.5, 6.9, 7.2, 6.7, 6.4, 7.0, 6.6],
}
dados = list(grupos.values())

# a) Decomposição da variabilidade: SQ total = SQ entre + SQ dentro
todos = [x for g in dados for x in g]
N, k = len(todos), len(dados)
media_geral = st.mean(todos)

sq_entre = sum(len(g) * (st.mean(g) - media_geral) ** 2 for g in dados)
sq_dentro = sum((x - st.mean(g)) ** 2 for g in dados for x in g)
gl_entre, gl_dentro = k - 1, N - k
qm_entre, qm_dentro = sq_entre / gl_entre, sq_dentro / gl_dentro
F = qm_entre / qm_dentro

print(f"{'Fonte':<8}{'SQ':>8}{'gl':>5}{'QM':>8}{'F':>8}")
print(f"{'Entre':<8}{sq_entre:8.3f}{gl_entre:5d}{qm_entre:8.3f}{F:8.2f}")
print(f"{'Dentro':<8}{sq_dentro:8.3f}{gl_dentro:5d}{qm_dentro:8.3f}")

# b) p-valor = P(F_{gl_entre, gl_dentro} >= F observado)
p = stats.f.sf(F, gl_entre, gl_dentro)
print(f"b) p-valor = {p:.5f} -> {'rejeita H0' if p < 0.05 else 'não rejeita H0'} (alfa = 0,05)")

# c) eta² = proporção da variância total explicada pelo método
eta2 = sq_entre / (sq_entre + sq_dentro)
print(f"c) eta² = {eta2:.3f}")

# d) Levene (centrado na mediana): H0 = variâncias iguais
lev = stats.levene(*dados, center="median")
print(f"d) Levene: estatística = {lev.statistic:.3f}, p = {lev.pvalue:.3f}")

# e) Tukey HSD (pós-teste), só faz sentido se a ANOVA for significativa
if p < 0.05:
    tk = stats.tukey_hsd(*dados)
    nomes = list(grupos)
    for i in range(k):
        for j in range(i + 1, k):
            print(f"e) {nomes[i]} vs {nomes[j]}: p = {tk.pvalue[i][j]:.4f}")

# Conferência com a função pronta do SciPy
ref = stats.f_oneway(*dados)
assert abs(ref.statistic - F) < 1e-9 and abs(ref.pvalue - p) < 1e-12

"""
Desafio extra:
Repita a análise com o teste de Kruskal-Wallis (stats.kruskal) e compare a
conclusão. Quando ele é preferível à ANOVA? Depois simule 10.000 amostras
sob H0 e mostre que ~5% dos p-valores ficam abaixo de 0,05.
"""
