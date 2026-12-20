"""An iPhone to try: it opens an app, and the app asks before it opens. The script only puts words in these screens."""
from .band import band
from .icons import SYMBOL, app_icon
from .kit import esc
from .land import land


def ask(t):
    a = t["ask"]
    tray = "".join(f'<button type="button" data-app="{name}">{app_icon(name)}{name}</button>' for name in a["apps"])
    show = f"""<div class="phone ask-phone" id="ask-phone" role="group" aria-label="{esc(a["label"])}" tabindex="-1"><div class="ask-screen ask-home">{land(4)}<div class="ask-tray">{tray}</div></div></div>
<template id="ask-shield"><div class="ask-screen ask-shield">{SYMBOL["glass"]}<p class="ask-title"></p><p class="ask-text"></p><div class="ask-buttons"><button type="button" class="is-main"></button><button type="button"></button></div></div></template>
<template id="ask-app"><div class="ask-screen ask-app">{app_icon(a["apps"][0])}<p class="ask-title"></p><p class="ask-text">{a["fast"]}</p><div class="ask-time" aria-hidden="true"><div class="ask-time-left"></div></div><p class="ask-minutes" aria-hidden="true"></p><button type="button"></button></div></template>"""
    return band("ask", a, show=show, back="#12C4B4", ink="#00302C", more=f'<p class="ask-step" aria-live="polite">{a["steps"]["home"]}</p>')
