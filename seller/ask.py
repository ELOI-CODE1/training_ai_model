"""Ask the seller questions. Type a question, press Enter, get the best matching chunk."""
from brain.memory import load_memory
from brain.search import best_matches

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
    matches = best_matches(question, chunks)
    if not matches:
        print("Seller: Mbabarira, sinabyumvise. (Sorry, I did not understand.)\n")
    elif len(matches) == 1:
        print(f"Seller: {chunks[matches[0]]}\n")
    else:
        print("Seller: Ndabona hari ibisubizo birenze kimwe: (I found more than one possible answer:)")
        for i in matches:
            print(f"  - {chunks[i]}")
        print()
