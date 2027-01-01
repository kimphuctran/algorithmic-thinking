[![La pensée algorithmique à l’ère de l’IA générative, par Kim Phuc Tran. Choisissez une station pour tester une puce.](docs/interface.png)](https://kimphuctran.github.io/algorithmic-thinking/?lang=fr)

<p align="center">
  <strong><a href="https://kimphuctran.github.io/algorithmic-thinking/?lang=fr">Ouvrir le laboratoire interactif</a></strong> &nbsp; · &nbsp;
  <a href="https://kimphuctran.github.io/algorithmic-thinking/?lang=fr#chip-testing">Planifier les tests de puces</a> &nbsp; · &nbsp;
  <a href="https://kimphuctran.github.io/algorithmic-thinking/?lang=fr#notebooks">26 notebooks</a> &nbsp; · &nbsp;
  <a href="https://colab.research.google.com/github/kimphuctran/algorithmic-thinking/blob/master/labs/First_Steps.ipynb">Démarrer dans Colab</a> &nbsp; · &nbsp;
  <a href="https://github.com/kimphuctran/algorithmic-thinking/archive/refs/heads/master.zip">Télécharger le ZIP</a>
</p>

# La pensée algorithmique à l’ère de l’IA générative

[English](README.md) · **Français** · [Nederlands](README.nl.md) · [Tiếng Việt](README.vi.md)

[Algorithmique · Étudiants de première année de l’ENSAIT](https://kimphuctran.github.io/algorithmic-thinking/ensait/) · En 15 heures, les élèves ingénieurs textiles partent de la logique et du pseudo-code pour mettre leurs algorithmes en pratique en Python. Un cours magistral de quatre heures, une séance de travaux dirigés de deux heures et trois séances de travaux pratiques de trois heures relient conception de matériaux textiles, textiles instrumentés et chaîne logistique.

[Semestre international de l’ENSAIT · Innovation textile et mode (INNO01)](https://kimphuctran.github.io/algorithmic-thinking/inno01/) · Huit heures de cours illustrés en anglais et quatre ateliers interactifs sur la conception du vêtement, les textiles intelligents, le contrôle visuel et la demande.

*Des problèmes réels aux solutions informatiques responsables*  
[Kim Phuc Tran](https://sites.google.com/view/kim-phuc-tran) · ENSAIT, Université de Lille · Ressources pour les étudiants

Six puces arrivent simultanément au laboratoire. Les trois stations ont respectivement quatre, deux et deux échantillons en attente. Le logiciel dirige chaque puce vers la première des files les plus courtes. **Que se passe-t-il si les six affectations utilisent le même état des files ?**

[Choisissez une station](https://kimphuctran.github.io/algorithmic-thinking/?lang=fr&lab=queue#experiments), puis actualisez les files après chaque affectation. Cette expérience transpose le problème de la cafétéria des chapitres 1 et 12 à une usine de semi-conducteurs. La boucle reste identique, mais la décision suivante dispose d’une information différente.

## La file la plus courte peut-elle devenir la plus longue ?

Six puces arrivent au banc d’essai. Les trois postes ont déjà 4, 2 et 2 puces en attente. Où enverriez-vous la première ?

[![Les six puces cumulent 27 minutes d’attente avec les effectifs initiaux et 18 minutes si les files sont actualisées après chaque affectation.](teaching-figures/queue-refresh.fr.svg)](https://kimphuctran.github.io/HCLM-CAN-WE-TRUST-THE-NEXT-AI-UPDATE/figures/?lang=fr#queue-refresh)

Essayez les deux règles. Additionnez les temps d’attente pour mesurer l’effet d’un comptage à jour.

[Voir la figure](https://kimphuctran.github.io/HCLM-CAN-WE-TRUST-THE-NEXT-AI-UPDATE/figures/?lang=fr#queue-refresh) · [Faire l’exercice](https://kimphuctran.github.io/algorithmic-thinking/?lang=fr&lab=queue#experiments)

## Deux usines, un seul testeur de puces

Une usine de capteurs automobiles et une usine d’écrans pour avions ont besoin du même testeur avant la relève. Le dossier d’un lot est incomplet. Une autre demande pourrait arriver dans une minute. Laisseriez-vous la machine à l’arrêt en attendant ?

[![Cinq lots, deux programmes de test et douze minutes avant la relève. Choisissez les lots à tester.](docs/chip-testing.png)](https://kimphuctran.github.io/algorithmic-thinking/?lang=fr#chip-testing)

[Essayer le planificateur](https://kimphuctran.github.io/algorithmic-thinking/?lang=fr#chip-testing) · [Lire le sujet du projet](guide/semester.md#chip-testing-capstone) · [Comparer deux algorithmes en Python](code/chip_test.py)

Les dossiers et les durées sont fictifs. Les points de priorité servent à choisir les lots à tester avant la relève. Dans cet exercice, un contrôle qualité distinct décide si un lot testé peut être libéré.

Retrouvez ces deux lignes de production dans [l’index de recherche pour la vérification des puces](labs/GenAI_1_Tokens.ipynb), [le contrôle optique et la formation](labs/Transfer_2.ipynb) et [l’exercice TRACE sur la traçabilité des échantillons](guide/trace.md).

## Quatre expériences dans le navigateur

| Expérience | Votre prédiction | Poursuivre en Python |
| --- | --- | --- |
| [Files d’attente](https://kimphuctran.github.io/algorithmic-thinking/?lang=fr&lab=queue#experiments) · Ch. 1 et 12 | Quelle puce attend le plus si toutes les affectations utilisent les mêmes effectifs ? | [Premiers pas](labs/First_Steps.ipynb) |
| [Sac à dos](https://kimphuctran.github.io/algorithmic-thinking/?lang=fr&lab=packing#experiments) · Ch. 4 | Faut-il commencer par l’objet qui rapporte le plus de points par kilogramme ? | [Sac à dos et programmation dynamique](labs/Design_3_Packing.ipynb) |
| [Recherche](https://kimphuctran.github.io/algorithmic-thinking/?lang=fr&lab=retrieval#experiments) · Ch. 9 | Quels deux passages apportent le plus de faits distincts au modèle ? | [Recherche et couverture](labs/Design_5_Retrieval.ipynb) |
| [Décodage](https://kimphuctran.github.io/algorithmic-thinking/?lang=fr&lab=decoding#experiments) · Ch. 6 et 9 | Le premier jeton le plus probable peut-il écarter la paire la plus probable ? | [Recherche en faisceau et en arbre](labs/Design_6_Decoding.ipynb) |

<details>
<summary>Aperçu des expériences de sac à dos et de décodage</summary>

| [Ranger quatre instruments](https://kimphuctran.github.io/algorithmic-thinking/?lang=fr&lab=packing#experiments) | [Suivre une séquence de jetons](https://kimphuctran.github.io/algorithmic-thinking/?lang=fr&lab=decoding#experiments) |
| --- | --- |
| [![Sac à dos limité à sept kilogrammes](docs/packing.png)](https://kimphuctran.github.io/algorithmic-thinking/?lang=fr&lab=packing#experiments) | [![Arbre de décodage avec un faisceau de largeur deux](docs/decoding.png)](https://kimphuctran.github.io/algorithmic-thinking/?lang=fr&lab=decoding#experiments) |

</details>

## Retrouver votre chapitre

Le [guide de lecture](guide/README.md) relie les **12 chapitres** à **10 travaux pratiques numérotés, 6 notebooks de conception et 10 ateliers**. Chaque notebook est autonome. La [bibliothèque](https://kimphuctran.github.io/algorithmic-thinking/?lang=fr#notebooks) permet de filtrer par chapitre, d’ouvrir une copie dans Colab ou de lire le code sur GitHub.

| Partie | Questions à explorer | Point de départ |
| --- | --- | --- |
| I · Ch. 2–3 | Définir les informations à mémoriser dans un état. Tester une règle, supprimer une clé et réparer un tas. | [Itinéraires](labs/Design_1_Routes.ipynb) · [Structures](labs/Design_2_Structures.ipynb) |
| II · Ch. 4–5 | Changer l’objectif, retrouver une solution optimale et chiffrer le travail économisé. | [Ordonnancement](labs/Scheduling.ipynb) · [Changement d’échelle](labs/Design_4_Scale.ipynb) |
| III · Ch. 6–8 | Dater les étiquettes, suivre les poids d’attention et mesurer la capacité de traitement des alertes. | [Jetons](labs/GenAI_1_Tokens.ipynb) · [Évaluation](labs/Lab_06.ipynb) · [Recours](labs/Lab_07.ipynb) |
| IV · Ch. 9–11 | Chercher sous contrainte de budget, rejouer une décision et déterminer quand suspendre un service. | [Agent de vision](labs/Vision_Agent.ipynb) · [Atelier Gemini](labs/Gemini_Colab.ipynb) · [Flux](labs/Streams.ipynb) |

<details>
<summary>Aperçu du moteur de recherche des notebooks</summary>

[![Filtres par chapitre, progression, liens Colab et GitHub](docs/library.png)](https://kimphuctran.github.io/algorithmic-thinking/?lang=fr#notebooks)

</details>

## Examiner une proposition

Pour une commande, la seule unité contrôlée est endommagée. Pour une autre, les neuf unités contrôlées sont intactes. Deux analystes annoncent des taux de dommages de 50 % et de 10 %. À quelle question chacun répond-il ?

Ouvrez les [11 cas d’audit](https://kimphuctran.github.io/algorithmic-thinking/?lang=fr#audit). Notez votre prédiction avant de découvrir la proposition. Chacune comporte une erreur volontaire. Avec **TRACE**, indiquez comment vous l’avez décelée et quelle affirmation exige davantage de preuves. [Exemple corrigé](guide/trace.md) · [Données des cas](labs/replay_cards.json)

Téléchargez vos notes au format Markdown avant de quitter la page. Elles restent dans l’onglet en cours. Les cases cochées dans la bibliothèque sont enregistrées séparément dans le navigateur si le stockage est disponible.

## Organiser un semestre

Les [deux parcours de 14 semaines](guide/semester.md) portent sur la conception d’algorithmes et les applications en ingénierie. Dans le [projet de test de puces](guide/semester.md#chip-testing-capstone), une équipe défend son algorithme et l’autre confronte la recommandation à des dossiers tardifs ou incomplets. Elles échangent les rôles pour le bilan de fin de poste.

## Exécution locale

[Téléchargez et décompressez les fichiers](https://github.com/kimphuctran/algorithmic-thinking/archive/refs/heads/master.zip). Ouvrez `docs/index.html` dans le navigateur. Les quatre expériences, le planificateur et les cas d’audit fonctionnent hors ligne sans serveur. Les liens Colab et GitHub nécessitent une connexion.

Utilisez Python 3.10 ou une version ultérieure et lancez ces commandes à la racine du dépôt.

```bash
python3 code/first_queue.py
python3 code/chip_test.py --at 6 --pick A E
python3 code/chip_test.py --at 7 --compare
python3 code/design/packing.py
python3 code/design/decoding.py
python3 tools/check.py
```

La dernière commande vérifie les sources Python, lance les tests, exécute chaque notebook dans un interpréteur distinct et compare l’exemple de file d’attente à la version [C99](code/queue.c) si un compilateur est disponible. Aucun paquet externe n’est requis. Utilisez Jupyter pour modifier les cellules en local. Dans Colab, enregistrez une copie avant toute modification.

Les données sont simulées. Les exercices d’IA générative utilisent des exemples fixes et de petites tables de probabilités. Le dialogue avec une IA est facultatif. Aucun modèle à télécharger, GPU ou clé API n’est nécessaire. Consultez les [notes initiales](README_STUDENT.txt) pour d’autres commandes.

## Citation et autorisations

Tran, K. P. (2026). *Algorithmic Thinking in the Age of Generative AI: From Real-World Problems to Responsible Computational Solutions*. Manuscrit pédagogique révisé en décembre 2026.

[Citer ces ressources](CITATION.cff) · [Signaler une erreur](https://github.com/kimphuctran/algorithmic-thinking/issues/new/choose) · [Site de l’auteur](https://sites.google.com/view/kim-phuc-tran)

© 2026 Kim Phuc Tran. Cette édition ne prévoit pas de licence libre distincte. Contactez l’auteur pour toute réutilisation ou redistribution. Le manuel et les supports enseignants sont fournis séparément.
