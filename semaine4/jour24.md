# Jour 24 – Héritage et polymorphisme

## 🎯 Objectifs
- Comprendre l’héritage entre classes
- Redéfinir des méthodes (polymorphisme)

## 📘 Cours
Une classe peut hériter d’une autre.

```python
class Animal:
    def parler(self):
        print("Cet animal fait un bruit.")

class Chien(Animal):
    def parler(self):
        print("Wouf !")

class Chat(Animal):
    def parler(self):
        print("Miaou !")

a = [Chien(), Chat()]
for animal in a:
    animal.parler()
```

## 📝 Exercices
1. Crée une classe `Vehicule` puis des sous-classes `Voiture` et `Velo`.  
2. Redéfinis une méthode `decrire()`.  
3. Crée une liste d’objets et appelle la méthode pour chacun.  

## 🔗 Ressources
- [Real Python – Inheritance](https://realpython.com/inheritance-composition-python/)
