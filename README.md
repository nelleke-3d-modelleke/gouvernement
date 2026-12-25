# Het Gouvernement, Bergen op Zoom – FreeCAD-model (staat omstreeks 1962)

<a href="https://nelleke-3d-modelleke.github.io/gouvernement/"><img src="https://raw.githubusercontent.com/nelleke-3d-modelleke/.github/main/profile/beeld/logo.png" align="right" width="130" alt="Nelleke 3D Modelleke"></a>

**[Vlieg rond dit model in je browser](https://nelleke-3d-modelleke.github.io/gouvernement/)**

![gouvernement](renders/voorgevel.png)


Gouvernementshuis uit 1771, Gouvernementsplein 1 / Wouwsestraat 1, rijksmonument 9246. Alleen de buitenkant, in de staat van het midden van de 20e eeuw: met voortuin, gietijzeren hek en paneeldeur, zonder de latere winkelingang aan de Wouwsestraat, dakramen en terras.

- `model/Gouvernement.FCStd` – mm, x = oost, y = noord, z = 0 = NAP + 5,8 m (oorsprong RD 78850 / 390170).
- `scripts/`: `bouw.sh` (bouwt het model, FreeCAD moet draaien), `inkleuren.py` (in de FreeCAD-console), `renders.sh`, `controle_hoogte.py`; `vlakken.py` = de 16 dakvlakken uit de laserkaart.
- `referentie/` – foto's: Wikimedia Commons / RCE (bron en licentie in `commons.json`); `bergenopzoom_nu_IMG_1530.jpg` is auteursrechtelijk beschermd en alleen voor eigen gebruik.

## Bronnen
- [Rijksmonument 9246](https://monumentenregister.cultureelerfgoed.nl/monumenten/9246), [bergenopzoom.nu](https://bergenopzoom.nu/en/government-house/) en [vervolg](https://bergenopzoom.nu/en/government-house-2/)
- [Commons: Voormalig Gouvernement](https://commons.wikimedia.org/wiki/Category:Voormalig_Gouvernement_(Bergen_op_Zoom)); leidend is RCE-foto 20032892 (1962)
- PDOK: BAG-omtrek, AHN-laserhoogte, luchtfoto; 3DBAG voor de buurpanden (alleen in de renders, panden met BAG-bouwjaar na 1962 weggelaten)

## Gemeten
- Omtrek uit de BAG, dakvlakken uit de laser.
- 11 vensterassen, vensters, dakkapellen, kroonlijst, voordeur en hek: teruggerekend uit foto's van 1962, 1998 en 2010 (camerapassing, ca. +-5 tot 10 cm; hek minder zeker).

## Aangenomen
- Binnenplaats en achtergevels: geen foto's van voor 1998 gevonden. Indeling regelmatig gemaakt; schoon metselwerk (in 1998 geel geschilderd).
- Vier gewone ramen in de lage vleugel aan de Wouwsestraat: op de foto van 1962 zichtbaar maar sterk verkort; assen overgenomen van de verdieping.
- Kleuren (de foto is zwart-wit): donkergroene ramen en deur, grijze pannen.
- Tuinindeling, tuinmuur aan de noordkant, bestrating, poort naast de lage vleugel, bovenkant van de schoorsteen (op de foto achter takken).
- Plataan ('Dikke Boom'), straatboom en struiken staan alleen in de renders.

## Licentie
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.nl): vrij te gebruiken en aan te passen met naamsvermelding (*nelleke-3d-modelleke*), niet commercieel. Gemaakt met hulp van Claude.

Uitgezonderd zijn gegevens van anderen, die hun eigen voorwaarden houden: hoogtekaart AHN en BAG (open data), luchtfoto's PDOK (CC BY 4.0) en buurpanden 3DBAG (CC BY 4.0, 3D geoinformation / 3DGI).

De foto's in `referentie/` zijn niet opgenomen, omdat de rechten bij de makers liggen. Herkomst en licentie van de Commons-foto's staan in `referentie/commons.json`.

## Bijwerken
Het FreeCAD-bestand in `model/` is de bron. Na een push leest GitHub het opnieuw in en werkt het de [pagina op de site](https://nelleke-3d-modelleke.github.io/gouvernement/) bij, met de 3D-weergave. De beelden in `renders/` maak je zelf opnieuw met de [tooling](https://github.com/nelleke-3d-modelleke/tooling) (`scene`, daarna `render` of `renders`); FreeCAD en Blender zitten daarin. Let op: `bouw` maakt het model opnieuw uit de scripts en overschrijft wijzigingen die met de hand in FreeCAD zijn gedaan.
