"""The words on screen: chapter titles, the explanation line under them, and
the record panel at the bottom whose text a scene replaces as it goes.

One role: text placement. What the text says comes from the scenes and from
drawing.node_record, so no fact about the maze is typed here."""

from manim import (DOWN, LEFT, RIGHT, UP, AnimationGroup, FadeOut, RoundedRectangle,
                   Text, VGroup, Write, FadeIn)

from drawing import INK, ROUTE

CHAPTERS = 5


def caption(text, size=0.5, color=INK):
    return Text(text, color=color, line_spacing=0.9).scale(size)


def open_chapter(scene, number, title, subtitle):
    """Title and one-line explanation at the top; returns them for later fades."""
    head = caption(f"{number} / {CHAPTERS}   {title}", 0.62).to_edge(UP, buff=0.25)
    sub = caption(subtitle, 0.34).next_to(head, DOWN, buff=0.12)
    scene.play(Write(head), FadeIn(sub), run_time=1.2)
    return VGroup(head, sub)


class Panel:
    """A box at the bottom of the frame; `say` returns the animation that
    replaces its text, to be played alongside the step it explains."""

    def __init__(self, scene, width=12.4, height=1.45, y=-3.15, size=0.33):
        self.size = size
        self.box = RoundedRectangle(width=width, height=height, corner_radius=0.1,
                                    stroke_color=ROUTE, stroke_width=1.2,
                                    fill_color=ROUTE, fill_opacity=0.04).move_to([-0.5, y, 0])
        self.text = caption("", size).move_to(self.box)
        scene.add(self.box, self.text)

    def place(self, text):
        return caption(text, self.size).move_to(self.box).align_to(
            self.box, LEFT).shift(RIGHT * 0.3)

    def say(self, text):
        """Fade the old text out and the new one in; a shape-to-shape transform
        between two texts smears the glyphs for the whole step."""
        old, self.text = self.text, self.place(text)
        return AnimationGroup(FadeOut(old, run_time=0.2), FadeIn(self.text))

    def set(self, text):
        self.text.become(self.place(text))
