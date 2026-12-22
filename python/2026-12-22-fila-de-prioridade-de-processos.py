"""
Exercício: fila de prioridade com heapq para triagem de processos (Direito)
Nível: intermediário

Enunciado:
Um escritório fictício precisa decidir a ordem de análise de processos.
Cada processo tem número, prazo (data fatal), valor da causa e se há
pedido de urgência. A regra de prioridade é:
  1º) processos com urgência vêm antes;
  2º) depois, o prazo mais próximo;
  3º) em empate, o maior valor da causa;
  4º) por fim, a ordem de chegada.
Implemente uma fila de prioridade com o módulo heapq que:
  a) insira os processos conforme a regra;
  b) retire-os na ordem correta;
  c) informe quais estão com prazo vencido em relação a uma data de
     referência.

Desafio extra:
Permita "adiar" um processo (novo prazo) sem reconstruir toda a fila,
usando a técnica de remoção preguiçosa (lazy deletion).
"""
import heapq
import itertools
from dataclasses import dataclass
from datetime import date

HOJE = date(2026, 12, 22)


@dataclass(frozen=True)
class Processo:
    numero: str
    prazo: date
    valor: float
    urgente: bool


class FilaDeTriagem:
    """Fila de prioridade baseada em heap mínimo.

    O heap só compara tuplas; por isso a chave transforma a regra de
    prioridade em números onde "menor = mais prioritário".
    """

    def __init__(self):
        self._heap = []
        self._contador = itertools.count()  # desempate por ordem de chegada
        self._ativos = {}                   # numero -> entrada válida

    @staticmethod
    def _chave(p):
        # not urgente: False(0) < True(1) -> urgentes primeiro
        # prazo.toordinal(): datas viram inteiros comparáveis
        # -valor: inverte para que o maior valor saia primeiro
        return (not p.urgente, p.prazo.toordinal(), -p.valor)

    def inserir(self, p):
        entrada = (self._chave(p), next(self._contador), p)
        self._ativos[p.numero] = entrada
        heapq.heappush(self._heap, entrada)

    def adiar(self, numero, novo_prazo):
        """Desafio extra: marca a entrada antiga como obsoleta e insere outra."""
        antigo = self._ativos[numero][2]
        self.inserir(Processo(numero, novo_prazo, antigo.valor, antigo.urgente))

    def retirar(self):
        while self._heap:
            entrada = heapq.heappop(self._heap)
            p = entrada[2]
            if self._ativos.get(p.numero) is entrada:  # ignora obsoletas
                del self._ativos[p.numero]
                return p
        raise IndexError("fila vazia")

    def __len__(self):
        return len(self._ativos)


def vencidos(processos, referencia):
    return [p.numero for p in processos if p.prazo < referencia]


if __name__ == "__main__":
    processos = [
        Processo("0001/2026", date(2026, 12, 28), 15_000.0, False),
        Processo("0002/2026", date(2026, 12, 30), 90_000.0, True),
        Processo("0003/2026", date(2026, 12, 20), 5_000.0, False),
        Processo("0004/2026", date(2026, 12, 28), 40_000.0, False),
        Processo("0005/2026", date(2027, 1, 10), 2_000.0, True),
    ]

    fila = FilaDeTriagem()
    for p in processos:
        fila.inserir(p)

    # Desafio extra: adia o processo 0003 para 2027-01-05.
    fila.adiar("0003/2026", date(2027, 1, 5))

    ordem = []
    while len(fila):
        ordem.append(fila.retirar().numero)
    print("Ordem de análise:", ordem)
    print("Vencidos em", HOJE, "(antes do adiamento):", vencidos(processos, HOJE))

    # Verificações automáticas da lógica.
    assert ordem == ["0002/2026", "0005/2026", "0004/2026", "0001/2026", "0003/2026"]
    assert vencidos(processos, HOJE) == ["0003/2026"]
    print("Todas as verificações passaram.")
