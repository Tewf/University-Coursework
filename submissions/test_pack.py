"""Tests for pack.py: each refusal it promises, and one archive it builds. Run: pytest submissions/"""

import json
import zipfile

import pack


def notebook(counts, error=False):
    """A minimal notebook whose code cells carry the given execution counts."""
    cells = [{"cell_type": "code", "source": ["x = 1"], "execution_count": n,
              "outputs": [{"output_type": "error"}] if error else []} for n in counts]
    return json.dumps({"cells": cells, "metadata": {}, "nbformat": 4, "nbformat_minor": 5})


def project(tmp_path, files, key=None):
    """Write files (relative path -> text) under tmp_path, and a .env when key is given."""
    for rel, text in files.items():
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_text(text)
    if key:
        (tmp_path / ".env").write_text(f"TMDB_API_KEY={key}\n")
    return tmp_path


def manifest(files, pending=None):
    return {"archive": "PAIR", "M2": {"files": files, "pending": pending or {}}}


def test_a_clean_milestone_passes_and_builds(tmp_path):
    root = project(tmp_path, {"card.md": "text", "nb.ipynb": notebook([1, 2])})
    m = manifest(["card.md", "nb.ipynb"])
    assert pack.problems("M2", m, root) == []
    out = pack.build("M2", m, root, tmp_path / "dist")
    assert sorted(zipfile.ZipFile(out).namelist()) == ["PAIR/card.md", "PAIR/nb.ipynb"]


def test_a_missing_file_names_its_issue(tmp_path):
    found = pack.problems("M2", manifest(["report.pdf"], {"report.pdf": "issue #13"}), project(tmp_path, {}))
    assert found == ["report.pdf: missing (issue #13)"]


def test_data_env_and_parquet_are_refused(tmp_path):
    root = project(tmp_path, {"data/raw/x.csv": "", ".env": "", "y.parquet": ""})
    found = pack.problems("M2", manifest(["data/raw/x.csv", ".env", "y.parquet"]), root)
    assert len(found) == 3


def test_the_key_from_env_is_refused(tmp_path):
    root = project(tmp_path, {"card.md": "the key is abc123secret"}, key="abc123secret")
    assert pack.problems("M2", manifest(["card.md"]), root) == ["card.md: contains an API key"]


def test_any_api_key_in_a_url_is_refused(tmp_path):
    root = project(tmp_path, {"log.json": "https://x?api_key=" + "a" * 32})
    assert pack.problems("M2", manifest(["log.json"]), root) == ["log.json: contains an API key"]


def test_a_notebook_run_out_of_order_is_refused(tmp_path):
    root = project(tmp_path, {"nb.ipynb": notebook([21, None, 3])})
    assert "top to bottom" in pack.problems("M2", manifest(["nb.ipynb"]), root)[0]


def test_a_notebook_with_an_error_is_refused(tmp_path):
    root = project(tmp_path, {"nb.ipynb": notebook([1, 2], error=True)})
    assert pack.problems("M2", manifest(["nb.ipynb"]), root) == ["nb.ipynb: a cell ended in an error"]
