"""HTML components used by the shortcodes in build.py.

The Markdown parser treats a block as raw HTML only up to the first blank line, so
every component is returned without blank lines (see `block`). Line breaks inside
<pre> are written as &#10;. All text coming from data files is escaped.
"""
import math
import re
from html import escape

from balance import DIMENSIONS, NA, NOT_COLLECTED, OTHER


def block(*parts):
    return "\n".join(line for part in parts for line in part.split("\n") if line.strip())


def pre(text):
    return f"<pre><code>{escape(text, quote=False).replace(chr(10), '&#10;')}</code></pre>"


def a(url, label):
    return f'<a href="{escape(url)}">{label}</a>'


# ---- modules ---------------------------------------------------------------

def module_links(m, to):
    """Grouped useful links of a module. `to(path)` gives the URL of a site page."""
    name, tag = m["name"], m["tag"]
    repo = f"https://github.com/KIParla/{name}"
    read = [a("https://kiparla.github.io/KIParla-artifacts/", "All conversations")]
    if m["sample"]:
        read.append(a(f"https://kiparla.github.io/KIParla-artifacts/{name}/html/{m['sample']}.html",
                      f"Sample: {escape(m['sample'])}"))
    read.append(a("https://search.corpuskiparla.it/", "Search the corpus"))
    data = [a(repo, "Repository"), a(f"{repo}/releases/tag/{tag}", f"Release {escape(tag)}"),
            a(f"{repo}/archive/refs/tags/{tag}.zip", "Download (zip)"),
            a(f"{repo}/blob/{tag}/metadata/conversations.tsv", "Conversation metadata"),
            a(f"{repo}/blob/{tag}/metadata/participants.tsv", "Participant metadata")]
    docs = [a(to(f"modules/{name}/index.md"), "Documentation"),
            a(to(f"modules/{name}/changelog.md"), "Changelog"),
            a(to(f"modules/{name}/index.md") + "#cite", "How to cite"),
            a(f"https://kiparla.it/{name.lower()}/", "Page on kiparla.it")]
    more = []
    if m["doi"]:
        more.append(a(f"https://doi.org/{m['doi']}", f"DOI {escape(m['doi'])}"))
    if m["treebank"]:
        more.append(a("https://github.com/UniversalDependencies/UD_Italian-KIParlaForest",
                      f"UD treebank ({len(m['treebank'])} conv.)"))
    more.append(a(f"{repo}/issues/new/choose", "Report an error"))
    groups = (("Documentation", docs), ("Data", data), ("Read and search", read), ("Cite and contribute", more))
    return '<div class="links">' + "".join(
        f"<div><b>{title}</b><ul>{''.join(f'<li>{x}</li>' for x in items)}</ul></div>"
        for title, items in groups) + "</div>"


def figures(m):
    return (f"{m['conversations']} conversations · {m['speakers']} speakers · "
            f"{m['hours']} hours · {m['tokens']:,} tokens")


def module_list(modules, to):
    rows = []
    for name, m in modules.items():
        rows.append(
            f'<details class="module"><summary><span class="name">{escape(name)}</span>'
            f'<span class="what">{escape(m["setting"])} · {escape(m["place"])}</span>'
            f'<span class="num">{m["hours"]} h</span><span class="num">{m["tokens"]:,} tok.</span>'
            f'<span class="level" title="Annotation level">L{m["level"]}</span></summary>'
            f'<div class="module-body"><p>{escape(m["summary"])}</p>'
            f'<p class="crumb">{figures(m)} · release {escape(m["tag"])} ({escape(m["date"])})</p>'
            f"{module_links(m, to)}</div></details>")
    return block('<div class="module-list">', *rows, "</div>")


def module_summary(m, to):
    types = ", ".join(f"<code>{escape(k)}</code> ({v})" for k, v in m["types"].items())
    facts = [("Conversations", m["conversations"]), ("Speakers", m["speakers"]),
             ("Hours", m["hours"]), ("Linguistic tokens", f"{m['tokens']:,}")]
    rows = [("Where", escape(m["place"])), ("Interaction types", types),
            ("Annotation level", a(to("core/annotation/levels.md"), str(m["level"]))),
            ("Release", f"{escape(m['tag'])} ({escape(m['date'])})"),
            ("Authors", escape(", ".join(m["authors"])) or "—"),
            ("License", escape(m["license"]) or "—")]
    return block(
        '<div class="summary">', f'<p class="lead">{escape(m["summary"])}</p>',
        '<div class="figures">' + "".join(f"<div><b>{v}</b>{k}</div>" for k, v in facts) + "</div>",
        "<table><tbody>" + "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in rows) + "</tbody></table>",
        module_links(m, to), "</div>")


