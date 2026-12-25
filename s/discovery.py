# SPDX-FileCopyrightText: 2026 Marcus Baw
# SPDX-License-Identifier: CC-BY-SA-4.0
"""Finish a clean Zensical build using its canonical pages as the public boundary."""

import json
import re
import subprocess
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import datetime
from pathlib import Path
from urllib.parse import urljoin, urlsplit

import yaml
from bs4 import BeautifulSoup, Comment, SoupStrainer
from markdownify import MarkdownConverter

from related import add_navigation

SITE = Path("site")
CONFIG = yaml.safe_load(Path("mkdocs.yml").read_text())
BASE = CONFIG["site_url"]
AUTHOR = CONFIG["site_author"]
PERSON = {"@id": BASE + "#marcus-baw"}
WEBSITE = {"@id": BASE + "#website"}
LICENCE = "https://creativecommons.org/licenses/by-sa/4.0/"
NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
CONVERTER = MarkdownConverter(heading_style="ATX", bullets="-", escape_underscores=False)


def sources():
    """Map published routes to source files. Only selected fields may leave this module."""
    for path in Path("docs").rglob("*.md"):
        front = re.match(r"---\n(.*?)\n---\n", path.read_text(), re.DOTALL)
        meta = (yaml.safe_load(front[1]) or {}) if front else {}
        if meta.get("draft") or meta.get("private"):
            continue
        route = path.relative_to("docs").with_suffix("")
        if route.parts[:2] == ("blog", "posts"):
            date = meta["date"]
            route = Path(f"blog/{date:%Y/%m/%d}", meta.get("slug", path.stem))
        elif route.name == "index":
            route = route.parent
        yield (route.as_posix() + "/" if route.parts else ""), (path, meta)


def revisions():
    """A shallow checkout can make every source look newly written."""

    def git(*args):
        return subprocess.check_output(["git", *args], text=True).strip()

    if git("rev-parse", "--is-shallow-repository") == "true":
        return {}
    changed = set(git("diff", "--name-only", "HEAD", "--", "docs").splitlines())
    dates = {}
    date = None
    for line in git("log", "--format=%cs", "--name-only", "--", "docs").splitlines():
        if date and line.startswith("docs/") and line not in changed:
            dates.setdefault(Path(line), date)
        elif re.fullmatch(r"\d{4}-\d\d-\d\d", line):
            date = line
    return dates


def catalogue(route, body):
    """Include identifiable works within collection pages without assuming ownership."""
    if route == "projects/":
        software = {
            "digital-pews",
            "sct",
            "greenbook",
            "nhs-number",
            "dsc",
            "rcpch-audit-engine-and-epilepsy12-platform",
            "google-groups-to-discourse-importer",
        }
        for heading in body.select("h3[id]"):
            item = {
                "@type": "Thing",
                "name": heading.get_text(strip=True),
                "url": BASE + route + "#" + heading["id"],
            }
            if heading["id"] in software:
                repo = heading.find_next_sibling("p").select_one('a[href^="https://github.com/"]')
                item.update({"@type": "SoftwareSourceCode", "codeRepository": repo["href"]})
            yield item
    elif route == "publications/":
        for title in body.select("p > strong"):
            section = title.find_previous("h2")["id"]
            kind = {
                "journal-articles": "ScholarlyArticle",
                "book-chapters": "Chapter",
                "reports": "Report",
                "letters": "Message",
            }.get(section, "Article")
            item = {"@type": kind, "name": title.get_text(" ", strip=True)}
            if title.a:
                item["url"] = title.a["href"]
            yield item
    elif route in ("media/", "music/"):
        for link in body.select(".talk-list li > a:first-child"):
            yield {"@type": "CreativeWork", "name": link.get_text(strip=True), "url": link["href"]}
    elif route == "making/":
        for card in body.select(".yt-card"):
            yield {"@type": "HowTo", "name": card.select_one(".yt-title").get_text(), "url": card["href"]}
    elif route == "youtube/":
        for video in body.select(".yt-grid:not(.yt-grid--feature) a[data-yt]"):
            date = video.select_one(".yt-meta").get_text().split(" · ")[0]
            yield {
                "@type": "VideoObject",
                "name": video.select_one(".yt-title").get_text(),
                "url": video["href"],
                "thumbnailUrl": video.img["src"],
                "uploadDate": datetime.strptime(date, "%d %B %Y").date().isoformat(),
            }


