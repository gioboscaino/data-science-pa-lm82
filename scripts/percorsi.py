"""Scrive data/percorsi.json: a quale percorso (curriculum) appartiene ogni insegnamento.

Fonte: pagina "Didattica erogata" del corso 2315
(https://www.unipa.it/dipartimenti/seas/cds/statisticaedatascience2315/?pagina=insegnamenti),
a.a. 2026/2027: 1° anno dal manifesto 2026/27, 2° anno dal manifesto 2025/26.
M = Metodi Statistici e Data Science, D = Data Science and Statistics.
Per i corsi integrati basta il nome del corso integrato: i moduli lo ereditano.
Uso: python scripts/percorsi.py  (da rilanciare quando cambia il manifesto)
"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ELENCO = """
1|ADVANCED MODELS FOR COMPLEX DATA|D
1|ADVANCED SURVIVAL ANALYSIS|D
1|ANALISI DI RISCHIO|M
1|BAYESIAN STATISTICS FOR SPORTS DATA ANALYSIS|D
1|BIG DATA C.I. - ANALISI PER BIG DATA|M
1|BIG DATA C.I. - BIG DATA ANALYTICS|D
1|BIG DATA C.I. - BIG DATA TOOLS|D
1|BIG DATA C.I. - TECNOLOGIE PER I BIG DATA|M
1|CLOUD COMPUTING|D
1|DATA AND TEXT MINING C.I.|D
1|DATA PROTECTION|D
1|DISEGNO DELLE INDAGINI SOCIALI|M
1|METODI PER LA VALUTAZ.DEI SERVIZI E CONTROLLO STATIST.DELLA QUALITÀ|M
1|MODELLI NON PARAMETRICI E STATISTICA BAYESIANA C.I.|M
1|MODELLI STATISTICI E DATA MINING C.I.|M
1|NON PARAMETRIC STATISTICS|D
1|PROCESSI STOCASTICI E RETI STOCASTICHE C.I.|M
1|PROGRAMMAZIONE AVANZATA IN R CON APPLICAZIONI IN BIOINFORMATICA|M
1|PROTEZIONE DATI PERSONALI|M
1|STATISTICAL MODELS AND MACHINE LEARNING C.I.|D
1|STOCHASTIC PROCESSES|D
2|ADVANCED ENGLISH|M
2|ADVANCED SURVIVAL ANALYSIS|M
2|ALGORITMI E STRUTTURE DATI|M
2|ANALISI DEI DATI TERRITORIALI ED AMBIENTALI|M
2|ANALISI STATISTICA DEI COMPORTAMENTI ECONOMICI|M
2|BIOSTATISTICA AVANZATA|M
2|CLOUD COMPUTING|M
2|CYBERSECURITY|D
2|DATA SCIENCE FOR MARKETING DECISIONS|D
2|ECONOMIA E GESTIONE DELLE IMPRESE|M
2|ELABORAZIONE DEL LINGUAGGIO NATURALE|M
2|INTERNET|M
2|INTERNET OF THINGS|D
2|MATHEMATICS FOR ECONOMICS AND FINANCE|DM
2|METODI NUMERICI PER LA VALUTAZIONE DEI TITOLI DERIVATI|M
2|METODI STATISTICI PER L'ANALISI ECONOMICA E SOCIALE C.I.|M
2|MODELLI STATISTICI PER DATI COMPLESSI|M
2|NETWORKS AND HIGH DIMENSIONAL DATA ANALYSIS C.I.|D
2|PERFORMANCE STATISTICS AND STATISTICAL MODELS IN FINANCE C.I.|D
2|PROGRAMMAZIONE|M
2|RISK MANAGEMENT|D
2|SOCIOLOGIA|M
2|STATISTICAL LEARNING FOR HIGH DIMENSIONAL DATA|M
2|STATISTICAL MACHINE LEARNING|M
2|STATISTICAL MODELS FOR VOLATILITY IN FINANCE|M
2|SURVEY METHODOLOGY|D
2|TOPICS IN MACRO AND FINANCIAL ECONOMETRICS|D
2|UNCERTAIN REASONING AND PROBABILITY|M
"""


def chiave(s):
    """Stessa normalizzazione di norm() in app.js."""
    s = s.lower().replace("non attiva", "").replace("c.i.", "")
    return " ".join(re.sub(r"[\W_]+", " ", s).split())


def main():
    sigle = {"M": "msds", "D": "dss"}
    out = {"1": {}, "2": {}}
    for riga in ELENCO.strip().splitlines():
        anno, nome, p = riga.split("|")
        nome = nome.split(" - ")[-1] if " - " in nome and "C.I. - " in nome else nome  # modulo di C.I.: si usa il nome del modulo
        out[anno][chiave(nome)] = sorted(sigle[c] for c in p)
    dati = {
        "fonte": "https://www.unipa.it/dipartimenti/seas/cds/statisticaedatascience2315/?pagina=insegnamenti",
        "anno_accademico": "2026/2027",
        "percorsi": [
            {"id": "msds", "nome": "Metodi Statistici e Data Science", "breve": "Metodi Statistici"},
            {"id": "dss", "nome": "Data Science and Statistics", "breve": "Data Science and Statistics"},
        ],
        "insegnamenti": out,
    }
    (ROOT / "data" / "percorsi.json").write_text(json.dumps(dati, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print({a: len(v) for a, v in out.items()})


if __name__ == "__main__":
    main()
