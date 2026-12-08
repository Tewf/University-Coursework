#!/usr/bin/env python3
"""Rebuild web/huffman.json for the OOP page: the Huffman coding the folder's
own TM3 classes build from three of the folder's files, with the bit lengths
its code() method returns.

Run from the repository root:

    python3 Bachelor/Java/OOP/web/build.py

The exact method is the coursework's own program, not a reimplementation. The
driver below is compiled against the tracked TM3 sources and:

  - builds the real TM3.Huffman for each file and reads back its tree,
    dictionary and coded length through its public getters;
  - calls its private compteCaracteres by reflection, so the character counts
    and their HashMap iteration order are the program's own (that order is the
    order ListeTriee receives the leaves in, and it decides the tree's shape);
  - replays the merge loop with the same ListeTriee and checks that the
    rebuilt tree and dictionary are identical to Huffman's own, refusing to
    write anything if they differ.

This script then replays the same loop once more in Python from the recorded
counts, checks it against the tree the Java program printed, and writes the
JSON. The page replays it a third time in the browser: three agreements over
one recorded run, so the replayed figure is the measured one.

Only the Python 3 standard library is used; javac and java must be on PATH.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

UNIT = Path(__file__).resolve().parent.parent          # Bachelor/Java/OOP
TM3_SRC = UNIT / "TM" / "src"                          # the tracked sources to compile
OUTPUT = UNIT / "web" / "huffman.json"

# The files the page offers, and the short names the controls show.
INPUTS = [
    ("TM/src/TM3/Huffman.java", "Huffman.java"),
    ("TM/src/TM3/ListeTriee.java", "ListeTriee.java"),
    ("README.md", "README.md"),
]

DRIVER = r"""
import TM3.*;
import java.lang.reflect.Method;
import java.nio.file.*;
import java.util.*;

public class Dump {
    public static void main(String[] args) throws Exception {
        String text = Files.readString(Path.of(args[0]));
        Huffman h = new Huffman(text);

        Method m = Huffman.class.getDeclaredMethod("compteCaracteres", String.class);
        m.setAccessible(true);
        @SuppressWarnings("unchecked")
        Map<Character, Integer> counts = (Map<Character, Integer>) m.invoke(h, text);

        // rebuild exactly what initArbre does, from the same map, with the same ListeTriee
        ListeTriee liste = new ListeTriee();
        for (Map.Entry<Character, Integer> e : counts.entrySet())
            liste.add(new Feuille(e.getKey(), e.getValue()));
        while (liste.size() >= 2) {
            NoeudAbstrait n1 = liste.removeFirst();
            NoeudAbstrait n2 = liste.removeFirst();
            liste.add(new Noeud(n1.getPoids() + n2.getPoids(), n1, n2));
        }
        NoeudAbstrait rebuilt = liste.removeFirst();

        if (!canon(h.getArbre()).equals(canon(rebuilt)))
            throw new IllegalStateException("rebuilt tree differs from Huffman's own");
        if (!h.getDictionnaire().equals(codes(rebuilt, "")))
            throw new IllegalStateException("rebuilt dictionary differs from Huffman's own");

        System.out.println("length " + text.length());
        System.out.println("distinct " + counts.size());
        System.out.println("height " + h.getArbre().hauteur());
        System.out.println("coded " + h.code(text).length());
        for (Map.Entry<Character, Integer> e : counts.entrySet())
            System.out.println("count " + (int) e.getKey() + " " + e.getValue());
        System.out.println("tree " + canon(h.getArbre()));
        System.out.println("ok");
    }

    static String canon(NoeudAbstrait n) {
        if (n instanceof Feuille)
            return "L" + n.getPoids() + ":" + (int) ((Feuille) n).getCaractere();
        Noeud q = (Noeud) n;
        return "N" + n.getPoids() + "(" + canon(q.getGauche()) + "," + canon(q.getDroit()) + ")";
    }

