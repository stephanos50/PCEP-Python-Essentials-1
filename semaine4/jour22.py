# Jour 22 – Classes & objets
class Personne:
    def __init__(self, nom, age): self.nom, self.age = nom, age
    def saluer(self): print(f"Bonjour, je m'appelle {self.nom}.")
Personne("Alice",25).saluer()
