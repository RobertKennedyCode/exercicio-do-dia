"""
Exercício: simulação de fila de atendimento com collections.deque (Educação)
Nível: intermediário

Enunciado:
A secretaria acadêmica fictícia de uma faculdade tem um guichê que atende
alunos por ordem de chegada (FIFO). Cada atendimento tem uma duração em
minutos. Dada uma lista de chegadas (aluno, minuto de chegada, duração),
simule o guichê e calcule, para cada aluno:
  a) o minuto em que o atendimento começou;
  b) o tempo de espera (início - chegada);
  c) o minuto em que terminou.
Depois, mostre o tempo médio de espera, a maior espera e o tempo
ocioso do guichê (minutos sem ninguém para atender entre atendimentos).
Todos os dados são fictícios.

Desafio extra:
Adapte a simulação para DOIS guichês: cada aluno que chega vai para o
guichê que ficar livre primeiro. Compare o tempo médio de espera.
"""

from collections import deque
import heapq

# Dados fictícios: (aluno, minuto de chegada, duração do atendimento)
CHEGADAS = [
    ("Ana", 0, 5),
    ("Bruno", 2, 8),
    ("Carla", 3, 4),
    ("Diego", 20, 6),
    ("Elisa", 21, 3),
    ("Fábio", 22, 10),
]


def simular_um_guiche(chegadas):
    """Simula um único guichê com fila FIFO e devolve os resultados."""
    # A fila guarda quem já chegou e ainda não foi atendido.
    # deque permite popleft() em O(1) (list.pop(0) seria O(n)).
    pendentes = deque(sorted(chegadas, key=lambda c: c[1]))
    relogio = 0          # minuto atual do guichê
    ocioso = 0           # minutos parados esperando alguém chegar
    resultados = []

    while pendentes:
        aluno, chegada, duracao = pendentes.popleft()
        if chegada > relogio:
            # Ninguém na fila: o guichê fica parado até o próximo chegar.
            ocioso += chegada - relogio
            relogio = chegada
        inicio = relogio
        fim = inicio + duracao
        resultados.append(
            {"aluno": aluno, "chegada": chegada, "inicio": inicio,
             "espera": inicio - chegada, "fim": fim}
        )
        relogio = fim
    return resultados, ocioso


def resumo(resultados):
    esperas = [r["espera"] for r in resultados]
    return sum(esperas) / len(esperas), max(esperas)


def simular_dois_guiches(chegadas, n_guiches=2):
    """Desafio extra: cada aluno vai ao guichê que ficar livre primeiro."""
    # Heap com o minuto em que cada guichê fica livre (menor primeiro).
    livres = [0] * n_guiches
    heapq.heapify(livres)
    resultados = []
    for aluno, chegada, duracao in sorted(chegadas, key=lambda c: c[1]):
        livre_em = heapq.heappop(livres)
        inicio = max(livre_em, chegada)
        fim = inicio + duracao
        heapq.heappush(livres, fim)
        resultados.append(
            {"aluno": aluno, "chegada": chegada, "inicio": inicio,
             "espera": inicio - chegada, "fim": fim}
        )
    return resultados


if __name__ == "__main__":
    res, ocioso = simular_um_guiche(CHEGADAS)
    print("Um guichê:")
    for r in res:
        print(f"  {r['aluno']:<6} chegou {r['chegada']:>2} | início {r['inicio']:>2}"
              f" | espera {r['espera']:>2} | fim {r['fim']:>2}")
    media, maior = resumo(res)
    print(f"  Espera média: {media:.2f} min | maior espera: {maior} min | ocioso: {ocioso} min")

    # Conferências automáticas (valores calculados à mão)
    assert [r["espera"] for r in res] == [0, 3, 10, 0, 5, 7]
    assert ocioso == 3 and maior == 10 and abs(media - 25 / 6) < 1e-9

    res2 = simular_dois_guiches(CHEGADAS)
    media2, maior2 = resumo(res2)
    print(f"\nDois guichês: espera média {media2:.2f} min | maior espera: {maior2} min")
    assert [r["espera"] for r in res2] == [0, 0, 2, 0, 0, 2]
    assert media2 < media
