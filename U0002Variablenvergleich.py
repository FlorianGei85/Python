#Variablenvergleich
#Schreiben Sie ein Programm, dass die Variable d deklariert und einen Wert einliest. 
#Überprüfen Sie dann, ob diese Variable größer oder kleiner als 0 ist. 
#Wenn die Variable größer als 0 ist soll das Programm „Positivvariable“ ausgeben, 
#ansonsten soll es „Negativvariable“ ausgeben.

print("Hallo, bitte gebe eine Ganzzahl ein!")
d = int(input())
if d > 0:
    print ("Positivvariable")
elif d < 0:
    print ("Negativvariable")
else:
    print ("NULL")

#Variablenvergleich 2
#Schreiben Sie ein Programm, das den Benutzer nach seinem Alter fragt und es in einer 
#Variablen speichert. Das Programm soll überprüfen, ob das Alter des Benutzers über 18 liegt oder nicht. 
#Wenn das Alter des Benutzers größer oder gleich 18 ist, soll das Programm „Der Benutzer ist volljährig“ anzeigen, 
#andernfalls „Der Benutzer ist minderjährig“.

print("Hallo, wie alt bist du?")
alter = (int(input()))

if alter >= 18:
    print("Der Benutzer ist Volljährig")
else:
    print("Der Benutzer ist Minderjährig")