"""
Exercício: teste t de Welch para comparar duas médias (educação)
Nível: intermediário

Enunciado:
Um curso fictício aplicou a mesma prova a duas turmas. A turma A usou
aulas expositivas e a turma B, aprendizagem baseada em problemas.
Notas (0 a 10):

  A: 6.1 5.8 7.0 6.4 5.5 6.9 6.2 7.1 5.9 6.6 6.0 6.3
  B: 7.2 6.8 7.9 7.4 6.5 8.1 7.0 7.6 6.9 7.7 7.3

a) Calcule média, desvio-padrão amostral e n de cada turma.
b) Calcule a estatística t de Welch (variâncias não assumidas iguais)
   e os graus de liberdade de Welch-Satterthwaite.
c) Obtenha o p-valor bilateral e conclua com alfa = 0,05.
d) Calcule o d de Cohen como tamanho do efeito.
"""
import math
import statistics as st

from scipy import stats  # usado só para o p-valor e para conferência

A = [6.1, 5.8, 7.0, 6.4, 5.5, 6.9, 6.2, 7.1, 5.9, 6.6, 6.0, 6.3]
B = [7.2, 6.8, 7.9, 7.4, 6.5, 8.1, 7.0, 7.6, 6.9, 7.7, 7.3]

# a) Estatísticas descritivas (stdev = desvio-padrão amostral, divisor n-1)
nA, nB = len(A), len(B)
mA, mB = st.mean(A), st.mean(B)
sA, sB = st.stdev(A), st.stdev(B)
print(f"Turma A: n={nA}, média={mA:.3f}, dp={sA:.3f}")
print(f"Turma B: n={nB}, média={mB:.3f}, dp={sB:.3f}")

# b) t de Welch: diferença de médias dividida pelo erro-padrão combinado
vA, vB = sA**2 / nA, sB**2 / nB
t = (mA - mB) / math.sqrt(vA + vB)
# Graus de liberdade de Welch-Satterthwaite
gl = (vA + vB) ** 2 / (vA**2 / (nA - 1) + vB**2 / (nB - 1))
print(f"t = {t:.3f}, gl = {gl:.2f}")

# c) p-valor bilateral = 2 * P(T > |t|)
p = 2 * stats.t.sf(abs(t), gl)
print(f"p-valor = {p:.5f}")
print("Conclusão:", "rejeita H0 (médias diferem)" if p < 0.05
      else "não rejeita H0")

# d) d de Cohen com desvio-padrão combinado (pooled)
sp = math.sqrt(((nA - 1) * sA**2 + (nB - 1) * sB**2) / (nA + nB - 2))
d = (mB - mA) / sp
print(f"d de Cohen = {d:.2f}")

# Conferência com a implementação pronta do SciPy
ref = stats.ttest_ind(A, B, equal_var=False)
assert abs(ref.statistic - t) < 1e-9 and abs(ref.pvalue - p) < 1e-9
print("Conferido com scipy.stats.ttest_ind(equal_var=False).")

"""
Desafio extra:
Construa um intervalo de 95% de confiança para a diferença de médias
(use o t crítico com os graus de liberdade de Welch). Depois, repita o
teste com o método de Mann-Whitney e compare as conclusões.
"""
