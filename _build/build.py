#!/usr/bin/env python3
"""Build the site: index page, 14 article pages, sitemap."""
import os, re, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BASE = "https://qalabi.github.io/grace-period/"
SITE = "Every rule, explained"
CHECKED = "16 December 2026"

sys.path.insert(0, HERE)
from articles_a import ARTICLES_A
from articles_b import ARTICLES_B

ARTICLES = ARTICLES_A + ARTICLES_B  # 02..14, article 01 is handled separately

GROUPS = [
    ("Credit cards", ["02", "03", "04", "05", "06"]),
    ("Your credit file", ["07", "08"]),
    ("Borrowing", ["09", "10", "11", "12"]),
    ("Payments", ["13", "14"]),
]

HEAD_01 = {
    "slug": "21-day-grace-period",
    "num": "01",
    "title": "The 21-day window",
    "short": "At least 21 days interest-free on a credit card, and what day 22 costs.",
    "meta": "Canadian credit cards give you at least 21 days to pay before interest starts. What day 22 costs, and why leaving $40 unpaid can cost you $26.21.",
    "published": "2026-12-09",
}

ALL = [HEAD_01] + [{"slug": a["slug"], "num": a["num"], "title": a["title"],
                   "short": a["short"], "meta": a["meta"],
                   "published": a.get("published", "2026-12-16")} for a in ARTICLES]

def head_meta(num, title, meta, slug, published):
    url = BASE + slug + "/"
    ld = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": title,
        "description": meta,
        "url": url,
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "datePublished": published,
        "dateModified": "2026-12-16",
        "inLanguage": "en-CA",
        "isPartOf": {"@type": "WebSite", "name": SITE, "url": BASE},
        "author": {"@type": "Organization", "name": SITE},
        "publisher": {"@type": "Organization", "name": SITE},
    }
    return f"""<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | {SITE}</title>
<meta name="description" content="{meta}">
<meta name="theme-color" content="#fdfcfb">
<meta name="robots" content="index,follow">
<link rel="icon" href="data:,">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{meta}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="{SITE}">
<meta name="twitter:card" content="summary">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>"""

def topbar(prefix):
    return f"""<nav class="topbar">
  <a class="brand" href="{prefix}">Every rule, explained</a>
  <a class="alllink" href="{prefix}">All 14 rules</a>
</nav>"""

def pager(num):
    i = [a["num"] for a in ALL].index(num)
    prev_a = ALL[i - 1] if i > 0 else None
    next_a = ALL[i + 1] if i + 1 < len(ALL) else None
    def link(a, cls, arrow):
        if not a:
            return '<span class="empty">&nbsp;</span>'
        return f'<a class="{cls}" href="../{a["slug"]}/">{arrow} {a["num"]} {a["title"]}</a>'
    return f"""<nav class="pager">
  {link(prev_a, "prev", "&larr;")}
  {link(next_a, "next", "&rarr;")}
</nav>"""

def wrap_tables(html):
    return re.sub(r'<table class="table">(.*?)</table>',
                  lambda m: '<div class="table-scroll"><table class="table">' + m.group(1) + '</table></div>',
                  html, flags=re.S)

def article_page(a):
    body = wrap_tables(a["body"].strip())
    return f"""<!doctype html>
<html lang="en">
<head>
{head_meta(a["num"], a["title"], a["meta"], a["slug"], a.get("published", "2026-12-16"))}
<link rel="stylesheet" href="../style.css">
</head>
<body>
{topbar("../")}
<main class="wrap">

{body}

<section class="sec sources">
  <p class="label">Sources</p>
  <h2>Where every figure comes from</h2>
  <ul>
{a["sources"].strip()}
  </ul>
</section>

<footer class="closing">
{a["closing"].strip()}
  <p class="stamp">Checked {a.get("checked", CHECKED)}. This page explains published rules and does not recommend any product.</p>
</footer>

{pager(a["num"])}

</main>
</body>
</html>
"""

def article_01():
    src = open(os.path.join(HERE, "_src-article01.html"), encoding="utf-8").read()
    inner = src.split('<main class="wrap">', 1)[1].rsplit("</main>", 1)[0].strip()
    return f"""<!doctype html>
<html lang="en">
<head>
{head_meta("01", HEAD_01["title"], HEAD_01["meta"], HEAD_01["slug"], HEAD_01["published"])}
<link rel="stylesheet" href="../style.css">
</head>
<body>
{topbar("../")}
<main class="wrap">

{inner}

{pager("01")}

</main>
</body>
</html>
"""

