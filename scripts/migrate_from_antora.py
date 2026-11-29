#!/usr/bin/env python3
"""One-off migration of the Antora (AsciiDoc) pages to the Markdown content tree.

Reads the sibling checkouts, never writes to them. It overwrites the files it
generates: after the switch to the new site, do not run it again.

Needs pandoc, node, and the asciidoctor.js installed in ../docs-site/node_modules.
"""
import re
import subprocess
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
ROOT = SITE.parent
CONTENT = SITE / "content"
PORTAL = ROOT / "docs/docs/modules/ROOT"
NOSKETCH = ROOT / "KIParla-NoSketch-Data/docs/modules/nosketch/pages"

# anchor in the old single conventions page -> new page under core/transcription/
TOPICS = {
    "principles": "principles", "units": "units", "intonation": "intonation",
    "prolongation": "prolongation", "linking": "linking", "pauses": "pauses",
    "volume": "volume", "pace": "pace", "interrupted": "interrupted",
    "overlap": "overlap", "uncertain": "uncertain",
    "nvb": "non-verbal",
    "reduced": "reductions", "language": "language-variation",
    "interjections": "interjections", "symbol-table": "symbols",
}

# old xref target -> path relative to content/
PAGES = {
    "index.adoc": "index.md",
    "metadata.adoc": "core/metadata/index.md",
    "metadata-translations.adoc": "core/metadata/translations.md",
    "transcription-conventions.adoc": "core/transcription/index.md",
    "portal::index.adoc": "index.md",
    "portal::metadata.adoc": "core/metadata/index.md",
    "portal:transcription-conventions.adoc": "core/transcription/index.md",
    "release-guide.adoc": "contribute/release.md",
    "collection-automation.adoc": "contribute/collection-automation.md",
    "collection::index.adoc": "collection.md",
    "nosketch:index.adoc": "search/index.md",
    "nosketch:how-to-search.adoc": "search/how-to-search.md",
    "nosketch:running-locally.adoc": "search/running-locally.md",
    "nosketch:annotation-levels.adoc": "core/annotation/levels.md",
    "nosketch:technical.adoc": "search/technical.md",
    "how-to-search.adoc": "search/how-to-search.md",
    "running-locally.adoc": "search/running-locally.md",
    "annotation-levels.adoc": "core/annotation/levels.md",
    "technical.adoc": "search/technical.md",
    "patching.adoc": "core/annotation/lemmatization-patching.md",
    "faq.adoc": "core/annotation/lemmatization-faq.md",
    "pipeline.adoc": "core/annotation/lemmatization-pipeline.md",
}

# anchor -> page, for in-page references that now cross pages
ANCHORS = {a: f"core/transcription/{p}.md" for a, p in TOPICS.items()}
ANCHORS["aggregated"] = "core/format/aggregated.md"

TITLES = {"aggregated": "What is kept in the aggregated resources"}

unresolved = []


def relative(src: str, dst: str) -> str:
    import os
    return os.path.relpath(dst, os.path.dirname(src) or ".")


def rewrite_xrefs(text: str, out: str) -> str:
    def repl(m):
        local = {"index.adoc": "core/annotation/lemmatization.md"} if "/lemmatization" in out else {}
        target, label = m.group(1), m.group(2)
        target = re.sub(r"^portal::?", "", target)
        if target.startswith("tools::") or re.match(r"scripts\.adoc", target):
            page, _, anchor = target.removeprefix("tools::").partition("#")
            url = f"https://github.com/KIParla/tools/blob/main/docs/modules/ROOT/pages/{page}"
            return f"link:{url}{'#' + anchor if anchor else ''}[{label or 'tools: ' + page[:-5]}]"
        path, _, anchor = target.partition("#")
        if not target.endswith(".adoc") and "#" not in target:
            path, anchor = "", target
        if not path:
            dst = ANCHORS.get(anchor)
            if dst is None:
                return f"xref:#{anchor}[{label}]"
            if anchor in TOPICS or anchor == "aggregated":
                anchor = ""
        else:
            mod = re.match(r"([\w-]+)::?(index|transcription-conventions|changelog)\.adoc$", path)
            if path in local:
                dst = local[path]
            elif path == "kiparla-forest::index.adoc":
                dst = "core/annotation/syntax.md"
            elif path in PAGES:
                dst = PAGES[path]
            elif mod and mod.group(1) not in ("portal", "nosketch", "collection", "tools"):
                dst = f"modules/{mod.group(1)}/index.md"
            else:
                unresolved.append(f"{out}: {target}")
                return label or target
            if anchor == "aggregated":
                dst, anchor = ANCHORS[anchor], ""
            if dst.startswith("core/transcription/") and anchor in TOPICS:
                dst, anchor = f"core/transcription/{TOPICS[anchor]}.md", ""
        link = "" if dst == out else relative(out, dst)
        if anchor:
            link += "#" + anchor
        label = label or Path(dst).stem.replace("-", " ").capitalize()
        return f"link:{link or '#'}[{label}]"

    # <<anchor>> pointing at a section that is now another page
    text = re.sub(r"<<([\w-]+)(?:,\s*([^>]+))?>>",
                  lambda m: f"xref:#{m[1]}[{m[2] or TITLES[m[1]]}]" if m[1] in TITLES
                  and ANCHORS[m[1]] != out else m[0], text)
    return re.sub(r"xref:([^\[\s]+)\[([^\]]*)\]", repl, text)


