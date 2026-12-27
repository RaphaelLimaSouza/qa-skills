---
name: abrir-bug
description: Escreve um relato de bug claro e reproduzível a partir de uma descrição solta, print ou log. Use quando pedirem para abrir, registrar, escrever ou revisar um bug ou defeito.
---

# Abrir bug

Transforma "deu erro na tela X" em um bug que o desenvolvedor reproduz na primeira tentativa.

## Entrada esperada

Qualquer combinação de: descrição do problema, passos feitos, prints, logs, resposta de API, ambiente.

Se não for possível montar os passos de reprodução com o que foi enviado, **pergunte o que falta**: ambiente, usuário/perfil, dado usado ou passo exato.

## Formato de saída

```
Título: [Área] Comportamento errado + condição
Ex.: [Checkout] Total não soma o frete quando o cupom é aplicado

Ambiente: (homologação, produção, versão do app, navegador/dispositivo)
Severidade: Crítica | Alta | Média | Baixa
Prioridade sugerida: Alta | Média | Baixa

Pré-condições:
- ...

Passos para reproduzir:
1. ...
2. ...

Resultado atual:
...

Resultado esperado:
... (cite o critério de aceite ou a regra, se houver)

Evidências:
- prints, vídeo, log, request/response (sem dados pessoais reais)

Informações adicionais:
- frequência (sempre, intermitente), impacto, workaround conhecido
```

## Como definir a severidade

| Severidade | Quando usar |
|---|---|
| Crítica | perda de dados ou dinheiro, falha de segurança, sistema indisponível |
| Alta | funcionalidade principal quebrada, sem alternativa |
| Média | funcionalidade quebrada com alternativa, ou erro em fluxo secundário |
| Baixa | visual, texto, melhoria de usabilidade |

## Regras

- Um bug por relato. Problemas diferentes viram bugs diferentes.
- Título descreve o **problema**, não a ação do teste ("Botão Salvar não responde", não "Teste do botão Salvar").
- Linguagem neutra e objetiva: descreva o comportamento, não a pessoa.
- **Nunca** inclua senha, token, CPF ou dado pessoal real nas evidências. Mascare.
- Se o comportamento puder ser regra de negócio não documentada, sinalize: "Confirmar com PO se é bug ou regra".
