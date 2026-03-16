#Variablendeklaration
#Schreiben Sie eine Python-Anweisungsreihe, um 3 Variablen a, b und c zu deklarieren
#und ihnen jeweils die Werte 1, „Frankreich“ und 36.2 zuzuweisen. 
# Anschließend sollen die Werte dieser Variablen auf der Konsole angezeigt werden.

a = 1
b = "Frankreich"
c = 36.2

print(f"a = {a}, b = {b}, c = {c}")

#Variable überschreiben
#Schreiben Sie eine Python Anweisungsreihe, um eine Variable namens ch zu deklarieren 
#und mit dem Wert „hallo“ zu initialisieren. Ändern Sie dann diese Variable, 
#damit sie den Wert „wie geht’s“ enthält. 
# Das Programm soll den Inhalt der Variablen nach der Änderung auf der Konsole ausgeben.
ch = " "
print (ch)
ch = "hallo"
print (ch)
ch = "wie geht´s"
print(ch)
print(type(ch))

#Variablen konvertieren
#Schreiben Sie eine Reihe von Python-Anweisungen, um 2 Variablen x und y zu deklarieren und ihnen die Werte 3 und 8,5 zuzuweisen. 
#Konvertieren Sie dann den Typ dieser Variablen in Zeichenketten. Das Programm soll am Ende den Typ dieser Variablen nach der Konvertierung anzeigen. 

x = 3
y = 8.5
x = str(x)
y = str(y)
print(x)
print(type(x))
print(y)
print(type(y))

#Variable einlesen
#Schreiben Sie ein Programm, das den Benutzer nach seinem Gewicht in Kilogramm fragt 
#und es in einer Variablen speichert. Das Programm soll am Ende das vom Benutzer eingegebene Gewicht anzeigen.

print(f"Hallo, wie ist dein Name?")
name = input()
print(f"Wie schwer bist du?")
gewicht = input()
print(f"Du heißt {name}, und wiegst {gewicht} Kilogramm")

#Variable überprüfen
#Schreiben Sie eine Reihe von Python-Anweisungen, um eine Variable var zu deklarieren und 
#ihr den Wert „Hallo“ zuzuweisen. Das Programm soll dann überprüfen, ob der Wert der Variable eine 
# Ganzzahl oder eine Zeichenkette ist. Wenn es sich um eine Ganzzahl handelt, soll das Programm „Ganzzahl“ 
# auf der Konsole ausgeben. Wenn es sich um eine Zeichenkette handelt, soll das Programm „Zeichenkette“ ausgeben.

var = "Hallo"
x = type(var)
if type(var) == int:
    print("Ganzzahl")
elif type(var) == str:
    print("Zeichenkette")
else:
    print("Anderer Datentyp")



