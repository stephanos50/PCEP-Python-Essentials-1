# Jour 30 – Lecture/écriture de fichiers

## 🎯 Objectifs
- Lire et écrire dans des fichiers texte

## 📘 Cours
### Écriture
```python
with open("fichier.txt", "w") as f:
    f.write("Bonjour Python!")
```

### Lecture
```python
with open("fichier.txt", "r") as f:
    contenu = f.read()
    print(contenu)
```

## 📝 Exercices
1. Crée un fichier et écris ton prénom dedans.  
2. Lis le fichier et affiche son contenu.  
3. Ajoute une deuxième ligne au fichier en mode `"a"`.  

## 🔗 Ressources
- [Real Python – File Handling](https://realpython.com/read-write-files-python/)
