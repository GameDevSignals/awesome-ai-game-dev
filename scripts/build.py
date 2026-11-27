"""Validate the catalog; generate the public README from hand-written entries."""
import argparse
import json
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
def render():
    entries=json.loads((ROOT/"catalog.json").read_text())
    assert len(set(x[2].lower() for x in entries))==len(entries)
    assert all(len(x)==5 and all(x) and re.fullmatch(r"[\w.-]+/[\w.-]+",x[2]) for x in entries)
    groups=list(dict.fromkeys(e[0] for e in entries))
    out=["# Awesome AI Game Dev","",
        "A field guide for game developers choosing AI tools. Each entry links to its primary repository and suggests one small test you can run in a real production pipeline.","",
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
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--check",action="store_true");a=ap.parse_args();path=ROOT/"README.md"
    if a.check:raise SystemExit(0 if path.is_file() and path.read_text()==render() else 1)
    path.write_text(render())
