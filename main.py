import random

numero_aleatorio = random.randint(1,5)

ensalada_de_frutas = ["banano", "pera", "mango"]
helados = ["vainilla", "chocolate", "ron con pasas", "chicle", "oreo"]

#ensalada_de_frutas.append(random.choice(helados))
#ensalada_de_frutas.append(random.choices(helados, k=2))

print(numero_aleatorio)
print(ensalada_de_frutas + (random.choices(helados, k=2)))