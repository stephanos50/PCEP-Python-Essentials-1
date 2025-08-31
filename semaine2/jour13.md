# Jour 13 – Mini-projet : gestionnaire de contacts 📒

## 🎯 Objectifs
- Mettre en pratique dictionnaires et listes
- Créer un petit programme utile

## 📘 Projet
Créer un gestionnaire simple de contacts.

```python
contacts = {}

while True:
    nom = input("Nom du contact (ou 'stop') : ")
    if nom == "stop":
        break
    tel = input("Numéro de téléphone : ")
    contacts[nom] = tel

print("Contacts enregistrés :")
for nom, tel in contacts.items():
    print(nom, ":", tel)
```

## 📝 Défis supplémentaires
1. Permettre de supprimer un contact.  
2. Permettre de rechercher un contact par nom.  
