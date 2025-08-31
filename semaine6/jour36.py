# Jour 36 – os, sys, json
import os, sys, json
print("cwd:", os.getcwd())
print("version:", sys.version.split()[0])
data={"ok":True}
with open("data.json","w") as f: json.dump(data,f)
