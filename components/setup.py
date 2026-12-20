"""Somebody sets a limit on an iPhone, again and again. Without motion it is the form, filled in."""
from .band import band
from .icons import SYMBOL, app_icon
from .motion import motion
from .phone import phone

APPS = ("TikTok", "Instagram", "YouTube")


def setup(t):
    s, p = t["setup"], t["play"]
    icons = lambda names: f'<div class="app-icons">{"".join(app_icon(name) for name in names)}</div>'
    status = f'<p class="status">{SYMBOL["glass"]}{p["limited"]}</p>'
    value = lambda now: f'<span class="form-value"><span>{now}</span>{SYMBOL["picker"]}</span>'
    change = lambda n, before, after: f'<span class="form-value"><span class="form-change"><span class="form-before form-before-{n}">{before}</span><span class="form-after form-after-{n}">{after}</span></span>{SYMBOL["picker"]}</span>'
    chosen = "".join(f'<p style="--j:{j}">{app_icon(name)}{name}</p>' for j, name in enumerate(APPS))
    screen = f"""<div class="setup-take"><p class="phone-title"><span>{p["profiles"]}</span></p><div class="phone-buttons"><span class="phone-button">{SYMBOL["plus"]}</span></div>
<div class="card setup-mine"><p class="card-name display">{s["mine"]}</p>{status}<p>{s["opens"]}</p><p>{s["atMost"]}</p>{icons(APPS)}</div>
<div class="card setup-quiet"><p class="card-name is-medium display">{p["quiet"]}</p>{status}<p>{p["opens"]}</p>{icons(("X", "Reddit"))}</div>
<div class="setup-dim"></div><div class="form"><div class="form-bar"><span>{s["cancel"]}</span><b>{s["form"]}</b><span class="form-save">{s["save"]}</span></div>
<div class="form-apps"><p class="form-apps-title">{s["apps"]}{SYMBOL["plus"]}</p><p class="form-choose">{s["choose"]}</p><div class="form-chosen">{chosen}</div></div>
<div class="form-options"><p>{s["limit"]}<span class="form-switch"></span></p><p>{s["times"]}{change(1, 20, 10)}</p><p>{s["each"]}{value(s["minutes"])}</p><p>{s["most"]}{change(2, s["none"], s["hour"])}</p></div></div></div><div class="finger"></div>"""
    return band("setup", s, show=f'<div class="setup-frame">{phone("setup-phone", screen, s["picture"])}{motion(t, "setup-motion")}</div>', back="#FFC81F", ink="#3D2C00")
