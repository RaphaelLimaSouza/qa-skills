"""Valida a estrutura das skills antes de entrarem na main.

Regras (as mesmas do formato de Agent Skills):
- cada pasta em skills/ tem um SKILL.md;
- o SKILL.md começa com frontmatter YAML contendo `name` e `description`;
- `name` é kebab-case, tem até 64 caracteres e é igual ao nome da pasta;
- `description` tem até 1024 caracteres e diz quando usar a skill ("Use quando");
- o corpo tem pelo menos um título (#) e não está vazio.

Uso: python scripts/validar_skills.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent / "skills"
NOME_VALIDO = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def ler_frontmatter(texto: str) -> tuple[dict[str, str], str]:
    if not texto.startswith("---\n"):
        raise ValueError("SKILL.md precisa começar com '---' (frontmatter YAML)")
    fim = texto.find("\n---", 4)
    if fim == -1:
        raise ValueError("frontmatter sem o '---' de fechamento")
    campos: dict[str, str] = {}
    for linha in texto[4:fim].splitlines():
        if ":" in linha:
            chave, valor = linha.split(":", 1)
            campos[chave.strip()] = valor.strip()
    return campos, texto[fim + 4 :]


def validar(pasta: Path) -> list[str]:
    erros: list[str] = []
    arquivo = pasta / "SKILL.md"
    if not arquivo.is_file():
        return [f"{pasta.name}: SKILL.md não encontrado"]
    try:
        campos, corpo = ler_frontmatter(arquivo.read_text(encoding="utf-8"))
    except ValueError as e:
        return [f"{pasta.name}: {e}"]

    nome = campos.get("name", "")
    descricao = campos.get("description", "")
    if not nome:
        erros.append("campo 'name' ausente")
    elif not NOME_VALIDO.match(nome) or len(nome) > 64:
        erros.append(f"'name' inválido: {nome!r} (use kebab-case, até 64 caracteres)")
    elif nome != pasta.name:
        erros.append(f"'name' ({nome}) diferente do nome da pasta ({pasta.name})")

    if not descricao:
        erros.append("campo 'description' ausente")
    else:
        if len(descricao) > 1024:
            erros.append(f"'description' com {len(descricao)} caracteres (máximo 1024)")
        if "use quando" not in descricao.lower():
            erros.append("'description' deve dizer quando usar a skill ('Use quando ...')")

    if not re.search(r"^#\s", corpo, flags=re.MULTILINE):
        erros.append("corpo sem título (#)")
    if len(corpo.strip()) < 200:
        erros.append("corpo muito curto: descreva processo, formato de saída e regras")

    return [f"{pasta.name}: {e}" for e in erros]


def main() -> int:
    pastas = sorted(p for p in RAIZ.iterdir() if p.is_dir())
    if not pastas:
        print("Nenhuma skill encontrada em skills/")
        return 1
    erros = [erro for pasta in pastas for erro in validar(pasta)]
    for pasta in pastas:
        status = "ERRO" if any(e.startswith(pasta.name + ":") for e in erros) else "ok"
        print(f"[{status:>4}] {pasta.name}")
    if erros:
        print("\n" + "\n".join(erros))
        return 1
    print(f"\n{len(pastas)} skills válidas.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
