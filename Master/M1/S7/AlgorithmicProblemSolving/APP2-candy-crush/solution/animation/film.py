"""What every chapter shares: the one stick the film follows, and where the
stick and its walk sit. Change STICK here and every chapter follows it.

The stick is the report's counterexample to greedy (section 1.4): greedy sells
9, every exact method 10, so the film can show both on one input."""

from manim import config

from candy_model import parse, prefix
from drawing import StickDrawing, WalkDrawing

config.background_color = "#FFFFFF"

STICK = "1001100011001"
A = parse(STICK)
P = prefix(A)
N = len(A) - 1


def left_zone(size=0.46, top=2.45, zero_y=0.3, unit=0.42, left=-6.1):
    """Stick at the top left, its walk underneath, for chapters that keep a
    table on the right."""
    stick = StickDrawing(A, left, top, size)
    return stick, WalkDrawing(P, stick, zero_y, unit)
