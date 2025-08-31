# Jour 32 – Exceptions + fichiers
a = float(input("a: ")); b = float(input("b: "))
try:
    res = a/b
except ZeroDivisionError:
    print("Division par zéro"); res = None
with open("resultat.txt","w") as f: f.write(str(res))
