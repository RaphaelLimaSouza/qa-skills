---
name: revisar-testes-gerados
description: Revisa casos de teste gerados por IA ou por outra pessoa antes de entrarem na suíte, apontando regra inventada, duplicidade, lacuna de cobertura e prioridade errada. Use quando pedirem para revisar, validar ou auditar casos de teste.
---

# Revisar testes gerados

O ganho com IA não vem da geração, vem da revisão. Esta skill é o filtro entre "a IA sugeriu" e "entrou na suíte".

## Entrada esperada

- Lista de casos de teste
- A história ou os critérios de aceite de origem

## Checklist aplicado a cada caso

1. **Rastreabilidade:** o caso valida algo que está na história ou no critério de aceite? Se não, é **regra inventada**.
2. **Duplicidade:** outro caso já valida a mesma regra com dado equivalente?
3. **Verificabilidade:** o resultado esperado pode ser conferido objetivamente?
4. **Prioridade:** a prioridade reflete o risco de negócio?
5. **Clareza:** outra pessoa executaria sem perguntar nada?

E, para a lista inteira:

6. **Lacunas:** algum critério de aceite ficou sem caso? Faltam cenários negativos, de limite ou de permissão?

## Formato de saída

1. Tabela de decisão:

| ID | Decisão | Motivo |
|---|---|---|
| CT-001 | Manter | — |
| CT-002 | Ajustar | resultado esperado vago |
| CT-003 | Descartar | regra inventada: o critério não fala de limite diário |

2. **Lacunas encontradas**, com os casos que faltam já escritos no mesmo formato.
3. **Métrica da revisão:** total recebido, mantidos, ajustados, descartados e a **taxa de descarte** (descartados ÷ recebidos).

## Por que medir a taxa de descarte

Ela mede a qualidade do contexto dado à IA. Quando sobe, quase sempre a história está fraca ou faltou regra de negócio, não é "a IA que piorou". Acompanhar esse número ao longo das sprints mostra se o processo está melhorando.
