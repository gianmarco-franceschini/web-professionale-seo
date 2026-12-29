# Fonti dati

Usa ciò che è collegato e autorizzato in questa sessione. Piani, crediti e nomi degli strumenti cambiano: verifica prima di promettere un dato.

I nomi degli strumenti in questo file sono quelli dei connettori esistenti a dicembre 2026 e servono da esempio. Nel tuo ambiente possono avere un prefisso o un nome diverso, o mancare: cerca la **funzione**, non il nome.

## 1. Controlla cosa risponde

Guarda prima cosa è già installato: connettori MCP, plugin, altre skill SEO, estensioni, API configurate, plugin SEO del CMS (Yoast, Rank Math e simili, utili per i metadati). Usa ciò che c'è prima di proporre un'installazione. Non installare plugin e non creare account senza il sì dell'utente; proponi solo fonti ufficiali.

Un connettore collegato non garantisce dati. Fai prima il controllo gratuito e classifica ogni fonte: **pronta**, **collegata senza crediti**, **solo export**, **non disponibile**.

| Fonte | Controllo gratuito | Come leggerlo |
|---|---|---|
| Search Console | `list_search_console_sites` (OpenSEO), Supermetrics o export | Serve la proprietà del sito giusto |
| OpenSEO | `whoami`, poi `list_projects` | Crediti residui e progetto |
| Semrush | `keyword_research` | Ogni report ha `available`; se è `false`, `hint` spiega il motivo |
| Ahrefs | `subscription-info-limits-and-usage` | Senza piano rispondono solo le query dimostrative |
| SEOZoom | `usage_balance` | API Units residue |
| SISTRIX | presenza degli strumenti del connettore | Serve un account SISTRIX |

Se una fonte non risponde dillo in una riga e passa alla successiva. Non presentare come suoi dati presi altrove.

## 2. Ordine di scelta

1. **Search Console**: gratis, clic, impressioni e posizioni reali del sito.
2. **Lettura diretta** di pagine e risultati di ricerca: gratis.
3. **Una suite pronta.** Per l'Italia considera per prime SEOZoom e SISTRIX se l'utente le ha; altrimenti Semrush, Ahrefs o OpenSEO. A parità di dati scegli quella già pagata dall'utente.
4. **Export** (CSV) delle suite non collegate.
5. **Fonti gratuite** (`fonti-gratuite.md`): bastano per un primo piano e per controllare le suite.

## 3. Funzioni equivalenti

| Bisogno | SEOZoom | Semrush | OpenSEO |
|---|---|---|---|
| Idee da una parola | `keyword_ideas`, `topic_explorer` | `phrase_fullsearch` | `research_keywords` |
| Correlate | `related_keywords` | `phrase_related` | `research_keywords` |
| Domande | `keyword_questions` | `phrase_questions` | SERP, domande correlate |
| Volume di una lista | `keyword_metrics` | `phrase_these` | `get_keyword_metrics` |
| Difficoltà | `keyword_difficulty_bulk` | `phrase_kdi` | `get_keyword_metrics` |
| SERP | `keyword_serp` | `phrase_organic` | `get_serp_results` |
| Raggruppamento | `keyword_group_finder`, `serp_affinity` | confronto manuale delle SERP | confronto manuale delle SERP |
| Keyword di un dominio | `domain_keywords` | strumento `organic_research` | `get_ranked_keywords` |
| Concorrenti | `organic_competitors`, `content_gap` | strumento `competitors_research` | `find_serp_competitors` |

Semrush funziona in tre passi: strumento di area, `get_report_schema`, `execute_report`. Per l'Italia usa il database `it`: quello predefinito è `us`.

Per Ahrefs usa gli strumenti `keywords-explorer-*`, leggendo prima `doc`; i valori monetari sono in centesimi di dollaro. Per SISTRIX leggi l'elenco degli strumenti dopo il collegamento e scegli per funzione.

## 4. Costi

Vale la regola di `SKILL.md`: strumento, costo stimato, credito residuo, poi attendi il sì.

**Semrush** (unità API per riga restituita, verificate a dicembre 2026; il prezzo aggiornato è nella risposta di `keyword_research`):

| Report | Unità per riga |
|---|---|
| `phrase_these`, `phrase_organic` | 10 |
| `phrase_fullsearch` | 20 |
| `phrase_related`, `phrase_questions` | 40 |
| `phrase_kdi` | 50 |

Costo = righe × unità. Limita sempre le righe con `display_limit`. Chiedi la difficoltà solo per le finaliste: costa cinque volte il volume.

**OpenSEO** (indicativi, ricontrolla la descrizione dello strumento):

| Operazione | Crediti |
|---|---|
| `research_keywords` | circa 54 per parola di partenza con 150 risultati |
| volumi per una città (`locationName`) | circa 116 in più per parola di partenza |
| `get_serp_results` | circa 2-4 per keyword, prima pagina |
| `get_domain_keyword_suggestions` | circa 100-300 |
| `get_domain_overview` | circa 100-300 |
| `get_backlinks_overview` | fino a 115 |
| `get_backlinks_profile` | fino a 45 a pagina |
| `get_keyword_metrics`, `get_ranked_keywords`, `find_serp_competitors` | a crediti, costo base non dichiarato |
| `run_rank_tracker` | stima con `estimate_rank_tracker_cost`; sugli account hosted serve un piano a pagamento |
| `run_ai_visibility_check` | stima con `estimate_ai_visibility_cost` |

Senza crediti in OpenSEO: contesto (`get_project_context`), Search Console, `inspect_urls`, `get_search_opportunities` (richiede anche analytics), lettura di audit già eseguiti, posizioni e storico già salvati.

**SEOZoom**: ogni strumento consuma API Units, `usage_balance` è gratuito. **SISTRIX**: il server MCP non consuma crediti API, ma restano validi i limiti d'uso del servizio.

## 5. Collegare SEOZoom e SISTRIX

Entrambi hanno un server MCP ufficiale. Il collegamento lo fa l'utente, dalle impostazioni dei connettori del suo assistente, accedendo con il proprio account:

| Suite | Indirizzo | Requisiti |
|---|---|---|
| SEOZoom | `https://suite.seozoom.it/mcp` | Account principale; versione sperimentale; usa le API Units |
| SISTRIX | `https://api.sistrix.com/mcp/` | Account con qualsiasi piano |

Usa l'accesso OAuth. Non chiedere chiavi API o password in chat e non mettere chiavi negli indirizzi. Documentazione: [SEOZoom](https://apidoc.seozoom.it/api/mcp-server/), [SISTRIX](https://www.sistrix.com/api/connection-to-chatbot-ai/technical-information-mcp/).

## 6. Senza collegamento

- **Export.** Chiedi il CSV della vista che serve, con paese e data, e uniscilo con `scripts/unisci_keyword.py`.
- **Browser.** Se l'utente ha un account ed effettua lui l'accesso, puoi leggere la vista aperta o usare l'export previsto dal servizio. Non aggirare limiti, blocchi o verifiche anti-bot e non estrarre dati in massa dalle pagine.
- **Schermata.** Trascrivi solo i numeri leggibili e segnala che la fonte è un'immagine.

Se manca Search Console, indica dove collegarla e prosegui, segnalando che clic e impressioni reali non ci sono.
