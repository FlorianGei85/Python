#Listenverständnis
#Schreiben Sie die Anweisung um eine Liste von Zahlen von 1 bis 10 zu erstellen und diese auszugeben.

liste1 = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
print (liste1)
liste2 = sorted(liste1)
print (liste2)
liste3 = []

for i in range (1, 11):
    liste3.append(i)
    
print (liste3)

#Gerade-Zahlen in einer Liste
#Schreiben Sie die Anweisung, um eine Liste von geraden Zahlen von 1 bis 10 zu erstellen.
liste4 = []
for i in range (1, 11):
    if i%2 == 0:
        liste4.append(i)
print (liste4)

#Eine Liste sortieren
#Schreiben Sie die Anweisungen, um die Liste L mit dem Wert [6, 8, 3, 4, 1, 12, 9.2] 
#zu erstellen und ordnen Sie die Zahlen in aufsteigender Reihenfolge an. 
#Das Programm soll die Liste L nach der Sortierung der Zahlen anzeigen.

l = [6, 8, 3, 4, 1, 12, 9.2]
print(l)
l = sorted(l)
print(l)

#Anzahl des Vorkommens eines Elements in einer Liste
#Schreiben Sie die Anweisungen, um die Liste L mit dem Wert [3, 2, 2, 1, 9, 1, 2, 3, 7] 
#zu erstellen und zählen Sie die Anzahl der Vorkommen der Zahl 1 in der Liste L

L = [3, 2, 2, 1, 9, 1, 2, 3, 7, 1, 1, 1, 1, 1]
print(L)
zaehler = 0
for element in L:
    if element == 1:
        zaehler = zaehler + 1
print (zaehler)