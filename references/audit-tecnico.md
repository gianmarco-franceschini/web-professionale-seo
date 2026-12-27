# Audit tecnico

## Raccolta

1. Se esiste un audit recente, leggilo (`get_audit_status`, `get_audit_issues`, `get_audit_pages`).
2. Altrimenti, con il consenso previsto per i costi, avvia `run_site_audit`. Scegli `maxPages` in base al sito; i piani gratuiti arrivano a 50. `runLighthouse` serve se si parla di velocità. `renderJavaScript` ha un costo: usalo solo se la scansione semplice è bloccata o i contenuti mancano.
3. Senza strumento di scansione, controlla a campione robots.txt, sitemap, homepage e una pagina per tipo, e dichiara il campione.

## Controlli

| Area | Cosa verificare |
|---|---|
| Accesso | status, redirect e catene, robots.txt, blocchi del server |
| Indicizzazione | noindex, canonical, sitemap, stato con `inspect_urls` se disponibile |
| Struttura | link interni rotti, pagine orfane o molto profonde, URL duplicati |
| Contenuto | pagine sottili o duplicate, title, description, H1 |
| Prestazioni | LCP ≤ 2,5 s, INP ≤ 200 ms, CLS ≤ 0,1 |
| Mobile e sicurezza | HTTPS, contenuti misti, resa da telefono |
| Dati strutturati | validità e coerenza con il contenuto visibile |

Lighthouse è un test di laboratorio e non misura l'INP degli utenti reali. Per i Core Web Vitals reali usa il rapporto di Search Console o dati CrUX, se disponibili.

## Verifica

Controlla a mano i problemi critici prima di riportarli: uno scanner può sbagliare. Raggruppa per causa (per esempio un template), non per singolo URL. Un noindex o un canonical può essere voluto: chiedi.

## Risultato

Tabella: priorità, problema, pagine coinvolte, evidenza, come risolvere, sforzo, chi.
