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
  day1=("The big change", "starts today"), row="days in a row", one="day in a row",
  caps=[("Don’t let life<br>pass you by.", "The days go by anyway, with a phone in your hand or without it."), ("It’s not<br>“meanwhile.”<br>It’s your life.", "The hours on your phone are hours of it too.")], rest=("Rest counts too.", "Two days off in a week do not break the row."),
  play="Try it<br>right here.", playP="Today says what is blocked, and until when. Turn the Focus on, touch the sun, go to Profiles.", acts=dict(focus="Turn on Work", focusOff="Turn off Work", sun="Touch the sun", close="Close the sky", profiles="Go to Profiles", today="Back to Today"),
  m=dict(today="Today", profiles="Profiles", history="History", none="Nothing is blocked", work="Work", blocked="Blocked", limited="Limited", open="Open", ends="Ends when your Focus ends.", endBlock="End block", started="A Focus started this block", linked="Linked to a Focus", quiet="Quiet evening", opens="3 opens a day, 15 minutes each", of="{a} of {b}", back="Back tomorrow", days7="7 days", began="Started on December 7", live="Meanwhile on an iPhone. The buttons next to it change what it shows."),
  f=dict(cancel="Cancel", save="Save", title="Set a limit", apps="Blocked apps", choose="Choose app", limit="Limit opens", times="Times a day", each="Each time", most="Daily maximum", none="None", hour="1 hr", min="10 min", mine="My apps", does="10 opens a day, 10 minutes each", at="At most 1 hour a day"),
  night="Closed<br>at night.", nightP="Choose the hours and the days. Drag the locks, as in the app. With a Focus too, either one is enough.", dial=dict(start="From", end="To", over="From {a} on Sunday to {b} on Friday", same="From {a} to {b}, Monday through Friday", h="{h} hr", m="{m} min", s="Start of the block", e="End of the block"),
  set="Pick an app.<br>Set a limit.", setP="How many times a day, how long each time, and on which days. That is all there is to it.",
  try_="Think before<br>you open.", tryP="A blocked app does not just say no. It asks. Try it: open an app on this iPhone.",
  trySteps=dict(home="Tap an app to open it.", ask="First it tells you which open this would be. The easy button is the one that leaves.",
    sure="Want in? It asks once more, and the buttons trade places. Tapping without looking takes you out.", open="You are in. When the time is up it closes by itself.",
    left="You left, and it did not cost you an open.", up="That was the daily maximum. Now there is only OK, until tomorrow."),
  focus="Blocked while<br>you focus.", focusP="Link it once to a Focus such as Work. Your apps close when it turns on and open when it ends. There is no way in.",
  day="An hour a day.<br>Then it is closed.", dayP="Only the minutes you really use count. Too strict? Allow a minute more, as many times as you choose, for that limit only.",
  hour=("10 min", "of 60 minutes used"), closed="Blocked by your daily limit",
  hist="Your days<br>and your time.", histP="The days you kept melt together. Below them, your opens, your time in each app and your time per open.",
  cal=dict(month="December 2026", kept="16 days kept", row="16 in a row", week=list("SMTWTFS"), date="Saturday, December 19", opens="{n} opens", use="in use", per="per open"),
  color="Every limit<br>has its color.", colorP="Sixteen of them. Or none at all, with Graphite.", colorNow="This one is",
  all="For everyone.", allP=["VoiceOver", "Voice Control", "Larger Text", "Dark Interface", "Differentiate Without Color", "Sufficient Contrast", "Reduced Motion"],
  priv="Nothing leaves<br>your iPhone.", privP="No account, no ads and no connection to the internet. Meanwhile never learns which apps you chose.",
  end="Meanwhile,<br>live a little.", foot=("Privacy policy", "Support", "Accessibility", "Write to us"), made="Made for iPhone and iPhone Duo.", owners="Meanwhile has nothing to do with the apps named here. Their names and icons belong to their owners.",
  d=dict(work="Work", app=["TikTok", "Instagram", "X"], use="Use open {n} of 20?", opened="Opened {k} times today. The last time was {m}.", before="25 minutes ago", now="a moment ago", notNow="Not now", want="I want to open it",
    one="This is one of your 20", cost="{l} will be left. It closes in 10 minutes.", go="Open for 10 minutes", isOpen="{a} is open", mins="10 minutes go by in a few seconds here.", up="Blocked by your daily limit",
    upP="You used 1 hour today. Back tomorrow.", ok="OK", again="Start again"),
  alt=dict(set="Somebody sets a limit: they pick TikTok, Instagram and YouTube, 10 times a day, 1 hour a day at most, and save it. It is in Profiles at once.", cal="December with sixteen days kept in a row and one day of rest between them.")),
 "es": dict(lang="es", other="en", otherName="English", root="es/", up="../", title="Meanwhile: Bloquea apps", tag="Tus apps pueden esperar.",
  desc="Bloquea las apps que elijas mientras un Enfoque está activado y ábrelas solo unas cuantas veces el resto del día. Para iPhone. Sin cuenta, sin anuncios y sin conexión.",
  hero="Tus apps<br>pueden esperar.", names=["TikTok", "Instagram", "X", "YouTube", "Reddit"], waits="puede esperar.", lead="Bloquéalas mientras un Enfoque está activado. El resto del día, ábrelas solo las veces que tú decidas.", soon="Muy pronto en la App Store",
  skip="Ir al contenido", menu=("Privacidad", "Soporte"), drag="Desliza",
  day1=("Hoy empieza", "el gran cambio"), row="días seguidos", one="día seguido",
  caps=[("Que no se te<br>pase la vida.", "Los días pasan igual, con el teléfono en la mano o sin él."), ("No es<br>«mientras tanto».<br>Es tu vida.", "Las horas en el teléfono también son horas de tu vida.")], rest=("Descansar también cuenta.", "Dos días libres a la semana no rompen la fila."),
  play="Pruébala<br>aquí mismo.", playP="Hoy dice qué está bloqueado y hasta cuándo. Activa el Enfoque, toca el sol o ve a Perfiles.", acts=dict(focus="Activar Trabajo", focusOff="Desactivar Trabajo", sun="Tocar el sol", close="Cerrar el cielo", profiles="Ir a Perfiles", today="Volver a Hoy"),
  m=dict(today="Hoy", profiles="Perfiles", history="Historial", none="Nada bloqueado", work="Trabajo", blocked="Bloqueado", limited="Limitado", open="Abierto", ends="Termina cuando termine tu Enfoque.", endBlock="Terminar bloqueo", started="Un Enfoque inició este bloqueo", linked="Vinculado a un Enfoque", quiet="Noche tranquila", opens="3 aperturas al día de 15 minutos", of="{a} de {b}", back="Vuelve mañana", days7="7 días", began="Empezó el 7 de diciembre", live="Meanwhile en un iPhone. Los botones de al lado cambian lo que muestra."),
  f=dict(cancel="Cancelar", save="Guardar", title="Poner límite", apps="Apps bloqueadas", choose="Elegir app", limit="Limitar aperturas", times="Veces al día", each="Cada vez", most="Máximo al día", none="Ninguno", hour="1 h", min="10 min", mine="Mis apps", does="10 aperturas al día de 10 minutos", at="Máximo 1 hora al día"),
  night="Cerradas<br>de noche.", nightP="Elige las horas y los días. Arrastra los candados, como en la app. Si también usas un Enfoque, basta con uno de los dos.", dial=dict(start="Desde", end="Hasta", over="De {a} del domingo a {b} del viernes", same="De {a} a {b}, de lunes a viernes", h="{h} h", m="{m} min", s="Inicio del bloqueo", e="Fin del bloqueo"),
  set="Elige una app.<br>Pon un límite.", setP="Cuántas veces al día, cuánto tiempo cada vez y en qué días. Eso es todo.",
  try_="Piensa antes<br>de abrir.", tryP="Una app bloqueada no solo dice que no. Te pregunta. Pruébalo: abre una app en este iPhone.",
  trySteps=dict(home="Toca una app para abrirla.", ask="Primero te dice cuál de tus veces sería. El botón fácil es el que te saca.",
    sure="¿Quieres entrar? Te pregunta una vez más y los botones cambian de lugar. Si tocas sin ver, sales.", open="Ya entraste. Cuando se acaba el tiempo, se cierra sola.",
    left="Saliste, y no gastaste ninguna vez.", up="Ese era el máximo del día. Ahora solo hay OK, hasta mañana."),
  focus="Bloqueadas<br>mientras te enfocas.", focusP="Vincúlalas una vez a un Enfoque, como Trabajo. Se cierran cuando se activa y se abren cuando termina. No hay forma de entrar.",
  day="Una hora al día.<br>Después, se cierra.", dayP="Solo cuentan los minutos que de verdad usas. ¿Muy estricto? Permite un minuto más, las veces que tú elijas y solo en ese límite.",
  hour=("10 min", "de 60 minutos usados"), closed="Bloqueado por tu límite diario",
  hist="Tus días<br>y tu tiempo.", histP="Los días que cumpliste se funden en uno. Debajo, tus aperturas, tu tiempo en cada app y tu tiempo por apertura.",
  cal=dict(month="Diciembre de 2026", kept="16 días cumplidos", row="16 seguidos", week=list("DLMMJVS"), date="Sábado, 19 de diciembre", opens="{n} aperturas", use="de uso", per="por apertura"),
  color="Cada límite<br>tiene su color.", colorP="Son dieciséis. O ninguno, con Grafito.", colorNow="Este es",
  all="Para todas<br>las personas.", allP=["VoiceOver", "Control por voz", "Texto más grande", "Interfaz oscura", "Diferenciar sin color", "Contraste suficiente", "Movimiento reducido"],
  priv="Nada sale<br>de tu iPhone.", privP="Sin cuenta, sin anuncios y sin conexión a internet. Meanwhile nunca sabe qué apps elegiste.",
  end="Mientras tanto,<br>vive un poco.", foot=("Política de privacidad", "Soporte", "Accesibilidad", "Escríbenos"), made="Hecha para iPhone y iPhone Duo.", owners="Meanwhile no tiene relación con las apps que se nombran aquí. Sus nombres y sus iconos son de sus dueños.",
  d=dict(work="Trabajo", app=["TikTok", "Instagram", "X"], use="¿Usar la {n} de 20?", opened="Hoy la has abierto {k} veces. La última fue {m}.", before="hace 25 minutos", now="hace un momento", notNow="Ahora no", want="Quiero abrirla",
    one="Esta es una de tus 20", cost="Después te quedarán {l}. Se cierra en 10 minutos.", go="Abrir por 10 minutos", isOpen="{a} está abierta", mins="Aquí 10 minutos pasan en unos segundos.", up="Bloqueado por tu límite diario",
    upP="Ya usaste 1 hora hoy. Vuelve mañana.", ok="OK", again="Empezar de nuevo"),
  alt=dict(set="Alguien pone un límite: elige TikTok, Instagram y YouTube, 10 veces al día, 1 hora al día como máximo, y lo guarda. Aparece en Perfiles al momento.", cal="Diciembre con dieciséis días cumplidos seguidos y un día de descanso entre ellos.")),
}


