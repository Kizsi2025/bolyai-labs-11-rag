# Bolyai Labs – 11. blokk: A cég tudástára (RAG és vektoradatbázis)

## Feladatkártya #11 – Dokumentum-kereső modul

> Ügyfélszolgálati vezetőként szeretném, ha az asszisztens a cég saját dokumentumaiból válaszolna – és mindig megmondaná, melyikből. Ha a válasz nincs a dokumentumokban, mondja azt, hogy „Nem tudom”, ne találjon ki semmit.

| Fájl | Feladat |
| --- | --- |
| `tudastar/` | a cég 8 belső dokumentuma (árazás, kvóták, API-kulcsok, adatvédelem …) – kitalált cég, kitalált adatok |
| `rag.py` | **a te részed:** `darabol`, `koszinusz`, `VektorTar.keres`, `rag_prompt`, `valaszol` |
| `beagyazo.py` | kész: helyi TF-IDF beágyazó (kulcs nélkül) és API-beágyazó (Gemini) |
| `llm_kliens.py` | kész: a 10. blokk kliense |
| `kereso.py` | kipróbálás élőben |
| `ertekel.py` | mérés: hit@1, hit@3 a tesztkérdéseken |

- [ ] saját repó ebből a sablonból (pl. `rag-13b-07`, Public), klónozva VS Code-ba
- [ ] a TODO-k kitöltve a `rag.py`-ban, `python -m pytest` zöld helyben és az Actions fülön (**Feladatkártya 11**)
- [ ] `python ertekel.py` (alap + nehéz kérdések) lefuttatva helyi beágyazóval és (ha van kulcsod) Gemini-beágyazóval; az eredményt beírod a `MERES.md`-be
- [ ] `python kereso.py "..."` – egy kérdés, amire tud válaszolni, és egy, amire „Nem tudom” a helyes válasz
- [ ] commitüzenet: `feat: dokumentum-kereső modul (feladatkártya #11)`, repólink a Teams-feladatba

**Érték:** 5 sprintpont. **Határidő:** a 2. óra vége.

## A RAG lépései

1. **Darabolás:** a dokumentumokat kb. 60 szavas, egymásba 15 szóval átfedő darabokra vágjuk.
2. **Beágyazás:** minden darabból vektor lesz. A hasonló jelentésű szövegek vektorai közel vannak egymáshoz.
3. **Keresés:** a kérdés vektorához a koszinusz-hasonlóság szerint legközelebbi 3 darabot keressük meg.
4. **Generálás:** a modell a kérdést a 3 darabbal együtt kapja meg, és csak ezekből válaszolhat, forrásmegjelöléssel.

## MERES.md (ezt te írod)

```
| beágyazó | darab / átfedés | alap hit@3 | nehéz hit@1 | nehéz hit@3 |
| helyi TF-IDF | 60 / 15 | | | |
| helyi TF-IDF | 30 / 5 | | | |
| gemini-embedding-001 | 60 / 15 | | | |
Melyik nehéz kérdésnél tévedett a helyi kereső, és szerinted miért?
Mit javított (vagy rontott) a Gemini-beágyazó?
```

## Kulcs és beállítások

A 10. blokkban létrehozott `.env` fájlodat átmásolhatod ide; egy sor kell még bele: `LLM_EMBED_MODEL=gemini-embedding-001` (lásd `.env.pelda`). Ha ezt a sort üresen hagyod, a helyi beágyazó fut, kulcs nélkül. A Gemini API-t csak 18 év felettiek használhatják – ha nem vagy 18, a tanár ad más megoldást.

**A titkok szabálya változatlan:** a kulcs csak a `.env`-ben lehet, a `.env` soha nem kerül a repóba. A CI ezt teszttel figyeli.

## Indulás

```bash
git clone https://github.com/<felhasznalonev>/rag-13b-07.git
cd rag-13b-07
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m pytest
python kereso.py --kereses "Mennyi a diákkedvezmény?"
```
