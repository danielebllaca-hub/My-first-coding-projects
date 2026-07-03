#include<stdio.h>
int main()
{
    int numero;
    printf("Inserisci il numero dal quale ricavare la tabellina pitagorica: \n");
    scanf("%d",&numero);
    printf("\tEcco la tabellina pitagorica del numero %d:\n\n", numero);
        for( int x=1; x<= numero; x++){ // Questo for è per la fila orizzontale, le righe
            for( int y=1; y<= numero; y++){  // Questo for è per la fila verticale, le colonne
                printf("%4d", x * y); // Il  %4d lascia quattro spazi tra i numeri
            }
            printf("\n");
        }
    return 0;
}