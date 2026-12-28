"""Check all SkillAV documentation paths, translation structure and review records."""
from collections import Counter
import argparse
import hashlib
import json
from pathlib import Path
import posixpath as posix
import re
import sys
import unicodedata
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LANGS = ("en", "ko", "zh-CN", "ja", "es", "pt-BR")
LABELS = ("English", "한국어", "简体中文", "日本語", "Español", "Português (Brasil)")
PAGES = ("README.md", "review-guide.md", "reviews.md", "release-notes.md", "license.md")
EN = ("README.md", "docs/en/review-guide.md", "examples/reviews.md",
      "docs/en/release-notes.md", "docs/en/license.md")
RECORDS = ROOT / "docs/translation-reviews.json"
LINK = re.compile(r'\]\(([^)\n]*)\)|\bsrc="([^"]*)"')
HEAD = re.compile(r"^(#{1,6}) (.+)$", re.M)
VERDICT = re.compile(r"No issues found in scope|Hold|Block|Unable to assess", re.I)


def page(lang, n):
    return EN[n] if lang == "en" else f"docs/{lang}/{PAGES[n]}"


def slugs(text):
    # The current headings use plain text. Handle repeated headings like GitHub.
    seen = set()
    for _, title in HEAD.findall(text):
        base = "".join("-" if c == " " else c for c in title.lower().strip()
                       if c in " -_" or unicodedata.category(c)[0] in "LMN")
        slug = base
        counter = 0
        while slug in seen:
            counter += 1
            slug = f"{base}-{counter}"
        seen.add(slug)
        yield slug


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def cases(text):
    rows = re.findall(r"^\| (\d\d) \| [^|\n]+ \| ([^|\n]+) \|$", text, re.M)
    return [(num, [word.lower() for word in VERDICT.findall(answer)]) for num, answer in rows]


