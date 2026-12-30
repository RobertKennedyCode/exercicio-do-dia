"""
Exercício: pipeline com geradores e itertools.groupby (Direito)
Nível: intermediário

Enunciado:
Um escritório fictício recebe, todo dia, um fluxo de publicações de diário
oficial no formato texto: "AAAA-MM-DD;processo;tipo;prazo_em_dias".
Algumas linhas vêm malformadas (campos faltando, data inválida, prazo não
numérico). Construa um pipeline lazy (com geradores) que:
  a) leia as linhas uma a uma, sem carregar tudo na memória;
  b) descarte e conte as linhas inválidas;
  c) calcule a data final de cada prazo (data + prazo, em dias corridos);
  d) agrupe por tipo de publicação e mostre, para cada tipo, a quantidade
     e o prazo final mais próximo.
Todos os dados são fictícios.

Desafio extra:
Acrescente um estágio que ignore publicações duplicadas (mesmo processo e
mesmo tipo na mesma data), mantendo só a primeira ocorrência, e confirme
que o pipeline continua lazy (sem criar listas intermediárias).
"""

from datetime import date, timedelta
from itertools import groupby

# Dados fictícios (poderiam vir de um arquivo aberto linha a linha).
LINHAS = [
    "2026-12-01;0001234-56.2026.8.18.0001;intimacao;15",
    "2026-12-02;0007777-10.2026.8.18.0002;sentenca;15",
    "2026-12-02;0001234-56.2026.8.18.0001;despacho;5",
    "linha quebrada sem separadores",
    "2026-13-40;0009999-00.2026.8.18.0003;intimacao;10",   # data inválida
    "2026-12-03;0004321-98.2026.8.18.0001;intimacao;dez",   # prazo inválido
    "2026-12-03;0004321-98.2026.8.18.0001;intimacao;10",
    "2026-12-04;0005555-22.2026.8.18.0004;despacho;5",
    "2026-12-05;0007777-10.2026.8.18.0002;sentenca;30",
]


class Contador:
    """Guarda quantas linhas inválidas foram descartadas."""
    invalidas = 0


def interpretar(linhas, contador):
    """Estágio 1: transforma texto em dicionário; descarta o que for inválido."""
    for linha in linhas:                       # yield => geração sob demanda
        partes = linha.split(";")
        if len(partes) != 4:
            contador.invalidas += 1
            continue
        data_txt, processo, tipo, prazo_txt = partes
        try:
            data = date.fromisoformat(data_txt)
            prazo = int(prazo_txt)
        except ValueError:
            contador.invalidas += 1
            continue
        yield {"data": data, "processo": processo, "tipo": tipo, "prazo": prazo}


def calcular_prazo_final(publicacoes):
    """Estágio 2: acrescenta a data final (dias corridos)."""
    for pub in publicacoes:
        yield {**pub, "final": pub["data"] + timedelta(days=pub["prazo"])}


def resumir_por_tipo(publicacoes):
    """Estágio final: groupby exige entrada ORDENADA pela chave do grupo.
    Aqui sorted() materializa a lista, pois agrupar exige ver todos os itens."""
    ordenadas = sorted(publicacoes, key=lambda p: p["tipo"])
    for tipo, grupo in groupby(ordenadas, key=lambda p: p["tipo"]):
        itens = list(grupo)                     # o grupo é consumido uma única vez
        mais_proximo = min(itens, key=lambda p: p["final"])
        yield tipo, len(itens), mais_proximo["final"], mais_proximo["processo"]


def main():
    contador = Contador()
    fluxo = interpretar(LINHAS, contador)
    fluxo = calcular_prazo_final(fluxo)
    # Até aqui nada foi processado: geradores só trabalham quando consumidos.
    resultado = list(resumir_por_tipo(fluxo))

    print("Resumo por tipo de publicação")
    for tipo, qtd, final, processo in resultado:
        print(f"  {tipo:<10} qtd={qtd}  prazo mais próximo={final}  ({processo})")
    print(f"Linhas inválidas descartadas: {contador.invalidas}")

    # Verificações automáticas (a execução falha se algo estiver errado).
    esperado = {
        "despacho": (2, date(2026, 12, 7), "0001234-56.2026.8.18.0001"),
        "intimacao": (2, date(2026, 12, 13), "0004321-98.2026.8.18.0001"),
        "sentenca": (2, date(2026, 12, 17), "0007777-10.2026.8.18.0002"),
    }
    # intimacao: 2026-12-01 + 15 = 12-16 e 2026-12-03 + 10 = 12-13 -> mais próximo 12-13
    obtido = {t: (q, f, p) for t, q, f, p in resultado}
    assert obtido == esperado, obtido
    assert contador.invalidas == 3


if __name__ == "__main__":
    main()
