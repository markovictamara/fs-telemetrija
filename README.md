# FS telemetrija za Rigs of Rods

## Pokretanje
1. Zatvori igru i u RoR.cfg postavi:
```
OutGauge Mode=1
OutGauge IP=127.0.0.1
OutGauge Port=1355
OutGauge Delay=1.000000
```
2. U folderu sa skriptom: `python telemetrija.py`
3. Pokreni igru, uđi u vozilo i vozi.
4. Ctrl+C za kraj. Podaci su u `voznja_*.csv`.

Proba bez igre: `python telemetrija.py --test`
Potreban je samo Python 3, bez dodatnih paketa.

## Ograničenja
Testirano samo sa lažnim podacima, još ne sa igrom.
Ne beleži položaj na stazi, bateriju ni potrošnju.
