"""
Exercício: dataclasses, ordenação e filtros com prazos de contratos (Direito)
Nível: básico

Enunciado:
Um escritório fictício controla contratos com a data de vencimento.
Crie uma dataclass Contrato (codigo, cliente, vencimento, valor) e:
  a) ordene os contratos pelo vencimento mais próximo;
  b) liste os que vencem em até 30 dias a partir de uma data de
     referência;
  c) some o valor total por cliente (use dict/defaultdict);
  d) implemente o método dias_para_vencer(hoje).
Todos os dados são fictícios.
"""
from collections import defaultdict
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)  # frozen=True deixa o objeto imutável
class Contrato:
    codigo: str
    cliente: str
    vencimento: date
    valor: float

    def dias_para_vencer(self, hoje: date) -> int:
        """Diferença em dias; negativa se já venceu."""
        return (self.vencimento - hoje).days


contratos = [
    Contrato("C-001", "Alfa Ltda", date(2027, 1, 10), 12000.0),
    Contrato("C-002", "Beta SA", date(2026, 12, 30), 8500.0),
    Contrato("C-003", "Alfa Ltda", date(2027, 3, 1), 4300.0),
    Contrato("C-004", "Gama ME", date(2026, 12, 20), 2000.0),
    Contrato("C-005", "Beta SA", date(2027, 1, 22), 9900.0),
]
HOJE = date(2026, 12, 23)

# a) sorted com key: usa o campo vencimento como critério
por_vencimento = sorted(contratos, key=lambda c: c.vencimento)
print("Ordem:", [c.codigo for c in por_vencimento])

# b) Contratos a vencer em até 30 dias (0 <= dias <= 30); vencidos ficam de fora
proximos = [c for c in contratos if 0 <= c.dias_para_vencer(HOJE) <= 30]
print("Vencem em 30 dias:", [c.codigo for c in proximos])

# c) Total por cliente
total = defaultdict(float)
for c in contratos:
    total[c.cliente] += c.valor
print("Total por cliente:", dict(total))

# Verificações automáticas
assert [c.codigo for c in por_vencimento] == ["C-004", "C-002", "C-001", "C-005", "C-003"]
assert [c.codigo for c in proximos] == ["C-001", "C-002", "C-005"]  # C-005 vence em exatamente 30 dias
assert total["Alfa Ltda"] == 16300.0 and total["Beta SA"] == 18400.0
assert contratos[3].dias_para_vencer(HOJE) == -3  # já vencido
print("Todas as verificações passaram.")

"""
Desafio extra:
Adicione o campo situacao calculado (property) com 'vencido', 'urgente'
(até 7 dias) ou 'regular', e agrupe os contratos por situação.
"""
