# Lounasarvonta

Python 3.10 tai uudempi. Asenna riippuvuus:

```sh
python3 -m pip install -r requirements.txt
```

Ajetaan komentoriviltä: `python3 lounasarvonta.py Antti Beata Cecilia`.

Muokkaa mukana olevaa Exceliä
`lounaspreferenssit/lounas.xlsx`, välilehteä `Preferenssit`.

- 1 = kyllä, 0 = ehkä, -1 = ehdoton ei.
- Oletusarvo on 1. Muuta Exceliin vain omat poikkeuksesi.
- Yksikin -1 sulkee ravintolan pois.
- Nolla saa pienemmän arvontapainon kuin ykkönen, mutta ei estä valintaa.
- Tuloksena on enintään kolme eri ravintolaa painotetussa arvontajärjestyksessä.
  Ensimmäinen on ykkösehdotus; järjestys ei ole pelkkä pistejärjestys.
- Jos sopivia on alle kolme, palautetaan ne kaikki. Jos sopivia ei ole, tulos on `[]`.

Arvonnan paino on `exp(pisteiden keskiarvo)`, kun kyllä on 1 ja ehkä 0.
Täysin kyllä-vastaukset saanut paikka on $e$ kertaa todennäköisempi
ensimmäiseksi ehdotukseksi kuin täysin ehkä-vastaukset saanut paikka.

Kehitysideoita: Käydystä ravintolosta voisi pitää kirjaa ja muuttaa 
satunnaistusta niin että arvonta ei ole aiemmista arvonnoista riippumaton. 
