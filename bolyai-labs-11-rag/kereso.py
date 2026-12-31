"""A Dokumentum-kereső kipróbálása.

    python kereso.py --kereses "Mennyi a diákkedvezmény?"   csak keresés (nem kell LLM-kulcs, ha nincs LLM_EMBED_MODEL)
    python kereso.py "Mennyi a diákkedvezmény?"             keresés + válasz a nyelvi modelltől, forrásokkal
"""
import sys

from beagyazo import valaszt_beagyazo
from rag import VektorTar, betolt_tudastar, valaszol

if len(sys.argv) < 2:
    sys.exit(__doc__)
csak_kereses = sys.argv[1] == "--kereses"
kerdes = " ".join(sys.argv[2:] if csak_kereses else sys.argv[1:])

tar = VektorTar(valaszt_beagyazo())
tar.hozzaad(betolt_tudastar())
print(f"Tudástár: {len(tar.darabok)} darab | beágyazó: {tar.beagyazo.nev}\n")
for pont, d in tar.keres(kerdes, 3):
    print(f"  {pont:.3f}  {d['id']:<22} {d['szoveg'][:70]}…")
if not csak_kereses:
    v = valaszol(kerdes, tar)
    print("\nVálasz:", v["valasz"])
    print("Források:", ", ".join(v["forrasok"]) or "–")
