"""Builds the website into docs/, which GitHub Pages serves. Usage: python3 build.py <folder of the app>"""
import html, json, math, pathlib, re, sys

APP, OUT = pathlib.Path(sys.argv[1]), pathlib.Path(__file__).parent / "docs"


def stamp(name):
    """A file of the site with a mark of its contents, so that a browser never pairs a new page with an old copy."""
    import hashlib
    return f"{name}?v={hashlib.sha256((OUT / 'assets' / name).read_bytes()).hexdigest()[:8]}"
BASE = "https://mikealvarado.github.io/meanwhile-app"
MAIL = "miguel_l06@hotmail.com"

TINTS = [("blue", "#1F46F0", "#FFFFFF", "Blue", "Azul"), ("sky", "#38B6FF", "#00253D", "Sky", "Celeste"), ("teal", "#12C4B4", "#00302C", "Teal", "Verde azulado"),
    ("mint", "#7FE7C4", "#00382A", "Mint", "Menta"), ("green", "#3CCF74", "#05331A", "Green", "Verde"), ("lime", "#B6E62E", "#263300", "Lime", "Lima"),
    ("gold", "#FFC81F", "#3D2C00", "Gold", "Dorado"), ("orange", "#FF8038", "#3D1500", "Orange", "Naranja"), ("coral", "#FF7467", "#3D0600", "Coral", "Coral"),
    ("red", "#D81F35", "#FFFFFF", "Red", "Rojo"), ("pink", "#FF93C9", "#4D0A2C", "Pink", "Rosa"), ("magenta", "#C8177F", "#FFFFFF", "Magenta", "Magenta"),
    ("purple", "#C9A6FF", "#2A0D5E", "Purple", "Morado"), ("indigo", "#5041E8", "#FFFFFF", "Indigo", "Índigo"), ("brown", "#8A4F24", "#FFFFFF", "Brown", "Café"),
    ("slate", "#4E5C70", "#FFFFFF", "Slate", "Pizarra")]

