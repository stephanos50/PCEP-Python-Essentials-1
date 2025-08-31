# Jour 35 – Examen blanc 1 (exemples)
def factorielle(n):
    r=1
    for i in range(2,n+1): r*=i
    return r
print("fact(5)=", factorielle(5))
