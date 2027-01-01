# naper <img src="docs/logo.svg" align="right" height="139" />

[![Build and deploy preview](https://github.com/PursuitOfDataScience/naper/actions/workflows/pages.yml/badge.svg)](https://github.com/PursuitOfDataScience/naper/actions/workflows/pages.yml)

**Two live preview designs for the Church in Naperville website. Look at both, then tell us which one you like.**

🌐 **Open the previews:** https://pursuitofdatascience.github.io/naper/

| | Look | Best for |
| :- | :- | :- |
| **Option A, Classic** | Navy and cream, serif headings, one centered header | A calm, familiar feel close to today's site |
| **Option B, Modern** | Navy and cream with the church logo, sticky pill menu, photo banners, big cards | A warmer, larger, friendlier first impression |

Both use the same words and include every fix from the review (working menu, clear hover colors, aligned pages, phone-friendly home page, new forms, English and 中文 pages).

## 🗳️ Share your opinion

1. Open Option A and Option B. Try the menu, the forms and a phone.
2. At the bottom of each page, open **What changed on this page**.
3. Yellow boxes marked **Church to confirm** are questions only the church can answer.
4. [Vote A or B](https://github.com/PursuitOfDataScience/naper/issues/new?template=vote.yml) or [suggest a change](https://github.com/PursuitOfDataScience/naper/issues/new?template=suggestion.yml).

## 🛠️ Run it on your computer

1. `git clone https://github.com/PursuitOfDataScience/naper && cd naper`
2. `pip install -r requirements.txt`
3. `python build.py && python tests/check.py`
4. `python -m http.server -d _site 8000`, then open http://localhost:8000

## 📁 Where things live

- `content/` holds the text, shared by both options. Edit words here once.
- `templates/a`, `templates/b` and `static/a`, `static/b` hold each design.
- Every push to `main` rebuilds and publishes the site.

## 🧹 Taking it down

These previews are not the official site. To remove them, turn off Pages under Settings, Pages, or delete the repository.
