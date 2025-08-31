# Jour 11 – List Comprehensions

## 🎯 Objectifs
- Créer des listes en une seule ligne avec une **comprehension**

## 📘 Cours
Les **list comprehensions** permettent de générer des listes de manière concise.

```python
carrés = [x**2 for x in range(5)]
print(carrés)  # [0, 1, 4, 9, 16]

pairs = [x for x in range(10) if x % 2 == 0]
print(pairs)   # [0, 2, 4, 6, 8]
```

## 📝 Exercices
1. Crée une liste contenant les cubes des nombres de 0 à 5.  
2. Crée une liste avec uniquement les voyelles d’une chaîne donnée.  
3. Crée une liste des multiples de 3 entre 1 et 30.  

## 🔗 Ressources
- [Real Python – List Comprehensions](https://realpython.com/list-comprehensions-python/)
