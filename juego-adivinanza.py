

import random
from unicodedata import numeric


numero_secreto = random.randint(1,100)
cant_intentos = 0
cant_maxintentos = 5
numero_adivinado = False

print("!Bienvenido al juego de Adivinanza")

while not numero_adivinado and cant_intentos < cant_maxintentos:
    entrada= input("Ingresa cualquiero numero del 0 al 99 ")
    numero = int(entrada)

    if numero == numero_secreto:
        print("Felicidades has adivinado en Numero Secreto")
        numero_adivinado = True
    elif numero < numero_secreto:
        print("El numero es Mayor al ingresado")
    else:
        print("El numero es menor al ingresado")
    
    cant_intentos +=1

if not cant_intentos < cant_maxintentos:
    print("!Lo siento has superado el limite de intentos!")


