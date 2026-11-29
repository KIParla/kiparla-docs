// Progressive enhancements. Without JavaScript every view stays readable.

// examples: turn the stacked formats into tabs
for (const tabs of document.querySelectorAll(".tabs")) {
  const panes = [...tabs.querySelectorAll(":scope > .pane")];
  const bar = document.createElement("div");
  bar.className = "tabbar";
  bar.setAttribute("role", "tablist");
  const select = (i) => panes.forEach((pane, j) => {
    pane.hidden = i !== j;
    bar.children[j].setAttribute("aria-selected", i === j);
  });
  panes.forEach((pane, i) => {
    const button = document.createElement("button");
    button.type = "button";
    button.setAttribute("role", "tab");
    button.textContent = pane.querySelector(".pane-title").textContent;
    button.addEventListener("click", () => select(i));
    bar.append(button);
    pane.setAttribute("role", "tabpanel");
  });
  tabs.prepend(bar);
  tabs.classList.add("ready");
  select(0);
}

// balance charts: download the chart as shown (current measure) as SVG or PNG.
// The image stands on its own: title, scope, unit, legend with values, source, licence.
const NS = "http://www.w3.org/2000/svg";
const MEASURE = { conversation: { count: "conversations", time: "recorded hours", tokens: "linguistic tokens" },
  speaker: { count: "speakers", time: "speaking time", tokens: "tokens produced" } };

function element(name, attributes, text) {
  const node = document.createElementNS(NS, name);
  for (const [key, value] of Object.entries(attributes)) node.setAttribute(key, value);
  if (text !== undefined) node.textContent = text;
  return node;
}

// break a long line on spaces
function wrap(text, size) {
  const lines = [""];
  for (const word of text.split(" ")) {
    const line = lines[lines.length - 1];
    if (line && (line + " " + word).length > size) lines.push(word);
    else lines[lines.length - 1] = line ? line + " " + word : word;
  }
  return lines;
}

function chartImage(card) {
  const balance = card.closest(".balance");
  const view = [...card.querySelectorAll(".view")].find((v) => getComputedStyle(v).display !== "none");
  const title = card.querySelector("figcaption").textContent;
  const kind = card.dataset.kind;
  const rows = [...view.querySelectorAll(".legend li")];
  // absolute values come from the table, which also has the empty categories
  const column = ["count", "time", "tokens"].indexOf(view.dataset.measure) + 1;
  const values = [...card.querySelectorAll("tbody tr")].map((tr) => tr.children[column].textContent);
  const source = wrap(`KIParla documentation · ${balance.dataset.source} · CC BY-NC-SA 4.0`, 100);
  const width = 640;
  const bottom = Math.max(300, 108 + rows.length * 26);
  const height = bottom + source.length * 15 + 16;
  const svg = element("svg", { xmlns: NS, width, height, viewBox: `0 0 ${width} ${height}`,
    "font-family": "system-ui, -apple-system, 'Segoe UI', Arial, sans-serif" });
  svg.append(element("rect", { width, height, fill: "#ffffff" }));
  svg.append(element("rect", { width, height: 4, fill: "#dd3333" }));
  svg.append(element("text", { x: 24, y: 38, "font-size": 20, "font-weight": 700, fill: "#16191d" }, title));
  svg.append(element("text", { x: 24, y: 60, "font-size": 13, fill: "#6b747e" },
    `${balance.dataset.scope} · share by ${MEASURE[kind][view.dataset.measure]}`));
  const ring = element("g", { transform: "translate(24 86) scale(1.65)" });
  for (const circle of view.querySelectorAll("circle")) ring.append(circle.cloneNode(true));
  for (const [selector, y, size, weight, fill] of [[".total", 60, 17, 700, "#16191d"], [".unit", 73, 9, 400, "#6b747e"]])
    ring.append(element("text", { x: 60, y, "text-anchor": "middle", "font-size": size, "font-weight": weight, fill },
      view.querySelector(selector).textContent));
  svg.append(ring);
  rows.forEach((row, i) => {
    const y = 108 + i * 26;
    svg.append(element("rect", { x: 256, y: y - 11, width: 12, height: 12, rx: 2,
      fill: row.querySelector("i").style.backgroundColor }));
    svg.append(element("text", { x: 276, y, "font-size": 13, fill: "#333a42" }, row.querySelector("span").textContent));
    svg.append(element("text", { x: width - 24, y, "text-anchor": "end", "font-size": 13, "font-weight": 600,
      fill: "#16191d" }, values[i].replace(/\s*\((.*)\)$/, "  ·  $1")));
    svg.lastChild.setAttribute("style", "white-space: pre");
  });
  source.forEach((line, i) => svg.append(element("text", { x: 24, y: bottom + 8 + i * 15, "font-size": 10.5,
    fill: "#6b747e" }, line)));
  const slug = (s) => s.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
  return { markup: new XMLSerializer().serializeToString(svg), width, height,
    name: `kiparla_${slug(balance.dataset.scope)}_${slug(title)}_${view.dataset.measure}` };
}

function save(blob, name) {
  const link = document.createElement("a");
  link.href = URL.createObjectURL(blob);
  link.download = name;
  document.body.append(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(link.href), 1000);
}

function toPng({ markup, width, height }, scale = 3) {
  return new Promise((resolve, reject) => {
    const image = new Image();
    const url = URL.createObjectURL(new Blob([markup], { type: "image/svg+xml" }));
    image.onload = () => {
      const canvas = document.createElement("canvas");
      canvas.width = width * scale;
      canvas.height = height * scale;
      canvas.getContext("2d").drawImage(image, 0, 0, canvas.width, canvas.height);
      URL.revokeObjectURL(url);
      canvas.toBlob((blob) => (blob ? resolve(blob) : reject(new Error("PNG export failed"))), "image/png");
    };
    image.onerror = reject;
    image.src = url;
  });
}

for (const card of document.querySelectorAll(".donut")) {
  const bar = document.createElement("div");
  bar.className = "export";
  bar.append("Download ");
  for (const format of ["SVG", "PNG"]) {
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = format;
    button.setAttribute("aria-label", `Download “${card.querySelector("figcaption").textContent}” as ${format}`);
    button.addEventListener("click", async () => {
      const chart = chartImage(card);
      if (format === "SVG") save(new Blob([chart.markup], { type: "image/svg+xml" }), `${chart.name}.svg`);
      else save(await toPng(chart), `${chart.name}.png`);
    });
    bar.append(button);
  }
  card.append(bar);
}

// citations: a button that copies the BibTeX entry
for (const box of document.querySelectorAll(".bibtex")) {
  const code = box.querySelector("code");
  const button = document.createElement("button");
  button.type = "button";
  button.className = "copy";
  button.textContent = "Copy";
  button.setAttribute("aria-live", "polite");
  button.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(code.textContent + "\n");
      button.textContent = "Copied";
    } catch {
      // no clipboard access: leave the entry selected, ready for Cmd/Ctrl+C
      getSelection().selectAllChildren(code);
      button.textContent = "Selected: copy it with the keyboard";
    }
    setTimeout(() => (button.textContent = "Copy"), 2500);
  });
  box.querySelector("pre").before(button);
}
