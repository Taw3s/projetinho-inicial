/**
 * Testes do cálculo de dívida e pagamentos (`src/pacto/divida.ts`).
 *
 * Cenários sugeridos a partir do v0-fluxo.md:
 * - Cada dia Descumprido entre a data de entrada e ontem gera 1 Coca de dívida.
 * - Hoje como Pendente ainda não gera dívida.
 * - Dias de Folga não geram dívida.
 * - Saldo = dias descumpridos - Cocas pagas, nunca abaixo de zero.
 * - Regras de pagamento (1 Coca por vez / recusar acima da dívida — após confirmar Pendência 2).
 * - Caso do dia da entrada (após confirmar Pendência 1).
 *
 * Para rodar os testes: `npm test`.
 */
