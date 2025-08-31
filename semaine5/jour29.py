# Jour 29 – try/except
try:
    x = int(input("Nombre: "))
    print("OK:", x)
except ValueError:
    print("Ce n'est pas un entier.")
