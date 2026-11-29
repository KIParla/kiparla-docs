// Filtering for module Known issues pages (bars + search/status/rule dropdowns)
(() => {
  const root = document.querySelector(".issues");
  if (!root) return;
  const box = root.querySelector(".filters");
  const text = document.getElementById("issue-text");
  const status = document.getElementById("issue-status");
  const rule = document.getElementById("issue-rule");
  const count = document.getElementById("issue-count");
  const rows = [...root.querySelectorAll(".issues-table tbody tr")];
  const bars = [...root.querySelectorAll(".issue-bar[data-filter-rule]")];
  let activeBarKind = "";

  const syncBars = () => {
    const active = rule.value;
    bars.forEach((b) => {
      const kind = b.classList.contains("err") ? "err" : "warn";
      const on = b.dataset.filterRule === active && (!activeBarKind || activeBarKind === kind);
      b.setAttribute("aria-pressed", on ? "true" : "false");
    });
  };

  const update = () => {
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
    syncBars();
  };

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
      }
      update();
      document.getElementById("conversations")?.scrollIntoView({ behavior: "smooth", block: "nearest" });
    });
  });

  box.hidden = false;
  text.addEventListener("input", update);
  status.addEventListener("change", update);
  rule.addEventListener("change", () => {
    activeBarKind = "";
    update();
  });
  update();
})();
