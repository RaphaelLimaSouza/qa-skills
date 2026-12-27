---
name: relatorio-de-execucao
description: Monta o relatório de execução de testes de uma sprint ou release a partir de resultados brutos (planilha, export de ferramenta, JUnit/Allure). Use quando pedirem relatório de testes, status de qualidade, resumo de execução ou go/no-go de release.
---

# Relatório de execução

Resume a execução para quem decide, sem esconder o que importa.

## Entrada esperada

- Resultados: casos executados com status (passou, falhou, bloqueado, não executado)
- Bugs abertos na execução, com severidade
- Opcional: escopo planejado, execução anterior para comparação

## Formato de saída

### 1. Resumo (3 linhas no máximo)
Recomendação clara: **Liberar**, **Liberar com ressalvas** ou **Não liberar**, e o motivo principal.

### 2. Números

| Total | Passou | Falhou | Bloqueado | Não executado | % de sucesso |
|---|---|---|---|---|---|

% de sucesso = passou ÷ (total − não executado).

### 3. Riscos abertos
Bugs **Críticos e Altos** ainda abertos, com impacto em uma frase cada.

### 4. O que não foi testado
Escopo não coberto e o risco de liberar sem ele.

### 5. Comparação (se houver execução anterior)
O que melhorou e o que piorou.

## Regras

- A recomendação vem primeiro. Quem lê o resumo deve conseguir decidir.
- Não arredonde para cima: 94,6% é 94,6%, não "quase 95%".
- Bug crítico aberto nunca combina com "Liberar" sem ressalva explícita.
- Bloqueado não é passou. Não executado não entra no cálculo, mas entra em "O que não foi testado".
