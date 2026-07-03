#include <stdio.h>
#include <stdlib.h>
#include <time.h>

int main()
{
    int nsegreto, npensato;
    int i; 
   
    // Generazione del numero casuale
    srand(time(NULL));
    nsegreto = rand() % 100 + 1;
   
    printf("\n\n\t Giochiamo insieme, indovina un numero");
    printf("\n\t\t\t da 1 a 100 ;) \n\n");
   
    // Ciclo for che gestisce i 6 tentativi
    for (i = 1; i <= 6; i++) {
        
        // Formattazione per il numero del tentativo
        if (i == 1) {
            printf(" Tentativo numero 1: ");
        } else {
            printf("\n\n Tentativo numero %d: ", i);
        }
        
        scanf("%d", &npensato);

        // Controllo: termina al primo tentativo se il numero generato dal programma � dispari
        if (i == 1 && nsegreto % 2 != 0) {
            printf("\nIl numero segreto pensato dal programma e' dispari! Il gioco termina in anticipo.\n");
            system("pause");
            return 0;
        }

        // Verifica della vittoria
        if (npensato == nsegreto) {
            printf(" HAI VINTO!!!");
            break; 
        } else {
            if (i == 6) {
                printf("\n\nFine del gioco.\n");
                printf("Peccato, il numero da indovinare era %d\n", nsegreto);
            } else {
                if (npensato > nsegreto) printf("\n\n Il tuo numero e' piu' alto, riprova");
                if (npensato < nsegreto) printf("\n Il tuo numero e' piu' basso, riprova\n");
            }
        }
    }

    printf("\n");
    system("pause");
    return 0;
}
