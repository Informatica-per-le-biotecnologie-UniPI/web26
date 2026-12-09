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

    for indice in [0, 1, 2, 3]:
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


print(mask(maschera_topolinia, topolinia))
