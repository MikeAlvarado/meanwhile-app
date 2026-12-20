"""A day of rest does not break the row."""
from .band import band
from .week import week


def rest(t):
    return band("rest", t["rest"], back="#F2F2F7", ink="#17161B", more=week(t["days"]["week"], "kkrkkkt"))
