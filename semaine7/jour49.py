# Jour 49 – OOP & modules intensif
class Compte:
    def __init__(self, solde=0): self.solde=solde
    def depot(self, m): self.solde+=m
def factorielle(n):
    r=1
    for i in range(2,n+1): r*=i
    return r
