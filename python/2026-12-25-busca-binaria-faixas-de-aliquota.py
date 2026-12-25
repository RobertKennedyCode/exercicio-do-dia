"""
Exercício: busca binária (bisect) em faixas de alíquota progressiva (Negócios/Direito)
Nível: intermediário

Enunciado:
Uma tabela fictícia de contribuição municipal tem alíquota progressiva por
faixa de renda mensal:
    até 2.000,00         ->  0%
    de 2.000,01 a 4.000  ->  8%
    de 4.000,01 a 8.000  -> 12%
    acima de 8.000       -> 20%
  a) Escreva `aliquota(renda)` usando busca binária (módulo bisect), sem
     percorrer a tabela com vários if/elif.
  b) Escreva `contribuicao(renda)` que aplica cada alíquota apenas à parcela
     da renda dentro de sua faixa (cálculo marginal, como no imposto de renda).
  c) Valide com testes (assert), incluindo os valores exatamente nos limites.
Todos os dados são fictícios.

Desafio extra:
Escreva `renda_para_contribuicao(valor)`, que inverte a função: dada uma
contribuição desejada, devolve a renda correspondente. Dica: a função é
crescente e linear por partes; use as contribuições acumuladas no início de
cada faixa.
"""
from bisect import bisect_left
from decimal import Decimal as D

# Limites superiores de cada faixa (inclusivos) e alíquotas de cada faixa.
# Há uma alíquota a mais que limites: a última vale para "acima de 8.000".
LIMITES = [D("2000"), D("4000"), D("8000")]
ALIQUOTAS = [D("0"), D("0.08"), D("0.12"), D("0.20")]


def aliquota(renda: D) -> D:
    """Alíquota da faixa em que a renda cai.

    bisect_left devolve o índice da primeira posição em que `renda` poderia
    ser inserida mantendo a lista ordenada. Com bisect_left, uma renda igual
    ao limite fica À ESQUERDA dele, ou seja, na faixa de baixo, o que
    corresponde a "até 2.000,00 inclusive". Complexidade O(log n).
    """
    return ALIQUOTAS[bisect_left(LIMITES, renda)]


def contribuicao(renda: D) -> D:
    """Contribuição marginal: cada alíquota incide só sobre sua parcela."""
    total = D("0")
    inferior = D("0")
    for limite, aliq in zip(LIMITES + [None], ALIQUOTAS):
        if renda <= inferior:
            break
        # Parcela da renda dentro da faixa [inferior, limite].
        topo = renda if limite is None else min(renda, limite)
        total += (topo - inferior) * aliq
        if limite is not None:
            inferior = limite
    return total.quantize(D("0.01"))


def _acumulado_no_inicio_de_cada_faixa() -> list[D]:
    """Contribuição acumulada ao atingir cada limite (usada no desafio)."""
    return [contribuicao(l) for l in LIMITES]


def renda_para_contribuicao(valor: D) -> D:
    """Desafio: inverte contribuicao() para um valor desejado."""
    acumulados = _acumulado_no_inicio_de_cada_faixa()
    # Em qual faixa o valor desejado cai? Mesma ideia de busca binária.
    i = bisect_left(acumulados, valor)
    inferior = D("0") if i == 0 else LIMITES[i - 1]
    base = D("0") if i == 0 else acumulados[i - 1]
    aliq = ALIQUOTAS[i]
    if aliq == 0:
        raise ValueError("faixa isenta: qualquer renda até 2.000 gera 0")
    return (inferior + (valor - base) / aliq).quantize(D("0.01"))


if __name__ == "__main__":
    # a) alíquota por faixa, incluindo os limites exatos
    assert aliquota(D("0")) == D("0")
    assert aliquota(D("2000")) == D("0")        # limite inclusivo
    assert aliquota(D("2000.01")) == D("0.08")
    assert aliquota(D("4000")) == D("0.08")
    assert aliquota(D("8000")) == D("0.12")
    assert aliquota(D("8000.01")) == D("0.20")

    # b) contribuição marginal (conferida à mão)
    assert contribuicao(D("1500")) == D("0.00")
    assert contribuicao(D("3000")) == D("80.00")       # 1000 * 8%
    assert contribuicao(D("4000")) == D("160.00")      # 2000 * 8%
    assert contribuicao(D("6000")) == D("400.00")      # 160 + 2000*12%
    assert contribuicao(D("8000")) == D("640.00")      # 160 + 4000*12%
    assert contribuicao(D("10000")) == D("1040.00")    # 640 + 2000*20%

    # Desafio: ida e volta
    for r in ("2500", "5000", "8000", "12345.67"):
        c = contribuicao(D(r))
        assert abs(contribuicao(renda_para_contribuicao(c)) - c) <= D("0.01")

    for r in ("1500", "3000", "6000", "10000"):
        print(f"renda {r:>6}: alíquota da faixa {aliquota(D(r)):.0%}, "
              f"contribuição R$ {contribuicao(D(r))}")
    print("Todos os testes passaram.")
