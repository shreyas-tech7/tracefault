"""Standard files from the December 2026 cleanup."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STANDARD = [
    "AGENTS.md",
    "CLAUDE.md",
    "README.md",
    "RUNBOOK.md",
    ".env.example",
    ".gitignore",
    ".gitattributes",
]


def test_standard_files_exist():
    assert [f for f in STANDARD if not (ROOT / f).is_file()] == []


def test_claude_md_imports_agents_md():
    assert "@AGENTS.md" in (ROOT / "CLAUDE.md").read_text().splitlines()


def test_gitignore_keeps_secrets_out():
    lines = (ROOT / ".gitignore").read_text().splitlines()
    for need in (".env", ".env.*", "!.env.example", "*.pem", "*.key", "settings.local.json"):
        assert need in lines, need
