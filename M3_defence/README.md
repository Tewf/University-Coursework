# M3 defence

The 5-minute defence in the week 8 lab: the course pipeline applied to TMDB, one step per slide, presented by
Mohamed and Yousra. Each folder holds one kind of file.

| Folder or file | Holds | Use it to |
|---|---|---|
| [defence_questions.md](defence_questions.md) | who presents what, and the likely questions with their answers | prepare |
| [to_rehearse/](to_rehearse/) | the script: each slide beside its speaker's words (PDF, HTML, text) | rehearse |
| [to_present/](to_present/) | the deck: `.slides.html` (S for notes, → to reveal), `.pdf` if there is no internet | present |
| [source/](source/) | the deck notebook, where the words are written, and the workflow figure's Graphviz source | edit |
| [build/](build/) | `build_slides.sh`, which rebuilds both output folders from the source | rebuild |
| [checks/](checks/) | the presentations family's deck checks, and our answers to their questions | check |

To change a slide or what is said on it, edit the notes in `source/defence_slides.ipynb`, then run
`bash M3_defence/build/build_slides.sh`. Check with the standard's runner: `python3 <reader-ergonomics>/checks/run.py M3_defence`.
