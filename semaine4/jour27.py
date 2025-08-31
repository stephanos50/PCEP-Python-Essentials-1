# Jour 27 – Collections d'objets
class Etudiant: 
    def __init__(self, nom): self.nom = nom
etudiants = [Etudiant("Alice"), Etudiant("Bob")]
for e in etudiants: print(e.nom)
