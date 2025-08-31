# Jour 24 – Héritage
class Animal: 
    def parler(self): print("...")
class Chien(Animal):
    def parler(self): print("Wouf!")
class Chat(Animal):
    def parler(self): print("Miaou!")
for a in (Chien(), Chat()): a.parler()
