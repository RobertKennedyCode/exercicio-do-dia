"""
Exercício: intervalo de confiança por bootstrap para o ganho de aprendizagem
Nível: avançado

Enunciado:
Uma escola (fictícia) aplicou o mesmo teste, antes e depois de uma oficina
de reforço, a 12 estudantes. As notas são pareadas: a posição i das duas
listas se refere ao mesmo estudante.

Antes:  5.0, 6.0, 4.5, 7.0, 5.5, 6.5, 3.0, 8.0, 5.0, 6.0, 4.0, 7.5
Depois: 6.0, 6.5, 6.0, 7.0, 7.0, 6.0, 5.5, 8.5, 6.0, 7.5, 4.5, 8.0

1. Calcule o ganho médio (depois - antes).
2. Construa um intervalo de confiança de 95% para o ganho médio usando o
   método bootstrap percentil, com 10.000 reamostragens.
3. O que o intervalo permite (e o que não permite) concluir?

Todos os dados são fictícios. Usa apenas a biblioteca padrão do Python.
"""
import random
from statistics import mean

antes = [5.0, 6.0, 4.5, 7.0, 5.5, 6.5, 3.0, 8.0, 5.0, 6.0, 4.0, 7.5]
depois = [6.0, 6.5, 6.0, 7.0, 7.0, 6.0, 5.5, 8.5, 6.0, 7.5, 4.5, 8.0]

# Como os dados são pareados, analisamos a diferença de cada estudante.
# Reamostrar "antes" e "depois" separadamente destruiria esse vínculo.
ganhos = [d - a for a, d in zip(antes, depois)]
ganho_medio = mean(ganhos)


def ic_bootstrap(dados, repeticoes=10_000, confianca=0.95, semente=42):
    """Intervalo de confiança percentil para a média."""
    gerador = random.Random(semente)  # semente fixa: resultado reprodutível
    n = len(dados)

    # Cada repetição sorteia n valores COM reposição e guarda a média
    medias = sorted(
        mean(gerador.choices(dados, k=n)) for _ in range(repeticoes)
    )

    # Corta a mesma proporção em cada cauda (2,5% quando a confiança é 95%)
    cauda = (1 - confianca) / 2
    inferior = medias[int(cauda * repeticoes)]
    superior = medias[int((1 - cauda) * repeticoes) - 1]
    return inferior, superior


inferior, superior = ic_bootstrap(ganhos)

print(f"Ganho médio: {ganho_medio:.2f} ponto(s)")
print(f"IC 95% (bootstrap): [{inferior:.2f}; {superior:.2f}]")

# Interpretação:
# - Se o intervalo inteiro está acima de zero, os dados são compatíveis com
#   um ganho médio positivo.
# - Isso NÃO prova que a oficina causou o ganho: não há grupo de controle, e
#   os estudantes podem ter melhorado por familiaridade com o teste ou pelas
#   aulas regulares.
# - Com apenas 12 observações, o bootstrap percentil tende a produzir um
#   intervalo um pouco estreito demais. Leia o resultado com cautela.

# Desafio extra:
# Calcule o intervalo com a distribuição t de Student (11 graus de liberdade,
# t crítico aproximado de 2,201) e compare com o resultado do bootstrap.
