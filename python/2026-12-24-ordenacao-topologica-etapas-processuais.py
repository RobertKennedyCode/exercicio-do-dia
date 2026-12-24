"""
Exercício: ordenação topológica de etapas de um processo (Direito)
Nível: avançado

Enunciado:
Um escritório fictício modela as etapas de um processo como um grafo
dirigido: cada etapa só pode começar depois de suas dependências.
  a) Implemente o algoritmo de Kahn para devolver uma ordem válida.
  b) Se houver ciclo (dependência circular), levante ValueError
     informando as etapas envolvidas.
  c) Calcule o caminho crítico: a menor duração total, supondo que etapas
     independentes possam ocorrer em paralelo.
Todos os dados são fictícios.

Desafio extra:
Devolva todas as ordens topológicas possíveis (backtracking) para um grafo
pequeno e confira que a ordem de (a) está entre elas.
"""
from collections import deque


def ordenar(dependencias: dict[str, list[str]]) -> list[str]:
    """Algoritmo de Kahn. dependencias[x] = etapas que devem vir antes de x."""
    # Garante que toda etapa citada exista como chave.
    etapas = set(dependencias)
    for deps in dependencias.values():
        etapas.update(deps)

    grau = {e: 0 for e in etapas}        # nº de pré-requisitos pendentes
    seguintes = {e: [] for e in etapas}  # quem depende de cada etapa
    for etapa, deps in dependencias.items():
        for d in deps:
            grau[etapa] += 1
            seguintes[d].append(etapa)

    # sorted(...) torna o resultado determinístico (empates em ordem alfabética).
    fila = deque(sorted(e for e, g in grau.items() if g == 0))
    ordem = []
    while fila:
        atual = fila.popleft()
        ordem.append(atual)
        for prox in sorted(seguintes[atual]):
            grau[prox] -= 1
            if grau[prox] == 0:
                fila.append(prox)

    if len(ordem) != len(etapas):
        # Quem sobrou com grau > 0 está em ciclo ou depende de um ciclo.
        presas = sorted(e for e, g in grau.items() if g > 0)
        raise ValueError(f"Dependência circular envolvendo: {presas}")
    return ordem


def caminho_critico(dependencias: dict[str, list[str]],
                    duracao: dict[str, int]) -> tuple[int, list[str]]:
    """Menor prazo total e um caminho que o determina (programação dinâmica)."""
    termino: dict[str, int] = {}
    anterior: dict[str, str | None] = {}
    for etapa in ordenar(dependencias):  # ordem topológica garante deps prontas
        deps = dependencias.get(etapa, [])
        if deps:
            pai = max(deps, key=lambda d: termino[d])
            inicio = termino[pai]
        else:
            pai, inicio = None, 0
        termino[etapa] = inicio + duracao[etapa]
        anterior[etapa] = pai

    fim = max(termino, key=termino.get)
    caminho = []
    e = fim
    while e is not None:
        caminho.append(e)
        e = anterior[e]
    return termino[fim], caminho[::-1]


def todas_as_ordens(dependencias: dict[str, list[str]]) -> list[list[str]]:
    """Desafio extra: enumera todas as ordens válidas por backtracking."""
    etapas = set(dependencias)
    for deps in dependencias.values():
        etapas.update(deps)
    resultado: list[list[str]] = []

    def buscar(parcial: list[str], feitas: set[str]) -> None:
        if len(parcial) == len(etapas):
            resultado.append(parcial[:])
            return
        for e in sorted(etapas - feitas):
            if all(d in feitas for d in dependencias.get(e, [])):
                parcial.append(e)
                feitas.add(e)
                buscar(parcial, feitas)
                feitas.remove(e)
                parcial.pop()

    buscar([], set())
    return resultado


if __name__ == "__main__":
    deps = {
        "peticao_inicial": [],
        "citacao": ["peticao_inicial"],
        "contestacao": ["citacao"],
        "pericia": ["citacao"],
        "audiencia": ["contestacao", "pericia"],
        "sentenca": ["audiencia"],
    }
    dias = {"peticao_inicial": 5, "citacao": 10, "contestacao": 15,
            "pericia": 30, "audiencia": 1, "sentenca": 20}

    ordem = ordenar(deps)
    print("Ordem válida:", ordem)
    assert ordem == ["peticao_inicial", "citacao", "contestacao",
                     "pericia", "audiencia", "sentenca"]

    total, caminho = caminho_critico(deps, dias)
    print("Prazo mínimo:", total, "dias | caminho:", caminho)
    # 5 + 10 + 30 (perícia, mais longa que a contestação) + 1 + 20 = 66
    assert total == 66 and "pericia" in caminho

    try:
        ordenar({"a": ["b"], "b": ["c"], "c": ["a"], "d": []})
    except ValueError as erro:
        print("Ciclo detectado:", erro)
    else:
        raise AssertionError("deveria detectar o ciclo")

    todas = todas_as_ordens(deps)
    print("Ordens possíveis:", len(todas))
    assert ordem in todas and len(todas) == 2  # contestação/perícia trocam
    print("Todos os testes passaram.")
