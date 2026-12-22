"""Telemetrija za Rigs of Rods (OutGauge, UDP). Prekid: Ctrl+C.
   python telemetrija.py          -> ceka podatke iz igre
   python telemetrija.py --test   -> salje lazne podatke, za probu bez igre
"""
import csv, math, socket, struct, sys, threading, time

IP, PORT = "127.0.0.1", 1355
# OutGauge paket: vreme, auto, flags, brzina menjaca, id, 7 brojeva,
# 2 cela broja (lampice), gas, kocnica, kvacilo, 2 teksta
FMT = "<I4sH2B7f2I3f16s16s"
SIZE = struct.calcsize(FMT)          # 92 bajta

def parse(data):
    d = struct.unpack(FMT, data[:SIZE])
    return {"brzina_kmh": d[5] * 3.6, "rpm": d[6], "menjac": d[3] - 1,
            "gas": d[14], "kocnica": d[15]}

def fake():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    for i in range(100):
        v = 20 * abs(math.sin(i / 20))
        s.sendto(struct.pack(FMT, i * 50, b"test", 0, 2, 0, v, 3000 + v * 200,
                 0, 0, 0, 0, 0, 0, 0, 0.8, 0.0, 0.0, b"", b""), (IP, PORT))
        time.sleep(0.05)

def main():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind((IP, PORT))
    s.settimeout(0.5)
    if "--test" in sys.argv:
        threading.Thread(target=fake, daemon=True).start()
    name = time.strftime("voznja_%H%M%S.csv")
    start, n, top = None, 0, 0.0
    print(f"Cekam na {IP}:{PORT} ... (Ctrl+C za kraj)")
    with open(name, "w", newline="") as f:
        w = None
        try:
            while True:
                try:
                    data, _ = s.recvfrom(256)
                except socket.timeout:
                    if "--test" in sys.argv and n:
                        break
                    continue
                if len(data) < SIZE:
                    continue
                start = start or time.time()
                row = {"t_s": time.time() - start, **parse(data)}
                row = {k: round(v, 3) for k, v in row.items()}
                if w is None:
                    w = csv.DictWriter(f, row.keys())
                    w.writeheader()
                w.writerow(row)
                n += 1
                top = max(top, row["brzina_kmh"])
                if n % 10 == 1:
                    print(f"{row['t_s']:7.1f} s | {row['brzina_kmh']:6.1f} km/h | "
                          f"{row['rpm']:6.0f} rpm | gas {row['gas']:.2f} | kocnica {row['kocnica']:.2f}")
        except KeyboardInterrupt:
            pass
    print(f"Sacuvano {n} redova u {name}, max brzina {top:.1f} km/h")

main()
