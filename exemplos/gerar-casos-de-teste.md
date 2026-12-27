# Exemplo: gerar-casos-de-teste

Aplicação de exemplo: [ServeRest](https://serverest.dev), a mesma usada nos meus portfólios de Cypress e Selenium.

## Entrada

> **História:** Como administrador, quero cadastrar produtos para que eles apareçam na loja.
>
> **Critérios de aceite:**
> 1. Só administradores podem cadastrar produtos.
> 2. Nome, preço, descrição e quantidade são obrigatórios.
> 3. Não pode existir dois produtos com o mesmo nome.
> 4. Produto cadastrado aparece na busca da loja.

## Saída

| ID | Título | Pré-condições | Passos | Resultado esperado | Prioridade | Tipo |
|---|---|---|---|---|---|---|
| CT-001 | Administrador cadastra produto com todos os campos | Usuário admin autenticado | 1. Acessar Cadastrar Produtos 2. Preencher nome "Teclado QA 01", preço 150, descrição, quantidade 10 3. Salvar | Produto listado na tela de produtos | Alta | Funcional |
| CT-002 | Bloqueia cadastro por usuário comum | Usuário não admin autenticado | 1. Enviar POST /produtos com token do usuário comum | 403 com "Rota exclusiva para administradores" | Alta | Permissão |
| CT-003 | Bloqueia nome de produto duplicado | Produto "Teclado QA 01" já existe | 1. Cadastrar outro produto com o mesmo nome | 400 com "Já existe produto com esse nome" | Alta | Negativo |
| CT-004 | Exige os campos obrigatórios | Usuário admin autenticado | 1. Salvar com cada campo vazio, um por vez | Mensagem de obrigatoriedade para o campo vazio | Média | Limite |
| CT-005 | Produto cadastrado aparece na busca da loja | CT-001 executado | 1. Entrar como cliente 2. Buscar "Teclado QA 01" | Card do produto exibido | Alta | Integração |

**Suposições**
- Preço e quantidade aceitam apenas inteiros positivos. Confirmar se zero é permitido.

**Fora de escopo**
- Edição e exclusão de produtos (outra história).

**Candidatos à automação**
- CT-002 e CT-003 via API; CT-001 e CT-005 via interface.
