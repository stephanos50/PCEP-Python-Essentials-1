# Jour 34 – Révision exceptions/fichiers
def append_line(path, line):
    with open(path,"a") as f: f.write(line+"\n")
append_line("journal.txt","ligne 1")