def graph(record, meta):
    url = record["url"]
    route = url.removeprefix(BASE)
    person = {
        **PERSON,
        "@type": "Person",
        "name": AUTHOR,
        "url": BASE,
        "image": BASE + "assets/marcus-baw.jpg",
        "jobTitle": "Clinical informatician",
        "sameAs": [
            s["link"] for s in CONFIG["extra"]["social"] if s["icon"].startswith("fontawesome/brands/")
        ],
    }
    site = {**WEBSITE, "@type": "WebSite", "name": CONFIG["site_name"], "url": BASE, "author": PERSON}
    page = {
        "@type": "WebPage",
        "@id": url + "#page",
        "url": url,
        "name": record["title"],
        "description": record["description"],
        "author": PERSON,
        "isPartOf": WEBSITE,
        "license": LICENCE,
        "inLanguage": "en-GB",
    }
    if "modified" in record:
        page["dateModified"] = record["modified"]
    if record["tags"]:
        page["keywords"] = record["tags"]
    if route in ("", "cv/"):
        page.update({"@type": "ProfilePage", "mainEntity": PERSON})
    elif record["type"] == "post":
        authors = [PERSON] + [{"@type": "Person", "name": name} for name in record.get("coauthors", [])]
        page["mainEntity"] = {
            "@type": "BlogPosting",
            "headline": record["title"],
            "author": authors if len(authors) > 1 else PERSON,
            "datePublished": record["date"],
            "url": url,
            "mainEntityOfPage": url,
        }
    elif record["type"] == "presentation":
        if record.get("slides") or record.get("pdf"):
            page["mainEntity"] = {
                "@type": "PresentationDigitalDocument",
                "name": meta["title"],
                "url": record.get("slides") or record["pdf"],
            }
        if meta.get("event") and meta.get("date"):
            event = {
                "@type": "Event",
                "name": meta["event"],
                "startDate": record["date"],
                "performer": PERSON,
            }
            if meta.get("location"):
                event["location"] = {"@type": "Place", "name": meta["location"]}
            page["about"] = event
    elif record.get("items"):
        page.update(
            {
                "@type": "CollectionPage",
                "mainEntity": {"@type": "ItemList", "itemListElement": record["items"]},
            }
        )
    if route:
        crumbs = [(AUTHOR, BASE)]
        for prefix, name in (
            ("blog/", "Blog"),
            ("presentations/", "Presentations"),
            ("topics/", "Topics"),
            ("making/", "Making"),
            ("youtube/", "YouTube"),
        ):
            if route.startswith(prefix) and route != prefix:
                crumbs.append((name, BASE + prefix))
        if record["type"] == "presentation":
            year = route.split("/")[1]
            crumbs.append((year, BASE + "presentations/" + year + "/"))
        crumbs.append((record["title"], url))
        page["breadcrumb"] = {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": i, "name": name, "item": link}
                for i, (name, link) in enumerate(crumbs, 1)
            ],
        }
    return {"@context": "https://schema.org", "@graph": [person, site, page]}


def article(soup, url):
    body = soup.select_one(".md-content__inner")
    if body is None or not body.h1:
        raise ValueError(f"Missing article: {url}")
    if url == BASE:
        body.h1.replace_with(soup.select_one(".mb-intro__text"))
    for tag in body.select("script, style, template, nav, .headerlink, .md-content__button, [hidden]"):
        tag.decompose()
    for comment in body.find_all(string=lambda text: isinstance(text, Comment)):
        comment.extract()
    for frame in body.select("iframe[src]"):
        link = soup.new_tag("a", href=frame["src"])
        link.string = frame.get("title", "Embedded content")
        frame.replace_with(link)
    for tag in body.select("a[href], img[src]"):
        key = "href" if tag.name == "a" else "src"
        link = urljoin(url, tag[key])
        if urlsplit(link).scheme in ("https", "http", "mailto", "tel"):
            tag[key] = link
        else:
            del tag[key]
    return body


