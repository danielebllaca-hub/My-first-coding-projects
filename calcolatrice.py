from math import sqrt

hello_message = """
Benvenuti al tuo primo programma calcolatrice!

Di seguito avrai un elenco delle varie funzioni disponibili:

-Per effettuare un'addizione, selezionare 1;
-Per effettuare una sottrazione, selezionare 2;
-Per effettuare una moltiplicazione, selezionare 3;
-Per effettuare una divisione, selezionare 4;
-Per effettuare un calcolo esponenziale, selezionare 5;
-Per effettuare una radice quadrata, selezionare 6;
-Per uscire dal programma, digitare ESC;
"""
while True:
    print(hello_message)
    action = input("Inserisci il numero corrispondente all'operazione che si vuole svolgere: ")
    if action == "1":
        print("Hai scelto: Addizione")
        a= float(input("inserisci il primo numero -> ")) 
        b= float(input("inserisci il secondo numero -> "))
        print("il risultato dell'addizione è: ", str(a + b))
    
    elif action == "2":
        print("Hai scelto: Sottrazione")
        a= float(input("Inserisci il primo numero -> "))
        b= float(input("inserisci il secondo numero -> "))
        print("il risultato della sottrazione è: ", str(a - b))
         
    elif action == "3":
        print("Hai scelto: Moltiplicazione")
        a= float(input("Inserisci il primo numero -> "))
        b= float(input("Inserisci il secondo numero ->"))
        print("Il risultato della moltiplicazione è: ", str(a * b))

    elif action == "4":
        print("Hai scelto: Divisione")
        a= float(input("Inserisci il primo numero -> "))
        b= float(input("Inserisci il secondo numero -> "))
        print("Il risultato della divisione è: ", str(a / b))

    elif action == "5":
        print("Hai scelto: Calcolo Esponenziale")
        a= float(input("Inserisci la base -> "))
        b= float(input("Inserisci l'esponente -> "))
        print("Il risultato del calcolo esponenziale è: ", str(a ** b))

    elif action == "6":
        print("Hai scelto: Radice Quadrata")
        a= float(input("Inserisci il numero -> "))
        print("Il risultato dell'operazione è: ", str(sqrt(a)))
        
    elif action == "ESC":
        print("L'applicazione verrà chiusa!")
        break

    new_action = input("Desideri continuare ad utilizzare l'applicazione? S/N ")
    if new_action == "S" or new_action == "s":
        print("Sto tornando al menù principale!")
        continue
    else:
        print("A presto!")
        break

    new_action = input("Desideri continuare ad utilizzare l'applicazione? S/N ")
    if new_action == "N" or new_action == "n":
        print("A presto!")
        break

    print("Sto tornando al menù principale!")