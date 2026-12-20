"""The button that stops everything that moves by itself, and starts it again."""
from .icons import SYMBOL


def motion(t, cls=""):
    return f'<button type="button" class="motion {cls}" data-motion aria-label="{t["page"]["pause"]}"><span class="motion-pause">{SYMBOL["pause"]}</span><span class="motion-resume">{SYMBOL["resume"]}</span></button>'
