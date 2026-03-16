#Zahlen mit Schleifen generieren
#Schreiben Sie ein Python-Programm, dass die Zahlen von 1 bis 20 auf der Konsole ausgibt. 
# Sie müssen zwei Versionen schreiben: Eine mit einer for-Schleife und eine mit einer while-Schleife.

for i in range (1,21):
    print (i)

i = 1
while (i<=20):
    print(i)
    i += 1


#Schreiben Sie ein Programm, dass eine Zahl zwischen 20 und 30 nach dem Zufallsprinzip zurückgibt
from random import randint
print (randint(20,30))