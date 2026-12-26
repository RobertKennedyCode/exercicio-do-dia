"""
Exercício: pilha para checar delimitadores balanceados em cláusulas (Direito)
Nível: básico

Enunciado:
Um sistema fictício de redação de contratos precisa conferir se os
parênteses (), colchetes [] e chaves {} de uma cláusula estão fechados na
ordem correta. Escreva uma função `balanceado(texto)` que devolva True
quando todos os delimitadores estão corretos e False caso contrário.
Letras, números e demais símbolos devem ser ignorados.
Todos os textos são fictícios.

Desafio extra:
Em vez de True/False, devolva a posição (índice) do primeiro erro, ou -1
se o texto estiver correto. Trate também delimitadores abertos e nunca
fechados.
"""

PARES = {")": "(", "]": "[", "}": "{"}
ABRE = set(PARES.values())


def balanceado(texto: str) -> bool:
    pilha = []  # guarda os delimitadores de abertura ainda pendentes
    for c in texto:
        if c in ABRE:
            pilha.append(c)               # abriu: empilha
        elif c in PARES:
            # fechou: precisa haver algo na pilha e ser o par correto
            if not pilha or pilha.pop() != PARES[c]:
                return False
    return not pilha                      # sobrou algo aberto? então falhou


# Desafio extra: posição do primeiro erro
def primeiro_erro(texto: str) -> int:
    pilha = []  # pares (delimitador, índice)
    for i, c in enumerate(texto):
        if c in ABRE:
            pilha.append((c, i))
        elif c in PARES:
            if not pilha or pilha.pop()[0] != PARES[c]:
                return i
    return pilha[0][1] if pilha else -1   # primeiro aberto sem fechamento


if __name__ == "__main__":
    casos = [
        ("O valor (parcelas [mensais] de {R$ 100}) será pago", True),
        ("Cláusula 3 (prazo [30 dias)]", False),
        ("Multa {10% (sobre o saldo}", False),
        ("Sem delimitadores", True),
        ("Fecha sem abrir)", False),
        ("Abre e não fecha (", False),
    ]
    for texto, esperado in casos:
        r = balanceado(texto)
        print(f"{r!s:5} | {texto}")
        assert r == esperado, texto
    assert primeiro_erro("a (b [c) d") == 7
    assert primeiro_erro("x (y") == 2
    assert primeiro_erro("(ok)") == -1
    print("Todos os testes passaram.")
