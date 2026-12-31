"""Feladatkártya #11 – darabolás (chunking)."""
import pytest

from rag import betolt_tudastar, darabol

SZAVAK = " ".join(f"s{i}" for i in range(10))


def test_atfedeses_darabok():
    assert darabol(SZAVAK, meret=4, atfedes=1) == ["s0 s1 s2 s3", "s3 s4 s5 s6", "s6 s7 s8 s9"]


def test_nincs_felesleges_utolso_darab():
    assert darabol(SZAVAK, meret=5, atfedes=0) == ["s0 s1 s2 s3 s4", "s5 s6 s7 s8 s9"]
    assert darabol(SZAVAK, meret=6, atfedes=2) == ["s0 s1 s2 s3 s4 s5", "s4 s5 s6 s7 s8 s9"]


def test_rovid_es_ures_szoveg():
    assert darabol("csak három szó", meret=60, atfedes=15) == ["csak három szó"]
    assert darabol("", meret=60, atfedes=15) == []
    assert darabol("  sok   szóköz\n és\tsortörés ", meret=10, atfedes=2) == ["sok szóköz és sortörés"]


def test_rossz_parameterek():
    with pytest.raises(ValueError):
        darabol(SZAVAK, meret=5, atfedes=5)


def test_tudastar_darabjai():
    darabok = betolt_tudastar()
    assert len({d["forras"] for d in darabok}) == 8
    assert len({d["id"] for d in darabok}) == len(darabok), "Az azonosítók legyenek egyediek."
    for d in darabok:
        assert 0 < len(d["szoveg"].split()) <= 60
    egymas_utan = [(a, b) for a, b in zip(darabok, darabok[1:]) if a["forras"] == b["forras"]]
    assert egymas_utan, "Legalább egy dokumentum több darabra kell essen."
    for a, b in egymas_utan:
        assert a["szoveg"].split()[-15:] == b["szoveg"].split()[:15], "A szomszédos darabok 15 szót közösen tartalmazzanak."
