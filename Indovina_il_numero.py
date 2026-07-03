import random
print("benvenuto al tuo programma: 'Indovina il numero' ")
print("Sto pensando ad un numero da 1 a 100...")

#Genera un numero casuale
Numero_segreto= random.randint(1,100)
tentativi=0
while True:
    #chiedi un numero all'utente
    try:
        scelta = int(input("Inserisci un numero: "))
        tentativi += 1
    except ValueError:
        print("⚠️ Inserisci un numero valido, non lettere!")
        continue
        scelta = int(input("Inserisci un numero:"))
        tentativi += 1
    #Controlla se l'utente ha indovinato
    if scelta > Numero_segreto:
        print("🔽Troppo alto!")
    elif scelta < Numero_segreto:
        print("🔼Troppo basso!")
    else:
        print(f"🎉Bravo! Hai indovinato in {tentativi} tentativi!")
        break