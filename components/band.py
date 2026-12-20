"""A section as tall as the screen. Each one waits behind while the next one slides over it."""
from .kit import lines


def band(name, words, show="", back="", ink="", more="", before="", data=""):
    """With something to show it has two sides, the words and what is shown. Without it, the words go in the middle."""
    say = f'<h2 class="display">{lines(words["title"])}</h2><p>{words["text"]}</p>'
    style = f' style="--back:{back};--ink:{ink}"' if back else ""
    inside = f'<div class="wrap split"><div class="say">{say}{more}</div><div class="show">{show}</div></div>' if show else f'<div class="wrap middle">{say}{more}</div>'
    return f'<section class="band {name}" id="{name}"{style}{data}>{before}{inside}</section>'