def markdown(body, record):
    body.h1.decompose()
    for card in body.select("a.yt-card"):
        card.string = card.get_text(" · ", strip=True)
        card.wrap(BeautifulSoup("<p></p>", "html.parser").p)
    lines = [
        "Authors: " + ", ".join([AUTHOR, *record["coauthors"]]) if record.get("coauthors") else f"Author: {AUTHOR}",
        "Canonical: " + record["url"],
        f"Text licence: [CC BY-SA 4.0]({LICENCE}). Linked works and third-party material retain their own licences.",
    ]
    if record.get("date") and record["type"] in ("presentation", "post"):
        lines.append(("Delivered: " if record["type"] == "presentation" else "Published: ") + record["date"])
    if record["tags"]:
        lines.append("Tags: " + ", ".join(record["tags"]))
    text = CONVERTER.convert_soup(body).strip()
    if not text:
        raise ValueError(f"Empty Markdown: {record['url']}")
    return "# " + record["title"] + "\n\n" + "  \n".join(lines) + "\n\n" + text + "\n"


def build_page(route, source, dates, repeated, links=None):
    path = SITE / route / "index.html"
    html = path.read_text()
    url = BASE + route
    before, remainder = html.split("<head>", 1)
    header, after = remainder.split("</head>", 1)
    soup = BeautifulSoup(
        after, "html.parser", parse_only=SoupStrainer(class_=re.compile(r"md-content__inner|mb-intro__text"))
    )
    head = BeautifulSoup(header, "html.parser")
    robots = head.select_one('meta[name="robots"]')
    if (
        head.select_one('link[rel="canonical"]')["href"] != url
        or head.select_one('meta[http-equiv="refresh"]')
        or (robots and re.search(r"\b(noindex|none)\b", robots["content"], re.IGNORECASE))
    ):
        raise ValueError(f"Invalid sitemap entry: {url}")
    body = article(soup, url)
    if links is not None:
        links[route] = {a["href"].split("#")[0] for a in body.select("a[href]")}
    src, meta = source
    title = body.h1.get_text(" ", strip=True)
    description = head.select_one('meta[name="description"]')["content"]
    kind = "page"
    if route == "cv/":
        title = "Curriculum vitae"
    elif route.startswith("blog/") and meta.get("date"):
        kind = "post"
    elif route.startswith("blog/"):
        number = route.split("/")[-2] if route != "blog/" else "1"
        title = f"Blog - page {number}" if number != "1" else "Blog"
        if number != "1":
            description = f"Blog archive, page {number}. {description}"
    elif route.startswith("presentations/") and meta.get("when"):
        kind = "presentation"
        if meta["title"] in repeated:
            year = route.split("/")[1]
            context = meta.get("event") or year
            title += " - " + context + (f" ({year})" if year not in context else "")
    elif re.fullmatch(r"presentations/\d{4}/", route):
        title = meta["title"]
    record = {
        "url": url,
        "markdown": url + "index.md",
        "type": kind,
        "title": title,
        "description": description,
        "author": AUTHOR,
        "tags": meta.get("tags", []),
        "license": LICENCE,
    }
    if src in dates and route not in ("blog/", "tags/"):
        record["modified"] = dates[src]
    if kind in ("presentation", "post") and meta.get("date"):
        record["date"] = str(meta["date"])
    if kind == "post" and "coauthors" in meta:
        names = meta["coauthors"]
        if not isinstance(names, list) or not all(isinstance(n, str) and n.strip() for n in names):
            raise ValueError(f"Expected a list of coauthor names: {url}")
        record["coauthors"] = names
    if kind == "presentation":
        if body.select_one("h2#slide-text"):
            record["slide_text"] = url + "#slide-text"
        for key in ("event", "when", "location", "with"):
            if meta.get(key):
                record[key] = meta[key]
        public = {a["href"] for a in body.select("a[href]")}
        for key in ("slides", "recording"):
            if meta.get(key) and urljoin(url, meta[key]) in public:
                record[key] = urljoin(url, meta[key])
        if meta.get("pdf"):
            pdf = urljoin(url, "../" + meta["pdf"])
            if pdf not in public:
                raise ValueError(f"Missing public PDF link: {url}")
            record["pdf"] = pdf
    items = list(catalogue(route, body))
    if items:
        record["items"] = items
    browser_title = (
        title + " - " + AUTHOR if route else AUTHOR + " - " + CONFIG["site_description"].rstrip(".")
    )
    head.title.string = browser_title
    for tag in head.select('meta[property="og:title"], meta[name="twitter:title"]'):
        tag["content"] = browser_title
    for tag in head.select(
        'meta[name="description"], meta[property="og:description"], meta[name="twitter:description"]'
    ):
        tag["content"] = description
    data = json.dumps(graph(record, meta), ensure_ascii=False).replace("<", r"\u003c")
    extra = f'''<link rel="describedby" href="{BASE}llms.txt">
    <link rel="alternate" type="text/markdown" href="{record["markdown"]}">
    <link rel="index" type="application/json" href="{BASE}content.json">
    <script type="application/ld+json">{data}</script>'''
    path.write_text(before + "<head>" + str(head) + extra + "</head>" + after)
    path.with_suffix(".md").write_text(markdown(body, record))
    return record


