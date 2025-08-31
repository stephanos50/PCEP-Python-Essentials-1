# Jour 39 – Combinés
import json, os, sys
contacts = [{"nom":"Alice","tel":"123"}]
with open("contacts.json","w") as f: json.dump(contacts,f)
with open("contacts.json") as f: print(json.load(f))
