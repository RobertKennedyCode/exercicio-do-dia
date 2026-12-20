"""
Exercício: frequência de palavras em ementas (Direito)
Nível: básico

Enunciado:
Um escritório fictício quer saber quais termos mais aparecem em um
conjunto de ementas (textos inventados para este exercício).
Escreva um programa que:
a) converta o texto para minúsculas e separe as palavras, ignorando
   pontuação;
b) remova palavras comuns (stopwords) como "de", "a", "o", "em";
c) conte a frequência de cada termo com um dicionário;
d) mostre os 5 termos mais frequentes.
"""
import re
from collections import Counter

EMENTAS = [
    "Contrato de prestação de serviços. Inadimplemento da obrigação de pagar.",
    "Responsabilidade civil. Dano moral em contrato de consumo.",
    "Contrato de locação. Rescisão por inadimplemento e multa contratual.",
    "Consumo: vício do produto e dano material, com direito à restituição.",
]

STOPWORDS = {"de", "da", "do", "a", "o", "e", "em", "por", "com", "à", "para"}


def termos(texto: str) -> list[str]:
    # \w+ captura letras (inclusive acentuadas) e dígitos; pontuação é descartada
    palavras = re.findall(r"\w+", texto.lower())
    return [p for p in palavras if p not in STOPWORDS]


def frequencia_manual(lista: list[str]) -> dict[str, int]:
    """Versão com dicionário puro, para entender o mecanismo."""
    freq: dict[str, int] = {}
    for p in lista:
        freq[p] = freq.get(p, 0) + 1
    return freq


if __name__ == "__main__":
    todos = [t for e in EMENTAS for t in termos(e)]
    freq = frequencia_manual(todos)

    # d) ordena por frequência (desc) e, em empate, por ordem alfabética
    top5 = sorted(freq.items(), key=lambda kv: (-kv[1], kv[0]))[:5]
    for termo, qtd in top5:
        print(f"{termo:<15} {qtd}")

    # Conferência com collections.Counter
    assert freq == dict(Counter(todos))
    assert top5[0] == ("contrato", 3)
    print("Verificações OK.")

"""
Desafio extra:
Em vez de contar palavras isoladas, conte bigramas (pares de palavras
consecutivas, como "dano moral") e descubra quais expressões se repetem.
"""
