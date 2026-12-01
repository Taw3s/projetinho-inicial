"""
Modelos e estruturas de dados (v0-fluxo.md — Seções 2 e 3).

Responsabilidade deste arquivo:
- Definir como uma Pessoa é representada no código (ex.: dataclass, classe ou dicionário),
  guardando apenas os fatos (nunca resultados prontos como sequência ou dívida):
  - Nome da pessoa
  - Data de entrada no desafio
  - Dia da semana da folga (fixo na v0)
  - Lista/conjunto de datas dos dias cumpridos
  - Quantidade de Cocas pagas
- Definir os possíveis estados de um dia (ex.: Enum ou constantes):
  - Folga
  - Cumprido
  - Pendente
  - Descumprido

Pendências do v0-fluxo.md que afetam este arquivo:
- Pendência 6: garantir que a mesma data não entre duas vezes em "dias cumpridos".
"""
