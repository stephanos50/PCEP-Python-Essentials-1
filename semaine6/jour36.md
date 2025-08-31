# Jour 36 – Modules `os`, `sys`, `json`

## 🎯 Objectifs
- Découvrir des modules standards utiles
- Manipuler fichiers, système et données JSON

## 📘 Cours
### Module `os`
```python
import os
print(os.getcwd())  # répertoire courant
os.mkdir("test")    # créer un dossier
```

### Module `sys`
```python
import sys
print(sys.version)
```

### Module `json`
```python
import json
data = {"nom": "Alice", "age": 25}
with open("data.json", "w") as f:
    json.dump(data, f)
```

## 📝 Exercices
1. Affiche le répertoire courant avec `os`.  
2. Affiche la version de Python avec `sys`.  
3. Sauvegarde un dictionnaire en JSON et relis-le.  

## 🔗 Ressources
- [Real Python – Modules](https://realpython.com/python-modules-packages/)
