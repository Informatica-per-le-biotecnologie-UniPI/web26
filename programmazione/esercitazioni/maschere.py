# Una maschera (mask) � una sequenza booleana che filtra gli elementi di una sequenza.
# Se l?i-esimo elemento della maschera � vero, allora l?elemento viene selezionato,
# altrimenti viene scartato.

# maschera: list di bool
# collezione: list di ??
# collezione in output: list di ??

def mask(m: list, collection: list) -> list:
    # Esempio
    # 0 3 4
    # V F V
    # 0 1 2
    # ------------
    # 0 4
    #
    # Algoritmo
    # prendo elemento da maschera
    # se e' vero, allora prendo l'elemento corrispondente della collezione
    masked_collection = list()

    for indice in range(len(m)):
        valore_maschera = m[indice]
        elemento = collection[indice]

        if valore_maschera == True:
            # lo prendo, e lo metto da parte
            masked_collection.append(elemento)

    #
    # topolinia = ["pippo", "pluto", "topolino"]
    #
    # topolinia = [ topolinia[0], topolinia[1], topolinia[2] ]
    #
    # for indice in [0, 1, 2]:
    #     personaggio = topolinia[indice]
    #
    # for personaggio in topolinia:
    #     personaggio
    #
    # topolinia[0]
    # topolinia[1]


    return masked_collection

topolinia =          ["pippo", "pluto", "topolino", "minni"]
maschera_topolinia = [True,    True,    False,      False]


# print(mask(maschera_topolinia, topolinia))


# Data una sequenza, e.g., una stringa, di lunghezza inferiore della maschera,
# stampa tutti i caratteri selezionati dalla maschera.
# Considera scartati tutti gli elementi in eccesso
#
# sequenza: list
# maschera: list
#

def mask_longer(m: list, collection: list) -> list:
    # Esempio
    # 0 3 4
    # V F V
    # 0 1 2   3 4 5
    # ------------
    # 0 4
    #
    # Algoritmo 1
    # prendo un elemento da maschera
    # se e' vero E l'elemento non e' l'elemento vuoto,
    # allora prendo l'elemento corrispondente della collezione
    #
    # Algoritmo 2
    # prendo un elemento dalla sequenza
    # prendo l'elemento corrispondente nella maschera
    # se l'elemento corrispondente nella maschera e' vero, allora prendo elemento e metto da parte
    #
    # Algoritmo 3
    #

    # calcolare lunghezza sequenza
    k = len(collection)

    # tagliare la maschera alla lunghezza sequenza
    cut_mask = m[:k]

    # esegui algoritmo 1

    return mask(cut_mask, collection)


def mask_shorter(m: list, collection: list) -> list:
    # Esempio
    # 0 3 4
    # V F V
    # 0 1 2   3 4 5
    # ------------
    # 0 4
    #
    # Algoritmo 1
    # prendo un elemento da maschera
    # se e' vero E l'elemento non e' l'elemento vuoto,
    # allora prendo l'elemento corrispondente della collezione
    #
    # Algoritmo 2
    # prendo un elemento dalla sequenza
    # prendo l'elemento corrispondente nella maschera
    # se l'elemento corrispondente nella maschera e' vero, allora prendo elemento e metto da parte
    #
    # Algoritmo 3
    #

    # calcolare lunghezza sequenza
    k = len(m)

    # tagliare la maschera alla lunghezza sequenza
    cut_mask = m[:k]

    # esegui algoritmo 1

    return mask(cut_mask, collection)


def mask_all():
    # trova casistica
    # invoca una tra mask, mask_longer, mask_shorter


topolinia =          ["pippo", "topolino", "minni"]
maschera_topolinia = [True,    True]

print(mask_shorter(maschera_topolinia, topolinia))

