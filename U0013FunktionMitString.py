#Schreibe eine Funktion, die einen String an eine Funktion übergibt
#Die Funktion geht durch den String durch und gibt jeden Geraden Buchstaben Klein
#und jeden ungeraden Buchstaben Großgeschrieben zurück


def meine_funktion(eingabe_string):
    ergebnis = ""
    for index in range(len(eingabe_string)):
        if index % 2 == 0:                              #Prüfen ob Index Gerade oder ungerade
            ergebnis += eingabe_string[index].lower()   #Gerade Position Kleingeschrieben
        else:
            ergebnis += eingabe_string[index].upper()   #Ungerade Position Großb
    return ergebnis
    


print(meine_funktion("Anthropomorphism"))