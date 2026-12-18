"""The Claude Code plugin manifests stay in step with the package and the root skill."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _frontmatter(path):
    text = path.read_text(encoding="utf-8")
    return re.match(r"---\n(.*?)\n---\n", text.replace("\r\n", "\n"), re.S).group(1)


def test_versions_match_the_package():
    version = re.search(r'^version = "([^"]+)"', (ROOT / "pyproject.toml").read_text(encoding="utf-8"), re.M).group(1)
    plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
    entry = next(p for p in market["plugins"] if p["name"] == plugin["name"])
    assert plugin["version"] == entry["version"] == version
    assert entry["source"] == "./"


def test_plugin_skill_has_the_root_skill_frontmatter():
    assert _frontmatter(ROOT / "skills/app-design-md/SKILL.md") == _frontmatter(ROOT / "SKILL.md")
