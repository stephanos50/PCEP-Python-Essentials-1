# Jour 37 – Scripts automatisés

## 🎯 Objectifs
- Utiliser des scripts Python pour automatiser des tâches simples

## 📘 Cours
Exemple : renommer plusieurs fichiers.

```python
import os

for i, fichier in enumerate(os.listdir()):
    print(i, fichier)
```

## 📝 Exercices
1. Crée un script qui liste tous les fichiers d’un dossier.  
2. Crée un script qui lit un fichier texte et compte les lignes.  
3. Automatiser une tâche simple de ton choix (ex : création de plusieurs dossiers).  

## 🔗 Ressources
- [Automate the Boring Stuff](https://automatetheboringstuff.com/)
