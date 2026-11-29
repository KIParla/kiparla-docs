#!/usr/bin/env python3
"""Build the KIParla documentation site: content/ + data/ -> _site/.

    python build.py            # build; exit status 1 on broken links
    python build.py --serve    # build, then serve on http://localhost:8000

The model is the one of the Universal Dependencies site: a `core` shared by
everybody, and per-module pages that extend it. A module page says what it
extends in its front matter:

    extends: transcription/non-verbal     # a page under content/core/
    kind: extension                       # extension | override | new

and the build links the two pages in both directions. All links in content/ are
relative links to .md files, so they also work when browsing on GitHub.
"""
import argparse
import functools
import http.server
import json
import os
import posixpath
import re
import shutil
import subprocess
import sys
from collections import Counter
from html import escape
from itertools import groupby
from pathlib import Path
from urllib.parse import unquote

import yaml
from jinja2 import Environment, FileSystemLoader
from markdown_it import MarkdownIt
from markupsafe import Markup

sys.path.insert(0, str(Path(__file__).resolve().parent / "scripts"))
import components  # noqa: E402  (needs scripts/ on the path for balance.py)

SITE = Path(__file__).resolve().parent
CONTENT, OUT = SITE / "content", SITE / "_site"
KINDS = {"extension": "extends", "override": "overrides", "new": "adds"}

config = yaml.safe_load((SITE / "site.yml").read_text())
schema = yaml.safe_load((SITE / "data/metadata.yml").read_text())
registry = yaml.safe_load((SITE / "data/modules.yml").read_text())["modules"]
for m in registry:
    m.update(json.loads((SITE / f"data/snapshot/{m['name']}.json").read_text()))
modules = {m["name"]: m for m in registry}
publications_config = yaml.safe_load((SITE / "data/publications.yml").read_text())
publications = json.loads((SITE / "data/publications.json").read_text())
known_issues = json.loads((SITE / "data/known-issues.json").read_text()) if (SITE / "data/known-issues.json").is_file() else {}

markdown = MarkdownIt("commonmark", {"html": True}).enable("table")
errors = []


class Page:
    def __init__(self, path, meta, body):
        self.path, self.meta, self.body = path, meta, body   # path: relative to content/
        self.title = meta.get("title", path)
        self.url = path[:-3] + ".html"
        self.section = posixpath.dirname(path)
        self.module = path.split("/")[1] if path.startswith("modules/") and path.count("/") > 1 else None
        self.order = meta.get("order", 50)


def load_pages():
    pages = {}
    for file in sorted(CONTENT.rglob("*.md")):
        text = file.read_text(encoding="utf-8")
        meta = {}
        if m := re.match(r"---\n(.*?)\n---\n", text, re.S):
            meta, text = yaml.safe_load(m[1]) or {}, text[m.end():]
        path = file.relative_to(CONTENT).as_posix()
        pages[path] = Page(path, meta, text)
    for name, module in modules.items():
        if f"modules/{name}/index.md" not in pages:
            errors.append(f"modules/{name}/index.md is missing")
        issues_path = f"modules/{name}/known-issues.md"
        pages[issues_path] = Page(issues_path, {"title": "Known issues", "order": 85},
                                  "{{ module_known_issues }}")
        path = f"modules/{name}/changelog.md"
        pages[path] = Page(path, {"title": "Changelog", "order": 90},
                           module["changelog"] or "No changelog in this release.")
    return pages


def link(src, dst):
    return posixpath.relpath(dst, posixpath.dirname(src) or ".")


def table(header, rows):
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(str(c).replace("|", "\\|") for c in r) + " |" for r in rows]
    return "\n".join(lines)


def values_cell(field):
    text = field["description"]
    if field.get("values"):
        text += " Values: " + ", ".join(f"`{v}`" for v in field["values"]) + "."
    return text


# ---- shortcodes: {{ name arg ... }} in the Markdown ------------------------

def sc_field_table(page, pages, which, scope):
    """{{ field_table participants core }}"""
    fields = [f for f in schema[which] if f["scope"] == scope]
    if scope != "module":
        return table(["Field", "Values"], [(f"`{f['name']}`", values_cell(f)) for f in fields])
    rows = []
    for f in fields:
        used = [f"[{n}]({link(page.path, f'modules/{n}/index.md')})"
                for n, m in modules.items() if f["name"] in m["columns"][which]]
        rows.append((f"`{f['name']}`", ", ".join(used) or "—", values_cell(f)))
    return table(["Field", "Modules (from the released data)", "Values"], rows)


