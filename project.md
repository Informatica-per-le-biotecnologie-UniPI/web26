---
layout: page
title: "Esame e FAQ"
permalink: /esame/
---

<script>
	$(document).ready(function(){ $(".menu .item").tab(); });
</script>

L'esame si compone di due moduli, uno di algoritmica e uno di programmazione. I due possono essere sostenuti in appelli separati, ma all'interno di uno stesso anno accademico. Il modulo di algoritmica prevede un compito scritto, quello di programmazione un progetto da fare in gruppi, seguito da discussione orale (tenuta solo se il progetto risulta sufficiente).

---

# Algoritmica

Esame scritto. Sono disponibili esami degli anni passati per esercitarsi:

- [2025](https://github.com/Informatica-per-le-biotecnologie-UniPI/web26/blob/teaching/algoritmica/2025.pdf)
- [2024](https://github.com/Informatica-per-le-biotecnologie-UniPI/web26/blob/teaching/algoritmica/2024.pdf)
- [2023](https://github.com/Informatica-per-le-biotecnologie-UniPI/web26/blob/main/static_files/lectures/algoritmica/verifica%202023.pdf)
- [2022](https://github.com/Informatica-per-le-biotecnologie-UniPI/web26/blob/main/static_files/lectures/algoritmica/verifica%202022.pdf)

---

# Programmazione

In piccoli gruppi, gli studenti devono decidere come modellare i concetti richiesti, definendo classi, interfacce, estensioni, campi, e metodi, operando scelte giustificate. Il progetto **deve** includere:

1. Una documentazione
    1. Generale: un `README.md` che indica brevemente l'obbiettivo del progetto, e la suddivisione in file/funzioni. Includi anche una piccola sezione `Quickstart` in cui mostri le funzioni richieste dal testo. Trovi esempi di `README.md` [qui](https://github.com/Informatica-per-le-biotecnologie-UniPI/postings/blob/master/README.md) e [qui](https://github.com/Informatica-per-le-biotecnologie-UniPI/traits/blob/feb7/README.md). Clicca su `Raw` per vedere il codice.
    2. In codice: documentazione per funzioni e classi, i.e., commenti e tipizzazione funzioni
2. Uno o più file che implementano la consegna.

Progetti che **non seguono la struttura** sopra indicata sono considerati **insufficienti**.

## Gruppi
I gruppi sono formati da 3-4 studenti, e **vanno indicati** in [questo sheet](https://docs.google.com/spreadsheets/d/1IfKt6NAG3ULoA9gPxBWgUFff2IMi86HDTlrlKxugz0k/edit?usp=sharing).
Indica anche un nome a tema bio/biotech per il tuo gruppo. Il nome più divertente sarà premiato a fine corso.
A ogni gruppo sarà assegnato un progetto durante il corso, pertanto cerca di formare il gruppo appena possibile, e comunque entro la data di consegna progetti (indicativamente metà/fine novembre) .
Indica la mail del membro referente: utilizza una mail istituzionale (@studenti.unipi.it).


## Consegna

Per la consegna del progetto, crea un repository privato su [Github](https://github.com/) con il nome del gruppo, e invita user `msetzu` come collaboratore. Il progetto non ha deadline.


## Valutazione progetto

La valutazione del progetto include, in ordine di importanza:

1. Correttezza del codice: il codice rispetta la consegna
2. Documentazione e leggibilità: il codice è scorrevole di facile lettura
3. Modularità, estensibilità: il codice è ben organizzato in moduli/classi/funzioni, e di facile estensione
4. Completezza del codice: il codice tratta anche i casi limite, e.g., un trascrittore di DNA che lancia eccezione quando il DNA dato ha lunghezza zero


## Orale

Alla discussione orale, terrete una breve presentazione (max. 10 minuti) in cui mostrate i risultati ottenuti nel progetto, e le parti del progetto che ritenete più importanti e/o sono state più difficoltose, e come le avete affrontate. Caricate la vostra presentazione in [questa cartella condivisa](https://drive.google.com/drive/folders/17PQz6VxTxfs8e--6oOqQ9ePg4FZpBlqc?usp=sharing). Si consiglia un formato pdf, pptx, o Google Slides.

Viene inoltre richiesto di programmare: viene messa a disposizione una macchina, e una cheat sheet.


## Tips & Tricks

### Nomenclatura, tipizzazione, e commenti
- Usa nomi significativi, ed evita quando possibile sigle e variabili a una lettera, e.g., `x`
- Usa lo *snake case* per variabili e funzioni: separa le parole con `_`, e.g., `starting_codon`
- Usa il *camel case* per le classi: separa le parole con una maiuscola, e.g., `PapillomaVirus`
- Indica i tipi dei parametri delle funzioni, e il loro tipo di ritorno
- Nelle funzioni e nei metodi, indica con un breve commento cosa la funzione implementa, e a cosa servono i vari parametri

### Import
In caso di progetto con diversi file, puoi trattare ogni file come un "modulo" da cui importare funzioni e/o classi. E.g., dato un file `amoeba.py` con contenuto

`amoeba.py`
```python
def foo(a, b):
    ...

class Amoeba:
    ...
```

puoi poi creare, nella stessa cartella, un file con contenuto

```python
from amoeba import Amoeba
from amoeba import foo

x = Amoeba()
y = foo(...)
...
```

**Nota:** L'`import` esegue il file che importa. Se hai del codice esterno alle funzioni/classi, questo viene eseguito ogni volta che fai l'import. Per buona pratica, nei file da cui vuoi importare funzioni/classi non inserire codice ulteriore.

### Documentazione

Quando sei in dubbio, sfrutta la [cheat sheet](https://informatica-per-le-biotecnologie-unipi.github.io/web25//static_files/cheat.pdf) o la documentazione di Python!

- Documentazione [costrutti](https://docs.python.org/3/tutorial/controlflow.html)
- Documentazione [collezioni](https://docs.python.org/3/tutorial/datastructures.html)
- Documentazione [eccezioni](https://docs.python.org/3/tutorial/errors.html)
- Documentazione [funzioni predefinite](https://docs.python.org/3/library/functions.html)

### Scrittura codice
Quando scrivi codice:
1. Identifica che categorie di dati ti servono
2. Identifica che tipo di manipolazioni vuoi farci
3. Traducile in Python con tipi esistenti/nuove classi
4. Struttura, su carta, un piccolo algoritmo per risolvere il problema
	1. Separa quando possibile funzionalità diverse, fino a raggiungere piccoli task relativamente semplici: divide et impera
	2. Identifica relazioni tra i task, e.g., per simulare la trascrizione del DNA devo estrarre triplette, convertire le triplette in aminoacidi, etc.
5. Traduci in Python: decidi cosa implementare come funzione, come metodo, etc.
6. Scrivi un paio di esempi guida per testare il tuo codice, e.g., un paio di piccoli genomi a mano su cui testare se il tuo codice funziona
7. Implementa separatamente tutte le diverse funzioni/algoritmi
8. Testa il tuo codice sugli esempi del punto sopra, partendo dai tuoi task base. Se falliscono, torna indietro, aggiusta, e torna al punto precedente

L'utilizzo di strumenti di AI per la scrittura di codice o documentazione **non è consentito**.

---

# Testi progetti


## Setting
I *killifish* sono oggetto di studio di tante ricerche sull'invecchiamento.
Gli studi si basano su analisi di due componenti complementari: una *genetica*, e una *comportamentale*.


<img class="ui medium centered image" style="border-radius: 8px;" src="{{ site.baseurl }}/_images/killifish.jpg">


### Killifish
Un killifish viene identificato da un codice alfanumerico della forma

```sh
STIRPE-GENERAZIONE-ID-SESSO
```

dove `STIRPE` indica una stringa di `3` caratteri indicante la stirpe, `GENERAZIONE` indica la generazione del killifish, e `ID` indica un identificativo per distinguere killifish della stessa generazione e stirpe, e.g., killifish fratelli, e `SESSO` indica il sesso del killifish. E.g., `ABC-5-0-M` indica un killifish maschio della quinta generazione della stirpe `ABC`, e con `ID` 0.


### Genetica
Ogni killifish ha un genoma `g` di lunghezza `100`, indicato attraverso una stringa di basi canoniche (`ACGT`).


### Comportamento
I movimenti del killifish nell'acquario vengono tracciati mediante la posizione su coordinate `x, y, z` del killifish rispetto all'acquario (rispettivamente lunghezza, larghezza, altezza).
Queste vengono monitorate una volta al secondo, pertanto a ogni pesce viene associata una sequenza come questa:

| Killifish | Tempo | x | y | z |
| - | ----- | - | - | - |
| ABC-5-0-M | 0     | 15 | 13 | 3 |
| ABC-5-0-M | 1     | 14 | 12 | 5 |
| ABC-5-0-M | 2     | 15 | 13 | 7 |
| ABC-5-0-M | ...     | ... | ... | ... |


Qui il killifish `ABC-5-0-M` stando quasi fermo, risale verso la superficie (`x, y` quasi uguali, `z` cambia rapidamente).


### File
I progetti elencati sotto sono da intendersi in riferimento ai dati di seguito:

- <a href="{{ site.baseurl }}/static_files/project/circadian_3giorni_10secondi.csv">circadian_3giorni_10secondi.csv</a>
- <a href="{{ site.baseurl }}/static_files/project/genomes_3giorni_10secondi.csv">genomes_3giorni_10secondi.csv</a>
- <a href="{{ site.baseurl }}/static_files/project/killifish_3giorni_10secondi.csv">killifish_3giorni_10secondi.csv</a>

Questi file contengono informazioni su genomi, condizioni sperimentali, e movimento di singoli killifish, come misurate ogni 10 secondi, per 3 giorni. Se il tuo computer lo permette, puoi utilizzare questi file alternativi:

- <a href="{{ site.baseurl }}/static_files/project/circadian_7giorni_3secondi.csv">circadian_7giorni_3secondi.csv</a>
- <a href="{{ site.baseurl }}/static_files/project/genomes_7giorni_3secondi.csv">genomes_7giorni_3secondi.csv</a>
- <a href="{{ site.baseurl }}/static_files/project/killifish_7giorni_3secondi.csv">killifish_7giorni_3secondi.csv</a>


### Librerie
Per svolgere il progetto, avrai bisogno di usare alcuni moduli, `pandas` e `bokeh`. Puoi installarli dall'interfaccia grafica di Pycharm ([guida online](https://www.jetbrains.com/help/pycharm/installing-uninstalling-and-upgrading-packages.html)).

Nota: in caso di scelte randomiche, il modulo [random](https://docs.python.org/3/library/random.html) di python (incluso automaticamente, non richiede installazione, ma un semplice `import random`) fornisce funzioni utili.


#### pandas
`pandas` permette di leggere, manipolare, e salvare diversi tipi di dati. La classe di interesse è `pandas.DataFrame`, che definisce una tabella con righe e colonne. Le prime sono indicizzate da un indice e/o numero di riga, mentre le seconde dal nome della colonna.
I dati sui killifish sono salvati in un file in formato `csv`, una tabella con valori separati da virgole, che puoi caricare in un `pandas.DataFrame`.

Negli esempi che seguono, assumi di avere un `DataFrame` in una variabile `df`.

### Indicizzazione

Per ottenere la riga i-esima, usa
```python
df.iloc[i]
```
o
```python
df.loc[i]
```

mentre per ottenere la colonna `c`, usa
```python
df[c]
```

Entrambe possono essere applicate a sequenze di indici/colonne, e.g.,
```python
df.iloc[[5, 23, 34]]
df[["matricola", "corso_di_studi", "media"]]
```

### Ricerca/filtro
Puoi filtrare anche righe che soddisfano determinate condizioni. Per filtrare tutti i minorenni da un DataFrame `censimento`, usa
```python
censimento[censimento["eta"] < 18]
```
Se vuoi utilizzare piu' condizioni in `and` o `or`, inseriscile tra parentesi, e usa `&` per `and` e `|` per `or`, e.g.,
```python
censimento[(censimento["eta"] >= 18) & (censimento["patente"] == "A1")]
```
identifica i maggiorenni che hanno la patente `A1`. Nota che le varie condizioni sono tra `()`.

### Unione (join)
Quando vuoi unire due DataFrame `df1, df2`, puoi utilizzare una `join` per creare un singolo DataFrame in cui righe con lo stesso valore in una colonna sono affiancate. E.g., con due DataFrame `censimento, incidenti`, entrambi con colonne `ID`,
```python
censimento = pd.DataFrame({
    "ID": [101, 102, 103],
    "age": [25, 42, 31]
})

incidenti = pd.DataFrame({
    "ID": [101, 103, 104],
    "car_crashes": [2, 0, 1]
})
dati_incrociati = pandas.merge(censimento, incidenti, on="ID")
# risultato
#     ID  age  car_crashes
# 0  101   25            2
# 1  103   31            0

```
`dati_incrociati` contiene le colonne di entrambi i DataFrame, tutte in riferimento a un singolo `ID`.


### To base Python
Per ottenere i valori di una o piu' colonne in forma di lista, usa
```python
df[columns].values.tolist()
```
In caso `columns` sia una singola colonna, otterrai direttamente una lista di valori, mentre in caso sia una sequenza, otterrai una sequenza di tuple contenenti i valori di ogni riga.

### Creazione di un DataFrame

Puoi creare un `pandas.DataFrame` usando dei dizionari con delle `str` come chiavi, e delle liste come valori, e.g.,
```python
data = {"col1": [1, 2], "col2": [3, 4]}
df = pd.DataFrame(data=data)
```
crea un `pandas.DataFrame` con colonne `col1` e `col2`. Le righe saranno `1, 3` e `2, 4`.


## bokeh

`bokeh` permette di creare grafici interattivi per la visualizzazione dati. Sono di particolare interesse diversi tipi di grafici:

| Grafico | Documentazione |
| - | - |
| line plot     | [link](https://docs.bokeh.org/en/latest/docs/user_guide/basic/lines.html) |
| scatter plot  | [link](https://docs.bokeh.org/en/latest/docs/user_guide/basic/scatters.html) |
| bar plot      | [link](https://docs.bokeh.org/en/latest/docs/user_guide/basic/bars.html) |
| heatmap       | [link](https://docs.bokeh.org/en/latest/docs/examples/topics/categorical/heatmap_unemployment.html) 

Dato un plot, lo puoi salvare in HTML (da aprire con un web browser), o PNG (immagine). Trovi [qui](https://docs.bokeh.org/en/latest/docs/first_steps/first_steps_7.html) un tutorial sul come farlo.


## Lista progetti

### Note utili
- **Codone.** Sequenza consecutiva di tre basi nel genoma, in una qualsiasi posizione. I codoni non si sovrappongono, e.g., `ABCDEF` ha codoni `ABC` e `DEF`, ma non `BCD`.
- **Distanza Manhattan.** Distanza percorsa nello spazio da un punto A a un punto B ([definizione](https://en.wikipedia.org/wiki/Taxicab_geometry)).
- **Distanza Euclidea.** Distanza percorsa nello spazio da un punto A a un punto B ([definizione](https://en.wikipedia.org/wiki/Euclidean_distance)).

### 1 - Crowding 

Considera la vasca come una griglia `(x, y, z)` di dimensioni `5 x 4 x 2`, in cui gli assi originali sono ridotti a celle di ugual misura. E.g., con una vasca di misure (20, 12, 6), le singole celle hanno misure (4, 3, 3). In ogni secondo, una singola cella ha un numero di killifish che vi risiedono, e pertanto una proporzione rispetto al numero totale di killifish vivi in quel secondo.

Calcola la media delle proporzioni di ogni griglia. Mostra i risultati in due heatmap, una per la griglia superiore (con `z = 1`) e uno per quella inferiore (`z = 0`).

---

### 2 - Variazioni genetiche

Dati i genomi dei killifish, possiamo trovare degli stessi codoni su entrambi, anche se in posizioni diverse, e.g., in `AACTGC` e `GGCAAC` il codone `AAC` si trova in posizione `0` e `3`, rispettivamente. Per ogni coppia `(A, B)` di genomi, seleziona randomicamente 10 codoni (5 da `A`, 5 da `B`), e per ognuno di essi calcola la differenza nelle posizioni in cui appaiono in `A` e `B`. Ignora i casi in cui un codone di un genoma non appare nell'altro. Calcola poi il totale di tali differenze, che misura lo shift genetico tra coppie.

Per ogni stirpe, calcola la media dello shift genetico tra tutti i killifish della stirpe. Mostra i risultati in un bar plot.

---

### 3 - Variazioni comportamentali


I killifish possono avere diversi movimenti caratteristici:

- **Up and down.** Il killifish risale fino alla superficie (`z > 8`), per poi riscendere a fondo vasca (`z < 3`).
- **Cross.** Partendo dall'angolo in basso a sinistra, il killifish sale in quello in alto a destra, va in quello in alto a sinistra, e scende in quello in basso a destra. Come angolo considera gli estremi della vasca con tolleranza di 2, e.g., l'angolo in basso a sinistra ha `x < 3`, `y < 3`, e `z < 3`.

Calcola quante volte ogni killifish esegue i diversi movimenti. Mostra i risultati su dei bar plot, uno per ogni tipo di movimento.

---

### 4 - Inbreeding

Dati i genomi dei killifish, calcoline il coefficiente di inbreeding. Tale coefficiente è basato sulla similarità tra coppie di genomi, calcolata come la proporzione di basi uguali nella stessa posizione. E.g.,

| Genoma A | Genoma B | Similarità |
| - | - | - |
| AAA | AAA | 1. |
| AAA | AAC | 0.6 |
| AAA | TAC | 0.3 |
| AAA | TGC | 0.0 |


Calcola tutte le similarità all'interno di ogni stirpe, ed estraine il massimo. Mostra i risultati su un bar plot.

---

### 5 - Friends

Calcola il vettore di socialità di un killifish a tua scelta. Dato un parametro di distanza $\alpha$, un killifish è parte di un "ritrovo" se si ritrova a distanza $\leq \alpha$ da almeno un altro killifish. Ogni secondo in cui almeno un killifish è parte di un ritrovo, il killifish "sociale", altrimenti "non sociale".

Calcola per quanti secondi al giorno il killifish è sociale. Mostra i risultati in un line plot: sull'asse `x` i giorni, sull'asse `y` il numero di secondi di socialità.


---

### 6 - Al ristorante

Assumi che i killifish si cibino una volta ogni 4 ore. Calcolino la distanza percorsa dal killifish nei 15 minuti precedenti e seguenti il feeding.
Dato un parametro $\beta$, considera ogni incremento/decremento di movimento inferiore/superiore al $\beta\%$ come un feeding di successo (il killifish si appisola, o preso dall'energia data dal cibo, scorrazza per la vasca).

Calcolino la percentuale di feeding di successo di ogni killifish. Mostra i risultati in un bar plot.

---

### 7 - Morphillifish

I killifish possono avere dei periodi di inattività in cui riposano. Considera come "riposo" una finestra $\omega$ di lunghezza fissa $\alpha$ (parametro) in cui il killifish non si muove piu' di $\beta$ (parametro), i.e., la distanza totale percorsa nella finestra $\omega$ è $\leq \beta$. Considera finestre $\omega$ che non si sovrappongono, e.g., una finestra sui primi 5 minuti, la seconda dal minuto 5 al 10, etc. Come distanza, considera la [Manhattan](https://en.wikipedia.org/wiki/Taxicab_geometry).

Calcola il numero di finestre a riposo di ogni killifish. Mostra i risultati in un bar plot.

---

### 8 - Vasca con vista

*Window surfing* indica un movimento in un cui un killifish si muove avanti e indietro su un lato (`x < 5`) della vasca, rimanendo pressochè fermo sugli assi rimanenti (assi `y, z`). Nel momento in cui il killifish si allontana dal lato (valori su asse `y` > 5), risale o riscende (variazioni in `z > 5`), il window surfing termina.

Considerando una finestra temporale, e.g., 5 minuti, calcola quante volte ogni killifish è in window surfing nella sua vita. Considera finestre temporali che non si sovrappongono, e.g., una finestra sui primi 5 minuti, la seconda dal minuto 5 al 10, etc., e somma il numero di volte in cui ogni killifish risulta in window surfing.

Mostra i tuoi risultati su un bar plot.

---

### 9 - Highlanderfish

I killifish sono tracciati da vita a morte: quando terminano le osservazioni, il killifish è deceduto. Il/i killifish "highlander" è il killifish a longevità maggiore.

Dati due genomi `A` e `B`, considera $\bar{d}$ come il numero di codoni di `A` che non appaiono in `B`. Considerando l'ordine in cui appaiono in `A`, la distanza genetica $d \leq \bar{d}$ è data dal massimo numero di codoni che appaiono in `A` e `B` *nello stesso ordine*. I.e., se l'$(i + 1)$-esimo codone di `A` appare in `B` dopo l'$i$-esimo, allora la distanza genetica è al piu' $i - 1$.

E.g., in
```python
A = "AAACGTTCG"
B = "TCGAAAGGG"
```
$\bar{d}$ ha valore 2 (`AAA` e `TCG` appaiono in entrambi), ma $d$ ha valore 1: in `B`, `AAA` appare dopo un codone che lo dovrebbe precedere (`AAA`). In
```python
A = "AAACGTTCG"
B = "AAATCGGGG"
```
invece $d$ ha valore 2: `TCG` appare in `B` dopo il primo codone (`AAA`).

Calcola la distanza $d$ tra l'highlander e ogni altro killifish. Mostrala su un line plot.


---

### 10 - Party rockers

I killifish vengono studiati in diverse fasi di luce/ombra alternate, e.g., 6 ore di luce e 6 di ombra, 8 ore di luce, 12 di ombra, etc. 
Calcola le distanze medie percorse dai ogni killifish nelle sue fasi di luce e di ombra.

Mostra i tuoi risultati con dei line plot. Crea un line plot per ogni gruppo di killifish in cui mostri le distanze percorse (in termini di distanza euclidea) da tutti i killifish con la stessa alternanza luce/buio.

---

### 11 - L'antenato

Dati due killifish, uno dei due puo' essere antenato dell'altro. L'antenato ha nel proprio genoma un codone che si trova anche nell'altro propri figli, mentre il discendente figli ha almeno un codone "esclusivo" che non si ritrova nell'antenato. Con $k$ codoni esclusivi, si stima un grado di distanza familiare di $\dfrac{k}{\beta}$, con $\beta$ parametro.

Considerando tutte le possibili coppie antenato-discendente, somma per ogni killifish il suo grado di distanza familiare, e ottieni un ranking di "ancestralità".

Mostra i tuoi risultati con un bar plot.


---

### 12 - Stalkillifish

Considera la vasca come una griglia `5 x 4 x 2` in cui gli assi sono ridotti a celle di ugual misura. E.g., con una vasca di misure (20, 12, 6), le singole celle hanno misure (4, 3, 3). Dati due killifish `A` e `B`, `B` segue `A` se si trova nella stessa cella nello stesso momento. Il numero di volte in cui questo accade costituisce lo *stalking index* di `B` verso `A`.

Calcola lo stalking index tra 10 killifish scelti randomicamente. Mostra i risultati in un bar plot.

---

### 13 - Killillillifish

Alcuni killifish mostrano segni di invecchiamento riscontrabili in codoni ripetuti consecutivamente nel genoma, e.g., `ACTTGCTGCTGCTTC` in cui `TGC` si ripete 3 volte di seguito. Il *coefficiente di ripetizione* e' il numero di codoni che si ripetono consecutivamente moltiplicato per il numero di codoni ripetuti. E.g., in `ACTTGCTGCTGCTTC`, il codone `TGC` si ripete 3 volte, ed e' l'unico a ripetersi: 3 * 1 = 3; in `ACTACTTGCTGC`, il codone `ACT` si ripete due volte, cosi' come il codone `TGC`: 2 * 2 = 4.

Considerando il coefficiente di ripetizione di ogni killifish, calcola il coefficiente minimo di ogni stirpe. Mostra i risultati in un bar plot.

---

### 14 - Speedster

Considera finestre giornaliere di 24 ore, e distanza Manhatann. Calcola la velocita' di ogni killifish (distanza percorsa tra un secondo e il successivo), e trova il killifish che ha avuto velocita' massima ogni giorno.

Calcola il numero di volte in cui ogni killifish e' stato il piu' rapido della giornata. Mostra i risultati in uno scatter plot: sull'asse `x`, il numero di giorni di vita del killifish, sull'asse `y` il suo numero di vittorie.

---

### 15 - The new generation

All'interno di una stirpe, calcola per ogni codone presente in almeno uno dei suoi killifish, e la sua frequenza in tutta la stirpe. Ordinali per frequenza, e mostra i risultati dei 5 codoni piu' frequenti in un bar plot per ogni stirpe.

---

### 16 - Linee

Considera la vasca come una griglia `(x, y, z)` di dimensioni `5 x 4 x 1`, in cui gli assi originali sono ridotti a celle di ugual misura. E.g., con una vasca di misure (20, 12, 6), le singole celle hanno misure (4, 3, 3). Nota che con `z = 1`, l'asse `z` viene ignorato, e la vasca ridotta a due dimensioni. I killifish si possono disporre su tale griglia su delle linee che vanno da un estremo all'altro, e.g., occupando la prima riga della griglia, la seconda colonna, etc. Considera solo linee parallele agli assi, i.e., nessuna linea obliqua.

Calcola il numero di volte in cui ogni possibile linea (righe da 1 a 4, colonne da 1 a 5) appare. Mostra i risultati in un bar plot.

---

### 17 - Love in the aquarium

Considera la vasca come una griglia `(x, y, z)` di dimensioni `5 x 4 x 2`, in cui gli assi originali sono ridotti a celle di ugual misura. E.g., con una vasca di misure (20, 12, 6), le singole celle hanno misure (4, 3, 3). Quando due killifish di sesso diverso si trovano nella stessa cella, sono ad un appuntamento romantico. Considerando ogni istanza in cui questo succede, calcola l'indice di amore di ogni coppia di killifish come il numero di istanze in cui i due killifish sono in un appuntamento insieme.

Mostra i risultati in un bar plot, considerando solo le top-10 coppie per indice.

---

### 18 - Nottambuli

Alcuni killifish soffrono di nottambulismo, e nelle fasi di buio si muovono come se fosse giorno. Per ogni killifish, crea un "indice di nottambulismo" che misura il rapporto tra il movimento totale (con distanza euclidea) diurno e quello notturno.

Mostra i risultati in un bar plot, ordinando i killifish per tale indice.
