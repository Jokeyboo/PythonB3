x = 1
while True:
    nbr = int(input("Votre nombre: "))
    if nbr > 37:
        print("Trop grand")
        x = x + 1
    elif nbr < 37:
        print("Trop petit")
        x = x + 1
    elif nbr == 37:
        print(f"Bravo, trouvé en {x} essais")
        break