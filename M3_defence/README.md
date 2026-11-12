# M3 defence

The 5-minute defence in the week 8 lab: the course pipeline applied to TMDB, one step per slide, presented by
Mohamed and Yousra. Each folder holds one kind of file.

| Folder or file | Holds | Use it to |
|---|---|---|
| [defence_questions.md](defence_questions.md) | who presents what, and the likely questions with their answers | prepare |
| [to_rehearse/](to_rehearse/) | the script, each slide beside its speaker's words; `project_explained.pdf`, the whole project from scratch with questions | rehearse, learn |
| [to_present/](to_present/) | the deck: `.slides.html` (S for notes, → to reveal), `.pdf` if there is no internet | present |
| [source/](source/) | the deck notebook, where the words are written, and the workflow figure's Graphviz source | edit |
| [build/](build/) | `build_slides.sh`, which rebuilds both output folders from the sources | rebuild |
| [checks/](checks/) | the deck checks (presentations family), the lesson check (learning family), and our answers | check |

To change a slide or what is said on it, edit the notes in `source/defence_slides.ipynb`, then run
`bash M3_defence/build/build_slides.sh`. Check with the standard's runner: `python3 <reader-ergonomics>/checks/run.py M3_defence`.
