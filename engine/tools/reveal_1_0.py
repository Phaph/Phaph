"""1.0 skills revealed before launch, read from poe2db.tw (Duelist / Shadow pages; their numbers are GGG's
announcement tooltips, one gem level each). Pre-launch data only: replace with PoB 1.0 / game data when they exist.

  python tools/reveal_1_0.py parse <dir of saved poe2db pages> [names.json]  -> data/reveal_1_0/skills.json
"""
from __future__ import annotations

import html
import json
import re
import sys
import time
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[1]
OUT = ENGINE / "data" / "reveal_1_0" / "skills.json"


def page_text(raw: str) -> str:
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", raw, flags=re.S)
    t = re.sub(r"<br\s*/?>|</div>|</p>|</li>|</tr>", "\n", t)
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n\s*\n+", "\n", t)
    a = t.find("Spanish")
    b = t.find("Skills can be managed")
    return t[a + 7:b if b > 0 else len(t)]


def title_of(raw: str) -> str | None:
    m = re.search(r"<title>(.*?)</title>", raw, flags=re.S)
    return html.unescape(m.group(1)).split(" - PoE2DB")[0].strip() if m else None


def parse(text: str, name: str | None = None) -> dict | None:
    """The gem tooltip as fields + its sections (sub-skills / modes) as lines, plus the tooltip text itself.
    None: not a gem page (a mechanic or passive page)."""
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    starts = ("Tier:", "Level:", "Category:")
    try:
        i = next(k for k, l in enumerate(lines) if l.startswith(starts))
    except StopIteration:
        return None
    head = lines[:i]
    # The tooltip header: name, kind (Attack / Spell / Support ...), tags. The page's own title gives the name.
    # Some titles are the URL slug ("Liberators_Chariot"): match letters only, keep the tooltip's spelling.
    def key(x):
        return re.sub(r"[^a-z0-9]", "", (x or "").lower())
    try:
        n = max(k for k, l in enumerate(head) if key(l) == key(name))
        name = head[n]
    except ValueError:
        n = len(head) - 3
    rest = head[n + 1:]
    rec = {"name": name, "kind": rest[0] if rest else None,
           "tags": [x.strip() for x in rest[1].split(",")] if len(rest) > 1 else []}
    k = i
    fields = {}
    while k < len(lines) and re.match(r"^[A-Z][A-Za-z ()]+: ", lines[k]):
        key, val = lines[k].split(": ", 1)
        fields.setdefault(key, []).append(val)
        k += 1
    rec["fields"] = {key: v[0] if len(v) == 1 else v for key, v in fields.items()}
    lvl = re.match(r"(\d+)", rec["fields"].get("Level", ""))
    rec["gem_level"] = int(lvl.group(1)) if lvl else None
    rec["description"] = lines[k] if k < len(lines) else ""
    end = next((m for m in range(k, len(lines)) if lines[m].startswith(("Place into a Skill", "Edit", "Wikis Content"))), len(lines))
    body = lines[k + 1:end]
    # Sections: a title is a short line without digits that isn't a sentence.
    sections, cur = [], {"title": None, "lines": []}
    for l in body:
        if len(l) < 30 and not re.search(r"\d", l) and not l.endswith(".") and l[0].isupper() and ":" not in l:
            if cur["lines"] or cur["title"]:
                sections.append(cur)
            cur = {"title": l, "lines": []}
        else:
            cur["lines"].append(l)
    if cur["lines"] or cur["title"]:
        sections.append(cur)
    rec["sections"] = sections
    rec["tooltip"] = "\n".join(lines[max(n, 0):end])[:6000]
    return rec


def main(pages: Path, names_file: Path | None) -> None:
    names = json.loads(names_file.read_text()) if names_file else {}
    cls_of = {n: c for c, ns in names.items() for n in ns}
    out, skipped = {}, []
    for f in sorted(pages.glob("*.html")):
        raw = f.read_text(encoding="utf-8", errors="replace")
        rec = parse(page_text(raw), title_of(raw))
        if not rec:
            skipped.append(f.stem)
            continue
        # Mechanic pages (Stealth, Darkness, Shade, Ambushing) quote a gem tooltip too: flagged, kept for their text.
        rec["is_gem"] = rec["kind"] in ("Attack", "Spell", "Support", "Buff", "Warcry", "Detonator", "Minion", "Banner")
        rec["page"] = f"https://poe2db.tw/us/{f.stem}"
        rec["shown_on"] = cls_of.get(f.stem)
        out[rec["name"] or f.stem] = rec
    OUT.write_text(json.dumps({"source": "poe2db.tw class pages (GGG 1.0 announcement tooltips)",
                               "fetched": time.strftime("%Y-%m-%d"), "status": "pre-launch, not in PoB",
                               "not_gems": skipped, "skills": out}, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"{len(out)} skills, not gems: {skipped}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "parse":
        main(Path(a[1]), Path(a[2]) if len(a) > 2 else None)
