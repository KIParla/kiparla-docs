// Filtering, clickable rule bars, and lazy-loaded explicit lists for Known issues pages
(() => {
  const root = document.querySelector(".issues");
  if (!root) return;
  const detailUrl = root.dataset.detailUrl;
  const repoUrl = root.dataset.repoUrl || "";
  const box = root.querySelector(".filters");
  const text = document.getElementById("issue-text");
  const status = document.getElementById("issue-status");
  const rule = document.getElementById("issue-rule");
  const count = document.getElementById("issue-count");
  const rows = [...root.querySelectorAll(".issues-table tbody tr")];
  const bars = [...root.querySelectorAll(".issue-bar[data-filter-rule]")];
  const tabs = [...root.querySelectorAll(".issue-tab[data-tab]")];
  const tabsWrap = root.querySelector(".issue-tabs");
  const panels = Object.fromEntries(
    [...root.querySelectorAll(".issue-panel[data-panel]")].map((p) => [p.dataset.panel, p])
  );

  const TEXT_WARN_RULES = new Set([
    "UNEVEN_SPACES", "NUMBERS", "ACCENTS", "SYMBOL_NOT_ALLOWED", "TRIM_PAUSES",
    "TRIM_PROSODICLINKS", "SWITCHES", "META_TAGS", "HASH_UNIT_SPACE",
    "MULTIPLE_SPACES", "WORD_CORRECTIONS", "PAUSE_LABEL", "OVERLAP_PROLONGATION",
    "EMPTY_SPANS", "EMPTY_UNIT",
  ]);

  let activeTab = "summary";
  let activeBarKind = "";
  let detailData = null;
  let detailPromise = null;
  let limit = 200;

  const esc = (s) => String(s)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");

  const highlightSpan = (txt, span) => {
    const safe = esc(txt);
    if (!span) return safe;
    const escSpan = esc(span);
    const idx = safe.indexOf(escSpan);
    if (idx < 0) return safe;
    return safe.slice(0, idx) + `<mark>${escSpan}</mark>` + safe.slice(idx + escSpan.length);
  };

  const loadDetails = () => {
    if (detailData) return Promise.resolve(detailData);
    if (detailPromise) return detailPromise;
    detailPromise = fetch(detailUrl)
      .then((r) => {
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        return r.json();
      })
      .then((d) => {
        detailData = d;
        const nNorm = (d.normalizations || []).length;
        const normTab = tabs.find((t) => t.dataset.tab === "norms");
        if (normTab) normTab.textContent = `Normalizations (${nNorm.toLocaleString()})`;
        return d;
      });
    return detailPromise;
  };

  const syncBars = () => {
    const active = rule.value;
    bars.forEach((b) => {
      const kind = b.classList.contains("err") ? "err" : "warn";
      const on = b.dataset.filterRule === active && (!activeBarKind || activeBarKind === kind);
      b.setAttribute("aria-pressed", on ? "true" : "false");
    });
  };

  const renderDetailTable = (panel, kind) => {
    if (!detailData) {
      panel.innerHTML = '<p class="crumb">Loading details…</p>';
      loadDetails()
        .then(() => { if (activeTab === kind) update(); })
        .catch(() => { panel.innerHTML = '<p class="crumb">Could not load details file.</p>'; });
      return;
    }

    const q = text.value.trim().toLowerCase();
    const rl = rule.value;
    const items = kind === "errors" ? (detailData.errors || []) : (detailData.normalizations || []);

    const matched = items.filter((item) => {
      if (kind === "errors") {
        const [tr, tu, spk, rName, txt, span] = item;
        if (rl && rName !== rl) return false;
        if (!q) return true;
        return (
          tr.toLowerCase().includes(q) ||
          String(tu).includes(q) ||
          spk.toLowerCase().includes(q) ||
          rName.toLowerCase().includes(q) ||
          txt.toLowerCase().includes(q) ||
          (span && span.toLowerCase().includes(q))
        );
      } else {
        const [tr, tu, spk, rList, orig, norm] = item;
        if (rl && !rList.includes(rl)) return false;
        if (!q) return true;
        return (
          tr.toLowerCase().includes(q) ||
          String(tu).includes(q) ||
          spk.toLowerCase().includes(q) ||
          rList.some((r) => r.toLowerCase().includes(q)) ||
          orig.toLowerCase().includes(q) ||
          norm.toLowerCase().includes(q)
        );
      }
    });

    count.textContent = `${matched.length.toLocaleString()} of ${items.length.toLocaleString()}`;
    if (!matched.length) {
      panel.innerHTML = '<p class="crumb">No matching occurrences.</p>';
      return;
    }

    const slice = matched.slice(0, limit);
    const body = slice.map((item) => {
      const tr = item[0], tu = item[1], spk = item[2];
      const links = repoUrl
        ? `<span class="conv-links"><a href="${esc(repoUrl)}/eaf/${esc(tr)}.eaf">EAF</a> · <a href="${esc(repoUrl)}/tsv/${esc(tr)}.vert.tsv">TSV</a></span>`
        : "";
      const loc = `<td class="occ-loc"><code>${esc(tr)}</code><small>TU ${esc(tu)} · ${esc(spk)}</small>${links}</td>`;
      if (kind === "errors") {
        const rName = item[3], txt = item[4], span = item[5] || "";
        return `<tr>${loc}<td><span class="tag err"><code>${esc(rName)}</code></span></td><td class="occ-text">${highlightSpan(txt, span)}</td></tr>`;
      }
      const rList = item[3], orig = item[4], norm = item[5];
      const badges = rList.map((r) => `<span class="tag mention"><code>${esc(r)}</code></span>`).join(" ");
      return `<tr>${loc}<td><div class="issue-badges">${badges}</div></td><td><div class="occ-diff"><div class="occ-orig">− ${esc(orig)}</div><div class="occ-norm">+ ${esc(norm)}</div></div></td></tr>`;
    }).join("");

    const head = kind === "errors"
      ? "<tr><th>Location</th><th>Rule</th><th>Text</th></tr>"
      : "<tr><th>Location</th><th>Rules</th><th>Original → Normalized</th></tr>";
    const more = matched.length > limit
      ? `<button type="button" class="issue-more">Show all ${matched.length.toLocaleString()} rows (showing ${limit})</button>`
      : "";
    panel.innerHTML = `<div class="table"><table class="issues-table"><thead>${head}</thead><tbody>${body}</tbody></table></div>${more}`;
    const moreBtn = panel.querySelector(".issue-more");
    if (moreBtn) {
      moreBtn.addEventListener("click", () => {
        limit = matched.length;
        renderDetailTable(panel, kind);
      });
    }
  };

  const setTab = (name) => {
    activeTab = name;
    limit = 200;
    tabs.forEach((t) => t.setAttribute("aria-selected", t.dataset.tab === name ? "true" : "false"));
    Object.entries(panels).forEach(([k, p]) => { p.hidden = k !== name; });
    status.hidden = name !== "summary";
  };

  const update = () => {
    syncBars();
    if (activeTab === "summary") {
      const q = text.value.trim().toLowerCase();
      const st = status.value;
      const rl = rule.value;
      let shown = 0;
      rows.forEach((tr) => {
        const rlist = tr.dataset.rules ? tr.dataset.rules.split(" ") : [];
        const erules = tr.dataset.errRules ? tr.dataset.errRules.split(" ") : [];
        const wrules = tr.dataset.warnRules ? tr.dataset.warnRules.split(" ") : [];
        const slist = tr.dataset.status ? tr.dataset.status.split(" ") : [];
        const matchText = !q || tr.dataset.code.includes(q) || rlist.some((r) => r.toLowerCase().includes(q));
        const matchStatus = !st || slist.includes(st);
        const targetList = activeBarKind === "err" ? erules : activeBarKind === "warn" ? wrules : rlist;
        const matchRule = !rl || targetList.includes(rl);
        const ok = matchText && matchStatus && matchRule;
        tr.hidden = !ok;
        if (ok) shown += 1;
      });
      count.textContent = `${shown} of ${rows.length}`;
      return;
    }
    renderDetailTable(panels[activeTab], activeTab);
  };

  tabs.forEach((t) => {
    t.addEventListener("click", () => {
      setTab(t.dataset.tab);
      update();
    });
  });

  bars.forEach((b) => {
    b.addEventListener("click", () => {
      const target = b.dataset.filterRule;
      const kind = b.classList.contains("err") ? "err" : "warn";
      if (rule.value === target && activeBarKind === kind) {
        rule.value = "";
        activeBarKind = "";
      } else {
        rule.value = target;
        activeBarKind = kind;
        if (detailUrl) {
          if (kind === "err") setTab("errors");
          else if (TEXT_WARN_RULES.has(target)) setTab("norms");
          else setTab("summary");
        }
      }
      update();
      document.getElementById("inspect")?.scrollIntoView({ behavior: "smooth", block: "nearest" });
    });
  });

  root.querySelectorAll(".conv-btn[data-conv]").forEach((btn) => {
    btn.addEventListener("click", () => {
      if (!detailUrl) return;
      text.value = btn.dataset.conv;
      const tr = btn.closest("tr");
      const hasErr = tr?.dataset.errRules?.trim();
      setTab(hasErr ? "errors" : "norms");
      update();
    });
  });

  if (tabsWrap) tabsWrap.hidden = false;
  box.hidden = false;
  if (detailUrl) loadDetails().catch(() => {});
  text.addEventListener("input", () => { limit = 200; update(); });
  status.addEventListener("change", update);
  rule.addEventListener("change", () => {
    activeBarKind = "";
    limit = 200;
    update();
  });
  update();
})();
