"""The top of every page: the way home, the pages and the other language."""


def nav(t, other, up, path=""):
    home = f"{up}{t['root']}" or "./"
    return f"""<a class="skip-link" href="#main">{t['page']['skip']}</a>
<header class="nav"><a class="brand" href="{home}"><img src="{up}assets/icon-108.png" width="36" height="36" alt=""><span class="brand-name">Meanwhile</span></a>
<nav class="nav-links" aria-label="{t['nav']['label']}"><a href="{home}privacy/">{t['nav']['privacy']}</a><a href="{home}support/">{t['nav']['support']}</a><a href="{up}{other['root']}{path or ('./' if not up + other['root'] else '')}" lang="{other['lang']}" hreflang="{other['lang']}">{other['name']}</a></nav></header>"""
