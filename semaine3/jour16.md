# Jour 16 – Variables locales et globales

## 🎯 Objectifs
- Comprendre la portée (scope) des variables
- Différencier locales et globales

## 📘 Cours
Une variable créée dans une fonction est **locale**.  
Une variable créée en dehors est **globale**.

```python
x = 10  # globale

def f():
    x = 5  # locale
    print("Dans f :", x)

f()
print("En dehors :", x)
```

## 📝 Exercices
1. Crée une variable globale et une fonction qui affiche une locale du même nom.  
2. Utilise le mot-clé `global` pour modifier une variable globale.  
3. Expérimente avec plusieurs fonctions utilisant des variables différentes.  

## 🔗 Ressources
- [Real Python – Functions](https://realpython.com/defining-your-own-python-function/)
