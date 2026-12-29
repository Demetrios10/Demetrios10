"""Valida títulos de nível 2 e destinos de links Markdown locais."""

import re
from collections import Counter
from collections.abc import Iterator
from pathlib import Path
from urllib.parse import unquote

HEADING = re.compile(r"^ {0,3}##[ \t]+(.+?)\s*$")
LINK = re.compile(r"\[[^\]]*\]\(\s*(?:<([^>]+)>|([^\s)]+))")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
EXTERNAL = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//)", re.IGNORECASE)


def markdown_lines(text: str) -> Iterator[str]:
    """Ignora exemplos em blocos delimitados por crases ou tils."""
    opened: str | None = None
    for line in text.splitlines():
        fence = FENCE.match(line)
        if opened is None:
            if fence:
                opened = fence[1]
            else:
                yield line
        elif fence and fence[1].startswith(opened) and not fence[2].strip():
            opened = None


def local_path(link: str) -> str:
    if EXTERNAL.match(link):
        return ""
    return unquote(re.split(r"[?#]", link, maxsplit=1)[0])


def resolve_local_link(document: Path, root: Path, target: str) -> Path:
    """Resolve links relativos ao documento ou à raiz do repositório."""
    if target.startswith("/"):
        return root / target.lstrip("/")
    return document.parent / target


def check_document(path: Path, root: Path) -> list[str]:
    name = path.relative_to(root)
    headings: Counter[str] = Counter()
    errors: list[str] = []
    for line in markdown_lines(path.read_text(encoding="utf-8")):
        heading = HEADING.match(line)
        if heading:
            headings[heading[1].strip()] += 1
        for bracketed, plain in LINK.findall(line):
            target = local_path(bracketed or plain)
            if not target:
                continue
            destination = resolve_local_link(path, root, target)
            if not destination.resolve().is_relative_to(root) or not destination.exists():
                errors.append(f"{name}: caminho inválido ou ausente: {target}")
    duplicates = [
        f"{name}: título repetido: {heading}"
        for heading, count in headings.items()
        if count > 1
    ]
    return duplicates + errors


def check_repository(root: Path) -> list[str]:
    root = root.resolve()
    return [
        error
        for path in sorted(root.rglob("*.md"))
        if ".git" not in path.relative_to(root).parts
        for error in check_document(path, root)
    ]


def main() -> int:
    errors = check_repository(Path(__file__).resolve().parents[2])
    if errors:
        print("\n".join(errors))
        return 1
    print("Documentos: caminhos locais válidos e títulos sem duplicidade.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