T = {
 "en": dict(lang="en", other="es", otherName="Español", root="", up="", title="Meanwhile: Focus Blocker", tag="Your apps can wait.",
  desc="Block the apps you choose while a Focus is on, and open them only a few times the rest of the day. For iPhone. No account, no ads, no connection.",
  hero="Your apps<br>can wait.", names=["TikTok", "Instagram", "X", "YouTube", "Reddit"], waits="can wait.", lead="Block them while a Focus is on. The rest of the day, open them only as many times as you decide.", soon="Coming soon to the App Store",
  skip="Skip to content", menu=("Privacy", "Support"), drag="Scroll",
  set="Pick an app.<br>Set a limit.", setP="How many times a day, and how long each time. That is all there is to it.",
  try_="Think before<br>you open.", tryP="A blocked app does not just say no. It asks. Try it: open an app on this iPhone.",
  trySteps=dict(home="Tap an app to open it.", ask="First it tells you which open this would be. The easy button is the one that leaves.",
    sure="Want in? It asks once more, and the buttons trade places. Tapping without looking takes you out.", open="You are in. When the time is up it closes by itself.",
    left="You left, and it did not cost you an open.", up="That was the daily maximum. Now there is only OK, until tomorrow."),
  focus="Blocked while<br>you focus.", focusP="Link it once to a Focus such as Work. Your apps close when it turns on and open when it ends. There is no way in.",
  day="An hour a day.<br>Then it is closed.", dayP="Set a daily maximum and the app stays shut until tomorrow. Too strict? Allow a minute more, as many times as you choose, for that limit only.",
  hour=("10 min", "of 60 minutes used"), closed="Blocked by your daily limit",
  hist="See where<br>the time goes.", histP="Your opens, your time in each app and your time per open, day by day. No scores, no streaks.",
  color="Every limit<br>has its color.", colorP="Sixteen of them. Or none at all, with Graphite.", colorNow="This one is",
  all="For everyone.", allP=["VoiceOver", "Voice Control", "Larger Text", "Dark Interface", "Differentiate Without Color", "Sufficient Contrast", "Reduced Motion"],
  priv="Nothing leaves<br>your iPhone.", privP="No account, no ads and no connection to the internet. Meanwhile never learns which apps you chose.",
  end="Meanwhile,<br>live a little.", foot=("Privacy policy", "Support", "Accessibility", "Write to us"), made="Made for iPhone and iPhone Duo.", owners="Meanwhile has nothing to do with the apps named here. Their names belong to their owners.",
  d=dict(work="Work", app=["TikTok", "Instagram", "X"], use="Use open {n} of 20?", opened="Opened {k} times today. The last time was {m}.", before="25 minutes ago", now="a moment ago", notNow="Not now", want="I want to open it",
    one="This is one of your 20", cost="{l} will be left. It closes in 10 minutes.", go="Open for 10 minutes", isOpen="{a} is open", mins="10 minutes go by in a few seconds here.", up="Blocked by your daily limit",
    upP="You used 1 hour today. Back tomorrow.", ok="OK", again="Start again"),
  alt=dict(set="The screen that sets a limit: three apps, 20 times a day, 10 minutes each time, 1 hour a day at most.", focus="Today in Meanwhile: Work is blocked until the Focus ends, and below it an evening limit.", hist="History in Meanwhile, with opens and time for each day.")),
 "es": dict(lang="es", other="en", otherName="English", root="es/", up="../", title="Meanwhile: Bloquea apps", tag="Tus apps pueden esperar.",
  desc="Bloquea las apps que elijas mientras un Enfoque está activado y ábrelas solo unas cuantas veces el resto del día. Para iPhone. Sin cuenta, sin anuncios y sin conexión.",
  hero="Tus apps<br>pueden esperar.", names=["TikTok", "Instagram", "X", "YouTube", "Reddit"], waits="puede esperar.", lead="Bloquéalas mientras un Enfoque está activado. El resto del día, ábrelas solo las veces que tú decidas.", soon="Muy pronto en la App Store",
  skip="Ir al contenido", menu=("Privacidad", "Soporte"), drag="Desliza",
  set="Elige una app.<br>Pon un límite.", setP="Cuántas veces al día y cuánto tiempo cada vez. Eso es todo.",
  try_="Piensa antes<br>de abrir.", tryP="Una app bloqueada no solo dice que no. Te pregunta. Pruébalo: abre una app en este iPhone.",
  trySteps=dict(home="Toca una app para abrirla.", ask="Primero te dice cuál de tus veces sería. El botón fácil es el que te saca.",
    sure="¿Quieres entrar? Te pregunta una vez más y los botones cambian de lugar. Si tocas sin ver, sales.", open="Ya entraste. Cuando se acaba el tiempo, se cierra sola.",
    left="Saliste, y no gastaste ninguna vez.", up="Ese era el máximo del día. Ahora solo hay OK, hasta mañana."),
  focus="Bloqueadas<br>mientras te enfocas.", focusP="Vincúlalas una vez a un Enfoque, como Trabajo. Se cierran cuando se activa y se abren cuando termina. No hay forma de entrar.",
  day="Una hora al día.<br>Después, se cierra.", dayP="Pon un máximo al día y la app se queda cerrada hasta mañana. ¿Muy estricto? Permite un minuto más, las veces que tú elijas y solo en ese límite.",
  hour=("10 min", "de 60 minutos usados"), closed="Bloqueado por tu límite diario",
  hist="Mira a dónde<br>se va el tiempo.", histP="Tus aperturas, tu tiempo en cada app y tu tiempo por apertura, día por día. Sin puntajes ni rachas.",
  color="Cada límite<br>tiene su color.", colorP="Son dieciséis. O ninguno, con Grafito.", colorNow="Este es",
  all="Para todas<br>las personas.", allP=["VoiceOver", "Control por voz", "Texto más grande", "Interfaz oscura", "Diferenciar sin color", "Contraste suficiente", "Movimiento reducido"],
  priv="Nada sale<br>de tu iPhone.", privP="Sin cuenta, sin anuncios y sin conexión a internet. Meanwhile nunca sabe qué apps elegiste.",
  end="Mientras tanto,<br>vive un poco.", foot=("Política de privacidad", "Soporte", "Accesibilidad", "Escríbenos"), made="Hecha para iPhone y iPhone Duo.", owners="Meanwhile no tiene relación con las apps que se nombran aquí. Sus nombres son de sus dueños.",
  d=dict(work="Trabajo", app=["TikTok", "Instagram", "X"], use="¿Usar la {n} de 20?", opened="Hoy la has abierto {k} veces. La última fue {m}.", before="hace 25 minutos", now="hace un momento", notNow="Ahora no", want="Quiero abrirla",
    one="Esta es una de tus 20", cost="Después te quedarán {l}. Se cierra en 10 minutos.", go="Abrir por 10 minutos", isOpen="{a} está abierta", mins="Aquí 10 minutos pasan en unos segundos.", up="Bloqueado por tu límite diario",
    upP="Ya usaste 1 hora hoy. Vuelve mañana.", ok="OK", again="Empezar de nuevo"),
  alt=dict(set="La pantalla para poner un límite: tres apps, 20 veces al día, 10 minutos cada vez y 1 hora al día como máximo.", focus="Hoy en Meanwhile: Trabajo está bloqueado hasta que termine el Enfoque, y debajo hay un límite de noche.", hist="Historial en Meanwhile, con aperturas y tiempo de cada día.")),
}