# ---- balance donuts ----------------------------------------------------------

# KIParla palette: the brand red first, then colours chosen to sit with it. The order is
# validated for colour-vision deficiencies (dataviz skill, light surface): keep it, and
# validate again after changing a colour. Ordered scales use the reds of visual-kit.
SERIES = ["#dd3333", "#0090a8", "#e8a020", "#5b4a8a", "#e8837a", "#4f7d3a", "#8c2f5a"]
ORDINAL = ["#ff8888", "#f55555", "#e52424", "#a01515", "#520a0a"]
GREYS = {OTHER: "#8d949c", NA: "#bfc5cb", NOT_COLLECTED: "#e1e4e8"}
MEASURES = ("count", "time", "tokens")


def amount(value, measure):
    if measure == "time":
        hours = value / 3600
        return f"{hours:,.1f} h"
    return f"{value:,}"


def share(value, total):
    pct = 100 * value / total if total else 0
    return "&lt;1%" if 0 < pct < 1 else f"{pct:.0f}%"


def donut_svg(parts, total, measure, unit, title):
    radius, width = 46, 18
    length = 2 * math.pi * radius
    visible = [p for p in parts if p[2] > 0]
    gap = 1.6 if len(visible) > 1 else 0
    offset, circles = 0.0, []
    for label, colour, value in visible:
        arc = length * value / total
        circles.append(
            f'<circle r="{radius}" cx="60" cy="60" fill="none" stroke="{colour}" stroke-width="{width}" '
            f'stroke-dasharray="{max(arc - gap, .6):.2f} {length:.2f}" stroke-dashoffset="{-offset:.2f}" '
            f'transform="rotate(-90 60 60)"><title>{escape(label)}: {amount(value, measure)} '
            f"({share(value, total)})</title></circle>")
        offset += arc
    centre = f"{total / 3600:,.0f}" if measure == "time" else (
        f"{total / 1_000_000:.1f}M" if total >= 1_000_000 else f"{total / 1000:.0f}K" if total >= 10000 else f"{total:,}")
    return (f'<svg viewBox="0 0 120 120" role="img" aria-label="{escape(title)}">{"".join(circles)}'
            f'<text x="60" y="60" class="total">{centre}</text><text x="60" y="73" class="unit">{unit}</text></svg>')


def units_of(kind):
    if kind == "speaker":
        return {"count": "speakers", "time": "h spoken", "tokens": "tokens"}
    return {"count": "conv.", "time": "h recorded", "tokens": "tokens"}


def card(title, kind, parts):
    """parts: [(label, colour, [count, seconds, tokens])]"""
    units = units_of(kind)
    views = []
    for i, measure in enumerate(MEASURES):
        total = sum(p[2][i] for p in parts)
        values = [(label, colour, v[i]) for label, colour, v in parts]
        legend = "".join(
            f'<li><i style="background:{colour}"></i><span>{escape(label)}</span><b>{share(value, total)}</b></li>'
            for label, colour, value in values)
        views.append(f'<div class="view" data-measure="{measure}">'
                     f'{donut_svg(values, total, measure, units[measure], title)}<ul class="legend">{legend}</ul></div>')
    head = (["Speakers", "Speaking time", "Tokens"] if kind == "speaker"
            else ["Conversations", "Recorded", "Tokens"])
    totals = [sum(p[2][i] for p in parts) for i in range(3)]
    body = "".join(
        f"<tr><td>{escape(label)}</td>" + "".join(
            f"<td>{amount(v[i], m)} ({share(v[i], totals[i])})</td>" for i, m in enumerate(MEASURES)) + "</tr>"
        for label, _, v in parts)
    return (f'<figure class="donut" data-kind="{kind}"><figcaption>{escape(title)}</figcaption>{"".join(views)}'
            f'<details><summary>Table</summary><div class="table"><table><thead><tr><th></th>'
            f'{"".join(f"<th>{h}</th>" for h in head)}</tr></thead><tbody>{body}</tbody></table></div></details></figure>')


def ordered_parts(key, cells):
    _, _, _, _, categories, ordinal = DIMENSIONS[key]
    colours = ORDINAL if ordinal else SERIES
    # a short ordinal scale uses well separated steps of the ramp
    if ordinal and len(categories) <= 3:
        colours = ORDINAL[::2]
    parts = [(c, colours[i], cells[c]) for i, c in enumerate(categories) if c in cells]
    return parts + [(c, colour, cells[c]) for c, colour in GREYS.items() if c in cells]


