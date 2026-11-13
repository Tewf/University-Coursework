# M3 defence

The 5-minute defence in the week 8 lab, presented by both of us from one Canva deck. Yousra presents slides 1 to 5
(title, scope, datasets, cleaning); Mohamed presents slides 6 to 10 (itemsets, k-means, our check, lessons,
conclusion). Each folder holds one kind of file.

| Folder or file | Holds | Use it to |
|---|---|---|
| [defence_questions.md](defence_questions.md) | who presents what, and the likely questions with their answers | prepare |
| [to_present/](to_present/) | `defence_deck.pdf`, the ten slides; `slides/`, the same ten as images, to drop into Canva or show from any viewer; `reworked/`, a 9-slide variant with Yousra's part redrawn (PDF, images, PPTX with notes) | present |
| [to_rehearse/](to_rehearse/) | `defence_script.md` and `.pdf`, each slide beside its speaker's words; `defence_script_reworked.md`, the words of the reworked deck; `project_explained.pdf`, the whole project from scratch with questions | rehearse, learn |
| [source/](source/) | `slides_1-5_yousra/`, her Canva export as she sent it; `slides_6-10_mohamed/`, the charts and the layout of slides 6 to 10 with their photos; `reworked/`, the reworked slides 2 to 4 and the pipeline figure; `workflow.*`, the pipeline figure of the explanation | edit |
| [build/](build/) | `build_deck.sh`, which rebuilds `to_present/` and `to_rehearse/` from the sources | rebuild |
| [checks/](checks/) | the lesson check (learning family), the figure check (presentations family), and our answers | check |

The deck itself lives in Canva, where both of us edit it. Yousra's slides change there: export them again as PDF and
images into `source/slides_1-5_yousra/`. Mohamed's slides change here: edit `source/slides_6-10_mohamed/slides.py`
(the words) or `charts.py` (the figures), run `bash M3_defence/build/build_deck.sh`, and upload the new
`to_present/slides/06.jpg` to `10.jpg` to Canva. What is said is written in `to_rehearse/defence_script.md`.

**Why the presentations family's deck checks are gone.** They read slides as HTML, one `<section>` per slide, and a
Canva deck exported as images gives them nothing to read. The talk shape's rules were applied by hand to slides 6 to 10:

- each headline states the slide's claim;
- each slide holds under 40 words;
- every figure is labelled where it is read;
- every number is traced to the results tables, in the script's last table.

Check the rest with the standard's runner: `python3 <reader-ergonomics>/checks/run.py M3_defence`.
