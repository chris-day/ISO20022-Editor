"""Check the built site, original inventory and native Markdown exports."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import tomllib
from xml.etree import ElementTree
from urllib.parse import unquote, urljoin, urlsplit

from bs4 import BeautifulSoup

assert __debug__, "Run without -O"
site = Path("site")
docs = Path("docs")
config = tomllib.loads(Path("zensical.toml").read_text())["project"]
base = config["site_url"]
assert base.endswith("/")
manifest = json.loads(Path("scripts/migration.json").read_text())
sources = manifest["sources"]
targets = [p for p in sources.values() if isinstance(p, str)]
targets.extend(sources["Help/guide.html"].values())
assert Counter(targets) == Counter(str(p.relative_to(docs)) for p in docs.rglob("*") if p.is_file())
assert len(set(t.casefold() for t in targets)) == len(targets)
assert all(Path(p).is_file() for p in manifest["retained"])
if Path("Help").exists():
    assert {str(p) for p in Path("Help").rglob("*") if p.is_file()} == {
        p for p in sources if p.startswith("Help/")
    }, "Review changed local help inventory before publication"
figures = manifest["pdf_figures"]
assert set(figures) == {t for t in targets if t.startswith("images/") and t.endswith(".png")}
for src, digest in manifest["sha256"].items():
    if Path(src).is_file():
        assert sha256(Path(src).read_bytes()).hexdigest() == digest, src
    if src.endswith((".png", ".svg", ".pdf")):
        dest = sources[src]
        # The updated PDF supersedes screenshots in the original desktop Help.
        expected = figures[dest]["sha256"] if dest in figures else digest
        for root in (docs, site):
            assert sha256((root / dest).read_bytes()).hexdigest() == expected, dest
pages = [p for p in targets if p.endswith(".md")]
ranges = manifest["manual_pages"]
manual = []
for span, topic in ranges.items():
    bounds = list(map(int, span.split("–")))
    assert bounds[0] == len(manual) + 1 and bounds[-1] >= bounds[0], span
    manual.extend([topic] * (bounds[-1] - bounds[0] + 1))
assert len(manual) == 45
for image, figure in figures.items():
    page = figure["page"]
    assert 1 <= page <= len(manual), page
    assert f"]({image})" in (docs / manual[page - 1]).read_text(), (page, image)
assert Counter(ranges.values()) == Counter(set(pages) - {"guide.md"})
nav = {name: [next(iter(link.values())) for link in links]
       for group in config["nav"] for name, links in group.items()}
sections = config["plugins"]["llmstxt"]["sections"]
assert len(nav) == len(config["nav"]) and nav == sections
assert Counter(p for group in nav.values() for p in group) == Counter(pages)
routes = {p: "" if p == "index.md" else p[:-3] + "/" for p in pages}
sitemap = ElementTree.parse(site / "sitemap.xml")
assert Counter(node.text for node in sitemap.iterfind(".//{*}loc")) == Counter(
    base + route for route in routes.values())
exports = [base + routes[p] + "index.md" for group in sections.values() for p in group]
llms = (site / "llms.txt").read_text()
assert re.findall("^## (.+)$", llms, re.M) == list(sections)
assert re.findall(r"\]\(<([^>]+)>\)", llms) == exports
assert {base + str(p.relative_to(site)) for p in site.rglob("*.md")} == set(exports)
assert {str(p.relative_to(site)) for p in site.rglob("*.html")} == {
    r + "index.html" for r in routes.values()} | {"404.html"}
assert {row["location"].split("#")[0] for row in json.loads(
    (site / "search.json").read_text())["items"]} == set(routes.values())
anchors = {}
references = []
images = set()
for path in site.rglob("*"):
    if not path.is_file():
        continue
    raw = path.read_bytes()
    assert not re.search(rb"/var/software/|/home/abinitio/|file:///|github_pat_|ghp_[A-Za-z0-9]{36}|BEGIN [A-Z ]*PRIVATE KEY", raw), path
    rel = str(path.relative_to(site))
    if path.suffix not in {".html", ".md"} and rel not in targets:
        assert rel in {"search.json", "sitemap.xml", "llms.txt"} or (
            rel.startswith(("assets/javascripts/", "assets/stylesheets/"))
            and (path.suffix in {".js", ".css"} or path.name == "LICENSE")
        ), f"Unexpected published file {rel}"
    if path.suffix == ".md":
        references.extend((rel, url) for url in re.findall(r"\]\(<([^>]+)>\)", raw.decode()))
    if path.suffix != ".html":
        continue
    soup = BeautifulSoup(raw.decode(), "html.parser")
    anchors[rel] = {node["id"] for node in soup.select("[id]")}
    if rel != "404.html":
        assert soup.select_one('link[rel="canonical"]')["href"] == base + rel.removesuffix("index.html")
        assert not soup.select(".mermaid, iframe, object, embed"), f"Review embedded resources in {rel}"
    if rel == "practice/index.html":
        assert soup.select_one('ol[start="3"]')
    assert soup.select_one('footer a[href="#__consent"]')
    assert "Made with" not in soup.footer.get_text()
    assert soup.select_one("a.md-source")["href"] == config["repo_url"]
    assert soup.select_one('link[rel="icon"]')["href"].endswith(config["theme"]["favicon"])
    for node in soup.select("[href], [src]"):
        url = node.get("href", node.get("src"))
        if node.name in ("img", "script"):
            assert urljoin(base + rel, url).startswith(base), url
        references.append((rel, url))
    if rel == "index.html":
        assert len(soup.select("article a.md-button")) == 2
        links = [urljoin(base, a["href"]) for a in soup.select(".md-nav--primary a.md-nav__link[href]")
                 if not a["href"].startswith("#")]
        assert Counter(links) == Counter(base + r for r in routes.values()), links

for rel, href in references:
    url = urljoin(base + rel.removesuffix("index.html"), href)
    if not url.startswith(base):
        assert url.startswith(config["repo_url"]), (rel, href)
        continue
    parts = urlsplit(url[len(base):])
    dest = unquote(parts.path)
    if not dest or dest.endswith("/"):
        dest += "index.html"
    assert (site / dest).is_file(), (rel, href, dest)
    if parts.fragment:
        assert unquote(parts.fragment) in anchors[dest], (rel, href)
    if dest.startswith("images/"):
        images.add(dest)
assert images == {t for t in targets if t.startswith("images/")}
print(f"{len(pages)} pages and exports, {len(images)} illustrations, {len(references)} references OK")
