import random as aleatorio

print("""
      Bienvenido a adivina el numero secreto:
      Generare un numero aleatorio entre 1 y 100
      Deberas adivinarlo, yo te ayudare diciendo si el numero es mayor o menor
      """)

numero_secreto = aleatorio.randint(1,100)

num_intentos = 0


while True:
    numero_ingresado = int(input())

    num_intentos += 1
    
    if numero_ingresado < numero_secreto:
        print("el numero secreto es mayor")
    elif numero_ingresado > numero_secreto:
        print("el numero secreto es menor")   
    else:
        print(f"excelente, el numero secreto era:{numero_secreto}")     
        break
    
    if num_intentos == 5:
        print(f"perdiste, el numero secreto era: {numero_secreto}")
        break