# Jour 20 – Générateur de mot de passe
import random, string
def gen(n=12):
    chars = string.ascii_letters+string.digits+string.punctuation
    return "".join(random.choice(chars) for _ in range(n))
print(gen())
