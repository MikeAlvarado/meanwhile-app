"""The days and the time: the month of the app, with the days that were kept melted together."""
from .band import band
from .icons import app_icon
from .kit import esc
from .week import chain

# December 2026 starts on a Tuesday. Sixteen days kept, a day of rest among them, and today.
MONTH = [""] * 2 + list(range(1, 32)) + [""] * 2
STATE = {day: "k" for day in range(2, 19)} | {10: "r", 19: "t"}


def days(t):
    d, rows = t["days"], []
    for n in range(5):
        row = MONTH[n * 7:n * 7 + 7]
        marks = "".join(STATE.get(day, ".") for day in row)
        cells = "".join(f'<span class="{"is-" + STATE[day] if day in STATE else ""}">{day}</span>' for day in row)
        rows.append(f'<div class="month-week" style="--j:{n}"><div class="month-run">{chain(marks, 50, 36)}</div><div class="month-days">{cells}</div></div>')
    use = lambda name, opens, minutes, per: f'<div class="month-app"><p>{app_icon(name)}{name}<span class="month-opens">{d["opens"].format(n=opens)}</span></p><p class="month-time"><b>{minutes} min</b> {d["use"]}<b>{per} min</b> {d["per"]}</p></div>'
    month = f"""<div class="month" role="img" aria-label="{esc(d["picture"])}"><p class="month-name">{d["month"]}</p><p class="month-sum"><b>{d["kept"]}</b><b>{d["row"]}</b></p><div class="month-days month-letters">{"".join(f"<span>{letter}</span>" for letter in d["week"])}</div>{"".join(rows)}
<p class="month-date">{d["date"]}</p>{use("TikTok", 4, 28, 7)}{use("Instagram", 2, 11, 5)}</div>"""
    return band("days", d, show=month, back="#C9A6FF", ink="#2A0D5E")
