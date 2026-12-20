"""The land under the sun: one band of color for each day, with a sea that moves."""
import math

COLORS = ["#9A45E6", "#FF5C7A", "#FF9A3D", "#FFC81F", "#B6E62E", "#3CCF74", "#12C4B4", "#38B6FF", "#1F46F0", "#5041E8"]


def wave(seed, amp, height=110, period=1440, step=120):
    """One period of a smooth wave, drawn twice, so moving it by half never shows a seam."""
    def y(x):
        a = 2 * math.pi * x / period
        return height / 2 - amp * (.62 * math.sin(2 * a + seed) + .28 * math.sin(3 * a + seed * 2.3) + .18 * math.sin(a + seed * .7))

    def lean(x):
        a = 2 * math.pi * x / period
        return -amp * (1.24 * math.cos(2 * a + seed) + .84 * math.cos(3 * a + seed * 2.3) + .18 * math.cos(a + seed * .7)) * 2 * math.pi / period

    third, end, floor = step / 3, period * 2, height + 2
    path = [f"M0,{floor}V{y(0):.1f}C{third:g},{y(0) + lean(0) * third:.1f}"]
    for n, x in enumerate(range(step, end + 1, step)):
        path.append(f"{'S' if n else ' '}{x - third:g},{y(x) - lean(x) * third:.1f} {x},{y(x):.1f}")
    return f'<svg viewBox="0 0 {end} {height}" preserveAspectRatio="none" aria-hidden="true"><path d="{"".join(path)}V{floor}Z"/></svg>'


def land(count, cls=""):
    """The bands, the newest day first."""
    return "".join(
        f'<div class="layer {cls}" style="--k:{k};color:{COLORS[k % len(COLORS)]}"><div class="wave" style="--t:{19 + (k * 7) % 13}s">{wave(.6 + k * 1.7, 34 + (k * 5) % 12)}</div></div>'
        for k in range(count))
