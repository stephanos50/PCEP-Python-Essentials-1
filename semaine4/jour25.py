# Jour 25 – Exos POO
class Rectangle:
    def __init__(self, l, L): self.l, self.L = l, L
    def aire(self): return self.l*self.L
print(Rectangle(3,4).aire())