def to_page(page):
    return lambda path: link(page.url, path)


def sc_module_list(page, pages):
    return components.module_list(modules, to_page(page))


def sc_module_summary(page, pages):
    return components.module_summary(modules[page.module], to_page(page))


def sc_module_balance(page, pages):
    return components.balance_of_module(modules[page.module])


def sc_corpus_balance(page, pages):
    return components.balance_of_corpus(modules)


def sc_example(page, pages, module, conversation, units):
    path = SITE / f"data/examples/{module}_{conversation}_{units}.json"
    if not path.exists():
        errors.append(f"{page.path}: example {module} {conversation} {units} not extracted "
                      "(run scripts/sync_examples.py)")
        return ""
    data = json.loads(path.read_text(encoding="utf-8"))
    if module in modules and data["tag"] != modules[module]["tag"]:
        errors.append(f"{page.path}: example {module} {conversation} {units} comes from {data['tag']}, "
                      f"not {modules[module]['tag']} (run scripts/sync_examples.py)")
    page.examples += 1
    return components.example(data, page.examples, to_page(page), page.meta.get("open_examples", False))


TOKEN_TYPES = ["linguistic", "shortpause", "nonverbalbehavior", "unknown", "error", "warning",
               "syntactic"]


def sc_token_types(page, pages):
    """Rows per token type in each release; a type missing from TOKEN_TYPES stops the build."""
    found = {t for m in modules.values() for t in m["token_types"]}
    for extra in sorted(found - set(TOKEN_TYPES)):
        errors.append(f"{page.path}: token type {extra} is in the releases but not documented")
    rows = [[f"`{t}`", *(f"{m['token_types'].get(t, 0):,}" if m["token_types"].get(t) else "—"
                         for m in modules.values())] for t in TOKEN_TYPES if t in found or t == "syntactic"]
    rows.insert(1, ["— of which `Anonymized=Yes`",
                    *(f"{m['pseudonymised']:,}" if m["pseudonymised"] else "—" for m in modules.values())])
    return table(["Type", *modules], rows)


def sc_marker_matrix(page, pages):
    labels = ["#word", "#*word", "$word", "#", "#_"]
    return table(["Marker", *modules],
                 [[f"`{x}`", *("✓" if m["markers"].get(x) else "" for m in modules.values())]
                  for x in labels])


def sc_deviation_matrix(page, pages):
    deviations = [p for p in pages.values() if p.module and "kind" in p.meta]
    topics = sorted((p for p in pages.values() if p.section.startswith("core/") and p.meta.get("topic")),
                    key=lambda p: (p.section, p.order))
    rows = []

    def cell(items):
        return "<br>".join(f"[{KINDS[d.meta['kind']]}]({link(page.path, d.path)})" for d in items)

    for t in topics:
        mine = [d for d in deviations if f"core/{d.meta.get('extends')}.md" == t.path]
        rows.append([f"[{t.title}]({link(page.path, t.path)})",
                     *(cell([d for d in mine if d.module == n]) for n in modules)])
    added = [d for d in deviations if not d.meta.get("extends")]
    for title in dict.fromkeys(d.title for d in added):
        rows.append([title, *(cell([d for d in added if d.title == title and d.module == n])
                              for n in modules)])
    return table(["Core page", *modules], rows)


def sc_module_metadata(page, pages):
    m = modules[page.module]
    rows = []
    for which in ("conversations", "participants"):
        for f in schema[which]:
            if f["scope"] == "module" and f["name"] in m["columns"][which]:
                ref = link(page.path, f"core/metadata/{which}.md")
                rows.append((f"[{which}]({ref})", f"`{f['name']}`", f["description"].replace(
                    "(regions.md)", f"({link(page.path, 'core/metadata/regions.md')})")))
    if not rows:
        return "This module uses no field beyond the core."
    return table(["File", "Field", "Meaning"], rows)


def sc_module_checks(page, pages):
    m = modules[page.module]
    if not m["issues"]:
        return f"Release {m['tag']} matches the core metadata schema."
    return f"Differences between release {m['tag']} and the core schema:\n\n" + "\n".join(
        f"- {i}" for i in m["issues"])


