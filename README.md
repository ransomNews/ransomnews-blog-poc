# ransomnews-blog-poc

Proof of concept del blog statico di ransomNews: i documenti vivono come file
markdown in `content/`, uno script (`tools/build.py`) li trasforma in pagine
HTML con i template di `templates/`, e una GitHub Action pubblica il
risultato a ogni commit, indice compreso.

Niente CMS, niente pannello admin, niente database: quello che non c'è non si
può rompere e non va difeso.

- `content/` · un file markdown per documento (titolo, data e descrizione in testa)
- `templates/` · l'aspetto delle pagine e dell'indice
- `tools/build.py` · lo script che genera tutto (circa 70 righe, leggibile)
- `.github/workflows/build.yml` · la pubblicazione automatica

In produzione cambierebbe solo l'ultimo passo: invece di GitHub Pages, la
Action caricherebbe le pagine su ransomnews.online accanto al resto del sito.

## Licenza

Articoli e contenuti del repo: [CC BY 4.0](LICENSE.md). Liberi di condividere e riutilizzare, anche per uso commerciale, citando ransomNews.
