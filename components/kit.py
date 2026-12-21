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


def store(s):
    """The way to the App Store: the one button of the page that leaves it."""
    apple = '<svg class="store-apple" viewBox="0 0 17 20" aria-hidden="true"><path fill="currentColor" d="M14.1 10.6c0-2.6 2.1-3.8 2.2-3.9-1.2-1.8-3.1-2-3.7-2-1.6-.2-3.1.9-3.9.9-.8 0-2-.9-3.4-.9C3.6 4.8 2 5.8 1.1 7.4c-1.9 3.2-.5 8 1.3 10.6.9 1.3 1.9 2.7 3.3 2.6 1.3-.1 1.8-.9 3.4-.9s2 .9 3.4.8c1.4 0 2.3-1.3 3.2-2.6 1-1.5 1.4-2.9 1.4-3-.1 0-2.9-1.1-2.9-4.3zM11.5 3c.7-.9 1.2-2.1 1.1-3.3-1 .1-2.3.7-3 1.6-.7.8-1.2 2-1.1 3.2 1.2.1 2.3-.6 3-1.5z"/></svg>'
    return f'<a class="store" href="{s["storeUrl"]}" rel="noopener">{apple}<span>{s["store"]}</span></a>'
