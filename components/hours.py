"""The hours of a block: a dial of 24 hours with two locks to drag, as in the form of the app."""
import math

from .band import band
from .icons import SYMBOL

MIDDLE = 165


def at(minute, radius):
    turn = minute / 720 * math.pi
    return MIDDLE + radius * math.sin(turn), MIDDLE - radius * math.cos(turn)


def dial(h):
    ticks = "".join("M{:.1f},{:.1f}L{:.1f},{:.1f}".format(*at(q * 15, 106), *at(q * 15, 100 if q % 4 == 0 else 104)) for q in range(96))
    names = "".join('<text x="{:.1f}" y="{:.1f}"{}>{}</text>'.format(at(n * 60, 84)[0], at(n * 60, 84)[1] + 5, ' class="is-quarter"' if n % 6 == 0 else "", n % 12 or 12) for n in range(0, 24, 2))
    lock = lambda end, symbol: f'<g class="lock" data-end="{end}" tabindex="0" role="slider" aria-label="{h[end + "Label"]}" aria-valuemin="0" aria-valuemax="1435" aria-valuenow="0"><circle r="26"/>{SYMBOL[symbol].replace("<svg", '<svg x="-11" y="-11" width="22" height="22"')}</g>'
    end = lambda name: f'<p><span class="dial-end">{h[name]}</span><span class="dial-hour display" data-hour="{name}"></span></p>'
    return f"""<div class="dial" id="dial"><div class="dial-ends">{end("from")}{end("to")}</div>
<svg class="dial-face" viewBox="0 0 330 330"><circle class="dial-ring" cx="165" cy="165" r="139"/><circle class="dial-arc" cx="165" cy="165" r="139" pathLength="1440"/><path class="dial-stripes"/><circle class="dial-plate" cx="165" cy="165" r="113"/><path class="dial-ticks" d="{ticks}"/><g class="dial-names">{names}</g>
<path class="dial-moon" d="M171 96a12 12 0 1 1-10-19 9.5 9.5 0 0 0 10 19Z" transform="translate(0 18)"/><circle class="dial-sun" cx="165" cy="224" r="8"/>{lock("from", "lock")}{lock("to", "unlock")}</svg>
<p class="dial-length display"></p><p class="dial-sentence"></p></div>"""


def hours(t):
    return band("hours", t["hours"], show=dial(t["hours"]), back="#0E1136", ink="#F4EFDC", before='<div class="stars"></div>')
