#!/usr/bin/env python3
"""Build the staging site: landing page + Option A + Option B into _site/.

    python build.py            # writes _site/
    python -m http.server -d _site 8000

The same content (content/*.py) is rendered with two different design
templates (templates/a, templates/b), so the two options differ in look
and layout, never in wording.
"""
import hashlib
import shutil
import sys
from pathlib import Path
from urllib.parse import quote

from jinja2 import Environment, FileSystemLoader

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / "content"))
from pages import ADDRESS, DIRECTIONS, EN, EN_NAV, MAP_EMBED  # noqa: E402
from pages_zh import ZH, ZH_NAV  # noqa: E402
from contacts import GENERAL, YOUTH  # noqa: E402

REPO = "https://github.com/PursuitOfDataScience/naper"
OUT = ROOT / "_site"

OPTIONS = {
    "a": {"name": "Option A", "nick": "Classic",
          "blurb": "Keeps the church\u2019s navy and cream and its two fonts. One centered header, one clear menu."},
    "b": {"name": "Option B", "nick": "Modern",
          "blurb": "The church\u2019s navy, cream and logo in a larger, friendlier layout: a sticky menu, photo banners, big cards."},
}

STR = {
    "en": {
        "lang": "en", "skip": "Skip to content", "menu": "Menu", "main_nav": "Main menu",
        "church": "The Church in Naperville", "tagline": "Meeting as the church in the city for all the believers",
        "home_label": "Home page", "switch": ("\u4e2d\u6587", "zh/index.html", "zh-Hans"),
        "f_contact": "General contact", "f_youth": "Youth service", "f_place": "Church assembly place", "f_pages": "Pages",
        "sunday": "Sundays at 10 AM", "directions": "Get directions",
        "confirm": "Church to confirm", "top": "Back to top", "copy": "\u00a9 2026 The Church in Naperville",
        "notes": "What changed on this page", "suggest": "Suggest a change", "preview": "Staging preview",
        "preview_text": "Not the official church website.", "see_other": "See {0}", "compare": "Compare both",
    },
    "zh": {
        "lang": "zh-Hans", "skip": "跳到正文", "menu": "菜单", "main_nav": "主菜单",
        "church": "瑞珀教会", "tagline": "为着所有信徒，在这城市聚会的教会",
        "home_label": "首页", "switch": ("English", "../index.html", "en"),
        "f_contact": "联系人", "f_youth": "青少年服侍", "f_place": "聚会地点", "f_pages": "页面",
        "sunday": "星期日上午10点", "directions": "获取路线",
        "confirm": "请教会确认", "top": "回到顶部", "copy": "© 2026 瑞珀教会",
        "notes": "What changed on this page", "suggest": "Suggest a change", "preview": "Staging preview",
        "preview_text": "Not the official church website.", "see_other": "See {0}", "compare": "Compare both",
    },
}

# Only photos without recognizable people. Photos of children or members stay out
# until the church confirms permission (see the "Church to confirm" boxes).
IMAGES = {
    "hands-raised": ("Hands raised and joined together in worship", "center 40%"),
    "hands-clasped": ("Two sets of hands held together", "center 45%"),
    "wheat-field": ("Golden wheat swaying in a field", "center 60%"),
    "garden-path": ("A flower-lined garden path in front of a brick and wood building", "center 55%"),
    "open-bible": ("Clasped hands resting on an open Bible", "center 50%"),
}
PAGE_IMAGES = {
    ("en", "index"): "hands-raised", ("en", "about"): "open-bible", ("en", "meetings"): "wheat-field",
    ("en", "children"): "hands-clasped", ("en", "youth"): "hands-raised", ("en", "prayer-request"): "hands-clasped",
    ("en", "location"): "garden-path",
    ("zh", "index"): "hands-raised", ("zh", "about"): "open-bible", ("zh", "meetings"): "wheat-field",
    ("zh", "location"): "garden-path",
}

