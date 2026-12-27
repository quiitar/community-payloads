"""Offline checks for the catalog's three public documentation languages."""

import json
import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
LOCALES = {
    "en": ("README.md", "CONTRIBUTING.md", "adapter_request.yml"),
    "ru": ("README.ru.md", "CONTRIBUTING.ru.md", "adapter_request.ru.yml"),
    "zh-CN": ("README.zh-CN.md", "CONTRIBUTING.zh-CN.md", "adapter_request.zh-CN.yml"),
}
LANGUAGES = ("English", "Русский", "简体中文")
ISSUE_URL = "https://github.com/quiitar/community-payloads/issues/new?template="
CATALOG_URLS = (
    "https://raw.githubusercontent.com/quiitar/community-payloads/dist/bundle.json",
    "https://cdn.jsdelivr.net/gh/quiitar/community-payloads@dist/bundle.json",
)
PLACEHOLDERS = {
    "app_version", "app_build", "hwid_md5_32", "hwid_uuid",
    "device_os", "ver_os", "android_ver", "device_model", "locale", "timezone",
}


def links(text):
    """Find Markdown links and HTML href/src links in the maintained docs."""
    markdown = re.findall(r"\[[^\]\n]+\]\(([^\s)]+)\)", text)
    html = re.findall(r'\b(?:href|src)="([^"]+)"', text)
    return markdown + html


def slugs(text):
    """GitHub-style anchors for the simple headings used by these guides."""
    result = set()
    for heading in re.findall(r"^#{1,6}\s+(.+)$", text, flags=re.MULTILINE):
        heading = re.sub(r"[^\w\s-]", "", heading.lower())
        result.add(re.sub(r"\s", "-", heading))
    return result


class DocumentationTest(unittest.TestCase):
    def test_localized_readmes_and_guides_exist_and_cross_link(self):
        for language, (readme, guide, _) in LOCALES.items():
            with self.subTest(language=language):
                readme_text = (ROOT / readme).read_text(encoding="utf-8")
                guide_text = (ROOT / guide).read_text(encoding="utf-8")
                for display in LANGUAGES:
                    self.assertIn(display, readme_text)
                    self.assertIn(display, guide_text)
                for other_readme, other_guide, _ in LOCALES.values():
                    if other_readme != readme:
                        self.assertIn(other_readme, links(readme_text))
                    if other_guide != guide:
                        self.assertIn(other_guide, links(guide_text))
                self.assertIn(guide, links(readme_text))
                self.assertIn(readme, links(guide_text))

    def test_readmes_point_to_real_adapter_versions_and_catalog(self):
        payloads = {
            f"payloads/{path.name}": json.loads(path.read_text(encoding="utf-8"))
            for path in (ROOT / "payloads").glob("*.json")
        }
        for readme, _, issue_form in LOCALES.values():
            with self.subTest(readme=readme):
                text = (ROOT / readme).read_text(encoding="utf-8")
                for source, payload in payloads.items():
                    matching = [
                        line for line in text.splitlines()
                        if f"]({source})" in line
                    ]
                    self.assertEqual(len(matching), 1, source)
                    self.assertIn(f"`{payload['version']}`", matching[0])
                for url in CATALOG_URLS:
                    self.assertIn(url, links(text))
                self.assertIn(ISSUE_URL + issue_form, links(text))
                self.assertTrue((ROOT / ".github/ISSUE_TEMPLATE" / issue_form).is_file())

    def test_contribution_guides_preserve_schema_tokens_and_commands(self):
        schema = json.loads((ROOT / "schema.json").read_text(encoding="utf-8"))
        header_schema = schema["properties"]["request"]["properties"]["headers"]
        allowed_headers = header_schema["propertyNames"]["enum"]
        for _, guide, _ in LOCALES.values():
            with self.subTest(guide=guide):
                text = (ROOT / guide).read_text(encoding="utf-8")
                for header in allowed_headers:
                    self.assertIn(f"`{header}`", text)
                self.assertEqual(
                    set(re.findall(r"\{\{([a-z0-9_]+)\}\}", text)),
                    PLACEHOLDERS,
                )
                for token in (
                    "`parser.exclude_name_regex`", "`null`", "`dpi_preset_ref`",
                    "python3 scripts/validate.py",
                    "python3 scripts/build_index.py",
                    "python3 -m unittest discover -s tests",
                ):
                    self.assertIn(token, text)

    def test_all_internal_links_resolve(self):
        docs = [ROOT / name for readme, guide, _ in LOCALES.values() for name in (readme, guide)]
        docs.append(ROOT / ".github/PULL_REQUEST_TEMPLATE.md")
        for source in docs:
            text = source.read_text(encoding="utf-8")
            for link in links(text):
                with self.subTest(source=source.name, link=link):
                    url = urlsplit(link)
                    if url.scheme or url.netloc:
                        continue
                    target = ((source.parent / unquote(url.path)).resolve()
                              if url.path else source)
                    self.assertTrue(target.is_relative_to(ROOT), target)
                    self.assertTrue(target.exists(), target)
                    if url.fragment and target.suffix.lower() == ".md":
                        self.assertIn(unquote(url.fragment), slugs(target.read_text(encoding="utf-8")))


if __name__ == "__main__":
    unittest.main()
