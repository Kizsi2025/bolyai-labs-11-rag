"""Feladatkártya #11 – forrásalapú válasz (RAG) az ál-LLM-szerverrel."""
import json

import pytest

from beagyazo import ApiBeagyazo, HelyiBeagyazo
from rag import NEM_TUDOM, VektorTar, betolt_tudastar, rag_prompt, valaszol


@pytest.fixture
def tar():
    t = VektorTar(HelyiBeagyazo())
    t.hozzaad(betolt_tudastar())
    return t


def test_rag_prompt(tar):
    talalatok = tar.keres("Mennyi a diákkedvezmény?", 3)
    uz = rag_prompt("Mennyi a diákkedvezmény?", talalatok)
    assert [u["role"] for u in uz] == ["system", "user"]
    assert NEM_TUDOM in uz[0]["content"], "A rendszerüzenet mondja meg, mit válaszoljon, ha nincs benne a forrásokban."
    for _, d in talalatok:
        assert d["szoveg"] in uz[1]["content"] and d["forras"] in uz[1]["content"]
    assert uz[1]["content"].rstrip().endswith("Mennyi a diákkedvezmény?")


def test_valaszol_forrasokkal(llm, tar):
    llm.valaszok = [(200, json.dumps({"valasz": "Diákfiókkal 50% kedvezmény jár.",
                                      "forrasok": ["arazas.md", "arazas.md", "kitalalt.md"]}))]
    v = valaszol("Mennyi kedvezményt kapok diákként?", tar)
    assert v == {"valasz": "Diákfiókkal 50% kedvezmény jár.", "forrasok": ["arazas.md"]}
    kuldott = llm.chat_keresek()[0]["body"]
    assert kuldott["response_format"] == {"type": "json_object"}
    assert "Diákfiókkal" in kuldott["messages"][-1]["content"], "A megtalált darab szövege kerüljön a promptba."


def test_valaszol_nem_tudom(llm, tar):
    llm.valaszok = [(200, json.dumps({"valasz": NEM_TUDOM, "forrasok": ["kvota.md"]}))]
    assert valaszol("Ki nyerte a 2026-os vb-t?", tar) == {"valasz": NEM_TUDOM, "forrasok": []}


def test_api_beagyazo(llm):
    v = ApiBeagyazo("teszt-embed").beagyaz(["alma", "körte"])
    assert v.shape == (2, 14)
    k = llm.keresek[0]
    assert k["path"] == "/v1/embeddings" and k["body"] == {"model": "teszt-embed", "input": ["alma", "körte"]}
