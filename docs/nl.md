# AI Reciprocity License

Je mag met de code een betaalde app bouwen en de broncode van je eigen app privé houden. Wie de code onder **AIRL-Open** gebruikt om een model te trainen, moet een bruikbaar model teruggeven of vooraf aparte toestemming regelen. Dat geldt voor ieder bedrijf en iedere ontwikkelaar.

Stel dat je een bibliotheek publiceert om facturen te lezen. Iemand mag die in een boekhoudpakket verwerken, met een codeassistent aanpassen of gebruiken om facturen doorzoekbaar te maken. Wie de bibliotheek gebruikt om een model te trainen, moet ook de trainingsvoorwaarden volgen. Een AI-aanbieder die jouw invoer later gebruikt voor training, heeft daarvoor een eigen rechtsgrond nodig.

**Build freely. Train reciprocally.** AIRL-Open is de hoofdlicentie. [Gebruik de licentiekiezer](https://leonardseo.github.io/AIRL/).

## Welke variant past?

| Variant | Voorwaarden voor training |
| --- | --- |
| [Open](../licenses/AIRL-Open-1.0-draft.2.txt) | Publiceer het bruikbare model en vermeld de bronnen. Gesloten training vraagt aparte toestemming. |
| [NoTrain](../licenses/AIRL-NoTrain-1.0.txt) | Alle training vraagt aparte toestemming. |
| [Commercial](../licenses/AIRL-Commercial-1.0.txt) | Commerciële training vraagt aparte toestemming. Niet-commerciële training mag privé blijven. |
| [Attribution](../licenses/AIRL-Attribution-1.0.txt) | Openbare bronvermelding is verplicht. Het model mag gesloten blijven. |

Bij Open horen de gewichten, instellingen, relevante code, instructies en voldoende informatie over de trainingsdata. Alleen een API aanbieden volstaat niet. De ruwe dataset hoeft niet openbaar te worden. Een adapter is alleen voldoende wanneer ook het vereiste basismodel aan de voorwaarden voldoet.

Bij Open en Attribution publiceer je vóór ingebruikname of externe levering, uiterlijk 90 dagen na de eerste parameterupdate met het materiaal. Bij Open Draft 2 publiceer je tijdens doorlopende training elke 90 dagen de recentste bruikbare tussenversie. De eindversie volgt binnen 30 dagen na afronding en uiterlijk op de eerstvolgende 90-dagengrens. Eerdere inzet of levering gaat voor. Houd elk resultaat minimaal drie jaar beschikbaar en daarna zolang je die versie aanbiedt of inzet. Voor tijdig verwijderde, definitief afgebroken experimenten geldt onder voorwaarden een uitzondering.

## Zelf proberen

Voer in deze repository `python3 airl.py demo` uit. Volg voor een eigen project de [CLI-handleiding](cli.md). Controleer eerst of je de rechten hebt en laat licenties van anderen intact.

**Dit is een publiek concept.** De Engelse licentietekst is leidend. De voorwaarden beperken modeltraining en zijn niet als open source goedgekeurd. Eerder verleende rechten, wettelijke uitzonderingen en afzonderlijke platformafspraken kunnen van toepassing blijven. Bekijk de [juridische aandachtspunten](limits.md) en laat de tekst beoordelen voordat je erop vertrouwt.