def switcher(uid, speaker_note=True):
    options = (("count", "Conversations"), ("time", "Hours"), ("tokens", "Tokens"))
    radios = "".join(
        f'<label><input type="radio" name="{uid}" value="{value}"{" checked" if value == "tokens" else ""}>'
        f"<span>{label}</span></label>" for value, label in options)
    return f'<fieldset class="measure"><legend>Share by</legend>{radios}</fieldset>'


SPEAKER_NOTE = ("A conversation has several speakers, so these charts count <em>speakers</em> instead of "
                "conversations, <em>speaking time</em> (the summed duration of their units) instead of recorded "
                "hours, and the tokens each speaker produced.")


def sections(cards_by_kind):
    out = []
    for kind, title in (("conversation", "Conversations"), ("speaker", "Speakers")):
        if cards_by_kind.get(kind):
            out.append(f'<h3 id="balance-{kind}">{title}</h3>')
            if kind == "speaker":
                out.append(f'<p class="crumb">{SPEAKER_NOTE}</p>')
            out.append('<div class="donuts">' + "".join(cards_by_kind[kind]) + "</div>")
    return out


def opening(scope, source):
    """`scope` and `source` are written into the exported images."""
    return f'<div class="balance" data-scope="{escape(scope)}" data-source="{escape(source)}">'


def balance_of_module(m):
    cards, constant = {}, []
    for key, (title, kind, *_) in DIMENSIONS.items():
        cells = m["balance"].get(key)
        if not cells:
            continue
        if len(cells) == 1:  # a one-slice donut says less than a sentence
            constant.append(f"{title.lower()}: <strong>{escape(next(iter(cells)))}</strong>")
            continue
        cards.setdefault(kind, []).append(card(title, kind, ordered_parts(key, cells)))
    note = [f'<p>The same for all data of this module — {"; ".join(constant)}.</p>'] if constant else []
    source = f"{m['name']}, release {m['tag']}"
    return block(opening(m["name"], source), switcher("measure"), *note, *sections(cards), "</div>")


# the corpus charts leave out what only one or two modules collect
CORPUS_DIMENSIONS = ["type", "year", "size", "point", "gender", "age", "occupation", "study", "birth-area"]


def balance_of_corpus(modules):
    cards = {}
    by_module = []
    for i, (name, m) in enumerate(modules.items()):
        total = [0, 0, 0]
        for cell in m["balance"]["type"].values():
            total = [x + y for x, y in zip(total, cell)]
        by_module.append((name, SERIES[i % len(SERIES)], total))
    cards["conversation"] = [card("Module", "conversation", by_module)]
    for key in CORPUS_DIMENSIONS:
        title, kind, *_ = DIMENSIONS[key]
        cells = {}
        for m in modules.values():
            if key in m["balance"]:
                for category, v in m["balance"][key].items():
                    cells[category] = [x + y for x, y in zip(cells.get(category, [0, 0, 0]), v)]
            else:  # the whole module goes into "Not collected"
                source = m["balance"]["gender" if kind == "speaker" else "type"].values()
                v = [sum(c[i] for c in source) for i in range(3)]
                cells[NOT_COLLECTED] = [x + y for x, y in zip(cells.get(NOT_COLLECTED, [0, 0, 0]), v)]
        cards.setdefault(kind, []).append(card(title, kind, ordered_parts(key, cells)))
    source = "latest releases: " + ", ".join(f"{n} {m['tag']}" for n, m in modules.items())
    return block(opening("Whole corpus", source), switcher("measure"), *sections(cards), "</div>")


# ---- examples ------------------------------------------------------------------

def clock(ms):
    return f"{ms // 60000:02d}:{ms % 60000 / 1000:06.3f}"


