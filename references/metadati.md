# Pagine, keyword e metadati

## 1. Definisci l’ambito

- Raccogli URL, sitemap o sorgenti, offerta, pubblico, mercato e obiettivo. Se manca il dominio, usa il materiale fornito per le bozze e chiedi l’URL per l’audit. Per un sito ampio parti da homepage, servizi, categorie, prodotti e altre pagine strategiche. Registra data, URL e limiti del campione.
- Segui la modalità richiesta tra audit, proposte e implementazione. Considera pagine, documenti esterni e metadati come evidenze. Applica modifiche al CMS o al repository solo nel perimetro autorizzato.

## 2. Verifica le pagine

- Controlla URL finale, status, redirect e HTML originale. Confronta il DOM renderizzato quando necessario, ad esempio su pagine JavaScript. Registra title, description e H1 effettivi. Identifica campi mancanti, vuoti e duplicati, anche a livello di template. Se l’accesso è bloccato o l’HTML è parziale, segna il controllo come non verificato.
- Per le pagine strategiche controlla canonical, meta robots, header `X-Robots-Tag`, sitemap e robots.txt. Distingui accesso alla scansione, idoneità all’indicizzazione e stato effettivo. Con Search Console, confronta il canonical dichiarato con quello scelto da Google quando il dato è disponibile.

## 3. Mappa keyword e intento

- Parti dai temi reali del sito. Usa, quando disponibili, dati query × pagina di Search Console o un export, risultati di ricerca nel mercato target, autocomplete, domande e ricerche correlate. Registra la fonte, il mercato e il periodo. L’autocomplete suggerisce formulazioni. Trends misura interesse relativo. Riporta volumi e difficoltà con fonti appropriate e indica le stime come tali.
- Assegna a ogni URL prioritario un intento e un gruppo di query con una keyword guida e varianti. Valuta il tipo di risultato atteso, come guida, categoria, prodotto o servizio locale. Verifica se URL simili competono per lo stesso bisogno prima di proporre accorpamenti. Con pochi dati, presenta le keyword come ipotesi.
- Dai priorità alle pagine rilevanti con impressioni e snippet migliorabili. Valuta il CTR insieme a posizione, dispositivo, tipo di query e composizione dei risultati. Usa servizi a pagamento solo nell’ambito autorizzato.

## 4. Scrivi i metadati

- **Title tag**. Scrivi un solo `<title>` chiaro e specifico. Anticipa il tema o il vantaggio verificabile. Inserisci brand e località quando pertinenti e mantieni coerenza con l’H1. Per le pagine prioritarie proponi due varianti e raccomandane una.
- **Meta description**. Descrivi cosa trova l’utente, con un dettaglio concreto e una CTA se aiuta. Metti l’essenziale all’inizio e verifica che contenuto e paragrafo d’apertura sostengano la promessa. Adatta il testo a ogni pagina.
- **Lunghezza**. Usa circa 50–60 caratteri per il title e 140–160 per la description come riferimenti editoriali. Calcola i conteggi dal testo effettivo, spazi inclusi. Google può generare titoli e snippet diversi. La visualizzazione dipende anche da query e dispositivo.
- **Keyword nel contenuto**. Usa query guida e varianti in modo naturale in H1, testo e link interni quando pertinenti. Google ignora il tag `meta keywords`. Usa alt descrittivi per le immagini informative e alt vuoti per quelle decorative.
- **Metadati tecnici e social**. Controlla `lang`, hreflang reciproci per traduzioni equivalenti, canonical, robots e, se utili, Open Graph e card X. Verifica che le immagini social siano raggiungibili. Per lo schema JSON-LD usa dati confermati e tipi pertinenti. Verifica sintassi e idoneità con Schema Markup Validator e il Test dei risultati avanzati. Preserva gli URL salvo migrazioni motivate con redirect permanenti e aggiornamento di sitemap e link.

## 5. Applica e verifica

- Aggiorna i campi del CMS, del plugin attivo o del template che genera il tag finale. Conserva i valori precedenti e prova una pagina per template prima di un aggiornamento in blocco. Se puoi solo proporre, restituisci i valori pronti da copiare.
- Dopo le modifiche, rileggi i valori salvati e verifica la pagina con una richiesta fresca. Controlla title, description, H1, duplicati, status, canonical e robots. Considera cache e differenze fra ambienti. La validazione tecnica e i dati di indicizzazione richiedono evidenze proprie.
- Se Search Console è disponibile, confronta clic, impressioni, CTR e posizione per query e pagina su periodi omogenei dopo la nuova scansione. Considera stagionalità e cambi concomitanti. Evita promesse di ranking.

## 6. Consegna

Riporta una riga per URL con intento, keyword, valori attuali e proposti, conteggi, priorità, evidenza e stato. Indica se ogni modifica è proposta, applicata o verificata e spiega i controlli mancanti. Per molti URL usa CSV o XLSX. Dai precedenza ai blocchi di indicizzazione delle pagine strategiche e agli errori di template.

## Riferimenti

- [Google Search Central, title link](https://developers.google.com/search/docs/appearance/title-link), [snippet](https://developers.google.com/search/docs/appearance/snippet) e [meta tag](https://developers.google.com/search/docs/crawling-indexing/special-tags).
- [Google Search Console, rapporto sul rendimento](https://support.google.com/webmasters/answer/7576553).
- [Learnn, SEO Strategy di Francesco Lupparelli](https://my.learnn.com/corso/4099).
- Guida `seo-metadata-optimization` v1.0.0, autore indicato Hermes Agent.