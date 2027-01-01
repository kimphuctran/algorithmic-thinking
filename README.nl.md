[![Algoritmisch denken in het tijdperk van generatieve AI van Kim Phuc Tran. Kies een teststation voor een chip.](docs/interface.png)](https://kimphuctran.github.io/algorithmic-thinking/?lang=nl)

<p align="center">
  <strong><a href="https://kimphuctran.github.io/algorithmic-thinking/?lang=nl">Open het interactieve lab</a></strong> &nbsp; · &nbsp;
  <a href="https://kimphuctran.github.io/algorithmic-thinking/?lang=nl#chip-testing">Plan de chiptests</a> &nbsp; · &nbsp;
  <a href="https://kimphuctran.github.io/algorithmic-thinking/?lang=nl#notebooks">26 notebooks</a> &nbsp; · &nbsp;
  <a href="https://colab.research.google.com/github/kimphuctran/algorithmic-thinking/blob/master/labs/First_Steps.ipynb">Start in Colab</a> &nbsp; · &nbsp;
  <a href="https://github.com/kimphuctran/algorithmic-thinking/archive/refs/heads/master.zip">Download het ZIP-bestand</a>
</p>

# Algoritmisch denken in het tijdperk van generatieve AI

[English](README.md) · [Français](README.fr.md) · **Nederlands** · [Tiếng Việt](README.vi.md)

[Eerstejaarsstudenten aan ENSAIT · Algorithmique (Franstalig)](https://kimphuctran.github.io/algorithmic-thinking/ensait/) · In deze cursus van 15 uur leren studenten textieltechnologie algoritmen ontwerpen op papier en in pseudocode. In één doorlopend hoorcollege van vier uur, één werkcollege van twee uur en drie practica van drie uur passen ze Python toe op textielmaterialen, draagbare sensoren en de toeleveringsketen.

[Internationaal semester ENSAIT · Textiel- en mode-innovatie (INNO01)](https://kimphuctran.github.io/algorithmic-thinking/inno01/) · Acht uur geïllustreerde colleges in het Engels en vier browserpractica over kledingontwerp, slim textiel, visuele inspectie en de vraag naar kleding.

*Van praktijkvraagstukken naar verantwoorde algoritmische oplossingen*  
[Kim Phuc Tran](https://sites.google.com/view/kim-phuc-tran) · ENSAIT, Université de Lille · Materiaal voor studenten

Zes chips komen tegelijk in het testlab aan. Bij de drie stations wachten respectievelijk vier, twee en twee monsters. De software stuurt elke chip naar de eerste van de kortste wachtrijen. **Wat gebeurt er als alle zes toewijzingen op dezelfde momentopname berusten?**

[Kies een station](https://kimphuctran.github.io/algorithmic-thinking/?lang=nl&lab=queue#experiments) en werk vervolgens de wachtrijen na elke toewijzing bij. Dit experiment verplaatst het kantineprobleem uit de hoofdstukken 1 en 12 naar een chipfabriek. De lus blijft gelijk. De informatie voor de volgende beslissing verandert.

## Kan de kortste rij de langste worden?

Zes chips komen binnen voor een test. Bij de drie teststations wachten al 4, 2 en 2 chips. Waar zou je de eerste chip naartoe sturen?

[![Met de oorspronkelijke aantallen wachten de zes chips samen 27 minuten. Na elke toewijzing opnieuw tellen brengt de totale wachttijd terug tot 18 minuten.](teaching-figures/queue-refresh.nl.svg)](https://kimphuctran.github.io/HCLM-CAN-WE-TRUST-THE-NEXT-AI-UPDATE/figures/?lang=nl#queue-refresh)

Probeer beide regels. Tel de wachttijden op en kijk hoeveel tijd je wint door na elke toewijzing opnieuw te tellen.

[Bekijk de figuur](https://kimphuctran.github.io/HCLM-CAN-WE-TRUST-THE-NEXT-AI-UPDATE/figures/?lang=nl#queue-refresh) · [Probeer de oefening](https://kimphuctran.github.io/algorithmic-thinking/?lang=nl&lab=queue#experiments)

## Twee fabrieken, één chiptester

Een fabriek voor autosensoren en een fabriek voor vliegtuigschermen hebben voor de ploegwissel dezelfde tester nodig. Van één partij is het dossier onvolledig. Over een minuut komt er misschien nog een verzoek. Laat je de machine intussen stilstaan?

[![Vijf partijen, twee testprogramma’s en twaalf minuten tot de ploegwissel. Kies de partijen voor je planning.](docs/chip-testing.png)](https://kimphuctran.github.io/algorithmic-thinking/?lang=nl#chip-testing)

[Probeer de planner](https://kimphuctran.github.io/algorithmic-thinking/?lang=nl#chip-testing) · [Lees de projectopdracht](guide/semester.md#chip-testing-capstone) · [Vergelijk twee algoritmen in Python](code/chip_test.py)

De productiegegevens en tijden zijn fictief. Prioriteitspunten helpen je bepalen welke partijen je voor de ploegwissel test. In deze oefening beslist een afzonderlijke kwaliteitscontrole over de vrijgave van een geteste partij.

Volg de twee productielijnen in [de zoekindex voor chipverificatie](labs/GenAI_1_Tokens.ipynb), [optische inspectie en opleiding](labs/Transfer_2.ipynb) en [de TRACE-oefening over de traceerbaarheid van monsters](guide/trace.md).

## Vier experimenten in de browser

| Experiment | Voorspel de uitkomst | Verder in Python |
| --- | --- | --- |
| [Wachtrijen](https://kimphuctran.github.io/algorithmic-thinking/?lang=nl&lab=queue#experiments) · Hfdst. 1 en 12 | Welke chip wacht het langst als je steeds dezelfde aantallen gebruikt? | [Eerste stappen](labs/First_Steps.ipynb) |
| [Inpakken](https://kimphuctran.github.io/algorithmic-thinking/?lang=nl&lab=packing#experiments) · Hfdst. 4 | Pak je eerst het voorwerp met de meeste punten per kilogram in? | [Rugzakprobleem en dynamisch programmeren](labs/Design_3_Packing.ipynb) |
| [Zoeken](https://kimphuctran.github.io/algorithmic-thinking/?lang=nl&lab=retrieval#experiments) · Hfdst. 9 | Welke twee passages geven het model de meeste verschillende feiten? | [Zoeken en dekking](labs/Design_5_Retrieval.ipynb) |
| [Decoderen](https://kimphuctran.github.io/algorithmic-thinking/?lang=nl&lab=decoding#experiments) · Hfdst. 6 en 9 | Kan de keuze voor het waarschijnlijkste eerste token het waarschijnlijkste paar uitsluiten? | [Bundel- en boomzoekmethoden](labs/Design_6_Decoding.ipynb) |

<details>
<summary>Voorbeelden van inpakken en decoderen</summary>

| [Pak vier instrumenten in](https://kimphuctran.github.io/algorithmic-thinking/?lang=nl&lab=packing#experiments) | [Volg een tokenreeks](https://kimphuctran.github.io/algorithmic-thinking/?lang=nl&lab=decoding#experiments) |
| --- | --- |
| [![Rugzak met een limiet van zeven kilogram](docs/packing.png)](https://kimphuctran.github.io/algorithmic-thinking/?lang=nl&lab=packing#experiments) | [![Decodeerboom met bundelbreedte twee](docs/decoding.png)](https://kimphuctran.github.io/algorithmic-thinking/?lang=nl&lab=decoding#experiments) |

</details>

## Zoek je hoofdstuk

De [leeswijzer](guide/README.md) koppelt alle **12 hoofdstukken** aan **10 genummerde practica, 6 ontwerpnotebooks en 10 workshops**. Elk notebook werkt zelfstandig. In de [bibliotheek](https://kimphuctran.github.io/algorithmic-thinking/?lang=nl#notebooks) kun je op hoofdstuk filteren, een kopie in Colab openen of de code op GitHub lezen.

| Deel | Wat onderzoek je? | Begin hier |
| --- | --- | --- |
| I · Hfdst. 2–3 | Bepaal wat een toestand moet onthouden. Test een regel, verwijder een sleutel en herstel een heap. | [Routes](labs/Design_1_Routes.ipynb) · [Structuren](labs/Design_2_Structures.ipynb) |
| II · Hfdst. 4–5 | Wijzig het doel, reconstrueer een optimale oplossing en tel hoeveel werk je bespaart. | [Planning](labs/Scheduling.ipynb) · [Opschalen](labs/Design_4_Scale.ipynb) |
| III · Hfdst. 6–8 | Bepaal wanneer labels beschikbaar zijn, volg de aandachtsgewichten en meet hoeveel meldingen het team kan beoordelen. | [Tokens](labs/GenAI_1_Tokens.ipynb) · [Evaluatie](labs/Lab_06.ipynb) · [Handelingsopties](labs/Lab_07.ipynb) |
| IV · Hfdst. 9–11 | Zoek binnen een budget, speel een beslissing na en bepaal wanneer je een dienst tijdelijk stillegt. | [Visuele agent](labs/Vision_Agent.ipynb) · [Gemini-workshop](labs/Gemini_Colab.ipynb) · [Datastromen](labs/Streams.ipynb) |

<details>
<summary>Voorbeeld van de doorzoekbare bibliotheek</summary>

[![Hoofdstukfilters, voortgang en links naar Colab en GitHub](docs/library.png)](https://kimphuctran.github.io/algorithmic-thinking/?lang=nl#notebooks)

</details>

## Toets een voorstel

Bij de ene bestelling is het enige gecontroleerde exemplaar beschadigd. Bij de andere zijn alle negen gecontroleerde exemplaren intact. Twee analisten rapporteren 50% en 10% schade. Welke vraag beantwoordde elk van hen?

Open de [11 auditcasussen](https://kimphuctran.github.io/algorithmic-thinking/?lang=nl#audit). Schrijf je voorspelling op voordat je het voorstel bekijkt. Elk voorstel bevat een opzettelijke fout. Noteer met **TRACE** hoe je de fout vond en voor welke bewering nog bewijs ontbreekt. [Uitgewerkt voorbeeld](guide/trace.md) · [Casusgegevens](labs/replay_cards.json)

Download je notities in Markdown voordat je de pagina verlaat. Ze blijven in het huidige tabblad. Als lokale opslag beschikbaar is, bewaart de browser de vinkjes bij de notebooks afzonderlijk.

## Een semester plannen

De [twee trajecten van 14 weken](guide/semester.md) behandelen algoritmeontwerp en technische toepassingen. In het [eindproject over chiptests](guide/semester.md#chip-testing-capstone) verdedigt één team zijn algoritme. Het andere toetst het advies aan late en onvolledige gegevens. Voor de evaluatie van de dienst wisselen de teams van rol.

## Lokaal uitvoeren

[Download en pak het materiaal uit](https://github.com/kimphuctran/algorithmic-thinking/archive/refs/heads/master.zip). Open `docs/index.html` in je browser. De vier experimenten, de planner en de auditcasussen werken offline zonder server. Voor links naar Colab en GitHub heb je internet nodig.

Gebruik Python 3.10 of hoger en voer deze opdrachten uit in de hoofdmap van de repository.

```bash
python3 code/first_queue.py
python3 code/chip_test.py --at 6 --pick A E
python3 code/chip_test.py --at 7 --compare
python3 code/design/packing.py
python3 code/design/decoding.py
python3 tools/check.py
```

De laatste opdracht controleert de Pythoncode, voert de tests uit, start elk notebook in een nieuwe interpreter en vergelijkt het wachtrijvoorbeeld met [C99](code/queue.c) als er een compiler is. Externe pakketten zijn niet nodig. Bewerk cellen lokaal met Jupyter. Sla in Colab eerst een kopie op.

Alle voorbeelden gebruiken gesimuleerde gegevens. De oefeningen over generatieve AI werken met vaste voorbeelden en kleine kanstabellen. Chatten is optioneel. Je hebt geen modeldownload, GPU of API-sleutel nodig. De [oorspronkelijke studentennotities](README_STUDENT.txt) bevatten meer opdrachten.

## Bronvermelding en toestemming

Tran, K. P. (2026). *Algorithmic Thinking in the Age of Generative AI: From Real-World Problems to Responsible Computational Solutions*. Herzien onderwijsmanuscript, december 2026.

[Citeer het lesmateriaal](CITATION.cff) · [Meld een fout](https://github.com/kimphuctran/algorithmic-thinking/issues/new/choose) · [Website van de auteur](https://sites.google.com/view/kim-phuc-tran)

© 2026 Kim Phuc Tran. Deze editie vermeldt geen afzonderlijke opensourcelicentie. Neem voor hergebruik of verspreiding contact op met de auteur. Het studieboek en het docentenmateriaal zijn afzonderlijk beschikbaar.
