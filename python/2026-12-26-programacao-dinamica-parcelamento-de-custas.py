"""
Exercício: programação dinâmica, menor número de parcelas (Negócios/Direito)
Nível: avançado

Enunciado:
Uma instituição fictícia aceita pagar custas por meio de boletos de valores
fixos (em reais): 7, 12 e 50. Dado um valor total inteiro, determine:
  a) o menor número de boletos que somam exatamente o valor (ou -1 se for
     impossível);
  b) quais boletos formam essa solução;
  c) de quantas maneiras distintas (sem importar a ordem) o valor pode ser
     composto.
Todos os dados são fictícios.

Desafio extra:
Adapte a solução para limitar a quantidade disponível de cada boleto
(problema da mochila limitada) e compare a complexidade.
"""
from math import inf

BOLETOS = (7, 12, 50)


def minimo_boletos(valor, moedas=BOLETOS):
    # dp[v] = menor nº de boletos para somar v; pai[v] guarda o último usado
    dp = [0] + [inf] * valor
    pai = [None] * (valor + 1)
    for v in range(1, valor + 1):
        for m in moedas:
            if m <= v and dp[v - m] + 1 < dp[v]:
                dp[v] = dp[v - m] + 1
                pai[v] = m
    if dp[valor] == inf:
        return -1, []
    # reconstrução: caminha de trás para frente pelos "pais"
    usados, v = [], valor
    while v > 0:
        usados.append(pai[v])
        v -= pai[v]
    return dp[valor], sorted(usados)


def formas(valor, moedas=BOLETOS):
    # Laço externo nas moedas: conta combinações (a ordem não importa)
    ways = [1] + [0] * valor
    for m in moedas:
        for v in range(m, valor + 1):
            ways[v] += ways[v - m]
    return ways[valor]


if __name__ == "__main__":
    n, lista = minimo_boletos(74)
    print(f"74 reais: {n} boletos {lista}; {formas(74)} maneiras")
    assert n == 3 and sum(lista) == 74
    assert minimo_boletos(5) == (-1, [])
    assert minimo_boletos(100) == (2, [50, 50])
    assert minimo_boletos(19) == (2, [7, 12])
    # confere a contagem por força bruta
    brute = sum(1 for a in range(0, 74 // 7 + 1) for b in range(0, 74 // 12 + 1)
                for c in range(0, 74 // 50 + 1) if 7*a + 12*b + 50*c == 74)
    assert formas(74) == brute
    print("Todos os testes passaram.")
