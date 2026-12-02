/**
 * Cálculo de dívida e pagamentos (v0-fluxo.md — Seção 5).
 *
 * Responsabilidade deste arquivo:
 * - Contar quantos dias tiveram estado "Descumprido" entre a data de entrada e ontem
 *   (usando `src/pacto/estados.ts`).
 * - Calcular o saldo de dívida em Cocas:
 *   - Penalidade: 1 Coca por dia descumprido.
 *   - Saldo = dias descumpridos - Cocas pagas (nunca menor que zero).
 * - Informar se a pessoa está em dívida (saldo > 0).
 * - Registrar/validar pagamento de Coca (se entrar na v0).
 *
 * Pendências do v0-fluxo.md que afetam este arquivo:
 * - Pendência 1: exceção do dia da entrada para dias descumpridos.
 * - Pendência 2: confirmar se cada pagamento é de 1 Coca e se pagamento acima da dívida é recusado.
 * - Pendência 4: receber `hoje` como parâmetro para facilitar os testes.
 */
