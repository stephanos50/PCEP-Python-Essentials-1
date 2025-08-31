# Jour 10 – Dictionnaires

## 🎯 Objectifs
- Comprendre la structure clé/valeur
- Savoir accéder, modifier et parcourir un dictionnaire

## 📘 Cours
Un **dictionnaire** stocke des données sous forme `clé: valeur`.

```python
etudiant = {"nom": "Alice", "age": 22, "ville": "Paris"}
print(etudiant["nom"])   # Alice

etudiant["age"] = 23     # modifier
etudiant["email"] = "alice@test.com"  # ajouter

for cle, valeur in etudiant.items():
    print(cle, ":", valeur)
```

## 📝 Exercices
1. Crée un dictionnaire pour un livre avec `titre`, `auteur`, `année`.  
2. Ajoute une clé `pages`.  
3. Parcours le dictionnaire et affiche toutes les clés et valeurs.  

## 🔗 Ressources
- [W3Schools – Dictionaries](https://www.w3schools.com/python/python_dictionaries.asp)
