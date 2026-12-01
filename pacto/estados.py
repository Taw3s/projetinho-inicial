"""
Regras de estado de um dia (v0-fluxo.md — Seção 3).

Responsabilidade deste arquivo:
- Dado uma pessoa, uma data específica e a data de `hoje`, decidir o estado daquele dia
  seguindo estritamente esta ordem de prioridade:
  1. Folga: o dia da semana da data é o dia da folga da pessoa (mesmo que tenha cumprido).
  2. Cumprido: a data está nos dias cumpridos da pessoa.
  3. Pendente: não é folga, não foi cumprido e a data é `hoje`.
  4. Descumprido: não é folga, não foi cumprido e a data é anterior a `hoje`.

Pendências do v0-fluxo.md que afetam este arquivo:
- Pendência 1: definir se quem entra e não cumpre no dia da entrada fica como Descumprido ou não.
- Pendência 4: receber `hoje` como parâmetro para facilitar os testes.
"""
# Importa o tipo `date` (datas do Python) e o arquivo `modelos.py` com o apelido `md`
from datetime import date
from pacto import modelos as md

# Função que recebe uma pessoa, a data que queremos avaliar e a data de "hoje",
# e devolve um dos 4 estados definidos em EstadosPessoa.
def estado_pessoa(pessoa: md.Pessoa, data: date, hoje: date) -> md.EstadosPessoa:
  """
  Decide o estado de um dia para uma pessoa.
  """
 
  estado_do_dia = md.EstadosPessoa.PENDENTE

  # 1ª prioridade: se o dia da semana da data (0=seg ... 6=dom) for a folga da pessoa,
  # o dia é sempre FOLGA — mesmo que ela tenha cumprido.
  if data.weekday() == pessoa.dia_da_semana_folga:
    estado_do_dia = md.EstadosPessoa.FOLGA

  # 2ª prioridade: não é folga; verifica se a data está dentro do conjunto de dias cumpridos.
  elif data in pessoa.dias_cumpridos:
    estado_do_dia = md.EstadosPessoa.CUMPRIDO

  # 3ª prioridade: não é folga nem foi cumprido, mas ainda é hoje (dá tempo de cumprir).
  elif data == hoje:
    estado_do_dia = md.EstadosPessoa.PENDENTE

  # 4ª prioridade: não caiu em nenhuma regra acima -> dia passado sem cumprir.
  else:
    estado_do_dia = md.EstadosPessoa.DESCUMPRIDO

  return estado_do_dia
    
  
  
