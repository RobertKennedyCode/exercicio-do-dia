"""
Exercício: curva ABC de produtos de uma papelaria fictícia
Nível: intermediário

Enunciado:
Uma papelaria (fictícia) quer saber quais produtos concentram o faturamento.
Dada a lista (produto, faturamento), classifique cada item:
  - A: itens que, em ordem decrescente, acumulam até 80% do faturamento;
  - B: os que levam o acumulado até 95%;
  - C: os demais.
Regra: a classe é decidida pelo percentual acumulado ANTES do item
(o item que cruza o limite ainda fica na classe anterior). Imprima uma tabela e retorne a classificação em um dicionário.
"""


def curva_abc(faturamento, limite_a=0.80, limite_b=0.95):
    """Retorna lista de (produto, valor, pct_acumulado, classe), ordenada por valor."""
    if not faturamento:
        return []
    total = sum(faturamento.values())
    # Ordena do maior para o menor faturamento
    ordenados = sorted(faturamento.items(), key=lambda par: par[1], reverse=True)

    resultado = []
    acumulado = 0.0
    for produto, valor in ordenados:
        # Percentual acumulado ANTES deste item: decide a classe pelo ponto de partida,
        # assim o item que "cruza" o limite ainda fica na classe anterior.
        antes = acumulado / total
        acumulado += valor
        if antes < limite_a:
            classe = "A"
        elif antes < limite_b:
            classe = "B"
        else:
            classe = "C"
        resultado.append((produto, valor, round(acumulado / total * 100, 1), classe))
    return resultado


if __name__ == "__main__":
    # Dados inteiramente fictícios (R$)
    vendas = {
        "Caderno": 5000, "Caneta": 2500, "Mochila": 1200, "Lápis": 600,
        "Borracha": 300, "Régua": 250, "Cola": 100, "Clipes": 50,
    }
    tabela = curva_abc(vendas)
    print(f"{'Produto':<10}{'Valor':>8}{'% acum.':>9}  Classe")
    for produto, valor, pct, classe in tabela:
        print(f"{produto:<10}{valor:>8}{pct:>9}  {classe}")

    # Verificações automáticas
    classes = {p: c for p, _, _, c in tabela}
    assert classes["Caderno"] == "A" and classes["Caneta"] == "A"
    assert classes["Mochila"] == "A" and classes["Lápis"] == "B"
    assert classes["Borracha"] == "B" and classes["Régua"] == "C"
    assert classes["Clipes"] == "C"
    assert curva_abc({}) == []
    print("OK: todas as verificações passaram.")

"""
Resultado esperado (total = 10.000):
    Caderno   5000     50.0  A
    Caneta    2500     75.0  A
    Mochila   1200     87.0  A
    Lápis      600     93.0  B
    Borracha   300     96.0  B
    Régua      250     98.5  C
    Cola       100     99.5  C
    Clipes      50    100.0  C
(Mochila começa em 75% < 80%, então ainda é A; Borracha começa em 93% < 95%, então é B.)

Desafio extra:
1. Leia os dados de um CSV (módulo csv) e grave a classificação em outro CSV.
2. Faça os limites configuráveis por linha de comando (argparse).
3. Calcule quantos produtos e que % do faturamento cada classe representa.
"""
