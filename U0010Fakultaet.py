# Fakultät
# Schreibe ein Programm, das ermittelt, welche Zahl möglichst groß ist,
# ohne dass ihre Fakultät über 1.000.000.000 ist.
# Gib zum Beweis auch alle kleineren Fakultäten aus.
# Hinweis: Fakultät von 5 (Kurzschreibweise: 5!): 1 * 2 * 3 * 4 * 5 = 120

oberesLimit = 1000000000

n = 1
fakultaet = 1

while (fakultaet * (n+1) <= oberesLimit):
    fakultaet = fakultaet * (n+1) 
    n += 1
    print(f"{n}! = {fakultaet}")