def sc_all_checks(page, pages):
    rows = [(f"[{n}]({link(page.path, f'modules/{n}/index.md')})", m["tag"],
             "<br>".join(m["issues"]) or "✓") for n, m in modules.items()]
    return table(["Module", "Release", "Differences from the core schema"], rows)


def _fmt_rule_counts(counts):
    if not counts:
        return "—"
    return ", ".join(f"`{k}` ({v})" for k, v in sorted(counts.items()))


def sc_module_known_issues(page, pages):
    entry = (known_issues.get("modules") or {}).get(page.module)
    if not entry:
        return "No processing summary available for this module."
    convs = entry.get("conversations") or []
    with_err = sum(1 for c in convs if c.get("errors") or c.get("token_errors"))
    with_audio = sum(1 for c in convs if c.get("audio"))
    with_warn = sum(1 for c in convs if c.get("warnings"))
    figures = "".join(
        f"<div><b>{n}</b>{label}</div>"
        for n, label in (
            (len(convs), "conversations"),
            (with_err, "with errors"),
            (with_audio, "with audio warnings"),
            (with_warn, "with auto-fixed warnings"),
        )
    )
    rows = []
    for c in convs:
        tok_err = str(c["token_errors"]) if c.get("token_errors") else "—"
        audio = c.get("audio")
        audio_cell = f"`{audio['status']}` ({audio['diff_s']:+d} s)" if audio else "—"
        rows.append((
            f"`{c['code']}`",
            _fmt_rule_counts(c.get("errors")),
            tok_err,
            audio_cell,
            _fmt_rule_counts(c.get("warnings")),
        ))
    tag = entry.get("tag") or modules[page.module].get("tag") or ""
    updated = known_issues.get("updated") or ""
    meta = f"Source: processing logs (snapshot {updated}, module release {tag})." if updated else ""
    intro = (
        "Summary of issues reported by the processing pipeline per conversation. "
        "**Errors** (`UNBALANCED_*`, `MISMATCHING_OVERLAPS`, `OVERLAPS:MISSING_*`, and unparsed `Token errors`) "
        "mark malformed notation or alignment gaps that were not auto-fixed; "
        "**Warnings** record automatic normalizations applied during processing."
    )
    return "\n\n".join(part for part in (
        intro,
        f'<div class="figures">{figures}</div>',
        meta,
        table(["Conversation", "Errors", "Token errors", "Audio", "Warnings"], rows),
    ) if part)


# ---- publications (records come from an external source: escape everything) ----

def load_bibtex():
    """data/kiparla.bib as {key: entry}, without the comments between entries."""
    text = (SITE / "data/kiparla.bib").read_text(encoding="utf-8")
    return {m[2]: m[1] for m in re.finditer(r"^(@\w+\{([^,\s]+),.*?\n\})", text, re.M | re.S)}


bib_entries = load_bibtex()
encodings = yaml.safe_load((SITE / "data/encoding.yml").read_text(encoding="utf-8"))


def bib_entry(page, key):
    if key not in bib_entries:
        errors.append(f"{page.path}: no BibTeX entry {key} in data/kiparla.bib")
    return bib_entries.get(key, "")


def sc_bibtex(page, pages, key):
    return components.bibtex(bib_entry(page, key))


def topic_tokens(pages, topic):
    """{"Module CONVERSATION token_id": row} for the examples of a transcription page."""
    page = pages.get(f"core/transcription/{topic}.md")
    found = {}
    pattern = r"\{\{\s*example\s+([\w-]+)\s+(\w+)\s+([\d-]+)\s*\}\}"
    for module, conversation, units in re.findall(pattern, page.body if page else ""):
        path = SITE / f"data/examples/{module}_{conversation}_{units}.json"
        if path.exists():
            header, *rows = json.loads(path.read_text(encoding="utf-8"))["tsv"]
            for row in rows:
                token = dict(zip(header, row))
                found[f"{module} {conversation} {token['token_id']}"] = token
    return found


def sc_tsv_encoding(page, pages, topic):
    """The cards of a topic, as declared in data/encoding.yml."""
    if topic not in encodings:
        errors.append(f"{page.path}: no topic {topic} in data/encoding.yml")
        return ""
    tokens, cards = topic_tokens(pages, topic), []
    for card in encodings[topic]["cards"]:
        token = tokens.get(card["token"])
        decoded = components.decode(token, card["highlight"], card["show"]) if token else None
        if decoded is None:
            problem = "is not in the examples of the topic page" if token is None else "does not match the data"
            errors.append(f"data/encoding.yml, {topic}: token {card['token']} {problem}")
            continue
        module, conversation, _ = card["token"].split()
        cards.append((decoded, f"{escape(module)}, <code>{escape(conversation)}</code>"))
    return components.encoding(cards)


