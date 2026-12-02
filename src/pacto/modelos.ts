/**
 * Modelos e estruturas de dados (v0-fluxo.md — Seções 2 e 3).
 *
 * Responsabilidade deste arquivo:
 * - Definir como uma Pessoa é representada no código (ex.: `interface` ou `type`),
 *   guardando apenas os fatos (nunca resultados prontos como sequência ou dívida):
 *   - Nome da pessoa (`string`)
 *   - Data de entrada no desafio (ex.: `string` no formato "YYYY-MM-DD" ou `Date`)
 *   - Dia da semana da folga (`number` ou `enum`, fixo na v0)
 *   - Conjunto/lista de datas dos dias cumpridos (ex.: `Set<string>`)
 *   - Quantidade de Cocas pagas (`number`)
 * - Definir os possíveis estados de um dia (ex.: `enum` ou union type):
 *   - Folga
 *   - Cumprido
 *   - Pendente
 *   - Descumprido
 *
 * Pendências do v0-fluxo.md que afetam este arquivo:
 * - Pendência 6: garantir que a mesma data não entre duas vezes em "dias cumpridos".
 */
