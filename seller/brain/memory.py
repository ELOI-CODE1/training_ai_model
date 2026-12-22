"""The seller's memory: chunks saved in one file, so the original files are not needed."""
import json
from pathlib import Path

from brain.chunker import load_chunks

STORAGE_DIR = Path(__file__).parent.parent / "storage"
MEMORY_FILE = STORAGE_DIR / "memory.json"


def load_memory():
    if MEMORY_FILE.exists():
        return json.loads(MEMORY_FILE.read_text(encoding="utf-8"))
    return []  # empty memory: the seller knows nothing yet


def save_memory(items):
    STORAGE_DIR.mkdir(exist_ok=True)
    MEMORY_FILE.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")


def learn_file(path):
    """Read a file, cut it into chunks, and add the new ones to memory."""
    path = Path(path)
    items = load_memory()
    known = {item["text"] for item in items}
    added = 0
    for chunk in load_chunks(path):
        if chunk not in known:  # do not learn the same thing twice
            items.append({"text": chunk, "source": path.name})
            added += 1
    save_memory(items)
    return added, len(items)
