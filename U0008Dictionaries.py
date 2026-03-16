#Die Werte eines Wörterbuchs
#Schreiben Sie ein Programm, das den Wert der Schlüssel „Apfel“ und „Banane“ des Wörterbuchs 
#{„Apfel“: 3, „Banane“: 7, „Kiwi“: 1} auf der Konsole ausgibt.

obst = {"Apfel": 3, "Banane": 7, "Kiwi": 1}
print(obst)
print(f"Der Wert des Schlüssels Apfel ist {obst["Apfel"]} und der Wert des Schlüssels Banane ist {obst["Banane"]}")

#Summe der Werte eines Wörterbuchs
#Schreiben Sie ein Programm, das die Werte des folgenden Wörterbuchs summiert:
#{Apfel:15, Banane:8, Fräser: 12, Kiwi: 9, Pfirsich: 2}

obst = {"Apfel": 15, "Banane": 7, "Fräser": 12, "Kiwi": 9, "Pfirsich": 2}
werte = sum(obst.values())
print(werte)