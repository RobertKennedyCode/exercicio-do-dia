"""
Exercício: teste z para duas proporções (negócios/educação)
Nível: intermediário

Enunciado:
Uma escola fictícia testou duas versões de página de inscrição.
  Versão A: 48 matrículas em 400 visitantes.
  Versão B: 72 matrículas em 450 visitantes.
a) Calcule as proporções amostrais e a diferença.
b) Teste H0: pA = pB contra H1: pA != pB, com alfa = 5%
   (teste z com proporção combinada).
c) Construa o intervalo de confiança de 95% para pB - pA.
d) Conclua em linguagem de negócio (cuidado: "não significativo" não
   prova que as versões são iguais, apenas que a amostra não basta).

Desafio extra:
Calcule o tamanho de amostra por grupo necessário para detectar uma
diferença de 4 pontos percentuais (base de 12%) com poder de 80%
e alfa de 5%. Confirme o p-valor por simulação (permutação).
"""
import math
import random


def cdf_normal(z):
    """Função de distribuição acumulada da normal padrão, via erf."""
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def teste_duas_proporcoes(x1, n1, x2, n2):
    p1, p2 = x1 / n1, x2 / n2
    # Sob H0 as proporções são iguais: usa-se a proporção combinada.
    p_comb = (x1 + x2) / (n1 + n2)
    ep0 = math.sqrt(p_comb * (1 - p_comb) * (1 / n1 + 1 / n2))
    z = (p2 - p1) / ep0
    p_valor = 2 * (1 - cdf_normal(abs(z)))  # bilateral
    # Para o IC não se assume H0: erro-padrão com proporções separadas.
    ep = math.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    ic = (p2 - p1 - 1.96 * ep, p2 - p1 + 1.96 * ep)
    return p1, p2, z, p_valor, ic


def tamanho_amostra(p1, p2, z_alfa=1.96, z_poder=0.8416):
    """n por grupo para comparar duas proporções (aproximação normal)."""
    p_med = (p1 + p2) / 2
    termo = z_alfa * math.sqrt(2 * p_med * (1 - p_med)) + \
        z_poder * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))
    return math.ceil(termo ** 2 / (p1 - p2) ** 2)


def p_valor_permutacao(x1, n1, x2, n2, reps=20_000, semente=42):
    """Embaralha os rótulos A/B e conta diferenças tão extremas quanto a observada."""
    rng = random.Random(semente)
    dados = [1] * (x1 + x2) + [0] * (n1 + n2 - x1 - x2)
    # Compara com inteiros (multiplicação cruzada) para evitar erro de ponto flutuante.
    obs = abs(x2 * n1 - x1 * n2)
    extremos = 0
    for _ in range(reps):
        rng.shuffle(dados)
        a, b = dados[:n1], dados[n1:]
        if abs(sum(b) * n1 - sum(a) * n2) >= obs:
            extremos += 1
    return extremos / reps


if __name__ == "__main__":
    p1, p2, z, p, ic = teste_duas_proporcoes(48, 400, 72, 450)
    print(f"pA = {p1:.3f} | pB = {p2:.3f} | diferença = {p2 - p1:.3f}")
    print(f"z = {z:.3f} | p-valor = {p:.4f}")
    print(f"IC 95% para pB - pA: [{ic[0]:.3f}; {ic[1]:.3f}]")
    print("Conclusão:", "rejeita H0" if p < 0.05 else "não rejeita H0")

    n = tamanho_amostra(0.12, 0.16)
    print(f"Amostra necessária por grupo (12% -> 16%): {n}")

    p_perm = p_valor_permutacao(48, 400, 72, 450)
    print(f"p-valor por permutação: {p_perm:.4f}")

    # Aqui a diferença NÃO é significativa a 5%: o IC contém o zero.
    assert abs(z - 1.67) < 0.01 and p > 0.05
    assert ic[0] < 0 < ic[1]
    # O p-valor exato (permutação) costuma ser um pouco maior que o da
    # aproximação normal sem correção de continuidade; ambos concordam na conclusão.
    assert abs(p_perm - p) < 0.03 and p_perm > 0.05
    print("Todas as verificações passaram.")
