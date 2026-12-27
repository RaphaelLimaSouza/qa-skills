---
name: gerar-massa-de-dados
description: Gera massa de dados de teste sintética e válida (pessoas, endereços, produtos, transações) em JSON, CSV ou SQL. Use quando pedirem massa de teste, dados fictícios, fixtures ou seed para testes.
---

# Gerar massa de dados

Cria dados de teste realistas, **100% fictícios** e prontos para uso.

## Entrada esperada

- Entidade e campos (ou um exemplo de payload, tabela ou contrato)
- Quantidade de registros
- Formato: JSON, CSV ou SQL (`INSERT`)
- Opcional: regras (ex.: "20% inativos", "datas nos últimos 30 dias")

## Processo

1. Identifique o tipo de cada campo e as restrições (obrigatório, tamanho, formato, único).
2. Gere os dados respeitando as restrições.
3. Inclua, quando fizer sentido, **registros de borda** marcados à parte: valor mínimo, máximo, campo opcional vazio, caracteres especiais e acentos.
4. Garanta unicidade onde o campo exigir (e-mail, documento, código).

## Regras de dados brasileiros

- CPF e CNPJ com **dígito verificador válido**, gerados (nunca de pessoas reais).
- Telefones no formato `(DD) 9XXXX-XXXX` com DDD existente.
- CEP no formato `00000-000`.
- Valores monetários em centavos (inteiro) ou com 2 casas decimais, conforme o contrato.
- Datas em ISO 8601 (`2026-12-27`) salvo pedido contrário.

## Formato de saída

1. O bloco de dados no formato pedido.
2. Uma linha dizendo quantos registros são de borda e quais.

## Regras

- Nunca use dados de pessoas reais, nem "exemplos famosos".
- E-mails sempre em domínios reservados para teste: `@example.com`, `@teste.dev`.
- Se o volume pedido for grande (mais de 200 registros), gere um **script** (Python ou JavaScript com Faker) em vez dos dados literais.
