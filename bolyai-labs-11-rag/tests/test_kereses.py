"""Feladatkártya #11 – koszinusz-hasonlóság, vektoros keresés és a kereső minősége."""
import json
from pathlib import Path

import pytest
from conftest import KezziBeagyazo

from beagyazo import HelyiBeagyazo
from rag import VektorTar, betolt_tudastar, koszinusz


def test_koszinusz():
    assert koszinusz([1, 2, 3], [2, 4, 6]) == pytest.approx(1.0)
    assert koszinusz([1, 0], [0, 5]) == pytest.approx(0.0)
    assert koszinusz([1, 1], [-1, -1]) == pytest.approx(-1.0)
    assert koszinusz([3, 4], [4, 3]) == pytest.approx(24 / 25)
    assert koszinusz([0, 0], [1, 2]) == 0.0
    assert isinstance(koszinusz([1, 2], [3, 4]), float)


def test_keres_sorrend_es_k():
    vektorok = {"alma": [1, 0], "körte": [0.8, 0.6], "autó": [0, 1], "kérdés": [1, 0.1]}
    tar = VektorTar(KezziBeagyazo(vektorok))
    tar.hozzaad([{"id": n, "forras": f"{n}.md", "szoveg": n} for n in ["autó", "körte", "alma"]])
    talalat = tar.keres("kérdés", k=2)
    assert [d["id"] for _, d in talalat] == ["alma", "körte"]
    assert talalat[0][0] > talalat[1][0]
    assert talalat[0][0] == pytest.approx(koszinusz([1, 0.1], [1, 0]))
    assert len(tar.keres("kérdés", k=10)) == 3


def test_kereso_minosege():
    """A Dokumentum-kereső modul elfogadási feltétele: a 10 tesztkérdésből legalább 9-nél
    a várt dokumentum ott van az első 3 találat között (hit@3 ≥ 9/10)."""
    kerdesek = json.loads((Path(__file__).parent / "kerdesek.json").read_text(encoding="utf-8"))
    tar = VektorTar(HelyiBeagyazo())
    tar.hozzaad(betolt_tudastar())
    talalt = sum(vart in [d["forras"] for _, d in tar.keres(kerdes, 3)] for kerdes, vart in kerdesek)
    assert talalt >= 9, f"hit@3 = {talalt}/{len(kerdesek)}"
