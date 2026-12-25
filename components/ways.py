"""The three ways of blocking, each with a day that goes by, as in the tutorial of the app. Without motion each one stands still at
a good moment. The times are those of the app, and so is the way of the sun: always at the same speed, and the moon after it."""
import math

from .band import band
from .icons import CHECK, SYMBOL, app_icon
from .land import wave
from .sky import CLOUD

CARD = '<svg class="symbol" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M4.500 5h15A2.500 2.500 0 0 1 22 7.500v9a2.500 2.500 0 0 1-2.500 2.500h-15A2.500 2.500 0 0 1 2 16.500v-9A2.500 2.500 0 0 1 4.500 5Zm3.700 3a2 2 0 1 0 0 4 2 2 0 0 0 0-4Zm-3.400 7.600h6.800c0-1.700-1.500-2.700-3.400-2.700s-3.400 1-3.400 2.700ZM14 9v1.500h5V9Zm0 3.500V14h5v-1.500Z"/></svg>'
BED = '<svg class="symbol" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4 6.500A1.500 1.500 0 0 1 5.500 5h13A1.500 1.500 0 0 1 20 6.500V11h-1.600V9.800A1.300 1.300 0 0 0 17.100 8.500h-3a1.300 1.300 0 0 0-1.300 1.300V11h-1.600V9.800a1.300 1.300 0 0 0-1.300-1.300h-3a1.300 1.300 0 0 0-1.300 1.300V11H4Zm-2 7.300A1.800 1.800 0 0 1 3.800 12h16.400a1.800 1.800 0 0 1 1.800 1.800V19h-2v-2H4v2H2Z"/></svg>'

# The sky, in points of a card that is 338 wide.
WIDE, HIGH, LOW, MARGIN, HORIZON, DISC = 338, 76 * .34, 74, 32, 59, 32
HALF, RISE = WIDE / 2 - MARGIN, LOW - HIGH
RADIUS = (HALF ** 2 + RISE ** 2) / (2 * RISE)
SWING = math.degrees(math.asin(HALF / RADIUS))


class Clock:
    """The rules of one card. Each thing has the place it takes when nothing moves, and what it does while the day goes by."""

    def __init__(self, name, seconds, still):
        self.name, self.seconds, self.still, self.rules = name, seconds, still, []

    def moves(self, what, value, times, css):
        """What `value` says at each of these seconds, and in a straight line between them."""
        at = sorted({0, self.seconds} | {round(t, 3) for t in times if 0 <= t <= self.seconds})
        end = lambda t: value(t - 1e-6 if t == self.seconds else t)
        steps = "".join(f"{t / self.seconds * 100:.3f}%{{{css(end(t))}}}" for t in at)
        name = f"{self.name}-{what}"
        self.rules.append(f".{name}{{{css(value(self.still))};animation:{name} {self.seconds}s linear infinite}}@keyframes {name}{{{steps}}}")
        return name

    def shows(self, what, spans, wait=0, rise=.3, fall=.3, css="opacity:{:.3g}".format):
        """It comes at the start of each span and goes at its end. A span may go on after the end of the day."""
        spans = [(a + turn, b + turn) for a, b in spans for turn in (-self.seconds, 0, self.seconds)]
        value = lambda t: max(min(max((t - a - wait) / rise, 0), max((b + fall - t) / fall, 0), 1) for a, b in spans)
        return self.moves(what, value, [x for a, b in spans for x in (a + wait, a + wait + rise, b, b + fall)], css)

    def words(self, spans):
        """The old words are gone before the new ones come."""
        return "".join(f'<span class="{self.shows(f"word-{n}", when, wait=.06, rise=.18, fall=.06)}">{text}</span>' for n, (text, when) in enumerate(spans))


def light(turn):
    """How much there is of the night, of the violet and of the warm light. The sun is up from 0 to 1, and the moon from 1 to 2."""
    up = turn if turn < .5 else 1 - turn if turn < 1.5 else turn - 2
    ease = lambda a, b: (lambda p: p * p * (3 - 2 * p))(min(max((up - a) / (b - a), 0), 1))
    return 1 - ease(-.12, .03), 1 - ease(-.02, .12), 1 - ease(.08, .22)


