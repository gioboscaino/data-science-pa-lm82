# Data Science Pa · LM-82 UniPa

App web per gli studenti del corso di laurea magistrale LM-82 Statistica e Data Science (Università di Palermo, corso 2315): orari delle lezioni, calendario esami, docenti, aule e link utili. Ha la stessa struttura dell'app della triennale L-41, con i colori in blu.

## Come si aggiorna

- **Esami**: ogni lunedì la GitHub Action `Aggiorna esami` legge gli appelli dalla pagina ufficiale del corso 2315 e aggiorna `data/esami.json`.
- **Lezioni**: Offweb è protetto da Cloudflare e non risponde ai server. Le lezioni si leggono da un browser con `scripts/offweb_snippet.js` e si importano con `python scripts/importa_lezioni.py testo.txt`, che scrive `data/lezioni.json`.
- **Percorsi**: `data/percorsi.json` dice a quale percorso (Metodi Statistici e Data Science, Data Science and Statistics) appartiene ogni insegnamento, dalla pagina Didattica erogata del corso. Si rigenera con `python scripts/percorsi.py` quando cambia il manifesto degli studi. Lo studente sceglie il percorso nella home e l'app lo ricorda.
- **Docenti, aule, rappresentanti, organigramma, tirocinio, social, link**: file in `data/` presi dal sito unipa.it e modificabili a mano.

Created by Giovanni Boscaino