FORMS = {
    "connect": {
        "title": "Send us a message", "submit": "Send message",
        "privacy": "We use your details only to reply to you.",
        "thanks": "Thank you. We have your message and will reply soon.",
        "fields": [
            {"name": "first", "label": "First name", "type": "text", "req": True, "ac": "given-name"},
            {"name": "last", "label": "Last name", "type": "text", "ac": "family-name"},
            {"name": "email", "label": "Email", "type": "email", "req": True, "ac": "email"},
            {"name": "phone", "label": "Phone (optional)", "type": "tel", "ac": "tel"},
            {"name": "reply", "label": "How should we reply?", "type": "radio", "options": ["Email", "Phone"]},
            {"name": "help", "label": "How can we help?", "type": "textarea", "req": True},
        ],
    },
    "prayer": {
        "title": "Share your request", "submit": "Send request",
        "privacy": "Prayer requests are read only by the people the church chooses. (Church to confirm who.)",
        "thanks": "Thank you. We have your request and will pray.",
        "fields": [
            {"name": "request", "label": "How can we pray for you?", "type": "textarea", "req": True},
            {"name": "first", "label": "First name (optional)", "type": "text", "ac": "given-name"},
            {"name": "last", "label": "Last name (optional)", "type": "text", "ac": "family-name"},
            {"name": "contact", "label": "May we contact you?", "type": "radio", "options": ["Yes", "No"]},
            {"name": "email", "label": "Email (needed only if you answered Yes)", "type": "email", "ac": "email",
             "required_if": "contact=Yes"},
        ],
    },
}


def suggest_url(opt, lang, page):
    label = f"{page['label']} (Chinese)" if lang == "zh" else page["label"]
    title = f"[{OPTIONS[opt]['name']}] {label}: "
    return (f"{REPO}/issues/new?template=suggestion.yml&title={quote(title)}"
            f"&option={quote(OPTIONS[opt]['name'])}&page={quote(label)}")


def version(path):
    """Short content hash for ?v=..., so a browser never pairs a new page with an old cached stylesheet."""
    return hashlib.sha256(path.read_bytes()).hexdigest()[:10]


def render_option(env, opt):
    ver = {"css": version(ROOT / "static" / opt / "style.css"), "js": version(ROOT / "static" / "shared" / "site.js")}
    for lang, pages, nav in (("en", EN, EN_NAV), ("zh", ZH, ZH_NAV)):
        s = STR[lang]
        for page in pages:
            file = ("zh/" if lang == "zh" else "") + ("index" if page["key"] == "index" else page["key"]) + ".html"
            up = "../../" if lang == "zh" else "../"
            root = "../" if lang == "zh" else ""
            other = "b" if opt == "a" else "a"
            img = PAGE_IMAGES.get((lang, page["key"]))
            html = env.get_template("base.html").render(
                img=img and {"name": img, "alt": IMAGES[img][0], "pos": IMAGES[img][1]},
                opt=opt, ver=ver, options=OPTIONS, other=other, lang=lang, s=s, page=page, nav=nav, root=root, up=up,
                file=file, forms=FORMS, general=GENERAL, youth=YOUTH, address=ADDRESS, directions=DIRECTIONS, map_embed=MAP_EMBED,
                other_href=f"{up}{other}/{file}", suggest=suggest_url(opt, lang, page), repo=REPO,
                nav_items=[(f"{k}.html", lbl, k == page["key"]) for k, lbl in nav],
            )
            dest = OUT / opt / file
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(html, encoding="utf-8")


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for opt in OPTIONS:
        env = Environment(loader=FileSystemLoader([str(ROOT / "templates" / opt), str(ROOT / "templates" / "shared")]),
                          autoescape=False, trim_blocks=True, lstrip_blocks=True)
        render_option(env, opt)
        shutil.copy(ROOT / "static" / opt / "style.css", OUT / opt / "style.css")
    shutil.copytree(ROOT / "static" / "shared", OUT / "assets")
    env = Environment(loader=FileSystemLoader(str(ROOT / "templates")), autoescape=False, trim_blocks=True, lstrip_blocks=True)
    (OUT / "index.html").write_text(env.get_template("landing.html").render(options=OPTIONS, repo=REPO), encoding="utf-8")
    (OUT / ".nojekyll").write_text("")
    n = sum(1 for _ in OUT.rglob("*.html"))
    print(f"built {n} pages into {OUT}")


if __name__ == "__main__":
    main()