def wave(seed, amp, height=140, period=1440):
    """One period of a smooth wave, drawn twice, so moving it by half never shows a seam."""
    def y(x):
        a = 2 * math.pi * x / period
        return height * .5 - amp * (.62 * math.sin(2 * a + seed) + .28 * math.sin(3 * a + seed * 2.3) + .18 * math.sin(a + seed * .7))
    pts = " ".join(f"L{x},{y(x):.1f}" for x in range(0, period * 2 + 1, 24))
    return f'<svg viewBox="0 0 {period * 2} {height}" preserveAspectRatio="none" aria-hidden="true"><path d="M0,{height + 2} {pts} L{period * 2},{height + 2}Z"/></svg>'


def edge(color, under=None, seed=1.0):
    """The top of a band: one wave of its color, and a lighter one behind it. All of them go the same way."""
    back = f'<div class="w slow" style="color:{under}">{wave(seed + 1.9, 46)}</div>' if under else ""
    return f'<div class="edge">{back}<div class="w" style="color:{color}">{wave(seed, 40)}</div></div>'


def lines(text):
    """A heading whose lines come up one after another."""
    return " ".join(f'<span class="ln"><span style="--n:{i}">{part}</span></span>' for i, part in enumerate(text.split("<br>")))


def phone(image, alt, cls=""):
    return f'<figure class="phone {cls}"><img src="{{up}}assets/{image}.webp" width="603" height="1311" alt="{html.escape(alt)}" loading="lazy"></figure>'


def head(t, title, desc, path, depth):
    other = T[t["other"]]
    here, there = f"{BASE}/{t['root']}{path}", f"{BASE}/{other['root']}{path}"
    en, es = (here, there) if t["lang"] == "en" else (there, here)
    return f"""<!doctype html><html lang="{t['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><meta name="theme-color" content="#2A1A8C">
<link rel="canonical" href="{here}"><link rel="alternate" hreflang="en" href="{en}"><link rel="alternate" hreflang="es" href="{es}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:image" content="{BASE}/assets/og-{t['lang']}.png"><meta property="og:url" content="{here}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{depth}assets/icon.png"><link rel="apple-touch-icon" href="{depth}assets/icon.png"><link rel="stylesheet" href="{depth}assets/{stamp('site.css')}"></head>"""


def nav(t, depth, path):
    other = T[t["other"]]
    home = f"{depth}{t['root']}" or "./"
    return f"""<a class="skip" href="#main">{t['skip']}</a><header class="nav"><a class="brand" href="{home}"><img src="{depth}assets/icon.png" width="36" height="36" alt="">Meanwhile</a>
<nav><a href="{home}privacy/">{t['menu'][0]}</a><a href="{home}support/">{t['menu'][1]}</a><a href="{depth}{other['root']}{path}" lang="{other['lang']}" hreflang="{other['lang']}">{t['otherName']}</a></nav></header>"""


