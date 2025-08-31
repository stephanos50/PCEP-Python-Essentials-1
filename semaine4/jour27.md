# Jour 27 – Collections d’objets

## 🎯 Objectifs
- Manipuler plusieurs objets dans des structures

## 📘 Cours
On peut stocker des objets dans une liste ou un dictionnaire.

```python
class Etudiant:
    def __init__(self, nom):
        self.nom = nom

etudiants = [Etudiant("Alice"), Etudiant("Bob")]

for e in etudiants:
    print(e.nom)
```

## 📝 Exercices
1. Crée une liste de plusieurs `Livre` et affiche leurs titres.  
2. Crée un dictionnaire avec `nom → objet Etudiant`.  
3. Parcours la collection et affiche les infos.  
