#Hinzufügen von Elementen zu einer Liste
#Schreiben Sie die Anweisungen, um eine leere Liste L zu erstellen und dann die 
#Ganzzahlen 10, 25, 30, 45, 90 sowie die Zeichenketten „ab“, „cd“ und „ef“ zur Liste hinzuzufügen.

neueLeereListe = []
print (neueLeereListe)
neueLeereListe.append(10)
neueLeereListe.append(25)
neueLeereListe.append(30)
neueLeereListe.append(45)
neueLeereListe.append(90)
print(neueLeereListe)
neueLeereListe2 = ["ab", "cd", "ef"]
neueLeereListe = neueLeereListe + neueLeereListe2
print(neueLeereListe)

#Listenverständnis
#Schreiben Sie ein Programm, das die Liste L mit dem Wert [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] 
#erstellt und dann eine neue Liste L1 erstellt, die aus der ursprünglichen Liste jedes dritte Element übernimmt. 
#In diesem Fall sollten wir am Ende die folgende Liste erhalten: [1, 4, 7, 10]

L = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
neueListe = L[::3]
print(neueListe)

#Gemeinsame Elemente zwischen zwei Listen
#Schreiben Sie ein Programm, das gegebenenfalls zwei Listen L1 und L2 enthält und eine Liste L3 zurückgibt, 
#die die gemeinsamen Elemente zwischen L1 und L2 enthält. Zum Testen verwenden wir die Listen 
#L1 = [9, 8,7, 14, 3, 2, „a“, „p“, „hallo“, „b“] und L2 = [ „b“, 1, 9.2, 6, 3, 9, „p“]
L1 = [9, 8, 7, 14, 3, 2, "a", "p", "hallo", "b"]
L2 = ["b", 1, 9.2, 6, 3, 9, "p"]

L3 = [element for element in L1 if element in L2]
print(L3)

#Eine Liste von Tupeln sortieren
#Schreiben Sie ein Programm, um eine Liste von Tupeln L basierend auf dem zweiten 
#Element des Tupels in aufsteigender Reihenfolge zu sortieren. Die zu betrachtende Liste in dieser Übung ist: 
#L = [(„Apfel“, 15), („Banane“, 8), („Fräser“, 12), („Kiwi“, 9), („Pfirsich“, 2)]

L = [("Apfel", 15),("Banane", 8), ("Fräser", 12), ("Kiwi", 9), ("Pfirsich", 2)]
print(L)

L = sorted(L, key=lambda x: x[1])
print(L)

#Schreiben Sie ein Programm, das ein Element aus einer Liste entfernt.
#Nehmen wir an, die Liste L = [1,2,3,4,5] und wir möchten die Zahl 1 entfernen

L = [1, 2, 3, 4, 5]
print(L)
L.pop(0)
print(L)

#Schreiben Sie ein Programm, dass die Elemente einer Liste L zufällig
#Nemen wir als Beispiel die Liste L = [3, 6, 8, 7, 2, "s", "ch", "d"]

from random import shuffle
L = [3, 6, 8, 7, 2, "s", "ch", "d"]
shuffle(L)
print(L)