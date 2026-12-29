# SPDX-FileCopyrightText: 2026 Marcus Baw
# SPDX-License-Identifier: CC-BY-SA-4.0
"""Public Markdown sources shared by discovery and the timeline."""

import re
from pathlib import Path

import yaml


def sources(docs=Path("docs")):
    """Map published routes to source files. Export only selected public fields."""
    for path in docs.rglob("*.md"):
        front = re.match(r"---\n(.*?)\n---\n", path.read_text(), re.DOTALL)
        meta = (yaml.safe_load(front[1]) or {}) if front else {}
        if meta.get("draft") or meta.get("private"):
            continue
        route = path.relative_to(docs).with_suffix("")
        if route.parts[:2] == ("blog", "posts"):
            date = meta["date"]
            route = Path(f"blog/{date:%Y/%m/%d}", meta.get("slug", path.stem))
        elif route.name == "index":
            route = route.parent
        yield (route.as_posix() + "/" if route.parts else ""), (path, meta)
