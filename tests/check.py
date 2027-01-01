#!/usr/bin/env python3
"""Checks run in CI after build.py: structure, links, privacy, contrast.

    python build.py && python tests/check.py
"""
import hashlib
import html
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "_site"
OPTIONS = ("a", "b")
errors = []


def err(msg):
    errors.append(msg)


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = self.desc = self.lang = self.robots = None
        self.in_title = False
        self.headings, self.links, self.srcs, self.ids = [], [], [], set()
        self.labels_for, self.fields, self.iframes_no_title, self.imgs_no_alt = set(), [], 0, 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "title":
            self.in_title = True
        elif tag == "meta" and a.get("name") == "description":
            self.desc = a.get("content")
        elif tag == "meta" and a.get("name") == "robots":
            self.robots = a.get("content")
        elif re.fullmatch(r"h[1-6]", tag):
            self.headings.append(int(tag[1]))
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        elif tag in ("link",) and a.get("href"):
            self.srcs.append(a["href"])
        elif tag in ("script", "iframe", "img") and a.get("src"):
            self.srcs.append(a["src"])
            if tag == "iframe" and not a.get("title"):
                self.iframes_no_title += 1
            if tag == "img" and "alt" not in a:
                self.imgs_no_alt += 1
        elif tag == "label" and a.get("for"):
            self.labels_for.add(a["for"])
        elif tag in ("input", "textarea") and a.get("type") != "radio":
            self.fields.append(a.get("id"))

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title = (self.title or "") + data


def parse(path):
    p = Page()
    p.feed(path.read_text(encoding="utf-8"))
    return p


def check_pages():
    pages = {f: parse(f) for f in SITE.rglob("*.html")}
    for f, p in pages.items():
        rel = f.relative_to(SITE)
        if not p.title or not p.title.strip():
            err(f"{rel}: no <title>")
        if not p.desc:
            err(f"{rel}: no meta description")
        if p.lang not in ("en", "zh-Hans"):
            err(f"{rel}: bad lang {p.lang!r}")
        if not (p.robots and "noindex" in p.robots):
            err(f"{rel}: staging pages must be noindex")
        if p.headings.count(1) != 1:
            err(f"{rel}: expected one h1, found {p.headings.count(1)}")
        for prev, cur in zip(p.headings, p.headings[1:]):
            if cur > prev + 1:
                err(f"{rel}: heading jumps from h{prev} to h{cur}")
        if re.search(r"<built-in method|object at 0x|\{\{|\{%", f.read_text(encoding="utf-8")):
            err(f"{rel}: template code printed instead of text")
        if p.iframes_no_title or p.imgs_no_alt:
            err(f"{rel}: iframe without title or img without alt")
        for fid in p.fields:
            if fid not in p.labels_for:
                err(f"{rel}: form field {fid!r} has no label")
        for ref in p.links + p.srcs:
            if re.match(r"(https?:|mailto:|tel:|data:)", ref):
                continue
            target, _, frag = ref.partition("#")
            target, _, query = target.partition("?")
            if target.endswith((".css", ".js")):
                want = "v=" + hashlib.sha256((f.parent / target).resolve().read_bytes()).hexdigest()[:10]
                if query != want:
                    err(f"{rel}: {ref} needs ?{want}, or browsers mix new pages with old styles")
            t = f if not target else (f.parent / target).resolve()
            if t.is_dir():
                t = t / "index.html"
            if not t.exists():
                err(f"{rel}: broken link {ref}")
            elif frag and t.suffix == ".html":
                tp = pages.get(t) or parse(t)
                if frag != "top" and frag not in tp.ids:
                    err(f"{rel}: missing anchor {ref}")
        if rel.parts[0] in OPTIONS and f.read_text(encoding="utf-8").count('class="logo"') < 1:
            err(f"{rel}: the church logo is missing")
    return len(pages)