def idx_list(nums):
    out = []
    for n in nums:
        a = next(x for x in ALL if x["num"] == n)
        out.append(f"""    <li><a href="{a["slug"]}/"><span class="idx-n">{a["num"]}</span><span><span class="idx-t">{a["title"]}</span><span class="idx-d">{a["short"]}</span></span></a></li>""")
    return "\n".join(out)

def index_page():
    groups = []
    for name, nums in GROUPS:
        groups.append(f"""<section class="sec idx-group">
  <p class="label">{name}</p>
  <ul class="idx">
{idx_list(nums)}
  </ul>
</section>""")
    groups_html = "\n\n".join(groups)
    ld = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": "Cards, loans and payments in Canada",
        "url": BASE,
        "description": "Fourteen rules that decide what borrowing costs in Canada, each with the figure behind it and the regulator or law it comes from.",
        "inLanguage": "en-CA",
        "hasPart": [{"@type": "Article", "headline": a["title"], "url": BASE + a["slug"] + "/"} for a in ALL],
    }
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Cards, loans and payments in Canada | {SITE}</title>
<meta name="description" content="Fourteen plain-English articles on Canadian credit cards, credit reports, payday loans, personal loans, lines of credit, buy now pay later plans, debit cards and cheque holds, each with the number behind it and the source.">
<meta name="theme-color" content="#fdfcfb">
<meta name="robots" content="index,follow">
<link rel="icon" href="data:,">
<link rel="canonical" href="{BASE}">
<meta property="og:type" content="website">
<meta property="og:title" content="Cards, loans and payments in Canada">
<meta property="og:description" content="Fourteen rules that decide what borrowing costs in Canada, each with the figure behind it and where it comes from.">
<meta property="og:url" content="{BASE}">
<meta property="og:site_name" content="{SITE}">
<meta name="twitter:card" content="summary">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="stylesheet" href="style.css">
</head>
<body>
<nav class="topbar">
  <span class="brand">Every rule, explained</span>
</nav>
<main class="wrap">

  <header class="head">
    <p class="eyebrow">Canada</p>
    <h1>Cards, loans and payments, explained</h1>
    <p class="intro">Fourteen rules that decide what borrowing costs in Canada. Each article carries the number, the date it was checked, and the regulator, law or agreement the number comes from.</p>
  </header>

  <section class="sec">
    <p class="label">Start here</p>
    <h2>The 21-day window</h2>
    <p>A Canadian credit card gives you at least 21 days to pay before interest starts. Leave $40 of a $1,240 statement unpaid and the bill is $26.21, charged from the day you bought the thing, not from the due date.</p>
    <p><a href="21-day-grace-period/">Read the article</a></p>
  </section>

{groups_html}

  <section class="sec">
    <p class="label">How this works</p>
    <h2>Numbers first, sources attached</h2>
    <p>Every figure on these pages is a published one: a rule from the Financial Consumer Agency of Canada, a rate from the Bank of Canada, a clause in a cardholder agreement, or a section of the Criminal Code. The date each page was checked sits at the bottom, because rates move.</p>
    <p>Nothing here is financial advice, a recommendation of any product, or an offer. It is a description of the rules as they stand, so you can read your own agreement with the numbers in hand.</p>
  </section>

  <footer class="closing">
    <p class="stamp">Checked {CHECKED}. Rules and rates are those published by the sources listed on each page.</p>
  </footer>

</main>
</body>
</html>
"""

def sitemap():
    rows = []
    for a in ALL:
        loc = BASE + a["slug"] + "/"
        rows.append(f"""  <url>
    <loc>{loc}</loc>
    <lastmod>2026-12-16</lastmod>
    <changefreq>monthly</changefreq>
    <priority>{"0.9" if a["num"] == "01" else "0.7"}</priority>
  </url>""")
    rows.insert(0, f"""  <url>
    <loc>{BASE}</loc>
    <lastmod>2026-12-16</lastmod>
    <changefreq>weekly</changefreq>
    <priority>1.0</priority>
  </url>""")
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(rows) + "\n</urlset>\n"

def main():
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(index_page())
    for a in ARTICLES:
        d = os.path.join(ROOT, a["slug"])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(article_page(a))
    d = os.path.join(ROOT, "21-day-grace-period")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(article_01())
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sitemap())
    print("pages:", 1 + len(ARTICLES) + 1)

if __name__ == "__main__":
    main()
