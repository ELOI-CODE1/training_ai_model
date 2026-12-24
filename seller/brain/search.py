"""Step 2: find the chunks that best match a question, by counting shared words."""
import math
import re
from collections import Counter
from functools import lru_cache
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


def best_matches_counting(question, chunks, min_score=4, closeness=0.85):
    """The OLD method: count shared letter pieces. Kept for comparison."""
    results = search(question, chunks, top_k=len(chunks))
    top_score = results[0][0]
    if top_score < min_score:
        return []
    return [i for score, i, _ in results if score >= top_score * closeness]


# ---- The weighted method (Step 3) -------------------------------------------------
# A letter piece found in few chunks (like 'e37' from 'E37S') says a lot.
# A piece found in many chunks (like 'ra>') says almost nothing.
# These three numbers were chosen with the practice questions (data/questions_labeled.txt),
# in the middle of a range where many settings gave similar scores.
MIN_COVERAGE = 0.4    # the best chunk must explain at least 40% of the question, else "I don't know"
CLOSENESS = 0.9       # chunks within 90% of the best score count as a tie (shown together)
UNSEEN_WEIGHT = 0.75  # question pieces found in NO chunk count as unexplained (0 to 1)


@lru_cache(maxsize=4)
def _index(chunks):
    """Work out piece weights from the chunks themselves. Recomputed when the memory changes,
    so the weights adapt automatically as the seller learns new files."""
    chunk_grams = [grams(c) for c in chunks]
    in_how_many = Counter(p for g in chunk_grams for p in g)
    weight = {p: math.log(len(chunks) / n) for p, n in in_how_many.items()}
    return chunk_grams, weight, math.log(max(len(chunks), 2))


def best_matches(question, chunks, min_coverage=MIN_COVERAGE, closeness=CLOSENESS,
                 unseen_weight=UNSEEN_WEIGHT):
    """Return the best chunk plus any near-tie. Returns [] when nothing explains
    enough of the question."""
    chunk_grams, weight, top_weight = _index(tuple(chunks))
    q = grams(question)
    total = sum(weight.get(p, unseen_weight * top_weight) for p in q)
    if not q or total <= 0:
        return []
    scores = [sum(weight[p] for p in q & g) / total for g in chunk_grams]  # 0.0 .. 1.0
    best = max(scores)
    if best < min_coverage:
        return []
    return [i for i, s in enumerate(scores) if s >= best * closeness]


if __name__ == "__main__":
    chunks = load_chunks(Path(__file__).parent.parent / "data" / "products.txt")
    questions = [
        "Samsung igura angahe?",
        "kohereza muri Kigali ni angahe?",
        "Nakwishyura nte?",
        "Mukora ku cyumweru?",
    ]
    for q in questions:
        print("Question:", q)
        for score, i, shared in search(q, chunks):
            print(f"   score={score}  chunk[{i}]  shared words={sorted(shared)}")
        print()
