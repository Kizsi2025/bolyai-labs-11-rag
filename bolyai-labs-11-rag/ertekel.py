"""A kereső mérése: hit@1 és hit@3 (benne van-e a várt dokumentum az első 1 / 3 találatban).

Két kérdéssor: az "alap" kérdések szavai a dokumentumokban is előfordulnak, a "nehéz" kérdések
más szavakkal kérdeznek (szinonimák) – itt látszik a szemantikus beágyazás előnye.

    python ertekel.py                 a .env szerinti beágyazóval, 60 szavas darabokkal, 15 szó átfedéssel
    python ertekel.py 30 5            más darabmérettel és átfedéssel
"""
import json
import sys
from pathlib import Path

from beagyazo import valaszt_beagyazo
from rag import VektorTar, betolt_tudastar

meret, atfedes = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) == 3 else (60, 15)
tar = VektorTar(valaszt_beagyazo())
tar.hozzaad(betolt_tudastar(meret=meret, atfedes=atfedes))
eredmeny = []
for sor, fajl in [("alap", "kerdesek.json"), ("nehéz", "nehez_kerdesek.json")]:
    kerdesek = json.loads((Path(__file__).parent / "tests" / fajl).read_text(encoding="utf-8"))
    h1 = h3 = 0
    print(f"--- {sor} kérdések ---")
    for kerdes, vart in kerdesek:
        forrasok = [d["forras"] for _, d in tar.keres(kerdes, 3)]
        h1 += forrasok[0] == vart
        h3 += vart in forrasok
        print(f"{'OK ' if vart in forrasok else 'HIBA'} {kerdes:<58} várt: {vart:<20} első: {forrasok[0]}")
    eredmeny.append(f"{sor}: hit@1 = {h1}/{len(kerdesek)}, hit@3 = {h3}/{len(kerdesek)}")
print(f"\nBeágyazó: {tar.beagyazo.nev} | darab: {meret} szó, átfedés: {atfedes} | {len(tar.darabok)} darab")
print("   ".join(eredmeny))
