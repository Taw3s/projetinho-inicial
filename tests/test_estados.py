"""
Testes das regras de estado de um dia (`pacto/estados.py`).

Cenários sugeridos a partir do v0-fluxo.md:
- Dia da semana igual à folga retorna Folga (mesmo se a data estiver nos dias cumpridos).
- Data presente em dias cumpridos (e que não é folga) retorna Cumprido.
- Data igual a `hoje`, sem cumprir e sem ser folga, retorna Pendente.
- Data anterior a `hoje`, sem cumprir e sem ser folga, retorna Descumprido.
- Caso do dia da entrada sem cumprir (assim que a Pendência 1 for decidida).
"""
