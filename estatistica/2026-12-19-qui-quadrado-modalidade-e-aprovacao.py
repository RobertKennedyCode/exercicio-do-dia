"""
Exercício: teste qui-quadrado de independência (educação, dados fictícios)
Nível: intermediário

Enunciado:
Uma instituição fictícia quer saber se a aprovação em uma disciplina de
estatística depende da modalidade de oferta (presencial, híbrida ou EAD).
Tabela de contingência (linhas = situação; colunas = modalidade):

                 Presencial  Híbrida  EAD
    Aprovados        62        55      41
    Reprovados       18        20      34

a) Calcule as frequências esperadas sob independência.
b) Calcule a estatística qui-quadrado e os graus de liberdade.
c) Obtenha o p-valor e conclua com alfa = 0,05.
d) Calcule o V de Cramér como medida do tamanho do efeito.
"""
import math

observado = [
    [62, 55, 41],  # aprovados
    [18, 20, 34],  # reprovados
]

# a) Esperado = (total da linha * total da coluna) / total geral
tot_linhas = [sum(l) for l in observado]
tot_colunas = [sum(c) for c in zip(*observado)]
n = sum(tot_linhas)
esperado = [[tl * tc / n for tc in tot_colunas] for tl in tot_linhas]

# b) X2 = soma de (O - E)^2 / E ; gl = (linhas - 1) * (colunas - 1)
x2 = sum(
    (o - e) ** 2 / e
    for lo, le in zip(observado, esperado)
    for o, e in zip(lo, le)
)
gl = (len(observado) - 1) * (len(observado[0]) - 1)


# c) Com gl = 2, a cauda da qui-quadrado tem forma fechada: P(X2 > x) = exp(-x/2).
def p_valor_gl2(x):
    return math.exp(-x / 2)


assert gl == 2, "a fórmula fechada vale apenas para gl = 2"
p = p_valor_gl2(x2)

# d) V de Cramér = raiz( X2 / (n * (min(linhas, colunas) - 1)) )
v = math.sqrt(x2 / (n * (min(len(observado), len(observado[0])) - 1)))

print("Esperado:", [[round(e, 2) for e in l] for l in esperado])
print(f"X2 = {x2:.3f} | gl = {gl} | p-valor = {p:.4f} | V de Cramér = {v:.3f}")
if p < 0.05:
    print("Rejeita H0: há associação entre modalidade e aprovação.")
else:
    print("Não rejeita H0: sem evidência de associação.")

# Verificações automáticas (conferidas à mão)
assert all(e >= 5 for l in esperado for e in l), "pressuposto: esperados >= 5"
assert abs(sum(map(sum, esperado)) - n) < 1e-9
assert 0 <= p <= 1 and 0 <= v <= 1

# ---------------------------------------------------------------------------
# Desafio extra:
# 1) Calcule os resíduos padronizados (O - E) / sqrt(E) e diga qual célula mais
#    contribui para a associação.
# 2) Generalize p_valor para qualquer gl (dica: função gama incompleta ou scipy.stats.chi2.sf)
#    e confira o resultado com scipy, se disponível.
# 3) Discuta: associação implica causalidade? Que variáveis de confusão poderiam existir?
