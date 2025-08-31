# Jour 29 – Exceptions `try/except`

## 🎯 Objectifs
- Comprendre les erreurs en Python
- Utiliser `try/except` pour gérer les exceptions

## 📘 Cours
Une **exception** est une erreur détectée pendant l’exécution.  
On peut la gérer avec `try/except` :

```python
try:
    x = int("abc")
except ValueError:
    print("Erreur : ce n'est pas un entier.")
```

## 📝 Exercices
1. Écris un script qui demande un nombre et gère le cas où l’utilisateur entre du texte.  
2. Gère une division par zéro avec `ZeroDivisionError`.  
3. Ajoute un `else` qui s’exécute uniquement s’il n’y a pas d’erreur.  

## 🔗 Ressources
- [W3Schools – Exceptions](https://www.w3schools.com/python/python_try_except.asp)
