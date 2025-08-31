# Jour 18 – Exercices fonctions
def factorielle(n):
    r=1
    for i in range(2,n+1): r*=i
    return r
print(factorielle(5))
