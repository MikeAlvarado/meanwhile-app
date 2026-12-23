"""The document around every page."""
import base64, hashlib

from .kit import esc

BASE = "https://mikealvarado.github.io/meanwhile-app"
# The color at the top of each kind of page.
TOPS = {"home": "#FFD9C2", "text": "#A9DCFF"}
# What is still hidden comes up with the script, so without a script everything has to show.
FIRST = 'document.documentElement.classList.add("js")'
# Nothing comes from other sites and nothing is sent anywhere, and the browser makes sure of it.
POLICY = f"default-src 'none'; img-src 'self'; font-src 'self'; style-src 'self' 'unsafe-inline'; connect-src 'self'; script-src 'self' 'sha256-{base64.b64encode(hashlib.sha256(FIRST.encode()).digest()).decode()}'; base-uri 'none'; form-action 'none'"


def page(t, other, up, path, title, body, files, cls):
    here, there = f"{BASE}/{t['root']}{path}", f"{BASE}/{other['root']}{path}"
    english = here if t["lang"] == "en" else there
    description, style, script = esc(t["page"]["description"]), f"{up}assets/{files['css']}", f"{up}assets/{files['js']}"
    links = "".join(f'<link rel="alternate" hreflang="{lang}" href="{to}">' for lang, to in ((t["lang"], here), (other["lang"], there), ("x-default", english)))
    return f"""<!doctype html>
<html lang="{t['lang']}"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="{POLICY}"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(title)}</title><meta name="description" content="{description}"><meta name="apple-itunes-app" content="app-id=6848833998"><meta name="theme-color" content="{TOPS[cls]}"><meta name="color-scheme" content="light">
<link rel="canonical" href="{here}">{links}
<meta property="og:type" content="website"><meta property="og:site_name" content="Meanwhile"><meta property="og:locale" content="{t['locale'].replace('-', '_')}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{description}"><meta property="og:url" content="{here}"><meta property="og:image" content="{BASE}/assets/share-{t['lang']}.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}assets/icon.png"><link rel="apple-touch-icon" href="{up}assets/icon.png"><link rel="preload" href="{up}assets/mona-sans.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{style}"><script>{FIRST}</script><script type="module" src="{script}"></script></head>
<body class="{cls}">{body}</body></html>
"""
