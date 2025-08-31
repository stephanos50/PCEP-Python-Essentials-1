# Jour 38 – Mini-projet : script d’automatisation ⚙️

## 🎯 Objectifs
- Appliquer modules et scripts pour une tâche concrète

## 📘 Projet
Créer un script qui lit tous les fichiers `.txt` d’un dossier et affiche leur contenu.

```python
import os

for fichier in os.listdir():
    if fichier.endswith(".txt"):
        with open(fichier, "r") as f:
            print(f"--- {fichier} ---")
            print(f.read())
```

## 📝 Défis supplémentaires
1. Sauvegarder la sortie dans un fichier résumé.  
2. Ajouter la date et l’heure d’exécution.  
