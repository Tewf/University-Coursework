"""Builds web/answers.json for the SQL page: one aggregation query per
practical, answered by the practical's own database, plus the counts the
page states under its hero.

Run from the repository root (paths come from this file, so the working
directory does not matter):

    python3 Bachelor/SecondSemestreLanguage/SQL/web/build.py

Python 3 standard library only. The databases are opened read-only, so a run
cannot change them, and the output is deterministic: a rebuild writes the
same bytes.
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

UNIT = Path(__file__).resolve().parents[1]
OUT = UNIT / "web" / "answers.json"

# TP01 and TP03 are answered by their practical's own query, lifted from the
# .sql file. TP02's own aggregations (questions 11 and 12) group employees
# under their manager, which puts names on the axis; this one groups the same
# table by job instead, so the labels stay roles.
TP02_QUERY = """SELECT JOB, ROUND(AVG(SAL), 1) AS salaire_moyen
FROM EMP
GROUP BY JOB"""


def statements(text):
    """The SQL statements of a .sql file: -- comments dropped, then split on
    ';' (no statement in these files carries a ';' inside a string)."""
    without_comments = "\n".join(line.split("--", 1)[0] for line in text.splitlines())
    return [s for s in without_comments.split(";") if s.strip()]


def query_from(path, marker):
    """The first statement in `path` holding `marker`, as clean text."""
    for stmt in statements(path.read_text(encoding="utf-8")):
        if marker in stmt:
            return "\n".join(line.rstrip() for line in stmt.strip().splitlines())
    raise LookupError(f"no statement with {marker!r} in {path}")


def read_only(db):
    """A connection that can answer but not change the database."""
    return sqlite3.connect(f"file:{db}?mode=ro", uri=True)


def run(db, sql):
    con = read_only(db)
    try:
        return con.execute(sql).fetchall()
    finally:
        con.close()


def tables(db):
    """{table: row count} for one database file."""
    con = read_only(db)
    try:
        names = [r[0] for r in con.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name")]
        return {n: con.execute(f'SELECT COUNT(*) FROM "{n}"').fetchone()[0] for n in names}
    finally:
        con.close()


def build():
    bazard = UNIT / "bd" / "le_grand_bazard.db"
    employes = UNIT / "bd" / "les_employes.db"
    voyages = UNIT / "bd" / "agence_de_voyages.db"

    tp01 = query_from(UNIT / "tp01.sql", "GROUP BY COULEUR")
    tp03 = query_from(UNIT / "tp03.sql", "SUM(ETAPE.DUREE)")

    # one row per colour, job and circuit, longest bar first; question 4.1
    # returns four columns and the figure charts the last, the summed duration
    colours = sorted(run(bazard, tp01), key=lambda r: (-r[1], r[0]))
    employees = run(employes, "SELECT COUNT(*) FROM EMP")[0][0]
    jobs = sorted(run(employes, TP02_QUERY), key=lambda r: (-r[1], r[0]))
    days = sorted(((f"circuit {row[0]}", row[-1]) for row in run(voyages, tp03)),
                  key=lambda r: (-r[1], r[0]))

    all_tables = {db: tables(db) for db in (bazard, employes, voyages)}
    rows_total = sum(sum(t.values()) for t in all_tables.values())
    table_total = sum(len(t) for t in all_tables.values())
    sql_lines = sum(len((UNIT / f"tp0{i}.sql").read_text(encoding="utf-8").splitlines())
                    for i in range(1, 5))

    queries = [
        {
            "button": "TP01 products by colour",
            "axis": "products",
            "decimals": 0,
            "sql": tp01,
            "cap": "Question 11 of tp01.sql, run on bd/le_grand_bazard.db. The figure "
                   "reads the answer from web/answers.json, which web/build.py writes.",
            "status": f"{sum(v for _, v in colours)} products in {len(colours)} colours; "
                      f"{colours[0][0]} is the most common with {colours[0][1]}.",
            "rows": [{"label": label, "value": value} for label, value in colours],
        },
        {
            "button": "TP02 mean salary by job",
            "axis": "mean salary",
            "decimals": 1,
            "sql": TP02_QUERY,
            "cap": "Written by web/build.py on the practical's own table: tp02.sql groups "
                   "its questions 11 and 12 by manager, and this keeps the labels as "
                   "roles. Run on bd/les_employes.db; the figure reads web/answers.json.",
            "status": f"{employees} employees in {len(jobs)} jobs; mean "
                      f"salaries run from {jobs[-1][1]:.1f} to {jobs[0][1]:.1f}.",
            "rows": [{"label": label, "value": value} for label, value in jobs],
        },
        {
            "button": "TP03 days per circuit",
            "axis": "days",
            "decimals": 0,
            "sql": tp03,
            "cap": "Question 4.1 of tp03.sql, run on bd/agence_de_voyages.db. The figure "
                   "reads the answer from web/answers.json, which web/build.py writes.",
            "status": f"{len(days)} circuits from {days[-1][1]} to {days[0][1]} days; "
                      f"{days[0][0]} is the longest at {days[0][1]} days.",
            "rows": [{"label": label, "value": value} for label, value in days],
        },
    ]

    stats = [
        {"v": str(rows_total),
         "k": f"rows across the three databases the practicals query, {table_total} tables in all",
         "src": "bd/, counted by web/build.py"},
        {"v": str(sql_lines),
         "k": "lines of SQL across the four practicals",
         "src": "tp01.sql to tp04.sql"},
        {"v": str(sum(v for _, v in colours)),
         "k": f"products in {len(colours)} colours, the table the first practical groups",
         "src": "bd/le_grand_bazard.db"},
    ]

    OUT.write_text(json.dumps({"stats": stats, "queries": queries}, indent=2,
                              ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(UNIT)}: {len(queries)} queries, {rows_total} rows counted")


if __name__ == "__main__":
    build()
