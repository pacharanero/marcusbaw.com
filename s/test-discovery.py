# SPDX-FileCopyrightText: 2026 Marcus Baw
# SPDX-License-Identifier: CC-BY-SA-4.0
"""Run after s/build. No credentials, external requests or real performance data."""

import json
import re
import tempfile
import unittest
from datetime import date
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path
from unittest.mock import patch
from urllib.parse import urljoin
from xml.etree import ElementTree

import discovery
import timeline
from bs4 import BeautifulSoup, SoupStrainer
from discovery import BASE, SITE

loader = SourceFileLoader("performance", "s/search-performance")
performance = module_from_spec(spec_from_loader(loader.name, loader))
loader.exec_module(performance)


class Discovery(unittest.TestCase):
    def test_archive_indexes(self):
        pages = json.loads((SITE / "content.json").read_text())
        for section in ("projects", "topics"):
            index = BASE + section + "/"
            children = {p["url"] for p in pages if p["url"].startswith(index) and p["url"] != index}
            html = (SITE / section / "index.html").read_text()
            body = BeautifulSoup(html, "html.parser", parse_only=SoupStrainer("article"))
            links = {urljoin(index, a["href"]) for a in body.select("a[href]")}
            self.assertFalse(children - links, children - links)
            if section == "projects":
                catalogue = next(p["items"] for p in pages if p["url"] == index)
                self.assertTrue(children <= {item["url"] for item in catalogue})
                for url in children:
                    self.assertIsNotNone(body.find(id=url.rstrip("/").split("/")[-1]), url)

    def test_timeline(self):
        self.assertEqual(timeline.OUTPUT.read_text(), timeline.render(), "Run python s/timeline.py")
        html = (SITE / "timeline/index.html").read_text()
        page = BeautifulSoup(html, "html.parser", parse_only=SoupStrainer("article"))
        dates = [t["datetime"] for t in page.select(".timeline time")]
        self.assertEqual(dates, sorted(dates))
        self.assertIn("2015-09", dates)
        self.assertIn("2003", dates)
        links = [urljoin(BASE + "timeline/", a["href"]) for a in page.select(".timeline a")]
        records = json.loads((SITE / "content.json").read_text())
        for row in records:
            if row["type"] in ("post", "presentation"):
                self.assertEqual(links.count(row["url"]), 1, row["url"])

    def test_blog_images_and_footer(self):
        for row in json.loads((SITE / "content.json").read_text()):
            if row["type"] != "post":
                continue
            route = row["url"].removeprefix(BASE)
            with self.subTest(route=route):
                html = (SITE / route / "index.html").read_text()
                page = BeautifulSoup(html[html.index("<article "):], "html.parser")
                images = page.select("article img")
                for image in images:
                    for dimension in ("width", "height"):
                        self.assertGreater(int(image[dimension]), 0, image["src"])
                if "launchers-on-linux" in route:
                    self.assertGreater(len(images), 1)
                    self.assertEqual(images[0].get("loading", "eager"), "eager")
                    for image in images[1:]:
                        self.assertEqual(image.get("loading"), "lazy")

                links = page.select(".md-footer__link")
                self.assertTrue(links)
                for link in links:
                    title = link.select_one(".md-footer__title")
                    self.assertEqual(link["aria-labelledby"], title["id"])
                    self.assertEqual(len(page.find_all(id=title["id"])), 1)
                    self.assertNotIn("&amp;", title.get_text())

    def test_related_navigation(self):
        pages = json.loads((SITE / "content.json").read_text())
        public = {row["url"].removeprefix(BASE): row for row in pages}
        for route, page in public.items():
            with self.subTest(route=route):
                html = (SITE / route / "index.html").read_text()
                related = SoupStrainer("nav", attrs={"aria-label": "Related"})
                navs = BeautifulSoup(html, "html.parser", parse_only=related)
                if page["type"] not in ("post", "presentation"):
                    self.assertIsNone(navs.nav)
                    continue
                links = [a["href"].lstrip("/") for a in navs.select("a")]
                self.assertTrue(links)
                self.assertNotIn(route, links)
                self.assertEqual(len(links), len({public[link]["type"] for link in links}))
                for link in links:
                    if public[link]["type"] == "page":
                        self.assertTrue(link.startswith("topics/"))

    def test_searchable_slides(self):
        records = json.loads((SITE / "content.json").read_text())
        index = json.loads((SITE / "search.json").read_text())
        sections = {
            BASE + item["location"]: item["text"]
            for item in index["items"] if item["location"].endswith("#slide-text")
        }
        self.assertTrue(sections)
        for talk in records:
            if talk["type"] != "presentation":
                continue
            with self.subTest(url=talk["url"]):
                anchor = talk["url"] + "#slide-text"
                if not (talk.get("slides") or talk.get("pdf")):
                    self.assertNotIn("slide_text", talk)
                    self.assertNotIn(anchor, sections)
                    continue
                self.assertEqual(talk.get("slide_text"), anchor)
                self.assertIn(anchor, sections)
                entries = BeautifulSoup(sections[anchor], "html.parser").find_all("li")
                self.assertTrue(entries)
                md = (SITE / talk["markdown"].removeprefix(BASE)).read_text()
                _, heading, extracts = md.partition("## Slide text\n")
                self.assertTrue(heading)
                links = re.findall(r"^- \[.+?\]\((https?://.+?)\): ", extracts, re.M)
                self.assertEqual(len(links), len(entries))
                for entry in entries:
                    _, separator, passage = entry.get_text().partition(": ")
                    self.assertTrue(separator and passage)
                    self.assertIn(passage, extracts)
                if "pdf" in talk:
                    self.assertIn(talk["pdf"] + "#page=", extracts)

    def test_public_pages(self):
        records = json.loads((SITE / "content.json").read_text())
        urls = {r["url"] for r in records}
        sitemap = ElementTree.parse(SITE / "sitemap.xml")
        self.assertEqual(urls, {n.text for n in sitemap.findall(".//{*}loc")})
        self.assertEqual(len(records), len(urls))
        self.assertEqual(
            {r["markdown"] for r in records},
            {BASE + str(p.relative_to(SITE)) for p in SITE.rglob("index.md")},
        )
        self.assertIn(f"Sitemap: {BASE}sitemap.xml", (SITE / "robots.txt").read_text())
        for path in re.findall(r"\]\((.*?)\)", (SITE / "llms.txt").read_text()):
            self.assertTrue(path.startswith(BASE) and (SITE / path.removeprefix(BASE)).is_file(), path)

        titles = set()
        for row in records:
            url = row["url"]
            with self.subTest(url=url):
                folder = SITE / url.removeprefix(BASE)
                html = (folder / "index.html").read_text()
                head = BeautifulSoup(html.split("</head>")[0], "html.parser")
                self.assertNotIn(head.title.text, titles)
                titles.add(head.title.text)
                self.assertEqual(head.select_one('link[rel="canonical"]')["href"], url)
                self.assertEqual(head.select_one('link[type="text/markdown"]')["href"], row["markdown"])
                graph = json.loads(head.select_one('script[type="application/ld+json"]').string)["@graph"]
                person, website, page = graph
                self.assertEqual(page["url"], url)
                self.assertEqual(page["author"]["@id"], person["@id"])
                self.assertEqual(page["isPartOf"]["@id"], website["@id"])
                if row["type"] == "post":
                    self.assertEqual(page["mainEntity"]["datePublished"], row["date"])
                    if row.get("coauthors"):
                        self.assertEqual([a["name"] for a in page["mainEntity"]["author"][1:]], row["coauthors"])
                if "pdf" in row:
                    self.assertTrue((SITE / row["pdf"].removeprefix(BASE)).is_file())
                md = (folder / "index.md").read_text()
                for name in row.get("coauthors", []):
                    self.assertIn(name, md.split("Canonical:")[0])
                self.assertIn("Canonical: " + url, md)
                self.assertNotRegex(md, r"<!--|<script\b|\.private/|\]\((?:\.{0,2}/|javascript:)")
        self.assertIn("I build open-source software", (SITE / "index.md").read_text())
        self.assertNotIn(BASE + "pews/", urls)

    def test_public_content_boundary(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(discovery, "SITE", Path(tmp)):
            path = Path(tmp) / "sample/index.html"
            path.parent.mkdir()
            path.write_text(f'''<head><title>Title</title><meta name="description" content="Sample">
                <link rel="canonical" href="{BASE}sample/"></head>
                <article class="md-content__inner"><h1>&lt;/script&gt; &amp; test</h1>
                <!-- hidden note --><p hidden>hidden draft</p><a href="../cv/">CV</a></article>''')
            discovery.build_page("sample/", (None, {"internal": "hidden field"}), {}, set())
            md = path.with_suffix(".md").read_text()
            self.assertNotIn("hidden", md)
            self.assertIn(BASE + "cv/", md)
            script = BeautifulSoup(path.read_text(), "html.parser").script.string
            self.assertEqual(json.loads(script)["@graph"][-1]["name"], "</script> & test")


class Monitoring(unittest.TestCase):
    def test_google_scope_and_missing_data(self):
        prop = "sc-domain:marcusbaw.com"
        replies = [
            {"siteEntry": [{"siteUrl": prop, "permissionLevel": "siteOwner"}]},
            {},
            {"rows": [{"keys": ["2026-11-30"], "clicks": 3, "impressions": 90}]},
        ]
        with patch.object(performance, "request", side_effect=replies) as request:
            report = performance.google("test", date(2026, 12, 1), False)
        self.assertIn("sc-domain%3Amarcusbaw.com", request.call_args.args[0])
        self.assertIsNone(report["periods"][0]["clicks"])
        self.assertEqual(report["periods"][1]["clicks"], 3)
        self.assertIsNone(report["sitemap"])

    def test_bing_submission_and_report(self):
        replies = [
            {},
            {"d": [{"Url": BASE + "sitemap.xml", "Status": "Success"}]},
            {"d": [{"Date": "/Date(1316156400000-0700)/", "Clicks": 15, "Impressions": 100}]},
        ]
        with patch.object(performance, "request", side_effect=replies) as request:
            report = performance.bing("test", date(2011, 9, 30), True)
        self.assertEqual(request.call_args_list[0].args[2]["feedUrl"], BASE + "sitemap.xml")
        self.assertEqual(report["periods"][1]["impressions"], 100)
        self.assertEqual(report["sitemap"]["Status"], "Success")


if __name__ == "__main__":
    unittest.main()
