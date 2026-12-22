"""
Exercício: simulação de Monte Carlo para risco de caixa (negócios)
Nível: avançado

Enunciado:
Uma escola fictícia de cursos livres tem caixa inicial de R$ 5.000 e
projeta 12 meses. Em cada mês:
  - número de alunos ~ Normal(média 120, desvio 15), mínimo 0;
  - mensalidade fixa de R$ 250 por aluno;
  - inadimplência ~ Uniforme(3%, 12%) sobre a receita;
  - custos fixos de R$ 22.000 e custos variáveis de R$ 40 por aluno.
a) Simule 10.000 trajetórias com semente fixa.
b) Estime a probabilidade de o caixa ficar negativo em algum mês.
c) Calcule a média, o percentil 5% do caixa final e o valor em risco
   (VaR 95%) em relação ao caixa inicial.
d) Interprete o resultado para a gestão.

Desafio extra:
Repita a simulação com reserva inicial maior e encontre, por
tentativa, a menor reserva (múltiplo de R$ 5.000) que mantém a
probabilidade de caixa negativo abaixo de 5%.
"""
import random
import statistics

MESES = 12
MENSALIDADE = 250.0
CUSTO_FIXO = 22_000.0
CUSTO_VAR = 40.0


def simular_trajetoria(rng, caixa_inicial):
    """Retorna (caixa final, houve caixa negativo?) de uma trajetória."""
    caixa = caixa_inicial
    negativo = False
    for _ in range(MESES):
        alunos = max(0, round(rng.gauss(120, 15)))
        inadimplencia = rng.uniform(0.03, 0.12)
        receita = alunos * MENSALIDADE * (1 - inadimplencia)
        custos = CUSTO_FIXO + alunos * CUSTO_VAR
        caixa += receita - custos
        if caixa < 0:
            negativo = True
    return caixa, negativo


def simular(caixa_inicial, n=10_000, semente=2026):
    rng = random.Random(semente)  # semente fixa = resultado reproduzível
    finais, falhas = [], 0
    for _ in range(n):
        final, neg = simular_trajetoria(rng, caixa_inicial)
        finais.append(final)
        falhas += neg
    return finais, falhas / n


def percentil(valores, p):
    ordenados = sorted(valores)
    return ordenados[int(p / 100 * (len(ordenados) - 1))]


if __name__ == "__main__":
    finais, p_neg = simular(5_000)
    p5 = percentil(finais, 5)
    print(f"Caixa final médio: R$ {statistics.mean(finais):,.2f}")
    print(f"Percentil 5% do caixa final: R$ {p5:,.2f}")
    print(f"VaR 95% (perda vs. caixa inicial): R$ {max(0, 5_000 - p5):,.2f}")
    print(f"P(caixa negativo em algum mês): {p_neg:.1%}")

    # Desafio extra: menor reserva com risco < 5%.
    reserva = 5_000
    while True:
        _, risco = simular(reserva)
        if risco < 0.05:
            break
        reserva += 5_000
    print(f"Menor reserva (múltiplo de 5 mil) com risco < 5%: R$ {reserva:,}")

    # Verificações: reprodutibilidade e coerência.
    assert simular(5_000)[1] == p_neg
    assert 0 <= p_neg <= 1 and reserva >= 5_000
    print("Todas as verificações passaram.")
