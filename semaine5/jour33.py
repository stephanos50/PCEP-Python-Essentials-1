# Jour 33 – Sauvegarde données
notes = []
while True:
    s = input("Note (stop): ")
    if s == "stop": break
    try: notes.append(float(s))
    except ValueError: print("Invalide")
with open("notes.txt","w") as f:
    for n in notes: f.write(f"{n}\n")