def footer(t, depth, names_apps=False):
    note = f"<small>{t['owners']}</small>" if names_apps else ""
    home = f"{depth}{t['root']}"
    a = t["foot"]
    return f"""<footer class="end" style="--s:#2A1A8C;--i:#fff">{edge('#2A1A8C', '#7A3BE8', 4.1)}<div class="in"><h2 class="wide">{lines(t['end'])}</h2><p class="pill">{t['soon']}</p>
<ul><li><a href="{home}privacy/">{a[0]}</a></li><li><a href="{home}support/">{a[1]}</a></li><li><a href="{home}accessibility/">{a[2]}</a></li><li><a href="mailto:{MAIL}">{a[3]}</a></li></ul><small>{t['made']}</small>{note}</div>
<div class="shore" aria-hidden="true"><i></i><div class="w a">{wave(1.1, 44)}</div><div class="w b">{wave(2.6, 50)}</div><div class="w c">{wave(4.0, 42)}</div></div></footer>"""


def landing(t):
    l = t["lang"]
    P = lambda i, a, c="": phone(f"{i}-{l}", a, c).replace("{up}", t["up"])
    sw = "".join(f'<button type="button" style="--c:{s};--k:{i};--j:{j}" data-n="{html.escape(es if l == "es" else en)}" aria-pressed="{str(n == "lime").lower()}"><span class="sr">{html.escape(es if l == "es" else en)}</span></button>' for j, (n, s, i, en, es) in enumerate(TINTS))
    arrow = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v15m0 0-6-6m6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    body = f"""<body><script>document.documentElement.classList.add("js")</script><div class="prog" aria-hidden="true"></div>{nav(t, t['up'], '')}<main id="main">
<section class="hero"><div class="in"><h1 class="wide" aria-label="{t['hero'].replace('<br>', ' ')}" data-names='{json.dumps(t['names'])}' data-waits="{t['waits']}"><span aria-hidden="true">{t['hero']}</span></h1><p class="lead">{t['lead']}</p><p class="pill">{t['soon']}</p></div><a class="cue" href="#set" aria-label="{t['drag']}"><span>{arrow}</span></a>
<div class="sea" aria-hidden="true"><div class="sun"></div><div class="w a">{wave(.4, 44)}</div><div class="w b">{wave(1.7, 50)}</div><div class="w c">{wave(2.9, 46)}</div><div class="w d">{wave(4.4, 42)}</div></div></section>
<section class="band left" id="set" style="--s:#FFC81F;--i:#3D2C00"><div class="in"><div class="say"><h2 class="wide">{lines(t['set'])}</h2><p>{t['setP']}</p></div>{P('limit', t['alt']['set'])}</div></section>
<section class="band try" style="--s:#12C4B4;--i:#00302C">{edge('#12C4B4', '#7FE7C4', .8)}<div class="in"><div class="say"><h2 class="wide">{lines(t['try_'])}</h2><p>{t['tryP']}</p><p class="step" aria-live="polite"></p></div>
<div class="phone demo" id="demo"></div></div></section>
<section class="band left" style="--s:#1F46F0;--i:#fff">{edge('#1F46F0', '#38B6FF', 2.2)}<div class="in"><div class="say"><h2 class="wide">{lines(t['focus'])}</h2><p>{t['focusP']}</p></div>{P('today', t['alt']['focus'])}</div></section>
<section class="band day" style="--s:#FF7467;--i:#3D0600">{edge('#FF7467', '#FF93C9', 3.4)}<div class="in"><h2 class="wide">{lines(t['day'])}</h2><div class="hour" role="img" aria-label="60 / 60 min"><i></i><i></i><i></i><i></i><i></i><i></i></div><p class="count wide"><b>0</b> <span>{t['hour'][1]}</span></p><p>{t['dayP']}</p></div></section>
<section class="band left" style="--s:#C9A6FF;--i:#2A0D5E">{edge('#C9A6FF', '#7A3BE8', 1.2)}<div class="in"><div class="say"><h2 class="wide">{lines(t['hist'])}</h2><p>{t['histP']}</p></div>{P('history', t['alt']['hist'])}</div></section>
<section class="band color" id="color" style="--s:#B6E62E;--i:#263300"><div class="edge"><div class="w slow dim">{wave(2.7, 46)}</div><div class="w">{wave(.9, 40)}</div></div><div class="in"><div><h2 class="wide">{lines(t['color'])}</h2><p>{t['colorP']}</p><div class="sw">{sw}</div><p class="now">{t['colorNow']} <b class="wide" aria-live="polite">{'Lima' if l == 'es' else 'Lime'}</b></p></div>
<div class="all"><h2 class="wide">{lines(t['all'])}</h2><ul>{''.join(f'<li style="--j:{j}">{x}</li>' for j, x in enumerate(t['allP']))}</ul></div></div></section>
<section class="band priv" style="--s:#7FE7C4;--i:#00382A">{edge('#7FE7C4', '#3CCF74', .2)}<div class="in"><h2 class="wide">{lines(t['priv'])}</h2><p>{t['privP']}</p></div></section>
</main>{footer(t, t['up'], True)}<script id="words" type="application/json">{json.dumps(dict(t['d'], steps=t['trySteps']), ensure_ascii=False)}</script><script src="{t['up']}assets/{stamp('site.js')}" defer></script></body></html>"""
    return head(t, t["title"], t["desc"], "", t["up"]) + body


