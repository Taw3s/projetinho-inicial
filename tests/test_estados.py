"""
Testes das regras de estado de um dia (`pacto/estados.py`).

Cenários sugeridos a partir do v0-fluxo.md:
- Dia da semana igual à folga retorna Folga (mesmo se a data estiver nos dias cumpridos).
- Data presente em dias cumpridos (e que não é folga) retorna Cumprido.
- Data igual a `hoje`, sem cumprir e sem ser folga, retorna Pendente.
- Data anterior a `hoje`, sem cumprir e sem ser folga, retorna Descumprido.
- Caso do dia da entrada sem cumprir (assim que a Pendência 1 for decidida).
"""
# unittest é a ferramenta de testes que já vem no Python.
# Para rodar todos os testes no terminal: python -m unittest discover tests -v
import unittest
import datetime
from pacto import modelos as md
from pacto.estados import estado_pessoa


# Toda classe de testes herda de unittest.TestCase, e cada método que começa com `test_`
# é um cenário automático. O `self.assertEqual(a, b)` verifica se o resultado `a` é igual ao esperado `b`.
class TestEstados(unittest.TestCase):

    def test_dias_de_folga(self):
        # Cenário: 2026-12-01 é terça-feira (weekday == 1), que é a folga do João.
        # Mesmo com essa data dentro de `dias_cumpridos`, a folga tem prioridade.
        data = datetime.date(2026, 12, 1)
        hoje = datetime.date(2026, 12, 1)
        pessoa = md.Pessoa(
            nome="João",
            data_entrada=datetime.date(2026, 11, 1),
            dias_cumpridos={data},
            dia_da_semana_folga=1,
        )
        # Confere se a função devolve FOLGA
        self.assertEqual(estado_pessoa(pessoa, data, hoje), md.EstadosPessoa.FOLGA)

    def test_dias_cumpridos(self):
        # Cenário: 2026-11-24 é terça (1), mas a folga é segunda (0).
        # Como a data está em `dias_cumpridos`, deve devolver CUMPRIDO.
        data = datetime.date(2026, 11, 24)
        hoje = datetime.date(2026, 12, 1)
        pessoa = md.Pessoa(
            nome="João",
            data_entrada=datetime.date(2026, 11, 1),
            dias_cumpridos={data},
            dia_da_semana_folga=0,
        )
        self.assertEqual(estado_pessoa(pessoa, data, hoje), md.EstadosPessoa.CUMPRIDO)

    def test_dia_pendente(self):
        # Cenário: folga na segunda (0), hoje é terça (2026-12-01) e `dias_cumpridos` está vazio (`set()`).
        # Como a data avaliada é igual a `hoje`, ainda dá tempo -> PENDENTE.
        data = datetime.date(2026, 12, 1)
        hoje = datetime.date(2026, 12, 1)
        pessoa = md.Pessoa(
            nome="João",
            data_entrada=datetime.date(2026, 11, 1),
            dias_cumpridos=set(),
            dia_da_semana_folga=0,
        )
        self.assertEqual(estado_pessoa(pessoa, data, hoje), md.EstadosPessoa.PENDENTE)

    def test_dia_descumprido(self):
        # Cenário: folga na segunda (0), avaliando uma quarta passada (2026-11-25) antes de `hoje`,
        # sem estar em `dias_cumpridos` -> DESCUMPRIDO.
        data = datetime.date(2026, 11, 25)
        hoje = datetime.date(2026, 12, 1)
        pessoa = md.Pessoa(
            nome="João",
            data_entrada=datetime.date(2026, 11, 1),
            dias_cumpridos=set(),
            dia_da_semana_folga=0,
        )
        self.assertEqual(estado_pessoa(pessoa, data, hoje), md.EstadosPessoa.DESCUMPRIDO)
