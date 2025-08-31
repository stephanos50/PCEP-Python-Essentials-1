# Jour 26 – Mini-projet : inventaire produits 📦

## 🎯 Objectifs
- Appliquer la POO pour un cas concret

## 📘 Projet
Créer un inventaire de produits avec une classe `Produit`.

```python
class Produit:
    def __init__(self, nom, prix, stock):
        self.nom = nom
        self.prix = prix
        self.stock = stock

    def vendre(self, quantite):
        if quantite <= self.stock:
            self.stock -= quantite
            print(f"{quantite} {self.nom} vendus.")
        else:
            print("Stock insuffisant.")

p1 = Produit("Stylo", 1.5, 20)
p1.vendre(5)
print("Stock restant :", p1.stock)
```

## 📝 Défis supplémentaires
1. Ajouter une méthode pour réapprovisionner le stock.  
2. Gérer plusieurs produits dans une liste.  