def sc_tsv_link(page, pages, topic):
    """The one line that a phenomenon page keeps about the vertical files."""
    if topic not in encodings:
        errors.append(f"{page.path}: no topic {topic} in data/encoding.yml")
        return ""
    summary = re.sub(r"`([^`]+)`", r"<code>\1</code>", escape(encodings[topic]["summary"], quote=False))
    url = link(page.path, "core/format/tsv-encoding.md") + f"#{topic}"
    return (f'<p class="tsv-link"><b>In the TSV:</b> {summary}. '
            f'<a href="{url}">How it is encoded</a></p>')


def sc_module_citation(page, pages):
    items = modules[page.module]["cite"]
    return components.citations(items, {i["bibtex"]: bib_entry(page, i["bibtex"]) for i in items})


def sc_bibtex_download(page, pages):
    return f'<p><a href="{link(page.url, "assets/kiparla.bib")}" download>Download all entries (kiparla.bib)</a></p>'


def entry(title, authors, venue, year, url="", tag="", attrs="", extra=""):
    name = escape(title)
    if url.startswith(("https://", "http://")):
        name = f'<a href="{escape(url)}" rel="noopener">{name}</a>'
    details = " · ".join(escape(str(x)) for x in (authors, venue, year) if x)
    return f'<li{attrs}>{name} {tag}<span class="meta">{details}</span>{extra}</li>'


def reference_list(page, records):
    items = [entry(r["title"], r.get("authors"), r.get("venue"), r.get("year"), r.get("url", ""),
                   extra=components.bibtex(bib_entry(page, r["bibtex"])))
             for r in records]
    return '<div class="pubs"><ul>\n' + "\n".join(items) + "\n</ul></div>"


def sc_main_publication(page, pages):
    main = [r for r in publications_config["reference"] if r.get("featured")]
    if len(main) != 1:
        errors.append("data/publications.yml: exactly one reference publication must be `featured`")
    return '<div class="featured">\n' + reference_list(page, main) + "\n</div>"


def sc_reference_publications(page, pages):
    """The other reference publications, by topic."""
    others = [r for r in publications_config["reference"] if not r.get("featured")]
    topics = publications_config["topics"]
    known = {t["id"] for t in topics}
    for r in others:
        if r.get("topic") not in known:
            errors.append(f"data/publications.yml: no valid topic for {r['title']}")
    parts = []
    for topic in topics:
        if mine := [r for r in others if r.get("topic") == topic["id"]]:
            parts.append(f'<details class="topic" id="topic-{topic["id"]}"><summary>{escape(topic["title"])}'
                         f'<span class="count">{len(mine)}</span></summary>')
            parts.append(reference_list(page, mine))
            parts.append("</details>")
    return "\n".join(parts)


def all_works():
    extra = [{**r, "authors": [r.get("authors", "")], "relations": ["added"], "type": "other"}
             for r in publications_config.get("extra") or []]
    return sorted(publications["works"] + extra, key=lambda r: -(r.get("year") or 0))


def sc_publication_figures(page, pages):
    works = all_works()
    cites = sum("cites" in r["relations"] for r in works)
    years = Counter(r["year"] for r in works if r.get("year"))
    span = range(min(years), max(years) + 1)
    top = max(years.values())
    figures = "".join(f"<div><b>{n}</b>{label}</div>" for n, label in (
        (len(works), "publications"), (cites, "cite a reference publication"),
        (sum(r["relations"] == ["mention"] for r in works), "only mention KIParla in the text")))
    bars = "".join(f'<div title="{y}: {years[y]}">{years[y]}<i style="height:{75 * years[y] / top:.1f}%"></i>'
                   f"{y}</div>" for y in span)
    return (f'<div class="figures">{figures}</div>\n'
            f'<div class="years" role="img" aria-label="Publications per year">{bars}</div>\n'
            f'<p class="crumb">Last update: {escape(publications["updated"])}. Source: '
            '<a href="https://openalex.org/">OpenAlex</a>.</p>')


