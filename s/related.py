# SPDX-FileCopyrightText: 2026 Marcus Baw
# SPDX-License-Identifier: CC-BY-SA-4.0
"""Build related navigation from the public archive, after all pages are known."""

import re
from collections import Counter, defaultdict
from html import escape
from urllib.parse import urlsplit

LABELS = {"post": "Article", "presentation": "Talk", "page": "Topic"}


def recommendations(pages, links):
    """Prefer editorial connections, then shared subjects and distinctive title words."""
    works = {r: p for r, p in pages.items() if p["type"] in ("post", "presentation")}
    topics = defaultdict(set)
    for route in pages:
        if route.startswith("topics/") and route != "topics/":
            for url in links[route]:
                topics[url].add(route)

    tags = {r: set(p["tags"]) for r, p in works.items()}
    words = {
        r: set(re.findall(r"[a-z]{4,}", (p["title"] + " " + p["description"]).lower()))
        for r, p in works.items()
    }
    frequency = Counter(word for terms in words.values() for word in terms)
    for route, page in works.items():
        guides = topics[page["url"]]
        choices = {}
        for other, candidate in works.items():
            if other == route or candidate["url"] in links[route]:
                continue
            together = guides & topics[candidate["url"]]
            shared = tags[route] & tags[other]
            if not (together or shared):
                continue
            # Rare terms such as NHSbuntu count more than 'health' or 'software'.
            overlap = sum(1 / frequency[w] for w in sorted(words[route] & words[other]))
            year = other.split("/")[1]
            score = (len(together), len(shared) + overlap, -len(tags[other] - shared), year, other)
            kind = candidate["type"]
            if kind not in choices or score > choices[kind][0]:
                choices[kind] = score, other
        related = [pages[r] for _, r in sorted(choices.values(), reverse=True)]
        available = [g for g in sorted(guides) if pages[g]["url"] not in links[route]]
        if available:
            related.append(pages[available[0]])
        if related:
            yield route, related


def add_navigation(site, pages, links):
    for route, related in recommendations(pages, links):
        items = []
        for page in related:
            href = escape(urlsplit(page["url"]).path)
            title = escape(page["title"])
            items.append(f'<li>{LABELS[page["type"]]}: <a href="{href}">{title}</a></li>')
        nav = '<nav aria-label="Related"><h2>Related</h2><ul>' + "\n".join(items) + "</ul></nav>"
        path = site / route / "index.html"
        html = path.read_text()
        if html.count("</article>") != 1:
            raise ValueError(f"Expected one article on {route}")
        path.write_text(html.replace("</article>", nav + "\n</article>"))
