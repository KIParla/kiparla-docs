// Filtering, clickable rule bars, inline diffs, and lazy-loaded detail lists for Known issues
(() => {
  const root = document.querySelector(".issues");
  if (!root) return;
  const detailUrl = root.dataset.detailUrl;
  const repoUrl = root.dataset.repoUrl || "";
  const box = root.querySelector(".filters");
  const text = document.getElementById("issue-text");
  const status = document.getElementById("issue-status");
  const rule = document.getElementById("issue-rule");
  const subWrap = document.getElementById("issue-sub-wrap");
  const subCheck = document.getElementById("issue-substantive");
  const count = document.getElementById("issue-count");
  const rows = [...root.querySelectorAll(".issues-table tbody tr")];
  const bars = [...root.querySelectorAll(".issue-bar[data-filter-rule]")];
  const tabs = [...root.querySelectorAll(".issue-tab[data-tab]")];
  const tabsWrap = root.querySelector(".issue-tabs");
  const panels = Object.fromEntries(
    [...root.querySelectorAll(".issue-panel[data-panel]")].map((p) => [p.dataset.panel, p])
  );

  const ROUTINE_RULES = new Set(["META_TAGS", "HASH_UNIT_SPACE", "MULTIPLE_SPACES"]);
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

  const showWs = (s) => esc(s).replace(/ /g, '<i class="diff-ws">␣</i>').replace(/\t/g, '<i class="diff-ws">⇥</i>');

  const inlineDiff = (a, b) => {
    // Tokenize into words vs punctuation/whitespace for fast readable inline LCS,
    // then refine single replaced token pairs down to exact character diffs.
    const tok = (s) => s.match(/[^\s=\[\]()<>°:.,?]+|\s+|./gu) || [];
    const ta = tok(a);
    const tb = tok(b);
    let p = 0;
    while (p < ta.length && p < tb.length && ta[p] === tb[p]) p++;
    let sa = ta.length, sb = tb.length;
    while (sa > p && sb > p && ta[sa - 1] === tb[sb - 1]) { sa--; sb--; }

    const ma = ta.slice(p, sa), mb = tb.slice(p, sb);
    const m = ma.length, n = mb.length;
    const ops = [];
    if (m * n <= 4000) {
      const dp = Array.from({ length: m + 1 }, () => new Uint16Array(n + 1));
      for (let i = m - 1; i >= 0; i--) {
        for (let j = n - 1; j >= 0; j--) {
          dp[i][j] = ma[i] === mb[j] ? 1 + dp[i + 1][j + 1] : Math.max(dp[i + 1][j], dp[i][j + 1]);
        }
      }
      let i = 0, j = 0;
      while (i < m && j < n) {
        if (ma[i] === mb[j]) { ops.push(["eq", ma[i++]]); j++; }
        else if (dp[i + 1][j] >= dp[i][j + 1]) ops.push(["del", ma[i++]]);
        else ops.push(["ins", mb[j++]]);
      }
      while (i < m) ops.push(["del", ma[i++]]);
      while (j < n) ops.push(["ins", mb[j++]]);
    } else {
      if (m) ops.push(["del", ma.join("")]);
      if (n) ops.push(["ins", mb.join("")]);
    }

    // Coalesce adjacent ops of same type and refine 1-to-1 replacements by character
    const out = [esc(ta.slice(0, p).join(""))];
    for (let k = 0; k < ops.length; k++) {
      let [kind, txt] = ops[k];
      while (k + 1 < ops.length && ops[k + 1][0] === kind) txt += ops[++k][1];
      if (kind === "eq") {
        out.push(esc(txt));
        continue;
      }
      if (kind === "del" && k + 1 < ops.length && ops[k + 1][0] === "ins") {
        let insTxt = ops[++k][1];
        while (k + 1 < ops.length && ops[k + 1][0] === "ins") insTxt += ops[++k][1];
        const ca = [...txt], cb = [...insTxt];
        let cp = 0;
        while (cp < ca.length && cp < cb.length && ca[cp] === cb[cp]) cp++;
        let csa = ca.length, csb = cb.length;
        while (csa > cp && csb > cp && ca[csa - 1] === cb[csb - 1]) { csa--; csb--; }
        const dMid = ca.slice(cp, csa).join("");
        const iMid = cb.slice(cp, csb).join("");
        out.push(esc(ca.slice(0, cp).join("")));
        if (dMid) out.push(`<del>${showWs(dMid)}</del>`);
        if (iMid) out.push(`<ins>${showWs(iMid)}</ins>`);
        out.push(esc(ca.slice(csa).join("")));
      } else if (kind === "del") {
        out.push(`<del>${showWs(txt)}</del>`);
      } else {
        out.push(`<ins>${showWs(txt)}</ins>`);
      }
    }
    out.push(esc(ta.slice(sa).join("")));
    return out.join("");
  };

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
    const hideRoutine = kind === "norms" && subCheck?.checked && !ROUTINE_RULES.has(rl) && !q;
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
        if (hideRoutine && rList.every((r) => ROUTINE_RULES.has(r))) return false;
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
      panel.innerHTML = '<p class="crumb">No matching occurrences (try unchecking routine formatting if hidden).</p>';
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
      return `<tr>${loc}<td><div class="issue-badges">${badges}</div></td><td><div class="occ-inline">${inlineDiff(orig, norm)}</div></td></tr>`;
    }).join("");

    const head = kind === "errors"
      ? "<tr><th>Location</th><th>Rule</th><th>Text</th></tr>"
      : "<tr><th>Location</th><th>Rules</th><th>Change (inline diff)</th></tr>";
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
    if (subWrap) subWrap.hidden = name !== "norms";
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
  subCheck?.addEventListener("change", () => { limit = 200; update(); });
  rule.addEventListener("change", () => {
    activeBarKind = "";
    limit = 200;
    update();
  });
  update();
})();