def inline(s):
    s = html.escape(s, quote=False)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)


def markdown(text):
    out = []
    for block in re.split(r"\n\s*\n", text.strip()):
        lines = block.split("\n")
        if m := re.match(r"(#+) (.*)", lines[0]):
            n = len(m[1]); out.append(f"<h{n}{' class=wide' if n == 1 else ''}>{inline(m[2])}</h{n}>"); lines = lines[1:]
            if not lines: continue
        if re.match(r"(- |\d+\. )", lines[0]):
            tag, items = ("ul" if lines[0].startswith("- ") else "ol"), []
            for x in lines:
                if re.match(r"(- |\d+\. )", x): items.append(re.sub(r"^(- |\d+\. )", "", x))
                else: items[-1] += " " + x.strip()
            out.append(f"<{tag}>" + "".join(f"<li>{inline(i)}</li>" for i in items) + f"</{tag}>")
        else:
            out.append(f"<p>{inline(' '.join(x.strip() for x in lines))}</p>")
    return "\n".join(out)


def page(t, path, text, color):
    depth = "../" + t["up"]
    title = re.match(r"# (.*)", text.strip())
    name = title[1] if title else path
    body = markdown(text)
    return head(t, f"{name} | Meanwhile" if "Meanwhile" not in name else name, t["desc"], path + "/", depth) + f"""<body class="doc">{nav(t, depth, path + '/')}
<main id="main"><div class="top" style="--s:{color}" aria-hidden="true"><div class="w slow">{wave(2.1, 44)}</div><div class="w">{wave(.6, 40)}</div></div><article>{body}</article></main>{footer(t, depth)}</body></html>"""


def main():
    for l, t in T.items():
        store = APP / "Store" / ("en-US" if l == "en" else "es-MX")
        policy = (APP / f"App/{l}.lproj/privacy-policy.md").read_text()
        if not policy.startswith("# "):
            policy = ("# Privacy policy\n\n" if l == "en" else "# Política de privacidad\n\n") + policy
        support = re.sub(r"\*\*\[.*?\]\*\*", "@@", (store / "support.md").read_text())
        pages = {"privacy": (policy, "#7FE7C4"), "support": (support, "#FFC81F"), "accessibility": ((store / "accessibility.md").read_text(), "#FF8038")}
        root = OUT / t["root"]
        root.mkdir(parents=True, exist_ok=True)
        (root / "index.html").write_text(landing(t))
        for path, (text, color) in pages.items():
            (root / path).mkdir(exist_ok=True)
            (root / path / "index.html").write_text(page(t, path, text, color).replace("@@", f'<a href="mailto:{MAIL}">{MAIL}</a>'))
    (OUT / ".nojekyll").write_text("")
    for f in OUT.rglob("*.html"):
        if chr(0x2014) in f.read_text(): sys.exit(f"{f} has an em dash")


main()
