"""Teach the seller a file:   py learn.py data/products.txt"""
import sys

from brain.memory import learn_file

if len(sys.argv) < 2:
    print("Usage: py learn.py <file.txt>")
    sys.exit(1)

added, total = learn_file(sys.argv[1])
print(f"Learned {added} new chunks. The seller now remembers {total} chunks in total.")
