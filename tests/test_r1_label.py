import csv
import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parents[1] / "scripts" / "r1_label.py"
spec = importlib.util.spec_from_file_location("r1_label", SCRIPT)
r1_label = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r1_label)

FIELDS = ["snope_id", "parent_id", "target_text", "snope_text", "label", "seconds", "notes"]
TEXT = 'line one\n\n> quoted, "with" commas\r\nNone'


@pytest.fixture
def path(tmp_path):
    path = tmp_path / "pilot.csv"
    rows = [{"snope_id": f"s{i}", "parent_id": f"t1_{i}", "target_text": TEXT, "snope_text": TEXT,
             "label": "", "seconds": "", "notes": ""} for i in range(3)]
    r1_label.save(path, FIELDS, rows)
    return path


def run(monkeypatch, path, answers):
    """Answer each prompt in turn. The clock moves 10 seconds at every prompt."""
    clock = [0.0]
    answers = iter(answers)

    def answer(prompt):
        clock[0] += 10
        reply = next(answers)
        if isinstance(reply, type):
            raise reply
        return reply

    monkeypatch.setattr("builtins.input", answer)
    monkeypatch.setattr(r1_label.time, "monotonic", lambda: clock[0])
    r1_label.label_rows(path)


def read(path):
    with open(path, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def test_labels_are_written_and_text_is_unchanged(monkeypatch, path):
    before = read(path)
    run(monkeypatch, path, ["5", "", "6", "not sure", "1", ""])
    after = read(path)
    assert [row["label"] for row in after] == ["Correction", "Unspecified", "Deleted-Admin"]
    assert [row["notes"] for row in after] == ["", "not sure", ""]
    for old, new in zip(before, after):
        for field in ("snope_id", "parent_id", "target_text", "snope_text"):
            assert old[field] == new[field]


def test_time_stops_at_the_label_not_the_note(monkeypatch, path):
    run(monkeypatch, path, ["5", "a long note", "q"])
    assert read(path)[0]["seconds"] == "10.0"


def test_invalid_key_asks_again_and_keeps_timing(monkeypatch, path):
    run(monkeypatch, path, ["7", "", "3", "", "q"])
    assert (read(path)[0]["label"], read(path)[0]["seconds"]) == ("Off-target", "30.0")


def test_quit_then_resume(monkeypatch, path):
    run(monkeypatch, path, ["5", "", "q"])
    assert [row["label"] for row in read(path)] == ["Correction", "", ""]
    run(monkeypatch, path, ["4", "", "q"])
    assert [row["label"] for row in read(path)] == ["Correction", "Target-induced", ""]


def test_interrupt_keeps_earlier_labels(monkeypatch, path):
    with pytest.raises(KeyboardInterrupt):
        run(monkeypatch, path, ["5", "", "6", KeyboardInterrupt])
    assert [row["label"] for row in read(path)] == ["Correction", "", ""]
