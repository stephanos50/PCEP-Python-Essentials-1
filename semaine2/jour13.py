# Jour 13 – Mini-projet: gestionnaire de contacts
contacts = {}
while True:
    nom = input("Nom (stop pour finir): ")
    if nom == "stop": break
    tel = input("Téléphone: ")
    contacts[nom]=tel
for n,t in contacts.items(): print(n, ":", t)
