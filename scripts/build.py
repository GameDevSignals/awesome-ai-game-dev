"""Validate the tool and paper catalogs and build the public Markdown pages."""
import argparse
import json
import re
from pathlib import Path

from paper_catalog import pages as paper_pages

ROOT=Path(__file__).resolve().parents[1]
def render(papers):
    entries=json.loads((ROOT/"catalog.json").read_text())
    assert len(set(x[2].lower() for x in entries))==len(entries)
    assert all(len(x)==5 and all(x) and re.fullmatch(r"[\w.-]+/[\w.-]+",x[2]) for x in entries)
    groups=list(dict.fromkeys(e[0] for e in entries))
    out=["# Awesome AI Game Dev","",
        "A field guide for game developers choosing AI tools and research to try in production. Each tool entry links to its primary repository and suggests a small test.","",
        f"[Research library](papers/README.md) · {sum(len(s['papers']) for s in papers['sections'])} papers across {len(papers['sections'])} topics, with reading notes and suggested experiments.","",
        "Browse [free game assets](resources.md#free-game-assets), [hosted art and animation services](resources.md#hosted-creation-services), and [game music downloads and AI composition](resources.md#music-for-games). Find the [community collections behind this guide](collections.md).","",
        "## Browse by task",""]
    for g in groups:out.append("- ["+g+"](#"+g.lower().replace(" ","-")+")")
    out.extend(["","## Three experiments to start with","",
        "- **Generate a usable attack sprite.** Fix the starting pose, camera, canvas and seed. Inspect the weapon on the contact frame, composite every frame on black and white, then test the delivered timings inside the game.",
        "- **Let an agent edit a scene.** Record a clean starting commit, let it perform one change, run the project, and ask it to revert. Save the diff and a play-mode capture.",
        "- **Benchmark inference on the shipping device.** Log the cold start separately, keep failed runs in the report, and compare warm latency for the same input, output size and quality setting.",""])
    for group in groups:
        out+=["## "+group,"","| Project | What it does | First test |","|---|---|---|"]
        for _,name,repo,what,test in (r for r in entries if r[0]==group):
            out.append("| "+name+" · [repository](https://github.com/"+repo+") | "+what+" | "+test+" |")
        out+=[""]
    out+=["## How entries are selected","",
        "We look for a primary source, a concrete game-development use case, and a result someone else can inspect. The tests above are suggestions. Published test results will identify the version, input, hardware and measurements.",
        "","Code, checkpoints, training data and outputs can have different terms. Follow the upstream documents for the exact artifact you plan to use.",
        "","Corrections, counterexamples and reproducible comparisons are welcome. Include a disclosure if you built or fund the project you are submitting. The same rule applies to maintainers. [Contribution guide](CONTRIBUTING.md)",""]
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
