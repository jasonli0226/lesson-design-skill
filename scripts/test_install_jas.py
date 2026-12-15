"""Regression tests for scripts/install-jas.sh.

Runtime: Python 3.10+ (standard library only) and bash.
Usage:   python3 -m unittest scripts/test_install_jas.py   (from the repository root)

The tests run the installer against a temporary JAS_HOME with a stub `jas`
on PATH, so they never touch the real ~/.jas.
"""
from __future__ import annotations

import os
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
INSTALLER = REPO / "scripts" / "install-jas.sh"
STANDARDS = REPO / "skills" / "tutor" / "references" / "project-standards.md"
SKILLS = ("tutor", "researcher", "diagram-design")
MARKER = "<!-- managed by lesson-design-skill scripts/install-jas.sh; re-run it to update -->"

STUB_JAS = """#!/bin/sh
echo "$*" >> "$JAS_HOME/calls.log"
if [ "$1" = profile ] && [ "$2" = new ]; then
  mkdir -p "$JAS_HOME/profiles/$3"
  exit 0
fi
exit 1
"""


class InstallJasTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self.jashome = self.tmp / "jashome"
        self.jashome.mkdir()
        self.bin = self.tmp / "bin"
        self.bin.mkdir()
        stub = self.bin / "jas"
        stub.write_text(STUB_JAS)
        stub.chmod(0o755)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def run_installer(self, *args: str, with_jas: bool = True) -> subprocess.CompletedProcess:
        path = f"{self.bin}:/usr/bin:/bin" if with_jas else "/usr/bin:/bin"
        env = {**os.environ, "JAS_HOME": str(self.jashome), "PATH": path}
        return subprocess.run(
            ["bash", str(INSTALLER), *args],
            cwd=self.tmp, env=env, capture_output=True, text=True,
        )

    def profile(self, name: str = "lesson-design") -> Path:
        return self.jashome / "profiles" / name

    def calls(self) -> str:
        log = self.jashome / "calls.log"
        return log.read_text() if log.exists() else ""

    def test_fresh_install_creates_profile_and_copies_skills(self) -> None:
        result = self.run_installer()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("profile new lesson-design", self.calls())
        for skill in SKILLS:
            skill_dir = self.profile() / "skills" / skill
            self.assertTrue((skill_dir / "SKILL.md").is_file())
            self.assertFalse(skill_dir.is_symlink())
        lines = (self.profile() / "AGENTS.md").read_text().split("\n", 1)
        self.assertEqual(lines[0], MARKER)
        self.assertEqual(lines[1], STANDARDS.read_text())
        self.assertIn("jas profile use lesson-design", result.stdout)

    def test_custom_profile_name(self) -> None:
        result = self.run_installer("--profile", "lessons")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((self.profile("lessons") / "skills" / "tutor" / "SKILL.md").is_file())

    def test_existing_profile_not_recreated(self) -> None:
        self.profile().mkdir(parents=True)
        result = self.run_installer()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("profile new", self.calls())

    def test_reinstall_removes_stale_files_and_keeps_other_skills(self) -> None:
        self.assertEqual(self.run_installer().returncode, 0)
        skills = self.profile() / "skills"
        (skills / "tutor" / "stale.md").write_text("old\n")
        (skills / "other").mkdir()
        (skills / "other" / "SKILL.md").write_text("other\n")
        result = self.run_installer()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse((skills / "tutor" / "stale.md").exists())
        self.assertTrue((skills / "other" / "SKILL.md").is_file())

    def test_unmanaged_agents_md_is_not_overwritten(self) -> None:
        self.profile().mkdir(parents=True)
        agents = self.profile() / "AGENTS.md"
        agents.write_text("mine\n")
        result = self.run_installer()
        self.assertEqual(result.returncode, 1)
        self.assertIn("AGENTS.md", result.stderr)
        self.assertEqual(agents.read_text(), "mine\n")
        self.assertFalse((self.profile() / "skills" / "tutor").exists())

    def test_missing_jas_fails(self) -> None:
        result = self.run_installer(with_jas=False)
        self.assertEqual(result.returncode, 1)
        self.assertIn("jas", result.stderr)
        self.assertFalse((self.jashome / "profiles").exists())

    def project(self) -> Path:
        project = self.tmp / "course"
        project.mkdir(exist_ok=True)
        return project

    def test_project_install_copies_skills_into_agents_dir(self) -> None:
        result = self.run_installer("--project", str(self.project()), with_jas=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        for skill in SKILLS:
            skill_dir = self.project() / ".agents" / "skills" / skill
            self.assertTrue((skill_dir / "SKILL.md").is_file())
            self.assertTrue((skill_dir / "scripts").is_dir() or skill != "diagram-design")
        self.assertFalse((self.jashome / "profiles").exists())
        self.assertEqual(self.calls(), "")
        self.assertIn(".agents/skills", result.stdout)

    def test_project_reinstall_replaces_managed_skills(self) -> None:
        self.assertEqual(self.run_installer("--project", str(self.project())).returncode, 0)
        stale = self.project() / ".agents" / "skills" / "tutor" / "stale.md"
        stale.write_text("old\n")
        result = self.run_installer("--project", str(self.project()))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(stale.exists())

    def test_project_install_refuses_unmanaged_skill_folder(self) -> None:
        own = self.project() / ".agents" / "skills" / "tutor"
        own.mkdir(parents=True)
        (own / "SKILL.md").write_text("mine\n")
        result = self.run_installer("--project", str(self.project()))
        self.assertEqual(result.returncode, 1)
        self.assertIn("tutor", result.stderr)
        self.assertEqual((own / "SKILL.md").read_text(), "mine\n")
        self.assertFalse((self.project() / ".agents" / "skills" / "researcher").exists())

    def test_project_must_exist(self) -> None:
        result = self.run_installer("--project", str(self.tmp / "missing"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("missing", result.stderr)

    def test_unknown_argument(self) -> None:
        result = self.run_installer("--bogus")
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
