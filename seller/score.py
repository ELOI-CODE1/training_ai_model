"""The exam. Runs every question through the seller and prints a score.

   py score.py                    uses data/questions.txt and data/labels.txt
   py score.py other_questions.txt
"""
import sys
from pathlib import Path

from brain.memory import load_memory
from brain.search import best_matches

DATA = Path(__file__).parent / "data"


def read_pairs(path):
    """Read lines like 'left -> right', skipping blank lines and # comments."""
    pairs = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "->" not in line:
            continue
        left, right = line.split("->", 1)
        pairs.append((left.strip(), right.strip()))
    return pairs


def judge(label, matches, chunks, label_words):
    """Return (is_correct, what_the_seller_did) for one question."""
    if not matches:
        did = "no answer"
    elif len(matches) > 1:
        did = f"{len(matches)} answers"
    else:
        did = "answered: " + chunks[matches[0]][:45] + "..."

    if label == "none":
        return not matches, did
    if label == "vague":
        return len(matches) != 1, did
    word = label_words[label].lower()
    return len(matches) == 1 and word in chunks[matches[0]].lower(), did


def main():
    chunks = [item["text"] for item in load_memory()]
    if not chunks:
        sys.exit("The seller's memory is empty. Teach it first:  py learn.py data/products.txt")
    label_words = dict(read_pairs(DATA / "labels.txt"))
    q_path = sys.argv[1] if len(sys.argv) > 1 else DATA / "questions.txt"
    questions = read_pairs(q_path)

    by_label, failures = {}, []
    for question, label in questions:
        if label not in ("none", "vague") and label not in label_words:
            sys.exit(f"Unknown label '{label}' in your questions. Add it to data/labels.txt")
        ok, did = judge(label, best_matches(question, chunks), chunks, label_words)
        right, total = by_label.get(label, (0, 0))
        by_label[label] = (right + ok, total + 1)
        if not ok:
            failures.append((question, label, did))

    correct = sum(r for r, _ in by_label.values())
    print(f"\nSCORE: {correct} / {len(questions)} correct  ({100 * correct / len(questions):.0f}%)\n")
    print("By label:")
    for label, (r, t) in sorted(by_label.items()):
        print(f"  {label:10s} {r}/{t}")
    if failures:
        print("\nMistakes:")
        for question, label, did in failures:
            print(f"  '{question}'   expected: {label}   seller: {did}")


if __name__ == "__main__":
    main()
