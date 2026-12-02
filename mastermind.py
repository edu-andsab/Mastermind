import random
förstag = True
kod = []   
Nummer = []
Gissningar = []
svar = []
försök = 0
play = True
#print(kod)
print("Datorn kommer att slumpa fram en kod på fyra siffror mellan 1 och 6.\nDu ska försöka gissa denna kods siffror på max 12 drag.\nEfter respektive gissning så kommer du att få en respons:☑ rätt,☒ fel.\nFör de siffror som inte är med i koden ges ingen markering.\nDu kan välja mellan två svårighetsgrader\nLätt: Alla siffror är garanterat olika\nSvår: Det kan finnas upprepningar av en eller flera siffror")

def drag():
    print("Drag #		Drag 		Feedback \n --------------------------------------------------")
    for i in range(11, -1, -1):
        if i < len(Gissningar):
            print(i+1, "\t\t", Gissningar[i], "\t\t", svar[i], "\n")
        else:
            print(i+1,"\n")

while play:

    if förstag == True:
        förstag = False
        svårgrad = input("\nAnge önskad nivå: lättare (1), svårare (2) --> ")
        if svårgrad.lower() == "1":
            for i in range(4):
                while True:
                    ran = random.randint(1,6)
                    if ran not in kod:
                        kod.append(ran)
                        break
        elif svårgrad.lower() == "2":
            for i in range(4):
                ran = random.randint(1,6)
                kod.append(ran)
        else:
            print("Skriv 1 eller 2!")
            förstag = True
            continue
                

            
    #print(kod)
        
    Gissad = []
    Gissa = input("Gissa talet ---> ")
    Gissa = Gissa.replace(" ","")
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
                        Gissad.append("☒")
                        Nummer.remove(int(Gissa[index]))
                
            försök += 1
            
            index += 1
            svar.append(" ".join(Gissad))
            drag()
            
            if Gissad == ["✔","✔","✔","✔"] or försök == 12:
                if Gissad ==	["✔","✔","✔","✔"]:
                    print("Du vann!")
                else:
                    print("Du förlorade! Koden var",kod)
                while True:
                    fråga = input("Vill du spela igen j/n")
                    if fråga.lower() == "j":
                        förstag = True
                        kod.clear()
                        Gissningar.clear()
                        svar.clear()
                        break
                    elif fråga.lower() == "n":
                        play = False
                        break
                    else:
                        print("Ogiltigt val! Skriv bara 'j' för ja eller 'n' för nej.")
        else:
            print("Du får bara skriva siffror!")
    else:
        if Gissa.isdigit():
            print("Skriv bara 4 siffror!")
        else:
            print("Du får bara skriva siffror!")
        
    
print(kod)