def main():
    files = dict(sources())
    counts = Counter(meta["title"] for _, meta in files.values() if meta.get("when"))
    repeated = {title for title, count in counts.items() if count > 1}
    dates = revisions()
    tree = ET.parse(SITE / "sitemap.xml")
    pages = {}
    links = {}
    titles = set()
    for node in tree.findall(f"{{{NS}}}url"):
        url = node.findtext(f"{{{NS}}}loc")
        route = url.removeprefix(BASE)
        if not url.startswith(BASE) or ".." in route or route.startswith("/") or route in pages:
            raise ValueError(f"Invalid or duplicate URL: {url}")
        source = (None, {}) if re.fullmatch(r"blog/page/\d+/", route) else files[route]
        record = build_page(route, source, dates, repeated, links)
        if record["title"] in titles:
            raise ValueError(f"Duplicate page title: {record['title']}")
        titles.add(record["title"])
        pages[route] = record
        if "modified" in record:
            ET.SubElement(node, f"{{{NS}}}lastmod").text = record["modified"]
    missing = files.keys() - pages.keys()
    if missing:
        raise ValueError(f"Public pages missing from sitemap: {sorted(missing)}")
    add_navigation(SITE, pages, links)
    ET.register_namespace("", NS)
    ET.indent(tree)
    tree.write(SITE / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")
    (SITE / "content.json").write_text(json.dumps(list(pages.values()), ensure_ascii=False, indent=2) + "\n")
    guide = [f"# {AUTHOR}", "", "> " + pages[""]["description"], "", "## Start here", ""]
    for route in (
        "",
        "cv/",
        "projects/",
        "publications/",
        "presentations/",
        "topics/",
        "blog/",
        "media/",
        "youtube/",
        "making/",
        "music/",
        "tags/",
    ):
        page = pages[route]
        guide.append(f"- [{page['title']}]({page['markdown']}): {page['description']}")
    guide += [
        "",
        "## Indexes",
        "",
        f"- [All public pages]({BASE}content.json): Cite the canonical HTML URL.",
        f"- [Recent posts]({BASE}feed_json_created.json)",
        f"- [Sitemap]({BASE}sitemap.xml)",
    ]
    (SITE / "llms.txt").write_text("\n".join(guide) + "\n")
    print(f"Discovery: {len(pages)} canonical pages")


if __name__ == "__main__":
    main()
