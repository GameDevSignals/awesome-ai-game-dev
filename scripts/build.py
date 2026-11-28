"""Validate the tool and paper catalogs and build the public Markdown pages."""
import argparse
import json
import re
from pathlib import Path

from paper_catalog import pages as paper_pages

ROOT = Path(__file__).resolve().parents[1]


def render(papers):
    entries = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    assert len({entry[2].lower() for entry in entries}) == len(entries)
    assert all(len(entry) == 5 and all(entry) and re.fullmatch(r"[\w.-]+/[\w.-]+", entry[2]) for entry in entries)
    groups = list(dict.fromkeys(entry[0] for entry in entries))
    paper_count = sum(len(section["papers"]) for section in papers["sections"])
    out = [
        "# Awesome AI Game Dev",
        "",
        "<picture>",
        '  <source media="(prefers-reduced-motion: no-preference)" srcset="assets/sprite-workbench.gif">',
        '  <img src="assets/sprite-workbench.png" width="1200" alt="A pixel artist’s workbench with an arcade joystick, character poses on a CRT and a small audio monitor.">',
        "</picture>",
        "",
        "A field guide to making games with AI. Find a tool, try it in a scene, and see what survives contact with the game engine.",
        "",
        f"**[{len(entries)} projects](#project-directory)** · **[{paper_count} papers](papers/README.md)** · **[Free game assets](resources.md#free-game-assets)** · **[Game music](resources.md#music-for-games)**",
        "",
        '<a name="three-experiments-to-start-with"></a>',
        "",
        "## Pick a side quest",
        "",
        "<details>",
        "<summary><strong>🎞️ Catch the wandering hat</strong> · Character animation</summary>",
        "",
        "Your swordsman looks right at rest. At full reach, the brim doubles in width. Pin the camera, canvas and seed, then step through the contact frame and the recovery. Composite the result on black and white and check the timing in the engine.",
        "",
        "[Sprite research](papers/sprites.md) · [Motion and rigging](papers/motion.md) · [Hosted animation tools](resources.md#hosted-creation-services)",
        "",
        "</details>",
        "",
        "<details>",
        "<summary><strong>🎧 Find the seam</strong> · Game audio</summary>",
        "",
        "Put an eight-bar battle loop in a room and stay for three repeats. Can you hear where the track restarts? Switch to exploration on the next bar and listen for a late beat or a chopped reverb tail.",
        "",
        "[Music downloads and AI composition](resources.md#music-for-games) · [Game audio research](papers/audio.md)",
        "",
        "</details>",
        "",
        "<details>",
        "<summary><strong>🗺️ Try to fool a maze score</strong> · Procedural levels</summary>",
        "",
        "Give a benchmark four copies of one maze, then four rotations. Predict which score changes before opening the run. It takes a short Python snippet to check your guess.",
        "",
        "[The maze, code and measured scores](collections.md#one-maze-four-orientations)",
        "",
        "</details>",
        "",
        '<a name="browse-by-task"></a>',
        "",
        "## Project directory",
        "",
        "Every project links to its authors. Each entry suggests a first test.",
        "",
    ]
    links = [f"[{group}](#{group.lower().replace(' ', '-')})" for group in groups]
    out.extend([" · ".join(links), ""])
    for group in groups:
        out.extend([f"### {group}", ""])
        for _, name, repo, description, test in (entry for entry in entries if entry[0] == group):
            out.extend([f"- **[{name}](https://github.com/{repo})** — {description}<br>", f"  *Try it.* {test}"])
        out.append("")
    out.extend([
        "## At the test bench",
        "",
        "- **Editor agents.** Start from a clean commit, request one scene edit, enter Play Mode and ask the agent to undo its change. Keep the diff and the capture. [Engine-agent research](papers/engine-agents.md)",
        "- **Inference speed.** Time a cold start and warm runs separately on the shipping device. Match input, output size and quality setting, and count failed attempts. [Efficiency papers](papers/efficiency.md)",
        "",
        "## How entries are selected",
        "",
        "We look for a primary source, a game-development use case and a result another developer can inspect. Published runs identify the version, inputs, hardware and measurements. [Community collections and run records](collections.md)",
        "",
        "Check the terms for the exact code, weights, training data or output you plan to use. [Assets and licenses](resources.md#free-game-assets)",
        "",
        "Have a failure case or a better test? Include the project revision and what happened in the game. Contributors and maintainers disclose when they built or fund a listed project. [Contribution guide](CONTRIBUTING.md)",
        "",
    ])
    return "\n".join(out)
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    catalog = json.loads((ROOT / "papers" / "catalog.json").read_text(encoding="utf-8"))
    generated = paper_pages(catalog)
    generated[Path("README.md")] = render(catalog)
    stale = []
    for relative, content in generated.items():
        path = ROOT / relative
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                stale.append(str(relative))
        else:
            path.write_text(content, encoding="utf-8")
    if stale:
        raise SystemExit("Regenerate with python3 scripts/build.py\n" + "\n".join(stale))
