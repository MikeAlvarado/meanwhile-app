"""Days that melt together, drawn as the app draws them."""
import math

from .icons import CHECK


def chain(marks, step, size):
    """Drops, and a thin neck that leaves each along its edge. k is a day kept, r a day of rest and t today."""
    half = {"k": size / 2, "t": size / 2, "r": size / 6}
    y, out = size / 2, []
    for n, mark in enumerate(marks):
        if mark not in half: continue
        x, r = step * (n + .5), half[mark]
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}"/>')
        if n + 1 < len(marks) and marks[n + 1] in half:
            x2, r2 = x + step, half[marks[n + 1]]
            waist = min(r, r2) * .5
            def end(cx, cr, side):
                h = cr * math.sin(.95)
                edge = cx + side * cr * math.cos(.95)
                return edge, h, edge + side * max(0, h - waist) * math.tan(.95), min(waist, h)
            (a, ah, ac, aw), (b, bh, bc, bw) = end(x, r, 1), end(x2, r2, -1)
            out.append(f'<path d="M{a:.1f},{y - ah:.1f}C{ac:.1f},{y - aw:.1f} {bc:.1f},{y - bw:.1f} {b:.1f},{y - bh:.1f}V{y + bh:.1f}C{bc:.1f},{y + bw:.1f} {ac:.1f},{y + aw:.1f} {a:.1f},{y + ah:.1f}Z"/>')
    return f'<svg viewBox="0 0 {step * len(marks):g} {size:g}" aria-hidden="true">{"".join(out)}</svg>'


def week(letters, marks):
    """Seven days, with a check on each one that was kept."""
    names = "".join(f"<span>{letter}</span>" for letter in letters)
    checks = "".join(f"<span>{CHECK if mark == 'k' else ''}</span>" for mark in marks)
    return f'<div class="week" aria-hidden="true"><div class="week-names">{names}</div><div class="week-days">{chain(marks, 50, 34)}<div class="week-checks">{checks}</div></div></div>'