JS = """
const asciidoctor = require(process.argv[1])()
let src = require('fs').readFileSync(0, 'utf8')
process.stdout.write(asciidoctor.convert(src, {safe: 'safe', attributes: {
  sectids: true, experimental: true }}))
"""


def adoc_to_md(adoc: str, out: str) -> str:
    adoc = rewrite_xrefs(adoc, out)
    # `a.*` in monospace is read as bold by Asciidoctor: pass it through literally
    adoc = re.sub(r"`([^`\n]*)`",
                  lambda m: f"`+{m[1]}+`" if re.search(r"[*#]", m[1]) and "+" not in m[1] else m[0], adoc)
    adoc = re.sub(r"^toc::\[\]$", "", adoc, flags=re.M)
    # collapsible blocks -> markers that survive pandoc, turned into <details> below
    lines, result, inside = adoc.split("\n"), [], False
    i = 0
    while i < len(lines):
        if lines[i] == "[%collapsible]" and lines[i + 1] == "====":
            title = "Details"
            if result and result[-1].startswith("."):
                title = result.pop()[1:]
            result += ["", f"DETAILSOPEN {title}", ""]
            inside, i = True, i + 2
            continue
        if inside and lines[i] == "====":
            result += ["", "DETAILSCLOSE", ""]
            inside, i = False, i + 1
            continue
        result.append(lines[i])
        i += 1
    html = subprocess.run(
        ["node", "-e", JS, str(ROOT / "docs-site/node_modules/@asciidoctor/core")],
        input="\n".join(result), capture_output=True, text=True, check=True).stdout
    # bold definition terms; put table captions above their table
    html = re.sub(r"(<dt\b[^>]*>)(.*?)</dt>", r"\1<strong>\2</strong></dt>", html, flags=re.S)
    html = re.sub(r'(<table\b[^>]*>)\s*<caption[^>]*>(?:Table \d+\. )?(.*?)</caption>',
                  r"<p><strong>\2</strong></p>\1", html, flags=re.S)
    # drop Asciidoctor's wrappers, turn "Table N. x" captions into plain ones
    html = re.sub(r"</?(div|colgroup|col)\b[^>]*>", "", html)
    html = re.sub(r"(<caption[^>]*>)Table \d+\. ", r"\1", html)
    html = re.sub(r'<td class="icon">\s*(.*?)\s*</td>\s*<td class="content">(.*?)</td>',
                  r"ADMON\1ADMON\2ENDADMON", html, flags=re.S)
    html = re.sub(r"<table>\s*(?:<tbody>\s*)?<tr>\s*ADMON(.*?)ADMON(.*?)ENDADMON\s*</tr>\s*(?:</tbody>\s*)?</table>",
                  r"<blockquote><p><strong>\1.</strong></p>\2</blockquote>", html, flags=re.S)
    # keep heading ids: remember them, re-attach as {#id}
    ids = []

    def keep_id(m):
        ids.append(m.group(2))
        return f"<h{m.group(1)}>HID{len(ids) - 1}HID "

    html = re.sub(r'<h([1-6]) id="([^"]+)"[^>]*>', keep_id, html)
    # explicit [#anchor] on non-heading blocks
    html = re.sub(r"<code>\s*", "<code>", html)
    run = subprocess.run(["pandoc", "-f", "html", "-t", "gfm", "--wrap=none"],
                         input=html, capture_output=True, text=True)
    if run.returncode:
        raise SystemExit(f"pandoc failed on {out}: {run.stderr}")
    md = run.stdout
    md = re.sub(r"^(#+) HID(\d+)HID (.*)$",
                lambda m: f"{m[1]} {m[3]} {{#{ids[int(m[2])]}}}", md, flags=re.M)
    md = re.sub(r"^DETAILSOPEN (.*)$", r"<details>\n<summary>\1</summary>", md, flags=re.M)
    for anchor in re.findall(r"^\[#([\w-]+)\]\n(?!=)", adoc, flags=re.M):
        if f"](#{anchor})" in md and f"{{#{anchor}}}" not in md:
            md = f'<span id="{anchor}"></span>\n\n' + md
    return re.sub(r"^DETAILSCLOSE$", "</details>", md, flags=re.M)


