# Running Prolog, Datalog and ASP

What every lab of this course shares: the two interpreters, their commands, and
the editor setup. Each lab's README lists its own files and queries.

| Language | Tool | Needs | Comes from |
|---|---|---|---|
| Prolog, Datalog | SWI-Prolog, `swipl` | 9 or later | the system package (`apt install swi-prolog`) |
| ASP, Datalog | clingo | 5.5 or later | the `m1ai` env: `conda activate m1ai` |

## Prolog

```bash
swipl facts.pl rules.pl          # load the files, then ask at the ?- prompt
swipl -q -g 'findall(X, p(X), L), print(L), nl' -t halt facts.pl rules.pl   # one shot
```

| At `?-` | Does |
|---|---|
| `goal.` | asks; `;` gives the next answer, Enter stops |
| `make.` | reloads every file changed since it was loaded |
| `trace, goal.` | steps through the proof: Enter goes on, `s` skips a call, `a` aborts |
| `listing(p).` | prints the clauses of `p` as loaded |
| Ctrl-C, then `a` | aborts a query that loops |
| `halt.` | quits; Ctrl-D does too |

`swipl` reads its options only before the first file; anything after goes to
the program.

## Datalog

No separate tool: a Datalog program is Prolog without function symbols, and
both engines here evaluate it to its least model.

- **SWI-Prolog with tabling.** `:- table ancestor/2.` above the predicate
  makes left recursion and cycles terminate, each answer given once. Lab 6,
  exercises 4 and 5.
- **clingo.** Without choice rules or `not`, a program has exactly one answer
  set, its least model: `clingo program.lp` prints every derived fact, and
  `#show ancestor/2.` keeps one predicate.

## ASP

```bash
clingo facts.lp rules.lp 0                # every answer set (default: the first)
clingo facts.lp rules.lp 0 --opt-mode=optN   # every optimal one
clingo facts.lp rules.lp -c k=2           # overrides #const k
clingo facts.lp rules.lp 0 --enum-mode=brave # union of the answer sets; cautious: intersection
```

With no `clingo` command, `python -m clingo` takes the same arguments.

## In VS Code

| Extension | ID | Gives |
|---|---|---|
| New-VSC-Prolog | `AmauryRabouan.new-vsc-prolog` | Prolog highlighting, errors underlined as you type, go to definition |
| Clingo for VSCode | `ffrankreiter.answer-set-programming-language-support` | runs clingo on the open `.lp` file, answers in an ASP panel |
| ASP syntax highlighter | `abelcour.asp-syntax-highlight` | `.lp` highlighting, which the one above relies on |

`.vscode/extensions.json` recommends all three, so VS Code offers them on a new
machine. `.vscode/settings.json` opens `.pl` as Prolog, not Perl, and turns
format-on-save off for Prolog so saving never rewrites a file's layout.

- **Prolog.** `F8` / `Shift+F8` jump between errors. `Alt+X L` loads the open
  file into a `swipl` terminal, `Alt+X Q` asks the goal under the cursor. Both
  load that file alone, so for rules over separate facts, use the terminal.
- **ASP.** Right-click in an `.lp` file: *Compute all Answer Sets*
  (`Ctrl+Shift+A`) or *the first* (`Ctrl+Shift+X`, which inside `.lp` files
  replaces the Extensions shortcut). The gear in the ASP panel adds the other
  files, constants such as `k=2` and arguments such as `--opt-mode=optN`. It
  runs its own clingo, compiled to WebAssembly; *Use PATH Clingo* in the
  settings switches to the installed one.
