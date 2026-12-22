"""Step 2: find the chunks that best match a question, by counting shared words."""
import re
from pathlib import Path

from brain.chunker import load_chunks


def words(text):
    """Lowercase the text and split it into a set of words (no punctuation)."""
    text = text.lower().replace("’", "'")
    return set(re.findall(r"[a-z0-9']+", text))


def grams(text, n=3):
    """Cut every word into overlapping n-letter pieces: 'wishyura' -> wis, ish, shy, ..."""
    pieces = set()
    for w in words(text):
        w = f"<{w}>"  # mark the start and end of the word
        for k in range(len(w) - n + 1):
            pieces.add(w[k:k + n])
    return pieces


def search(question, chunks, top_k=2):
    q_words = grams(question)
    scored = []
    for i, chunk in enumerate(chunks):
        shared = q_words & grams(chunk)  # letter pieces that appear in both
        scored.append((len(shared), i, shared))
    scored.sort(reverse=True)  # highest score first
    return scored[:top_k]


if __name__ == "__main__":
    chunks = load_chunks(Path(__file__).parent.parent / "data" / "products.txt")
    questions = [
        "Samsung igura angahe?",
        "Mwohereza muri Kigali ni angahe?",
        "Nakwishyura nte?",
        "Mukora ku cyumweru?",
    ]
    for q in questions:
        print("Question:", q)
        for score, i, shared in search(q, chunks):
            print(f"   score={score}  chunk[{i}]  shared words={sorted(shared)}")
        print()
