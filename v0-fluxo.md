# Regras do Pacto, v0 (terminal em Python)

Documento de regras do grupo. Tudo que está aqui foi decidido pelo grupo. Pontos marcados com ❓ ainda não têm resposta e bloqueiam o código ou os cenários de teste.

Última atualização: 01/12/2026

---

## 0. Pendências (❓)

1. **Dia da entrada:** quem entra e não cumpre no mesmo dia deve ou não?
2. **Pagamento:** cada pagamento é de 1 Coca e pagamento acima da dívida é recusado. (Interpretação da resposta "o limite de pagamento será apenas de 1 coca". Confirmar.)
3. **Dia da folga fixo na v0:** a troca do dia da folga fica para uma versão futura? (Proposto, sem resposta, porque trocar o dia reescreve o passado.)
4. **`hoje` como entrada:** o cálculo recebe a data de hoje de fora, para os testes simularem qualquer dia? (Proposto.)
5. **Dados na v0:** dados de exemplo no código ou arquivo simples? Guardar de verdade fica para a v1? (Proposto.)
6. **Dia repetido:** a mesma data não entra duas vezes em "dias cumpridos"? (Proposto.)
7. **Saída:** mostrar também quem já cumpriu hoje?

---

## 1. Escopo da v0

- Programa em Python que roda no terminal e **só calcula**: estado do dia, sequência e dívida.
- "Cumprido" é um sim ou não por dia. Nas versões seguintes vira "as 3 metas feitas, com prova".
- **Fora da v0:** foto, login, tribunal, ranking mensal, PWA, troca de dia da folga, cardápio que muda.

## 2. Fatos guardados por pessoa

Não guardamos resultados prontos (sequência, dívida, dias descumpridos). Tudo é calculado na hora a partir destes fatos:

- **Nome** da pessoa.
- **Data de entrada** no desafio.
- **Dia da semana da folga** (um por pessoa, por exemplo domingo).
- **Lista de datas dos dias cumpridos.**
- **Cocas pagas** (quantidade).

## 3. Estados de um dia

Para cada data, da data de entrada até hoje, o estado é decidido **nesta ordem**:

1. **Folga:** o dia da semana da data é o dia da folga da pessoa. Vale mesmo se a pessoa cumprir naquele dia: o dia continua sendo folga.
2. **Cumprido:** a data está na lista de dias cumpridos.
3. **Pendente:** não é folga, não foi cumprido e a data é **hoje** (ainda dá tempo).
4. **Descumprido:** não é folga, não foi cumprido e a data é anterior a hoje. ❓ Exceção do dia da entrada (pendência 1).

A folga é um estado próprio e separado: permite descumprir 1 dia sem penalidade.

## 4. Sequência

Calculada de trás para frente, a partir de hoje até a data de entrada:

- **Cumprido:** soma 1 e continua voltando.
- **Pendente:** não soma, não zera, continua voltando.
- **Folga:** não soma e **não zera**, continua voltando.
- **Descumprido:** para a contagem.

## 5. Dívida

- A penalidade é **1 Coca por dia descumprido**. Sem salgado por enquanto.
- Dias descumpridos = dias entre a data de entrada e ontem com estado "Descumprido".
- **Saldo = dias descumpridos − Cocas pagas**, nunca abaixo de zero.
- ❓ Cada pagamento é de 1 Coca. Pagamento acima da dívida é recusado (pendência 2).
- Se o saldo for maior que zero, a pessoa aparece em destaque como devedora.

## 6. Saída no terminal

Lista de pessoas, cada uma com a sequência atual. Quem está em dívida aparece em destaque. ❓ Mostrar também quem já cumpriu hoje (pendência 7).

## 7. Decisões do grupo (01/12/2026)

1. Folga é um estado próprio, separado de cumprido e descumprido.
2. A folga é um dia da semana fixo, por pessoa.
3. Folga não conta como dia de sequência e não quebra a sequência.
4. No dia de folga, o dia continua sendo folga mesmo se a pessoa cumprir.
5. A nota que tratava o dia da entrada como folga foi removida.
6. Dívida: 1 Coca por dia descumprido, sem salgado por enquanto.
7. Nenhum resultado é guardado: sequência, dívida e dias descumpridos são calculados na hora.