def wave(seed, amp, height=140, period=1440):
    """One period of a smooth wave, drawn twice, so moving it by half never shows a seam."""
    def y(x):
        a = 2 * math.pi * x / period
        return height * .5 - amp * (.62 * math.sin(2 * a + seed) + .28 * math.sin(3 * a + seed * 2.3) + .18 * math.sin(a + seed * .7))
    pts = " ".join(f"L{x},{y(x):.1f}" for x in range(0, period * 2 + 1, 24))
    return f'<svg viewBox="0 0 {period * 2} {height}" preserveAspectRatio="none" aria-hidden="true"><path d="M0,{height + 2} {pts} L{period * 2},{height + 2}Z"/></svg>'


def chain(marks, step, size):
    """Days that melt together, drawn as the app draws them: drops, and a thin neck that leaves each along its edge."""
    half = {"k": size / 2, "t": size / 2, "r": size / 6}
    y, out = size / 2, []
    for n, mark in enumerate(marks):
        if mark not in half: continue
        x, r = step * (n + .5), half[mark]
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}"/>')
        if n + 1 < len(marks) and marks[n + 1] in half:
            x2, r2 = x + step, half[marks[n + 1]]
            waist = min(r, r2) * .5
            def end(cx, cr, side):
                h = cr * math.sin(.95)
                edge = cx + side * cr * math.cos(.95)
                return edge, h, edge + side * max(0, h - waist) * math.tan(.95), min(waist, h)
            (a, ah, ac, aw), (b, bh, bc, bw) = end(x, r, 1), end(x2, r2, -1)
            out.append(f'<path d="M{a:.1f},{y - ah:.1f}C{ac:.1f},{y - aw:.1f} {bc:.1f},{y - bw:.1f} {b:.1f},{y - bh:.1f}V{y + bh:.1f}C{bc:.1f},{y + bw:.1f} {ac:.1f},{y + aw:.1f} {a:.1f},{y + ah:.1f}Z"/>')
    return f'<svg viewBox="0 0 {step * len(marks):g} {size:g}" aria-hidden="true">{"".join(out)}</svg>'


