"""The sixteen colors to try, and who the app works for. It goes at the end of the accessibility page."""
from .kit import lines

# The name, the color and the ink that reads well on it.
TINTS = [("blue", "#1F46F0", "#FFFFFF"), ("sky", "#38B6FF", "#00253D"), ("teal", "#12C4B4", "#00302C"),
    ("mint", "#7FE7C4", "#00382A"), ("green", "#3CCF74", "#05331A"), ("lime", "#B6E62E", "#263300"),
    ("gold", "#FFC81F", "#3D2C00"), ("orange", "#FF8038", "#3D1500"), ("coral", "#FF7467", "#3D0600"),
    ("red", "#D81F35", "#FFFFFF"), ("pink", "#FF93C9", "#4D0A2C"), ("magenta", "#C8177F", "#FFFFFF"),
    ("purple", "#C9A6FF", "#2A0D5E"), ("indigo", "#5041E8", "#FFFFFF"), ("brown", "#8A4F24", "#FFFFFF"),
    ("slate", "#4E5C70", "#FFFFFF")]


def colors(t):
    c, everyone, first = t["colors"], t["everyone"], "lime"
    buttons = "".join(f'<button type="button" style="--c:{color};--k:{ink}" aria-pressed="{str(name == first).lower()}"><span class="visually-hidden">{c["names"][name]}</span></button>' for name, color, ink in TINTS)
    return f"""<section class="band colors" id="colors" style="--back:#B6E62E;--ink:#263300"><div class="wrap split"><div class="say"><h2 class="display">{lines(c["title"])}</h2><p>{c["text"]}</p><div class="swatches">{buttons}</div><p class="colors-now" aria-live="polite">{c["now"]} <span class="display">{c["names"][first]}</span></p></div>
<div class="everyone"><h2 class="display">{lines(everyone["title"])}</h2><ul>{"".join(f"<li>{name}</li>" for name in everyone["list"])}</ul></div></div></section>"""