def heaven(clock, start):
    """The sky of a card. `start` is how far the sun already is on its way, from 0 to 2."""
    seconds = clock.seconds
    turn = lambda t: (start + 2 * t / seconds) % 2
    ramps = [(edge + n * .02 - start) % 2 / 2 * seconds for edge in (0, 1, 2) for n in range(-12, 13)]
    layers = "".join(f'<div class="{clock.moves(name, lambda t, n=n: light(turn(t))[n], ramps, "opacity:{:.3f}".format)} way-{name}">{inside}</div>'
                     for n, name, inside in ((2, "warm", ""), (1, "violet", ""), (0, "night", '<div class="stars"></div>')))
    clouds = clock.moves("clouds", lambda t: (1 - light(turn(t))[0]) * (1 - .45 * light(turn(t))[1]), ramps, "opacity:{:.3f}".format)

    def disc(name, ahead):
        part = lambda t: (turn(t) + ahead + .5) % 2 - .5
        # Where it goes from the end of its way to the start it is behind the land.
        jump = (1.5 - start - ahead) % 2 / 2 * seconds
        angle = lambda t: SWING * (2 * part(t) - 1)
        height = lambda t: HIGH + RADIUS * (1 - math.cos(math.radians(angle(t))))
        glow = lambda t: min(max((HORIZON + DISC / 2 - height(t)) / DISC, 0), 1)
        around = [jump - .002, jump + .002]
        near = [t * seconds / 60 for t in range(61)] + around
        arm = clock.moves(name, angle, around, "transform:rotate({:.2f}deg)".format)
        level = clock.moves(f"{name}-level", angle, around, lambda a: f"transform:rotate({-a:.2f}deg)")
        return f'<div class="way-arm {arm}"><div class="way-disc is-{name} {level}"><i class="{clock.moves(f"{name}-glow", glow, near, "opacity:{:.2f}".format)}"></i><b></b></div></div>'

    land = "".join(f'<div class="way-wave" style="--k:{k};--t:{t}s;color:{color}">{wave(.8 + k * 2.1, 30)}</div>' for k, (color, t) in enumerate((("#FF5C7A", 31), ("#FF9A3D", 26), ("#FFC81F", 35))))
    return f'<div class="way-sky">{layers}{disc("sun", 0)}{disc("moon", 1)}<div class="way-clouds {clouds}"><i>{CLOUD}</i><i>{CLOUD}</i></div>{land}</div>'


def opens(w):
    """Six opens, each for two seconds with one between them, the end of the day and the new one."""
    c, count = Clock("wo", 24, 10.1), 6
    begins = [.5 + 3 * n for n in range(count)]
    ends = [t + 2 for t in begins]
    midnight, morning = 20.5, 23.5
    text = [(w["closed"], [(ends[n], begins[n + 1]) for n in range(count - 1)] + [(morning, c.seconds + begins[0])])]
    text += [(w["leaves"] if n == 3 else w["open"].format(n=n + 1), [(begins[n], ends[n])]) for n in range(count)]
    text += [(w["spent"], [(ends[-1], midnight)]), (w["again"], [(midnight, morning)])]

    def circle(n):
        part = lambda t: min(max((t - begins[n]) / 2, 0), 1) if t < midnight else 0
        now = [(begins[n], ends[n])]
        time = c.moves(f"time-{n}", part, [begins[n], ends[n], midnight - .001, midnight], "stroke-dashoffset:{:.3f}".format)
        ring = c.shows(f"ring-{n}", now, css=lambda v: f"opacity:{v:.3g};transform:scale({.86 + .14 * v:.3g})")
        return (f'<li><svg class="way-ring {ring}" viewBox="0 0 50 50"><circle r="25" cx="25" cy="25" fill="#fff"/><circle r="23" cx="25" cy="25" class="way-track"/><circle r="23" cx="25" cy="25" pathLength="1" class="way-time {time}"/></svg>'
                f'<span class="way-dot">{SYMBOL["lock"]}<i class="is-open {c.shows(f"open-{n}", now)}">{SYMBOL["unlock"]}</i><i class="is-used {c.shows(f"used-{n}", [(ends[n], midnight)])}">{CHECK}</i></span><small>{w["times"][n]}</small></li>')

    def along(t):
        if t >= begins[-1]:
            return 1
        return max((n + min(max(t - ends[n], 0), 1)) / (count - 1) if t >= ends[n] else 0 for n in range(count - 1))

    line = c.moves("line", along, [x for pair in zip(ends, begins[1:]) for x in pair], "transform:scaleX({:.3f})".format)
    fresh = c.shows("line-shown", [(0, midnight)], rise=.001)
    dots = "".join(circle(n) for n in range(count))
    return c, 0, f'<p class="way-now">{c.words(text)}</p><div class="way-day"><div class="way-line"><i class="{fresh}"><b class="{line}"></b></i></div><ol class="way-dots">{dots}</ol></div>'