def eaf_view(units):
    """A timeline with one tier per row, as in ELAN."""
    start = min(u["start"] for u in units)
    end = max(u["end"] for u in units)
    span = max(end - start, 1)
    # wide enough for the longest text to fit its box; the view scrolls sideways
    scale = max((len(text) * 7.4 + 16) / max(u["end"] - u["start"], 200)
                for u in units for text in u["values"].values())
    width = round(min(max(scale * span, 560), 6000))
    speakers = list(dict.fromkeys(u["speaker"] for u in units))
    prefixes = ["ref", "tx", "ft"]
    rows = []
    for n, speaker in enumerate(speakers):
        for prefix in prefixes:
            mine = [u for u in units if u["speaker"] == speaker and prefix in u["values"]]
            if not mine:
                continue
            boxes = "".join(
                f'<span class="ann" style="left:{100 * (u["start"] - start) / span:.3f}%;'
                f'width:{100 * (u["end"] - u["start"]) / span:.3f}%" '
                f'title="{clock(u["start"])} – {clock(u["end"])}">{escape(u["values"][prefix])}</span>'
                for u in mine)
            rows.append(f'<div class="tier tier-{prefix} spk{n % 4}"><span class="tier-name">{prefix}@{escape(speaker)}</span>'
                        f'<div class="track" style="width:{width}px">{boxes}</div></div>')
    ticks = "".join(f'<span style="left:{25 * i}%">{clock(round(start + span * i / 4))}</span>' for i in range(4))
    return ('<div class="eaf" data-pagefind-ignore><div class="tier ruler"><span class="tier-name">time</span>'
            f'<div class="track" style="width:{width}px">{ticks}</div></div>{"".join(rows)}</div>')


def tsv_view(rows):
    header, body = rows[0], rows[1:]
    # columns that are empty in the whole excerpt are listed, not shown
    keep = [i for i in range(len(header)) if any(r[i] != "_" for r in body)]
    hidden = [header[i] for i in range(len(header)) if i not in keep]
    head = "".join(f"<th>{escape(header[i])}</th>" for i in keep)
    lines = "".join("<tr>" + "".join(f"<td>{escape(r[i])}</td>" for i in keep) + "</tr>" for r in body)
    note = ""
    if hidden:
        note = f'<p class="crumb">Empty here (<code>_</code>) and not shown: {escape(", ".join(hidden))}.</p>'
    return f'<div class="table tsv"><table><thead><tr>{head}</tr></thead><tbody>{lines}</tbody></table></div>{note}'


def example(data, number, to, opened=False):
    module, conversation, units = data["module"], data["conversation"], data["units"]
    first, _, last = units.partition("-")
    label = f"units {first}–{last}" if last else f"unit {first}"
    repo = f"https://github.com/KIParla/{module}/blob/{data['tag']}"
    file = lambda path, text: f'<p class="crumb">From {a(f"{repo}/{path}", escape(path))} · {text}</p>'
    panes = [
        ("TSV", file(f"tsv/{conversation}.vert.tsv", "one row per token") + tsv_view(data["tsv"])),
        ("Linear enriched", file(f"linear-enriched/{conversation}.txt", "speaker, tab, transcription")
         + pre("\n".join(data["enriched"]))),
        ("Linear orthographic", file(f"linear-orthographic/{conversation}.txt", "speaker, tab, words only")
         + (pre("\n".join(data["orthographic"])) if data["orthographic"]
            else "<p>The excerpt has no words, so it has no line in this file.</p>")),
        ("EAF (XML)", file(f"eaf/{conversation}.eaf", "only the annotations of these units")
         + pre(data["eaf_xml"])),
    ]
    if "translations_tsv" in data:
        panes.append(("Translation TSV", file(f"translations/{conversation}.translations.tsv", "")
                      + pre(data["translations_tsv"])))
    if "translations_json" in data:
        panes.append(("Translation JSON", file(f"translations/{conversation}.translations.json", "")
                      + pre(data["translations_json"])))
    if "nosketch" in data:
        panes.append(("NoSketch vertical",
                      '<p class="crumb">Input of the search engine, built from the data but not part of the release; '
                      "long links are shortened.</p>" + pre(data["nosketch"])))
    if "conllu" in data:
        panes.append(("CoNLL-U", '<p class="crumb">From the KIParla Forest treebank, which has its own '
                      "sentence boundaries.</p>" + pre(data["conllu"])))
    page = a(f"https://kiparla.github.io/KIParla-artifacts/{module}/html/{conversation}.html",
             "read the whole conversation")
    tabs = "".join(f'<section class="pane"><h4 class="pane-title">{title}</h4>{body}</section>'
                   for title, body in panes)
    names = ", ".join(title for title, _ in panes)
    return block(
        f'<div class="example" id="ex-{number}">',
        f'<p class="source"><strong>{escape(module)}</strong> · <code>{escape(conversation)}</code> · {label} · '
        f'release {escape(data["tag"])} · {page}</p>',
        eaf_view(data["eaf"]),
        f'<details class="formats"{" open" if opened else ""}><summary>In the other formats '
        f'<small>{names}</small></summary><div class="tabs" data-pagefind-ignore>{tabs}</div></details>',
        "</div>")
