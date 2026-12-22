# Kinyarwanda Seller

A seller that learns from your files and answers customer questions.
Run all commands from inside this `seller` folder.

## Use it

```
py learn.py data/products.txt   # teach the seller a file (it remembers it)
py ask.py                       # chat with the seller (type q to quit)
```

## Folders

| Folder / file | What it is |
|---------------|-----------|
| `ask.py`, `learn.py` | The two commands you run |
| `data/` | Your raw files to teach (one topic per paragraph, blank line between topics) |
| `storage/memory.json` | What the seller remembers. Created by `learn.py` |
| `brain/chunker.py` | Cuts a file into chunks |
| `brain/search.py` | Finds the chunk that best matches a question |
| `brain/memory.py` | Saves and loads the seller's memory |

## Rules for data files

- One topic per paragraph, with a blank line between paragraphs.
- Add the other words customers use (for example "delivery" next to "kohereza").
