# Jour 22 – Introduction aux classes et objets

## 🎯 Objectifs
- Comprendre ce qu’est une classe et un objet
- Créer une classe simple en Python

## 📘 Cours
Une **classe** est un modèle, un **objet** est une instance de cette classe.

```python
class Personne:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age

    def saluer(self):
        print(f"Bonjour, je m'appelle {self.nom} et j'ai {self.age} ans.")

p1 = Personne("Alice", 25)
p1.saluer()
```

## 📝 Exercices
1. Crée une classe `Animal` avec `nom` et `espece`.  
2. Ajoute une méthode `parler()`.  
3. Instancie plusieurs objets et appelle leur méthode.  

## 🔗 Ressources
- [W3Schools – Classes](https://www.w3schools.com/python/python_classes.asp)
