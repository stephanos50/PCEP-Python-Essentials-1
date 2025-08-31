# Jour 20 – Mini-projet : générateur de mot de passe 🔑

## 🎯 Objectifs
- Utiliser fonctions, modules et boucles
- Créer un projet pratique

## 📘 Projet
Un générateur de mot de passe aléatoire :

```python
import random
import string

def generer_motdepasse(longueur):
    caracteres = string.ascii_letters + string.digits + string.punctuation
    motdepasse = "".join(random.choice(caracteres) for _ in range(longueur))
    return motdepasse

print(generer_motdepasse(12))
```

## 📝 Défis supplémentaires
1. Permettre à l’utilisateur de choisir la longueur du mot de passe.  
2. Ajouter une option pour exclure les caractères spéciaux.  
