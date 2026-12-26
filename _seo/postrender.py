"""Post-render SEO fixes for the Kavexis Quarto site.

Runs after every `quarto render` (see `post-render` in _quarto.yml) and edits
the built HTML in the output folder:

1. Adds <link rel="canonical"> and og:url to every page, using the clean
   folder URL for index.html pages (for example /blog/ not /blog/index.html).
2. Points internal links at the same clean folder URLs.
3. Removes Quarto's hidden title block on pages that show their own heading
   in a banner, so each page has a single H1.
4. Rewrites sitemap.xml to use the clean URLs.
5. Drops the " – Kavexis" suffix Quarto adds to a page title that already
   starts with the firm's name (the home page), so it isn't said twice.

It only uses the Python standard library and is safe to run more than once.
"""
import os
import re
from pathlib import Path

PROJECT = Path(os.environ.get("QUARTO_PROJECT_DIR", "."))
OUT = PROJECT / os.environ.get("QUARTO_PROJECT_OUTPUT_DIR", "_site")


def site_url() -> str:
    text = (PROJECT / "_quarto.yml").read_text(encoding="utf-8")
    m = re.search(r'^\s*site-url:\s*"?([^"\n]+)"?\s*$', text, re.M)
    return m.group(1).strip().rstrip("/") if m else ""


SITE = site_url()

# href="..../index.html" or href="index.html#x" on relative links only
INDEX_HREF = re.compile(r'href="((?:\.{1,2}/)*(?:[^":#?]*/)?)index\.html((?:#[^"]*)?)"')
TITLE_TWICE = re.compile(r"<title>(Kavexis\b[^<]*?) – Kavexis</title>")
HIDDEN_TITLE = re.compile(
    r'<header id="title-block-header" class="quarto-title-block[^"]*">\s*'
    r'<h1 class="title[^"]*">.*?</h1>\s*</header>',
    re.S,
)


def clean_path(rel: str) -> str:
    rel = rel.replace(os.sep, "/")
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[: -len("index.html")]
    return "/" + rel


def fix_href(m: re.Match) -> str:
    prefix, anchor = m.group(1), m.group(2)
    return f'href="{prefix or "./"}{anchor}"'


def fix_page(path: Path) -> None:
    rel = path.relative_to(OUT).as_posix()
    html = path.read_text(encoding="utf-8")
    new = INDEX_HREF.sub(fix_href, html)

    if "ds-page-banner" in new or "ds-hero" in new:
        new = HIDDEN_TITLE.sub("", new, count=1)

    new = TITLE_TWICE.sub(r"<title>\1</title>", new, count=1)

    if SITE and rel != "404.html" and 'rel="canonical"' not in new:
        url = SITE + clean_path(rel)
        tags = f'<link rel="canonical" href="{url}">\n'
        if 'property="og:url"' not in new:
            tags += f'<meta property="og:url" content="{url}">\n'
        new = new.replace("</head>", tags + "</head>", 1)

    if new != html:
        path.write_text(new, encoding="utf-8")


def fix_sitemap() -> None:
    sitemap = OUT / "sitemap.xml"
    if sitemap.exists():
        text = sitemap.read_text(encoding="utf-8")
        new = re.sub(r"/index\.html</loc>", "/</loc>", text)
        if new != text:
            sitemap.write_text(new, encoding="utf-8")


def main() -> None:
    if not OUT.is_dir():
        return
    for path in OUT.rglob("*.html"):
        if "site_libs" in path.parts:
            continue
        fix_page(path)
    fix_sitemap()


if __name__ == "__main__":
    main()
