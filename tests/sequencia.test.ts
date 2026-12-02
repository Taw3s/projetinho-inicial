/**
 * Testes do cálculo de sequência (`src/pacto/sequencia.ts`).
 *
 * Cenários sugeridos a partir do v0-fluxo.md:
 * - Vários dias seguidos cumpridos somam corretamente.
 * - Dia de `hoje` como Pendente não soma e não zera a sequência anterior.
 * - Dia de Folga no meio não soma e não quebra a sequência.
 * - Dia de Folga em que a pessoa cumpriu continua sendo Folga (não soma nem quebra).
 * - Dia Descumprido interrompe a contagem.
 * - Pessoa que entrou hoje e ainda não cumpriu tem sequência 0.
 *
 * Para rodar os testes: `npm test`.
 */
