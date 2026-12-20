"""An iPhone drawn with the pieces of the app. Every size in it is a point of its screen."""
from .kit import esc


def phone(cls, inside, picture):
    return f'<div class="phone {cls}" role="img" aria-label="{esc(picture)}"><div class="phone-glass"><div class="screen">{inside}<div class="phone-clock">9:41</div><div class="phone-island"></div></div></div></div>'
