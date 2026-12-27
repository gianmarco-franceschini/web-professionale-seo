# Fonti dati

Usa ciò che è collegato e autorizzato in questa sessione. Verifica la disponibilità prima di promettere un dato: piani e crediti cambiano.

## Ordine di scelta

1. **Google Search Console** (tramite OpenSEO, Supermetrics o export): gratis, dati reali di clic, impressioni e posizioni.
2. **Lettura diretta delle pagine** (HTML, robots.txt, sitemap): gratis.
3. **OpenSEO**: a crediti.
4. **Semrush, Ahrefs, SEOZoom, Sistrix**: solo se l'account risponde con dati. Per SEOZoom e Sistrix senza collegamento, chiedi un export (CSV/XLSX).

## OpenSEO

Chiama `list_projects`, poi `get_project_context`. `whoami` mostra i crediti.

Senza crediti: contesto, Search Console, `inspect_urls`, `get_search_opportunities` (richiede anche analytics), lettura di audit già eseguiti, posizioni e storico già salvati.

Con crediti (indicativi, ricontrolla la descrizione dello strumento):

| Operazione | Costo |
|---|---|
| `research_keywords` | circa 54 per parola di partenza |
| `get_domain_overview` | circa 100-300 |
| `get_backlinks_overview` | fino a 115 |
| `get_backlinks_profile` | fino a 45 a pagina |
| `get_keyword_metrics`, `get_ranked_keywords`, `find_serp_competitors` | a crediti, costo non dichiarato |
| `run_rank_tracker` | stima con `estimate_rank_tracker_cost`; sugli account hosted serve un piano a pagamento |
| `run_ai_visibility_check` | stima con `estimate_ai_visibility_cost` |

Con pochi crediti, raggruppa le keyword in una sola chiamata e limita i risultati.

Se manca Search Console, indica dove collegarla e prosegui, segnalando che clic e impressioni reali non ci sono.