def sc_publication_list(page, pages):
    works = all_works()
    out = ['<div class="filters" hidden>',
           '<input type="search" id="pub-text" placeholder="Filter by title, author or venue" aria-label="Filter publications">',
           '<select id="pub-relation" aria-label="Relation to KIParla"><option value="">All</option>'
           '<option value="cites">Cite a reference publication</option>'
           '<option value="mention">Only mention KIParla</option></select>',
           '<span id="pub-count" aria-live="polite"></span>', "</div>", '<div class="pubs">']
    for year, group in groupby(works, key=lambda r: r.get("year")):
        out.append(f'<section><h3 id="y{year or "undated"}">{year or "Undated"}</h3><ul>')
        for r in group:
            authors = r["authors"][:6] + (["et al."] if len(r["authors"]) > 6 else [])
            relation = "cites" if "cites" in r["relations"] else "mention" if "mention" in r["relations"] else ""
            tag = {"cites": '<span class="tag">cites</span>',
                   "mention": '<span class="tag mention">mentions</span>'}.get(relation, "")
            out.append(entry(r["title"], ", ".join(authors), r.get("venue"), None, r.get("url", ""),
                             tag, f' data-relation="{relation}"'))
        out.append("</ul></section>")
    out.append("</div>")
    # no blank lines: the whole block must stay raw HTML for the Markdown parser
    return "\n".join(out)


SHORTCODES = {f.__name__[3:]: f for f in (
    sc_main_publication, sc_reference_publications, sc_publication_figures, sc_publication_list,
    sc_bibtex, sc_module_citation, sc_bibtex_download, sc_tsv_encoding, sc_tsv_link,
    sc_field_table, sc_module_list, sc_module_summary, sc_module_balance, sc_corpus_balance, sc_example,
    sc_marker_matrix, sc_token_types, sc_deviation_matrix, sc_module_metadata, sc_module_checks, sc_all_checks,
    sc_module_known_issues)}


def expand(page, pages):
    page.examples = 0
    # code spans and fences show shortcodes literally
    parts = re.split(r"(```.*?```|`[^`\n]*`)", page.body, flags=re.S)

    def repl(m):
        name, *args = m[1].split()
        if name not in SHORTCODES:
            errors.append(f"{page.path}: unknown shortcode {name}")
            return m[0]
        return SHORTCODES[name](page, pages, *args)
    return "".join(part if i % 2 else re.sub(r"\{\{\s*([a-z_]+(?:\s+[\w-]+)*)\s*\}\}", repl, part)
                   for i, part in enumerate(parts))


# ---- rendering ---------------------------------------------------------------

def slug(text):
    return re.sub(r"[^\w]+", "-", re.sub(r"<[^>]+>", "", text).lower()).strip("-")


def render(page, pages):
    html = markdown.render(expand(page, pages))
    ids, toc = set(re.findall(r'\bid="([^"]+)"', html)), []

    def heading(m):
        level, inner = int(m[1]), m[2]
        if explicit := re.search(r"\s*\{#([\w-]+)\}\s*$", inner):
            inner, anchor = inner[:explicit.start()], explicit[1]
        else:
            anchor = base = slug(inner)
            n = 1
            while anchor in ids:
                n += 1
                anchor = f"{base}-{n}"
        ids.add(anchor)
        if level == 2:
            toc.append((anchor, Markup(re.sub(r"</?a\b[^>]*>", "", inner))))
        permalink = ("" if level == 1 else f'<a class="anchor" href="#{anchor}" aria-label="Link to this section"'
                     ' data-pagefind-ignore>#</a>')
        return f'<h{level} id="{anchor}">{inner}{permalink}</h{level}>'

    html = re.sub(r"<h([1-6])>(.*?)</h\1>", heading, html, flags=re.S)
    html = re.sub(r"(<table\b.*?</table>)", r'<div class="table">\1</div>', html, flags=re.S)
    # empty header rows come from the key/value tables
    html = re.sub(r"<thead>\s*<tr>\s*(<th>\s*</th>\s*)+</tr>\s*</thead>", "", html)
    page.html, page.ids, page.toc = html, ids, toc


def resolve_links(page, pages):
    def repl(m):
        href = m[1]
        if re.match(r"[a-z]+:|//", href) or href.endswith("assets/kiparla.bib"):
            return m[0]
        path, _, anchor = href.partition("#")
        target = posixpath.normpath(posixpath.join(page.section, unquote(path))) if path else page.path
        if target not in pages:
            errors.append(f"{page.path}: broken link {href}")
            return m[0]
        if anchor and unquote(anchor) not in pages[target].ids:
            errors.append(f"{page.path}: missing anchor {href}")
        url = (path[:-3] + ".html") if path else ""
        return f'href="{url}{"#" + anchor if anchor else ""}"'
    page.html = re.sub(r'href="([^"]*)"', repl, page.html)


