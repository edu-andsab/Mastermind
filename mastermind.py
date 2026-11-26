import random

kod = []   
Nummer = []
Gissningar = []
svar = []
for i in range(4):
    ran = random.randint(1,6)
    kod.append(ran)
print(kod)

#print(kod)
print("Datorn kommer att slumpa fram en kod på fyra siffror mellan 1 och 6. Du ska försöka gissa denna kods siffror på max 12 drag. Efter respektive gissning så kommer du att få en respons:☑ rätt,☒ fel. För de siffror som inte är med i koden ges ingen markering.")

def drag():
    print("Drag #		Drag 		Feedback \n ---------------------------------")
    for i in range(11, -1, -1):
        if i < len(Gissningar):
            print(i+1, "\t\t", Gissningar[i], "\t\t", svar[i], "\n")
        else:
            print(i+1,"\n")

while True:
    Gissad = []
    Gissa = input("Gissa talet ---> ")
    if len(Gissa) == 4:
        if Gissa.isdigit():
            Gissningar.append(Gissa)
            index = 0
            Nummer = kod.copy() 
    
            for index in range(4):
                if int(Gissa[index]) == kod[index]:
                    Gissad.append("✔")
                    Nummer.remove(int(Gissa[index]))
            for index in range(4):
                if int(Gissa[index]) != kod[index]:
                    if int(Gissa[index]) in Nummer:
                        Gissad.append("?")
                        Nummer.remove(int(Gissa[index]))
                
            index += 1
            svar.append(" ".join(Gissad))
            drag()
            if Gissad == ["✔","✔","✔","✔"]:
                print("Du vann!")
                break
            print(*Gissad)
        
    else:
        if Gissa.isdigit():
            print("Skriv bara 4 siffror!")
        else:
            print("Du får bara skriva siffror!")
        
    
print(kod)
            
            
    
    
        

    