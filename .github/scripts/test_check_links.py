"""Exercita a verificação em cópias temporárias, sem depender do repositório."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from check_links import check_repository


class MarkdownChecks(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "repo"
        self.root.mkdir()

    def write(self, name, contents):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(contents, encoding="utf-8")

    def test_ignores_links_and_headings_in_fenced_examples(self):
        self.write(
            "README.md",
            "## Instalação\n````markdown\n```\n[exemplo](ausente.md)\n"
            "## Instalação\n````\n~~~yaml\n[exemplo](outro.md)\n~~~\n",
        )
        self.assertEqual(check_repository(self.root), [])

    def test_accepts_relative_root_and_encoded_file_names(self):
        self.write("docs/Guia rápido.md", "# Guia\n")
        self.write(
            "docs/INTRO.md",
            "[Guia](/docs/Guia%20r%C3%A1pido.md#guia) "
            "[Mesma pasta](<Guia rápido.md>) [Âncora](#seção) "
            "[Externo](https://example.com/fora.md)\n",
        )
        self.assertEqual(check_repository(self.root), [])

    def test_reports_duplicates_and_missing_files(self):
        self.write(
            "README.md",
            "## Execução\n## Execução\n![Foto](assets/foto.png)\n",
        )
        self.assertEqual(
            check_repository(self.root),
            [
                "README.md: título repetido: Execução",
                "README.md: caminho inválido ou ausente: assets/foto.png",
            ],
        )

    def test_rejects_an_existing_file_outside_the_repository(self):
        (self.root.parent / "fora.md").touch()
        self.write("README.md", "[Fora](../fora.md)\n")
        self.assertEqual(
            check_repository(self.root),
            ["README.md: caminho inválido ou ausente: ../fora.md"],
        )

    def test_does_not_skip_nested_example_like_text_after_closing_fence(self):
        self.write("README.md", "~~~markdown\n[Exemplo](ignorado.md)\n~~~~\n[Link](real.md)")
        self.assertEqual(
            check_repository(self.root),
            ["README.md: caminho inválido ou ausente: real.md"],
        )


if __name__ == "__main__":
    unittest.main()
