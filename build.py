"""Builds the website into docs/, which GitHub Pages serves. Usage: python3 build.py <folder of the app>"""
import hashlib, json, pathlib, re, sys

from components.article import article
from components.ask import ask
from components.colors import colors
from components.days import days
from components.footer import footer
from components.hour import hour
from components.hours import hours
from components.icons import sprite
from components.nav import nav
from components.page import page
from components.play import play
from components.privacy import privacy
from components.rest import rest
from components.scene import scene
from components.setup import setup
from components.ways import rules, ways

HERE = pathlib.Path(__file__).parent
PARTS, OUT = HERE / "components", HERE / "docs"
MAIL = "miguel_l06@hotmail.com"

# The sections of the first page, in the order they appear.
BANDS = [setup, ways, hours, ask, hour, days, rest, privacy, play]
# The styles and the scripts of each kind of page. What comes first is what the others build on.
STYLES = {
    "home": ["page", "motion", "nav", "sky", "land", "week", "band", "bars", "scene", "phone", "setup", "ways", "hours", "ask", "hour", "days", "rest", "play", "footer"],
    "text": ["page", "motion", "nav", "sky", "land", "band", "footer", "article", "colors"],
}
SCRIPTS = {
    "home": ["page", "motion", "reveal", "sky", "scene", "band", "bars", "play", "ways", "ask", "hours", "hour"],
    "text": ["page", "motion", "reveal", "sky", "colors"],
}


def minified(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    return re.sub(r"\s*([{};,>])\s*", r"\1", css).replace(": ", ":").replace(";}", "}").strip()


def bundled(names):
    """The first file is shared, and each of the others keeps its names to itself."""
    parts = [re.sub(r"^\s*(//|/\*\*).*\n|^import .*\n|^\s+", "", (PARTS / f"{name}.js").read_text(), flags=re.M) for name in names]
    return re.sub(r"^export ", "", parts[0], flags=re.M) + "".join(f"{{\n{part.strip()}\n}}\n" for part in parts[1:])


def write(name, text):
    """Writes a file of the site. Its address has a mark of its contents, so a browser never pairs a new page with an old copy."""
    (OUT / "assets" / name).write_text(text)
    return f"{name}?v={hashlib.sha256(text.encode()).hexdigest()[:8]}"


def words(lang):
    t = json.loads((HERE / "words" / f"{lang}.json").read_text())
    return t | {"root": "" if lang == "en" else f"{lang}/"}


def spoken(t, *names):
    """The words that the scripts need."""
    return f'<script id="words" type="application/json">{json.dumps({"locale": t["locale"]} | {name: t[name] for name in names}, ensure_ascii=False)}</script>'


def texts(app, lang):
    """The pages whose words live with the app."""
    store = app / "Store" / ("en-US" if lang == "en" else "es-MX")
    policy = (app / f"App/{lang}.lproj/privacy-policy.md").read_text()
    if not policy.startswith("# "):
        policy = f"# {'Privacy policy' if lang == 'en' else 'Política de privacidad'}\n\n{policy}"
    support = re.sub(r"\*\*\[.*?\]\*\*", "@@", (store / "support.md").read_text())
    return {"privacy": policy, "support": support, "accessibility": (store / "accessibility.md").read_text()}


def home(t, other, files):
    up = "../" * t["root"].count("/")
    body = f'{sprite()}{nav(t, other, up)}<main id="main">{scene(t)}{"".join(part(t) for part in BANDS)}</main>{footer(t, up, MAIL, names_apps=True)}'
    return page(t, other, up, "", t["page"]["title"], body + spoken(t, "page", "scene", "hours", "ask", "play"), files, "home")


def text_page(t, other, files, name, text):
    up, title = "../" * (t["root"].count("/") + 1), re.match(r"# (.*)", text.strip())[1]
    inside = article(text, colors(t) if name == "accessibility" else "").replace("@@", f'<a href="mailto:{MAIL}">{MAIL}</a>')
    body = nav(t, other, up, f"{name}/") + inside + footer(t, up, MAIL) + spoken(t, "page")
    return page(t, other, up, f"{name}/", title if "Meanwhile" in title else f"{title} | Meanwhile", body, files, "text")


def main(app):
    made = {"home": rules(words("en")), "text": ""}
    files = {kind: {
        "css": write(f"{kind}.css", minified("".join((PARTS / f"{name}.css").read_text() for name in STYLES[kind]) + made[kind])),
        "js": write(f"{kind}.js", bundled(SCRIPTS[kind])),
    } for kind in STYLES}
    both = {lang: words(lang) for lang in ("en", "es")}
    for lang, t in both.items():
        other = both["es" if lang == "en" else "en"]
        pages = {"": home(t, other, files["home"])} | {name: text_page(t, other, files["text"], name, text) for name, text in texts(app, lang).items()}
        for name, text in pages.items():
            if chr(0x2014) in text:
                sys.exit(f"{lang}/{name} has an em dash")
            folder = OUT / t["root"] / name
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "index.html").write_text(text)
    (OUT / ".nojekyll").write_text("")


if __name__ == "__main__":
    main(pathlib.Path(sys.argv[1]))
