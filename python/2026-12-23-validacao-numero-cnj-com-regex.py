"""
Exercício: regex e dígito verificador de numeração única (Direito)
Nível: avançado

Enunciado:
A numeração única de processos judiciais segue o formato
NNNNNNN-DD.AAAA.J.TR.OOOO. O dígito verificador DD é obtido pelo
módulo 97 (base 10, ISO 7064): DD = 98 - ((NNNNNNN AAAA J TR OOOO 00)
mod 97). Os números abaixo são FICTÍCIOS, gerados pelo próprio código.
  a) Escreva uma regex que extraia os números de um texto.
  b) Escreva calcular_dv(...) conforme a fórmula acima.
  c) Valide cada número extraído e separe válidos e inválidos.
"""
import re

# a) Grupos nomeados facilitam o acesso aos campos
PADRAO = re.compile(
    r"\b(?P<seq>\d{7})-(?P<dv>\d{2})\.(?P<ano>\d{4})\."
    r"(?P<j>\d)\.(?P<tr>\d{2})\.(?P<orgao>\d{4})\b"
)


# b) Cálculo do dígito verificador
def calcular_dv(seq: str, ano: str, j: str, tr: str, orgao: str) -> str:
    base = int(f"{seq}{ano}{j}{tr}{orgao}00")  # DD entra como "00"
    return f"{98 - base % 97:02d}"


def montar(seq: str, ano: str, j: str, tr: str, orgao: str) -> str:
    dv = calcular_dv(seq, ano, j, tr, orgao)
    return f"{seq}-{dv}.{ano}.{j}.{tr}.{orgao}"


# Gera números fictícios válidos e um inválido (DD adulterado)
valido1 = montar("1234567", "2026", "8", "18", "0001")
valido2 = montar("0000321", "2025", "8", "18", "0050")
invalido = "1234567-00.2026.8.18.0001"
assert invalido != valido1  # garante que o DD '00' realmente está errado

texto = f"""Autos {valido1} em andamento; ver também {valido2}.
Número digitado errado: {invalido}. Código sem relação: 12345-6."""

# c) finditer devolve cada ocorrência; groupdict() traz os campos
validos, invalidos = [], []
for m in PADRAO.finditer(texto):
    campos = m.groupdict()
    esperado = calcular_dv(campos["seq"], campos["ano"], campos["j"],
                           campos["tr"], campos["orgao"])
    (validos if campos["dv"] == esperado else invalidos).append(m.group())

print("Válidos:", validos)
print("Inválidos:", invalidos)

assert validos == [valido1, valido2]
assert invalidos == [invalido]
print("Todas as verificações passaram.")

"""
Desafio extra:
Aceite também números sem pontuação (20 dígitos corridos), normalize-os
para o formato com pontuação e valide o resultado.
"""