def check_same_content():
    """Both options carry the same words, photos, maps and forms; only the design differs."""
    def parts(opt, rel):
        t = (SITE / opt / rel).read_text(encoding="utf-8")
        m = re.sub(r"[\u2192\u00bb]|option [ab]", "", html.unescape(re.sub(r"<[^>]+>", " ", t[t.index("<main"):t.index("</main>")])).lower())
        return {"words": sorted(m.split()), "photos": re.findall(r"photos/([\w-]+)", t),
                "maps": t.count("<iframe"), "forms": t.count("<form")}
    for f in sorted((SITE / "a").rglob("*.html")):
        rel = f.relative_to(SITE / "a")
        a, b = parts("a", rel), parts("b", rel)
        for k in a:
            if a[k] != b[k]:
                err(f"{rel}: options A and B have different {k}")


def check_privacy():
    """Contact details are published as on the current site: every email and
    phone number on the built site must come from content/ (nothing scraped in by accident)."""
    email = re.compile(r"[\w.+-]+@[\w-]+\.[\w-]+(?:\.[\w-]+)*")
    phone = re.compile(r"\(?\d{3}\)?[-. ]\d{3}-\d{4}")
    source = "".join(p.read_text(encoding="utf-8") for p in (ROOT / "content").glob("*.py"))
    digits = lambda t: re.sub(r"\D", "", t)
    src_phones = {digits(m.group()) for m in phone.finditer(source)}
    for f in SITE.rglob("*.html"):
        text = f.read_text(encoding="utf-8")
        for m in email.finditer(text):
            if m.group() not in source:
                err(f"{f.relative_to(SITE)}: email {m.group()} is not in content/")
        for m in phone.finditer(text):
            if digits(m.group()) not in src_phones:
                err(f"{f.relative_to(SITE)}: phone {m.group()} is not in content/")


def check_style():
    """The owner bans em-dashes in anything written here."""
    for f in list(ROOT.rglob("*")):
        if ".git" in f.parts or "_site" in f.parts or not f.is_file() or f.suffix in (".woff2", ".png", ".jpg", ".jpeg"):
            continue
        if "\u2014" in f.read_text(encoding="utf-8", errors="ignore"):
            err(f"{f.relative_to(ROOT)}: contains an em-dash")


def lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


PAIRS = {
    "A": [("#2F2E2E", "#FFFFFF", "body text"), ("#012646", "#FFFFFF", "headings"), ("#012646", "#E6EEF5", "menu hover"),
          ("#2F2E2E", "#E6EEF5", "menu text on banner"), ("#5F5842", "#FFFFFF", "READ MORE"), ("#5F5842", "#FCFBF7", "READ MORE on cream"),
          ("#5F5842", "#E6EEF5", "verse reference"), ("#E6E6E6", "#2D2D2D", "footer"), ("#FFFFFF", "#012646", "primary button"),
          ("#4A3B00", "#FFF4CC", "confirm note"), ("#A10000", "#FCFBF7", "required star"), ("#012646", "#FCFBF7", "navy on cream")],
    "B": [("#2F2E2E", "#FBF8F0", "body text"), ("#012646", "#FBF8F0", "headings"), ("#6B634F", "#FBF8F0", "links on cream"),
          ("#6B634F", "#FFFFFF", "links on white"), ("#FFFFFF", "#012646", "nav current"), ("#011A31", "#F2EAD5", "menu hover and tags"),
          ("#FFFFFF", "#011A31", "hero text"), ("#F2EAD5", "#011A31", "footer"), ("#534E40", "#FBF8F0", "muted text"),
          ("#534E40", "#FFFFFF", "muted on white"), ("#011A31", "#FFFFFF", "button hover"), ("#4A3B00", "#FFF4CC", "confirm note"),
          ("#FFFFFF", "#1F2933", "staging bar"), ("#A10000", "#FFFFFF", "required star")],
}


def check_contrast():
    for opt, pairs in PAIRS.items():
        for fg, bg, what in pairs:
            r = ratio(fg, bg)
            if r < 4.5:
                err(f"option {opt}: {what} {fg} on {bg} has contrast {r:.2f} (< 4.5)")


if __name__ == "__main__":
    if not SITE.exists():
        sys.exit("run `python build.py` first")
    n = check_pages()
    check_same_content()
    check_privacy()
    check_style()
    check_contrast()
    if errors:
        print("\n".join(errors))
        sys.exit(f"{len(errors)} problem(s)")
    print(f"ok: {n} pages, same content in A and B, links, headings, labels, privacy, contrast")
