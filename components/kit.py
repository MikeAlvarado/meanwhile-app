"""Small helpers that every component uses."""
import html


def esc(text):
    return html.escape(text)


def lines(text):
    """A heading whose lines come up one after another."""
    return " ".join(f'<span class="line"><span style="--n:{n}">{part}</span></span>' for n, part in enumerate(text.split("\n")))


def flat(text):
    """The same words in one line, for a screen reader."""
    return text.replace("\n", " ")
