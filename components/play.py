"""The app on an iPhone, in pieces that only move and fade. Three attributes say it all: focus, face and open."""
from .band import band
from .icons import SYMBOL, app_icon
from .land import land
from .phone import phone
from .sky import sky
from .week import week


def play(t):
    p, acts = t["play"], t["play"]["acts"]
    icons = lambda *names: f'<div class="app-icons">{"".join(app_icon(name) for name in names)}</div>'
    work, evening = icons("YouTube", "X", "Reddit"), icons("TikTok", "Instagram")
    status = lambda symbol, word: f'<p class="status">{SYMBOL[symbol]}{word}</p>'
    dots = lambda count: '<span class="dots">' + "".join(f'<span class="dot{" is-on" if n < count else ""}"></span>' for n in range(3)) + "</span>"
    row = lambda name, value, count: f'<p class="app-row">{app_icon(name)}{name}<span class="app-row-value">{value}</span>{dots(count)}</p>'
    linked = lambda words: f'<div class="card-all"><p>{SYMBOL["link"]}{words}</p>{work}</div>'
    tab = lambda symbol, word: f'<span class="phone-tab">{SYMBOL[symbol]}{word}</span>'
    screen = f"""{sky()}<div class="phone-sun"><div class="phone-sun-text"><span class="display">12</span><span class="phone-sun-name">{t["scene"]["days"]}</span></div></div>
<div class="phone-land">{land(12)}<p class="phone-land-note" style="--k:5">{p["sevenDays"]}</p><p class="phone-land-note" style="--k:11">{p["began"]}</p></div>
<div class="sheet sheet-low"><div class="sheet-cover"></div><div class="sheet-free"><p class="card-name display">{p["none"]}</p></div><div class="sheet-busy"><p class="card-name display">{p["work"]}</p>{status("lock", p["blocked"])}{linked(p["started"])}<div class="card-now"><p>{p["ends"]}</p><span class="phone-action">{p["endBlock"]}</span>{work}</div></div></div>
<div class="card card-quiet"><p class="card-name is-medium display">{p["quiet"]}</p>{status("glass", p["limited"])}<div class="card-all"><p>{p["opens"]}</p>{evening}</div><div class="card-now">{row("TikTok", p["of"].format(a=2, b=3), 2)}{row("Instagram", p["back"], 0)}</div></div>
<div class="card card-idle"><p class="card-name is-small display">{p["work"]}</p>{status("unlock", p["open"])}{linked(p["linked"])}</div>
<div class="sheet sheet-high">{week(t["days"]["week"], "kkkkkkt")}</div><p class="phone-title"><span class="phone-title-today">{p["today"]}</span><span class="phone-title-profiles">{p["profiles"]}</span></p>
<div class="phone-buttons"><span class="phone-button">{SYMBOL["plus"]}</span><span class="phone-button phone-settings">{SYMBOL["gear"]}</span></div>
<div class="phone-tabs"><div class="phone-tabs-mark"></div>{tab("sun", p["today"])}{tab("stack", p["profiles"])}{tab("month", p["history"])}</div><div class="phone-close">{SYMBOL["cross"]}</div>"""
    button = lambda act, symbol, word: f'<button type="button" data-act="{act}">{SYMBOL[symbol]}<span>{word}</span></button>'
    buttons = f'<div class="acts">{button("focus", "lock", acts["focus"])}{button("sun", "sun", acts["sun"])}{button("face", "stack", acts["profiles"])}</div>'
    frame = phone("play-phone", screen, p["picture"]).replace('role="img"', 'id="play-phone" data-focus="off" data-face="today" data-open="no" role="img"')
    return band("play", p, show=frame, more=buttons, before='<div class="play-blue"></div>', data=' data-focus="off"')