def night(w):
    """The day from noon to noon, so that the night is in one piece, always at the same speed."""
    c = Clock("wh", 14, 6.5)
    place = lambda minute: (minute - 720) / 1440
    start, end = place(1320), place(1920)
    closed = [(start * c.seconds, end * c.seconds)]
    along = lambda part: .06 + .88 * part
    go = c.moves("go", lambda t: along(t / c.seconds) * 306, [], "transform:translateX(calc({:.2f}*var(--u)))".format)
    edge = c.shows("edge", [(0, .95 * c.seconds)], rise=.05 * c.seconds, fall=.05 * c.seconds, css=lambda v: f"opacity:{v:.3g};transform:scale({.6 + .4 * v:.3g})")
    text = [(w["outside"], [(closed[0][1], c.seconds + closed[0][0])]), (w["inside"], closed)]
    lock = f'<div class="way-go {go}"><span class="way-lock {edge}">{SYMBOL["unlock"]}<i class="{c.shows("closed", closed, rise=.2, fall=.2)}">{SYMBOL["lock"]}</i></span></div>'
    hour = lambda part, name: f'<small style="left:{along(part) * 100:.2f}%">{name}</small>'
    return c, (720 - 420) / 720, f'<p class="way-now">{c.words(text)}</p><div class="way-bar"><i style="left:{along(start) * 100:.2f}%;right:{100 - along(end) * 100:.2f}%"></i>{lock}</div><div class="way-hours">{hour(start, w["from"])}{hour(end, w["to"])}</div>'


def focus(w):
    """Work from nine to five and Sleep at night, each for four seconds. Only Work is linked."""
    c = Clock("wf", 16, 4)
    work, sleep = [(2, 6)], [(10, 14)]
    text = [(w["none"], [(6, 10), (14, 18)]), (w["atWork"], work), (w["asleep"], sleep)]
    on = lambda what, spans: c.shows(what, spans, rise=.35, fall=.35)
    pill = lambda name, symbol, hours, spans, cls: f'<div class="way-focus {cls}"><i class="{on(f"{cls}-back", spans)}"></i><span>{symbol}<i class="{on(f"{cls}-icon", spans)}">{symbol}</i></span><p><b>{name}</b><small>{hours}</small></p></div>'
    dim = c.shows("dim", work, rise=.35, fall=.35, css=lambda v: f"opacity:{1 - .65 * v:.3g};filter:saturate({1 - .8 * v:.3g})")
    shut = c.shows("shut", work, rise=.35, fall=.35, css=lambda v: f"opacity:{v:.3g};transform:scale({.7 + .3 * v:.3g})")
    apps = "".join(app_icon(name) for name in ("TikTok", "Instagram", "YouTube", "X"))
    return c, 0, (f'<p class="way-now">{c.words(text)}</p><div class="way-link"><div class="way-focuses">{pill(w["work"], CARD, w["workHours"], work, "is-work")}{pill(w["sleep"], BED, w["sleepHours"], sleep, "is-sleep")}</div>'
                  f'<div class="way-chain"><span>{SYMBOL["link"]}</span><i class="{on("chain", work)}"><span>{SYMBOL["link"]}</span></i></div><div class="way-apps"><div class="{dim}">{apps}</div><span class="{shut}">{SYMBOL["lock"]}</span></div></div>')


def drawn(t):
    """Every way with its clock and its picture."""
    for name, draw in (("opens", opens), ("hours", night), ("focus", focus)):
        w = t["ways"][name]
        clock, start, inside = draw(w)
        yield w, clock, heaven(clock, start) + f'<div class="way-inside">{inside}</div>'


def ways(t):
    cards = "".join(f'<li class="way"><div class="way-card" role="img" aria-label="{w["picture"]}"><div class="way-room" aria-hidden="true">{card}</div></div><h3>{w["name"]}</h3><p>{w["text"]}</p></li>' for w, _, card in drawn(t))
    return band("ways", t["ways"], more=f'<ul class="ways-row" aria-label="{t["ways"]["label"]}">{cards}</ul>', back="#5041E8", ink="#fff")


def rules(t):
    """What moves in the three cards. It is the same in every language."""
    return "".join("".join(clock.rules) for _, clock, _ in drawn(t))
