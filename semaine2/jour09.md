# Jour 9 – Tuples et Sets

## 🎯 Objectifs
- Découvrir les tuples (immutables)
- Comprendre les sets (ensembles uniques)

## 📘 Cours
### Tuples
```python
coord = (10, 20)
print(coord[0])  # 10
# coord[0] = 30  ❌ erreur car tuple = immutable
```

### Sets
```python
nombres = {1, 2, 3, 3}
print(nombres)  # {1, 2, 3} pas de doublons

nombres.add(4)
nombres.remove(2)
```

## 📝 Exercices
1. Crée un tuple avec ton prénom et ton âge.  
2. Crée un set de nombres avec des doublons et affiche le résultat.  
3. Ajoute un élément dans le set puis supprime-le.  

## 🔗 Ressources
- [W3Schools – Tuples](https://www.w3schools.com/python/python_tuples.asp)
- [W3Schools – Sets](https://www.w3schools.com/python/python_sets.asp)
