/**
 * Testes das regras de estado de um dia (`src/pacto/estados.ts`).
 *
 * Cenários sugeridos a partir do v0-fluxo.md:
 * - Dia da semana igual à folga retorna Folga (mesmo se a data estiver nos dias cumpridos).
 * - Data presente em dias cumpridos (e que não é folga) retorna Cumprido.
 * - Data igual a `hoje`, sem cumprir e sem ser folga, retorna Pendente.
 * - Data anterior a `hoje`, sem cumprir e sem ser folga, retorna Descumprido.
 * - Caso do dia da entrada sem cumprir (assim que a Pendência 1 for decidida).
 *
 * Para rodar os testes: `npm test` (ou `npm run test:watch` para rodar ao salvar).
 */
