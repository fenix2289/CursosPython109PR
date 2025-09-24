'''
Crea un programa en python que pida al usuario adivinar un numero secreto (por ejemplo: 7)
El progrma seguira pidiendo al usuario que ingrese el numero que le corresponde hasta que acierte

'''
number_Secret = 8
# number_Secret = random.randint(1,10)  # si quieres que sea aleatorio

number_Select = int(input("Adivina el número secreto entre el 1 y el 10: "))

while True:
    if number_Secret == number_Select:  
        print("¡Has adivinado el número secreto!")
        break    
    else:
        print("El número seleccionado es incorrecto")    
        number_Select = int(input("Intenta de nuevo, adivina el número secreto entre el 1 y el 10: "))


