# Jour 19 – Import & création de modules

## 🎯 Objectifs
- Savoir créer son propre module
- Importer un module personnel

## 📘 Cours
On peut créer un fichier `monmodule.py` :

```python
def bonjour(nom):
    return f"Bonjour {nom} !"
```

Puis l’utiliser dans un autre fichier :

```python
import monmodule
print(monmodule.bonjour("Alice"))
```

## 📝 Exercices
1. Crée un module `util.py` avec une fonction `carre()`.  
2. Importe ce module dans un autre fichier et utilise la fonction.  
3. Ajoute une deuxième fonction et réutilise-la.  

## 🔗 Ressources
- [Real Python – Modules](https://realpython.com/python-modules-packages/)
