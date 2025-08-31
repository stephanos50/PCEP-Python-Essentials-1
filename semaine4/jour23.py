# Jour 23 – Attributs & méthodes
class Livre:
    def __init__(self, titre, auteur):
        self.titre, self.auteur = titre, auteur
    def afficher(self): return f"{self.titre} — {self.auteur}"
print(Livre("1984","Orwell").afficher())
