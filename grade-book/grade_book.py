from pathlib import Path


def grade_for_score(score: int) -> str:
    if score < 0 or score > 100:
        raise ValueError(f"Score must be between 0 and 100, got {score}")
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"
    return grade


def average_score(scores: dict[str, int]) -> float:
    Sum = 0
    if scores != {}:
        for k, v in scores.items():
            Sum += v
        avg = Sum / len(scores)
    else:
        avg = 0.0
    return avg


def parseline(line: str) -> tuple[str, int]:
    parts = line.strip().split(",")
    if len(parts) != 2:
        raise ValueError(f"Invalid line format: '{line.strip()}'")

    name = parts[0].strip()
    score_text = parts[1].strip()

    if not name:
        raise ValueError(f"Missing name: '{line.strip()}'")

    try:
        score = int(score_text)
    except ValueError:
        raise ValueError(f"Score is not a whole number: '{score_text}'")

    if score < 0 or score > 100:
        raise ValueError(f"Score must be between 0 and 100: {score}")

    return name, score


def load_scores(path: Path) -> dict[str, int]:
    content = Path(path).read_text(encoding="utf-8")
    scores = {}

    for line_number, line in enumerate(content.splitlines(), start=1):
        if not line.strip():
            continue
        try:
            name, score = parseline(line)
        except ValueError as error:
            raise ValueError(f"Line {line_number}: {error}")
        if name in scores:
            raise ValueError(f"Line {line_number}: duplicate name '{name}'")
        scores[name] = score

    return scores


def highest(scores: dict[str, int]) -> tuple[str, int]:
    if not scores:
        raise ValueError("No scores to compare")
    return max(scores.items(), key=lambda item: item[1])


def lowest(scores: dict[str, int]) -> tuple[str, int]:
    if not scores:
        raise ValueError("No scores to compare")
    return min(scores.items(), key=lambda item: item[1])


def report(scores: dict[str, int]) -> str:
    if not scores:
        return "No scores found."

    lines = []
    for name in sorted(scores):
        score = scores[name]
        lines.append(f"{name}: {score} ({grade_for_score(score)})")

    top_name, top_score = highest(scores)
    low_name, low_score = lowest(scores)
    lines.append(f"Average: {average_score(scores):.2f}")
    lines.append(f"Highest: {top_name} ({top_score})")
    lines.append(f"Lowest: {low_name} ({low_score})")
    return "\n".join(lines)


def main() -> None:
    path_text = input("Path to scores file: ").strip()
    try:
        scores = load_scores(Path(path_text))
    except FileNotFoundError:
        print(f"File not found: {path_text}")
    except ValueError as error:
        print(f"Problem in file: {error}")
    else:
        print(report(scores))


if __name__ == "__main__":
    main()