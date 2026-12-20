"""The text pages. Their words come from the app, in Markdown."""
import html, re

from .land import land
from .sky import sky


def inline(s):
    s = html.escape(s, quote=False)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)


def markdown(text):
    out = []
    for block in re.split(r"\n\s*\n", text.strip()):
        lines = block.split("\n")
        if m := re.match(r"(#+) (.*)", lines[0]):
            n = len(m[1]); out.append(f"<h{n}{' class="display"' if n == 1 else ''}>{inline(m[2])}</h{n}>"); lines = lines[1:]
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


def article(text, extra=""):
    return f"""<main id="main"><div class="article-top" aria-hidden="true">{sky()}<div class="article-sun"></div><div class="land">{land(3)}</div></div><article>{markdown(text)}</article>{extra}</main>"""