def write(out: str, title: str, body: str, **meta):
    path = CONTENT / out
    path.parent.mkdir(parents=True, exist_ok=True)
    front = "".join(f"{k}: {v}\n" for k, v in {"title": f'"{title}"', **meta}.items())
    path.write_text(f"---\n{front}---\n\n{body.strip()}\n", encoding="utf-8")


def convert_file(src: Path, out: str, **meta):
    if not src.exists():
        print("missing source", src)
        return
    text = src.read_text(encoding="utf-8")
    m = re.search(r"^= (.+)$", text, flags=re.M)
    title = meta.pop("title", None) or (m.group(1) if m else Path(out).stem)
    text = re.sub(r"^= .+$", "", text, count=1, flags=re.M)
    text = re.sub(r"^:[\w-]+:.*$", "", text, flags=re.M)
    write(out, title, adoc_to_md(text, out), **meta)


def split_conventions():
    text = (PORTAL / "pages/transcription-conventions.adoc").read_text(encoding="utf-8")
    symbols = (PORTAL / "partials/symbols-table.adoc").read_text(encoding="utf-8")
    text = text.replace("include::partial$symbols-table.adoc[]", symbols)
    parts = re.split(r"^\[#([\w-]+)\]\n== (.+)$", text, flags=re.M)
    order = 0
    for anchor, title, body in zip(parts[1::3], parts[2::3], parts[3::3]):
        # a section runs until the next anchored level-2 heading
        if anchor in TOPICS:
            order += 1
            slug, out = TOPICS[anchor], f"core/transcription/{TOPICS[anchor]}.md"
            meta = {"order": order, "topic": slug}
        elif anchor == "aggregated":
            out, meta = "core/format/aggregated.md", {"order": 9}
        else:  # module-specific: replaced by the generated matrix
            continue
        # promote sub-headings one level: the section is now its own page
        body = re.sub(r"^=(==+ )", r"\1", body, flags=re.M)
        if anchor == "language":
            body = re.sub(r"== Use in the modules\n.*?(?=\nIMPORTANT:)",
                          "== Use in the modules\n\nMARKERMATRIX\n", body, flags=re.S)
        md = adoc_to_md(body, out).replace("MARKERMATRIX", "{{ marker_matrix }}")
        write(out, title, md, **meta)


def main():
    if (CONTENT / "core/format/excerpts.md").exists():
        raise SystemExit("content/ has been edited since the migration: not overwriting it")
    split_conventions()
    convert_file(PORTAL / "pages/metadata-translations.adoc", "core/metadata/translations.md", order=5, title="English and Italian terms")
    convert_file(NOSKETCH / "annotation-levels.adoc", "core/annotation/levels.md", order=1, title="Annotation levels")
    convert_file(ROOT / "tools/docs/modules/ROOT/pages/variation-format.adoc",
                 "core/annotation/variation-labels.md", order=2, title="Variation labels")
    lemma = ROOT / "lemmatization-project/docs/modules/ROOT/pages"
    convert_file(lemma / "index.adoc", "core/annotation/lemmatization.md", order=3, lang="it",
                 title="Lemmatizzazione e PoS: guida pratica")
    convert_file(lemma / "patching.adoc", "core/annotation/lemmatization-patching.md", order=4, nav="false")
    convert_file(lemma / "faq.adoc", "core/annotation/lemmatization-faq.md", order=5, nav="false", lang="it")
    convert_file(lemma / "pipeline.adoc", "core/annotation/lemmatization-pipeline.md", order=6, nav="false")
    convert_file(ROOT / "KIParla-Forest/docs/modules/ROOT/pages/index.adoc",
                 "core/annotation/syntax.md", order=7, title="Syntax: KIParla Forest")
    convert_file(ROOT / "tools/docs/modules/ROOT/pages/eaf-structure.adoc", "core/format/eaf.md", order=3, title="ELAN files")
    for name in ("index", "how-to-search", "running-locally", "technical"):
        convert_file(NOSKETCH / f"{name}.adoc", f"search/{name}.md")
    convert_file(ROOT / "KIParla-collection/docs/modules/ROOT/pages/index.adoc", "collection.md")
    convert_file(PORTAL / "pages/release-guide.adoc", "contribute/release.md", order=3)
    convert_file(PORTAL / "pages/collection-automation.adoc", "contribute/collection-automation.md", order=4)
    print(f"{len(unresolved)} xrefs left as plain text")
    for u in unresolved:
        print("  ", u)


if __name__ == "__main__":
    main()
