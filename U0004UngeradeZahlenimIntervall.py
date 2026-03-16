#Ungerade Zahlen, die in einem Intervall enthalten sind
#Schreiben Sie ein Python Programm, das nur ungerade Zahlen ausgibt. 
#Es soll eine kleine Startvariable und eine Endvariable eingelesen werden 
#und dann auf Gerade Zahlen geprüft werden. Sie müssen zwei Versionen erstellen, 
#eine mit einer for-Schleife und eine mit einer while-Schleife.

print("Gebe zwei Ganzzahlen ein, die das Intervall darstellen in dem ungerade Zahlen gesucht werden")
start = int(input())
ende = int (input())
ende = ende+1

for i in range (start, ende):
    if i % 2 != 0:
        print(i)

while (start <= ende):
    if start%2 != 0:
        print(start)
    start += 1