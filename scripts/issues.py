"""Visual Known issues page components for build.py."""
from collections import Counter
from html import escape


def _rule_totals(convs):
    """Return sorted [(rule, total_count, conv_count)] for errors and warnings."""
    err_occ, err_conv = Counter(), Counter()
    warn_occ, warn_conv = Counter(), Counter()
    for c in convs:
        for r, n in (c.get("errors") or {}).items():
            err_occ[r] += n
            err_conv[r] += 1
        if te := c.get("token_errors"):
            err_occ["TOKEN_ERROR"] += te
            err_conv["TOKEN_ERROR"] += 1
        for r, n in (c.get("warnings") or {}).items():
            warn_occ[r] += n
            warn_conv[r] += 1
        if audio := c.get("audio"):
            rule = f"AUDIO_{audio['status'].upper()}"
            if rule not in (c.get("warnings") or {}):
                warn_occ[rule] += 1
                warn_conv[rule] += 1
    errs = sorted(((r, n, err_conv[r]) for r, n in err_occ.items()), key=lambda x: (-x[1], x[0]))
    warns = sorted(((r, n, warn_conv[r]) for r, n in warn_occ.items()), key=lambda x: (-x[1], x[0]))
    return errs, warns


def _bar_chart(title, kind, items, doc_url):
    if not items:
        return (f'<section class="issue-card"><h2>{escape(title)}</h2>'
                '<p class="crumb">None recorded.</p></section>')
    top = max(n for _, n, _ in items)
    rows = []
    for rule, occ, n_conv in items:
        pct = 100.0 * occ / top if top else 0.0
        rows.append(
            f'<button type="button" class="issue-bar {kind}" data-filter-rule="{escape(rule)}" '
            f'aria-pressed="false" title="Filter by {escape(rule)}">'
            f'<span class="issue-bar-head"><code>{escape(rule)}</code>'
            f'<span class="issue-bar-num">{occ:,} <small>({n_conv} conv.)</small></span></span>'
            f'<span class="issue-track"><i style="width:{pct:.1f}%"></i></span>'
            f'</button>'
        )
    return (f'<section class="issue-card">'
            f'<div class="issue-card-head"><h2>{escape(title)}</h2>'
            f'<a href="{escape(doc_url)}">Rule guide</a></div>'
            + "".join(rows) + "</section>")


def _tags(items, cls):
    if not items:
        return ""
    return "".join(
        f'<span class="tag {cls}"><code>{escape(r)}</code> ×{n}</span>'
        for r, n in sorted(items.items())
    )


