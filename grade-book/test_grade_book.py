import pytest
from grade_book import (
    grade_for_score,
    average_score,
    parseline,
    load_scores,
    highest,
    lowest,
    report,
)

SCORES = {"Ali": 85, "Sara": 92, "Hamza": 58, "Ayesha": 74, "Bilal": 90}


# ---------- grade_for_score ----------
@pytest.mark.parametrize("score, expected", [
    (100, "A"), (90, "A"), (89, "B"), (80, "B"), (79, "C"),
    (70, "C"), (69, "D"), (60, "D"), (59, "F"), (0, "F"),
])
def test_grade_for_score(score, expected):
    assert grade_for_score(score) == expected


@pytest.mark.parametrize("bad_score", [-1, 101])
def test_grade_for_score_rejects_out_of_range(bad_score):
    with pytest.raises(ValueError):
        grade_for_score(bad_score)


# ---------- average_score ----------
def test_average_score():
    assert average_score(SCORES) == pytest.approx(79.8)


def test_average_score_empty():
    assert average_score({}) == 0.0


# ---------- parseline ----------
def test_parseline():
    assert parseline("Ali,85") == ("Ali", 85)


def test_parseline_strips_spaces():
    assert parseline(" Ali , 85 ") == ("Ali", 85)


@pytest.mark.parametrize("bad_line", [
    "Ali85", "Ali,abc", ",85", "Ali,85,extra", "Ali,101", "Ali,-5",
])
def test_parseline_rejects_bad_lines(bad_line):
    with pytest.raises(ValueError):
        parseline(bad_line)
# ---------- highest and lowest ----------
def test_highest():
    assert highest(SCORES) == ("Sara", 92)


def test_lowest():
    assert lowest(SCORES) == ("Hamza", 58)


def test_highest_empty_raises():
    with pytest.raises(ValueError):
        highest({})


def test_lowest_empty_raises():
    with pytest.raises(ValueError):
        lowest({})


# ---------- load_scores ----------
def test_load_scores(tmp_path):
    f = tmp_path / "scores.txt"
    f.write_text("Ali,85\n\nSara,92\n")
    assert load_scores(f) == {"Ali": 85, "Sara": 92}


def test_load_scores_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_scores(tmp_path / "missing.txt")


def test_load_scores_bad_line_mentions_line_number(tmp_path):
    f = tmp_path / "scores.txt"
    f.write_text("Ali,85\nSara,abc\n")
    with pytest.raises(ValueError, match="Line 2"):
        load_scores(f)


def test_load_scores_duplicate_name(tmp_path):
    f = tmp_path / "scores.txt"
    f.write_text("Ali,85\nAli,90\n")
    with pytest.raises(ValueError, match="duplicate"):
        load_scores(f)


# ---------- report ----------
def test_report():
    scores = {"Ali": 85, "Hamza": 58}
    expected = (
        "Ali: 85 (B)\n"
        "Hamza: 58 (F)\n"
        "Average: 71.50\n"
        "Highest: Ali (85)\n"
        "Lowest: Hamza (58)"
    )
    assert report(scores) == expected


def test_report_empty():
    assert report({}) == "No scores found."