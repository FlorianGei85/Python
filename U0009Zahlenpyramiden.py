####Zahlenpyramiden####

# Schreibe eine While-Schleife, die folgendes Ergebnis ausgibt:
# 0
# 1 2
# 2 3 4
# 3 4 5 6
# 4 5 6 7 8
# 5 6 7 8 9 10
# 6 7 8 9 10 11 12
# 7 8 9 10 11 12 13 14
# 8 9 10 11 12 13 14 15 16

zeile = 0
while (zeile < 9):
    spalte = 0
    while (spalte <= zeile):
        print (zeile + spalte, end= " ")
        spalte += 1
    print ()
    zeile += 1

print()

# Schreibe eine While-Schleife, die eine rechtsbündige Pyramide ausgibt:
#         1
#       2 3
#     3 4 5
#   4 5 6 7
# 5 6 7 8 9

zeilen = 1
while (zeilen <= 5):
    print("  " * (5 - zeilen), end="")
    print(zeilen, end="")
    zahlen = 1
    while zahlen < zeilen:
        print(" " + str(zeilen + zahlen), end="")
        zahlen += 1
    print()
    zeilen += 1

print()

# Schreibe eine While-Schleife, die eine "Lücken-Pyramide" mit Platzhaltern ausgibt:
# 1 _ _ _ _
# 2 3 _ _ _
# 3 4 5 _ _
# 4 5 6 7 _
# 5 6 7 8 9

zeile = 1
while (zeile <= 5):
    zahlinzeile = 0
    while (zahlinzeile < zeile):
        print(zeile + zahlinzeile, end=" ")
        zahlinzeile += 1
    unterstrich = 0
    while (unterstrich < 5 - zeile):
        print('_', end= " ")
        unterstrich += 1
    print()         #Zeilenumbruch
    zeile += 1

print()

# Schreibe eine While-Schleife, die folgende "symmetrische Pyramide" mit Startwert 0 ausgibt:
#         0
#       1 2 1
#     2 3 4 3 2
#   3 4 5 6 5 4 3
# 4 5 6 7 8 7 6 5 4


zeilen = 0
while (zeilen < 5):
    spaces = "  " * (4 - zeilen)    #Leerzeichen links
    print(spaces, end = " ")

    zahlen = 0
    while (zahlen <= zeilen):
        print(zeilen + zahlen, end = " ")
        zahlen += 1
    variable = zeilen - 1
    while (variable >= 0):
        print(zeilen + variable, end = " ")
        variable -= 1
    print()
    zeilen += 1

print ("\n")


# Schreibe eine While-Schleife, die eine "absteigende" Zahlenpyramide mit ungeraden Zahlen erzeugt:
# 9 7 5 3 1
#   7 5 3 1
#     5 3 1
#       3 1
#         1

fuehrendeleerzeichen = 9
spaces = 0
while (fuehrendeleerzeichen >= 1):
    print(" " * spaces, end=" ")

    variable = fuehrendeleerzeichen
    while (variable >= 1):
        print(variable, end=" ")
        variable -= 2
    print()
    spaces += 2
    fuehrendeleerzeichen -= 2

print ("\n")

# Schreibe eine While-Schleife, die folgende Pyramide mit dem Boden OBEN ausgibt:
# 5 6 7 8 9
#  4 5 6 7
#   3 4 5
#    2 3
#     1

zeile = 5  
leerzeichen = 0
while zeile >= 1:
    print(" " * leerzeichen, end="")
    zahl = zeile
    zaehler = 0
    while zaehler < zeile:
        print(zahl, end=" ")
        zahl += 1
        zaehler += 1
    print()
    zeile -= 1
    leerzeichen += 1
