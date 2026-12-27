<h1 align="center">🧠 QA Skills · IA aplicada a testes</h1>

<p align="center">
  Skills prontas para o <b>Claude</b> fazer o trabalho repetitivo de QA no padrão do time:<br/>
  casos de teste, bugs, massa de dados, revisão do que a IA gerou e relatório de execução.
</p>

<p align="center">
  <a href="https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview"><img src="https://img.shields.io/badge/Agent_Skills-171717?style=for-the-badge&logo=anthropic&logoColor=FE6A00" /></a>
  <a href="https://www.python.org"><img src="https://img.shields.io/badge/Python-171717?style=for-the-badge&logo=python&logoColor=FE6A00" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/Licen%C3%A7a-MIT-171717?style=for-the-badge" /></a>
</p>

<p align="center">
  <a href="../../actions/workflows/validar.yml"><img src="../../actions/workflows/validar.yml/badge.svg" alt="Validação das skills" /></a>
</p>

---

## 💡 Por que skills e não prompts

Prompt copiado e colado muda a cada pessoa e se perde na conversa. **Skill** é o procedimento do time salvo uma vez: o modelo carrega só quando a tarefa pede, e todo mundo recebe a saída no mesmo formato.

No meu time, essa troca, junto com MCP para buscar o contexto nas ferramentas e o modelo certo para cada tarefa, levou a preparação de massa, roteiro e análise de uma implementação de **cerca de 8 horas para 30 a 60 minutos**. A revisão e a decisão final continuam com o QA.

## 📦 Skills

| Skill | O que faz | Quando o Claude usa |
|---|---|---|
| [`gerar-casos-de-teste`](skills/gerar-casos-de-teste/SKILL.md) | casos priorizados por risco a partir da história | "gere os casos de teste desta história" |
| [`abrir-bug`](skills/abrir-bug/SKILL.md) | relato reproduzível com severidade e evidências | "abre um bug para isso" |
| [`gerar-massa-de-dados`](skills/gerar-massa-de-dados/SKILL.md) | dados fictícios válidos (CPF, CNPJ, CEP) em JSON, CSV ou SQL | "preciso de 50 clientes para teste" |
| [`revisar-testes-gerados`](skills/revisar-testes-gerados/SKILL.md) | filtra regra inventada e duplicidade, calcula a **taxa de descarte** | "revisa esses casos antes de subir" |
| [`relatorio-de-execucao`](skills/relatorio-de-execucao/SKILL.md) | resumo com recomendação de go/no-go | "monta o relatório da sprint" |

Exemplo completo de entrada e saída: [`exemplos/gerar-casos-de-teste.md`](exemplos/gerar-casos-de-teste.md).

## ▶️ Como usar

**Claude Code** (no projeto ou para o seu usuário):

```bash
git clone https://github.com/RaphaelLimaSouza/qa-skills.git
cp -r qa-skills/skills/* .claude/skills/        # só neste projeto
# ou
cp -r qa-skills/skills/* ~/.claude/skills/      # em todos os projetos
```

**Claude no navegador ou no app:** compacte a pasta de uma skill em `.zip` e envie na área de **Skills** das configurações do Claude.

Depois é só pedir normalmente. O Claude escolhe a skill pela descrição.

## ✅ Qualidade das próprias skills

Skill também é código, então tem teste. O [`scripts/validar_skills.py`](scripts/validar_skills.py) roda a cada push e pull request e verifica:

- frontmatter com `name` e `description`;
- `name` em kebab-case e igual ao nome da pasta;
- `description` dizendo **quando** usar a skill;
- corpo com processo, formato de saída e regras.

```bash
python scripts/validar_skills.py
```

## 🧭 Princípios

- **Não inventar regra de negócio:** na dúvida, a skill pergunta.
- **Saída verificável:** nada de "funciona corretamente".
- **Dados sempre fictícios:** nenhuma skill pede ou gera dado pessoal real.
- **Humano no fim do fluxo:** a IA executa, o QA revisa e decide.

---

<p align="center">
  Feito por <b>Raphael Lima de Souza</b> · QA Sênior & Tech Lead · <a href="https://www.linkedin.com/in/raphael-lima-souza/">LinkedIn</a>
</p>
