"""The first screen. It stays in place while seven days go by with the scroll."""
from .icons import SYMBOL
from .kit import flat
from .land import land
from .sky import sky


def scene(t):
    s = t["scene"]
    captions = "".join(f'<li class="caption caption-{n} on-scroll"><h2 class="display">{c["title"].replace(chr(10), "<br>")}</h2><p>{c["text"]}</p></li>' for n, c in enumerate(s["captions"], 1))
    count = lambda number, name: f'<p class="orb-text orb-days on-scroll"><span class="display orb-number">{number}</span><span class="orb-name">{name}</span></p>'
    return f"""<section class="scene" id="top"><div class="stage">{sky("on-scroll", whole=True)}
<div class="orb orb-sun on-scroll" aria-hidden="true"><p class="orb-text orb-first display on-scroll">{s["begins"].replace(chr(10), "<br>")}</p>{count(1, s["day"])}</div>
<div class="orb orb-moon on-scroll" aria-hidden="true"><div class="moon"></div>{count(7, s["days"])}</div>
<div class="land" aria-hidden="true">{land(7, "on-scroll")}</div>
<div class="hero wrap on-scroll"><h1 class="display" aria-label="{flat(s["headline"])}"><span class="hero-line" aria-hidden="true">{s["headline"].replace(chr(10), "<br>")}</span></h1><p class="hero-lead">{s["lead"]}</p><p class="chip">{s["soon"]}</p></div>
<ol class="captions wrap">{captions}</ol><a class="cue on-scroll" href="#setup" aria-label="{s["scroll"]}">{SYMBOL["arrow"]}</a></div></section>"""
