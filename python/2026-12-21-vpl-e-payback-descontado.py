"""
Exercício: VPL e payback descontado de um investimento (negócios)
Nível: intermediário

Enunciado:
Uma escola fictícia avalia comprar equipamentos de laboratório por
R$ 50.000,00. O projeto gera fluxos de caixa líquidos anuais de
R$ 15.000, 18.000, 20.000, 16.000 e 12.000 (anos 1 a 5). A taxa mínima
de atratividade (TMA) é 10% ao ano.

a) Calcule o valor presente líquido (VPL).
b) Calcule o payback simples e o payback descontado (em anos, com
   interpolação linear dentro do ano).
c) Decida se o projeto é viável.
d) Mostre como o VPL muda para TMA de 5% a 20%.
"""

INVESTIMENTO = 50_000.0
FLUXOS = [15_000.0, 18_000.0, 20_000.0, 16_000.0, 12_000.0]
TMA = 0.10


def vpl(taxa, fluxos, investimento):
    """VPL = -investimento + soma(fluxo_t / (1+taxa)^t), t = 1..n."""
    return -investimento + sum(f / (1 + taxa) ** t for t, f in enumerate(fluxos, start=1))


def payback(fluxos, investimento, taxa=0.0):
    """Tempo até recuperar o investimento; taxa=0 dá o payback simples.

    Interpola linearmente dentro do ano em que o acumulado cruza zero.
    Retorna None se não houver recuperação no horizonte.
    """
    acumulado = -investimento
    for t, f in enumerate(fluxos, start=1):
        valor = f / (1 + taxa) ** t
        if acumulado + valor >= 0:
            return (t - 1) + (-acumulado) / valor
        acumulado += valor
    return None


# a) VPL
resultado = vpl(TMA, FLUXOS, INVESTIMENTO)
print(f"a) VPL a {TMA:.0%}: R$ {resultado:,.2f}")

# b) Paybacks
simples = payback(FLUXOS, INVESTIMENTO)
descontado = payback(FLUXOS, INVESTIMENTO, TMA)
print(f"b) Payback simples: {simples:.2f} anos | descontado: {descontado:.2f} anos")

# c) Decisão: VPL > 0 significa retorno acima da TMA
decisao = "viável (VPL > 0)" if resultado > 0 else "inviável (VPL <= 0)"
print(f"c) Projeto {decisao}")

# d) Sensibilidade à taxa
print("d) Sensibilidade:")
for pct in (5, 10, 15, 20):
    print(f"   TMA {pct:2d}% -> VPL R$ {vpl(pct / 100, FLUXOS, INVESTIMENTO):>10,.2f}")

# Conferência: valores calculados à mão para o fluxo do ano 1 e do ano 2
assert abs(15_000 / 1.10 - 13_636.3636) < 1e-3
assert abs(18_000 / 1.10**2 - 14_876.0331) < 1e-3
assert simples is not None and 2 < simples < 3

"""
Desafio extra:
Encontre a TIR (taxa que zera o VPL) por bisseção, sem bibliotecas, e
verifique que vpl(TIR) ~ 0. Depois discuta: por que a TIR pode ser
enganosa quando os fluxos mudam de sinal mais de uma vez?
"""
