"""Regressões unitárias da resolução dos destinos de Markdown."""

import unittest
from pathlib import Path

from check_links import local_path, resolve_local_link


class LinkResolutionTests(unittest.TestCase):
    def test_external_and_fragment_links_are_not_local_paths(self):
        for link in ("https://example.com", "//example.com", "mailto:qa@example.com", "#top"):
            with self.subTest(link=link):
                self.assertEqual(local_path(link), "")

    def test_path_decodes_spaces_and_removes_query_and_fragment(self):
        self.assertEqual(local_path("docs/Guia%20QA.md?tab=1#inicio"), "docs/Guia QA.md")

    def test_root_and_relative_paths_have_distinct_bases(self):
        root = Path("repositorio")
        document = root / "docs" / "README.md"
        self.assertEqual(resolve_local_link(document, root, "/README.md"), root / "README.md")
        self.assertEqual(
            resolve_local_link(document, root, "GUIA.md"),
            root / "docs" / "GUIA.md",
        )
