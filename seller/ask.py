"""Ask the seller questions. Type a question, press Enter, get the best matching chunk."""
from brain.memory import load_memory
from brain.search import search

chunks = [item["text"] for item in load_memory()]
if not chunks:
    print("The seller's memory is empty. Teach it first:  py learn.py data/products.txt")
    raise SystemExit
print(f"Remembering {len(chunks)} chunks. Type a question (or 'q' to quit).\n")

while True:
    question = input("You: ").strip()
    if question.lower() in ("q", "quit", "exit"):
        break
    if not question:
        continue
    score, i, _ = search(question, chunks, top_k=1)[0]
    if score < 4:
        print("Seller: Mbabarira, sinabyumvise. (Sorry, I did not understand.)\n")
    else:
        print(f"Seller: {chunks[i]}\n")