LAND = ["#9A45E6", "#FF5C7A", "#FF9A3D", "#FFC81F", "#B6E62E", "#3CCF74", "#12C4B4", "#38B6FF", "#1F46F0", "#5041E8"]


def land(count, cls="bn"):
    """The bands of the land below the sun, the newest day first."""
    return "".join(f'<div class="{cls}" style="--k:{k};color:{LAND[k % len(LAND)]}"><div class="w" style="--t:{19 + (k * 7) % 13}s">{wave(.6 + k * 1.7, 34 + (k * 5) % 12, 110)}</div></div>' for k in range(count))


# The icons of the apps the page names, in the colors of their owners. The shapes come from Simple Icons, which are in the
# public domain (CC0). The names and the icons belong to their owners, and the page says so.
BRANDS = dict(
    tiktok="M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z",
    instagram="M12 0C8.74 0 8.333.015 7.053.072 5.775.132 4.905.333 4.14.63c-.789.306-1.459.717-2.126 1.384S.935 3.35.63 4.14C.333 4.905.131 5.775.072 7.053.012 8.333 0 8.74 0 12s.015 3.667.072 4.947c.06 1.277.261 2.148.558 2.913.306.788.717 1.459 1.384 2.126.667.666 1.336 1.079 2.126 1.384.766.296 1.636.499 2.913.558C8.333 23.988 8.74 24 12 24s3.667-.015 4.947-.072c1.277-.06 2.148-.262 2.913-.558.788-.306 1.459-.718 2.126-1.384.666-.667 1.079-1.335 1.384-2.126.296-.765.499-1.636.558-2.913.06-1.28.072-1.687.072-4.947s-.015-3.667-.072-4.947c-.06-1.277-.262-2.149-.558-2.913-.306-.789-.718-1.459-1.384-2.126C21.319 1.347 20.651.935 19.86.63c-.765-.297-1.636-.499-2.913-.558C15.667.012 15.26 0 12 0zm0 2.16c3.203 0 3.585.016 4.85.071 1.17.055 1.805.249 2.227.415.562.217.96.477 1.382.896.419.42.679.819.896 1.381.164.422.36 1.057.413 2.227.057 1.266.07 1.646.07 4.85s-.015 3.585-.074 4.85c-.061 1.17-.256 1.805-.421 2.227-.224.562-.479.96-.899 1.382-.419.419-.824.679-1.38.896-.42.164-1.065.36-2.235.413-1.274.057-1.649.07-4.859.07-3.211 0-3.586-.015-4.859-.074-1.171-.061-1.816-.256-2.236-.421-.569-.224-.96-.479-1.379-.899-.421-.419-.69-.824-.9-1.38-.165-.42-.359-1.065-.42-2.235-.045-1.26-.061-1.649-.061-4.844 0-3.196.016-3.586.061-4.861.061-1.17.255-1.814.42-2.234.21-.57.479-.96.9-1.381.419-.419.81-.689 1.379-.898.42-.166 1.051-.361 2.221-.421 1.275-.045 1.65-.06 4.859-.06l.045.03zm0 3.678c-3.405 0-6.162 2.76-6.162 6.162 0 3.405 2.76 6.162 6.162 6.162 3.405 0 6.162-2.76 6.162-6.162 0-3.405-2.76-6.162-6.162-6.162zM12 16c-2.21 0-4-1.79-4-4s1.79-4 4-4 4 1.79 4 4-1.79 4-4 4zm7.846-10.405c0 .795-.646 1.44-1.44 1.44-.795 0-1.44-.646-1.44-1.44 0-.794.646-1.439 1.44-1.439.793-.001 1.44.645 1.44 1.439z",
    x="M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z",
    youtube="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z",
    reddit="M12 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0zm5.01 4.744c.688 0 1.25.561 1.25 1.249a1.25 1.25 0 0 1-2.498.056l-2.597-.547-.8 3.747c1.824.07 3.48.632 4.674 1.488.308-.309.73-.491 1.207-.491.968 0 1.754.786 1.754 1.754 0 .716-.435 1.333-1.01 1.614a3.111 3.111 0 0 1 .042.52c0 2.694-3.13 4.87-7.004 4.87-3.874 0-7.004-2.176-7.004-4.87 0-.183.015-.366.043-.534A1.748 1.748 0 0 1 4.028 12c0-.968.786-1.754 1.754-1.754.463 0 .898.196 1.207.49 1.207-.883 2.878-1.43 4.744-1.487l.885-4.182a.342.342 0 0 1 .14-.197.35.35 0 0 1 .238-.042l2.906.617a1.214 1.214 0 0 1 1.108-.701zM9.25 12C8.561 12 8 12.562 8 13.25c0 .687.561 1.248 1.25 1.248.687 0 1.248-.561 1.248-1.249 0-.688-.561-1.249-1.249-1.249zm5.5 0c-.687 0-1.248.561-1.248 1.25 0 .687.561 1.248 1.249 1.248.688 0 1.249-.561 1.249-1.249 0-.687-.562-1.249-1.25-1.249zm-5.466 3.99a.327.327 0 0 0-.231.094.33.33 0 0 0 0 .463c.842.842 2.484.913 2.961.913.477 0 2.105-.056 2.961-.913a.361.361 0 0 0 .029-.463.33.33 0 0 0-.464 0c-.547.533-1.684.73-2.512.73-.828 0-1.979-.196-2.512-.73a.326.326 0 0 0-.232-.095z")


