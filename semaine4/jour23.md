# Jour 23 – Attributs et méthodes

## 🎯 Objectifs
- Différencier attributs et méthodes
- Utiliser `self` correctement

## 📘 Cours
Les **attributs** sont des variables liées à l’objet.  
Les **méthodes** sont des fonctions définies dans la classe.

```python
class Voiture:
    def __init__(self, marque, modele):
        self.marque = marque
        self.modele = modele

    def description(self):
        return f"Voiture : {self.marque} {self.modele}"

v = Voiture("Tesla", "Model 3")
print(v.description())
```

## 📝 Exercices
1. Crée une classe `Livre` avec `titre` et `auteur`.  
2. Ajoute une méthode `afficher()` qui affiche le titre et l’auteur.  
3. Instancie un objet et appelle la méthode.  

## 🔗 Ressources
- [Real Python – OOP Basics](https://realpython.com/python3-object-oriented-programming/)
