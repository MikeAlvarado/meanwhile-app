"""Nothing leaves the iPhone."""
from .band import band


def privacy(t):
    return band("privacy", t["privacy"], back="#7FE7C4", ink="#00382A")
