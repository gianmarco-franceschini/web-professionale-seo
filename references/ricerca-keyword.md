# Ricerca keyword

Funziona anche per un sito nuovo o senza Search Console. Strumenti e costi sono in `fonti.md`, le alternative senza spesa in `fonti-gratuite.md`: leggili prima di scegliere.

## 1. Perimetro

Fissa paese, lingua, area servita, dispositivo se conta, offerta e pagine esistenti. Senza un'area precisa i volumi non sono confrontabili. Se manca un dato indispensabile chiedilo una volta sola, insieme agli altri.

## 2. Parole di partenza

Ricavale da servizi e prodotti, problemi del cliente detti con parole sue, area servita, sito attuale, query di Search Console e keyword dei concorrenti. Separa marca e non marca. Ne bastano 5-10 buone: ogni parola in più moltiplica i costi.

## 3. Livello di ricerca

Verifica quali fonti rispondono davvero, poi scegli il livello più economico che risolve la richiesta.

| Livello | Quando | Fonti |
|---|---|---|
| Gratis | Primo giro, nessun credito | Fonti di `fonti-gratuite.md`, export dell'utente |
| Una suite | Servono volumi e difficoltà | Una fra SEOZoom, Semrush, SISTRIX, Ahrefs, OpenSEO |
| Confronto | Keyword decisive, investimento importante | Una seconda suite, solo sulle 10-20 keyword finaliste |

Interrogare tutte le suite su tutta la lista costa molto e aggiunge poco: usa la seconda come controllo, non come doppione.

## 4. Espansione

Copri questi tipi di ricerca, con la funzione corrispondente della fonte scelta (tabella in `fonti.md`):

- varianti e code lunghe che contengono la parola di partenza;
- sinonimi e termini correlati che non la contengono;
- domande;
- confronti, prezzi, "vicino a me", problemi e rimedi;
- keyword dei concorrenti che il sito non copre (`concorrenti-keyword.md`);
- per un'attività locale, varianti con città, provincia e quartiere.

## 5. Unione e pulizia

Con due o più export usa lo script, che riconosce le colonne, unisce le keyword uguali e tiene separati i valori di ogni fonte:

```bash
python3 scripts/unisci_keyword.py semrush=a.csv seozoom=b.csv gsc=c.csv -o keyword.csv
```

Per gli export di un concorrente aggiungi il dominio: `sistrix@concorrente.it=d.csv`. Leggi gli avvisi: indicano colonne non riconosciute e valori discordanti. Se non puoi eseguire script, applica a mano le stesse regole.

- Non fare la media dei volumi di fonti diverse: ogni suite li stima a modo suo. Scegli una fonte principale per ordinare la lista e usala per tutte le keyword.
- Non confrontare la difficoltà di una suite con quella di un'altra: le scale sono diverse.
- La concorrenza di Google Ads riguarda gli annunci, non la difficoltà organica.
- Non sommare varianti che condividono lo stesso volume.
- Se due fonti danno volumi molto distanti, riportali entrambi e abbassa la certezza.

Poi togli ciò che è fuori offerta o fuori area. Le keyword con il nome di un concorrente vanno in un elenco a parte.

## 6. Verifica della SERP

Per la keyword guida di ogni gruppo importante guarda i risultati reali nell'area giusta: tipo di pagina che vince, mappa locale, annunci, risposta AI, forza dei siti presenti. La SERP corregge sia l'intento dichiarato dalla suite sia la difficoltà. Se domina un tipo di pagina che il sito non può offrire, abbassa la priorità.

## 7. Gruppi e pagine

Raggruppa per intento. Nei casi dubbi confronta i primi 10 risultati: se molti URL coincidono basta una pagina; se quasi nessuno coincide servono pagine diverse. Con una sovrapposizione parziale tieni una pagina sola con sezioni dedicate, e separa solo se l'attività ha offerta e contenuti distinti per entrambe. Assegna ogni gruppo a una pagina esistente o da creare e segnala le pagine che competono fra loro.

## 8. Priorità

Valuta nell'ordine e scrivi il motivo:

1. **Pertinenza:** l'attività offre davvero ciò che si cerca?
2. **Valore:** quanto è vicina a un contatto o a un acquisto?
3. **Fattibilità:** SERP, difficoltà e posizione attuale. Una query già in posizione 5-20 è spesso la via più breve.
4. **Domanda:** volume, stagionalità, tendenza.

Usa Alta, Media, Bassa. Un volume zero o mancante non esclude una ricerca locale o molto specifica: segnalalo.

## Risultato

Tabella (CSV o XLSX se lunga): gruppo, keyword guida, varianti, intento, volume, fonte del volume, area, data, difficoltà con fonte, posizione attuale, pagina, azione (migliora, crea, unisci, ignora), priorità, motivo, certezza.

Certezza **alta**: dati di Search Console, oppure due fonti concordi e SERP controllata. **Media**: una suite e SERP controllata. **Bassa**: una sola fonte senza SERP, oppure solo autocomplete.

Chiudi con le 5 keyword da cui partire e il perché, le fonti usate, quelle non disponibili e i crediti spesi. Senza dati di volume presenta l'elenco come ipotesi e non stimare numeri.

Se la richiesta comprende titoli e metadati, passa i gruppi a `metadati.md`: keyword guida, varianti, intento e pagina sono il suo punto di partenza.
