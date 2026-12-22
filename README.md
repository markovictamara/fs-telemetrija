# FS telemetrija za Rigs of Rods

| Fajl | Cemu sluzi |
|---|---|
| telemetrija.py | uzivo: brzina, rpm, gas, kocnica u CSV (OutGauge) |
| grafici.py | grafici iz tog CSV-a |
| lapovi.as | u igri belezi polozaj i brzinu |
| analiza.py | krugovi, sektori, zone, hodograf, G-G |

Potrebno: Python 3 i `pip install matplotlib numpy`

## Krugovi i analiza
1. Kopiraj `lapovi.as` u `Documents\My Games\Rigs of Rods\scripts`.
2. U igri udji u vozilo, stani na start, otvori konzolu (~) i ukucaj `loadscript lapovi.as`.
3. Odvozi bar 2 kruga, prolazeci kroz mesto starta. Zatvori igru.
4. U folderu projekta: `python analiza.py`
5. Rezultat: `krugovi.csv` i `analiza.png`.

Proba bez igre: `python analiza.py --test`

## Telemetrija uzivo
U RoR.cfg: `OutGauge Mode=1`, `OutGauge IP=127.0.0.1`, `OutGauge Port=1355`,
`OutGauge Delay=1.000000`. Zatim `python telemetrija.py`, vozi, Ctrl+C, pa `python grafici.py`.

## Ogranicenja
- Skripte za analizu jos nisu testirane sa igrom.
- Ubrzanja i zone su procena iz polozaja i brzine.
- Sektori su trecine duzine kruga.
- Nema analize traction control-a.