def render(module_name, entry, fallback_tag, updated, doc_url, detail_url=""):
    """Render graphical rule charts, per-conversation table, and lazy-loaded detail tabs."""
    if not entry:
        return "No processing summary available for this module."
    convs = entry.get("conversations") or []
    tag = entry.get("tag") or fallback_tag or ""
    errs, warns = _rule_totals(convs)

    n_total = len(convs)
    n_err = sum(1 for c in convs if c.get("errors") or c.get("token_errors"))
    n_passed = n_total - n_err
    n_err_occ = sum(n for _, n, _ in errs)
    n_audio = sum(1 for c in convs if c.get("audio"))
    n_warn = sum(1 for c in convs if c.get("warnings"))

    figs = (
        (n_total, "conversations", ""),
        (n_passed, f"passed validation ({100 * n_passed / n_total:.0f}%)" if n_total else "passed validation", " is-ok"),
        (n_err, f"with errors ({100 * n_err / n_total:.0f}%)" if n_total else "with errors", " is-err" if n_err else ""),
        (n_audio, "audio warnings", ""),
        (n_warn, "with auto-normalizations", ""),
    )
    figures = "".join(f'<div class="{cls.strip()}"><b>{n}</b>{label}</div>' for n, label, cls in figs)

    all_rules = sorted({r for r, _, _ in errs} | {r for r, _, _ in warns})
    rule_opts = "".join(f'<option value="{escape(r)}">{escape(r)}</option>' for r in all_rules)

    def _rank(c):
        if c.get("errors") or c.get("token_errors"):
            return (0, c["code"])
        if c.get("audio"):
            return (1, c["code"])
        return (2, c["code"])

    repo = f"https://github.com/KIParla/{module_name}/blob/{tag}" if tag else f"https://github.com/KIParla/{module_name}/blob/main"
    rows = []
    for c in sorted(convs, key=_rank):
        code = c["code"]
        c_errs = dict(c.get("errors") or {})
        if te := c.get("token_errors"):
            c_errs["TOKEN_ERROR"] = te
        c_warns = dict(c.get("warnings") or {})
        audio = c.get("audio")
        err_rules = sorted(c_errs)
        warn_rules = sorted(set(c_warns) | ({f"AUDIO_{audio['status'].upper()}"} if audio else set()))
        rules = sorted(set(err_rules) | set(warn_rules))
        statuses = []
        if c_errs:
            statuses.append("error")
        else:
            statuses.append("passed")
        if audio:
            statuses.append("audio")
        if c_warns:
            statuses.append("warning")

        badges = []
        if not c_errs:
            badges.append('<span class="tag ok">✓ passed</span>')
        badges.append(_tags(c_errs, "err"))
        if audio:
            badges.append(f'<span class="tag warn-audio"><code>AUDIO_{escape(audio["status"].upper())}</code> {audio["diff_s"]:+d}s</span>')
        badges.append(_tags(c_warns, "mention"))
        badge_html = " ".join(b for b in badges if b)

        links = (f'<a href="{escape(repo)}/eaf/{escape(code)}.eaf" title="Open EAF on GitHub">EAF</a> · '
                 f'<a href="{escape(repo)}/tsv/{escape(code)}.vert.tsv" title="Open TSV on GitHub">TSV</a>')
        rows.append(
            f'<tr data-code="{escape(code.lower())}" data-status="{" ".join(statuses)}" '
            f'data-rules="{" ".join(escape(r) for r in rules)}" '
            f'data-err-rules="{" ".join(escape(r) for r in err_rules)}" '
            f'data-warn-rules="{" ".join(escape(r) for r in warn_rules)}">'
            f'<td class="conv-cell"><button type="button" class="conv-btn" data-conv="{escape(code)}"><code>{escape(code)}</code></button>'
            f'<span class="conv-links">{links}</span></td>'
            f'<td><div class="issue-badges">{badge_html}</div></td>'
            f'</tr>'
        )

    tab_bar = (
        '<div class="issue-tabs" hidden>'
        '<button type="button" class="issue-tab" data-tab="summary" aria-selected="true">By conversation</button>'
        f'<button type="button" class="issue-tab" data-tab="errors" aria-selected="false">Errors list ({n_err_occ:,})</button>'
        '<button type="button" class="issue-tab" data-tab="norms" aria-selected="false">Normalizations (audit)</button>'
        '</div>'
    ) if detail_url else ""

    parts = [
        f'<div class="issues" data-detail-url="{escape(detail_url)}" data-repo-url="{escape(repo)}">',
        f'<p>Conversations with zero errors <strong>pass validation</strong> even when automatic normalizations '
        f'(warnings) were applied during processing; warnings are kept as an audit trail for optional review. '
        f'Click any bar below or switch tabs to inspect individual occurrences. '
        f'See <a href="{escape(doc_url)}">Processing warnings and errors</a> for what each rule means.</p>',
        f'<div class="figures">{figures}</div>',
        f'<p class="crumb">Source: processing summary ({escape(updated)}, release {escape(tag)}).</p>',
        '<div class="issue-charts">',
        _bar_chart("Errors (not auto-fixed)", "err", errs, f"{doc_url}#errors"),
        _bar_chart("Warnings (audit of normalizations & audio)", "warn", warns, f"{doc_url}#warnings"),
        '</div>',
        '<h2 id="inspect">Inspect issues</h2>',
        tab_bar,
        '<div class="filters" hidden>',
        '<input type="search" id="issue-text" placeholder="Filter by conversation, speaker, rule or text" aria-label="Filter issues">',
        '<select id="issue-status" aria-label="Validation status">'
        '<option value="">All conversations</option>'
        '<option value="error">With errors</option>'
        '<option value="passed">Passed validation (0 errors)</option>'
        '<option value="audio">With audio warnings</option>'
        '<option value="warning">With auto-normalizations</option>'
        '</select>',
        f'<select id="issue-rule" aria-label="Filter by rule"><option value="">All rules</option>{rule_opts}</select>',
        '<label class="issue-toggle" id="issue-sub-wrap" hidden>'
        '<input type="checkbox" id="issue-substantive" checked> '
        'Hide routine formatting (<code>META_TAGS</code>, <code>HASH_UNIT_SPACE</code>, <code>MULTIPLE_SPACES</code>)'
        '</label>',
        '<span id="issue-count" aria-live="polite"></span>',
        '</div>',
        '<div class="issue-panel" data-panel="summary">',
        '<div class="table"><table class="issues-table"><thead><tr><th>Conversation</th><th>Validation status &amp; counts</th></tr></thead><tbody>',
        *rows,
        '</tbody></table></div>',
        '</div>',
        '<div class="issue-panel" data-panel="errors" data-pagefind-ignore hidden></div>',
        '<div class="issue-panel" data-panel="norms" data-pagefind-ignore hidden></div>',
        '</div>',
    ]
    return "\n".join(line for line in parts if line.strip())
