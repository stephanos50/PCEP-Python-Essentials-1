# Jour 26 – Inventaire produits
class Produit:
    def __init__(self, nom, prix, stock): self.nom, self.prix, self.stock = nom, prix, stock
    def vendre(self, q):
        if q <= self.stock: self.stock -= q; print(f"Vendu {q} {self.nom}")
        else: print("Stock insuffisant")
p = Produit("Stylo",1.5,10); p.vendre(3); print("Stock:", p.stock)
