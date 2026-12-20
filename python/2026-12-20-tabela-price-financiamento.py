"""
Exercício: cronograma de financiamento pela Tabela Price (negócios)
Nível: intermediário

Enunciado:
Uma empresa fictícia financia a compra de equipamentos no valor de
R$ 48.000,00, em 12 parcelas mensais, com juros compostos de 1,8% ao mês
(sistema Price: parcelas fixas).

a) Calcule o valor da parcela fixa.
b) Monte o cronograma: para cada mês, juros, amortização e saldo devedor.
c) Verifique que o saldo final é zero e que a soma das amortizações
   é igual ao valor financiado.
d) Informe o total de juros pagos.
"""
from decimal import Decimal, ROUND_HALF_UP

CENTAVO = Decimal("0.01")


def arredonda(valor: Decimal) -> Decimal:
    """Arredonda para centavos (regra comercial: meio para cima)."""
    return valor.quantize(CENTAVO, rounding=ROUND_HALF_UP)


def parcela_price(principal: Decimal, taxa: Decimal, n: int) -> Decimal:
    """PMT = P * i / (1 - (1 + i)^-n)"""
    fator = 1 - (1 + taxa) ** (-n)
    return arredonda(principal * taxa / fator)


def cronograma(principal: Decimal, taxa: Decimal, n: int):
    pmt = parcela_price(principal, taxa, n)
    saldo = principal
    linhas = []
    for mes in range(1, n + 1):
        juros = arredonda(saldo * taxa)
        # Na última parcela ajustamos o pagamento para zerar o saldo
        # (os arredondamentos mensais deixam alguns centavos de diferença).
        pagamento = pmt if mes < n else saldo + juros
        amortizacao = pagamento - juros
        saldo = saldo - amortizacao
        linhas.append((mes, pagamento, juros, amortizacao, saldo))
    return pmt, linhas


if __name__ == "__main__":
    P, i, n = Decimal("48000.00"), Decimal("0.018"), 12
    pmt, tabela = cronograma(P, i, n)

    print(f"Parcela fixa: R$ {pmt}")
    print(f"{'Mês':>3} {'Parcela':>10} {'Juros':>10} {'Amort.':>10} {'Saldo':>10}")
    for mes, pag, j, a, s in tabela:
        print(f"{mes:>3} {pag:>10} {j:>10} {a:>10} {s:>10}")

    total_juros = sum(l[2] for l in tabela)
    total_amort = sum(l[3] for l in tabela)
    print(f"\nTotal de juros: R$ {total_juros}")

    # c) Verificações
    assert tabela[-1][4] == 0, "saldo final deve ser zero"
    assert total_amort == P, "amortizações devem somar o principal"
    # conferência independente com float: 48000*0.018/(1-1.018**-12) = 4483,29
    assert abs(float(pmt) - 48000 * 0.018 / (1 - 1.018 ** -12)) < 0.01
    print("Verificações OK.")

"""
Desafio extra:
Implemente o Sistema de Amortização Constante (SAC) com os mesmos dados e
compare o total de juros pago nos dois sistemas. Qual é mais barato? E em
qual deles a primeira parcela é maior?
"""
