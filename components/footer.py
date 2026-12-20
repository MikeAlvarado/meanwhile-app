"""The end of every page: night, the moon of tonight over the land, and the links."""
from .kit import lines
from .land import land


def footer(t, up, mail, names_apps=False):
    f, home = t["footer"], f"{up}{t['root']}"
    links = [(f"{home}privacy/", f["privacy"]), (f"{home}support/", f["support"]), (f"{home}accessibility/", f["accessibility"]), (f"mailto:{mail}", f["write"])]
    owners = f"<p>{f['owners']}</p>" if names_apps else ""
    return f"""<footer class="end"><div class="sky sky-night"><div class="stars"></div></div><div class="moon" aria-hidden="true"></div>
<div class="wrap"><h2 class="display">{lines(f['title'])}</h2><p class="chip">{t['scene']['soon']}</p>
<nav aria-label="{f['label']}"><ul class="end-links">{"".join(f'<li><a href="{to}">{name}</a></li>' for to, name in links)}</ul></nav>
<div class="end-notes"><p>{f['made']}</p>{owners}</div></div>
<div class="end-land" aria-hidden="true">{land(4)}</div></footer>"""
