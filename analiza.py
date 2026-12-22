"""Krugovi, sektori, zone, hodograf i G-G iz Angelscript.log.
python analiza.py [putanja_do_loga]   |   python analiza.py --test"""
import sys, os, csv, math
import numpy as np
import matplotlib.pyplot as plt

def ucitaj(put):
    d = []
    with open(put, errors="ignore") as f:
        for red in f:
            if "FSLOG_START" in red:
                d = []                      # uzima samo poslednje pokretanje
            elif "FSLOG," in red:
                try:
                    d.append([float(x) for x in red.split("FSLOG,")[1].split(",")[:4]])
                except ValueError:
                    pass
    return np.array(d)

def test_podaci():
    t = np.arange(0, 62, 0.05)
    a = 2*math.pi*t/20
    x, z = 40*np.cos(a), 25*np.sin(a)
    v = np.hypot(np.gradient(x, t), np.gradient(z, t))
    return np.column_stack([t, x, z, v])

if "--test" in sys.argv:
    d = test_podaci()
else:
    put = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser(
        "~/Documents/My Games/Rigs of Rods/logs/Angelscript.log")
    d = ucitaj(put)
if len(d) < 50:
    sys.exit("Premalo podataka. Da li je skripta ucitana i da li si vozila?")

t, x, z, v = d.T
glatko = lambda s: np.convolve(np.pad(s, 4, mode="edge"), np.ones(9)/9, "valid")
vx, vz = glatko(np.gradient(x, t)), glatko(np.gradient(z, t))
ax = glatko(np.gradient(v, t))                              # uzduzno ubrzanje
pravac = np.unwrap(np.arctan2(vz, vx))
ay = np.where(v > 2, v*glatko(np.gradient(pravac, t)), 0)   # bocno ubrzanje

zona = np.full(len(t), "slobodno", dtype=object)
zona[ax > 1.5] = "ubrzanje"
zona[np.abs(ay) > 3] = "krivina"
zona[ax < -2] = "kocenje"

# Start/cilj = mesto gde auto prvi put predje 3 m/s
s = int(np.argmax(v > 3))
krugovi, poc, put_m = [], s, 0.0
for i in range(s+1, len(t)):
    korak = math.hypot(x[i]-x[i-1], z[i]-z[i-1])
    put_m += korak if korak < 20 else 0                     # ignorise teleport
    r = math.hypot(x[i]-x[s], z[i]-z[s])
    # krug se zavrsava u tacki najblizoj startu
    if put_m > 60 and r < 8 and (i+1 == len(t) or math.hypot(x[i+1]-x[s], z[i+1]-z[s]) >= r):
        krugovi.append((poc, i))
        poc, put_m = i, 0.0

redovi = []
for n, (a, b) in enumerate(krugovi, 1):
    du = np.concatenate([[0], np.cumsum(np.hypot(np.diff(x[a:b+1]), np.diff(z[a:b+1])))])
    g = np.interp([du[-1]/3, 2*du[-1]/3], du, t[a:b+1])
    sek = np.diff([t[a], g[0], g[1], t[b]])
    redovi.append([n, round(t[b]-t[a], 2), *np.round(sek, 2), round(v[a:b+1].max()*3.6, 1)])

zaglavlje = ["krug", "vreme_s", "S1", "S2", "S3", "max_kmh"]
with open("krugovi.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(zaglavlje); w.writerows(redovi)
print(*zaglavlje, sep="\t")
for r in redovi:
    print(*r, sep="\t")
if not redovi:
    print("Nema zavrsenog kruga: moras se vratiti do mesta starta.")

fig, p = plt.subplots(2, 2, figsize=(12, 9))
for ime, boja in [("slobodno", "gray"), ("ubrzanje", "green"), ("krivina", "orange"), ("kocenje", "red")]:
    m = zona == ime
    p[0,0].scatter(x[m], z[m], s=6, c=boja, label=ime)
p[0,0].plot(x[s], z[s], "k*", ms=14)
p[0,0].set_title("Staza po zonama"); p[0,0].axis("equal"); p[0,0].legend()
p[0,1].plot(t, v*3.6); p[0,1].set_title("Brzina (km/h)"); p[0,1].set_xlabel("s")
for a, b in krugovi:
    p[0,1].axvline(t[b], color="k", ls="--", lw=0.8)
p[1,0].plot(vx, vz, lw=0.8); p[1,0].set_title("Hodograf brzine (m/s)"); p[1,0].axis("equal")
p[1,1].scatter(ay/9.81, ax/9.81, s=5); p[1,1].set_title("G-G dijagram")
p[1,1].set_xlabel("bocno (g)"); p[1,1].set_ylabel("uzduzno (g)"); p[1,1].axis("equal")
plt.tight_layout()
plt.savefig("analiza.png", dpi=150)
plt.show()
