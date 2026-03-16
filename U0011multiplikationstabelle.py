#Schreiben Sie ein Programm dass die Multiplikationstabelle für eine Zahl anzeigt
#Das Programm soll eine Zahl für x einlesen, die multipliziert werden soll
#Und eine Zahl y die das Limit ist bis wohin multipliziert werden soll
#Die Ausgabe soll folgendermaßen aussehen:
#zahl1 x zahl2 = ergebnis
#zahl1 x zahl2+1 = ergebnis2

print("Bitte gebe eine Zahl ein, die multipliziert werden soll:")
zahl1 =  int(input())
print(f"Bis zu welcher Zahl soll {zahl1} multipliziert werden?")
zahl2 =  int(input())
zaehler = 0
while (zaehler <= zahl2):
    print (f" {zahl1} x {zaehler} = {zahl1 * zaehler}")
    zaehler = zaehler + 1