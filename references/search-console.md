# Search Console: collegamento, sitemap e indicizzazione

## Cosa serve dall'utente

L'accesso all'account Google e i clic di conferma li fa l'utente. Non chiedere password. Senza un collegamento autorizzato guida passo passo e fatti mandare il testo o una schermata di ciò che compare.

## Verifica della proprietà

| Caso | Tipo di proprietà | Metodo |
|---|---|---|
| Dominio proprio con accesso al DNS | Dominio | record DNS TXT |
| Sottodominio di un hosting (per esempio `*.vercel.app`) | Prefisso URL | file HTML o meta tag |

- **Meta tag:** nella `<head>` della homepage.
- **File HTML:** nella radice del sito, con nome e contenuto identici a quelli scaricati da Google.
- Dopo la pubblicazione apri l'indirizzo e controlla: status 200, contenuto identico, **nessun reindirizzamento**. Gli hosting con URL "puliti" (per esempio `cleanUrls` su Vercel) reindirizzano i file `.html`: disattiva l'opzione o aggiungi un'eccezione.
- Tag e file devono restare online anche dopo. Aggiungili anche ai sorgenti, altrimenti la pubblicazione successiva li cancella.

## Sitemap

Controlla che risponda 200 e contenga solo URL canonici e indicizzabili. Poi: menu **Sitemap**, inserisci il percorso (`sitemap.xml`), **Invia**. "Inviata" non significa "indicizzata".

## Controllo URL

Incolla l'indirizzo completo nella barra in alto. Se non è su Google, **Richiedi indicizzazione**. C'è una quota giornaliera: se è superata, riprova il giorno dopo. La richiesta non garantisce né tempi né inclusione. Non usare la Indexing API per pagine normali: Google la riserva a offerte di lavoro e dirette.

## Con un collegamento autorizzato

Gli strumenti cambiano nome da un ambiente all'altro (OpenSEO, Supermetrics, Composio e altri):

| Bisogno | Funzione da cercare |
|---|---|
| Proprietà disponibili | elenco siti |
| Sitemap | invio e stato della sitemap |
| Stato di una pagina | ispezione URL (`inspect_urls`) |
| Clic, impressioni, posizioni | rendimento (`get_search_console_performance`) |

Inviare sitemap o aggiungere proprietà modifica l'account: fallo solo se richiesto. La richiesta di indicizzazione resta un clic dell'utente.

## Dopo

Un sito nuovo può impiegare giorni o settimane. Ricontrolla il rapporto **Pagine** dopo circa una settimana e il **Rendimento** dopo almeno 28 giorni.
