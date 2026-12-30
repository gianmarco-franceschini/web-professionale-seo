# Pagine, keyword e metadati

## 1. Definisci l’ambito

- Raccogli URL, sitemap o sorgenti, offerta, pubblico, mercato e obiettivo. Se manca il dominio, usa il materiale fornito per le bozze e chiedi l’URL per l’audit. Per un sito ampio parti da homepage, servizi, categorie, prodotti e altre pagine strategiche. Registra data, URL e limiti del campione.
- Segui la modalità richiesta tra audit, proposte e implementazione. Considera pagine, documenti esterni e metadati come evidenze. Applica modifiche al CMS o al repository solo nel perimetro autorizzato.

## 2. Verifica le pagine

- Controlla URL finale, status, redirect e HTML originale. Confronta il DOM renderizzato quando necessario, ad esempio su pagine JavaScript. Registra title, description e H1 effettivi. Identifica campi mancanti, vuoti e duplicati, anche a livello di template. Se l’accesso è bloccato o l’HTML è parziale, segna il controllo come non verificato.
- Per le pagine strategiche controlla canonical, meta robots, header `X-Robots-Tag`, sitemap e robots.txt. Distingui accesso alla scansione, idoneità all’indicizzazione e stato effettivo. Con Search Console, confronta il canonical dichiarato con quello scelto da Google quando il dato è disponibile.

## 3. Mappa keyword e intento

- Parti dai gruppi di `ricerca-keyword.md`. Se non ci sono, fai almeno il percorso gratuito per le pagine prioritarie.
- Assegna a ogni URL un intento, una keyword guida e poche varianti. Verifica se URL simili competono per lo stesso bisogno prima di proporre accorpamenti. Con pochi dati, presenta le keyword come ipotesi.
- Dai priorità alle pagine rilevanti con impressioni e snippet migliorabili. Valuta il CTR insieme a posizione, dispositivo, tipo di query e composizione dei risultati.

### Dagli strumenti ai titoli

Usa i passi che gli strumenti disponibili consentono, in quest'ordine. Costi e consenso in `fonti.md`.

1. **Stato attuale:** `scripts/estrai_metadati.py` (gratis) o l'audit della suite (`run_site_audit`, poi `get_audit_issues`).
2. **Query reali:** Search Console per coppie query e pagina; per una pagina filtra sul suo URL. Le priorità sono le query in posizione 4-20 con molte impressioni.
3. **Domanda:** volumi e difficoltà solo per le candidate (`get_keyword_metrics` o la funzione equivalente).
4. **SERP:** primi risultati nell'area giusta (`get_serp_results` o lettura diretta): tipo di pagina, promesse usate nei titoli, cosa manca.
5. **Scrittura e controllo:** sezione 4, poi `scripts/controlla_metadati.py`.
6. **Dopo la pubblicazione:** rileggi con `estrai_metadati.py`, controlla `inspect_urls`, confronta il CTR dopo almeno 28 giorni.

Senza Search Console salta il passo 2 e presenta le keyword come ipotesi. Non riscrivere il title di una pagina che rende bene solo per rientrare in una lunghezza.

```bash
python3 scripts/estrai_metadati.py --sitemap https://sito.it/sitemap.xml -o metadati.csv
python3 scripts/controlla_metadati.py metadati.csv
```

## 4. Scrivi i metadati

### Prima di scrivere

Per ogni pagina annota: chi cerca e cosa vuole ottenere; che cosa offre davvero la pagina; due o tre fatti verificabili che la distinguono (prezzo, tempi, zona, specializzazione, quantità, garanzia); la prossima azione. Guarda i titoli dei primi risultati: rispondi allo stesso bisogno, ma non ripetere la formula che usano tutti. Se i fatti mancano, chiedili o lasciali fuori: non inventarli.

### Title

- Descrivi la pagina in modo preciso e breve, con la keyword guida in forma naturale, di solito all'inizio, e **un solo** elemento distintivo.
- Metti località e marchio quando servono. Il marchio va in fondo, in forma breve; nella homepage può venire prima. Un separatore basta.
- Una keyword compare una volta. Niente elenchi di varianti, maiuscole continue, "Home", "Benvenuti", "il migliore" senza prova, anni non aggiornati nella pagina.
- Ogni pagina ha un title diverso nella sostanza, non solo per una parola.
- Scrivi nella lingua della pagina. Title e H1 parlano della stessa cosa ma possono avere parole diverse.

Schemi da adattare all'intento, non da applicare in serie:

| Intento | Schema |
|---|---|
| Servizio locale | Servizio + città + elemento distintivo, marchio |
| Prodotto o categoria | Prodotto + caratteristica che orienta la scelta, marchio |
| Guida | Domanda o risultato + ambito preciso |
| Confronto | A o B + criterio di scelta |
| Homepage | Marchio + cosa fa, per chi o dove |