    static Map<Character, String> codes(NoeudAbstrait n, String prefix) {
        Map<Character, String> out = new HashMap<>();
        n.fournitCodes(out, prefix);
        return out;
    }
}
"""


def run_driver(work: Path, source: Path) -> dict:
    """Run the compiled driver on one file and parse its answer."""
    r = subprocess.run(
        ["java", "-cp", str(work), "Dump", str(source)],
        capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        sys.exit(f"java Dump failed on {source}:\n{r.stderr[-2000:]}")
    out: dict = {"counts": []}
    for line in r.stdout.splitlines():
        if line.startswith("count "):
            _, cp, n = line.split()
            out["counts"].append((int(cp), int(n)))
        elif line.startswith("tree "):
            out["tree"] = line[5:]
        else:
            key, _, value = line.partition(" ")
            out[key] = value
    if "ok" not in out or "tree" not in out or "coded" not in out:
        sys.exit(f"driver did not finish cleanly on {source}")
    return out


def insert(trees: list[dict], node: dict) -> None:
    """ListeTriee.add: skip while strictly heavier, so equals keep their order."""
    i = 0
    while i < len(trees) and node["w"] > trees[i]["w"]:
        i += 1
    trees.insert(i, node)


def rebuild(counts: list[tuple[int, int]]) -> dict:
    """The merge loop of initArbre, from the recorded count order."""
    trees: list[dict] = []
    for cp, n in counts:
        insert(trees, {"w": n, "cp": cp})
    while len(trees) >= 2:
        a, b = trees.pop(0), trees.pop(0)
        insert(trees, {"w": a["w"] + b["w"], "l": a, "r": b})
    return trees[0]


def canon(node: dict) -> str:
    if "cp" in node:
        return f"L{node['w']}:{node['cp']}"
    return f"N{node['w']}({canon(node['l'])},{canon(node['r'])})"


def walk_codes(node: dict, prefix: str = "") -> dict[int, str]:
    if "cp" in node:
        return {node["cp"]: prefix}
    codes: dict[int, str] = {}
    codes.update(walk_codes(node["l"], prefix + "0"))
    codes.update(walk_codes(node["r"], prefix + "1"))
    return codes


def to_json(node: dict) -> list:
    """leaf: [weight, codepoint]; node: [weight, left, right]."""
    if "cp" in node:
        return [node["w"], node["cp"]]
    return [node["w"], to_json(node["l"]), to_json(node["r"])]


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="oop-huffman-") as tmp:
        work = Path(tmp)
        (work / "Dump.java").write_text(DRIVER, encoding="utf-8")
        r = subprocess.run(
            ["javac", "-encoding", "UTF-8", "-d", str(work),
             "-sourcepath", str(TM3_SRC), str(work / "Dump.java")],
            capture_output=True, text=True, timeout=240)
        if r.returncode != 0:
            sys.exit(f"javac failed:\n{r.stderr[-2000:]}")

        entries = []
        for rel, label in INPUTS:
            source = UNIT / rel
            measured = run_driver(work, source)

            tree = rebuild(measured["counts"])
            if canon(tree) != measured["tree"]:
                sys.exit(f"{rel}: the Python replay of the merge loop disagrees with the Java tree")
            codes = walk_codes(tree)
            coded = sum(n * len(codes[cp]) for cp, n in measured["counts"])
            if coded != int(measured["coded"]):
                sys.exit(f"{rel}: coded length {coded} from the tree disagrees with code()'s {measured['coded']}")
            length, distinct = int(measured["length"]), int(measured["distinct"])
            if distinct != len(measured["counts"]) or length != sum(n for _, n in measured["counts"]):
                sys.exit(f"{rel}: the recorded counts do not add up to the text")

            bits8, bits16 = 8 * length, 16 * length
            entries.append({
                "file": rel,
                "label": label,
                "length": length,
                "distinct": distinct,
                "height": int(measured["height"]),
                "coded": coded,
                "bits8": bits8,
                "bits16": bits16,
                "per_char": f"{coded / length:.1f}",
                "share8": f"{100 * coded / bits8:.1f}",
                "share16": f"{100 * coded / bits16:.1f}",
                "counts": measured["counts"],
                "tree": to_json(tree),
            })

    OUTPUT.write_text(json.dumps({"inputs": entries}, separators=(",", ":")) + "\n", encoding="utf-8")
    summary = ", ".join(e["label"] + ": " + e["per_char"] + " bits/char" for e in entries)
    print("wrote " + str(OUTPUT.relative_to(UNIT)) + " (" + summary + ")")


if __name__ == "__main__":
    main()
