"""
Exercício: contagem de prazo em dias úteis (cenário jurídico fictício)
Nível: avançado

Enunciado:
Um escritório (fictício) precisa calcular o vencimento de prazos contados em
dias úteis. Regras deste exercício:
  - o dia da intimação NÃO conta; a contagem começa no primeiro dia útil seguinte;
  - sábados, domingos e feriados da lista fornecida não contam;
  - se o último dia cair em dia não útil, o vencimento é o primeiro dia útil seguinte
    (já garantido, pois só contamos dias úteis).
Implemente `vencimento(intimacao, prazo, feriados)` e `dias_uteis_entre(inicio, fim, feriados)`.
Atenção: feriados fictícios; não use para prazos reais.
"""
from datetime import date, timedelta

FERIADOS = {date(2026, 12, 25), date(2027, 1, 1)}  # lista fictícia de exemplo


def eh_util(dia, feriados):
    # weekday(): segunda=0 ... domingo=6
    return dia.weekday() < 5 and dia not in feriados


def vencimento(intimacao, prazo, feriados):
    if prazo < 1:
        raise ValueError("prazo deve ser >= 1")
    dia = intimacao
    contados = 0
    while contados < prazo:
        dia += timedelta(days=1)   # o dia da intimação não conta
        if eh_util(dia, feriados):
            contados += 1
    return dia


def dias_uteis_entre(inicio, fim, feriados):
    """Dias úteis em (inicio, fim], exclui o início e inclui o fim."""
    total, dia = 0, inicio
    while dia < fim:
        dia += timedelta(days=1)
        total += eh_util(dia, feriados)
    return total


if __name__ == "__main__":
    # Intimação na sexta 18/12/2026, prazo de 15 dias úteis
    v = vencimento(date(2026, 12, 18), 15, FERIADOS)
    print("Vencimento:", v.strftime("%d/%m/%Y"), v.strftime("%A"))

    # Verificações
    assert vencimento(date(2026, 12, 18), 1, FERIADOS) == date(2026, 12, 21)   # pula o fim de semana
    assert vencimento(date(2026, 12, 24), 1, FERIADOS) == date(2026, 12, 28)   # pula 25/12 e o fim de semana
    assert v == date(2027, 1, 12)
    # Consistência: a contagem entre intimação e vencimento deve voltar ao prazo
    assert dias_uteis_entre(date(2026, 12, 18), v, FERIADOS) == 15
    print("Todas as verificações passaram.")

# Desafio extra:
# Inclua "recesso" (ex.: de 20/12 a 20/01 sem contagem) como intervalo de datas
# e generalize eh_util para aceitar uma lista de intervalos suspensos.
