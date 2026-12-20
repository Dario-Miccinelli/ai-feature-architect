"""Offline checks for packaging, published links and the worked example."""
import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "ai-feature-architect"
PLAN = ROOT / "examples" / "PLAN.md"


class PackageTests(unittest.TestCase):
    def test_mode_assignments(self):
        planning = {"Mapper", "Designer", "Architecture Reviewer"}
        expected = {
            "--plan": planning,
            "--implement": planning | {"Implementer", "Test Engineer", "Code Reviewer"},
            "--review": {"Mapper", "Code Reviewer", "Test Engineer"},
        }
        briefs = (SKILL / "roles.md").read_text(encoding="utf-8")
        for role in expected["--implement"]:
            self.assertEqual(briefs.count(f"| {role} |"), 1, role)

        entry = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        rows = [line.split("|") for line in entry.splitlines() if line.startswith("| [--")]
        self.assertEqual(len(rows), len(expected))
        for row in rows:
            mode = row[1].split("]")[0].strip(" [")
            stages = row[2].strip().removesuffix(" → coordinator adjudication")
            roles = [role for stage in stages.split(" → ") for role in stage.split(" + ")]
            self.assertCountEqual(roles, expected.pop(mode))
        self.assertFalse(expected)

    def test_installed_license_matches_repository(self):
        license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertEqual((SKILL / "LICENSE").read_text(encoding="utf-8"), license_text)

    def test_portable_modes(self):
        entry = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        links = dict(re.findall(r"\[(--[a-z]+)\]\(([^)]+)\)", entry))
        self.assertEqual(set(links), {"--plan", "--implement", "--review"})
        self.assertEqual(len(set(links.values())), 3)
        for page in SKILL.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
                target = (page.parent / link).resolve()
                self.assertTrue(target.is_relative_to(SKILL) and target.is_file(), link)
                self.assertTrue(target.read_text(encoding="utf-8").strip())

    def test_invocation(self):
        header, metadata, body = (SKILL / "SKILL.md").read_text(
            encoding="utf-8"
        ).split("---", 2)
        self.assertFalse(header.strip())
        config = yaml.safe_load(metadata)
        self.assertEqual(config["name"], SKILL.name)
        self.assertTrue(config["description"].strip())
        self.assertTrue(body.strip())
        ui = yaml.safe_load((SKILL / "agents/openai.yaml").read_text(encoding="utf-8"))
        self.assertIn("$" + SKILL.name, ui["interface"]["default_prompt"])

    def test_document_links(self):
        for page in ROOT.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
                if "://" in link or link.startswith("#"):
                    continue
                target = (page.parent / link.split("#")[0]).resolve()
                self.assertTrue(target.is_relative_to(ROOT) and target.exists(), link)

    def test_source_citations(self):
        links = re.findall(
            r"\[([^\]]+)\]\(([^)]+\.cs)#L(\d+)(?:-L(\d+))?\)",
            PLAN.read_text(encoding="utf-8"),
        )
        self.assertTrue(links)
        for label, path, start, end in links:
            source = (PLAN.parent / path).read_text(encoding="utf-8").splitlines()
            first, last = int(start), int(end or start)
            self.assertTrue(1 <= first <= last <= len(source))
            snippet = "\n".join(source[first - 1:last])
            for symbol in re.findall(r"\b[A-Z]\w*", label.split(".")[-1]):
                self.assertRegex(snippet, rf"\b{symbol}\b", label)

    def test_backlog_order(self):
        seen = set()
        plan = PLAN.read_text(encoding="utf-8")
        rows = re.findall(r"^\| (A\d+) \| (.*?) \|", plan, re.MULTILINE)
        self.assertTrue(rows)
        for task, dependencies in rows:
            self.assertNotIn(task, seen)
            if dependencies != "—":
                for dependency in dependencies.split(", "):
                    self.assertIn(dependency, seen)
            seen.add(task)
