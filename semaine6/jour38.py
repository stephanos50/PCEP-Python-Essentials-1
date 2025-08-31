# Jour 38 – Mini-projet: lire tous les .txt
import os
for fn in os.listdir("."):
    if fn.endswith(".txt"):
        with open(fn) as f:
            print(f"--- {fn} ---")
            print(f.read())
