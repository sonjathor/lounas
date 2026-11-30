from math import exp
from pathlib import Path
from random import choices

from openpyxl import load_workbook


TAULUKKO = Path(__file__).parent / "lounaspreferenssit/lounas.xlsx"


def _lue_preferenssit():
    excel = load_workbook(TAULUKKO, read_only=True)
    try:
        rivit = list(excel["Preferenssit"].values)
    finally:
        excel.close()

    henkilot = []
    for nimi in rivit[0][1:]:
        if not nimi:  
            break
        henkilot.append(nimi.strip())
    if len(henkilot) != len(set(henkilot)):
        raise ValueError("Sama henkilö on taulukossa kahdesti.")

    ravintolat = {}
    for nimi, *vastaukset in rivit[1:]:
        if nimi:
            nimi = nimi.strip()
            if nimi in ravintolat:
                raise ValueError(f"Ravintola on taulukossa kahdesti: {nimi}")
            ravintolat[nimi] = dict(zip(henkilot, vastaukset))
    return henkilot, ravintolat


def lounasarvonta(people: list[str]) -> list[str]:
    """Arvo enintään kolme ravintolaa toiveita painottaen

    1 = kyllä, 0 = ehkä, -1 = ehdoton ei. Tyhjän solun oletus on 1.
    Lista on arvontajärjestyksessä: ensimmäinen on päivän ykkösehdotus.
    """
    if not isinstance(people, list) or not people or not all(
        isinstance(nimi, str) and nimi.strip() for nimi in people
    ):
        raise ValueError("Anna osallistujat listana, esimerkiksi ['Antti', 'Beata', 'Cecilia'].")

    people = list(dict.fromkeys(nimi.strip() for nimi in people))
    henkilot, ravintolat = _lue_preferenssit()
    tuntemattomat = set(people) - set(henkilot)
    if tuntemattomat:
        raise ValueError("Tuntemattomat henkilöt: " + ", ".join(sorted(tuntemattomat)))

    ehdokkaat, painot = [], []
    for ravintola, vastaukset in ravintolat.items():
        valinnat = [vastaukset.get(nimi) for nimi in people]
        valinnat = [1 if v is None or v == "" else v for v in valinnat]
        valinnat = [{"1": 1, "0": 0, "-1": -1}.get(v.strip(), v)
                    if isinstance(v, str) else v for v in valinnat]
        if any(v not in (-1, 0, 1) for v in valinnat):
            raise ValueError(f"Virheellinen preferenssi ravintolalle {ravintola}.")
        if -1 in valinnat:
            continue
        pisteet = sum(valinnat)
        ehdokkaat.append(ravintola)
        painot.append(exp(3 * pisteet / len(people)))

    tulos = []
    for _ in range(min(3, len(ehdokkaat))):
        valittu = choices(range(len(ehdokkaat)), weights=painot)[0]
        tulos.append(ehdokkaat.pop(valittu))
        painot.pop(valittu)
    return tulos


if __name__ == "__main__":
    import sys

    ravintolat = lounasarvonta(sys.argv[1:])
    if not ravintolat:
        print("Sopivia ravintoloita ei löytynyt :(")
        print(f"Käytetty Excel: {TAULUKKO}")
    for sija, ravintola in enumerate(ravintolat, 1):
        print(f"{sija}. {ravintola}")
