# Jour 50 – Mini-projet final (CLI tâches)
import json, os
TODO_PATH = "taches.json"
def charger():
    if not os.path.exists(TODO_PATH): return []
    with open(TODO_PATH) as f: return json.load(f)
def sauver(t): 
    with open(TODO_PATH,"w") as f: json.dump(t,f, ensure_ascii=False, indent=2)
def main():
    t = charger()
    while True:
        cmd = input("[a]jouter, [l]ister, [q]uitter: ")
        if cmd == "a":
            t.append({"texte": input("Tâche: "), "fait": False})
            sauver(t)
        elif cmd == "l":
            for i, item in enumerate(t,1):
                print(i, "[x]" if item["fait"] else "[ ]", item["texte"])
        elif cmd == "q":
            break
if __name__ == "__main__":
    main()
