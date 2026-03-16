#Eine Zeichenkette sortieren
#Schreiben Sie die Anweisungen, um eine Zeichenkette in aufsteigender alphabetischer Reihenfolge zu sortieren. 
#Zum Testen nehmen wir die Zeichenkette c = „frankreich“. Das Programm sollte „acefhiknrr“ zurückgeben.

c = "frankreich"
print(c)
c = sorted(c)   #Umwandlung in eine sortierte Liste
c = "".join(c)  #Umwandlung in einen sortierten String
print(c)

#Eine Zeichenkette umdrehen
#Schreiben Sie ein Programm, um eine Zeichenkette umzukehren. 
#Das Programm soll die Variable ch umkehren, die den Satz „Hallo alle zusammen“ enthält.

zeichenkette = "Hallo alle zusammen"
print(zeichenkette)
zeichenketteinvers = zeichenkette[::-1]
print(zeichenketteinvers)