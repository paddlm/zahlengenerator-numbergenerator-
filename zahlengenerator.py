import random

max_zahl = 2000
wahl = input(f"Gib eine Zahl zwischen 1 und {max_zahl} ein: ")

try:
    zahl = int(wahl)
    if 1 <= zahl <= max_zahl:
        print(f"Zufallszahl zwischen 1 und {zahl}: {random.randint(1, zahl)}")
    else:
        print("Ungültige Eingabe. Zahl muss zwischen 1 und 2000 liegen.")
except ValueError:
    print("Bitte gib eine gültige Zahl ein.")