def sprite():
    """Every icon once, on a tile with the corners of iOS."""
    def tile(name, back, inside, line=""):
        return f'<symbol id="i-{name}" viewBox="0 0 24 24"><rect width="24" height="24" rx="5.6" fill="{back}"{line}/>{inside}</symbol>'
    def shape(name, color, size, dx=0, dy=0):
        at = 12 - 12 * size
        return f'<path transform="translate({at + dx:.2f} {at + dy:.2f}) scale({size})" fill="{color}" d="{BRANDS[name]}"/>'
    return f"""<svg class="sprite" aria-hidden="true"><defs><radialGradient id="ig" cx=".3" cy="1.07" r="1.15"><stop offset="0" stop-color="#FDF497"/><stop offset=".06" stop-color="#FDF497"/><stop offset=".42" stop-color="#FD5949"/><stop offset=".6" stop-color="#D6249F"/><stop offset=".92" stop-color="#285AEB"/></radialGradient></defs>
{tile('tiktok', '#010101', shape('tiktok', '#25F4EE', .6, -.55, -.35) + shape('tiktok', '#FE2C55', .6, .55, .35) + shape('tiktok', '#fff', .6))}{tile('instagram', 'url(#ig)', shape('instagram', '#fff', .64))}{tile('x', '#000', shape('x', '#fff', .54))}
{tile('youtube', '#fff', shape('youtube', '#FF0033', .74), ' stroke="#000" stroke-opacity=".12" stroke-width=".5"')}{tile('reddit', '#FF4500', '<circle cx="12" cy="12" r="10.4" fill="#fff"/>' + shape('reddit', '#FF4500', .92))}</svg>"""


