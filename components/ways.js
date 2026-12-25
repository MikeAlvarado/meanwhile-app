// Where the three cards do not fit next to each other, the arrow keys move the row.
import { $ } from "./page.js";

const row = $(".ways-row");
if (row) new ResizeObserver(() => { row.scrollWidth > row.clientWidth + 1 ? row.setAttribute("tabindex", "0") : row.removeAttribute("tabindex"); }).observe(row);