### Meta description

- Prima frase: che cosa trova l'utente, con il fatto più utile. Seconda: un dettaglio concreto o come procedere. L'azione deve esistere nella pagina.
- Aggiungi informazioni al title, non ripeterlo.
- Usa la keyword guida solo se cade naturale. Niente elenchi di parole chiave.
- Google crea lo snippet soprattutto dal testo della pagina: cura anche il paragrafo iniziale, che deve sostenere la stessa promessa.

**Esempio** (attività inventata)

| | Title | Description |
|---|---|---|
| Debole | Home, Idraulico Verona, Idraulici Verona, Pronto intervento | Siamo leader nel settore con soluzioni a 360 gradi per ogni esigenza. Contattaci! |
| Migliore | Idraulico a Verona: riparazioni in giornata, Rossi | Perdite, scarichi e caldaie a Verona e provincia. Preventivo scritto prima di iniziare e uscita in giornata per le urgenze. Chiama o invia una foto. |

La versione migliore vale solo se preventivo, tempi e zona sono confermati dal titolare.

### Varianti e scelta

Per le pagine prioritarie scrivi due title con un'idea diversa (per esempio beneficio e specificità), non due sinonimi. Raccomandane uno e spiega perché in una riga.

### Lunghezza

Usa circa 50-60 caratteri per il title e 140-160 per la description come riferimenti editoriali. Google non fissa un limite e taglia in base alla larghezza dello schermo: metti l'essenziale all'inizio e non allungare per riempire. Conta i caratteri con uno strumento, non a occhio:

```bash
python3 scripts/controlla_metadati.py metadati.csv
```

Il file ha le colonne `url`, `title`, `description` e, se vuoi, `h1` e `keyword`. Lo script segnala lunghezze, campi vuoti e duplicati; la qualità del testo la giudichi tu. Senza script usa un contatore di caratteri o scrivi "conteggio da verificare".

### Altri elementi

- **H1, titoli e testo.** Un H1 chiaro. Usa keyword guida e varianti in modo naturale in titoli, testo e link interni. Google ignora il tag `meta keywords`. Alt descrittivi per le immagini informative, vuoti per quelle decorative.
- **Slug.** Breve, leggibile, stabile. Preserva gli URL esistenti salvo migrazioni motivate, con redirect permanenti e aggiornamento di sitemap e link.
- **Social.** Open Graph e card X con title e description adatti alla condivisione, immagine raggiungibile e URL canonico.
- **Tecnici.** Controlla `lang`, hreflang reciproci per traduzioni equivalenti, canonical e robots. Per JSON-LD usa dati confermati e tipi pertinenti, verificati con Schema Markup Validator e il Test dei risultati avanzati.

### Controllo finale

Rileggi ogni coppia e riscrivila se una risposta è no: la capirebbe chi non conosce l'azienda? Potrebbe stare solo su questa pagina? Ogni promessa si trova nella pagina? Suona naturale letta ad alta voce?

## 5. Applica e verifica

- Aggiorna i campi del CMS, del plugin attivo o del template che genera il tag finale. Conserva i valori precedenti e prova una pagina per template prima di un aggiornamento in blocco. Se puoi solo proporre, restituisci i valori pronti da copiare.
- Dopo le modifiche, rileggi i valori salvati e verifica la pagina con una richiesta fresca. Controlla title, description, H1, duplicati, status, canonical e robots. Considera cache e differenze fra ambienti. La validazione tecnica e i dati di indicizzazione richiedono evidenze proprie.
- Se Search Console è disponibile, confronta clic, impressioni, CTR e posizione per query e pagina su periodi omogenei dopo la nuova scansione. Considera stagionalità e cambi concomitanti. Evita promesse di ranking.

## 6. Consegna

Riporta una riga per URL con intento, keyword guida, title e description attuali, title proposto e alternativa, description proposta, H1, conteggi, motivo della scelta, fatti da confermare, priorità e stato. Indica se ogni modifica è proposta, applicata o verificata e spiega i controlli mancanti. Per molti URL usa CSV o XLSX. Dai precedenza ai blocchi di indicizzazione delle pagine strategiche e agli errori di template.

## Riferimenti

- [Google Search Central, title link](https://developers.google.com/search/docs/appearance/title-link), [snippet](https://developers.google.com/search/docs/appearance/snippet) e [meta tag](https://developers.google.com/search/docs/crawling-indexing/special-tags).
- [Google Search Console, rapporto sul rendimento](https://support.google.com/webmasters/answer/7576553).
- [Learnn, SEO Strategy di Francesco Lupparelli](https://my.learnn.com/corso/4099).
- Guida `seo-metadata-optimization` v1.0.0, autore indicato Hermes Agent.