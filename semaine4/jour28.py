# Jour 28 – Mini-test OOP
class Animal: 
    def parler(self): raise NotImplementedError
class Chien(Animal):
    def parler(self): return "Wouf"
print(Chien().parler())
