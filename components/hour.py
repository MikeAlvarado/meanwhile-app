"""An hour a day: six opens of ten minutes that fill up."""
from .band import band
from .kit import esc


def hour(t):
    h = t["hour"]
    dots = "<span></span>" * 6
    inside = f'<div class="hour-dots" role="img" aria-label="{esc(h["picture"])}">{dots}</div><p class="hour-count display"><span class="hour-minutes">60</span> {h["used"]}</p>'
    # The circles go between the heading and the words.
    return band("hour", h, back="#FF7467", ink="#3D0600").replace("</h2>", f"</h2>{inside}")
