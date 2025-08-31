# Jour 33 – Mini-projet : sauvegarde de données 💾

## 🎯 Objectifs
- Appliquer exceptions et fichiers dans un projet concret

## 📘 Projet
Créer un gestionnaire de notes qui sauvegarde les entrées dans un fichier.

```python
notes = []

while True:
    note = input("Entre une note (ou 'stop') : ")
    if note == "stop":
        break
    try:
        notes.append(float(note))
    except ValueError:
        print("Entrée invalide.")

with open("notes.txt", "w") as f:
    for n in notes:
        f.write(str(n) + "\n")

print("Notes sauvegardées.")
```

## 📝 Défis supplémentaires
1. Lire le fichier ensuite et calculer la moyenne des notes.  
2. Gérer le cas où le fichier est vide.  
