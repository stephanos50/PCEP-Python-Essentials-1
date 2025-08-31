# Jour 31 – Pratique fichiers
path = "notes.txt"
try:
    with open(path) as f:
        for i, line in enumerate(f,1):
            print(i, line.strip())
except FileNotFoundError:
    print("Fichier introuvable:", path)