def icon(name, cls="app"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true"><use href="#i-{name.lower()}"/></svg>'


CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 12.5 4 4 8-9" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON = dict(
    lock='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M7 10V7.5a5 5 0 0 1 10 0V10h.5A1.5 1.5 0 0 1 19 11.5v8a1.5 1.5 0 0 1-1.5 1.5h-11A1.5 1.5 0 0 1 5 19.5v-8A1.5 1.5 0 0 1 6.5 10Zm2.2 0h5.6V7.5a2.8 2.8 0 0 0-5.6 0Z"/></svg>',
    unlock='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" d="M5 11h10v9H5zM12 11V7.5a3.8 3.8 0 0 1 7.6 0V10"/></svg>',
    glass='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M5 2h14v2.4h-1.3c0 4-2 6-4.2 7.6 2.2 1.6 4.2 3.6 4.2 7.6H19V22H5v-2.4h1.3c0-4 2-6 4.200-7.600-2.200-1.600-4.200-3.600-4.200-7.6H5z"/></svg>',
    link='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" d="m10 14 4-4m-5 1-2.5 2.5a3.5 3.5 0 0 0 5 5L14 16m1-3 2.500-2.5a3.5 3.5 0 0 0-5-5L10 8"/></svg>',
    plus='<svg viewBox="0 0 24 24" aria-hidden="true"><path stroke="currentColor" stroke-width="2.2" stroke-linecap="round" d="M12 5v14M5 12h14"/></svg>',
    gear='<svg viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="6.5"/><circle cx="12" cy="12" r="2.3"/><path stroke-width="3" stroke-dasharray="2.2 3.690" d="M12 3.6a8.4 8.4 0 1 1-.01 0"/></g></svg>',
    sun='<svg viewBox="0 0 24 24" aria-hidden="true"><g fill="currentColor"><path d="M6.5 16a5.5 5.5 0 0 1 11 0z"/><path d="M2 18h20v1.8H2z"/></g><path stroke="currentColor" stroke-width="1.8" stroke-linecap="round" d="M12 5v2M4.9 8l1.4 1.4M19.1 8l-1.4 1.4M2.5 14h1.5M20 14h1.5"/></svg>',
    stack='<svg viewBox="0 0 24 24" aria-hidden="true"><g fill="currentColor"><rect x="5" y="9" width="14" height="12" rx="2.5"/><rect x="7" y="6" width="10" height="1.6" rx=".8"/><rect x="8.5" y="3.4" width="7" height="1.5" rx=".7"/></g></svg>',
    month='<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="4.5" width="17" height="15.5" rx="3" fill="none" stroke="currentColor" stroke-width="2"/><path stroke="currentColor" stroke-width="2" stroke-dasharray="1.8 2.6" d="M7 12h11M7 15.6h8M4 8h16"/></svg>',
    cross='<svg viewBox="0 0 24 24" aria-hidden="true"><path stroke="currentColor" stroke-width="2.2" stroke-linecap="round" d="m6.5 6.5 11 11m0-11-11 11"/></svg>',
    arrow='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v15m0 0-6-6m6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
# What one sheet of glass reaches out with when the other comes near.
DROP = '<svg class="drop" viewBox="0 0 100 10" preserveAspectRatio="none" aria-hidden="true"><path fill="#F2F2F7" d="M0 0C28 0 34 10 50 10S72 0 100 0Z"/></svg>'
CLOUD = '<svg viewBox="0 0 108 52" aria-hidden="true"><g fill="#fff"><rect y="26" width="108" height="26" rx="13"/><circle cx="36" cy="31" r="18.4"/><circle cx="65" cy="24" r="23.8"/><circle cx="83" cy="31" r="16"/></g></svg>'


def sky(cls):
    """Dawn, day and night, one over the other, with clouds that drift and stars."""
    import random
    r = random.Random(7)
    stars = ",".join(f"{r.uniform(0, 100):.1f}vw {r.uniform(0, 74):.1f}vh 0 {r.uniform(0, 1.1):.1f}px rgb(255 255 255/{r.uniform(.4, 1):.2f})" for _ in range(90)) if cls == "big" else ""
    return f'''<div class="sky dawn"></div><div class="sky day"></div><div class="sky clouds"><i class="cloud a">{CLOUD}</i><i class="cloud b">{CLOUD}</i><i class="cloud c">{CLOUD}</i></div><div class="sky night">{f'<i class="stars" style="box-shadow:{stars}"></i>' if stars else '<i class="stars"></i>'}</div>'''


def week(t, marks, letters=True):
    """Seven days melted together, with a check on each one that was kept."""
    names = "".join(f"<b>{x}</b>" for x in t["cal"]["week"]) if letters else ""
    checks = "".join(f"<span>{CHECK if m == 'k' else ''}</span>" for m in marks)
    return f'<div class="week" aria-hidden="true"><div class="names">{names}</div><div class="chain">{chain(marks, 50, 34)}<div class="checks">{checks}</div></div></div>'


def lines(text):
    """A heading whose lines come up one after another."""
    return " ".join(f'<span class="ln"><span style="--n:{i}">{part}</span></span>' for i, part in enumerate(text.split("<br>")))


def head(t, title, desc, path, depth):
    other = T[t["other"]]
    here, there = f"{BASE}/{t['root']}{path}", f"{BASE}/{other['root']}{path}"
    en, es = (here, there) if t["lang"] == "en" else (there, here)
    return f"""<!doctype html><html lang="{t['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><meta name="theme-color" content="#FFD9C2">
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
    return f"""<footer class="end"><div class="sky night"><i class="stars"></i></div><i class="moon" aria-hidden="true"></i><div class="in"><h2 class="wide">{lines(t['end'])}</h2><p class="pill">{t['soon']}</p>
<ul><li><a href="{home}privacy/">{a[0]}</a></li><li><a href="{home}support/">{a[1]}</a></li><li><a href="{home}accessibility/">{a[2]}</a></li><li><a href="mailto:{MAIL}">{a[3]}</a></li></ul><small>{t['made']}</small>{note}</div>
<div class="shore" aria-hidden="true">{land(4)}</div></footer>"""


def live(t):
    """The app on an iPhone, in pieces that only move and fade. Its face is in three attributes: focus, face and open."""
    m = t["m"]
    icons, evening = icon("YouTube") + icon("X") + icon("Reddit"), icon("TikTok") + icon("Instagram")
    circles = lambda n: '<u class="dots">' + "".join(f'<i{" class=on" if i < n else ""}></i>' for i in range(3)) + "</u>"
    of = m["of"].format(a=2, b=3)
    return f"""<div class="phone live" id="live" data-focus="off" data-face="today" data-open="no" role="img" aria-label="{html.escape(m['live'])}"><div class="scr"><div class="sc">
{sky('small')}<div class="psun"><i></i><div><b class="wide">12</b><span>{t['row']}</span></div></div><div class="pland">{land(12)}<em style="--k:5">{m['days7']}</em><em style="--k:11">{m['began']}</em></div>
<div class="g low"><div class="full"></div><div class="one"><h4 class="wide">{m['none']}</h4></div><div class="two"><h4 class="wide">{m['work']}</h4><p class="st">{ICON['lock']}{m['blocked']}</p><div class="whole"><p>{ICON['link']}{m['started']}</p><div class="apps s">{icons}</div></div><div class="now"><p>{m['ends']}</p><span class="btn">{m['endBlock']}</span><div class="apps">{icons}</div></div></div></div>
<div class="bd quiet"><h4 class="wide m">{m['quiet']}</h4><p class="st">{ICON['glass']}{m['limited']}</p><div class="whole"><p>{m['opens']}</p><div class="apps s">{evening}</div></div><div class="now"><p class="rowl">{icon('TikTok')}TikTok<s>{of}</s>{circles(2)}</p><p class="rowl">{icon('Instagram')}Instagram<s>{m['back']}</s>{circles(0)}</p></div></div>
<div class="bd idle"><h4 class="wide s">{m['work']}</h4><p class="st">{ICON['unlock']}{m['open']}</p><div class="whole"><p>{ICON['link']}{m['linked']}</p><div class="apps s">{icons}</div></div></div>
<div class="g high">{week(t, 'kkkkkkt')}</div><div class="ttl"><b class="a">{m['today']}</b><b class="b">{m['profiles']}</b></div><div class="btns"><i>{ICON['plus']}</i><i class="gear">{ICON['gear']}</i></div><div class="clock">9:41</div><div class="isl"></div>
<div class="tabs"><u></u><span>{ICON['sun']}{m['today']}</span><span>{ICON['stack']}{m['profiles']}</span><span>{ICON['month']}{m['history']}</span></div><div class="x">{ICON['cross']}</div></div></div></div>"""


def setup(t):
    """Somebody sets a limit on an iPhone, again and again. Without its animations it is the form, filled in."""
    f, m = t["f"], t["m"]
    apps = ("TikTok", "Instagram", "YouTube")
    rows = "".join(f'<p style="--j:{j}">{icon(x)}{x}</p>' for j, x in enumerate(apps))
    pick = '<svg class="pk" viewBox="0 0 12 18" aria-hidden="true"><path d="m2.5 6.5 3.5-4 3.5 4m0 5-3.5 4-3.5-4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    value = lambda before, after: f'<s><b class="was">{before}</b><b class="is">{after}</b>{pick}</s>'
    return f"""<div class="phone cut" role="img" aria-label="{html.escape(t['alt']['set'])}"><div class="scr"><div class="sc setting"><div class="take">
<div class="ttl"><b class="a">{m['profiles']}</b></div><div class="btns"><i>{ICON['plus']}</i></div>
<div class="bd mine"><h4 class="wide">{f['mine']}</h4><p class="st">{ICON['glass']}{m['limited']}</p><p>{f['does']}</p><p>{f['at']}</p><div class="apps s">{"".join(icon(x) for x in apps)}</div></div>
<div class="bd calm"><h4 class="wide m">{m['quiet']}</h4><p class="st">{ICON['glass']}{m['limited']}</p><p>{m['opens']}</p><div class="apps s">{icon("X")}{icon("Reddit")}</div></div>
<i class="dim"></i><div class="form"><div class="bar1"><span>{f['cancel']}</span><b>{f['title']}</b><span class="sv">{f['save']}</span></div>
<div class="pickd"><h5>{f['apps']}{ICON['plus']}</h5><small>{f['choose']}</small><div class="chosen">{rows}</div></div>
<div class="opts"><p>{f['limit']}<u class="sw1"></u></p><p>{f['times']}{value(20, 10)}</p><p>{f['each']}<s><b>{f['min']}</b>{pick}</s></p><p>{f['most']}{value(f['none'], f['hour'])}</p></div></div></div>
<div class="clock">9:41</div><div class="isl"></div><i class="tip"></i></div></div></div>"""


def calendar(t):
    c = t["cal"]
    # December 2026 starts on a Tuesday. Sixteen days kept, a day of rest among them, and today.
    days = [""] * 2 + list(range(1, 32)) + [""] * 2
    state = {d: "k" for d in range(2, 19)} | {10: "r", 19: "t"}
    rows = []
    for w in range(5):
        week_ = days[w * 7:w * 7 + 7]
        m = "".join(state.get(d, ".") for d in week_)
        cells = "".join(f'<span class="{state.get(d, "")}">{d}</span>' for d in week_)
        rows.append(f'<div class="wk" style="--j:{w}"><div class="run">{chain(m, 50, 36)}</div><div class="nums">{cells}</div></div>')
    line = lambda name, n, use, per: f'<div class="use"><p>{icon(name)}{name}<s>{c["opens"].format(n=n)}</s></p><p><b>{use} min</b> {c["use"]}<b>{per} min</b> {c["per"]}</p></div>'
    return f"""<div class="cal" role="img" aria-label="{html.escape(t['alt']['cal'])}"><h3>{c['month']}</h3><p class="sum"><b>{c['kept']}</b><b>{c['row']}</b></p><div class="nums head">{''.join(f'<span>{x}</span>' for x in c['week'])}</div>{''.join(rows)}
<h5>{c['date']}</h5>{line('TikTok', 4, 28, 7)}{line('Instagram', 2, 11, 5)}</div>"""


def dial(t):
    """A day of 24 hours with two locks to drag, as in the form of the app."""
    d, c = t["dial"], 165
    at = lambda minute, r: (c + r * math.sin(minute / 720 * math.pi), c - r * math.cos(minute / 720 * math.pi))
    ticks = "".join("M{:.1f},{:.1f}L{:.1f},{:.1f}".format(*at(q * 15, 106), *at(q * 15, 106 - (6 if q % 4 == 0 else 2))) for q in range(96))
    hours = "".join('<text x="{:.1f}" y="{:.1f}"{}>{}</text>'.format(at(h * 60, 84)[0], at(h * 60, 84)[1] + 5, ' class="q"' if h % 6 == 0 else "", h % 12 or 12) for h in range(0, 24, 2))
    knob = lambda i, name: f'<g class="knob" id="{i}" tabindex="0" role="slider" aria-label="{name}" aria-valuemin="0" aria-valuemax="1435"><circle r="26"/>{ICON["lock" if i == "from" else "unlock"].replace("<svg", "<svg x=-11 y=-11 width=22 height=22")}</g>'
    return f"""<div class="dial" id="dial"><div class="ends"><p><span>{d['start']}</span><b class="wide" id="a"></b></p><p><span>{d['end']}</span><b class="wide" id="b"></b></p></div>
<svg viewBox="0 0 330 330"><circle class="ring" cx="165" cy="165" r="139"/><circle class="arc" cx="165" cy="165" r="139" pathLength="1440"/><path class="stripes"/><circle class="face" cx="165" cy="165" r="113"/><path class="ticks" d="{ticks}"/><g class="hrs">{hours}</g>
<path class="mn" d="M171 96a12 12 0 1 1-10-19 9.5 9.5 0 0 0 10 19Z" transform="translate(0 18)"/><circle class="sn" cx="165" cy="224" r="8"/>{knob('from', d['s'])}{knob('to', d['e'])}</svg>
<p class="len wide" id="len"></p><p class="sen" id="sen" aria-live="polite"></p></div>"""


def everyone(t):
    """The sixteen colors to try, and who the app works for. It goes at the end of the accessibility page."""
    l = t["lang"]
    sw = "".join(f'<button type="button" style="--c:{s};--k:{i};--j:{j}" data-n="{html.escape(es if l == "es" else en)}" aria-pressed="{str(n == "lime").lower()}"><span class="sr">{html.escape(es if l == "es" else en)}</span></button>' for j, (n, s, i, en, es) in enumerate(TINTS))
    return f"""<section class="band color" id="color" style="--s:#B6E62E;--i:#263300"><div class="in two-up"><div><h2 class="wide">{t['color']}</h2><p>{t['colorP']}</p><div class="sw">{sw}</div><p class="now">{t['colorNow']} <b class="wide" aria-live="polite">{'Lima' if l == 'es' else 'Lime'}</b></p></div>
<div class="all"><h2 class="wide">{t['all']}</h2><ul>{''.join(f'<li>{x}</li>' for x in t['allP'])}</ul></div></div></section>"""


def landing(t):
    l = t["lang"]
    caps = "".join(f'<li class="cap c{n}"><h2 class="wide">{h}</h2><p>{p}</p></li>' for n, (h, p) in enumerate(t["caps"], 1))
    acts = t["acts"]
    words = dict(t["d"], steps=t["trySteps"], acts=acts, dial=t["dial"], lang="es-MX" if l == "es" else "en-US")
    body = f"""<body class="home"><script>document.documentElement.classList.add("js")</script>{sprite()}{nav(t, t['up'], '')}<main id="main">
<section class="scene" id="top"><div class="stage">{sky('big')}
<div class="orb sunny" aria-hidden="true"><i></i><p class="first wide">{t['day1'][0]}<br>{t['day1'][1]}</p><p class="many" data-one="{t['one']}" data-row="{t['row']}"><b class="wide"></b><span>{t['one']}</span></p></div><div class="orb moony" aria-hidden="true"><i class="moon"></i><p class="many"><b class="wide"></b><span>{t['row']}</span></p></div>
<div class="land" aria-hidden="true">{land(7)}</div>
<div class="hero in"><h1 class="wide" aria-label="{t['hero'].replace('<br>', ' ')}" data-names='{json.dumps(t['names'])}' data-waits="{t['waits']}"><span aria-hidden="true">{t['hero']}</span></h1><p class="lead">{t['lead']}</p><p class="pill">{t['soon']}</p></div>
<ol class="caps in">{caps}</ol><a class="cue" href="#set" aria-label="{t['drag']}">{ICON['arrow']}</a>
<div class="sheet up">{DROP}{week(t, 'kkrkkkt')}</div><div class="sheet down">{DROP}<div class="cap c4"><h2 class="wide">{t['rest'][0]}</h2><p>{t['rest'][1]}</p></div></div></div></section>
<section class="band setup" id="set" style="--s:#FFC81F;--i:#3D2C00"><div class="in two-up"><div class="say"><h2 class="wide">{lines(t['set'])}</h2><p>{t['setP']}</p></div>{setup(t)}</div></section>
<section class="band hours" style="--s:#0E1136;--i:#F4EFDC"><i class="stars"></i><div class="in two-up"><div class="say"><h2 class="wide">{lines(t['night'])}</h2><p>{t['nightP']}</p></div>{dial(t)}</div></section>
<section class="band try" style="--s:#12C4B4;--i:#00302C"><div class="in two-up"><div class="say"><h2 class="wide">{lines(t['try_'])}</h2><p>{t['tryP']}</p><p class="step" aria-live="polite"></p></div><div class="phone demo" id="demo"></div></div></section>
<section class="band day" style="--s:#FF7467;--i:#3D0600"><div class="in"><h2 class="wide">{lines(t['day'])}</h2><div class="hour" role="img" aria-label="60 / 60 min"><i></i><i></i><i></i><i></i><i></i><i></i></div><p class="count wide"><b>0</b> <span>{t['hour'][1]}</span></p><p>{t['dayP']}</p></div></section>
<section class="band" style="--s:#C9A6FF;--i:#2A0D5E"><div class="in two-up"><div class="say"><h2 class="wide">{lines(t['hist'])}</h2><p>{t['histP']}</p></div>{calendar(t)}</div></section>
<section class="band priv" style="--s:#7FE7C4;--i:#00382A"><div class="in"><h2 class="wide">{lines(t['priv'])}</h2><p>{t['privP']}</p></div></section>
<section class="band play" id="play" data-focus="off"><div class="blue"></div><div class="in two-up"><div class="say"><h2 class="wide">{lines(t['play'])}</h2><p>{t['playP']}</p><div class="acts"><button type="button" data-act="focus" aria-pressed="false">{ICON['lock']}<span>{acts['focus']}</span></button><button type="button" data-act="sun">{ICON['sun']}<span>{acts['sun']}</span></button><button type="button" data-act="face">{ICON['stack']}<span>{acts['profiles']}</span></button></div></div>{live(t)}</div></section>
</main>{footer(t, t['up'], True)}<script id="words" type="application/json">{json.dumps(words, ensure_ascii=False)}</script><script src="{t['up']}assets/{stamp('site.js')}" defer></script></body></html>"""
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
    extra, script = "", ""
    if path == "accessibility":
        extra, script = everyone(t), f'<script src="{depth}assets/{stamp("colors.js")}" defer></script>'
    return head(t, f"{name} | Meanwhile" if "Meanwhile" not in name else name, t["desc"], path + "/", depth) + f"""<body class="doc">{nav(t, depth, path + '/')}
<main id="main"><div class="top" aria-hidden="true">{sky('small')}<i class="disc"></i><div class="land">{land(3)}</div></div><article>{body}</article>{extra}</main>{footer(t, depth)}{script}</body></html>"""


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
