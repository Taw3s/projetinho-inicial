/**
 * Cálculo de sequência (v0-fluxo.md — Seção 4).
 *
 * Responsabilidade deste arquivo:
 * - Calcular a sequência atual de uma pessoa percorrendo os dias de trás para frente,
 *   de `hoje` até a data de entrada:
 *   - Cumprido: soma 1 e continua voltando.
 *   - Pendente: não soma, não zera, continua voltando.
 *   - Folga: não soma, não zera, continua voltando.
 *   - Descumprido: para a contagem.
 * - Reutilizar a regra de estado do dia definida em `src/pacto/estados.ts`.
 *
 * Pendências do v0-fluxo.md que afetam este arquivo:
 * - Pendência 4: receber `hoje` como parâmetro para facilitar os testes.
 */
