import random

#Funktion für Namenseingabe
def nameinsert():
    name = input("Bitte gebe deinen Namen ein: ")
    return name

#Funktion für Rechenart
def auswahl(spieler):
    rechenart = 1
    while rechenart not in ["+", "-", "#"]:
        rechenart = input(f"Hallo {spieler} möchtest du '+' oder '-' oder Gemischt '#' rechnen?")
    return rechenart

#Funktion für Zahlenlimit
def limit():
    while True:
        try:
            grenze = int(input("Bis zu welche Zahl möchtest du rechnen?"))
            return grenze
        except ValueError:
            print("Bitte eine gültige Zahl eingeben!")

#Funktion für Additionsspiel
def plus(grenze):
    zaehler = 0
    weiter = True
    while weiter:
        a = random.randint (0, grenze)
        b = random.randint (0, grenze-a)
        ergebnis = int(input(f"{a}  +  {b} = "))
        if (ergebnis == a + b):
            weiter = True
            zaehler += 1
        else:
            weiter = False
    return zaehler

#Funktion für Subtraktionsspiel
def minus(grenze):
    zaehler = 0
    weiter = True
    while weiter:
        a = random.randint (0, grenze)
        b = random.randint (0, a)
        ergebnis = int(input(f"{a}  -  {b} = "))
        if (ergebnis == a - b):
            weiter = True
            zaehler += 1
        else:
            weiter = False
    return zaehler

#Funktion für Misch-Spiel Addition und Subtraktion
def mix(grenze):
    zaehler = 0
    weiter = True
    rechenarten = ["+", "-"]
    while weiter: 
        operation = random.choice(rechenarten)
        if operation == "+":
            a = random.randint (0, grenze)
            b = random.randint (0, grenze-a)
            ergebnis = int(input(f"{a}  +  {b} = "))
            if (ergebnis == a + b):
                weiter = True
                zaehler += 1
            else:
                weiter = False
        elif operation == "-":
            a = random.randint (0, grenze)
            b = random.randint (0, a)
            ergebnis = int(input(f"{a}  -  {b} = "))
            if (ergebnis == a - b):
                weiter = True
                zaehler += 1
            else:
                weiter = False
    return zaehler

def update_bestenliste(name, punkte):
    #Ergebnis in die Datei schreiben
    with open("bestenliste.txt", "a") as datei:
        datei.write(f"{name}:{punkte}\n")
    #Einträge auslesen
    eintraege = []
    try:
        with open("bestenliste.txt", "r") as datei:
            for zeile in datei:
                if ":" in zeile:
                    n, p = zeile.strip().split(":")
                    eintraege.append({"name": n, "punkte": int(p)})
    except FileNotFoundError:
        return #Falls Datei noch nicht existiert
    #Sortieren (Höchste Punkte zuerst und die Top 5 ausgeben)
    eintraege.sort(key = lambda x : x["punkte"], reverse = True)
    #Ausgabe
    print("\n--------Bestenliste--------")
    for i, eintrag in enumerate(eintraege[:5], 1):
        print(f"{i}. {eintrag['name']}: {eintrag['punkte']} Punkte")
    print("----------------------------")


###########################################################################################################
#####HAUPT-PROGRAMM#####
###########################################################################################################

spieler = nameinsert()
modus = auswahl(spieler)
grenze = limit()
if modus == "+":
    zaehler = plus(grenze)
elif modus == "-":
    zaehler = minus(grenze)
elif modus == "#":
    zaehler = mix(grenze)
print(f"Herzlichen Glückwunsch, du hast {zaehler} Aufgaben richtig gerechnet.")
update_bestenliste(spieler, zaehler)