---
name: gerar-casos-de-teste
description: Gera casos de teste priorizados por risco a partir de uma história de usuário e seus critérios de aceite. Use quando pedirem casos de teste, cenários, roteiro de teste ou cobertura de uma funcionalidade.
---

# Gerar casos de teste

Transforma uma história de usuário em casos de teste prontos para execução manual ou automação.

## Entrada esperada

- História de usuário (quem, o quê, por quê)
- Critérios de aceite
- Opcional: regras de negócio, telas, contratos de API, bugs anteriores da área

Se faltar critério de aceite ou regra de negócio, **pergunte antes de gerar**. Não invente regra para completar o cenário.

## Processo

1. Liste as regras de negócio que a história realmente define. Separe o que é **explícito** do que é **suposição**.
2. Identifique os riscos: o que dá mais prejuízo se quebrar (dinheiro, dados, segurança, bloqueio do usuário).
3. Gere os cenários cobrindo, nesta ordem:
   - caminho feliz de cada critério de aceite;
   - validações e mensagens de erro;
   - limites (vazio, mínimo, máximo, formato inválido);
   - permissões e perfis de usuário;
   - integrações e estados intermediários (timeout, dado já existente, concorrência).
4. Atribua prioridade por risco, não por ordem de escrita.
5. Remova duplicados: dois cenários que validam a mesma regra com o mesmo dado viram um.

## Formato de saída

Tabela com estas colunas, nesta ordem:

| ID | Título | Pré-condições | Passos | Resultado esperado | Prioridade | Tipo |
|---|---|---|---|---|---|---|

- **ID:** `CT-001`, `CT-002`...
- **Título:** comportamento esperado, no presente ("Bloqueia login com senha incorreta").
- **Passos:** numerados, um por ação.
- **Prioridade:** Alta, Média ou Baixa, conforme o risco.
- **Tipo:** Funcional, Negativo, Limite, Permissão ou Integração.

Depois da tabela, inclua:

- **Suposições:** tudo o que você assumiu e precisa ser confirmado.
- **Fora de escopo:** o que não foi coberto e por quê.
- **Candidatos à automação:** IDs que valem automatizar (estáveis e repetitivos).

## Regras

- Um caso, um objetivo. Se o título precisar de "e", provavelmente são dois casos.
- Resultado esperado verificável: nada de "funciona corretamente".
- Massa de dados descrita no caso, não "um usuário válido qualquer".
- Menos casos bem priorizados valem mais que uma lista longa sem critério.
