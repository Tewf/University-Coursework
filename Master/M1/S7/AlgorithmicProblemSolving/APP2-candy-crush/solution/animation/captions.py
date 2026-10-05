"""The words on screen: chapter titles with their one-line explanation, and the
panel at the bottom whose text a scene replaces as it goes.

One role: text placement. What the text says comes from the scenes, which read
it off the model's traces, so no fact about the stick is typed here."""

from manim import DOWN, LEFT, RIGHT, UP, AnimationGroup, FadeIn, FadeOut, RoundedRectangle, Text, VGroup, Write

from drawing import INK, SOLD

CHAPTERS = 7


def caption(text, size=0.5, color=INK):
    return Text(text, color=color, line_spacing=0.9).scale(size)


def open_chapter(scene, number, title, subtitle):
    """Title and one-line explanation at the top; returns them for later fades."""
    head = caption(f"{number} / {CHAPTERS}   {title}", 0.6).to_edge(UP, buff=0.22)
    sub = caption(subtitle, 0.32).next_to(head, DOWN, buff=0.1)
    scene.play(Write(head), FadeIn(sub), run_time=1.1)
    return VGroup(head, sub)


class Panel:
    """A box at the bottom of the frame; `say` returns the animation that
    replaces its text, to be played alongside the step it explains."""

    def __init__(self, scene, width=12.5, height=1.3, y=-3.25, size=0.31):
        self.size = size
        self.box = RoundedRectangle(width=width, height=height, corner_radius=0.1,
                                    stroke_color=SOLD, stroke_width=1.2,
                                    fill_color=SOLD, fill_opacity=0.04).move_to([-0.6, y, 0])
        self.text = caption("", size).move_to(self.box)
        scene.add(self.box, self.text)

    def place(self, text):
        """The text inside the box, shrunk only when it would overflow it."""
        words = caption(text, self.size)
        if words.width > self.box.width - 0.6:
            words.scale_to_fit_width(self.box.width - 0.6)
        return words.move_to(self.box).align_to(self.box, LEFT).shift(RIGHT * 0.3)

    def say(self, text):
        """Fade the old text out and the new one in; a shape-to-shape transform
        between two texts smears the glyphs for the whole step."""
        old, self.text = self.text, self.place(text)
        return AnimationGroup(FadeOut(old, run_time=0.2), FadeIn(self.text))
