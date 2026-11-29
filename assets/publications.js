// filtering of the publication list; without JavaScript the full list is shown
(() => {
  const box = document.querySelector(".filters");
  const text = document.getElementById("pub-text");
  const relation = document.getElementById("pub-relation");
  const count = document.getElementById("pub-count");
  const plain = (s) => s.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase();
  const items = [...document.querySelectorAll("li[data-relation]")];
  const keys = items.map((li) => plain(li.textContent));
  const update = () => {
    const words = plain(text.value).split(/\s+/).filter(Boolean);
    let shown = 0;
    items.forEach((li, i) => {
      const ok = words.every((w) => keys[i].includes(w)) &&
        (!relation.value || li.dataset.relation === relation.value);
      li.hidden = !ok;
      shown += ok;
    });
    for (const s of document.querySelectorAll(".pubs section"))
      s.hidden = !s.querySelector("li:not([hidden])");
    count.textContent = `${shown} of ${items.length}`;
  };
  box.hidden = false;
  text.addEventListener("input", update);
  relation.addEventListener("change", update);
  update();
})();
