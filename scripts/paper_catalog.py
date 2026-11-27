"""Render the task-based research guide from its catalog."""

import re
from pathlib import Path
from urllib.parse import urlsplit


def anchor(paper):
    return "paper-" + paper["id"].replace(".", "-")


def author_credit(names):
    if len(names) <= 3:
        return ", ".join(names)
    return names[0] + " et al."


def validate_catalog(catalog):
    papers, slugs, urls = set(), set(), set()
    for section in catalog["sections"]:
        slug = section["slug"]
        if slug in slugs or not re.fullmatch(r"[a-z0-9-]+", slug):
            raise ValueError(f"Invalid or duplicate topic slug: {slug}")
        slugs.add(slug)
        if not section["papers"] or not section["title"] or not section["question"]:
            raise ValueError(f"Incomplete topic: {slug}")
        for paper in section["papers"]:
            ident, url = paper["id"], paper["url"]
            if ident in papers or url in urls or not re.fullmatch(r"[a-z0-9.-]+", ident):
                raise ValueError(f"Invalid or duplicate paper: {ident}")
            papers.add(ident)
            urls.add(url)
            if not all(paper[k] for k in ("title", "short", "authors", "year", "source", "reading_note", "suggested_test")):
                raise ValueError(f"Incomplete paper: {ident}")
            if not all(isinstance(name, str) and name.strip() for name in paper["authors"]):
                raise ValueError(f"Invalid author list: {ident}")
            if paper["source"] == "arXiv":
                revision = str(paper.get("revision", ""))
                if not re.fullmatch(r"[1-9]\d*", revision) or url != f"https://arxiv.org/abs/{ident}v{revision}":
                    raise ValueError(f"Unpinned arXiv source: {ident}")
            links = [url]
            if "companion" in paper:
                links.append(paper["companion"]["url"])
            if any(urlsplit(link).scheme != "https" or not urlsplit(link).hostname for link in links):
                raise ValueError(f"Invalid source URL: {ident}")
    for route in catalog["reading_paths"]:
        picks = route["papers"]
        if not picks or len(set(picks)) != len(picks) or not set(picks) <= papers:
            raise ValueError(f"Invalid reading path: {route['title']}")


def pages(catalog):
    validate_catalog(catalog)
    sections = catalog["sections"]
    positions = {p["id"]: (s, p) for s in sections for p in s["papers"]}
    index = [
        "# Research papers for game developers", "",
        f"{len(positions)} papers in {len(sections)} topics. Start with a production question or browse a topic. "
        "Each entry pairs a reading note with a small experiment you can try in a game project.", "",
        "[Tool directory](../README.md) · [Machine-readable paper catalog](catalog.json)", "",
        "## Choose a reading path", "",
    ]
    for route in catalog["reading_paths"]:
        links = []
        for ident in route["papers"]:
            section, paper = positions[ident]
            links.append(f"[{paper['short']}]({section['slug']}.md#{anchor(paper)})")
        index += [f"**{route['title']}**", "", route["note"], "", " → ".join(links), ""]
    index += ["## Browse all topics", "", "| Topic | Papers | Question |", "|---|---:|---|"]
    for section in sections:
        index.append(f"| [{section['title']}]({section['slug']}.md) | {len(section['papers'])} | {section['question']} |")
    index += ["", "## Reading the evidence", "",
              "Reading notes summarize the cited authors' work. Each suggested test is an editorial proposal. "
              "Claims of independent reproduction require a run record with inputs, versions, outputs and measurements.",
              "", "For arXiv entries, the year is the first posting year and the link pins the revision used for this guide. "
              "The source label identifies the document cited. Publisher and conference entries use the publication year.",
              "", "[How to suggest a paper](../CONTRIBUTING.md#research-papers)", ""]
    files = {Path("papers/README.md"): "\n".join(index)}
    for section in sections:
        page = [f"# {section['title']}", "", section["question"], "", "[All research topics](README.md)", "",
                "## Papers in this topic", ""]
        for paper in section["papers"]:
            page.append(f"- [{paper['short']}](#{anchor(paper)})")
        page.append("")
        for paper in section["papers"]:
            edition = paper["source"]
            if paper.get("revision"):
                edition += " v" + str(paper["revision"])
            links = [f"[Paper]({paper['url']})"]
            if "companion" in paper:
                extra = paper["companion"]
                links.append(f"[{extra['label']}]({extra['url']})")
            page += [f'<a name="{anchor(paper)}"></a>', "", "## " + paper["title"], "",
                     f"{author_credit(paper['authors'])} · {paper['year']} · {edition}", "",
                     paper["reading_note"], "", "**Suggested test.** " + paper["suggested_test"], "",
                     " · ".join(links), ""]
        files[Path("papers", section["slug"] + ".md")] = "\n".join(page)
    return files
