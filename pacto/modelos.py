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
# Ferramentas que já vêm no Python:
# - date: representa uma data (ano, mês, dia)
# - dataclass: cria um molde de dados automaticamente (sem precisar escrever __init__ na mão)
# - Enum: cria uma lista fixa de opções válidas (evita erros de digitação em textos)
from datetime import date
from dataclasses import dataclass
from enum import Enum

# Lista fixa com os 4 únicos estados possíveis para um dia no pacto.
# Usar Enum garante que todos os arquivos falem a mesma "língua" (ex.: EstadosPessoa.FOLGA).
class EstadosPessoa(Enum):
  FOLGA = "folga"
  CUMPRIDO = "cumprido"
  PENDENTE = "pendente"
  DESCUMPRIDO = "descumprido"

# Molde que guarda apenas os fatos de cada pessoa do grupo.
# Sequência e dívida NÃO ficam salvas aqui — são sempre calculadas na hora.
@dataclass  
class Pessoa:
  nome: str                   # Nome da pessoa (texto)
  data_entrada: date          # Dia em que a pessoa entrou no pacto
  dia_da_semana_folga: int    # Dia da folga em número: 0=segunda, 1=terça ... 6=domingo
  dias_cumpridos: set[date]   # Conjunto de datas cumpridas (set não permite datas repetidas)
  cocas_pagas: int = 0        # Quantas Cocas já pagou (começa em 0 se ninguém informar)