def shape(text):
    return {
        "heading levels": [len(level) for level, _ in HEAD.findall(text)],
        "tables": [line.count("|") for line in text.splitlines() if line.startswith(("| ", "> | "))],
        "numbered steps": re.findall(r"^(\d+)\. ", text, re.M),
        "prompts and quotes": len(re.findall(r"(?:\A|\n\n)> ", text)),
        "examples and decisions": cases(text),
        "version references": set(re.findall(r"(?<![A-Za-z0-9])v?\d+\.\d+(?:\.\d+)?(?![A-Za-z0-9])", text)),
        "code spans": set(re.findall(r"`([^`\n]+)`", text)) - {"name", "description"},
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--record", nargs=2, action="append", default=[], metavar=("LANG", "PAGE"),
                    help="Record a completed comparison, e.g. --record es README.md")
    args = ap.parse_args()
    for lang, filename in args.record:
        if lang not in LANGS[1:] or filename not in PAGES:
            ap.error("Use a target language and a page filename from CONTRIBUTING.md")
    errors = []
    docs = {}
    for lang in LANGS:
        for i in range(len(PAGES)):
            name = page(lang, i)
            if not (ROOT / name).is_file():
                errors.append(f"{name} is missing")
            else:
                docs[name] = read(name)
    if errors:
        sys.exit("\n".join(errors))

    anchors = {name: list(slugs(text)) for name, text in docs.items()}
    skill = read("skillav/SKILL.md")
    guide = skill.split("\n# ", 1)[-1].split("\n", 1)[-1].split("\n## MIT License")[0].strip()
    if not guide or guide not in docs[EN[1]]:
        errors.append("Refresh the English guide from skillav/SKILL.md")
    if read("LICENSE").partition("\n")[2].strip() not in docs[EN[4]]:
        errors.append("English license differs from LICENSE")
    if [n for n, _ in cases(docs[EN[2]])] != [f"{i:02}" for i in range(1, 17)]:
        errors.append("Check the 16 numbered English cases")
    if len(re.findall(r"^> ", docs[EN[0]], re.M)) != 4:
        errors.append("Check the four English README prompts")
    stats = Counter()
    external = set()
    source_links = {}
    known = {page(lang, i): (lang, i) for lang in LANGS for i in range(5)}
    names = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
             if ".git" not in p.relative_to(ROOT).parts and p.is_file()}

    def links(path, line):
        result = []
        for match in LINK.finditer(line):
            url = match[1] or match[2] or ""
            if url.startswith("https://") and urlsplit(url).hostname:
                external.add(url)
                result.append(url)
                continue
            file, _, anchor = unquote(url).partition("#")
            dest = posix.normpath(posix.join(posix.dirname(path), file)) if file else path
            if not url or dest not in names or dest.startswith("../"):
                errors.append(f"{path} has an invalid link to {url!r}")
            if anchor and anchor not in anchors.get(dest, []):
                errors.append(f"{path} has a missing section at {url}")
            result.append(dest + ("#" + anchor if anchor else ""))
            stats["internal"] += 1
        return result

    def semantic(path, lang, dest):
        name, _, anchor = dest.partition("#")
        if name not in known:
            return dest
        target_lang, index = known[name]
        if target_lang != lang:
            errors.append(f"{path} unexpectedly changes language at {dest}")
        # Compare the referenced section by position, even when the title is translated.
        section = anchors[name].index(anchor) if anchor in anchors[name] else None
        return (index, section)

    for lang, label in zip(LANGS, LABELS):
        for i, filename in enumerate(PAGES):
            path = page(lang, i)
            text = docs[path]
            lines = text.strip().splitlines()
            if len(lines) < 8 or "\ufffd" in text or "\x00" in text:
                errors.append(f"{path} is incomplete or incorrectly encoded")
                continue
            expected = [page(other, i) for other in LANGS if other != lang]
            if links(path, lines[0]) != expected or f"**{label}**" not in lines[0]:
                errors.append(f"{path} language tabs do not match the corresponding pages")
            menu = [page(lang, j) for j in range(5) if j != i]
            parts = lines[3].split(" · ")
            if (links(path, lines[3]) != menu or len(parts) != 5
                    or not re.fullmatch(r"\*\*.+\*\*", parts[i])):
                errors.append(f"{path} has an invalid menu or active item")
            prev = page(lang, i - 1) if i else path + "#skillav"
            if links(path, lines[-1]) != [prev, page(lang, (i + 1) % 5)]:
                errors.append(f"{path} has incorrect previous or next links")
            targets = Counter(semantic(path, lang, dest) for dest in links(path, "\n".join(lines[1:3] + lines[4:-1])))
            if lang == "en":
                source_links[i] = targets
            elif targets != source_links[i]:
                errors.append(f"{path} body links differ from English. Missing {source_links[i]-targets}, extra {targets-source_links[i]}")
            reference = shape(docs[EN[i]])
            for key, value in shape(text).items():
                if value != reference[key]:
                    errors.append(f"{path} differs from English in {key}")
    for extra in ("README.ko.md", "CONTRIBUTING.md"):
        links(extra, read(extra))
    if errors:
        sys.exit("\n".join(errors))

    # Each record binds a specific translation to a specific English revision.
    saved = json.loads(RECORDS.read_text(encoding="utf-8")) if RECORDS.exists() else {}
    stale = []
    for lang in LANGS[1:]:
        for i, filename in enumerate(PAGES):
            path = page(lang, i)
            pair = {"en": digest(docs[EN[i]]), "translation": digest(docs[path])}
            if [lang, filename] in args.record:
                saved[path] = pair
            if saved.get(path) != pair:
                stale.append(f"Review {path} against {EN[i]} before recording --record {lang} {filename}")
    if args.record:
        RECORDS.write_text(json.dumps(saved, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    if stale:
        sys.exit("\n".join(stale))
    print(f"OK: {len(docs)} pages, {stats['internal']} local references, "
          f"{len(external)} distinct HTTPS targets, 25 translation records, 16 cases per language.")
    print("HTTPS targets compared offline. Check availability and meaning during editorial review.")


if __name__ == "__main__":
    main()
