"""Step 1: read a text file and cut it into chunks (one chunk per paragraph)."""
from pathlib import Path


def load_chunks(path):
    text = Path(path).read_text(encoding="utf-8")
    # Lines starting with # are comments for humans: the seller ignores them.
    text = "\n".join(l for l in text.splitlines() if not l.lstrip().startswith("#"))
    # A blank line separates paragraphs. Each paragraph becomes one chunk.
    parts = text.split("\n\n")
    chunks = [p.strip() for p in parts if p.strip()]
    return chunks


if __name__ == "__main__":
    chunks = load_chunks(Path(__file__).parent.parent / "data" / "products.txt")
    print(f"Number of chunks: {len(chunks)}\n")
    for i, c in enumerate(chunks):
        print(f"[{i}] {c}\n")