def related(page, pages):
    """The two directions of the core <-> module relation."""
    banner, extensions = None, []
    if page.module and page.meta.get("extends"):
        target = f"core/{page.meta['extends']}.md"
        if target not in pages:
            errors.append(f"{page.path}: extends unknown core page {page.meta['extends']}")
        else:
            banner = {"verb": KINDS[page.meta.get("kind", "extension")],
                      "title": pages[target].title, "href": link(page.url, pages[target].url)}
    if page.path.startswith("core/"):
        for p in pages.values():
            if p.module and f"core/{p.meta.get('extends')}.md" == page.path:
                extensions.append({"module": p.module, "title": p.title,
                                   "verb": KINDS[p.meta.get("kind", "extension")],
                                   "href": link(page.url, p.url)})
    return banner, extensions


def navigation(page, pages):
    """Sidebar: the pages of the current top-level section, grouped by folder."""
    parts = page.path.split("/")
    if len(parts) == 1:
        return []
    if page.module:
        folders = [f"modules/{page.module}"]
        folders += sorted({p.section for p in pages.values()
                           if p.module == page.module and p.section != folders[0]})
    elif parts[0] == "core":
        folders = ["core" if d == "." else f"core/{d}" for d in config["core_sections"]]
    else:
        folders = [parts[0]]
    groups = []
    if parts[0] == "modules" and not page.module:
        def item(p, title=None):
            return {"title": title or p.title, "href": link(page.url, p.url), "current": p.path == page.path}
        return [{**item(pages["modules/index.md"]), "pages": [item(pages["modules/deviations.md"])]},
                {"title": "By module", "href": None, "current": False,
                 "pages": [item(pages[f"modules/{n}/index.md"]) for n in modules]}]
    for folder in folders:
        members = sorted((p for p in pages.values() if p.section == folder
                          and str(p.meta.get("nav", True)).lower() != "false"),
                         key=lambda p: (not p.path.endswith("index.md"), p.order, p.title))
        if not members:
            continue
        index = members[0] if members[0].path.endswith("index.md") else None
        groups.append({
            "title": index.title if index else folder.split("/")[-1].capitalize(),
            "href": link(page.url, index.url) if index else None,
            "current": bool(index) and index.path == page.path,
            "pages": [{"title": p.title, "href": link(page.url, p.url), "current": p.path == page.path}
                      for p in members if p is not index]})
    return groups


def build(search=False):
    errors.clear()
    pages = load_pages()
    for page in pages.values():
        render(page, pages)
    for page in pages.values():
        resolve_links(page, pages)
    env = Environment(loader=FileSystemLoader(SITE / "templates"), autoescape=True)
    template = env.get_template("page.html")
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir()
    shutil.copytree(SITE / "assets", OUT / "assets")
    shutil.copy(SITE / "data/kiparla.bib", OUT / "assets/kiparla.bib")
    (OUT / ".nojekyll").touch()
    for page in pages.values():
        banner, extensions = related(page, pages)
        root = link(page.url, ".") + "/"
        target = OUT / page.url
        target.parent.mkdir(parents=True, exist_ok=True)
        source = None if page.module and page.path.endswith(("changelog.md", "known-issues.md")) else page.path
        target.write_text(template.render(
            site=config, page=page, content=Markup(page.html), root="" if root == "./" else root,
            nav=navigation(page, pages), banner=banner, extensions=extensions, source=source,
            search=search,
        ), encoding="utf-8")
    if search:
        subprocess.run([sys.executable, "-m", "pagefind", "--site", str(OUT)], check=True)
    print(f"{len(pages)} pages -> {os.path.relpath(OUT)}")
    for e in sorted(set(errors)):
        print("ERROR", e, file=sys.stderr)
    return not errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--serve", action="store_true")
    parser.add_argument("--search", action="store_true", help="index the site with Pagefind")
    args = parser.parse_args()
    ok = build(args.search)
    if args.serve:
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=OUT)
        print("http://localhost:8000")
        http.server.ThreadingHTTPServer(("127.0.0.1", 8000), handler).serve_forever()
    sys.exit(0 if ok else 1)
