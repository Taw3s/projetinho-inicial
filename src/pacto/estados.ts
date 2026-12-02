/**
 * Regras de estado de um dia (v0-fluxo.md — Seção 3).
 *
 * Responsabilidade deste arquivo:
 * - Dado uma pessoa, uma data específica e a data de `hoje`, decidir o estado daquele dia
 *   seguindo estritamente esta ordem de prioridade:
 *   1. Folga: o dia da semana da data é o dia da folga da pessoa (mesmo que tenha cumprido).
 *   2. Cumprido: a data está nos dias cumpridos da pessoa.
 *   3. Pendente: não é folga, não foi cumprido e a data é `hoje`.
 *   4. Descumprido: não é folga, não foi cumprido e a data é anterior a `hoje`.
 *
 * Pendências do v0-fluxo.md que afetam este arquivo:
 * - Pendência 1: definir se quem entra e não cumpre no dia da entrada fica como Descumprido ou não.
 * - Pendência 4: receber `hoje` como parâmetro para facilitar os testes.
 */
