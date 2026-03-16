####Anzeige von Mustern####
"""
Schreibe ein Programm, das Zahlen im folgenden Muster auf der Konsole ausgibt
5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
"""

print("Was soll der Startwert in jeder Zeile sein?")
startwert = int(input())
print("Bitte gebe einen Endwert ein, dieser sollte höher als der Startwert sein.")
endwert = int(input())
print("Wieviele Zeilen soll dein Muster haben?")
zeilen = int(input())

while (zeilen > 0):
    start = startwert
    while (start <= endwert):
        print(start," ", end="")
        start = start + 1
    print()
    zeilen = zeilen - 1