// The thesis figures: which ones a text mentions, small previews, and a panel that stays open beside the page.
import { h } from "./ui.js";

let figures = {};
export const setFigures = (map) => { figures = map; };

// "Figure 5.1", "Figures 5.1 and D.4", "Figures 3.4(a), 4.2"
export function figuresIn(text, known = figures) {
  const found = [];
  for (const [, list] of text.matchAll(/Figures?[\s~]+((?:(?:\d|[A-Z])\.\d+(?:\s*\([a-z]\))?(?:\s*(?:,|and|or|to|–)\s*)*)+)/g)) {
    for (const [number] of list.matchAll(/(?:\d|[A-Z])\.\d+/g)) if (known[number] && !found.includes(number)) found.push(number);
  }
  return found;
}

const image = (n, props) => h("img", { src: `/static/figures/${figures[n].file}`, alt: `Figure ${n}: ${figures[n].title}`, width: figures[n].width, height: figures[n].height, ...props });

export function figureStrip(numbers) {
  if (!numbers.length) return null;
  return h("div", { className: "strip", role: "group", "aria-label": "Figures" }, numbers.map((n) => h("button", { onclick: () => openFigure(n, numbers), title: figures[n].title },
    image(n, { alt: "" }), h("span", {}, `Figure ${n}`))));
}

let dock = null, back = null;

export function closeFigure() {
  if (!dock) return;
  dock.remove();
  dock = null;
  document.body.classList.remove("docked", "docked-wide");
  if (back?.isConnected) back.focus({ preventScroll: true });
}

export function openFigure(number, set = [number]) {
  if (!dock) back = document.activeElement;
  dock?.remove();
  const at = set.indexOf(number), wide = document.body.classList.contains("docked-wide");
  const step = (by) => openFigure(set[(at + by + set.length) % set.length], set);
  const zoom = h("button", { "aria-pressed": String(wide), onclick: () => {
    const now = document.body.classList.toggle("docked-wide");
    zoom.setAttribute("aria-pressed", String(now));
    zoom.textContent = now ? "Beside the page" : "Enlarge";
  } }, wide ? "Beside the page" : "Enlarge");
  const close = h("button", { onclick: closeFigure }, "Close");
  dock = h("aside", { className: "dock", "aria-label": `Figure ${number}`, onkeydown: (e) => {
    if (e.key === "ArrowRight" && set.length > 1) step(1);
    if (e.key === "ArrowLeft" && set.length > 1) step(-1);
  } }, h("div", { className: "row between" }, h("h2", {}, `Figure ${number}`),
    h("div", { className: "row" }, set.length > 1 ? [h("button", { onclick: () => step(-1) }, "Previous"), h("button", { onclick: () => step(1) }, "Next")] : null, zoom, close)),
  h("div", { className: "sheet", tabIndex: 0 }, image(number)));
  document.body.append(dock);
  document.body.classList.add("docked");
  close.focus({ preventScroll: true });
}

document.addEventListener("click", (e) => {
  const link = e.target.closest("[data-figure]");
  if (link) openFigure(link.dataset.figure);
});
document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeFigure(); });
