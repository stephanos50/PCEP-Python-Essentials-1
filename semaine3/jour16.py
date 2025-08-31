# Jour 16 – Scope
x = 10
def f():
    x = 5
    print("local:", x)
f(); print("global:", x)
