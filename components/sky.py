"""The sky of the app: dawn, day and night, one over the other, with clouds that drift and stars."""
import random

CLOUD = '<svg viewBox="0 0 108 52" aria-hidden="true"><g fill="#fff"><rect y="26" width="108" height="26" rx="13"/><circle cx="36" cy="31" r="18.4"/><circle cx="65" cy="24" r="23.8"/><circle cx="83" cy="31" r="16"/></g></svg>'


def scattered(count=90):
    """Stars for a whole screen. The ones where the words go are so faint that they never look like a comma."""
    r, stars = random.Random(7), []
    for _ in range(count):
        x, y, size, light = r.uniform(0, 100), r.uniform(0, 74), r.uniform(0, 1.1), r.uniform(.4, 1)
        if 10 < y < 44 and 4 < x < 96:
            size, light = 0, light * .4
        stars.append(f"{x:.1f}vw {y:.1f}vh 0 {size:.1f}px rgb(255 255 255/{light:.2f})")
    return ",".join(stars)


def sky(cls="", whole=False):
    stars = f'<div class="stars is-scattered" style="box-shadow:{scattered()}"></div>' if whole else '<div class="stars"></div>'
    clouds = "".join(f'<div class="cloud cloud-{n}">{CLOUD}</div>' for n in "abc")
    return f'<div class="sky sky-dawn"></div><div class="sky sky-day {cls}"></div><div class="sky sky-clouds {cls}">{clouds}</div><div class="sky sky-night {cls}">{stars}</div>'
